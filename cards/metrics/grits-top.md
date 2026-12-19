---
id: metric/grits-top
type: metric
title: "GriTS-Top (grid table similarity, cell topology)"
aliases: ["GriTS_Top", "GriTSTop", "GriTS-Top", "grits_top", "grid table similarity for cell topology"]
blocks: [B5]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s1: GriTS paper, arXiv PDF v3 (23 May 2023; data/papers/arxiv-2203.12555.pdf, sha256 324a7eb1...d438a), read in full 2026-12-19: Sec. 3.1-3.3, Eqs. (1)-(6), pp. 6-8; Fig. 2(c) and caption, p. 8"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s2: same PDF, Sec. 2.1 'Subtask/property', pp. 3-4; Table 1, p. 3; Sec. 3 property list (1-5), pp. 5-6"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s3: same PDF, Sec. 3.4 'Factored 2D-MSS algorithm' and Sec. 3.5 'Approximation bounds', pp. 8-9; Table 2, p. 10"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s4: same PDF, Sec. 4, pp. 10-13; Fig. 4 and Fig. 5 (44,381 PubTables-1M test tables without spanning cells)"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/grits.py
    where: "s5: src/grits.py at commit 16d124f: compute_fscore lines 13-36; factored_2dmss lines 166-214 (upper bound lines 202-203); iou lines 225-236; cells_to_relspan_grid lines 261-285; grits_top lines 373-388 (docstring 374-385); grits_from_html lines 466-497"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/eval.py
    where: "s6: src/eval.py at commit 16d124f: compute_metrics lines 266-292 (grits_top on cells_to_relspan_grid of GT and predicted cells), num_spanning_cells line 339, compute_metrics_summary lines 394-423 (mean per table over simple / complex / all)"
  - url: https://pymupdf.readthedocs.io/en/latest/rect.html
    where: "s7: PyMuPDF Rect docs, 'include_rect' (smallest rectangle containing both) and 'intersect' entries, read 2026-12-19"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s8: PubTables-1M paper, Sec. 5, Eq. (1), p. 7 (cites GriTS as ref. [19]); Sec. 5 text after Table 4, p. 8 (GriTSTop measures cell topology recognition); Table 4, p. 8 (column 'GriTSTop')"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s9: README at commit 16d124f: line 21 (GriTS paper accepted at ICDAR 2023), lines 237-242 (GriTS in structure evaluation; 'cell topology alone'), TSR results table header line 153 (GriTS_Top column), TATR-v1.0 row lines 161-170"
  - url: results/results.csv
    where: "s10: rows with metric = metric/grits-top, read 2026-12-19: reported r-0701, r-0706, r-0711, r-0723, r-1503, r-1508, r-1513, r-1518, r-1523, r-1528, r-1533, r-1538, r-1543; reproduced r-0255, r-0258, r-0261, r-0264, r-0267, r-0270, r-0273, r-0276, r-0279, r-0282, r-0736, r-0741, r-0746"
  - url: runs/20261217-experimenter-table-transformer-pubtables-structure/notes.md
    where: "s11: lines 14-24 (TSR metrics on a 20,000-table seeded subset; GriTS_Top all 0.9853, simple 0.9949, complex 0.9765; paper Table 4 and README columns)"
  - url: runs/20261129-experimenter-tatr-str-v1.0-glosat/notes.md
    where: "s12: line 7 (GT table crops; GloSAT cell boxes with the grid rebuilt from geometry, edge tolerance 15 px), line 10 (GriTS_Top Fine 0.5806, precision 0.890, recall 0.515; Coarse 0.6859), line 20 (repository main.py cross-check GriTS_Top 0.5750), line 21 (precision much higher than recall)"
links: [paper/arxiv-2203.12555, paper/arxiv-2110.00061, metric/grits-loc, metric/grits-con, metric/teds, metric/teds-s, method/table-transformer, method/faster-rcnn, dataset/pubtables-1m, dataset/glosat, code/microsoft-table-transformer]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Primary source: Smock, Pesala, Abraham, "GriTS: Grid table similarity metric for table structure recognition", arXiv 2203.12555 (v3, 23 May 2023), the paper that defines GriTS_Top, GriTS_Con and GriTS_Loc (Sec. 3.3, p. 7) [s1]
The repository README states the paper was accepted at ICDAR 2023 (line 21) [s9]

