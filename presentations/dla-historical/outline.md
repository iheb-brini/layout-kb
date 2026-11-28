# Outline

27 slides, 16:9. Each slide: what it shows, its figure, and the key numbers. Speaker notes are one or
two lines in each slide file (`project/slides/<id>.html`, the `<aside>`). Sources per slide are in
[sources.md](sources.md).

| # | id | Title on the slide | Figure | Content |
| --- | --- | --- | --- | --- |
| 1 | cover | Layout analysis of historical documents | cBAD 2019 page with ground truth drawn | Scope and reading rules (numbers as reported; “redrawn” marks our diagrams) |
| 2 | hard | Glosses, curved lines, slanted words, text in diagrams | 4 pages: DIVA-HisDB CSG18, VML-MOC, BADAM, kraken Fig. 2a | Survey list of difficulties (Likforman-Sulem 2007) |
| 3 | targets | Three targets, one file format: PAGE XML | PAGE XML tree; P2PaLA Fig. 2 | Pixel classes, baselines, line shapes; TextRegion types |
| 4 | data-regions | Region datasets: few pages, many classes, strong imbalance | DIVA-HisDB page + GT, U-DIADS-Bib Fig. 3, HORAE Fig. 6, HJDataset hierarchy as text | Size, period, classes, splits, licence; one reported baseline each |
| 5 | data-lines | Line datasets: baselines from archives, masks from manuscripts | cBAD 2017 Bentham page + GT | Table of cBAD 2017/2019, BADAM, VML-MOC, VML-AHTE, U-DIADS-TL; cBAD metric |
| 6 | classical | Four ways to find lines without learning | Schematic panel (drawn): projection, Hough, seam carving, A* | One line per method |
| 7 | classical-numbers | Strong on their own data, never on a shared benchmark | Table | Reported numbers; survey quote; GPI (no NN) 4th in FEST |
| 8 | dhsegment | A ResNet-50 encoder, an upsampling decoder, then simple rules | dhSegment architecture (redrawn, Fig. 2) | Input, size, post-processing, cBAD and DIVA-HisDB scores |
| 9 | arunet | Attention picks the right scale for each pixel | ARU-Net stage I (redrawn, Figs. 3.2–3.4) | Input, net, training, cBAD scores |
| 10 | arunet-stage2 | From a baseline map to polylines: a graph, not a threshold | 5-step pipeline boxes | Tab. 4.3 architecture comparison; +0.014 F from stage II |
| 11 | docufcn | Dilated convolutions instead of a big encoder | Doc-UFCN (redrawn, Fig. 2c) | 4.1M params, speed, pixel F1 |
| 12 | p2pala | Zones and baselines from one network | P2PaLA Fig. 1 | M-net / A-net, two tasks, stage 2, cBAD and Bozen |
| 13 | kraken | Decode at low resolution, sweep the page with LSTMs | kraken Fig. 1 | Network, start/end separators, vectorisation, cBAD 2019 and BADAM |
| 14 | pixel-vs-object | The best pixel score had the worst line detection | Chart (drawn) from Boillet 2022 Tabs. 4–5 | ARU-Net pixel F1 0.90 vs AP@0.5 0.34 |
| 15 | maskrcnn | One mask per line, overlaps allowed | Pipeline boxes (from Sec. 3) | AP@0.5 table; DRoSB 0.96; CER 4.2 %; HOME caveat |
| 16 | dit | Self-supervised on 42M pages, tested on archival tables | DiT pre-training and detection (redrawn, Figs. 2–3) | cTDaR archival F1@0.9 and wF1 |
| 17 | layoutlmv3 | Text + layout + image, but the text channel barely helped | LayoutLMv3 as boxes (redrawn, Fig. 3) | Commentaries mAP vs YOLOv5; words blanked .38 → .37 |
| 18 | hisam | SAM adapted to text: strokes, words, lines, paragraphs | Hi-SAM (redrawn, Figs. 2–3) | Trainable params, HierText scores, no historical test; CHSAM note |
| 19 | seghist | Vertical Chinese lines: stretch the kernel, add layout tokens | SegHist Fig. 2 | TKS, LEM, IEDP; CHDAC, MTHv2, HDRC |
| 20 | seamformer | Palm leaves: a ViT draws scribbles, seams draw the polygons | SeamFormer (redrawn, Figs. 2–4) | IoU on 5 palm-leaf sets vs Palmira |
| 21 | linetr | Lines as DETR queries: one model for five scripts | LineTR (redrawn, Figs. 3–7) | IoU on 5 seen and 3 zero-shot sets vs Palmira |
| 22 | fest | Three training pages per manuscript, eleven teams | FEST Fig. 1; chart (drawn) of Tab. 2 | Data split, ranking metric, 11 teams |
| 23 | sterzinger | A small U-Net++ and a loss that punishes merged lines | Connectivity-loss schematic (drawn) | U-DIADS-TL and DIVA-HisDB with 3 pages |
| 24 | tools | Five tools, all reading and writing PAGE XML | OCR4all Fig. 2 | kraken/eScriptorium, Transkribus, Laypa, LAREX, OCR4all |
| 25 | results | cBAD 2017: complex pages cost 0.06–0.19 F | Dumbbell chart (drawn) | DIVA-HisDB and cBAD 2019 tables, secondary values marked † |
| 26 | open-problems | Where the reported numbers stop | 6 cards | Marginalia, complex pages, scripts, label cost, metrics, comparability |
| 27 | credits | Every image, its source and licence | Table | Licence flags |

## Sections in the deck index

intro (1–3) · data (4–5) · classical (6–7) · pixel (8–13) · instance (14–15) · transformers (16–21) · lowlabel (22–23) · practice (24–27).

## Left out, and why

- **Docstrum (O’Gorman 1993)**, **Saabni & El-Sana 2011**, **Saabni, Asi, El-Sana 2014**, **Kise et al. 1998**,
  **Louloudis et al. 2008/2009**: paywalled, no open copy found; methods not described from abstracts.
- **CHSAM**: a scene-text method, paywalled.
- **Laypa paper (HIP 2023)**: ACM returned 403; only the repository README is used.
- **cBAD 2019 and ICDAR 2017 DIVA-HisDB competition papers**: paywalled; their numbers appear only
  as reprinted in other open papers, marked † on slide 25.
- **Mask R-CNN on HJDataset or DIVA-HisDB beyond Fizaine et al.**: Droby et al. 2022 (Signals, CC BY)
  could not be opened (MDPI 403).
- **Figures under CC BY-NC-SA** (DiT, LayoutLMv3, Sterzinger et al., IPOL Voronoi re-implementation):
  not reproduced; redrawn or charted from numbers instead.
