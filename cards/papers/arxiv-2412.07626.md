---
id: paper/arxiv-2412.07626
type: paper
title: "OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations"
aliases: ["OmniDocBench", "Ouyang et al. 2025 (CVPR)"]
blocks: [B1, B4, B6]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2412.07626v2
    where: "s1: arXiv PDF v2 (25 Mar 2025, 32 pages incl. supplement, read in full 2026-12-19): title block and abstract p. 1; Sec. 1 p. 1-2; Table 1 p. 3; Sec. 3.1-3.2 and Fig. 3 p. 4; Sec. 3.3, Sec. 4.1-4.2 and Fig. 4 p. 5; Tables 2-5, Sec. 4.2 'Ignore Handling' and Sec. 4.3 p. 6; Tables 6-7, Sec. 4.3 (end), 5, 5.1 p. 7; Tables 8-9; Sec. 5.2-6 p. 8; Suppl. Sec. I-II p. 12; Suppl. Sec. III p. 12-14; Suppl. Sec. IV-V p. 14"
  - url: http://export.arxiv.org/api/query?id_list=2412.07626
    where: "s2: arXiv API record, queried 2026-12-19: 20 authors, first Linke Ouyang, last Conghui He; published 2024-12-10; updated 2025-03-25 (v2); arxiv:comment 'Accepted by CVPR2025'"
  - url: https://github.com/opendatalab/OmniDocBench/tree/59b103c4b47d3a01fada83491585d6512a40c0bc
    where: "s3: official repository, commit 59b103c4 (2026-04-10, head of branch v1_5 on 2026-12-17); default branch main; licence Apache-2.0 per GitHub API (2026-12-19); README.md 'Updates' (2025/09/25 v1.0 -> v1.5) and 'End-to-End Evaluation'; dataset/end2end_dataset.py; metrics/cal_metric.py; read as text, not run"
links:
  - metric/reading-order-edit-distance
  - dataset/omnidocbench
  - dataset/omnidocbench-v1-0
  - dataset/omnidocbench-v1-5
  - metric/teds
  - metric/coco-map
  - method/mineru
  - method/marker
  - method/mathpix
  - method/got-ocr
  - method/nougat
  - method/gpt-4o
  - method/qwen2-vl-72b
  - method/internvl2-76b
  - metric/omnidocbench-overall
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Introduces OmniDocBench, a page-level document parsing benchmark of 981 PDF pages from 9 document types, with layout, reading-order, text, formula and table annotations (Abstract p. 1; Sec. 3.3, p. 5). [s1]
- Defines an end-to-end evaluation pipeline on model markdown output: extraction, Adjacency Search Match, ignore handling, then per-element metrics (Sec. 4, Fig. 4, p. 5-6). [s1]
- Introduces the reading-order score "Read Order Edit": Normalized Edit Distance over text components (Sec. 4.3, p. 6-7; Table 2, p. 6); see `metric/reading-order-edit-distance`. [s1]
- Benchmarks 3 pipeline tools, 2 expert VLMs and 3 general VLMs end to end, and layout, table, OCR and formula models per component (Sec. 5, Tables 2-9, p. 6-8). [s1]
- Authors: 20, from Shanghai AI Laboratory, Abaka AI and 2077AI; first author Linke Ouyang, corresponding Conghui He; CVPR 2025 (p. 1; arXiv comment). [s1] [s2]

## Task(s) addressed
- B6: end-to-end document parsing of a full PDF page into markdown, scored per element type (Sec. 1, p. 1-2; Sec. 4, p. 5-6). [s1]
- B4: reading order of text components, scored as part of the end-to-end evaluation (Sec. 4.3, p. 6-7; Table 5, p. 6). [s1]
- B1/B2: layout detection on an OmniDocBench layout subset, scored with mAP per page type (Table 6, p. 7; Sec. 5.2, p. 8). [s1]
- Out of scope here but evaluated: text OCR, formula recognition, table recognition per component (Tables 7-9, p. 7-8; Sec. 5.2, p. 8). [s1]

## Method
- Data: over 200,000 PDFs from Common Crawl, Google, Baidu and internal data; ResNet-50 features clustered with Faiss; 6,000 visually diverse pages sampled from 10 cluster centres; balanced manually to 981 pages (Sec. 3.1, p. 4). [s1]
- Annotation: pre-annotation with fine-tuned LayoutLMv3 (layout), PaddleOCR (text), UniMERNet (formulas) and GPT-4o (tables); annotators correct boxes and add reading order and affiliation; three researchers review formulas and tables flagged by CDM rendering (Sec. 3.2.2, p. 4). [s1]
- Layout annotation: boxes for 19 region categories, 15 block-level and 4 span-level; 3 page-interference categories mask regions out of evaluation (Abstract p. 1; Sec. 3.2.1, p. 4; Suppl. Sec. II, p. 12). [s1]
- Reading-order annotation: all components except headers, footers and page notes carry reading order, "over 16,000 annotations" (Sec. 3.3, p. 5). [s1]
- Extraction: preprocess markdown (remove images, leading markdown tags, normalise repeated characters); regex extraction in the order LaTeX tables, HTML tables, display formulas, markdown tables, code blocks; the rest is pure text split on double line breaks (single if none) (Sec. 4.1, p. 5). [s1]
- Reading order extraction: start and end positions of each extracted element in the markdown are recorded (Sec. 4.1, p. 5). [s1]
- Adjacency Search Match: a Normalized Edit Distance matrix between GT and predicted paragraphs; pairs above a similarity threshold match; for the rest, fuzzy subset matching and merging of adjacent paragraphs until the distance stops improving (Sec. 4.2, p. 5). [s1]
- Ignore handling: headers, footers, page numbers, page footnotes, and figure/table captions and footnotes take part in matching but are excluded from metrics (Sec. 4.2, p. 6; Suppl. Sec. V, p. 14). [s1]
- Metrics: text by Normalized Edit Distance averaged at sample level; tables by TEDS and Normalized Edit Distance after conversion to HTML; formulas by CDM, Normalized Edit Distance and BLEU; reading order by Normalized Edit Distance over text components (Sec. 4.3, p. 6-7). [s1]
- Evaluated systems: MinerU (v0.9.3), Marker (v1.2.3), Mathpix; GOT-OCR2.0, Nougat; GPT-4o, Qwen2-VL-72B, InternVL2-76B (Sec. 5, p. 7; Suppl. Sec. IV, p. 14). [s1]
- Settings: pipeline tools at default settings; Nougat 0.1.0-base (350M); GOT-OCR in format OCR mode; general VLMs with do_sample=False, max token 32000 for Qwen2-VL-72B and 4096 for InternVL2-Llama3-76B, GPT-4o at default (Suppl. Sec. IV, p. 14). [s1]

