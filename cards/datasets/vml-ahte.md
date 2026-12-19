---
id: dataset/vml-ahte
type: dataset
title: "VML-AHTE (Visual Media Lab Arabic Handwritten Text line Extraction)"
aliases: ["VML-AHTE", "AHTE", "Arabic Handwritten Text Line Extraction dataset", "ahte_dataset.zip"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2101.07370v1   # s1
    where: "paper/arxiv-2101.07370 (Kurar Barakat et al., FCN+EM), read in full 2026-12-19: Sec. 3 'Datasets' and Sec. 3.1 'VML-AHTE', PDF pp. 4-5, footnote 3 (download URL); Fig. 2 caption"
  - url: https://arxiv.org/pdf/2101.07370v1   # s2
    where: "paper/arxiv-2101.07370: Sec. 4.1 'Text line detection using FCN', PDF p. 6 (blob line labels for VML-AHTE generated automatically from skeletons of the GT bounding polygons); Fig. 5 caption"
  - url: https://arxiv.org/pdf/2101.07370v1   # s3
    where: "paper/arxiv-2101.07370: Sec. 5.1-5.3 and Table 1 'Results on VML-AHTE dataset', PDF pp. 9-11; Sec. 5.6 'Discussion', PDF p. 13; Acknowledgment, PDF p. 13"
  - url: https://github.com/beratkurar/arabic_handwritten_textline_extraction_dataset   # s4
    where: "Official GitHub repository, read 2026-12-19 via api.github.com/repos/... and raw README.md: repository description, README (one paragraph, links https://www.cs.bgu.ac.il/~berat/data/ahte_dataset.zip), licence field 'MIT License', created 2021-10-06; file list LICENSE (1076 bytes), README.md, ahte_dataset.zip (45,521,082 bytes)"
  - url: https://github.com/beratkurar/arabic_handwritten_textline_extraction_dataset/blob/master/LICENSE   # s5
    where: "LICENSE file, first lines: 'MIT License', 'Copyright (c) 2021 Berat Kurar Barakat'"
  - url: https://arxiv.org/pdf/2003.08632v2   # s6
    where: "Kurar Barakat et al., 'Unsupervised deep learning for text line segmentation' (arXiv 2003.08632v2): Abstract; Sec. IV.A 'VML-AHTE' and footnote 1; Fig. 7 caption; Sec. V first paragraph"
  - url: https://arxiv.org/pdf/2101.08299v1   # s7
    where: "Barakat, Droby, Kassis, El-Sana, 'Text Line Segmentation for Challenging Handwritten Document Images Using Fully Convolutional Network' (ICFHR 2018, arXiv 2101.08299v1): Sec. I last paragraph, Sec. III 'Dataset', PDF pp. 1 and 3"
  - url: experiments/shared/arabic_lines/datasets.json   # s8
    where: "This repository, entry slug 'vml-ahte': files[0] (pinned raw.githubusercontent URL at commit cea11557, 45,521,082 bytes, 'none published' checksum), split 'official: train 20 (pool 18 + val 2 seeded) / test 10', annotation, format, gt_baselines, notes (shared pages with VML-MOC)"
  - url: experiments/shared/arabic_lines/prepare.py   # s9
    where: "This repository, function read_vml_ahte (lines 228-231): zip layout ahte_{train,test}_ground_xml/*.xml and ahte_{train,test}_binary_images/*.png, 20 train, 10 test"
  - url: runs/20261211-experimenter-oracle-vml-ahte-zeroshot/metrics.json   # s10
    where: "This repository, E-B3-06 oracle run: flags.pages 10, flags.gt_lines 271, flags.gt_baselines_derived 271, flags.baseline_rule polygon_lower_quarter_v1"
  - url: results/results.csv   # s11
    where: "This repository, results/results.csv as of 2026-12-19: rows whose dataset column is dataset/vml-ahte (r-0407, r-0416, r-0424, r-0432, r-0440, r-0478 to r-0486, r-0570; all kind reproduced)"
  - url: https://link.springer.com/article/10.1007/s10032-025-00526-w/tables/2   # s12
    where: "Rabaev and Litvak 2025 review (paper/doi-10-1007-s10032-025-00526-w), Table 2 row 16 'VML-AHTE', as condensed in that card"
links: [paper/arxiv-2101.07370, paper/doi-10-1007-s10032-025-00526-w, dataset/diva-hisdb, metric/line-iou, metric/pixel-iou, metric/line-f-measure, metric/detection-rate, metric/recognition-accuracy, metric/cbad-f-value, method/kraken-blla, method/doc-ufcn, method/pp-ocrv5-det, method/pp-ocrv5-det-quad, method/surya, method/connectivity-aware-unetpp, method/unet-resnet34-smp, dataset/vml-moc]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A 30-page dataset of binary images of handwritten Arabic manuscript pages for text line extraction, from the Visual Media Lab (Ben-Gurion University). [s1] [s4]
- Its stated challenge is crowded or rich diacritics and touching and overlapping characters and text lines. [s1] [s4] [s6]
- No paper found states that it introduces the dataset; `paper/arxiv-2101.07370` (FCN+EM) gives the fullest description, calls it "a newly published dataset" and has no citation for it. [s1]
- The official release is the GitHub repository `beratkurar/arabic_handwritten_textline_extraction_dataset` (MIT); the README links a BGU host for the same zip. [s4] [s5]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Handwritten Arabic manuscript pages, "selected from several manuscripts"; binary (binarised) document images | [s1] [s6] |
| Pages (train/val/test) | 30 pages: 20 train / 10 test; no validation split defined | [s1] [s4] |
| Lines | Not stated in the papers or README. Our parse counts 271 GT lines on the 10 test pages | [s10] |
| Classes (exact list) | One class: text line (line-level labels); no region classes | [s1] [s4] |
| Annotation format | Bounding polygons in PAGE XML, colour pixel labels, DIVA pixel labels; labelled at line level by native Arabic speakers (README); no baselines | [s1] [s4] [s8] |
| Licence | MIT License (GitHub licence field and LICENSE, "Copyright (c) 2021 Berat Kurar Barakat"), https://github.com/beratkurar/arabic_handwritten_textline_extraction_dataset/blob/master/LICENSE | [s4] [s5] |
| Access | direct (GitHub, no login) | [s4] |
| Download URL(s) and size | https://github.com/beratkurar/arabic_handwritten_textline_extraction_dataset, file ahte_dataset.zip, 45,521,082 bytes; no checksum published | [s4] [s8] |
| Official metric + eval script | None defined with the dataset. Its users report ICDAR 2013 DR / RA / FM and ICDAR 2017 Line IU / Pixel IU; no script version is named | [s3] [s6] |

## Known issues (label noise, overlaps, leakage)
- Same source pages as VML-MOC: AHTE annotates main-text lines, MOC the side notes; AHTE's train split holds pages named moc_test_*. Never train on one and test on the other. [s8]
- No baselines in the ground truth: our cBAD scores use baselines derived from the GT polygons (rule polygon_lower_quarter_v1, 271 of 271 test lines). [s8] [s10]
- Image provenance (manuscripts, collection, period) is not given by the dataset papers or README. [s1] [s4]
- A 2018 paper by the same group describes a 30-page Arabic dataset from the Islamic Heritage Project (Harvard), two manuscripts, 2732 lines, line-mask labels, at https://www.cs.bgu.ac.il/vml/; whether VML-AHTE derives from it is not stated anywhere found. [s7]
- The BGU URLs printed in the papers (`www.cs.bgu.ac.il/~berat/data/ahte_dataset`) were not opened for this card; the GitHub copy is the one in use. [s1] [s4]
- The 2025 review lists VML-AHTE as 20/-/10 text-line pages, with the beratkurar.github.io zip URL. [s12]

## Reported results
- Reported by `paper/arxiv-2101.07370`, Table 1 (FCN+EM, MRCNN, Human+EM; Line IU, Pixel IU, DR, RA, FM): in `results/inbox/L-000179.csv`, not yet merged. [s3]

## Results in this repository
- Reproduced, cBAD F on the 10 test pages, zero-shot (E-B3-06): r-0407 (`method/doc-ufcn`), r-0416 (`method/kraken-blla`), r-0424 (`method/pp-ocrv5-det`), r-0432 (`method/pp-ocrv5-det-quad`), r-0440 (`method/surya`). [s11]
- Reproduced, cBAD F, few-shot k = 1/3/5 pages (E-B3-07): r-0478 to r-0480 (`method/kraken-blla`), r-0481 to r-0483 (`method/connectivity-aware-unetpp`), r-0484 to r-0486 (`method/unet-resnet34-smp`). [s11]
- Reproduced, pixel-vs-object metric rank agreement on the E-B3-07 configs (E-B3-04): r-0570. [s11]

## Local copy (dataset agent fills)
- Not filled by a dataset agent. Experiments E-B3-06/07 download the zip with `experiments/shared/arabic_lines/get_data.sh` (pinned commit cea11557) into `$DATA_ROOT/arabic-lines/_raw/vml-ahte`; the zip holds ahte_{train,test}_ground_xml and ahte_{train,test}_binary_images. [s8] [s9]
