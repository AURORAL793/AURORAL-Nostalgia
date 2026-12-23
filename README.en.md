# AURORAL Nostalgia · 极光旧梦

> **Krea 2 lighting LoRA** ｜ cinematic light + vintage film grade ｜ no trigger word ｜ subject and composition untouched

[![Civitai](https://img.shields.io/badge/Civitai-AURORAL%20Nostalgia-1971c2)](https://civitai.com/models/3001800)
[![Krea 2](https://img.shields.io/badge/Base%20Model-Krea%202-7048e8)](https://civitai.com/models/3001800)
[![Version](https://img.shields.io/badge/Latest%20free-v1.1-2f9e44)](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/tag/v1.1)

[AURORAL Nostalgia](https://civitai.com/models/3001800) does not change the characters or the composition of your image — it changes **how the light falls on it**: warm directional light, golden rim light, soft bloom, richer mid-tone transitions, finished with a fine analogue grain. It works on anime, semi-realistic and photorealistic portraits alike — write `cel shading` and it leans anime, write `photograph` and it leans photography.

![v1.0 (left) vs v1.1 (right), same prompt and seed](examples/compare-side-by-side.jpg)

*Same prompt, same seed (20261025), same settings — the only difference is the LoRA version: v1.0 on the left, v1.1 on the right.*

## Download

| Version | Released | What it is | Download |
| --- | --- | --- | --- |
| **v1.1** (recommended) | 2026-10-25 | Dual-style; fixes v1.0's outfit drift, stronger photographic lighting | **[⬇ Download v1.1](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/tag/v1.1)** |
| **v1.0** | 2026-10-14 | First dual-style release (kept for reproducing older images) | **[⬇ Download v1.0](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/tag/v1.0)** |

Each version ships **4 rank tiers** (identical usage, different LoRA rank — **load one file only**):

| Version | Tier | Release file | Size | Direct link |
| --- | --- | --- | --- | --- |
| **v1.1** | rank128 (full, gallery samples) | `krea2_auroraNostalgia-AURORAL-1.1.safetensors` | 872 MB | [⬇](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/download/v1.1/krea2_auroraNostalgia-AURORAL-1.1.safetensors) |
| v1.1 | rank64 | `krea2_auroraNostalgia-AURORAL-1.1_rank64_svd.safetensors` | 436 MB | [⬇](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/download/v1.1/krea2_auroraNostalgia-AURORAL-1.1_rank64_svd.safetensors) |
| v1.1 | rank32 | `krea2_auroraNostalgia-AURORAL-1.1_rank32_svd.safetensors` | 218 MB | [⬇](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/download/v1.1/krea2_auroraNostalgia-AURORAL-1.1_rank32_svd.safetensors) |
| v1.1 | rank16 | `krea2_auroraNostalgia-AURORAL-1.1_rank16_svd.safetensors` | 109 MB | [⬇](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/download/v1.1/krea2_auroraNostalgia-AURORAL-1.1_rank16_svd.safetensors) |
| **v1.0** | rank128 (full) | `krea2_auroraNostalgia-AURORAL-1.0.safetensors` | 872 MB | [⬇](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/download/v1.0/krea2_auroraNostalgia-AURORAL-1.0.safetensors) |
| v1.0 | rank64 | `krea2_auroraNostalgia-AURORAL-1.0_rank64_svd.safetensors` | 436 MB | [⬇](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/download/v1.0/krea2_auroraNostalgia-AURORAL-1.0_rank64_svd.safetensors) |
| v1.0 | rank32 | `krea2_auroraNostalgia-AURORAL-1.0_rank32_svd.safetensors` | 218 MB | [⬇](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/download/v1.0/krea2_auroraNostalgia-AURORAL-1.0_rank32_svd.safetensors) |
| v1.0 | rank16 | `krea2_auroraNostalgia-AURORAL-1.0_rank16_svd.safetensors` | 109 MB | [⬇](https://github.com/AURORAL793/AURORAL-Nostalgia/releases/download/v1.0/krea2_auroraNostalgia-AURORAL-1.0_rank16_svd.safetensors) |

**Which tier?** rank128 for large images / close-ups; rank64 for everyday use (visually near-identical); rank32 for low VRAM / batches; rank16 for drafts. All four have the same strength — set `strength_model` to 1.0. Full SHA-256 and verification guide: [docs/en/checksums.md](docs/en/checksums.md).

> GitHub replaces non-ASCII characters and parentheses in release asset names with `.`, so the releases use ASCII filenames. The bytes are **identical** to the Civitai originals (SHA-256 verified one by one). Rename after download if you prefer the original `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors`.

**China mirror · Hugging Face / hf-mirror**: all 8 files are mirrored to <https://huggingface.co/wangyunf/AURORAL-Nostalgia>. The mirror keeps the **original Civitai filenames** (with the Chinese name 「极光旧梦」). In mainland China, swap the domain for `hf-mirror.com`, e.g.:

```text
https://hf-mirror.com/wangyunf/AURORAL-Nostalgia/resolve/main/krea2_auroraNostalgia%28%E6%9E%81%E5%85%89%E6%97%A7%E6%A2%A6%29-AURORAL-1.1.safetensors
```

(Browsers/downloaders encode the Chinese characters automatically; you can also copy a filename from the HF page and append it to `resolve/main/`. GitHub Release files keep the ASCII names — the bytes are identical.)

## v1.3 — free since 2026-12-23

v1.3: outfit / split-face lighting fixes and cleaner, more orderly image quality (the lighting issues come from the base model; v1.3 mitigates them). **Free for everyone since 2026-12-23** — all four tiers are available.

- v1.3 repo (docs + downloads): [GitHub AURORAL-Nostalgia-v1.3](https://github.com/AURORAL793/AURORAL-Nostalgia-v1.3) ｜ [Hugging Face](https://huggingface.co/wangyunf/AURORAL-Nostalgia-v1.3)
- v1.3 Release: <https://github.com/AURORAL793/AURORAL-Nostalgia-v1.3/releases/tag/v1.3>
- Civitai version page: <https://civitai.com/models/3001800?modelVersionId=3518667>
- v1.1 tutorial (Bilibili, Chinese): <https://www.bilibili.com/video/BV15zk9zeEpU/>

## Buy v1.2 (paid)

v1.0 / v1.1 / v1.3 are free. v1.2 is the paid version — the same channels are listed on every platform:

- **Civitai**: <https://civitai.com/models/3001800> (1000 Buzz)
- **Store (recommended)**: <https://auroral.wsells.com/> (Alipay / WeChat Pay, easier file delivery)
- **Xiaohongshu / RED (search "云霄天宫")**: <https://xhslink.com/o/4DNdcv0H70L>
- **Taobao**: <https://item.taobao.com/item.htm?ft=t&id=1107022692561>
- **Direct from the author**: message [@qingjiubenqing](https://civitai.com/user/qingjiubenqing) on Civitai, or QQ / email 1907927628@qq.com

Prices follow each listing; all channels deliver the same v1.2 files (identical SHA-256).

## Video tutorial

- Bilibili (Chinese, beginner-friendly ComfyUI walkthrough): [极光旧梦 1.1 使用教程](https://www.bilibili.com/video/BV15zk9zeEpU/) — by 小飞在摸鱼；it shows the whole path from installing the LoRA to your first image.

## Quick start

1. Drop the `.safetensors` into `ComfyUI/models/loras/` (subfolders are fine), then refresh the list.
2. Base model **Krea 2 Turbo**: `krea2_turbo_nvfp4`; text encoder `qwen3vl_4b_fp8_scaled` (`type = krea2`); VAE `qwen_image_vae`.
3. A single **LoraLoaderModelOnly** node is enough (this LoRA only contains DiT weights), `strength_model = 1.0`.
4. Sampler **euler / simple**, **10 steps**, **CFG 1.0**, **1024 px** on the short side; leave the negative prompt empty.

> Keep CFG at 1.0 — Turbo checkpoints overexpose above it.

## Recommended settings

| Setting | Value | Notes |
| --- | --- | --- |
| Strength `strength_model` | **1.0** | Designed strength; full content, natural light |
| Strength (stronger glow) | **1.3 – 1.5** | Gallery samples use 1.5; more bloom and film character |
| Steps | 8 – 10 | Turbo checkpoint |
| CFG | 1.0 | Do not raise |
| Sampler / scheduler | euler / simple (or dpmpp_2m / simple) | — |
| Resolution | 1024 px short side and up | Common: 1536×864, 1088×1920, 1024×1024 |
| Negative prompt | empty | The look comes from a long positive prompt |

On Turbo / quantized checkpoints the effect is a little weaker than on the full-precision raw bf16 base — raise strength by 0.1–0.2 if needed.

## How to write prompts

This is a **long-form description** LoRA, not a tag-stacking one. Six sections, in order:

1. **Subject** — people, hair, outfit, accessories, props, expression, eyes (short comma-separated phrases)
2. **Framing** — shot size + angle + lens feel
3. **Light** — soft frontal key + rim light
4. **Background** — environment elements, depth layers
5. **Colour** — warm/cool separation, saturation tendency
6. **Style** — medium + brushwork + texture (this is where the LoRA pulls hardest)

Finish with a face-light clause to keep the face out of shadow:

```text
soft even frontal fill light on the face, both eyes clearly lit and visible, no shadow crossing the face
```

Full template, copy-paste examples and negative prompts: [docs/en/prompt-guide.md](docs/en/prompt-guide.md).

## Which version

| | v1.0 | v1.1 |
| --- | --- | --- |
| Style range | anime ↔ photorealistic dual-style | anime ↔ photorealistic dual-style (same) |
| Outfit drift | plain "white shirt + skirt" drifts into Japanese school-uniform elements | **Fixed** — 3/3 → 0/3 in same-prompt same-seed tests |
| Photographic light | baseline | clearer window light, god rays, practical lamps, rim light |
| Use for | reproducing older images (around 2026-10-14) | everyday new images |

> **What about v1.2?** v1.2 is v1.1's "locked semi-realistic" variant (no dual-style). It is available on Civitai for 1000 Buzz and is not distributed here. Pick v1.0 / v1.1 for range, v1.2 for a stable semi-realistic cinematic look.

## Rank tiers

Each version ships four tiers with identical usage — only the LoRA rank (size / detail retention) differs. **Load one file, never several at once:**

| Tier | Size | Notes |
| --- | --- | --- |
| rank128 | 872 MB | Full weights, included in this repo; best for large images / close-ups |
| rank64 | 436 MB | Everyday pick, half the size, visually near-identical |
| rank32 | 218 MB | Low VRAM / batch generation, slightly softer detail |
| rank16 | 109 MB | Smallest, style skeleton, for drafts |

The smaller tiers are SVD truncations (Eckart–Young optimal approximation), not layer or channel removal, so the signature look is preserved. Switching tiers needs no parameter changes; reusing a seed with another tier gives a different composition — normal diffusion behaviour.

## Repository layout

```text
├─ README.md              Chinese README
├─ README.en.md           this file
├─ CHANGELOG.md           version history (bilingual)
├─ LICENSE.md             license
├─ docs/                  Chinese docs
│  ├─ install.md          installation & ComfyUI workflow settings
│  ├─ prompt-guide.md     six-section prompt structure & examples
│  ├─ versions.md         detailed v1.0 / v1.1 / v1.2 differences
│  ├─ faq.md              FAQ & troubleshooting
│  └─ checksums.md        SHA-256 table & verification
├─ docs/en/               English docs (mirror of docs/)
│  ├─ install.md
│  ├─ prompt-guide.md
│  ├─ versions.md
│  ├─ faq.md
│  ├─ checksums.md
│  └─ usage.md
├─ examples/              samples (v1.0 vs v1.1 same prompt)
└─ tools/verify.py        one-command SHA-256 verification
```

## License

- **Allowed**: commercial images, remixing, merging, commission work
- **Not allowed**: reselling the model file; unauthorised redistribution to other platforms / drives / repositories
- Official distribution channels: the [Civitai model page](https://civitai.com/models/3001800) and this repository's Releases only

See [LICENSE.md](LICENSE.md).

## Links

- Civitai model page: <https://civitai.com/models/3001800>
- Author profile: <https://civitai.com/user/qingjiubenqing>
- Issues: <https://github.com/AURORAL793/AURORAL-Nostalgia/issues>

---

[简体中文](README.md) ｜ **English**
