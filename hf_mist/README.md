---
license: other
license_name: auroral-nostalgia
license_link: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
library_name: diffusers
pipeline_tag: text-to-image
tags:
  - lora
  - krea2
  - anime
  - text-to-image
  - illustration
  - cinematic
base_model: krea2
pretty_name: AURORAL Mist 1.0 · 极光雾梦
---

# 极光雾梦 · AURORAL Mist

> 极光系列 · 二次元特调 —— 二次元画风更好、面光优化、全面光概率大幅提高

**免费（v1.0）**，四档文件已在本仓库提供。
**Free (v1.0)** — all four tiers are available in this repo.

## 文件 / Files

| 档位 | 文件（中文原名，与 Civitai 一致） | 大小 | SHA-256 |
| --- | --- | ---: | --- |
| r128（完整） | `krea2_auroraMist(极光雾梦)-AURORAL-1.0_r128.safetensors` | 872 MB | `F40201D93CFCC04D3736AEB0D6AD762CE19A9698AC7B0CFB1910B3906D67DC9E` |
| r64 | `krea2_auroraMist(极光雾梦)-AURORAL-1.0_r64.safetensors` | 436 MB | `021D50AE04BD5DBF4716E23E0B7300D2C9A8EC36D26D18B22D30F147350A876B` |
| r32 | `krea2_auroraMist(极光雾梦)-AURORAL-1.0_r32.safetensors` | 218 MB | `E0AA5ABE4FE643C04E434ABD09C352DC7D58ACE3A1340C8F243AA32B2B143AAA` |
| r16 | `krea2_auroraMist(极光雾梦)-AURORAL-1.0_r16.safetensors` | 109 MB | `14B28EAC7241201A43118447AFDC1CD7523D51F3FECA2FB59663F34717698B30` |

**推荐下载 r128（完整权重，画质最好、细节最全）；只加载一个文件，不要叠加。**
**r128 (full weights) is recommended; load exactly one file — do not stack them.**

下载 / Download：
- **Hugging Face（本仓库）**：点文件名直接下载；国内加速 <https://hf-mirror.com/wangyunf/AURORAL-Mist>
- **GitHub Release（ASCII 文件名，SHA 相同）**：<https://github.com/AURORAL793/AURORAL-Mist/releases/tag/v1.0>
- **Civitai（31 张示例图）**：<https://civitai.com/models/3093360>

## 是什么 / What it is

极光雾梦是专门为**二次元绘画**特调的极光系列模型：在画二次元画风时表现更好；同时对**人物面光**做了优化，出现「全面光」的概率大幅提高（半脸阴影、阴阳脸概率明显降低）。

A Krea 2 LoRA tuned specifically for anime / 2D illustration: better anime-style rendering and improved facial lighting — a much higher chance of even, full-face lighting.

## 和极光旧梦的区别 / vs AURORAL Nostalgia

- **极光旧梦**（AURORAL Nostalgia）：偏电影感、半写实 / 写实向，题材跨度大
- **极光雾梦**（AURORAL Mist）：极光系列的二次元特调——画二次元更好、面光更稳

**注意：极光旧梦 与 极光雾梦 不能混合使用**（不要同时加载 / 叠加两个 LoRA）。按题材二选一：写实 / 电影感用旧梦，二次元 / 日系用雾梦。
**Do not use the two together** — do not load or stack both LoRAs; pick one by subject.

## 用法 / Usage（Krea 2）

- 底模：Krea 2 Turbo `krea2_turbo_nvfp4`（或任意 Krea 2 底模）
- 文本编码器：`qwen3vl_4b`（`type=krea2`）；VAE：`qwen_image_vae`
- LoRA 节点：`LoraLoaderModelOnly`，`strength_model = 1.0`（0.8–1.5 区间微调）
- 采样器：euler / simple / 8–10 步 / CFG 1.0 / 短边 1024
- 负向提示词：留空
- 提示词：六段式长段落（主体 → 镜头 → 光线 → 背景 → 色调 → 风格）；不写触发词也能出图
- 纯二次元：风格段写 anime illustration / cel shading / clean lineart，别加 photograph 等写实词
- 面光句（可选）：`soft even frontal fill light on the face, both eyes clearly lit and visible, no shadow crossing the face`

新手教程（B 站，通用流程）：<https://www.bilibili.com/video/BV15zk9zeEpU/>

## 授权 / License

允许商用出图、二次创作、融合改模、接单交付；禁止转售 / 再分发模型文件本身。
Commercial renders, derivatives, merging and commissions allowed; resale or redistribution of the model files is not.
