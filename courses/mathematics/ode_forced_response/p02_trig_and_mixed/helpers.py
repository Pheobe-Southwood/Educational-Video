"""P2-specific minimal geometric visuals (complex plane, Euler unit circle, s-plane poles)."""

from __future__ import annotations

import math
import numpy as np
from manim import (
    VGroup,
    Axes,
    Circle,
    Arc,
    Line,
    DashedLine,
    Dot,
    Arrow,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    UR,
    UL,
)
from shared.theme import (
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


def make_complex_point_plot(
    a: float = 1.65,
    b: float = 1.25,
    width: float = 4.2,
    height: float = 3.25,
) -> VGroup:
    """Clean editorial complex-plane plot highlighting Re[z]=a and Im[z]=b."""
    axes = Axes(
        x_range=[-0.8, 2.6, 1.0],
        y_range=[-0.6, 2.1, 1.0],
        x_length=width,
        y_length=height,
        axis_config={
            "color": GRAY_SUB,
            "stroke_width": 1.6,
            "include_tip": True,
            "tip_length": 0.14,
            "include_ticks": False,
        },
        tips=True,
    )
    re_lbl = math_tex(r"\operatorname{Re}", font_size=22, color=BLUE_SYS).next_to(axes.x_axis.get_end(), RIGHT, buff=0.08)
    im_lbl = math_tex(r"\operatorname{Im}", font_size=22, color=RED_POLE).next_to(axes.y_axis.get_end(), UP, buff=0.08)

    o = axes.c2p(0, 0)
    p = axes.c2p(a, b)
    px = axes.c2p(a, 0)
    py = axes.c2p(0, b)

    vec = Arrow(o, p, buff=0.0, stroke_width=2.6, color=INK_PRIMARY, max_tip_length_to_length_ratio=0.12)
    dot = Dot(p, radius=0.075, color=GOLD_CORE)
    z_lbl = math_tex(r"z = a + bi", font_size=24, color=INK_PRIMARY).next_to(dot, UR, buff=0.08)

    dash_x = DashedLine(p, px, dash_length=0.07, color=BLUE_SYS, stroke_width=1.8)
    dash_y = DashedLine(p, py, dash_length=0.07, color=RED_POLE, stroke_width=1.8)
    seg_a = Line(o, px, stroke_width=3.6, color=BLUE_SYS)
    seg_b = Line(px, p, stroke_width=3.6, color=RED_POLE)

    a_lbl = math_tex(r"a", font_size=26, color=BLUE_SYS).next_to(px, DOWN, buff=0.10)
    b_lbl = math_tex(r"b", font_size=26, color=RED_POLE).next_to(py, LEFT, buff=0.12)

    return VGroup(axes, re_lbl, im_lbl, seg_a, seg_b, dash_x, dash_y, vec, dot, z_lbl, a_lbl, b_lbl)


def make_euler_unit_circle(
    beta_rad: float = 0.92,
    radius: float = 1.28,
) -> dict[str, object]:
    """Return modular pieces of a warm-paper Euler unit circle diagram for phased animation."""
    axis_ext = radius + 0.42
    x_axis = Arrow(
        LEFT * axis_ext, RIGHT * axis_ext, buff=0,
        stroke_width=1.6, color=GRAY_SUB, max_tip_length_to_length_ratio=0.07,
    )
    y_axis = Arrow(
        DOWN * (radius + 0.25), UP * axis_ext, buff=0,
        stroke_width=1.6, color=GRAY_SUB, max_tip_length_to_length_ratio=0.07,
    )
    re_lbl = math_tex(r"\operatorname{Re}", font_size=20, color=BLUE_SYS).next_to(x_axis.get_end(), RIGHT, buff=0.06)
    im_lbl = math_tex(r"\operatorname{Im}", font_size=20, color=RED_POLE).next_to(y_axis.get_end(), UP, buff=0.06)

    circle = Circle(radius=radius, color=GRAY_MUTE, stroke_width=1.8, stroke_opacity=0.62)
    origin_pt = np.array([0.0, 0.0, 0.0])
    tip = np.array([radius * math.cos(beta_rad), radius * math.sin(beta_rad), 0.0])
    foot = np.array([radius * math.cos(beta_rad), 0.0, 0.0])

    rad_vec = Arrow(origin_pt, tip, buff=0, stroke_width=2.6, color=INK_PRIMARY, max_tip_length_to_length_ratio=0.14)
    ang_arc = Arc(radius=0.38, start_angle=0.0, angle=beta_rad, color=GOLD_CORE, stroke_width=2.2)
    beta_lbl = math_tex(r"\beta", font_size=22, color=GOLD_CORE).move_to(
        [0.56 * math.cos(beta_rad * 0.48), 0.56 * math.sin(beta_rad * 0.48), 0.0]
    )
    dot = Dot(tip, radius=0.07, color=GOLD_CORE)
    pt_lbl = math_tex(r"e^{i\beta}", font_size=24, color=INK_PRIMARY).next_to(dot, UR, buff=0.08)

    cos_leg = Line(origin_pt, foot, stroke_width=3.8, color=BLUE_SYS)
    sin_leg = Line(foot, tip, stroke_width=3.8, color=RED_POLE)
    cos_lbl = math_tex(r"\cos\beta", font_size=20, color=BLUE_SYS).next_to(cos_leg, DOWN, buff=0.10)
    sin_lbl = math_tex(r"\sin\beta", font_size=20, color=RED_POLE).next_to(sin_leg, RIGHT, buff=0.10)

    r_one = math_tex(r"1", font_size=18, color=GRAY_SUB).next_to(x_axis.point_from_proportion(0.5), RIGHT, buff=radius - 0.14).shift(DOWN * 0.22)
    # Place radius '1' cleanly along bottom-right outside circle near x = +1
    r_one.move_to([radius + 0.14, -0.20, 0.0])

    all_grp = VGroup(
        x_axis, y_axis, re_lbl, im_lbl, circle, r_one,
        cos_leg, sin_leg, rad_vec, ang_arc, beta_lbl,
        dot, pt_lbl, cos_lbl, sin_lbl,
    )
    return {
        "group": all_grp,
        "axes": VGroup(x_axis, y_axis, re_lbl, im_lbl, circle, r_one),
        "vector": VGroup(rad_vec, ang_arc, beta_lbl, dot, pt_lbl),
        "projections": VGroup(cos_leg, sin_leg, cos_lbl, sin_lbl),
    }


def make_pole_cross(center: np.ndarray, size: float = 0.13, color: str = RED_POLE, stroke_width: float = 3.2) -> VGroup:
    l1 = Line(center + np.array([-size, -size, 0]), center + np.array([size, size, 0]), color=color, stroke_width=stroke_width)
    l2 = Line(center + np.array([-size, size, 0]), center + np.array([size, -size, 0]), color=color, stroke_width=stroke_width)
    return VGroup(l1, l2)


def make_s_plane_pole_plot(
    poles: list[tuple[float, float, str, str, bool]],
    x_range: tuple[float, float, float] = (-1.6, 1.6, 1.0),
    y_range: tuple[float, float, float] = (-1.8, 1.8, 1.0),
    width: float = 3.85,
    height: float = 3.25,
) -> VGroup:
    """Editorial complex s-plane pole plot with '×' markers.

    Each pole tuple: (re, im, latex_label, color, is_primary).
    """
    axes = Axes(
        x_range=list(x_range),
        y_range=list(y_range),
        x_length=width,
        y_length=height,
        axis_config={
            "color": GRAY_SUB,
            "stroke_width": 1.6,
            "include_tip": True,
            "tip_length": 0.14,
            "include_ticks": False,
        },
        tips=True,
    )
    re_lbl = math_tex(r"\operatorname{Re}(s)", font_size=19, color=GRAY_SUB).next_to(axes.x_axis.get_end(), RIGHT, buff=0.06)
    im_lbl = math_tex(r"\operatorname{Im}(s)", font_size=19, color=GRAY_SUB).next_to(axes.y_axis.get_end(), UP, buff=0.06)

    grp = VGroup(axes, re_lbl, im_lbl)
    for re_v, im_v, lbl_tex, color, is_primary in poles:
        pt = axes.c2p(re_v, im_v)
        if is_primary:
            halo = Circle(
                radius=0.22,
                fill_color=RED_TINT if color == RED_POLE else BLUE_TINT,
                fill_opacity=0.80,
                stroke_color=color,
                stroke_width=1.4,
                stroke_opacity=0.85,
            ).move_to(pt)
            grp.add(halo)
        cross = make_pole_cross(pt, size=0.11 if is_primary else 0.095, color=color, stroke_width=3.2 if is_primary else 2.5)
        lbl = math_tex(lbl_tex, font_size=24 if is_primary else 22, color=color)
        lbl.next_to(pt, RIGHT, buff=0.28)
        grp.add(cross, lbl)

    return grp
