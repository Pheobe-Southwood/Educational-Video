#!/usr/bin/env python3
"""Narration synthesizer v3.0 — Xiaomi MiMo-V2.5-TTS lively ACG female voice (`冰糖`).

Key v3.0 guarantees:
1. 100% VERBATIM caption-to-narration match: every caption matches the exact
   spoken phrase word-for-word (only math notation is written as clean Unicode symbols).
2. Energetic, sweet, lively anime-senpai style via `mimo-v2.5-tts` preset `冰糖`
   + natural-language ACG style prompt + `(活泼 清亮 甜美)` inline style tag.
3. Brisk, engaging pace via style direction + pitch-preserving `atempo` speedup
   + tightened natural pauses.
"""

from __future__ import annotations

import argparse
import base64
import json
import math
import os
import subprocess
import time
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
MIMO_DEFAULT_VOICE = "冰糖"  # Bright, youthful, lively Chinese female preset
MIMO_STYLE_PROMPT = (
    "用元气满满、清脆甜美、灵动活泼的二次元少女学姐口吻讲解数学，"
    "声音明亮轻盈、富有朝气和笑意，像B站超受欢迎的二次元知识区UP主一样亲切有活力。"
    "语速偏快、节奏明快干脆、吐字清晰灵巧，不要慢吞吞，不要播音腔，不要机械感。"
)
MIMO_INLINE_TAG = "(活泼 清亮 甜美)"

