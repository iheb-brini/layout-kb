# Sources

One line per number on the slides, with the paper and the location in it. Every number was taken
from the research sections in `research/domain-transfer/sections/`, which give the full citation,
URL and whether the full text or only the abstract was read. Numbers are as reported by the authors.
The exceptions are marked **measured**: they come from this repository’s own DGX runs.

Numbers added with the figure slides come partly from the fact sheets in `figures/manifest-*.md`,
written by the agents that gathered the figures. Those are marked **read once** or **counted once**:
no second pass has re-opened them.

Checked: 12 headline claims were re-opened against the papers by an independent pass
(`research/domain-transfer/verification.md`); they are marked ✓ below.

Abbreviations: Tab. = table, Sec. = section, App. = appendix.

## Reference keys

| Key | Reference | Identifier |
| --- | --- | --- |
| Pfitzmann22 | Pfitzmann et al., “DocLayNet: A Large Human-Annotated Dataset for Document-Layout Analysis”, KDD 2022 | arXiv 2206.01062 |
| Cheng23 | Cheng et al., “M6Doc”, CVPR 2023 | arXiv 2305.08719 |
| Tewes25 | Tewes et al., “SFDLA: Source-Free Document Layout Analysis”, ICDAR 2025 | arXiv 2503.18742 |
| Shen20 | Shen, Zhang, Dell, “A Large Dataset of Historical Japanese Documents with Complex Layouts” (HJDataset), CVPRW 2020 | arXiv 2004.08686 |
| Schultze24 | Schultze et al., “Chronicling Germany” | arXiv 2401.16845 (v4, 2025) |
| Toselli21 | Toselli, Wu, Smith, “Digital Editions as Distant Supervision for Layout Analysis of Printed Books”, ICDAR 2021 | arXiv 2112.12703 |
| Zhao24 | Zhao et al., “DocLayout-YOLO”, 2024 | arXiv 2410.12628 |
| Livathinos25 | Livathinos et al., “Advanced Layout Analysis Models for Docling”, 2025 | arXiv 2509.11720 |
| Grüning19 | Grüning et al., “A Two-Stage Method for Text Line Detection in Historical Documents” (ARU-Net), IJDAR 2019 | arXiv 1802.03345 |
| Diem17 | Diem et al., “cBAD: ICDAR2017 Competition on Baseline Detection”, ICDAR 2017 | doi 10.1109/ICDAR.2017.222 |
| Monnier20 | Monnier, Aubry, “docExtractor”, ICFHR 2020 | arXiv 2012.08191 |
| Boillet22 | Boillet, Kermorvant, Paquet, “Robust Text Line Detection in Historical Documents”, IJDAR 2022 | arXiv 2203.12346 |
| Zottin25 | Zottin et al., “ICDAR 2025 Competition on FEw-Shot Text line segmentation” (FEST) | arXiv 2509.12965 |
| Kiessling26 | Kiessling, “End-to-End Text Line Detection and Ordering” (Orli), 2026 | arXiv 2606.04166 |
| Sterzinger25 | Sterzinger, Lin, Sablatnig, “Few-Shot Connectivity-Aware Text Line Segmentation”, ACPR 2025 | arXiv 2508.19162 |
| Nath25 | Nath et al., “IndicDLP”, ICDAR 2025 | arXiv 2512.20236 |
| Li26 | Li et al., “MDPBench”, 2026 | arXiv 2603.28130 |
| Xu21 | Xu et al., “LayoutXLM”, 2021 | arXiv 2104.08836 |
| Kastanas23 | Kastanas, Tan, He, “Document AI: A Comparative Study …”, 2023 | arXiv 2308.15517 |
| Ouyang25 | Ouyang et al., “OmniDocBench”, CVPR 2025 | arXiv 2412.07626 |
| Liu25 | Liu, Li, Wei, “XY-Cut++”, 2025 | arXiv 2504.10258 |
| Wang21 | Wang et al., “LayoutReader”, EMNLP 2021 | arXiv 2108.11591 |
| Auer23 | Auer et al., “ICDAR 2023 Competition on Robust Layout Segmentation in Corporate Documents” | arXiv 2305.14962 |
| Lee20 | Lee et al., “The Newspaper Navigator Dataset”, CIKM 2020 | arXiv 2005.01583 |
| Smock23 | Smock, Pesala, Abraham, “Aligning Benchmark Datasets for Table Structure Recognition”, ICDAR 2023 | arXiv 2303.00716 |
| GloSAT | GloSAT repository README (numbers not read from the paper) | see `sections/layout-structure.md` |
| Chen24 | Chen et al., “RoDLA: Benchmarking the Robustness of Document Layout Analysis Models”, CVPR 2024 | arXiv 2403.14442 |
| PureDoc26 | Li et al., “PureDocBench”, 2026 | arXiv 2605.07492 |
| Du25 | Du et al., “DocPTBench”, 2025 | arXiv 2511.18434 |
| Cui26 | Cui et al., “RT-DocLayout”, 2026 | arXiv 2606.23344 |
| Zhao26 | Zhao et al., DocLayout-YOLO (2026 paper); figures only | arXiv 2610.28171 |
| LiK20 | Li et al., “Cross-Domain Document Object Detection”, CVPR 2020; read once for the adaptation slide | arXiv 2003.13197 |
| Kodym21 | Kodym, Hradiš, “Page Layout Analysis System for Unconstrained Historic Documents” (PERO), ICDAR 2021; read once | arXiv 2102.11838 |
| Kiessling19 | Kiessling, Stökl Ben Ezra, Miller, “BADAM”, HIP 2019 | arXiv 1907.04041 |
| Smock22 | Smock, Pesala, Abraham, “PubTables-1M”, CVPR 2022; figure only | arXiv 2110.00061 |
| Zhou26 | Zhou et al., “Real5-OmniDocBench”, 2026 | arXiv 2603.04205 |
| Groleau22 | Groleau et al., “Augraphy”, 2022 | arXiv 2208.14558 |
| Kefali25 | Kefali et al., “SDADDS-Guelma”, dataset record | doi 10.5281/zenodo.10896124 |
| Souibgui20, Souibgui22 | Souibgui et al., DE-GAN (2020) and DocEnTr (ICPR 2022); abstracts only | arXiv 2010.08764, 2201.10252 |
| Garz12, Rabaev13 | binarisation-free line segmentation; abstracts only | see `sections/degradation-restoration.md` |

