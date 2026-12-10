# E-B4-03 reading order on historical pages

## What was run
- datasets: textbite, ocrd-dta, arams; LIMIT=0; PaddleOCR-VL max pages per dataset: 500
- methods: rules (naive, xycut, columns, each also -rtl), LayoutReader layout-only (+ mirrored), PaddleOCR-VL (own blocks, IoU-matched)

## Results (kendall-tau macro / ro-edit-distance macro / exact-order-rate)
### textbite (gold, box)
- columns: pages 840, tau 0.8612939627358912, ned 0.08128379177296115, exact 0.8166666666666667
- columns-rtl: pages 840, tau 0.24831776342488887, ned 0.3741802323157273, exact 0.3345238095238095
- layoutreader: pages 840, tau 0.3644393397115723, ned 0.3399809187179759, exact 0.38095238095238093
- layoutreader-mirror: pages 840, tau 0.1635807392548862, ned 0.4465227402411722, exact 0.25476190476190474
- naive: pages 840, tau 0.36900293862004246, ned 0.3289676796274272, exact 0.3821428571428571
- naive-rtl: pages 840, tau 0.351634249603813, ned 0.3384421324855268, exact 0.37023809523809526
- xycut: pages 840, tau 0.8015387096685059, ned 0.1075463941431769, exact 0.7226190476190476
- xycut-rtl: pages 840, tau 0.22255116005588507, ned 0.39679538354772853, exact 0.30833333333333335
### ocrd-dta (gold, region)
- columns: pages 4399, tau 0.8526777962444537, ned 0.17808404201367878, exact 0.642191407137986
- columns-rtl: pages 4399, tau 0.8390432878217345, ned 0.18231373272389825, exact 0.6376449192998409
- layoutreader: pages 4399, tau 0.8677965683979186, ned 0.16215147752288442, exact 0.6731075244373721
- layoutreader-mirror: pages 4399, tau 0.8468580261068454, ned 0.18564815437810056, exact 0.6326437826778814
- naive: pages 4399, tau 0.8858194684098779, ned 0.13949732558107086, exact 0.7085701295749034
- naive-rtl: pages 4399, tau 0.8842513171943319, ned 0.14190952737257825, exact 0.7024323709934076
- xycut: pages 4399, tau 0.8826460227669425, ned 0.14371997461644762, exact 0.7026596953853148
- xycut-rtl: pages 4399, tau 0.8526622664453232, ned 0.17370391407860536, exact 0.6474198681518527
### arams (gold, line)
- columns: pages 313, tau 0.9549075631503746, ned 0.0002904443799012489, exact 0.6517571884984026
- columns-rtl: pages 313, tau 0.9593278833034355, ned 0.0011756082043621978, exact 0.65814696485623
- layoutreader: pages 313, tau 0.9697124764078507, ned 0.03172067549064353, exact 0.6230031948881789
- layoutreader-mirror: pages 313, tau 0.9708280924366494, ned 0.035735723275659374, exact 0.645367412140575
- naive: pages 313, tau 0.9919641131198292, ned 0.0011756082043621978, exact 0.7284345047923323
- naive-rtl: pages 313, tau 0.991986795442831, ned 0.0011756082043621978, exact 0.7252396166134185
- xycut: pages 313, tau 0.9730255597376034, ned 0.0011756082043621978, exact 0.6869009584664537
- xycut-rtl: pages 313, tau 0.9741396005793842, ned 0.0011756082043621978, exact 0.6900958466453674

## To fill in after the run
- cBAD 2019 is silver: say how many pages had a ReadingOrder and how many equal the XML order (data_stats_cbad2019.json).
- PaddleOCR-VL scores cover matched GT items only; compare with naive@pvl-matched / columns@pvl-matched, not with the full-page rows.
- Reported numbers come only through read_paper leads; none are entered here.

## Surprises / problems
- Third E-B4-03 run, 2026-12-01: rules and LayoutReader only (`SKIP_PVL=1`, `GPU_IDS=3`,
  `DATASETS="textbite ocrd-dta arams"`, `RUN_SUFFIX=layoutreader`). The owner approved both non-commercial gates
  (`ACCEPT_LAYOUTREADER_NC=1`, `ACCEPT_ARAMS=1`) on 2026-12-01 ("it's non commercial anyway").
