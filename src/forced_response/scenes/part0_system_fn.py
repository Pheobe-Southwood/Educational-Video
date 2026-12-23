"""Part 0 scenes (Warm Cream v2.0): S03, S04 (Operator dock + H(s) morph), S05, S06 (Mapped lines)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    Arrow,
    DashedLine,
    RoundedRectangle,
    Write,
    FadeIn,
    FadeOut,
    Create,
    Indicate,
    Transform,
    ReplacementTransform,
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
    make_highlight_box,
    make_marker_wash,
    make_thin_progress_bar,
)
from forced_response.scenes.base import BaseSyncedScene


class S03_Concept(BaseSyncedScene):
    """Equation anatomy with simultaneous spotlight washes & persistent legend chips."""

    SCENE_ID = "S03"

    def construct(self) -> None:
        nav = make_nav_bar("第零部分", "概念界定 · 适用对象", accent=BLUE_SYS, step_index=0, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.45)

        subtitle_tag = zh_text(
            "目标：快速求出二阶常系数非齐次微分方程的「特解」",
            font_size=24,
            color=GRAY_SUB,
            font=ZH_SANS_FONT,
        ).move_to(UP * 2.25)

        # Clean typeset-spaced equation
        c1 = math_tex(r"1", font_size=60, color=BLUE_SYS)
        y2 = math_tex(r"y''", font_size=60, color=INK_PRIMARY)
        p1 = math_tex(r"+", font_size=56, color=INK_PRIMARY)
        c3 = math_tex(r"3", font_size=60, color=INK_PRIMARY)
        y1 = math_tex(r"y'", font_size=60, color=INK_PRIMARY)
        p2 = math_tex(r"+", font_size=56, color=INK_PRIMARY)
        c2 = math_tex(r"2", font_size=60, color=INK_PRIMARY)
        y0 = math_tex(r"y", font_size=60, color=INK_PRIMARY)
        eq_sign = math_tex(r"=", font_size=56, color=INK_PRIMARY)
        rhs = math_tex(r"e^{x}", font_size=60, color=INK_PRIMARY)

        t2 = VGroup(c3, y1).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        t3 = VGroup(c2, y0).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        eq_core = VGroup(y2, p1, t2, p2, t3, eq_sign, rhs).arrange(RIGHT, buff=0.26)
        eq_core.move_to(UP * 0.95 + RIGHT * 0.16)
        for m in (y2, y1, c3, c2, rhs):
            m.align_to(y0, DOWN)
        rhs.shift(UP * 0.02)
        for op in (p1, p2, eq_sign):
            op.move_to([op.get_x(), y0.get_center()[1], 0])
        c1.next_to(y2, LEFT, buff=0.06).align_to(y0, DOWN).set_opacity(0.0)

        # Highlighter washes for unmistakable correspondence!
        wash_order = make_marker_wash(y2, color=GOLD_TINT, buff_x=0.09, buff_y=0.07)
        wash_c1 = make_marker_wash(c1, color=BLUE_TINT, buff_x=0.06, buff_y=0.06)
        wash_c3 = make_marker_wash(c3, color=BLUE_TINT, buff_x=0.06, buff_y=0.06)
        wash_c2 = make_marker_wash(c2, color=BLUE_TINT, buff_x=0.06, buff_y=0.06)
        wash_rhs = make_marker_wash(rhs, color=RED_TINT, buff_x=0.11, buff_y=0.07)

        # 3 persistent legend chips right under the equation
        def make_chip(label: str, desc: str, fg: str, tint: str) -> VGroup:
            t_lbl = zh_text(label, font_size=22, color=fg, font=ZH_SANS_FONT, weight="MEDIUM")
            t_desc = zh_text(desc, font_size=19, color=GRAY_SUB, font=ZH_SANS_FONT)
            inner = VGroup(t_lbl, t_desc).arrange(DOWN, buff=0.07)
            box = RoundedRectangle(
                width=max(2.65, inner.width + 0.44), height=inner.height + 0.28, corner_radius=0.12,
                fill_color=tint, fill_opacity=0.80,
                stroke_color=fg, stroke_width=1.4, stroke_opacity=0.65,
            )
            inner.move_to(box)
            return VGroup(box, inner)

        chip_order = make_chip("二阶", "最高二阶导 y''", GOLD_CORE, GOLD_TINT)
        chip_coeff = make_chip("常系数", "前面都是常数 1,3,2", BLUE_SYS, BLUE_TINT)
        chip_rhs = make_chip("非齐次", "右边 ≠ 0", RED_POLE, RED_TINT)
        chips_row = VGroup(chip_order, chip_coeff, chip_rhs).arrange(RIGHT, buff=0.38).move_to(DOWN * 0.25)

        # Bottom solution composition bar
        sol_full = zh_text("全部通解", font_size=32, color=INK_PRIMARY, font=ZH_FONT)
        sol_eq = math_tex(r"=", font_size=40, color=INK_PRIMARY)
        sol_hom = zh_text("齐次通解", font_size=32, color=GRAY_SUB, font=ZH_FONT)
        sol_plus = math_tex(r"+", font_size=40, color=INK_PRIMARY)
        sol_part = zh_text("特解", font_size=34, color=GOLD_CORE, font=ZH_FONT, weight="MEDIUM")
        sol_row = VGroup(sol_full, sol_eq, sol_hom, sol_plus, sol_part).arrange(RIGHT, buff=0.28).move_to(DOWN * 1.65)
        part_box = make_highlight_box(sol_part, color=GOLD_CORE, buff=0.16, stroke_width=2.2, fill_opacity=0.16)
        part_tag = zh_text("本系列只求这一块", font_size=19, color=GOLD_CORE, font=ZH_SANS_FONT)
        part_tag.next_to(part_box, DOWN, buff=0.14)

        # s03_1
        self.wait_cue("s03_1")
        self.play_timed(FadeIn(subtitle_tag, shift=UP * 0.12), run_time=0.70)

        # s03_2
        self.wait_cue("s03_2")
        self.play_timed(Write(eq_core), run_time=1.80, rate_func=ease_write)

        # s03_3: spotlight y'' + show chip 1
        self.wait_cue("s03_3")
        self.play_timed(
            FadeIn(wash_order),
            y2.animate.set_color(GOLD_CORE),
            Indicate(y2, color=GOLD_CORE, scale_factor=1.10),
            FadeIn(chip_order, shift=UP * 0.14),
            run_time=0.90,
        )

        # s03_4: reveal 1, spotlight 1/3/2 + show chip 2 (keep chip 1 visible!)
        self.wait_cue("s03_4")
        self.play_timed(
            FadeOut(wash_order),
            y2.animate.set_color(INK_PRIMARY),
            chip_order.animate.set_opacity(0.65),
            c1.animate.set_opacity(1.0),
            FadeIn(wash_c1), FadeIn(wash_c3), FadeIn(wash_c2),
            c3.animate.set_color(BLUE_SYS), c2.animate.set_color(BLUE_SYS),
            FadeIn(chip_coeff, shift=UP * 0.14),
            run_time=0.95,
        )

        # s03_5: spotlight e^x + show chip 3
        self.wait_cue("s03_5")
        self.play_timed(
            FadeOut(wash_c1), FadeOut(wash_c3), FadeOut(wash_c2),
            chip_coeff.animate.set_opacity(0.65),
            FadeIn(wash_rhs),
            rhs.animate.set_color(RED_POLE),
            FadeIn(chip_rhs, shift=UP * 0.14),
            run_time=0.90,
        )

        # s03_6a: show solution structure
        self.wait_cue("s03_6a")
        self.play_timed(
            FadeOut(wash_rhs),
            FadeOut(subtitle_tag),
            chip_order.animate.set_opacity(1.0),
            chip_coeff.animate.set_opacity(1.0),
            Write(sol_row),
            run_time=1.50,
            rate_func=ease_write,
        )
        self.play_timed(Create(part_box), FadeIn(part_tag, shift=UP * 0.08), run_time=0.65)

        # s03_6b: gentle pulse on 特解
        self.wait_cue("s03_6b")
        self.play_timed(Indicate(VGroup(sol_part, part_box), color=GOLD_CORE, scale_factor=1.06), run_time=0.80)

        self.finish_scene(fade_time=0.55)


class S04_SystemFunctionMorph(BaseSyncedScene):
    """Iconic operator-mapping dock on the left + smooth live H(s) morph on the right."""

    SCENE_ID = "S04"

    def construct(self) -> None:
        nav = make_nav_bar("第零部分", "系统函数 H(s) 的求法", accent=BLUE_SYS, step_index=1, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.45)

        # Left correspondence dock: explicit rule dictionary lighting up term by term!
        dock_bg = RoundedRectangle(
            width=3.25, height=3.85, corner_radius=0.16,
            fill_color=BG_ELEVATED, fill_opacity=0.96,
            stroke_color=BG_BORDER, stroke_width=1.3,
        ).move_to(LEFT * 4.55 + DOWN * 0.10)
        dock_title = zh_text("算子替换表", font_size=22, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        dock_title.move_to(dock_bg.get_top() + DOWN * 0.44)

        def make_map_row(lhs_tex: str, rhs_tex: str) -> VGroup:
            m = math_tex(lhs_tex, r"\longrightarrow", rhs_tex, font_size=36)
            m[0].set_color(INK_PRIMARY)
            m[1].set_color(GRAY_MUTE)
            m[2].set_color(BLUE_SYS)
            pill = RoundedRectangle(
                width=2.68, height=0.72, corner_radius=0.11,
                fill_color=BG_ELEVATED, fill_opacity=0.0,
                stroke_color=BLUE_SYS, stroke_width=0.0,
            )
            m.move_to(pill)
            return VGroup(pill, m)

        row_y2 = make_map_row(r"y''", r"s^2")
        row_y1 = make_map_row(r"y'", r"s")
        row_y0 = make_map_row(r"y", r"1")
        dock_rows = VGroup(row_y2, row_y1, row_y0).arrange(DOWN, buff=0.28).next_to(dock_title, DOWN, buff=0.38)
        dock = VGroup(dock_bg, dock_title, dock_rows)

        # Right main workspace equation centered around x = +1.35
        cx = 1.45
        t_y2 = math_tex(r"y''", font_size=62, color=INK_PRIMARY)
        t_p1 = math_tex(r"+", font_size=58, color=INK_PRIMARY)
        t_2 = math_tex(r"2", font_size=62, color=INK_PRIMARY)
        t_y1 = math_tex(r"y'", font_size=62, color=INK_PRIMARY)
        t_p2 = math_tex(r"+", font_size=58, color=INK_PRIMARY)
        t_y0 = math_tex(r"y", font_size=62, color=INK_PRIMARY)
        t_eq = math_tex(r"=", font_size=58, color=INK_PRIMARY)
        t_rhs = math_tex(r"e^{x}", font_size=62, color=RED_POLE)

        t_mid = VGroup(t_2, t_y1).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        init_eq = VGroup(t_y2, t_p1, t_mid, t_p2, t_y0, t_eq, t_rhs).arrange(RIGHT, buff=0.24)
        init_eq.move_to([cx, 0.25, 0])
        for mob in (t_y2, t_2, t_y1, t_y0, t_rhs):
            mob.align_to(t_y0, DOWN)
        t_rhs.shift(UP * 0.02)
        for op in (t_p1, t_p2, t_eq):
            op.move_to([op.get_x(), t_y0.get_center()[1], 0])

        lhs_group = VGroup(t_y2, t_p1, t_mid, t_p2, t_y0)

        step_banner = zh_text(
            "只需三步：看左边 → 替换算子 → 放分母并因式分解",
            font_size=22, color=GRAY_SUB, font=ZH_SANS_FONT,
        ).move_to([cx, 2.08, 0])

        # s04_1: Show equation cleanly
        self.wait_cue("s04_1")
        self.play_timed(Write(init_eq), run_time=1.70, rate_func=ease_write)

        # s04_2: Fade out = e^x, bring in left operator dictionary dock
        self.wait_cue("s04_2")
        shift_x = cx - lhs_group.get_center()[0]
        self.play_timed(
            FadeOut(t_eq, shift=RIGHT * 0.30),
            FadeOut(t_rhs, shift=RIGHT * 0.30),
            lhs_group.animate.shift(RIGHT * shift_x),
            FadeIn(dock, shift=RIGHT * 0.20),
            FadeIn(step_banner, shift=UP * 0.12),
            run_time=1.00,
            rate_func=ease_in_out_quart,
        )

        # Highlight helper for dock rows
        def activate_row(row: VGroup):
            return [
                row[0].animate.set_fill(BLUE_TINT, opacity=0.90).set_stroke(BLUE_SYS, width=1.6),
                row[1][0].animate.set_color(BLUE_SYS),
            ]

        def calm_row(row: VGroup):
            return [
                row[0].animate.set_fill(BG_ELEVATED, opacity=0.0).set_stroke(BLUE_SYS, width=0.0),
                row[1][0].animate.set_color(GRAY_MUTE),
            ]

        s2_tok = math_tex(r"s^2", font_size=62, color=BLUE_SYS).move_to(t_y2.get_center()).align_to(t_y0, DOWN)
        s1_tok = math_tex(r"s", font_size=62, color=BLUE_SYS).move_to(t_y1.get_center()).align_to(t_y0, DOWN)
        one_tok = math_tex(r"1", font_size=62, color=BLUE_SYS).move_to(t_y0.get_center()).align_to(t_y0, DOWN)

        # s04_3: y'' -> s^2 with live highlighted dock row
        self.wait_cue("s04_3")
        w2 = make_marker_wash(t_y2, color=BLUE_TINT, buff_x=0.10, buff_y=0.08)
        self.play_timed(*activate_row(row_y2), FadeIn(w2), run_time=0.35)
        self.play_timed(ReplacementTransform(t_y2, s2_tok), FadeOut(w2), run_time=0.62, rate_func=ease_in_out_quart)

        # s04_4: y' -> s
        self.wait_cue("s04_4")
        w1 = make_marker_wash(t_y1, color=BLUE_TINT, buff_x=0.10, buff_y=0.08)
        self.play_timed(*calm_row(row_y2), *activate_row(row_y1), FadeIn(w1), run_time=0.35)
        self.play_timed(ReplacementTransform(t_y1, s1_tok), FadeOut(w1), run_time=0.60, rate_func=ease_in_out_quart)

        # s04_5: y -> 1
        self.wait_cue("s04_5")
        w0 = make_marker_wash(t_y0, color=BLUE_TINT, buff_x=0.10, buff_y=0.08)
        self.play_timed(*calm_row(row_y1), *activate_row(row_y0), FadeIn(w0), run_time=0.35)
        self.play_timed(ReplacementTransform(t_y0, one_tok), FadeOut(w0), run_time=0.58, rate_func=ease_in_out_quart)

        poly = VGroup(s2_tok, t_p1, t_2, s1_tok, t_p2, one_tok)

        # s04_6: Drop polynomial to denominator + fraction bar + floating 1
        self.wait_cue("s04_6")
        denom_target = poly.copy().arrange(RIGHT, buff=0.18).move_to([cx, -0.58, 0])
        denom_target[1].move_to([denom_target[1].get_x(), denom_target[5].get_center()[1], 0])
        denom_target[4].move_to([denom_target[4].get_x(), denom_target[5].get_center()[1], 0])
        for idx in (0, 2, 3):
            denom_target[idx].align_to(denom_target[5], DOWN)

        frac_line = Line(
            [cx - denom_target.width / 2 - 0.24, 0.06, 0],
            [cx + denom_target.width / 2 + 0.24, 0.06, 0],
            stroke_width=2.8, color=INK_PRIMARY,
        )
        numer = math_tex(r"1", font_size=60, color=INK_PRIMARY).move_to([cx, 0.66, 0])
        self.play_timed(
            *calm_row(row_y0),
            Transform(poly, denom_target),
            Create(frac_line),
            FadeIn(numer, shift=DOWN * 0.45),
            run_time=1.10,
            rate_func=ease_in_out_quart,
        )

        # s04_7: Factor denominator via (s+1)(s+1) -> (s+1)^2
        self.wait_cue("s04_7")
        factored_den = math_tex(r"(s+1)^2", font_size=62, color=BLUE_SYS).move_to([cx, -0.60, 0])
        new_frac_line = Line(
            [cx - factored_den.width / 2 - 0.26, 0.06, 0],
            [cx + factored_den.width / 2 + 0.26, 0.06, 0],
            stroke_width=2.8, color=INK_PRIMARY,
        )
        self.play_timed(
            ReplacementTransform(poly, factored_den),
            Transform(frac_line, new_frac_line),
            run_time=1.10,
            rate_func=ease_in_out_quart,
        )

        # s04_8: Label H(s) = and frame in cerulean box
        self.wait_cue("s04_8")
        frac_grp = VGroup(numer, frac_line, factored_den)
        hs_prefix = math_tex(r"H(s)", r"=", font_size=62)
        hs_prefix[0].set_color(BLUE_SYS)
        hs_prefix[1].set_color(INK_PRIMARY)
        hs_prefix.next_to(frac_grp, LEFT, buff=0.30)
        hs_prefix.shift(UP * (frac_line.get_y() - hs_prefix[1].get_y()))
        # Recenter entire H(s) nicely inside right workspace
        shift_back = cx - VGroup(hs_prefix, frac_grp).get_center()[0]
        hs_prefix.shift(RIGHT * shift_back)
        self.play_timed(frac_grp.animate.shift(RIGHT * shift_back), run_time=0.50)
        self.play_timed(Write(hs_prefix), run_time=0.95, rate_func=ease_write)

        full_hs = VGroup(hs_prefix, frac_grp)
        box = make_highlight_box(full_hs, color=BLUE_SYS, buff=0.30, stroke_width=2.2, fill_opacity=0.10)
        self.play_timed(Create(box), run_time=0.65)

        self.finish_scene(fade_time=0.55)


class S05_Ex0Pause(BaseSyncedScene):
    """[例 0] exercise card with clean 3-second linear progress bar."""

    SCENE_ID = "S05"

    def construct(self) -> None:
        nav = make_nav_bar("第零部分", "小试牛刀 · 练习写出系统函数", accent=BLUE_SYS, step_index=2, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card = RoundedRectangle(
            width=9.6, height=3.9, corner_radius=0.20,
            fill_color=BG_ELEVATED, fill_opacity=0.96,
            stroke_color=BLUE_SYS, stroke_width=1.6, stroke_opacity=0.72,
        ).move_to(UP * 0.15)
        shadow = card.copy().set_fill("#CFC3AB", opacity=0.35).set_stroke(width=0).shift(DOWN * 0.08 + RIGHT * 0.06)

        tag = make_section_tag("例 0", color=BLUE_SYS)
        prompt = zh_text("写出下列微分方程的系统函数", font_size=28, color=INK_PRIMARY, font=ZH_FONT)
        prompt_m = math_tex(r"H(s)", font_size=36, color=BLUE_SYS)
        header = VGroup(tag, prompt, prompt_m).arrange(RIGHT, buff=0.22).move_to(UP * 1.15)

        eq = math_tex(
            r"y'' - 5y' + 6y",
            r"=",
            r"\frac{1}{2} e^{x} \cos 2x",
            font_size=54,
            color=INK_PRIMARY,
        ).move_to(DOWN * 0.12)

        track, active = make_thin_progress_bar(width=5.8, color=GOLD_CORE)
        track.move_to(DOWN * 2.25)
        active.move_to(DOWN * 2.25)
        note = zh_text("可暂停思考（3 秒倒计时）", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT)
        note.next_to(track, UP, buff=0.20)

        self.wait_cue("s05_1")
        self.play_timed(FadeIn(shadow), FadeIn(card), FadeIn(header, shift=UP * 0.12), run_time=0.60)
        self.play_timed(Write(eq), run_time=1.80, rate_func=ease_write)

        self.wait_until(self.timing.seg("s05_1").end + 0.12)
        self.play_timed(FadeIn(track), FadeIn(active), FadeIn(note), run_time=0.28)
        left_anchor = track.get_left()
        self.play_timed(
            active.animate.put_start_and_end_on(left_anchor, left_anchor + RIGHT * 0.02),
            run_time=3.00,
            rate_func=lambda t: t,
            raw=True,
        )

        self.finish_scene(fade_time=0.45)


class S06_Ex0Solution(BaseSyncedScene):
    """[例 0] solution with color-coded dashed mapping lines from each LHS term to denominator."""

    SCENE_ID = "S06"

    def construct(self) -> None:
        nav = make_nav_bar("第零部分", "例 0 解析", accent=BLUE_SYS, step_index=2, total_steps=3)
        self.add(nav)

        tag = make_section_tag("例 0", color=BLUE_SYS)
        t_y2 = math_tex(r"y''", font_size=50, color=INK_PRIMARY)
        t_5y = math_tex(r"- 5y'", font_size=50, color=INK_PRIMARY)
        t_6y = math_tex(r"+ 6y", font_size=50, color=INK_PRIMARY)
        eq_rhs = math_tex(r"= \frac{1}{2} e^{x} \cos 2x", font_size=50, color=INK_PRIMARY)
        eq_row = VGroup(tag, t_y2, t_5y, t_6y, eq_rhs).arrange(RIGHT, buff=0.22).move_to(UP * 1.98)
        t_5y.align_to(t_y2, DOWN).shift(DOWN * 0.03)
        t_6y.align_to(t_y2, DOWN).shift(DOWN * 0.03)
        eq_rhs.move_to([eq_rhs.get_x(), t_y2.get_center()[1], 0])
        self.add(eq_row)

        # Denominator line positioned right beneath LHS for crystal-clear vertical mapping!
        l1_hs = math_tex(r"H(s)", r"=", font_size=50)
        l1_hs[0].set_color(BLUE_SYS)
        l1_hs[1].set_color(INK_PRIMARY)
        l1_num = math_tex(r"1", font_size=46, color=INK_PRIMARY)
        l1_s2 = math_tex(r"s^2", font_size=48, color=BLUE_SYS)
        l1_5s = math_tex(r"- 5s", font_size=48, color=GOLD_CORE)
        l1_6 = math_tex(r"+ 6", font_size=48, color=GREEN_ANS)
        l1_den = VGroup(l1_s2, l1_5s, l1_6).arrange(RIGHT, buff=0.24).move_to(DOWN * 0.35 + RIGHT * 0.35)
        l1_5s.align_to(l1_6, DOWN).shift(DOWN * 0.03)
        l1_s2.align_to(l1_6, DOWN)
        l1_bar = Line(
            [l1_den.get_left()[0] - 0.24, 0.16, 0],
            [l1_den.get_right()[0] + 0.24, 0.16, 0],
            stroke_width=2.6, color=INK_PRIMARY,
        )
        l1_num.move_to([l1_den.get_center()[0], 0.64, 0])
        l1_hs.next_to(l1_bar, LEFT, buff=0.30)

        # Line 2: factored
        l2_eq = math_tex(r"=", font_size=50, color=INK_PRIMARY)
        l2_frac = math_tex(r"\frac{1}{(s-2)(s-3)}", font_size=48, color=GREEN_ANS)
        l2_eq.move_to([l1_hs[1].get_x(), -1.52, 0])
        l2_frac.next_to(l2_eq, RIGHT, buff=0.30)

        # Mapping dashed lines (drawn subtly along sides so they NEVER cross the fraction bar weirdly!)
        d_y2 = DashedLine(t_y2.get_bottom() + DOWN * 0.08, [l1_s2.get_x(), l1_bar.get_y() + 0.08, 0], color=BLUE_SYS, dash_length=0.08, stroke_width=1.8, stroke_opacity=0.65)
        d_5y = DashedLine(t_5y.get_bottom() + DOWN * 0.08, [l1_5s.get_x(), l1_bar.get_y() + 0.08, 0], color=GOLD_CORE, dash_length=0.08, stroke_width=1.8, stroke_opacity=0.65)
        d_6y = DashedLine(t_6y.get_bottom() + DOWN * 0.08, [l1_6.get_x(), l1_bar.get_y() + 0.08, 0], color=GREEN_ANS, dash_length=0.08, stroke_width=1.8, stroke_opacity=0.65)

        # s06_1: dim ignored RHS
        self.wait_cue("s06_1")
        cross_line = Line(
            eq_rhs.get_left() + LEFT * 0.04,
            eq_rhs.get_right() + RIGHT * 0.04,
            stroke_width=1.6, color=GRAY_MUTE, stroke_opacity=0.60,
        )
        self.play_timed(
            eq_rhs.animate.set_color(GRAY_MUTE).set_opacity(0.32),
            Create(cross_line),
            run_time=0.85,
        )
        self.play_timed(Write(l1_hs), Create(l1_bar), Write(l1_num), run_time=0.65, rate_func=ease_write)

        # s06_2a: y'' -> s^2
        self.wait_cue("s06_2a")
        self.play_timed(t_y2.animate.set_color(BLUE_SYS), Create(d_y2), Write(l1_s2), run_time=0.72)

        # s06_2b: -5y' -> -5s
        self.wait_cue("s06_2b")
        self.play_timed(t_5y.animate.set_color(GOLD_CORE), Create(d_5y), Write(l1_5s), run_time=0.72)

        # s06_2c: +6y -> +6
        self.wait_cue("s06_2c")
        self.play_timed(t_6y.animate.set_color(GREEN_ANS), Create(d_6y), Write(l1_6), run_time=0.72)

        # s06_3: factored result + mint highlight box
        self.wait_cue("s06_3")
        self.play_timed(
            FadeOut(d_y2), FadeOut(d_5y), FadeOut(d_6y),
            Write(l2_eq), Write(l2_frac),
            run_time=1.45,
            rate_func=ease_write,
        )
        ans_box = make_highlight_box(l2_frac, color=GREEN_ANS, buff=0.20, stroke_width=2.0, fill_opacity=0.14)
        self.play_timed(Create(ans_box), run_time=0.60)

        # s06_4: quiet takeaway line
        self.wait_cue("s06_4")
        bridge = zh_text("掌握 H(s)，即可解锁几乎所有特解题型", font_size=24, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM")
        bridge.move_to(DOWN * 2.52)
        self.play_timed(FadeIn(bridge, shift=UP * 0.12), run_time=0.70)

        self.finish_scene(fade_time=0.55)
