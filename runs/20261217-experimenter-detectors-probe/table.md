Probe set, 60 pages, boxes counted at score >= 0.3. s/page = inference loop only (model load excluded), batch as released; peak GPU MB = whole-GPU memory above idle, sampled every 1 s.

| method | s/page | peak GPU MB | median boxes | pages with 0 boxes | drawing | form | handwriting | paper | print | report |
|---|---|---|---|---|---|---|---|---|---|---|
| doclayout-yolo | 0.558 | 2814 | 4 | 2 | 2 | 5 | 1 | 14 | 4 | 9 |
| yolo-doclaynet | 0.225 | 3610 | 4 | 2 | 2 | 4 | 1 | 13 | 4 | 8 |
| aryn-deformable-detr | 0.488 | 24706 | 4 | 0 | 2 | 4 | 1 | 14 | 2 | 10 |
| docling-heron | 0.295 | 2554 | 28 | 0 | 28 | 74 | 8 | 19 | 46 | 28 |
| ours-doclayout-yolo-15ep | 0.300 | 918 | 3 | 2 | 2 | 2 | 1 | 14 | 2 | 11 |
| ours-rtdetrv2-r50-12ep | 0.133 | 6868 | 13 | 0 | 6 | 14 | 4 | 16 | 21 | 22 |

(per-type columns: median boxes per page)

Class shares of all kept boxes:

| method | Caption | Footnote | Formula | List-item | Page-footer | Page-header | Picture | Section-header | Table | Text | Title |
|---|---|---|---|---|---|---|---|---|---|---|---|
| doclayout-yolo | 0.04 | 0.01 | 0.01 | 0.04 | 0.05 | 0.05 | 0.12 | 0.11 | 0.04 | 0.51 | 0.02 |
| yolo-doclaynet | 0.02 | 0.01 | 0.02 | 0.00 | 0.06 | 0.05 | 0.14 | 0.09 | 0.06 | 0.52 | 0.02 |
| aryn-deformable-detr | 0.05 | 0.01 | 0.01 | 0.01 | 0.08 | 0.05 | 0.17 | 0.13 | 0.05 | 0.41 | 0.03 |
| docling-heron | 0.02 | 0.01 | 0.00 | 0.08 | 0.03 | 0.04 | 0.11 | 0.14 | 0.01 | 0.55 | 0.01 |
| ours-doclayout-yolo-15ep | 0.05 | 0.01 | 0.03 | 0.03 | 0.06 | 0.05 | 0.19 | 0.11 | 0.05 | 0.43 | 0.00 |
| ours-rtdetrv2-r50-12ep | 0.05 | 0.01 | 0.01 | 0.07 | 0.04 | 0.04 | 0.14 | 0.15 | 0.04 | 0.43 | 0.04 |
