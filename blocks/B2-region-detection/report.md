# B2 Region detection — report (draft)

**Status:** draft for the owner and the reviewer (lead L-000482, 2026-12-19). The block is not closed and has not been opened by the owner.
**Inputs:** the 29 cards whose `blocks` include B2 (20 verified, 9 found when this was written) and the rows of `results/results.csv` for the B2 methods, up to r-1978. No paper was read and nothing was searched for this report.
**Conventions:** every factual sentence cites a card id or a result id. "(unverified)" marks a claim that rests on a card with status `found`. Reported numbers (from papers, model cards or READMEs) and reproduced numbers (from our runs) are in separate tables. "mAP" means COCO box mAP@[.50:.95] unless a row says otherwise.

## 1. State of the sub-field

Every B2 method carded so far is a detector that takes only the page image: a DETR-family model (HybriDLA, Docling heron, RT-DETRv2, Aryn Deformable DETR, PP-DocLayout-L) or a YOLO-family model (DocLayout-YOLO, yolo-doclaynet) [method/hybridla] [method/docling-heron] [method/rtdetrv2] [method/aryn-deformable-detr] [method/pp-doclayout] [method/doclayout-yolo] [method/yolo-doclaynet]. The highest reported DocLayNet numbers are 83.5 for HybriDLA with an InternImage backbone [r-0023] and 82.3 for DocLayout-YOLO-X [r-0035]. Neither can be checked: HybriDLA has no released code or weights [method/hybridla], and the DocLayout-YOLO 2026 release lists fine-tuned checkpoints only for D4LA, M6Doc, HJDataset and PRIMA-LAD [method/doclayout-yolo]. Our own runs on DocLayNet test, all scored with the same pycocotools script, put five detectors within 3 points of each other (74.43 to 77.31), with Docling heron lower at 68.9 [r-0195] [r-0199] [r-0189]. A detector's DocLayNet score does not predict how well it transfers to other data. Docling heron is last on DocLayNet test but first in zero-shot transfer to M6Doc and D4LA [r-0189] [r-0606] [r-0618]. Of the three reported-vs-reproduced pairs we could form, only Docling heron agrees, at the edge of the 1.0-point tolerance [r-0189]. The other two differ by 4.69 and 17.3 points, and their sources use another scorer or name none [method/yolo-doclaynet] [method/aryn-deformable-detr].

## 2. Landscape of methods by paradigm

All carded methods have paradigm "detection". None takes text, OCR boxes or PDF vectors as detector input [method/hybridla] [method/doclayout-yolo] [method/docling-heron] [method/pp-doclayout].

| Method | Family / base | Classes | Size | Code / weights | Card |
| --- | --- | --- | --- | --- | --- |
| HybriDLA | DETR-family; feature-fusion encoder plus autoregressive query expansion and diffusion-style box refinement | dataset's own | 95M–392M params by backbone | none released; project page HTTP 404 | [method/hybridla] |
| DocLayout-YOLO (2026) | YOLOv12 with Page-Axis Layout Attention; pre-trained on synthetic MeshLayout-1M | dataset's own | N–X: 2.2–59.4 M params, input 1600×1600 | code AGPL-3.0; weights licence "unknown" | [method/doclayout-yolo] |
| Docling heron / heron-101 / egret-m/l/x | RT-DETRv2 (heron) and D-FINE (egret) | 17 "canonical" | 19.5–76.7 M params | weights apache-2.0 | [method/docling-heron] |
| RT-DETRv2 | general real-time DETR; source paper covers only COCO | — | L: 42 M params | Apache-2.0 | [method/rtdetrv2] |
| Aryn Deformable DETR | Deformable DETR, ResNet-50, two-stage with box refinement | 11 DocLayNet | weights file 164,653,696 bytes | weights apache-2.0; model card only, no paper | [method/aryn-deformable-detr] |
| yolo-doclaynet | stock Ultralytics YOLO (v8 to YOLO26) fine-tuned on DocLayNet | 11 DocLayNet | YOLO26-L 24.8 M params | AGPL-3.0; no paper | [method/yolo-doclaynet] |
| PP-DocLayout-L/M/S | RT-DETR-L (L), PicoDet (M, S) | 23 | 30.94 / 5.65 / 1.21 M params | Apache-2.0 | [method/pp-doclayout] |
| PP-DocLayoutV2 / V3 | RT-DETR-based detector with a reading-order head; V3 adds masks | 25 (released config) | not stated | Apache-2.0 | [method/pp-doclayoutv2] [method/pp-doclayoutv3] |
| TransDLANet | query-based detector and instance segmenter built on ISTR | 74 (M6Doc) | not stated | none found | [method/transdlanet] (unverified) |

