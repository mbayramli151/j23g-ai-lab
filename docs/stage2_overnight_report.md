# Stage 2 Overnight Report — Android 8.1 Go (`lineage-15.1-wip`) kernel + boot dry-run + WSL2 audit

**Tarix:** 2026-12-20  
**Cihaz:** `SM-J200H` / `j23g` / `Spreadtrum SC8830` (`SC7730SE`, `armeabi-v7a`, 32-bit, non-Treble, 936 MB RAM)  
**Performans:** `Stage 2.2` (real patch set) + `Stage 2.3` (Stage 2 kernel CI + boot dry-run) + lokal WSL2 auditi — **tamamlandı**.

## 1. Qısa xülasə

| Bənd | Nəticə |
| :--- | :--- |
| `stage2_patches/` real mətn patch paketi | ✅ 9 fayl (8 patch + `README.md`) `R-01…R-12` üzrə real GitHub raw mənbələri əsasında |
| Stage 2 kernel CI (`kernel-build-stage2.yml`) | ✅ **PASS**, run **`50535407428`**, **ilk cəhddə**, 0 strike (`FAILURE_LOG.md` dəyişmədi) |
| `out_stage2/boot_stage2_test.img` dry-run (L-012) | ✅ **PASS**, 5,439,504 bayt (≤ 16 MiB), SHA256 `ae104d04ac822f7c0d7c8132981f4328a9bc171b38d04524497797f45cc32a2a` |
| Lokal WSL2 tam ROM build auditi (oxuma-only) | ❌ **NO-GO (disk)** — `C:`-də 75.71 GB boş (tələb 150–250 GB); RAM 15.73 GB sərhəddə; WSL2 distro quraşdırılmayıb |
| Cihaza yazma / flash | **0** — heç bir `adb push`/`fastboot`/`dd`/`Odin` icra edilmədi; backup yalnız `rb` oxundu |
| Repo-ya push | yalnız mətn/script/workflow; `out_stage1/`, `out_stage2/` `.gitignore`-dadır |

## 2. `stage2_patches/` patch paketi

Bütün fayllar əvvəlcə `Vuhased` / `j23g` `lineage-15.1-wip` (və `cm-14.1`) GitHub raw məzmunu ilə yoxlanılıb; hər dəyişiklik konkret riski (`R-XX`) bağlayır. Ətraflı cədvəl və baza SHA-256-ları `stage2_patches/README.md`-dədir.

