# 强迫响应法 · P2（三角函数与混合激励）

> **三角函数与指数混合激励 · 欧拉公式一招统一**

![封面预览](assets/cover_preview.png)

![关键分镜预览](assets/scenes_preview.png)

---

## v3.1 定稿下载（`1920×1080` · `60fps` · `08:45` · 无 BGM）

前往 [`rendered-media` 分支](https://github.com/Pheobe-Southwood/Educational-Video/tree/rendered-media) 直接下载：
- [forced_response_p2_1080p60.mp4](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p2_1080p60.mp4)（**成片版**：`mimo-v2.5-tts` `冰糖` 女声 `0.96x` + 无底框墨色逐字字幕）
- [forced_response_p2_1080p60_softsub.mp4](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p2_1080p60_softsub.mp4)（**纯净软字幕版**：无硬字幕 + 内置中文软字幕轨）
- [forced_response_p2_cover.png](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p2_cover.png)（1920×1080 封面图）
- [forced_response_p2.srt](https://github.com/Pheobe-Southwood/Educational-Video/raw/rendered-media/forced_response_p2.srt)（独立零漂移逐字字幕）

## 本集结构与文档

- 原始脚本：[script.md](script.md)
- 自动生成时间轴：[timing_sheet.md](timing_sheet.md)
- 全系列统一规范：[../../../../docs/DESIGN_SPEC.md](../../../../docs/DESIGN_SPEC.md)
- 一键构建：`bash build.sh`（产物输出至本集 `output/` 目录）

## 本集要点与核心题解

1. **复变基础速补**：明确定义实部 $\operatorname{Re}[a+bi]=a$ 与虚部 $\operatorname{Im}[a+bi]=b$（强调虚部不带 $i$），结合单位圆动画讲解欧拉公式 $e^{i\beta}=\cos\beta+i\sin\beta$ 及两条常用推论（`k=0` 处理纯三角函数）。
2. **情况一（$H(s_0)$ 存在）**：
   - `[例 2]` $y''+y=8\cos 2x \implies y^*=-\frac{8}{3}\cos 2x$
   - `[练一练 1]` $y''-2y'=e^x\cos 2x \implies y^*=-\frac{1}{5}e^x\cos 2x$
3. **情况二（复数极点，在 $\operatorname{Re}[\cdot]$ / $\operatorname{Im}[\cdot]$ 内遮代乘）**：
   - `[例 3]` $y''+y=2\sin x \implies H(s)=\frac{1}{(s-i)(s+i)}$，$s_0=i$ 为一阶极点（配复平面 $s$ 域极点图）$\implies y^*=-x\cos x$
   - `[练一练 2]` $y''-2y'+5y=4e^x\sin 2x \implies y^*=-xe^x\cos 2x$
4. **附录**：欧拉常用推论证明与两道练习题完整解答。
