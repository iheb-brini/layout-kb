# B7 Domain layouts — index

**Status:** not opened by the owner (scheduled for Phase 3, Jul-Sep 2027). Cards, runs and proposals already exist from cross-block work. **Maintained by:** curator. **Last curate:** L-000459, 2026-12-19 (previous: L-000416, L-000210).

## Scope

- Covers: engineering drawings; handwritten and historical pages.
- Datasets to start from: public drawing and historical-page datasets.
- Metrics: per-class AP, task F1.
- Source: HANDOVER.md section 3. Out-of-scope topics are in section 2.
- **Engineering drawings: 0 cards and 0 result rows so far.** All B7 material is historical, handwritten, newspaper or table pages.

## Cards

51 cards list B7 in `blocks`: 10 are mainly B7 (B7 listed first), and 41 are shared with B1, B3, B4 or B5. Since L-000416, 11 cards from B3 work (Arabic manuscripts: the dataset and paper or record cards of RASM2018, VML-MOC, Agapet, TranscriboQuest 2025 and OpenITI MAKHZAN, plus the VML-MOC multi-oriented Gaussian method) were tagged B7.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 17 | 17 | 0 | 0 | 0 |
| dataset | 18 | 9 | 9 | 0 | 0 |
| method | 10 | 7 | 3 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 6 | 2 | 4 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |
| **total** | **51** | **35** | **16** | **0** | **0** |

Verification sample of L-000459: `metric/diva-layout-mean-iu` → verified. `dataset/vml-moc`, `dataset/vml-ahte`, `dataset/agapet` and `paper/doi-10-1145-3476887-3476890` had locator or wording faults: fixed and left `found` (details in `logs/curator/L-000459.md`).

- **paper:**
  - `paper/arxiv-1505.04597` (U-Net)
  - `paper/arxiv-1712.01656` (DIVA layout evaluator)
  - `paper/arxiv-2101.07370` (FCN+EM text-line extraction, VML-AHTE)
  - `paper/arxiv-2101.07542` (VML-MOC)
  - `paper/arxiv-2406.09630` (Muharaf)
  - `paper/arxiv-2503.16664` (TextBite)
  - `paper/arxiv-2506.20326` (From Codicology to Code)
  - `paper/arxiv-2607.00596` (Armenian newspapers reading order)
  - `paper/arxiv-2607.15082` (Tiramisu / Finlam La Liberté)
  - `paper/arxiv-2608.26921` (AraMS-28k)
  - `paper/arxiv-2610.17448` (TableVision)
  - `paper/doi-10-1109-icfhr-2018-2018-00088` (RASM2018 competition)
  - `paper/doi-10-1145-3476887-3476890` (GloSAT)
  - `paper/doi-10-5281-zenodo-15473122` (Agapet Zenodo record; see Open questions 12)
  - `paper/doi-10-5281-zenodo-17107061` (TranscriboQuest 2025 Zenodo record; see Open questions 12)
  - `paper/doi-10-5281-zenodo-19348674` (OCR-D-LAYOUT-GT-DTA datasheet; see Open questions 12)
  - `paper/doi-10-5334-johd-465` (OpenITI MAKHZAN)
- **dataset:**
  - `dataset/agapet`
  - `dataset/arams-28k` (verified)
  - `dataset/badam` (verified)
  - `dataset/diva-hisdb` (verified)
  - `dataset/finlam-la-liberte` (verified)
  - `dataset/glosat` (verified)
  - `dataset/horae-lsv2`
  - `dataset/hyepress-ro`
  - `dataset/muharaf` (verified)
  - `dataset/ocr-d-layout-gt-dta` (verified)
  - `dataset/openiti-makhzan`
  - `dataset/rasm-2018` (verified)
  - `dataset/tablevision-reader-benchmark`
  - `dataset/textbite` (verified)
  - `dataset/transcriboquest-2025`
  - `dataset/vml-ahte`
  - `dataset/vml-moc`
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
  - `method/unnamed-kurar-barakat-2019-multi-oriented-gaussian`
  - `method/yolo-gen`
- **metric:**
  - `metric/article-separation-f1` (verified)
  - `metric/class-wise-pixel-accuracy`
  - `metric/count-jaccard-index` (verified)
  - `metric/diva-layout-mean-iu` (verified)
  - `metric/pixel-rand-index`
  - `metric/reading-order-bleu` (verified)
- **concept, code:** none.

## Coverage (datasets × methods)

These are the rows of `results/results.csv` (up to r-1978) on B7 datasets: the 18 dataset cards above plus 3 slugs that have no card yet (marked *). There are 521 rows: 191 reported and 330 reproduced. Shared datasets are counted with all their rows, including those made for B1, B3, B4 or B5.