| Fayl | Hədəf | Bağladığı risk | Nəticə (SHA-256) |
| :--- | :--- | :--- | :--- |
| `stage2_patches/device_j23g/AndroidProducts.mk` | `device/samsung/j23g/AndroidProducts.mk` | R-11 | `PRODUCT_MAKEFILES` → `$(LOCAL_DIR)/lineage.mk` (`b2eb387c…162a`) |
| `stage2_patches/device_j23g/vendorsetup.sh` | `device/samsung/j23g/vendorsetup.sh` | R-11 | `lineage_j23g-${i}` (`eng userdebug user`) (`8d1c4712…a96e`) |
| `stage2_patches/device_j23g/lineage.mk` | `device/samsung/j23g/lineage.mk` | R-01, R-11 | `PRODUCT_FULL_TREBLE_OVERRIDE := true` çıxarıldı; `device/samsung/j23g/j23g.mk` (`1fff6867…e8a65`) |
| `stage2_patches/device_j23g/j23g.mk` | `device/samsung/j23g/j23g.mk` | R-02 | `$(SRC_TARGET_DIR)/product/go_defaults.mk` inherit → `ro.config.low_ram=true`, heap 128m/256m, `ro.lmk.*` (`ee5e325e…cf0a`) |
| `stage2_patches/device_j23g/BoardConfig.mk` | `device/samsung/j23g/BoardConfig.mk` | R-01, R-12 | `PRODUCT_FULL_TREBLE_OVERRIDE` + `BOARD_VNDK_VERSION` çıxarıldı; `BOARD_WLAN_DEVICE_REV := bcm4343`, `WIFI_BAND := 802_11_ABG`, `WIFI_DRIVER_NVRAM_PATH_PARAM`, `USE_BLUETOOTH_BCM4343 := true`, BT include/config flag-ları qaytarıldı (`2dfc8c41…742e`) |
| `stage2_patches/device_j23g/fstab.sc8830` | `device/samsung/j23g/rootdir/fstab.sc8830` | R-05 | canlı `SM-J200H` `by-name` case-i: `SYSTEM`, `CACHE`, `KERNEL`, `HIDDEN`, `RECOVERY` BÖYÜK; `efs`, `prodnv`, `userdata` kiçik (`aa715717…1c60`) |
| `stage2_patches/scx30g2_common/system.prop` | `device/samsung/scx30g2-common/system.prop` | R-03 (L-002) | `ro.config.zram.compressor=lzo` (kernel-də LZ4 yox, `CONFIG_CRYPTO_LZO=y` var), `ro.config.zram.disksize=320M` (256–384 MB aralığı) (`7745c2b9…acfa9`) |
| `stage2_patches/kernel/apply_stage2_defconfig.py` | `kernel/samsung/j23g/arch/arm/configs/j23g-dt_defconfig` | R-04 (+16 pariteti) | 5 simvol: `CONFIG_SDCARD_FS=y`, `CONFIG_CPUSETS=y`, `CONFIG_PROC_PID_CPUSET=y`, `CONFIG_INET_UDP_DIAG=y`, `CONFIG_NETFILTER_XT_MATCH_OWNER=y`; idempotent, `--check` rejimi, `grep` çıxışı, `CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE=y` QADAĞA assert-i |
| `stage2_patches/local_manifest_los151.xml` | WSL2 `.repo/local_manifests/local_manifest_los151.xml` | R-06 (pin) | bütün 8 repo SHA ilə pin; `vendor/samsung/scx30g2-common` = `j23g/android_vendor_samsung_scx30g2-common@cm-14.1`; `hardware/sprd` = `Vuhased/android_hardware_sprd@lineage-16-without` (açıq R-06 xəbərdarlığı ilə) |

**Defconfig patch nəticəsi (real run):** `j23g-dt_defconfig` 3,479 sətir / 88,732 B (`0af5ed1b…0f9d6`) → 3,481 sətir / 88,743 B (`6e10340864af1723a13d3c84119afb4064fa37b02b11580c8612653fbf248c8a`).  
**`grep` sübutu (Kconfig, `lineage-15.1-wip`):** `fs/sdcardfs/Kconfig` (`config SDCARD_FS`), `fs/Kconfig` (`source "fs/sdcardfs/Kconfig"`), `init/Kconfig` (`config CPUSETS`, `config PROC_PID_CPUSET`), `net/ipv4/Kconfig` (`config INET_UDP_DIAG`, `CONFIG_INET_DIAG=y` + `CONFIG_IPV6=y` bazada var), `net/netfilter/Kconfig` (`config NETFILTER_XT_MATCH_OWNER`, `CONFIG_NETFILTER_ADVANCED=y` bazada var).

`.gitignore`-a `out_stage2/` əlavə edildi (binary fayllar push olunmur).

## 3. Stage 2 kernel CI nəticəsi

