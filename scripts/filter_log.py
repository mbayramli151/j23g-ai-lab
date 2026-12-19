#!/usr/bin/env python3
"""Böyük build loqunu AI konteksti üçün yalnız error + kontekst sətirlərinə sıxır."""
import re
import sys
from pathlib import Path

PATTERN = re.compile(
    r"(^|\s)(error:|fatal error:|undefined reference|ERROR:|FAILED:|Kernel panic|Segmentation fault|No space left|Error 7|aborted)",
    re.IGNORECASE,
)

def main() -> int:
    if len(sys.argv) < 2:
        print("İstifadə: python3 scripts/filter_log.py <input.log> [output.txt] [context_lines]")
        return 1

    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) >= 3 else Path("logs/latest_error.txt")
    ctx = int(sys.argv[3]) if len(sys.argv) >= 4 else 12

    lines = src.read_text(encoding="utf-8", errors="replace").splitlines()
    hit_indices = [i for i, line in enumerate(lines) if PATTERN.search(line)]

    dst.parent.mkdir(parents=True, exist_ok=True)
    if not hit_indices:
        tail = lines[-80:]
        dst.write_text("# Açar söz tapılmadı — son 80 sətir:\n" + "\n".join(tail) + "\n", encoding="utf-8")
        print(f"Xəta açar sözü tapılmadı. Son {len(tail)} sətir yazıldı: {dst}")
        return 0

    keep = set()
    for idx in hit_indices[-15:]:  # son 15 kritik xəta bloku
        for j in range(max(0, idx - ctx), min(len(lines), idx + ctx + 1)):
            keep.add(j)

    ordered = sorted(keep)
    out_lines = [f"# Filtr: {src.name} | Cəmi sətir: {len(lines)} | Tapılan xəta: {len(hit_indices)}"]
    prev = None
    for i in ordered:
        if prev is not None and i > prev + 1:
            out_lines.append("...")
        out_lines.append(f"{i+1}: {lines[i]}")
        prev = i

    dst.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"Hazırdır: {dst} ({len(out_lines)} sətir, {len(lines)} sətirdən sıxıldı)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
