---
id: metric/grits-con
type: metric
title: "GriTS-Con (grid table similarity, cell text content)"
aliases: ["GriTS_Con", "GriTSCon", "GriTSCont", "GriTS-Con", "grits_con", "grid table similarity for cell content"]
blocks: [B5]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s1: GriTS paper, arXiv PDF v3 (23 May 2023; data/papers/arxiv-2203.12555.pdf, sha256 324a7eb1...d438a), read in full 2026-12-19: Sec. 3.1-3.3, Eqs. (1)-(6), pp. 6-8; Fig. 2(b) and caption, p. 8"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s2: same PDF, Sec. 2.1 'Subtask/property', pp. 3-4; Sec. 2.3 'Cell partial correctness', pp. 4-5; Table 1, p. 3; Sec. 3 property list (1-5), pp. 5-6"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s3: same PDF, Sec. 3.4 'Factored 2D-MSS algorithm' and Sec. 3.5 'Approximation bounds', pp. 8-9; Sec. 4 first experiment and Table 2, p. 10"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s4: same PDF, Sec. 4, pp. 10-13; Fig. 3 (p. 11), Fig. 4 (p. 12), Fig. 5 (p. 13); 44,381 PubTables-1M test tables without spanning cells; TEDS_Con defined p. 11"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/grits.py
    where: "s5: src/grits.py at commit 16d124f (sha256 75c13031...43d7, fetched 2026-12-19): import of difflib.SequenceMatcher line 5; compute_fscore lines 13-36; factored_2dmss lines 166-214 (reward call line 186); lcs_similarity lines 217-222; cells_to_grid lines 239-258 (docstring line 246 'cell_text' for GriTS_Con); grits_con lines 400-406; html_to_cells lines 409-463 (cell_text line 456); grits_from_html lines 466-497"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/eval.py
    where: "s6: src/eval.py at commit 16d124f (sha256 c806b289...6196, fetched 2026-12-19): objects_to_cells lines 54-80 (page tokens with IoB >= 0.5 to the table box, line 73); compute_metrics lines 266-309 (text grids lines 282, 285; grits_con lines 301-306; acc_con line 309); num_spanning_cells lines 339-340; compute_metrics_summary lines 394-423; eval_tsr_sample lines 456-485 (one words file feeds GT and predicted cells, lines 462-476)"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/postprocess.py
    where: "s7: src/postprocess.py at commit 16d124f (sha256 a7b3bdf0...27db, fetched 2026-12-19): extract_text_from_spans lines 307-355; cell text assignment lines 784-792 (slot_into_containers, overlap_threshold=0.001, unique_assignment=True; TODO comment lines 789-790)"
  - url: https://docs.python.org/3/library/difflib.html
    where: "s8: Python difflib docs, SequenceMatcher section, read 2026-12-19: algorithm paragraph (longest contiguous matching subsequence, then recursion on left and right pieces; 'gestalt pattern matching'); automatic junk heuristic (second sequence of 200+ items, items over 1% treated as junk; asymmetric); constructor signature autojunk=True; get_matching_blocks entry"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s9: PubTables-1M paper, arXiv PDF v3 (data/papers/arxiv-2110.00061.pdf, sha256 9ed56fdf...d593): Sec. 5, Eq. (1), p. 7 (cites GriTS as ref. [19]); Table 4, p. 8 (column 'GriTSCont'); Sec. 5 text after Table 4, p. 8 ('GriTSCont measuring cell content recognition')"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s10: README at commit 16d124f: line 21 (GriTS paper accepted at ICDAR 2023), lines 237-242 (Evaluation: GriTS for structure; '3. cell topology and the reported text content of each cell'), TSR results table header GriTS_Con line 154, TATR-v1.0 row lines 161-170 (GriTS_Con 0.9850, line 168)"
  - url: results/results.csv
    where: "s11: rows with metric = metric/grits-con, read 2026-12-19: reported r-0702, r-0707, r-0712, r-0724, r-1504, r-1509, r-1514, r-1519, r-1524, r-1529, r-1534, r-1539, r-1544, r-1895 to r-1902; reproduced r-0737, r-0742, r-0747"
  - url: runs/20261217-experimenter-table-transformer-pubtables-structure/notes.md
    where: "s12: lines 14-24 (TSR metrics on a 20,000-table seeded subset; GriTS_Con all 0.9854 [0.9847, 0.9861], simple 0.9939, complex 0.9778; paper Table 4 and README columns), lines 26-34 (comparison with paper and README)"
  - url: runs/20261217-experimenter-teds-vs-grits-pubtables/notes.md
    where: "s13: lines 5-11 (means on the same 20,000 tables: TEDS all 0.9772 vs GriTS_Con 0.9854), lines 15-17 (TEDS vs GriTS_Con Spearman 0.971, Kendall tau-b 0.950), lines 26-33 (GriTS_Con = 1 for 82.9% of tables; 186 tables with GriTS_Con = 1 and TEDS < 1; converse 0)"
  - url: runs/20261129-experimenter-tatr-str-v1.0-glosat/notes.md
    where: "s14: line 7 (GT table crops; 'GloSAT has no projected-row-header label and no cell text, so GriTS_Con is not reported')"
