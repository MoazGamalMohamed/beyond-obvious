"""Find in-between frames that came out smeared (fast head turns, blinks): python smear.py FRAMES_DIR [limit] [--view OUT.jpg]

tween.py lists what it made in made.txt. A block of the picture where BOTH drawn neighbours have detail but the frame between them
lost it is a smear; these frames are printed worst first (comma separated) so render.py --at can draw them for real."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageDraw

D, LOST = sys.argv[1], 5.0


def load(f):
    return np.asarray(Image.open(f"{D}/c_{f:05d}.png").convert("L").resize((480, 270), Image.BOX), np.float32)


def detail(x):
    e = np.abs(np.diff(x, axis=1, prepend=x[:, :1])) + np.abs(np.diff(x, axis=0, prepend=x[:1]))
    return e[:264].reshape(11, 24, 20, 24).mean((1, 3))


def lost(f):
    if not all(os.path.exists(f"{D}/c_{g:05d}.png") for g in (f - 1, f, f + 1)):
        return f, 0., 0, 0
    s = np.minimum(detail(load(f - 1)), detail(load(f + 1)))
    m = (s - detail(load(f))) * (s > 2)
    y, x = np.unravel_index(m.argmax(), m.shape)
    return f, float(m.max()), int(x), int(y)


if __name__ == "__main__":
    made = sorted({int(x) for x in open(D + "/made.txt")}) if os.path.exists(D + "/made.txt") else []
    with ProcessPoolExecutor(os.cpu_count()) as p:
        bad = sorted((r for r in p.map(lost, made, chunksize=8) if r[1] > LOST), key=lambda r: -r[1])
    bad = bad[:int(sys.argv[2]) if len(sys.argv) > 2 else 8]
    print(",".join(str(r[0]) for r in bad))
    if "--view" in sys.argv and bad:
        W = Image.new("RGB", (4 * 480, (len(bad) + 3) // 4 * 320))
        for n, (f, _, x, y) in enumerate(bad):
            cx, cy = min(max(x * 96 + 48, 320), 1600), min(max(y * 96 + 48, 213), 867)
            im = Image.open(f"{D}/c_{f:05d}.png").convert("RGB").crop((cx - 320, cy - 213, cx + 320, cy + 213)).resize((478, 318))
            ImageDraw.Draw(im).text((5, 5), str(f), fill=(255, 0, 0), font_size=30)
            W.paste(im, (n % 4 * 480, n // 4 * 320))
        W.save(sys.argv[sys.argv.index("--view") + 1])
