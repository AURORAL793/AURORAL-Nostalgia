# 更新日志 · CHANGELOG

[English](#english) ｜ 简体中文

AURORAL Nostalgia · 极光旧梦（Krea 2 LoRA）

## v1.1 — 2026-10-25

定向优化版，双风格保持不变。**日常出图推荐此版。**

- **修复服饰偏移**：v1.0 在「白衬衫 + 裙子」类提示词下，服装容易漂成日式校服元素（水手领 / 百褶裙 / 过膝袜）。同提示词、同种子三组对照：v1.0 三组全部出现，v1.1 三组均为普通衬衫领 + 自然垂坠长裙，零校服元素。
- **摄影光感更强**：窗光、丁达尔光柱、台灯暖光、逆光轮廓的层次与胶片质感比 v1.0 更明确（样图 8–10 步、CFG 1.0、短边 1024、权重 1.5）。
- **复古色彩 / 光影层次 / 服装细节重新调校。**
- 风格气质与用法不变：无需触发词，权重 1.0（设计强度）或 1.3–1.5（光效更浓）。
- 新增 rank64 / rank32 / rank16 轻量档（SVD 低秩截断）。

## v1.0 — 2026-10-14

首个公开版本。

- 给动漫 / 半写实画面加电影感光照 + 复古胶片调，双风格（cel shading ↔ photograph）。
- 提供 rank128 完整权重与 rank64 / rank32 / rank16 轻量档。
- 已知问题：特定服装提示词下存在服饰偏移（见 v1.1 修复）。

## v1.2 — 2026-12-01（不在本仓库分发）

v1.1 的「锁定半写实」变体，Civitai 付费版本（1000 Buzz）。

- 把半写实这一档固定下来：无论提示词往动漫端还是写实端推，画面都会被拉回中间态（厚涂 + 电影光 + 柔化细节）。
- 权重建议 1.0（0.8 更收敛，1.2 更浓）。
- 与 v1.1 的提示词骨架可照抄，但风格段建议把 `anime / flat colors` 换成 `painterly / semi-realistic / cinematic`。
- 下载：<https://civitai.com/models/3001800>

---

## English

AURORAL Nostalgia (极光旧梦) — Krea 2 LoRA.

### v1.1 — 2026-10-25

Targeted optimisation; the dual-style range is unchanged. **Recommended for everyday use.**

- **Outfit drift fixed**: v1.0 could drift plain "white shirt + skirt" prompts into Japanese school-uniform elements (sailor collar, pleated skirt, thigh-high socks). Same prompts, same seeds, three pairs: v1.0 showed them 3/3, v1.1 0/3.
- **Stronger photographic light**: clearer window light, god rays, practical lamps and rim light with more film-like depth than v1.0 (samples at 8–10 steps, CFG 1.0, 1024 px short side, strength 1.5).
- **Vintage colour, light layering and outfit detail retuned.**
- Same mood and usage: no trigger word, strength 1.0 (designed) or 1.3–1.5 (stronger glow).
- Adds rank64 / rank32 / rank16 tiers (SVD low-rank truncation).

### v1.0 — 2026-10-14

First public release.

- Cinematic light pass + vintage film grade for anime / semi-realistic images, dual-style (cel shading ↔ photograph).
- Ships the full rank128 weights plus rank64 / rank32 / rank16 tiers.
- Known issue: outfit drift on certain clothing prompts (fixed in v1.1).

### v1.2 — 2026-12-01 (not distributed here)

v1.1's "locked semi-realistic" variant; paid on Civitai (1000 Buzz).

- Locks the semi-realistic landing point: whether you push the prompt toward anime or photography, the image is pulled back to the middle (painterly + cinematic light + softened detail).
- Suggested strength 1.0 (0.8 more restrained, 1.2 stronger).
- The v1.1 prompt skeleton carries over; swap the style section's `anime / flat colors` for `painterly / semi-realistic / cinematic`.
- Download: <https://civitai.com/models/3001800>
