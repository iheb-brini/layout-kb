---
type: method
name: Piecewise Projection Profiles
family: classical_top_down
task: [text_line]
year_introduced: 2007
authors: [Arivazhagan, Srinivasan, Srihari]
key_paper: ""
code: []
status: drafted
last_updated: 2026-05-12
---

# Piecewise Projection Profiles

## TL;DR
Extends projection profiles to handle non-uniform skew by dividing the page into vertical strips, computing local projection profiles per strip, and stitching the resulting local line boundaries into continuous separating paths across the page.

## What it is / what it does
Standard projection profiles fail when skew varies across the page — a common problem in historical manuscripts where writers' hands drift or the page is warped. Piecewise projection profiles address this by dividing the document image into vertical strips (columns of pixels) and computing a separate horizontal projection profile for each strip.

Within each strip, line boundaries are detected as local minima. These local boundaries are then connected across strips — a "stitching" step — to form continuous line separator paths that can follow varying skew angles. The Arivazhagan et al. (2007) approach uses statistical modelling of the local projection profiles (Gaussian mixture models) to handle the variability inherent in handwritten documents.

Ha and Haralick (1995) earlier extended this concept to bounding-box projections rather than pixel projections, improving noise robustness. The HMM-based variant (Papavassiliou et al., 2010) further formalises the piecewise approach with Viterbi decoding.

## When to use it
- Documents with non-uniform skew that global projection profiles cannot handle.
- Handwritten documents with variable line spacing across the page.
- As a step up from simple projection profiles when skew is moderate.
- When computational simplicity is more important than handling touching components.

## When NOT to use it
- Severely curved baselines (seam carving or A* methods are more appropriate).
- Documents where inter-line gaps are filled by ascenders/descenders.
- Very dense manuscripts where strip-level projections give no clear minima.

## How it connects
- Improves on: projection-profiles (handles varying skew through local analysis)
- Improved by: hmm-gmm-lines (adds probabilistic modelling of piecewise profiles)
- Related: hough-transform (handles global skew differently), seam-carving (handles curved separators)

## Notes
Piecewise projection is a natural intermediate step between simple projections and more sophisticated path-finding methods. For the LTU Arabic manuscript project, it may offer modest gains over global projections on slightly skewed pages, but it still fails on densely packed text with interlinear commentary.

## Sources
- Arivazhagan, M., Srinivasan, H., & Srihari, S.N. (2007). "A Statistical Approach to Line Segmentation in Handwritten Documents." Proc. SPIE, vol. 6500, 65000T.
- Ha, J., Haralick, R.M., & Phillips, I.T. (1995). "Document page decomposition by the bounding-box projection." ICDAR 1995, pp. 1119–1122.
- Likforman-Sulem, L., Zahour, A., & Taconet, B. (2007). "Text line segmentation of historical documents: a survey." IJDAR, 9, pp. 123–138.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md`