| Dataset | Method | Reported | Reproduced |
| --- | --- | ---: | ---: |
| agapet | doc-ufcn | 0 | 1 |
| agapet | kraken-blla | 0 | 1 |
| agapet | pp-ocrv5-det | 0 | 1 |
| agapet | pp-ocrv5-det-quad | 0 | 1 |
| agapet | surya | 0 | 1 |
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
| openiti-makhzan | doc-ufcn | 0 | 1 |
| openiti-makhzan | kraken-blla | 0 | 1 |
| openiti-makhzan | pp-ocrv5-det | 0 | 1 |
| openiti-makhzan | pp-ocrv5-det-quad | 0 | 1 |
| openiti-makhzan | surya | 0 | 1 |
| rasm-2018 | abbyy-finereader-engine-11 | 2 | 0 |
| rasm-2018 | doc-ufcn | 0 | 1 |
| rasm-2018 | google-cloud-vision-document-text-detection | 1 | 0 |
| rasm-2018 | kfcn | 2 | 0 |
| rasm-2018 | kraken-blla | 0 | 1 |
| rasm-2018 | pp-ocrv5-det | 0 | 1 |
| rasm-2018 | pp-ocrv5-det-quad | 0 | 1 |
| rasm-2018 | rdi-rasm2018 | 1 | 0 |
| rasm-2018 | surya | 0 | 1 |
| rasm-2018 | tesseract-3-04 | 2 | 0 |
| rasm-2018 | tesseract-4-0-beta | 2 | 0 |
| tablevision-reader-benchmark | amazon-textract | 2 | 0 |
| tablevision-reader-benchmark | doctr | 2 | 0 |
| tablevision-reader-benchmark | tablevision | 6 | 0 |
| textbite | aryn-deformable-detr | 0 | 4 |
| textbite | column-aware-order | 0 | 4 |
| textbite | doclayout-yolo | 0 | 20 |
| textbite | docling-heron | 0 | 4 |
| textbite | layoutreader | 0 | 4 |
| textbite | paddleocr-vl | 0 | 8 |
| textbite | paddleocr-vl-1-5 | 0 | 4 |
| textbite | textbite-gnn | 1 | 0 |
| textbite | textbite-transformer | 6 | 0 |
| textbite | top-to-bottom-order | 0 | 2 |
| textbite | xy-cut | 0 | 2 |
| textbite | yolov11 | 3 | 0 |
| transcriboquest-2025 | doc-ufcn | 0 | 1 |
| transcriboquest-2025 | kraken-blla | 0 | 1 |
| transcriboquest-2025 | pp-ocrv5-det | 0 | 1 |
| transcriboquest-2025 | pp-ocrv5-det-quad | 0 | 1 |
| transcriboquest-2025 | surya | 0 | 1 |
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
| vml-moc | doc-ufcn | 0 | 1 |
| vml-moc | kraken-blla | 0 | 1 |
| vml-moc | pp-ocrv5-det | 0 | 1 |
| vml-moc | pp-ocrv5-det-quad | 0 | 1 |
| vml-moc | surya | 0 | 1 |
| vml-moc | unnamed-cohen-2014-single-oriented-gaussian | 2 | 0 |
| vml-moc | unnamed-kurar-barakat-2019-multi-oriented-gaussian | 2 | 0 |
| vml-moc | unnamed-kurar-barakat-2020-fcn-em | 5 | 0 |
| vml-moc | unnamed-kurar-barakat-2020-fcn-em-aug | 5 | 0 |
| vml-moc | unnamed-kurar-barakat-2020-human-em-oracle | 5 | 0 |

- New in this run: r-1975 to r-1978, PaddleOCR-VL v1 full pipeline, zero-shot, on all 964 TextBite test pages (E-B7-03): mapped view coco-map 18.97, coco-ap50 37.15; class-agnostic view coco-map 15.69, coco-ap50 23.94 (pct). They sit beside the subset150 rows r-1012/r-1013 (19.85 / 37.72), which use a different split, so they are not a disagreement.
- **No reported/reproduced pair exists on the same dataset, split and conditions yet.** The reproduced rows on HORAE-LSv2 and TextBite use our own splits and class mappings (E-B7-03). The reported HORAE rows (r-0104 to r-0107) are on the HORAE v1 set with the paper author's own split.
- **Disagreement check:** none over 1 point between sources. I grouped the 191 reported rows by (method, dataset, split, metric, unit); no group has two different sources.

## Leads

