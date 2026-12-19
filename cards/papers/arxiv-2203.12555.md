---
id: paper/arxiv-2203.12555
type: paper
title: "GriTS: Grid table similarity metric for table structure recognition"
aliases: ["GriTS paper", "Smock et al. 2023 (ICDAR)"]
blocks: [B5]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s1: arXiv record (export.arxiv.org/api/query, title search 'grid table similarity'): authors Brandon Smock, Rohith Pesala, Robin Abraham; v1 published 2022-03-23, v3 updated 2023-05-23; categories cs.LG, cs.CV. PDF p. 1 header (Microsoft, Redmond WA). Read 2026-12-19"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s2: PDF v3 (data/papers/arxiv-2203.12555.pdf, sha256 324a7eb1...d438a), Abstract and Sec. 1 'Introduction', pp. 1-3 (contribution list pp. 2-3)"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s3: Sec. 2 'Related Work', pp. 3-5; Table 1, p. 3"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s4: Sec. 3 'Grid Table Similarity', properties 1-5 pp. 5-6; Sec. 3.1-3.3, Eqs. (1)-(6), pp. 6-8; Fig. 2, p. 8"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s5: Sec. 3.4 'Factored 2D-MSS algorithm' and Sec. 3.5 'Approximation bounds', pp. 8-9"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s6: Sec. 4 'Experiments', pp. 9-13; Table 2, p. 10; Figs. 3-5, pp. 11-13"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s7: Sec. 5 'Conclusion', pp. 13-14; reference list pp. 14-15"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s8: README at commit 16d124f: line 10 (paper listed), line 21 (04/19/2023: accepted at ICDAR 2023), lines 239-242 (GriTS computed during structure evaluation). Read 2026-12-19"
  - url: https://doi.org/10.1007/978-3-031-41734-4_33
    where: "s9: OpenAlex record W4385991106 (api.openalex.org, title search), publication year 2023, source 'Lecture notes in computer science'; open_access is_oa true, oa_status green, oa_url the arXiv PDF (the LNCS landing page is the publisher copy). Read 2026-12-19, re-checked by curator L-000453"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/src/grits.py
    where: "s10: src/grits.py at commit 16d124f: factored_2dmss lines 166-214, grits_top 373-388, grits_loc 391-397, grits_con 400-406, grits_from_html 466-497"
links: [metric/grits-loc, metric/grits-top, metric/grits-con, metric/teds, method/table-transformer, dataset/pubtables-1m, paper/arxiv-2110.00061, code/microsoft-table-transformer]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)

- Proposes GriTS (grid table similarity), a class of metrics for table structure recognition (TSR) that compares predicted and GT tables directly as matrices of grid cells [s2]
- Generalises the NP-hard 2D largest common substructure (2D-LCS) problem to 2D most similar substructures (2D-MSS), with a polynomial-time heuristic giving lower and upper bounds [s2][s5]
- Defines three variants: GriTS_Top (cell topology), GriTS_Con (cell text content), GriTS_Loc (cell location) [s4]
- Shows on PubTables-1M test that the bounds nearly coincide, and that GriTS treats rows and columns equally, unlike DAR_Con and TEDS_Con [s6]
- Version read: arXiv v3 (2023-05-23); the README and OpenAlex record an ICDAR 2023 / LNCS version (DOI 10.1007/978-3-031-41734-4_33) [s1][s8][s9]

## Task(s) addressed

- B5 tables: evaluation of table structure recognition; table detection and functional analysis are kept out of the metric (property 1, p. 5) [s4]

## Method

- Ideal-metric properties listed: task isolation, cell isolation, 2D order preservation, row/column equivalence, cell position invariance (Sec. 3, pp. 5-6) [s4]
- GriTS_f(A, B) = 2 * sum f(Ã[i,j], B̃[i,j]) / (|A| + |B|); recall divides by |A| (GT), precision by |B| (prediction) (Eq. (6), p. 7) [s4]
- `metric/grits-top`: entries are each cell's span box relative to the grid position, [θ−j, ρ−i, θ−j+β, ρ−i+α]; f = IoU (Sec. 3.3, p. 8) [s4]
- 2026-12-19 (L-000176): `metric/grits-top` now has its own card, `cards/metrics/grits-top.md`, written from Sec. 3.3 (p. 8) and `src/grits.py` [s4][s10]
- `metric/grits-con`: entries are cell text; f = normalised longest common subsequence (Sec. 3.3, p. 8) [s4]
- 2026-12-19 (L-000193): `metric/grits-con` now has its own card, `cards/metrics/grits-con.md`, written from Secs. 3.1-3.5, Table 2 (pp. 6-10) and `src/grits.py` [s4][s5][s10]
- `metric/grits-loc`: entries are cell bounding boxes; f = IoU (Sec. 3.3, p. 7) [s4]
- Factored 2D-MSS: nested DP aligning rows and columns separately, O(|A| · |B|); GriTS is the lower bound (Secs. 3.4-3.5, pp. 8-9) [s5]
- Compared against DAR_Con, DAR_Loc, BLEU-4 and TEDS in Table 1 (p. 3); TEDS_Con is TEDS with header information removed from the GT (Sec. 4, p. 11) [s3][s6]

## Datasets used

- `dataset/pubtables-1m`, test set: the full test set for the bounds experiment (Table 2) [s6]
- The 44,381 test tables with no spanning cells for the row/column removal experiments (Figs. 3-5) [s6]

## Reported results

- Table 2 (p. 10): GriTS_Con of TATR checkpoints after epochs 1-20 of a PubTables-1M training run, with the upper bound and the share of tables where both bounds are equal; 8 rows, merged as r-1895 to r-1902 of results/results.csv (curator L-000413) [s6]
- Epoch 1: GriTS_Con 0.8795, upper bound 0.8801, difference 0.0005, equal instances 81.2% (Table 2, p. 10) [s6]
- Epoch 20: GriTS_Con 0.9850, upper bound 0.9850, difference < 0.0001, equal instances 97.4% (Table 2, p. 10) [s6]
- No GriTS_Loc or GriTS_Top number is printed in the paper; they appear only as curves in Figs. 4-5 (pp. 12-13) [s6]
- Reported and reproduced GriTS_Loc rows from other sources are listed on the `metric/grits-loc` card [s4]

## Code and weights

- Code: https://github.com/microsoft/table-transformer (the abstract says "Code will be released at" this URL, p. 1); GriTS lives in `src/grits.py` [s2][s10]
- 2026-12-19 (curator L-000453): the proposal L-000148-1 is now open queue lead L-000282 (`check_code` `code/microsoft-table-transformer`); the repository lists this paper (README line 10) [s8]
- No code card yet; a `check_code` lead for this repository was already proposed (L-000148-1 on paper/arxiv-2110.00061) [s8]

## Limitations stated by authors

- 2D-LCS is NP-hard, so the authors expect every TSR metric to be an approximation of the ideal one (Sec. 3.4, p. 8) [s5]
- The factored algorithm optimises rows and columns separately, so it may not find the most similar substructures; the bounds show how far off it can be (Sec. 3.5, p. 9) [s5]
- Cell content recognition depends on OCR quality for image input; not every TSR method reports cell locations; topology alone is necessary but not sufficient (Sec. 2.1, p. 4) [s3]

## Leads raised

- L-000175-1: `read_paper` arXiv 1911.10683 "Image-based table recognition: data, model, and evaluation" (TEDS, ref. [18]) [s7]
- L-000175-2: `read_paper` "A methodology for evaluating algorithms for table understanding in PDF documents" (Göbel et al., DocEng 2012, DAR, ref. [6]) [s7]
