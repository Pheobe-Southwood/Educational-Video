#!/usr/bin/env bash
set -euo pipefail

# One-command reproducible AGPL-3.0 build pipeline for
# 《强迫响应法 · P1》 (3Blue1Brown Aesthetic, 1080p 60fps)

QUALITY="${1:-high}"
WORKERS="${2:-3}"
TTS_PROVIDER="${TTS_PROVIDER:-auto}"

echo "=== [1/4] Synthesizing narration, exact timing, and SRT ==="
python3 scripts/build_audio.py --provider "${TTS_PROVIDER}"

echo "=== [2/4] Composing original ambient felt-piano BGM & ticks ==="
python3 scripts/build_bgm.py

echo "=== [3/4] Rendering cover & all 16 Manim scenes (${QUALITY}, ${WORKERS} workers) ==="
python3 scripts/render_video.py --quality "${QUALITY}" --workers "${WORKERS}"

echo "=== [4/4] Mixing final videos (master + dubbing kit) ==="
python3 scripts/mux_final.py

echo "=== BUILD COMPLETE ==="
ls -lh output/
