"""Cover thumbnail scene (1920x1080) — Warm Cream Paper Editorial Edition (P2)."""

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
from shared.backdrop import ensure_bg_vignette
from shared.theme import (
    BG_COLOR,
    BG_ELEVATED,
    BG_BORDER,
    INK_PRIMARY,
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
    """Museum-grade 1920x1080 warm cream paper cover thumbnail for P2."""

    def construct(self) -> None:
        self.camera.background_color = BG_COLOR

        bg_path = ensure_bg_vignette("bg_cream_cover_1080p.png", glow_strength=0.05)
        bg = ImageMobject(str(bg_path))
        bg.stretch_to_fit_width(config.frame_width + 0.04)
        bg.stretch_to_fit_height(config.frame_height + 0.04)
        bg.move_to(ORIGIN)
        self.add(bg)

        # Whisper-light manuscript formulas in outer corners (~7-8% opacity)
        bg_formulas = [
            (r"e^{i\beta} = \cos\beta + i\sin\beta", [-4.65, 2.55, 0], 24, 0.085),
            (r"s_0 = k + \beta i", [4.85, 2.48, 0], 24, 0.080),
            (r"y'' + y = 8\cos 2x", [-5.15, -0.30, 0], 22, 0.072),
            (r"\frac{1}{(s-i)(s+i)}", [5.30, -0.25, 0], 24, 0.078),
            (r"\operatorname{Re}[e^{(k+\beta i)x}] = e^{kx}\cos\beta x", [-3.95, 3.28, 0], 19, 0.062),
            (r"\operatorname{Im}[e^{(k+\beta i)x}] = e^{kx}\sin\beta x", [3.95, 3.28, 0], 19, 0.062),
            (r"H(2i) = -\frac{1}{3}", [-4.75, -2.75, 0], 22, 0.068),
            (r"y^* = \operatorname{Im}\!\left[\frac{x}{2i}\cdot 2e^{ix}\right]", [4.45, -2.75, 0], 20, 0.068),
        ]
        for tex, pos, fsz, op in bg_formulas:
            m = math_tex(tex, font_size=fsz, color=BLUE_SYS).move_to(pos)
            m.set_opacity(op)
            self.add(m)

        # Delicate sepia editorial hairline frame
        frame = RoundedRectangle(
            width=13.15, height=7.08, corner_radius=0.16,
            stroke_color=BG_BORDER, stroke_width=1.2, stroke_opacity=0.88,
            fill_opacity=0,
        )
        self.add(frame)

        # Top series pill
        ep_dot = Dot(radius=0.055, color=GOLD_CORE)
        ep_txt = zh_text("微分方程 · P2", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
        ep_bar = VGroup(ep_dot, ep_txt).arrange(RIGHT, buff=0.12)
        ep_pill = RoundedRectangle(
            width=ep_bar.width + 0.44, height=ep_bar.height + 0.20, corner_radius=0.22,
            stroke_color=BG_BORDER, stroke_width=1.2, fill_color=BG_ELEVATED, fill_opacity=0.95,
        )
        ep_bar.move_to(ep_pill)
        self.add(VGroup(ep_pill, ep_bar).move_to(UP * 2.52))

        # Hero transformation formula on crisp ivory card with soft drop shadow
        hero = math_tex(
            r"y'' + ay' + by",
            r"=",
            r"e^{kx}\sin\beta x",
            r"\;\longrightarrow\;",
            r"\operatorname{Im}\!\big[",
            r"H(s_0)",
            r"\,e^{s_0 x}",
            r"\big]",
            font_size=46,
        )
        hero[0].set_color(BLUE_SYS)
        hero[1].set_color(INK_PRIMARY)
        hero[2].set_color(RED_POLE)
        hero[3].set_color(INK_PRIMARY)
        hero[4].set_color(GOLD_CORE)
        hero[5].set_color(BLUE_SYS)
        hero[6].set_color(RED_POLE)
        hero[7].set_color(GOLD_CORE)
        hero.move_to(UP * 1.12)

        hero_shadow = RoundedRectangle(
            width=hero.width + 1.05, height=hero.height + 0.80, corner_radius=0.26,
            fill_color="#CFC3AB", fill_opacity=0.38, stroke_width=0,
        ).move_to(hero).shift(DOWN * 0.08 + RIGHT * 0.06)
        hero_card = RoundedRectangle(
            width=hero.width + 1.05, height=hero.height + 0.80, corner_radius=0.26,
            fill_color=BG_ELEVATED, fill_opacity=0.96,
            stroke_color=BG_BORDER, stroke_width=1.4,
        ).move_to(hero)
        self.add(hero_shadow, hero_card, hero)

        # Warm amber divider line
        divider = Line(LEFT * 3.8, RIGHT * 3.8, stroke_width=1.8, color=GOLD_CORE, stroke_opacity=0.72)
        divider.move_to(UP * 0.02)
        self.add(divider)

        # Main title in rich charcoal ink LXGW WenKai
        title = zh_text("强迫响应法", font_size=94, color=INK_PRIMARY, font=ZH_FONT)
        title.move_to(DOWN * 1.05)

        # Subtitle in burnished amber highlight
        subtitle = zh_text(
            "三角函数与指数混合激励  ·  欧拉公式一招统一",
            font_size=30,
            color=GOLD_CORE,
            font=ZH_FONT,
            weight="MEDIUM",
        )
        subtitle.move_to(DOWN * 2.18)

        oss = zh_text(
            "Warm Paper Edition  ·  Manim  ·  GNU AGPL-3.0",
            font_size=15,
            color=GRAY_MUTE,
            font=ZH_SANS_FONT,
        )
        oss.move_to(DOWN * 3.06)

        self.add(title, subtitle, oss)
