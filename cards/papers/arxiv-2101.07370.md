---
id: paper/arxiv-2101.07370
type: paper
title: "Text line extraction using fully convolutional network and energy minimization"
aliases: ["FCN+EM", "Kurar Barakat et al. 2020 FCN+EM"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2101.07370v1   # s1
    where: "arXiv API record (export.arxiv.org/api/query?id_list=2101.07370), fetched 2026-12-19: title, authors (Berat Kurar Barakat, Ahmad Droby, Reem Alaasam, Boraq Madi, Irina Rabaev, Jihad El-Sana), published 2021-01-18, category cs.CV; abstract page licence link CC BY 4.0"
  - url: https://api.openalex.org/works?search=AHTE%20Arabic%20text%20line   # s2
    where: "OpenAlex search result, fetched 2026-12-19: 'Text Line Extraction Using Fully Convolutional Network and Energy Minimization', 2021, DOI 10.1007/978-3-030-68787-8_9 (Springer book chapter; venue name not checked)"
  - url: https://arxiv.org/pdf/2101.07370v1   # s3
    where: "PDF (15 pp.), read in full 2026-12-19: Abstract, PDF p. 1; Sec. 1 Introduction, PDF pp. 1-3"
  - url: https://arxiv.org/pdf/2101.07370v1   # s4
    where: "Sec. 3 'Datasets' (3.1 VML-AHTE, 3.2 Diva-HisDB, 3.3 VML-MOC), PDF pp. 4-5, footnotes 3-4"
  - url: https://arxiv.org/pdf/2101.07370v1   # s5
    where: "Sec. 4 'Method', 4.1 'Text line detection using FCN' (blob line labels, FCN8, input 350x350, training 50,000 patches, batch 12, SGD momentum 0.9, lr 0.001, sliding window 350 with inner 250), PDF pp. 5-7; Fig. 5, Fig. 6"
  - url: https://arxiv.org/pdf/2101.07370v1   # s6
    where: "Sec. 4.2 'Text line extraction using EM', Eqs. 1-3, PDF pp. 7-9; Fig. 7"
  - url: https://arxiv.org/pdf/2101.07370v1   # s7
    where: "Sec. 5 'Experiments', 5.1 ICDAR 2013 metrics (Eqs. 4-7, MatchScore threshold 90), 5.2 ICDAR 2017 metrics (Eqs. 8-12), PDF pp. 9-10"
  - url: https://arxiv.org/pdf/2101.07370v1   # s8
    where: "Sec. 5.3 and Table 1 'Results on VML-AHTE dataset', PDF p. 11"
  - url: https://arxiv.org/pdf/2101.07370v1   # s9
    where: "Sec. 5.4 and Table 2 'Results on VML-MOC dataset', Fig. 8, PDF pp. 11-12"
  - url: https://arxiv.org/pdf/2101.07370v1   # s10
    where: "Sec. 5.5 and Table 3 'Comparison with the Task-3 results of the ICDAR2017 competition', PDF p. 12"
  - url: https://arxiv.org/pdf/2101.07370v1   # s11
    where: "Sec. 5.6 'Discussion' and Fig. 9, Sec. 6 'Conclusion', Acknowledgment, PDF p. 13"
links: [dataset/vml-ahte, dataset/vml-moc, dataset/diva-hisdb, metric/line-iou, metric/pixel-iou, metric/line-f-measure, metric/detection-rate, metric/recognition-accuracy]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Supervised text line segmentation in two phases: an FCN predicts "blob lines" striking through each text line, then an energy minimization (graph cut) assigns connected components to the blob lines. [s3] [s5] [s6]
- Evaluated on VML-AHTE, VML-MOC and DIVA-HisDB with the same parameters in all experiments. [s3]
- Gives the fullest description found of `dataset/vml-ahte` (30 pages, 20 train / 10 test, three GT formats). [s4]
- Authors: Kurar Barakat, Droby, Alaasam, Madi, Rabaev, El-Sana; arXiv v1 2021-01-18; also a 2021 Springer chapter, DOI 10.1007/978-3-030-68787-8_9. [s1] [s2]

## Task(s) addressed
- B3: text line detection and text line extraction (pixel labels of each line) in handwritten historical documents. [s3]
- B7: historical handwritten Arabic (VML-AHTE, VML-MOC) and medieval Latin manuscripts (DIVA-HisDB). [s4]

## Method
- Detection: FCN8 (VGG encoder, pre-trained weights), input 350 x 350, 2 output classes (blob line or not), trained on 50,000 random patches from inverted binary images; batch 12, SGD momentum 0.9, learning rate 0.001. [s5]
- Blob line labels for VML-AHTE and DIVA-HisDB are generated from skeletons of the GT bounding polygons; for VML-MOC they are drawn by hand with a 12-pixel brush. [s5]
- Testing uses a 350 x 350 sliding window keeping the inner 250 x 250 window. [s5]
- Extraction: energy E(f) = sum of data costs D (distance from a component centroid to the nearest blob line pixel) plus smoothness costs d = exp(-beta * distance) between neighbouring components, minimized with graph cuts over connected components. [s6]
- No method card written: the method is not used elsewhere in this repository. [s6]

## Datasets used
- `dataset/vml-ahte`: 30 binary pages, 20 train / 10 test; PAGE XML polygons, colour pixel labels, DIVA pixel labels; "newly published", URL footnote 3. [s4]
- `dataset/diva-hisdb`: 150 pages, books CB55, CSG18, CSG863, 20 train / 10 test per book; interlinear glosses removed using the GT before all experiments. [s4] [s10]
- `dataset/vml-moc`: 30 binary pages of side notes, 20 train / 10 test, same three GT formats. [s4]

## Reported results
- Metrics: ICDAR 2013 DR, RA, FM with MatchScore threshold 90; ICDAR 2017 Line IU and Pixel IU. [s7]
- VML-AHTE (Table 1), FCN+EM: Line IU 94.52, Pixel IU 90.01, DR 95.55, RA 92.8, FM 94.3. [s8]
- VML-AHTE (Table 1), MRCNN: Line IU 93.08, Pixel IU 86.97, DR 84.43, RA 58.89, FM 68.77; Human+EM (EM on GT blob lines): 97.83, 89.61, 88.14, 87.78, 87.96. [s8]
- VML-MOC (Table 2): FCN+EM 25.04 / 48.71 / 26.45 / 17.73 / 31.09; FCN+EM+Aug 35.12 / 60.97 / 84.43 / 58.89 / 68.77; Human+EM 96.62 / 99.01 / 90.41 / 91.74 / 91.03 (Line IU / Pixel IU / DR / RA / FM). [s9]
- DIVA-HisDB (Table 3), FCN+EM Line IU / Pixel IU: CB55 100 / 97.64, CSG18 97.65 / 97.79, CSG863 100 / 97.18. [s10]
- All in pct; rows in `results/inbox/L-000179.csv`. [s8] [s9] [s10]

## Code and weights
- None found in the paper. [s3] [s11]

## Limitations stated by authors
- On VML-MOC the FCN overfits to straight lines and fragments curved ones; even with curved-line augmentation FCN+EM underperforms the learning-free method of their reference [5]. [s9]
- The ICDAR 2017 evaluator cannot handle a line made of several polygons, which unfairly lowers MRCNN scores. [s11]
- Line IU and Pixel IU move together while RA fluctuates against DR, which the authors call counter-intuitive. [s11]
- Table 2 row FCN+EM+Aug repeats the DR / RA / FM values of the MRCNN row of Table 1 (84.43 / 58.89 / 68.77); this may be a copy error in the paper (our observation, not the authors'). [s8] [s9]
- Table 2 row [5] prints only two values (60.99, 80.96) without clear columns; not taken. [s9]

## Leads raised
- leads/inbox/L-000179-1.json (`download_dataset` dataset/vml-ahte), leads/inbox/L-000179-2.json (`read_paper` arXiv 2003.08632, unsupervised text line segmentation, which also reports on VML-AHTE). VML-MOC already has open lead L-000201. [s4]
