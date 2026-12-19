# B3 Text lines and baselines — index

**Status:** in progress ahead of schedule (12 paper cards, 31 cards, 4 verified; experiments E-B3-01 to E-B3-07 done) · **Scheduled:** Phase 2 (Apr-Jun 2027) · **Maintained by:** curator · **Last curated:** 2026-12-19 (L-000206)

## Scope

- Covers: Line/baseline segmentation, historical pages, coupling to HTR
- Datasets to start from: cBAD / READ-BAD, DIVA-HisDB
- Metrics: Baseline P/R/F, pixel IoU
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

From `python3 scripts/check_cards.py --block B3` on 2026-12-19 (L-000206): 31 cards, all pass.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 12 | 12 | 0 | 0 | 0 |
| dataset | 5 | 4 | 1 | 0 | 0 |
| method | 6 | 6 | 0 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 8 | 5 | 3 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- paper: `paper/arxiv-1505.04597` (scope unsure), `paper/arxiv-1705.03311`, `paper/arxiv-1712.01656`, `paper/arxiv-2508.19162`, `paper/arxiv-2509.12965`, `paper/arxiv-2606.04166`, `paper/arxiv-2608.26921`, `paper/arxiv-2611.24726`, `paper/doi-10-1007-s10032-025-00526-w`, `paper/doi-10-1109-icfhr-2016-0093`, `paper/doi-10-1109-icfhr2020-2020-00064`, `paper/doi-10-1145-3355610` (B0 survey, also tagged B3)
- dataset: `dataset/arams-28k`, `dataset/diva-hisdb` (verified), `dataset/handwritten-document-dataset-splits`, `dataset/orli-composite-corpus`, `dataset/u-diads-tl`
- method: `method/connectivity-aware-unetpp`, `method/constrained-line-finding`, `method/kraken-blla`, `method/n-light-n-cae`, `method/orli`, `method/unet-resnet34-smp`
- metric: `metric/cbad-f-value` (verified), `metric/class-wise-pixel-accuracy`, `metric/diva-layout-mean-iu`, `metric/line-f-measure` (verified), `metric/line-iou` (verified), `metric/line-matched-cer`, `metric/match-table-f-measure` (B0 and B3), `metric/matched-line-coverage`
- code: none yet. `check_code` leads for kraken, Orli, the Transkribus baseline evaluator, the DIVA evaluator, few-shot-tl-seg, the LTU study code and segmentation_models_pytorch were accepted in L-000206.
- Many result rows still use slugs without a card: datasets `dataset/read-bad`, `dataset/cbad-2019`, `dataset/badam`, `dataset/muharaf`, `dataset/ohg`, `dataset/bozen` and others; methods `method/aru-net`, `method/doc-ufcn`, `method/surya`, `method/pp-ocrv5-det`, `method/hi-sam` and others. Card-backlog leads L-000170 to L-000202 cover part of this.

Verification so far (L-000206, first B3 run): 5 cards checked. Verified: `metric/cbad-f-value`, `dataset/diva-hisdb`, `metric/line-iou`, `metric/line-f-measure`. Fixed and left `found`: `metric/class-wise-pixel-accuracy` (its "mean over the four classes" claim is not in the source; see Open questions). Details in `logs/curator/L-000206.md`.

No duplicate cards found (L-000206). `metric/line-f-measure` (FEST: one-to-one MatchScore ≥ 0.75, no weights) and `metric/match-table-f-measure` (ICDAR 2003/2007 page segmentation: weighted one2one/one2many/many2one counts) share the MatchScore but are different protocols; they stay separate and link each other.

## Coverage (datasets × methods)

From `results/results.csv` on 2026-12-19 after the L-000206 merge (r-0001 to r-1433). Rows counted: those whose card is a B3 card or whose metric is a B3 metric (cBAD P/R/F, line IU, pixel IU, DR/RA/FM, DIVA mean IU, class-wise pixel accuracy, matched-line coverage, line-matched CER). "(no card)" means the slug in the row has no card yet.

