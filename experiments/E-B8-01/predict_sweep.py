#!/usr/bin/env python3
"""Run one detector over the subset under several degradations (applied in memory) and write COCO results.

The model call copies E-B2-04's predict_yolo.py and predict_detr.py, so `clean` gives the same boxes as those scripts.
Finished conditions are skipped, so a stopped run can be restarted. --device is the PHYSICAL GPU id for both
families (DocLayout-YOLO's select_device overwrites CUDA_VISIBLE_DEVICES; see E-B2-04/common.sh).
--seed-offset K (default 0) changes the noise draw (degrade.py); with K > 0 the files are pred-<condition>.sK.json,
so the seed-0 files keep their old names.
"""
import argparse
import json
import os
import sys
import time

os.environ.setdefault("CUDA_DEVICE_ORDER", "PCI_BUS_ID")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import degrade  # noqa: E402


def xywh(b):
    return [round(b[0], 2), round(b[1], 2), round(b[2] - b[0], 2), round(b[3] - b[1], 2)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--family", choices=["yolo", "detr"], required=True)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--config", help="detr only")
    ap.add_argument("--rtdetr-dir", help="detr only")
    ap.add_argument("--gt", required=True)
    ap.add_argument("--img-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--conditions", nargs="+", default=degrade.CONDITIONS)
    ap.add_argument("--device", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--seed-offset", type=int, default=0)
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)

    import numpy as np
    import torch
    from PIL import Image

    gt = json.load(open(a.gt))
    images = gt["images"][: a.limit] if a.limit else gt["images"]

    if a.family == "yolo":
        from doclayout_yolo import YOLOv10
        name2id = {c["name"]: c["id"] for c in gt["categories"]}
        model = YOLOv10(a.weights)
        names = model.names if isinstance(model.names, dict) else dict(enumerate(model.names))
        cls2cat = {int(k): name2id[v] for k, v in names.items()}
    else:
        sys.path.insert(0, os.path.abspath(a.rtdetr_dir))
        import torchvision.transforms as T
        from src.core import YAMLConfig
        cfg = YAMLConfig(a.config, resume=a.weights)
        ck = torch.load(a.weights, map_location="cpu")
        cfg.model.load_state_dict(ck["ema"]["module"] if "ema" in ck else ck["model"])
        dev = f"cuda:{a.device}"
        net, post = cfg.model.deploy().to(dev).eval(), cfg.postprocessor.deploy().to(dev).eval()
        tf = T.Compose([T.Resize((640, 640)), T.ToTensor()])
        valid = {c["id"] for c in gt["categories"]}

    class DS(torch.utils.data.Dataset):
        def __init__(self, cond):
            self.cond = cond

        def __len__(self):
            return len(images)

        def __getitem__(self, i):
            im = Image.open(os.path.join(a.img_dir, images[i]["file_name"])).convert("RGB")
            im = degrade.apply(im, self.cond, images[i]["id"], a.seed_offset)
            if a.family == "yolo":
                return i, np.ascontiguousarray(np.asarray(im)[:, :, ::-1])  # BGR, as cv2.imread gives predict(path)
            return i, tf(im), torch.tensor(im.size)

    for cond in a.conditions:
        key = cond if a.seed_offset == 0 else f"{cond}.s{a.seed_offset}"
        out = f"{a.out_dir}/pred-{key}.json"
        if os.path.exists(out):
            print(f"skip {cond}: {out} exists", flush=True)
            continue
        res, t0 = [], time.time()
        if a.family == "yolo":
            dl = torch.utils.data.DataLoader(DS(cond), batch_size=None, num_workers=a.workers)
            for i, arr in dl:
                arr = arr.numpy() if torch.is_tensor(arr) else arr
                b = model.predict(arr, imgsz=1120, conf=0.001, max_det=300, device=a.device, verbose=False)[0].boxes
                if b is None or not len(b):
                    continue
                for box, s, c in zip(b.xyxy.cpu().tolist(), b.conf.cpu().tolist(), b.cls.cpu().tolist()):
                    res.append({"image_id": images[int(i)]["id"], "category_id": cls2cat[int(c)],
                                "bbox": xywh(box), "score": round(float(s), 5)})
        else:
            dl = torch.utils.data.DataLoader(DS(cond), batch_size=32, num_workers=a.workers)
            with torch.no_grad():
                for idx, x, sizes in dl:
                    labels, boxes, scores = post(net(x.to(dev)), sizes.to(dev))
                    for k in range(len(idx)):
                        for lab, box, s in zip(labels[k].tolist(), boxes[k].tolist(), scores[k].tolist()):
                            if int(lab) in valid:
                                res.append({"image_id": images[int(idx[k])]["id"], "category_id": int(lab),
                                            "bbox": xywh(box), "score": round(float(s), 5)})
        with open(out + ".tmp", "w") as f:
            json.dump(res, f)
        os.replace(out + ".tmp", out)
        print(f"{key}: {len(res)} boxes, {len(images)} pages, {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
