# Domain transfer across languages and scripts

Axis: one language or script to another (Latin, Arabic and Persian, Hebrew, Chinese and Japanese, Indic, Cyrillic and others; right-to-left text, vertical text, multilingual pages).
Researched 2026-11-29. Every tag points to the reference list at the end. Where only an abstract, an official page or metadata was read, the reference entry says so.

## Summary (5 lines)

1. The one controlled cross-script layout experiment found: YOLOv10x trained on one IndicDLP language and tested on another scores 20-25 mAP points lower than on seen languages (for example Hindi-trained 0.18 on English vs 0.39 for English-trained), and a shared script helps only slightly [Nath 2025, Table 5; Sec. 4.3].
2. Box-level layout detection in large multilingual parsers is much less sensitive to script than recognition: MinerU-2.5-VLM scores 1.3 / 9.0 / 8.6 end to end on Arabic / Hindi / Russian vs 78.4 on English, yet its layout PageIoU is 89.2 / 87.2 / 88.8 vs 84.8 [Li 2026, Tables 2 and 4].
3. Models that read text drop sharply across languages: LayoutXLM-large SER F1 on Chinese falls from 0.9161 (trained on Chinese) to 0.6896 (trained on English FUNSD only), and text-only XLM-R falls more (0.8774 to 0.4144) [Xu 2021, Tables 2-3].
4. Script also changes the layout targets themselves: Arabic-script manuscripts have slanted per-word baselines, heaped words and pseudo-columns in poetry; Chinese and Japanese pages have vertical columns read right to left; the reported failures are in baselines, lines and reading order [Kiessling 2019, Figs. 1 and 5; Shen 2020, Sec. 4.3; Li 2026, Sec. 4.1].
5. What helps, as reported: training on many languages at once (full IndicDLP beats every single-language model on every language), multilingual synthetic re-rendering (dots.ocr detection F1 0.849 vs 0.811 without it), and direction-aware visual modules (HoloDP); dataset-level evidence is mostly confounded with domain shift [Nath 2025, Table 5; Li 2025, Table 5; Zhu 2026, Table 2].

## 1. What changes for layout when the script changes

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

## 2. Reported transfer results

### 2.1 Controlled cross-language detection: IndicDLP

- IndicDLP has 121,198 manually annotated pages, 42 region labels, 12 domains, and 11 Indic languages plus English [Nath 2025, Table 1; Sec. 1].
- The authors fine-tune YOLOv10x on each language subset and test on every other subset (Table 5 prints "mAP" without its IoU range; values on a 0-1 scale) [Nath 2025, Sec. 4.3, Table 5].
- Off-diagonal (unseen-language) scores are "generally" 20-25 points lower than in-language scores, which the authors read as reliance on script-specific features [Nath 2025, Sec. 4.3, text after Table 6].
- Languages that share a script transfer slightly better (Devanagari: Hindi and Marathi; Bengali script: Bengali and Assamese) but still stay below language-specific models, which the authors attribute to non-script visual shift [Nath 2025, Sec. 4.3].
- A model trained on all of IndicDLP beats each single-language model on its own language (for example English 0.50 vs 0.39; Marathi 0.60 vs 0.55) [Nath 2025, Table 5, last row].
- A 10K-image proportional subset (IndicDLP-mini) scores below the per-language diagonals, which the authors use to argue that script matters once data size is controlled [Nath 2025, Sec. 4.3, Table 5].
- Caveat: language subsets are not matched for domain or source, so the off-diagonal drop mixes script shift with document-type shift; the authors name such "non-script-based visual differences" themselves [Nath 2025, Sec. 4.3].

### 2.2 Dataset-level transfer between language-dominated sets

- M6Doc has 9,080 pages in Chinese and English (64% PDF, 31% scanned, 5% photographed) and 74 classes [Cheng 2023, Sec. 3, Table 1].
- Trained on M6Doc and tested on DocLayNet (common labels), TransDLANet gives 13.45 mAP vs 69.96 on M6Doc; trained on DocLayNet it gives 16.20 on M6Doc vs 71.37 on DocLayNet [Cheng 2023, Supp. Table 6].
- The authors attribute this to "the inconsistent layout" of the two datasets, not to language [Cheng 2023, Supp. Sec. C]. DocLayNet is close to 95% English with German 2.5%, French 1.0% and Japanese 1.0% [Pfitzmann 2022, Sec. 3].
- DocLayNet's authors state, without an experiment, that document language has "negligible impact" on object detection and segmentation models but may matter for methods that use text [Pfitzmann 2022, Sec. 3].
- Trained on DocLayNet and tested on IndicDLP, YOLOv10x scores 41 / 62 / 45 mAP on paragraph / table / figure, vs 85 / 85 / 78 for the IndicDLP-trained model [Nath 2025, Supp. Table 7].
- The IndicDLP-trained model keeps 76 paragraph mAP on M6Doc, while M6Doc's own model scores 92 [Nath 2025, Supp. Table 7].

### 2.3 Off-the-shelf parsers on many languages

