# B7 Domain layouts — index

**Status:** not opened by the owner (scheduled for Phase 3, Jul-Sep 2027). Cards, runs and proposals already exist from cross-block work. **Maintained by:** curator. **Last curate:** L-000416, 2026-12-19 (previous: L-000210).

## Scope

- Covers: engineering drawings; handwritten and historical pages.
- Datasets to start from: public drawing and historical-page datasets.
- Metrics: per-class AP, task F1.
- Source: HANDOVER.md section 3. Out-of-scope topics are in section 2.
- **Engineering drawings: 0 cards and 0 result rows so far.** All B7 material is historical, handwritten, newspaper or table pages.

## Cards

40 cards list B7 in `blocks`: 10 are mainly B7 (B7 listed first), and 30 are shared with B1, B3, B4 or B5.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 12 | 12 | 0 | 0 | 0 |
| dataset | 13 | 5 | 8 | 0 | 0 |
| method | 9 | 6 | 3 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 6 | 3 | 3 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |
| **total** | **40** | **26** | **14** | **0** | **0** |

Verified by L-000416: `dataset/badam`, `dataset/arams-28k`, `dataset/glosat`, `dataset/ocr-d-layout-gt-dta`, `method/unet-resnet34-smp`. `dataset/muharaf` was already verified (by curator L-000409, B3; it was not in the L-000210 list).

- **paper:**
  - `paper/arxiv-1505.04597` (U-Net)
  - `paper/arxiv-1712.01656` (DIVA layout evaluator)
  - `paper/arxiv-2101.07370` (text-line extraction with FCN, VML-AHTE)
  - `paper/arxiv-2406.09630` (Muharaf)
  - `paper/arxiv-2503.16664` (TextBite)
  - `paper/arxiv-2506.20326` (From Codicology to Code)
  - `paper/arxiv-2607.00596` (Armenian newspapers reading order)
  - `paper/arxiv-2607.15082` (Tiramisu / Finlam La Liberté)
  - `paper/arxiv-2608.26921` (AraMS-28k)
  - `paper/arxiv-2610.17448` (TableVision)
  - `paper/doi-10-1145-3476887-3476890` (GloSAT)
  - `paper/doi-10-5281-zenodo-19348674` (OCR-D-LAYOUT-GT-DTA datasheet; see Open questions 12)
- **dataset:**
  - `dataset/arams-28k` (verified)
  - `dataset/badam` (verified)
  - `dataset/diva-hisdb` (verified)
  - `dataset/finlam-la-liberte` (verified)
  - `dataset/glosat` (verified)
  - `dataset/horae-lsv2`
  - `dataset/hyepress-ro`
  - `dataset/muharaf` (verified)
  - `dataset/ocr-d-layout-gt-dta` (verified)
  - `dataset/tablevision-reader-benchmark`
  - `dataset/textbite` (verified)
  - `dataset/vml-ahte`
  - `dataset/yolo-historical`
- **method:**
  - `method/finlam-bottom-up-pipeline` (verified)
  - `method/n-light-n-cae`
  - `method/sd-generative-llm`
  - `method/tablevision`
  - `method/textbite-gnn`
  - `method/textbite-transformer`
  - `method/tiramisu` (verified)
  - `method/unet-resnet34-smp` (verified)
  - `method/yolo-gen`
- **metric:**
  - `metric/article-separation-f1` (verified)
  - `metric/class-wise-pixel-accuracy`
  - `metric/count-jaccard-index` (verified)
  - `metric/diva-layout-mean-iu`
  - `metric/pixel-rand-index`
  - `metric/reading-order-bleu` (verified)
- **concept, code:** none.

## Coverage (datasets × methods)

These are the rows of `results/results.csv` (up to r-1938) on B7 datasets: the 13 dataset cards above plus 3 slugs that have no card yet (marked *). There are 463 rows: 162 reported and 301 reproduced. Shared datasets (OCR-D-LAYOUT-GT-DTA, BADAM, Muharaf, VML-AHTE, GloSAT, TextBite, AraMS-28k) are counted with all their rows, including those made for B1, B3, B4 or B5.

