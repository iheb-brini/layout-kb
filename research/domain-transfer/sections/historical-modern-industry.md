# Historical, modern and industrial documents, and cross-domain benchmarks

Axis: historical ↔ modern ↔ industrial documents, and cross-domain layout benchmarks in general.
Researched 2026-11-29. Rules: `research/domain-transfer/README.md`. Reference tags point to the list at the end.

## Summary (5 lines)

1. When a detector is tested on a dataset it was not trained on, it loses most of its score: a Mask R-CNN trained on PubLayNet falls from 93 to 30 mAP on DocLayNet, and a TransDLANet trained on DocLayNet falls from 71.37 to 16.20 mAP on M6Doc, both on common labels only [Pfitzmann 2022, Table 5] [Cheng 2023, App. C Table 6].
2. The gap is not symmetric: models trained on varied data lose less (DocLayNet → PubLayNet 78 → 59; M6Doc → PubLayNet 64.81 → 62.94) than models trained on one source (PubLayNet → M6Doc 94.49 → 12.43) [Pfitzmann 2022, Table 5] [Cheng 2023, App. C Table 5].
3. Within DocLayNet, training on one document category and testing on another costs 7.39 to 65.60 mAP50 points [Tewes 2025, Table 1]. Historical pages are harder still: a PubLayNet model found no regions at all on German printed books [Toselli 2021, Sec. 5.1], and a HJDataset model scores 38.959 mAP zero-shot on a related directory against 81.991 in domain [Shen 2020, Tables 3 and 5].
4. Unsupervised adaptation recovers only a small part of the gap (PubLayNet → DocLayNet: 36.15 → 40.36 mAP50 against an oracle of 70.85) [Tewes 2025, Table 2]. Synthetic or in-domain pre-training gives 0.4 to 4.7 mAP after fine-tuning [Zhao 2024, Table 4] [Zhao 2026, Sec. 5.4]. A few labelled target pages help most (4 pages: 38.959 → 81.638 mAP) [Shen 2020, Table 5].
5. Label schemes make every cross-dataset number conditional. DocLayNet's 11 classes give 72 mAP, and its 5 PubLayNet-like classes give 78 mAP on the same pages [Pfitzmann 2022, Table 3]. In this repository, the DocLayout-YOLO checkpoint scores 78.35 mAP on DocLayNet val and 76.28 on test, against 79.7 printed for val (this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet`) [Zhao 2024, Table 2].

## 1. What changes between domains

### Modern born-digital collections
- PubLayNet has over 360k pages from PubMed Central Open Access articles. It was labelled automatically by matching each article's XML to its PDF, and has five classes: text, title, list, table and figure [Zhong 2019, Sec. III].
- DocLayNet has 80,863 PDF pages from six categories: Financial Reports, Manuals, Scientific Articles, Laws & Regulations, Patents and Government Tenders [Pfitzmann 2022, Sec. 3]. It has 11 classes: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text and Title [Pfitzmann 2022, Sec. 3].
- DocLayNet's authors excluded scanned documents "wherever possible", and about 95% of its pages are English [Pfitzmann 2022, Sec. 3].
- The DocLayNet authors write that PubLayNet and DocBank "severely lack in layout variability", because both come from scientific repositories [Pfitzmann 2022, Sec. 1].
- Even inside DocLayNet, human agreement differs by category. Total inter-annotator mAP ranges from 68-85 (Tenders) and 71-74 (Financial) to 89-94 (Scientific) [Pfitzmann 2022, Table 1].

### Mixed-format and industrial collections
- M6Doc has 9,080 pages and 74 classes. By format it is 64% PDF, 31% scanned and 5% photographed. By type it is textbooks 23%, test papers 22%, magazines 22%, scientific articles 11%, newspapers 11%, notes 5.5% and books 5.5%. Its pages are in Chinese and English [Cheng 2023, Sec. 3].
- D4LA has 11,092 images, 12 document types (for example budgets, emails, invoices and resumes) and 27 classes. Its images are scans from RVL-CDIP [Da 2023, Sec. 4]. The authors note that the remaining scans can be noisy, skewed or blurred [Da 2023, Sec. 4].
- The cross-domain benchmark of Li et al. pairs PubMed (a PubLayNet subset), Chn (Chinese documents synthesised from Chinese Wikipedia) and Legal (human-annotated legal reports), all with five classes [Li 2020, Sec. 3].
- Zhong et al. test on 2,131 pages of health-insurance Summary Plan Descriptions. They write that the layout of these documents "is also distinctively different from scientific publications" [Zhong 2019, Sec. IV.C].

### Historical collections
- HJDataset has 2,271 scans of a 1953 Japanese biographical directory. Its seven element classes are Page Frame, Row, Title Region, Text Region, Title, Subtitle and Other, and pages are typed as main, index, advertisement or other [Shen 2020, Sec. 3-4, Tables 1-2].
- Chronicling Germany has 693 annotated German newspaper pages from 1852 to 1924 [Schultze 2024, Abstract]. Its nine classes include vertical and horizontal separators and inverted text, which other newspaper datasets do not annotate [Schultze 2024, Sec. 3, Sec. 4.1]. The pages are set in Fraktur [Schultze 2024, App. A.7.1].
- TextBite has 8,449 historical Czech page images from the 18th to 20th centuries, including newspapers, dictionaries and handwritten records [Kostelník 2025, Abstract].
- e-NDP (Parisian chapter registers, 5 classes), CATMuS (medieval manuscripts, 9 classes after filtering) and HORAE (books of hours, 8 classes) each use their own codicological class names [Torres Aguilar 2025, Sec. 3.1, Tables 5, 8, 11].
- The LayoutParser model zoo trains a separate model for each domain: modern scientific documents (PubLayNet), scanned modern magazines and reports (PRImA), scanned 20th-century US newspapers, tables (TableBank) and historical Japanese documents (HJDataset) [Shen 2021, Table 1].

