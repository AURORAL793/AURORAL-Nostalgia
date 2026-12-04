# 常见问题 · FAQ

[English](en/faq.md) ｜ 简体中文

## 下载与文件

### 下载很慢 / 中途断了怎么办？

GitHub Release 的下载直链支持断点续传，用浏览器或下载器（IDM、aria2 等）重新点「继续」即可，不需要从头开始。

### 怎么确认文件没坏？

下载后校验 SHA-256，与 [checksums.md](checksums.md) 对照。一键校验：

```bash
python tools/verify.py "下载目录"
```

### 下载的哈希对不上怎么办？

1. 确认没有下到别的版本的档位（v1.0 与 v1.1、rank128 与 rank64 的哈希都不同）；
2. 删除后重新下载（断点续传可能产生截断文件）；
3. 从 [Civitai 模型页](https://civitai.com/models/3001800) 重新获取。

### 文件放哪里？

`ComfyUI/models/loras/`，支持子目录。放好后在 ComfyUI 界面刷新，LoRA 下拉列表里就会出现。

### 能不能用于 SDXL / SD1.5 / Flux？

不能。极光旧梦是 **Krea 2** 的 LoRA，必须配 Krea 2 底模。

## 出图效果

### 效果不明显 / 像没挂上

- 权重是否低于 1.0？先用 **1.0**，想要明显就 **1.3–1.5**。
- 提示词里是不是堆了很多风格词？清掉它们，改成内容 + 光线描述。
- 底模是不是量化版？量化 / Turbo 底模效果比全精度 raw bf16 弱一点，权重提高 0.1–0.2。
- 是否把 LoRA 和另一个风格 LoRA 串在一起互相稀释了？

### 画面过曝 / 高光糊成一片

- **CFG 是不是 1.0？** Turbo 底模 CFG 高于 1.0 会过曝，这是最常见原因。
- 权重降到 1.0–1.2。
- 负向加：`overexposed, blown highlights`。

### 脸部一半在阴影里 / 眼睛没亮

在提示词结尾固定加：

```text
soft even frontal fill light on the face, both eyes clearly lit and visible, no shadow crossing the face
```

### 白衬衫 + 裙子总是画成校服

用 **v1.1**，这是 v1.1 专门修掉的问题。如果仍出现，负向加：`sailor collar, pleated skirt, thigh-high socks, school uniform`。

### 画面里出现字母 / 水印 / 奇怪文字

短提示词下偶发。负向提示词加：`text, watermark, signature, letters, logo`。

### 同一 seed 换了档位，构图完全变了

正常现象。不同档位权重不同 → 采样轨迹分叉，出图必然不同。要复现就使用原来那个文件。

### 权重 1.5 时细节变糊 / 太软

高权重会用微细节换氛围感（泛光、碎光斑）。把权重降到 1.0–1.2。

### 想更浓的胶片感 / 更浓的复古色调

- 权重提到 1.3–1.5；
- 风格段加 `analog photograph, vintage film grade, kodak gold, halation, film grain`；
- 换 v1.2（锁定半写实，Civitai 付费版）。

## 显存与性能

### 显存不够 / 出图很慢

换小档位：rank64（436 MB）→ rank32（218 MB）→ rank16（109 MB），浓度不变，`strength_model` 仍填 1.0。8G 显存跑 rank128 没问题；6G 左右建议 rank32。

### 能不能同时挂 rank128 和 rank64？

不要。只挂一个，否则效果叠加会过浓。

## 授权

### 能商用吗？

能。商用出图、接单、融合改模都可以，见 [LICENSE.md](../LICENSE.md)。

### 能把模型文件传到网盘分享吗？

不可以。未经授权再分发模型文件（包括改名、打包、整合包）属于被禁止的行为。官方渠道只有 Civitai 与本仓库 Release。

### 可以融合进自己的模型吗？

可以，融合 / 蒸馏允许，注明来源即可；但融合后的模型不应被当作原版极光旧梦分发。
