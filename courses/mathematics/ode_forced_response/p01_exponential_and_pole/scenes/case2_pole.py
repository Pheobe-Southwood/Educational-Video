"""Case 2 scenes (v3.1): Explicit '极点' (Pole) definition + order comparison + 3-stage strip."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    Arrow,
    RoundedRectangle,
    Write,
    FadeIn,
    Create,
    Indicate,
    Transform,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    UR,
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
    GREEN_ANS,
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
    make_rule_panel,
    make_minimal_card,
    make_highlight_box,
    make_marker_wash,
    make_frosted_mask,
    make_step_pill_strip,
    make_pole_mini_plot,
)
from shared.sync_scene import BaseSyncedScene


class S11_Case2Conflict(BaseSyncedScene):
    """Introduce Case 2, show |H(s)| blowing up at s=2, and explicitly name s=2 a '极点' (Pole)."""

    SCENE_ID = "S11"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "右边为 eˢ⁰ˣ，但 H(s₀) 不存在", accent=RED_POLE, step_index=0, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.45)

        tag = make_section_tag("例 2", color=RED_POLE)
        eq = math_tex(r"y'' - 3y' + 2y", r"=", r"8e^{", r"2", r"x}", font_size=50)
        eq[0].set_color(BLUE_SYS)
        eq[1].set_color(INK_PRIMARY)
        eq[2].set_color(INK_PRIMARY)
        eq[3].set_color(INK_PRIMARY)
        eq[4].set_color(INK_PRIMARY)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.26).move_to(LEFT * 2.55 + UP * 1.85)

        hs_l = math_tex(r"H(s) =", font_size=48, color=BLUE_SYS)
        hs_num = math_tex(r"1", font_size=44, color=INK_PRIMARY)
        hs_bar = Line(LEFT * 1.72, RIGHT * 1.72, stroke_width=2.5, color=INK_PRIMARY)
        f1 = math_tex(r"(s-1)", font_size=44, color=BLUE_SYS)
        f2 = math_tex(r"(s-2)", font_size=44, color=BLUE_SYS)
        hs_den = VGroup(f1, f2).arrange(RIGHT, buff=0.18).move_to(DOWN * 0.48)
        hs_bar.move_to(UP * 0.02)
        hs_num.move_to(UP * 0.48)
        hs_l.next_to(hs_bar, LEFT, buff=0.26)
        hs_grp = VGroup(hs_l, hs_num, hs_bar, hs_den).move_to(LEFT * 2.85 + UP * 0.30)

        s0_tex = math_tex(r"s_0 = 2", font_size=38, color=RED_POLE)
        imp = math_tex(r"\implies", font_size=38, color=GRAY_SUB)
        zero_tex = math_tex(r"(2 - 2) = 0", font_size=38, color=RED_POLE)
        conflict_l1 = VGroup(s0_tex, imp, zero_tex).arrange(RIGHT, buff=0.22).move_to(LEFT * 2.85 + DOWN * 1.22)

        # Explicit "极点" callout card under left column!
        pole_def_txt = zh_text("分母为零 → s = 2 叫做「极点」", font_size=22, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
        pole_def_box = RoundedRectangle(
            width=pole_def_txt.width + 0.46, height=pole_def_txt.height + 0.24, corner_radius=0.11,
            fill_color=RED_TINT, fill_opacity=0.92,
            stroke_color=RED_POLE, stroke_width=1.6,
        )
        pole_def_txt.move_to(pole_def_box)
        pole_def_pill = VGroup(pole_def_box, pole_def_txt).next_to(conflict_l1, DOWN, buff=0.34)

        # Right column: REAL minimal |H(s)| plot + explicit "极点 s = 2" badge!
        plot_panel = make_minimal_card(width=5.05, height=4.45, stroke_color=RED_POLE)
        plot_panel.move_to(RIGHT * 3.85 + DOWN * 0.05)
        pole_plot = make_pole_mini_plot(order=1, width=3.95, height=2.45, title=r"|H(s)| = \frac{1}{|(s-1)(s-2)|}")
        pole_plot.move_to(plot_panel.get_center() + UP * 0.22)
        inf_lbl = zh_text("极点 s = 2：函数值冲向 ∞", font_size=19, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
        inf_lbl.move_to(plot_panel.get_bottom() + UP * 0.36)

        pole_ul = Line(
            [f2.get_left()[0] + 0.04, f2.get_bottom()[1] - 0.10, 0],
            [f2.get_right()[0] - 0.04, f2.get_bottom()[1] - 0.10, 0],
            stroke_width=2.4, color=RED_POLE,
        )

        # s11_1
        self.wait_cue("s11_1")
        self.play_timed(FadeIn(prob_row, shift=UP * 0.14), run_time=0.75)

        # s11_2
        self.wait_cue("s11_2")
        self.play_timed(Write(hs_grp), run_time=1.30, rate_func=ease_write)

        # s11_3: highlight exponent 2 -> s_0 = 2
        self.wait_cue("s11_3")
        exp_ul = Line(
            [eq[3].get_left()[0] - 0.02, eq[3].get_bottom()[1] - 0.06, 0],
            [eq[3].get_right()[0] + 0.02, eq[3].get_bottom()[1] - 0.06, 0],
            stroke_width=2.4, color=RED_POLE,
        )
        self.play_timed(
            eq[3].animate.set_color(RED_POLE),
            Indicate(eq[3], color=RED_POLE, scale_factor=1.18),
            Create(exp_ul),
            Write(s0_tex),
            run_time=1.00,
        )

        # s11_4_pole: turn (s-2) red, draw |H(s)| blowup plot, and explicitly name "极点"!
        self.wait_cue("s11_4_pole")
        self.play_timed(
            f2.animate.set_color(RED_POLE),
            Create(pole_ul),
            Write(VGroup(imp, zero_tex)),
            run_time=1.00,
        )
        self.play_timed(
            FadeIn(plot_panel, shift=LEFT * 0.16),
            Create(pole_plot),
            run_time=1.35,
            rate_func=ease_out_cubic,
        )
        self.play_timed(
            FadeIn(inf_lbl, shift=UP * 0.10),
            FadeIn(pole_def_pill, shift=UP * 0.12),
            Indicate(pole_def_pill, color=RED_POLE, scale_factor=1.05),
            run_time=1.00,
        )

        self.finish_scene(fade_time=0.45)


class S12_PoleOrder(BaseSyncedScene):
    """Explicitly define '极点 (Pole)' first, THEN visually compare 1st-order vs 2nd-order poles!"""

    SCENE_ID = "S12"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "概念引入 · 什么是「极点」与「极点阶数」", accent=RED_POLE, step_index=1, total_steps=3)
        self.add(nav)

        # Explicit top Definition Banner so viewers NEVER miss what "极点" means!
        def_bg = RoundedRectangle(
            width=12.1, height=1.22, corner_radius=0.16,
            fill_color=BG_ELEVATED, fill_opacity=0.97,
            stroke_color=RED_POLE, stroke_width=1.6,
        ).move_to(UP * 2.22)
        def_bar = Line(
            [def_bg.get_left()[0] + 0.02, def_bg.get_top()[1] - 0.16, 0],
            [def_bg.get_left()[0] + 0.02, def_bg.get_bottom()[1] + 0.16, 0],
            stroke_width=4.2, color=RED_POLE,
        )
        def_tag = make_section_tag("概念 · 极点", color=RED_POLE).scale(0.92)
        def_l1 = zh_text("极点（Pole）：让 H(s) 分母为零、函数值冲向 ∞ 的点", font_size=23, color=INK_PRIMARY, font=ZH_SANS_FONT, weight="MEDIUM")
        def_row1 = VGroup(def_tag, def_l1).arrange(RIGHT, buff=0.22)
        def_l2 = zh_text("极点阶数 m ：该致零因子的次数（次数越高，曲线越陡）", font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM")
        def_inner = VGroup(def_row1, def_l2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        def_inner.move_to(def_bg.get_center() + RIGHT * 0.12)
        def_banner = VGroup(def_bg, def_bar, def_inner)

        # Focused H(s) centered cleanly between banner and comparison plots
        hs_l = math_tex(r"H(s) =", font_size=48, color=BLUE_SYS)
        hs_num = math_tex(r"1", font_size=44, color=INK_PRIMARY)
        hs_bar = Line(LEFT * 1.80, RIGHT * 1.80, stroke_width=2.4, color=INK_PRIMARY)
        f1 = math_tex(r"(s-1)", font_size=44, color=BLUE_SYS)
        f2 = math_tex(r"(s-2)", font_size=44, color=RED_POLE)
        exp1 = math_tex(r"1", font_size=34, color=GOLD_CORE)
        hs_den = VGroup(f1, f2).arrange(RIGHT, buff=0.18).move_to(DOWN * 0.44)
        hs_bar.move_to(UP * 0.02)
        hs_num.move_to(UP * 0.44)
        hs_l.next_to(hs_bar, LEFT, buff=0.28)
        focus_hs = VGroup(hs_l, hs_num, hs_bar, hs_den).move_to(UP * 0.62)
        exp1.move_to(f2.get_corner(UR) + RIGHT * 0.12 + UP * 0.10)

        # Side-by-side comparison cards below with explicit "极点 s=2" labels on asymptotes!
        c1 = make_minimal_card(width=5.25, height=2.92, stroke_color=BLUE_SYS).move_to(LEFT * 3.15 + DOWN * 1.72)
        p1 = make_pole_mini_plot(order=1, width=3.20, height=1.55).move_to(c1.get_center() + DOWN * 0.08)
        c1_t = zh_text("一阶极点（m = 1）：(s−2)¹", font_size=21, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        c1_t.move_to(c1.get_top() + DOWN * 0.34)
        c1_pole_lbl = zh_text("极点 s=2", font_size=15, color=RED_POLE, font=ZH_SANS_FONT).move_to(p1[1].get_top() + RIGHT * 0.62 + DOWN * 0.18)
        c1_badge = make_section_tag("本题：s₀=2 是一阶极点", color=GOLD_CORE).scale(0.80)
        c1_badge.move_to(c1.get_bottom() + UP * 0.30)

        c2 = make_minimal_card(width=5.25, height=2.92, stroke_color=RED_POLE).move_to(RIGHT * 3.15 + DOWN * 1.72)
        p2 = make_pole_mini_plot(order=2, width=3.20, height=1.55).move_to(c2.get_center() + DOWN * 0.08)
        c2_t = zh_text("二阶极点（m = 2）：(s−2)²", font_size=21, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
        c2_t.move_to(c2.get_top() + DOWN * 0.34)
        c2_pole_lbl = zh_text("极点 s=2", font_size=15, color=RED_POLE, font=ZH_SANS_FONT).move_to(p2[1].get_top() + RIGHT * 0.62 + DOWN * 0.18)
        c2_sub = zh_text("分母平方 → 曲线冲向 ∞ 更陡！", font_size=18, color=GRAY_SUB, font=ZH_SANS_FONT)
        c2_sub.move_to(c2.get_bottom() + UP * 0.30)

        # s12_1_pole: unveil explicit concept banner!
        self.wait_cue("s12_1_pole")
        self.play_timed(FadeIn(def_bg), Create(def_bar), FadeIn(def_tag), FadeIn(def_l1, shift=UP * 0.08), run_time=0.95)
        self.play_timed(FadeIn(focus_hs, shift=UP * 0.10), run_time=0.70)

        # s12_2_pole: spotlight (s-2) as the pole-causing factor!
        self.wait_cue("s12_2_pole")
        pole_box = make_highlight_box(f2, color=RED_POLE, buff=0.10, stroke_width=2.0, fill_opacity=0.16)
        self.play_timed(Create(pole_box), Indicate(f2, color=RED_POLE, scale_factor=1.08), run_time=0.95)

        # s12_3_pole: reveal pole-order line & both side-by-side plots!
        self.wait_cue("s12_3_pole")
        self.play_timed(FadeIn(def_l2, shift=UP * 0.08), run_time=0.60)
        self.play_timed(
            FadeIn(c1, shift=UP * 0.10), FadeIn(c1_t), Create(p1), FadeIn(c1_pole_lbl),
            FadeIn(c2, shift=UP * 0.10), FadeIn(c2_t), Create(p2), FadeIn(c2_pole_lbl), FadeIn(c2_sub),
            run_time=1.45,
            rate_func=ease_out_cubic,
        )

        # s12_4: highlight superscript 1 & gently dim c2 using stroke opacity (NO curve fill artifact!)
        self.wait_cue("s12_4")
        self.play_timed(
            FadeIn(exp1, shift=UP * 0.12),
            Indicate(exp1, color=GOLD_CORE, scale_factor=1.24),
            FadeIn(c1_badge, shift=UP * 0.10),
            c2[1].animate.set_stroke(opacity=0.35),
            c2[0].animate.set_fill(opacity=0.14),
            p2[0].animate.set_stroke(opacity=0.35),
            p2[1].animate.set_stroke(opacity=0.35),
            p2[2].animate.set_stroke(opacity=0.35),
            c2_pole_lbl.animate.set_opacity(0.40),
            c2_t.animate.set_opacity(0.45),
            c2_sub.animate.set_opacity(0.45),
            run_time=1.05,
        )

        self.finish_scene(fade_time=0.45)


class S13_CoverSubMultiply(BaseSyncedScene):
    """3-stage lit pill strip ('遮' → '代' → '乘 x^m/m!') + parchment mask + final assembly."""

    SCENE_ID = "S13"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "口诀实战演示 · 例 2", accent=GOLD_CORE, step_index=2, total_steps=3)
        self.add(nav)

        ref_eq = math_tex(r"y'' - 3y' + 2y =", r"8e^{2x}", font_size=28)
        ref_eq[0].set_color(GRAY_SUB)
        ref_eq[1].set_color(RED_POLE)
        ref_eq.move_to(LEFT * 4.55 + UP * 2.52)
        self.add(ref_eq)

        strip_init = make_step_pill_strip(["① 遮", "② 代", "③ 乘 xᵐ / m!"], active_idx=-1).move_to(UP * 2.15)
        strip0 = make_step_pill_strip(["① 遮", "② 代", "③ 乘 xᵐ / m!"], active_idx=0).move_to(UP * 2.15)
        strip1 = make_step_pill_strip(["① 遮", "② 代", "③ 乘 xᵐ / m!"], active_idx=1).move_to(UP * 2.15)
        strip2 = make_step_pill_strip(["① 遮", "② 代", "③ 乘 xᵐ / m!"], active_idx=2).move_to(UP * 2.15)

        hs_l = math_tex(r"H(s) =", font_size=48, color=BLUE_SYS)
        hs_num = math_tex(r"1", font_size=44, color=INK_PRIMARY)
        hs_bar = Line(LEFT * 1.92, RIGHT * 1.92, stroke_width=2.5, color=INK_PRIMARY)
        f1 = math_tex(r"(s-1)", font_size=44, color=BLUE_SYS)
        f2 = math_tex(r"(s-2)", font_size=44, color=RED_POLE)
        hs_den = VGroup(f1, f2).arrange(RIGHT, buff=0.30).move_to(DOWN * 0.48)
        hs_bar.move_to(UP * 0.02)
        hs_num.move_to(UP * 0.48)
        hs_l.next_to(hs_bar, LEFT, buff=0.28)
        hs_grp = VGroup(hs_l, hs_num, hs_bar, hs_den).move_to(LEFT * 2.65 + UP * 0.56)

        mask = make_frosted_mask(f2, buff_x=0.10, buff_y=0.07)

        sub_eq = math_tex(r"\left.\frac{1}{s-1}\right|_{s=2}", r"=", r"\frac{1}{2-1}", r"=", r"1", font_size=40)
        sub_eq[0].set_color(BLUE_SYS)
        sub_eq[1].set_color(INK_PRIMARY)
        sub_eq[2].set_color(INK_PRIMARY)
        sub_eq[3].set_color(INK_PRIMARY)
        sub_eq[4].set_color(GOLD_CORE)
        sub_eq.move_to(LEFT * 2.55 + DOWN * 1.18)
        sub_arrow = Arrow(
            f1.get_bottom() + DOWN * 0.14,
            [f1.get_x(), sub_eq[0].get_top()[1] + 0.10, 0],
            buff=0, stroke_width=2.0, color=BLUE_SYS, max_tip_length_to_length_ratio=0.22,
        )

        tbl_panel = make_rule_panel(width=5.05, height=3.10, accent_color=BLUE_SYS)
        tbl_panel.move_to(RIGHT * 3.80 + DOWN * 0.25)
        tbl_title = zh_text("极点阶数对照", font_size=22, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        tbl_title.move_to(tbl_panel.get_top() + DOWN * 0.40).align_to(tbl_panel.get_left() + RIGHT * 0.36, LEFT)

        r1 = math_tex(r"m = 1 \;\longrightarrow\; x", font_size=33, color=GOLD_CORE)
        r2 = math_tex(r"m = 2 \;\longrightarrow\; \frac{x^2}{2}", font_size=33, color=INK_PRIMARY)
        r3 = math_tex(r"m \ge 3 \;\longrightarrow\; \frac{x^m}{m!}", font_size=33, color=GRAY_SUB)
        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        rows.next_to(tbl_title, DOWN, buff=0.28).align_to(tbl_title, LEFT)
        r1_wash = make_marker_wash(r1, color=GOLD_TINT, buff_x=0.10, buff_y=0.06)

        final_eq = math_tex(r"y^* =", r"1", r"\cdot", r"x", r"\cdot", r"8e^{2x}", r"=", r"8xe^{2x}", font_size=48)
        final_eq[0].set_color(INK_PRIMARY)
        final_eq[1].set_color(GOLD_CORE)
        final_eq[2].set_color(INK_PRIMARY)
        final_eq[3].set_color(GOLD_CORE)
        final_eq[4].set_color(INK_PRIMARY)
        final_eq[5].set_color(RED_POLE)
        final_eq[6].set_color(INK_PRIMARY)
        final_eq[7].set_color(GREEN_ANS)
        final_eq.move_to(DOWN * 2.48)
        final_box = make_highlight_box(final_eq[7], color=GREEN_ANS, buff=0.16, stroke_width=2.2, fill_opacity=0.16)

        self.wait_cue("s13_1")
        self.play_timed(FadeIn(strip_init, shift=UP * 0.12), FadeIn(hs_grp, shift=UP * 0.10), run_time=0.95)

        self.wait_cue("s13_2")
        self.play_timed(Transform(strip_init, strip0), f2.animate.set_opacity(0.20), FadeIn(mask, shift=DOWN * 0.18), run_time=0.90)

        self.wait_cue("s13_3")
        f1_wash = make_marker_wash(f1, color=BLUE_TINT, buff_x=0.08, buff_y=0.06)
        self.play_timed(Transform(strip_init, strip1), FadeIn(f1_wash), Create(sub_arrow), run_time=0.65)
        self.play_timed(Write(sub_eq), run_time=1.55, rate_func=ease_write)

        self.wait_cue("s13_4")
        self.play_timed(Transform(strip_init, strip2), FadeIn(tbl_panel, shift=LEFT * 0.14), FadeIn(tbl_title), FadeIn(r1_wash), Write(r1), run_time=1.15)

        self.wait_cue("s13_5")
        self.play_timed(Write(r2), run_time=0.80, rate_func=ease_write)
        self.play_timed(Write(r3), run_time=0.80, rate_func=ease_write)

        self.wait_cue("s13_6")
        ref_wash = make_marker_wash(ref_eq[1], color=RED_TINT, buff_x=0.08, buff_y=0.05)
        self.play_timed(Write(final_eq[:5]), run_time=0.95)
        self.play_timed(FadeIn(ref_wash), Indicate(ref_eq[1], color=RED_POLE, scale_factor=1.14), Write(final_eq[5]), run_time=0.85)
        self.play_timed(Write(final_eq[6:]), Create(final_box), run_time=0.95)

        self.finish_scene(fade_time=0.45)


class S14_Practice2(BaseSyncedScene):
    """[练一练 2] warm ivory notebook card."""

    SCENE_ID = "S14"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "随堂练习", accent=RED_POLE, step_index=2, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=9.6, height=3.9, stroke_color=RED_POLE).move_to(UP * 0.12)
        tag = make_section_tag("练一练 2", color=GOLD_CORE)
        prompt = zh_text("求下列微分方程的特解", font_size=28, color=INK_PRIMARY, font=ZH_FONT)
        hdr = VGroup(tag, prompt).arrange(RIGHT, buff=0.26).move_to(UP * 1.15)
        eq = math_tex(r"y'' + 4y' + 4y", r"=", r"e^{-2x}", font_size=58, color=INK_PRIMARY).move_to(DOWN * 0.08)
        eq[2].set_color(RED_POLE)
        hint = zh_text("提示：先因式分解 H(s)，留意极点阶数", font_size=23, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(DOWN * 1.28)

        self.wait_cue("s14_1")
        self.play_timed(FadeIn(card), FadeIn(hdr, shift=UP * 0.12), run_time=0.65)
        self.play_timed(Write(eq), run_time=1.70, rate_func=ease_write)

        self.wait_cue("s14_2")
        self.play_timed(FadeIn(hint, shift=UP * 0.10), run_time=0.60)

        self.finish_scene(fade_time=0.45)
