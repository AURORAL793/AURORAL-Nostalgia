# Usage (English)

AURORAL Nostalgia · 极光旧梦 — a Krea 2 LoRA that adds a cinematic light pass and a vintage film grade without touching subject or composition.

## Files

| Version | File (release name) | Size | SHA-256 |
| --- | --- | --- | --- |
| v1.1 | `krea2_auroraNostalgia-AURORAL-1.1.safetensors` | 914,160,680 B | `3E25BACBDF7754DCDEF750B16A79C76C1C095E7593C1DECAC9B0C8B8B5353238` |
| v1.0 | `krea2_auroraNostalgia-AURORAL-1.0.safetensors` | 914,160,720 B | `8E0A3C3145FBFC0E012E495F8A37D61A938151F35BE6D899C658092C106FBC7C` |

Release assets use ASCII names because GitHub replaces non-ASCII characters and parentheses with dots; the bytes are identical to the Civitai originals (`krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors`). Rename after download if you prefer the original name.

Both are the full rank128 weights. rank64 / 32 / 16 tiers are available on the [Civitai model page](https://civitai.com/models/3001800).

## Requirements

| Component | Example file | Folder |
| --- | --- | --- |
| Base model | `krea2_turbo_nvfp4.safetensors` | `ComfyUI/models/diffusion_models/` |
| Text encoder | `qwen3vl_4b_fp8_scaled.safetensors` | `ComfyUI/models/text_encoders/` |
| VAE | `qwen_image_vae.safetensors` | `ComfyUI/models/vae/` |
| This LoRA | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors` | `ComfyUI/models/loras/` |

## Workflow

```text
UNETLoader(krea2_turbo_nvfp4)
   └─ LoraLoaderModelOnly(this LoRA, strength_model = 1.0)
          └─ KSampler

CLIPLoader(qwen3vl_4b_fp8_scaled, type = krea2) → CLIPTextEncode (positive / negative) → KSampler
EmptyLatentImage → KSampler
VAELoader(qwen_image_vae) → VAEDecode → SaveImage
```

Use `LoraLoaderModelOnly` (the LoRA contains DiT weights only). Load one rank file at a time. Leave the negative prompt empty.

## Sampling

| Setting | Value |
| --- | --- |
| `strength_model` | 1.0 (designed) or 1.3–1.5 (stronger glow; gallery at 1.5) |
| Steps | 8–10 |
| CFG | **1.0** — Turbo checkpoints overexpose above it |
| Sampler / scheduler | `euler` / `simple` (or `dpmpp_2m` / `simple`) |
| Resolution | 1024 px on the short side (1536×864, 1088×1920, 1824×1024, …) |
| Negative prompt | empty |

On quantized / Turbo checkpoints the effect is slightly weaker than on the raw bf16 base — raise strength by 0.1–0.2.

## Prompting

Long-form description beats tag soup. Six sections, in order:

1. **Subject** — people, hair, outfit, props, expression, eyes
2. **Framing** — shot size, angle, lens feel
3. **Light** — soft frontal key + rim light
4. **Background** — environment, depth layers
5. **Colour** — warm/cool separation, saturation
6. **Style** — medium + brushwork + texture (the LoRA responds strongest here)

`cel shading / flat colors` leans anime; `photograph / skin texture` leans realistic; `painterly / semi-realistic / cinematic` lands semi-realistic.

Always finish with a face-light clause:

```text
soft even frontal fill light on the face, both eyes clearly lit and visible, no shadow crossing the face
```

Full prompt examples: [prompt-guide.md](prompt-guide.md) (Chinese) and `examples/README.md`.

## Version choice

- **v1.1** — recommended for new images. Fixes the outfit drift of v1.0 and strengthens photographic light.
- **v1.0** — kept for reproducing images generated before 2026-10-25.
- **v1.2** — paid variant on Civitai that locks the semi-realistic look. Not distributed here.

Do not mix rank tiers across versions (v1.0 rank64 ≠ v1.1 rank64).

## License

Commercial output, remixing, merging and commissions are allowed. Reselling or unauthorised redistribution of the model file is not. See [LICENSE.md](../LICENSE.md).