| Dataset | Method | Reported rows | Reproduced rows | Row ids |
| --- | --- | ---: | ---: | --- |
| dataset/agapet (no card) | method/doc-ufcn (no card) | 0 | 1 | r-0545 |
| dataset/agapet (no card) | method/kraken-blla | 0 | 1 | r-0543 |
| dataset/agapet (no card) | method/pp-ocrv5-det (no card) | 0 | 1 | r-0546 |
| dataset/agapet (no card) | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0547 |
| dataset/agapet (no card) | method/surya (no card) | 0 | 1 | r-0544 |
| dataset/arams-28k | method/connectivity-aware-unetpp | 0 | 6 | r-0448 to r-0453 |
| dataset/arams-28k | method/doc-ufcn (no card) | 0 | 3 | r-0401 to r-0403 |
| dataset/arams-28k | method/kraken-blla | 0 | 9 | r-0409 to r-0411, r-0442 to r-0447 |
| dataset/arams-28k | method/pp-ocrv5-det (no card) | 0 | 3 | r-0418 to r-0420 |
| dataset/arams-28k | method/pp-ocrv5-det-quad (no card) | 0 | 3 | r-0426 to r-0428 |
| dataset/arams-28k | method/surya (no card) | 0 | 3 | r-0434 to r-0436 |
| dataset/arams-28k | method/unet-resnet34-smp | 0 | 6 | r-0454 to r-0459 |
| dataset/badam (no card) | method/connectivity-aware-unetpp | 0 | 3 | r-0463 to r-0465 |
| dataset/badam (no card) | method/doc-ufcn (no card) | 0 | 1 | r-0404 |
| dataset/badam (no card) | method/kraken-blla | 3 | 6 | r-0201 to r-0202, r-0412, r-0460 to r-0462, r-1398 to r-1400 |
| dataset/badam (no card) | method/pp-ocrv5-det (no card) | 0 | 1 | r-0421 |
| dataset/badam (no card) | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0429 |
| dataset/badam (no card) | method/surya (no card) | 0 | 1 | r-0437 |
| dataset/badam (no card) | method/unet-resnet34-smp | 0 | 3 | r-0466 to r-0468 |
| dataset/bentham-r0 (no card) | method/hi-sam (no card) | 1 | 0 | r-0075 |
| dataset/bozen (no card) | method/kraken-blla | 9 | 0 | r-1407 to r-1412, r-1416 to r-1418 |
| dataset/cbad (no card) | method/aru-net (no card) | 1 | 0 | r-0921 |
| dataset/cbad-2019 (no card) | method/curt (no card) | 1 | 0 | r-0139 |
| dataset/cbad-2019 (no card) | method/docextractor (no card) | 1 | 0 | r-0138 |
| dataset/cbad-2019 (no card) | method/jia-2021-baseline-primitives (no card) | 1 | 0 | r-0136 |
| dataset/cbad-2019 (no card) | method/kraken-blla | 3 | 4 | r-0203 to r-0206, r-1395 to r-1397 |
| dataset/cbad-2019 (no card) | method/orli | 3 | 2 | r-0084 to r-0086, r-0788 to r-0789 |
| dataset/cbad-2019 (no card) | method/planet-cbad-2019 (no card) | 1 | 0 | r-0137 |
| dataset/diva-hisdb | method/alberti-2019-labeling-cutting-grouping (no card) | 1 | 0 | r-0141 |
| dataset/diva-hisdb | method/aru-net (no card) | 1 | 0 | r-0140 |
| dataset/diva-hisdb | method/connectivity-aware-unetpp | 4 | 0 | r-0175 to r-0178 |
| dataset/diva-hisdb | method/dhsegment (no card) | 1 | 0 | r-0926 |
| dataset/diva-hisdb | method/islam-2023-mask-rcnn-lines (no card) | 1 | 0 | r-0143 |
| dataset/diva-hisdb | method/kraken-blla | 0 | 55 | r-0207 to r-0210, r-0327 to r-0377 |
| dataset/diva-hisdb | method/n-light-n-cae | 15 | 0 | r-1419 to r-1433 |
| dataset/diva-hisdb | method/nguyen-2022-seam-carving (no card) | 1 | 0 | r-0142 |
| dataset/diva-hisdb | method/unet-resnet34-smp | 0 | 15 | r-0378 to r-0392 |
| dataset/diva-hisdb | method/unnamed-alberti-2017-lda-initialized-dnn (no card) | 1 | 0 | r-0927 |
| dataset/diva-hisdb | method/unnamed-chen-2016-superpixel-autoencoder (no card) | 1 | 0 | r-0924 |
| dataset/fcr (no card) | method/orli | 2 | 0 | r-0089 to r-0090 |
| dataset/icdar2007-handwriting-segmentation (no card) | method/unnamed-saabni-2011-seam-carving (no card) | 1 | 0 | r-0916 |
| dataset/icdar2007-handwriting-segmentation (no card) | method/unnamed-shafait-2008-background-variability (no card) | 1 | 0 | r-0919 |
| dataset/muharaf (no card) | method/connectivity-aware-unetpp | 0 | 3 | r-0472 to r-0474 |
| dataset/muharaf (no card) | method/doc-ufcn (no card) | 0 | 1 | r-0405 |
| dataset/muharaf (no card) | method/kraken-blla | 0 | 9 | r-0211 to r-0214, r-0413 to r-0414, r-0469 to r-0471 |
| dataset/muharaf (no card) | method/pp-ocrv5-det (no card) | 0 | 1 | r-0422 |
| dataset/muharaf (no card) | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0430 |
| dataset/muharaf (no card) | method/surya (no card) | 0 | 1 | r-0438 |
| dataset/muharaf (no card) | method/unet-resnet34-smp | 0 | 3 | r-0475 to r-0477 |
| dataset/norhand-v3 (no card) | method/hi-sam (no card) | 1 | 0 | r-0076 |
| dataset/norhand-v3 (no card) | method/yolov8 (no card) | 2 | 0 | r-0072, r-0081 |
| dataset/nuremberg-letterbooks (no card) | method/hi-sam (no card) | 1 | 0 | r-0074 |
| dataset/ohg (no card) | method/kraken-blla | 9 | 0 | r-1401 to r-1406, r-1413 to r-1415 |
| dataset/ohg (no card) | method/orli | 2 | 0 | r-0087 to r-0088 |
| dataset/openiti-makhzan (no card) | method/doc-ufcn (no card) | 0 | 1 | r-0577 |
| dataset/openiti-makhzan (no card) | method/kraken-blla | 0 | 1 | r-0575 |
| dataset/openiti-makhzan (no card) | method/pp-ocrv5-det (no card) | 0 | 1 | r-0578 |
| dataset/openiti-makhzan (no card) | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0579 |
| dataset/openiti-makhzan (no card) | method/surya (no card) | 0 | 1 | r-0576 |
| dataset/orli-composite-corpus | method/orli | 1 | 0 | r-0095 |
| dataset/parzival (no card) | method/unnamed-fischer-2014-text-line-extraction (no card) | 1 | 0 | r-0914 |
| dataset/rasm-2018 (no card) | method/doc-ufcn (no card) | 0 | 1 | r-0406 |
| dataset/rasm-2018 (no card) | method/kraken-blla | 0 | 1 | r-0415 |
| dataset/rasm-2018 (no card) | method/pp-ocrv5-det (no card) | 0 | 1 | r-0423 |
| dataset/rasm-2018 (no card) | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0431 |
| dataset/rasm-2018 (no card) | method/surya (no card) | 0 | 1 | r-0439 |
| dataset/read-2016 (no card) | method/yolov8 (no card) | 1 | 0 | r-0073 |
| dataset/read-abp (no card) | method/orli | 4 | 0 | r-0091 to r-0094 |
| dataset/read-bad (no card) | method/aru-net (no card) | 2 | 0 | r-0132 to r-0133 |
| dataset/read-bad (no card) | method/docstrum (no card) | 0 | 3 | r-0780, r-0783, r-0786 |
| dataset/read-bad (no card) | method/gruening-2017-superpixel-line-detection (no card) | 6 | 0 | r-1389 to r-1394 |
| dataset/read-bad (no card) | method/jia-2021-baseline-primitives (no card) | 2 | 0 | r-0134 to r-0135 |
| dataset/read-bad (no card) | method/kraken-blla | 0 | 2 | r-0197 to r-0198 |
| dataset/read-bad (no card) | method/projection-profile (no card) | 0 | 3 | r-0779, r-0782, r-0785 |
| dataset/read-bad (no card) | method/rlsa (no card) | 0 | 3 | r-0781, r-0784, r-0787 |
| dataset/riksarkivet-bergskollegium-relationer-och-skrivelser (no card) | method/yolov8 (no card) | 3 | 0 | r-0077 to r-0078, r-0082 |
| dataset/riksarkivet-goteborgs-poliskammare-fore-1900 (no card) | method/yolov8 (no card) | 3 | 0 | r-0079 to r-0080, r-0083 |
| dataset/saint-gall (no card) | method/unnamed-garz-2012-interest-point-clustering (no card) | 1 | 0 | r-0915 |
| dataset/transcriboquest-2025 (no card) | method/doc-ufcn (no card) | 0 | 1 | r-0550 |
| dataset/transcriboquest-2025 (no card) | method/kraken-blla | 0 | 1 | r-0548 |
| dataset/transcriboquest-2025 (no card) | method/pp-ocrv5-det (no card) | 0 | 1 | r-0551 |
| dataset/transcriboquest-2025 (no card) | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0552 |
| dataset/transcriboquest-2025 (no card) | method/surya (no card) | 0 | 1 | r-0549 |
| dataset/u-diads-tl | method/connectivity-aware-unetpp | 7 | 0 | r-0168 to r-0174 |
| dataset/u-diads-tl | method/fest2025-cv-group (no card) | 3 | 0 | r-0162 to r-0164 |
| dataset/u-diads-tl | method/fest2025-gpi (no card) | 3 | 0 | r-0165 to r-0167 |
| dataset/u-diads-tl | method/fest2025-pero (no card) | 3 | 0 | r-0156 to r-0158 |
| dataset/u-diads-tl | method/fest2025-srcb (no card) | 3 | 0 | r-0159 to r-0161 |
| dataset/vml-ahte (no card) | method/connectivity-aware-unetpp | 0 | 3 | r-0481 to r-0483 |
| dataset/vml-ahte (no card) | method/doc-ufcn (no card) | 0 | 1 | r-0407 |
| dataset/vml-ahte (no card) | method/kraken-blla | 0 | 4 | r-0416, r-0478 to r-0480 |
| dataset/vml-ahte (no card) | method/pp-ocrv5-det (no card) | 0 | 1 | r-0424 |
| dataset/vml-ahte (no card) | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0432 |
| dataset/vml-ahte (no card) | method/surya (no card) | 0 | 1 | r-0440 |
| dataset/vml-ahte (no card) | method/unet-resnet34-smp | 0 | 3 | r-0484 to r-0486 |
| dataset/vml-moc (no card) | method/doc-ufcn (no card) | 0 | 1 | r-0408 |
| dataset/vml-moc (no card) | method/kraken-blla | 0 | 1 | r-0417 |
| dataset/vml-moc (no card) | method/pp-ocrv5-det (no card) | 0 | 1 | r-0425 |
| dataset/vml-moc (no card) | method/pp-ocrv5-det-quad (no card) | 0 | 1 | r-0433 |
| dataset/vml-moc (no card) | method/surya (no card) | 0 | 1 | r-0441 |

