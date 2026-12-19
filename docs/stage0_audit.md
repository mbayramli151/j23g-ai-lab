# Stage 0.1 Audit — `j23g` Kernel, Device Tree & `3.10 eBPF` Backport

**Tarix:** 2026-12-19  
**Status:** `APPROVED` (canlı GitHub API/raw oxuması ilə təsdiqlənib)  
**Hədəf cihaz:** `SM-J200H` / `j23g` / Spreadtrum `SC8830` (`SC7730SE`), `armeabi-v7a` (`Cortex-A7`, 32-bit, non-Treble)

---

## 1. Kernel Repo və Versiya Müqayisəsi (`Makefile`)

| Repo | Branch | Kernel Versiyası | Son push | Qeyd |
| :--- | :--- | :--- | :--- | :--- |
| `https://github.com/parthibx24/android_kernel_samsung_j23g` | `cm-14.1` | `3.10.65` | `2018-05-15` | Orijinal baza (cihazdakı ROM-a uyğun) |
| `https://github.com/parthibx24/android_kernel_samsung_j23g` | `l2` | `3.10.84` | `2018-05-15` | Yenilənmiş 3.10 ağacı |
| `https://github.com/parthibx24/android_kernel_samsung_j23g` | `debug` | `3.10.108` | `2018-05-15` | `END-OF-LIFE` 3.10.108 |
| `https://github.com/j23g/android_kernel_samsung_j23g` | `cm-14.1`, `lineage-15`, `upstream` | `3.10.84` | `2018-01-07` | Fork (hamısı `3.10.84`) |
| `Vuhased/android_kernel_samsung_j23g` | `lineage-15.1-wip`, `lineage-16-without` | `3.10.84` | `2026-11-16` | README xəbərdarlığı: *"highly unstable and contains many bugs"* |

---

## 2. Kritik Düzəliş: `defconfig`, Toolchain və Boot Image Formatı

- **Doğru `defconfig`:** **`j23g-dt_defconfig`** (`j23g_defconfig` **DEYİL!**). `j23g`, `parthibx24` və hər iki `Vuhased` branch-ında `TARGET_KERNEL_CONFIG := j23g-dt_defconfig` kimi təsdiqlənib.
- **Defconfig əsas bayraqları:**
  - `CONFIG_LOCALVERSION="LineageOS@lzzy12"`
  - `CONFIG_MACH_J23G=y`
  - `CONFIG_MALI_PLATFORM_SC8830=y`
  - `CONFIG_CMDLINE="androidboot.hardware=sc8830 androidboot.bootdevice=sdio_emmc"`
  - `CONFIG_CMDLINE_EXTEND=y`
  - `# CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE is not set`
- **Toolchain (`scx35-common/board/kernel.mk`):**
  - `j23g@cm-14.1`: `TARGET_KERNEL_CROSS_COMPILE_PREFIX := arm-eabi-`, `KERNEL_TOOLCHAIN := .../arm-eabi-4.8/bin` (GCC 4.8/4.9).
  - `Vuhased@lineage-16-without`: `arm-linux-androideabi-` prefiksinə keçir.
- **Ayrılmış `dt.img` (TƏSDİQLƏNİB — `zImage-dtb` DEYİL!):**
  - `BOARD_KERNEL_SEPARATED_DT := true`
  - `arch/arm/boot/dts/Makefile` -> `sprd-scx35_j23g_rev00.dtb`
  - `mkbootimg.mk` -> `dtbToolCM` (`DTBTAGNAME := "sprd,sc-id = <"`), `--dt $(INSTALLED_DTIMAGE_TARGET)` və **`SEANDROIDENFORCE`** (`echo "SEANDROIDENFORCE" >> $@`).
- **Təsdiqlənmiş `boot.img` offset və bölmə ölçüləri:**
  - `BOARD_BOOTIMAGE_PARTITION_SIZE := 16777216` (16 MiB sərt limit)
  - `BOARD_RECOVERYIMAGE_PARTITION_SIZE := 16777216`
  - `BOARD_SYSTEMIMAGE_PARTITION_SIZE := 1572864000`
  - `BOARD_USERDATAIMAGE_PARTITION_SIZE := 5872025600`
  - `BOARD_CACHEIMAGE_PARTITION_SIZE := 209715200`
  - `BOARD_FLASH_BLOCK_SIZE := 131072`
  - `BOARD_KERNEL_BASE := 0x00000000`
  - `--kernel_offset 0x00008000`
  - `BOARD_RAMDISK_OFFSET := 0x01000000`
  - `BOARD_KERNEL_TAGS_OFFSET := 0x01d88000`
  - `BOARD_KERNEL_PAGESIZE := 2048`
- **Cihaz/Board identifikatorları:**
  - `TARGET_BOOTLOADER_BOARD_NAME := SC7730SE`
  - `TARGET_BOARD_PLATFORM := sc8830`
  - `TARGET_CPU_VARIANT := cortex-a7`
  - `TARGET_ARCH_VARIANT := armv7-a-neon`
  - `TARGET_OTA_ASSERT_DEVICE := SM-J200H,j23g,j23gdd`

---

## 3. Device/Vendor Ağacları (`j23g` vs `Vuhased`)

