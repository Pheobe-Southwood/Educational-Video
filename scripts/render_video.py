#!/usr/bin/env python3
"""Parallel Manim renderer for Cover + all 16 scenes (S01–S16).

Usage:
  python3 scripts/render_video.py --quality high --workers 4   # 1080p 60fps
  python3 scripts/render_video.py --quality low --workers 4    # 480p 15fps quick preview
  python3 scripts/render_video.py --scenes S04 S13             # Re-render specific scenes
  python3 scripts/render_video.py --cover-only
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
OUT_DIR = ROOT / "output"
BUILD_DIR = ROOT / "build"
SCENES_OUT = BUILD_DIR / "rendered_scenes"

SCENE_SPECS: list[tuple[str, str, str]] = [
    ("S01", "forced_response.scenes.prologue", "S01_Intro"),
    ("S02", "forced_response.scenes.prologue", "S02_Title"),
    ("S03", "forced_response.scenes.part0_system_fn", "S03_Concept"),
    ("S04", "forced_response.scenes.part0_system_fn", "S04_SystemFunctionMorph"),
    ("S05", "forced_response.scenes.part0_system_fn", "S05_Ex0Pause"),
    ("S06", "forced_response.scenes.part0_system_fn", "S06_Ex0Solution"),
    ("S07", "forced_response.scenes.case1_exists", "S07_Case1Intro"),
    ("S08", "forced_response.scenes.case1_exists", "S08_Case1Rule"),
    ("S09", "forced_response.scenes.case1_exists", "S09_Ex1Solve"),
    ("S10", "forced_response.scenes.case1_exists", "S10_Practice1"),
    ("S11", "forced_response.scenes.case2_pole", "S11_Case2Conflict"),
    ("S12", "forced_response.scenes.case2_pole", "S12_PoleOrder"),
    ("S13", "forced_response.scenes.case2_pole", "S13_CoverSubMultiply"),
    ("S14", "forced_response.scenes.case2_pole", "S14_Practice2"),
    ("S15", "forced_response.scenes.epilogue", "S15_Teaser"),
    ("S16", "forced_response.scenes.epilogue", "S16_Answers"),
]

QUALITY_FLAGS = {
    "low": ("-ql", "480p15"),
    "medium": ("-qm", "720p30"),
    "high": ("-qh", "1080p60"),
}


def render_cover() -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_DIR)
    cover_file = SRC_DIR / "forced_response" / "cover.py"
    cmd = [
        sys.executable, "-m", "manim",
        "-qh", "-s", "--format", "png",
        "--media_dir", str(BUILD_DIR / "manim_media"),
        "-o", "forced_response_p1_cover",
        str(cover_file),
        "CoverScene",
    ]
    print("[COVER] Rendering 1920x1080 cover PNG ...")
    subprocess.run(cmd, cwd=str(ROOT), env=env, check=True)
    # Locate generated PNG
    matches = sorted(
        (BUILD_DIR / "manim_media" / "images").rglob("forced_response_p1_cover*.png"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    if not matches:
        raise FileNotFoundError("Cover PNG not found after rendering.")
    dest = OUT_DIR / "forced_response_p1_cover.png"
    shutil.copy2(matches[0], dest)
    print(f"[COVER] Saved {dest} ({dest.stat().st_size // 1024} KB)")
    return dest


def render_one_scene(args: tuple[str, str, str, str]) -> tuple[str, float, str]:
    sid, module_name, cls_name, quality = args
    q_flag, q_dir = QUALITY_FLAGS[quality]
    t0 = time.time()
    SCENES_OUT.mkdir(parents=True, exist_ok=True)

    module_rel = module_name.replace(".", "/") + ".py"
    py_file = SRC_DIR / module_rel
    env = os.environ.copy()
    env["PYTHONPATH"] = str(SRC_DIR)

    # Isolate media_dir per scene to avoid parallel TeX lock contention!
    scene_media = BUILD_DIR / "manim_media_scenes" / sid
    scene_media.mkdir(parents=True, exist_ok=True)

    cmd = [
        sys.executable, "-m", "manim",
        q_flag,
        "--media_dir", str(scene_media),
        "-o", sid,
        str(py_file),
        cls_name,
    ]
    res = subprocess.run(cmd, cwd=str(ROOT), env=env, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(
            f"Scene {sid} ({cls_name}) failed!\nSTDOUT:\n{res.stdout[-1500:]}\nSTDERR:\n{res.stderr[-2500:]}"
        )

    matches = sorted(
        scene_media.rglob(f"{sid}.mp4"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    if not matches:
        raise FileNotFoundError(f"Rendered mp4 for {sid} not found in {scene_media}")
    dest = SCENES_OUT / f"{sid}.mp4"
    shutil.copy2(matches[0], dest)
    dt = time.time() - t0
    return sid, dt, str(dest)


def concat_scenes(out_mp4: Path, fps: int) -> None:
    concat_list = BUILD_DIR / "concat_list.txt"
    lines = []
    for sid, _, _ in SCENE_SPECS:
        p = SCENES_OUT / f"{sid}.mp4"
        if not p.exists():
            raise FileNotFoundError(f"Missing rendered scene {p}")
        lines.append(f"file '{p.resolve()}'\n")
    concat_list.write_text("".join(lines), encoding="utf-8")

    print(f"[CONCAT] Concatenating 16 scenes -> {out_mp4} ({fps} fps) ...")
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "warning",
            "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c:v", "libx264", "-preset", "medium", "-crf", "17",
            "-pix_fmt", "yuv420p", "-r", str(fps),
            "-movflags", "+faststart",
            str(out_mp4),
        ],
        check=True,
    )
    print(f"[CONCAT] Done: {out_mp4} ({out_mp4.stat().st_size / 1e6:.2f} MB)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quality", default="high", choices=["low", "medium", "high"])
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--scenes", nargs="*", help="Subset of scene IDs, e.g. S04 S13")
    parser.add_argument("--cover-only", action="store_true")
    parser.add_argument("--skip-cover", action="store_true")
    parser.add_argument("--no-concat", action="store_true")
    args = parser.parse_args()

    if not args.skip_cover:
        # Render cover cleanly before parallel jobs (also warms up LaTeX cache!)
        render_cover()
        if args.cover_only:
            return

    selected = SCENE_SPECS
    if args.scenes:
        want = set(args.scenes)
        selected = [s for s in SCENE_SPECS if s[0] in want]

    t_all = time.time()
    print(f"[RENDER] Rendering {len(selected)} scenes at quality={args.quality} with {args.workers} workers ...")
    tasks = [(sid, mod, cls, args.quality) for sid, mod, cls in selected]

    with ProcessPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = {pool.submit(render_one_scene, t): t[0] for t in tasks}
        for fut in as_completed(futs):
            sid, dt, path = fut.result()
            print(f"  ✓ {sid} finished in {dt:.1f}s -> {Path(path).name}")

    print(f"[RENDER] All requested scenes finished in {time.time() - t_all:.1f}s")

    if not args.no_concat and not args.scenes:
        fps = {"low": 15, "medium": 30, "high": 60}[args.quality]
        concat_scenes(BUILD_DIR / "video_raw.mp4", fps=fps)


if __name__ == "__main__":
    main()
