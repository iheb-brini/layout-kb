---
id: method/glosat-dbscan-postprocessing
type: method
title: "CascadeTabNet + DBSCAN post-processing (GloSAT)"
aliases: ["CascadeTabNet + post-processing", "DBScan extrapolation of missing cells"]
blocks: [B5]
status: found
scope: in
sources:
  - url: https://eprints.soton.ac.uk/450279/1/GloSAT_HIPS2021_12_05_2021.pdf
    where: "s1. GloSAT HIP-2021 paper (paper/doi-10-1145-3476887-3476890), author-submitted version, read in full via Wayback snapshot 20260410095126: Sec. 2 p.2; Sec. 4 pp.3-4, Fig. 4 p.4, Table 2 p.4; pp.4-5 metric text and Eq. (1); Table 3 p.5; Sec. 6 p.5"
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/tree/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/dla/src
    where: "s2. Repository at commit 5cb52d2 (added by curator L-000208): table_structure_analysis.py lines 5, 9-29 (1-D DBSCAN, min_samples=2), 32-41 (reconstruct_table normalises cells by table width/height); inference.py lines 19, 208, 210 and inference_regiongiven.py lines 19, 182, 184 (calls with eps=0.02)"
links: [paper/doi-10-1145-3476887-3476890, method/cascadetabnet, dataset/glosat, dataset/ctdar-2019, metric/ctdar-weighted-f1, metric/glosat-row-f1, metric/glosat-col-f1]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A post-processing step after CascadeTabNet cell detection that rebuilds the full cell grid of a table from a subset of detected cells (Sec. 4 p.4) [s1]
- Introduced in the GloSAT HIP-2021 paper as its second benchmark (Sec. 4 p.4) [s1]

## Paradigm

- rule-based post-processing on top of a detection model (Sec. 4 p.4) [s1]

## Inputs / outputs

- Input: table region (given or detected) and detected cell boxes; on GloSAT both individual-cell and coarse-cell model outputs (Sec. 4 p.4) [s1]
- Output: horizontal and vertical ruling lines and the rectangular grid of cells they define (Sec. 4 p.4) [s1]

## Key idea (≤5 lines)

- Assumes the table is rectangular; one detected cell per row and per column is enough to recover all cells (Sec. 4 p.4) [s1]
- Each cell gives two points (start, end) per axis; 1-D DBSCAN clusters them into ruling lines (Sec. 4 p.4) [s1]
- eps = half the mean cell width (or height) for that axis; minPts = 2 (Sec. 4 p.4) [s1]

## Reported results

- GloSAT individual cells, table given: wF1 0.284 vs 0.047 without post-processing; coarse cells: 0.602 vs 0.385 (Table 2 p.4); all rows in results/results.csv r-1547 to r-1583 [s1]
- By table type on GloSAT individual cells: bordered 0.79, semi-bordered 0.31, borderless 0.023 wF1 (Table 3 p.5) [s1]

## Code / weights

- The paper gives the repository URL (p.2) [s1]
- Implemented in `dla/src/table_structure_analysis.py` (`run_dbs_1D`, `reconstruct_table`, `reconstruct_table_coarse_and_fine`), called from `dla/src/inference.py` and `dla/src/inference_regiongiven.py`; no code card yet (proposed `code/stuartemiddleton-glosat-table-dataset`) [s2]
- Curator note L-000208 (2026-12-19): both inference scripts pass eps=0.02 on cell coordinates normalised by the table width/height, a fixed value, not "half the average cell width/height" as the paper states (p.4) [s1] [s2]

## Open questions

- Which eps produced Table 2: the paper's rule (half the mean cell width/height) or the fixed eps=0.02 of the released scripts (curator check L-000208) [s1] [s2]

## Compute

- Not stated [s1]
