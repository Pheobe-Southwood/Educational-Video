"""Prologue scenes (Warm Cream v2.0): S01 (Intro) and S02 (Title & contrast)."""

from __future__ import annotations

from manim import (
    VGroup,
    RoundedRectangle,
    Write,
    FadeIn,
    FadeOut,
    Create,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
)
from forced_response.theme import (
    BG_ELEVATED,
    BG_BORDER,
    INK_PRIMARY,
    BLUE_SYS,
    BLUE_TINT,
    RED_POLE,
    RED_TINT,
    GOLD_CORE,
    GOLD_TINT,
    GRAY_MUTE,
    GRAY_SUB,
    ZH_FONT,
    ZH_SANS_FONT,
    zh_text,
    math_tex,
    ease_out_cubic,
    ease_smooth,
    ease_write,
)
from forced_response.components import gentle_underline, make_marker_wash
from forced_response.scenes.base import BaseSyncedScene


class S01_Intro(BaseSyncedScene):
    """Introduce the general 2nd-order ODE with explicit LHS/RHS color callouts."""

    SCENE_ID = "S01"

    def construct(self) -> None:
        kicker = zh_text(
            "二阶常系数非齐次微分方程",
            font_size=24,
            color=GRAY_SUB,
            font=ZH_SANS_FONT,
        ).move_to(UP * 1.65)

        eq = math_tex(r"a y'' + b y' + c y", r"=", r"f(x)", font_size=64, color=INK_PRIMARY)
        eq.move_to(UP * 0.55)

        # Clean marker washes highlighting LHS (blue) and RHS (vermilion)
        lhs_wash = make_marker_wash(eq[0], color=BLUE_TINT, buff_x=0.14, buff_y=0.10)
        rhs_wash = make_marker_wash(eq[2], color=RED_TINT, buff_x=0.14, buff_y=0.10)
        lhs_cap = zh_text("左边 → 化为系统函数 H(s)", font_size=20, color=BLUE_SYS, font=ZH_SANS_FONT)
        lhs_cap.next_to(lhs_wash, UP, buff=0.18)
        rhs_cap = zh_text("右边 → 决定代入方式", font_size=20, color=RED_POLE, font=ZH_SANS_FONT)
        rhs_cap.next_to(rhs_wash, UP, buff=0.18)

        underline = gentle_underline(eq, color=GOLD_CORE, stroke_width=2.6, buff=0.22, extra=0.30)

        # Three clean notebook chips for the target scenarios
        chip_labels = ["高数期末", "考研数学", "工科专业课"]
        chips = VGroup()
        for lbl in chip_labels:
            t = zh_text(lbl, font_size=24, color=INK_PRIMARY, font=ZH_FONT)
            box = RoundedRectangle(
                width=t.width + 0.56, height=t.height + 0.28, corner_radius=0.14,
                fill_color=BG_ELEVATED, fill_opacity=0.95,
                stroke_color=BG_BORDER, stroke_width=1.4,
            )
            t.move_to(box)
            chips.add(VGroup(box, t))
        chips.arrange(RIGHT, buff=0.42).move_to(DOWN * 1.15)

        # s01_1a: Write equation, highlight LHS vs RHS visually
        self.wait_cue("s01_1a")
        self.play_timed(FadeIn(kicker, shift=UP * 0.12), Write(eq), run_time=1.85, rate_func=ease_write)
        self.play_timed(
            Create(underline),
            FadeIn(lhs_wash),
            eq[0].animate.set_color(BLUE_SYS),
            FadeIn(rhs_wash),
            eq[2].animate.set_color(RED_POLE),
            run_time=1.05,
            rate_func=ease_out_cubic,
        )

        # s01_2a: Show brief correspondence labels above LHS / RHS
        self.wait_cue("s01_2a")
        self.play_timed(
            FadeOut(kicker),
            FadeIn(lhs_cap, shift=UP * 0.10),
            FadeIn(rhs_cap, shift=UP * 0.10),
            run_time=0.80,
            rate_func=ease_out_cubic,
        )

        # s01_2b: Reveal 3 scenario chips cleanly
        self.wait_cue("s01_2b")
        for chip in chips:
            self.play_timed(FadeIn(chip, shift=UP * 0.18), run_time=0.55, rate_func=ease_out_cubic)

        self.finish_scene(fade_time=0.55)


