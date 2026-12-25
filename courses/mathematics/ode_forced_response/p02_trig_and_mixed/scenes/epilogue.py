"""Epilogue scenes for P2: S14 (Summary table), S15 (P3 teaser), S16 (Euler proof), S17 (Answers)."""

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
    ease_write,
)
from shared.components import (
    make_nav_bar,
    make_section_tag,
    make_minimal_card,
    make_highlight_box,
    make_marker_wash,
    gentle_underline,
)
from shared.sync_scene import BaseSyncedScene


class S14_Summary(BaseSyncedScene):
    """Unified 3-row cheat sheet covering P1 + P2 (exp / cos / sin + pole rules)."""

    SCENE_ID = "S14"

    def construct(self) -> None:
        nav = make_nav_bar("总结", "两期方法总览（一页通关）", accent=GREEN_ANS)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=12.35, height=4.42, stroke_color=GREEN_ANS).move_to(UP * 0.16)
        card.set_z_index(1)

        # Column headers
        h_rhs = zh_text("方程右边", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([-4.05, 1.88, 0])
        h_ok = zh_text("H(s₀) 存在时", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([0.00, 1.88, 0])
        h_pole = zh_text("s₀ 是 m 阶极点时", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([4.05, 1.88, 0])
        hdr = VGroup(h_rhs, h_ok, h_pole)
        hline = Line(LEFT * 5.75, RIGHT * 5.75, stroke_width=1.4, color=BG_BORDER).move_to(UP * 1.48)
        hdr.set_z_index(3)
        hline.set_z_index(2)

        def build_row(y: float, rhs_tex: str, ok_tex: str, pole_pre: str, accent: str, tint: str) -> VGroup:
            c1 = math_tex(rhs_tex, font_size=30, color=INK_PRIMARY).move_to([-4.05, y, 0])
            c2 = math_tex(ok_tex, font_size=32, color=accent).move_to([0.00, y, 0])
            w2 = make_marker_wash(c2, color=tint, buff_x=0.14, buff_y=0.08)
            c3 = zh_text(pole_pre, font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to([4.05, y, 0])
            w2.set_z_index(2)
            VGroup(c1, c2, c3).set_z_index(3)
            return VGroup(c1, w2, c2, c3)

        r1 = build_row(0.84, r"e^{s_0 x}", r"H(s_0)\,e^{s_0 x}", "遮 · 代 · 乘 xᵐ/m!", INK_PRIMARY, GOLD_TINT)
        r2 = build_row(-0.32, r"e^{kx}\cos\beta x = \operatorname{Re}[e^{s_0 x}]", r"\operatorname{Re}\!\left[H(s_0)\,e^{s_0 x}\right]", "在 Re 内 遮·代·乘 xᵐ/m!", BLUE_SYS, BLUE_TINT)
        r3 = build_row(-1.48, r"e^{kx}\sin\beta x = \operatorname{Im}[e^{s_0 x}]", r"\operatorname{Im}\!\left[H(s_0)\,e^{s_0 x}\right]", "在 Im 内 遮·代·乘 xᵐ/m!", RED_POLE, RED_TINT)

        div1 = Line(LEFT * 5.75, RIGHT * 5.75, stroke_width=0.9, color=BG_BORDER).move_to(UP * 0.26)
        div2 = Line(LEFT * 5.75, RIGHT * 5.75, stroke_width=0.9, color=BG_BORDER).move_to(DOWN * 0.90)
        VGroup(div1, div2).set_z_index(2)

        foot = zh_text("其中 s₀ = k + βi（纯三角令 k = 0）；实数系数可直接提到 Re / Im 外面", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT).move_to(DOWN * 2.52)

        # s14_1
        self.wait_cue("s14_1")
        self.play_timed(FadeIn(card), FadeIn(hdr), Create(hline), FadeIn(div1), FadeIn(div2), run_time=0.80)

        # s14_2
        self.wait_cue("s14_2")
        self.play_timed(FadeIn(r1, shift=UP * 0.08), run_time=0.90)

        # s14_3
        self.wait_cue("s14_3")
        self.play_timed(FadeIn(r2, shift=UP * 0.08), run_time=0.95)

        # s14_4
        self.wait_cue("s14_4")
        self.play_timed(FadeIn(r3, shift=UP * 0.08), run_time=0.95)

        # s14_5
        self.wait_cue("s14_5")
        self.play_timed(FadeIn(foot, shift=UP * 0.08), run_time=0.55)
        self.play_timed(Indicate(foot, color=GREEN_ANS, scale_factor=1.04), run_time=0.45)

        self.finish_scene(fade_time=0.50)


class S15_Teaser(BaseSyncedScene):
    """Serene warm-cream teaser for P3 (polynomials and mixed polynomial-exponential terms)."""

    SCENE_ID = "S15"

    def construct(self) -> None:
        title = zh_text("下集预告  ·  P3", font_size=34, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(UP * 1.25)
        ul = gentle_underline(title, color=GOLD_CORE, stroke_width=2.0, buff=0.16, extra=0.35)

        subtitle = zh_text("多项式与混合激励", font_size=50, color=INK_PRIMARY, font=ZH_FONT).move_to(UP * 0.18)

        ex_row = VGroup(
            math_tex(r"x^2 + 1", font_size=44, color=BLUE_SYS),
            zh_text("·", font_size=40, color=GRAY_MUTE, font=ZH_SANS_FONT),
            math_tex(r"x^2 e^{x}", font_size=44, color=RED_POLE),
            zh_text("·", font_size=40, color=GRAY_MUTE, font=ZH_SANS_FONT),
            math_tex(r"x\sin 2x", font_size=44, color=GOLD_CORE),
        ).arrange(RIGHT, buff=0.38).move_to(DOWN * 0.92)

        foot = zh_text("紧接着附上欧拉推论证明与两题参考答案  ·  感谢观看", font_size=22, color=GRAY_SUB, font=ZH_FONT).move_to(DOWN * 2.08)
        corner = zh_text("AGPL-3.0 完全开源 · 下集见", font_size=16, color=GRAY_MUTE, font=ZH_SANS_FONT).move_to(UP * 3.35 + RIGHT * 4.90)

        self.wait_cue("s15_1")
        self.play_timed(FadeIn(title, shift=UP * 0.12), Create(ul), run_time=0.70)
        self.play_timed(FadeIn(subtitle, shift=UP * 0.12), run_time=0.75)
        self.play_timed(Write(ex_row[0]), FadeIn(ex_row[1]), Write(ex_row[2]), run_time=1.15, rate_func=ease_write)

        self.wait_cue("s15_2")
        self.play_timed(FadeIn(ex_row[3]), Write(ex_row[4]), FadeIn(foot, shift=UP * 0.08), FadeIn(corner), run_time=0.90)

        self.finish_scene(fade_time=0.55)


class S16_EulerProof(BaseSyncedScene):
    """Clean silent proof card for the two derived Euler formulas."""

    SCENE_ID = "S16"

    def construct(self) -> None:
        header = zh_text("附录 · 欧拉常用推论证明", font_size=30, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to(UP * 2.75)

        card = make_minimal_card(width=11.6, height=4.55, stroke_color=GOLD_CORE).move_to(DOWN * 0.08)
        card.set_z_index(1)

        l1 = math_tex(
            r"e^{(k+\beta i)x} = e^{kx}\cdot e^{i\beta x}",
            r"= e^{kx}(\cos\beta x + i\sin\beta x)",
            font_size=38,
            color=INK_PRIMARY,
        ).move_to(UP * 1.15)
        l2 = math_tex(
            r"= ",
            r"e^{kx}\cos\beta x",
            r" + i\,",
            r"e^{kx}\sin\beta x",
            font_size=42,
        ).move_to(DOWN * 0.05)
        l2[0].set_color(INK_PRIMARY)
        l2[1].set_color(BLUE_SYS)
        l2[2].set_color(INK_PRIMARY)
        l2[3].set_color(RED_POLE)

        w_re = make_marker_wash(l2[1], color=BLUE_TINT, buff_x=0.12, buff_y=0.08)
        w_im = make_marker_wash(l2[3], color=RED_TINT, buff_x=0.12, buff_y=0.08)
        re_cap = zh_text("实部（Re）", font_size=20, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM").next_to(w_re, DOWN, buff=0.14)
        im_cap = zh_text("虚部（Im）", font_size=20, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM").next_to(w_im, DOWN, buff=0.14)

        res1 = math_tex(r"\operatorname{Re}\!\left[e^{(k+\beta i)x}\right] = e^{kx}\cos\beta x", font_size=32, color=BLUE_SYS)
        res2 = math_tex(r"\operatorname{Im}\!\left[e^{(k+\beta i)x}\right] = e^{kx}\sin\beta x", font_size=32, color=RED_POLE)
        res_row = VGroup(res1, res2).arrange(RIGHT, buff=0.85).move_to(DOWN * 1.62)
        res_box = make_highlight_box(res_row, color=GOLD_CORE, buff=0.22, stroke_width=1.8, fill_opacity=0.14)

        w_re.set_z_index(2)
        w_im.set_z_index(2)
        res_box.set_z_index(2)
        VGroup(l1, l2, re_cap, im_cap, res_row).set_z_index(3)

        self.play_timed(FadeIn(header), FadeIn(card), run_time=0.60)
        self.play_timed(Write(l1), run_time=1.05, rate_func=ease_write)
        self.play_timed(Write(l2), FadeIn(w_re), FadeIn(w_im), FadeIn(re_cap, shift=UP * 0.08), FadeIn(im_cap, shift=UP * 0.08), run_time=1.05, rate_func=ease_write)
        self.play_timed(Write(res_row), Create(res_box), run_time=1.00, rate_func=ease_write)

        self.finish_scene(fade_time=0.90)


class S17_Answers(BaseSyncedScene):
    """Symmetric dual-column ivory answer cards for both P2 practice exercises."""

    SCENE_ID = "S17"

    def construct(self) -> None:
        header = zh_text("随堂练习 · 参考答案", font_size=30, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to(UP * 2.95)

        l_cx = -3.40
        l_card = make_minimal_card(width=6.00, height=5.15, stroke_color=BLUE_SYS).move_to([l_cx, -0.05, 0])
        l_tag = make_section_tag("练一练 1 · 参考答案", color=BLUE_SYS).move_to([l_cx, 2.02, 0])
        l_eq = math_tex(r"y'' - 2y' = e^{x}\cos 2x", font_size=32, color=INK_PRIMARY).move_to([l_cx, 1.30, 0])
        l_hs = math_tex(r"H(s) = \frac{1}{s^2 - 2s} = \frac{1}{s(s-2)}", font_size=26, color=BLUE_SYS).move_to([l_cx, 0.52, 0])
        l_sub = math_tex(r"s_0 = 1 + 2i \;\implies\; H(1+2i) = \frac{1}{(1+2i)(-1+2i)}", font_size=21, color=RED_POLE).move_to([l_cx, -0.22, 0])
        l_sub2 = math_tex(r"= \frac{1}{-1 - 4} = -\frac{1}{5}", font_size=25, color=GOLD_CORE).move_to([l_cx, -0.82, 0])
        l_ans = math_tex(r"y^* = -\frac{1}{5}e^{x}\cos 2x", font_size=36, color=GREEN_ANS).move_to([l_cx, -1.98, 0])
        l_box = make_highlight_box(l_ans, color=GREEN_ANS, buff=0.14, stroke_width=2.0, fill_opacity=0.15)
        l_card.set_z_index(1)
        l_box.set_z_index(2)
        VGroup(l_tag, l_eq, l_hs, l_sub, l_sub2, l_ans).set_z_index(3)

        r_cx = 3.40
        r_card = make_minimal_card(width=6.00, height=5.15, stroke_color=RED_POLE).move_to([r_cx, -0.05, 0])
        r_tag = make_section_tag("练一练 2 · 参考答案", color=RED_POLE).move_to([r_cx, 2.02, 0])
        r_eq = math_tex(r"y'' - 2y' + 5y = 4e^{x}\sin 2x", font_size=30, color=INK_PRIMARY).move_to([r_cx, 1.30, 0])
        r_hs = math_tex(r"H(s) = \frac{1}{(s-1)^2+4} = \frac{1}{(s-s_0)(s-\bar{s}_0)}", font_size=23, color=BLUE_SYS).move_to([r_cx, 0.52, 0])
        r_pole = zh_text("s₀ = 1+2i 为一阶极点；遮代得 1/(4i) = −i/4", font_size=18, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to([r_cx, -0.22, 0])
        r_step = math_tex(r"\operatorname{Im}\!\left[-ixe^{x}(\cos 2x + i\sin 2x)\right]", font_size=23, color=GRAY_SUB).move_to([r_cx, -0.82, 0])
        r_ans = math_tex(r"y^* = -xe^{x}\cos 2x", font_size=36, color=GREEN_ANS).move_to([r_cx, -1.98, 0])
        r_box = make_highlight_box(r_ans, color=GREEN_ANS, buff=0.14, stroke_width=2.0, fill_opacity=0.15)
        r_card.set_z_index(1)
        r_box.set_z_index(2)
        VGroup(r_tag, r_eq, r_hs, r_pole, r_step, r_ans).set_z_index(3)

        self.play_timed(FadeIn(header), FadeIn(l_card), FadeIn(r_card), run_time=0.60)
        self.play_timed(FadeIn(l_tag, shift=UP * 0.08), FadeIn(r_tag, shift=UP * 0.08), run_time=0.45)

        self.play_timed(Write(l_eq), run_time=0.60, rate_func=ease_write)
        self.play_timed(Write(l_hs), run_time=0.70, rate_func=ease_write)
        self.play_timed(Write(l_sub), Write(l_sub2), run_time=0.80, rate_func=ease_write)
        self.play_timed(Write(l_ans), Create(l_box), run_time=0.75, rate_func=ease_write)

        self.play_timed(Write(r_eq), run_time=0.60, rate_func=ease_write)
        self.play_timed(Write(r_hs), FadeIn(r_pole, shift=UP * 0.08), run_time=0.75, rate_func=ease_write)
        self.play_timed(Write(r_step), run_time=0.70, rate_func=ease_write)
        self.play_timed(Write(r_ans), Create(r_box), run_time=0.75, rate_func=ease_write)

        self.finish_scene(fade_time=1.30)
