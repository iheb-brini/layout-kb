# Domain transfer in layout analysis (slide deck)

**Deck:** https://claude.ai/artifact/Ro4hSBVEcNqdMkZgu4d63S — claude.ai Slides artifact, 43 slides,
16:9, downloadable as PowerPoint or PDF from the deck’s Share menu. Private to the owner until shared.
**Built:** 2026-11-29 (21 slides of numbers; then 17 slides of pages, methods and credits; then 5 slides of our own DGX results).

## Purpose

The slide version of the research in [`research/domain-transfer/`](../../research/domain-transfer/report.md):
what happens to layout analysis when the documents change, and what helps. Each section shows example
pages, then one chart or table per finding, then the methods and architectures behind the fixes. The
paper and table behind each number, and the credit for each image, are in the footer of the slide.

It uses the same look as the historical-documents deck (`presentations/dla-historical/`): IBM Plex,
ink on paper, two accents. Here the accents carry one meaning on every slide: **blue = in-domain or
easier case, orange = cross-domain or harder case**.

It follows the knowledge base’s rules (`HANDOVER.md` §7). Every number on a slide is in
[sources.md](sources.md) with its source and location; numbers are as reported by their authors,
except the numbers marked “our run”, which were measured on the DGX (`runs/2026112*`: DocLayNet
detectors, Kraken on cBAD 2017 and DIVA-HisDB, detectors on HORAE-LSv2 and TextBite, Table Transformer on GloSAT,
PaddleOCR-VL on OmniDocBench, reading order on TextBite and OCR-D). It writes no cards, leads or results.

## Outline

Full slide-by-slide plan: [outline.md](outline.md). Numbers and their sources: [sources.md](sources.md).

1. The question, how to read the numbers, six findings
2. Historical ↔ modern ↔ industrial: example pages, cross-dataset drops, neighbouring domains, labels,
   our own runs, synthetic pre-training, adaptation without labels
3. Printed ↔ handwritten: cBAD pages, simple against complex, two architectures, what the metric hides,
   a model that transfers without target training
4. Languages and scripts: example pages, detection across languages, boxes against reading, Arabic
   reading order
5. Layout structure: newspaper and table pages, reading order by column count, reading-order methods,
   page types, table annotation
6. Degradation: recaptured pages, what breaks a detector, synthetic damage, whether restoration helps,
   training on warped pages, enhancement
7. What helps, tools, gaps, how the numbers were checked, sources, image credits

## Folder

| Path | Content |
| --- | --- |
| `project/deck.json`, `project/deck.css`, `project/slides/*.html` | The deck’s source, as published to the artifact |
| `figures/chart-*.png` | The ten charts (uploaded to the artifact as assets) |
| `figures/*.png`, `figures/*.jpg` (other) | The 33 page images and paper figures on the slides, plus the uncropped IndicDLP figure |
| `figures/FIGURE_RULES.md` | Which licences allow an image to be reproduced, and how to fetch one |
| `figures/manifest-*.md` | For each gathered image: source, licence and the URL where it was read, credit line, changes made. Also fact sheets for figures that could not be reused |
| `figures/src/make_charts.py` | Draws the ten charts as SVG from the numbers in `sources.md` |
| `figures/src/render.sh` | Renders an SVG to PNG at 2× with headless Chrome and the IBM Plex fonts |

To change a chart: edit its numbers in `make_charts.py`, run it, render the SVG with `render.sh`,
upload the PNG as an asset, and update the `src` on its slide.

## Images

### Charts (drawn for this deck)