## Per slide

### 1 cover
- 93 → 30 mAP, PubLayNet-trained Mask R-CNN on PubLayNet and DocLayNet: Pfitzmann22 Tab. 5 ✓
- 0.988 → 0.595 BLEU-4, LayoutReader-type model, single against three columns: Liu25 Tab. 5
- 95.4 → 1.6 mAP, DINO clean against paper texture level 3: Chen24 Tab. 11 ✓

### 2 axes
- Reference counts per section (17, 20, 20, 18, 20): the reference lists of the five section files.
- “5 to 74 classes”: PubLayNet 5 classes, M6Doc 74 classes (`sections/historical-modern-industry.md` §1).

### 3 reading
- No numbers.

### 4 answer
- Repeats numbers from the cross-dataset, labels, boxes-reading, reading-order, degradation, restoration and what-helps slides.

### 5 pages-modern
- 84.32 → 18.72 mAP50, trained on DocLayNet Scientific, tested on Scientific and Financial: Tewes25 Tab. 1 ✓
- Test pages per category (financial 1,755, scientific 943, manuals 802, laws 784, patents 442, tenders 273): counted in DocLayNet `COCO/test.json`, field `doc_category` (`figures/manifest-domains.md`, fact sheet 5). **Counted once, by the agent that gathered the figures.**
- 11 classes: DocLayNet `COCO/test.json`, field `categories`.
- Images: four DocLayNet test pages with ground truth drawn (see README, Images).

