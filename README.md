# 强迫响应法 · P1（米黄纸面 v2.0 · 开源数学视频）

> **微分算子法上位替代 · 用两句话轻松求解大部分二阶常系数非齐次微分方程**

本仓库包含《强迫响应法 · P1》**v2.0 米黄纸面版**的完整 Manim 源码、小米最新 **MiMo-V2.5-TTS（`mimo-v2.5-tts`）** 自然女声配音脚本、零漂移音画/字幕对齐管线、封面生成源码与一键复现流程，全套项目采用 **GNU Affero General Public License v3.0（AGPL-3.0-only）** 完全开源。

![封面预览](assets/cover_preview.png)

![关键分镜预览](assets/scenes_preview.png)

> **直接下载 v2.0 成品（1080p 60fps · 米黄纸面 · MiMo 茉莉女声 · 无 BGM · 46px 零漂移字幕）**：
> 前往 [`rendered-media` 分支](https://github.com/Pheobe-Southwood/Educational-Video/tree/rendered-media) 直接下载：
> - [成片版（MiMo 女声 + 46px 精致字幕，28.8 MB）](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_1080p60.mp4)
> - [纯净软字幕版（无硬字幕、内置中文软字幕轨，29.1 MB）](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_1080p60_softsub.mp4)
> - [1920×1080 米黄纸面封面图](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_cover.png) · [独立零漂移 SRT 字幕](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1.srt)

---

## v2.0 重大升级

- **米黄纸面编辑部美学（`#F5EEDB`）**：柔和宣纸径向渐变与微颗粒质感（零色带），搭配高对比深炭墨色（`#1F242B`）、普鲁士蓝（`#145E85`）、朱砂红（`#C0392B`）、琥珀黄（`#A86B00`）与松石绿（`#217044`）。
- **小米最新 MiMo-V2.5-TTS 自然女声，移除 BGM**：默认使用 `mimo-v2.5-tts` 预置中文女声 **`茉莉`**（亦支持 `--voice 冰糖`），配合自然语言口吻指导；默认纯净人声讲解，无任何背景音乐。
- **46px 大字号短句字幕 + 绝对零漂移对齐**：拆分为短意群字幕，`mux_final.py` 读取每个已渲染 `Sxx.mp4` 的真实 `ffprobe` 时长逐镜拼接音频并生成 SRT/ASS，累计漂移 `0.000s`。
- **可视化与对应关系全面强化**：
  - `S03`：荧光笔高亮底色 + 持久概念标签（`二阶` / `常系数` / `非齐次`）
  - `S04`：左侧实时点亮的「算子替换表」
  - `S06`：题目每一项垂直拉出同色虚线一一对应分母各项
  - `S08`：`输入 eˢ⁰ˣ → 代入求值 H(s₀) → 特解输出` 直观框图
  - `S09`：`s₀ = −1` 分裂双轨迹飞入 `H(s)` 的两个 `s` 槽位
  - `S11 / S12`：真实 **`|H(s)|` 极点渐近线曲线图**与**一阶 vs 二阶极点陡峭度对比图**
  - `S13`：三段高亮进度条（`① 遮` → `② 代` → `③ 乘 xᵐ/m!`）+ 宣纸斜线「已遮挡」遮罩

---

## 一键复现

```bash
pip install -r requirements.txt
python3 scripts/download_fonts.py          # 下载霞鹜文楷（SIL OFL-1.1）
export MIMO_API_KEY="your_mimo_api_key"    # 从小米 MiMo 平台获取
bash scripts/build_all.sh high 4           # 合成茉莉女声 + 渲染 1080p60 + 零漂移封装
```

> 切换为另一预置女声 `冰糖`：`MIMO_VOICE=冰糖 bash scripts/build_all.sh high 4`。  
> 完整精确时间轴见 [docs/timing_sheet.md](docs/timing_sheet.md)，原始分镜脚本见 [docs/script.md](docs/script.md)。

---

## 开源协议与署名

- 本项目源码、构建脚本与渲染产物基于 **GNU Affero General Public License v3.0（AGPL-3.0-only）** 开源，详见 [LICENSE](LICENSE)。
- 数学排版使用 Computer Modern（LPPL），中文默认字体 **霞鹜文楷 / LXGW WenKai**（SIL OFL-1.1）与 **Noto Sans/Serif CJK SC**（SIL OFL-1.1），渲染引擎为 **Manim Community Edition**（MIT）。
