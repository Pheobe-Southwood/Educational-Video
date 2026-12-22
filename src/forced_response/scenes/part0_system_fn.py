"""Part 0 scenes: S03 (Concept), S04 (Iconic H(s) morph), S05 (Ex 0 timer), S06 (Ex 0 solution)."""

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
    Transform,
    ReplacementTransform,
    TransformMatchingTex,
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
    make_highlight_box,
    make_thin_progress_bar,
)
from forced_response.scenes.base import BaseSyncedScene


class S03_Concept(BaseSyncedScene):
    """00:35 – 01:00: Define 2nd-order linear constant-coeff nonhomogeneous ODE & solution structure."""

    SCENE_ID = "S03"

    def construct(self) -> None:
        nav = make_nav_bar("第零部分", "概念界定 · 什么是强迫响应法的适用对象", accent=BLUE_SYS)
        self.play_timed(FadeIn(nav), run_time=0.50)

        # Equation pieces separated cleanly for precise highlighting
        c1 = math_tex(r"1", font_size=56, color=BLUE_SYS)
        y2 = math_tex(r"y''", font_size=56, color=WHITE_SOFT)
        p1 = math_tex(r"+", font_size=56, color=WHITE_SOFT)
        c3 = math_tex(r"3", font_size=56, color=WHITE_SOFT)
        y1 = math_tex(r"y'", font_size=56, color=WHITE_SOFT)
        p2 = math_tex(r"+", font_size=56, color=WHITE_SOFT)
        c2 = math_tex(r"2", font_size=56, color=WHITE_SOFT)
        y0 = math_tex(r"y", font_size=56, color=WHITE_SOFT)
        eq_sign = math_tex(r"=", font_size=56, color=WHITE_SOFT)
        rhs = math_tex(r"e^{x}", font_size=56, color=WHITE_SOFT)

        t1 = VGroup(y2)
        t2 = VGroup(c3, y1).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        t3 = VGroup(c2, y0).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        eq_core = VGroup(t1, p1, t2, p2, t3, eq_sign, rhs).arrange(RIGHT, buff=0.24)
        eq_core.move_to(UP * 0.85 + RIGHT * 0.15)
        y2.align_to(y0, DOWN)
        y1.align_to(y0, DOWN)
        c3.align_to(y0, DOWN)
        c2.align_to(y0, DOWN)
        p1.move_to([p1.get_x(), y0.get_center()[1], 0])
        p2.move_to([p2.get_x(), y0.get_center()[1], 0])
        eq_sign.move_to([eq_sign.get_x(), y0.get_center()[1], 0])
        rhs.align_to(y0, DOWN).shift(UP * 0.02)

        c1.next_to(y2, LEFT, buff=0.06).align_to(y0, DOWN)
        c1.set_opacity(0.0)

        # Annotations
        arr_order = Arrow(
            y2.get_bottom() + DOWN * 0.72, y2.get_bottom() + DOWN * 0.10,
            buff=0, stroke_width=1.8, color=GOLD_CORE, max_tip_length_to_length_ratio=0.18,
        )
        lbl_order = zh_text("最高二阶导", font_size=22, color=GOLD_CORE, font=ZH_SANS_FONT)
        lbl_order.next_to(arr_order, DOWN, buff=0.12)
        grp_order = VGroup(arr_order, lbl_order)

        lbl_coeff = zh_text("常数", font_size=22, color=BLUE_SYS, font=ZH_SANS_FONT)
        line_c = Line(
            c1.get_bottom() + DOWN * 0.34, c2.get_bottom() + DOWN * 0.34,
            stroke_width=1.5, color=BLUE_SYS, stroke_opacity=0.65,
        )
        lbl_coeff.next_to(line_c, DOWN, buff=0.10)
        tick_c1 = Line(c1.get_bottom() + DOWN * 0.10, [c1.get_x(), line_c.get_y(), 0], stroke_width=1.3, color=BLUE_SYS, stroke_opacity=0.7)
        tick_c3 = Line(c3.get_bottom() + DOWN * 0.10, [c3.get_x(), line_c.get_y(), 0], stroke_width=1.3, color=BLUE_SYS, stroke_opacity=0.7)
        tick_c2 = Line(c2.get_bottom() + DOWN * 0.10, [c2.get_x(), line_c.get_y(), 0], stroke_width=1.3, color=BLUE_SYS, stroke_opacity=0.7)
        grp_coeff = VGroup(tick_c1, tick_c3, tick_c2, line_c, lbl_coeff)

        arr_rhs = Arrow(
            rhs.get_bottom() + DOWN * 0.72, rhs.get_bottom() + DOWN * 0.10,
            buff=0, stroke_width=1.8, color=RED_POLE, max_tip_length_to_length_ratio=0.18,
        )
        lbl_rhs = math_tex(r"\neq 0", font_size=30, color=RED_POLE)
        lbl_rhs.next_to(arr_rhs, DOWN, buff=0.10)
        grp_rhs = VGroup(arr_rhs, lbl_rhs)

        # Bottom solution composition row
        sol_full = zh_text("全部通解", font_size=32, color=WHITE_SOFT, font=ZH_FONT)
        sol_eq = math_tex(r"=", font_size=40, color=WHITE_SOFT)
        sol_hom = zh_text("齐次通解", font_size=32, color=GRAY_SUB, font=ZH_FONT)
        sol_plus = math_tex(r"+", font_size=40, color=WHITE_SOFT)
        sol_part = zh_text("特解", font_size=34, color=GOLD_CORE, font=ZH_FONT, weight="MEDIUM")
        sol_row = VGroup(sol_full, sol_eq, sol_hom, sol_plus, sol_part).arrange(RIGHT, buff=0.28)
        sol_row.move_to(DOWN * 1.35)
        part_box = make_highlight_box(sol_part, color=GOLD_CORE, buff=0.15, stroke_width=2.0, fill_opacity=0.08)

        # s03_1: Hint equation structure softly right from start
        self.wait_cue("s03_1")
        subtitle_tag = zh_text(
            "目标：高效求解二阶常系数非齐次微分方程的「特解」",
            font_size=24,
            color=GRAY_SUB,
            font=ZH_SANS_FONT,
        ).move_to(UP * 2.15)
        self.play_timed(FadeIn(subtitle_tag, shift=UP * 0.12), run_time=0.75)

        # s03_2: Write example equation
        self.wait_cue("s03_2")
        self.play_timed(Write(eq_core), run_time=1.85, rate_func=ease_write)

        # s03_3: "二阶" highlight
        self.wait_cue("s03_3")
        self.play_timed(
            y2.animate.set_color(GOLD_CORE),
            Indicate(y2, color=GOLD_CORE, scale_factor=1.10),
            FadeIn(grp_order, shift=UP * 0.12),
            run_time=0.90,
            rate_func=ease_out_cubic,
        )

        # s03_4: "常系数" -> reveal implicit 1 and color 1, 3, 2 blue
        self.wait_cue("s03_4")
        self.play_timed(
            FadeOut(grp_order),
            y2.animate.set_color(WHITE_SOFT),
            c1.animate.set_opacity(1.0),
            c3.animate.set_color(BLUE_SYS),
            c2.animate.set_color(BLUE_SYS),
            FadeIn(grp_coeff, shift=UP * 0.10),
            run_time=0.95,
            rate_func=ease_smooth,
        )

        # s03_5: "非齐次" -> rhs coral red + != 0
        self.wait_cue("s03_5")
        self.play_timed(
            FadeOut(grp_coeff),
            rhs.animate.set_color(RED_POLE),
            FadeIn(grp_rhs, shift=UP * 0.10),
            run_time=0.85,
            rate_func=ease_smooth,
        )

        # s03_6: Solution composition + gold box around 特解
        self.wait_cue("s03_6")
        self.play_timed(
            FadeOut(grp_rhs),
            FadeOut(subtitle_tag),
            run_time=0.45,
        )
        self.play_timed(Write(sol_row), run_time=1.85, rate_func=ease_write)
        self.play_timed(Create(part_box), run_time=0.65, rate_func=ease_out_cubic)

        self.finish_scene(fade_time=0.55)


