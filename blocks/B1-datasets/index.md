# B1 Datasets and evaluation — index

**Status:** in progress (cards, downloads and runs exist ahead of the Phase 1 schedule) · **Scheduled:** Phase 1 (Jan-Mar 2027) · **Maintained by:** curator · **Last curate:** L-000209, 2026-12-19

## Scope

- Covers: Every layout dataset: classes, size, licence, splits, known label noise; how each metric is computed
- Datasets to start from: PubLayNet, DocBank, DocLayNet, M6Doc, D4LA
- Metrics: COCO mAP, mAP@0.5, per-class AP
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 9 | 8 | 1 | 0 | 0 |
| dataset | 13 | 10 | 3 | 0 | 0 |
| method | 0 | 0 | 0 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 8 | 6 | 2 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |
| **total** | **30** | **24** | **6** | **0** | **0** |

These are the cards whose `blocks` include B1. Most are shared with B0 or B2, and some with B3-B6. Methods evaluated on B1 datasets are carded under B2 or B0.

**Papers**
- `paper/arxiv-1405.0312`: Microsoft COCO, the origin of the COCO format and metric family. Found. L-000209 set scope `in`, for the format and metrics only.
- `paper/arxiv-2412.07626`: OmniDocBench. Found. The B1 seed L-000011 is still open; this card came from another lead.
- `paper/doi-10-1109-icdar-2009-271`: PRImA Layout Analysis Dataset (ICDAR 2009). Verified.
- `paper/doi-10-1109-icdar-2007-4377117`: Performance Analysis Framework (ICDAR 2007). Found.
- `paper/doi-10-1109-icdar-2009-275`: ICDAR2009 Page Segmentation Competition. Found.
- `paper/doi-10-1109-icdar-2011-282`: Scenario-driven performance evaluation (ICDAR 2011). Found.
- `paper/doi-10-1142-9789812830968-0030`: Guyon et al. 1997, Data Sets for OCR and DIU Research. Found.
- `paper/doi-10-1145-3355610`: DLA comprehensive survey (B0 seed). Found.
- `paper/arxiv-2410.21169`: Document Parsing Unveiled (B0 seed). Found.

**Datasets**
- Start datasets:
  - `dataset/publaynet`: found. The validation parquet is on Drive (E-B1-01 audit).
  - `dataset/docbank`: found. Only the annotations are on Drive. The split is by page, not by paper.
  - `dataset/d4la`: found. L-000209 checked it and removed 3 unsupported glosses (see Open questions).
  - No card yet: `dataset/doclaynet` (144 rows) and `dataset/m6doc` (20 rows; open lead L-000169).
- Other datasets:
  - `dataset/canonical-doclaynet`: found.
  - `dataset/pp-doclayout-dataset`: found.
  - `dataset/meshlayout-1m`: found. No public download.
  - `dataset/maurdor`: found. Written from a survey only.
- Classical and evaluation sets:
  - `dataset/prima-lad`: verified.
  - `dataset/uw-iii`: verified.
  - `dataset/uw-ii`: verified (L-000209).
  - `dataset/uw-i`: found. Checked by L-000209.
  - `dataset/icdar2003-page-segmentation-competition`: found.
  - `dataset/icdar2009-page-segmentation-competition`: found. Checked by L-000209.

**Metrics**
- Verified:
  - `metric/coco-map` (L-000209)
  - `metric/prima-measure`
- Found:
  - `metric/coco-ap50`
  - `metric/f-measure`
  - `metric/pageiou`
  - `metric/dots-ocr-layout-f1`
  - `metric/frequency-weighted-iou`
  - `metric/area-overlap-match-cost`

**Code:** none yet. L-000209 accepted two code leads at p2: `code/cocodataset-cocoapi` and `code/docling-project-docling-eval`.

**Slugs in B1-dataset result rows that have no card**

Datasets:
- `dataset/doclaynet`: 144 rows
- `dataset/icdar2007-page-segmentation-competition`: 107
- `dataset/m6doc`: 20
- `dataset/doclaynet-v2`: 2
- `dataset/hjdataset`: 1 (lead L-000015-6 accepted)
- `dataset/indicdlp`: 1 (lead find-2025-19 accepted)

Metrics:
- `metric/precision` and `metric/recall`: 20 rows each (open leads L-000171 and L-000172)
- `metric/coco-map-class-agnostic`: 18
- `metric/region-f1-iou50`: 10
- `metric/pixel-f1`: 10
- `metric/map-50`: 6
- `metric/label-issues-per-100-boxes`: 6
- `metric/pages-with-label-issue`: 5
- `metric/unstated`: 4
- `metric/success-rate`: 1
- `metric/coco-ap75` and `metric/coco-ar`: open leads L-000195 and L-000196

