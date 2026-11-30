# Domain transfer in document layout analysis

**What happens to layout analysis when the documents change, and what helps.**

Full research, in one file. Written 2026-11-29 for the layout-kb knowledge base.

This document joins the synthesis, the five researched sections, a summary of the measurements made on our own DGX, and the verification record. The source files are in `research/domain-transfer/` of the layout-kb repository; this file is generated from them and repeats their content, with headings renumbered and references between files rewritten as chapter numbers. It is text only: the slide deck's figures are not included.

## How to read it

- **Every claim carries a source tag**, for example `[Pfitzmann 2022, Table 3]`. The tag points to the reference list at the end of the chapter it appears in. The tag, or a table column, gives the exact location: table, figure, section or page.
- **Numbers are as printed by their authors**, with the conditions that change them: training data, test data, backbone, input size, metric and split. The exceptions are marked “this repository” or listed in Appendix A: those were measured on our own GPU server.
- **A cross-domain number is only meaningful next to the in-domain number from the same paper and setup.** Rows from different papers are not one experiment: detectors, splits, class mappings and metrics differ.
- **No source, no claim.** Where the evidence was not found, the text says so; the open questions at the end of each chapter list those gaps.
- **What was checked:** an independent pass re-opened the papers for 12 headline claims (11 confirmed, 1 corrected) and checked 15 sampled references (all resolve). Appendix B gives the record. The other claims rest on one reading of each paper; each reference list says whether the full text or only the abstract was read.

## Contents

- Part I. Synthesis
- Part II. The five axes
  - Chapter 1. Historical, modern and industrial documents
  - Chapter 2. Printed and handwritten documents
  - Chapter 3. Languages and scripts
  - Chapter 4. Layout structure
  - Chapter 5. Degradation and restoration
- Appendix A. Measured on our DGX
- Appendix B. Verification record

---

# Part I. Synthesis

**What this is:** a synthesis of five researched sections on what happens to layout analysis when the documents change, and what helps. Each claim below is tagged with the paper and table it comes from. The full evidence, conditions and reference lists are in Part II (chapters 1 to 5):

| Axis | Section | References |
| --- | --- | ---: |
| Historical ↔ modern ↔ industrial | Chapter 1 | 17 |
| Printed ↔ handwritten | Chapter 2 | 20 |
| Languages and scripts | Chapter 3 | 20 |
| Layout structure (columns, tables, reading order) | Chapter 4 | 18 |
| Degradation and restoration | Chapter 5 | 20 |

**Written:** 2026-11-29. **Checked:** an independent pass re-opened the papers for 12 headline claims (11 confirmed, 1 corrected: the DocLayNet between-category range starts at 7.39, not 14.58) and for 15 sampled references (all resolve to the stated titles); see Appendix B. The other claims rest on the section authors' reading of the sources.

**How to read the numbers:** every pair of numbers (in-domain → cross-domain) comes from one paper, one model, one metric and one label set. Rows from different papers are not one experiment: they differ in detectors, splits, class mappings and metrics. "Drop" is in the paper's own points.

---

### 1. The short answer

1. **Moving to an unseen kind of document costs most of a detector's score, and the loss is lopsided.**
   - A Mask R-CNN trained on PubLayNet (scientific articles) scores 93 mAP on PubLayNet and 30 on DocLayNet. Trained on DocLayNet (six business categories), it scores 78 at home and 59 on PubLayNet [Pfitzmann 2022, Table 5].
   - Training on varied data buys robustness, not peak score. A detector trained on M6Doc loses 1.87 points on PubLayNet; one trained on PubLayNet loses 82.06 on M6Doc [Cheng 2023, App. C Table 5].
2. **Much of a "cross-domain" drop is not layout at all.** It mixes three things that no paper separates:
   - layout shift;
   - label-definition shift (what counts as a title, a list or a caption);
   - the mapping rule between class sets.

   On the same DocLayNet pages, the label set alone moves mAP from 72 (11 classes) to 78 (5 classes) [Pfitzmann 2022, Table 3].
3. **Boxes travel across scripts better than reading does.**
   - A multilingual parser keeps its layout box quality on Arabic, Hindi and Russian (PageIoU 89.2 / 87.2 / 88.8 against 84.8 on English), while its end-to-end score collapses (1.3 / 9.0 / 8.6 against 78.4) [Li 2026, Tables 2 and 4].
   - Detectors trained on one Indic language still lose 20–30 mAP points on another [Nath 2025, Table 5].
4. **Reading order is the weakest part under structural change.**
   - On OmniDocBench, a general VLM's reading-order edit distance grows from 0.066 on single-column pages to 0.394 on complex ones [Ouyang 2025, Table 5].
   - A LayoutReader-type model falls from 0.988 BLEU-4 on single-column pages to 0.595 on three-column pages, below plain XY-cut (0.702) [Liu 2025, Table 5].
5. **Severe degradation breaks detectors; mild degradation barely matters; restoration can make things worse.**
   - DINO trained on clean PubLayNet keeps 91.6 mAP under strong illumination change, but falls to 25.8 under heavy vibration blur and to 1.6 under paper texture (clean 95.4) [Chen 2024, Table 11].
   - Learned rectification before the detector lowered the average from 68.8 to 41.2 mAP [Chen 2024, Table 21].
6. **What helps, in order of evidence strength:**
   - **A few labelled target pages:** 4 pages lift a 1939 directory from 38.959 to 81.638 mAP [Shen 2020, Table 5].
   - **Training on many sources and languages at once** [Pfitzmann 2022, Table 5] [Nath 2025, Table 5].
   - **Degradation-aware or geometric augmentation in training** [Cui 2026, Table 3].
   - **Synthetic pre-training, smaller gains:** +0.4 to +4.7 mAP after fine-tuning [Zhao 2024, Table 4] [Zhao 2026, Sec. 5.4].
   - **Unsupervised adaptation, the smallest:** PubLayNet → DocLayNet goes from 36.15 to 40.36 mAP50 against 70.85 for a model trained on DocLayNet [Tewes 2025, Table 2].

---

### 2. Historical ↔ modern ↔ industrial

**What changes.** The page types (articles, reports, forms, registers, newspapers), the class vocabularies (5 classes in PubLayNet, 11 in DocLayNet, 74 in M6Doc, corpus-specific codicological classes in medieval sets), the image source (born-digital, scanned, photographed) and the typeface (Antiqua, Fraktur, CJK) [Chapter 1 §1].

| Train → test | In-domain | Cross | Metric | Source |
| --- | ---: | ---: | --- | --- |
| PubLayNet → DocLayNet | 93 | 30 | mAP, 4 common labels | [Pfitzmann 2022, Table 5] |
| DocLayNet → PubLayNet | 78 | 59 | same | [Pfitzmann 2022, Table 5] |
| PubLayNet → M6Doc | 94.49 | 12.43 | mAP, 5 common labels | [Cheng 2023, App. C Table 5] |
| M6Doc → PubLayNet | 64.81 | 62.94 | same | [Cheng 2023, App. C Table 5] |
| DocLayNet Scientific → Financial | 84.32 | 18.72 | mAP50, one category trained | [Tewes 2025, Table 1] |
| DocLayNet Financial → Scientific | 53.32 | 38.74 | same | [Tewes 2025, Table 1] |
| HJDataset (1953) → 1939 directory | 81.991 | 38.959 | mAP | [Shen 2020, Tables 3, 5] |
| Chronicling Germany → unseen German newspapers, tables / headers | 0.90 / 0.80 | 0.67 / 0.40 | pixel F1 | [Schultze 2024, Table 9] |
| PubLayNet → German printed books (DTA) | — | "failed to find any regions" | — | [Toselli 2021, Sec. 5.1] |

Findings:
- **Homogeneous training data gives high in-domain scores and poor transfer.** Training on DocLayNet's Financial pages transfers best (drops of 7.39–14.58 points). Training on its Scientific pages transfers worst (42.08–65.60) [Tewes 2025, Table 1].
- **Classes defined by convention transfer worse than classes defined by appearance.** A DocLayNet-trained model on M6Doc keeps Picture 40.1, Table 39.2 and Text 45.8 AP, but Title falls to 3.6 and Page-header to 0.8 [Cheng 2023, App. C Table 6]. That reading is the section author's, not the paper's.
- **Leaky splits inflate in-domain scores.** Splitting DocLayNet by page instead of by document raises mAP from 72 to 84, because pages of one document share a style [Pfitzmann 2022, Table 4].
- **Modern → historical is the least studied direction.** No paper found tests a modern-trained detector zero-shot on DIVA-HisDB, HORAE, e-NDP, CATMuS or TextBite [Chapter 1, Open question 1].

**This repository's measurements (DocLayNet, released weights, pycocotools)** [this repository, `runs/20261128-experimenter-*-doclaynet`]:
- **DocLayout-YOLO, val split:** 78.35 mAP, against the 79.7 the paper prints for the val split [Zhao 2024, Table 2].
- **DocLayout-YOLO, test split:** 76.28.
- **Docling heron:** 68.9, against 69.9 printed [Livathinos 2025, Table 3]. Its 6 extra classes were dropped before scoring, which is the class-mapping problem inside one dataset.
- **Aryn Deformable DETR:** 74.43. No primary source prints a number to compare it with.

---

### 3. Printed ↔ handwritten

**What changes.** Line regularity, touching and overlapping lines, slant and curvature, marginalia, and mixed pages such as forms, registers and annotated prints [Chapter 2 §1].

| Setting | Easier / in-domain | Harder / cross | Metric | Source |
| --- | ---: | ---: | --- | --- |
| docExtractor, trained on synthetic printed pages only → cBAD 2017 simple / complex, then fine-tuned | 0.963 / 0.914 (fine-tuned) | 0.900 / 0.812 (off the shelf) | baseline F | [Monnier 2020, Tables I–II] |
| cBAD 2017 winner (DMRZ), simple → complex track | 0.971 | 0.859 | baseline F | [Diem 2017, Tables I–II] |
| ARU-Net, simple → complex | 0.9781 | 0.9223 | baseline F | [Grüning 2019, Table 4.3] |
| Kraken default model, simple → complex (this repository) | 0.9545 | 0.8677 | baseline F | `runs/20261128-experimenter-kraken-cbad2017` |
| Doc-UFCN, generic → ScribbleLens, against a model trained on ScribbleLens | 0.94 | 0.06 | AP@.5 | [Boillet 2022, Table 5] |

Findings:
- **Real printed → handwritten line transfer is almost unstudied.** The closest evidence is docExtractor, trained only on synthetic printed pages, which loses 0.06–0.10 F against its fine-tuned self [Monnier 2020, Tables I–II].
- **Within handwriting, complexity costs every system.** The cBAD 2017 simple → complex shift lowers every reported F-value.
  - Our Kraken run shows the same pattern (−0.087), with a caveat: the model was partly trained on cBAD 2019, and we used dataset v4 rather than the competition's v3.
- **Mixed print-and-handwriting training transfers well.** PERO's model won the ICDAR 2025 FEST few-shot competition (Line IU 0.961) without training on the target pages [Zottin 2025, Table 2]. Orli reaches cBAD 2019 F1 0.9340 with no cBAD training [Kiessling 2026, Table 3].
- **Annotation convention matters as much as the model.** On ScribbleLens, the generic model scores AP 0.06 because it draws lines differently from the collection's ground truth. Yet it gives the lower page CER (9.5 % against 25.2 %) [Boillet 2022, Table 5, Sec. 6.1.2]. Geometric metrics can rank models in the opposite order to downstream recognition.

---

### 4. Languages and scripts

**What changes for layout.** Reading direction, vertical columns (CJK), line shape (slanted per-word baselines in Arabic script, heaped words), character density and typographic conventions [Chapter 3 §1].

| Train → test | In-domain | Cross | Metric | Source |
| --- | ---: | ---: | --- | --- |
| English → Hindi (IndicDLP) | 0.45 (Hindi-trained) | 0.18 | mAP (IoU range not stated in the table) | [Nath 2025, Table 5] |
| Hindi → Marathi (same script) | 0.55 (Marathi-trained) | 0.27 | same | [Nath 2025, Table 5] |
| All 12 languages vs English only, tested on English | 0.39 (English only) | 0.50 (all) | same | [Nath 2025, Table 5] |
| MinerU-2.5, English → Arabic, layout only | 84.8 | 89.2 | PageIoU | [Li 2026, Table 4] |
| MinerU-2.5, English → Arabic, end to end | 78.4 | 1.3 | MDPBench score | [Li 2026, Table 2] |
| LayoutXLM, Chinese-trained vs English-trained, tested on Chinese | 0.9161 | 0.6896 | SER F1 | [Xu 2021, Tables 2–3] |
| XLM-R (text only), same | 0.8774 | 0.4144 | SER F1 | [Xu 2021, Tables 2–3] |

Findings:
- **Single-language training does not transfer, even within a script.** A shared script helps only a little: Hindi → Marathi, both Devanagari, still loses 0.28 [Nath 2025, Table 5].
- **Pure visual box detection is fairly script-agnostic in large parsers; reading is not.** Parsers also read two-column Arabic pages left to right [Li 2026, Sec. 4.1, Fig. 7].
- **Models that read text lose more across languages.** Layout features only soften the loss (LayoutXLM 0.69 against text-only 0.41). Translating the text into English first made results worse in all seven languages tested [Kastanas 2023, Table 4].
- **Missing evidence:** no numeric Latin-trained line or baseline model tested on Arabic or Hebrew was found, and no Hebrew layout results with numbers [Chapter 3, Open questions].

---

### 5. Layout structure: columns, tables, reading order

| Setting | Easier | Harder | Metric | Source |
| --- | ---: | ---: | --- | --- |
| Qwen2-VL-72B, single-column → complex pages | 0.066 | 0.394 | reading-order edit distance (lower is better) | [Ouyang 2025, Table 5] |
| LayoutReader-type model, single → three-column | 0.988 | 0.595 | BLEU-4 | [Liu 2025, Table 5] |
| XY-cut, single → double-column | 0.895 | 0.695 | BLEU-4 | [Liu 2025, Table 5] |
| DiT-L, academic → newspaper pages | 66.13 | 23.65 | mAP | [Ouyang 2025, Table 6] |
| DocLayout-YOLO, academic → newspaper pages | 64.64 | 57.54 | mAP | [Ouyang 2025, Table 6] |
| ICDAR 2023 baseline (DocLayNet-trained), Patents → "Others" | 0.70 | 0.35 | competition mAP | [Auer 2023, Table 1] |
| Table Transformer, FinTabNet → ICDAR-2013 | 0.787 | 0.417 | exact match | [Smock 2023, Tables 4–5] |
| Same, cell-level similarity | 0.9796 | 0.9390 | GriTS | [Smock 2023, Tables 4–5] |
| Tables without → with rotation (RapidTable) | 83.7 | 25.2 | table score | [Ouyang 2025, Table 7] |

Findings:
- **Column count is a domain shift on its own, and reading order feels it most.**
  - Learned reading-order models trained on Word-born pages (ReadingBank) fall below rule-based XY-cut on three-column pages [Liu 2025, Table 5].
  - LayoutReader also leans on the order of its input: shuffling the input drops BLEU from 0.98 to 0.18 [Wang 2021, Tables 3–4].
- **Newspapers are the hardest page type** for both detectors and VLM parsers [Ouyang 2025, Tables 3, 6] [Lee 2020, Table 4].
- **Tables transfer as boxes but not as exact structure.** Cell-level similarity barely moves while exact match halves [Smock 2023].
  - Aligning annotation conventions across table datasets recovers much of the loss (ICDAR-2013 exact match 0.810) [Smock 2023, Table 5].
  - Historical tables: GloSAT logbook tables are detected well (F1 0.98) but their cells are not (weighted F1 0.39 after post-processing) [GloSAT repository README].
- **What helps for structure:**
  - hierarchical masking of spanning elements: XY-Cut++, three-column BLEU-4 0.967 [Liu 2025, Table 5];
  - joint detection, ordering and tree building [Wang 2024, Table 6];
  - region-then-line pipelines for newspapers [Schultze 2024].

---

### 6. Degradation and restoration

| Model, perturbation (trained on clean PubLayNet) | Clean | Level 1 | Level 3 | Metric | Source |
| --- | ---: | ---: | ---: | --- | --- |
| DINO, illumination | 95.4 | 92.0 | 91.6 | mAP | [Chen 2024, Table 11] |
| DINO, ink bleeding | 95.4 | 94.4 | 91.5 | mAP | [Chen 2024, Table 11] |
| DINO, defocus | 95.4 | 95.1 | 83.8 | mAP | [Chen 2024, Table 11] |
| DINO, warping | 95.4 | 89.5 | 74.3 | mAP | [Chen 2024, Table 11] |
| DINO, vibration blur | 95.4 | 93.5 | 25.8 | mAP | [Chen 2024, Table 11] |
| DINO, speckle | 95.4 | 80.4 | 22.0 | mAP | [Chen 2024, Table 11] |
| DINO, paper texture | 95.4 | 1.3 | 1.6 | mAP | [Chen 2024, Table 11] |

| Restoration before layout analysis | Without | With | Metric | Source |
| --- | ---: | ---: | --- | --- |
| DocTr++ rectification before Faster R-CNN, PubLayNet-P (average of 4 geometric/illumination perturbations) | 68.8 | 41.2 | mAP | [Chen 2024, Table 21] |
| Same, DocLayNet-P | 50.6 | 22.4 | mAP | [Chen 2024, Table 21] |
| Commercial unwarping before MinerU2.5, real photographed pages (original scan 4.5) | 29.0 | 8.30 | reading-order edit (lower is better) | [Du 2025, Table 2] |
| RT-DocLayout without → with warp-and-camera training augmentation, Real5 skew pages | 77.55 | 91.66 | parsing score | [Cui 2026, Table 3] |

Findings:
- **The kind of degradation matters as much as its strength.**
  - Illumination change and ink bleeding cost under 4 points even at the strongest level.
  - Blur and speckle are harmless at level 1 and catastrophic at level 3.
  - Paper texture breaks the detector at every level [Chen 2024, Table 11].
- **Real recapture hurts more than synthetic degradation.** PureDocBench's 58 models lose 3.34 points on average on synthetic degradation and 11.61 on real recapture [Li 2026b, abstract].
- **Restoration is not a safe default.** A learned rectifier before a clean-trained detector halved its score on synthetic perturbations [Chen 2024, Table 21]. On real photographs, a strong unwarping step recovered most of the loss [Du 2025, Table 2]. The two studies differ in data, rectifier and metric, so they do not contradict each other.
- **Training-time augmentation helped more than any restoration step found.** It lifted skewed pages from 77.55 to 91.66 at no cost on clean pages (94.39 → 94.50) [Cui 2026, Table 3].
- **Missing evidence:** no controlled degradation study for historical line segmentation, and no measured layout scores before and after binarisation or denoising [Chapter 5, Open questions].

---

### 7. Tools

Each section lists its tools with the licence as stated on the repository. A few to know about:

| Purpose | Tool | Licence (as stated) |
| --- | --- | --- |
| Layout detection with synthetic pre-training | DocLayout-YOLO | AGPL-3.0 |
| Cross-domain detection benchmark and adversarial adaptation | cddod (Li 2020) | MIT |
| Source-free adaptation | SFDLA / DLAdapter | none stated |
| Robustness benchmark (perturbations at 3 severity levels) | RoDLA | Apache-2.0 |
| Synthetic degradation for training | Augraphy | MIT |
| Rectification | DocTr / DocTr++ | custom, non-commercial |
| Document enhancement | DocEnTr | CC BY-NC 4.0 |
| Layout and baseline toolkit | Kraken | Apache-2.0 |
| Multi-domain model zoo | LayoutParser | Apache-2.0 |
| Benchmark with per-layout and per-page-type scores | OmniDocBench (evaluation code) | Apache-2.0 (dataset terms are research-only) |

---

### 8. Gaps, and what this repository could measure

Gaps found across all five sections:
1. **Modern → historical zero-shot.** No paper tests DocLayNet- or PubLayNet-trained detectors on DIVA-HisDB, HORAE, e-NDP, CATMuS or TextBite.
2. **Real printed → handwritten line transfer.** Only synthetic → handwritten evidence exists.
3. **Latin → Arabic or Hebrew line and baseline transfer.** No numbers were found.
4. **Restoration's effect on layout or line detection.** No measured before-and-after study for binarisation or denoising, and none on historical pages.
5. **Disentangling the causes of a drop.** No study separates layout shift, label definitions and class mapping.

Several of these fit experiments already planned or run here:
- **Gap 1:** the three DocLayNet checkpoints from E-B2-02 could be run zero-shot on historical sets once a class mapping is fixed. The planned E-B7-03 ("modern layout detectors on historical pages") covers this.
- **Gap 3:** Kraken's default model on BADAM, against its cBAD score (E-B3-05).
- **Gaps 4 and 5:** degradation sweeps with and without restoration (E-B8-01). Re-scoring one model under several class mappings would also help with gap 5.

---

### References

Each section's reference list gives the full citation, URL and what was read: full text, or abstract only. Short tags used above:
- **Pfitzmann 2022:** DocLayNet, KDD 2022, arXiv 2206.01062.
- **Cheng 2023:** M6Doc, CVPR 2023, arXiv 2305.08719.
- **Tewes 2025:** SFDLA, ICDAR 2025, arXiv 2503.18742.
- **Shen 2020:** HJDataset, CVPRW 2020, arXiv 2004.08686.
- **Schultze 2024:** Chronicling Germany, arXiv 2401.16845 (v4, 2025). Cited as "Schultze 2025" in the layout-structure section; it is the same paper.
- **Toselli 2021:** ICDAR 2021, arXiv 2112.12703.
- **Zhao 2024 / Zhao 2026:** DocLayout-YOLO, arXiv 2410.12628 and 2610.28171.
- **Livathinos 2025:** Docling layout models, arXiv 2509.11720.
- **Monnier 2020:** docExtractor, ICFHR 2020.
- **Diem 2017:** cBAD, ICDAR 2017.
- **Grüning 2019:** ARU-Net, IJDAR 2019.
- **Boillet 2020, 2022:** Doc-UFCN.
- **Zottin 2025:** ICDAR 2025 FEST, arXiv 2509.12965.
- **Kiessling 2026:** Orli.
- **Nath 2025:** IndicDLP.
- **Li 2026:** MDPBench.
- **Xu 2021:** LayoutXLM / XFUND.
- **Kastanas 2023.**
- **Ouyang 2025:** OmniDocBench, arXiv 2412.07626.
- **Liu 2025:** XY-Cut++.
- **Auer 2023:** ICDAR 2023 DocLayNet competition.
- **Wang 2021:** LayoutReader, EMNLP 2021.
- **Wang 2024:** Detect-Order-Construct.
- **Smock 2023:** aligning table datasets.
- **Lee 2020:** Newspaper Navigator.
- **Chen 2024:** RoDLA, CVPR 2024, arXiv 2403.14442.
- **Du 2025:** DocPTBench, arXiv 2511.18434.
- **Cui 2026:** Real5 / RT-DocLayout, arXiv 2606.23344.
- **Li 2026b:** PureDocBench, arXiv 2605.07492.

---

# Part II. The five axes

One researched chapter per axis. Each has a short summary, the findings with their sources, a results table, tools and code with licences, open questions, and its own reference list.

---

## Chapter 1. Historical, modern and industrial documents, and cross-domain benchmarks

Axis: historical ↔ modern ↔ industrial documents, and cross-domain layout benchmarks in general.
Researched 2026-11-29. Rules: `research/domain-transfer/README.md`. Reference tags point to the list at the end.

#### Summary (5 lines)

