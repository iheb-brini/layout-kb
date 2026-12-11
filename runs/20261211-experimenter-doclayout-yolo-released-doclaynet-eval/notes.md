# 20261211-experimenter-doclayout-yolo-released-doclaynet-eval

Released DocLayout-YOLO DocLayNet checkpoint, no training. Same prediction (predict_yolo.py, imgsz 1120,
conf 0.001, max_det 300) and scorer (eval_coco.py) as the training runs of E-B2-04.
The DocLayout-YOLO README reports this checkpoint at AP50 93.4 / mAP 79.7 on DocLayNet, and the paper says the
validation set is used for evaluation (arXiv 2410.12628, Sec. 5.1): compare against our **val** score.
Entering the reported number as a result row is a read_paper task, not this run's.

## Surprises / problems
- Consistency check, no new result rows: this is the same released checkpoint (HF juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained,
  rev 51b2c54a, sha256 0ddfc7f4...1db) that E-B2-02 scored in results/results.csv rows r-0191..r-0194
  (test mAP 76.28 / AP50 90.52, val mAP 78.35 / AP50 92.33). Here: test 76.27 / 90.52, val 78.36 / 92.34
  (differences of 0.01, within prediction nondeterminism / rounding). The E-B2-04 predict + score pipeline therefore
  agrees with E-B2-02. Val mAP 78.36 is 1.34 points below the README's 79.7, so the README's "within 1.0 point"
  pipeline-check target is not met (as already found by E-B2-02).
- Metadata bug (fixed 2026-12-11): common.sh `score_preds` called eval_coco.py without `--method` / `--split`, whose
  defaults are "" and "test", so score_val.json said "split": "test" and both files had "method": "". Scores were not
  affected. common.sh now passes `--split` (from the GT file name) and `--method` ($METHOD); eval_released.sh sets
  METHOD=doclayout-yolo-released. The "method" and "split" fields of score_val.json, score_test.json (run folder and
  $DATA_ROOT/_checkpoints/E-B2-04/<run-id>/) and metrics.json "scores" were rewritten in place (no re-scoring needed).
  command.txt still shows the original scorer calls without the two flags.
- Cost: 692 s wall on 1 GPU = 0.192 GPU-hours (val + test prediction and scoring).
- GPU placement: eval_released.sh passed `--device 0` to predict_yolo.py while CUDA_VISIBLE_DEVICES=3,4,5. DocLayout-YOLO's
  select_device() overwrites CUDA_VISIBLE_DEVICES with the --device string, and CUDA is not yet initialised when
  predict() runs (checked 2026-12-11), so this prediction most likely ran on physical GPU 0, outside the assigned
  GPUs. Scores are unaffected. Fixed: common.sh YOLO_DEVICE0 (first physical id), used by eval_released.sh and
  train_yolo.sh.
