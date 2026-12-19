# FAILURE_LOG — Baş Verən Xətalar və Pre-Seeded Tələlər

Hər `REJECT` və ya build/test çöküşü buraya yazılır. Eyni anda çıxarılan qayda **`LESSONS.md`** faylına əlavə olunur.

| Tarix | ID | Mərhələ | Nə baş verdi / Səbəb | Sübut / Log | Nəticə |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-19 | `PRE-001` | Pre-mortem | YouTube/SamFw/GSMArena `SM-J200H`-ni səhvən Exynos 3475 (`j2lte`) kimi göstərir. `j2lte` TWRP/ROM atmaq cihazı brick edir. | `ro.hardware=sc8830`, `ro.product.device=j23g`, XDA 2026 `LOS 17.1–19.1` | `LESSONS.md` `L-001` |
| 2026-12-19 | `PRE-002` | Pre-mortem | Köhnə 8 GB microSD kartı `swap` (RAM) kimi işlətmək sürəti ~10× salır və kartı tez öldürür. | ARM/SD paging benchmark | `LESSONS.md` `L-002` |
| 2026-12-19 | `PRE-003` | Pre-mortem | Pulsuz GitHub Actions runner (`14 GB` rəsmi, `~43–63 GB` təmizləmə sonrası) tam ROM build-ə sığmır. | GitHub Runner Docs 2026 | `LESSONS.md` `L-003` |
| 2026-12-19 | `PRE-004` | Pre-mortem | `a64` / `arm32_binder64` GSI-lər **64-bit kernel** istəyir; `SM-J200H` 32-bit `armeabi-v7a` SC8830-dur. | `ponces/treble_adapter`, `andyyan-gsi` | `LESSONS.md` `L-004` |
| 2026-12-19 | `PRE-005` | Pre-mortem | PowerShell-də `npx.ps1` icra siyasətinə görə bloklanır. | PC mühiti | `LESSONS.md` `L-005` |
| 2026-12-19 | `PRE-006` | Pre-mortem | `TWRP 3.0.2-1-ashyx` CLI-da `E` bayrağı `EFS` deyil, `SD-EXT` deməkdir. | Canlı TWRP `recovery.log` | `LESSONS.md` `L-006` |
| 2026-12-19 | `F-001` | `Stage 1` (Strike 1) | Run `50521272688`: (1) `arm-eabi-gcc: not found` (Error 127) — `PATH` əvəzinə mütləq `CROSS_COMPILE` və yoxlama lazımdır; (2) Ubuntu 22.04 GCC 10+ `-fno-common` defoltuna görə `scripts/dtc/dtc` `multiple definition of 'yylloc'`. | `filtered-error-log` sətir 29, 104, 109 | `LESSONS.md` `L-010` |
| 2026-12-19 | `F-002` | `Stage 1` (Strike 2) | Run `50522148496`: AOSP `arm-eabi-4.8` master branch boşaldılıb — toolchain/quraşdırma yoxdur. Aktiv `lollipop-release` branch. | `github-actions-run-50522148496` | `LESSONS.md` `L-011` |
| 2026-12-19 | `F-003` | `Stage 1` (Auditor REJECT) | `scripts/pack_stage1_boot.py`: (1) yanlış `boot_img_hdr` formatı — 612 bayt ilə `unused2[4]` var idi, standart 608 bayt olmalı; (2) ramdisk/dt yanlış offsetdən kəşivdi (HDR_SIZE-dənbə, PAGE-ALIGNED olmadan), `cmdline` `dvariant=userdebug` çıxıb. Düzəldi: HDR_FMT='<8s10I16s512s8I' (608 bayt), ramdisk_off/dt_off PAGE-ALIGNED, gzip/DTB/SEANDROIDENFORCE assert-ləri, SHA256 re-parse təsdiqi. | `scripts/pack_stage1_boot.py` assert output | `LESSONS.md` `L-012` |

---

### Yeni qeyd şablonu
```markdown
| YYYY-MM-DD | `F-XXX` | `Stage X` | Xəta və kök səbəb (1–2 cümlə) | `logs/latest_error.txt` sətir / hash | `LESSONS.md` `L-XXX` |
```