1. When a detector is tested on a dataset it was not trained on, it loses most of its score: a Mask R-CNN trained on PubLayNet falls from 93 to 30 mAP on DocLayNet, and a TransDLANet trained on DocLayNet falls from 71.37 to 16.20 mAP on M6Doc, both on common labels only [Pfitzmann 2022, Table 5] [Cheng 2023, App. C Table 6].
2. The gap is not symmetric: models trained on varied data lose less (DocLayNet → PubLayNet 78 → 59; M6Doc → PubLayNet 64.81 → 62.94) than models trained on one source (PubLayNet → M6Doc 94.49 → 12.43) [Pfitzmann 2022, Table 5] [Cheng 2023, App. C Table 5].
3. Within DocLayNet, training on one document category and testing on another costs 7.39 to 65.60 mAP50 points [Tewes 2025, Table 1]. Historical pages are harder still: a PubLayNet model found no regions at all on German printed books [Toselli 2021, Sec. 5.1], and a HJDataset model scores 38.959 mAP zero-shot on a related directory against 81.991 in domain [Shen 2020, Tables 3 and 5].
4. Unsupervised adaptation recovers only a small part of the gap (PubLayNet → DocLayNet: 36.15 → 40.36 mAP50 against an oracle of 70.85) [Tewes 2025, Table 2]. Synthetic or in-domain pre-training gives 0.4 to 4.7 mAP after fine-tuning [Zhao 2024, Table 4] [Zhao 2026, Sec. 5.4]. A few labelled target pages help most (4 pages: 38.959 → 81.638 mAP) [Shen 2020, Table 5].
5. Label schemes make every cross-dataset number conditional. DocLayNet's 11 classes give 72 mAP, and its 5 PubLayNet-like classes give 78 mAP on the same pages [Pfitzmann 2022, Table 3]. In this repository, the DocLayout-YOLO checkpoint scores 78.35 mAP on DocLayNet val and 76.28 on test, against 79.7 printed for val (this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet`) [Zhao 2024, Table 2].

#### 1. What changes between domains

##### Modern born-digital collections
- PubLayNet has over 360k pages from PubMed Central Open Access articles. It was labelled automatically by matching each article's XML to its PDF, and has five classes: text, title, list, table and figure [Zhong 2019, Sec. III].
- DocLayNet has 80,863 PDF pages from six categories: Financial Reports, Manuals, Scientific Articles, Laws & Regulations, Patents and Government Tenders [Pfitzmann 2022, Sec. 3]. It has 11 classes: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text and Title [Pfitzmann 2022, Sec. 3].
- DocLayNet's authors excluded scanned documents "wherever possible", and about 95% of its pages are English [Pfitzmann 2022, Sec. 3].
- The DocLayNet authors write that PubLayNet and DocBank "severely lack in layout variability", because both come from scientific repositories [Pfitzmann 2022, Sec. 1].
- Even inside DocLayNet, human agreement differs by category. Total inter-annotator mAP ranges from 68-85 (Tenders) and 71-74 (Financial) to 89-94 (Scientific) [Pfitzmann 2022, Table 1].

##### Mixed-format and industrial collections
- M6Doc has 9,080 pages and 74 classes. By format it is 64% PDF, 31% scanned and 5% photographed. By type it is textbooks 23%, test papers 22%, magazines 22%, scientific articles 11%, newspapers 11%, notes 5.5% and books 5.5%. Its pages are in Chinese and English [Cheng 2023, Sec. 3].
- D4LA has 11,092 images, 12 document types (for example budgets, emails, invoices and resumes) and 27 classes. Its images are scans from RVL-CDIP [Da 2023, Sec. 4]. The authors note that the remaining scans can be noisy, skewed or blurred [Da 2023, Sec. 4].
- The cross-domain benchmark of Li et al. pairs PubMed (a PubLayNet subset), Chn (Chinese documents synthesised from Chinese Wikipedia) and Legal (human-annotated legal reports), all with five classes [Li 2020, Sec. 3].
- Zhong et al. test on 2,131 pages of health-insurance Summary Plan Descriptions. They write that the layout of these documents "is also distinctively different from scientific publications" [Zhong 2019, Sec. IV.C].

##### Historical collections
- HJDataset has 2,271 scans of a 1953 Japanese biographical directory. Its seven element classes are Page Frame, Row, Title Region, Text Region, Title, Subtitle and Other, and pages are typed as main, index, advertisement or other [Shen 2020, Sec. 3-4, Tables 1-2].
- Chronicling Germany has 693 annotated German newspaper pages from 1852 to 1924 [Schultze 2024, Abstract]. Its nine classes include vertical and horizontal separators and inverted text, which other newspaper datasets do not annotate [Schultze 2024, Sec. 3, Sec. 4.1]. The pages are set in Fraktur [Schultze 2024, App. A.7.1].
- TextBite has 8,449 historical Czech page images from the 18th to 20th centuries, including newspapers, dictionaries and handwritten records [Kostelník 2025, Abstract].
- e-NDP (Parisian chapter registers, 5 classes), CATMuS (medieval manuscripts, 9 classes after filtering) and HORAE (books of hours, 8 classes) each use their own codicological class names [Torres Aguilar 2025, Sec. 3.1, Tables 5, 8, 11].
- The LayoutParser model zoo trains a separate model for each domain: modern scientific documents (PubLayNet), scanned modern magazines and reports (PRImA), scanned 20th-century US newspapers, tables (TableBank) and historical Japanese documents (HJDataset) [Shen 2021, Table 1].

What changes, in short: page types (articles, reports, forms, registers, newspapers), class vocabularies (5 to 74 classes; codicological classes such as initials and marginalia), image source (born-digital PDF, scan, photograph) and script or typeface (Latin Antiqua, Fraktur, Japanese, Chinese). The sources above report these changes. None of them separates the effect of each factor.

#### 2. Cross-domain evaluations reported in papers

##### 2.1 Modern ↔ modern datasets
- DocLayNet's Mask R-CNN R50 results, on common labels only: trained on PubLayNet, it scores 93 mAP on PubLayNet, 34 on DocBank and 30 on DocLayNet. Trained on DocLayNet, it scores 78 on DocLayNet, 59 on PubLayNet and 47 on DocBank [Pfitzmann 2022, Table 5].
- From these results the DocLayNet authors conclude that "DocLayNet trained models are overall more robust" [Pfitzmann 2022, Sec. 5].
- M6Doc repeats the test with TransDLANet on common labels. Trained on PubLayNet, it scores 94.49 mAP in domain and 12.43 on M6Doc. Trained on M6Doc, it scores 64.81 in domain and 62.94 on PubLayNet [Cheng 2023, App. C Table 5].
- Against DocLayNet the loss runs both ways: M6Doc → DocLayNet is 69.96 → 13.45, and DocLayNet → M6Doc is 71.37 → 16.20, over 10 common classes [Cheng 2023, App. C Table 6]. The authors attribute this to "the inconsistent layout of DocLayNet and the M6Doc datasets" [Cheng 2023, App. C].
- Per class, the DocLayNet-trained model keeps some score on M6Doc for Picture (40.1), Table (39.2) and Text (45.8). It nearly fails on Title (3.6), Page-header (0.8) and Section-header (1.6) [Cheng 2023, App. C Table 6]. Classes defined by convention (headers, titles) transfer worse than classes defined by appearance (pictures, tables) in this table. That reading is ours, not the authors'.
- Li et al. use FPN with ResNet-101, mAP at IoU 0.5. Source-only results against a target-trained oracle: PubMed → Legal 27.8 against 81.5, PubMed → Chn 32.9 against 90.1, and Legal → PubMed 64.9 against 86.1 [Li 2020, Tables 3-5].
- A PubLayNet Faster R-CNN scores 0.470 macro MAP@[.50:.95] zero-shot on the insurance documents (text, list, table) [Zhong 2019, Table V]. The same detector scores 0.913, 0.885 and 0.943 on PubLayNet test for those three classes [Zhong 2019, Table III].
- RanLayNet trains YOLOv8 on PubLayNet. For the Table class it reports 0.951 "mAP95" on PubLayNet [Anand 2023, Table 5]. On DocLayNet categories it reports 0.163 (Financial), 0.220 (Manuals), 0.194 (Laws) and 0.376 (Scientific) [Anand 2023, Table 3]. Treat these with caution: in Table 3 two "+RanLayNet" rows are identical, and in Table 2 one mAP95 value (0.398) is higher than its mAP50 (0.334) [Anand 2023, Tables 2-3].

##### 2.2 Across DocLayNet categories (closest to leave-one-category-out)
- The DocLayNet paper has no per-category training or leave-one-category-out experiment. Table 1 (human agreement per category) and Table 4 (document-wise against page-wise split) are the only per-category or split analyses [Pfitzmann 2022, Tables 1, 4].
- SFDLA trains Faster R-CNN on one DocLayNet category and tests on the others (mAP50, DocLayNet validation set). Scientific → Scientific scores 84.32, Scientific → Financial 18.72, Financial → Financial 53.32 and Financial → Scientific 38.74 [Tewes 2025, Table 1].
- SFDLA's caption calls these "relative" drops in %, but the printed values are absolute differences in points (84.32 − 18.72 = 65.60) [Tewes 2025, Table 1].
- Patents and Government Tenders are absent from SFDLA's Table 1, and the paper does not say why [Tewes 2025, Table 1].
- Training on Financial pages generalises best (drops of 7.39 to 14.58 points), and training on Scientific pages worst (42.08 to 65.60) [Tewes 2025, Table 1]. A homogeneous source category gives a high in-domain score and transfers badly. This matches the PubLayNet result in 2.1, but that comparison is ours.
- DocLayNet's own split test shows how much a leaky split inflates an in-domain score. Splitting by page instead of by document raises Mask R-CNN mAP from 72 to 84 (11 classes) [Pfitzmann 2022, Table 4].

##### 2.3 Modern → historical, and historical → historical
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

#### 3. Domain adaptation and transfer methods

##### 3.1 Unsupervised and source-free adaptation
- Li et al. align feature pyramids (FPA) and region proposals (RA) adversarially, with an auxiliary rendering-layer segmentation loss (RLA) [Li 2020, Sec. 4]. On Legal → PubMed this raises mAP from 64.9 (FPN source-only) to 70.7, against an oracle of 86.1 [Li 2020, Table 2, Table 5].
- On PubMed → Legal, the Li et al. method (34.5) scores below SWDA + RLA (36.4), and all methods stay far below the oracle (81.5) [Li 2020, Table 5].
- SFDLA's DLAdapter adapts without source data. It moves PubLayNet → DocLayNet (4 classes) from 36.15 to 40.36 mAP50 (oracle 70.85), and DocLayNet → M6Doc (10 classes) from 15.69 to 18.36 (oracle 67.60) [Tewes 2025, Tables 2-3].
- On Manuals → Financial, the IRG baseline (28.93) beats DLAdapter (27.40) [Tewes 2025, Table 4].

##### 3.2 Synthetic and diverse pre-training, then fine-tuning
- DocSynth-300K is built with Mesh-candidate BestFit, which packs elements taken from the M6Doc test set (about 2,800 pages, 74 categories) [Zhao 2024, Sec. 3].
- Pre-training on DocSynth-300K alone raises YOLO-v10 fine-tuned mAP from 68.6 to 69.8 on D4LA and from 76.7 to 79.3 on DocLayNet [Zhao 2024, Table 1].
- On DocStructBench, DocSynth-300K pre-training gives 82.1 / 71.5 / 69.3 / 90.3 mAP (Academic / Textbook / Market Analysis / Financial). Training from scratch gives 80.5 / 70.2 / 68.9 / 89.9, and PubLayNet pre-training gives 81.0 / 71.5 / 69.1 / 89.7 [Zhao 2024, Table 4].
- The 2024 DocLayout-YOLO paper reports no zero-shot or cross-dataset test. Every number is after fine-tuning on the target [Zhao 2024, Sec. 5].
- The 2026 DocLayout-YOLO pre-trains on MeshLayout-1M: 1M synthetic pages built from DocBank element crops [Zhao 2026, Sec. 3.1, Table 1]. Averaged over five model sizes, it gains 0.5 / 1.3 / 1.7 / 4.7 mAP on D4LA / M6Doc / HJDataset / PRIMA-LAD [Zhao 2026, Sec. 5.4, Table 4]. The largest gains are on the historical (HJDataset) and smallest (PRIMA-LAD, 478 pages) targets [Zhao 2026, Table 1, Table 4].
- In the same paper, the earlier DocSynth (Biswas et al.) and RanLayNet pre-training lower most M6Doc per-type scores (for example Note −2.2 and −2.6 points). MeshLayout-1M raises every type by 1.1 to 3.1 points [Zhao 2026, Table 5]. Synthetic data does not help by default; the generator matters.
- These pre-training studies measure in-domain accuracy after fine-tuning, not robustness to an unseen domain. The papers do not test the second.

##### 3.3 Pre-training on a related real domain, and few-shot fine-tuning
- On the insurance documents, fine-tuning from PubLayNet weights gives 0.641 macro MAP (Faster R-CNN), against 0.611 from COCO and 0.584 from ImageNet [Zhong 2019, Table V].
- On the 1939 directory, fine-tuning on 4 pages from HJDataset weights gives 81.638 mAP, against 69.925 from COCO weights [Shen 2020, Table 5].
- On HJDataset index pages (57 training pages), HJDataset weights give 47.125 mAP and COCO weights 34.408 [Shen 2020, Table 4]. With 5 pages the two initialisations are close (10.275 against 9.988) [Shen 2020, Table 4].
- De Nardin et al. compare in-domain and cross-domain pre-training for pixel-level layout segmentation of handwritten documents. Their abstract says "a combination of cross-domain and in-domain transfer learning approaches leads to the best overall performance" [De Nardin 2024, Abstract]. Only the abstract was read (see reference entry).

##### 3.4 Pooling corpora under one ontology
- YOLO-gen trains one YOLOv11x-OBB on e-NDP, CATMuS and HORAE merged under a hierarchical ontology [Torres Aguilar 2025, Sec. 3.4]. On each corpus's own classes it scores below the specialist YOLOv11x-OBB: e-NDP 0.673 against 0.721, CATMuS 0.560 against 0.564, HORAE 0.505 against 0.568 mAP@.50:.95 [Torres Aguilar 2025, Tables 5, 8, 11].
- What pooling buys is the parent classes (for example Text 0.675, Decoration 0.629 mAP), which no specialist can predict [Torres Aguilar 2025, Table 4].

#### 4. Label and class-mapping problems

- DocLayNet down-maps or drops labels before training for its cross-dataset tests. Caption becomes Text, and PubLayNet's List becomes Text. Only Picture, Section-header, Table and Text are compared with PubLayNet, and only Picture and Table with DocBank [Pfitzmann 2022, Sec. 5].
- The label set alone moves the score. On the same DocLayNet pages, Mask R-CNN gets 72 mAP with 11 classes, 73 with 6, 78 with 5 (PubLayNet-like) and 77 with 4 [Pfitzmann 2022, Table 3].
- In M6Doc's mapping, List-item is excluded because it is "annotated with different methods". Subset-specific classes are removed, and fine M6Doc labels are mapped to coarse ones [Cheng 2023, App. D].
- SFDLA keeps four classes (figure, table, text, title) for PubLayNet → DocLayNet. It drops list rather than mapping it, and gives no formal mapping table for its 10-class DocLayNet → M6Doc setting [Tewes 2025, Sec. 5.2].
- Docling's heron model predicts 17 classes, 6 of which DocLayNet lacks (Document Index, Code, two Checkbox classes, Form, Key-Value Region) [Livathinos 2025, Table 1].
- On the full DocLayNet test set, heron scores 0.699 mAP. On "Canonical DocLayNet" (test pages filtered to remove pages with those six classes, 1,574 test pages) it scores 0.776. With the docling post-processing it scores 0.564 [Livathinos 2025, Table 3].
- In Chronicling Germany against American Stories, the schemes differ in granularity: one header class against header plus side captions, and separators that only one dataset annotates. American Stories also tags fewer regions as headlines [Schultze 2024, Sec. 4.1].
- In historical corpora the class names are corpus-specific (e-NDP 5, CATMuS 9, HORAE 8 classes). Merging them needed a new hierarchical ontology with multi-label objects [Torres Aguilar 2025, Sec. 3.4, Fig. 2].
- Practical consequence: a cross-domain number in this section measures layout shift, label-definition shift and the mapping rule together. None of the papers separates the three.

#### 5. This repository's measured numbers (DocLayNet)

- All three runs below use released weights, the official DocLayNet COCO ground truth (11 classes) and pycocotools COCOeval bbox with default parameters (this repository, `runs/20261128-experimenter-docling-heron-doclaynet`, `runs/20261128-experimenter-doclayout-yolo-doclaynet`, `runs/20261128-experimenter-aryn-deformable-detr-doclaynet`).
- For DocLayout-YOLO, the same 2024 checkpoint scores 78.35 mAP on val and 76.28 on test (this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet`). That is a 2.07-point val-to-test difference with nothing else changed.
- The DocLayout-YOLO paper states it evaluates on the DocLayNet validation set (6,480 images) [Zhao 2024, Sec. 5.1]. Its printed 79.7 mAP / 93.4 AP50 [Zhao 2024, Table 2] should be compared with this repository's val run (78.35 / 92.33), not the test run.
- Per class on the DocLayNet test set, the lowest AP is Page-footer for DocLayout-YOLO (61.78), and Title for heron (35.07, against 82.91 for DocLayout-YOLO) (this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet/metrics_test.json`, `runs/20261128-experimenter-docling-heron-doclaynet/metrics.json`).
- Page-footer is also among the weakest classes in the original DocLayNet baselines (YOLOv5x6 61.1) [Pfitzmann 2022, Table 2]. That paper gives YOLOv5x6 Title 82.7 [Pfitzmann 2022, Table 2].
- To score heron against DocLayNet, its classes 11-16 were dropped before scoring: 118,416 of 1,499,700 predicted boxes (this repository, `results/results.csv` row r-0189). This is the class-mapping problem of section 4 inside one dataset.

#### Results tables

##### Table A. Cross-domain evaluations (no fine-tuning on the target)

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

##### Table B. What adaptation or pre-training recovers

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

##### Table C. DocLayNet: this repository against printed numbers

| Model (weights) | Split | Reproduced mAP / AP50 | Printed mAP / AP50 | Gap (reproduced − printed) | Conditions | Source |
|---|---|---|---|---|---|---|
| DocLayout-YOLO 2024 (DocSynth300K pre-trained, DocLayNet fine-tuned) | val | 78.35 / 92.33 | 79.7 / 93.4 (val) | −1.35 / −1.07 | input 1120, conf 0.001, NMS 0.7; printed number uses the authors' own validator; repo val GT has 6,489 images, the paper says 6,480 | this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet`; [Zhao 2024, Sec. 5.1, Table 2] |
| DocLayout-YOLO 2024, same checkpoint | test | 76.28 / 90.52 | none printed | n/a (test − val = −2.07 / −1.81) | 4,999 test images | this repository, `runs/20261128-experimenter-doclayout-yolo-doclaynet` |
| Docling heron (RT-DETRv2-r50vd, 17 classes) | test | 68.9 / 86.19 | 69.9 / 85.9 | −1.0 / +0.29 | input 640, no score threshold; 6 extra classes dropped; trained on DocLayNet + proprietary DocLayNet-v2 + WordScape | this repository, `runs/20261128-experimenter-docling-heron-doclaynet`; [Livathinos 2025, Table 3] |
| Docling heron, "Canonical DocLayNet" (filtered pages) | test | not run | 77.6 / 91.7 | n/a | test pages with the 6 extra classes removed (1,574 pages) | [Livathinos 2025, Table 3] |
| Aryn Deformable DETR | test | 74.43 / 90.75 | none located in a primary source | n/a | input 800/1333, 100 boxes | this repository, `runs/20261128-experimenter-aryn-deformable-detr-doclaynet` |

#### Tools and code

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

#### Open questions

1. No primary source found tests a detector trained on modern documents (PubLayNet, DocLayNet, DocSynth-300K) zero-shot on DIVA-HisDB, HORAE, e-NDP, CATMuS or TextBite. The only modern → historical numbers found are "no regions detected" on DTA books [Toselli 2021, Sec. 5.1], plus the newspaper-to-newspaper American Stories → Chronicling Germany test [Schultze 2024, Table 4]. This repository could measure it with the three DocLayNet checkpoints in Table C, after defining a class mapping first.
2. No leave-one-category-out result exists for all six DocLayNet categories. SFDLA omits Patents and Tenders without explanation [Tewes 2025, Table 1]. The per-category test scores of the repository's DocLayNet runs are not computed yet; the run packs hold per-class, not per-category, AP.
3. Why does heron score 35.07 AP on Title in the repository run, against 82.91 for DocLayout-YOLO? One hypothesis, not checked: heron's 17-class training corpus may label titles differently from DocLayNet (this repository, `runs/20261128-experimenter-docling-heron-doclaynet/metrics.json`) [Livathinos 2025, Table 1].
4. The repository's DocLayNet val ground truth has 6,489 images, while DocLayout-YOLO's paper states 6,480 validation images [Zhao 2024, Sec. 5.1]. Which images differ, and does that explain part of the −1.35 point gap?
5. Do synthetic pre-training gains survive a true cross-domain test, without fine-tuning on the target? Neither DocLayout-YOLO paper tests this [Zhao 2024, Sec. 5] [Zhao 2026, Sec. 5.1].
6. De Nardin et al. (IJDAR 2024) compare in-domain and cross-domain pre-training on DIVA-HisDB and U-DIADS-Bib, but their full text was not reachable here. Its numbers are open-access (CC BY 4.0) and should be read from another route [De Nardin 2024].
7. SFDLA prints the Financial oracle as 53.32 in Table 1 and 52.32 in Table 4 [Tewes 2025, Tables 1, 4]. Li et al. print the Legal oracle as 81.3 and 81.5 [Li 2020, Tables 3, 5]. Which values are correct is not resolved.
8. None of the sources separates the effect of image source (scan against born-digital), typeface or script, and label definition on the cross-domain drop.

#### References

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

---

## Chapter 2. Printed ↔ handwritten documents: regions, text lines and baselines

Axis section of `research/domain-transfer/`. Written 2026-11-29. Sources were read on 2026-11-29: arXiv PDFs, the open-access PDF of the cBAD 2017 report, the Zenodo, Crossref, Semantic Scholar and GitHub APIs, and this repository's `runs/`. Where only an abstract or official page was available, the reference entry says so.

#### Summary (5 lines)

1. Very few studies train a line or baseline detector on printed pages and test it on handwritten ones. The closest is docExtractor, trained only on synthetic font-rendered pages: it scores cBAD 2017 F 0.900 / 0.812 (simple / complex) and cBAD 2019 F 0.829 off the shelf, against 0.963 / 0.914 / 0.925 after fine-tuning [Monnier 2020, Tables I–II, p. 4].
2. Inside handwriting, the cBAD 2017 simple→complex shift costs every system F-value. The DMRZ winner drops 0.112 (0.971 → 0.859) [Diem 2017, Tables I–II, p. 6] and ARU-Net drops 0.056 (0.9781 → 0.9223) [Grüning 2019, Table 4.3, p. 16]. This repository's run of Kraken's stock model drops 0.0868 (0.9545 → 0.8677) [this repository, `runs/20261128-experimenter-kraken-cbad2017`].
3. Models trained on mixed print-plus-handwriting corpora transfer well to unseen handwritten collections. A PERO ParseNet trained on the PERO layout dataset won ICDAR 2025 FEST with Line IU 0.961 without training on the target pages [Zottin 2025, Sec. 3 p. 8, Table 2 p. 14]. Orli reaches cBAD 2019 F1 0.9340 with no cBAD training [Kiessling 2026, Table 3, p. 13].
4. Cross-collection scores also depend on how each collection annotates a line. A generic Doc-UFCN scores AP@.5 0.06 on ScribbleLens, against 0.94 for a model trained on that collection. Yet the generic model gives a lower page CER (9.5 % against 25.2 %) [Boillet 2022, Table 5 p. 13; Sec. 6.1.2 p. 16].
5. Cheap fixes that work: multi-collection pre-training (Doc-UFCN READ-Complex pixel F1 73.16 → 78.30) [Boillet 2020, Tables II and IV, pp. 5–6]; 10 target pages (Hi-SAM CER gap 2.90 → 1.69 pp) [Pathirage 2026, Table 5, p. 9]; and a connectivity-aware loss with 3 pages (DIVA-HisDB baseline F1 87.65 → 89.79, 95.58 with post-processing) [Sterzinger 2025, Table 3, p. 12].

