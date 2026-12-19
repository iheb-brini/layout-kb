---
id: metric/ctdar-weighted-f1
type: metric
title: "cTDaR weighted average F1 (WAvg. F1)"
aliases: ["WAvg. F1", "weighted average F1", "Weighted Average F1 Score", "wF1", "cTDaR-19 weighted F1"]
blocks: [B5]
status: found
scope: in
sources:
  - url: https://cndplab-founder.github.io/cTDaR2019/evaluation.html
    where: "s1. Official ICDAR 2019 cTDaR competition site, page 'Evaluation' (fetched 2026-12-19, read in full): item (i) 'Metric for table region detection task'; item (ii) 'Metric for table recognition task'; closing paragraph with the WAvg. F1 formula; References [1]-[2]"
  - url: https://cndplab-founder.github.io/cTDaR2019/tasks.html
    where: "s2. Official cTDaR 2019 site, page 'Tasks' (fetched 2026-12-19): 'Task Description' (tracks A, B.1, B.2; ground-truth XML format); 'Important Note' (cell region = content convex hull for modern, cell boundary for historical)"
  - url: https://github.com/cndplab-founder/ctdar_measurement_tool/tree/738456d3164a838ffaeefe7d1b5e64f3a4368a0e
    where: "s3. Official evaluation tool linked from s1, commit 738456d (2019-05-24): eval.py lines 88-99 (IoU loop 0.6-0.9), 129-150 (evaluate_result_reg), 153-221 (evaluate_result_str, table IoU 0.8); evaluate.py lines 113-189 (P, R, F1 per IoU, micro-summed over files), 146-148 (gt file filter); data_structure.py lines 24-38 (compute_poly_iou with shapely), 425-436 (find_cell_mapping); readme.txt; no LICENSE file, GitHub API licence null"
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/dla/src/eval_ICDAR_wF1.py
    where: "s4. GloSAT re-implementation used for the reproduced rows, commit 5cb52d2: lines 25-39 (axis-aligned box IoU), 41-63 (calculate_scores), 65-73 (arguments gt, output), 75-80 (counters initialised once; thresholds as a set), 82-119 (loop over thresholds, weighted sum, final print)"
  - url: https://eprints.soton.ac.uk/450279/1/GloSAT_HIPS2021_12_05_2021.pdf
    where: "s5. GloSAT HIP-2021 paper (paper/doi-10-1145-3476887-3476890), Table 2 p.4 and Table 3 p.5, as located in the source field of each reported row; not re-read by this lead (HTTP 401 on 2026-12-19); read in full by lead L-000157"
links: [dataset/ctdar-2019, dataset/glosat, paper/doi-10-1145-3476887-3476890, method/table-transformer, method/cascadetabnet, method/glosat-dbscan-postprocessing, code/stuartemiddleton-glosat-table-dataset]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Final ranking score of the ICDAR 2019 cTDaR competition, computed "of the whole dataset for each track" (Evaluation page, closing paragraph) [s1]
- WAvg. F1 = sum over i=1..4 of (IoU_i × F1@IoU_i) / sum over i=1..4 of IoU_i, with IoU_i in {0.6, 0.7, 0.8, 0.9} (closing paragraph, formula) [s1]
- So WAvg. F1 = (0.6·F1@0.6 + 0.7·F1@0.7 + 0.8·F1@0.8 + 0.9·F1@0.9) / 3.0; the organisers weight by the threshold because "results with higher IoUs are more important" (closing paragraph) [s1]
- F1 is the harmonic mean of precision and recall at each threshold (item i) [s1]
- Track A (table detection): a detected table polygon counts as correct if IoU(GT polygon, detected polygon) passes the threshold; IoU = area(GTP ∩ DTP) / area(GTP ∪ DTP) (item i) [s1]
- Track B (table recognition, B.1 table region given, B.2 not given): F1 is over cell adjacency relations, "inspired by Gobel's method" (ICDAR 2013 table competition) (item ii; Tasks page) [s1] [s2]
- Track B procedure: align each GT cell to a predicted cell with IoU > σ, build the horizontal and vertical nearest-neighbour adjacency relations of the valid cells, compare the relation lists by precision and recall; blank cells get no relations (item ii) [s1]
- Cells are polygons; for modern documents a cell is the convex hull of its content, for historical documents the cell boundary (Tasks page, 'Important Note') [s2]

## Reference implementation