class S04_SystemFunctionMorph(BaseSyncedScene):
    """01:00 – 01:28: Signature 3B1B morph turning y'' + 2y' + y = e^x into H(s) = 1/(s+1)^2."""

    SCENE_ID = "S04"

    def construct(self) -> None:
        nav = make_nav_bar("第零部分", "系统函数 H(s) 的由来", accent=BLUE_SYS)
        self.play_timed(FadeIn(nav), run_time=0.45)

        hint_top = zh_text(
            "只看左边  ·  导数变 s 的幂  ·  移到分母",
            font_size=22,
            color=GRAY_SUB,
            font=ZH_SANS_FONT,
        ).move_to(UP * 2.10)

        # Initial equation (split into clean addressable sub-mobjects)
        t_y2 = math_tex(r"y''", font_size=62, color=WHITE_SOFT)
        t_p1 = math_tex(r"+", font_size=62, color=WHITE_SOFT)
        t_2 = math_tex(r"2", font_size=62, color=WHITE_SOFT)
        t_y1 = math_tex(r"y'", font_size=62, color=WHITE_SOFT)
        t_p2 = math_tex(r"+", font_size=62, color=WHITE_SOFT)
        t_y0 = math_tex(r"y", font_size=62, color=WHITE_SOFT)
        t_eq = math_tex(r"=", font_size=62, color=WHITE_SOFT)
        t_rhs = math_tex(r"e^{x}", font_size=62, color=RED_POLE)

        init_eq = VGroup(t_y2, t_p1, t_2, t_y1, t_p2, t_y0, t_eq, t_rhs).arrange(RIGHT, buff=0.22)
        init_eq.move_to(ORIGIN)
        # Align baselines neatly
        y_base = t_y0.get_bottom()[1]
        for mob in (t_y2, t_2, t_y1, t_y0, t_rhs):
            mob.align_to(t_y0, DOWN)
        t_rhs.shift(UP * 0.02)
        for op in (t_p1, t_p2, t_eq):
            op.move_to([op.get_x(), t_y0.get_center()[1], 0])

        # Left-only centered target positions
        lhs_group = VGroup(t_y2, t_p1, t_2, t_y1, t_p2, t_y0)

        # s04_1: Write the equation gracefully
        self.wait_cue("s04_1")
        self.play_timed(Write(init_eq), run_time=1.80, rate_func=ease_write)

        # s04_2: "只看方程左边" -> fade = e^x and glide LHS to center
        self.wait_cue("s04_2")
        shift_x = -lhs_group.get_center()[0]
        self.play_timed(
            FadeOut(t_eq, shift=RIGHT * 0.35),
            FadeOut(t_rhs, shift=RIGHT * 0.35),
            FadeIn(hint_top, shift=UP * 0.12),
            lhs_group.animate.shift(RIGHT * shift_x),
            run_time=1.05,
            rate_func=ease_in_out_quart,
        )

        # Replacement tokens (matched to centered LHS)
        s2_tok = math_tex(r"s^2", font_size=62, color=BLUE_SYS).move_to(t_y2.get_center()).align_to(t_y0, DOWN)
        s1_tok = math_tex(r"s", font_size=62, color=BLUE_SYS).move_to(t_y1.get_center()).align_to(t_y0, DOWN)
        one_tok = math_tex(r"1", font_size=62, color=BLUE_SYS).move_to(t_y0.get_center()).align_to(t_y0, DOWN)

        # s04_3: y'' -> s^2
        self.wait_cue("s04_3")
        self.play_timed(ReplacementTransform(t_y2, s2_tok), run_time=0.68, rate_func=ease_in_out_quart)

        # s04_4: y' -> s
        self.wait_cue("s04_4")
        self.play_timed(ReplacementTransform(t_y1, s1_tok), run_time=0.62, rate_func=ease_in_out_quart)

        # s04_5: y -> 1
        self.wait_cue("s04_5")
        self.play_timed(ReplacementTransform(t_y0, one_tok), run_time=0.60, rate_func=ease_in_out_quart)

        # Gather polynomial nicely spaced
        poly = VGroup(s2_tok, t_p1, t_2, s1_tok, t_p2, one_tok)

        # s04_6: Drop polynomial into denominator, draw fraction bar, float "1" into numerator
        self.wait_cue("s04_6")
        denom_target = poly.copy().arrange(RIGHT, buff=0.18).move_to(DOWN * 0.56)
        # Re-align operator baselines on target
        denom_target[1].move_to([denom_target[1].get_x(), denom_target[5].get_center()[1], 0])
        denom_target[4].move_to([denom_target[4].get_x(), denom_target[5].get_center()[1], 0])
        denom_target[2].align_to(denom_target[5], DOWN)
        denom_target[3].align_to(denom_target[5], DOWN)
        denom_target[0].align_to(denom_target[5], DOWN)

        frac_line = Line(
            LEFT * (denom_target.width / 2 + 0.22),
            RIGHT * (denom_target.width / 2 + 0.22),
            stroke_width=2.6,
            color=WHITE_SOFT,
        ).move_to(ORIGIN + UP * 0.08)

        numer = math_tex(r"1", font_size=60, color=WHITE_SOFT).move_to(UP * 0.68)
        numer_start = numer.copy().shift(UP * 0.60).set_opacity(0.0)
        numer.set_opacity(1.0)

        self.play_timed(
            Transform(poly, denom_target),
            Create(frac_line),
            FadeIn(numer, shift=DOWN * 0.45),
            run_time=1.15,
            rate_func=ease_in_out_quart,
        )

        # s04_7: Factor denominator cleanly into (s+1)^2
        self.wait_cue("s04_7")
        factored_denom = math_tex(r"(s+1)^2", font_size=62, color=BLUE_SYS).move_to(DOWN * 0.58)
        new_frac_line = Line(
            LEFT * (factored_denom.width / 2 + 0.24),
            RIGHT * (factored_denom.width / 2 + 0.24),
            stroke_width=2.6,
            color=WHITE_SOFT,
        ).move_to(UP * 0.08)

        self.play_timed(
            ReplacementTransform(poly, factored_denom),
            Transform(frac_line, new_frac_line),
            run_time=1.15,
            rate_func=ease_in_out_quart,
        )

        # s04_8: Shift right and write H(s) =
        self.wait_cue("s04_8")
        frac_grp = VGroup(numer, frac_line, factored_denom)
        hs_prefix = math_tex(r"H(s)", r"=", font_size=62)
        hs_prefix[0].set_color(BLUE_SYS)
        hs_prefix[1].set_color(WHITE_SOFT)

        target_shift = RIGHT * 1.15
        hs_prefix.next_to(frac_grp.copy().shift(target_shift), LEFT, buff=0.28)
        hs_prefix.shift(UP * (frac_line.get_y() - hs_prefix[1].get_y()))

        # Recenter entire formula around x=0
        full_x = (hs_prefix.get_left()[0] + frac_grp.copy().shift(target_shift).get_right()[0]) / 2
        self.play_timed(
            frac_grp.animate.shift(target_shift - RIGHT * full_x),
            run_time=0.70,
            rate_func=ease_in_out_quart,
        )
        hs_prefix.shift(LEFT * full_x)
        self.play_timed(Write(hs_prefix), run_time=1.00, rate_func=ease_write)

        # Subtle highlight frame around final H(s)
        full_hs = VGroup(hs_prefix, frac_grp)
        box = make_highlight_box(full_hs, color=BLUE_SYS, buff=0.30, stroke_width=1.8, fill_opacity=0.05)
        self.play_timed(Create(box), run_time=0.65, rate_func=ease_out_cubic)

        self.finish_scene(fade_time=0.55)


