#!/usr/bin/env python3
"""Narration synthesizer supporting Xiaomi MiMo-V2.5-TTS (female preset voices).

Produces:
  build/vo_segments/<seg_id>.wav        (cached raw synthesized segments)
  build/vo_scenes/<scene_id>.wav        (exact scene-local 48kHz stereo VO)
  build/vo_full.wav                     (preview concatenated VO track)
  build/timing.json                     (scene- & segment-level exact timestamps)
  build/forced_response_p1.srt          (short, readable phrase-level SRT)
  docs/timing_sheet.md                  (cue sheet)

NOTE: To guarantee ZERO audio-video-subtitle drift, scripts/mux_final.py
rebuilds the final master audio & SRT from ACTUAL ffprobed durations of each
rendered Sxx.mp4!
"""

from __future__ import annotations

import argparse
import base64
import json
import math
import os
import re
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

import numpy as np
import soundfile as sf

SR = 48000
ROOT = Path(__file__).resolve().parents[1]
BUILD_DIR = ROOT / "build"
SEG_DIR = BUILD_DIR / "vo_segments"
SCENE_VO_DIR = BUILD_DIR / "vo_scenes"
TIMING_PATH = BUILD_DIR / "timing.json"
SRT_PATH = BUILD_DIR / "forced_response_p1.srt"
VO_WAV_PATH = BUILD_DIR / "vo_full.wav"
DOCS_TIMING_PATH = ROOT / "docs" / "timing_sheet.md"

MIMO_ENDPOINT = "https://api.xiaomimimo.com/v1/chat/completions"
MIMO_DEFAULT_MODEL = "mimo-v2.5-tts"
MIMO_DEFAULT_VOICE = "茉莉"  # Chinese female preset (alternatives: 冰糖)
MIMO_STYLE_PROMPT = (
    "用温柔、自然、亲切、清晰的年轻女老师口吻讲解高等数学，像是面对面坐在书桌旁娓娓道来。"
    "语速适中略缓，吐字干净利落，句间停顿自然松弛，不要播音腔，不要机械感，带一点温和的微笑感。"
)

