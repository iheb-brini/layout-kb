# B3 Text lines and baselines — index

**Status:** in progress ahead of schedule (23 paper cards, 61 cards, 13 verified; experiments E-B3-01 to E-B3-07 done) · **Scheduled:** Phase 2 (Apr-Jun 2027) · **Maintained by:** curator · **Last curated:** 2026-12-19 (L-000454; before that L-000409, L-000206)

## Scope

- Covers: Line/baseline segmentation, historical pages, coupling to HTR
- Datasets to start from: cBAD / READ-BAD, DIVA-HisDB
- Metrics: Baseline P/R/F, pixel IoU
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

From `python3 scripts/check_cards.py --block B3` on 2026-12-19 (L-000454): 61 cards, all pass.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 23 | 23 | 0 | 0 | 0 |
| dataset | 16 | 9 | 7 | 0 | 0 |
| method | 13 | 11 | 2 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 9 | 5 | 4 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- paper: `paper/arxiv-0704.1267`, `paper/arxiv-1505.04597` (scope unsure), `paper/arxiv-1705.03311`, `paper/arxiv-1712.01656`, `paper/arxiv-1907.04041`, `paper/arxiv-2012.14163`, `paper/arxiv-2101.07370`, `paper/arxiv-2101.07542`, `paper/arxiv-2406.09630`, `paper/arxiv-2507.05595`, `paper/arxiv-2508.19162`, `paper/arxiv-2509.12965`, `paper/arxiv-2606.04166`, `paper/arxiv-2608.26921`, `paper/arxiv-2611.24726`, `paper/doi-10-1007-s10032-025-00526-w`, `paper/doi-10-1109-icfhr-2016-0093`, `paper/doi-10-1109-icfhr-2018-2018-00088`, `paper/doi-10-1109-icfhr2020-2020-00064`, `paper/doi-10-1145-3355610` (B0, also tagged B3), `paper/doi-10-5281-zenodo-15473122`, `paper/doi-10-5281-zenodo-17107061`, `paper/doi-10-5334-johd-465`
- dataset: `dataset/agapet`, `dataset/arams-28k` (verified), `dataset/badam` (verified), `dataset/balsac`, `dataset/diva-hisdb` (verified), `dataset/handwritten-document-dataset-splits`, `dataset/muharaf` (verified), `dataset/ocr-d-layout-gt-dta` (verified, B1, also tagged B3), `dataset/openiti-makhzan`, `dataset/orli-composite-corpus`, `dataset/rasm-2018` (verified), `dataset/read-bad` (verified), `dataset/transcriboquest-2025`, `dataset/u-diads-tl`, `dataset/vml-ahte`, `dataset/vml-moc`
- method: `method/connectivity-aware-unetpp` (verified), `method/constrained-line-finding` (B0, also tagged B3), `method/doc-ufcn`, `method/kiessling-2019-baseline-unet`, `method/kraken-blla`, `method/n-light-n-cae`, `method/orli`, `method/pp-ocrv5-det`, `method/projection-profile`, `method/rlsa` (B0, also tagged B3), `method/surya`, `method/unet-resnet34-smp` (verified), `method/unnamed-kurar-barakat-2019-multi-oriented-gaussian`
- metric: `metric/cbad-f-value` (verified), `metric/class-wise-pixel-accuracy`, `metric/diva-layout-mean-iu`, `metric/line-f-measure` (verified), `metric/line-iou` (verified), `metric/line-matched-cer`, `metric/match-table-f-measure` (verified, B0, also tagged B3), `metric/matched-line-coverage` (B4, also tagged B3), `metric/region-f1-iou50` (B0, also tagged B3)
- code: none yet. Accepted `check_code` leads: kraken (L-000220), Transkribus baseline evaluator (L-000226), DIVA evaluator (L-000227), Orli (L-000228), LTU study code (L-000229), few-shot-tl-seg (L-000230), segmentation_models_pytorch (L-000246); Doc-UFCN and Surya accepted in L-000409.
- Result rows still use slugs without a card, e.g. datasets `dataset/cbad-2019`, `dataset/horae`, `dataset/cbad` (r-0921, likely `dataset/read-bad`); methods `method/aru-net`, `method/dhsegment`, `method/start-follow-read`, `method/pp-ocrv5-det-quad` (an alias on `method/pp-ocrv5-det`), the provisional `method/unnamed-kurar-barakat-2020-*` slugs (L-000409), and from L-000454 `method/tesseract-3-04`, `method/tesseract-4-0-beta`, `method/abbyy-finereader-engine-11`, `method/google-cloud-vision-document-text-detection`, `method/kfcn`, `method/rdi-rasm2018`, `method/unnamed-cohen-2014-single-oriented-gaussian`.

