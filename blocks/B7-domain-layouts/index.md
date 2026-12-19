# B7 Domain layouts — index

**Status:** not opened by the owner (scheduled for Phase 3, Jul-Sep 2027). Cards, runs and proposals already exist from cross-block work. **Maintained by:** curator. **Last curate:** L-000210, 2026-12-19.

## Scope

- Covers: engineering drawings; handwritten and historical pages.
- Datasets to start from: public drawing and historical-page datasets.
- Metrics: per-class AP, task F1.
- Source: HANDOVER.md section 3. Out-of-scope topics are in section 2.
- **Engineering drawings: 0 cards and 0 result rows so far.** All B7 material is historical, handwritten or newspaper pages.

## Cards

32 cards list B7 in `blocks`: 9 are mainly B7 (B7 listed first), and 23 are shared with B3, B4 or B5.

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 9 | 9 | 0 | 0 | 0 |
| dataset | 8 | 6 | 2 | 0 | 0 |
| method | 9 | 7 | 2 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 6 | 3 | 3 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- **paper:**
  - `paper/arxiv-2506.20326` (From Codicology to Code)
  - `paper/arxiv-2607.15082` (Tiramisu / Finlam La Liberté)
  - `paper/arxiv-1505.04597` (U-Net)
  - `paper/arxiv-1712.01656` (DIVA layout evaluator)
  - `paper/arxiv-2503.16664` (TextBite)
  - `paper/arxiv-2607.00596` (Armenian newspapers reading order)
  - `paper/arxiv-2608.26921` (AraMS-28k)
  - `paper/arxiv-2610.17448` (TableVision)
  - `paper/doi-10-1145-3476887-3476890` (GloSAT)
- **dataset:**
  - `dataset/yolo-historical`
  - `dataset/finlam-la-liberte` (verified)
  - `dataset/diva-hisdb` (verified)
  - `dataset/textbite`
  - `dataset/arams-28k`
  - `dataset/hyepress-ro`
  - `dataset/glosat`
  - `dataset/tablevision-reader-benchmark`
- **method:**
  - `method/yolo-gen`
  - `method/tiramisu` (verified)
  - `method/finlam-bottom-up-pipeline` (verified)
  - `method/n-light-n-cae`
  - `method/unet-resnet34-smp`
  - `method/textbite-gnn`
  - `method/textbite-transformer`
  - `method/sd-generative-llm`
  - `method/tablevision`
- **metric:**
  - `metric/article-separation-f1` (verified)
  - `metric/count-jaccard-index` (verified)
  - `metric/reading-order-bleu` (verified)
  - `metric/diva-layout-mean-iu`
  - `metric/class-wise-pixel-accuracy`
  - `metric/pixel-rand-index`
- **concept, code:** none.

## Coverage (datasets × methods)

