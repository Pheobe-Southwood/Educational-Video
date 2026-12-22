"""3Blue1Brown-inspired visual theme, color semantics, typography, and easing."""

from __future__ import annotations

import os
from pathlib import Path
from manim import (
    ManimColor,
    TexTemplate,
    Text,
    MathTex,
    VGroup,
    smooth,
    rate_functions,
)

# ---------------------------------------------------------------------------
# Color system ("色彩即语义")
# ---------------------------------------------------------------------------
BG_COLOR = "#0D1117"          # Deep obsidian blue canvas
BG_ELEVATED = "#161B22"       # Subtle card / mask surface
BG_BORDER = "#2A323D"         # Hairline divider / card border

WHITE_SOFT = "#ECEFF4"        # Problem statements, regular derivation, operators
BLUE_SYS = "#58C4DD"          # 3B1B Blue: LHS, s-domain variable, H(s)
RED_POLE = "#FC6255"          # Soft coral red: RHS exponential, s_0, pole factor
GOLD_CORE = "#F4D03F"         # Warm gold: core formulas, pole order m, mantra
GREEN_ANS = "#83C167"         # Mint green: final particular solution y*
GRAY_MUTE = "#5C6370"         # Quiet gray: ignored RHS, muted captions
GRAY_SUB = "#9AA4B2"          # Slightly brighter secondary gray for readability

# ---------------------------------------------------------------------------
# Typography
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]
FONT_DIR = PROJECT_ROOT / "assets" / "fonts"


def detect_zh_font() -> str:
    """Prefer LXGW WenKai (霞鹜文楷) if installed, else Noto Serif CJK SC."""
    if (FONT_DIR / "LXGWWenKai-Regular.ttf").exists():
        return "LXGW WenKai"
    return "Noto Serif CJK SC"


def detect_zh_light_font() -> str:
    """Prefer LXGW WenKai if installed (select light weight via Pango weight)."""
    return detect_zh_font()


def detect_zh_sans_font() -> str:
    """Clean sans-serif font for minimal navigation bars and subtitles."""
    return "Noto Sans CJK SC"


ZH_FONT = detect_zh_font()
ZH_LIGHT_FONT = detect_zh_light_font()
ZH_SANS_FONT = detect_zh_sans_font()


def make_tex_template() -> TexTemplate:
    """Standard Computer Modern / Latin Modern math template with xcolor."""
    tpl = TexTemplate()
    tpl.add_to_preamble(r"\usepackage{amsmath,amssymb,mathtools,xcolor}")
    tpl.add_to_preamble(r"\definecolor{whitesoft}{HTML}{ECEFF4}")
    tpl.add_to_preamble(r"\definecolor{bluesys}{HTML}{58C4DD}")
    tpl.add_to_preamble(r"\definecolor{redpole}{HTML}{FC6255}")
    tpl.add_to_preamble(r"\definecolor{goldcore}{HTML}{F4D03F}")
    tpl.add_to_preamble(r"\definecolor{greenans}{HTML}{83C167}")
    tpl.add_to_preamble(r"\definecolor{graymute}{HTML}{5C6370}")
    return tpl


TEX_TEMPLATE = make_tex_template()


def zh_text(
    content: str,
    font_size: float = 30,
    color: str = WHITE_SOFT,
    font: str | None = None,
    weight: str = "NORMAL",
    line_spacing: float = 1.25,
    **kwargs,
) -> Text:
    """Create crisp Chinese text styled in the video's literary aesthetic."""
    return Text(
        content,
        font=font or ZH_FONT,
        font_size=font_size,
        color=color,
        weight=weight,
        line_spacing=line_spacing,
        **kwargs,
    )


def math_tex(
    *tex_strings: str,
    font_size: float = 46,
    color: str = WHITE_SOFT,
    **kwargs,
) -> MathTex:
    """Create Computer Modern LaTeX formula with project defaults."""
    return MathTex(
        *tex_strings,
        tex_template=TEX_TEMPLATE,
        font_size=font_size,
        color=color,
        **kwargs,
    )


# ---------------------------------------------------------------------------
# Easing helpers for silky 60fps 3B1B motion
# ---------------------------------------------------------------------------
def ease_out_cubic(t: float) -> float:
    return 1.0 - (1.0 - t) ** 3


def ease_in_out_quart(t: float) -> float:
    if t < 0.5:
        return 8.0 * t ** 4
    return 1.0 - ((-2.0 * t + 2.0) ** 4) / 2.0


def ease_smooth(t: float) -> float:
    return smooth(t)


def ease_write(t: float) -> float:
    """Slightly gentle start and refined settle for Write() strokes."""
    return rate_functions.ease_in_out_sine(t)


# ---------------------------------------------------------------------------
# Timing helpers (frame-clean & breathing-room friendly)
# ---------------------------------------------------------------------------
VISUAL_LEAD_IN = 0.15   # Script rule: visuals start 0.15s ahead of narration
DEFAULT_BREATH = 0.70   # Script rule: hold 0.6s-1.0s after key formulas


def ensure_min(val: float, minimum: float = 0.05) -> float:
    return max(minimum, float(val))
