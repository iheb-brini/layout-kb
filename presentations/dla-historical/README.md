# Layout analysis of historical documents (slide deck)

**Deck:** https://claude.ai/artifact/MzpxNuGxTockZEZxg8KM5U — claude.ai Slides artifact, 27 slides,
16:9, downloadable as PowerPoint or PDF from the deck’s Share menu. Private to the owner until shared.
**Built:** 2026-11-28.

## Purpose

A visual, technical companion to the general history deck
(https://claude.ai/artifact/WjvRPFD4jx6qUgbJKR7Hry): the harder side of layout analysis, on
historical pages. Each key method gets its architecture or pipeline, inputs and outputs, training
data, and the metric and dataset it reports. Commentary is kept to short speaker notes.

It follows the knowledge base’s rules (`HANDOVER.md` §7): every fact on a slide comes from a primary
source that was opened, ids were confirmed through the arXiv API, Crossref or OpenAlex, and numbers
are as reported by their authors (not reproduced). `legacy/` was used only to find what to look up;
the legacy errors found are listed at the end of [sources.md](sources.md). It writes no cards, leads
or results.

## Outline

Full slide-by-slide plan: [outline.md](outline.md). Facts and their locations: [sources.md](sources.md).

1. Why historical pages are hard · what gets annotated (PAGE XML)
2. Region datasets (DIVA-HisDB, U-DIADS-Bib, HORAE, HJDataset) · line datasets (cBAD 2017/2019, BADAM, VML-MOC, VML-AHTE, U-DIADS-TL)
3. Classical: projection profiles, Hough, seam carving, A* — schematic and reported numbers
4. Pixel labelling: dhSegment, ARU-Net (stage I and II), Doc-UFCN, P2PaLA, kraken
5. Instances: pixel vs object metrics (Boillet 2022), Mask R-CNN vs U-Nets (Fizaine 2024)
6. Transformers and foundation models: DiT, LayoutLMv3 on commentaries, Hi-SAM, SegHist, SeamFormer, LineTR
7. Few labels: FEST 2025, Sterzinger et al. 2025
8. Tools, results side by side (cBAD, DIVA-HisDB), open problems, credits

## Folder

| Path | Content |
| --- | --- |
| `project/deck.json`, `project/deck.css`, `project/slides/*.html` | The deck’s source, as published to the artifact |
| `figures/*.png, *.jpg` | Every image used on the slides (uploaded to the artifact as assets) |
| `figures/src/*.svg` | Sources of the redrawn diagrams |
| `figures/src/make_classical.py`, `make_charts.py` | Generate the classical schematic and the three charts |

Diagrams were rendered to PNG at 2× with headless Chrome and IBM Plex fonts. To change one: edit its
SVG (or the script), render, upload the PNG as an asset, and update the `src` on its slide.

## Image credits

Every image on the slides, with its licence. “Drawn” = made for this deck; “redrawn” = drawn for this
deck after the cited figure, because the figure’s licence does not allow reuse or it was illegible at
slide size.

| File | Slide | What it shows | Source | Licence · credit |
| --- | --- | --- | --- | --- |
| `cbad2019-cpas1207-gt.jpg` | 1 | cBAD 2019 page cPAS-1207, baselines and regions drawn from its PAGE XML | Zenodo 10.5281/zenodo.3568023 | CC BY 4.0 · cBAD 2019 dataset (Diem, Kleber, Sablatnig, Gatos); overlay drawn |
| `divahisdb-csg18-page.jpg` | 2 | St. Gallen Cod. Sang. 18, p. 116 (left half of the sample) | Zenodo 10.5281/zenodo.19127869 (DIVA-HisDB) | CC BY 4.0 per the 2026 record ⚑ · DIVA-HisDB, Simistira et al. 2016; image e-codices |
| `vmlmoc-page.jpg` | 2 | VML-MOC training page 2 | Zenodo 10.5281/zenodo.3559101 | CC BY 4.0 · Kurar Barakat, Cohen, El-Sana, Rabaev 2019 |
| `badam-beinecke-gt.jpg` | 2 | Beinecke arabic_mss_suppl_210, baselines drawn from its PAGE XML | Zenodo 10.5281/zenodo.3274428 | CC BY-SA 4.0 ⚑ · BADAM (Kiessling, Stökl Ben Ezra, Miller 2019); overlay drawn |
| `kraken-kiessling2020-fig2a.jpg` | 2 | Baselines with start/end markers on an Arabic diagram page | Kiessling, ICFHR 2020, Fig. 2a, HAL hal-04442992 | CC BY 4.0 |
| `p2pala-fig2.jpg` | 3 | Page, zone map, baseline map | Quirós, arXiv 1806.08852, Fig. 2 | CC BY 4.0 |
| `divahisdb-cb55-page-gt.jpg` | 4 | Cod. Bodmer 55, p. 67v, beside its colourised pixel ground truth | Zenodo 10.5281/zenodo.19127869 | CC BY 4.0 per the 2026 record ⚑ · image e-codices; GT colourised |
| `udiadsbib-fig3.jpg` | 4 | Four Bible pages over their 6-class masks | Zottin et al., arXiv 2401.08425, Fig. 3 | CC BY 4.0 · pages BnF/Gallica |
| `horae-fig6.jpg` | 4 | Books of hours, ground-truth boxes vs dhSegment | Boillet et al., HIP 2019, Fig. 6, HAL hal-02343254 | CC BY 4.0 (HAL deposit) ⚑ |
| `cbad2017-bentham-gt.jpg` | 5 | Bentham page 008_029_001, 173 baselines and region drawn from its PAGE XML | Zenodo 10.5281/zenodo.1491441 | CC BY-SA 4.0 · cBAD 2017 (Diem et al.); overlay drawn |
| `classical.png` | 6 | Projection, Hough, seam carving, A* | drawn from Arivazhagan 2007, Louloudis thesis, Arvanitopoulos 2014, Surinta 2014 | drawn (synthetic handwriting) |
| `dhsegment-arch.png` | 8 | dhSegment architecture | redrawn from dhSegment Fig. 2 (arXiv 1804.10371) | redrawn |
| `arunet-stage1.png` | 9 | ARU-Net stage I | redrawn from Grüning et al. Figs. 3.2–3.4 (arXiv non-exclusive licence) | redrawn |
| `docufcn.png` | 11 | Doc-UFCN | redrawn from Boillet et al. 2020 Fig. 2c (arXiv non-exclusive licence) | redrawn |
| `p2pala-fig1.png` | 12 | P2PaLA two-stage pipeline | Quirós, arXiv 1806.08852, Fig. 1 | CC BY 4.0 |
| `kraken-kiessling2020-fig1.png` | 13 | kraken segmentation network | Kiessling, ICFHR 2020, Fig. 1, HAL hal-04442992 | CC BY 4.0 |
| `chart-pixel-vs-object.png` | 14 | Pixel F1 vs AP@0.5 | drawn from Boillet et al. 2022 Tabs. 4–5 | drawn |
| `dit.png` | 16 | DiT pre-training and detection | redrawn from Li et al. Figs. 2–3 (CC BY-NC-SA) | redrawn |
| `hisam.png` | 18 | Hi-SAM | redrawn from Ye et al. Figs. 2–3 (arXiv non-exclusive licence) | redrawn |
| `seghist-fig2.jpg` | 19 | SegHist training and inference | Hu et al., arXiv 2406.15485, Fig. 2 | CC BY 4.0 · page images CHDAC (dataset licence not checked) ⚑ |
| `seamformer.png` | 20 | SeamFormer stages I and II | redrawn from Vadlamudi et al. Figs. 2–4 (no open licence) | redrawn |
| `linetr.png` | 21 | LineTR | redrawn from Agrawal et al. Figs. 3–7 (no open licence) | redrawn |
| `fest-fig1.jpg` | 22 | U-DIADS-TL pages and line ground truth | Zottin et al., arXiv 2509.12965, Fig. 1 | CC BY 4.0 · manuscripts BnF/Gallica |
| `chart-fest.png` | 22 | FEST Line IU per team | drawn from FEST Tab. 2 | drawn |
| `connectivity.png` | 23 | False merge vs false split under the connectivity loss | drawn from Sterzinger et al. Sec. 3.2 | drawn |
| `ocr4all-fig2.png` | 24 | OCR4all workflow | Reul et al., Appl. Sci. 9(22):4853, 2019, Fig. 2 | CC BY 4.0 |
| `chart-cbad2017.png` | 25 | cBAD 2017 F, simple vs complex | drawn from cBAD 2017 Tabs. I–II and each method’s paper | drawn |

Slides 10, 15 and 17 use pipeline boxes written in the slide itself (from ARU-Net Sec. 3.3, Fizaine
Sec. 3, LayoutLMv3 Fig. 3).

### Licence flags (⚑)

- **DIVA-HisDB:** the Zenodo record 10.5281/zenodo.19127869 (2026, by the dataset authors) says CC BY 4.0,
  but the original 2016 terms say “freely available for non-commercial research purposes”, and the
  e-codices images carried a non-commercial licence. Used here under the record’s CC BY 4.0 with
  source citation; if the deck is used commercially, replace the two DIVA-HisDB images.
- **BADAM:** the paper says CC BY-SA 2.0; the Zenodo record and the LICENSE file in the archive say
  CC BY-SA 4.0. 4.0 is used.
- **HORAE Fig. 6:** the HAL deposit is CC BY 4.0; the arXiv copy (non-exclusive) and ACM version are
  not. Credited to the HAL deposit.
- **Pages inside paper figures** (U-DIADS-Bib, FEST: BnF/Gallica; SegHist: CHDAC) keep their holders’
  terms; the figures are reused under the papers’ CC BY licence with the holder named.
- No CC BY-NC figure is reproduced. DiT, LayoutLMv3 and Sterzinger et al. (CC BY-NC-SA) were
  redrawn or charted from their numbers.

## Needs the owner’s copy

These could not be opened (paywalled, no open copy found, or blocked); nothing on the slides
describes their method from an abstract.

| Paper | Identifier | Why it matters |
| --- | --- | --- |
| O’Gorman, “The document spectrum for page layout analysis”, IEEE TPAMI 15(11), 1993 | doi 10.1109/34.244677 | Docstrum diagram for the classical slide |
| Saabni & El-Sana, “Language-Independent Text Lines Extraction Using Seam Carving”, ICDAR 2011 | doi 10.1109/ICDAR.2011.119 | original seam-carving line method |
| Saabni, Asi, El-Sana, “Text line extraction for historical document images”, Pattern Recognition Letters 35, 2014 | doi 10.1016/j.patrec.2013.07.007 | seam carving on historical pages |
| Louloudis, Gatos, Pratikakis, Halatsis, “Text line detection in handwritten documents”, Pattern Recognition 41(12), 2008 | doi 10.1016/j.patcog.2008.05.011 | Hough accumulator parameters |
| Kise, Sato, Iwata, “Segmentation of Page Images Using the Area Voronoi Diagram”, CVIU 70(3), 1998 | doi 10.1006/cviu.1998.0684 | Voronoi method (an open IPOL re-implementation exists, CC BY-NC-SA) |
| Diem, Kleber, Sablatnig, Gatos, “cBAD: ICDAR2019 Competition on Baseline Detection”, ICDAR 2019 | doi 10.1109/ICDAR.2019.00240 | winners and scores first-hand |
| Simistira et al., “ICDAR2017 Competition on Layout Analysis for Challenging Medieval Manuscripts” | doi 10.1109/ICDAR.2017.223 | DIVA-HisDB competition results first-hand |
| Kahle et al., “Transkribus – A Service Platform…”, ICDAR 2017 | doi 10.1109/ICDAR.2017.307 | Transkribus layout analysis as published |
| Klut, van Koert, Sluijter, “Laypa…”, HIP 2023 | doi 10.1145/3604951.3605520 | Laypa architecture and scores (ACM returned 403) |
| Zhang, Zhang, Yin, “CHSAM…”, ICDAR 2025 | doi 10.1007/978-3-032-04624-6_10 | SAM-based method (scene text) |
| Droby et al., “Text Line Extraction in Historical Documents Using Mask R-CNN”, Signals 3(3), 2022 | doi 10.3390/signals3030032 | open access (CC BY) but MDPI blocked automated access; a second Mask R-CNN study |

## Known inconsistencies in the sources

- U-DIADS-TL size: 84 images, 15 test pages per manuscript (FEST, dataset site) vs 105 images and 22
  test pages (Sterzinger et al. Sec. 4.1); the slides say so where both are used.
- Fizaine et al.: the HOME column compares U-Nets on HOME-NACR (copied from Boillet 2022) with Mask
  R-CNN on HOME-Alcar; text and Table 1 disagree on Mask R-CNN cBAD pixel F1 (0.73 vs 0.76).
- SegHist on MTHv2: 97.87 F is below DTDT* (Swin backbone) at 97.90 in the same table.
- SeamFormer Table 2 seems to swap HD95 and AvgHD relative to Table 1 (not used on the slides).
- cBAD 2017 page count: 2,035 (competition paper, Zenodo archive) vs 2,036 (READ-BAD paper).
