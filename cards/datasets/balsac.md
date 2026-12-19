---
id: dataset/balsac
type: dataset
title: "Balsac (line-annotated pages of French parish registers)"
aliases: ["Balsac", "BALSAC", "Balsac dataset"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2012.14163v2   # s1
    where: "paper/arxiv-2012.14163 (Boillet, Kermorvant, Paquet, ICPR 2020), arXiv PDF v2, read in full 2026-12-19: Sec. IV 'Data' item 1) 'Balsac', Table I and Fig. 3, p. 4"
  - url: https://arxiv.org/pdf/2012.14163v2   # s2
    where: "Table V 'Splitting of the Multiple document dataset' and Sec. V-C, p. 6"
  - url: https://arxiv.org/pdf/2012.14163v2   # s3
    where: "Sec. III-B, p. 2 (whole Balsac corpus 'almost 2 million pages'; dhSegment up to 66 days on a GeForce RTX 2070); Sec. VII, p. 8 (act segmentation as future work)"
links: [paper/arxiv-2012.14163, method/doc-ufcn]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- 913 page images taken from 74 registers, chosen among 44,742 registers, annotated at text-line level. [s1]
- The pages show acts written in French. [s1]
- The source corpus from which the registers come has almost 2 million pages. [s3]
- Used in `paper/arxiv-2012.14163` to train and test `method/doc-ufcn`. [s1]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Registers of acts written in French (historical) | [s1] |
| Pages (train/val/test) | 913 in total; 730 / 92 / 91 in the paper's split | [s1] [s2] |
| Text lines | 46,159 in total; 37,191 / 4,612 / 4,356 per split | [s1] [s2] |
| Mean image size | [3882, 2418] px (order of the two values not stated) | [s1] |
| Classes (exact list) | text line (line-level annotation); act-level labels not described | [s1] |
| Annotation format | not stated in this source | [s1] |
| Licence | not stated in this source | [s1] |
| Access | not stated in this source | [s1] |
| Download URL(s) and size | not stated in this source | [s1] |
| Official metric + eval script | none named; the paper scores pixel IoU, precision, recall, F1 for the line class | [s1] |

## Known issues (label noise, overlaps, leakage)
- Balsac is 43 % of the paper's mixed "Multiple document dataset", which the authors give as the reason pre-training on the mix helped it less. [s2]

## Local copy (dataset agent fills)
- None. No public download location is known; no download_dataset lead proposed.

## Open questions
- Whether this dataset is public, under what licence, and where it can be obtained.
- Who holds the Balsac registers (the paper does not say).
