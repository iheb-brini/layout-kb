# 20261217-experimenter-label-noise-summary

E-B8-03 summary over all four noise levels: p = 0, 0.10, 0.20 and 0.40. The p = 0.40 run was paused after epoch 11
of 15 at 19:37 (owner put E-B8-03 to todo) and resumed from its epoch-11 checkpoint at 22:35 on GPU 4, when the
owner said "use 4,5 for another experiment too ... take a short one from the TODO". It finished all 15 epochs at
23:01 and was scored at 23:06. Tables: `table.md`. Plot: `map_vs_p.png`. Raw numbers: `summary.json`. Rebuilt with
`DAY=20261217 bash run.sh summary` in `experiments/E-B8-03`.

## Findings (four levels, one seed each)

- **Label noise up to 20% costs little.** DocLayNet test mAP falls from 64.34 (clean) to 63.25 at p = 0.10
  (-1.09) and to 62.25 at p = 0.20 (-2.09). That is about 0.1 mAP per percentage point of corrupted boxes, close to
  linear. AP50 drops less (-0.45, -1.57) than AP75 (-1.89, -2.55): the jitter third of the noise mainly costs tight
  localisation. The model still learns the clean signal when every fifth box is wrong.
- **At 40% noise the loss is still moderate and close to linear.** Test mAP is 59.67 at p = 0.40 (-4.67; AP50
  -4.04, AP75 -5.05). The slope from 0.20 to 0.40 is about 0.13 mAP per point, a little steeper than the 0.10 per
  point below 0.20, so there is at most a mild acceleration and no collapse. Two in five boxes wrong costs less than
  half of what using 9% of the data costs (below).
- **The rare classes suffer most: Footnote and Title.** At p = 0.20, Footnote loses 7.0 AP (45.1 to 38.1, -15%),
  Title 3.6 (-6%) and List-item 3.5. Text, Caption, Formula and Page-footer move by about 1 point or less, which is
  within what one seed can show (Caption even rises 1.4 at p = 0.10). The noise model explains the pattern: relabel
  targets are uniform over classes, so every class receives about the same *number* of wrong boxes. For the two
  rarest classes that is a flood. At p = 0.20, 57% of the training boxes labelled Footnote and 62% of those labelled
  Title are relabelled boxes from other classes, against 1% for Text and 4% for List-item (`noise_counts.json`).
  Footnote, the class with the lowest clean AP, degrades the most. Title holds up better than its 62% wrong share
  suggests. At p = 0.40 the pattern sharpens: Footnote loses 16.0 AP (45.1 to 29.1, -35%), and 77% of its training
  boxes are relabels from other classes (Title 79%, Text 2%). Title loses only 4.7 (-7%) despite the larger wrong
  share, while Page-header (-6.5), Picture (-5.0) and Table (-4.9) come next; Text, List-item and Section-header
  lose under 2.
- **Using 9% of the data costs far more than 20% noise.** Same recipe and 15 epochs: the clean 9% run reaches
  64.34 mAP against 74.49 for the full train set (E-B2-04, r-0487), -10.15 mAP (AP50 -7.83). Rare classes lose the
  most again: Footnote -23.9, Title -15.3, Caption -11.1. Text loses only -4.5. In this regime, 20% label noise costs
  about a fifth of what dropping 91% of the pages costs, and 40% noise less than half. Part of the 10-point gap is schedule, not data: 15 epochs
  of 6,244 pages are about 1,470 optimizer steps, against about 14,500 on the full set.
- **Validation is unstable in mid-training at this data size.** Val-1000 mAP swings within a run (the clean run:
  49 at epoch 3, 4 at epoch 4, 55 at epoch 5, 25 and 12 at epochs 7 and 8). It settles from epoch 10 as the LR
  decays, and all four runs pick their last epoch as best. An fp32 CPU re-check of the clean run's epoch-7 weights
  gave 17.4 mAP on 200 val pages, so the dips are real and not an fp16 artefact. The likely cause is that the EMA has
  too few updates to smooth the weights (see the run notes). Because the final epochs are stable, the test numbers
  are not affected by a lucky checkpoint pick. Still, with one seed per level, differences below about 1 mAP overall
  or about 2 AP per class should not be read as effects.

## Cost

| run | GPU | train GPU-h | test prediction + scoring |
| --- | --- | ---: | ---: |
| p = 0 | 1 | 1.521 | 337 s |
| p = 0.10 | 3 | 1.529 | 341 s |
| p = 0.20 | 4 | 1.538 | 331 s |
| p = 0.40 (epochs 1-11 on GPU 1, resumed for 12-15 on GPU 4) | 1, 4 | 1.579 | 338 s |
| failed launches (AMP-check crash, batch 24 and 20 OOM; all under 2 min each) | 1 | ~0.05 | - |

Total about 6.2 GPU-h, plus about 0.4 GPU-h of prediction. The p = 0.40 resume needed a re-stream of the
DocLayNet subset from Drive (21 min, CPU) because the local copy had been deleted at the pause. Each full run is about 1.5 GPU-h, well under the
6 GPU-h cap, so no epoch cut was needed.