#### 1. What changes between printed and handwritten pages

- **Line regularity and layout.** The cBAD 2017 complex track adds "full page tables, multi column text and rotated text lines". There a detector must also "split baselines correctly with respect to the page layout" [Grüning 2017, Sec. II-C, p. 3; Diem 2017, Sec. II, p. 2].
- **Marginalia.** The cBAD annotation rules split a baseline when it spans columns or pages, or when it "connects marginalia and the body text" [Grüning 2017, Sec. II-A, p. 2]. The cBAD 2017 dataset record says complex-track methods must locate lines "in the presence of marginalia, tables, and noise" [Diem 2017 dataset, Zenodo 1208366 description].
- **Touching, overlapping and curved lines.** The FEST organisers name "irregular handwriting, faded ink, and complex layouts with overlapping lines and nonlinear text flow" as the difficulties of ancient handwritten pages [Zottin 2025, Abstract, p. 1]. dhSegment's own error analysis on the cBAD complex track shows two failures: close text lines merged together, and text detected on the neighbouring page [Ares Oliveira 2018, Fig. 4, p. 4]. Doc-UFCN's authors report that dhSegment often predicts close Balsac lines "as one single line" [Boillet 2020, Sec. V-B, p. 5].
- **Slant, tilt, vertical writing.** Kraken's stock segmentation model is trained on print and handwriting. Its model card lists "Tilted and vertical writing" and "Writing embedded in decoration" as cases where it often segments poorly [Kiessling 2026b, Zenodo 22879549, "Biases and Limitations"]. The same card says the retraining aimed to improve "machine-printed documents with close writing" [Kiessling 2026b, same section].
- **Mixed pages (forms, annotated prints).** On historical forms, pre-printed text and handwriting are mostly horizontal. The exception is comments, "often oriented independently of the document" [Davis 2019, Sec. IV, p. 3]. On the same pages, the form detector finds pre-printed text with P 0.861 / R 0.908 but input text with P 0.816 / R 0.763 (pairing subset, pre-trained dilated detector, IoU ≥ 0.5, mean of 5 runs) [Davis 2019, Table II, p. 7; Sec. IX-B, p. 7]. In annotated German prints, handwriting appears as side comments and underlines and sometimes between printed lines. Telling handwritten underlines apart from printed horizontal lines is named as a specific difficulty [Kölsch 2018, Sec. III, p. 3]. In legal documents, signatures and handwriting overlap printed text. A three-class pixel label (handwritten / printed / background) then cannot represent the overlapping pixels [Gholamian 2023, Abstract p. 1; Sec. 4.2, p. 4].
- **What a "line" is differs by collection.** In cBAD 2019 and READ, line polygons are thin and mostly exclude ascenders and descenders. ScribbleLens uses "wide rectangles", and DIVA-HisDB uses polygons that follow letter contours [Boillet 2022, Sec. 3.2.1, p. 7]. The authors say this diversity "prevents us from directly training a generic model" without unifying labels [Boillet 2022, Sec. 3.2.1, p. 7].
- **Caveat for this axis.** The READ-BAD / cBAD 2017 collections are archival material such as parish registers, council minutes, letters and lecture notes, "written between 1470 and 1930" [Grüning 2017, Sec. II-B, p. 2]. Its simple→complex split is therefore mainly a layout shift inside handwriting, not a print→handwriting shift.

#### 2. Reported transfer results

##### 2.1 cBAD 2017 simple versus complex, and cBAD 2019

- cBAD 2017 has 216 training images in Track A (simple) and 270 in Track B (complex), about 30 per collection [Diem 2017, Sec. II, p. 2]. Our run scored 539 Track A and 1010 Track B test pages [this repository, `runs/20261128-experimenter-kraken-cbad2017/metrics.json`].
- In the competition, every team that entered both tracks scored lower on Track B [Diem 2017, Tables I–II, p. 6]. The organisers write that Track B "is more challenging which is indicated by the overall performance decrease" [Diem 2017, Sec. IV-B, p. 5].
- The training-free superpixel baseline of the dataset paper falls from F 0.912 (simple) to 0.728 (complex). It predicts 50,166 baselines against 88,962 in the complex ground truth, i.e. undersegmentation [Grüning 2017, Table III and Sec. IV, p. 6].
- ARU-Net is trained 5 times on the cBAD training set. It reaches mean F 0.9781 on simple and 0.9223 on complex [Grüning 2019, Table 4.3, p. 16]. The paper says it uses no text-region information in either track [Grüning 2019, Sec. 5, p. 17].
- dhSegment reports F 0.92 ± 0.011 (simple) and 0.86 ± 0.011 (complex) [Ares Oliveira 2018, Table II, p. 4].
- cBAD 2019 is the successor "with a larger dataset that contains more diverse document pages". The cBAD 2017 winning method was run on it as the baseline [Diem 2019, abstract only]. The dataset has 3021 images from seven European archives [Diem 2019 dataset, Zenodo 3568023]. As quoted by docExtractor from the cBAD 2019 report, that baseline scores F 0.758 and the winner Planet scores 0.931 [Monnier 2020, Table II, p. 4]. Whether the cBAD 2017 winner was retrained on cBAD 2019 data is not stated in the open sources (see Open questions).

##### 2.2 Cross-collection transfer inside handwriting

- ARU-Net trained on the cBAD training set scores average F 0.9605 on the Bozen test set. A model trained only on Bozen training data scores 0.9750 [Grüning 2019, Sec. 4.4.1 p. 15, Table 4.2 p. 13]. The authors take this as a sign that trained systems do better when train and test "are sampled from the same distribution" [Grüning 2019, Sec. 4.4.1, p. 15].
- Pathirage et al. train Hi-SAM, YOLOv8-l-seg and RT-DETR on single handwritten collections or on a mix, and test zero-shot on six to eight other collections. In-domain, the CER on predicted boxes is at most 0.56 pp above the CER on ground-truth boxes for Hi-SAM and YOLO [Pathirage 2026, Sec. 4.4, p. 8]. Out of domain, the average CER gap after training on the mix is 2.90 pp (Hi-SAM), 4.36 pp (YOLO) and 27.41 pp (RT-DETR) [Pathirage 2026, Table 3 p. 7, Sec. 4.4 p. 8].
- On box mAP50:95, YOLO trained on NorHand-331861 scores 81.67 in domain, 74.78 on Riksarkivet BK 1 and 39.51 on Bentham [Pathirage 2026, Table 2, p. 6].
- The authors limit their claim to pages with "a rather simple layout": single-column text with little marginalia. Curved or rotated lines and tables are left to future work [Pathirage 2026, Sec. 6, p. 11].
- Boillet et al. train generic Doc-UFCN, dhSegment and ARU-Net models on nine historical collections and test on two unseen ones. On ScribbleLens, generic Doc-UFCN gets AP@.5 0.06 against 0.94 for a ScribbleLens-trained model [Boillet 2022, Table 5, p. 13]. The authors explain the low AP by ScribbleLens's "really high bounding polygons" [Boillet 2022, Sec. 5.2.2, p. 14]. In page-level HTR, the generic Doc-UFCN gives 9.5 % CER against 25.2 % for the specific one [Boillet 2022, Sec. 6.1.2, p. 16].
- Orli is trained on 147,596 natural handwriting and print pages plus 49,095 synthetic arXiv pages [Kiessling 2026, Sec. 4.1, p. 10]. It scores line F1 0.9938 on OHG and 0.9884 on FCR zero-shot, and 0.8201 on the table-heavy ABP [Kiessling 2026, Table 4, p. 14]. Fine-tuning on ABP leaves detection F1 "essentially unchanged" [Kiessling 2026, Sec. 6, p. 14].

##### 2.3 Print or synthetic → handwritten

- docExtractor is trained only on synthetic pages: Wikipedia text rendered with 405 web fonts, plus images, drawings and decorated glyphs [Monnier 2020, Sec. III-A, p. 2]. Off the shelf it scores cBAD 2017 F 0.900 (simple) and 0.812 (complex), and cBAD 2019 F 0.829. After fine-tuning on cBAD it scores 0.963 / 0.914 / 0.925 [Monnier 2020, Tables I–II, p. 4]. Synthetic pre-training followed by fine-tuning on handwriting thus closes a gap of 0.063 to 0.102 F.
- In the same tables, Tesseract 4 run off the shelf scores F 0.459 / 0.398 on cBAD 2017 and 0.491 on cBAD 2019 [Monnier 2020, Tables I–II, p. 4].
- The Kraken stock model ("General segmentation model for print and handwriting") is trained on 11,271 pages from six datasets, including cBAD 2019 (2,582 training pages). It scores P 0.964, R 0.947, F1 0.950 on its own 1,000-page held-out split with kraken's adaptation of the cBAD metric [Kiessling 2026b, Zenodo 22879549, "Training Data" and "Evaluation"]. The card does not give separate scores for printed and handwritten pages.
- PERO's ParseNet is trained on the PERO layout dataset, 683 pages "from handwritten letters to historic printed books and newspapers". It scores baseline F 0.927 on that dataset's 227-page test split [Kodym 2021, Sec. 4.2, p. 10; Table 2, p. 11]. The paper gives no separate scores for printed and handwritten pages.

##### 2.4 Few-shot and the ICDAR 2025 FEST competition (U-DIADS-TL)

- U-DIADS-TL has three manuscripts (Latin 2, Latin 14396, Syriaque 341) with 28 pages each. FEST gave participants 3 training and 10 validation pages per manuscript and kept 15 test pages per manuscript private [Zottin 2025, Sec. 2, p. 3].
- The PERO team won with average Line IU 0.961. Its ParseNet was trained on the PERO layout dataset, a mix of printed and handwritten pages. The provided development data "was not used for training", only to tune post-processing [Zottin 2025, Sec. 3 p. 8, Table 2 p. 14].
- The second team, SRCB, pre-trained on DIVA-HisDB, fine-tuned on the target pages and scored Line IU 0.924 [Zottin 2025, Sec. 3 p. 7, Table 2 p. 14]. The fourth team, GPI, used no neural component and scored Line IU 0.856 [Zottin 2025, Sec. 5 and Table 2, p. 14].
- Sterzinger et al. train a UNet++ with a connectivity-aware loss on 3 pages per manuscript. On U-DIADS-TL they report average Line IoU 77.38 against 44.3 for the baseline of Zottin et al. [Sterzinger 2025, Table 4, p. 12]. On DIVA-HisDB baseline detection with 3 pages, they report average F1 95.58, against 95.40 for UNet++ trained on 20 pages [Sterzinger 2025, Table 3, p. 12]. Their test pages and evaluator are not shown to match the FEST private test, so their numbers and the FEST ranking cannot be compared (see Open questions).

##### 2.5 This repository's measured result

- Kraken 7.2 `segment -bl` with the stock model, no fine-tuning, on the cBAD 2017 test split (dataset v4). Scored with TranskribusBaseLineEvaluationScheme v0.1.3, dynamic tolerance, no region filter. Track A (simple, 539 pages): P 0.9384, R 0.9712, F 0.9545. Track B (complex, 1010 pages): P 0.8496, R 0.8867, F 0.8677 [this repository, `runs/20261128-experimenter-kraken-cbad2017/metrics.json`; `results/results.csv` rows r-0197, r-0198].
- On Track B the model predicts 64,600 baselines against 88,647 in the ground truth [this repository, `runs/20261128-experimenter-kraken-cbad2017/metrics.json`]. That is fewer lines than the ground truth, the same pattern as the undersegmentation the dataset authors report for their baseline [Grüning 2017, Sec. IV, p. 6].
- **Caveat.** The stock model was trained on cBAD 2019 among other data [Kiessling 2026b, "Training Data"]. Whether cBAD 2019 reuses any cBAD 2017 test page has not been checked, so these scores may be optimistic [this repository, `runs/20261128-experimenter-kraken-cbad2017/notes.md`, "Deviations"]. The run also used dataset v4, while the competition used v3 [same file; Diem 2017 dataset, Zenodo 1491441 and 1208366 descriptions].

#### 3. Results tables

**How to read them.** "In-domain" is the score of the same paper and setup on the target, either trained on it or on the easier condition. "Drop" is in-domain minus cross-domain, in the metric's own units, for scores where higher is better. For CER and CER gaps, where lower is better, it is cross-domain minus in-domain, so a positive drop always means the cross-domain result is worse. Rows from different papers are not one experiment: splits, evaluators and line definitions differ.

##### Table A: Train on one domain, test on another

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

##### Table B: Simple → complex layout, same system, cBAD 2017 (handwritten archives)

| # | Model | Train data | Test data | Simple (Track A) F | Complex (Track B) F | Drop | Metric | Conditions | Source (location) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B1 | DMRZ (residual U-Net), cBAD 2017 winner | cBAD 2017 train | cBAD 2017 test | 0.971 | 0.859 | 0.112 | cBAD F-value | open resubmission protocol | [Diem 2017, Tables I–II, p. 6] |
| B2 | ARU-Net | cBAD 2017 train | cBAD 2017 test | 0.9781 | 0.9223 | 0.0558 | cBAD F-value, mean of 5 runs | no region information used | [Grüning 2019, Table 4.3, p. 16] |
| B3 | dhSegment | cBAD 2017 train | cBAD 2017 test | 0.92 ± 0.011 | 0.86 ± 0.011 | 0.06 | cBAD F-value | images resized to 10^6 px | [Ares Oliveira 2018, Sec. IV-B and Table II, p. 4] |
| B4 | docExtractor, fine-tuned | SynDoc, then cBAD 2017 train | cBAD 2017 test | 0.963 | 0.914 | 0.049 | cBAD F-value | | [Monnier 2020, Table I, p. 4] |
| B5 | Superpixel clustering (no training) | none | cBAD 2017 test | 0.912 | 0.728 | 0.184 | cBAD F1 | no parameter tuning | [Grüning 2017, Table III, p. 6] |
| B6 | Kraken 7.2 stock `blla.mlmodel` (reproduced) | 11,271 pages from 6 datasets incl. cBAD 2019 (print and handwriting) | cBAD 2017 test, dataset v4 | 0.9545 | 0.8677 | 0.0868 | cBAD F (Transkribus scheme v0.1.3, page-averaged P/R) | no fine-tuning; possible cBAD 2019 / 2017 overlap not checked; v4 not v3 | [this repository, `runs/20261128-experimenter-kraken-cbad2017/metrics.json`, `notes.md`] |

##### Table C: Multi-collection pre-training and few-shot adaptation

| # | Model | Train data | Test data | Before | After | Change | Metric | Conditions | Source (location) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Doc-UFCN | READ-Complex only → mix of Balsac, Horae, READ-Simple, READ-Complex, DIVA-HisDB | READ-Complex test split of the authors (27 pages) | 73.16 | 78.30 | +5.14 | pixel F1 % (text-line class) | 384×384 input; the test split is a split of the authors, not the official cBAD test | [Boillet 2020, Table II p. 5; Table IV and Table V p. 6] |
| C2 | Doc-UFCN | READ-Simple only → same mix | READ-Simple test split of the authors (22 pages) | 76.66 | 79.45 | +2.79 | pixel F1 % | same | [Boillet 2020, Tables II and IV, pp. 5–6] |
| C3 | Hi-SAM | Mix → Mix + 10 / + 50 target pages | 6 unseen handwritten collections | 2.90 | 1.69 / 1.19 | −1.21 / −1.71 pp | CER gap to GT boxes, pp | fine-tune at most 300 epochs | [Pathirage 2026, Table 5, p. 9] |
| C4 | YOLOv8-l-seg | Mix → Mix + 10 target pages | NorHand-72702 test | 10.81 | 3.08 | −7.73 | CER % (GT-box CER 1.61) | | [Pathirage 2026, Table 5 and Sec. 4.5, p. 9] |
| C5 | UNet++ | 3 pages per manuscript, BCE-type loss → + connectivity loss → + post-processing | DIVA-HisDB test | 87.65 | 89.79 / 95.58 | +2.14 / +7.93 | baseline F1 %, average of CB55, CSG18, CSG863 | images downsampled by 3; 20-page UNet++ scores 95.40 | [Sterzinger 2025, Table 3, p. 12] |

#### 4. Datasets that mix printed and handwritten content, and how they label it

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

#### 5. Methods that help

- **Pre-training on many collections.** Mixing five historical datasets improved Doc-UFCN most on the READ subsets (Table C, C1–C2) [Boillet 2020, Sec. V-C, p. 6]. Training YOLO on a mix of three handwritten sources cut its average out-of-domain CER gap from 9.65 / 19.99 / 14.85 pp to 4.36 pp [Pathirage 2026, Sec. 4.4, p. 8]. Broad print-plus-handwriting training is behind both the FEST winner and Orli's zero-shot cBAD 2019 result (Table A, A5 and A10).
- **Unifying line annotations across collections.** The authors report that training on normalised labels improves Doc-UFCN line-level AP "sometimes by a considerable margin": +33 points on Balsac and +37 on Bozen. The text does not name the AP column, and the closest Table 5 column, AP@[.5,.95], gives +32 and +38 [Boillet 2022, Sec. 5.2.3 p. 14; Table 5 p. 13].
- **Synthetic pages.** Font-rendered synthetic training alone gives cBAD F 0.812–0.900 with no real training data, and serves as initialisation for fine-tuning (Table A, A1–A3) [Monnier 2020, Tables I–II, p. 4]. No source read here tests synthetic handwriting specifically for line detection (see Open questions).
- **Few-shot adaptation.** Ten target pages remove most of the zero-shot gap; 50 pages give only a marginal further gain (Table C, C3–C4) [Pathirage 2026, Sec. 4.5, p. 9]. Few-shot from COCO weights alone is unstable: the YOLO average gap is 20.23 pp with 10 pages [Pathirage 2026, Table 5 and Sec. 5.3, pp. 9–10]. On the Bozen collection, the authors' RU-Net reaches mean F 0.963 with 30 training pages (scale and affine augmentation) against 0.975 with all 350 [Grüning 2019, Sec. 4.1, p. 13].
- **Topology-aware losses.** A connectivity-aware loss "explicitly penalizes structural errors like line fragmentation and unintended line merges" [Sterzinger 2025, Abstract, p. 1]. It adds 2.14 F1 points on DIVA-HisDB with 3 pages (Table C, C5) [Sterzinger 2025, Table 3, p. 12].
- **Layout-aware post-processing.** PERO's merging of adjacent lines within text blocks raised cBAD 2019 F from 0.879 to 0.886. Multi-orientation processing raised it further to 0.902 [Kodym 2021, Sec. 4.1, pp. 9–10; Table 1, p. 10].

#### 6. Tools and code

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

#### 7. Open questions

- **No clean printed→handwritten line experiment.** No source read here trains a line or baseline detector on real printed pages only and tests it on real handwritten pages, or the reverse, with an in-domain number from the same setup. The closest results are docExtractor (synthetic fonts → handwritten) and the mixed-corpus models (Kraken stock model, PERO, Orli).
- **Mixed corpora are never scored by type.** The Kraken stock model card, the PERO layout dataset and Orli give no separate printed and handwritten scores. Splitting the Kraken held-out `test.lst` by source dataset would give that number.
- **Overlap between cBAD 2019 and cBAD 2017.** cBAD 2017 has 9 archives and cBAD 2019 has 7 [Diem 2017 dataset, Zenodo 1208366; Diem 2019 dataset, Zenodo 3568023]. Whether any cBAD 2017 test page appears in cBAD 2019, and so in the Kraken stock model's training split, has not been checked. Comparing image hashes of the cBAD 2017 test pages with the stock model's `train.lst` would settle the caveat on Table B, row B6.
- **Ground-truth count.** Our run counts 88,647 Track B baselines on v4 [this repository, `metrics.json`]. The dataset paper prints 88,962 [Grüning 2017, Table III, p. 6]. The cause (v3 vs v4, or the converter) is not known.
- **cBAD 2019 report not open.** Only the abstract of Diem 2019 was read. Per-collection results and whether the cBAD 2017 winner was retrained for cBAD 2019 are not checked; the competition numbers above are as quoted by [Monnier 2020, Table II].
- **The Kraken 2020 and kraken v5 papers were not read.** Only the 2020 abstract was available, and the HAL PDF of the v5 paper was behind a bot check. Any cross-collection numbers in them are not included.
- **FEST vs Sterzinger.** Sterzinger et al. report Line IoU 77.38 on U-DIADS-TL and call it state of the art [Sterzinger 2025, Table 4, p. 12]. FEST reports Line IU 0.961 for PERO on a private 15-page-per-manuscript test [Zottin 2025, Sec. 2 p. 3, Table 2 p. 14]. Whether the two use the same test pages and Line IU implementation is not stated.
- **Metric choice changes the verdict.** In Table A, row A6 vs A7, the same generic model loses on AP@.5 and wins on CER. Which metric should be the reference for cross-domain claims in this report is open.
- **Synthetic handwriting.** No source read here measures synthetic handwriting, as opposed to synthetic print, for line or baseline detection.

#### 8. References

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

---

## Chapter 3. Domain transfer across languages and scripts

Axis: one language or script to another (Latin, Arabic and Persian, Hebrew, Chinese and Japanese, Indic, Cyrillic and others; right-to-left text, vertical text, multilingual pages).
Researched 2026-11-29. Every tag points to the reference list at the end. Where only an abstract, an official page or metadata was read, the reference entry says so.

#### Summary (5 lines)

1. The one controlled cross-script layout experiment found: YOLOv10x trained on one IndicDLP language and tested on another scores 20-25 mAP points lower than on seen languages (for example Hindi-trained 0.18 on English vs 0.39 for English-trained), and a shared script helps only slightly [Nath 2025, Table 5; Sec. 4.3].
2. Box-level layout detection in large multilingual parsers is much less sensitive to script than recognition: MinerU-2.5-VLM scores 1.3 / 9.0 / 8.6 end to end on Arabic / Hindi / Russian vs 78.4 on English, yet its layout PageIoU is 89.2 / 87.2 / 88.8 vs 84.8 [Li 2026, Tables 2 and 4].
3. Models that read text drop sharply across languages: LayoutXLM-large SER F1 on Chinese falls from 0.9161 (trained on Chinese) to 0.6896 (trained on English FUNSD only), and text-only XLM-R falls more (0.8774 to 0.4144) [Xu 2021, Tables 2-3].
4. Script also changes the layout targets themselves: Arabic-script manuscripts have slanted per-word baselines, heaped words and pseudo-columns in poetry; Chinese and Japanese pages have vertical columns read right to left; the reported failures are in baselines, lines and reading order [Kiessling 2019, Figs. 1 and 5; Shen 2020, Sec. 4.3; Li 2026, Sec. 4.1].
5. What helps, as reported: training on many languages at once (full IndicDLP beats every single-language model on every language), multilingual synthetic re-rendering (dots.ocr detection F1 0.849 vs 0.811 without it), and direction-aware visual modules (HoloDP); dataset-level evidence is mostly confounded with domain shift [Nath 2025, Table 5; Li 2025, Table 5; Zhu 2026, Table 2].

#### 1. What changes for layout when the script changes