**Workflow:** `.github/workflows/kernel-build-stage2.yml` (köhnə `kernel-build.yml` dəyişdirilmədi).  
**Commit:** `383493e` (`feat(stage2): real LOS 15.1 Go patch set + Stage 2 kernel CI workflow + packer`) → `origin/master`.  
**Run:** [`50535407428`](https://github.com/mbayramli151/j23g-ai-lab/actions/runs/50535407428) — `workflow_dispatch`, ref `master`.

| Göstərici | Dəyər |
| :--- | :--- |
| Status / conclusion | `completed` / **`success`** (ilk cəhd, **0 strike**) |
| Başlanğıc → bitmə (UTC) | `2026-12-19T20:23:03Z` → `2026-12-19T20:31:26Z` (**8m23s**) |
| Job (`build-kernel-stage2`, ID `155931060057`) | `success` (`20:23:12Z` → `20:31:25Z`); build addımı `20:28:22Z` → `20:31:22Z` (**3m**) |
| Kernel repo / branch / defconfig | `Vuhased/android_kernel_samsung_j23g@lineage-15.1-wip` (`d6def4aa…e5fc32`) / `j23g-dt_defconfig` / Linux `3.10.84` |
| Toolchain | AOSP `arm-eabi-4.8`, branch `lollipop-release` (`arm-eabi-gcc (GCC) 4.8`), açıq `CROSS_COMPILE=$GITHUB_WORKSPACE/toolchain/bin/arm-eabi-` (L-010/L-011) |
| Host GCC | `HOSTCFLAGS="-fcommon"` (L-010) |
| Defconfig patch addımı | `STAGE2 DEFCONFIG PATCH: PASS` (5 simvol dəyişdi, `--check` PASS) |
| `out/.config` assert-ləri | `CONFIG_SDCARD_FS=y`, `CONFIG_CPUSETS=y`, `CONFIG_PROC_PID_CPUSET=y`, `CONFIG_INET_UDP_DIAG=y`, `CONFIG_NETFILTER_XT_MATCH_OWNER=y`, `CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE` set deyil — hamısı PASS |
| `zImage` | **3,954,200 bayt** (≈3.8 MiB, ≤ 16 MiB) — SHA-256 `3b31f936c11d10c82367d4799dd8cdff8fea73891de9fb71d5fc03f5fe0b94a2` |
| `dtb` (`sprd-scx35_j23g_rev00.dtb`) | **103,036 bayt** (Device Tree Blob v17) — SHA-256 `92ccef77fcb5bffd23fa8430f0991617b192c16bf647a1c0d93bb647187f00d4` |
| Artifact (`j23g-stage2-zimage-dtb`) | yükləndi → `out_stage2/zImage`, `out_stage2/dts/sprd-scx35_j23g_rev00.dtb` (zip SHA-256 `2f755ff849b1a7ac51edd63ffcbc0c72d1049416dec33f4edabf4c4ff132b66b`) |
| Xəta addımları (`filtered-error-log`, `filter_log.py`) | `skipped` (FAIL yoxdur) — `FAILURE_LOG.md`-ə yeni sətir əlavə olunmadı |

Qeyd: Stage 2 `zImage` (3,954,200 B) Stage 1 `zImage`-indən (5,474,248 B) kiçikdir — fərqli (`15.1-wip`) defconfig/konfiqurasiyadır; hər ikisi `≤ 16 MiB` gate-dən keçir. Yeni dtb ölçüsü Stage 1 ilə eynidir (103,036 B), lakin SHA-256 fərqlidir (yeni build).

## 4. `out_stage2/boot_stage2_test.img` dry-run (L-012)

**Packer:** `scripts/pack_stage2_boot.py` (L-012 formatı: `<8s10I16s512s8I` = **608 bayt** header, `PAGE_SIZE=2048`, page-aligned offset-lər, 16 MiB limit, re-parse SHA-256 assert-ləri).

**Girdilər (yalnız oxunur):**

| Fayl | Ölçü | SHA-256 |
| :--- | ---: | :--- |
| stok `kernel.img` (`C:\Users\Muhammad\Desktop\sm-j200h-backup\j23g_bak\kernel.img`, `rb`) | 16,777,216 B | `cfb79d75db919d875c4b1368bc041cf9dbb21ab164f63810cece4d6316ccef1f1` |
| Stage 2 `out_stage2/zImage` | 3,954,200 B | `3b31f936c11d10c82367d4799dd8cdff8fea73891de9fb71d5fc03f5fe0b94a2` |
| stok ramdisk (header-dən, offset 3,962,880) | 1,375,318 B | `32915739adf2dbba052d3509125532fcf99763bed4bacd599e51f3374883ebf9` |
| stok dt (offset 5,339,136) | 106,496 B | `6fbcc39c21f2fc07d1d854e0ff21b96c154052158d3faf9689f82cdd5a3324fe` |

**Stok boot.img v0 header (dəyişməyən sahələr):** `magic=ANDROID!`, `kernel_addr=0x00008000`, `ramdisk_size=1,375,318`, `ramdisk_addr=0x01000000`, `second_size=0`, `second_addr=0x00f00000`, `tags_addr=0x01d88000`, `page_size=2048`, `dt_size=106,496`, `cmdline=buildvariant=userdebug`; yalnız `kernel_size` 3,959,128 → **3,954,200** yeniləndi.

| Bölmə | Padded ölçü (bayt) |
| :--- | ---: |
| header (608 → 2048) | 2,048 |
| yeni zImage (3,954,200 → 3,954,688) | 3,954,688 |
| stok ramdisk (1,375,318 → 1,376,256) | 1,376,256 |
| stok dt (106,496) | 106,496 |
| `SEANDROIDENFORCE` | 16 |
| **Ümumi** | **5,439,504** |
| 16 MiB limit | 16,777,216 → **✅ BƏLƏ (32.4%)** |

**L-012 assert-ləri (hamısı PASS):**

| Assert | Nəticə |
| :--- | :--- |
| `boot_img[:8] == b"ANDROID!"` | ✅ PASS |
| `padded_ramdisk[:2] == b"\x1f\x8b"` (gzip) | ✅ PASS |
| `padded_dt[:4] in (QCDT, \xd0\x0d\xfe\xed, SPRD)` | ✅ PASS (`\xd0\x0d\xfe\xed`, DTB) |
| `boot_img[-16:] == b"SEANDROIDENFORCE"` | ✅ PASS |
| `len(boot_img) <= 16,777,216` | ✅ PASS (5,439,504) |
| `cmdline.startswith(b"buildvariant=userdebug")` | ✅ PASS |
| Re-parse: output ramdisk SHA-256 == stock ramdisk | ✅ PASS (`32915739…3ebf9`) |
| Re-parse: output dt SHA-256 == stock dt | ✅ PASS (`6fbcc39c…324fe`) |
| Re-parse: output `kernel_size` == yeni zImage ölçüsü | ✅ PASS (3,954,200) |

**Çıxış:** `out_stage2/boot_stage2_test.img` — **5,439,504 bayt**, SHA-256 `ae104d04ac822f7c0d7c8132981f4328a9bc171b38d04524497797f45cc32a2a`.  
`out_stage2/` `.gitignore`-dadır → repo-ya push olunmadı. Cihaza heç nə yazılmadı/flash edilmədi.

## 5. Lokal WSL2 tam ROM build auditi (yalnız oxuma)

Sorğular: `Get-PSDrive -PSProvider FileSystem`, `Get-CimInstance Win32_ComputerSystem`, `Win32_OperatingSystem`, `Win32_Processor`, `wsl --list --verbose`, `wsl --status`.

| Metrik | Nəticə |
| :--- | :--- |
| `Get-PSDrive` (FileSystem) | yalnız **`C:`** — Used **399.44 GB**, Free **75.71 GB** |
| `Win32_LogicalDisk` | `C:` (DriveType 3, Fixed): Size **475.14 GB**, Free 75.71 GB |
| `Win32_ComputerSystem` | `DESKTOP-RJ5GQFQ`, 1 processor, 16 logical processors, **TotalPhysicalMemory 15.73 GB** |
| OS | Microsoft Windows 11 Pro, Version `10.0.26300`; TotalVisibleMemory **15.73 GB**, FreePhysical **4.36 GB**, TotalVirtual **39.28 GB** |
| CPU | 13th Gen Intel Core i5-13500H — **12 cores / 16 logical** |
| `wsl --list --verbose` | **exit code `-1` (`4294967295`)**, stdout (verbatim): `Windows Subsystem for Linux has no installed distributions.` + `You can resolve this by installing a distribution with the instructions below:` + `Use 'wsl.exe --list --online' to list available distributions` + `and 'wsl.exe --install <Distro>' to install.` |
| `wsl --status` | exit code `0`, `Default Version: 2` (WSL2 kernel quraşdırılıb, amma **distro yoxdur**) |

**Tam LineageOS 15.1 ROM build tələbi (lokal):** 150–250 GB boş disk, 8–16 GB RAM.

**Qiymətləndirmə:**

| Resurs | Tələb | Mövcud | Hökm |
| :--- | :--- | :--- | :--- |
| Disk (boş) | 150–250 GB | **75.71 GB** (`C:`) | ❌ **BLOCKER** — minimumdan ~74 GB azdır (artıq 399.44 GB tutulub; ən azı ~75–175 GB boşaltmaq və ya xarici SSD lazımdır) |
| RAM | 8–16 GB | **15.73 GB** (boş 4.36 GB) | ⚠️ **SƏRHƏDDƏ** — texniki olaraq aralığın yuxarısındadır; `-j4…6` və host swap/zram ilə mümkündür, amma eyni vaxtda ağır tətbiqlər açıq olmamalıdır |
| CPU | — | i5-13500H 12C/16T | ✅ Kifayətdir (build `-j4…6` ilə məhdudlaşdırılmalı) |
| WSL2 | Distro hazır | Default Version 2, **distro yoxdur** | ⚠️ `wsl --install -d Ubuntu-22.04` lazımdır (~5–10 GB əlavə disk) |

**Ümumi hökm: NO-GO (hazırda bu PC-də tam ROM build mümkün deyil) — əsas bloklayıcı diskdir.** `C:`-də 75.71 GB boş yer 150–250 GB tələbini qarşılamır; WSL2 distro da quraşdırılmayıb. RAM (15.73 GB) və CPU (16 thread) kifayətdir.

## 6. Açıq risklər

| Risk | Status | Qeyd |
| :--- | :--- | :--- |
| R-06 — `hardware/sprd` üçün `lineage-15.1` branch-ı yoxdur | **AÇIQ** | Manifest-də `Vuhased/android_hardware_sprd@lineage-16-without` (`d726d687…`) pin olunub; 15.1 uyğunluğu yoxlanılmayıb |
| R-14 — Vuhased kernel cihazda boot testi olunmayıb | **AÇIQ** | Stage 2 `zImage` + `boot_stage2_test.img` statik olaraq PASS; real cihaz testi hələ yoxdur (flash QADAĞAN) |
| R-15 — `/system` 1.4 GB limiti | **AÇIQ** | Real `system.img` hələ build olunmayıb |
| R-16 — SELinux permissive (14.1 policy) | **QƏBUL** (PoC permissive) | Stage 3 sərtləşdirmə |
| Lokal disk (yeni bloklayıcı) | **AÇIQ** | `C:`-də 75.71 GB boş; ≥150 GB (tövsiyə 250 GB) lazımdır |

## 7. Sabah üçün TƏK növbəti addım

**Lokal WSL2 build mühitini hazırla:** `C:` diskindən ən azı **150 GB** (tövsiyə 250 GB) boş yer aç (və ya xarici/NVMe SSD bağla) və `wsl --install -d Ubuntu-22.04` ilə WSL2 distro quraşdır; sonra `repo init -u https://github.com/LineageOS/android.git -b lineage-15.1`, `stage2_patches/local_manifest_los151.xml`-i `.repo/local_manifests/`-ə qoy, `repo sync -c -j4` et və `stage2_patches/README.md`-dəki patch-ləri tətbiq edib `lineage_j23g-userdebug` (və ya `-eng`) build-i başlat.
