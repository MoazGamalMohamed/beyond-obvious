"""Film 22 animals from smooth-blended distance fields -> assets/n22_*.npz. Run once: python3 sculpt22.py [name ...]

The sleeper: Borealopelta, 5.4 long (1 unit = 1 m), facing -y, feet at z = 0. Trunk, head, jaw and two kinds of legs are apart so that it can walk; its armour is one mesh:
keeled oval plates in bands across the back, bigger ones on the flanks, three collars of the neck, and the two spikes of the shoulders.
The hunter: Acrocanthosaurus, 11 long, with the ridge on its back."""
import sys

import numpy as np

from sculpt4 import F, caps, chain, ell, grid, mix, save, smax, smin, st

COP, DARK, SAND, HORN = (.30, .070, .018), (.115, .026, .010), (.66, .40, .17), (.52, .27, .095)
sym = lambda p: np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))


def coat(v, n, zb, zt):
    """Dark above, light below: the painter's trick of the skin."""
    x, y, z = v.T
    u = st(z + .12 * n[:, 2] + .03 * np.sin(y * 9) * np.sin(x * 11), zb, zt)
    c = mix(COP, DARK, .5 + .5 * np.sin(y * 5 + 2 * np.sin(x * 5)) * np.sin(z * 9 + 2.3 * np.sin(y * 3)))
    return F(SAND) * (1 - u[:, None]) + c * u[:, None]


# ---------------------------------------------------------------- the sleeper
def trunk(p):
    d = ell(p, (0, .10, .90), (.70, 1.15, .52))
    d = smin(d, ell(p, (0, .95, .92), (.74, .85, .52)), .30)
    d = chain(p, d, [(0, -.72, .86), (0, -1.10, .84), (0, -1.50, .83)], [.40, .30, .235], .22)
    d = chain(p, d, [(0, 1.60, .84), (0, 2.15, .66), (0, 2.85, .50), (0, 3.50, .44)], [.40, .25, .125, .035], .22)
    q = sym(p)
    d = smin(d, ell(q, (.46, -.42, .74), (.25, .32, .30)), .14)                 # shoulders
    return smin(d, ell(q, (.46, 1.10, .74), (.27, .36, .33)), .14)              # hips


def n22_body():
    p, ax = grid((-.95, -1.72, .28), (.95, 3.58, 1.62), 400)
    save("n22_body", trunk(p), ax, lambda v, n: coat(v, n, .55, .98))


def headf(p):
    q = sym(p)
    d = ell(p, (0, -.17, .02), (.235, .27, .20))
    d = smin(d, caps(p * F((.92, 1, 1.1)), (0, -.24, .0), (0, -.52, -.035), .17, .115), .10)
    d = smin(d, ell(q, (.135, -.24, .125), (.10, .14, .055)), .05)             # brow
    d = smin(d, ell(q, (.18, -.10, -.06), (.085, .12, .085)), .06)             # cheek
    d = smin(d, caps(q, (.20, -.06, -.09), (.33, .02, -.13), .055, .012), .04)  # small horn of the cheek
    d = smin(d, caps(q, (.16, .02, .12), (.27, .10, .17), .055, .012), .04)    # small horn behind the eye
    d = smax(d, -ell(q, (.060, -.625, .015), (.022, .04, .022)), .012)
    d = smin(d, caps(p, (0, 0, .0), (0, .16, .0), .215, .22), .08)
    return d


def n22_head():
    """Skull with the upper beak; origin = the joint with the neck."""
    p, ax = grid((-.40, -.72, -.30), (.40, .30, .30), 200)
    d = smax(headf(p), -(p[..., 2] + .085 + .012 * np.cos(p[..., 1] * 16)) - 5. * (p[..., 1] > -.13), .018)
    save("n22_head", d, ax, lambda v, n: coat(v, n, -.13, .03) * (1 - st(-v[:, 1], .50, .58)[:, None]) + F(HORN) * st(-v[:, 1], .50, .58)[:, None])


def n22_jaw():
    """Lower beak; origin = the hinge at (0, -.12, -.085) of the head."""
    p, ax = grid((-.26, -.52, -.20), (.26, .10, .06), 130)
    d = caps(p * F((.86, 1, 1.2)), (0, .02, -.045), (0, -.385, -.040), .125, .085)
    d = smax(d, p[..., 2] - .004, .018)
    d = smax(d, -ell(p, (0, -.22, .012), (.085, .22, .035)), .015)
    save("n22_jaw", d, ax, lambda v, n: mix(SAND, (.50, .10, .05), st(n[:, 2], .3, .8) * st(-np.abs(v[:, 0]), -.095, -.07)))


