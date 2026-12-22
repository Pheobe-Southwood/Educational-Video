"""Base scene providing frame-accurate narration timing synchronization."""

from __future__ import annotations

from manim import Scene, FadeOut, AnimationGroup
from forced_response.theme import BG_COLOR, VISUAL_LEAD_IN, ease_smooth
from forced_response.components import make_subtle_background, watermark_corner
from forced_response.timing import SceneTiming, get_scene_timing


class BaseSyncedScene(Scene):
    """Base Manim Scene synchronized precisely to build/timing.json."""

    SCENE_ID: str = ""
    SHOW_WATERMARK: bool = True

    def setup(self) -> None:
        self.camera.background_color = BG_COLOR
        self._elapsed: float = 0.0
        self.timing: SceneTiming = get_scene_timing(self.SCENE_ID)
        self._bg = make_subtle_background()
        self.add(self._bg)
        if self.SHOW_WATERMARK:
            self._wm = watermark_corner()
            self.add(self._wm)
        else:
            self._wm = None

    def play_timed(self, *animations, run_time: float = 1.0, rate_func=ease_smooth, **kwargs) -> None:
        """Play animations and advance the exact internal timeline clock."""
        rt = max(0.05, float(run_time))
        self.play(*animations, run_time=rt, rate_func=rate_func, **kwargs)
        self._elapsed += rt

    def wait_timed(self, duration: float) -> None:
        d = float(duration)
        if d > 0.015:
            self.wait(d)
            self._elapsed += d

    def wait_until(self, target_sec: float) -> None:
        """Wait until scene-relative timestamp `target_sec`."""
        gap = float(target_sec) - self._elapsed
        if gap > 0.02:
            self.wait_timed(gap)

    def cue(self, seg_id: str, lead_in: float = VISUAL_LEAD_IN) -> float:
        """Return target start timestamp for a segment with subtle visual lead-in."""
        seg = self.timing.seg(seg_id)
        return max(0.0, seg.start - lead_in)

    def wait_cue(self, seg_id: str, lead_in: float = VISUAL_LEAD_IN) -> None:
        self.wait_until(self.cue(seg_id, lead_in=lead_in))

    def fade_out_stage(self, run_time: float = 0.55) -> None:
        """Gracefully fade out everything except the subtle background & watermark."""
        keep = {self._bg}
        if self._wm is not None:
            keep.add(self._wm)
        to_remove = [m for m in list(self.mobjects) if m not in keep]
        if to_remove:
            self.play_timed(*[FadeOut(m) for m in to_remove], run_time=run_time, rate_func=ease_smooth)

    def finish_scene(self, fade_time: float = 0.50) -> None:
        """Hold calmly, fade out cleanly, and match exact scene duration."""
        end_t = self.timing.duration
        fade_start = max(self._elapsed, end_t - fade_time)
        self.wait_until(fade_start)
        remaining = max(0.08, end_t - self._elapsed)
        if fade_time > 0 and remaining >= 0.12:
            self.fade_out_stage(run_time=remaining)
        elif remaining > 0.02:
            self.wait_timed(remaining)
