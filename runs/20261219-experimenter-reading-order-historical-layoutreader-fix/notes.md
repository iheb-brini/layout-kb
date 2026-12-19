# E-B4-03 re-run of LayoutReader after the order-reading fix (2026-12-19, DGX, GPU 0)

## Why
Until 2026-12-18, `layoutreader_infer.py` read the hantian port's output the wrong way round: it sorted boxes by `orders`, whereas `orders[k]` is the box read k-th. This was found in E-B4-02 (BLEU 0.54 vs 0.82 on ReadingBank). The planner fixed it in fd52088 (`gather_order()`, `test_layoutreader_order.py`), and the owner approved this re-run. PaddleOCR-VL was skipped (SKIP_PVL=1).

## Checks
- `test_layoutreader_order.py` passed. setup.sh's 35 unit tests passed.
- **Same data:** all 18 rule rows (naive, xycut and columns on TextBite, OCR-D-DTA and AraMS; tau and edit distance) equal r-0215..r-0220, r-0223..r-0228 and r-0231..r-0236 to 4 decimals. The rule numbers therefore keep their old rows.

## LayoutReader, old (inverted) vs fixed

| dataset | metric | old row | old | fixed | new row |
| --- | --- | --- | ---: | ---: | --- |
| TextBite test (840 pages scored) | Kendall tau | r-0221 | 0.3644 | **0.7196** | r-0790 |
| TextBite | RO edit distance | r-0222 | 0.3400 | **0.1590** | r-0791 |
| OCR-D-DTA (4399) | Kendall tau | r-0229 | 0.8678 | **0.8725** | r-0792 |
| OCR-D-DTA | RO edit distance | r-0230 | 0.1622 | **0.1574** | r-0793 |
| AraMS-28k (313) | Kendall tau | r-0237 | 0.9697 | **0.9752** | r-0794 |
| AraMS-28k | RO edit distance | r-0238 | 0.0317 | **0.0021** | r-0795 |

Exact-order rate: TextBite 0.381 → 0.613, OCR-D 0.679, AraMS 0.658.

## Findings
1. **TextBite changes the conclusion.** LayoutReader goes from about chance level (0.36, the same as plain top-to-bottom) to 0.72. That is still below the column-aware rule (0.861) and XY-cut (0.802).
2. **OCR-D-DTA and AraMS hardly move** (+0.005 tau). Their GT orders are close to top-to-bottom, and a near-identity permutation and its inverse score almost the same. Top-to-bottom stays the best method on both (0.886 and 0.992).
3. **Mirrored LayoutReader:** on AraMS (right-to-left) it is slightly better than unmirrored (0.979 vs 0.975). On TextBite it is much worse (0.269).

## Run notes
- Wall clock: 4 min 20 s for the run (00:51:34–00:55:54), all methods on all three datasets, on one A100. Under 0.1 GPU-h.
- **Data:** Zenodo refused the downloads (TextBite HTTP 429, OCR-D-DTA HTTP 403). All three datasets were therefore restored from the KB's Drive copies: `datasets/textbite/textbite-test-v1.0.2.tar.zst`, `datasets/ocrd-layout-gt-dta/ocrd-layout-gt-dta.tar.zst` (md5 5b44ef28…), `datasets/arams-28k/arams-28k.tar.zst` (md5 5eb4cfb1…). These are the same files the first run used, and the identical rule scores confirm it.
- Archive: Drive `experiments/E-B4-03/E-B4-03-layoutreader-fix-outputs.tar.zst` (md5 0f22ae77…, see `$DATA_ROOT/_archives/UPLOAD.tsv`).
- Command: `ACCEPT_ARAMS=1 ACCEPT_LAYOUTREADER_NC=1 SKIP_PVL=1 bash setup.sh`, then `RUN_SUFFIX=layoutreader-fix DATASETS="textbite ocrd-dta arams" SKIP_PVL=1 GPU_IDS=0 bash run.sh` (command.txt).

---

# E-B4-03 reading order on historical pages

## What was run
- datasets: textbite, ocrd-dta, arams; LIMIT=0; PaddleOCR-VL max pages per dataset: 500
- methods: rules (naive, xycut, columns, each also -rtl), LayoutReader layout-only (+ mirrored), PaddleOCR-VL (own blocks, IoU-matched)

## Results (kendall-tau macro / ro-edit-distance macro / exact-order-rate)
### textbite (gold, box)
- columns: pages 840, tau 0.8612939627358912, ned 0.08128379177296115, exact 0.8166666666666667
- columns-rtl: pages 840, tau 0.24831776342488887, ned 0.3741802323157273, exact 0.3345238095238095
- layoutreader: pages 840, tau 0.7196363102673567, ned 0.15899618990682074, exact 0.6130952380952381
- layoutreader-mirror: pages 840, tau 0.268609846614311, ned 0.3824492925677434, exact 0.3047619047619048
- naive: pages 840, tau 0.36900293862004246, ned 0.3289676796274272, exact 0.3821428571428571
- naive-rtl: pages 840, tau 0.351634249603813, ned 0.3384421324855268, exact 0.37023809523809526
- xycut: pages 840, tau 0.8015387096685059, ned 0.1075463941431769, exact 0.7226190476190476
- xycut-rtl: pages 840, tau 0.22255116005588507, ned 0.39679538354772853, exact 0.30833333333333335
### ocrd-dta (gold, region)
- columns: pages 4399, tau 0.8526777962444537, ned 0.17808404201367878, exact 0.642191407137986
- columns-rtl: pages 4399, tau 0.8390432878217345, ned 0.18231373272389825, exact 0.6376449192998409
- layoutreader: pages 4399, tau 0.872511857900041, ned 0.15743232161880008, exact 0.6787906342350534
- layoutreader-mirror: pages 4399, tau 0.8462139058811998, ned 0.18447303690382424, exact 0.6330984314616959
- naive: pages 4399, tau 0.8858194684098779, ned 0.13949732558107086, exact 0.7085701295749034
- naive-rtl: pages 4399, tau 0.8842513171943319, ned 0.14190952737257825, exact 0.7024323709934076
- xycut: pages 4399, tau 0.8826460227669425, ned 0.14371997461644762, exact 0.7026596953853148
- xycut-rtl: pages 4399, tau 0.8526622664453232, ned 0.17370391407860536, exact 0.6474198681518527
### arams (gold, line)
- columns: pages 313, tau 0.9549075631503746, ned 0.0002904443799012489, exact 0.6517571884984026
- columns-rtl: pages 313, tau 0.9593278833034355, ned 0.0011756082043621978, exact 0.65814696485623
- layoutreader: pages 313, tau 0.9751535649299228, ned 0.0020746027135803494, exact 0.65814696485623
- layoutreader-mirror: pages 313, tau 0.9790393579503179, ned 0.00266932215814005, exact 0.6805111821086262
- naive: pages 313, tau 0.9919641131198292, ned 0.0011756082043621978, exact 0.7284345047923323
- naive-rtl: pages 313, tau 0.991986795442831, ned 0.0011756082043621978, exact 0.7252396166134185
- xycut: pages 313, tau 0.9730255597376034, ned 0.0011756082043621978, exact 0.6869009584664537
- xycut-rtl: pages 313, tau 0.9741396005793842, ned 0.0011756082043621978, exact 0.6900958466453674

## To fill in after the run
- cBAD 2019 is silver: say how many pages had a ReadingOrder and how many equal the XML order (data_stats_cbad2019.json).
- PaddleOCR-VL scores cover matched GT items only; compare with naive@pvl-matched / columns@pvl-matched, not with the full-page rows.
- Reported numbers come only through read_paper leads; none are entered here.
