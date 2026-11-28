---
id: dataset/pp-doclayout-dataset
type: dataset
title: PP-DocLayout training and evaluation dataset (unnamed in the paper, not released)
aliases: ["self-built layout area detection dataset by PaddleOCR", "PP-DocLayout 500-image evaluation set"]
blocks: [B1, B2]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2503.17213
    where: "s1. arXiv v1 (only version), PDF 9 pages, read in full; HTML https://arxiv.org/html/2503.17213 used to check tables. Section, table and page are given on each line."
  - url: https://github.com/PaddlePaddle/PaddleX/blob/release/3.7/docs/module_usage/tutorials/ocr_modules/layout_detection.en.md
    where: "s2. Layout detection module documentation: line 66 (23 categories), line 253 (test dataset). Fetched 2026-11-28."
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayout-L
    where: "s3. Model page README: line 19 (introduction), line 25 (evaluation-set note); file inference.yml lines 27-50 (label_list). Fetched 2026-11-28."
links: [paper/arxiv-2503.17213, method/pp-doclayout, dataset/doclaynet, dataset/publaynet, metric/map-50]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)

- The dataset the PP-DocLayout authors collected and annotated to train and evaluate their models: 30,000 training images and 500 evaluation images with 23 layout classes (Sec. 4.1, p. 4) [s1]
- The paper gives it no name; the slug `pp-doclayout-dataset` was derived by the scout for linking result rows (Sec. 4.1, p. 4) [s1]
- The paper gives no download location or licence for it (Secs. 1-5 and Appendix A, pp. 1-9) [s1]
- Repository documentation calls the evaluation part "a self-built layout area detection dataset by PaddleOCR" and gives no link to it (line 253) [s2]
- The 500-image evaluation part is the only evaluation set the paper describes; Tables 2-4 do not name the set they use (Sec. 4.1, p. 4; Tables 2-4, pp. 5-6) [s1]
- The model page states that its 90.4 mAP(0.5) figure for PP-DocLayout-L was measured on the self-built 500-image set (README lines 21-25) [s3]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Chinese and English academic papers, magazines, newspapers, research reports, exam papers, handwritten notes, contracts, books (Sec. 4.1, p. 4) | [s1] |
| Image origin | "Baidu image search and public datasets, including Doclaynet [6] and PublayNet [15]"; shares and source splits not stated (Sec. 4.1, p. 4) | [s1] |
| Pages (train/val/test) | 30,000 training images / 500 evaluation images / no separate test split described (Sec. 4.1, p. 4). Table 5 calls the evaluation part "validation" (p. 8) | [s1] |
| Instances | Per class in Table 5 (p. 8), reproduced below. Column sums computed by the scout, not printed in the paper: 529,929 training, 9,078 validation | [s1] |
| Classes (exact list) | 23, ids 0-22: paragraph_title, image, text, number, abstract, content, figure_title, formula, table, table_title, reference, doc_title, footnote, header, algorithm, footer, seal, chart_title, chart, formula_number, header_image, footer_image, aside_text (Table 5, p. 8) | [s1] |
| Classes as named in Table 1 | Document Title, Paragraph Title, Text, Page Number, Abstract, Content, Reference, Footnote, Header, Footer, Algorithm, Formula, Formula Number, Image, Image Caption, Table, Table Caption, Chart, Chart Caption, Seal, Header Image, Footer Image, Aside Text (Table 1, p. 4) | [s1] |
| Annotation format | Not stated in the paper (Sec. 4.1, p. 4; Appendix A.1, p. 8) | [s1] |
| Annotation process | Not described; the paper says only that images "are annotated with 23 common layout categories" (Sec. 4.1, p. 4) | [s1] |
| Licence | None stated; the dataset is not offered for download in the paper (Secs. 1-5, Appendix A) | [s1] |
| Access | Not available: no link in the paper, the repository documentation (line 253) or the model page (README line 25) | [s1] [s2] [s3] |
| Download URL(s) and size | None found | [s1] |
| Official metric + eval script | mAP at IoU threshold 0.5 (Sec. 4.3, p. 4; Table 2, p. 5); evaluation script not named in the paper | [s1] |