- Curated in L-000459: 1 proposal, accepted at p3 (`leads/curated/L-000459.jsonl`): L-000199-1, `read_paper` "Binarization Free Layout Analysis for Arabic Historical Documents Using Fully Convolutional Networks" (ASAR 2018, DOI 10.1109/ASAR.2018.8480333), the FCN behind KFCN in RASM2018. It uses no GPU.
- Queue (2026-12-19, before apply): 25 open B7 leads: 16 `read_paper`, 5 `download_dataset`, 3 `check_code`, 1 `chase_refs`.
- Done: L-000022, L-000023, L-000161, L-000168 (read_paper); L-000210, L-000416 (curate).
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

No B7 lead in `leads/queue.jsonl` or `leads/done.jsonl` has `params.legacy` (checked 2026-12-19).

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
12. **Zenodo "paper" cards beside dataset cards:** `paper/doi-10-5281-zenodo-19348674` / `dataset/ocr-d-layout-gt-dta` (same as B1 Open questions 11 and B4 Open questions 12), and now also `paper/doi-10-5281-zenodo-15473122` / `dataset/agapet` and `paper/doi-10-5281-zenodo-17107061` / `dataset/transcriboquest-2025` (B3 cards, tagged B7). Each pair describes one Zenodo record. Left unmerged; owner decision on the pattern.
13. **AraMS-28k test-split baselines:** the E-B3-06 run notes say "0 of 6995 lines" had GT baselines derived from polygons yet "dataset has none"; whether the cBAD rows r-0401, r-0409, r-0418, r-0426, r-0434 score against annotated or derived baselines is open (`dataset/arams-28k`, Open questions).
14. **smp encoder weights licence:** `smp-hub/resnet34.imagenet` is tagged `license:other` and its terms were not read (`method/unet-resnet34-smp`). All U-Net rows (33) use these weights.
15. **B7 GPU budget exceeded (rule 7.7, section 11):** about 47.8 of 40 GPU-h (120 %) after the PaddleOCR-VL full-split TextBite run (19.39 device-h; 22.92 process-h). The owner approved that run on 2026-12-19, but the block budget in this index was not raised. No new B7 GPU work until the owner sets a new budget here.
16. **GloSAT paper, text vs table:** Sec. 6 says post-processing raised GloSAT individual-cell F1 "from 0.047 to 0.26"; Table 2 gives 0.284 (no detection) and 0.263 (with detection). Rows keep the table values (`paper/doi-10-1145-3476887-3476890`, Open questions).
17. **FCN+EM paper (arXiv 2101.07370), possible copy error:** MRCNN on VML-AHTE (Table 1) and FCN+EM+Aug on VML-MOC (Table 2) print the same DR / RA / FM, 84.43 / 58.89 / 68.77 (rows r-1652 to r-1654 and r-1667 to r-1669). Unexplained in the paper (`dataset/vml-ahte`, Reported results).
18. **VML-MOC reproduced rows used the github.io zip** (29,340,701 B), not Zenodo 3559101 (27,133,981 B); whether the contents match is unchecked (`dataset/vml-moc`, Known issues).

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- eScriptorium (`legacy/library/topics/07_htr_ocr/tools/escriptorium.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)
- OCR-D (`legacy/library/topics/07_htr_ocr/tools/ocr-d.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)
- Transkribus (`legacy/library/topics/07_htr_ocr/tools/transkribus.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 2 in queue and done; the L-000459 proposal is hop 1 |
| Papers carded | ≤ 150 | 17 B7-tagged paper cards, 2 of them mainly B7; with the 16 open `read_paper` leads and L-000199-1: 34 (23 %) |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 1.53 GB charged to B7 only: HORAE-LSv2, measured in `resources/storage.csv`. Shared data used by B7 runs: TextBite 12.00 GB (B4), BADAM 4.65 GB (B3), Muharaf 3.04 GB (B3/B7), AraMS-28k 2.04 GB (B4/B7), DIVA-HisDB 1.30 GB (B3). Queued downloads would add Finlam 10.05 GB, YOLO-historical 5.57 GB and e-NDP 0.91 GB |
| GPU | ≤ 40 GPU-h total, ≤ 6 h per run | **about 47.8 GPU-h (120 %): over budget, see Open questions 15.** L-000210 counted 28.4 GPU-h (E-B7-03 18.95 over 29 run folders, E-B7-04 9.46 over 34). Added since: DocStructBench zero-shot runs 0.013 + 0.029 GPU-h (L-000416), and the PaddleOCR-VL full-split TextBite run 19.39 device-h (`runs/20261219-experimenter-paddleocr-vl-textbite-zeroshot-full/notes.md` line 39; 22.92 process-h, line 38). E-B7-03 now has 32 run folders. The 80 % mark was 32 GPU-h |
