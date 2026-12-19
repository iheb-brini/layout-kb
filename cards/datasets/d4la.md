---
id: dataset/d4la
type: dataset
title: D4LA
aliases: ["D4LA", "D4LA dataset", "Diverse and Detailed Dataset for Document Layout Analysis"]
blocks: [B1, B2]
status: verified
scope: in
sources:
  - url: https://www.modelscope.cn/api/v1/datasets/iic/D4LA
    where: "s1. ModelScope dataset API, read 2026-12-17: field License 'Apache License 2.0'; ReadmeContent (folder layout, citation); StorageSize 1,387,984,290. The old address damo/D4LA returns 'dataset not found'."
  - url: https://www.modelscope.cn/api/v1/datasets/iic/D4LA/repo/tree?Revision=master&Root=/&Recursive=True
    where: "s2. ModelScope file tree, read 2026-12-17: D4LA.zip 1,387,469,346 bytes, sha256 f777dd440a46c737ea270f3aae2114dadf23423b6098e8e245f3cc0d78dd3d01, revision 2ed9e8057e12e3840a1340b7c5efb2c62c80f0ad (commit 'update dataset & readme', 2023-09-19)."
  - url: https://arxiv.org/abs/2308.14978v1
    where: "s3. Da et al., 'Vision Grid Transformer for Document Layout Analysis', ICCV 2023. Table 2 p. 2 (12 types, 27 categories, Manual, 8,868 / 2,224); Sec. 4 p. 5 (images from RVL-CDIP, OCR from IIT-CDIP, the 27 category names); Tables 3-4 p. 6 (per type and per category counts; train total 117,322 and validation total 29,524 instances). Read 2026-12-17."
  - url: https://github.com/AlibabaResearch/AdvancedLiterateMachinery/blob/5066d48b8ac7604819c0fe5d0453d19fe55b87d8/DocumentUnderstanding/VGT/README.md
    where: "s4. VGT README at commit 5066d48 (2024-03-12): D4LA section, lines 97-114 (download link to ModelScope, folder layout); repository licence Apache-2.0 (GitHub API). Read 2026-12-17."
links: [paper/arxiv-2308.14978, method/doclayout-yolo, method/mineru2-5, metric/pageiou]
created_by: dataset-agent
updated: 2026-12-19
dead_reason: null
---

## What it is

- Manually annotated layout dataset of 11,092 scanned document pages (8,868 + 2,224), 12 document types, 27 layout categories (Table 2, p. 2) [s3]
- Pages come from RVL-CDIP (12 of its 16 classes, about 1,000 pages each); noisy, handwritten, artistic and near-textless pages were filtered out; OCR comes from IIT-CDIP (Sec. 4, p. 5) [s3]
- Splits: train 8,868, test 2,224. The paper calls the second split "Validation" (Tables 2-4); the release calls it `test` (`json/test.json`, `test_images/`) [s3] [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Source | ModelScope `iic/D4LA` (moved from `damo/D4LA`), file `D4LA.zip` | [s1] [s2] |
| Revision | `2ed9e8057e12e3840a1340b7c5efb2c62c80f0ad` | [s2] |
| Size | D4LA.zip 1,387,469,346 bytes, sha256 `f777dd44…3dd01` | [s2] |
| Licence | Apache License 2.0 (ModelScope licence field). The page images come from RVL-CDIP and the OCR from IIT-CDIP (Sec. 4, p. 5); neither the release nor the paper says anything more about the rights in those images | [s1] [s3] |
| Format | Folders `train_images/`, `test_images/`, `VGT_D4LA_grid_pkl/` (VGT grid pickles) and `json/train.json`, `json/test.json` (the folder sketch names images `1.jpg`, an example only). The dataset agent's unpacked copy also has `json/map_info.json` and PNG images (see Local copy) | [s1] [s4] |
| Classes | DocTitle, ListText, LetterHead, Question, RegionList, TableName, FigureName, Footer, Number, ParaTitle, RegionTitle, LetterDear, OtherText, Abstract, Table, Equation, PageHeader, Catalog, ParaText, Date, LetterSign, RegionKV, Author, Figure, Reference, PageFooter, PageNumber (27). COCO ids: see Local copy | [s3] |
| Document types (train / test) | Budget 845/212, Email 780/195, Form 650/163, Invoice 574/144, Letter 793/199, Memo 817/205, News article 682/171, Presentation 721/181, Resume 854/214, Scientific publication 760/190, Scientific report 616/155, Specification 776/195 | [s3] Table 3 |
| Instances | Train 117,322 and "Validation" (released as `test`) 29,524, the two totals of Table 4, p. 6; the local count (Local copy) gives the same totals | [s3] |

## Local copy (dataset agent fills)

- Drive `datasets/D4LA/D4LA.zip` (file id `1y6JJAzCk5yf0FiKyYQVYiDoKOdL0Ni_u`) was already there, not uploaded by the dataset agent. Size 1,387,469,346 B, md5 `aeab6932a3b124cc56688129aa0b6505`, sha256 = the ModelScope pin (checked 2026-12-17 on a copy fetched from Drive). [s2]
- Unpacked to `$DATA_ROOT/d4la/raw/D4LA/` (2.8 GB), leaving out the `.ipynb_checkpoints` copies in the zip; local zip deleted.
- Counts (2026-12-17): train 8,868 images / 117,322 boxes; test 2,224 images / 29,524 boxes; 27 classes, all used in both splits; every json image has its file. COCO category ids 1-27 in this order: DocTitle, ParaTitle, ParaText, ListText, RegionTitle, Date, LetterHead, LetterDear, LetterSign, Question, OtherText, RegionKV, RegionList, Abstract, Author, TableName, Table, Figure, FigureName, Equation, Reference, Footer, PageHeader, PageFooter, Number, Catalog, PageNumber (`json/map_info.json`).
- File names start with the document type; `scientific_*` merges the paper's "Scientific publication" and "Scientific report" (train 1,376 = 760 + 616; test 345 = 190 + 155). The other 10 types match Table 3. [s3]
- `VGT_D4LA_grid_pkl/` (11,092 files, 0.35 GB) is VGT's text-grid input; other detectors do not need it.

## Open questions

- Curator L-000209 (2026-12-19), checked against s1-s4: three glosses had no support in the cited sources and were removed. These were "business-document" pages, "tobacco-litigation" scans (the provenance of RVL-CDIP / IIT-CDIP needs its own source), and PNG images plus `json/map_info.json` attributed to s1/s4. The last two come from the dataset agent's local copy and stay under Local copy. All other claim lines hold: ModelScope licence and size fields, file tree, sha256 and revision date 2023-09-19, Table 2 p. 2, Sec. 4 p. 5, Table 3 per-type counts, Table 4 train total 117,322, and VGT README lines 97-114 at 5066d48 (repository licence Apache-2.0).
- Curator L-000457 (2026-12-19): all claim lines re-checked against s1-s4 (ModelScope API and tree re-read; arXiv 2308.14978v1 PDF; VGT README at 5066d48). All hold. The Instances row now cites Table 4's printed validation total 29,524 [s3]. Status set to verified. [s1] [s2] [s3] [s4]
