---
id: paper/arxiv-0704.1267
type: paper
title: "Text Line Segmentation of Historical Documents: a Survey"
aliases: ["Likforman-Sulem, Zahour & Taconet 2007", "Likforman-Sulem et al. text line segmentation survey", "doi:10.1007/s10032-006-0023-z"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/0704.1267   # s1
    where: "arXiv 0704.1267 (v1, 2007-04-10), 25-page preprint headed 'submitted to Special Issue on Analysis of Historical Documents, IJDAR, Springer, 2006'; sha256 0f7bb3274e71e31a20d904d68f2fdf3147054c21f713f12a3f581dd3159e4e73; read in full 2026-12-19. Page numbers below are the printed preprint page numbers (= PDF pages 1-25), not the journal pages 123-138"
  - url: https://export.arxiv.org/api/query?id_list=0704.1267   # s2
    where: "arXiv API record fetched 2026-12-19: title, authors Laurence Likforman-Sulem, Abderrazak Zahour, Bruno Taconet; published 2007-04-10; journal_ref 'Vol. 9, no 2-4, April 2007, pp. 123-138'; doi 10.1007/s10032-006-0023-z"
links: [method/projection-profile, method/rlsa, method/xy-cut, concept/xy-cut, concept/rlsa, concept/skew-estimation, dataset/read-bad]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Bibliographic record: Laurence Likforman-Sulem, Abderrazak Zahour, Bruno Taconet; IJDAR vol. 9, no. 2-4, April 2007, pp. 123-138; DOI 10.1007/s10032-006-0023-z (arXiv API record) [s2]
Read from the open arXiv preprint; the journal version was not compared with it (p. 1) [s1]

## Summary (≤5 lines)

- A survey of text-line segmentation methods developed in the decade before it for historical printed and handwritten documents (Abstract, p. 1) [s1]
- Defines text-line terms (baseline, median line, overlapping and touching components) and four text-line representations: separating paths/strips, clusters, strings, baselines (Sec. 2.1, 2.4, pp. 4-6) [s1]
- Proposes a taxonomy of six families: projection-based, smearing, grouping, Hough-based, repulsive-attractive network, stochastic (Sec. 1, p. 3; Sec. 4, p. 22) [s1]
- Covers preprocessing (Sec. 3.1), overlapping/touching component handling (Sec. 3.8) and Arabic and Hebrew documents (Sec. 3.9), and summarises 14 methods in Table 1 (pp. 7-21) [s1]
- States that no general study comparing the methods had been carried out and that quantitative results are rarely given (Sec. 4, p. 23) [s1]

## Task(s) addressed

- B3: text-line segmentation of historical printed and handwritten pages, as a step before word spotting, recognition, text/image alignment and authentication (Sec. 1, pp. 2-3) [s1]

## Method

- Projection-based methods (Sec. 3.2, pp. 8-9): see `method/projection-profile` [s1]
- Smearing (Sec. 3.3, p. 9): RLSA of Wong et al. [57], see `method/rlsa`; a gradient-accumulation variant (LeBourgeois [25]) and a fuzzy run-length matrix (Shi and Govindaraju [50]) [s1]
- Recursive X-Y cuts as applied by He and Downton [18] are filed under projection-based methods (Sec. 3.2, p. 9); see `method/xy-cut` [s1]
- Grouping (Sec. 3.4, pp. 9-12): bottom-up alignment of units (pixels, connected components, minima points) with seeds, neighbourhoods and conflict resolution by a quality measure [s1]
- Hough-based (Sec. 3.5, pp. 12-14): hypothesis-validation on component centroids (Likforman-Sulem et al. [30]); Hough on minima points with a moving window (Pu and Shi [45]) [s1]
- Repulsive-attractive network (Oztop et al. [40]) builds pseudo-baselines one by one from the top on grey-level images (Sec. 3.6, p. 14) [s1]
- Stochastic: probabilistic Viterbi segmentation paths through a grid HMM (Tseng and Lee [56]) (Sec. 3.7, p. 15) [s1]
- Not carded separately here: grouping, Hough, repulsive-attractive and Viterbi methods have no card yet; listed as leads only where the cited work is projection-based (see Leads raised) [s1]

## Datasets used

- None; a survey with no experiments. It names the IAM database [34] as material for handwritten page segmentation (Sec. 1, p. 2) [s1]

## Reported results

- No result table. The survey quotes one figure: Feldbach and Tönnies report correct segmentation rates between 90 % and 97 % on seven church-register documents (17th-19th c.) "with adequate parameter adjustment" (Sec. 3.4, p. 12); no metric definition or split, so no row was written [s1]
- Shapiro et al. tested their projection method on 200 pages within a word segmentation task; no score is quoted (Sec. 3.2, p. 8) [s1]

## Code and weights

- None found; the survey links no code (pp. 1-25) [s1]

## Limitations stated by authors

- Quantitative assessment is usually not given by method authors, or only on a reduced set; ground truth for text lines is hard to obtain; no general comparison study exists (Sec. 4, p. 23) [s1]
- Text-line representations differ and methods are tuned to one class of documents; there is no universal method (Sec. 4, p. 23) [s1]
- Projection and Hough methods suit clearly separated, straight lines; they need local extensions (piecewise projections, Hough clustering, moving windows) for close, fluctuating or touching lines (Sec. 4, p. 22) [s1]

## Leads raised

- L-000202-1: `chase_refs` on this survey (B3 survey) [s1]
- L-000202-2: `read_paper` Shapiro, Gluhchev & Sgurev 1993 (ref. [49], skew-corrected projection profiles) [s1]
- L-000202-3: `read_paper` Zahour, Taconet, Mercy & Ramdane 2001 (ref. [58], piecewise projection profiles) [s1]