| File | Slide | What it shows | Numbers from |
| --- | --- | --- | --- |
| `chart-cross-dataset.png` | 7 | mAP on the training dataset against another dataset, six pairs | Pfitzmann 2022 Tab. 5; Cheng 2023 App. C Tabs. 5–6 |
| `chart-cbad-tracks.png` | 15 | cBAD 2017 baseline F, simple against complex track, five systems | Grüning 2019 Tab. 4.3; Diem 2017 Tabs. I–II; Monnier 2020 Tabs. I–II; our Kraken run |
| `chart-languages.png` | 21 | IndicDLP mAP, trained on the test language against another language | Nath 2025 Tab. 5 |
| `chart-boxes-vs-reading.png` | 22 | MinerU-2.5 layout PageIoU and end-to-end score for four languages | Li 2026 (MDPBench) Tabs. 2 and 4 |
| `chart-reading-order.png` | 25 | Reading-order BLEU-4, single-column against three-column pages | Liu 2025 Tab. 5 |
| `chart-degradation.png` | 33 | DINO mAP at severity 1 and 3 for nine perturbations, against clean | Chen 2024 (RoDLA) Tab. 11 |
| `chart-historical-fewshot.png` | 11 | mAP on HORAE-LSv2 and TextBite: released detectors, then DocLayout-YOLO fine-tuned on 10, 50 and all training pages | Our runs, experiment E-B7-03 (`runs/2026112*-experimenter-*-horae-lsv2-*`, `*-textbite-*`) |
| `chart-parser-by-source.png` | 29 | Layout mAP of PP-DocLayoutV2 on OmniDocBench v1.5 by page source | Our run, experiment E-B6-01 (`runs/20261128-experimenter-paddleocrvl-omnidocbench`) |
| `chart-diva-fewshot.png` | 18 | Kraken baseline F on three DIVA-HisDB manuscripts: default model, then fine-tuned on 3, 10 and 20 pages | Our runs, experiment E-B7-04 (`runs/20261129-experimenter-e-b7-04-*`) |
| `chart-order-printed-handwritten.png` | 27 | Kendall tau of three ordering rules on TextBite, printed against handwritten pages | Our run, experiment E-B4-03 (`runs/20261129-experimenter-reading-order-historical`) |

### Pages and figures reproduced from datasets and papers

Only images whose licence allows reuse with attribution were copied (`figures/FIGURE_RULES.md`).
Each licence was read on 2026-11-29 by the agent that gathered the image; the URL is in the manifest
named in the last column. “Overlay drawn” means the dataset’s own ground truth was drawn on the page
for this deck. ⚑ marks a point to know before sharing the deck; the flags are explained below the table.

