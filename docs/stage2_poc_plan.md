# Stage 2.1 Audit & Stage 2 PoC Plan — Android 8.1 Go vs Android 9 Go (`j23g`)

**Tarix:** 2026-12-19  
**Status:** `RESEARCH COMPLETE — PLAN READY (qərar: Stage 2 PoC bazası Android 8.1 / lineage-15.1-wip)`  
**Hədəf cihaz:** `SM-J200H` / `j23g` / Spreadtrum `SC8830` (`SC7730SE`), 32-bit `armeabi-v7a`, non-Treble, `936 MB` RAM, `/system` `~1.4 GB` (`mmcblk0p25`)

**Metod (read-only):** Bütün faktlar GitHub API (`gh api`) və `raw.githubusercontent.com` üzərindən oxundu; heç bir repo lokal clone edilmədi, binary fayl yazılmadı, cihaza heç nə yazılmadı/flash edilmədi, orijinal backup qovluğuna toxunulmadı. `j2lte`/`exynos`/`3475`/`arm64` fayllarına baxılmadı (L-001, L-004). Aşağıda hər tapıntının yanında **real URL və file path** var; yoxlanmayanlar açıq şəkildə **“yoxlanılmadı / tapılmadı”** kimi işarələnib.

---

## 1. Pin edilmiş repo / branch / HEAD-lər (2026-12-19 anı)

| Repo | Branch | HEAD SHA | Son push | Qeyd |
| :--- | :--- | :--- | :--- | :--- |
| `j23g/android_device_samsung_j23g` | `cm-14.1` | `1b0ab050520226d318b3101ef31e4917d80d5a4d` | `2018-02-21` | 32 blob; 3.10.65 baza; digər branch: `aex-n`, `aokp-n` |
| `j23g/android_device_samsung_scx30g2-common` | `cm-14.1` | `7fc97b3e0fe827d2a6b24e8cae446223afc962f5` | `2018-03-03` | 30 blob; `system.prop`, `rootdir`, `configs` |
| `j23g/android_device_samsung_scx35-common` | `cm-14.1` | `24ded62b7ef7d6199e4c0d13dfa4552b9ec9a321` | `2018-03-03` | `board/*.mk`, `product/*.mk` |
| `Vuhased/android_device_samsung_j23g` | `lineage-15.1-wip` | `7eabd2f76fe0969b50c870988ec52574f7f16c0a` | `2026-05-24` | 46 blob; README xəbərdarlığı yox |
| `Vuhased/android_device_samsung_j23g` | `lineage-16-without` | `49ede4731f04cdeab7912cddd5629e13abee9690` | `2026-11-16` | 14 blob; README: **“highly unstable and contains many bugs”** |
| `Vuhased/android_vendor_samsung_j23g` | `lineage-15.1-wip` | `b129fece7aeb00998b03bae4b353198eb05f23dd` | `2026-10-12` | 9 blob; yalnız 5 proprietary fayl |
| `Vuhased/android_vendor_samsung_j23g` | `lineage-16-without` | `33e38383c6510421a9bf1e631c8a4cd4a1b4756f` | `2026-11-16` | 9 blob; eyni 5 fayl |
| `Vuhased/android_device_samsung_scx35-common` | `lineage-15.1-wip` | `7cc60081e27ff428889240a189f243dc5d7248c0` | `2026-05-24` | 189 blob; `board/kernel.mk`, `product/*`, `sepolicy` |
| `Vuhased/android_device_samsung_scx35-common` | `lineage-16-without` | `314f3ecbc656785652ee4591e3a1212591c55999` | `2026-11-16` | 192 blob; `manifest.xml`, `board/vintf.mk`, `product/hidl.mk`, `legacy_14.1/` |
| `Vuhased/android_device_samsung_scx30g2-common` | `lineage-15.1-wip` | `e656bccd06b08358b995ccfd844258f8dcd5201e` | `2026-02-18` | `system.prop`, `rootdir`, `configs` |
| `Vuhased/android_device_samsung_scx30g2-common` | `lineage-16-without` | `cf7f22cdf538274387078e4e0910d382956f9d61` | `2026-11-16` | 30 blob; `libgpspc`/`libefuse` çıxarılıb |
| `Vuhased/android_device_samsung_sprd-common` | `lineage-15.1-wip` / `lineage-16-without` | `21a3a653…` / `1316b4bb…` | `2026-11-16` | 5 blob; 16-da RIL `BOARD_PROVIDES_RILD/LIBRIL` söndürülüb |
| `Vuhased/android_vendor_samsung_scx30g2-common` | **yalnız** `lineage-16-without` | `ab0b79ad265ac4eea6ec97696f87a610023208e2` | `2026-11-16` | 45 blob; `lineage-15.1-wip` branch-ı **YOXDUR** |
| `Vuhased/android_hardware_sprd` | **yalnız** `lineage-16-without` | `d726d6875b718ae5f96178a189024b72e4ccc4b1` | `2026-11-16` | `lineage-15.1` branch-ı **YOXDUR** |
| `Vuhased/android_kernel_samsung_j23g` | `lineage-15.1-wip` | `d6def4aaee3181d72bbfcaf8f2837a9774e5fc32` | `2026-05-24` | Linux `3.10.84` (`Makefile`: 3.10.84) |
| `Vuhased/android_kernel_samsung_j23g` | `lineage-16-without` | `1597c0b53ca37d2f7d83dbc3551d032436f27676` | `2026-11-16` | Linux `3.10.84`; README xəbərdarlığı var |

**Mənbələr:** `https://api.github.com/repos/<repo>/branches`, `https://github.com/<repo>/tree/<branch>`  
**Vuhased repo siyahısı:** `https://api.github.com/users/Vuhased/repos?per_page=100` — `android_device_samsung_scx30g2-common`, `android_device_samsung_scx35-common`, `android_device_samsung_sprd-common`, `android_vendor_samsung_scx30g2-common`, `android_hardware_sprd` üçün hamısı 2026-11-16 push olunub.

> ⚠️ `Vuhased/android_vendor_samsung_scx30g2-common` və `Vuhased/android_hardware_sprd` yalnız `lineage-16-without` branch-ı daşıyır; `lineage-15.1-wip` branch-ı GitHub API-də **tapılmadı**.

---

## 2. Stage 2.1 — `BoardConfig` / `BoardConfigCommon` açarları (real dəyərlər)

