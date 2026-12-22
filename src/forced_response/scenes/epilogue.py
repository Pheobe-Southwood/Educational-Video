"""Epilogue scenes: S15 (P2 teaser) and S16 (Symmetric dual-column answer reveal)."""

from __future__ import annotations

from manim import (
    VGroup,
    Line,
    Write,
    FadeIn,
    FadeOut,
    Create,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
)
from forced_response.theme import (
    BG_BORDER,
    WHITE_SOFT,
    BLUE_SYS,
    RED_POLE,
    GOLD_CORE,
    GREEN_ANS,
    GRAY_MUTE,
    GRAY_SUB,
    ZH_FONT,
    ZH_LIGHT_FONT,
    ZH_SANS_FONT,
    zh_text,
    math_tex,
    ease_out_cubic,
    ease_smooth,
    ease_write,
)
from forced_response.components import (
    make_section_tag,
    make_highlight_box,
    gentle_underline,
)
from forced_response.scenes.base import BaseSyncedScene


class S15_Teaser(BaseSyncedScene):
    """04:45 – 04:55: Serene teaser for P2 (trigonometric & mixed excitations)."""

    SCENE_ID = "S15"

    def construct(self) -> None:
        title = zh_text("下集预告  ·  P2", font_size=34, color=GOLD_CORE, font=ZH_SANS_FONT, weight="MEDIUM")
        title.move_to(UP * 1.15)
        ul = gentle_underline(title, color=GOLD_CORE, stroke_width=1.6, buff=0.16, extra=0.32)

        subtitle = zh_text(
            "三角函数与混合激励",
            font_size=48,
            color=WHITE_SOFT,
            font=ZH_FONT,
        ).move_to(UP * 0.12)

        ex_row = VGroup(
            math_tex(r"y'' + y = \cos 2x", font_size=42, color=BLUE_SYS),
            zh_text("·", font_size=40, color=GRAY_MUTE, font=ZH_SANS_FONT),
            math_tex(r"e^{x} \sin x", font_size=42, color=RED_POLE),
        ).arrange(RIGHT, buff=0.45).move_to(DOWN * 0.95)

        foot = zh_text(
            "原理与本集完全一致  ·  感谢观看",
            font_size=22,
            color=GRAY_MUTE,
            font=ZH_LIGHT_FONT,
        ).move_to(DOWN * 2.25)

        # Tiny unobtrusive corner reminder (top-right, clear of subtitles!)
        corner = zh_text(
            "AGPL-3.0 完全开源 · 下集见",
            font_size=16,
            color=GRAY_MUTE,
            font=ZH_SANS_FONT,
        ).set_opacity(0.60).move_to(UP * 3.35 + RIGHT * 4.90)

        self.wait_cue("s15_1")
        self.play_timed(FadeIn(title, shift=UP * 0.12), Create(ul), run_time=0.80)
        self.play_timed(FadeIn(subtitle, shift=UP * 0.14), run_time=0.85)
        self.play_timed(Write(ex_row[0]), run_time=1.10, rate_func=ease_write)

        self.wait_cue("s15_2")
        self.play_timed(FadeIn(ex_row[1]), Write(ex_row[2]), run_time=1.00, rate_func=ease_write)
        self.play_timed(FadeIn(foot, shift=UP * 0.10), FadeIn(corner), run_time=0.75)

        self.finish_scene(fade_time=0.60)


