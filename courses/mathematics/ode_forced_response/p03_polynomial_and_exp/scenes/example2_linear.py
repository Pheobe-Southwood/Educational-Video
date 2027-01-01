"""Example 2 scenes for P3: y'' - y' + y = x (pure linear RHS -> traditional undetermined coefficients)."""

from __future__ import annotations

from manim import (
    VGroup,
    RoundedRectangle,
    Write,
    FadeIn,
    Create,
    Indicate,
    UP,
    DOWN,
    LEFT,
    RIGHT,
)
from shared.theme import (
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
    ease_out_cubic,
    ease_write,
)
from shared.components import (
    make_nav_bar,
    make_section_tag,
    make_minimal_card,
    make_highlight_box,
    make_marker_wash,
)
from shared.sync_scene import BaseSyncedScene
from helpers import make_small_tip_pill


class S08_Ex2Intro(BaseSyncedScene):
    """[例 2] Show y'' - y' + y = x and compare Taylor vs undetermined coefficients."""

    SCENE_ID = "S08"

    def construct(self) -> None:
        nav = make_nav_bar("例 2", "纯一次式：更轻松的妙招", accent=GOLD_CORE)
        self.play_timed(FadeIn(nav), run_time=0.40)

        tag = make_section_tag("例 2", color=GOLD_CORE)
        eq = math_tex(r"y'' - y' + y", r"=", r"x", font_size=56)
        eq[0].set_color(BLUE_SYS)
        eq[1].set_color(INK_PRIMARY)
        eq[2].set_color(RED_POLE)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.30).move_to(UP * 1.45)
        prob_card = make_minimal_card(width=prob_row.width + 1.2, height=1.22, stroke_color=GOLD_CORE).move_to(prob_row)
        prob_card.set_z_index(1)
        prob_row.set_z_index(3)

        # Dual comparison cards
        lx, rx = -3.05, 3.05
        l_card = make_minimal_card(width=5.45, height=2.45, stroke_color="#C9BEAA").move_to([lx, -0.78, 0])
        l_badge = make_section_tag("方法 A · 泰勒展开法", color=GRAY_SUB, tint="#ECE6D6").scale(0.88).move_to([lx, -0.02, 0])
        l_t1 = zh_text("令 s₀ = 0，计算 H(0) 与 H'(0)", font_size=22, color=GRAY_SUB, font=ZH_FONT).move_to([lx, -0.72, 0])
        l_t2 = zh_text("可行，但还要对分式求一次导", font_size=20, color=GRAY_MUTE, font=ZH_SANS_FONT).move_to([lx, -1.36, 0])
        l_card.set_z_index(1)
        VGroup(l_badge, l_t1, l_t2).set_z_index(3)

        r_card = make_minimal_card(width=5.45, height=2.45, stroke_color=GREEN_ANS).move_to([rx, -0.78, 0])
        r_badge = make_section_tag("方法 B · 待定系数法（推荐）", color=GREEN_ANS, tint=GREEN_TINT).scale(0.88).move_to([rx, -0.02, 0])
        r_t1 = VGroup(
            zh_text("直接设 ", font_size=23, color=GREEN_ANS, font=ZH_FONT, weight="MEDIUM"),
            math_tex(r"y^* = ax + b", font_size=29, color=GREEN_ANS),
        ).arrange(RIGHT, buff=0.08).move_to([rx, -0.72, 0])
        r_t2 = zh_text("几乎口算，计算量更轻松！", font_size=21, color=GREEN_ANS, font=ZH_SANS_FONT, weight="MEDIUM").move_to([rx, -1.36, 0])
        r_card.set_z_index(1)
        VGroup(r_badge, r_t1, r_t2).set_z_index(3)

        # s08_1
        self.wait_cue("s08_1")
        self.play_timed(FadeIn(prob_card), FadeIn(tag), Write(eq), run_time=1.05, rate_func=ease_write)

        # s08_2
        self.wait_cue("s08_2")
        self.play_timed(FadeIn(l_card, shift=UP * 0.10), FadeIn(l_badge), FadeIn(l_t1), FadeIn(l_t2), run_time=0.90)

        # s08_3
        self.wait_cue("s08_3")
        self.play_timed(FadeIn(r_card, shift=UP * 0.10), FadeIn(r_badge), Write(r_t1), FadeIn(r_t2), run_time=0.95)
        self.play_timed(Indicate(r_t2, color=GREEN_ANS, scale_factor=1.06), run_time=0.45)

        self.finish_scene(fade_time=0.45)


