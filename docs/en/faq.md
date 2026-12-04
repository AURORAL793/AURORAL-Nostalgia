English | [简体中文](../faq.md)

# FAQ

## Downloads and files

### The download is very slow / it broke off halfway. What should I do?

The direct download links of GitHub Releases support resuming. Click "Resume" again in your browser or download manager (IDM, aria2, etc.); you do not need to start over.

### How can I make sure the file is not corrupted?

After downloading, verify the SHA-256 and compare it with [checksums.md](checksums.md). One-command verification:

```bash
python tools/verify.py "download folder"
```

### What if the downloaded hash does not match?

1. Make sure you did not download a different version or tier (the hashes of v1.0 and v1.1, and of rank128 and rank64, all differ);
2. Delete the file and download it again (a resumed download can leave a truncated file);
3. Re-download from the [Civitai model page](https://civitai.com/models/3001800).

### Where do the files go?

`ComfyUI/models/loras/`; subdirectories are supported. After placing them, refresh the ComfyUI interface and they will appear in the LoRA dropdown list.

### Can it be used with SDXL / SD1.5 / Flux?

No. 极光旧梦 (AURORAL Nostalgia) is a **Krea 2** LoRA and must be paired with a Krea 2 base model.

## Generation results

### The effect is not obvious / it looks like the LoRA was not loaded

- Is the weight below 1.0? Use **1.0** first; for a clear effect use **1.3–1.5**.
- Are there many style words stacked in the prompt? Remove them and switch to content + light descriptions.
- Is the base model a quantized version? Quantized / Turbo base models are slightly weaker than the full-precision raw bf16 base; raise the weight by 0.1–0.2.
- Did you chain the LoRA with another style LoRA so that they dilute each other?

### The image is overexposed / highlights are smeared together

- **Is CFG 1.0?** A Turbo base model overexposes when CFG is above 1.0; this is the most common cause.
- Lower the weight to 1.0–1.2.
- Add to the negative prompt: `overexposed, blown highlights`.

### Half of the face is in shadow / the eyes are not lit

Always add this at the end of the prompt:

```text
soft even frontal fill light on the face, both eyes clearly lit and visible, no shadow crossing the face
```

### A white shirt + skirt always comes out as a school uniform

Use **v1.1**; this is the problem v1.1 was made to fix. If it still happens, add to the negative prompt: `sailor collar, pleated skirt, thigh-high socks, school uniform`.

### Letters / watermarks / strange text appear in the image

Occasional with short prompts. Add to the negative prompt: `text, watermark, signature, letters, logo`.

### With the same seed, changing the tier completely changes the composition

This is normal. Different tiers have different weights → the sampling trajectory diverges, so the images must differ. To reproduce an image, use the original file.

### At weight 1.5 the details become mushy / too soft

A high weight trades micro-detail for atmosphere (bloom, broken light specks). Lower the weight to 1.0–1.2.

### I want a heavier film feel / a heavier vintage colour

- Raise the weight to 1.3–1.5;
- Add to the style section `analog photograph, vintage film grade, kodak gold, halation, film grain`;
- Switch to v1.2 (semi-realistic locked, paid version on Civitai).

## VRAM and performance

### Not enough VRAM / generation is very slow

Switch to a smaller tier: rank64 (436 MB) → rank32 (218 MB) → rank16 (109 MB); the intensity does not change, and `strength_model` is still 1.0. Running rank128 on 8 GB VRAM is fine; around 6 GB, rank32 is recommended.

### Can I attach rank128 and rank64 at the same time?

No. Attach only one, otherwise the effects stack and become too strong.

## Licensing

### Can it be used commercially?

Yes. Commercial generation, commissions and merging / modifying the model are all allowed; see [LICENSE.md](../../LICENSE.md).

### Can I upload the model file to a cloud drive to share it?

No. Unauthorised redistribution of the model file (including renaming, packaging, or bundling it into integration packs) is prohibited. The only official channels are Civitai and this repository's Release.

### Can I merge it into my own model?

Yes; merging / distillation is allowed as long as you credit the source; but the merged model should not be distributed as if it were the original 极光旧梦 (AURORAL Nostalgia).
