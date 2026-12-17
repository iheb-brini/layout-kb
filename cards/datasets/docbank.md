---
id: dataset/docbank
type: dataset
title: DocBank
aliases: ["DocBank", "DocBank dataset", "DocBank 500K"]
blocks: [B1, B2]
status: found
scope: in
sources:
  - url: https://huggingface.co/datasets/liminghao1630/DocBank/tree/783cc7351436c27c64e4f2910c667d50d8e53070
    where: "s1. Official HF copy (linked from the GitHub README) at revision 783cc735, read 2026-12-17: card licence apache-2.0, not gated; files DocBank_500K_txt.zip (3,167,771,976 B), MSCOCO_Format_Annotation.zip (208,969,736 B), DocBank_500K_ori_img.zip.001-.010 (50.9 GB of page images), LFS sha256 per file."
  - url: https://github.com/doc-analysis/DocBank/blob/7078c6e62a88898416893761563344ecce0a62aa/README.md
    where: "s2. Official README at commit 7078c6e, read 2026-12-17: News 'We update the license to Apache-2.0' and 'We have uploaded the datasets on HuggingFace'; statistics tables (pages per class per split, 400K/50K/50K); Get Data: '**Please DO NOT re-distribute our data.**', boxes normalised to 0-1000 by the PDF page size. Repository licence Apache-2.0 (GitHub API)."
  - url: https://arxiv.org/abs/2006.01038
    where: "s3. Li et al., 'DocBank: A Benchmark Dataset for Document Layout Analysis', COLING 2020. Cited for provenance; not re-read for this card."
links: [paper/arxiv-2006.01038, dataset/publaynet, dataset/doclaynet]
created_by: dataset-agent
updated: 2026-12-17
dead_reason: null
---

## What it is

- 500,000 pages of arXiv papers (2014-2018), labelled **at token level** with 12 semantic units plus paragraph. The labels come from the LaTeX source (weak supervision, not manual). Split 400K / 50K / 50K [s2]
- Two annotation forms:
  - `DocBank_500K_txt`: one file per page, one line per token: `token x0 y0 x1 y1 R G B font label`, coordinates 0-1000.
  - `MSCOCO_Format_Annotation`: COCO json with region boxes built from the tokens, 13 categories.
  [s1] [s2], local check

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Source | HF `liminghao1630/DocBank` (official) | [s1] [s2] |
| Revision | `783cc7351436c27c64e4f2910c667d50d8e53070` | [s1] |
| Licence | Apache-2.0 (README news and HF card). **The COCO json's own `licenses` field still says CC BY-NC-ND 4.0, and the README says 'Please DO NOT re-distribute our data'.** Keep the Drive copy private. The pages are arXiv papers under their authors' licences | [s1] [s2], local check |
| Files used | `MSCOCO_Format_Annotation.zip` 208,969,736 B, sha256 `8666d9a8…7816` (members `500K_{train,valid,test,all}.json`); `DocBank_500K_txt.zip` 3,167,771,976 B, sha256 `984668c0…1318` (500,000 txt files in `DocBank_500K_txt/`) | [s1], local check |
| COCO classes | paragraph, reference, equation, list, section, caption, figure, footer, abstract, table, title, author, date (ids 1-13). Page images in the COCO json are about 1,000 px high (e.g. 773 × 1000); the txt coordinates scale to them as x·W/1000, y·H/1000 | local check |
| Test counts (measured 2026-12-17) | 50,000 pages, 673,303 boxes; pages per class equal the README's test row except paragraph (49,761 vs 49,762). Train 400,000 pages / 5,370,685 boxes; valid 50,000 / 671,919 | [s2], local check (E-B1-01) |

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
