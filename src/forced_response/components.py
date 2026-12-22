"""Reusable 3Blue1Brown-style visual components for Forced Response P1.

Design philosophy (from docs/script.md):
- Restraint, clarity, zero visual clutter, zero bouncy gimmicks.
- Every color carries semantic meaning.
- Subtle hairline frames, soft glows, frosted-glass occlusion masks.
"""

from __future__ import annotations

from manim import (
    VGroup,
    VMobject,
    Line,
    RoundedRectangle,
    Rectangle,
    Dot,
    BackgroundRectangle,
    ManimColor,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
    UL,
    UR,
    DL,
    DR,
    FadeIn,
    FadeOut,
    Write,
    Create,
    AnimationGroup,
    config,
)

from .theme import (
    BG_COLOR,
    BG_ELEVATED,
    BG_BORDER,
    WHITE_SOFT,
    BLUE_SYS,
    RED_POLE,
    GOLD_CORE,
    GREEN_ANS,
    GRAY_MUTE,
    GRAY_SUB,
    ZH_FONT,
    ZH_SANS_FONT,
    zh_text,
    math_tex,
    ease_out_cubic,
    ease_smooth,
)


def make_subtle_background() -> VGroup | object:
    """Create a velvety obsidian-blue radial vignette backdrop (zero hard edges)."""
    from manim import ImageMobject
    from .backdrop import ensure_bg_vignette

    bg_path = ensure_bg_vignette("bg_vignette_1080p.png", glow_strength=0.042)
    img = ImageMobject(str(bg_path))
    img.stretch_to_fit_width(config.frame_width + 0.04)
    img.stretch_to_fit_height(config.frame_height + 0.04)
    img.move_to(ORIGIN)
    img.set_z_index(-100)
    return img


def make_nav_bar(
    badge: str,
    title: str,
    accent: str = BLUE_SYS,
    math_suffix: str | None = None,
) -> VGroup:
    """Minimal top-left persistent navigation bar for case sections."""
    dot = Dot(radius=0.055, color=accent, fill_opacity=0.95)
    badge_txt = zh_text(badge, font_size=18, color=accent, font=ZH_SANS_FONT, weight="MEDIUM")
    sep = Line(UP * 0.11, DOWN * 0.11, stroke_width=1.2, color=BG_BORDER)
    title_txt = zh_text(title, font_size=18, color=GRAY_SUB, font=ZH_SANS_FONT)

    row = VGroup(dot, badge_txt, sep, title_txt)
    if math_suffix:
        m = math_tex(math_suffix, font_size=22, color=GRAY_SUB)
        row.add(m)
    row.arrange(RIGHT, buff=0.14, aligned_edge=ORIGIN)

    # Subtle bottom hairline under the entire top bar
    rule = Line(
        LEFT * (config.frame_width / 2 - 0.55),
        RIGHT * (config.frame_width / 2 - 0.55),
        stroke_width=0.9,
        color=BG_BORDER,
        stroke_opacity=0.75,
    )
    row.to_corner(UL, buff=0.38)
    row.shift(RIGHT * 0.18 + UP * 0.04)
    rule.next_to(row, DOWN, buff=0.16, aligned_edge=LEFT)
    rule.set_x(0)

    bar = VGroup(row, rule)
    bar.set_z_index(10)
    return bar


def make_section_tag(label: str, color: str = BLUE_SYS) -> VGroup:
    """Minimal pill badge like [例 0], [例 1], [练一练 1]."""
    txt = zh_text(label, font_size=19, color=color, font=ZH_SANS_FONT, weight="MEDIUM")
    box = RoundedRectangle(
        width=txt.width + 0.34,
        height=txt.height + 0.18,
        corner_radius=0.08,
        stroke_color=color,
        stroke_width=1.3,
        stroke_opacity=0.7,
        fill_color=color,
        fill_opacity=0.08,
    )
    txt.move_to(box.get_center())
    return VGroup(box, txt)


def make_rule_panel(
    width: float,
    height: float,
    accent_color: str = GOLD_CORE,
    fill_color: str = "#121822",
    fill_opacity: float = 0.82,
) -> VGroup:
    """Refined card with a thin colored left accent bar (for core rules)."""
    panel = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.12,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=BG_BORDER,
        stroke_width=1.1,
    )
    bar = Line(
        panel.get_corner(UL) + DOWN * 0.14 + RIGHT * 0.02,
        panel.get_corner(DL) + UP * 0.14 + RIGHT * 0.02,
        stroke_width=3.6,
        color=accent_color,
    )
    return VGroup(panel, bar)