# ---------------------------------------------------------------------------
# Verbatim 1-to-1 phrase segments (S01–S16):
# caption_text matches tts_text WORD-FOR-WORD (only math rendered in Unicode!)
# ---------------------------------------------------------------------------
SCENES: list[dict[str, Any]] = [
    {
        "scene_id": "S01",
        "title": "序幕 · 引言",
        "lead_in": 0.22,
        "tail_pad": 0.38,
        "segments": [
            ("s01_1a", "本期视频将教会你，", "本期视频将教会你，", 0.08),
            ("s01_1b", "用两句话轻松求解大部分二阶常系数非齐次微分方程。", "用两句话轻松求解大部分二阶常系数非齐次微分方程。", 0.22),
            ("s01_2a", "记忆量与计算量都被简化到极致，", "记忆量与计算量都被简化到极致，", 0.10),
            ("s01_2b", "适用于高数期末、考研数学，与众多需要求解微分方程的专业课。", "适用于高数期末、考研数学，与众多需要求解微分方程的专业课。", 0.28),
        ],
    },
    {
        "scene_id": "S02",
        "title": "序幕 · 方法简介",
        "lead_in": 0.20,
        "tail_pad": 0.38,
        "segments": [
            ("s02_1", "本方法称之为强迫响应法，来源于信号与系统。", "本方法称之为「强迫响应法」，来源于《信号与系统》。", 0.18),
            ("s02_2a", "但你只需要有基本的数学知识，会进行简单的虚数计算即可，", "但你只需要有基本的数学知识，会进行简单的虚数计算即可，", 0.08),
            ("s02_2b", "并不需要了解信号与系统的具体内容，", "并不需要了解《信号与系统》的具体内容，", 0.10),
            ("s02_3", "且不会像微分算子法一样，有众多公式需要记忆。", "且不会像微分算子法一样，有众多公式需要记忆。", 0.24),
            ("s02_4", "话不多说，我们进入正片！", "话不多说，我们进入正片！", 0.22),
        ],
    },
    {
        "scene_id": "S03",
        "title": "第零部分 · 概念界定",
        "lead_in": 0.20,
        "tail_pad": 0.42,
        "segments": [
            ("s03_1", "强迫响应法通常只用来求解二阶常系数非齐次微分方程的特解。", "强迫响应法通常只用来求解二阶常系数非齐次微分方程的特解。", 0.22),
            ("s03_2", "二阶常系数微分方程，即形如 y 的二阶导加 3 y 的一阶导加 2 y 等于 e 的 x 次方：", "二阶常系数微分方程，即形如 y'' + 3y' + 2y = eˣ：", 0.14),
            ("s03_3", "二阶，指 y 的最高导数是二阶；", "二阶，指 y 的最高导数是二阶；", 0.12),
            ("s03_4", "常系数，指 y 前面都是 1、2、3、4 等常数；", "常系数，指 y 前面都是 1、2、3、4 等常数；", 0.12),
            ("s03_5", "非齐次，指等号右边不是零。", "非齐次，指等号右边不是零。", 0.24),
            ("s03_6a", "特解加上齐次通解才是方程的全部通解，", "特解加上齐次通解才是方程的全部通解，", 0.10),
            ("s03_6b", "如果你还不会求通解，建议先去复习通解求法，再来看这个视频。", "如果你还不会求通解，建议先去复习通解求法，再来看这个视频。", 0.25),
        ],
    },
    {
        "scene_id": "S04",
        "title": "第零部分 · 系统函数核心形变",
        "lead_in": 0.20,
        "tail_pad": 0.50,
        "segments": [
            ("s04_1", "强迫响应法首先要会求微分方程的系统函数，没学过信号与系统也不要紧。", "强迫响应法首先要会求微分方程的「系统函数」，没学过信号与系统也不要紧。", 0.18),
            ("s04_2", "只需要知道，系统函数就是只看方程左边，", "只需要知道，系统函数就是只看方程左边，", 0.12),
            ("s04_3", "把 y 的二阶导变成 s 平方，", "把 y'' 变成 s²，", 0.10),
            ("s04_4", "y 的一阶导变成 s，", "y' 变成 s，", 0.10),
            ("s04_5", "y 变成 1，", "y 变成 1，", 0.12),
            ("s04_6", "再挪到分母，分子上放个 1，", "再挪到分母，分子上放个 1，", 0.14),
            ("s04_7", "我们尽量把分母做因式分解，就得到了系统函数。", "我们尽量把分母做因式分解，就得到了系统函数。", 0.20),
            ("s04_8", "这是一个关于 s 的函数，通常写作 H s。", "这是一个关于 s 的函数，通常写作 H(s)。", 0.30),
        ],
    },
    {
        "scene_id": "S05",
        "title": "第零部分 · 例 0 练习与留白",
        "lead_in": 0.20,
        "tail_pad": 3.30,  # accommodates 3.0s countdown bar cleanly
        "segments": [
            ("s05_1", "好，那现在请你暂停视频，试着写一下这个微分方程的系统函数 H s 吧！", "好，那现在请你暂停视频，试着写一下这个微分方程的系统函数 H(s) 吧！", 0.08),
        ],
    },
    {
        "scene_id": "S06",
        "title": "第零部分 · 例 0 解析",
        "lead_in": 0.18,
        "tail_pad": 0.45,
        "segments": [
            ("s06_1", "好的，现在来讲解一下。忽略方程右边，", "好的，现在来讲解一下。忽略方程右边，", 0.12),
            ("s06_2a", "把 y 的二阶导变 s 平方，", "把 y'' 变 s²，", 0.08),
            ("s06_2b", "负 5 y 的一阶导变负 5 s，", "−5y' 变 −5s，", 0.08),
            ("s06_2c", "加 6 y 变 6，放在分母，", "+6y 变 6，放在分母，", 0.14),
            ("s06_3", "因式分解后为 s 减 2 乘 s 减 3 分之一。", "因式分解后为 1 / [(s−2)(s−3)]。", 0.24),
            ("s06_4", "有了 H s，我们就可以通关几乎所有的二阶常系数非齐次微分方程的特解了！", "有了 H(s)，我们就可以通关几乎所有的二阶常系数非齐次微分方程的特解了！", 0.24),
        ],
    },
    {
        "scene_id": "S07",
        "title": "情况一 · 引入与第一步",
        "lead_in": 0.20,
        "tail_pad": 0.35,
        "segments": [
            ("s07_1", "第一种情况：方程右边是 e 的 s 零 x 次方，且 H s 零存在时。", "第一种情况：方程右边是 eˢ⁰ˣ，且 H(s₀) 存在时。", 0.24),
            ("s07_2", "我们来看例一，先求 H s，只看方程左边，替换后放分母。", "我们来看例 1，先求 H(s)，只看方程左边，替换后放分母。", 0.14),
            ("s07_3", "这个在实数范围内无法因式分解，故直接这样就好。", "这个在实数范围内无法因式分解，故直接这样就好。", 0.22),
        ],
    },
    {
        "scene_id": "S08",
        "title": "情况一 · 核心法则呈现",
        "lead_in": 0.18,
        "tail_pad": 0.45,
        "segments": [
            ("s08_1", "求出 H s 后，就到了最关键的一步了。", "求出 H(s) 后，就到了最关键的一步了。", 0.14),
            ("s08_2", "看方程的右边，如果是 e 上面一个常数 s 零乘 x 的形式，", "看方程的右边，如果是 e 上面一个常数 s₀ 乘 x 的形式，", 0.10),
            ("s08_3", "那么，就把这个常数 s 零代入 H s，", "那么，就把这个常数 s₀ 代入 H(s)，", 0.10),
            ("s08_4", "算出来的 H s 零乘到方程右边的 e 的 s 零 x 次方前面，就直接是答案！", "算出来的 H(s₀) 乘到方程右边的 eˢ⁰ˣ 前面，就直接是答案！", 0.28),
        ],
    },
    {
        "scene_id": "S09",
        "title": "情况一 · 例 1 手把手代入",
        "lead_in": 0.18,
        "tail_pad": 0.45,
        "segments": [
            ("s09_1", "接下来手把手带你做一下例一。", "接下来手把手带你做一下例 1。", 0.14),
            ("s09_2", "先看方程右边，是 e 上面一个负 x，那么常数 s 零就是负 1。", "先看方程右边，是 e⁻ˣ，那么常数 s₀ 就是 −1。", 0.18),
            ("s09_3a", "把负 1 代进 H s 里每一个 s 的位置，", "把 −1 代进 H(s) 里每一个 s 的位置，", 0.08),
            ("s09_3b", "分母是 1 减 1 加 1，得到 H 负 1 就是 1。", "分母是 1 − 1 + 1，得到 H(−1) 就是 1。", 0.18),
            ("s09_4", "把 H 负 1 乘到 e 的负 x 次方前面，答案就是 e 的负 x 次方！", "把 H(−1) 乘到 e⁻ˣ 前面，答案就是 e⁻ˣ！", 0.28),
        ],
    },
    {
        "scene_id": "S10",
        "title": "情况一 · 练一练 1",
        "lead_in": 0.20,
        "tail_pad": 1.90,
        "segments": [
            ("s10_1", "简单吧？听懂的同学可以暂停做一下这道题目，答案会放在视频最后面！", "简单吧？听懂的同学可以暂停做一下这道题目，答案会放在视频最后面！", 0.10),
        ],
    },
    {
        "scene_id": "S11",
        "title": "情况二 · 引入与矛盾暴露",
        "lead_in": 0.20,
        "tail_pad": 0.40,
        "segments": [
            ("s11_1", "第二种情况：方程右边是 e 的 s 零 x 次方，但 H s 零不存在时。", "第二种情况：方程右边是 eˢ⁰ˣ，但 H(s₀) 不存在时。", 0.22),
            ("s11_2", "第一种情况太过简单，出题人就会故意让 H s 零不存在。", "第一种情况太过简单，出题人就会故意让 H(s₀) 不存在。", 0.16),
            ("s11_3", "看例二，H s 已经求好了，看方程右边得出 s 零是 2，", "看例 2，H(s) 已经求好了，看方程右边得出 s₀ 是 2，", 0.10),
            ("s11_4", "发现 s 等于 2 时分母是 0，函数值趋向无穷，所以 H 2 不存在。", "发现 s = 2 时分母是 0，函数值趋向无穷，所以 H(2) 不存在。", 0.26),
        ],
    },
    {
        "scene_id": "S12",
        "title": "情况二 · 极点阶数的直觉建立",
        "lead_in": 0.18,
        "tail_pad": 0.42,
        "segments": [
            ("s12_1", "不要慌，这种情况应对方法也非常简单。", "不要慌，这种情况应对方法也非常简单。", 0.14),
            ("s12_2", "先看 H s 里面，是哪一个因子让分母为零？是 s 减 2 对吧。", "先看 H(s) 里面，是哪一个因子让分母为零？是 (s−2) 对吧。", 0.12),
            ("s12_3", "这个致零因子是几次方，就叫 s 零是几阶极点，阶数越高曲线冲得越陡。", "这个致零因子是几次方，就叫 s₀ 是几阶极点，阶数越高曲线冲得越陡。", 0.18),
            ("s12_4", "这里 s 减 2 是一次方，所以 s 零等于 2 是 H s 的一阶极点。", "这里 (s−2) 是一次方，所以 s₀ = 2 是 H(s) 的一阶极点。", 0.25),
        ],
    },
    {
        "scene_id": "S13",
        "title": "情况二 · 遮代乘核心演示",
        "lead_in": 0.18,
        "tail_pad": 0.48,
        "segments": [
            ("s13_1", "记住一句话就能秒杀这类题：遮、代、乘 m 阶乘分之 x 的 m 次方！", "记住一句话就能秒杀这类题：遮、代、乘 xᵐ/m!！", 0.24),
            ("s13_2", "遮，是指遮住让分母为零的因子，这里把 s 减 2 遮住；", "「遮」，是指遮住让分母为零的因子，这里把 (s−2) 遮住；", 0.18),
            ("s13_3", "代，是把 s 零等于 2 代进剩下的 s 减 1 分之一，算出来是 1；", "「代」，是把 s₀ = 2 代进剩下的 1/(s−1)，算出来是 1；", 0.18),
            ("s13_4", "乘 m 阶乘分之 x 的 m 次方中的 m 是极点阶数，一阶就直接乘 x；", "「乘 xᵐ/m!」中的 m 是极点阶数，一阶就直接乘 x；", 0.12),
            ("s13_5", "二阶乘二分之 x 平方；三阶及以上一般很少考，也可以自己继续推。", "二阶乘 x²/2；三阶及以上一般很少考，也可以自己继续推。", 0.18),
            ("s13_6", "最后别忘了再乘上方程右边的 8 e 的 2 x 次方，答案就是 8 x e 的 2 x 次方！", "最后别忘了再乘上方程右边的 8e²ˣ，答案就是 8xe²ˣ！", 0.30),
        ],
    },
    {
        "scene_id": "S14",
        "title": "情况二 · 练一练 2",
        "lead_in": 0.20,
        "tail_pad": 1.90,
        "segments": [
            ("s14_1", "学到这里就可以解决大部分题目了，再来试试自己做一题吧！", "学到这里就可以解决大部分题目了，再来试试自己做一题吧！", 0.12),
            ("s14_2", "注意看这一题的 s 零是几阶极点哦，答案同样在视频最后。", "注意看这一题的 s₀ 是几阶极点哦，答案同样在视频最后。", 0.10),
        ],
    },
    {
        "scene_id": "S15",
        "title": "结尾 · 下集预告",
        "lead_in": 0.20,
        "tail_pad": 0.42,
        "segments": [
            ("s15_1", "好的，第一集的内容就这么多。第二集我们讲三角函数 sine、cosine，", "好的，第一集的内容就这么多。第二集我们讲三角函数 sin、cos，", 0.10),
            ("s15_2", "以及三角函数和指数函数混合的情况，原理一模一样，我们下集见！", "以及三角函数和指数函数混合的情况，原理一模一样，我们下集见！", 0.25),
        ],
    },
    {
        "scene_id": "S16",
        "title": "结尾 · 两题参考答案",
        "lead_in": 0.20,
        "tail_pad": 7.60,
        "segments": [],
    },
]


