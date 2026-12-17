COCO mAP@[.5:.95] in percent (AP50 in brackets); one scorer (E-B2-02 eval_coco.py) for every cell.

| method | doclaynet native | doclaynet agnostic | m6doc mapped-ignore | m6doc mapped-drop | m6doc agnostic | d4la mapped-ignore | d4la mapped-drop | d4la agnostic | M6Doc s/page | peak GPU MB |
|---|---|---|---|---|---|---|---|---|---|---|
| doclayout-yolo | 76.3 (90.5) | 81.9 (95.1) | 23.7 (38.4) | 23.4 (37.7) | 42.2 (60.1) | 17.7 (24.9) | 15.9 (21.9) | 42.1 (58.1) | 0.184 | 2814 |
| yolo-doclaynet | 77.3 (88.4) | 85.0 (95.9) | 21.5 (33.4) | 21.1 (32.8) | 43.4 (60.6) | 14.1 (19.1) | 13.0 (17.3) | 44.9 (62.6) | 0.154 | 3610 |
| aryn-deformable-detr | 74.4 (90.8) | 81.1 (95.1) | 21.9 (36.2) | 21.5 (35.5) | 38.9 (56.8) | 16.3 (24.6) | 14.7 (22.0) | 37.9 (55.3) | 0.365 | 24964 |
| docling-heron | 68.9 (86.2) | 78.4 (94.5) | 32.0 (51.2) | 31.5 (50.2) | 46.6 (63.9) | 35.4 (45.7) | 32.0 (40.8) | 47.9 (58.9) | 0.230 | 2562 |
| ours-doclayout-yolo-15ep | 74.5 (90.0) | 80.7 (94.6) | 22.8 (36.2) | 22.4 (35.5) | 39.7 (56.7) | 13.2 (20.6) | 11.2 (17.2) | 35.0 (51.7) | 0.159 | 922 |
| ours-rtdetrv2-r50-12ep | 76.3 (91.1) | 82.2 (95.3) | 25.7 (41.1) | 25.2 (40.3) | 42.8 (59.8) | 22.1 (32.3) | 20.0 (28.9) | 45.7 (63.4) | 0.031 | 6878 |

Rank per view (1 = best mAP):

| method | doclaynet native | doclaynet agnostic | m6doc mapped-ignore | m6doc mapped-drop | m6doc agnostic | d4la mapped-ignore | d4la mapped-drop | d4la agnostic |
|---|---|---|---|---|---|---|---|---|
| doclayout-yolo | 3 | 3 | 3 | 3 | 4 | 3 | 3 | 4 |
| yolo-doclaynet | 1 | 1 | 6 | 6 | 2 | 5 | 5 | 3 |
| aryn-deformable-detr | 5 | 4 | 5 | 5 | 6 | 4 | 4 | 5 |
| docling-heron | 6 | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| ours-doclayout-yolo-15ep | 4 | 5 | 4 | 4 | 5 | 6 | 6 | 6 |
| ours-rtdetrv2-r50-12ep | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 |

Kendall tau (tau-a) of each view's mAP ranking against DocLayNet native: doclaynet/native 1.0, doclaynet/agnostic 0.867, m6doc/mapped-ignore -0.2, m6doc/mapped-drop -0.2, m6doc/agnostic 0.333, d4la/mapped-ignore -0.2, d4la/mapped-drop -0.2, d4la/agnostic 0.067
