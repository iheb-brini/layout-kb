---
id: paper/arxiv-2506.20326
type: paper
title: "From Codicology to Code: A Comparative Study of Transformer and YOLO-based Detectors for Layout Analysis in Historical Documents"
aliases: ["From Codicology to Code", "YOLO-gen paper"]
blocks: [B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2506.20326v1            # s1
    where: "arXiv record (also https://export.arxiv.org/api/query?id_list=2506.20326, read 2026-11-28): title, one author, v1 published 2025-06-25 (only version on 2026-11-28), categories cs.CV (primary), cs.CL, cs.DB; abstract page licence link 'CC BY-SA 4.0'; PDF 15 pages; affiliation on PDF p. 1"
  - url: https://arxiv.org/abs/2506.20326v1            # s2
    where: "Abstract, p. 1"
  - url: https://arxiv.org/abs/2506.20326v1            # s3
    where: "Sec. 1 Introduction, pp. 1-2"
  - url: https://arxiv.org/abs/2506.20326v1            # s4
    where: "Sec. 3.1.1 e-NDP Dataset, p. 3"
  - url: https://arxiv.org/abs/2506.20326v1            # s5
    where: "Sec. 3.1.2 CATMuS Dataset, pp. 3-4"
  - url: https://arxiv.org/abs/2506.20326v1            # s6
    where: "Sec. 3.1.3 HORAE Dataset, p. 4"
  - url: https://arxiv.org/abs/2506.20326v1            # s7
    where: "Sec. 3.2 Experimental Setups, p. 4; Table 1 and caption, p. 5"
  - url: https://arxiv.org/abs/2506.20326v1            # s8
    where: "Table 2 and caption, p. 5, and the paragraph above it"
  - url: https://arxiv.org/abs/2506.20326v1            # s9
    where: "Sec. 3.3 Models Compared and Table 3, p. 5"
  - url: https://arxiv.org/abs/2506.20326v1            # s10
    where: "Sec. 3.4 Cross-Corpus Training, p. 6; Table 4 and caption, p. 6; Figure 2 and caption, p. 7"
  - url: https://arxiv.org/abs/2506.20326v1            # s11
    where: "Sec. 3.5 Fine-tuning and Evaluation, p. 7"
  - url: https://arxiv.org/abs/2506.20326v1            # s12
    where: "Sec. 4.1 text, p. 7; Table 5, its caption and footnote, p. 8"
  - url: https://arxiv.org/abs/2506.20326v1            # s13
    where: "Tables 6 and 7, p. 8"
  - url: https://arxiv.org/abs/2506.20326v1            # s14
    where: "Sec. 4.2 text, p. 8; Table 8 and caption, p. 9"
  - url: https://arxiv.org/abs/2506.20326v1            # s15
    where: "Tables 9 and 10, p. 9"
  - url: https://arxiv.org/abs/2506.20326v1            # s16
    where: "Sec. 4.3 text, p. 9; Table 11, its caption and footnote, p. 10"
  - url: https://arxiv.org/abs/2506.20326v1            # s17
    where: "Tables 12 and 13, p. 10"
  - url: https://arxiv.org/abs/2506.20326v1            # s18
    where: "Sec. 5 Discussion, pp. 10-12; Figure 3 and caption, p. 12"
  - url: https://arxiv.org/abs/2506.20326v1            # s19
    where: "Sec. 6 Conclusion, pp. 12-13"
  - url: https://arxiv.org/abs/2506.20326v1            # s20
    where: "Sec. 7 Models and Datasets, p. 13"
  - url: https://arxiv.org/abs/2506.20326v1            # s21
    where: "References, pp. 13-15 (entries [2], [4], [5], [6], [12], [15], [29])"
  - url: https://arxiv.org/html/2506.20326v1           # s22
    where: "whole text (HTML, and pdftotext of the PDF) searched 2026-11-28 for: 'pycocotools', 'COCOeval', 'probiou', 'rotated IoU', 'IoU', 'seed', 'batch' (lower case), 'learning rate', 'optimizer', 'validation', 'confidence', 'threshold', 'random', 'stratif', 'leak', 'licen', 'GPU' - 0 occurrences each; 'github.com' 1 occurrence (the HORAE link in Sec. 7); 'AP75' 2 occurrences (text of Sec. 4.1 and 4.2 only); 'epXX' 3 occurrences (Table 11)"
  - url: https://huggingface.co/magistermilitum/YOLO_manuscripts   # s23
    where: "model card README.md at revision 50a1462fd7117f79a0aeabc361ac2c07a4ca2c04: YAML front matter 'license: mit'; sections 'Model Details', 'Evaluation'; file list from https://huggingface.co/api/models/magistermilitum/YOLO_manuscripts/tree/main (best.pt 118,352,806 bytes, args.yaml, yolo-gen.yaml, results.png), read 2026-11-28"
  - url: https://huggingface.co/datasets/magistermilitum/Tridis_layout_manuscripts   # s24
    where: "final URL reached from the paper's link https://huggingface.co/datasets/magistermilitum/YOLO_historical (redirect, HTTP 200, 2026-11-28); dataset card README.md at revision f6563b80e81d6da09e0422a6639583f128258940: YAML front matter 'license: mit', 'dataset_info.splits', 'download_size'"
  - url: https://arxiv.org/abs/2506.20326v1            # s25
    where: "scout arithmetic on the printed values of Tables 1, 2, 4, 6, 7, 9, 10, 12 and 13 (means and sums computed 2026-11-28; not statements of the author)"
links: [method/yolo-gen, dataset/yolo-historical, dataset/e-ndp, dataset/catmus-medieval-segmentation, dataset/horae, method/co-detr, method/grounding-dino, method/yolo11, method/yolo11-obb, method/yolo-world, metric/coco-map, metric/obb-map, metric/map-50, paper/arxiv-2012.00351, paper/arxiv-2211.12860, paper/arxiv-2303.05499, paper/arxiv-2401.17270, code/magistermilitum-yolo-manuscripts]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)
- Single-author preprint (Sergio Torres Aguilar, University of Luxembourg; arXiv v1 of 2025-06-25, 15 pages, paper licence CC BY-SA 4.0) comparing five fine-tuned object detectors for region-level layout detection on three medieval and early-modern corpora. [s1]
- Detectors: Grounding DINO, Co-DETR, YOLOv11x with axis-aligned boxes (AABB), YOLOv11x with oriented boxes (OBB), and YOLO-World. [s3]
- Corpora: e-NDP (Parisian chapter registers, 5 classes), CATMuS (9 region classes after filtering) and HORAE (books of hours, 8 classes), each with the paper's own 90%/10% trainval/test split. [s7]
- Headline numbers (mAP@.50:.95): Co-DETR 0.752 on e-NDP; YOLOv11x-OBB 0.564 on CATMuS and 0.568 on HORAE. [s2]
- It also trains one model, YOLO-gen, on the three corpora merged under a hierarchical multi-label ontology, and releases that model and the merged dataset. [s10] [s20]

