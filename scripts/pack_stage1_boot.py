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

# boot_img_hdr v0 little-endian:
# magic[8] + kernel_size + kernel_addr + ramdisk_size + ramdisk_addr
# + second_size + second_addr + tags_addr + page_size + dt_size
# + unused + unused2[4] + name[16] + cmdline[512] + id[8*4]
# = 8 + 40 + 4 + 16 + 512 + 32 = 612 bytes
HDR_FMT = '<8s10I4s16s512s8I'
HDR_SIZE = struct.calcsize(HDR_FMT)
assert HDR_SIZE == 612, f"Header size mismatch: {HDR_SIZE}"

def align_up(size, align=PAGE_SIZE):
    return (size + align - 1) // align * align

def read_backup_header(path):
    with open(path, 'rb') as f:
        data = f.read()
    if len(data) < HDR_SIZE:
        print(f"ERROR: {path} too small for boot header ({len(data)} < {HDR_SIZE})")
        sys.exit(1)
    hdr = struct.unpack_from(HDR_FMT, data, 0)
    magic = hdr[0]
    if magic != BOOT_MAGIC:
        print(f"ERROR: bad magic {magic!r}, expected {BOOT_MAGIC!r}")
        sys.exit(1)
    return data, hdr

def main():
    # 1. Read-only: open backup kernel.img with 'rb'
    if not os.path.exists(BACKUP_IMG):
        print(f"ERROR: backup not found: {BACKUP_IMG}")
        sys.exit(1)
    if not os.path.exists(NEW_ZIMAGE):
        print(f"ERROR: new zImage not found: {NEW_ZIMAGE}")
        sys.exit(1)

    stock_data, hdr = read_backup_header(BACKUP_IMG)

    magic = hdr[0]
    kernel_size = hdr[1]
    kernel_addr = hdr[2]
    ramdisk_size = hdr[3]
    ramdisk_addr = hdr[4]
    second_size = hdr[5]
    second_addr = hdr[6]
    tags_addr = hdr[7]
    page_size = hdr[8]
    dt_size = hdr[9]
    unused = hdr[10]
    unused2 = hdr[11]
    name = hdr[12]
    cmdline = hdr[13]
    id_vals = hdr[14:22]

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
    print(f"cmdline:      {cmdline.split(b'\x00')[0]!r}")

    # Verify SEANDROIDENFORCE exists in stock
    se_off = stock_data.find(SEANDROID_MAGIC)
    print(f"SEANDROIDENFORCE in stock: offset {se_off}" if se_off >= 0 else "SEANDROIDENFORCE: NOT FOUND")

    # 2. Read new zImage
    with open(NEW_ZIMAGE, 'rb') as f:
        new_zimage = f.read()
    new_zimage_size = len(new_zimage)
    print(f"\nNew zImage size: {new_zimage_size}")

    # 3. Update kernel_size in header (keep all other fields as-is)
    new_hdr_fields = (
        magic,           # magic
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
        unused2,         # unused2[4] (kept)
        name,            # name[16] (kept)
        cmdline,         # cmdline[512] (kept)
        *id_vals,        # id[8] (kept)
    )
    new_header = struct.pack(HDR_FMT, *new_hdr_fields)
    assert len(new_header) == HDR_SIZE

    # 4. Build padded sections with 2048 alignment
    padded_header = new_header.ljust(align_up(HDR_SIZE), b'\x00')
    padded_zimage = new_zimage.ljust(align_up(new_zimage_size), b'\x00')
    padded_ramdisk = stock_data[HDR_SIZE:HDR_SIZE + ramdisk_size].ljust(align_up(ramdisk_size), b'\x00')
    padded_dt = stock_data[HDR_SIZE + ramdisk_size:HDR_SIZE + ramdisk_size + dt_size].ljust(align_up(dt_size), b'\x00')

    # 5. Assemble: padded_header + padded_new_zImage + padded_stock_ramdisk + padded_stock_dt + SEANDROIDENFORCE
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
    print(f"FITS:            {total_size <= LIMIT_16MIB}")

    # 6. Validate
    checks = []
    checks.append(("magic == ANDROID!", boot_img[:8] == BOOT_MAGIC))
    checks.append(("size <= 16 MiB", total_size <= LIMIT_16MIB))
    checks.append(("SEANDROIDENFORCE at last 16 bytes", boot_img[-16:] == SEANDROID_MAGIC))

    sha256 = hashlib.sha256(boot_img).hexdigest()
    print(f"\nSHA256: {sha256}")

    all_pass = all(ok for _, ok in checks)
    for desc, ok in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {desc}")
    print(f"\nOVERALL: {'PASS' if all_pass else 'FAIL'}")

    # 7. Write output (binary, to out_stage1/)
    os.makedirs(os.path.dirname(OUT_IMG), exist_ok=True)
    with open(OUT_IMG, 'wb') as f:
        f.write(boot_img)
    print(f"\nWrote: {OUT_IMG} ({total_size} bytes)")
    print(f"SHA256: {sha256}")

    return 0 if all_pass else 1

if __name__ == '__main__':
    sys.exit(main())
