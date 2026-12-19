---
id: method/projection-profile
type: method
title: "Projection-profile text-line segmentation"
aliases: ["projection profile", "projection-based text line segmentation", "horizontal projection profile line finder", "pp", "piecewise projection profiles"]
blocks: [B3, B0]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/0704.1267   # s1
    where: "paper/arxiv-0704.1267 (Likforman-Sulem, Zahour & Taconet, IJDAR 9, 2007), arXiv preprint sha256 0f7bb3274e71e31a20d904d68f2fdf3147054c21f713f12a3f581dd3159e4e73, read in full 2026-12-19; printed preprint pages: Sec. 1 p. 3; Sec. 2.4 p. 5; Sec. 3 p. 7; Sec. 3.2 pp. 8-9 (formula, Fig. 5); Sec. 3.8 pp. 16-17; Table 1 p. 21; Sec. 4 pp. 22-23"
  - url: results/results.csv   # s2
    where: "rows with method = method/projection-profile on 2026-12-19: reproduced r-0779, r-0782, r-0785 (cBAD 2017 test, E-B3-01, run runs/20261217-experimenter-classical-baselines-cbad2017); no reported rows"
  - url: experiments/E-B3-01/README.md   # s3
    where: "repository file at commit 969c3af: 'pp' method description L55-57; parameter choice L65-67; sources note L77 ('Projection profile is the textbook method (no single source followed); its factors are ours')"
  - url: experiments/E-B3-01/lines.py   # s4
    where: "repository file at commit 969c3af: docstring L17-21 (pp steps); PP parameter dict L52; lines_pp L108-163 (variance deskew L119-125, Gaussian smoothing L136, find_peaks L139, minima cuts L142, gap split L155-162)"
  - url: runs/20261217-experimenter-classical-baselines-cbad2017/notes.md   # s5
    where: "run notes of E-B3-01 at commit 969c3af: timing L15-16"
links: [paper/arxiv-0704.1267, method/xy-cut, method/rlsa, concept/xy-cut, concept/skew-estimation, dataset/read-bad, metric/cbad-f-value]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

No single paper introduces this method: the defining source used here is a survey that describes it as "commonly used for printed document segmentation" (Sec. 3.2, p. 8) [s1]
The repo's own implementation follows no single source either (README L77) [s3]

## What it is (≤5 lines)

- Text-line segmentation by summing ink along the text direction and reading lines from the peaks and the gaps between them in the resulting profile curve (Sec. 3.2, p. 8) [s1]
- One of six families in the survey's taxonomy of text-line segmentation, next to smearing, grouping, Hough, repulsive-attractive network and stochastic methods (Sec. 1, p. 3; Sec. 4, p. 22) [s1]
- Its output is a set of linear separating paths, i.e. strips between consecutive separators (Table 1, p. 21; Sec. 2.4, p. 5) [s1]

## Paradigm

- Rule-based; no learning (Sec. 3.2, pp. 8-9) [s1]

## Inputs / outputs

- Input: a page or zone image; f(x, y) are pixel values, the survey's surveyed methods use pixels, segmentation points or text blocks as units (Sec. 3.2, p. 8; Table 1, p. 21) [s1]
- Output: text lines as strips delimited by separating lines (linear or piecewise-linear paths) (Table 1, p. 21; Sec. 2.4, p. 5) [s1]

## Key idea (≤5 lines)

- Profile, as printed: profile(y) = sum over 1 ≤ x ≤ M of f(x, y); the survey calls this the "vertical" projection profile (summing along the horizontal axis for each y) (Sec. 3.2, p. 8, Fig. 5) [s1]
- Variants project black/white transitions (Marti and Bunke [35]) or numbers of connected components instead of pixels; the curve may be smoothed by a Gaussian or median filter to remove local maxima [33]; lines come from its maxima and minima (Sec. 3.2, p. 8) [s1]
- Skew: project along a skew angle found first, e.g. by a Hough transform on the whole page (Shapiro et al. [49]); low maxima are discarded relative to the highest one; strips are delimited by minima around each maximum (Sec. 3.2, p. 8) [s1]
- Piecewise projections: divide the page into vertical strips and compute a profile in each to follow skew or moderate fluctuation (Zahour et al. [58]; eight equal columns in [58][59]; Pal and Datta [41] for Bangla) (Sec. 3.2, p. 8; Sec. 3.8, p. 17) [s1]
- Antonacopoulos and Karatzas [3]: each profile minimum is a candidate cut, scored by its distance to adjacent candidates against the histogram of such distances; the best one anchors the rest (Sec. 3.2, p. 8) [s1]

## Known limitations (from the source)

- Short lines give low peaks; very narrow lines, or lines with many overlapping components, give no significant peak (Sec. 3.2, p. 8) [s1]
- The profile is not sensitive to writing fragmentation (Sec. 3.2, p. 8) [s1]
- Suitable for clearly separated lines; copes with few overlapping or touching components because long lines smooth noise and overlap; the straight separator may cut through overlapping components, which can be fixed afterwards (Sec. 4, p. 22) [s1]
- Needs local extensions (piecewise projections) for fluctuating lines (Sec. 4, p. 22) [s1]

## Reported results

- No reported rows in `results/results.csv`; the survey quotes no score for any projection method (Shapiro et al.: 200 pages, no score) (Sec. 3.2, p. 8) [s1] [s2]

## Reproduced results (our runs)

- cBAD 2017 (READ-BAD) test, experiment E-B3-01, `metric/cbad-f-value`, CPU only [s2]
- r-0779: Track A (539 pages), GT text regions given as zones, F = 0.7799 (P 0.7019, R 0.8773) [s2]
- r-0782: Track A, whole page, F = 0.6444 (P 0.5169, R 0.8553) [s2]
- r-0785: Track B (1010 pages), whole page, F = 0.4978 (P 0.3605, R 0.8044) [s2]
- These measure the repo's implementation, not a number from the source; "reproduced" here means our own run [s2] [s3]

## How our implementation relates to the source

- E-B3-01 `pp`: deskew per zone by the angle in [-5, 5] deg (0.5 deg steps) that maximises the variance of the horizontal ink profile (L17-18, L119-125) [s4]
- Profile smoothed by a Gaussian with sigma 0.25 h (h = character height); peaks ≥ 0.75 h apart and ≥ 5 % of the highest peak are lines; band limits are minima between neighbouring peaks (L18-20, L52, L136-142) [s4]
- Matches the survey's smoothing, max/min analysis and relative-height peak rejection (Sec. 3.2, p. 8) [s1] [s4]
- Not in the survey's description: connected components assigned to bands by rotated centroid, and a band cut where the horizontal gap between members exceeds gap_h · h (gap_h = 8, chosen on train pages) (L20-21, L155-162; README L55-57, L65-67) [s4] [s3]
- Deskew by profile variance instead of a Hough transform, and no piecewise strips (L17-18) [s4] [s1]

## Code / weights

- No code card; the source links no code (pp. 1-25) [s1]
- In this repo: `experiments/E-B3-01/lines.py`, function `lines_pp` (L108-163) [s4]

## Compute

- Not stated in the source (pp. 1-25) [s1]
- E-B3-01 (all three classical methods together): 0.2 to 0.5 s per page per method plus 0.4 s shared preprocessing, CPU only, 8 processes (L15-16) [s5]

## Open questions

- Who first used projection profiles for text-line segmentation is not stated by the survey; the earliest projection-based work it names is Shapiro et al. 1993 (Sec. 3.2, p. 8; Table 1, p. 21) [s1]
