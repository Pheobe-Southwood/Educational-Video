"""Case 1 scenes (Warm Cream v2.0): S07, S08 (System machine diagram), S09 (Live dual-orb sub), S10."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    Arrow,
    DashedLine,
    RoundedRectangle,
    ArcBetweenPoints,
    Write,
    FadeIn,
    FadeOut,
    Create,
    Indicate,
    MoveAlongPath,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
    UR,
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
    GREEN_ANS,
    GREEN_TINT,
    GRAY_MUTE,
    GRAY_SUB,
    ZH_FONT,
    ZH_SANS_FONT,
    zh_text,
    math_tex,
    ease_out_cubic,
    ease_in_out_quart,
    ease_smooth,
    ease_write,
)
from forced_response.components import (
    make_nav_bar,
    make_section_tag,
    make_rule_panel,
    make_minimal_card,
    make_highlight_box,
    make_marker_wash,
)
from forced_response.scenes.base import BaseSyncedScene


class S07_Case1Intro(BaseSyncedScene):
    """Case 1 intro and Ex 1 step 1: compute H(s) with clear LHS spotlight."""

    SCENE_ID = "S07"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "右边为 eˢ⁰ˣ，且 H(s₀) 存在", accent=GOLD_CORE, step_index=0, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.45)

        tag = make_section_tag("例 1", color=BLUE_SYS)
        eq = math_tex(r"y'' + y' + y", r"=", r"e^{-x}", font_size=56)
        eq[0].set_color(INK_PRIMARY)
        eq[1].set_color(INK_PRIMARY)
        eq[2].set_color(RED_POLE)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.34).move_to(UP * 2.15)

        lhs_wash = make_marker_wash(eq[0], color=BLUE_TINT, buff_x=0.12, buff_y=0.08)

        step1_lbl = zh_text("① 第一步：求系统函数 H(s)", font_size=26, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        step1_lbl.move_to(LEFT * 3.15 + UP * 0.35)

        hs_eq = math_tex(r"H(s)", r"=", r"\frac{1}{s^2 + s + 1}", font_size=52)
        hs_eq[0].set_color(BLUE_SYS)
        hs_eq[1].set_color(INK_PRIMARY)
        hs_eq[2].set_color(BLUE_SYS)
        hs_eq.move_to(LEFT * 3.05 + DOWN * 0.85)

        note_irred = zh_text("实数域无法因式分解，直接保留", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT)
        note_irred.next_to(hs_eq, DOWN, buff=0.42)

        # s07_1: reveal problem & case header
        self.wait_cue("s07_1")
        self.play_timed(FadeIn(prob_row, shift=UP * 0.14), run_time=0.80)

        # s07_2: highlight LHS and write H(s)
        self.wait_cue("s07_2")
        self.play_timed(
            FadeIn(lhs_wash),
            eq[0].animate.set_color(BLUE_SYS),
            FadeIn(step1_lbl, shift=UP * 0.10),
            run_time=0.60,
        )
        self.play_timed(Write(hs_eq), run_time=1.80, rate_func=ease_write)

        # s07_3: note irreducible
        self.wait_cue("s07_3")
        self.play_timed(FadeOut(lhs_wash), FadeIn(note_irred, shift=UP * 0.10), run_time=0.70)

        self.wait_until(self.timing.duration - 0.05)


class S08_Case1Rule(BaseSyncedScene):
    """Core rule + intuitive Forced Response machine diagram (Input -> H(s0) -> Output)."""

    SCENE_ID = "S08"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "右边为 eˢ⁰ˣ，且 H(s₀) 存在", accent=GOLD_CORE, step_index=1, total_steps=3)
        tag = make_section_tag("例 1", color=BLUE_SYS)
        eq = math_tex(r"y'' + y' + y", r"=", r"e^{-x}", font_size=56)
        eq[0].set_color(BLUE_SYS)
        eq[1].set_color(INK_PRIMARY)
        eq[2].set_color(RED_POLE)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.34).move_to(UP * 2.15)

        step1_lbl = zh_text("① 第一步：求系统函数 H(s)", font_size=26, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        step1_lbl.move_to(LEFT * 3.15 + UP * 0.35)
        hs_eq = math_tex(r"H(s)", r"=", r"\frac{1}{s^2 + s + 1}", font_size=52)
        hs_eq[0].set_color(BLUE_SYS)
        hs_eq[1].set_color(INK_PRIMARY)
        hs_eq[2].set_color(BLUE_SYS)
        hs_eq.move_to(LEFT * 3.05 + DOWN * 0.85)
        note_irred = zh_text("实数域无法因式分解，直接保留", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT)
        note_irred.next_to(hs_eq, DOWN, buff=0.42)
        self.add(nav, prob_row, step1_lbl, hs_eq, note_irred)

        # Right panel cleanly below prob_row!
        panel = make_rule_panel(width=6.35, height=3.85, accent_color=GOLD_CORE)
        panel.move_to(RIGHT * 3.25 + DOWN * 0.72)

        step2_lbl = zh_text("② 第二步：看右边，直接代入", font_size=25, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM")
        step2_lbl.move_to(panel.get_top() + DOWN * 0.48).align_to(panel.get_left() + RIGHT * 0.44, LEFT)

        # Mini block diagram: [ e^{s₀x} ] ---> [ H(s₀) ] ---> [ H(s₀)e^{s₀x} ]
        in_math = math_tex(r"e^{", r"s_0", r"x}", font_size=34)
        in_math[0].set_color(INK_PRIMARY)
        in_math[1].set_color(RED_POLE)
        in_math[2].set_color(INK_PRIMARY)
        in_box = RoundedRectangle(width=1.25, height=0.80, corner_radius=0.12, fill_color=RED_TINT, fill_opacity=0.85, stroke_color=RED_POLE, stroke_width=1.3)
        in_math.move_to(in_box)
        in_lbl = zh_text("输入", font_size=16, color=RED_POLE, font=ZH_SANS_FONT).next_to(in_box, UP, buff=0.08)
        in_grp = VGroup(in_box, in_math, in_lbl)

        mid_math = math_tex(r"H(", r"s_0", r")", font_size=34)
        mid_math[0].set_color(BLUE_SYS)
        mid_math[1].set_color(RED_POLE)
        mid_math[2].set_color(BLUE_SYS)
        mid_box = RoundedRectangle(width=1.55, height=0.88, corner_radius=0.12, fill_color=BLUE_TINT, fill_opacity=0.92, stroke_color=BLUE_SYS, stroke_width=1.8)
        mid_math.move_to(mid_box)
        mid_lbl = zh_text("代入求值", font_size=16, color=BLUE_SYS, font=ZH_SANS_FONT).next_to(mid_box, UP, buff=0.08)
        mid_grp = VGroup(mid_box, mid_math, mid_lbl)

        out_math = math_tex(r"H(s_0) e^{s_0 x}", font_size=28, color=GREEN_ANS)
        out_box = RoundedRectangle(width=1.95, height=0.80, corner_radius=0.12, fill_color=GREEN_TINT, fill_opacity=0.90, stroke_color=GREEN_ANS, stroke_width=1.5)
        out_math.move_to(out_box)
        out_lbl = zh_text("特解输出", font_size=16, color=GREEN_ANS, font=ZH_SANS_FONT).next_to(out_box, UP, buff=0.08)
        out_grp = VGroup(out_box, out_math, out_lbl)

        arr1 = Arrow(LEFT * 0.25, RIGHT * 0.25, buff=0, stroke_width=2.0, color=GRAY_SUB, max_tip_length_to_length_ratio=0.35)
        arr2 = Arrow(LEFT * 0.25, RIGHT * 0.25, buff=0, stroke_width=2.0, color=GRAY_SUB, max_tip_length_to_length_ratio=0.35)

        diagram = VGroup(in_grp, arr1, mid_grp, arr2, out_grp).arrange(RIGHT, buff=0.14)
        diagram.move_to(panel.get_center() + UP * 0.20 + RIGHT * 0.05)
        arr1.move_to([arr1.get_x(), in_box.get_y(), 0])
        arr2.move_to([arr2.get_x(), in_box.get_y(), 0])

        # Core gold formula at bottom of panel
        core_formula = math_tex(
            r"y^*", r"=", r"H(", r"s_0", r")", r"\,e^{", r"s_0", r"x}",
            font_size=48, color=GOLD_CORE,
        )
        core_formula[1].set_color(INK_PRIMARY)
        core_formula[3].set_color(RED_POLE)
        core_formula[6].set_color(RED_POLE)
        core_formula.move_to(panel.get_bottom() + UP * 0.85 + RIGHT * 0.05)
        glow_box = make_highlight_box(core_formula, color=GOLD_CORE, buff=0.20, stroke_width=2.0, fill_opacity=0.16)

        # s08_1
        self.wait_cue("s08_1")
        self.play_timed(FadeIn(panel, shift=LEFT * 0.16), FadeIn(step2_lbl, shift=UP * 0.10), run_time=0.75)

        # s08_2: show input box e^{s0 x}
        self.wait_cue("s08_2")
        self.play_timed(FadeIn(in_grp, shift=UP * 0.12), run_time=0.80)

        # s08_3: fly ghost copy of s_0 along arc into H(s_0) block
        self.wait_cue("s08_3")
        self.play_timed(Create(arr1), FadeIn(mid_grp, shift=UP * 0.12), run_time=0.75)
        ghost_s0 = in_math[1].copy().set_color(RED_POLE)
        arc_path = ArcBetweenPoints(in_math[1].get_center(), mid_math[1].get_center(), angle=-0.85)
        self.play_timed(MoveAlongPath(ghost_s0, arc_path), run_time=0.90, rate_func=ease_in_out_quart)
        self.play_timed(FadeOut(ghost_s0), Indicate(mid_math, color=GOLD_CORE, scale_factor=1.12), run_time=0.45)

        # s08_4: reveal output & core gold formula
        self.wait_cue("s08_4")
        self.play_timed(Create(arr2), FadeIn(out_grp, shift=RIGHT * 0.12), run_time=0.75)
        self.play_timed(Write(core_formula), run_time=1.65, rate_func=ease_write)
        self.play_timed(Create(glow_box), run_time=0.60)

        self.finish_scene(fade_time=0.50)


class S09_Ex1Solve(BaseSyncedScene):
    """Hand-held substitution with TWO red orbs flying into each `s` slot simultaneously!"""

    SCENE_ID = "S09"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "例 1 · 逐位代入演示", accent=GOLD_CORE, step_index=2, total_steps=3)
        tag = make_section_tag("例 1", color=BLUE_SYS)
        eq_lhs = math_tex(r"y'' + y' + y", font_size=52, color=BLUE_SYS)
        eq_eq = math_tex(r"=", font_size=52, color=INK_PRIMARY)
        eq_e = math_tex(r"e^{", r"-x", r"}", font_size=52)
        eq_e[0].set_color(INK_PRIMARY)
        eq_e[1].set_color(RED_POLE)
        eq_e[2].set_color(INK_PRIMARY)
        prob = VGroup(tag, eq_lhs, eq_eq, eq_e).arrange(RIGHT, buff=0.22).move_to(UP * 2.02)

        # Clean reference H(s) card with addressable s terms!
        ref_hs_l = math_tex(r"H(s) =", font_size=38, color=BLUE_SYS)
        ref_num = math_tex(r"1", font_size=36, color=INK_PRIMARY)
        ref_s2 = math_tex(r"s", font_size=36, color=BLUE_SYS)
        ref_exp2 = math_tex(r"2", font_size=26, color=BLUE_SYS).next_to(ref_s2, UR, buff=0.02).shift(DOWN * 0.06)
        ref_p1 = math_tex(r"+", font_size=34, color=INK_PRIMARY)
        ref_s1 = math_tex(r"s", font_size=36, color=BLUE_SYS)
        ref_p2 = math_tex(r"+ 1", font_size=36, color=INK_PRIMARY)
        ref_den = VGroup(VGroup(ref_s2, ref_exp2), ref_p1, ref_s1, ref_p2).arrange(RIGHT, buff=0.14)
        ref_bar = Line(LEFT * 1.15, RIGHT * 1.15, stroke_width=2.0, color=INK_PRIMARY)
        ref_bar.move_to([ref_den.get_center()[0], ref_den.get_top()[1] + 0.14, 0])
        ref_num.move_to([ref_den.get_center()[0], ref_bar.get_y() + 0.34, 0])
        ref_hs_l.next_to(ref_bar, LEFT, buff=0.20)
        ref_hs = VGroup(ref_hs_l, ref_num, ref_bar, ref_den).move_to(LEFT * 3.85 + UP * 0.55)
        ref_box = make_highlight_box(ref_hs, color=BLUE_SYS, buff=0.20, stroke_width=1.4, fill_opacity=0.08)

        self.add(nav, prob)
        self.play_timed(FadeIn(ref_box), FadeIn(ref_hs), run_time=0.55)

        # Dashed line from -x to s_0 = -1
        s0_lbl = math_tex(r"s_0 = -1", font_size=42, color=RED_POLE)
        s0_lbl.next_to(eq_e, DOWN, buff=0.82).shift(RIGHT * 0.30)
        s0_wash = make_marker_wash(s0_lbl, color=RED_TINT, buff_x=0.14, buff_y=0.08)
        dash = DashedLine(
            eq_e[1].get_bottom() + DOWN * 0.08,
            s0_lbl.get_top() + UP * 0.10,
            dash_length=0.09, color=RED_POLE, stroke_width=1.9,
        )

        # Substitution line: H(-1) = 1 / [(-1)^2 + (-1) + 1] = 1
        d1_left = math_tex(r"H(", r"-1", r")", r"=", font_size=46)
        d1_left[0].set_color(BLUE_SYS)
        d1_left[1].set_color(RED_POLE)
        d1_left[2].set_color(BLUE_SYS)
        d1_left[3].set_color(INK_PRIMARY)

        d1_num = math_tex(r"1", font_size=44, color=INK_PRIMARY)
        d1_bar = Line(LEFT * 2.15, RIGHT * 2.15, stroke_width=2.5, color=INK_PRIMARY)
        t_a = math_tex(r"(-1)^2", font_size=40, color=RED_POLE)
        t_b = math_tex(r"+ (-1)", font_size=40, color=RED_POLE)
        t_c = math_tex(r"+ 1", font_size=40, color=INK_PRIMARY)
        d1_den = VGroup(t_a, t_b, t_c).arrange(RIGHT, buff=0.20).move_to(DOWN * 0.50)
        d1_bar.move_to(UP * 0.02)
        d1_num.move_to(UP * 0.52)
        d1_frac = VGroup(d1_num, d1_bar, d1_den)
        d1_left.next_to(d1_bar, LEFT, buff=0.28)
        d1_res = math_tex(r"= \frac{1}{1 - 1 + 1} = 1", font_size=42, color=GOLD_CORE)
        d1_res.next_to(d1_bar, RIGHT, buff=0.28)
        VGroup(d1_left, d1_frac, d1_res).move_to(DOWN * 0.85)

        # Final y* = 1 · e^{-x} = e^{-x}
        d2 = math_tex(r"y^*", r"=", r"1 \cdot e^{-x}", r"=", r"e^{-x}", font_size=54, color=GREEN_ANS)
        d2[1].set_color(INK_PRIMARY)
        d2[3].set_color(INK_PRIMARY)
        d2.move_to(DOWN * 2.28)
        ans_box = make_highlight_box(d2, color=GREEN_ANS, buff=0.22, stroke_width=2.2, fill_opacity=0.14)

        # s09_1
        self.wait_cue("s09_1")
        e_wash = make_marker_wash(eq_e[1], color=RED_TINT, buff_x=0.07, buff_y=0.06)
        self.play_timed(FadeIn(e_wash), Indicate(eq_e, color=RED_POLE, scale_factor=1.08), run_time=0.80)

        # s09_2
        self.wait_cue("s09_2")
        self.play_timed(Create(dash), FadeIn(s0_wash), Write(s0_lbl), run_time=1.00)

        # s09_3a: fly TWO red ghost copies of -1 directly into BOTH s slots!
        self.wait_cue("s09_3a")
        self.play_timed(Write(d1_left), Create(d1_bar), Write(d1_num), run_time=0.65)
        w_s2 = make_marker_wash(ref_s2, color=RED_TINT, buff_x=0.06, buff_y=0.05)
        w_s1 = make_marker_wash(ref_s1, color=RED_TINT, buff_x=0.06, buff_y=0.05)
        orb1 = math_tex(r"-1", font_size=30, color=RED_POLE).move_to(s0_lbl.get_center())
        orb2 = math_tex(r"-1", font_size=30, color=RED_POLE).move_to(s0_lbl.get_center())
        self.play_timed(
            FadeIn(w_s2), FadeIn(w_s1),
            MoveAlongPath(orb1, ArcBetweenPoints(s0_lbl.get_center(), t_a.get_center(), angle=0.35)),
            MoveAlongPath(orb2, ArcBetweenPoints(s0_lbl.get_center(), t_b.get_center(), angle=-0.35)),
            run_time=1.05,
            rate_func=ease_in_out_quart,
        )
        self.play_timed(
            FadeOut(orb1), FadeOut(orb2),
            Write(t_a), Write(t_b), Write(t_c),
            run_time=0.85,
        )

        # s09_3b: arithmetic simplification "= 1/(1-1+1) = 1"
        self.wait_cue("s09_3b")
        self.play_timed(Write(d1_res), run_time=1.25, rate_func=ease_write)

        # s09_4: final answer
        self.wait_cue("s09_4")
        self.play_timed(Write(d2), run_time=1.65, rate_func=ease_write)
        self.play_timed(Create(ans_box), run_time=0.60)

        self.finish_scene(fade_time=0.55)


class S10_Practice1(BaseSyncedScene):
    """[练一练 1] warm ivory notebook card."""

    SCENE_ID = "S10"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "随堂练习", accent=GOLD_CORE, step_index=2, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=9.6, height=3.9, stroke_color=BLUE_SYS)
        card.move_to(UP * 0.12)

        tag = make_section_tag("练一练 1", color=GOLD_CORE)
        prompt = zh_text("求下列微分方程的特解", font_size=28, color=INK_PRIMARY, font=ZH_FONT)
        hdr = VGroup(tag, prompt).arrange(RIGHT, buff=0.26).move_to(UP * 1.15)

        eq = math_tex(r"y'' + 2y' - 3y", r"=", r"e^{2x}", font_size=58, color=INK_PRIMARY).move_to(DOWN * 0.08)
        eq[2].set_color(RED_POLE)

        foot = zh_text("建议暂停手算  ·  答案见视频末尾", font_size=22, color=GRAY_SUB, font=ZH_SANS_FONT).move_to(DOWN * 1.28)

        self.wait_cue("s10_1")
        self.play_timed(FadeIn(card), FadeIn(hdr, shift=UP * 0.12), run_time=0.65)
        self.play_timed(Write(eq), run_time=1.75, rate_func=ease_write)
        self.play_timed(FadeIn(foot, shift=UP * 0.10), run_time=0.55)

        self.finish_scene(fade_time=0.55)
