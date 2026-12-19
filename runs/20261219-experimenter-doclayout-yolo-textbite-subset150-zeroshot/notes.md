# 20261219-experimenter-doclayout-yolo-textbite-subset150-zeroshot

Experiment E-B7-03, add-on approved by the owner on 2026-12-19 (via the planner): score the zero-shot models on a
seeded subset of the TextBite v1.0.2 test split, so that PaddleOCR-VL (too slow for all 964 pages, see
`runs/20261128-experimenter-paddleocr-vl-textbite-zeroshot`) can be compared with the detectors on the same pages.
Method: doclayout-yolo (zero-shot, DocLayNet weights juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained@51b2c54a642013022382c3d2bd76e84b07656b4a). No GPU was used: the saved predictions on the full test split were re-scored.

## What was run
- Subset: 150 of the 964 test pages, seed 0 with the pack's hash convention (make_splits.py): pages ordered by
  `sha256("test-subset-s0:<NFC file_name>")`, first 150 kept (`experiments/E-B7-03/subset.py draw --n 150 --seed 0`).
  Page list: `subset_pages.json` (sha256 of the sorted list 6ba31f54c8265173...). 22 of the 150 pages are
  handwritten (185 of 964 in the full test split); 2,758 GT boxes (16,397 in the full split).
- Predictions: `named.json` of `runs/20261128-experimenter-doclayout-yolo-textbite-zeroshot` (E-B2-02 predict.py, `--imgsz 1120 --conf 0.001 --iou 0.7 --max-det 300`), fetched by range reads from Drive
  `experiments/E-B7-03/E-B7-03-checkpoints.zip` and restricted to the subset pages (`subset.py filter-named`).
- Views and scorer exactly as E-B7-03 job.sh: `views.py build --source doclaynet` with `mapping_textbite.json` (our own
  table, not official), then `E-B2-02/eval_coco.py` (pycocotools COCOeval bbox, default parameters, maxDets 100), values in %.
- Check: the same `named.json` re-scored on the full test split gives 10.19 / 22.3 (mapped mAP / AP50)
  and 13.2 / 21.22 (agnostic), identical to the recorded run (r-0311 / r-0312).
- Wall clock 61 s on the CPU (scoring, including the full-split check); 0 GPU-h.

## Results (mapped view is primary; values in %)
| Pages | mAP | AP50 | AP75 | AP text | AP title | AP page-number | agnostic mAP | agnostic AP50 | GT pages | GT boxes | mapped pred boxes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| subset150 s0 (this run) | 12.02 | 22.82 | 10.12 | 25.73 | 7.34 | 3.01 | 16.87 | 25.78 | 150 | 2758 | 17225 |
| full test (runs/20261128-experimenter-doclayout-yolo-textbite-zeroshot) | 10.19 | 22.3 | 7.79 | 17.88 | 8.05 | 4.63 | 13.2 | 21.22 | 964 | 16397 | 115681 |

## Comparison with the full test split
The subset scores are +1.83 mAP and +0.52 AP50 (mapped) against the full split.
All three detectors score higher on this subset (text AP most), so the subset is somewhat easier than the full split; it also has
fewer handwritten pages (14.7 % vs 19.2 %). Compare methods on the subset only with each other, not with the full-split rows.

## Deviations from the E-B7-03 protocol
- Scored on a 150-page seeded subset of the test split, not on all 964 pages.
- Predictions were not re-computed; they are the 2026-11-28 run's own files (same weights, settings and images).
- Only the mapped and agnostic views (TextBite has no agnostic-blocks view; native is for fine-tuned runs only).

## Files
- Large files: `$DATA_ROOT/_preds/E-B7-03/20261219-experimenter-doclayout-yolo-textbite-subset150-zeroshot/` (named.json, views/, check_full/).

## Archive

Predictions, views, shard outputs, work files and logs: Drive `experiments/E-B7-03/E-B7-03-subset150-outputs.tar.zst` (md5 78beba458e20bf93c26fe023772ec320, 1390 files, paths relative to DATA_ROOT). Local copies deleted 2026-12-19. Result rows r-1012 to r-1019.


Result ids renumbered at merge into main on 2026-12-19 (r-0796..r-0803 on the DGX became r-1012..r-1019; the B0 curation had already used r-0796..r-1011).
