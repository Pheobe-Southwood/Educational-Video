"""Reusable visual components for the Warm Cream Paper 3B1B edition.

Includes explicit visual-correspondence helpers:
- StepTracker: persistent top-right step indicator showing active stage
- HighlighterPill: soft marker-style background wash spotlighting the exact term
- MappingChip: side-by-side operator mapping pills (y'' -> s^2, etc.)
- PoleMiniPlot: crisp minimal |H(s)| plot revealing why s=s_0 blows up to infinity
- FrostedMask: tactile warm parchment mask with diagonal pencil hatching for '遮'
"""

from __future__ import annotations

from manim import (
    VGroup,
    VMobject,
    Line,
    RoundedRectangle,
    Dot,
    ImageMobject,
    Axes,
    DashedLine,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
    UL,
    DL,
    UR,
    DR,
    config,
)
import numpy as np

from .backdrop import ensure_bg_vignette
from .theme import (
    BG_ELEVATED,
    BG_BORDER,
    INK_PRIMARY,
    BLUE_SYS,
    BLUE_TINT,
    RED_POLE,
    RED_TINT,
    GOLD_CORE,
    GOLD_TINT,
    GREEN_ANS,
    GREEN_TINT,
    GRAY_MUTE,
    GRAY_SUB,
    ZH_FONT,
    ZH_SANS_FONT,
    zh_text,
    math_tex,
)


def make_subtle_background() -> ImageMobject:
    """Warm cream parchment radial vignette backdrop (zero banding, zero hard edges)."""
    bg_path = ensure_bg_vignette("bg_cream_1080p.png", glow_strength=0.045)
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
    step_index: int | None = None,
    total_steps: int = 3,
) -> VGroup:
    """Clean editorial top navigation bar with optional subtle step dots on the right."""
    dot = Dot(radius=0.055, color=accent, fill_opacity=0.95)
    badge_txt = zh_text(badge, font_size=18, color=accent, font=ZH_SANS_FONT, weight="MEDIUM")
    sep = Line(UP * 0.11, DOWN * 0.11, stroke_width=1.2, color=BG_BORDER)
    title_txt = zh_text(title, font_size=18, color=GRAY_SUB, font=ZH_SANS_FONT)

    row = VGroup(dot, badge_txt, sep, title_txt).arrange(RIGHT, buff=0.14, aligned_edge=ORIGIN)
    row.to_corner(UL, buff=0.36)
    row.shift(RIGHT * 0.18 + UP * 0.04)

    rule = Line(
        LEFT * (config.frame_width / 2 - 0.52),
        RIGHT * (config.frame_width / 2 - 0.52),
        stroke_width=1.0,
        color=BG_BORDER,
        stroke_opacity=0.95,
    )
    rule.next_to(row, DOWN, buff=0.15, aligned_edge=LEFT)
    rule.set_x(0)

    bar = VGroup(row, rule)

    if step_index is not None:
        dots = VGroup()
        for i in range(total_steps):
            c = accent if i == step_index else (GRAY_MUTE if i < step_index else BG_BORDER)
            w = 0.34 if i == step_index else 0.12
            pill = RoundedRectangle(
                width=w, height=0.08, corner_radius=0.04,
                fill_color=c, fill_opacity=0.95 if i <= step_index else 0.55,
                stroke_width=0,
            )
            dots.add(pill)
        dots.arrange(RIGHT, buff=0.08)
        dots.move_to([config.frame_width / 2 - 0.95, row.get_y(), 0])
        bar.add(dots)

    bar.set_z_index(10)
    return bar


def make_section_tag(label: str, color: str = BLUE_SYS, tint: str | None = None) -> VGroup:
    """Crisp paper pill badge like [例 0], [例 1], [练一练 1]."""
    fill = tint or {
        BLUE_SYS: BLUE_TINT,
        RED_POLE: RED_TINT,
        GOLD_CORE: GOLD_TINT,
        GREEN_ANS: GREEN_TINT,
    }.get(color, BG_ELEVATED)
    txt = zh_text(label, font_size=19, color=color, font=ZH_SANS_FONT, weight="MEDIUM")
    box = RoundedRectangle(
        width=txt.width + 0.34,
        height=txt.height + 0.18,
        corner_radius=0.09,
        stroke_color=color,
        stroke_width=1.4,
        stroke_opacity=0.72,
        fill_color=fill,
        fill_opacity=0.90,
    )
    txt.move_to(box.get_center())
    return VGroup(box, txt)


