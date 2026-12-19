# Stage 1 Dry-Run Repack Report — j23g-ai-lab

## Qısa xülasə
`out_stage1/boot_stage1_test.img` dry-run paketləmesi yaradıldı və **PASS** aldı. Cihaza heç nə yazılmadı, backup orijinal faylları yalnız `rb` ilə oxunub.

## Girdilər (yalnız oxunur, rb)
| Fайl | Yol | Ölçü | SHA256 |
|------|-----|------|--------|
| stok kernel.img | `C:\Users\Muhammad\Desktop\sm-j200h-backup\j23g_bak\kernel.img` | 16,777,216 | `cfb79d75db919d875c4b1368bc041cf9dbb21ab164f63810cece4d6316ccef1f` |
| yeni zImage | `out_stage1/zImage` | 5,474,248 | `3b7ce0ef3fe39ea3c71b599cbf36d90d5b48471bb381b6291d744ca2fec82004` |

## Stok boot.img v0 header (kernel.img-dən, 608 bayt)
| Səhnə | Dəyər |
|-------|-------|
| magic | `ANDROID!` |
| kernel_size (stok) | 3,959,128 |
| kernel_addr | 0x00008000 |
| ramdisk_size | 1,375,318 |
| ramdisk_addr | 0x01000000 |
| second_size | 0 |
| second_addr | 0x00f00000 |
| tags_addr | 0x01d88000 |
| page_size | 2,048 |
| dt_size | 106,496 |
| unused | 0 |
| cmdline | `buildvariant=userdebug` |

## Stok layout offsets (PAGE-ALIGNED, page_size=2048)
| Bölmə | Offset | Ölçü |
|-------|--------|------|
| header | 0 | 608 bayt |
| kernel | 2,048 | 3,959,128 bayt |
| ramdisk | 3,962,880 | 1,375,318 bayt |
| dt | 5,339,136 | 106,496 bayt |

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

## Məbni assert-ləri (yoxlama olmadan PASS yazmaq QADAĞANDIR)
| Assert | Nəticə |
|--------|--------|
| `boot_img[:8] == b"ANDROID!"` | ✅ PASS |
| `padded_ramdisk[:2] == b"\x1f\x8b"` (gzip) | ✅ PASS |
| `padded_dt[:4] in (QCDT, \xd0\x0d\xfe\xed, SPRD)` | ✅ PASS (SPRD) |
| `boot_img[-16:] == b"SEANDROIDENFORCE"` | ✅ PASS |
| `len(boot_img) <= 16,777,216` | ✅ PASS |
| `cmdline.startswith(b"buildvariant=userdebug")` | ✅ PASS |

## Re-parse təsdiqi (çıxış faylı yenidən parse edilərək stock SHA256 ilə müqayisə)
| Yoxlama | Stock SHA256 | Çıxış SHA256 | Nəticə |
|---------|-------------|-------------|--------|
| ramdisk | `32915739adf2dbba052d3509125532fcf99763bed4bacd599e51f3374883ebf9` | eyni | ✅ PASS |
| dt | `6fbcc39c21f2fc07d1d854e0ff21b96c154052158d3faf9689f82cdd5a3324fe` | eyni | ✅ PASS |
| kernel_size | 3,959,128 | 5,474,248 (yeni) | ✅ PASS |

**boot_stage1_test.img SHA256:** `48f523c2abd1d4a7894a28aea2fb3135e832c51b223fb62554fb9e3c7fad6cd3`

## Qeyd
`out_stage1/` qovluğu `.gitignore`-dəyor — binary fayl repo-ya push olunmur.