| Açar | `cm-14.1` (j23g) | `lineage-15.1-wip` (Vuhased) | `lineage-16-without` (Vuhased) | Mənbə (file path) |
| :--- | :--- | :--- | :--- | :--- |
| `TARGET_KERNEL_CONFIG` | `j23g-dt_defconfig` | `j23g-dt_defconfig` | `j23g-dt_defconfig` | `BoardConfig.mk` (hər 3 branch) |
| `TARGET_KERNEL_SOURCE` | `kernel/samsung/j23g` | `kernel/samsung/j23g` | `kernel/samsung/j23g` | `BoardConfig.mk` |
| `BOARD_KERNEL_SEPARATED_DT` | `true` | `true` | `true` | `scx35-common/board/kernel.mk` (`cm-14.1` include zənciri: j23g → scx30g2-common → scx35-common) |
| `TARGET_KERNEL_CROSS_COMPILE_PREFIX` | `arm-eabi-` | `arm-eabi-` | `arm-linux-androideabi-` | `scx35-common/board/kernel.mk` |
| `KERNEL_TOOLCHAIN` | `$(ANDROID_BUILD_TOP)/prebuilts/gcc/linux-x86/arm/arm-eabi-4.8/bin` | eyni | **tapılmadı** (LineageOS 16 default toolchain) | `board/kernel.mk` |
| `BOARD_KERNEL_BASE` / `RAMDISK_OFFSET` / `TAGS_OFFSET` / `PAGESIZE` | `0x00000000` / `0x01000000` / `0x01d88000` / `2048` | eyni | eyni | `board/kernel.mk`; `--kernel_offset 0x00008000` (kernel addr `0x00008000`) — Stage 1 audit ilə uyğun |
| `BOARD_KERNEL_ARCH` / `BOARD_KERNEL_IMAGE_NAME` / `TARGET_KERNEL_ARCH` | **tapılmadı** (3.10.65 default `zImage`) | `zImage`, `arm` (`BoardConfig.mk` iki sətr) | `zImage` (`board/kernel.mk`) | `j23g/BoardConfig.mk`, `scx35-common/board/kernel.mk` |
| `PRODUCT_FULL_TREBLE_OVERRIDE` | tapılmadı | **`true`** (`BoardConfig.mk` və `lineage.mk`) | **tapılmadı** | `Vuhased/.../j23g/BoardConfig.mk`, `lineage.mk` |
| `BOARD_VNDK_VERSION` | tapılmadı | **`current`** | tapılmadı | `Vuhased/.../j23g/BoardConfig.mk` |
| `BOARD_PROPERTY_OVERRIDES_SPLIT_ENABLED` | tapılmadı | `false` | tapılmadı | `Vuhased/.../j23g/BoardConfig.mk` |
| `BOARD_SECCOMP_FILTER` | tapılmadı | **`false`** | tapılmadı | `Vuhased/.../j23g/BoardConfig.mk` |
| `TARGET_USES_64_BIT_BINDER` | tapılmadı | **`false`** | tapılmadı | `Vuhased/.../j23g/BoardConfig.mk` |
| `TARGET_ENABLE_NON_PIE_SUPPORT` | tapılmadı | `true` | tapılmadı | `Vuhased/.../j23g/BoardConfig.mk` |
| `WITH_DEXPREOPT` | şərhdə (`#WITH_DEXPREOPT := true`) | şərhdə (aktiv deyil) | **`true`** (`j23g/BoardConfig.mk`) | `scx35-common/board/dexopt.mk`, `j23g/BoardConfig.mk` |
| `WITH_DEXPREOPT_BOOT_IMG_AND_SYSTEM_SERVER_ONLY` | tapılmadı | tapılmadı | **`true`** | `Vuhased/.../j23g/BoardConfig.mk` |
| `BOARD_KERNEL_CMDLINE` | tapılmadı (device tree-də yox; stok boot header cmdline-ı `buildvariant=userdebug` — Stage 1 audit) | `console=ttyS1,115200n8 androidboot.selinux=permissive androidboot.dm_verity=off androidboot.connie=off printk.devkmsg=on` | `androidboot.selinux=permissive` | `j23g/BoardConfig.mk` |
| `TARGET_ARCH` / `ARCH_VARIANT` / `CPU_VARIANT` / `BOARD_PLATFORM` | `arm` / `armv7-a-neon` / `cortex-a7` / `sc8830` | eyni (BoardConfig-də də təkrarlanır) | eyni | `scx35-common/board/platform.mk` |
| `BOARD_SYSTEMIMAGE_PARTITION_SIZE` | `1,572,864,000` | `1,572,864,000` | `1,572,864,000` | `j23g/BoardConfig.mk` |
| `BOARD_BOOTIMAGE_PARTITION_SIZE` / `RECOVERYIMAGE` | `16,777,216` / `16,777,216` | eyni | eyni | `j23g/BoardConfig.mk` |
| `BOARD_USERDATAIMAGE_PARTITION_SIZE` / `CACHEIMAGE` | `5,872,025,600` / `209,715,200` | eyni | eyni | `j23g/BoardConfig.mk` |
| `BOARD_HAS_LARGE_FILESYSTEM` / `BOARD_FLASH_BLOCK_SIZE` | `true` / `131072` | eyni | eyni | `j23g/BoardConfig.mk` |
| `TARGET_OTA_ASSERT_DEVICE` | `SM-J200H,j23g,j23gdd` | tapılmadı (15.1 BoardConfig-də yox) | `SM-J200H,j23g,j23gdd` | `j23g/BoardConfig.mk` |
| `BOARD_CUSTOM_BOOTIMG_MK` | `device/samsung/scx35-common/mkbootimg.mk` | eyni | eyni (`BOARD_CUSTOM_BOOTIMG_MK`) | `scx35-common/board/kernel.mk` |

URL-lər:
- `https://github.com/j23g/android_device_samsung_j23g/blob/cm-14.1/BoardConfig.mk`
- `https://github.com/j23g/android_device_samsung_scx30g2-common/blob/cm-14.1/BoardConfigCommon.mk`
- `https://github.com/j23g/android_device_samsung_scx35-common/blob/cm-14.1/board/kernel.mk`
- `https://github.com/Vuhased/android_device_samsung_j23g/blob/lineage-15.1-wip/BoardConfig.mk`
- `https://github.com/Vuhased/android_device_samsung_j23g/blob/lineage-16-without/BoardConfig.mk`
- `https://github.com/Vuhased/android_device_samsung_scx35-common/blob/lineage-15.1-wip/board/kernel.mk`
- `https://github.com/Vuhased/android_device_samsung_scx35-common/blob/lineage-16-without/board/kernel.mk`
- `https://github.com/Vuhased/android_device_samsung_scx35-common/blob/lineage-16-without/board/vintf.mk`
- `https://github.com/Vuhased/android_device_samsung_scx35-common/blob/lineage-16-without/board/dexopt.mk`

**`mkbootimg.mk` (hər üç ağacda eyni məntiq):** `dtbToolCM` ilə `dt.img` (`DTBTAGNAME := "sprd,sc-id = <"`), `mkbootimg ... --dt $(INSTALLED_DTIMAGE_TARGET) --ramdisk_offset ... --tags_offset ...`, `assert-max-image-size` və boot image sonuna `echo "SEANDROIDENFORCE" >> $@`.  
URL: `https://github.com/Vuhased/android_device_samsung_scx35-common/blob/lineage-15.1-wip/mkbootimg.mk` və `.../lineage-16-without/mkbootimg.mk` (16 versiyasında `INSTALLED_KERNEL_HEADERS` asılılığı çıxarılıb).

---

## 3. `device.mk` / `system.prop` / init / Wi-Fi / Display tapıntıları

### 3.1 Məhsul (`*.mk`) və low-RAM

| Sahə | `cm-14.1` | `lineage-15.1-wip` | `lineage-16-without` | Mənbə |
| :--- | :--- | :--- | :--- | :--- |
| Product giriş nöqtəsi | `AndroidProducts.mk` → `j23g.mk` (`PRODUCT_NAME := full_j23g`); `lineage.mk` ayrıca (`PRODUCT_NAME := lineage_j23g`) | `AndroidProducts.mk` → **yenə `j23g.mk`** (`full_j23g`); `vendorsetup.sh` isə köhnə **`xenonhd_j23g-{eng,user,userdebug}`** lunch combo-ları elan edir → `lineage.mk` (`lineage_j23g`) heç yerə bağlanmayıb | `AndroidProducts.mk` → `lineage_j23g.mk`; `COMMON_LUNCH_CHOICES := lineage_j23g-user/userdebug/eng` (düzəldilib) | `AndroidProducts.mk`, `vendorsetup.sh`, `j23g.mk`, `lineage.mk`, `lineage_j23g.mk` |
| Baza inherits | `j23g.mk`: `vendor/samsung/j23g/j23g-vendor.mk` + `device/samsung/scx30g2-common/common.mk`; `lineage.mk`: `vendor/cm/config/telephony.mk` + `common_full_phone.mk` | `j23g.mk`: eyni iki inherit; `lineage.mk`: `vendor/lineage/config/telephony.mk` + `vendor/lineage/config/common.mk` + `j23g.mk` | `j23g.mk`: **`$(SRC_TARGET_DIR)/product/go_defaults.mk`** + vendor + scx30g2-common/common.mk; `lineage_j23g.mk`: `full_base_telephony.mk` + `j23g.mk` + `vendor/lineage/config/common_mini_phone.mk` | `j23g.mk`, `lineage.mk`, `lineage_j23g.mk` |
| `ro.config.low_ram=true` | tapılmadı (yoxlanılan fayllarda) | **tapılmadı** (yoxlanılan bütün product fayllarında `go_defaults` yoxdur) | **dolayı yolla var:** `go_defaults.mk` → `go_defaults_common.mk` (`ro.config.low_ram=true`) | `https://github.com/LineageOS/android_build/blob/lineage-16.0/target/product/go_defaults_common.mk` (və `lineage-15.1` versiyası) |
| Low-RAM/LMK/Go əlavə props | — | — | LineageOS 16 `go_defaults_common.mk`: `ro.config.low_ram=true`, `ro.lmk.critical_upgrade=true`, `ro.lmk.upgrade_pressure=40`, `ro.lmk.downgrade_pressure=60`, `ro.lmk.kill_heaviest_task=false`, `ro.statsd.enable=false`, `pm.dexopt.shared=quicken`, `pm.dexopt.downgrade_after_inactive_days=10`, `dalvik.vm.heapgrowthlimit=128m`, `dalvik.vm.heapsize=256m`, `PRODUCT_MINIMIZE_JAVA_DEBUG_INFO := true`, `PRODUCT_ART_TARGET_INCLUDE_DEBUG_BUILD := false`; 15.1 versiyasında son 3 “ölçü qənaəti” **yoxdur** | `LineageOS/android_build@lineage-15.1` və `@lineage-16.0` `target/product/go_defaults_common.mk` |
| Əl ilə low-RAM props | `ro.sys.fw.bg_apps_limit=10`, `config.disable_atlas=true`, `ro.sys.sdcardfs=true` | eyni 3 prop | `ro.sys.fw.bg_apps_limit=10`, `config.disable_atlas=true`, `ro.sys.sdcardfs=false` | `j23g.mk` |
| `PRODUCT_AAPT_CONFIG` / `PREF_CONFIG` | tapılmadı | tapılmadı | `normal` / `hdpi` | `16/j23g.mk` |

