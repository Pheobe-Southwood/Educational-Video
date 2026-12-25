"""Case 1 scenes for P2: S07 (Rule transfer), S08 (Ex2 setup), S09 (Ex2 solve), S10 (Practice 1)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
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
)
from shared.theme import (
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
    ease_write,
)
from shared.components import (
    make_nav_bar,
    make_section_tag,
    make_rule_panel,
    make_minimal_card,
    make_highlight_box,
    make_marker_wash,
)
from shared.sync_scene import BaseSyncedScene


class S07_Case1Rule(BaseSyncedScene):
    """Transfer P1 rule e^{s0 x} -> H(s0)e^{s0 x} cleanly into Re[...] and Im[...]."""

    SCENE_ID = "S07"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "三角与混合激励，且 H(s₀) 存在", accent=BLUE_SYS, step_index=0, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        # Top P1 recap bar
        p1_lbl = zh_text("P1 规则回顾：", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
        p1_eq = math_tex(r"e^{s_0 x} \;\longrightarrow\; y^* = H(s_0)\,e^{s_0 x}", font_size=34, color=INK_PRIMARY)
        p1_bar = VGroup(p1_lbl, p1_eq).arrange(RIGHT, buff=0.18).move_to(UP * 2.18)
        p1_box = RoundedRectangle(
            width=p1_bar.width + 0.60, height=0.76, corner_radius=0.14,
            fill_color=BG_ELEVATED, fill_opacity=0.95, stroke_color=BG_BORDER, stroke_width=1.2,
        ).move_to(p1_bar)
        p1_box.set_z_index(1)
        p1_bar.set_z_index(3)

        # Left card: cos / Re
        l_cx = -3.18
        l_card = make_rule_panel(width=5.75, height=3.15, accent_color=BLUE_SYS).move_to([l_cx, 0.02, 0])
        l_tag = make_section_tag("余弦型 · 取实部 Re", color=BLUE_SYS).scale(0.90).move_to([l_cx - 0.85, 1.08, 0])
        l_in = math_tex(r"e^{kx}\cos\beta x = \operatorname{Re}\!\left[e^{", r"s_0", r"x}\right]", font_size=31)
        l_in[0].set_color(INK_PRIMARY)
        l_in[1].set_color(RED_POLE)
        l_in[2].set_color(INK_PRIMARY)
        l_in.move_to([l_cx + 0.05, 0.16, 0])
        l_out = math_tex(r"y^* = \operatorname{Re}\!\left[H(", r"s_0", r")\,e^{", r"s_0", r"x}\right]", font_size=36, color=BLUE_SYS)
        l_out[1].set_color(RED_POLE)
        l_out[3].set_color(RED_POLE)
        l_out.move_to([l_cx + 0.05, -0.82, 0])
        l_wash = make_marker_wash(l_out, color=BLUE_TINT, buff_x=0.14, buff_y=0.09)
        l_card.set_z_index(1)
        l_wash.set_z_index(2)
        VGroup(l_tag, l_in, l_out).set_z_index(3)

        # Right card: sin / Im
        r_cx = 3.18
        r_card = make_rule_panel(width=5.75, height=3.15, accent_color=RED_POLE).move_to([r_cx, 0.02, 0])
        r_tag = make_section_tag("正弦型 · 取虚部 Im", color=RED_POLE).scale(0.90).move_to([r_cx - 0.85, 1.08, 0])
        r_in = math_tex(r"e^{kx}\sin\beta x = \operatorname{Im}\!\left[e^{", r"s_0", r"x}\right]", font_size=31)
        r_in[0].set_color(INK_PRIMARY)
        r_in[1].set_color(RED_POLE)
        r_in[2].set_color(INK_PRIMARY)
        r_in.move_to([r_cx + 0.05, 0.16, 0])
        r_out = math_tex(r"y^* = \operatorname{Im}\!\left[H(", r"s_0", r")\,e^{", r"s_0", r"x}\right]", font_size=36, color=RED_POLE)
        r_out[1].set_color(RED_POLE)
        r_out[3].set_color(RED_POLE)
        r_out.move_to([r_cx + 0.05, -0.82, 0])
        r_wash = make_marker_wash(r_out, color=RED_TINT, buff_x=0.14, buff_y=0.09)
        r_card.set_z_index(1)
        r_wash.set_z_index(2)
        VGroup(r_tag, r_in, r_out).set_z_index(3)

        # Shared parameter & linearity note strip
        param_txt = zh_text("其中 s₀ = k + βi；右边自带实数系数 A 时，可直接提到 Re / Im 外面", font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM")
        param_box = RoundedRectangle(
            width=11.4, height=0.62, corner_radius=0.11,
            fill_color=GOLD_TINT, fill_opacity=0.88, stroke_color=GOLD_CORE, stroke_width=1.3,
        ).move_to(DOWN * 1.98)
        param_txt.move_to(param_box)

        lin_note = zh_text("原理：实系数线性方程中，求导与取 Re / Im 可交换顺序", font_size=19, color=GRAY_SUB, font=ZH_SANS_FONT)
        lin_note.move_to(DOWN * 2.54)

        # s07_1
        self.wait_cue("s07_1")
        self.play_timed(FadeIn(l_card, shift=UP * 0.12), FadeIn(r_card, shift=UP * 0.12), FadeIn(l_tag), FadeIn(r_tag), run_time=0.80)

        # s07_2
        self.wait_cue("s07_2")
        self.play_timed(FadeIn(p1_box, shift=DOWN * 0.10), FadeIn(p1_bar, shift=DOWN * 0.10), run_time=0.85)

        # s07_3a / s07_3b
        self.wait_cue("s07_3a")
        self.play_timed(Write(l_in), run_time=1.20, rate_func=ease_write)
        self.wait_cue("s07_3b")
        self.play_timed(Indicate(l_in[1], color=GOLD_CORE, scale_factor=1.22), FadeIn(param_box, shift=UP * 0.08), FadeIn(param_txt), run_time=0.85)

        # s07_4: ghost s_0 arcs into H(s_0)
        self.wait_cue("s07_4")
        ghost = l_in[1].copy().set_color(RED_POLE)
        ghost.set_z_index(10)
        arc = ArcBetweenPoints(l_in[1].get_center(), l_out[1].get_center(), angle=0.55)
        self.play_timed(MoveAlongPath(ghost, arc), run_time=0.80, rate_func=ease_in_out_quart)
        self.play_timed(FadeOut(ghost), FadeIn(l_wash), Write(l_out), run_time=1.20, rate_func=ease_write)

        # s07_5: linearity note
        self.wait_cue("s07_5")
        self.play_timed(FadeIn(lin_note, shift=UP * 0.08), run_time=0.70)

        # s07_6: mirror to sin / Im card
        self.wait_cue("s07_6")
        self.play_timed(Write(r_in), run_time=0.95, rate_func=ease_write)
        self.play_timed(FadeIn(r_wash), Write(r_out), run_time=1.10, rate_func=ease_write)

        self.finish_scene(fade_time=0.45)


class S08_Ex2Setup(BaseSyncedScene):
    """[例 2] y'' + y = 8cos 2x: compute H(s) and extract s_0 = 2i."""

    SCENE_ID = "S08"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "例 2 · 求 H(s) 与 s₀", accent=BLUE_SYS, step_index=1, total_steps=3)
        self.add(nav)

        tag = make_section_tag("例 2", color=BLUE_SYS)
        eq = math_tex(r"y'' + y", r"=", r"8\cos 2x", font_size=56)
        eq[0].set_color(INK_PRIMARY)
        eq[1].set_color(INK_PRIMARY)
        eq[2].set_color(RED_POLE)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.30).move_to(UP * 2.02)

        lhs_wash = make_marker_wash(eq[0], color=BLUE_TINT, buff_x=0.12, buff_y=0.08)
        rhs_wash = make_marker_wash(eq[2], color=RED_TINT, buff_x=0.12, buff_y=0.08)

        # Left column: H(s)
        s1_lbl = zh_text("① 第一步：求系统函数 H(s)", font_size=24, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        s1_lbl.move_to(LEFT * 3.25 + UP * 0.45)
        hs_eq = math_tex(r"H(s) = \frac{1}{s^2 + 1}", font_size=50, color=BLUE_SYS).move_to(LEFT * 3.25 + DOWN * 0.72)
        s1_note = zh_text("实数域无法因式分解，直接保留", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT).next_to(hs_eq, DOWN, buff=0.38)

        # Divider
        div = Line(UP * 0.65, DOWN * 1.95, stroke_width=1.1, color=BG_BORDER).move_to(DOWN * 0.45)

        # Right column: RHS conversion
        s2_lbl = zh_text("② 第二步：右边改写为指数实部", font_size=24, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
        s2_lbl.move_to(RIGHT * 3.20 + UP * 0.45)
        rhs_conv = math_tex(r"8\cos 2x = \operatorname{Re}\!\left[8e^{", r"2i", r"x}\right]", font_size=40)
        rhs_conv[0].set_color(INK_PRIMARY)
        rhs_conv[1].set_color(RED_POLE)
        rhs_conv[2].set_color(INK_PRIMARY)
        rhs_conv.move_to(RIGHT * 3.20 + DOWN * 0.42)

        s0_lbl = math_tex(r"s_0 = 2i", font_size=42, color=RED_POLE).move_to(RIGHT * 3.20 + DOWN * 1.68)
        s0_wash = make_marker_wash(s0_lbl, color=RED_TINT, buff_x=0.18, buff_y=0.09)
        dash = DashedLine(
            rhs_conv[1].get_bottom() + DOWN * 0.12,
            s0_lbl.get_top() + UP * 0.14,
            dash_length=0.08, color=RED_POLE, stroke_width=1.8,
        )
        coeff_note = zh_text("实数系数 8 原样带着", font_size=19, color=GRAY_SUB, font=ZH_SANS_FONT).next_to(s0_lbl, DOWN, buff=0.30)

        # s08_1
        self.wait_cue("s08_1")
        self.play_timed(FadeIn(prob_row, shift=UP * 0.12), run_time=0.85)

        # s08_2
        self.wait_cue("s08_2")
        self.play_timed(FadeIn(lhs_wash), eq[0].animate.set_color(BLUE_SYS), FadeIn(s1_lbl, shift=UP * 0.08), run_time=0.60)
        self.play_timed(Write(hs_eq), FadeIn(s1_note), run_time=1.35, rate_func=ease_write)

        # s08_3
        self.wait_cue("s08_3")
        self.play_timed(FadeOut(lhs_wash), FadeIn(rhs_wash), Create(div), FadeIn(s2_lbl, shift=UP * 0.08), run_time=0.60)
        self.play_timed(Write(rhs_conv), run_time=1.35, rate_func=ease_write)

        # s08_4
        self.wait_cue("s08_4")
        self.play_timed(Create(dash), FadeIn(s0_wash), Write(s0_lbl), FadeIn(coeff_note, shift=UP * 0.08), run_time=1.05)

        self.wait_until(self.timing.duration - 0.05)


class S09_Ex2Solve(BaseSyncedScene):
    """[例 2] substitute s_0 = 2i into H(s) and take Re[...] to obtain -(8/3)cos 2x."""

    SCENE_ID = "S09"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "例 2 · 代入取实部", accent=BLUE_SYS, step_index=2, total_steps=3)
        self.add(nav)

        # Compact reference header strip
        ref = math_tex(
            r"y'' + y = 8\cos 2x", r"\qquad",
            r"H(s) = \frac{1}{s^2 + 1}", r"\qquad",
            r"s_0 = 2i",
            font_size=30,
        )
        ref[0].set_color(GRAY_SUB)
        ref[2].set_color(BLUE_SYS)
        ref[4].set_color(RED_POLE)
        ref.move_to(UP * 2.28)
        ref_line = Line(LEFT * 5.8, RIGHT * 5.8, stroke_width=1.0, color=BG_BORDER).next_to(ref, DOWN, buff=0.22)
        self.add(ref, ref_line)

        # Step 1: H(2i) substitution
        sub_eq = math_tex(
            r"H(2i) = \frac{1}{(2i)^2 + 1}",
            r"=",
            r"\frac{1}{-4 + 1}",
            r"=",
            r"-\frac{1}{3}",
            font_size=46,
        )
        sub_eq[0].set_color(BLUE_SYS)
        sub_eq[1].set_color(INK_PRIMARY)
        sub_eq[2].set_color(INK_PRIMARY)
        sub_eq[3].set_color(INK_PRIMARY)
        sub_eq[4].set_color(GOLD_CORE)
        sub_eq.move_to(UP * 0.88)

        i2_tag = zh_text("提醒：i² = −1，所以 (2i)² = −4", font_size=20, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
        i2_box = RoundedRectangle(
            width=i2_tag.width + 0.40, height=0.48, corner_radius=0.09,
            fill_color=RED_TINT, fill_opacity=0.88, stroke_color=RED_POLE, stroke_width=1.2,
        ).move_to(LEFT * 0.45 + DOWN * 0.06)
        i2_tag.move_to(i2_box)

        # Step 2: Assemble inside Re[...]
        ans_l1 = math_tex(
            r"y^* = \operatorname{Re}\!\left[\left(-\frac{1}{3}\right)\cdot 8e^{2ix}\right]",
            r"=",
            r"-\frac{8}{3}\operatorname{Re}\!\left[e^{2ix}\right]",
            font_size=40,
            color=INK_PRIMARY,
        ).move_to(DOWN * 1.00)

        ans_l2 = math_tex(r"y^* = -\frac{8}{3}\cos 2x", font_size=50, color=GREEN_ANS).move_to(LEFT * 2.55 + DOWN * 2.15)
        ans_box = make_highlight_box(ans_l2, color=GREEN_ANS, buff=0.18, stroke_width=2.2, fill_opacity=0.15)

        # Tip card for complex H(s_0)
        tip_txt = zh_text("小贴士：本题 H(2i) 恰好是实数；\n若算出 a + bi，先展开再取实/虚部（例 3 演示）", font_size=18, color=GOLD_CORE, font=ZH_SANS_FONT, line_spacing=1.35)
        tip_panel = make_rule_panel(width=5.45, height=1.08, accent_color=GOLD_CORE, fill_color=GOLD_TINT, fill_opacity=0.55)
        tip_panel.move_to(RIGHT * 3.15 + DOWN * 2.15)
        tip_txt.move_to(tip_panel.get_center() + RIGHT * 0.14)
        tip_panel.set_z_index(1)
        tip_txt.set_z_index(3)

        # s09_1
        self.wait_cue("s09_1")
        self.play_timed(Write(sub_eq[0]), run_time=1.05, rate_func=ease_write)

        # s09_2
        self.wait_cue("s09_2")
        self.play_timed(FadeIn(i2_box, shift=UP * 0.08), FadeIn(i2_tag), run_time=0.60)
        self.play_timed(Write(sub_eq[1:]), run_time=1.35, rate_func=ease_write)

        # s09_3
        self.wait_cue("s09_3")
        self.play_timed(Write(ans_l1[0]), run_time=1.25, rate_func=ease_write)

        # s09_4
        self.wait_cue("s09_4")
        self.play_timed(Write(ans_l1[1:]), run_time=1.15, rate_func=ease_write)

        # s09_5
        self.wait_cue("s09_5")
        self.play_timed(Write(ans_l2), Create(ans_box), run_time=1.10, rate_func=ease_write)

        # s09_6
        self.wait_cue("s09_6")
        self.play_timed(FadeIn(tip_panel, shift=LEFT * 0.12), FadeIn(tip_txt), run_time=0.80)

        self.finish_scene(fade_time=0.45)


class S10_Practice1(BaseSyncedScene):
    """[练一练 1] y'' - 2y' = e^x cos 2x."""

    SCENE_ID = "S10"

    def construct(self) -> None:
        nav = make_nav_bar("情况一", "随堂练习", accent=GOLD_CORE, step_index=2, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=9.8, height=4.0, stroke_color=BLUE_SYS).move_to(UP * 0.12)
        tag = make_section_tag("练一练 1", color=GOLD_CORE)
        prompt = zh_text("求下列微分方程的特解", font_size=28, color=INK_PRIMARY, font=ZH_FONT)
        hdr = VGroup(tag, prompt).arrange(RIGHT, buff=0.26).move_to(UP * 1.18)

        eq = math_tex(r"y'' - 2y'", r"=", r"e^{x}\cos 2x", font_size=56, color=INK_PRIMARY).move_to(DOWN * 0.08)
        eq[0].set_color(BLUE_SYS)
        eq[2].set_color(RED_POLE)

        foot = zh_text("提示：s₀ = 1 + 2i，计算时留意展开 (1 + 2i)²  ·  答案见视频末尾", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT).move_to(DOWN * 1.32)
        card.set_z_index(1)
        VGroup(hdr, eq, foot).set_z_index(3)

        self.wait_cue("s10_1")
        self.play_timed(FadeIn(card), FadeIn(hdr, shift=UP * 0.12), run_time=0.65)
        self.play_timed(Write(eq), run_time=1.65, rate_func=ease_write)
        self.play_timed(FadeIn(foot, shift=UP * 0.08), run_time=0.55)

        self.finish_scene(fade_time=0.50)