### Instance counts (Table 5, p. 8)

| Category | ID | Training instances | Validation instances | Source |
| --- | --- | --- | --- | --- |
| paragraph_title | 0 | 42158 | 715 | [s1] |
| image | 1 | 11455 | 230 | [s1] |
| text | 2 | 217257 | 3342 | [s1] |
| number | 3 | 25217 | 430 | [s1] |
| abstract | 4 | 2067 | 15 | [s1] |
| content | 5 | 643 | 7 | [s1] |
| figure_title | 6 | 8136 | 161 | [s1] |
| formula | 7 | 113145 | 1961 | [s1] |
| table | 8 | 6258 | 127 | [s1] |
| table_title | 9 | 5553 | 109 | [s1] |
| reference | 10 | 2217 | 32 | [s1] |
| doc_title | 11 | 4276 | 35 | [s1] |
| footnote | 12 | 3566 | 38 | [s1] |
| header | 13 | 25001 | 430 | [s1] |
| algorithm | 14 | 289 | 10 | [s1] |
| footer | 15 | 11546 | 245 | [s1] |
| seal | 16 | 3144 | 52 | [s1] |
| chart_title | 17 | 11138 | 247 | [s1] |
| chart | 18 | 10849 | 303 | [s1] |
| formula_number | 19 | 15668 | 359 | [s1] |
| header_image | 20 | 6599 | 171 | [s1] |
| footer_image | 21 | 1654 | 27 | [s1] |
| aside_text | 22 | 2093 | 32 | [s1] |

### Class mapping to DocLayout-YOLO stated by the paper (Table 1, p. 4)

| PP-DocLayout class | DocLayout-YOLO class | Source |
| --- | --- | --- |
| Document Title, Paragraph Title | Title | [s1] |
| Text, Abstract, Content, Reference, Algorithm | Plain Text | [s1] |
| Page Number, Footnote, Header, Footer, Header Image, Footer Image, Aside Text | Abandon | [s1] |
| Formula | Isolate Formula | [s1] |
| Formula Number | Formula Number | [s1] |
| Image, Chart, Seal | Figure | [s1] |
| Image Caption, Chart Caption | Figure Caption | [s1] |
| Table | Table | [s1] |
| Table Caption | Table Caption | [s1] |

## Known issues (label noise, overlaps, leakage)

- Not public, so nothing in this card can be checked against the data itself (Sec. 4.1, p. 4) [s1]
- Contains images taken from DocLayNet and PubLayNet; which splits they come from, and whether any sit in the 500-image evaluation part, is not stated (Sec. 4.1, p. 4) [s1]
- Class names differ between Table 1 and Table 5 of the same paper, e.g. "Page Number" vs "number", "Image Caption" vs "figure_title", "Chart Caption" vs "chart_title" (Table 1, p. 4; Table 5, p. 8) [s1]
- The class printed as "Content" / "content" in the paper is described as "table of contents" on the model page and in the repository documentation (README line 19; documentation line 66) [s3] [s2]
- Strong class imbalance in the evaluation part: 7 "content", 10 "algorithm" and 15 "abstract" instances against 3,342 "text" and 1,961 "formula" instances (Table 5, p. 8) [s1]
- Strong class imbalance in the training part: 289 "algorithm" and 643 "content" instances against 217,257 "text" instances (Table 5, p. 8) [s1]
- One "formula" class only; the paper text says inline and block-level formulas are both identified, without separate labels in the class list (Sec. 4.4, p. 5; Table 1, p. 4) [s1]
- The document-type list differs between sources: the paper includes newspapers and handwritten notes (Sec. 4.1, p. 4) [s1]; the documentation's test-set description lists papers, magazines, contracts, books, exam papers and research reports (line 253) [s2]

## Local copy (dataset agent fills)

- None: no public release found on 2026-11-28, so no `download_dataset` lead was proposed (Sec. 4.1, p. 4; documentation line 253) [s1] [s2]
