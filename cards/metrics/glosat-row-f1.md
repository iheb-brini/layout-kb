---
id: metric/glosat-row-f1
type: metric
title: "GloSAT row F1 (ruling-line F1)"
aliases: ["Row F1 Score", "row/col F1 score"]
blocks: [B5]
status: found
scope: in
sources:
  - url: https://eprints.soton.ac.uk/450279/1/GloSAT_HIPS2021_12_05_2021.pdf
    where: "s1. GloSAT HIP-2021 paper (paper/doi-10-1145-3476887-3476890), author-submitted version, read in full via Wayback snapshot 20260410095126: Sec. 2 p.2; Sec. 4 pp.3-4, Fig. 4 p.4, Table 2 p.4; pp.4-5 metric text and Eq. (1); Table 3 p.5; Sec. 6 p.5"
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/dla/src/eval_rows_n_cols_only.py
    where: "s2. Reference script at commit 5cb52d2: line 74 (default IoU threshold 0.5), line 86 (PROXIMITY_FACTOR = 5), lines 119-145 (table matching, row/col bands, calculate_scores), line 178 (row F1, col F1 printed)"
links: [paper/doi-10-1145-3476887-3476890, metric/glosat-col-f1, dataset/glosat, method/glosat-dbscan-postprocessing]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- F1 computed on ruling lines instead of cells; the row F1 scores predicted row separators against ground-truth ones (pp.4-5) [s1]
- A predicted ruling line matches a ground-truth line if it is at most d pixels away in either direction; d = 20% of "the average width/height of table's cells" (p.5) [s1]
- The paper does not say whether width or height applies to rows; the reference script sizes row bands from the table height (line 134) [s2]
- F1 = 2PR/(P+R) over matched lines (paper p.5; script line 178) [s1] [s2]

## Reference implementation

- `dla/src/eval_rows_n_cols_only.py <gt> <output> --IoU_threshold 0.5` prints "row F1" and "col F1" (line 178) [s2]
- Only tables whose predicted region has IoU > threshold with a GT table are scored; the first row boundary of each table is dropped (lines 119-129) [s2]
- Each line becomes a band of half-width (table height)/(n+2)/5 and bands are matched by IoU > threshold (lines 86, 133-145) [s2]

## Known pitfalls

- The script's band-IoU rule approximates, but is not literally, the "d pixels" rule in the paper text (paper p.5; script lines 133-145) [s1] [s2]
- Needs ruling lines in the output: plain CascadeTabNet has no score (Table 2 caption p.4) [s1]

## Open questions

- Curator check L-000208 (2026-12-19): the earlier line "d = 20% of the mean cell height" read a row-to-height mapping into p.5 that the paper does not state; the paper's d rule and the script's band-IoU rule (half-width = table height/(n+2)/5, IoU > 0.5) are not shown to be equivalent, and which one produced Table 2 is not stated [s1] [s2]

## Datasets that use it

- GloSAT, cTDaR19 B1/B2 and their aggregate in the GloSAT paper (Table 2 p.4) [s1]