## Coverage (datasets × methods)

These are the rows of `results/results.csv` on a B1 dataset, counted on 2026-12-19. The file ends at r-1583, and L-000209 merged no new rows.

A dataset counts as B1 if either:
- its dataset card is tagged B1, or
- it is a layout benchmark slug with no card yet: `doclaynet`, `doclaynet-v2`, `m6doc`, `hjdataset`, `indicdlp`, `icdar2007-page-segmentation-competition`.

OmniDocBench rows are end-to-end parser scores, so they are counted under B6.

Rows: 564 (384 reported, 180 reproduced)

Deep-learning-era and PRImA datasets, by method:

| Dataset | Method | Reported | Reproduced | Metrics |
| --- | --- | ---: | ---: | --- |
| dataset/publaynet | method/doclayout-yolo | 1 | 0 | coco-map |
| dataset/publaynet | method/machine-judge-claude | 0 | 2 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/docbank | method/machine-judge-claude | 0 | 3 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/doclaynet | method/aryn-deformable-detr | 0 | 3 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/doclayout-yolo | 1 | 80 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/docling-heron | 8 | 3 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/hybridla | 5 | 0 | coco-map |
| dataset/doclaynet | method/machine-judge-claude | 0 | 2 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/doclaynet | method/mineru2-5 | 3 | 0 | pageiou |
| dataset/doclaynet | method/rtdetrv2 | 0 | 36 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet | method/yolo-doclaynet | 0 | 3 | coco-ap50, coco-map, coco-map-class-agnostic |
| dataset/doclaynet-v2 | method/docling-heron | 2 | 0 | coco-map |
| dataset/canonical-doclaynet | method/docling-heron | 2 | 0 | coco-map |
| dataset/m6doc | method/aryn-deformable-detr | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/doclayout-yolo | 1 | 4 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/docling-heron | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/hybridla | 5 | 0 | coco-map |
| dataset/m6doc | method/machine-judge-claude | 0 | 2 | label-issues-per-100-boxes, pages-with-label-issue |
| dataset/m6doc | method/rtdetrv2 | 0 | 2 | coco-map, coco-map-class-agnostic |
| dataset/m6doc | method/yolo-doclaynet | 0 | 2 | coco-map, coco-map-class-agnostic |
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

The classical sets are counted per dataset only. Their rows come from B0 papers, and many of their method and metric fields hold free text instead of slugs (Open questions 4).

| Dataset | Methods | Reported | Reproduced | Result ids |
| --- | ---: | ---: | ---: | --- |
| dataset/icdar2003-page-segmentation-competition | 3 | 18 | 0 | r-1100 to r-1117 |
| dataset/icdar2007-page-segmentation-competition | 9 | 107 | 0 | r-0983 to r-1099 |
| dataset/icdar2009-page-segmentation-competition | 7 | 50 | 0 | r-0933 to r-0982 |
| dataset/uw-i | 1 | 1 | 0 | r-0931 |
| dataset/uw-iii | 20 | 162 | 0 | r-0929 to r-1314 |
| dataset/maurdor | 1 | 1 | 0 | r-0928 |

