"""Example 1 scenes for P3: y'' - 2y' + y = x^2 e^{2x} (mixed polynomial-exponential, non-pole)."""

from __future__ import annotations

from manim import (
    VGroup,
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
    make_step_pill_strip,
)
from shared.sync_scene import BaseSyncedScene
from helpers import (
    make_derivative_ladder,
    make_term_pair_chip,
    make_coeff_row,
    make_small_tip_pill,
    make_stop_badge,
)


class S05_Ex1Setup(BaseSyncedScene):
    """[例 1] Read ODE, compute H(s) = (s-1)^{-2}, extract P_2(x) & s_0, verify non-pole."""

    SCENE_ID = "S05"

    def construct(self) -> None:
        nav = make_nav_bar("例 1", "多项式与指数混合激励", accent=BLUE_SYS, step_index=0, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        strip = make_step_pill_strip(["① 求 H(s) 与 s₀", "② 泰勒系数 & 求导", "③ 配对合体"], active_idx=0).scale(0.88).move_to(UP * 2.34)

        # Problem banner
        tag = make_section_tag("例 1", color=BLUE_SYS)
        eq = math_tex(r"y'' - 2y' + y", r"=", r"x^2", r"e^{2x}", font_size=48)
        eq[0].set_color(BLUE_SYS)
        eq[1].set_color(INK_PRIMARY)
        eq[2].set_color(GOLD_CORE)
        eq[3].set_color(RED_POLE)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.26).move_to(UP * 1.42)
        prob_card = make_minimal_card(width=prob_row.width + 1.0, height=1.06, stroke_color=BLUE_SYS).move_to(prob_row)
        prob_card.set_z_index(1)
        prob_row.set_z_index(3)

        # Left card: System function H(s) rewritten as negative power
        lx = -3.10
        l_card = make_minimal_card(width=5.80, height=2.84, stroke_color=BLUE_SYS).move_to([lx, -0.82, 0])
        l_title = zh_text("系统函数 H(s)", font_size=21, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM").move_to(l_card.get_top() + DOWN * 0.34)
        hs1 = math_tex(r"H(s) = \frac{1}{s^2 - 2s + 1} = \frac{1}{(s-1)^2}", font_size=27, color=BLUE_SYS).move_to([lx, -0.54, 0])
        hs2 = math_tex(r"= (s - 1)^{-2}", font_size=36, color=INK_PRIMARY).move_to([lx, -1.26, 0])
        hs_tip = make_small_tip_pill("写成负幂次，求导超轻松！", color=GOLD_CORE, tint=GOLD_TINT, font_size=17).move_to([lx, -1.90, 0])
        l_card.set_z_index(1)
        VGroup(l_title, hs1, hs2, hs_tip).set_z_index(3)

        # Right card: RHS split + non-pole check
        rx = 3.10
        r_card = make_minimal_card(width=5.80, height=2.84, stroke_color=RED_POLE).move_to([rx, -0.82, 0])
        r_title = zh_text("拆出右端 & 验证非极点", font_size=21, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(r_card.get_top() + DOWN * 0.34)
        split_row = VGroup(
            math_tex(r"P_2(x) = x^2", font_size=30, color=GOLD_CORE),
            math_tex(r"s_0 = 2", font_size=30, color=RED_POLE),
        ).arrange(RIGHT, buff=0.60).move_to([rx, -0.50, 0])
        check = math_tex(r"H(2) = (2 - 1)^{-2} = 1", font_size=31, color=GREEN_ANS).move_to([rx, -1.22, 0])
        ok_badge = make_small_tip_pill("H(2) 存在，不是极点 ✓", color=GREEN_ANS, tint=GREEN_TINT, font_size=18).move_to([rx, -1.90, 0])
        r_card.set_z_index(1)
        VGroup(r_title, split_row, check, ok_badge).set_z_index(3)

        # s05_1
        self.wait_cue("s05_1")
        self.play_timed(FadeIn(strip, shift=UP * 0.08), FadeIn(prob_card), FadeIn(tag), Write(eq), run_time=1.35, rate_func=ease_write)

        # s05_2
        self.wait_cue("s05_2")
        self.play_timed(FadeIn(l_card, shift=UP * 0.10), FadeIn(l_title), Write(hs1), run_time=1.10, rate_func=ease_write)

        # s05_3
        self.wait_cue("s05_3")
        self.play_timed(Write(hs2), FadeIn(hs_tip, shift=UP * 0.06), run_time=0.85, rate_func=ease_write)

        # s05_4
        self.wait_cue("s05_4")
        self.play_timed(FadeIn(r_card, shift=UP * 0.10), FadeIn(r_title), Write(split_row), run_time=1.05, rate_func=ease_write)

        # s05_5
        self.wait_cue("s05_5")
        self.play_timed(Write(check), FadeIn(ok_badge, shift=UP * 0.06), run_time=0.95, rate_func=ease_write)
        self.play_timed(Indicate(ok_badge[1], color=GREEN_ANS, scale_factor=1.05), run_time=0.45)

        self.finish_scene(fade_time=0.45)


class S06_Ex1Derivs(BaseSyncedScene):
    """[例 1] Left: Taylor coefficients H(2), H'(2), H''(2)/2!. Right: Polynomial derivative ladder."""

    SCENE_ID = "S06"

    def construct(self) -> None:
        nav = make_nav_bar("例 1", "算泰勒系数 & 多项式求导", accent=GOLD_CORE, step_index=1, total_steps=3)
        self.add(nav)

        strip = make_step_pill_strip(["① 求 H(s) 与 s₀", "② 泰勒系数 & 求导", "③ 配对合体"], active_idx=1).scale(0.88).move_to(UP * 2.34)
        self.play_timed(FadeIn(strip), run_time=0.40)

        # Note pill: quadratic stops at 2nd derivative
        note = make_small_tip_pill("P₂(x) 是二次多项式 → 只需算到 2 阶导！", color=GOLD_CORE, tint=GOLD_TINT, font_size=19).move_to(UP * 1.68)

        # Left column: Taylor coefficients
        lx = -3.12
        l_card = make_minimal_card(width=5.92, height=3.98, stroke_color=BLUE_SYS).move_to([lx, -0.62, 0])
        l_title = zh_text("左：H(s) 在 s₀ = 2 处的泰勒系数", font_size=20, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM").move_to(l_card.get_top() + DOWN * 0.30)

        c0 = make_coeff_row(r"H(2) = (2-1)^{-2}", r"1", color=BLUE_SYS, tint=BLUE_TINT, font_size=24)
        c1_d = math_tex(r"H'(s) = -2(s-1)^{-3}", font_size=22, color=GRAY_SUB)
        c1 = make_coeff_row(r"H'(2)", r"-2", color=GOLD_CORE, tint=GOLD_TINT, font_size=24)
        c2_d = math_tex(r"H''(s) = 6(s-1)^{-4} \;\Rightarrow\; H''(2) = 6", font_size=21, color=GRAY_SUB)
        c2 = make_coeff_row(r"\frac{H''(2)}{2!} = \frac{6}{2}", r"3", color=RED_POLE, tint=RED_TINT, font_size=23)
        l_stack = VGroup(c0, c1_d, c1, c2_d, c2).arrange(DOWN, buff=0.11).move_to([lx, -0.82, 0])
        l_card.set_z_index(1)
        VGroup(l_title, l_stack).set_z_index(3)

        # Right column: Polynomial derivative ladder
        rx = 3.22
        r_card = make_minimal_card(width=5.65, height=3.98, stroke_color=RED_POLE).move_to([rx, -0.62, 0])
        r_title = zh_text("右：P₂(x) = x² 逐阶求导阶梯", font_size=20, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(r_card.get_top() + DOWN * 0.30)

        ladder_rows, ladder_arrows = make_derivative_ladder(
            [
                ("0 阶", r"P_2(x) = x^2", BLUE_SYS, BLUE_TINT),
                ("1 阶", r"P_2'(x) = 2x", GOLD_CORE, GOLD_TINT),
                ("2 阶", r"P_2''(x) = 2", RED_POLE, RED_TINT),
                ("3 阶", r"P_2'''(x) = 0", GRAY_MUTE, "#EFEAE0"),
            ],
            row_width=4.52,
            row_height=0.56,
            gap=0.22,
        )
        ladder = VGroup(ladder_rows, ladder_arrows).move_to([rx, -0.82, 0])
        stop_b = make_stop_badge("停止！").move_to([ladder_rows[3].get_right()[0] - 0.56, ladder_rows[3].get_y(), 0])
        r_card.set_z_index(1)
        VGroup(r_title, ladder, stop_b).set_z_index(3)

        # s06_1
        self.wait_cue("s06_1")
        self.play_timed(FadeIn(note, shift=UP * 0.08), FadeIn(l_card), FadeIn(l_title), FadeIn(r_card), FadeIn(r_title), run_time=0.80)

        # s06_2
        self.wait_cue("s06_2")
        self.play_timed(FadeIn(c0, shift=UP * 0.08), run_time=0.65)

        # s06_3
        self.wait_cue("s06_3")
        self.play_timed(Write(c1_d), FadeIn(c1, shift=UP * 0.08), run_time=0.95, rate_func=ease_write)

        # s06_4
        self.wait_cue("s06_4")
        self.play_timed(Write(c2_d), FadeIn(c2, shift=UP * 0.08), run_time=1.05, rate_func=ease_write)
        self.play_timed(Indicate(c2[1], color=RED_POLE, scale_factor=1.05), run_time=0.45)

        # s06_5
        self.wait_cue("s06_5")
        self.play_timed(FadeIn(ladder_rows[0], shift=DOWN * 0.06), run_time=0.40)
        self.play_timed(Create(ladder_arrows[0]), FadeIn(ladder_rows[1], shift=DOWN * 0.06), run_time=0.48)
        self.play_timed(Create(ladder_arrows[1]), FadeIn(ladder_rows[2], shift=DOWN * 0.06), run_time=0.48)
        self.play_timed(Create(ladder_arrows[2]), FadeIn(ladder_rows[3], shift=DOWN * 0.06), FadeIn(stop_b), run_time=0.55)

        self.finish_scene(fade_time=0.45)


class S07_Ex1Combine(BaseSyncedScene):
    """[例 1] Color-coded term pairing, multiply by e^{2x}, simplify to (x^2 - 4x + 6)e^{2x}."""

    SCENE_ID = "S07"

    def construct(self) -> None:
        nav = make_nav_bar("例 1", "配对相乘得出特解", accent=GREEN_ANS, step_index=2, total_steps=3)
        self.add(nav)

        strip = make_step_pill_strip(["① 求 H(s) 与 s₀", "② 泰勒系数 & 求导", "③ 配对合体"], active_idx=2).scale(0.88).move_to(UP * 2.34)
        self.play_timed(FadeIn(strip), run_time=0.40)

        # Three color-coded pairing chips
        pair0 = make_term_pair_chip("0 阶", r"1", r"x^2", color=BLUE_SYS, tint=BLUE_TINT, font_size=30)
        pair1 = make_term_pair_chip("1 阶", r"(-2)", r"2x", color=GOLD_CORE, tint=GOLD_TINT, font_size=30)
        pair2 = make_term_pair_chip("2 阶", r"3", r"2", color=RED_POLE, tint=RED_TINT, font_size=30)
        pairs = VGroup(pair0, pair1, pair2).arrange(RIGHT, buff=0.38).move_to(UP * 1.18)

        # Assembled formula line
        l1 = math_tex(
            r"y^* =",
            r"e^{2x}",
            r"\Big[",
            r"1 \cdot x^2",
            r"+",
            r"(-2)\cdot 2x",
            r"+",
            r"3 \cdot 2",
            r"\Big]",
            font_size=38,
        ).move_to(DOWN * 0.08)
        l1[0].set_color(INK_PRIMARY)
        l1[1].set_color(RED_POLE)
        l1[3].set_color(BLUE_SYS)
        l1[5].set_color(GOLD_CORE)
        l1[7].set_color(RED_POLE)

        # Final simplified boxed answer
        ans = math_tex(r"y^* = \bigl(x^2 - 4x + 6\bigr)e^{2x}", font_size=48, color=GREEN_ANS).move_to(DOWN * 1.24)
        ans_box = make_highlight_box(ans, color=GREEN_ANS, buff=0.22, stroke_width=2.4, fill_opacity=0.18)
        ans_box.set_z_index(1)
        ans.set_z_index(3)

        # Quick verification check pill
        verify_txt = VGroup(
            zh_text("验算：", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM"),
            math_tex(r"y^{*\prime\prime} - 2y^{*\prime} + y^* = x^2 e^{2x}\;\;\checkmark", font_size=24, color=GRAY_SUB),
        ).arrange(RIGHT, buff=0.08)
        verify_wash = make_marker_wash(verify_txt, color=GREEN_TINT, buff_x=0.20, buff_y=0.09)
        verify_grp = VGroup(verify_wash, verify_txt).move_to(DOWN * 2.26)

        # s07_1
        self.wait_cue("s07_1")
        self.play_timed(FadeIn(pairs, shift=UP * 0.10), run_time=0.80)

        # s07_2
        self.wait_cue("s07_2")
        self.play_timed(Indicate(pair0[1], color=BLUE_SYS, scale_factor=1.08), Write(l1[0:4]), run_time=0.80)
        self.play_timed(Indicate(pair1[1], color=GOLD_CORE, scale_factor=1.08), Write(l1[4:6]), run_time=0.75)
        self.play_timed(Indicate(pair2[1], color=RED_POLE, scale_factor=1.08), Write(l1[6:]), run_time=0.75)

        # s07_3
        self.wait_cue("s07_3")
        self.play_timed(Write(ans), Create(ans_box), run_time=1.05, rate_func=ease_write)

        # s07_4
        self.wait_cue("s07_4")
        self.play_timed(FadeIn(verify_grp, shift=UP * 0.08), run_time=0.70)
        self.play_timed(Indicate(ans, color=GREEN_ANS, scale_factor=1.04), run_time=0.45)

        self.finish_scene(fade_time=0.50)
