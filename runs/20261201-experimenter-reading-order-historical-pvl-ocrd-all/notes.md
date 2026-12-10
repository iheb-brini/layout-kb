# E-B4-03 reading order on historical pages

## What was run
- datasets: ocrd-dta; LIMIT=0; PaddleOCR-VL max pages per dataset: 0
- methods: rules (naive, xycut, columns, each also -rtl), LayoutReader layout-only (+ mirrored), PaddleOCR-VL (own blocks, IoU-matched)

## Results (kendall-tau macro / ro-edit-distance macro / exact-order-rate)
### ocrd-dta (gold, region)
- columns: pages 4399, tau 0.8526777962444537, ned 0.17808404201367878, exact 0.642191407137986
- columns-rtl: pages 4399, tau 0.8390432878217345, ned 0.18231373272389825, exact 0.6376449192998409
- columns@pvl-matched: pages 3419, tau 0.7795857026207005, ned 0.18224726104223019, exact 0.7002047382275519
- naive: pages 4399, tau 0.8858194684098779, ned 0.13949732558107086, exact 0.7085701295749034
- naive-rtl: pages 4399, tau 0.8842513171943319, ned 0.14190952737257825, exact 0.7024323709934076
- naive@pvl-matched: pages 3419, tau 0.8758412490956072, ned 0.12521042377725616, exact 0.7800526469727991
- paddleocr-vl: pages 3419, tau 0.8304053818722809, ned 0.14140213236440213, exact 0.7680608365019012, GT match rate 0.6377184466019418
- xycut: pages 4399, tau 0.8826460227669425, ned 0.14371997461644762, exact 0.7026596953853148
- xycut-rtl: pages 4399, tau 0.8526622664453232, ned 0.17370391407860536, exact 0.6474198681518527

## To fill in after the run
- cBAD 2019 is silver: say how many pages had a ReadingOrder and how many equal the XML order (data_stats_cbad2019.json).
- PaddleOCR-VL scores cover matched GT items only; compare with naive@pvl-matched / columns@pvl-matched, not with the full-page rows.
- Reported numbers come only through read_paper leads; none are entered here.

## Surprises / problems
- Added 2026-12-01 at the owner's request ("run the full OCR-D set too"): PaddleOCR-VL on all OCR-D-DTA pages (`PVL_MAX_PAGES=0 ALLOW_LONG_PVL=1`, `SKIP_LR=1`). It supersedes the 500-page sample in `20261201-experimenter-reading-order-historical-pvl-ocrd`. The rule rows on all pages repeat `20261129-experimenter-reading-order-historical-ocrd` exactly. cBAD 2019 was not run, so the cBAD item above does not apply.
- The run was seeded with the sample's 500 page outputs (copied into the preds folder, `RESUME=1` skips pages whose raw JSON exists). It started at 21:44 on GPUs 4 and 7, was stopped at 21:47 after 8 more pages and restarted on GPUs 0, 1, 4 and 7 at the owner's request. `run.sh` splits pages per shard up front (1,103 pages each).
- Timing: 3,912 pages parsed in this run, 17.11 GPU-h from `pvl/timings_shard*.jsonl` (15.1-17.0 s/page per shard); with the sample's 2.20 GPU-h the full set took about 19.3 GPU-h. Shards ended at 01:53 (GPUs 0 and 4), 02:05 (GPU 1) and 02:24 (GPU 7); scoring finished 02:25. GPU 7 was slowest early on (23 s/page at 22:45) and averaged 17.0 s/page. Peak GPU memory (whole device, nvidia-smi): GPU 0 22,937 MiB, GPU 1 29,083 MiB, GPU 4 24,951 MiB, GPU 7 29,233 MiB.
- PaddleOCR-VL parsed all 4,412 pages (status success for every page, no errors in the shard logs). Matching (IoU 0.5): 13,137 of 20,600 GT regions matched (rate 0.638, same as the sample's 0.640), 40,568 predicted blocks. 3,419 pages have at least two matched regions and are scored; 993 have fewer.
- Result on the 3,419 scored pages: PaddleOCR-VL tau 0.830 (micro 0.911), ned 0.141, exact 0.768. The top-to-bottom rule on the same matched regions (`naive@pvl-matched`) is better on all three: tau 0.876 (micro 0.908), ned 0.125, exact 0.780. `columns@pvl-matched` is worse on tau (0.780) and ned (0.182). This confirms the sample: on these mostly single-column prints PaddleOCR-VL's learned order does not beat sorting regions top to bottom. Its micro tau (0.911, pooled over all pairs) is slightly above naive's (0.908), so the macro gap comes from pages with few matched regions, where one swap costs a lot.
- Contrast with TextBite (`20261129-experimenter-reading-order-historical`): there PaddleOCR-VL (0.987) beat the rules on the same matched items by far, because TextBite pages have several columns.
- CURATOR: rows r-0243 to r-0248 added to results.csv (PaddleOCR-VL, top-to-bottom and column-aware on the PaddleOCR-VL-matched subset, Kendall tau and edit distance), same format as the TextBite rows r-0239 to r-0242.