# ---------------------------------------------------------------------------
# Storyboard narration (S01–S16) split into shorter, crisp subtitle phrases
# Each tuple: (seg_id, tts_text, caption_text, pause_after_sec)
# ---------------------------------------------------------------------------
SCENES: list[dict[str, Any]] = [
    {
        "scene_id": "S01",
        "title": "序幕 · 引言",
        "lead_in": 0.45,
        "tail_pad": 0.70,
        "segments": [
            ("s01_1a", "本期视频将教会你，用两句话轻松求解大部分二阶常系数非齐次微分方程。", "用两句话，轻松求解二阶常系数非齐次微分方程。", 0.42),
            ("s01_2a", "记忆量与计算量都被简化到极致，", "记忆量与计算量，都被简化到极致，", 0.14),
            ("s01_2b", "适用于高数期末、考研数学，与众多需要求解微分方程的专业课。", "适用于高数期末、考研数学，与工科专业课。", 0.50),
        ],
    },
    {
        "scene_id": "S02",
        "title": "序幕 · 方法简介",
        "lead_in": 0.35,
        "tail_pad": 0.70,
        "segments": [
            ("s02_1", "本方法称之为强迫响应法，来源于信号与系统。", "这个方法叫「强迫响应法」，来源于《信号与系统》。", 0.34),
            ("s02_2a", "但你只需要有基本的数学知识，会进行简单的虚数计算即可，", "只需基础微积分与简单虚数计算即可，", 0.14),
            ("s02_2b", "并不需要了解信号与系统的具体内容，", "完全不需要了解《信号与系统》的内容，", 0.18),
            ("s02_3", "且不会像微分算子法一样，有众多公式需要记忆。", "也不会像微分算子法那样要背一堆公式。", 0.48),
            ("s02_4", "话不多说，我们进入正片。", "话不多说，我们进入正片。", 0.40),
        ],
    },
    {
        "scene_id": "S03",
        "title": "第零部分 · 概念界定",
        "lead_in": 0.35,
        "tail_pad": 0.80,
        "segments": [
            ("s03_1", "强迫响应法通常只用来求解二阶常系数非齐次微分方程的特解。", "强迫响应法用来求这类方程的「特解」。", 0.42),
            ("s03_2", "也就是形如 y 的二阶导，加 3 y 的一阶导，加 2 y，等于 e 的 x 次方：", "形如 y'' + 3y' + 2y = eˣ：", 0.24),
            ("s03_3", "二阶，指 y 的最高导数是二阶；", "二阶：y 的最高导数是二阶；", 0.20),
            ("s03_4", "常系数，指 y 前面都是 1、2、3、4 这样的常数；", "常系数：y 前面的系数都是常数；", 0.20),
            ("s03_5", "非齐次，指等号右边不是零。", "非齐次：等号右边不为零。", 0.48),
            ("s03_6a", "特解加上齐次通解，才是方程的全部通解。", "全部通解 = 齐次通解 + 特解。", 0.22),
            ("s03_6b", "如果你还不会求通解，建议先复习通解求法，再来看这个视频。", "若还不会求通解，建议先复习再来看本期。", 0.48),
        ],
    },
    {
        "scene_id": "S04",
        "title": "第零部分 · 系统函数核心形变",
        "lead_in": 0.35,
        "tail_pad": 0.95,
        "segments": [
            ("s04_1", "强迫响应法首先要会求系统函数。没学过信号与系统也不要紧，", "首先学求「系统函数」，没学过信号与系统也没关系。", 0.36),
            ("s04_2", "只需要记住：系统函数就是只看方程左边，", "记住：只看方程左边，", 0.20),
            ("s04_3", "把 y 的二阶导变成 s 的平方，", "把 y'' 变成 s²，", 0.16),
            ("s04_4", "y 的一阶导变成 s，", "把 y' 变成 s，", 0.16),
            ("s04_5", "y 变成 1，", "把 y 变成 1，", 0.20),
            ("s04_6", "再把这一整串挪到分母，分子上放个 1，", "整串挪到分母，分子上放个 1，", 0.24),
            ("s04_7", "尽量把分母做因式分解，就得到了系统函数。", "把分母因式分解，就得到了系统函数。", 0.38),
            ("s04_8", "这是一个关于 s 的函数，通常写作 H s。", "这是一个关于 s 的函数，写作 H(s)。", 0.60),
        ],
    },
    {
        "scene_id": "S05",
        "title": "第零部分 · 例 0 练习与留白",
        "lead_in": 0.35,
        "tail_pad": 3.40,
        "segments": [
            ("s05_1", "好，现在请你暂停视频，试着写一下这个微分方程的系统函数 H s 吧。", "暂停一下，试着写出这个方程的 H(s) 吧。", 0.10),
        ],
    },
    {
        "scene_id": "S06",
        "title": "第零部分 · 例 0 解析",
        "lead_in": 0.30,
        "tail_pad": 0.85,
        "segments": [
            ("s06_1", "好，我们来核对一下。忽略方程右边，", "我们来核对：忽略方程右边，", 0.20),
            ("s06_2a", "y 的二阶导变 s 平方，", "y'' → s²，", 0.12),
            ("s06_2b", "负 5 y 的一阶导变负 5 s，", "−5y' → −5s，", 0.12),
            ("s06_2c", "加 6 y 变加 6，放到分母，", "+6y → +6，放到分母，", 0.24),
            ("s06_3", "因式分解后，就是 s 减 2 乘 s 减 3 分之一。", "因式分解得到 1 / [(s−2)(s−3)]。", 0.48),
            ("s06_4", "有了 H s，我们就能通关几乎所有二阶常系数非齐次方程的特解了。", "有了 H(s)，就能通关几乎所有特解题型。", 0.45),
        ],
    },
    {
        "scene_id": "S07",
        "title": "情况一 · 引入与第一步",
        "lead_in": 0.35,
        "tail_pad": 0.60,
        "segments": [
            ("s07_1", "第一种情况：方程右边是 e 的 s 零 x 次方，且 H s 零存在时。", "情况一：右边是 eˢ⁰ˣ，且 H(s₀) 存在。", 0.44),
            ("s07_2", "看例一。第一步先求 H s，只看左边，替换后放到分母。", "例 1 第一步：只看左边，替换后放分母。", 0.24),
            ("s07_3", "这个在实数范围内无法因式分解，直接保留就好。", "实数范围内无法因式分解，直接保留即可。", 0.40),
        ],
    },
    {
        "scene_id": "S08",
        "title": "情况一 · 核心法则呈现",
        "lead_in": 0.30,
        "tail_pad": 0.85,
        "segments": [
            ("s08_1", "求出 H s 后，就到了最关键的一步。", "求出 H(s) 后，是最关键的一步。", 0.28),
            ("s08_2", "看方程右边，如果是 e 的常数 s 零乘 x 次方，", "如果右边是 eˢ⁰ˣ 的形式，", 0.20),
            ("s08_3", "就把这个常数 s 零，代入 H s 里面，", "就把常数 s₀ 代入系统函数 H(s)，", 0.20),
            ("s08_4", "算出来的 H s 零，直接乘在 e 的 s 零 x 次方前面，就是答案。", "算出的 H(s₀) 乘到 eˢ⁰ˣ 前面，就是特解！", 0.58),
        ],
    },
    {
        "scene_id": "S09",
        "title": "情况一 · 例 1 手把手代入",
        "lead_in": 0.30,
        "tail_pad": 0.88,
        "segments": [
            ("s09_1", "我们来手把手算一遍例一。", "手把手算一遍例 1。", 0.28),
            ("s09_2", "看右边是 e 的负 x 次方，所以常数 s 零就是负 1。", "右边是 e⁻ˣ，所以 s₀ = −1。", 0.36),
            ("s09_3a", "把负 1 代进 H s 里每一个 s 的位置，", "把 s₀ = −1 代入 H(s) 中每一个 s：", 0.16),
            ("s09_3b", "分母是 1 减 1 加 1，算出来 H 负 1 等于 1。", "分母 1 − 1 + 1 = 1，所以 H(−1) = 1。", 0.34),
            ("s09_4", "乘到 e 的负 x 次方前面，得到特解就是 e 的负 x 次方。", "乘回 e⁻ˣ 前面，特解 y* = e⁻ˣ。", 0.58),
        ],
    },
    {
        "scene_id": "S10",
        "title": "情况一 · 练一练 1",
        "lead_in": 0.35,
        "tail_pad": 3.00,
        "segments": [
            ("s10_1", "是不是很简单？可以暂停试着做一下这道练一练，答案放在视频最后。", "试着暂停手算这道练一练，答案在视频末尾。", 0.15),
        ],
    },
    {
        "scene_id": "S11",
        "title": "情况二 · 引入与矛盾暴露",
        "lead_in": 0.35,
        "tail_pad": 0.72,
        "segments": [
            ("s11_1", "第二种情况：右边还是 e 的 s 零 x 次方，但 H s 零不存在时。", "情况二：右边为 eˢ⁰ˣ，但 H(s₀) 不存在。", 0.42),
            ("s11_2", "第一种情况太简单了，出题人就会故意让 H s 零的分母等于零。", "出题人会故意让 H(s₀) 的分母为零。", 0.30),
            ("s11_3", "看例二，H s 已经求好了。右边指数说明 s 零等于 2，", "例 2：H(s) 已求好，由右端得 s₀ = 2，", 0.20),
            ("s11_4", "可一旦把 2 代进去，分母里的 s 减 2 就变成了零，函数值直接趋向无穷！", "但 s = 2 让 (s−2) = 0，函数值趋向无穷！", 0.50),
        ],
    },
    {
        "scene_id": "S12",
        "title": "情况二 · 极点阶数的直觉建立",
        "lead_in": 0.30,
        "tail_pad": 0.80,
        "segments": [
            ("s12_1", "不要慌，应对方法其实非常简单。", "不要慌，应对方法非常简单。", 0.28),
            ("s12_2", "先找出是哪一个因子让分母为零——这里就是 s 减 2。", "先找致零因子：就是这个 (s−2)。", 0.22),
            ("s12_3", "这个致零因子是几次方，就叫 s 零是几阶极点。阶数越高，曲线炸得越陡。", "致零因子是几次方，就是几阶极点（曲线越陡）。", 0.36),
            ("s12_4", "这里 s 减 2 是一次方，所以 s 零等于 2，就是 H s 的一阶极点。", "(s−2) 是一次方，所以 s₀ = 2 是一阶极点。", 0.50),
        ],
    },
    {
        "scene_id": "S13",
        "title": "情况二 · 遮代乘核心演示",
        "lead_in": 0.30,
        "tail_pad": 0.90,
        "segments": [
            ("s13_1", "记住这一句口诀，就能秒杀这类题：遮、代、乘 m 阶乘分之 x 的 m 次方。", "核心口诀：遮 · 代 · 乘 xᵐ / m!。", 0.45),
            ("s13_2", "第一步，遮：把让分母为零的因子 s 减 2 遮住；", "第一步「遮」：遮住致零因子 (s−2)；", 0.36),
            ("s13_3", "第二步，代：把 s 零等于 2 代进剩下的 s 减 1 分之一，算出来是 1；", "第二步「代」：把 s₀=2 代入 1/(s−1)，得 1；", 0.36),
            ("s13_4", "第三步，乘 m 阶乘分之 x 的 m 次方：一阶极点，直接乘以 x；", "第三步「乘」：一阶极点（m=1），直接乘 x；", 0.22),
            ("s13_5", "二阶极点，乘二分之 x 平方；三阶及以上一般很少考，考到了也能照推。", "二阶乘 x²/2；三阶及以上同理可推。", 0.36),
            ("s13_6", "最后别忘了乘上右端原来的 8 倍 e 的 2 x 次方，答案就是 8 x e 的 2 x 次方！", "别忘了乘右端 8e²ˣ，得 y* = 8xe²ˣ！", 0.62),
        ],
    },
    {
        "scene_id": "S14",
        "title": "情况二 · 练一练 2",
        "lead_in": 0.35,
        "tail_pad": 3.00,
        "segments": [
            ("s14_1", "学到这里，大部分题目都能轻松搞定了。再来挑战一题吧！", "大部分题都能搞定了，再来挑战一题！", 0.22),
            ("s14_2", "提示一下：先因式分解，留意 s 零是几阶极点哦。答案在视频最后。", "提示：先因式分解，留意极点阶数！", 0.15),
        ],
    },
    {
        "scene_id": "S15",
        "title": "结尾 · 下集预告",
        "lead_in": 0.35,
        "tail_pad": 0.85,
        "segments": [
            ("s15_1", "第一集的内容就到这里。第二集我们来讲三角函数 sine、cosine，", "第一集就到这里。下集讲三角函数 sin、cos，", 0.18),
            ("s15_2", "以及三角和指数混合的情况，原理一模一样。我们下集见！", "以及三角与指数混合激励。我们下集见！", 0.50),
        ],
    },
    {
        "scene_id": "S16",
        "title": "结尾 · 两题参考答案",
        "lead_in": 0.35,
        "tail_pad": 10.50,
        "segments": [],
    },
]