| Dataset | Method | Reported | Reproduced |
| --- | --- | ---: | ---: |
| arams-28k | column-aware-order | 0 | 2 |
| arams-28k | connectivity-aware-unetpp | 0 | 6 |
| arams-28k | doc-ufcn | 0 | 3 |
| arams-28k | e-b3-07-line-configs | 0 | 1 |
| arams-28k | kraken-blla | 0 | 9 |
| arams-28k | layoutreader | 0 | 4 |
| arams-28k | pp-ocrv5-det | 0 | 3 |
| arams-28k | pp-ocrv5-det-quad | 0 | 3 |
| arams-28k | surya | 0 | 3 |
| arams-28k | top-to-bottom-order | 0 | 2 |
| arams-28k | unet-resnet34-smp | 0 | 6 |
| arams-28k | xy-cut | 0 | 2 |
| badam | connectivity-aware-unetpp | 0 | 3 |
| badam | doc-ufcn | 0 | 1 |
| badam | e-b3-07-line-configs | 0 | 1 |
| badam | kiessling-2019-baseline-unet | 3 | 0 |
| badam | kraken-blla | 3 | 6 |
| badam | pp-ocrv5-det | 0 | 1 |
| badam | pp-ocrv5-det-quad | 0 | 1 |
| badam | surya | 0 | 1 |
| badam | unet-resnet34-smp | 0 | 3 |
| catmus-medieval-segmentation* | co-detr | 1 | 0 |
| catmus-medieval-segmentation* | grounding-dino | 1 | 0 |
| catmus-medieval-segmentation* | yolo11 | 1 | 0 |
| catmus-medieval-segmentation* | yolo11-obb | 1 | 0 |
| diva-hisdb | alberti-2019-labeling-cutting-grouping | 1 | 0 |
| diva-hisdb | aru-net | 1 | 0 |
| diva-hisdb | connectivity-aware-unetpp | 4 | 0 |
| diva-hisdb | dhsegment | 1 | 0 |
| diva-hisdb | doc-ufcn | 12 | 0 |
| diva-hisdb | e-b7-04-line-configs | 0 | 3 |
| diva-hisdb | e-b7-04-region-configs | 0 | 3 |
| diva-hisdb | islam-2023-mask-rcnn-lines | 1 | 0 |
| diva-hisdb | kraken-blla | 0 | 55 |
| diva-hisdb | n-light-n-cae | 15 | 0 |
| diva-hisdb | nguyen-2022-seam-carving | 1 | 0 |
| diva-hisdb | unet-resnet34-smp | 0 | 18 |
| diva-hisdb | unnamed-alberti-2017-lda-initialized-dnn | 1 | 0 |
| diva-hisdb | unnamed-chen-2016-superpixel-autoencoder | 1 | 0 |
| diva-hisdb | unnamed-kurar-barakat-2020-fcn-em | 6 | 0 |
| e-ndp* | co-detr | 1 | 0 |
| e-ndp* | grounding-dino | 1 | 0 |
| e-ndp* | yolo11 | 1 | 0 |
| e-ndp* | yolo11-obb | 1 | 0 |
| finlam-la-liberte | finlam-bottom-up-pipeline | 6 | 0 |
| finlam-la-liberte | tiramisu | 6 | 0 |
| glosat | cascadetabnet | 4 | 0 |
| glosat | glosat-dbscan-postprocessing | 17 | 0 |
| glosat | table-transformer | 0 | 36 |
| horae* | co-detr | 1 | 0 |
| horae* | doc-ufcn | 12 | 0 |
| horae* | grounding-dino | 1 | 0 |
| horae* | yolo11 | 1 | 0 |
| horae* | yolo11-obb | 1 | 0 |
| horae-lsv2 | aryn-deformable-detr | 0 | 2 |
| horae-lsv2 | doclayout-yolo | 0 | 18 |
| horae-lsv2 | docling-heron | 0 | 2 |
| horae-lsv2 | paddleocr-vl | 0 | 2 |
| horae-lsv2 | paddleocr-vl-1-5 | 0 | 2 |
| hyepress-ro | doclayout-yolo | 1 | 0 |
| hyepress-ro | eclair | 1 | 0 |
| hyepress-ro | global-topological-sort | 1 | 0 |
| hyepress-ro | sd-generative-llm | 7 | 0 |
| hyepress-ro | sd-lts | 1 | 0 |
| hyepress-ro | whitespace-detection-lts | 1 | 0 |
| muharaf | connectivity-aware-unetpp | 0 | 3 |
| muharaf | doc-ufcn | 0 | 1 |
| muharaf | e-b3-07-line-configs | 0 | 1 |
| muharaf | kraken-blla | 0 | 9 |
| muharaf | pp-ocrv5-det | 0 | 1 |
| muharaf | pp-ocrv5-det-quad | 0 | 1 |
| muharaf | start-follow-read | 8 | 0 |
| muharaf | surya | 0 | 1 |
| muharaf | unet-resnet34-smp | 0 | 3 |
| ocr-d-layout-gt-dta | column-aware-order | 0 | 4 |
| ocr-d-layout-gt-dta | layoutreader | 0 | 4 |
| ocr-d-layout-gt-dta | paddleocr-vl | 0 | 2 |
| ocr-d-layout-gt-dta | top-to-bottom-order | 0 | 4 |
| ocr-d-layout-gt-dta | xy-cut | 0 | 2 |
| tablevision-reader-benchmark | amazon-textract | 2 | 0 |
| tablevision-reader-benchmark | doctr | 2 | 0 |
| tablevision-reader-benchmark | tablevision | 6 | 0 |
| textbite | aryn-deformable-detr | 0 | 4 |
| textbite | column-aware-order | 0 | 4 |
| textbite | doclayout-yolo | 0 | 20 |
| textbite | docling-heron | 0 | 4 |
| textbite | layoutreader | 0 | 4 |
| textbite | paddleocr-vl | 0 | 4 |
| textbite | paddleocr-vl-1-5 | 0 | 4 |
| textbite | textbite-gnn | 1 | 0 |
| textbite | textbite-transformer | 6 | 0 |
| textbite | top-to-bottom-order | 0 | 2 |
| textbite | xy-cut | 0 | 2 |
| textbite | yolov11 | 3 | 0 |
| vml-ahte | connectivity-aware-unetpp | 0 | 3 |
| vml-ahte | doc-ufcn | 0 | 1 |
| vml-ahte | e-b3-07-line-configs | 0 | 1 |
| vml-ahte | kraken-blla | 0 | 4 |
| vml-ahte | pp-ocrv5-det | 0 | 1 |
| vml-ahte | pp-ocrv5-det-quad | 0 | 1 |
| vml-ahte | surya | 0 | 1 |
| vml-ahte | unet-resnet34-smp | 0 | 3 |
| vml-ahte | unnamed-kurar-barakat-2020-fcn-em | 5 | 0 |
| vml-ahte | unnamed-kurar-barakat-2020-human-em-oracle | 5 | 0 |
| vml-ahte | unnamed-kurar-barakat-2020-mask-rcnn-baseline | 5 | 0 |

