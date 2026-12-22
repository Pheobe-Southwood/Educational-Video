#!/usr/bin/env python3
"""Mix VO + ducked ambient piano BGM + soft tick SFX + clean minimal subtitles.

Outputs:
  output/forced_response_p1_1080p60.mp4           (Master: VO + BGM + ticks + burned-in clean subtitles)
  output/forced_response_p1_1080p60_dubbing.mp4   (Clean BGM + ticks, NO VO, NO burned-in subtitles — ready for own voiceover!)
  output/forced_response_p1.srt                   (External subtitle file)
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
ROOT = Path(__file__).resolve().parents[1]
BUILD_DIR = ROOT / "build"
OUT_DIR = ROOT / "output"

TIMING_PATH = BUILD_DIR / "timing.json"
VO_WAV = BUILD_DIR / "vo_full.wav"
BGM_WAV = BUILD_DIR / "bgm_full.wav"
TICKS_WAV = BUILD_DIR / "sfx_ticks.wav"
SRT_FILE = BUILD_DIR / "forced_response_p1.srt"
RAW_VIDEO = BUILD_DIR / "video_raw.mp4"


def compute_duck_envelope(vo: np.ndarray, floor: float = 0.34, attack: float = 0.14, release: float = 0.55) -> np.ndarray:
    """Smooth sidechain ducking envelope: lowers BGM gracefully when VO speaks."""
    mono = np.max(np.abs(vo), axis=1) if vo.ndim == 2 else np.abs(vo)
    active = (mono > 0.015).astype(np.float32)

    # Downsample to 100 Hz control rate for ultra-fast smooth envelope
    hop = SR // 100
    n_blocks = (len(active) + hop - 1) // hop
    padded = np.pad(active, (0, n_blocks * hop - len(active)))
    blk = padded.reshape(n_blocks, hop).max(axis=1)

    att_c = 1.0 - np.exp(-1.0 / max(1.0, attack * 100.0))
    rel_c = 1.0 - np.exp(-1.0 / max(1.0, release * 100.0))
    env_blk = np.zeros(n_blocks, dtype=np.float32)
    cur = 0.0
    for i, x in enumerate(blk):
        c = att_c if x > cur else rel_c
        cur += c * (x - cur)
        env_blk[i] = cur

    # Upsample smoothly back to audio rate
    env = np.interp(
        np.arange(len(mono), dtype=np.float32),
        np.arange(n_blocks, dtype=np.float32) * hop + hop * 0.5,
        1.0 - env_blk * (1.0 - floor),
    )
    return env[:, None]


def build_mixed_audio() -> tuple[Path, Path]:
    bgm, sr_b = sf.read(BGM_WAV, dtype="float32")
    ticks, _ = sf.read(TICKS_WAV, dtype="float32")
    vo, _ = sf.read(VO_WAV, dtype="float32")
    assert sr_b == SR

    n = min(len(bgm), len(ticks), len(vo))
    bgm = bgm[:n]
    ticks = ticks[:n]
    vo = vo[:n]

    has_vo = float(np.max(np.abs(vo))) > 1e-4
    # Master mix: BGM sits gently around -24 dB under VO, blooms gently during pauses & outro
    if has_vo:
        duck = compute_duck_envelope(vo, floor=0.32, attack=0.14, release=0.60)
        master = vo * 0.92 + bgm * 0.48 * duck + ticks * 0.85
    else:
        master = bgm * 0.65 + ticks * 0.85

    # Clean dubbing mix (BGM + subtle ticks only, no VO)
    dub_mix = bgm * 0.55 + ticks * 0.85

    # Soft peak safety limiter (-1 dBFS)
    for arr in (master, dub_mix):
        pk = float(np.max(np.abs(arr)))
        if pk > 0.89:
            arr *= 0.89 / pk

    master_wav = BUILD_DIR / "audio_master.wav"
    dub_wav = BUILD_DIR / "audio_bgm_only.wav"
    sf.write(master_wav, master, SR, subtype="PCM_16")
    sf.write(dub_wav, dub_mix, SR, subtype="PCM_16")
    print(f"[AUDIO] Built {master_wav.name} (has_vo={has_vo}) and {dub_wav.name}")
    return master_wav, dub_wav


def write_ass_subtitles(srt_path: Path, ass_path: Path) -> None:
    """Convert SRT to ultra-refined 3B1B-style ASS captions (Noto Sans CJK SC, pill shadow, crisp margin)."""
    def parse_ts(s: str) -> str:
        # 00:01:23,456 -> 0:01:23.46
        hh, mm, rest = s.strip().split(":")
        ss, ms = rest.split(",")
        cs = int(round(int(ms) / 10.0))
        if cs == 100:
            cs = 99
        return f"{int(hh)}:{mm}:{ss}.{cs:02d}"

    header = """[Script Info]
