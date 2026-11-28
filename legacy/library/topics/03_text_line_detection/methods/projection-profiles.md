---
type: method
name: Projection Profiles
family: classical_top_down
task: [text_line, layout]
year_introduced: 1984
authors: [Nagy, Seth]
key_paper: ""
code: []
status: drafted
last_updated: 2026-05-12
---

# Projection Profiles

## TL;DR
One of the oldest text line segmentation techniques: summing foreground pixel counts row by row to produce a histogram whose peaks correspond to text lines and whose valleys correspond to inter-line gaps.

## What it is / what it does
A horizontal projection profile is computed by summing the number of foreground (black) pixels in each row of the binarised document image. The result is a 1D histogram. In well-separated printed text, this histogram shows a clear alternating pattern: high peaks where text lines reside and deep valleys at inter-line gaps. Text line boundaries are detected by identifying minima in the profile, typically using a threshold based on the average or median peak height.

The approach can operate on raw pixel projections or on projections of connected component bounding boxes (the Ha et al. 1995 improvement), which reduces noise sensitivity. Vertical projection profiles work analogously for column detection.

Projection profiles are O(n) in image area — among the fastest possible segmentation approaches. They form the basis for several more sophisticated methods (piecewise projection profiles, HMM-based line detection).

## When to use it
- Clean printed documents with uniform horizontal line spacing.
- Fast first-pass segmentation before more precise refinement.
- As a preprocessing step to estimate average line height and spacing.
- Single-column documents without significant skew.

## When NOT to use it
- Skewed documents: even small rotations broaden peaks and fill valleys.
- Overlapping ascenders/descenders: valleys disappear.
- Multi-column documents without prior column separation.
- Heavily degraded documents with noise artifacts filling inter-line gaps.

## How it connects
- Improves on: (foundational; no prior standard text line segmentation method)
- Improved by: piecewise-projection-profiles (local strips handle varying skew), hmm-gmm-lines (probabilistic modelling of profiles), xy-cut (uses projection in both axes recursively)
- Related: rlsa (another simple 1D analysis method), docstrum (bottom-up alternative that handles skew)

## Notes
Projection profiles remain in use as the fastest possible first-pass for clean uniform documents. For Arabic manuscripts with dense diacritics and interlinear commentary, they fail because the baseline profiles do not show clean valleys. They serve as a useful lower-bound baseline.

## Sources
- Nagy, G. & Seth, S.C. (1984). "Hierarchical Representation of Optically Scanned Documents." ICPR 1984.
- Ha, J., Haralick, R.M., & Phillips, I.T. (1995). "Document page decomposition by the bounding-box projection." ICDAR 1995, pp. 1119–1122.
- Likforman-Sulem, L., Zahour, A., & Taconet, B. (2007). "Text line segmentation of historical documents: a survey." IJDAR, 9, pp. 123–138.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md`