> ⚠️ **Kritik fərq:** 15.1-wip ağacı Go defaults-ı **heç yerdən inherit etmir**; 16-wip `go_defaults.mk`-ı birbaşa `j23g.mk`-də çağırır. Ona görə 15.1 istifadə olunacaqsa `ro.config.low_ram=true` və LMK propsları **əl ilə əlavə edilməlidir** (və ya `go_defaults.mk` inherit edilməlidir).  
> URL-lər: `https://github.com/Vuhased/android_device_samsung_j23g/blob/lineage-15.1-wip/j23g.mk`, `.../lineage-15.1-wip/lineage.mk`, `.../lineage-16-without/j23g.mk`, `.../lineage-16-without/lineage_j23g.mk`, `.../lineage-16-without/AndroidProducts.mk`, `.../lineage-15.1-wip/AndroidProducts.mk`, `.../lineage-15.1-wip/vendorsetup.sh`.

### 3.2 ZRAM / LMK / fstab

| Element | Dəyər (hər iki Vuhased branch + `cm-14.1` `system.prop` eyni) | Mənbə |
| :--- | :--- | :--- |
| `system.prop` (scx30g2-common) | `ro.config.swappiness=130`, `ro.config.zram.compressor=lz4`, `ro.config.zram.disksize=512M`; `fw.max_users=3`, `fw.show_multiuserui=1`; `ro.egl.destroy_after_detach=true`; `debug.hwui.render_dirty_regions=false`; `ro.opengles.version=131072`; `ro.sf.lcd_density=240`; `ro.sf.lcd_width=154`, `ro.sf.lcd_height=90`; `ro.product.hardware=TSHARK2TABE_V1.0.0` | `.../scx30g2-common/<branch>/system.prop` (15.1-də `ro.telephony.ril_class=SC7730SERIL` var, 16-da **yoxdur**) |
| `swap.rc` (scx35-common) | `on init`: `write /proc/sys/vm/page-cluster 0`; `on property:ro.config.swappiness=*` → `swappiness`; `on property:ro.config.zram.compressor=* && property:ro.config.zram.disksize=*` → `/sys/block/zram0/comp_algorithm`, `/sys/block/zram0/disksize`, `swapon_all /fstab.sc8830`; `service vnswap /system/bin/sswap -s` (disabled, oneshot, `vnswap.enabled=true` ilə) | `.../scx35-common/<branch>/system/etc/init/swap.rc` |
| fstab zram sətri | `/dev/block/zram0  auto  swap  defaults  zramstreams=4,notrim` | `scx30g2-common/<branch>/rootdir/fstab.sc8830`, `15.1/j23g/rootdir/fstab.sc8830` |
| Kernel defconfig (Vuhased hər iki branch) | `CONFIG_ZRAM=y`, `CONFIG_ZSMALLOC=y`, `CONFIG_ZSWAP=y`, `CONFIG_FRONTSWAP=y`, `CONFIG_CRYPTO_LZO=y`; `CONFIG_VNSWAP=n`, `CONFIG_SWAP_ENABLE_READAHEAD=n`; `# CONFIG_KSM is not set`, `# CONFIG_MEMCG_SWAP is not set`; **LZ4 ilə bağlı heç bir konfiq sətri tapılmadı** (nə `CONFIG_CRYPTO_LZ4`, nə `CONFIG_ZRAM_LZ4_COMPRESS`) | `.../kernel_samsung_j23g/<branch>/arch/arm/configs/j23g-dt_defconfig` |

**Risk:** `ro.config.zram.compressor=lz4` yazılır, amma kernel defconfig-ində LZ4 dəstəyi **tapılmadı** → `/sys/block/zram0/comp_algorithm` yazısı uğursuz ola bilər (default `lzo`). Həmçinin `512M` L-002-dəki `256–384 MB` ZRAM tövsiyəsindən böyükdür; PoC üçün qərar verilməlidir.

### 3.3 Wi-Fi / Bluetooth / firmware

| Element | `cm-14.1` | `lineage-15.1-wip` | `lineage-16-without` | Mənbə |
| :--- | :--- | :--- | :--- | :--- |
| `BOARD_WLAN_DEVICE` / `_REV` | `bcmdhd` / `bcm4343` | `bcmdhd` / **`BOARD_WLAN_DEVICE_REV` tapılmadı** | `bcmdhd` / `bcm4343` | `BoardConfig.mk` |
| WPA/Hostapd | `VER_0_8_X`, `NL80211`, `lib_driver_cmd_bcmdhd` | eyni (private lib-lər var) | eyni | `BoardConfig.mk` |
| FW/NVRAM parametrləri | `firmware_path=/sys/module/dhd/parameters/firmware_path`; STA `/system/etc/wifi/bcmdhd_sta.bin`; AP `/system/etc/wifi/bcmdhd_apsta.bin`; `nvram_path=/sys/module/dhd/parameters/nvram_path`; NVRAM `/system/etc/wifi/nvram_net.txt`; `WIFI_BAND := 802_11_ABG`; `BOARD_HAVE_SAMSUNG_WIFI := true` | FW/NVRAM/param/`BOARD_HAVE_SAMSUNG_WIFI` var; **`WIFI_BAND` tapılmadı** | tam `cm-14.1` dəsti (rev, band, samsung wifi) | `BoardConfig.mk` |
| Kernel tərəfi | — | `CONFIG_BCM4343=y`, `CONFIG_BT_BCM4343=y`, `CONFIG_CFG80211=y`, `CONFIG_BCMDHD_FW_PATH="/system/etc/wifi/bcmdhd_sta.bin"`, `CONFIG_BCMDHD_NVRAM_PATH="/system/etc/wifi/nvram_net.txt"` | eyni (verified) | `j23g-dt_defconfig` (hər iki branch) |
| Firmware fayllarının mənbəyi | `proprietary-files.txt`: `etc/wifi/bcmdhd_apsta.bin`, `bcmdhd_mfg.bin`, `bcmdhd_sta.bin`, `nvram_mfg.txt` | **Device repo-ya commit olunub:** `wifi/bcmdhd_sta.bin` (`336,603 B`), `wifi/bcmdhd_apsta.bin` (`306,677 B`), `wifi/nvram_net.txt` (`1,155 B`); `lineage.mk` bunları `system/etc/wifi/`-yə kopyalayır | Device repo-da wifi faylı **yoxdur**; firmware `vendor/scx30g2-common` (`lineage-16-without`) `proprietary/etc/wifi/bcmdhd_{apsta,mfg,sta}.bin` + `nvram_mfg.txt`; `nvram_net.txt` `scx30g2-common/configs/wifi/`-də var (install path yoxlanılmadı) | `proprietary-files.txt`, `15.1/lineage.mk`, `16/vendor.../VENDOR_NOTES.md`, `scx30g2-common/configs/wifi/*` |
| Bluetooth flags | `USE_BLUETOOTH_BCM4343 := true`; `BOARD_BLUETOOTH_BDROID_BUILDCFG_INCLUDE_DIR := device/samsung/j23g/bluetooth`; `BOARD_CUSTOM_BT_CONFIG := device/samsung/scx35-common/bluetooth/libbt_vndcfg.txt` | **BT flag-ları `BoardConfig.mk`-də tapılmadı** (`bluetooth/bdroid_buildcfg.h` repo-da var, `vendor`-də `BCM43430A1_V0034.0089.hcd` var) | tam `cm-14.1` BT flag-ları (fayl `scx35-common/bluetooth/libbt_vndcfg.txt` hər iki Vuhased branch-da HTTP 200) | `BoardConfig.mk`, `bluetooth/bdroid_buildcfg.h` |
| `init.wifi.rc` / wifi init | — | `scx35-common/rootdir/init.wifi.rc` + `15.1/j23g/rootdir/init.board.rc` (wifi dir-ləri, `fwpath`, `wifi.interface=wlan0`, MAC/efs) | `scx35-common/rootdir/init.wifi.rc` (eyni mətn `lineage-15.1-wip` ilə) | `rootdir/init.wifi.rc` |

