---
id: dataset/real5-omnidocbench
type: dataset
title: Real5-OmniDocBench
aliases: []
blocks: [B8, B6]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2601.21957v2            # s1
    where: "Sec. 1 (third bullet) p. 3; Sec. 4.1 'Real5-OmniDocBench' and Figure 4, pp. 12-13"
  - url: https://arxiv.org/abs/2601.21957v2            # s2
    where: "Appendix B p. 20, footnote 1 (dataset URL); reference [36], p. 18"
  - url: https://arxiv.org/abs/2601.21957v2            # s3
    where: "Sec. 4.1 Table 3 p. 13; Appendix B Tables A2-A6, pp. 20-22 (column headers)"
links:
  - dataset/omnidocbench-v1-5
  - paper/arxiv-2601.21957
  - paper/arxiv-2603.04205
  - metric/omnidocbench-overall
  - metric/reading-order-edit-distance
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A robustness benchmark built from OmniDocBench v1.5 by re-capturing its pages under real physical conditions. [s1]
- Five scenarios: scanning, warping, screen photography, illumination, skew; all except scanning were captured with handheld mobile devices. [s1]
- Each subset keeps one-to-one correspondence with OmniDocBench v1.5 and uses its ground truth and evaluation protocol. [s1]
- Described here from the PaddleOCR-VL-1.5 report; its own paper is arXiv 2603.04205 (reference [36]), not read for this card. [s2]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Same pages as OmniDocBench v1.5, physically re-captured | [s1] |
| Pages (train/val/test) | Evaluation only; page count per scenario not stated in this report | [s1] |
| Classes (exact list) | Inherits OmniDocBench v1.5 ground truth; not restated | [s1] |
| Annotation format | Inherits OmniDocBench v1.5 ground truth; not restated | [s1] |
| Licence | Not stated in the report | [s2] |
| Access | Hugging Face dataset page given in the report; access terms not checked | [s2] |
| Download URL(s) and size | https://huggingface.co/datasets/PaddlePaddle/Real5-OmniDocBench ; size not stated | [s2] |
| Official metric + eval script | OmniDocBench v1.5 protocol: Overall, Text Edit, Formula CDM, Table TEDS, Reading Order Edit, per scenario | [s1] [s3] |

## Known issues (label noise, overlaps, leakage)
- Not discussed in the report. [s1]
