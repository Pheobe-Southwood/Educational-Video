"""Complex-number prep scenes for P2: S03 (Re/Im), S04 (Euler), S05 (Ex1 pause), S06 (Ex1 solution)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    RoundedRectangle,
    Arrow,
    Write,
    FadeIn,
    FadeOut,
    Create,
    Indicate,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    rate_functions,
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
    ease_write,
)
from shared.components import (
    make_nav_bar,
    make_section_tag,
    make_rule_panel,
    make_minimal_card,
    make_highlight_box,
    make_marker_wash,
    make_thin_progress_bar,
)
from shared.sync_scene import BaseSyncedScene
from helpers import make_complex_point_plot, make_euler_unit_circle


class S03_ReIm(BaseSyncedScene):
    """Explicitly define real part Re[z]=a and imaginary part Im[z]=b (not bi!) with a clean complex plane."""

    SCENE_ID = "S03"

    def construct(self) -> None:
        nav = make_nav_bar("复变准备", "① 实部与虚部", accent=BLUE_SYS, step_index=0, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        # Left column: concept banner + z = a + bi + Re / Im definitions + pitfall badge
        c_tag = make_section_tag("概念 · 实部与虚部", color=BLUE_SYS).scale(0.92)
        z_eq = math_tex(r"z", r"=", r"a", r"+", r"b", r"i", font_size=62)
        z_eq[0].set_color(INK_PRIMARY)
        z_eq[1].set_color(INK_PRIMARY)
        z_eq[2].set_color(BLUE_SYS)
        z_eq[3].set_color(INK_PRIMARY)
        z_eq[4].set_color(RED_POLE)
        z_eq[5].set_color(GRAY_SUB)

        left_x = -3.15
        c_tag.move_to([left_x, 2.02, 0])
        z_eq.move_to([left_x, 0.98, 0])

        re_row_l = zh_text("实部：", font_size=26, color=BLUE_SYS, font=ZH_SANS_FONT, weight="MEDIUM")
        re_row_m = math_tex(r"\operatorname{Re}[z] = a", font_size=40, color=BLUE_SYS)
        re_row = VGroup(re_row_l, re_row_m).arrange(RIGHT, buff=0.16).move_to([left_x, -0.25, 0])
        re_wash = make_marker_wash(re_row_m, color=BLUE_TINT, buff_x=0.12, buff_y=0.07)

        im_row_l = zh_text("虚部：", font_size=26, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
        im_row_m = math_tex(r"\operatorname{Im}[z] = b", font_size=40, color=RED_POLE)
        im_row = VGroup(im_row_l, im_row_m).arrange(RIGHT, buff=0.16).move_to([left_x, -1.12, 0])
        im_wash = make_marker_wash(im_row_m, color=RED_TINT, buff_x=0.12, buff_y=0.07)

        pit_txt = zh_text("避坑：虚部是实数 b，不带字母 i！", font_size=21, color=RED_POLE, font=ZH_SANS_FONT, weight="MEDIUM")
        pit_box = RoundedRectangle(
            width=pit_txt.width + 0.48, height=pit_txt.height + 0.24, corner_radius=0.11,
            fill_color=RED_TINT, fill_opacity=0.90,
            stroke_color=RED_POLE, stroke_width=1.5,
        )
        pit_txt.move_to(pit_box)
        pit_pill = VGroup(pit_box, pit_txt).move_to([left_x, -2.10, 0])

        # Right column: clean complex plane card
        plot_card = make_minimal_card(width=5.45, height=4.55, stroke_color=BLUE_SYS).move_to([3.35, -0.02, 0])
        cplot = make_complex_point_plot(a=1.65, b=1.25, width=4.05, height=3.15).move_to(plot_card.get_center() + DOWN * 0.08 + LEFT * 0.06)
        plot_title = zh_text("复平面几何意义", font_size=21, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
        plot_title.move_to(plot_card.get_top() + DOWN * 0.36)
        plot_card.set_z_index(1)
        plot_title.set_z_index(3)
        cplot.set_z_index(3)

        # s03_1
        self.wait_cue("s03_1")
        self.play_timed(FadeIn(c_tag, shift=UP * 0.12), run_time=0.65)

        # s03_2
        self.wait_cue("s03_2")
        self.play_timed(Write(z_eq), run_time=1.25, rate_func=ease_write)
        self.play_timed(FadeIn(plot_card, shift=LEFT * 0.14), FadeIn(plot_title), Create(cplot), run_time=1.20, rate_func=ease_out_cubic)

        # s03_3
        self.wait_cue("s03_3")
        a_wash = make_marker_wash(z_eq[2], color=BLUE_TINT, buff_x=0.07, buff_y=0.06)
        self.play_timed(FadeIn(a_wash), FadeIn(re_wash), FadeIn(re_row, shift=UP * 0.10), run_time=0.85)

        # s03_4
        self.wait_cue("s03_4")
        b_wash = make_marker_wash(z_eq[4], color=RED_TINT, buff_x=0.07, buff_y=0.06)
        self.play_timed(FadeIn(b_wash), FadeIn(im_wash), FadeIn(im_row, shift=UP * 0.10), run_time=0.85)

        # s03_5
        self.wait_cue("s03_5")
        self.play_timed(FadeIn(pit_pill, shift=UP * 0.12), run_time=0.55)
        self.play_timed(Indicate(pit_txt, color=RED_POLE, scale_factor=1.06), run_time=0.50)

        self.finish_scene(fade_time=0.45)


class S04_Euler(BaseSyncedScene):
    """Euler's formula + unit circle projection + 2 practical derived formulas + k=0 rule."""

    SCENE_ID = "S04"

    def construct(self) -> None:
        nav = make_nav_bar("复变准备", "② 欧拉公式与常用推论", accent=GOLD_CORE, step_index=1, total_steps=3)
        self.add(nav)

        # Upper-left core rule panel
        core_panel = make_rule_panel(width=6.95, height=2.25, accent_color=GOLD_CORE).move_to(LEFT * 2.75 + UP * 1.32)
        e_tag = make_section_tag("核心公式 · 欧拉公式", color=GOLD_CORE).scale(0.90)
        e_tag.move_to(core_panel.get_top() + DOWN * 0.44).align_to(core_panel.get_left() + RIGHT * 0.40, LEFT)
        euler_eq = math_tex(
            r"e^{i\beta}", r"=", r"\cos\beta", r"+", r"i", r"\sin\beta",
            font_size=50,
        )
        euler_eq[0].set_color(GOLD_CORE)
        euler_eq[1].set_color(INK_PRIMARY)
        euler_eq[2].set_color(BLUE_SYS)
        euler_eq[3].set_color(INK_PRIMARY)
        euler_eq[4].set_color(GRAY_SUB)
        euler_eq[5].set_color(RED_POLE)
        euler_eq.move_to(core_panel.get_center() + DOWN * 0.24 + RIGHT * 0.10)
        core_panel.set_z_index(1)
        e_tag.set_z_index(3)
        euler_eq.set_z_index(3)

        # Upper-right unit circle card
        circ_card = make_minimal_card(width=4.85, height=3.60, stroke_color=GOLD_CORE).move_to(RIGHT * 3.85 + UP * 0.72)
        circ_title = zh_text("单位圆（半径 = 1）", font_size=19, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
        circ_title.move_to(circ_card.get_top() + DOWN * 0.28)
        ec = make_euler_unit_circle(beta_rad=0.92, radius=1.08)
        ec["group"].move_to(circ_card.get_center() + DOWN * 0.14 + LEFT * 0.06)
        circ_card.set_z_index(1)
        circ_title.set_z_index(3)
        ec["group"].set_z_index(3)

        # Lower-left two derived formulas
        f1 = math_tex(
            r"e^{kx}\cos\beta x", r"=", r"\operatorname{Re}\!\left[e^{(k+\beta i)x}\right]",
            font_size=36,
        )
        f1[0].set_color(BLUE_SYS)
        f1[1].set_color(INK_PRIMARY)
        f1[2].set_color(BLUE_SYS)

        f2 = math_tex(
            r"e^{kx}\sin\beta x", r"=", r"\operatorname{Im}\!\left[e^{(k+\beta i)x}\right]",
            font_size=36,
        )
        f2[0].set_color(RED_POLE)
        f2[1].set_color(INK_PRIMARY)
        f2[2].set_color(RED_POLE)

        der_panel = make_minimal_card(width=6.95, height=2.45, stroke_color=BG_BORDER).move_to(LEFT * 2.75 + DOWN * 1.32)
        der_lbl = zh_text("两个常用推论（直接化为指数）", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
        der_lbl.move_to(der_panel.get_top() + DOWN * 0.30).align_to(der_panel.get_left() + RIGHT * 0.40, LEFT)
        f_grp = VGroup(f1, f2).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(der_panel.get_center() + DOWN * 0.22)
        f1_wash = make_marker_wash(f1[2], color=BLUE_TINT, buff_x=0.08, buff_y=0.05)
        f2_wash = make_marker_wash(f2[2], color=RED_TINT, buff_x=0.08, buff_y=0.05)
        der_panel.set_z_index(1)
        der_lbl.set_z_index(3)
        f1_wash.set_z_index(2)
        f2_wash.set_z_index(2)
        f_grp.set_z_index(3)

        # Lower-right quick pills: proof note & k=0 pure trig rule
        proof_note = zh_text("证明很简单 · 完整过程附在视频最后", font_size=19, color=GRAY_SUB, font=ZH_SANS_FONT)
        proof_box = RoundedRectangle(
            width=4.85, height=0.60, corner_radius=0.11,
            fill_color=BG_ELEVATED, fill_opacity=0.94,
            stroke_color=BG_BORDER, stroke_width=1.2,
        )
        proof_note.move_to(proof_box)
        proof_grp = VGroup(proof_box, proof_note).move_to(RIGHT * 3.85 + DOWN * 1.48)

        k0_txt = zh_text("纯三角函数？令 k = 0 即可！", font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM")
        k0_box = RoundedRectangle(
            width=4.85, height=0.72, corner_radius=0.12,
            fill_color=GOLD_TINT, fill_opacity=0.92,
            stroke_color=GOLD_CORE, stroke_width=1.5,
        )
        k0_txt.move_to(k0_box)
        k0_grp = VGroup(k0_box, k0_txt).move_to(RIGHT * 3.85 + DOWN * 2.22)

        # s04_1: card + unit circle axes
        self.wait_cue("s04_1")
        self.play_timed(FadeIn(core_panel, shift=UP * 0.12), FadeIn(e_tag), run_time=0.65)
        self.play_timed(FadeIn(circ_card, shift=LEFT * 0.14), FadeIn(circ_title), Create(ec["axes"]), run_time=1.05, rate_func=ease_out_cubic)

        # s04_2: Euler formula & vector + projections
        self.wait_cue("s04_2")
        self.play_timed(Write(euler_eq), run_time=1.45, rate_func=ease_write)
        self.play_timed(Create(ec["vector"]), Create(ec["projections"]), run_time=1.05, rate_func=ease_out_cubic)

        # s04_3: reveal derived panel
        self.wait_cue("s04_3")
        self.play_timed(FadeIn(der_panel, shift=UP * 0.12), FadeIn(der_lbl), run_time=0.70)

        # s04_4: cos formula
        self.wait_cue("s04_4")
        self.play_timed(FadeIn(f1_wash), Write(f1), run_time=1.35, rate_func=ease_write)

        # s04_5: sin formula
        self.wait_cue("s04_5")
        self.play_timed(FadeIn(f2_wash), Write(f2), run_time=1.35, rate_func=ease_write)

        # s04_6a / s04_6b: proof note
        self.wait_cue("s04_6b")
        self.play_timed(FadeIn(proof_grp, shift=UP * 0.10), run_time=0.65)

        # s04_7: pure trig k=0
        self.wait_cue("s04_7")
        self.play_timed(FadeIn(k0_grp, shift=UP * 0.12), run_time=0.55)
        self.play_timed(Indicate(k0_txt, color=GOLD_CORE, scale_factor=1.06), run_time=0.50)

        self.finish_scene(fade_time=0.45)


class S05_Ex1Pause(BaseSyncedScene):
    """[例 1] prompt card with serene 3.5s pause countdown bar."""

    SCENE_ID = "S05"

    def construct(self) -> None:
        nav = make_nav_bar("复变准备", "随堂转换练习", accent=BLUE_SYS, step_index=2, total_steps=3)
        self.play_timed(FadeIn(nav), run_time=0.40)

        card = make_minimal_card(width=10.6, height=4.15, stroke_color=BLUE_SYS).move_to(UP * 0.18)
        tag = make_section_tag("例 1", color=BLUE_SYS)
        prompt = zh_text("请将下列函数改写为 Re[e⁽ᵏ⁺ᵝⁱ⁾ˣ] 或 Im[e⁽ᵏ⁺ᵝⁱ⁾ˣ] 形式", font_size=24, color=INK_PRIMARY, font=ZH_FONT)
        hdr = VGroup(tag, prompt).arrange(RIGHT, buff=0.22).move_to(UP * 1.38)

        p1 = math_tex(r"\sin x", font_size=50, color=RED_POLE)
        p2 = math_tex(r"\cos 2x", font_size=50, color=BLUE_SYS)
        p3 = math_tex(r"e^{3x}\sin 4x", font_size=50, color=RED_POLE)
        items = VGroup(p1, p2, p3).arrange(RIGHT, buff=1.15).move_to(DOWN * 0.10)

        hint = zh_text("提示：纯三角函数令 k = 0 即可", font_size=21, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM").move_to(DOWN * 1.16)
        card.set_z_index(1)
        VGroup(hdr, items, hint).set_z_index(3)

        track, active = make_thin_progress_bar(width=6.0, color=GOLD_CORE)
        track.move_to(DOWN * 2.38)
        active.move_to(DOWN * 2.38)
        pause_lbl = zh_text("可暂停思考", font_size=18, color=GRAY_SUB, font=ZH_SANS_FONT).next_to(track, DOWN, buff=0.14)

        self.wait_cue("s05_1")
        self.play_timed(FadeIn(card), FadeIn(hdr, shift=UP * 0.12), run_time=0.65)
        self.play_timed(Write(p1), Write(p2), Write(p3), run_time=1.40, rate_func=ease_write)
        self.play_timed(FadeIn(hint, shift=UP * 0.08), FadeIn(track), FadeIn(active), FadeIn(pause_lbl), run_time=0.50)

        # Smooth 3.0s silent shrinking countdown bar
        shrink_t = max(1.2, self.timing.duration - self._elapsed - 0.55)
        self.play_timed(
            active.animate.scale(0.001, about_point=active.get_left()),
            run_time=shrink_t,
            rate_func=rate_functions.linear,
            raw=True,
        )
        self.finish_scene(fade_time=0.42)


class S06_Ex1Solution(BaseSyncedScene):
    """Step-by-step correspondence solution for [例 1]."""

    SCENE_ID = "S06"

    def construct(self) -> None:
        nav = make_nav_bar("复变准备", "例 1 · 逐题转换解析", accent=GREEN_ANS, step_index=2, total_steps=3)
        self.add(nav)

        panel = make_minimal_card(width=11.6, height=4.45, stroke_color=BG_BORDER).move_to(UP * 0.16)
        panel.set_z_index(1)

        def make_row(y: float, lhs_tex: str, kb_tex: str, rhs_tex: str, accent: str, tint: str) -> VGroup:
            lhs = math_tex(lhs_tex, font_size=42, color=INK_PRIMARY)
            arr1 = math_tex(r"\longrightarrow", font_size=34, color=GRAY_SUB)
            kb = math_tex(kb_tex, font_size=30, color=GOLD_CORE)
            kb_box = RoundedRectangle(
                width=kb.width + 0.36, height=0.62, corner_radius=0.10,
                fill_color=GOLD_TINT, fill_opacity=0.85, stroke_color=GOLD_CORE, stroke_width=1.2,
            )
            kb.move_to(kb_box)
            kb_grp = VGroup(kb_box, kb)
            arr2 = math_tex(r"\longrightarrow", font_size=34, color=GRAY_SUB)
            rhs = math_tex(rhs_tex, font_size=42, color=accent)
            wash = make_marker_wash(rhs, color=tint, buff_x=0.14, buff_y=0.08)

            lhs.move_to([-3.95, y, 0])
            arr1.move_to([-2.15, y, 0])
            kb_grp.move_to([-0.20, y, 0])
            arr2.move_to([1.75, y, 0])
            rhs.move_to([3.65, y, 0])
            wash.move_to(rhs)
            wash.set_z_index(2)
            VGroup(lhs, arr1, kb_grp, arr2, rhs).set_z_index(3)
            return VGroup(lhs, arr1, kb_grp, arr2, wash, rhs)

        r1 = make_row(1.42, r"\sin x", r"k=0,\;\beta=1", r"\operatorname{Im}\!\left[e^{ix}\right]", RED_POLE, RED_TINT)
        r2 = make_row(0.16, r"\cos 2x", r"k=0,\;\beta=2", r"\operatorname{Re}\!\left[e^{2ix}\right]", BLUE_SYS, BLUE_TINT)
        r3 = make_row(-1.10, r"e^{3x}\sin 4x", r"k=3,\;\beta=4", r"\operatorname{Im}\!\left[e^{(3+4i)x}\right]", RED_POLE, RED_TINT)

        div1 = Line(LEFT * 5.1, RIGHT * 5.1, stroke_width=0.9, color=BG_BORDER).move_to(UP * 0.79)
        div2 = Line(LEFT * 5.1, RIGHT * 5.1, stroke_width=0.9, color=BG_BORDER).move_to(DOWN * 0.47)
        VGroup(div1, div2).set_z_index(2)

        foot = zh_text("记住指数上 x 前面的系数，就是下一阶段要代入的 s₀ = k + βi！", font_size=23, color=GREEN_ANS, font=ZH_SANS_FONT, weight="MEDIUM")
        foot.move_to(DOWN * 2.48)

        # s06_1
        self.wait_cue("s06_1")
        self.play_timed(FadeIn(panel), FadeIn(r1[0]), FadeIn(r2[0]), FadeIn(r3[0]), FadeIn(div1), FadeIn(div2), run_time=0.80)

        # s06_2
        self.wait_cue("s06_2")
        self.play_timed(FadeIn(r1[1]), FadeIn(r1[2], shift=UP * 0.08), FadeIn(r1[3]), run_time=0.75)
        self.play_timed(FadeIn(r1[4]), Write(r1[5]), run_time=1.05, rate_func=ease_write)

        # s06_3
        self.wait_cue("s06_3")
        self.play_timed(FadeIn(r2[1]), FadeIn(r2[2], shift=UP * 0.08), FadeIn(r2[3]), run_time=0.75)
        self.play_timed(FadeIn(r2[4]), Write(r2[5]), run_time=1.05, rate_func=ease_write)

        # s06_4
        self.wait_cue("s06_4")
        self.play_timed(FadeIn(r3[1]), FadeIn(r3[2], shift=UP * 0.08), FadeIn(r3[3]), run_time=0.75)
        self.play_timed(FadeIn(r3[4]), Write(r3[5]), run_time=1.15, rate_func=ease_write)

        # s06_5
        self.wait_cue("s06_5")
        self.play_timed(FadeIn(foot, shift=UP * 0.12), run_time=0.55)
        self.play_timed(Indicate(foot, color=GREEN_ANS, scale_factor=1.04), run_time=0.45)

        self.finish_scene(fade_time=0.45)