Datasets where both reported and reproduced rows exist:
- **DocLayNet test, `method/docling-heron`: reproduced within tolerance.**
  - Our run: 68.9 pct (r-0189, released heron weights, input 640, score threshold 0, the model's 6 extra classes dropped).
  - Reported: 0.699 (r-0043, arXiv 2509.11720 Table 3, setting direct-th0).
  - Gap: 1.0 point.
- **DocLayNet test, `method/doclayout-yolo`: not a reproduction (different model versions).**
  - Our run: 76.28 (r-0191, released 2024 checkpoint, input 1120).
  - Reported: 82.3 (r-0035), for the 2026 version (YOLOv12-X + PALA, input 1600, MeshLayout-1M pre-training).
  - The 2024 paper (arXiv 2410.12628) is not read yet; open B2 leads L-000015-1 and L-000013-4 cover it.
- **D4LA and M6Doc test, `method/doclayout-yolo`: not comparable.**
  - Reported: r-0029 (72.4) and r-0030 (75.5), the 2026 version.
  - Ours: r-0612 and r-0600. These score the DocLayNet checkpoint zero-shot, with the classes mapped to DocLayNet's 11 (E-B2-03).

## Leads

- Open in the queue (B1):
  - Seeds: L-000008 (PubLayNet), L-000009 (DocLayNet), L-000010 (DocBank), L-000011 (OmniDocBench).
  - Card backlog: L-000169 (`dataset/m6doc`), L-000171 (`metric/precision`), L-000172 (`metric/recall`), L-000195 (`metric/coco-ap75`), L-000196 (`metric/coco-ar`).
- Done (B1): L-000153 (`metric/coco-ap50` and the COCO paper) and L-000156 (`metric/f-measure`).
- L-000209 ranked 26 inbox proposals: 24 accepted (1 at p1, 10 at p2, 13 at p3) and 2 dead. Decisions are in `leads/curated/L-000209.jsonl`; the log is `logs/curator/L-000209.md`.
- Legacy leads staged in `legacy/leads/B1/`: 0. B1 has 3 `seed-hint` rows in `legacy/mapping.csv`, attached to seeds L-000008, L-000009 and L-000010.
- Legacy document that bears on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/01_original_prompt/datasets_and_tools.md`.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

- The two finished B1 `read_paper` leads (L-000153 and L-000156) had no `params.legacy`; their scout logs say so. There are no `params.covers` entries to account for.
- The three seeds that carry legacy hints (L-000008, L-000009, L-000010) are still open.
- `legacy/mapping.csv` has **no** `action: hold` rows for B1. All 3 B1 rows are `seed-hint`.

## Open questions

1. **Disagreements > 1 point: none.**
   - L-000209 merged no rows: both B1 inbox files (L-000153 and L-000156) held only the header.
   - A scan of all 564 B1-dataset rows found no two rows that share method, dataset, split, metric, unit, conditions and kind and differ by more than 1 point.
2. **DocLayNet and M6Doc have no dataset card.**
   - Together they have 164 rows, and both are B1 start datasets.
   - Covered by open lead L-000169 (M6Doc) and open seed L-000009 (DocLayNet).
   - Their measured sizes and licences are recorded only in `resources/storage.csv`.
3. **DocBank split leakage.**
   - 88.0 % of the DocBank test pages come from papers that also have pages in train (E-B1-01; card `dataset/docbank`).
   - Read any DocBank number with this in mind.
4. **Free-text result fields, carried over from B0.**
   - 216 rows between r-0932 and r-1417, mostly `dataset/uw-iii`, hold free text instead of a slug in the method, dataset or metric column.
   - The B0 index lists them. Results are never rewritten.
   - Owner: decide whether to add slugs (new rows or a column rule).
5. **D4LA: three glosses had no support in their cited sources (L-000209 check).**
   - "business-document" pages
   - "tobacco-litigation" scans
   - PNG images and `json/map_info.json`. These were credited to ModelScope and the README; they come from the dataset agent's local copy.
   - All three were removed or reworded.
   - The provenance and rights of the RVL-CDIP / IIT-CDIP page images still need a primary source.
6. **Size of the ICDAR2009 PSC evaluation set.**
   - The competition report does not state it.
   - The 2011 framework paper's 23-document set was "also used" in the PSC. That does not show it was the whole evaluation set.
   - Card: `dataset/icdar2009-page-segmentation-competition`.
7. **UW-I source paper: one paper or two?**
   - Ha et al. 1995 cite "English Document Database Standard".
   - Haralick 1994 and Guyon et al. 1997 cite "CD-ROM Document Database Standard" (ICDAR 1993, pp. 478-483).
   - Lead L-000036-1 (accepted, p3) should settle whether these are one paper.
8. **COCO AP50 vs VOC AP.**
   - `metric/coco-ap50` leaves open how VOC AP is interpolated: 11-point or all-point, against COCO's 101 points.
   - Lead L-000153-1 (PASCAL VOC, accepted p2) answers it.
9. **Download leads expected to block. Each needs an owner decision under rule 7.5.**
   - MeshLayout-1M (L-000015-3): no public download found.
   - UW-III (L-000074-4): CD-ROM distribution only.
   - MAURDOR (L-000094-7): ELRA catalogue; terms not checked.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | Accepted proposals are hop 1-3. Two are at hop 3, the limit: L-000074-2 and L-000074-4. |
| Papers carded | ≤ 150 | 9 paper cards tagged B1 (7 shared with B0) |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | About 55.6 GB held on Drive (28 %); breakdown below |
| GPU | ≤ 40 GPU-h total, ≤ 6 h per run | 0 GPU-h. E-B1-01, E-B1-02 and E-B1-03 ran on CPU (`resources/experiments.csv`, run notes). GPU runs on B1 datasets belong to the E-B2-* experiments and are counted under B2. |

Downloads held on Drive (sources: `resources/storage.csv` and the dataset cards):
- DocLayNet core: 30.01 GB
- M6Doc: 13.4 GB, plus a separate 4.03 GB test zip
- PubLayNet validation: 3.44 GB
- DocBank annotations: 3.38 GB. With the page images DocBank is 54.3 GB, over the 50 GB per-dataset limit.
- D4LA: 1.39 GB
