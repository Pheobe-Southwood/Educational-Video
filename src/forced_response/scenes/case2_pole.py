"""Case 2 scenes: S11 (Pole conflict), S12 (Pole order), S13 (Cover-Sub-Multiply), S14 (Practice 2)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    Arrow,
    Write,
    FadeIn,
    FadeOut,
    Create,
    Indicate,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
    UR,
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
    make_frosted_mask,
)
from forced_response.scenes.base import BaseSyncedScene


class S11_Case2Conflict(BaseSyncedScene):
    """03:12 – 03:35: Introduce Case 2 and expose the zero-denominator pole conflict."""

    SCENE_ID = "S11"

    def construct(self) -> None:
        nav = make_nav_bar(
            "情况二",
            "方程右边为 eˢ⁰ˣ，但 H(s₀) 不存在",
            accent=RED_POLE,
        )
        self.play_timed(FadeIn(nav), run_time=0.45)

        tag = make_section_tag("例 2", color=RED_POLE)
        eq_l = math_tex(r"y'' - 3y' + 2y", r"=", font_size=54, color=WHITE_SOFT)
        eq_r_coef = math_tex(r"8e^{", font_size=54, color=WHITE_SOFT)
        eq_r_exp = math_tex(r"2", font_size=54, color=WHITE_SOFT)
        eq_r_x = math_tex(r"x}", font_size=54, color=WHITE_SOFT)
        # Keep the clean complete equation rendered properly via MathTex substrings
        eq = math_tex(r"y'' - 3y' + 2y", r"=", r"8e^{", r"2", r"x}", font_size=54)
        eq[0].set_color(BLUE_SYS)
        eq[1].set_color(WHITE_SOFT)
        eq[2].set_color(WHITE_SOFT)
        eq[3].set_color(WHITE_SOFT)
        eq[4].set_color(WHITE_SOFT)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.30).move_to(UP * 1.78)

        # Already computed H(s)
        st1 = zh_text("① 第一步：", font_size=26, color=BLUE_SYS, font=ZH_SANS_FONT)
        hs_l = math_tex(r"H(s) =", font_size=52, color=BLUE_SYS)
        hs_num = math_tex(r"1", font_size=48, color=WHITE_SOFT)
        hs_bar = Line(LEFT * 1.75, RIGHT * 1.75, stroke_width=2.4, color=WHITE_SOFT)
        f1 = math_tex(r"(s-1)", font_size=48, color=BLUE_SYS)
        f2 = math_tex(r"(s-2)", font_size=48, color=BLUE_SYS)
        hs_den = VGroup(f1, f2).arrange(RIGHT, buff=0.14).move_to(DOWN * 0.50)
        hs_bar.move_to(ORIGIN + UP * 0.02)
        hs_num.move_to(UP * 0.50)
        hs_frac = VGroup(hs_num, hs_bar, hs_den)
        hs_l.next_to(hs_bar, LEFT, buff=0.28)
        hs_grp = VGroup(hs_l, hs_frac).move_to(UP * 0.15 + RIGHT * 0.4)
        st1.next_to(hs_grp, LEFT, buff=0.45)

        # Conflict note
        s0_tex = math_tex(r"s_0 = 2", font_size=40, color=RED_POLE)
        imp = math_tex(r"\implies", font_size=40, color=GRAY_SUB)
        zero_tex = math_tex(r"(2 - 2) = 0", font_size=40, color=RED_POLE)
        no_exist = zh_text("（分母为零，H(2) 不存在）", font_size=24, color=RED_POLE, font=ZH_FONT)
        conflict_row = VGroup(s0_tex, imp, zero_tex, no_exist).arrange(RIGHT, buff=0.24).move_to(DOWN * 1.85)

        # Thin indicator line spanning full width under (s-2)
        pole_ul = Line(
            [f2.get_left()[0] + 0.04, f2.get_bottom()[1] - 0.10, 0],
            [f2.get_right()[0] - 0.04, f2.get_bottom()[1] - 0.10, 0],
            stroke_width=2.2,
            color=RED_POLE,
        )

        # s11_1: Present Case 2 problem
        self.wait_cue("s11_1")
        self.play_timed(FadeIn(prob_row, shift=UP * 0.14), run_time=0.80)

        # s11_2: Show H(s) already prepared
        self.wait_cue("s11_2")
        self.play_timed(FadeIn(st1), Write(hs_grp), run_time=1.45, rate_func=ease_write)

        # s11_3: Highlight exponent 2 -> s_0 = 2 (delicate red halo instead of tight crowding box)
        self.wait_cue("s11_3")
        exp_ul = Line(
            eq[3].get_bottom() + DOWN * 0.05 + LEFT * 0.03,
            eq[3].get_bottom() + DOWN * 0.05 + RIGHT * 0.03,
            stroke_width=2.2,
            color=RED_POLE,
        )
        self.play_timed(
            eq[3].animate.set_color(RED_POLE),
            Indicate(eq[3], color=RED_POLE, scale_factor=1.18),
            Create(exp_ul),
            Write(s0_tex),
            run_time=1.00,
            rate_func=ease_write,
        )

        # s11_4: Turn (s-2) coral red & show calm rational conflict note
        self.wait_cue("s11_4")
        self.play_timed(
            f2.animate.set_color(RED_POLE),
            Create(pole_ul),
            Write(VGroup(imp, zero_tex, no_exist)),
            run_time=1.45,
            rate_func=ease_write,
        )

        self.finish_scene(fade_time=0.45)


class S12_PoleOrder(BaseSyncedScene):
    """03:35 – 04:02: Build clear intuition for pole multiplicity m."""

    SCENE_ID = "S12"

    def construct(self) -> None:
        nav = make_nav_bar(
            "情况二",
            "认识「极点阶数」",
            accent=RED_POLE,
            math_suffix=r"m",
        )
        self.add(nav)

        # Large focused H(s) on the left-center
        hs_l = math_tex(r"H(s) =", font_size=62, color=BLUE_SYS)
        hs_num = math_tex(r"1", font_size=56, color=WHITE_SOFT)
        hs_bar = Line(LEFT * 2.15, RIGHT * 2.15, stroke_width=2.6, color=WHITE_SOFT)
        f1 = math_tex(r"(s-1)", font_size=56, color=BLUE_SYS)
        f2 = math_tex(r"(s-2)", font_size=56, color=RED_POLE)
        exp1 = math_tex(r"1", font_size=40, color=GOLD_CORE)
        hs_den = VGroup(f1, f2).arrange(RIGHT, buff=0.16).move_to(DOWN * 0.62)
        exp1.move_to(f2.get_corner(UR) + RIGHT * 0.14 + UP * 0.10)
        hs_bar.move_to(ORIGIN + UP * 0.02)
        hs_num.move_to(UP * 0.60)
        hs_frac = VGroup(hs_num, hs_bar, hs_den)
        hs_l.next_to(hs_bar, LEFT, buff=0.34)
        focus_hs = VGroup(hs_l, hs_frac).move_to(LEFT * 3.10 + UP * 0.10)
        exp1.move_to(f2.get_corner(UR) + RIGHT * 0.14 + UP * 0.12)

        # Right-hand concept panel (generous width for crisp padding)
        panel = make_rule_panel(width=6.35, height=3.45, accent_color=GOLD_CORE)
        panel.move_to(RIGHT * 3.32 + UP * 0.05)

        p_title = zh_text("极点阶数的判断", font_size=26, color=GOLD_CORE, font=ZH_SANS_FONT)
        p_title.move_to(panel.get_top() + DOWN * 0.56).align_to(panel.get_left() + RIGHT * 0.42, LEFT)

        rule_l1 = VGroup(
            zh_text("致零因子次数", font_size=24, color=WHITE_SOFT, font=ZH_FONT),
            math_tex(r"= m \implies", font_size=32, color=GOLD_CORE),
            zh_text("m 阶极点", font_size=24, color=GOLD_CORE, font=ZH_FONT, weight="MEDIUM"),
        ).arrange(RIGHT, buff=0.14)
        rule_l1.next_to(p_title, DOWN, buff=0.58).align_to(p_title, LEFT)

        rule_l2 = VGroup(
            zh_text("本题：", font_size=24, color=GRAY_SUB, font=ZH_FONT),
            math_tex(r"s_0 = 2", font_size=32, color=RED_POLE),
            zh_text("是", font_size=24, color=WHITE_SOFT, font=ZH_FONT),
            zh_text("一阶极点", font_size=26, color=GOLD_CORE, font=ZH_FONT, weight="MEDIUM"),
        ).arrange(RIGHT, buff=0.14)
        rule_l2.next_to(rule_l1, DOWN, buff=0.56).align_to(p_title, LEFT)

        m_eq = math_tex(r"(m = 1)", font_size=30, color=GOLD_CORE)
        m_eq.next_to(rule_l2, DOWN, buff=0.22).align_to(rule_l2[3], LEFT)

        # s12_1: Calm entrance
        self.wait_cue("s12_1")
        self.play_timed(FadeIn(focus_hs, shift=UP * 0.10), run_time=0.75)

        # s12_2: Pulse the zero-making factor (s-2)
        self.wait_cue("s12_2")
        pole_box = make_highlight_box(f2, color=RED_POLE, buff=0.11, stroke_width=2.0, fill_opacity=0.08)
        self.play_timed(
            Create(pole_box),
            Indicate(f2, color=RED_POLE, scale_factor=1.08),
            run_time=1.05,
        )

        # s12_3: Concept panel appears explaining m-th order pole
        self.wait_cue("s12_3")
        self.play_timed(FadeIn(panel, shift=LEFT * 0.15), FadeIn(p_title), run_time=0.65)
        self.play_timed(Write(rule_l1), run_time=1.65, rate_func=ease_write)

        # s12_4: Reveal warm gold superscript 1 on (s-2) and write 本题 conclusion
        self.wait_cue("s12_4")
        self.play_timed(
            FadeIn(exp1, shift=UP * 0.12),
            Indicate(exp1, color=GOLD_CORE, scale_factor=1.22),
            run_time=0.85,
        )
        self.play_timed(Write(rule_l2), FadeIn(m_eq, shift=UP * 0.08), run_time=1.45, rate_func=ease_write)

        self.finish_scene(fade_time=0.50)


class S13_CoverSubMultiply(BaseSyncedScene):
    """04:02 – 04:35: Signature '遮 · 代 · 乘 x^m/m!' frosted-glass mask demonstration."""

    SCENE_ID = "S13"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "核心口诀演示 · 例 2", accent=GOLD_CORE)
        self.add(nav)

        # Tiny reference equation at top-left cleanly below nav bar hairline
        ref_eq = math_tex(r"y'' - 3y' + 2y =", r"8e^{2x}", font_size=28)
        ref_eq[0].set_color(GRAY_SUB)
        ref_eq[1].set_color(RED_POLE)
        ref_eq.move_to(LEFT * 4.55 + UP * 2.52)
        self.add(ref_eq)

        # Big golden mantra centered above
        mantra_z = zh_text("遮", font_size=44, color=GOLD_CORE, font=ZH_FONT, weight="MEDIUM")
        d1 = zh_text("·", font_size=40, color=GRAY_SUB, font=ZH_SANS_FONT)
        mantra_d = zh_text("代", font_size=44, color=GOLD_CORE, font=ZH_FONT, weight="MEDIUM")
        d2 = zh_text("·", font_size=40, color=GRAY_SUB, font=ZH_SANS_FONT)
        mantra_m_txt = zh_text("乘", font_size=44, color=GOLD_CORE, font=ZH_FONT, weight="MEDIUM")
        mantra_frac = math_tex(r"\frac{x^m}{m!}", font_size=40, color=GOLD_CORE)
        mantra = VGroup(mantra_z, d1, mantra_d, d2, mantra_m_txt, mantra_frac).arrange(RIGHT, buff=0.26)
        mantra.move_to(UP * 2.18)

        # Left-center H(s) with crisp spacing so frosted mask never touches (s-1)
        hs_l = math_tex(r"H(s) =", font_size=50, color=BLUE_SYS)
        hs_num = math_tex(r"1", font_size=46, color=WHITE_SOFT)
        hs_bar = Line(LEFT * 1.88, RIGHT * 1.88, stroke_width=2.4, color=WHITE_SOFT)
        f1 = math_tex(r"(s-1)", font_size=46, color=BLUE_SYS)
        f2 = math_tex(r"(s-2)", font_size=46, color=RED_POLE)
        hs_den = VGroup(f1, f2).arrange(RIGHT, buff=0.28).move_to(DOWN * 0.48)
        hs_bar.move_to(ORIGIN + UP * 0.02)
        hs_num.move_to(UP * 0.48)
        hs_l.next_to(hs_bar, LEFT, buff=0.28)
        hs_grp = VGroup(hs_l, hs_num, hs_bar, hs_den).move_to(LEFT * 2.65 + UP * 0.56)

        # Frosted glass mask covering (s-2) cleanly
        mask = make_frosted_mask(f2, buff_x=0.09, buff_y=0.07)

        # Action 2: "代" substitution line with generous vertical clearance (zero arrow overlap!)
        sub_eq = math_tex(
            r"\left.\frac{1}{s-1}\right|_{s=2}",
            r"=",
            r"\frac{1}{2-1}",
            r"=",
            r"1",
            font_size=40,
        )
        sub_eq[0].set_color(BLUE_SYS)
        sub_eq[1].set_color(WHITE_SOFT)
        sub_eq[2].set_color(WHITE_SOFT)
        sub_eq[3].set_color(WHITE_SOFT)
        sub_eq[4].set_color(GOLD_CORE)
        sub_eq.move_to(LEFT * 2.55 + DOWN * 1.24)

        sub_arrow = Arrow(
            f1.get_bottom() + DOWN * 0.14,
            [f1.get_x(), sub_eq[0].get_top()[1] + 0.10, 0],
            buff=0, stroke_width=1.8, color=BLUE_SYS, max_tip_length_to_length_ratio=0.22,
        )

        # Action 3: Order lookup table on the right (generous gap below mantra!)
        tbl_panel = make_rule_panel(width=4.95, height=3.18, accent_color=BLUE_SYS)
        tbl_panel.move_to(RIGHT * 3.82 + DOWN * 0.30)
        tbl_title = zh_text("极点阶数对照", font_size=22, color=BLUE_SYS, font=ZH_SANS_FONT)
        tbl_title.move_to(tbl_panel.get_top() + DOWN * 0.40).align_to(tbl_panel.get_left() + RIGHT * 0.36, LEFT)

        r1 = math_tex(r"m = 1 \;\longrightarrow\; x", font_size=33, color=GOLD_CORE)
        r2 = math_tex(r"m = 2 \;\longrightarrow\; \frac{x^2}{2}", font_size=33, color=WHITE_SOFT)
        r3 = math_tex(r"m \ge 3 \;\longrightarrow\; \frac{x^m}{m!}", font_size=33, color=GRAY_SUB)
        r3_dots = math_tex(r"\dots", font_size=33, color=GRAY_MUTE)
        r3_full = VGroup(r3, r3_dots).arrange(RIGHT, buff=0.14)
        rows = VGroup(r1, r2, r3_full).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        rows.next_to(tbl_title, DOWN, buff=0.26).align_to(tbl_title, LEFT)

        # Action 4: Final assembled solution cleanly above subtitle zone
        final_eq = math_tex(
            r"y^* =",
            r"1",
            r"\cdot",
            r"x",
            r"\cdot",
            r"8e^{2x}",
            r"=",
            r"8xe^{2x}",
            font_size=48,
        )
        final_eq[0].set_color(WHITE_SOFT)
        final_eq[1].set_color(GOLD_CORE)
        final_eq[2].set_color(WHITE_SOFT)
        final_eq[3].set_color(GOLD_CORE)
        final_eq[4].set_color(WHITE_SOFT)
        final_eq[5].set_color(RED_POLE)
        final_eq[6].set_color(WHITE_SOFT)
        final_eq[7].set_color(GREEN_ANS)
        final_eq.move_to(DOWN * 2.50)
        final_box = make_highlight_box(final_eq[7], color=GREEN_ANS, buff=0.16, stroke_width=2.0, fill_opacity=0.07)

        # s13_1: Write golden mantra + show H(s)
        self.wait_cue("s13_1")
        self.play_timed(Write(mantra), run_time=1.85, rate_func=ease_write)
        self.play_timed(FadeIn(hs_grp, shift=UP * 0.10), run_time=0.65)

        # s13_2: "遮" — dim (s-2) to 15% and place minimalist frosted-glass mask
        self.wait_cue("s13_2")
        self.play_timed(
            Indicate(mantra_z, color=GOLD_CORE, scale_factor=1.15),
            f2.animate.set_opacity(0.15),
            FadeIn(mask),
            run_time=0.90,
            rate_func=ease_smooth,
        )

        # s13_3: "代" — substitute s=2 into remaining 1/(s-1)
        self.wait_cue("s13_3")
        self.play_timed(
            Indicate(mantra_d, color=GOLD_CORE, scale_factor=1.15),
            Create(sub_arrow),
            run_time=0.65,
        )
        self.play_timed(Write(sub_eq), run_time=1.75, rate_func=ease_write)

        # s13_4: "乘 x^m/m!" — reveal table & m=1 row
        self.wait_cue("s13_4")
        self.play_timed(
            Indicate(VGroup(mantra_m_txt, mantra_frac), color=GOLD_CORE, scale_factor=1.08),
            FadeIn(tbl_panel, shift=LEFT * 0.12),
            FadeIn(tbl_title),
            Write(r1),
            run_time=1.25,
            rate_func=ease_write,
        )

        # s13_5: m=2 and m>=3 rows (dry humor: ellipsis softly fades out)
        self.wait_cue("s13_5")
        self.play_timed(Write(r2), run_time=0.95, rate_func=ease_write)
        self.play_timed(Write(r3_full), run_time=1.00, rate_func=ease_write)
        self.wait_timed(0.65)
        self.play_timed(FadeOut(r3_dots), run_time=0.75)

        # s13_6: Assemble complete answer; gently blink 8e^{2x} at top
        self.wait_cue("s13_6")
        self.play_timed(
            Write(final_eq[:5]),
            run_time=1.10,
            rate_func=ease_write,
        )
        self.play_timed(
            Indicate(ref_eq[1], color=RED_POLE, scale_factor=1.14),
            Write(final_eq[5]),
            run_time=0.90,
            rate_func=ease_write,
        )
        self.play_timed(
            Write(final_eq[6:]),
            run_time=0.90,
            rate_func=ease_write,
        )
        self.play_timed(Create(final_box), run_time=0.65, rate_func=ease_out_cubic)

        self.finish_scene(fade_time=0.55)


class S14_Practice2(BaseSyncedScene):
    """04:35 – 04:45: [练一练 2] clean minimal card hinting at pole order."""

    SCENE_ID = "S14"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "随堂练习", accent=RED_POLE)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=9.4, height=3.85, stroke_color=RED_POLE, fill_opacity=0.85)
        card.move_to(ORIGIN + DOWN * 0.10)

        tag = make_section_tag("练一练 2", color=GOLD_CORE)
        prompt = zh_text("求下列微分方程的特解", font_size=28, color=WHITE_SOFT, font=ZH_FONT)
        hdr = VGroup(tag, prompt).arrange(RIGHT, buff=0.26).move_to(UP * 1.00)

        eq = math_tex(
            r"y'' + 4y' + 4y",
            r"=",
            r"e^{-2x}",
            font_size=58,
            color=WHITE_SOFT,
        ).move_to(DOWN * 0.18)
        eq[2].set_color(RED_POLE)

        hint = zh_text(
            "提示：先因式分解 H(s)，注意观察极点阶数",
            font_size=23,
            color=GOLD_CORE,
            font=ZH_SANS_FONT,
        ).move_to(DOWN * 1.38)

        self.wait_cue("s14_1")
        self.play_timed(FadeIn(card), FadeIn(hdr, shift=UP * 0.12), run_time=0.65)
        self.play_timed(Write(eq), run_time=1.80, rate_func=ease_write)

        self.wait_cue("s14_2")
        self.play_timed(FadeIn(hint, shift=UP * 0.10), run_time=0.65)

        self.finish_scene(fade_time=0.55)
