# Classical Text Line Segmentation Methods (2000--2015): A Comprehensive Survey

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

## 1. Introduction

Text line segmentation is a critical preprocessing step in document image analysis pipelines,
particularly for handwritten and historical documents where layout irregularities, degradation,
and inter-line interference pose significant challenges. Unlike printed documents with
well-defined spacing, historical manuscripts exhibit variable line spacing, skewed writing,
touching and overlapping ascenders/descenders, and background noise from aging and bleed-through.

This document surveys the major families of classical (pre-deep learning) text line segmentation
methods developed primarily between 2000 and 2015. The taxonomy follows and extends the
classification established in the seminal survey by Likforman-Sulem et al. (2007), which
identified five principal categories: projection-based, smearing, grouping, Hough transform,
and stochastic methods. Subsequent research introduced additional paradigms including seam
carving, shortest-path algorithms, Voronoi-based methods, and watershed transforms.

### 1.1 Key Survey

**Likforman-Sulem, L., Zahour, A., and Taconet, B.** "Text line segmentation of historical
documents: a survey." *International Journal on Document Analysis and Recognition (IJDAR)*,
vol. 9, pp. 123--138, 2007.

This survey remains the foundational reference for the field. Likforman-Sulem et al. organized
existing approaches into categories based on their underlying computational strategy and
evaluated them against the specific challenges of historical documents: variable inter-line
distances, non-uniform skew, touching components between adjacent lines, and degraded
backgrounds. The survey emphasized that no single method was universally superior, and that
the choice of approach depended heavily on the characteristics of the target document collection.

---

## 2. Projection Profile Methods

### 2.1 Overview

Projection profile methods are among the oldest and most intuitive approaches to text line
segmentation. They operate by computing a histogram of pixel intensities (or foreground pixel
counts) projected along one axis of the document image. For horizontal text, a vertical
projection profile is obtained by summing black pixels row by row. Peaks in this profile
correspond to text lines, while valleys correspond to inter-line gaps.

### 2.2 Key Papers

- **Ha, J., Haralick, R.M., and Phillips, I.T.** "Document page decomposition by the
  bounding-box projection." *Proceedings of the 3rd International Conference on Document
  Analysis and Recognition (ICDAR)*, pp. 1119--1122, 1995.

- **Arivazhagan, M., Srinivasan, H., and Srihari, S.N.** "A statistical approach to line
  segmentation in handwritten documents." *Proceedings of SPIE*, vol. 6500, 65000T, 2007.

- **Likforman-Sulem, L., Hanimyan, A., and Faure, C.** "A Hough based algorithm for
  extracting text lines in handwritten documents." *Proceedings of the 3rd International
  Conference on Document Analysis and Recognition (ICDAR)*, Montreal, Canada, 1995.

### 2.3 How It Works

The basic procedure begins by binarizing the document image and computing the horizontal
projection profile---a one-dimensional histogram where each entry corresponds to a row of the
image and records the number of foreground pixels in that row. In well-separated text, the
profile exhibits a clear alternating pattern of peaks (text lines) and valleys (gaps). Line
boundaries are detected by identifying minima in the profile, typically using a threshold
derived from the average or median peak height.

For more complex documents, **piece-wise projection profiles** (Arivazhagan et al., 2007)
divide the image into vertical strips and compute local projections for each strip. This
handles non-uniform skew by allowing line boundaries to vary across the page width. The
local projections are then stitched together to form continuous separating paths. Ha and
Haralick (1995) extended the approach to use bounding-box projections rather than
pixel-level projections, which provides robustness to noise and partial characters.

### 2.4 Strengths and Weaknesses

**Strengths:**
- Conceptually simple and computationally efficient (O(n) in image area).
- Highly effective for printed or neatly written documents with uniform line spacing.
- Easy to implement and integrate into larger pipelines.

**Weaknesses:**
- Sensitive to skew: even small rotations cause peaks to broaden and valleys to fill in.
- Fails when ascenders and descenders of adjacent lines overlap, as projection valleys
  disappear.
- Cannot handle multi-column layouts or non-Manhattan page structures without prior
  column detection.
- Poor performance on heavily degraded documents with noise artifacts.

---

## 3. Seam Carving and Energy Minimization

### 3.1 Overview

Seam carving methods, originally developed for content-aware image resizing (Avidan and
Shamir, 2007), were adapted for text line segmentation by finding optimal separating
paths (seams) between adjacent text lines. These paths minimize a cost (energy) function
that passes through the gaps between lines, effectively carving the inter-line space.

### 3.2 Key Papers

- **Saabni, R. and El-Sana, J.** "Language-independent text lines extraction using seam
  carving." *Proceedings of the International Conference on Document Analysis and
  Recognition (ICDAR)*, pp. 563--568, Beijing, China, 2011.

