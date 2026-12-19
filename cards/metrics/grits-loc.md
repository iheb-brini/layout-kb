---
id: metric/grits-loc
type: metric
title: "GriTS-Loc (grid table similarity, cell location)"
aliases: ["GriTS_Loc", "GriTSLoc", "GriTS-Loc", "grits_loc", "grid table similarity for cell location"]
blocks: [B5]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s1: GriTS paper, arXiv PDF v3 (23 May 2023; data/papers/arxiv-2203.12555.pdf, sha256 324a7eb1...d438a), read in full 2026-12-19: Sec. 3.1-3.3, Eqs. (1)-(6), pp. 6-8; Fig. 2(d) and caption, p. 8"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s2: same PDF, Sec. 2.1 'Subtask/property', pp. 3-4; Table 1, p. 3; Sec. 3 property list (1-5), pp. 5-6"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s3: same PDF, Sec. 3.4 'Factored 2D-MSS algorithm' and Sec. 3.5 'Approximation bounds', pp. 8-9; Table 2, p. 10"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s4: same PDF, Sec. 4, pp. 10-13; Fig. 4 and Fig. 5 (44,381 PubTables-1M test tables without spanning cells)"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/grits.py
    where: "s5: src/grits.py at commit 16d124f: compute_fscore lines 13-36; factored_2dmss lines 166-214 (lower bound = returned fscore, upper bound line 202-203); iou lines 225-236; cells_to_grid lines 239-258; output_to_dilatedbbox_grid lines 340-370 (docstring 341-350); grits_loc lines 391-397"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/eval.py
    where: "s6: src/eval.py at commit 16d124f: compute_metrics lines 266-299 (grits_loc on cells_to_grid(..., key='bbox') of GT and predicted cells), lines 313-320 (grits_rawloc on dilated boxes), num_spanning_cells line 339, compute_metrics_summary lines 394-423 (mean per table over simple / complex / all)"
  - url: https://pymupdf.readthedocs.io/en/latest/rect.html
    where: "s7: PyMuPDF Rect docs, 'include_rect' (smallest rectangle containing both) and 'intersect' entries, read 2026-12-19"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s8: PubTables-1M paper, Sec. 5, Eq. (1), p. 7 (cites GriTS as ref. [19]); Table 4, p. 8 (column 'GriTSLoc'); Sec. 5 text after Table 4, p. 8"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s9: README at commit 16d124f: line 21 (GriTS paper accepted at ICDAR 2023), lines 239-242 (GriTS in structure evaluation), TATR-v1.0 results table with GriTS_Loc column (header line 155), test split of 93,834 XML files (line 191)"
  - url: results/results.csv
    where: "s10: rows with metric = metric/grits-loc, read 2026-12-19: reported r-0703, r-0708, r-0713, r-0725, r-1505, r-1510, r-1515, r-1520, r-1525, r-1530, r-1535, r-1540, r-1545; reproduced r-0256, r-0259, r-0262, r-0265, r-0268, r-0271, r-0274, r-0277, r-0280, r-0283, r-0738, r-0743, r-0748"
  - url: runs/20261217-experimenter-table-transformer-pubtables-structure/notes.md
    where: "s11: lines 14-24 (TSR metrics on a 20,000-table seeded subset; GriTS_Loc all 0.9792, simple 0.9922, complex 0.9675), lines 29-34 (comparison with paper Table 4 and README)"
  - url: runs/20261129-experimenter-tatr-str-v1.0-glosat/notes.md
    where: "s12: line 7 (GT table crops; GloSAT cell boxes with the grid rebuilt from geometry, edge tolerance 15 px), line 10 (GriTS_Loc Fine 0.2510, Coarse 0.3153), line 20 (repository main.py cross-check GriTS_Loc 0.2553)"