## Definition

- GriTS_Top scores table structure recognition as cell topology recognition: the rows and columns each cell occupies over the 2D grid, i.e. its rowspan and colspan (Sec. 2.1, item 1, p. 3-4) [s2]
- It is independent of OCR and applies to every TSR method, but it is not anchored to cell text or cell location, so the authors call it "necessary but not sufficient" (Sec. 2.1, p. 4) [s2]
- A table is represented as the matrix of its grid cells: exactly one grid cell at each row-column intersection; a spanning cell fills every grid cell it covers (Sec. 3.1, p. 6) [s1]
- For the cell at row i, column j, with rowspan α, colspan β, minimum row ρ and minimum column θ, entry A[i,j] is the box [θ − j, ρ − i, θ − j + β, ρ − i + α] in grid-cell units (Sec. 3.3, p. 8) [s1]
- For a cell with rowspan 1 and colspan 1 this box is [0, 0, 1, 1] (Sec. 3.3, p. 8; Fig. 2(c), p. 8) [s1]
- The similarity f between two entries is IoU, the same function as GriTS_Loc but on these relative-span boxes (Sec. 3.3, p. 8; Table 1, p. 3) [s1][s2]
- General form, as text: GriTS_f(A, B) = 2 * sum_{i,j} f(Ã[i,j], B̃[i,j]) / (|A| + |B|), where Ã and B̃ are the 2D most similar substructures of A and B, and |M| = m * n for an m x n matrix (Eqs. (5)-(6), p. 7) [s1]
- A substructure keeps a subsequence of the rows and a subsequence of the columns of a matrix, so the relative order of matched rows and columns is preserved (Sec. 3.1, p. 6) [s1]
- With A the ground truth and B the prediction: GriTS-Rec = sum f / |A| and GriTS-Prec = sum f / |B|; GriTS is the F-score form of the two (Sec. 3.3, p. 7) [s1]
- Each matched grid cell gets partial credit in [0, 1] (its IoU), not a binary match (Table 1, p. 3) [s2]
- Range 0 to 1, higher is better (Eq. (3) constraint 0 ≤ f ≤ 1, p. 7) [s1]

## How the 2D-MSS is computed

- The exact problem generalises 2D-LCS, which is NP-hard; the paper uses a heuristic, Factored 2D-MSS, that aligns rows and columns separately (Sec. 3.4, pp. 8-9) [s3]
- Nested dynamic programming: an inner DP aligns the grid cells of every pair of GT and predicted rows; an outer DP aligns the row sequences using those pairwise scores; the same is run for columns; cost O(|A| · |B|) (Sec. 3.4, p. 9) [s3]
- The result is a valid substructure, so its score is a lower bound on the true similarity; the lower of the row-only and column-only optimum gives an upper bound (Sec. 3.5, p. 9) [s3]
- GriTS is defined as the lower bound; the upper bound may be reported to show uncertainty (Sec. 3.5, p. 9) [s3]
- The paper measures the bound gap only for GriTS_Con (at most 0.0005 on the PubTables-1M test set, Table 2, p. 10); no gap is reported for GriTS_Top [s3]

## Reference implementation

- `grits_top(true_relative_span_grid, pred_relative_span_grid)` calls `factored_2dmss(..., reward_function=iou)` and returns (fscore, precision, recall, upper_bound) (grits.py lines 373-388, 166-214) [s5]
- `cells_to_relspan_grid(cells)` writes [min_col − col, min_row − row, max_col + 1 − col, max_row + 1 − row] into every grid position a cell covers, which is the paper's box (grits.py lines 261-285) [s5][s1]
- In evaluation, GT cells and post-processed predicted cells are both turned into relative-span grids and scored per table (eval.py lines 280-292) [s6]
- The dataset score is the plain mean of per-table GriTS_Top, reported for simple tables (no spanning cell), complex tables (at least one) and all tables (eval.py lines 339, 394-423) [s6]
- `grits_from_html(true_html, pred_html)` computes GriTS_Top and GriTS_Con from two HTML tables, so methods that output HTML can be scored without cell boxes (grits.py lines 466-497) [s5]
- F-score conventions: precision = 1 with no predicted cells, recall = 1 with no true cells, F = 0 if both precision and recall are 0 (grits.py lines 13-36) [s5]