- **Saabni, R., Asi, T., and El-Sana, J.** "Text line extraction for historical document
  images." *Pattern Recognition Letters*, vol. 35, pp. 23--33, 2014.

### 3.3 How It Works

The algorithm begins by computing an energy map from the document image, typically using
the **signed distance transform** of the binarized image. In this transform, pixels far
from any foreground (text) pixel receive high positive values, while pixels within text
regions receive negative values. The inter-line gaps thus form ridges of high energy in
the map.

**Dynamic programming** is then used to find the minimum-energy left-to-right path (seam)
through this energy map. Each seam represents a candidate text line center or a separating
boundary. The algorithm iteratively extracts seams: after each extraction, the corresponding
text line region is identified based on the seam position and estimated line height, and
the process repeats for remaining lines. Touching components that span two lines are split
using the separating seam as a guide.

In the extended work (Saabni et al., 2014), the method was improved for grayscale documents
by employing a **geodesic distance transform** as the energy map, which better handles
degraded documents where binarization is unreliable.

### 3.4 Performance

On the Arabic handwritten dataset used by Saabni and El-Sana (2011), 98.9% of text lines
were extracted correctly, with only 1.25% of word-parts misclassified (312 out of 24,876
word-parts).

### 3.5 Strengths and Weaknesses

**Strengths:**
- Language-independent: does not rely on script-specific heuristics.
- Naturally handles curved and skewed text lines, since seams follow the gap topology.
- Can split touching components between adjacent lines.
- Works on both binary and grayscale images (with geodesic distance transform).

**Weaknesses:**
- Sensitive to the quality of the energy map; poor binarization degrades performance.
- Dynamic programming finds globally optimal paths but can be misled by large inter-word
  gaps within a line.
- Computational cost is O(W x H) per seam, where W and H are image dimensions.
- Requires post-processing to handle components not intersected by any seam.

---

## 4. Connected Component Analysis (Docstrum)

### 4.1 Overview

Connected component (CC) analysis methods take a bottom-up approach: they first extract
individual connected components from the binarized document image, then group them into
text lines based on spatial proximity and alignment. The Docstrum algorithm by O'Gorman
is the foundational method in this family.

### 4.2 Key Papers

- **O'Gorman, L.** "The document spectrum for page layout analysis." *IEEE Transactions
  on Pattern Analysis and Machine Intelligence (PAMI)*, vol. 15, no. 11, pp. 1162--1173,
  1993.

- **Simon, A., Pret, J.-C., and Johnson, A.P.** "A fast algorithm for bottom-up document
  layout analysis." *IEEE Transactions on PAMI*, vol. 19, no. 3, pp. 273--277, 1997.

### 4.3 How It Works

The Docstrum algorithm operates in three stages:

1. **Connected component extraction and filtering.** The binarized image is analyzed to
   extract connected components, which are filtered by size to remove noise (very small
   components) and non-text elements (very large components). Components are separated
   into dominant-size characters and larger elements (headings, titles) using a size ratio
   factor.

2. **k-nearest neighbor analysis.** For each connected component, the k nearest neighbors
   (typically k = 5) are identified based on centroid-to-centroid distance. The distances
   and angles to these neighbors are recorded, forming the "document spectrum"---a 2D
   histogram in distance-angle space. This spectrum reveals two characteristic clusters:
   one corresponding to within-line spacing (small distance, near-zero angle) and another
   corresponding to between-line spacing (larger distance, near-90-degree angle).

3. **Line and block formation.** Using the estimated within-line and between-line spacings,
   connected components are grouped into text lines through transitive closure: two components
   belong to the same line if they are within the within-line distance threshold and have
   a consistent angular relationship. Lines are then grouped into text blocks based on
   between-line spacing.

### 4.4 Strengths and Weaknesses

**Strengths:**
- Independent of skew angle: the angle histogram naturally captures document orientation.
- Can handle multiple text orientations within the same page.
- Robust to non-Manhattan layouts.
- No assumptions about line straightness.

**Weaknesses:**
- Requires accurate binarization and connected component extraction.
- Sensitive to the choice of k and distance thresholds.
- Struggles with touching or merged components spanning multiple lines.
- Computational cost of k-NN can be significant for documents with many small components.
- Does not handle overlapping ascenders/descenders well.

---

## 5. Hough Transform Methods

### 5.1 Overview

The Hough transform, originally developed for detecting straight lines in images, can be
adapted for text line detection by treating connected component centroids as voting points.
Each centroid votes for all lines (parameterized by angle and offset) that pass through it,
and peaks in the Hough accumulator space correspond to text lines.

### 5.2 Key Papers

