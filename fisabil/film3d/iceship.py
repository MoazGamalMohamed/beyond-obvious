"""The kit of film 45 «سفينة من جليد رفضت أن تذوب»: a spy film of 1942 with a cold heart: agent Burghi with hat, collar and a false moustache; clear ice and ice with wood in it; splinters; the market cellar with its hams;
scholars in fur; the giant white ship with a face; aeroplanes; the lake among mountains.

Look: tobacco, amber lamps, petrol shadows, celadon ice. No pink, no light blue.
"""
import math
import random

try:
    import bpy
    import bronze as Z
    import godwit as P
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import strata as S0
    import taiga as A
    import villa as V
    from mathutils import Vector
    from milpa import glow
    from post import CREAM, INK, LEATHER, hb                                                          # noqa: F401
    from rogue import ball, cyl, ring
    from strata import Eyes, _dye
    from taxi import MUST, PETR
    A.SKY.update({
        "noir45": ((.060, .046, .028), [(0, (.012, .014, .012)), (.27, (.22, .13, .050)), (.45, (.055, .045, .028)), (1, (.010, .014, .013))], (-4, -4, 7), 1.0, (1, .80, .46)),
        "cold45": ((.085, .090, .066), [(0, (.030, .055, .045)), (.27, (.42, .46, .30)), (.5, (.16, .23, .165)), (1, (.040, .075, .062))], (4, -4, 7), 1.7, (.98, .98, .74)),
        "sea45": ((.095, .092, .064), [(0, (.030, .075, .062)), (.27, (.80, .62, .32)), (.42, (.46, .48, .30)), (.7, (.12, .24, .19)), (1, (.04, .13, .11))], (5, -4, 6), 2.2, (1, .90, .64)),
        "lake45": ((.120, .108, .066), [(0, (.10, .13, .060)), (.27, (.95, .80, .42)), (.42, (.55, .66, .40)), (.7, (.16, .40, .31)), (1, (.04, .22, .18))], (4, -4, 6), 2.8, (1, .92, .64)),
        "warm45": ((.100, .066, .034), [(0, (.10, .045, .015)), (.27, (.90, .46, .12)), (.5, (.42, .26, .085)), (1, (.12, .085, .040))], (-4, -4, 6), 1.9, (1, .76, .42))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- stuff
def ICE(a=.62):
    return K.pbr("i_ice%.2f" % a, (.62, .76, .60), .06, coat=1., bump=.25, bscale=3, alpha=a, sss=.2)


def WICE():
    """Ice of a ship: milky, not clear."""
    return K.pbr("i_wic", (.62, .73, .57), .16, coat=1., bump=.5, bscale=4, col2=(.80, .85, .68), cscale=1.2, sss=.35)


def PYK():
    return K.pbr("i_pyk", (.70, .66, .46), .28, coat=.8, bump=.5, bscale=16, col2=(.52, .40, .20), cscale=9., sss=.25)


def BRICK():
    return K.pbr("i_brk", (.115, .052, .026), .9, bump=1.2, bscale=7, col2=(.17, .080, .038), cscale=4.)


def STONE():
    return K.pbr("i_stn", (.095, .082, .058), .85, bump=1., bscale=6, col2=(.14, .12, .082), cscale=2., coat=.2)


def TOBA():
    return K.pbr("i_tob", (.185, .092, .034), .85, bump=.4, bscale=50)


def block(par=None, loc=(0, 0, 0), s=(.3, .3, .3), wood=False, rot=(0, 0, 0), seed=1):
    """A block of ice; wood = with crumbs of wood in it. Returns its empty."""
    E = K.empty("blk", loc, par)
    E.rotation_euler = rot
    hb(PYK() if wood else ICE(), E, (0, 0, 0), s, bevel=.045 * min(s) / .3)
    r = random.Random(seed)
    if wood:
        for _ in range(60):
            f = r.randrange(3)
            p = [r.uniform(-.92, .92) * s[i] for i in range(3)]
            p[(1, 0, 2)[f]] = (-1 if f == 0 else r.choice((-1, 1))) * s[(1, 0, 2)[f]] * 1.0
            hb(O.WOOD(r.randrange(3)), E, p, (r.uniform(.015, .045) * min(s) / .3, .008, .008), (r.uniform(-1, 1), r.uniform(-1.5, 1.5), r.uniform(-1, 1)), 0)
    else:
        for _ in range(4):                                                                # white feathers of air inside
            ball(K.pbr("i_air", (.86, .90, .76), .8, alpha=.35), E, [r.uniform(-.5, .5) * q for q in s], (r.uniform(.05, .13) * s[0] / .3, .02, r.uniform(.08, .2) * s[2] / .3), (r.uniform(-1, 1), 0, r.uniform(-1, 1)))
    return E


class Shards:
    """Splinters of ice: put(d, p, power) d = seconds since the hit (<= 0: not there), they fall on the floor z0 and lie there."""

    def __init__(self, n=70, m=None, s=(.02, .075), seed=5):
        r = random.Random(seed)
        self.o = [(K.prim("ico_sphere", "shd", m or ICE(.8), None, loc=(0, 0, -9), radius=1, subdivisions=1, scale=[r.uniform(*s) for _ in range(3)]), r.uniform(0, 2 * PI), r.uniform(.3, 1.7), r.uniform(.6, 3.2), r.uniform(-8, 8)) for _ in range(n)]

    def put(self, d, p=(0, 3, 1), power=1., z0=.03):
        for o, a, v, w, q in self.o:
            if d <= 0:
                o.location = (0, 0, -9)
                continue
            w, v = w * power, v * power
            h = p[2] - z0
            te = (w + math.sqrt(w * w + 19.6 * max(.01, h))) / 9.8
            e = min(d, te)
            o.location = (p[0] + v * e * math.cos(a), p[1] + .7 * v * e * math.sin(a), max(z0, p[2] + w * e - 4.9 * e * e))
            o.rotation_euler = (q * e, .7 * q * e, a)


# ---------------------------------------------------------------- people
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad on a secret mission: a jumper of tobacco and rust, dark trousers, an amber scarf."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.30, .125, .030), (.22, .085, .020)), ("z_o25", (.052, .060, .046), (.036, .042, .032)), ("v_scf", (.72, .44, .10), (.58, .33, .06))))
    return z


class Tash:
    """The false moustache; it hangs by one side when k goes to 1, and is gone at 2."""

    def __init__(self, H_):
        self.E = K.empty("tsh", (0, -.318, .105), H_)
        m = K.pbr("i_tsh", (.030, .018, .010), .7, bump=1., bscale=40)
        for q in (-1, 1):
            K.tube("tsh", [(0, 0, .012), (q * .06, -.012, .014), (q * .12, -.002, -.006), (q * .165, .012, .030)], .034, m, self.E, [.9, 1.15, .8, .15])

    def put(self, t=0., k=0.):
        self.E.rotation_euler = (0, 1.15 * min(1, k) + (.12 * math.sin(7 * t) if 0 < k <= 1 else 0), 0)
        self.E.location = (-.05 * min(1, k), -.318, .105 - .08 * min(1, k) - 3 * max(0, k - 1))


def hat(par, loc=(0, .05, .30), s=1., m=None):
    h = K.empty("fed", loc, par)
    h.rotation_euler, h.scale = (-.16, .08, 0), (s,) * 3
    V.lathe("fed", [(.46, .020), (.47, .004), (.40, -.006), (.29, .0), (.285, .10), (.262, .215), (.20, .262), (.09, .225), (0, .215)], m or TOBA(), h, n=80, sy=1.10)
    V.lathe("fed", [(.293, .012), (.297, .016), (.291, .070), (.286, .074)], INK(), h, n=80, sy=1.10)
    return h


def agent(tash=True, hat_=True, coat=True):
    """Burghi as secret agent number zero. Returns (b, Tash or None)."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat_:
        hat(H_)
    if coat:                                                                              # a collar, turned up
        n, k = 50, 8
        a, f = np.meshgrid(np.linspace(-PI + .5, PI - .5, n), np.linspace(0, 1, k))
        r = .17 + .10 * f
        K.mesh("col", np.stack([r * np.sin(a), r * np.cos(a), .355 + .17 * f * (1 - .35 * (np.abs(a) / PI) ** 3)], -1).reshape(-1, 3), OK.grid(n, k), TOBA(), B).modifiers.new("s", "SOLIDIFY").thickness = .018
        for q in (-1, 1):
            ball(O.BRASS(), B, (q * .10, -.262, .355), .018)
    return b, (Tash(H_) if tash else None)


def sci(kind="expert1", s=.82, fur=True):
    """A scholar in a cold cellar: fur cap, thick scarf."""
    f = Z.folk(kind, (0, 0, 0), 0, s)
    if fur:
        m = K.pbr("i_fur", (.24, .15, .070), 1., bump=2.2, bscale=26, col2=(.34, .23, .12), cscale=9)
        V.lathe("fur", [(.262, .0), (.292, .04), (.292, .12), (.24, .17), (.22, .24), (.10, .27), (0, .27)], m, f.H, n=60).location = (0, .02, .22)
        for q in (-1, 1):
            ball(m, f.H, (q * .262, .02, .12), (.055, .10, .13))
    return f


def shiver(t, a=1.):
    return a * .012 * math.sin(41 * t)


# ---------------------------------------------------------------- places
def ham(loc, s=1., seed=1, par=None):
    """A smoked ham in its net, with a paper label, on a hook. Its origin is the hook; returns put(t, k)."""
    r = random.Random(seed)
    E = K.empty("ham", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("i_ham", (.26, .070, .026), .5, coat=.5, bump=.6, bscale=9, col2=(.40, .15, .055), cscale=3)
    K.tube("hok", [(0, 0, .55), (0, 0, .08), (.05, 0, .0), (.02, 0, -.05)], .012, O.BRASS(), E)
    V.lathe("ham", [(0, -.03), (.055, -.05), (.075, -.12), (.17, -.24), (.27, -.42), (.265, -.58), (.17, -.70), (0, -.735)], m, E, n=46, sy=.72)
    for k in range(5):
        z = -.18 - .11 * k
        w = float(np.interp(-z, [.12, .24, .42, .58, .70], [.075, .17, .27, .265, .17]))
        K.tube("net", [(1.02 * w * math.cos(i * PI / 14), .735 * w * math.sin(i * PI / 14), z + .02 * (i % 2)) for i in range(29)], .007, CREAM(), E)
    for i in range(6):
        a = i * PI / 3
        K.tube("net", [(1.03 * w_ * math.cos(a), .745 * w_ * math.sin(a), -z_) for z_, w_ in ((.12, .075), (.24, .17), (.42, .27), (.58, .265), (.70, .17))], .006, CREAM(), E)
    hb(CREAM(), E, (.16, -.17, -.20), (.055, .003, .035), (0, .3, 0), .002)
    ph = r.uniform(0, 6)

    def put(t, k=.05, z=0.):
        E.rotation_euler = (.4 * k * math.sin(1.7 * t + ph), k * math.sin(2.1 * t + ph), z)
    put.E = E
    return put


def cellar(w=6., y=6.2, h=3.3, floor=True, lamps=((-1.6, 3.4), (1.6, 3.4)), power=60):
    """A vaulted cellar under the market: brick, ribs, frost at the foot of the walls, enamel lamps. Returns lamps [(empty, light)]."""
    if floor:
        hb(STONE(), None, (0, 3., -.05), (w, 5., .05), bevel=0)
    n, k = 60, 12
    a, d = np.meshgrid(np.linspace(-.05, PI + .05, n), np.linspace(-1., y, k))
    K.mesh("vlt", np.stack([w * .62 * np.cos(a), d, .9 + (h - .9) * np.sin(a).clip(-.4, 1)], -1).reshape(-1, 3), OK.grid(n, k), BRICK(), None)
    hb(BRICK(), None, (0, y, h / 2), (w, .05, h), bevel=0)
    for j in range(3):
        yy = 2.2 + 1.9 * j
        K.tube("rib", [(w * .60 * math.cos(q), yy, .9 + (h - 1.02) * max(-.45, math.sin(q))) for q in np.linspace(-.2, PI + .2, 40)], .085, STONE(), None)
    r = random.Random(3)
    fm = K.pbr("i_frs", (.70, .78, .60), .5, sss=.3, bump=1., bscale=20)
    for _ in range(46):
        s = r.uniform(.05, .17)
        x = r.choice((-1, 1)) * r.uniform(w * .52, w * .62)
        ball(fm, None, (x, r.uniform(1.5, y), .02), (s, s * 1.4, .5 * s))
    L_ = []
    for x, yy in lamps:
        E = K.empty("lmp", (x, yy, h - .15))
        K.tube("lmp", [(0, 0, 0), (0, 0, -.60)], .008, INK(), E)
        V.lathe("lmp", [(.26, -.80), (.255, -.79), (.10, -.66), (.04, -.60), (0, -.60)], PETR(), E, n=50)
        ball(glow("i_blb", (1, .72, .34), 3.), E, (0, 0, -.78), .055)
        l = K.light("POINT", (0, 0, -.88), power, (1, .74, .38), .10)
        l.parent = E
        l.visible_glossy = False
        L_.append((E, l))
    return L_


def door(loc=(0, 5, 0), s=1., rot=0.):
    """A steel door of a cold store with a small hatch. Returns (put(open 0..1, hatch 0..1), empty)."""
    F_ = K.empty("dor", loc)
    F_.scale, F_.rotation_euler = (s,) * 3, (0, 0, rot)
    m = K.pbr("i_dor", (.075, .115, .085), .45, metal=.4, coat=.4, bump=.4, bscale=12)
    for q in (-1, 1):
        hb(STONE(), F_, (q * .72, .05, 1.05), (.12, .16, 1.05), bevel=.03)
    hb(STONE(), F_, (0, .05, 2.20), (.84, .16, .12), bevel=.03)
    D = K.empty("dor", (-.60, 0, 0), F_)
    hb(m, D, (.60, 0, .50), (.59, .07, .50), bevel=.02)
    hb(m, D, (.60, 0, 1.86), (.59, .07, .20), bevel=.02)
    for x in (.16, 1.04):
        hb(m, D, (x, 0, 1.33), (.155, .07, .34), bevel=.02)
    for x in (.08, 1.12):
        for i in range(8):
            ball(O.BRASS(), D, (x, -.075, .12 + .26 * i), .022)
    HT = hb(m, D, (.60, -.03, 1.33), (.29, .03, .335), bevel=.01)
    ring(O.BRASS(), D, (1.0, -.13, .92), .10, .020, (PI / 2, 0, 0))

    def put(op=0., hatch=0.):
        D.rotation_euler = (0, 0, 1.75 * op)
        HT.location = (.60 - .56 * hatch, -.055, 1.33)
    put(0, 0)
    return put, F_


def plane(par=None, loc=(0, 0, 0), s=1., rot=0., m=None):
    """A small twin-engined aeroplane, 1.0 long, nose at -y. Returns (empty, [propellers])."""
    E = K.empty("pln", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    m = m or MUST()
    ball(m, E, (0, 0, .16), (.095, .50, .095))
    hb(m, E, (0, -.08, .17), (.62, .10, .014), bevel=.012)
    hb(m, E, (0, .43, .19), (.20, .055, .010), bevel=.008)
    hb(m, E, (0, .45, .27), (.010, .055, .09), bevel=.008)
    ball(K.pbr("i_cck", (.10, .16, .12), .05, coat=1.), E, (0, -.24, .225), (.050, .12, .055))
    PR = []
    for q in (-1, 1):
        ball(m, E, (q * .24, -.16, .16), (.052, .14, .052))
        p = K.empty("pln", (q * .24, -.305, .16), E)
        for k in range(3):
            hb(INK(), p, (.055 * math.cos(2.094 * k), 0, .055 * math.sin(2.094 * k)), (.055, .004, .010), (0, -2.094 * k, 0), 0)
        PR.append(p)
        ring(INK(), E, (q * .24, -.12, .045), .030, .014, (0, PI / 2, 0))
    return E, PR


class Ship:
    """The ship of ice, bow at -y, 6.4 long, 2.5 wide, deck at z 1.95 (s = 1), waterline z 0; two eyes at the bow, icicles for a beard; planes = a row of toys on deck.
    put(t, loc, yaw, s, look, wide, blink, brow, jaw, roll, sag): sag = how far she hangs through in the middle."""

    def __init__(self, face=True, planes=0, tower=True, name="shp", m=None):
        E = self.E = K.empty(name, (0, 0, 0))
        im = self.m = m or WICE()
        n, q_ = 80, 24
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, q_))
        self.G = []
        for sd in (-1, 1):
            wd = 1.25 * np.sin(np.minimum(1, 1.9 * a) * PI / 2) ** .7 * (.62 + .38 * f)
            p = np.stack([sd * wd, -1.9 * (.30 * f) * (1 - np.minimum(1, 3 * a)) + 6.2 * a, -.4 + 2.35 * f + .30 * (1 - np.minimum(1, 2 * a)) * f], -1).reshape(-1, 3)
            self.G.append((K.mesh(name, p, OK.grid(n, q_), im, E), p))
        u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, 9))
        wd = 1.25 * np.sin(np.minimum(1, 1.9 * u) * PI / 2) ** .7
        p = np.stack([v * wd, -.57 * (1 - np.minimum(1, 3 * u)) + 6.2 * u, 1.95 + .30 * (1 - np.minimum(1, 2 * u))], -1).reshape(-1, 3)
        self.G.append((K.mesh(name, p, OK.grid(n, 9), im, E), p))
        p = np.stack([1.25 * np.meshgrid(np.linspace(-1, 1, 12), np.linspace(0, 1, 9))[0] * (.62 + .38 * np.meshgrid(np.linspace(-1, 1, 12), np.linspace(0, 1, 9))[1]), 6.2 + 0 * np.zeros((9, 12)), -.4 + 2.35 * np.meshgrid(np.linspace(-1, 1, 12), np.linspace(0, 1, 9))[1]], -1).reshape(-1, 3)
        K.mesh(name, p, OK.grid(12, 9), im, E)
        self.T = K.empty(name + "t", (.70, 3.6, 1.95), E)
        if tower:
            hb(im, self.T, (0, 0, .34), (.34, .56, .36), bevel=.05)
            hb(im, self.T, (0, -.05, .86), (.25, .38, .18), bevel=.04)
            for i in range(4):
                hb(INK(), self.T, (-.20 + .13 * i, -.572, .46), (.042, .012, .05), bevel=.008)
            cyl(im, self.T, (0, 0, 1.30), .028, .60)
        self.P = []
        for i in range(planes):
            e, pr = plane(E, (-.42 + (.0 if i % 2 else -.32), 1.2 + .62 * i, 1.97), .62, .5)
            self.P.append((e, pr))
        self.y = self.MO = None
        if face:
            self.y = Eyes(E, (0, -.64, 1.62), 2.6, gap=.14, brow=CREAM())
            self.MO = ball(K.pbr("t_mth", (.11, .018, .010), .5), E, (0, -.42, .98), (.12, .05, .04))
        r = random.Random(6)
        for i in range(22):
            q = (i - 10.5) / 10.5
            ln = .22 + .28 * (1 - q * q) + r.uniform(-.06, .06)
            K.prim("cone", name, im, E, loc=(.50 * q, -.36 + .62 * abs(q) ** 1.1, .74 - ln / 2), rot=(PI, 0, 0), radius1=.055, radius2=.004, depth=ln, vertices=12)

    def put(self, t, loc=(0, 6, 0), yaw=0., s=1., look=(0, 0), wide=.85, blink=9., brow=.3, jaw=.0, roll=0., pitch=0., sag=0.):
        self.E.location, self.E.scale = loc, (s,) * 3
        self.E.rotation_euler = (pitch, roll, yaw)
        for o, p in self.G:
            q = p.copy()
            q[:, 2] -= sag * np.sin(PI * np.clip(q[:, 1] / 6.2, 0, 1)) ** 1.5
            A.put(o, q)
        g = lambda y: sag * math.sin(PI * min(1, max(0, y / 6.2))) ** 1.5                  # noqa: E731
        self.T.location = (.70, 3.6, 1.95 - g(3.6))
        for i, (e, pr) in enumerate(self.P):
            e.location.z = 1.97 - g(e.location.y)
            for k in pr:
                k.rotation_euler = (0, 14 * t + i, 0)
        if self.y:
            self.y.put(look=look, wide=wide, blink=blink, brow=brow)
            self.MO.scale = (.12 + .10 * jaw, .05, .025 + .20 * jaw)


def fir(loc, s=1., m=None):
    """A mountain fir."""
    m = m or K.pbr("i_fir", (.055, .125, .050), .85, bump=1., bscale=14, col2=(.09, .17, .06), cscale=4)
    x, y, z = loc
    cyl(O.WOOD(1), None, (x, y, z + .2 * s), .06 * s, .5 * s)
    for k in range(4):
        K.prim("cone", "fir", m, None, loc=(x, y, z + s * (.55 + .28 * k)), radius1=s * (.42 - .085 * k), radius2=.02, depth=s * .42, vertices=14)


def alps(seed=1, y=(14, 26), h=5., m=None, snow=.62):
    """A chain of mountains with white heads behind a lake."""
    r = np.random.default_rng(seed)
    n, k = 170, 60
    x, d = np.meshgrid(np.linspace(-22, 22, n), np.linspace(y[0], y[1], k))
    z = np.zeros_like(x) - .4
    for i in range(16):
        cx, cy, hh = r.uniform(-20, 20), r.uniform(y[0] + 3, y[1]), h * r.uniform(.45, 1.05)
        q = np.hypot((x - cx) * (1 + .12 * np.sin(3 * d)), (d - cy) * 1.1)
        z = np.maximum(z, hh - 1.25 * q * (1 + .12 * np.sin(4 * np.arctan2(d - cy, x - cx) + i)) - .4)
    z += .10 * np.sin(4 * x + d) * np.cos(3 * d) * (z > 0)
    o = K.mesh("alp", np.stack([x, d, z], -1).reshape(-1, 3), OK.grid(n, k), m or K.pbr("i_mnt", (.115, .125, .072), .95, bump=1.2, bscale=3, col2=(.17, .16, .095), cscale=1.5), None)
    o.data.materials.append(K.pbr("i_snw", (.80, .80, .62), .7, bump=.5, bscale=4, sss=.2))
    zz = z[:-1, :-1].reshape(-1)
    xx = x[:-1, :-1].reshape(-1)
    for i, p in enumerate(o.data.polygons):
        p.material_index = int(zz[i] > snow * h * (1 + .12 * math.sin(3 * xx[i])))


def lolly(par=None, loc=(0, 0, 0), s=1.):
    """The secret sweet: an ice lolly of apricot with crumbs of wood."""
    E = K.empty("lol", loc, par)
    E.scale = (s,) * 3
    hb(K.pbr("i_lol", (.86, .40, .060), .18, coat=1., bump=.3, bscale=12, sss=.4), E, (0, 0, .14), (.075, .032, .13), bevel=.030)
    hb(O.WOOD(2), E, (0, 0, -.05), (.018, .008, .08), bevel=.005)
    return E


def parcel(par=None, loc=(0, 0, 0), s=1.):
    """Ziad's secret parcel: brown paper, string, a red seal."""
    E = K.empty("prc", loc, par)
    E.scale = (s,) * 3
    hb(K.pbr("i_ppr", (.42, .26, .11), .85, bump=.6, bscale=18), E, (0, 0, 0), (.13, .085, .17), bevel=.012)
    hb(CREAM(), E, (0, 0, 0), (.134, .089, .008), bevel=.002)
    hb(CREAM(), E, (0, 0, 0), (.008, .089, .174), bevel=.002)
    ball(S0.TOM(), E, (0, -.092, 0), (.035, .010, .035))
    return E


def vec(*a):
    return Vector(a)
