# Printed ↔ handwritten documents: regions, text lines and baselines

Axis section of `research/domain-transfer/`. Written 2026-11-29. Sources were read on 2026-11-29: arXiv PDFs, the open-access PDF of the cBAD 2017 report, the Zenodo, Crossref, Semantic Scholar and GitHub APIs, and this repository's `runs/`. Where only an abstract or official page was available, the reference entry says so.

## Summary (5 lines)

1. Very few studies train a line or baseline detector on printed pages and test it on handwritten ones. The closest is docExtractor, trained only on synthetic font-rendered pages: it scores cBAD 2017 F 0.900 / 0.812 (simple / complex) and cBAD 2019 F 0.829 off the shelf, against 0.963 / 0.914 / 0.925 after fine-tuning [Monnier 2020, Tables I–II, p. 4].
2. Inside handwriting, the cBAD 2017 simple→complex shift costs every system F-value. The DMRZ winner drops 0.112 (0.971 → 0.859) [Diem 2017, Tables I–II, p. 6] and ARU-Net drops 0.056 (0.9781 → 0.9223) [Grüning 2019, Table 4.3, p. 16]. This repository's run of Kraken's stock model drops 0.0868 (0.9545 → 0.8677) [this repository, `runs/20261128-experimenter-kraken-cbad2017`].
3. Models trained on mixed print-plus-handwriting corpora transfer well to unseen handwritten collections. A PERO ParseNet trained on the PERO layout dataset won ICDAR 2025 FEST with Line IU 0.961 without training on the target pages [Zottin 2025, Sec. 3 p. 8, Table 2 p. 14]. Orli reaches cBAD 2019 F1 0.9340 with no cBAD training [Kiessling 2026, Table 3, p. 13].
4. Cross-collection scores also depend on how each collection annotates a line. A generic Doc-UFCN scores AP@.5 0.06 on ScribbleLens, against 0.94 for a model trained on that collection. Yet the generic model gives a lower page CER (9.5 % against 25.2 %) [Boillet 2022, Table 5 p. 13; Sec. 6.1.2 p. 16].
5. Cheap fixes that work: multi-collection pre-training (Doc-UFCN READ-Complex pixel F1 73.16 → 78.30) [Boillet 2020, Tables II and IV, pp. 5–6]; 10 target pages (Hi-SAM CER gap 2.90 → 1.69 pp) [Pathirage 2026, Table 5, p. 9]; and a connectivity-aware loss with 3 pages (DIVA-HisDB baseline F1 87.65 → 89.79, 95.58 with post-processing) [Sterzinger 2025, Table 3, p. 12].

## 1. What changes between printed and handwritten pages

- **Line regularity and layout.** The cBAD 2017 complex track adds "full page tables, multi column text and rotated text lines". There a detector must also "split baselines correctly with respect to the page layout" [Grüning 2017, Sec. II-C, p. 3; Diem 2017, Sec. II, p. 2].
- **Marginalia.** The cBAD annotation rules split a baseline when it spans columns or pages, or when it "connects marginalia and the body text" [Grüning 2017, Sec. II-A, p. 2]. The cBAD 2017 dataset record says complex-track methods must locate lines "in the presence of marginalia, tables, and noise" [Diem 2017 dataset, Zenodo 1208366 description].
- **Touching, overlapping and curved lines.** The FEST organisers name "irregular handwriting, faded ink, and complex layouts with overlapping lines and nonlinear text flow" as the difficulties of ancient handwritten pages [Zottin 2025, Abstract, p. 1]. dhSegment's own error analysis on the cBAD complex track shows two failures: close text lines merged together, and text detected on the neighbouring page [Ares Oliveira 2018, Fig. 4, p. 4]. Doc-UFCN's authors report that dhSegment often predicts close Balsac lines "as one single line" [Boillet 2020, Sec. V-B, p. 5].
- **Slant, tilt, vertical writing.** Kraken's stock segmentation model is trained on print and handwriting. Its model card lists "Tilted and vertical writing" and "Writing embedded in decoration" as cases where it often segments poorly [Kiessling 2026b, Zenodo 22879549, "Biases and Limitations"]. The same card says the retraining aimed to improve "machine-printed documents with close writing" [Kiessling 2026b, same section].
- **Mixed pages (forms, annotated prints).** On historical forms, pre-printed text and handwriting are mostly horizontal. The exception is comments, "often oriented independently of the document" [Davis 2019, Sec. IV, p. 3]. On the same pages, the form detector finds pre-printed text with P 0.861 / R 0.908 but input text with P 0.816 / R 0.763 (pairing subset, pre-trained dilated detector, IoU ≥ 0.5, mean of 5 runs) [Davis 2019, Table II, p. 7; Sec. IX-B, p. 7]. In annotated German prints, handwriting appears as side comments and underlines and sometimes between printed lines. Telling handwritten underlines apart from printed horizontal lines is named as a specific difficulty [Kölsch 2018, Sec. III, p. 3]. In legal documents, signatures and handwriting overlap printed text. A three-class pixel label (handwritten / printed / background) then cannot represent the overlapping pixels [Gholamian 2023, Abstract p. 1; Sec. 4.2, p. 4].
- **What a "line" is differs by collection.** In cBAD 2019 and READ, line polygons are thin and mostly exclude ascenders and descenders. ScribbleLens uses "wide rectangles", and DIVA-HisDB uses polygons that follow letter contours [Boillet 2022, Sec. 3.2.1, p. 7]. The authors say this diversity "prevents us from directly training a generic model" without unifying labels [Boillet 2022, Sec. 3.2.1, p. 7].
- **Caveat for this axis.** The READ-BAD / cBAD 2017 collections are archival material such as parish registers, council minutes, letters and lecture notes, "written between 1470 and 1930" [Grüning 2017, Sec. II-B, p. 2]. Its simple→complex split is therefore mainly a layout shift inside handwriting, not a print→handwriting shift.