class S05_Ex0Pause(BaseSyncedScene):
    """01:28 – 01:40: [例 0] practice question with serene 3-second countdown bar."""

    SCENE_ID = "S05"

    def construct(self) -> None:
        nav = make_nav_bar("第零部分", "小试牛刀 · 练习写出系统函数", accent=BLUE_SYS)
        self.play_timed(FadeIn(nav), run_time=0.40)

        tag = make_section_tag("例 0", color=BLUE_SYS)
        prompt = zh_text("写出下列微分方程的系统函数", font_size=30, color=WHITE_SOFT, font=ZH_FONT)
        prompt_m = math_tex(r"H(s)", font_size=36, color=BLUE_SYS)
        header = VGroup(tag, prompt, prompt_m).arrange(RIGHT, buff=0.22).move_to(UP * 1.45)

        eq = math_tex(
            r"y'' - 5y' + 6y",
            r"=",
            r"\frac{1}{2} e^{x} \cos 2x",
            font_size=56,
            color=WHITE_SOFT,
        ).move_to(UP * 0.12)

        track, active = make_thin_progress_bar(width=5.6, color=GOLD_CORE)
        track.move_to(DOWN * 1.65)
        active.move_to(DOWN * 1.65)
        note = zh_text("可暂停思考", font_size=22, color=GRAY_MUTE, font=ZH_SANS_FONT)
        note.next_to(track, DOWN, buff=0.24)

        self.wait_cue("s05_1")
        self.play_timed(FadeIn(header, shift=UP * 0.12), run_time=0.60)
        self.play_timed(Write(eq), run_time=1.95, rate_func=ease_write)

        # Wait until narration ends, then run smooth 3.0s silent countdown bar
        self.wait_until(self.timing.seg("s05_1").end + 0.15)
        self.play_timed(FadeIn(track), FadeIn(active), FadeIn(note), run_time=0.30)

        # Shrink bar smoothly from full width to left anchor over exact 3.0s
        left_anchor = track.get_left()
        self.play_timed(
            active.animate.put_start_and_end_on(left_anchor, left_anchor + RIGHT * 0.01),
            run_time=3.00,
            rate_func=lambda t: t,  # linear timer!
        )

        self.finish_scene(fade_time=0.45)


