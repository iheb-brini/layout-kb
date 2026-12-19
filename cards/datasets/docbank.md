---
id: dataset/docbank
type: dataset
title: DocBank
aliases: ["DocBank", "DocBank dataset", "DocBank 500K"]
blocks: [B1, B2]
status: verified
scope: in
sources:
  - url: https://huggingface.co/datasets/liminghao1630/DocBank/tree/783cc7351436c27c64e4f2910c667d50d8e53070
    where: "s1. Official HF copy (linked from the GitHub README) at revision 783cc735, read 2026-12-17: card licence apache-2.0, not gated; files DocBank_500K_txt.zip (3,167,771,976 B), MSCOCO_Format_Annotation.zip (208,969,736 B), DocBank_500K_ori_img.zip.001-.010 (50.9 GB of page images), LFS sha256 per file."
  - url: https://github.com/doc-analysis/DocBank/blob/7078c6e62a88898416893761563344ecce0a62aa/README.md
    where: "s2. Official README at commit 7078c6e, read 2026-12-17: News 'We update the license to Apache-2.0' and 'We have uploaded the datasets on HuggingFace'; statistics tables (pages per class per split, 400K/50K/50K); Get Data: '**Please DO NOT re-distribute our data.**', boxes normalised to 0-1000 by the PDF page size. Repository licence Apache-2.0 (GitHub API)."
  - url: https://arxiv.org/abs/2006.01038
    where: "s3. Li et al., 'DocBank: A Benchmark Dataset for Document Layout Analysis', COLING 2020; arXiv v3 PDF (11 Nov 2020) re-read by the curator 2026-12-19 (L-000412): abstract (LaTeX sources on arXiv.com, weak supervision), Sec. 3.1 (PDF and LaTeX source download), Sec. 3.2 (list of the 12 annotated structures), Sec. 3.3 (token annotation with PDFPlumber, RGB colour per token), Sec. 3.5 and Table 1 (500K pages, 12 types)."
  - url: https://huggingface.co/datasets/liminghao1630/DocBank/resolve/783cc7351436c27c64e4f2910c667d50d8e53070/MSCOCO_Format_Annotation.zip
    where: "s4. Zip at revision 783cc735, read by the curator 2026-12-19 (L-000412) through HTTP range requests (central directory plus member 500K_test.json): 4 members 500K_all.json, 500K_test.json, 500K_train.json, 500K_valid.json; 500K_test.json keys info/images/annotations/licenses/categories; 'licenses' = [{name 'Attribution-NonCommercial-NoDerivs License', url https://creativecommons.org/licenses/by-nc-nd/4.0/}]; 'categories' ids 1-13 in the order listed in Facts; 50,000 image records, heights 1000 (49,976), 707 (13), 773 (6), 1 (5); first record 773 x 1000. DocBank_500K_txt.zip at the same revision: 500,001 central-directory entries (the folder DocBank_500K_txt/ plus 500,000 .txt files)."
  - url: https://github.com/doc-analysis/DocBank/blob/7078c6e62a88898416893761563344ecce0a62aa/DocBank_samples/README.md
    where: "s5. Samples README at commit 7078c6e, read 2026-12-19: section 'Annotation Format', table of the 10 fields per line (token, x0, y0, x1, y1, R, G, B, font name, label)."
  - url: runs/20261217-experimenter-b1-dataset-audit
    where: "s6. E-B1-01 audit run in this repository: notes.md lines 9-10 and 19-23, table.md rows 'DocBank' (lines 10, 38, 76-77, 93), metrics.json 'docbank' (test pages, boxes, class_pages, empty_pages 18, degenerate 2,686; train boxes 5,370,685, valid boxes 671,919), log.txt line 45 (leakage)."
links: [paper/arxiv-2006.01038, dataset/publaynet, dataset/doclaynet]
created_by: dataset-agent
updated: 2026-12-19
dead_reason: null
---

## What it is

- 500,000 pages of arXiv papers (2014-2018), labelled **at token level**. Split 400K / 50K / 50K [s2]
- The labels come from the LaTeX sources: structures are re-coloured with the `color` command, the PDF is re-compiled, and each token takes the label of its font colour (weak supervision, not manual) [s3]
- The paper and README say "12 types of semantic units"; the paper's list (Sec. 3.2) includes Paragraph and has no Date, while the README statistics table and the COCO json have 13 labels, Date included [s2] [s3] [s4]
- Two annotation forms:
  - `DocBank_500K_txt`: one file per page (500,000 files), one line per token: `token x0 y0 x1 y1 R G B font label` [s4] [s5]
  - Coordinates are normalised by the PDF page size and scaled to 0-1000 [s2]
  - `MSCOCO_Format_Annotation`: COCO json with region boxes; 13 categories [s4]
  - The paper builds the object-detection boxes by grouping same-label tokens with a breadth-first search under x and y thresholds (Sec. 3.4) [s3]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Source | HF `liminghao1630/DocBank` (official; linked from the GitHub README) | [s1] [s2] |
