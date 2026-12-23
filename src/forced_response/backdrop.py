"""Generate velvety warm cream/parchment paper vignette textures (zero banding)."""

from __future__ import annotations

from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
BG_DIR = ROOT / "assets"


def ensure_bg_vignette(filename: str = "bg_cream_1080p.png", glow_strength: float = 0.045) -> Path:
    """Create a 1920x1080 warm cream paper background with subtle organic grain & zero banding."""
    BG_DIR.mkdir(parents=True, exist_ok=True)
    path = BG_DIR / filename
    if path.exists():
        return path

    w, h = 1920, 1080
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.50) / (w * 0.62)
    ny = (yy - h * 0.44) / (h * 0.66)
    r2 = nx * nx + ny * ny

    # Warm cream parchment falloff: luminous ivory center -> soft warm sand edge
    falloff = np.exp(-r2 * 0.95)
    edge_rgb = np.array([237.0, 227.0, 205.0], dtype=np.float32)    # #EDE3CD
    center_rgb = np.array([250.0, 245.0, 232.0], dtype=np.float32)  # #FAF5E8
    rgb = edge_rgb[None, None, :] + (center_rgb - edge_rgb)[None, None, :] * (
        0.25 + 0.75 * falloff[:, :, None]
    )

    # Whisper-light fine paper grain (eliminates banding + gives tactile editorial warmth)
    rng = np.random.default_rng(20261223)
    grain = (rng.random((h, w, 1), dtype=np.float32) - 0.5) * 2.2
    rgb = np.clip(rgb + grain, 0, 255).astype(np.uint8)

    Image.fromarray(rgb, mode="RGB").save(path, format="PNG")
    return path
