---
license: other
license_name: auroral-nostalgia
license_link: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
library_name: diffusers
pipeline_tag: text-to-image
tags:
  - lora
  - krea2
  - text-to-image
  - cinematic
  - film-grain
  - style
base_model: krea2
pretty_name: AURORAL Nostalgia 1.3 · 极光旧梦 1.3
---

# 极光旧梦 1.3 · AURORAL Nostalgia v1.3

> Krea 2 电影感光影 LoRA —— 修复服饰与阴阳脸缺陷，画面更有秩序、更整洁干净

**2026-12-23 起免费开放下载**，四档文件已在本仓库提供（见下表）。
**Free from 2026-12-23** — all four tiers are available in this repo.

## 文件 / Files

| 档位 | 文件 | 大小 | SHA-256 |
| --- | --- | ---: | --- |
| r128（完整） | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.3.safetensors` | 872 MB | `DC87705D07C57DAB54591730E9DD5671F24E39D568625EAE3170AA49EC89CE4F` |
| r64 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.3_r64.safetensors` | 436 MB | `EE9CB6A9D137D3D62E4041C0020EE5D5F0A2A27CAD136EAE3F716EABBD15ADBA` |
| r32 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.3_r32.safetensors` | 218 MB | `A4134FC0B6FF4EFDC8FD7B0D89338DA7B8ED64CFD1D638A6ACF3FD195019171A` |
| r16 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.3_r16.safetensors` | 109 MB | `92E512E5C7095D39E9F31F73C738E4F720F83E01816C8F9CF1845B1EA4CC3A7C` |

只加载一个文件，不要叠加。/ Load exactly one file — do not stack them.

下载 / Download：
- **Hugging Face（本仓库）**：点文件名直接下载；国内加速用 <https://hf-mirror.com/wangyunf/AURORAL-Nostalgia-v1.3>
- **GitHub Release（ASCII 文件名，SHA-256 相同）**：<https://github.com/AURORAL793/AURORAL-Nostalgia-v1.3/releases/tag/v1.3>
- 旧版本（v1.0 / v1.1 / v1.2）：<https://huggingface.co/wangyunf/AURORAL-Nostalgia>

## 本次修复与提升 / Fixes & improvements

- 修复 **服饰缺陷**：服装结构与细节更准确 / Fixed clothing / outfit artifacts
- 修复 **阴阳脸缺陷**：面部光影更均匀，不再出现半脸阴影 / Fixed split-face lighting artifacts
- 提升 **画面质感**：画面更有秩序、更整洁干净 / Cleaner, tidier, more orderly image quality

> 说明：阴阳脸 / 面部光影分界不均等问题，主要由基础模型（Krea 2 底模）本身的特性引起，并非本 LoRA 造成；v1.3 已针对这类问题做了缓解与优化。
> Note: split-face lighting issues and uneven facial lighting mainly come from the base model (Krea 2) itself, not from this LoRA; v1.3 mitigates and improves them.

## 用法 / Usage（Krea 2）

- 底模：Krea 2 Turbo `krea2_turbo_nvfp4`（或任意 Krea 2 底模）
- 文本编码器：`qwen3vl_4b`（`type=krea2`）；VAE：`qwen_image_vae`
- LoRA 节点：`LoraLoaderModelOnly`，`strength_model = 1.0`（1.0–1.5 区间微调）
- 采样器：euler / simple / 10 步 / CFG 1.0 / 短边 1024
- 负向提示词：留空
- 提示词：六段式长段落（主体 → 镜头 → 光线 → 背景 → 色调 → 风格）；不写触发词也能出图

新手教程（B 站，通用流程）：<https://www.bilibili.com/video/BV15zk9zeEpU/>

## 版本速览 / Versions

| 版本 | 定位 | 状态 |
| --- | --- | --- |
| v1.0 | 初代双风格（动漫 / 写实） | 免费 |
| v1.1 | 双风格优化（推荐免费版） | 免费 |
| v1.2 | 半写实锁定变体 | 1000 Buzz |
| **v1.3** | **修复服饰 / 阴阳脸 + 质感升级** | **免费（2026-12-23 起）** |

## 授权 / License

允许商用出图、二创、融合改模、接单交付；禁止转售 / 再分发模型文件本身。
Commercial renders, derivatives, merging and commissions allowed; resale or redistribution of the model files is not.
