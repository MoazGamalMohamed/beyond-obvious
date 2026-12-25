"""recolor.py CURVE FRAMES_DIR [first last OUT] : moves pink and violet out of a finished scene (colour rule: no flag-like mixes).
emerald: violet and pink become teal and green (aurora, disco). ruby: violet becomes teal, pink becomes red (film 6: the lines speak of a red aurora). dusk: pink becomes orange, violet becomes blue, grey between them (evening skies)."""
import glob
import os
import sys

import numpy as np
from multiprocessing import Pool
from PIL import Image
# hue in (-160..200 degrees), hue out, saturation factor: no jump anywhere
CURVE = {"emerald": ((-160, -95, -40, -20, -8, 0, 10, 25, 200), (200, 180, 134, 88, 50, 35, 28, 25, 200), (1,) * 9),
         "ruby": ((-160, -100, -64, -58.01, -58, -40, -20, 0, 10, 25, 200), (200, 184, 172, 168, 3, 2, 1, 3, 11, 25, 200), (1, 1, .55, .0, .0, .75, 1, 1, 1, 1, 1)),
         "dusk": ((-160, -125, -100, -80.01, -80, -62, -40, -12, 5, 200), (200, 212, 218, 222, 28, 28, 26, 17, 8, 200), (1, .95, .75, .0, .0, .85, 1.2, 1.1, 1, 1))}
# scene codes and their curve; python3 recolor.py CODE FRAMES_DIR does nothing for all others
RULE = {**{c: "emerald" for c in ["G06", "G09"]},
        **{"L%02d" % i: "ruby" for i in range(1, 16)},
        **{c: "dusk" for c in "G11 G12 H06 H07 H09 H10 H11 H12 H13 H14 H15 I01 I02 I03 I04 I05 I06 I07 I08 I09 I10 I11 I12 I13 I14 I15 J07 J10 N10 N14".split()}}
NAME = RULE.get(sys.argv[1], sys.argv[1])
if NAME not in CURVE:
    sys.exit(0)
C = CURVE[NAME]
OUT = sys.argv[5] if len(sys.argv) > 5 else None


def f(p):
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    M, m = a.max(-1), a.min(-1)
    d = np.maximum(M - m, 1e-3)
    h = np.where(M == R, ((G - B) / d) % 6, np.where(M == G, (B - R) / d + 2, (R - G) / d + 4)) * 60
    h = np.where(h > 200, h - 360, h)
    h2, sa = np.interp(h, C[0], C[1]) / 60, np.interp(h, C[0], C[2])
    lum = .30 * R + .59 * G + .11 * B
    k = lambda n: (n + h2) % 6
    q = np.stack([M - d * np.clip(np.minimum(k(n), 4 - k(n)), 0, 1) for n in (5, 3, 1)], -1)
    l2 = .30 * q[..., 0] + .59 * q[..., 1] + .11 * q[..., 2]                            # green looks brighter: bring the light back
    q = l2[..., None] + (q - l2[..., None]) * sa[..., None]
    amt = np.clip(np.abs((h2 * 60 - h + 180) % 360 - 180) / 25, 0, 1)                      # how far the hue moved
    amt = np.maximum(amt, 1 - np.minimum(1, sa))
    q *= (1 + (np.minimum(1.1, (lum * 1.08 + 1) / (l2 + 1)) - 1) * amt)[..., None]        # green looks brighter: bring the light back
    w = np.clip((d / np.maximum(M, 1) - .03) / .10, 0, 1)[..., None]                      # white and grey stay what they are
    q = a + w * (q - a)
    Image.fromarray(q.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, os.path.basename(p)) if OUT else p, compress_level=2)


if __name__ == "__main__":
    L = sorted(glob.glob(sys.argv[2] + "/c_*.png"))
    if len(sys.argv) > 4:
        L = [p for p in L if int(sys.argv[3]) <= int(os.path.basename(p)[2:7]) <= int(sys.argv[4])]
    done = sys.argv[2] + "/recolored"
    if not OUT and len(sys.argv) < 4:                                                    # never twice
        if os.path.exists(done):
            sys.exit(0)
        open(done, "w").close()
    with Pool(4) as P:
        P.map(f, L)
    print(len(L))
