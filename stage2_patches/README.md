# `stage2_patches/` — Android 8.1 Go (`lineage-15.1-wip`) üçün real mətn patch paketi

**Tarix:** 2026-12-20  
**Hədəf:** `SM-J200H` / `j23g` / `SC8830` (`armeabi-v7a`, 32-bit, non-Treble, 936 MB RAM)  
**Baza:** `Vuhased/android_device_samsung_j23g@lineage-15.1-wip` (`7eabd2f76fe0969b50c870988ec52574f7f16c0a`), `Vuhased/android_device_samsung_scx30g2-common@lineage-15.1-wip` (`e656bccd06b08358b995ccfd844258f8dcd5201e`), `Vuhased/android_kernel_samsung_j23g@lineage-15.1-wip` (`d6def4aaee3181d72bbfcaf8f2837a9774e5fc32`)

Bütün fayllar GitHub **raw** mənbələrindən real mətnlər əsasında hazırlanıb (təxmin yoxdur); hər dəyişiklik yalnız konkret `R-XX` riskini bağlayır. Cihaza heç nə yazılmır/flash edilmir.

## Fayl → risk xəritəsi

| Patch faylı | Hədəf mənbə yolu | Bağladığı risk | Nə dəyişir |
| :--- | :--- | :--- | :--- |
| `device_j23g/AndroidProducts.mk` | `device/samsung/j23g/AndroidProducts.mk` | **R-11** | `PRODUCT_MAKEFILES := $(LOCAL_DIR)/j23g.mk` → `$(LOCAL_DIR)/lineage.mk` (`lineage_j23g` lunch işləyir) |
| `device_j23g/vendorsetup.sh` | `device/samsung/j23g/vendorsetup.sh` | **R-11** | `xenonhd_j23g-${i}` → `lineage_j23g-${i}`, dövr sırası `eng userdebug user` |
| `device_j23g/lineage.mk` | `device/samsung/j23g/lineage.mk` | **R-01, R-11** | `PRODUCT_FULL_TREBLE_OVERRIDE := true` silinir; `$(LOCAL_PATH)/j23g.mk` → `device/samsung/j23g/j23g.mk` (açıq yol) |
| `device_j23g/j23g.mk` | `device/samsung/j23g/j23g.mk` | **R-02** | `LOCAL_PATH`-dən sonra `$(call inherit-product, $(SRC_TARGET_DIR)/product/go_defaults.mk)` əlavə olunur → `build/target/product/go_defaults_common.mk` `ro.config.low_ram=true`, `ro.lmk.critical_upgrade=true`, `ro.lmk.upgrade_pressure=40`, `pm.dexopt.shared=quicken`, heap `128m/256m` verir |
| `device_j23g/BoardConfig.mk` | `device/samsung/j23g/BoardConfig.mk` | **R-01, R-12** | `PRODUCT_FULL_TREBLE_OVERRIDE := true` və `BOARD_VNDK_VERSION := current` çıxarılır; `BOARD_WLAN_DEVICE_REV := bcm4343`, `WIFI_DRIVER_NVRAM_PATH_PARAM`, `WIFI_BAND := 802_11_ABG`, `USE_BLUETOOTH_BCM4343 := true`, `BOARD_BLUETOOTH_BDROID_BUILDCFG_INCLUDE_DIR := device/samsung/j23g/bluetooth`, `BOARD_CUSTOM_BT_CONFIG := device/samsung/scx35-common/bluetooth/libbt_vndcfg.txt` qaytarılır |
| `device_j23g/fstab.sc8830` | `device/samsung/j23g/rootdir/fstab.sc8830` | **R-05** | CANLI `SM-J200H` `by-name` case-i: `SYSTEM`, `CACHE`, `KERNEL`, `HIDDEN`, `RECOVERY` **BÖYÜK**; `efs`, `prodnv`, `userdata` **kiçik** hərf. Qalan sətirlər (zram, vold, /data) bazadaki kimidir |
| `scx30g2_common/system.prop` | `device/samsung/scx30g2-common/system.prop` | **R-03** (L-002) | `ro.config.zram.compressor=lz4` → `lzo` (kernel defconfig-də LZ4 yoxdur, `CONFIG_CRYPTO_LZO=y` var); `ro.config.zram.disksize=512M` → `320M` (L-002 aralığı 256–384 MB) |
| `kernel/apply_stage2_defconfig.py` | `kernel/samsung/j23g/arch/arm/configs/j23g-dt_defconfig` (skript işlədilir) | **R-04** (+ 16 pariteti) | Real sətirləri yoxlayıb `CONFIG_SDCARD_FS=y`, `CONFIG_CPUSETS=y`, `CONFIG_PROC_PID_CPUSET=y`, `CONFIG_INET_UDP_DIAG=y`, `CONFIG_NETFILTER_XT_MATCH_OWNER=y` edir; `CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE=y` olmadığını assert edir; `grep` çıxışı verir |
| `local_manifest_los151.xml` | WSL2 `.repo/local_manifests/local_manifest_los151.xml` | **R-06** (pin) | Bütün device/kernel/vendor repo-ları SHA ilə pin olunur; `vendor/samsung/scx30g2-common` = `j23g/android_vendor_samsung_scx30g2-common@cm-14.1`; `hardware/sprd` = `Vuhased/android_hardware_sprd@lineage-16-without` (açıq R-06 xəbərdarlığı ilə) |