- **Louloudis, G., Gatos, B., Pratikakis, I., and Halatsis, C.** "Text line detection in
  handwritten documents." *Pattern Recognition*, vol. 41, no. 12, pp. 3758--3772, 2008.

- **Louloudis, G., Gatos, B., Pratikakis, I., and Halatsis, C.** "Text line and word
  segmentation of handwritten documents." *Pattern Recognition*, vol. 42, no. 12,
  pp. 3169--3183, 2009.

- **Likforman-Sulem, L., Hanimyan, A., and Faure, C.** "A Hough based algorithm for
  extracting text lines in handwritten documents." *ICDAR*, 1995.

### 5.3 How It Works

The method of Louloudis et al. (2008) proceeds in three stages:

1. **Preprocessing.** The document image is binarized, connected components are extracted,
   and the average character height is estimated. The CC domain is partitioned into three
   spatial sub-domains based on component size (small, medium, large) to handle the
   different roles of character bodies, ascenders/descenders, and noise.

2. **Block-based Hough transform.** Rather than applying the Hough transform globally
   (which is sensitive to varying skew across the page), the image is divided into
   vertical blocks. Within each block, a Hough transform is applied to the centroids of
   medium-sized components. Peaks in each block's Hough space correspond to local text
   line segments, which can have different orientations across blocks.

3. **Post-processing.** Detected line segments from adjacent blocks are merged by
   consistency checks on angle and position. Lines that were split across blocks are
   reconnected, and lines missed by the Hough stage are recovered. Vertically connected
   characters (touching components between adjacent lines) are detected and split.

### 5.4 Performance

Louloudis et al. (2008, 2009) reported results on the IAM Handwriting Database and ICDAR
competition datasets. They achieved approximately 91.55% detection rate on IAM and 96%
on the ICDAR 2007 dataset for text line detection.

### 5.5 Strengths and Weaknesses

**Strengths:**
- Naturally handles skewed text through the angle parameter of the Hough transform.
- Block-based approach accommodates varying skew across the page.
- Well-established mathematical foundation with known computational properties.
- Can detect text lines even with moderate noise.

**Weaknesses:**
- Standard Hough transform assumes straight lines; curved baselines require extensions.
- Resolution of the Hough accumulator introduces quantization effects.
- Sensitive to the choice of block size and peak detection thresholds.
- Computational cost is O(N x A) where N is the number of voting points and A is the
  angular resolution.
- Difficulty with very short text lines (insufficient votes).

---

## 6. A* and Shortest Path Methods

### 6.1 Overview

Graph-based methods formulate text line segmentation as a path-finding problem. The document
image is represented as a graph where pixels or regions are nodes, and edges encode the cost
of transitioning between adjacent pixels. Optimal separating paths between text lines are
found using algorithms such as A* search or Dijkstra's algorithm.

### 6.2 Key Papers

- **Asi, T., Saabni, R., and El-Sana, J.** "A* path planning for line segmentation of
  handwritten documents." *Proceedings of the 14th International Conference on Frontiers in
  Handwriting Recognition (ICFHR)*, pp. 175--180, 2014.

- **Saabni, R., Asi, T., and El-Sana, J.** "Text line extraction for historical document
  images." *Pattern Recognition Letters*, vol. 35, pp. 23--33, 2014.

### 6.3 How It Works

The A* path planning approach models the document as a 2D grid graph. Each pixel is a node
with an associated cost derived from the image content---foreground (text) pixels have high
traversal costs, while background pixels have low costs. The cost function is typically
based on the distance transform of the binarized image, so that paths through wide gaps
between text lines are strongly preferred.

The algorithm identifies seed points on the left and right margins of the document, corresponding
to inter-line gaps. A* search is then used to find the minimum-cost path connecting seeds
on opposite margins. This path represents the separating boundary between two adjacent text
lines. The A* heuristic (typically Euclidean distance to the goal) ensures that the search
is directed and efficient compared to exhaustive dynamic programming.

Connected components intersected by a separating path are split or assigned to the nearest
line based on overlap area. The method can handle curved separating paths naturally, since
A* does not constrain the path to be straight or even monotonic.

### 6.4 Strengths and Weaknesses

**Strengths:**
- Produces smooth, continuous separating paths that follow the natural gaps between lines.
- Handles skewed and curved text lines without explicit skew detection.
- A* heuristic makes the search more efficient than brute-force shortest path.
- Can handle varying inter-line spacing across the page.

**Weaknesses:**
- Requires careful design of the cost function; poor cost functions lead to paths cutting
  through text.
- Seed point selection is critical; incorrect seeds can produce spurious or missing paths.
- Performance degrades when text lines are very close or heavily touching.
- Computational cost per path is O(n log n) in the number of pixels, but multiple paths
  must be found.

