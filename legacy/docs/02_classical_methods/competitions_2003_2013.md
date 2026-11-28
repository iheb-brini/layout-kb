# Document Analysis Competitions (2003--2014): A Survey of Page Segmentation, Text Line Detection, and Layout Analysis Benchmarks

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

## 1. Introduction

Between 2003 and 2014, the document image analysis community established a rich ecosystem of competitions that drove progress in layout analysis, page segmentation, text line detection, and document image binarization. These competitions, held primarily at the International Conference on Document Analysis and Recognition (ICDAR), the International Conference on Frontiers in Handwriting Recognition (ICFHR), and the Document Analysis Systems (DAS) workshops, served as the principal mechanism for objective evaluation of classical (non-deep-learning) methods.

This survey covers three main competition families:

1. **ICDAR Page Segmentation Competitions** (2003--2013), organized primarily by the PRImA group at the University of Salford.
2. **Handwriting Segmentation Contests** (2007--2013), organized by Gatos, Stamatopoulos, and colleagues at NCSR Demokritos, Athens.
3. **DIBCO / H-DIBCO Binarization Competitions** (2009--2014), organized by Gatos, Pratikakis, Ntirogiannis, and colleagues.

We also discuss the evolution of evaluation metrics, dataset construction practices, key organizers, and related activities at DAS workshops.

---

## 2. ICDAR Page Segmentation Competition Series (2003--2013)

The ICDAR Page Segmentation Competition series is the longest-running and most influential competition track for document layout analysis. All editions were organized by Apostolos Antonacopoulos and collaborators at the Pattern Recognition and Image Analysis (PRImA) Research Lab, University of Salford, UK.

### 2.1 ICDAR 2003 Page Segmentation Competition

| Attribute | Details |
|-----------|---------|
| **Organizers** | A. Antonacopoulos, D. Bridson (University of Salford) |
| **Conference** | ICDAR 2003, Edinburgh, UK |
| **Dataset** | ~24 scanned pages from contemporary magazines and technical publications |
| **Document types** | Magazine pages, technical articles with complex layouts, color documents |
| **Evaluation metrics** | Segmentation Metric (SM), Entity Discrimination Metric (EDM) |
| **Number of methods** | 5 submitted methods |
| **Mode** | Offline |

**Key results.** The competition was the first systematic attempt to evaluate page segmentation methods on realistic contemporary documents. Methods were evaluated on their ability to correctly segment pages into regions and classify them (text, image, line-art, etc.). Results showed SM scores in the range of 51--56% for the best methods, indicating that even on seemingly straightforward magazine pages, segmentation remained a challenging task. The BESUS method achieved the highest averaged EDM rate values for line-art segmentation.

**Key takeaway.** The competition revealed a significant gap between perceived maturity of layout analysis methods and their actual performance on diverse, realistic documents. This motivated the creation of larger and more carefully annotated datasets for future editions.

**Reference:** A. Antonacopoulos and D. Bridson, "ICDAR 2003 Page Segmentation Competition," *Proc. ICDAR*, 2003, pp. 688--692.

---

### 2.2 ICDAR 2005 Page Segmentation Competition

| Attribute | Details |
|-----------|---------|
| **Organizers** | A. Antonacopoulos, D. Bridson, B. Gatos (Univ. of Salford; NCSR Demokritos) |
| **Conference** | ICDAR 2005, Seoul, Korea |
| **Dataset** | Extended from 2003; ~35 scanned contemporary document pages |
| **Document types** | Magazines, technical articles, mixed-content pages |
| **Evaluation metrics** | Refined SM and EDM metrics; region-level matching |
| **Number of methods** | 4 submitted methods |
| **Mode** | Offline |

**Key results.** The 2005 edition extended the dataset and refined the evaluation methodology from 2003. Four candidate methods were evaluated. Results continued to indicate that while methods were maturing, robust handling of everyday documents with varied layouts remained elusive. Performance improvements over 2003 were modest, confirming the difficulty of the problem.

**Key takeaway.** The introduction of Basilios Gatos as a co-organizer signaled the beginning of a close collaboration between the Salford and Demokritos groups that would shape competitions for the next decade. The evaluation framework was refined to provide more nuanced error analysis.

**Reference:** A. Antonacopoulos, D. Bridson, and B. Gatos, "Page Segmentation Competition," *Proc. ICDAR*, 2005, pp. 75--79.

---

### 2.3 ICDAR 2007 Page Segmentation Competition

| Attribute | Details |
|-----------|---------|
| **Organizers** | A. Antonacopoulos, D. Bridson, B. Gatos (Univ. of Salford; NCSR Demokritos) |
| **Conference** | ICDAR 2007, Curitiba, Brazil |
| **Dataset** | Contemporary document pages from the emerging PRImA dataset |
| **Document types** | Magazines, technical articles, varied layouts |
| **Evaluation metrics** | Region-based matching with overlap thresholds; error classification (merge, split, miss, false alarm) |
| **Number of methods** | 3 submitted methods |
| **Mode** | Offline |

**Key results.** Only three methods were submitted, possibly reflecting the difficulty of the task and the high barrier to entry. The methods were compared on their ability to segment and classify regions. The results were later used as a baseline in the 2009 competition. The competition continued to show that no single method dominated across all document types.

**Key takeaway.** The relatively low participation highlighted the need for the community to make evaluation infrastructure more accessible. The 2007 edition also marked the transition toward the more sophisticated evaluation framework that would be formalized in later years.

**Reference:** A. Antonacopoulos, D. Bridson, and B. Gatos, "Page Segmentation Competition," *Proc. ICDAR*, 2007, pp. 1279--1283.

---

### 2.4 ICDAR 2009 Page Segmentation Competition

