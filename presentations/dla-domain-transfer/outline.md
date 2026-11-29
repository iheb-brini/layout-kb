# Outline

43 slides, 16:9. Each slide: what it shows, its figure, and the key numbers. Speaker notes are one or
two lines in each slide file (`project/slides/<id>.html`, the `<aside>`). Sources per slide are in
[sources.md](sources.md). Image credits and licences are in [README.md](README.md).

| # | id | Title on the slide | Figure | Content |
| --- | --- | --- | --- | --- |
| 1 | cover | When the documents change | Three before → after number pairs | Scope; numbers as reported; one paper, one model, one metric per pair |
| 2 | axes | Five ways the documents change | 6 cards | The five axes with what changes in each, and the reference count per section |
| 3 | reading | Every pair comes from one paper, one model, one metric | Flow: train on A → test on A → test on B → drop | Blue = in-domain, orange = cross-domain; three reading rules |
| 4 | answer | Six findings | 6 cards | One line and one number per finding |
| 5 | pages-modern | One dataset, four kinds of page | Four DocLayNet test pages with ground truth | Financial, scientific, patent, manual; same 11 labels; 84.32 → 18.72 between two categories |
| 6 | pages-three-worlds | Three kinds of page, three label vocabularies | PubLayNet page, D4LA page, historical Japanese page | Class lists of 5, 11, 27 and 74; captions as text; a budget sheet as lists |
| 7 | cross-dataset | Unseen datasets cost most of the score | Dumbbell chart, six dataset pairs | PubLayNet-trained models lose 63–82 points; mixed datasets lose 2–19 on PubLayNet |
| 8 | categories | Even a neighbouring domain costs 7 to 72 points | Table, 7 rows | DocLayNet categories, HJDataset page types and years, German newspapers, PubLayNet on historical books |
| 9 | labels | The label set alone moves the score | Three number pairs | 11 against 5 classes (72 → 78); page-wise split (72 → 84); heron on filtered pages (.699 → .776); per-class transfer |
| 10 | measured | Our runs land within 1.4 points of the printed numbers | Table, 4 rows | DocLayout-YOLO val and test, Docling heron, Aryn Deformable DETR on DocLayNet |
| 11 | historical-measured | Modern detectors score 6 to 12 mAP on historical pages | Line chart, two datasets | Our run E-B7-03: released detectors 6.5–12.0 and 8.1–10.6; fine-tuned on 10, 50 and all pages (31, 47, 60 and 26, 41, 62) |
| 12 | synthetic-pretraining | One fix: pre-train on synthetic pages | DocLayout-YOLO Figs. 2 and 3 | Mesh-candidate BestFit; DocSynth-300K; 76.7 → 79.3 after fine-tuning |
| 13 | adaptation-methods | Adapting a detector without target labels | Two drawn pipelines | Source-free teacher–student (36.15 → 40.36, oracle 70.85); adversarial alignment (64.9 → 70.7, oracle 86.1) |
| 14 | pages-cbad | Simple and complex pages in cBAD 2017 | Three pages with baselines | Simple track, complex track, and a printed form with our Kraken run against ground truth |
| 15 | handwriting | Complex handwriting costs every line detector | Dumbbell chart, five systems | cBAD 2017 simple against complex; docExtractor trained on synthetic print; our Kraken run and its caveat |
| 16 | line-architectures | Two ways to find text lines | ARU-Net (redrawn), Orli Fig. 1 | Pixel labelling then grouping, against one curve per step in reading order |
| 17 | conventions | A model can score AP 0.06 and still read the page best | Two number pairs | Doc-UFCN on ScribbleLens: AP against CER; mixed training (PERO, Orli); three-page fix |
| 18 | diva-measured | Ten labelled pages lift Kraken from .51–.72 to .94–.99 | Line chart, three manuscripts; table | Our run E-B7-04: Kraken on DIVA-HisDB with 0, 3, 10 and 20 pages; U-Net and Kraken region mean IU |
| 19 | fest-pero | A model that never trained on these pages won | FEST Fig. 5 | PERO Line IU 0.961 without target training; 683 training pages of print and handwriting |
| 20 | pages-scripts | Other scripts, other layouts | IndicDLP pages, BADAM page, VML-MOC page | Indic scripts in six domains; slanted and curved Arabic lines |
| 21 | languages | One language does not transfer, even within a script | Dumbbell chart, six language pairs | IndicDLP: 0.21–0.31 mAP lost; same script helps little; all-language training wins |
| 22 | boxes-reading | Boxes survive a new script; reading does not | Bar chart, four languages | MinerU-2.5 PageIoU against end-to-end; LayoutXLM against XLM-R |
| 23 | arabic-order | Parsers read two-column Arabic left to right | MDPBench Fig. 7 | Two parsers start with the left column |
| 24 | pages-newspaper-table | Dense newspapers and handwritten tables | Chronicling Germany Fig. 5, GloSAT page | Out-of-distribution newspaper; tables found (0.98) but cells not (0.39) |
| 25 | reading-order | Reading order breaks as columns are added | Dumbbell chart, three methods; table | BLEU-4 single against three columns; VLM edit distance by layout |
| 26 | order-methods | Learned order against rule-based order | LayoutReader Figs. 3 and 2; drawn XY-Cut++ pipeline | 500,000 Word pages; 0.988 → 0.595; XY-Cut++ 0.967 against 0.702 |
| 27 | order-measured | Every ordering rule does worse on handwritten pages | Bar chart, three rules | Our run E-B4-03: Kendall tau on TextBite, printed against handwritten; the rule ranking flips on OCR-D DTA (0.886, 0.883, 0.853); PaddleOCR-VL 0.987 on matched blocks |
| 28 | page-types | Newspapers are hardest; tables lose exact structure | Table, 7 rows | Page types (OmniDocBench, ICDAR 2023, Newspaper Navigator); table structure and rotation; GloSAT |
| 29 | parser-measured | One layout model: 70 on reports, 37 on notes | Bar chart, nine page sources | Our run E-B6-01: PP-DocLayoutV2 on OmniDocBench v1.5 by source; reading-order edit 0.046 against 0.043 printed |
| 30 | table-labels | Table datasets annotate the same structure differently | PubTables-1M Fig. 4, Smock 2023 Fig. 2 | Object classes; a corrected column annotation; 0.787 / 0.417 / 0.810 exact match |
| 31 | tables-measured | Released table models miss half of GloSAT’s tables | Table, 5 rows | Our run E-B5-03: Table Transformer released against fine-tuned (33.37 → 96.64 mAP; GriTS topology 0.587 → 0.900) |
| 32 | pages-captured | The same page, scanned, photographed and unwarped | Real5 Fig. 1, DocPTBench Fig. 6 | Five recapture conditions; layout regions before and after unwarping |
| 33 | degradation | Mild damage barely matters; severe damage breaks it | Dumbbell chart, nine perturbations | DINO on RoDLA at severity 1 and 3; PureDocBench synthetic against real |
| 34 | synthetic-damage | Degraded pages can be generated from clean ones | Augraphy Fig. 1, SDADDS-Guelma page pair | No layout experiment in the Augraphy paper; no controlled study on historical lines |
| 35 | restoration | Restoration is not a safe default | Three number pairs | Rectifier hurts (68.8 → 41.2); unwarping helps on photos (29.0 → 8.30); training augmentation (77.55 → 91.66) |
| 36 | robust-detector | Train on warped pages and skip the rectifier | RT-DocLayout Figs. 3 and 2 | Augmentation 77.55 → 91.66 on skew; clean unchanged; DocLayout-YOLO 48.74 |
| 37 | enhancement | Enhancement is scored on pixels, not on layout | DocEnTr Figs. 1 and 2 | No before-and-after layout study; DIBCO benchmarks only |
| 38 | what-helps | A few labelled target pages recover the most | Table, 6 rows | Six kinds of fix with before and after |
| 39 | tools | Tools for measuring and reducing the gap | Table, 9 rows | Tool, purpose, licence as stated |
| 40 | gaps | Five things no paper found has measured | 6 cards | Five gaps, each with the planned experiment that covers it |
| 41 | checked | What stands behind this deck, and what does not | Three numbers | 95 references; 11 of 12 claims confirmed; 15 of 15 identifiers resolve; limits |
| 42 | sources | Papers behind the numbers | Two tables | 23 papers with arXiv ids; nine more in the footer |
| 43 | credits | Where the pictures come from | Two tables | 24 image sources with their licences; two licence flags |

## Sections in the deck index

intro (1–4) · domains (5–13) · handwriting (14–19) · scripts (20–23) ·
structure (24–31) · degradation (32–37) · practice (38–43).

## Kinds of slide

- **Pages** (5, 6, 14, 20, 24, 32): example pages from the datasets, with ground truth drawn where it was available.
- **Numbers from papers** (the original 21 slides): one chart or table per finding.
- **Our own runs** (10, 11, 18, 27, 29, 31, and the Kraken rows on 14, 15): measured on the DGX, from the `runs/` folder.
- **Methods and architectures** (12, 13, 16, 19, 23, 26, 30, 34, 36, 37): figures from openly licensed papers, or pipelines drawn for this deck where the paper’s figure is not reusable.
