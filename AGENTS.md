# AGENTS — Sərbəst Seansı Qaydaları

Hər OpenCode sessiyası başlanqda aşağıdakı emrleri icra et:

## 1. Oxunacaq fayllar (mütləq)
- `PROJECT_STATE.md` — cari mərhələ, cihaz profili, açiq bloklayıcılar, növbəti tapşırıq.
- `LESSONS.md` — məcburi qaydalar (L-001–L-011). Hər işdən əvvəl oxunmalıdır.

## 2. Sərt qadağalar (yazı, flash, dəyişiklik QADAĞANDIR)
1. **Cihaza HEÇ NƏ yazma / flash etmə** — `adb push`, `dd`, `fastboot`, `Odin` heç biri icra edilmir. Yalnız oxumaq və ya temp qovluğa kopyalamaq olar.
2. **Orijinal backup faylları dəyişməyə və silmə qadağandır** — `C:\Users\Muhammad\Desktop\sm-j200h-backup\` qovluğundakı faylları yalnız oxuya və ya temp-e kopyalaya bilərsən.
3. **`j2lte`, `exynos`, `3475`, `arm64`, `zImage-dtb` sözlərinin heç birini işləmə** — yalnız `j23g` / `SM-J200H` / `SC8830` / `armeabi-v7a`.

## 3. Loq filtri
- Tam build loqunu AI kontekstinə yapışdırmaq **QADAĞANDIR**.
- Yalnız `python3 scripts/filter_log.py <log>` çıxışını (`logs/latest_error.txt`) istifadə et.

## 4. Repo təhlükəsizliyi
- Binary faylları (`*.img`, `*.zImage`, `*.dtb`) heç vaxt repo-ya push etmə.
- `out_stage1/` qovluğunu `.gitignore`-da yoxla.
