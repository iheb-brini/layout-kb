# 20261219-experimenter-doclayout-yolo-released-doclaynet-degraded-ext

Experiment E-B8-01, follow-up of 2026-12-19: doclayout-yolo-released on the same 500 DocLayNet test pages as runs/20261216-experimenter-doclayout-yolo-released-doclaynet-degraded,
under 4 combined degradations x 3 levels, with two extra noise draws, and with page-bootstrap 95% intervals.
Scores in table.md and metrics.json; comparison of the three models in experiments/E-B8-01/README.md, section Follow-up.
Result rows: proposed, not yet numbered.

## What was run
- Combined kinds (experiments/E-B8-01/degrade.py COMBOS), parts applied left to right in the order of the name, each at its
  own level k: blur+noise (blur, then noise), lowres+jpeg (low resolution down and back up, then JPEG), skew+noise
  (skew, then noise), skew+blur+jpeg ("scan-like": skew, then blur, then JPEG). Skew combinations are scored against
  gt-skew-<k>.json.
- Seed offsets 1 and 2 (noise from default_rng([801 + K, image_id])) for noise, blur+noise and skew+noise at levels 1-3.
  Offset 0 is the 2026-12-16 draw: noise-1 and noise-2 at offset 0 come from the 2026-12-16 scores, noise-3 was rerun.
- Page bootstrap (bootstrap_ci.py, 1000 resamples, seed 0, CPU) for clean and the 9 level-3 conditions; the
  2026-12-16 predictions were used for the 5 single kinds. Same resamples for every condition and model.

## Checks
- Weights sha256 equal to the 2026-12-16 config.yaml (0ddfc7f411ec...).
- Sanity rerun at seed 0: clean 77.64, blur-2 73.7, noise-3 28.25. The prediction files are identical to the 2026-12-16 ones (same boxes and scores).
- test_degrade.py: the 16 single conditions give the same bytes as the code at commit e0c426b; the 12 combined conditions
  are repeatable at offsets 0-2 and equal to applying their parts in order; the offset changes only the noise kinds.
- bootstrap_ci.py with all weights 1 reproduces COCOeval's mAP for every condition (asserted), and two resamples gave
  exactly the COCOeval mAP of the physically duplicated pages.
- Subset ground truth regenerated from the restored test.json with make_subset.py: byte-identical to the 2026-12-16 files.

## Numbers in brief
- GPU: all three models together 0.41 GPU-h (GPUs 4 and 5, 14:29-14:41 = 11.9 min each, plus 19 s of model loading in the
  scoring rerun); scoring and bootstrap on CPU, 8 min. Wall time about 45 min including the restore from Drive.
- Clean 77.64 (95% CI 75.28-79.96). Largest seed range 0.78 points (noise-3).

## Surprises / problems
- All local data had been archived; DocLayNet (500 test pages + test.json, stream md5 d179c5fe... OK), the E-B2-04
  checkpoints, released weights, RT-DETR/DocLayout-YOLO sources and the 2026-12-16 outputs were restored from Drive
  into DATA_ROOT/_work/E-B8-01-ext; envs rebuilt there with E-B2-04/setup.sh (same pip freeze as 2026-12-16 for
  YOLO; RT-DETRv2 env differs only in flatbuffers, grpcio, protobuf, PyYAML patch versions).
- The RT-DETRv2 training config names its base yml by absolute path under DATA_ROOT/_src; run_ext.sh now writes a copy
  pointing at EXT_ROOT. The first RT-DETRv2 start failed on this and was restarted with the same commands.
- TMPDIR was on NFS, so DataLoader workers printed harmless "Device or resource busy: .nfs..." tracebacks at exit;
  they are removed from log.txt (the predictions are not affected; files and scores are checked above).
- Speed: about 20 s per condition for YOLO and 11-26 s for RT-DETRv2 (GPUs 4-5 free), against ~2 min on 2026-12-16
  when the GPUs were shared.
- blur+noise-2 collapses to under 1 mAP with only a few thousand boxes, while blur-2 and noise-2 alone keep 48-74.
  A crop of the degraded page is still easy to read, so this is the detector, not a broken page.

## Archive

Predictions, scores, CIs and logs: Drive `experiments/E-B8-01/E-B8-01-ext-outputs.tar.zst` (md5 153bcdb6efbc58cc0ac23dcb1e8155d2, 372 files). Local copies deleted 2026-12-19. Result rows r-1336 to r-1380.