These are the rows of `results/results.csv` on B7 datasets: the 8 dataset cards above plus 7 slugs that have no card yet (marked *). There are 387 rows: 106 reported and 281 reproduced.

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
| badam* | unet-resnet34-smp | 0 | 3 |
| catmus-medieval-segmentation* | co-detr, grounding-dino, yolo11, yolo11-obb | 4 | 0 |
| diva-hisdb | alberti-2019-labeling-cutting-grouping | 1 | 0 |
| diva-hisdb | aru-net | 1 | 0 |
| diva-hisdb | connectivity-aware-unetpp | 4 | 0 |
| diva-hisdb | dhsegment | 1 | 0 |
| diva-hisdb | e-b7-04-line-configs | 0 | 3 |
| diva-hisdb | e-b7-04-region-configs | 0 | 3 |
| diva-hisdb | islam-2023-mask-rcnn-lines | 1 | 0 |
| diva-hisdb | kraken-blla | 0 | 55 |
| diva-hisdb | n-light-n-cae | 15 | 0 |
| diva-hisdb | nguyen-2022-seam-carving | 1 | 0 |
| diva-hisdb | unet-resnet34-smp | 0 | 18 |
| diva-hisdb | unnamed-alberti-2017-lda-initialized-dnn | 1 | 0 |
| diva-hisdb | unnamed-chen-2016-superpixel-autoencoder | 1 | 0 |
| e-ndp* | co-detr, grounding-dino, yolo11, yolo11-obb | 4 | 0 |
| finlam-la-liberte | finlam-bottom-up-pipeline | 6 | 0 |
| finlam-la-liberte | tiramisu | 6 | 0 |
| glosat | cascadetabnet | 4 | 0 |
| glosat | glosat-dbscan-postprocessing | 17 | 0 |
| glosat | table-transformer | 0 | 36 |
| horae* | co-detr, grounding-dino, yolo11, yolo11-obb | 4 | 0 |
| horae-lsv2* | aryn-deformable-detr | 0 | 2 |
| horae-lsv2* | doclayout-yolo | 0 | 16 |
| horae-lsv2* | docling-heron | 0 | 2 |
| horae-lsv2* | paddleocr-vl | 0 | 2 |
| horae-lsv2* | paddleocr-vl-1-5 | 0 | 2 |
| hyepress-ro | doclayout-yolo | 1 | 0 |
| hyepress-ro | eclair | 1 | 0 |
| hyepress-ro | global-topological-sort | 1 | 0 |
| hyepress-ro | sd-generative-llm | 7 | 0 |
| hyepress-ro | sd-lts | 1 | 0 |
| hyepress-ro | whitespace-detection-lts | 1 | 0 |
| muharaf* | unet-resnet34-smp | 0 | 3 |
| tablevision-reader-benchmark | amazon-textract | 2 | 0 |
| tablevision-reader-benchmark | doctr | 2 | 0 |
| tablevision-reader-benchmark | tablevision | 6 | 0 |
| textbite | aryn-deformable-detr | 0 | 4 |
| textbite | column-aware-order | 0 | 4 |
| textbite | doclayout-yolo | 0 | 18 |
| textbite | docling-heron | 0 | 4 |
| textbite | layoutreader | 0 | 4 |
| textbite | paddleocr-vl | 0 | 4 |
| textbite | paddleocr-vl-1-5 | 0 | 4 |
| textbite | textbite-gnn | 1 | 0 |
| textbite | textbite-transformer | 6 | 0 |
| textbite | top-to-bottom-order | 0 | 2 |
| textbite | xy-cut | 0 | 2 |
| textbite | yolov11 | 3 | 0 |
| vml-ahte* | unet-resnet34-smp | 0 | 3 |

- **No reported/reproduced pair exists on the same dataset, split and conditions yet.** The reproduced rows on HORAE-LSv2 and TextBite use our own splits and class mappings (E-B7-03). The reported HORAE rows (r-0104 to r-0107) are on the HORAE v1 set with the paper author's own split.
- **Disagreement check:** none over 1 point between sources. I grouped the 106 reported rows by (method, dataset, split, metric, unit, conditions), and also without conditions; no group has two sources.

## Leads

- Curated in L-000210: 23 proposals, all accepted (2 at p1, 12 at p2, 9 at p3). The list is in `leads/curated/L-000210.jsonl`.
- Open in the queue before this run: L-000168, the primary source for `dataset/horae-lsv2`.
- Also open in the queue: backlog leads for the cardless `dataset/badam`, `dataset/muharaf` and `dataset/vml-ahte`.
- Done: L-000022 (arXiv 2506.20326), L-000023 (arXiv 2607.15082) and L-000161 (DIVA evaluator).
- Legacy leads staged in `legacy/leads/B7/`: 18, not released (`legacy/released.json` has B0 only). Several overlap leads that now exist:
  - horae-lsv2: L-000168
  - catmus-medieval: L-000022-4
  - hjdataset: B1 L-000015-6
  - muharaf: backlog lead
  - u-diads-bib: L-000027-4, the SAM competition

  On release, these should be deduplicated or folded in as hints.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

No B7 lead has had `params.legacy`. The logs of L-000022 and L-000023 both say so.

## Open questions

