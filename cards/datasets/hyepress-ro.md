---
id: dataset/hyepress-ro
type: dataset
title: "HYEpress-RO (historical Armenian newspapers, layout and reading order)"
aliases: ["HYEpress-RO", "Armenian newspaper reading order dataset"]
blocks: [B4, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2607.00596v1
    where: "s1: PDF v1, 15 pages; section, table, figure and page given on each line (abstract page: https://arxiv.org/abs/2607.00596v1)"
  - url: https://github.com/CVidalG/HYEpress-RO
    where: "s2: repository page, README.md and directory listings of images/, labels/, labels/blocs, labels/separators, labels/zones at commit 06ca5d7 (2026-06-30); read 2026-11-28; only README.md was opened, no image or label file"
links:
  - paper/arxiv-2607.00596
  - method/sd-generative-llm
  - metric/kendall-tau-distance
  - metric/spearman-footrule
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- 66 scanned pages of Armenian newspapers dated 1913-2009, annotated for layout regions, semantic blocks and separators, introduced in `paper/arxiv-2607.00596` for reading-order experiments (Sec. 3, p. 3-4). [s1]
- The paper gives the dataset no name; "HYEpress-RO" is the name of the repository the paper points to (Acknowledgements, disclosure, data, p. 14). [s1]
- The repository README describes it as "Data associated to ICPR 2026 paper" with that paper's title, followed by "[TBA]". [s2]
- Used for two tasks: reading order within one page (Task 1) and across pages of one issue (Task 2) (Sec. 4, p. 4; Fig. 1, p. 3). [s1]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Scanned Armenian newspaper pages, 1913-2009, mostly from the French diaspora; primarily Western Armenian, a few Eastern Armenian and some bilingual Western Armenian / French issues; 2 to 6 columns; scan quality good to poor (Sec. 3, p. 3) | [s1] |
| Pages (train/val/test) | 66 pages from 35 newspaper issues; stratified 80/10/10 train/val/test by newspaper title; page counts per split not printed (Sec. 3, p. 3-4) | [s1] |
| Extra test set | 20 out-of-domain images from unseen newspaper titles, used for the OCR and layout-detection tables (Sec. 3 "Dataset splits", p. 4) | [s1] |
| Classes (exact list) | 11 classes with instance counts: Advertisement 38, HorizontalSeparator 93, VerticalSeparator 91, Marginalia 34, Metadata 87, PageNumber 38, Paragraph 2380, RunningTitle 50, SemanticBlock 421, Signature 120, Title 601 (Table 1, p. 4) | [s1] |
| Annotation levels | Three: (i) semantic text regions, (ii) semantic areas used for the reading-order experiments, (iii) structural separators (Sec. 3, p. 3) | [s1] |
| Annotation format | Paper: "PageXML and YOLO bounding-box formats", annotated with the Calfa Vision tool (Sec. 3, p. 3) | [s1] |
| Annotation format, as listed in the repository | `labels/zones` 66 `.txt` files, `labels/blocs` 69 `.txt` files, `labels/separators` 24 `.txt` files, one `classes.json` in each folder; no `.xml` file listed | [s2] |
| Images, as listed in the repository | `images/` holds 66 `.jpg` files | [s2] |
| Licence | Not stated in the paper (full text, p. 1-15) | [s1] |
| Licence, repository | No LICENSE file in the root listing, no licence shown on the repository page, none in the README | [s2] |
| Access | direct (public GitHub repository, no form or login); licence missing, so rule 7.5 applies before any download | [s2] |
| Download URL(s) and size | https://github.com/CVidalG/HYEpress-RO, branch `main`, head commit 06ca5d7 (2026-06-30); size not stated on the page and not measured | [s2] |
| Official metric + eval script | Kendall's tau distance, tau = 2K / (n(n-1)), and Spearman's footrule, F = sum of abs(pi(i) - sigma(i)) / floor(n^2/2), both in [0, 1], lower is better (Eq. 1, p. 10); no evaluation script listed in the repository | [s1] [s2] |

Further facts from the paper: [s1]
- Image sources: scans from four digital archives, ARAR (Fundamental Scientific Library of Armenia), the National Library of Armenia, ARAM and BULAC; the paper refers to the Git repository for per-page details (Sec. 3 and footnote 6, p. 2-3). [s1]
- Selection: for each issue two pages were selected, "typically the front or last page plus one interior page" with content continued from the front page (Sec. 3, p. 3-4). [s1]
- Class notes: Paragraph is a text block starting with indentation, tables are not present; Title gets a new box at each change of font or font size; SemanticBlock is a grouped content zone such as an article spanning several regions (Table 1, p. 4). [s1]
- Page images are typically larger than 3000 x 5000 px (Sec. 3 "Synthetic data", p. 4). [s1]
- A synthetic extension to 500 images (image-to-image translation from semantic masks, no textual content, plus Albumentations degradations) is used for detector training (Sec. 3 "Synthetic data", p. 4). [s1]
- An OCR model was trained on "the dataset of this paper" with a training set of about 15,000 lines (Sec. 4.1 and Fig. 2, p. 6). [s1]
- Sample pages with the three annotation levels are shown for 1949, 2001 and 1937 pages with 3, 4 and 5 columns (Table 2, p. 5). [s1]

## Known issues (label noise, overlaps, leakage)
- No licence: neither the paper nor the repository states one, and the page images come from third-party digital libraries whose terms the paper does not give (Sec. 3, p. 2-3). [s1] [s2]
- The README is a placeholder ("[TBA]"): no description of the folders, the label format, the class ids, the splits or the reading-order ground truth. [s2]
- Format mismatch: the paper names PageXML and YOLO formats (Sec. 3, p. 3); the repository listing shows no PageXML file. [s1] [s2]
- Where the ground-truth reading order is stored is not stated in the paper or the README; the label files were not opened by this lead. [s1] [s2]
- The train/val/test assignment is not listed in the repository (no split file in the listings) and not printed in the paper (Sec. 3, p. 4). [s1] [s2]
- File-count mismatches in the listing: `labels/blocs` has 69 `.txt` files for 66 images, three of them (`ACAM_b56-57-0`, `ACAM_b56-57-3`, `ACAM_b56-57-7`) with no image of the same name; `labels/separators` has 24 `.txt` files, so 42 images have no separator file. [s2]
- Stray files: `.DS_Store` in `labels/` and `labels/blocs`. [s2]
- Not in the listing: the 20 out-of-domain test images, the 500 synthetic images and any line transcriptions; `images/` holds the 66 pages only. [s2]
- Size of the test split: 10% of 66 pages, count not printed; the authors note that some test pages contain very few detected blocks (n of 5 or less) (Sec. 3, p. 4; Sec. 5.3 "MLP anomaly", p. 13). [s1]
- Page count against issue count: "35 distinct newspaper issues" with "two pages" selected per issue, and 66 pages in total (Sec. 3, p. 3). [s1]
- Class imbalance: Paragraph 2380 instances against Marginalia 34, Advertisement 38, PageNumber 38 (Table 1, p. 4). [s1]
- Evaluation caveat stated by the authors: a single fully ordered ground truth penalises valid permutations of independent articles (Sec. 5.1, p. 11). [s1]
- Class name spelling differs inside the paper: "Metadata" in Table 1, "MetaData" in Table 4 (Table 1, p. 4; Table 4, p. 7). [s1]

## Local copy (dataset agent fills)
- Not downloaded: no licence is shown, which needs the owner's decision under rule 7.5; `download_dataset` proposed in `leads/inbox/L-000024-1.json`. [s2]
