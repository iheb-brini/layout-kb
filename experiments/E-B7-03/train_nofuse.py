"""Run DocLayout-YOLO's train.py unchanged, with Conv+BN fusing disabled for models that contain G2L_CRM.

Why (found on the DGX, 2026-11-28, clone 32a8ec27 = PyPI doclayout-yolo 0.0.4 for these files):
- After the last epoch, trainer.final_eval() calls the validator with the path of best.pt.
- validator.py skips fusing for G2L_CRM models only when it is given an nn.Module (its "HACK!" comment,
  "weight-shared dilated convolution cannot forward using fused conv2d and bn"). For a path,
  AutoBackend(fuse=True) fuses, BaseModel.fuse() deletes Conv.bn, and G2L_CRM.dilated_conv
  (nn/modules/g2l_crm.py line 36, `bn = self.dcv.bn`) fails: AttributeError 'Conv' object has no attribute 'bn'.
- The predictor always uses fuse=False (engine/predictor.py), which is why prediction works.
Fusing only folds BN into the conv weights for speed; skipping it leaves the outputs the same up to float
rounding. Nothing else in train.py or the clone is changed.

Usage: python train_nofuse.py /path/to/DocLayout-YOLO/train.py <train.py arguments...>
"""
import runpy
import sys

from doclayout_yolo.nn import tasks
from doclayout_yolo.nn.modules import G2L_CRM

_orig_fuse = tasks.BaseModel.fuse


def _fuse(self, verbose=True):
    if any(isinstance(m, G2L_CRM) for m in self.modules()):
        return self
    return _orig_fuse(self, verbose)


tasks.BaseModel.fuse = _fuse

train_py = sys.argv[1]
sys.argv = [train_py] + sys.argv[2:]
runpy.run_path(train_py, run_name="__main__")
