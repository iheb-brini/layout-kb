---
id: concept/document-parsing
type: concept
title: Document parsing
aliases: ["DP", "document parsing", "structured document extraction"]
blocks: [B6, B0]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2410.21169v5   # s1
    where: "paper/arxiv-2410.21169 (survey): Sec. 1 p. 2; Sec. 2.1 pp. 3-4; Sec. 3.3 p. 8; Sec. 10.1 pp. 26-27"
links: [paper/arxiv-2410.21169, method/mineru2-5, method/paddleocr-vl, method/glm-ocr, method/dots-ocr]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Converting unstructured or semi-structured documents into structured, machine-readable representations, keeping element types, structural relations and reading order; outputs are typically Markdown, JSON, HTML or LaTeX (Sec. 1, p. 2; Sec. 2.1, p. 3) [s1]
- Formal statement in the survey: a mapping f: D → S from the space of document page images D to structured representations S, where S = f(D) holds content plus element types, spatial relations and reading order (Sec. 2.1, pp. 3-4) [s1]
- Contrasted with OCR, which "focuses primarily on transcribing textual content" (Sec. 1, p. 2) [s1]

## Why it matters for layout

- In pipeline systems, layout analysis is the first stage, and its errors cascade into OCR and element parsing (Sec. 3.3, p. 8; Sec. 10.1, p. 26) [s1]
- In multi-stage VLM parsers, a separate layout step remains (e.g. MinerU2.5 coarse layout on a downsampled page; GLM-OCR with PP-DocLayout-V3); the survey notes that this reintroduced decomposition "can partially restore inter-stage dependencies" (Sec. 9.3, p. 26) [s1]
- End-to-end specialized VLMs jointly model layout detection, content recognition and structural relations, with a single autoregressive sequence encoding geometry, text and relations (Sec. 9.2, pp. 24-25) [s1]

## Related methods and metrics

- Two paradigms: modular pipelines vs. VLM-based models (general-purpose, end-to-end specialized, multi-stage specialized) (Sec. 3.3, p. 8; Sec. 9, p. 22) [s1]
- End-to-end evaluation, e.g. OmniDocBench with Overall, TextEdit, FormulaCDM, TableTEDS, TableTEDS_s, R-orderEdit columns (Table 2, p. 23) [s1]

## Canonical sources

- `paper/arxiv-2410.21169` (survey, 2024; v5 2026) [s1]

## Open questions

- Curator, L-000455 (2026-12-19): two inferences were removed because the survey does not state them. (1) Whether layout quality "bounds" end-to-end quality in multi-stage VLM parsers. (2) Whether end-to-end VLMs expose no separate layout output; dots.ocr, for example, has a layout-only prompt (`method/dots-ocr`).