def leg(p, L, r):
    d = caps(p, (0, 0, 0), (0, .06, -L * .50), r * 1.35, r)
    d = smin(d, caps(p, (0, .06, -L * .50), (0, -.03, -L * .88), r * .95, r * .80), .08)
    d = smin(d, ell(p, (0, -.07, -L * .94), (r * 1.05, r * 1.25, r * .55)), .06)
    return d


def _leg(name, L, r):
    p, ax = grid((-.32, -.42, -L - .03), (.32, .34, .32), 150)
    d = leg(p, L, r)
    for a in (-.7, -.23, .23, .7):                                              # blunt claws
        d = smin(d, ell(p, (r * 1.05 * np.sin(a), -.07 - r * 1.25 * np.cos(a), -L * .955), (.045, .062, .042)), .018)
    d = smax(d, -(p[..., 2] + L), .02)
    save(name, d, ax, lambda v, n: coat(v, n, -L * .75, .05) * (1 - (st(-v[:, 1] - .07, r * 1.18, r * 1.32) * (v[:, 2] < -L * .88))[:, None]) + F(HORN) * (st(-v[:, 1] - .07, r * 1.18, r * 1.32) * (v[:, 2] < -L * .88))[:, None])


def n22_fore():
    """Front leg; origin = the shoulder at (+-.50, -.45, .72)."""
    _leg("n22_fore", .72, .145)


def n22_hind():
    """Back leg; origin = the hip at (+-.50, 1.12, .76)."""
    _leg("n22_hind", .76, .165)


def cast(y, a, c=.86, far=1.4):
    """The point of the skin at the angle a (0 = right flank, pi/2 = the back) in the slice y."""
    d_ = np.array([np.cos(a), 0, np.sin(a)])
    lo, hi = 0., far
    o = np.array([0, y, min(c, .86) if y < 1.7 else max(.44, .84 - .33 * (y - 1.7) / .5 if y < 2.2 else .66 - .20 * (y - 2.2) / 1.0)])
    for _ in range(26):
        m = (lo + hi) / 2
        if trunk(F(o + d_ * m)[None])[0] < 0:
            lo = m
        else:
            hi = m
    q = o + d_ * lo
    e = 2e-3
    g = np.array([trunk(F(q + np.eye(3)[i] * e)[None])[0] - trunk(F(q - np.eye(3)[i] * e)[None])[0] for i in range(3)])
    return q, g / np.linalg.norm(g)


def plate(q, n, l, w, h, keel=.5, back=.25, na=26, nr=7):
    """One keeled oval: l along the body, w across, h high; the top leans back."""
    t = np.array([0, 1., 0]) - n * n[1]
    t /= np.linalg.norm(t)
    b = np.cross(n, t)
    V, C = [], []
    for i in range(nr + 1):
        r = 1 - (i / nr) ** 1.25
        for j in range(na):
            a = 2 * np.pi * j / na
            u, s = r * np.cos(a), r * np.sin(a)
            z = h * ((1 - r ** 2.4) * (1 - keel) + keel * max(0., 1 - r ** 1.5) * np.exp(-(s / .30) ** 2)) - .02
            V.append(q + t * (u * l + back * z) + b * s * w + n * z)
            k = min(1., (z + .02) / h)
            C.append(np.array(DARK) * (1 - k) * 1.1 + np.array(HORN) * k)
    f = [(i * na + j, i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j) for i in range(nr) for j in range(na)]
    return V, f, C


def spike(P, r0, sharp=.03, na=24, nl=26, flat=.72):
    """A horn along the points P (Catmull-Rom), round to flat, with fine rings."""
    P = np.array(P, float)
    T = np.linspace(0, len(P) - 1, nl)
    X = np.stack([np.interp(T, range(len(P)), P[:, i]) for i in range(3)], 1)
    for _ in range(5):
        X[1:-1] = (X[:-2] + 2 * X[1:-1] + X[2:]) / 4
    V, C = [], []
    for i, x in enumerate(X):
        u = i / (nl - 1)
        t = X[min(i + 1, nl - 1)] - X[max(i - 1, 0)]
        t /= np.linalg.norm(t)
        s = np.cross(t, (0, 0, 1.))
        s /= np.linalg.norm(s)
        w = np.cross(s, t)
        r = r0 * ((1 - u) ** .8 * (1 - sharp) + sharp) * (1 + .03 * np.sin(i * 1.9))
        for j in range(na):
            a = 2 * np.pi * j / na
            V.append(x + r * (s * np.cos(a) + w * np.sin(a) * flat))
            k = st(np.array([u]), .0, .55)[0]
            C.append(np.array(DARK) * (1 - k) * 1.4 + np.array(HORN) * k * (1.12 - .25 * u))
    f = [(i * na + j, i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j) for i in range(nl - 1) for j in range(na)]
    return V, f, C


