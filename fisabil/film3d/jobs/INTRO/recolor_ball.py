"""python3 recolor_ball.py DIR : the arrow field of topology lecture 3, violet and pink turned into amber (blue - white - amber instead of blue - violet - pink)"""
import glob
import sys

import numpy as np
from PIL import Image


def go(p):
    im = Image.open(p).convert("RGB")
    h, s, v = (np.asarray(c).astype(np.float32) for c in im.convert("HSV").split())
    hh = np.where(h < 40, h + 256, h)                     # one line from blue (140) over violet (190) and pink (240) to red (262)
    warm = hh >= 158
    x = np.clip((hh - 158) / 95, 0, 1)
    h2 = np.where(warm & (hh < 290), 25 - 12 * x, h)
    k = np.where(warm, np.clip((hh - 158) / 22, 0, 1) * 1.45, np.clip((158 - hh) / 10, 0, 1))
    s2 = np.where(hh < 268, np.clip(s * k, 0, 235), s)
    v2 = np.where(warm & (hh < 268), np.clip(v * 1.06, 0, 255), v)
    Image.merge("HSV", [Image.fromarray(c.astype(np.uint8)) for c in (h2, s2, v2)]).convert("RGB").save(p, quality=95)


if __name__ == "__main__":
    for q in sorted(glob.glob(sys.argv[1] + "/*.jpg")):
        go(q)
