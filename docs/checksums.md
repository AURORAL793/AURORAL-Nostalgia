# 文件校验 · SHA-256

所有官方文件都可与下表逐字节对照。Civitai 模型页上的 SHA-256 与本表一致。

## 本仓库 Release 提供的完整权重

| 版本 | Release 文件名（ASCII） | Civitai 原名 | 字节数 | SHA-256 |
| --- | --- | --- | --- | --- |
| v1.1 | `krea2_auroraNostalgia-AURORAL-1.1.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors` | 914,160,680 | `3E25BACBDF7754DCDEF750B16A79C76C1C095E7593C1DECAC9B0C8B8B5353238` |
| v1.0 | `krea2_auroraNostalgia-AURORAL-1.0.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0.safetensors` | 914,160,720 | `8E0A3C3145FBFC0E012E495F8A37D61A938151F35BE6D899C658092C106FBC7C` |

> GitHub 会把 Release 附件名里的中文和括号替换成 `.`，所以仓库里直接用 ASCII 文件名。**文件内容与 Civitai 原文件完全相同**，SHA-256 一致；需要原文件名时下载后重命名即可。

## Civitai 轻量档（不在本仓库，供对照）

| 版本 | 档位 | 文件名 | SHA-256（前 16 位） |
| --- | --- | --- | --- |
| v1.1 | rank64 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank64_svd.safetensors` | `19CE3C410EF870FD…` |
| v1.1 | rank32 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank32_svd.safetensors` | `F4071EDBCFCD5E81…` |
| v1.1 | rank16 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank16_svd.safetensors` | `B37B9749E50506E3…` |
| v1.0 | rank64 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank64_svd.safetensors` | `460A19B62B95A0B9…` |
| v1.0 | rank32 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank32_svd.safetensors` | `22F491BC09438076…` |
| v1.0 | rank16 | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank16_svd.safetensors` | `7EAD87FB1618B277…` |

完整哈希可在 [Civitai 模型页](https://civitai.com/models/3001800) 各版本的 Files 区块查看。

## 怎么校验

### 一键校验（推荐）

```bash
python tools/verify.py "下载目录"
```

脚本会扫描目录里所有 `krea2_auroraNostalgia*.safetensors`，逐个算 SHA-256 并与本表比对。

### Windows PowerShell

```powershell
Get-FileHash "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors" -Algorithm SHA256
```

### macOS

```bash
shasum -a 256 "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors"
```

### Linux

```bash
sha256sum "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors"
```

## 注意

- 文件名里的括号是**半角** `(` `)`，括号里是中文名「极光旧梦」；复制路径时注意别被输入法改成全角括号。
- 断点续传中断可能留下截断文件，大小对不上就是没下完。
- 只要大小与 SHA-256 都对上，文件就是完整的，可以放心放进 ComfyUI。