Verification:
- L-000206 checked 5 cards. Verified: `metric/cbad-f-value`, `dataset/diva-hisdb`, `metric/line-iou`, `metric/line-f-measure`. `metric/class-wise-pixel-accuracy` was fixed and left `found`.
- L-000409 checked 5 cards, the most linked-to `found` ones: `dataset/arams-28k`, `dataset/badam`, `dataset/read-bad`, `dataset/muharaf`, `method/connectivity-aware-unetpp`.
  - Verified (every claim held): `dataset/read-bad`, `dataset/muharaf`, `method/connectivity-aware-unetpp`. Their result-row pointers were brought up to date after this run's merge.
  - Fixed and left `found`: `dataset/badam` (two claims were sourced to the wrong section or not in the source) and `dataset/arams-28k` (a misread run note; see Open questions).
  - Details are in `logs/curator/L-000409.md`.
- L-000454 checked 5 cards: `metric/match-table-f-measure` (most linked, 14), `dataset/vml-moc`, `dataset/rasm-2018`, `paper/arxiv-2101.07542`, `method/unnamed-kurar-barakat-2019-multi-oriented-gaussian`.
  - Verified: `metric/match-table-f-measure`, `dataset/rasm-2018`.
  - Fixed and left `found`: `dataset/vml-moc` (three result-row ids off by one; venue line not in the arXiv PDF), `paper/arxiv-2101.07542` ("ASAR" not in the cited records, now sourced to Zenodo; "learning-free" not the paper's word), the multi-oriented Gaussian method card ("learning-free" and "binarised input" not stated; reference details needed the reference list).
  - Details are in `logs/curator/L-000454.md`.

Duplicate cards: none found (L-000206, L-000409, L-000454). L-000454 compared the 61 B3 cards by slug, title and aliases; the Zenodo-record paper cards (`paper/doi-10-5281-zenodo-*`) and their dataset cards describe the same release by design (paper vs dataset type) and are not duplicates. `metric/line-f-measure` and `metric/match-table-f-measure` share the MatchScore but are different protocols. They stay separate and link each other. `method/surya` (line detector) and the slugs `method/surya-layout`, `method/surya-reading-order` and `method/surya-table-rec` in result rows are different Surya components, not duplicates.

## Coverage (datasets × methods)

From `results/results.csv` on 2026-12-19 after the L-000454 merge (r-0001 to r-1952). 448 rows over 128 dataset × method pairs (254 reported, 194 reproduced). No row merged by other blocks' curators between r-1759 and r-1938 touches a B3 card or metric.

Which rows are counted:
- rows whose `card` is a B3 card;
- rows whose metric is a B3 metric: cBAD P/R/F, line IU, pixel IU, DR/RA/FM, DIVA mean IU, class-wise pixel accuracy, matched-line coverage, line-matched CER.

"(no card)" means the slug in the row has no card yet.

| Dataset | Method | Reported rows | Reproduced rows | Row ids |
| --- | --- | ---: | ---: | --- |
| dataset/agapet | method/doc-ufcn | 0 | 1 | r-0545 |
| dataset/agapet | method/kraken-blla | 0 | 1 | r-0543 |
| dataset/agapet | method/pp-ocrv5-det | 0 | 1 | r-0546 |
| dataset/agapet | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0547 |
| dataset/agapet | method/surya | 0 | 1 | r-0544 |
| dataset/arams-28k | method/connectivity-aware-unetpp | 0 | 6 | r-0448 to r-0453 |
| dataset/arams-28k | method/doc-ufcn | 0 | 3 | r-0401 to r-0403 |
| dataset/arams-28k | method/kraken-blla | 0 | 9 | r-0409 to r-0411, r-0442 to r-0447 |
| dataset/arams-28k | method/pp-ocrv5-det | 0 | 3 | r-0418 to r-0420 |
| dataset/arams-28k | method/pp-ocrv5-det-quad (no card) | 0 | 3 | r-0426 to r-0428 |
| dataset/arams-28k | method/surya | 0 | 3 | r-0434 to r-0436 |
| dataset/arams-28k | method/unet-resnet34-smp | 0 | 6 | r-0454 to r-0459 |
| dataset/badam | method/connectivity-aware-unetpp | 0 | 3 | r-0463 to r-0465 |
| dataset/badam | method/doc-ufcn | 0 | 1 | r-0404 |
| dataset/badam | method/kiessling-2019-baseline-unet | 3 | 0 | r-1639 to r-1641 |
| dataset/badam | method/kraken-blla | 3 | 6 | r-0201, r-0202, r-0412, r-0460 to r-0462, r-1398 to r-1400 |
| dataset/badam | method/pp-ocrv5-det | 0 | 1 | r-0421 |
| dataset/badam | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0429 |
| dataset/badam | method/surya | 0 | 1 | r-0437 |
| dataset/badam | method/unet-resnet34-smp | 0 | 3 | r-0466 to r-0468 |
| dataset/balsac | method/doc-ufcn | 12 | 0 | r-1681 to r-1684, r-1701 to r-1704, r-1721 to r-1724 |
| dataset/bentham-r0 (no card) | method/hi-sam (no card) | 1 | 0 | r-0075 |
| dataset/bozen (no card) | method/kraken-blla | 9 | 0 | r-1407 to r-1412, r-1416 to r-1418 |
| dataset/cbad (no card) | method/aru-net (no card) | 1 | 0 | r-0921 |
| dataset/cbad-2019 (no card) | method/curt (no card) | 1 | 0 | r-0139 |
| dataset/cbad-2019 (no card) | method/docextractor (no card) | 1 | 0 | r-0138 |
| dataset/cbad-2019 (no card) | method/jia-2021-baseline-primitives (no card) | 1 | 0 | r-0136 |
| dataset/cbad-2019 (no card) | method/kraken-blla | 3 | 4 | r-0203 to r-0206, r-1395 to r-1397 |
| dataset/cbad-2019 (no card) | method/orli | 3 | 2 | r-0084 to r-0086, r-0788, r-0789 |
| dataset/cbad-2019 (no card) | method/planet-cbad-2019 (no card) | 1 | 0 | r-0137 |
| dataset/diva-hisdb | method/alberti-2019-labeling-cutting-grouping (no card) | 1 | 0 | r-0141 |
| dataset/diva-hisdb | method/aru-net (no card) | 1 | 0 | r-0140 |
| dataset/diva-hisdb | method/connectivity-aware-unetpp | 4 | 0 | r-0175 to r-0178 |
| dataset/diva-hisdb | method/dhsegment (no card) | 1 | 0 | r-0926 |
| dataset/diva-hisdb | method/doc-ufcn | 12 | 0 | r-1697 to r-1700, r-1717 to r-1720, r-1737 to r-1740 |
| dataset/diva-hisdb | method/islam-2023-mask-rcnn-lines (no card) | 1 | 0 | r-0143 |
| dataset/diva-hisdb | method/kraken-blla | 0 | 55 | r-0207 to r-0210, r-0327 to r-0377 |
| dataset/diva-hisdb | method/n-light-n-cae | 15 | 0 | r-1419 to r-1433 |
| dataset/diva-hisdb | method/nguyen-2022-seam-carving (no card) | 1 | 0 | r-0142 |
| dataset/diva-hisdb | method/unet-resnet34-smp | 0 | 15 | r-0378 to r-0392 |
| dataset/diva-hisdb | method/unnamed-alberti-2017-lda-initialized-dnn (no card) | 1 | 0 | r-0927 |
| dataset/diva-hisdb | method/unnamed-chen-2016-superpixel-autoencoder (no card) | 1 | 0 | r-0924 |
| dataset/diva-hisdb | method/unnamed-kurar-barakat-2020-fcn-em (no card) | 6 | 0 | r-1675 to r-1680 |
| dataset/doclaynet (no card) | method/surya | 2 | 0 | r-1744, r-1745 |
| dataset/fcr (no card) | method/orli | 2 | 0 | r-0089, r-0090 |
| dataset/fintabnet (no card) | method/surya-table-rec (no card) | 2 | 0 | r-1757, r-1758 |
| dataset/horae (no card) | method/doc-ufcn | 12 | 0 | r-1685 to r-1688, r-1705 to r-1708, r-1725 to r-1728 |
| dataset/icdar2007-handwriting-segmentation (no card) | method/unnamed-saabni-2011-seam-carving (no card) | 1 | 0 | r-0916 |
| dataset/icdar2007-handwriting-segmentation (no card) | method/unnamed-shafait-2008-background-variability (no card) | 1 | 0 | r-0919 |
| dataset/muharaf | method/connectivity-aware-unetpp | 0 | 3 | r-0472 to r-0474 |
| dataset/muharaf | method/doc-ufcn | 0 | 1 | r-0405 |
| dataset/muharaf | method/kraken-blla | 0 | 9 | r-0211 to r-0214, r-0413, r-0414, r-0469 to r-0471 |
| dataset/muharaf | method/pp-ocrv5-det | 0 | 1 | r-0422 |
| dataset/muharaf | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0430 |
| dataset/muharaf | method/start-follow-read (no card) | 8 | 0 | r-1631 to r-1638 |
| dataset/muharaf | method/surya | 0 | 1 | r-0438 |
| dataset/muharaf | method/unet-resnet34-smp | 0 | 3 | r-0475 to r-0477 |
| dataset/norhand-v3 (no card) | method/hi-sam (no card) | 1 | 0 | r-0076 |
| dataset/norhand-v3 (no card) | method/yolov8 (no card) | 2 | 0 | r-0072, r-0081 |
| dataset/nuremberg-letterbooks (no card) | method/hi-sam (no card) | 1 | 0 | r-0074 |
| dataset/ohg (no card) | method/kraken-blla | 9 | 0 | r-1401 to r-1406, r-1413 to r-1415 |
| dataset/ohg (no card) | method/orli | 2 | 0 | r-0087, r-0088 |
| dataset/omnidocbench (no card) | method/pp-structurev3 (no card) | 2 | 0 | r-1742, r-1743 |
| dataset/openiti-makhzan | method/doc-ufcn | 0 | 1 | r-0577 |
| dataset/openiti-makhzan | method/kraken-blla | 0 | 1 | r-0575 |
| dataset/openiti-makhzan | method/pp-ocrv5-det | 0 | 1 | r-0578 |
| dataset/openiti-makhzan | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0579 |
| dataset/openiti-makhzan | method/surya | 0 | 1 | r-0576 |
| dataset/orli-composite-corpus | method/orli | 1 | 0 | r-0095 |
| dataset/paddleocr-3-multilingual-det-eval (no card) | method/pp-ocrv5-det | 1 | 0 | r-1741 |
| dataset/parzival (no card) | method/unnamed-fischer-2014-text-line-extraction (no card) | 1 | 0 | r-0914 |
| dataset/pku-cpdp-layout (no card) | method/surya-reading-order (no card) | 1 | 0 | r-1756 |
| dataset/publaynet | method/surya-layout (no card) | 10 | 0 | r-1746 to r-1755 |
| dataset/rasm-2018 | method/abbyy-finereader-engine-11 (no card) | 2 | 0 | r-1941, r-1946 |
| dataset/rasm-2018 | method/doc-ufcn | 0 | 1 | r-0406 |
| dataset/rasm-2018 | method/google-cloud-vision-document-text-detection (no card) | 1 | 0 | r-1942 |
| dataset/rasm-2018 | method/kfcn (no card) | 2 | 0 | r-1943, r-1947 |
| dataset/rasm-2018 | method/kraken-blla | 0 | 1 | r-0415 |
| dataset/rasm-2018 | method/pp-ocrv5-det | 0 | 1 | r-0423 |
| dataset/rasm-2018 | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0431 |
| dataset/rasm-2018 | method/rdi-rasm2018 (no card) | 1 | 0 | r-1948 |
| dataset/rasm-2018 | method/surya | 0 | 1 | r-0439 |
| dataset/rasm-2018 | method/tesseract-3-04 (no card) | 2 | 0 | r-1939, r-1944 |
| dataset/rasm-2018 | method/tesseract-4-0-beta (no card) | 2 | 0 | r-1940, r-1945 |
| dataset/read-2016 (no card) | method/yolov8 (no card) | 1 | 0 | r-0073 |
| dataset/read-abp (no card) | method/orli | 4 | 0 | r-0091 to r-0094 |
| dataset/read-bad | method/aru-net (no card) | 2 | 0 | r-0132, r-0133 |
| dataset/read-bad | method/doc-ufcn | 24 | 0 | r-1689 to r-1696, r-1709 to r-1716, r-1729 to r-1736 |
| dataset/read-bad | method/docstrum (no card) | 0 | 3 | r-0780, r-0783, r-0786 |
| dataset/read-bad | method/gruening-2017-superpixel-line-detection (no card) | 6 | 0 | r-1389 to r-1394 |
| dataset/read-bad | method/jia-2021-baseline-primitives (no card) | 2 | 0 | r-0134, r-0135 |
| dataset/read-bad | method/kiessling-2019-baseline-unet | 3 | 0 | r-1642 to r-1644 |
| dataset/read-bad | method/kraken-blla | 0 | 2 | r-0197, r-0198 |
| dataset/read-bad | method/projection-profile | 0 | 3 | r-0779, r-0782, r-0785 |
| dataset/read-bad | method/rlsa | 0 | 3 | r-0781, r-0784, r-0787 |
| dataset/riksarkivet-bergskollegium-relationer-och-skrivelser (no card) | method/yolov8 (no card) | 3 | 0 | r-0077, r-0078, r-0082 |
| dataset/riksarkivet-goteborgs-poliskammare-fore-1900 (no card) | method/yolov8 (no card) | 3 | 0 | r-0079, r-0080, r-0083 |
| dataset/saint-gall (no card) | method/unnamed-garz-2012-interest-point-clustering (no card) | 1 | 0 | r-0915 |
| dataset/transcriboquest-2025 | method/doc-ufcn | 0 | 1 | r-0550 |
| dataset/transcriboquest-2025 | method/kraken-blla | 0 | 1 | r-0548 |
| dataset/transcriboquest-2025 | method/pp-ocrv5-det | 0 | 1 | r-0551 |
| dataset/transcriboquest-2025 | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0552 |
| dataset/transcriboquest-2025 | method/surya | 0 | 1 | r-0549 |
| dataset/u-diads-tl | method/connectivity-aware-unetpp | 7 | 0 | r-0168 to r-0174 |
| dataset/u-diads-tl | method/fest2025-cv-group (no card) | 3 | 0 | r-0162 to r-0164 |
| dataset/u-diads-tl | method/fest2025-gpi (no card) | 3 | 0 | r-0165 to r-0167 |
| dataset/u-diads-tl | method/fest2025-pero (no card) | 3 | 0 | r-0156 to r-0158 |
| dataset/u-diads-tl | method/fest2025-srcb (no card) | 3 | 0 | r-0159 to r-0161 |
| dataset/vml-ahte | method/connectivity-aware-unetpp | 0 | 3 | r-0481 to r-0483 |
| dataset/vml-ahte | method/doc-ufcn | 0 | 1 | r-0407 |
| dataset/vml-ahte | method/kraken-blla | 0 | 4 | r-0416, r-0478 to r-0480 |
| dataset/vml-ahte | method/pp-ocrv5-det | 0 | 1 | r-0424 |
| dataset/vml-ahte | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0432 |
| dataset/vml-ahte | method/surya | 0 | 1 | r-0440 |
| dataset/vml-ahte | method/unet-resnet34-smp | 0 | 3 | r-0484 to r-0486 |
| dataset/vml-ahte | method/unnamed-kurar-barakat-2020-fcn-em (no card) | 5 | 0 | r-1645 to r-1649 |
| dataset/vml-ahte | method/unnamed-kurar-barakat-2020-human-em-oracle (no card) | 5 | 0 | r-1655 to r-1659 |
| dataset/vml-ahte | method/unnamed-kurar-barakat-2020-mask-rcnn-baseline (no card) | 5 | 0 | r-1650 to r-1654 |
| dataset/vml-moc | method/doc-ufcn | 0 | 1 | r-0408 |
| dataset/vml-moc | method/kraken-blla | 0 | 1 | r-0417 |
| dataset/vml-moc | method/pp-ocrv5-det | 0 | 1 | r-0425 |
| dataset/vml-moc | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0433 |
| dataset/vml-moc | method/surya | 0 | 1 | r-0441 |
| dataset/vml-moc | method/unnamed-cohen-2014-single-oriented-gaussian (no card) | 2 | 0 | r-1951, r-1952 |
| dataset/vml-moc | method/unnamed-kurar-barakat-2019-multi-oriented-gaussian | 2 | 0 | r-1949, r-1950 |
| dataset/vml-moc | method/unnamed-kurar-barakat-2020-fcn-em (no card) | 5 | 0 | r-1660 to r-1664 |
| dataset/vml-moc | method/unnamed-kurar-barakat-2020-fcn-em-aug (no card) | 5 | 0 | r-1665 to r-1669 |
| dataset/vml-moc | method/unnamed-kurar-barakat-2020-human-em-oracle (no card) | 5 | 0 | r-1670 to r-1674 |

- Not in the table: 11 secondary rows from the B0 survey `paper/doi-10-1145-3355610` (Table 4) on non-line datasets: r-0913, r-0917, r-0918, r-0920, r-0922, r-0923, r-0925, r-0928 to r-0931. They are listed in the B0 index.
- RASM2018 rows r-1939 to r-1948 (`metric/prima-measure`, percent success, Table I of `paper/doi-10-1109-icfhr-2018-2018-00088`): Challenge 1 is page segmentation, Challenge 2 text lines; the evaluation set is the 85 competition pages, not our 90-page test split, so they do not compare with the reproduced cBAD rows.
- Rows in the table that are not text-line results: the Surya README rows (DocLayNet, PubLayNet, FinTabNet, PKU-CPDP layout, r-1744 to r-1758), the PaddleOCR 3.0 rows (OmniDocBench and the multilingual detection set, r-1741 to r-1743) and the Start-Follow-Read HTR rows on Muharaf (CER/WER, r-1631 to r-1638). They come in through B3 cards and are kept for context.
- Pairs with both reported and reproduced rows: kraken BLLA on cBAD 2019 and on BADAM; Orli on cBAD 2019. RASM2018 and VML-MOC now have reported and reproduced rows, but from different methods. The conditions differ in every pair (see Open questions). Doc-UFCN now has reported rows (Balsac, HORAE, READ-BAD, DIVA-HisDB) and reproduced rows (E-B3-06/07 datasets), but no dataset has both.
- Same method, dataset and metric, reported rows from L-000409 (check run in L-000409): every pair that differs by more than 1 point differs in its conditions, so none is a disagreement.
  - Start-Follow-Read: page-level vs line-level HTR.
  - Doc-UFCN: READ-Simple vs READ-Complex subsets, and from-scratch vs pre-trained vs fine-tuned.
  - Surya-layout: per-class rows.
- L-000454 merge (r-1939 to r-1952): no new row shares method, dataset, split, metric and conditions with an existing row, so there is no disagreement to flag. Within one paper: RASM2018 Table I prints 54.4 for Tesseract 4.0 beta (Challenge 1) where Fig. 4 prints 54.5 (recorded in r-1940 conditions); 0.1 point, not flagged.

## Leads

- HANDOVER section 12 seeds for B3:
  - cBAD competition reports: cBAD 2017 is queued as L-000217.
  - ARU-Net: L-000146-3, accepted in L-000206.
  - dhSegment: accepted at priority 1 in L-000409 (proposal L-000185-2, arXiv 1804.10371).
- Done B3 leads:
  - `read_paper` (search and legacy): L-000020, L-000021, L-000025, L-000027, L-000028.
  - Card backlog: L-000146, L-000149, L-000150, L-000155, L-000158, L-000170, L-000173, L-000178, L-000179, L-000185, L-000186, L-000187.
  - Card backlog (primary sources for result-row slugs): L-000197 (Agapet), L-000198 (OpenITI MAKHZAN), L-000199 (RASM2018), L-000200 (TranscriboQuest 2025), L-000201 (VML-MOC), L-000202 (projection profile, Likforman-Sulem survey).
  - Curation: L-000206, L-000409.
- Open B3 leads before the L-000409 apply: 50. L-000180 (cBAD 2019 primary source) is `blocked`.
- Curated 2026-12-19 (L-000409, `leads/curated/L-000409.jsonl`): 13 B3 proposals.
  - Accepted: 12. Priority 1: 2 (dhSegment, READ-BAD download). Priority 2: 4. Priority 3: 6.
  - Dead: 1. L-000185-3 duplicates the open lead L-000309 (arXiv 1706.02337).
- Accepted mix in L-000409: 1 `chase_refs` (BADAM), 4 `download_dataset` (READ-BAD, BADAM, Muharaf, VML-AHTE), 2 `check_code` (Doc-UFCN, Surya), 5 `read_paper` (dhSegment, UTLS 2003.08632, DB 1911.08947, Start-Follow-Read, VML-HD). All are hop 1.
- Curated 2026-12-19 (L-000454, `leads/curated/L-000454.jsonl`): 10 B3 proposals, all from L-000197 to L-000202, all hop 1.
  - Accepted: 10. Priority 2: 2 (`chase_refs` on the Likforman-Sulem survey arXiv 0704.1267; VML-MOC download). Priority 3: 8 (downloads of Agapet, TranscriboQuest 2025, OpenITI MAKHZAN; `read_paper` Asi et al. 2015, RASM2019, Shapiro et al. 1993, Zahour et al. 2001, Cohen et al. 2014).
  - Dead: 0. `scripts/orchestrate.py apply --dry-run` gives accept 10, dead 0, skip 0.
  - Open lead L-000245 (`read_paper` of the same survey) is now covered by `paper/arxiv-0704.1267` (L-000202). The curator cannot edit the queue; the owner or orchestrator should close it as `dead` (duplicate of an existing card).
- Legacy leads staged in `legacy/leads/B3/`: 52 (47 `read_paper`, 5 `check_code`).
  - Only `legacy-B3-zottin-2025-fest` and `legacy-B3-sterzinger-2025-fewshot` are released (L-000027, L-000028).
  - Release the rest when the block opens: `python scripts/legacy.py release B3`.
  - The staged cBAD 2017 lead (`legacy-B3-diem-2017-cbad`) will duplicate L-000217 on release.
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11):
  - `legacy/docs/02_classical_methods/text_line_methods.md`
  - `legacy/docs/01_original_prompt/text_line_detection_2024_2025.md`
  - `legacy/library/topics/03_text_line_detection/surveys/recent-2024-2025.md`
  - `legacy/docs/01_original_prompt/comprehensive_literature_review.md`

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 59 | 37 | 15 | 7 | 0 |

