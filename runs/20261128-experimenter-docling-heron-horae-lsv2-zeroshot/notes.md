# 20261128-experimenter-docling-heron-horae-lsv2-zeroshot

Experiment E-B7-03 (zero-shot transfer). Method: docling-heron. Dataset: horae-lsv2, test split (109 pages).

## Protocol (written before the run)
- Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters (maxDets 100). Values in percent.
- Views (experiments/E-B7-03/views.py): mapped = only the dataset classes in mapping_horae-lsv2.json 'mapped_gt_classes';
  agnostic = every GT box and every predicted box as one class 'region'; agnostic-blocks (HORAE) = agnostic without
  GT text_line and single_page; native (fine-tuned) = all dataset classes.
- Class mapping: our own table (mapping_horae-lsv2.json, copied here), not an official one. A model class mapped to a
  list is copied once per target class. Boxes mapped to null count only in the agnostic views.
- heron's 6 classes outside DocLayNet (Document Index, Code, Checkbox-*, Form, Key-Value Region) are dropped by E-B2-02 predict.py before any view, also the agnostic ones.

## Result vs reported
No reported number exists for this setting; compare across the E-B7-03 runs with summarize.py.

## Surprises / problems
- Data: Zenodo's API URLs returned 403 from the DGX, so the owner downloaded the HORAE-LSv2 zips by hand and copied them in; setup.sh then checked the md5s and converted them as usual. README.md was not fetched (`HORAE_NO_README=1`, a pack option added for this).
- 47 of the 542 pages have a JPEG whose size differs from the CSV's page size. 46 are a uniform downscale (the IIIF 8000 px cap): their boxes were scaled to the image (`HORAE_SIZE_MISMATCH=scale`, new prep_data.py mode). One Walters page has wrong CSV dimensions and was kept in the image frame with coordinates unchanged. The full list is in the conversion stats in $DATA_ROOT/horae-lsv2/coco/convert_stats.json.
- The E-B2-02 environments had been deleted to free quota and were rebuilt for these zero-shots from E-B2-02/setup.sh (docling-heron by hand with the pack's exact pins, to avoid refetching DocLayNet), then deleted again afterwards at the owner's request. env.txt records the rebuilt envs.
- Measured: 0.018 GPU-h, 66 s wall (gpu_hours is wall time on one GPU).