## 2. Reported transfer results

### 2.1 cBAD 2017 simple versus complex, and cBAD 2019

- cBAD 2017 has 216 training images in Track A (simple) and 270 in Track B (complex), about 30 per collection [Diem 2017, Sec. II, p. 2]. Our run scored 539 Track A and 1010 Track B test pages [this repository, `runs/20261128-experimenter-kraken-cbad2017/metrics.json`].
- In the competition, every team that entered both tracks scored lower on Track B [Diem 2017, Tables I–II, p. 6]. The organisers write that Track B "is more challenging which is indicated by the overall performance decrease" [Diem 2017, Sec. IV-B, p. 5].
- The training-free superpixel baseline of the dataset paper falls from F 0.912 (simple) to 0.728 (complex). It predicts 50,166 baselines against 88,962 in the complex ground truth, i.e. undersegmentation [Grüning 2017, Table III and Sec. IV, p. 6].
- ARU-Net is trained 5 times on the cBAD training set. It reaches mean F 0.9781 on simple and 0.9223 on complex [Grüning 2019, Table 4.3, p. 16]. The paper says it uses no text-region information in either track [Grüning 2019, Sec. 5, p. 17].
- dhSegment reports F 0.92 ± 0.011 (simple) and 0.86 ± 0.011 (complex) [Ares Oliveira 2018, Table II, p. 4].
- cBAD 2019 is the successor "with a larger dataset that contains more diverse document pages". The cBAD 2017 winning method was run on it as the baseline [Diem 2019, abstract only]. The dataset has 3021 images from seven European archives [Diem 2019 dataset, Zenodo 3568023]. As quoted by docExtractor from the cBAD 2019 report, that baseline scores F 0.758 and the winner Planet scores 0.931 [Monnier 2020, Table II, p. 4]. Whether the cBAD 2017 winner was retrained on cBAD 2019 data is not stated in the open sources (see Open questions).

### 2.2 Cross-collection transfer inside handwriting

- ARU-Net trained on the cBAD training set scores average F 0.9605 on the Bozen test set. A model trained only on Bozen training data scores 0.9750 [Grüning 2019, Sec. 4.4.1 p. 15, Table 4.2 p. 13]. The authors take this as a sign that trained systems do better when train and test "are sampled from the same distribution" [Grüning 2019, Sec. 4.4.1, p. 15].
- Pathirage et al. train Hi-SAM, YOLOv8-l-seg and RT-DETR on single handwritten collections or on a mix, and test zero-shot on six to eight other collections. In-domain, the CER on predicted boxes is at most 0.56 pp above the CER on ground-truth boxes for Hi-SAM and YOLO [Pathirage 2026, Sec. 4.4, p. 8]. Out of domain, the average CER gap after training on the mix is 2.90 pp (Hi-SAM), 4.36 pp (YOLO) and 27.41 pp (RT-DETR) [Pathirage 2026, Table 3 p. 7, Sec. 4.4 p. 8].
- On box mAP50:95, YOLO trained on NorHand-331861 scores 81.67 in domain, 74.78 on Riksarkivet BK 1 and 39.51 on Bentham [Pathirage 2026, Table 2, p. 6].
- The authors limit their claim to pages with "a rather simple layout": single-column text with little marginalia. Curved or rotated lines and tables are left to future work [Pathirage 2026, Sec. 6, p. 11].
- Boillet et al. train generic Doc-UFCN, dhSegment and ARU-Net models on nine historical collections and test on two unseen ones. On ScribbleLens, generic Doc-UFCN gets AP@.5 0.06 against 0.94 for a ScribbleLens-trained model [Boillet 2022, Table 5, p. 13]. The authors explain the low AP by ScribbleLens's "really high bounding polygons" [Boillet 2022, Sec. 5.2.2, p. 14]. In page-level HTR, the generic Doc-UFCN gives 9.5 % CER against 25.2 % for the specific one [Boillet 2022, Sec. 6.1.2, p. 16].
- Orli is trained on 147,596 natural handwriting and print pages plus 49,095 synthetic arXiv pages [Kiessling 2026, Sec. 4.1, p. 10]. It scores line F1 0.9938 on OHG and 0.9884 on FCR zero-shot, and 0.8201 on the table-heavy ABP [Kiessling 2026, Table 4, p. 14]. Fine-tuning on ABP leaves detection F1 "essentially unchanged" [Kiessling 2026, Sec. 6, p. 14].

