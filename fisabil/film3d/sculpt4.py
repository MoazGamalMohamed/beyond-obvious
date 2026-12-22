"""Film 4 animals from smooth-blended distance fields -> assets/*.npz (verts, faces, colour). Run once: python3 sculpt4.py [name ...]
All of them face -y. Every animal is painted here too: c = one colour per vertex."""
import sys

import numpy as np
from skimage.measure import marching_cubes

F = np.float32


def grid(lo, hi, n):
    ax = [np.linspace(lo[i], hi[i], max(8, int(n * (hi[i] - lo[i]) / max(np.subtract(hi, lo))))) for i in range(3)]
    return np.stack(np.meshgrid(*ax, indexing="ij"), -1).astype(F), ax


def ell(p, c, r):
    r = F(r)
    q = (p - F(c)) / r
    k = np.linalg.norm(q, axis=-1)
    g = np.linalg.norm(q / r, axis=-1)
    return k * (k - 1) / np.maximum(g, 1e-4)


def caps(p, a, b, ra, rb):
    a, b = F(a), F(b)
    h = np.clip(((p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)
    return np.linalg.norm(p - a - h[..., None] * (b - a), axis=-1) - (ra + (rb - ra) * h)


def smin(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def chain(p, d, pts, rs, k):
    for a, b, ra, rb in zip(pts, pts[1:], rs, rs[1:]):
        d = smin(d, caps(p, a, b, ra, rb), k)
    return d


def st(x, a, b):
    u = np.clip((x - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


def mix(a, b, u):
    return F(a) * (1 - u[:, None]) + F(b) * u[:, None]


def save(name, d, ax, paint):
    v, f, n, _ = marching_cubes(d, 0.0)
    for i in range(3):
        v[:, i] = ax[i][0] + v[:, i] * (ax[i][1] - ax[i][0])
    np.savez_compressed(f"assets/{name}.npz", v=v.astype(F), f=f[:, ::-1].astype(np.int32), c=np.clip(paint(v, -n), 0, 1).astype(F))
    print(name, len(v), len(f), v.min(0).round(2), v.max(0).round(2), flush=True)


GREEN, DEEP, CREAM, CORAL = (.03, .42, .30), (.01, .16, .20), (.93, .74, .42), (.95, .20, .06)


def rexpaint(v, n):
    """Emerald back, cream belly, coral stripes that end in points."""
    x, y, z = v.T
    c = mix(GREEN, DEEP, .5 + .5 * np.sin(x * 7 + 3 * np.sin(z * 5)) * np.sin(y * 6 + 2 * np.sin(x * 4)))
    s = np.sin(y * 9.5 + 1.2 * np.sin(z * 3)) - .35 - 1.5 * np.abs(x)
    up = st(n[:, 2], -.1, .5)
    c = c * (1 - (st(s, 0, .18) * up)[:, None]) + F(CORAL) * (st(s, 0, .18) * up)[:, None]
    return c * (1 - st(-n[:, 2], -.10, .55)[:, None]) + F(CREAM) * st(-n[:, 2], -.10, .55)[:, None]


def rex_head():
    """Top of the head, origin = the joint with the neck."""
    p, ax = grid((-.62, -1.45, -.35), (.62, .42, .72), 190)
    q = np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))
    d = ell(p, (0, -.12, .16), (.40, .42, .36))
    d = smin(d, caps(p * F((.86, 1, 1.12)), (0, -.35, .13), (0, -1.10, .08), .32, .22), .16)
    d = smin(d, ell(q, (.24, -.38, .36), (.13, .20, .10)), .10)            # brow
    d = smin(d, ell(q, (.30, -.14, .0), (.17, .26, .20)), .14)             # cheek
    d = smin(d, ell(q, (.09, -1.20, .20), (.075, .10, .07)), .07)          # nose
    d = smax(d, -ell(q, (.10, -1.31, .20), (.030, .05, .032)), .02)
    d = smin(d, caps(p, (0, 0, .05), (0, .30, -.12), .36, .30), .12)
    d = smax(d, -(p[..., 2] + .055 + .05 * np.cos(p[..., 1] * 6)) * 1. - 9. * (p[..., 1] > -.12), .035)
    save("rex_head", d, ax, rexpaint)


def rex_jaw():
    """Lower jaw, origin = its hinge (at 0, -.10, -.06 of the head)."""
    p, ax = grid((-.45, -1.25, -.42), (.45, .22, .16), 150)
    d = caps(p * F((.84, 1, 1.25)), (0, .02, -.08), (0, -.98, -.12), .27, .20)
    d = smax(d, p[..., 2] + .045 + .05 * np.cos((p[..., 1] - .10) * 6) - .02, .035)
    d = smax(d, -ell(p, (0, -.52, .02), (.20, .46, .10)), .04)
    save("rex_jaw", d, ax, lambda v, n: mix(np.tile(F(CREAM), (len(v), 1)) * 0 + rexpaint(v, n), (.55, .05, .08), st(n[:, 2], .3, .8) * st(-np.abs(v[:, 0]), -.24, -.17)))


def rex_body():
    """Neck, trunk, legs and tail; origin = the joint with the head; the feet stand at z = -3.3."""
    p, ax = grid((-1.05, -1.0, -3.36), (1.05, 4.3, .30), 330)
    q = np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))
    d = caps(p, (0, 0, -.02), (0, .20, -.70), .33, .46)
    d = smin(d, ell(p, (0, .50, -1.35), (.68, .82, .78)), .35)
    d = smin(d, ell(p, (0, 1.15, -1.60), (.60, .85, .66)), .35)
    d = chain(p, d, [(0, 1.6, -1.6), (0, 2.5, -1.45), (0, 3.3, -1.25), (0, 4.15, -1.0)], [.46, .30, .17, .05], .25)
    d = smin(d, ell(q, (.50, 1.05, -1.85), (.32, .52, .62)), .18)
    d = smin(d, caps(q, (.52, .85, -2.25), (.50, 1.25, -2.75), .24, .14), .12)
    d = smin(d, caps(q, (.50, 1.25, -2.75), (.50, 1.0, -3.18), .13, .12), .10)
    for a in (-.45, 0, .45):
        d = smin(d, caps(q, (.50, 1.0, -3.22), (.50 + .42 * np.sin(a), 1.0 - .50 * np.cos(a), -3.25), .11, .075), .07)
    save("rex_body", d, ax, rexpaint)


def trike(name="trike"):
    """Triceratops: violet-blue with a sunrise frill. Stands at z=0, 3.4 long."""
    p, ax = grid((-1.25, -1.75, -.02), (1.25, 2.6, 2.35), 300)
    q = np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))
    d = ell(p, (0, .75, 1.10), (.68, 1.05, .62))
    d = chain(p, d, [(0, 1.5, 1.10), (0, 2.1, .85), (0, 2.5, .62)], [.42, .22, .06], .25)
    for y in (.15, 1.35):
        d = smin(d, caps(q, (.42, y, .80), (.46, y - .05, .12), .25, .19), .14)
    d = smin(d, ell(p, (0, -.55, 1.05), (.42, .62, .42)), .25)             # head
    d = smin(d, caps(p, (0, -.9, .92), (0, -1.36, .72), .25, .11), .16)    # beak
    fr = ell(p, (0, -.10, 1.62), (1.02, .60, .78))                         # frill: a tilted dish
    pl = np.abs((p[..., 1] + .10) * .86 - (p[..., 2] - 1.45) * .50) - .06
    ang = np.arctan2(p[..., 0], p[..., 2] - 1.3)
    fr = smax(fr - .05 * np.cos(ang * 11), pl, .05)
    d = smin(d, fr, .07)
    d = smin(d, ell(q, (.26, -.62, 1.28), (.13, .16, .10)), .08)
    def paint(v, n):
        x, y, z = v.T
        c = mix((.16, .10, .58), (.05, .30, .75), .5 + .5 * np.sin(x * 6) * np.sin(y * 5 + z * 4))
        r = np.hypot(x, (z - 1.45) * 1.25)
        f = st(z - .9 * (y + .2), 1.45, 1.75) * st(-y, -.55, -.30)
        k = mix((1., .42, .05), (.92, .05, .20), .5 + .5 * np.sin(r * 17))
        c = c * (1 - f[:, None]) + k * f[:, None]
        b = st(-n[:, 2], 0, .6) * (1 - f)
        return c * (1 - b[:, None]) + F((.85, .72, .80)) * b[:, None]
    save(name, d, ax, paint)


