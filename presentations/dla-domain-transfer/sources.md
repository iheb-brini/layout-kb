# Sources

One line per number on the slides, with the paper and the location in it. Every number was taken
from the research sections in `research/domain-transfer/sections/`, which give the full citation,
URL and whether the full text or only the abstract was read. Numbers are as reported by the authors.
The exceptions are marked **measured**: they come from this repository’s own DGX runs.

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

## Per slide

### 1 cover
- 93 → 30 mAP, PubLayNet-trained Mask R-CNN on PubLayNet and DocLayNet: Pfitzmann22 Tab. 5 ✓
- 0.988 → 0.595 BLEU-4, LayoutReader-type model, single against three columns: Liu25 Tab. 5
- 95.4 → 1.6 mAP, DINO clean against paper texture level 3: Chen24 Tab. 11 ✓

### 2 axes
- Reference counts per section (17, 20, 20, 18, 20): the reference lists of the five section files.
- “5 to 74 classes”: PubLayNet 5 classes, M6Doc 74 classes (`sections/historical-modern-industry.md` §1).

### 4 answer
- Repeats numbers from slides 5, 7, 12, 13, 15, 16 and 17.

### 5 cross-dataset
- PubLayNet → DocLayNet 93 / 30; DocLayNet → PubLayNet 78 / 59 (Mask R-CNN R50, common labels): Pfitzmann22 Tab. 5 ✓
- PubLayNet → M6Doc 94.49 / 12.43; M6Doc → PubLayNet 64.81 / 62.94 (TransDLANet): Cheng23 App. C Tab. 5 ✓
- DocLayNet → M6Doc 71.37 / 16.20; M6Doc → DocLayNet 69.96 / 13.45: Cheng23 App. C Tab. 6
- “63 to 82 points”, “2 to 19 points”, “about 55 points”: differences of the pairs above.

### 6 categories
- Scientific → Financial 84.32 / 18.72; Financial → Scientific 53.32 / 38.74 (mAP50, Faster R-CNN): Tewes25 Tab. 1 ✓
- Scientific training loses 42.08–65.60, Financial training loses 7.39–14.58: Tewes25 Tab. 1 (the check corrected the smallest drop to 7.39)
- HJDataset main pages 81.991; index pages 9.411; 1939 directory 38.959 (zero-shot): Shen20 Tabs. 3–5 (✓ for 38.959 only)
- Chronicling Germany in- against out-of-distribution, table 0.90 / 0.67, header 0.80 / 0.40 (pixel F1): Schultze24 Tab. 9 (Tab. 10 in the numbering used by `sections/layout-structure.md`)
- PubLayNet detector “failed to find any regions” on German printed books: Toselli21 Sec. 5.1
- Title range “7 to 72”: smallest 7.39 (Tewes25 Tab. 1), largest 81.991 − 9.411 = 72.58 (Shen20).

### 7 labels
- 72 mAP with 11 classes, 78 with 5: Pfitzmann22 Tab. 3 ✓
- Page-wise split 84 against document-wise 72: Pfitzmann22 Tab. 4
- Heron 0.699 on DocLayNet test, 0.776 on the filtered “Canonical DocLayNet”: Livathinos25 Tab. 3
- Picture 40.1, Table 39.2, Text 45.8, Title 3.6, Page-header 0.8 (DocLayNet → M6Doc): Cheng23 App. C Tab. 6

### 8 measured
- **Measured:** DocLayout-YOLO 78.35 (val), 76.28 (test); heron 68.90 (test); Aryn Deformable DETR 74.43 (test); Title AP 35.07 (heron) and 82.91 (DocLayout-YOLO): `runs/20261128-experimenter-*-doclaynet/metrics*.json`, rows r-0189 to r-0196 of `results/results.csv`.
- Printed 79.7 (DocLayNet val): Zhao24 Tab. 2 and Sec. 5.1. Printed 69.9: Livathinos25 Tab. 3.

### 9 handwriting
- ARU-Net 0.9781 / 0.9223: Grüning19 Tab. 4.3
- DMRZ 0.971 / 0.859: Diem17 Tabs. I–II
- docExtractor off the shelf 0.900 / 0.812, fine-tuned 0.963 / 0.914: Monnier20 Tabs. I–II ✓
- **Measured:** Kraken default model 0.9545 / 0.8677: `runs/20261128-experimenter-kraken-cbad2017/metrics.json`. Caveats from its `notes.md`: model partly trained on cBAD 2019; dataset v4, not v3.
- Track sizes 539 and 1,010 pages: file index of the cBAD 2017 v4 archive (`experiments/E-B3-02/README.md`).

### 10 conventions
- Doc-UFCN on ScribbleLens, AP@.5 0.94 (collection-trained) against 0.06 (generic); page CER 25.2 % against 9.5 %: Boillet22 Tab. 5 and Sec. 6.1.2
- PERO, Line IU 0.961 without training on target pages: Zottin25 Sec. 3 and Tab. 2
- Orli, cBAD 2019 F1 0.9340 with no cBAD training: Kiessling26 Tab. 3
- Three pages plus a connectivity-aware loss, DIVA-HisDB baseline F1 87.65 → 89.79: Sterzinger25 Tab. 3