- **Baza (`cm-14.1`):**
  - `https://github.com/j23g/android_device_samsung_j23g` (`cm-14.1`, son push `2018-02-21`; digər branch-lar: `aex-n`, `aokp-n`)
  - `https://github.com/j23g/android_device_samsung_scx30g2-common` (`cm-14.1`, `2018-03-03`)
  - `https://github.com/j23g/android_device_samsung_scx35-common` (`cm-14.1`, `2018-03-03`)
- **`Vuhased` (`2026` WIP):**
  - `https://github.com/Vuhased/android_device_samsung_j23g` (`lineage-15.1-wip` `2026-02-18`, `lineage-16-without` `2026-11-16`)
  - `https://github.com/Vuhased/android_vendor_samsung_j23g` (`2026-11-16`)
  - `https://github.com/Vuhased/android_device_samsung_scx35-common`
  - **`lineage-15.1-wip` fərqləri:** `PRODUCT_FULL_TREBLE_OVERRIDE := true`, `BOARD_VNDK_VERSION := current`, `TARGET_ENABLE_NON_PIE_SUPPORT := true`, `BOARD_SECCOMP_FILTER := false`, `TARGET_USES_64_BIT_BINDER := false`, `BOARD_USE_MALI_TURBO := true`, `BOARD_ROOT_EXTRA_FOLDERS := efs vendor`, `androidboot.selinux=permissive`; `bcm4343` WLAN/BT rev bayraqlarını silir.
  - **`lineage-16-without` fərqləri:** `cm-14.1`-ə daha yaxın qalır; `arm-linux-androideabi-` prefiksi, `WITH_DEXPREOPT := true`, `WITH_DEXPREOPT_BOOT_IMG_AND_SYSTEM_SERVER_ONLY := true`; `BOARD_RIL_CLASS` və `BOARD_HARDWARE_CLASS` şərhə alınıb.

---

## 4. `acroreiser` `3.10 eBPF` Backport vs `BPF-less` Alternativi (Stage 3 Üçün)

- **İstinad repo:** `https://github.com/acroreiser/android_kernel_lenovo_a6010` (`lineage-23.2`, HEAD `ee419f701b`, push `2026-09-13`, `3.10.108`, `patchlevel.txt`: `2023-05-05`).
- **Toolchain:** **GCC** (`arm-none-eabi-`, Clang **DEYİL**), `-std=gnu89`, `-Os` + `-O2`.
- **Köçürülməsi QADAĞAN olan hissələr:** `-mcpu=cortex-a53` (`SC8830` = **`cortex-a7`**), `zImage-dtb` (`INDTB=-dtb`), MSM8916 driverləri/defconfig.
- **SoC-dən asılı olmayan backport həcmi (~1,300 commit):**
  - Core eBPF (`kernel/bpf/`: `btf.c`, `ringbuf.c`, `lpm_trie.c`, `devmap.c`, `map_in_map.c`, `cgroup.c`, `verifier.c`), `CONFIG_BPF_SYSCALL=y`, `CONFIG_BPF_JIT=y`, 32-bit ARM JIT (`arch/arm/net/bpf_jit_32.c`).
  - Networking/cgroup BPF (`CONFIG_CGROUP_BPF=y`, `CONFIG_NET_CLS_BPF=y`, `CONFIG_NET_ACT_BPF=y`, `CONFIG_NETFILTER_XT_MATCH_BPF=y`, `CONFIG_INET_DIAG_DESTROY=y`).
  - `CONFIG_PSI=y` (`kernel/sched/psi.c`), `CONFIG_MEMFD_CREATE=y` (`mm/shmem.c`), `CONFIG_ANDROID_BINDERFS=y` (`drivers/android/binderfs.c`), `epoll_pwait2`, `xfrm_interface`.
  - Spoof prefiksləri: `CONFIG_ANDROID_TREBLE_SPOOF_KERNEL_VERSION_PREFIX="4.9.337"`, `CONFIG_ANDROID_TREBLE_SPOOF_BPF_KERNEL_VERSION_PREFIX="5.4.295"`.
  - **2026-cı il Android 16 BP4A xəbərdarlığı:** `c4a6eb72` (`2026-06-03`) — *`bpf: fix bpf_attr (BPF_PROG_LOAD) ABI mismatch on BP4A`*. Yəni hətta 1,300 commitlik backport belə yeni Android ABI dəyişikliklərində sına bilir.
- **BPF-less alternativ:** `https://github.com/rigaz29/android_build_oppo_A37-23` ~1,300 kernel commit-i əvəzinə **BPF-less userspace patch zəncirini** sənədləşdirir (`zhafknight/los_patches`, 89 patch — LineageOS 23.2 / Galaxy Note N7000 kernel 3.0 nümunəsi).

---

## 5. Stage 1 Qərarı (Tövsiyə Olunan Plan)

- **İlk CI build:** eBPF **YOX** — təmiz **`j23g-dt_defconfig`** baseline build (`3.10.65` və ya `3.10.84`).
- **İstinad CI şablonu:** `https://github.com/trefeon/j105f` (`workflow_dispatch`, stok `dt.img` bayt-dəqiq yoxlama, `mkbootimg` v0 + `SEANDROIDENFORCE`, `zImage` müqayisəsi, `boot.img` ≤ `16 MiB` ölçüsü).
