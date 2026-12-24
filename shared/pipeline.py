#!/usr/bin/env python3
"""Universal reusable episode build pipeline (Warm-Paper 3B1B + MiMo-V2.5-TTS).

Usage (from repo root):
  python3 -m shared.pipeline audio  courses/mathematics/ode_forced_response/p01_exponential_and_pole
  python3 -m shared.pipeline render courses/mathematics/ode_forced_response/p01_exponential_and_pole --quality high --workers 4
  python3 -m shared.pipeline mux    courses/mathematics/ode_forced_response/p01_exponential_and_pole
  python3 -m shared.pipeline all    courses/mathematics/ode_forced_response/p01_exponential_and_pole
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import json
import math
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np
import soundfile as sf

REPO_ROOT = Path(__file__).resolve().parents[1]
SR = 48000

MIMO_ENDPOINT = "https://api.xiaomimimo.com/v1/chat/completions"
MIMO_DEFAULT_MODEL = "mimo-v2.5-tts"
MIMO_DEFAULT_VOICE = "冰糖"
MIMO_DEFAULT_STYLE = (
    "用元气满满、清脆甜美、灵动活泼的二次元少女学姐口吻讲解知识，"
    "声音明亮轻盈、富有朝气和笑意，像B站受欢迎的二次元知识区UP主一样亲切有活力。"
    "语速适中略快、吐字清晰、节奏自然舒适，不要太赶，也不要慢吞吞或播音腔。"
)
MIMO_DEFAULT_TAG = "(活泼 清亮 甜美)"
MIMO_DEFAULT_TEMPO = 0.98  # Natural lively pace (~5:25 for P1 — sweet spot!)


def load_narration_module(ep_dir: Path) -> Any:
    narr_file = ep_dir / "narration.py"
    if not narr_file.exists():
        raise FileNotFoundError(f"Missing {narr_file}")
    spec = importlib.util.spec_from_file_location("episode_narration", narr_file)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ffprobe_duration(path: Path) -> float:
    return float(
        subprocess.check_output(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(path),
            ]
        ).decode().strip()
    )


def fmt_srt_time(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1_000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def decode_and_tempo_48k(path: Path, tempo: float = MIMO_DEFAULT_TEMPO) -> np.ndarray:
    tmp_wav = path.with_suffix(".tmp48k.wav")
    af = f"atempo={tempo:.3f}" if abs(tempo - 1.0) > 0.008 else "anull"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(path),
            "-af", af,
            "-ac", "1", "-ar", str(SR),
            "-c:a", "pcm_f32le",
            str(tmp_wav),
        ],
        check=True,
    )
    data, _ = sf.read(tmp_wav, dtype="float32")
    tmp_wav.unlink(missing_ok=True)
    thr = 0.005
    idx = np.where(np.abs(data) > thr)[0]
    if len(idx) > 0:
        s = max(0, int(idx[0]) - int(SR * 0.02))
        e = min(len(data), int(idx[-1]) + int(SR * 0.04))
        data = data[s:e]
    return data


def synth_mimo_once(
    text: str,
    out_wav: Path,
    api_key: str,
    model: str,
    voice: str,
    style: str,
    inline_tag: str,
) -> float:
    """Synthesize one phrase via MiMo-V2.5-TTS with retry & anomaly-length guard."""
    tagged = f"{inline_tag}{text}" if inline_tag and not text.startswith(("(", "（")) else text
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": style},
            {"role": "assistant", "content": tagged},
        ],
        "audio": {"format": "wav", "voice": voice},
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    max_sane = max(7.0, len(text) * 0.34)
    last_err: Exception | None = None

    for attempt in range(1, 4):
        req = urllib.request.Request(
            MIMO_ENDPOINT,
            data=data,
            method="POST",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "User-Agent": "EducationalVideoStudio/3.1",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            raw = base64.b64decode(body["choices"][0]["message"]["audio"]["data"])
            out_wav.write_bytes(raw)
            dur = ffprobe_duration(out_wav)
            if dur > max_sane and attempt < 3:
                print(f"  [WARN] Anomalous duration {dur:.2f}s (max {max_sane:.1f}s) for {out_wav.name}, retrying ...")
                continue
            return dur
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            last_err = RuntimeError(f"MiMo TTS HTTP {e.code}: {err_body[:400]}")
            if e.code in (400, 401, 403):
                raise last_err from e
        except Exception as e:
            last_err = e
        time.sleep(1.5 * attempt)

    raise last_err or RuntimeError(f"Failed synthesizing {out_wav.name}")


def cmd_audio(ep_dir: Path, args: argparse.Namespace) -> None:
    narr = load_narration_module(ep_dir)
    build_dir = ep_dir / "build"
    seg_dir = build_dir / "vo_segments"
    scene_vo_dir = build_dir / "vo_scenes"
    seg_dir.mkdir(parents=True, exist_ok=True)
    scene_vo_dir.mkdir(parents=True, exist_ok=True)

    voice = args.voice or getattr(narr, "VOICE", MIMO_DEFAULT_VOICE)
    model = args.model or getattr(narr, "TTS_MODEL", MIMO_DEFAULT_MODEL)
    tempo = float(args.tempo if args.tempo is not None else getattr(narr, "TEMPO", MIMO_DEFAULT_TEMPO))
    style = getattr(narr, "STYLE_PROMPT", MIMO_DEFAULT_STYLE)
    inline_tag = getattr(narr, "INLINE_TAG", MIMO_DEFAULT_TAG)
    cache_tag = getattr(narr, "CACHE_TAG", "mimo_v3_acg")

    api_key = os.environ.get("MIMO_API_KEY", "").strip()
    if args.provider == "mimo" and not api_key:
        raise RuntimeError("MIMO_API_KEY is not set!")

    # Step 1: Synthesize missing segments in parallel (3 workers, safe & fast)
    if args.provider == "mimo":
        missing = []
        for sc in narr.SCENES:
            for seg_id, tts_text, _cap, _pause in sc["segments"]:
                out = seg_dir / f"{cache_tag}_{voice}_{seg_id}.wav"
                if args.force or not out.exists() or out.stat().st_size < 1000:
                    missing.append((sc["scene_id"], seg_id, tts_text, out))
        if missing:
            print(f"[AUDIO] Synthesizing {len(missing)} clips via {model} ({voice}) with 3 workers ...")
            with ThreadPoolExecutor(max_workers=3) as pool:
                futs = {
                    pool.submit(synth_mimo_once, txt, out, api_key, model, voice, style, inline_tag): (sid, gid)
                    for sid, gid, txt, out in missing
                }
                for fut in as_completed(futs):
                    sid, gid = futs[fut]
                    dur = fut.result()
                    print(f"  ✓ {sid}/{gid} ({dur:.2f}s raw)", flush=True)
        else:
            print(f"[AUDIO] All segments cached for {voice} ({cache_tag}).")

    # Step 2: Build scene-local WAVs & exact timing.json
    scene_records = []
    srt_entries = []
    srt_idx = 1
    global_cursor = 0.0

    for sc in narr.SCENES:
        sid = sc["scene_id"]
        t_rel = float(sc["lead_in"])
        seg_records = []
        chunks: list[tuple[float, np.ndarray]] = []

        for seg_id, tts_text, caption, pause_after in sc["segments"]:
            if args.provider == "mimo":
                wav_file = seg_dir / f"{cache_tag}_{voice}_{seg_id}.wav"
                mono = decode_and_tempo_48k(wav_file, tempo=tempo)
                dur = len(mono) / SR
                chunks.append((t_rel, mono))
            else:
                dur = max(1.2, sum(1 for c in tts_text if not c.isspace()) / 4.8 + 0.18)

            seg_records.append({
                "id": seg_id,
                "start": round(t_rel, 3),
                "end": round(t_rel + dur, 3),
                "duration": round(dur, 3),
                "text": tts_text,
                "caption": caption,
            })
            srt_entries.append((srt_idx, global_cursor + t_rel, global_cursor + t_rel + dur, caption))
            srt_idx += 1
            t_rel += dur + float(pause_after)

        scene_dur = round(t_rel + float(sc["tail_pad"]), 3)
        n_samp = max(1, int(math.ceil(scene_dur * SR)))
        sc_buf = np.zeros((n_samp, 2), dtype=np.float32)
        for st_sec, mono in chunks:
            s = int(round(st_sec * SR))
            e = min(n_samp, s + len(mono))
            if e > s:
                sc_buf[s:e, 0] += mono[: e - s]
                sc_buf[s:e, 1] += mono[: e - s]
        sf.write(scene_vo_dir / f"{sid}.wav", sc_buf, SR, subtype="PCM_16")

        scene_records.append({
            "scene_id": sid,
            "title": sc["title"],
            "global_start": round(global_cursor, 3),
            "duration": scene_dur,
            "segments": seg_records,
        })
        global_cursor += scene_dur

    # Global peak normalization across all scenes (-1.9 dBFS peak ceiling)
    peaks = [float(np.max(np.abs(sf.read(scene_vo_dir / f"{r['scene_id']}.wav", dtype="float32")[0]))) for r in scene_records]
    scale = (0.80 / max(peaks)) if peaks and max(peaks) > 1e-4 else 1.0
    for r in scene_records:
        p = scene_vo_dir / f"{r['scene_id']}.wav"
        w, _ = sf.read(p, dtype="float32")
        sf.write(p, (w * scale).astype(np.float32), SR, subtype="PCM_16")

    total_dur = round(global_cursor, 3)
    (build_dir / "timing.json").write_text(
        json.dumps(
            {
                "provider": args.provider,
                "model": model,
                "voice": voice,
                "tempo": tempo,
                "total_duration": total_dur,
                "scenes": scene_records,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # Human-readable timing sheet right inside the episode folder
    md_lines = [
        f"# {getattr(narr, 'EPISODE_TITLE', ep_dir.name)} · 时间轴",
        "",
        f"- **总时长**：`{int(total_dur // 60):02d}:{total_dur % 60:05.2f}`（`{total_dur:.2f}s`）",
        f"- **配音**：`{model}` · `{voice}`（语速 `{tempo:.2f}x`，无 BGM）",
        "- **字幕**：100% 逐字对应、无底框墨色粗体、零漂移对齐",
        "",
        "| 镜号 | 标题 | 全局起始 | 时长 |",
        "| :--- | :--- | ---: | ---: |",
    ]
    for r in scene_records:
        gs = r["global_start"]
        md_lines.append(f"| {r['scene_id']} | {r['title']} | `{int(gs // 60):02d}:{gs % 60:05.2f}` | `{r['duration']:.2f}s` |")
    (ep_dir / "timing_sheet.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(f"[AUDIO] DONE total={int(total_dur // 60):02d}:{total_dur % 60:05.2f} ({total_dur:.2f}s), voice={voice}, tempo={tempo:.2f}x")


def _render_one(args: tuple[str, str, str, str, str, str, str]) -> tuple[str, float]:
    ep_str, sid, rel_file, cls_name, q_flag, watermark, media_root = args
    ep_dir = Path(ep_str)
    scene_media = Path(media_root) / sid
    scene_media.mkdir(parents=True, exist_ok=True)
    out_dir = ep_dir / "build" / "rendered_scenes"
    out_dir.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    env["PYTHONPATH"] = f"{REPO_ROOT}:{ep_dir}"
    env["EPISODE_DIR"] = str(ep_dir.resolve())
    env["VIDEO_WATERMARK"] = watermark

    t0 = time.time()
    res = subprocess.run(
        [
            sys.executable, "-m", "manim",
            q_flag,
            "--media_dir", str(scene_media),
            "-o", sid,
            str(ep_dir / rel_file),
            cls_name,
        ],
        cwd=str(ep_dir),
        env=env,
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"Scene {sid} failed!\n{res.stdout[-1200:]}\n{res.stderr[-2500:]}")
    matches = sorted(scene_media.rglob(f"{sid}.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not matches:
        raise FileNotFoundError(f"Missing mp4 for {sid}")
    shutil.copy2(matches[0], out_dir / f"{sid}.mp4")
    return sid, time.time() - t0


def cmd_render(ep_dir: Path, args: argparse.Namespace) -> None:
    narr = load_narration_module(ep_dir)
    out_dir = ep_dir / "output"
    build_dir = ep_dir / "build"
    out_dir.mkdir(parents=True, exist_ok=True)
    prefix = getattr(narr, "OUTPUT_PREFIX", ep_dir.name)
    watermark = getattr(narr, "WATERMARK_TEXT", f"AGPL-3.0 · {ep_dir.name}")
    q_flag = {"low": "-ql", "medium": "-qm", "high": "-qh"}[args.quality]
    fps = {"low": 15, "medium": 30, "high": 60}[args.quality]

    if not args.skip_cover:
        env = os.environ.copy()
        env["PYTHONPATH"] = f"{REPO_ROOT}:{ep_dir}"
        env["EPISODE_DIR"] = str(ep_dir.resolve())
        print("[COVER] Rendering 1920x1080 cover PNG ...")
        subprocess.run(
            [
                sys.executable, "-m", "manim",
                "-qh", "-s", "--format", "png",
                "--media_dir", str(build_dir / "manim_media"),
                "-o", f"{prefix}_cover",
                str(ep_dir / "cover.py"),
                "CoverScene",
            ],
            cwd=str(ep_dir),
            env=env,
            check=True,
        )
        matches = sorted((build_dir / "manim_media" / "images").rglob(f"{prefix}_cover*.png"), key=lambda p: p.stat().st_mtime, reverse=True)
        shutil.copy2(matches[0], out_dir / f"{prefix}_cover.png")
        print(f"[COVER] Saved {out_dir / f'{prefix}_cover.png'}")
        if args.cover_only:
            return

    specs = list(narr.SCENE_SPECS)
    if args.scenes:
        want = set(args.scenes)
        specs = [s for s in specs if s[0] in want]

    media_root = build_dir / "manim_media_scenes"
    t_all = time.time()
    print(f"[RENDER] {len(specs)} scenes @ quality={args.quality}, workers={args.workers} ...")
    tasks = [(str(ep_dir.resolve()), sid, rel_file, cls_name, q_flag, watermark, str(media_root)) for sid, rel_file, cls_name in specs]
    with ProcessPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = [pool.submit(_render_one, t) for t in tasks]
        for fut in as_completed(futs):
            sid, dt = fut.result()
            print(f"  ✓ {sid} finished in {dt:.1f}s", flush=True)
    print(f"[RENDER] All scenes done in {time.time() - t_all:.1f}s")

    if not args.no_concat and not args.scenes:
        concat_list = build_dir / "concat_list.txt"
        lines = [f"file '{(build_dir / 'rendered_scenes' / f'{sid}.mp4').resolve()}'\n" for sid, _, _ in narr.SCENE_SPECS]
        concat_list.write_text("".join(lines), encoding="utf-8")
        raw_mp4 = build_dir / "video_raw.mp4"
        print(f"[CONCAT] Merging -> {raw_mp4.name} ({fps} fps) ...")
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "warning",
                "-f", "concat", "-safe", "0", "-i", str(concat_list),
                "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                "-pix_fmt", "yuv420p", "-r", str(fps),
                "-movflags", "+faststart",
                str(raw_mp4),
            ],
            check=True,
        )
        print(f"[CONCAT] Done ({raw_mp4.stat().st_size / 1e6:.2f} MB)")


def _write_boxfree_ass(srt_entries: list[tuple[int, float, float, str]], ass_path: Path, title: str) -> None:
    def ts(sec: float) -> str:
        cs = int(round(max(0.0, sec) * 100))
        h, cs = divmod(cs, 360_000)
        m, cs = divmod(cs, 6_000)
        s, cs = divmod(cs, 100)
        return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

    header = f"""[Script Info]
