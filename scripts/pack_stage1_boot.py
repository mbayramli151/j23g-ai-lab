#!/usr/bin/env python3
"""
Stage 1 boot_stage1_test.img dry-run packer for j23g-ai-lab.
Read-only: reads stock backup kernel.img (rb only), writes out_stage1/boot_stage1_test.img.
No device write, no flash, no backup modification.
"""
import struct, hashlib, os, sys

BACKUP_IMG = r'C:\Users\Muhammad\Desktop\sm-j200h-backup\j23g_bak\kernel.img'
NEW_ZIMAGE = r'out_stage1/zImage'
OUT_IMG = r'out_stage1/boot_stage1_test.img'
PAGE_SIZE = 2048
SEANDROID_MAGIC = b'SEANDROIDENFORCE'
BOOT_MAGIC = b'ANDROID!'
LIMIT_16MIB = 16 * 1024 * 1024

# Android boot_img_hdr v0 little-endian (STANDARD, 608 bytes, NO unused2):
# magic[8] + kernel_size + kernel_addr + ramdisk_size + ramdisk_addr
# + second_size + second_addr + tags_addr + page_size + dt_size + unused
# + name[16] + cmdline[512] + id[8*4]
# = 8 + 40 + 16 + 512 + 32 = 608 bytes
HDR_FMT = '<8s10I16s512s8I'
HDR_SIZE = struct.calcsize(HDR_FMT)
assert HDR_SIZE == 608, f"Header size mismatch: {HDR_SIZE} (expected 608)"

def align_up(size, align=PAGE_SIZE):
    return (size + align - 1) // align * align

def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()