1. **Within-paper conflict, more than 1 point (r-0101):** arXiv 2506.20326 gives two values for YOLOv11x-AABB on CATMuS mAP@.50:.95. Table 8 (p. 9) prints 0.425; Sec. 4.2 (p. 8) and Sec. 5 (p. 11) say 0.360. The row keeps the table value. The paper does not explain the difference.
2. **HORAE overall vs per-class (arXiv 2506.20326, Tables 11-12):** the overall values differ from the per-class means by 0.02-0.03 for three models. This is the scout's arithmetic, not checked by a second agent.
3. **Missing metric cards:**
   - `metric/map-50` is referenced 23 times in cards and rows.
   - `metric/obb-map` (oriented-box mAP, r-0098, r-0102, r-0106) has no card. Its IoU definition is not given in the source paper.
   - `newspaper-eval` scores mAP with torchmetrics and the faster_coco_eval backend, using maxDets [1, 10, max zones per page] (scout L-000023, code reading). This is not pycocotools, so Finlam mAP rows are not directly comparable with `metric/coco-map` rows from pycocotools.
4. **Datasets with rows but no card:**
   - `dataset/horae-lsv2` (24 rows; lead L-000168)
   - `dataset/badam`, `dataset/muharaf`, `dataset/vml-ahte` (3 rows each; backlog leads)
   - `dataset/e-ndp`, `dataset/catmus-medieval-segmentation`, `dataset/horae` (4 rows each; download/read leads accepted in L-000210, but no read_paper lead for e-NDP or CATMuS)
5. **Finlam La Liberté class names:** three lists disagree and no mapping is documented (`dataset/finlam-la-liberte`, Known issues):
   - the paper (FREEAD, SECTION-SUBTITLE, SECTION-ILLUSTRATEDTEXT);
   - the released `zone_classes` (ANNOUNCEMENT, TABLECONTENT, ASIDE);
   - `configs/finlam.yaml` (follows the paper).
6. **Finlam split of the reported rows:** Sec. 6.1 names the official split, but Tables 1-3 do not say whether they score val or test. Rows r-0108 to r-0119 keep `split: unstated`.
7. **Count Jaccard edge case:** in `newspaper-eval` at 3016ea1, a page whose prediction has zero articles returns None and is left out of the mean instead of scoring 0. This comes from reading the code (`metric/count-jaccard-index`); it has not been run.
8. **Licences to settle before download or use in `probe/`:**
   - `yolo-historical` is tagged MIT, while its e-NDP and CATMuS sources are CC BY 4.0.
   - HORAE has no LICENSE file at its repository root.
   - Finlam La Liberté is MIT per the HF card, with no statement on the scanned images.
9. **Engineering drawings:** no paper, dataset or lead yet. Experiment E-B7-02 stays `proposed` with "dataset found and licence checked" as its dependency.

Old items with no lead, for the owner to decide (`legacy/mapping.csv`, action `hold`):

- eScriptorium (`legacy/library/topics/07_htr_ocr/tools/escriptorium.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)
- OCR-D (`legacy/library/topics/07_htr_ocr/tools/ocr-d.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)
- Transkribus (`legacy/library/topics/07_htr_ocr/tools/transkribus.md`): no single GitHub repo at the legacy URL, so no code/<owner>-<repo> id can be formed (owner decision needed)

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 2 (proposals L-000022-x, L-000023-4 to -8, L-000027-4) |
| Papers carded | ≤ 150 | 9 (all B7-tagged paper cards, 2 of them mainly B7) |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 1.53 GB charged to B7: HORAE-LSv2, measured in `resources/storage.csv`. Shared data used by B7 runs: TextBite 12.00 GB (B4) and DIVA-HisDB 1.30 GB (B3). Accepted proposals would add Finlam 10.05 GB, YOLO-historical 5.57 GB and e-NDP 0.91 GB |
| GPU | ≤ 40 GPU-h total, ≤ 6 h per run | **about 28.4 GPU-h (71 %)**: E-B7-03 18.95 GPU-h over 29 run folders; E-B7-04 9.46 GPU-h over 34 run folders. These are the wall-time GPU-h figures written in each run folder's notes/metrics. The 80 % mark is 32 GPU-h |
