# 安装与使用 · ComfyUI

[English](en/install.md) ｜ 简体中文

本文以 ComfyUI 为例。极光旧梦是 **Krea 2 底模**的 LoRA，不能用于 SDXL / SD1.5 / Flux 等其他底模。

## 1. 准备底模与依赖

| 组件 | 文件名（示例） | 放置位置 |
| --- | --- | --- |
| 底模 | `krea2_turbo_nvfp4.safetensors` | `ComfyUI/models/diffusion_models/` |
| 文本编码器 | `qwen3vl_4b_fp8_scaled.safetensors` | `ComfyUI/models/text_encoders/` |
| VAE | `qwen_image_vae.safetensors` | `ComfyUI/models/vae/` |
| **本 LoRA** | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors`（Release 下载的 ASCII 文件名：`krea2_auroraNostalgia-AURORAL-1.1.safetensors`，内容相同） | `ComfyUI/models/loras/` |

把 LoRA 放进 `models/loras/` 后（可以建子目录，如 `models/loras/Krea 2专属模型/`），在 ComfyUI 页面点刷新，LoRA 下拉框里就会出现。

> 也可以用全精度 raw bf16 版 Krea 2 底模：效果比 Turbo / 量化底模更完整，但权重需要相应调整（见第 4 节）。

## 2. 工作流节点

最小可跑工作流（ComfyUI 默认节点即可搭出来）：

```text
UNETLoader(krea2_turbo_nvfp4)
   └─ LoraLoaderModelOnly(krea2_auroraNostalgia-…-1.1, strength_model = 1.0)
          └─ KSampler(model = ↑)

CLIPLoader(qwen3vl_4b_fp8_scaled, type = krea2)
   └─ CLIPTextEncode(正向长段落提示词)   ─┐
   └─ CLIPTextEncode(负向留空)          ─┼─ KSampler(positive / negative)
                                          │
EmptyLatentImage(1536×864 等)         ───┘

VAELoader(qwen_image_vae)
   └─ VAEDecode(KSampler.samples, vae)
          └─ SaveImage
```

要点：

- LoRA 节点用 **LoraLoaderModelOnly**（本 LoRA 只含 DiT 权重，没有文本编码器模块）。
- 一个 LoRA 节点只挂**一个**档位文件；不要同时挂 rank128 + rank64。
- 负向提示词**留空**（不是填 `worst quality` 之类），风格靠正向长段落压。

## 3. 采样参数

| 参数 | 值 |
| --- | --- |
| `strength_model` | **1.0**（设计强度）或 **1.3 – 1.5**（光效更浓，官方样图 1.5） |
| 步数 `steps` | 8 – 10（推荐 10） |
| `cfg` | **1.0**（Turbo 底模必须 1.0，调高会过曝） |
| 采样器 / 调度器 | `euler` / `simple`，或 `dpmpp_2m` / `simple` |
| 分辨率 | 短边 **1024** 起：1536×864、1088×1920、1024×1024、1824×1024 均可 |
| 批次 | 1 起步；批量出图建议用 rank64 / rank32 档位 |

## 4. 权重怎么调

- **1.0**：设计强度。光影与画质提升清楚，内容不受影响。日常从这里开始。
- **1.3 – 1.5**：泛光、光斑与胶片感明显更重；官方画廊样图即用 1.5。
- **0.8 以下**：效果快速衰减，不建议。
- 量化 / Turbo 底模上的效果比全精度 raw bf16 稍弱，可把权重抬高 0.1–0.2 补偿。
- 1.5 以上在很柔、低细节的场景里会用微细节换氛围感；想要纹理回来就降到 1.0–1.2。

## 5. 显存与档位

四个档位都在本仓库 Release 里可直接下载（见 [README 下载表](../README.md#下载)）。国内访问 GitHub 慢的话，可用 hf-mirror 镜像：`https://hf-mirror.com/wangyunf/AURORAL-Nostalgia/resolve/main/<文件名>`。

| 档位 | 体积 | 适合 |
| --- | --- | --- |
| rank128 | 872 MB | 8G 以上显存，大图 / 特写 |
| rank64 | 436 MB | 日常出图，显存与画质平衡 |
| rank32 | 218 MB | 6G 左右显存、批量出图 |
| rank16 | 109 MB | 极低显存、草稿与测试构图 |

四档浓度一致，`strength_model` 都填 1.0；用 rank32 觉得偏淡可提到 1.05–1.1。

## 6. 和别的 LoRA 一起用

- 可以串联其他 LoRA（如画风 / 人物 LoRA），但**总权重别堆太满**：极光旧梦权重 1.0 + 另一个 0.6 左右是常见起点。
- 极光旧梦是「光与质感」层，适合放在**链路后段**（先画风 / 人物，再上光影）。
- 多个风格 LoRA 叠加会互相稀释，出图发灰或发糊时先把别人的权重降下来。

## 7. 出图检查清单

- [ ] 脸部是否被阴影吃掉？→ 提示词结尾加固定补光句（见 [prompt-guide.md](prompt-guide.md)）
- [ ] 是否过曝？→ 检查 CFG 是否为 1.0
- [ ] 风格是否不明显？→ 清掉提示词里堆叠的风格词，提高权重到 1.3–1.5
- [ ] 服装是否漂移？→ 换 v1.1
- [ ] 画面是否出现字母 / 水印？→ 负向提示词加 `text, watermark, signature, letters`
