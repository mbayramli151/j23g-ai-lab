# j23g-ai-lab — 30/70 Multi-Agent Android ROM & Kernel Lab

Samsung Galaxy J2 **SM-J200H (`j23g`, Spreadtrum SC8830, 32-bit `armeabi-v7a`, 936 MB RAM)** üçün **0 AZN**, sistemli, səhvdən öyrənən **30% Builder / 70% Auditor** lab strukturu.

## Qovluq quruluşu
- `PROJECT_STATE.md` — canlı həqiqət mənbəyi (cari mərhələ, növbəti tək tapşırıq).
- `DECISIONS.md` — dəyişməz qərarlar, muxtariyyət qaydası və model bölgüsü.
- `FAILURE_LOG.md` — baş verən konkret xətalar və log parçaları.
- `LESSONS.md` — **məcburi qaydalar** (`Builder` hər işdən əvvəl oxuyur!).
- `skills/` — `j23g-orchestrator`, `j23g-builder`, `j23g-auditor` (`SKILL.md`).
- `scripts/filter_log.py` — 50.000 sətirlik build loqunu yalnız `error:` + 40 sətir kontekstə endirir.
- `.github/workflows/kernel-build.yml` — `free-disk-space` əsaslı pulsuz GitHub Actions kernel şablonu.

## Sürətli başlanğıc (Windows + GitHub)
1. Bu qovluğu PC-də aç (məs. `C:\Users\Muhammad\Desktop\j23g-ai-lab`).
2. `git init && git add . && git commit -m "init: j23g-ai-lab 30/70 blueprint"`
3. GitHub-da **public** `j23g-ai-lab` reposu yarat və push et (heç vaxt `backups/`, `*.img`, `.env` yükləmə — `.gitignore` qoruyur).
4. OpenCode-da bu qovluğu aç; **hər yeni mərhələdə təzə sessiya aç** və yalnız `PROJECT_STATE.md`, `DECISIONS.md`, `LESSONS.md` fayllarını ver.

## 30 saniyəlik Failover (Limit dolsa orkestratoru dəyiş)
Yeni çat / OpenCode / Antigravity sessiyasına bunu yapışdır:
> Sən `j23g-ai-lab` layihəsinin orkestratorusan. Köhnə çat tarixçəsinə güvənmə. `PROJECT_STATE.md`, `DECISIONS.md`, `FAILURE_LOG.md`, `LESSONS.md` fayllarını oxu və `skills/j23g-orchestrator/SKILL.md` qaydaları ilə yalnız **cari növbəti tək tapşırığı** davam etdir.