def make_rule_panel(
    width: float,
    height: float,
    accent_color: str = GOLD_CORE,
    fill_color: str = BG_ELEVATED,
    fill_opacity: float = 0.96,
) -> VGroup:
    """Warm ivory editorial notebook panel with a crisp colored left accent stripe."""
    shadow = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.14,
        fill_color="#CFC3AB",
        fill_opacity=0.35,
        stroke_width=0,
    ).shift(DOWN * 0.06 + RIGHT * 0.05)
    panel = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.14,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=BG_BORDER,
        stroke_width=1.3,
    )
    bar = Line(
        panel.get_corner(UL) + DOWN * 0.16 + RIGHT * 0.02,
        panel.get_corner(DL) + UP * 0.16 + RIGHT * 0.02,
        stroke_width=4.0,
        color=accent_color,
    )
    return VGroup(shadow, panel, bar)


def make_minimal_card(
    width: float,
    height: float,
    stroke_color: str = BG_BORDER,
    fill_color: str = BG_ELEVATED,
    fill_opacity: float = 0.97,
    corner_radius: float = 0.18,
) -> VGroup:
    """Elevated ivory card with whisper-soft paper drop shadow."""
    shadow = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=corner_radius,
        fill_color="#CFC3AB",
        fill_opacity=0.35,
        stroke_width=0,
    ).shift(DOWN * 0.07 + RIGHT * 0.06)
    card = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=corner_radius,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=1.5,
        stroke_opacity=0.80,
    )
    return VGroup(shadow, card)


def make_highlight_box(
    mob: VMobject,
    color: str = GOLD_CORE,
    buff: float = 0.15,
    stroke_width: float = 2.0,
    corner_radius: float = 0.10,
    fill_opacity: float = 0.16,
) -> RoundedRectangle:
    """Crisp editorial highlighter box with gentle tint behind the target."""
    fill = {
        BLUE_SYS: BLUE_TINT,
        RED_POLE: RED_TINT,
        GOLD_CORE: GOLD_TINT,
        GREEN_ANS: GREEN_TINT,
    }.get(color, GOLD_TINT)
    rect = RoundedRectangle(
        width=mob.width + buff * 2,
        height=mob.height + buff * 2,
        corner_radius=corner_radius,
        stroke_color=color,
        stroke_width=stroke_width,
        stroke_opacity=0.88,
        fill_color=fill,
        fill_opacity=min(0.65, fill_opacity * 3.0),
    )
    rect.move_to(mob.get_center())
    rect.set_z_index(mob.z_index - 1)
    return rect


def make_marker_wash(
    mob: VMobject,
    color: str = GOLD_TINT,
    buff_x: float = 0.09,
    buff_y: float = 0.06,
) -> RoundedRectangle:
    """Soft highlighter-pen wash behind a single term (makes correspondence unmistakable!)."""
    rect = RoundedRectangle(
        width=mob.width + buff_x * 2,
        height=mob.height + buff_y * 2,
        corner_radius=0.07,
        fill_color=color,
        fill_opacity=0.72,
        stroke_width=0,
    )
    rect.move_to(mob.get_center())
    rect.set_z_index(mob.z_index - 1)
    return rect


