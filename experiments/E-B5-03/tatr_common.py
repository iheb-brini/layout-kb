"""Shared helpers for the E-B5-03 TATR scripts.

Model building follows table-transformer src/inference.py (TableExtractionPipeline.__init__):
config JSON -> type('Args', ...) -> detr models.build_model(args). The checkpoint is loaded with
strict=True so that a key or shape mismatch fails loudly; src/main.py get_model instead keeps only the
matching keys silently, which would hide a wrong checkpoint.
"""
import json
import os
import sys


def add_tatr_paths(src):
    """src = clone of github.com/microsoft/table-transformer. Puts src/ and detr/ first on sys.path."""
    src = os.path.abspath(src)
    for p in (os.path.join(src, "detr"), os.path.join(src, "src")):
        if p not in sys.path:
            sys.path.insert(0, p)
    os.environ.setdefault("MPLBACKEND", "Agg")


def load_model(src, config_path, weights, device):
    add_tatr_paths(src)
    import torch
    from models import build_model

    with open(config_path) as f:
        cfg = json.load(f)
    args = type("Args", (object,), cfg)
    args.device = device
    model, _, _ = build_model(args)
    sd = torch.load(weights, map_location="cpu")
    if isinstance(sd, dict) and "model_state_dict" in sd:  # src/main.py training checkpoint (model.pth)
        sd = sd["model_state_dict"]
    model.load_state_dict(sd, strict=True)
    model.to(device)
    model.eval()
    return model, cfg


def box_to_points(b):
    """GloSAT ICDAR Coords order, as dla/src/xml_utils.py box_to_item writes it."""
    x0, y0, x1, y1 = (int(round(v)) for v in b)
    return f"{x0},{y0} {x0},{y1} {x1},{y0} {x1},{y1}"
