# E-B8-02: attribution maps for DocLayout-YOLO (CNN) and RT-DETRv2 (transformer) on the probe set (2026-12-17)

**Question.** Do attribution maps fall on the regions the detectors predict?
- The method was fixed in `experiments/E-B8-02/README.md` before the run:
  - EigenCAM for both models, at the detection-head input;
  - for RT-DETRv2 only, its last-decoder-layer deformable sampling attention.
- No ground truth: "regions" are each model's own kept boxes (score >= 0.3).
- Models: the released DocLayout-YOLO DocLayNet checkpoint, and our 12-epoch RT-DETRv2-R50.
- 60 pages; GPU 1, about 5 minutes. The two YOLO pages with no kept box are skipped in the YOLO rows.

## Results (table.md, metrics.json, per-page.csv)

`lift` = share of map mass inside the kept boxes / share of page area they cover (1 = a uniform map). `pointing` = the map's maximum falls inside a kept box.

| map | mean lift | pages lift > 1 | mass in boxes | area in boxes | pointing hit rate | median own-box mass |
|---|---|---|---|---|---|---|
| RT-DETRv2 decoder attention | 1.03 | 32/60 | 0.765 | 0.768 | 0.667 | 0.496 |
| RT-DETRv2 EigenCAM | 1.00 | 31/60 | 0.769 | 0.768 | 0.267 | |
| DocLayout-YOLO EigenCAM | 1.01 | 24/58 | 0.511 | 0.514 | 0.224 | |

By page type, mean lift (pointing hit rate):

| map | paper | report | print | form | handwriting | drawing |
|---|---|---|---|---|---|---|
| RT-DETRv2 decoder attention | 1.16 (0.9) | 1.15 (0.9) | 1.08 (0.8) | 1.03 (0.7) | 0.94 (0.5) | 0.82 (0.2) |
| RT-DETRv2 EigenCAM | 1.00 (0.0) | 0.99 (0.0) | 1.00 (0.2) | 0.99 (0.2) | 1.01 (0.7) | 1.01 (0.5) |
| DocLayout-YOLO EigenCAM | 0.97 (0.2) | 0.98 (0.1) | 1.13 (0.33) | 1.02 (0.5) | 0.98 (0.11) | 0.99 (0.1) |

## Findings

1. **EigenCAM does not point at the predicted regions, for either model.**
   - Its mass in the boxes equals the area the boxes cover (lift 1.00 and 1.01), and the map's maximum lands in a box on only 22–27 % of pages.
   - On DocLayout-YOLO the first principal component of the head features is brightest on page margins and white space (examples/maps-paper-02-*.jpg).
   - So the dominant feature direction encodes page background against content, not "where the layout objects are". The sign rule was fixed before the run (the map must sum positive), and either polarity of a background/foreground component gives lift near 1 on dense pages. This is a limit of EigenCAM for document detectors, not evidence that the detectors ignore content.
2. **RT-DETRv2's decoder attention does sit on its boxes on in-domain pages:**
   - paper: lift 1.16, pointing 0.9;
   - report: lift 1.15, pointing 0.9;
   - old print: lift 1.08, pointing 0.8.
   - It moves off the boxes on out-of-domain pages: drawings 0.82 (pointing 0.2), handwriting 0.94.
   - On those pages the model predicts a few page-sized Picture boxes (E-B2-01), and its queries sample the margins and corners. That fits a model that has not found any structure.
3. **Each detection's attention is only half inside its own box** (median own-box mass 0.50). Deformable queries also sample context around the box, for example neighbouring lines and column gaps. This is expected from the design and agrees with what is known of Deformable DETR (sampling points spread beyond the object).
4. **Page-level lift is a weak measure here.** RT-DETRv2's kept boxes cover 77 % of the page on average (YOLO 51 %), so lift can't go much above 1. Pointing and per-page-type views say more. A version scored against ground-truth regions (e.g. DocLayNet val) would give a cleaner test. That needs GT, which is outside this probe.

## Caveats

- Maps are correlational: they show where features or queries respond, not what caused a prediction.
- The kept-box threshold (0.3) follows E-B2-01. Query keep for RT-DETRv2 uses each query's best class, which is a slight simplification of the post-processor's top-k over (query, class) pairs.
- One model of each family; in-domain training is DocLayNet only.

## Files

config.yaml, command.txt, env.txt, log.txt, metrics.json, table.md, per-page.csv, examples/ (6 sheets: page, YOLO EigenCAM, RT-DETRv2 EigenCAM, RT-DETRv2 decoder attention; credits in examples/README.md).
- Raw maps (float16 npz per page and model, 498 MB) are on Drive: experiments/E-B8-02/E-B8-02-outputs.tar.zst.
