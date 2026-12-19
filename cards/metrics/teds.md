---
id: metric/teds
type: metric
title: TEDS (Tree-Edit-Distance-based Similarity)
aliases: ["TEDS", "Tree-Edit-Distance-based Similarity", "TableTEDS", "Table TEDS"]
blocks: [B5, B6]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2410.21169v5   # s1
    where: "paper/arxiv-2410.21169 (survey), Appendix I.1 'Metrics', Eq. (5) and following paragraph, p. 37; Table 2, p. 23; appendix ref. [95], p. 46"
links: [metric/teds-s, paper/arxiv-2410.21169, dataset/omnidocbench-v1-5]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey, a secondary source. The defining paper (appendix ref. [95]: Zhong, ShafieiBavani, Jimeno Yepes, "Image-based table recognition: data, model, and evaluation", ECCV 2020) has not been read yet; its definition should be appended when it is [s1]

## Definition

- Similarity between a predicted and a ground-truth table, each serialised as an HTML tree, computed from the tree edit distance (Appendix I.1, p. 37) [s1]
- Formula as text: TEDS(T1, T2) = 1 - TED(T1, T2) / max(size(T1), size(T2)), where TED is the tree edit distance between the two HTML trees (Eq. (5), p. 37) [s1]
- The survey does not define size(T); curator check L-000208 removed the earlier gloss "size is the number of nodes", which the survey does not state (see Open questions) [s1]
- Scores both structural tags and cell content (Appendix I.1, p. 37) [s1]
- Motivation given: string edit distance on HTML or LaTeX cannot capture hierarchical structure (Appendix I.1, p. 37) [s1]

## Reference implementation

- Not given in the survey. Open question: the reference code of the ECCV 2020 paper (PubTabNet release) and the OmniDocBench toolkit version used for "TableTEDS" [s1]

## Known pitfalls

- Open questions, not answered by the survey: cost of node edits for cell content (string distance inside cells), how "size" counts nodes, and how a page with several tables is aggregated [s1]

## Open questions

- What size(T) counts (presumably tree nodes) must come from the defining ECCV 2020 paper (appendix ref. [95], p. 46), not yet carded; curator check L-000208, 2026-12-19 [s1]

## Which datasets use it

- OmniDocBench-v1.5 end-to-end evaluation, column "TableTEDS" (higher is better) in the survey's compiled Table 2 (Table 2, p. 23) [s1]
- PubTabNet is named as the benchmark that established HTML-based table supervision (Appendix I.2, p. 38) [s1]
