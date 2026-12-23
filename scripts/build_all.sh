#!/usr/bin/env bash
set -euo pipefail

# One-command reproducible AGPL-3.0 build pipeline (v2.0 Warm Cream Paper)
# 《强迫响应法 · P1》 — Xiaomi MiMo-V2.5-TTS female voice, NO BGM, 1080p 60fps

QUALITY="${1:-high}"
WORKERS="${2:-4}"
MIMO_VOICE="${MIMO_VOICE:-冰糖}"
MIMO_TEMPO="${MIMO_TEMPO:-1.10}"

echo "=== [1/3] Synthesizing MiMo-V2.5-TTS lively ACG female voice (${MIMO_VOICE}, ${MIMO_TEMPO}x) ==="
python3 scripts/build_audio.py --provider mimo --voice "${MIMO_VOICE}" --tempo "${MIMO_TEMPO}"

echo "=== [2/3] Rendering warm-cream cover & all 16 Manim scenes (${QUALITY}, ${WORKERS} workers) ==="
python3 scripts/render_video.py --quality "${QUALITY}" --workers "${WORKERS}"

echo "=== [3/3] Zero-drift audio/subtitle muxing (46px captions, NO BGM) ==="
python3 scripts/mux_final.py

echo "=== BUILD COMPLETE ==="
ls -lh output/