class S06_Ex0Solution(BaseSyncedScene):
    """01:40 – 01:55: [例 0] step-by-step derivation synchronized with voiceover."""

    SCENE_ID = "S06"

    def construct(self) -> None:
        nav = make_nav_bar("第零部分", "例 0 解析", accent=BLUE_SYS)
        self.add(nav)

        tag = make_section_tag("例 0", color=BLUE_SYS)
        eq_lhs = math_tex(r"y'' - 5y' + 6y", font_size=50, color=WHITE_SOFT)
        eq_rhs = math_tex(r"= \frac{1}{2} e^{x} \cos 2x", font_size=50, color=WHITE_SOFT)
        eq_row = VGroup(tag, eq_lhs, eq_rhs).arrange(RIGHT, buff=0.26).move_to(UP * 1.85)
        self.add(eq_row)

        # Line 1: H(s) = 1 / (s^2 - 5s + 6)
        l1_hs = math_tex(r"H(s)", r"=", font_size=52)
        l1_hs[0].set_color(BLUE_SYS)
        l1_hs[1].set_color(WHITE_SOFT)
        l1_num = math_tex(r"1", font_size=48, color=WHITE_SOFT)
        l1_bar = Line(LEFT * 1.65, RIGHT * 1.65, stroke_width=2.4, color=WHITE_SOFT)
        l1_s2 = math_tex(r"s^2", font_size=48, color=BLUE_SYS)
        l1_5s = math_tex(r"- 5s", font_size=48, color=BLUE_SYS)
        l1_6 = math_tex(r"+ 6", font_size=48, color=BLUE_SYS)
        l1_den = VGroup(l1_s2, l1_5s, l1_6).arrange(RIGHT, buff=0.18)
        l1_den.move_to([0, -0.50, 0])
        l1_5s.align_to(l1_6, DOWN).shift(DOWN * 0.04)
        l1_s2.align_to(l1_6, DOWN)
        l1_bar.move_to([0, 0.02, 0])
        l1_num.move_to([0, 0.52, 0])
        l1_frac = VGroup(l1_num, l1_bar, l1_den)
        l1_hs.next_to(l1_bar, LEFT, buff=0.30)
        line1 = VGroup(l1_hs, l1_frac).move_to(UP * 0.48)

        # Line 2: = 1 / [(s-2)(s-3)] aligned pixel-perfectly under '=' sign
        l2_eq = math_tex(r"=", font_size=52, color=WHITE_SOFT)
        l2_frac = math_tex(r"\frac{1}{(s-2)(s-3)}", font_size=50, color=GREEN_ANS)
        l2_eq.move_to([l1_hs[1].get_x(), -1.52, 0])
        l2_frac.next_to(l2_eq, RIGHT, buff=0.30)
        l2_frac.shift(DOWN * 0.02)
        line2 = VGroup(l2_eq, l2_frac)

        # s06_1: dim equation RHS to quiet gray (20% opacity)
        self.wait_cue("s06_1")
        self.play_timed(
            eq_rhs.animate.set_color(GRAY_MUTE).set_opacity(0.22),
            run_time=0.95,
            rate_func=ease_smooth,
        )

        # s06_2: Write H(s) = 1 / ... then term-by-term denominator
        self.wait_cue("s06_2")
        self.play_timed(Write(l1_hs), Create(l1_bar), Write(l1_num), run_time=0.75, rate_func=ease_write)
        self.play_timed(Write(l1_s2), run_time=0.55, rate_func=ease_write)
        self.play_timed(Write(l1_5s), run_time=0.60, rate_func=ease_write)
        self.play_timed(Write(l1_6), run_time=0.55, rate_func=ease_write)

        # s06_3: Factored result + gentle mint green highlight box
        self.wait_cue("s06_3")
        self.play_timed(Write(l2_eq), Write(l2_frac), run_time=1.55, rate_func=ease_write)
        ans_box = make_highlight_box(l2_frac, color=GREEN_ANS, buff=0.18, stroke_width=1.9, fill_opacity=0.06)
        self.play_timed(Create(ans_box), run_time=0.65, rate_func=ease_out_cubic)

        # s06_4: Calm bridge remark
        self.wait_cue("s06_4")
        bridge = zh_text(
            "有了 H(s)，即可解锁几乎所有特解题型",
            font_size=24,
            color=GOLD_CORE,
            font=ZH_SANS_FONT,
        ).move_to(DOWN * 2.48)
        self.play_timed(FadeIn(bridge, shift=UP * 0.14), run_time=0.75)

        self.finish_scene(fade_time=0.55)
