#!/usr/bin/env python3
"""Run an RT-DETRv2 checkpoint (lyuwenyu/RT-DETR, rtdetrv2_pytorch) on a DocLayNet COCO split and
write COCO results JSON for ../E-B2-02/eval_coco.py.

Model loading follows rtdetrv2_pytorch/references/deploy/rtdetrv2_torch.py at the pinned commit:
YAMLConfig(config, resume=ckpt); state = ckpt["ema"]["module"] if present else ckpt["model"];
cfg.model.deploy(); cfg.postprocessor.deploy() -> (labels, boxes, scores); input Resize((640, 640)) + ToTensor;
orig_target_sizes = [w, h]. Boxes come back as xyxy in original pixels (rtdetr_postprocessor.py).

With remap_mscoco_category: False, CocoDetection uses category_id itself as the label
(src/data/dataset/coco_dataset.py, ConvertCocoPolysToMask), so the predicted label is the DocLayNet
category_id (1..11) and num_classes is 12 (index 0 unused).
"""
import argparse
import json
import os
import sys
import time


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rtdetr-dir", required=True, help=".../RT-DETR/rtdetrv2_pytorch")
    ap.add_argument("--config", required=True)
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--gt", required=True)
    ap.add_argument("--img-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--size", type=int, default=640, help="eval_spatial_size of the config")
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    sys.path.insert(0, os.path.abspath(args.rtdetr_dir))
    import torch
    import torch.nn as nn
    import torchvision.transforms as T
    from PIL import Image
    from src.core import YAMLConfig

    cfg = YAMLConfig(args.config, resume=args.ckpt)
    ckpt = torch.load(args.ckpt, map_location="cpu")
    state = ckpt["ema"]["module"] if "ema" in ckpt else ckpt["model"]
    cfg.model.load_state_dict(state)

    class Model(nn.Module):
        def __init__(self):
            super().__init__()
            self.model = cfg.model.deploy()
            self.postprocessor = cfg.postprocessor.deploy()

        def forward(self, images, orig_target_sizes):
            return self.postprocessor(self.model(images), orig_target_sizes)

    model = Model().to(args.device).eval()

    with open(args.gt) as f:
        gt = json.load(f)
    valid = {c["id"] for c in gt["categories"]}
    images = gt["images"][: args.limit] if args.limit else gt["images"]
    tf = T.Compose([T.Resize((args.size, args.size)), T.ToTensor()])

    class DS(torch.utils.data.Dataset):
        def __len__(self):
            return len(images)

        def __getitem__(self, i):
            im = Image.open(os.path.join(args.img_dir, images[i]["file_name"])).convert("RGB")
            w, h = im.size
            return tf(im), torch.tensor([w, h]), i

    dl = torch.utils.data.DataLoader(DS(), batch_size=args.batch, num_workers=args.workers, shuffle=False)
    results, t0 = [], time.time()
    with torch.no_grad():
        for x, sizes, idx in dl:
            labels, boxes, scores = model(x.to(args.device), sizes.to(args.device))
            for b in range(len(idx)):
                image_id = images[int(idx[b])]["id"]
                for lab, box, s in zip(labels[b].tolist(), boxes[b].tolist(), scores[b].tolist()):
                    if int(lab) not in valid:
                        continue
                    x0, y0, x1, y1 = box
                    results.append({"image_id": image_id, "category_id": int(lab),
                                    "bbox": [round(x0, 2), round(y0, 2), round(x1 - x0, 2), round(y1 - y0, 2)],
                                    "score": round(float(s), 5)})
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(results, f)
    dt = time.time() - t0
    print(f"wrote {len(results)} detections for {len(images)} images to {args.out} in {dt:.0f} s")


if __name__ == "__main__":
    main()