class S16_Answers(BaseSyncedScene):
    """04:55 – 05:05: Symmetric dual-column reference answers with calm piano outro."""

    SCENE_ID = "S16"
    SHOW_WATERMARK = True

    def construct(self) -> None:
        header = zh_text("随堂练习 · 参考答案", font_size=30, color=GRAY_SUB, font=ZH_SANS_FONT)
        header.move_to(UP * 2.95)
        divider = Line(UP * 2.20, DOWN * 2.55, stroke_width=1.2, color=BG_BORDER, stroke_opacity=0.85)

        # Left column: Practice 1
        l_cx = -3.45
        l_tag = make_section_tag("练一练 1 · 参考答案", color=BLUE_SYS).move_to([l_cx, 2.02, 0])
        l_eq = math_tex(r"y'' + 2y' - 3y = e^{2x}", font_size=34, color=WHITE_SOFT).move_to([l_cx, 1.15, 0])
        l_hs = math_tex(
            r"H(s) = \frac{1}{s^2+2s-3} = \frac{1}{(s+3)(s-1)}",
            font_size=28,
            color=BLUE_SYS,
        ).move_to([l_cx, 0.18, 0])
        l_sub = math_tex(
            r"s_0 = 2 \;\implies\; H(2) = \frac{1}{5}",
            font_size=32,
            color=RED_POLE,
        ).move_to([l_cx, -0.82, 0])
        l_ans = math_tex(r"y^* = \frac{1}{5} e^{2x}", font_size=44, color=GREEN_ANS).move_to([l_cx, -1.98, 0])
        l_box = make_highlight_box(l_ans, color=GREEN_ANS, buff=0.18, stroke_width=1.8, fill_opacity=0.06)

        # Right column: Practice 2
        r_cx = 3.45
        r_tag = make_section_tag("练一练 2 · 参考答案", color=RED_POLE).move_to([r_cx, 2.02, 0])
        r_eq = math_tex(r"y'' + 4y' + 4y = e^{-2x}", font_size=34, color=WHITE_SOFT).move_to([r_cx, 1.15, 0])
        r_hs = math_tex(
            r"H(s) = \frac{1}{(s+2)^2}",
            font_size=32,
            color=BLUE_SYS,
        ).move_to([r_cx, 0.25, 0])
        r_pole = zh_text(
            "s₀ = −2 为二阶极点（m = 2）",
            font_size=22,
            color=GOLD_CORE,
            font=ZH_SANS_FONT,
        ).move_to([r_cx, -0.46, 0])
        r_step = zh_text(
            "遮 (s+2)² 剩 1，代入得 1，乘 x²/2!",
            font_size=21,
            color=GRAY_SUB,
            font=ZH_SANS_FONT,
        ).move_to([r_cx, -1.02, 0])
        r_ans = math_tex(r"y^* = \frac{1}{2} x^2 e^{-2x}", font_size=44, color=GREEN_ANS).move_to([r_cx, -1.98, 0])
        r_box = make_highlight_box(r_ans, color=GREEN_ANS, buff=0.18, stroke_width=1.8, fill_opacity=0.06)

        # Progressive gentle reveal (~5.2s), then calm stillness (~4.5s), then soft fadeout
        self.play_timed(FadeIn(header), Create(divider), run_time=0.65)

        # Write left column smoothly
        self.play_timed(FadeIn(l_tag, shift=UP * 0.08), FadeIn(r_tag, shift=UP * 0.08), run_time=0.45)
        self.play_timed(Write(l_eq), run_time=0.80, rate_func=ease_write)
        self.play_timed(Write(l_hs), run_time=0.95, rate_func=ease_write)
        self.play_timed(Write(l_sub), run_time=0.75, rate_func=ease_write)
        self.play_timed(Write(l_ans), Create(l_box), run_time=0.85, rate_func=ease_write)

        # Write right column smoothly
        self.play_timed(Write(r_eq), run_time=0.75, rate_func=ease_write)
        self.play_timed(Write(r_hs), FadeIn(r_pole, shift=UP * 0.08), run_time=0.90, rate_func=ease_write)
        self.play_timed(FadeIn(r_step, shift=UP * 0.08), run_time=0.65, rate_func=ease_write)
        self.play_timed(Write(r_ans), Create(r_box), run_time=0.85, rate_func=ease_write)

        # Hold calmly while piano outro resolves & gently fades to black
        self.finish_scene(fade_time=1.35)
