# 教学视频统一制作与美学规范（Design Spec · v3.1 定稿）

> 本规范沉淀自《强迫响应法 · P1》多轮迭代，适用于本仓库**所有学科、所有系列、所有分集**。新开视频时请严格遵循，保证频道质感、可读性与教学清晰度高度一致。

---

## 一、 仓库目录规范（多学科 / 多系列 / 多分集）

```text
Educational-Video/
├── LICENSE                       # GNU AGPL-3.0-only
├── README.md                     # 总览与各课程索引
├── pyproject.toml
├── requirements.txt
├── docs/
│   └── DESIGN_SPEC.md            # 本规范文档
├── shared/                       # 全系列共享核心库与通用流水线
│   ├── theme.py                  # 暖米黄宣纸色彩语义、字体与缓动
│   ├── backdrop.py               # 零色带径向宣纸背景生成
│   ├── components.py             # 通用 UI 与可视化组件
│   ├── sync_scene.py             # 同步场景基类（BaseSyncedScene）
│   ├── timing.py                 # 分集时间轴读取器
│   ├── pipeline.py               # 通用构建入口：audio / render / mux / all
│   └── scripts/
│       └── download_fonts.py     # 下载霞鹜文楷（SIL OFL-1.1）
└── courses/
    └── <subject>/                # 学科：mathematics / physics / signal_systems / cs ...
        └── <series>/             # 系列：例如 ode_forced_response
            └── p01_<slug>/       # 分集目录（自包含）
                ├── manim.cfg
                ├── build.sh      # 调用 python3 -m shared.pipeline all ...
                ├── README.md
                ├── script.md     # 原始分镜脚本
                ├── timing_sheet.md
                ├── narration.py  # 逐字配音、字幕与场景列表定义
                ├── cover.py      # 1920×1080 封面场景
                ├── assets/       # 仅提交轻量预览图（cover_preview.png / scenes_preview.png）
                └── scenes/       # 分镜源码（build/ 与 output/ 已 gitignore）
```

**严禁**将分集脚本、临时渲染文件、音频或散落素材堆放在仓库根目录。

---

## 二、 视觉与色彩规范（暖米黄宣纸美学）

- **画布背景**：柔和暖米黄宣纸径向渐变（中心 `#FAF5E8` → 边缘 `#EDE3CD`，基准色 `#F5EEDB`），叠加微颗粒抖动消除 8-bit 色带。
- **色彩即语义**（全系列统一，AAA 高对比度）：

| 语义角色 | 常量名 | HEX | 柔和底色（Tint） | 用途 |
| :--- | :--- | :--- | :--- | :--- |
| 主墨色 | `INK_PRIMARY` | `#1F242B` | — | 正文、等号、运算符号、无底框字幕 |
| 系统 / 主体 | `BLUE_SYS` | `#145E85` | `#DCECF4` | 方程左边、系统函数 `H(s)`、核心对象 |
| 激励 / 奇点 / 极点 | `RED_POLE` | `#C0392B` | `#F7DFDB` | 右端输入、特征值 `s₀`、致零极点、渐近线 |
| 核心规则 / 阶数 | `GOLD_CORE` | `#A86B00` | `#F5E3B8` | 定理、口诀、极点阶数 `m`、当前步骤高亮 |
| 最终结论 | `GREEN_ANS` | `#217044` | `#D9EEE1` | 最终化简答案 `y*` |
| 卡片 / 边框 | `BG_ELEVATED` / `BG_BORDER` | `#FCF9F2` / `#D8CCB4` | — | 象牙白卡片与细沙色描边 |
| 退场 / 辅助 | `GRAY_MUTE` / `GRAY_SUB` | `#8B8275` / `#575148` | — | 被忽略项、副标题、导航栏辅助字 |

- **字体搭配**：
  - 数学公式：LaTeX **Computer Modern**（LPPL）
  - 中文正文 / 标题：**霞鹜文楷 / LXGW WenKai**（SIL OFL-1.1）
  - 导航栏 / 标签 / 字幕：**Noto Sans CJK SC**（SIL OFL-1.1）
- **画质标准**：成品固定 **`1920×1080` · `60fps`**，H.264 (`crf 18`, `yuv420p`, `+faststart`)。

---

## 三、 配音规范（无 BGM · 元气清晰女声）

- **默认引擎**：小米最新 **`mimo-v2.5-tts`**（`Authorization: Bearer $MIMO_API_KEY`）
- **默认音色**：**`冰糖`**（明亮清脆的二次元少女学姐音色，基频约 `250Hz`，全片音色稳定一致）
- **风格标签**：`(活泼 清亮 甜美)` + 自然语言风格指令（元气亲切、吐字清晰、不拖沓不赶词）
- **推荐语速**：**`tempo = 0.96–1.00`**（约 `4.4–4.8` 字/秒；`1.10` 偏快，`茉莉` 偏慢偏沉）
- **BGM**：**默认不使用 BGM**，保持纯净人声讲解。
- **质量守卫**：合成阶段自动检测异常拉长音频（`dur > max(7.0, chars * 0.34)`）并自动重试；全部片段做全局统一峰值归一化（峰值 ceiling `-1.9 dBFS`）。

---

## 四、 字幕规范（逐字对应 · 无底框 · 零漂移）

- **100% 逐字对应**：字幕文案必须与口播逐字一致，**严禁意译缩写或增删词语**（仅数学符号写为规范 Unicode，如 `y''`、`s₀`、`e⁻ˣ`、`xᵐ/m!`）。
- **无灰色背景框**：使用 ASS `BorderStyle=1`，纯字印刷在米黄纸面上：
  - `PrimaryColour`：深炭墨色 `#1F242B`（`&H002B241F`）
  - `OutlineColour`：极细米黄晕边 `#F5EEDB`（`&H00DBEEF5`，`Outline=3.2`）
  - `Shadow=0`、`Bold=-1`、`Fontsize=40`、`MarginL/R=200`（防止长句碰触右下角水印）、`MarginV=32`
- **绝对零漂移**：`shared.pipeline mux` 必须读取每个已渲染 `Sxx.mp4` 的真实 `ffprobe` 时长逐镜对齐音频与字幕，禁止使用计划时长累加。

---

## 五、 节奏与教学可视化规范

- **动画节奏**：`BaseSyncedScene.ANIM_SCALE = 0.86`，`VISUAL_LEAD_IN = 0.12s`（视觉微提前引导听觉）。
- **停顿气口**：`lead_in ≈ 0.25s`，短句间 `0.14–0.20s`，重点结论后 `0.26–0.38s`，思考题留白 `2.5–3.0s`，结尾答案停留 `8–9s`。
- **可理解性红线（绝不跳过概念引入）**：
  1. 凡是首次出现核心术语（如「系统函数」「极点」「极点阶数」），**必须**给出显眼的概念定义卡片/徽章，并配合口播明确说出「这个就叫 ××」。
  2. 涉及替换或代入时，优先用**荧光笔底色（`make_marker_wash`）+ 虚线连线 / 飞行残影轨迹**，让观众一眼看清「哪一项对应哪一项」。
  3. 涉及奇点、增长率、周期性等抽象性质时，尽量配一张**极简实时曲线小图**（如 `|H(s)|` 在极点处的无穷渐近线）。
  4. 多步骤解法使用顶部**三段/多段步骤进度条（`make_step_pill_strip`）**，逐步点亮当前阶段。
  5. **曲线淡出禁忌**：对 `Axes.plot` 生成的开放曲线淡出时，必须使用 `.animate.set_stroke(opacity=...)`，**严禁**使用 `.set_opacity(...)`（会错误填充曲线内部）。