| Lead | Status | Claims | agree | disagree | not in source | unreachable |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| L-000027 (FEST 2025 report) | done | 35 | 21 | 9 | 5 | 0 |
| L-000028 (Sterzinger et al. 2025, few-shot connectivity-aware) | done | 24 | 16 | 6 | 2 | 0 |

- Tallied from the "Legacy check" tables in `logs/scout/L-000027.md` and `logs/scout/L-000028.md` (L-000206). Qualified verdicts ("agree (in substance)", "disagree (a DOI exists)") count under their first word; "mechanism: agree; 'improved': not in source" counts as agree.
- Legacy agrees on 37 of 59 claims (63%).
- `params.covers` of L-000027 lists `method: HookFormer`, which produced no card: HookFormer is a glacier-front segmentation network (remote sensing, out of scope); the FEST paper card records its use by team CV-Group. Proposal L-000027-3 was marked dead.
- L-000409: no new B3 lead with `params.legacy` was finished since L-000206 (the card-backlog leads L-000170 to L-000187 carry no hints), so the tally is unchanged.
- L-000454: the leads finished since L-000409 (L-000197 to L-000202) carry no `params.legacy`; tally unchanged.

## Open questions

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`, 2 rows for B3):

- Recent Text Line Segmentation (2024–2025) (`legacy/library/topics/03_text_line_detection/surveys/recent-2024-2025.md`). The mini-survey has no card type, and its papers are covered by their own leads. The curator may read it as a hint for the block index.
- DIVA Tools (`legacy/library/topics/02_layout_analysis/tools/diva-tools.md`). There is no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed).

New in L-000454:

- **Disk full during this run (resolved, owner to check).** On 2026-12-19 the root file system reached 0 bytes free during this curate (not caused by this lead). A write to `cards/metrics/match-table-f-measure.md` was cut off; the card was rewritten from git HEAD plus this run's change once space returned, and all 61 B3 cards pass `check_cards.py`. The owner should find what fills the disk before the next lead.
- **MAKHZAN licence.** CC BY-NC-SA 4.0 (non-commercial). The accepted download lead (L-000198-1) relies on an owner acceptance recorded only as `ACCEPT_MAKHZAN=1` in E-B3-06. The dataset agent must find that approval on record or escalate (rule 7.5).
- **VML-MOC copies.** The E-B3-06 rows used the beratkurar.github.io zip (29,340,701 bytes), the release is Zenodo 3559101 (27,133,981 bytes). Whether the images differ, and whether they show main text, is open; the accepted lead L-000201-1 is to settle it.
- **VML-MOC paper, Fig. 4.** The caption swaps the colour codes given in the text of Sec. III.C (`dataset/vml-moc`).
- **Result rows r-1949, r-1950** say "learning-free" in `conditions`. The paper does not use that word; it describes no training step.
- **Provisional slugs from L-000199 and L-000201** with no card: `method/tesseract-3-04`, `method/tesseract-4-0-beta`, `method/abbyy-finereader-engine-11`, `method/google-cloud-vision-document-text-detection` (Google entered Challenge 3 only; its Challenge 1 score is "only for comparison" per the row's conditions), `method/kfcn`, `method/rdi-rasm2018`, `method/unnamed-cohen-2014-single-oriented-gaussian`. OCR engines are out of scope as recognisers (HANDOVER section 2); their layout stage is in scope, so cards stay optional.
- **RASM2018 example set.** The paper gives 15 example pages (Sec. III) but the KFCN entry trained on "the 10 pages of example set" (Sec. V.B) (`dataset/rasm-2018`).
- **Storage rows.** The new dataset cards (Agapet, OpenITI MAKHZAN, TranscriboQuest 2025, VML-MOC, RASM2018) give host-listed sizes, not measured local copies, so no `basis: measured` row was added to `resources/storage.csv`. Their accepted download leads will measure them.

New in L-000409:

- **Kurar Barakat et al. 2020** (`paper/arxiv-2101.07370` v1). The paper prints the same DR / RA / FM values (84.43 / 58.89 / 68.77) for two rows:
  - Mask R-CNN on VML-AHTE (Table 1): r-1652 to r-1654;
  - FCN+EM+Aug on VML-MOC (Table 2): r-1667 to r-1669.
  
  The rows match the PDF as printed (checked by the curator). One of the two may be a copy error in the paper. A later version or the ICPR paper may differ.
- **Provisional slugs from L-000409.** The scout wrote free-text method names in `results/inbox/L-000179.csv`. The curator replaced them with these slugs:
  - `method/unnamed-kurar-barakat-2020-fcn-em`
  - `method/unnamed-kurar-barakat-2020-fcn-em-aug`
  - `method/unnamed-kurar-barakat-2020-mask-rcnn-baseline`
  - `method/unnamed-kurar-barakat-2020-human-em-oracle` (an oracle using ground-truth blob lines, not a method)
  
  The conditions column still carries the original wording.
- **BADAM line count.** The paper gives three figures that do not agree:
  - 10,770 lines;
  - a mean of 30.3 lines per page, which over 400 pages gives 12,120;
  - our E-B3-05 parse: 14,370 baselines.
  
  (`dataset/badam`; Sec. 2.2 of `paper/arxiv-1907.04041`.)
- **AraMS-28k ground-truth baselines.** The E-B3-06 run notes say "GT baselines derived from polygons: 0 of 6995 lines (dataset has none)", which contradicts itself. The card used to read this as "no GT baselines"; that reading was removed. Whether the cBAD rows r-0401, r-0409, r-0418, r-0426 and r-0434 score against annotated or derived baselines needs a look at the files (`dataset/arams-28k`).
- **Doc-UFCN reported rows** (r-1681 to r-1740) use the generic `metric/precision`, `metric/recall`, `metric/f-measure` and `metric/pixel-iou`:
  - they are pixel-level scores for the text-line class, on the paper's own subsets (READ-Simple / READ-Complex taken from READ-BAD, Balsac, HORAE, DIVA-HisDB);
  - they are not comparable with cBAD F or with our reproduced rows.
- **`code/teklia-doc-ufcn` slug.** HANDOVER 6.1 defines code slugs for GitHub only. The repository is gitlab.teklia.com/dla/doc-ufcn. The literal owner-repo form would be `code/dla-doc-ufcn`. The proposal's slug was kept; owner to decide.
- **Licence mismatches** still open on accepted download leads:
  - BADAM: CC-BY-SA 2.0 in the paper, 4.0 on Zenodo;
  - Muharaf: CC BY-NC-SA 4.0 in the paper, 2.0 in the Zenodo metadata.
  
  The dataset agent must record both and escalate if unclear (rule 7.5).

Carried over from L-000206:

- Reported vs reproduced gaps over 1 point, different conditions: kraken BLLA on BADAM, reported cBAD F 0.944 (r-1400, Kiessling 2020, split unstated, model trained by the author) vs reproduced 0.7347 stock model (r-0202) and 0.8501 fine-tuned (r-0201) on the 80-page test. On cBAD 2019, reported 0.904 (r-1397, random 200 test pages) vs reproduced 0.9065 to 0.9181 (r-0203 to r-0206; stock model trained on most test pages). The paper does not give its training data or test pages, so the gap cannot be traced from the paper alone.
- DIVA-HisDB paper Table III: the "average" row for CSG863 (96.98 %) is not the mean of its four class values (96.90 %); the paper does not define the row (`metric/class-wise-pixel-accuracy`).
- DIVA-HisDB: whether the ICDAR2017 "private test" on the project page is exactly the 30 pages held back in the paper is not stated.
- DIVA-HisDB licence: the project page says non-commercial research use only, the 2026 Zenodo record says CC BY 4.0 (`dataset/diva-hisdb`). Owner decision before any redistribution.
- cBAD reference tool: it uses Manhattan distance between vertices, the paper Euclidean (`metric/cbad-f-value`). Effect on scores not measured.
- Kraken BLLA paper rows use free-text metrics "mean pixel accuracy" and "mean IU" (r-1416 to r-1418 and the matching OHG rows) with no metric card.
- Provisional method slug `method/gruening-2017-superpixel-line-detection` (r-1389 to r-1394) has no card; lead L-000146-3 should settle the slug.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | 2 (deepest accepted proposal; all L-000409 and L-000454 accepts are hop 1) |
| Papers carded | ≤ 150 | 23 paper cards tagged B3 (one is the B0 survey; three are Zenodo dataset records and one a JOHD data paper carded as primary sources). B3 `read_paper` leads: 33 open in the queue (L-000245 redundant) plus 6 accepted in L-000454. 15 % of the budget used or planned at most |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 19.94 GB measured in `resources/storage.csv`: cBAD 2017 4.19, cBAD 2019 4.67, BADAM 4.65, DIVA-HisDB 1.30, Muharaf 3.04, AraMS-28k 2.04, VML-AHTE 0.05 (row added in L-000409). U-DIADS-TL (0.04 GB, row added in L-000409) is measured but not downloaded. VML-MOC, RASM 2018, Agapet, TranscriboQuest 2025 and OpenITI MAKHZAN were used by E-B3-06/07 but have no size row |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | Not tallied. E-B3-02 to E-B3-07 and E-B7-04 ran on the DGX (about 210 run folders), and GPU time is recorded in different fields or not at all, so no total can be summed reliably. Known items: E-B3-05 Muharaf fine-tune 4.10 GPU-h; E-B3-06 2.15 GPU-h plus about 0.52 GPU-h for its 2026-12-17 additions. The owner should confirm the block total |
