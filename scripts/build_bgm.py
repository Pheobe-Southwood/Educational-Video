#!/usr/bin/env python3
"""Procedural ambient felt-piano & warm pad BGM generator (AGPL-3.0).

Creates a 100% original, serene, Vincent-Rubinetti-inspired instrumental
soundtrack synchronized to build/timing.json, plus soft wooden tick cues
for the thinking-pause countdown in S05.

Output:
  build/bgm_full.wav      (48 kHz stereo float32/int16)
  build/sfx_ticks.wav     (48 kHz stereo soft wooden ticks for S05/S10/S14)
"""

from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
ROOT = Path(__file__).resolve().parents[1]
TIMING_PATH = ROOT / "build" / "timing.json"
BUILD_DIR = ROOT / "build"


def midi_to_hz(note: float) -> float:
    return 440.0 * (2.0 ** ((note - 69.0) / 12.0))


def synth_felt_piano_note(
    note: int,
    duration: float,
    velocity: float = 0.65,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """Warm felt-piano synthesis with soft hammer noise & gentle inharmonicity."""
    if rng is None:
        rng = np.random.default_rng(42)
    f0 = midi_to_hz(note)
    n_samples = int(SR * duration)
    t = np.arange(n_samples, dtype=np.float64) / SR

    # Slight inharmonicity typical of acoustic piano strings
    inharm = 0.00018 * (f0 / 261.63) ** 0.7
    sig = np.zeros(n_samples, dtype=np.float64)

    # Felt piano rolls off upper harmonics strongly
    harmonics = [
        (1, 1.00, 1.00),
        (2, 0.42 * (0.65 + 0.35 * velocity), 1.45),
        (3, 0.16 * (0.55 + 0.45 * velocity), 2.10),
        (4, 0.065 * velocity, 2.90),
        (5, 0.024 * velocity, 3.80),
        (6, 0.010 * velocity, 4.90),
    ]
    decay_base = 0.42 + 0.028 * max(0, 80 - note)  # bass lasts longer

    for k, amp, d_mult in harmonics:
        fk = f0 * k * math.sqrt(1.0 + inharm * (k ** 2))
        if fk >= SR * 0.42:
            break
        phase = rng.uniform(0, 2 * math.pi)
        env = np.exp(-t / (decay_base / d_mult))
        # Subtle sympathetic beat on lower notes
        detune = 1.0 + (0.0006 if k == 1 else 0.0012)
        wave = 0.72 * np.sin(2 * math.pi * fk * t + phase) + 0.28 * np.sin(
            2 * math.pi * fk * detune * t + phase + 0.4
        )
        sig += amp * wave * env

    # Ultra-soft felt hammer thud (filtered short noise)
    hammer_len = min(n_samples, int(SR * 0.028))
    if hammer_len > 10:
        noise = rng.normal(0, 0.035 * velocity, hammer_len)
        sos = butter(2, min(900.0, max(250.0, f0 * 2.2)), btype="low", fs=SR, output="sos")
        noise = sosfilt(sos, noise)
        h_env = np.sin(np.linspace(0, math.pi, hammer_len)) ** 1.4
        sig[:hammer_len] += noise * h_env

    # Smooth attack (avoid click) and gentle release tail
    att = min(n_samples, int(SR * 0.014))
    if att > 0:
        sig[:att] *= 0.5 * (1.0 - np.cos(np.linspace(0, math.pi, att)))
    rel = min(n_samples, int(SR * 0.18))
    if rel > 0:
        sig[-rel:] *= np.linspace(1.0, 0.0, rel) ** 1.6

    # Gentle low-pass to keep the intimate "felt" warmth
    cutoff = min(3400.0, max(1100.0, f0 * 5.0 + 900.0 * velocity))
    sos_lp = butter(2, cutoff, btype="low", fs=SR, output="sos")
    sig = sosfilt(sos_lp, sig)
    return sig * velocity * 0.26


def synth_warm_pad_chord(
    notes: list[int],
    duration: float,
    gain: float = 0.08,
) -> np.ndarray:
    """Lush, breathing stereo ambient pad chord."""
    n_samples = int(SR * duration)
    t = np.arange(n_samples, dtype=np.float64) / SR
    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)

    for idx, note in enumerate(notes):
        f0 = midi_to_hz(note)
        # Slow stereo chorus detune
        lfo = 0.0018 * np.sin(2 * math.pi * (0.09 + 0.02 * idx) * t + idx * 1.3)
        w_l = np.sin(2 * math.pi * f0 * (1.0 - 0.0022 + lfo) * t) + 0.22 * np.sin(
            2 * math.pi * (2 * f0) * (1.0 - 0.0015) * t + 0.7
        )
        w_r = np.sin(2 * math.pi * f0 * (1.0 + 0.0022 - lfo) * t + 0.5) + 0.22 * np.sin(
            2 * math.pi * (2 * f0) * (1.0 + 0.0015) * t + 1.2
        )
        pan = 0.35 + 0.30 * ((idx % 3) / 2.0)
        left += w_l * (1.0 - pan * 0.45)
        right += w_r * (0.55 + pan * 0.45)

    # Very smooth bell-like swell envelope
    fade_in = min(n_samples // 2, int(SR * min(2.4, duration * 0.32)))
    fade_out = min(n_samples // 2, int(SR * min(3.0, duration * 0.38)))
    env = np.ones(n_samples, dtype=np.float64)
    if fade_in > 0:
        env[:fade_in] = 0.5 * (1.0 - np.cos(np.linspace(0, math.pi, fade_in)))
    if fade_out > 0:
        env[-fade_out:] = 0.5 * (1.0 + np.cos(np.linspace(0, math.pi, fade_out)))

    stereo = np.stack([left * env, right * env], axis=1) / max(1, len(notes))
    sos = butter(3, 980.0, btype="low", fs=SR, output="sos")
    stereo[:, 0] = sosfilt(sos, stereo[:, 0])
    stereo[:, 1] = sosfilt(sos, stereo[:, 1])
    return stereo * gain


def apply_stereo_reverb(stereo: np.ndarray, wet: float = 0.38) -> np.ndarray:
    """Simple lush algorithmic reverb using parallel damped comb + diffusion taps."""
    n = stereo.shape[0]
    out_l = np.zeros(n, dtype=np.float64)
    out_r = np.zeros(n, dtype=np.float64)

    # Multi-tap early reflections (prime-ish ms offsets for smooth density)
    taps = [
        (0.037, 0.24, 0.09),
        (0.061, 0.10, 0.22),
        (0.097, 0.19, 0.14),
        (0.143, 0.12, 0.18),
        (0.211, 0.16, 0.11),
        (0.317, 0.10, 0.13),
        (0.467, 0.08, 0.09),
        (0.673, 0.06, 0.07),
        (0.941, 0.045, 0.05),
        (1.321, 0.032, 0.036),
        (1.811, 0.020, 0.024),
        (2.473, 0.013, 0.015),
    ]
    for sec, gl, gr in taps:
        d = int(sec * SR)
        if d >= n:
            continue
        out_l[d:] += stereo[:-d, 0] * gl + stereo[:-d, 1] * (gr * 0.45)
        out_r[d:] += stereo[:-d, 1] * gr + stereo[:-d, 0] * (gl * 0.45)

    # Darken reverb tail so it feels like a warm concert hall
    sos = butter(2, 2600.0, btype="low", fs=SR, output="sos")
    out_l = sosfilt(sos, out_l)
    out_r = sosfilt(sos, out_r)
    reverb = np.stack([out_l, out_r], axis=1)
    return stereo * (1.0 - wet * 0.25) + reverb * wet


def synth_soft_tick(freq: float = 780.0, gain: float = 0.14) -> np.ndarray:
    """Gentle warm wooden clock tick for S05 countdown (no harsh beeps)."""
    dur = 0.09
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float64) / SR
    body = np.sin(2 * math.pi * freq * t) * np.exp(-t / 0.018)
    over = 0.3 * np.sin(2 * math.pi * (freq * 1.92) * t) * np.exp(-t / 0.008)
    sig = (body + over) * gain
    att = int(SR * 0.002)
    sig[:att] *= np.linspace(0, 1, att)
    sos = butter(2, 1800.0, btype="low", fs=SR, output="sos")
    sig = sosfilt(sos, sig)
    return np.stack([sig * 0.95, sig * 0.95], axis=1)


def add_stereo_note(buf: np.ndarray, start_sec: float, mono: np.ndarray, pan: float = 0.5) -> None:
    s = int(start_sec * SR)
    if s >= buf.shape[0] or s < 0:
        return
    e = min(buf.shape[0], s + len(mono))
    chunk = mono[: e - s]
    # Equal-power pan
    angle = pan * math.pi * 0.5
    buf[s:e, 0] += chunk * math.cos(angle)
    buf[s:e, 1] += chunk * math.sin(angle)


def build_bgm(total_duration: float, scenes: list[dict]) -> tuple[np.ndarray, np.ndarray]:
    total_samples = int(math.ceil((total_duration + 2.0) * SR))
    bgm = np.zeros((total_samples, 2), dtype=np.float64)
    ticks = np.zeros((total_samples, 2), dtype=np.float64)
    rng = np.random.default_rng(20261222)

    # Original serene progression in D major / B minor (warm, luminous, reflective)
    # Each chord = (bass_midi, pad_midis, arp_midis)
    chords_a = [
        (50, [57, 62, 66, 69], [66, 69, 74, 73, 69, 66]),   # Dmaj7
        (47, [54, 59, 62, 66], [62, 66, 71, 69, 66, 62]),   # Bm7
        (43, [55, 59, 62, 66], [62, 66, 71, 74, 71, 66]),   # Gmaj7
        (45, [52, 57, 61, 64], [61, 64, 69, 71, 69, 64]),   # Aadd9
    ]
    chords_b = [
        (47, [54, 59, 62, 66], [66, 71, 74, 78, 74, 71]),   # Bm9
        (42, [54, 57, 61, 64], [61, 64, 69, 73, 69, 64]),   # F#m7
        (43, [55, 59, 62, 66], [62, 66, 71, 74, 73, 69]),   # Gmaj7 -> D
        (45, [52, 57, 62, 64], [62, 64, 69, 73, 69, 64]),   # Asus4 -> A
    ]
    chords_c = [
        (50, [57, 62, 66, 73], [66, 69, 74, 76, 78, 76]),   # Dmaj9
        (43, [55, 59, 62, 66], [67, 71, 74, 78, 74, 71]),   # Gmaj7
        (49, [52, 57, 61, 64], [64, 69, 73, 76, 73, 69]),   # A/C#
        (50, [57, 62, 66, 69], [66, 69, 74, 78, 74, 69]),   # Dmaj7 resolve
    ]

    bar_dur = 7.5  # Slow, breathing 4/4 ~ 64 BPM across 2 bars per chord
    t_cur = 0.25
    idx = 0

    while t_cur < total_duration - 1.5:
        frac = t_cur / max(1.0, total_duration)
        if frac < 0.56:
            chord_set = chords_a
        elif frac < 0.78:
            chord_set = chords_b
        else:
            chord_set = chords_c

        bass, pad, arp = chord_set[idx % len(chord_set)]
        is_outro = t_cur > total_duration - 16.0
        is_intro = t_cur < 14.0

        # Warm ambient pad swell
        pad_gain = 0.055 if is_outro else (0.068 if is_intro else 0.082)
        pad_seg = synth_warm_pad_chord(pad, bar_dur + 1.8, gain=pad_gain)
        s = int(t_cur * SR)
        e = min(total_samples, s + pad_seg.shape[0])
        bgm[s:e] += pad_seg[: e - s]

        # Root bass note on beat 1 (soft & grounding)
        bass_vel = 0.42 if is_outro else 0.50
        b_note = synth_felt_piano_note(bass, bar_dur + 0.5, velocity=bass_vel, rng=rng)
        add_stereo_note(bgm, t_cur, b_note, pan=0.42)

        # Gentle fifth on beat 2.5
        if not is_outro or idx % 2 == 0:
            fifth_note = synth_felt_piano_note(bass + 7, 4.8, velocity=0.34, rng=rng)
            add_stereo_note(bgm, t_cur + bar_dur * 0.44, fifth_note, pan=0.58)

        # Sparse delicate arpeggio melody (slightly humanized timing)
        step = bar_dur / len(arp)
        for k, midi in enumerate(arp):
            if is_outro and k in (2, 4):
                continue
            if is_intro and k in (1, 3, 5):
                continue
            jitter = rng.uniform(-0.028, 0.035)
            nt = t_cur + k * step + jitter
            if nt >= total_duration - 1.2:
                break
            vel = rng.uniform(0.30, 0.44) if is_outro else rng.uniform(0.34, 0.52)
            # Slight accent on peak tone
            if k == 2:
                vel *= 1.12
            pan = 0.25 + 0.52 * ((midi - 60) / 22.0)
            pan = float(np.clip(pan, 0.18, 0.82))
            note_wave = synth_felt_piano_note(midi, 4.4, velocity=vel, rng=rng)
            add_stereo_note(bgm, nt, note_wave, pan=pan)

        # Occasional tender high bell-like melody note in Case 1 & Outro
        if (0.35 < frac < 0.90) and (idx % 2 == 0):
            high_midi = arp[-1] + 12
            h_wave = synth_felt_piano_note(high_midi, 5.2, velocity=0.26, rng=rng)
            add_stereo_note(bgm, t_cur + bar_dur * 0.62, h_wave, pan=0.68)

        t_cur += bar_dur
        idx += 1

    # Final tender resolving D major chord in last 4.5s
    end_t = max(0.0, total_duration - 5.0)
    for off, m, v, p in [
        (0.00, 50, 0.46, 0.44),
        (0.16, 57, 0.40, 0.50),
        (0.32, 62, 0.38, 0.56),
        (0.50, 66, 0.42, 0.62),
        (0.72, 74, 0.35, 0.66),
    ]:
        note_wave = synth_felt_piano_note(m, 5.5, velocity=v, rng=rng)
        add_stereo_note(bgm, end_t + off, note_wave, pan=p)

    # Apply lush warm hall reverb
    bgm = apply_stereo_reverb(bgm, wet=0.40)

    # Trim to exact total_duration
    exact_n = int(math.ceil(total_duration * SR))
    bgm = bgm[:exact_n]
    ticks = ticks[:exact_n]

    # Gentle fade-in (1.8s) and fade-out (3.6s)
    fi = min(exact_n, int(SR * 1.8))
    bgm[:fi] *= np.linspace(0.0, 1.0, fi)[:, None] ** 1.4
    fo = min(exact_n, int(SR * 3.6))
    bgm[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None] ** 1.8

    # Normalize gently so peak is clean (-14 dBFS before final mux leveling)
    peak = float(np.max(np.abs(bgm))) + 1e-9
    bgm = bgm / peak * 0.35

    # Soft wooden tick cues during S05's 3-second quiet thinking window
    tick_wave = synth_soft_tick(740.0, gain=0.14)
    tick_accent = synth_soft_tick(880.0, gain=0.16)
    for sc in scenes:
        if sc["scene_id"] == "S05":
            # Place 3 gentle ticks near end of S05 (the 3.0s countdown pause)
            # We look for pause_end marker if present
            segs = sc.get("segments", [])
            if segs:
                t_pause_start = sc["global_start"] + segs[-1]["end"] + 0.35
                for i in range(3):
                    tt = t_pause_start + i * 1.0
                    s = int(tt * SR)
                    tw = tick_accent if i == 2 else tick_wave
                    e = min(exact_n, s + len(tw))
                    if s < exact_n:
                        ticks[s:e] += tw[: e - s]

    return bgm, ticks


def main() -> None:
    if not TIMING_PATH.exists():
        raise FileNotFoundError(f"Missing {TIMING_PATH}. Run build_audio.py first.")
    timing = json.loads(TIMING_PATH.read_text(encoding="utf-8"))
    total_dur = float(timing["total_duration"])
    print(f"Composing ambient felt-piano BGM for {total_dur:.2f}s ...")
    bgm, ticks = build_bgm(total_dur, timing["scenes"])
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    sf.write(BUILD_DIR / "bgm_full.wav", bgm.astype(np.float32), SR, subtype="PCM_16")
    sf.write(BUILD_DIR / "sfx_ticks.wav", ticks.astype(np.float32), SR, subtype="PCM_16")
    print(f"Saved build/bgm_full.wav and build/sfx_ticks.wav ({bgm.shape[0]/SR:.2f}s)")


if __name__ == "__main__":
    main()