| Attribute | Details |
|-----------|---------|
| **Organizers** | A. Antonacopoulos, S. Pletschacher, D. Bridson, C. Papadopoulos (Univ. of Salford) |
| **Conference** | ICDAR 2009, Barcelona, Spain |
| **Dataset** | Extended PRImA Layout Analysis Dataset; contemporary documents |
| **Document types** | Magazines, technical articles, multi-column layouts |
| **Evaluation metrics** | Region-based matching framework with detailed error types (merge, split, miss, partial miss, false detection); interval-based geometric representation |
| **Number of methods** | 4 new submissions + 2 state-of-the-art methods + 3 methods from ICDAR 2007 |
| **Mode** | Offline |

**Key results.** The DSPH method (Document Structure and Page Hierarchy) achieved the highest overall score in the competition and demonstrated the most consistent performance across both the full dataset ("All") and the newly added images ("New"), indicating strong generalization capability. The 2009 competition was notable for its significantly improved evaluation framework.

**Top performers:**

| Rank | Method | Notes |
|------|--------|-------|
| 1 | DSPH | Highest overall score; best generalization |
| 2 | Fraunhofer method | Strong on structured layouts |
| 3 | Best ICDAR 2007 resubmission | Competitive baseline |

**Key takeaway.** The 2009 edition represented a major leap in evaluation methodology, introducing a comprehensive error classification scheme that distinguished between merge, split, miss, partial miss, and false detection errors. This framework, later formalized by Clausner et al. (2011), became the gold standard for layout analysis evaluation.

**Reference:** A. Antonacopoulos, S. Pletschacher, D. Bridson, and C. Papadopoulos, "ICDAR 2009 Page Segmentation Competition," *Proc. ICDAR*, 2009, pp. 1370--1374.

---

### 2.5 ICDAR 2011 Historical Document Layout Analysis Competition (HDLAC)

| Attribute | Details |
|-----------|---------|
| **Organizers** | A. Antonacopoulos, C. Clausner, C. Papadopoulos, S. Pletschacher (Univ. of Salford) |
| **Conference** | ICDAR 2011 / HIP 2011, Beijing, China |
| **Dataset** | Historical document images from the EU IMPACT project |
| **Document types** | Historical books, newspapers, degraded documents from European libraries |
| **Evaluation metrics** | Scenario-driven evaluation with configurable error weights; two profiles: (1) segmentation-only, (2) segmentation + classification |
| **Number of methods** | 4 submitted + 1 commercial system for comparison |
| **Mode** | Offline |

**Evaluation scenarios:**
- **Profile 1 (Segmentation):** Miss and partial miss errors weighted highest; merge and split at 50%; false detection at 10%. Misclassification ignored.
- **Profile 2 (Segmentation + Classification):** Same as Profile 1 but also includes misclassification, with text misclassification weighted highest.

**Key results.** The competition showed convergence toward bottom-up connected component analysis combined with geometric grouping as the dominant paradigm. The commercial system served as an important reference point. Results indicated that historical documents posed significantly greater challenges than contemporary documents due to degradation, irregular layouts, and non-standard typefaces.

**Key takeaway.** This was the first edition to focus specifically on historical documents, reflecting the community's growing interest in digitization of cultural heritage collections (driven by projects like EU IMPACT). The scenario-driven evaluation framework allowed users to configure evaluation to match specific application requirements.

**Reference:** A. Antonacopoulos, C. Clausner, C. Papadopoulos, and S. Pletschacher, "Historical Document Layout Analysis Competition," *Proc. ICDAR / HIP Workshop*, 2011, pp. 1516--1520.

---

### 2.6 ICDAR 2013 Competition on Historical Newspaper Layout Analysis (HNLA 2013)

| Attribute | Details |
|-----------|---------|
| **Organizers** | A. Antonacopoulos, C. Clausner, C. Papadopoulos, S. Pletschacher (Univ. of Salford) |
| **Conference** | ICDAR 2013 / HIP 2013, Washington, DC, USA |
| **Dataset** | Historical newspaper pages from the Europeana Newspapers project |
| **Document types** | Historical newspapers with complex multi-column layouts, advertisements, illustrations |
| **Evaluation metrics** | Scenario-driven evaluation (same framework as 2011); two scenarios: segmentation-only and full pipeline |
| **Number of methods** | 5 submitted + 2 reference systems (1 commercial, 1 open-source) |
| **Mode** | Offline |

**Key results.** Current algorithms correctly segmented and labeled approximately 80--85% of page content. The competition showed that historical newspaper layout analysis was particularly challenging due to the complexity of multi-column layouts, article threading across pages, and the presence of advertisements and illustrations interspersed with text.

**Key takeaway.** The shift to historical newspapers introduced new challenges that contemporary document methods were not designed for. The results motivated further research into specialized methods for historical document analysis. The inclusion of both a commercial and an open-source reference system provided useful calibration points.

**Reference:** A. Antonacopoulos, C. Clausner, C. Papadopoulos, and S. Pletschacher, "ICDAR 2013 Competition on Historical Newspaper Layout Analysis (HNLA 2013)," *Proc. ICDAR*, 2013, pp. 1454--1458.

---

## 3. Handwriting Segmentation Contest Series (2007--2013)

The Handwriting Segmentation Contest series was organized primarily by Basilios Gatos, Nikolaos Stamatopoulos, and Georgios Louloudis at the National Center for Scientific Research (NCSR) "Demokritos" in Athens, Greece. The contests focused on two tasks: text line segmentation and word segmentation in handwritten documents.

### 3.1 ICDAR 2007 Handwriting Segmentation Contest

