# PROJECT_STATE — j23g-ai-lab

**Son yenilənmə:** 2026-12-20  
**Cari mərhələ:** `Stage 2 — PoC Plan (2.1 Tamamlandı)`  
**Aktiv branch:** `master`  
**Son təsdiqlənmiş cihaz statusu:** `LineageOS 14.1-20180215-UNOFFICIAL-j23g` (Android 7.1.2, API 25, kernel `3.10.65`, bootloader `J200HXXU0AQF1`)

## Cihazın canlı təsdiqlənmiş profili
- **Model / SoC:** `SM-J200H` / `j23g` / **Spreadtrum SC8830** (`SC7730SE`, `armeabi-v7a`, `cortex-a7`, 32-bit, **non-Treble**)
- **RAM / Yaddaş:** `936 MB` (`~396 MB` boş, reboot sonrası) · `/system`: `1.4 GB` (`mmcblk0p25`) · `/data`: `5.2 GB` (`mmcblk0p27`, `3.7 GB` boş)
- **Ekran:** `540x960` (`240 dpi`, Super AMOLED)
- **Recovery:** `TWRP 3.0.2-1-ashyx` (`omni_j23g-eng 5.1.1 LYZ28N`, build `2016-10-24`)
- **ADB:** `uid=0(root)`, SELinux `Permissive` (`su` binarı yoxdur)
- **PC backup (TOXUNULMAZ):**
  - Xam 10 bölmə (`~77 MB`): `C:\Users\Muhammad\Desktop\sm-j200h-backup\j23g_bak\` (`efs.img`, `prodnv.img`, `wfixnv1/2`, `tdfixnv1/2`, `modem/2`, `kernel.img`, `recovery.img`)
  - TWRP MD5-li backup (`~2.3 GB`): `C:\Users\Muhammad\Desktop\sm-j200h-backup\twrp_backup\j23g_los141_20261219\`

## Mərhələlər və Gate statusu
- [x] **Stage 0.1:** `j23g` / `parthibx24` / `Vuhased` ağacları, `j23g-dt_defconfig`, ayrılmış `dt.img` + `SEANDROIDENFORCE`, `acroreiser` `3.10 eBPF` və `rigaz29` `BPF-less` auditi (`docs/stage0_audit.md`, `L-009`).
- [x] **Stage 1:** ✅ **PASS** (run 50523100916, 9m04s, 5,474,248 bayt zImage + 103,036 bayt dtb) — baseline `j23g-dt_defconfig` kernel build tamamlandı; `j23g-dt_defconfig` + `SEANDROIDENFORCE` + ayrılmış `dt.img`. Dry-run `boot_stage1_test.img` (6,959,120 bayt) ≤ 16 MiB PASS.
- [x] **Stage 2.1 (Research):** ✅ **COMPLETE** — `cm-14.1` vs `lineage-15.1-wip` vs `lineage-16-without` üçün `BoardConfig`, product `*.mk`, `system.prop`, kernel defconfig, son commit-lər və `proprietary-files.txt` real GitHub API/raw ilə yoxlanıldı; risklər `R-01…R-16` (`docs/stage2_poc_plan.md`). Qərar: Stage 2 PoC bazası **Android 8.1 Go (`lineage-15.1-wip`) + lokal patch set**; Android 9 Go (`lineage-16-without`) yalnız stretch/ehtiyat; 0 AZN tam ROM build **yalnız lokal WSL2-də**, GitHub Actions yalnız kernel/TWRP/audit.
- [ ] **Stage 2 (PoC):** Android 8.1 Go (`ro.config.low_ram=true`) — boot + ekran + toxunma + Wi-Fi.
- [ ] **Stage 3 (Tam):** Kamera + audio + RIL/SIM/BT/GPS (yalnız Stage 2 sabitləşdikdən sonra Android 10–16 `eBPF` vs `BPF-less` eksperimenti).

## Növbəti TƏK tapşırıq
Stage 2.1 tamamlandı (`docs/stage2_poc_plan.md`, risklər `R-01…R-16`). Növbəti konkret addım: **15.1 patch set-i hazırla və kernel `lineage-15.1-wip`-i Stage 1 üsulu ilə standalone build + `boot.img` statik audit-dən keçir**:
`AndroidProducts.mk`/`vendorsetup.sh` → `lineage_j23g` wiring (R-11); `j23g.mk`-ə `go_defaults.mk` inherit / `ro.config.low_ram=true` (R-02); `PRODUCT_FULL_TREBLE_OVERRIDE` + `BOARD_VNDK_VERSION` çıxar (R-01); `BOARD_WLAN_DEVICE_REV=bcm4343`, `WIFI_BAND=802_11_ABG`, BT flag-larını qaytar (R-12); ZRAM `lzo` + `256–384M` (R-03); `CONFIG_SDCARD_FS=y` və ya `ro.sys.sdcardfs=false` (R-04); fstab `by-name` case yoxlaması (R-05).

## Açıq bloklayıcılar
Yoxdur.

