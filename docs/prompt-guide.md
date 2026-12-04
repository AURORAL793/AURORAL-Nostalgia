# 提示词指南 · 六段结构

[English](en/prompt-guide.md) ｜ 简体中文

极光旧梦是「**长段落驱动**」型 LoRA：写得越像一段具体的画面描述，它发力越稳；堆砌风格 tag 反而会稀释它。

## 六段结构（顺序不要乱）

| 段 | 写什么 | 示例 |
| --- | --- | --- |
| ① 主体 | 人数、发色 / 发饰、服装、配饰、道具、表情、眼神 | `1 girl, long messy white hair with dark blue inner streaks, white collared shirt with red bowtie, serene expression, soft blue eyes` |
| ② 镜头 | 景别 + 角度 + 焦段感 | `close-up portrait, slight low angle, shallow depth of field` |
| ③ 光线 | 正面柔光 + 轮廓光 | `soft even frontal face lighting, rim lighting on hair` |
| ④ 背景 | 环境元素、远近层次 | `dark moody background, misty smoke, magical atmosphere` |
| ⑤ 色调 | 冷暖分离、饱和倾向 | `cool blue and purple tones with warm pink skin undertones` |
| ⑥ 风格 | 媒介 + 笔触 + 质感（LoRA 在这一段发力最猛） | `anime illustration, painterly thick brushstrokes, semi-realistic, cinematic, film grain, highly detailed` |

> 风格段决定落点：写 `cel shading / flat colors` 偏动漫赛璐璐；写 `photograph / skin texture` 偏写实摄影；写 `painterly / semi-realistic / cinematic` 落在半写实。

## 结尾固定补光句（强烈建议）

面部吃阴影是光影类 LoRA 最常见的问题。每条提示词结尾加上这一句，正面补光基本稳定：

```text
soft even frontal fill light on the face, both eyes clearly lit and visible, bright clear facial features, no shadow crossing the face, no chiaroscuro half-face shadow
```

## 可直接抄的示例（半写实）

> 1 girl, long messy white hair with dark blue inner streaks, wide-brimmed dark hat with red ribbon, round monocle and tinted glasses, white collared shirt with red bowtie, holding a long smoking pipe, serene expression, soft blue eyes, close-up portrait, slight low angle, shallow depth of field, soft even frontal face lighting, rim lighting on hair, dark moody background, misty smoke, magical atmosphere, cool blue and purple tones with warm pink skin undertones, anime illustration, painterly thick brushstrokes, semi-realistic, cinematic, film grain, highly detailed, soft even frontal fill light on the face, both eyes clearly lit and visible, bright clear facial features, no shadow crossing the face, no chiaroscuro half-face shadow

对应参数（与官方样图一致）：

| 参数 | 值 |
| --- | --- |
| 底模 | `krea2_turbo_nvfp4` |
| LoRA 权重 | 1.5 |
| 分辨率 | 1824 × 1024 |
| 种子 | 20261025 |
| 步数 / CFG | 10 / 1.0 |
| 采样器 | euler + simple |

## 同结构换成其他风格

**动漫向**（把第 ⑥ 段换掉）：

```text
anime illustration, cel shading, flat colors, clean lineart, soft bloom, film grain
```

**写实向**：

```text
photograph, realistic skin texture, 85mm lens, natural window light, film grain, kodak portra
```

**复古胶片向**：

```text
analog photograph, vintage film grade, kodak gold, warm highlights, slight halation, soft grain
```

## 负向提示词

默认留空。出现下列情况时按需加：

| 情况 | 建议加入负向 |
| --- | --- |
| 画面出现字母 / 水印 | `text, watermark, signature, letters, logo` |
| 人脸吃阴影、半边黑 | `harsh shadow, chiaroscuro, dramatic side lighting, dark face` |
| 想压掉日式校服元素 | `sailor collar, pleated skirt, thigh-high socks, school uniform` |
| 画面过曝 / 碎光 | `overexposed, blown highlights, bloom explosion` |

## 常见写法误区

1. **只写 tag 不写句子**：`1girl, masterpiece, best quality, 8k` 这类写法对这个 LoRA 几乎无效。
2. **风格词堆太多**：`anime, illustration, painting, watercolor, oil painting` 同时出现会互相冲淡，选一个。
3. **不写光线段**：光影 LoRA 最吃这一段的明确指令。
4. **忘了补光句**：脸部阴影十有八九是这个原因。
5. **短提示词**：太短的提示词里触发词偶发被画成字母，加负向即可。