What changes, in short: page types (articles, reports, forms, registers, newspapers), class vocabularies (5 to 74 classes; codicological classes such as initials and marginalia), image source (born-digital PDF, scan, photograph) and script or typeface (Latin Antiqua, Fraktur, Japanese, Chinese). The sources above report these changes. None of them separates the effect of each factor.

## 2. Cross-domain evaluations reported in papers

### 2.1 Modern ↔ modern datasets
- DocLayNet's Mask R-CNN R50 results, on common labels only: trained on PubLayNet, it scores 93 mAP on PubLayNet, 34 on DocBank and 30 on DocLayNet. Trained on DocLayNet, it scores 78 on DocLayNet, 59 on PubLayNet and 47 on DocBank [Pfitzmann 2022, Table 5].
- From these results the DocLayNet authors conclude that "DocLayNet trained models are overall more robust" [Pfitzmann 2022, Sec. 5].
- M6Doc repeats the test with TransDLANet on common labels. Trained on PubLayNet, it scores 94.49 mAP in domain and 12.43 on M6Doc. Trained on M6Doc, it scores 64.81 in domain and 62.94 on PubLayNet [Cheng 2023, App. C Table 5].
- Against DocLayNet the loss runs both ways: M6Doc → DocLayNet is 69.96 → 13.45, and DocLayNet → M6Doc is 71.37 → 16.20, over 10 common classes [Cheng 2023, App. C Table 6]. The authors attribute this to "the inconsistent layout of DocLayNet and the M6Doc datasets" [Cheng 2023, App. C].
- Per class, the DocLayNet-trained model keeps some score on M6Doc for Picture (40.1), Table (39.2) and Text (45.8). It nearly fails on Title (3.6), Page-header (0.8) and Section-header (1.6) [Cheng 2023, App. C Table 6]. Classes defined by convention (headers, titles) transfer worse than classes defined by appearance (pictures, tables) in this table. That reading is ours, not the authors'.
- Li et al. use FPN with ResNet-101, mAP at IoU 0.5. Source-only results against a target-trained oracle: PubMed → Legal 27.8 against 81.5, PubMed → Chn 32.9 against 90.1, and Legal → PubMed 64.9 against 86.1 [Li 2020, Tables 3-5].
- A PubLayNet Faster R-CNN scores 0.470 macro MAP@[.50:.95] zero-shot on the insurance documents (text, list, table) [Zhong 2019, Table V]. The same detector scores 0.913, 0.885 and 0.943 on PubLayNet test for those three classes [Zhong 2019, Table III].
- RanLayNet trains YOLOv8 on PubLayNet. For the Table class it reports 0.951 "mAP95" on PubLayNet [Anand 2023, Table 5]. On DocLayNet categories it reports 0.163 (Financial), 0.220 (Manuals), 0.194 (Laws) and 0.376 (Scientific) [Anand 2023, Table 3]. Treat these with caution: in Table 3 two "+RanLayNet" rows are identical, and in Table 2 one mAP95 value (0.398) is higher than its mAP50 (0.334) [Anand 2023, Tables 2-3].

### 2.2 Across DocLayNet categories (closest to leave-one-category-out)
- The DocLayNet paper has no per-category training or leave-one-category-out experiment. Table 1 (human agreement per category) and Table 4 (document-wise against page-wise split) are the only per-category or split analyses [Pfitzmann 2022, Tables 1, 4].
- SFDLA trains Faster R-CNN on one DocLayNet category and tests on the others (mAP50, DocLayNet validation set). Scientific → Scientific scores 84.32, Scientific → Financial 18.72, Financial → Financial 53.32 and Financial → Scientific 38.74 [Tewes 2025, Table 1].
- SFDLA's caption calls these "relative" drops in %, but the printed values are absolute differences in points (84.32 − 18.72 = 65.60) [Tewes 2025, Table 1].
- Patents and Government Tenders are absent from SFDLA's Table 1, and the paper does not say why [Tewes 2025, Table 1].
- Training on Financial pages generalises best (drops of 7.39 to 14.58 points), and training on Scientific pages worst (42.08 to 65.60) [Tewes 2025, Table 1]. A homogeneous source category gives a high in-domain score and transfers badly. This matches the PubLayNet result in 2.1, but that comparison is ours.
- DocLayNet's own split test shows how much a leaky split inflates an in-domain score. Splitting by page instead of by document raises Mask R-CNN mAP from 72 to 84 (11 classes) [Pfitzmann 2022, Table 4].

