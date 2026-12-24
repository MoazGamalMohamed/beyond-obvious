"""Film 34 animals from smooth-blended distance fields -> assets/v34_*.npz (Velociraptor), p34_*.npz (Protoceratops). Run once: python3 sculpt34.py [name ...]
Both face -y. Joints: v34_body = the hip; v34_head = the top of the neck; v34_thigh = the hip joint; v34_shin = the knee; p34_body stands on z = 0; p34_head = the joint with the neck; legs = their upper joint.
The skulls (v34_skull, p34_skull) are the same heads made thinner, with holes for the eyes and (Protoceratops) the two windows of the frill."""
import sys

import numpy as np
import sculpt4
from sculpt4 import F, caps, chain, ell, mix, smax, smin, st

SAND, OCHRE, OLIVE, RUST, TEAL, NIGHT, CREAM, AMBER = (.46, .235, .055), (.46, .235, .030), (.085, .115, .025), (.42, .125, .010), (.015, .21, .175), (.02, .055, .055), (.72, .50, .20), (.95, .50, .05)



def grid(lo, hi, n):
    return sculpt4.grid(lo, hi, int(n * .8))


def save(name, *a):
    """As sculpt4.save, rounded to 1/16384 of a metre and 1/256 of a colour step: a third of the size."""
    sculpt4.save(name, *a)
    f = f"assets/{name}.npz"
    d = np.load(f)
    np.savez_compressed(f, v=np.round(d["v"] * 16384) / F(16384), f=d["f"], c=np.round(d["c"] * 256) / F(256))


def two(p):
    return np.abs(p) * F((1, 0, 0)) + p * F((0, 1, 1))


# ---------------------------------------------------------------- Velociraptor: rust and cream, a teal back, dark bars on the tail
def vpaint(v, n):
    x, y, z = v.T
    c = mix(RUST, OCHRE, .5 + .5 * np.sin(y * 19 + 3 * np.sin(z * 14)))
    up = st(n[:, 2], .05, .75)
    c = c * (1 - up[:, None]) + F(TEAL) * up[:, None]
    b = st(np.sin(y * 21), .15, .55) * st(y, .15, .45)
    c = c * (1 - b[:, None]) + F(NIGHT) * b[:, None]
    lo = st(-n[:, 2], .05, .6)
    return c * (1 - lo[:, None]) + F(CREAM) * lo[:, None]


def v34_body():
    p, ax = grid((-.24, -1.0, -.26), (.24, 1.5, .56), 420)
    d = ell(p, (0, -.24, .0), (.135, .34, .165))
    d = smin(d, ell(p, (0, .06, .01), (.125, .24, .165)), .10)
    d = chain(p, d, [(0, -.44, .07), (0, -.64, .15), (0, -.74, .30), (0, -.80, .43)], [.110, .082, .066, .058], .07)
    d = chain(p, d, [(0, .22, .02), (0, .60, .03), (0, 1.0, .05), (0, 1.44, .09)], [.105, .058, .036, .018], .08)
    save("v34_body", d, ax, vpaint)


def vhead(p, k=0.):
    d = caps(p, (0, .0, .015), (0, -.10, .035), .062 - k, .064 - k)
    d = chain(p, d, [(0, -.10, .025), (0, -.20, .010), (0, -.315, .002)], [.055 - k, .036 - k * .6, .027 - k * .5], .035)
    d = smin(d, ell(two(p), (.038, -.105, .070), (.026, .050, .020)), .02)                   # brow ridge
    return smax(d, -ell(p, (0, -.22, -.045), (.05, .16, .022)), .012)


def headpaint(v, n):
    x, y, z = v.T
    c = mix(RUST, OCHRE, .5 + .5 * np.sin(y * 40 + 2 * np.sin(z * 50)))
    b = st(z, .035, .075) * st(-n[:, 2], -1, .0)
    c = c * (1 - .85 * st(z, .03, .08)[:, None]) + F(TEAL) * .85 * st(z, .03, .08)[:, None]
    m = np.exp(-((y + .115) / .055) ** 2 - ((z - .040) / .030) ** 2) * st(np.abs(x), .02, .05)
    c = c * (1 - .9 * m[:, None]) + F(NIGHT) * .9 * m[:, None]
    s = st(-y, .20, .30)
    c = c * (1 - s[:, None]) + F((.20, .11, .05)) * s[:, None]
    lo = st(-n[:, 2], .1, .6) * (1 - s)
    return c * (1 - lo[:, None]) + F(CREAM) * lo[:, None] + 0 * b[:, None]


def v34_head():
    p, ax = grid((-.12, -.38, -.11), (.12, .10, .13), 330)
    save("v34_head", vhead(p), ax, headpaint)


