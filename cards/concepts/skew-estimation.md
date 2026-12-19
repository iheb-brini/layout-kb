---
id: concept/skew-estimation
type: concept
title: Skew estimation (document skew angle detection)
aliases: ["skew detection", "skew angle estimation", "deskewing", "skew correction"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s1
    where: "paper/s2-10885035 (Cattoni, Coianiz, Messelodi, Modena, ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 2 pp. 4-5, Sec. 3 pp. 5-13, Tables 1-2 pp. 14-15. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
  - url: https://web.archive.org/web/20160408210141id_/http://haralick.org/conferences/geometric_logical.pdf   # s2
    where: "paper/doi-10-1109-cvpr-1994-323855 (Haralick, CVPR 1994, pp. 385-390), Wayback copy of the author scan, image only, sha256 7ff84c31...b0a5; locations are PDF pages 1-6 (no printed page numbers). Read 2026-12-19 (added by L-000101)."
links: [paper/s2-10885035, concept/docstrum, concept/whitespace-analysis, paper/doi-10-1109-cvpr-1994-323855]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a review (secondary source); the primary papers it cites are not yet carded [s1]

## Definition

- Skew estimation detects the deviation of the document orientation angle from the horizontal or vertical direction (Sec. 2, p. 4) [s1]
- It is a preprocessing module of geometric layout analysis; it may run on the input image, after binarization, or only on text regions after page decomposition (Sec. 2, p. 5) [s1]

## Why it matters for layout

- Many page decomposition methods require a deskewed input; others handle one skew angle, and a few handle differently skewed regions on one page (Sec. 4.5, p. 38) [s1]
- The review says small skew is often introduced by copying or scanning, and flat-bed scanning at high rates made the no-skew assumption unreliable (Sec. 2, p. 4) [s1]

## Related methods / metrics

- Families listed by the review: projection-profile analysis, Hough transform, nearest-neighbour clustering of connected components, cross-correlation between lines; also gradient analysis, Fourier spectrum, morphological transforms and subspace line detection (SLIDE) (Sec. 3, p. 5) [s1]
- Projection profile: compute a profile per candidate angle and pick the angle that optimises an objective ("premium"), e.g. Postl: sum of squared differences between successive bins; Baird: sum of squared bins over bounding-box bottom midpoints with coarse-to-fine angle search (Sec. 3.1, pp. 5-6) [s1]
- Hough transform: each black pixel maps to ρ = x cos θ + y sin θ; aligned pixels give peaks; variants reduce the number of points mapped (Sec. 3.2, p. 7) [s1]
- Nearest-neighbour clustering: e.g. the docstrum estimates skew as the mode of the smoothed histogram of nearest-neighbour angles; see `concept/docstrum` (Sec. 3.3, p. 9) [s1]
- Cross-correlation: estimate skew from vertical shifts that best correlate profiles or signatures of vertical strips (Sec. 3.4, p. 10) [s1]
- Trade-offs stated by the review: projection-profile and Hough accuracy is set by angle step / θ resolution at the cost of time; Hough needs much memory and struggles with sparse text; nearest-neighbour methods need costly connected components but best handle multiple skews; correlation methods need an a priori maximum skew but are fast (Sec. 3.6, pp. 12-13) [s1]
- No common database of skewed documents was used, so accuracy and time could not be compared rigorously; Tables 1-2 list each method's declared skew range and accuracy (Sec. 3.6, p. 13; Tables 1-2, pp. 14-15) [s1]

## Canonical sources

- Review: Cattoni et al. 1998, Sec. 3 (pp. 5-13) [s1]
- Primary works it cites include Postl 1986 [16], Baird 1987 [17], Srihari & Govindaraju 1989 [21], O'Gorman 1993 [29], Yu & Jain 1996 [27] (refs, pp. 58-59) [s1]

## Note from paper/doi-10-1109-cvpr-1994-323855 (scout, L-000101, 2026-12-19)

- Haralick 1994 reviews three skew methods, results as quoted (secondary); rows in `results/inbox/L-000101.csv` (Sec. 2, PDF pp. 3-4) [s2]
- Hinds et al. 1990: Hough transform of a burst image from a 4x-subsampled 300 dpi page; rotation angle correct on all 13 test images (Sec. 2, PDF p. 3) [s2]
- Ishitani 1993: skew as the angle that maximises the variance of white-to-black transition counts along lines, angle step .01 degree; 40 images at 300 dpi, within .12 degrees (Sec. 2, PDF p. 3) [s2]
- Ittner & Baird 1993: angle that optimises alignment of projected connected-component centres, iterative; within 3 minutes of arc, failing perhaps one in a thousand images (Sec. 2, PDF pp. 3-4) [s2]