Title: {title}
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: CreamInk,Noto Sans CJK SC,40,&H002B241F,&H002B241F,&H00DBEEF5,&H00000000,-1,0,0,0,100,100,0.8,0,1,3.2,0,2,200,200,32,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def _soft_wrap_cjk(txt: str, max_len: int = 32) -> str:
        if len(txt) <= max_len or r"\N" in txt:
            return txt
        mid = len(txt) // 2
        best = -1
        for ch in ("！", "。", "；", "，", "："):
            # pick punctuation closest to midpoint
            idx = -1
            while True:
                p = txt.find(ch, idx + 1)
                if p == -1:
                    break
                if best == -1 or abs(p - mid) < abs(best - mid):
                    best = p
                idx = p
        if best != -1 and 8 < best < len(txt) - 6:
            return txt[: best + 1] + r"\N" + txt[best + 1 :]
        return txt

    events = [
        f"Dialogue: 0,{ts(st)},{ts(en)},CreamInk,,0,0,0,,{{\\fad(70,70)}}{_soft_wrap_cjk(txt)}"
        for _, st, en, txt in srt_entries
    ]
    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")


def cmd_mux(ep_dir: Path, _args: argparse.Namespace) -> None:
    narr = load_narration_module(ep_dir)
    build_dir = ep_dir / "build"
    out_dir = ep_dir / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    prefix = getattr(narr, "OUTPUT_PREFIX", ep_dir.name)
    title = getattr(narr, "EPISODE_TITLE", ep_dir.name)

    timing = json.loads((build_dir / "timing.json").read_text(encoding="utf-8"))
    vo_parts = []
    srt_entries = []
    idx = 1
    cursor = 0.0

    print("[MUX] Aligning per-scene VO & verbatim captions to ACTUAL ffprobed durations ...")
    for sc in timing["scenes"]:
        sid = sc["scene_id"]
        actual_dur = ffprobe_duration(build_dir / "rendered_scenes" / f"{sid}.mp4")
        target_n = int(round(actual_dur * SR))
        w, _ = sf.read(build_dir / "vo_scenes" / f"{sid}.wav", dtype="float32")
        if w.ndim == 1:
            w = np.stack([w, w], axis=1)
        if len(w) < target_n:
            w = np.concatenate([w, np.zeros((target_n - len(w), 2), dtype=np.float32)], axis=0)
        elif len(w) > target_n:
            w = w[:target_n]
        vo_parts.append(w)

        for seg in sc["segments"]:
            srt_entries.append((idx, cursor + float(seg["start"]), cursor + float(seg["end"]), seg["caption"]))
            idx += 1
        print(f"  {sid}: start={cursor:7.2f}s  dur={actual_dur:6.2f}s")
        cursor += actual_dur

    full_vo = np.concatenate(vo_parts, axis=0)
    pk = float(np.max(np.abs(full_vo)))
    if pk > 0.89:
        full_vo *= 0.89 / pk
    master_wav = build_dir / "audio_master.wav"
    sf.write(master_wav, full_vo, SR, subtype="PCM_16")

    out_srt = out_dir / f"{prefix}.srt"
    out_srt.write_text("\n".join(f"{i}\n{fmt_srt_time(st)} --> {fmt_srt_time(en)}\n{cap}\n" for i, st, en, cap in srt_entries), encoding="utf-8")

    ass_path = build_dir / f"{prefix}.ass"
    _write_boxfree_ass(srt_entries, ass_path, title)
    ass_esc = str(ass_path.resolve()).replace("\\", "/").replace(":", "\\:")

    raw_mp4 = build_dir / "video_raw.mp4"
    master_mp4 = out_dir / f"{prefix}_1080p60.mp4"
    soft_mp4 = out_dir / f"{prefix}_1080p60_softsub.mp4"

    print(f"[MUX] Encoding master -> {master_mp4.name} ...")
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "warning",
            "-i", str(raw_mp4),
            "-i", str(master_wav),
            "-vf", f"ass='{ass_esc}'",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-movflags", "+faststart",
            str(master_mp4),
        ],
        check=True,
    )
    print(f"[MUX] Encoding softsub -> {soft_mp4.name} ...")
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "warning",
            "-i", str(raw_mp4),
            "-i", str(master_wav),
            "-i", str(out_srt),
            "-map", "0:v:0", "-map", "1:a:0", "-map", "2:s:0",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-c:s", "mov_text", "-metadata:s:s:0", "language=zho",
            "-movflags", "+faststart",
            str(soft_mp4),
        ],
        check=True,
    )
    print(f"[MUX] DONE aligned={cursor:.2f}s (drift=0.000s) | master={master_mp4.stat().st_size/1e6:.2f}MB | softsub={soft_mp4.stat().st_size/1e6:.2f}MB")


def main() -> None:
    p = argparse.ArgumentParser(description="Universal Educational Video Studio Pipeline")
    p.add_argument("step", choices=["audio", "render", "mux", "all"])
    p.add_argument("episode_dir", type=Path)
    p.add_argument("--provider", default="mimo", choices=["mimo", "silent"])
    p.add_argument("--model", default=None)
    p.add_argument("--voice", default=None)
    p.add_argument("--tempo", type=float, default=None)
    p.add_argument("--force", action="store_true")
    p.add_argument("--quality", default="high", choices=["low", "medium", "high"])
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--scenes", nargs="*")
    p.add_argument("--skip-cover", action="store_true")
    p.add_argument("--cover-only", action="store_true")
    p.add_argument("--no-concat", action="store_true")
    args = p.parse_args()

    ep_dir = args.episode_dir.resolve()
    if args.step in ("audio", "all"):
        cmd_audio(ep_dir, args)
    if args.step in ("render", "all"):
        cmd_render(ep_dir, args)
    if args.step in ("mux", "all"):
        cmd_mux(ep_dir, args)


if __name__ == "__main__":
    main()