---

## 7. RLSA (Run-Length Smoothing Algorithm)

### 7.1 Overview

The Run-Length Smoothing Algorithm (RLSA) is a classical method for document block
segmentation and text/non-text discrimination. While originally designed for block-level
segmentation rather than individual text line detection, RLSA has been widely used as a
preprocessing step and forms the basis of several text line extraction approaches.

### 7.2 Key Papers

- **Wong, K.Y., Casey, R.G., and Wahl, F.M.** "Document analysis system." *IBM Journal
  of Research and Development*, vol. 26, no. 6, pp. 647--656, 1982.

- **Nikolaou, N., Makridis, M., Gatos, B., Stamatopoulos, N., and Papamarkos, N.**
  "Segmentation of historical machine-printed documents using Adaptive Run Length Smoothing
  and skeleton segmentation paths." *Image and Vision Computing*, vol. 28, no. 4,
  pp. 590--604, 2010.

### 7.3 How It Works

RLSA operates on a binarized document image (white = 0, black = 1). The algorithm scans
each row (for horizontal smoothing) or each column (for vertical smoothing) and fills in
short runs of white pixels: if a sequence of consecutive 0s has length less than or equal
to a threshold C, those 0s are changed to 1s. This effectively "smears" nearby text
components together.

The processing involves three steps:

1. **Horizontal smoothing** with threshold C_h: merges characters within the same text line
   into continuous horizontal bands. The threshold C_h is typically set to approximately the
   average character width or inter-character spacing.

2. **Vertical smoothing** with threshold C_v: merges vertically adjacent components. The
   threshold C_v is smaller than C_h (since inter-line spacing is larger than inter-character
   spacing for horizontal text), which preserves separation between lines while closing gaps
   within characters.

3. **Logical AND** of the two smoothed images: the intersection retains only regions that
   are connected in both directions, producing rectangular text blocks. An optional second
   horizontal smoothing pass refines the result.

Nikolaou et al. (2010) extended RLSA for historical machine-printed documents with an
**adaptive** scheme that automatically estimates the smoothing thresholds from the document
content, rather than relying on fixed values.

### 7.4 Strengths and Weaknesses

**Strengths:**
- Very fast: single-pass linear scan per row/column, O(n) complexity.
- Simple to implement with minimal parameter tuning (only the thresholds).
- Effective for block-level segmentation of printed documents.
- Can be adapted for different scripts by adjusting thresholds.

**Weaknesses:**
- Primarily a block-level method; does not directly produce individual text line boundaries.
- Threshold selection is critical and document-dependent.
- Assumes roughly horizontal text; fails with significant skew.
- Cannot handle touching components between adjacent lines.
- Poor performance on handwritten documents with irregular spacing.

---

## 8. Stochastic and Probabilistic Methods

### 8.1 Overview

Stochastic methods model text line segmentation as a probabilistic inference problem, using
frameworks such as Hidden Markov Models (HMMs) and Gaussian Mixture Models (GMMs) to
capture the alternating pattern of text and inter-line space across the vertical dimension
of a document.

### 8.2 Key Papers

- **Vinciarelli, A. and Luettin, J.** "A new normalization technique for cursive handwritten
  words." *Pattern Recognition Letters*, vol. 22, no. 9, pp. 1043--1050, 2001.

- **Papavassiliou, V., Stafylakis, T., Katsouros, V., and Carayannis, G.** "Handwritten
  document image segmentation into text lines and words." *Pattern Recognition*, vol. 43,
  no. 1, pp. 369--377, 2010.

### 8.3 How It Works

The HMM-based approach of Papavassiliou et al. (2010) is representative of this family.
The method divides the document page into vertical strips (zones) and computes piece-wise
horizontal projection profiles for each strip. These local projections serve as observations
for a Hidden Markov Model with two alternating states: **text line** and **inter-line gap**.

The emission probabilities for each state are modeled as Gaussian distributions: text-line
states produce high projection values, while gap states produce low values. The **Viterbi
algorithm** is used to find the optimal state sequence, which determines the boundaries
between text lines and gaps within each vertical strip. The boundaries from adjacent strips
are then connected across the page width to form continuous line separators.

The stochastic framework offers several advantages over deterministic thresholding of
projection profiles. The HMM naturally enforces the constraint that text lines and gaps
must alternate, preventing false detections. The Gaussian emission model accommodates
variation in projection values due to different character densities and ascender/descender
intrusions.

Vinciarelli and Luettin (2001) contributed normalization techniques for handwritten text
that complemented stochastic recognition systems. Their approach to slant and slope removal
required neither heuristics nor manual parameter tuning, and improved recognition rates by
10.8% relative to traditional normalization methods.

