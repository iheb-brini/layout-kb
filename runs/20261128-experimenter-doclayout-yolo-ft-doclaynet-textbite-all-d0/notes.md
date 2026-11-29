# 20261128-experimenter-doclayout-yolo-ft-doclaynet-textbite-all-d0

Experiment E-B7-03 (fine-tuning, all training pages, draw d0). Method: doclayout-yolo-ft-doclaynet. Dataset: textbite, test split (964 pages).

## Protocol (written before the run)
- Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters (maxDets 100). Values in percent.
- Views (experiments/E-B7-03/views.py): mapped = only the dataset classes in mapping_textbite.json 'mapped_gt_classes';
  agnostic = every GT box and every predicted box as one class 'region'; agnostic-blocks (HORAE) = agnostic without
  GT text_line and single_page; native (fine-tuned) = all dataset classes.
- Recipe: E-B2-04's DocLayout-YOLO fine-tune (train.py, SGD lr0 0.02, imgsz 1120), init doclaynet (/home/ihebri/data/layout-kb/_weights/E-B2-04/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt),
  40 epochs, val every 1 epochs on the val split, best.pt scored. Training images are copies with longest side 1600 px.

## Result vs reported
No reported number exists for this setting; compare across the E-B7-03 runs with summarize.py.

## Surprises / problems
- Data: the owner downloaded the full textbite-dataset.zip (Zenodo 15746283, 11.7 GB) with wget and it was unzipped with CRC checks, instead of the pack's member-by-member range fetch (Zenodo 403). Provenance: $DATA_ROOT/textbite/raw/v1.0.2/.e-b7-03-fetched.
- Pack fixes needed for DocLayout-YOLO training (all in this commit): the AMP check downloads yolov8n.pt from a URL that no longer exists, so job.sh copies a sha256-checked yolov8n.pt into the run and sets YOLO_AUTOINSTALL=false (the AMP check is then skipped and amp=True); the G2L_CRM block crashes when fused in final_eval, so training goes through train_nofuse.py, which skips fuse() for models with G2L_CRM (scores are for the unfused best.pt); select_device() overwrites CUDA_VISIBLE_DEVICES, so --device gets the physical GPU index; --save-period -1 (the default saved a 154 MB checkpoint every 10 epochs, which the home quota cannot hold).
- Throughput was about 11 training img/s at 1120 px, not the ~55 the budget assumed, so every fine-tune took several times the estimate.
- Ran 40 epochs for 5.28 GPU-h against the pack's ~1.6 h estimate. GPU 0 was shared with an E-B6-01 PaddleOCR-VL shard (16 GB cap, owner-approved) until about 01:15, so the first ~2.5 h ran at ~20 min/epoch; the owner approved the full 40 epochs rather than the README's 20-epoch cut.
- Measured: 5.279 GPU-h, 19003 s wall (gpu_hours is wall time on one GPU).
