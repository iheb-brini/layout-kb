---
id: metric/line-matched-cer
type: metric
title: Line-Matched CER
aliases: ["CER on predicted line boxes", "IoU-matching CER", "OOD AVG gap with Baseline"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2611.24726v1
    where: "s1: PDF v1, 12 pages; section, table and page given on each line (same text as https://arxiv.org/html/2611.24726v1)"
  - url: https://github.com/LTU-Machine-Learning/Generalize_Text-line_Segmentation/tree/604674e589ba767300f3bfe9c2b7f8339ae52b5c
    where: "s2: repository at commit 604674e (head of main, 2026-09-02): README.md section 'Line-Matched CER'; Hi-SAM/utils/HTR_CRNN/evaluate/htr_eval_fn.py; Hi-SAM/utils/HTR_CRNN/data/sorter/sort_bb_label.py; Hi-SAM/12DatasetEval_stage2.py; file and line given on each line; read as text on 2026-11-28, nothing run"
links:
  - paper/arxiv-2611.24726
  - code/ltu-machine-learning-generalize-text-line-segmentation
  - metric/coco-map
  - method/hi-sam
  - method/yolov8
  - method/rt-detr
  - dataset/bentham-r0
  - dataset/norhand-v3
  - dataset/riksarkivet-bergskollegium-relationer-och-skrivelser
  - dataset/riksarkivet-goteborgs-poliskammare-fore-1900
  - dataset/read-2016
  - dataset/nuremberg-letterbooks
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Definition

- A recognition-based score for text-line detection: a fixed recogniser reads the predicted line boxes of a page, and the character error rate against the ground-truth transcription is the score; lower is better (Sec. 3.2, p. 4-5; Table 3, p. 7). [s1]
- The paper calls it "CER"; the name "Line-Matched CER" is the authors' own, from their repository README (README.md, section "Line-Matched CER"). [s2]
- Base formula as text: CER = (S + I + D) / N, with S substitutions, I insertions, D deletions from the Levenshtein edit distance, and N the number of characters in the ground truth (Sec. 3.2, Eq. 1, p. 4). [s1]
- Matching step: compute the IoU between every predicted box and every ground-truth box of the page, then apply the Hungarian algorithm to get the optimal one-to-one assignment (Sec. 3.2, p. 4). [s1]
- Reason given for matching: predicted boxes are not guaranteed to follow top-to-bottom reading order and some lines are not detected (Sec. 3.2, p. 4). [s1]
- Per matched pair, the edit distance between the recognised text of the predicted box and the transcription of the ground-truth line is computed (Sec. 3.2, p. 5). [s1]
- Unmatched boxes: "the standard CER penalties for insertions and deletions are also applied when the number of predicted boxes differs from the number of ground-truth boxes" (Sec. 3.2, p. 5). [s1]
- Aggregation: edit distances are summed over all lines and pages of the split and divided by the total number of characters N (Sec. 3.2, p. 5). [s1]
- Reported in percent (Table 3 caption, p. 7). [s1]
- Derived score "OOD AVG gap with Baseline": for one trained detector, the mean over its out-of-domain test sets of (CER on predicted boxes minus CER on ground-truth boxes), in percentage points (Table 3, last column, p. 7; Sec. 4.4, p. 8). [s1]
- The reference row "GT-Boxes" is the CER of the same recogniser when it reads the ground-truth boxes of the test split (Table 3, first row, p. 7; Sec. 4.4, p. 8). [s1]
- The recogniser is a CRNN trained once per dataset on lines cut with the ground-truth boxes; the paper describes no retraining on predicted boxes (Sec. 3.4, p. 5; Sec. 3.6, p. 6). [s1]

## Reference implementation

- Repository: github.com/LTU-Machine-Learning/Generalize_Text-line_Segmentation; the README names `Hi-SAM\utils\HTR_CRNN\evaluate\htr_eval_fn.py` as the file to copy (README.md, section "Line-Matched CER"). [s2]
- Class `HTRScores`, method `__call__(file_id, lines_bb_pred)`: reads ground-truth line boxes and text from one XML file per page (`TextLine` / `Coords points` / `TextEquiv` / `Unicode` elements), takes predicted boxes as [x1, y1, x2, y2], and returns page CER and WER plus the running sums of edit distance and character count (Hi-SAM/utils/HTR_CRNN/evaluate/htr_eval_fn.py, docstring lines 21-58, method from line 190). [s2]
- Matching: `find_IoU_with_GT_Match` computes `torchvision.ops.box_iou` and calls `scipy.optimize.linear_sum_assignment` on the cost matrix 1 - IoU (Hi-SAM/utils/HTR_CRNN/data/sorter/sort_bb_label.py, lines 25-52). [s2]
- Edit distance: the `editdistance` package, on line strings after replacing double spaces by single spaces (htr_eval_fn.py, lines 5, 237-243). [s2]
- Extra predicted line (no ground-truth partner): every character of its recognised text counts as an error (htr_eval_fn.py, lines 258-272). [s2]
- Missed ground-truth line (no predicted partner): every character of its transcription counts as an error (htr_eval_fn.py, lines 280-289). [s2]
- The same class also returns a word error rate computed the same way; the paper reports CER only (htr_eval_fn.py, lines 248-254; Table 3, p. 7). [s2] [s1]

## Known pitfalls

- Every value comes from one CRNN per dataset that the authors trained on ground-truth boxes; the paper reports no value obtained with a second recogniser, so it does not show how much the score changes with the recogniser (Sec. 3.4, p. 5; Sec. 3.6, p. 6). [s1]
- The recognisers were trained on ground-truth boxes, and the authors note that Hi-SAM's predicted regions are "somewhat more extensive" than those boxes (Sec. 5.1, p. 10). [s1]
- Boxes, not polygons, are matched and cropped: masks from Hi-SAM and YOLO are converted to bounding boxes first (Sec. 3.5, p. 6). [s1]
- Denominator in the code differs from the formula in the paper: for an extra predicted line the code adds the length of the recognised text to the character total as well as to the error total (`nb_total_letter += len(pred_line_txt)`, htr_eval_fn.py, line 271), while the paper defines N as the number of ground-truth characters (Sec. 3.2, p. 4). [s2] [s1]
- In the code the assignment has no minimum IoU: `linear_sum_assignment` pairs boxes even when their IoU is 0 (sort_bb_label.py, lines 45-52). [s2]
- In the code, the blocks that count extra and missed lines sit inside `if len(predictions_text) != 0:` (htr_eval_fn.py, lines 235, 258, 280), and `predict_text` returns an empty list when it gets no valid box (lines 146-186), so a page with no predicted box adds no errors and no characters to the sums it returns. [s2]
- The split-level script adds those page sums without a separate case for empty pages (Hi-SAM/12DatasetEval_stage2.py, lines 416-422). [s2]
- Whether the file at this commit is the exact version behind Tables 3 and 5 is not stated; the three points above come from reading the code, not from running it. [s2]
- The ground truth of four of the nine datasets (Riksarkivet) was, to the authors' knowledge, produced by an HTR model and not corrected in detail (footnote 2, p. 4). [s1]
- The paper gives no correlation or rank comparison between this score and mAP; the case against mAP is made with one schematic example and the two result tables (Sec. 4.3, p. 7; Fig. 3, p. 8; Sec. 5.2, p. 10). [s1]

## Which datasets use it

- In `paper/arxiv-2611.24726`: test splits of Bentham, NorHand v3 books 72702 and 331861, Riksarkivet BK 1, BK 2, GBG 1, GBG 2, READ 2016 and Nuremberg LB 3 (Table 3, p. 7; Table 5, p. 9). [s1]
- Values on ground-truth boxes for those nine sets, in the same order: 2.22, 1.61, 3.09, 3.40, 2.48, 4.60, 2.96, 3.99, 5.02 % (Table 3, row "GT-Boxes", p. 7). [s1]
- In `results/inbox/` rows from this paper use `metric/line-matched-cer`, with the training data of the detector written in `conditions`. [s1]
