---
type: method
name: Hough Transform for Text Line Detection
family: classical_top_down
task: [text_line]
year_introduced: 2008
authors: [Louloudis, Gatos, Pratikakis, Halatsis]
key_paper: ""
code: []
status: drafted
last_updated: 2026-05-12
---

# Hough Transform for Text Line Detection

## TL;DR
Applies the Hough transform to connected component centroids to detect text lines as alignment peaks in angle-offset space; Louloudis et al. (2008) extend this with a block-based approach to accommodate varying skew across the page, achieving ~91–96% detection rates on IAM and ICDAR 2007.

## What it is / what it does
The Hough transform detects straight lines by having each connected component centroid vote for all lines (parameterised by angle θ and offset ρ) passing through it. Peaks in the Hough accumulator correspond to text lines.

The Louloudis et al. (2008, 2009) method proceeds in three stages. First, preprocessing extracts CCs, estimates average character height, and partitions the CC domain into three size sub-domains (small = noise, medium = character bodies, large = ascenders/non-text). Second, a block-based Hough transform divides the image into vertical blocks and applies the transform to medium-sized CC centroids in each block; peaks correspond to local text line segments with potentially different orientations across blocks. Third, post-processing merges detected segments from adjacent blocks using consistency checks on angle and position, reconnects split lines, and recovers missed lines.

Reported results: ~91.55% detection rate on IAM Handwriting Database; ~96% on ICDAR 2007 dataset.

## When to use it
- Documents with globally or locally skewed text lines.
- When the block-based variant can accommodate varying skew across the page.
- As a classical baseline with well-understood mathematical properties.
- Handwritten historical documents with moderately regular baselines.

## When NOT to use it
- Curved baselines (Hough assumes straight lines; extensions needed).
- Very short text lines (insufficient votes for reliable peaks).
- High quantization sensitivity from the Hough accumulator resolution.
- Dense documents where many CCs vote for spurious line hypotheses.

## How it connects
- Improves on: projection-profiles (handles skew through angle parameter)
- Related: docstrum (also uses CC analysis but through spectrum histograms), piecewise-projection-profiles (alternative skew handling)
- Datasets: IAM Handwriting Database, ICDAR 2007 handwriting segmentation contest

## Notes
The Hough transform assumes straight text lines, which limits its applicability to heavily curved Arabic manuscripts. For the LTU project it is best used as a comparison baseline on cleaner portions of manuscript pages, or on printed document sections.

## Sources
- Louloudis, G., Gatos, B., Pratikakis, I., & Halatsis, C. (2008). "Text line detection in handwritten documents." Pattern Recognition, 41(12), pp. 3758–3772.
- Louloudis, G., Gatos, B., Pratikakis, I., & Halatsis, C. (2009). "Text line and word segmentation of handwritten documents." Pattern Recognition, 42(12), pp. 3169–3183.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md`
