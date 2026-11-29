# Domain transfer in document layout analysis

**What this is:** a synthesis of five researched sections on what happens to layout analysis when the documents change, and what helps. Each claim below is tagged with the paper and table it comes from. The full evidence, conditions and reference lists are in `sections/`:

| Axis | Section | References |
| --- | --- | ---: |
| Historical ↔ modern ↔ industrial | [historical-modern-industry.md](sections/historical-modern-industry.md) | 17 |
| Printed ↔ handwritten | [printed-handwritten.md](sections/printed-handwritten.md) | 20 |
| Languages and scripts | [languages-scripts.md](sections/languages-scripts.md) | 20 |
| Layout structure (columns, tables, reading order) | [layout-structure.md](sections/layout-structure.md) | 18 |
| Degradation and restoration | [degradation-restoration.md](sections/degradation-restoration.md) | 20 |

**Written:** 2026-11-29. **Checked:** an independent pass re-opened the papers for 12 headline claims (11 confirmed, 1 corrected: the DocLayNet between-category range starts at 7.39, not 14.58) and for 15 sampled references (all resolve to the stated titles); see [verification.md](verification.md). The other claims rest on the section authors' reading of the sources.

**How to read the numbers:** every pair of numbers (in-domain → cross-domain) comes from one paper, one model, one metric and one label set. Rows from different papers are not one experiment: they differ in detectors, splits, class mappings and metrics. "Drop" is in the paper's own points.

---

## 1. The short answer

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

## 2. Historical ↔ modern ↔ industrial

**What changes.** The page types (articles, reports, forms, registers, newspapers), the class vocabularies (5 classes in PubLayNet, 11 in DocLayNet, 74 in M6Doc, corpus-specific codicological classes in medieval sets), the image source (born-digital, scanned, photographed) and the typeface (Antiqua, Fraktur, CJK) [historical-modern-industry.md §1].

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
- **Modern → historical is the least studied direction.** No paper found tests a modern-trained detector zero-shot on DIVA-HisDB, HORAE, e-NDP, CATMuS or TextBite [historical-modern-industry.md, Open question 1].

**This repository's measurements (DocLayNet, released weights, pycocotools)** [this repository, `runs/20261128-experimenter-*-doclaynet`]:
- **DocLayout-YOLO, val split:** 78.35 mAP, against the 79.7 the paper prints for the val split [Zhao 2024, Table 2].
- **DocLayout-YOLO, test split:** 76.28.
- **Docling heron:** 68.9, against 69.9 printed [Livathinos 2025, Table 3]. Its 6 extra classes were dropped before scoring, which is the class-mapping problem inside one dataset.
- **Aryn Deformable DETR:** 74.43. No primary source prints a number to compare it with.

---

## 3. Printed ↔ handwritten

**What changes.** Line regularity, touching and overlapping lines, slant and curvature, marginalia, and mixed pages such as forms, registers and annotated prints [printed-handwritten.md §1].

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

## 4. Languages and scripts

**What changes for layout.** Reading direction, vertical columns (CJK), line shape (slanted per-word baselines in Arabic script, heaped words), character density and typographic conventions [languages-scripts.md §1].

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
- **Missing evidence:** no numeric Latin-trained line or baseline model tested on Arabic or Hebrew was found, and no Hebrew layout results with numbers [languages-scripts.md, Open questions].

---

## 5. Layout structure: columns, tables, reading order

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

## 6. Degradation and restoration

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
- **Missing evidence:** no controlled degradation study for historical line segmentation, and no measured layout scores before and after binarisation or denoising [degradation-restoration.md, Open questions].

---

## 7. Tools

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

## 8. Gaps, and what this repository could measure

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

## References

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
