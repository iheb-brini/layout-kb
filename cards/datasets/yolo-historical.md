---
id: dataset/yolo-historical
type: dataset
title: "YOLO-historical (unified e-NDP + CATMuS + HORAE layout dataset; Hugging Face: Tridis_layout_manuscripts)"
aliases: ["YOLO-historical", "YOLO_historical", "Tridis_layout_manuscripts", "A Unified Dataset for Codicological Document Layout Analysis", "magistermilitum/YOLO_historical", "magistermilitum/Tridis_layout_manuscripts"]
blocks: [B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2506.20326v1            # s1
    where: "Sec. 3.4, p. 6; Figure 2 and caption, p. 7; Sec. 7 Models and Datasets, p. 13"
  - url: https://arxiv.org/abs/2506.20326v1            # s2
    where: "Sec. 3.1.1-3.1.3, pp. 3-4; Sec. 3.2, p. 4; Table 1, p. 5; Table 2, p. 5"
  - url: https://arxiv.org/abs/2506.20326v1            # s3
    where: "Table 4 and caption, p. 6"
  - url: https://huggingface.co/datasets/magistermilitum/Tridis_layout_manuscripts   # s4
    where: "final URL reached from the paper's link https://huggingface.co/datasets/magistermilitum/YOLO_historical (redirect, HTTP 200, 2026-11-28); dataset card README.md at revision f6563b80e81d6da09e0422a6639583f128258940: YAML front matter (license, configs, dataset_info.features, dataset_info.splits, download_size, dataset_size, language)"
  - url: https://huggingface.co/datasets/magistermilitum/Tridis_layout_manuscripts   # s5
    where: "dataset card README.md at the same revision, body: sections 'Dataset Description', 'Training Data', 'Dataset Structure', 'Label Format', 'Class Ontology' (table of 28 classes)"
  - url: https://huggingface.co/api/datasets/magistermilitum/Tridis_layout_manuscripts   # s6
    where: "JSON record read 2026-11-28 (requested as .../magistermilitum/YOLO_historical; field id = 'magistermilitum/Tridis_layout_manuscripts'): gated false, private false, createdAt 2025-06-25, lastModified 2026-04-09, tags 'license:mit', 'doi:10.57967/hf/8026', 'format:parquet'; file list .../tree/main?recursive=true: 10 train parquet files, 1 validation, 1 test, sizes summing with README.md and .gitattributes to 5,566,363,104 bytes"
  - url: https://zenodo.org/api/records/7575693        # s7
    where: "JSON record read 2026-11-28: metadata.title, metadata.license.id = 'cc-by-4.0', metadata.access_right = 'open', files[0] = e-NDP_dataset.zip (913,791,912 bytes); html page https://zenodo.org/records/7575693"
  - url: https://huggingface.co/api/datasets/CATMuS/medieval-segmentation   # s8
    where: "JSON record read 2026-11-28: tag 'license:cc-by-4.0', gated false, lastModified 2024-07-22; README.md front matter 'license: cc-by-4.0', 'version: 1.5.0'"
  - url: https://github.com/oriflamms/HORAE            # s9
    where: "repository read 2026-11-28: https://raw.githubusercontent.com/oriflamms/HORAE/master/README.md returns HTTP 200; LICENSE, LICENSE.md and LICENSE.txt at the root of branch master (and of 'main') return HTTP 404; the GitHub API licence field could not be read (HTTP 403, rate limit)"
  - url: https://arxiv.org/abs/2506.20326v1            # s10
    where: "scout arithmetic on Table 1, p. 5 (sums of image counts), compared with the split sizes of the dataset card; not a statement of the author"
links: [paper/arxiv-2506.20326, method/yolo-gen, dataset/e-ndp, dataset/catmus-medieval-segmentation, dataset/horae, metric/obb-map, metric/map-50]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- The merged training and test corpus of the YOLO-gen model: pages of e-NDP, CATMuS and HORAE re-labelled with one hierarchical, multi-label ontology and oriented bounding boxes; released with arXiv 2506.20326. [s1] [s5]
- The paper lists it as "YOLO-historical: https://huggingface.co/datasets/magistermilitum/YOLO_historical"; on 2026-11-28 that address redirects to the repository `magistermilitum/Tridis_layout_manuscripts`, whose card is titled "A Unified Dataset for Codicological Document Layout Analysis". [s1] [s4] [s5]
- Each object is annotated with every class on its path in the ontology (example on the card: a marginal note from e-NDP carries Text, Paratext and Paratext_Marginal). [s5]
- The paper names it only in Sec. 7 ("YOLO-historical") and gives no size for the merged corpus; the sizes below are from the dataset card. [s1] [s4]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Historical manuscripts and early prints, "12th to the 17th century": administrative registers (e-NDP), literary manuscripts and printed books (CATMuS), books of hours (HORAE) | [s5] |
| Pages (train/val/test) | 2,156 / 114 / 239 examples (`dataset_info.splits`); validation is "a 5% sample of the original training data" | [s4] [s5] |
| Classes (exact list) | 28 ids. Parents: 0 Text, 1 Decoration, 2 Initial, 3 Marks, 4 Damage, 5 Numbering. Intermediates: 6 Paratext, 7 Initial_Manuscript, 8 Initial_Printed. Subclasses: 9 Text_Main, 10 Deco_Border, 11 Deco_Miniature, 12 Deco_Graphic, 13 Deco_LineFiller, 14 Initial_Ms_Simple, 15 Initial_Ms_Decorated, 16 Initial_Ms_Historiated, 17 Initial_P_DropCapital, 18 Marks_Quire, 19 Marks_Stamp, 20 Marks_Seal, 21 Numbering_Page, 22 Damage_Generic, 23 Damage_ScanArtifact, 24 Paratext_Marginal, 25 Paratext_Header, 26 Paratext_List, 27 Paratext_DateLine | [s5] |
| Source corpus per subclass | e-NDP: Text_Main, Numbering_Page, Paratext_Marginal, Paratext_List, Paratext_DateLine. CATMuS: Text_Main, Deco_Graphic, Initial_P_DropCapital, Marks_Quire, Marks_Stamp, Marks_Seal, Numbering_Page, Damage_Generic, Damage_ScanArtifact, Paratext_Marginal, Paratext_Header. HORAE: Deco_Border, Deco_Miniature, Deco_LineFiller, Initial_Ms_Simple, Initial_Ms_Decorated, Initial_Ms_Historiated, Paratext_Marginal | [s5] |
| Annotation format | Parquet; per page: `image`, `image_path`, `width`, `height`, `objects` (list of `class_ids` (list of int64) and `obb_coords_normalized` (8 float32)), `source_corpus` (endp, catmus, horae, unknown) | [s4] |
| Box geometry | Oriented boxes, four corners normalised to the image; in the paper, oriented boxes are minimum-area rectangles derived from the source polygons | [s5] [s2] |
| Licence | `mit` (dataset card front matter `license: mit` and Hub tag `license:mit`), stated at https://huggingface.co/datasets/magistermilitum/Tridis_layout_manuscripts ; the card links no licence text | [s4] [s6] |
| Licences of the three sources (as stated on their own pages) | e-NDP: `cc-by-4.0` (Zenodo record 7575693). CATMuS/medieval-segmentation: `cc-by-4.0` (Hub tag and card). HORAE: no LICENSE file found at the root of the GitHub repository | [s7] [s8] [s9] |
| Access | direct (not gated, not private) | [s6] |
| Download URL(s) and size | https://huggingface.co/datasets/magistermilitum/Tridis_layout_manuscripts , 12 parquet files; `download_size` 5,566,353,588 bytes (5.57 GB), `dataset_size` 5,541,865,143 bytes; DOI tag 10.57967/hf/8026 | [s4] [s6] |
| Official metric + eval script | None published. The paper scores YOLO-gen on "the combined test set" with mAP@.50:.95, mAP@.50, precision and recall per parent class (Table 4) | [s3] |

## Known issues (label noise, overlaps, leakage)
- Test size: the dataset card gives 239 test examples; the three test sets of the paper's Table 1 sum to 37 + 158 + 45 = 240 images, and its trainval sets to 327 + 1525 + 418 = 2270, which equals the card's train + validation (2,156 + 114); the one-image difference in the test split is not explained (scout arithmetic). [s10] [s4]
- The card body describes `images` and `labels` subfolders with YOLO OBB `.txt` files, one line per label; the repository holds parquet files with the `objects` field instead. [s5] [s6]
- Multi-label by design: each object carries the labels of its whole path (two or three in the card's class table; `class_ids` is a list per object, and in the YOLO text format the card describes there is one line per label), so the same box counts under a parent, sometimes an intermediate, and a subclass. [s5] [s4]
- The paper has no table that maps the original classes of the three corpora to the subclasses one by one; Figure 2 and the card's class table give only the source corpus of each subclass. [s1] [s5]
- HORAE's two border classes in the paper's benchmark (Decorated Border, Illustrated Border) face a single `Deco_Border` subclass here. [s2] [s5]
- The class list includes CATMuS-derived subclasses (Marks_Seal, Damage_Generic, Damage_ScanArtifact) that are not among the nine CATMuS classes of the paper's specialist benchmark. [s5] [s2]
- `source_corpus` has a fourth value, `unknown`; how many pages carry it is not stated. [s4]
- Class imbalance: the paper reports long-tail classes with one to four test instances in the source test sets (e.g. TitlePageZone 1, Historiated Initial 1, StampZone 4, Border Text 4). [s2]
- Split construction (random or by manuscript) is not stated, so pages of one manuscript may sit in both train and test. [s2]
- Licence: the merged release is tagged MIT while two sources are CC BY 4.0 and the third shows no licence file; whether the MIT tag covers the page images is not stated on the card. [s4] [s7] [s8] [s9]
- The repository was renamed after the paper (paper: `YOLO_historical`; Hub id on 2026-11-28: `Tridis_layout_manuscripts`, last modified 2026-04-09); the paper describes no versions. [s1] [s6]

## Local copy (dataset agent fills)
- No local copy; nothing was downloaded for lead L-000022. A `download_dataset` proposal is in `leads/inbox/L-000022-1.json`. [s6]