### 6 pages-three-worlds
- Class counts 5 / 11 / 27 / 74: category lists of PubLayNet, DocLayNet and D4LA, and Cheng23 Sec. 3 (`figures/manifest-domains.md`, fact sheet 5).
- “Captions are labelled text” and “labelled as lists, not as a table”: read from the ground truth drawn on the two pages.
- Images: PubLayNet page, D4LA page, LayoutParser Fig. 4.

### 7 cross-dataset
- PubLayNet → DocLayNet 93 / 30; DocLayNet → PubLayNet 78 / 59 (Mask R-CNN R50, common labels): Pfitzmann22 Tab. 5 ✓
- PubLayNet → M6Doc 94.49 / 12.43; M6Doc → PubLayNet 64.81 / 62.94 (TransDLANet): Cheng23 App. C Tab. 5 ✓
- DocLayNet → M6Doc 71.37 / 16.20; M6Doc → DocLayNet 69.96 / 13.45: Cheng23 App. C Tab. 6
- “63 to 82 points”, “2 to 19 points”, “about 55 points”: differences of the pairs above.

### 8 categories
- Scientific → Financial 84.32 / 18.72; Financial → Scientific 53.32 / 38.74 (mAP50, Faster R-CNN): Tewes25 Tab. 1 ✓
- Scientific training loses 42.08–65.60, Financial training loses 7.39–14.58: Tewes25 Tab. 1 (the check corrected the smallest drop to 7.39)
- HJDataset main pages 81.991; index pages 9.411; 1939 directory 38.959 (zero-shot): Shen20 Tabs. 3–5 (✓ for 38.959 only)
- Chronicling Germany in- against out-of-distribution, table 0.90 / 0.67, header 0.80 / 0.40 (pixel F1): Schultze24 Tab. 9 (Tab. 10 in the numbering used by `sections/layout-structure.md`)
- PubLayNet detector “failed to find any regions” on German printed books: Toselli21 Sec. 5.1
- Title range “7 to 72”: smallest 7.39 (Tewes25 Tab. 1), largest 81.991 − 9.411 = 72.58 (Shen20).
- “We ran it on two of them: 6 to 12 mAP”: **measured**, see historical-measured.

### 9 labels
- 72 mAP with 11 classes, 78 with 5: Pfitzmann22 Tab. 3 ✓
- Page-wise split 84 against document-wise 72: Pfitzmann22 Tab. 4
- Heron 0.699 on DocLayNet test, 0.776 on the filtered “Canonical DocLayNet”: Livathinos25 Tab. 3
- Picture 40.1, Table 39.2, Text 45.8, Title 3.6, Page-header 0.8 (DocLayNet → M6Doc): Cheng23 App. C Tab. 6

### 10 measured
- **Measured:** DocLayout-YOLO 78.35 (val), 76.28 (test); heron 68.90 (test); Aryn Deformable DETR 74.43 (test); Title AP 35.07 (heron) and 82.91 (DocLayout-YOLO): `runs/20261128-experimenter-*-doclaynet/metrics*.json`, rows r-0189 to r-0196 of `results/results.csv`.
- Printed 79.7 (DocLayNet val): Zhao24 Tab. 2 and Sec. 5.1. Printed 69.9: Livathinos25 Tab. 3.

