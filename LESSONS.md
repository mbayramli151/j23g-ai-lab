# LESSONS — Məcburi Qaydalar (`Builder` hər işdən əvvəl OXUMALIDIR!)

> **Qayda:** Hər yeni tapşırıqdan əvvəl `j23g-builder` bu faylı oxuyur. Hər `REJECT` və ya build/test xətasından sonra `j23g-auditor` buraya yeni `L-XXX` qaydası əlavə edir.

- **`L-001` (`j23g != j2lte`):** Heç vaxt `j2lte`, `exynos`, `3475`, `SM-J200F/G/M/Y`, `arm64` fayllarını götürmə və ya istinad etmə. Yalnız **`j23g` / `SM-J200H` / `SC8830` / `armeabi-v7a`**.
- **`L-002` (SD swap yoxdur):** Köhnə microSD kartda `swapon` / RAM expander təklif etmə. RAM üçün yalnız ZRAM (256–384 MB) / LMK / debloat.
- **`L-003` (Bulud həddi):** GitHub Actions-a tam AOSP/LineageOS ROM sync yazma — yalnız **standalone kernel** və ya **TWRP** build.
- **`L-004` (GSI tələsi):** `a64`, `arm32_binder64` və `arm64` GSI-lər SC8830-da **açılmır**; `arm` A-only GSI isə Android 12-dən sonra ləğv edilib.
- **`L-005` (Windows alətləri):** PowerShell-də `npx` əvəzinə **`npx.cmd`** işlət. Kernel/ext4/ramdisk redaktəsini **yalnız WSL2** içində et.
- **`L-006` (EFS backup):** `TWRP 3.0.2-1-ashyx` CLI `E` bayrağına etibar etmə; EFS artıq xam `efs.img` (`mmcblk0p17`) kimi PC-dədir.
- **`L-007` (Log gigiyenası):** Tam build loqunu AI kontekstinə **heç vaxt** yapışdırma. Həmişə `python3 scripts/filter_log.py <log>` çıxışını (`logs/latest_error.txt`) ver.
- **`L-008` (Sübut qaydası):** Kernel API-ləri üçün `3.10.65` mənbəsində **grep ilə təsdiq** etmədən patch yazma (hallüsinasiya qadağandır).
- **`L-009` (`j23g` Defconfig / Separated DTB / Cortex-A7):** Həmişə **`j23g-dt_defconfig`** (not `j23g_defconfig`), **ayrılmış `dt.img`** (`sprd-scx35_j23g_rev00.dtb`, `# CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE is not set`), **`SEANDROIDENFORCE`** və `≤ 16 MiB` (`16,777,216` bayt) `boot.img` limitindən istifadə et. `acroreiser` və ya digər ağaclardan `zImage-dtb`, `-mcpu=cortex-a53` (`SC8830` = `cortex-a7`) və ya MSM8916 driverlərini **heç vaxt** köçürmə.
- **`L-010` (Linux 3.10 + Ubuntu 22.04 host GCC / `CROSS_COMPILE`):** Ubuntu 22.04 (GCC 10+) üzərində Linux 3.10 yığarkən `scripts/dtc` `yylloc` xətasını önləmək üçün həmişə **`HOSTCFLAGS="-fcommon"`** ver və `CROSS_COMPILE` üçün yalnız `GITHUB_PATH`-ə güvənməyib **mütləq yol** (`$GITHUB_WORKSPACE/toolchain/bin/arm-eabi-`) ötür.
- **`L-011` (AOSP `arm-eabi-4.8`master vs `lollipop-release`):** AOSP `arm-eabi-4.8` master branch indi-də `/ yoxdur / boşaldı`. Həmm də `lollipop-release` branch (və ya `android-5.1.1_r38`) aktivdir; həmişa `-b lollipop-release` (və ya `-b android-5.1.1_r38`) işlət.
- **`L-012` (Android boot_img_hdr v0 = 608 bayt, page-aligned ramdisk/dt):** `boot_img_hdr` v0 formatı **608 bayt** olmalı (`<8s10I16s512s8I`, `unused2[4]` YOXDUR). Ramdisk və dt yalnız **PAGE-ALIGNED** offset-lərdən kəsilməlidir (`ramdisk_off = PAGE_SIZE + align_up(kernel_size)`, `dt_off = ramdisk_off + align_up(ramdisk_size)`). Məbni asserts: `boot_img[:8] == b"ANDROID!"`, `ramdisk[:2] == b"\x1f\x8b"` (gzip), `dt[:4] in (QCDT, \xd0\x0d\xfe\xed, SPRD)`, `boot_img[-16:] == b"SEANDROIDENFORCE"`, `len <= 16 MiB`, outputs re-parse edilib stock SHA256 ilə müqayisə olunur.
