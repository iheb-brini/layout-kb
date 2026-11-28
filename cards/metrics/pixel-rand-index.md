---
id: metric/pixel-rand-index
type: metric
title: Rand index over foreground text pixels (TextBite evaluation)
aliases: ["Rand index", "TextBite Rand index", "foreground-pixel Rand index", "Rand score"]
blocks: [B4, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2503.16664v1
    where: "s1. arXiv v1 PDF, read in full on 2026-11-28: Sec. 1 pp. 2-3 (motivation, contribution 1); Sec. 3.4 pp. 8-10 (ground-truth construction, Rand index, behaviour); Figure 5 p. 9; Sec. 4 p. 10 (confidence intervals); Tables 3-4 pp. 13-14."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/evaluation/eval_labeling.py
    where: "s2. evaluation/eval_labeling.py at commit a235983: lines 22-32 (score_bites_segmentation), 35-43 (bootstrap), 49-77 (main). Fetched 2026-11-28, read only, not run."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/evaluation/common.py
    where: "s3. evaluation/common.py at commit a235983: lines 5-13 (get_bite_mask), 16-26 (get_hypothesis_segmentation). Fetched 2026-11-28, read only, not run."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/evaluation/produce_labeling.py
    where: "s4. evaluation/produce_labeling.py at commit a235983: line 22 (--pixel-threshold-method), lines 118-126 (get_thresholded_mask), 129-134 (get_textline_mask), 137-148 (get_label_studio_mask), 159 (prune_classes), 206-209 (final mask and save). Fetched 2026-11-28, read only, not run."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/README.md
    where: "s5. README.md at commit a235983, lines 63-69 (Evaluation). Fetched 2026-11-28."
links: [paper/arxiv-2503.16664, dataset/textbite, method/textbite-gnn, method/textbite-transformer, method/yolov11, code/dcgm-textbite-dataset]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Definition

- Proposed in `paper/arxiv-2503.16664` to evaluate logical page segmentation "as a clustering problem": segments are clusters of pixels in the page image (Sec. 1, p. 2) [s1]
- Only foreground text pixels inside annotated segments are scored; all other pixels are excluded (Sec. 3.4, pp. 9-10) [s1]
- Inputs per page: a ground-truth label map (one integer id per segment, 0 for excluded pixels) and the system's segments (Sec. 3.4, pp. 9-10; script lines 22-32) [s1] [s2]
- Formula as text: let S be the set of pixels with a non-zero ground-truth label. For every unordered pair of pixels in S, the pair agrees if the two pixels are in the same segment in both the ground truth and the system output, or in different segments in both. Rand index = number of agreeing pairs / number of all pairs in S (Sec. 3.4, p. 10) [s1]
- Range: 0 (no agreement) to 1 (perfect agreement) (Sec. 3.4, p. 10); the paper's tables print it multiplied by 100 (Tables 3-4, pp. 13-14) [s1]
- The index is the Rand index of Rand (1971), reference [27] of the paper, applied to pixels (Sec. 3.4, p. 10; reference [27], p. 16) [s1]
- A ground-truth pixel that the system assigns to no segment is "treated as assigned to an extra cluster" (Sec. 3.4, p. 10) [s1]
- Pixels that are background in the ground truth are not considered, so a system may output extra segments there (page numbers, page-level titles) without changing its score (Sec. 3.4, p. 10) [s1]
- Reference point given by the authors: with 10 % of the considered pixels misassigned, the Rand index is "typically around 0.83" (Sec. 3.4, p. 10) [s1]
- Dataset-level score: the mean of the per-page Rand indices (script lines 66-72) [s2]
- Uncertainty: 95 % confidence interval by bootstrapping (Sec. 4, p. 10) [s1]

## How the ground-truth pixel labels are built

- Step 1: the annotated bounding boxes of a segment (linked by relations) are drawn as one mask per segment (Figure 5a-b, p. 9; script lines 137-148) [s1] [s4]
- Step 2: the masks are intersected with the text-line polygons detected by PERO-OCR, so that larger empty areas inside boxes do not count (Sec. 3.4, p. 9; script lines 129-134) [s1] [s4]
- Step 3: the result is intersected with an adaptive threshold of the image, "with the threshold value estimated dynamically from a patch of 301x301 pixels" (Sec. 3.4, pp. 9-10) [s1]
- In the script, step 3 is `cv2.adaptiveThreshold` with mean method, block size 301 and constant 2 on the grey image (default `--pixel-threshold-method adaptive`; lines 22 and 118-126) [s4]
- The final label map is the product of the three masks, saved as one `.npy` file per page (lines 206-209) [s4]
- Page-number boxes are excluded from the evaluation (Sec. 3.2, p. 7 of the paper); the script removes the classes "note", "image", "image-desc" and "page-number" before building the masks (line 159) [s1] [s4]

## Reference implementation

- Repository: https://github.com/DCGM/textbite-dataset, file `evaluation/eval_labeling.py`, function `score_bites_segmentation` (lines 22-32) [s2]
- It keeps the pixels where the reference label is non-zero and calls `sklearn.metrics.rand_score(reference_pixels, hypothesis_pixels)` (lines 27-32) [s2]
- The call is `rand_score`, the unadjusted index; no chance-adjusted variant is computed (line 32) [s2]
- Usage: `eval_labeling.py --ref-dir <folder of .npy labels> --hyp-dir <folder of .json predictions>` (lines 13-19; README lines 67-69) [s2] [s5]
- Prediction file: a list of segments, each a list of polygons, each polygon a list of points (README line 69; common.py lines 16-19) [s5] [s3]
- Rasterisation of a prediction: each segment's polygons are filled and the segment index (starting at 1) is added into a uint8 label map; pixels in no polygon keep label 0 (common.py lines 5-26) [s3]
- Bootstrap: 1,000 resamples with replacement of the list of per-page scores; the interval is the 2.5th and 97.5th percentile of the resampled means (lines 35-43 and 74) [s2]
- Script to rebuild the ground-truth label maps from a Label Studio export, images and PAGE-XML: `evaluation/produce_labeling.py` (lines 16-30 and 151-209) [s4]

## Known pitfalls

- Missing predictions: a page without a prediction file is skipped with a warning and is left out of the mean, not counted as zero (lines 58-64 and 72-77) [s2]
- Overlapping predicted segments: label maps are summed, so a pixel covered by segments i and j gets label i + j in a uint8 array (common.py lines 22-24) [s3]
- At most 255 predicted segments per page: the function asserts `len(hypothesis) < 256` (common.py line 20) [s3]
- The bootstrap uses `np.random.choice` with no seed set in the script, so the interval bounds vary between runs (lines 35-43) [s2]
- The ground-truth pixels depend on an OCR system's text-line detection and on a threshold; the authors call them "not gold-label in a strict sense" (Sec. 3.4, p. 10) [s1]
- Text omitted by the text-line detector or by the threshold drops out of the evaluation: "the result is just a decreased weight of the specific segment" (Sec. 3.4, p. 10) [s1]
- The score does not measure the order of segments or of boxes inside a segment; it compares pixel groupings only (Sec. 3.4, p. 10) [s1]
- Class labels (title against text) are not scored; an enclosed title box "has no effect on the evaluation" (Sec. 3.2, p. 7) [s1]
- The detector-only baseline, which outputs every detected region as its own segment, scores 83.9 % on the TextBite test portion (Table 4, p. 14; Sec. 4.1, p. 11) [s1]
- The paper does not state the number of bootstrap resamples; the value 1,000 comes from the script (Sec. 4, p. 10; script line 74) [s1] [s2]

## Which datasets use it

- `dataset/textbite`: official metric; test and validation scores of three baselines in Tables 3-4 of `paper/arxiv-2503.16664` (pp. 13-14) [s1]
- The authors state that, to their knowledge, no existing benchmark uses a similar evaluation strategy (Sec. 2.1, p. 3) [s1]
- In `results/inbox/L-000029.csv`, rows with this metric give the value in percent and the 95 % interval in `conditions` [s1]
