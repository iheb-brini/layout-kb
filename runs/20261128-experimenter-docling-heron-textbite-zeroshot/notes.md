# 20261128-experimenter-docling-heron-textbite-zeroshot

Experiment E-B7-03 (zero-shot transfer). Method: docling-heron. Dataset: textbite, test split (964 pages).

## Protocol (written before the run)
- Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters (maxDets 100). Values in percent.
- Views (experiments/E-B7-03/views.py): mapped = only the dataset classes in mapping_textbite.json 'mapped_gt_classes';
  agnostic = every GT box and every predicted box as one class 'region'; agnostic-blocks (HORAE) = agnostic without
  GT text_line and single_page; native (fine-tuned) = all dataset classes.
- Class mapping: our own table (mapping_textbite.json, copied here), not an official one. A model class mapped to a
  list is copied once per target class. Boxes mapped to null count only in the agnostic views.
- heron's 6 classes outside DocLayNet (Document Index, Code, Checkbox-*, Form, Key-Value Region) are dropped by E-B2-02 predict.py before any view, also the agnostic ones.

## Result vs reported
No reported number exists for this setting; compare across the E-B7-03 runs with summarize.py.

## Surprises / problems
- Data: the owner downloaded the full textbite-dataset.zip (Zenodo 15746283, 11.7 GB) with wget and it was unzipped with CRC checks, instead of the pack's member-by-member range fetch (Zenodo 403). Provenance: $DATA_ROOT/textbite/raw/v1.0.2/.e-b7-03-fetched.
- The E-B2-02 environments had been deleted to free quota and were rebuilt for these zero-shots from E-B2-02/setup.sh (docling-heron by hand with the pack's exact pins, to avoid refetching DocLayNet), then deleted again afterwards at the owner's request. env.txt records the rebuilt envs.
- Measured: 0.058 GPU-h, 208 s wall (gpu_hours is wall time on one GPU).