- MDPBench has 3,400 images in 17 languages, digital-born and photographed, with public and private splits [Li 2026, Abstract].
- Open-source models lose on average 14.0% on non-Latin scripts relative to Latin scripts (and 17.8% on photographed pages) [Li 2026, Abstract; Sec. 4.1].
- MinerU2.5 and MonkeyOCR are "trained primarily on English and Chinese data", generalise to German, and fall below 10% on Arabic and Hindi [Li 2026, Sec. 4.1].
- For layout detection alone (PageIoU, digital-born pages), MinerU-2.5-VLM keeps above 85% on Arabic, Hindi and Russian, which the authors read as layout detection being "relatively insensitive to language differences" [Li 2026, Sec. 4.2, Table 4].
- PP-StructureV3's PageIoU is lower everywhere (55.7-70.9) but similar between English (63.7) and Arabic (59.3) [Li 2026, Table 4].
- KITAB-Bench evaluates three off-the-shelf layout detectors on 1,700 Arabic BCE-Arabic-v1 pages and 400 English DocLayNet pages [Heakl 2025, Sec. 3, Table 4].
- RT-DETR (Docling) scores mAP@0.5:0.95 0.566 on Arabic vs 0.541 on DocLayNet, and Yolo-doclaynet (MinerU) 0.369 vs 0.335; only Surya is lower on Arabic (0.381 vs 0.469) [Heakl 2025, Table 4]. KITAB-Bench does not state the training data of these detectors or how classes were mapped, and the Arabic and English pages come from different sources.
- HoloDP reports end-to-end edit distance (ED, lower is better) on OmniDocBench (English and Chinese) and on 11 new web-derived language subsets: MinerU-1.2B 0.2034 vs mean 0.6598, PP-StructureV3 0.1875 vs 0.2826, dots.ocr 0.1425 vs 0.2557 [Zhu 2026, Table 2].
- HoloDP's own direction-aware parser is worse on OmniDocBench (0.2248) but best on the 11 underrepresented subsets (mean 0.1954) [Zhu 2026, Table 2; Sec. 5.2].

### 2.4 Line and baseline detection on Arabic script

- With the same U-Net baseline detector, BADAM gives F 0.924 (P 0.941, R 0.901) vs 0.954 (P 0.944, R 0.966) on the Latin cBAD 2017 simple track [Kiessling 2019, Table 1].
- The recall gap comes from missed heaped fragments and vertical writing, and many missegmented lines are ornate, slanted or poetry [Kiessling 2019, Sec. 4, Fig. 5].
- The authors conclude that semantic segmentation "can be employed for a wide variety of scripts" given script-agnostic post-processing, and leave open whether the remaining gap needs script-specific adaptation [Kiessling 2019, Sec. 4].
- The paper reports each test set separately and does not describe training on one script and testing on the other [Kiessling 2019, Sec. 4].
- No paper read here reports a Latin-trained line or baseline model tested on Arabic or Hebrew with numbers; Palmira (trained on Indic palm leaves) shows only qualitative out-of-dataset predictions on South-East Asian, Arabic and Hebrew manuscripts [Sharan 2021, Sec. 6, Fig. 6].
- LineTR's project page also shows only qualitative zero-shot results outside palm-leaf data [Agrawal 2024, project page].

### 2.5 Text-dependent models across languages

- XFUND extends FUNSD to Chinese, Japanese, Spanish, French, Italian, German and Portuguese [Xu 2021, Sec. 3].
- Fine-tuned on English FUNSD only, LayoutXLM-large reaches SER F1 0.6896 (Chinese), 0.519 (Japanese), 0.5905 (German), vs 0.9161 / 0.8033 / 0.8361 when fine-tuned on each language [Xu 2021, Tables 2-3].
- The text-only XLM-RoBERTa-base drops further, for example Chinese 0.8774 to 0.4144 [Xu 2021, Tables 2-3]. The authors read the smaller drop of LayoutXLM as evidence that it "can capture the common layout invariance among different languages" [Xu 2021, Sec. 4, text on Table 3].
- Translating XFUND forms into English with M2M100 before running an English-trained LiLT gives lower F1 than direct zero-shot testing in every language (for example German 0.49 direct vs 0.43 translated) [Kastanas 2023, Table 4].
- These are token labelling tasks on forms, not region detection; they show how text-dependent layout models degrade, not how detectors do.

### 2.6 Within-script shift for comparison

- HJDataset's Faster R-CNN, applied zero-shot to another Japanese publication, scores 38.959 mAP; trained on 4 pages of the new publication from HJDataset weights it scores 81.638, and from COCO weights 69.925 [Shen 2020, Table 5].
- This drop happens with no script change, which is a reminder that cross-dataset drops in Section 2.2 cannot be credited to language alone.

## 3. Results table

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

## 4. Is layout analysis script-agnostic in practice?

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

## 5. Methods that help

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

## 6. Tools, code and data (URL and licence)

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

## 7. Open questions

- No paper read here trains a line or baseline detector on Latin and tests it on Arabic, Hebrew or vertical Chinese with numbers; BADAM gives only per-script in-domain scores [Kiessling 2019, Table 1].
- How much of IndicDLP's 20-25 point cross-language drop is script and how much is the per-language mix of domains and sources? A domain-matched split would separate them [Nath 2025, Sec. 4.3].
- Is high PageIoU on Arabic and Hindi in MDPBench a sign of script-agnostic detection, or of those languages being in the training data of MinerU-2.5-VLM and dots.mocr? Training language mixes are not given there [Li 2026, Sec. 4.1].
- Reading order for right-to-left and vertical pages has no shared metric across datasets; SCUT-CAB, HJDataset and Muharaf each encode it differently [Cheng 2022, README; Shen 2020, Sec. 4.3; Saeed 2024, p. 7].
- Hebrew is barely covered: no Hebrew layout dataset with reported detection numbers was found in this pass (the 2025 survey card lists Pinkas, 30 pages, text lines only; not opened).
- Do synthetic multilingual re-renderings carry over to historical scripts, where line shape (heaping, slanted baselines) and not text content is the problem? dots.ocr and HoloDP test only modern pages [Li 2025, Sec. 3.3; Zhu 2026, Sec. 3].

## References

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
