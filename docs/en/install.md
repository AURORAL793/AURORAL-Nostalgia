English | [简体中文](../install.md)

# Installation & Usage · ComfyUI

This guide uses ComfyUI as the example. 极光旧梦 (AURORAL Nostalgia) is a **Krea 2 base model** LoRA and cannot be used with SDXL / SD1.5 / Flux or any other base model.

## 1. Prepare the base model and dependencies

| Component | File name (example) | Location |
| --- | --- | --- |
| Base model | `krea2_turbo_nvfp4.safetensors` | `ComfyUI/models/diffusion_models/` |
| Text encoder | `qwen3vl_4b_fp8_scaled.safetensors` | `ComfyUI/models/text_encoders/` |
| VAE | `qwen_image_vae.safetensors` | `ComfyUI/models/vae/` |
| **This LoRA** | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors` (ASCII file name downloaded from the Release: `krea2_auroraNostalgia-AURORAL-1.1.safetensors`; contents are identical) | `ComfyUI/models/loras/` |

After putting the LoRA into `models/loras/` (subdirectories are allowed, e.g. `models/loras/Krea 2 models/`), click refresh on the ComfyUI page and it will appear in the LoRA dropdown.

> You can also use the full-precision raw bf16 Krea 2 base model: results are more complete than with the Turbo / quantized base, but the weights need adjusting accordingly (see section 4).

## 2. Workflow nodes

Minimal runnable workflow (buildable with ComfyUI's default nodes):

```text
UNETLoader(krea2_turbo_nvfp4)
   └─ LoraLoaderModelOnly(krea2_auroraNostalgia-…-1.1, strength_model = 1.0)
          └─ KSampler(model = ↑)

CLIPLoader(qwen3vl_4b_fp8_scaled, type = krea2)
   └─ CLIPTextEncode(long positive paragraph prompt)   ─┐
   └─ CLIPTextEncode(negative left empty)              ─┼─ KSampler(positive / negative)
                                                       │
EmptyLatentImage(1536×864 etc.)                    ───┘

VAELoader(qwen_image_vae)
   └─ VAEDecode(KSampler.samples, vae)
          └─ SaveImage
```

Key points:

- Use the **LoraLoaderModelOnly** node for the LoRA (this LoRA contains only DiT weights, with no text-encoder modules).
- Attach only **one** tier file per LoRA node; do not attach rank128 and rank64 at the same time.
- Leave the negative prompt **empty** (do not put `worst quality` or the like); the style is carried by the long positive paragraph.

## 3. Sampling parameters

| Parameter | Value |
| --- | --- |
| `strength_model` | **1.0** (design strength) or **1.3 – 1.5** (stronger glow; the official sample images use 1.5) |
| Steps `steps` | 8 – 10 (10 recommended) |
| `cfg` | **1.0** (the Turbo base model requires 1.0; raising it causes overexposure) |
| Sampler / scheduler | `euler` / `simple`, or `dpmpp_2m` / `simple` |
| Resolution | short side from **1024**: 1536×864, 1088×1920, 1024×1024 and 1824×1024 all work |
| Batch size | start at 1; for batch generation use the rank64 / rank32 tiers |

## 4. How to adjust the weight

- **1.0**: design strength. Lighting and image quality improve clearly, and the content is unaffected. Start here for everyday use.
- **1.3 – 1.5**: bloom, light specks and the film feel are noticeably heavier; the official gallery sample images use 1.5.
- **Below 0.8**: the effect fades quickly; not recommended.
- On quantized / Turbo base models the effect is slightly weaker than on the full-precision raw bf16 base; raise the weight by 0.1–0.2 to compensate.
- Above 1.5, very soft, low-detail scenes trade micro-detail for atmosphere; drop back to 1.0–1.2 if you want the texture back.

## 5. VRAM and tiers

All four tiers can be downloaded directly from this repository's Release (see the [README download table](../../README.en.md#download)). If GitHub is slow from mainland China, use the hf-mirror mirror: `https://hf-mirror.com/wangyunf/AURORAL-Nostalgia/resolve/main/<filename>`.

| Tier | Size | Suitable for |
| --- | --- | --- |
| rank128 | 872 MB | 8 GB VRAM and above, large images / close-ups |
| rank64 | 436 MB | everyday generation, a balance of VRAM and quality |
| rank32 | 218 MB | around 6 GB VRAM, batch generation |
| rank16 | 109 MB | very low VRAM, drafts and composition tests |

All four tiers have the same intensity; set `strength_model` to 1.0 for every one of them. If rank32 feels too faint, raise it to 1.05–1.1.

## 6. Using it together with other LoRAs

- You can chain other LoRAs (e.g. art-style / character LoRAs), but **do not stack the total weight too high**: 极光旧梦 (AURORAL Nostalgia) at 1.0 plus another LoRA at around 0.6 is a common starting point.
- 极光旧梦 (AURORAL Nostalgia) is a "light and texture" layer, so it is best placed **late in the chain** (art style / character first, then light).
- Stacking several style LoRAs dilutes them; if the output turns grey or mushy, lower the other LoRAs' weights first.

## 7. Generation checklist

- [ ] Is the face swallowed by shadow? → Add the fixed fill-light sentence at the end of the prompt (see [prompt-guide.md](prompt-guide.md))
- [ ] Is it overexposed? → Check that CFG is 1.0
- [ ] Is the style not obvious? → Remove the stacked style words from the prompt and raise the weight to 1.3–1.5
- [ ] Does the outfit drift? → Switch to v1.1
- [ ] Do letters / watermarks appear in the image? → Add `text, watermark, signature, letters` to the negative prompt