| File | Slide | Credit line | Licence | Manifest |
| --- | --- | --- | --- | --- |
| `doclaynet-financial-gt.png`, `doclaynet-scientific-gt.png`, `doclaynet-patent-gt.png`, `doclaynet-manual-gt.png` | 5 | Pages and labels: DocLayNet (Pfitzmann et al., KDD 2022). Boxes drawn for this deck | CDLA-Permissive-1.0 ⚑1 | domains |
| `publaynet-pmc3976938-p3-gt.png` | 6 | Page: Ohki & Shinogami, Int. J. Otolaryngol. 2014, as distributed in PubLayNet (Zhong et al., ICDAR 2019). Boxes drawn for this deck | Page CC BY 3.0; labels CDLA-Permissive-1.0 | domains |
| `d4la-budget-gt.jpg` | 6 | D4LA test page (Da et al., ICCV 2023); scan from RVL-CDIP. Ground-truth boxes drawn for this deck | Apache-2.0 ⚑1 | domains |
| `layoutparser-fig4-historical-japanese.jpg` | 6 | Figure 4 of Shen et al., LayoutParser, arXiv 2103.15348 | CC BY 4.0 ⚑1 | domains |
| `doclayout-yolo-2026-fig2-mesh-candidate-bestfit.png`, `doclayout-yolo-2026-fig3-synthetic-pages.png` | 12 | Figures 2 and 3 of Zhao et al., arXiv 2610.28171 (Figure 3 cropped from the PDF) | CC BY 4.0 | domains |
| `cbad2017-bentham-simple-gt.jpg`, `cbad2017-bentham-complex-gt.jpg` | 14 | cBAD 2017 dataset (Diem, Kleber, Fiel, Grüning, Gatos), Zenodo 10.5281/zenodo.1491441; overlay drawn | CC BY-SA 4.0 ⚑2 | lines |
| `cbad2017-abp-kraken-vs-gt.jpg` | 14 | Page: cBAD 2017 (Diem et al.); baselines: our run of Kraken 7.2 (red) against ground truth (blue) | CC BY-SA 4.0 ⚑2 | lines |
| `arunet-stage1.png` | 16 | Redrawn from Grüning et al. 2019, Figs. 3.2–3.4 | Drawn for this project | lines |
| `orli-fig1-architecture.png` | 16 | Kiessling 2026, Fig. 1, HAL hal-05641347 | CC BY 4.0 ⚑3 | lines |
| `fest-fig5-top3-qualitative.jpg` | 19 | Zottin et al., FEST (ICDAR 2025), arXiv 2509.12965, Fig. 5; manuscripts BnF/Gallica | CC BY 4.0 ⚑1 | lines |
| `indicdlp-fig1-top-two-rows.jpg` (crop of `indicdlp-fig1-domains-scripts.jpg`) | 20 | IndicDLP (Nath, Kukkala, Khapra, Sarvadevabhatla, ICDAR 2025), Fig. 1, top half, from the official repository github.com/AI4Bharat/IndicDLP | MIT ⚑3 | scripts-structure |
| `badam-beinecke-gt.jpg` | 20 | BADAM (Kiessling, Stökl Ben Ezra, Miller 2019); overlay drawn | CC BY-SA 4.0 ⚑2 ⚑4 | scripts-structure |
| `vmlmoc-page.jpg` | 20 | VML-MOC (Kurar Barakat, Cohen, El-Sana, Rabaev 2019) | CC BY 4.0 ⚑4 | scripts-structure |
| `mdpbench-fig7-arabic-reading-order.png` | 23 | Li et al., MDPBench, arXiv 2603.28130, Fig. 7 | CC BY 4.0 ⚑1 | scripts-structure |
| `chronicling-germany-fig5-ood-gt-pred.jpg` | 24 | Schultze et al., Chronicling Germany, arXiv 2401.16845, Fig. 5 (two panels placed side by side) | CC BY 4.0 | scripts-structure |
| `glosat-rainfall-page-cells-gt.jpg` | 24 | GloSAT Historical Measurement Table Dataset, © 2021 University of Southampton; Ziomek and Middleton, HIP 2021; doi 10.5281/zenodo.5363457; overlay drawn | BSD-3-Clause-Attribution ⚑5 | scripts-structure |
| `layoutreader-fig3-architecture.png`, `layoutreader-fig2-readingbank-pipeline.png` | 26 | Wang, Xu, Cui, Shang, Wei, LayoutReader, EMNLP 2021 (ACL Anthology 2021.emnlp-main.389), Figs. 3 and 2 | CC BY 4.0 ⚑3 | scripts-structure |
| `pubtables1m-fig4-object-classes.jpg` | 30 | Smock, Pesala, Abraham, PubTables-1M, CVPR 2022, arXiv 2110.00061, Fig. 4 | CC BY 4.0 | scripts-structure |
| `smock2023-fig2-icdar2013-columns.jpg` | 30 | Smock, Pesala, Abraham, ICDAR 2023, arXiv 2303.00716, Fig. 2 (two sub-figures stacked) | CC BY 4.0 | scripts-structure |
| `real5-fig1-samples.jpg` | 32 | Zhou et al., Real5-OmniDocBench, arXiv 2603.04205, Fig. 1 | CC BY 4.0 ⚑1 | degradation |
| `docptbench-fig6-layout-three-conditions.jpg` | 32 | Du et al., DocPTBench, arXiv 2511.18434, Fig. 6 (top two rows) | CC BY 4.0 ⚑1 | degradation |
| `augraphy-fig1-clean-vs-augmented.png` | 34 | Groleau et al., Augraphy, arXiv 2208.14558, Fig. 1 (right two panels) | CC BY 4.0 | degradation |
| `sdadds-guelma-hw12-binary-gt-vs-degraded.jpg` | 34 | Kefali et al., SDADDS-Guelma, Zenodo doi 10.5281/zenodo.10896124 (two images placed side by side) | CC BY 4.0 | degradation |
| `rtdoclayout-fig3-augmentation.png`, `rtdoclayout-fig2-architecture.png` | 36 | Cui et al., RT-DocLayout, arXiv 2606.23344, Figs. 3 and 2 | CC BY 4.0 | degradation |
| `docentr-fig1-architecture.png`, `docentr-fig2-degraded-vs-binarised.jpg` | 37 | Souibgui et al., DocEnTr, ICPR 2022, arXiv 2201.10252, Figs. 1 and 2 (ground-truth panel left out) | CC BY 4.0 ⚑1 | degradation |

