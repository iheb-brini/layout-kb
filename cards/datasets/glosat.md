---
id: dataset/glosat
type: dataset
title: GloSAT Historical Measurement Table Dataset
aliases: ["GloSAT", "GloSAT table dataset", "glosat_table_dataset"]
blocks: [B5, B7]
status: verified
scope: in
sources:
  - url: https://eprints.soton.ac.uk/450279/1/GloSAT_HIPS2021_12_05_2021.pdf
    where: "s1. Introducing paper (paper/doi-10-1145-3476887-3476890), author-submitted version, 6 PDF pages, read in full via Wayback snapshot 20260410095126 (live URL HTTP 401 on 2026-12-19): abstract p.1; Sec. 2 p.2 (footnote 2); Sec. 3 and Table 1 p.3; Sec. 4 pp.3-4; Table 2 p.4; Eq. (1) and Table 3 p.5"
  - url: https://zenodo.org/records/5363457
    where: "s2. Zenodo record via API /api/records/5363457: published 2021-09-01, creators Middleton, Stuart E. and Juliusz Ziomek, licence id bsd-3-clause-attribution, description (images from UK Met Office, US NOAA, weatherrescue.org), files: datasets.zip 1,929,000,920 B md5 eaa0fc13767862b752604bb91210e98e; models.zip 3,271,985,790 B md5 170318fe6ebc0353c82e1cc1269540ec; LICENSE 2,044 B. Concept DOI 10.5281/zenodo.5363456. Fetched 2026-12-19."
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/README.md
    where: "s3. README at commit 5cb52d2 (2025-12-03): line 2 (CC BY 4.0 badge), lines 4-27 (description, Zenodo DOI, source table), line 88 (VOC CLASSES), lines 253-389 (Test folder layout and evaluation commands). Fetched 2026-12-19."
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/LICENSE
    where: "s4. LICENSE file at commit 5cb52d2: 'Copyright (c) 2021, University of Southampton', BSD-3-Clause-style text with an added clause 3 requiring acknowledgement of the University of Southampton and citation of the HIP-2021 paper in publications; covers 'software or data'. Fetched 2026-12-19."
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/dla/src/eval_ICDAR_wF1.py
    where: "s5. Weighted-F1 evaluation script at commit 5cb52d2, lines 41-63 (calculate_scores), 65-73 (arguments gt, output), 75-119 (loop over IoU {0.6,0.7,0.8,0.9})"
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/dla/src/eval_rows_n_cols_only.py
    where: "s6. Row/col evaluation script at commit 5cb52d2, line 71 (--IoU_threshold, type float, no default), line 86 (PROXIMITY_FACTOR = 5), lines 118-145 (row/col bands and IoU matching), line 178 (row F1, col F1)"
  - url: results/results.csv
    where: "s7. Rows with dataset = dataset/glosat, read 2026-12-19: r-0249..r-0284 (36 rows, all kind reproduced, method/table-transformer), run folders runs/20261129-experimenter-tatr-*-glosat; re-read by curator L-000416 on 2026-12-19: 57 rows in total, the 36 above plus 21 reported rows r-1547..r-1562 and r-1579..r-1583; conditions of r-0267 (test-257, grid overlaps and holes, 125 structure objects)"
links: [paper/doi-10-1145-3476887-3476890, method/cascadetabnet, method/glosat-dbscan-postprocessing, method/table-transformer, metric/ctdar-weighted-f1, metric/glosat-row-f1, metric/glosat-col-f1, metric/glosat-table-f1-iou-50, metric/coco-map, metric/coco-ap50, metric/grits-top, metric/grits-loc, dataset/ctdar-2019, code/stuartemiddleton-glosat-table-dataset]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- 500 scanned, manually annotated page images of measurement tables from meteorological logbooks (land stations and ship logs), built for table structure recognition in historical data rescue (abstract p.1) [s1]
- Sampled from nine archive sources with a maximum variation strategy over page style, table style and period (Sec. 3 pp.2-3; Table 1 p.3) [s1]
- Annotates full tables and cells plus headings, headers, table bodies and coarse segmentation cells (groups of cells separated by ink ruling lines or whitespace) (abstract p.1; Figs. 2-3 p.2) [s1]
- Part of the GloSAT project, funded by NERC grant NE/S015604/1 (Acknowledgments p.5) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Meteorological measurement logbooks: land-station journals and ship logs; printed or mixed (printed + handwritten) pages; bordered, semi-bordered and borderless tables | [s1] |
| Sources (images / tables / headers) | 20cr_DWR_MO 24/31/31; 20cr_DWR_NOAA 24/24/24; 20cr_Kubota 24/28/28; 20cr_Natal_Witness 26/26/26; Ben Nevis 97/137/82; DWR 93/139/139; WesTech Rodgers 82/164/82; WR_10_years 97/129/129; WR_Devon_Extern 33/33/33 | [s1] [s3] |
| Periods | 1830s to 1970s by source (Table 1) | [s1] |
| Pages (train/val/test) | 500 images; 371 train / no val / 129 test (75% / 25%) | [s1] |
| Instances | 710 full tables, 573 headers; 35,555 individual cells | [s1] |
| Classes (exact list) | VOC classes `table_body`, `cell`, `full_table`, `header`, `heading` | [s3] |
| Cell versions | Two annotation sets: individual ("Fine") cells and coarse segmentation ("Coarse") cells | [s1] [s3] |
| Annotation format | VOC2007 XML (all classes) and ICDAR 2019 cTDaR XML (table and cell regions inside the table only) | [s1] |
| Annotation tools | Grids drawn in TTruth, adjusted and labelled in Transkribus, exported as VOC2007, converted to ICDAR XML by script | [s1] |
| Image provenance | UK Met Office, US NOAA, weatherrescue.org (University of Reading), "with permission" | [s2] [s3] |
| Licence | Conflicting statements: paper "BSD open source license"; LICENSE file BSD-3-Clause text plus an attribution-and-citation clause, covering software and data; Zenodo licence id `bsd-3-clause-attribution`; README badge "CC BY 4.0" | [s1] [s2] [s3] [s4] |
| Access | Direct download from Zenodo, no login | [s2] |
| Download URL(s) and size | https://zenodo.org/records/5363457: `datasets.zip` 1,929,000,920 B (md5 eaa0fc13767862b752604bb91210e98e); `models.zip` (paper checkpoints) 3,271,985,790 B (md5 170318fe6ebc0353c82e1cc1269540ec) | [s2] |
| Official metric + eval script | Cells: cTDaR-19 weighted average F1 over IoU {0.6, 0.7, 0.8, 0.9} (`dla/src/eval_ICDAR_wF1.py`); rows/cols: row F1 and col F1 (`dla/src/eval_rows_n_cols_only.py`); table detection in README: `dla/src/eval_ICDAR.py --IoU_threshold 0.1` | [s1] [s3] [s5] [s6] |
| Test folder layout | `Test/JPEGImages`, `Test/Coarse/ICDAR`, `Test/Fine/ICDAR`, `Test/{Coarse,Fine}/VOC_without_headercells` | [s3] |

