#!/usr/bin/env python3
"""
Stage 2 defconfig patcher for Vuhased/android_kernel_samsung_j23g @ lineage-15.1-wip
(arch/arm/configs/j23g-dt_defconfig).

Reads the REAL defconfig lines, verifies each expected state, then enables:
  CONFIG_SDCARD_FS=y            (R-04: Android 8.1 sdcardfs; CONFIG_SDCARD_FS_XATTR=y artıq var)
  CONFIG_CPUSETS=y              (Vuhased 16-without pariteti)
  CONFIG_PROC_PID_CPUSET=y      (Vuhased 16-without pariteti; CPUSETS-dən sonra)
  CONFIG_INET_UDP_DIAG=y        (Vuhased 16-without pariteti)
  CONFIG_NETFILTER_XT_MATCH_OWNER=y (Vuhased 16-without pariteti)

Safety asserts (L-008 / L-009):
  - Hər symbol yalnız bir dəfə `=y` olmalıdır; ziddiyyətli sətir varsa skript FAIL edir.
  - `CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE=y` QADAĞANDIR (ayrılmış dt.img rejimi).
  - `CONFIG_CRYPTO_LZO=y` və `CONFIG_ZRAM=y` toxunulmaz qalır (ZRAM lzo üçün).
  - `CONFIG_SDCARD_FS_XATTR=y` qalır.

İstifadə:
  python3 apply_stage2_defconfig.py <path/to/j23g-dt_defconfig> [--check]
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

# (symbol, insert_anchor_mode, anchor_line_regex)
TOGGLES = [
    ("CONFIG_CPUSETS", "before", r"^CONFIG_CGROUP_CPUACCT=y$"),
    ("CONFIG_PROC_PID_CPUSET", "after", r"^CONFIG_CPUSETS=y$"),
    ("CONFIG_INET_UDP_DIAG", "after", r"^CONFIG_INET_TCP_DIAG=y$"),
    ("CONFIG_NETFILTER_XT_MATCH_OWNER", "before", r"^CONFIG_NETFILTER_XT_MATCH_POLICY=y$"),
    ("CONFIG_SDCARD_FS", "before", r"^CONFIG_SDCARD_FS_XATTR=y$"),
]

KEEP_REQUIRED = [
    "CONFIG_ZRAM=y",
    "CONFIG_CRYPTO_LZO=y",
    "CONFIG_SDCARD_FS_XATTR=y",
    "# CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE is not set",
]


def symbol_states(lines, sym):
    enabled = [i for i, l in enumerate(lines) if l == f"{sym}=y"]
    disabled = [i for i, l in enumerate(lines) if l == f"# {sym} is not set"]
    other = [
        i for i, l in enumerate(lines)
        if re.match(rf"^{re.escape(sym)}=", l) and l != f"{sym}=y"
    ]
    return enabled, disabled, other


def enable_symbol(lines, sym, anchor_mode, anchor_re):
    enabled, disabled, other = symbol_states(lines, sym)
    if enabled and not disabled and not other:
        if len(enabled) == 1:
            return lines, f"already enabled (line {enabled[0] + 1})"
        raise ValueError(f"{sym}: {len(enabled)} dənə `=y` sətri var (gözlənilən 1)")
    if disabled and not enabled and not other:
        if len(disabled) != 1:
            raise ValueError(f"{sym}: {len(disabled)} dənə disabled sətri var")
        idx = disabled[0]
        lines = list(lines)
        lines[idx] = f"{sym}=y"
        return lines, f"replaced disabled -> enabled (line {idx + 1})"
    if not enabled and not disabled and not other:
        # Symbol absent -> insert at verified anchor.
        anchors = [i for i, l in enumerate(lines) if re.match(anchor_re, l)]
        if len(anchors) != 1:
            raise ValueError(
                f"{sym}: baza sətri yoxdur, anchor {anchor_re!r} isə {len(anchors)} dəfə tapıldı"
            )
        a = anchors[0]
        idx = a if anchor_mode == "before" else a + 1
        lines = list(lines)
        lines.insert(idx, f"{sym}=y")
        return lines, f"inserted {anchor_mode} anchor (line {idx + 1})"
    raise ValueError(
        f"{sym}: ziddiyyətli/naməlum vəziyyət: enabled={len(enabled)} "
        f"disabled={len(disabled)} other={len(other)}"
    )


def verify(lines):
    errors = []
    for sym, _, _ in TOGGLES:
        enabled, disabled, other = symbol_states(lines, sym)
        if len(enabled) != 1 or disabled or other:
            errors.append(
                f"{sym}: enabled={len(enabled)} disabled={len(disabled)} other={len(other)}"
            )
    for req in KEEP_REQUIRED:
        if lines.count(req) != 1:
            errors.append(f"required line missing/duplicated: {req!r} ({lines.count(req)})")
    if any(re.match(r"^CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE=", l) for l in lines):
        errors.append("CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE=y QADAĞANDIR (L-009, ayrılmış dt.img)")
    return errors


def grep_report(lines):
    pat = re.compile(
        r"^(# )?(CONFIG_(SDCARD_FS|SDCARD_FS_XATTR|CPUSETS|PROC_PID_CPUSET|"
        r"INET_UDP_DIAG|NETFILTER_XT_MATCH_OWNER|BUILD_ARM_APPENDED_DTB_IMAGE|ZRAM|CRYPTO_LZO))"
    )
    return [f"{i + 1}:{l}" for i, l in enumerate(lines) if pat.match(l)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("defconfig", help="kernel/arch/arm/configs/j23g-dt_defconfig yolu")
    ap.add_argument("--check", action="store_true", help="yalnız yoxla, faylı dəyişmə")
    args = ap.parse_args()

    path = Path(args.defconfig)
    if not path.is_file():
        print(f"ERROR: defconfig tapılmadı: {path}", file=sys.stderr)
        return 1

    raw = path.read_bytes()
    sha_before = hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-8")
    lines = text.splitlines()
    print(f"INPUT: {path} ({len(lines)} sətir, {len(raw)} bayt)")
    print(f"SHA256 BEFORE: {sha_before}")

    if args.check:
        errs = verify(lines)
        for l in grep_report(lines):
            print("GREP:", l)
        if errs:
            for e in errs:
                print("CHECK FAIL:", e, file=sys.stderr)
            return 1
        print("CHECK PASS")
        return 0

    changed = False
    for sym, mode, anchor in TOGGLES:
        try:
            new_lines, msg = enable_symbol(lines, sym, mode, anchor)
        except ValueError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 2
        if new_lines != lines:
            changed = True
        lines = new_lines
        print(f"  {sym}: {msg}")

    errs = verify(lines)
    for l in grep_report(lines):
        print("GREP:", l)
    if errs:
        for e in errs:
            print("ERROR:", e, file=sys.stderr)
        return 3

    if changed:
        out = ("\n".join(lines) + "\n").encode("utf-8")
        tmp = path.with_suffix(path.suffix + ".stage2.tmp")
        tmp.write_bytes(out)
        tmp.replace(path)
        print(f"WROTE: {path} ({len(out)} bayt)")
    else:
        print("No change needed (artıq tətbiq olunub).")
    print(f"SHA256 AFTER:  {hashlib.sha256(path.read_bytes()).hexdigest()}")
    print("STAGE2 DEFCONFIG PATCH: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