def n22_armour():
    """All plates and spikes, in the space of the trunk; quads. b = the band each vertex belongs to (0 front .. 1 tail), so that the plates can be lit up row by row."""
    q = np.random.default_rng(3)
    V, Fa, C, B = [], [], [], []

    def add(o, y):
        v, f, c = o
        k = len(V)
        V.extend(v), C.extend(c), B.extend([(y + 1.6) / 5.1] * len(v)), Fa.extend([tuple(i + k for i in g) for g in f])
    for r, y in enumerate((-1.42, -1.17, -.90)):                                # the collars: three on each side
        for s in (-1, 1):
            for a, l in ((.30, .15), (.80, .13), (1.28, .105)):
                a_ = a if s > 0 else np.pi - a
                p, n = cast(y, a_)
                k = 1 + .22 * r
                add(plate(p, n, .12 * k, .115 * k, .11 * k * (1.5 if a < .5 else 1), .85, .5), y)
    for s in (-1, 1):                                                           # the two big spikes of the shoulders
        p, n = cast(-.60, .18 if s > 0 else np.pi - .18)
        add(spike([p - n * .10, p + n * .10 + (0, .02, .02), p + (s * .30, .14, .05), p + (s * .47, .34, .05), p + (s * .54, .56, .03)], .155), -.60)
        for y, a, k in ((-.18, .12, .80), (.16, .10, .62), (.48, .08, .52), (.80, .08, .46), (1.12, .08, .42), (1.44, .10, .36), (1.76, .14, .30)):   # smaller ones down the flank
            p, n = cast(y, a if s > 0 else np.pi - a)
            add(spike([p - n * .06, p + n * .05, p + (s * .17 * k + n[0] * .05, .09 * k, .01), p + (s * .27 * k, .26 * k, .0)], .115 * k + .02), y)
    y = -.66
    i = 0
    while y < 3.3:                                                              # the bands across the back, the rows shifted
        p, n = cast(y, np.pi / 2)
        w = abs(cast(y, .35)[0][0])
        m = max(2, int(round(w / .098)))
        m += (m + i) % 2
        sz = np.clip(w / .62, .30, 1.) ** .6
        for j in range(m):
            a = lerp(.30, np.pi - .30, (j + .5) / m)
            p, n = cast(y + .012 * q.normal(), a)
            e = abs(j - (m - 1) / 2) / max(1, m / 2)
            k = sz * q.uniform(.93, 1.07)
            add(plate(p, n, .092 * k, .070 * k * (1 + .12 * e), (.045 + .030 * e) * k, .62), y)
        for j in range(m * 2):                                                  # small ones between the bands
            a = lerp(.22, np.pi - .22, (j + .5 + q.uniform(-.2, .2)) / (2 * m))
            p, n = cast(y + .092 * sz, a)
            add(plate(p, n, .026 * sz, .024 * sz, .016 * sz, .2, 0, 12, 3), y)
        y += .185 * sz
        i += 1
    np.savez_compressed("assets/n22_armour.npz", v=np.array(V, np.float32), f=np.array(Fa, np.int32), c=np.clip(np.array(C, np.float32), 0, 1), b=np.array(B, np.float32))
    print("n22_armour", len(V), len(Fa), i, flush=True)


lerp = lambda a, b, u: a + (b - a) * u

# ---------------------------------------------------------------- the hunter
SLATE, NIGHT, OCHRE, PALE = (.030, .085, .062), (.008, .026, .024), (.46, .20, .030), (.40, .30, .16)


def hpaint(v, n):
    x, y, z = v.T
    c = mix(SLATE, NIGHT, .5 + .5 * np.sin(y * 2.4 + 2 * np.sin(z * 2)) * np.sin(z * 3 + 1.7 * np.sin(y * 1.3)))
    s = st(np.sin(y * 4.6 + 1.1 * np.sin(z * 2.2)), .45, .75) * st(n[:, 2], -.2, .5) * .8
    c = c * (1 - s[:, None]) + F(OCHRE) * s[:, None]
    b = st(-n[:, 2], .05, .6)
    return c * (1 - b[:, None]) + F(PALE) * b[:, None]


