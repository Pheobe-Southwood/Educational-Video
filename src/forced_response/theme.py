"""Warm Cream Paper 3Blue1Brown-inspired theme, semantic ink colors, and easing."""

from __future__ import annotations

from pathlib import Path
from manim import (
    TexTemplate,
    Text,
    MathTex,
    smooth,
    rate_functions,
)

# ---------------------------------------------------------------------------
# Color system ("色彩即语义" — tuned for AAA contrast on warm cream paper)
# ---------------------------------------------------------------------------
BG_COLOR = "#F5EEDB"          # Warm cream parchment canvas
BG_ELEVATED = "#FCF9F2"       # Crisp warm ivory card surface
BG_BORDER = "#D8CCB4"         # Delicate sepia-sand hairline border

INK_PRIMARY = "#1F242B"       # Deep warm charcoal ink (primary text & math)
WHITE_SOFT = INK_PRIMARY      # Backward-compat alias for dark ink on cream
BLUE_SYS = "#145E85"          # Rich cerulean ink: LHS, s-domain, H(s)
BLUE_TINT = "#DCECF4"         # Soft pale sky highlight behind H(s) pills
RED_POLE = "#C0392B"          # Warm vermilion ink: RHS e^{s₀x}, s₀, pole
RED_TINT = "#F7DFDB"          # Soft blush tint for pole highlights
GOLD_CORE = "#A86B00"         # Burnished ochre amber: rules, order m, mantra
GOLD_TINT = "#F5E3B8"         # Soft warm highlighter wash
GREEN_ANS = "#217044"         # Deep sage emerald: final solution y*
GREEN_TINT = "#D9EEE1"        # Soft mint paper wash
GRAY_MUTE = "#8B8275"         # Warm muted stone gray
GRAY_SUB = "#575148"          # Readable secondary warm slate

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
    return detect_zh_font()


def detect_zh_sans_font() -> str:
    return "Noto Sans CJK SC"


ZH_FONT = detect_zh_font()
ZH_LIGHT_FONT = detect_zh_light_font()
ZH_SANS_FONT = detect_zh_sans_font()


def make_tex_template() -> TexTemplate:
    """Standard Computer Modern math template with warm cream semantic palette."""
    tpl = TexTemplate()
    tpl.add_to_preamble(r"\usepackage{amsmath,amssymb,mathtools,xcolor}")
    tpl.add_to_preamble(r"\definecolor{inkprimary}{HTML}{1F242B}")
    tpl.add_to_preamble(r"\definecolor{bluesys}{HTML}{145E85}")
    tpl.add_to_preamble(r"\definecolor{redpole}{HTML}{C0392B}")
    tpl.add_to_preamble(r"\definecolor{goldcore}{HTML}{A86B00}")
    tpl.add_to_preamble(r"\definecolor{greenans}{HTML}{217044}")
    tpl.add_to_preamble(r"\definecolor{graymute}{HTML}{8B8275}")
    return tpl


TEX_TEMPLATE = make_tex_template()


def zh_text(
    content: str,
    font_size: float = 30,
    color: str = INK_PRIMARY,
    font: str | None = None,
    weight: str = "NORMAL",
    line_spacing: float = 1.25,
    **kwargs,
) -> Text:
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
    color: str = INK_PRIMARY,
    **kwargs,
) -> MathTex:
    return MathTex(
        *tex_strings,
        tex_template=TEX_TEMPLATE,
        font_size=font_size,
        color=color,
        **kwargs,
    )


# ---------------------------------------------------------------------------
# Easing helpers for silky 60fps motion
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
    return rate_functions.ease_in_out_sine(t)


VISUAL_LEAD_IN = 0.12
DEFAULT_BREATH = 0.65