def make_frosted_mask(
    mob: VMobject,
    buff_x: float = 0.10,
    buff_y: float = 0.08,
) -> VGroup:
    """Warm parchment cover strip with subtle pencil hatching for the '遮' step."""
    rect = RoundedRectangle(
        width=mob.width + buff_x * 2,
        height=mob.height + buff_y * 2,
        corner_radius=0.08,
        fill_color="#E4D9C1",
        fill_opacity=0.90,
        stroke_color=GRAY_SUB,
        stroke_width=1.4,
        stroke_opacity=0.75,
    )
    rect.move_to(mob.get_center())
    # Clean architectural hatching lines across the parchment strip
    hatch = VGroup()
    w = rect.width
    h = rect.height
    cx, cy = rect.get_center()[0], rect.get_center()[1]
    for off in np.linspace(-w * 0.42, w * 0.42, 6):
        dx = min(h * 0.38, w * 0.5 - abs(off))
        hatch.add(
            Line(
                [cx + off - dx * 0.45, cy - h * 0.36, 0],
                [cx + off + dx * 0.45, cy + h * 0.36, 0],
                stroke_width=0.9,
                color=GRAY_MUTE,
                stroke_opacity=0.38,
            )
        )
    lbl = zh_text("已遮挡", font_size=14, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
    lbl.move_to(rect.get_center())
    grp = VGroup(rect, hatch, lbl)
    grp.set_z_index(mob.z_index + 5)
    return grp


def make_thin_progress_bar(width: float = 5.6, color: str = GOLD_CORE) -> tuple[Line, Line]:
    track = Line(LEFT * (width / 2), RIGHT * (width / 2), stroke_width=3.0, color=BG_BORDER)
    active = Line(LEFT * (width / 2), RIGHT * (width / 2), stroke_width=3.6, color=color)
    return track, active


def gentle_underline(
    mob: VMobject,
    color: str = GOLD_CORE,
    stroke_width: float = 2.4,
    buff: float = 0.12,
    extra: float = 0.16,
) -> Line:
    y = mob.get_bottom()[1] - buff
    return Line(
        [mob.get_left()[0] - extra, y, 0],
        [mob.get_right()[0] + extra, y, 0],
        stroke_width=stroke_width,
        color=color,
        stroke_opacity=0.90,
    )


def make_step_pill_strip(labels: list[str], active_idx: int = 0) -> VGroup:
    """Horizontal 3-step pill strip (e.g. ['遮', '代', '乘 xᵐ/m!'])."""
    items = VGroup()
    for i, lbl in enumerate(labels):
        is_act = i == active_idx
        bg_c = GOLD_TINT if is_act else BG_ELEVATED
        bd_c = GOLD_CORE if is_act else BG_BORDER
        fg_c = GOLD_CORE if is_act else GRAY_MUTE
        t = zh_text(lbl, font_size=26 if is_act else 24, color=fg_c, font=ZH_FONT, weight="MEDIUM" if is_act else "NORMAL")
        pill = RoundedRectangle(
            width=t.width + 0.56,
            height=t.height + 0.28,
            corner_radius=0.14,
            fill_color=bg_c,
            fill_opacity=0.95,
            stroke_color=bd_c,
            stroke_width=2.0 if is_act else 1.2,
        )
        t.move_to(pill.get_center())
        items.add(VGroup(pill, t))
    items.arrange(RIGHT, buff=0.34)
    return items


def make_pole_mini_plot(
    order: int = 1,
    width: float = 4.2,
    height: float = 2.45,
    title: str | None = None,
) -> VGroup:
    """Minimal editorial plot of |H(s)| blowing up near s = 2 (order 1 vs order 2)."""
    axes = Axes(
        x_range=[0.4, 3.6, 1.0],
        y_range=[0, 6.0, 2.0],
        x_length=width,
        y_length=height,
        axis_config={
            "color": GRAY_SUB,
            "stroke_width": 1.6,
            "include_tip": True,
            "tip_length": 0.14,
        },
        tips=True,
    )
    # Vertical asymptote at s = 2
    asym = DashedLine(
        axes.c2p(2.0, 0.0),
        axes.c2p(2.0, 5.7),
        dash_length=0.09,
        color=RED_POLE,
        stroke_width=1.8,
    )
    s_lbl = math_tex(r"s", font_size=24, color=GRAY_SUB).next_to(axes.x_axis.get_end(), RIGHT, buff=0.08)
    s2_lbl = math_tex(r"2", font_size=22, color=RED_POLE).next_to(axes.c2p(2.0, 0.0), DOWN, buff=0.12)

    def fn(s: float) -> float:
        denom = abs((s - 1.0) * ((s - 2.0) ** order))
        return min(5.65, 1.0 / max(denom, 1e-4))

    # Plot safely in 3 pieces avoiding s=1 and s=2 singularities
    segs = VGroup()
    if order == 1:
        ranges = [(1.24, 1.80), (2.20, 3.50)]
    else:
        ranges = [(1.30, 1.62), (2.38, 3.50)]
    for lo, hi in ranges:
        # Filter to stay strictly below y=5.55
        pts = []
        for s in np.linspace(lo, hi, 80):
            v = fn(float(s))
            if v <= 5.55:
                pts.append(s)
        if len(pts) >= 2:
            c = axes.plot(fn, x_range=[pts[0], pts[-1]], color=BLUE_SYS if order == 1 else RED_POLE, stroke_width=2.8)
            segs.add(c)

    grp = VGroup(axes, asym, segs, s_lbl, s2_lbl)
    if title:
        t = math_tex(title, font_size=24, color=INK_PRIMARY)
        t.next_to(axes, UP, buff=0.16)
        grp.add(t)
    return grp


def watermark_corner(text: str = "AGPL-3.0 · 强迫响应法 P1") -> object:
    w = zh_text(text, font_size=13, color=GRAY_MUTE, font=ZH_SANS_FONT)
    w.set_opacity(0.55)
    w.to_corner(DR, buff=0.20)
    w.set_z_index(50)
    return w