### 3.4 Display / HWC / EGL / Touch / SELinux / Storage

| Sahə | `cm-14.1` | `lineage-15.1-wip` | `lineage-16-without` | Mənbə |
| :--- | :--- | :--- | :--- | :--- |
| Display bayraqları | `TARGET_SCREEN_HEIGHT/WIDTH := 960/540`; `TARGET_RUNNING_WITHOUT_SYNC_FRAMEWORK := true` (scx30g2-common); `NUM_FRAMEBUFFER_SURFACE_BUFFERS := 3` | `USE_OPENGL_RENDERER := true`; `BOARD_EGL_CFG := device/samsung/j23g/configs/egl.cfg`; `BOARD_USE_MALI_TURBO := true`; `TARGET_RUNNING_WITHOUT_SYNC_FRAMEWORK := true`; `egl.cfg` məzmunu: `0 0 android` / `0 1 mali` | `TARGET_RUNNING_WITHOUT_SYNC_FRAMEWORK := true`; `FORCE_SCREENSHOT_CPU_PATH := true`; `NUM_FRAMEBUFFER_SURFACE_BUFFERS := 3` (scx30g2-common) | `BoardConfig.mk`, `configs/egl.cfg`, `scx30g2-common/BoardConfigCommon.mk` |
| HWC / gralloc paketləri | `proprietary-files.txt`: `lib/hw/gralloc.sc8830.so`, `hwcomposer.sc8830.so`, `sprd_gsp.sc8830.so`, `sensors.sc8830.so`, `camera.sc8830.so`, `lib/egl/libGLES_mali.so`, `lib/libboost.so` | `scx35-common/product/hwc.mk`: `libHWCUtils`, `gralloc.sc8830`, `hwcomposer.sc8830`, `sprd_gsp.sc8830`, `libmemoryheapion`, `libion_sprd` | `product/hwc.mk`: `hwcomposer.sc8830`, `sprd_gsp.sc8830`, `libmemoryheapion_sprd`, `libion_sprd`; `product/hidl.mk`: ~30 HIDL paketi (`allocator@2.0`, `composer@2.1`, `mapper@2.0`, `light@2.0`, `memtrack@1.0`, `power@1.0`, `sensors@1.0`, `camera.provider@2.4`, `audio@4.0`, `bluetooth@1.0`, `gnss@1.0`, `keymaster@3.0`, `media.omx@1.0`, `wifi@1.0`, `health@2.0`, `vibrator@1.0` impl/service) | `proprietary-files.txt`, `product/hwc.mk`, `product/hidl.mk` |
| Overlay `config.xml` | `networkAttributes` (wifi/mobile/...), `config_unplugTurnsOnScreen=true`, `config_screenBrightnessSettingMinimum=2`, `Default=135`, `config_enableWifiDisplay=true`, `config_multiuserMaximumUsers=3`, `config_radio_access_family=GSM|HSPA`, `config_lidControlsSleep=true`, `config_buttonLightOnKeypressOnly=true`, `config_sim_phonebook_batch_operation=true` | eyni əsas resurslar (`buttonLightOnKeypressOnly` və `sim_phonebook_batch_operation` **çıxarılıb**) | `cm-14.1` ilə eyni məzmun (3412 B) | `overlay/.../values/config.xml` |
| Touch | `keylayout/sec_touchscreen.kl` → `system/usr/keylayout/`; `TARGET_TAP_TO_WAKE_NODE := "/sys/android_touch/doubletap2wake"` | eyni keylayout copy; (`TapToWake` CMHW məntiqi `scx30g2-common/cmhw/TapToWake.java`) | eyni keylayout copy; `TARGET_TAP_TO_WAKE_NODE` (scx30g2-common); `scx30g2-common/cmhw` → `legacy_14.1/cmhw/TapToWake.java` | `j23g.mk`, `scx30g2-common/BoardConfigCommon.mk`, `keylayout/sec_touchscreen.kl` |
| Kernel touch fw | `firmware/tsp_zinitix/bt431_j23g.fw.ihex` (`67,596 B`) hər iki kernel branch-ında var (driver-i işləməsi **yoxlanılmadı**) | | | kernel tree |
| SELinux | device tree-də policy faylı yox; amma cihazda `SELinux Permissive` (Stage 0 audit) | `androidboot.selinux=permissive`; `selinux_stub/property_contexts` (`* u:object_r:default_prop:s0`) → `root/prop.default`; `selinux_stub/file_contexts` (`/system(/.*)? ...`); `BOARD_SEPOLICY_DIRS += scx35-common/sepolicy` (14.1 dövrü tam qaydalar) | `androidboot.selinux=permissive`; `sepolicy/bringup.te` yalnız tip/bəyanatlar, köhnə allow qaydaları `legacy_14.1/sepolicy/`-də; `BOARD_SEPOLICY_DIRS` eyni | `BoardConfig.mk`, `selinux_stub/*`, `sepolicy/bringup.te` |
| sdcardfs | `j23g.mk`: `ro.sys.sdcardfs=true`; kernel defconfig bu sessiyada **yoxlanılmadı** | `j23g.mk`: `ro.sys.sdcardfs=true`, amma Vuhased 15.1 kernel defconfig-də **`CONFIG_SDCARD_FS` yoxdur** (yalnız `CONFIG_SDCARD_FS_XATTR=y`) | `j23g.mk`: `ro.sys.sdcardfs=false` (şərh: Android 9 sdcard daemon köhnə 3.10 sdcardfs-i montaj edə bilmir, FUSE üçün `system_core_sdcard_fuse_restore.patch` lazımdır — patch Vuhased repo siyahısında **tapılmadı / yoxlanılmadı**); kernel defconfig-də `CONFIG_SDCARD_FS=y` + `CONFIG_SDCARD_FS_XATTR=y` | `j23g.mk`, `j23g-dt_defconfig` |
| fstab case fərqi | — | `15.1/j23g/rootdir/fstab.sc8830`: `by-name/system`, `cache`, `efs`, `prodnv`, `userdata` (**kiçik hərf**) | `scx30g2-common/rootdir/fstab.sc8830` (hər iki branch): `by-name/SYSTEM`, `CACHE`, `EFS`, `PRODNV`, `KERNEL`, `HIDDEN`, `RECOVERY`, `USERDATA` (**böyük hərf**) — cihazdakı real symlink case-i bu sessiyada **yoxlanılmadı** | `rootdir/fstab.sc8830` |

### 3.5 Kernel defconfig fərqi (Vuhased `lineage-15.1-wip` vs `lineage-16-without`)

Hər iki branch `Linux 3.10.84` (`Makefile`). `arch/arm/configs/j23g-dt_defconfig` fərqi cəmi 4 hunk-dur:

| Dəyişiklik | 15.1-wip | 16-without |
| :--- | :--- | :--- |
| CPUSETS | `# CONFIG_CPUSETS is not set` | `CONFIG_CPUSETS=y` + `CONFIG_PROC_PID_CPUSET=y` |
| UDP diag | `# CONFIG_INET_UDP_DIAG is not set` | `CONFIG_INET_UDP_DIAG=y` |
| netfilter owner | `# CONFIG_NETFILTER_XT_MATCH_OWNER is not set` | `CONFIG_NETFILTER_XT_MATCH_OWNER=y` |
| sdcardfs / mmap rnd / rtcc | `CONFIG_HAVE_ARCH_MMAP_RND_BITS=y`, `CONFIG_ARCH_MMAP_RND_BITS=8`, `CONFIG_RTCC=n` | `CONFIG_SDCARD_FS=y` (bunlar yoxdur) |

URL-lər: `https://github.com/Vuhased/android_kernel_samsung_j23g/blob/lineage-15.1-wip/arch/arm/configs/j23g-dt_defconfig`, `https://github.com/Vuhased/android_kernel_samsung_j23g/blob/lineage-16-without/arch/arm/configs/j23g-dt_defconfig`.

