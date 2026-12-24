"""Episode-aware timing loader reading <EPISODE_DIR>/build/timing.json."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List


@dataclass
class SegmentTiming:
    id: str
    start: float
    end: float
    duration: float
    text: str
    caption: str


@dataclass
class SceneTiming:
    scene_id: str
    global_start: float
    duration: float
    segments: List[SegmentTiming]

    def seg(self, seg_id: str) -> SegmentTiming:
        for s in self.segments:
            if s.id == seg_id:
                return s
        raise KeyError(f"Segment {seg_id!r} not found in scene {self.scene_id!r}")


_CACHE: Dict[str, Dict[str, SceneTiming]] = {}


def get_episode_timing_path() -> Path:
    ep_dir = os.environ.get("EPISODE_DIR", "").strip()
    if not ep_dir:
        raise RuntimeError("EPISODE_DIR environment variable is not set!")
    return Path(ep_dir) / "build" / "timing.json"


def load_all_timings(path: Path | None = None) -> Dict[str, SceneTiming]:
    resolved = (path or get_episode_timing_path()).resolve()
    key = str(resolved)
    if key in _CACHE:
        return _CACHE[key]
    if not resolved.exists():
        raise FileNotFoundError(f"Timing file not found at {resolved}.")
    raw = json.loads(resolved.read_text(encoding="utf-8"))
    result: Dict[str, SceneTiming] = {}
    for sc in raw["scenes"]:
        segs = [
            SegmentTiming(
                id=s["id"],
                start=float(s["start"]),
                end=float(s["end"]),
                duration=float(s["duration"]),
                text=s["text"],
                caption=s.get("caption", s["text"]),
            )
            for s in sc["segments"]
        ]
        result[sc["scene_id"]] = SceneTiming(
            scene_id=sc["scene_id"],
            global_start=float(sc["global_start"]),
            duration=float(sc["duration"]),
            segments=segs,
        )
    _CACHE[key] = result
    return result


def get_scene_timing(scene_id: str) -> SceneTiming:
    return load_all_timings()[scene_id]
