# DIVA-HisDB CSG18 p. 116: page and ground-truth overlay

Exported on the DGX on 2026-11-30 for the lecture deck (St. Gallen, Cod. Sang. 18, p. 116, training split).

| File | What | Size |
| --- | --- | --- |
| `csg18-p116-page.jpg` | the page image, resized | 1664 × 2496 px, JPEG quality 88 |
| `csg18-p116-gt-overlay.jpg` | the same page with the pixel ground truth blended at 45% opacity | 1664 × 2496 px, JPEG quality 88 |

## Sources

Both from the DIVAHisDB.tar.gz release (Zenodo 10.5281/zenodo.19127869), as extracted under `$DATA_ROOT/diva-hisdb/raw/tar/`
on the DGX, inside `hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/diva-hisdb/hisdoc/`:

- image: `img-CS18.zip` → `img/training/e-codices_csg-0018_116_max.jpg`
- pixel GT: `pixel-level-gt-CS18.zip` → `pixel-level-gt/training/e-codices_csg-0018_116_max.png`

Original size of both: 3328 × 4992 px. Resized to 1664 px wide (aspect ratio kept, Lanczos).

## Class colours

Classes are decoded as in `experiments/E-B7-04/diva_data.py` (`REGION_BITS`): DIVA's pixel GT stores class flags in
the blue channel. Boundary flags (red channel) are ignored; background is left untouched.

| Blue-channel bit | Class | Colour |
| --- | --- | --- |
| 0x08 | main text | `#1F5C99` blue |
| 0x02 | comment (glosses) | `#3C9A3C` green |
| 0x04 | decoration | `#B04418` orange |

Where a pixel has more than one bit set (for example a coloured initial inside the main text, 0x08 + 0x04), main
text is drawn over comment, which is drawn over decoration. On this page 6.8% of pixels are main text, 13.5% comment
and 0.7% decoration.

## Licence

DIVA-HisDB (Simistira et al., ICFHR 2016), Zenodo 10.5281/zenodo.19127869, CC BY 4.0; image e-codices
