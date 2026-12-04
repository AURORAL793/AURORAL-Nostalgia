# 示例图 · Samples

[English](#english) ｜ 简体中文

示例图均为本 LoRA 在 Krea 2 Turbo 上的实际出图，压缩为 JPG 便于在仓库内浏览；原始 PNG 与生成参数（提示词 / 种子 / 权重）可在 [Civitai 模型页](https://civitai.com/models/3001800) 打开对应样图查看。

| 文件 | 内容 | 参数摘要 |
| --- | --- | --- |
| `compare-side-by-side.jpg` | **v1.0（左）vs v1.1（右）** 同提示词、同种子对照 | 1824×1024，seed 20261025，10 步，CFG 1.0，权重 1.5 |
| `compare-v1.0.jpg` | v1.0 单独 | 同上 |
| `compare-v1.1.jpg` | v1.1 单独 | 同上 |
| `v1.1-portrait-window-light.jpg` | 竖版人像 · 窗光 | 权重 1.0–1.5 |
| `v1.1-landscape-aurora-snow.jpg` | 横版场景 · 极光雪原 | 权重 1.0–1.5 |
| `v1.1-interior-morning.jpg` | 室内 · 窗边晨光 | 权重 1.0–1.5 |

对照图使用的提示词（可直接复制到 ComfyUI）：

```text
1 girl, long messy white hair with dark blue inner streaks, wide-brimmed dark hat with red ribbon, round monocle and tinted glasses, white collared shirt with red bowtie, holding a long smoking pipe, serene expression, soft blue eyes, close-up portrait, slight low angle, shallow depth of field, soft even frontal face lighting, rim lighting on hair, dark moody background, misty smoke, magical atmosphere, cool blue and purple tones with warm pink skin undertones, anime illustration, painterly thick brushstrokes, semi-realistic, cinematic, film grain, highly detailed, soft even frontal fill light on the face, both eyes clearly lit and visible, bright clear facial features, no shadow crossing the face, no chiaroscuro half-face shadow
```

两张对照图的唯一差别是挂载的 LoRA 文件（v1.0 / v1.1），其余参数完全相同。

---

## English

All samples are real outputs of this LoRA on Krea 2 Turbo, re-encoded as JPG for in-repo viewing. The original PNGs with full generation data (prompt / seed / strength) are available on the [Civitai model page](https://civitai.com/models/3001800) — open any sample to read its settings.

| File | Content | Settings summary |
| --- | --- | --- |
| `compare-side-by-side.jpg` | **v1.0 (left) vs v1.1 (right)**, same prompt and seed | 1824×1024, seed 20261025, 10 steps, CFG 1.0, strength 1.5 |
| `compare-v1.0.jpg` | v1.0 alone | same as above |
| `compare-v1.1.jpg` | v1.1 alone | same as above |
| `v1.1-portrait-window-light.jpg` | portrait, window light | strength 1.0–1.5 |
| `v1.1-landscape-aurora-snow.jpg` | landscape, aurora snow | strength 1.0–1.5 |
| `v1.1-interior-morning.jpg` | interior, morning window light | strength 1.0–1.5 |

The comparison prompt (copy-paste ready for ComfyUI) is the block above.

The only difference between the two comparison images is the mounted LoRA file (v1.0 / v1.1); every other setting is identical.
