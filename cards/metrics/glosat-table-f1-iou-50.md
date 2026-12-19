---
id: metric/glosat-table-f1-iou-50
type: metric
title: "GloSAT table-detection F1 at IoU 0.5 (eval_ICDAR.py)"
aliases: ["GloSAT table F1 @0.5", "eval_ICDAR.py table precision/recall", "glosat_protocol table_iou0.5"]
blocks: [B5]
status: found
scope: in
sources:
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/dla/src/eval_ICDAR.py
    where: "s1. Reference script at commit 5cb52d2, raw file sha256 9c31fc71…aac50, fetched 2026-12-19: line 25 (box area), lines 27-39 (IoU), lines 41-63 (calculate_scores), lines 65-71 (arguments gt, output, --IoU_threshold, default 0.5), lines 81-109 (loop over output files, table and cell regions), lines 111-117 (precision, recall, mean IoU printed; no F1)"
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/README.md
    where: "s2. README at commit 5cb52d2, raw file sha256 45e7376c…81252, fetched 2026-12-19: lines 264, 273, 281, 309, 318 (table-detection evaluation with eval_ICDAR.py --IoU_threshold 0.1, results folder first, GT folder second); lines 333, 344, 355, 366, 441, 452 (eval_ICDAR.py --IoU_threshold 0.5 on structure outputs)"
  - url: https://eprints.soton.ac.uk/450279/1/GloSAT_HIPS2021_12_05_2021.pdf
    where: "s3. GloSAT HIP-2021 paper (paper/doi-10-1145-3476887-3476890), author-submitted version, read in full from Wayback snapshot 20260410095126 (sha256 6d946d1e…e052): pp.4-5 metric text names only cTDaR-19 weighted average F1 and row/col F1; Table 2 p.4 has no table-detection P/R/F1 column"
  - url: results/results.csv
    where: "s4. Rows with metric = metric/glosat-table-f1-iou-50, read 2026-12-19: r-0251 and r-0254 (both kind reproduced, method/table-transformer, dataset/glosat, test)"
  - url: runs/20261129-experimenter-tatr-det-pub1m-glosat
    where: "s5. Our run (experiment E-B5-03): command.txt line 4 (eval_ICDAR.py <GT Test/Coarse/ICDAR> <pred icdar> --IoU_threshold 0.5); glosat_table_iou0.5.txt (raw script output); metrics.json glosat_protocol.table_iou0.5 (precision 0.7875, recall 0.3559, f1 0.4903)"
  - url: runs/20261129-experimenter-tatr-det-ft-glosat
    where: "s6. Our run (experiment E-B5-03): command.txt line 5 (eval_ICDAR.py <GT> <pred> --IoU_threshold 0.5); glosat_table_iou0.5.txt (Table precision 0.99435, recall 0.99435); metrics.json glosat_protocol.table_iou0.5 f1 0.99435"
links: [dataset/glosat, paper/doi-10-1145-3476887-3476890, metric/ctdar-weighted-f1, metric/glosat-row-f1, metric/glosat-col-f1, metric/region-f1-iou50, metric/coco-ap50, method/table-transformer]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Primary source

- No paper defines this metric; the GloSAT paper reports only cell weighted F1 and row/col F1, with no table-detection P/R/F1 (pp.4-5; Table 2 p.4) [s3]
- The defining source is the official script `dla/src/eval_ICDAR.py`, which prints table precision and recall (lines 111-117) [s1]
- The script prints no F1; our runs compute F1 = 2PR/(P+R) from its printed table P and R (metrics.json glosat_protocol.table_iou0.5) [s1] [s5] [s6]
- "IoU 0.5" is the script's default threshold (line 71); the README uses 0.1 for table detection (lines 264-318) [s1] [s2]

## Definition

- Boxes are axis-aligned [x1, y1, x2, y2]; IoU = intersection area / (area1 + area2 - intersection area) (lines 25-39) [s1]
- For each GT table, every predicted table with IoU strictly greater than the threshold is a hit; the first hit is a true positive (lines 46-55) [s1]
- Further hits on the same GT table are "duplicated positives"; they count as neither TP nor FP (lines 51-52, 61) [s1]
- A GT table with no hit is a false negative (lines 57-58) [s1]
- FP per page = max(number of predictions - TP - duplicated positives, 0) (line 61) [s1]
- TP, FP, FN are summed over all pages; precision = TP/(TP+FP), recall = TP/(TP+FN) (lines 102-114) [s1]
- F1 (our addition) = 2 × precision × recall / (precision + recall) [s5]
- The same script scores cells with the same rule (lines 99-100, 117); this card covers only the table line [s1]

## Reference implementation

- `python3 dla/src/eval_ICDAR.py <gt_folder> <output_folder> --IoU_threshold 0.5`; both folders hold cTDaR-19 ICDAR XML files with the same file names (lines 65-84) [s1]
- Output line: "Table: Precision: … Recall: … Mean IoU: …" (line 116) [s1]

## Known pitfalls

- Matching is not one-to-one: one prediction can be the TP for several GT tables, since predictions are not removed once matched (lines 46-55) [s1]
- Duplicate predictions on one GT table are not penalised as FP (lines 51-52, 61) [s1]
- Only files present in the output folder are scored (lines 81-82): a page with no prediction file adds no FN [s1]
- The script declares arguments in the order (gt, output) (lines 66-67), but the README commands pass the results folder first and the GT folder second (e.g. line 264), which swaps the roles of GT and predictions [s1] [s2]
- Our runs pass GT first, as the script declares (command.txt lines 4-5) [s5] [s6]
- The threshold test is strict (IoU > t, line 49), and `--IoU_threshold 0` falls back to 0.5 because 0 is falsy (line 71) [s1]
- The score depends on which predicted boxes are written to the XML; our runs kept only boxes with score >= 0.5 (r-0251, r-0254 conditions) [s4]
- It is not COCO AP50: no ranking by score, no precision-recall curve [s1]

## Datasets that use it

- GloSAT table detection, Test/Coarse/ICDAR as GT (README line 264; our runs) [s2] [s5]
- The README runs the script at IoU 0.1 for table detection and at 0.5 on structure outputs; no published number at 0.5 for table detection was found (lines 264-366) [s2] [s3]

## Reported results

- None: the GloSAT paper gives no table-detection P/R/F1 (Table 2 p.4) [s3]

## Reproduced results (our runs)

- r-0251: TATR zero-shot PubTables-1M weights, GloSAT test, F1 0.490272 (P 0.7875, R 0.3559; 85 boxes with score >= 0.5) [s4] [s5]
- r-0254: TATR fine-tuned on GloSAT Train, GloSAT test, F1 0.99435 (P 0.99435, R 0.99435) [s4] [s6]

## Open questions

- Which threshold the authors used for any unpublished table-detection numbers is not stated beyond the README's 0.1 [s2] [s3]
