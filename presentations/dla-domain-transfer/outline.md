# Outline

21 slides, 16:9. Each slide: what it shows, its figure, and the key numbers. Speaker notes are one or
two lines in each slide file (`project/slides/<id>.html`, the `<aside>`). Sources per slide are in
[sources.md](sources.md).

| # | id | Title on the slide | Figure | Content |
| --- | --- | --- | --- | --- |
| 1 | cover | When the documents change | Three before → after number pairs | Scope; numbers as reported; one paper, one model, one metric per pair |
| 2 | axes | Five ways the documents change | 6 cards | The five axes with what changes in each, and the reference count per section |
| 3 | reading | Every pair comes from one paper, one model, one metric | Flow: train on A → test on A → test on B → drop | Blue = in-domain, orange = cross-domain; three reading rules |
| 4 | answer | Six findings | 6 cards | One line and one number per finding |
| 5 | cross-dataset | Unseen datasets cost most of the score | Dumbbell chart, six dataset pairs | PubLayNet-trained models lose 63–82 points; mixed datasets lose 2–19 on PubLayNet |
| 6 | categories | Even a neighbouring domain costs 7 to 72 points | Table, 7 rows | DocLayNet categories, HJDataset page types and years, German newspapers, PubLayNet on historical books |
| 7 | labels | The label set alone moves the score | Three number pairs | 11 against 5 classes (72 → 78); page-wise split (72 → 84); heron on filtered pages (.699 → .776); per-class transfer |
| 8 | measured | Our runs land within 1.4 points of the printed numbers | Table, 4 rows | DocLayout-YOLO val and test, Docling heron, Aryn Deformable DETR on DocLayNet |
| 9 | handwriting | Complex handwriting costs every line detector | Dumbbell chart, five systems | cBAD 2017 simple against complex; docExtractor trained on synthetic print; our Kraken run and its caveat |
| 10 | conventions | A model can score AP 0.06 and still read the page best | Two number pairs | Doc-UFCN on ScribbleLens: AP against CER; mixed training (PERO, Orli); three-page fix |
| 11 | languages | One language does not transfer, even within a script | Dumbbell chart, six language pairs | IndicDLP: 0.21–0.31 mAP lost; same script helps little; all-language training wins |
| 12 | boxes-reading | Boxes survive a new script; reading does not | Bar chart, four languages | MinerU-2.5 PageIoU against end-to-end; LayoutXLM against XLM-R |
| 13 | reading-order | Reading order breaks as columns are added | Dumbbell chart, three methods; table | BLEU-4 single against three columns; VLM edit distance by layout |
| 14 | page-types | Newspapers are hardest; tables lose exact structure | Table, 7 rows | Page types (OmniDocBench, ICDAR 2023, Newspaper Navigator); table structure and rotation; GloSAT |
| 15 | degradation | Mild damage barely matters; severe damage breaks it | Dumbbell chart, nine perturbations | DINO on RoDLA at severity 1 and 3; PureDocBench synthetic against real |
| 16 | restoration | Restoration is not a safe default | Three number pairs | Rectifier hurts (68.8 → 41.2); unwarping helps on photos (29.0 → 8.30); training augmentation (77.55 → 91.66) |
| 17 | what-helps | A few labelled target pages recover the most | Table, 6 rows | Six kinds of fix with before and after |
| 18 | tools | Tools for measuring and reducing the gap | Table, 9 rows | Tool, purpose, licence as stated |
| 19 | gaps | Five things no paper found has measured | 6 cards | Five gaps, each with the planned experiment that covers it |
| 20 | checked | What stands behind this deck, and what does not | Three numbers | 95 references; 11 of 12 claims confirmed; 15 of 15 identifiers resolve; limits |
| 21 | sources | Papers behind the numbers | Two tables | 23 papers with arXiv ids; five more in the footer |

## Sections in the deck index

intro (1–4) · domains (5–8) · handwriting (9–10) · scripts (11–12) · structure (13–14) ·
degradation (15–16) · practice (17–21).