### 11 historical-measured
All **measured**, experiment E-B7-03, COCO mAP in percent (pycocotools, default parameters), “mapped” view unless stated. One file per run: `runs/<run>/metrics.json`.
- Released weights on HORAE-LSv2 test (109 pages): DocLayout-YOLO 6.50, Aryn Deformable DETR 6.82, PaddleOCR-VL layout stage 7.60, Docling heron 11.96 (`runs/20261128-experimenter-*-horae-lsv2-zeroshot`).
- Released weights on TextBite test (964 pages): Aryn 8.07, DocLayout-YOLO 10.19, heron 10.58 (`runs/20261128-experimenter-*-textbite-zeroshot`). The PaddleOCR-VL run was stopped and has no score.
- DocLayout-YOLO fine-tuned from the DocLayNet weights, HORAE-LSv2: 10 pages 24.08 / 38.71 / 30.48 (mean 31.09); 50 pages 46.68 / 49.88 / 45.79 (mean 47.45); all 378 pages 60.38 (`runs/20261128-experimenter-doclayout-yolo-ft-doclaynet-horae-lsv2-*`).
- Same on TextBite: 10 pages 23.78 / 29.22 / 25.24 (mean 26.08); 50 pages 40.57 / 38.21 / 43.82 (mean 40.87); all 6,485 pages 61.94 (`runs/2026112*-experimenter-doclayout-yolo-ft-doclaynet-textbite-*`).
- Single-class scores of the released weights: HORAE-LSv2 “agnostic-blocks” view 4.60 to 13.22; TextBite “agnostic” view 9.73 to 13.60 (same metrics files).
- Per class on HORAE-LSv2, released weights: text 30.02 to 35.25 AP; rubrication at most 0.55; miniature at most 3.00.
- 69 to 76 on DocLayNet: the `measured` slide (heron 68.90, Aryn 74.43, DocLayout-YOLO 76.28).
- The class mapping is ours: `experiments/E-B7-03/mapping_horae-lsv2.json`, `mapping_textbite.json`.

### 12 synthetic-pretraining
- About 2,800 M6Doc pages as element source; DocSynth-300K: Zhao24 Sec. 3.1–3.2 (`figures/manifest-domains.md`, fact sheet 1).
- 76.7 → 79.3 mAP on DocLayNet with pre-training: Zhao24 Tab. 1 (also on the what-helps slide).
- Images: Zhao26 Figs. 2 and 3. The figures are from the 2026 paper, the numbers from the 2024 paper.

### 13 adaptation-methods
- SFDLA steps: Tewes25 Sec. 4, Algorithm 1; 36.15 → 40.36 mAP50, oracle 70.85: Tewes25 Tab. 2.
- Adversarial alignment steps: LiK20 Sec. 4.1–4.5; Legal → PubMed 64.9 → 70.7 mAP@0.5: LiK20 Tab. 2; target-trained 86.1: LiK20 Tab. 5. **Read once** (`figures/manifest-domains.md`, fact sheet 3); LiK20 is not in the research sections.
- No image: both flows are drawn in HTML from the fact sheets.

### 14 pages-cbad
- 32 and 173 baselines: counted in the pages’ PAGE XML (`figures/manifest-lines.md`).
- 201 predicted baselines for 293 in the ground truth, page F 0.8752 (P 0.9065, R 0.8459): **measured**, `runs/20261128-experimenter-kraken-cbad2017/eval/complex.txt`.
- Images: three cBAD 2017 pages with overlays.

### 15 handwriting
- ARU-Net 0.9781 / 0.9223: Grüning19 Tab. 4.3
- DMRZ 0.971 / 0.859: Diem17 Tabs. I–II
- docExtractor off the shelf 0.900 / 0.812, fine-tuned 0.963 / 0.914: Monnier20 Tabs. I–II ✓
- **Measured:** Kraken default model 0.9545 / 0.8677: `runs/20261128-experimenter-kraken-cbad2017/metrics.json`. Caveats from its `notes.md`: model partly trained on cBAD 2019; dataset v4, not v3.
- Track sizes 539 and 1,010 pages: file index of the cBAD 2017 v4 archive (`experiments/E-B3-02/README.md`).

