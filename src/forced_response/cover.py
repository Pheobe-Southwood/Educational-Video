"""Cover thumbnail scene (1920x1080) per Section 1.3 of docs/script.md."""

from __future__ import annotations

from manim import (
    Scene,
    ImageMobject,
    VGroup,
    Line,
    RoundedRectangle,
    Dot,
    config,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ORIGIN,
)
from forced_response.backdrop import ensure_bg_vignette
from forced_response.theme import (
    BG_COLOR,
    BG_BORDER,
    WHITE_SOFT,
    BLUE_SYS,
    RED_POLE,
    GOLD_CORE,
    GRAY_MUTE,
    GRAY_SUB,
    ZH_FONT,
    ZH_SANS_FONT,
    zh_text,
    math_tex,
)


class CoverScene(Scene):
    """Render museum-grade 1920x1080 cover thumbnail with velvety vignette."""

    def construct(self) -> None:
        self.camera.background_color = BG_COLOR

        # Velvety dithered radial obsidian-blue background (zero banding, zero hard edges)
        bg_path = ensure_bg_vignette("bg_cover_1080p.png", glow_strength=0.068)
        bg = ImageMobject(str(bg_path))
        bg.stretch_to_fit_width(config.frame_width + 0.04)
        bg.stretch_to_fit_height(config.frame_height + 0.04)
        bg.move_to(ORIGIN)
        self.add(bg)

        # Ultra-faint ODE manuscript texture tucked gracefully in outer corners (~5.5% opacity)
        bg_formulas = [
            (r"H(s) = \frac{1}{s^2 + as + b}", [-4.75, 2.55, 0], 28, 0.065),
            (r"\mathcal{L}\{y''\} = s^2 Y(s)", [4.75, 2.45, 0], 25, 0.060),
            (r"y'' + 3y' + 2y = e^{x}", [-5.25, -0.35, 0], 22, 0.048),
            (r"\frac{1}{(s-1)(s-2)}", [5.45, -0.25, 0], 25, 0.052),
            (r"y^* = \frac{x^m}{m!}\,\tilde{H}(s_0)e^{s_0 x}", [-4.15, 3.30, 0], 21, 0.044),
            (r"e^{i\omega x} = \cos\omega x + i\sin\omega x", [3.95, 3.30, 0], 21, 0.045),
            (r"s_0 = -1 \implies H(-1) = 1", [-4.65, -2.75, 0], 20, 0.046),
            (r"\operatorname{Res}_{s=s_0} H(s)e^{sx}", [4.55, -2.75, 0], 20, 0.046),
        ]
        texture = VGroup()
        for tex, pos, fsz, op in bg_formulas:
            m = math_tex(tex, font_size=fsz, color=BLUE_SYS).move_to(pos)
            m.set_opacity(op)
            texture.add(m)
        self.add(texture)

        # Delicate outer hairline frame
        frame = RoundedRectangle(
            width=13.15, height=7.08, corner_radius=0.16,
            stroke_color=BG_BORDER, stroke_width=0.9, stroke_opacity=0.55,
            fill_opacity=0,
        )
        self.add(frame)

        # Top subtle series pill
        ep_dot = Dot(radius=0.05, color=GOLD_CORE)
        ep_txt = zh_text("微分方程 · P1", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT)
        ep_bar = VGroup(ep_dot, ep_txt).arrange(RIGHT, buff=0.12)
        ep_pill = RoundedRectangle(
            width=ep_bar.width + 0.44, height=ep_bar.height + 0.20, corner_radius=0.22,
            stroke_color=BG_BORDER, stroke_width=1.0, fill_color="#111926", fill_opacity=0.72,
        )
        ep_bar.move_to(ep_pill)
        self.add(VGroup(ep_pill, ep_bar).move_to(UP * 2.52))

        # Hero transformation formula rendered as ONE unified LaTeX expression
        # so mathematical baseline alignment is 100% typographically flawless!
        hero = math_tex(
            r"y'' + ay' + by",
            r"=",
            r"e^{s_0 x}",
            r"\;\longrightarrow\;",
            r"H(s_0)",
            r"\,e^{s_0 x}",
            font_size=56,
        )
        hero[0].set_color(BLUE_SYS)
        hero[1].set_color(WHITE_SOFT)
        hero[2].set_color(RED_POLE)
        hero[3].set_color(WHITE_SOFT)
        hero[4].set_color(BLUE_SYS)
        hero[5].set_color(RED_POLE)
        hero.move_to(UP * 1.12)

        # Soft hairline pill halo behind hero formula (ultra-subtle)
        hero_glow = RoundedRectangle(
            width=hero.width + 1.10, height=hero.height + 0.78, corner_radius=0.28,
            fill_color=BLUE_SYS, fill_opacity=0.042,
            stroke_color=BLUE_SYS, stroke_width=1.0, stroke_opacity=0.20,
        ).move_to(hero)
        self.add(hero_glow, hero)

        # Delicate warm gold accent line
        divider = Line(LEFT * 3.8, RIGHT * 3.8, stroke_width=1.25, color=GOLD_CORE, stroke_opacity=0.52)
        divider.move_to(UP * 0.04)
        self.add(divider)

        # Main title in warm literary LXGW WenKai
        title = zh_text("强迫响应法", font_size=94, color=WHITE_SOFT, font=ZH_FONT)
        title.move_to(DOWN * 1.04)

        # Subtitle in warm gold, refined light stroke
        subtitle = zh_text(
            "微分算子法上位替代  ·  解微分方程最快简单方法",
            font_size=30,
            color=GOLD_CORE,
            font=ZH_FONT,
            weight="LIGHT",
        )
        subtitle.set_opacity(0.92)
        subtitle.move_to(DOWN * 2.18)

        # Whisper-quiet open-source attribution at bottom
        oss = zh_text(
            "3Blue1Brown Aesthetic  ·  Manim  ·  GNU AGPL-3.0",
            font_size=15,
            color=GRAY_MUTE,
            font=ZH_SANS_FONT,
        )
        oss.set_opacity(0.72)
        oss.move_to(DOWN * 3.06)

        self.add(title, subtitle, oss)
