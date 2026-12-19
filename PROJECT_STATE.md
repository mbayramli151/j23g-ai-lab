# PROJECT_STATE — j23g-ai-lab

**Son yenilənmə:** 2026-12-19  
**Cari mərhələ:** `Stage 1 — GitHub Actions Standalone Kernel Build (Hazırlıq)`  
**Aktiv branch:** `main`  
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
- [ ] **Stage 2 (PoC):** Android 8.1 / 9.0 Go (`ro.config.low_ram=true`) — boot + ekran + toxunma + Wi-Fi.
- [ ] **Stage 3 (Tam):** Kamera + audio + RIL/SIM/BT/GPS (yalnız Stage 2 sabitləşdikdən sonra Android 10–16 `eBPF` vs `BPF-less` eksperimenti).

## Növbəti TƏK tapşırıq
Stage 1 qurulması və dry-run repack tamamlandı (run 50523100916, PASS). `docs/stage1_bootimg_audit.md` və `docs/stage1_repack_report.md` hazırlanıb, boot.img ≤ 16 MiB yoxlaması başa çatdı. Növcə: Stage 2 PoC planı.
`j23g-ai-lab` paketini **public GitHub repo**-ya push edib **Stage 1 `workflow_dispatch`** işini başlatmaq (baseline `parthibx24` `cm-14.1` `3.10.65` + `j23g-dt_defconfig`).

## Açıq bloklayıcılar
Yoxdur.