## Real mənbə URL-ləri və baza SHA-256

Bütün URL-lər `https://raw.githubusercontent.com/<repo>/<branch>/<path>` formatındadır:

| Mənbə fayl | Ölçü | Baza SHA-256 |
| :--- | ---: | :--- |
| `Vuhased/android_device_samsung_j23g/lineage-15.1-wip/AndroidProducts.mk` | 769 B | `bd5a35a67524ef0c810e32238a9410d5b73510cad60dbfb7cf8433289b7dfff6` |
| `Vuhased/android_device_samsung_j23g/lineage-15.1-wip/vendorsetup.sh` | 869 B | `cb41b69343b25d7978dafe8f86fcca8a1e30adac70b9684b2ca2ff1213a4fafa` |
| `Vuhased/android_device_samsung_j23g/lineage-15.1-wip/j23g.mk` | 1,555 B | `d8a1d788cc6b727fedb5d7175b3a69a04429e50501eef00b29f822be341c1c64` |
| `Vuhased/android_device_samsung_j23g/lineage-15.1-wip/lineage.mk` | 1,584 B | `2da20950c2e2f3b05cbeb6d923f965b680b3fc0591e27687b49c81c780643ecf` |
| `Vuhased/android_device_samsung_j23g/lineage-15.1-wip/BoardConfig.mk` | 2,819 B | `3fffb5ee150d0c0720ae051a8282731e233cffb059e2d09c5dc86edd29ac3973` |
| `Vuhased/android_device_samsung_j23g/lineage-15.1-wip/rootdir/fstab.sc8830` | 2,095 B | `f5435315bfc633edf1c237965fac2b2f5de663e73b7a8557291615d70ef44a7c` |
| `Vuhased/android_device_samsung_scx30g2-common/lineage-15.1-wip/system.prop` | 1,468 B | `25356d629d76edd2aee0cc41c7c3e7013d80fc2ef8744e738169c2e7b430e053` |
| `Vuhased/android_kernel_samsung_j23g/lineage-15.1-wip/arch/arm/configs/j23g-dt_defconfig` | 88,732 B | `0af5ed1b6092452ba4caffaaa27b25f8d842af3ade793e9d0fde94d19ee0f9d6` |

**Suffiks-1 yoxlaması (16-without pariteti):** `Vuhased/android_kernel_samsung_j23g/lineage-16-without/arch/arm/configs/j23g-dt_defconfig` (`88,668 B`, SHA-256 `bbc63916047dbdd540dafeb64aa2ca2800f431eee4e9a155ae4ab6cfa79196a1`) bu 5 simvolun hamısını `=y` daşıyır; `apply_stage2_defconfig.py` 15.1 bazasında yalnız bu 5 simvolu dəyişir (4 hunk, 5 sətir fərq).

