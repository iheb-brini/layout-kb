# 20261128-experimenter-doclayout-yolo-ft-doclaynet-horae-lsv2-n50-d1

Experiment E-B7-03 (fine-tuning, n50 training pages, draw d1). Method: doclayout-yolo-ft-doclaynet. Dataset: horae-lsv2, test split (109 pages).

## Protocol (written before the run)
- Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters (maxDets 100). Values in percent.
- Views (experiments/E-B7-03/views.py): mapped = only the dataset classes in mapping_horae-lsv2.json 'mapped_gt_classes';
  agnostic = every GT box and every predicted box as one class 'region'; agnostic-blocks (HORAE) = agnostic without
  GT text_line and single_page; native (fine-tuned) = all dataset classes.
- Recipe: E-B2-04's DocLayout-YOLO fine-tune (train.py, SGD lr0 0.02, imgsz 1120), init doclaynet (/home/ihebri/data/layout-kb/_weights/E-B2-04/doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt),
  200 epochs, val every 10 epochs on the val split, best.pt scored. Training images are copies with longest side 1600 px.

## Result vs reported
No reported number exists for this setting; compare across the E-B7-03 runs with summarize.py.

## Surprises / problems
- Data: Zenodo's API URLs returned 403 from the DGX, so the owner downloaded the HORAE-LSv2 zips by hand and copied them in; setup.sh then checked the md5s and converted them as usual. README.md was not fetched (`HORAE_NO_README=1`, a pack option added for this).
- 47 of the 542 pages have a JPEG whose size differs from the CSV's page size. 46 are a uniform downscale (the IIIF 8000 px cap): their boxes were scaled to the image (`HORAE_SIZE_MISMATCH=scale`, new prep_data.py mode). One Walters page has wrong CSV dimensions and was kept in the image frame with coordinates unchanged. The full list is in the conversion stats in $DATA_ROOT/horae-lsv2/coco/convert_stats.json.
- Pack fixes needed for DocLayout-YOLO training (all in this commit): the AMP check downloads yolov8n.pt from a URL that no longer exists, so job.sh copies a sha256-checked yolov8n.pt into the run and sets YOLO_AUTOINSTALL=false (the AMP check is then skipped and amp=True); the G2L_CRM block crashes when fused in final_eval, so training goes through train_nofuse.py, which skips fuse() for models with G2L_CRM (scores are for the unfused best.pt); select_device() overwrites CUDA_VISIBLE_DEVICES, so --device gets the physical GPU index; --save-period -1 (the default saved a 154 MB checkpoint every 10 epochs, which the home quota cannot hold).
- Throughput was about 11 training img/s at 1120 px, not the ~55 the budget assumed, so every fine-tune took several times the estimate.
- Rerun: the first attempt ran out of GPU memory because all YOLO jobs landed on physical GPU 0 (the select_device bug above); it was discarded unscored.
- Measured: 0.455 GPU-h, 1637 s wall (gpu_hours is wall time on one GPU).
