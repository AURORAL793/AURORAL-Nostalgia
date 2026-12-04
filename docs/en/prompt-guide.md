English | [简体中文](../prompt-guide.md)

# Prompt Guide · Six-Section Structure

极光旧梦 (AURORAL Nostalgia) is a "**long-paragraph driven**" LoRA: the more it reads like a concrete description of a scene, the more reliably it works; piling up style tags dilutes it instead.

## Six sections (keep the order)

| Section | What to write | Example |
| --- | --- | --- |
| ① Subject | Number of people, hair colour / hair ornaments, outfit, accessories, props, expression, eyes | `1 girl, long messy white hair with dark blue inner streaks, white collared shirt with red bowtie, serene expression, soft blue eyes` |
| ② Camera | Shot size + angle + focal-length feel | `close-up portrait, slight low angle, shallow depth of field` |
| ③ Light | Soft frontal light + rim light | `soft even frontal face lighting, rim lighting on hair` |
| ④ Background | Environmental elements, foreground/background layers | `dark moody background, misty smoke, magical atmosphere` |
| ⑤ Colour | Warm/cool separation, saturation bias | `cool blue and purple tones with warm pink skin undertones` |
| ⑥ Style | Medium + brushwork + texture (the LoRA pulls hardest on this section) | `anime illustration, painterly thick brushstrokes, semi-realistic, cinematic, film grain, highly detailed` |

> The style section decides where it lands: `cel shading / flat colors` leans anime cel; `photograph / skin texture` leans realistic photography; `painterly / semi-realistic / cinematic` lands semi-realistic.

## Fixed fill-light sentence at the end (strongly recommended)

Faces falling into shadow is the most common problem with light-and-shadow LoRAs. Add this sentence to the end of every prompt and frontal fill light is basically stable:

```text
soft even frontal fill light on the face, both eyes clearly lit and visible, bright clear facial features, no shadow crossing the face, no chiaroscuro half-face shadow
```

## Ready-to-copy example (semi-realistic)

> 1 girl, long messy white hair with dark blue inner streaks, wide-brimmed dark hat with red ribbon, round monocle and tinted glasses, white collared shirt with red bowtie, holding a long smoking pipe, serene expression, soft blue eyes, close-up portrait, slight low angle, shallow depth of field, soft even frontal face lighting, rim lighting on hair, dark moody background, misty smoke, magical atmosphere, cool blue and purple tones with warm pink skin undertones, anime illustration, painterly thick brushstrokes, semi-realistic, cinematic, film grain, highly detailed, soft even frontal fill light on the face, both eyes clearly lit and visible, bright clear facial features, no shadow crossing the face, no chiaroscuro half-face shadow

Matching parameters (identical to the official sample images):

| Parameter | Value |
| --- | --- |
| Base model | `krea2_turbo_nvfp4` |
| LoRA weight | 1.5 |
| Resolution | 1824 × 1024 |
| Seed | 20261025 |
| Steps / CFG | 10 / 1.0 |
| Sampler | euler + simple |

## Same structure, other styles

**Anime-leaning** (replace section ⑥):

```text
anime illustration, cel shading, flat colors, clean lineart, soft bloom, film grain
```

**Realistic-leaning**:

```text
photograph, realistic skin texture, 85mm lens, natural window light, film grain, kodak portra
```

**Vintage film-leaning**:

```text
analog photograph, vintage film grade, kodak gold, warm highlights, slight halation, soft grain
```

## Negative prompt

Empty by default. Add as needed in the following cases:

| Case | Suggested negative additions |
| --- | --- |
| Letters / watermarks appear in the image | `text, watermark, signature, letters, logo` |
| The face falls into shadow, half of it black | `harsh shadow, chiaroscuro, dramatic side lighting, dark face` |
| Want to suppress Japanese school-uniform elements | `sailor collar, pleated skirt, thigh-high socks, school uniform` |
| Overexposed image / blown specular highlights | `overexposed, blown highlights, bloom explosion` |

## Common prompt-writing mistakes

1. **Tags only, no sentences**: writing things like `1girl, masterpiece, best quality, 8k` does almost nothing for this LoRA.
2. **Too many style words**: `anime, illustration, painting, watercolor, oil painting` appearing at the same time cancel each other out; pick one.
3. **No light section**: a light-and-shadow LoRA depends most on this clear instruction.
4. **Forgetting the fill-light sentence**: nine times out of ten this is why the face is shadowed.
5. **Short prompts**: in very short prompts the trigger phrase is occasionally drawn as letters; adding a negative prompt fixes it.
