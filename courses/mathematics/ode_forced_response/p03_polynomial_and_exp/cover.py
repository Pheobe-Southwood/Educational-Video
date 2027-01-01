"""Cover thumbnail scene (1920x1080) — Warm Cream Paper Editorial Edition (P3)."""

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
    """Museum-grade 1920x1080 warm cream paper cover thumbnail for P3."""

    def construct(self) -> None:
        self.camera.background_color = BG_COLOR

        bg_path = ensure_bg_vignette("bg_cream_cover_1080p.png", glow_strength=0.05)
        bg = ImageMobject(str(bg_path))
        bg.stretch_to_fit_width(config.frame_width + 0.04)
        bg.stretch_to_fit_height(config.frame_height + 0.04)
        bg.move_to(ORIGIN)
        self.add(bg)

        # Whisper-light manuscript formulas in outer corners (~6-8% opacity)
        bg_formulas = [
            (r"H(s_0) + H'(s_0)(s-s_0) + \cdots", [-4.35, 2.55, 0], 21, 0.080),
            (r"P_2(x) = x^2 + 1", [4.85, 2.50, 0], 23, 0.080),
            (r"y'' - 2y' + y = x^2 e^{2x}", [-4.95, -0.32, 0], 21, 0.072),
            (r"(s-s_0)^k \mapsto P_n^{(k)}(x)", [5.00, -0.28, 0], 22, 0.076),
            (r"s_0 = 0 \implies e^{0\cdot x} = 1", [-4.05, 3.28, 0], 19, 0.064),
            (r"H''(s_0)/2!", [4.45, 3.28, 0], 21, 0.064),
            (r"y^* = ax + b", [-4.85, -2.75, 0], 23, 0.068),
            (r"y^* = (x^2 - 4x + 6)e^{2x}", [4.55, -2.75, 0], 20, 0.068),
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
        ep_txt = zh_text("微分方程 · P3", font_size=20, color=GRAY_SUB, font=ZH_SANS_FONT, weight="MEDIUM")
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
            r"P_n(x)e^{s_0 x}",
            r"\;\longrightarrow\;",
            r"e^{s_0 x}",
            r"\sum_{k=0}^{n}",
            r"\frac{H^{(k)}(s_0)}{k!}",
            r"P_n^{(k)}(x)",
            font_size=40,
        )
        hero[0].set_color(BLUE_SYS)
        hero[1].set_color(INK_PRIMARY)
        hero[2].set_color(RED_POLE)
        hero[3].set_color(INK_PRIMARY)
        hero[4].set_color(RED_POLE)
        hero[5].set_color(GOLD_CORE)
        hero[6].set_color(BLUE_SYS)
        hero[7].set_color(GOLD_CORE)
        hero.move_to(UP * 1.12)

        hero_shadow = RoundedRectangle(
            width=hero.width + 0.96, height=hero.height + 0.68, corner_radius=0.26,
            fill_color="#CFC3AB", fill_opacity=0.38, stroke_width=0,
        ).move_to(hero).shift(DOWN * 0.08 + RIGHT * 0.06)
        hero_card = RoundedRectangle(
            width=hero.width + 0.96, height=hero.height + 0.68, corner_radius=0.26,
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
            "多项式与指数混合激励  ·  泰勒展开一招通解",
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