Kernel README-ləri:
- 15.1-wip: `README` (`173 B`) — *“based on https://github.com/j23g/android_kernel_samsung_j23g”* + clone əmri; xəbərdarlıq yoxdur.
- 16-without: `README.md` (`338 B`) — **“⚠️ Warning: This port/project is highly unstable and contains many bugs. Use at your own risk!”**
- URL-lər: `https://github.com/Vuhased/android_kernel_samsung_j23g/blob/lineage-15.1-wip/README`, `https://github.com/Vuhased/android_kernel_samsung_j23g/blob/lineage-16-without/README.md`.

---

## 4. Son 10 commit (nə işləyir / nə WIP)

### 4.1 `j23g/android_device_samsung_j23g` @ `cm-14.1` (sabit 14.1 bazası — 3 sentyabr 2018-dən sonra dəyişməyib)

| SHA | Tarix | Mesaj |
| :--- | :--- | :--- |
| `1b0ab05052` | 2018-02-21 | misc bluetooth & media changes |
| `2dff03d3d7` | 2018-01-30 | Define other RAF values |
| `2e43ba92e3` | 2018-01-30 | Added New Lib-ril |
| `218dcdedda` | 2017-10-18 | J23G: Overlay: Import Network attribute from stock framework-res.apk |
| `6dc66b7754` | 2017-10-18 | J23G: Overlay: Power: Updated from stock |
| `f7a34537db` | 2017-10-14 | Revert "J23G: Import SamsungDoze" |
| `9ab7ee1860` | 2017-10-14 | Revert "J23G: Start using SamsungDoze" |
| `7ebcad1bf9` | 2017-10-14 | J23G: Start using SamsungDoze |
| `b1ce038096` | 2017-10-14 | J23G: Import SamsungDoze |
| `4879d91275` | 2017-10-12 | BoardConfig.mk: Fix Defconfig name |

**Qiymətləndirmə:** 14.1-də həll olunmuş: defconfig adı, SamsungDoze revert, stock overlay, RIL/bluetooth/media kiçik düzəlişləri. Bu, cihazda real işləyən yeganə ROM ailəsinin bazasıdır.

### 4.2 `Vuhased/android_device_samsung_j23g` @ `lineage-15.1-wip` (yalnız 4 yeni commit + 2018 bazası)

| SHA | Tarix | Mesaj |
| :--- | :--- | :--- |
| `7eabd2f76f` | 2026-05-24 | Update README.md |
| `f2d6ef57f7` | 2026-05-24 | Update README.md |
| `7bda823be0` | 2026-02-18 | Add reference to GitHub repository in README |
| `1d326db989` | 2026-02-18 | Initial commit: LineageOS 15.1 Under Development |
| `1b0ab05052` | 2018-02-21 | misc bluetooth & media changes (baza) |

**Qiymətləndirmə:** 15.1 WIP-dir; 4 commit-in 3-ü README, 1-i “Initial commit”. Yəni 15.1 uyğunlaşdırması **test olunmamış tək commit-dir**; `BoardConfig.mk`-də Treble/VNDK/seccomp/binder eksperimentləri, `lineage.mk`-də stub SELinux + əl ilə wifi/egl copy var. Heç bir build/test sübutu bu sessiyada tapılmadı.

### 4.3 `Vuhased/android_device_samsung_j23g` @ `lineage-16-without` (yalnız 2 commit)

| SHA | Tarix | Mesaj |
| :--- | :--- | :--- |
| `49ede4731f` | 2026-11-16 | Update README.md |
| `8090673f75` | 2026-11-16 | Initial commit for lineage-16-without |

**Qiymətləndirmə:** 16 portu 2026-11-16-da yaradılıb, 2 commit; README “highly unstable and many bugs” deyir. Device repo 14 fayldır (rootdir, wifi, selinux stub, ril, overlay-dən başqa hər şey `scx35-common`/`scx30g2-common`/`sprd-common` və vendor-a köçüb).

### 4.4 `Vuhased/android_vendor_samsung_j23g` @ `lineage-15.1-wip` / `lineage-16-without`

| SHA | Tarix | Mesaj |
| :--- | :--- | :--- |
| `b129fece7a` | 2026-10-12 | Update README with git clone command (15.1-wip) |
| `1a973c4827` | 2026-02-18 | Create README.md (15.1-wip) |
| `264ec4543b` | 2018-03-03 | Merge branch 'cm-14.1' ... |
| `d8c37e3b8a` | 2018-03-03 | misc. |
| `c1766b2638` | 2018-03-02 | Added Camera Lib Again |
| `9a45270253` | 2018-02-21 | let the source build camera lib |
| `f7f847b30d` | 2017-10-27 | j23g: Add Generic.kl from stock |
| `1b03a586b1` | 2017-10-09 | J23G: Initial Commit |
| `33e38383c6` | 2026-11-16 | Update README.md (16-without) |
| `d8663c11d8` | 2026-11-16 | Initial commit for lineage-16-without |

**Qiymətləndirmə:** Vendor repo 2018-dən bəri yalnız README dəyişib; blobs `libisp.so`, `libface_finder.so`, `lib/hw/camera.sc8830.so`, `lib/hw/sensors.sc8830.so`, `usr/keylayout/Generic.kl`.

### 4.5 `Vuhased/android_device_samsung_scx35-common`

**`lineage-15.1-wip`:**

| SHA | Tarix | Mesaj |
| :--- | :--- | :--- |
| `7cc60081e2` | 2026-05-24 | Update README.md |
| `6d635c2203` | 2026-02-18 | Create README.md |
| `77f73f8eba` | 2026-02-18 | Initial commit: scx35-common Under Development |
| `24ded62b7e` | 2018-03-03 | misc. |
| `e8d161ff9d` | 2018-03-03 | Merge branch 'cm-14.1' ... |
| `43ef466d2d` | 2018-03-03 | misc. |
| `d7fee2aabc` | 2018-03-01 | Fix Delvik Heap |
| `de30bd879c` | 2018-03-01 | Revert Power Config |
| `c7eb043123` | 2018-02-27 | Fix Board Config |
| `2d46890b15` | 2018-02-22 | Delvik Heap Fix |

**`lineage-16-without`:** `314f3ecbc6` (2026-11-16 Update README.md), `261d5eb96a` (2026-11-16 Initial commit for lineage-16-without) + köhnə 14.1 tarixçəsi.

### 4.6 `Vuhased/android_kernel_samsung_j23g`

**`lineage-15.1-wip` (son 10):** hamısı `Update README` (`d6def4aaee`, `2c21eef5f8`, `7da7773fb2`, `9489412ea2`, `455fb79dbd`, `53e7879b75`, `b001e8df81`, `4280d5f6e4`, hamısı 2026-02/05), `33db0cc165` (2026-02-18 Initial commit: kernel Under Development), `7cdf41f9cb` (2017-10-22 android: binder: add padding to binder_fd_array_object). Daha əvvəl: `b227476a44` (2017-10-18 defconfig: Add hwbinder, vndbinder domain).

**`lineage-16-without` (son 10):**

| SHA | Tarix | Mesaj |
| :--- | :--- | :--- |
| `1597c0b53c` | 2026-11-16 | Update clone command in README for stability |
| `a99b8f5c6d` | 2026-11-16 | Initial commit for lineage-16-without |
| `d80d9d229d` | 2026-10-26 | Update for lineage-16-with-many-bugs, add warning and clone command |
| `7cdf41f9cb` | 2017-10-22 | android: binder: add padding to binder_fd_array_object. |
| `db7a54cc22` | 2015-09-04 | UPSTREAM: capabilities: ambient capabilities |
| `b227476a44` | 2017-10-18 | defconfig: Add hwbinder, vndbinder domain |
| `01dc477552` | 2016-09-30 | android: binder: move global binder state into context struct. |
| `329115588d` | 2017-03-31 | ANDROID: binder: add hwbinder,vndbinder to BINDER_DEVICES. |
| `3403bd8792` | 2015-10-21 | android: binder: Disable preemption while holding the global binder lock. |
| `7e164c4f17` | 2015-10-21 | android: binder: Use wake up hint for synchronous transactions. |

**Qiymətləndirmə:** Kernel tərəfdə yeni funksional dəyişiklik yalnız `d80d9d229d` (16 defconfig/warning) və 15.1-in initial commit-idir; hər iki Vuhased branch **hələ cihazda boot testindən keçməyib** (bu sessiyada boot testi yoxdur).

