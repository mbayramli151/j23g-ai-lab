# Stage 1 Boot.img Audit — j23g-ai-lab

## Stoq (backup) kernel.img — Android boot.img v0 header

Kaynak: `C:\Users\Muhammad\Desktop\sm-j200h-backup\j23g_bak\kernel.img` (yalnız **rb** — oxunur, dəyişmir).

| Səhnə | Dəyər |
|-------|-------|
| magic | `ANDROID!` (`414e44524f494421`) |
| kernel_size | 3,959,128 bayt |
| kernel_addr | 0x00008000 |
| ramdisk_size | 1,375,318 bayt |
| ramdisk_addr | 0x01000000 |
| second_size | 0 |
| second_addr | 0x00f00000 |
| tags_addr | 0x01d88000 |
| page_size | 2,048 bayt |
| dt_size | 106,496 bayt |
| unused | 0 |
| unused2 | 0x00000000 |
| name | (boş) |
| cmdline | `dvariant=userdebug` |
| SEANDROIDENFORCE offset | 5,445,632 |

### Yerleşim (page-size 2,048 ilə biaslandı)
| Bölmə | Başlangıç | Bitiş | Ölçü |
|-------|-----------|-------|------|
| header | 0 | 611 | 612 bayt |
| kernel | 2,048 | 3,961,175 | 3,959,128 bayt |
| ramdisk | 3,962,880 | 5,338,197 | 1,375,318 bayt |
| second | — | — | 0 |
| dt | 5,339,136 | 5,445,631 | 106,496 bayt |
| SEANDROIDENFORCE | 5,445,632 | 5,445,647 | 16 bayt |
| **Fayl ümumi ölçü** | — | — | **16,777,216 bayt (16 MiB)** |

## Yeni zImage ilə boot.img ≤ 16 MiB yoxlaması

| Bədən | Ölçü (bayt) |
|-------|-------------|
| header | 612 |
| yeni zImage (run 50523100916) | 5,474,248 |
| stok ramdisk | 1,375,318 |
| stok dt_size | 106,496 |
| SEANDROIDENFORCE | 16 |
| **Cəmi** | **6,956,690** |
| **16 MiB limit** | **16,777,216** |
| **Sığır?** | **✅ BƏLƏ** |
| Boş yer (headroom) | 9,820,526 bayt |

## Nəticə

Yeni Stage 1 zImage (5,474,248 bayt) stok ramdisk (1,375,318 bayt) + stok dt (106,496 bayt) + header (612 bayt) + SEANDROIDENFORCE (16 bayt) ilə vəsaitən 6,956,690 bayt olur və 16 MiB (`16,777,216` bayt) limitində rahat sığır. **boot.img ≤ 16 MiB qabiliyyəti: TƏSdiqə본.**
