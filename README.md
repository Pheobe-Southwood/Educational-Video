# 强迫响应法 · P1（v3.0 米黄纸面 · 元气二次元女声版）

> **微分算子法上位替代 · 用两句话轻松求解大部分二阶常系数非齐次微分方程**

本仓库包含《强迫响应法 · P1》**v3.0 元气二次元版**的完整 Manim 源码、小米最新 **MiMo-V2.5-TTS（`mimo-v2.5-tts` · `冰糖` 音色）** 配音脚本、100% 逐字对应无底框字幕管线、封面源码与一键复现流程，基于 **GNU Affero General Public License v3.0（AGPL-3.0-only）** 完全开源。

![封面预览](assets/cover_preview.png)

![关键分镜与无底框字幕预览](assets/scenes_preview.png)

> **直接下载 v3.0 成品（1080p 60fps · `04:43` · 元气二次元女声 · 无 BGM · 无底框逐字字幕）**：
> 前往 [`rendered-media` 分支](https://github.com/Pheobe-Southwood/Educational-Video/tree/rendered-media) 直接下载：
> - [成片版（冰糖元气女声 + 无底框墨色逐字字幕，20.9 MB）](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_1080p60.mp4)
> - [纯净软字幕版（无硬字幕、内置中文软字幕轨，20.7 MB）](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_1080p60_softsub.mp4)
> - [1920×1080 米黄纸面封面图](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_cover.png) · [独立零漂移 SRT 字幕](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1.srt)

---

## v3.0 更新亮点

- **字幕与文案 100% 逐字对应**：彻底取消此前的意译精简，全部 62 句短字幕与口播逐字绑定（仅数学符号写为清晰 Unicode），并继续从真实 `ffprobe` 时长生成零漂移时间轴（累计漂移 `0.000s`）。
- **取消灰色底框**：字幕改为 `BorderStyle=1` 纯净深炭墨色粗体（`#1F242B`）+ 极细米黄描边晕圈，如同印在宣纸上的印刷字般干净通透。
- **元气二次元女声 + 整体提速**：切换至 `mimo-v2.5-tts` 预置明亮少女音色 **`冰糖`**（`(活泼 清亮 甜美)` + 二次元学姐口吻指导），叠加保音高 `atempo=1.10`、紧凑句间停顿，并将场景动画时长同步压缩至 `0.76x`，全片从 `06:47` 提速至明快流畅的 **`04:43`**。
- **无 BGM**：纯净人声讲解，清晰不抢戏。

## 一键复现

```bash
pip install -r requirements.txt
python3 scripts/download_fonts.py          # 下载霞鹜文楷（SIL OFL-1.1）
export MIMO_API_KEY="your_mimo_api_key"    # 从小米 MiMo 平台获取
bash scripts/build_all.sh high 4           # 合成冰糖女声 + 渲染 1080p60 + 无底框零漂移封装
```

完整时间轴见 [docs/timing_sheet.md](docs/timing_sheet.md)，原始脚本见 [docs/script.md](docs/script.md)。

---

## 开源协议与署名

- 项目源码、脚本与成品基于 **GNU AGPL-3.0-only** 开源，详见 [LICENSE](LICENSE)。
- 数学排版使用 Computer Modern（LPPL），中文默认字体 **霞鹜文楷 / LXGW WenKai**（SIL OFL-1.1）与 **Noto Sans CJK SC**（SIL OFL-1.1），渲染引擎为 **Manim Community Edition**（MIT）。