### 4.7 `proprietary-files.txt` fərqi (`cm-14.1` ilə müqayisə)

- `j23g/.../cm-14.1/proprietary-files.txt`, `Vuhased/.../lineage-15.1-wip/proprietary-files.txt`, `Vuhased/.../lineage-16-without/proprietary-files.txt` — **hər üçü eynidir:** `1,323` bayt, `76` sətir, SHA-256 `677e646114f7bad6efac8f578ed5333e55ec017de1e927ea8c777baaca126c2b`.
- Yəni 15.1/16 device repo-ları proprietary siyahısını dəyişməyib; dəyişikliklər vendor qatındadır:
  - `vendor/samsung/j23g` (`j23g-vendor-blobs.mk`, 933 B) hər iki Vuhased branch-da eyni 5 fayl: `lib/libisp.so`, `lib/libface_finder.so`, `lib/hw/sensors.sc8830.so`, `lib/hw/camera.sc8830.so`, `usr/keylayout/Generic.kl`.
  - `Vuhased/android_vendor_samsung_scx30g2-common@lineage-16-without` `VENDOR_NOTES.md`-ə görə 49 fayldan 40-ı saxlanılıb: `bin/rild`, `lib/libril.so`, `lib/libsecril-client.so`, `lib/libatchannel.so` çıxarılıb (Android 9 öz HIDL/AOSP versiyasını qurur); `bin/engpc`, SoundAlive lib-ləri, `lib/libawb.so`, `lib/libboost.so` (643 baytlıq placeholder-dır) çıxarılıb; `lib/egl/libGLES_mali.so` və `lib/hw/gralloc.sc8830.so`-da `DT_NEEDED libion.so → libion_sprd.so` `patchelf` ilə dəyişdirilib; `bin/gpsd` BoringSSL-də olmayan OpenSSL simvollarına görə işləməyəcək (GPS), `libreference-ril_sp.so` `libril_shim` tələb edir. URL: `https://github.com/Vuhased/android_vendor_samsung_scx30g2-common/blob/lineage-16-without/VENDOR_NOTES.md`.

---

## 5. Açıq risklər və yoxlanılmalı fərziyyələr

| ID | Risk / fərziyyə | Sübut (fayl) | Təsir | Tövsiyə |
| :--- | :--- | :--- | :--- | :--- |
| R-01 | 15.1 `PRODUCT_FULL_TREBLE_OVERRIDE := true` + `BOARD_VNDK_VERSION := current` 32-bit, ayrı `/vendor` bölməsi olmayan cihazda (`BOARD_ROOT_EXTRA_FOLDERS := efs vendor`) | `15.1/j23g/BoardConfig.mk`, `lineage.mk` | Treble/VNDK build yolu köhnə 32-bit prebuilt blob-larla uyğunsuz ola bilər → build/boot riski | PoC üçün bu iki dəyişəni söndür (`false`/sil); 14.1/16-dakı kimi non-Treble qal |
| R-02 | 15.1-wip `go_defaults` inherit etmir, `ro.config.low_ram=true` yoxdur | `15.1/j23g/j23g.mk`, `lineage.mk` | Go/LMK davranışı olmaz, 936 MB RAM-də ağır | `go_defaults.mk` inherit et və ya prop-ları əl ilə əlavə et (16-dakı kimi) |
| R-03 | `ro.config.zram.compressor=lz4`, amma kernel defconfig-də LZ4 konfiqurasiyası yoxdur (yalnız `CONFIG_CRYPTO_LZO=y`); `disksize=512M` L-002-dən böyükdür | `scx30g2-common/system.prop`, `j23g-dt_defconfig` | `comp_algorithm` yazısı alınmaya bilər; ZRAM optimallaşması boşa çıxar | `lzo`-ya keç və ya kernelə LZ4 əlavə et; ölçünü 256–384 MB arası seç |
| R-04 | 15.1 kernel defconfig-də `CONFIG_SDCARD_FS` yoxdur, amma `ro.sys.sdcardfs=true` | `j23g-dt_defconfig` vs `15.1/j23g.mk` | sdcardfs mount uğursuzluğu | `CONFIG_SDCARD_FS=y` əlavə et (16 branch-dakı kimi) və ya `ro.sys.sdcardfs=false` |
| R-05 | fstab `by-name` case uyğunsuzluğu: 15.1 j23g fstab kiçik hərf (`system`), scx30g2-common fstab böyük hərf (`SYSTEM`) | hər iki `rootdir/fstab.sc8830` | `/system`/`/data` mount olmaya bilər | Cihazdakı real `by-name` symlink case-ni yoxla (bu sessiyada yoxlanılmadı) və fstab-ı uyğunlaşdır |
| R-06 | `Vuhased/android_vendor_samsung_scx30g2-common`-ın `lineage-15.1-wip` branch-ı yoxdur; `hardware_sprd`-nin `lineage-15.1` branch-ı yoxdur | GitHub branches API | 15.1 üçün vendor/hardware mənbəyi əl ilə seçilməlidir (j23g org `cm-14.1` və ya Vuhased `lineage-16-without`) | 15.1 üçün `j23g/android_vendor_samsung_scx30g2-common@cm-14.1` istifadə et (və ya fərqi sənədləşdir); `hardware/sprd`-ni Vuhased `lineage-16-without`-dan götürməyin uyğunluğunu yoxla |
| R-07 | 16 `lineage.dependencies` branch adları səhvdir: `lineage-16.0` (real: `lineage-16-without`), `hardware/sprd` `lineage-15.1` (real: `lineage-16-without`) | `16/lineage.dependencies`, API branches | `repo sync` bu manifestlə uğursuz olacaq | 16 seçilərsə local manifest-də branch adlarını düzəlt |
| R-08 | 16 `ro.sys.sdcardfs=false` üçün `system/core`-a `system_core_sdcard_fuse_restore.patch` tələb olunur; patch Vuhased repo-larında tapılmadı | `16/j23g.mk` şərhi | Əlavə AOSP patch idarəsi | 16 seçilərsə patch-i axtar/yoxla və ya sdcardfs-i yenidən qiymətləndir |
| R-09 | 16 `product/hidl.mk` ~30 HIDL impl/service paketi və `manifest.xml` tələb edir; LineageOS 16 mənbəyində hamısının mövcudluğu/link olunması yoxlanılmadı | `product/hidl.mk`, `manifest.xml` | Build qırılması riski yüksək | İlk 16 build-də addım-addım HIDL paketlərini söndürüb minimal konfiqurasiya ilə yoxlamaq |
| R-10 | 16 `manifest.xml`-də `android.hardware.radio` HAL qeydi yoxdur (sənəddə audio, bt, camera, cas, configstore, gnss, graphics.*, health, keymaster, light, media.omx, memtrack, power, sensors, vibrator, wifi var) | `scx35-common/manifest.xml` (16) | Telefon/RIL işləməyəcək (Stage 2 scope xaricində, amma sistem servisləri üçün risk) | PoC-də RIL gözlənilməz; Stage 3-ə qədər qəbul et |
| R-11 | 15.1-wip `vendorsetup.sh` `xenonhd_j23g-*` lunch combo-ları verir, `AndroidProducts.mk` isə yalnız `j23g.mk`-ı ixrac edir; `lineage.mk` (`lineage_j23g`) heç bir yerə bağlı deyil | `AndroidProducts.mk`, `vendorsetup.sh` | `lunch lineage_j23g-*` “product tapılmadı” verəcək | `AndroidProducts.mk`-ı `lineage.mk`-a, `vendorsetup.sh`-i `lineage_j23g-{eng,userdebug,user}`-ə düzəlt |
| R-12 | 15.1 `BoardConfig.mk`-dən `BOARD_WLAN_DEVICE_REV := bcm4343`, `WIFI_BAND := 802_11_ABG` və BT flag-ları (`USE_BLUETOOTH_BCM4343`, `BOARD_BLUETOOTH_BDROID_BUILDCFG_INCLUDE_DIR`, `BOARD_CUSTOM_BT_CONFIG`) silinib | `15.1/j23g/BoardConfig.mk` vs `cm-14.1`/`16` | Wi-Fi/BT HAL və firmware konfiqurasiyası tam olmaya bilər | 14.1/16-dakı həmin sətirləri 15.1-ə qaytar |
| R-13 | 16 `vendor/scx30g2-common` blob-ları 14.1-dən `patchelf` ilə uyğunlaşdırılıb; `gpsd` BoringSSL ilə işləməyəcək, OMX/reference-ril fragile | `VENDOR_NOTES.md` (16) | GPS/OMX/RIL risk; display/wifi üçün libGLES_mali/gralloc dəyişdirilib (test yoxdur) | 16 seçilərsə ilk növbədə display/wifi blob-larını real cihazda test et |
| R-14 | Hər iki Vuhased kernel branch-ı cihazda boot testi olunmayıb; 16 README “highly unstable” | kernel README, commit tarixçəsi | Kernel panic/boot loop riski | Əvvəlcə kernel-i Stage 1 üsulu ilə (standalone build + `boot_stage1_test.img` audit) yoxla, sonra ROM-a keç |
| R-15 | `/system` ölçüsü: `BOARD_SYSTEMIMAGE_PARTITION_SIZE=1,572,864,000` (~1.46 GiB), cihazda `/system` ~1.4 GB; bu sessiyada `mmcblk0p25`-in dəqiq bayt ölçüsü yoxlanılmadı | `j23g/BoardConfig.mk`; `PROJECT_STATE.md` | Build olunsa belə system.img sığmaya bilər | 15.1-də `common.mk` əvəzinə minimal/Go paketləri ilə ölç; build-dən sonra `system.img` ölçüsünü `1572864000` ilə müqayisə et |
| R-16 | 15.1 `sepolicy` 14.1-dən qalan tam qaydalardır; 16-da isə yalnız `bringup.te` bəyanatları var; hər ikisi permissive boot edir | `scx35-common/sepolicy` (15.1), `sepolicy/bringup.te` (16), `BoardConfig.mk` | Permissive-də boot mümkündür, amma policy xətaları log dolğunluğu yaradır | PoC permissive qalsın; Stage 3-də sərtləşdirmə |

