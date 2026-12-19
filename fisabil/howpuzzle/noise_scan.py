"""python noise_scan.py FRAMES_DIR [thr] -> frames whose raw render has checker / speckle noise (z-fighting,
shadow grain, aliasing), with the worst 64x64 block. Smooth cartoon surfaces score ~0."""
import os, sys
import numpy as np
from PIL import Image
fr = sys.argv[1]
thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.02
bad = 0
for f in sorted(x for x in os.listdir(fr) if x.startswith("c_")):
    a = np.asarray(Image.open(os.path.join(fr, f)).convert("L"), np.float32) / 255
    # second differences, aligned on the interior pixel grid (h-2, w-2)
    dx = (a[1:-1, 2:] - 2 * a[1:-1, 1:-1] + a[1:-1, :-2])
    dy = (a[2:, 1:-1] - 2 * a[1:-1, 1:-1] + a[:-2, 1:-1])
    # checker / speckle: curvature in BOTH directions that flips sign pixel to pixel (an edge only bends one way)
    sx = np.sign(dx); sy = np.sign(dy)
    alt = (sx[1:, 1:] != sx[1:, :-1]) & (sy[1:, 1:] != sy[:-1, 1:])
    m = (np.minimum(np.abs(dx), np.abs(dy))[1:, 1:] > 0.035) & alt
    B = 32
    hb, wb = m.shape[0] // B, m.shape[1] // B
    blk = m[: hb * B, : wb * B].reshape(hb, B, wb, B).mean((1, 3))
    i, j = np.unravel_index(blk.argmax(), blk.shape)
    s = float(blk.max())
    flag = s > thr
    bad += flag
    print(f"{f} worst block {s:.3f} at x={j * B} y={i * B} {'NOISE' if flag else ''}", flush=True)
print("frames with noise:", bad)
