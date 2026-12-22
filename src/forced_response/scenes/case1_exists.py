"""Case 1 scenes: S07 (Intro & Ex1 step 1), S08 (Core rule + arc), S09 (Ex1 substitution), S10 (Practice 1)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    Arrow,
    DashedLine,
    CurvedArrow,
    Write,
    FadeIn,
    FadeOut,
    Create,
    Indicate,
    MoveAlongPath,
    ArcBetweenPoints,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
    UL,
    UR,
    DL,
    DR,
)
from forced_response.theme import (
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
)
from forced_response.scenes.base import BaseSyncedScene


class S07_Case1Intro(BaseSyncedScene):
    """01:55 – 02:14: Case 1 introduction and Ex 1 Step 1 (compute H(s))."""

    SCENE_ID = "S07"

    def construct(self) -> None:
        nav = make_nav_bar(
            "情况一",
            "方程右边为 eˢ⁰ˣ，且 H(s₀) 存在",
            accent=GOLD_CORE,
        )
        self.play_timed(FadeIn(nav), run_time=0.45)

        # Problem banner
        tag = make_section_tag("例 1", color=BLUE_SYS)
        eq = math_tex(
            r"y'' + y' + y",
            r"=",
            r"e^{-x}",
            font_size=54,
        )
        eq[0].set_color(WHITE_SOFT)
        eq[1].set_color(WHITE_SOFT)
        eq[2].set_color(RED_POLE)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.34).move_to(UP * 1.65)

        # Left column step 1
        step1_lbl = zh_text("① 第一步：求系统函数 H(s)", font_size=26, color=BLUE_SYS, font=ZH_SANS_FONT)
        step1_lbl.move_to(LEFT * 3.1 + UP * 0.25)

        hs_eq = math_tex(
            r"H(s)",
            r"=",
            r"\frac{1}{s^2 + s + 1}",
            font_size=52,
        )
        hs_eq[0].set_color(BLUE_SYS)
        hs_eq[1].set_color(WHITE_SOFT)
        hs_eq[2].set_color(BLUE_SYS)
        hs_eq.move_to(LEFT * 3.0 + DOWN * 0.95)

        note_irred = zh_text(
            "实数域内无法因式分解，直接保留",
            font_size=20,
            color=GRAY_MUTE,
            font=ZH_SANS_FONT,
        )
        note_irred.next_to(hs_eq, DOWN, buff=0.42)

        # s07_1: Reveal problem statement cleanly
        self.wait_cue("s07_1")
        self.play_timed(FadeIn(prob_row, shift=UP * 0.14), run_time=0.85, rate_func=ease_out_cubic)
        self.play_timed(eq[0].animate.set_color(BLUE_SYS), run_time=0.85, rate_func=ease_smooth)

        # s07_2: Step 1 write H(s)
        self.wait_cue("s07_2")
        self.play_timed(FadeIn(step1_lbl, shift=UP * 0.10), run_time=0.55)
        self.play_timed(Write(hs_eq), run_time=2.05, rate_func=ease_write)

        # s07_3: Note irreducible denominator
        self.wait_cue("s07_3")
        self.play_timed(FadeIn(note_irred, shift=UP * 0.10), run_time=0.70)

        # Hold calmly into S08 (keep layout steady by quick gentle handoff)
        self.wait_until(self.timing.duration - 0.05)


class S08_Case1Rule(BaseSyncedScene):
    """02:14 – 02:35: Core rule panel with graceful curved s_0 substitution arc."""

    SCENE_ID = "S08"

    def construct(self) -> None:
        nav = make_nav_bar(
            "情况一",
            "方程右边为 eˢ⁰ˣ，且 H(s₀) 存在",
            accent=GOLD_CORE,
        )
        tag = make_section_tag("例 1", color=BLUE_SYS)
        eq = math_tex(r"y'' + y' + y", r"=", r"e^{-x}", font_size=54)
        eq[0].set_color(BLUE_SYS)
        eq[1].set_color(WHITE_SOFT)
        eq[2].set_color(RED_POLE)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.34).move_to(UP * 1.65)

        step1_lbl = zh_text("① 第一步：求系统函数 H(s)", font_size=26, color=BLUE_SYS, font=ZH_SANS_FONT)
        step1_lbl.move_to(LEFT * 3.1 + UP * 0.25)
        hs_eq = math_tex(r"H(s)", r"=", r"\frac{1}{s^2 + s + 1}", font_size=52)
        hs_eq[0].set_color(BLUE_SYS)
        hs_eq[1].set_color(WHITE_SOFT)
        hs_eq[2].set_color(BLUE_SYS)
        hs_eq.move_to(LEFT * 3.0 + DOWN * 0.95)
        note_irred = zh_text("实数域内无法因式分解，直接保留", font_size=20, color=GRAY_MUTE, font=ZH_SANS_FONT)
        note_irred.next_to(hs_eq, DOWN, buff=0.42)
        self.add(nav, prob_row, step1_lbl, hs_eq, note_irred)

        # Right column rule panel with warm gold left accent bar
        panel = make_rule_panel(width=6.05, height=3.65, accent_color=GOLD_CORE)
        panel.move_to(RIGHT * 3.15 + DOWN * 0.45)

        step2_lbl = zh_text("② 第二步：看方程右边", font_size=26, color=GOLD_CORE, font=ZH_SANS_FONT)
        step2_lbl.move_to(panel.get_top() + DOWN * 0.56).align_to(panel.get_left() + RIGHT * 0.45, LEFT)

        # Condition line
        cond_a = zh_text("若右边为", font_size=25, color=WHITE_SOFT, font=ZH_FONT)
        cond_e = math_tex(r"e^{", r"s_0", r"x}", font_size=36)
        cond_e[0].set_color(WHITE_SOFT)
        cond_e[1].set_color(RED_POLE)
        cond_e[2].set_color(WHITE_SOFT)
        cond_b = zh_text("，且", font_size=25, color=WHITE_SOFT, font=ZH_FONT)
        cond_h = math_tex(r"H(", r"s_0", r")", font_size=34)
        cond_h[0].set_color(BLUE_SYS)
        cond_h[1].set_color(RED_POLE)
        cond_h[2].set_color(BLUE_SYS)
        cond_c = zh_text("存在：", font_size=25, color=WHITE_SOFT, font=ZH_FONT)
        cond_row = VGroup(cond_a, cond_e, cond_b, cond_h, cond_c).arrange(RIGHT, buff=0.10)
        cond_row.next_to(step2_lbl, DOWN, buff=0.44).align_to(step2_lbl, LEFT)

        # Core gold formula
        core_formula = math_tex(
            r"y^*",
            r"=",
            r"H(", r"s_0", r")",
            r"\,e^{", r"s_0", r"x}",
            font_size=50,
            color=GOLD_CORE,
        )
        core_formula[3].set_color(RED_POLE)
        core_formula[6].set_color(RED_POLE)
        core_formula.next_to(cond_row, DOWN, buff=0.62)
        core_formula.set_x(panel.get_center()[0] + 0.05)

        # Subtle highlight line below core formula
        glow_box = make_highlight_box(core_formula, color=GOLD_CORE, buff=0.22, stroke_width=1.6, fill_opacity=0.07)

        # s08_1: Reveal panel gently
        self.wait_cue("s08_1")
        self.play_timed(FadeIn(panel, shift=LEFT * 0.16), FadeIn(step2_lbl, shift=UP * 0.10), run_time=0.80)

        # s08_2: Condition line
        self.wait_cue("s08_2")
        self.play_timed(Write(cond_row), run_time=1.65, rate_func=ease_write)

        # s08_3: Ghost copy of s_0 arcs gracefully into H(s_0)
        self.wait_cue("s08_3")
        ghost_s0 = cond_e[1].copy().set_color(RED_POLE).set_opacity(0.95)
        arc_path = ArcBetweenPoints(
            cond_e[1].get_center(),
            cond_h[1].get_center(),
            angle=-0.95,
        )
        self.play_timed(
            MoveAlongPath(ghost_s0, arc_path),
            run_time=1.05,
            rate_func=ease_in_out_quart,
        )
        self.play_timed(
            FadeOut(ghost_s0),
            Indicate(cond_h, color=GOLD_CORE, scale_factor=1.08),
            run_time=0.50,
        )

        # s08_4: Write final core formula & soft gold glow
        self.wait_cue("s08_4")
        self.play_timed(Write(core_formula), run_time=1.95, rate_func=ease_write)
        self.play_timed(Create(glow_box), run_time=0.65, rate_func=ease_out_cubic)

        self.finish_scene(fade_time=0.50)


class S09_Ex1Solve(BaseSyncedScene):
    """02:35 – 03:00: Hand-held substitution for Ex 1: s_0 = -1, H(-1) = 1, y* = e^{-x}."""

    SCENE_ID = "S09"

    def construct(self) -> None:
        nav = make_nav_bar(
            "情况一",
            "例 1 代入求解",
            accent=GOLD_CORE,
            math_suffix=r"y^* = H(s_0) e^{s_0 x}",
        )
        tag = make_section_tag("例 1", color=BLUE_SYS)
        eq_lhs = math_tex(r"y'' + y' + y", font_size=52, color=BLUE_SYS)
        eq_eq = math_tex(r"=", font_size=52, color=WHITE_SOFT)
        eq_e = math_tex(r"e^{", r"-x", r"}", font_size=52)
        eq_e[0].set_color(WHITE_SOFT)
        eq_e[1].set_color(RED_POLE)
        eq_e[2].set_color(WHITE_SOFT)
        prob = VGroup(tag, eq_lhs, eq_eq, eq_e).arrange(RIGHT, buff=0.22).move_to(UP * 1.95)

        # Compact reference H(s) on top-right
        ref_hs = math_tex(r"H(s) = \frac{1}{s^2 + s + 1}", font_size=36, color=BLUE_SYS)
        ref_hs.move_to(LEFT * 3.85 + UP * 0.65)
        ref_box = make_highlight_box(ref_hs, color=BLUE_SYS, buff=0.18, stroke_width=1.2, fill_opacity=0.05)

        self.add(nav, prob)
        self.play_timed(FadeIn(ref_hs), Create(ref_box), run_time=0.60)

        # Dashed drop-line from -x to s_0 = -1
        s0_lbl = math_tex(r"s_0 = -1", font_size=40, color=RED_POLE)
        s0_lbl.next_to(eq_e, DOWN, buff=0.95).shift(RIGHT * 0.25)
        dash = DashedLine(
            eq_e[1].get_bottom() + DOWN * 0.08,
            s0_lbl.get_top() + UP * 0.12,
            dash_length=0.09,
            color=RED_POLE,
            stroke_width=1.7,
        )

        # Derivation line 1: H(-1) = 1 / [ (-1)^2 + (-1) + 1 ] = 1
        d1_left = math_tex(r"H(", r"-1", r")", r"=", font_size=46)
        d1_left[0].set_color(BLUE_SYS)
        d1_left[1].set_color(RED_POLE)
        d1_left[2].set_color(BLUE_SYS)
        d1_left[3].set_color(WHITE_SOFT)

        d1_num = math_tex(r"1", font_size=44, color=WHITE_SOFT)
        d1_bar = Line(LEFT * 2.15, RIGHT * 2.15, stroke_width=2.3, color=WHITE_SOFT)
        t_a = math_tex(r"(-1)^2", font_size=40, color=RED_POLE)
        t_b = math_tex(r"+ (-1)", font_size=40, color=RED_POLE)
        t_c = math_tex(r"+ 1", font_size=40, color=WHITE_SOFT)
        d1_den = VGroup(t_a, t_b, t_c).arrange(RIGHT, buff=0.18).move_to(DOWN * 0.50)
        d1_bar.move_to(ORIGIN + UP * 0.02)
        d1_num.move_to(UP * 0.50)
        d1_frac = VGroup(d1_num, d1_bar, d1_den)

        d1_left.next_to(d1_bar, LEFT, buff=0.28)
        d1_res = math_tex(r"= 1", font_size=48, color=GOLD_CORE)
        d1_res.next_to(d1_bar, RIGHT, buff=0.30)

        d1_all = VGroup(d1_left, d1_frac, d1_res).move_to(DOWN * 0.55)

        # Derivation line 2: y* = 1 · e^{-x} = e^{-x}
        d2 = math_tex(
            r"y^*",
            r"=",
            r"1 \cdot e^{-x}",
            r"=",
            r"e^{-x}",
            font_size=54,
            color=GREEN_ANS,
        )
        d2[1].set_color(WHITE_SOFT)
        d2[3].set_color(WHITE_SOFT)
        d2.move_to(DOWN * 2.25)
        ans_box = make_highlight_box(d2, color=GREEN_ANS, buff=0.22, stroke_width=2.0, fill_opacity=0.06)

        # s09_1: subtle focus pulse on -x
        self.wait_cue("s09_1")
        self.play_timed(Indicate(eq_e, color=RED_POLE, scale_factor=1.08), run_time=0.85)

        # s09_2: draw dashed drop-line & write s_0 = -1
        self.wait_cue("s09_2")
        self.play_timed(Create(dash), Write(s0_lbl), run_time=1.05, rate_func=ease_write)

        # s09_3: write fraction frame, then fill denominator slowly piece by piece, then "= 1"
        self.wait_cue("s09_3")
        self.play_timed(Write(d1_left), Create(d1_bar), Write(d1_num), run_time=0.80, rate_func=ease_write)
        self.play_timed(Write(t_a), run_time=0.72, rate_func=ease_write)
        self.play_timed(Write(t_b), run_time=0.72, rate_func=ease_write)
        self.play_timed(Write(t_c), run_time=0.58, rate_func=ease_write)
        self.wait_timed(0.32)
        self.play_timed(Write(d1_res), run_time=0.65, rate_func=ease_write)

        # s09_4: final solution in mint green
        self.wait_cue("s09_4")
        self.play_timed(Write(d2), run_time=1.95, rate_func=ease_write)
        self.play_timed(Create(ans_box), run_time=0.65, rate_func=ease_out_cubic)

        self.finish_scene(fade_time=0.55)


class S10_Practice1(BaseSyncedScene):
    """03:00 – 03:12: [练一练 1] clean minimal card with calm hold."""

    SCENE_ID = "S10"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "随堂练习", accent=GOLD_CORE)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=9.2, height=3.8, stroke_color=BLUE_SYS, fill_opacity=0.85)
        card.move_to(ORIGIN + DOWN * 0.1)

        tag = make_section_tag("练一练 1", color=GOLD_CORE)
        prompt = zh_text("求下列微分方程的特解", font_size=28, color=WHITE_SOFT, font=ZH_FONT)
        hdr = VGroup(tag, prompt).arrange(RIGHT, buff=0.26).move_to(UP * 1.00)

        eq = math_tex(
            r"y'' + 2y' - 3y",
            r"=",
            r"e^{2x}",
            font_size=58,
            color=WHITE_SOFT,
        ).move_to(DOWN * 0.18)
        eq[2].set_color(RED_POLE)

        foot = zh_text(
            "建议暂停手算  ·  答案见视频末尾",
            font_size=22,
            color=GRAY_MUTE,
            font=ZH_SANS_FONT,
        ).move_to(DOWN * 1.38)

        self.wait_cue("s10_1")
        self.play_timed(FadeIn(card), FadeIn(hdr, shift=UP * 0.12), run_time=0.70)
        self.play_timed(Write(eq), run_time=1.80, rate_func=ease_write)
        self.play_timed(FadeIn(foot, shift=UP * 0.10), run_time=0.60)

        self.finish_scene(fade_time=0.55)
