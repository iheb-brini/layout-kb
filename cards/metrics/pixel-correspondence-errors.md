---
id: metric/pixel-correspondence-errors
type: metric
title: Pixel-correspondence segmentation error counts (To, Tu, Co, Cu, Cm, Cf)
aliases: ["pixel-correspondence graph metrics", "Shafait-Keysers-Breuel segmentation errors", "over/under-segmentation counts"]
blocks: [B0]
status: verified
scope: in
sources:
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s1
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19."
links: [paper/doi-10-1109-icpr-2006-934, concept/pixel-label-segmentation-image, dataset/uw-iii, metric/area-overlap-match-cost, metric/textline-accuracy]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Inputs: hypothesis H and ground truth G as label images of equal size, one colour per segment; noise pixels in G have a unique colour (Sec. 3, p. 2) [s1]
- Pixel-correspondence graph: bipartite, one node per segment of H and of G; edge weight w = number of foreground pixels in the intersection of the two segments; no edge if they do not overlap (Sec. 3, p. 2) [s1]
- For a node with M edges of weights w_i, P = Σ w_i is its pixel count (Sec. 3, p. 2) [s1]
- An edge is significant if w_i/P ≥ t_r or w_i ≥ t_a (Sec. 3, p. 2) [s1]
- A perfect segmentation gives a perfect matching: every node has exactly one edge (Sec. 3, p. 2) [s1]
- To (total oversegmentations) = Σ over G nodes of significant edges − number of G nodes (Sec. 3, p. 2) [s1]
- Tu (total undersegmentations) = Σ over H nodes of significant edges − number of H nodes (Sec. 3, p. 2) [s1]
- Co (oversegmented components) = number of G nodes with more than one significant edge (Sec. 3, p. 2) [s1]
- Cu (undersegmented components) = number of H nodes with more than one significant edge (Sec. 3, p. 2) [s1]
- Cm (missed components) = number of G components that matched the background in H (Sec. 3, p. 2) [s1]
- Cf (false alarms) = number of H components that matched the background or noise in G (Sec. 3, p. 2) [s1]
- All six are counts; the paper prints one count per algorithm for all 1600 pages, not per-page rates (Sec. 4, p. 3; Tables 1-3, pp. 3-4) [s1]

## Reference implementation

- None named in the paper; no code URL is given (whole text, pp. 1-4) [s1]
- The graph construction is attributed to Breuel's ref. [3], "Representations and metrics for off-line handwriting segmentation", IWFHR 2002 (Sec. 3, p. 2; refs, p. 4) [s1]

## Parameters used in the source

- t_r = 0.1, stated as "usually a good choice" (Sec. 3, p. 2) [s1]
- t_a = 500 pixels for zone-level evaluation, 100 pixels for text-line evaluation (Sec. 3, p. 2) [s1]

## Known pitfalls

- With t_r alone, a page returned as one segment can hide regions under 10% of its foreground pixels; t_a guards against this (Sec. 3, p. 2) [s1]
- Only foreground pixels count; background can be "don't care", so whitespace inside a zone does not affect the score (Abstract, p. 1; Sec. 3, p. 2) [s1]
- How foreground pixels are obtained (binarisation) is not stated in the paper (whole text, pp. 1-4) [s1]
- Counts depend on the ground-truth level: UW-III paragraph zones give more undersegmentation than merged text zones (Tables 1 and 3, pp. 3-4; Sec. 4, p. 3) [s1]
- No single combined score; the authors suggest weighting error types per application (Sec. 5, p. 4) [s1]

## Datasets that use it

- UW-III, all 1600 pages, at original zone, modified zone and text-line level (Sec. 4, p. 3; Tables 1-3, pp. 3-4) [s1]
