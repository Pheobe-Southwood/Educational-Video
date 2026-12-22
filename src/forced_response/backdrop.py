"""Generate velvety smooth radial obsidian-blue vignette textures (zero banding)."""

from __future__ import annotations

from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
BG_DIR = ROOT / "assets"


def ensure_bg_vignette(filename: str = "bg_vignette_1080p.png", glow_strength: float = 0.045) -> Path:
    """Create a 1920x1080 smooth radial obsidian-blue background with subtle dither."""
    BG_DIR.mkdir(parents=True, exist_ok=True)
    path = BG_DIR / filename
    if path.exists():
        return path

    w, h = 1920, 1080
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # Elliptical distance centered slightly above vertical midpoint
    nx = (xx - w * 0.50) / (w * 0.58)
    ny = (yy - h * 0.44) / (h * 0.62)
    r2 = nx * nx + ny * ny
    # Smooth Gaussian falloff: center subtle sapphire (#152030), edges deep obsidian (#0A0D12)
    falloff = np.exp(-r2 * 1.15)

    # Base deep obsidian #0D1117 -> RGB(13, 17, 23)
    # Peak soft midnight sapphire lift scaled by glow_strength
    base = np.array([10.0, 13.0, 19.0], dtype=np.float32)
    peak = np.array([19.0, 29.0, 44.0], dtype=np.float32) * (0.65 + glow_strength * 8.0)
    rgb = base[None, None, :] + (peak - base)[None, None, :] * falloff[:, :, None]

    # Tiny triangular dither (+/- 0.5 LSB) eliminates 8-bit gradient banding completely!
    rng = np.random.default_rng(7)
    dither = (rng.random((h, w, 3), dtype=np.float32) - rng.random((h, w, 3), dtype=np.float32)) * 0.6
    rgb = np.clip(rgb + dither, 0, 255).astype(np.uint8)

    Image.fromarray(rgb, mode="RGB").save(path, format="PNG")
    return path