def longneck():
    """Alamosaurus: a neck that comes out of the trees. Origin = the base of the neck, 5 tall; body hidden by leaves."""
    p, ax = grid((-.8, -2.6, -.9), (.8, 1.3, 5.3), 300)
    q = np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))
    d = ell(p, (0, .4, -.2), (.75, .85, .62))
    d = chain(p, d, [(0, 0, .1), (0, -.35, 1.6), (0, -.55, 3.2), (0, -.85, 4.5)], [.52, .33, .25, .21], .3)
    d = smin(d, ell(p, (0, -1.15, 4.72), (.27, .42, .25)), .18)
    d = smin(d, ell(p, (0, -1.55, 4.60), (.21, .30, .16)), .14)
    d = smin(d, ell(q, (.17, -1.15, 4.90), (.09, .13, .09)), .06)
    d = smax(d, -caps(q, (.0, -1.86, 4.555), (.24, -1.35, 4.56), .018, .012), .015)
    save("longneck", d, ax, lambda v, n: mix(mix((.95, .50, .08), (.80, .22, .05), .5 + .5 * np.sin(v[:, 2] * 5 + 1.5 * np.sin(v[:, 0] * 6))), (1, .86, .55), st(-n[:, 1], .35, .85) * st(v[:, 2], .2, 1.)))