links: [paper/arxiv-2203.12555, paper/arxiv-2110.00061, metric/grits-top, metric/grits-con, metric/teds, method/table-transformer, method/faster-rcnn, dataset/pubtables-1m, dataset/glosat, code/microsoft-table-transformer]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Primary source: Smock, Pesala, Abraham, "GriTS: Grid table similarity metric for table structure recognition", arXiv 2203.12555 (v3, 23 May 2023), the paper that defines GriTS_Top, GriTS_Con and GriTS_Loc (Sec. 3.3, p. 7) [s1]
The repository README states the paper was accepted at ICDAR 2023 (line 21) [s9]

## Definition

- GriTS_Loc scores table structure recognition as cell location recognition: the layout of cells plus the absolute coordinates of each cell within the document (Sec. 2.1, item 3, p. 4) [s2]
- A table is represented as the matrix of its grid cells: exactly one grid cell at each row-column intersection; a spanning cell fills every grid cell it covers (Sec. 3.1, p. 6) [s1]
- For GriTS_Loc, entry A[i,j] is the bounding box of the cell at row i, column j, and the similarity f between two entries is their IoU (Sec. 3.3, p. 7; Fig. 2(d), p. 8) [s1]
- General form, as text: GriTS_f(A, B) = 2 * sum_{i,j} f(Ã[i,j], B̃[i,j]) / (|A| + |B|), where Ã and B̃ are the 2D most similar substructures of A and B, and |M| = m * n for an m x n matrix (Eqs. (5)-(6), p. 7) [s1]
- A substructure keeps a subsequence of the rows and a subsequence of the columns of a matrix, so the relative order of the matched rows and columns is preserved (Sec. 3.1, p. 6) [s1]
- With A the ground truth and B the prediction: GriTS-Rec = sum f / |A| and GriTS-Prec = sum f / |B|; GriTS is then their F-score (Sec. 3.3, p. 7) [s1]
- Each matched grid cell gets partial credit in [0, 1] (its IoU), not a binary match (Table 1, p. 3) [s2]
- Range 0 to 1, higher is better (Eq. (3) constraint 0 ≤ f ≤ 1, p. 7) [s1]

## How the 2D-MSS is computed

- The exact problem generalises 2D-LCS, which is NP-hard; the paper uses a heuristic, Factored 2D-MSS, that aligns rows and columns separately (Sec. 3.4, pp. 8-9) [s3]
- Nested dynamic programming: an inner DP aligns the grid cells of every pair of GT and predicted rows; an outer DP aligns the row sequences using those pairwise scores; the same is run for columns; cost O(|A| · |B|) (Sec. 3.4, p. 9) [s3]
- The result is a valid substructure, so its score is a lower bound on the true similarity; the lower of the row-only and column-only optimum is an upper bound (Sec. 3.5, p. 9) [s3]
- GriTS is defined as the lower bound; the upper bound may be reported to show uncertainty (Sec. 3.5, p. 9) [s3]
- The paper measures the gap only for GriTS_Con: at most 0.0005 on the PubTables-1M test set (Table 2, p. 10); no gap is reported for GriTS_Loc [s3]

## Reference implementation

- `grits_loc(true_bbox_grid, pred_bbox_grid)` calls `factored_2dmss(..., reward_function=iou)` and returns (fscore, precision, recall, upper_bound) (grits.py lines 391-397, 166-214) [s5]
- GriTS_Top uses the same IoU reward, but on relative-span boxes in grid units, not on page coordinates (grits.py lines 373-388) [s5]
- The matrices come from `cells_to_grid(cells, key='bbox')`: each cell's bbox is copied into every grid position in its row_nums x column_nums (grits.py lines 239-258) [s5]
- In evaluation, GT cells and post-processed predicted cells are both turned into bbox grids and scored per table (eval.py lines 266-299) [s6]
- The dataset score is the plain mean of per-table GriTS_Loc, reported for simple tables (no spanning cell), complex tables (at least one), and all tables (eval.py lines 339, 394-423) [s6]
- F-score conventions: precision = 1 with no predicted cells, recall = 1 with no true cells, F = 0 if both precision and recall are 0 (grits.py lines 13-36) [s5]