Title: 强迫响应法 P1
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Clean3B1B,Noto Sans CJK SC,30,&H00F4EFEC,&H00F4EFEC,&H720D1117,&H800D1117,0,0,0,0,100,100,1.0,0,3,8,0,2,120,120,34,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    # Note: ASS color format is &HAABBGGRR (fix PrimaryColour typo above cleanly)
    header = header.replace("&H00F4EFECE", "&H00F4EFEC")

    blocks = srt_path.read_text(encoding="utf-8").strip().split("\n\n")
    events = []
    for blk in blocks:
        lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        t_s, t_e = lines[1].split("-->")
        txt = r"\N".join(lines[2:])
        # Subtle fade-in/out on every caption (140ms) for silky 3B1B feel
        events.append(
            f"Dialogue: 0,{parse_ts(t_s)},{parse_ts(t_e)},Clean3B1B,,0,0,0,,{{\\fad(140,140)}}{txt}"
        )

    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    master_wav, dub_wav = build_mixed_audio()

    # Copy clean external SRT
    out_srt = OUT_DIR / "forced_response_p1.srt"
    shutil.copy2(SRT_FILE, out_srt)

    # Create refined ASS captions with opaque subtle pill box + fade
    ass_path = BUILD_DIR / "forced_response_p1.ass"
    write_ass_subtitles(SRT_FILE, ass_path)

    # 1. Master voiced video with burned-in clean minimal subtitles
    master_mp4 = OUT_DIR / "forced_response_p1_1080p60.mp4"
    print(f"[MUX] Encoding master -> {master_mp4.name} ...")
    # Escape path for ffmpeg ass filter
    ass_esc = str(ass_path.resolve()).replace("\\", "/").replace(":", "\\:")
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "warning",
            "-i", str(RAW_VIDEO),
            "-i", str(master_wav),
            "-vf", f"ass='{ass_esc}'",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-shortest",
            "-movflags", "+faststart",
            str(master_mp4),
        ],
        check=True,
    )

    # 2. Clean dubbing kit video (NO burned-in subtitles, NO VO, gentle BGM + tick cues)
    dub_mp4 = OUT_DIR / "forced_response_p1_1080p60_dubbing.mp4"
    print(f"[MUX] Encoding dubbing kit -> {dub_mp4.name} ...")
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "warning",
            "-i", str(RAW_VIDEO),
            "-i", str(dub_wav),
            "-i", str(out_srt),
            "-map", "0:v:0", "-map", "1:a:0", "-map", "2:s:0",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-c:s", "mov_text", "-metadata:s:s:0", "language=zho",
            "-movflags", "+faststart",
            str(dub_mp4),
        ],
        check=True,
    )

    print(f"[DONE] Master:  {master_mp4} ({master_mp4.stat().st_size / 1e6:.2f} MB)")
    print(f"[DONE] Dubbing: {dub_mp4} ({dub_mp4.stat().st_size / 1e6:.2f} MB)")
    print(f"[DONE] SRT:     {out_srt}")


if __name__ == "__main__":
    main()