def main():
    # 1. Read-only: open backup kernel.img with 'rb'
    if not os.path.exists(BACKUP_IMG):
        print(f"ERROR: backup not found: {BACKUP_IMG}")
        sys.exit(1)
    if not os.path.exists(NEW_ZIMAGE):
        print(f"ERROR: new zImage not found: {NEW_ZIMAGE}")
        sys.exit(1)

    with open(BACKUP_IMG, 'rb') as f:
        stock_data = f.read()

    if len(stock_data) < HDR_SIZE:
        print(f"ERROR: {BACKUP_IMG} too small for boot header ({len(stock_data)} < {HDR_SIZE})")
        sys.exit(1)

    hdr = struct.unpack_from(HDR_FMT, stock_data, 0)
    magic = hdr[0]
    if magic != BOOT_MAGIC:
        print(f"ERROR: bad magic {magic!r}, expected {BOOT_MAGIC!r}")
        sys.exit(1)

    kernel_size   = hdr[1]
    kernel_addr   = hdr[2]
    ramdisk_size  = hdr[3]
    ramdisk_addr  = hdr[4]
    second_size   = hdr[5]
    second_addr   = hdr[6]
    tags_addr     = hdr[7]
    page_size     = hdr[8]
    dt_size       = hdr[9]
    unused        = hdr[10]
    name          = hdr[11]
    cmdline       = hdr[12]
    id_vals       = hdr[13:21]

    print("=== Stock boot.img header (read-only, rb) ===")
    print(f"magic:        {magic!r}")
    print(f"kernel_size:  {kernel_size}")
    print(f"kernel_addr:  0x{kernel_addr:08x}")
    print(f"ramdisk_size: {ramdisk_size}")
    print(f"ramdisk_addr: 0x{ramdisk_addr:08x}")
    print(f"second_size:  {second_size}")
    print(f"second_addr:  0x{second_addr:08x}")
    print(f"tags_addr:    0x{tags_addr:08x}")
    print(f"page_size:    {page_size}")
    print(f"dt_size:      {dt_size}")
    print(f"unused:       {unused}")
    print(f"name:         {name.split(b'\x00')[0]!r}")
    cmdline_str = cmdline.split(b'\x00')[0]
    print(f"cmdline:      {cmdline_str!r}")

    # Verify cmdline starts with buildvariant=userdebug
    assert cmdline_str.startswith(b'buildvariant=userdebug'), \
        f"cmdline must start with b'buildvariant=userdebug', got {cmdline_str!r}"

    # Verify SEANDROIDENFORCE exists in stock
    se_off = stock_data.find(SEANDROID_MAGIC)
    print(f"SEANDROIDENFORCE in stock: offset {se_off}" if se_off >= 0 else "SEANDROIDENFORCE: NOT FOUND")

    # 2. Page-aligned offsets for stock ramdisk and dt extraction
    kernel_off = align_up(HDR_SIZE)                      # header padded to page
    ramdisk_off = kernel_off + align_up(kernel_size)     # after kernel, page-aligned
    dt_off = ramdisk_off + align_up(ramdisk_size)        # after ramdisk, page-aligned

    print(f"\n=== Stock layout offsets ===")
    print(f"header:    0 .. {HDR_SIZE-1} ({HDR_SIZE} bytes)")
    print(f"kernel:    {kernel_off} .. {kernel_off + kernel_size - 1} ({kernel_size} bytes)")
    print(f"ramdisk:   {ramdisk_off} .. {ramdisk_off + ramdisk_size - 1} ({ramdisk_size} bytes)")
    print(f"dt:        {dt_off} .. {dt_off + dt_size - 1} ({dt_size} bytes)")

    # Extract stock ramdisk and dt from page-aligned offsets
    stock_ramdisk = stock_data[ramdisk_off : ramdisk_off + ramdisk_size]
    stock_dt      = stock_data[dt_off : dt_off + dt_size]

    stock_ramdisk_sha = sha256_bytes(stock_ramdisk)
    stock_dt_sha = sha256_bytes(stock_dt)
    print(f"stock ramdisk SHA256: {stock_ramdisk_sha}")
    print(f"stock dt SHA256:      {stock_dt_sha}")

    # 3. Read new zImage
    with open(NEW_ZIMAGE, 'rb') as f:
        new_zimage = f.read()
    new_zimage_size = len(new_zimage)
    print(f"\nNew zImage size: {new_zimage_size}")

    # 4. Update kernel_size in header (keep all other fields as-is)
    new_hdr_fields = (
        magic,           # magic (kept)
        new_zimage_size, # kernel_size (UPDATED)
        kernel_addr,     # kernel_addr (kept)
        ramdisk_size,    # ramdisk_size (kept)
        ramdisk_addr,    # ramdisk_addr (kept)
        second_size,     # second_size (kept)
        second_addr,     # second_addr (kept)
        tags_addr,       # tags_addr (kept)
        page_size,       # page_size (kept)
        dt_size,         # dt_size (kept)
        unused,          # unused (kept)
        name,            # name[16] (kept)
        cmdline,         # cmdline[512] (kept)
        *id_vals,        # id[8] (kept)
    )
    new_header = struct.pack(HDR_FMT, *new_hdr_fields)
    assert len(new_header) == HDR_SIZE

    # 5. Build padded sections with 2048 alignment
    padded_header   = new_header.ljust(align_up(HDR_SIZE), b'\x00')
    padded_zimage   = new_zimage.ljust(align_up(new_zimage_size), b'\x00')
    padded_ramdisk  = stock_ramdisk.ljust(align_up(ramdisk_size), b'\x00')
    padded_dt       = stock_dt.ljust(align_up(dt_size), b'\x00')

    # 6. Assemble: padded_header + padded_new_zImage + padded_stock_ramdisk + padded_stock_dt + SEANDROIDENFORCE
    boot_img = padded_header + padded_zimage + padded_ramdisk + padded_dt + SEANDROID_MAGIC
    total_size = len(boot_img)

    print(f"\n=== Assembled boot_stage1_test.img ===")
    print(f"padded_header:   {len(padded_header)}")
    print(f"padded_zimage:   {len(padded_zimage)}")
    print(f"padded_ramdisk:  {len(padded_ramdisk)}")
    print(f"padded_dt:       {len(padded_dt)}")
    print(f"SEANDROIDENFORCE: {len(SEANDROID_MAGIC)}")
    print(f"TOTAL:           {total_size}")
    print(f"16 MiB limit:    {LIMIT_16MIB}")

    # 7. MƏCBURI SÜBUT ASSERT-LƏRİ (yoxlamadan PASS yazmaq QADAĞANDIR)
    assert boot_img[:8] == BOOT_MAGIC, f"magic mismatch: {boot_img[:8]!r}"
    assert padded_ramdisk[:2] == b'\x1f\x8b', f"ramdisk not gzip: {padded_ramdisk[:2]!r}"
    assert padded_dt[:4] in (b'QCDT', b'\xd0\x0d\xfe\xed', b'SPRD'), f"dt not DTB/DTIMG: {padded_dt[:4]!r}"
    assert boot_img[-16:] == SEANDROID_MAGIC, f"SEANDROIDENFORCE not at end: {boot_img[-16:]!r}"
    assert total_size <= LIMIT_16MIB, f"size {total_size} > 16 MiB {LIMIT_16MIB}"
    assert cmdline_str.startswith(b'buildvariant=userdebug'), f"cmdline wrong: {cmdline_str!r}"

    boot_sha256 = sha256_bytes(boot_img)
    print(f"\nSHA256: {boot_sha256}")
    print("  [PASS] magic == ANDROID!")
    print("  [PASS] ramdisk gzip magic \\x1f\\x8b")
    print("  [PASS] dt magic QCDT/DTB/SPRD")
    print("  [PASS] SEANDROIDENFORCE at last 16 bytes")
    print("  [PASS] size <= 16 MiB")
    print("  [PASS] cmdline starts with buildvariant=userdebug")

    # 8. Re-parse the output image and verify SHA256 match
    print(f"\n=== Re-parse verification of {OUT_IMG} ===")
    with open(OUT_IMG, 'wb') as f:
        f.write(boot_img)

    # Re-read and re-parse
    with open(OUT_IMG, 'rb') as f:
        out_data = f.read()

    out_hdr = struct.unpack_from(HDR_FMT, out_data, 0)
    assert out_hdr[0] == BOOT_MAGIC, "output magic mismatch"
    out_kernel_size = out_hdr[1]
    out_ramdisk_size = out_hdr[3]
    out_dt_size = out_hdr[9]
    print(f"output kernel_size: {out_kernel_size}")
    print(f"output ramdisk_size: {out_ramdisk_size}")
    print(f"output dt_size: {out_dt_size}")

    out_kernel_off = align_up(HDR_SIZE)
    out_ramdisk_off = out_kernel_off + align_up(out_kernel_size)
    out_dt_off = out_ramdisk_off + align_up(out_ramdisk_size)

    out_ramdisk = out_data[out_ramdisk_off : out_ramdisk_off + out_ramdisk_size]
    out_dt = out_data[out_dt_off : out_dt_off + out_dt_size]

    out_ramdisk_sha = sha256_bytes(out_ramdisk)
    out_dt_sha = sha256_bytes(out_dt)

    print(f"output ramdisk SHA256: {out_ramdisk_sha}")
    print(f"output dt SHA256:      {out_dt_sha}")

    assert out_ramdisk_sha == stock_ramdisk_sha, \
        f"ramdisk SHA256 mismatch: {out_ramdisk_sha} != {stock_ramdisk_sha}"
    assert out_dt_sha == stock_dt_sha, \
        f"dt SHA256 mismatch: {out_dt_sha} != {stock_dt_sha}"
    assert out_kernel_size == new_zimage_size, \
        f"kernel_size mismatch: {out_kernel_size} != {new_zimage_size}"

    print("  [PASS] output ramdisk SHA256 == stock ramdisk SHA256")
    print("  [PASS] output dt SHA256 == stock dt SHA256")
    print("  [PASS] output kernel_size == new zImage size")

    print(f"\nWrote: {OUT_IMG} ({total_size} bytes)")
    print(f"SHA256: {boot_sha256}")
    print("\nOVERALL: PASS")
    return 0

if __name__ == '__main__':
    sys.exit(main())