**Kernel Kconfig sübutu (L-008, `lineage-15.1-wip`, raw grep):**
- `fs/sdcardfs/Kconfig`: `config SDCARD_FS` → `tristate "sdcard file system"`; `fs/Kconfig` içində `source "fs/sdcardfs/Kconfig"` (BLOCK daxilində); `fs/Makefile`: `obj-$(CONFIG_SDCARD_FS) += sdcardfs/`
- `init/Kconfig`: `config CPUSETS` (`bool`) və `config PROC_PID_CPUSET` (`depends on CPUSETS`, `default y`)
- `net/ipv4/Kconfig`: `config INET_UDP_DIAG` (`depends on INET_DIAG && (IPV6 || IPV6=n)`; baza defconfig-da `CONFIG_INET_DIAG=y`, `CONFIG_IPV6=y`)
- `net/netfilter/Kconfig`: `config NETFILTER_XT_MATCH_OWNER` (`depends on NETFILTER_ADVANCED`; baza defconfig-da `CONFIG_NETFILTER_ADVANCED=y`)

**`ro.config.low_ram` sübutu:** `LineageOS/android_build@lineage-15.1/target/product/go_defaults.mk` (`712 B`) → `go_defaults_common.mk` (`2,283 B`): `PRODUCT_PROPERTY_OVERRIDES += ro.config.low_ram=true ro.lmk.critical_upgrade=true ro.lmk.upgrade_pressure=40`, `dalvik.vm.heapgrowthlimit=128m`, `dalvik.vm.heapsize=256m`. (`SRC_TARGET_DIR := $(TOPDIR)build/target` — `LineageOS/android_build@lineage-15.1/core/config.mk`.)

## WSL2-də tətbiq qaydası (yalnız lokal; sonra `repo sync`)

```bash
# 1) Device tree patch-ləri (hər faylın yerinə kopyala)
cp stage2_patches/device_j23g/AndroidProducts.mk   device/samsung/j23g/AndroidProducts.mk
cp stage2_patches/device_j23g/vendorsetup.sh       device/samsung/j23g/vendorsetup.sh
cp stage2_patches/device_j23g/j23g.mk              device/samsung/j23g/j23g.mk
cp stage2_patches/device_j23g/lineage.mk           device/samsung/j23g/lineage.mk
cp stage2_patches/device_j23g/BoardConfig.mk       device/samsung/j23g/BoardConfig.mk
cp stage2_patches/device_j23g/fstab.sc8830         device/samsung/j23g/rootdir/fstab.sc8830
cp stage2_patches/scx30g2_common/system.prop       device/samsung/scx30g2-common/system.prop

# 2) Kernel defconfig patch-i (idempotent; --check ilə yalnız yoxlama)
python3 stage2_patches/kernel/apply_stage2_defconfig.py kernel/samsung/j23g/arch/arm/configs/j23g-dt_defconfig
python3 stage2_patches/kernel/apply_stage2_defconfig.py kernel/samsung/j23g/arch/arm/configs/j23g-dt_defconfig --check

# 3) Manifest
cp stage2_patches/local_manifest_los151.xml .repo/local_manifests/local_manifest_los151.xml
```

**Qeyd:** `fstab.sc8830` yalnız `device/samsung/j23g/rootdir/fstab.sc8830`-dir; `device/samsung/scx30g2-common/rootdir/fstab.sc8830` (TARGET_RECOVERY_FSTAB) artıq canlı case ilə uyğundur (`SYSTEM/CACHE/.../efs/prodnv/userdata`) və dəyişdirilmir.

## Hələ açıq qalan risklər (bu patch paketi bağlamır)

| Risk | Status | Növbəti addım |
| :--- | :--- | :--- |
| R-06 (`hardware/sprd` 15.1 branch-ı yoxdur) | **AÇIQ** — manifest-də 16-without pin olunub, uyğunluq yoxlanılmayıb | İlk `m` build-də `hardware/sprd` xətalarını yoxla; 15.1 uyğun fork/backport lazım ola bilər |
| R-14 (Vuhased kernel cihazda boot testi olunmayıb) | **AÇIQ** — Stage 2 CI standalone build + statik `boot.img` auditi başlayır | CI nəticəsi və `out_stage2/boot_stage2_test.img` |
| R-15 (`/system` 1.4 GB limiti) | **AÇIQ** — real `system.img` ölçüsü build-dən sonra | WSL2-də `system.img ≤ 1,572,864,000` yoxlaması |
| R-16 (SELinux permissive, 14.1 policy) | **QƏBUL** (PoC permissive) | Stage 3 sərtləşdirmə |
| LZ4 (`ro.config.zram.compressor=lz4`) | **BAĞLANDI** — `lzo` + `CONFIG_CRYPTO_LZO=y` yoxlanıldı | — |