## Known pitfalls

- The `iou` function divides the intersection area by the area of `Rect(bbox1).include_rect(bbox2)` (grits.py lines 229-235) [s5]
- PyMuPDF documents `include_rect` as the smallest rectangle containing both rectangles, not their union, so this reward differs from standard IoU when the two boxes are not nested (Rect docs) [s5][s7]
- Worked example from those two definitions (not stated in either source): relative spans [−1, 0, 1, 1] and [0, −1, 1, 1] give 1/4 with `include_rect`, 1/3 with true union area [s5][s7]
- In a table with no spanning cells every entry is [0, 0, 1, 1] (Sec. 3.3, p. 8); it follows (our reading, not stated in the paper) that GriTS_Top then only rewards matching the number of rows and columns, with cell boxes and text playing no part [s1]
- Topology is necessary but not sufficient for correct TSR (Sec. 2.1, p. 4); report GriTS_Top next to GriTS_Con or GriTS_Loc, as the PubTables-1M paper does (Table 4, p. 8) [s2][s8]
- Under randomly removed rows or columns, the paper reports GriTS_Top gives rows and columns equal weight and that its recall and precision track the fraction of rows or columns kept (Sec. 4, Figs. 4-5, pp. 11-13) [s4]
- Not interchangeable with TEDS: Table 1 lists TEDS as content & function on a tree of HTML tags, GriTS_Top as topology on a matrix of cells (Table 1, p. 3) [s2]
- Dataset means depend on the simple/complex split: the repository counts a table as complex when any GT cell spans more than one row or column (eval.py line 339) [s6]

## Which datasets use it

- PubTables-1M test set: Table 4 of the PubTables-1M paper reports GriTSTop for DETR, DETR-NC and Faster R-CNN on simple, complex and all tables (Table 4, p. 8) [s8]
- The TATR README reports GriTS_Top for TATR-v1.0 on PubTables-1M (lines 153, 161-170) [s9]
- In this repository it is also computed on GloSAT with GT cell boxes and a grid rebuilt from geometry, an experiment-specific protocol (notes line 7) [s12]

## Reported results

- PubTables-1M paper, Table 4, canonical test data, DETR: r-0701 (simple), r-0706 (complex), r-0711 (all) [s10][s8]
- PubTables-1M paper, Table 4, DETR-NC: r-1503, r-1508, r-1513 (non-canonical GT) and r-1518, r-1523, r-1528 (canonical GT) [s10][s8]
- PubTables-1M paper, Table 4, Faster R-CNN, canonical GT: r-1533, r-1538, r-1543 [s10][s8]
- TATR-v1.0 README row, PubTables-1M test: r-0723 [s10][s9]
- The GriTS paper itself prints no GriTS_Top value; GriTS_Top appears only in the curves of Figs. 4-5 (pp. 12-13) [s4]

## Reproduced results

- PubTables-1M test, released TATR-v1.0 structure weights, 20,000-table seeded subset: r-0736 (simple 0.9949), r-0741 (complex 0.9765), r-0746 (all 0.9853); paper Table 4: 0.9949 / 0.9752 / 0.9845; README all 0.9849 (notes lines 14-24) [s10][s11]
- GloSAT test, TATR structure on GT table crops, Fine and Coarse cells: r-0255, r-0258 (v1.0 zero-shot), r-0261, r-0264 (v1.1-All), r-0267, r-0270 (v1.1-Pub), r-0273, r-0276 (v1.1-Fin), r-0279, r-0282 (v1.1-All fine-tuned on GloSAT) [s10]
- GloSAT v1.0, Fine: GriTS_Top 0.5806 with precision 0.890 and recall 0.515; the repository `main.py` cross-check gave 0.5750 (notes lines 10, 20) [s12]

## Open questions

- The size of the lower/upper-bound gap for GriTS_Top (the paper reports it only for GriTS_Con, Table 2) is not published; the repository returns `grits_top_upper_bound`, so it could be measured from a run.
- Whether other papers or toolkits compute GriTS_Top with true area-union IoU instead of TATR's `include_rect` is not checked.