def make_minimal_card(
    width: float,
    height: float,
    stroke_color: str = BG_BORDER,
    fill_color: str = "#11161F",
    fill_opacity: float = 0.88,
    corner_radius: float = 0.16,
) -> RoundedRectangle:
    """Clean minimalist card for practice exercises and answer columns."""
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=corner_radius,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=1.25,
        stroke_opacity=0.85,
    )


def make_highlight_box(
    mob: VMobject,
    color: str = GOLD_CORE,
    buff: float = 0.14,
    stroke_width: float = 2.0,
    corner_radius: float = 0.08,
    fill_opacity: float = 0.06,
) -> RoundedRectangle:
    """Soft rounded SurroundingRectangle that matches 3B1B elegance."""
    rect = RoundedRectangle(
        width=mob.width + buff * 2,
        height=mob.height + buff * 2,
        corner_radius=corner_radius,
        stroke_color=color,
        stroke_width=stroke_width,
        stroke_opacity=0.9,
        fill_color=color,
        fill_opacity=fill_opacity,
    )
    rect.move_to(mob.get_center())
    return rect


def make_frosted_mask(
    mob: VMobject,
    buff_x: float = 0.09,
    buff_y: float = 0.07,
) -> VGroup:
    """Minimal frosted-gray translucent occlusion mask for the '遮' step.

    No cartoon hand — just a refined glass-like veil with thin top/bottom ticks.
    """
    rect = RoundedRectangle(
        width=mob.width + buff_x * 2,
        height=mob.height + buff_y * 2,
        corner_radius=0.08,
        fill_color="#1C2430",
        fill_opacity=0.78,
        stroke_color=GRAY_SUB,
        stroke_width=1.3,
        stroke_opacity=0.65,
    )
    rect.move_to(mob.get_center())
    # Subtle diagonal hairline shimmer inside mask
    l1 = Line(
        rect.get_corner(DL) + RIGHT * 0.10 + UP * 0.06,
        rect.get_corner(UR) + LEFT * 0.10 + DOWN * 0.06,
        stroke_width=0.9,
        color=GRAY_SUB,
        stroke_opacity=0.22,
    )
    mask_grp = VGroup(rect, l1)
    mask_grp.set_z_index(mob.z_index + 5)
    return mask_grp


def make_thin_progress_bar(width: float = 5.4, color: str = GOLD_CORE) -> tuple[Line, Line]:
    """Return (track, active_bar) for the quiet 3-second thinking pause."""
    track = Line(
        LEFT * (width / 2),
        RIGHT * (width / 2),
        stroke_width=2.2,
        color=BG_BORDER,
    )
    active = Line(
        LEFT * (width / 2),
        RIGHT * (width / 2),
        stroke_width=2.8,
        color=color,
    )
    return track, active


def make_glow_halo(mob: VMobject, color: str = GOLD_CORE, radius_pad: float = 0.18) -> VGroup:
    """Layered soft ambient glow behind a highlighted symbol or formula."""
    halo = VGroup()
    for i, (pad, op) in enumerate([(radius_pad * 1.9, 0.05), (radius_pad * 1.15, 0.09), (radius_pad * 0.55, 0.13)]):
        r = RoundedRectangle(
            width=mob.width + pad * 2,
            height=mob.height + pad * 2,
            corner_radius=0.18 + i * 0.02,
            fill_color=color,
            fill_opacity=op,
            stroke_width=0,
        )
        r.move_to(mob.get_center())
        r.set_z_index(mob.z_index - 1)
        halo.add(r)
    return halo


def gentle_underline(
    mob: VMobject,
    color: str = GOLD_CORE,
    stroke_width: float = 2.0,
    buff: float = 0.10,
    extra: float = 0.15,
) -> Line:
    """Thin refined horizontal accent underline under an equation or title."""
    y = mob.get_bottom()[1] - buff
    return Line(
        [mob.get_left()[0] - extra, y, 0],
        [mob.get_right()[0] + extra, y, 0],
        stroke_width=stroke_width,
        color=color,
        stroke_opacity=0.88,
    )


def watermark_corner(text: str = "AGPL-3.0 · 强迫响应法 P1") -> Text:
    """Whisper-quiet bottom-right open-source credit watermark."""
    w = zh_text(text, font_size=13, color=GRAY_MUTE, font=ZH_SANS_FONT)
    w.set_opacity(0.38)
    w.to_corner(DR, buff=0.22)
    w.set_z_index(50)
    return w
