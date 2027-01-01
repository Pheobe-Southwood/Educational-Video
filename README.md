# Educational-Video（AGPL-3.0 开源教学视频工作室）

> **暖米黄宣纸质感 · 3Blue1Brown 风格 · 小米 MiMo-V2.5-TTS 元气女声 · 逐字无底框零漂移字幕**

本仓库采用**多学科 / 多系列 / 多分集**的模块化 Monorepo 结构，所有课程共用 `shared/` 视觉组件、宣纸背景、配音与零漂移封装流水线，全套代码与渲染成品基于 **GNU Affero General Public License v3.0（AGPL-3.0-only）** 完全开源。

- **统一制作与美学规范**：请先阅读 [docs/DESIGN_SPEC.md](docs/DESIGN_SPEC.md)（已定稿，后续所有视频与学科统一遵循）。

---

## 目录结构

```text
Educational-Video/
├── LICENSE                       # GNU AGPL-3.0-only
├── README.md                     # 仓库总览与课程目录
├── pyproject.toml
├── requirements.txt
├── docs/
│   └── DESIGN_SPEC.md            # 全系列统一制作与美学规范（色彩/字体/配音/字幕/动画/目录）
├── shared/                       # 跨学科、跨剧集共享核心库 & 通用 CLI 流水线
│   ├── theme.py                  # 暖米黄宣纸配色、字体与缓动
│   ├── backdrop.py               # 零色带宣纸径向渐变背景
│   ├── components.py             # 导航栏、标签、法则卡、荧光笔、遮罩、步骤条、极点图
│   ├── sync_scene.py             # BaseSyncedScene（零漂移时钟 + 动画节奏缩放）
│   ├── timing.py                 # 分集时间轴读取器
│   ├── pipeline.py               # 通用入口：audio / render / mux / all
│   └── scripts/
│       └── download_fonts.py     # 下载霞鹜文楷（SIL OFL-1.1）
└── courses/
    └── mathematics/              # 学科：数学（未来可新增 physics / signal_systems / cs ...）
        └── ode_forced_response/  # 系列：微分方程 · 强迫响应法
            ├── p01_exponential_and_pole/
            ├── p02_trig_and_mixed/
            └── p03_polynomial_and_exp/
```

---

## 课程列表

| 学科 | 系列 | 分集 | 规格 | 状态与下载 |
| :--- | :--- | :--- | :--- | :--- |
| 数学 | 强迫响应法求解微分方程 | [P1 · 指数激励与极点](courses/mathematics/ode_forced_response/p01_exponential_and_pole/README.md) | `1080p60` · `05:41` · 无 BGM | [v3.1.0 下载](https://github.com/Pheobe-Southwood/Educational-Video/releases/tag/v3.1.0) |
| 数学 | 强迫响应法求解微分方程 | [P2 · 三角函数与混合激励](courses/mathematics/ode_forced_response/p02_trig_and_mixed/README.md) | `1080p60` · `08:45` · 无 BGM | [`rendered-media` 下载](https://github.com/Pheobe-Southwood/Educational-Video/tree/rendered-media) |
| 数学 | 强迫响应法求解微分方程 | [P3 · 多项式与指数混合激励](courses/mathematics/ode_forced_response/p03_polynomial_and_exp/README.md) | `1080p60` · `09:59` · 无 BGM | [`rendered-media` 下载](https://github.com/Pheobe-Southwood/Educational-Video/tree/rendered-media) |

---

## 快速开始（构建任意分集 / 新增视频）

### 1. 环境准备

```bash
pip install -r requirements.txt
python3 shared/scripts/download_fonts.py     # 下载霞鹜文楷（SIL OFL-1.1）
export MIMO_API_KEY="your_mimo_api_key"      # 从小米 MiMo 平台获取
```

### 2. 一键构建指定分集

```bash
# 方式 A：调用通用流水线
python3 -m shared.pipeline all courses/mathematics/ode_forced_response/p01_exponential_and_pole --quality high --workers 4

# 方式 B：直接运行分集目录内的 build.sh
bash courses/mathematics/ode_forced_response/p01_exponential_and_pole/build.sh
```

### 3. 新增下一集或新学科

1. 在 `courses/<subject>/<series>/` 下新建 `pXX_<slug>/`（可复制 `p01_exponential_and_pole/` 结构）。
2. 编写该集的 `narration.py`（逐字对应字幕）、`cover.py` 与 `scenes/*.py`（直接 `from shared...`）。
3. 参照 [docs/DESIGN_SPEC.md](docs/DESIGN_SPEC.md) 完成视觉抽检，运行 `python3 -m shared.pipeline all <episode_dir>` 即可输出 `1080p60` 成片。

---

## 开源协议与署名

- 项目源码、共享框架与视频成品均采用 **GNU AGPL-3.0-only** 开源，完整条款见 [LICENSE](LICENSE)。
- 数学公式排版使用 **Computer Modern**（LPPL），中文默认字体 **霞鹜文楷 / LXGW WenKai**（SIL OFL-1.1）与 **Noto Sans CJK SC**（SIL OFL-1.1），渲染引擎为 **Manim Community Edition**（MIT）。
