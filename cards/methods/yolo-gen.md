---
id: method/yolo-gen
type: method
title: "YOLO-gen 11x-OBB"
aliases: ["YOLO-gen", "YOLO-gen 11x-OBB", "YOLO_manuscripts", "magistermilitum/YOLO_manuscripts"]
blocks: [B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2506.20326v1            # s1
    where: "Sec. 3.4 Cross-Corpus Training: The YOLO-gen Foundational Model, p. 6; Figure 2 and caption, p. 7"
  - url: https://arxiv.org/abs/2506.20326v1            # s2
    where: "Table 4 and caption, p. 6"
  - url: https://arxiv.org/abs/2506.20326v1            # s3
    where: "Table 3, p. 5 (row YOLOv11x-obb); Sec. 3.2, p. 4; Sec. 3.5, p. 7"
  - url: https://arxiv.org/abs/2506.20326v1            # s4
    where: "Table 5 and footnote, p. 8; Table 8, p. 9; Table 11 and footnote, p. 10 (row 'YOLO-gen 11x-OBB (ep88)')"
  - url: https://arxiv.org/abs/2506.20326v1            # s5
    where: "Tables 6-7, p. 8; Tables 9-10, p. 9; Tables 12-13, p. 10 (column 'YOLO-gen 11x-OBB')"
  - url: https://arxiv.org/abs/2506.20326v1            # s6
    where: "Sec. 5 Discussion, bullet 'The Foundational Model (YOLO-gen)', p. 12; Sec. 6 Conclusion, p. 13; Sec. 7 Models and Datasets, p. 13"
  - url: https://huggingface.co/magistermilitum/YOLO_manuscripts   # s7
    where: "model card README.md at revision 50a1462fd7117f79a0aeabc361ac2c07a4ca2c04: YAML front matter ('license: mit', 'library_name: ultralytics'); sections 'Model Details', 'Intended Uses & Limitations', 'Evaluation', 'How to Use'"
  - url: https://huggingface.co/magistermilitum/YOLO_manuscripts/raw/50a1462fd7117f79a0aeabc361ac2c07a4ca2c04/args.yaml   # s8
    where: "keys task, model, epochs, patience, batch, imgsz, device, pretrained, optimizer, seed, cos_lr, lr0, lrf, degrees, shear, perspective, mosaic, fliplr, erasing, split, iou, max_det"
  - url: https://huggingface.co/magistermilitum/YOLO_manuscripts/raw/50a1462fd7117f79a0aeabc361ac2c07a4ca2c04/yolo-gen.yaml   # s9
    where: "key 'names' (ids 0-27)"
  - url: https://huggingface.co/api/models/magistermilitum/YOLO_manuscripts/tree/main?recursive=true   # s10
    where: "JSON file list read 2026-11-28: best.pt 118,352,806 bytes, results.png, args.yaml, yolo-gen.yaml, README.md; record https://huggingface.co/api/models/magistermilitum/YOLO_manuscripts: gated false, lastModified 2025-06-30, tags 'license:mit', 'arxiv:2506.20326'"
  - url: https://arxiv.org/html/2506.20326v1           # s11
    where: "whole text searched 2026-11-28: no table or sentence maps the source classes of e-NDP, CATMuS and HORAE to the subclasses of the unified ontology one by one, and none says how YOLO-gen predictions were converted to the original class lists for Tables 5-13; 'IoU', 'batch' (lower case), 'learning rate', 'seed' occur 0 times"
links: [paper/arxiv-2506.20326, dataset/yolo-historical, dataset/e-ndp, dataset/catmus-medieval-segmentation, dataset/horae, method/yolo11-obb, metric/obb-map, metric/map-50, code/magistermilitum-yolo-manuscripts]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- One layout detector for historical manuscripts and early prints, trained on three corpora (e-NDP, CATMuS, HORAE) merged under a hierarchical, multi-label class ontology; introduced in arXiv 2506.20326. [s1]
- Architecture: YOLOv11x with an oriented-bounding-box head (the table rows call it "YOLO-gen 11x-OBB"). [s2] [s7]
- It predicts abstract parent classes (Text, Decoration, Initial, Marks, Numbering) and intermediate classes (Paratext, Initial_Manuscript, Initial_Printed) as well as the fine subclasses, "a task that the specialist models cannot perform". [s1] [s2]
- The author calls it a "foundational model" and "a strong baseline for future research projects requiring codicological segmentation". [s1]

## Paradigm
- detection (single-stage CNN detector, oriented boxes, closed class set). [s3]

## Inputs / outputs
- Input: one page image; training image size 640 (paper: "a consistent image size of 640x640"; released config `imgsz: 640`). [s3] [s8]
- Output: oriented bounding boxes with a class id and a confidence; in the Ultralytics API the corners are read from `box.xyxyxyxy`. [s7]
- Class ids of the released config: 0 Text, 1 Decoration, 2 Initial, 3 Marks, 4 Damage, 5 Numbering, 6 Paratext, 7 Initial_Manuscript, 8 Initial_Printed, 9 Text_Main, 10 Deco_Border, 11 Deco_Miniature, 12 Deco_Graphic, 13 Deco_LineFiller, 14 Initial_Ms_Simple, 15 Initial_Ms_Decorated, 16 Initial_Ms_Historiated, 17 Initial_P_DropCapital, 18 Marks_Quire, 19 Marks_Stamp, 20 Marks_Seal, 21 Numbering_Page, 22 Damage_Generic, 23 Damage_ScanArtifact, 24 Paratext_Marginal, 25 Paratext_Header, 26 Paratext_List, 27 Paratext_DateLine. [s9]
- Training labels: "Each annotated object was assigned multiple labels corresponding to its full path in the hierarchy" (example in the paper: a HORAE simple initial is tagged Initial, Initial_Manuscript and Initial_Ms_Simple). [s1]
- Oriented boxes of the training data are minimum-area rectangles derived from the source polygons. [s3]

## Key idea (≤5 lines)
- The three corpora have class schemes that "are not directly interoperable"; they are reclassified into one ontology with parent, intermediate and subclass levels built from codicological concepts. [s1]
- Multi-label training: every object carries all labels on its path, which the author says "provides a richer training signal". [s1]
- The ontology "was iteratively refined to balance functional groupings (e.g., creating a Paratext class for non-primary text) with visual distinctions (e.g., separating Initial_Manuscript from Initial_Printed)". [s1]
- Figure 2 marks the source corpus of each subclass (E, C, H); Paratext_Marginal is the only subclass fed by all three corpora, Text_Main and Numbering_Page by e-NDP and CATMuS. [s1]

## Reported results
- Result rows for this paper are in `results/inbox/L-000022.csv`; they cover the four specialist detectors only, so the values below are in this card and the paper card, not in result rows. [s4]
- Per corpus, original class lists, test split, mAP@.50:.95 / mAP@.50 / recall / precision: e-NDP 0.673 / 0.892 / 0.836 (Avg) / 0.863 (Avg); CATMuS 0.560 / 0.735 / 0.698 / 0.640; HORAE 0.505 / 0.650 / 0.666 / 0.706. [s4]
- Against the best specialist of each corpus (same tables): e-NDP 0.673 against Co-DETR 0.752; CATMuS 0.560 against YOLOv11x-OBB 0.564; HORAE 0.505 against YOLOv11x-OBB 0.568. [s4]
- Parent and intermediate classes on the combined test set (Table 4), mAP@.50:.95 / mAP@.50 / precision / recall: Text 0.675 / 0.861 / 0.749 / 0.861; Decoration 0.629 / 0.839 / 0.712 / 0.902; Initial 0.662 / 0.880 / 0.748 / 0.878; Marks 0.665 / 0.821 / 0.643 / 0.900; Numbering 0.422 / 0.776 / 0.611 / 0.820; Paratext 0.461 / 0.674 / 0.643 / 0.658; Initial_Manuscript 0.416 / 0.519 / 0.801 / 0.225; Initial_Printed 0.477 / 0.720 / 0.755 / 0.597; printed average 0.551 / 0.761 / 0.701 / 0.730. [s2]
- Table 4 has no row for the parent class Damage. [s2]
- Model card, combined test set, all classes: mAP@.50:.95 0.558, mAP@.50 0.740, precision 0.680, recall 0.704, "using standard COCO metrics for Oriented Bounding Boxes". [s7]
- Per-class values on the original class lists are in Tables 6-7 (e-NDP), 9-10 (CATMuS) and 12-13 (HORAE); highest of all six columns for MarginTextZone (0.338), QuireMarksZone (0.752), StampZone (0.864) and Border Text (0.214) at mAP@.50:.95. [s5]
- Checkpoint: the rows are labelled "ep88"; the paper reports for every model "the checkpoint that yielded the best mAP@.5:.95 on the test set". [s4] [s3]

### Open points (not stated in the sources)
- How predictions over the 28 unified classes were turned into scores on the original 5, 9 and 8 classes is not described. [s11]
- Figure 2 has a single border subclass (Deco_Border, source H), while Table 12 reports separate YOLO-gen values for "Decorated Border" (0.550) and "Illustrated Border" (0.168). [s1] [s5]
- Figure 2 lists subclasses fed by CATMuS (Marks_Seal, Damage_Scan, Damage_Generic) that are not among the nine CATMuS classes of the specialist benchmark, so the merged training data and the three benchmark sets are not built from the same class filter. [s1]
- The IoU definition used for oriented boxes, and the scoring tool, are not named in the paper. [s11]
- Paper and release differ on two settings: the paper says all models used "a Cosine scheduler" and reports epoch 88; the released `args.yaml` has `cos_lr: false` and `epochs: 120`, and the model card says "trained for 120 epochs"; whether `args.yaml` is the run behind the paper's tables is not stated. [s3] [s8] [s7]

## Code / weights
- Weights and configs: https://huggingface.co/magistermilitum/YOLO_manuscripts , licence `mit` (model card front matter), not gated; files best.pt (118,352,806 bytes), args.yaml, yolo-gen.yaml, results.png. [s7] [s10]
- Loads with the `ultralytics` library (`YOLO(...)`, `model.predict`); the model card's example uses a placeholder repository name. [s7]
- Training data: `dataset/yolo-historical`. [s6]
- No training or conversion scripts are linked in the paper or on the model card; proposed code id for the weights repository: `code/magistermilitum-yolo-manuscripts`. [s6] [s7]

## Compute
- Parameters: 57 M (Table 3, row YOLOv11x-obb; no separate figure for YOLO-gen). [s3]
- Inference time on an NVIDIA A6000, batch size 1: ≈14.4 (e-NDP), ≈13.8 (CATMuS), ≈12.8 (HORAE); the column header prints the unit as "im/ms", the Table 11 footnote as "ms/im". [s4]
- Released training config: `model: yolo11x-obb`, `pretrained: true`, `epochs: 120`, `patience: 100`, `batch: 16`, `imgsz: 640`, two devices (`device: [0, 1]`), `optimizer: auto`, `lr0: 0.01`, `seed: 0`, augmentation `degrees: 10`, `shear: 5`, `perspective: 0.0006`, `mosaic: 1.0`, `fliplr: 0.5`, `erasing: 0.4`. [s8]
- GPU memory and training time: not stated. [s11]