| Revision | `783cc7351436c27c64e4f2910c667d50d8e53070` | [s1] |
| Licence | Apache-2.0 (README news "We update the license to Apache-2.0"; HF card `apache-2.0`; GitHub repository licence Apache-2.0). **The COCO json's own `licenses` field still says CC BY-NC-ND 4.0, and the README says "Please DO NOT re-distribute our data".** Keep the Drive copy private | [s1] [s2] [s4] |
| Access | direct, HF dataset not gated | [s1] |
| Files used | `MSCOCO_Format_Annotation.zip` 208,969,736 B, sha256 `8666d9a8…7816` (members `500K_{train,valid,test,all}.json`); `DocBank_500K_txt.zip` 3,167,771,976 B, sha256 `984668c0…1318` | [s1] [s4] |
| Page images (not downloaded) | `DocBank_500K_ori_img.zip.001`-`.010`, 50,907,670,187 B in total (nine parts of 5,368,709,120 B and one of 2,589,288,107 B) | [s1] |
| COCO classes | paragraph, reference, equation, list, section, caption, figure, footer, abstract, table, title, author, date (ids 1-13) | [s4] |
| COCO image sizes (test json) | 49,976 of 50,000 image records are 1,000 px high (e.g. 773 × 1000); 5 records have height 1 (see Open questions) | [s4] |
| Test counts (measured 2026-12-17) | 50,000 pages, 673,303 boxes; pages per class equal the README's test row except paragraph (49,761 vs 49,762) | [s2] [s6] |
| Train / valid boxes (measured) | train 400,000 pages / 5,370,685 boxes; valid 50,000 pages / 671,919 boxes | [s6] |

## Known issues (label noise, overlaps, leakage)

- **The splits are by page, not by paper.** 43,994 of the 50,000 test pages (88.0 %) come from papers that also have pages in train; paper = arXiv id + TeX file name in the page's file name (E-B1-01) [s6]
- In the test json, 2,686 boxes have zero width or height, and 18 pages have no box (E-B1-01) [s6]
- 109,201 paragraph boxes lie inside figure boxes: text inside figures is labelled paragraph (E-B1-01) [s6]
- Licence statements disagree: Apache-2.0 (README, HF) vs CC BY-NC-ND 4.0 (COCO json `licenses`) [s2] [s4]

## Local copy (dataset agent fills)

- Scope (owner, 2026-12-17): **annotations without images.** `DocBank_500K_ori_img.zip.*` (50.9 GB) was not downloaded.
- Drive `datasets/DocBank/`: the two zips, unchanged as downloaded. See the table below. The local copy was deleted after the md5 check.
- E-B1-01 audit (test):
  - 2,686 boxes (on 1,386 pages) have zero width or height, mostly paragraph.
  - 18 pages have no box.
  - 109,201 paragraph boxes lie inside figure boxes: text inside figures is labelled paragraph.
  - **The splits are by page, not by paper.** 43,994 of the 50,000 test pages (88 %) come from papers that also have pages in train. Paper = arXiv id + TeX file name in the page's file name.

| File | Bytes | md5 | Drive id |
| --- | --- | --- | --- |
| `DocBank_500K_txt.zip` | 3,167,771,976 | `f1e37183d43709b44b334385684fc343` | `1NZilgBJFnsLZPFqELI6KqCpZqCb5DU1e` |
| `MSCOCO_Format_Annotation.zip` | 208,969,736 | `02b77f1eed22a576bd0eef660823d511` | `1mCW-lNqrrPN11tcFuz-1HvX4SrxJs7B9` |

## Open questions

- The page images are renderings of arXiv papers; the rights of those pages under each paper's arXiv licence are not stated by the DocBank sources (curator L-000412 removed an unsourced line "The pages are arXiv papers under their authors' licences").
- How the txt coordinates (0-1000) map to the COCO image pixels was written by the dataset agent as x·W/1000, y·H/1000; it follows from the README's normalisation only if the images are full-page renderings. Not checked on files (curator L-000412).
- 5 image records of `500K_test.json` have height 1 (curator L-000412, s4). Which records, and whether their boxes are usable, is not checked.
- Curator L-000412 (2026-12-19): set `verified`. The "12 semantic units plus paragraph" wording was wrong (the paper's 12 include Paragraph; Date is the 13th label) and is fixed; "local check" tags were replaced by s4-s6.