### 2.3 Print or synthetic → handwritten

- docExtractor is trained only on synthetic pages: Wikipedia text rendered with 405 web fonts, plus images, drawings and decorated glyphs [Monnier 2020, Sec. III-A, p. 2]. Off the shelf it scores cBAD 2017 F 0.900 (simple) and 0.812 (complex), and cBAD 2019 F 0.829. After fine-tuning on cBAD it scores 0.963 / 0.914 / 0.925 [Monnier 2020, Tables I–II, p. 4]. Synthetic pre-training followed by fine-tuning on handwriting thus closes a gap of 0.063 to 0.102 F.
- In the same tables, Tesseract 4 run off the shelf scores F 0.459 / 0.398 on cBAD 2017 and 0.491 on cBAD 2019 [Monnier 2020, Tables I–II, p. 4].
- The Kraken stock model ("General segmentation model for print and handwriting") is trained on 11,271 pages from six datasets, including cBAD 2019 (2,582 training pages). It scores P 0.964, R 0.947, F1 0.950 on its own 1,000-page held-out split with kraken's adaptation of the cBAD metric [Kiessling 2026b, Zenodo 22879549, "Training Data" and "Evaluation"]. The card does not give separate scores for printed and handwritten pages.
- PERO's ParseNet is trained on the PERO layout dataset, 683 pages "from handwritten letters to historic printed books and newspapers". It scores baseline F 0.927 on that dataset's 227-page test split [Kodym 2021, Sec. 4.2, p. 10; Table 2, p. 11]. The paper gives no separate scores for printed and handwritten pages.

### 2.4 Few-shot and the ICDAR 2025 FEST competition (U-DIADS-TL)

- U-DIADS-TL has three manuscripts (Latin 2, Latin 14396, Syriaque 341) with 28 pages each. FEST gave participants 3 training and 10 validation pages per manuscript and kept 15 test pages per manuscript private [Zottin 2025, Sec. 2, p. 3].
- The PERO team won with average Line IU 0.961. Its ParseNet was trained on the PERO layout dataset, a mix of printed and handwritten pages. The provided development data "was not used for training", only to tune post-processing [Zottin 2025, Sec. 3 p. 8, Table 2 p. 14].
- The second team, SRCB, pre-trained on DIVA-HisDB, fine-tuned on the target pages and scored Line IU 0.924 [Zottin 2025, Sec. 3 p. 7, Table 2 p. 14]. The fourth team, GPI, used no neural component and scored Line IU 0.856 [Zottin 2025, Sec. 5 and Table 2, p. 14].
- Sterzinger et al. train a UNet++ with a connectivity-aware loss on 3 pages per manuscript. On U-DIADS-TL they report average Line IoU 77.38 against 44.3 for the baseline of Zottin et al. [Sterzinger 2025, Table 4, p. 12]. On DIVA-HisDB baseline detection with 3 pages, they report average F1 95.58, against 95.40 for UNet++ trained on 20 pages [Sterzinger 2025, Table 3, p. 12]. Their test pages and evaluator are not shown to match the FEST private test, so their numbers and the FEST ranking cannot be compared (see Open questions).

### 2.5 This repository's measured result

- Kraken 7.2 `segment -bl` with the stock model, no fine-tuning, on the cBAD 2017 test split (dataset v4). Scored with TranskribusBaseLineEvaluationScheme v0.1.3, dynamic tolerance, no region filter. Track A (simple, 539 pages): P 0.9384, R 0.9712, F 0.9545. Track B (complex, 1010 pages): P 0.8496, R 0.8867, F 0.8677 [this repository, `runs/20261128-experimenter-kraken-cbad2017/metrics.json`; `results/results.csv` rows r-0197, r-0198].
- On Track B the model predicts 64,600 baselines against 88,647 in the ground truth [this repository, `runs/20261128-experimenter-kraken-cbad2017/metrics.json`]. That is fewer lines than the ground truth, the same pattern as the undersegmentation the dataset authors report for their baseline [Grüning 2017, Sec. IV, p. 6].
- **Caveat.** The stock model was trained on cBAD 2019 among other data [Kiessling 2026b, "Training Data"]. Whether cBAD 2019 reuses any cBAD 2017 test page has not been checked, so these scores may be optimistic [this repository, `runs/20261128-experimenter-kraken-cbad2017/notes.md`, "Deviations"]. The run also used dataset v4, while the competition used v3 [same file; Diem 2017 dataset, Zenodo 1491441 and 1208366 descriptions].

## 3. Results tables

**How to read them.** "In-domain" is the score of the same paper and setup on the target, either trained on it or on the easier condition. "Drop" is in-domain minus cross-domain, in the metric's own units, for scores where higher is better. For CER and CER gaps, where lower is better, it is cross-domain minus in-domain, so a positive drop always means the cross-domain result is worse. Rows from different papers are not one experiment: splits, evaluators and line definitions differ.

### Table A: Train on one domain, test on another