## Task(s) addressed
- B7 domain layouts (historical and handwritten pages): region-level layout detection with bounding boxes; the regions are text blocks, marginalia, numbering, initials, decorations and marks. [s3]
- Line-level annotations are excluded from the CATMuS data, so text-line segmentation (B3) is not addressed. [s5]
- Output geometry compared: axis-aligned boxes against oriented boxes; no mask or polygon output is scored ("our evaluation relied on bounding box metrics (Box mAP)"). [s18]
- Text recognition is named only as a downstream consumer of the layout (OCR, HTR, retrieval); it is not evaluated. [s3]

## Method
- This is a comparison study; its own model is `method/yolo-gen` (YOLOv11x-OBB trained on the merged corpus, see "Cross-corpus model" below). [s10]

### Detectors compared (Table 3)
| Name in Table 3 | Architecture | Key components | Pre-training | Box type | Params (M) | Method id | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Grounding DINO | VLM-Transformer | Swin-T + BERT | Obj365/GoldG | AABB | 172 | `method/grounding-dino` | [s9] |
| YOLOv11x | CNN (1-stage) | CNN + C3k2/C2PSA | COCO | AABB | 57 | `method/yolo11` | [s9] |
| YOLOv11x-obb | CNN (1-stage) | YOLO + OBB head | COCO | OBB | 57 | `method/yolo11-obb` | [s9] |
| YOLOv8x-world | VL-YOLO | YOLO + CLIP | Obj365/GoldG | AABB | 110 | `method/yolo-world` | [s9] |
| Co-DETR | DETR variant | CNN + Swin-L | COCO/Obj365 | AABB | 218 | `method/co-detr` | [s9] |

