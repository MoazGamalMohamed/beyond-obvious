"""cloud.py OUT.mp4 [seconds] : the electron cloud of hydrogen in the state (2p + 3d)/sqrt(2), m = 0, seen from a slowly turning camera.
Points are drawn from |psi|^2 (Monte Carlo); colour = the sign of Re(psi) at that place; the state swings at the transition frequency (slowed down)."""
import subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter
W, H, FPS = 1920, 872, 30
out, dur = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 4.
R = np.random.default_rng(7)
# atomic units (a0 = 1): R21 ~ r e^{-r/2}, R32 ~ r^2 e^{-r/3}; Y10 ~ cos, Y20 ~ 3cos^2-1
A, B = 1 / np.sqrt(24), 4 / (81 * np.sqrt(30)) 
Y1, Y2 = np.sqrt(3 / (4 * np.pi)), np.sqrt(5 / (16 * np.pi))
p2 = lambda r, c: A * r * np.exp(-r / 2) * Y1 * c
d3 = lambda r, c: B * r * r * np.exp(-r / 3) * Y2 * (3 * c * c - 1)
n = 2_600_000
r = 26 * R.random(n) ** (1 / 1.6); c = R.uniform(-1, 1, n); ph = R.uniform(0, 2 * np.pi, n); w = r ** 2 / r ** .6
u = R.random(n)
s = np.sqrt(1 - c * c); P = np.stack([r * s * np.cos(ph), r * s * np.sin(ph), r * c], 1)
a, b = p2(r, c), d3(r, c)
top = (w * (abs(a) + abs(b)) ** 2 / 2).max() * .33
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "10", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
GOLD, CYAN = np.array([1., .70, .26]), np.array([.26, .80, .86])
for f in range(int(dur * FPS)):
    t = f / FPS
    wt = 2 * np.pi * t / 3.4 + .9
    psi = (a + b * np.exp(-1j * wt)) / np.sqrt(2)
    keep = u * top < w * np.abs(psi) ** 2
    p = P[keep]; sg = (psi[keep] * np.exp(-1j * np.angle(1 + np.exp(-1j * wt)))).real
    th, ti = .55 + .16 * t, 1.12 + .03 * t                # the axis lies almost across the wide picture
    x, y, z = p.T
    x1, y1 = x * np.cos(th) - y * np.sin(th), x * np.sin(th) + y * np.cos(th)
    z2, y2 = z * np.cos(ti) - y1 * np.sin(ti), z * np.sin(ti) + y1 * np.cos(ti)
    D = 52 - 2.2 * t; k = 1 / (1 + y2 / D) * 30 * (1 + .04 * t)
    # axis of the cloud along the picture's width
    sx, sy = W / 2 + z2 * k * 1.0 * .0 + (z * np.sin(1.25) + x1 * np.cos(1.25)) * k, H / 2 - (x1 * np.sin(1.25) - z * np.cos(1.25)) * k * .95
    im = np.zeros((H, W, 3), np.float32); q = np.clip(k / 30, .5, 2.) ** 2
    for m, col in ((sg > 0, GOLD), (sg <= 0, CYAN)):
        h, *_ = np.histogram2d(sy[m], sx[m], bins=(H, W), range=((0, H), (0, W)), weights=q[m])
        h = h.astype(np.float32)
        h = .55 * gaussian_filter(h, .8) + 1.5 * gaussian_filter(h, 4) * 1.0 + 1.2 * gaussian_filter(h, 22)
        im += h[..., None] * col
    im = 1 - np.exp(-im * .80)
    bg = np.array([6, 13, 18]) / 255
    im = np.clip(im + bg * (1 - im), 0, 1)
    enc.stdin.write((im * 255).astype(np.uint8).tobytes())
    if f == 0: print(keep.sum())
enc.stdin.close(); enc.wait()