def v34_jaw():
    p, ax = grid((-.09, -.34, -.10), (.09, .06, .03), 260)
    d = chain(p, caps(p, (0, .01, -.030), (0, -.10, -.042), .034, .030), [(0, -.10, -.042), (0, -.285, -.024)], [.030, .017], .02)
    save("v34_jaw", smax(d, -ell(p, (0, -.16, .004), (.022, .15, .026)), .008), ax, headpaint)


def v34_thigh():
    p, ax = grid((-.12, -.24, -.33), (.12, .15, .12), 240)
    d = chain(p, ell(p, (0, .0, -.02), (.070, .115, .105)), [(0, 0, -.04), (0, -.12, -.25)], [.088, .044], .06)
    save("v34_thigh", d, ax, vpaint)


def scaly(v, n):
    x, y, z = v.T
    c = mix((.36, .19, .06), (.62, .38, .13), .5 + .5 * np.sin(z * 170) * np.sin(y * 120))
    t = st(z, -.10, .0)
    return c * (1 - t[:, None]) + F(RUST) * t[:, None]


def v34_shin():
    """From the knee (origin): shin, the long foot, two toes on the ground and the second toe held up (the sickle claw is a separate piece)."""
    p, ax = grid((-.10, -.24, -.42), (.10, .28, .07), 330)
    d = caps(p, (0, 0, 0), (0, .20, -.17), .046, .024)
    d = smin(d, caps(p, (0, .20, -.17), (0, .08, -.345), .023, .021), .02)
    for x in (.026, -.012):
        d = chain(p, d, [(x * .5, .08, -.345), (x, -.02, -.362), (x * 1.5, -.125, -.366)], [.020, .017, .011], .012)
    d = chain(p, d, [(-.026, .075, -.335), (-.044, .015, -.315), (-.046, -.010, -.275)], [.018, .015, .015], .012)
    d = smin(d, caps(p, (0, .09, -.335), (.008, .145, -.360), .015, .007), .01)
    save("v34_shin", d, ax, scaly)


# ---------------------------------------------------------------- Protoceratops: sand, olive bands, a green frill with amber rings
def ppaint(v, n):
    x, y, z = v.T
    c = mix(SAND, (.60, .34, .095), .5 + .5 * np.sin(x * 9 + 2 * np.sin(y * 7)) * np.sin(y * 8 + z * 6))
    s = st(np.sin(y * 11 + 1.2 * np.sin(x * 7)), .10, .55) * st(z, .55, .80)
    c = c * (1 - .85 * s[:, None]) + F(OLIVE) * .85 * s[:, None]
    lo = st(-n[:, 2], .0, .6)
    return c * (1 - lo[:, None]) + F(CREAM) * lo[:, None]


def p34_body():
    p, ax = grid((-.42, -.78, .20), (.42, 1.62, 1.02), 330)
    d = ell(p, (0, .06, .60), (.285, .56, .285))
    d = smin(d, ell(p, (0, .42, .62), (.27, .36, .28)), .12)
    d = smin(d, caps(p, (0, -.30, .62), (0, -.62, .70), .21, .15), .12)
    q = p * F((1.35, 1, .82))                                                                  # a tall narrow tail
    d = chain(q, d, [(0, .72, .62 * .82), (0, 1.10, .57 * .82), (0, 1.55, .40 * .82)], [.165, .105, .024], .16)
    save("p34_body", d, ax, ppaint)


def frill(p, k=0.):
    f = ell(p, (0, .24, .17), (.40, .42, .40))
    pl = np.abs((p[..., 1] - .16) * .62 - (p[..., 2] - .20) * .78 + .30 * p[..., 0] ** 2) - .030 + k
    a = np.arctan2(p[..., 0], p[..., 2] - .10)
    return smax(smax(f - .014 * np.cos(a * 13), pl, .03), -(p[..., 2] + .02), .05)


def phead(p, k=0.):
    q = two(p)
    d = ell(p, (0, -.16, .0), (.150 - k, .24, .155 - k))
    d = smin(d, ell(q, (.165, -.06, -.055), (.075, .085, .060)), .06)                         # cheek points
    d = chain(p, d, [(0, -.24, -.015), (0, -.42, -.045)], [.120 - k, .064], .08)
    d = chain(p, d, [(0, -.42, -.030), (0, -.500, -.060), (0, -.525, -.125)], [.058, .040, .012], .03)   # the hook of the beak
    d = smin(d, ell(p, (0, -.34, .050), (.032, .080, .050)), .04)                              # the bump on the nose
    d = smin(d, ell(q, (.085, -.20, .090), (.040, .070, .034)), .03)
    d = smin(d, frill(p, k), .05)
    return smax(d, -ell(p, (0, -.36, -.125), (.09, .165, .050)), .02)


