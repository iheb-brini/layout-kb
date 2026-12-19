---
id: dataset/vml-moc
type: dataset
title: "VML-MOC (Visual Media Lab - Multiply Oriented and Curved)"
aliases: ["VML-MOC", "MOC", "moc_dataset.zip", "Multiply oriented and curved handwritten text line dataset"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2101.07542v1   # s1
    where: "paper/arxiv-2101.07542 (introducing paper, ASAR/ICDARW 2019), read in full 2026-12-19: Abstract and Sec. I, PDF p. 1; Sec. III 'VML-MOC dataset', footnote 1, III.A, PDF p. 2"
  - url: https://arxiv.org/pdf/2101.07542v1   # s2
    where: "paper/arxiv-2101.07542: Sec. III.B 'PAGE xml file', III.C 'DIVA pixel labeling', Fig. 4, PDF p. 3"
  - url: https://arxiv.org/pdf/2101.07542v1   # s3
    where: "paper/arxiv-2101.07542: Sec. V 'Evaluation' (footnote 2, Eqs. 5-9, V.C), PDF pp. 4-5; Sec. VI and Table I, PDF p. 5"
  - url: https://zenodo.org/records/3559101   # s4
    where: "Zenodo record via API (zenodo.org/api/records/3559101), fetched 2026-12-19: title, creators, publication_date 2019-12-01, description, license id 'cc-by-4.0', keywords, version v1, files: moc_dataset.zip 27,133,981 bytes, md5 c13ed7fd81af7404643ab0986aee6566"
  - url: https://beratkurar.github.io/data/moc_dataset.zip   # s5
    where: "HTTP HEAD 2026-12-19: HTTP 200, content-length 29,340,701 bytes. The paper's footnote URL www.cs.bgu.ac.il/~berat/data/moc_dataset.zip returned HTTP 404 the same day"
  - url: https://arxiv.org/pdf/2101.07370v1   # s6
    where: "paper/arxiv-2101.07370 (FCN+EM): Sec. 3.3 'VML-MOC', PDF p. 5; Sec. 4.1 (blob lines drawn by hand for VML-MOC), PDF p. 6; Sec. 5.4 and Table 2, PDF pp. 11-12"
  - url: experiments/shared/arabic_lines/datasets.json   # s7
    where: "This repository, entry slug 'vml-moc': files (Zenodo URL, bytes, md5), split 'official: train 20 (pool 18 + val 2 seeded) / test 10', annotation 'side notes only ... no baselines', notes (same source pages as VML-AHTE); entry slug 'vml-ahte', notes (AHTE annotates main text, MOC the side notes; AHTE's train split holds moc_test_* pages)"
  - url: experiments/shared/arabic_lines/prepare.py   # s10
    where: "This repository, function read_vml_moc (lines 234-237): zip layout moc_dataset/{train,test}/moc_{split}_xml/*.xml and moc_{split}_images/*.png (20 train, 10 test)"
  - url: runs/20261211-experimenter-oracle-vml-moc-zeroshot/metrics.json   # s8
    where: "This repository, E-B3-06 oracle run: flags.pages 10, flags.gt_lines 634, flags.gt_baselines_derived 634, flags.baseline_rule polygon_lower_quarter_v1"
  - url: results/results.csv   # s9
    where: "This repository, results/results.csv as of 2026-12-19: rows with dataset dataset/vml-moc: r-0408, r-0417, r-0425, r-0433, r-0441 (reproduced); r-1660 to r-1674 (reported, paper/arxiv-2101.07370); r-1949 to r-1952 (reported, paper/arxiv-2101.07542)"
links: [paper/arxiv-2101.07542, paper/arxiv-2101.07370, dataset/vml-ahte, metric/line-iou, metric/pixel-iou, metric/cbad-f-value, metric/line-f-measure, metric/detection-rate, metric/recognition-accuracy, method/unnamed-kurar-barakat-2019-multi-oriented-gaussian, method/doc-ufcn, method/kraken-blla, method/pp-ocrv5-det, method/pp-ocrv5-det-quad, method/surya]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A benchmark of 30 handwritten document images for extracting heavily skewed and curved text lines, from the Visual Media Lab (Ben-Gurion University). [s1] [s4]
- The lines are side notes written on page margins by different writers over the years, at orientations from 0° to 180° or curvilinear. [s1] [s4]
- Images are binarised and contain only the side notes, so methods face no page segmentation or main-text/side-text separation. [s1] [s4]
- Introduced by `paper/arxiv-2101.07542`; the Zenodo record cites it as the 3rd International Workshop on Arabic and derived Script Analysis and Recognition (ASAR), pp. 13-18, 2019, DOI 10.1109/ICDARW.2019.50109. The official release is Zenodo record 3559101 (CC BY 4.0). [s1] [s4]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Handwritten manuscript pages (side notes only), from several manuscripts: some from a private library in the old city of Jerusalem, others from the Islamic manuscript digitization project of Leipzig University Library; Zenodo keywords say "Arabic historical documents" | [s1] [s4] |
| Pages (train/val/test) | 30 pages: 20 train / 10 test, chosen randomly; no validation split | [s1] [s4] |
| Lines | Not stated by the paper or record. Our parse counts 634 GT lines on the 10 test pages | [s8] |
| Classes (exact list) | One class: text line | [s1] [s2] |
| Annotation format | Three forms: raw pixel labeling (0 = background, k = k-th line), DIVA pixel labeling (RGB: text line (0,0,1), boundary (128,0,0), background (0,0,0)), PAGE XML with one concave-hull bounding polygon per line; annotated with Aletheia; no baselines | [s1] [s2] [s7] |
| Licence | Creative Commons Attribution 4.0 (Zenodo license id cc-by-4.0), https://creativecommons.org/licenses/by/4.0/ | [s4] |
| Access | direct (Zenodo, no login) | [s4] |
| Download URL(s) and size | https://zenodo.org/records/3559101, file moc_dataset.zip, 27,133,981 bytes, md5 c13ed7fd81af7404643ab0986aee6566 | [s4] |
| Official metric + eval script | ICDAR2017 line segmentation evaluator (github.com/DIVA-DIA/DIVA_Line_Segmentation_Evaluator, version not named): mean pixel IU and mean line IU over test pages, line threshold 0.75 | [s3] |

## Known issues (label noise, overlaps, leakage)
- Same source pages as VML-AHTE (AHTE annotates main text, MOC the side notes); never train on one and test on the other. [s7]
- The paper says the images "purely contain binarized side notes"; the E-B3-06 result conditions say main-text lines a method finds count against precision, which implies main text in the images used. Unresolved; check the Zenodo images. [s1] [s9]
- The paper's download URL (cs.bgu.ac.il) is dead (HTTP 404); a beratkurar.github.io copy exists but its zip is 29,340,701 bytes, not the Zenodo 27,133,981 bytes, so the two may differ. [s5] [s4]
- Our reproduced rows used the github.io copy; their match to Zenodo 3559101 is marked UNVERIFIED. [s9]
- The Fig. 4 caption of the introducing paper swaps the colour codes: it gives (0, 0, 1) to background pixels inside polygons and (128, 0, 0) to foreground pixels, while the text of Sec. III.C and the labels in Fig. 4 give text line (0, 0, 1) and boundary (128, 0, 0). The Facts table follows the text. [s2]
- No baselines in the GT: our cBAD scores use baselines derived from GT polygons (634 of 634 test lines). [s8]
- The dataset paper does not name the script of the notes; "Arabic" comes from the Zenodo keywords and the venue. [s1] [s4]

## Reported results
- Introducing paper, Table I (test, pct): multi-oriented Gaussian mean pixel IU 80.96, mean line IU 60.99; single-oriented Gaussian 37.88 / 12.89; rows r-1949 to r-1952 in `results/results.csv`. [s3]
- `paper/arxiv-2101.07370`, Table 2: FCN+EM, FCN+EM+Aug, Human+EM rows r-1660 to r-1674 (Line IU, Pixel IU, DR, RA, FM). [s6] [s9]
- That paper's Table 2 row for its ref. [5] prints 60.99 and 80.96, the same two values as Table I of the introducing paper. [s3] [s6]

## Results in this repository
- Reproduced, cBAD F on the 10 test pages, zero-shot (E-B3-06): r-0408 (`method/doc-ufcn`), r-0417 (`method/kraken-blla`), r-0425 (`method/pp-ocrv5-det`), r-0433 (`method/pp-ocrv5-det-quad`), r-0441 (`method/surya`). [s9]

## Open questions
- Curator check (L-000454, 2026-12-19): the row ids for pp-ocrv5-det, pp-ocrv5-det-quad and Surya were off by one (r-0426, r-0434, r-0442 are AraMS-28k rows) and are fixed. "ASAR workshop at ICDAR 2019" was not in the arXiv PDF; it now quotes the Zenodo record. All other lines held against s1-s9. Left `found` for a re-check.
- Curator re-check (L-000459, 2026-12-19): every line held against s1-s9 (s4 Zenodo API, s5 HTTP 200 with 29,340,701 B, BGU URL HTTP 404, rows r-0408 to r-0441 and r-1660 to r-1674, r-1949 to r-1952) except two locator faults: the zip layout in "Local copy" is in `prepare.py`, not in `datasets.json` (s10 added), and the AHTE side of the shared-pages note is in the vml-ahte entry (s7 locator widened). Left `found`.

## Local copy (dataset agent fills)
- Not filled by a dataset agent. Experiment scripts fetch the Zenodo zip into `$DATA_ROOT/arabic-lines/_raw/vml-moc` (layout moc_dataset/{train,test}/moc_{split}_xml and moc_{split}_images). [s7] [s10]