- Model names vary inside the paper: "YOLO-Worldx8x" (Sec. 1), "YOLOv8x-world" (Table 3), "YOLO-World x" (Tables 5, 8, 11) and "YOLO Worldx (v2)" (per-class tables); Co-DETR is headed "Co-DINO (co-DETR)" in the per-class tables. [s3] [s9] [s13]
- The text of Sec. 4.1 writes "YOLOv11l-OBB" and "YOLOv11l-AABB" for the models that every table calls YOLOv11x. [s12]

### Training and evaluation protocol
- Each model was fine-tuned separately on the trainval split of each dataset, in the AABB or the OBB version of that dataset, and evaluated on "the corresponding 'test' split". [s11]
- AABB data are in COCO format; OBB data are in YOLO OBB format, with oriented boxes computed as "minimum area rectangles derived from source polygons". [s7]
- **Checkpoint selection used the test set**: "We report the results from the checkpoint that yielded the best mAP@.5:.95 on the test set." [s11]
- No validation split is described; the word "validation" does not occur in the paper. [s22]
- Frameworks: MMDetection and Ultralytics, "enabling standard hyperarameters"; the paper does not list which model ran in which framework, but the Table 5 footnote reads "AR/R indicates Average Recall (MMDet) or Recall (Ultralytics)", and AR is printed for Grounding DINO and Co-DETR, R for the YOLO models. [s11] [s12]
- All models: "a minimum of 100 epochs", image size 640x640, cosine scheduler. [s11]
- The epoch of the reported checkpoint is printed per row (e.g. Grounding DINO ep22, Co-DETR ep14, YOLOv11x-OBB ep88 on e-NDP); in Table 11 (HORAE) the three specialist YOLO rows read "epXX", and the YOLO-World row carries an asterisk that no footnote explains. [s12] [s16]
- Metrics: "the standard COCO bounding box evaluation protocol using mAP@0.50:0.95 (mAP) and mAP@0.50 (mAP50), calculated overall and per class". [s11]
- Not stated: the scoring implementation (pycocotools or other), how oriented-box predictions are matched to ground truth (the IoU definition for oriented boxes), confidence thresholds, batch size, learning rate, optimizer, seeds, number of runs. [s22]
- Not stated: whether the 90%/10% split is random, whether it is made per page or per manuscript, and whether the AABB and OBB test sets hold the same pages. [s22]
- For CATMuS, raw category names were mapped to descriptive phrases (example: 'DropCapitalZone' to "ornate drop capital letter zone") "for use in VLM training configurations and output metadata, controlled by a script flag"; the other phrases, and those for e-NDP and HORAE, are not listed. [s5]
- Inference times were "estimated on NVIDIA A6000 (Batch Size=1)". [s12]

### Cross-corpus model (YOLO-gen)
- The three corpora are merged under a unified hierarchical ontology with parent, intermediate and subclass levels; each object carries every label on its path (example: a HORAE simple initial is tagged Initial, Initial_Manuscript and Initial_Ms_Simple). [s10]
- Parent classes named in the paper: Text, Paratext, Initials "etc."; Figure 2 draws six parents (Damage, Marks, Numbering, Initial, Decoration, Text), three intermediates (Initial_Printed, Initial_Manuscript, Paratext) and the subclasses with their source corpus. [s10]
- "The best model trained on this dataset" is called YOLO-gen; in the tables it is the row "YOLO-gen 11x-OBB (ep88)". [s10] [s12]
- The vocabulary is said to be "in general inspired on the codicological vocabulary from Muzerelle [15]". [s8]
- Details are in `method/yolo-gen` and `dataset/yolo-historical`. [s10]

