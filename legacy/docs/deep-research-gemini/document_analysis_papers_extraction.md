# Document Image Analysis & Historical Text Recovery: Literature Extraction

> **ℹ️ Integrated into library.** The 9 papers detailed here were captured into
> `library/topics/03_text_line_detection/surveys/recent-2024-2025.md` on
> 2026-07-05, with associated resource cards (datasets sdadds-guelma, vml-moc,
> vml-ahte; method gan-tls). This narrative is preserved as the source of
> record; per-paper cards to be minted in M2 once authors/venues are verified.

This document synthesizes granular methodological and experimental data extracted from the provided research papers, focusing on Document Image Analysis (DIA), Optical Character Recognition (OCR), and Historical Text Recovery.

---

## 1. Exploring few-shot text line segmentation approaches in challenging ancient manuscripts
* **Issue / Venue:** IRCDL 2025 (CEUR Workshop Proceedings)
* **General Description:** Explores the viability of training semantic segmentation models using extremely limited data (few-shot learning) to segment text lines in complex, degraded historical manuscripts.
* **Datasets Used:** Proprietary subset of U-DIADS-Bib.
* **Dataset Description:** Historical manuscripts in Latin and Syriac; features two-column and three-column layouts with marginal paratexts; highly degraded. Dataset size is very small (105 images total, using only 3 training images per manuscript to simulate data scarcity).
* **Models Used:** FCN, PSPNet, and DeepLabv3+.
* **Architecture & Pipeline:** Encoder-decoder semantic segmentation treating line extraction as a dense pixel classification problem, optimized for few-shot constraints with a ResNet50 backbone.
* **Tools, Techniques & Loss:** Atrous Spatial Pyramid Pooling (ASPP), Jaccard Loss function, ADAM optimizer (learning rate $1\times10^{-3}$).
* **Metrics Used:** Pixel Intersection over Union (IU), Line IU, Detection Rate (DR), Recognition Accuracy (RA), F-measure (FM).
* **Results:** DeepLabv3+ achieved the best performance (Avg Pixel IU: 0.490, Line IU: 0.443). The overall low scores underscore that few-shot text line segmentation remains a highly challenging open problem, especially on the highly degraded 3-column Syriac manuscript.
* **Code Availability:** Not explicitly stated.

## 2. Text Line Segmentation of Ottoman Manuscripts
* **Issue / Venue:** 2025 33rd Signal Processing and Communications Applications Conference (SIU) / IEEE
* **General Description:** A comparative study evaluating different deep-learning approaches for the automatic segmentation of plain text lines in highly complex, cursive Ottoman manuscripts with overlapping text.
* **Datasets Used:** RASM Dataset and manually labeled Aşir Efendi manuscript.
* **Dataset Description:** Historical Arabic/Ottoman scientific manuscripts (10th–19th century). The RASM dataset contains 120 digitized TIFF images with XML ground truth. The Aşir Efendi dataset is a manually labeled 25-page Ottoman manuscript. High script complexity with dotted, tailed, and overlapping structures.
* **Models Used:** YOLO (You Only Look Once) v11 and U-Net.
* **Architecture & Pipeline:** YOLO was evaluated in two strategies: direct instance segmentation and Oriented Bounding Box (OBB) detection followed by segmentation. U-Net was used for fine-grained binary pixel-by-pixel segmentation followed by connected-component analysis.
* **Tools, Techniques & Loss:** Hungarian algorithm for matching ground truth to predictions; focal loss, foreground-weighted BCE, and boundary-weighted BCE tested for U-Net. Post-processing to merge overlapping polygons.
* **Metrics Used:** Pixel-level IoU, Precision, Recall, F1-score; Instance-level Recall and Precision.
* **Results:** YOLO instance segmentation achieved the highest performance with a pixel-level IoU of 83.9% and an F1-score of 91%. U-Net struggled significantly with touching lines and missed character tails.
* **Code Availability:** Not explicitly stated (utilized Ultralytics YOLO11).