- **Line shape and baselines (Arabic and Persian).** Calligraphic Thuluth and Nastaliq works show per-word slanted baselines, several baseline levels, and words moved into the margin or stacked above the line ("heaping"), mostly to justify text because hyphenation is not used [Kiessling 2019, text with Fig. 1].
- Arabic poetry verses consist of two hemistichs whose break forms pseudo-columns, sometimes combined with true multi-column text [Kiessling 2019, Fig. 1d and text].
- BADAM therefore annotates one baseline per logical line, split at columns and at the marginalia/main-body boundary, with special rules for heaping and 45-degree slanted half-verses [Kiessling 2019, Fig. 2 and annotation text].
- **Dots and diacritics.** Arabic letters change shape by position in the word, letters with the same base shape differ only by dots (ijam), and optional vowel marks (harakat) add further small marks above and below the line [Saeed 2024, list of Arabic-script challenges before Sec. 3, items 1-3].
- VML-AHTE, an Arabic handwritten line set of 30 pages, is described as hard because of "rich diacritics", touching and overlapping characters [Kurar Barakat 2020, Sec. IV-A, Fig. 7].
- **Reading direction.** Muharaf stores a computed mid-line per text line so that orientation and reading direction (right-to-left for Arabic, left-to-right for English) can be derived [Saeed 2024, PAGE-XML description, p. 7].
- On two-column Arabic pages, PaddleOCR-VL-1.5 and dots.ocr often read the text in left-to-right order [Li 2026, Sec. 4.1, Fig. 7].
- **Vertical text (Japanese, Chinese, Mongolian).** In HJDataset (historical Japanese) text inside regions is written vertically and rows are read right to left; section headers break the regular order on index pages [Shen 2020, Sec. 4.3, Fig. 5].
- Chinese historical text lines are denser than scene text and include many lines with high aspect ratios, which SegHist targets with an asymmetric kernel shrink for vertical lines [Hu 2024, Fig. 4 and the TKS description].
- HoloDP names Mongolian vertical flows, Uyghur right-to-left writing and Brahmic grapheme composition as script-specific spatial patterns [Zhu 2026, Sec. 1].
- **Typographic conventions for titles and marginalia.** SCUT-CAB (ancient Chinese books) defines 27 logical classes, among them centerfold strip, ear note, interlinear note, marginal annotation and book ears, which have no counterpart in modern Latin layout datasets [Cheng 2022, README "SCUT-CAB-Logical"].
- The SCUT-CAB README states its reading-order annotation covers only body text and describes the order as "from top to bottom and left to right" [Cheng 2022, README "Reading order"]. This needs checking against the paper, because the README sentence is the only source read here.
- **Multilingual and mixed-script pages.** HoloDP builds a synthetic mixed-script benchmark (for example Tibetan plus Chinese rendered with shared templates, 11,000 samples) to test whether a model separates structure from language [Zhu 2026, Sec. 3.3].
- Thai has no word spaces and models insert spurious spaces; Cyrillic letters identical to Latin ones are mis-decoded as Latin [Li 2026, Sec. 4.1, Fig. 5]. These are recognition errors, not layout errors, but they reach any multimodal layout model that consumes text.

#### 2. Reported transfer results

##### 2.1 Controlled cross-language detection: IndicDLP

- IndicDLP has 121,198 manually annotated pages, 42 region labels, 12 domains, and 11 Indic languages plus English [Nath 2025, Table 1; Sec. 1].
- The authors fine-tune YOLOv10x on each language subset and test on every other subset (Table 5 prints "mAP" without its IoU range; values on a 0-1 scale) [Nath 2025, Sec. 4.3, Table 5].
- Off-diagonal (unseen-language) scores are "generally" 20-25 points lower than in-language scores, which the authors read as reliance on script-specific features [Nath 2025, Sec. 4.3, text after Table 6].
- Languages that share a script transfer slightly better (Devanagari: Hindi and Marathi; Bengali script: Bengali and Assamese) but still stay below language-specific models, which the authors attribute to non-script visual shift [Nath 2025, Sec. 4.3].
- A model trained on all of IndicDLP beats each single-language model on its own language (for example English 0.50 vs 0.39; Marathi 0.60 vs 0.55) [Nath 2025, Table 5, last row].
- A 10K-image proportional subset (IndicDLP-mini) scores below the per-language diagonals, which the authors use to argue that script matters once data size is controlled [Nath 2025, Sec. 4.3, Table 5].
- Caveat: language subsets are not matched for domain or source, so the off-diagonal drop mixes script shift with document-type shift; the authors name such "non-script-based visual differences" themselves [Nath 2025, Sec. 4.3].

##### 2.2 Dataset-level transfer between language-dominated sets

- M6Doc has 9,080 pages in Chinese and English (64% PDF, 31% scanned, 5% photographed) and 74 classes [Cheng 2023, Sec. 3, Table 1].
- Trained on M6Doc and tested on DocLayNet (common labels), TransDLANet gives 13.45 mAP vs 69.96 on M6Doc; trained on DocLayNet it gives 16.20 on M6Doc vs 71.37 on DocLayNet [Cheng 2023, Supp. Table 6].
- The authors attribute this to "the inconsistent layout" of the two datasets, not to language [Cheng 2023, Supp. Sec. C]. DocLayNet is close to 95% English with German 2.5%, French 1.0% and Japanese 1.0% [Pfitzmann 2022, Sec. 3].
- DocLayNet's authors state, without an experiment, that document language has "negligible impact" on object detection and segmentation models but may matter for methods that use text [Pfitzmann 2022, Sec. 3].
- Trained on DocLayNet and tested on IndicDLP, YOLOv10x scores 41 / 62 / 45 mAP on paragraph / table / figure, vs 85 / 85 / 78 for the IndicDLP-trained model [Nath 2025, Supp. Table 7].
- The IndicDLP-trained model keeps 76 paragraph mAP on M6Doc, while M6Doc's own model scores 92 [Nath 2025, Supp. Table 7].

##### 2.3 Off-the-shelf parsers on many languages

- MDPBench has 3,400 images in 17 languages, digital-born and photographed, with public and private splits [Li 2026, Abstract].
- Open-source models lose on average 14.0% on non-Latin scripts relative to Latin scripts (and 17.8% on photographed pages) [Li 2026, Abstract; Sec. 4.1].
- MinerU2.5 and MonkeyOCR are "trained primarily on English and Chinese data", generalise to German, and fall below 10% on Arabic and Hindi [Li 2026, Sec. 4.1].
- For layout detection alone (PageIoU, digital-born pages), MinerU-2.5-VLM keeps above 85% on Arabic, Hindi and Russian, which the authors read as layout detection being "relatively insensitive to language differences" [Li 2026, Sec. 4.2, Table 4].
- PP-StructureV3's PageIoU is lower everywhere (55.7-70.9) but similar between English (63.7) and Arabic (59.3) [Li 2026, Table 4].
- KITAB-Bench evaluates three off-the-shelf layout detectors on 1,700 Arabic BCE-Arabic-v1 pages and 400 English DocLayNet pages [Heakl 2025, Sec. 3, Table 4].
- RT-DETR (Docling) scores mAP@0.5:0.95 0.566 on Arabic vs 0.541 on DocLayNet, and Yolo-doclaynet (MinerU) 0.369 vs 0.335; only Surya is lower on Arabic (0.381 vs 0.469) [Heakl 2025, Table 4]. KITAB-Bench does not state the training data of these detectors or how classes were mapped, and the Arabic and English pages come from different sources.
- HoloDP reports end-to-end edit distance (ED, lower is better) on OmniDocBench (English and Chinese) and on 11 new web-derived language subsets: MinerU-1.2B 0.2034 vs mean 0.6598, PP-StructureV3 0.1875 vs 0.2826, dots.ocr 0.1425 vs 0.2557 [Zhu 2026, Table 2].
- HoloDP's own direction-aware parser is worse on OmniDocBench (0.2248) but best on the 11 underrepresented subsets (mean 0.1954) [Zhu 2026, Table 2; Sec. 5.2].

##### 2.4 Line and baseline detection on Arabic script

- With the same U-Net baseline detector, BADAM gives F 0.924 (P 0.941, R 0.901) vs 0.954 (P 0.944, R 0.966) on the Latin cBAD 2017 simple track [Kiessling 2019, Table 1].
- The recall gap comes from missed heaped fragments and vertical writing, and many missegmented lines are ornate, slanted or poetry [Kiessling 2019, Sec. 4, Fig. 5].
- The authors conclude that semantic segmentation "can be employed for a wide variety of scripts" given script-agnostic post-processing, and leave open whether the remaining gap needs script-specific adaptation [Kiessling 2019, Sec. 4].
- The paper reports each test set separately and does not describe training on one script and testing on the other [Kiessling 2019, Sec. 4].
- No paper read here reports a Latin-trained line or baseline model tested on Arabic or Hebrew with numbers; Palmira (trained on Indic palm leaves) shows only qualitative out-of-dataset predictions on South-East Asian, Arabic and Hebrew manuscripts [Sharan 2021, Sec. 6, Fig. 6].
- LineTR's project page also shows only qualitative zero-shot results outside palm-leaf data [Agrawal 2024, project page].

##### 2.5 Text-dependent models across languages

- XFUND extends FUNSD to Chinese, Japanese, Spanish, French, Italian, German and Portuguese [Xu 2021, Sec. 3].
- Fine-tuned on English FUNSD only, LayoutXLM-large reaches SER F1 0.6896 (Chinese), 0.519 (Japanese), 0.5905 (German), vs 0.9161 / 0.8033 / 0.8361 when fine-tuned on each language [Xu 2021, Tables 2-3].
- The text-only XLM-RoBERTa-base drops further, for example Chinese 0.8774 to 0.4144 [Xu 2021, Tables 2-3]. The authors read the smaller drop of LayoutXLM as evidence that it "can capture the common layout invariance among different languages" [Xu 2021, Sec. 4, text on Table 3].
- Translating XFUND forms into English with M2M100 before running an English-trained LiLT gives lower F1 than direct zero-shot testing in every language (for example German 0.49 direct vs 0.43 translated) [Kastanas 2023, Table 4].
- These are token labelling tasks on forms, not region detection; they show how text-dependent layout models degrade, not how detectors do.

##### 2.6 Within-script shift for comparison

- HJDataset's Faster R-CNN, applied zero-shot to another Japanese publication, scores 38.959 mAP; trained on 4 pages of the new publication from HJDataset weights it scores 81.638, and from COCO weights 69.925 [Shen 2020, Table 5].
- This drop happens with no script change, which is a reminder that cross-dataset drops in Section 2.2 cannot be credited to language alone.

#### 3. Results table

Drop = in-domain minus cross, in the printed unit. "In-domain" is the model trained on the test language and tested on that same test set, unless the conditions column says otherwise. Values come from different papers, metrics and splits and must not be compared across rows.

| Train script / language | Test script / language | In-domain | Cross | Drop | Metric | Conditions | Source (location) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| English (Latin) | Hindi (Devanagari) | 0.45 (hi-trained) | 0.18 | 0.27 | mAP (IoU range not stated in Table 5) | YOLOv10x, IndicDLP language subsets, fine-tuned per language | [Nath 2025, Table 5] |
| English (Latin) | Tamil (Tamil) | 0.49 (ta-trained) | 0.18 | 0.31 | mAP (IoU range not stated in Table 5) | as above | [Nath 2025, Table 5] |
| Hindi (Devanagari) | English (Latin) | 0.39 (en-trained) | 0.18 | 0.21 | mAP (IoU range not stated in Table 5) | as above | [Nath 2025, Table 5] |
| Hindi (Devanagari) | Marathi (Devanagari, same script) | 0.55 (mr-trained) | 0.27 | 0.28 | mAP (IoU range not stated in Table 5) | as above; same script | [Nath 2025, Table 5] |
| Hindi (Devanagari) | Gujarati (Gujarati, other script) | 0.42 (gu-trained) | 0.19 | 0.23 | mAP (IoU range not stated in Table 5) | as above; different script | [Nath 2025, Table 5] |
| Bengali (Bengali) | Assamese (Bengali, same script) | 0.55 (as-trained) | 0.26 | 0.29 | mAP (IoU range not stated in Table 5) | as above; same script | [Nath 2025, Table 5] |
| All 12 IndicDLP languages | English | 0.39 (en-only) | 0.50 | -0.11 (gain) | mAP (IoU range not stated in Table 5) | multilingual training vs English-only training | [Nath 2025, Table 5] |
| DocLayNet (~95% English) | IndicDLP (Indic + English) | 85 (IndicDLP-trained) | 41 | 44 | mAP[50:95], paragraph only | YOLOv10x; common labels; domain also differs | [Nath 2025, Supp. Table 7] |
| M6Doc (Chinese + English) | DocLayNet (~95% English) | 69.96 (M6Doc on M6Doc) | 13.45 | 56.51 | mAP@0.5:0.95 | TransDLANet; common DocLayNet labels; in-domain is the source model on its own test set; domain, format and annotation also differ | [Cheng 2023, Supp. Table 6] |
| DocLayNet (~95% English) | M6Doc (Chinese + English) | 71.37 (DocLayNet on DocLayNet) | 16.20 | 55.17 | mAP@0.5:0.95 | as above | [Cheng 2023, Supp. Table 6] |
| Mainly English + Chinese (MinerU-2.5-VLM) | Arabic | 84.8 (English) | 89.2 | -4.4 (none) | PageIoU (layout only) | off-the-shelf; digital-born pages; in-domain = English column | [Li 2026, Table 4; Sec. 4.1] |
| Mainly English + Chinese (MinerU-2.5-VLM) | Arabic | 78.4 (English) | 1.3 | 77.1 | MDPBench overall score (end to end) | off-the-shelf; same benchmark | [Li 2026, Table 2; Sec. 4.1] |
| Mainly English + Chinese (MinerU-2.5-VLM) | Hindi | 78.4 (English) | 9.0 | 69.4 | MDPBench overall score | as above | [Li 2026, Table 2] |
| Training data not stated (RT-DETR, Docling) | Arabic (BCE-Arabic-v1) | 0.541 (DocLayNet English pages) | 0.566 | -0.025 (none) | mAP@0.5:0.95 | off-the-shelf; 400 vs 1,700 pages from different sources; class mapping not described | [Heakl 2025, Table 4] |
| Training data not stated (Surya) | Arabic (BCE-Arabic-v1) | 0.469 (DocLayNet English pages) | 0.381 | 0.088 | mAP@0.5:0.95 | as above | [Heakl 2025, Table 4] |
| Not stated (MinerU-1.2B) | 11 underrepresented languages (mean) | 0.2034 (OmniDocBench en+zh) | 0.6598 | +0.4564 ED (worse) | normalised edit distance, lower is better | end to end; different page sources | [Zhu 2026, Table 2] |
| Latin (cBAD 2017) vs Arabic-script (BADAM), each trained in-script | Arabic and Persian manuscripts | 0.954 (cBAD simple) | 0.924 (BADAM) | 0.030 | baseline F-value (READ-BAD scheme) | same U-Net method on two test sets; not a cross-script transfer | [Kiessling 2019, Table 1] |
| English (FUNSD) | Chinese (XFUND) | 0.9161 (zh-trained) | 0.6896 | 0.2265 | SER F1 | LayoutXLM-large, text + layout + image | [Xu 2021, Tables 2-3] |
| English (FUNSD) | Japanese (XFUND) | 0.8033 (ja-trained) | 0.519 | 0.2843 | SER F1 | LayoutXLM-large | [Xu 2021, Tables 2-3] |
| English (FUNSD) | Chinese (XFUND) | 0.8774 (zh-trained) | 0.4144 | 0.4630 | SER F1 | XLM-RoBERTa-base, text only | [Xu 2021, Tables 2-3] |
| Japanese (HJDataset main pages) | Japanese (another 1939 publication) | 81.638 (4-shot from HJDataset weights) | 38.959 (zero-shot) | 42.679 | mAP@[.5:.95] | Faster R-CNN; same script, different publication; 8 test pages | [Shen 2020, Table 5] |

#### 4. Is layout analysis script-agnostic in practice?

**For (region boxes are mostly script-agnostic when the training set is broad):**
- On all 17 MDPBench languages, PageIoU stays within 85.7-95.4 for dots.mocr, 80.2-94.4 for PaddleOCR-VL and 76.1-91.8 for MinerU-2.5-VLM; MinerU-2.5-VLM's lowest value is on Spanish (76.1), a Latin-script language, not on Arabic, Hindi or Thai [Li 2026, Table 4].
- Off-the-shelf detectors in KITAB-Bench score about the same or higher mAP on Arabic book pages than on English DocLayNet pages, except Surya [Heakl 2025, Table 4].
- The BADAM U-Net, with script-agnostic post-processing, scores only 0.030 F-value lower on Arabic-script manuscripts than on Latin cBAD, each test set with its own training data [Kiessling 2019, Table 1; Sec. 4].
- Palmira, trained on Indic palm leaves, gives plausible qualitative layouts on Arabic, Hebrew and South-East Asian manuscripts with no further training [Sharan 2021, Sec. 6, Fig. 6].

**Against (single-script training does not transfer; script-specific structure breaks lines and order):**
- In the one controlled experiment, single-language detectors lose 20-25 mAP points on unseen languages, even within one domain mix [Nath 2025, Sec. 4.3, Table 5].
- BADAM's recall loss is driven by script-specific phenomena (heaping, vertical writing, slanted calligraphy, poetry columns) [Kiessling 2019, Sec. 4, Fig. 5].
- Right-to-left reading order fails on two-column Arabic pages in strong parsers [Li 2026, Sec. 4.1, Fig. 7].
- Text-dependent models lose 0.23-0.29 SER F1 across languages even with layout features [Xu 2021, Tables 2-3].

**Reading of the evidence (inference, not a sourced claim):** box-level region detection seems close to script-agnostic once a model has seen many languages and layouts; single-language training, text lines and baselines, reading order, and anything that consumes recognised text are not. The two positions are compatible because the "for" evidence comes from models trained on large mixed corpora and the "against" evidence from single-language training.

#### 5. Methods that help

- **Train on many languages and scripts at once.** Full-IndicDLP training beats each single-language model on its own language, for example Hindi 0.52 vs 0.45 and Tamil 0.60 vs 0.49 [Nath 2025, Table 5].
- **Curated visual pre-training, not just more English pages.** YOLOv10x pre-trained on UED-mini (curated DocLayNet + M6Doc, 75K pages) gains 1.9 mAP on IndicDLP over training from scratch, while PubLayNet pre-training loses 2.8 and COCO loses 0.8 [Nath 2025, Table 6].
- Pre-training on IndicDLP raises mAP by 2.8 points on average when fine-tuning on M6Doc and D4LA, and speeds convergence on DocLayNet [Nath 2025, Fig. 4 caption].
- HJDataset pre-training helps few-shot transfer within Japanese (81.638 vs 69.925 mAP from COCO weights) [Shen 2020, Table 5].
- **Synthetic multilingual pages.** dots.ocr's data engine uses Qwen2.5-VL-72B to re-render labelled English documents into target languages while keeping the structure [Li 2025, Sec. 3.3].
- Removing that multilingual data lowers dots.ocr's detection F1 from 0.849 to 0.811 and worsens English and Chinese edit scores [Li 2025, Table 5].
- HoloDP adds schema-driven synthetic mixed-script documents to its 1.35M-page training corpus [Zhu 2026, Sec. 3.2-3.3].
- **Direction-aware architecture.** HoloDP's four-branch module (horizontal, vertical, diagonal, global) plus script-conditioned projection is best on the 11 underrepresented languages; replacing it with cross-attention, H-Reducer or an FC projector raises mixed-script ED from 0.3422 to 0.4079, 0.3788 and 0.3541 [Zhu 2026, Sec. 4; Table 4; Sec. 5.3].
- **Script-agnostic post-processing.** BADAM's baseline extraction (skeletonisation, graph-diameter end points, Douglas-Peucker) is designed to be script- and layout-agnostic [Kiessling 2019, Sec. 3].
- **OCR-free detection vs text-dependent models.** Vision-only detectors avoid the recognition failure mode: MDPBench's layout scores stay high where end-to-end scores collapse [Li 2026, Tables 2 and 4].
- Text-dependent models need multilingual text pre-training: LayoutXLM's multilingual pre-training reduces but does not remove the cross-language gap [Xu 2021, Tables 2-3].
- LayoutLMv3 is distributed with a separate Chinese checkpoint (layoutlmv3-base-chinese), fine-tuned on XFUND-zh and EPHOIE in the official README [Huang 2022 README, "LayoutLMv3 Chinese" section].
- **Machine translation into English does not help** a text-dependent layout model: F1 fell for all seven XFUND languages [Kastanas 2023, Table 4; Sec. 5.3].

#### 6. Tools, code and data (URL and licence)

| Resource | What it is | URL | Licence | Source |
| --- | --- | --- | --- | --- |
| IndicDLP | 121K pages, 11 Indic languages + English, 42 labels | https://indicdlp.github.io/ | Not stated in the paper; arXiv listing of the paper is CC BY-NC-SA 4.0 | [Nath 2025, p. 1] |
| M6Doc | 9,080 pages, Chinese + English, 74 classes | https://github.com/HCIILAB/M6Doc | CC BY-NC-ND 4.0, non-commercial, password on full set | M6Doc README "License" |
| DocLayNet | 80,863 pages, ~95% English | https://github.com/DS4SD/DocLayNet | CDLA-Permissive-1.0 (LICENSE file) | repository LICENSE |
| SCUT-CAB | 4,000 ancient Chinese book pages, 4 physical / 27 logical classes, reading order | https://github.com/HCIILAB/SCUT-CAB_Dataset_Release | CC BY-NC-ND 4.0, non-commercial, password | SCUT-CAB README "License" |
| HisDoc1B | Chinese historical books, 3.16M images | https://github.com/SCUT-DLVCLab/HisDoc1B | CC BY-NC-ND 4.0; application by university or institute staff | HisDoc1B README "License" |
| HJDataset | 2.2K Japanese page scans, 260K layout annotations, reading order | https://github.com/dell-research-harvard/HJDataset | No licence field in the GitHub API on 2026-11-29 | [Shen 2020, Sec. 6] |
| BADAM | 400 Arabic and Persian manuscript pages, baselines | https://doi.org/10.5281/zenodo.3274428 (link as listed in the 2025 survey card; not opened) | "freely licensed" per the paper; exact licence not checked | [Kiessling 2019, Sec. 1] |
| RASAM | Arabic Maghrebi manuscripts, layout + baselines + text | https://github.com/calfa-co/rasam-dataset | Apache-2.0 (GitHub API) | [Vidal-Gorène 2021] metadata |
| Muharaf | 1,644 Arabic handwritten pages (1,216 public, 428 restricted) with line and region polygons | https://github.com/MehreenMehreen/muharaf | Public part CC BY-NC-SA 4.0; 428 restricted images under a proprietary licence | [Saeed 2024, App. D.6] |
| Palmira (Indiscapes2) | Indic palm-leaf region instance segmentation | https://github.com/ihdia/Palmira | MIT (GitHub API) | [Sharan 2021] |
| SeamFormer | Palm-leaf text line segmentation (predecessor of LineTR) | https://github.com/ihdia/seamformer | MIT (GitHub API) | repository |
| LayoutXLM / XFUND | Multilingual text + layout + image model; 7-language form benchmark | https://github.com/microsoft/unilm/tree/master/layoutxlm | CC BY-NC-SA 4.0 (README "License") | [Xu 2021] |
| LayoutLMv3 (incl. Chinese checkpoint) | Text + layout + image model | https://github.com/microsoft/unilm/tree/master/layoutlmv3 | CC BY-NC-SA 4.0 (README "License") | [Huang 2022 README] |
| kraken | Trainable layout analysis, reading order and recognition; README lists right-to-left, BiDi and multi-script support | https://github.com/mittagessen/kraken | Apache-2.0 (GitHub API) | kraken README "Description" |
| KITAB-Bench | Arabic OCR and document benchmark incl. layout | https://github.com/mbzuai-oryx/KITAB-Bench | MIT (GitHub API) | [Heakl 2025] |
| MDPBench | 17-language parsing benchmark incl. layout PageIoU | https://github.com/Yuliang-Liu/MultimodalOCR | MIT (GitHub API, whole repository) | [Li 2026] |
| HoloDP | 13-language benchmark and script-aware parser | https://github.com/NcutLLM/HoloDP | Not stated; paper says "will be available" | [Zhu 2026, Abstract] |
| dots.ocr | Multilingual VLM parser | https://github.com/rednote-hilab/dots.ocr | Not verified today (GitHub API rate limit) | [Li 2025, p. 1] |
| PaddleOCR (PP-StructureV3, PaddleOCR-VL) | Pipeline and VLM parsers | https://github.com/PaddlePaddle/PaddleOCR | Apache-2.0 (GitHub API) | repository |

#### 7. Open questions