### 16 line-architectures
- ARU-Net description: the redrawn figure, after Grüning19 Figs. 3.2–3.4; cBAD 2017 F 0.9781 / 0.9223: Grüning19 Tab. 4.3.
- Orli description: Kiessling26 Fig. 1; cBAD 2019 F1 0.9340 with no cBAD training: Kiessling26 Tab. 3; training corpus 147,596 + 49,095 pages: Kiessling26 Sec. 4.1.
- Images: ARU-Net redrawn, Orli Fig. 1 (HAL copy).

### 17 conventions
- Doc-UFCN on ScribbleLens, AP@.5 0.94 (collection-trained) against 0.06 (generic); page CER 25.2 % against 9.5 %: Boillet22 Tab. 5 and Sec. 6.1.2
- PERO, Line IU 0.961 without training on target pages: Zottin25 Sec. 3 and Tab. 2
- Orli, cBAD 2019 F1 0.9340 with no cBAD training: Kiessling26 Tab. 3
- Three pages plus a connectivity-aware loss, DIVA-HisDB baseline F1 87.65 → 89.79: Sterzinger25 Tab. 3

### 18 diva-measured
All **measured**, experiment E-B7-04: `runs/20261129-experimenter-e-b7-04-*/metrics.json` and `runs/20261129-experimenter-e-b7-04-summary/table.md`. DIVA-HisDB, 10 test pages and 20 training pages per manuscript.
- Kraken 7.2 baseline F, every predicted line counted (`lines.test.all.F`), CB55 / CSG18 / CSG863: default model 0.5638 / 0.5083 / 0.7208; 3 pages, mean of three draws, 0.9492 / 0.8740 / 0.6979 (draws 0.9714, 0.9096, 0.9665; 0.9116, 0.9027, 0.8077; 0.7123, 0.6887, 0.6928); 10 pages 0.9882 / 0.9543 / 0.9410; 20 pages 0.9844 / 0.9510 / 0.9600.
- Default model, same view: recall 0.9988 / 0.9468 / 0.9884, precision 0.3928 / 0.3474 / 0.5673.
- Region mean IU, official DIVA evaluator, average over test pages: U-Net 3 pages 0.9373 / 0.8783 / 0.7648; U-Net 20 pages 0.9504 / 0.8852 / 0.8639; Kraken 20 pages 0.6394 / 0.6751 / 0.5986.
- Note: lines inside the ground-truth main-text region only (`lines.test.region_filtered.F`): default model 0.9699 / 0.7165 / 0.7986; 3 pages 0.9787 / 0.8974 / 0.7551 (mean 0.877). 87.65 **reported**: Sterzinger25 Tab. 3, three pages, protocol not the same.
- “Fragmented region polygons”: the run summary’s notes, stated there as probable, not tested.

### 19 fest-pero
- Line IU 0.961 with no training on the target pages; development pages used only for post-processing parameters: Zottin25 Sec. 3 and Tab. 2.
- PERO layout dataset, 683 pages of print and handwriting: Kodym21 Sec. 4.2. **Read once** (`figures/manifest-lines.md`, fact sheet 2).
- Image: Zottin25 Fig. 5.

### 20 pages-scripts
- IndicDLP: 121,198 pages, 42 labels, 12 domains, 11 Indic languages plus English: Nath25 Tab. 1 and Sec. 1.
- Note: BADAM 0.924 against cBAD 2017 simple 0.954 with the same detector: Kiessling19 Tab. 1 (`sections/languages-scripts.md`).
- Images: IndicDLP Fig. 1 (top half), BADAM page, VML-MOC page.

### 21 languages
- Hindi 0.45 / 0.18, Tamil 0.49 / 0.18, English 0.39 / 0.18, Gujarati 0.42 / 0.19, Marathi 0.55 / 0.27, Assamese 0.55 / 0.26; all-language model 0.50 on English: Nath25 Tab. 5 (✓ for the Hindi, Marathi and all-language values; the table prints “mAP” without its IoU range)

