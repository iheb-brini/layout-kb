---
id: paper/arxiv-1907.04041
type: paper
title: "BADAM: A Public Dataset for Baseline Detection in Arabic-script Manuscripts"
aliases: ["BADAM paper", "Kiessling, Stökl Ben Ezra and Miller 2019 (HIP)", "hal-02167164"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/1907.04041   # s1
    where: "arXiv API record for 1907.04041 (fetched 2026-12-19): title, authors Benjamin Kiessling, Daniel Stökl Ben Ezra, Matthew Thomas Miller, first version published 2019-07-09; PDF https://arxiv.org/pdf/1907.04041 read in full (6 PDF pages, sha256 1e98de61...1cde26)"
  - url: https://doi.org/10.1145/3352631.3352648   # s2
    where: "Crossref record for DOI 10.1145/3352631.3352648 (fetched 2026-12-19): container 'Proceedings of the 5th International Workshop on Historical Document Imaging and Processing', event 'HIP 19', pages 13-18, issued 2019-09-20"
  - url: https://arxiv.org/pdf/1907.04041   # s3
    where: "Abstract and Sec. 1 'Introduction' incl. 1.1 'Related work', PDF p. 1"
  - url: https://arxiv.org/pdf/1907.04041   # s4
    where: "Sec. 2 'Dataset' (first paragraph), PDF p. 1; Sec. 2.1 'Baselines and Arabic Typography', PDF pp. 1-3; Fig. 1 and Fig. 2, PDF p. 2"
  - url: https://arxiv.org/pdf/1907.04041   # s5
    where: "Sec. 2.2 'Data', PDF p. 3, incl. footnote 1 (labelme) and footnote 2 (Zenodo link printed as 'redacted')"
  - url: https://arxiv.org/pdf/1907.04041   # s6
    where: "Sec. 3 'Method', 3.1 'Pixel Labeling', PDF pp. 3-4; Fig. 3 caption, PDF p. 3"
  - url: https://arxiv.org/pdf/1907.04041   # s7
    where: "Sec. 3.2 'Baseline Estimation' and 3.3 'Line extraction', PDF pp. 4-5"
  - url: https://arxiv.org/pdf/1907.04041   # s8
    where: "Sec. 4 'Evaluation' and Table 1 'Results for the cBAD 2017 dataset and BADAM' (columns P-val, R-val, F-val), PDF p. 5; Fig. 5 'Common error modes of the LA system', PDF p. 4"
  - url: https://arxiv.org/pdf/1907.04041   # s9
    where: "Sec. 5 'Conclusion', PDF p. 5"
  - url: https://zenodo.org/records/3274428   # s10
    where: "Zenodo record 3274428 'Baseline Detection in Arabic-script Manuscripts Dataset (BADAM)', read through https://zenodo.org/api/records/3274428 on 2026-12-19: version 1.0, published 2019-07-09, licence id cc-by-sa-4.0, access_right open, related identifier hal-02167164 (isDocumentedBy), one file badam.tar"
links: [dataset/badam, dataset/read-bad, method/kiessling-2019-baseline-unet, method/kraken-blla, metric/cbad-f-value, metric/cbad-precision, metric/cbad-recall, paper/arxiv-1705.03311, paper/doi-10-1109-icfhr2020-2020-00064]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Introduces BADAM, a public dataset of 400 annotated page images of Arabic- and Persian-language manuscripts for baseline detection. [s3] [s4]
- Discusses features of Arabic-script handwriting that complicate baseline annotation and gives the annotation guidelines used. [s3] [s4]
- Proposes a baseline system: U-Net-style pixel labelling of baselines, then skeleton-based vectorization and line-image extraction. [s3] [s6] [s7]
- Evaluates that system on the 80-page BADAM test set and on the cBAD 2017 simple track. [s8]
- Published at HIP 2019 (5th International Workshop on Historical Document Imaging and Processing), pp. 13-18. [s2]

## Task(s) addressed
- B3: text-line baseline detection on historical handwritten pages, here Arabic-script manuscripts. [s3] [s4]
- Line-image extraction for a subsequent HTR system (the recogniser itself is out of scope). [s7]

## Method
- `method/kiessling-2019-baseline-unet`: modified U-Net; first 3 blocks of a ResNet-34 (ImageNet-pretrained, frozen) as contracting path, 4 3×3 convolution / transposed-convolution blocks as expanding path, group normalization (G = 32), dropout p = 0.1, final 1×1 convolution + sigmoid giving a one-channel baseline heatmap. [s6]
- Training: Adam (α = 10^-4, β1 = 0.9, β2 = 0.999, weight decay 10^-6), early stopping on binarized F1 of the validation set, whole colour images scaled to 1200 px on the shortest edge. [s6]
- Post-processing: Gaussian smoothing (σ = 1.5), hysteresis thresholding (t_low 0.3, t_high 0.5), skeletonization, end points taken as the path of maximum graph diameter, Douglas-Peucker vectorization. [s7]
- Line extraction: each polyline is rectified by projecting segments onto a straight baseline; the per-line environment is estimated from Sauvola-thresholded connected components under each baseline. [s7]
- The later kraken segmenter `method/kraken-blla` is by the same first author and was evaluated on BADAM in `paper/doi-10-1109-icfhr2020-2020-00064`; this paper does not name kraken. [s1] [s6]

## Datasets used
- `dataset/badam`: introduced here; predefined split of 320 training and 80 test pages; evaluation on the 80-page test set. [s5] [s8]
- `dataset/read-bad` (cBAD 2017, reference [8]): "cBAD Simple Track" rows in Table 1; split not stated. [s8]

## Reported results
- Metric: the baseline evaluation scheme of reference [14] (Grüning et al., READ-BAD, DAS 2018), i.e. `metric/cbad-precision`, `metric/cbad-recall`, `metric/cbad-f-value`. [s8]
- BADAM, 80-page test set, "ours": P 0.941, R 0.901, F 0.924. [s8]
- cBAD 2017 Simple Track, "ours": P 0.944, R 0.966, F 0.954. [s8]
- Comparator rows on cBAD Simple Track (BYU 0.892, dhSegment 0.941, ARU-Net 0.978 F) are quoted from other works and were not taken into results. [s8]
- All six "ours" values are in `results/inbox/L-000173.csv`. [s8]
- Authors' reading: recall gap on BADAM caused by missed heaped fragments and vertical writing; many missegmented lines are ornate, slanted or poetry. [s8]

## Code and weights
- None found in the paper: no repository or weights URL is printed. [s3] [s6] [s9]
- Data release: Zenodo record 3274428 (the paper's footnote 2 is printed as "redacted"; the Zenodo record links back to HAL hal-02167164). [s5] [s10]

## Limitations stated by authors
- Annotation guidelines are a "conservative estimation" of layout-analysis capabilities; grouping several baselines into one logical line is left for future work. [s4]
- Ottoman and other regional styles are absent; most of the corpus is Naskh. [s5]
- Scan resolution varies by collection, from 200 dpi (QDL) to 500 dpi (University of Pennsylvania). [s5]
- The baseline system fails on heaped fragments, vertical writing, calligraphic and two-column poetry layouts. [s8]
- The guidelines "will likely evolve in the future". [s9]

## Leads raised
- `leads/inbox/L-000173-1.json`: chase_refs for this paper (new benchmark). [s1]
- `leads/inbox/L-000173-2.json`: download_dataset `dataset/badam` to fill the card's "Local copy" section. [s10]
- `leads/inbox/L-000173-3.json`: read_paper for VML-HD (reference [16]), scope unsure. [s3]
- Not re-proposed: RASM2018 (reference [7]) already has lead L-000199; READ-BAD (reference [14]) already has card `paper/arxiv-1705.03311`. [s3] [s8]