Ideas in the reported work:
- HybriDLA lets the number of queries depend on the page: they are expanded autoregressively until a learned end token [method/hybridla].
- DocLayout-YOLO replaces YOLOv12's Area Attention with attention along full rows and columns. It also pre-trains on 1M synthetic pages assembled from DocBank element crops [method/doclayout-yolo] [paper/arxiv-2610.28171].
- Docling trains with permissively licensed detectors only. Its training corpus of 150,000 pages merges a filtered DocLayNet, the proprietary DocLayNet-v2 and WordScape pages [method/docling-heron].
- PP-DocLayout-L distils its backbone from the GOT-OCR2.0 vision encoder. The M and S models learn from pseudo-labels made by L [method/pp-doclayout].

Multimodal methods appear only as baselines inside the HybriDLA paper: DLAFormer (vision, layout and text) is listed at 83.8 on DocLayNet, above HybriDLA's 83.5 [paper/arxiv-2511.19919]. The document backbones named in the block scope, DiT and LayoutLMv3, have no cards. DiT appears only as a baseline: DiT with Cascade R-CNN, 70.2 on M6Doc, in the HybriDLA paper [paper/arxiv-2511.19919].

## 3. Datasets and their quirks (B2 view)

B1 covers the datasets in full. These are the points that change B2 numbers:

- **DocLayNet has no dataset card**, although it carries most B2 rows. Our runs use the official COCO files: 69,375 train pages and 4,999 test images, 11 classes [r-0491] [r-0191]. The DocLayout-YOLO 2026 paper prints 69,103 training and 6,480 testing pages for DocLayNet [paper/arxiv-2610.28171].
- **canonical-DocLayNet** keeps 22,101 / 2,804 / 1,574 pages of DocLayNet after an automatic filter. The authors report that it raises mAP by 7.5 % to 8.4 % over the original DocLayNet [dataset/canonical-doclaynet]. The heron-101 "78% mAP" headline is on this set, not on DocLayNet [paper/arxiv-2509.11720].
- **M6Doc** has 74 classes, and its public test zip lacks 1 of 2,724 images [dataset/m6doc]. It counts a whole list as one object, while DocLayNet labels each list item [dataset/m6doc]. Full data need an application with a signed agreement [dataset/m6doc].
- **D4LA** has 27 classes on 11,092 scanned pages. The paper calls the 2,224-page split "Validation"; the release calls it `test` [dataset/d4la].
- **The PP-DocLayout evaluation set** is the authors' own 500 images, with no download location [method/pp-doclayout]. It includes DocLayNet and PubLayNet images from unstated splits (unverified) [dataset/pp-doclayout-dataset].

## 4. Best reproduced vs best reported

### 4.1 Reproduced (our runs)

DocLayNet test, 4,999 images, official COCO ground truth with 11 classes, pycocotools COCOeval with default parameters, values in pct:

| Model (weights) | Input | mAP | AP50 | Class-agnostic mAP | Rows |
| --- | --- | ---: | ---: | ---: | --- |
| yolo-doclaynet YOLO26-L, released | longest side 1024 | 77.31 | 88.36 | 84.95 | [r-0199] [r-0200] [r-0625] |
| RT-DETRv2-L, our fine-tune of 12 epochs (official COCO recipe: 72) | 640×640 | 76.29 | 91.08 | 82.16 | [r-0491] [r-0492] [r-0629] |
| DocLayout-YOLO, released 2024 DocLayNet checkpoint | longest side 1120 | 76.28 | 90.52 | 81.9 | [r-0191] [r-0192] [r-0624] |
| DocLayout-YOLO, our fine-tune of 15 epochs from the DocSynth-300K pre-train | 1120 | 74.49 | 90.02 | 80.72 | [r-0487] [r-0488] [r-0628] |
| Aryn Deformable DETR, released | shortest 800 / longest 1333 | 74.43 | 90.75 | 81.14 | [r-0195] [r-0196] [r-0626] |
| Docling heron, released; classes 11–16 dropped | 640×640 | 68.9 | 86.19 | 78.39 | [r-0189] [r-0190] [r-0627] |
| DocLayout-YOLO, released DocStructBench checkpoint, zero-shot | — | 30.60 (11 classes); 37.40 (9 mapped) | 48.59 | 53.41 | [r-1819] [r-1817] [r-1820] [r-1821] |

Our two fine-tunes cost 68.402 GPU-h (DocLayout-YOLO) and 102.848 GPU-h (RT-DETRv2) on A100s. The run notes say both were slowed by a CPU-starved host [r-0487] [r-0491].

Zero-shot transfer: DocLayNet-trained weights, ground truth relabelled to the 11 DocLayNet classes with our class maps; M6Doc test is 2,723 of 2,724 pages and D4LA test is 2,224 pages; mAP in pct:

| Model | M6Doc mapped | M6Doc class-agnostic | D4LA mapped | D4LA class-agnostic | Rows |
| --- | ---: | ---: | ---: | ---: | --- |
| Docling heron | 32.01 | 46.61 | 35.43 | 47.93 | [r-0606] [r-0607] [r-0618] [r-0619] |
| RT-DETRv2-L (ours, 12 ep.) | 25.66 | 42.83 | 22.11 | 45.74 | [r-0610] [r-0611] [r-0622] [r-0623] |
| DocLayout-YOLO (released) | 23.73 | 42.24 | 17.73 | 42.11 | [r-0600] [r-0601] [r-0612] [r-0613] |
| DocLayout-YOLO (ours, 15 ep.) | 22.77 | 39.71 | 13.18 | 35.02 | [r-0608] [r-0609] [r-0620] [r-0621] |
| Aryn Deformable DETR | 21.94 | 38.94 | 16.27 | 37.91 | [r-0604] [r-0605] [r-0616] [r-0617] |
| yolo-doclaynet YOLO26-L | 21.46 | 43.42 | 14.05 | 44.87 | [r-0602] [r-0603] [r-0614] [r-0615] |

Heron's training corpus is not DocLayNet alone: it adds DocLayNet-v2 and WordScape pages [method/docling-heron]. Its transfer rows therefore measure the training data as much as the architecture. Under blur on 500 DocLayNet test pages, the released DocLayout-YOLO lost 16.23 points at sigma 3 px (61.41 vs 77.64 clean) [r-0498] [r-0495]. B8 covers degradation in full.

### 4.2 Reported (papers, model cards, READMEs)

| Dataset | Model | Value | Split | Conditions | Rows |
| --- | --- | ---: | --- | --- | --- |
| DocLayNet | HybriDLA, InternImage (392M) | 83.5 pct | unstated | input size unstated; 36 epochs | [r-0023] [method/hybridla] |
| DocLayNet | HybriDLA, ResNet-50 (95M) | 74.4 pct | unstated | as above | [r-0019] |
| DocLayNet | DocLayout-YOLO-X (2026) | 82.3 pct | "testing" column of Table S2 | 1600×1600; MeshLayout-1M pre-train; scorer not named | [r-0035] |
| DocLayNet | yolo-doclaynet YOLO26-L / -X | 0.82 / 0.819 fraction | test | Ultralytics validator on the author's YOLO conversion | [r-1962] [r-1963] |
| DocLayNet | Docling heron / heron-101 / egret-m | 0.699 / 0.696 / 0.686 fraction | test | all boxes, no threshold; "COCO-tools" | [r-0043] [r-0047] [r-0052] |
| DocLayNet | Docling heron with Docling post-processing | 0.564 fraction | test | score > 0.5, uses PDF cells | [r-0046] |
| DocLayNet | TransDLANet | 72.3 pct | unstated | ResNet-101, 500 epochs | [r-1860] (unverified) |
| DocLayNet | Aryn Deformable DETR | 57.1 pct | unstated | model card names no scorer or IoU range | [r-1816] |
| canonical-DocLayNet | Docling heron-101 | 0.780 fraction | test | all boxes | [r-0049] |
| M6Doc | DocLayout-YOLO-X (2026) | 75.5 pct | test | as for r-0035 | [r-0030] |
| M6Doc | HybriDLA, InternImage | 71.4 pct | unstated | as above | [r-0028] |
| M6Doc | TransDLANet | 64.5 pct | unstated | ResNet-101 | [r-1854] (unverified) |
| D4LA | DocLayout-YOLO-X (2026) | 72.4 pct | test | as for r-0035 | [r-0029] |
| PubLayNet | DocLayout-YOLO-X (2026) | 97.5 pct | test | as for r-0035 | [r-0034] |
| Own 500-image set | PP-DocLayout-L / -M / -S | 90.4 / 75.2 / 70.9 pct, **mAP@0.5** | val | private set; not comparable | [r-0037] [r-0038] [r-0039] |

### 4.3 Reported vs reproduced pairs

| Model | Reported | Reproduced | Gap | Why the pair is or is not like for like |
| --- | ---: | ---: | ---: | --- |
| Docling heron, DocLayNet test | 0.699 [r-0043] | 68.9 [r-0189] | −1.0 pt | at the edge of the 1.0-point tolerance; both values rounded [r-0189] |
| yolo-doclaynet YOLO26-L, DocLayNet test | 0.82 [r-1962] | 77.31 [r-0199] | −4.69 pt | README uses the Ultralytics validator on labels divided by a fixed 1025; README counts 66,454 test boxes, the official file 66,531 [method/yolo-doclaynet] |
| Aryn Deformable DETR, DocLayNet | 57.1 [r-1816] | 74.43 [r-0195] | +17.3 pt | the card names no split or scorer, so no verdict is possible [method/aryn-deformable-detr] |
| DocLayout-YOLO 2024 checkpoint | none | 76.28 [r-0191] | — | the 2024 paper is not carded [r-0191] |

