"""Epilogue scenes for P3: S10 (Practice), S11 (Summary table), S12 (P4 teaser), S13-S14 (Narrated practice walkthrough)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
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
    ease_write,
)
from shared.components import (
    make_nav_bar,
    make_section_tag,
    make_minimal_card,
    make_highlight_box,
    make_marker_wash,
    make_thin_progress_bar,
    make_step_pill_strip,
    gentle_underline,
)
from shared.sync_scene import BaseSyncedScene
from helpers import (
    make_derivative_ladder,
    make_coeff_row,
    make_term_pair_chip,
    make_small_tip_pill,
    make_stop_badge,
)


class S10_Practice(BaseSyncedScene):
    """[练一练] y'' - y = x^2 + 1 with 3.0s pause bar."""

    SCENE_ID = "S10"

    def construct(self) -> None:
        nav = make_nav_bar("随堂练习", "自己动笔试一试", accent=GOLD_CORE)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=10.2, height=4.00, stroke_color=GOLD_CORE).move_to(UP * 0.16)
        tag = make_section_tag("练一练", color=GOLD_CORE)
        prompt = zh_text("求下列微分方程的特解", font_size=28, color=INK_PRIMARY, font=ZH_FONT)
        hdr = VGroup(tag, prompt).arrange(RIGHT, buff=0.26).move_to(UP * 1.24)

        eq = math_tex(r"y'' - y", r"=", r"x^2 + 1", font_size=56, color=INK_PRIMARY).move_to(UP * 0.04)
        eq[0].set_color(BLUE_SYS)
        eq[2].set_color(RED_POLE)

        hint = zh_text("提示：纯多项式 → 令 s₀ = 0；详细讲解放在视频最后", font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(DOWN * 1.10)

        track, active = make_thin_progress_bar(width=5.4, color=GOLD_CORE)
        bar_grp = VGroup(track, active).move_to(DOWN * 1.88)
        bar_lbl = zh_text("可暂停手算", font_size=17, color=GRAY_MUTE, font=ZH_SANS_FONT).next_to(bar_grp, DOWN, buff=0.14)

        card.set_z_index(1)
        VGroup(hdr, eq, hint, bar_grp, bar_lbl).set_z_index(3)

        self.wait_cue("s10_1")
        self.play_timed(FadeIn(card), FadeIn(hdr, shift=UP * 0.10), Write(eq), run_time=1.40, rate_func=ease_write)

        self.wait_cue("s10_2")
        self.play_timed(FadeIn(hint, shift=UP * 0.08), FadeIn(track), FadeIn(active), FadeIn(bar_lbl), run_time=0.65)
        self.play_timed(
            active.animate.put_start_and_end_on(track.get_left(), track.get_left() + RIGHT * 0.02),
            run_time=2.85,
            raw=True,
        )

        self.finish_scene(fade_time=0.45)


class S11_Summary(BaseSyncedScene):
    """Unified 4-row cheat sheet covering P1 + P2 + P3."""

    SCENE_ID = "S11"

    def construct(self) -> None:
        nav = make_nav_bar("总结", "三期方法总览（一页通关）", accent=GREEN_ANS)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=12.45, height=4.68, stroke_color=GREEN_ANS).move_to(UP * 0.10)
        card.set_z_index(1)

        h_rhs = zh_text("方程右边", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([-4.35, 1.98, 0])
        h_ok = zh_text("H(s₀) 存在时", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([-0.10, 1.98, 0])
        h_pole = zh_text("极点 / 补充说明", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM").move_to([4.15, 1.98, 0])
        hdr = VGroup(h_rhs, h_ok, h_pole)
        hline = Line(LEFT * 5.85, RIGHT * 5.85, stroke_width=1.4, color=BG_BORDER).move_to(UP * 1.62)
        hdr.set_z_index(3)
        hline.set_z_index(2)

        def build_row(y: float, rhs_tex: str, ok_tex: str, note_txt: str, accent: str, tint: str, ok_fs: int = 27) -> VGroup:
            c1 = math_tex(rhs_tex, font_size=25, color=INK_PRIMARY).move_to([-4.35, y, 0])
            c2 = math_tex(ok_tex, font_size=ok_fs, color=accent).move_to([-0.10, y, 0])
            w2 = make_marker_wash(c2, color=tint, buff_x=0.12, buff_y=0.07)
            c3 = zh_text(note_txt, font_size=19, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to([4.15, y, 0])
            w2.set_z_index(2)
            VGroup(c1, c2, c3).set_z_index(3)
            return VGroup(c1, w2, c2, c3)

        r1 = build_row(1.08, r"e^{s_0 x}", r"H(s_0)\,e^{s_0 x}", "遮 · 代 · 乘 xᵐ/m!", INK_PRIMARY, GOLD_TINT)
        r2 = build_row(0.14, r"e^{kx}\cos\beta x", r"\operatorname{Re}\!\left[H(s_0)\,e^{s_0 x}\right]", "在 Re 内 遮·代·乘 xᵐ/m!", BLUE_SYS, BLUE_TINT)
        r3 = build_row(-0.80, r"e^{kx}\sin\beta x", r"\operatorname{Im}\!\left[H(s_0)\,e^{s_0 x}\right]", "在 Im 内 遮·代·乘 xᵐ/m!", RED_POLE, RED_TINT)
        r4 = build_row(-1.76, r"P_n(x)\,e^{s_0 x}", r"e^{s_0 x}\sum \frac{H^{(k)}(s_0)}{k!}P_n^{(k)}(x)", "求导变 0 即停（仅讲非极点）", GREEN_ANS, GREEN_TINT, ok_fs=22)

        div1 = Line(LEFT * 5.85, RIGHT * 5.85, stroke_width=0.9, color=BG_BORDER).move_to(UP * 0.61)
        div2 = Line(LEFT * 5.85, RIGHT * 5.85, stroke_width=0.9, color=BG_BORDER).move_to(DOWN * 0.33)
        div3 = Line(LEFT * 5.85, RIGHT * 5.85, stroke_width=0.9, color=BG_BORDER).move_to(DOWN * 1.27)
        VGroup(div1, div2, div3).set_z_index(2)

        foot = make_small_tip_pill(
            "纯多项式令 s₀ = 0  ·  纯一次式推荐直接用待定系数法",
            color=GREEN_ANS,
            tint=GREEN_TINT,
            font_size=19,
        ).move_to(DOWN * 2.52)
        foot.set_z_index(3)

        # s11_1
        self.wait_cue("s11_1")
        self.play_timed(FadeIn(card), FadeIn(hdr), Create(hline), FadeIn(div1), FadeIn(div2), FadeIn(div3), run_time=0.75)

        # s11_2
        self.wait_cue("s11_2")
        self.play_timed(FadeIn(r1, shift=UP * 0.06), run_time=0.65)

        # s11_3
        self.wait_cue("s11_3")
        self.play_timed(FadeIn(r2, shift=UP * 0.06), FadeIn(r3, shift=UP * 0.06), run_time=0.85)

        # s11_4
        self.wait_cue("s11_4")
        self.play_timed(FadeIn(r4, shift=UP * 0.06), run_time=0.85)
        self.play_timed(Indicate(r4[2], color=GREEN_ANS, scale_factor=1.05), run_time=0.45)

        # s11_5
        self.wait_cue("s11_5")
        self.play_timed(FadeIn(foot, shift=UP * 0.08), run_time=0.60)

        self.finish_scene(fade_time=0.48)


class S12_Teaser(BaseSyncedScene):
    """Serene warm-cream teaser for P4 (polynomial × trigonometric mixed excitation)."""

    SCENE_ID = "S12"

    def construct(self) -> None:
        title = zh_text("下集预告  ·  P4", font_size=34, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(UP * 1.25)
        ul = gentle_underline(title, color=GOLD_CORE, stroke_width=2.0, buff=0.16, extra=0.35)

        subtitle = zh_text("多项式与三角函数混合激励", font_size=48, color=INK_PRIMARY, font=ZH_FONT).move_to(UP * 0.16)

        ex_row = VGroup(
            math_tex(r"x\sin 2x", font_size=42, color=BLUE_SYS),
            zh_text("·", font_size=40, color=GRAY_MUTE, font=ZH_SANS_FONT),
            math_tex(r"x^2\cos x", font_size=42, color=RED_POLE),
            zh_text("·", font_size=40, color=GRAY_MUTE, font=ZH_SANS_FONT),
            math_tex(r"xe^{x}\sin x", font_size=42, color=GOLD_CORE),
        ).arrange(RIGHT, buff=0.38).move_to(DOWN * 0.92)

        foot = zh_text("紧接着是练习题完整讲解  ·  马上开始！", font_size=22, color=GRAY_SUB, font=ZH_FONT).move_to(DOWN * 2.04)
        corner = zh_text("AGPL-3.0 完全开源 · 下集见", font_size=16, color=GRAY_MUTE, font=ZH_SANS_FONT).move_to(UP * 3.35 + RIGHT * 4.90)

        self.wait_cue("s12_1")
        self.play_timed(FadeIn(title, shift=UP * 0.12), Create(ul), run_time=0.65)
        self.play_timed(FadeIn(subtitle, shift=UP * 0.12), run_time=0.70)
        self.play_timed(Write(ex_row), run_time=1.15, rate_func=ease_write)

        self.wait_cue("s12_2")
        self.play_timed(FadeIn(foot, shift=UP * 0.08), FadeIn(corner), run_time=0.75)

        self.finish_scene(fade_time=0.45)


class S13_PracticeSol1(BaseSyncedScene):
    """Narrated walkthrough part 1: y'' - y = x^2 + 1 -> H(s), Taylor coeffs at s_0=0, derivative ladder."""

    SCENE_ID = "S13"

    def construct(self) -> None:
        nav = make_nav_bar("练习讲解", "练一练 · 求系数与各阶导", accent=BLUE_SYS, step_index=0, total_steps=2)
        self.play_timed(FadeIn(nav), run_time=0.40)

        strip = make_step_pill_strip(["① 系数 & 各阶导", "② 配对化简 & 验算"], active_idx=0).scale(0.88).move_to(UP * 2.34)

        prob_row = math_tex(r"y'' - y", r"=", r"(x^2 + 1)", r"e^{0\cdot x}", r"\;\Longrightarrow\;", r"s_0 = 0", font_size=30).move_to(UP * 1.66)
        prob_row[0].set_color(BLUE_SYS)
        prob_row[2].set_color(GOLD_CORE)
        prob_row[3].set_color(RED_POLE)
        prob_row[5].set_color(RED_POLE)

        # Left column: H(s) and Taylor coefficients at s = 0
        lx = -3.15
        l_card = make_minimal_card(width=6.02, height=4.06, stroke_color=BLUE_SYS).move_to([lx, -0.74, 0])
        l_title = zh_text("左：H(s) = 1/(s²−1) 在 s₀ = 0 的泰勒系数", font_size=18, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM").move_to(l_card.get_top() + DOWN * 0.28)

        c0 = make_coeff_row(r"H(0) = \frac{1}{0-1}", r"-1", color=BLUE_SYS, tint=BLUE_TINT, font_size=22)
        c0[0].stretch_to_fit_height(0.68)
        c1_d = math_tex(r"H'(s) = \frac{-2s}{(s^2 - 1)^2}", font_size=21, color=GRAY_SUB)
        c1 = make_coeff_row(r"H'(0)", r"0", color=GOLD_CORE, tint=GOLD_TINT, font_size=23)
        c1[0].stretch_to_fit_height(0.56)
        c2_d = math_tex(r"H''(s) = \frac{6s^2 + 2}{(s^2 - 1)^3} \;\Rightarrow\; H''(0) = -2", font_size=19, color=GRAY_SUB)
        c2 = make_coeff_row(r"\frac{H''(0)}{2!} = \frac{-2}{2}", r"-1", color=RED_POLE, tint=RED_TINT, font_size=22)
        c2[0].stretch_to_fit_height(0.68)
        l_stack = VGroup(c0, c1_d, c1, c2_d, c2).arrange(DOWN, buff=0.10).move_to([lx, -0.94, 0])
        l_card.set_z_index(1)
        VGroup(l_title, l_stack).set_z_index(3)

        # Right column: Derivative ladder of x^2 + 1
        rx = 3.22
        r_card = make_minimal_card(width=5.65, height=4.06, stroke_color=RED_POLE).move_to([rx, -0.74, 0])
        r_title = zh_text("右：P₂(x) = x² + 1 逐阶求导", font_size=19, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(r_card.get_top() + DOWN * 0.28)

        ladder_rows, ladder_arrows = make_derivative_ladder(
            [
                ("0 阶", r"P_2(x) = x^2 + 1", BLUE_SYS, BLUE_TINT),
                ("1 阶", r"P_2'(x) = 2x", GOLD_CORE, GOLD_TINT),
                ("2 阶", r"P_2''(x) = 2", RED_POLE, RED_TINT),
                ("3 阶", r"P_2'''(x) = 0", GRAY_MUTE, "#EFEAE0"),
            ],
            row_width=4.62,
            row_height=0.56,
            gap=0.22,
        )
        ladder = VGroup(ladder_rows, ladder_arrows).move_to([rx, -0.92, 0])
        stop_b = make_stop_badge("停止！").move_to([ladder_rows[3].get_right()[0] - 0.56, ladder_rows[3].get_y(), 0])
        r_card.set_z_index(1)
        VGroup(r_title, ladder, stop_b).set_z_index(3)

        # s13_1
        self.wait_cue("s13_1")
        self.play_timed(FadeIn(strip), Write(prob_row[0:3]), run_time=0.95, rate_func=ease_write)

        # s13_2
        self.wait_cue("s13_2")
        self.play_timed(Write(prob_row[3:]), run_time=0.80, rate_func=ease_write)

        # s13_3
        self.wait_cue("s13_3")
        self.play_timed(FadeIn(l_card, shift=UP * 0.08), FadeIn(l_title), FadeIn(c0, shift=UP * 0.06), run_time=0.90)

        # s13_4
        self.wait_cue("s13_4")
        self.play_timed(Write(c1_d), FadeIn(c1, shift=UP * 0.06), run_time=0.95, rate_func=ease_write)

        # s13_5
        self.wait_cue("s13_5")
        self.play_timed(Write(c2_d), FadeIn(c2, shift=UP * 0.06), run_time=1.05, rate_func=ease_write)

        # s13_6
        self.wait_cue("s13_6")
        self.play_timed(FadeIn(r_card, shift=UP * 0.08), FadeIn(r_title), FadeIn(ladder_rows[0]), run_time=0.55)
        self.play_timed(Create(ladder_arrows[0]), FadeIn(ladder_rows[1]), run_time=0.45)
        self.play_timed(Create(ladder_arrows[1]), FadeIn(ladder_rows[2]), run_time=0.45)
        self.play_timed(Create(ladder_arrows[2]), FadeIn(ladder_rows[3]), FadeIn(stop_b), run_time=0.50)

        self.finish_scene(fade_time=0.45)


class S14_PracticeSol2(BaseSyncedScene):
    """Narrated walkthrough part 2: combine terms, simplify to -x^2 - 3, verify, and hold."""

    SCENE_ID = "S14"

    def construct(self) -> None:
        nav = make_nav_bar("练习讲解", "练一练 · 配对化简与验算", accent=GREEN_ANS, step_index=1, total_steps=2)
        self.add(nav)

        strip = make_step_pill_strip(["① 系数 & 各阶导", "② 配对化简 & 验算"], active_idx=1).scale(0.88).move_to(UP * 2.34)
        self.play_timed(FadeIn(strip), run_time=0.40)

        e0_note = make_small_tip_pill("因为 s₀ = 0，外面乘的 e⁰ˣ = 1", color=RED_POLE, tint=RED_TINT, font_size=19).move_to(UP * 1.62)

        pair0 = make_term_pair_chip("0 阶", r"(-1)", r"(x^2 + 1)", color=BLUE_SYS, tint=BLUE_TINT, font_size=26)
        pair1 = make_term_pair_chip("1 阶", r"0", r"2x", color=GOLD_CORE, tint=GOLD_TINT, font_size=26)
        pair2 = make_term_pair_chip("2 阶", r"(-1)", r"2", color=RED_POLE, tint=RED_TINT, font_size=26)
        pairs = VGroup(pair0, pair1, pair2).arrange(RIGHT, buff=0.34).move_to(UP * 0.72)

        l1 = math_tex(
            r"y^* =",
            r"(-1)(x^2 + 1)",
            r"+",
            r"0 \cdot 2x",
            r"+",
            r"(-1)\cdot 2",
            font_size=36,
        ).move_to(DOWN * 0.30)
        l1[1].set_color(BLUE_SYS)
        l1[3].set_color(GRAY_MUTE)
        l1[5].set_color(RED_POLE)

        ans = math_tex(r"y^* = -x^2 - 3", font_size=50, color=GREEN_ANS).move_to(DOWN * 1.32)
        ans_box = make_highlight_box(ans, color=GREEN_ANS, buff=0.22, stroke_width=2.4, fill_opacity=0.18)
        ans_box.set_z_index(1)
        ans.set_z_index(3)

        verify_txt = VGroup(
            zh_text("验算：", font_size=20, color=GREEN_ANS, font=ZH_SANS_FONT, weight="MEDIUM"),
            math_tex(
                r"y^{*\prime\prime} - y^* = -2 - (-x^2 - 3) = x^2 + 1\;\;\checkmark",
                font_size=24,
                color=GREEN_ANS,
            ),
        ).arrange(RIGHT, buff=0.08)
        verify_wash = make_marker_wash(verify_txt, color=GREEN_TINT, buff_x=0.20, buff_y=0.09)
        verify_grp = VGroup(verify_wash, verify_txt).move_to(DOWN * 2.28)

        # s14_1
        self.wait_cue("s14_1")
        self.play_timed(FadeIn(e0_note, shift=UP * 0.08), FadeIn(pairs, shift=UP * 0.08), run_time=0.85)

        # s14_2
        self.wait_cue("s14_2")
        self.play_timed(Indicate(pair0[1], color=BLUE_SYS, scale_factor=1.08), Write(l1[0:2]), run_time=0.75)
        self.play_timed(Indicate(pair1[1], color=GOLD_CORE, scale_factor=1.08), Write(l1[2:4]), run_time=0.65)
        self.play_timed(Indicate(pair2[1], color=RED_POLE, scale_factor=1.08), Write(l1[4:]), run_time=0.75)

        # s14_3
        self.wait_cue("s14_3")
        self.play_timed(Write(ans), Create(ans_box), run_time=0.95, rate_func=ease_write)

        # s14_4
        self.wait_cue("s14_4")
        self.play_timed(FadeIn(verify_grp, shift=UP * 0.08), run_time=0.80)

        # s14_5
        self.wait_cue("s14_5")
        self.play_timed(Indicate(ans, color=GREEN_ANS, scale_factor=1.05), run_time=0.50)

        self.finish_scene(fade_time=0.65)
