"""P3-specific minimal visual helpers (derivative ladder and color-coded pairing chips)."""

from __future__ import annotations

from manim import (
    VGroup,
    RoundedRectangle,
    Arrow,
    UP,
    DOWN,
    LEFT,
    RIGHT,
)
from shared.theme import (
    BG_ELEVATED,
    INK_PRIMARY,
    BLUE_SYS,
    BLUE_TINT,
    RED_POLE,
    RED_TINT,
    GOLD_CORE,
    GOLD_TINT,
    GRAY_MUTE,
    GRAY_SUB,
    ZH_SANS_FONT,
    zh_text,
    math_tex,
)


def make_derivative_ladder(
    rows: list[tuple[str, str, str, str]],
    row_width: float = 4.60,
    row_height: float = 0.62,
    gap: float = 0.28,
) -> tuple[VGroup, VGroup]:
    """Build a crisp vertical polynomial derivative ladder.

    Each tuple: (order_label, latex_expr, color, tint_color).
    Returns (rows_group, arrows_group) so scenes can reveal step-by-step.
    """
    row_groups = VGroup()
    for order_lbl, tex, color, tint in rows:
        pill = RoundedRectangle(
            width=row_width,
            height=row_height,
            corner_radius=0.11,
            fill_color=tint,
            fill_opacity=0.84,
            stroke_color=color,
            stroke_width=1.4,
            stroke_opacity=0.78,
        )
        badge = zh_text(order_lbl, font_size=18, color=color, font=ZH_SANS_FONT, weight="MEDIUM")
        badge.move_to(pill.get_left() + RIGHT * 0.78)
        expr = math_tex(tex, font_size=28, color=INK_PRIMARY if color != GRAY_MUTE else GRAY_SUB)
        expr.move_to(pill.get_center() + RIGHT * 0.62)
        row_groups.add(VGroup(pill, badge, expr))

    row_groups.arrange(DOWN, buff=gap)

    arrows = VGroup()
    for i in range(len(row_groups) - 1):
        arr = Arrow(
            row_groups[i].get_bottom() + DOWN * 0.02,
            row_groups[i + 1].get_top() + UP * 0.02,
            buff=0.0,
            stroke_width=1.8,
            color=GRAY_MUTE,
            max_tip_length_to_length_ratio=0.35,
        )
        arrows.add(arr)

    return row_groups, arrows


def make_term_pair_chip(
    order_tag: str,
    left_tex: str,
    right_tex: str,
    color: str = BLUE_SYS,
    tint: str = BLUE_TINT,
    font_size: float = 28,
) -> VGroup:
    """Color-coded horizontal chip pairing a Taylor coefficient with P_n^{(k)}(x)."""
    tag = zh_text(order_tag, font_size=17, color=color, font=ZH_SANS_FONT, weight="MEDIUM")
    eq = math_tex(left_tex, r"\times", right_tex, font_size=font_size)
    eq[0].set_color(BLUE_SYS)
    eq[1].set_color(GRAY_SUB)
    eq[2].set_color(color)
    inner = VGroup(tag, eq).arrange(RIGHT, buff=0.22)
    box = RoundedRectangle(
        width=inner.width + 0.44,
        height=max(0.68, inner.height + 0.24),
        corner_radius=0.12,
        fill_color=tint,
        fill_opacity=0.86,
        stroke_color=color,
        stroke_width=1.5,
        stroke_opacity=0.82,
    )
    inner.move_to(box.get_center())
    return VGroup(box, inner)


def make_small_tip_pill(text: str, color: str = GOLD_CORE, tint: str = GOLD_TINT, font_size: float = 20) -> VGroup:
    """Compact rounded editorial tip pill."""
    t = zh_text(text, font_size=font_size, color=color, font=ZH_SANS_FONT, weight="MEDIUM")
    box = RoundedRectangle(
        width=t.width + 0.44,
        height=t.height + 0.22,
        corner_radius=0.11,
        fill_color=tint,
        fill_opacity=0.90,
        stroke_color=color,
        stroke_width=1.4,
        stroke_opacity=0.80,
    )
    t.move_to(box.get_center())
    return VGroup(box, t)


def make_coeff_row(
    label_tex: str,
    val_tex: str,
    color: str = BLUE_SYS,
    tint: str = BLUE_TINT,
    font_size: float = 27,
) -> VGroup:
    """Clean single-line Taylor coefficient display row inside a soft highlight pill."""
    m = math_tex(label_tex, r"=", val_tex, font_size=font_size)
    m[0].set_color(INK_PRIMARY)
    m[1].set_color(GRAY_SUB)
    m[2].set_color(color)
    box = RoundedRectangle(
        width=max(4.65, m.width + 0.44),
        height=0.66,
        corner_radius=0.11,
        fill_color=tint,
        fill_opacity=0.72,
        stroke_color=color,
        stroke_width=1.2,
        stroke_opacity=0.65,
    )
    m.move_to(box.get_center())
    return VGroup(box, m)


def make_stop_badge(text: str = "变 0，停止！") -> VGroup:
    """Compact blush badge marking derivative termination."""
    t = zh_text(text, font_size=16, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
    box = RoundedRectangle(
        width=t.width + 0.26,
        height=t.height + 0.14,
        corner_radius=0.08,
        fill_color=RED_TINT,
        fill_opacity=0.95,
        stroke_color=RED_POLE,
        stroke_width=1.2,
    )
    t.move_to(box.get_center())
    return VGroup(box, t)