### 8.4 Strengths and Weaknesses

**Strengths:**
- Provides a principled probabilistic framework with well-understood inference algorithms.
- Naturally handles variability in line spacing and character density.
- The alternating-state constraint reduces false detections.
- Can be combined with piece-wise projections to handle skew.

**Weaknesses:**
- Requires training data or careful initialization of model parameters.
- Assumes a relatively regular alternating structure; struggles with marginal notes,
  illustrations, or other non-text elements.
- Piece-wise processing may fail if strip width is poorly chosen.
- Higher computational cost than simple projection profile analysis.
- Limited ability to handle severely touching or overlapping text lines.

---

## 9. Voronoi-Based Methods

### 9.1 Overview

Voronoi-based methods use computational geometry to partition the document plane into regions
associated with individual connected components. By analyzing the properties of the resulting
Voronoi diagram, the method can identify boundaries between text lines, words, and text blocks
without requiring assumptions about text orientation or layout regularity.

### 9.2 Key Papers

- **Kise, K., Sato, A., and Iwata, M.** "Segmentation of page images using the area Voronoi
  diagram." *Computer Vision and Image Understanding*, vol. 70, no. 3, pp. 370--382, 1998.

- **Kise, K., Sato, A., and Iwata, M.** "Document image segmentation as selection of Voronoi
  edges." *Proceedings of the 5th International Conference on Document Analysis and
  Recognition (ICDAR)*, pp. 32--35, 1999.

### 9.3 How It Works

The method begins by extracting connected components from the binarized document image and
computing the **area Voronoi diagram**---a generalization of the standard point Voronoi
diagram that uses the boundaries of connected components (rather than their centroids) as
generator regions. Each Voronoi cell encloses the set of points closer to its generator
component than to any other.

The Voronoi edges form a network of candidate boundaries between document regions. The key
insight is that edges separating components within the same text line (inter-character
boundaries) are geometrically distinct from edges separating components in different lines
(inter-line boundaries) or different blocks (inter-block boundaries):

- **Inter-character edges** are short and roughly perpendicular to the text direction.
- **Inter-line edges** are longer and roughly parallel to the text direction.
- **Inter-block edges** are the longest.

By analyzing edge lengths and computing statistics of inter-character and inter-line gaps
(without domain-specific parameters), the algorithm selects edges corresponding to inter-line
and inter-block boundaries, effectively segmenting the page into text lines and blocks.

### 9.4 Performance

Kise et al. (1998) tested on 128 images with non-Manhattan layout and skew ranging from
0 to 45 degrees, as well as 98 images with Manhattan layout. The method was confirmed to
be effective for extraction of body text regions and competitive with other CC-based methods.

### 9.5 Strengths and Weaknesses

**Strengths:**
- Handles arbitrary text orientations and non-Manhattan layouts.
- Does not require skew detection as a preprocessing step.
- Parameter-free boundary selection based on gap statistics.
- Elegant mathematical framework with well-understood geometric properties.

**Weaknesses:**
- Requires accurate binarization and connected component extraction.
- Computation of the area Voronoi diagram is more expensive than the point Voronoi diagram
  (O(n log n) for n edge pixels vs. n centroids).
- Struggles with documents where inter-character and inter-line gaps are similar in size.
- Touching components produce merged Voronoi cells, hiding inter-line boundaries.
- Performance degrades with heavy noise or fragmented characters.

---

## 10. Watershed and Morphological Methods

### 10.1 Overview

Watershed transform methods treat the document image (or a derived distance/gradient map)
as a topographic surface and apply the watershed algorithm to find ridges that separate
adjacent "basins." In the context of text line segmentation, each text line forms a basin,
and the watershed lines between basins serve as line separators. Mathematical morphology
provides complementary tools for preprocessing and post-processing.

### 10.2 Key Papers

- **Beucher, S. and Meyer, F.** "The morphological approach to segmentation: the watershed
  transformation." *Mathematical Morphology in Image Processing*, pp. 433--481, Marcel
  Dekker, 1993.

- **Manmatha, R. and Srimal, N.** "Scale space technique for word segmentation in handwritten
  documents." *Proceedings of the 2nd International Conference on Scale-Space Theories in
  Computer Vision (Scale-Space)*, LNCS vol. 1682, pp. 22--33, Springer, 1999.

- **Feldbach, M. and Tonnies, K.D.** "Line detection and segmentation in historical church
  registers." *Proceedings of the 6th International Conference on Document Analysis and
  Recognition (ICDAR)*, Seattle, 2001.

### 10.3 How It Works

The morphological approach to text line segmentation typically involves the following steps:

