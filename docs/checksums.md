# 文件校验 · SHA-256

[English](en/checksums.md) ｜ 简体中文

Release 里 8 个文件全部可从本表逐字节对照；哈希与 Civitai 官方文件一致（GitHub 上传后服务端复算的 digest 也一致）。

## v1.1（推荐）

| 档位 | Release 文件 | 字节数 | SHA-256 |
| --- | --- | --- | --- |
| rank128 | `krea2_auroraNostalgia-AURORAL-1.1.safetensors` | 914,160,680 | `3E25BACBDF7754DCDEF750B16A79C76C1C095E7593C1DECAC9B0C8B8B5353238` |
| rank64 | `krea2_auroraNostalgia-AURORAL-1.1_rank64_svd.safetensors` | 457,112,240 | `19CE3C410EF870FD5EA7BC2D77D5A0D49BA5EA6AD53B332CB23B517D293DD064` |
| rank32 | `krea2_auroraNostalgia-AURORAL-1.1_rank32_svd.safetensors` | 228,587,984 | `F4071EDBCFCD5E8146299461110306F1D732A0FE69BBCE0C61259A69F4880589` |
| rank16 | `krea2_auroraNostalgia-AURORAL-1.1_rank16_svd.safetensors` | 114,325,504 | `B37B9749E50506E3BE353483DF59098A23B8B7DF3D173B0E3437E3032F35C8A9` |

## v1.0

| 档位 | Release 文件 | 字节数 | SHA-256 |
| --- | --- | --- | --- |
| rank128 | `krea2_auroraNostalgia-AURORAL-1.0.safetensors` | 914,160,720 | `8E0A3C3145FBFC0E012E495F8A37D61A938151F35BE6D899C658092C106FBC7C` |
| rank64 | `krea2_auroraNostalgia-AURORAL-1.0_rank64_svd.safetensors` | 457,112,128 | `460A19B62B95A0B955404840536A4765F211439CF8B6D3DCA8177C1C1DD16E5C` |
| rank32 | `krea2_auroraNostalgia-AURORAL-1.0_rank32_svd.safetensors` | 228,587,840 | `22F491BC09438076D1A083BD84A61070582C047B28DA59A60EBA5AC4C5595E3D` |
| rank16 | `krea2_auroraNostalgia-AURORAL-1.0_rank16_svd.safetensors` | 114,325,360 | `7EAD87FB1618B27747452B7C176CBDD8BACBD1E2F3A4EB3E3F572474C583AD67` |

## Civitai 原名（下载后可改回）

| Release 文件 | Civitai 原名 |
| --- | --- |
| `krea2_auroraNostalgia-AURORAL-1.1.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.1_rank64_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank64_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.1_rank32_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank32_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.1_rank16_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank16_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.0.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.0_rank64_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank64_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.0_rank32_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank32_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.0_rank16_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank16_svd.safetensors` |

> GitHub 会把 Release 附件名里的中文和括号替换成 `.`，所以用 ASCII 文件名；**文件内容与 Civitai 原文件完全相同**。

## 怎么校验

### 一键校验（推荐）

```bash
python tools/verify.py "下载目录"
```

脚本会扫描目录里所有 `krea2_auroraNostalgia*.safetensors`，逐个算 SHA-256 并与本表比对（文件名带不带「(极光旧梦)」、带不带后缀都能识别）。

### Windows PowerShell

```powershell
Get-FileHash "krea2_auroraNostalgia-AURORAL-1.1.safetensors" -Algorithm SHA256
```

### macOS

```bash
shasum -a 256 "krea2_auroraNostalgia-AURORAL-1.1.safetensors"
```

### Linux

```bash
sha256sum "krea2_auroraNostalgia-AURORAL-1.1.safetensors"
```

## 注意

- 文件名里的括号是**半角** `(` `)`，括号里是中文名「极光旧梦」；复制路径时注意别被输入法改成全角括号。
- 断点续传中断可能留下截断文件，大小对不上就是没下完。
- 只要大小与 SHA-256 都对上，文件就是完整的，可以放心放进 ComfyUI。