| # | Model | Train data | Test data | In-domain score | Cross-domain score | Drop | Metric | Conditions | Source (location) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | docExtractor (U-Net-style network with a ResNet-18 encoder) | synthetic SynDoc pages (font-rendered text) | cBAD 2017 Track A test | 0.963 (fine-tuned on cBAD) | 0.900 (off the shelf) | 0.063 | cBAD F-value | competition evaluator; 539 test images | [Monnier 2020, Table I, p. 4] |
| A2 | docExtractor | synthetic SynDoc | cBAD 2017 Track B test | 0.914 (fine-tuned) | 0.812 (off the shelf) | 0.102 | cBAD F-value | 1010 test images | [Monnier 2020, Table I, p. 4] |
| A3 | docExtractor | synthetic SynDoc | cBAD 2019 test | 0.925 (fine-tuned) | 0.829 (off the shelf) | 0.096 | cBAD F-value | 1511 test images | [Monnier 2020, Table II, p. 4] |
| A4 | ARU-Net | cBAD 2017 train (cross) / Bozen train (in) | Bozen test | 0.9750 | 0.9605 | 0.0145 | cBAD F-value | both handwritten; cBAD-trained model had no Bozen training | [Grüning 2019, Sec. 4.4.1 p. 15; Table 4.2 p. 13] |
| A5 | Orli high-res (ConvNeXtV2-tiny) | composite: 147,596 print + handwriting pages + 49,095 synthetic arXiv pages | cBAD 2019 test | 0.9351 (fine-tuned on cBAD train) | 0.9340 (no cBAD training) | 0.0011 | cBAD F1 (tool `orli test`) | input 1920×1440; whether cBAD pages are in the natural corpus is not stated in the paper | [Kiessling 2026, Table 3, p. 13] |
| A6 | Doc-UFCN generic | 9 historical handwritten collections, labels unified | ScribbleLens test (unseen) | 0.94 (ScribbleLens-trained) | 0.06 | 0.88 | AP@.5 (line polygons) | ScribbleLens labels are wide rectangles; the generic model was trained on thin polygons | [Boillet 2022, Table 5, p. 13; Sec. 3.2.1, p. 7] |
| A7 | Doc-UFCN generic | same | ScribbleLens test | 25.2 (ScribbleLens-trained) | 9.5 | −15.7 (cross is better) | page-level CER % of a fixed HTR | same models as A6, goal-directed metric | [Boillet 2022, Sec. 6.1.2, p. 16] |
| A8 | YOLOv8-l-seg | NorHand-331861 | Bentham test | 81.67 (NorHand-331861 test) | 39.51 | 42.16 | box mAP50:95 | handwritten → handwritten; 1280×1280 input | [Pathirage 2026, Table 2, p. 6] |
| A9 | Hi-SAM (H) | Mix (NorHand-331861, READ 2016, Nuremberg LB 3) | 6 unseen collections, test splits | ≤ 0.56 pp gap (in-domain, any source) | 2.90 pp gap (zero-shot) | 2.34 pp or more | CER gap to GT-box CER, pp | the in-domain bound is over Hi-SAM and YOLO in-domain cells, not this exact row | [Pathirage 2026, Sec. 4.4 p. 8; Table 3 p. 7] |
| A10 | PERO ParseNet | PERO layout dataset (printed + handwritten, 456 train pages) | U-DIADS-TL private test (45 pages) | not reported | 0.961 | not computable | Line IU (FEST evaluator) | no training on U-DIADS-TL; dev pages used only to tune post-processing | [Zottin 2025, Sec. 3 p. 8; Table 2 p. 14] |

- Two rows from the same table give context: Tesseract 4 off the shelf, with no cBAD training, scores 0.459 / 0.398 / 0.491 on Track A / Track B / cBAD 2019 [Monnier 2020, Tables I–II, p. 4]. Tesseract has no in-domain number there, so no drop is given.

### Table B: Simple → complex layout, same system, cBAD 2017 (handwritten archives)

| # | Model | Train data | Test data | Simple (Track A) F | Complex (Track B) F | Drop | Metric | Conditions | Source (location) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B1 | DMRZ (residual U-Net), cBAD 2017 winner | cBAD 2017 train | cBAD 2017 test | 0.971 | 0.859 | 0.112 | cBAD F-value | open resubmission protocol | [Diem 2017, Tables I–II, p. 6] |
| B2 | ARU-Net | cBAD 2017 train | cBAD 2017 test | 0.9781 | 0.9223 | 0.0558 | cBAD F-value, mean of 5 runs | no region information used | [Grüning 2019, Table 4.3, p. 16] |
| B3 | dhSegment | cBAD 2017 train | cBAD 2017 test | 0.92 ± 0.011 | 0.86 ± 0.011 | 0.06 | cBAD F-value | images resized to 10^6 px | [Ares Oliveira 2018, Sec. IV-B and Table II, p. 4] |
| B4 | docExtractor, fine-tuned | SynDoc, then cBAD 2017 train | cBAD 2017 test | 0.963 | 0.914 | 0.049 | cBAD F-value | | [Monnier 2020, Table I, p. 4] |
| B5 | Superpixel clustering (no training) | none | cBAD 2017 test | 0.912 | 0.728 | 0.184 | cBAD F1 | no parameter tuning | [Grüning 2017, Table III, p. 6] |
| B6 | Kraken 7.2 stock `blla.mlmodel` (reproduced) | 11,271 pages from 6 datasets incl. cBAD 2019 (print and handwriting) | cBAD 2017 test, dataset v4 | 0.9545 | 0.8677 | 0.0868 | cBAD F (Transkribus scheme v0.1.3, page-averaged P/R) | no fine-tuning; possible cBAD 2019 / 2017 overlap not checked; v4 not v3 | [this repository, `runs/20261128-experimenter-kraken-cbad2017/metrics.json`, `notes.md`] |