1. **Preprocessing with morphological operations.** The binarized document is processed with
   morphological dilation using a horizontal structuring element. This smears characters
   within the same line into connected horizontal bands while preserving vertical gaps between
   lines. The structuring element length is chosen based on the estimated average character
   width or inter-character spacing.

2. **Distance or gradient map computation.** A distance transform is computed from the
   smeared image, producing a map where pixels far from any foreground region have high
   values. Alternatively, a morphological gradient (dilation minus erosion) highlights
   boundaries.

3. **Watershed transform.** The distance/gradient map is treated as a topographic surface.
   Seeds (markers) are placed at the centers of text line regions (detected as local maxima
   in the distance map or as connected components in the dilated image). The watershed
   algorithm then "floods" the surface from these seeds, and the boundaries where different
   flood regions meet define the text line separators.

Manmatha and Srimal (1999) introduced a **scale-space** approach: by applying Gaussian
smoothing at multiple scales, text blobs at different levels of detail can be identified.
At an appropriate scale, individual characters merge into word or line blobs, enabling
segmentation through blob detection.

Feldbach and Tonnies (2001) developed an **adaptive local connectivity map** for historical
church registers. Their method gradually constructs line segments from local connectivity
features (similar to local projection profiles), achieving 95% accuracy on their test
collection.

### 10.4 Strengths and Weaknesses

**Strengths:**
- Naturally produces closed boundaries (watershed lines), simplifying component assignment.
- Marker-controlled variants avoid over-segmentation.
- Morphological preprocessing is fast and robust.
- Scale-space approaches provide multi-resolution analysis.

**Weaknesses:**
- Standard watershed tends to over-segment, requiring careful marker selection.
- Morphological dilation parameters (structuring element size) must be tuned to the document.
- Assumes roughly horizontal text unless combined with skew correction.
- Computationally more expensive than projection profiles.
- Sensitive to noise and degradation that create false basins.

---

## 11. Hybrid Methods

### 11.1 Overview

Many practical systems combine techniques from multiple families to exploit complementary
strengths. These hybrid approaches typically use one method for initial detection and another
for refinement or handling of difficult cases (e.g., touching components, marginal notes).

### 11.2 Key Papers and Approaches

- **Papavassiliou, V., Stafylakis, T., Katsouros, V., and Carayannis, G.** "Handwritten
  document image segmentation into text lines and words." *Pattern Recognition*, vol. 43,
  pp. 369--377, 2010.
  Combines piece-wise projection profiles with an HMM-based Viterbi decoding to find optimal
  text/gap boundaries. This fusion of projection-based features with stochastic modeling
  achieves robustness beyond either approach alone.

- **Louloudis, G., Gatos, B., Pratikakis, I., and Halatsis, C.** *Pattern Recognition*,
  2008, 2009.
  Combines connected component analysis (for preprocessing and size estimation) with a
  block-based Hough transform (for line detection) and post-processing heuristics (for
  splitting touching components and recovering missed lines).

- **Likforman-Sulem, L., Zahour, A., and Taconet, B.** "Overlapping and multi-touching
  text-line segmentation by Block Covering analysis." *Pattern Analysis and Applications*,
  vol. 12, pp. 59--72, 2009.
  Uses fractal-based Block Covering analysis to classify blocks by height, followed by
  neighboring analysis to construct text lines. Designed specifically for overlapping and
  multi-touching lines in Arabic historical manuscripts.

- **Nikolaou, N., Makridis, M., Gatos, B., Stamatopoulos, N., and Papamarkos, N.**
  "Segmentation of historical machine-printed documents using Adaptive Run Length Smoothing
  and skeleton segmentation paths." *Image and Vision Computing*, vol. 28, no. 4,
  pp. 590--604, 2010.
  Combines adaptive RLSA for initial block detection with skeleton-based paths for refined
  line separation within blocks.

### 11.3 Design Patterns

Hybrid methods typically follow one of several design patterns:

1. **Coarse-to-fine.** A fast method (e.g., projection profile, RLSA) provides initial
   estimates, which are refined by a more expensive method (e.g., seam carving, A* search).

2. **Detection + splitting.** CC analysis or Hough transform detects text lines assuming
   no touching, then a secondary method (e.g., shortest path, watershed) splits components
   that span multiple lines.

3. **Feature fusion.** Multiple features (projection profiles, CC statistics, distance
   transforms) are combined in a classifier or optimization framework.

### 11.4 Strengths and Weaknesses

**Strengths:**
- Can address limitations of individual methods by combining complementary approaches.
- Often achieve the best benchmark performance.
- Flexible: components can be swapped depending on the target document type.

**Weaknesses:**
- Increased system complexity and implementation effort.
- More parameters to tune across multiple components.
- Difficult to analyze theoretically or to guarantee performance bounds.
- Risk of error propagation between stages.

