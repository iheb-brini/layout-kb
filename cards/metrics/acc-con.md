---
id: metric/acc-con
type: metric
title: "AccCon (table content accuracy)"
aliases: ["AccCont", "AccCon", "Acc_Con", "acc_con", "Accuracy_Con", "table content accuracy", "table accuracy"]
blocks: [B5]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s1: PubTables-1M paper, arXiv PDF v3 (data/papers/arxiv-2110.00061.pdf, sha256 9ed56fdf...d593), read in full 2026-12-19: Sec. 5 'Experiments', p. 7, right column, paragraph 'For assessing TSR performance, we report the table content accuracy metric (AccCont)...'"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s2: same PDF, Table 4 'Test performance of the TSR + FA models on PubTables-1M on TSR metrics', p. 8 (column AccCont), and Sec. 5 text after Table 4, p. 8 (complex tables 0.5360 to 0.6944; DETR-NC simple 0.9349 vs 0.8678 'accuracy')"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s3: same PDF, Appendix 9.3 'Scoring', p. 10 (rows and columns tightened to their text for scoring; cell text the same before and after)"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/eval.py
    where: "s4: src/eval.py at commit 16d124f (sha256 c806b289...6196, fetched 2026-12-19): compute_metrics lines 266-332, acc_con at line 309; compute_statistics num_spanning_cells lines 339-340; compute_metrics_summary lines 394-423; print_metrics_summary 'Accuracy_Con' line 445"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/grits.py
    where: "s5: src/grits.py at commit 16d124f (sha256 75c13031...43d7, fetched 2026-12-19): compute_fscore lines 13-36; factored_2dmss lines 166-214; lcs_similarity lines 217-222; cells_to_grid lines 239-258; grits_con lines 400-406"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s6: README at commit 16d124f: line 5 (TATR first proposed in the PubTables-1M paper); TSR results table, header 'AccCon' line 156, TATR-v1.0 / PubTables-1M row lines 161-170 (AccCon 0.8243)"
  - url: results/results.csv
    where: "s7: rows with metric = metric/acc-con, read 2026-12-19: reported r-0700, r-0705, r-0710, r-0726, r-1502, r-1507, r-1512, r-1517, r-1522, r-1527, r-1532, r-1537, r-1542; reproduced r-0735, r-0740, r-0745"
  - url: runs/20261217-experimenter-table-transformer-pubtables-structure/notes.md
    where: "s8: lines 18, 23-24 (AccCon on a 20,000-table seeded subset: all 0.8287 [0.8232, 0.8338], simple 0.9535, complex 0.7163) and lines 30-31 (released checkpoint higher than paper on AccCon; paper 0.8138 outside the CI)"
links: [paper/arxiv-2110.00061, metric/grits-con, metric/grits-top, metric/grits-loc, metric/adj-con, method/table-transformer, method/faster-rcnn, dataset/pubtables-1m, concept/table-canonicalization, code/microsoft-table-transformer]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Primary source: Smock, Pesala, Abraham, "PubTables-1M: Towards comprehensive table extraction from unstructured documents", arXiv 2110.00061 (v3), Sec. 5, p. 7, which names the metric "table content accuracy metric (AccCont)" without citing an earlier source for it [s1]
The repository that accompanies the paper names the same quantity `acc_con`, printed as "Accuracy_Con" and as "AccCon" in the README [s4][s6]

## Definition

