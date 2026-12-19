---
id: concept/table-canonicalization
type: concept
title: "Table structure canonicalization (oversegmentation correction)"
aliases: ["canonicalization", "oversegmentation", "canonical structure annotation", "PubTables-1M canonicalization"]
blocks: [B5]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s1: Sec. 1 'Introduction', p. 2 (definition of oversegmentation and its two problems); Figure 3, p. 3"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s2: Sec. 3 'Canonicalization', Algorithm 1 and text, p. 5; 'Limitations', p. 6"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s3: Sec. 3 'Dataset statistics and splits', p. 6; Table 2, p. 6"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s4: Sec. 5 'Experiments', p. 8; Table 4, p. 8"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s5: README at commit 16d124f, News 03/07/2023 (scripts to canonicalize FinTabNet and SciTSR), line 24. Read 2026-12-19"
links: [paper/arxiv-2110.00061, method/table-transformer, dataset/pubtables-1m]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Oversegmentation: a spanning header cell is annotated as several grid cells; with invisible borders the table looks the same, but the annotation contradicts its logical structure [s1]
- Canonicalization: merging adjacent header cells under fixed rules so each table has one unique, unambiguous structure annotation [s1] [s2]
- Assumptions: tables follow the Wang model (headers are trees, every internal node has at least two children), each value is indexed by a unique set of keys, and cells are only oversegmented where this does not change appearance [s2]
- Algorithm 1 first extends the column header, labels projected row headers (rows with one non-blank cell in the first column), and adds the first column to the row header when needed; it then merges cells (Lines 9-14) [s2]

## Why it matters for layout

- Oversegmented labels give contradictory training signal and underestimate performance at evaluation [s1]
- On PubTables-1M, canonicalization changed 34.7% of tables (65.8% of complex ones); complex tables rose from 40.1% to 52.7% [s3]
- Estimated tables with an oversegmented projected row header, of tables with one: SciTSR 15.79%, PubTabNet 58.65%, FinTabNet 98.87%, PubTables-1M 0% [s3]
- DETR trained and tested on canonical labels: complex-table AccCont 0.6944; DETR-NC trained and tested on non-canonical labels: 0.5360 [s4]

## Related methods and metrics

- `method/table-transformer` is trained on canonicalized labels [s4]
- Measured with AccCont, GriTS (`metric/grits-top`, `metric/grits-con`, `metric/grits-loc`) and AdjCont [s4]
- The official repository later added scripts to canonicalize FinTabNet and SciTSR [s5]

## Limits

- Algorithm 1 is designed for PMCOA annotations; other datasets may need more assumptions [s2]
- It does not guarantee mistake-free annotations [s2]

## Canonical sources

- Smock, Pesala, Abraham, "PubTables-1M", arXiv 2110.00061 [s1]
