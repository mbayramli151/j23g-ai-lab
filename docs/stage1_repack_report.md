# Stage 1 Dry-Run Repack Report — j23g-ai-lab

## Qısa xülasə
`out_stage1/boot_stage1_test.img` dry-run paketləmesi yaradıldı və **PASS** aldı. Cihaza heç nə yazılmadı, backup orijinal faylları yalnız `rb` ilə oxunub.

## Girdilər (yalnız oxunur, rb)
| Fайl | Yol | Ölçü | SHA256 |
|------|-----|------|--------|
| stok kernel.img | `C:\Users\Muhammad\Desktop\sm-j200h-backup\j23g_bak\kernel.img` | 16,777,216 | `cfb79d75db919d875c4b1368bc041cf9dbb21ab164f63810cece4d6316ccef1f` |
| yeni zImage | `out_stage1/zImage` | 5,474,248 | `3b7ce0ef3fe39ea3c71b599cbf36d90d5b48471bb381b6291d744ca2fec82004` |

## Stok boot.img v0 header (kernel.img-dən)
| Səhnə | Dəyər |
|-------|-------|
| magic | `ANDROID!` |
| kernel_size (stok) | 3,959,128 |
| kernel_addr | 0x00008000 |
| ramdisk_size | 1,375,318 |
| ramdisk_addr | 0x01000000 |
| second_size | 0 |
| tags_addr | 0x01d88000 |
| page_size | 2,048 |
| dt_size | 106,496 |
| cmdline | `dvariant=userdebug` |

## Yaranan fayl: out_stage1/boot_stage1_test.img
Düzey: `padded_header (2048) + padded_new_zImage + padded_stock_ramdisk + padded_stock_dt + SEANDROIDENFORCE (16)`

| Bədən | Padded ölçü (bayt) |
|-------|---------------------|
| header | 2,048 |
| yeni zImage (kernel_size yeniləndi → 5,474,248) | 5,474,304 |
| stok ramdisk | 1,376,256 |
| stok dt | 106,496 |
| SEANDROIDENFORCE | 16 |
| **Ümumi** | **6,959,120** |
| **16 MiB limit** | **16,777,216** |
| **Sığır?** | **✅ BƏLƏ** |

## Yoxlamalar (heçbəri ciçətdən çıxmır)
| Yoxlama | Nəticə |
|---------|--------|
| magic == b"ANDROID!" | ✅ PASS |
| file size <= 16,777,216 | ✅ PASS |
| SEANDROIDENFORCE son 16 baytdadır | ✅ PASS |
| SHA256 hesablanıb | ✅ PASS |

**SHA256:** `39650825edc29969edfe813ad18527d928065a0c9000a91387ef2115aabe4c20`

## Qeyd
`out_stage1/` qovluğu `.gitignore`-dəyor — binary fayl repo-ya push olunmur.