### 2.3 Modern → historical, and historical → historical
- Toselli et al. ran a PubLayNet Faster R-CNN on 136 test pages of German printed books (Deutsches Textarchiv), and "it failed to find any regions" [Toselli 2021, Sec. 5.1, Table 2]. After fine-tuning on 318 annotated pages it reached 0.824 COCO mAP, but only on the PubLayNet classes [Toselli 2021, Sec. 5.1].
- Toselli et al. also report that PubLayNet and Newspaper Navigator figure boxes on book pages sometimes take in nearby captions or body text, because those models were trained on articles and newspapers [Toselli 2021, Sec. 4].
- The Faster R-CNN from Shen et al. scores 81.991 mAP on HJDataset main pages [Shen 2020, Table 3]. Without fine-tuning, it scores 9.411 on index pages of the same directory and 38.959 on a 1939 directory [Shen 2020, Tables 4-5].
- Schultze et al. train a U-Net on Chronicling Germany and report pixel F1 from in-distribution to out-of-distribution (five other German newspapers, 1813-1930, 20 pages) [Schultze 2024, Sec. 3, Table 9]:
  - paragraph 0.95 → 0.90;
  - table 0.90 → 0.67;
  - header 0.80 → 0.40;
  - caption 0.85 → 0.39;
  - image 0.74 → 0.38.
- A YOLOv8 fine-tuned on Chronicling Germany drops from 0.81 to 0.24 on table between the same two test sets [Schultze 2024, Table 11].
- The American Stories pipeline (YOLOv8, trained on US newspapers, not fine-tuned) was run on the in-distribution Chronicling Germany test set. It scores table 0.45, header 0.26 and paragraph 0.89, against 0.90, 0.80 and 0.95 for the U-Net trained in domain [Schultze 2024, Table 4]. The authors note that the class schemes differ, for example American Stories has no separator class, so the comparison is "distort[ed]" [Schultze 2024, Sec. 4.1].
- For e-NDP, CATMuS, HORAE, DIVA-HisDB and TextBite, no paper read for this section tests a detector trained on modern documents without fine-tuning. Torres Aguilar fine-tunes every model, including the open-vocabulary Grounding DINO and YOLO-World, on each corpus [Torres Aguilar 2025, Sec. 3.5]. See Open questions.

## 3. Domain adaptation and transfer methods

### 3.1 Unsupervised and source-free adaptation
- Li et al. align feature pyramids (FPA) and region proposals (RA) adversarially, with an auxiliary rendering-layer segmentation loss (RLA) [Li 2020, Sec. 4]. On Legal → PubMed this raises mAP from 64.9 (FPN source-only) to 70.7, against an oracle of 86.1 [Li 2020, Table 2, Table 5].
- On PubMed → Legal, the Li et al. method (34.5) scores below SWDA + RLA (36.4), and all methods stay far below the oracle (81.5) [Li 2020, Table 5].
- SFDLA's DLAdapter adapts without source data. It moves PubLayNet → DocLayNet (4 classes) from 36.15 to 40.36 mAP50 (oracle 70.85), and DocLayNet → M6Doc (10 classes) from 15.69 to 18.36 (oracle 67.60) [Tewes 2025, Tables 2-3].
- On Manuals → Financial, the IRG baseline (28.93) beats DLAdapter (27.40) [Tewes 2025, Table 4].

### 3.2 Synthetic and diverse pre-training, then fine-tuning
- DocSynth-300K is built with Mesh-candidate BestFit, which packs elements taken from the M6Doc test set (about 2,800 pages, 74 categories) [Zhao 2024, Sec. 3].
- Pre-training on DocSynth-300K alone raises YOLO-v10 fine-tuned mAP from 68.6 to 69.8 on D4LA and from 76.7 to 79.3 on DocLayNet [Zhao 2024, Table 1].
- On DocStructBench, DocSynth-300K pre-training gives 82.1 / 71.5 / 69.3 / 90.3 mAP (Academic / Textbook / Market Analysis / Financial). Training from scratch gives 80.5 / 70.2 / 68.9 / 89.9, and PubLayNet pre-training gives 81.0 / 71.5 / 69.1 / 89.7 [Zhao 2024, Table 4].
- The 2024 DocLayout-YOLO paper reports no zero-shot or cross-dataset test. Every number is after fine-tuning on the target [Zhao 2024, Sec. 5].
- The 2026 DocLayout-YOLO pre-trains on MeshLayout-1M: 1M synthetic pages built from DocBank element crops [Zhao 2026, Sec. 3.1, Table 1]. Averaged over five model sizes, it gains 0.5 / 1.3 / 1.7 / 4.7 mAP on D4LA / M6Doc / HJDataset / PRIMA-LAD [Zhao 2026, Sec. 5.4, Table 4]. The largest gains are on the historical (HJDataset) and smallest (PRIMA-LAD, 478 pages) targets [Zhao 2026, Table 1, Table 4].
- In the same paper, the earlier DocSynth (Biswas et al.) and RanLayNet pre-training lower most M6Doc per-type scores (for example Note −2.2 and −2.6 points). MeshLayout-1M raises every type by 1.1 to 3.1 points [Zhao 2026, Table 5]. Synthetic data does not help by default; the generator matters.
- These pre-training studies measure in-domain accuracy after fine-tuning, not robustness to an unseen domain. The papers do not test the second.

### 3.3 Pre-training on a related real domain, and few-shot fine-tuning
- On the insurance documents, fine-tuning from PubLayNet weights gives 0.641 macro MAP (Faster R-CNN), against 0.611 from COCO and 0.584 from ImageNet [Zhong 2019, Table V].
- On the 1939 directory, fine-tuning on 4 pages from HJDataset weights gives 81.638 mAP, against 69.925 from COCO weights [Shen 2020, Table 5].
- On HJDataset index pages (57 training pages), HJDataset weights give 47.125 mAP and COCO weights 34.408 [Shen 2020, Table 4]. With 5 pages the two initialisations are close (10.275 against 9.988) [Shen 2020, Table 4].
- De Nardin et al. compare in-domain and cross-domain pre-training for pixel-level layout segmentation of handwritten documents. Their abstract says "a combination of cross-domain and in-domain transfer learning approaches leads to the best overall performance" [De Nardin 2024, Abstract]. Only the abstract was read (see reference entry).