def baby():
    """A small round hatchling (0.75 tall, feet at 0)."""
    p, ax = grid((-.36, -.55, -.01), (.36, .62, .84), 200)
    q = np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))
    d = ell(p, (0, .02, .30), (.17, .20, .19))
    d = smin(d, ell(p, (0, -.10, .62), (.18, .19, .165)), .10)
    d = smin(d, ell(p, (0, -.29, .575), (.115, .13, .085)), .07)
    d = chain(p, d, [(0, .15, .28), (0, .36, .24), (0, .56, .30)], [.12, .07, .025], .08)
    d = smin(d, caps(q, (.10, .03, .20), (.11, .0, .04), .075, .05), .05)
    d = smin(d, caps(q, (.11, .0, .035), (.11, -.10, .03), .05, .035), .04)
    d = smin(d, caps(q, (.13, -.10, .36), (.17, -.22, .33), .035, .022), .03)
    d = smax(d, -caps(q, (0, -.425, .555), (.11, -.28, .57), .010, .006), .01)
    save("baby", d, ax, lambda v, n: mix(mix((1, .30, .38), (1, .55, .15), .5 + .5 * np.sin(v[:, 1] * 38 + 2 * np.sin(v[:, 2] * 12))), (1, .88, .62), st(-n[:, 1] - .3 * n[:, 2], .3, .8) * st(-v[:, 2], -.50, -.42)))


def hen():
    """The heir. 0.52 tall, feet at 0 (legs are added in court.py)."""
    p, ax = grid((-.2, -.34, .10), (.2, .40, .60), 190)
    q = np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))
    d = ell(p, (0, .03, .25), (.145, .20, .135))
    d = chain(p, d, [(0, -.12, .30), (0, -.17, .43), (0, -.19, .50)], [.10, .062, .062], .07)
    d = chain(p, d, [(0, .16, .30), (0, .27, .40), (0, .33, .47)], [.10, .065, .025], .06)
    w = ell(q, (.135, .05, .27), (.040, .145, .085))
    d = smin(d, w + .006 * np.sin(p[..., 1] * 75 + p[..., 2] * 30), .015)
    def paint(v, n):
        x, y, z = v.T
        c = mix((.86, .30, .04), (.55, .10, .02), .5 + .5 * np.sin(y * 75 + z * 40 + 2 * np.sin(x * 40)))
        c = mix(c, (1, .62, .12), st(z, .36, .44) * st(-y, -.02, .06)) if False else c * (1 - (st(z, .34, .44) * st(-y, .02, .10))[:, None]) + F((1, .58, .10)) * (st(z, .34, .44) * st(-y, .02, .10))[:, None]
        k = st(y, .20, .28)
        return c * (1 - k[:, None]) + F((.02, .16, .14)) * k[:, None]
    save("hen", d, ax, paint)


