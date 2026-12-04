English | [简体中文](../checksums.md)

# File Verification · SHA-256

All 8 files in the Release can be compared byte for byte against this table; the hashes match the official Civitai files (the digest recomputed server-side after uploading to GitHub matches as well).

## v1.1 (recommended)

| Tier | Release file | Bytes | SHA-256 |
| --- | --- | --- | --- |
| rank128 | `krea2_auroraNostalgia-AURORAL-1.1.safetensors` | 914,160,680 | `3E25BACBDF7754DCDEF750B16A79C76C1C095E7593C1DECAC9B0C8B8B5353238` |
| rank64 | `krea2_auroraNostalgia-AURORAL-1.1_rank64_svd.safetensors` | 457,112,240 | `19CE3C410EF870FD5EA7BC2D77D5A0D49BA5EA6AD53B332CB23B517D293DD064` |
| rank32 | `krea2_auroraNostalgia-AURORAL-1.1_rank32_svd.safetensors` | 228,587,984 | `F4071EDBCFCD5E8146299461110306F1D732A0FE69BBCE0C61259A69F4880589` |
| rank16 | `krea2_auroraNostalgia-AURORAL-1.1_rank16_svd.safetensors` | 114,325,504 | `B37B9749E50506E3BE353483DF59098A23B8B7DF3D173B0E3437E3032F35C8A9` |

## v1.0

| Tier | Release file | Bytes | SHA-256 |
| --- | --- | --- | --- |
| rank128 | `krea2_auroraNostalgia-AURORAL-1.0.safetensors` | 914,160,720 | `8E0A3C3145FBFC0E012E495F8A37D61A938151F35BE6D899C658092C106FBC7C` |
| rank64 | `krea2_auroraNostalgia-AURORAL-1.0_rank64_svd.safetensors` | 457,112,128 | `460A19B62B95A0B955404840536A4765F211439CF8B6D3DCA8177C1C1DD16E5C` |
| rank32 | `krea2_auroraNostalgia-AURORAL-1.0_rank32_svd.safetensors` | 228,587,840 | `22F491BC09438076D1A083BD84A61070582C047B28DA59A60EBA5AC4C5595E3D` |
| rank16 | `krea2_auroraNostalgia-AURORAL-1.0_rank16_svd.safetensors` | 114,325,360 | `7EAD87FB1618B27747452B7C176CBDD8BACBD1E2F3A4EB3E3F572474C583AD67` |

## Civitai original names (you can rename back after downloading)

| Release file | Civitai original name |
| --- | --- |
| `krea2_auroraNostalgia-AURORAL-1.1.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.1_rank64_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank64_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.1_rank32_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank32_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.1_rank16_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank16_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.0.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.0_rank64_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank64_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.0_rank32_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank32_svd.safetensors` |
| `krea2_auroraNostalgia-AURORAL-1.0_rank16_svd.safetensors` | `krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank16_svd.safetensors` |

> GitHub replaces Chinese characters and parentheses in Release asset names with `.`, hence the ASCII file names; **the file contents are exactly the same as the original Civitai files**.

## How to verify

### One-command verification (recommended)

```bash
python tools/verify.py "download folder"
```

The script scans all `krea2_auroraNostalgia*.safetensors` files in the directory, computes the SHA-256 of each and compares it against this table (file names are recognised with or without "(极光旧梦)", and with or without the suffix).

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

## Notes

- The parentheses in the file names are **half-width** `(` `)` and contain the Chinese name "极光旧梦"; when copying the path, make sure your input method does not turn them into full-width parentheses.
- An interrupted resume may leave a truncated file; if the size does not match, the download is incomplete.
- As long as both the size and the SHA-256 match, the file is complete and can be safely placed into ComfyUI.
