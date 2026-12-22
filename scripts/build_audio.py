#!/usr/bin/env python3
"""Narration synthesizer, timing generator, and SRT caption builder.

Follows docs/script.md verbatim (S01–S16), honoring every [停 Xs] pause marker
and keeping natural Mandarin math pronunciation for TTS while rendering crisp
Unicode typography in captions.

Outputs:
  build/vo_segments/*.mp3 / *.wav
  build/vo_full.wav                 (48 kHz stereo narration track)
  build/timing.json                 (scene- & segment-level exact timestamps)
  build/forced_response_p1.srt      (clean subtitle track)
  docs/timing_sheet.md              (human-readable cue sheet)
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
import soundfile as sf

SR = 48000
ROOT = Path(__file__).resolve().parents[1]
BUILD_DIR = ROOT / "build"
SEG_DIR = BUILD_DIR / "vo_segments"
TIMING_PATH = BUILD_DIR / "timing.json"
SRT_PATH = BUILD_DIR / "forced_response_p1.srt"
VO_WAV_PATH = BUILD_DIR / "vo_full.wav"
DOCS_TIMING_PATH = ROOT / "docs" / "timing_sheet.md"

# ---------------------------------------------------------------------------
# Complete storyboard narration (S01–S16) faithfully adapted from script.md
# Each segment tuple: (seg_id, tts_text, caption_text, pause_after_sec)
# ---------------------------------------------------------------------------
SCENES: list[dict[str, Any]] = [
    {
        "scene_id": "S01",
        "title": "序幕 · 引言",
        "lead_in": 0.45,
        "tail_pad": 0.70,
        "segments": [
            (
                "s01_1",
                "本期视频将教会你，用两句话轻松求解大部分二阶常系数非齐次微分方程。",
                "本期视频将教会你，用两句话轻松求解大部分二阶常系数非齐次微分方程。",
                0.45,
            ),
            (
                "s01_2",
                "记忆量与计算量都被简化到极致，适用于高数期末、考研数学，与众多需要求解微分方程的专业课。",
                "记忆量与计算量都被简化到极致，适用于高数期末、考研数学，与众多专业课。",
                0.55,
            ),
        ],
    },
    {
        "scene_id": "S02",
        "title": "序幕 · 方法简介",
        "lead_in": 0.35,
        "tail_pad": 0.75,
        "segments": [
            (
                "s02_1",
                "本方法称之为“强迫响应法”，来源于《信号与系统》。",
                "本方法称之为「强迫响应法」，来源于《信号与系统》。",
                0.35,
            ),
            (
                "s02_2",
                "但你只需要有基本的数学知识，会进行简单的虚数计算即可，并不需要了解信号与系统的具体内容，",
                "但你只需要基础微积分与简单虚数运算，无需了解信号与系统的具体内容，",
                0.20,
            ),
            (
                "s02_3",
                "且不会像微分算子法一样有众多公式需要记忆。",
                "且不会像微分算子法一样有众多公式需要记忆。",
                0.55,
            ),
            (
                "s02_4",
                "话不多说，我们进入正片。",
                "话不多说，我们进入正片。",
                0.45,
            ),
        ],
    },
    {
        "scene_id": "S03",
        "title": "第零部分 · 概念界定",
        "lead_in": 0.35,
        "tail_pad": 0.85,
        "segments": [
            (
                "s03_1",
                "强迫响应法通常只用来求解二阶常系数非齐次微分方程的特解。",
                "强迫响应法通常只用来求解二阶常系数非齐次微分方程的特解。",
                0.45,
            ),
            (
                "s03_2",
                "二阶常系数微分方程，即形如 y 的二阶导加 3 y 的一阶导加 2 y 等于 e 的 x 次方：",
                "二阶常系数微分方程，即形如 y'' + 3y' + 2y = eˣ：",
                0.25,
            ),
            (
                "s03_3",
                "二阶，指 y 最高导数二阶；",
                "二阶，指 y 最高导数为二阶；",
                0.22,
            ),
            (
                "s03_4",
                "常系数，指 y 前都是 1、2、3、4 等常数；",
                "常系数，指 y 前都是 1、2、3、4 等常数；",
                0.22,
            ),
            (
                "s03_5",
                "非齐次，指等号右边不是零。",
                "非齐次，指等号右边不为零。",
                0.55,
            ),
            (
                "s03_6",
                "特解加上齐次通解才是方程的全部通解，如果你还不会求通解，建议先去复习通解求法，再来看这个视频。",
                "特解加上齐次通解才是全部通解，如不会求通解建议先复习再观看。",
                0.55,
            ),
        ],
    },
    {
        "scene_id": "S04",
        "title": "第零部分 · 系统函数核心形变",
        "lead_in": 0.35,
        "tail_pad": 1.05,
        "segments": [
            (
                "s04_1",
                "强迫响应法首先要会求微分方程的“系统函数”，学过信号与系统的同学应该很熟悉，没学过也不要紧。",
                "强迫响应法首先要会求「系统函数」，没学过信号与系统也不要紧。",
                0.40,
            ),
            (
                "s04_2",
                "只需要知道，系统函数就是只看方程左边，",
                "只需记住：系统函数只看方程左边，",
                0.22,
            ),
            (
                "s04_3",
                "把 y 的二阶导变成 s 的平方，",
                "把 y'' 变成 s²，",
                0.16,
            ),
            (
                "s04_4",
                "y 的一阶导变成 s，",
                "y' 变成 s，",
                0.16,
            ),
            (
                "s04_5",
                "y 变成 1，",
                "y 变成 1，",
                0.22,
            ),
            (
                "s04_6",
                "再挪到分母，分子上放个 1，",
                "再挪到分母，分子上放个 1，",
                0.25,
            ),
            (
                "s04_7",
                "我们尽量把分母做因式分解，就得到了系统函数。",
                "尽量把分母做因式分解，就得到了系统函数。",
                0.40,
            ),
            (
                "s04_8",
                "这是一个关于 s 的函数，通常写作 H s。",
                "这是一个关于 s 的函数，通常写作 H(s)。",
                0.65,
            ),
        ],
    },
    {
        "scene_id": "S05",
        "title": "第零部分 · 例 0 练习与留白",
        "lead_in": 0.35,
        "tail_pad": 3.55,  # 3.0s silent thinking pause + smooth cushion
        "segments": [
            (
                "s05_1",
                "好，那现在请你暂停视频，试着写一下这个微分方程的系统函数 H s 吧。",
                "好，现在请暂停视频，试着写出这个微分方程的系统函数 H(s) 吧。",
                0.10,
            ),
        ],
    },
    {
        "scene_id": "S06",
        "title": "第零部分 · 例 0 解析",
        "lead_in": 0.30,
        "tail_pad": 0.90,
        "segments": [
            (
                "s06_1",
                "好的，现在来讲解一下。忽略方程右边，",
                "好的，现在来讲解一下。忽略方程右边，",
                0.22,
            ),
            (
                "s06_2",
                "把 y 的二阶导变 s 平方，负 5 y 一阶导变负 5 s，6 y 变 6，放在分母，",
                "把 y'' 变 s²，-5y' 变 -5s，6y 变 6，放在分母，",
                0.25,
            ),
            (
                "s06_3",
                "因式分解后为 s 减 2 乘 s 减 3 分之一。",
                "因式分解后为 1 / [(s−2)(s−3)]。",
                0.55,
            ),
            (
                "s06_4",
                "有了 H s，我们就可以通关几乎所有的二阶常系数非齐次微分方程的特解了，接下来讲具体的做法。",
                "有了 H(s)，就能通关几乎所有二阶常系数非齐次微分方程的特解了。",
                0.50,
            ),
        ],
    },
    {
        "scene_id": "S07",
        "title": "情况一 · 引入与第一步",
        "lead_in": 0.35,
        "tail_pad": 0.75,
        "segments": [
            (
                "s07_1",
                "第一种情况：方程右边是 e 的 s 零 x 次方，且 H s 零存在时。",
                "第一种情况：方程右边是 e^(s₀x)，且 H(s₀) 存在时。",
                0.50,
            ),
            (
                "s07_2",
                "我们来看例 1。先求 H s，只看方程左边，y 的二阶导变 s 平方，y 的一阶导变 s，y 变 1，放分母。",
                "来看例 1：只看左边，y''→s²、y'→s、y→1，放到分母。",
                0.28,
            ),
            (
                "s07_3",
                "这个在实数范围内无法因式分解，故直接这样就好。",
                "这个在实数范围内无法因式分解，直接保留即可。",
                0.45,
            ),
        ],
    },
    {
        "scene_id": "S08",
        "title": "情况一 · 核心法则呈现",
        "lead_in": 0.30,
        "tail_pad": 0.90,
        "segments": [
            (
                "s08_1",
                "求出 H s 后，就到了最关键的一步了。",
                "求出 H(s) 后，就到了最关键的一步了。",
                0.32,
            ),
            (
                "s08_2",
                "看方程的右边，如果方程右边是 e 上面一个常数 s 零乘 x 的形式，",
                "看方程右边，若是 e^(s₀x) 的形式，",
                0.22,
            ),
            (
                "s08_3",
                "那么，把这个常数 s 零代入 H s，",
                "就把常数 s₀ 代入 H(s)，",
                0.22,
            ),
            (
                "s08_4",
                "算出来的 H s 零乘到方程右边的 e 的 s 零 x 次方前面，就直接是答案。",
                "算出的 H(s₀) 乘到 e^(s₀x) 前面，就直接是答案。",
                0.65,
            ),
        ],
    },
    {
        "scene_id": "S09",
        "title": "情况一 · 例 1 手把手代入",
        "lead_in": 0.30,
        "tail_pad": 0.95,
        "segments": [
            (
                "s09_1",
                "光说可能不太好理解，接下来手把手带你做一下就好了。",
                "光说可能不太好理解，手把手带你做一遍就好了。",
                0.32,
            ),
            (
                "s09_2",
                "先看方程右边，是 e 上面一个负 x，那么常数 s 零就是负 1。",
                "看右边是 e⁻ˣ，所以常数 s₀ = −1。",
                0.42,
            ),
            (
                "s09_3",
                "把 H s 里的 s 换成负 1，得到 H 负 1 就是 1。",
                "把 H(s) 中的 s 换成 −1，算得 H(−1) = 1。",
                0.38,
            ),
            (
                "s09_4",
                "把 H 负 1 直接乘到 e 的负 x 次方前面，得到答案就是 e 的负 x 次方。",
                "把 H(−1) 乘到 e⁻ˣ 前面，答案就是 y* = e⁻ˣ。",
                0.65,
            ),
        ],
    },
    {
        "scene_id": "S10",
        "title": "情况一 · 练一练 1",
        "lead_in": 0.35,
        "tail_pad": 3.00,
        "segments": [
            (
                "s10_1",
                "简单吧？没有听懂的同学可以再看一遍哦，听懂的同学可以尝试做一下这道题目，答案会放在视频的最后面。",
                "简单吧？可以试着做一下这道练一练，答案放在视频最后面。",
                0.15,
            ),
        ],
    },
    {
        "scene_id": "S11",
        "title": "情况二 · 引入与矛盾暴露",
        "lead_in": 0.35,
        "tail_pad": 0.80,
        "segments": [
            (
                "s11_1",
                "第二种情况：方程右边是 e 的 s 零 x 次方，但 H s 零不存在时。",
                "第二种情况：方程右边是 e^(s₀x)，但 H(s₀) 不存在时。",
                0.45,
            ),
            (
                "s11_2",
                "第一种情况实在太过简单，出题人就想着故意恶心你一下。我们想算 H s 零，他就故意让 H s 零不存在。",
                "第一种情况太简单，出题人就会故意让 H(s₀) 不存在。",
                0.35,
            ),
            (
                "s11_3",
                "例如这一题，H s 我已经帮你求好了。我们看方程右边，得出 s 零是 2，",
                "例如这一题，看方程右边得出 s₀ = 2，",
                0.22,
            ),
            (
                "s11_4",
                "发现 s 等于 2 时，H s 分母是 0，所以 H s 零不存在。",
                "发现 s = 2 时分母为 0，所以 H(2) 不存在。",
                0.55,
            ),
        ],
    },
    {
        "scene_id": "S12",
        "title": "情况二 · 极点阶数的直觉建立",
        "lead_in": 0.30,
        "tail_pad": 0.85,
        "segments": [
            (
                "s12_1",
                "欸不要慌，这种情况我们也有应对之策，而且非常简单。",
                "不要慌，这种情况我们也有应对之策，而且非常简单。",
                0.32,
            ),
            (
                "s12_2",
                "我们先看，H s 里面，是哪一个因子让 H s 零不存在的呀？是 s 减 2 对吧。",
                "先看 H(s) 里哪一个因子让分母为零？是 (s−2)。",
                0.25,
            ),
            (
                "s12_3",
                "这时候我们盯这个因子是几次方，让 H s 零分母为零的这个因子是几次方，就叫 s 零是几阶极点。",
                "这个致零因子是几次方，就叫 s₀ 是几阶极点。",
                0.40,
            ),
            (
                "s12_4",
                "我们可以看到 s 减 2 是一次方，那么，这一题 e 上面的 s 零，也就是 2，是 H s 的一阶极点。",
                "(s−2) 是一次方，所以 s₀ = 2 是 H(s) 的一阶极点。",
                0.55,
            ),
        ],
    },
    {
        "scene_id": "S13",
        "title": "情况二 · 遮代乘核心演示",
        "lead_in": 0.30,
        "tail_pad": 1.00,
        "segments": [
            (
                "s13_1",
                "学会找极点阶次之后，我们记住一句话，就可以秒杀这类题目：遮，代，乘 m 的阶乘分之 x 的 m 次方。",
                "记住这句话就能秒杀：遮 · 代 · 乘 xᵐ / m!。",
                0.50,
            ),
            (
                "s13_2",
                "“遮”，是指遮住让 H s 零分母为零的这个因子，比如这里我们把 s 减 2 给遮住；",
                "「遮」：遮住致零因子，这里把 (s−2) 遮住；",
                0.40,
            ),
            (
                "s13_3",
                "“代”，是把 s 零代入遮完之后剩下的这一部分，在这一题里就是把 2 代进剩下的 s 减 1 分之一；",
                "「代」：把 s₀=2 代入剩下的 1/(s−1)，得 1；",
                0.40,
            ),
            (
                "s13_4",
                "“乘 m 阶乘分之 x 的 m 次方”中的 m 就是极点阶数，一般考个一阶，一阶的话就是乘以 x；",
                "「乘 xᵐ/m!」中 m 是极点阶数：一阶乘 x；",
                0.24,
            ),
            (
                "s13_5",
                "二阶就算难题了，二阶就是乘二分之 x 平方；三阶及以上可以自己继续推，也可以直接撕了这张试卷。",
                "二阶乘 x²/2；三阶及以上可继续推，也可直接放弃。",
                0.42,
            ),
            (
                "s13_6",
                "在这一题里，s 减 2 是一次方，所以是一阶极点，前面乘 x，最后别忘了再乘上方程右边的 8 倍 e 的 2 x 次方。",
                "本题是一阶极点，前面乘 x，再乘右边的 8e²ˣ，得 y* = 8xe²ˣ。",
                0.70,
            ),
        ],
    },
    {
        "scene_id": "S14",
        "title": "情况二 · 练一练 2",
        "lead_in": 0.35,
        "tail_pad": 3.00,
        "segments": [
            (
                "s14_1",
                "这就是 H s 零不存在的解法，学到这里就可以解决大部分题目了。现在再来试试自己做一题吧！",
                "这就是 H(s₀) 不存在的解法，再来试试自己做一题吧！",
                0.25,
            ),
            (
                "s14_2",
                "注意看这一题的 s 零是几阶极点哦，同样答案会放在视频的最后。",
                "注意看这一题的 s₀ 是几阶极点，答案在视频最后。",
                0.15,
            ),
        ],
    },
    {
        "scene_id": "S15",
        "title": "结尾 · 下集预告",
        "lead_in": 0.35,
        "tail_pad": 0.90,
        "segments": [
            (
                "s15_1",
                "好的，第一集的内容就这么多。接下来第二集则是方程右边是三角函数 sine、cosine，",
                "第一集就到这里。第二集讲解三角函数 sin、cos，",
                0.18,
            ),
            (
                "s15_2",
                "甚至三角函数和指数函数混合的情况，原理上和这一集一模一样。我们下集见。",
                "以及三角与指数混合激励，原理一模一样。我们下集见。",
                0.55,
            ),
        ],
    },
    {
        "scene_id": "S16",
        "title": "结尾 · 两题参考答案",
        "lead_in": 0.35,
        "tail_pad": 10.50,  # ~6s progressive write + ~4.5s calm final hold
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
    """Decode any audio file (mp3/wav/ogg) to float32 mono 48 kHz using ffmpeg."""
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
    # Trim very long trailing/leading digital silence cleanly
    thr = 0.004
    idx = np.where(np.abs(data) > thr)[0]
    if len(idx) > 0:
        pad_pre = int(SR * 0.04)
        pad_post = int(SR * 0.07)
        s = max(0, int(idx[0]) - pad_pre)
        e = min(len(data), int(idx[-1]) + pad_post)
        data = data[s:e]
    return data


async def synth_edge_tts(text: str, out_mp3: Path, voice: str, rate: str, pitch: str) -> None:
    import edge_tts
    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
    await comm.save(str(out_mp3))


def synth_espeak(text: str, out_wav: Path, speed: int = 158) -> None:
    subprocess.run(
        ["espeak-ng", "-v", "zh", "-s", str(speed), "-w", str(out_wav), text],
        check=True,
    )


def estimate_duration(text: str) -> float:
    # Comfortable Mandarin teaching pace (~4.1 chars/sec)
    n_chars = sum(1 for c in text if not c.isspace())
    return max(1.6, n_chars / 4.1 + 0.35)


def build_all(args: argparse.Namespace) -> None:
    SEG_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_TIMING_PATH.parent.mkdir(parents=True, exist_ok=True)

    provider = args.provider
    if provider == "auto":
        # Probe edge-tts quickly
        try:
            import edge_tts  # noqa: F401
            test_path = SEG_DIR / "_probe.mp3"
            asyncio.run(synth_edge_tts("你好", test_path, args.voice, args.rate, args.pitch))
            if test_path.exists() and test_path.stat().st_size > 500:
                provider = "edge"
                print(f"[TTS] Using edge-tts ({args.voice}, rate={args.rate})")
            test_path.unlink(missing_ok=True)
        except Exception as e:
            print(f"[TTS] edge-tts unavailable ({e}); falling back to 'silent' estimate.")
            provider = "silent"

    scene_records = []
    global_cursor = 0.0
    audio_chunks: list[tuple[float, np.ndarray]] = []
    srt_entries: list[tuple[int, float, float, str]] = []
    srt_idx = 1

    for sc in SCENES:
        sid = sc["scene_id"]
        t_rel = float(sc["lead_in"])
        seg_records = []

        for seg_id, tts_text, caption, pause_after in sc["segments"]:
            if provider == "edge":
                out_file = SEG_DIR / f"{seg_id}.mp3"
                if args.force or not out_file.exists() or out_file.stat().st_size < 500:
                    print(f"  [{sid}] Synthesizing {seg_id} ...")
                    asyncio.run(synth_edge_tts(tts_text, out_file, args.voice, args.rate, args.pitch))
                wav = decode_to_mono_48k(out_file)
                dur = len(wav) / SR
                audio_chunks.append((global_cursor + t_rel, wav))
            elif provider == "espeak":
                out_file = SEG_DIR / f"{seg_id}.wav"
                synth_espeak(tts_text, out_file)
                wav = decode_to_mono_48k(out_file)
                dur = len(wav) / SR
                audio_chunks.append((global_cursor + t_rel, wav))
            elif provider == "piper":
                raise RuntimeError("Use --provider edge, espeak, or silent (or plug in custom voice wavs).")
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
            srt_entries.append((
                srt_idx,
                global_cursor + seg_start,
                global_cursor + seg_end + min(0.18, pause_after * 0.5),
                caption,
            ))
            srt_idx += 1
            t_rel = seg_end + float(pause_after)

        scene_dur = t_rel + float(sc["tail_pad"])
        scene_records.append({
            "scene_id": sid,
            "title": sc["title"],
            "global_start": round(global_cursor, 3),
            "duration": round(scene_dur, 3),
            "segments": seg_records,
        })
        global_cursor += scene_dur

    total_duration = round(global_cursor, 3)

    # Write timing.json
    payload = {
        "provider": provider,
        "voice": args.voice if provider == "edge" else provider,
        "total_duration": total_duration,
        "scenes": scene_records,
    }
    TIMING_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # Write full VO WAV (48 kHz stereo)
    total_samples = int(math.ceil((total_duration + 0.5) * SR))
    vo_buf = np.zeros((total_samples, 2), dtype=np.float32)
    for start_sec, mono in audio_chunks:
        s = int(start_sec * SR)
        e = min(total_samples, s + len(mono))
        if e > s:
            chunk = mono[: e - s]
            vo_buf[s:e, 0] += chunk
            vo_buf[s:e, 1] += chunk

    # Peak normalize VO gently to -3 dBFS if present
    peak = float(np.max(np.abs(vo_buf)))
    if peak > 1e-4:
        vo_buf = vo_buf / peak * 0.72
    sf.write(VO_WAV_PATH, vo_buf[: int(math.ceil(total_duration * SR))], SR, subtype="PCM_16")

    # Write SRT
    srt_lines = []
    for idx, st, en, cap in srt_entries:
        srt_lines.append(f"{idx}\n{fmt_srt_time(st)} --> {fmt_srt_time(en)}\n{cap}\n")
    SRT_PATH.write_text("\n".join(srt_lines), encoding="utf-8")

    # Write readable timing sheet
    md_lines = [
        "# 《强迫响应法 · P1》时间轴与配音提示表",
        "",
        f"- **总时长**：`{int(total_duration // 60):02d}:{total_duration % 60:05.2f}`（`{total_duration:.2f}s`）",
        f"- **配音引擎**：`{provider}` ({args.voice if provider == 'edge' else 'N/A'})",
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
        f"({total_duration:.2f}s), provider={provider}, {len(srt_entries)} captions."
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", default="auto", choices=["auto", "edge", "espeak", "silent"])
    parser.add_argument("--voice", default="zh-CN-YunxiNeural")
    parser.add_argument("--rate", default="-6%")     # calm, gentle, unhurried tutor pace
    parser.add_argument("--pitch", default="-1Hz")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    build_all(args)


if __name__ == "__main__":
    main()
