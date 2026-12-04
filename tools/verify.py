# -*- coding: utf-8 -*-
"""校验 AURORAL Nostalgia 模型文件（SHA-256）。

用法：
    python tools/verify.py                 # 校验当前目录
    python tools/verify.py "D:\\Downloads"  # 校验指定目录（递归查找）
    python tools/verify.py 某个文件.safetensors
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

EXPECTED = {
    "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1.safetensors": (
        914_160_680,
        "3E25BACBDF7754DCDEF750B16A79C76C1C095E7593C1DECAC9B0C8B8B5353238",
        "v1.1 rank128",
    ),
    "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0.safetensors": (
        914_160_720,
        "8E0A3C3145FBFC0E012E495F8A37D61A938151F35BE6D899C658092C106FBC7C",
        "v1.0 rank128",
    ),
    # Civitai 轻量档，哈希前 16 位
    "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank64_svd.safetensors": (None, "19CE3C410EF870FD", "v1.1 rank64"),
    "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank32_svd.safetensors": (None, "F4071EDBCFCD5E81", "v1.1 rank32"),
    "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.1_rank16_svd.safetensors": (None, "B37B9749E50506E3", "v1.1 rank16"),
    "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank64_svd.safetensors": (None, "460A19B62B95A0B9", "v1.0 rank64"),
    "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank32_svd.safetensors": (None, "22F491BC09438076", "v1.0 rank32"),
    "krea2_auroraNostalgia(极光旧梦)-AURORAL-1.0_rank16_svd.safetensors": (None, "7EAD87FB1618B277", "v1.0 rank16"),
}


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def check(path: Path) -> bool:
    name = path.name
    exp = EXPECTED.get(name)
    if exp is None:
        print(f"[跳过] 未知文件：{name}")
        return True
    size, digest, label = exp
    actual_size = path.stat().st_size
    print(f"\n[{label}] {name}")
    print(f"  大小：{actual_size:,} 字节", end="")
    if size is not None and actual_size != size:
        print(f"  ❌ 期望 {size:,} 字节（文件可能没下完）")
        return False
    print("  ✓" if size is not None else "（未校验）")
    print("  计算 SHA-256 中…", end="", flush=True)
    actual = sha256_of(path)
    print("\r  实际 SHA-256：" + actual)
    ok = actual.upper().startswith(digest.upper())
    print("  " + ("✅ 校验通过" if ok else "❌ 校验失败，请重新下载"))
    return ok


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else Path(".")
    if not target.exists():
        print(f"路径不存在：{target}")
        return 2
    files = [target] if target.is_file() else sorted(target.rglob("krea2_auroraNostalgia*.safetensors"))
    if not files:
        print(f"在 {target} 下没找到 krea2_auroraNostalgia*.safetensors")
        return 1
    results = [check(p) for p in files]
    print(f"\n共 {len(results)} 个文件，通过 {sum(results)} 个")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
