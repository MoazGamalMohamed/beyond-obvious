"""The kit of film 49 «جوزة واحدة... وغضب سبعة عشر عاما!»: crows that never forget a face; Burghi took one walnut and is wanted by a whole city.

Look: autumn at golden hour: roofs of tomato and petrol, chestnut trees of copper and mustard, long warm shadows; the crows are round and petrol-dark with straw beaks and very strict brows.
A cave man's mask of rubber (the feared one) and a polite one with a moustache; walnuts everywhere.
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
    import taxi as T0
    import villa as V
    from mathutils import Vector
    from milpa import glow
    from milky import BRAS, IVOR, OLIV, STEEL, HTAN
    from post import CREAM, INK, LEATHER, hb
    from rogue import ball, cyl, ring
    from strata import Eyes, _dye
    from taxi import MUST, PETR
    A.SKY.update({
        "gold49": ((.125, .092, .050), [(0, (.16, .095, .035)), (.27, (1.0, .66, .24)), (.5, (.62, .52, .26)), (1, (.16, .26, .19))], (-5, -4, 5), 2.9, (1, .80, .48)),
        "park49": ((.118, .108, .064), [(0, (.13, .10, .04)), (.27, (.95, .80, .42)), (.5, (.50, .60, .34)), (1, (.14, .30, .22))], (4, -4, 7), 2.8, (1, .88, .60)),
        "dusk49": ((.060, .058, .040), [(0, (.10, .060, .025)), (.27, (.52, .25, .070)), (.5, (.10, .11, .070)), (1, (.012, .032, .030))], (5, -4, 6), 2.1, (1, .80, .50)),
        "room49": ((.110, .082, .044), [(0, (.050, .034, .016)), (.4, (.36, .23, .090)), (1, (.09, .068, .034))], (-3, -4, 7), 1.8, (1, .84, .55)),
        "head49": ((.070, .062, .036), [(0, (.030, .020, .008)), (.4, (.16, .085, .030)), (1, (.030, .060, .050))], (3, -4, 7), 1.8, (1, .82, .52))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- stuff
def FEAT(n=0):
    """The feathers of a crow: petrol, brown petrol, dark brown, never plain black."""
    c = ((.020, .042, .042), (.034, .042, .034), (.046, .034, .022))[n % 3]
    return K.pbr("n_fea%d" % (n % 3), c, .34, coat=.45, bump=.35, bscale=20)


def BEAK():
    return K.pbr("n_bek", (.50, .30, .070), .42)


def COPP(n=0):
    """The leaves of autumn: copper, mustard, tomato, a late green."""
    c = ((.46, .17, .035), (.60, .34, .050), (.42, .085, .028), (.24, .23, .050))[n % 4]
    return K.pbr("n_lea%d" % (n % 4), c, .75, bump=.7, bscale=9, col2=tuple(.72 * q for q in c), cscale=3., sss=.1)


def BARK():
    return K.pbr("n_brk", (.12, .070, .034), .9, bump=1.2, bscale=14)


def SHELL():
    return K.pbr("n_shl", (.40, .22, .085), .62, bump=1.3, bscale=15)


def RUBB():
    return K.pbr("n_rub", (.50, .27, .13), .5, bump=.5, bscale=7, coat=.25, sss=.15)


# ---------------------------------------------------------------- the crow
class Crow:
    """A crow, about .62 high, front to -y. put(t, loc, rot, s, look, brow, jaw, hop, nod, tilt, yaw, wide, fly 0..1, flap): fly opens the wings and tucks the legs in."""

    def __init__(self, n=0, band=False, hat=None):
        self.E = E = K.empty("cr9", (0, 0, 0))
        self.ph = .37 * n
        m, bk = FEAT(n), BEAK()
        self.B = B = K.empty("cr9b", (0, 0, .24), E)
        ball(m, B, (0, .03, 0), (.155, .205, .165), (.35, 0, 0))
        ball(FEAT(n + 1), B, (0, -.075, -.01), (.105, .10, .115), (.35, 0, 0))
        for i in range(3):
            ball(m, B, (.035 * (i - 1), .27, -.10), (.034, .13, .016), (.42, 0, -.16 * (i - 1)))
        self.H = K.empty("cr9h", (0, -.075, .19), B)
        ball(m, self.H, (0, 0, 0), (.122, .120, .116))
        for i in range(3):                                                    # a tuft that never lies down
            K.prim("cone", "tuf", m, self.H, loc=(.020 * (i - 1), .02, .125), rot=(-.35 - .1 * i, .3 * (i - 1), 0), radius1=.020, radius2=.002, depth=.075, vertices=12)
        self.e = Eyes(self.H, (0, -.090, .025), .66, gap=.095, brow=K.pbr("n_brw", (.10, .062, .030), .6))
        K.prim("cone", "bek", bk, self.H, loc=(0, -.180, -.035), rot=(PI / 2, 0, 0), radius1=.040, radius2=.004, depth=.16, vertices=24)
        self.J = K.prim("cone", "bek", bk, self.H, loc=(0, -.162, -.062), rot=(PI / 2, 0, 0), radius1=.029, radius2=.004, depth=.115, vertices=24)
        self.W, self.L = [], []
        for q in (-1, 1):
            w = K.empty("cr9w", (q * .135, .0, .055), B)
            w2 = K.empty("cr9v", (0, 0, 0), w)
            ball(m, w2, (q * .02, .07, -.055), (.032, .165, .105), (.42, 0, 0))
            o = K.empty("cr9o", (0, 0, 0), w)                                 # the open wing: five long feathers
            for i in range(5):
                a = -.20 + .30 * i
                ball(FEAT(n + (i % 2)), o, (q * (.20 - .010 * i) * math.cos(a) + q * .03, .02 + .20 * math.sin(a), 0), (.20 - .016 * i, .040, .010), (0, 0, q * a))
            ball(m, o, (q * .09, .01, .004), (.12, .060, .024))
            self.W.append((q, w, w2, o))
            leg = K.empty("cr9l", (q * .052, .02, -.125), B)
            K.tube("cr9l", [(0, 0, 0), (0, .008, -.075), (0, 0, -.115)], .010, bk, leg)
            for a in (-.55, 0, .55):
                K.tube("cr9l", [(0, 0, -.112), (.055 * math.sin(a), -.055 * math.cos(a), -.114)], .008, bk, leg)
            if band and q > 0:
                ring(S0.TOM(), leg, (0, .004, -.070), .017, .008)
            self.L.append((q, leg))
        if hat == "cap":                                                      # the police of the birds
            C = K.empty("cr9c", (0, .005, .085), self.H)
            C.rotation_euler = (-.12, 0, 0)
            V.lathe("cr9c", [(.088, 0), (.092, .030), (.108, .055), (.100, .070), (0, .078)], PETR(), C, n=40)
            ring(MUST(), C, (0, 0, .018), .092, .006)
            ball(INK(), C, (0, -.088, .004), (.070, .050, .006), (.25, 0, 0))
            ball(BRAS(), C, (0, -.106, .045), (.016, .006, .018))
        elif hat == "tie":
            for q in (-1, 1):
                ball(S0.TOM(), B, (q * .035, -.175, .085), (.034, .014, .024), (0, .3 * q, 0))
        elif hat == "bow":
            for q in (-1, 1):
                ball(MUST(), self.H, (.05 + q * .036, -.02, .12), (.036, .016, .026), (0, .4 * q, 0))
        elif hat == "specs":
            for q in (-1, 1):
                ring(BRAS(), self.H, (q * .063, -.142, .020), .058, .006, (PI / 2, 0, 0))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), brow=-.8, jaw=0., hop=0., nod=0., tilt=0., yaw=0., wide=.75, fly=0., flap=None):
        t_ = t + self.ph
        self.E.location, self.E.rotation_euler, self.E.scale = Vector(loc) + Vector((0, 0, .10 * abs(math.sin(6 * t_)) * hop)), (0, 0, rot), (s,) * 3
        self.B.rotation_euler = (.05 * math.sin(1.7 * t_) - .45 * fly, 0, 0)
        self.H.rotation_euler = (nod + .35 * fly, tilt, yaw + .06 * math.sin(.9 * t_))
        self.J.rotation_euler = (PI / 2 + .5 * jaw, 0, 0)
        self.J.location.z = -.062 - .020 * jaw
        self.e.put(look, wide, blink=t_, brow=brow)
        f = .75 * math.sin(11 * t_) if flap is None else flap
        for q, w, w2, o in self.W:
            w2.scale = (max(.001, 1 - fly),) * 3
            o.scale = (max(.001, fly),) * 3
            w.rotation_euler = (0, -q * f * fly, 0)
        for q, leg in self.L:
            leg.rotation_euler = (1.25 * fly, 0, 0)


class Flock:
    """Many crows at once, each sitting on its place. put(t, places [(x, y, z, rot)...], s, gaze (x, y, z) they all look at, **as Crow)."""

    def __init__(self, n=8, band=0, hats=()):
        self.C = [Crow(i, i < band, hats[i] if i < len(hats) else None) for i in range(n)]

    def put(self, t, places, s=1., gaze=None, jaw=None, **k):
        for i, (c, p) in enumerate(zip(self.C, places)):
            if p is None:
                c.E.location = (0, 0, -90)
                continue
            x, y, z, r = (tuple(p) + (0.,))[:4]
            q = dict(k)
            if gaze is not None:
                yw, lk = aim((x, y, z), r, gaze)
                q.update(yaw=yw, look=lk)
            c.put(t, (x, y, z), r, s, jaw=jaw(i) if callable(jaw) else (jaw or 0.), **q)


def aim(p, rot, g):
    """How a crow at p (turned by rot) must turn its head to look at g: (yaw, look)."""
    a = math.atan2(g[0] - p[0], -(g[1] - p[1])) - rot
    a = (a + PI) % (2 * PI) - PI
    y = max(-1.25, min(1.25, .85 * a))
    d = max(.4, math.hypot(g[0] - p[0], g[1] - p[1]))
    return y, (max(-.9, min(.9, 1.2 * (a - y))), max(-.9, min(.9, 1.4 * (g[2] - p[2] - .45) / d)))


# ---------------------------------------------------------------- trees, leaves, roofs
def tree(loc=(0, 0, 0), s=1., seed=0, crown=1., tone=0, par=None):
    """An autumn chestnut: trunk, five boughs, a crown of leaf balls. Returns (E, perches): places on the boughs in the world for s and loc given."""
    r = random.Random(seed)
    E = K.empty("tre", loc, par)
    E.scale = (s,) * 3
    K.tube("tre", [(0, 0, -.1), (.05, 0, .7), (-.03, 0, 1.4), (.02, 0, 2.2)], .13, BARK(), E, [1.4, 1, .85, .5])
    Q = []
    for i in range(5):
        q = 1 if i % 2 else -1
        z = 1.15 + .24 * i
        L_ = r.uniform(.85, 1.25) * (1.1 - .10 * i)
        d = r.uniform(-.25, .25)
        K.tube("tre", [(0, 0, z), (q * .45 * L_, d * .5, z + .16), (q * L_, d, z + .20)], .050, BARK(), E, [1.5, 1, .55])
        for f in (.55, .85):
            Q.append((loc[0] + s * q * f * L_, loc[1] + s * d * f, loc[2] + s * (z + .165 + .035 * f + .03)))
    if crown > 0:
        for i in range(26):
            a, h = r.uniform(0, 2 * PI), r.uniform(0, 1)
            R_ = crown * (1.15 - .75 * h) * math.sqrt(r.random())
            k = r.uniform(.22, .42) * (.6 + .4 * crown)
            ball(COPP(tone + r.randrange(3)), E, (R_ * math.cos(a), .35 + .8 * R_ * math.sin(a), 2.05 + 1.0 * h), (k, k * .9, k * .72))
    return E, Q


class Leaves:
    """Leaves that sail down for ever. put(t, k=how many of them 0..1, wind)."""

    def __init__(self, n=40, seed=1, box=((-5, 5), (2.8, 9), (0, 4.6))):
        r = random.Random(seed)
        self.b = box
        self.o = [(ball(COPP(i), None, (0, 0, -9), (.055, .038, .006)), r.random(), r.random(), r.random(), r.uniform(.7, 1.3)) for i in range(n)]

    def put(self, t, k=1., wind=.4):
        (x0, x1), (y0, y1), (z0, z1) = self.b
        for i, (o, a, b, c, v) in enumerate(self.o):
            if i >= k * len(self.o):
                o.location = (0, 0, -9)
                continue
            h = (c - .11 * v * t) % 1
            x = (a + wind * .10 * t) % 1
            o.location = (x0 + (x1 - x0) * x + .25 * math.sin(2.1 * t * v + 9 * a), y0 + (y1 - y0) * b, z0 + (z1 - z0) * h)
            o.rotation_euler = (1.1 * math.sin(2.3 * t * v + 7 * b), .9 * math.sin(1.9 * t * v + 5 * a), 6 * c + t * v)


def litter(n=90, seed=1, box=((-5, 5), (2.6, 9)), z=0.):
    """Leaves that lie on the ground."""
    r = random.Random(seed)
    for i in range(n):
        ball(COPP(r.randrange(4)), None, (r.uniform(*box[0]), r.uniform(*box[1]), z + .008), (.060, .042, .005), (r.uniform(-.15, .15), r.uniform(-.15, .15), r.uniform(0, 6)))


def roofs(y=6., n=7, seed=1, z=-1.6, s=1.5, lit=.8):
    """The roofs of the city under us: a row of gabled houses with chimneys, pushed below the edge of the shot."""
    return T0.street(y, n, seed, -.5 * n * s * 1.05, s, lit, .03, z)


def ridge(y=4., w=5., z=0., tone=0):
    """A long roof ridge to walk on: tiles down both sides, a ridge pole at height z."""
    c = ((.36, .095, .038), (.060, .11, .085))[tone % 2]
    m = K.pbr("n_til%d" % (tone % 2), c, .7, bump=.5, bscale=9, col2=tuple(.65 * q for q in c), cscale=3.)
    nx = int(w * 2 / .26)
    for q in (-1, 1):
        for j in range(5):
            for i in range(nx):
                hb(m, None, (-w + .26 * (i + .5 * (j % 2)) + .13, y + q * (.10 + .20 * j), z - .09 - .155 * j), (.122, .125, .018), (-q * .66, 0, 0), bevel=.010)
    K.tube("rdg", [(-w - .1, y, z - .02), (w + .1, y, z - .02)], .055, m, None)


def chimney(loc=(0, 0, 0), h=.9, s=1.):
    """A brick chimney with two pots."""
    E = K.empty("chm", loc)
    E.scale = (s,) * 3
    m = K.pbr("n_brc", (.36, .13, .055), .9, bump=.6, bscale=10)
    for j in range(int(h / .09)):
        for i in range(3):
            hb(m, E, (-.17 + .17 * i + (.04 if j % 2 else -.04), 0, .045 + .09 * j), (.078, .17, .040), bevel=.008)
    hb(STONE9(), E, (0, 0, h + .03), (.30, .22, .035), bevel=.01)
    for q in (-1, 1):
        V.lathe("chm", [(.085, 0), (.070, .20), (.082, .22), (.06, .22), (.055, .02)], m, E, n=30).location = (q * .13, 0, h + .06)
    return E


def STONE9():
    return K.pbr("n_sto", (.34, .28, .18), .85, bump=.5, bscale=8)


# ---------------------------------------------------------------- things of the story
def nut(par=None, loc=(0, 0, 0), s=1.):
    """A walnut, .16 long at s = 1."""
    E = K.empty("nut", loc, par)
    E.scale = (s,) * 3
    ball(SHELL(), E, (0, 0, 0), (.072, .064, .080))
    ring(K.pbr("n_sh2", (.24, .125, .045), .7), E, (0, 0, 0), .072, .008, (0, PI / 2, 0))
    ball(SHELL(), E, (0, 0, .080), (.010, .010, .012))
    return E


class Half:
    """A cracked walnut: two shells and the brain-shaped kernel. put(loc, s, open 0..1, rot)."""

    def __init__(self):
        self.E = K.empty("nth", (0, 0, 0))
        self.h = []
        for q in (-1, 1):
            e = K.empty("nth", (0, 0, 0), self.E)
            V.lathe("nth", [(0, -.080), (.045, -.066), (.068, -.030), (.072, 0), (.062, 0), (.058, -.026), (.036, -.056), (0, -.068)], SHELL(), e, n=40).rotation_euler = (0, 0, 0)
            self.h.append((q, e))
        self.k = K.empty("ntk", (0, 0, 0), self.E)
        for i in range(8):
            a = 2 * PI * i / 8
            ball(K.pbr("n_ker", (.66, .44, .20), .6, bump=.4), self.k, (.030 * math.cos(a), .030 * math.sin(a), .010 * (-1) ** i), (.026, .026, .030))

    def put(self, loc, s=1., open_=0., rot=(0, 0, 0)):
        self.E.location, self.E.scale, self.E.rotation_euler = loc, (s,) * 3, rot
        for q, e in self.h:
            e.location = (q * .10 * open_, 0, 0)
            e.rotation_euler = (0, (PI if q > 0 else 0) + q * .8 * open_, 0)
        self.k.scale = (max(.001, open_),) * 3


def screw(par=None, loc=(0, 0, 0), s=1.):
    """The small brass screw that Burghi has lost: head on top, .30 long."""
    E = K.empty("scw", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("n_scw", (.90, .56, .12), .16, metal=1.)
    V.lathe("scw", [(0, .150), (.060, .145), (.085, .125), (.085, .105), (.034, .085), (.030, -.10), (0, -.150)], m, E, n=50)
    K.tube("scw", [(.034 * math.cos(a), .034 * math.sin(a), .07 - .20 * a / (12 * PI)) for a in np.linspace(0, 12 * PI, 150)], .008, m, E)
    for r_ in (0, PI / 2):
        hb(INK(), E, (0, 0, .149), (.055, .009, .004), (0, 0, r_ + .3), bevel=0)
    return E


def mask(kind="cave", par=None, loc=(0, 0, 0), s=1.):
    """A rubber face, .5 high, front to -y: "cave" = the cave man (the feared one), "kind" = a polite man with a moustache."""
    E = K.empty("msk", loc, par)
    E.scale = (s,) * 3
    if kind == "cave":
        m, hr = RUBB(), K.pbr("n_hai", (.13, .060, .022), .9, bump=1.6, bscale=22)
        ball(m, E, (0, .02, 0), (.185, .13, .235))
        ball(m, E, (0, -.075, .085), (.165, .060, .046))                           # one long brow
        ball(m, E, (0, -.115, -.005), (.062, .055, .052))
        ball(m, E, (0, -.055, -.135), (.125, .080, .075))
        for q in (-1, 1):
            ball(INK(), E, (q * .070, -.095, .030), (.036, .020, .026))
            ball(K.pbr("n_msy", (.86, .66, .20), .3, emit=(1, .74, .22), es=.5), E, (q * .070, -.108, .030), (.013, .010, .013))
            ball(m, E, (q * .190, .02, .0), (.030, .035, .055))
            ball(hr, E, (q * .075, -.110, .112), (.075, .030, .024), (0, q * .28, 0))
        ball(INK(), E, (0, -.128, -.125), (.080, .016, .024))
        for i in range(5):
            hb(IVOR(), E, (-.052 + .026 * i, -.140, -.118 + .010 * (i % 2)), (.010, .006, .013), bevel=.003)
        r = random.Random(4)
        for i in range(34):
            a = PI * i / 33
            ball(hr, E, (.19 * math.cos(a), .02 + r.uniform(-.03, .05), .10 + .17 * math.sin(a)), (.050, .070, .060))
        for i in range(17):
            a = PI + PI * i / 16
            ball(hr, E, (.165 * math.cos(a), -.045, -.08 + .165 * math.sin(a)), (.034, .045, .050))
    else:
        m, hr = K.pbr("n_rb2", (.62, .38, .20), .45, coat=.3, sss=.15), K.pbr("n_ha2", (.44, .40, .30), .8, bump=.8)
        ball(m, E, (0, .02, 0), (.165, .13, .215))
        ball(m, E, (0, -.115, -.010), (.028, .042, .036))
        for q in (-1, 1):
            ball(CREAM(), E, (q * .062, -.092, .045), (.034, .020, .026))
            ball(INK(), E, (q * .062, -.109, .045), (.013, .008, .015))
            ring(BRAS(), E, (q * .064, -.118, .042), .046, .005, (PI / 2, 0, 0))
            ball(m, E, (q * .168, .02, .0), (.024, .032, .048))
            ball(hr, E, (q * .040, -.118, -.060), (.046, .020, .016), (0, q * .35, 0))
            ball(hr, E, (q * .135, .04, .10), (.045, .085, .070))
        K.tube("msk", [(-.055, -.108, -.105), (0, -.118, -.125), (.055, -.108, -.105)], .008, S0.TOM(), E)
    return E


def wanted(par=None, loc=(0, 0, 0), s=1., kind=0, rot=(0, 0, 0)):
    """A wanted picture of Burghi on cream paper, .8 x .96: kind 0 plain, 1 top hat, 2 beard, 3 false nose, 4 flower pot, 5 specs."""
    E = K.empty("wnt", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    hb(IVOR(), E, (0, 0, 0), (.40, .008, .48), bevel=.004)
    for z in (.40, .345):
        hb(S0.TOM() if z > .38 else INK(), E, (0, -.011, z), (.26 if z > .38 else .17, .002, .018), bevel=0)
    tl = K.pbr("n_brg", (.045, .30, .28), .4, coat=.4)
    ball(tl, E, (0, -.015, .06), (.19, .03, .155))
    for q in (-1, 1):
        ball(CREAM(), E, (q * .075, -.045, .09), (.065, .012, .075))
        ball(INK(), E, (q * .075 + .02, -.058, .08), (.024, .006, .030))
        ball(S0.TOM(), E, (q * .20, -.012, .06), (.035, .02, .055))
    hb(INK(), E, (0, -.048, -.045), (.055, .006, .014), bevel=.004)
    ball(tl, E, (0, -.012, -.25), (.12, .025, .10))
    if kind == 1:
        hb(INK(), E, (0, -.03, .21), (.20, .01, .015), bevel=0)
        hb(INK(), E, (0, -.03, .28), (.11, .01, .065), bevel=.01)
    elif kind == 2:
        for j in range(7):
            ball(LEATHER(), E, (-.13 + .043 * j, -.04, -.11 - .06 * math.sin(PI * j / 6)), (.045, .015, .06))
    elif kind == 3:
        ball(S0.TOM(), E, (0, -.07, .03), (.045, .02, .045))
    elif kind == 4:
        for j in range(8):
            a = PI * j / 4
            ball(MUST(), E, (.23 * math.cos(a), -.010, .06 + .20 * math.sin(a)), (.075, .012, .060), (0, -a, 0))
    elif kind == 5:
        for q in (-1, 1):
            ring(INK(), E, (q * .078, -.066, .09), .075, .010, (PI / 2, 0, 0))
    return E


class Car:
    """A small round car, 1.5 long, nose to -x. put(t, loc, rot, s, v = how fast the wheels turn)."""

    def __init__(self, m=None):
        self.E = E = K.empty("car", (0, 0, 0))
        m = m or S0.TOM()
        hb(m, E, (0, 0, .30), (.75, .34, .16), bevel=.12)
        hb(m, E, (.08, 0, .56), (.42, .30, .18), bevel=.13)
        for q in (-1, 1):
            hb(K.pbr("n_win", (.10, .17, .13), .08, coat=1.), E, (.08, q * .29, .57), (.34, .02, .115), bevel=.03)
        hb(K.pbr("n_win", (.10, .17, .13), .08, coat=1.), E, (-.335, 0, .57), (.02, .24, .11), (0, .25, 0), bevel=.02)
        hb(STEEL(), E, (-.75, 0, .20), (.03, .32, .035), bevel=.02)
        hb(STEEL(), E, (.75, 0, .20), (.03, .32, .035), bevel=.02)
        self.w = []
        for q in (-1, 1):
            ball(glow("n_hed", (1, .84, .50), 1.6), E, (-.735, q * .22, .34), (.03, .065, .065))
            for x in (-.46, .46):
                w = K.empty("whl", (x, q * .33, .15), E)
                cyl(INK(), w, (0, 0, 0), .15, .09, (PI / 2, 0, 0))
                cyl(IVOR(), w, (0, q * .03, 0), .08, .06, (PI / 2, 0, 0))
                hb(S0.TOM(), w, (0, q * .062, 0), (.06, .004, .012), bevel=0)
                self.w.append(w)

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., roll=0., squash=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s, s, s * (1 - .12 * squash))
        for w in self.w:
            w.rotation_euler = (0, -roll, 0)


# ---------------------------------------------------------------- the two
def fug(scarf=True):
    """Burghi on the run: a leather satchel with one walnut's worth of guilt, a tomato scarf; the brass screw on his head sits loose (screw_off() takes it away)."""
    b = P.burghi(cap=False, pillow=False)
    B = bpy.data.objects["b_body"]
    if scarf:
        ring(S0.TOM(), B, (0, -.01, .475), .125, .045)
        hb(S0.TOM(), B, (.12, -.13, .36), (.040, .014, .12), (.12, .25, 0), bevel=.012)
    return b