- PaddleOCR-VL on AraMS-28k was **not run**: its venv (`$DATA_ROOT/_envs/vlm-parser-paddleocr-vl`, from E-B6-01) had been
  deleted to free space. Rebuilding it means re-running experiments/E-B6-01/setup.sh sections 1-2.
- **Added later (2026-12-01, evening): PaddleOCR-VL on AraMS-28k was tried and dropped, by owner decision.**
  - Setup: AraMS restored from the owner's Drive archive (MD5 matched the upload record, 3,940 files); the E-B6-01 venv
    rebuilt (sections 1-2 only: paddlepaddle-gpu 3.2.1 cu126, paddleocr 3.7.0; both weights re-fetched at the pinned
    revisions, sha256 ok); E-B4-03 setup with `ACCEPT_ARAMS=1 DATASETS=arams` (30 unit tests ok).
  - Smoke test: `DATASETS=arams SKIP_LR=1 LIMIT=8 GPU_IDS="4 7" RUN_SUFFIX=pvl-arams bash run.sh` on physical GPUs 4 and 7.
    8 of 8 pages parsed, 0 failed, **38.7 s/page** (so the 313 test pages would take about 3.4 GPU-h).
  - **Finding: the pack's PaddleOCR-VL metric cannot score AraMS.** AraMS GT is line-level (about 22 lines per page in
    book_03), while PaddleOCR-VL returned 1-3 `text` blocks per page, each covering most of the main text. The pack
    scores PaddleOCR-VL only on GT items matched one-to-one to a block at IoU >= 0.5, so 2 of 174 GT lines matched
    (GT match rate 0.012) and no page had two matched items: tau, edit distance and exact-order rate are all empty.
    On TextBite the same metric works because its GT is region-level, close to PaddleOCR-VL's blocks.
  - Options put to the owner: skip, run all 313 pages anyway (text and block counts only, no order score), or add a
    line-to-block metric (assign each GT line to the block containing most of it, order lines by block, ties inside a
    block). **Owner: "Skip and record it".** The full run was not started.
  - The smoke run folder (`20261201-...-pvl-arams-smoke8`) and its predictions were kept outside the repository and
    archived with the DGX data; they were not committed.
- TextBite test pages had been deleted as well; they were fetched again with textbite_zip.py (964 images, verify ok).
  Zenodo's api URL gives 403 from the DGX, so the `records/15746283/files/textbite-dataset.zip?download=1` form was
  used; Zenodo answered HTTP 429 to 8 parallel range requests, so the last 180 images were fetched with `-j 2`.
  The rule rows (naive, xycut, columns) for TextBite and OCR-D are identical to the 2026-11-29 runs, so the data is the same.
- AraMS-28k: zip sha256 checked, 14 books, deleted after extraction. Test split: 314 pages, 313 scored (one has no
  ordered pair); 175 margin lines anchored into the main order, 69 not anchored (not scored).
- LayoutReader (hantian/layoutreader, layout-only port, input in naive order) beats no simple rule on any dataset:
  TextBite tau 0.364 (xycut 0.802, columns 0.861), OCR-D-DTA 0.868 (naive 0.886), AraMS 0.970 (naive 0.992).
  On TextBite it stays close to its naive input order (0.369), so it does not recover the multi-column order
  there. As README risk 4 says, it was trained on modern Word pages (ReadingBank) and is out of domain here.
- AraMS (right-to-left): `naive` and `naive-rtl` are almost equal (0.992). The GT is mostly one main-text block per
  page, so the right-to-left variants change little. ro-edit-distance is near 0 for the rules because it uses the
  main-line chain only (README).
- Runtime: 11,380 LayoutReader forward passes in 241 s (0.019 s per page) on one A100; peak 1.2 GB on GPU 3.
  (The 2.8 GB peak on GPU 0 in metrics.json is another process: the sampler records all GPUs.)
- Predictions and per-page scores: `$DATA_ROOT/_preds/E-B4-03/20261201-experimenter-reading-order-historical-layoutreader/`
  (24 MB; `lr_*.jsonl`, `rules_*.jsonl`, `pages_*.jsonl`). `scripts/overlay_predictions.py ro --method layoutreader` draws them.
- Smoke run (LIMIT=20) moved to `$DATA_ROOT/_smoke_runs/E-B4-03/`.