### 3.4 Pooling corpora under one ontology
- YOLO-gen trains one YOLOv11x-OBB on e-NDP, CATMuS and HORAE merged under a hierarchical ontology [Torres Aguilar 2025, Sec. 3.4]. On each corpus's own classes it scores below the specialist YOLOv11x-OBB: e-NDP 0.673 against 0.721, CATMuS 0.560 against 0.564, HORAE 0.505 against 0.568 mAP@.50:.95 [Torres Aguilar 2025, Tables 5, 8, 11].
- What pooling buys is the parent classes (for example Text 0.675, Decoration 0.629 mAP), which no specialist can predict [Torres Aguilar 2025, Table 4].

## 4. Label and class-mapping problems

- DocLayNet down-maps or drops labels before training for its cross-dataset tests. Caption becomes Text, and PubLayNet's List becomes Text. Only Picture, Section-header, Table and Text are compared with PubLayNet, and only Picture and Table with DocBank [Pfitzmann 2022, Sec. 5].
- The label set alone moves the score. On the same DocLayNet pages, Mask R-CNN gets 72 mAP with 11 classes, 73 with 6, 78 with 5 (PubLayNet-like) and 77 with 4 [Pfitzmann 2022, Table 3].
- In M6Doc's mapping, List-item is excluded because it is "annotated with different methods". Subset-specific classes are removed, and fine M6Doc labels are mapped to coarse ones [Cheng 2023, App. D].
- SFDLA keeps four classes (figure, table, text, title) for PubLayNet → DocLayNet. It drops list rather than mapping it, and gives no formal mapping table for its 10-class DocLayNet → M6Doc setting [Tewes 2025, Sec. 5.2].
- Docling's heron model predicts 17 classes, 6 of which DocLayNet lacks (Document Index, Code, two Checkbox classes, Form, Key-Value Region) [Livathinos 2025, Table 1].
- On the full DocLayNet test set, heron scores 0.699 mAP. On "Canonical DocLayNet" (test pages filtered to remove pages with those six classes, 1,574 test pages) it scores 0.776. With the docling post-processing it scores 0.564 [Livathinos 2025, Table 3].
- In Chronicling Germany against American Stories, the schemes differ in granularity: one header class against header plus side captions, and separators that only one dataset annotates. American Stories also tags fewer regions as headlines [Schultze 2024, Sec. 4.1].
- In historical corpora the class names are corpus-specific (e-NDP 5, CATMuS 9, HORAE 8 classes). Merging them needed a new hierarchical ontology with multi-label objects [Torres Aguilar 2025, Sec. 3.4, Fig. 2].
- Practical consequence: a cross-domain number in this section measures layout shift, label-definition shift and the mapping rule together. None of the papers separates the three.

## 5. This repository's measured numbers (DocLayNet)

- All three runs below use released weights, the official DocLayNet COCO ground truth (11 classes) and pycocotools COCOeval bbox with default parameters (this repository, `runs/20261128-experimenter-docling-heron-doclaynet`, `runs/20261128-experimenter-doclayout-yolo-doclaynet`, `runs/20261128-experimenter-aryn-deformable-detr-doclaynet`).
- For DocLayout-YOLO, the same 2024 checkpoint scores 78.35 mAP on val and 76.28 on test (this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet`). That is a 2.07-point val-to-test difference with nothing else changed.
- The DocLayout-YOLO paper states it evaluates on the DocLayNet validation set (6,480 images) [Zhao 2024, Sec. 5.1]. Its printed 79.7 mAP / 93.4 AP50 [Zhao 2024, Table 2] should be compared with this repository's val run (78.35 / 92.33), not the test run.
- Per class on the DocLayNet test set, the lowest AP is Page-footer for DocLayout-YOLO (61.78), and Title for heron (35.07, against 82.91 for DocLayout-YOLO) (this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet/metrics_test.json`, `runs/20261128-experimenter-docling-heron-doclaynet/metrics.json`).
- Page-footer is also among the weakest classes in the original DocLayNet baselines (YOLOv5x6 61.1) [Pfitzmann 2022, Table 2]. That paper gives YOLOv5x6 Title 82.7 [Pfitzmann 2022, Table 2].
- To score heron against DocLayNet, its classes 11-16 were dropped before scoring: 118,416 of 1,499,700 predicted boxes (this repository, `results/results.csv` row r-0189). This is the class-mapping problem of section 4 inside one dataset.

## Results tables

### Table A. Cross-domain evaluations (no fine-tuning on the target)

How the drop is computed: drop = in-domain score − cross-domain score, in points of the paper's metric. The relative drop (drop / in-domain) is in brackets. "In-domain" is the source-trained model on the source test set, unless the cell says "oracle". An oracle is a model trained on the target and tested on the target, used when the paper prints no source in-domain score. Different rows use different detectors, metrics, splits and label sets. Do not compare rows as one experiment.

