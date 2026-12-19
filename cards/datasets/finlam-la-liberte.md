---
id: dataset/finlam-la-liberte
type: dataset
title: Finlam La Liberté Newspaper Dataset
aliases: ["Finlam La Liberté", "Newspaper Finlam La Liberté", "Teklia/Newspapers-finlam-La-Liberte"]
blocks: [B7, B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2607.15082v1
    where: "s1: PDF v1, 17 pages; section, table, figure and page given on each line (abstract page: https://arxiv.org/abs/2607.15082v1)"
  - url: https://huggingface.co/datasets/Teklia/Newspapers-finlam-La-Liberte
    where: "s2: dataset card README.md on main (repository sha c3d69ca): YAML front matter and sections 'Dataset Summary', 'Split', 'Languages', 'Data Fields'; read 2026-11-28"
  - url: https://huggingface.co/api/datasets/Teklia/Newspapers-finlam-La-Liberte
    where: "s3: Hub API record (private, gated, createdAt, lastModified, usedStorage, siblings) and api/datasets/Teklia/Newspapers-finlam-La-Liberte/tree/main?recursive=true (file sizes); read 2026-11-28"
  - url: https://gitlab.teklia.com/adr/newspaper/evaluation
    where: "s4: GitLab API project record api/v4/projects/386 (license), README.md, configs/finlam.yaml and docs/modules/ROOT/pages/usage/index.adoc at commit 3016ea1 (2026-07-06); read 2026-11-28"
links:
  - paper/arxiv-2607.15082
  - method/tiramisu
  - method/finlam-bottom-up-pipeline
  - metric/article-separation-f1
  - metric/count-jaccard-index
  - metric/reading-order-bleu
  - metric/map-50
  - metric/coco-map
  - code/teklia-newspaper-evaluation
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- 1,500 complete issues of La Liberté, a French-language newspaper, one page image per page, annotated with zones (box, class, OCR text), reading order, and article and section membership (Sec. 6, p. 11-12). [s1]
- Historical printed press: the paper says it addresses the challenges "found in 19th- and 20th-century newspapers" and shows an issue dated February 11, 1927 (Sec. 6 and Fig. 4, p. 11); the dataset card gives the range "from 1925 to 1928" ("Dataset Summary"). [s1] [s2]
- Described in the paper as "open-access" and "curated by the French National Library", intended for training and evaluating end-to-end models for historical newspaper analysis (Sec. 6, p. 11). [s1]
- Used in `paper/arxiv-2607.15082` to train and compare a bottom-up pipeline and the end-to-end model Tiramisu (Sec. 6.1, p. 12; Tables 1-4, p. 14-16). [s1]
- The Hugging Face repository was created on 2025-02-11 and last modified on 2025-02-12, before the paper (arXiv v1 of 16 Jul 2026) that announces its release (Hub API `createdAt`, `lastModified`; PDF first-page stamp). [s3] [s1]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Digitised printed newspaper pages, one title (La Liberté), French; each issue has 2 to 12 pages; images resized to a height of 2500 pixels (Sec. 6, p. 11). Period: 1925 to 1928 per the dataset card; the paper states no year range | [s1] [s2] |
| Pages (train/val/test) | 7,957 / 446 / 433 pages, i.e. 1,350 / 75 / 75 issues; split at issue level (Sec. 6.1, p. 12); same counts in the card's "Split" table and `dataset_info.splits`. Sum computed by the scout: 8,836 pages, 1,500 issues | [s1] [s2] |
| Classes (exact list), paper | Article level: ARTICLE, ADVERTISEMENT, FREEAD. Title Section: HEADER-TITLE, HEADER-TEXT (Sec. 3, p. 6 adds illustration). Head level: SECTION-TITLE, SECTION-SUBTITLE, SECTION-ILLUSTRATEDTEXT, TITLE, SUBTITLE, ILLUSTRATEDTEXT. Body level: TEXT, ILLUSTRATION, CAPTION, TABLE, AUTHOR, INSIDEHEADING (Sec. 6, p. 12) | [s1] |
| Classes (exact list), released files | `zone_classes` has 16 names: HEADER-TITLE, HEADER-TEXT, SECTION-TITLE, ILLUSTRATION, ADVERTISEMENT, ANNOUNCEMENT, TITLE, TEXT, SUBTITLE, INSIDEHEADING, CAPTION, AUTHOR, TABLE, ILLUSTRATEDTEXT, TABLECONTENT, ASIDE (README front matter) | [s2] |
| Annotation format | Parquet, one row per page, columns `page_arkindex_id`, `page_image`, `page_index`, `zone_orders`, `zone_polygons`, `zone_classes`, `zone_texts`, `zone_article_ids`, `zone_section_ids` (README front matter; "Data Fields" writes the last two as `zone_article_id`, `zone_section_id`). The paper describes zone localisation "via bounding boxes" (Sec. 6, p. 12) | [s2] [s1] |
| Licence | MIT, as declared in the dataset card front matter (`license: mit`), https://huggingface.co/datasets/Teklia/Newspapers-finlam-La-Liberte; the card contains no licence text and no separate statement about the scanned images; the paper says "open-access" and names no licence (Sec. 6, p. 11) | [s2] [s1] |
| Access | direct: public repository, `private: false`, `gated: false` | [s3] |
| Download URL(s) and size | https://huggingface.co/datasets/Teklia/Newspapers-finlam-La-Liberte, folder `data/`: 19 train, 2 val and 1 test parquet files; `download_size` 10,051,632,298 bytes (about 10.05 GB), equal to the Hub API `usedStorage`; `dataset_size` 10,271,468,785 bytes | [s2] [s3] |
| Official metric + eval script | mAP@50 and mAP@50-95 (blocks), AS@0.5 F1 and mIoU (articles), Count Jaccard Index, BLEU (reading order) (Sec. 7.1, p. 13-14); script: `newspaper-eval`, https://gitlab.teklia.com/adr/newspaper/evaluation, MIT License, subcommands `detection`, `segmentation`, `reading_order`, `article`, `jaccard` | [s1] [s4] |

Other facts stated in the sources: [s1] [s2] [s4]
- Source material format at the library: METS (logical structure of the issue) plus one ALTO file per page (boxes of zones and lines, OCR text); the authors convert both into one JSON representation for their models (Sec. 3, p. 5). [s1]
- METS splits each newspaper into a Title Section (top banner of the first page) and a Content Section (sections, articles, blocks) (Sec. 3, p. 5). [s1]
- Annotated per zone: bounding box, OCR-extracted text, class at several levels of granularity, article and section membership (Sec. 6, p. 12). [s1]
- `zone_orders` is "the list of zone indexes in the current page, defining the reading order" ("Data Fields"). [s2]
- Zone granularity: both systems in the paper "were both trained to create a new zone at each indented line" (Sec. 7.2, p. 14). [s1]
- Card metadata: language `fr`, homepage "Finlam" (https://finlam.projets.litislab.fr/), point of contact Teklia, task categories image-to-text, text-classification, image-classification, image-segmentation (README). [s2]
- The evaluation repository ships a class configuration `configs/finlam.yaml` with 16 labels (indices 0-15) and the fields `width: 1920`, `height: 2560`. [s4]

## Known issues (label noise, overlaps, leakage)
- Authors: "the OCR quality doesn't match current state-of-the-art models, and though segmentation and reading order are mostly reliable, specific pages contain errors" (Sec. 6, p. 12). [s1]
- Authors: annotations are "of moderate quality and limited variability" and "noisier and lexically less diverse" than their synthetic pages; "A gold standard dataset is in development" (Sec. 5.4, p. 10; Sec. 6.1, p. 12; Sec. 6, p. 12). [s1]
- Class-list mismatch between sources: the paper has FREEAD, SECTION-SUBTITLE and SECTION-ILLUSTRATEDTEXT, which are absent from the released `zone_classes`; the released list has ANNOUNCEMENT, TABLECONTENT and ASIDE, which are absent from the paper (Sec. 6, p. 12; README front matter). [s1] [s2]
- The evaluation config `configs/finlam.yaml` follows the paper's names (it lists SECTION-SUBTITLE, SECTION-ILLUSTRATEDTEXT, ADVERTISEMENT, FREEAD and no ANNOUNCEMENT, TABLECONTENT or ASIDE), so the released class names and the evaluation config's names differ; neither repository's README documents a mapping between them. [s4] [s2]
- The paper's experiments exclude ADVERTISEMENT and FREEAD blocks from training and evaluation, so reported scores do not cover advertising zones (Sec. 5.4, p. 10). [s1]
- Leakage control stated: splits are defined at issue level "to avoid leakage between adjacent pages of the same day" (Sec. 6.1, p. 12); not checked by us. [s1]
- Single newspaper title and, per the dataset card, four years (1925-1928): layout variety is that of one publication (Sec. 6, p. 11; "Dataset Summary"). [s1] [s2]
- How the annotations were produced (manual, semi-automatic, from library OCR / OLR output) is not stated beyond "curated by the French National Library" and "OCR-extracted text content" (Sec. 6, p. 11-12). [s1]
- How the paper's article-level classes (ARTICLE, ADVERTISEMENT, FREEAD) are encoded in the released columns is not described in the card (README "Data Fields"). [s2]

## Local copy (dataset agent fills)
- Not downloaded by this lead (scout); `download_dataset` proposed in `leads/inbox/L-000023-1.json`. [s3]