### Table C: Multi-collection pre-training and few-shot adaptation

| # | Model | Train data | Test data | Before | After | Change | Metric | Conditions | Source (location) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Doc-UFCN | READ-Complex only → mix of Balsac, Horae, READ-Simple, READ-Complex, DIVA-HisDB | READ-Complex test split of the authors (27 pages) | 73.16 | 78.30 | +5.14 | pixel F1 % (text-line class) | 384×384 input; the test split is a split of the authors, not the official cBAD test | [Boillet 2020, Table II p. 5; Table IV and Table V p. 6] |
| C2 | Doc-UFCN | READ-Simple only → same mix | READ-Simple test split of the authors (22 pages) | 76.66 | 79.45 | +2.79 | pixel F1 % | same | [Boillet 2020, Tables II and IV, pp. 5–6] |
| C3 | Hi-SAM | Mix → Mix + 10 / + 50 target pages | 6 unseen handwritten collections | 2.90 | 1.69 / 1.19 | −1.21 / −1.71 pp | CER gap to GT boxes, pp | fine-tune at most 300 epochs | [Pathirage 2026, Table 5, p. 9] |
| C4 | YOLOv8-l-seg | Mix → Mix + 10 target pages | NorHand-72702 test | 10.81 | 3.08 | −7.73 | CER % (GT-box CER 1.61) | | [Pathirage 2026, Table 5 and Sec. 4.5, p. 9] |
| C5 | UNet++ | 3 pages per manuscript, BCE-type loss → + connectivity loss → + post-processing | DIVA-HisDB test | 87.65 | 89.79 / 95.58 | +2.14 / +7.93 | baseline F1 %, average of CB55, CSG18, CSG863 | images downsampled by 3; 20-page UNet++ scores 95.40 | [Sterzinger 2025, Table 3, p. 12] |

## 4. Datasets that mix printed and handwritten content, and how they label it

| Dataset | Content | What is labelled | Printed vs handwritten label? | Size | Source (location) |
| --- | --- | --- | --- | --- | --- |
| PERO layout dataset | handwritten letters to printed books and newspapers; parts taken from cBAD, IMPACT, BADAM | text blocks, line polygons, baselines | not stated in the paper | 683 images (456 train, 227 test) | [Kodym 2021, Sec. 4.2, p. 10] |
| NAF (National Archives Forms) | historical forms, late 1800s to early 1900s | boxes for "pre-printed text" and "input text" (handwritten, stamped or typed), plus label-value links | yes, two classes | full: 682 / 59 / 63 images, 46,620 pre-printed and 14,977 input-text boxes (sums of Table I) | [Davis 2019, Sec. I p. 1; Sec. VIII, Table I, p. 5] |
| Kölsch et al. annotations dataset | historic German prints with handwritten comments, underlines and interlinear notes | pixel classes "handwritten annotation" and background; printed text counts as background | handwriting only | 50 images (40 train, 10 test) | [Kölsch 2018, Abstract p. 1; Sec. III, p. 3] |
| SignaTR6K | crops of legal documents with overlapping signatures, handwriting and print | pixel classes handwritten, printed, background, plus an overlap class for pixels that are both | yes, with overlap | 200 annotated crops, augmented to 5169 / 530 / 558 | [Gholamian 2023, Sec. 1 p. 2; Sec. 4.2 p. 4] |
| TextBite | Czech periodicals, books and handwritten records | logical text segments (COCO-style) | page-level only: 7,346 printed and 1,103 handwritten pages | 8,449 pages, 78,863 segments; test 964 pages (185 handwritten) | [Kostelník 2025, Sec. 3, p. 5] |
| Kraken stock model training mix | six datasets, including cBAD 2019 | regions and baselines; "region and line types ... merged into single classes" | no | 13,271 pages | [Kiessling 2026b, Zenodo 22879549, "Training Data"] |
| Orli composite corpus | handwriting and print from many sources, plus synthetic arXiv pages | baselines and reading order | not per page in the paper; the constituent list is in the software distribution | 196,691 train pages | [Kiessling 2026, Sec. 4.1 and Table 1, p. 10] |

- None of the line or baseline papers read here reports scores separately for printed and handwritten pages of a mixed test set.

## 5. Methods that help