| Attribute | Details |
|-----------|---------|
| **Organizers** | B. Gatos, A. Antonacopoulos, N. Stamatopoulos |
| **Conference** | ICDAR 2007, Curitiba, Brazil |
| **Dataset** | Two benchmarking datasets: one for text line segmentation, one for word segmentation |
| **Languages** | English, Greek |
| **Evaluation metrics** | Match-based counting: detected entities matched against ground truth entities |
| **Number of methods** | 5 submitted + 2 state-of-the-art methods |

**Key results.** This was the first edition of what would become a long-running series. The contest established the evaluation protocol based on counting matches between detected segments and ground truth, which would be used in all subsequent editions. Seven methods in total were evaluated.

**Reference:** B. Gatos, A. Antonacopoulos, and N. Stamatopoulos, "Handwriting Segmentation Contest," *Proc. ICDAR*, 2007, pp. 1284--1288.

---

### 3.2 ICDAR 2009 Handwriting Segmentation Contest

| Attribute | Details |
|-----------|---------|
| **Organizers** | B. Gatos, N. Stamatopoulos, G. Louloudis (NCSR Demokritos) |
| **Conference** | ICDAR 2009, Barcelona, Spain |
| **Dataset** | ~200 handwritten document images; 4,034 text lines, 29,717 words |
| **Languages** | English, French, German, Greek |
| **Evaluation metrics** | Detection Rate (DR, analogous to Recall), Recognition Accuracy (RA, analogous to Precision), Performance Metric (FM, analogous to F-measure) |
| **Number of methods** | 12 submitted + 2 state-of-the-art algorithms |

**Key results:**

| Rank | Method | Text Line FM | Notes |
|------|--------|-------------|-------|
| 1 | CUBS | FM = 99.53% | Best text line segmentation |
| 2 | ILSP-LWSeg-09 | SM = 96.91% | Best overall (text line + word) |
| 3 | -- | -- | Several methods above 90% |

**Key takeaway.** The expansion to four languages and a substantially larger dataset (200 images) made this the most comprehensive handwriting segmentation benchmark of its time. The high scores achieved by the best methods on text line segmentation suggested that this sub-task was approaching maturity, while word segmentation remained more challenging.

**Reference:** B. Gatos, N. Stamatopoulos, and G. Louloudis, "ICDAR 2009 Handwriting Segmentation Contest," *Proc. ICDAR*, 2009, pp. 1393--1397. Extended version in *IJDAR*, vol. 14, pp. 25--33, 2011.

---

### 3.3 ICFHR 2010 Handwriting Segmentation Contest

| Attribute | Details |
|-----------|---------|
| **Organizers** | B. Gatos, N. Stamatopoulos, G. Louloudis (NCSR Demokritos) |
| **Conference** | ICFHR 2010, Kolkata, India |
| **Dataset** | Two new benchmarking datasets (text line + word segmentation); ICDAR 2009 dataset used as training data |
| **Languages** | English, French, German, Greek |
| **Evaluation metrics** | DR, RA, FM (same framework as 2009) |
| **Number of methods** | 5 research groups, 7 algorithms (two groups submitted two algorithms each) |

**Key results.** Six submissions included both text line and word segmentation algorithms; one submission addressed only text line segmentation. The contest confirmed the trends observed in 2009, with projection-based and smearing-based methods performing well on clean handwriting but struggling with touching or overlapping text lines.

**Reference:** B. Gatos, N. Stamatopoulos, and G. Louloudis, "ICFHR 2010 Handwriting Segmentation Contest," *Proc. ICFHR*, 2010, pp. 737--742.

---

### 3.4 ICDAR 2013 Handwriting Segmentation Contest

| Attribute | Details |
|-----------|---------|
| **Organizers** | N. Stamatopoulos, B. Gatos, G. Louloudis, U. Pal, A. Alaei |
| **Conference** | ICDAR 2013, Washington, DC, USA |
| **Dataset** | New benchmarking datasets; training data from ICDAR 2007, 2009, and ICFHR 2010 contests plus new Bangla documents |
| **Languages** | English, Greek, Bangla |
| **Evaluation metrics** | DR, RA, FM (consistent with previous editions) |
| **Number of methods** | 11 submitted methods |

**Key results.** The inclusion of Bangla (an Indic script) significantly increased the diversity and difficulty of the benchmark. Eleven methods were evaluated, the highest participation in the series. The results showed that methods designed for Latin scripts often struggled with Bangla due to the different writing characteristics (e.g., headline, connected characters).

**Key takeaway.** The progression from 2 languages (2007) to 4 languages (2009--2010) to 3 languages including a non-Latin script (2013) demonstrates the series' systematic expansion of evaluation scope.

**Reference:** N. Stamatopoulos, B. Gatos, G. Louloudis, U. Pal, and A. Alaei, "ICDAR 2013 Handwriting Segmentation Contest," *Proc. ICDAR*, 2013, pp. 1402--1406.

---

### 3.5 Note on ICFHR 2012 and ICFHR 2014

No dedicated handwriting segmentation contest appears to have been organized at ICFHR 2012 or ICFHR 2014. At ICFHR 2014, the competitions focused on keyword spotting (H-KWS 2014), digit string recognition (HDSRC 2014), mathematical expression recognition (CROHME 2014), and document image binarization (H-DIBCO 2014). The handwriting segmentation contest series was held at odd-year ICDAR conferences and selected ICFHR editions.

---

## 4. DIBCO / H-DIBCO Document Image Binarization Competitions (2009--2014)

