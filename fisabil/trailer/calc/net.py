"""net.py DIGITS.png OUT.mp4 [seconds] : a handwritten digit (from lecture 13 of the AI course) goes through a network, right to left, and the right answer lights up.
The digit is real; the network is a drawing (random weights), the light shows the order in which the layers are computed."""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
W, H, FPS = 1920, 872, 30
dg, out, dur = sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 4.
ONLY = [float(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else None
R = np.random.default_rng(4)
d = np.asarray(Image.open(dg).convert("L").crop((347, 121, 413, 187)).resize((28, 28), Image.BOX), float)
d = np.clip((d - 40) / 190, 0, 1)
GOLD, CYAN, WHITE = np.array([1., .72, .28]), np.array([.28, .80, .88]), np.array([1., .96, .88])
L = []                                                    # layers: positions (x, y, z), activation
def plane(x, ny, nz, st, act): 
    y, z = np.mgrid[0:ny, 0:nz]; return np.stack([np.full(ny * nz, x), (y.ravel() - (ny - 1) / 2) * st, (z.ravel() - (nz - 1) / 2) * st], 1), act.ravel()
L.append(plane(7.2, 28, 28, .25, d[:, ::-1]))
a = np.clip(R.normal(.1, .55, (14, 14)), .04, 1); L.append(plane(3.1, 14, 14, .40, a))
a = np.clip(R.normal(.1, .55, (11, 11)), .04, 1); L.append(plane(-.4, 11, 11, .44, a))
a = np.clip(R.normal(.1, .6, (8, 8)), .04, 1); L.append(plane(-3.6, 8, 8, .50, a))
o = np.full((10, 1), .06); o[3] = 1; L.append(plane(-6.9, 10, 1, .50, o))
T0 = [0., .55, .95, 1.35, 1.8]                            # when each layer is computed
E = []
for i in range(4):
    (P, a), (Q, b) = L[i], L[i + 1]; n = [1500, 1300, 1000, 420][i]
    p = R.choice(len(P), n, p=(a + .01) / (a + .01).sum()); q = R.choice(len(Q), n, p=(b + .03) / (b + .03).sum())
    E.append((P[p], Q[q], a[p] * b[q] * .8 + .10))
FN = ImageFont.truetype("/home/user/beyond-obvious/fisabil/see/assets/Alexandria-ExtraBold.ttf", 46)
def cam(p, t):
    th, ti = .86 - .07 * t, .13 - .01 * t
    x, y, z = p[..., 0] - .1, p[..., 1], p[..., 2]
    x1, z1 = x * np.cos(th) - z * np.sin(th), x * np.sin(th) + z * np.cos(th)
    y1, z2 = y * np.cos(ti) - z1 * np.sin(ti), y * np.sin(ti) + z1 * np.cos(ti)
    D = 21.5 - .5 * t; k = 2050 / (D + z2)
    return W / 2 + x1 * k, H / 2 + 12 + y1 * k, k / 88
def splat(im, x, y, w, col, sg):
    h, *_ = np.histogram2d(y, x, bins=(H, W), range=((0, H), (0, W)), weights=w); im += gaussian_filter(h.astype(np.float32), sg)[..., None] * (2 * np.pi * sg * sg) * col
def frame(t):
    im = np.zeros((H, W, 3), np.float32); u = np.linspace(0, 1, 260)
    for i, (A, B, w) in enumerate(E):
        g = np.clip((t - T0[i] - .05) / .5, 0, 1.3)       # the light runs along the connections
        pts = A[:, None] + (B - A)[:, None] * u[None, :, None]; x, y, k = cam(pts, t)
        on = (u[None] < g) * .30 + np.exp(-((u[None] - g) / .07) ** 2) * (0 < g) * (g < 1.25) * 1.6 + .05
        c = CYAN if i < 3 else GOLD
        splat(im, x.ravel(), y.ravel(), (on * w[:, None] * .13 * (np.clip((u[None] - .12) * 3.2, .04, 1) if i == 0 else 1)).ravel(), c, .8)
    hot = gaussian_filter(im, (5, 5, 0)) * 1.3; im += hot
    for i, (P, a) in enumerate(L):
        s = np.clip((t - T0[i]) / .22, 0, 1); s = s * s * (3 - 2 * s); x, y, k = cam(P, t)
        r = [4.6, 5.2, 6.2, 7.4, 13][i]; c = WHITE if i == 0 else GOLD
        for j in range(r.__ceil__() and 1): splat(im, x, y, (.05 + a * s * .95) * (.9 if i else 1.7), c, r * .62)
        splat(im, x, y, a * s * .16, c, r * 2.6)
        if i: splat(im, x, y, np.full(len(x), .16), CYAN, r * .5)
    im = 1 - np.exp(-im * 1.25); bg = np.array([6, 13, 18]) / 255; im = np.clip(im + bg * (1 - im), 0, 1)
    p = Image.fromarray((im * 255).astype(np.uint8)); dr = ImageDraw.Draw(p); x, y, k = cam(L[4][0], t)
    s = np.clip((t - T0[4]) / .25, 0, 1)
    for j in range(10):
        c = tuple(int(v) for v in (np.array([120, 150, 160]) * (1 - (s if j == 3 else 0)) + np.array([255, 214, 110]) * (s if j == 3 else 0)))
        dr.text((x[j] - 52, y[j]), "٠١٢٣٤٥٦٧٨٩"[j], font=FN, fill=c, anchor="mm")
    return p
if ONLY:
    for t in ONLY: frame(t).save(out + "_%.1f.jpg" % t, quality=90)
else:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(int(dur * FPS)): enc.stdin.write(frame(f / FPS).tobytes())
    enc.stdin.close(); enc.wait()
