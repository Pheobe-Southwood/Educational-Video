"""Case 2 scenes for P2: S11 (Complex pole & s-plane), S12 (Ex3 cover-sub-mul inside Im), S13 (Practice 2)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    Arrow,
    RoundedRectangle,
    Write,
    FadeIn,
    FadeOut,
    Create,
    Indicate,
    Transform,
    UP,
    DOWN,
    LEFT,
    RIGHT,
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
    make_frosted_mask,
    make_step_pill_strip,
)
from shared.sync_scene import BaseSyncedScene
from helpers import make_s_plane_pole_plot


class S11_PoleComplex(BaseSyncedScene):
    """[例 3] y'' + y = 2sin x: complex pole s_0 = i, complex-domain factoring, and s-plane pole plot."""

    SCENE_ID = "S11"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "当 H(s₀) 不存在（复数极点）", accent=RED_POLE, step_index=0, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        # Top rule strip
        rule_txt = zh_text("口诀不变：在 Re[ ] 或 Im[ ] 里面，照样  遮 · 代 · 乘 xᵐ/m!", font_size=22, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM")
        rule_box = RoundedRectangle(
            width=rule_txt.width + 0.56, height=0.58, corner_radius=0.11,
            fill_color=GOLD_TINT, fill_opacity=0.90, stroke_color=GOLD_CORE, stroke_width=1.4,
        ).move_to(UP * 2.34)
        rule_txt.move_to(rule_box)

        # Left column: Ex 3 setup & complex factoring
        lx = -2.85
        tag = make_section_tag("例 3", color=RED_POLE)
        eq = math_tex(r"y'' + y", r"=", r"2\sin x", font_size=48)
        eq[0].set_color(BLUE_SYS)
        eq[1].set_color(INK_PRIMARY)
        eq[2].set_color(RED_POLE)
        prob_row = VGroup(tag, eq).arrange(RIGHT, buff=0.22).move_to([lx, 1.38, 0])

        s0_row = math_tex(r"2\sin x = \operatorname{Im}\!\left[2e^{ix}\right] \;\Longrightarrow\; s_0 = i", font_size=31, color=RED_POLE)
        s0_row.move_to([lx, 0.52, 0])

        hs_plain = math_tex(r"H(s) = \frac{1}{s^2 + 1}", font_size=42, color=BLUE_SYS).move_to([lx, -0.46, 0])
        conflict = math_tex(r"i^2 + 1 = -1 + 1 = 0", font_size=30, color=RED_POLE).move_to([lx, -1.42, 0])
        c_wash = make_marker_wash(conflict, color=RED_TINT, buff_x=0.14, buff_y=0.08)

        hs_factored = math_tex(
            r"H(s) = \frac{1}{(s - i)(s + i)}",
            font_size=40,
        ).move_to([lx, -0.46, 0])
        hs_factored.set_color(BLUE_SYS)
        pole_badge_txt = zh_text("s₀ = i 是一阶极点（m = 1）", font_size=21, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
        pole_badge_box = RoundedRectangle(
            width=pole_badge_txt.width + 0.44, height=0.52, corner_radius=0.10,
            fill_color=RED_TINT, fill_opacity=0.92, stroke_color=RED_POLE, stroke_width=1.4,
        ).move_to([lx, -2.18, 0])
        pole_badge_txt.move_to(pole_badge_box)

        # Right column: s-plane pole plot
        plot_card = make_minimal_card(width=4.95, height=4.22, stroke_color=RED_POLE).move_to(RIGHT * 3.85 + DOWN * 0.28)
        plot_title = zh_text("复平面 s 域极点图", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
        plot_title.move_to(plot_card.get_top() + DOWN * 0.34)
        splot = make_s_plane_pole_plot(
            poles=[
                (0.0, 1.0, r"s_0 = i", RED_POLE, True),
                (0.0, -1.0, r"-i", BLUE_SYS, False),
            ],
            x_range=(-1.5, 1.5, 1.0),
            y_range=(-1.6, 1.6, 1.0),
            width=3.45,
            height=2.90,
        ).move_to(plot_card.get_center() + DOWN * 0.14 + LEFT * 0.08)
        plot_card.set_z_index(1)
        plot_title.set_z_index(3)
        splot.set_z_index(3)

        # s11_1
        self.wait_cue("s11_1")
        self.play_timed(FadeIn(prob_row, shift=UP * 0.10), run_time=0.70)

        # s11_2
        self.wait_cue("s11_2")
        self.play_timed(FadeIn(rule_box, shift=UP * 0.08), FadeIn(rule_txt), run_time=0.80)

        # s11_3
        self.wait_cue("s11_3")
        self.play_timed(Write(s0_row), Write(hs_plain), run_time=1.35, rate_func=ease_write)

        # s11_4
        self.wait_cue("s11_4")
        self.play_timed(FadeIn(c_wash), Write(conflict), run_time=0.65)
        self.play_timed(Indicate(conflict, color=RED_POLE, scale_factor=1.06), run_time=0.45)

        # s11_5: factor over C + draw s-plane poles
        self.wait_cue("s11_5")
        self.play_timed(Transform(hs_plain, hs_factored), run_time=0.95)
        self.play_timed(FadeIn(plot_card, shift=LEFT * 0.14), FadeIn(plot_title), Create(splot), run_time=1.20, rate_func=ease_out_cubic)
        self.play_timed(FadeIn(pole_badge_box, shift=UP * 0.08), FadeIn(pole_badge_txt), run_time=0.65)

        self.finish_scene(fade_time=0.45)


class S12_Ex3CoverSubMul(BaseSyncedScene):
    """[例 3] Full step-by-step cover-substitute-multiply strictly inside Im[...]."""

    SCENE_ID = "S12"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "例 3 · 在 Im[ ] 内遮代乘", accent=GOLD_CORE, step_index=1, total_steps=3)
        self.add(nav)

        ref_eq = math_tex(r"y'' + y =", r"2\sin x", font_size=26)
        ref_eq[0].set_color(GRAY_SUB)
        ref_eq[1].set_color(RED_POLE)
        ref_eq.move_to(LEFT * 4.75 + UP * 2.52)
        self.add(ref_eq)

        strip_init = make_step_pill_strip(["① 遮", "② 代", "③ 乘 xᵐ / m!"], active_idx=-1).scale(0.92).move_to(UP * 2.28)
        strip0 = make_step_pill_strip(["① 遮", "② 代", "③ 乘 xᵐ / m!"], active_idx=0).scale(0.92).move_to(UP * 2.28)
        strip1 = make_step_pill_strip(["① 遮", "② 代", "③ 乘 xᵐ / m!"], active_idx=1).scale(0.92).move_to(UP * 2.28)
        strip2 = make_step_pill_strip(["① 遮", "② 代", "③ 乘 xᵐ / m!"], active_idx=2).scale(0.92).move_to(UP * 2.28)

        # Prominent Im[ ... ] outer bracket container (left side for cover/sub)
        im_panel = make_minimal_card(width=6.05, height=2.55, stroke_color=GOLD_CORE).move_to(LEFT * 3.05 + UP * 0.62)
        im_open = math_tex(r"\operatorname{Im}\!\Big[", font_size=44, color=GOLD_CORE)
        im_close = math_tex(r"\Big]", font_size=44, color=GOLD_CORE)
        f_num = math_tex(r"1", font_size=38, color=INK_PRIMARY)
        f_bar = Line(LEFT * 1.45, RIGHT * 1.45, stroke_width=2.3, color=INK_PRIMARY)
        f_pole = math_tex(r"(s-i)", font_size=36, color=RED_POLE)
        f_keep = math_tex(r"(s+i)", font_size=36, color=BLUE_SYS)
        f_den = VGroup(f_pole, f_keep).arrange(RIGHT, buff=0.22).move_to(DOWN * 0.42)
        f_bar.move_to(UP * 0.02)
        f_num.move_to(UP * 0.42)
        frac = VGroup(f_num, f_bar, f_den)
        rhs_tag = math_tex(r"\cdot\,2e^{ix}", font_size=36, color=RED_POLE)
        inside = VGroup(im_open, frac, rhs_tag, im_close).arrange(RIGHT, buff=0.16).move_to(im_panel.get_center())
        im_panel.set_z_index(1)
        inside.set_z_index(3)

        mask = make_frosted_mask(f_pole, buff_x=0.09, buff_y=0.05)

        # Right side: Step ② substitution & rationalizing 1/(2i) = -i/2
        sub_card = make_minimal_card(width=5.45, height=2.55, stroke_color=BLUE_SYS).move_to(RIGHT * 3.45 + UP * 0.62)
        sub_title = zh_text("② 代入剩余部分（s = i）", font_size=20, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        sub_title.move_to(sub_card.get_top() + DOWN * 0.32)
        sub_l1 = math_tex(r"\left.\frac{1}{s+i}\right|_{s=i} = \frac{1}{2i}", font_size=33, color=BLUE_SYS).move_to(RIGHT * 3.45 + UP * 0.72)
        sub_l2 = math_tex(r"= \frac{-i}{2i(-i)} = -\frac{i}{2}", font_size=32, color=GOLD_CORE).move_to(RIGHT * 3.45 + DOWN * 0.16)
        sub_card.set_z_index(1)
        VGroup(sub_title, sub_l1, sub_l2).set_z_index(3)

        # Bottom derivation area: Step ③ multiply & expand Euler & extract Im
        m_l1 = math_tex(
            r"y^* = \operatorname{Im}\!\left[\left(-\frac{i}{2}\right)\cdot x \cdot 2e^{ix}\right]",
            r"=",
            r"\operatorname{Im}\!\left[-ix(\cos x + i\sin x)\right]",
            font_size=34,
            color=INK_PRIMARY,
        ).move_to(DOWN * 1.15)

        m_l2_pre = math_tex(r"=", font_size=38, color=INK_PRIMARY)
        m_l2_im = math_tex(r"\operatorname{Im}\!\Big[", font_size=38, color=GOLD_CORE)
        m_l2_re_term = math_tex(r"x\sin x", font_size=38, color=GRAY_MUTE)
        m_l2_minus = math_tex(r"- i\,", font_size=38, color=INK_PRIMARY)
        m_l2_im_term = math_tex(r"x\cos x", font_size=38, color=GREEN_ANS)
        m_l2_end = math_tex(r"\Big]", font_size=38, color=GOLD_CORE)
        m_l2_eq2 = math_tex(r"=", font_size=38, color=INK_PRIMARY)
        m_l2_ans = math_tex(r"-x\cos x", font_size=44, color=GREEN_ANS)
        m_l2 = VGroup(
            m_l2_pre, m_l2_im, m_l2_re_term, m_l2_minus, m_l2_im_term, m_l2_end, m_l2_eq2, m_l2_ans
        ).arrange(RIGHT, buff=0.14).move_to(DOWN * 2.18)

        im_term_wash = make_marker_wash(m_l2_im_term, color=GREEN_TINT, buff_x=0.08, buff_y=0.06)
        ans_box = make_highlight_box(m_l2_ans, color=GREEN_ANS, buff=0.16, stroke_width=2.2, fill_opacity=0.15)

        # s12_1
        self.wait_cue("s12_1")
        self.play_timed(FadeIn(strip_init, shift=UP * 0.10), FadeIn(im_panel), FadeIn(inside), run_time=0.90)

        # s12_2: Cover (s-i)
        self.wait_cue("s12_2")
        self.play_timed(Transform(strip_init, strip0), f_pole.animate.set_opacity(0.18), FadeIn(mask, shift=DOWN * 0.15), run_time=0.90)

        # s12_3: Substitute s=i into 1/(s+i)
        self.wait_cue("s12_3")
        f_keep_wash = make_marker_wash(f_keep, color=BLUE_TINT, buff_x=0.07, buff_y=0.05)
        f_keep_wash.set_z_index(2)
        self.play_timed(Transform(strip_init, strip1), FadeIn(f_keep_wash), FadeIn(sub_card, shift=LEFT * 0.14), FadeIn(sub_title), run_time=0.75)
        self.play_timed(Write(sub_l1), run_time=1.10, rate_func=ease_write)

        # s12_4: Rationalize 1/(2i) = -i/2
        self.wait_cue("s12_4")
        self.play_timed(Write(sub_l2), run_time=0.85, rate_func=ease_write)
        self.play_timed(Indicate(sub_l2, color=GOLD_CORE, scale_factor=1.06), run_time=0.45)

        # s12_5: Multiply x and 2e^{ix}
        self.wait_cue("s12_5")
        self.play_timed(Transform(strip_init, strip2), Write(m_l1[0]), run_time=1.35, rate_func=ease_write)

        # s12_6: Cancel 2 and expand Euler
        self.wait_cue("s12_6")
        self.play_timed(Write(m_l1[1:]), run_time=1.35, rate_func=ease_write)

        # s12_7: Distribute -i
        self.wait_cue("s12_7")
        self.play_timed(Write(VGroup(m_l2_pre, m_l2_im, m_l2_re_term, m_l2_minus, m_l2_im_term, m_l2_end)), run_time=1.45, rate_func=ease_write)

        # s12_8: Extract imaginary part with sign (no i!)
        self.wait_cue("s12_8")
        self.play_timed(FadeIn(im_term_wash), Indicate(m_l2_minus, color=GREEN_ANS, scale_factor=1.15), Write(m_l2_eq2), Write(m_l2_ans), Create(ans_box), run_time=1.20)

        self.finish_scene(fade_time=0.45)


class S13_Practice2(BaseSyncedScene):
    """[练一练 2] y'' - 2y' + 5y = 4e^x sin 2x (mixed 1st-order complex pole)."""

    SCENE_ID = "S13"

    def construct(self) -> None:
        nav = make_nav_bar("情况二", "随堂练习", accent=GOLD_CORE, step_index=2, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=10.2, height=4.05, stroke_color=RED_POLE).move_to(UP * 0.12)
        tag = make_section_tag("练一练 2", color=GOLD_CORE)
        prompt = zh_text("求下列微分方程的特解", font_size=28, color=INK_PRIMARY, font=ZH_FONT)
        hdr = VGroup(tag, prompt).arrange(RIGHT, buff=0.26).move_to(UP * 1.20)

        eq = math_tex(r"y'' - 2y' + 5y", r"=", r"4e^{x}\sin 2x", font_size=54, color=INK_PRIMARY).move_to(DOWN * 0.06)
        eq[0].set_color(BLUE_SYS)
        eq[2].set_color(RED_POLE)

        hint = zh_text("提示：先配方 (s−1)² + 4 再在复数域因式分解，留意极点阶数", font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(DOWN * 1.32)
        card.set_z_index(1)
        VGroup(hdr, eq, hint).set_z_index(3)

        self.wait_cue("s13_1")
        self.play_timed(FadeIn(card), FadeIn(hdr, shift=UP * 0.12), run_time=0.65)
        self.play_timed(Write(eq), run_time=1.65, rate_func=ease_write)

        self.wait_cue("s13_2")
        self.play_timed(FadeIn(hint, shift=UP * 0.08), run_time=0.65)

        self.finish_scene(fade_time=0.50)
