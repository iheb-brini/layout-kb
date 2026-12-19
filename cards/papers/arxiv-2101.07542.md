---
id: paper/arxiv-2101.07542
type: paper
title: "VML-MOC: Segmenting a multiply oriented and curved handwritten text lines dataset"
aliases: ["VML-MOC paper", "Kurar Barakat et al. 2019 (ASAR)"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2101.07542v1   # s1
    where: "arXiv API record (export.arxiv.org/api/query?id_list=2101.07542), fetched 2026-12-19: title, authors Berat Kurar Barakat, Rafi Cohen, Irina Rabaev, Jihad El-Sana, published 2021-01-19; abstract page licence link CC BY 4.0"
  - url: https://api.crossref.org/works/10.1109/ICDARW.2019.50109   # s2
    where: "Crossref record, fetched 2026-12-19: title 'VML-MOC: Segmenting a Multiply Oriented and Curved Handwritten Text Line Dataset', container '2019 International Conference on Document Analysis and Recognition Workshops (ICDARW)', published 2019-09, pages 13-18"
  - url: https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/ICDARW.2019.50109   # s3
    where: "Semantic Scholar record, fetched 2026-12-19: externalIds ArXiv 2101.07542, DBLP conf/icdar/BarakatCE19, CorpusId 207938138; openAccessPdf status CLOSED (publisher copy)"
  - url: https://arxiv.org/pdf/2101.07542v1   # s4
    where: "PDF (6 pp.), read in full 2026-12-19: Abstract and Sec. I Introduction, PDF pp. 1-2; Fig. 1, Fig. 2"
  - url: https://arxiv.org/pdf/2101.07542v1   # s5
    where: "Sec. III 'VML-MOC dataset' (incl. footnote 1 download URL), III.A Raw pixel labeling, PDF p. 2; III.B PAGE xml file, III.C DIVA pixel labeling, Fig. 4, PDF p. 3"
  - url: https://arxiv.org/pdf/2101.07542v1   # s6
    where: "Sec. IV 'Method' (IV.A enhancement and binarization, IV.B false ligature removal, Eq. 2, IV.C MST merging, Eq. 3, IV.D labeling connected components, Eq. 4), PDF pp. 3-4; Figs. 5-7"
  - url: https://arxiv.org/pdf/2101.07542v1   # s7
    where: "Sec. V 'Evaluation' (ICDAR2017 evaluator, footnote 2; Eqs. 5-9; V.C mean pixel IU and mean line IU), PDF pp. 4-5"
  - url: https://arxiv.org/pdf/2101.07542v1   # s8
    where: "Sec. VI 'Experiments' and Table I 'Performance percentage of two methods on the VML-MOC test set', PDF p. 5"
  - url: https://arxiv.org/pdf/2101.07542v1   # s9
    where: "Sec. VII 'Conclusion and future work', PDF pp. 5-6; Acknowledgment and References [1], [12], [27], PDF p. 6"
  - url: https://zenodo.org/records/3559101   # s10
    where: "Zenodo dataset record via API (zenodo.org/api/records/3559101), fetched 2026-12-19 (curator L-000454): description, reference [1] '3rd International workshop on Arabic and derived Script Analysis and Recognition (ASAR), pp. 13 - 18, 2019'"
links: [dataset/vml-moc, dataset/vml-ahte, method/unnamed-kurar-barakat-2019-multi-oriented-gaussian, metric/line-iou, metric/pixel-iou, paper/arxiv-2101.07370]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Publishes VML-MOC, 30 binarised handwritten pages of side notes whose text lines are skewed in [0°, 180°] or curved. [s4] [s5]
- Evaluates a multi-oriented Gaussian text line extraction method (no training step in Sec. IV) and a single-oriented Gaussian baseline (ref. [1]) on the 10 test pages. [s4] [s5] [s6] [s8]
- Multi-oriented Gaussian: mean pixel IU 80.96%, mean line IU 60.99%. [s8]
- Venue: 2019 International Conference on Document Analysis and Recognition Workshops (ICDARW), pp. 13-18, DOI 10.1109/ICDARW.2019.50109; the Zenodo dataset record names the workshop as the 3rd ASAR. arXiv v1 2021-01-19 (CC BY 4.0). [s1] [s2] [s3] [s10]

## Task(s) addressed
- B3: text line segmentation/extraction (pixel labels per line) for multiply oriented and curved handwritten lines. [s4]
- B7: historical handwritten manuscripts (margin notes by "scholars over the years"). [s4] [s5]

## Method
- `method/unnamed-kurar-barakat-2019-multi-oriented-gaussian`: second-derivative anisotropic Gaussian filter bank over orientations in [0°, 180°] and scales [µ/2, (µ + σ/2)/2] of component heights; Niblack binarization gives blob lines. [s6]
- Blob lines are judged valid if a 20-knot least-squares linear spline fit scores under 80% of the maximum filter scale; invalid ones are skeletonized, split at bifurcations, and false ligatures removed by energy minimization with label costs (γ = 50). [s6]
- Broken blob lines are merged by a minimum spanning tree over end-points with a local linearity weight; connected components are then assigned to blob lines by energy minimization (data, smoothness, label cost). [s6]
- The method was earlier proposed as part of a framework for reading historical manuscripts (ref. [12], Asi et al., ICDAR 2015). [s4] [s9]

## Datasets used
- `dataset/vml-moc` (introduced here): official split 20 train / 10 test; results on the test set only. [s5] [s8]

## Reported results
- Metric: ICDAR2017 line segmentation evaluator (github.com/DIVA-DIA/DIVA_Line_Segmentation_Evaluator); Line IU uses line precision and recall threshold 0.75; scores averaged over test pages. [s7]
- Table I, VML-MOC test: multi-oriented Gaussian mean pixel IU 80.96, mean line IU 60.99; single-oriented Gaussian [1] 37.88 / 12.89 (pct). [s8]
- Rows r-1949 to r-1952 in `results/results.csv` (merged by curator L-000454). [s8]

## Code and weights
- None found in the paper; only the evaluator link is given. [s7] [s9]

## Limitations stated by authors
- "These are baseline results and there is still room for improvement." [s8]
- Ordinary text line segmentation methods are not successful on VML-MOC; deep learning methods are named as future work. [s9]

## Leads raised
- leads/inbox/L-000201-1.json (`download_dataset` dataset/vml-moc, Zenodo 3559101). [s5]
- leads/inbox/L-000201-2.json (`read_paper` ref. [1], Cohen et al. 2014, single-oriented Gaussian baseline). [s9]
- leads/inbox/L-000201-3.json (`read_paper` ref. [12], Asi et al. 2015, origin of the multi-oriented method). [s9]

## Open questions
- Curator check (L-000454, 2026-12-19): "ASAR" was in none of s1-s3; s10 (Zenodo record) now carries it. "Learning-free" is not the paper's word; the summary now says Sec. IV has no training step. The "10 test pages" line lacked the Sec. III tag (s5). All other lines held. Left `found` for a re-check.
- Result rows r-1949 and r-1950 still say "learning-free" in `conditions`; rows are never overwritten, read it as "no training step described".
