"""Fill the frames render.py left out (--step 2) from their two neighbours: python tween.py FRAMES_DIR [rife49.onnx]

RIFE 4.9 (MIT). Checked on scene 1: mean difference to the truly rendered frame 0.7-1.0 of 255. A frame is only made when both
neighbours exist; render.py renders both sides of every cut, so nothing is blended across a cut. The k_*.json of the earlier frame is reused."""
import glob
import os
import shutil
import sys

import numpy as np
import onnxruntime as ort
from PIL import Image

D = sys.argv[1]
S = ort.InferenceSession(sys.argv[2] if len(sys.argv) > 2 else "/tmp/rf/rife49.onnx", providers=["CUDAExecutionProvider", "CPUExecutionProvider"])


def load(p):
    a = np.asarray(Image.open(p).convert("RGB"), np.float32) / 255
    h, w = a.shape[:2]
    return np.pad(a, ((0, -h % 32), (0, -w % 32), (0, 0)), mode="edge").transpose(2, 0, 1)[None], h, w


have = {int(os.path.basename(p)[2:7]) for p in glob.glob(D + "/c_*.png")}
gaps = [f for f in range(min(have), max(have)) if f not in have]
hole = [f for f in gaps if f - 1 not in have or f + 1 not in have]
print(len(gaps), "to make;", len(hole), "with a missing neighbour", hole[:10])
for f in gaps:
    if f in hole:
        continue
    (a, h, w), (b, _, _) = load(f"{D}/c_{f - 1:05d}.png"), load(f"{D}/c_{f + 1:05d}.png")
    r = S.run(None, {"img0": a, "img1": b, "timestep": np.array([.5], np.float32)})[0][0].transpose(1, 2, 0)[:h, :w]
    Image.fromarray((r.clip(0, 1) * 255 + .5).astype("uint8")).save(f"{D}/c_{f:05d}.png.part", "PNG", compress_level=1)
    if os.path.exists(f"{D}/k_{f - 1:05d}.json"):
        shutil.copy(f"{D}/k_{f - 1:05d}.json", f"{D}/k_{f:05d}.json")
    os.replace(f"{D}/c_{f:05d}.png.part", f"{D}/c_{f:05d}.png")
    with open(f"{D}/made.txt", "a") as h:              # smear.py checks these
        h.write(f"{f}\n")
sys.exit(bool(hole))
