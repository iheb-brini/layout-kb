# 20261201-experimenter-yolo-doclaynet-doclaynet

Experiment E-B2-02 (reproduce DocLayNet results from released weights). Method: yolo-doclaynet.
Weights: https://huggingface.co/hantian/yolo-doclaynet (revision 49b97586dbd3bdae169e8f5e165710d0facf5f1e). Splits scored: test.
Input: longest side 1024 (letterbox). Predict args: --imgsz 1024 --conf 0.001 --iou 0.7 --max-det 300. fp32, batch 8.
Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters.

## Known differences from the reported setting (written before the run)
- Reported 0.82 mAP50-95 (YOLO26-L) is on DocLayNet **test**, from the repo README table, scored by the Ultralytics validator on the author's YOLO-format conversion (boxes divided by 1025), not pycocotools. Single-author release, no paper. AGPL-3.0 weights.

## Result vs reported
To fill after the run from metrics.json and the reported rows in results.csv (do not edit metrics.json).

PROVISIONAL (reported value quoted from the hantian/yolo-doclaynet README table, not yet from a results.csv row): YOLO26-L test mAP50-95 0.82 (Ultralytics validator, author's YOLO conversion). Ours, official test, pycocotools: mAP 77.31 / AP50 88.36 / AP75 82.6 (-4.69 mAP). Same split, different scorer and box conversion, so not like-for-like. Per class (AP): Caption 70.46, Footnote 73.57, Formula 79.27, List-item 83.09, Page-footer 65.50, Page-header 71.64, Picture 78.18, Section-header 71.12, Table 87.00, Text 87.38, Title 83.16.

Against the other three E-B2-02 methods on the same test split and scorer (2026-11-28 runs): DocLayout-YOLO 76.28 / 90.52, Aryn Deformable DETR 74.43 / 90.75, Docling Heron 68.90 / 86.19. YOLO26-L has the highest mAP (+1.03 over DocLayout-YOLO) but a lower AP50 than DocLayout-YOLO and Aryn (88.36 vs 90.52 and 90.75): its gain is in tighter boxes (AP75 82.6), not in finding more regions.

CURATOR, 2026-12-01 (rows in results/results.csv, kind `reproduced` = from our run): r-0199 (mAP 77.31) and r-0200 (AP50 88.36). No reported row and no method card for this model; the README's 0.82 is on test but with the Ultralytics validator and the author's box conversion. No verdict.

## Surprises / problems
- Added as method 4 on 2026-12-01 at the owner's request. AGPL-3.0 weights accepted for research use (owner's standing rule); no licence gate.
- Setup (2026-12-01): env E-B2-02-yolo-doclaynet with ultralytics 8.4.212, torch 2.5.1+cu124 (TORCH_INDEX_URL cu124, driver CUDA 12.5). Weight sha256 check passed. DocLayNet test re-fetched (the 2026-11-28 copy had been archived and deleted under the disk rule): 4,999 images / 66,531 boxes, 11 classes, 0 PNGs missing.
- Smoke test (SMOKE=20, GPU 7) passed: class map by name matched DocLayNet 1-11, 0 dropped boxes. Smoke folder moved to $DATA_ROOT/_smoke_runs/E-B2-02/ (not committed).
- GPUs: the full run was first started on GPU 7, then stopped after a few seconds when the owner asked for GPUs 4 and 5 instead; the partial run folder was removed and the run restarted on GPU 5 (CUDA_VISIBLE_DEVICES=5). GPU 4 was not used: another user's process (729 MiB) was on it, and the run needs one GPU.
- predict.py on test: 165.9 s for 4,999 images (0.0332 s/img), the fastest of the four methods. One nvidia-smi sample mid-run: GPU 5 at 28 % utilisation, 3,605 MiB. Peak memory was not sampled for this run.
- 108,193 boxes at conf 0.001; images with at least one prediction: 4,995 / 4,999.
- Prediction uses `model.predict` per image (letterbox to 1024), not the Ultralytics `val` loop with rect batches that produced the reported number; this, the pycocotools scorer and the author's /1025 box conversion are the likely sources of the 4.7-point gap. Not tested further (no training, owner prefers zero-shot only).
- env.txt "dirty files: 6" = the four pack edits for method 4 (README.md, predict.py, run.sh, setup.sh), scripts/dgx_status.py (another session's edit, not part of this run) and this run folder.
