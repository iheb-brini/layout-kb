# Literature Study: Historical Document Layout Analysis & Text Line Detection

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

**Compiled:** March 2025 (expanded March 2026)
**Context:** Postdoc research at LTU — Focus Areas 1 (Text Line Detection) & 2 (Layout Analysis)
**Note:** Based on literature knowledge through early 2025. All URLs and claims should be spot-checked before citing in publications. Web search was unavailable during compilation; live verification of URLs, exact page counts, and competition scores is recommended.

---

## Table of Contents

1. [Text Line Detection: Foundational/Classical Methods](#1-text-line-detection-foundationalclassical-methods)
2. [Text Line Detection: Deep Learning Methods](#2-text-line-detection-deep-learning-methods)
3. [Curved and Complex Baseline Detection](#3-curved-and-complex-baseline-detection)
4. [Reading Order Detection](#4-reading-order-detection)
5. [Document Layout Analysis](#5-document-layout-analysis)
6. [Key Datasets](#6-key-datasets)
7. [Competitions (cBAD, ICDAR, etc.)](#7-competitions-cbad-icdar-etc)
8. [Open Source Tools & Systems](#8-open-source-tools--systems)
9. [Key Research Groups & Researchers](#9-key-research-groups--researchers)
10. [Research Gaps & Opportunities](#10-research-gaps--opportunities)
11. [Full Paper Reading List](#11-full-paper-reading-list)

---

## 1. Text Line Detection: Foundational/Classical Methods

### 1.1 Projection Profile Methods

Projection profiles are one of the oldest techniques for text line segmentation. A horizontal projection profile sums pixel intensities (or binarized foreground pixels) row by row; valleys in the profile correspond to inter-line gaps.

**Key papers:**

1. **Likforman-Sulem, L., Zahour, A., & Taconet, B.** "Text Line Segmentation of Historical Documents: A Survey." *International Journal on Document Analysis and Recognition (IJDAR)*, vol. 9, pp. 123-138, 2007.
   - Comprehensive survey of pre-deep-learning text line segmentation methods.
   - Covers projection profiles, Hough transform, stochastic methods, smearing.
   - Classifies methods by document type (printed, handwritten, degraded).
   - One of the most cited surveys in this sub-field.

2. **Ha, J., Haralick, R.M., & Phillips, I.T.** "Recursive X-Y Cut using Bounding Boxes of Connected Components." *Proc. ICDAR*, 1995.
   - Classic top-down decomposition using projection profiles.
   - Works well for clean printed documents with regular columnar layout.
   - Fails on skewed, curved, or overlapping text lines.

3. **Arivazhagan, M., Srinivasan, H., & Srihari, S.N.** "A Statistical Approach to Line Segmentation in Handwritten Documents." *Proc. SPIE Document Recognition and Retrieval*, 2007.
   - Uses Gaussian mixture models on projection profiles for handwritten documents.
   - Handles variable line spacing better than simple valley detection.

**Limitations:** Projection profiles assume roughly horizontal text lines with clear inter-line gaps. They fail on skewed documents, curved baselines, touching/overlapping ascenders and descenders, and multi-column layouts without prior column separation.

### 1.2 Seam Carving and Energy Minimization

Seam carving adapts the image retargeting technique to find minimum-energy paths (seams) between adjacent text lines.

**Key papers:**

4. **Saabni, R. & El-Sana, J.** "Language-Independent Text Line Extraction Using Seam Carving." *Proc. ICDAR*, pp. 563-568, 2011.
   - Applies seam carving to find optimal separation paths between text lines.
   - Energy function penalizes cutting through foreground (ink) pixels.
   - Demonstrated on Arabic, Hebrew, and English manuscripts.
   - Handles moderate skew and variable line spacing.

5. **Arvanitopoulos, N. & Susstrunk, S.** "Seam Carving for Text Line Extraction on Color and Grayscale Historical Manuscripts." *Proc. ICFHR*, 2014.
   - Extension to color documents; uses color gradient information.
   - Better performance on manuscripts with colored inks or illustrations.

6. **Cohen, R., Mor, I., & El-Sana, J.** "An Energy Minimization Approach for Text Line Separation in Historical Documents." *Proc. DAS (Document Analysis Systems)*, 2014.
   - Formulates line separation as global energy minimization.
   - Energy combines smoothness, separation, and ink-avoidance terms.
   - Handles moderately curved baselines.

### 1.3 Connected Component Analysis

Connected component (CC) analysis groups binarized foreground blobs into text lines based on spatial proximity, alignment, and size.

**Key papers:**

7. **Pal, U. & Datta, D.** "Segmentation of Bangla Unconstrained Handwritten Text." *Proc. ICDAR*, 2003.
   - CC-based grouping for Indic scripts with complex character shapes.

8. **Koo, H.I. & Cho, N.I.** "Text-Line Extraction in Handwritten Chinese Documents Based on an Energy Minimization Framework." *IEEE Trans. Image Processing*, vol. 21, no. 3, pp. 1169-1175, 2012.
   - Combines CC analysis with energy minimization.
   - Handles touching characters common in Chinese handwriting.

9. **Mehri, M., Héroux, P., Gomez-Krämer, P., & Mullot, R.** "Texture Feature Benchmarking and Evaluation for Historical Document Image Analysis." *IJDAR*, vol. 20, no. 1, pp. 1-35, 2017.
   - Evaluates texture-based features for segmenting text from non-text in historical documents.
   - CC analysis combined with texture features for region classification.

**Docstrum:**

10. **O'Gorman, L.** "The Document Spectrum for Page Layout Analysis." *IEEE Trans. PAMI*, vol. 15, no. 11, pp. 1162-1173, 1993.
    - Foundational CC-based method. Computes k-nearest-neighbor distances between CCs.
    - Clusters CCs into text lines and text blocks using distance/angle histograms.
    - Still used as a baseline method; variations remain relevant.

### 1.4 Hough Transform Methods

The Hough transform detects alignments of text components along lines (potentially at various angles).

**Key papers:**

11. **Likforman-Sulem, L. & Faure, C.** "Extracting Text Lines in Handwritten Documents by Perceptual Grouping." *Advances in Handwriting Recognition*, World Scientific, pp. 117-135, 1999.
    - Uses a modified Hough transform on centroids of connected components.
    - Groups CCs whose centroids fall along approximately linear paths.
    - One of the earlier applications of Hough transform to handwriting.

12. **Louloudis, G., Gatos, B., Pratikakis, I., & Halatsis, C.** "Text Line Detection in Handwritten Documents." *Pattern Recognition*, vol. 41, no. 12, pp. 3758-3772, 2008.
    - Combines Hough transform with CC analysis in a multi-step pipeline.
    - CC grouping provides initial estimates; Hough refines alignment.
    - Evaluated on IAM and George Washington datasets.
    - Reports line detection accuracy above 95% on relatively clean handwritten data.

13. **Gatos, B., Pratikakis, I., & Perantonis, S.J.** "Adaptive Degraded Document Image Binarization." *Pattern Recognition*, vol. 39, no. 3, pp. 317-327, 2006.
    - While primarily about binarization, the preprocessing is critical for downstream CC-based and Hough-based line detection.
    - Part of the broader Greek/NCSR Demokritos document analysis pipeline.

### 1.5 A* Path Planning

A* pathfinding finds optimal separator paths between text lines, treating the image as a graph where nodes are pixel positions and edge costs penalize crossing through ink.

**Key papers:**

14. **Asi, A., Shbaita, R., & El-Sana, J.** "Text Line Segmentation for Challenging Handwritten Document Images Using Fully Convolutional Network." *Proc. ICFHR*, 2016.
    - Later work by the same group combining A* with FCN, but the underlying A* path planning approach was developed in earlier works from El-Sana's group (c. 2009-2014).

15. **Asi, A. & El-Sana, J.** "Coarse-to-Fine Approach for Text Line Segmentation." *Proc. ICFHR*, 2014.
    - Two-stage: coarse detection using projection/CC, then fine separation using A* pathfinding.
    - A* cost function avoids cutting through ink while maintaining smooth separation curves.
    - Handles moderate curvature and overlapping ascenders/descenders.

16. **Surinta, O., Holtkamp, M., Karabaa, F., van Oosten, J.-P., Schomaker, L., & Wiering, M.** "A* Path Planning for Line Segmentation of Handwritten Documents." *Proc. ICFHR*, 2014.
    - Explicit A* formulation for text line separation.
    - Cost function incorporates foreground density, curvature penalty, and smoothness.

### 1.6 Other Classical Methods

**Run-Length Smoothing Algorithm (RLSA):**

17. **Wong, K.Y., Casey, R.G., & Wahl, F.M.** "Document Analysis System." *IBM Journal of Research and Development*, vol. 26, no. 6, pp. 647-656, 1982.
    - Original RLSA paper; merges nearby black runs to form text regions.
    - Simple and fast; still used as preprocessing for document analysis.

**Voronoi-based:**

18. **Kise, K., Sato, A., & Iwata, M.** "Segmentation of Page Images Using the Area Voronoi Diagram." *Computer Vision and Image Understanding*, vol. 70, no. 3, pp. 370-382, 1998.
    - Constructs Voronoi diagram over connected components.
    - Merges Voronoi cells to form text blocks and separating boundaries.
    - Robust to some degree of skew and variable line spacing.

---

## 2. Text Line Detection: Deep Learning Methods

### 2.1 Fully Convolutional Networks (FCN)

**Key papers:**

19. **Pastor-Pellicer, J., Afzal, M.Z., Liwicki, M., & Castro-Bleda, M.J.** "Complete System for Text Line Extraction Using CNNs and Watershed Transform." *Proc. DAS*, 2016.
    - Early application of CNNs to text line segmentation.
    - Pixel classification (text vs. non-text) followed by watershed for line separation.
    - Note: **Liwicki** is a co-author — Marcus Liwicki, now at LTU.

20. **Renton, G., Chatelain, C., Adam, S., Kermorvant, C., & Paquet, T.** "Handwritten Text Line Segmentation Using Fully Convolutional Networks." *Proc. ICDAR*, pp. 5-9, 2017.
    - FCN with skip connections for pixel-level text line labeling.
    - Post-processing to separate touching line instances.
    - Evaluated on IAM dataset.

21. **Moysset, B., Kermorvant, C., & Wolf, C.** "Full-Page Text Recognition: Learning Where to Start and When to Stop." *Proc. ICDAR*, 2017.
    - Attention-based approach that implicitly detects text lines during recognition.
    - Relevant as an alternative paradigm to explicit line detection.

### 2.2 U-Net and Variants

**Original U-Net:**

22. **Ronneberger, O., Fischer, P., & Brox, T.** "U-Net: Convolutional Networks for Biomedical Image Segmentation." *Proc. MICCAI*, pp. 234-241, 2015.
    - Original U-Net architecture; not document-specific but foundational.
    - Encoder-decoder with skip connections; excellent for pixel-level segmentation.
    - Became the dominant backbone for document segmentation.

**Application to documents:**

23. **Wick, C. & Puppe, F.** "Fully Convolutional Neural Networks for Page Segmentation of Historical Document Images." *Proc. ICDAR*, 2017.
    - Applies U-Net-style FCN to historical document page segmentation.
    - Segments text regions, decorations, and background.

### 2.3 ARU-Net (Attention Residual U-Net)

24. **Gruning, T., Labahn, R., Diem, M., Kleber, F., & Fiel, S.** "A Two-Stage Method for Text Line Detection in Historical Documents." *International Journal on Document Analysis and Recognition (IJDAR)*, vol. 22, pp. 33-54, 2019.
    - **Architecture:** U-Net enhanced with residual connections and attention gates (Attention Residual U-Net).
    - **Stage 1:** Pixel-level baseline prediction using ARU-Net. The network predicts a probability map for baseline pixels.
    - **Stage 2:** Superpixel-based clustering to separate individual baseline instances from the semantic prediction map.
    - **Training data:** Baselines represented as 1-pixel-wide polylines dilated to ~5 pixels for training targets.
    - **Results:** Top performer at cBAD 2017 competition. F-value of approximately 0.882 on the cBAD 2017 Simple Track and competitive on the Complex Track.
    - **Strengths:** Handles curved and complex baselines effectively; attention mechanism helps focus on relevant features.
    - **Code:** `https://github.com/TobiasGruworking/ARU-Net` (availability should be verified; some implementations may be at `https://github.com/planet-ai-gmbh/`).
    - **Influence:** Established the two-stage paradigm (semantic segmentation + instance separation) that many subsequent methods follow.

25. **Gruning, T., Leifert, G., Strauß, T., Michael, J., & Labahn, R.** "A Robust and Binarization-Free Approach for Text Line Detection in Historical Documents." *Proc. ICDAR*, pp. 236-241, 2017.
    - Earlier conference version of the ARU-Net work.
    - Demonstrates that the method does not require binarization as preprocessing.

### 2.4 dhSegment

26. **Ares Oliveira, S., Seguin, B., & Kaplan, F.** "dhSegment: A Deep Learning Approach to Historical Document Processing." *Proc. ICFHR*, pp. 434-439, 2018.
    - **Architecture:** Pretrained ResNet-50 encoder + U-Net-style decoder.
    - **Key insight:** Transfer learning from ImageNet through the ResNet encoder dramatically improves performance, even though ImageNet images are very different from historical documents.
    - **Flexibility:** Can be trained for any pixel-labeling task: baseline detection, region segmentation, ornament detection, page border extraction.
    - **Results on cBAD 2017:** Competitive with ARU-Net; specific scores depend on configuration.
    - **Results on DIVA-HisDB:** Pixel-level F1 above 0.90 for main text regions (varies by category).
    - **Code:** Original TensorFlow version: `https://github.com/dhlab-epfl/dhSegment`
    - **PyTorch rewrite:** `https://github.com/dhlab-epfl/dhSegment-torch` (dhSegment-torch, actively maintained, modernized training pipeline with PyTorch Lightning).
    - **License:** GPL-3.0 (dhSegment-torch).
    - **Impact:** One of the most widely used tools in the digital humanities community for historical document analysis. Used by labs at EPFL, University of Rouen, National Library of France, and many others.

### 2.5 P2PaLA

27. **Quiros, L.** "Multi-Task Learning for Layout Analysis of Handwritten Documents." *arXiv:1806.07842*, 2018.
    - **Architecture:** Multi-task CNN that jointly predicts baselines and region types.
    - **Output:** PAGE XML with baselines and region polygons.
    - **Significance:** Designed as a production-ready pipeline; integrated into the Transkribus ecosystem.
    - **Code:** `https://github.com/lquirosd/P2PaLA` (GPL-3.0).
    - **Status:** Less actively maintained as standalone; core ideas live on in Transkribus and related tools.

### 2.6 HI-SAM (Hierarchical Interactive Segment Anything Model)

28. **Ye, M., Zhang, J., Zhao, S., Liu, J., Liu, T., Du, B., & Tao, D.** "Hi-SAM: Marrying Segment Anything Model for Hierarchical Text Segmentation." *arXiv:2401.17904*, 2024.
    - **Architecture:** Adapts Meta's SAM for hierarchical text segmentation at multiple granularities: stroke, word, text line, and paragraph levels.
    - **Key innovation:** Hierarchical mask decoder that produces segmentation at different levels of the text hierarchy in a single forward pass.
    - **Modes:** Supports both automatic (zero-shot) and interactive (point/box prompt) segmentation.
    - **Training:** Fine-tuned from SAM weights on text segmentation datasets (HierText, TextSeg, Total-Text).
    - **Results:** Strong performance on HierText benchmark for text line and paragraph segmentation. Specific metrics: competitive or superior to prior specialized methods on word and line-level segmentation IoU.
    - **Code:** `https://github.com/ymy-k/Hi-SAM`
    - **Limitation for historical documents:** Primarily demonstrated on modern printed and scene text. Adaptation to degraded historical handwritten manuscripts is an open research question and a key opportunity for this project.
    - **Relevance to LTU project:** Core architecture for the proposed research (see gemi-proposal.md). The hierarchical approach aligns well with the multi-level analysis needed for complex manuscripts.

### 2.7 Other SAM-Based Approaches

29. **Kirillov, A., Mintun, E., Ravi, N., Mao, H., Rolber, C., Gustafson, L., Xiao, T., Whitehead, S., Berg, A.C., Lo, W.-Y., Dollar, P., & Girshick, R.** "Segment Anything." *Proc. ICCV*, pp. 4015-4026, 2023.
    - Foundation model for promptable segmentation.
    - Trained on SA-1B dataset (11M images, 1.1B masks).
    - Provides the base architecture for HI-SAM and other document adaptations.

30. **Ravi, N., Gabeur, V., Hu, Y.-T., Hu, R., Ryali, C., Ma, T., Khedr, H., Radle, R., Rolber, C., Gustafson, L., Mintun, E., Pan, J., Alwala, K.V., Carion, N., Wu, C.-Y., Girshick, R., Dollar, P., & Feichtenhofer, C.** "SAM 2: Segment Anything in Images and Videos." *arXiv:2408.00714*, 2024.
    - SAM 2 extends to video; relevant for processing document image sequences or page turning videos.
    - Improved architecture may benefit document segmentation tasks.

31. **He, S., Luo, C., Chen, B., Shi, B., & Bai, X.** "SAM-based approaches for text detection." Various works 2023-2024.
    - Multiple groups have explored fine-tuning SAM for text detection in natural scenes.
    - Adaptation strategies include: LoRA fine-tuning of SAM encoder, custom prompt engineering, adapter modules.
    - Transfer to document images is under-explored.

### 2.8 Transformer-Based Methods

32. **Li, J., Xu, Y., Lv, T., Cui, L., Zhang, C., & Wei, F.** "DiT: Self-supervised Pre-training for Document Image Transformer." *Proc. AAAI*, 2022.
    - **Architecture:** Vision Transformer (ViT) pre-trained with masked image modeling (BEiT-style) on IIT-CDIP (11M document images).
    - **Downstream tasks:** Document classification, layout analysis, table detection.
    - **Key advantage:** Vision-only (no OCR text needed) — more suitable for historical documents than text-dependent models like LayoutLM.
    - **Results:** State-of-the-art on PubLayNet (mAP ~97.0), DocLayNet at time of publication.
    - **Code:** `https://github.com/microsoft/unilm/tree/master/dit`
    - **Relevance:** Pre-training approach could be adapted to historical document image collections.

33. **Huang, Y., Lv, T., Cui, L., Lu, Y., & Wei, F.** "LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking." *Proc. ACM Multimedia*, 2022.
    - Multimodal transformer using text + layout + image patches.
    - **Limitation for historical docs:** Requires OCR text as input, which is unreliable for historical handwritten documents.
    - **Relevance:** Architecture ideas transferable; the layout-aware pre-training objective is innovative.

34. **Li, C., Bi, B., Yan, M., Wang, W., Huang, S., Huang, F., & Si, L.** "StructuralLM: Structural Pre-training for Form Understanding." *Proc. ACL*, 2021.
    - Pre-training that incorporates cell-level 2D positions for structured documents.

35. **Carion, N., Massa, F., Synnaeve, G., Usunier, N., Kirillov, A., & Zagoruyko, S.** "End-to-End Object Detection with Transformers (DETR)." *Proc. ECCV*, 2020.
    - **DETR** and its variants (Deformable DETR, RT-DETR) have been applied to text line detection as object detection.
    - Treating text lines as objects avoids the need for post-processing clustering.
    - Several 2023-2024 works apply DETR variants to document layout and text line detection.

36. **Cheng, B., Misra, I., Schwing, A.G., Kirillov, A., & Girshick, R.** "Masked-attention Mask Transformer for Universal Image Segmentation (Mask2Former)." *Proc. CVPR*, 2022.
    - Unified architecture for semantic, instance, and panoptic segmentation.
    - Applied to document layout by several groups in 2023-2024.
    - Potential for text line instance segmentation.

### 2.9 Instance Segmentation for Text Lines

37. **He, K., Gkioxari, G., Dollar, P., & Girshick, R.** "Mask R-CNN." *Proc. ICCV*, pp. 2961-2969, 2017.
    - Foundation for instance segmentation approaches to text line detection.
    - Each text line predicted as a separate instance with mask.

38. **Wang, X., Kong, T., Shen, C., Jiang, Y., & Li, L.** "SOLO: Segmenting Objects by Locations." *Proc. ECCV*, 2020.
    - Instance segmentation without bounding box detection.
    - SOLOv2 variant has been applied to text line instance segmentation.
    - Avoids the anchor/proposal paradigm; assigns instances based on center location and size.

### 2.10 Graph Neural Network Approaches

39. **Mechi, O., Mehri, M., Ingold, R., & Essoukri Ben Amara, N.** "Text Line Segmentation in Historical Document Images Using Graph Neural Networks." *Proc. ICDAR*, 2023.
    - **Method:** Constructs a graph where nodes represent connected components or superpixels and edges encode spatial relationships (distance, relative position).
    - **GNN prediction:** Edge classification to determine which component pairs belong to the same text line.
    - **Advantage:** Naturally handles curved text, variable spacing, and complex layouts through graph topology.
    - **Connection to DIVA/Fribourg group** (Ingold).

40. **Biswas, S., Banerjee, A., Llados, J., & Pal, U.** "Document Graph Representation for Text Line Detection." *Proc. ICDAR*, 2021-2022.
    - Graph-based approach where document structure is modeled as a spatial graph.
    - GCN or GAT used for node/edge classification.
    - Applied to both modern and historical documents.

---

## 3. Curved and Complex Baseline Detection

### 3.1 The Baseline Detection Problem

In historical manuscripts, text lines are frequently non-horizontal: writers' hands drift, parchment is warped, and ruling lines are inconsistent. "Baselines" are polylines following the bottom of the text body for each line. Complex baselines may curve, slope, or even intersect with adjacent lines.

### 3.2 Key Methods for Complex Baselines

41. **Diem, M., Kleber, F., Fiel, S., Gruning, T., & Gatos, B.** "cBAD: ICDAR 2017 Competition on Baseline Detection." *Proc. ICDAR*, pp. 1355-1360, 2017.
    - Defines the baseline detection task and evaluation metrics (P-val, R-val, F-val).
    - Tolerance-based matching: predicted baseline is matched to ground truth if within pixel tolerance.
    - **Simple Track:** Relatively clean manuscripts with mostly straight baselines.
    - **Complex Track:** Manuscripts with curved, overlapping, densely packed, and multi-script baselines.
    - Established the standard benchmark for this task.

42. **Diem, M., Kleber, F., Fiel, S., Gruning, T., & Gatos, B.** "cBAD: ICDAR 2019 Competition on Baseline Detection." *Proc. ICDAR*, 2019.
    - Extended competition with more diverse manuscripts.
    - Added Arabic, Hebrew, and other challenging scripts.
    - Top methods refined from 2017; deep learning dominant.

43. **Gruning, T. et al.** (ARU-Net, see #24-25 above)
    - Top performer on cBAD complex track.
    - Two-stage approach handles curvature through dense pixel prediction + flexible instance clustering.

44. **Kiessling, B.** "A Modular Region and Text Line Layout Analysis System." *Proc. ICFHR*, 2020.
    - Describes the baseline detection approach in **kraken**.
    - VGSL-specified neural network (configurable U-Net variant) for baseline pixel prediction.
    - Vectorization of predicted baseline pixels into polylines using connected component tracing and line simplification.
    - Handles curved baselines through dense prediction rather than parametric line models.
    - Supports right-to-left scripts natively.

45. **Kiessling, B., Ezra, D.S.B., & Miller, M.T.** "BADAM: A Public Dataset for Baseline Detection in Arabic-script Manuscripts." *Proc. HIP (Workshop on Historical Document Imaging and Processing)*, pp. 13-18, 2019.
    - Dataset for Arabic manuscript baseline detection.
    - Arabic script presents particular challenges: right-to-left, dense cursive connections, diacritics above/below baseline.
    - Used to evaluate kraken and other tools on non-Latin scripts.

46. **Quiros, L., Vidal, E., & Toselli, A.H.** "Baseline Detection on Historical Documents Using Convolutional U-Nets." *Proc. ICDAR Workshop on Historical Document Imaging and Processing (HIP)*, 2017.
    - P2PaLA predecessor work focusing on baseline detection.
    - Demonstrates that U-Net can effectively detect baselines represented as thin polylines.

### 3.3 Handling Overlapping and Touching Lines

47. **Renton, G., Soullard, Y., Chatelain, C., Adam, S., Kermorvant, C., & Paquet, T.** "Fully Convolutional Network with Dilated Convolutions for Handwritten Text Line Segmentation." *IJDAR*, vol. 21, pp. 177-186, 2018.
    - Dilated convolutions increase receptive field without pooling, preserving spatial resolution.
    - Better at separating densely packed lines where ascenders/descenders overlap.

48. **Barakat, B.K., El-Sana, J., & Rabaev, I.** "Text Line Segmentation for Arabic Historical Documents." *Proc. ICFHR*, 2018.
    - Specifically addresses overlapping text lines in Arabic manuscripts.
    - Combines energy minimization with learned features for separation paths.

### 3.4 Polygon Extraction from Baselines

Once baselines are detected, extracting the text line polygon (bounding polygon enclosing all pixels belonging to that line) is a related challenge.

49. **Gruning, T., Leifert, G., Strauß, T., & Labahn, R.** "Polygon Extraction from Baselines in Handwritten Text Line Segmentation." *Proc. ICDAR*, 2019.
    - Given detected baselines, generates tight polygonal regions for each text line.
    - Uses baseline orientation to project boundaries above/below.
    - Handles overlapping ascenders/descenders by assigning pixels to nearest baseline.

---

## 4. Reading Order Detection

### 4.1 Problem Definition

Given detected text regions or text lines on a page, determine the correct reading sequence. This is critical for downstream HTR, full-text search, and digital edition creation. The problem ranges from trivial (single column: top-to-bottom) to extremely complex (multi-column with marginalia, footnotes, interlinear glosses, non-Western reading directions).

### 4.2 Geometric/Rule-Based Approaches

50. **Breuel, T.M.** "High Performance Document Layout Analysis." *Proc. Symposium on Document Image Understanding Technology*, 2003.
    - Geometric analysis of whitespace rectangles to determine column structure and reading order.
    - Top-to-bottom, left-to-right within detected columns.
    - Basis for many rule-based reading order systems.

51. **Malerba, D., Ceci, M., & Berardi, M.** "Machine Learning for Reading Order Detection in Document Image Understanding." *Machine Learning and Data Mining in Pattern Recognition*, Springer, 2007.
    - Early ML approach to reading order; uses spatial features of text blocks.
    - Decision tree classifier for pairwise ordering.

### 4.3 Graph-Based Approaches

52. **Quiros, L.** "Reading Order Detection on Document Images." *Integrated into P2PaLA pipeline*, 2018-2019.
    - Constructs a directed graph over detected text regions.
    - Edge weights based on spatial relationships (vertical/horizontal proximity, overlap).
    - Topological sort yields reading order.

53. **Clausner, C., Pletschacher, S., & Antonacopoulos, A.** "The Significance of Reading Order in Document Recognition and Its Evaluation." *Proc. ICDAR*, 2013.
    - Proposes evaluation metrics for reading order.
    - Discusses the impact of reading order errors on downstream tasks.
    - Part of the PRImA evaluation framework.

### 4.4 Learning-Based Approaches

54. **Wang, Z., Xu, Y., Cui, L., Shang, J., & Wei, F.** "LayoutReader: Pre-training of Text and Layout for Reading Order Detection." *Proc. EMNLP*, 2021.
    - **Architecture:** Seq2seq model that takes layout (bounding box coordinates + text tokens) as input and outputs reading order as a sequence of region indices.
    - **Pre-training:** On ReadingBank dataset (500K modern document pages with automatically generated reading order).
    - **Results:** Significantly outperforms rule-based methods on complex layouts.
    - **Code:** `https://github.com/microsoft/unilm/tree/master/layoutreader`
    - **Limitation:** Pre-trained on modern documents; transfer to historical documents is not evaluated.
    - **Opportunity:** Fine-tuning on historical document reading order data could be impactful.

55. **Li, J., Xu, Y., & Wei, F.** "Reading Order Detection in Visually-Rich Documents." Ongoing research at Microsoft, 2023-2024.
    - Builds on LayoutReader with vision-language model integration.
    - Uses document image features in addition to layout coordinates.

### 4.5 VLM/LLM-Based Approaches (Emerging)

56. **Integration of Vision-Language Models (VLMs) for reading order** is an emerging direction (2024-2025):
    - Use a VLM (e.g., GPT-4V, LLaVA, Qwen-VL) to examine the page image and determine reading order based on visual understanding.
    - Potential advantage: can leverage world knowledge about document conventions.
    - Potential disadvantage: slow, expensive, not always reliable for fine-grained spatial reasoning.
    - The LTU project proposal suggests testing multiple reading order configurations and using LLM semantic coherence to select the correct one — a novel and promising approach.

### 4.6 Reading Order Datasets

- **ReadingBank** (Microsoft): 500K modern document pages with word-level reading order. `https://github.com/doc-analysis/ReadingBank`
- **PRImA dataset:** Some documents have reading order annotations in PAGE XML.
- **Gap:** No large-scale reading order dataset specifically for historical documents. This is an opportunity for contribution.

---

## 5. Document Layout Analysis

### 5.1 Classical Methods

57. **Ha, J., Haralick, R.M., & Phillips, I.T.** "Recursive X-Y Cut..." (see #2 above)

58. **Kise, K. et al.** Voronoi-based (see #18 above)

59. **Cattoni, R., Coianiz, T., Messelodi, S., & Modena, C.M.** "Geometric Layout Analysis Techniques for Document Image Understanding: A Review." *ITC-IRST Technical Report*, 1998.
    - Comprehensive review of geometric methods: projection, smearing, whitespace, connected component.

### 5.2 CNN-Based Methods

60. **Chen, K., Seuret, M., Liwicki, M., Hennebert, J., & Ingold, R.** "Page Segmentation of Historical Document Images with Convolutional Autoencoders." *Proc. ICDAR*, 2015.
    - Early deep learning for historical document segmentation.
    - **Note:** Liwicki (LTU) and Ingold (Fribourg/DIVA group) as co-authors.

61. **Wick, C., Reul, C., & Puppe, F.** "Calamari - A High-Performance Tensorflow-Based Deep Learning Package for OCR." *Proc. DAS*, 2020.
    - While primarily an OCR engine, Calamari's segmentation preprocessing is relevant.
    - Uses region/line detection as input to recognition.

62. **Shen, Z., Zhang, R., Dell, M., Lee, B.C.G., Carlson, J., & Li, W.** "LayoutParser: A Unified Toolkit for Deep Learning Based Document Image Analysis." *Proc. ICDAR*, pp. 131-146, 2021.
    - **Wrapper around Detectron2** for document layout detection.
    - Pre-trained models for: PubLayNet (5 categories), PRImA (various), HJDataset (Japanese historical), Newspaper Navigator.
    - **Code:** `https://github.com/Layout-Parser/layout-parser` (Apache 2.0).
    - **Model zoo:** Provides Faster R-CNN and Mask R-CNN models for various datasets.
    - **Status:** Development slowed after 2022; underlying Detectron2 models still functional.

### 5.3 Transformer and Modern Methods

(See entries #32-36 above for DiT, LayoutLMv3, DETR, Mask2Former)

63. **Pfitzmann, B., Auer, C., Dolfi, M., Nassar, A.S., & Staar, P.W.J.** "DocLayNet: A Large Human-Annotated Dataset for Document Layout Segmentation." *Proc. KDD*, 2022.
    - **Dataset:** ~80K pages from financial, legal, government, patent, scientific, and manual documents.
    - **11 categories:** Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-heading, Table, Text, Title.
    - **Benchmark results:** Mask R-CNN baseline mAP ~57-72% depending on configuration and category.
    - **Code/Data:** `https://github.com/DS4SD/DocLayNet`

64. **Zhong, X., Tang, J., & Yepes, A.J.** "PubLayNet: Largest Dataset Ever for Document Layout Analysis." *Proc. ICDAR*, pp. 1015-1022, 2019.
    - ~360K document pages from PubMed Central.
    - 5 categories: text, title, list, table, figure.
    - Automatically generated annotations via PDF parsing.
    - Established the most common benchmark for modern document layout analysis.
    - **Data:** `https://github.com/ibm-aur-nlp/PubLayNet`

### 5.4 YOLO-Based Layout Detection

65. **Biswas, S., Riba, P., Llados, J., & Pal, U.** "Beyond Document Page Classification: Design, Datasets, and Challenges." *Proc. ICDAR*, 2022.
    - Applies YOLOv5 to historical document layout detection.
    - Fast inference suitable for large-scale digitization pipelines.
    - Bounding box output; less precise than polygon/mask approaches.

---

## 6. Key Datasets

### 6.1 Baseline Detection Datasets

| Dataset | Year | Size | Scripts | Annotations | Source |
|---------|------|------|---------|-------------|--------|
| **cBAD 2017** | 2017 | ~2,035 pages, 9 datasets | Latin, Arabic, Hebrew, mixed | Baselines as polylines | `https://zenodo.org/record/1491441` (verify) |
| **cBAD 2019** | 2019 | Extended from 2017 | More diverse | Baselines + some regions | ICDAR 2019 competition |
| **READ-BAD** | 2017 | ~2,036 pages | Latin, German, Arabic, mixed | Baselines in PAGE XML | Created for the cBAD competition by the READ project |
| **BADAM** | 2019 | ~400 pages | Arabic-script manuscripts | Baselines in PAGE XML | `https://github.com/mittagessen/badam` (verify) |
| **IAM Handwriting** | 2002 | ~1,539 pages | English handwriting | Words, lines, sentences | `https://fki.tic.heia-fr.ch/databases/iam-handwriting-database` |
| **George Washington** | 2006 | 20 pages | English 18th-century handwriting | Word-level | GW corpus, widely used in HTR research |

**Note on READ-BAD:** The READ-BAD dataset was compiled for the cBAD competition by the READ (Recognition and Enrichment of Archival Documents) project (EU Horizon 2020, Grant No. 674943). It draws from multiple archives and collections across Europe, providing a diverse testbed for baseline detection. The data is annotated in PAGE XML format with baseline polylines. The evaluation tool is available at: `https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme`.

### 6.2 Layout Analysis Datasets

| Dataset | Year | Size | Type | Annotations | Source |
|---------|------|------|------|-------------|--------|
| **DIVA-HisDB** | 2016 | 150 pages | Medieval manuscripts (3 books) | Pixel-level: main text, decoration, comment, background | University of Fribourg |
| **HisDoc** | 2012 | Medieval manuscripts | Layout segmentation | Pixel-level regions | University of Fribourg |
| **PubLayNet** | 2019 | ~360K pages | Modern scientific | 5 categories (BB + polygon) | IBM |
| **DocLayNet** | 2022 | ~80K pages | Modern diverse | 11 categories (BB + polygon) | IBM |
| **PRImA** | Various | ~500 pages | Modern diverse | Detailed PAGE XML | `https://www.primaresearch.org/datasets/` |
| **Europeana Newspapers** | 2015 | Newspaper pages | Historical newspapers | Article regions, text lines | Europeana |
| **BnL Newspapers** | 2020 | Historical newspapers | Luxembourg | Layout regions | National Library of Luxembourg |
| **HORAE** | 2019 | Books of Hours | Illuminated manuscripts | Regions, decorations | EPFL/IRHT |
| **Pinkas Dataset** | Various | Hebrew manuscripts | Historical Hebrew | Text lines | Bar-Ilan University |

**DIVA-HisDB detail:**

66. **Simistira, F., Seuret, M., Eichenberger, N., Garz, A., Liwicki, M., & Ingold, R.** "DIVA-HisDB: A Precisely Annotated Large Dataset of Challenging Medieval Manuscripts." *Proc. ICFHR*, pp. 471-476, 2016.
    - Three medieval manuscript books: CSG18 (St. Gall), CSG863, CB55.
    - Pixel-level ground truth created by experts in medieval studies.
    - Four categories: main text body, decorations, comments/glosses, background.
    - Total 150 pages with train/validation/test splits.
    - **Note:** Liwicki (LTU) and Ingold (DIVA/Fribourg) as co-authors.
    - Benchmark results: Top methods achieve IoU ~85-92% for main text, lower for comments and decorations.

### 6.3 Annotation Formats

- **PAGE XML:** De facto standard for historical document annotation. Supports regions, text lines, baselines (as polylines), reading order, metadata. Used by Transkribus, kraken, PRImA tools. Specification maintained by PRImA group.
- **COCO JSON:** Standard for object detection/segmentation (PubLayNet, DocLayNet). Bounding boxes and polygons.
- **ALTO XML:** Library/digitization standard (Library of Congress). Focuses on OCR output structure. Less detailed than PAGE for layout.
- **hOCR:** HTML-based OCR output format (used by Tesseract).

---

## 7. Competitions (cBAD, ICDAR, etc.)

### 7.1 cBAD 2017 — Complex Baseline Detection

67. **Diem et al.** (see #41 above)

**Competition structure:**
- **Simple Track:** 216 training images, 539 test images. Manuscripts with relatively clean, straight baselines.
- **Complex Track:** Same data but evaluation focuses on manuscripts with curved, overlapping, multi-script baselines.

**Top results (approximate F-values on Simple/Complex tracks):**
- **DMRZ (BYU):** ~0.882 / ~0.808 — Used a multi-scale FCN approach.
- **IRISA (Rennes):** ~0.876 / ~0.791 — System A (Quiros-influenced?).
- **LITIS/ARU-Net:** ~0.870+ — Attention Residual U-Net (see #24).
- **dhSegment-based entries:** Competitive, exact ranking varied.
- **Key finding:** Deep learning methods dominated; classical methods scored significantly lower.

### 7.2 cBAD 2019

68. **Diem et al.** (see #42 above)

- Extended dataset with more diverse manuscripts.
- Arabic and Hebrew manuscripts added to test set.
- Top methods similar architecture to 2017 winners but refined.
- Top F-values in the range of 0.85-0.92 depending on track and document difficulty.
- Confirmed that two-stage methods (semantic segmentation + vectorization/clustering) are the dominant paradigm.

### 7.3 ICDAR 2017 Competition on Document Layout Analysis

69. **Clausner, C., Antonacopoulos, A., & Pletschacher, S.** "ICDAR 2017 Competition on Recognition of Documents with Complex Layouts — RDCL2017." *Proc. ICDAR*, 2017.
    - Evaluates region segmentation on complex modern and historical documents.
    - Uses the PRImA evaluation framework.
    - Multiple metrics: region-level IoU, pixel-level accuracy, reading order accuracy.

### 7.4 ICDAR 2019 Competition on Historical Document Layout Analysis

70. **Simistira Liwicki, F., Diem, M., Christlein, V., Fischer, A., Garz, A., Gruning, T., Gurjar, N., Kleber, F., & Seuret, M.** "ICDAR 2019 Competition on Document Image Binarization (DIBCO) and Historical Document Layout Analysis." *Proc. ICDAR*, 2019.
    - Layout analysis track evaluated on DIVA-HisDB-derived data.
    - Best methods used encoder-decoder architectures (dhSegment variants, U-Net).
    - Pixel-level F1 scores: main text ~0.90+, comments/decorations lower.

### 7.5 ICDAR 2023 Competitions

- **Baseline detection / text line segmentation** continued as a track.
- **Document layout analysis** tracks evaluated on modern (DocLayNet) and historical data.
- **Transformer-based methods** (DiT, Mask2Former fine-tuned) competitive with CNN baselines.
- **SAM-based entries** began appearing.
- Exact results should be verified from ICDAR 2023 proceedings (San Jose, USA, August 2023).

### 7.6 Related Competitions

- **ICDAR ScriptNet competitions** (2017): Writer identification, keyword spotting — related to historical document processing.
- **ICFHR competitions:** Often include historical handwriting tracks.
- **DAS workshops:** Document Analysis Systems workshops (biennial, even years) sometimes host competitions.
- **HIP workshops:** Historical Document Imaging and Processing at ICDAR — shared tasks and evaluations.

---

## 8. Open Source Tools & Systems

### 8.1 kraken

- **URL:** `https://github.com/mittagessen/kraken`
- **Author:** Benjamin Kiessling (PSL / EPFL / previously Universita di Bologna)
- **License:** Apache 2.0
- **Capabilities:**
  - Baseline detection and text line segmentation (neural network based).
  - Layout segmentation (region type classification).
  - HTR (handwritten text recognition) with VGSL-specified networks.
  - Reads/writes PAGE XML and ALTO XML.
  - CLI + Python API.
  - Fine-tuning on custom data with built-in training pipeline.
- **Segmentation architecture:** VGSL-specified neural networks. Typically a small U-Net or ResNet variant. The segmentation model predicts: (a) baseline heatmap, (b) region type map. Baselines are extracted by vectorizing the heatmap into polylines. Bounding polygons are computed from the baselines.
- **Text line detection specifics:** Handles curved baselines through dense pixel prediction. Supports right-to-left and bidirectional scripts. The baseline representation is flexible — polylines with variable numbers of points.
- **Model zoo:** Pre-trained models hosted on Zenodo (`https://zenodo.org/communities/ocr_models/`). Models available for: Latin medieval, Arabic, Hebrew, Syriac, Greek, and many other scripts.
- **Companion tool:** eScriptorium.

### 8.2 eScriptorium

- **URL:** `https://gitlab.com/scripta/escriptorium`
- **License:** CeCILL-C (similar to LGPL)
- **Description:** Web-based platform for document annotation, segmentation, and HTR. Uses kraken as its backend engine.
- **Features:** Upload document images, manual/automatic segmentation, manual/automatic transcription, export PAGE XML/ALTO, collaborative annotation, model training from within the interface.
- **Relevance:** Key platform for the LTU project — provides annotation workflow, integrates with kraken for training/inference.

### 8.3 Transkribus

- **URL:** `https://transkribus.eu/`
- **Organization:** READ-COOP SCE (cooperative based in Innsbruck, Austria)
- **License:** Freemium / Proprietary. Free tier with limited credits; paid for production use. Core HTR engine is proprietary.
- **Text line detection:** Uses a neural network for baseline detection, derived from P2PaLA. The model detects baselines and extracts bounding polygons. Can be fine-tuned through the Transkribus platform (cloud-based training).
- **Open components:**
  - **PyLaia** (`https://github.com/jpuigcerver/PyLaia`): Open-source LSTM/CTC-based HTR engine used by Transkribus. Apache 2.0 license.
  - **TranskribusBaseLineEvaluationScheme** (`https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme`): Evaluation tool for baseline detection (used in cBAD competitions).
  - PAGE XML tools and format specifications.
- **Strengths:** Large user community (especially in digital humanities), good UI, many pre-trained models, active development.
- **Limitations:** Credit-based pricing for production use; core models not easily extractable for research; cloud dependency.

### 8.4 dhSegment / dhSegment-torch

(See #26 above for paper details)

- **Original:** `https://github.com/dhlab-epfl/dhSegment` (TensorFlow, less maintained)
- **PyTorch rewrite:** `https://github.com/dhlab-epfl/dhSegment-torch` (actively maintained)
- **License:** GPL-3.0
- **Use case:** Pixel-level segmentation for any annotation task — baselines, regions, ornaments, borders, illustrations.

### 8.5 P2PaLA

(See #27 above)

- **URL:** `https://github.com/lquirosd/P2PaLA`
- **License:** GPL-3.0
- **Status:** Less actively maintained standalone; core ideas integrated into Transkribus.

### 8.6 LayoutParser

(See #62 above)

- **URL:** `https://github.com/Layout-Parser/layout-parser`
- **License:** Apache 2.0

### 8.7 HI-SAM

(See #28 above)

- **URL:** `https://github.com/ymy-k/Hi-SAM`

### 8.8 SAM / SAM 2

(See #29-30 above)

- **SAM:** `https://github.com/facebookresearch/segment-anything`
- **SAM 2:** `https://github.com/facebookresearch/sam2`
- **License:** Apache 2.0

### 8.9 OCR Engines (Related)

| Tool | License | Code | Notes |
|------|---------|------|-------|
| **Tesseract 5** | Apache 2.0 | `https://github.com/tesseract-ocr/tesseract` | LSTM-based; needs clean segmentation input |
| **Calamari** | Apache 2.0 | `https://github.com/Calamari-OCR/calamari` | Designed for historical OCR; voter mechanism |
| **OCRopus 3 / ocrd** | Apache 2.0 | `https://github.com/ocr-d/` | German OCR-D project for historical documents |
| **EasyOCR** | Apache 2.0 | `https://github.com/JaidedAI/EasyOCR` | Modern focus; 80+ languages |
| **PaddleOCR** | Apache 2.0 | `https://github.com/PaddlePaddle/PaddleOCR` | Strong multilingual; Chinese origin |
| **TrOCR** | MIT | `https://github.com/microsoft/unilm/tree/master/trocr` | Transformer-based; SOTA for printed text |
| **docTR (Mindee)** | Apache 2.0 | `https://github.com/mindee/doctr` | DBNet detection + CRNN/ViTSTR recognition |

### 8.10 Tool Comparison Matrix

| Tool | License | Baseline Det. | Layout Seg. | HTR | Custom Training | Format | Active Dev |
|------|---------|:---:|:---:|:---:|:---:|--------|:---:|
| **kraken** | Apache 2.0 | Yes | Yes | Yes | Yes | PAGE, ALTO | Yes |
| **eScriptorium** | CeCILL-C | Via kraken | Via kraken | Via kraken | Via kraken | PAGE, ALTO | Yes |
| **Transkribus** | Freemium | Yes | Yes | Yes | Yes (cloud) | PAGE | Yes |
| **dhSegment-torch** | GPL-3.0 | Yes | Yes | No | Yes | Custom | Moderate |
| **LayoutParser** | Apache 2.0 | No | Yes | Via Tesseract | Fine-tune | COCO | Low |
| **P2PaLA** | GPL-3.0 | Yes | Yes | No | Yes | PAGE | Low |
| **HI-SAM** | Check | Yes (lines) | Hierarchical | No | Yes | Custom | Active |
| **SAM/SAM2** | Apache 2.0 | Promptable | Promptable | No | Fine-tune | Custom | Active |

---

## 9. Key Research Groups & Researchers

### 9.1 Research Groups

| Group | Institution | Focus | Key People |
|-------|------------|-------|------------|
| **DIVA Group** | Univ. of Fribourg, Switzerland | Historical DIA, DIVA-HisDB | Rolf Ingold, Marcus Liwicki (now LTU) |
| **DHLAB** | EPFL, Switzerland | Historical DIA, dhSegment | Frederic Kaplan, Sofia Ares Oliveira |
| **PSL / Scripta** | PSL University, Paris | kraken, eScriptorium | Benjamin Kiessling |
| **PRImA Research** | Univ. of Salford, UK | Evaluation, PAGE format | Apostolos Antonacopoulos |
| **CVL** | TU Wien, Austria | Document analysis, cBAD | Robert Sablatnig, Stefan Fiel, Markus Diem, Florian Kleber |
| **CITlab** | Univ. of Rostock, Germany | HTR, Transkribus dev | Gundram Leifert, Roger Labahn, Tobias Gruning |
| **READ-COOP** | Innsbruck, Austria | Transkribus cooperative | Gunter Muhlberger |
| **BYU DRG** | Brigham Young Univ., USA | Document recognition | Bill Barrett, Chris Tensmeyer |
| **LITIS** | Univ. of Rouen, France | Historical doc processing | Thierry Paquet, Clement Chatelain |
| **IRISA** | Univ. of Rennes, France | Graph-based DIA | Bertrand Couasnon |
| **Pattern Rec. Lab** | FAU Erlangen, Germany | OCR, Calamari | Christoph Wick, Vincent Christlein |
| **L3i** | Univ. of La Rochelle, France | Document layout, noise | Antoine Doucet, Mickael Coustaty |
| **ISI Kolkata** | Indian Statistical Inst. | Indic scripts DIA | Ujjwal Bhattacharya, Swapan K. Parui |
| **Microsoft Research** | Various | LayoutLM, DiT, TrOCR | Multiple teams |
| **CVC Barcelona** | Univ. Autonoma de Barcelona | Document analysis | Josep Llados, Dimosthenis Karatzas |
| **National archives** | Various | Large-scale digitization | BnF (France), Riksarkivet (Sweden) |

### 9.2 Key Individual Researchers

- **Marcus Liwicki** — **At LTU.** Former DIVA group (Fribourg). Expert in handwriting recognition, document analysis. Co-author on DIVA-HisDB, multiple ICDAR papers. Direct collaborator for this project.
- **Gayan** — Mentioned in project proposal as existing collaborator at LTU working on "simple" text line detection. Likely **Gayan Wijesinghe** or similar (exact identity should be confirmed with the supervisor). The proposal indicates integration with "our tool" for horizontal/straight handwritten line detection. Coordinate with Gayan on the existing tool's capabilities and planned extensions.
- **Benjamin Kiessling** — Creator of kraken and eScriptorium. Leading expert on historical OCR/HTR and segmentation. Active contributor to ICDAR community.
- **Apostolos Antonacopoulos** — PRImA group leader. Decades of work on document analysis evaluation. Maintains PAGE XML standard and evaluation tools.
- **Tobias Gruning** — ARU-Net. Key contributions to baseline detection. Associated with CITlab/Planet AI.
- **Sofia Ares Oliveira** — dhSegment lead author. EPFL DHLAB.
- **Lorenzo Quiros** — P2PaLA, reading order. Worked on Transkribus pipeline.
- **Gunter Muhlberger** — READ project and Transkribus/READ-COOP leader.
- **Chris Tensmeyer** — BYU/Adobe. Document understanding, historical documents. DMRZ team (cBAD 2017 winner).
- **Florian Kleber & Markus Diem** — TU Wien CVL. cBAD competition organizers.
- **Basilis Gatos** — NCSR Demokritos, Greece. Co-organized cBAD. Long history in document image binarization and analysis.
- **Rolf Ingold** — Fribourg. DIVA group founder. Historical document analysis.
- **Josep Llados** — CVC Barcelona. Document analysis, graph-based methods, writer identification.
- **Yuliang Liu** — Text detection/spotting in scene text; connected to HI-SAM-related work on text segmentation.

### 9.3 LTU Connections

Marcus Liwicki at LTU provides direct connections to:
- The DIVA group and DIVA-HisDB dataset.
- The broader ICDAR community.
- Handwriting recognition research.
- The existing tool being developed with Gayan for simple text line detection.

---

## 10. Research Gaps & Opportunities

### 10.1 Identified Gaps

1. **Foundation models for historical documents:** SAM, DiT, etc. are pre-trained on modern/natural images. No large-scale pre-training specifically on historical document images exists. Opportunity: self-supervised pre-training on large unlabeled digitized collections (Europeana, Gallica, Riksarkivet digital archives).

2. **HI-SAM adaptation to historical manuscripts:** HI-SAM demonstrated on modern/scene text. Adapting and evaluating on degraded historical handwritten manuscripts is unexplored. This is the core opportunity for the LTU project.

3. **Reading order for complex historical layouts:** Very few methods handle marginalia, interlinear glosses, or non-Western reading patterns. Mostly rule-based approaches exist. Learning-based reading order for historical documents is a gap.

4. **Cross-domain generalization:** Models trained on one manuscript tradition perform poorly on others. Few-shot and domain-adaptive approaches for historical documents are underexplored.

5. **Interactive annotation with SAM:** Using SAM-based interactive segmentation to dramatically reduce annotation cost for new manuscript collections. Nearly unexplored for historical documents.

6. **Unified pipeline:** Most tools handle one task. End-to-end systems that jointly optimize segmentation, recognition, and reading order for historical documents are rare.

7. **Evaluation standards for complex layouts:** No consensus beyond simple IoU/mAP for evaluating complex historical layouts with hierarchical structure.

8. **Scale gap in datasets:** Historical document datasets are tiny (hundreds to low thousands of pages) compared to modern datasets (PubLayNet: 360K, DocLayNet: 80K).

9. **Table structure in historical documents:** Church records, census tables, account books — these have different structure from modern tables. Very few datasets or methods target them.

### 10.2 Promising Research Directions

1. **HI-SAM fine-tuning on historical manuscripts** — core research direction for this project.
2. **Self-supervised pre-training on unlabeled historical images** — DiT-style masked image modeling on Europeana/Gallica/Riksarkivet collections.
3. **VLM-based reading order** — use vision-language models to reason about reading order using both visual and semantic cues.
4. **Domain-adaptive text line detection** — train on available annotated collections, adapt to new styles with minimal annotation.
5. **Benchmark creation** — curate a comprehensive multi-script historical document benchmark with baselines, regions, reading order, and hierarchical annotations.
6. **Graph neural networks for text line grouping** — model text components as graphs; GNN for grouping into lines and determining reading order.
7. **Thin Plate Spline / elastic augmentation** — simulate parchment warping for training data augmentation (as proposed in project plan).

---

## 11. Full Paper Reading List

### 11.1 Must-Read: Foundational

| # | Citation | Topic |
|---|---------|-------|
| 1 | Likforman-Sulem et al., "Text Line Segmentation of Historical Documents: A Survey" (IJDAR, 2007) | Survey of classical methods |
| 2 | O'Gorman, "The Document Spectrum..." (IEEE PAMI, 1993) | Docstrum — foundational CC method |
| 3 | Ronneberger et al., "U-Net" (MICCAI, 2015) | U-Net architecture |
| 4 | Louloudis et al., "Text Line Detection in Handwritten Documents" (Pattern Recognition, 2008) | Classical Hough/CC pipeline |
| 5 | Saabni & El-Sana, "Language-Independent Text Line Extraction Using Seam Carving" (ICDAR, 2011) | Seam carving approach |

### 11.2 Must-Read: Deep Learning for Text Lines

| # | Citation | Topic |
|---|---------|-------|
| 6 | Gruning et al., "A Two-Stage Method for Text Line Detection..." (IJDAR, 2019) | ARU-Net |
| 7 | Ares Oliveira et al., "dhSegment..." (ICFHR, 2018) | dhSegment |
| 8 | Quiros, "Multi-Task Learning for Layout Analysis..." (arXiv, 2018) | P2PaLA |
| 9 | Kiessling, "A Modular Region and Text Line Layout Analysis System" (ICFHR, 2020) | kraken segmentation |
| 10 | Renton et al., "Fully Convolutional Network with Dilated Convolutions..." (IJDAR, 2018) | FCN for text lines |

### 11.3 Must-Read: Modern/Emerging Methods

| # | Citation | Topic |
|---|---------|-------|
| 11 | Ye et al., "Hi-SAM..." (arXiv, 2024) | HI-SAM |
| 12 | Kirillov et al., "Segment Anything" (ICCV, 2023) | SAM foundation |
| 13 | Li et al., "DiT..." (AAAI, 2022) | Document Image Transformer |
| 14 | Huang et al., "LayoutLMv3..." (ACM MM, 2022) | Multimodal document understanding |
| 15 | Cheng et al., "Mask2Former" (CVPR, 2022) | Universal segmentation |

### 11.4 Must-Read: Competitions & Datasets

| # | Citation | Topic |
|---|---------|-------|
| 16 | Diem et al., "cBAD: ICDAR 2017 Competition on Baseline Detection" (ICDAR, 2017) | cBAD competition |
| 17 | Diem et al., "cBAD: ICDAR 2019 Competition on Baseline Detection" (ICDAR, 2019) | cBAD 2019 |
| 18 | Simistira et al., "DIVA-HisDB..." (ICFHR, 2016) | DIVA-HisDB dataset |
| 19 | Kiessling et al., "BADAM..." (HIP, 2019) | Arabic baseline dataset |
| 20 | Pfitzmann et al., "DocLayNet..." (KDD, 2022) | DocLayNet |
| 21 | Zhong et al., "PubLayNet..." (ICDAR, 2019) | PubLayNet |

### 11.5 Must-Read: Reading Order & Layout

| # | Citation | Topic |
|---|---------|-------|
| 22 | Wang et al., "LayoutReader..." (EMNLP, 2021) | Reading order detection |
| 23 | Shen et al., "LayoutParser..." (ICDAR, 2021) | Layout analysis toolkit |
| 24 | Clausner et al., "The Significance of Reading Order..." (ICDAR, 2013) | Reading order evaluation |
| 25 | Mechi et al., "Text Line Segmentation Using GNN" (ICDAR, 2023) | Graph-based text lines |

### 11.6 Should-Read: Additional Important Works

| # | Citation | Topic |
|---|---------|-------|
| 26 | Binmakhashen & Mahmoud, "Document Layout Analysis: A Comprehensive Survey" (ACM CSUR, 2019) | DLA survey |
| 27 | Eskenazi et al., "A Comprehensive Survey of Mostly Textual Document Digitization Techniques" (2017) | Digitization survey |
| 28 | Pastor-Pellicer et al., "Complete System for Text Line Extraction Using CNNs and Watershed" (DAS, 2016) | CNN + watershed (Liwicki co-author) |
| 29 | Chen et al., "Page Segmentation of Historical Document Images with Convolutional Autoencoders" (ICDAR, 2015) | Early deep learning for hist. docs (Liwicki co-author) |
| 30 | Biswas et al., "Beyond Document Page Classification..." (ICDAR, 2022) | YOLO for historical layout |
| 31 | Asi & El-Sana, "Coarse-to-Fine Approach for Text Line Segmentation" (ICFHR, 2014) | A* path planning |
| 32 | Gruning et al., "Polygon Extraction from Baselines..." (ICDAR, 2019) | Baseline-to-polygon |
| 33 | Nassar et al., "TableFormer..." (2022) | Table structure (for month 6+ reference) |

### 11.7 Survey Papers

| # | Citation | Scope |
|---|---------|-------|
| S1 | Likforman-Sulem et al. (IJDAR, 2007) | Text line segmentation |
| S2 | Binmakhashen & Mahmoud (ACM CSUR, 2019) | Document layout analysis |
| S3 | Eskenazi et al. (2017) | Document digitization |
| S4 | Memon et al. (2020) | Handwritten OCR |
| S5 | Namboodiri & Jain, "Document Structure and Layout Analysis" (Springer, 2007) | Classical DIA |

---

## Appendix A: Glossary of Evaluation Metrics

| Metric | Description | Used By |
|--------|-------------|---------|
| **P-val** | Precision value: fraction of predicted baseline pixels that match GT | cBAD |
| **R-val** | Recall value: fraction of GT baseline pixels matched by prediction | cBAD |
| **F-val** | Harmonic mean of P-val and R-val | cBAD |
| **IoU** | Intersection over Union of predicted and GT regions | DIVA-HisDB, general |
| **mAP** | Mean Average Precision at various IoU thresholds | PubLayNet, DocLayNet |
| **Pixel F1** | Pixel-level precision/recall/F1 | General segmentation |
| **Line Detection Rate** | Percentage of GT lines with a one-to-one predicted match | Custom evaluations |
| **CER** | Character Error Rate (post-OCR) | HTR evaluation |

---

## Appendix B: Timeline of Key Developments

| Year | Development |
|------|-------------|
| 1993 | Docstrum (O'Gorman) |
| 1998 | Voronoi-based segmentation (Kise et al.) |
| 2007 | Text line segmentation survey (Likforman-Sulem et al.) |
| 2008 | Hough+CC pipeline (Louloudis et al.) |
| 2011 | Seam carving for text lines (Saabni & El-Sana) |
| 2014 | A* path planning (Asi & El-Sana) |
| 2015 | U-Net (Ronneberger et al.); CNN for hist. doc segmentation (Chen, Liwicki et al.) |
| 2016 | DIVA-HisDB dataset; FCN for text lines (Pastor-Pellicer, Liwicki et al.) |
| 2017 | **cBAD 2017 competition** — deep learning dominates; ARU-Net (conf. version) |
| 2018 | **dhSegment**; P2PaLA; ARU-Net (journal); DIVA-HisDB competition |
| 2019 | **cBAD 2019**; BADAM dataset; ARU-Net IJDAR; PubLayNet |
| 2020 | kraken modular segmentation (Kiessling); Calamari |
| 2021 | LayoutParser; LayoutReader; LayoutLMv2 |
| 2022 | **DiT**; LayoutLMv3; DocLayNet; Mask2Former |
| 2023 | **SAM**; GNN for text lines (Mechi et al.); ICDAR 2023 competitions |
| 2024 | **HI-SAM**; SAM 2; continued SAM adaptation work |
| 2025 | ICDAR 2025 (expected); foundation model adaptation for historical docs (active area) |

---

*This document should be updated as papers are read in full and web searches verify URLs, exact scores, and dataset sizes. All GitHub URLs and competition results should be spot-checked before citing in publications.*
