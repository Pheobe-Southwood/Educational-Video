"""Prologue scenes for P3: S01 (Recap of P1 & P2) and S02 (Polynomial-exp intro & scope)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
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
    ease_write,
)
from shared.components import (
    make_nav_bar,
    make_section_tag,
    make_rule_panel,
    make_minimal_card,
    make_marker_wash,
)
from shared.sync_scene import BaseSyncedScene


class S01_Recap(BaseSyncedScene):
    """Unified 3-row recap table of P1 + P2 (with corrected x^m/m! and Im[...])."""

    SCENE_ID = "S01"

    def construct(self) -> None:
        nav = make_nav_bar("序幕", "前两期方法快速回顾", accent=BLUE_SYS)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=12.40, height=4.42, stroke_color=BLUE_SYS).move_to(UP * 0.08)
        card.set_z_index(1)

        h_rhs = zh_text("方程右边", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([-4.05, 1.80, 0])
        h_ok = zh_text("非极点答案", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([0.02, 1.80, 0])
        h_pole = zh_text("若是 m 阶极点", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([4.05, 1.80, 0])
        hdr = VGroup(h_rhs, h_ok, h_pole)
        hline = Line(LEFT * 5.75, RIGHT * 5.75, stroke_width=1.4, color=BG_BORDER).move_to(UP * 1.40)
        hdr.set_z_index(3)
        hline.set_z_index(2)

        def build_row(y: float, rhs_tex: str, ok_tex: str, pole_txt: str, accent: str, tint: str) -> VGroup:
            c1 = math_tex(rhs_tex, font_size=29, color=INK_PRIMARY).move_to([-4.05, y, 0])
            c2 = math_tex(ok_tex, font_size=31, color=accent).move_to([0.02, y, 0])
            w2 = make_marker_wash(c2, color=tint, buff_x=0.14, buff_y=0.08)
            c3 = zh_text(pole_txt, font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to([4.05, y, 0])
            w2.set_z_index(2)
            VGroup(c1, c2, c3).set_z_index(3)
            return VGroup(c1, w2, c2, c3)

        r1 = build_row(0.76, r"e^{s_0 x}", r"H(s_0)\,e^{s_0 x}", "遮 · 代 · 乘 xᵐ/m!", INK_PRIMARY, GOLD_TINT)
        r2 = build_row(-0.40, r"e^{kx}\cos\beta x = \operatorname{Re}[e^{s_0 x}]", r"\operatorname{Re}\!\left[H(s_0)\,e^{s_0 x}\right]", "在 Re 里 遮·代·乘 xᵐ/m!", BLUE_SYS, BLUE_TINT)
        r3 = build_row(-1.56, r"e^{kx}\sin\beta x = \operatorname{Im}[e^{s_0 x}]", r"\operatorname{Im}\!\left[H(s_0)\,e^{s_0 x}\right]", "在 Im 里 遮·代·乘 xᵐ/m!", RED_POLE, RED_TINT)

        div1 = Line(LEFT * 5.75, RIGHT * 5.75, stroke_width=0.9, color=BG_BORDER).move_to(UP * 0.18)
        div2 = Line(LEFT * 5.75, RIGHT * 5.75, stroke_width=0.9, color=BG_BORDER).move_to(DOWN * 0.98)
        VGroup(div1, div2).set_z_index(2)

        sub_tag = zh_text("已掌握：除了多项式以外的常见右端函数！", font_size=21, color=GREEN_ANS, font=ZH_SANS_FONT, weight="MEDIUM").move_to(UP * 2.52)

        # s01_1
        self.wait_cue("s01_1")
        self.play_timed(FadeIn(sub_tag, shift=UP * 0.08), FadeIn(card), run_time=0.80)

        # s01_2
        self.wait_cue("s01_2")
        self.play_timed(FadeIn(hdr), Create(hline), FadeIn(div1), FadeIn(div2), run_time=0.65)

        # s01_3
        self.wait_cue("s01_3")
        self.play_timed(FadeIn(r1, shift=UP * 0.08), run_time=0.90)

        # s01_4
        self.wait_cue("s01_4")
        self.play_timed(FadeIn(r2, shift=UP * 0.08), run_time=0.95)

        # s01_5
        self.wait_cue("s01_5")
        self.play_timed(FadeIn(r3, shift=UP * 0.08), run_time=0.95)
        self.play_timed(Indicate(r3[3], color=RED_POLE, scale_factor=1.05), run_time=0.45)

        self.finish_scene(fade_time=0.48)


class S02_IntroScope(BaseSyncedScene):
    """Introduce P_n(x) e^{s_0 x}, define P_n(x), pure polynomial s_0=0, and non-pole scope."""

    SCENE_ID = "S02"

    def construct(self) -> None:
        nav = make_nav_bar("序幕", "本期主角：多项式与指数混合", accent=GOLD_CORE)
        self.play_timed(FadeIn(nav), run_time=0.40)

        # Hero form card at upper center
        hero_tag = make_section_tag("本期激励", color=RED_POLE).scale(0.92)
        hero_eq = math_tex(r"P_n(x)", r"\,e^{s_0 x}", font_size=56)
        hero_eq[0].set_color(BLUE_SYS)
        hero_eq[1].set_color(RED_POLE)
        hero_row = VGroup(hero_tag, hero_eq).arrange(RIGHT, buff=0.34).move_to(UP * 1.72)
        hero_card = make_minimal_card(width=hero_row.width + 1.05, height=1.22, stroke_color=GOLD_CORE).move_to(hero_row)
        hero_card.set_z_index(1)
        hero_row.set_z_index(3)

        # Left card: Concept definition of P_n(x)
        l_cx = -3.18
        l_card = make_minimal_card(width=5.75, height=2.55, stroke_color=BLUE_SYS).move_to([l_cx, -0.45, 0])
        l_badge = make_section_tag("概念 · Pₙ(x)", color=BLUE_SYS, tint=BLUE_TINT).scale(0.90).move_to([l_cx, 0.36, 0])
        l_def = zh_text("最高次数为 n 次的多项式", font_size=24, color=INK_PRIMARY, font=ZH_FONT, weight="MEDIUM").move_to([l_cx, -0.22, 0])
        l_ex1 = math_tex(r"x^2 + 1 \;\in\; P_2(x)", font_size=28, color=BLUE_SYS).move_to([l_cx, -0.84, 0])
        l_ex2 = math_tex(r"3x^3 + 4x + 1 \;\in\; P_3(x)", font_size=28, color=BLUE_SYS).move_to([l_cx, -1.38, 0])
        l_card.set_z_index(1)
        VGroup(l_badge, l_def, l_ex1, l_ex2).set_z_index(3)

        # Right card: Pure polynomial trick (s_0 = 0)
        r_cx = 3.18
        r_card = make_minimal_card(width=5.75, height=2.55, stroke_color=GREEN_ANS).move_to([r_cx, -0.45, 0])
        r_badge = make_section_tag("纯多项式怎么办？", color=GREEN_ANS, tint=GREEN_TINT).scale(0.90).move_to([r_cx, 0.36, 0])
        r_t1 = zh_text("直接令指数中的 s₀ = 0 即可", font_size=24, color=INK_PRIMARY, font=ZH_FONT, weight="MEDIUM").move_to([r_cx, -0.22, 0])
        r_ex = math_tex(r"x^2 + 1 = (x^2 + 1)\,e^{0\cdot x}", font_size=27, color=GREEN_ANS).move_to([r_cx, -0.86, 0])
        r_ex2 = math_tex(r"s_0 = 0", font_size=30, color=RED_POLE).move_to([r_cx, -1.38, 0])
        r_wash = make_marker_wash(r_ex2, color=RED_TINT, buff_x=0.14, buff_y=0.06)
        r_card.set_z_index(1)
        r_wash.set_z_index(2)
        VGroup(r_badge, r_t1, r_ex, r_ex2).set_z_index(3)

        # Bottom scope notice banner
        scope_panel = make_rule_panel(width=12.10, height=0.82, accent_color=GOLD_CORE, fill_color=GOLD_TINT, fill_opacity=0.60).move_to(DOWN * 2.26)
        scope_txt = zh_text("说明：本期只讲 s₀ 不是 H(s) 极点的情况（考试极常见）· 想看极点情况欢迎评论区留言！", font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(scope_panel.get_center() + RIGHT * 0.08)
        scope_panel.set_z_index(1)
        scope_txt.set_z_index(3)

        # s02_1
        self.wait_cue("s02_1")
        self.play_timed(FadeIn(hero_card, shift=UP * 0.10), FadeIn(hero_row, shift=UP * 0.10), run_time=0.85)

        # s02_2
        self.wait_cue("s02_2")
        self.play_timed(FadeIn(l_card, shift=UP * 0.12), FadeIn(l_badge), FadeIn(l_def), run_time=0.80)

        # s02_3
        self.wait_cue("s02_3")
        self.play_timed(Write(l_ex1), Write(l_ex2), run_time=1.05, rate_func=ease_write)

        # s02_4
        self.wait_cue("s02_4")
        self.play_timed(FadeIn(r_card, shift=UP * 0.12), FadeIn(r_badge), FadeIn(r_t1), Write(r_ex), FadeIn(r_wash), Write(r_ex2), run_time=1.20, rate_func=ease_out_cubic)

        # s02_5
        self.wait_cue("s02_5")
        self.play_timed(FadeIn(scope_panel, shift=UP * 0.10), FadeIn(scope_txt), run_time=0.75)

        # s02_6
        self.wait_cue("s02_6")
        self.play_timed(Indicate(scope_txt, color=GOLD_CORE, scale_factor=1.03), run_time=0.55)

        self.finish_scene(fade_time=0.48)
