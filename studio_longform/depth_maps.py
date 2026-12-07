# -*- coding: utf-8 -*-
"""Depth maps for the cinematic parallax camera (lf_media.draw_photo_cine).

For every photo the selected film (LF_TOPIC) uses, estimate relative depth with
Depth-Anything-V2-Small (Apache-2.0, runs on CPU) and save
assets/media/<slug>.depth.png (16-bit, 960x540, brighter = nearer).
Idempotent: skips maps that already exist. Run after fetch_media.py.
"""
import os, sys
import numpy as np
from PIL import Image
from lf_topic import queries, T
import lf_media as med

MODEL = "depth-anything/Depth-Anything-V2-Small-hf"


def main():
    if not getattr(T, "CINEMATIC", False):
        print("topic is not cinematic; no depth maps needed"); return 0
    todo = [q for q, _ in queries() if not med.is_clip(q) and med.has(q) and not os.path.exists(med.depth_path(q))]
    print(f"{len(todo)} depth maps to make", flush=True)
    if not todo:
        return 0
    from transformers import pipeline
    est = pipeline("depth-estimation", model=MODEL, device=-1)
    for i, q in enumerate(todo, 1):
        im = Image.open(med.path_for(q)).convert("RGB")
        d = est(im)["predicted_depth"]
        d = np.asarray(d.squeeze().float().numpy(), dtype=np.float32)
        lo, hi = np.percentile(d, 1), np.percentile(d, 99)
        d = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1)
        import cv2
        d = cv2.resize(d, (960, 540), interpolation=cv2.INTER_LINEAR)
        cv2.imwrite(med.depth_path(q), (d * 65535).astype(np.uint16))
        print(f"  [{i}/{len(todo)}] {q}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
