#!/usr/bin/env python3
"""Download open-source LXGW WenKai (SIL OFL-1.1) fonts into shared/assets/fonts/."""

from __future__ import annotations

import json
import subprocess
import urllib.request
from pathlib import Path

FONT_DIR = Path(__file__).resolve().parents[1] / "assets" / "fonts"
USER_FONT_DIR = Path.home() / ".local" / "share" / "fonts"


def main() -> None:
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    USER_FONT_DIR.mkdir(parents=True, exist_ok=True)

    wanted = {"LXGWWenKai-Regular.ttf", "LXGWWenKai-Light.ttf"}
    if all((FONT_DIR / w).exists() for w in wanted):
        print("LXGW WenKai fonts already present in shared/assets/fonts/.")
        return

    req = urllib.request.Request(
        "https://api.github.com/repos/lxgw/LxgwWenKai/releases/latest",
        headers={"User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        rel = json.loads(r.read().decode("utf-8"))

    for asset in rel.get("assets", []):
        name = asset["name"]
        if name in wanted:
            print(f"Downloading {name} ...")
            rq = urllib.request.Request(asset["browser_download_url"], headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(rq, timeout=90) as resp:
                data = resp.read()
            (FONT_DIR / name).write_bytes(data)
            (USER_FONT_DIR / name).write_bytes(data)

    subprocess.run(["fc-cache", "-f", str(USER_FONT_DIR)], check=False)
    print("Done installing LXGW WenKai.")


if __name__ == "__main__":
    main()