| Train domain | Test domain | In-domain score | Cross-domain score | Drop | Metric | Conditions | Source (location) |
|---|---|---|---|---|---|---|---|
| PubLayNet (scientific, born-digital) | DocLayNet | 93 | 30 | 63 (68%) | mAP@.5:.95 | Mask R-CNN R50; common labels Picture, Section-header, Table, Text; labels down-mapped before training | [Pfitzmann 2022, Table 5] |
| DocBank (scientific) | DocLayNet | 68 | 27 | 41 (60%) | mAP@.5:.95 | Mask R-CNN R50; Picture and Table only | [Pfitzmann 2022, Table 5] |
| DocLayNet (6 categories) | PubLayNet | 78 | 59 | 19 (24%) | mAP@.5:.95 | Mask R-CNN R50; 4 common labels | [Pfitzmann 2022, Table 5] |
| DocLayNet | DocBank | 78 | 47 | 31 (40%) | mAP@.5:.95 | Mask R-CNN R50; target total over Picture and Table only, so the label sets of the two scores differ | [Pfitzmann 2022, Table 5] |
| PubLayNet | M6Doc | 94.49 | 12.43 | 82.06 (87%) | mAP@.5:.95 | TransDLANet; 5 common labels (Text, Title, List, Table, Figure) | [Cheng 2023, App. C Table 5] |
| M6Doc (mixed format, zh/en) | PubLayNet | 64.81 | 62.94 | 1.87 (3%) | mAP@.5:.95 | TransDLANet; same 5 labels | [Cheng 2023, App. C Table 5] |
| DocBank | M6Doc | 68.38 | 15.32 | 53.06 (78%) | mAP@.5:.95 | TransDLANet; figure, table, title | [Cheng 2023, App. C Table 4] |
| DocLayNet | M6Doc | 71.37 | 16.20 | 55.17 (77%) | mAP@.5:.95 | TransDLANet; 10 common classes, List-item excluded | [Cheng 2023, App. C Table 6] |
| M6Doc | DocLayNet | 69.96 | 13.45 | 56.51 (81%) | mAP@.5:.95 | TransDLANet; same 10 classes | [Cheng 2023, App. C Table 6] |
| DocLayNet Scientific | DocLayNet Financial | 84.32 | 18.72 | 65.60 (78%) | mAP50 | Faster R-CNN R50, single-category training, DocLayNet val; Financial→Financial oracle 53.32 (52.32 in Table 4) | [Tewes 2025, Table 1] |
| DocLayNet Financial | DocLayNet Scientific | 53.32 | 38.74 | 14.58 (27%) | mAP50 | as above | [Tewes 2025, Table 1] |
| DocLayNet Manuals | DocLayNet Financial | 61.51 | 22.34 | 39.17 (64%) | mAP50 | as above | [Tewes 2025, Table 1] |
| DocLayNet Laws | DocLayNet Manuals | 71.50 | 49.33 | 22.17 (31%) | mAP50 | as above | [Tewes 2025, Table 1] |
| PubLayNet | DocLayNet | oracle 70.85 | 36.15 | 34.70 (49%) | mAP50 | Faster R-CNN R50; 4 classes (figure, table, text, title); source-only; split not stated for this benchmark | [Tewes 2025, Table 2] |
| DocLayNet | M6Doc | oracle 67.60 | 15.69 | 51.91 (77%) | mAP50 | Faster R-CNN R50; 10 classes; source-only | [Tewes 2025, Table 3] |
| PubMed (PubLayNet subset) | Legal reports | oracle 81.5 | 27.8 | 53.7 (66%) | mAP@0.5 | FPN R101, source-only | [Li 2020, Table 5] |
| PubMed | Chn (synthetic Chinese) | oracle 90.1 | 32.9 | 57.2 (63%) | mAP@0.5 | FPN R101, source-only | [Li 2020, Table 4] |
| Legal reports | PubMed | oracle 86.1 | 64.9 | 21.2 (25%) | mAP@0.5 | FPN R101, source-only | [Li 2020, Table 5] |
| PubLayNet | Insurance SPD documents (industrial) | 91.4 (computed) | 47.0 | 44.4 (49%) | MAP@[.50:.95] | Faster R-CNN; in-domain = mean of PubLayNet test text 0.913, list 0.885, table 0.943 (our computation); target 5-fold over 20 documents | [Zhong 2019, Tables III, V] |
| PubLayNet | DocLayNet Financial, Table class | 0.951 | 0.163 | 0.788 (83%) | "mAP95" as printed | YOLOv8; Table class only; the source tables contain inconsistencies (see 2.1) | [Anand 2023, Tables 3, 5] |
| PubLayNet | German printed books (DTA, historical) | 0.900 (macro, PubLayNet test) | no regions detected | not computable | COCO mAP | PubLayNet Faster R-CNN weights out of the box; no number printed for the zero-shot run | [Zhong 2019, Table III] [Toselli 2021, Sec. 5.1] |
| HJDataset main pages (1953) | HJDataset index pages | 81.991 | 9.411 | 72.58 (89%) | mAP@.5:.95 | Faster R-CNN; zero-shot; different page type of the same book | [Shen 2020, Tables 3-4] |
| HJDataset (1953 directory) | 1939 directory | 81.991 | 38.959 | 43.03 (52%) | mAP@.5:.95 | Faster R-CNN; zero-shot; 8 test pages | [Shen 2020, Tables 3, 5] |
| Chronicling Germany (mainly Kölnische Zeitung) | 5 other German newspapers, 1813-1930 | table 0.90 / header 0.80 | table 0.67 / header 0.40 | 0.23 / 0.40 | pixel F1 per class | U-Net (ResNet-50); iD 80 pages, OoD 20 pages | [Schultze 2024, Table 9] |
| Chronicling Germany | same OoD newspapers | table 0.81 | table 0.24 | 0.57 (70%) | pixel F1 | fine-tuned YOLOv8 | [Schultze 2024, Table 11] |
| US newspapers (American Stories) | Chronicling Germany iD test | in-domain-trained U-Net: table 0.90, header 0.80 | table 0.45, header 0.26 | 0.45 / 0.54 (against the in-domain-trained model) | pixel F1 | American Stories pipeline not fine-tuned; class schemes differ | [Schultze 2024, Table 4, Sec. 4.1] |