class S02_Title(BaseSyncedScene):
    """Title '强迫响应法', prerequisites, and briefly contrasting differential-operator clutter."""

    SCENE_ID = "S02"

    def construct(self) -> None:
        title = zh_text("强迫响应法", font_size=82, color=INK_PRIMARY, font=ZH_FONT)
        title.move_to(UP * 0.45)

        origin_note = zh_text("来自《信号与系统》", font_size=24, color=GRAY_MUTE, font=ZH_FONT)
        origin_note.next_to(title, RIGHT, buff=0.40, aligned_edge=DOWN).shift(UP * 0.16)

        accent_line = gentle_underline(title, color=BLUE_SYS, stroke_width=2.6, buff=0.22, extra=0.45)

        # Prerequisites pill
        prereq_txt = zh_text(
            "前置要求：基础微积分  +  简单虚数运算",
            font_size=24,
            color=BLUE_SYS,
            font=ZH_SANS_FONT,
            weight="MEDIUM",
        )
        prereq_box = RoundedRectangle(
            width=prereq_txt.width + 0.64, height=prereq_txt.height + 0.30, corner_radius=0.16,
            fill_color=BLUE_TINT, fill_opacity=0.80,
            stroke_color=BLUE_SYS, stroke_width=1.2, stroke_opacity=0.55,
        )
        prereq_txt.move_to(prereq_box)
        prereq = VGroup(prereq_box, prereq_txt).next_to(accent_line, DOWN, buff=0.58)

        # Subtle background formulas (showing the clutter of differential operator method)
        clutter_specs = [
            (r"\frac{1}{F(D)} e^{ax} = \frac{1}{F(a)} e^{ax}", [-4.3, 2.35, 0], 25),
            (r"\frac{1}{F(D)} e^{ax} = x \frac{1}{F'(a)} e^{ax}", [4.1, 2.25, 0], 24),
            (r"\frac{1}{F(D^2)} \sin(bx) = \frac{1}{F(-b^2)} \sin(bx)", [-3.9, -2.05, 0], 24),
            (r"\frac{1}{F(D)} P_n(x) = \left(\sum c_k D^k\right) P_n(x)", [4.0, -1.95, 0], 23),
            (r"\frac{1}{F(D)} e^{ax} V(x) = e^{ax} \frac{1}{F(D+a)} V(x)", [0.0, 2.95, 0], 23),
        ]
        clutter = VGroup()
        for tex, pos, fsz in clutter_specs:
            m = math_tex(tex, font_size=fsz, color=GRAY_SUB).move_to(pos)
            m.set_opacity(0.0)
            clutter.add(m)
        clutter.set_z_index(-10)
        self.add(clutter)

        # s02_1
        self.wait_cue("s02_1")
        self.play_timed(Write(title), run_time=1.45, rate_func=ease_write)
        self.play_timed(Create(accent_line), FadeIn(origin_note, shift=RIGHT * 0.14), run_time=0.75)

        # s02_2a: show prerequisite pill
        self.wait_cue("s02_2a")
        self.play_timed(FadeIn(prereq, shift=UP * 0.14), run_time=0.75, rate_func=ease_out_cubic)

        # s02_2b: gently erase "来自《信号与系统》"
        self.wait_cue("s02_2b")
        self.play_timed(FadeOut(origin_note, shift=UP * 0.12), run_time=0.85, rate_func=ease_smooth)

        # s02_3: show cluttered formulas briefly, then fade cleanly back to calm cream paper
        self.wait_cue("s02_3")
        self.play_timed(*[m.animate.set_opacity(0.26) for m in clutter], run_time=0.95)
        self.wait_timed(0.65)
        self.play_timed(*[m.animate.set_opacity(0.0) for m in clutter], run_time=1.05)

        # s02_4: subtle amber underline shift to launch main lesson
        self.wait_cue("s02_4")
        self.play_timed(accent_line.animate.set_color(GOLD_CORE), run_time=0.55)
        self.finish_scene(fade_time=0.55)