### 22 boxes-reading
- MinerU-2.5-VLM PageIoU 84.8 / 89.2 / 87.2 / 88.8 and overall score 78.4 / 1.3 / 9.0 / 8.6 (English / Arabic / Hindi / Russian): Li26 Tabs. 2 and 4 ✓
- Two-column Arabic pages read left to right: Li26 Sec. 4.1, Fig. 7
- LayoutXLM-large 0.9161 → 0.6896; XLM-R-base 0.8774 → 0.4144 (Chinese SER F1): Xu21 Tabs. 2–3
- Translation into English made results worse in seven languages: Kastanas23 Tab. 4

### 23 arabic-order
- Two-column Arabic pages read left to right by parsers: Li26 Sec. 4.1 and Fig. 7.
- Image: Li26 Fig. 7.

### 24 pages-newspaper-table
- Pixel F1 0.90 → 0.67 (tables) and 0.80 → 0.40 (headers), in-distribution against five other newspapers: Schultze24 Tab. 9.
- GloSAT table detection F1 0.98, cell weighted F1 0.39 with post-processing (0.05 without): GloSAT README.
- 239 cells: counted in the page’s ground-truth XML (`figures/manifest-scripts-structure.md`).
- Images: Schultze24 Fig. 5, GloSAT page with cells drawn.

### 25 reading-order
- LayoutReader-type 0.988 / 0.595; XY-cut 0.895 / 0.702; XY-Cut++ 0.993 / 0.967 (BLEU-4, single / three-column): Liu25 Tab. 5
- Qwen2-VL-72B 0.066 / 0.145 / 0.204 / 0.394; GPT-4o 0.109 / 0.204 / 0.254 / 0.426; MinerU 0.311 / 0.101 / 0.117 / 0.385: Ouyang25 Tab. 5 ✓ (first and last Qwen values)
- LayoutReader BLEU 0.9819 → 0.1783 with shuffled input: Wang21 Tabs. 3–4
- ReadingBank built from Word documents: Wang21 Sec. 3

### 26 order-methods
- ReadingBank: 500,000 pages from Word documents: Wang21 Sec. 3.
- BLEU-4 0.988 (one column) and 0.595 (three columns) for the LayoutReader-type baseline; 0.967 for XY-Cut++ and 0.702 for XY-cut on three columns: Liu25 Tab. 5.
- XY-Cut++ steps: Liu25 Sec. 4.1–4.3 (`figures/manifest-scripts-structure.md`, fact sheet). **Read once.**
- Images: Wang21 Figs. 3 and 2 (ACL Anthology copy). The XY-Cut++ flow is drawn in HTML.

### 27 order-measured
All **measured**, experiment E-B4-03: `runs/20261129-experimenter-reading-order-historical/metrics_textbite.json` and `notes.md`. TextBite test split, ground-truth boxes given; 840 of 964 pages have an annotated order.
- Kendall tau, macro over pages, printed (677 pages) / handwritten (163): top-to-bottom sort 0.405 / 0.219; XY-cut 0.822 / 0.717; column-aware rule 0.887 / 0.754 (`by_group`).
- Exact-order rate, all 840 pages: column-aware 0.817, XY-cut 0.723, top-to-bottom 0.382.
- PaddleOCR-VL on its own blocks, 153 scored pages of a 225-page sample, matched to ground truth at IoU 0.5: tau 0.987; column-aware rule on the same matched items 0.925; match rate 0.535 (2,215 of 4,138 ground-truth boxes).
- Kendall tau on all 840 TextBite pages: top-to-bottom 0.369, XY-cut 0.802, column-aware 0.861.
- OCR-D-LAYOUT-GT-DTA, 4,399 scored pages, PAGE regions, same rules: top-to-bottom 0.886, XY-cut 0.883, column-aware 0.853; exact-order rate 0.709, 0.703, 0.642 (`runs/20261129-experimenter-reading-order-historical-ocrd/metrics_ocrd-dta.json`). **Measured.**
- “Mostly single-column” as the reason for the flipped ranking: the OCR-D run notes, marked there as not checked.
- Rule definitions: `experiments/E-B4-03/README.md`. LayoutReader was not run; cBAD 2019 was dropped because its files hold no reading order (run notes).

