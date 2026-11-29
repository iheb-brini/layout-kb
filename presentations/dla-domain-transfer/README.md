# Domain transfer in layout analysis (slide deck)

**Deck:** https://claude.ai/artifact/Ro4hSBVEcNqdMkZgu4d63S — claude.ai Slides artifact, 21 slides,
16:9, downloadable as PowerPoint or PDF from the deck’s Share menu. Private to the owner until shared.
**Built:** 2026-11-29.

## Purpose

The slide version of the research in [`research/domain-transfer/`](../../research/domain-transfer/report.md):
what happens to layout analysis when the documents change, and what helps. One chart or table per
finding, with the paper and table it comes from in the footer of each slide.

It uses the same look as the historical-documents deck (`presentations/dla-historical/`): IBM Plex,
ink on paper, two accents. Here the accents carry one meaning on every slide: **blue = in-domain or
easier case, orange = cross-domain or harder case**.

It follows the knowledge base’s rules (`HANDOVER.md` §7). Every number on a slide is in the research
sections with its source and location; numbers are as reported by their authors, except the DocLayNet
and cBAD runs marked “our run”, which were measured on the DGX (`runs/20261128-*`). It writes no
cards, leads or results.

## Outline

Full slide-by-slide plan: [outline.md](outline.md). Numbers and their sources: [sources.md](sources.md).

1. The question, how to read the numbers, six findings
2. Historical ↔ modern ↔ industrial: cross-dataset drops, neighbouring domains, labels, our own runs
3. Printed ↔ handwritten: cBAD simple against complex, what the metric hides
4. Languages and scripts: detection across languages, boxes against reading
5. Layout structure: reading order by column count, page types and tables
6. Degradation: what breaks a detector, whether restoration helps
7. What helps, tools, gaps, how the numbers were checked, sources

## Folder

| Path | Content |
| --- | --- |
| `project/deck.json`, `project/deck.css`, `project/slides/*.html` | The deck’s source, as published to the artifact |
| `figures/*.png` | The six charts on the slides (uploaded to the artifact as assets) |
| `figures/src/make_charts.py` | Draws the six charts as SVG from the numbers in `sources.md` |
| `figures/src/render.sh` | Renders an SVG to PNG at 2× with headless Chrome and the IBM Plex fonts |

To change a chart: edit its numbers in `make_charts.py`, run it, render the SVG with `render.sh`,
upload the PNG as an asset, and update the `src` on its slide.

## Images

All six images are charts drawn for this deck from numbers in the cited tables. No figure, page image
or photograph from a paper or dataset is reproduced, so there is no image licence to track.

| File | Slide | What it shows | Numbers from |
| --- | --- | --- | --- |
| `chart-cross-dataset.png` | 5 | mAP on the training dataset against another dataset, six pairs | Pfitzmann 2022 Tab. 5; Cheng 2023 App. C Tabs. 5–6 |
| `chart-cbad-tracks.png` | 9 | cBAD 2017 baseline F, simple against complex track, five systems | Grüning 2019 Tab. 4.3; Diem 2017 Tabs. I–II; Monnier 2020 Tabs. I–II; our Kraken run |
| `chart-languages.png` | 11 | IndicDLP mAP, trained on the test language against another language | Nath 2025 Tab. 5 |
| `chart-boxes-vs-reading.png` | 12 | MinerU-2.5 layout PageIoU and end-to-end score for four languages | Li 2026 (MDPBench) Tabs. 2 and 4 |
| `chart-reading-order.png` | 13 | Reading-order BLEU-4, single-column against three-column pages | Liu 2025 Tab. 5 |
| `chart-degradation.png` | 15 | DINO mAP at severity 1 and 3 for nine perturbations, against clean | Chen 2024 (RoDLA) Tab. 11 |

## Known limits

- An independent pass re-opened the papers for 12 headline claims (11 confirmed, 1 corrected) and for
  15 sampled references. The other numbers rest on one reading of each paper
  (`research/domain-transfer/verification.md`).
- Some papers were read from their abstract only; each section’s reference list says which.
- Rows from different papers are not one experiment: detectors, splits, class mappings and metrics
  differ. Each chart compares numbers inside one paper, except slide 9, which sets five systems on
  the same benchmark side by side.
- The chart on slide 9 rounds F-values to three decimals; the exact values are in `sources.md`.