- **Pre-training on many collections.** Mixing five historical datasets improved Doc-UFCN most on the READ subsets (Table C, C1–C2) [Boillet 2020, Sec. V-C, p. 6]. Training YOLO on a mix of three handwritten sources cut its average out-of-domain CER gap from 9.65 / 19.99 / 14.85 pp to 4.36 pp [Pathirage 2026, Sec. 4.4, p. 8]. Broad print-plus-handwriting training is behind both the FEST winner and Orli's zero-shot cBAD 2019 result (Table A, A5 and A10).
- **Unifying line annotations across collections.** The authors report that training on normalised labels improves Doc-UFCN line-level AP "sometimes by a considerable margin": +33 points on Balsac and +37 on Bozen. The text does not name the AP column, and the closest Table 5 column, AP@[.5,.95], gives +32 and +38 [Boillet 2022, Sec. 5.2.3 p. 14; Table 5 p. 13].
- **Synthetic pages.** Font-rendered synthetic training alone gives cBAD F 0.812–0.900 with no real training data, and serves as initialisation for fine-tuning (Table A, A1–A3) [Monnier 2020, Tables I–II, p. 4]. No source read here tests synthetic handwriting specifically for line detection (see Open questions).
- **Few-shot adaptation.** Ten target pages remove most of the zero-shot gap; 50 pages give only a marginal further gain (Table C, C3–C4) [Pathirage 2026, Sec. 4.5, p. 9]. Few-shot from COCO weights alone is unstable: the YOLO average gap is 20.23 pp with 10 pages [Pathirage 2026, Table 5 and Sec. 5.3, pp. 9–10]. On the Bozen collection, the authors' RU-Net reaches mean F 0.963 with 30 training pages (scale and affine augmentation) against 0.975 with all 350 [Grüning 2019, Sec. 4.1, p. 13].
- **Topology-aware losses.** A connectivity-aware loss "explicitly penalizes structural errors like line fragmentation and unintended line merges" [Sterzinger 2025, Abstract, p. 1]. It adds 2.14 F1 points on DIVA-HisDB with 3 pages (Table C, C5) [Sterzinger 2025, Table 3, p. 12].
- **Layout-aware post-processing.** PERO's merging of adjacent lines within text blocks raised cBAD 2019 F from 0.879 to 0.886. Multi-orientation processing raised it further to 0.902 [Kodym 2021, Sec. 4.1, pp. 9–10; Table 1, p. 10].

## 6. Tools and code

| Tool | Repository | Licence (as read) | What it offers here | Source |
| --- | --- | --- | --- | --- |
| kraken (BLLA segmenter, `segment -bl`, `ketos segtest`) | https://github.com/mittagessen/kraken | Apache-2.0 (GitHub API) | stock print+handwriting baseline model; fine-tuning; the region and line segmenter is described in [Kiessling 2020] | [Kiessling 2026b]; [Kiessling 2020, abstract]; GitHub API 2026-11-29 |
| kraken stock model `blla.mlmodel` | https://zenodo.org/records/22879549 | Apache-2.0 (Zenodo record) | model used in this repository's run; split lists `train.lst`, `val.lst`, `test.lst` | [Kiessling 2026b] |
| Orli | https://github.com/mittagessen/orli | Apache-2.0 (GitHub API) | joint line detection and reading order | [Kiessling 2026, Abstract p. 1]; GitHub API |
| PERO-OCR (ParseNet layout) | https://github.com/DCGM/pero-ocr | BSD-3-Clause (GitHub API) | layout model trained on print and handwriting; the repository is the PERO-OCR project and is not linked in [Kodym 2021] | GitHub API 2026-11-29 |
| PERO layout dataset | https://www.fit.vut.cz/person/ikodym/pero_layout.zip | not checked | mixed printed and handwritten dataset | [Kodym 2021, footnote 2, p. 10] |
| ARU-Net | https://github.com/TobiasGruening/ARU-Net | GPL-2.0 (GitHub API) | baseline detector, cBAD 2017 reference | GitHub API 2026-11-29 |
| dhSegment | https://github.com/dhlab-epfl/dhSegment | GPL-3.0 (GitHub API) | generic pixel-labelling baseline detector | [Ares Oliveira 2018, footnote 1, p. 1]; GitHub API |
| Doc-UFCN | https://gitlab.teklia.com/dla/doc-ufcn | BSD-3-Clause (GitLab API) | line segmentation, multi-dataset pre-training | GitLab API 2026-11-29 |
| docExtractor | https://github.com/monniert/docExtractor | MIT (GitHub API) | synthetic SynDoc generator and line/illustration extractor | GitHub API 2026-11-29 |
| few-shot-tl-seg (Sterzinger et al.) | https://github.com/RafaelSterzinger/few-shot-tl-seg (redirect from the URL in the paper) | none declared (GitHub API `license: null`) | UNet++ with connectivity loss | [Sterzinger 2025, Abstract p. 1]; GitHub API |
| Generalize_Text-line_Segmentation | https://github.com/LTU-Machine-Learning/Generalize_Text-line_Segmentation | none declared at the root (GitHub API `license: null`) | Hi-SAM / YOLO cross-collection study code | GitHub API 2026-11-29 |
| NAF dataset / form parser | https://github.com/herobd/NAF_dataset, https://github.com/herobd/Visual-Template-Free-Form-Parsing | NOASSERTION / GPL-3.0 (GitHub API) | printed vs input-text detection on forms | [Davis 2019, Sec. I, p. 1]; GitHub API |
| TranskribusBaseLineEvaluationScheme v0.1.3 | used through a prebuilt jar | not checked in this section | cBAD evaluator used by this repository | [this repository, `runs/20261128-experimenter-kraken-cbad2017/command.txt`] |