def dove():
    """A pigeon with an idea of its own importance. 0.34 long, stands at 0 (legs in court.py)."""
    p, ax = grid((-.16, -.24, .04), (.16, .34, .42), 170)
    q = np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))
    d = ell(p, (0, .02, .17), (.095, .155, .095))
    d = chain(p, d, [(0, -.09, .21), (0, -.115, .30), (0, -.13, .345)], [.070, .048, .050], .05)
    d = smin(d, ell(p, (0, .22, .165), (.062, .11, .020)), .05)
    d = smin(d, ell(q, (.088, .06, .18), (.026, .135, .062)), .012)
    def paint(v, n):
        x, y, z = v.T
        c = mix((.42, .48, .62), (.60, .64, .74), .5 + .5 * np.sin(y * 40))
        k = st(z, .20, .26) * st(-y, .02, .07) * st(-z, -.32, -.29)
        c = c * (1 - k[:, None]) + mix((.02, .52, .34), (.50, .08, .48), .5 + .5 * np.sin(z * 90)) * k[:, None]
        b = st(np.abs(x), .07, .085) * (np.abs(np.sin(y * 24 + .6)) < .28) * (y > .05)
        return c * (1 - b[:, None]) + F((.05, .05, .09)) * b[:, None]
    save("dove", d, ax, paint)


def stego():
    """Stegosaurus, 3.4 long, stands at z=0; plates are part of the sculpt."""
    p, ax = grid((-.72, -1.75, -.02), (.72, 2.1, 2.35), 300)
    q = np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))
    d = ell(p, (0, .15, 1.05), (.50, .92, .56))
    d = chain(p, d, [(0, .8, 1.05), (0, 1.4, .82), (0, 2.0, .78)], [.36, .17, .05], .25)
    d = chain(p, d, [(0, -.6, .85), (0, -1.05, .62), (0, -1.40, .55)], [.28, .17, .15], .18)
    d = smin(d, caps(p, (0, -1.40, .54), (0, -1.62, .50), .12, .075), .06)
    for y, r in ((-.35, .14), (.62, .20)):
        d = smin(d, caps(q, (.32, y, .75), (.34, y - .04, .10), r, .12), .12)
    for i in range(9):
        y = -1.0 + .30 * i
        z = 1.62 - .62 * ((y - .15) / 1.25) ** 2
        h = .36 * np.exp(-((y - .2) / .85) ** 2) + .10
        x = .09 * (1 if i % 2 else -1)
        o = np.abs(p[..., 1] - y) / (h * .62) + np.abs(p[..., 2] - z - h * .45) / (h * 1.05) - 1
        o = smax(o * h * .5, np.abs(p[..., 0] - x) - .030, .03)
        d = smin(d, o, .035)
    for y in (1.68, 1.86):
        d = smin(d, caps(q, (.02, y, .80), (.26, y + .16, 1.06), .045, .008), .03)
    def paint(v, n):
        x, y, z = v.T
        c = mix((.52, .56, .06), (.16, .34, .06), .5 + .5 * np.sin(y * 8 + 2 * np.sin(z * 6)))
        top = 1.50 - .62 * ((y - .15) / 1.25) ** 2
        k = st(z - top, .05, .16) * (y > -1.2) * (y < 1.6)
        c = c * (1 - k[:, None]) + mix((1., .38, .04), (.88, .04, .16), st(z - top, .2, .6)) * k[:, None]
        b = st(-n[:, 2], 0, .6)
        return c * (1 - b[:, None]) + F((.95, .82, .50)) * b[:, None]
    save("stego", d, ax, paint)


if __name__ == "__main__":
    for f in sys.argv[1:] or ("rex_head", "rex_jaw", "rex_body", "trike", "longneck", "baby", "hen", "dove", "stego"):
        globals()[f]()