The Document Image Binarization Competition (DIBCO) and its handwritten variant (H-DIBCO) form a long-running series organized primarily by Ioannis Pratikakis (Democritus University of Thrace), Basilios Gatos (NCSR Demokritos), and Konstantinos Ntirogiannis. While binarization is a preprocessing step rather than layout analysis per se, it is critically relevant: binarization quality directly affects the performance of downstream page segmentation and text line detection methods, particularly on degraded historical documents.

### 4.1 Evaluation Metrics Used Across DIBCO Series

All DIBCO/H-DIBCO competitions used a consistent set of evaluation metrics:

| Metric | Description |
|--------|-------------|
| **F-Measure (FM)** | Harmonic mean of precision and recall at pixel level |
| **pseudo-F-Measure (p-FM)** | F-Measure computed using skeleton-based character representation (introduced in H-DIBCO 2010) |
| **Peak Signal-to-Noise Ratio (PSNR)** | Image quality metric comparing binarized output to ground truth |
| **Negative Rate Metric (NRM)** | Average of false negative and false positive rates |
| **Misclassification Penalty Metric (MPM)** | Penalizes misclassified pixels weighted by distance from boundary |
| **Distance Reciprocal Distortion (DRD)** | Measures visual distortion for binary document images |

The ranking of methods typically used a weighted combination of these metrics.

---

### 4.2 DIBCO 2009 (First Edition)

| Attribute | Details |
|-----------|---------|
| **Organizers** | B. Gatos, K. Ntirogiannis, I. Pratikakis |
| **Conference** | ICDAR 2009, Barcelona, Spain |
| **Dataset** | 10 images (5 machine-printed, 5 handwritten) |
| **Degradations** | Ink bleed-through, page smudges, text stroke fading, background texture, artifacts |
| **Evaluation metrics** | FM, PSNR, NRM, MPM |
| **Number of submissions** | 43 algorithms |

**Key results.** The very first DIBCO attracted remarkable participation (43 submissions), demonstrating strong community interest in binarization benchmarking. The top five algorithms for machine-printed images were identified as algorithms No. 26, 14, 24, 10, and 9a. The winning methods generally combined local adaptive thresholding with contrast enhancement techniques.

**Key takeaway.** DIBCO 2009 established binarization as a formally benchmarked task and created the first standardized dataset with ground truth for this purpose. The large number of submissions (compared to ~5 for page segmentation competitions) reflects the lower barrier to entry for binarization methods.

**Reference:** B. Gatos, K. Ntirogiannis, and I. Pratikakis, "ICDAR 2009 Document Image Binarization Contest (DIBCO 2009)," *Proc. ICDAR*, 2009. Extended version in *IJDAR*, vol. 14, pp. 35--44, 2011.

---

### 4.3 H-DIBCO 2010

| Attribute | Details |
|-----------|---------|
| **Organizers** | I. Pratikakis, B. Gatos, K. Ntirogiannis |
| **Conference** | ICFHR 2010, Kolkata, India |
| **Dataset** | 10 handwritten document images |
| **Focus** | Exclusively handwritten documents |
| **Evaluation metrics** | FM, p-FM (new), PSNR, NRM, MPM, DRD |
| **Number of submissions** | 17 algorithms |

**Key results.** H-DIBCO 2010 introduced the **pseudo-F-Measure (p-FM)**, which evaluates binarization quality using character skeletons rather than raw pixels, providing a more perceptually meaningful evaluation. The local maximum-minimum method was among the top two winners. The introduction of p-FM reflected the insight that pixel-level accuracy does not always correlate with downstream OCR performance.

**Reference:** I. Pratikakis, B. Gatos, and K. Ntirogiannis, "H-DIBCO 2010 -- Handwritten Document Image Binarization Competition," *Proc. ICFHR*, 2010, pp. 727--732.

---

### 4.4 DIBCO 2011

| Attribute | Details |
|-----------|---------|
| **Organizers** | I. Pratikakis, B. Gatos, K. Ntirogiannis |
| **Conference** | ICDAR 2011, Beijing, China |
| **Dataset** | 16 images (8 machine-printed, 8 handwritten) |
| **Evaluation metrics** | FM, p-FM, PSNR, NRM, MPM, DRD |
| **Number of submissions** | 18 algorithms |

**Key results.** The dataset was expanded to 16 images. The competition showed continued improvement in binarization quality, with the best methods achieving F-Measure values above 90%. The B. Su et al. adaptive contrast method (from NUS/I2R, Singapore) was among the top performers, achieving results that would later be reported as 87.8% F-Measure.

**Reference:** I. Pratikakis, B. Gatos, and K. Ntirogiannis, "ICDAR 2011 Document Image Binarization Contest (DIBCO 2011)," *Proc. ICDAR*, 2011, pp. 1506--1510.

---

### 4.5 H-DIBCO 2012

| Attribute | Details |
|-----------|---------|
| **Organizers** | I. Pratikakis, B. Gatos, K. Ntirogiannis |
| **Conference** | ICFHR 2012, Bari, Italy |
| **Dataset** | ~14 handwritten document images |
| **Focus** | Handwritten documents with challenging degradations |
| **Evaluation metrics** | FM, p-FM, PSNR, DRD |
| **Number of submissions** | 24 algorithms |

**Key results.** Participation continued to grow (24 submissions). The winning methods increasingly relied on combinations of multiple binarization cues -- local contrast, edge detection, and background estimation. The competition confirmed that handwritten document binarization remained harder than printed document binarization due to variable stroke width and ink density.

**Reference:** I. Pratikakis, B. Gatos, and K. Ntirogiannis, "ICFHR 2012 Competition on Handwritten Document Image Binarization (H-DIBCO 2012)," *Proc. ICFHR*, 2012, pp. 817--822.

---

### 4.6 DIBCO 2013