- Official tool: `python evaluate.py -trackA|-trackB1|-trackB2 <result>.tar.gz`; needs numpy and shapely (readme.txt) [s3]
- `eval.gene_ret_lst` loops over IoU 0.6, 0.7, 0.8, 0.9 and stores TP, GT total and result total per file (eval.py lines 88-99) [s3]
- Track A: greedy first-match of each GT table to a remaining result table with polygon IoU >= threshold (eval.py lines 129-150) [s3]
- Track B: tables are paired at a fixed table IoU >= 0.8; cells are mapped GT-to-result at IoU >= threshold, first match wins; a result relation is correct if it equals a mapped GT relation; relations of unmatched tables count in the totals (eval.py lines 153-221; data_structure.py lines 425-436) [s3]
- Polygon IoU uses shapely `Polygon(...).buffer(0)` on integer coordinates (data_structure.py lines 24-38) [s3]
- `evaluate.py` sums TP, GT and result counts over all files, then prints precision, recall and F1 per threshold (micro-average) (evaluate.py lines 113-189) [s3]

## Known pitfalls

- The official tool prints P/R/F1 at each of the four thresholds but contains no code for the weighted average; WAvg. F1 must be computed by hand from the printed F1 values (evaluate.py lines 160-189; no other weighting code in eval.py, evaluate.py, data_structure.py) [s3]
- Threshold comparison: the Evaluation page writes cell alignment as IoU > σ, the official tool uses >= (Evaluation page item ii; eval.py line 141, data_structure.py line 429) [s1] [s3]
- The official tool's file filter `file.split(".") != "xml"` compares a list with a string, so it is always true, and it removes items from the list while iterating over it; GT files with no result file may therefore be partly dropped from the recall denominator (evaluate.py lines 146-152) [s3]
- The official repository has no licence file and GitHub reports no licence (repo root; GitHub API, checked 2026-12-19) [s3]
- The GloSAT re-implementation (`eval_ICDAR_wF1.py`) is a different metric: it matches cells directly by axis-aligned box IoU and does not use adjacency relations, blank-cell rules or table pairing (lines 25-63, 82-112) [s4]
- In that script, cell TP/FP/FN counters are set once before the threshold loop and never reset, so the F1 at each threshold is computed on counts accumulated over earlier thresholds (lines 75-82, 104-117) [s4]
- In that script, matching is strict IoU > threshold, one GT cell may be matched by several outputs (extra matches are not counted as false positives), and the arguments are positional `gt output` (lines 41-73) [s4]
- In that script, the four thresholds are held in a Python set and looped over in set order, which the language does not specify; with the cumulative counters above, the score depends on that order (lines 80, 82) [s4]
- Numbers from the official tool (adjacency relations) and from the GloSAT script (cell boxes) are not comparable even though both are named weighted average F1 (s3 eval.py lines 153-221 vs s4 lines 41-63) [s3] [s4]

## Datasets that use it

- cTDaR 2019 tracks A, B.1 and B.2 (modern and archival documents) as the competition ranking score (Evaluation page; Tasks page) [s1] [s2]
- GloSAT cell-structure evaluation via `eval_ICDAR_wF1.py` (script header lines 1-15, 118-119) [s4]

## Results in this knowledge base

- Reproduced (all GloSAT, `eval_ICDAR_wF1.py` at 5cb52d2, i.e. the GloSAT cell-box view, not the official adjacency metric): r-0257, r-0260 (TATR v1.0), r-0263, r-0266 (v1.1-All), r-0269, r-0272 (v1.1-Pub), r-0275, r-0278 (v1.1-Fin), r-0281, r-0284 (v1.1-All fine-tuned on GloSAT); Fine and Coarse cells; see results/results.csv rows and their run folders [s4]
- Reported (GloSAT paper Table 2/3, GloSAT and cTDaR19 B1/B2): r-1547 to r-1549, r-1552, r-1555 to r-1557, r-1560, r-1563 to r-1565, r-1568, r-1571 to r-1573, r-1576, r-1579 to r-1583; sources and locations are in each row (paper/doi-10-1145-3476887-3476890) [s5]

## Open questions

- The competition paper (Gao et al., ICDAR 2019, DOI 10.1109/ICDAR.2019.00243) has no open full text (OpenAlex and Unpaywall: closed); whether it states the formula or tie rules differently from the website is unchecked; papers/inbox/L-000188.csv reports needs-owner [s1]
- How the organisers computed the published competition rankings (by hand from the tool output, or with another script) is not stated on the Evaluation page or in the tool [s1] [s3]