### Table B. What adaptation or pre-training recovers

| Method | Source → target | Without | With | Reference point | Metric | Source (location) |
|---|---|---|---|---|---|---|
| Feature + region + rendering-layer alignment (unsupervised) | Legal → PubMed | 64.9 | 70.7 | oracle 86.1 | mAP@0.5 | [Li 2020, Tables 2, 5] |
| same | PubMed → Chn | 32.9 | 53.4 | oracle 90.1 | mAP@0.5 | [Li 2020, Table 4] |
| DLAdapter (source-free) | PubLayNet → DocLayNet | 36.15 | 40.36 | oracle 70.85 | mAP50 | [Tewes 2025, Table 2] |
| DLAdapter (source-free) | DocLayNet → M6Doc | 15.69 | 18.36 | oracle 67.60 | mAP50 | [Tewes 2025, Table 3] |
| DocSynth-300K pre-training, then fine-tuning | → DocLayNet (val) | 76.7 | 79.3 | n/a | mAP | [Zhao 2024, Table 1] |
| DocSynth-300K pre-training, then fine-tuning | → D4LA | 68.6 | 69.8 | n/a | mAP | [Zhao 2024, Table 1] |
| MeshLayout-1M pre-training, then fine-tuning (mean of 5 sizes) | → HJDataset / PRIMA-LAD | baseline | +1.7 / +4.7 | n/a | mAP@50:95 | [Zhao 2026, Sec. 5.4, Table 4] |
| PubLayNet weights, then fine-tuning | → insurance SPD | 0.584 (ImageNet init) | 0.641 | zero-shot 0.470 | MAP@[.50:.95] | [Zhong 2019, Table V] |
| HJDataset weights + 4 labelled pages | → 1939 directory | 38.959 (zero-shot); 69.925 (COCO init, 4 pages) | 81.638 | n/a | mAP@.5:.95 | [Shen 2020, Table 5] |
| Pooled training under one ontology (YOLO-gen) | e-NDP / CATMuS / HORAE | specialist 0.721 / 0.564 / 0.568 | 0.673 / 0.560 / 0.505 | n/a | mAP@.50:.95 | [Torres Aguilar 2025, Tables 5, 8, 11] |

### Table C. DocLayNet: this repository against printed numbers