| Attribute | Details |
|-----------|---------|
| **Organizers** | I. Pratikakis, B. Gatos, K. Ntirogiannis |
| **Conference** | ICDAR 2013, Washington, DC, USA |
| **Dataset** | 16 images (mixed printed and handwritten) |
| **Evaluation metrics** | FM, p-FM, PSNR, DRD |
| **Number of submissions** | 23 algorithms from 18 research groups |

**Key results.** B. Su et al. (National University of Singapore / Institute for Infocomm Research) won with a method based on local maximum/minimum analysis and local image gradient to obtain local contrast. Their "robust document image binarization technique" combined adaptive contrast mapping, Canny edge detection, and local threshold estimation, achieving accuracies of 93.5% (DIBCO 2009), 87.8% (DIBCO 2011), and 92.03% (H-DIBCO 2010) across multiple benchmarks.

**Reference:** I. Pratikakis, B. Gatos, and K. Ntirogiannis, "ICDAR 2013 Document Image Binarization Contest (DIBCO 2013)," *Proc. ICDAR*, 2013, pp. 1471--1476.

---

### 4.7 H-DIBCO 2014

| Attribute | Details |
|-----------|---------|
| **Organizers** | K. Ntirogiannis, B. Gatos, I. Pratikakis |
| **Conference** | ICFHR 2014, Crete, Greece |
| **Dataset** | 10 handwritten document images with varied degradations |
| **Evaluation metrics** | FM, p-FM, PSNR, DRD |
| **Number of submissions** | ~20 algorithms |

**Key results.** The winner was the method by **Mesquita et al.** from Centro de Informatica, Universidade Federal de Pernambuco, Brazil. The competition continued to show incremental improvements, with the best methods achieving F-Measure values in the low 90s on the challenging handwritten test set.

**Reference:** K. Ntirogiannis, B. Gatos, and I. Pratikakis, "ICFHR 2014 Competition on Handwritten Document Image Binarization (H-DIBCO 2014)," *Proc. ICFHR*, 2014, pp. 809--813.

---

### 4.8 DIBCO Series Summary Table

| Competition | Year | Venue | Images | Type | Submissions | Winner / Top Method |
|-------------|------|-------|--------|------|-------------|-------------------|
| DIBCO 2009 | 2009 | ICDAR | 10 | Printed + HW | 43 | Algorithm No. 26 |
| H-DIBCO 2010 | 2010 | ICFHR | 10 | Handwritten | 17 | Local max-min method |
| DIBCO 2011 | 2011 | ICDAR | 16 | Printed + HW | 18 | B. Su et al. (top tier) |
| H-DIBCO 2012 | 2012 | ICFHR | ~14 | Handwritten | 24 | Multi-cue combination |
| DIBCO 2013 | 2013 | ICDAR | 16 | Printed + HW | 23 | B. Su et al. (NUS) |
| H-DIBCO 2014 | 2014 | ICFHR | 10 | Handwritten | ~20 | Mesquita et al. (UFPE) |

---

## 5. DAS Workshop Competitions and Related Activities

The Document Analysis Systems (DAS) workshop series, held biennially since 1994, has hosted both formal competitions and influential comparative evaluations relevant to layout analysis.

### 5.1 DAS 2006: Performance Comparison of Six Algorithms for Page Segmentation

The most influential DAS contribution to layout analysis benchmarking was the study by **Shafait, Keysers, and Breuel** (DFKI / TU Kaiserslautern), presented at DAS 2006 in Nelson, New Zealand. This was not a formal competition but a systematic comparative evaluation of six classical page segmentation algorithms:

| Algorithm | Type | Approach |
|-----------|------|----------|
| **X-Y Cut** (recursive) | Top-down | Recursive projection-based splitting |
| **Run-Length Smearing (RLSA)** | Bottom-up | Connected component merging via run-length analysis |
| **Whitespace Analysis** | Top-down | Detection and analysis of whitespace rectangles |
| **Constrained Text-Line Finding** | Bottom-up | Text line detection with geometric constraints |
| **Docstrum** | Bottom-up | Nearest-neighbor clustering of connected components |
| **Voronoi Diagram** | Bottom-up | Area Voronoi diagram-based segmentation |

**Key findings:**
- No single algorithm outperformed all others across all document types.
- The three best-performing algorithms were **constrained text-line finding**, **Docstrum**, and the **Voronoi diagram** method.
- Evaluation was performed on a subset of the UW-III dataset with both default and optimized parameters.

This study became one of the most cited benchmarking papers in document layout analysis and informed the design of many subsequent methods and competitions.

**Reference:** F. Shafait, D. Keysers, and T. M. Breuel, "Performance Comparison of Six Algorithms for Page Segmentation," *Proc. DAS*, 2006, pp. 368--379. Extended version in *IEEE Trans. PAMI*, vol. 30, no. 3, pp. 414--431, 2008.

### 5.2 Other DAS Activities

- **DAS 2002 (Princeton):** Early discussions on evaluation methodology for document analysis systems.
- **DAS 2004 (Florence):** Work on ground truth representation and evaluation frameworks.
- **DAS 2008, 2010, 2012, 2014:** While no dedicated page segmentation competitions were held at these workshops, they hosted papers on evaluation methodology, including Lamiroy and Lopresti's work on the DAE platform and end-to-end evaluation.

---

## 6. PRImA-Organized Competitions and Contributions

### 6.1 The PRImA Research Lab

The Pattern Recognition and Image Analysis (PRImA) Research Lab at the University of Salford, led by **Apostolos Antonacopoulos**, has been the primary organizer of ICDAR page segmentation competitions since their inception. Key contributions include:

1. **PRImA Layout Analysis Dataset:** A collection of 305+ contemporary document images (265 magazine pages, 40 technical articles) with detailed ground truth annotations. This dataset has been extended over the years and was used across multiple competition editions. As of recent counts, the dataset contains 1,240 ground-truth images.

2. **PAGE Format (Page Analysis and Ground-truth Elements):** An XML-based representation framework for document page images, developed by Pletschacher and Antonacopoulos (ICPR 2010). PAGE records information on:
   - Image characteristics (borders, geometric distortions, binarization)
   - Layout structure (regions, text lines, words, glyphs)
   - Content and reading order
   - Region types and classification

3. **Scenario-Driven Evaluation Framework:** Developed by Clausner, Pletschacher, and Antonacopoulos (ICDAR 2011), this framework allows configurable error weighting for different application scenarios. It supports five error types:
   - **Merge:** Two or more ground truth regions merged into one detected region
   - **Split:** One ground truth region split into multiple detected regions
   - **Miss:** Ground truth region not detected
   - **Partial miss:** Ground truth region only partially detected
   - **False detection:** Detected region with no corresponding ground truth
   - **Misclassification:** Region correctly segmented but assigned wrong type

### 6.2 Competition Series Overview

PRImA organized or co-organized competitions at ICDAR in 2001, 2003, 2005, 2007, 2009, 2011, 2013, and 2015, with the series continuing as RDCL (Recognition of Documents with Complex Layouts) from 2017 onward. The series has been instrumental in establishing evaluation practices that evolved from simple pixel overlap to sophisticated scenario-driven metrics.

---

## 7. Evolution of Evaluation Metrics

The period 2003--2014 saw a fundamental transformation in how layout analysis methods were evaluated.

### 7.1 Early Period (2003--2005): Pixel-Based and Simple Region Matching

- **Segmentation Metric (SM):** Based on overlap between detected and ground truth regions.
- **Entity Discrimination Metric (EDM):** Measured the ability to distinguish different entity types (text, image, line-art).
- These metrics were simple to compute but failed to capture the nature of errors (e.g., a region that was correctly located but split into two parts received a poor score, even though the content was mostly correct).

### 7.2 Transition Period (2007--2009): Region-Based Matching with Error Classification

- Introduction of explicit error types: merge, split, miss, false alarm.
- Overlap-based matching replaced by interval-based geometric representation.
- The 2009 competition used a significantly more sophisticated evaluation that could distinguish between different failure modes.

### 7.3 Mature Period (2011--2014): Scenario-Driven Evaluation

- **Clausner et al. (2011)** formalized the scenario-driven evaluation framework.
- Error types were assigned configurable weights that could be tuned for different application scenarios.
- For example, in an OCR-focused scenario, miss errors (lost text) might be weighted more heavily than false detection errors (extra non-text regions).
- The framework was validated through the EU IMPACT project and became the standard for all subsequent PRImA-organized competitions.

### 7.4 Binarization Metrics

The DIBCO series maintained a more stable set of metrics throughout:
- **F-Measure** remained the primary metric across all editions.
- **pseudo-F-Measure** (introduced in H-DIBCO 2010) added perceptual relevance by using character skeletons.
- **PSNR** and **DRD** provided complementary views of image quality and visual distortion.

---

## 8. Dataset Evolution

### 8.1 Contemporary Documents

| Period | Dataset | Size | Characteristics |
|--------|---------|------|-----------------|
| 2003 | ICDAR 2003 competition set | ~24 images | First realistic dataset; magazines, technical articles |
| 2005 | Extended ICDAR set | ~35 images | More diverse layouts |
| 2006 | UW-III subset (DAS 2006) | ~100+ images | University of Washington dataset |
| 2007--2009 | PRImA Layout Analysis Dataset | 305 images | 265 magazines, 40 technical articles; comprehensive ground truth |
| 2013+ | Extended PRImA dataset | 1,240+ images | Continuing expansion |

### 8.2 Historical Documents

| Period | Dataset | Source | Characteristics |
|--------|---------|--------|-----------------|
| 2011 | HDLAC dataset | EU IMPACT project | Historical books from European libraries |
| 2013 | HNLA dataset | Europeana Newspapers | Historical newspapers; complex multi-column layouts |

### 8.3 Handwritten Documents

| Period | Dataset | Languages | Images |
|--------|---------|-----------|--------|
| 2007 | HSC 2007 | English, Greek | Small initial set |
| 2009 | HSC 2009 | English, French, German, Greek | ~200 images; 4,034 text lines |
| 2010 | HSC 2010 | English, French, German, Greek | New test set; 2009 data as training |
| 2013 | HSC 2013 | English, Greek, Bangla | Extended with Indic script |

### 8.4 Binarization

| Competition | Images | Type |
|-------------|--------|------|
| DIBCO 2009 | 10 | 5 printed + 5 handwritten |
| H-DIBCO 2010 | 10 | Handwritten only |
| DIBCO 2011 | 16 | 8 printed + 8 handwritten |
| H-DIBCO 2012 | ~14 | Handwritten only |
| DIBCO 2013 | 16 | Printed + handwritten |
| H-DIBCO 2014 | 10 | Handwritten only |
| **Total** | **~76** | Mixed |

---

## 9. Key Organizers and Their Contributions

### 9.1 Apostolos Antonacopoulos (University of Salford, PRImA Lab)

- Organized ICDAR Page Segmentation Competitions from 2001 through 2013 (and beyond to RDCL 2017, 2019).
- Created the PRImA Layout Analysis Dataset, the most widely used benchmark for contemporary document layout analysis.
- Developed the PAGE XML format for ground truth representation.
- Co-developed the scenario-driven evaluation framework.
- Led the EU IMPACT project that produced historical document datasets and evaluation tools.