- No paper read here trains a line or baseline detector on Latin and tests it on Arabic, Hebrew or vertical Chinese with numbers; BADAM gives only per-script in-domain scores [Kiessling 2019, Table 1].
- How much of IndicDLP's 20-25 point cross-language drop is script and how much is the per-language mix of domains and sources? A domain-matched split would separate them [Nath 2025, Sec. 4.3].
- Is high PageIoU on Arabic and Hindi in MDPBench a sign of script-agnostic detection, or of those languages being in the training data of MinerU-2.5-VLM and dots.mocr? Training language mixes are not given there [Li 2026, Sec. 4.1].
- Reading order for right-to-left and vertical pages has no shared metric across datasets; SCUT-CAB, HJDataset and Muharaf each encode it differently [Cheng 2022, README; Shen 2020, Sec. 4.3; Saeed 2024, p. 7].
- Hebrew is barely covered: no Hebrew layout dataset with reported detection numbers was found in this pass (the 2025 survey card lists Pinkas, 30 pages, text lines only; not opened).
- Do synthetic multilingual re-renderings carry over to historical scripts, where line shape (heaping, slanted baselines) and not text content is the problem? dots.ocr and HoloDP test only modern pages [Li 2025, Sec. 3.3; Zhu 2026, Sec. 3].

#### References