- New in this run: r-1935 to r-1938, DocLayout-YOLO with the DocStructBench checkpoint, zero-shot, mapped view, on HORAE-LSv2 (coco-map 7.53, coco-ap50 11.76, pct) and on TextBite test (coco-map 10.57, coco-ap50 18.41, pct). They sit next to the DocLayNet-checkpoint rows of the same runs pack (E-B7-03); conditions differ, so they are not a disagreement.
- **No reported/reproduced pair exists on the same dataset, split and conditions yet.** The reproduced rows on HORAE-LSv2 and TextBite use our own splits and class mappings (E-B7-03). The reported HORAE rows (r-0104 to r-0107) are on the HORAE v1 set with the paper author's own split.
- **Disagreement check:** none over 1 point between sources. I grouped the 162 reported rows by (method, dataset, split, metric, unit); no group has two different sources.

## Leads

- Curated in L-000416: 2 proposals, both accepted at p3 (`leads/curated/L-000416.jsonl`):
  - L-000168-2: `read_paper` for the HORAE_Minit record (Zenodo 17279364, cc-by-4.0, 4.93 GB), the successor of HORAE-LSv2;
  - L-000168-1: `download_dataset` `dataset/horae-lsv2` (1.53 GB, annotations cc-by-4.0, images under each holding library's terms: needs owner approval, rule 7.5).
- Curated in L-000210: 23 proposals, all accepted; they are now queue leads L-000325 to L-000347, all open.
- Done: L-000022 (arXiv 2506.20326), L-000023 (arXiv 2607.15082), L-000161 (DIVA evaluator), L-000168 (HORAE-LSv2 card), L-000210 (curate).
- Legacy leads staged in `legacy/leads/B7/`: 18, not released (`legacy/released.json` has B0 and 3 individual files only). Several overlap leads that now exist:
  - horae-lsv2: card done (L-000168); HORAE v1 paper L-000327
  - catmus-medieval: L-000341
  - hjdataset: B1 L-000015-6
  - muharaf: card exists
  - u-diads-bib: L-000027-4, the SAM competition

  On release, these should be deduplicated or folded in as hints.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

No B7 lead has had `params.legacy`. The logs of L-000022, L-000023, L-000161 and L-000168 have no Legacy check table.

## Open questions

1. **Within-paper conflict, more than 1 point (r-0101):** arXiv 2506.20326 gives two values for YOLOv11x-AABB on CATMuS mAP@.50:.95. Table 8 (p. 9) prints 0.425; Sec. 4.2 (p. 8) and Sec. 5 (p. 11) say 0.360. The row keeps the table value. The paper does not explain the difference.
2. **HORAE overall vs per-class (arXiv 2506.20326, Tables 11-12):** the overall values differ from the per-class means by 0.02-0.03 for three models. This is the scout's arithmetic, not checked by a second agent.
3. **Missing metric cards:**
   - `metric/map-50` is referenced 23 times in cards and rows.
   - `metric/obb-map` (oriented-box mAP, r-0098, r-0102, r-0106) has no card. Its IoU definition is not given in the source paper.
   - `newspaper-eval` scores mAP with torchmetrics and the faster_coco_eval backend, using maxDets [1, 10, max zones per page] (scout L-000023, code reading). This is not pycocotools, so Finlam mAP rows are not directly comparable with `metric/coco-map` rows from pycocotools.
4. **Datasets with rows but no card:** `dataset/e-ndp`, `dataset/catmus-medieval-segmentation`, `dataset/horae` (4 reported rows each). Download leads L-000341 (CATMuS) and L-000342 (e-NDP) and the HORAE v1 paper lead L-000327 are open; there is no read_paper lead for e-NDP or CATMuS. (BADAM, Muharaf, VML-AHTE and HORAE-LSv2 now have cards.)
5. **Finlam La Liberté class names:** three lists disagree and no mapping is documented (`dataset/finlam-la-liberte`, Known issues):
   - the paper (FREEAD, SECTION-SUBTITLE, SECTION-ILLUSTRATEDTEXT);
   - the released `zone_classes` (ANNOUNCEMENT, TABLECONTENT, ASIDE);
   - `configs/finlam.yaml` (follows the paper).
6. **Finlam split of the reported rows:** Sec. 6.1 names the official split, but Tables 1-3 do not say whether they score val or test. Rows r-0108 to r-0119 keep `split: unstated`.
7. **Count Jaccard edge case:** in `newspaper-eval` at 3016ea1, a page whose prediction has zero articles returns None and is left out of the mean instead of scoring 0. This comes from reading the code (`metric/count-jaccard-index`); it has not been run.
8. **Licences to settle before download or use in `probe/`:**
   - `yolo-historical` is tagged MIT, while its e-NDP and CATMuS sources are CC BY 4.0.
   - HORAE has no LICENSE file at its repository root; HORAE-LSv2 images keep each holding library's licence (L-000168-1 needs your approval).
   - Finlam La Liberté is MIT per the HF card, with no statement on the scanned images.
   - BADAM: the paper says CC-BY-SA 2.0, the Zenodo record says CC-BY-SA 4.0 (`dataset/badam`).
   - GloSAT: the paper says BSD, LICENSE and Zenodo say BSD-3-Clause with an attribution clause, the README badge says CC BY 4.0 (`dataset/glosat`).
9. **Engineering drawings:** no paper, dataset or lead yet. Experiment E-B7-02 stays `proposed` with "dataset found and licence checked" as its dependency.
10. **HORAE-LSv2 record inconsistencies** (scout L-000168, `dataset/horae-lsv2`): 557 images and 335 sources (README line 5) vs 555 and 334 (README lines 11-12 and the record description); year 2024 (record description, BibTeX key) vs 2025 (README, publication date). No paper describes v2 (README: "submitted").
11. **BADAM line count:** the paper states 10,770 lines; our E-B3-05 parse counts 14,370 baselines over 400 pages. Cause unknown (`dataset/badam`, Known issues).
12. **Zenodo "paper" card for OCR-D-LAYOUT-GT-DTA:** `paper/doi-10-5281-zenodo-19348674` and `dataset/ocr-d-layout-gt-dta` describe the same record (same as B1 Open questions 11 and B4 Open questions 12). Left unmerged; owner decision.
13. **AraMS-28k test-split baselines:** the E-B3-06 run notes say "0 of 6995 lines" had GT baselines derived from polygons yet "dataset has none"; whether the cBAD rows r-0401, r-0409, r-0418, r-0426, r-0434 score against annotated or derived baselines is open (`dataset/arams-28k`, Open questions).
14. **smp encoder weights licence:** `smp-hub/resnet34.imagenet` is tagged `license:other` and its terms were not read (`method/unet-resnet34-smp`). All U-Net rows (33) use these weights.

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- eScriptorium (`legacy/library/topics/07_htr_ocr/tools/escriptorium.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)
- OCR-D (`legacy/library/topics/07_htr_ocr/tools/ocr-d.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)
- Transkribus (`legacy/library/topics/07_htr_ocr/tools/transkribus.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 2 (proposals L-000022-x, L-000023-4 to -8, L-000027-4); both L-000416 proposals are hop 1 |
| Papers carded | ≤ 150 | 12 B7-tagged paper cards, 2 of them mainly B7 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 1.53 GB charged to B7 only: HORAE-LSv2, measured in `resources/storage.csv`. Shared data used by B7 runs: TextBite 12.00 GB (B4), BADAM 4.65 GB (B3), Muharaf 3.04 GB (B3/B7), AraMS-28k 2.04 GB (B4/B7), DIVA-HisDB 1.30 GB (B3). Queued downloads would add Finlam 10.05 GB, YOLO-historical 5.57 GB and e-NDP 0.91 GB |
| GPU | ≤ 40 GPU-h total, ≤ 6 h per run | **about 28.4 GPU-h (71 %)**: L-000210 counted 28.4 GPU-h (E-B7-03 18.95 GPU-h over 29 run folders; E-B7-04 9.46 GPU-h over 34). New since: the two DocStructBench zero-shot runs of 2026-12-19, 0.013 GPU-h (HORAE-LSv2) and 0.029 GPU-h (TextBite), as written in their rows. The 80 % mark is 32 GPU-h |
