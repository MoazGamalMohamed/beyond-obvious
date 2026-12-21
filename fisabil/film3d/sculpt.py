"""Organic models built from smooth-blended distance fields -> assets/*.npz (verts, faces). Run once: python3 sculpt.py"""
import sys
import numpy as np
from skimage.measure import marching_cubes


def grid(lo, hi, n):
    ax = [np.linspace(lo[i], hi[i], max(8, int(n * (hi[i] - lo[i]) / max(np.subtract(hi, lo))))) for i in range(3)]
    return np.stack(np.meshgrid(*ax, indexing="ij"), -1).astype(np.float32), ax


def ell(p, c, r):
    q = (p - np.float32(c)) / np.float32(r)
    k = np.linalg.norm(q, axis=-1)
    return (k - 1) * min(r)


def caps(p, a, b, ra, rb):
    a, b = np.float32(a), np.float32(b)
    h = np.clip(((p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)
    return np.linalg.norm(p - a - h[..., None] * (b - a), axis=-1) - (ra + (rb - ra) * h)


def smin(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def save(name, d, ax):
    v, f, _, _ = marching_cubes(d, 0.0)
    for i in range(3):
        v[:, i] = ax[i][0] + v[:, i] * (ax[i][1] - ax[i][0])
    np.savez_compressed(f"assets/{name}.npz", v=v.astype(np.float32), f=f[:, ::-1].astype(np.int32))
    print(name, len(v), len(f))


def angler():
    """Humpback anglerfish (Melanocetus): globular body, huge upturned mouth, small eyes. Faces -x; length ~2.6."""
    p, ax = grid((-1.5, -1.15, -1.35), (2.3, 1.15, 1.45), 190)
    b = ell(p, (.15, 0, .1), (1.15, .82, 1.0))
    b = smin(b, ell(p, (-.65, 0, .48), (.62, .6, .52)), .35)              # forehead / snout
    b = smin(b, caps(p, (.9, 0, .1), (1.75, 0, .12), .5, .17), .35)       # tail stalk
    for s in (-1, 1):
        b = smin(b, ell(p, (-.78, s * .42, .72), (.2, .17, .19)), .14)    # brow over the eye
        b = smax(b, -ell(p, (-.93, s * .5, .66), (.115, .115, .115)), .03)  # socket
        b = smin(b, ell(p, (-.35, s * .62, -.1), (.42, .2, .5)), .2)      # cheek muscle
    mouth = ell(p, (-1.1, 0, -.1), (1.0, .62, .47))
    b = smax(b, -mouth, .06)
    b = smax(b, -(p[..., 0] * -.85 - p[..., 2] - .55 + 0.0 * p[..., 1]) * -1 if False else b, .01)
    # the front underside is open: the lower jaw is its own mesh
    under = np.maximum(p[..., 0] + .25, p[..., 2] + .1)
    b = smax(b, -under, .06)
    save("angler_body", b, ax)
    p, ax = grid((-1.65, -.95, -1.15), (.35, .95, .35), 130)
    j = ell(p, (-.45, 0, -.18), (1.05, .74, .78))
    j = np.maximum(j, p[..., 2] + .16 + .32 * (p[..., 0] + .3))
    j = smax(j, -ell(p, (-.5, 0, -.02), (.93, .61, .6)), .05)
    save("angler_jaw", j, ax)


def prey():
    """Small silver lanternfish-like fish, faces +x, length ~2."""
    p, ax = grid((-1.25, -.4, -.55), (1.15, .4, .55), 130)
    b = ell(p, (.25, 0, 0), (.85, .24, .36))
    b = smin(b, caps(p, (-.2, 0, 0), (-1.0, 0, .02), .22, .07), .2)
    for s in (-1, 1):
        b = smin(b, ell(p, (.75, s * .13, .08), (.13, .1, .13)), .05)
    b = smax(b, -caps(p, (.95, -.3, -.1), (.95, .3, -.1), .03, .03), .02)
    save("prey", b, ax)


def lure():
    p, ax = grid((-.5, -.5, -.6), (.5, .5, .65), 90)
    b = ell(p, (0, 0, 0), (.33, .33, .38))
    b = smin(b, caps(p, (0, 0, .2), (.1, 0, .58), .1, .05), .12)
    for k in range(5):
        a = k * 1.2566
        b = smin(b, caps(p, (.2 * np.cos(a), .2 * np.sin(a), -.28), (.27 * np.cos(a + .4), .27 * np.sin(a + .4), -.52), .05, .02), .06)
    save("lure", b, ax)


for f in (angler, prey, lure):
    f()