## 7. Open questions

- **No clean printed→handwritten line experiment.** No source read here trains a line or baseline detector on real printed pages only and tests it on real handwritten pages, or the reverse, with an in-domain number from the same setup. The closest results are docExtractor (synthetic fonts → handwritten) and the mixed-corpus models (Kraken stock model, PERO, Orli).
- **Mixed corpora are never scored by type.** The Kraken stock model card, the PERO layout dataset and Orli give no separate printed and handwritten scores. Splitting the Kraken held-out `test.lst` by source dataset would give that number.
- **Overlap between cBAD 2019 and cBAD 2017.** cBAD 2017 has 9 archives and cBAD 2019 has 7 [Diem 2017 dataset, Zenodo 1208366; Diem 2019 dataset, Zenodo 3568023]. Whether any cBAD 2017 test page appears in cBAD 2019, and so in the Kraken stock model's training split, has not been checked. Comparing image hashes of the cBAD 2017 test pages with the stock model's `train.lst` would settle the caveat on Table B, row B6.
- **Ground-truth count.** Our run counts 88,647 Track B baselines on v4 [this repository, `metrics.json`]. The dataset paper prints 88,962 [Grüning 2017, Table III, p. 6]. The cause (v3 vs v4, or the converter) is not known.
- **cBAD 2019 report not open.** Only the abstract of Diem 2019 was read. Per-collection results and whether the cBAD 2017 winner was retrained for cBAD 2019 are not checked; the competition numbers above are as quoted by [Monnier 2020, Table II].
- **The Kraken 2020 and kraken v5 papers were not read.** Only the 2020 abstract was available, and the HAL PDF of the v5 paper was behind a bot check. Any cross-collection numbers in them are not included.
- **FEST vs Sterzinger.** Sterzinger et al. report Line IoU 77.38 on U-DIADS-TL and call it state of the art [Sterzinger 2025, Table 4, p. 12]. FEST reports Line IU 0.961 for PERO on a private 15-page-per-manuscript test [Zottin 2025, Sec. 2 p. 3, Table 2 p. 14]. Whether the two use the same test pages and Line IU implementation is not stated.
- **Metric choice changes the verdict.** In Table A, row A6 vs A7, the same generic model loses on AP@.5 and wins on CER. Which metric should be the reference for cross-domain claims in this report is open.
- **Synthetic handwriting.** No source read here measures synthetic handwriting, as opposed to synthetic print, for line or baseline detection.

## 8. References