### 11 languages
- Hindi 0.45 / 0.18, Tamil 0.49 / 0.18, English 0.39 / 0.18, Gujarati 0.42 / 0.19, Marathi 0.55 / 0.27, Assamese 0.55 / 0.26; all-language model 0.50 on English: Nath25 Tab. 5 (✓ for the Hindi, Marathi and all-language values; the table prints “mAP” without its IoU range)

### 12 boxes-reading
- MinerU-2.5-VLM PageIoU 84.8 / 89.2 / 87.2 / 88.8 and overall score 78.4 / 1.3 / 9.0 / 8.6 (English / Arabic / Hindi / Russian): Li26 Tabs. 2 and 4 ✓
- Two-column Arabic pages read left to right: Li26 Sec. 4.1, Fig. 7
- LayoutXLM-large 0.9161 → 0.6896; XLM-R-base 0.8774 → 0.4144 (Chinese SER F1): Xu21 Tabs. 2–3
- Translation into English made results worse in seven languages: Kastanas23 Tab. 4

### 13 reading-order
- LayoutReader-type 0.988 / 0.595; XY-cut 0.895 / 0.702; XY-Cut++ 0.993 / 0.967 (BLEU-4, single / three-column): Liu25 Tab. 5
- Qwen2-VL-72B 0.066 / 0.145 / 0.204 / 0.394; GPT-4o 0.109 / 0.204 / 0.254 / 0.426; MinerU 0.311 / 0.101 / 0.117 / 0.385: Ouyang25 Tab. 5 ✓ (first and last Qwen values)
- LayoutReader BLEU 0.9819 → 0.1783 with shuffled input: Wang21 Tabs. 3–4
- ReadingBank built from Word documents: Wang21 Sec. 3

### 14 page-types
- DiT-L 66.13 / 23.65; DocLayout-YOLO 64.64 / 57.54 (academic / newspaper mAP): Ouyang25 Tab. 6
- YOLOv5 baseline 0.70 (Patents) / 0.35 (Others): Auer23 Tab. 1
- Newspaper Navigator AP 75.1 (validation) / 12.1 (1850–1875): Lee20 Tabs. 2 and 4
- Table Transformer, FinTabNet.a1 → ICDAR-2013: exact match 0.787 / 0.417; GriTS 0.9796 / 0.9390; aligned and combined 0.810: Smock23 Tabs. 4–5 ✓
- RapidTable 83.7 / 25.2 without / with rotation: Ouyang25 Tab. 7
- GloSAT table detection F1 0.98; cells weighted F1 0.39 with post-processing: GloSAT repository README

### 15 degradation
- DINO (InternImage), clean 95.4; level 1 / level 3 for illumination 92.0 / 91.6, ink bleeding 94.4 / 91.5, defocus 95.1 / 83.8, keystoning 89.2 / 74.9, warping 89.5 / 74.3, background 59.8 / 59.2, vibration 93.5 / 25.8, speckle 80.4 / 22.0, texture 1.3 / 1.6: Chen24 Tab. 11 (✓ for clean, defocus level 3, vibration level 3 and texture level 3)
- 58 models, mean drop 3.34 (synthetic) and 11.61 (real): PureDoc26 abstract ✓

### 16 restoration
- DocTr++ before Faster R-CNN: 68.8 → 41.2 (PubLayNet-P), 50.6 → 22.4 (DocLayNet-P): Chen24 Tab. 21 ✓
- MinerU2.5 reading-order edit 4.5 (original), 29.0 (photographed), 8.30 (unwarped): Du25 Tab. 2
- RT-DocLayout augmentation: skew 77.55 → 91.66, clean 94.39 → 94.50: Cui26 Tab. 3 ✓
- Layout model alone, skew 48.74 (DocLayout-YOLO) against 91.66: Cui26 Tab. 2 ✓

### 17 what-helps
- 38.959 → 81.638 with 4 labelled pages from HJDataset weights: Shen20 Tab. 5 ✓
- 63 against 19 points lost: Pfitzmann22 Tab. 5 (differences)
- 0.39 → 0.50: Nath25 Tab. 5 ✓
- 77.55 → 91.66: Cui26 Tab. 3 ✓
- DocSynth-300K pre-training, DocLayNet 76.7 → 79.3: Zhao24 Tab. 1
- PubLayNet → DocLayNet 36.15 → 40.36, target-trained 70.85 (mAP50): Tewes25 Tab. 2 ✓

### 18 tools
- Licences as read on each repository on 2026-11-29: the “Tools and code” tables of the five section files.

### 19 gaps
- The “Open questions” parts of the five section files; experiment ids from `resources/experiments.csv`.

### 20 checked
- 95 references: 17 + 20 + 20 + 18 + 20. 11 of 12 claims and 15 of 15 identifiers: `research/domain-transfer/verification.md`.