### Licence flags

1. **Third-party pages inside licensed material.** Dataset pages and the pages shown inside paper
   figures are documents their authors did not write (a company report, a patent, a manual,
   tobacco-litigation scans, library manuscripts, OmniDocBench pages, a DIBCO crop). The licence
   recorded is the one the dataset or paper states; the page itself keeps its holder’s terms.
2. **Share-alike.** cBAD 2017 and BADAM are CC BY-SA 4.0. The overlays drawn on them are
   adaptations, so those images are shared under the same licence.
3. **Two copies with different licences.** Three figures were taken from an openly licensed copy
   because the arXiv copy is not reusable: IndicDLP Fig. 1 from the authors’ MIT repository (arXiv:
   CC BY-NC-SA), LayoutReader Figs. 2 and 3 from the ACL Anthology (arXiv: CC BY-NC-SA), Orli Fig. 1
   from the HAL deposit (arXiv: non-exclusive licence). Credit the copy named in the table.
4. **Not re-read on 2026-11-29.** The BADAM and VML-MOC credits were copied from
   `presentations/dla-historical/README.md`. The BADAM paper says CC BY-SA 2.0; its Zenodo record and
   licence file say 4.0.
5. **GloSAT.** The licence asks for an acknowledgement of the University of Southampton and a
   citation of Ziomek and Middleton, HIP 2021. Both are in the slide footer.

### Drawn instead of copied

Where a paper’s figure is under the arXiv non-exclusive licence, an NC or ND licence, or publisher
copyright, it was not copied. The method was drawn for this deck from the paper’s text: the two
adaptation pipelines on slide 13 (Tewes 2025; Li 2020), the XY-Cut++ pipeline on slide 26 (Liu 2025)
and the ARU-Net diagram on slide 16 (redrawn for the historical deck). The step lists they were
drawn from are the fact sheets in `figures/manifest-*.md`.

No page is shown for M6Doc (CC BY-NC-ND), HJDataset (images not released), OmniDocBench layout types
or RoDLA’s perturbation grid, for the same reason.

## Known limits

- An independent pass re-opened the papers for 12 headline claims (11 confirmed, 1 corrected) and for
  15 sampled references. The other numbers rest on one reading of each paper
  (`research/domain-transfer/verification.md`).
- The figure slides add numbers that are not in the research sections: page and baseline counts, the
  Li 2020 adaptation results, the PERO training-set size and the XY-Cut++ steps. They come from the
  fact sheets written by the agents that gathered the figures and were read once. They are marked in
  `sources.md`.
- The licences were read by those agents, not by a person. Check the flagged rows before sharing the
  deck outside the group.
- Our own runs use class mappings we wrote (DocLayNet and PP-DocLayoutV2 labels onto HORAE-LSv2,
  TextBite and OmniDocBench classes). The scores depend on them; the mapping files are in the run
  folders. The fine-tuning curves have three draws at 10 and 50 pages (3 pages on DIVA-HisDB) and one
  run at the other sizes. None of these results is in `results/results.csv` yet.
- The reading-order run gives the methods the ground-truth boxes, so detection errors are excluded.
  PaddleOCR-VL is scored only on the 54% of ground-truth boxes that match one of its blocks, on 153
  pages; LayoutReader was not run, and cBAD 2019 has no reading-order ground truth. Why the rule
  ranking differs between TextBite and OCR-D was not checked.
- The DIVA-HisDB line scores count every predicted baseline against ground truth that holds main-text
  lines only. Scores restricted to the main-text region are higher and are in `sources.md`.
- Some papers were read from their abstract only; each section’s reference list says which.
- Rows from different papers are not one experiment: detectors, splits, class mappings and metrics
  differ. Each chart compares numbers inside one paper, except slide 15, which sets five systems on
  the same benchmark side by side.
- The chart on slide 15 rounds F-values to three decimals; the exact values are in `sources.md`.
- The synthetic-pre-training slide shows figures from the 2026 DocLayout-YOLO paper beside numbers
  from the 2024 paper that introduced the method.
