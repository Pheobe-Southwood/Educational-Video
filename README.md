# 强迫响应法 · P1（3Blue1Brown 质感开源数学视频）

> **微分算子法上位替代 · 用两句话轻松求解大部分二阶常系数非齐次微分方程**

本仓库包含《强迫响应法 · P1》的**完整 Manim 动画源码、配音与时间轴生成脚本、原创氛围钢琴配乐合成器、封面生成源码以及一键复现构建流程**，全套项目采用 **GNU Affero General Public License v3.0（AGPL-3.0-only）** 完全开源。

![封面预览](assets/cover_preview.png)

![关键分镜预览](assets/scenes_preview.png)

> **直接下载 1080p 60fps 成片**：前往 [`rendered-media` 分支](https://github.com/Pheobe-Southwood/Educational-Video/tree/rendered-media) 直接下载：
> - [成片版（旁白 + 配乐 + 字幕，26.9 MB）](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_1080p60.mp4)
> - [纯配乐母带版（无旁白 + 软字幕，26.8 MB）](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_1080p60_dubbing.mp4)
> - [1920×1080 封面图](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1_cover.png) · [独立 SRT 字幕](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p1.srt)

---

## 视频亮点

- **严格遵循“色彩即语义”的 3Blue1Brown 深曜石黑板美学（`#0D1117`）**
  - `#58C4DD` 3B1B 蓝：方程左边、`s` 域变量、系统函数 `H(s)`
  - `#FC6255` 柔珊瑚红：方程右边指数项、特征值 `s₀`、致零极点因子
  - `#F4D03F` 暖金黄：核心公式、极点阶数 `m`、口诀「遮 · 代 · 乘 `xᵐ / m!`」
  - `#83C167` 薄荷绿：最终化简特解 `y*`
  - `#5C6370` 静谧灰：被忽略的右端项、磨砂遮罩下的极点因子
- **精致丝滑的 1080p 60fps 动效**：
  - `S04`：丝滑的算子替换与分母因式分解形变（`y'' + 2y' + y = eˣ → H(s) = 1/(s+1)²`）
  - `S08`：`s₀` 沿优雅弧线飞入 `H(s₀)` 的残影轨迹
  - `S13`：极简磨砂玻璃遮罩演示「遮 · 代 · 乘 `xᵐ/m!`」
  - 柔滑无色带径向暗角背景（NumPy 抖动生成）
- **声画精准同步**：
  - 视觉书写比口播微提前 `0.15s`，关键公式推导后留出呼吸停顿
  - 原创程序化合成的轻柔毛毡钢琴与氛围 Pad 配乐（完全无版权风险，随项目 AGPL-3.0 开源）
  - 自动生成侧链闪避（sidechain ducking）混音，同时输出：
    1. **成片版**（AI 中文旁白 + 轻柔氛围钢琴 + 精致字幕）
    2. **配音母带版**（无旁白、无硬字幕、含轻柔配乐与外挂软字幕，方便替换真人录音）

---

## 目录结构

```text
.
├── LICENSE                          # GNU AGPL-3.0 完整协议文本
├── README.md
├── pyproject.toml
├── requirements.txt
├── manim.cfg                        # 默认 1080p60 / #0D1117 配置
├── docs/
│   ├── script.md                    # 原始分镜与制作脚本
│   └── timing_sheet.md              # 自动生成的镜号时间轴表
├── scripts/
│   ├── download_fonts.py            # 下载霞鹜文楷（SIL OFL-1.1）
│   ├── build_audio.py               # 语音合成 + timing.json + SRT 字幕生成
│   ├── build_bgm.py                 # 原创毛毡钢琴与氛围 Pad 合成器 + 轻柔滴答音效
│   ├── render_video.py              # 并行渲染封面与全部 16 个 Manim 场景
│   ├── mux_final.py                 # 侧链闪避混音 + 字幕压制 + 双版本输出
│   └── build_all.sh                 # 一键复现构建脚本
└── src/forced_response/
    ├── theme.py                     # 色彩语义、字体与缓动曲线
    ├── backdrop.py                  # 零色带径向暗角背景生成器
    ├── components.py                # 导航栏、法则卡片、磨砂遮罩、进度条等组件
    ├── timing.py                    # 音画帧级同步读取器
    ├── cover.py                     # 1920×1080 极简封面场景
    └── scenes/
        ├── base.py                  # 同步场景基类
        ├── prologue.py              # S01–S02 序幕
        ├── part0_system_fn.py       # S03–S06 系统函数与例 0
        ├── case1_exists.py          # S07–S10 情况一（H(s₀) 存在）
        ├── case2_pole.py            # S11–S14 情况二（极点阶数与遮代乘）
        └── epilogue.py              # S15–S16 下集预告与参考答案
```

---

## 环境要求与一键复现

### 1. 系统依赖（Ubuntu / Debian 示例）

```bash
sudo apt-get update
sudo apt-get install -y \
  ffmpeg libcairo2-dev libpango1.0-dev pkg-config python3-dev \
  build-essential dvisvgm \
  texlive-xetex texlive-latex-base texlive-latex-recommended \
  texlive-latex-extra texlive-science texlive-fonts-recommended \
  texlive-lang-chinese fonts-noto-cjk
```

### 2. Python 依赖与字体

```bash
pip install -r requirements.txt
python3 scripts/download_fonts.py   # 下载开源字体霞鹜文楷（SIL OFL-1.1）
```

### 3. 一键生成完整成片（1080p 60fps）

```bash
bash scripts/build_all.sh high 3
```

产物位于 `output/`：
- `forced_response_p1_1080p60.mp4`：完整成片（旁白 + 配乐 + 字幕）
- `forced_response_p1_1080p60_dubbing.mp4`：纯配乐母带版（无旁白、无硬字幕、内置软字幕轨）
- `forced_response_p1.srt`：独立 SRT 字幕文件
- `forced_response_p1_cover.png`：1920×1080 封面图

> **如何替换为你自己的录音？**  
> 将分镜干声按 `docs/timing_sheet.md` 中的镜号或 `scripts/build_audio.py` 对应的 `seg_id` 放入 `build/vo_segments/`（或直接替换 `build/vo_full.wav`），再运行 `python3 scripts/mux_final.py` 即可重新自动混音与闪避压制。

---

## 分镜目录

完整精确时间轴见 [docs/timing_sheet.md](docs/timing_sheet.md)，原始脚本见 [docs/script.md](docs/script.md)。

- **序幕**：`S01` 引言 · `S02` 强迫响应法简介
- **第零部分**：`S03` 概念界定 · `S04` 系统函数形变 · `S05` 例 0 留白 · `S06` 例 0 解析
- **情况一**（`H(s₀)` 存在）：`S07` 例 1 第一步 · `S08` 核心法则 · `S09` 例 1 代入 · `S10` 练一练 1
- **情况二**（`H(s₀)` 不存在）：`S11` 矛盾暴露 · `S12` 极点阶数 · `S13` 遮·代·乘演示 · `S14` 练一练 2
- **结尾**：`S15` 下集预告 · `S16` 两题参考答案

---

## 开源协议与署名

- 本项目源码、构建脚本、原创程序化配乐与渲染产物基于 **GNU Affero General Public License v3.0（AGPL-3.0-only）** 开源，完整条款见 [LICENSE](LICENSE)。
- 数学公式排版使用 Computer Modern（LPPL），中文默认字体 **霞鹜文楷 / LXGW WenKai**（SIL OFL-1.1）与 **Noto Sans/Serif CJK SC**（SIL OFL-1.1），渲染引擎为 **Manim Community Edition**（MIT）。
