# DECISIONS — Dəyişməz Layihə Qərarları (Konstitusiya)

## 1. Dəmir Prinsiplər
1. **Cihaz təhlükəsizliyi (Hard-Stop):**
   - PC-dəki `sm-j200h-backup/` (`efs.img`, `prodnv.img`, `twrp_backup`) **heç vaxt dəyişdirilmir və silinmir**.
   - `j2lte`, `exynos`, `3475`, `arm64`, `a64`, `arm32_binder64` fayl/ROM/TWRP imicləri **qətiyyən qadağandır**.
2. **Sübut məcburiyyəti:**
   - Heç bir agent *"işləyir / düzəldildi / keçdi"* yaza bilməz. Yalnız **real build logu, SHA-256 hash, `git diff`, `dmesg` və ya `logcat` sübutu** qəbul edilir.
3. **Asimmetrik token disiplini:**
   - **Builder / Log / Axtarış:** `karpathy-guidelines` + sərt qənaət (`grep`, `git diff`, `scripts/filter_log.py` ilə son `error:` + 40 sətir kontekst).
   - **Auditor / Təhlükəsizlik:** **Sıfır güzəşt dəqiqlik** — token qənaəti üçün kritik yoxlama kəsilmir.
4. **Tək həqiqət mənbəyi:**
   - Yalnız Git + `PROJECT_STATE.md`, `DECISIONS.md`, `FAILURE_LOG.md`, `LESSONS.md`. Köhnə çat tarixçəsi sübut deyil.

## 2. Muxtariyyət və İcazə Qaydası
- **İcazə SORUŞMA (avtonom icra et):** oxuma, analiz, `git diff`, yeni fayl/skript/patch yazma, `exp/*` branch yaratma, `filter_log.py` işlətmə, `PROJECT_STATE.md` / `FAILURE_LOG.md` / `LESSONS.md` yeniləmə, `adb` read-only skanlar.
- **MÜTLƏQ İCAZƏ AL (yalnız təhlükəli/geri qaytarılmaz işlər):** PC-dən fayl silmə (`rm`/`Remove-Item`), telefona `dd`/Odin/recovery/boot/ROM flash etmə, repartition/`REPIT`/PIT, `main` branch-ə force-push, şəxsi/sirr məlumat paylaşma.

## 3. Xətaya Pilləli Reaksiya Zənciri (`1 → 2 → 3-Strike`)
- **1-ci `REJECT`:** Auditor konkret səbəb + minimal düzəliş verir → Builder yalnız o xətanı düzəldir + `FAILURE_LOG.md` yenilənir.
- **2-ci `REJECT` (eyni problem):** Reasoning/model bir pillə qalxır (`Low/Medium` → `High` və ya `Pro`) + `LESSONS.md`-ə xəbərdarlıq qaydası yazılır.
- **3-cü `REJECT` (`3-Strike`):** Avtomatik **STOP** → əlavə token xərclənmir, `PROJECT_STATE.md`-ə bloklayıcı yazılır, istifadəçidən strateji qərar istənilir.

## 4. OpenCode Model Bölgüsü (0 AZN + Token Saving)
| Rol | Model | Reasoning |
| :--- | :--- | :---: |
| Rutin / grep / log filtr / state yeniləmə | `Gemini 2.5 Flash-Lite` və ya `Auto Router` | `Low` |
| **Builder (30%)** — patch, YAML, `BoardConfig`, skript | `Gemini 3 Flash Preview` və ya `Free Router` | `Medium` |
| **Auditor (70%)** — `PASS/REJECT`, `j2lte`/API/brick auditi | `Gemini 3.1 Pro Preview` | `Medium`/`High` |
| İstifadə ETMƏ | `qwen3.5:4b` | — |

## 5. Texniki Məhdudiyyətlər (0 AZN)
- Tam Android 8.1+ (150–200 GB+) build pulsuz buludlarda (GitHub Actions ~43–63 GB, Kaggle 20 GB daimi, Colab ~12 GB RAM, Oracle 2 OCPU/12 GB ARM64) **etibarlı deyil**.
- **GitHub Actions (public)** yalnız **kernel** və **TWRP** yığmaq üçün işlədilir.
- Windows PowerShell-də `npx.ps1` bloklanır → həmişə **`npx.cmd`** işlət.
- Kernel/ramdisk redaktəsi yalnız **WSL2 ext4** içində aparılır (NTFS icazə/symlink-ləri pozur).