### 28 page-types
- DiT-L 66.13 / 23.65; DocLayout-YOLO 64.64 / 57.54 (academic / newspaper mAP): Ouyang25 Tab. 6
- YOLOv5 baseline 0.70 (Patents) / 0.35 (Others): Auer23 Tab. 1
- Newspaper Navigator AP 75.1 (validation) / 12.1 (1850–1875): Lee20 Tabs. 2 and 4
- Table Transformer, FinTabNet.a1 → ICDAR-2013: exact match 0.787 / 0.417; GriTS 0.9796 / 0.9390; aligned and combined 0.810: Smock23 Tabs. 4–5 ✓
- RapidTable 83.7 / 25.2 without / with rotation: Ouyang25 Tab. 7
- GloSAT table detection F1 0.98; cells weighted F1 0.39 with post-processing: GloSAT repository README

### 29 parser-measured
All **measured**, experiment E-B6-01: `runs/20261128-experimenter-paddleocrvl-omnidocbench/metrics.json` and `notes.md`. OmniDocBench v1.5, 1,355 pages, OmniDocBench toolkit.
- Layout mAP of PP-DocLayoutV2 by page source (×100): research reports 70.0, academic literature 62.5, magazines 55.9, exam papers 50.1, books 50.0, slides (PPT2PDF) 49.9, colourful textbooks 44.6, newspapers 41.7, notes 37.5; all pages 49.9.
- AP per class: table 92.4; figure caption 21.2, formula caption 24.7, table caption 27.1.
- Reading-order edit distance 0.046 measured, 0.043 **reported** (results.csv r-0002, PaddleOCR-VL paper, arXiv 2510.14528, Tab. 2). Text edit 0.045, table TEDS 0.877.
- The class mapping is ours (`config.yaml` in the run folder).

### 30 table-labels
- 0.787 exact match on FinTabNet, 0.417 on ICDAR-2013, 0.810 on corrected ICDAR-2013 after alignment and joint training: Smock23 Tabs. 4 and 5.
- Images: Smock22 Fig. 4, Smock23 Fig. 2.

### 31 tables-measured
All **measured**, experiment E-B5-03: `runs/20261129-experimenter-tatr-*-glosat/notes.md` and `metrics.json`. GloSAT official test folder, 129 pages, 177 tables.
- Table detection, released PubTables-1M weights: COCO mAP 33.37; GloSAT protocol at score ≥ 0.5 and IoU 0.1: P 0.944, R 0.475, F1 0.632. Fine-tuned 20 epochs on GloSAT train: mAP 96.64, F1 1.000.
- Structure on ground-truth table crops, fine cells (176 tables): released v1.1-all GriTS_Top 0.5872, GriTS_Loc 0.2861, cTDaR weighted F1 0.074; fine-tuned from v1.1-all 0.8996, 0.6253, 0.279.
- Four released structure checkpoints, GriTS_Top: v1.0 0.5806, v1.1-all 0.5872, v1.1-pub 0.5969, v1.1-fin 0.6883.
- Train and test from the same nine sources; 25 tables need more than 125 structure objects: `runs/20261129-experimenter-tatr-str-ft-v1.1-all-glosat/notes.md`.
- Note: GloSAT README values (CascadeTabNet F1 0.98; cell F1 0.39) are **reported**, from `sections/layout-structure.md`.

### 32 pages-captured
- Real5: 1,355 pages, five conditions: Zhou26 abstract. DocPTBench: 1,381 photographed and 1,381 unwarped images: Du25 Sec. 3.1 and Tab. 1.
- Images: Zhou26 Fig. 1, Du25 Fig. 6 (top two rows).