---

## 12. Benchmark Competitions and Evaluation

### 12.1 ICDAR and ICFHR Competitions

The primary benchmarks for text line segmentation have been organized as competitions at
the International Conference on Document Analysis and Recognition (ICDAR) and the
International Conference on Frontiers in Handwriting Recognition (ICFHR):

- **ICDAR 2007 Handwriting Segmentation Contest:** Established the first standardized
  evaluation framework for text line and word segmentation in handwritten documents.

- **ICFHR 2010 Handwriting Segmentation Contest:** Used datasets in English and Greek,
  with ground truth annotations for text lines and words. The ILSP system (Papavassiliou
  et al.) using piece-wise projections and HMM was among the competitive methods.

- **ICDAR 2013 Handwriting Segmentation Contest:** Expanded to three languages (English,
  Greek, Bangla) with eleven submitted methods. Evaluation used matching metrics between
  detected and ground-truth text line polygons.

### 12.2 Standard Datasets

| Dataset | Type | Languages | # Pages | Notes |
|---------|------|-----------|---------|-------|
| IAM Handwriting DB | Modern handwritten | English | 1,539 | Writer-independent, multiple writers |
| George Washington Papers | Historical handwritten | English | ~20 | 18th century manuscripts |
| ICDAR 2009 HDI | Historical handwritten | Mixed | ~100 | Multiple historical collections |
| ICDAR 2013 Competition | Modern handwritten | English, Greek, Bangla | ~250 | Multi-script benchmark |

### 12.3 Evaluation Metrics

Standard metrics include:

- **Detection Rate (DR):** Fraction of ground-truth lines that are correctly detected
  (one-to-one match above an overlap threshold, typically 90%).
- **Recognition Accuracy (RA):** Fraction of detected lines that correspond to a
  ground-truth line.
- **F-measure:** Harmonic mean of DR and RA.
- **Pixel-level metrics:** Precision and recall at the pixel level for line region assignment.

---

## 13. Summary Comparison Table

| Method | Approach Type | Handles Skew? | Handles Touching Components? | Computational Complexity | Key Limitation |
|--------|--------------|---------------|------------------------------|--------------------------|----------------|
| **Projection Profile** | Top-down, statistical | No (requires deskew) | No | O(n), very fast | Fails with skew and overlapping lines |
| **Seam Carving** | Energy minimization, DP | Yes (curved seams) | Partially (seam-guided split) | O(W x H) per seam | Energy map quality dependent |
| **Docstrum (CC Analysis)** | Bottom-up, clustering | Yes (angle histogram) | No | O(n k log n) for k-NN | Requires accurate binarization |
| **Hough Transform** | Voting, parametric | Yes (angle parameter) | Partially (post-processing) | O(N x A) | Assumes straight lines |
| **A* / Shortest Path** | Graph search | Yes (flexible paths) | Partially (path-guided split) | O(n log n) per path | Cost function design critical |
| **RLSA** | Smearing, morphological | No | No | O(n), very fast | Block-level only, threshold-sensitive |
| **Stochastic (HMM/GMM)** | Probabilistic inference | Partially (piece-wise) | No | O(n x S^2) for S states | Requires parameter estimation |
| **Voronoi-Based** | Computational geometry | Yes (orientation-free) | No | O(n log n) | Similar inter-char/inter-line gaps |
| **Watershed / Morphological** | Region growing | No (requires preprocessing) | Partially (marker-controlled) | O(n log n) | Over-segmentation risk |
| **Hybrid** | Combined | Depends on components | Often yes | Varies | System complexity |

*Legend: n = number of pixels or components; W, H = image width and height; N = number of voting points; A = angular resolution; S = number of HMM states; k = number of nearest neighbors.*

---

## 14. Discussion and Conclusions

The classical text line segmentation methods reviewed here represent a rich diversity of
computational approaches, from simple pixel counting (projection profiles) to sophisticated
probabilistic inference (HMMs) and computational geometry (Voronoi diagrams). Several
observations emerge from this survey:

1. **No single method dominates.** Each approach has a well-defined "comfort zone" where it
   excels and failure modes where it breaks down. Projection profiles work well for clean,
   horizontal, well-spaced text; Hough transforms and Docstrum handle skew; seam carving
   and A* methods accommodate curved lines; and stochastic methods provide robustness to
   noise through probabilistic modeling.

2. **Touching and overlapping components remain the hardest challenge.** Most methods
   struggle when ascenders and descenders of adjacent lines physically overlap or touch.
   Methods that explicitly address this (seam carving, A* path splitting) achieve better
   results but at higher computational cost.