def pheadpaint(v, n):
    x, y, z = v.T
    c = mix(SAND, (.60, .34, .095), .5 + .5 * np.sin(x * 22) * np.sin(y * 20 + z * 9))
    f = st(z + .75 * y, .10, .24) * st(y, -.12, .0)
    r = np.hypot((np.abs(x) - .165) * 1.0, (z - .30) * .9)
    k = mix(TEAL, (.03, .34, .16), .5 + .5 * np.sin(np.arctan2(x, z - .05) * 18))
    ringo = np.exp(-((r - .078) / .020) ** 2) + np.exp(-(r / .028) ** 2)
    k = k * (1 - ringo[:, None]) + F(AMBER) * ringo[:, None]
    e = st(np.hypot(x / .40, (z - .20) / .42), .90, 1.0)
    k = k * (1 - e[:, None]) + F(RUST) * e[:, None]
    c = c * (1 - f[:, None]) + k * f[:, None]
    b = st(-y, .38, .43)
    c = c * (1 - b[:, None]) + F((.16, .095, .04)) * b[:, None]
    m = np.exp(-((y + .20) / .075) ** 2 - ((z - .035) / .06) ** 2) * st(np.abs(x), .05, .10)
    c = c * (1 - .8 * m[:, None]) + F(OLIVE) * .8 * m[:, None]
    lo = st(-n[:, 2], .1, .7) * (1 - b) * (1 - f)
    return c * (1 - lo[:, None]) + F(CREAM) * lo[:, None]


def p34_head():
    p, ax = grid((-.45, -.60, -.20), (.45, .56, .66), 360)
    save("p34_head", phead(p), ax, pheadpaint)


def p34_jaw():
    p, ax = grid((-.16, -.54, -.24), (.16, .10, .02), 260)
    d = chain(p, caps(p, (0, .02, -.115), (0, -.20, -.140), .075, .070), [(0, -.20, -.140), (0, -.40, -.135), (0, -.475, -.105)], [.068, .044, .014], .04)
    save("p34_jaw", smax(d, -ell(p, (0, -.25, -.060), (.055, .19, .045)), .015), ax, pheadpaint)


def _pleg(name, L, r, fwd):
    p, ax = grid((-.16, -.22, -L - .01), (.16, .22, .20), 230)
    d = chain(p, ell(p, (0, 0, 0), (r, r * 1.35, r * 1.5)), [(0, 0, -.04), (0, fwd, -L * .52), (0, -fwd * .3, -L + .06)], [r * .92, r * .58, r * .50], .06)
    d = smin(d, ell(p, (0, -.02 - fwd * .3, -L + .040), (.082, .098, .044)), .05)
    for a in (-.75, -.25, .25, .75):
        d = smin(d, caps(p, (.05 * np.sin(a), -.07 - fwd * .3, -L + .026), (.085 * np.sin(a) * 1.2, -.06 - .060 * np.cos(a) - fwd * .3, -L + .018), .024, .014), .012)
    save(name, smax(d, -(p[..., 2] + L), .008), ax, lambda v, n: ppaint(v + F((0, 0, .5)), n))


def p34_fore():
    _pleg("p34_fore", .50, .105, .05)


def p34_hind():
    _pleg("p34_hind", .54, .135, -.06)


# ---------------------------------------------------------------- skulls
def bone(v, n):
    x, y, z = v.T
    c = mix((.70, .54, .33), (.86, .74, .52), .5 + .5 * np.sin(x * 60 + 3 * np.sin(y * 40)) * np.sin(z * 50 + y * 20))
    lo = st(-n[:, 2], .0, .7)
    return c * (1 - .45 * lo[:, None]) + F((.34, .21, .10)) * .45 * lo[:, None]


def v34_skull():
    p, ax = grid((-.12, -.38, -.11), (.12, .10, .13), 330)
    q = two(p)
    d = vhead(p, .010)
    for c, r in (((.075, -.105, .040), (.062, .036, .034)), ((.055, -.180, .014), (.050, .030, .018)), ((.050, -.225, .010), (.040, .010, .010)), ((.030, -.295, .010), (.020, .011, .007)), ((.075, -.030, .030), (.050, .018, .030))):
        d = smax(d, -ell(q, c, r), .008)
    save("v34_skull", d, ax, bone)


def p34_skull():
    p, ax = grid((-.45, -.60, -.20), (.45, .56, .66), 360)
    q = two(p)
    d = phead(p, .014)
    for c, r in (((.150, -.195, .030), (.100, .058, .056)), ((.075, -.375, -.012), (.050, .034, .020)), ((.165, .22, .30), (.105, .30, .110))):
        d = smax(d, -ell(q, c, r), .014)
    save("p34_skull", d, ax, bone)


if __name__ == "__main__":
    for f in sys.argv[1:] or ("v34_body v34_head v34_jaw v34_thigh v34_shin p34_body p34_head p34_jaw p34_fore p34_hind v34_skull p34_skull").split():
        globals()[f]()