### 9.2 Basilios Gatos (NCSR Demokritos, Athens)

- Co-organizer of ICDAR Page Segmentation Competitions (from 2005).
- Primary organizer of the Handwriting Segmentation Contest series (from 2007).
- Co-organizer of the DIBCO/H-DIBCO binarization competition series (from 2009).
- Bridged the page segmentation and binarization communities, recognizing the importance of preprocessing for layout analysis.

### 9.3 Ioannis Pratikakis (Democritus University of Thrace)

- Primary organizer of the DIBCO/H-DIBCO series.
- Established standardized binarization evaluation metrics and protocols that became the de facto standard.
- Maintained the DIBCO benchmark datasets, which have been used by hundreds of subsequent studies.

### 9.4 Bart Lamiroy (University of Lorraine / LORIA)

- Contributed to evaluation methodology through the DAE (Document Analysis Evaluation) platform.
- Organized the ICDAR 2011 Contest on "Document Analysis Algorithm Contributions in End-to-End Applications," which evaluated how individual analysis stages (including layout analysis) contribute to overall pipeline performance.
- Developed methods for evaluating binary classifiers without ground truth.
- Co-authored influential work on open architectures for end-to-end document analysis benchmarking.

### 9.5 Additional Contributors

- **Stefan Pletschacher** (University of Salford): Co-developer of PAGE format; co-organizer of PRImA competitions.
- **Christian Clausner** (University of Salford): Developed the scenario-driven evaluation framework; key contributor to later RDCL competitions.
- **Nikolaos Stamatopoulos** (NCSR Demokritos): Co-organizer of handwriting segmentation contests.
- **Konstantinos Ntirogiannis** (Demokritos / Thrace): Co-organizer of DIBCO series.
- **Faisal Shafait** (DFKI): Authored the influential six-algorithm comparison study.
- **Thomas Breuel** (DFKI / Univ. Kaiserslautern): Contributed OCRopus and related evaluation work.

---

## 10. Chronological Summary Table

| Year | Competition | Venue | Domain | Dataset Size | Participants | Winning Method Type |
|------|-------------|-------|--------|-------------|-------------|-------------------|
| 2003 | Page Segmentation | ICDAR | Contemporary docs | ~24 images | 5 | Mixed bottom-up/top-down |
| 2005 | Page Segmentation | ICDAR | Contemporary docs | ~35 images | 4 | Bottom-up CC analysis |
| 2006 | Six-Algorithm Comparison | DAS | Contemporary docs | UW-III subset | 6 (evaluated) | Constrained text-line / Docstrum / Voronoi |
| 2007 | Page Segmentation | ICDAR | Contemporary docs | PRImA subset | 3 | -- |
| 2007 | Handwriting Segmentation | ICDAR | Handwritten (EN, EL) | Small set | 7 | Projection-based |
| 2009 | Page Segmentation | ICDAR | Contemporary docs | PRImA dataset | 9 (total) | DSPH |
| 2009 | Handwriting Segmentation | ICDAR | Handwritten (4 lang.) | ~200 images | 14 | CUBS (text line) |
| 2009 | DIBCO | ICDAR | Printed + HW | 10 images | 43 | Adaptive local thresholding |
| 2010 | H-DIBCO | ICFHR | Handwritten | 10 images | 17 | Local max-min |
| 2010 | Handwriting Segmentation | ICFHR | Handwritten (4 lang.) | New test set | 7 | -- |
| 2011 | HDLAC | ICDAR/HIP | Historical docs | IMPACT dataset | 5 | CC-based bottom-up |
| 2011 | DIBCO | ICDAR | Printed + HW | 16 images | 18 | Adaptive contrast (Su et al.) |
| 2011 | End-to-End (Lamiroy) | ICDAR | Pipeline eval. | -- | -- | Pipeline-based |
| 2012 | H-DIBCO | ICFHR | Handwritten | ~14 images | 24 | Multi-cue combination |
| 2013 | HNLA | ICDAR/HIP | Historical newspapers | Europeana set | 7 | ~80--85% accuracy |
| 2013 | Handwriting Segmentation | ICDAR | Handwritten (3 lang.) | New set + Bangla | 11 | -- |
| 2013 | DIBCO | ICDAR | Printed + HW | 16 images | 23 | Su et al. (NUS) |
| 2014 | H-DIBCO | ICFHR | Handwritten | 10 images | ~20 | Mesquita et al. (UFPE) |

---

## 11. Discussion and Observations

### 11.1 Participation Trends

Binarization competitions consistently attracted far more participants (17--43 submissions) than page segmentation competitions (3--9 submissions). This is likely because binarization methods are simpler to implement and evaluate, require less complex output representations, and have a lower barrier to entry. Page segmentation, by contrast, requires solving multiple sub-problems (region detection, classification, and ordering) simultaneously.

### 11.2 Method Convergence

By 2011--2013, the dominant paradigm for page segmentation had converged toward **bottom-up connected component analysis** followed by **geometric grouping and classification**. Methods differed primarily in their grouping heuristics and feature sets. For binarization, the dominant paradigm was **adaptive local thresholding** combined with **contrast enhancement** and **edge detection**.

### 11.3 The Historical Document Turn

The shift from contemporary to historical documents (2011--2013) exposed significant weaknesses in existing methods. Historical documents present challenges not found in contemporary publications: degradation, irregular layouts, non-standard fonts, noise from aging, and complex structures (e.g., marginalia, annotations, multi-article newspaper pages). This motivated a new wave of research that would eventually lead to deep learning approaches.

### 11.4 Evaluation as a Driver of Progress

