# E-B6-01 close-out: four VLM parsers on the 60-page probe set (2026-12-17)

No ground truth, so nothing is scored. The question is what layout each parser outputs on the same 60 pages, at what time and memory cost.
- All four parsers ran on all 60 pages with 0 failures, at batch 1.
- PaddleOCR-VL, MinerU2.5 and GLM-OCR ran on GPU 1. dots.ocr ran on GPU 5 after another user's job took GPU 1; both are A100-SXM4 40 GB.
- About 2 GPU-hours in total, smoke tests included.
- Pack: `experiments/E-B6-01/` (`run_probe.sh`, `probe_infer.py`, `probe_report.py`; README "Part 3").

| Parser | s/page median (max) | Total | Peak VRAM (process) | Median boxes (max) | Pages with an order |
|---|---|---|---|---|---|
| PaddleOCR-VL (full pipeline) | 39.0 (369) | 71 min | 15,156 MiB | 11.5 (186) | 44/60 |
| MinerU2.5 (Stage I layout) | 7.7 (131) | 11 min | 3,226 MiB | 12 (273) | 60/60 |
| GLM-OCR (layout stage, PP-DocLayoutV3) | 0.13 (1.1) | 10 s | 1,550 MiB | 8.5 (155) | 60/60 |
| dots.ocr (layout-only prompt) | 13.5 (190) | 24 min | 11,476 MiB | 14 (210) | 60/60 |

## Findings

1. **Forms and handwritten pages often become one big table.** This is the same collapse the DocLayNet detectors show in E-B2-01. Pages with a non-image box covering at least half the page:
   - PaddleOCR-VL 13 (4 IRS/GSA forms, the invoice, the Qur'an folio);
   - GLM-OCR 9;
   - MinerU2.5 7;
   - dots.ocr 4. dots.ocr instead splits forms into fields: a median of 25.5 boxes per form page, against 4–9.5 for the others.
2. **PaddleOCR-VL gives no reading order on 16 pages.** It orders only text-like blocks, so pages holding only tables, charts or images get none.
3. **Right-to-left order:** on the Arabic three-column Al-Ahram page, only dots.ocr starts at the right column (first box at x = 0.89 of the width; Spearman rho(order, x) = −0.44). The other three start at the left column.
4. **Speed follows different things:**
   - PaddleOCR-VL's time follows the amount of text, because it recognises every block: 124 s median on old prints, 369 s on a 186-block newspaper page, under 1 s on drawings.
   - dots.ocr's time follows the number of boxes it writes, up to 6,629 tokens. No page hit the 8,192-token cap, and every answer parsed as JSON.
   - GLM-OCR's layout stage is a plain detector at about 0.13 s per page.
5. **Empty page:** PaddleOCR-VL found nothing on drawing-08 (steam engine); the others found 2 boxes each.

## Caveat

Peak VRAM is the process high-water mark including the allocator cache. It never goes down, so the per-page peak says little, especially for PaddleOCR-VL.

## Files

config.yaml, command.txt, env.txt, log.txt, metrics.json, table.md, per-page.csv, examples/ (6 sheets, credits in examples/README.md).
Raw parser outputs are on Drive: experiments/E-B6-01/E-B6-01-probe-outputs.tar.zst (md5 e490e414c87f4147b0240921eb44c3e6).