| Model (weights) | Split | Reproduced mAP / AP50 | Printed mAP / AP50 | Gap (reproduced − printed) | Conditions | Source |
|---|---|---|---|---|---|---|
| DocLayout-YOLO 2024 (DocSynth300K pre-trained, DocLayNet fine-tuned) | val | 78.35 / 92.33 | 79.7 / 93.4 (val) | −1.35 / −1.07 | input 1120, conf 0.001, NMS 0.7; printed number uses the authors' own validator; repo val GT has 6,489 images, the paper says 6,480 | this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet`; [Zhao 2024, Sec. 5.1, Table 2] |
| DocLayout-YOLO 2024, same checkpoint | test | 76.28 / 90.52 | none printed | n/a (test − val = −2.07 / −1.81) | 4,999 test images | this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet` |
| Docling heron (RT-DETRv2-r50vd, 17 classes) | test | 68.9 / 86.19 | 69.9 / 85.9 | −1.0 / +0.29 | input 640, no score threshold; 6 extra classes dropped; trained on DocLayNet + proprietary DocLayNet-v2 + WordScape | this repository, `runs/20261128-experimenter-docling-heron-doclaynet`; [Livathinos 2025, Table 3] |
| Docling heron, "Canonical DocLayNet" (filtered pages) | test | not run | 77.6 / 91.7 | n/a | test pages with the 6 extra classes removed (1,574 pages) | [Livathinos 2025, Table 3] |
| Aryn Deformable DETR | test | 74.43 / 90.75 | none located in a primary source | n/a | input 800/1333, 100 boxes | this repository, `runs/20261128-experimenter-aryn-deformable-detr-doclaynet` |

## Tools and code

| Tool / data | URL | Licence as stated on the repository | Note |
|---|---|---|---|
| DocLayout-YOLO (code, DocSynth-300K, weights) | https://github.com/opendatalab/DocLayout-YOLO | AGPL-3.0 (GitHub licence field, read 2026-11-29) | 2026 version on branch `release-v2` [Zhao 2026, Abstract] |
| Cross-domain DOD benchmark and method | https://github.com/kailigo/cddod | MIT (GitHub licence field) | [Li 2020, Abstract] |
| SFDLA / DLAdapter | https://github.com/s3setewe/sfdla-DLAdapter | none detected (GitHub licence field empty; README has no licence statement) | [Tewes 2025, Abstract] |
| LayoutParser (domain model zoo) | https://github.com/Layout-Parser/layout-parser | Apache-2.0 (GitHub licence field) | [Shen 2021, Table 1] |
| DocLayNet | https://github.com/DS4SD/DocLayNet | CDLA-Permissive-1.0 (LICENSE file) | |
| PubLayNet | https://github.com/ibm-aur-nlp/PubLayNet | annotations CDLA-Permissive-1.0; images under PMC Open Access Subset terms (LICENSE.md) | |
| M6Doc | https://github.com/HCIILAB/M6Doc | CC BY-NC-ND 4.0, "for non-commercial research purposes" (README, License section) | |
| D4LA / VGT | https://github.com/AlibabaResearch/AdvancedLiterateMachinery | Apache-2.0 (GitHub licence field, repository level) | dataset terms not checked separately |
| HJDataset | https://github.com/dell-research-harvard/HJDataset | none detected (GitHub licence field empty; README has no licence statement) | |
| Chronicling Germany code | https://github.com/Digital-History-Bonn/Chronicling-Germany-Code | EUPL (LICENSE file: "Licensed under the EUPL"; version not shown in its first lines) | dataset at https://gitlab.uni-bonn.de/digital-history/Chronicling-Germany-Dataset, licence not checked [Schultze 2024, Abstract page] |

## Open questions

1. No primary source found tests a detector trained on modern documents (PubLayNet, DocLayNet, DocSynth-300K) zero-shot on DIVA-HisDB, HORAE, e-NDP, CATMuS or TextBite. The only modern → historical numbers found are "no regions detected" on DTA books [Toselli 2021, Sec. 5.1], plus the newspaper-to-newspaper American Stories → Chronicling Germany test [Schultze 2024, Table 4]. This repository could measure it with the three DocLayNet checkpoints in Table C, after defining a class mapping first.
2. No leave-one-category-out result exists for all six DocLayNet categories. SFDLA omits Patents and Tenders without explanation [Tewes 2025, Table 1]. The per-category test scores of the repository's DocLayNet runs are not computed yet; the run packs hold per-class, not per-category, AP.
3. Why does heron score 35.07 AP on Title in the repository run, against 82.91 for DocLayout-YOLO? One hypothesis, not checked: heron's 17-class training corpus may label titles differently from DocLayNet (this repository, `runs/20261128-experimenter-docling-heron-doclaynet/metrics.json`) [Livathinos 2025, Table 1].
4. The repository's DocLayNet val ground truth has 6,489 images, while DocLayout-YOLO's paper states 6,480 validation images [Zhao 2024, Sec. 5.1]. Which images differ, and does that explain part of the −1.35 point gap?
5. Do synthetic pre-training gains survive a true cross-domain test, without fine-tuning on the target? Neither DocLayout-YOLO paper tests this [Zhao 2024, Sec. 5] [Zhao 2026, Sec. 5.1].
6. De Nardin et al. (IJDAR 2024) compare in-domain and cross-domain pre-training on DIVA-HisDB and U-DIADS-Bib, but their full text was not reachable here. Its numbers are open-access (CC BY 4.0) and should be read from another route [De Nardin 2024].
7. SFDLA prints the Financial oracle as 53.32 in Table 1 and 52.32 in Table 4 [Tewes 2025, Tables 1, 4]. Li et al. print the Legal oracle as 81.3 and 81.5 [Li 2020, Tables 3, 5]. Which values are correct is not resolved.
8. None of the sources separates the effect of image source (scan against born-digital), typeface or script, and label definition on the cross-domain drop.

## References

- **[Pfitzmann 2022]** B. Pfitzmann, C. Auer, M. Dolfi, A. S. Nassar, P. Staar. "DocLayNet: A Large Human-Annotated Dataset for Document-Layout Analysis." KDD 2022. DOI 10.1145/3534678.3539043. https://arxiv.org/abs/2206.01062. Full text read (ar5iv HTML): Sec. 1, 3, 5; Tables 1-5.
- **[Zhong 2019]** X. Zhong, J. Tang, A. Jimeno Yepes. "PubLayNet: largest dataset ever for document layout analysis." ICDAR 2019. DOI 10.1109/ICDAR.2019.00166. https://arxiv.org/abs/1908.07836. Full text read: Sec. III, IV.B-C; Tables III-V.
- **[Li 2020]** K. Li, C. Wigington, C. Tensmeyer, H. Zhao, N. Barmpalios, V. I. Morariu, V. Manjunatha, T. Sun, Y. Fu. "Cross-Domain Document Object Detection: Benchmark Suite and Method." CVPR 2020. DOI 10.1109/CVPR42600.2020.01293. https://arxiv.org/abs/2003.13197. Full text read: Sec. 3-5; Tables 1-6.
- **[Cheng 2023]** H. Cheng, P. Zhang, S. Wu, J. Zhang, Q. Zhu, Z. Xie, J. Li, K. Ding, L. Jin. "M6Doc: A Large-Scale Multi-Format, Multi-Type, Multi-Layout, Multi-Language, Multi-Annotation Category Dataset for Modern Document Layout Analysis." CVPR 2023. DOI 10.1109/CVPR52729.2023.01453. https://arxiv.org/abs/2305.08719. Full text with appendix read (ar5iv HTML). The appendix restarts table numbering, so "App. C Table 4-6" are the cross-dataset tables and differ from main-text Table 4.
- **[Da 2023]** C. Da, C. Luo, Q. Zheng, C. Yao. "Vision Grid Transformer for Document Layout Analysis." ICCV 2023. DOI 10.1109/ICCV51070.2023.01783. https://arxiv.org/abs/2308.14978. Full text read: D4LA description (Sec. 4), Tables 2, 7-9. No cross-dataset experiment.
- **[Zhao 2024]** Z. Zhao, H. Kang, B. Wang, C. He. "DocLayout-YOLO: Enhancing Document Layout Analysis through Diverse Synthetic Data and Global-to-Local Adaptive Perception." arXiv preprint, 2024. https://arxiv.org/abs/2410.12628. Full text read (arXiv HTML v1): Sec. 3, 5.1, 5.4-5.5; Tables 1, 2, 4, 7.
- **[Zhao 2026]** Z. Zhao, H. Kang, G. Liang, B. Wang, C. He. "DocLayout-YOLO: Axis-Attentive Document Layout Detector with Mesh-Guided Synthetic Pretraining." arXiv preprint, 2026. https://arxiv.org/abs/2610.28171. Read: Abstract, Sec. 3.1, 5.4, Tables 1, 4, 5. Appendix C.2 (robustness) not read.
- **[Tewes 2025]** S. Tewes, Y. Chen, O. Moured, J. Zhang, R. Stiefelhagen. "SFDLA: Source-Free Document Layout Analysis." ICDAR 2025, LNCS. DOI 10.1007/978-3-032-04614-7_1. https://arxiv.org/abs/2503.18742. Full text read (arXiv HTML v2): Sec. 4, Tables 1-4.
- **[Shen 2020]** Z. Shen, K. Zhang, M. Dell. "A Large Dataset of Historical Japanese Documents with Complex Layouts." CVPR Workshops 2020. DOI 10.1109/CVPRW50498.2020.00282. https://arxiv.org/abs/2004.08686. Full text read: Sec. 3, Tables 1-5. The text says mAP rises "from 0.344 to 0.471" for five-shot training, but those values match the all-data rows of Table 4; the table values are used here.
- **[Shen 2021]** Z. Shen, R. Zhang, M. Dell, B. C. G. Lee, J. Carlson, W. Li. "LayoutParser: A Unified Toolkit for Deep Learning Based Document Image Analysis." ICDAR 2021, LNCS. DOI 10.1007/978-3-030-86549-8_9. https://arxiv.org/abs/2103.15348. Read: Table 1 (model zoo).
- **[Toselli 2021]** A. H. Toselli, S. Wu, D. A. Smith. "Digital Editions as Distant Supervision for Layout Analysis of Printed Books." ICDAR 2021, LNCS. DOI 10.1007/978-3-030-86331-9_30. https://arxiv.org/abs/2112.12703. Full text read: Sec. 4, 5.1-5.4; Tables 2-5, 7.
- **[Schultze 2024]** C. Schultze, N. Kerkfeld, K. Kuebart, P. Weber, M. Wolter, F. Selgert. "Chronicling Germany: An Annotated Historical Newspaper Dataset." arXiv preprint, v1 2024, v4 13 June 2025 (version read). https://arxiv.org/abs/2401.16845. Full text read (HTML v4): Sec. 3, 4.1, App. A.6-A.7; Tables 1, 4, 9-11. No venue stated.
- **[Torres Aguilar 2025]** S. Torres Aguilar. "From Codicology to Code: A Comparative Study of Transformer and YOLO-based Detectors for Layout Analysis in Historical Documents." arXiv preprint, 2025. https://arxiv.org/abs/2506.20326. Full text read (HTML v1): Sec. 3.1-3.5; Tables 4, 5, 8, 11. No venue stated.
- **[Livathinos 2025]** N. Livathinos, C. Auer, A. Nassar, R. Teixeira de Lima, M. Lysak, B. Ebouky, C. Berrospi, M. Dolfi, P. Vagenas, M. Omenetti, K. Dinkla, Y. Kim, V. Weber, L. Morin, I. Meijer, V. Kuropiatnyk, T. Strohmeyer, A. S. Gurbuz, P. W. J. Staar. "Advanced Layout Analysis Models for Docling." arXiv preprint, 2025. https://arxiv.org/abs/2509.11720. Read (HTML v1): training corpus, Tables 1, 3, 4.
- **[Anand 2023]** A. Anand, R. Jaiswal, M. Gupta, S. S. Bangar, P. Bhuyan, N. Lal, R. Singh, R. Jha, R. R. Shah, S. Satoh. "RanLayNet: A Dataset for Document Layout Detection used for Domain Adaptation and Generalization." ACM Multimedia Asia (MMAsia) 2023. DOI 10.1145/3595916.3626448. https://arxiv.org/abs/2404.09530. Full text read (HTML v2): Tables 1-7. Internal inconsistencies are noted in section 2.1.
- **[De Nardin 2024]** A. De Nardin, S. Zottin, C. Piciarelli, G. L. Foresti, E. Colombi. "In-domain versus out-of-domain transfer learning for document layout analysis." International Journal on Document Analysis and Recognition 28(2), published online 2024 (Crossref issued 2024-08-19). DOI 10.1007/s10032-024-00497-4. Open access (CC BY 4.0 per Crossref), but the Springer page served a bot challenge, so **only the abstract (via OpenAlex) was used**. No numbers are taken from it.
- **[Kostelník 2025]** M. Kostelník, K. Beneš, M. Hradiš. "TextBite: A Historical Czech Document Dataset for Logical Page Segmentation." arXiv preprint, 2025. https://arxiv.org/abs/2503.16664. **Only the abstract was read** for this section.