links: [paper/arxiv-2203.12555, paper/arxiv-2110.00061, metric/grits-top, metric/grits-loc, metric/acc-con, metric/teds, metric/teds-s, method/table-transformer, method/faster-rcnn, dataset/pubtables-1m, dataset/glosat, code/microsoft-table-transformer]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Primary source: Smock, Pesala, Abraham, "GriTS: Grid table similarity metric for table structure recognition", arXiv 2203.12555 (v3, 23 May 2023), the paper that defines GriTS_Top, GriTS_Con and GriTS_Loc (Sec. 3.3, p. 7) [s1]
The repository README states the paper was accepted at ICDAR 2023 (line 21) [s10]
The PubTables-1M paper writes the same metric as "GriTSCont" (Table 4, p. 8) [s9]

## Definition

- GriTS_Con scores table structure recognition as cell content recognition: the layout of the cells plus the text content of each cell (Sec. 2.1, item 2, p. 4) [s2]
- The authors call content recognition the perspective most aligned with the end goal of table extraction; for image input it can depend on OCR quality (Sec. 2.1, p. 4) [s2]
- A table is represented as the matrix of its grid cells: exactly one grid cell at each row-column intersection (Sec. 3.1, p. 6) [s1]
- A spanning cell occupies several grid cells, and its text "logically repeats" at every grid cell it spans (Sec. 3.1, p. 6; Fig. 2(b), p. 8) [s1]
- Entry A[i,j] is the text content of the cell at row i, column j; the similarity f between two entries is normalised longest common subsequence (LCS) of the two text sequences (Sec. 3.3, p. 8) [s1]
- General form, as text: GriTS_f(A, B) = 2 * sum_{i,j} f(Ã[i,j], B̃[i,j]) / (|A| + |B|), where Ã and B̃ are the 2D most similar substructures of A and B, and |M| = m * n for an m x n matrix (Eqs. (5)-(6), p. 7) [s1]
- A substructure keeps a subsequence of the rows and a subsequence of the columns of a matrix, so the relative order of matched rows and columns is preserved (Sec. 3.1, p. 6) [s1]
- With A the ground truth and B the prediction: GriTS-Rec = sum f / |A| and GriTS-Prec = sum f / |B|; GriTS is the F-score form of the two (Sec. 3.3, p. 7) [s1]
- Each matched grid cell gets partial credit in [0, 1] (its normalised LCS), not a binary match (Table 1, p. 3; Sec. 2.3, pp. 4-5) [s2]
- Range 0 to 1, higher is better (Eq. (3) constraint 0 ≤ f ≤ 1, p. 7) [s1]
- Table 1 lists GriTS_Con as: property content, data structure matrix of cells, partial correctness normalised LCS, form F-score (Table 1, p. 3) [s2]

## How the 2D-MSS is computed

