---
id: metric/adj-con
type: metric
title: "AdjCon (adjacency relation F-score for table structure)"
aliases: ["AdjCont", "AdjCon", "Adj_Con", "adjacency relations", "cell adjacency relations", "DAR_Con (original)", "dar_con_original", "directed adjacency relations", "DAR"]
blocks: [B5]
status: verified
scope: in
sources:
  - url: "https://web.archive.org/web/20180205002404/http://www.orsigiorgio.net:80/wp-content/papercite-data/pdf/gho*12.pdf"
    where: "s1: Göbel, Hassan, Oro, Orsi, 'A Methodology for Evaluating Algorithms for Table Understanding in PDF Documents', DocEng 2012 (DOI 10.1145/2361354.2361365), author PDF read in full 2026-12-19 (sha256 91af85cd...194ce2): Sec. 2 'Related work', pp.1-2; Sec. 3.2 'Cell structure', pp.2-3; Fig. 1, p.3 (PDF pages)"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s2: PubTables-1M paper, arXiv PDF v3 (data/papers/arxiv-2110.00061.pdf): Sec. 5, p.7, right column ('the F-score of the standard adjacent cell content metric [5]'); Table 4, p.8 (column AdjCont); reference [5], p.9 (Göbel et al., DocEng 2012, pp. 45-48)"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/eval.py
    where: "s3: src/eval.py at commit 16d124f (sha256 c806b289...6196, fetched 2026-12-19): cells_to_adjacency_pair_list lines 83-155; cells_to_adjacency_pair_list_with_blanks lines 158-222; dar_con lines 225-243; dar_con_original lines 246-253; dar_con_new lines 256-263; mode gate line 311; metrics lines 323-329; compute_metrics_summary lines 394-423 (gate line 403); print_metrics_summary lines 449-452"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/grits.py
    where: "s4: src/grits.py at commit 16d124f (fetched 2026-12-19): compute_fscore lines 13-36"
  - url: results/results.csv
    where: "s5: rows with metric = metric/adj-con, read 2026-12-19: reported r-0704, r-0709, r-0714, r-1506, r-1511, r-1516, r-1521, r-1526, r-1531, r-1536, r-1541, r-1546; reproduced r-0739, r-0744, r-0749"
  - url: runs/20261217-experimenter-table-transformer-pubtables-structure/notes.md
    where: "s6: lines 22-24 (AdjCon on the 20,000-table seeded subset: all 0.9788 [0.9776, 0.9798], simple 0.9895, complex 0.9691) and lines 35-36 (dar_con_original matches the paper within 0.002; dar_con with blanks 0.003 lower)"
links: [paper/doi-10-1145-2361354-2361365, paper/arxiv-2110.00061, metric/acc-con, metric/grits-con, metric/grits-top, metric/grits-loc, metric/ctdar-weighted-f1, method/table-transformer, method/faster-rcnn, dataset/pubtables-1m, code/microsoft-table-transformer]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Primary source: Göbel, Hassan, Oro, Orsi, "A Methodology for Evaluating Algorithms for Table Understanding in PDF Documents", DocEng 2012, Sec. 3.2, which defines the comparison of cell structures by adjacency relations [s1]
The PubTables-1M paper names the F-score of this measure "AdjCont" and cites the DocEng 2012 paper as reference [5] (Sec. 5, p.7; ref. [5], p.9) [s2]
The Table Transformer code names it `dar_con_original` ("Original DAR metric, where blank cells are disregarded") and prints it as "DAR_Con (original)" (eval.py lines 246-253, 449-452) [s3]
The 2012 paper builds on Hurst's proto-links, relations between immediate neighbouring cells (Sec. 2, p.2; Sec. 3.2, p.2) [s1]

## Definition

- Task: table structure recognition; the input is a table's cell structure, a matrix of cells with text content and start/end row and column; blank cells are not represented (Sec. 3.2, p.2) [s1]
- For each table region, list the adjacency relations between each content cell and its nearest neighbour in the horizontal and vertical directions (Sec. 3.2, p.2) [s1]
- No relation is made between two blank cells, or between a blank cell and a content cell (Sec. 3.2, p.2) [s1]
- A detected relation counts as correct "If both cells are identical and the direction matches"; otherwise it is incorrect (Sec. 3.2, pp.2-3) [s1]
- As text: Recall = correct adjacency relations / total (ground-truth) adjacency relations; Precision = correct adjacency relations / detected adjacency relations (Fig. 1, p.3) [s1]
- Worked example (Fig. 1): a split column gives Recall = 24/31 = 77.4% and Precision = 24/28 = 85.7% (Fig. 1, p.3) [s1]
- Authors' rationale: neighbourhoods make the score invariant to the absolute position of the table (e.g. everything shifted by one cell) and avoid having to classify merged/split cells or inserted empty columns (Sec. 3.2, p.3) [s1]
- The 2012 paper gives precision and recall only; AdjCont as used in PubTables-1M is "the F-score" of this measure, i.e. F = 2PR / (P + R) (Sec. 5, p.7) [s2][s4]
- Range 0 to 1 in PubTables-1M Table 4 (e.g. DETR, canonical, all tables, 0.9774); higher is better (Table 4, p.8) [s2]