## Datasets used
- All three are existing datasets, converted and re-split by the author; sizes below are the paper's, after its own preprocessing. [s7]

| | e-NDP (`dataset/e-ndp`) | CATMuS (`dataset/catmus-medieval-segmentation`) | HORAE (`dataset/horae`) | Source |
| --- | --- | --- | --- | --- |
| Original source | 'e-NDP' (Zenodo) | 'CATMuS' (HF) | 'HORAE' (Github) | [s7] |
| Document types | Administrative registers | Diverse (admin., lit., prints) | Books of hours (devotional) | [s7] |
| Layout type (author's label) | Relatively homogeneous | Moderately diverse | Visually rich and complex | [s7] |
| Annotation source | PAGE XML polygons | COCO format | PAGE XML polygons | [s7] |
| Preprocessing (as printed) | "5 types to Classes" | "Classes from test set" | "Classes with instances" | [s7] |
| Classes used | 5 | 9 | 8 | [s7] |
| Trainval images | 327 | 1525 | 418 | [s7] |
| Test images | 37 | 158 | 45 | [s7] |
| Test instances | 275 | 733 | 558 | [s7] |
| Output formats | COCO AABB, YOLO OBB | COCO AABB, YOLO OBB | COCO AABB, YOLO OBB | [s7] |
| Split | 90% / 10% trainval / test | 90% / 10% trainval / test | 90% / 10% trainval / test | [s7] |

- Train instance counts and per-class train counts are not given for any dataset; Table 2 covers the test sets only. [s8]
- Scout arithmetic: the test share of images is 37/364 = 10.2% (e-NDP), 158/1683 = 9.4% (CATMuS) and 45/463 = 9.7% (HORAE); the three corpora together have 2270 trainval and 240 test images. [s25]

### e-NDP
- Images from 26 medieval registers of the deliberations of the Chapter of Notre-Dame de Paris, 1326-1504, from the Electronic Notre-Dame de Paris project. [s4]
- Five classes, "without overlapping": Page Number, Columnar Name List, Primary Text Region, Marginal Index Notes, Date Line. [s4]
- Original annotations are polygon-based PAGE XML, converted to COCO AABB and YOLO OBB. [s4]
- Test instances per class: Primary Text Region 91, Page Number 57, Date Line 54, Columnar Name List 48, Marginal Index Notes 25 (total 275). [s8]
- Address given by the paper: https://doi.org/10.5281/zenodo.7575693. [s20]

### CATMuS
- Taken from the Hugging Face dataset 'CATMuS/medieval-segmentation'; the paper describes it as annotations from "various medieval manuscripts (administrative, literary, early printed)". [s5]
- Preprocessing: line-level annotations excluded; "Only categories that appeared 1 or more times on the test split were retained", giving 9 region categories. [s5]
- The class list in Sec. 3.1.2 has nine bullets but eight distinct names: DropCapitalZone, GraphicZone, MainZone, MarginTextZone, NumberingZone, QuireMarksZone, RunningTitleZone, StampZone, and RunningTitleZone a second time with a different description. [s5]
- Table 2 and Tables 9-10 give the ninth class as TitlePageZone. [s8] [s15]
- Test instances per class: MainZone 275, MarginTextZone 199, DropCapitalZone 124, NumberingZone 94, RunningTitleZone 18, GraphicZone 10, QuireMarksZone 8, StampZone 4, TitlePageZone 1 (total 733). [s8]
- Not stated: whether "the test split" used for the class filter is the dataset's own test split or the paper's 10% split, and the dataset version. [s22]
- Address given by the paper: https://huggingface.co/datasets/CATMuS/medieval-segmentation. [s20]

### HORAE
- Pages from books of hours, created in the HORAE project (reference [2], Boillet et al., HIP 2019). [s6] [s21]
- Eight classes: Decorated Border, Illustrated Border, Miniature, Decorated Initial, Historiated Initial, Line Filler, Simple Initial, Border Text. [s6]
- Test instances per class: Decorated Initial 282, Line Filler 112, Decorated Border 77, Simple Initial 57, Miniature 15, Illustrated Border 10, Border Text 4, Historiated Initial 1 (total 558). [s8]
- No main-text class is among the eight; the paper says "We focus on 8 distinct layout classes that include decorative and structural elements" and Table 1 says "Classes with instances". [s6] [s7]
- Address given by the paper: https://github.com/oriflamms/HORAE. [s20]

## Reported results
### Detectors x datasets: overall mAP@.50:.95 / mAP@.50
- Test split of each dataset (paper's own 10% split), one fine-tuned model per detector and dataset, values as printed (fraction 0-1); bold marks the highest value of each column, as in the source. [s12] [s14] [s16]

| Detector | Box type scored | e-NDP (5 classes), Table 5 | CATMuS (9 classes), Table 8 | HORAE (8 classes), Table 11 | Source |
| --- | --- | --- | --- | --- | --- |
| Grounding DINO | axis-aligned box | 0.718 / 0.954 | 0.452 / 0.706 | 0.511 / 0.703 | [s12] [s14] [s16] |
| YOLOv11x-AABB | axis-aligned box | 0.633 / 0.893 | 0.425 / 0.631 | 0.458 / 0.665 | [s12] [s14] [s16] |
| YOLOv11x-OBB | oriented box | 0.721 / 0.941 | **0.564** / **0.740** | **0.568** / **0.737** | [s12] [s14] [s16] |
| YOLO-World x | axis-aligned box | 0.576 / 0.880 | 0.425 / 0.682 | 0.415 / 0.655 | [s12] [s14] [s16] |
| Co-DETR | axis-aligned box | **0.752** / **0.979** | 0.492 / 0.737 | 0.523 / 0.735 | [s12] [s14] [s16] |
| YOLO-gen 11x-OBB (one model for all three) | oriented box | 0.673 / 0.892 | 0.560 / 0.735 | 0.505 / 0.650 | [s12] [s14] [s16] |

- Best per dataset: e-NDP Co-DETR 0.752 (axis-aligned box); CATMuS YOLOv11x-OBB 0.564 (oriented box); HORAE YOLOv11x-OBB 0.568 (oriented box). [s12] [s14] [s16]
- No mask or polygon metric is reported anywhere in the paper. [s18]
- Author's conclusions: Transformer-based models "excel on structured layouts"; YOLOv11x-OBB is "superior for visually diverse, single-domain datasets"; oriented boxes are "consistently outperforming axis-aligned methods"; YOLO-gen has "performance nearly on par with domain-specific specialists". [s19]
- YOLOv11x oriented against axis-aligned, mAP@.50:.95 as printed in the tables: 0.721 against 0.633 (e-NDP), 0.564 against 0.425 (CATMuS), 0.568 against 0.458 (HORAE). [s12] [s14] [s16]
- The oriented-box rows and the axis-aligned rows are scored against different ground-truth geometry (YOLO OBB labels against COCO AABB labels), and the paper does not say how IoU is computed for oriented boxes; the two kinds of row are printed in one column under one metric name. [s7] [s11] [s22]
- The same tables also print recall (AR for Grounding DINO and Co-DETR, R for YOLO models), precision (YOLO models only; "N/A" for the other two) and speed. [s12]

### Speed (same tables, NVIDIA A6000, batch size 1)
| Detector | e-NDP | CATMuS | HORAE | Source |
| --- | --- | --- | --- | --- |
| Grounding DINO | ≈102.14 | ≈111.2 | ≈115.0 | [s12] [s14] [s16] |
| YOLOv11x-AABB | ≈7.4 | ≈7.5 | ≈6.9 | [s12] [s14] [s16] |
| YOLOv11x-OBB | ≈11.1 | ≈11.2 | ≈11.5 | [s12] [s14] [s16] |
| YOLO-World x | ≈12.6 | ≈12.6 | ≈12.9 | [s12] [s14] [s16] |
| Co-DETR | ≈140.0 | ≈147.1 | ≈150.0 | [s12] [s14] [s16] |
| YOLO-gen 11x-OBB | ≈14.4 | ≈13.8 | ≈12.8 | [s12] [s14] [s16] |

- The column header prints the unit as "im/ms"; the footnote of Table 11 says "Inference times (ms/im)". [s12] [s16]

### Inconsistencies inside the paper (recorded, not resolved)
- **CATMuS, YOLOv11x-AABB:** Table 8 prints mAP@.50:.95 = 0.425; the text of Sec. 4.2 and of Sec. 5 gives 0.360 for the same model ("0.564 mAP for YOLOv11x-OBB versus 0.360 for YOLOv11x-AABB on CATMuS"). [s14] [s18]
- Scout arithmetic: the mean of the nine per-class values of YOLO 11x-AABB in Table 9 is 0.425, which agrees with Table 8 and not with the text. [s25]
- Table 8 prints the same mAP@.50:.95, 0.425, for YOLOv11x-AABB and for YOLO-World x; the text ranks YOLO-World fourth and YOLOv11x-AABB last. [s14]
- Scout arithmetic, HORAE: the means of the eight per-class values in Table 12 are 0.590 (YOLO 11x-OBB), 0.501 (Co-DETR) and 0.439 (YOLO-World), against 0.568, 0.523 and 0.415 in Table 11; Grounding DINO (0.511), YOLO 11x-AABB (0.458) and YOLO-gen (0.505) agree. [s25]
- Scout arithmetic, HORAE mAP@.50: per-class means of Table 13 are 0.752 (YOLO 11x-OBB), 0.720 (Co-DETR) and 0.619 (YOLO-World), against 0.737, 0.735 and 0.655 in Table 11. [s25]
- Scout arithmetic, CATMuS: the per-class mean for Grounding DINO in Table 9 is 0.446 against 0.452 in Table 8; the other five columns agree to three decimals. [s25]
- Scout arithmetic, e-NDP: all six per-class means of Table 6 agree with Table 5 to three decimals. [s25]
- "AP75" values (0.838 for Co-DETR on e-NDP, 0.451 for Co-DETR on CATMuS) appear in the text only; no table has an AP75 column. [s12] [s14] [s22]
- Scout arithmetic, mAP@.50: the per-class mean for Grounding DINO on CATMuS (Table 10) is 0.684 against 0.706 in Table 8; all six per-class means of Table 7 (e-NDP) agree with Table 5. [s25]
- Bold type in Table 9 does not always mark the row maximum: TitlePageZone has 0.895 (YOLO 11x-OBB) in bold next to 0.900 (Co-DINO), and NumberingZone has two bold values (0.145 and 0.349). [s15]
- Table 4's "Average" row prints precision 0.701; the mean of the eight precision values printed above it is 0.708 (scout arithmetic); the other three averages agree. [s10] [s25]

### Per-class results (not in result rows)
- e-NDP (Tables 6-7): Co-DETR has the highest mAP@.50:.95 in four of five classes; YOLO 11x-OBB is highest for Page Number (0.605 against 0.537). [s13]
- CATMuS (Table 9): lowest values for all models are on RunningTitleZone (0.067 to 0.175) and NumberingZone (0.102 to 0.349). [s15]
- HORAE (Table 12): Border Text ranges from 0.001 (Grounding DINO) to 0.214 (YOLO-gen); Illustrated Border from 0.106 to 0.244. [s17]
- Several classes have very few test instances (TitlePageZone 1, Historiated Initial 1, StampZone 4, Border Text 4), so their per-class AP rests on one to four objects. [s8]

### YOLO-gen on parent classes (Table 4, combined test set)
- mAP@.50:.95 / mAP@.50: Text 0.675 / 0.861; Decoration 0.629 / 0.839; Initial 0.662 / 0.880; Marks 0.665 / 0.821; Numbering 0.422 / 0.776; Paratext 0.461 / 0.674; Initial_Manuscript 0.416 / 0.519; Initial_Printed 0.477 / 0.720; average 0.551 / 0.761. [s10]
- Recall for Initial_Manuscript is 0.225 at precision 0.801. [s10]

### Rows written to results/inbox/L-000022.csv
- Twelve rows: mAP@.50:.95 of four detectors (Grounding DINO, Co-DETR, YOLOv11x-AABB, YOLOv11x-OBB) on each of the three datasets, from Tables 5, 8 and 11; this includes the best result per dataset. [s12] [s14] [s16]
- Not extracted (12-row cap): YOLO-World and YOLO-gen rows, mAP@.50, recall, precision, speed, all per-class values and Table 4. [s12] [s13] [s15] [s17]

## Code and weights
- Paper, Sec. 7: datasets "freely available on open repositories"; it lists the three source datasets, "YOLO-historical: https://huggingface.co/datasets/magistermilitum/YOLO_historical" and "YOLO-gen : https://huggingface.co/magistermilitum/YOLO_manuscripts". [s20]
- YOLO-gen weights: https://huggingface.co/magistermilitum/YOLO_manuscripts , licence `mit` (model card front matter); files best.pt (118,352,806 bytes), args.yaml, yolo-gen.yaml, results.png. [s23]
- Merged dataset: the paper's link redirects to https://huggingface.co/datasets/magistermilitum/Tridis_layout_manuscripts , licence `mit` (dataset card front matter). [s24]
- No code repository is linked: the only github.com address in the paper is the HORAE dataset; no training, conversion or evaluation scripts and no fine-tuned weights of the five specialist detectors are named. [s22] [s20]
- The paper states no licence for code, weights or data. [s22]

## Limitations stated by authors
- "Our experiments used specific model variants; larger backbones or more exhaustive hyperparameter tuning, or different historical corpora might alter the results." [s18]
- Severe class imbalance in all corpora, with long-tail classes of very few instances (examples given: TitlePageZone, Historiated Initial); this "can lead to poor performance on rare categories". [s18]
- Evaluation used box metrics only; segmentation quality (mask mAP) and instance segmentation models such as Mask R-CNN or Florence-2 were not compared. [s18]
- On the vision-language detectors (Grounding DINO, YOLO-World): "their fine-tuning performance was moderate", with "weaker performance in this closed-set benchmark"; their open-vocabulary use is discussed but not tested. [s18]
- YOLO-gen "may not achieve the absolute highest mAP on every specific subclass". [s18]
- Scout note, not an author statement: the reported checkpoints were chosen on the test set, and no repeated runs, seeds or variance are reported. [s11] [s22]

## Leads raised
- `leads/inbox/L-000022-1.json`: `download_dataset` `dataset/yolo-historical` (merged corpus released with this paper). [s24]
- `leads/inbox/L-000022-2.json`: `check_code` `code/magistermilitum-yolo-manuscripts` (YOLO-gen weights and configs on the Hugging Face Hub). [s23]
- `leads/inbox/L-000022-3.json`: `read_paper` `paper/arxiv-2012.00351` (HORAE: an annotated dataset of books of hours; reference [2]). [s21]
- `leads/inbox/L-000022-4.json`: `download_dataset` `dataset/catmus-medieval-segmentation`. [s20]
- `leads/inbox/L-000022-5.json`: `download_dataset` `dataset/e-ndp`. [s20]
- `leads/inbox/L-000022-6.json`: `read_paper` `paper/arxiv-2211.12860` (Co-DETR; reference [29]). [s21]
- `leads/inbox/L-000022-7.json`: `read_paper` `paper/arxiv-2303.05499` (Grounding DINO; reference [12]). [s21]
- `leads/inbox/L-000022-8.json`: `read_paper` `paper/arxiv-2401.17270` (YOLO-World; reference [4]). [s21]