No pair exists for HybriDLA, TransDLANet or the DocLayout-YOLO 2026 DocLayNet number, because HybriDLA and TransDLANet released no weights and the 2026 DocLayout-YOLO weights include no DocLayNet fine-tune [method/hybridla] [method/transdlanet] (unverified for TransDLANet) [method/doclayout-yolo]. No card has status `reproduced`.

## 5. Disagreements in the literature

- **Inside the HybriDLA paper.** The headline ResNet-50 value, 74.4, is below other ResNet-50 settings in the same paper (up to 77.4 in Table 5). Table 5 and Table 7 print 75.7 and 77.3 for what reads as the same Swin-L setting [paper/arxiv-2511.19919]. The paper says on p. 5 that DLAFormer was "retrained in the same setting", but Appendix B says only its published number was used [paper/arxiv-2511.19919]. Its "state-of-the-art" claim holds for vision-only models: on DocLayNet mAP, multimodal DLAFormer scores 83.8 against HybriDLA's 83.5 [paper/arxiv-2511.19919].
- **DocLayout-YOLO paper vs README.** For the M size the README gives 23.7 M params and 189.8 G FLOPs; Table 2 gives 19.7 M and 377.1 G. For the L size on D4LA the README gives 72.4 and the paper 72.0 [paper/arxiv-2610.28171]. The paper names no evaluation split or scoring tool [paper/arxiv-2610.28171].
- **PP-DocLayout paper vs model page.** The paper says PP-DocLayout-M is built on PicoDet-M; the model page says PicoDet-L. The paper and the repository documentation also give different timings for the same models [method/pp-doclayout].
- **Docling scorer.** The paper cites "COCO-tools" through a reference that turns out to be a neuroscience package, so its scorer is not identified [paper/arxiv-2509.11720]. The paper reports that every post-processing variant lowers mAP by more than 10 %, and says mAP "may not always be a suitable metric" for layouts [paper/arxiv-2509.11720].
- **mAP sensitivity (ours).** On DocLayNet val, ground truth scored against itself with 2 px enlarged boxes gives mAP 62.6 but AP50 99.0 [metric/coco-map] [metric/coco-ap50]. A scorer or box-convention difference can therefore move mAP by several points while leaving AP50 almost unchanged.

## 6. What is still unknown

- Whether Docling heron saw DocLayNet test pages in training; the paper does not say [paper/arxiv-2509.11720].
- The split behind the HybriDLA, TransDLANet and Aryn numbers [r-0019] [r-1860] [r-1816].
- Training settings of the released yolo-doclaynet YOLO26-L and Aryn checkpoints [method/yolo-doclaynet] [method/aryn-deformable-detr].
- Whether the 4.69-point yolo-doclaynet gap comes from the scorer and the labels; this is untested [method/yolo-doclaynet].
- Speed across methods. The cards give latencies on different hardware and backends: TensorRT FP16 on an H200 [method/doclayout-yolo], A100 batch 200 [method/docling-heron], T4 [method/pp-doclayout] [method/rtdetrv2]. None of these is a same-protocol measurement.
- Mask or polygon output. Only TransDLANet and PP-DocLayoutV3 produce masks [method/transdlanet] (unverified) [method/pp-doclayoutv3], and we have no mask results.
- Gaps in cards: `dataset/doclaynet`, the 2024 DocLayout-YOLO paper (arXiv 2410.12628), DiT, LayoutLMv3, DLAFormer, RoDLA, RT-DETR, D-FINE and YOLOv12. There are no `code/` cards at all.

## 7. Recommended next steps for the owner

1. Decide on the B2 GPU budget before any new B2 GPU run. The two fine-tunes alone used about 171 GPU-h [r-0487] [r-0491], against the default block budget of 40 GPU-h (HANDOVER section 9).
2. If budget allows, approve an experiment that runs the yolo-doclaynet `eval.py` next to our scorer. It is the cheapest way to explain a reported-vs-reproduced gap [method/yolo-doclaynet].
3. Push the DocLayNet card (seed lead L-000009) and the 2024 DocLayout-YOLO paper. The first would back most B2 rows; the second would give r-0191 a reported counterpart [r-0191].
4. Decide whether the 2024 and 2026 DocLayout-YOLO versions get separate slugs; only `conditions` tells their rows apart now [method/doclayout-yolo].
5. Card DiT and LayoutLMv3, which the block scope names, and DLAFormer, the only multimodal baseline above 83.5 on DocLayNet [paper/arxiv-2511.19919].
6. For the hand rebuild, a method with released weights, a known recipe and a matching reproduced row avoids the unknowns above. RT-DETRv2-L has a public COCO recipe and our full DocLayNet run [method/rtdetrv2] [r-0491]. Docling heron has a matching reported number [r-0043] [r-0189].
