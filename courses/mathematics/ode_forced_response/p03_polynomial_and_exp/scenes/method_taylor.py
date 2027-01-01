"""Core method scenes for P3: S03 (Taylor expansion of H(s)) and S04 (Term replacement rule)."""

from __future__ import annotations

from manim import (
    VGroup,
    Arrow,
    DashedLine,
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
    make_rule_panel,
    make_highlight_box,
    make_marker_wash,
    make_step_pill_strip,
)
from shared.sync_scene import BaseSyncedScene
from helpers import make_small_tip_pill


class S03_TaylorExpand(BaseSyncedScene):
    """Step 1: Check non-pole H(s_0) and write Taylor expansion of H(s) at s = s_0."""

    SCENE_ID = "S03"

    def construct(self) -> None:
        nav = make_nav_bar("核心方法", "第一步 · 在 s = s₀ 处泰勒展开", accent=BLUE_SYS, step_index=0, total_steps=2)
        self.play_timed(FadeIn(nav), run_time=0.40)

        strip = make_step_pill_strip(["① 对 H(s) 泰勒展开", "② (s−s₀)ᵏ 换 k 阶导"], active_idx=0).scale(0.90).move_to(UP * 2.34)

        # Precondition row
        cond_tag = make_section_tag("前提条件", color=BLUE_SYS).scale(0.88)
        cond_rhs = math_tex(r"\mathrm{RHS} = P_n(x)e^{s_0 x}", font_size=28, color=RED_POLE)
        cond_sep = zh_text("，", font_size=24, color=INK_PRIMARY, font=ZH_SANS_FONT)
        cond_t1 = zh_text("s₀ 不是极点（", font_size=23, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        cond_h = math_tex(r"H(s_0)", font_size=28, color=BLUE_SYS)
        cond_t2 = zh_text(" 存在）", font_size=23, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        cond_rest = VGroup(cond_t1, cond_h, cond_t2).arrange(RIGHT, buff=0.06)
        cond_eq = VGroup(cond_rhs, cond_sep, cond_rest)
        cond_row = VGroup(cond_tag, cond_rhs, cond_sep, cond_rest).arrange(RIGHT, buff=0.14).move_to(UP * 1.42)
        cond_card = make_minimal_card(width=11.4, height=0.92, stroke_color=BLUE_SYS).move_to(cond_row)
        cond_card.set_z_index(1)
        cond_row.set_z_index(3)

        # Taylor expansion focal card
        t_card = make_minimal_card(width=12.1, height=2.55, stroke_color=GOLD_CORE).move_to(DOWN * 0.40)
        t_title = zh_text("把系统函数 H(s) 在 s = s₀ 处做泰勒展开：", font_size=22, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
        t_title.move_to(t_card.get_top() + DOWN * 0.36)

        taylor = math_tex(
            r"H(s) =",
            r"H(s_0)",
            r"+",
            r"H'(s_0)(s-s_0)",
            r"+",
            r"\frac{H''(s_0)}{2!}(s-s_0)^2",
            r"+ \cdots",
            font_size=34,
            color=INK_PRIMARY,
        ).move_to(DOWN * 0.25)
        taylor[1].set_color(BLUE_SYS)
        taylor[3].set_color(GOLD_CORE)
        taylor[5].set_color(RED_POLE)

        # Implicit (s - s_0)^0 hint directly under H(s_0)
        zero_pow = math_tex(r"\times\,(s - s_0)^0", font_size=24, color=BLUE_SYS)
        zero_pow.next_to(taylor[1], DOWN, buff=0.40)
        zero_arr = Arrow(
            zero_pow.get_top() + UP * 0.02,
            taylor[1].get_bottom() + DOWN * 0.04,
            buff=0.0,
            stroke_width=2.0,
            color=BLUE_SYS,
            max_tip_length_to_length_ratio=0.28,
        )
        zero_wash = make_marker_wash(taylor[1], color=BLUE_TINT, buff_x=0.10, buff_y=0.08)
        zero_note = make_small_tip_pill("常数项可看作乘了 (s − s₀)⁰", color=BLUE_SYS, tint=BLUE_TINT, font_size=19).move_to(DOWN * 2.15)

        t_card.set_z_index(1)
        zero_wash.set_z_index(2)
        VGroup(t_title, taylor, zero_pow, zero_arr, zero_note).set_z_index(3)

        # s03_1
        self.wait_cue("s03_1")
        self.play_timed(FadeIn(strip, shift=UP * 0.10), run_time=0.55)

        # s03_2
        self.wait_cue("s03_2")
        self.play_timed(FadeIn(cond_card, shift=UP * 0.08), FadeIn(cond_tag), Write(cond_eq[0]), run_time=0.80)

        # s03_3
        self.wait_cue("s03_3")
        self.play_timed(FadeIn(cond_eq[1]), FadeIn(cond_eq[2], shift=UP * 0.06), run_time=0.85)

        # s03_4
        self.wait_cue("s03_4")
        self.play_timed(FadeIn(t_card, shift=UP * 0.10), FadeIn(t_title), run_time=0.65)

        # s03_5
        self.wait_cue("s03_5")
        self.play_timed(Write(taylor[0]), Write(taylor[1]), run_time=0.65, rate_func=ease_write)
        self.play_timed(Write(taylor[2]), Write(taylor[3]), run_time=0.80, rate_func=ease_write)
        self.play_timed(Write(taylor[4]), Write(taylor[5]), Write(taylor[6]), run_time=1.05, rate_func=ease_write)

        # s03_6
        self.wait_cue("s03_6")
        self.play_timed(FadeIn(zero_wash), FadeIn(zero_arr), Write(zero_pow), FadeIn(zero_note, shift=UP * 0.08), run_time=0.95)
        self.play_timed(Indicate(zero_pow, color=BLUE_SYS, scale_factor=1.08), run_time=0.45)

        self.finish_scene(fade_time=0.45)


class S04_ReplaceRule(BaseSyncedScene):
    """Step 2: Direct visual replacement (s-s_0)^k -> P_n^{(k)}(x) & final formula card (NO derivation/principle)."""

    SCENE_ID = "S04"

    def construct(self) -> None:
        nav = make_nav_bar("核心方法", "第二步 · 替换规则与特解公式", accent=GOLD_CORE, step_index=1, total_steps=2)
        self.add(nav)

        strip = make_step_pill_strip(["① 对 H(s) 泰勒展开", "② (s−s₀)ᵏ 换 k 阶导"], active_idx=1).scale(0.90).move_to(UP * 2.34)
        self.play_timed(FadeIn(strip), run_time=0.45)

        # Upper Taylor mapping banner
        map_txt = math_tex(r"(s - s_0)^k", r"\;\longmapsto\;", r"P_n^{(k)}(x)", font_size=36)
        map_txt[0].set_color(RED_POLE)
        map_txt[1].set_color(INK_PRIMARY)
        map_txt[2].set_color(GOLD_CORE)
        map_lbl = zh_text("直接替换：", font_size=22, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
        map_row = VGroup(map_lbl, map_txt).arrange(RIGHT, buff=0.22).move_to(UP * 1.48)
        map_box = make_minimal_card(width=map_row.width + 0.90, height=0.92, stroke_color=RED_POLE).move_to(map_row)
        map_box.set_z_index(1)
        map_row.set_z_index(3)

        # 3 visual correspondence pills (k=0, 1, 2)
        def make_map_pill(lhs: str, rhs: str, color: str, tint: str) -> VGroup:
            m = math_tex(lhs, r"\mapsto", rhs, font_size=28)
            m[0].set_color(INK_PRIMARY)
            m[1].set_color(color)
            m[2].set_color(color)
            box = RoundedRectangle(
                width=m.width + 0.50, height=0.76, corner_radius=0.12,
                fill_color=tint, fill_opacity=0.88,
                stroke_color=color, stroke_width=1.5,
            )
            m.move_to(box.get_center())
            return VGroup(box, m)

        p0 = make_map_pill(r"(s-s_0)^0", r"P_n(x)", BLUE_SYS, BLUE_TINT)
        p1 = make_map_pill(r"(s-s_0)^1", r"P_n'(x)", GOLD_CORE, GOLD_TINT)
        p2 = make_map_pill(r"(s-s_0)^2", r"P_n''(x)", RED_POLE, RED_TINT)
        pdots = math_tex(r"\cdots", font_size=32, color=GRAY_MUTE)
        pills = VGroup(p0, p1, p2, pdots).arrange(RIGHT, buff=0.30).move_to(UP * 0.34)

        # Final formula rule card
        rule_card = make_rule_panel(width=12.35, height=1.75, accent_color=GREEN_ANS).move_to(DOWN * 1.12)
        rule_tag = make_section_tag("核心公式", color=GREEN_ANS, tint=GREEN_TINT).scale(0.86)
        rule_tag.move_to(rule_card.get_top() + DOWN * 0.34 + LEFT * 5.05)

        final_eq = math_tex(
            r"y^* =",
            r"e^{s_0 x}",
            r"\Big[",
            r"H(s_0)P_n(x)",
            r"+",
            r"H'(s_0)P_n'(x)",
            r"+",
            r"\frac{H''(s_0)}{2!}P_n''(x)",
            r"+ \cdots",
            r"\Big]",
            font_size=33,
            color=INK_PRIMARY,
        ).move_to(DOWN * 1.24 + RIGHT * 0.14)
        final_eq[0].set_color(GREEN_ANS)
        final_eq[1].set_color(RED_POLE)
        final_eq[3].set_color(BLUE_SYS)
        final_eq[5].set_color(GOLD_CORE)
        final_eq[7].set_color(RED_POLE)
        rule_card.set_z_index(1)
        VGroup(rule_tag, final_eq).set_z_index(3)

        # Dashed vertical connector lines from pills down to corresponding formula terms
        conn0 = DashedLine(p0.get_bottom() + DOWN * 0.04, final_eq[3].get_top() + UP * 0.10, dash_length=0.07, stroke_width=1.6, color=BLUE_SYS)
        conn1 = DashedLine(p1.get_bottom() + DOWN * 0.04, final_eq[5].get_top() + UP * 0.10, dash_length=0.07, stroke_width=1.6, color=GOLD_CORE)
        conn2 = DashedLine(p2.get_bottom() + DOWN * 0.04, final_eq[7].get_top() + UP * 0.10, dash_length=0.07, stroke_width=1.6, color=RED_POLE)
        VGroup(conn0, conn1, conn2).set_z_index(2)

        # Termination condition pill at bottom
        stop_tip = make_small_tip_pill(
            "终止条件：一直写到 Pₙ(x) 求导变为 0 为止！（n 次多项式最多算到 n 阶导）",
            color=GOLD_CORE,
            tint=GOLD_TINT,
            font_size=20,
        ).move_to(DOWN * 2.38)
        stop_tip.set_z_index(3)

        # s04_1
        self.wait_cue("s04_1")
        self.play_timed(FadeIn(map_box, shift=UP * 0.08), FadeIn(map_row, shift=UP * 0.08), run_time=0.65)

        # s04_2
        self.wait_cue("s04_2")
        self.play_timed(Indicate(map_txt, color=GOLD_CORE, scale_factor=1.05), run_time=0.60)

        # s04_3
        self.wait_cue("s04_3")
        self.play_timed(FadeIn(p0, shift=UP * 0.08), run_time=0.55)
        self.play_timed(FadeIn(p1, shift=UP * 0.08), run_time=0.55)
        self.play_timed(FadeIn(p2, shift=UP * 0.08), FadeIn(pdots), run_time=0.60)

        # s04_4
        self.wait_cue("s04_4")
        self.play_timed(FadeIn(rule_card, shift=UP * 0.10), FadeIn(rule_tag), run_time=0.55)
        self.play_timed(Create(conn0), Create(conn1), Create(conn2), Write(final_eq), run_time=1.65, rate_func=ease_write)

        # s04_5
        self.wait_cue("s04_5")
        self.play_timed(FadeIn(stop_tip, shift=UP * 0.08), run_time=0.65)
        self.play_timed(Indicate(stop_tip[1], color=GOLD_CORE, scale_factor=1.04), run_time=0.50)

        self.finish_scene(fade_time=0.45)