class S09_Ex2UndetCoeff(BaseSyncedScene):
    """[例 2] Full step-by-step traditional undetermined coefficients walkthrough + Taylor cross-check."""

    SCENE_ID = "S09"

    def construct(self) -> None:
        nav = make_nav_bar("例 2", "传统待定系数法详解", accent=GREEN_ANS)
        self.add(nav)

        ref = math_tex(r"y'' - y' + y = x", font_size=28, color=GRAY_SUB).move_to(UP * 2.48)
        self.add(ref)

        # Left column: Setup & substitute
        lx = -2.95
        l_card = make_minimal_card(width=6.00, height=3.85, stroke_color=BLUE_SYS).move_to([lx, -0.02, 0])
        s1_lbl = make_section_tag("1 · 设特解与求导", color=BLUE_SYS).scale(0.82).move_to([lx - 1.55, 1.48, 0])
        s1_y = math_tex(r"y^* = ax + b", font_size=34, color=INK_PRIMARY).move_to([lx, 0.86, 0])
        s1_d = math_tex(r"(y^*)' = a,\qquad (y^*)'' = 0", font_size=28, color=BLUE_SYS).move_to([lx, 0.18, 0])

        s2_lbl = make_section_tag("2 · 代回方程左边", color=GOLD_CORE).scale(0.82).move_to([lx - 1.55, -0.50, 0])
        s2_sub = math_tex(r"0 - a + (ax + b)", font_size=31, color=INK_PRIMARY).move_to([lx, -1.04, 0])
        s2_grp = math_tex(r"= ", r"a", r"x + ", r"(b - a)", font_size=33).move_to([lx, -1.62, 0])
        s2_grp[1].set_color(RED_POLE)
        s2_grp[3].set_color(GOLD_CORE)
        l_card.set_z_index(1)
        VGroup(s1_lbl, s1_y, s1_d, s2_lbl, s2_sub, s2_grp).set_z_index(3)

        # Right column: Match coefficients & solve
        rx = 3.22
        r_card = make_minimal_card(width=5.55, height=3.85, stroke_color=GREEN_ANS).move_to([rx, -0.02, 0])
        s3_lbl = make_section_tag("3 · 对比系数求解", color=GREEN_ANS, tint=GREEN_TINT).scale(0.82).move_to([rx - 1.32, 1.48, 0])
        cmp_eq = math_tex(r"a", r"x + ", r"(b-a)", r" = ", r"1", r"\cdot x + ", r"0", font_size=28).move_to([rx, 0.84, 0])
        cmp_eq[0].set_color(RED_POLE)
        cmp_eq[2].set_color(GOLD_CORE)
        cmp_eq[4].set_color(RED_POLE)
        cmp_eq[6].set_color(GOLD_CORE)
        w_a1 = make_marker_wash(cmp_eq[0], color=RED_TINT, buff_x=0.06, buff_y=0.05)
        w_a2 = make_marker_wash(cmp_eq[4], color=RED_TINT, buff_x=0.06, buff_y=0.05)
        w_b1 = make_marker_wash(cmp_eq[2], color=GOLD_TINT, buff_x=0.06, buff_y=0.05)
        w_b2 = make_marker_wash(cmp_eq[6], color=GOLD_TINT, buff_x=0.06, buff_y=0.05)

        sys_eq = math_tex(r"\begin{cases} a = 1 \\ b - a = 0 \;\implies\; b = 1 \end{cases}", font_size=29, color=INK_PRIMARY).move_to([rx, -0.10, 0])
        ans = math_tex(r"y^* = x + 1", font_size=44, color=GREEN_ANS).move_to([rx, -1.30, 0])
        ans_box = make_highlight_box(ans, color=GREEN_ANS, buff=0.18, stroke_width=2.2, fill_opacity=0.16)
        r_card.set_z_index(1)
        VGroup(w_a1, w_a2, w_b1, w_b2, ans_box).set_z_index(2)
        VGroup(s3_lbl, cmp_eq, sys_eq, ans).set_z_index(3)

        # Bottom Easter-egg cross-check pill
        check_pill = make_small_tip_pill(
            "彩蛋验算：泰勒法 H(0) = 1，H'(0) = 1  →  y* = 1·x + 1·1 = x + 1（完全一致！）",
            color=BLUE_SYS,
            tint=BLUE_TINT,
            font_size=19,
        ).move_to(DOWN * 2.38)

        # s09_1
        self.wait_cue("s09_1")
        self.play_timed(FadeIn(l_card, shift=UP * 0.08), FadeIn(s1_lbl), Write(s1_y), run_time=0.95, rate_func=ease_write)

        # s09_2
        self.wait_cue("s09_2")
        self.play_timed(Write(s1_d), run_time=0.85, rate_func=ease_write)

        # s09_3
        self.wait_cue("s09_3")
        self.play_timed(FadeIn(s2_lbl), Write(s2_sub), Write(s2_grp), run_time=1.20, rate_func=ease_write)

        # s09_4
        self.wait_cue("s09_4")
        self.play_timed(FadeIn(r_card, shift=UP * 0.08), FadeIn(s3_lbl), Write(cmp_eq), run_time=0.95, rate_func=ease_write)

        # s09_5
        self.wait_cue("s09_5")
        self.play_timed(FadeIn(w_a1), FadeIn(w_a2), FadeIn(w_b1), FadeIn(w_b2), Write(sys_eq), run_time=1.10, rate_func=ease_write)

        # s09_6
        self.wait_cue("s09_6")
        self.play_timed(Write(ans), Create(ans_box), run_time=0.85, rate_func=ease_write)
        self.play_timed(FadeIn(check_pill, shift=UP * 0.08), run_time=0.65)
        self.play_timed(Indicate(ans, color=GREEN_ANS, scale_factor=1.05), run_time=0.45)

        self.finish_scene(fade_time=0.48)
