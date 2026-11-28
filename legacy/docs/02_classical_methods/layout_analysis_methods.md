# Classical (Pre-Deep Learning) Methods for Document Layout Analysis (2000--2015)

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

## Table of Contents

1. [Introduction](#1-introduction)
2. [Key Surveys](#2-key-surveys)
3. [Top-Down Methods](#3-top-down-methods)
   - 3.1 [XY-Cut (Recursive X-Y Cut)](#31-xy-cut-recursive-x-y-cut)
   - 3.2 [Whitespace Rectangle Analysis](#32-whitespace-rectangle-analysis)
   - 3.3 [T-Recs: Table Recognition System](#33-t-recs-table-recognition-system)
4. [Bottom-Up Methods](#4-bottom-up-methods)
   - 4.1 [Docstrum (Document Spectrum)](#41-docstrum-document-spectrum)
   - 4.2 [Voronoi Diagram-Based Segmentation](#42-voronoi-diagram-based-segmentation)
   - 4.3 [RLSA (Run-Length Smoothing Algorithm)](#43-rlsa-run-length-smoothing-algorithm)
   - 4.4 [Connected Component Grouping](#44-connected-component-grouping)
5. [Hybrid Methods](#5-hybrid-methods)
   - 5.1 [Tab-Stop Detection (Tesseract)](#51-tab-stop-detection-tesseract)
6. [Other Analytical Approaches](#6-other-analytical-approaches)
   - 6.1 [Texture-Based Methods](#61-texture-based-methods)
   - 6.2 [Graph-Based Methods](#62-graph-based-methods)
   - 6.3 [Early Machine Learning Approaches](#63-early-machine-learning-approaches)
7. [Specific Layout Analysis Tasks](#7-specific-layout-analysis-tasks)
   - 7.1 [Page Border Detection](#71-page-border-detection)
   - 7.2 [Column Detection](#72-column-detection)
   - 7.3 [Table Detection](#73-table-detection)
   - 7.4 [Reading Order Determination](#74-reading-order-determination)
   - 7.5 [Text/Non-Text Separation](#75-textnon-text-separation)
8. [Standards and Evaluation](#8-standards-and-evaluation)
   - 8.1 [PAGE Format](#81-page-format)
   - 8.2 [PRImA Evaluation Framework](#82-prima-evaluation-framework)
9. [Comparative Summary](#9-comparative-summary)
10. [References](#10-references)

---

## 1. Introduction

Document layout analysis (DLA) is the process of identifying and categorising the regions of interest in a scanned document image. It is a critical preprocessing step in document digitisation pipelines, enabling optical character recognition (OCR) systems to process text in the correct reading order and to distinguish text from non-text elements such as figures, tables, and decorative borders. Before the advent of deep learning methods (roughly post-2015), the field relied on a rich tradition of geometric, statistical, and rule-based algorithms developed over three decades.

This survey covers the principal classical methods for document layout analysis, focusing on the period from the early foundational works (1980s--1990s) through the mature pre-deep-learning era (2000--2015). Methods are organised by their analytical strategy: top-down (page-level decomposition), bottom-up (component-level aggregation), hybrid, and specialised task-specific approaches. For each method, we provide the key references, a description of the algorithm, and a discussion of strengths and limitations.

---

## 2. Key Surveys

Several comprehensive surveys have shaped the understanding of classical document layout analysis. Researchers entering this field should consult these works for broader context.

### Mao, Rosenfeld, and Kanungo (2003)

**Paper:** S. Mao, A. Rosenfeld, and T. Kanungo, "Document structure analysis algorithms: a literature survey," *Proc. SPIE 5010, Document Recognition and Retrieval X*, 2003.

This survey provides a detailed taxonomy of document structure analysis algorithms, covering both physical layout representations (geometric decomposition of the page into regions) and logical structure representations (mapping physical regions to semantic roles such as title, author, abstract). The survey categorises algorithms into top-down, bottom-up, and hybrid approaches, and discusses performance evaluation methodologies. It remains one of the most cited references for understanding the landscape of classical layout analysis.

### Namboodiri and Jain (2007)

**Paper:** A. Namboodiri and A. K. Jain, "Document Structure and Layout Analysis," in *Digital Document Processing*, Springer, 2007, pp. 29--48.

This chapter provides a practical treatment of document structure and layout analysis, covering the full processing chain from binarisation and skew correction through physical and logical layout analysis. The authors discuss both bottom-up methods (connected component analysis, Docstrum, Voronoi) and top-down methods (projection profiles, XY-cut), as well as hybrid strategies. The work is notable for its clear exposition of the relationship between physical layout analysis (geometric segmentation) and logical structure analysis (semantic labelling).

### Shafait, Keysers, and Breuel (2008)

**Paper:** F. Shafait, D. Keysers, and T. M. Breuel, "Performance Evaluation and Benchmarking of Six-Page Segmentation Algorithms," *IEEE Trans. Pattern Analysis and Machine Intelligence (TPAMI)*, vol. 30, no. 6, pp. 941--954, 2008.

This landmark benchmarking study provides a quantitative comparison of six page segmentation algorithms: XY-cut, smearing (RLSA), whitespace analysis, constrained text-line finding, Docstrum, and Voronoi-diagram-based segmentation. The evaluation was conducted on the UW-III dataset. Key findings include: (1) no single algorithm outperforms all others across all document types; (2) the three best-performing algorithms were constrained text-line finding, Docstrum, and Voronoi; (3) existing scalar evaluation scores were insufficient for diagnosing specific segmentation errors, leading the authors to propose a vectorial score that distinguishes over-segmentation, under-segmentation, and mis-segmentation.

---

## 3. Top-Down Methods

Top-down methods begin with the entire page image and recursively decompose it into smaller regions. They are typically fast and conceptually simple, but assume relatively regular (Manhattan) layouts.

### 3.1 XY-Cut (Recursive X-Y Cut)

**Key Paper:** J. Ha, R. M. Haralick, and I. T. Phillips, "Recursive X-Y Cut using Bounding Boxes of Connected Components," *Proc. Third International Conference on Document Analysis and Recognition (ICDAR)*, pp. 952--955, 1995.

#### How It Works

The Recursive X-Y Cut algorithm is a top-down page decomposition technique that splits a document image into rectangular blocks through alternating horizontal and vertical projections. The algorithm computes projection profiles --- histograms of black pixel counts along horizontal or vertical axes --- and identifies significant valleys (gaps) in these profiles. The deepest valley determines where to split the page, and the process is applied recursively to each resulting sub-region until no further significant splits can be found.

The key innovation of Ha, Haralick, and Phillips (1995) was to operate on bounding boxes of connected components rather than raw pixel projections. This modification substantially reduces computational cost and noise sensitivity. The algorithm first extracts connected components and their bounding boxes, then projects these bounding boxes horizontally and vertically. Gaps in the projected bounding boxes correspond to whitespace separators between columns, paragraphs, or other structural blocks. The recursive splitting produces a binary tree (the X-Y tree) whose leaves correspond to homogeneous document blocks.

#### Strengths

- Computationally efficient; linear in the number of connected components.
- Intuitive and easy to implement.
- Works well for documents with regular, Manhattan (rectangular grid) layouts such as books, technical papers, and forms.
- The X-Y tree output provides a natural hierarchical document structure.
- Produces a reading order implicitly through the tree traversal.

#### Weaknesses

- Assumes rectangular (Manhattan) layout; fails on documents with non-rectangular columns, L-shaped regions, or overlapping elements.
- Sensitive to skew; documents must be deskewed prior to analysis.
- Cannot handle documents where regions do not align to a global grid (e.g., magazine layouts with images spanning multiple columns).
- The choice of threshold for "significant" gaps is a critical parameter that must be tuned.

#### Performance

In the Shafait et al. (2008) benchmarking study on the UW-III dataset, XY-cut performed well on simple single-column and regular multi-column documents but showed degraded performance on complex layouts with figures and mixed content. It was ranked among the lower-performing algorithms compared to Docstrum and Voronoi approaches.

---

### 3.2 Whitespace Rectangle Analysis

**Key Papers:**
- T. M. Breuel, "Two Geometric Algorithms for Layout Analysis," *Proc. International Workshop on Document Analysis Systems (DAS)*, 2002, pp. 188--199.
- T. M. Breuel, "An Algorithm for Finding Maximal Whitespace Rectangles at Arbitrary Orientations for Document Layout Analysis," *Proc. Seventh International Conference on Document Analysis and Recognition (ICDAR)*, 2003, pp. 66--70.
- T. M. Breuel, "High Performance Document Layout Analysis," *Proc. Symposium on Document Image Understanding Technology (SDIUT)*, 2003.

#### How It Works

Breuel's whitespace analysis approach represents document layout through the identification of maximal empty (white) rectangles on the page. The core insight is that the major structural features of a document --- column gutters, paragraph separations, margins --- correspond to large contiguous regions of whitespace. By finding the globally maximal whitespace rectangles, the algorithm identifies the separators that partition the page into content blocks.

The algorithm takes as input a set of foreground shapes (e.g., character or word bounding boxes) and outputs the N largest non-overlapping maximal whitespace rectangles whose parameters (location, width, height, and optionally orientation) fall within specified ranges. The 2002 paper ("Two Geometric Algorithms") introduced two geometric methods: (1) finding a cover of the background whitespace in terms of maximal empty rectangles, and (2) finding constrained maximum-likelihood matches of geometric text-line models. Both algorithms are designed to return globally optimal solutions without heuristics. The 2003 extension generalised the approach to handle whitespace rectangles at arbitrary orientations, enabling analysis of skewed documents.

The identified whitespace rectangles serve as separators; the regions between them correspond to text blocks, figures, or other content areas. These separators can be used to construct a hierarchical page decomposition similar to the XY-cut tree, but with greater flexibility because the separators need not span the full width or height of the page.

#### Strengths

- Returns globally optimal solutions; no local-search heuristics.
- Handles non-Manhattan layouts better than pure XY-cut, since whitespace rectangles need not span entire rows or columns.
- The arbitrary-orientation extension enables processing of skewed documents without prior deskewing.
- Conceptually elegant geometric formulation.
- Considerably simpler to implement than many prior whitespace analysis methods.

#### Weaknesses

- Computational cost is higher than XY-cut, particularly for the arbitrary-orientation variant.
- Performance depends on the quality of foreground bounding box extraction.
- May produce spurious separators in documents with irregular whitespace (e.g., ragged-right text, widely spaced words).
- Still fundamentally limited by the assumption that layout structure can be described by rectangular separators.

#### Performance

In the Shafait et al. (2008) benchmarking study, the whitespace-based method (specifically, the constrained text-line finding variant) was among the top three performers on the UW-III dataset, demonstrating strong performance on both simple and moderately complex layouts.

---

### 3.3 T-Recs: Table Recognition System

**Key Papers:**
- T. G. Kieninger, "Table Structure Recognition Based on Robust Block Segmentation," *Proc. SPIE 3305, Document Recognition V*, 1998, pp. 22--32.
- T. G. Kieninger and A. Dengel, "The T-Recs Table Recognition and Analysis System," *Proc. Third IAPR Workshop on Document Analysis Systems (DAS)*, LNCS 1655, pp. 255--269, 1998.
- T. G. Kieninger and B. Strieder, "T-Recs Table Recognition and Validation Approach," *AAAI Fall Symposium on Using Layout for the Generation, Understanding, and Retrieval of Documents*, 1999.

#### How It Works

T-Recs (Table Recognition System) takes a bottom-up approach to table structure recognition, in contrast to conventional top-down methods that rely on detecting separators such as ruling lines or significant whitespace. The system begins with word-level bounding boxes (typically obtained from an OCR engine) and performs bottom-up clustering based on the spatial relationships among these word segments.

The core mechanism uses vertical overlap analysis: word segments that share vertical extent are grouped into columns, and horizontal proximity is used to identify rows. The algorithm constructs a tile structure from these groupings, which represents the tabular grid. The tile structure is then analysed to detect row-spanning and column-spanning cells, as well as sparse tables (tables with many empty cells). The system is designed to be domain-independent, language-independent, and capable of operating on documents with or without ruling lines.

#### Strengths

- Domain and language independent; requires no prior knowledge of table format.
- Works on documents with or without ruling lines.
- Can detect row-spanning and column-spanning cells.
- Operates on OCR word bounding boxes, making it applicable to low-quality scans.
- Handles sparse tables with many empty cells.

#### Weaknesses

- Designed primarily for table recognition rather than full-page layout analysis.
- Performance depends heavily on the accuracy of the input word bounding boxes.
- Struggles with tables that have complex nested structures or irregular spacing.
- Limited to documents where tabular structure is defined by spatial alignment rather than semantic content.

---

## 4. Bottom-Up Methods

Bottom-up methods start from the smallest identifiable elements (pixels, connected components, characters, or words) and progressively group them into larger structures (text lines, blocks, columns). They tend to be more robust to layout variations but are computationally more demanding.

### 4.1 Docstrum (Document Spectrum)

**Key Paper:** L. O'Gorman, "The Document Spectrum for Page Layout Analysis," *IEEE Trans. Pattern Analysis and Machine Intelligence (TPAMI)*, vol. 15, no. 11, pp. 1162--1173, 1993.

#### How It Works

The Docstrum method analyses the spatial distribution of connected components (CCs) on a document page using k-nearest-neighbour (k-NN) relationships. The algorithm proceeds in several stages:

1. **Connected component extraction:** The binary document image is decomposed into connected components, and the centroid of each component is computed.
2. **k-Nearest neighbour computation:** For each connected component, the k nearest neighbours (typically k = 5) are identified based on Euclidean distance between centroids.
3. **Document spectrum construction:** For each nearest-neighbour pair, a vector is computed from one centroid to the other. The collection of all such vectors, plotted in angle-distance space, forms the "document spectrum" --- a 2D histogram that reveals the dominant within-line spacing (the primary peak) and between-line spacing (the secondary peak at approximately 90 degrees offset).
4. **Skew estimation:** The angle of the dominant within-line peak in the document spectrum provides a robust estimate of the document skew.
5. **Text-line formation:** Components are grouped into text lines using transitive closure on nearest-neighbour pairs whose angle and distance are consistent with the estimated within-line spacing.
6. **Block formation:** Text lines are merged into blocks based on the estimated between-line spacing, using proximity and parallelism criteria.

O'Gorman recommends k = 5 because the two or three nearest neighbours of a character are typically adjacent characters on the same line, while the fourth or fifth nearest neighbour is usually on an adjacent line. This ensures that both within-line and between-line relationships are captured.

#### Strengths

- Robust to skew; in fact, skew estimation is a natural by-product of the algorithm.
- Handles multiple text orientations within the same page, since the document spectrum captures local orientation statistics.
- No assumptions about Manhattan layout; works on non-rectangular block arrangements.
- Independent of specific text spacing; adapts to different fonts and point sizes.
- Well-studied and widely implemented.

#### Weaknesses

- Computational cost of k-NN search is O(n^2) for n connected components, though spatial indexing structures can reduce this.
- Sensitive to noise; spurious connected components (e.g., speckles, border noise) can distort the document spectrum.
- Difficulty with very short text lines or isolated characters, which lack sufficient neighbours for reliable grouping.
- Does not directly produce a hierarchical page structure.
- Performance degrades when text and non-text elements (figures, decorations) are intermixed without prior text/non-text separation.

#### Performance

Docstrum was among the top three performers in the Shafait et al. (2008) benchmarking of six algorithms on the UW-III dataset. It showed particular strength on multi-column documents and documents with moderate skew, though it struggled with pages containing large non-text regions.

---

### 4.2 Voronoi Diagram-Based Segmentation

**Key Papers:**
- K. Kise, A. Sato, and M. Iwata, "Segmentation of Page Images Using the Area Voronoi Diagram," *Computer Vision and Image Understanding (CVIU)*, vol. 70, no. 3, pp. 370--382, 1998.
- K. Kise, A. Sato, and M. Iwata, "Document Image Segmentation as Selection of Voronoi Edges," *Proc. IAPR Workshop on Document Analysis Systems (DAS)*, 2000.

#### How It Works

The Voronoi-based method constructs an area Voronoi diagram from the connected components of the document image. Unlike the standard (point) Voronoi diagram, the area Voronoi diagram uses the shapes of connected components as generators, so each Voronoi cell surrounds the full extent of a character or word rather than just its centroid. The Voronoi edges represent the loci of points equidistant from neighbouring connected components, and they form natural candidates for the boundaries between document regions.

The algorithm proceeds as follows:

1. **Connected component extraction:** Extract CCs and compute their bounding polygons.
2. **Area Voronoi diagram construction:** Compute the Voronoi diagram using CC boundaries as generators. Each Voronoi edge represents a boundary candidate between adjacent components.
3. **Edge classification:** Voronoi edges are classified as inter-character, inter-line, or inter-block boundaries based on the distances between the adjacent components. The classification uses statistical analysis of the distance distribution to estimate inter-character and inter-line gaps without requiring domain-specific parameters.
4. **Region formation:** By removing inter-character and inter-line Voronoi edges (retaining only inter-block edges), the connected components are grouped into text blocks.

A key advantage is that the method requires no domain-specific parameters for gap estimation. The inter-character, inter-line, and inter-block distances are estimated directly from the Voronoi edge length distribution, making the method adaptive to different fonts, languages, and spacing conventions.

#### Strengths

- No assumption of Manhattan layout; handles non-rectangular, skewed, and multi-oriented text.
- Parameter-free gap estimation from Voronoi edge statistics.
- Naturally handles documents with varying text sizes and spacings.
- Effective for both Manhattan and non-Manhattan layouts.
- One of the top performers in benchmark evaluations.

#### Weaknesses

- Computational cost of constructing the area Voronoi diagram is higher than simpler CC-based methods.
- Sensitive to noise and broken characters, which can create spurious Voronoi cells.
- Does not inherently distinguish text from non-text regions.
- The boundary between "inter-line" and "inter-block" edges can be ambiguous in documents with irregular line spacing.

#### Performance

In the Shafait et al. (2008) evaluation, the Voronoi-based method was among the top three algorithms. Kise et al. (1998) reported successful segmentation on 128 images with non-Manhattan layouts and skew angles of 0 to 45 degrees, as well as 98 images with Manhattan layout, demonstrating effectiveness for body text extraction comparable to other CC-based methods.

---

### 4.3 RLSA (Run-Length Smoothing Algorithm)

**Key Paper:** K. Y. Wong, R. G. Casey, and F. M. Wahl, "Document Analysis System," *IBM Journal of Research and Development*, vol. 26, no. 6, pp. 647--657, 1982.

#### How It Works

The Run-Length Smoothing Algorithm (RLSA) is one of the earliest and simplest methods for document block segmentation. It operates on a binary document image and transforms it by "smoothing" runs of white pixels that are shorter than a threshold value C.

The algorithm proceeds as follows:

1. **Horizontal smoothing:** Apply RLSA row by row. For each row, scan the binary sequence (0 = white, 1 = black). If a run of consecutive 0s has length less than or equal to a horizontal threshold C_h, replace those 0s with 1s. This connects horizontally adjacent characters into word and line segments.
2. **Vertical smoothing:** Apply RLSA column by column with a separate vertical threshold C_v. This connects vertically adjacent text lines.
3. **AND combination:** Compute the logical AND of the horizontally smoothed and vertically smoothed images. This produces rectangular regions corresponding to text blocks, because only pixels that are connected in both directions are retained.
4. **Connected component labelling:** Extract connected components from the combined image. Each connected component corresponds to a document block.

The threshold values C_h and C_v control the granularity of the segmentation. Larger values produce larger blocks (merging more elements), while smaller values produce finer segmentation. Typically, C_h is set larger than C_v because horizontal spacing between characters within a word or line is smaller than vertical spacing between lines. Typical values are C_h = 300 and C_v = 500 for 300 dpi scans, though these must be adjusted based on resolution and document characteristics.

#### Strengths

- Extremely simple to implement and computationally efficient (linear time).
- Effective for clean, well-structured documents with clear spacing hierarchies.
- Produces rectangular block segmentations suitable for downstream OCR processing.
- Can be adapted for different granularity levels by adjusting thresholds.

#### Weaknesses

- Requires manual tuning of threshold values C_h and C_v for different document types.
- Assumes Manhattan layout; cannot handle skewed or non-rectangular regions.
- Sensitive to noise; small noise elements can be merged into adjacent blocks.
- Poor performance on documents with varying spacing (e.g., mixed font sizes, tables with irregular cell sizes).
- The AND combination step constrains output to rectangular blocks, limiting applicability to complex layouts.

#### Performance

RLSA (referred to as "smearing" in some literature) was included in the Shafait et al. (2008) evaluation, where it performed well on simple single-column and regular multi-column documents but showed lower accuracy on complex layouts compared to Docstrum and Voronoi-based methods.

---

### 4.4 Connected Component Grouping

**Key Papers:**
- Various works building on CC analysis, including methods by Fletcher and Kasturi (1988), Pavlidis and Zhou (1992), and the general CC-based framework described in the surveys by Mao et al. (2003) and Namboodiri and Jain (2007).

#### How It Works

Connected component (CC) grouping is not a single algorithm but a family of bottom-up approaches that share a common strategy: extract connected components from the binary document image, compute features for each component (area, aspect ratio, centroid position, bounding box), and then group components into higher-level structures using spatial proximity, geometric compatibility, or learned rules.

The general pipeline involves:

1. **CC extraction:** Binarise the document image and extract connected components.
2. **Feature computation:** For each CC, compute geometric features: bounding box coordinates, area, width, height, aspect ratio, centroid, and density (ratio of black pixels to bounding box area).
3. **Filtering:** Remove noise components (very small CCs) and non-text components (very large CCs, CCs with unusual aspect ratios).
4. **Nearest-neighbour analysis:** Build a proximity graph (k-NN graph, Delaunay triangulation, or region adjacency graph) connecting neighbouring CCs.
5. **Grouping into text lines:** Cluster CCs into text lines based on horizontal proximity, vertical overlap, and size compatibility. Common criteria include: adjacent CCs must have similar heights, their vertical centres must be approximately aligned, and their horizontal gap must be below a threshold.
6. **Grouping into blocks:** Merge text lines into text blocks based on vertical proximity, alignment, and consistent spacing.

Specific instantiations include:
- **Fletcher and Kasturi (1988):** Use Hough transform on CC centroids to find collinear groups, then merge into text lines and blocks.
- **Pavlidis and Zhou (1992):** Use a split-and-merge approach combining top-down splitting with bottom-up CC merging.
- **Hierarchical clustering:** Agglomerative clustering of CCs using distance metrics that incorporate both spatial proximity and feature similarity.

#### Strengths

- Flexible framework adaptable to many document types.
- Natural handling of mixed content (text, graphics, images) through feature-based filtering.
- Can handle moderate skew through orientation-aware distance metrics.
- Provides fine-grained control over grouping criteria.

#### Weaknesses

- Performance depends heavily on the choice of grouping criteria and thresholds.
- Computationally expensive for documents with many small CCs (e.g., high-resolution scans of dense text).
- Difficulty with touching characters (merged CCs) or broken characters (fragmented CCs).
- No single standard algorithm; many ad hoc variants with limited reproducibility.

---

## 5. Hybrid Methods

Hybrid methods combine bottom-up and top-down strategies to exploit the strengths of both approaches.

### 5.1 Tab-Stop Detection (Tesseract)

**Key Paper:** R. Smith, "Hybrid Page Layout Analysis via Tab-Stop Detection," *Proc. 10th International Conference on Document Analysis and Recognition (ICDAR)*, pp. 241--245, 2009.

#### How It Works

Ray Smith's hybrid algorithm, implemented as the layout analysis module of the Tesseract OCR engine, combines bottom-up and top-down processing through the detection of tab-stops --- the alignment points used when a document was originally formatted.

The algorithm proceeds in two main phases:

1. **Bottom-up phase:** Connected components are extracted and analysed to form an initial hypothesis about data types (text, image, separator lines, etc.). The algorithm identifies tab-stops --- vertical alignment points where text columns begin or end --- by detecting consistent left or right edges across multiple text lines. Tab-stop candidates are validated by checking for vertical consistency across neighbouring lines.

2. **Top-down phase:** The detected tab-stops are used to infer the column layout of the page. Column boundaries are deduced from the positions of left and right tab-stops. This column structure is then applied top-down to partition the page into column regions and impose a reading order on the detected text blocks. Within each column, text lines are ordered from top to bottom, and columns are ordered left to right (or as appropriate for the script direction).

This hybrid approach addresses a fundamental limitation of pure bottom-up methods (difficulty determining global column structure) and pure top-down methods (inability to handle irregular local features). The complete C++ source code is available as part of the open-source Tesseract OCR engine.

#### Strengths

- Combines the robustness of bottom-up CC analysis with the structural coherence of top-down column detection.
- Handles a wide range of document types, from single-column to complex multi-column layouts.
- Produces reading order as a natural output of the column structure.
- Open-source implementation in Tesseract, widely used in practice.
- Does not require Manhattan layout assumptions.

#### Weaknesses

- Tab-stop detection assumes that columns are defined by consistent vertical alignments, which may not hold for all document types (e.g., free-form layouts, artistic documents).
- Performance depends on the quality of the initial CC extraction and data-type classification.
- Limited handling of very complex layouts (e.g., magazine pages with overlapping images and text wrapping).

---

## 6. Other Analytical Approaches

### 6.1 Texture-Based Methods

**Key Papers:**
- A. K. Jain and F. Farrokhnia, "Unsupervised Texture Segmentation Using Gabor Filters," *Pattern Recognition*, vol. 24, no. 12, pp. 1167--1186, 1991.
- A. K. Jain and S. Bhattacharjee, "Text Segmentation Using Gabor Filters for Automatic Document Processing," *Machine Vision and Applications*, vol. 5, no. 3, pp. 169--184, 1992.
- A. K. Jain and Y. Zhong, "Page Segmentation Using Texture Analysis," *Pattern Recognition*, vol. 29, no. 5, pp. 743--770, 1996.

#### How It Works

Texture-based methods treat document regions as textured patterns and use texture analysis techniques to classify regions as text, graphics, halftone images, or background. The fundamental observation is that text regions exhibit a distinctive texture characterised by high-frequency, periodic patterns (the regular spacing of characters and lines), while graphics, photographs, and blank regions have different texture signatures.

The most influential approach uses Gabor filters --- a bank of bandpass filters tuned to different spatial frequencies and orientations. Jain and Farrokhnia (1991) proposed a multichannel filtering approach inspired by the human visual system's multi-channel processing theory. A bank of Gabor filters, selected to uniformly cover the spatial-frequency domain, is applied to the document image. The response energy from each filter is computed locally (typically using Gaussian-weighted local averaging), producing a feature vector at each pixel. These feature vectors are then clustered (using k-means or other unsupervised methods) to segment the image into regions with distinct texture properties.

For document analysis specifically, Jain and Zhong (1996) extended this framework to page segmentation. Text regions produce strong responses at the spatial frequencies corresponding to character spacing and line spacing, while non-text regions have different filter response profiles. After texture feature extraction, supervised or unsupervised classification assigns each pixel or block to a document region type.

Alternative texture features include:
- **Wavelet-based features:** Multi-resolution decomposition captures texture at different scales.
- **Autocorrelation features:** Local autocorrelation functions characterise the periodicity of text.
- **Local Binary Patterns (LBP):** Texture descriptors computed from local pixel intensity comparisons.
- **GLCM (Grey-Level Co-occurrence Matrix):** Statistical texture features based on the spatial distribution of grey-level pairs.

#### Strengths

- Naturally handles the text/non-text separation problem as a texture classification task.
- Can process grey-scale or colour images directly, without requiring binarisation.
- Robust to moderate noise, skew, and font variations.
- Multi-resolution approaches (wavelets) can handle text at different scales.

#### Weaknesses

- Computationally expensive due to multi-filter convolutions.
- Requires a sufficiently large local window for reliable texture feature computation, leading to poor boundary localisation (blurred region boundaries).
- Performance depends on the choice of filter bank parameters (frequencies, orientations, scales).
- Difficulty distinguishing between different types of text regions (e.g., body text vs. captions) that share similar texture properties.
- Less effective on historical documents with degraded or inconsistent print quality.

---

### 6.2 Graph-Based Methods

**Key Papers:**
- Various works using Delaunay triangulation, minimum spanning trees (MST), and graph partitioning for document layout analysis.
- K. Kise, O. Yanagida, and S. Takamatsu, "Page Segmentation Based on Thinning of Background," *Proc. ICDAR*, 2001.
- J. Liang, I. T. Phillips, and R. M. Haralick, "Document Layout Structure Extraction Using Bounding Boxes of Different Entities," *Proc. 3rd IAPR Workshop on Document Analysis Systems*, 1998.

#### How It Works

Graph-based methods represent the spatial relationships among document elements (connected components, words, or text lines) as a graph, then apply graph algorithms to partition the graph into clusters corresponding to document regions.

Common graph representations include:

1. **Delaunay triangulation:** The dual of the Voronoi diagram, connecting CCs whose Voronoi cells share an edge. The Delaunay triangulation captures the neighbourhood structure of CCs and provides a planar graph that can be efficiently partitioned. Edges whose length or other properties exceed a threshold are removed to separate document regions.

2. **Minimum spanning tree (MST):** The MST of the CC centroid point set (which is a subset of the Delaunay triangulation) connects all CCs with minimal total edge weight. By removing the longest edges, the MST is partitioned into sub-trees corresponding to text lines or blocks. The advantage of MST is that it naturally identifies "gaps" in the CC distribution as long edges.

3. **Region adjacency graph (RAG):** CCs are connected if their bounding boxes are adjacent or overlapping. Edge weights encode spatial proximity, size similarity, or alignment quality. Graph partitioning algorithms (spectral clustering, min-cut) are applied to segment the RAG into document regions.

The graph-based framework is flexible and can incorporate diverse features as edge weights: geometric distance, size ratio, alignment angle, and even content-based features (e.g., font similarity).

#### Strengths

- Flexible framework that can incorporate multiple types of spatial relationships.
- The Delaunay triangulation and MST provide principled, well-studied graph structures.
- No assumptions about Manhattan layout.
- Can handle documents with mixed content types and varying spatial arrangements.
- Graph partitioning algorithms have well-understood theoretical properties.

#### Weaknesses

- Computational cost of graph construction and partitioning can be significant for large documents.
- Edge weight thresholds must be tuned for different document types.
- Sensitive to noise (spurious CCs create spurious graph edges).
- The choice of graph construction method (Delaunay vs. k-NN vs. RAG) significantly affects results.

---

### 6.3 Early Machine Learning Approaches

**Key Papers:**
- Y. Wang, I. T. Phillips, and R. M. Haralick, "Document Zone Content Classification and Its Performance Evaluation," *Pattern Recognition*, vol. 39, no. 1, pp. 57--73, 2006.
- S. Kumar, R. Gupta, N. Khanna, S. Chaudhury, and S. D. Joshi, "Text Extraction and Document Image Segmentation Using Matched Wavelets and MRF Model," *IEEE Trans. Image Processing*, vol. 16, no. 8, pp. 2117--2128, 2007.
- N. Nicolaou, "Model-Guided Segmentation and Layout Labelling of Document Images Using a Hierarchical Conditional Random Field," *Proc. ICDAR*, 2009.
- F. Shafait, J. van Beusekom, D. Keysers, and T. M. Breuel, "Document Cleanup Using Page Frame Detection," *International Journal on Document Analysis and Recognition (IJDAR)*, vol. 11, no. 2, pp. 81--96, 2008.

#### How It Works

Before the deep learning era, several machine learning approaches were applied to document layout analysis, typically operating on hand-crafted features extracted from document regions or connected components.

**Support Vector Machines (SVM):** SVMs were used for document zone classification, where each candidate region (identified by a prior segmentation step) is classified into categories such as text, figure, table, or mathematical formula. Features include geometric properties (area, aspect ratio, density), texture features (Gabor responses, wavelet coefficients), and contextual features (position on page, relative size). Wang et al. (2006) presented a comprehensive study of zone content classification using SVM and other classifiers, evaluating the impact of different feature sets.

**Random Forests:** Ensemble methods such as random forests were applied to similar classification tasks, offering advantages in feature selection (automatic identification of the most discriminative features) and robustness to overfitting. They were often used for text/non-text classification of connected components.

**Markov Random Fields (MRF):** MRFs model spatial dependencies between neighbouring pixels or regions, encouraging adjacent regions to share the same label. For document layout analysis, a pixel-level or block-level MRF is defined, where the unary potential encodes the local evidence for each class (e.g., texture features) and the pairwise potential encourages spatial smoothness. Inference is performed using graph cuts, belief propagation, or iterated conditional modes. Kumar et al. (2007) combined matched wavelet features with MRF models for text extraction and document segmentation.

**Conditional Random Fields (CRF):** CRFs extend MRFs by modelling the conditional distribution of labels given the observations, allowing richer feature functions that can depend on global properties of the input. Hierarchical CRFs have been applied to document layout analysis, where different levels of the hierarchy correspond to pixels, text lines, and blocks. The CRF framework naturally handles the structured prediction problem of jointly assigning labels to all regions while respecting spatial constraints.

#### Strengths

- More adaptive than rule-based methods; can learn from annotated training data.
- Feature engineering allows incorporation of domain knowledge.
- Structured prediction models (CRF, MRF) enforce spatial consistency.
- Can achieve higher accuracy than purely geometric methods on diverse document collections.

#### Weaknesses

- Performance limited by the quality of hand-crafted features.
- Requires labelled training data, which is expensive to create for document layout analysis.
- Models are specific to the document types represented in the training data; limited generalisation.
- Inference in MRF/CRF models can be computationally expensive, especially for dense (pixel-level) models.
- Feature engineering is labour-intensive and may not transfer across languages, scripts, or document genres.

---

## 7. Specific Layout Analysis Tasks

### 7.1 Page Border Detection

**Key Papers:**
- F. Shafait, J. van Beusekom, D. Keysers, and T. M. Breuel, "Document Cleanup Using Page Frame Detection," *IJDAR*, vol. 11, no. 2, pp. 81--96, 2008.
- F. Shafait, J. van Beusekom, D. Keysers, and T. M. Breuel, "Page Frame Detection for Marginal Noise Removal from Scanned Documents," *Proc. Scandinavian Conference on Image Analysis (SCIA)*, 2007.
- S. S. Bukhari, F. Shafait, and T. M. Breuel, "Border Noise Removal of Camera-Captured Document Images Using Page Frame Detection," *Proc. International Workshop on Camera-Based Document Analysis and Recognition (CBDAR)*, 2009.

#### How It Works

When a page from a book is scanned or photographed, the resulting image often contains marginal noise: black borders from the scanner cover, text bleeding through from adjacent pages, binding artefacts, and speckles along the page edges. Page border detection (or page frame detection) aims to identify the boundary of the actual page content area, enabling removal of this marginal noise before further layout analysis or OCR.

Common approaches include:

1. **Projection-based methods:** Compute horizontal and vertical projection profiles and identify the page content boundaries as the outermost positions where the projection exceeds a noise threshold. This is effective for clean scans but fails when marginal noise is heavy.

2. **Connected component filtering:** Identify CCs near the page edges whose properties (size, position, density) are inconsistent with the page content. These border CCs are classified as noise and removed.

3. **Geometric line detection:** Use the Hough transform or line segment detection to find straight lines near the page edges, which often correspond to the physical page boundary, scanner frame, or crop marks.

4. **Page frame estimation:** Shafait et al. (2008) proposed a method that estimates the page frame --- the rectangular boundary of the printed content area --- using projection profiles combined with a connected component labelling process. The page frame is estimated by finding the largest axis-aligned rectangle that contains most of the content CCs while excluding marginal noise.

For camera-captured documents, additional challenges include perspective distortion, uneven illumination, and curved page surfaces. Bukhari et al. (2009) addressed these by combining gradient-based line segment detection with morphology-based text-line detection to estimate the page frame in the presence of camera-specific noise.

#### Strengths

- Essential preprocessing step that significantly improves subsequent OCR and layout analysis.
- Projection-based methods are fast and effective for clean scans.
- CC filtering can handle complex marginal noise patterns.

#### Weaknesses

- Threshold-sensitive; the boundary between content and noise is not always clear.
- Fails on documents where the printed area extends to the page edge (full-bleed printing).
- Camera-captured documents present additional challenges (distortion, uneven lighting).

---

### 7.2 Column Detection

**Key Papers:**
- R. Smith, "Hybrid Page Layout Analysis via Tab-Stop Detection," *ICDAR*, 2009.
- T. M. Breuel, "Two Geometric Algorithms for Layout Analysis," *DAS*, 2002.
- Projection profile-based methods described in Mao et al. (2003) and Namboodiri and Jain (2007).

#### How It Works

Column detection identifies the columnar structure of a document page --- single-column, double-column, triple-column, or more complex multi-column layouts. It is a critical step for determining reading order, as text must be read column-by-column rather than line-by-line across the full page width.

Classical approaches include:

1. **Vertical projection profiles:** The simplest method computes the vertical projection profile (column-wise sum of black pixels) and identifies prominent valleys as column separators. This works well for simple multi-column documents with clear gutters but fails when columns are not separated by clear whitespace or when non-text elements span multiple columns.

2. **Whitespace analysis:** Breuel's maximal whitespace rectangle method identifies tall, narrow whitespace rectangles as column gutters. This approach handles irregular column separators better than simple projection profiles.

3. **Tab-stop detection:** Smith (2009) identifies consistent left and right alignment points across text lines to infer column boundaries. This approach is robust to partial separators and handles documents where column gutters are interrupted by figures or headings.

4. **Recursive decomposition:** The XY-cut algorithm naturally detects columns as the first-level vertical splits in the recursive decomposition.

#### Strengths

- Projection-based methods are extremely fast.
- Tab-stop detection handles complex real-world documents.
- Whitespace analysis provides geometrically optimal solutions.

#### Weaknesses

- Simple projection methods fail on documents with irregular column structure.
- Difficulty with documents where columns have different widths or where elements span multiple columns.
- Sensitivity to skew unless deskewing is applied first.

---

### 7.3 Table Detection

**Key Papers:**
- T. G. Kieninger and A. Dengel, "The T-Recs Table Recognition and Analysis System," *DAS*, 1998.
- R. Zanibbi, D. Blostein, and J. R. Cordy, "A Survey of Table Recognition: Models, Observations, Transformations, and Inferences," *International Journal on Document Analysis and Recognition (IJDAR)*, vol. 7, no. 1, pp. 1--16, 2004.
- D. W. Embley, M. Hurst, D. Lopresti, and G. Nagy, "Table-Processing Paradigms: A Research Survey," *International Journal on Document Analysis and Recognition (IJDAR)*, vol. 8, no. 2--3, pp. 66--86, 2006.
- S. A. Khusro, A. Latif, and I. Ullah, "On Methods and Tools of Table Detection, Extraction and Annotation in PDF Documents," *Journal of Information Science*, vol. 41, no. 1, pp. 41--57, 2015.

#### How It Works

Table detection in the pre-deep-learning era relied on a combination of geometric analysis, ruling line detection, and content-based heuristics. The problem is typically decomposed into two sub-tasks: (1) table detection (locating the table region on the page) and (2) table structure recognition (identifying rows, columns, and cells within the detected table).

Common approaches include:

1. **Ruling line detection:** Many tables are delineated by horizontal and vertical lines. The Hough transform or connected component analysis is used to detect these lines. Intersections of detected lines define a grid structure corresponding to the table cells.

2. **Whitespace-based methods:** For tables without ruling lines, column and row structure is inferred from the alignment of whitespace. Vertical whitespace columns separate table columns, and horizontal whitespace bands separate rows.

3. **Word alignment analysis:** T-Recs (Kieninger, 1998) groups word bounding boxes based on vertical and horizontal overlap to reconstruct the table grid structure. Word segments that share vertical extent are clustered into columns.

4. **Hidden Markov Models (HMM):** Some methods model the left-to-right reading of a line as a sequence of states (table cell, separator, non-table content) and use HMMs to classify lines as belonging to a table.

5. **Decision trees and SVM classifiers:** Supervised methods classify candidate regions as table or non-table based on features such as the density of horizontal/vertical line segments, regularity of whitespace patterns, and CC alignment statistics.

#### Strengths

- Ruling line detection is highly effective for formal tables with explicit borders.
- Whitespace analysis works for tables without lines.
- T-Recs provides a domain-independent solution.

#### Weaknesses

- Great diversity of table formats makes a universal solution difficult.
- Tables without ruling lines and with irregular spacing are challenging.
- Distinction between tabular data and multi-column text is often ambiguous.
- Pre-deep-learning methods generally required separate detection and structure recognition stages.

---

### 7.4 Reading Order Determination

**Key Papers:**
- T. M. Breuel, "High Performance Document Layout Analysis," *Proc. SDIUT*, 2003.
- A. Aiello, C. Smeulders, R. C. Veltkamp, and others, work on geometric reading order from the 2000s.
- T. M. Malerba, F. Esposito, and O. Altamura, "Machine Learning for Reading Order Detection in Document Image Understanding," *Proc. International Workshop on Document Analysis Systems (DAS)*, 2006.

#### How It Works

Reading order determination establishes the sequence in which document regions should be read. For simple single-column documents, reading order is trivially top-to-bottom. For multi-column and complex layouts, determining the correct reading order requires understanding the columnar structure and the relationships between text blocks, headings, figures, and captions.

Classical approaches include:

1. **Geometric sorting:** The simplest heuristic sorts text blocks by their position, typically left-to-right and top-to-bottom (TBLR --- Top-Bottom-Left-Right). This works for single-column documents and simple multi-column layouts where columns are clearly separated.

2. **Topological sorting:** Breuel (2003) introduced the use of topological sorting for reading order recovery. Partial ordering constraints are derived from the spatial relationships between text line segments: if two text lines overlap in the x-dimension, the higher one should be read first; if they overlap in the y-dimension, the leftward one should be read first (for left-to-right scripts). These constraints define a directed acyclic graph (DAG), and a topological sort of this DAG produces a valid reading order. This method elegantly handles multi-column layouts without requiring explicit column detection.

3. **XY-cut tree traversal:** The recursive XY-cut decomposition naturally produces a reading order through in-order traversal of the resulting binary tree. The order of horizontal and vertical cuts implicitly encodes the column structure and reading sequence.

4. **Column-based ordering:** After column detection (e.g., via tab-stop detection), text blocks are ordered within each column from top to bottom, and columns are ordered left to right. Cross-column elements (spanning headings, figures) are ordered based on their position relative to the column structure.

#### Strengths

- Topological sorting provides a principled, parameter-free approach.
- XY-cut tree traversal gives a natural reading order for Manhattan layouts.
- Column-based ordering is robust when column detection is reliable.

#### Weaknesses

- Geometric sorting fails on multi-column layouts.
- Topological sorting can produce multiple valid orderings; selecting the "intended" one requires additional heuristics.
- All classical methods struggle with complex layouts where reading order depends on semantic content (e.g., sidebars, pull quotes, footnotes).
- Figures and their captions may be read out of order if their spatial relationship is not explicitly modelled.

---

### 7.5 Text/Non-Text Separation

**Key Papers:**
- K. Y. Wong, R. G. Casey, and F. M. Wahl, "Document Analysis System," *IBM Journal of Research and Development*, vol. 26, no. 6, pp. 647--657, 1982 (RLSA-based separation).
- A. K. Jain and S. Bhattacharjee, "Text Segmentation Using Gabor Filters for Automatic Document Processing," *Machine Vision and Applications*, 1992 (texture-based separation).
- M. Agrawal and D. Doermann, "Voronoi++: A Dynamic Page Segmentation Approach Based on Voronoi and Docstrum Features," *Proc. ICDAR*, 2009.
- Various CC-feature-based classification approaches.

#### How It Works

Text/non-text separation is the task of classifying document regions (or individual connected components) as containing text or non-text content (graphics, photographs, decorative elements, ruling lines, noise). It is a fundamental preprocessing step, as most layout analysis algorithms and OCR systems are designed to operate on text regions only.

Classical approaches fall into several categories:

1. **Connected component feature classification:** Each CC is characterised by geometric features (area, aspect ratio, bounding box fill ratio, stroke width, height regularity) and classified as text or non-text. Text CCs tend to have consistent heights, moderate aspect ratios, and stroke widths consistent with printed or handwritten text. Non-text CCs are typically much larger (figures), much smaller (noise), or have irregular shapes (decorative elements).

2. **Texture-based classification:** As described in Section 6.1, Gabor filter responses, wavelet coefficients, or LBP features are used to classify local image regions as text or non-text based on their texture signatures.

3. **RLSA-based classification:** The original RLSA document analysis system (Wong et al., 1982) classifies blocks as text, graphics, or halftone images based on the black pixel density and regularity of the smoothed blocks.

4. **Run-length and transition features:** Features based on the distribution of black and white run lengths within a region, as well as the frequency of black-white transitions, can distinguish text (short, regular runs) from graphics (long, irregular runs) and halftone images (very short, periodic runs).

5. **Recursive filtering:** Separation of text and non-text using recursive filters that apply multi-layer analysis to homogeneous regions, progressively refining the classification.

#### Strengths

- CC-feature-based methods are fast and effective for clean documents.
- Texture-based methods handle grey-scale documents without binarisation.
- Multiple complementary approaches can be combined for higher accuracy.

#### Weaknesses

- Difficulty with touching text and graphics (e.g., text overlaid on images, decorated capitals).
- Historical documents with degraded print quality are particularly challenging.
- Many methods require threshold tuning for different document types.
- Mathematical formulae, musical notation, and engineering diagrams blur the boundary between text and non-text.

---

## 8. Standards and Evaluation

### 8.1 PAGE Format

**Key Paper:** S. Pletschacher and A. Antonacopoulos, "The PAGE (Page Analysis and Ground-Truth Elements) Format Framework," *Proc. 20th International Conference on Pattern Recognition (ICPR)*, pp. 257--260, 2010.

#### Overview

The PAGE (Page Analysis and Ground-Truth Elements) format is an XML-based schema developed and maintained by the PRImA Research Lab at the University of Salford, UK. It provides a comprehensive framework for representing the content and structure of digitised document pages, designed to support every step in the document image analysis processing chain from image enhancement through layout analysis to OCR.

#### Schema Structure

The PAGE XML schema supports a hierarchical representation of document content:

- **Page level:** Image metadata, image borders, geometric distortion information, binarisation parameters.
- **Region level:** Text regions, image regions, graphic regions, table regions, separator regions, noise regions, and custom region types. Each region is defined by a polygon (not just a bounding box), enabling precise representation of non-rectangular regions.
- **Text content hierarchy:** Within text regions, the schema supports text lines, words, and individual glyphs, each with their own polygon boundaries and text content (ground truth transcription).
- **Reading order:** An explicit reading order structure defines the sequence in which regions should be read. Reading order groups allow nested and non-sequential ordering.
- **Region attributes:** Each region can carry semantic labels (e.g., heading, paragraph, caption, page number, header, footer) and formatting attributes.

#### Significance

PAGE has become the de facto standard for ground truth representation in document layout analysis research. It is used by all major document layout analysis competitions (ICDAR page segmentation competitions, historical document layout analysis competitions) and by widely used annotation tools such as Aletheia (PRImA), Transkribus, and LAREX. The format's support for polygon-based regions (rather than bounding boxes) is particularly important for historical documents, which often have non-rectangular text blocks.

---

### 8.2 PRImA Evaluation Framework

**Key Papers:**
- A. Antonacopoulos, S. Pletschacher, D. Bridson, and C. Papadopoulos, "ICDAR 2009 Page Segmentation Competition," *Proc. ICDAR*, 2009.
- A. Antonacopoulos, D. Bridson, C. Papadopoulos, and S. Pletschacher, "A Realistic Dataset for Performance Evaluation of Document Layout Analysis," *Proc. ICDAR*, 2009.
- A. Antonacopoulos, C. Clausner, C. Papadopoulos, and S. Pletschacher, "ICDAR 2011 Document Image Competition and Historical Document Layout Analysis Competition," *Proc. ICDAR*, 2011.
- A. Antonacopoulos, C. Clausner, C. Papadopoulos, and S. Pletschacher, "Scenario Driven In-Depth Performance Evaluation of Document Layout Analysis Methods," *Proc. ICDAR*, 2011.

#### Evaluation Methodology

The PRImA evaluation framework provides a comprehensive methodology for assessing document layout analysis algorithms. Unlike simple pixel-level overlap measures, the framework uses an interval-based geometric representation that captures both the spatial accuracy and the structural correctness of the segmentation.

The evaluation distinguishes five types of segmentation error:

1. **Merge:** Two or more ground truth regions are merged into a single detected region.
2. **Split:** A single ground truth region is split into two or more detected regions.
3. **Miss:** A ground truth region is not detected at all.
4. **False alarm (false positive):** A detected region does not correspond to any ground truth region.
5. **Misclassification:** A region is detected with correct boundaries but assigned an incorrect label (e.g., a text region labelled as a graphic).

The framework supports scenario-driven evaluation, where different application scenarios assign different weights to different error types. For example, an OCR scenario may heavily penalise merge errors (which cause incorrect reading order) while being more tolerant of boundary imprecision, whereas a document retrieval scenario may prioritise correct region classification.

#### Metrics

- **Region-level matching:** Ground truth and detected regions are matched using a one-to-one, one-to-many, or many-to-one correspondence. The matching is based on geometric overlap, computed using the interval-based representation.
- **Pixel-level accuracy:** The fraction of correctly classified pixels, computed separately for each region type.
- **Error count metrics:** Counts of merge, split, miss, false alarm, and misclassification errors.
- **Composite scores:** Weighted combinations of the above metrics, configurable for different evaluation scenarios.

#### Significance

The PRImA evaluation framework has been used in all major ICDAR page segmentation competitions from 2009 onwards, providing a standardised basis for comparing layout analysis algorithms. The framework's emphasis on structural errors (merge/split) rather than just pixel-level overlap makes it more meaningful for assessing the practical impact of segmentation errors on downstream tasks such as OCR and document understanding.

---

## 9. Comparative Summary

### Top-Down vs. Bottom-Up vs. Hybrid Approaches

| Aspect | Top-Down | Bottom-Up | Hybrid |
|---|---|---|---|
| **Representative methods** | XY-Cut, Whitespace Rectangles | Docstrum, Voronoi, RLSA, CC Grouping | Tab-Stop (Tesseract) |
| **Starting point** | Whole page | Individual CCs/pixels | CCs (bottom-up) + column structure (top-down) |
| **Processing direction** | Page to blocks | CCs to lines to blocks | Bottom-up features, top-down structure |
| **Manhattan layout** | Required (XY-Cut) or preferred | Not required (Docstrum, Voronoi) | Not required |
| **Skew handling** | Poor (requires deskewing) | Good (Docstrum: built-in skew estimation) | Moderate (local adaptability) |
| **Computational cost** | Low (XY-Cut) to moderate | Moderate to high (k-NN, Voronoi) | Moderate |
| **Complex layouts** | Poor (XY-Cut) to moderate (Whitespace) | Good (Voronoi, Docstrum) | Good |
| **Reading order** | Natural (tree traversal) | Not directly produced | Natural (column-based) |
| **Parameter sensitivity** | Moderate (gap thresholds) | Moderate (distance thresholds, k) | Low to moderate |
| **Implementation complexity** | Low | Moderate to high | Moderate |
| **Best suited for** | Clean, regular documents (books, papers) | Complex layouts, mixed content, skewed documents | General-purpose (OCR engines) |

### Method-by-Method Summary

| Method | Type | Year | Key Strength | Key Weakness | Benchmark Rank (Shafait 2008) |
|---|---|---|---|---|---|
| XY-Cut | Top-down | 1995 | Fast, simple, natural reading order | Manhattan assumption | Lower |
| Whitespace Rectangles | Top-down | 2002 | Globally optimal, flexible | Higher computational cost | Upper (as constrained text-line finding) |
| T-Recs | Bottom-up | 1998 | Domain/language independent table recognition | Table-specific, not full-page | N/A |
| Docstrum | Bottom-up | 1993 | Skew-robust, no Manhattan assumption | O(n^2) k-NN, noise sensitive | Top 3 |
| Voronoi | Bottom-up | 1998 | Parameter-free gap estimation, handles skew | Higher cost, noise sensitive | Top 3 |
| RLSA | Bottom-up | 1982 | Extremely simple and fast | Threshold-dependent, Manhattan only | Lower |
| Tab-Stop (Tesseract) | Hybrid | 2009 | Combines strengths of both, open-source | Assumes consistent tab alignments | N/A (post-benchmark) |
| Texture (Gabor) | Feature-based | 1991 | Handles grey-scale, no binarisation needed | Computationally expensive, poor boundaries | N/A |
| CRF/MRF | ML-based | 2007+ | Spatial consistency, learning-based | Requires training data, expensive inference | N/A |

### Key Observations from the Literature

1. **No universal winner.** The Shafait et al. (2008) benchmark conclusively demonstrated that no single classical algorithm outperforms all others across all document types. Algorithm selection should be guided by the target document collection's characteristics.

2. **Bottom-up methods dominate for complex layouts.** Docstrum and Voronoi-based methods consistently perform well on documents with non-Manhattan layouts, multiple orientations, and varying spacing.

3. **Top-down methods remain valuable for regular layouts.** XY-Cut and RLSA are fast, simple, and effective for the large class of documents with regular columnar structure.

4. **Hybrid approaches offer the best practical trade-off.** The Tesseract tab-stop method demonstrates that combining bottom-up robustness with top-down structural coherence yields practical layout analysis systems suitable for diverse document collections.

5. **Evaluation matters.** The development of the PAGE format and PRImA evaluation framework was essential for enabling meaningful comparison of algorithms and driving progress in the field.

6. **Historical documents remain challenging.** All classical methods face difficulties with degraded print quality, irregular layouts, and mixed content characteristic of historical documents. This remains an open challenge even in the deep learning era.

---

## 10. References

1. Antonacopoulos, A., Bridson, D., Papadopoulos, C., and Pletschacher, S. (2009). "A Realistic Dataset for Performance Evaluation of Document Layout Analysis." *Proc. ICDAR*, pp. 296--300.

2. Antonacopoulos, A., Clausner, C., Papadopoulos, C., and Pletschacher, S. (2011). "Scenario Driven In-Depth Performance Evaluation of Document Layout Analysis Methods." *Proc. ICDAR*.

3. Antonacopoulos, A., Pletschacher, S., Bridson, D., and Papadopoulos, C. (2009). "ICDAR 2009 Page Segmentation Competition." *Proc. ICDAR*.

4. Breuel, T. M. (2002). "Two Geometric Algorithms for Layout Analysis." *Proc. International Workshop on Document Analysis Systems (DAS)*, pp. 188--199.

5. Breuel, T. M. (2003). "An Algorithm for Finding Maximal Whitespace Rectangles at Arbitrary Orientations for Document Layout Analysis." *Proc. ICDAR*, pp. 66--70.

6. Breuel, T. M. (2003). "High Performance Document Layout Analysis." *Proc. Symposium on Document Image Understanding Technology (SDIUT)*.

7. Bukhari, S. S., Shafait, F., and Breuel, T. M. (2009). "Border Noise Removal of Camera-Captured Document Images Using Page Frame Detection." *Proc. CBDAR*.

8. Embley, D. W., Hurst, M., Lopresti, D., and Nagy, G. (2006). "Table-Processing Paradigms: A Research Survey." *IJDAR*, vol. 8, no. 2--3, pp. 66--86.

9. Ha, J., Haralick, R. M., and Phillips, I. T. (1995). "Recursive X-Y Cut using Bounding Boxes of Connected Components." *Proc. ICDAR*, pp. 952--955.

10. Jain, A. K. and Farrokhnia, F. (1991). "Unsupervised Texture Segmentation Using Gabor Filters." *Pattern Recognition*, vol. 24, no. 12, pp. 1167--1186.

11. Jain, A. K. and Zhong, Y. (1996). "Page Segmentation Using Texture Analysis." *Pattern Recognition*, vol. 29, no. 5, pp. 743--770.

12. Khusro, S. A., Latif, A., and Ullah, I. (2015). "On Methods and Tools of Table Detection, Extraction and Annotation in PDF Documents." *Journal of Information Science*, vol. 41, no. 1, pp. 41--57.

13. Kieninger, T. G. (1998). "Table Structure Recognition Based on Robust Block Segmentation." *Proc. SPIE 3305, Document Recognition V*, pp. 22--32.

14. Kieninger, T. G. and Dengel, A. (1998). "The T-Recs Table Recognition and Analysis System." *Proc. Third IAPR Workshop on Document Analysis Systems (DAS)*, LNCS 1655, pp. 255--269.

15. Kise, K., Sato, A., and Iwata, M. (1998). "Segmentation of Page Images Using the Area Voronoi Diagram." *Computer Vision and Image Understanding (CVIU)*, vol. 70, no. 3, pp. 370--382.

16. Kumar, S., Gupta, R., Khanna, N., Chaudhury, S., and Joshi, S. D. (2007). "Text Extraction and Document Image Segmentation Using Matched Wavelets and MRF Model." *IEEE Trans. Image Processing*, vol. 16, no. 8, pp. 2117--2128.

17. Mao, S., Rosenfeld, A., and Kanungo, T. (2003). "Document Structure Analysis Algorithms: A Literature Survey." *Proc. SPIE 5010, Document Recognition and Retrieval X*.

18. Namboodiri, A. and Jain, A. K. (2007). "Document Structure and Layout Analysis." In *Digital Document Processing*, Springer, pp. 29--48.

19. O'Gorman, L. (1993). "The Document Spectrum for Page Layout Analysis." *IEEE Trans. PAMI*, vol. 15, no. 11, pp. 1162--1173.

20. Pletschacher, S. and Antonacopoulos, A. (2010). "The PAGE (Page Analysis and Ground-Truth Elements) Format Framework." *Proc. ICPR*, pp. 257--260.

21. Shafait, F., Keysers, D., and Breuel, T. M. (2008). "Performance Evaluation and Benchmarking of Six-Page Segmentation Algorithms." *IEEE Trans. PAMI*, vol. 30, no. 6, pp. 941--954.

22. Shafait, F., van Beusekom, J., Keysers, D., and Breuel, T. M. (2008). "Document Cleanup Using Page Frame Detection." *IJDAR*, vol. 11, no. 2, pp. 81--96.

23. Smith, R. (2009). "Hybrid Page Layout Analysis via Tab-Stop Detection." *Proc. ICDAR*, pp. 241--245.

24. Wang, Y., Phillips, I. T., and Haralick, R. M. (2006). "Document Zone Content Classification and Its Performance Evaluation." *Pattern Recognition*, vol. 39, no. 1, pp. 57--73.

25. Wong, K. Y., Casey, R. G., and Wahl, F. M. (1982). "Document Analysis System." *IBM Journal of Research and Development*, vol. 26, no. 6, pp. 647--657.

26. Zanibbi, R., Blostein, D., and Cordy, J. R. (2004). "A Survey of Table Recognition: Models, Observations, Transformations, and Inferences." *IJDAR*, vol. 7, no. 1, pp. 1--16.
