---
id: metric/teds-s
type: metric
title: S-TEDS (structure-only TEDS)
aliases: ["S-TEDS", "TEDS-S", "TEDS_s", "TableTEDS_s", "Table TEDS-S"]
blocks: [B5, B6]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2410.21169v5   # s1
    where: "paper/arxiv-2410.21169 (survey), Appendix I.1 'Metrics', paragraph after Eq. (5), p. 37; Table 2, p. 23; appendix ref. [25], p. 43"
links: [metric/teds, paper/arxiv-2410.21169, dataset/omnidocbench-v1-5]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey, a secondary source; the survey attributes S-TEDS to appendix ref. [25] (Huang et al., CVPR 2023, "Improving table structure recognition with visual-alignment sequential coordinate modeling") [s1]
Open question: that attribution was not checked against the cited paper or against earlier uses of a structure-only TEDS [s1]

## Definition

- TEDS (see `metric/teds`) computed while ignoring cell content, so only logical structure counts: rows, columns and spanning relations (Appendix I.1, p. 37) [s1]
- Described as "suitable for structure-centric benchmarking" (Appendix I.1, p. 37) [s1]

## Reference implementation

- Not given in the survey [s1]

## Known pitfalls

- Open question: whether OmniDocBench's "TableTEDS_s" column is exactly this structure-only variant; the survey labels the column but does not define it (Table 2, p. 23) [s1]

## Which datasets use it

- OmniDocBench-v1.5, column "TableTEDS_s" (higher is better) in the survey's compiled Table 2 (Table 2, p. 23) [s1]