def fmt_srt_time(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1_000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def decode_to_mono_48k(path: Path) -> np.ndarray:
    tmp_wav = path.with_suffix(".tmp48k.wav")
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(path),
            "-ac", "1", "-ar", str(SR),
            "-c:a", "pcm_f32le",
            str(tmp_wav),
        ],
        check=True,
    )
    data, _ = sf.read(tmp_wav, dtype="float32")
    tmp_wav.unlink(missing_ok=True)
    thr = 0.004
    idx = np.where(np.abs(data) > thr)[0]
    if len(idx) > 0:
        pad_pre = int(SR * 0.03)
        pad_post = int(SR * 0.05)
        s = max(0, int(idx[0]) - pad_pre)
        e = min(len(data), int(idx[-1]) + pad_post)
        data = data[s:e]
    return data


def synth_mimo_tts(
    text: str,
    out_wav: Path,
    api_key: str,
    model: str = MIMO_DEFAULT_MODEL,
    voice: str = MIMO_DEFAULT_VOICE,
    style: str = MIMO_STYLE_PROMPT,
) -> None:
    """Call Xiaomi MiMo-V2.5-TTS OpenAI-compatible endpoint."""
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": style},
            {"role": "assistant", "content": text},
        ],
        "audio": {
            "format": "wav",
            "voice": voice,
        },
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    last_err: Exception | None = None
    for attempt in range(1, 4):
        req = urllib.request.Request(
            MIMO_ENDPOINT,
            data=data,
            method="POST",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "User-Agent": "ForcedResponseVideo/2.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            audio_b64 = body["choices"][0]["message"]["audio"]["data"]
            out_wav.write_bytes(base64.b64decode(audio_b64))
            return
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            last_err = RuntimeError(f"MiMo TTS HTTP {e.code}: {err_body[:600]}")
            if e.code in (401, 403, 400):
                raise last_err from e
        except Exception as e:
            last_err = e
        import time
        time.sleep(1.5 * attempt)
    raise last_err or RuntimeError("MiMo TTS failed")


def estimate_duration(text: str) -> float:
    n_chars = sum(1 for c in text if not c.isspace())
    return max(1.4, n_chars / 4.2 + 0.30)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", default="mimo", choices=["mimo", "silent"])
    parser.add_argument("--model", default=MIMO_DEFAULT_MODEL)
    parser.add_argument("--voice", default=MIMO_DEFAULT_VOICE, help="Female preset: 茉莉 or 冰糖")
    parser.add_argument("--style", default=MIMO_STYLE_PROMPT)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--cache-tag", default="mimo_v25")
    args = parser.parse_args()

    SEG_DIR.mkdir(parents=True, exist_ok=True)
    SCENE_VO_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_TIMING_PATH.parent.mkdir(parents=True, exist_ok=True)

    api_key = os.environ.get("MIMO_API_KEY", "").strip()
    if args.provider == "mimo" and not api_key:
        raise RuntimeError("MIMO_API_KEY is not set in environment!")

    # Probe MiMo TTS quickly before batch synthesis
    if args.provider == "mimo":
        print(f"[MiMo] Using model={args.model}, voice={args.voice}")

    scene_records = []
    global_cursor = 0.0
    srt_entries = []
    srt_idx = 1

    for sc in SCENES:
        sid = sc["scene_id"]
        t_rel = float(sc["lead_in"])
        seg_records = []
        scene_chunks: list[tuple[float, np.ndarray]] = []

        for seg_id, tts_text, caption, pause_after in sc["segments"]:
            if args.provider == "mimo":
                out_file = SEG_DIR / f"{args.cache_tag}_{args.voice}_{seg_id}.wav"
                if args.force or not out_file.exists() or out_file.stat().st_size < 1000:
                    print(f"  [{sid}] MiMo synthesizing {seg_id} ...")
                    synth_mimo_tts(
                        tts_text, out_file, api_key=api_key,
                        model=args.model, voice=args.voice, style=args.style,
                    )
                wav = decode_to_mono_48k(out_file)
                dur = len(wav) / SR
                scene_chunks.append((t_rel, wav))
            else:
                dur = estimate_duration(tts_text)

            seg_start = t_rel
            seg_end = t_rel + dur
            seg_records.append({
                "id": seg_id,
                "start": round(seg_start, 3),
                "end": round(seg_end, 3),
                "duration": round(dur, 3),
                "text": tts_text,
                "caption": caption,
            })
            srt_entries.append((srt_idx, global_cursor + seg_start, global_cursor + seg_end, caption))
            srt_idx += 1
            t_rel = seg_end + float(pause_after)

        scene_dur = round(t_rel + float(sc["tail_pad"]), 3)
        # Write exact scene-local stereo 48kHz WAV (normalized gently!)
        n_samp = max(1, int(math.ceil(scene_dur * SR)))
        sc_buf = np.zeros((n_samp, 2), dtype=np.float32)
        for st_sec, mono in scene_chunks:
            s = int(round(st_sec * SR))
            e = min(n_samp, s + len(mono))
            if e > s:
                sc_buf[s:e, 0] += mono[: e - s]
                sc_buf[s:e, 1] += mono[: e - s]
        sf.write(SCENE_VO_DIR / f"{sid}.wav", sc_buf, SR, subtype="PCM_16")

        scene_records.append({
            "scene_id": sid,
            "title": sc["title"],
            "global_start": round(global_cursor, 3),
            "duration": scene_dur,
            "segments": seg_records,
        })
        global_cursor += scene_dur

    total_duration = round(global_cursor, 3)

    # Consistent overall loudness normalization across ALL scenes
    all_peaks = []
    for sr in scene_records:
        w, _ = sf.read(SCENE_VO_DIR / f"{sr['scene_id']}.wav", dtype="float32")
        all_peaks.append(float(np.max(np.abs(w))))
    g_peak = max(all_peaks) if all_peaks else 0.0
    scale = (0.78 / g_peak) if g_peak > 1e-4 else 1.0

    full_parts = []
    for sr in scene_records:
        p = SCENE_VO_DIR / f"{sr['scene_id']}.wav"
        w, _ = sf.read(p, dtype="float32")
        w = (w * scale).astype(np.float32)
        sf.write(p, w, SR, subtype="PCM_16")
        full_parts.append(w)
    full_vo = np.concatenate(full_parts, axis=0) if full_parts else np.zeros((SR, 2), dtype=np.float32)
    sf.write(VO_WAV_PATH, full_vo, SR, subtype="PCM_16")

    # Save timing.json
    payload = {
        "provider": args.provider,
        "model": args.model if args.provider == "mimo" else args.provider,
        "voice": args.voice if args.provider == "mimo" else args.provider,
        "total_duration": total_duration,
        "scenes": scene_records,
    }
    TIMING_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # Preview SRT (rebuilt exactly from actual MP4 durations in mux_final.py!)
    srt_lines = [
        f"{idx}\n{fmt_srt_time(st)} --> {fmt_srt_time(en)}\n{cap}\n"
        for idx, st, en, cap in srt_entries
    ]
    SRT_PATH.write_text("\n".join(srt_lines), encoding="utf-8")

    md_lines = [
        "# 《强迫响应法 · P1（米黄纸面 v2.0）》时间轴与配音提示表",
        "",
        f"- **总时长**：`{int(total_duration // 60):02d}:{total_duration % 60:05.2f}`（`{total_duration:.2f}s`）",
        f"- **配音引擎**：`{args.provider}`（模型：`{args.model}`，音色：`{args.voice}`）",
        "- **配乐**：无 BGM（纯净人声讲解）",
        "",
        "| 镜号 | 标题 | 全局起始 | 时长 |",
        "| :--- | :--- | ---: | ---: |",
    ]
    for sr in scene_records:
        gs = sr["global_start"]
        md_lines.append(
            f"| {sr['scene_id']} | {sr['title']} | `{int(gs // 60):02d}:{gs % 60:05.2f}` | `{sr['duration']:.2f}s` |"
        )
    DOCS_TIMING_PATH.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(
        f"[DONE] Total duration: {int(total_duration // 60):02d}:{total_duration % 60:05.2f} "
        f"({total_duration:.2f}s), provider={args.provider}, voice={args.voice}, {len(srt_entries)} captions."
    )


if __name__ == "__main__":
    main()