- AccCont is "the percentage of tables whose text content matches the ground truth exactly for every cell" (Sec. 5, p. 7) [s1]
- It is a whole-table, all-or-nothing score: a table counts only if every cell is correct; the paper sets it against GriTS and AdjCont, which give partial credit (Sec. 5, p. 7) [s1]
- As text: AccCon = (number of tables with every cell's text equal to the ground truth) / (number of tables) [s1]
- Range 0 to 1 as printed in Table 4 (e.g. DETR, all tables, canonical test data, 0.8138), although the text calls it a percentage; higher is better [s1][s2]
- Task: table structure recognition (TSR only; Table 4 is titled "on TSR metrics") [s2]

## Reference implementation

- Per table: `metrics['acc_con'] = int(metrics['grits_con'] == 1)`, i.e. 1 when the GriTS_Con F-score of the table is exactly 1, else 0 (eval.py line 309) [s4]
- GriTS_Con is computed on the matrices of grid-cell text of the GT and predicted cells (`cells_to_grid(..., key='cell_text')`), with `factored_2dmss(..., reward_function=lcs_similarity)` (eval.py lines 280-306; grits.py lines 400-406) [s4][s5]
- `cells_to_grid` writes a cell's text into every grid position the cell covers, so a spanning cell's text is repeated across its rows and columns (grits.py lines 239-258) [s5]
- `lcs_similarity` returns 2 * len(LCS) / (len(s1) + len(s2)) via `difflib.SequenceMatcher`, and 1 for two empty strings (grits.py lines 217-222) [s5]
- The dataset score is the plain mean of the per-table 0/1 values, reported for simple tables (no spanning cell), complex tables (at least one spanning cell) and all tables (eval.py lines 394-423) [s4]
- A table is complex when any GT cell spans more than one row or column (eval.py lines 339-340) [s4]

## Known pitfalls

- The paper defines AccCont as exact text match per cell; the code tests GriTS_Con == 1 instead (Sec. 5, p. 7; eval.py line 309) [s1][s4]
- Our reading of the code, not stated in either source: GriTS_Con = 1 needs precision = recall = 1, so both grids have the same number of rows and columns and every matched grid-cell pair has LCS similarity 1, i.e. identical strings (grits.py lines 13-36, 217-222) [s5]
- Because the comparison is on the grid, a wrong span with the right text (e.g. a spanning cell predicted as one cell plus empty cells) changes the grid and fails the table (our reading of grits.py lines 239-258) [s5]
- Text comes from the words assigned to each predicted cell (`objects_to_cells(..., page_tokens, ...)`), so the metric mixes structure errors with word-to-cell assignment errors (eval.py line 54) [s4]
- For scoring, rows and columns are tightened to their text; the authors state the cell text is the same before and after (App. 9.3, p. 10) [s3]
- Values depend strongly on the ground-truth labelling: DETR-NC on simple tables scores 0.9349 on canonical vs 0.8678 on non-canonical test data (Sec. 5 and Table 4, p. 8) [s2]
- Values depend on the simple/complex mix: DETR on canonical data, simple 0.9468 vs complex 0.6944 (Table 4, p. 8) [s2]
- Paper text calls it a percentage, but Table 4 and the README print fractions in 0-1; results rows here use unit `fraction` (Sec. 5, p. 7; Table 4, p. 8; README lines 156-170) [s1][s2][s6]

## Which datasets use it

- PubTables-1M test split (structure): Table 4 of the PubTables-1M paper, for DETR, DETR-NC and Faster R-CNN, on canonical and non-canonical ground truth (Table 4, p. 8) [s2]
- The TATR README reports AccCon for TATR-v1.0 on PubTables-1M (lines 161-170) [s6]

## Reported results

- PubTables-1M paper, Table 4, canonical test data, DETR: r-0700 (simple 0.9468), r-0705 (complex 0.6944), r-0710 (all 0.8138) [s7][s2]
- PubTables-1M paper, Table 4, DETR-NC: r-1502, r-1507, r-1512 (non-canonical GT) and r-1517, r-1522, r-1527 (canonical GT) [s7][s2]
- PubTables-1M paper, Table 4, Faster R-CNN, canonical GT: r-1532, r-1537, r-1542 [s7][s2]
- TATR-v1.0 README row, PubTables-1M test: r-0726 (0.8243) [s7][s6]

## Reproduced results

- PubTables-1M test, released TATR-v1.0 structure weights, 20,000-table seeded subset: r-0735 (simple 0.9535), r-0740 (complex 0.7163), r-0745 (all 0.8287, 95% CI [0.8232, 0.8338]) (notes lines 18, 23-24) [s7][s8]
- The run notes record the paper's 0.8138 outside that CI and the released checkpoint above the paper on AccCon (notes lines 30-31) [s8]

## Open questions

- Whether `difflib.SequenceMatcher` (autojunk on for strings of 200+ characters) can ever give LCS similarity below 1 for two identical long cell strings, which would make a correct table count as wrong, is not checked.
- Whether later papers (e.g. TATR-v1.1, arXiv 2303.00716) report AccCon with the same `grits_con == 1` rule is not checked here.
- Whether the paper's Table 4 numbers were computed with this exact code revision (16d124f, 2023) is not stated in the paper.
