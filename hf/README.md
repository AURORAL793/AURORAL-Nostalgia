---
license: other
license_name: auroral-nostalgia
license_link: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
language:
  - en
library_name: diffusers
pipeline_tag: text-to-image
tags:
  - lora
  - krea2
  - text-to-image
  - cinematic
  - film-grain
  - light
  - style
pretty_name: AURORAL Nostalgia · 极光旧梦
base_model: krea2
---

# AURORAL Nostalgia · 极光旧梦

> **说明**：本仓库是 ComfyUI / Krea 2 的 LoRA 权重（`library_name: diffusers` 仅用于让 Hugging Face 统计 `.safetensors` 的下载量，**不是 diffusers pipeline**，不能直接用 `DiffusionPipeline` 加载）。
>
> **Note:** these are ComfyUI / Krea 2 LoRA weights. The `library_name: diffusers` tag exists only so Hugging Face counts downloads of the `.safetensors` files — this is **not** a diffusers pipeline and cannot be loaded with `DiffusionPipeline`.

[English](#english) ｜ [简体中文](#中文)

A Krea 2 LoRA that layers **cinematic light + a vintage film grade** over your image. It does not change the subject or the composition — it changes how the light falls: warm directional light, golden rim light, soft bloom, richer mid-tones and a fine analogue grain. Dual-style: `cel shading` leans anime, `photograph` leans realistic.

- **GitHub（文档 / 代码 / 校验）**: <https://github.com/AURORAL793/AURORAL-Nostalgia>
- **Civitai 模型页**: <https://civitai.com/models/3001800>
- **国内加速**：把 `huggingface.co` 换成 `hf-mirror.com` 即可，例如
  `https://hf-mirror.com/wangyunf/AURORAL-Nostalgia/resolve/main/<文件名>`

## 文件 / Files

每个版本 4 个档位，**只加载一个**；rank128 是完整权重（官方样图用它生成）。

| 版本 | 档位 | 文件 | 大小 | SHA-256 |
| --- | --- | --- | --- | --- |
| v1.1 | rank128 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors` | 872 MB | `3E25BACBDF7754DCDEF750B16A79C76C1C095E7593C1DECAC9B0C8B8B5353238` |
| v1.1 | rank64 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank64_svd.safetensors` | 436 MB | `19CE3C410EF870FD5EA7BC2D77D5A0D49BA5EA6AD53B332CB23B517D293DD064` |
| v1.1 | rank32 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank32_svd.safetensors` | 218 MB | `F4071EDBCFCD5E8146299461110306F1D732A0FE69BBCE0C61259A69F4880589` |
| v1.1 | rank16 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank16_svd.safetensors` | 109 MB | `B37B9749E50506E3BE353483DF59098A23B8B7DF3D173B0E3437E3032F35C8A9` |
| v1.0 | rank128 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0.safetensors` | 872 MB | `8E0A3C3145FBFC0E012E495F8A37D61A938151F35BE6D899C658092C106FBC7C` |
| v1.0 | rank64 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank64_svd.safetensors` | 436 MB | `460A19B62B95A0B955404840536A4765F211439CF8B6D3DCA8177C1C1DD16E5C` |
| v1.0 | rank32 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank32_svd.safetensors` | 218 MB | `22F491BC09438076D1A083BD84A61070582C047B28DA59A60EBA5AC4C5595E3D` |
| v1.0 | rank16 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank16_svd.safetensors` | 109 MB | `7EAD87FB1618B27747452B7C176CBDD8BACBD1E2F3A4EB3E3F572474C583AD67` |

> 本仓库文件名与 Civitai 原名一致（带「极光旧梦」中文）。GitHub Release 上的同名文件因平台限制会显示为 ASCII 名（去掉中文和括号），内容相同、SHA-256 一致。
>
> **v1.3 已免费（2026-12-23 起）**：见 [wangyunf/AURORAL-Nostalgia-v1.3](https://huggingface.co/wangyunf/AURORAL-Nostalgia-v1.3)（修复服饰 / 阴阳脸 + 质感升级，四档文件）。本仓库保留 v1.0 / v1.1（v1.2 为 1000 Buzz 付费版）。

## 视频教程 / Video tutorial

- B 站（中文，ComfyUI 保姆级）/ Bilibili (Chinese, beginner-friendly): [极光旧梦 1.1 使用教程](https://www.bilibili.com/video/BV15zk9zeEpU/)（UP 主 小飞在摸鱼）

## 用法 / Usage

- 底模 Krea 2 Turbo `krea2_turbo_nvfp4`；文本编码器 `qwen3vl_4b_fp8_scaled`（`type=krea2`）；VAE `qwen_image_vae`
- `LoraLoaderModelOnly`，`strength_model = 1.0`（光效更浓 1.3–1.5，官方样图 1.5）
- euler / simple，10 步，**CFG 1.0**，短边 1024；负向提示词留空
- 提示词六段：主体 → 镜头 → 光线 → 背景 → 色调 → 风格；结尾加面部补光句

完整文档（中英双语）：<https://github.com/AURORAL793/AURORAL-Nostalgia>

## 购买 v1.2（付费版）/ Buy v1.2 (paid)

v1.0 / v1.1 / v1.3 免费；v1.2 是付费版，三个平台的购买口径一致 / v1.0, v1.1 & v1.3 are free, v1.2 is paid — the same channels are listed on every platform:

- **Civitai**：<https://civitai.com/models/3001800>（1000 Buzz）
- **独立站（货摊）· 推荐 / Store (recommended)**：<https://auroral.wsells.com/>（支持支付宝 / 微信支付，文件获取更方便 / Alipay & WeChat Pay, easier file delivery）
- **小红书（搜索「云霄天宫」）/ Xiaohongshu (search "云霄天宫")**：<https://xhslink.com/o/4DNdcv0H70L>
- **淘宝 / Taobao**：<https://item.taobao.com/item.htm?ft=t&id=1107022692561>
- **作者直购 / Direct from the author**：C 站私信 [@qingjiubenqing](https://civitai.com/user/qingjiubenqing)，或 QQ / 邮箱 1907927628@qq.com（微信 / 支付宝，私聊确认）

价格以各商品页为准；各渠道拿到的是同一套 v1.2 文件（SHA-256 一致）。/ Prices follow each listing; all channels deliver identical v1.2 files.

## 授权 / License

允许商用出图、二创、融合改模、接单；禁止转售或未经授权再分发模型文件。官方渠道仅 Civitai、GitHub、本 Hugging Face 仓库。
Commercial output, remixing, merging and commissions allowed; resale or unauthorised redistribution of the model files is not.