1. [Kiessling 2019] Benjamin Kiessling, Daniel Stökl Ben Ezra, Matthew Thomas Miller. "BADAM: A Public Dataset for Baseline Detection in Arabic-script Manuscripts." Proc. 5th International Workshop on Historical Document Imaging and Processing (HIP 2019), pp. 13-18. DOI 10.1145/3352631.3352648; arXiv https://arxiv.org/abs/1907.04041. Full text read (arXiv PDF).
2. [Nath 2025] Oikantik Nath, Sahithi Kukkala, Mitesh Khapra, Ravi Kiran Sarvadevabhatla. "IndicDLP: A Foundational Dataset for Multi-Lingual and Multi-Domain Document Layout Parsing." ICDAR 2025 (per arXiv listing); arXiv https://arxiv.org/abs/2512.20236 (v1, 23 Dec 2025). Full text read, including supplementary Table 7.
3. [Li 2026] Zhang Li, Zhibo Lin, Qiang Liu, Ziyang Zhang, Shuo Zhang, Zidun Guo, Jiajun Song, Jiarui Zhang, Xiang Bai, Yuliang Liu. "MDPBench: A Benchmark for Multilingual Document Parsing in Real-World Scenarios." arXiv https://arxiv.org/abs/2603.28130 (v1, 30 Mar 2026). Full text read.
4. [Zhu 2026] Mengxiao Zhu, Wencan Ying, Yingjie Cao, Jie Liu, Jiu Sha. "HoloDP: A Multilingual Benchmark Suite and Script-Aware Framework for Document Parsing." Findings of EMNLP 2026, pp. 32453-32470. https://aclanthology.org/2026.findings-emnlp.1525/. Full text read; per-language columns of Table 2 were not used because the PDF text extraction of that table is ambiguous; only the OmniDocBench and mean columns are cited.
5. [Xu 2021] Yiheng Xu, Tengchao Lv, Lei Cui, Guoxin Wang, Yijuan Lu, Dinei Florencio, Cha Zhang, Furu Wei. "LayoutXLM: Multimodal Pre-training for Multilingual Visually-rich Document Understanding." arXiv preprint, 2021. https://arxiv.org/abs/2104.08836 (v3). Full text read.
6. [Cheng 2023] Hiuyi Cheng, Peirong Zhang, Sihang Wu, Jiaxin Zhang, Qiyuan Zhu, Zecheng Xie, Jing Li, Kai Ding, Lianwen Jin. "M6Doc: A Large-Scale Multi-Format, Multi-Type, Multi-Layout, Multi-Language, Multi-Annotation Category Dataset for Modern Document Layout Analysis." CVPR 2023. arXiv https://arxiv.org/abs/2305.08719 (v2). Full text and supplementary read.
7. [Pfitzmann 2022] Birgit Pfitzmann, Christoph Auer, Michele Dolfi, Ahmed S. Nassar, Peter W. J. Staar. "DocLayNet: A Large Human-Annotated Dataset for Document-Layout Analysis." KDD 2022. arXiv https://arxiv.org/abs/2206.01062. Full text read (Sec. 3 language statement).
8. [Shen 2020] Zejiang Shen, Kaixuan Zhang, Melissa Dell. "A Large Dataset of Historical Japanese Documents with Complex Layouts." CVPR 2020 Workshops. arXiv https://arxiv.org/abs/2004.08686. Full text read.
9. [Heakl 2025] Ahmed Heakl, Abdullah Sohail, Mukul Ranjan, Rania Hossam, Ghazi Ahmad, Mohamed El-Geish, Omar Maher, Zhiqiang Shen, Fahad Khan, Salman Khan. "KITAB-Bench: A Comprehensive Multi-Domain Benchmark for Arabic OCR and Document Understanding." arXiv https://arxiv.org/abs/2502.14949 (arXiv comment: ACL 2025). Full text read.
10. [Saeed 2024] Mehreen Saeed, Adrian Chan, Anupam Mijar, Joseph Moukarzel, Georges Habchi, Carlos Younes, Amin Elias, Chau-Wai Wong, Akram Khater. "Muharaf: Manuscripts of Handwritten Arabic Dataset for Cursive Text Recognition." NeurIPS 2024 Datasets and Benchmarks Track. arXiv https://arxiv.org/abs/2406.09630. Full text read.
11. [Vidal-Gorène 2021] Chahan Vidal-Gorène, Noëmie Lucas, Clément Salah, Aliénor Decours-Perez, Boris Dupin. "RASAM – A Dataset for the Recognition and Analysis of Scripts in Arabic Maghrebi." ICDAR 2021 Workshops, LNCS, pp. 265-281. DOI 10.1007/978-3-030-86198-8_19. Only Crossref metadata and the repository licence were read; the HAL full text was blocked, so no results from this paper are cited.
12. [Sharan 2021] S P Sharan, Sowmya Aitha, Amandeep Kumar, Abhishek Trivedi, Aaron Augustine, Ravi Kiran Sarvadevabhatla. "Palmira: A Deep Deformable Network for Instance Segmentation of Dense and Uneven Layouts in Handwritten Manuscripts." arXiv https://arxiv.org/abs/2108.09436 (21 Aug 2021). Full text read; venue not verified here.
13. [Agrawal 2024] Vaibhav Agrawal, Niharika Vadlamudi, Muhammad Waseem, Amal Joseph, Sreenya Chitluri, Ravi Kiran Sarvadevabhatla. "LineTR: Unified Text Line Segmentation for Challenging Palm Leaf Manuscripts." ICPR 2024 (per project page BibTeX). https://ihdia.iiit.ac.in/LineTR/. Only the project page was read; its results table is an image and no numbers are cited.
14. [Cheng 2022] Hiuyi Cheng, Cheng Jian, Sihang Wu, Lianwen Jin. "SCUT-CAB: A New Benchmark Dataset of Ancient Chinese Books with Complex Layouts for Document Layout Analysis." ICFHR 2022, LNCS, pp. 436-451. DOI 10.1007/978-3-031-21648-0_30. Paper full text not read; claims come from the official README https://github.com/HCIILAB/SCUT-CAB_Dataset_Release.
15. [Shi 2025] Yongxin Shi, Dezhi Peng, Yuyi Zhang, Jiahuan Cao, Lianwen Jin. "A large-scale dataset for Chinese historical document recognition and analysis" (HisDoc1B). Scientific Data 12, 169 (2025). DOI 10.1038/s41597-025-04495-x. Only the official README and OpenAlex record were read; cited for licence and access only.
16. [Hu 2024] Xingjian Hu, Baole Wei, Liangcai Gao, Jun Wang. "SegHist: A General Segmentation-based Framework for Chinese Historical Document Text Line Detection." arXiv https://arxiv.org/abs/2406.15485. Full text read; evaluates on CHDAC, MTHv2 and ICDAR2019 HDRC Chinese.
17. [Li 2025] Yumeng Li, Guang Yang, Hao Liu, Bowen Wang, Colin Zhang. "dots.ocr: Multilingual Document Layout Parsing in a Single Vision-Language Model." arXiv https://arxiv.org/abs/2512.02498 (v4, 17 Dec 2025). Full text read (Sec. 3.3, Table 5).
18. [Kastanas 2023] Sotirios Kastanas, Shaomu Tan, Yi He. "Document AI: A Comparative Study of Transformer-Based, Graph-Based Models, and Convolutional Neural Networks For Document Layout Analysis." arXiv https://arxiv.org/abs/2308.15517. Full text read.
19. [Kurar Barakat 2020] Berat Kurar Barakat, Ahmad Droby, Reem Alaasam, Boraq Madi, Irina Rabaev, Raed Shammes, Jihad El-Sana. "Unsupervised deep learning for text line segmentation." arXiv https://arxiv.org/abs/2003.08632 (v2, 24 Oct 2020). Full text read (dataset description of VML-AHTE only).
20. [Huang 2022 README] LayoutLMv3 official README (Yupan Huang, Tengchao Lv, Lei Cui, Yutong Lu, Furu Wei; paper "LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking", ACM MM 2022, arXiv https://arxiv.org/abs/2204.08387). https://github.com/microsoft/unilm/blob/master/layoutlmv3/README.md. Only the README was read (model list, Chinese fine-tuning section, licence); the paper itself was not read for this section.

---

## Chapter 4. Layout structure: single, multi-column, non-Manhattan, dense pages, tables and reading order

Axis: what happens to layout analysis, reading order and table recognition when the page structure changes, and what helps. Researched 2026-11-29. Every claim carries a tag that points to the reference list at the end. All gaps are computed by this section from numbers printed in one paper, with one model and one metric; the computation is given in the table.

#### Summary (5 lines)

1. Page structure is a domain shift of its own: on OmniDocBench, every listed parser and VLM has a worse reading-order edit distance on "complex" pages than on single-column pages (for example Qwen2-VL-72B 0.066 against 0.394) [Ouyang 2025, Table 5].
2. Detectors trained on one structural family drop sharply on another: a Mask R-CNN trained on PubLayNet scores 93 mAP on PubLayNet but 30 on DocLayNet, while a DocLayNet-trained one loses less (78 to 59) [Pfitzmann 2022, Table 5]; free-style "Reports" and "Others" pages are the hardest in the ICDAR 2023 DocLayNet competition [Auer 2023, Table 1].
3. Reading-order models trained on Word-born pages (ReadingBank) degrade with column count: LayoutReader falls from 0.988 BLEU-4 on single-column to 0.595 on three-column OmniDocBench pages, below plain XY-cut (0.702) [Liu 2025, Table 5].
4. Historical newspapers combine density, many columns and old typefaces: a model trained on one German newspaper keeps paragraph F1 (0.95 to 0.90) on unseen titles but loses tables (0.90 to 0.67) and headers (0.80 to 0.40) [Schultze 2025, Tables 4 and 10].
5. For tables, the cross-domain loss is mostly in exact structure, not in cell-level similarity: TATR trained on FinTabNet reaches 0.787 exact match in-domain but 0.417 on ICDAR-2013, and aligning plus combining datasets lifts ICDAR-2013 to 0.810 [Smock 2023, Tables 4 and 5].

#### Findings

##### 1. Classical rule-based methods and the Manhattan assumption

- Shafait, Keysers and Breuel evaluated six classical page-segmentation algorithms (x-y cut, smearing, whitespace analysis, constrained text-line finding, Docstrum and Voronoi) on UW-III, and state that their error-type score identifies "several specific flaws" in individual methods [Shafait 2008, abstract]. The full text is not open; the abstract gives no per-algorithm numbers, so none are reported here.
- The PRImA layout dataset was built with an explicit emphasis on "both complex and simple layouts" of contemporary documents, including colour originals, because earlier datasets did not represent complex layouts [Antonacopoulos 2009, abstract]. Full text not open; abstract only.
- In the ICDAR 2017 competition on documents with complex layouts (RDCL2017), seven methods were compared (five submitted, one commercial, one open-source system); the organisers conclude that there is "still a considerable need" for methods robust to layout challenges, especially non-textual content [Clausner 2017, abstract]. Full text not open; abstract only.
- On OmniDocBench reading order, plain XY-cut reaches 0.895 BLEU-4 on single-column pages but 0.695 on double-column, 0.702 on three-column and 0.717 on complex pages [Liu 2025, Table 5]. The authors of XY-Cut++ state that existing methods "struggle with complex layouts (e.g., multi-column newspapers)" [Liu 2025, abstract].
- What helps for rule-based ordering: XY-Cut++ (pre-masking of spanning elements, multi-granularity segmentation, cross-modal matching) raises BLEU-4 to 0.993 / 0.951 / 0.967 / 0.901 on single / double / three-column / complex OmniDocBench pages [Liu 2025, Table 5], and to 0.986 on its complex DocBench-100 subset against 0.749 for XY-cut [Liu 2025, Table 4]. The paper does not say whether these tables use ground-truth or detected blocks; it describes both protocols but does not tie either to a table [Liu 2025, Sec. 3.2, 3.4, 5.1].

##### 2. Learned detectors across layout families

- DocLayNet cross-dataset test (Mask R-CNN R50, mAP@0.5:0.95 on common labels): trained on PubLayNet, 93 on PubLayNet, 34 on DocBank, 30 on DocLayNet; trained on DocLayNet, 59 on PubLayNet, 47 on DocBank, 78 on DocLayNet [Pfitzmann 2022, Table 5]. For the PubLayNet-trained model, Table mAP falls from 95 to 49 and Figure from 96 to 23 on DocLayNet [Pfitzmann 2022, Table 5]. The authors note that label sets and list clustering differ between datasets, so Text mAP is depressed by annotation style, not only by layout [Pfitzmann 2022, Sec. 5 "Dataset Comparison"].
- DocLayNet's own split is by document; a page-wise random split raises mAP from 72 to 84 (11 classes) and from 78 to 87 (5 classes), which the authors attribute to documents having "a unique styling" [Pfitzmann 2022, Table 4 and Sec. 5]. Layout style therefore leaks between pages of one document, and page-wise splits overstate generalisation.
- The DocLayNet paper describes its six categories (Financial Reports, Manuals, Scientific Articles, Laws & Regulations, Patents, Government Tenders) and says Financial Reports and Manuals carry "a large amount of free-style layouts" [Pfitzmann 2022, Sec. 3]; it does not print mAP per document category (checked in the arXiv v1 text).
- Per-category numbers exist for the ICDAR 2023 competition test set (498 new pages, scored per category and averaged equally): the organisers' YOLOv5-m baseline trained only on DocLayNet scores 0.70 on Patents, 0.52 on Manuals, 0.38 on Reports and 0.35 on the new "Others" category; the winning team (docdog) scores 0.84 / 0.69 / 0.66 / 0.62 [Auer 2023, Table 1]. The paper names the "diverse, free-style layouts" of Reports and Others as the bigger challenge and Patents as the most uniform [Auer 2023, Sec. on results].
- On OmniDocBench's layout subset, mAP varies far more by page type than by model: DiT-L scores 66.13 on academic literature but 23.65 on newspapers, 3.40 on exam papers and 0.21 on notes; DocLayout-YOLO (v10m) scores 64.64 / 57.54 / 35.40 / 9.54 on the same types [Ouyang 2025, Table 6]. The paper does not state each detector's training data in that table, so part of the spread is label-set mismatch, not structure alone.
- PubLayNet's authors state that models trained on it "accurately recognize the layout of scientific articles" [Zhong 2019, abstract]; the cross-dataset numbers above show that this does not extend to free-style corporate pages [Pfitzmann 2022, Table 5].

##### 3. VLM and pipeline parsers on multi-column, magazine and newspaper pages

- OmniDocBench reading order (normalised edit distance, lower is better; mean over pages): Qwen2-VL-72B 0.066 single, 0.145 double, 0.204 three-column, 0.394 complex; InternVL2-76B 0.082 / 0.312 / 0.682 / 0.444; GPT-4o 0.109 / 0.204 / 0.254 / 0.426; MinerU 0.311 / 0.101 / 0.117 / 0.385 [Ouyang 2025, Table 5]. The subset sizes are 477 single, 126 double, 45 three-column and 213 complex pages (120 more are "one & more mixed") [Ouyang 2025, Table S3]. The paper reports that MinerU wrongly merges columns on complex layouts [Ouyang 2025, discussion of Table 5; section not recorded].
- OmniDocBench text edit distance by page type: newspapers are the worst or near-worst type for every general VLM (Qwen2-VL-72B 0.676 against 0.085 on academic papers; InternVL2-76B 0.903; GPT-4o 0.751), while the pipeline MinerU scores 0.171 on newspapers [Ouyang 2025, Table 3]. Magazines sit between (Qwen2-VL-72B 0.071, MinerU 0.072) [Ouyang 2025, Table 3]. The newspaper subset has 111 pages and the magazine subset 97 [Ouyang 2025, Table S3].
- These numbers are from the OmniDocBench v2 arXiv version (March 2025) with the model versions of that time; this section found no per-column breakdown for newer parsers (see open questions).

##### 4. Historical newspapers against book and modern pages

- Chronicling Germany: 801 pages (1617–1933), up to 500 elements per page, 651 train / 50 val / 80 in-distribution test / 20 out-of-distribution test pages; the OoD pages come from five newspapers absent from training (1813–1930) [Schultze 2025, Tables 1 and 3, Sec. 3]. The authors attribute difficulty to dense layouts and the Fraktur typeface, which differs from the Antiqua fonts of most training data [Schultze 2025, section not recorded].
- Their dhSegment-style U-Net (ResNet-50 encoder, trained only on in-distribution pages) gets pixel F1 0.95 (paragraph), 0.90 (table), 0.80 (header), 0.69 (heading) in-distribution, and 0.90 / 0.67 / 0.40 / 0.50 on OoD newspapers [Schultze 2025, Table 4 col. "iD only" and Table 10]. Vertical and horizontal separators drop from 0.72 / 0.73 to 0.58 / 0.57 [same tables].
- The American Stories pipeline (YOLOv8, trained on US newspapers) applied zero-shot to Chronicling Germany gets table F1 0.45 in-distribution and 0.16 OoD, and header F1 0.26 and 0.07 [Schultze 2025, Tables 4 and 10, column "Dell et al."]; the authors could not fine-tune it [Schultze 2025, Sec. 4.1].
- American Stories itself reports layout mAP@50:95 of 63.48 overall, 88.64 headlines and 91.31 articles on ten hand-labelled full-page scans, and rule-based headline–article association F1 of 97.0 on 214 pairs [Dell 2023, Table 2]. Articles spanning several boxes (about 3.8%) or pages (0.2%) are not linked in that release [Dell 2023, Sec. on article association]. Ten pages is a small evaluation set.
- Newspaper Navigator (Faster R-CNN R50-FPN, trained on WWI-era Beyond Words annotations) reports one-class AP of 75.1% on its validation set, 48.1% on 500 pages from 1875–1900 and 12.1% on 500 pages from 1850–1875; headlines fall to 51.6% and 21.2% [Lee 2020, Tables 2 and 4, Sec. 9.1]. Table 4 does not restate the IoU range of Table 2 [Lee 2020, Sec. 6 and 9.1]. Older pages are denser and less illustrated, so this gap mixes layout, period and print quality.
- What helps: Chronicling Germany uses a region-then-line pipeline (layout segmentation, then baseline detection, then line OCR); its baseline detector reaches F1 0.917 at IoU > 0.7 [Schultze 2025, Table 5], and the full pipeline reaches 0.065 character distance in-distribution and 0.080 OoD [Schultze 2025, Table 7]. Reading order in this dataset is assigned automatically and not evaluated [Schultze 2025, Sec. 3].

##### 5. Reading order: ReadingBank, LayoutReader and its limits

- ReadingBank: 500,000 English pages from 210,000 Word documents, reading order taken from the DocX XML and word boxes from PDF renderings, split 400k / 50k / 50k [Wang 2021, Sec. 3]. The left-to-right, top-to-bottom heuristic already scores 0.6972 average page-level BLEU on its test set [Wang 2021, Table 1 and Table 2]; ReadingBank does not report results by column count.
- LayoutReader (LayoutLM encoder) reaches 0.9819 BLEU and 1.75 ARD; the layout-only variant 0.9732 BLEU, the text-only UniLM variant 0.8765 [Wang 2021, Table 2]. When trained on ordered input and tested on token-shuffled input, BLEU falls from 0.9819 to 0.1783 [Wang 2021, Tables 3 and 4, r = 0%]: the model leans on the input order it was given.
- On other layout families, a LayoutReader-type baseline (described as LayoutLMv3-based, fine-tuned on 500k samples; checkpoint not named) drops from 0.988 BLEU-4 on single-column OmniDocBench pages to 0.831 on double and 0.595 on three-column pages, and from 0.844 on regular to 0.656 on complex DocBench-100 pages [Liu 2025, Tables 4 and 5, Sec. 5.2].
- Hierarchical models: Detect-Order-Construct predicts objects, their reading order and a document tree jointly and reports reading-order REDS of 0.9319 on text regions of Comp-HRDoc against 0.7741 for a re-implemented relation baseline [Wang 2024, Table 6]. Comp-HRDoc is built from HRDoc-Hard (scientific papers), so this does not test newspapers or magazines [Wang 2024, Sec. on Comp-HRDoc].

##### 6. Table structure across domains

- PubTables-1M contains nearly one million tables from scientific articles, with a canonicalisation step against over-segmentation [Smock 2022, abstract].
- TATR, same architecture throughout: trained on FinTabNet.a1 it reaches 0.787 exact-match accuracy (Acc_Con) on its own test set but 0.417 on the original ICDAR-2013; trained on PubTables-1M it reaches 0.8326 in-domain and 0.647 / 0.753 on original / corrected ICDAR-2013; trained on PubTables-1M + aligned FinTabNet.a6 it reaches 0.810 on corrected ICDAR-2013 [Smock 2023, Tables 3, 4 and 5]. GriTS_Con moves much less (0.9796 in-domain against 0.9390 on ICDAR-2013 for FinTabNet.a1) [Smock 2023, Tables 4 and 5]. The authors attribute most of the gain to canonicalising annotations, i.e. to label consistency rather than layout [Smock 2023, abstract].
- On OmniDocBench tables, rotated tables are the largest structural failure: RapidTable 25.2 with rotation against 83.7 without; GOT-OCR 8.5 against 76.3 [Ouyang 2025, Table 7]. Merged cells cost between 4.6 (PaddleOCR, 70.6 against 75.2) and 19.7 points (InternVL2-8B, 58.7 against 78.4) across the six listed models [Ouyang 2025, Table 7]. The caption does not name the metric; Sec. 4.3 says tables are scored with TEDS and normalised edit distance [Ouyang 2025, Table 7 and Sec. 4.3].
- Historical tables (GloSAT, 500 logbook pages, Cascade R-CNN): table detection transfers well (CascadeTabNet without fine-tuning, F1 0.98), but cell structure does not: individual-cell weighted F1 is 0.05 without post-processing and 0.39 with it; coarse-segment annotation lifts it to 0.37 and 0.75 [GloSAT repo README, results tables; Ziomek 2021, abstract]. The paper's abstract states that post-processing strongly affects performance and that table type matters more than page style [Ziomek 2021, abstract]. Numbers here come from the repository README, which says it uses the same checkpoints as the HIP 2021 paper.
- TableVision (historical election returns) reports that the best open-source reader reproduced 99.0% of digits but placed only 83.7% in the correct cell on seven clean panels, and Amazon Textract filed 1 of 1,494 figures correctly on three degraded 1888 pages, against 99.2% for their sum-check method [Zhou 2026, abstract]. Only the abstract was read.

##### 7. Methods that help (across the findings)

- Training data covering many layout families narrows cross-family gaps (DocLayNet-trained 78 to 59, against PubLayNet-trained 93 to 30) [Pfitzmann 2022, Table 5].
- Explicit structure handling for ordering: hierarchical masking of spanning elements [Liu 2025, Tables 4 and 5]; joint detect-order-construct trees [Wang 2024, Table 6].
- Region-then-line pipelines on newspapers keep text quality on unseen titles (character distance 0.065 iD, 0.080 OoD) [Schultze 2025, Table 7].
- Label alignment across table datasets matters as much as more data [Smock 2023, Table 5 and abstract]; coarser target units and post-processing matter for historical tables [GloSAT repo README].

#### Results table

Gap = (easier or in-domain score) minus (harder or cross-domain score) for higher-is-better metrics; (harder) minus (easier) for edit distances. Absolute points in the printed unit. All pairs are from one paper, one model and one metric.

| Train data | Test data or layout subset | Score (easy / hard) | Gap | Metric | Conditions | Source, location |
| --- | --- | --- | --- | --- | --- | --- |
| PubLayNet | PubLayNet test / DocLayNet test | 93 / 30 | 63 | mAP@0.5:0.95, common labels (Figure, Sec-header, Table, Text) | Mask R-CNN R50; labels down-mapped before training | [Pfitzmann 2022, Table 5] |
| DocLayNet | DocLayNet test / PubLayNet test | 78 / 59 | 19 | same | same | [Pfitzmann 2022, Table 5] |
| DocLayNet (page-wise split) vs document-wise split | DocLayNet, 11 classes | 84 / 72 | 12 (overestimate) | mAP@0.5:0.95 | Mask R-CNN R50 | [Pfitzmann 2022, Table 4] |
| DocLayNet train only | ICDAR 2023 test: Patents / Others | 0.70 / 0.35 | 0.35 | mAP per category (competition metric) | YOLOv5-m baseline, 1024x1024, from scratch, 80 epochs | [Auer 2023, Table 1] |
| DocLayNet (+ team-specific data) | ICDAR 2023 test: Patents / Others | 0.84 / 0.62 | 0.22 | same | winning team docdog; ensemble details per team | [Auer 2023, Table 1] |
| unstated in table | OmniDocBench layout: academic / newspaper | 66.13 / 23.65 | 42.48 | mAP (IoU range unstated) | DiT-L (ViT-L) | [Ouyang 2025, Table 6] |
| unstated (synthetic pre-training per paper) | OmniDocBench layout: academic / newspaper | 64.64 / 57.54 | 7.10 | same | DocLayout-YOLO v10m | [Ouyang 2025, Table 6] |
| n/a (general VLM) | OmniDocBench reading order: single / complex | 0.066 / 0.394 | 0.328 | normalised edit distance, lower better | Qwen2-VL-72B, end-to-end | [Ouyang 2025, Table 5] |
| n/a (general VLM) | OmniDocBench reading order: single / three-column | 0.082 / 0.682 | 0.600 | same | InternVL2-76B | [Ouyang 2025, Table 5] |
| n/a (pipeline) | OmniDocBench reading order: double / complex | 0.101 / 0.385 | 0.284 | same | MinerU (version of early 2025) | [Ouyang 2025, Table 5] |
| n/a (general VLM) | OmniDocBench text: academic / newspaper | 0.085 / 0.676 | 0.591 | text edit distance, lower better | Qwen2-VL-72B | [Ouyang 2025, Table 3] |
| 500k samples (LayoutLMv3-based; checkpoint unstated) | OmniDocBench reading order: single / three-column | 0.988 / 0.595 | 0.393 | BLEU-4 | text blocks only; GT vs detected blocks unstated | [Liu 2025, Table 5] |
| none (rule-based) | OmniDocBench reading order: single / double | 0.895 / 0.695 | 0.200 | BLEU-4 | XY-cut; same protocol caveat | [Liu 2025, Table 5] |
| ReadingBank (ordered input, r = 0%) | ReadingBank test, ordered / shuffled input | 0.9819 / 0.1783 | 0.8036 | average page-level BLEU | LayoutReader (LayoutLM base) | [Wang 2021, Tables 3 and 4] |
| Chronicling Germany train (Kölnische Zeitung + others) | iD test / OoD newspapers: table | 0.90 / 0.67 | 0.23 | pixel F1 per class | U-Net, ResNet-50 encoder, 512x512 crops at 0.5 scale | [Schultze 2025, Table 4 "iD only", Table 10] |
| same | iD / OoD: header | 0.80 / 0.40 | 0.40 | same | same | [Schultze 2025, Tables 4 and 10] |
| same | iD / OoD: paragraph | 0.95 / 0.90 | 0.05 | same | same | [Schultze 2025, Tables 4 and 10] |
| US newspapers (American Stories) | Chronicling Germany iD / OoD: table | 0.45 / 0.16 | 0.29 | pixel F1 | YOLOv8 pipeline of Dell et al., zero-shot | [Schultze 2025, Tables 4 and 10] |
| Beyond Words (WWI-era) | validation / pages 1850–1875 | 75.1 / 12.1 | 63.0 | AP, one class (Table 2: COCO 0.5:0.95; Table 4 IoU unstated) | Faster R-CNN R50-FPN | [Lee 2020, Tables 2 and 4] |
| FinTabNet.a1 | FinTabNet.a1 test / ICDAR-2013 original | 0.787 / 0.417 | 0.370 | Acc_Con (exact match) | TATR | [Smock 2023, Tables 4 and 5] |
| FinTabNet.a1 | same | 0.9796 / 0.9390 | 0.0406 | GriTS_Con | TATR | [Smock 2023, Tables 4 and 5] |
| PubTables-1M | PubTables-1M test / ICDAR-2013 corrected (a3) | 0.8326 / 0.753 | 0.080 | Acc_Con | TATR, "current" training procedure | [Smock 2023, Tables 3 and 5] |
| n/a (OCR-based) | OmniDocBench tables: without / with rotation | 83.7 / 25.2 | 58.5 | metric unstated in caption (TEDS or edit distance per Sec. 4.3) | RapidTable | [Ouyang 2025, Table 7] |
| GloSAT (fine-tuned) | GloSAT: coarse segments / individual cells | 0.75 / 0.39 | 0.36 | weighted F1 | Cascade R-CNN + post-processing, without automatic table detection | [GloSAT repo README] |

#### Tools and code

| Tool or resource | Repository | Licence | Note |
| --- | --- | --- | --- |
| OmniDocBench (data + evaluation, layout and page-type attributes) | https://github.com/opendatalab/OmniDocBench | Apache-2.0 (GitHub API) | per-attribute scoring is what gives the column breakdowns above |
| DocLayNet | https://github.com/DS4SD/DocLayNet | GitHub reports NOASSERTION; check the repo/data card | page metadata includes document category, so per-category scoring is possible |
| Table Transformer (TATR), PubTables-1M, FinTabNet.c / ICDAR-2013.c alignment | https://github.com/microsoft/table-transformer | MIT | [Smock 2022; Smock 2023] |
| LayoutReader / ReadingBank | https://github.com/microsoft/unilm/tree/master/layoutreader | MIT (unilm repository) | [Wang 2021] |
| Comp-HRDoc (Detect-Order-Construct benchmark) | https://github.com/microsoft/CompHRDoc | MIT | [Wang 2024] |
| Chronicling Germany code / data | https://github.com/Digital-History-Bonn/Chronicling-Germany-Code ; https://gitlab.uni-bonn.de/digital-history/Chronicling-Germany-Dataset | code: EUPL v1.2 (LICENSE file); paper CC BY 4.0 | region-then-baseline-then-OCR pipeline |
| American Stories | https://github.com/dell-research-harvard/AmericanStories | no licence reported by GitHub API; dataset CC BY (version to confirm on the dataset card) | [Dell 2023] |
| Newspaper Navigator | https://github.com/LibraryOfCongress/newspaper-navigator | Unlicense (public domain) | [Lee 2020] |
| GloSAT table dataset and code | https://github.com/stuartemiddleton/glosat_table_dataset | README shows CC BY 4.0 badge; GitHub API reports none | mmdetection 1.2.0, Cascade R-CNN |
| XY-Cut++ | no repository given in the paper | n/a | evaluation script "will be released" [Liu 2025] |

#### Open questions

1. No source found prints DocLayNet test mAP per original document category (Financial, Manuals, Scientific, Laws, Patents, Tenders) for a fixed detector. This repository's DocLayNet runs (`runs/20261128-experimenter-*-doclaynet`) could be re-scored per `doc_category` to fill this.
2. OmniDocBench per-column reading-order numbers are only published for early-2025 models; current two-stage parsers (PaddleOCR-VL, MinerU2.5, dots.ocr) report only overall reading-order edit distance. Does the single-to-complex gap shrink for them?
3. XY-Cut++ does not say whether its OmniDocBench and DocBench-100 tables use ground-truth or detected blocks, nor which LayoutReader-type checkpoint it ran; the LayoutReader drop should be re-measured with a named checkpoint on ground-truth blocks.
4. There is no reading-order ground truth for historical newspapers in Chronicling Germany (order is automatic and uncorrected) and American Stories links only headline to first article box; cross-column article continuation remains unevaluated.
5. Cross-domain table numbers (FinTabNet to ICDAR-2013) mix layout, rendering and annotation conventions; [Smock 2023] suggests label alignment dominates. A test that holds annotation style fixed and varies only structure (ruled vs unruled, rotated, merged cells) is missing outside OmniDocBench's small table subset.
6. The Newspaper Navigator period gap (75.1 to 12.1 AP) mixes layout density, print quality and class frequency; no study separates them.

#### References

1. **[Ouyang 2025]** L. Ouyang, Y. Qu, H. Zhou, J. Zhu, R. Zhang, Q. Lin, B. Wang, Z. Zhao, M. Jiang, X. Zhao, J. Shi, F. Wu, P. Chu, M. Liu, Z. Li, C. Xu, B. Zhang, B. Shi, Z. Tu, C. He. "OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations." CVPR 2025. DOI 10.1109/CVPR52734.2025.02313; arXiv:2412.07626 (v2 HTML read, table numbers from v2): https://arxiv.org/abs/2412.07626
2. **[Pfitzmann 2022]** B. Pfitzmann, C. Auer, M. Dolfi, A. S. Nassar, P. Staar. "DocLayNet: A Large Human-Annotated Dataset for Document-Layout Analysis." KDD 2022. DOI 10.1145/3534678.3539043; arXiv:2206.01062 (v1 PDF read): https://arxiv.org/abs/2206.01062
3. **[Auer 2023]** C. Auer, A. Nassar, M. Lysak, M. Dolfi, N. Livathinos, P. Staar. "ICDAR 2023 Competition on Robust Layout Segmentation in Corporate Documents." ICDAR 2023, LNCS. DOI 10.1007/978-3-031-41679-8_27; arXiv:2305.14962 (ar5iv HTML read): https://arxiv.org/abs/2305.14962
4. **[Zhong 2019]** X. Zhong, J. Tang, A. Jimeno Yepes. "PubLayNet: Largest Dataset Ever for Document Layout Analysis." ICDAR 2019. DOI 10.1109/ICDAR.2019.00166. Abstract only used.
5. **[Schultze 2025]** C. Schultze, N. Kerkfeld, K. Kuebart, P. Weber, M. Wolter, F. Selgert. "Chronicling Germany: An Annotated Historical Newspaper Dataset." arXiv:2401.16845v4 (revised 13 June 2025); the paper states it was reviewed on OpenReview (forum YHDfqvtye9) but the arXiv page does not name the venue. https://arxiv.org/abs/2401.16845
6. **[Dell 2023]** M. Dell, J. Carlson, T. Bryan, E. Silcock, A. Arora, Z. Shen, L. D'Amico-Wong, Q. Le, P. Querubin, L. Heldring. "American Stories: A Large-Scale Structured Text Dataset of Historical U.S. Newspapers." arXiv:2308.12477v1, 2023 (preprint). https://arxiv.org/abs/2308.12477
7. **[Lee 2020]** B. C. G. Lee, J. Mears, E. Jakeway, M. Ferriter, C. Adams, N. Yarasavage, D. Thomas, K. Zwaard, D. S. Weld. "The Newspaper Navigator Dataset: Extracting Headlines and Visual Content from 16 Million Historic Newspaper Pages in Chronicling America." CIKM 2020. DOI 10.1145/3340531.3412767; arXiv:2005.01583 (v1 HTML read): https://arxiv.org/abs/2005.01583
8. **[Wang 2021]** Z. Wang, Y. Xu, L. Cui, J. Shang, F. Wei. "LayoutReader: Pre-training of Text and Layout for Reading Order Detection." EMNLP 2021. DOI 10.18653/v1/2021.emnlp-main.389; arXiv:2108.11591 (PDF read): https://arxiv.org/abs/2108.11591
9. **[Liu 2025]** S. Liu, Y. Li, J. Wei. "XY-Cut++: Advanced Layout Ordering via Hierarchical Mask Mechanism on a Novel Benchmark." arXiv:2504.10258 (first posted April 2025; v3 of 28 January 2026 read), preprint. https://arxiv.org/abs/2504.10258
10. **[Wang 2024]** J. Wang, K. Hu, Z. Zhong, L. Sun, Q. Huo. "Detect-Order-Construct: A Tree Construction based Approach for Hierarchical Document Structure Analysis." Pattern Recognition, 2024. DOI 10.1016/j.patcog.2024.110836; arXiv:2401.11874 (v2 HTML read): https://arxiv.org/abs/2401.11874
11. **[Smock 2022]** B. Smock, R. Pesala, R. Abraham. "PubTables-1M: Towards comprehensive table extraction from unstructured documents." CVPR 2022. DOI 10.1109/CVPR52688.2022.00459; arXiv:2110.00061. Abstract only used. https://arxiv.org/abs/2110.00061
12. **[Smock 2023]** B. Smock, R. Pesala, R. Abraham. "Aligning Benchmark Datasets for Table Structure Recognition." ICDAR 2023, LNCS. DOI 10.1007/978-3-031-41734-4_23; arXiv:2303.00716 (v2 HTML read): https://arxiv.org/abs/2303.00716
13. **[Ziomek 2021]** J. Ziomek, S. E. Middleton. "GloSAT Historical Measurement Table Dataset: Enhanced Table Structure Recognition Annotation for Downstream Historical Data Rescue." 6th International Workshop on Historical Document Imaging and Processing (HIP@ICDAR 2021). DOI 10.1145/3476887.3476890. Abstract only used (via Semantic Scholar); an open PDF is listed at https://eprints.soton.ac.uk/450279/ but was not read.
14. **[GloSAT repo README]** S. E. Middleton et al. "glosat_table_dataset" repository README, results tables (stated to use the HIP 2021 checkpoints). https://github.com/stuartemiddleton/glosat_table_dataset (read 2026-11-29).
15. **[Zhou 2026]** T. Y. Zhou, J. M. Snyder Jr. "TableVision: Recovering Verified Structure from Historical Tables." arXiv:2610.17448v1, 12 October 2026, preprint. Abstract only used. https://arxiv.org/abs/2610.17448
16. **[Shafait 2008]** F. Shafait, D. Keysers, T. M. Breuel. "Performance Evaluation and Benchmarking of Six-Page Segmentation Algorithms." IEEE TPAMI 30(6):941–954, 2008. DOI 10.1109/TPAMI.2007.70837. Full text not open (OpenAlex: closed); abstract only used.
17. **[Antonacopoulos 2009]** A. Antonacopoulos, D. Bridson, C. Papadopoulos, S. Pletschacher. "A Realistic Dataset for Performance Evaluation of Document Layout Analysis." ICDAR 2009. DOI 10.1109/ICDAR.2009.271. Abstract only used.
18. **[Clausner 2017]** C. Clausner, A. Antonacopoulos, S. Pletschacher. "ICDAR2017 Competition on Recognition of Documents with Complex Layouts – RDCL2017." ICDAR 2017. DOI 10.1109/ICDAR.2017.229. Abstract only used.

---

## Chapter 5. Degradation and restoration

Axis: clean to degraded pages (scan noise, blur, low resolution, compression, bleed-through, stains, fading, warping, camera capture, perspective), and what restoration does to layout results.
Section written 2026-11-29. Every number is as printed in the cited table; "drop" is always computed here as clean minus degraded, in the metric's own points.

#### Summary

1. On the only layout-detection robustness benchmark found (RoDLA), detectors trained on clean pages keep most of their mAP under illumination and ink bleeding but collapse under heavy blur, speckle and paper texture: on PubLayNet-P, DINO (InternImage) falls from 95.4 to 25.8 mAP at vibration blur level 3 and to 1.6 under texture level 3 [Chen 2024, Table 11].
2. Severity matters more than perturbation type: the same DINO model loses 0.3 mAP at defocus level 1 but 11.6 at level 3, and 1.9 at vibration level 1 but 69.6 at level 3 [Chen 2024, Table 11].
3. Restoration before layout analysis can hurt: running DocTr++ rectification before Faster R-CNN lowers the four-perturbation average on PubLayNet-P from 68.8 to 41.2 mAP, and on DocLayNet-P from 50.6 to 22.4 [Chen 2024, Table 21]. A commercial unwarping step before full-page parsers, in contrast, recovers most of the loss on photographed pages [Du 2025, Table 2].
4. In full-page parsing, real recapture costs more than synthetic degradation: on PureDocBench the mean drop is 3.34 points on the Digital track and 11.61 on the Real track [Li 2026, abstract]. The layout front-end decides much of that loss: with the same recogniser, Real5 skew pages score 48.74 with DocLayout-YOLO and 91.66 with RT-DocLayout [Cui 2026, Table 2].
5. Training-time geometric augmentation helped more than any restoration step found: in RT-DocLayout, it raised the skew score from 77.55 to 91.66, while the clean OmniDocBench v1.5 score moved from 94.39 to 94.50 [Cui 2026, Table 3]. No controlled degradation study for historical line segmentation was found.

#### Findings

##### F1. Robustness benchmarks for layout detection

- RoDLA builds PubLayNet-P, DocLayNet-P and M6Doc-P: 12 perturbation types in 5 groups (spatial, content, inconsistency, blur, noise), each at 3 severity levels [Chen 2024, Sec. 3 and Table 1].
- The abstract states about 450K images and a taxonomy of 36 perturbations, which matches 12 types × 3 levels [Chen 2024, abstract and Table 1].
- All models are trained and validated on clean data only; perturbations are applied only at test time, with all methods re-implemented in MMDetection [Chen 2024, Sec. 5.1].
- The image-side effect of each perturbation (mPE: image-quality scores averaged with model degradation) is highest for rotation (58.30), texture (40.57) and keystoning (34.49), and lowest for defocus (8.10), ink-bleeding (8.91) and watermark (9.05) [Chen 2024, Table 1].
- Average mAP over the 12 perturbations (P-Avg) against clean mAP:
  - PubLayNet-P: RoDLA falls from 96.0 to 70.0, DINO (InternImage) from 95.4 to 69.0, Faster R-CNN from 90.2 to 66.2, and DiT (Cascade R-CNN) from 94.5 to 76.7 [Chen 2024, Table 2].
  - DocLayNet-P: RoDLA falls from 80.5 to 65.6, LayoutLMv3 from 75.1 to 62.1, and Faster R-CNN from 73.4 to 53.9 [Chen 2024, Table 3].
  - M6Doc-P: RoDLA falls from 70.0 to 61.7, and Faster R-CNN from 62.0 to 49.6 [Chen 2024, Table 4].
- A higher clean score does not imply robustness. On PubLayNet-P, Co-DINO (InternImage) has 94.2 clean mAP but the worst mRD of the InternImage models (230.3), while DiT has 94.5 clean and the best mRD (95.8) [Chen 2024, Table 2].
- Texture is near-fatal for most detectors on PubLayNet-P: DINO scores 1.3 mAP and RoDLA 0.3, while LayoutLMv3 scores 45.1 and DiT 41.8 [Chen 2024, Table 2, column P12]. DiT and LayoutLMv3 are the two rows marked as using extra pre-training data [Chen 2024, Table 2, column "Ext."].
- Perturbations add up. On M6Doc-P, RoDLA's P-Avg falls from 64.9 with warping and watermark to 41.9 with five perturbations stacked, against a clean 70.0 [Chen 2024, Table 7 and Table 4].
- The RoDLA arXiv text gives RoDLA's PubLayNet-P mRD as 115.7 in the abstract but 116.0 in Table 2. The 115.7 value matches one ablation row in Table 6 [Chen 2024, abstract, Table 2 and Table 6]. This section uses the table values.
- DocLayNet itself was found only as a perturbed base set (DocLayNet-P), not in a separate perturbation study. OmniDocBench reports layout-detection mAP by page type, not by image quality [Ouyang 2025, Table 6].

##### F2. Image quality in full-page parsing benchmarks

These benchmarks score full-page parsing, not layout boxes. The parts closest to layout are the reading-order edit distance and, in RT-DocLayout, swapping the layout module while keeping the recogniser fixed.

- **OmniDocBench.** OmniDocBench tags pages as "Fuzzy scan" (28 pages), "Watermark" (65) and "Colorful background" (246) [Ouyang 2025, Table S3]. It reports these attributes only for end-to-end text edit distance. For example, Marker scores 0.333 on fuzzy scans and 0.062 with no special issue, and MinerU scores 0.15 against 0.079 [Ouyang 2025, Table 4].
- **PureDocBench.** Each of 1,475 pages comes in Clean, Digital (synthetic degradation) and Real (physical or screen recapture) versions, with the same source-derived annotations [Li 2026, abstract].
  - The Digital track has ten scene profiles built from OpenCV/NumPy operations: aged archive, book binding, multi-generation copy, fax/thermal, low-quality print, ink bleed, heavy compression, uneven lighting, geometric distortion, and noise-blur combinations [Li 2026, App. F].
  - The Real track records phone, screen and screenshot sources, paper state (flat, creased, bent, photocopy), lighting and view geometry [Li 2026, App. F].
- **PureDocBench averages.** Over 58 models, the mean drop is 3.34 points on Digital and 11.61 on Real [Li 2026, abstract]. Pipeline specialists lose 5.17 and 14.23 points on average, and general VLMs lose 1.84 and 9.30 [Li 2026, Sec. 1, finding (3)].
  - The numbers here come from arXiv v2 (58 models). A search summary indicated that an earlier version evaluated fewer models, which was not checked.
- **PureDocBench reading order.** Reading-order edit distance rises under degradation. MinerU2.5 goes from 0.327 (Clean) to 0.374 (Digital) and 0.446 (Real), and PaddleOCR-VL-1.6 from 0.556 to 0.596 and 0.619 [Li 2026, Tables 4, 5 and 6].
- **Real5-OmniDocBench.** Real5 physically re-captures all 1,355 OmniDocBench v1.5 pages under five conditions: scanning, warping, screen photography, illumination and skew [Zhou 2026, abstract].
  - Skew is the hardest condition for pipeline tools: PP-StructureV3 scores 84.68 on Scanning and 37.98 on Skew [Zhou 2026, Table 1].
- **RT-DocLayout.** With the recogniser fixed to PaddleOCR-VL-1.5-0.9B, only the layout front-end changes [Cui 2026, Tables 1 and 2]:
  - DocLayout-YOLO (with XY-cut ordering) scores 87.29 on clean OmniDocBench v1.5 and 48.74 on Real5 Skew.
  - PP-DocLayoutV2 scores 93.56 and 77.03.
  - RT-DocLayout scores 94.50 and 91.66.
- **DocPTBench.** DocPTBench builds on 981 OmniDocBench documents and holds 1,381 photographed and 1,381 unwarped images [Du 2025, Sec. 3.1 and Table 1]. Moving from born-digital to photographed pages costs popular multimodal LLMs an average 18% in parsing accuracy and specialised parsers 25% [Du 2025, abstract].

##### F3. Restoration before layout analysis: helps or hurts

- **Learned rectification before a detector hurt (RoDLA).** In RoDLA's appendix, DocTr++ rectification was run before a clean-trained Faster R-CNN [Chen 2024, App. E, Table 21]:
  - The four-perturbation average fell on all three sets: PubLayNet-P from 68.8 to 41.2 mAP, DocLayNet-P from 50.6 to 22.4, and M6Doc-P from 48.5 to 22.1.
  - Rectification helped only at the strongest rotations (PubLayNet-P rotation level 3: 20.6 without, 49.6 with).
  - The authors write that DocTr++ often adds spatial distortions. It takes 0.45 s per image for spatial perturbations and 8.2 s for illumination [Chen 2024, App. E.1].
  - The appendix calls the model "DocTr", but its reference [15] is DocTr++ ("Deep Unrestricted Document Image Rectification") [Chen 2024, references].
- **Commercial unwarping before parsers helped (DocPTBench).** DocPTBench ran a commercial unwarping API (TextIn) on all photographed pages [Du 2025, Sec. 3.1]. Unwarping recovered most of the photographic loss for specialised parsers, but not all of it [Du 2025, Table 2].
  - MinerU2.5 reading-order edit (En) went from 4.5 on the original to 29.0 photographed and 8.30 unwarped.
  - For Gemini2.5-Pro the photographic loss was small to begin with (overall edit, En: 14.8, 18.2, 16.9).
- **Why the two results differ.** The two experiments are not comparable. RoDLA applies synthetic warps to born-digital pages, uses a research rectifier, and scores box mAP. DocPTBench uses real photographs, a commercial rectifier, and scores end-to-end edit distance.
- **Binarisation, DIBCO era.** One 2012 study reports that the choice of binarisation method changes text-line segmentation detection rate and recognition accuracy on IAM and IAM-historical. Only the abstract was read, and it gives no numbers [Ben Messaoud 2012, abstract].
  - Binarisation-free line segmentation was proposed because binarisation adds noise on degraded pages [Garz 2012, abstract; Rabaev 2013, abstract]. Neither abstract states a with-and-without comparison.
- **Binarisation, learned methods.** DE-GAN and DocEnTr report results on DIBCO and H-DIBCO binarisation benchmarks [Souibgui 2020, abstract; Souibgui 2022, abstract]. No paper was found that measures layout or line-detection scores before and after learned binarisation.
- **Dewarping papers measure OCR, not layout.** DewarpNet reports a 42% average reduction in character error rate [Das 2019, abstract]. DocTr reports a 20.02% CER [Feng 2021, abstract]. DocUNet's abstract describes a benchmark of real distorted photos, with no layout metric [Ma 2018, abstract].
- **Newer systems handle distortion in the layout model itself.** RT-DocLayout and PP-DocLayoutV2 are front-ends of a two-stage parser. RT-DocLayout predicts masks and reading order directly on distorted pages and trains on synthetic warps, with no separate dewarping stage [Cui 2026, Sec. 2 and 3.4]. DocPTBench describes the traditional route as unwarping, then document models, and treats end-to-end multimodal LLMs as the alternative [Du 2025, Sec. 1].

##### F4. Synthetic degradation for training and evaluation

- RT-DocLayout's "physical spatial aware" augmentation simulates surface warping and then camera viewpoint, starting from flat annotations [Cui 2026, Sec. 3.4]. Adding it raised the Real5 scores, while the clean score barely moved [Cui 2026, Table 3]:

  | Condition | Without augmentation | With augmentation |
  | --- | --- | --- |
  | Skew | 77.55 | 91.66 |
  | Warp | 86.68 | 91.25 |
  | Clean OmniDocBench v1.5 | 94.39 | 94.50 |

- Augraphy is a Python library that builds pipelines of ink, paper and post-processing effects: bleed-through, low ink, dirty drum and rollers, folding, book binding, JPEG, faxify and others [Groleau 2022, Table 2]. Its paper uses it to train a denoiser and to make robustness test sets, but reports no layout experiment [Groleau 2022, abstract and Tables 3–4].
- DocCreator is open-source software that generates synthetic document images with controlled ground truth and degradation models [Journet 2017, abstract]. The Augraphy paper lists it with 12 augmentations under LGPL-3.0 [Groleau 2022, Table 1].
- SDADDS-Guelma's partial release uses 84 handwritten pages, 120 printed pages and 25 historical backgrounds to produce 26,316 degraded Arabic images [Kefali 2025, Zenodo record].
  - The degradation types include local noise, show-through, rotation, curvature and combinations.
  - The ground truth covers text, pixels (binary and clean images) and structure (XML with bounding boxes).
- DocSynth generates document images from a given layout (boxes and classes). It is proposed as a way to augment layout-analysis training data, not as a degradation model [Biswas 2021, abstract].
- PureDocBench also releases its degradation generators, and keeps an ablation generator that splits degradation into 15 operations over a print, paper, capture and digital chain [Li 2026, abstract and App. F].

#### Table 1. Clean and degraded scores per perturbation and severity

##### Table 1a. Layout detection under RoDLA perturbations (models trained on clean data only)

Metric: mAP as printed (per-level P-Avg, which for one perturbation at one level is the mAP on that perturbed set) [Chen 2024, Tables 11 and 15]. L1 to L3 run from light to heavy. Drop = Clean minus L3, in mAP points. Clean scores are from the same rows. The PubLayNet-P and DocLayNet-P numbers are not comparable with each other, because they use different classes and difficulty [Chen 2024, Tables 2 and 3].

###### PubLayNet-P

| Model (backbone) | Perturbation | Clean | L1 | L2 | L3 | Drop at L3 | Metric | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Faster R-CNN (ResNet) | Warping | 90.2 | 79.7 | 75.2 | 71.0 | 19.2 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Keystoning | 90.2 | 80.0 | 74.1 | 68.8 | 21.4 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Illumination | 90.2 | 81.9 | 81.3 | 81.1 | 9.1 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Background | 90.2 | 58.8 | 50.4 | 50.4 | 39.8 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Ink-bleeding | 90.2 | 83.6 | 82.7 | 81.8 | 8.4 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Defocus | 90.2 | 83.9 | 81.7 | 76.3 | 13.9 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Vibration | 90.2 | 79.7 | 64.8 | 45.1 | 45.1 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Speckle | 90.2 | 75.4 | 54.4 | 37.2 | 53.0 | mAP | [Chen 2024, Table 11] |
| Faster R-CNN (ResNet) | Texture | 90.2 | 20.3 | 22.7 | 29.8 | 60.4 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Warping | 95.4 | 89.5 | 82.7 | 74.3 | 21.1 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Keystoning | 95.4 | 89.2 | 82.6 | 74.9 | 20.5 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Illumination | 95.4 | 92.0 | 91.6 | 91.6 | 3.8 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Background | 95.4 | 59.8 | 54.2 | 59.2 | 36.2 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Ink-bleeding | 95.4 | 94.4 | 92.4 | 91.5 | 3.9 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Defocus | 95.4 | 95.1 | 93.7 | 83.8 | 11.6 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Vibration | 95.4 | 93.5 | 70.9 | 25.8 | 69.6 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Speckle | 95.4 | 80.4 | 39.5 | 22.0 | 73.4 | mAP | [Chen 2024, Table 11] |
| DINO (InternImage) | Texture | 95.4 | 01.3 | 00.9 | 01.6 | 93.8 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Warping | 96.0 | 89.0 | 80.4 | 68.5 | 27.5 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Keystoning | 96.0 | 88.4 | 81.2 | 72.1 | 23.9 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Illumination | 96.0 | 92.0 | 91.4 | 91.5 | 4.5 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Background | 96.0 | 64.4 | 58.4 | 61.9 | 34.1 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Ink-bleeding | 96.0 | 94.6 | 92.4 | 90.8 | 5.2 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Defocus | 96.0 | 95.7 | 94.4 | 83.8 | 12.2 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Vibration | 96.0 | 93.3 | 71.2 | 38.5 | 57.5 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Speckle | 96.0 | 81.6 | 51.2 | 43.6 | 52.4 | mAP | [Chen 2024, Table 11] |
| RoDLA (InternImage) | Texture | 96.0 | 00.5 | 00.2 | 00.1 | 95.9 | mAP | [Chen 2024, Table 11] |

###### DocLayNet-P

| Model (backbone) | Perturbation | Clean | L1 | L2 | L3 | Drop at L3 | Metric | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Faster R-CNN (ResNet) | Warping | 73.4 | 65.2 | 60.4 | 58.8 | 14.6 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Keystoning | 73.4 | 62.1 | 52.7 | 46.3 | 27.1 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Illumination | 73.4 | 70.6 | 70.5 | 70.1 | 3.3 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Background | 73.4 | 65.8 | 61.6 | 61.0 | 12.4 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Ink-bleeding | 73.4 | 72.1 | 69.8 | 66.2 | 7.2 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Defocus | 73.4 | 72.3 | 66.5 | 27.7 | 45.7 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Vibration | 73.4 | 69.4 | 19.6 | 05.3 | 68.1 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Speckle | 73.4 | 48.3 | 21.5 | 09.9 | 63.5 | mAP | [Chen 2024, Table 15] |
| Faster R-CNN (ResNet) | Texture | 73.4 | 35.5 | 27.5 | 27.7 | 45.7 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Warping | 80.5 | 72.6 | 64.2 | 59.4 | 21.1 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Keystoning | 80.5 | 73.2 | 65.8 | 59.1 | 21.4 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Illumination | 80.5 | 80.3 | 80.2 | 80.0 | 0.5 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Background | 80.5 | 74.2 | 71.1 | 70.4 | 10.1 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Ink-bleeding | 80.5 | 80.7 | 78.4 | 77.1 | 3.4 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Defocus | 80.5 | 81.5 | 82.0 | 77.3 | 3.2 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Vibration | 80.5 | 81.8 | 67.5 | 44.7 | 35.8 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Speckle | 80.5 | 58.9 | 37.8 | 26.3 | 54.2 | mAP | [Chen 2024, Table 15] |
| RoDLA (InternImage) | Texture | 80.5 | 59.7 | 51.3 | 48.7 | 31.8 | mAP | [Chen 2024, Table 15] |

##### Table 1b. Full-page parsing: clean against degraded or recaptured pages

The metrics differ between rows; compare only within a row group. "Drop" is clean minus degraded for scores, and degraded minus clean for edit distances (higher is worse).

| Model | Clean | Degraded condition: score | Drop | Metric | Source |
| --- | --- | --- | --- | --- | --- |
| DocLayout-YOLO + PaddleOCR-VL-1.5-0.9B | 87.29 (OmniDocBench v1.5) | Real5 Scan 85.57; Warp 74.70; Screen 77.67; Illum 83.65; Skew 48.74 | 1.72; 12.59; 9.62; 3.64; 38.55 | Overall (0–100) | [Cui 2026, Tables 1 and 2] |
| PP-DocLayoutV2 + PaddleOCR-VL-1.5-0.9B | 93.56 | Scan 92.04; Warp 86.00; Screen 83.28; Illum 90.80; Skew 77.03 | 1.52; 7.56; 10.28; 2.76; 16.53 | Overall | [Cui 2026, Tables 1 and 2] |
| RT-DocLayout + PaddleOCR-VL-1.5-0.9B | 94.50 | Scan 93.43; Warp 91.25; Screen 91.76; Illum 92.16; Skew 91.66 | 1.07; 3.25; 2.74; 2.34; 2.84 | Overall | [Cui 2026, Tables 1 and 2] |
| MinerU2.5 | 74.90 (PureDocBench Clean) | Digital 68.92; Real 59.15 | 5.98; 15.75 | Overall | [Li 2026, Table 2] |
| PaddleOCR-VL-1.6 | 64.46 | Digital 59.29; Real 54.24 | 5.17; 10.22 | Overall | [Li 2026, Table 2] |
| Gemini 3.6 Flash | 79.97 | Digital 79.11; Real 75.73 | 0.86; 4.24 | Overall | [Li 2026, Table 2] |
| MinerU2.5 | 0.327 | Digital 0.374; Real 0.446 | +0.047; +0.119 | Reading-order edit (lower is better) | [Li 2026, Tables 4–6] |
| dots.ocr | 0.379 | Digital 0.417; Real 0.467 | +0.038; +0.088 | Reading-order edit | [Li 2026, Tables 4–6] |
| Gemini 3.6 Flash | 0.381 | Digital 0.391; Real 0.406 | +0.010; +0.025 | Reading-order edit | [Li 2026, Tables 4–6] |
| MinerU (pipeline) | 0.079 (no special issue) | Fuzzy scan 0.15; Watermark 0.151 | +0.071; +0.072 | Text edit (mean, lower is better) | [Ouyang 2025, Table 4] |
| Marker | 0.062 | Fuzzy scan 0.333; Watermark 0.484 | +0.271; +0.422 | Text edit | [Ouyang 2025, Table 4] |

In the Real5 rows, the clean score is from OmniDocBench v1.5 and the degraded scores are from physical recaptures of the same 1,355 pages, all within one paper [Cui 2026, Tables 1 and 2; Zhou 2026, abstract]. The OmniDocBench rows compare different pages (28 fuzzy-scan pages against pages with no special issue), not the same pages degraded [Ouyang 2025, Tables 4 and S3].

#### Table 2. Layout or parsing results with and without restoration

##### Table 2a. Learned rectification (DocTr++) before a clean-trained Faster R-CNN, synthetic perturbations

Metric: mAP. Each perturbation shows its three severity levels as L1 / L2 / L3. P-Avg is the mean over these four perturbations only [Chen 2024, Table 21 caption].

| Dataset | Pipeline | Clean | Rotation | Warping | Keystoning | Illumination | P-Avg (4) | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PubLayNet-P | Faster R-CNN, no rectification | 90.2 | 67.9 / 44.1 / 20.6 | 79.7 / 75.2 / 71.0 | 80.0 / 74.1 / 68.8 | 81.9 / 81.3 / 81.1 | 68.8 | [Chen 2024, Table 21] |
| PubLayNet-P | DocTr++ then Faster R-CNN | 90.2 | 37.5 / 50.6 / 49.6 | 18.9 / 19.8 / 20.0 | 20.6 / 27.1 / 31.4 | 74.1 / 72.7 / 72.1 | 41.2 | [Chen 2024, Table 21] |
| DocLayNet-P | Faster R-CNN, no rectification | 73.4 | 37.6 / 11.0 / 1.4 | 65.2 / 60.4 / 58.8 | 62.1 / 52.7 / 46.3 | 70.6 / 70.5 / 70.1 | 50.6 | [Chen 2024, Table 21] |
| DocLayNet-P | DocTr++ then Faster R-CNN | 73.4 | 10.9 / 21.0 / 20.9 | 4.5 / 4.2 / 4.0 | 4.8 / 6.5 / 7.8 | 62.1 / 61.4 / 60.8 | 22.4 | [Chen 2024, Table 21] |
| M6Doc-P | Faster R-CNN, no rectification | 62.0 | 44.6 / 24.4 / 6.2 | 60.1 / 58.4 / 57.8 | 56.6 / 50.5 / 48.8 | 59.3 / 58.1 / 56.6 | 48.5 | [Chen 2024, Table 21] |
| M6Doc-P | DocTr++ then Faster R-CNN | 62.0 | 12.8 / 25.1 / 24.2 | 6.2 / 7.0 / 7.0 | 7.0 / 8.7 / 9.1 | 53.7 / 52.6 / 52.0 | 22.1 | [Chen 2024, Table 21] |

##### Table 2b. Commercial unwarping before full-page parsers, real photographs (DocPTBench, English pages)

Metric: edit distance as printed in the table (lower is better). "Original" means born-digital pages. "Photographed" and "Unwarped" use the same photographed pages, before and after the TextIn unwarping API [Du 2025, Sec. 3.1 and Table 2].

| Model | Overall edit: Original / Photographed / Unwarped | Reading-order edit: Original / Photographed / Unwarped | Source |
| --- | --- | --- | --- |
| PaddleOCR-VL | 10.5 / 37.5 / 15.9 | 4.5 / 29.1 / 9.10 | [Du 2025, Table 2] |
| MinerU2.5 | 11.1 / 37.3 / 17.3 | 4.5 / 29.0 / 8.30 | [Du 2025, Table 2] |
| dots.ocr | 12.5 / 33.7 / 16.3 | 4.0 / 32.8 / 7.90 | [Du 2025, Table 2] |
| MonkeyOCR | 14.6 / 46.4 / 18.8 | 9.3 / 37.9 / 13.5 | [Du 2025, Table 2] |
| Gemini2.5-Pro | 14.8 / 18.2 / 16.9 | 4.9 / 11.2 / 10.0 | [Du 2025, Table 2] |
| Qwen-VL-Max | 16.6 / 27.7 / 19.0 | 6.5 / 16.8 / 9.00 | [Du 2025, Table 2] |

No source was found that reports layout or line-detection results with and without binarisation, denoising or inpainting. The only evidence is abstract-level and qualitative [Ben Messaoud 2012, abstract].

#### Tools and code

Licences were read from the repository licence file or the GitHub licence API on 2026-11-29.

| Tool | Purpose | Repository | Licence | Paper |
| --- | --- | --- | --- | --- |
| RoDLA | Robustness benchmark generator and robust detector | https://github.com/yufanchen96/RoDLA | Apache-2.0 | [Chen 2024] |
| PureDocBench | Clean, Digital and Real parsing benchmark, with degradation generators | https://github.com/zhihengli-casia/PureDocBench | Code: MIT. Data: CC BY 4.0 (README, LICENSE_DATA) | [Li 2026] |
| Real5-OmniDocBench | Physical recapture of OmniDocBench v1.5 | https://huggingface.co/datasets/PaddlePaddle/Real5-OmniDocBench | Apache-2.0 (dataset card) | [Zhou 2026] |
| DocPTBench | Photographed, and photographed-plus-unwarped, parsing benchmark | https://github.com/Topdu/DocPTBench | Apache-2.0 | [Du 2025] |
| OmniDocBench | Parsing benchmark with page-quality tags | https://github.com/opendatalab/OmniDocBench | Apache-2.0 | [Ouyang 2025] |
| Augraphy | Degradation augmentation pipelines (Python) | https://github.com/sparkfish/augraphy | MIT | [Groleau 2022] |
| DocCreator | Synthetic degraded documents with ground truth (C++/Qt) | https://github.com/DocCreator/DocCreator | LGPL-3.0 | [Journet 2017] |
| DocSynth | Layout-guided document image synthesis | https://github.com/biswassanket/synth_doc_generation | MIT | [Biswas 2021] |
| SDADDS-Guelma | Synthetic degraded Arabic document images, 12.8 GB | https://zenodo.org/records/10896123 | CC BY 4.0 | [Kefali 2025] |
| DE-GAN | GAN enhancement: clean-up, binarisation, deblurring, watermark removal | https://github.com/dali92002/DE-GAN | GPL-3.0 | [Souibgui 2020] |
| DocEnTr | Transformer enhancement and binarisation | https://github.com/dali92002/DocEnTR | CC BY-NC 4.0 (LICENSE file) | [Souibgui 2022] |
| DewarpNet | Learned dewarping, Doc3D dataset | https://github.com/cvlab-stonybrook/DewarpNet | MIT | [Das 2019] |
| DocTr | Geometric unwarping and illumination correction | https://github.com/fh2019ustc/DocTr | Custom licence, non-commercial use; commercial use by contact | [Feng 2021] |
| DocTr++ | Unrestricted rectification | https://github.com/fh2019ustc/DocTr-Plus | Custom licence, non-commercial use | [Feng 2023] |
| ScanTailor | Interactive scan post-processing: page splitting, deskewing, borders, content selection; the Advanced fork adds dewarping and adaptive binarisation (README files) | https://github.com/scantailor/scantailor (archived); maintained fork https://github.com/4lex4/scantailor-advanced | GPL-3.0 (both) | [ScanTailor] |

DocUNet has no official code repository recorded here. Its benchmark is described in the paper [Ma 2018, abstract].

#### Open questions

1. No study was found that applies controlled degradations (noise, blur, resolution, bleed-through) to historical text-line or baseline detection and reports per-severity scores. Older work argues for binarisation-free line segmentation without giving with-and-without numbers in the abstracts [Garz 2012; Rabaev 2013]. This gap could be measured in this repository, for example with Augraphy on U-DIADS-TL or cBAD.
2. No paper was found that measures layout or line-detection results before and after learned binarisation (DE-GAN, DocEnTr) or learned denoising or inpainting. DIBCO-style papers report pixel F-measure or PSNR, not layout scores [Souibgui 2020; Souibgui 2022].
3. RoDLA (rectification hurts) and DocPTBench (unwarping helps) disagree. The causes may be synthetic against real distortion, research against commercial rectifier, or box mAP against edit distance. A same-data test with one detector, with and without DocTr++, UVDoc or DewarpNet, on Real5 Warp and Skew would settle it.
4. Low resolution and JPEG compression appear only inside PureDocBench's composite scenes (heavy compression, down-up sampling), with no per-factor layout score [Li 2026, App. F]. RoDLA has no resolution or compression perturbation [Chen 2024, Table 1].
5. The RoDLA mAP definition (IoU range) was not confirmed from the extracted text. The CVPR camera-ready may differ from arXiv v1, and its abstract and Table 2 differ on one mRD value.
6. Does Real5's skew collapse for box-only detectors (DocLayout-YOLO, Skew 48.74) come from axis-aligned boxes or from XY-cut ordering? RT-DocLayout's ablation suggests both matter: with boxes only and XY-cut, Skew scores 77.18 [Cui 2026, Table 3].

#### References

- [Chen 2024] Yufan Chen, Jiaming Zhang, Kunyu Peng, Junwei Zheng, Ruiping Liu, Philip Torr, Rainer Stiefelhagen. "RoDLA: Benchmarking the Robustness of Document Layout Analysis Models." CVPR 2024. https://arxiv.org/abs/2403.14442 (read: arXiv HTML v1, tables 1–21).
- [Li 2026] Zhiheng Li, Zongyang Ma, Jiaxian Chen, Jianing Zhang, Zhaolong Su, Yutong Zhang, et al. "How Far Is Document Parsing from Solved? PureDocBench: A Source-Traceable Benchmark across Clean, Degraded, and Real-World Settings." arXiv preprint, 2026. https://arxiv.org/abs/2605.07492 (read: HTML v2, 27 Sep 2026, 58 models).
- [Ouyang 2025] Linke Ouyang, Yuan Qu, Hongbin Zhou, Jiawei Zhu, Rui Zhang, et al., Conghui He. "OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations." CVPR 2025. https://arxiv.org/abs/2412.07626 (read: HTML v2).
- [Zhou 2026] Changda Zhou, Ziyue Gao, Xueqing Wang, Tingquan Gao, Cheng Cui, Jing Tang, et al. "Real5-OmniDocBench: A Full-Scale Physical Reconstruction Benchmark for Robust Document Parsing in the Wild." arXiv preprint, 2026. https://arxiv.org/abs/2603.04205 (read: HTML v2). The author order is from the arXiv metadata; the HTML v2 lists Cheng Cui first.
- [Cui 2026] Cheng Cui, Tingquan Gao, Xueqing Wang, Changda Zhou, Hongen Liu, Ting Sun, et al. "RT-DocLayout: Real-Time End-to-End Document Layout Analysis with Reading Order in the Wild." arXiv preprint, 2026. https://arxiv.org/abs/2606.23344 (read: HTML v1).
- [Du 2025] Yongkun Du, Pinxuan Chen, Xuye Ying, Zhineng Chen. "DocPTBench: Benchmarking End-to-End Photographed Document Parsing and Translation." arXiv preprint, 2025. https://arxiv.org/abs/2511.18434 (read: HTML v1).
- [Ben Messaoud 2012] Ines Ben Messaoud, Hamid Amiri, Haikal El Abed, Volker Märgner. "Binarization effects on results of text-line segmentation methods applied on historical documents." ISSPA 2012. https://doi.org/10.1109/ISSPA.2012.6310453 (full text not open; only the abstract, via OpenAlex, was read).
- [Garz 2012] Angelika Garz, Andreas Fischer, Robert Sablatnig, Horst Bunke. "Binarization-Free Text Line Segmentation for Historical Documents Based on Interest Point Clustering." DAS 2012. https://doi.org/10.1109/DAS.2012.23 (only the abstract was read).
- [Rabaev 2013] Irina Rabaev, Ofer Biller, Jihad El-Sana, Klara Kedem, Itshak Dinstein. "Text Line Detection in Corrupted and Damaged Historical Manuscripts." ICDAR 2013. https://doi.org/10.1109/ICDAR.2013.166 (only the abstract was read).
- [Ma 2018] Ke Ma, Zhixin Shu, Xue Bai, Jue Wang, Dimitris Samaras. "DocUNet: Document Image Unwarping via a Stacked U-Net." CVPR 2018. https://doi.org/10.1109/CVPR.2018.00494 (only the abstract was read).
- [Das 2019] Sagnik Das, Ke Ma, Zhixin Shu, Dimitris Samaras, Roy Shilkrot. "DewarpNet: Single-Image Document Unwarping With Stacked 3D and 2D Regression Networks." ICCV 2019. https://doi.org/10.1109/ICCV.2019.00022 (only the abstract was read).
- [Feng 2021] Hao Feng, Yuechen Wang, Wengang Zhou, Jiajun Deng, Houqiang Li. "DocTr: Document Image Transformer for Geometric Unwarping and Illumination Correction." ACM Multimedia 2021. https://arxiv.org/abs/2110.12942 (only the abstract was read).
- [Feng 2023] Hao Feng, Shaokai Liu, Jiajun Deng, Wengang Zhou, Houqiang Li. "Deep Unrestricted Document Image Rectification" (DocTr++). IEEE TMM 2023. https://arxiv.org/abs/2304.08796 (only the abstract was read).
- [Souibgui 2020] Mohamed Ali Souibgui, Yousri Kessentini. "DE-GAN: A Conditional Generative Adversarial Network for Document Enhancement." IEEE TPAMI 2020. https://arxiv.org/abs/2010.08764 (only the abstract was read).
- [Souibgui 2022] Mohamed Ali Souibgui, Sanket Biswas, Sana Khamekhem Jemni, Yousri Kessentini, Alicia Fornés, Josep Lladós, Umapada Pal. "DocEnTr: An End-to-End Document Image Enhancement Transformer." ICPR 2022. https://arxiv.org/abs/2201.10252 (only the abstract was read).
- [Groleau 2022] Alexander Groleau, Kok Wei Chee, Stefan Larson, Samay Maini, Jonathan Boarman. "Augraphy: A Data Augmentation Library for Document Images." arXiv preprint, 2022 (v2). https://arxiv.org/abs/2208.14558 (read: HTML v2, Tables 1–4).
- [Journet 2017] Nicholas Journet, Muriel Visani, Boris Mansencal, Van Cuong Kieu, Antoine Billy. "DocCreator: A New Software for Creating Synthetic Ground-Truthed Document Images." Journal of Imaging 3(4):62, 2017. https://doi.org/10.3390/jimaging3040062 (open access; only the abstract was read).
- [Biswas 2021] Sanket Biswas, Pau Riba, Josep Lladós, Umapada Pal. "DocSynth: A Layout Guided Approach for Controllable Document Image Synthesis." ICDAR 2021. https://arxiv.org/abs/2107.02638 (only the abstract was read).
- [Kefali 2025] Abderrahmane Kefali, Ismail Bouacha, Chokri Ferkous, Toufik Sari. "SDADDS-Guelma: A large-scale, multi-purpose dataset for degraded Arabic document analysis and recognition." Expert Systems with Applications 269:126453, 2025. https://doi.org/10.1016/j.eswa.2025.126453. The article was not read; it is paywalled, and its metadata comes from Crossref. Dataset facts come from the Zenodo record https://zenodo.org/records/10896123 ("SDADDS-Guelma: A Multi-purpose Dataset for Synthetic Degraded Arabic Documents", v1.0, 2024-04-02, CC BY 4.0).
- [ScanTailor] ScanTailor and ScanTailor Advanced, open-source software, no paper. https://github.com/scantailor/scantailor (archived) and https://github.com/4lex4/scantailor-advanced. The licence is from the COPYING file and the GitHub API, and the features from the two README files (the original README states the project is no longer maintained). No accuracy claims are made for it here.

---

# Appendix A. Measured on our DGX

These numbers were measured in this repository on an NVIDIA DGX (A100 GPUs), not taken from papers. Each run folder under `runs/` holds the configuration, command, environment, log and `metrics.json`. Class mappings between label sets were written for these runs; they are not official, and the scores depend on them. None of these results is entered in `results/results.csv` yet.

## A.1 Released detectors on DocLayNet (experiment E-B2-02)

Official DocLayNet ground truth, 11 classes, pycocotools with default settings, COCO mAP. Runs: `runs/20261128-experimenter-*-doclaynet`.

| Model, released weights | Split | Measured mAP | Printed mAP | Note |
| --- | --- | ---: | ---: | --- |
| DocLayout-YOLO (2024) | val | 78.35 | 79.7 | printed on val [Zhao 2024, Table 2] |
| DocLayout-YOLO, same weights | test | 76.28 | none | 2.07 below val |
| Docling heron (RT-DETRv2) | test | 68.90 | 69.9 | heron's 6 classes outside DocLayNet dropped [Livathinos 2025, Table 3] |
| Aryn Deformable DETR | test | 74.43 | none found | |

DocLayNet test has 4,999 pages. Title is heron's weakest class: 35.07 AP against 82.91 for DocLayout-YOLO on the same pages; the cause was not checked.

## A.2 Kraken on cBAD 2017 (experiment E-B3-02)

Kraken's default segmentation model, no training, cBAD evaluator. Run: `runs/20261128-experimenter-kraken-cbad2017`.

| Track | Pages | Baseline F |
| --- | ---: | ---: |
| Simple | 539 | 0.9545 |
| Complex | 1,010 | 0.8677 |

Caveats: the default model was partly trained on cBAD 2019, and the run used dataset version 4, not the competition's version 3.

## A.3 Modern detectors on historical pages (experiment E-B7-03)

Released DocLayNet-trained detectors, and the layout stage of PaddleOCR-VL, scored on two historical datasets with our class mapping. Then DocLayout-YOLO fine-tuned from its DocLayNet weights on 10, 50 or all training pages (three random draws at 10 and 50). COCO mAP in percent, “mapped” view. Runs: `runs/2026112*-experimenter-*-horae-lsv2-*` and `*-textbite-*`; mappings in `experiments/E-B7-03/mapping_*.json`.

HORAE-LSv2 holds medieval books of hours (109 test pages). TextBite holds Czech prints and manuscripts from the 18th to 20th centuries (964 test pages).

| Setting | HORAE-LSv2 | TextBite |
| --- | ---: | ---: |
| DocLayout-YOLO, released | 6.50 | 10.19 |
| Aryn Deformable DETR, released | 6.82 | 8.07 |
| Docling heron, released | 11.96 | 10.58 |
| PaddleOCR-VL layout stage, released | 7.60 | not scored (run stopped: about 38 GPU-hours) |
| DocLayout-YOLO fine-tuned, 10 pages (draws) | 24.08 / 38.71 / 30.48, mean 31.09 | 23.78 / 29.22 / 25.24, mean 26.08 |
| DocLayout-YOLO fine-tuned, 50 pages (draws) | 46.68 / 49.88 / 45.79, mean 47.45 | 40.57 / 38.21 / 43.82, mean 40.87 |
| DocLayout-YOLO fine-tuned, all pages | 60.38 (378 pages) | 61.94 (6,485 pages) |

- The same released detectors score 69 to 76 on DocLayNet (A.1).
- Class names are not the main cause of the drop: scored as a single class, the released detectors reach 4.60 to 13.22 on HORAE-LSv2 (blocks view) and 9.73 to 13.60 on TextBite.
- On HORAE-LSv2 only text transfers: 30.02 to 35.25 AP for the released detectors. Rubrication stays at or below 0.55 AP and miniatures at or below 3.00.

## A.4 Few-page training on DIVA-HisDB (experiment E-B7-04)

Three medieval manuscripts (CB55, CSG18, CSG863), 20 training and 10 test pages each. Kraken 7.2 fine-tuned from its default model; a U-Net with a ResNet-34 encoder (ImageNet initialisation). Baselines scored with the cBAD evaluator; regions with the official DIVA LayoutAnalysisEvaluator. Runs: `runs/20261129-experimenter-e-b7-04-*`, summary in `runs/20261129-experimenter-e-b7-04-summary/table.md`.

Kraken baseline F, every predicted line counted:

| Training pages | CB55 | CSG18 | CSG863 |
| --- | ---: | ---: | ---: |
| 0 (default model) | 0.5638 | 0.5083 | 0.7208 |
| 3 (mean of 3 draws) | 0.9492 | 0.8740 | 0.6979 |
| 10 | 0.9882 | 0.9543 | 0.9410 |
| 20 | 0.9844 | 0.9510 | 0.9600 |

- Before training, recall is 0.95 to 1.00 and precision 0.35 to 0.57: the default model finds the main-text lines and predicts many other lines.
- Counting only predicted lines inside the ground-truth main-text region, the default model scores 0.9699 / 0.7165 / 0.7986, and 3 pages give 0.9787 / 0.8974 / 0.7551 (mean 0.877). For comparison, a UNet++ trained on 3 pages scores 87.65 [Sterzinger 2025, Table 3]; the protocols are not the same.

Region mean IU (official evaluator, average over test pages):

| Model | CB55 | CSG18 | CSG863 |
| --- | ---: | ---: | ---: |
| U-Net, 3 pages (mean of 3 draws) | 0.9373 | 0.8783 | 0.7648 |
| U-Net, 20 pages | 0.9504 | 0.8852 | 0.8639 |
| Kraken, 20 pages | 0.6394 | 0.6751 | 0.5986 |

The run notes suggest Kraken's region score is held down by the fragmented region polygons traced from the pixel ground truth; this was not tested.

## A.5 Reading order on historical pages (experiment E-B4-03)

The methods receive the ground-truth regions, so detection errors are excluded. Kendall tau between the predicted and the annotated order, averaged over pages. Runs: `runs/20261129-experimenter-reading-order-historical` (TextBite) and `runs/20261129-experimenter-reading-order-historical-ocrd` (OCR-D). Rule definitions in `experiments/E-B4-03/README.md`.

| Ordering rule | TextBite, printed (677 pages) | TextBite, handwritten (163) | TextBite, all (840) | OCR-D-LAYOUT-GT-DTA (4,399) |
| --- | ---: | ---: | ---: | ---: |
| Top to bottom, then left to right | 0.405 | 0.219 | 0.369 | 0.886 |
| Recursive XY-cut | 0.822 | 0.717 | 0.802 | 0.883 |
| Column-aware | 0.887 | 0.754 | 0.861 | 0.853 |

- Pages ordered exactly: column-aware 82%, XY-cut 72%, top-to-bottom 38% on TextBite; 64%, 70% and 71% on OCR-D.
- The ranking of the rules flips between the two collections. The run notes suggest the OCR-D pages are mostly single-column; this was not checked.
- PaddleOCR-VL, ordering its own blocks on 153 TextBite pages from a 225-page sample: tau 0.987, against 0.925 for the column-aware rule on the same matched items. Only 54% of the ground-truth boxes (2,215 of 4,138) match one of its blocks at IoU 0.5, so this covers only part of each page.
- Not run: LayoutReader (its weights are CC BY-NC-SA, not approved for use). cBAD 2019 was dropped because none of its files contains a reading order.

## A.6 Table Transformer on GloSAT historical tables (experiment E-B5-03)

GloSAT official test folder: 129 pages, 177 tables. Structure scored on ground-truth table crops with fine cells (176 tables). Fine-tuning: 20 epochs on GloSAT train. Runs: `runs/20261129-experimenter-tatr-*-glosat`.

| Task | Metric | Released weights | Fine-tuned on GloSAT |
| --- | --- | ---: | ---: |
| Find the table | COCO mAP | 33.37 | 96.64 |
| Find the table, GloSAT protocol | F1 at IoU 0.1 | 0.632 | 1.000 |
| Rows and columns: grid shape | GriTS topology | 0.587 | 0.900 |
| Rows and columns: cell position | GriTS location | 0.286 | 0.625 |
| Cells, GloSAT protocol | weighted F1 | 0.074 | 0.279 |

- The released detector has precision 0.944 and recall 0.475 (score ≥ 0.5, IoU 0.1): it misses tables more than it invents them.
- Four released structure checkpoints score 0.58 to 0.69 GriTS topology before fine-tuning (v1.0 0.5806, v1.1-all 0.5872, v1.1-pub 0.5969, v1.1-fin 0.6883). The fine-tuned row starts from v1.1-all.
- Training and test pages come from the same nine sources, so the fine-tuning gain says little about unseen archives. 25 test tables need more structure objects than the model can output.

## A.7 PaddleOCR-VL on OmniDocBench v1.5 (experiment E-B6-01)

PaddleOCR 3.7.0, pipeline v1 (PP-DocLayoutV2 layout stage, then PaddleOCR-VL-0.9B). 1,355 pages, OmniDocBench toolkit. Run: `runs/20261128-experimenter-paddleocrvl-omnidocbench`.

Layout mAP of PP-DocLayoutV2 by page source (× 100, our class mapping):

| Page source | Pages | mAP |
| --- | ---: | ---: |
| Research reports | 81 | 70.0 |
| Academic papers | 129 | 62.5 |
| Magazines | 139 | 55.9 |
| Exam papers | 184 | 50.1 |
| Books | 176 | 50.0 |
| Slides | 241 | 49.9 |
| Colourful textbooks | 138 | 44.6 |
| Newspapers | 151 | 41.7 |
| Notes | 116 | 37.5 |
| All pages | 1,355 | 49.9 |

- By class: tables 92.4 AP; captions are weakest (figure 21.2, formula 24.7, table 27.1). Our mapping splits captions into figure and table captions by distance, so part of the caption score is the mapping.
- End to end: reading-order edit distance 0.046, against 0.043 printed by the authors [PaddleOCR-VL paper, arXiv 2510.14528, Table 2]; text edit distance 0.045; table TEDS 0.877. The overall OmniDocBench score was not computed because it needs the formula metric CDM, which was not installed.

---

# Appendix B. Verification record

Checked 2026-11-29 against the primary sources. Each table was read from the arXiv HTML (arxiv.org/html/<id>, latest version), and the abstract from arxiv.org/abs/<id>. The section files were not edited.

Result: 11 CONFIRMED, 1 WRONG, 0 UNCHECKABLE.

### Claims

| # | Claim | Verdict | Source location checked | Note |
|---|---|---|---|---|
| 1 | Mask R-CNN trained on PubLayNet: 93 on PubLayNet, 30 on DocLayNet. Trained on DocLayNet: 78 on DocLayNet, 59 on PubLayNet. 11 classes give 72 mAP and 5 classes give 78. | CONFIRMED | arXiv 2206.01062 HTML, Table 5 and Table 3 | Table 5 "total" rows: PLN-trained 93 / 34 (DB) / 30; DLN-trained 59 / 47 / 78. Table 3 "Overall": 72 (11 classes), 73 (6), 78 (5), 77 (4). All values are mAP@0.5-0.95 for Mask R-CNN R50. |
| 2 | TransDLANet trained on PubLayNet: 94.49 in domain, 12.43 on M6Doc. Trained on M6Doc: 64.81 in domain, 62.94 on PubLayNet. | CONFIRMED | arXiv 2305.08719 HTML, supplementary App. C, Table 5 (the supplement restarts table numbering) | mAP@0.5-0.95 on 5 common labels (Text, Title, List, Table, Figure). |
| 3 | Moving between DocLayNet categories costs 14.58–65.60 mAP50. Scientific→Financial: 84.32→18.72. PubLayNet→DocLayNet adaptation: 36.15→40.36, against 70.85 supervised. | WRONG (range only) | arXiv 2503.18742 HTML, Tables 1–2 | Table 1's off-diagonal drops run from **7.39** (Fin→Man) to 65.60 (Sci→Fin), not 14.58–65.60. 14.58 is only the Fin→Sci drop. Chapter 1 line 55 itself gives 7.39 for Financial, so key finding 3 (line 10) contradicts it. The other values are correct: 84.32 / 18.72; Table 2 PLN4→DLN4 Source Only 36.15, Ours (DLAdapter) 40.36, Oracle 70.85 (mAP50). The adaptation is source-free, which is a specific kind of unsupervised adaptation. |
| 4 | HJDataset: 4 labelled pages lift the 1939 directory from 38.959 to 81.638 mAP. | CONFIRMED | arXiv 2004.08686 HTML, Table 5 and Sec. 5 text | Table 5 lists HJDataset zero-shot at 38.959 and HJDataset few-shot at 81.638 (COCO few-shot: 69.925). The text says 12 pages of the 1939 Who's Who were annotated, with 4 used for training and 8 for testing. The in-domain 81.991 is in Table 3 (Faster R-CNN mAP). |
| 5 | RoDLA, DINO (InternImage) on PubLayNet-P: 95.4 clean, 25.8 at Vibration L3, 1.6 at Texture L3, 83.8 at Defocus L3. DocTr++ before Faster R-CNN lowers the four-perturbation average from 68.8 to 41.2 (PubLayNet-P) and from 50.6 to 22.4 (DocLayNet-P). | CONFIRMED | arXiv 2403.14442 HTML, Table 11 and Table 21 | Table 11 DINO row: Clean 95.4; Defocus 95.1/93.7/83.8; Vibration 93.5/70.9/25.8; Texture 1.3/0.9/1.6. Table 21 P-Avg: PubLayNet-P 41.2 with rectification and 68.8 without; DocLayNet-P 22.4 and 50.6 (M6Doc-P 22.1 and 48.5). Table 21 labels the rectifier "DocTr [15]", but reference [15] is Feng et al., "Deep Unrestricted Document Image Rectification" (DocTr++, arXiv 2304.08796), so "DocTr++" is correct. |
| 6 | IndicDLP Table 5, YOLOv10x: English-trained model scores 0.18 on Hindi against 0.45 for a Hindi-trained one; Hindi→Marathi 0.27 against 0.55; all-language training gives 0.50 on English against 0.39 English-only. | CONFIRMED | arXiv 2512.20236 HTML, Table 5 | Matrix values: en→hi 0.18; hi→hi 0.45; hi→mr 0.27; mr→mr 0.55; full IndicDLP→en 0.50; en→en 0.39. Table 5's caption and the Sec. 4.3 text say only "mAP". The [50:95] label is not printed for this table; it is consistent with Tables 6–7. |
| 7 | MDPBench: MinerU-2.5 scores 78.4 end to end on English and 1.3 / 9.0 / 8.6 on Arabic / Hindi / Russian. Its layout PageIoU is 84.8 on English and 89.2 / 87.2 / 88.8 on the other three. | CONFIRMED | arXiv 2603.28130 HTML, Table 2 and Table 4 | Values are for the MinerU-2.5-VLM row (the MinerU-2.5-pipeline row in Table 2 gives different numbers: EN 58.3, AR 1.2, HI 5.3, RU 4.2). Table 4 PageIoU for MinerU-2.5-VLM: EN 84.8, AR 89.2, HI 87.2, RU 88.8. |
| 8 | docExtractor off the shelf: cBAD 2017 F 0.900 (simple), 0.812 (complex); cBAD 2019 F 0.829. After fine-tuning: 0.963, 0.914, 0.925. | CONFIRMED | arXiv 2012.08191 HTML, Tables I and II | "Ours (off-the-shelf)" and "Ours (fine-tuned)" rows, F-val column. The page number (p. 4) was not checked because the HTML has no pagination. |
| 9 | OmniDocBench: Qwen2-VL-72B reading-order edit distance is 0.066 on single-column pages and 0.394 on complex ones. | CONFIRMED | arXiv 2412.07626 HTML (v2), Table 5 | Cells read 0.066/0.048 (Single) and 0.394/0.203 (Complex), as mean/variance. Every listed model is worse on Complex than on Single. |
| 10 | Table Transformer trained on FinTabNet: 0.787 exact match on FinTabNet test and 0.417 on ICDAR-2013. | CONFIRMED | arXiv 2303.00716 HTML, Table 4 and Table 5 | AccCon 0.787 is FinTabNet.a1 trained and tested on FinTabNet.a1 (Table 4). AccC 0.417 is FinTabNet.a1 tested on IC13.a1 (Table 5). Both are the unprocessed (a1) versions. The 0.810 cited nearby is PubTables-1M + FinTabNet.a6 on IC13.a3. |
| 11 | PureDocBench: mean drop of 3.34 points on synthetic degradation and 11.61 on real recapture. | CONFIRMED | arxiv.org/abs/2605.07492 (v2, 27 Sep 2026), abstract | Abstract: "Scores drop by 3.34 points on Digital and 11.61 points on Real on average, relative to Clean", over 58 models. The abstract describes the Real track as "real capture or sharing conditions", which is broader than "recapture". |
| 12 | Real5 skew pages score 48.74 with DocLayout-YOLO and 91.66 with RT-DocLayout (Table 2). Augmentation lifts skew from 77.55 to 91.66 while the clean score moves from 94.39 to 94.50 (Table 3). | CONFIRMED | arXiv 2606.23344 HTML, Table 2 and Table 3 | Table 2 uses PaddleOCR-VL-1.5-0.9B as the recogniser in both rows: DocLayout-YOLO Skew 48.74, RT-DocLayout Skew 91.66. Table 3 compares "bbox+mask, Coupled" without and with DA: OmniDocBench v1.5 O 94.39→94.50; Real5 Skew O 77.55→91.66. |

### Reference checks (3 per section, chosen with a seeded random sample)

arXiv ids were resolved through the arXiv API (export.arxiv.org/api/query) and DOIs through the Crossref API (api.crossref.org/works/<doi>).

| Section | Identifier | Title in section | Resolved title | Match |
|---|---|---|---|---|
| Chapter 5 | arXiv 2403.14442 | RoDLA: Benchmarking the Robustness of Document Layout Analysis Models | RoDLA: Benchmarking the Robustness of Document Layout Analysis Models | yes |
| Chapter 5 | arXiv 2010.08764 | DE-GAN: A Conditional Generative Adversarial Network for Document Enhancement | DE-GAN: A Conditional Generative Adversarial Network for Document Enhancement | yes |
| Chapter 5 | DOI 10.1109/CVPR.2018.00494 | DocUNet: Document Image Unwarping via a Stacked U-Net | DocUNet: Document Image Unwarping via a Stacked U-Net (CVPR 2018) | yes |
| Chapter 1 | arXiv 2410.12628 | DocLayout-YOLO: Enhancing Document Layout Analysis through Diverse Synthetic Data and Global-to-Local Adaptive Perception | same | yes |
| Chapter 1 | arXiv 1908.07836 | PubLayNet: largest dataset ever for document layout analysis | PubLayNet: largest dataset ever for document layout analysis | yes |
| Chapter 1 | arXiv 2610.28171 | DocLayout-YOLO: Axis-Attentive Document Layout Detector with Mesh-Guided Synthetic Pretraining | same | yes |
| Chapter 3 | DOI 10.1007/978-3-030-86198-8_19 | RASAM – A Dataset for the Recognition and Analysis of Scripts in Arabic Maghrebi | same (LNCS, ICDAR 2021 Workshops) | yes |
| Chapter 3 | arXiv 2206.01062 | DocLayNet: A Large Human-Annotated Dataset for Document-Layout Analysis | same | yes |
| Chapter 3 | arXiv 2004.08686 | A Large Dataset of Historical Japanese Documents with Complex Layouts | same | yes |
| Chapter 4 | arXiv 2412.07626 | OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations | same | yes |
| Chapter 4 | arXiv 2305.14962 | ICDAR 2023 Competition on Robust Layout Segmentation in Corporate Documents | same | yes |
| Chapter 4 | arXiv 2108.11591 | LayoutReader: Pre-training of Text and Layout for Reading Order Detection | same | yes |
| Chapter 2 | arXiv 1804.10371 | dhSegment: A Generic Deep-Learning Approach for Document Segmentation | dhSegment: A generic deep-learning approach for document segmentation | yes (case only) |
| Chapter 2 | DOI 10.1109/ICDAR.2017.222 | cBAD: ICDAR2017 Competition on Baseline Detection | same (ICDAR 2017) | yes |
| Chapter 2 | arXiv 2012.08191 | docExtractor: An off-the-shelf historical document element extraction | same | yes |

All 15 resolve to the title given.

### Found in passing (outside the sample)

- Chapter 4, reference 2, gives the DocLayNet title as "...Dataset for Document-Layout **Segmentation**". The arXiv title (2206.01062) is "...Dataset for Document-Layout **Analysis**". The other sections have it right.

The errors found here were corrected in the chapters afterwards: the between-category range now starts at 7.39, the wrong DocLayNet title in a reference list was fixed, and the IndicDLP metric is no longer labelled mAP[50:95]. A perturbation count for RoDLA that had no source was removed from the synthesis.