3. **Binarization is a critical prerequisite.** The majority of classical methods operate on
   binarized images, making their performance dependent on binarization quality. Methods
   that can operate on grayscale images (e.g., geodesic distance-based seam carving) have
   an advantage for degraded historical documents.

4. **Hybrid methods achieve the best practical results.** The top-performing systems in
   ICDAR/ICFHR competitions typically combine multiple techniques, using fast methods for
   initial segmentation and targeted methods for handling edge cases.

5. **Parameter sensitivity is pervasive.** Nearly all classical methods require
   document-specific parameter tuning (thresholds, structuring element sizes, smoothing
   radii). This limits their applicability to heterogeneous collections without adaptive
   or learning-based parameter estimation.

These limitations motivated the transition to deep learning approaches beginning around
2015--2016, which learn features and decision boundaries directly from annotated training
data, eliminating much of the manual parameter engineering required by classical methods.

---

## References

1. Arivazhagan, M., Srinivasan, H., and Srihari, S.N. (2007). "A statistical approach to
   line segmentation in handwritten documents." *Proc. SPIE*, vol. 6500, 65000T.

2. Asi, T., Saabni, R., and El-Sana, J. (2014). "A* path planning for line segmentation
   of handwritten documents." *Proc. ICFHR*, pp. 175--180.

3. Beucher, S. and Meyer, F. (1993). "The morphological approach to segmentation: the
   watershed transformation." *Mathematical Morphology in Image Processing*, pp. 433--481.

4. Feldbach, M. and Tonnies, K.D. (2001). "Line detection and segmentation in historical
   church registers." *Proc. ICDAR*, Seattle.

5. Ha, J., Haralick, R.M., and Phillips, I.T. (1995). "Document page decomposition by the
   bounding-box projection." *Proc. ICDAR*, pp. 1119--1122.

6. Kise, K., Sato, A., and Iwata, M. (1998). "Segmentation of page images using the area
   Voronoi diagram." *Computer Vision and Image Understanding*, vol. 70(3), pp. 370--382.

7. Likforman-Sulem, L., Hanimyan, A., and Faure, C. (1995). "A Hough based algorithm for
   extracting text lines in handwritten documents." *Proc. ICDAR*, Montreal.

8. Likforman-Sulem, L., Zahour, A., and Taconet, B. (2007). "Text line segmentation of
   historical documents: a survey." *IJDAR*, vol. 9, pp. 123--138.

9. Likforman-Sulem, L., Zahour, A., and Taconet, B. (2009). "Overlapping and multi-touching
   text-line segmentation by Block Covering analysis." *Pattern Analysis and Applications*,
   vol. 12, pp. 59--72.

10. Louloudis, G., Gatos, B., Pratikakis, I., and Halatsis, C. (2008). "Text line detection
    in handwritten documents." *Pattern Recognition*, vol. 41(12), pp. 3758--3772.

11. Louloudis, G., Gatos, B., Pratikakis, I., and Halatsis, C. (2009). "Text line and word
    segmentation of handwritten documents." *Pattern Recognition*, vol. 42(12), pp. 3169--3183.

12. Manmatha, R. and Srimal, N. (1999). "Scale space technique for word segmentation in
    handwritten documents." *Proc. Scale-Space*, LNCS vol. 1682, pp. 22--33.

13. Nikolaou, N., Makridis, M., Gatos, B., Stamatopoulos, N., and Papamarkos, N. (2010).
    "Segmentation of historical machine-printed documents using Adaptive Run Length Smoothing
    and skeleton segmentation paths." *Image and Vision Computing*, vol. 28(4), pp. 590--604.

14. O'Gorman, L. (1993). "The document spectrum for page layout analysis." *IEEE Trans. PAMI*,
    vol. 15(11), pp. 1162--1173.

15. Papavassiliou, V., Stafylakis, T., Katsouros, V., and Carayannis, G. (2010).
    "Handwritten document image segmentation into text lines and words." *Pattern Recognition*,
    vol. 43(1), pp. 369--377.

16. Saabni, R. and El-Sana, J. (2011). "Language-independent text lines extraction using seam
    carving." *Proc. ICDAR*, pp. 563--568, Beijing.

17. Saabni, R., Asi, T., and El-Sana, J. (2014). "Text line extraction for historical
    document images." *Pattern Recognition Letters*, vol. 35, pp. 23--33.

18. Vinciarelli, A. and Luettin, J. (2001). "A new normalization technique for cursive
    handwritten words." *Pattern Recognition Letters*, vol. 22(9), pp. 1043--1050.

19. Wong, K.Y., Casey, R.G., and Wahl, F.M. (1982). "Document analysis system." *IBM Journal
    of Research and Development*, vol. 26(6), pp. 647--656.
