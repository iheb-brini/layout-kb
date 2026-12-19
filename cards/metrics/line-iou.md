---
id: metric/line-iou
type: metric
title: Line IU (line-level intersection over union)
aliases: ["Line IU", "LIU", "Line IoU", "Line Intersection over Union"]
blocks: [B3]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2509.12965v1            # s1
    where: "Sec. 4 Evaluation Protocol, pp. 12-13, Eq. (1) and the two paragraphs on PIU and LIU (FEST competition report)"
  - url: https://sites.google.com/view/avml-lab-fest-icdar2025/rules   # s2
    where: "FEST competition website, page 'Rules', section 'Evalutation', read 2026-11-28"
  - url: https://arxiv.org/abs/2509.12965v1            # s3
    where: "Table 1 p. 12, Table 2 and caption p. 14, Sec. 5 pp. 13-14"
  - url: https://arxiv.org/abs/2509.12965v1            # s4
    where: "References, pp. 16-17, entries [4] (Gatos, Stamatopoulos, Louloudis, ICFHR 2010 handwriting segmentation contest) and [18] (Simistira et al., DIVA-HisDB, ICFHR 2016)"
  - url: https://arxiv.org/html/2509.12965v1           # s5
    where: "whole text searched 2026-11-28 for 'per page', 'per image', 'evaluation tool', 'github', 'one-to-many', 'instance label': no statement on page aggregation, no link to an implementation ('github' occurs only in reference [9], Ultralytics)"
  - url: https://arxiv.org/pdf/2101.07542v1            # s6
    where: "paper/arxiv-2101.07542 (VML-MOC), Sec. V 'Evaluation', footnote 2, Eqs. 5 and 7-9, Sec. V.C, PDF pp. 4-5 (added by scout, L-000201, 2026-12-19)"
links: [paper/arxiv-2509.12965, dataset/u-diads-tl, metric/pixel-iou, metric/line-f-measure, dataset/diva-hisdb, paper/arxiv-2101.07542, dataset/vml-moc]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- This card records Line IU as the ICDAR 2025 FEST competition defines it; the report says it follows "the two most prominent evaluation benchmarks available in the literature [18,4]", which were not read for this card. [s1] [s4]
- Formula as text: IU = TP / (TP + FP + FN). [s1]
- For Line IU the counts are line instances: "TP represents correctly detected lines, FP represents extra (false) lines, and FN represents missed lines". [s1]
- Matching: "a component-wise overlap is computed. A match is confirmed if both pixel-level precision and recall exceed a threshold of 75%." [s1]
- The competition website words the same rule on connected components: a predicted and a ground-truth connected component match "if both the pixel precision and recall of the components exceed a threshold of 75%. If the pixel precision is below the threshold, it is considered a FP, and if the recall is below the threshold, it is considered a FN." [s2]
- Range 0 to 1, higher is better; FEST prints it as a fraction (for example 0.961). [s3]
- Companion metric: Pixel IU (`metric/pixel-iou`) uses the same formula with pixel counts, where TP are correctly predicted text line pixels, FP background pixels labelled as text and FN missed text pixels. [s1]

## Reference implementation
- None is linked in the report. [s5]
- The competition rules say "We provide the Python script with the evaluation code, which we will use for our final test"; the Rules page holds no link to the script. [s2]

## How FEST uses it
- "All metrics are computed individually for each manuscript. The final ranking on the leaderboard is based on the average Line IU score across the three manuscripts". [s1]
- Evaluation data: 15 private test images per manuscript of U-DIADS-TL (`dataset/u-diads-tl`). [s1]
- Top values in FEST: PERO 0.961, SRCB 0.924, CV-Group 0.897 (average of three manuscripts). [s3]

## Known pitfalls
- Aggregation is not specified: the report does not say whether TP, FP and FN are pooled over the 15 test pages of a manuscript or whether a per-page IU is averaged. [s5]
- The pixel-level precision and recall of a pair of lines are not written as formulas, and the handling of a predicted component that overlaps several ground-truth lines (or the reverse) is not described. [s1] [s5]
- The website wording assigns an FP when precision is below the threshold and an FN when recall is below it; whether a pair that fails both counts once or twice is not stated. [s2]
- The matching threshold is 75% in FEST; a Line IU computed with another threshold is not comparable. [s1]
- Line IU and the MatchScore-based scores can diverge strongly on the same output: the rank-3 FEST system has average Line IU 0.897 and Recognition Accuracy 0.167 (`metric/line-f-measure`); the report gives no explanation. [s3]
- The report takes the metric from DIVA-HisDB and the ICFHR 2010 contest without saying which of the two defines Line IU or whether the 75% threshold is theirs; this must be checked against those sources before comparing numbers across datasets. [s1] [s4]

## Which datasets use it
- U-DIADS-TL in the ICDAR 2025 FEST competition (ranking metric). [s1]
- The report cites DIVA-HisDB (ref. [18]) as one origin of its metrics; usage there is not verified by this card. [s1] [s4]

## Note added 2026-12-19 (scout, L-000201): ICDAR2017 evaluator as described for VML-MOC
- The VML-MOC paper names the ICDAR2017 line segmentation evaluator (github.com/DIVA-DIA/DIVA_Line_Segmentation_Evaluator) as its tool. [s6]
- Matching there: IU = intersecting foreground pixels / union foreground pixels for each GT-prediction polygon pair; pairs with maximum IU are matched. [s6]
- Line IU = CL / (CL + ML + EL); a line is correct if line precision and line recall are both above 0.75, missed if recall is below, extra if precision is below. [s6]
- Aggregation in that paper: per-page line IU averaged over the test pages ("mean line IU"). [s6]