- The exact problem generalises 2D-LCS, which is NP-hard; the paper uses a heuristic, Factored 2D-MSS, that aligns rows and columns separately (Sec. 3.4, pp. 8-9) [s3]
- Nested dynamic programming: an inner DP aligns the grid cells of every pair of GT and predicted rows; an outer DP aligns the row sequences using those pairwise scores; the same is run for columns; cost O(|A| · |B|) (Sec. 3.4, p. 9) [s3]
- The result is a valid substructure, so its score is a lower bound on the true similarity; the lower of the row-only and column-only optimum gives an upper bound (Sec. 3.5, p. 9) [s3]
- GriTS is defined as the lower bound; the upper bound may be reported to show uncertainty (Sec. 3.5, p. 9) [s3]
- The bound gap is measured for GriTS_Con only: on the full PubTables-1M test set it is at most 0.0005 (TATR after 1 epoch) and below 0.0001 from epoch 4 on (Table 2, p. 10) [s3]
- The share of tables where both bounds are equal rises from 81.2% (epoch 1) to 97.4% (epoch 20) (Table 2, p. 10) [s3]

## Reference implementation

- `grits_con(true_text_grid, pred_text_grid)` calls `factored_2dmss(..., reward_function=lcs_similarity)` and returns (fscore, precision, recall, upper_bound) (grits.py lines 400-406, 166-214) [s5]
- `lcs_similarity(s1, s2)` returns 1 when both strings are empty, else 2 * len(lcs) / (len(s1) + len(s2)) (grits.py lines 217-222) [s5]
- The `lcs` string there is the concatenation of the blocks returned by `difflib.SequenceMatcher(None, s1, s2).get_matching_blocks()` (grits.py lines 5, 220-221) [s5]
- `cells_to_grid(cells, key='cell_text')` writes each cell's text into every grid position the cell covers, as the paper describes for spanning cells (grits.py lines 239-258) [s5][s1]
- In evaluation, GT and predicted cells are turned into text grids and scored per table (eval.py lines 282, 285, 301-306) [s6]
- Cell text in that evaluation comes from the PDF words file of the table image: the same words file is used to build both the GT cells and the predicted cells (eval.py lines 462-476) [s6]
- Words are assigned to cells by `slot_into_containers` (overlap threshold 0.001, unique assignment) and joined with `extract_text_from_spans` (postprocess.py lines 784-792, 307-355) [s7]
- The dataset score is the plain mean of per-table GriTS_Con over simple tables (no spanning cell), complex tables (at least one) and all tables (eval.py lines 339-340, 394-423) [s6]
- `acc_con` is set per table to 1 when GriTS_Con equals 1, else 0 (eval.py line 309); see `metric/acc-con` [s6]
- `grits_from_html(true_html, pred_html)` computes GriTS_Con and GriTS_Top from two HTML tables; cell text is the joined `itertext()` of each `td`/`th` (grits.py lines 456, 466-497) [s5]
- F-score conventions: precision = 1 with no predicted cells, recall = 1 with no true cells, F = 0 if both precision and recall are 0 (grits.py lines 13-36) [s5]

## Known pitfalls

- `lcs_similarity` does not run an exact LCS dynamic program; it uses `SequenceMatcher.get_matching_blocks()` (grits.py lines 220-221) [s5]
- The difflib docs describe that algorithm as finding the longest contiguous match and recursing on the pieces left and right of it ("gestalt pattern matching"), and do not claim it returns a longest common subsequence (SequenceMatcher section) [s8]
- `SequenceMatcher` has `autojunk=True` by default: when the second string has 200 or more characters, characters making up more than 1% of it count as junk, and the docs call this heuristic asymmetric (SequenceMatcher section) [s8]
- `lcs_similarity` passes the GT text first and the predicted text second (grits.py line 220; factored_2dmss calls reward_function(true entry, predicted entry) at line 186); so autojunk looks at the predicted string, as we read the code [s5][s8]
- In the TATR evaluation the cell text is not OCR output: both GT and predicted cells take their words from the same PDF words file (eval.py lines 462-476) [s6]
- It follows (our reading, not stated in the sources) that TATR's GriTS_Con measures how well predicted cells partition the true words, and is not comparable with a GriTS_Con computed on OCR or model-generated text [s6][s7]
- The text extraction code carries a TODO saying it should be character-based, not span-based (postprocess.py lines 789-790) [s7]
- GriTS_Con needs cell text in the ground truth; this repository's GloSAT runs did not report it because GloSAT has no cell text (notes line 7) [s14]
- GriTS ignores header (functional-analysis) labels; the GriTS paper built TEDS_Con, TEDS without header information, to compare with it (Sec. 4, p. 11) [s4]
- On 20,000 PubTables-1M test tables scored in this repository, 186 tables had GriTS_Con = 1 with TEDS < 1 and none the other way round; mean TEDS was 0.008 below GriTS_Con (notes lines 5-11, 30-33) [s13]
- Not interchangeable with TEDS: Table 1 lists TEDS as content & function on a tree of HTML tags with normalised Levenshtein similarity, GriTS_Con as content on a matrix of cells with normalised LCS (Table 1, p. 3) [s2]
- Dataset means depend on the simple/complex split: the repository counts a table as complex when any GT cell spans more than one row or column (eval.py lines 339-340) [s6]