### 33 degradation
- DINO (InternImage), clean 95.4; level 1 / level 3 for illumination 92.0 / 91.6, ink bleeding 94.4 / 91.5, defocus 95.1 / 83.8, keystoning 89.2 / 74.9, warping 89.5 / 74.3, background 59.8 / 59.2, vibration 93.5 / 25.8, speckle 80.4 / 22.0, texture 1.3 / 1.6: Chen24 Tab. 11 (✓ for clean, defocus level 3, vibration level 3 and texture level 3)
- 58 models, mean drop 3.34 (synthetic) and 11.61 (real): PureDoc26 abstract ✓

### 34 synthetic-damage
- Augraphy reports no layout experiment: Groleau22 abstract and Tabs. 3–4. Effects: Groleau22 Tab. 2.
- SDADDS-Guelma partial release, 26,316 degraded images from 84 handwritten and 120 printed pages and 25 backgrounds: Kefali25 Zenodo record.
- Images: Groleau22 Fig. 1 (right two panels), one SDADDS-Guelma page pair.

### 35 restoration
- DocTr++ before Faster R-CNN: 68.8 → 41.2 (PubLayNet-P), 50.6 → 22.4 (DocLayNet-P): Chen24 Tab. 21 ✓
- MinerU2.5 reading-order edit 4.5 (original), 29.0 (photographed), 8.30 (unwarped): Du25 Tab. 2
- RT-DocLayout augmentation: skew 77.55 → 91.66, clean 94.39 → 94.50: Cui26 Tab. 3 ✓
- Layout model alone, skew 48.74 (DocLayout-YOLO) against 91.66: Cui26 Tab. 2 ✓

### 36 robust-detector
- 77.55 → 91.66 on Real5 skew with the augmentation; clean 94.39 → 94.50: Cui26 Tab. 3.
- DocLayout-YOLO 48.74 on Real5 skew with the same recogniser: Cui26 Tab. 2.
- Augmentation and heads: Cui26 Sec. 3.4 and Figs. 2–3.
- Images: Cui26 Figs. 3 and 2.

### 37 enhancement
- DE-GAN and DocEnTr report DIBCO and H-DIBCO results: Souibgui20 and Souibgui22 abstracts. No before-and-after layout study found: `sections/degradation-restoration.md`, gaps.
- Binarisation-free line segmentation: Garz12 and Rabaev13 abstracts.
- Images: Souibgui22 Figs. 1 and 2.

### 38 what-helps
- 38.959 → 81.638 with 4 labelled pages from HJDataset weights: Shen20 Tab. 5 ✓
- 63 against 19 points lost: Pfitzmann22 Tab. 5 (differences)
- 0.39 → 0.50: Nath25 Tab. 5 ✓
- 77.55 → 91.66: Cui26 Tab. 3 ✓
- DocSynth-300K pre-training, DocLayNet 76.7 → 79.3: Zhao24 Tab. 1
- PubLayNet → DocLayNet 36.15 → 40.36, target-trained 70.85 (mAP50): Tewes25 Tab. 2 ✓
- “ten pages lift HORAE-LSv2 from 6.5 to 31 mAP”: **measured**, DocLayout-YOLO 6.50 released, 31.09 mean of three draws; see historical-measured.

### 39 tools
- Licences as read on each repository on 2026-11-29: the “Tools and code” tables of the five section files.

### 40 gaps
- The “Open questions” parts of the five section files; experiment ids from `resources/experiments.csv`.
- First card, “6 to 12 mAP”: **measured**, see historical-measured.
- Last card, “Kraken on … DIVA-HisDB”: **measured**, see diva-measured.
- Last card, “reading order on TextBite”: **measured**, see order-measured.

### 41 checked
- 95 references: 17 + 20 + 20 + 18 + 20. 11 of 12 claims and 15 of 15 identifiers: `research/domain-transfer/verification.md`.

### 42 sources
- No numbers.

### 43 credits
- Licences as read by the gathering agents on 2026-11-29; the URL for each is in `figures/manifest-*.md`.
