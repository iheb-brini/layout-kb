---
id: dataset/publaynet
type: dataset
title: PubLayNet
aliases: ["PubLayNet", "PubLayNet dataset"]
blocks: [B1, B2]
status: found
scope: in
sources:
  - url: https://huggingface.co/datasets/creative-graphic-design/PubLayNet/tree/4bfc1ae32abdad8953c0b81e5cdf236f1745de50
    where: "s1. HF community copy at revision 4bfc1ae3, read 2026-12-17: card licence cdla-permissive-1.0, not gated; dataset_info splits train 335,703 / validation 11,245 / test 11,405; files data/{train,validation,test}-*.parquet with LFS sha256 (validation: 8 files, 3,440,885,401 B); parquet schema image_id, file_name, width, height, image, annotations{annotation_id, area, bbox, category{category_id, name (ClassLabel text/title/list/table/figure), supercategory}, category_id, image_id, iscrowd, segmentation (PNG mask)}."
  - url: https://github.com/ibm-aur-nlp/PubLayNet/blob/a9a8113e2336612e33eb4e49113e03137dd817af/LICENSE.md
    where: "s2. Official repository LICENSE.md at commit a9a8113, read 2026-12-17: 'The annotations in this dataset belong to IBM and are licensed under a Community Data License Agreement – Permissive – Version 1.0 License'; 'IBM does not own the copyright of the images. Use of the images must abide by the PMC Open Access Subset Terms of Use.' The IBM download links in the README no longer work (owner, 2026-12-17)."
  - url: https://arxiv.org/abs/1908.07836v1
    where: "s3. Zhong, Tang, Jimeno Yepes, 'PubLayNet: largest dataset ever for document layout analysis', ICDAR 2019. Table I p. 2 (what each of the 5 categories contains; footnotes a-d on inline titles, figure/table labels, nested lists, sub-figures). Read 2026-12-17."
links: [paper/arxiv-1908.07836, dataset/doclaynet, dataset/docbank]
created_by: dataset-agent
updated: 2026-12-17
dead_reason: null
---

## What it is

- Pages of PubMed Central Open Access articles, with layout boxes made automatically by matching the article XML to the PDF. There are 5 classes: text, title, list, table and figure [s3]
- What the classes cover (Table I, p. 2) [s3]:
  - **text:** author, affiliation, paper information, copyright, abstract, paragraphs, footnotes, figure and table captions, table footnotes.
  - **title:** the article title, standalone section titles, standalone figure/table labels.
  - **list:** a whole list; nested lists are one object.
  - **table:** the table body.
  - **figure:** the figure body; a panel of sub-figures is one object.
  - Page headers, page footers and formulas are not labelled.
- Splits: train 335,703, validation 11,245, test 11,405 pages [s1]. IBM's own downloads are gone; the community HF copy [s1] is the source used here.

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Source | HF `creative-graphic-design/PubLayNet` (community copy; IBM tarballs dead) | [s1] [s2] |
| Revision | `4bfc1ae32abdad8953c0b81e5cdf236f1745de50` | [s1] |
| Licence | Annotations CDLA-Permissive-1.0 (IBM). Images: PMC Open Access Subset terms of use (per-article licences) | [s2] |
| Format | Parquet with the page JPEG bytes and COCO-like annotations; category = ClassLabel index (text 0, title 1, list 2, table 3, figure 4; `category_id` = index + 1); `bbox` COCO xywh in page pixels; segmentation stored as a PNG mask, not polygons | [s1], local check |
| Validation files | `data/validation-0000{0..7}-of-00008.parquet`, 3,440,885,401 B in total. sha256 = HF LFS pins (in `experiments/E-B1-01/setup.sh`) | [s1] |
| Validation counts (measured 2026-12-17) | 11,245 pages, 120,761 boxes: text 88,625, title 18,801, list 4,239, table 4,769, figure 4,327; no empty pages; 10.7 boxes per page | local check (E-B1-01) |

## Local copy (dataset agent fills)

- Scope (owner, 2026-12-17): **validation split only.** Train and test were not downloaded.
- Drive `datasets/PubLayNet/`: the 8 validation parquet files, unchanged as downloaded. Sizes, md5 and file ids are in `$DATA_ROOT/_archives/UPLOAD.tsv` and in the table below. The local copy was deleted after the md5 check.
- E-B1-01 audit (validation), from `runs/20261217-experimenter-b1-dataset-audit/table.md`:
  - 26 boxes have zero or sub-pixel height: 22 tables and 4 figures, e.g. `PMC3345239_00003.jpg`, a table box 498 px wide and 0 px high.
  - No duplicates; no out-of-page boxes.
  - 30 different-class pairs where one box lies inside the other, mostly table/text.

| File | Bytes | md5 | Drive id |
| --- | --- | --- | --- |
| `validation-00000-of-00008.parquet` | 435,229,937 | `346ce680deb6e9e45ad43aaf21d310d1` | `1GAmGvp7D6oiVYbEJp7ElmdPj7ql3F5mQ` |
| `validation-00001-of-00008.parquet` | 443,496,662 | `cfc7661d5e33c962fa142fc44cc63656` | `1wiLuF9dSUsbX4RSP-aBpD5PaJsxrR9U_` |
| `validation-00002-of-00008.parquet` | 428,700,400 | `632db89a267f18569dc9449d78cf47d5` | `1uaLLq6fRMnR-XRE_Au_yFfZGEsUAKQzt` |
| `validation-00003-of-00008.parquet` | 435,942,668 | `fb96f51b064deb230b5c6cfbde4feeb2` | `1gXLJ6PfiljRJ3Br4xkLKgg7CoOItyq6b` |
| `validation-00004-of-00008.parquet` | 423,486,779 | `787bc08b99cec40e13905da4b9a44375` | `1SPfaYDvkgXLWUPEBq42rm_atQwQEdRzZ` |
| `validation-00005-of-00008.parquet` | 450,454,842 | `c80ee34a6fdbddb9c6cc3d93534a5e71` | `1XRQzDLHNq__H-AQ1BB-J4FXoYJE8yqY9` |
| `validation-00006-of-00008.parquet` | 414,431,535 | `ea43663f84f232dbc08f52a1344ac195` | `1iVY69NueWCt24KxkFlKq-IKod1PXYXYC` |
| `validation-00007-of-00008.parquet` | 409,142,578 | `ed580bfb494fc40d3822ea135b82fc79` | `1anaBhPid7Yvl__LS0pdU0Pm6h0Y2KCcN` |