## Behaviour reported in the paper

- With half the rows or half the columns removed (first, alternating or random), GriTS_Con gives nearly the same value for every scheme; DAR_Con and TEDS_Con do not (Sec. 4, Fig. 3, pp. 11-12) [s4]
- With rows or columns removed at random with probability p(x), all GriTS metrics give rows and columns equal weight (Sec. 4, Fig. 4, p. 12) [s4]
- Split into precision and recall, GriTS recall and precision match the fraction of rows or columns kept in the prediction and GT (Sec. 4, Fig. 5, pp. 12-13) [s4]
- These experiments use the 44,381 PubTables-1M test tables with no spanning cells (Sec. 4, p. 11) [s4]

## Which datasets use it

- PubTables-1M test set: Table 4 of the PubTables-1M paper reports GriTSCont for DETR, DETR-NC and Faster R-CNN on simple, complex and all tables (Table 4, p. 8) [s9]
- PubTables-1M test set: Table 2 of the GriTS paper reports GriTS_Con for TATR checkpoints after 1-20 training epochs (Table 2, p. 10) [s3]
- The TATR README reports GriTS_Con 0.9850 for TATR-v1.0 on PubTables-1M (lines 154, 161-170) [s10]

## Reported results

- PubTables-1M paper, Table 4, canonical test data, DETR: r-0702 (simple), r-0707 (complex), r-0712 (all) [s11][s9]
- PubTables-1M paper, Table 4, DETR-NC: r-1504, r-1509, r-1514 (non-canonical GT) and r-1519, r-1524, r-1529 (canonical GT) [s11][s9]
- PubTables-1M paper, Table 4, Faster R-CNN, canonical GT: r-1534, r-1539, r-1544 [s11][s9]
- TATR-v1.0 README row, PubTables-1M test: r-0724 [s11][s10]
- GriTS paper, Table 2, TATR checkpoints after epochs 1, 2, 3, 4, 5, 10, 15, 20: r-1895 to r-1902 (0.8795 to 0.9850) [s11][s3]

## Reproduced results

- PubTables-1M test, released TATR-v1.0 structure weights, 20,000-table seeded subset: r-0737 (simple 0.9939), r-0742 (complex 0.9778), r-0747 (all 0.9854) [s11][s12]
- Paper Table 4 gives 0.9938 / 0.9763 / 0.9846 and the README all-tables value is 0.9850, inside the run's 95% CI [0.9847, 0.9861] (notes lines 20, 23-24, 26-28) [s12]

## Open questions

- Whether `SequenceMatcher.get_matching_blocks()` gives a shorter common subsequence than an exact LCS on real table cell text, and by how much it moves GriTS_Con, is not checked.
- Whether autojunk can make two identical long cell strings score below 1 (which would also flip AccCon) is not checked; the same question is open on `metric/acc-con`.
- Whether other papers compute GriTS_Con on OCR text, or with an exact LCS, is not checked.
- The ICDAR 2023 / LNCS version (DOI 10.1007/978-3-031-41734-4_33) was not read; this card uses arXiv v3.
