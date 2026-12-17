"""Known-answer checks for regionscore.py on a made-up page: two columns of two paragraphs each.

    python test_score.py
"""
import numpy as np

import regionscore as S


def box(x0, y0, x1, y1):
    return [[x0, y0], [x1 - 1, y0], [x1 - 1, y1 - 1], [x0, y1 - 1]]


H, W = 400, 400
fg = np.zeros((H, W), bool)
refs = [box(20, 20, 180, 180), box(20, 220, 180, 380), box(220, 20, 380, 180), box(220, 220, 380, 380)]
for x0, y0, x1, y1 in [(20, 20, 180, 180), (20, 220, 180, 380), (220, 20, 380, 180), (220, 220, 380, 380)]:
    fg[y0:y1:4, x0:x1] = True          # "text lines": every 4th row inked


def check(name, got, **want):
    for k, v in want.items():
        assert abs(got[k] - v) < 1e-9, f"{name}: {k} = {got[k]}, want {v}"
    print(f"{name:26s} ok")


# perfect: same boxes, padded by 5 px (fg-based IoU ignores the margin, area IoU does not drop below 0.5)
pad = [box(15, 15, 185, 185), box(15, 215, 185, 385), box(215, 15, 385, 185), box(215, 215, 385, 385)]
r = S.score_page(fg, refs, pad)
a = S.aggregate([r])
check("perfect", a, pix_P=1.0, pix_R=1.0, obj_F1_fg=1.0, obj_F1_area=1.0, split_refs=0, merge_preds=0, mIoU=1.0)

# one region for the page (collapse): 1 merge of 4, side by side; pixel precision 1/4, recall 1
r = S.score_page(fg, refs, [box(0, 0, 400, 400)])
a = S.aggregate([r])
check("collapse", a, pix_P=0.25, pix_R=1.0, obj_F1_fg=0.0, merge_preds=1, merged_refs=4, side_merges=1, split_refs=0)

# each column as one region: 2 merges, neither side by side (paragraphs stacked)
r = S.score_page(fg, refs, [box(10, 10, 190, 390), box(210, 10, 390, 390)])
a = S.aggregate([r])
check("columns", a, pix_P=0.5, pix_R=1.0, merge_preds=2, merged_refs=4, side_merges=0, tp_fg=2)   # IoU exactly 0.5 counts as a match

# first paragraph split in three (13, 13 and 14 of its 40 lines): 1 split, pixel recall (3 + 14/40) / 4,
# object: none of the thirds reaches IoU 0.5, so 3 of 6 preds and 3 of 4 refs match
halves = [box(20, 20, 180, 72), box(20, 72, 180, 124), box(20, 124, 180, 180)] + pad[1:]
r = S.score_page(fg, refs, halves)
a = S.aggregate([r])
check("split", a, split_refs=1, split_pieces=3, merge_preds=0, pix_P=1.0, pix_R=(3 + 14 / 40) / 4, tp_fg=3)

# a picture region (dontcare) and a prediction on it are ignored; a prediction on blank paper has no fg -> ignored
fg2 = fg.copy()
fg2[190:210, 190:210] = True
dc = np.zeros((H, W), bool)
dc[185:215, 185:215] = True
r = S.score_page(fg2, refs, pad + [box(188, 188, 212, 212), box(0, 390, 10, 400)], dc)
a = S.aggregate([r])
check("dontcare + empty", a, n_pred_ignored=2, n_pred_kept=4, obj_F1_fg=1.0, false_preds=0)

# a whole-page region on a page that is mostly picture: most of its ink is don't-care, but it holds the
# text, so it is kept (a merge of everything), not ignored (which would make every paragraph a miss)
fg4 = fg.copy()
fg4[0:20, :] = True
fg4[380:400, :] = True
dc4 = np.zeros((H, W), bool)
dc4[0:20, :] = True
dc4[380:400, :] = True
r = S.score_page(fg4, refs, [box(0, 0, 400, 400), box(0, 0, 400, 20)], dc4)
a = S.aggregate([r])
check("picture page collapse", a, n_pred_ignored=1, n_pred_kept=1, merge_preds=1, merged_refs=4, missed_refs=0)

# a missed paragraph, a false detection on noise outside every reference
fg3 = fg.copy()
fg3[392:396, 100:300] = True
r = S.score_page(fg3, refs, pad[:3] + [box(100, 390, 300, 398)])
a = S.aggregate([r])
check("miss + false", a, missed_refs=1, false_preds=1, tp_fg=3)
print("all checks passed")
