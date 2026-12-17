#!/usr/bin/env bash
# One venv for the six detectors of E-B2-01/E-B2-03 (saves ~20 GB of home quota against one venv per method).
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
export PIP_NO_CACHE_DIR=1
( cd "$B204" && SKIP_DOCLAYNET=1 SKIP_DETR=1 bash setup.sh )
"$PY" -m pip install --quiet -c "$ENVS/e-b2-04-constraints.txt" transformers==4.57.6 timm==1.0.19 ultralytics==8.4.212 \
  faster-coco-eval==1.7.2 pyyaml tensorboard scipy packaging pycocotools
"$PY" -c "from transformers import RTDetrV2ForObjectDetection, DeformableDetrForObjectDetection; from doclayout_yolo import YOLOv10; import ultralytics; print('shared detector venv ok')"
# Released weights at the E-B2-02 pins (repo, revision, sha256 of the weight file), downloaded with the shared venv.
"$PY" -I - "$W" <<'PYEOF'
import hashlib, os, sys
from huggingface_hub import hf_hub_download
W = sys.argv[1]
PINS = [  # experiments/E-B2-02/setup.sh, hf_get lines
  ("juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained", "51b2c54a642013022382c3d2bd76e84b07656b4a", "doclayout-yolo-doclaynet-docsynth",
   ["doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt"], "0ddfc7f411ec23aab661091ca8da6b25abe7bdce6afa3a515811c92d7ccfb1db"),
  ("hantian/yolo-doclaynet", "49b97586dbd3bdae169e8f5e165710d0facf5f1e", "hantian-yolo-doclaynet",
   ["yolo26l-doclaynet.pt", "README.md"], "073e36227b23d9125636a68babbdf5ae0326581f5464cdbb160c0a15cc2ce95b"),
  ("Aryn/deformable-detr-DocLayNet", "d5503a90ae08dd43565de6984a5dd7924cad2400", "aryn-deformable-detr-doclaynet",
   ["model.safetensors", "config.json", "preprocessor_config.json", "README.md"], "e3861d34685d3b36e5f38370597daf98fb2f98a852cfa5c125035057ded06809"),
  ("docling-project/docling-layout-heron", "8f39ad3c0b4c58e9c2d2c84a38465abf757272d8", "docling-layout-heron",
   ["model.safetensors", "config.json", "preprocessor_config.json", "README.md"], "00333a43451945aaf89db8ca9c0a17e75d1537c17db60fdb91aa95f4c7929e0c"),
]
for repo, rev, d, files, sha in PINS:
    dest = os.path.join(W, d)
    if os.path.exists(os.path.join(dest, ".ok")):
        print("ready", repo); continue
    for f in files:
        hf_hub_download(repo_id=repo, filename=f, revision=rev, local_dir=dest)
    h = hashlib.sha256(open(os.path.join(dest, files[0]), "rb").read()).hexdigest()
    assert h == sha, (repo, h)
    open(os.path.join(dest, ".ok"), "w").write(f"{repo}@{rev}\n")
    print("ok", repo)
PYEOF