## 3. Traiter des manuscrits endommagés par le feu grâce à l'augmentation de données par IA
* **Issue / Venue:** Studi francesi, 2025 (HAL Open Science)
* **General Description:** Investigates the use of Generative Adversarial Networks (GANs) for data augmentation and image restoration to overcome the drastic performance drop of HTR models when processing fire-damaged manuscripts.
* **Datasets Used:** CREMMA medievals and Torino L.II.14 dataset.
* **Dataset Description:** 14th-century historical manuscripts in French. The Torino L.II.14 manuscript is severely damaged by fire (burnt edges, shrunk parchment, text loss). CREMMA contains 600 pages (13th-15th century).
* **Models Used:** CycleGAN and Pix2Pix.
* **Architecture & Pipeline:** Two strategies: (1) CycleGAN used for image-to-image translation to visually repair and restore missing gaps (lacunae) in the parchment, (2) Pix2Pix utilized to generate 100 fully synthetic manuscript pages from semantic baseline masks to augment training data for layout analysis.
* **Tools, Techniques & Loss:** Frechet Inception Distance (FID) for evaluating synthetic image quality; eScriptorium baseline generic models for layout extraction.
* **Metrics Used:** Frechet Inception Distance (FID), Line Detection Precision, Line Detection Recall.
* **Results:** Using the synthetically generated pages to augment the training data (100 synthetic + 50 real) boosted line detection Precision from 3% to 72% and Recall from 8% to 77%, proving GAN-based augmentation highly effective for damaged corpora.
* **Code Availability:** Dataset available on GitHub (HTR-United/cremma-medieval & RESCAPE-Biblissima/Torino_L-II-14).

## 4. Enhanced Text Extraction from Low-Quality Legacy Documents Using TrOCR Assisted by Line Detection
* **Issue / Venue:** WECON 2025 / IEEE
* **General Description:** Focuses on improving text extraction from challenging typewriter-era government documents by combining a robust line detection model with a transformer-based recognizer.
* **Datasets Used:** Proprietary archived Indian government documents.
* **Dataset Description:** Low-resolution, faded, and degraded legacy documents with unstructured formats. Annotated line-wise.
* **Models Used:** Detectron2, TrOCR, SymSpell.
* **Architecture & Pipeline:** A two-stage pipeline: Detectron2 first segments individual text lines, followed by a domain-specifically fine-tuned Microsoft TrOCR model for text extraction.
* **Tools, Techniques & Loss:** Mixed-precision training on constrained resources. SymSpell algorithm utilized for post-OCR dictionary-based spelling correction.
* **Metrics Used:** Character Error Rate (CER), Word Error Rate (WER).
* **Results:** Achieved a CER of 7.01 and a WER of 14.21 on the validation set, demonstrating a significant improvement over the base TrOCR model.
* **Code Availability:** Not explicitly stated.

## 5. ALDII: Adaptive Learning-based Document Image Inpainting
* **Issue / Venue:** Neurocomputing 2025 / Elsevier
* **General Description:** Addresses the contradiction in document image inpainting where improving machine legibility (OCR) often degrades visual quality for human readers. 
* **Datasets Used:** Datasets containing degraded handwritten Chinese characters.
* **Dataset Description:** Degraded financial and historical documents with handwritten Chinese text.
* **Models Used:** ALDII (Adaptive Learning-based Document Image Inpainting).
* **Architecture & Pipeline:** Deep Learning-based Document Image Inpainting incorporating Domain Adaptation (Deep CORAL).
* **Tools, Techniques & Loss:** Combines a reconstruction loss (to preserve human visual quality) and an OCR-driven loss (to optimize for machine legibility) to establish a common feature space.
* **Metrics Used:** OCR recognition accuracy metrics and visual quality metrics.
* **Results:** Successfully optimizes both human readability and machine OCR accuracy simultaneously without corrupting the visual aesthetic of the character.
* **Code Availability:** Not explicitly stated.