## Datasets used
- `dataset/omnidocbench-v1-0`: the 981-page set of this paper, all pages, split by language (EN/ZH), page type, page attributes and column layout (Tables 2-5, p. 6). [s1]
- The toolkit README calls the later 1,355-page release v1.5 (374 pages added, newspaper and note images raised from 72 to 200 DPI) and keeps v1.0 on branch `v1_0` (README 'Updates' 2025/09/25). [s3]
- Page types: book, slides, financial report, textbook, exam paper, magazine, academic paper, notes, newspaper (Table 3, p. 6). [s1]
- Page attributes: PDF type, layout type (single, double, three column, complex), language (English, Chinese, mixed), fuzzy scan, watermark, colourful background (Fig. 2, p. 2; Suppl. Sec. II, p. 12). [s1]
- Annotation counts: over 20,000 block-level annotations in 15 categories, including 15,979 text paragraphs, 989 image boxes, 428 table boxes; over 70,000 span-level annotations including 4,009 inline formulas and 357 footnote markers (Sec. 3.3, p. 5). [s1]

## Reported results
- Read Order Edit (lower is better), EN/ZH, Table 2: MinerU 0.079/0.292, Marker 0.114/0.34, Mathpix 0.108/0.304, GOT-OCR 0.141/0.28, Nougat 0.382/0.954, GPT4o 0.128/0.251, Qwen2-VL-72B 0.119/0.193, InternVL2-76B 0.317/0.228 (Table 2, p. 6). [s1]
- Read order by column layout (mean/variance), Table 5: e.g. Qwen2-VL-72B single 0.066, double 0.145, three 0.204, complex 0.394; MinerU single 0.311, double 0.101, three 0.117, complex 0.385 (Table 5, p. 6). [s1]
- Authors' reading: all models drop on multi-column and complex layouts; MinerU's single-column score is hurt by handwritten notes, most of which are single column (Sec. 5.1, p. 7; Suppl. Sec. III, p. 13). [s1]
- All 48 reading-order values (Table 2 and Table 5, 8 systems) are rows r-1446 to r-1493 of `results/results.csv` under `metric/reading-order-edit-distance`, dataset `dataset/omnidocbench-v1-0` (merged by curator L-000207). [s1]
- Not taken in this lead: text, formula, table and overall edit columns of Table 2, Tables 3-4 (text edit by page type and attribute), Table 6 (layout mAP), Tables 7-9 (table, OCR, formula components) (p. 6-8). [s1]

## Code and weights
- Evaluation code and data: https://github.com/opendatalab/OmniDocBench (Abstract, p. 1). [s1]
- Repository licence Apache-2.0; branch `v1_5` head 59b103c4 (2026-04-10); default branch `main` (GitHub API, 2026-12-19). [s3]
- Reading-order scoring is in dataset/end2end_dataset.py `get_order_paired` and metrics/cal_metric.py `call_Edit_dist`. [s3]
- The paper releases no model weights; it evaluates third-party systems (Sec. 5, p. 7). [s1]

## Limitations stated by authors
- No limitations section; ignore handling is stated to exclude elements whose output standards differ between models, which "are not within our scope of consideration" (Suppl. Sec. V, p. 14). [s1]
- Inline formulas are not evaluated separately; they are converted to Unicode and scored with the text (Sec. 4.1, p. 5). [s1]
- Formulas "are currently evaluated" with CDM, edit distance and BLEU, and formula/table annotations may keep residual issues after correction (Sec. 3.2.2, p. 4; Sec. 4.3, p. 6). [s1]

## Leads raised
- `leads/inbox/L-000152-1.json`: check_code `code/opendatalab-omnidocbench` (official evaluation toolkit); queued as L-000270 (open, curator note L-000415). [s3]
- No `read_paper` or `chase_refs` lead for this paper: lead L-000011 (read_paper `paper/arxiv-2412.07626`) is already in the queue and covers the full card and remaining tables. [s1]

## Note 2026-12-19 (L-000159, scout): OmniDocBench "Overall"
- This paper (arXiv v2) does not define the 0-100 "Overall" score used by later parsers; its Table 2 has an "OverallEdit" column (lower is better, EN/ZH) instead (Table 2, p. 6). [s1]
- The arXiv record's latest update is 2025-03-25 (v2), before the 2025/09/25 v1.5 toolkit update. [s2] [s3]
- "Overall" = ((1 - text Edit distance) * 100 + table TEDS + formula CDM) / 3 was introduced in the toolkit README with the v1.0 -> v1.5 update of 2025/09/25 ('Updates'); carded as `metric/omnidocbench-overall`. [s3]
