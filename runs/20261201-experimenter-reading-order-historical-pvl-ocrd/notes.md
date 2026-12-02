# E-B4-03 reading order on historical pages

## What was run
- datasets: ocrd-dta; LIMIT=0; PaddleOCR-VL max pages per dataset: 500
- methods: rules (naive, xycut, columns, each also -rtl), LayoutReader layout-only (+ mirrored), PaddleOCR-VL (own blocks, IoU-matched)

## Results (kendall-tau macro / ro-edit-distance macro / exact-order-rate)
### ocrd-dta (gold, region)
- columns: pages 4399, tau 0.8526777962444537, ned 0.17808404201367878, exact 0.642191407137986
- columns-rtl: pages 4399, tau 0.8390432878217345, ned 0.18231373272389825, exact 0.6376449192998409
- columns@pvl-matched: pages 374, tau 0.8011074713968703, ned 0.18351755196674974, exact 0.6925133689839572
- naive: pages 4399, tau 0.8858194684098779, ned 0.13949732558107086, exact 0.7085701295749034
- naive-rtl: pages 4399, tau 0.8842513171943319, ned 0.14190952737257825, exact 0.7024323709934076
- naive@pvl-matched: pages 374, tau 0.8899878720419772, ned 0.12575080890588905, exact 0.7647058823529411
- paddleocr-vl: pages 374, tau 0.8567959791772315, ned 0.1331852936131011, exact 0.767379679144385, GT match rate 0.6403759705762158
- xycut: pages 4399, tau 0.8826460227669425, ned 0.14371997461644762, exact 0.7026596953853148
- xycut-rtl: pages 4399, tau 0.8526622664453232, ned 0.17370391407860536, exact 0.6474198681518527

## To fill in after the run
- cBAD 2019 is silver: say how many pages had a ReadingOrder and how many equal the XML order (data_stats_cbad2019.json).
- PaddleOCR-VL scores cover matched GT items only; compare with naive@pvl-matched / columns@pvl-matched, not with the full-page rows.
- Reported numbers come only through read_paper leads; none are entered here.

## Surprises / problems
- Added 2026-12-01 at the owner's request ("start it", GPUs 4 and 7): PaddleOCR-VL reading order on OCR-D-DTA, the pack's default 500-page SHA-1 sample. LayoutReader skipped (`SKIP_LR=1`; it already ran on OCR-D in `20261201-experimenter-reading-order-historical-layoutreader`). The rule rows here repeat `20261129-experimenter-reading-order-historical-ocrd` exactly (same 4,399 pages, same scores).
- Data and environment were rebuilt for this run (disk rule: earlier copies archived to Drive and deleted). OCR-D restored from `ocrd-layout-gt-dta.tar.zst` on Drive, MD5 `5b44ef28f50b90eecb3cbe87a5c4705b` equal to the upload record, 4,413 PAGE files. PaddleOCR-VL venv rebuilt with E-B6-01/setup.sh sections 1-2 (paddlepaddle-gpu 3.2.1 cu126, paddleocr 3.7.0); weights PaddlePaddle/PaddleOCR-VL@dae29965 and PP-DocLayoutV2@b7366822, SHA-256 checked.
- Smoke test (LIMIT=8) ran at 6.1 s/page and is in $DATA_ROOT/_smoke_runs/E-B4-03/ (not committed). The 500 sampled pages were slower: 15.2 s/page per GPU, 2.20 GPU-h in total (two shards, 20:34-21:43). Peak GPU memory (whole device, nvidia-smi): GPU 4 31,107 MiB, GPU 7 29,091 MiB.
- PaddleOCR-VL parsed all 500 pages. Matching (IoU 0.5): 1,567 of 2,447 GT regions matched (rate 0.640), 4,432 predicted blocks. 374 pages have at least two matched regions and are scored; 126 have fewer.
- Result on the 374 matched pages: PaddleOCR-VL tau 0.857 (micro 0.918), ned 0.133, exact 0.767. The top-to-bottom rule on the same matched regions (`naive@pvl-matched`) is better on tau (0.890) and ned (0.126) and equal on exact order (0.765); `columns@pvl-matched` is worse (0.801). So on these mostly single-column prints PaddleOCR-VL's learned order does not beat sorting regions top to bottom.
- Contrast with TextBite (`20261129-experimenter-reading-order-historical`): there PaddleOCR-VL (0.987) beat `naive@pvl-matched` (0.272) by far, because TextBite pages have several columns. OCR-D-DTA's naive rule is already strong (0.886 on all pages).
- No results.csv rows from this sample: the full-set run below covers all pages and supersedes it; its rows will follow the format of the TextBite PaddleOCR-VL rows r-0239 to r-0242 (split "PaddleOCR-VL-matched items").
- The full OCR-D set (all pages, `PVL_MAX_PAGES=0 ALLOW_LONG_PVL=1`, owner's go-ahead 2026-12-01) runs next as `20261201-experimenter-reading-order-historical-pvl-ocrd-all`, seeded with this run's 500 page outputs so they are not parsed twice.
