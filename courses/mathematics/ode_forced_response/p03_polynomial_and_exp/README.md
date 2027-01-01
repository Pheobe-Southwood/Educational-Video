# 强迫响应法 · P3（多项式与指数混合激励）

> **多项式与指数混合激励 · 泰勒展开一招通解**

![封面预览](assets/cover_preview.png)

![关键分镜预览](assets/scenes_preview.png)

---

## v3.1 定稿下载（`1920×1080` · `60fps` · `09:51` · 无 BGM）

前往 [`rendered-media` 分支](https://github.com/Pheobe-Southwood/Educational-Video/tree/rendered-media) 直接下载：
- [forced_response_p3_1080p60.mp4](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p3_1080p60.mp4)（**成片版 · 43.8 MB**：`mimo-v2.5-tts` `冰糖` 女声 `0.96x` + 无底框墨色逐字字幕）
- [forced_response_p3_1080p60_softsub.mp4](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p3_1080p60_softsub.mp4)（**纯净软字幕版 · 36.4 MB**：无硬字幕 + 内置中文软字幕轨）
- [forced_response_p3_cover.png](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p3_cover.png)（1920×1080 封面图）
- [forced_response_p3.srt](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p3.srt)（独立零漂移逐字字幕）

## 本集结构与文档

- 原始脚本：[script.md](script.md)
- 自动生成时间轴：[timing_sheet.md](timing_sheet.md)
- 全系列统一规范：[../../../../docs/DESIGN_SPEC.md](../../../../docs/DESIGN_SPEC.md)
- 一键构建：`bash build.sh`（产物输出至本集 `output/` 目录）

## 本集要点与核心题解

1. **前两期回顾（修正笔误）**：一页总结指数、`e^{kx}\cos\beta x`、`e^{kx}\sin\beta x` 及极点口诀（`遮·代·乘 xᵐ/m!`，`sin` 在 `Im[ ]` 内操作）。
2. **核心方法（泰勒展开替换，非极点）**：对 $H(s)$ 在 $s=s_0$ 处做泰勒展开，将 $(s-s_0)^k$ 替换为 $P_n^{(k)}(x)$，整体乘 $e^{s_0 x}$，直到求导为 $0$ 为止（纯多项式令 $s_0=0$）。
3. **核心题解**：
   - `[例 1]` $y'' - 2y' + y = x^2 e^{2x} \implies y^* = (x^2 - 4x + 6)e^{2x}$
   - `[例 2]` $y'' - y' + y = x$（纯一次式推荐待定系数法）$\implies y^* = x + 1$
   - `[练一练]` $y'' - y = x^2 + 1$（纯多项式，$s_0 = 0$，含片尾完整口播讲解）$\implies y^* = -x^2 - 3$