---

## 6. Stage 2.2 — Android 8.1 Go vs Android 9 Go qərarı (936 MB RAM, ~1.4 GB `/system`)

| Meyar | Android 8.1 Go (`lineage-15.1-wip`) | Android 9 Go (`lineage-16-without`) | Mənbə / qiymətləndirmə |
| :--- | :--- | :--- | :--- |
| Go dəstəyi (platform) | `LineageOS/android_build@lineage-15.1` `go_defaults_common.mk` var (`low_ram=true`, `ro.lmk.*`, `pm.dexopt.shared=quicken`, heap 128m/256m) | `@lineage-16.0` versiyası var + əlavə `ro.statsd.enable=false`, `ro.lmk.kill_heaviest_task=false`, `PRODUCT_MINIMIZE_JAVA_DEBUG_INFO := true`, `PRODUCT_ART_TARGET_INCLUDE_DEBUG_BUILD := false` | Verified raw |
| Cihaz ağacında Go qoşulması | `j23g.mk`/`lineage.mk` `go_defaults`-ı inherit etmir → **əl ilə patch tələb edir** | `j23g.mk` `go_defaults.mk`-ı inherit edir (hazır) | Verified fayllar |
| Kernel uyğunluğu | 3.10.84; `CONFIG_SDCARD_FS` yox, CPUSETS yox | 3.10.84; `CONFIG_SDCARD_FS=y`, `CONFIG_CPUSETS=y`, `UDP_DIAG`, `NETFILTER_XT_MATCH_OWNER=y` | Verified defconfig diff |
| HAL modeli / köhnə blob uyğunluğu | Oreo passthrough HAL modeli 14.1 dövrü SPRD/Mali blob-larına daha yaxındır; 15.1 ağacında əlavə HIDL manifest tələbi yoxdur | Android 9 HIDL/VINTF tələb edir; `product/hidl.mk` ~30 paket, `manifest.xml` 16 HAL qeyd edir; build/link riski **yoxlanılmadı** | `product/hidl.mk`, `manifest.xml` |
| Treble / VNDK | `PRODUCT_FULL_TREBLE_OVERRIDE := true` + `VNDK current` (eksperimental; **söndürülə bilər**) | Treble/VNDK flag-ları yoxdur (non-Treble dizaynına uyğun) | Verified |
| `/system` ölçü ehtimalı (~1.46 GiB limit) | `vendor/lineage/config/common.mk` (daha çox app) + `go_defaults` yox → əlavə trim tələb edir; lakin Android 8.1 platformu özü daha kiçikdir (dəqiq ölçü **yoxlanılmadı**) | `common_mini_phone.mk` + Go-nun ölçü qənaətləri (`PRODUCT_MINIMIZE_JAVA_DEBUG_INFO`, art debug off) + `WITH_DEXPREOPT_BOOT_IMG_AND_SYSTEM_SERVER_ONLY := true` → systemə daha az oat/debug faylı; amma Android 9 platformu daha böyükdür (dəqiq ölçü **yoxlanılmadı**) | Verified konfiqlər; ölçü build-də təsdiqlənməlidir |
| Device/vendor tamlığı | Device repo-da rootdir, wifi blob-ları, egl.cfg, selinux stub, overlay var; **amma** `vendor/scx30g2-common@lineage-15.1-wip` yoxdur → vendor `cm-14.1`-dən götürülməlidir | Device repo 14 fayl, qalanı 2026-11-16-da yaradılmış common/vendor repo-larından; branch adı səhvləri var | Verified branches/trees |
| Xarici patch tələbi | Məlum deyil (yoxlanılan fayllarda yox) | `system_core_sdcard_fuse_restore.patch` tələb olunur (patch **tapılmadı**) | `16/j23g.mk` şərhi |
| SELinux | permissive + 14.1 policy faylları | permissive + stub policy bəyanatları | Verified |
| RIL / telefon | Köhnə Samsung RIL (`TARGET_USES_OLD_RIL := true`, `BOARD_RIL_CLASS`), Stage 2 scope xaricində | AOSP HIDL radio istiqaməti, manifest-də radio HAL qeydi yox → telephony riskli | Verified `BoardConfig.mk`, `manifest.xml` |
| Build əlverişliliyi | `lunch` wiring sınıb (R-11) → asan patch; qalan risklər kiçik konfiq dəyişiklikləridir | `AndroidProducts.mk`/`COMMON_LUNCH_CHOICES` düzgündür, amma daha çox naməlum (HIDL manifest, patch, yeni common təbəqələr) | Verified |
| Ümumi risk | Orta (bir neçə məlum konfiq düzəlişi) | Yüksək (build-link və runtime naməlumları) | Qiymətləndirmə |

### Qərar (tövsiyə)

**Stage 2 PoC bazası: Android 8.1 Go (`lineage-15.1-wip` ailəsi) — birincil; Android 9 Go (`lineage-16-without`) — ehtiyat/stretch məqsədi.**

Səbəblər:
1. **Kernel və blob nəsli uyğunluğu:** cihazın işlək 14.1 ROM-u, 14.1 dövrü SPRD/Mali blob-ları və 3.10 kernel-i ilə gəlir; Android 8.1 (Oreo) passthrough HAL modeli bu blob-lara Android 9-un HIDL/VINTF tələblərindən daha yaxındır.
2. **15.1-in problemləri lokal konfiq dəyişiklikləridir:** Treble/VNDK-ı söndürmək, `go_defaults` əlavə etmək, `bcm4343`/`WIFI_BAND`/BT flag-larını qaytarmaq, `lunch` wiring-i düzəltmək, ZRAM/sdcardfs/fstab düzəlişləri — heç biri yeni kod yazmağı tələb etmir (R-01, R-02, R-04, R-05, R-11, R-12).
3. **16-nın riskləri daha dərin:** 30-a yaxın HIDL paketi, VINTF manifest, `system/core` patch-i, 2026-11-16-da yaranmış 5 yeni repo-nun sıfır test tarixçəsi, `lineage.dependencies`-də yanlış branch adları, radio HAL-ın manifest-də olmaması → PoC-un “boot + ekran + toxunma + Wi-Fi” hədəfini gecikdirə bilər.
4. **RAM 936 MB:** hər iki platformada Go default-ları (`low_ram=true`, agressiv LMK, 128m/256m heap) mövcuddur (verified), yəni 8.1 seçimi RAM baxımından gerilik deyil; 8.1-də sadəcə bu props əl ilə qoşulmalıdır.
5. **`/system` 1.4 GB:** 8.1-də `common.mk` yerinə `common_mini_phone.mk`/minimal paketlər və `WITH_DEXPREOPT` idarəsi ilə ölçü nəzarəti lazımdır; 16-nın `mini`+dexp rejimi bu baxımdan daha hazır görünür, amma platform ölçüsü və HIDL build riski onu ikincil edir. Hər iki halda **real `system.img` ölçüsü build-də yoxlanmalıdır** (bu sessiyada yoxlanılmadı).