def noscrew():
    """His brass head screw is gone (it is the one that comes home in the last scene): only the hole is left."""
    H_ = bpy.data.objects["b_head"]
    for o in list(H_.children):
        if o.name.split(".")[0] in ("screw", "shaft", "slot"):
            o.scale = (.0001,) * 3
            o.location = (0, 0, .2)
    ring(INK(), H_, (0, 0, .462), .042, .012)
    ball(INK(), H_, (0, 0, .452), (.040, .040, .014))


HEADTOP = .47


def disguise(kind):
    """Something on Burghi's head so that nobody knows him: "top" hat with a beard, "wig", "pot" with a flower, "lamp" shade, "gran" (scarf and specs), "nest". Returns its empty (on b_head)."""
    H_ = bpy.data.objects["b_head"]
    E = K.empty("dsg", (0, .01, .40), H_)
    if kind == "top":
        V.lathe("dsg", [(.36, 0), (.36, .02), (.215, .03), (.205, .40), (.22, .42), (0, .42)], INK(), E, n=60)
        ring(S0.TOM(), E, (0, 0, .07), .212, .022)
        for i in range(11):
            a = -PI * i / 10
            ball(LEATHER(), H_, (.25 * math.cos(a), -.17 + .10 * abs(math.cos(a)), .10 + .13 * math.sin(a)), (.065, .055, .075))
    elif kind == "wig":
        r = random.Random(6)
        for i in range(46):
            a, h = r.uniform(0, 2 * PI), r.uniform(-.24, .14)
            if math.sin(a) < -.35 and h < .02:
                continue
            q = math.sqrt(max(.05, 1 - (h / .22) ** 2 * .6))
            ball(K.pbr("n_wig", (.62, .34, .055), .7, bump=.6), E, (.33 * q * math.cos(a), .27 * q * math.sin(a), h), (.085, .085, .080))
    elif kind == "pot":
        V.lathe("dsg", [(.23, -.02), (.29, .24), (.32, .24), (.32, .32), (0, .30)], K.pbr("n_ter", (.46, .17, .065), .8, bump=.3), E, n=60)
        K.tube("dsg", [(0, 0, .30), (.02, 0, .50), (-.01, 0, .72)], .018, OLIV(), E)
        for i in range(9):
            a = 2 * PI * i / 9
            ball(MUST(), E, (.10 * math.cos(a) - .01, -.02, .78 + .10 * math.sin(a)), (.062, .016, .034), (0, -a, 0))
        ball(LEATHER(), E, (-.01, -.035, .78), (.055, .025, .055))
        for q in (-1, 1):
            ball(OLIV(), E, (q * .09, 0, .44), (.085, .012, .032), (0, -q * .5, 0))
    elif kind == "lamp":
        V.lathe("dsg", [(.44, -.10), (.24, .30), (.23, .30), (.43, -.10)], K.pbr("n_shd", (.78, .52, .20), .7, emit=(1, .66, .24), es=.45, bump=.2), E, n=60)
        for i in range(16):
            a = PI * i / 8
            ball(S0.TOM(), E, (.44 * math.cos(a), .44 * math.sin(a), -.125), .022)
    elif kind == "gran":
        n, m = 40, 14
        a, f = np.meshgrid(np.linspace(-PI, PI, n), np.linspace(0, 1, m))
        op = np.clip(np.cos(a), 0, 1) ** 2
        z = .14 - .46 * f * (1 - .60 * op)
        R_ = .37 * np.sqrt(np.clip(1 - ((z + .16) / .33) ** 2, .02, 1)) + .015
        K.mesh("dsg", np.stack([R_ * np.sin(a), -.86 * R_ * np.cos(a) + .02, z], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("n_scf", (.44, .080, .030), .8, bump=.3, col2=(.60, .36, .07), cscale=9), E).modifiers.new("s", "SOLIDIFY").thickness = .012
        for q in (-1, 1):
            ring(BRAS(), H_, (q * .118, -.300, .255), .100, .010, (PI / 2, 0, 0))
    elif kind == "nest":
        r = random.Random(3)
        for i in range(60):
            a, h = r.uniform(0, 2 * PI), r.uniform(-.02, .13)
            K.tube("dsg", [((.24 + .5 * h) * math.cos(a + d), (.24 + .5 * h) * math.sin(a + d), h + r.uniform(-.02, .02)) for d in (-.35, 0, .35)], .011, (BARK(), LEATHER(), HTAN())[i % 3], E)
    return E


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in autumn: a mustard jersey, brown trousers, a petrol scarf."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.50, .28, .045), (.38, .21, .033)), ("z_o25", (.100, .062, .034), (.070, .044, .024)), ("v_scf", (.030, .110, .095), (.022, .080, .070))))
    return z


def masked(kind="sailor", face="cave", loc=(0, 0, 0), rot=0., s=1.):
    """A person who wears one of the two masks. Returns (folk, mask)."""
    f = Z.folk(kind, loc, rot, s)
    m = mask(face, f.H, (0, -.02, .20), 1.25)
    return f, m
