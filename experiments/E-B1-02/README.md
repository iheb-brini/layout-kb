# E-B1-02: how COCO mAP reacts to controlled errors

**Question:** how does COCO mAP react to box jitter, missing classes, class remapping and area ranges?

Row `E-B1-02` in `resources/experiments.csv`. The DocLayNet validation ground truth (6,489 pages, 99,816 boxes, pages of 1025 x 1025 px) is copied, damaged in a known way and scored against itself. No detector and no image is involved. CPU only.

## Run

```bash
export KB_ROOT=... DATA_ROOT=...
python $KB_ROOT/scripts/drive_catalog.py get ds-doclaynet   # only COCO/val.json is used
JOBS=8 bash run.sh                                          # python3 needs numpy and pycocotools
```

33 minutes with 8 processes on a heavily loaded machine.

## Conditions (`perturb.py`)

- `jitter-px-S`: each of the 4 edges moves by independent Gaussian noise, SD S px. `jitter-rel-S`: SD is S times the box side.
- `pad-px-S`: every side grown (or shrunk, negative S) by exactly S px.
- `dropclass-X`: no predictions for class X. `miss-Q`: a random share Q of all boxes is missing.
- `gt-without-Title`: Title boxes removed from the ground truth only.
- `remap-*`: the class label of predictions is changed, the ground truth is not.
- `extra-*`: one wrong box added per true box (shifted by half its size, IoU 1/3), scored below, among or above the true boxes. `duplicate-*`: an exact second copy of each box.
- `base`: an imperfect detector: 3 px edge noise, 5 % of boxes missing, 5 % with a uniformly drawn wrong class. `base-merge5` / `base-merge1`: the same predictions with the classes of both sides merged (our own 5-class map, or one class). `base-scale*`: all coordinates of both sides multiplied.
- Scores are random unless stated, so they say nothing about box quality. `jitter-px-3-scoreiou` uses the true IoU as the score.
- The extra and duplicate box conditions are not in the original question; they were added because they cost little.

## Results (2026-12-16)

Full table and per-class AP: `runs/20261216-experimenter-coco-map-behaviour-doclaynet-val/table.md`.

| Condition | mAP | AP50 | Small | Medium | Large |
| --- | ---: | ---: | ---: | ---: | ---: |
| unchanged copy | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| edges off by 1 px (SD) | 81.7 | 99.4 | 63.9 | 77.2 | 94.0 |
| 2 px | 63.3 | 95.4 | 32.2 | 54.8 | 83.9 |
| 3 px | 49.6 | 84.1 | 13.0 | 37.6 | 74.4 |
| 5 px | 33.7 | 61.8 | 2.7 | 18.4 | 57.0 |
| edges off by 2 % of the side | 90.0 | 100.0 | 91.2 | 90.2 | 90.1 |
| 5 % | 70.5 | 100.0 | 71.3 | 70.6 | 70.8 |
| 2 px too large on every side | 62.6 | 99.0 | 36.8 | 55.6 | 81.5 |
| 2 px too small on every side | 51.3 | 93.9 | 16.2 | 41.7 | 81.2 |
| 10 % of boxes missing | 89.3 | 89.3 | 90.5 | 89.3 | 89.8 |

1. **A few pixels cost a lot.** 38 % of the boxes are under 15 px tall. 3 px of edge noise leaves Table at 92.9 and Page-footer at 15.8. With noise relative to the box size, all classes score the same, so the class gap comes from box height alone.
2. **Box convention matters.** Boxes that are exactly 2 px too large on each side lose 37 points of mAP but 1 point of AP50. Two datasets or tools that draw tight and loose boxes cannot be compared on mAP.
3. **Classes count equally, whatever their size.** Dropping Title (299 boxes) and dropping Text (49,186 boxes) both cost 9.1 points, one eleventh.
4. **Label mismatches cost a whole class, not a share of boxes.** Title predicted as Section-header: -9.2. Header and footer swapped: -18.2. Class ids off by one: mAP 0.
5. **A class missing from the ground truth is skipped.** With Title removed from the ground truth only, 299 wrong Title boxes cost nothing (100.0).
6. **The class list changes the score.** The same imperfect predictions score 35.4 with 11 classes, 49.5 with 5 and 43.3 with 1. Results with different class maps are not comparable.
7. **Small/medium/large depend on the pixel size of the page.** Scaling all coordinates by 2 leaves mAP at 35.4, but small falls from 6.8 to 2.0 and large from 47.8 to 40.4, because boxes change group.
8. **AP small is noisy here.** Over 3 seeds of the 3 px noise it is 13.0, 17.5 and 12.9, while mAP stays within 49.4-49.7. Title, Picture, Formula and Footnote have 2, 5, 10 and 13 small boxes but are 4 of the 10 classes averaged; they explain 3.9 of the 4.5 points between the first two seeds.
9. **Ranking matters.** Doubling the number of boxes with wrong ones costs nothing when they rank last (100.0) and half the score when they are mixed in (50.9). With the same 3 px boxes, scores equal to the true IoU give 62.3 instead of 49.6.

## What we should do with this

- Always report AP50 next to mAP: a large gap between them points to box tightness, not to missed regions.
- Report per-class AP, and the number of boxes per class.
- For comparisons across datasets (E-B2-03), fix one class map and one page size before scoring.
- Do not draw conclusions from AP small on DocLayNet.

## Limits

- Real detector errors are not independent Gaussian noise, and real scores do carry information, so the absolute numbers are not a model's expected score. Use the differences.
- One dataset only. The sensitivity to pixels depends on DocLayNet's page size and its line-height boxes.
- One seed per condition, except the 3 px jitter (three).

## Checks

- `test_perturb.py`: cases with known answers (for example 1 of 11 classes dropped gives 90.91).
- The in-memory scoring equals `../E-B2-02/eval_coco.py` on `base` and `jitter-px-3`, for all 12 COCO numbers and all 11 classes.
