# B1 Datasets and evaluation — index

**Status:** in progress (cards, downloads and runs exist ahead of the Phase 1 schedule) · **Scheduled:** Phase 1 (Jan-Mar 2027) · **Maintained by:** curator · **Last curate:** L-000456, 2026-12-19

## Scope

- Covers: Every layout dataset: classes, size, licence, splits, known label noise; how each metric is computed
- Datasets to start from: PubLayNet, DocBank, DocLayNet, M6Doc, D4LA
- Metrics: COCO mAP, mAP@0.5, per-class AP
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 14 | 11 | 3 | 0 | 0 |
| dataset | 16 | 8 | 8 | 0 | 0 |
| method | 0 | 0 | 0 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 12 | 8 | 4 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |
| **total** | **42** | **27** | **15** | **0** | **0** |

These are the cards whose `blocks` include B1 (recounted by L-000456; three new cards since L-000412: `metric/coco-ap75`, `metric/coco-ar`, `paper/arxiv-1502.05082`). Most are shared with B0 or B2, and some with B3-B7. Methods evaluated on B1 datasets are carded under B2 or B0 (e.g. `method/transdlanet`, the M6Doc paper's own method, is a B2 card).

**Papers**
- `paper/arxiv-1405.0312`: Microsoft COCO, the origin of the COCO format and metric family. Found. Scope `in`, for the format and metrics only.
- `paper/arxiv-2305.08719`: M6Doc (CVPR 2023). Found (L-000169). Its chase_refs lead is accepted here (L-000169-2).
- `paper/arxiv-1502.05082`: Hosang et al., "What makes for effective detection proposals?" (TPAMI), origin of average recall. Found (L-000196). L-000456 corrected its Fig. 13 correlation line.
- `paper/arxiv-2412.07626`: OmniDocBench. Verified (by another block's curate run). The B1 seed L-000011 is still open; this card came from another lead.
- `paper/doi-10-1007-s11263-009-0275-4`: PASCAL VOC challenge paper (Everingham et al. 2010). Found.
- `paper/doi-10-1109-icdar-2009-271`: PRImA Layout Analysis Dataset (ICDAR 2009). Verified.
- `paper/doi-10-1109-icdar-2007-4377117`: Performance Analysis Framework (ICDAR 2007). Found; checked by L-000456, one line fixed (see Open questions 13).
- `paper/doi-10-1109-icdar-2007-4377121`: ICDAR2007 Page Segmentation Competition. Found.
- `paper/doi-10-1109-icdar-2009-275`: ICDAR2009 Page Segmentation Competition. Verified.
- `paper/doi-10-1109-icdar-2011-282`: Scenario-driven performance evaluation (ICDAR 2011). Found.
- `paper/doi-10-1142-9789812830968-0030`: Guyon et al. 1997, Data Sets for OCR and DIU Research. Found.
- `paper/doi-10-1145-3355610`: DLA comprehensive survey (B0 seed). Found.
- `paper/arxiv-2410.21169`: Document Parsing Unveiled (B0 seed). Found.
- `paper/doi-10-5281-zenodo-19348674`: OCR-D-LAYOUT-GT-DTA Zenodo record and datasheet (not a paper). Found. See Open questions 11.

**Datasets**
- Start datasets:
  - `dataset/publaynet`: **verified (L-000412)**. The validation parquet is on Drive (E-B1-01 audit). Whole HF copy 107.6 GB.
  - `dataset/docbank`: **verified (L-000412)**. Only the annotations are on Drive. The split is by page, not by paper.
  - `dataset/m6doc`: **verified (L-000412)**. Card written by L-000169. Download lead accepted here (L-000169-1, needs an owner licence decision).
  - `dataset/d4la`: found. L-000209 checked it and removed 3 unsupported glosses (see Open questions).
  - No card yet: `dataset/doclaynet` (159 rows; open seed L-000009).
- Other datasets:
  - `dataset/canonical-doclaynet`: found.
  - `dataset/pp-doclayout-dataset`: found.
  - `dataset/meshlayout-1m`: found. No public download.
  - `dataset/maurdor`: found. Written from a survey only.
  - `dataset/ocr-d-layout-gt-dta`: verified (by another block's curate run; shared with B3, B4, B7).
- Classical and evaluation sets:
  - `dataset/prima-lad`: verified.
  - `dataset/uw-iii`: verified.
  - `dataset/uw-ii`: verified.
  - `dataset/uw-i`: found.
  - `dataset/icdar2003-page-segmentation-competition`: found.
  - `dataset/icdar2007-page-segmentation-competition`: found; checked by L-000456, one line fixed (Open questions 13).
  - `dataset/icdar2009-page-segmentation-competition`: **verified (L-000456)**.

**Metrics**
- Verified:
  - `metric/coco-map`
  - `metric/coco-ap50`
  - `metric/prima-measure`
  - `metric/pageiou`
- Found:
  - `metric/precision` and `metric/recall` (L-000171, L-000172; checked by L-000412, one line fixed on each, left `found`)
  - `metric/coco-ap75` (L-000195; checked by L-000456, two lines fixed, left `found`)
  - `metric/coco-ar` (L-000196; checked by L-000456, two lines fixed, left `found`)
  - `metric/f-measure`
  - `metric/dots-ocr-layout-f1`
  - `metric/frequency-weighted-iou`
  - `metric/area-overlap-match-cost`

**Code:** none yet. Open code leads: L-000307 (`code/docling-project-docling-eval`) and L-000308 (`code/cocodataset-cocoapi`).

**Slugs in B1-dataset result rows that have no card**

Datasets:
- `dataset/doclaynet`: 159 rows (open seed L-000009)
- `dataset/doclaynet-v2`: 2
- `dataset/hjdataset`: 1
- `dataset/indicdlp`: 1 (open lead L-000303)

Metrics:
- `metric/coco-map-class-agnostic`: 19
- `metric/map-50`: 6
- `metric/label-issues-per-100-boxes`: 6
- `metric/surya-coverage-precision` and `metric/surya-coverage-recall`: 6 each
- `metric/pages-with-label-issue`: 5
- `metric/unstated`: 4
- `metric/success-rate`: 1
- About 200 rows on the classical sets (mostly `dataset/uw-iii`) hold free-text metric names (Open questions 4).

## Coverage (datasets × methods)

These are the rows of `results/results.csv` on a B1 dataset, recounted by L-000456 on 2026-12-19. The file ends at r-1958. Since L-000412, three B1 rows were added by other blocks' curate runs: r-1929 to r-1931 (PaddleOCR-VL-1.5 zero-shot on DocLayNet test, reproduced). L-000456 merged no rows (the two B1 inbox files held only headers).

A dataset counts as B1 if either:
- its dataset card is tagged B1, or
- it is a layout benchmark slug with no card yet: `doclaynet`, `doclaynet-v2`, `hjdataset`, `indicdlp`.

OmniDocBench rows are end-to-end parser scores, so they are counted under B6.

Rows: 689 (485 reported, 204 reproduced)

Deep-learning-era and PRImA datasets, by method:

| Dataset | Method | Reported | Reproduced | Metrics |
| --- | --- | ---: | ---: | --- |
| dataset/publaynet | method/doclayout-yolo | 1 | 0 | coco-map |
| dataset/publaynet | method/faster-rcnn | 1 | 0 | coco-map |
| dataset/publaynet | method/machine-judge-claude | 0 | 2 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/publaynet | method/mask-rcnn | 1 | 0 | coco-map |
| dataset/publaynet | method/surya-layout | 10 | 0 | surya-coverage-precision, surya-coverage-recall |
| dataset/publaynet | method/transdlanet | 3 | 0 | coco-map |
| dataset/publaynet | method/vsr | 1 | 0 | coco-map |
| dataset/docbank | method/machine-judge-claude | 0 | 3 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/docbank | method/transdlanet | 2 | 0 | coco-map |
| dataset/doclaynet | method/aryn-deformable-detr | 1 | 3 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/doclayout-yolo | 1 | 85 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/docling-heron | 8 | 3 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/faster-rcnn | 1 | 0 | coco-map |
| dataset/doclaynet | method/hybridla | 5 | 0 | coco-map |
| dataset/doclaynet | method/machine-judge-claude | 0 | 2 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/doclaynet | method/mask-rcnn | 2 | 0 | coco-map |
| dataset/doclaynet | method/mineru2-5 | 3 | 0 | pageiou |
| dataset/doclaynet | method/paddleocr-vl-1-5 | 0 | 3 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/rtdetrv2 | 0 | 36 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/surya | 2 | 0 | surya-coverage-precision, surya-coverage-recall |
| dataset/doclaynet | method/transdlanet | 3 | 0 | coco-map |
| dataset/doclaynet | method/yolo-doclaynet | 0 | 3 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/yolov5 | 1 | 0 | coco-map |
| dataset/doclaynet-v2 | method/docling-heron | 2 | 0 | coco-map |
| dataset/canonical-doclaynet | method/docling-heron | 2 | 0 | coco-map |
| dataset/m6doc | method/aryn-deformable-detr | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/cascade-mask-rcnn | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/cascade-rcnn | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/deformable-detr | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/doclayout-yolo | 1 | 4 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/docling-heron | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/faster-rcnn | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/fcos | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/foveabox | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/gfl | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/htc | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/hybridla | 5 | 0 | coco-map |
| dataset/m6doc | method/istr | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/machine-judge-claude | 0 | 2 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/m6doc | method/mask-rcnn | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/queryinst | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/retinanet | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/rtdetrv2 | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/scnet | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/solo | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/solov2 | 2 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/transdlanet | 26 | 0 | coco-ap50, coco-map |
| dataset/m6doc | method/yolo-doclaynet | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/yolov3 | 2 | 0 | coco-ap50, coco-map |
| dataset/d4la | method/aryn-deformable-detr | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/d4la | method/doclayout-yolo | 1 | 4 | coco-map, coco-map-class-agnostic |
| dataset/d4la | method/docling-heron | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/d4la | method/machine-judge-claude | 0 | 2 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/d4la | method/mineru2-5 | 3 | 0 | pageiou |
| dataset/d4la | method/rtdetrv2 | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/d4la | method/yolo-doclaynet | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/hjdataset | method/doclayout-yolo | 1 | 0 | coco-map |
| dataset/indicdlp | method/doclayout-yolo | 1 | 0 | coco-map |
| dataset/pp-doclayout-dataset | method/pp-doclayout | 6 | 0 | map-50 |
| dataset/prima-lad | method/doclayout-yolo | 2 | 0 | coco-map |
| dataset/prima-lad | method/docstrum | 0 | 4 | pixel-f1, region-f1-iou50 |
| dataset/prima-lad | method/rlsa | 0 | 4 | pixel-f1, region-f1-iou50 |
| dataset/prima-lad | method/unnamed-diem-2011-paper-fragments | 1 | 0 | success-rate |
| dataset/prima-lad | method/unnamed-mehri-2017-texture-benchmark | 1 | 0 | f-measure |
| dataset/prima-lad | method/unnamed-tran-2015-multilevel-homogeneity | 1 | 0 | f-measure |
| dataset/prima-lad | method/voronoi-segmentation | 0 | 4 | pixel-f1, region-f1-iou50 |
| dataset/prima-lad | method/whitespace-analysis-breuel | 0 | 4 | pixel-f1, region-f1-iou50 |
| dataset/prima-lad | method/xy-cut-segmentation | 0 | 4 | pixel-f1, region-f1-iou50 |

The classical sets are counted per dataset only. Their rows come from B0 (and, for OCR-D, B4) work, and many of their method and metric fields hold free text instead of slugs (Open questions 4).

| Dataset | Methods | Reported | Reproduced | Result ids (first to last) |
| --- | ---: | ---: | ---: | --- |
| dataset/icdar2003-page-segmentation-competition | 3 | 18 | 0 | r-1100 to r-1117 |
| dataset/icdar2007-page-segmentation-competition | 9 | 122 | 0 | r-0983 to r-1773 |
| dataset/icdar2009-page-segmentation-competition | 7 | 50 | 0 | r-0933 to r-0982 |
| dataset/maurdor | 1 | 1 | 0 | r-0928 to r-0928 |
| dataset/ocr-d-layout-gt-dta | 5 | 0 | 16 | r-0223 to r-0793 |
| dataset/uw-i | 1 | 1 | 0 | r-0931 to r-0931 |
| dataset/uw-iii | 20 | 162 | 0 | r-0929 to r-1314 |

Datasets where both reported and reproduced rows exist:
- **DocLayNet test, `method/docling-heron`: reproduced within tolerance.**
  - Our run: 68.9 pct (r-0189, released heron weights, input 640, score threshold 0, the model's 6 extra classes dropped).
  - Reported: 0.699 (r-0043, arXiv 2509.11720 Table 3, setting direct-th0).
  - Gap: 1.0 point.
- **DocLayNet test, `method/doclayout-yolo`: not a reproduction (different model versions).**
  - Our run: 76.28 (r-0191, released 2024 checkpoint, input 1120).
  - Reported: 82.3 (r-0035), for the 2026 version (YOLOv12-X + PALA, input 1600, MeshLayout-1M pre-training).
- **DocLayNet, `method/aryn-deformable-detr`: unexplained 17.3-point gap** (reported 57.1, r-1816, split unstated; ours 74.43, r-0195). Flagged by L-000411 (B2 index).
- **D4LA and M6Doc test, `method/doclayout-yolo`: not comparable.**
  - Reported: r-0029 (72.4) and r-0030 (75.5), the 2026 version.
  - Ours: r-0612 and r-0600. These score the DocLayNet checkpoint zero-shot, with the classes mapped to DocLayNet's 11 (E-B2-03).
- **M6Doc: new reported baselines (r-1822 to r-1855) are trained on M6Doc with all 74 classes**; our M6Doc rows (r-0600 to r-0611) are zero-shot DocLayNet checkpoints scored on 11 mapped classes. Not comparable.

## Leads

- Open in the queue (B1), on 2026-12-19:
  - Seeds: L-000008 (PubLayNet), L-000009 (DocLayNet), L-000010 (DocBank), L-000011 (OmniDocBench).
  - `read_paper`: 23 open in total (the 4 seeds and L-000299 to L-000319 from L-000209's ranking, except the code and download leads below).
  - `chase_refs`: L-000441 (M6Doc paper; was proposal L-000169-2).
  - `check_code`: L-000307 (`code/docling-project-docling-eval`), L-000308 (`code/cocodataset-cocoapi`).
  - `download_dataset`: L-000320 (MAURDOR), L-000321 (MeshLayout-1M), L-000322 (UW-III), L-000442 (M6Doc; was proposal L-000169-1).
- Done (B1): L-000153, L-000156, L-000169 (`dataset/m6doc`, M6Doc paper, `method/transdlanet`), L-000171 (`metric/precision`), L-000172 (`metric/recall`), L-000195 (`metric/coco-ap75`), L-000196 (`metric/coco-ar`, `paper/arxiv-1502.05082`). Dead: L-000323, L-000324, L-000443 (was proposal L-000171-1).
- L-000412 ranked the 3 B1 inbox proposals (`leads/curated/L-000412.jsonl`, log `logs/curator/L-000412.md`):
  - accepted p2: L-000169-2 (`chase_refs` on the M6Doc paper);
  - accepted p2: L-000169-1 (`download_dataset` M6Doc; CC BY-NC-ND 4.0 and an encrypted full zip, so the dataset agent must escalate under rule 7.5);
  - dead: L-000171-1 (Cranfield 1966 IR report; out of scope, same ruling as L-000324).
- L-000456 found **no B1 proposals** in `leads/inbox/` (21 files, all other blocks). `leads/curated/L-000456.jsonl` is empty; `orchestrate.py apply --dry-run` gives accept 0, dead 0, skip 0.
- Legacy leads staged in `legacy/leads/B1/`: 0. B1 has 3 `seed-hint` rows in `legacy/mapping.csv`, attached to seeds L-000008, L-000009 and L-000010.
- Legacy document that bears on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/01_original_prompt/datasets_and_tools.md`.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

- The seven finished B1 `read_paper` leads (L-000153, L-000156, L-000169, L-000171, L-000172, L-000195, L-000196) had no `params.legacy`. There are no `params.covers` entries to account for.
- The three seeds that carry legacy hints (L-000008, L-000009, L-000010) are still open.
- `legacy/mapping.csv` has **no** `action: hold` rows for B1. All 3 B1 rows are `seed-hint` (re-checked by L-000456).

## Open questions

1. **Disagreements > 1 point: none new.**
   - L-000456 merged no rows. The three new B1 rows (r-1929 to r-1931, PaddleOCR-VL-1.5 on DocLayNet, reproduced) have no reported counterpart.
   - L-000412 merged 73 reported rows from the M6Doc paper (r-1822 to r-1894).
   - Within them, same method, dataset and metric differ only where conditions differ: TransDLANet on M6Doc is 64.5 (all 74 classes, Table 3) vs 66.83 / 64.81 / 69.96 (common-label subsets for DocBank, PubLayNet, DocLayNet, Supp. Tables 4-6); on DocLayNet 72.3 (Table 4) vs 71.37 (common labels); on PubLayNet 94.5 vs 94.49.
   - None of the new rows shares method, dataset and conditions with an earlier row.
   - The Aryn gap on DocLayNet (17.3 points, r-1816 vs r-0195) is flagged in the B2 index (L-000411) and is listed above.
2. **DocLayNet has no dataset card.**
   - It has 159 rows and is a B1 start dataset. Covered by open seed L-000009.
   - Its measured size and licence are recorded only in `resources/storage.csv`.
   - When L-000009 is read: the M6Doc paper's DocLayNet baselines (r-1856 to r-1859: Faster R-CNN R101 73.4, Mask R-CNN R50 72.4 / R101 73.5, YOLOv5 v5x6 76.8; "source not stated") should be compared with the DocLayNet paper's own table.
3. **DocBank split leakage.**
   - 88.0 % of the DocBank test pages come from papers that also have pages in train (E-B1-01; card `dataset/docbank`).
   - Read any DocBank number with this in mind.
4. **Free-text result fields, carried over from B0.**
   - About 200 rows on the classical sets, mostly `dataset/uw-iii`, hold free text instead of a slug in the method, dataset or metric column.
   - The B0 index lists them. Results are never rewritten.
   - Owner: decide whether to add slugs (new rows or a column rule).
5. **D4LA: provenance of the page images.** L-000209 removed three unsupported glosses. The provenance and rights of the RVL-CDIP / IIT-CDIP page images still need a primary source.
6. **Size of the ICDAR2009 PSC evaluation set.** The competition report does not state it (card `dataset/icdar2009-page-segmentation-competition`).
7. **UW-I source paper: one paper or two?** "English Document Database Standard" vs "CD-ROM Document Database Standard" (ICDAR 1993). Open lead L-000318 should settle it.
8. **COCO AP50 vs VOC AP.** How VOC AP is interpolated (11-point or all-point) against COCO's 101 points. `paper/doi-10-1007-s11263-009-0275-4` is now carded; `metric/coco-ap50` should be re-checked against it.
9. **Download leads expected to block. Each needs an owner decision under rule 7.5.**
   - MeshLayout-1M (L-000321): no public download found.
   - UW-III (L-000322): CD-ROM distribution only.
   - MAURDOR (L-000320): ELRA catalogue; terms not checked.
   - M6Doc (L-000169-1, accepted here): CC BY-NC-ND 4.0; the full zip needs a signed institutional application. Copies are already on Drive (E-B1-01).
10. **Card-level questions raised by L-000412's verification.**
    - `dataset/publaynet`: the paper's Table II split sizes (340,391 / 11,858 / 11,983) differ from the HF copy (335,703 / 11,245 / 11,405). Which release the HF copy follows is not stated.
    - `dataset/docbank`: the paper lists 12 structures without Date; the data has 13 labels with Date. 5 test-json image records have height 1.
    - `metric/precision`, `metric/recall`: van Rijsbergen's 1966 Cleverdon sentence has no reference number; that it means ref. 27 (Cranfield report) is an inference. The lead to read that report (L-000171-1) is dead.
    - `dataset/m6doc`: page counts per split, which split `val2017` holds, and the note-subset label version are still open.
11. **Paper card for a dataset record.** `paper/doi-10-5281-zenodo-19348674` and `dataset/ocr-d-layout-gt-dta` describe the same Zenodo record (same DOI, same files). It is a paper/dataset pair like M6Doc's, but there is no paper behind it. Not merged. Owner: decide whether a Zenodo dataset record gets a paper card, or whether the paper card should be `dead` as a duplicate of the dataset card.

12. **AR / AP75 scorer for PubTables-1M rows.**
    - Only the reproduced detection rows (r-0729 AP75, r-0730 AR) name `detr/datasets/coco_eval.py` with pycocotools. The paper rows (Table 3 of arXiv 2110.00061) state no scorer and no AR detection limit.
    - Table Transformer's `coco_eval.py` wrapper has not been read (open on `metric/coco-ap75` and `metric/coco-ar`). Open lead L-000308 (`code/cocodataset-cocoapi`) does not cover it.
    - Why AP75 on DocLayNet val is not monotonic under class merging in E-B1-02 (11 classes 33.0, 5 classes 48.1, 1 class 40.0) is unexplained.
13. **Fixes from L-000456's verification (all left `found`).**
    - `dataset/icdar2007-page-segmentation-competition`: Smith 2009 says Antonacopoulos "provided" the Table 1 values, not that he computed them. Which tool version produced them is not stated.
    - `paper/doi-10-1109-icdar-2007-4377117`: the ICDAR2009 use of this framework is now sourced to the 2009 report. Whether the 2009 PRImA measure is this 2007 system unchanged is not stated.
    - `metric/coco-ap75`: six row ids were off by one (they pointed at AR rows); fixed.
    - `metric/coco-ar` and `paper/arxiv-1502.05082`: the Fig. 13 correlations of LM-LLDA (0.928) and Fast R-CNN without box regression (0.961) were swapped; fixed.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | Accepted proposals are hop 0-3. Two earlier ones are at hop 3, the limit (L-000074-2 and L-000074-4). L-000412 accepted one hop-0 `chase_refs` and one hop-1 download; L-000456 had no proposals. |
| Papers carded | ≤ 150 | 14 paper cards tagged B1 (9 shared with other blocks). With the 23 open `read_paper` leads: 37 (25 %). |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | About 55.6 GB held on Drive (28 %); breakdown below. No download since L-000209 (unchanged at L-000456). |
| GPU | ≤ 40 GPU-h total, ≤ 6 h per run | 0 GPU-h. E-B1-01, E-B1-02 and E-B1-03 ran on CPU (`resources/experiments.csv`, run notes). GPU runs on B1 datasets belong to the E-B2-* and E-B6-* experiments and are counted there (including the PaddleOCR-VL-1.5 DocLayNet run behind r-1929 to r-1931). |

Downloads held on Drive (sources: `resources/storage.csv` and the dataset cards):
- DocLayNet core: 30.01 GB
- M6Doc: 13.4 GB, plus a separate 4.03 GB test zip
- PubLayNet validation: 3.44 GB (the whole HF copy is 107.6 GB, now `measured` in `resources/storage.csv`; over the 50 GB per-dataset limit)
- DocBank annotations: 3.38 GB. With the page images DocBank is 54.3 GB, over the 50 GB per-dataset limit.
- D4LA: 1.39 GB