- Not in the table: 11 secondary rows from the B0 survey `paper/doi-10-1145-3355610` (Table 4) on non-line datasets (PRImA, UW-I, UW-III, USPS, MADCAT, MAURDOR, IMPACT): r-0913, r-0917, r-0918, r-0920, r-0922, r-0923, r-0925, r-0928 to r-0931. They are listed in the B0 index.
- Pairs with both reported and reproduced rows: kraken BLLA on cBAD 2019 and BADAM; Orli on cBAD 2019. Conditions differ in each pair (see Open questions); E-B3-03 reports Orli as reproduced on cBAD 2019 under the paper's protocol.
- Reported vs reported, same method, dataset and metric (L-000206 check of the new rows): kraken BLLA OHG 0.975 vs 0.914 and Bozen 0.977 vs 0.942 (cBAD F) are a baseline-only model and a combined region-and-baseline model (paper Table I, footnote 4), so different conditions, not a disagreement. No reported pair under the same conditions differs by more than 1 point.

## Leads

- Seed leads in HANDOVER section 12 for B3 (cBAD competition reports, dhSegment, ARU-Net): the cBAD 2017 report (L-000146-2) and ARU-Net (L-000146-3) were accepted at priority 1 in L-000206; dhSegment has no lead yet.
- Done B3 leads: L-000020, L-000021, L-000025, L-000027, L-000028 (read_paper, search and legacy); L-000146, L-000149, L-000150, L-000155, L-000158 (card backlog).
- Open before the L-000206 apply: 14 card-backlog `read_paper` leads (L-000170, L-000173, L-000178 to L-000180, L-000185 to L-000187, L-000197 to L-000202).
- Curated 2026-12-19 (L-000206, `leads/curated/L-000206.jsonl`): 50 B3 proposals; 44 accepted (7 at priority 1, 25 at 2, 12 at 3), 6 dead (2 duplicates of accepted L-000027-2, 2 duplicates of existing paper cards, 2 out of scope).
- Accepted lead mix: 4 `chase_refs` (Rabaev & Litvak 2025 review, FEST 2025, DIVA-HisDB, AraMS-28k), 7 `check_code`, 5 `download_dataset`, 28 `read_paper`. All hop ≤ 2.
- Legacy leads staged in `legacy/leads/B3/`: 52 (47 `read_paper`, 5 `check_code`); only `legacy-B3-zottin-2025-fest` and `legacy-B3-sterzinger-2025-fewshot` are released (L-000027, L-000028). Release the rest when the block opens: `python scripts/legacy.py release B3`. The staged cBAD 2017 lead (`legacy-B3-diem-2017-cbad`) will duplicate L-000146-2 on release.
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/02_classical_methods/text_line_methods.md`, `legacy/docs/01_original_prompt/text_line_detection_2024_2025.md`, `legacy/library/topics/03_text_line_detection/surveys/recent-2024-2025.md`, `legacy/docs/01_original_prompt/comprehensive_literature_review.md`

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

## Open questions

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- Recent Text Line Segmentation (2024–2025) (`legacy/library/topics/03_text_line_detection/surveys/recent-2024-2025.md`): mini-survey has no card type; its papers are covered by their own leads. Curator may read it as a hint for the block index
- DIVA Tools (`legacy/library/topics/02_layout_analysis/tools/diva-tools.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

Results and cards:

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
| Citation depth | hop ≤ 3 | 2 (deepest accepted proposal) |
| Papers carded | ≤ 150 | 12 paper cards tagged B3 (one is the B0 survey); 28 more `read_paper` leads accepted in L-000206 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 19.89 GB measured in `resources/storage.csv` (cBAD 2017 4.19, cBAD 2019 4.67, BADAM 4.65, DIVA-HisDB 1.30, Muharaf 3.04, AraMS-28k 2.04); VML-AHTE, VML-MOC, RASM 2018, Agapet, TranscriboQuest 2025 and OpenITI MAKHZAN were used by E-B3-06/07 but have no size row |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | Not tallied. E-B3-02 to E-B3-07 and E-B7-04 ran on the DGX (about 210 run folders); GPU time is recorded in different fields or not at all, so no total can be summed reliably. E-B3-06 notes give 2.15 GPU-h and about 0.52 GPU-h for its 2026-12-17 additions. The owner should confirm the block total |
