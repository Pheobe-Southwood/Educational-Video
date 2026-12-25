"""Prologue scenes for P2: S01 (Bridge from P1 & advantage) and S02 (Viewer notice)."""

from __future__ import annotations

from manim import (
    VGroup,
    RoundedRectangle,
    Line,
    Write,
    FadeIn,
    FadeOut,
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


class S01_Bridge(BaseSyncedScene):
    """Recap P1 exponential rule, introduce trig/mixed targets, contrast with operator clutter."""

    SCENE_ID = "S01"

    def construct(self) -> None:
        nav = make_nav_bar("序幕", "三角函数与混合激励", accent=BLUE_SYS)
        self.play_timed(FadeIn(nav), run_time=0.45)

        # P1 recap pill at upper center
        recap_tag = make_section_tag("P1 已掌握", color=BLUE_SYS).scale(0.90)
        recap_eq = math_tex(r"e^{s_0 x}", r"\;\longrightarrow\;", r"H(s_0)\,e^{s_0 x}", font_size=44)
        recap_eq[0].set_color(RED_POLE)
        recap_eq[1].set_color(INK_PRIMARY)
        recap_eq[2].set_color(BLUE_SYS)
        recap_row = VGroup(recap_tag, recap_eq).arrange(RIGHT, buff=0.30).move_to(UP * 1.72)
        recap_card = make_minimal_card(width=recap_row.width + 0.85, height=1.18, stroke_color=BLUE_SYS)
        recap_card.move_to(recap_row)
        recap_card.set_z_index(1)
        recap_row.set_z_index(3)

        # Target chips for P2
        kicker = zh_text("本期解锁：三角函数 & 三角指数混合", font_size=24, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM")
        kicker.move_to(UP * 0.42)

        chip_texs = [r"\cos\beta x", r"\sin\beta x", r"e^{kx}\cos\beta x", r"e^{kx}\sin\beta x"]
        chips = VGroup()
        for tex in chip_texs:
            m = math_tex(tex, font_size=34, color=RED_POLE)
            box = RoundedRectangle(
                width=m.width + 0.56, height=0.88, corner_radius=0.14,
                fill_color=RED_TINT, fill_opacity=0.86,
                stroke_color=RED_POLE, stroke_width=1.4, stroke_opacity=0.72,
            )
            m.move_to(box)
            chips.add(VGroup(box, m))
        chips.arrange(RIGHT, buff=0.28).move_to(DOWN * 0.48)

        # Subtle takeaway bar
        take_txt = zh_text("无需背新套路  ·  依然只算一个 H(s₀)！", font_size=26, color=GREEN_ANS, font=ZH_SANS_FONT, weight="MEDIUM")
        take_wash = make_marker_wash(take_txt, color=GREEN_TINT, buff_x=0.26, buff_y=0.14)
        take_grp = VGroup(take_wash, take_txt).move_to(DOWN * 1.82)

        # Background clutter formulas representing traditional differential-operator tables
        clutter_specs = [
            (r"\frac{1}{F(D^2)}\cos(bx)=\frac{1}{F(-b^2)}\cos(bx)", [-3.7, -1.95, 0], 21),
            (r"\frac{1}{F(D^2)}\sin(bx)=\frac{x}{F'(-b^2)}\sin(bx)", [3.7, -1.95, 0], 21),
            (r"\frac{1}{D^2+b^2}\cos(bx)=\frac{x\sin(bx)}{2b}", [-3.9, 1.05, 0], 20),
            (r"\frac{1}{F(D)}e^{ax}V=e^{ax}\frac{1}{F(D+a)}V", [3.9, 1.05, 0], 20),
            (r"F(-b^2)=0 \;\Rightarrow\; \frac{1}{F_1(D^2)\,(D^2+b^2)}\sin(bx)", [0.0, -2.55, 0], 20),
        ]
        clutter = VGroup()
        for tex, pos, fsz in clutter_specs:
            m = math_tex(tex, font_size=fsz, color=GRAY_SUB)
            m.move_to(pos)
            m.set_opacity(0.0)
            clutter.add(m)
        clutter.set_z_index(-5)
        self.add(clutter)

        # s01_1a: P1 recap
        self.wait_cue("s01_1a")
        self.play_timed(FadeIn(recap_card, shift=UP * 0.12), FadeIn(recap_row, shift=UP * 0.12), run_time=0.85)

        # s01_1b: trig chips
        self.wait_cue("s01_1b")
        self.play_timed(FadeIn(kicker, shift=UP * 0.10), run_time=0.55)
        self.play_timed(FadeIn(chips[0], shift=UP * 0.14), FadeIn(chips[1], shift=UP * 0.14), run_time=0.75, rate_func=ease_out_cubic)

        # s01_1c: mixed chips
        self.wait_cue("s01_1c")
        self.play_timed(FadeIn(chips[2], shift=UP * 0.14), FadeIn(chips[3], shift=UP * 0.14), run_time=0.80, rate_func=ease_out_cubic)

        # s01_2a: briefly flash operator method clutter wall
        self.wait_cue("s01_2a")
        self.play_timed(*[m.animate.set_opacity(0.24) for m in clutter], run_time=0.85)

        # s01_2b: clear clutter and spotlight single H(s_0) takeaway
        self.wait_cue("s01_2b")
        self.play_timed(*[m.animate.set_opacity(0.0) for m in clutter], run_time=0.75)
        self.play_timed(FadeIn(take_grp, shift=UP * 0.12), run_time=0.55)
        self.play_timed(Indicate(take_txt, color=GREEN_ANS, scale_factor=1.05), run_time=0.55)

        self.finish_scene(fade_time=0.50)


class S02_Notice(BaseSyncedScene):
    """Prerequisites & cost-benefit balance note for complex analysis / Euler's formula."""

    SCENE_ID = "S02"

    def construct(self) -> None:
        nav = make_nav_bar("序幕", "观前提醒", accent=GOLD_CORE)
        self.play_timed(FadeIn(nav), run_time=0.40)

        # Top notice panel
        panel = make_rule_panel(width=11.4, height=1.82, accent_color=GOLD_CORE).move_to(UP * 1.48)
        n_tag = make_section_tag("观前提醒", color=GOLD_CORE).scale(0.92)
        n_t1 = zh_text("本方法需要最基础的复变函数知识，如欧拉公式", font_size=28, color=INK_PRIMARY, font=ZH_FONT, weight="MEDIUM")
        n_row1 = VGroup(n_tag, n_t1).arrange(RIGHT, buff=0.26)
        n_t2 = zh_text("稍后会做最简明讲解，零基础也能看懂核心用法", font_size=22, color=GRAY_SUB, font=ZH_SANS_FONT)
        n_inner = VGroup(n_row1, n_t2).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(panel.get_center() + RIGHT * 0.16)
        panel.set_z_index(1)
        n_inner.set_z_index(3)

        # Dual comparison cards below
        l_cx, r_cx = -3.05, 3.05
        l_card = make_minimal_card(width=5.40, height=2.95, stroke_color=BG_BORDER).move_to([l_cx, -0.92, 0])
        l_badge = make_section_tag("若完全不涉及复变", color=GRAY_SUB, tint="#ECE6D6").scale(0.90).move_to([l_cx, -0.02, 0])
        l_b1 = zh_text("· 专业课完全用不到虚数", font_size=23, color=GRAY_SUB, font=ZH_FONT)
        l_b2 = zh_text("· 仅需应对一次期末计算", font_size=23, color=GRAY_SUB, font=ZH_FONT)
        l_list = VGroup(l_b1, l_b2).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([l_cx, -0.96, 0])
        l_foot = zh_text("请权衡利弊，酌情选择", font_size=21, color=GRAY_MUTE, font=ZH_SANS_FONT, weight="MEDIUM").move_to([l_cx, -1.86, 0])
        l_card.set_z_index(1)
        VGroup(l_badge, l_list, l_foot).set_z_index(3)

        r_card = make_minimal_card(width=5.40, height=2.95, stroke_color=GREEN_ANS).move_to([r_cx, -0.92, 0])
        r_badge = make_section_tag("若本就会欧拉公式", color=GREEN_ANS, tint=GREEN_TINT).scale(0.90).move_to([r_cx, -0.02, 0])
        r_b1 = zh_text("· 工科 / 信号 / 电路 / 物理", font_size=23, color=INK_PRIMARY, font=ZH_FONT)
        r_b2 = zh_text("· 三角与混合激励一招通吃", font_size=23, color=INK_PRIMARY, font=ZH_FONT)
        r_list = VGroup(r_b1, r_b2).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([r_cx, -0.96, 0])
        r_foot = zh_text("大幅减轻记忆负担！", font_size=22, color=GREEN_ANS, font=ZH_SANS_FONT, weight="MEDIUM").move_to([r_cx, -1.86, 0])
        r_card.set_z_index(1)
        VGroup(r_badge, r_list, r_foot).set_z_index(3)

        # s02_1a
        self.wait_cue("s02_1a")
        self.play_timed(FadeIn(panel, shift=UP * 0.12), FadeIn(n_row1, shift=UP * 0.10), run_time=0.85)

        # s02_1b
        self.wait_cue("s02_1b")
        self.play_timed(FadeIn(n_t2, shift=UP * 0.10), run_time=0.65)

        # s02_2a
        self.wait_cue("s02_2a")
        self.play_timed(FadeIn(l_card, shift=UP * 0.14), FadeIn(l_badge), run_time=0.70)

        # s02_2b
        self.wait_cue("s02_2b")
        self.play_timed(FadeIn(l_list, shift=UP * 0.10), FadeIn(l_foot), run_time=0.80)

        # s02_3
        self.wait_cue("s02_3")
        self.play_timed(FadeIn(r_card, shift=UP * 0.14), FadeIn(r_badge), run_time=0.65)
        self.play_timed(FadeIn(r_list, shift=UP * 0.10), FadeIn(r_foot), run_time=0.55)
        self.play_timed(Indicate(r_foot, color=GREEN_ANS, scale_factor=1.06), run_time=0.50)

        self.finish_scene(fade_time=0.50)