## Reference implementation

- Table Transformer `src/eval.py` at commit 16d124f; per-table score from `dar_con_original(true_cells, pred_cells)` (lines 246-253) [s3]
- `cells_to_adjacency_pair_list` skips blank cells; for every column a cell occupies it scans the rows below for the first non-blank cell in that column ('V'); for every row it occupies it scans the columns to the right for the first non-blank cell in that row ('H') (lines 83-155) [s3]
- Each relation is the tuple (cell1 text, cell2 text, direction 'H' or 'V', number of grid positions skipped) (lines 130, 146, 152) [s3]
- A neighbour reached through several rows or columns of a spanning cell is stored once, since relations are kept in a dict keyed by the neighbour's cell index (lines 114, 130, 146, 150-153) [s3]
- `dar_con` counts true positives as the multiset intersection of GT and predicted tuples (`Counter`), then calls `compute_fscore(TP, len(true), len(pred))` (lines 225-243) [s3]
- `compute_fscore`: precision = TP / #predicted (1 if none predicted), recall = TP / #true (1 if none true), F = 2PR / (P + R), F = 0 when P + R = 0 (grits.py lines 13-36) [s4]
- The dataset value is the plain mean of per-table F-scores over simple tables (no spanning cell), complex tables and all tables (lines 394-423) [s3]
- Computed and summarised only when `mode == 'grits-all'`, and printed only with `all=True` (lines 311, 403, 449-452) [s3]
- A second variant, `dar_con_new` (key `dar_con`, "New version of DAR metric where blank cells count"), takes the directly next cell, blank or not (lines 158-222, 256-263) [s3]

## Known pitfalls

- Two variants share the "DAR" name in the TATR code; AdjCont in PubTables-1M corresponds to `dar_con_original` according to our run notes, which match the paper within 0.002 with it and are 0.003 lower with `dar_con` (notes lines 35-36) [s6]
- The 2012 paper reports precision and recall, not an F-score; check which one a number is before comparing (Fig. 1, p.3; Sec. 5, p.7) [s1][s2]
- The 2012 paper does not say whether "identical" means same text or same grid cell; the TATR code compares cell text strings (Sec. 3.2, p.3; lines 152, 225-243) [s1][s3]
- Our reading of the code, not stated in either source: because tuples hold text, two different cells with the same text, direction and gap are interchangeable, so repeated strings (e.g. "0", "–") can match at the wrong place (lines 152, 232-237) [s3]
- The TATR tuple also holds the number of skipped grid positions, which the 2012 text does not mention; our reading is that this makes the code stricter than the paper when blank cells lie between two content cells (Sec. 3.2, p.2; lines 130, 146) [s1][s3]
- TATR averages per-table F-scores (macro); the 2012 paper's Fig. 1 counts relations of one table and does not say how to aggregate over a dataset (lines 394-423; Fig. 1, p.3) [s1][s3]
- Blank cells give no relations, so errors on empty cells are invisible to this metric (Sec. 3.2, p.2) [s1]
- In the TATR code, predicted cell text comes from the page words assigned to each predicted cell (`objects_to_cells(..., page_tokens, ...)`), so word-assignment errors also lower the score (line 54) [s3]
- Values depend on the ground truth labelling: DETR-NC on complex tables scores 0.9505 against non-canonical and 0.9162 against canonical test data (Table 4, p.8) [s2]

## Which datasets use it

- The DocEng 2012 core dataset of PDF excerpts, for which the measure was defined (Sec. 3.2, p.2) [s1]
- PubTables-1M test split (structure), Table 4, for DETR, DETR-NC and Faster R-CNN (Table 4, p.8) [s2]

## Reported results

- PubTables-1M paper, Table 4, canonical test data, DETR: r-0704 (simple 0.9893), r-0709 (complex 0.9667), r-0714 (all 0.9774) [s5][s2]
- PubTables-1M paper, Table 4, DETR-NC: r-1506, r-1511, r-1516 (non-canonical GT) and r-1521, r-1526, r-1531 (canonical GT) [s5][s2]
- PubTables-1M paper, Table 4, Faster R-CNN, canonical GT: r-1536, r-1541, r-1546 [s5][s2]

## Reproduced results

- PubTables-1M test, released TATR-v1.0 structure weights, `dar_con_original`, 20,000-table seeded subset: r-0739 (simple 0.9895), r-0744 (complex 0.9691), r-0749 (all 0.9788, 95% CI [0.9776, 0.9798]) (notes lines 22-24) [s5][s6]

## Open questions

- How the ICDAR 2013 Table Competition (DOI 10.1109/icdar.2013.292) aggregated these precision and recall values over tables is not checked: the competition report is closed access (lead L-000194-1).
- Whether the cTDaR 2019 track-B adjacency F1 (`metric/ctdar-weighted-f1`) is the same computation at an IoU threshold is not checked here.
- Whether the PubTables-1M Table 4 AdjCont numbers were produced with commit 16d124f is not stated in the paper.