def fmt_srt_time(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1_000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def decode_and_speedup_48k(path: Path, tempo: float = 1.10) -> np.ndarray:
    """Decode to mono 48 kHz with high-quality pitch-preserving tempo speedup."""
    tmp_wav = path.with_suffix(".tmp48k.wav")
    af = f"atempo={tempo:.3f}" if abs(tempo - 1.0) > 0.01 else "anull"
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
    # Trim leading/trailing dead air cleanly so caption onset == speech onset!
    thr = 0.005
    idx = np.where(np.abs(data) > thr)[0]
    if len(idx) > 0:
        pad_pre = int(SR * 0.015)
        pad_post = int(SR * 0.030)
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
    inline_tag: str = MIMO_INLINE_TAG,
) -> None:
    """Call Xiaomi MiMo-V2.5-TTS with lively ACG female style direction."""
    tagged_text = f"{inline_tag}{text}" if inline_tag and not text.startswith(("(", "（")) else text
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": style},
            {"role": "assistant", "content": tagged_text},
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
                "User-Agent": "ForcedResponseVideo/3.0",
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
        time.sleep(1.5 * attempt)
    raise last_err or RuntimeError("MiMo TTS failed")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--provider", default="mimo", choices=["mimo", "silent"])
    parser.add_argument("--model", default=MIMO_DEFAULT_MODEL)
    parser.add_argument("--voice", default=MIMO_DEFAULT_VOICE)
    parser.add_argument("--tempo", type=float, default=1.10)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--cache-tag", default="mimo_v3_acg")
    args = parser.parse_args()

    SEG_DIR.mkdir(parents=True, exist_ok=True)
    SCENE_VO_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_TIMING_PATH.parent.mkdir(parents=True, exist_ok=True)

    api_key = os.environ.get("MIMO_API_KEY", "").strip()
    if args.provider == "mimo" and not api_key:
        raise RuntimeError("MIMO_API_KEY is not set in environment!")

    print(f"[MiMo v3.0] model={args.model}, voice={args.voice}, tempo={args.tempo:.2f}x (lively ACG)")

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
                    print(f"  [{sid}] Synthesizing {seg_id} ...")
                    synth_mimo_tts(
                        tts_text, out_file, api_key=api_key,
                        model=args.model, voice=args.voice,
                    )
                wav = decode_and_speedup_48k(out_file, tempo=args.tempo)
                dur = len(wav) / SR
                scene_chunks.append((t_rel, wav))
            else:
                dur = max(1.2, sum(1 for c in tts_text if not c.isspace()) / 5.4 + 0.15)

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

    # Consistent loudness normalization across ALL scenes
    all_peaks = []
    for sr in scene_records:
        w, _ = sf.read(SCENE_VO_DIR / f"{sr['scene_id']}.wav", dtype="float32")
        all_peaks.append(float(np.max(np.abs(w))))
    g_peak = max(all_peaks) if all_peaks else 0.0
    scale = (0.80 / g_peak) if g_peak > 1e-4 else 1.0

    full_parts = []
    for sr in scene_records:
        p = SCENE_VO_DIR / f"{sr['scene_id']}.wav"
        w, _ = sf.read(p, dtype="float32")
        w = (w * scale).astype(np.float32)
        sf.write(p, w, SR, subtype="PCM_16")
        full_parts.append(w)
    sf.write(VO_WAV_PATH, np.concatenate(full_parts, axis=0), SR, subtype="PCM_16")

    TIMING_PATH.write_text(
        json.dumps(
            {
                "provider": args.provider,
                "model": args.model,
                "voice": args.voice,
                "tempo": args.tempo,
                "total_duration": total_duration,
                "scenes": scene_records,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    srt_lines = [
        f"{idx}\n{fmt_srt_time(st)} --> {fmt_srt_time(en)}\n{cap}\n"
        for idx, st, en, cap in srt_entries
    ]
    SRT_PATH.write_text("\n".join(srt_lines), encoding="utf-8")

    md_lines = [
        "# 《强迫响应法 · P1（v3.0 元气二次元版）》时间轴与配音提示表",
        "",
        f"- **总时长**：`{int(total_duration // 60):02d}:{total_duration % 60:05.2f}`（`{total_duration:.2f}s`）",
        f"- **配音引擎**：`{args.model}`（音色：`{args.voice}`，元气二次元学姐风格，语速 `{args.tempo:.2f}x`）",
        "- **配乐**：无 BGM（纯净人声）",
        "- **字幕**：100% 逐字对应口播、无灰色背景框、零漂移对齐",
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
        f"({total_duration:.2f}s), voice={args.voice}, tempo={args.tempo:.2f}x, {len(srt_entries)} verbatim captions."
    )


if __name__ == "__main__":
    main()
