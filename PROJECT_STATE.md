# PROJECT_STATE — j23g-ai-lab

**Son yenilənmə:** 2026-12-20  
**Cari mərhələ:** `Stage 2 — PoC (2.2/2.3 Kernel + boot dry-run PASS; lokal WSL2 audit NO-GO)`  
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
- [x] **Stage 2.2 (Patch set):** ✅ **COMPLETE** — `stage2_patches/` real mətn patchləri (9 fayl + `README.md`, baza `Vuhased@lineage-15.1-wip`, commit `383493e`): `AndroidProducts.mk`/`vendorsetup.sh`/`lineage.mk` → `lineage_j23g` (R-11), `j23g.mk` → `go_defaults.mk`/`ro.config.low_ram=true` (R-02), `BoardConfig.mk` Treble/VNDK çıxarıldı + Wi-Fi/BT flag-ları (R-01/R-12), `fstab.sc8830` canlı case (R-05), `system.prop` ZRAM `lzo`+`320M` (R-03/L-002), `apply_stage2_defconfig.py` 5 kernel simvolu grep-təsdiqli (R-04), `local_manifest_los151.xml` pin (R-06). `.gitignore`-a `out_stage2/`.
- [x] **Stage 2.3 (Kernel CI + boot dry-run):** ✅ **PASS** — workflow `.github/workflows/kernel-build-stage2.yml`, run **`50535407428`** (commit `383493e`, `success`, 8m23s, ilk cəhd, **0 strike**); `arm-eabi-4.8@lollipop-release` + `CROSS_COMPILE` + `HOSTCFLAGS="-fcommon"`; defconfig patch PASS, `CONFIG_BUILD_ARM_APPENDED_DTB_IMAGE` set deyil; `zImage` **3,954,200 B** (`3b31f936…0b94a2`), dtb **103,036 B** (`92ccef77…7f00d4`); `out_stage2/boot_stage2_test.img` dry-run (L-012, 608 B header, page-aligned) **5,439,504 B**, SHA256 `ae104d04ac822f7c0d7c8132981f4328a9bc171b38d04524497797f45cc32a2a`, bütün assert-lər PASS (`docs/stage2_overnight_report.md`). Cihaza heç nə yazılmadı.
- [ ] **Stage 2 (PoC):** Android 8.1 Go (`ro.config.low_ram=true`) — boot + ekran + toxunma + Wi-Fi. **Lokal WSL2 audit: NO-GO (disk 75.71 GB boş < 150–250 GB; RAM 15.73 GB sərhəddə; WSL2 distro yoxdur).**
- [ ] **Stage 3 (Tam):** Kamera + audio + RIL/SIM/BT/GPS (yalnız Stage 2 sabitləşdikdən sonra Android 10–16 `eBPF` vs `BPF-less` eksperimenti).

## Növbəti TƏK tapşırıq
Lokal WSL2 build mühitini hazırla: `C:`-dən ən azı **150 GB** (tövsiyə 250 GB) boş yer aç (və ya xarici/NVMe SSD bağla), `wsl --install -d Ubuntu-22.04` ilə distro qur, `repo init -b lineage-15.1` + `stage2_patches/local_manifest_los151.xml` + `repo sync -c -j4`, `stage2_patches/` patch-lərini tətbiq et və `lineage_j23g-userdebug` (və ya `-eng`) tam ROM build-ə başla. (R-06 `hardware/sprd` 15.1 uyğunluğu ilk sync/build-də yoxlanılmalıdır.)

## Açıq bloklayıcılar
- **Disk (lokal ROM build):** `C:`-də 75.71 GB boş (399.44 GB istifadədə, cəmi 475.14 GB) — tələb 150–250 GB. WSL2 distro quraşdırılmayıb (`wsl --list --verbose` → "no installed distributions", default version 2).
- **R-06:** `Vuhased/android_hardware_sprd` yalnız `lineage-16-without` branch-ı daşıyır; `hardware/sprd` 15.1 branch-ı yoxdur.
