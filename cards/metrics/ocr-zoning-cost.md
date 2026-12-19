---
id: metric/ocr-zoning-cost
type: metric
title: OCR zoning cost and calibrated cost (text-based page segmentation evaluation)
aliases: ["zoning cost", "calibrated cost", "text-based zoning evaluation", "Kanai zoning metric"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s1
    where: "paper/s2-10885035 (Cattoni et al., ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 5 p. 39, Sec. 5.1 pp. 41 and 45, refs [88]-[90] p. 65. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
links: [paper/s2-10885035]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a review (secondary source). The primary paper, Kanai, Rice, Nartker & Nagy 1995, "Automated Evaluation of OCR Zoning", IEEE TPAMI 17(1):86-90 (ref [90], p. 65), should append the exact definition [s1]

## Definition

- Run page decomposition plus OCR on a page; score the output string by an approximation of the human editing cost to turn it into the ground-truth string (Sec. 5, p. 39) [s1]
- Edit operations: insertion, deletion, move (Sec. 5.1, p. 41) [s1]
- Matching: repeatedly take the longest common substring of the still-unmatched parts of the correct text Sc and the OCR output So until none is left; D = unmatched characters in So (deletions), I = unmatched characters in Sc (insertions) (Sec. 5.1, p. 41) [s1]
- Moves M: label the N matched substrings 1..N in Sc order; their order in So is a permutation; greedily apply the move that most reduces the permutation size (merging adjacent consecutive labels), breaking ties by fewest characters moved (Sec. 5.1, p. 45) [s1]
- Cost(So, Sc, Wi, Wd, Wm) = Wi·I + Wd·D + Wm·M, with per-operation weights; a move of a string of length n is cut-and-paste if n ≥ T, else delete-and-retype; T is printed as "Wm/Wi + Wd" (Sec. 5.1, p. 45) [s1]
- Calibrated Cost = Cost(So, Sc, ·) − Cost(Sm, Sc, ·), where Sm is the OCR output with manual zoning; it isolates zoning errors under the assumption that OCR makes the same recognition errors with manual and automatic zoning (Sec. 5.1, p. 45) [s1]

## Reference implementation

- Not located; the review names no code. Open question for the primary-paper lead (Sec. 5.1, pp. 41-45) [s1]

## Known pitfalls

- Scores only text zones; segmentation of non-text regions cannot be evaluated (Sec. 5, p. 39) [s1]
- Depends on an OCR engine; the calibrated variant assumes recognition errors are the same under manual and automatic zoning (Sec. 5.1, p. 45) [s1]
- The printed threshold "Wm/Wi + Wd" is ambiguous in operator precedence; check against the primary paper (Sec. 5.1, p. 45) [s1]

## Datasets that use it

- None named in the review; it describes the approach as well accepted by the document recognition community (Sec. 5, p. 39) [s1]