## 6. SDADDS-Guelma: A large-scale dataset for degraded Arabic document analysis
* **Issue / Venue:** Expert Systems With Applications 2025 / Elsevier
* **General Description:** Addresses the severe shortage of annotated data for historical Arabic documents by generating a massive synthetic dataset.
* **Datasets Used:** SDADDS-Guelma (Newly introduced).
* **Dataset Description:** Over 9.6 million synthetic degraded Arabic document images (both printed and handwritten). Includes diverse physical degradation models: local noise, bleed-through (show-through), skew, and page curvature applied to blank historical backgrounds. 
* **Models Used:** Synthetic data generation pipeline using noise/degradation models.
* **Architecture & Pipeline:** Synthesizes images and provides multi-level ground truth (textual, pixel-level binary, and structural XML).
* **Tools, Techniques & Loss:** Algorithmic degradation modeling.
* **Metrics Used:** Dataset benchmarking metrics.
* **Results:** Provides a versatile, large-scale benchmark for tasks ranging from document binarization to end-to-end text recognition.
* **Code Availability:** Dataset intended for public release.

## 7. YOLO-HTR: Page-Level Recognition of Historical Handwritten Document Collections
* **Issue / Venue:** AIST 2023 / Springer (Published in 2024/2025 bounds)
* **General Description:** Proposes a unified page-level HTR model that bypasses the costly preprocessing step of extracting individual text lines before recognition.
* **Datasets Used:** Historical Russian archives.
* **Dataset Description:** Archival cursive handwriting featuring transcripts with missing or illegible characters (blanks).
* **Models Used:** YOLO-HTR.
* **Architecture & Pipeline:** Merges a YOLO v8 object detection head with a Vertical Attention Network (VAN) text decoder to simultaneously detect and recognize text.
* **Tools, Techniques & Loss:** Introduced a modified CTC-loss function to natively handle ground-truth transcripts containing unknown/illegible characters.
* **Metrics Used:** Page-level recognition accuracy metrics (CER/WER).
* **Results:** Successfully closes the performance gap between line-level and page-level models without requiring explicit line cropping.
* **Code Availability:** Not explicitly stated.

## 8. Detecting Spiral Text Lines in Aramaic Incantation Bowls
* **Issue / Venue:** ICPR / Springer (978-3-031-78495-8), 2025
* **General Description:** Focuses on extracting highly unconventional spiral text lines inscribed on ancient artifacts, which break traditional horizontal/vertical OCR engines.
* **Datasets Used:** Images of Aramaic incantation bowls.
* **Dataset Description:** Sasanian Mesopotamia (4th–7th centuries CE). Features unconstrained, overlapping characters in varying orientations and spiral text flows.
* **Models Used:** UNet-based encoder-decoder model.
* **Architecture & Pipeline:** Utilizes a ResNeXt backbone within a UNet architecture to segment the spiral text lines.
* **Tools, Techniques & Loss:** Introduced a novel "Fuzzy IoU" metric using morphological dilation and distance transforms.
* **Metrics Used:** Fuzzy IoU (replaces standard IoU to prevent over-penalizing minor pixel shifts on thin lines).
* **Results:** Successfully extracts non-linear spiral text lines, accommodating the unique geometry of the bowls.
* **Code Availability:** Not explicitly stated.

## 9. GAN-based text line segmentation method for challenging handwritten documents
* **Issue / Venue:** IJDAR 2025 / Springer
* **General Description:** Treats Text Line Segmentation (TLS) as an image-to-image translation problem using generative AI.
* **Datasets Used:** VML-AHTE and VML-MOC datasets.
* **Dataset Description:** Challenging Arabic handwritten documents featuring highly skewed, curved, overlapping characters, heavy diacritics, and marginal notes.
* **Models Used:** pix2pix GAN.
* **Architecture & Pipeline:** Combines a U-Net generator with a PatchGAN discriminator to produce optimal segmentation masks for each text line.
* **Tools, Techniques & Loss:** Adversarial loss combined with pixel-level translation loss.
* **Metrics Used:** Segmentation accuracy (IoU, F-measure).
* **Results:** Achieved state-of-the-art segmentation accuracy on the VML-MOC dataset, successfully isolating highly curved and overlapping Arabic text lines.
* **Code Availability:** Not explicitly stated.