## Known issues (label noise, overlaps, leakage)

- Strong class imbalance: 35,555 individual cells vs 710 full tables; the authors give it as the reason joint table+cell training failed (Sec. 4 p.4) [s1]
- Page style and table type are correlated (mixed pages tend to be bordered), so per-style results are confounded (Sec. 6 p.5) [s1]
- Licence is stated three different ways (BSD, BSD-3-Clause with attribution clause, CC BY 4.0); see Facts [s1] [s3] [s4]
- `eval_ICDAR_wF1.py` keeps cell TP/FP/FN counters across the four IoU levels instead of resetting them, matches any output above threshold (not one-to-one), and declares arguments as `gt output` while the README passes the result folder first (lines 65-119 of the script; README lines 332, 343) [s3] [s5]
- `eval_rows_n_cols_only.py` matches rows/cols as bands of half-width (table height or width)/(n+2)/5 by IoU > `--IoU_threshold` (no default in the script; the README commands pass 0.5), not the "d pixels" rule in the paper text (script lines 71, 86, 118-145; paper p.5; README lines 334, 345) [s1] [s3] [s6]
- Found during our runs: test page test-257 has no Fine annotation; 24 Fine test tables have grid overlaps and 22 have holes when the grid is rebuilt from geometry; 25 tables need more than 125 structure objects (r-0267 conditions) [s7]

## Reported results

- Introducing paper, Table 2 and Table 3: CascadeTabNet and CascadeTabNet + DBSCAN post-processing, wF1 / row F1 / col F1 on GloSAT coarse and individual cells; see `paper/doi-10-1145-3476887-3476890` and results/results.csv r-1547 to r-1554, r-1555 to r-1562 and r-1579 to r-1583 (GloSAT rows; merged by curator L-000208) [s1] [s7]

## Reproduced results (our runs)

- 36 reproduced rows, all `method/table-transformer` on the official Test folder [s7]
- Detection, zero-shot PubTables-1M weights: r-0249 (coco-map), r-0250 (coco-ap50), r-0251 (glosat-table-f1-iou-50) [s7]
- Detection, fine-tuned on GloSAT Train: r-0252, r-0253, r-0254 [s7]
- Structure, zero-shot v1.0: r-0255..r-0260; v1.1-All: r-0261..r-0266; v1.1-Pub: r-0267..r-0272; v1.1-Fin: r-0273..r-0278 (each: Fine and Coarse cells × grits-top, grits-loc, ctdar-weighted-f1) [s7]
- Structure, fine-tuned from v1.1-All: r-0279..r-0284 [s7]
- None of these rows uses the paper's exact setting (CascadeTabNet), so they are not comparable to the reported rows one to one [s1] [s7]

## Local copy (dataset agent fills)

Not filled by the scout. The experimenter runs above used `datasets.zip` from the Zenodo record; a download_dataset lead (L-000157-1) asks the dataset agent to record path, checksums and stats.

## Open questions

- Which licence governs: BSD-3-Clause with attribution (LICENSE, Zenodo) or CC BY 4.0 (README badge)? Owner decision before anything goes into probe/.
- The Zenodo description mentions caption annotations; the README VOC class list has no caption class. Unclear which XML label holds captions.
- Whether the published ACM version changes any count or number from the submitted version read here.
