# E-B4-03 reading order on historical pages

## What was run
- datasets: ocrd-dta; LIMIT=0; PaddleOCR-VL max pages per dataset: 500
- methods: rules (naive, xycut, columns, each also -rtl), LayoutReader layout-only (+ mirrored), PaddleOCR-VL (own blocks, IoU-matched)

## Results (kendall-tau macro / ro-edit-distance macro / exact-order-rate)
### ocrd-dta (gold, region)
- columns: pages 4399, tau 0.8526777962444537, ned 0.17808404201367878, exact 0.642191407137986
- columns-rtl: pages 4399, tau 0.8390432878217345, ned 0.18231373272389825, exact 0.6376449192998409
- naive: pages 4399, tau 0.8858194684098779, ned 0.13949732558107086, exact 0.7085701295749034
- naive-rtl: pages 4399, tau 0.8842513171943319, ned 0.14190952737257825, exact 0.7024323709934076
- xycut: pages 4399, tau 0.8826460227669425, ned 0.14371997461644762, exact 0.7026596953853148
- xycut-rtl: pages 4399, tau 0.8526622664453232, ned 0.17370391407860536, exact 0.6474198681518527

## To fill in after the run
- cBAD 2019 is silver: say how many pages had a ReadingOrder and how many equal the XML order (data_stats_cbad2019.json).
- PaddleOCR-VL scores cover matched GT items only; compare with naive@pvl-matched / columns@pvl-matched, not with the full-page rows.
- Reported numbers come only through read_paper leads; none are entered here.

## Surprises / problems
- Second E-B4-03 run of 2026-11-29, rule-based methods only (`SKIP_PVL=1 SKIP_LR=1`, CPU, under a minute). The main run
  (`20261129-experimenter-reading-order-historical`) covers TextBite with PaddleOCR-VL. It has its own folder because run.sh
  step 6 rewrites metrics.json/notes.md for the datasets of the call only; run.sh got a `RUN_SUFFIX` option for that.
- Data: Zenodo returned 403 to the pack's api URLs from the DGX, so the owner downloaded `batches.tar.gz` by hand with the
  `records/19348674/files/batches.tar.gz?download=1` form. md5 `416ad39bc0fdb317968abc6eadba99d0` checked, 4,413 PAGE files.
  The archive was deleted after extraction (`KEEP_ARCHIVES=0`, the owner's request).
- OCR-D-DTA: 4,412 of 4,413 pages have a ReadingOrder; 13 have no ordered pair, so 4,399 are scored. In 1,959 pages the
  ReadingOrder equals the XML region order. 3,172 regions are outside the ReadingOrder and are not scored.
- Unlike TextBite, `naive` (top-to-bottom) is the best rule here (tau 0.886) and the `-rtl` variants lose little. Probably (not checked): DTA prints
  are mostly single-column, so column logic buys nothing and can split a column wrongly.
- cBAD 2019 was dropped: none of its 3,021 PAGE files (train 755, eval 755, test 1,511) contains a ReadingOrder element, so
  there is no ground truth to score. The attempt is in $DATA_ROOT/_aborted_runs/E-B4-03/ (moved, not deleted).
- LayoutReader stays skipped (CC BY-NC-SA 4.0 gate not approved).
