---
id: method/area-voronoi-segmentation
type: method
title: Area Voronoi diagram page segmentation (Kise, Sato & Iwata 1998)
aliases: ["Kise Voronoi", "Voronoi-based page segmentation", "area Voronoi diagram segmentation", "Voronoi Diagram-Based Segmentation"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.ipol.im/pub/art/2026/591/article.pdf   # s1
    where: "Gardella & Ramirez, 'Voronoi Diagrams for Page Segmentation', IPOL 16 (2026) pp. 113-137 (paper/doi-10-5201-ipol-2026-591), full PDF sha256 b566e30c...7be0, read 2026-12-19. Article page numbers given on each line."
  - url: https://www.ipol.im/pub/art/2026/591/591-main.zip   # s2
    where: "IPOL source archive, fetched 2026-12-19: file listing, LICENSE, README.md 'Copyright information', requirements.txt. Not run."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2001008.pdf   # s3
    where: "paper/doi-10-1109-34-910877 (Mao & Kanungo, IEEE TPAMI 23(3) 2001, pp. 242-256), IEEE-typeset PDF on the NLM LHNCBC site, sha256 f7616b58...f294. Printed page = PDF page + 241. Read 2026-12-19 (added by L-000091)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s4
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19 (added by L-000097)."
links: [paper/doi-10-5201-ipol-2026-591, paper/doi-10-1006-cviu-1998-0684, concept/voronoi-page-segmentation, concept/layout-analysis-strategy, concept/docstrum, paper/doi-10-1109-34-910877, paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Source note: carded from the IPOL re-description by Gardella & Ramirez, not from the 1998 CVIU original, which is paywalled (lead L-000033, blocked). Statements about what the original sets are the IPOL authors' account of it [s1]

## What it is (≤5 lines)

- A bottom-up page segmentation method by Kise, Sato & Iwata, CVIU 70 (1998) pp. 370-382, DOI 10.1006/cviu.1998.0684 (ref [8], p. 137) [s1]
- It builds the (approximate) area Voronoi diagram of the image's connected components and treats its ridges as candidate boundaries of document parts (Sec. 3, p. 116) [s1]
- Segmentation = deleting ridges that lie between components of the same part, using a distance feature and an area-ratio feature, then keeping only ridges that close regions (Sec. 3, p. 116) [s1]

## Paradigm

- Rule-based, bottom-up (Sec. 1, p. 114) [s1]

## Inputs / outputs

- Input: a binary image whose connected components are characters, symbols and graphics; the original does not say how to handle greyscale or colour input (Sec. 3.1, p. 116) [s1]
- Output: a set of Voronoi ridges (polygonal chains) forming closed boundaries of document parts, i.e. region boundaries of arbitrary shape, not boxes (Sec. 2.3, p. 116; Sec. 3.7, p. 120; Algorithm 1 output V*, p. 123) [s1]

## Key idea (≤5 lines)

- Approximate area Voronoi diagram: sample points on component borders, build the point Voronoi diagram, delete ridges whose two generator points belong to the same component (Sec. 2.3, pp. 115-116) [s1]
- Distance feature D(r) = minimum distance between the generator-point pairs along ridge r; area feature A(r) = max(area(ci), area(cj)) / min(area(ci), area(cj)), area as pixel count (Eq. 6-7, p. 119) [s1]
- Delete ridge r if D(r) < T1, or if D(r)/T2 + A(r)/TA < 1, with T1 < T2 (Eq. 8-9, p. 119) [s1]
- T1 = v1 and T2 from v2, where v1 < v2 are the two largest peaks of the smoothed ridge-distance histogram (read as inter-character and inter-line spacing); T2 = smallest T > v2 with h(T) = t·h(v2), linear interpolation (Eq. 10, p. 120) [s1]
- Loop condition: keep a ridge only if each of its vertices is shared by another ridge or lies on the page edge; applied iteratively until nothing changes (Sec. 3.7, p. 120; Algorithm 7, p. 126) [s1]

## Parameters

| Parameter | Value in the original (per IPOL) | IPOL implementation / demo | Source |
| --- | --- | --- | --- |
| TA (area threshold) | 40, said to approximate the largest area ratio between characters of one font and size | demo range 10-70 | Sec. 3.6 p. 119; Sec. 4 p. 121 [s1] |
| t (margin for T2) | 0.34 | 0.34 | Sec. 3.6 p. 120; Algorithm 4 p. 125 [s1] |
| N (drop components with border shorter than N px) | varied 4-13 across experiments, no selection rule | demo 0-13, default 4 | Sec. 3.2 p. 118; Sec. 4 p. 121 [s1] |
| w (histogram smoothing half-window, window 2w+1) | varied 0-2, no selection rule | demo 0-4, default 2 | Sec. 3.6 p. 120; Sec. 4 p. 121 [s1] |
| Border sampling | keep every R-th border pixel along the traced border | keep each border point with probability ρ; demo 0.01-1, default 0.1 | Sec. 3.3 p. 118; Sec. 4 p. 121 [s1] |
| Connectivity / borders | border following [7], 8-connectivity | scikit-image labeling; border = image minus 4-neighbour erosion | Sec. 3.2 p. 118; Sec. 5 p. 123 [s1] |
| Binarization | not specified | Otsu or manual threshold on channel-averaged grey image | Sec. 3.1 p. 116 [s1] |

## Reported results

- No metric values: the IPOL article evaluates qualitatively only (Sec. 6, pp. 126-135) [s1]
- Numbers reported in the 1998 original are not available here; the original is unread (L-000033 blocked) [s1]
- Qualitative behaviour and failure cases are listed in `paper/doi-10-5201-ipol-2026-591` under "Reported results" [s1]

## Code / weights

- IPOL reference implementation: `voronoi.py` and `util.py`, GPL v3 or later, Copyright (C) 2025 Marina Gardella & Ignacio Ramírez (archive listing; LICENSE; README) [s2]
- Requirements pinned: matplotlib 3.8.4, Pillow 10.4.0, numpy 1.26.4, scipy 1.12.0, scikit-image 0.22.0 (requirements.txt) [s2]
- No code card yet; `check_code` proposed in `leads/inbox/L-000062-1.json` [s2]
- No weights (rule-based) (Sec. 3, pp. 116-120) [s1]

## Compute

- No runtime or memory figures are reported (whole text, pp. 113-137) [s1]
- Exact area Voronoi diagrams are costly; sampling border points trades quality for computation; ρ = 1 gives the exact diagram and, in the authors' experiments, often better results (Sec. 2.3, p. 115; Sec. 3.3, p. 118) [s1]
- Online demo caps input at 3000 × 3000 px; this is a demo restriction, not a code limit (Sec. 4, p. 121) [s1]

## Note from paper/doi-10-1109-34-910877 (scout, L-000091, 2026-12-19)

- Mao & Kanungo 2001 evaluated Kise et al.'s own C implementation, modified to output rectangular zones (Sec. 7.3, pp. 248-249; Sec. 8.3, p. 250) [s3]
- Eleven free parameters, seven fixed (Ch = Cw = 500 pixels, Cr = 5, Az = 50, Al = 40,000 pixels², Br = 4, sw = 2); sr, nm, fr, ta trained in ranges recommended by Kise (Sec. 8.2.3, p. 250) [s3]
- Trained optimum (sr, nm, fr, ta) = (6, 11, 0.083, 199); 94.60 ± 0.80% mean textline accuracy on 878 UW-III test pages, highest of five but not significantly above Docstrum or Caere; 2.81 s per page (Table 1, p. 251; Table 3, p. 252; Table 4a, p. 254) [s3]
- Fewest horizontally merged lines of the five, which the authors attribute to its use of connected-component area ratios (Sec. 9.4, p. 254; Sec. 10, p. 255) [s3]

## Note from paper/doi-10-1109-icpr-2006-934 (scout, L-000097, 2026-12-19)

- Evaluated on all 1600 UW-III pages with `metric/pixel-correspondence-errors`, citing Kise, Sato & Iwata, CVIU 70(3), 1998 (ref. [10]) (Sec. 4, p. 2; refs, p. 4) [s4]
- Modified zone ground truth (19960 zones): 41155 segmented zones, To = 13410, Tu = 5705, Cm = 349, Cf = 10675 (Table 3, p. 4) [s4]
- Authors' reading: same oversegmentation pattern as Docstrum when inter-line distance is misestimated; more than double the ground-truth zone count (Sec. 4, p. 3) [s4]
