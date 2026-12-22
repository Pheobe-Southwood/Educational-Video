"""Prologue scenes: S01 (Intro & general ODE) and S02 (Title & context)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    Write,
    FadeIn,
    FadeOut,
    Create,
    AnimationGroup,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
)
from forced_response.theme import (
    WHITE_SOFT,
    BLUE_SYS,
    RED_POLE,
    GOLD_CORE,
    GRAY_MUTE,
    GRAY_SUB,
    ZH_FONT,
    ZH_LIGHT_FONT,
    ZH_SANS_FONT,
    zh_text,
    math_tex,
    ease_out_cubic,
    ease_smooth,
    ease_write,
)
from forced_response.components import gentle_underline
from forced_response.scenes.base import BaseSyncedScene


class S01_Intro(BaseSyncedScene):
    """00:00 – 00:15: Introduce the general 2nd-order ODE and three audiences."""

    SCENE_ID = "S01"

    def construct(self) -> None:
        eq = math_tex(
            r"a y'' + b y' + c y",
            r"=",
            r"f(x)",
            font_size=62,
            color=WHITE_SOFT,
        )
        eq.move_to(UP * 0.45)

        underline = gentle_underline(eq, color=GOLD_CORE, stroke_width=2.2, buff=0.18, extra=0.28)

        # Tiny minimal caption above equation
        kicker = zh_text(
            "二阶常系数非齐次微分方程",
            font_size=22,
            color=GRAY_SUB,
            font=ZH_SANS_FONT,
        )
        kicker.next_to(eq, UP, buff=0.48)

        # Three quiet audience labels below
        labels = [
            zh_text("高数期末", font_size=26, color=GRAY_SUB, font=ZH_FONT),
            zh_text("考研数学", font_size=26, color=GRAY_SUB, font=ZH_FONT),
            zh_text("工科专业课", font_size=26, color=GRAY_SUB, font=ZH_FONT),
        ]
        dot1 = zh_text("·", font_size=26, color=GOLD_CORE, font=ZH_SANS_FONT)
        dot2 = zh_text("·", font_size=26, color=GOLD_CORE, font=ZH_SANS_FONT)
        tags_row = VGroup(labels[0], dot1, labels[1], dot2, labels[2]).arrange(RIGHT, buff=0.38)
        tags_row.next_to(underline, DOWN, buff=0.72)

        # Segment s01_1: write equation + draw subtle gold underline
        self.wait_cue("s01_1")
        self.play_timed(
            Write(eq),
            run_time=2.0,
            rate_func=ease_write,
        )
        self.play_timed(
            Create(underline),
            FadeIn(kicker, shift=UP * 0.14),
            run_time=1.0,
            rate_func=ease_out_cubic,
        )
        # Subtle semantic color hint on LHS / RHS as sentence completes
        self.play_timed(
            eq[0].animate.set_color(BLUE_SYS),
            eq[2].animate.set_color(RED_POLE),
            run_time=0.9,
            rate_func=ease_smooth,
        )

        # Segment s01_2: gently fade in three target scenes without bounce
        self.wait_cue("s01_2")
        self.play_timed(FadeIn(labels[0], shift=UP * 0.2), run_time=0.65, rate_func=ease_out_cubic)
        self.play_timed(
            FadeIn(dot1),
            FadeIn(labels[1], shift=UP * 0.2),
            run_time=0.65,
            rate_func=ease_out_cubic,
        )
        self.play_timed(
            FadeIn(dot2),
            FadeIn(labels[2], shift=UP * 0.2),
            run_time=0.65,
            rate_func=ease_out_cubic,
        )

        self.finish_scene(fade_time=0.55)


class S02_Title(BaseSyncedScene):
    """00:15 – 00:35: Title '强迫响应法', prerequisites, and vanishing operator clutter."""

    SCENE_ID = "S02"

    def construct(self) -> None:
        title = zh_text("强迫响应法", font_size=76, color=WHITE_SOFT, font=ZH_FONT, weight="MEDIUM")
        title.move_to(UP * 0.35)

        origin_note = zh_text(
            "来自《信号与系统》",
            font_size=24,
            color=GRAY_MUTE,
            font=ZH_LIGHT_FONT,
        )
        origin_note.next_to(title, RIGHT, buff=0.40, aligned_edge=DOWN).shift(UP * 0.14)

        accent_line = gentle_underline(title, color=BLUE_SYS, stroke_width=2.0, buff=0.22, extra=0.45)

        prereq = zh_text(
            "前置要求：基础微积分  +  简单虚数运算",
            font_size=25,
            color=GRAY_SUB,
            font=ZH_SANS_FONT,
        )
        prereq.next_to(accent_line, DOWN, buff=0.52)

        # Ghostly differential operator formulas (briefly appear at 15% opacity then fade)
        clutter_specs = [
            (r"\frac{1}{F(D)} e^{ax} = \frac{1}{F(a)} e^{ax}", [-4.3, 2.25, 0], 26),
            (r"\frac{1}{F(D)} e^{ax} = x \frac{1}{F'(a)} e^{ax}", [4.1, 2.1, 0], 25),
            (r"\frac{1}{F(D^2)} \sin(bx) = \frac{1}{F(-b^2)} \sin(bx)", [-3.9, -2.25, 0], 25),
            (r"\frac{1}{F(D)} P_n(x) = \left(\sum c_k D^k\right) P_n(x)", [4.0, -2.15, 0], 24),
            (r"\frac{1}{F(D)} e^{ax} V(x) = e^{ax} \frac{1}{F(D+a)} V(x)", [0.0, 2.95, 0], 24),
        ]
        clutter = VGroup()
        for tex, pos, fsz in clutter_specs:
            m = math_tex(tex, font_size=fsz, color=GRAY_SUB).move_to(pos)
            m.set_opacity(0.0)
            clutter.add(m)
        clutter.set_z_index(-10)
        self.add(clutter)

        # s02_1: Write main title + side origin note
        self.wait_cue("s02_1")
        self.play_timed(Write(title), run_time=1.55, rate_func=ease_write)
        self.play_timed(
            Create(accent_line),
            FadeIn(origin_note, shift=RIGHT * 0.14),
            run_time=0.80,
            rate_func=ease_out_cubic,
        )

        # s02_2: Prerequisites appear; origin note gracefully vanishes
        self.wait_cue("s02_2")
        self.play_timed(FadeIn(prereq, shift=UP * 0.18), run_time=0.75, rate_func=ease_out_cubic)
        self.wait_until(self.timing.seg("s02_2").start + self.timing.seg("s02_2").duration * 0.56)
        self.play_timed(
            FadeOut(origin_note, shift=UP * 0.12),
            run_time=0.90,
            rate_func=ease_smooth,
        )

        # s02_3: Faint differential operator clutter drifts in (15%) then dissolves
        self.wait_cue("s02_3")
        self.play_timed(
            *[m.animate.set_opacity(0.16) for m in clutter],
            run_time=1.05,
            rate_func=ease_smooth,
        )
        self.wait_timed(0.65)
        self.play_timed(
            *[m.animate.set_opacity(0.0) for m in clutter],
            run_time=1.15,
            rate_func=ease_smooth,
        )

        # s02_4: Clean breath, then smooth exit into Part 0
        self.wait_cue("s02_4")
        self.play_timed(
            accent_line.animate.set_color(GOLD_CORE),
            run_time=0.60,
            rate_func=ease_smooth,
        )
        self.finish_scene(fade_time=0.60)
