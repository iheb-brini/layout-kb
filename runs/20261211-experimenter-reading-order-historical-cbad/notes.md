# E-B4-03 reading order on historical pages

## What was run
- datasets: cbad2019; LIMIT=0; PaddleOCR-VL max pages per dataset: 500
- methods: rules (naive, xycut, columns, each also -rtl), LayoutReader layout-only (+ mirrored), PaddleOCR-VL (own blocks, IoU-matched)

## Results (kendall-tau macro / ro-edit-distance macro / exact-order-rate)
### cbad2019 (silver, region)
- columns: pages 1200, tau 0.2580906219147571, ned 0.5006515179718221, exact 0.27
- columns-rtl: pages 1200, tau 0.6814863607000228, ned 0.3292169897312406, exact 0.4508333333333333
- layoutreader: pages 1200, tau 0.7012874466061396, ned 0.3049495327067814, exact 0.4925
- layoutreader-mirror: pages 1200, tau 0.6620164698705953, ned 0.3394275884344336, exact 0.44416666666666665
- naive: pages 1200, tau 0.8154449840251953, ned 0.17401441225339476, exact 0.6283333333333333
- naive-rtl: pages 1200, tau 0.814197796882252, ned 0.18421792111006124, exact 0.5891666666666666
- xycut: pages 1200, tau 0.48235074581630566, ned 0.36638644489213607, exact 0.38166666666666665
- xycut-rtl: pages 1200, tau 0.7433478015344444, ned 0.26297965975858373, exact 0.5

## To fill in after the run
- cBAD 2019 is silver: say how many pages had a ReadingOrder and how many equal the XML order (data_stats_cbad2019.json).
- PaddleOCR-VL scores cover matched GT items only; compare with naive@pvl-matched / columns@pvl-matched, not with the full-page rows.
- Reported numbers come only through read_paper leads; none are entered here.

## Surprises / problems
- Run 2026-12-11 to close the last open E-B4-03 step, the cBAD 2019 silver check: rules and LayoutReader on the cBAD 2019
  test split (`DATASETS=cbad2019 CBAD_SPLITS=test SKIP_PVL=1 GPU_IDS=5 RUN_SUFFIX=cbad`). PaddleOCR-VL was not run on
  cBAD (it was not among the open steps; see the end of this section).
- State of the other open items in resources/experiments.csv: "PaddleOCR-VL on OCR-D-DTA" was already done on 2026-12-01
  on all pages (`20261201-experimenter-reading-order-historical-pvl-ocrd-all`, results r-0243 to r-0248), and
  "PaddleOCR-VL on AraMS" was tried and dropped by the owner the same day ("Skip and record it": the line-level GT cannot be
  matched to PaddleOCR-VL's page-wide blocks, match rate 0.012; see `20261201-experimenter-reading-order-historical-layoutreader`).
  The csv text predates both, so nothing else was run.
- Data: the test split only (1,511 PAGE + 1,511 JPEG, 2.2 GB) was restored from the owner's Drive archive
  `cbad-2019.tar.zst` (streamed `rclone cat | zstd -dc | tar -x`, members `cbad-2019/raw/test/*`); the stream MD5
  `b193cbf51d5980a7b594e92eed380aa4` equals the UPLOAD.tsv record. Zenodo was not used.
- **The cBAD 2019 PAGE files have no PAGE `ReadingOrder` element.** The first smoke run stopped with
  `pages_without_reading_order: 1511` (README "UNVERIFIED" item; folder kept as
  `$DATA_ROOT/_smoke_runs/E-B4-03/E-B4-03-cbad-smoke20-failed-noRO`, archived). All 1,511 files are Transkribus exports
  (`<Creator>TRP`), and the only order is the Transkribus attribute `custom="readingOrder {index:N;}"` on every region
  and line. Fix (pack code, uncommitted): `ro_data.py` reads that attribute as one ordered group of the page's top-level
  regions, **for cbad2019 only** (`custom_ro=True` in `prep_cbad`; OCR-D, TextBite, AraMS parsing is unchanged), and counts
  it as `ro_source:transkribus-custom-attr`. New unit test `test_transkribus_custom_reading_order` (31 tests pass).
- What the silver order is (data_stats_cbad2019.json): 1,473 of 1,511 test pages have region indices (38 have no
  region with an index), 13,403 regions (12,450 TextRegion, 953 ImageRegion), median 3 regions per page, max 445,
  31 pages with >= 50 regions. 273 pages have one region (no pair), so 1,200 pages are scored. **On all 1,473 pages the
  index order equals the XML document order** (`pages_ro_equals_xml_order` = 1473). Between consecutive regions that sit
  side by side (vertical overlap > 50%, no horizontal overlap) the order goes right-to-left 3,053 times and
  left-to-right 3,160 times. So the order is the tool's element order, not a reading convention, and the scores below
  measure agreement with that export, not reading-order quality (README risk 2). Keep cBAD out of any gold comparison.
- Result (macro over 1,200 pages; kendall-tau / ro-edit-distance / exact-order-rate): naive 0.815 / 0.174 / 0.628,
  naive-rtl 0.814 / 0.184 / 0.589, xycut-rtl 0.743 / 0.263 / 0.500, layoutreader 0.701 / 0.305 / 0.493,
  columns-rtl 0.681 / 0.329 / 0.451, layoutreader-mirror 0.662 / 0.339 / 0.444, xycut 0.482 / 0.366 / 0.382,
  columns 0.258 / 0.501 / 0.270. The right-to-left column rules beat their left-to-right forms by a wide margin, which
  fits the coin-flip left/right order above rather than any script direction (cBAD pages are Latin script).
  pred_rows_invalid = 0 for every method; LayoutReader skipped no page (max 445 boxes < 510).
- Runtime: LayoutReader 2,946 forward passes (1,473 pages x 2 variants) in 64 s wall on GPU 5 (0.0197 s per pass), so
  about 0.02 GPU-h including the two smoke runs. Peak GPU memory (whole device, nvidia-smi): GPU 5 1,269 MiB; all other
  GPUs stayed at 1 MiB.
- Background jobs: `setsid nohup ... &` started from the agent's shell was killed when the shell call returned (the
  first restore and setup attempts died silently); they were rerun as harness background tasks.
- Not done: PaddleOCR-VL on cBAD 2019 (500-page sample, about 2 GPU-h at the OCR-D rate of 15 s/page, plus a rebuild of the
  E-B6-01 venv). Scoring it against a tool-export order adds little; ask the owner before running it.
- Large outputs (pages, rules, LayoutReader predictions, per-page scores) were in
  `$DATA_ROOT/_preds/E-B4-03/20261211-experimenter-reading-order-historical-cbad/` and were archived to Drive as
  `E-B4-03-cbad-outputs.tar.zst` with the smoke runs, then deleted locally. The cBAD test data was deleted locally; the
  full dataset stays on Drive as `cbad-2019.tar.zst`.
