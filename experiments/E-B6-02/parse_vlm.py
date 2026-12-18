"""Parse the raw text answers of the two VLMs into boxes in original-image pixels. Standard library only.

Every page gets one parse status:
  ok          the documented format parsed as a whole (Qwen: json.loads / ast.literal_eval of the list;
              InternVL: at least one <ref>..</ref><box>..</box> pair and nothing left over that looks like a box)
  salvaged    the whole answer did not parse (usually cut off at the token cap or broken JSON), or it used another
              format (e.g. 'label: [x1, y1, x2, y2]' lines, parse_label_lines), but elements were recovered by regex
  empty       the answer parsed but holds no element
  unparsable  no element could be recovered (counted as a failed page; it scores as a page with no boxes)

Coordinates:
  Qwen2.5-VL  absolute pixels of the resized model input (image_grid_thw * 14), so x * W / in_w, y * H / in_h
  InternVL3   0-1000 of the image width / height, so x * W / 1000, y * H / 1000
Boxes are then clipped to the image; boxes with zero width or height after clipping are dropped and counted.
Reversed corners (x2 < x1) are swapped and counted.
"""
import ast
import json
import re

NUM = r"-?\d+(?:\.\d+)?"
QWEN_OBJ = re.compile(
    r"\{[^{}]*?\"bbox_2d\"\s*:\s*\[\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*\]"
    r"[^{}]*?\"label\"\s*:\s*\"([^\"]*)\"[^{}]*?\}"
    r"|\{[^{}]*?\"label\"\s*:\s*\"([^\"]*)\"[^{}]*?\"bbox_2d\"\s*:\s*\[\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*,\s*("
    + NUM + r")\s*,\s*(" + NUM + r")\s*\][^{}]*?\}", re.S)
REF_BOX = re.compile(r"<ref>(.*?)</ref>\s*<box>(.*?)</box>", re.S)
LINE = re.compile(r"^\s*[-*\u2022]?\s*([A-Za-z][A-Za-z_ \-]{0,40}?)\s*:\s*(.*)$")
LOOSE4 = re.compile(r"(" + NUM + r")\s*,\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*,\s*(" + NUM + r")")
BOX4 = re.compile(r"\[\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*,\s*(" + NUM + r")\s*\]")


def strip_fence(t):
    t = t.strip()
    m = re.search(r"```(?:json)?\s*(.*?)(?:```|$)", t, re.S)
    return m.group(1).strip() if m else t


def _qwen_elements(obj):
    """Accept a list of dicts, or a dict wrapping such a list."""
    if isinstance(obj, dict):
        lists = [v for v in obj.values() if isinstance(v, list)]
        obj = lists[0] if len(lists) == 1 else [obj]
    if not isinstance(obj, list):
        return None
    out = []
    for e in obj:
        if not isinstance(e, dict):
            continue
        b = e.get("bbox_2d", e.get("bbox"))
        lab = e.get("label", e.get("category", ""))
        if isinstance(b, (list, tuple)) and len(b) == 4 and all(isinstance(v, (int, float)) for v in b):
            out.append((str(lab), [float(v) for v in b]))
    return out


def parse_qwen_text(text):
    """-> (status, [(label, [x1, y1, x2, y2]) in model-input pixels])"""
    body = strip_fence(text)
    for loader in (json.loads, ast.literal_eval):
        try:
            els = _qwen_elements(loader(body))
        except Exception:
            continue
        if els is not None:
            return ("ok" if els else "empty"), els
    els = []
    for m in QWEN_OBJ.finditer(body):
        g = m.groups()
        if g[0] is not None:
            els.append((g[4], [float(v) for v in g[0:4]]))
        else:
            els.append((g[5], [float(v) for v in g[6:10]]))
    return ("salvaged" if els else "unparsable"), els


def parse_label_lines(text):
    """Salvage for answers written as 'label: [x1, y1, x2, y2], [..]' lines (seen for InternVL3 in the smoke test, which
    copied the layout of the label list in the prompt instead of <ref>/<box>). Every run of four numbers after
    'label:' on the same line is a box; brackets may be missing or unbalanced. Lines without a label are ignored."""
    els = []
    for line in text.splitlines():
        m = LINE.match(line)
        if not m:
            continue
        for b in LOOSE4.finditer(m.group(2)):
            els.append((m.group(1).strip(), [float(v) for v in b.groups()]))
    return els


def parse_internvl_text(text):
    """-> (status, [(label, [x1, y1, x2, y2]) in 0-1000])"""
    els, n_box_strings = [], 0
    for m in REF_BOX.finditer(text):
        lab = m.group(1).strip()
        for b in BOX4.finditer(m.group(2)):
            els.append((lab, [float(v) for v in b.groups()]))
    total_boxes = len(BOX4.findall(text))
    complete = bool(els) and total_boxes == len(els)
    if els:
        return ("ok" if complete else "salvaged"), els
    # fallback: the model answered in another format (JSON, or 'label: [box]' lines); recover boxes, mark it salvaged
    st, q = parse_qwen_text(text)
    if q:
        return "salvaged", q
    q = parse_label_lines(text)
    if q:
        return "salvaged", q
    if "<ref>" not in text and total_boxes == 0 and st == "empty":
        return "empty", []
    return "unparsable", []


def to_pixels(els, sx, sy, W, H):
    """Scale, fix reversed corners, clip, drop degenerate boxes. Returns (boxes, counts)."""
    out, c = [], {"swapped": 0, "degenerate": 0, "clipped": 0}
    for lab, (x1, y1, x2, y2) in els:
        x1, x2, y1, y2 = x1 * sx, x2 * sx, y1 * sy, y2 * sy
        if x2 < x1 or y2 < y1:
            c["swapped"] += 1
            x1, x2 = min(x1, x2), max(x1, x2)
            y1, y2 = min(y1, y2), max(y1, y2)
        cx1, cy1, cx2, cy2 = max(0.0, x1), max(0.0, y1), min(float(W), x2), min(float(H), y2)
        if (cx1, cy1, cx2, cy2) != (x1, y1, x2, y2):
            c["clipped"] += 1
        if cx2 - cx1 < 1 or cy2 - cy1 < 1:
            c["degenerate"] += 1
            continue
        out.append({"label": lab, "bbox": [round(cx1, 1), round(cy1, 1), round(cx2, 1), round(cy2, 1)]})
    return out, c


def parse_record(r):
    """r = raw record written by vlm_infer.py. -> dict(status, boxes in image pixels, counts)."""
    W, H = r["width"], r["height"]
    if r.get("error"):
        return {"status": "error", "boxes": [], "counts": {}}
    if r["model"] == "qwen":
        st, els = parse_qwen_text(r["output"])
        sx, sy = W / r["input_width"], H / r["input_height"]
    else:
        st, els = parse_internvl_text(r["output"])
        sx, sy = W / 1000.0, H / 1000.0
    boxes, c = to_pixels(els, sx, sy, W, H)
    c["elements_parsed"] = len(els)
    return {"status": st, "boxes": boxes, "counts": c}
