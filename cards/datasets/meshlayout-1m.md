---
id: dataset/meshlayout-1m
type: dataset
title: MeshLayout-1M
aliases: [MeshLayout]
blocks: [B1, B2]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2610.28171v1
    where: "s1: PDF v1, 35 pages; section, table and page given on each line (abstract page: https://arxiv.org/abs/2610.28171v1)"
  - url: https://github.com/opendatalab/DocLayout-YOLO/tree/release-v2
    where: "s2: README.md and NOTICE on branch release-v2, head commit aa34757 (2026-10-21), and the branch file tree; read 2026-11-28"
  - url: https://huggingface.co/api/datasets?author=juliozhao
    where: "s3: Hugging Face dataset listing for the account that hosts the weights, plus dataset search for MeshLayout, MeshLayout-1M, DocSynth1M, DocSynth-1M; read 2026-11-28"
links:
  - paper/arxiv-2610.28171
  - method/doclayout-yolo
  - dataset/docbank
  - code/opendatalab-doclayout-yolo
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- A synthetic pre-training corpus of 1M document pages with automatically generated box annotations, introduced with the 2026 DocLayout-YOLO paper (Sec. 1, p. 2; Table 1, p. 3). [s1]
- Pages are composed by the Mesh-candidate BestFit algorithm, which places element crops taken from DocBank into free mesh regions of an empty page (Sec. 3, p. 3-4; App. E, p. 27-28). [s1]
- Used only for pre-training (50 epochs, 1600 x 1600); it is not an evaluation benchmark (Table S1, p. 15). [s1]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Synthetic pages; layout diversity given as "Highly Diverse"; examples shown as one/two/multi-column, newspaper, paper, magazine (Table 1, p. 3; Fig. 3, p. 4) | [s1] |
| Pages (train/val/test) | 1M pages in total; split sizes not stated; the "complete MeshLayout-1M training split" holds 14,549,846 annotations (Table 1, p. 3; App. F.3, p. 31) | [s1] |
| Classes (exact list) | 11 element types (Table 1, p. 3); class names shown in Fig. S8 (p. 31): Paragraph, Equation, Reference, Figure, List, Caption, Table, Footer, Abstract, Author, Title; DocBank-based taxonomy with the Date and Section categories excluded (App. E.1, p. 27) | [s1] |
| Annotation format | Axis-aligned bounding box plus semantic label per placed element, produced automatically (Table 1 "Automatic", p. 3; App. E.3, p. 27; App. F.3, p. 31); file format not stated | [s1] |
| Licence | Not stated in the paper; the repository NOTICE says dataset licences "must be reviewed separately" and that no dataset is included in the source tree | [s2] |
| Access | No public release found on 2026-11-28: no dataset link in the release-v2 README, no dataset file in the branch tree, no matching Hugging Face dataset | [s2] [s3] |
| Download URL(s) and size | None found; size on disk not stated (the paper's abstract says data are available at the repository, Abstract, p. 1) | [s1] [s2] |
| Official metric + eval script | None; pre-training set only. Downstream effect is measured by mAP50:95 after fine-tuning (Table 4, p. 7; Table 5, p. 8) | [s1] |

Generation settings stated in the paper (App. E, p. 27-28): [s1]
- Element source: training split of DocBank only; boxes with normalised width or height below 0.01 are removed (App. E.1, p. 27). [s1]
- Scale strata: an element is "large" when both normalised width and height are at least 0.05; each page draws a candidate set of K = 500 elements with large-to-small ratio 0.99 : 0.01 (App. E.2, p. 27). [s1]
- Matching score: element area divided by grid area when the element fits the grid, else 0; generation stops at N = 35 elements or when no pair exceeds 1e-4 (App. E.3, Eq. 13, p. 27). [s1]
- Canvas: width sampled from integers 1200-2000 px, aspect ratio H/W from U(0.7, 1.5), height capped at 3000 px; each placed box is shrunk about its centre by factors from U(0.8, 0.95) (App. E.3, p. 27). [s1]
- Smaller variants "MeshLayout" 300K and 500K are used in the pre-training comparison (Table 5, p. 8), and 100K to 1M in the volume ablation (Fig. S2, p. 21). [s1]

## Known issues (label noise, overlaps, leakage)
- Name mismatch: the release-v2 README calls the pre-training data "DocSynth1M" ("trained on DocSynth1M"), the paper calls it MeshLayout-1M; whether these are the same files is not stated. [s2]
- All visual content comes from DocBank crops, so content, language and appearance diversity are bounded by that source (stated limitation, App. H, p. 35). [s1]
- Labels are inherited from DocBank's weakly supervised annotations; the authors drop the Section category for "substantial fragmentation and label noise" and keep the other categories (App. E.1, p. 27). [s1]
- Leakage: the authors state the element pool is built "rather than extracting elements from any downstream evaluation benchmark" (App. E.1, p. 27); not checked by us. [s1]
- Pre-training on it lowers AP for some downstream classes (Fig. S3, p. 22). [s1]

## Local copy (dataset agent fills)
- Not downloaded; no public source located on 2026-11-28 (see "Access"). [s2] [s3]