def h22_head():
    """Skull of the hunter, 1.25 long; origin = the neck joint."""
    p, ax = grid((-.46, -1.36, -.36), (.46, .50, .56), 230)
    q = sym(p)
    d = ell(p, (0, -.10, .10), (.30, .36, .30))
    d = smin(d, caps(p * F((1.25, 1, .92)), (0, -.30, .08), (0, -1.12, .02), .28, .17), .14)
    d = smin(d, caps(q, (.17, -.02, .30), (.10, -.95, .235), .050, .030), .05)  # the ridge over eye and nose
    d = smin(d, ell(q, (.20, -.20, .29), (.09, .15, .065)), .04)
    d = smax(d, -ell(q, (.165, -.62, .12), (.05, .16, .08)), .05)
    d = smax(d, -ell(q, (.095, -1.18, .10), (.03, .05, .03)), .015)
    d = smin(d, caps(p, (0, 0, .04), (0, .42, .10), .30, .34), .12)
    d = smax(d, -(p[..., 2] + .075 + .035 * np.cos(p[..., 1] * 7)) - 9. * (p[..., 1] > -.12), .025)
    save("h22_head", d, ax, hpaint)


def h22_jaw():
    p, ax = grid((-.36, -1.20, -.36), (.36, .22, .14), 170)
    d = caps(p * F((1.2, 1, 1.1)), (0, .02, -.08), (0, -.94, -.10), .22, .13)
    d = smax(d, p[..., 2] + .035 + .03 * np.cos((p[..., 1] - .10) * 7) - .02, .025)
    d = smax(d, -ell(p, (0, -.46, .02), (.13, .42, .09)), .03)
    save("h22_jaw", d, ax, lambda v, n: hpaint(v, n) * (1 - (st(n[:, 2], .3, .8) * st(-np.abs(v[:, 0]), -.16, -.11))[:, None]) + F((.40, .06, .04)) * (st(n[:, 2], .3, .8) * st(-np.abs(v[:, 0]), -.16, -.11))[:, None])


def h22_body():
    """Neck, trunk with the high ridge, small arms, tail; origin = the hip; head joint at (0, -3.05, .95)."""
    p, ax = grid((-.95, -3.35, -1.35), (.95, 5.6, 1.75), 430)
    q = sym(p)
    d = ell(p, (0, -1.0, -.05), (.72, 1.35, .82))
    d = smin(d, ell(p, (0, .0, .08), (.58, .95, .66)), .35)
    d = chain(p, d, [(0, -1.9, .20), (0, -2.55, .62), (0, -3.10, .92)], [.52, .40, .33], .30)
    d = chain(p, d, [(0, .7, .10), (0, 2.0, .16), (0, 3.6, .22), (0, 5.45, .28)], [.48, .32, .17, .04], .30)
    y = p[..., 1]
    top = .62 + .30 * np.exp(-((y + .9) / 1.1) ** 2) + .55 * np.exp(-((y + 2.9) / .8) ** 2) + .42 * np.exp(-((y + .3) / 2.0) ** 2)
    r = np.maximum(np.abs(p[..., 0]) - .085, p[..., 2] - top)
    r = np.maximum(r, np.maximum(-2.75 - y, y - 3.0) * .8)
    r = np.maximum(r, -(p[..., 2] - .1))
    d = smin(d, r, .16)
    d = chain(q, d, [(.46, -1.75, -.42), (.58, -1.72, -.82), (.55, -2.05, -1.02)], [.15, .10, .06], .08)
    for a in (-.05, .05):
        d = smin(d, caps(q, (.55, -2.05, -1.02), (.55 + a, -2.20, -1.16), .045, .012), .03)
    save("h22_body", d, ax, hpaint)


def h22_leg():
    """Leg; origin = the hip, foot at z = -2.35."""
    p, ax = grid((-.50, -.98, -2.38), (.50, .85, .55), 260)
    d = ell(p, (0, .0, -.30), (.34, .56, .66))
    d = smin(d, caps(p, (0, -.15, -.80), (0, .42, -1.42), .25, .16), .16)
    d = smin(d, caps(p, (0, .42, -1.42), (0, .02, -2.12), .145, .12), .10)
    for a in (-.42, 0, .42):
        d = smin(d, caps(p, (0, .02, -2.16), (.62 * np.sin(a), .02 - .62 * np.cos(a), -2.27), .12, .075), .06)
        d = smin(d, caps(p, (.62 * np.sin(a), .02 - .62 * np.cos(a), -2.26), (.86 * np.sin(a), .02 - .86 * np.cos(a), -2.32), .055, .012), .03)
    d = smax(d, -(p[..., 2] + 2.35), .02)
    save("h22_leg", d, ax, hpaint)


if __name__ == "__main__":
    for f in sys.argv[1:] or ("n22_body", "n22_head", "n22_jaw", "n22_fore", "n22_hind", "n22_armour", "h22_head", "h22_jaw", "h22_body", "h22_leg"):
        globals()[f]()