The increasingly sophisticated evaluation metrics developed by PRImA (from simple pixel overlap in 2003 to scenario-driven evaluation in 2011) served not only to rank methods but also to provide diagnostic information about failure modes. This diagnostic capability was arguably as important as the ranking itself, as it guided researchers toward specific areas of improvement.

### 11.5 Limitations of the Competition Paradigm

Several limitations of the 2003--2014 competition paradigm should be noted:
- **Small datasets:** Most competitions used fewer than 50 images, raising questions about statistical significance.
- **Offline evaluation:** All competitions were offline, meaning methods could be tuned to the test set over multiple submissions.
- **Limited diversity:** Contemporary document competitions focused heavily on Western European magazines and technical articles.
- **No end-to-end evaluation:** With the exception of Lamiroy's ICDAR 2011 contest, most competitions evaluated individual pipeline stages in isolation.

---

## 12. Conclusions

The document analysis competitions of 2003--2014 established the evaluation infrastructure that the field continues to build upon. The ICDAR Page Segmentation series, the Handwriting Segmentation Contests, and the DIBCO/H-DIBCO series collectively created standardized datasets, evaluation protocols, and competitive benchmarks that enabled objective comparison of methods and drove incremental progress in classical document analysis. The transition from contemporary to historical documents in 2011--2013 set the stage for the deep learning revolution that would transform the field from 2015 onward.

---

## References

1. A. Antonacopoulos and D. Bridson, "ICDAR 2003 Page Segmentation Competition," *Proc. ICDAR*, 2003.
2. A. Antonacopoulos, D. Bridson, and B. Gatos, "Page Segmentation Competition," *Proc. ICDAR*, 2005.
3. A. Antonacopoulos, D. Bridson, and B. Gatos, "Page Segmentation Competition," *Proc. ICDAR*, 2007.
4. A. Antonacopoulos, S. Pletschacher, D. Bridson, and C. Papadopoulos, "ICDAR 2009 Page Segmentation Competition," *Proc. ICDAR*, 2009.
5. A. Antonacopoulos, C. Clausner, C. Papadopoulos, and S. Pletschacher, "Historical Document Layout Analysis Competition," *Proc. ICDAR/HIP*, 2011.
6. A. Antonacopoulos, C. Clausner, C. Papadopoulos, and S. Pletschacher, "ICDAR 2013 Competition on Historical Newspaper Layout Analysis (HNLA 2013)," *Proc. ICDAR*, 2013.
7. B. Gatos, A. Antonacopoulos, and N. Stamatopoulos, "Handwriting Segmentation Contest," *Proc. ICDAR*, 2007.
8. B. Gatos, N. Stamatopoulos, and G. Louloudis, "ICDAR 2009 Handwriting Segmentation Contest," *Proc. ICDAR*, 2009.
9. B. Gatos, N. Stamatopoulos, and G. Louloudis, "ICFHR 2010 Handwriting Segmentation Contest," *Proc. ICFHR*, 2010.
10. N. Stamatopoulos, B. Gatos, G. Louloudis, U. Pal, and A. Alaei, "ICDAR 2013 Handwriting Segmentation Contest," *Proc. ICDAR*, 2013.
11. B. Gatos, K. Ntirogiannis, and I. Pratikakis, "ICDAR 2009 Document Image Binarization Contest (DIBCO 2009)," *Proc. ICDAR*, 2009.
12. I. Pratikakis, B. Gatos, and K. Ntirogiannis, "H-DIBCO 2010 -- Handwritten Document Image Binarization Competition," *Proc. ICFHR*, 2010.
13. I. Pratikakis, B. Gatos, and K. Ntirogiannis, "ICDAR 2011 Document Image Binarization Contest (DIBCO 2011)," *Proc. ICDAR*, 2011.
14. I. Pratikakis, B. Gatos, and K. Ntirogiannis, "ICFHR 2012 Competition on Handwritten Document Image Binarization (H-DIBCO 2012)," *Proc. ICFHR*, 2012.
15. I. Pratikakis, B. Gatos, and K. Ntirogiannis, "ICDAR 2013 Document Image Binarization Contest (DIBCO 2013)," *Proc. ICDAR*, 2013.
16. K. Ntirogiannis, B. Gatos, and I. Pratikakis, "ICFHR 2014 Competition on Handwritten Document Image Binarization (H-DIBCO 2014)," *Proc. ICFHR*, 2014.
17. F. Shafait, D. Keysers, and T. M. Breuel, "Performance Comparison of Six Algorithms for Page Segmentation," *Proc. DAS*, 2006.
18. F. Shafait, D. Keysers, and T. M. Breuel, "Performance Evaluation and Benchmarking of Six-Page Segmentation Algorithms," *IEEE Trans. PAMI*, vol. 30, no. 3, 2008.
19. C. Clausner, S. Pletschacher, and A. Antonacopoulos, "Scenario Driven In-Depth Performance Evaluation of Document Layout Analysis Methods," *Proc. ICDAR*, 2011.
20. S. Pletschacher and A. Antonacopoulos, "The PAGE (Page Analysis and Ground-truth Elements) Format Framework," *Proc. ICPR*, 2010.
21. A. Antonacopoulos, D. Bridson, C. Papadopoulos, and S. Pletschacher, "A Realistic Dataset for Performance Evaluation of Document Layout Analysis," *Proc. ICDAR*, 2009.
22. B. Lamiroy, D. Lopresti, and T. Sun, "Document Analysis Algorithm Contributions in End-to-End Applications: Report on the ICDAR 2011 Contest," *Proc. ICDAR*, 2011.
23. B. Su, S. Lu, and C. L. Tan, "Robust Document Image Binarization Technique for Degraded Document Images," *IEEE Trans. Image Processing*, vol. 22, no. 4, pp. 1408--1417, 2013.
