English | [简体中文](../versions.md)

# Version Comparison · v1.0 / v1.1 / v1.2

## The whole picture in one table

| | **v1.0** | **v1.1** (recommended) | v1.2 (Civitai paid) |
| --- | --- | --- | --- |
| Release | 2026-10-14 | 2026-10-25 | 2026-12-01 |
| Style range | Anime ↔ realistic dual style | Anime ↔ realistic dual style | Semi-realistic locked, single style |
| Outfit drift | Noticeable (see below) | **Fixed** | Style locked on top of the fixed version |
| Photographic lighting | Basic | Window light / god rays / warm desk-lamp light / backlight rims more defined | Same as v1.1 |
| Recommended weight | 1.0 (or 1.3–1.5) | 1.0 (or 1.3–1.5) | 1.0 (0.8 tighter / 1.2 stronger) |
| File tiers | 128 / 64 / 32 / 16 | 128 / 64 / 32 / 16 | 128 / 64 / 32 / 16 |
| Availability | This repository's Release | This repository's Release | <https://civitai.com/models/3001800> |

## What v1.1 changed compared with v1.0

### 1. Outfit drift fixed

With "white shirt + skirt"-type prompts, v1.0 tends to draw the outfit as Japanese school-uniform elements (sailor collar / pleated skirt / thigh-high socks).

**Same prompt, same seed, three comparison groups:**

| Group | v1.0 | v1.1 |
| --- | --- | --- |
| Group 1 | School-uniform elements appear | Plain shirt collar + naturally draped long skirt |
| Group 2 | School-uniform elements appear | Plain shirt collar + naturally draped long skirt |
| Group 3 | School-uniform elements appear | Plain shirt collar + naturally draped long skirt |
| Result | 3 / 3 affected | 0 / 3 affected |

### 2. Stronger photographic lighting

In the new sample images (8–10 steps, CFG 1.0, 1024 px short side, weight 1.5), window light, god rays, warm desk-lamp light and backlit rims have clearer layering and film texture than in v1.0, and the images feel more finished.

### 3. Vintage colour and light-shadow layering retuned

The overall character and usage stay the same: no trigger word, weight 1.0 or 1.3–1.5.

## What v1.2 is

v1.2 is the "**semi-realistic locked**" variant of v1.1: dual style is no longer supported, and no matter whether the prompt pushes toward the anime end or the realistic end, the image is pulled back to a middle state (thick paint + cinematic light + softened detail).

**Why this version exists:** semi-realistic is itself the fusion of the "anime + realistic" two styles; v1.2 fixes this fusion state and turns it into one stable output tier.

**Same prompt, same seed, measured:**

| Prompt direction | v1.1 | v1.2 |
| --- | --- | --- |
| Anime-leaning (cel shading / flat colors) | Flat cel lineart, bright and clean | Thick-paint semi-realistic, heavier light and shadow, with depth of field and volumetric light |
| Realistic-leaning (photograph / skin texture) | Clean realistic portrait, fine skin | Cinematic thick paint, more visible brushwork, softer detail |
| Neutral prompt | Both land semi-realistic | Thicker, more broken light specks, deeper colour |

**How to choose:**

- Want a wide subject range, with both anime and realistic working → **v1.1**
- Want a stable semi-realistic cinematic feel and no repeated style-weight tuning → v1.2

Migrating from v1.1 to v1.2: the prompt skeleton can be copied as-is, but it is recommended to replace `anime / flat colors` in the style section with `painterly / semi-realistic / cinematic`, which works more smoothly.

## Which version should I use?

- **New images** → v1.1
- **Reproducing old images generated with v1.0 before 2026-10-25** → v1.0 (same seed, same tier, same prompt)
- Note: v1.0 and v1.1 have different weights, so **do not mix tiers across versions** (v1.0 rank64 ≠ v1.1 rank64).

## Tier (rank) notes

Within the same version, the four files have identical content and usage; only the LoRA rank differs. **All four tiers can be downloaded directly from this repository's Release:**

| Tier | v1.0 retained energy | v1.1 retained energy | Size | Release file name |
| --- | --- | --- | --- | --- |
| rank128 | 100% (full) | 100% (full) | 872 MB | `krea2_auroraNostalgia-AURORAL-1.{0,1}.safetensors` |
| rank64 | 96.0% | 95.6% | 436 MB | `…_rank64_svd.safetensors` |
| rank32 | 91.4% | 90.2% | 218 MB | `…_rank32_svd.safetensors` |
| rank16 | 87.1% | 85.3% | 109 MB | `…_rank16_svd.safetensors` |

Full file names and SHA-256: see [checksums.md](checksums.md).

The smaller tiers are SVD low-rank truncations (Eckart–Young optimal approximation, keeping the dominant directions by singular value) — **not layer deletion, not channel deletion** — so the main stylistic character (vintage colour, film grain, light) is fully retained. Measured differences in style statistics from the original tier (colour / saturation / contrast / brightness / frequency-domain detail) are smaller than the normal variation from changing one seed with the same file.

- Load only one file; do not attach several tiers at the same time.
- Changing tiers with the same seed produces a different composition (different weights → sampling trajectories diverge); this is normal diffusion-model behaviour, not an error.
- To reproduce a particular old image, use the file that generated it.
