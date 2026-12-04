# -*- coding: utf-8 -*-
"""Verify AURORAL Nostalgia model files (SHA-256).  校验极光旧梦模型文件。

文件名容错：GitHub Release 上的文件是 ASCII 名（GitHub 会把「(极光旧梦)」去掉），
本地也常被改名，因此按「去掉非字母数字后的名字」匹配。
Filenames are matched after stripping non-alphanumerics, so both the ASCII release
names and the original Civitai names work.

用法 / Usage:
    python tools/verify.py                 # 校验当前目录 / current directory
    python tools/verify.py "D:\\Downloads"  # 校验指定目录 / given directory (recursive)
    python tools/verify.py 某个文件.safetensors   # single file
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

# normalized name -> (bytes or None, SHA-256, label)
EXPECTED = {
    # full weights
    "krea2auroranostalgiaaurora11safetensors": (914_160_680, "3E25BACBDF7754DCDEF750B16A79C76C1C095E7593C1DECAC9B0C8B8B5353238", "v1.1 rank128"),
    "krea2auroranostalgiaaurora10safetensors": (914_160_720, "8E0A3C3145FBFC0E012E495F8A37D61A938151F35BE6D899C658092C106FBC7C", "v1.0 rank128"),
    # lite tiers
    "krea2auroranostalgiaaurora11rank64svdsafetensors": (457_112_240, "19CE3C410EF870FD5EA7BC2D77D5A0D49BA5EA6AD53B332CB23B517D293DD064", "v1.1 rank64"),
    "krea2auroranostalgiaaurora11rank32svdsafetensors": (228_587_984, "F4071EDBCFCD5E8146299461110306F1D732A0FE69BBCE0C61259A69F4880589", "v1.1 rank32"),
    "krea2auroranostalgiaaurora11rank16svdsafetensors": (114_325_504, "B37B9749E50506E3BE353483DF59098A23B8B7DF3D173B0E3437E3032F35C8A9", "v1.1 rank16"),
    "krea2auroranostalgiaaurora10rank64svdsafetensors": (457_112_128, "460A19B62B95A0B955404840536A4765F211439CF8B6D3DCA8177C1C1DD16E5C", "v1.0 rank64"),
    "krea2auroranostalgiaaurora10rank32svdsafetensors": (228_587_840, "22F491BC09438076D1A083BD84A61070582C047B28DA59A60EBA5AC4C5595E3D", "v1.0 rank32"),
    "krea2auroranostalgiaaurora10rank16svdsafetensors": (114_325_360, "7EAD87FB1618B27747452B7C176CBDD8BACBD1E2F3A4EB3E3F572474C583AD67", "v1.0 rank16"),
}


def norm(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def check(path: Path) -> bool:
    exp = EXPECTED.get(norm(path.name))
    if exp is None:
        print(f"[SKIP] Unknown file / 未知文件: {path.name}")
        return True
    size, digest, label = exp
    actual_size = path.stat().st_size
    print(f"\n[{label}] {path.name}")
    print(f"  Size / 大小: {actual_size:,} bytes", end="")
    if size is not None and actual_size != size:
        print(f"  FAIL: expected {size:,} bytes (incomplete download? / 文件可能没下完)")
        return False
    print("  OK" if size is not None else "  (size check n/a)")
    print("  Hashing SHA-256 / 计算中...", end="", flush=True)
    actual = sha256_of(path)
    print("\r  Actual SHA-256 / 实际值: " + actual)
    ok = actual.upper().startswith(digest.upper())
    print("  " + ("PASS / 校验通过" if ok else "FAIL / 校验失败，请重新下载"))
    return ok


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else Path(".")
    if not target.exists():
        print(f"Path not found / 路径不存在: {target}")
        return 2
    files = [target] if target.is_file() else sorted(target.rglob("krea2_auroraNostalgia*.safetensors"))
    if not files:
        print(f"No krea2_auroraNostalgia*.safetensors found under {target} / 没找到模型文件")
        return 1
    results = [check(p) for p in files]
    print(f"\n{len(results)} file(s) checked, {sum(results)} passed / 共检查 {len(results)} 个，通过 {sum(results)} 个")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