1. **[Grüning 2017]** T. Grüning, R. Labahn, M. Diem, F. Kleber, S. Fiel. "READ-BAD: A New Dataset and Evaluation Scheme for Baseline Detection in Archival Documents." arXiv:1705.03311v2 (2017); published at DAS 2018, DOI 10.1109/DAS.2018.38. https://arxiv.org/abs/1705.03311v2. Full text read (arXiv v2).
2. **[Diem 2017]** M. Diem, F. Kleber, S. Fiel, T. Grüning, B. Gatos. "cBAD: ICDAR2017 Competition on Baseline Detection." ICDAR 2017, pp. 1355–1360, DOI 10.1109/ICDAR.2017.222. Full text read from the open repository copy: https://repositum.tuwien.at/bitstream/20.500.12708/881/2/Diem%20Markus%20-%202017%20-%20cBAD%20ICDAR2017%20Competition%20on%20Baseline%20Detection.pdf. **[Diem 2017 dataset]**: Zenodo records 1208366 (v3, competition version) and 1491441 (v4), CC BY-SA 4.0, https://doi.org/10.5281/zenodo.1491441; only the record descriptions were read.
3. **[Diem 2019]** M. Diem, F. Kleber, R. Sablatnig, B. Gatos. "cBAD: ICDAR2019 Competition on Baseline Detection." ICDAR 2019, pp. 1494–1498, DOI 10.1109/ICDAR.2019.00240. **Full text not open; only the abstract (via the Semantic Scholar API) was used.** **[Diem 2019 dataset]**: Zenodo 3568023, CC BY 4.0, https://doi.org/10.5281/zenodo.3568023; only the record description was read.
4. **[Grüning 2019]** T. Grüning, G. Leifert, T. Strauß, J. Michael, R. Labahn. "A Two-Stage Method for Text Line Detection in Historical Documents." IJDAR (2019), DOI 10.1007/s10032-019-00332-1. https://arxiv.org/abs/1802.03345v2. Full text read (arXiv v2; page numbers are those of the arXiv PDF).
5. **[Ares Oliveira 2018]** S. Ares Oliveira, B. Seguin, F. Kaplan. "dhSegment: A Generic Deep-Learning Approach for Document Segmentation." ICFHR 2018, DOI 10.1109/ICFHR-2018.2018.00011. https://arxiv.org/abs/1804.10371v2. Full text read.
6. **[Boillet 2020]** M. Boillet, C. Kermorvant, T. Paquet. "Multiple Document Datasets Pre-training Improves Text Line Detection With Deep Neural Networks." ICPR 2020, DOI 10.1109/ICPR48806.2021.9412447. https://arxiv.org/abs/2012.14163v2. Full text read.
7. **[Boillet 2022]** M. Boillet, C. Kermorvant, T. Paquet. "Robust Text Line Detection in Historical Documents: Learning and Evaluation Methods." IJDAR (2022), DOI 10.1007/s10032-022-00395-7. https://arxiv.org/abs/2203.12346v2. Full text read.
8. **[Monnier 2020]** T. Monnier, M. Aubry. "docExtractor: An off-the-shelf historical document element extraction." ICFHR 2020, DOI 10.1109/ICFHR2020.2020.00027. https://arxiv.org/abs/2012.08191v1. Full text read.
9. **[Kodym 2021]** O. Kodym, M. Hradiš. "Page Layout Analysis System for Unconstrained Historic Documents." ICDAR 2021, LNCS, DOI 10.1007/978-3-030-86331-9_32. https://arxiv.org/abs/2102.11838v1. Full text read (arXiv v1).
10. **[Kiessling 2020]** B. Kiessling. "A Modular Region and Text Line Layout Analysis System." ICFHR 2020, pp. 313–318, DOI 10.1109/ICFHR2020.2020.00064. **Only the abstract (Semantic Scholar API) was read; no number from it is used.**
11. **[Kiessling 2026b]** B. Kiessling. "General segmentation model for print and handwriting" (kraken BLLA base model card). Zenodo record 22879549, published 2026-09-21, Apache-2.0. https://zenodo.org/records/22879549. Model card read through the Zenodo API.
12. **[Kiessling 2026]** B. Kiessling. "End-to-End Text Line Detection and Ordering" (Orli). arXiv:2606.04166v1 (2026). https://arxiv.org/abs/2606.04166v1. Full text read.
13. **[Zottin 2025]** S. Zottin, A. De Nardin, G. Branca, C. Piciarelli, G. L. Foresti. "ICDAR 2025 Competition on FEw-Shot Text line segmentation of ancient handwritten documents (FEST)." ICDAR 2025, LNCS 16027, DOI 10.1007/978-3-032-04630-7_34. https://arxiv.org/abs/2509.12965v1. Full text read.
14. **[Sterzinger 2025]** R. Sterzinger, T. Lin, R. Sablatnig. "Few-Shot Connectivity-Aware Text Line Segmentation in Historical Documents." Pattern Recognition and Computer Vision (ACPR 2025), LNCS, DOI 10.1007/978-981-95-4395-3_8. https://arxiv.org/abs/2508.19162v1. Full text read.
15. **[Pathirage 2026]** G. H. Pathirage, S. M. Unter, S. Corbillé, E. H. Barney Smith. "Generalization of Text Line Segmentation for HTR in Historical Documents." arXiv:2611.24726v1 (2026); the comments field says HIP 2026 workshop. https://arxiv.org/abs/2611.24726v1. Full text read.
16. **[Davis 2019]** B. Davis, B. Morse, S. Cohen, B. Price, C. Tensmeyer. "Deep Visual Template-Free Form Parsing." ICDAR 2019, DOI 10.1109/ICDAR.2019.00030. https://arxiv.org/abs/1909.02576v2. Full text read.
17. **[Kölsch 2018]** A. Kölsch, A. Mishra, S. Varshneya, M. Liwicki (v1 author list; v2 adds M. Z. Afzal). "Recognizing Challenging Handwritten Annotations with Fully Convolutional Networks." ICFHR 2018, DOI 10.1109/ICFHR-2018.2018.00014. https://arxiv.org/abs/1804.00236v1. Full text read (v1).
18. **[Gholamian 2023]** S. Gholamian, A. Vahdat. "Handwritten and Printed Text Segmentation: A Signature Case Study." ICCV 2023, DOI 10.1109/ICCV51070.2023.00060. https://arxiv.org/abs/2307.07887v3. Abstract, Sec. 1 and Sec. 3 read.
19. **[Kostelník 2025]** M. Kostelník, K. Beneš, M. Hradiš. "TextBite: A Historical Czech Document Dataset for Logical Page Segmentation." ICDAR 2025 Workshops, LNCS, DOI 10.1007/978-3-032-09368-4_8. https://arxiv.org/abs/2503.16664v1. Sections 3–5 read.
20. **[this repository]** DLA-Lab, experiment E-B3-02: kraken 7.2 stock baseline model on cBAD 2017 test. `runs/20261128-experimenter-kraken-cbad2017/` (`metrics.json`, `notes.md`, `command.txt`); `results/results.csv` rows r-0197 and r-0198 (kind `reproduced`).