## Known pitfalls

- The `iou` function divides the intersection area by the area of `Rect(bbox1).include_rect(bbox2)` (grits.py lines 229-235) [s5]
- PyMuPDF documents `include_rect` as the smallest rectangle containing both rectangles, not their union, so this reward differs from standard IoU for boxes that are not aligned (Rect docs) [s5][s7]
- Cell location means the absolute coordinates of each cell within the document (Sec. 2.1, p. 4) [s2]
- A second variant, GriTS_RawLoc, scores the raw dilated boxes the TATR model is trained on; the code says it is "probably not very useful for model comparison" (grits.py lines 341-350; eval.py lines 313-320) [s5][s6]
- Not every TSR method outputs cell locations, so GriTS_Loc cannot be computed for all of them (Sec. 2.1, p. 4) [s2]
- The PubTables-1M paper writes the content metric as "GriTSCont"; the location metric is "GriTSLoc" in both papers (PubTables-1M Table 4, p. 8; GriTS Table 1, p. 3) [s8][s2]
- Under randomly removed rows or columns, the paper reports GriTS_Loc gives rows and columns equal weight and that its recall and precision track the fraction of rows or columns kept (Sec. 4, Figs. 4-5, pp. 11-13) [s4]

## Which datasets use it

- PubTables-1M test set: Table 4 of the PubTables-1M paper reports GriTSLoc for DETR, DETR-NC and Faster R-CNN on simple, complex and all tables (Table 4, p. 8) [s8]
- In this repository it is also computed on GloSAT with GT cell boxes, as an experiment-specific protocol (notes line 7) [s12]

## Reported results

- PubTables-1M paper, Table 4, canonical test data, DETR: r-0703 (simple), r-0708 (complex), r-0713 (all) [s10][s8]
- PubTables-1M paper, Table 4, DETR-NC: r-1505, r-1510, r-1515 (non-canonical GT) and r-1520, r-1525, r-1530 (canonical GT) [s10][s8]
- PubTables-1M paper, Table 4, Faster R-CNN, canonical GT: r-1535, r-1540, r-1545 [s10][s8]
- TATR-v1.0 README row, all 93,834 test tables: r-0725 [s10][s9]
- The GriTS paper itself reports no GriTS_Loc value; GriTS_Loc appears only in the curves of Figs. 4-5 (pp. 12-13) [s4]

## Reproduced results

- PubTables-1M test, released TATR-v1.0 structure weights, 20,000-table seeded subset: r-0738 (simple 0.9922), r-0743 (complex 0.9675), r-0748 (all 0.9792); reported Table 4: 0.9922 / 0.9654 / 0.9781 (notes lines 14-24) [s10][s11]
- GloSAT test, TATR structure on GT table crops, Fine and Coarse cells: r-0256, r-0259 (v1.0 zero-shot), r-0262, r-0265 (v1.1-All), r-0268, r-0271 (v1.1-Pub), r-0274, r-0277 (v1.1-Fin), r-0280, r-0283 (v1.1-All fine-tuned on GloSAT) [s10]
- On GloSAT the GT grid is rebuilt from cell geometry (edge tolerance 15 px); the repository `main.py` cross-check gave 0.2553 against 0.2510 from the run's own scorer (Fine, v1.0) (notes lines 7, 20) [s12]

## Open questions

- Whether any other paper uses true area-union IoU for GriTS_Loc, which would make its values not directly comparable with TATR's `src/grits.py`, is not checked.
- Not stated in any source: that GT and predicted boxes must share a coordinate frame, and how much GriTS_Loc depends on how tightly cell boxes are drawn (curator L-000413 moved this from Known pitfalls; it was an inference).
- The size of the lower/upper-bound gap for GriTS_Loc (as opposed to GriTS_Con, Table 2) is not reported in the paper; the repository returns `grits_loc_upper_bound`, so it could be measured from a run.