---

## 7. 0 AZN build strategiyası (bulud / lokal) və hədlər

| Yol | Nə üçün | Xərc | Limitlər / risklər | Qərar |
| :--- | :--- | :--- | :--- | :--- |
| **GitHub Actions (public repo, free runner)** | Standalone kernel build (Stage 1 artıq PASS), TWRP build, repo audit/CI | `0 AZN` | Job timeout 6 saat; runner diski ~14 GB rəsmi (`PRE-003`: təmizləmədən sonra ~43–63 GB); **L-003** tam AOSP/LineageOS ROM sync-ə qadağandır; artifact-lər 90 gün saxlanılır | **Yalnız kernel/TWRP/audit** — ROM yox |
| **Lokal PC + WSL2 (ext4)** | Tam LineageOS 15.1 build (`lineage_j23g-userdebug`), `repo` + `m`, lokal manifest | `0 AZN` (elektrik + disk istifadəçinin) | Təxmini (qiymətləndirmə, **yoxlanılmadı**): 150–250 GB boş disk (source+out), 8–16 GB RAM, ilk build 4–12 saat; WSL2 `ext4.vhdx` böyüyür (L-005: disk/kernel/ramdisk redaktəsi yalnız WSL2-də); Windows host RAM/disk məhdudiyyəti | **Tövsiyə olunur** — yeganə real tam ROM yolu |
| Pulsuz bulud VM-ləri (Oracle Always Free / digər free tier) | Serverdə build? | `0 AZN` | Android 8.1/9 build alətləri x86_64 Linux host tələb edir; pulsuz x86_64 tier-lər adətən 1–2 GB RAM / 50 GB disk ilə gəlir (bu sessiyada rəsmi limitlər **yoxlanılmadı**) | **Uyğun deyil** |
| Rented server / CI-də ödənişli larger runner | 0 AZN büdcə xaricində | >0 AZN | — | İstisna |
| Yalnız `boot.img` (kernel+ramdisk) yenidən qurmaq | CI-da 0 AZN | `0 AZN` | Android 8.1/9 ramdisk-i 14.1 stok ramdisk-indən fərqlidir (init, sepolicy, fstab, libc, linker) → köhnə ramdisk ilə 8.1 boot etmək real deyil; `system.img` yenə lazımdır | **Kifayət etmir** |

**Tövsiyə olunan iş axını (0 AZN):**
1. Stage 1 kernel CI-ı hədəf 15.1 kernel branch-ı ilə təkrar keçir (bax: ilk texniki addım).
2. Lokal WSL2-də `repo init -u https://github.com/LineageOS/android.git -b lineage-15.1 --depth=1` + kiçik `local_manifest.xml`: `device/samsung/j23g` (Vuhased `lineage-15.1-wip`), `device/samsung/scx30g2-common` (Vuhased `lineage-15.1-wip`), `device/samsung/scx35-common` (Vuhased `lineage-15.1-wip`), `device/samsung/sprd-common` (Vuhased `lineage-15.1-wip`), `kernel/samsung/j23g` (Vuhased `lineage-15.1-wip`), `vendor/samsung/j23g` (Vuhased `lineage-15.1-wip`), `vendor/samsung/scx30g2-common` (**`j23g/android_vendor_samsung_scx30g2-common@cm-14.1`** — 15.1 branch-ı yoxdur), `hardware/sprd` (**Vuhased `lineage-16-without`** və ya uyğunluq yoxlanılana qədər ayrıca pin; R-06).
3. Patch set (yalnız lokal): R-01, R-02, R-04/R-05, R-11, R-12 tətbiqi → `lunch lineage_j23g-userdebug` → `mka bacon` (və ya `brunch lineage_j23g`).
4. Nəticə: `system.img` ölçüsü `1,572,864,000` baytdan ≤ olmalı, `boot.img` ≤ `16,777,216` bayt və 608-bayt header + PAGE-ALIGNED + `SEANDROIDENFORCE` qaydası (Stage 1 `docs/stage1_bootimg_audit.md` / L-012) yoxlanılır.
5. **Cihaza yazma yoxdur** — bu mərhələdə yalnız build və statik audit; flash qərarı ayrıca insan təsdiqi ilə (AGENTS qaydası).

---

## 8. İlk konkret Stage 2 texniki addımı (növbəti TƏK tapşırıq)

**Patch-set hazırlığı + 15.1 kernel-in Stage 1 üsulu ilə standalone doğrulanması (cihaza heç nə yazılmır):**

1. Lokal `stage2_patches/` (mətn faylları) yarat:
   - `device/samsung/j23g/AndroidProducts.mk`: `PRODUCT_MAKEFILES := $(LOCAL_DIR)/lineage.mk`;
   - `vendorsetup.sh`: `lineage_j23g-{eng,userdebug,user}` combo-ları;
   - `j23g.mk`: `$(call inherit-product, $(SRC_TARGET_DIR)/product/go_defaults.mk)` əlavə et;
   - `BoardConfig.mk`: `PRODUCT_FULL_TREBLE_OVERRIDE` və `BOARD_VNDK_VERSION` sətirlərini çıxar; `BOARD_WLAN_DEVICE_REV := bcm4343`, `WIFI_BAND := 802_11_ABG`, BT flag-larını qaytar;
   - `scx30g2-common/system.prop`: `ro.config.zram.compressor=lzo`, `ro.config.zram.disksize=256M` (və ya `384M` — L-002);
   - `kernel`: `j23g-dt_defconfig`-ə `CONFIG_SDCARD_FS=y` əlavə et (və ya product-da `ro.sys.sdcardfs=false`).
2. Vuhased kernel `lineage-15.1-wip` + patch-li defconfig ilə Stage 1 CI üsulunu təkrarla (standalone `zImage` + `dt.img` build; `HOSTCFLAGS=-fcommon`, `CROSS_COMPILE` mütləq, `arm-eabi-4.8@lollipop-release` — L-010/L-011) və `boot.img` qablaşdırmasını `scripts/pack_stage1_boot.py` qaydası ilə statik audit et (≤16 MiB, SHA256, 608 bayt header).
3. Yalnız bundan sonra WSL2-də LineageOS 15.1 base sync + `lunch lineage_j23g-userdebug` build-ə keç.

---

## 9. Xülasə (5 sətir)

1. Stage 2.1 auditi bitdi: 15.1-wip və 16-without branch-larının real `BoardConfig`/`product`/`system.prop`/defconfig dəyərləri, son commit-ləri və `proprietary-files.txt` eyniliyi (`677e6461…`) GitHub API/raw ilə təsdiqləndi.
2. 15.1-in əsas riskləri: Treble/VNDK override, `go_defaults`/`ro.config.low_ram` yoxluğu, `lz4` ZRAM uyğunsuzluğu, `CONFIG_SDCARD_FS` yoxluğu, fstab case fərqi, sınıq `lunch` wiring-i və `vendor/scx30g2-common@lineage-15.1-wip` branch-ının olmaması.
3. 16-nın riskləri daha dərin: yanlış branch adlı `lineage.dependencies`, 30-a yaxın HIDL paketi/VINTF manifest, tapılmayan `system_core_sdcard_fuse_restore.patch`, radio HAL-ın manifest-də olmaması və 2026-11-16-da yaranmış testsiz common/vendor təbəqələri.
4. Qərar: Stage 2 PoC **Android 8.1 Go (`lineage-15.1-wip`)** üzərində, lokal patch set ilə; Android 9 Go yalnız stretch/ehtiyat variantıdır; tam ROM build yalnız lokal WSL2-də (0 AZN), GitHub Actions isə yalnız kernel/TWRP/audit üçün.
5. İlk texniki addım: 15.1 üçün yuxarıdaki patch set-i (lunch wiring, Go defaults, Treble off, Wi-Fi/BT flags, ZRAM lzo/256–384M, sdcardfs) hazırlayıb kernel `lineage-15.1-wip`-i Stage 1 üsulu ilə standalone build + boot.img statik audit-dən keçirmək.
