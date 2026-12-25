"""The kit of film 52 «من ترك النار مفتوحة؟»: a fire brigade of two, one engine with one bucket, and a fire that has not slept for fifty years.

Look: a station of petrol-green tiles with a brass pole; brown night, copper sand; a bowl full of orange tongues. The fire: a grumpy giant with bags under the eyes.
"""
import math
import random

try:
    import bpy
    import godwit as P
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import strata as S0
    import taiga as A
    import villa as V
    from bronze import folk
    from m001_knock import cam                                      # noqa: F401
    from mathutils import Matrix, Vector
    from milky import BRAS, IVOR, OLIV, STEEL
    from milpa import glow
    from post import CREAM, INK, LEATHER, hb
    from rogue import ball, cyl, ring
    from strata import Eyes, _dye
    from taxi import LAVA, MUST, PETR
    import club
    A.SKY.update({
        "stat52": ((.090, .082, .052), [(0, (.040, .040, .024)), (.4, (.22, .24, .13)), (1, (.070, .085, .052))], (-3, -4, 7), 2.1, (1, .86, .60)),
        "nite52": ((.034, .036, .026), [(0, (.045, .024, .010)), (.30, (.17, .075, .022)), (.5, (.035, .042, .028)), (1, (.006, .018, .017))], (-3, -4, 7), 1.5, (1, .78, .48)),
        "dawn52": ((.080, .066, .040), [(0, (.14, .070, .024)), (.27, (.92, .50, .13)), (.5, (.32, .33, .17)), (1, (.030, .14, .12))], (5, -4, 5), 2.5, (1, .80, .50)),
        "gold52": ((.095, .085, .046), [(0, (.10, .070, .024)), (.27, (.95, .70, .24)), (.5, (.36, .46, .24)), (1, (.035, .20, .16))], (4, -4, 6), 2.7, (1, .87, .58)),
        "seaa52": ((.040, .062, .040), [(0, (.020, .034, .018)), (.4, (.045, .14, .085)), (1, (.16, .33, .18))], (1, -3, 8), 1.8, (.95, 1, .74)),
        "pit52": ((.080, .040, .014), [(0, (.10, .030, .004)), (.4, (.26, .090, .016)), (.7, (.060, .030, .012)), (1, (.012, .016, .012))], (-2, -4, 6), 1.5, (1, .62, .28)),
        "film52": ((.085, .066, .038), [(0, (.060, .040, .016)), (.35, (.42, .27, .10)), (1, (.13, .090, .042))], (-4, -4, 7), 2.2, (1, .84, .54)),
        "wood52": ((.070, .088, .044), [(0, (.040, .060, .020)), (.3, (.42, .50, .17)), (.55, (.15, .28, .11)), (1, (.030, .13, .080))], (4, -4, 6), 2.3, (1, .90, .60)),
        "germ52": ((.080, .072, .036), [(0, (.060, .044, .014)), (.4, (.30, .21, .060)), (1, (.090, .10, .040))], (-3, -4, 7), 2.1, (1, .86, .52)),
        "moon52": ((.030, .042, .034), [(0, (.026, .028, .016)), (.35, (.060, .085, .055)), (1, (.006, .024, .022))], (-3, -4, 7), 1.35, (.95, .92, .66))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi
FIRE = ((.80, .19, 0), (.95, .35, 0), (1, .54, .008), (1, .68, .06))
FES = (.34, .52, .66, .72)
ease, lerp = (lambda u: u * u * (3 - 2 * u)), (lambda a, b, u: a + (b - a) * u)


# ---------------------------------------------------------------- stuff
def FM(i):
    return K.pbr("f_fir%d" % i, tuple(.42 * c for c in FIRE[i]), .9, emit=FIRE[i], es=FES[i])


def RED():
    return K.pbr("f_red", (.52, .050, .018), .30, coat=.8, bump=.08, bscale=30)


def SCORCH():
    return K.pbr("f_sco", (.20, .105, .045), .95, bump=1.2, bscale=5, col2=(.13, .070, .034), cscale=1.4)


def SANDN():
    """Sand at night."""
    return K.pbr("f_snn", (.21, .115, .046), .95, bump=.8, bscale=12, col2=(.16, .082, .034), cscale=1.2)


def SILV():
    return K.pbr("f_slv", (.62, .60, .48), .30, metal=.75, bump=1.1, bscale=17)


def TILE():
    return K.pbr("f_til", (.040, .20, .155), .25, coat=.7, bump=.1, bscale=10)


def CAMS():
    return K.pbr("f_cam", (.50, .30, .115), .95, bump=1., bscale=30, col2=(.40, .22, .075), cscale=3.)


# ---------------------------------------------------------------- fire
_T = np.array([(-.10, 0), (.12, 0), (.22, .12), (.25, .28), (.19, .46), (.10, .62), (.09, .80), (.15, 1.0), (.0, .88), (-.06, .72), (-.05, .60), (-.12, .66), (-.16, .56), (-.12, .44), (-.20, .32), (-.22, .16)]) if "np" in globals() else None


class Flames:
    """Many cartoon tongues in one go. P = [(x, y, z, size)...]; put(t, k): k = one number or one per tongue (0 = gone); gust (x) bends them all; off moves them all."""

    def __init__(self, P_, seed=1, par=None, core=True):
        P_ = np.array(P_, float)
        r = np.random.RandomState(seed)
        n = len(P_)
        self.P, self.f = P_, r.uniform(0, 6.28, n)
        self.d = np.where(r.rand(n) < .5, 1., -1.)
        self.c = np.arange(n) % 3
        self.L = []
        for c in range(3):
            i = np.where(self.c == c)[0]
            if not len(i):
                continue
            for q in ((1., 0., 0), (.50, -.03, 1)) if core else ((1., 0., 0),):
                F = [tuple(range(16 * j, 16 * j + 16)) for j in range(len(i))]
                m = K.mesh("ffl", np.zeros((16 * len(i), 3)) + np.arange(16 * len(i))[:, None] * 1e-6, F, FM(c if not q[2] else min(3, c + 1)), par, smooth=False)
                self.L.append((m, i, q))

    def put(self, t, k=1., gust=0., off=(0, 0, 0)):
        k = np.broadcast_to(np.asarray(k, float), len(self.P))
        for m, i, (q, dy, _) in self.L:
            f, s = self.f[i, None], (self.P[i, 3] * k[i])[:, None]
            x, z = _T[None, :, 0] * self.d[i, None], _T[None, :, 1]
            h = 1.25 + .42 * np.sin(7 * t + 2 * f) + .2 * np.sin(15 * t + f)
            w = 1 + .15 * np.sin(9 * t + f)
            sw = (.20 * np.sin(4 * t + f) + gust) * z ** 1.4 * h
            X = self.P[i, 0, None] + off[0] + s * (x * w * q + sw * q)
            Y = self.P[i, 1, None] + off[1] + dy * np.sign(s) + 0 * x
            Z_ = self.P[i, 2, None] + off[2] + s * z * h * q + .02 * (q < 1) * s
            Z_ = np.where(s > .001, Z_, -30.)
            A.put(m, np.stack([X, Y, Z_], -1).reshape(-1, 3))


class Sparks:
    """Glowing dust that goes up. put(t, k)."""

    def __init__(self, n=60, box=((-4, 4), (8, 15)), z=(-1.5, 6.5), seed=2, s=.028, v=.22):
        r = random.Random(seed)
        self.z, self.s, self.v = z, s, v
        m = glow("f_spk", (1, .56, .14), 2.2)
        self.o = [(ball(m, None, (0, 0, -30), .02), r.uniform(*box[0]), r.uniform(*box[1]), r.random()) for _ in range(n)]

    def put(self, t, k=1.):
        for o, x, y, p in self.o:
            e = (self.v * t + p) % 1
            o.location = (x + .5 * math.sin(6 * e + 9 * p), y, lerp(*self.z, e)) if k > 0 else (0, 0, -30)
            o.scale = (max(.0005, self.s * (1 - e) * k + .001),) * 3


class Pit:
    """The round hole. f(a, q): the place at angle a, q 0 middle .. .42 foot of the wall .. .60 rim .. 1 desert. spots(n) = places for tongues [(x, y, z, s)...]."""

    def __init__(self, c=(0, 12.5), R=5., d=2.5, m=None, far=22., seed=1, lit=520., out=.10):
        self.c, self.R, self.d, self.far, self.out = c, R, d, far, out
        n, k = 110, 46
        a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
        self.o = K.mesh("pit", np.stack(self.f(a, q), -1).reshape(-1, 3), OK.grid(n, k), m or SCORCH(), None)
        self.li = [K.light("POINT", (c[0] + x * R / 5, c[1] + y * R / 5, -d * .45), lit * (R / 5) ** 2, (1, .48, .14), .8) for x, y in ((-2.4, -1.5), (2.4, -1.5), (0, 1.6), (0, -3.0))] if lit else []
        self.lit = lit * (R / 5) ** 2

    def f(self, a, q):
        R, d = self.R, self.d
        ed = 1 + .035 * np.sin(5 * a + 1) + .02 * np.sin(11 * a)
        r = np.where(q < .42, q / .42 * R * .80, np.where(q < .60, R * (.80 + .20 * (q - .42) / .18), R + (q - .60) / .40 * self.far)) * np.where(q < .6, ed, 1 + (ed - 1) * (1 - (q - .6) / .4))
        z = np.where(q < .42, -d + .10 * d * np.sin(6 * a) * q, np.where(q < .60, -d + d * np.clip((q - .42) / .18, 0, 1) ** .8, self.out * np.sin(3 * a + 7 * q) * (q - .6)))
        return self.c[0] + r * np.cos(a), self.c[1] + .95 * r * np.sin(a), z

    def spots(self, n=210, seed=7, wall=.45, s=(.25, .75)):
        r = random.Random(seed)
        L = []
        for _ in range(n):
            a = r.uniform(0, 2 * PI)
            w = r.random() < wall
            q = .42 + .17 * r.random() if w else .40 * math.sqrt(r.random())
            x, y, z = (float(v) for v in self.f(np.float64(a), np.float64(q)))
            L.append((x, y, z + .02, r.uniform(*s) * (.6 if w else 1.) * self.R / 5))
        return L

    def light(self, t, k=1.):
        for i, l in enumerate(self.li):
            l.data.energy = self.lit * k * (1 + .12 * math.sin(11 * t + 2 * i) + .07 * math.sin(23 * t + i))


class Blaze:
    """The fire himself: a big tired flame with bags under the eyes. About 1.15 high, .8 wide, looks to -y.
    put(loc, t, k, look, wide, blink, brow, talk 0..1, lid 0..1 (1 asleep), yawn 0..1, hands = two points (x, y, z) or None, sx = width, lean, cap 0..1 = the night cap is on)."""

    def __init__(self, s=1., par=None, bags=True, cap=False):
        self.E = E = K.empty("blz", (0, 0, 0), par)
        self.s = s
        self.n, self.m = 44, 16
        self.a, self.v = np.meshgrid(np.linspace(0, 2 * PI, self.n), np.linspace(0, 1, self.m))
        self.L = [(K.mesh("blz", np.zeros((self.n * self.m, 3)), OK.grid(self.n, self.m), FM(i), E), 1 - .20 * i, i) for i in range(4)]
        self.F = F = K.empty("blf", (0, 0, 0), E)
        lm = K.pbr("f_lid", (.62, .16, .0), .7, emit=(.9, .28, 0), es=.12)
        self.ey = Eyes(F, (0, 0, 0), 1.45, .115, brow=K.pbr("f_brw", (.20, .030, .0), .8))
        self.lid = [(q, ball(lm, F, (0, 0, -30), .1)) for q in (-1, 1)]
        if bags:
            bm = K.pbr("f_bag", (.55, .13, .0), .8)
            for q in (-1, 1):
                for i in range(2):
                    K.tube("bag", [(q * .165 + .095 * c, .000 + .010 * i, -.155 - .032 * i - .030 * (1 - c * c)) for c in (-1, -.5, 0, .5, 1)], .0095, bm, F, [.3, 1, 1.2, 1, .3])
        self.M = K.empty("blm", (0, -.03, -.30), F)
        self.mo = ball(K.pbr("f_mth", (.14, .020, .004), .7), self.M, (0, 0, 0), (.09, .03, .03))
        self.tg = ball(K.pbr("f_tng", (.70, .13, .02), .5), self.M, (0, -.012, -.03), (.05, .025, .018))
        self.smile = K.tube("blm", [(-.09, 0, 0), (0, 0, 0), (.09, 0, 0)], .014, K.pbr("f_mth", (.14, .020, .004), .7), self.M, [.6, 1.1, .6])
        self.h = []
        for q in (-1, 1):
            self.h.append((q, K.tube("bla", [(0, 0, .1 * i) for i in range(4)], .062, FM(1), E, [1.2, 1., .85, .8]), [ball(FM(2), E, (0, 0, -30), .05) for _ in range(4)]))
        self.C = None
        if cap:
            self.C = C = K.empty("cap", (0, 0, 0), E)
            self.ct = K.tube("cap", [(0, 0, .1 * i) for i in range(6)], .26, S3_cap(), C, [1.05, .95, .74, .50, .28, .12])
            self.cb = ball(IVOR(), C, (0, 0, 0), .075)
            ring(IVOR(), C, (0, 0, .01), .265, .045)

    def put(self, loc, t, k=1., look=(0, 0), wide=1., blink=9., brow=.6, talk=0., lid=.35, yawn=0., hands=None, sx=1., lean=0., cap=1., mood=-.4, gust=0.):
        E = self.E
        E.location, E.rotation_euler, E.scale = loc, (0, lean, 0), (max(1e-4, self.s * k),) * 3
        a, v = self.a, self.v
        for o, q, i in self.L:
            hh = 1.16 * q ** 1.1 * (1 + (.05 - .03 * lid) * math.sin((6 - 4 * lid) * t + i))
            w = 7 - 5 * lid
            r = .43 * q * sx * np.sin(PI * np.minimum(1, .17 + .83 * v)) ** .70 * (1 + .09 * np.sin(3 * a + .7 * w * t + i) * v)
            sw = (.10 * np.sin(.55 * w * t + 3 * v + .4 * i) + gust) * v ** 1.6
            tip = 1 + .26 * v ** 2.5 * np.sin(5 * a + 1.2 * w * t + i)
            A.put(o, np.stack([r * np.cos(a) + sw, .72 * r * np.sin(a) - .085 * i, .01 + hh * v * tip], -1).reshape(-1, 3))
        self.F.location = (.02 * math.sin(3 * t), -.52, .52 + .012 * math.sin(4 * t))
        self.ey.put(look, wide, blink, brow)
        for q, o in self.lid:                                       # heavy lids: they come down from above
            hz = lerp(.135, .0, lid)
            o.location, o.scale = (q * .167, -.014, hz + .055 * (1 - lid)), (.150 * (.85 + .22 * wide), .092, .115 * (.42 + .75 * lid))
        op = max(talk * .8, yawn * 1.35)
        self.mo.scale = (.055 + .05 * op + .02 * yawn, .028, .010 + .085 * op) if op > .06 else (1e-4,) * 3
        self.tg.scale = (.045, .024, .022) if op > .35 else (1e-4,) * 3
        self.tg.location.z = -.035 - .05 * op
        A.pts(self.smile, [(-.095, 0, mood * .055), (0, 0, -mood * .03), (.095, 0, mood * .055)] if op <= .06 else [(0, 0, -30 - .01 * i) for i in range(3)])
        for j, (q, tb, fl) in enumerate(self.h):
            if hands is None:
                p = Vector((q * (.50 * sx + .04 * math.sin(3 * t + j)), -.16, .20 + .03 * math.sin(4 * t + 2 * j)))
            else:
                p = Vector(hands[j])
            s_ = Vector((q * .36 * sx, -.14, .40))
            mid = (s_ + p) / 2 + Vector((q * .10, -.05, -.04))
            A.pts(tb, [s_, s_.lerp(mid, .6), mid.lerp(p, .5) + Vector((q * .03, 0, 0)), p])
            for i, o in enumerate(fl):
                b = (-.8 + .53 * i) if i < 3 else q * 1.5
                o.location = p + Vector((.060 * math.sin(b), -.01, .070 * math.cos(b)))
                o.scale = (.030, .026, .055 + .010 * math.sin(9 * t + 2 * i))
                o.rotation_euler = (0, b, 0)
        if self.C:
            e = ease(cap)
            top = 1.0 + .015 * math.sin(3 * t)
            self.C.location = (.0, -.10, lerp(3.4, top - .13, e)) if cap > 0 else (0, 0, -40)
            f = .06 * math.sin(2 * t)
            A.pts(self.ct, [(0, 0, 0), (.02, 0, .12), (.09 + f, 0, .23), (.22 + f, 0, .27), (.35 + f, -.01, .20), (.42 + 1.4 * f, -.02, .06)])
            self.cb.location = (.44 + 1.5 * f, -.02, .0)


def S3_cap():
    return K.pbr("f_ncp", (.060, .24, .19), .9, bump=.8, bscale=40, col2=(.62, .42, .10), cscale=5.)


# ---------------------------------------------------------------- the brigade
def _helm(par, k=1., m=None, sy=1.):
    """A fireman's helmet: a dome, a comb, a brim that is longer behind, a brass badge with a drop."""
    m = m or RED()
    E = K.empty("hlm", (0, 0, 0), par)
    E.scale = (k,) * 3
    V.lathe("hlm", [(.268, 0), (.262, .07), (.235, .16), (.165, .245), (.08, .280), (0, .288)], m, E, n=70, sy=sy)
    n, j = 70, 5
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, j))
    bk = .5 + .5 * np.sin(a)                                       # 1 behind
    r = .262 + (.075 + .13 * bk ** 2) * q
    K.mesh("hlm", np.stack([r * np.cos(a), sy * r * np.sin(a), .012 - (.03 + .07 * bk ** 2) * q ** 1.5], -1).reshape(-1, 3), OK.grid(n, j), m, E).modifiers.new("s", "SOLIDIFY").thickness = .016
    K.tube("hlc", [(0, -.262 * sy * math.cos(b), .03 + .285 * max(0, math.sin(b)) if b > 0 else .03) for b in np.linspace(.12, PI - .12, 14)], .026, MUST(), E, [.5] + [1.1] * 12 + [.5])
    ring(MUST(), E, (0, 0, .022), .268, .013).scale.y = sy
    ball(BRAS(), E, (0, -.262 * sy, .115), (.075, .020, .085), (-.25, 0, 0))
    ball(FM(1), E, (0, -.284 * sy, .105), (.026, .010, .030))
    return E


def burghi():
    """Burghi the fireman: red helmet, a broad belt, a small axe-shaped brass key on the belt."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    h = _helm(H_, 1.13)
    h.location, h.rotation_euler = (0, .02, .245), (-.06, .05, 0)
    V.lathe("blt", [(.272, .17), (.280, .20), (.280, .24), (.272, .27)], LEATHER(), B, n=60).scale = (.93, .93, 1)
    hb(BRAS(), B, (0, -.262, .22), (.050, .012, .036), bevel=.006)
    return b


def ziad(loc=(0, 0, 0), rot=0., helmet=True):
    """Ziad the captain: a mustard coat, dark petrol trousers, a tomato scarf, the red helmet."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.62, .37, .050), (.50, .28, .035)), ("z_o25", (.040, .105, .085), (.028, .075, .062)), ("v_scf", (.52, .070, .020), (.38, .045, .014))))
    if helmet:
        bpy.context.view_layer.update()
        E = K.empty("zsc", (0, 0, 0))
        h = _helm(E, .66, sy=1.12)
        h.location, h.rotation_euler = (0, .012, .262), (-.05, 0, 0)
        club.S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.480)))
    return z


def bucket(par=None, s=1., water=True):
    """THE bucket, .42 high: tin with a tomato band. Returns (empty, water)."""
    E = K.empty("fbk", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("fbk", [(0, 0), (.19, 0), (.275, .42), (.262, .42), (.18, .03), (0, .03)], STEEL(), E, n=50)
    V.lathe("fbk", [(.225, .14), (.232, .14), (.256, .28), (.249, .28)], RED(), E, n=50)
    ring(BRAS(), E, (0, 0, .42), .270, .012)
    K.tube("fbk", [(.27 * math.cos(a), 0, .40 + .24 * math.sin(a)) for a in np.linspace(0, PI, 12)], .012, STEEL(), E)
    w = None
    if water:
        w = V.lathe("fbw", [(.245, .34), (.12, .35), (0, .35)], K.pbr("f_wat", (.10, .33, .24), .06, alpha=.8, coat=1.), E, n=40)
    return E, w


class Splash:
    """Water thrown in one go: put(p, v, e, s): from p with speed v, e 0..1 of its flight."""

    def __init__(self, n=46, seed=1, m=None):
        r = random.Random(seed)
        m = m or K.pbr("f_wat", (.10, .33, .24), .06, alpha=.8, coat=1.)
        self.o = [(ball(m, None, (0, 0, -30), .03), r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1), r.uniform(.4, 1.3)) for _ in range(n)]

    def put(self, p, v, e, s=.075, g=2.4, wob=.22):
        for o, a, b, c, k in self.o:
            if not 0 < e < 1:
                o.location = (0, 0, -30)
                continue
            q = e * (.75 + .25 * k)
            o.location = Vector(p) + Vector(v) * q + Vector((a, b, c)) * wob * (.25 + q) + Vector((0, 0, -g * q * q))
            o.scale = (s * k * (1 - .5 * e), s * k * .8 * (1 - .5 * e), s * k * 1.2 * (1 - .5 * e))


class Engine:
    """The smallest fire engine in the world, 2.4 long, nose to +x, seen from its side (-y). put(loc, rot, t, spin = way driven, tilt, lad = (angle, length 0..1), lamp 0/1)."""

    def __init__(self, s=1., par=None, bkt=True):
        self.E = E = K.empty("eng", (0, 0, 0), par)
        self.s = s
        E.scale = (s,) * 3
        self.B = B = K.empty("enb", (0, 0, 0), E)
        rd, bk = RED(), K.pbr("f_blk", (.030, .028, .020), .6)
        hb(rd, B, (-.38, 0, .46), (.78, .40, .20), bevel=.06)                                  # the box behind
        hb(rd, B, (.70, 0, .42), (.42, .38, .16), bevel=.09)                                   # the nose
        hb(rd, B, (.44, 0, .72), (.30, .37, .28), bevel=.07)                                   # the cab
        hb(rd, B, (.44, 0, 1.04), (.35, .41, .045), bevel=.04)
        gl = K.pbr("f_gls", (.42, .52, .34), .08, coat=1.)
        for y in (-.376, .376):
            hb(gl, B, (.46, y, .82), (.20, .010, .13), bevel=.03)
        hb(gl, B, (.745, 0, .82), (.010, .27, .13), bevel=.03)
        for y in (-.408, .408):
            hb(MUST(), B, (-.38, y, .42), (.74, .010, .030), bevel=.004)
            hb(IVOR(), B, (-.70, y, .54), (.22, .010, .055), bevel=.004)
        hb(BRAS(), B, (1.13, 0, .34), (.030, .42, .050), bevel=.02)
        hb(BRAS(), B, (1.115, 0, .47), (.012, .20, .070), bevel=.01)
        for y in (-.27, .27):
            cyl(BRAS(), B, (1.10, y, .50), .080, .07, (0, PI / 2, 0), n=40)
            ball(glow("f_hla", (1, .80, .44), 1.7), B, (1.140, y, .50), (.018, .062, .062))
        self.lamp = glow("f_blu", (1, .46, .06), 2.2)
        cyl(bk, B, (.44, 0, 1.10), .085, .05, n=40)
        self.lm = V.lathe("lmp", [(.075, 0), (.070, .08), (.04, .12), (0, .125)], self.lamp, B, n=40)
        self.lm.location = (.44, 0, 1.12)
        self.bl = K.empty("ebl", (.92, -.20, .72), B)                                          # a bell on the nose
        V.lathe("ebl", [(.085, 0), (.072, .03), (.055, .10), (.02, .13), (0, .132)], BRAS(), self.bl, n=40)
        K.tube("ebl", [(.92, -.20, .56), (.92, -.10, .60), (.92, -.10, .86), (.92, -.20, .86)], .012, BRAS(), B)
        cyl(LEATHER(), B, (-.62, -.42, .56), .155, .05, (PI / 2, 0, 0), n=50)                  # the hose reel
        for r in (.05, .085, .12):
            ring(OLIV(), B, (-.62, -.452, .56), r, .017, (PI / 2, 0, 0))
        self.W = []
        for x in (-.72, .66):
            for y in (-.40, .40):
                w = K.empty("whl", (x, y, .20), E)
                cyl(bk, w, (0, 0, 0), .20, .12, (PI / 2, 0, 0), n=60, bevel=.03)
                cyl(BRAS(), w, (0, .0, 0), .11, .135, (PI / 2, 0, 0), n=50, bevel=.01)
                for i in range(5):
                    a = 2 * PI * i / 5
                    ball(rd, w, (.065 * math.cos(a), -.070 if y < 0 else .07, .065 * math.sin(a)), .015)
                self.W.append(w)
        for x in (-.72, .66):
            for y in (-.41, .41):
                n, j = 24, 4
                a, q = np.meshgrid(np.linspace(-.15, PI + .15, n), np.linspace(-1, 1, j))
                K.mesh("fnd", np.stack([x + .245 * np.cos(a), y + .075 * q, .20 + .245 * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, j), rd, B).modifiers.new("s", "SOLIDIFY").thickness = .02
        self.G = K.empty("eld", (-.95, 0, .74), B)                                            # the ladder in two parts
        self.g2 = K.empty("el2", (0, 0, .05), self.G)
        for g, w_ in ((self.G, .17), (self.g2, .125)):
            for q in (-1, 1):
                hb(O.WOOD(2), g, (.80, q * w_, .02), (.80, .018, .026), bevel=.006)
            for i in range(9):
                cyl(BRAS(), g, (.08 + .18 * i, 0, .02), .013, 2 * w_, (PI / 2, 0, 0), n=18)
        self.bk = None
        if bkt:
            self.bk, _ = bucket(B, .52, False)
            self.bk.location = (-1.22, 0, .30)

    def put(self, loc=(0, 0, 0), rot=0., t=0., spin=0., tilt=0., lad=(0., 0.), lamp=1, bounce=1., ring_=1.):
        self.E.location, self.E.rotation_euler = loc, (0, 0, rot)
        self.B.location.z = .012 * bounce * math.sin(23 * t)
        self.B.rotation_euler = (0, tilt + .008 * bounce * math.sin(17 * t), 0)
        for w in self.W:
            w.rotation_euler.y = spin / (.20 * self.s)
        self.bl.rotation_euler = (0, .5 * ring_ * math.sin(19 * t), 0)
        self.G.rotation_euler.y = -lad[0]
        self.g2.location.x = 1.35 * lad[1]
        on = lamp and (3 * t) % 1 < .5
        for nd in self.lamp.node_tree.nodes:
            if "Emission Strength" in nd.inputs:
                nd.inputs["Emission Strength"].default_value = 2.6 if on else .5
        if self.bk:
            self.bk.rotation_euler = (0, .25 * bounce * math.sin(9 * t), 0)


def station(y=7.6, pole=(1.2, 6.2), door=True, hole=True):
    """The fire station: green tiles to the shoulder, honey plaster above, a brass pole through a hole in the ceiling, hooks, a big folding door on the left with night behind."""
    pl = K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20, col2=(.38, .26, .105), cscale=2.)
    hb(pl, None, (0, y + .1, 2.4), (8, .08, 2.6), bevel=0)
    for i in range(30):
        for j in range(5):
            hb(TILE(), None, (-6 + .42 * i, y, .20 + .28 * j), (.198, .020, .128), bevel=.012)
    hb(MUST(), None, (0, y - .01, 1.54), (8, .04, .035), bevel=.01)
    n = 9
    for i in range(n):
        for j in range(5):
            c = (i + j) % 2
            hb(K.pbr("f_fl%d" % c, ((.42, .31, .15), (.17, .085, .040))[c], .45, coat=.35, bump=.2, bscale=14), None, (-4.8 + 1.2 * i, 2.6 + 1.2 * j, -.03), (.595, .595, .03), bevel=.008)
    if pole:
        cyl(BRAS(), None, (*pole, 2.4), .040, 4.8, n=40)
        cyl(LEATHER(), None, (*pole, .02), .22, .05, n=50)
        if hole:
            ring(O.WOOD(1), None, (*pole, 3.35), .52, .05)
    for i in range(4):
        x = -3.4 + .62 * i
        hb(BRAS(), None, (x, y - .06, 1.86), (.02, .05, .02), bevel=.006)
    for x in (-2.4, 2.6):
        V.lathe("lsh", [(.28, 0), (.20, .10), (.06, .17), (0, .18)], RED(), None, n=50).location = (x, 5.6, 2.85)
        ball(glow("f_blb", (1, .78, .42), 1.8), None, (x, 5.6, 2.87), .075)
        K.tube("lcd", [(x, 5.6, 3.0), (x, 5.6, 4.6)], .010, INK(), None)
        K.light("POINT", (x, 5.4, 2.7), 70, (1, .80, .48), .12)


def phone(par=None, loc=(0, 0, 0), s=1.):
    """A red telephone with a dial. Returns (body, receiver)."""
    E = K.empty("tel", loc, par)
    E.scale = (s,) * 3
    V.lathe("tel", [(.20, 0), (.19, .05), (.12, .13), (.10, .16), (0, .165)], RED(), E, n=4 * 14, sy=.8)
    cyl(IVOR(), E, (0, -.135, .085), .075, .02, (PI / 2 - .55, 0, 0), n=50)
    for i in range(9):
        a = .6 + i * .56
        ball(INK(), E, (.052 * math.cos(a), -.146 + .024 * math.sin(a) * .5, .087 + .044 * math.sin(a)), .010)
    R = K.empty("rcv", (0, 0, .20), E)
    K.tube("rcv", [(-.17, 0, .0), (-.09, 0, .035), (.09, 0, .035), (.17, 0, .0)], .028, RED(), R)
    for q in (-1, 1):
        ball(RED(), R, (q * .17, -.01, -.018), (.052, .052, .036))
    return E, R


# ---------------------------------------------------------------- people and animals of the desert
def suit(s=1.):
    """The man of silver: hood with an amber window, belts, air on the back."""
    import cola
    cola.KINDS.update(silv=dict(skin=(.52, .30, .17), cloth=(.62, .60, .48), pants=(.56, .54, .43), hair=(.050, .034, .020), w=.98, h=1.12))
    f = folk("silv", (0, 0, 0), 0, s)
    sm = SILV()
    V.lathe("sut", [(.300, .25), (.330, .27), (.334, .40), (.318, .60), (.28, .80), (.19, .93), (.14, .96)], sm, f.B, n=70).scale.y = .92
    for o in f.B.children:                                            # sleeves, legs and gloves of the same suit
        if o.type == "MESH" and o.name.split(".")[0] in ("ar", "f2"):
            o.data.materials.clear()
            o.data.materials.append(sm)
    for _, _, hd in f.A:
        for o in hd.children:
            o.data.materials.clear()
            o.data.materials.append(LEATHER())
    PR = [(.24, -.16), (.292, -.08), (.312, .0), (.320, .06), (.324, .14), (.326, .22), (.322, .30), (.312, .38), (.29, .44), (.20, .54), (.10, .575), (.001, .58)]
    n = 72
    a = np.linspace(-PI, PI, n + 1)
    HV = [(r_ * math.sin(a_), -r_ * math.cos(a_), z_) for r_, z_ in PR for a_ in a]
    HF = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(len(PR) - 1) for i in range(n) if not (3 <= j < 7 and abs(a[i] + PI / n) < .98)]
    K.mesh("hod", HV, HF, sm, f.H).modifiers.new("s", "SOLIDIFY").thickness = -.018
    f.vis = K.empty("vis", (0, 0, 0), f.H)
    n, j = 30, 12
    a, q = np.meshgrid(np.linspace(-1.04, 1.04, n), np.linspace(0, 1, j))
    b = .035 + .37 * q
    r = .336 + .012 * np.cos(a)
    K.mesh("vis", np.stack([r * np.sin(a), -r * np.cos(a), b], -1).reshape(-1, 3), OK.grid(n, j), K.pbr("f_vis", (.50, .25, .035), .05, coat=1., alpha=.20), f.vis)
    K.tube("vis", [(1.02 * r_ * math.sin(a_), -1.02 * r_ * math.cos(a_), z_) for a_, z_, r_ in [(-1.04 + 2.08 * i / 12, .405, .345) for i in range(13)] + [(1.04 - 2.08 * i / 12, .035, .345) for i in range(13)] + [(-1.04, .405, .345)]], .016, LEATHER(), f.vis)
    for z_ in (.36, .62):
        ring(MUST(), f.B, (0, 0, z_), .335 if z_ < .5 else .322, .020).scale.y = .92
    for q_ in (-1, 1):
        K.tube("sst", [(q_ * .15, -.300, .38), (q_ * .15, -.300, .62), (q_ * .13, -.20, .88), (q_ * .12, .02, .98), (q_ * .14, .24, .80)], .018, MUST(), f.B)
    cyl(OLIV(), f.B, (0, .37, .60), .12, .46, n=40, bevel=.04)
    return f


class Camel:
    """A camel from the side, nose to +x, 1.5 high at the hump. put(t, loc, rot, s, step = phase or None, neck -1..1, look, blink, chew 0..1, wide)."""

    def __init__(self, par=None, m=None, rug=True):
        self.E = E = K.empty("cml", (0, 0, 0), par)
        m = m or CAMS()
        self.B = B = K.empty("cmb", (0, 0, 0), E)
        K.tube("cml", [(-.52, 0, .92), (-.30, 0, .98), (.05, 0, .98), (.36, 0, .94), (.52, 0, .92)], .235, m, B, [.72, 1.05, 1.15, 1.02, .70])
        V.lathe("cml", [(.33, 0), (.29, .16), (.17, .32), (.05, .39), (0, .395)], m, B, n=50, sy=.62).location = (-.04, 0, 1.08)
        if rug:
            V.lathe("rug", [(.36, .0), (.315, .15), (.24, .24)], S0.TOM(), B, n=50, sy=.70).location = (-.04, 0, 1.06)
            V.lathe("rug", [(.37, .0), (.352, .05)], MUST(), B, n=50, sy=.72).location = (-.04, 0, 1.05)
        self.N = K.tube("cmn", [(0, 0, .1 * i) for i in range(5)], .125, m, B, [1.15, .95, .75, .70, .75])
        self.H = H = K.empty("cmh", (0, 0, 0), B)
        K.tube("cmh", [(-.12, 0, .02), (.02, 0, .04), (.17, 0, .0), (.28, 0, -.035)], .105, m, H, [.8, 1.1, .85, .62])
        self.J = K.empty("cmj", (.05, 0, -.055), H)
        K.tube("cmj", [(-.04, 0, -.01), (.10, 0, -.025), (.20, 0, -.015)], .055, m, self.J, [.8, 1, .7])
        for q in (-1, 1):
            ball(m, H, (-.10, q * .075, .115), (.028, .018, .060), (q * .4, -.4, 0))
            ball(INK(), H, (.325, q * .030, -.010), (.012, .010, .016))
        self.ey = Eyes(H, (.055, -.095, .105), .72, .070, lid=m)
        self.ey.E.rotation_euler = (0, 0, .35)
        self.L = []
        for x, q in ((-.36, 1), (.36, 1), (-.36, -1), (.36, -1)):
            self.L.append((x, q, K.tube("cml", [(0, 0, .1 * i) for i in range(4)], .080, m, E, [1.25, .85, .70, .62]), ball(m, E, (0, 0, 0), (.095, .085, .045))))
        self.T = K.tube("cmt", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .028, m, B, [1, .8, 1.3])

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., step=None, neck=0., look=(.2, 0), blink=9., chew=0., wide=.7, brow=-.2):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        b = 0 if step is None else .025 * math.sin(2 * step)
        self.B.location.z = b
        hz = 1.52 + .22 * neck
        hd = Vector((.92 - .08 * neck, 0, hz))
        A.pts(self.N, [(.44, 0, .92), (.66, 0, .82 + .06 * neck), (.80, 0, 1.0 + .10 * neck), (.84, 0, 1.24 + .16 * neck), hd + Vector((-.03, 0, -.02))])
        self.H.location, self.H.rotation_euler = hd, (0, -.10 * neck + .05 * math.sin(2 * t), 0)
        self.J.location = (.05, .028 * chew * math.sin(8 * t), -.055 - .018 * chew * (1 + math.cos(8 * t)))
        self.ey.put(look, wide, blink, brow)
        for i, (x, q, o, f) in enumerate(self.L):
            p = 0 if step is None else step + (0, PI, PI, 0)[i]
            dx = 0 if step is None else .26 * math.sin(p)
            up = 0 if step is None else .11 * max(0, math.cos(p))
            A.pts(o, [(x, q * .12, .92 + b), (x + .05 + .35 * dx, q * .13, .62 + b), (x - .02 + .75 * dx, q * .13, .32 + .7 * up), (x + dx, q * .13, .07 + up)])
            f.location = (x + dx + .02, q * .13, .045 + up)
        w = .10 * math.sin(3 * t)
        A.pts(self.T, [(-.64, 0, .98), (-.74, w * .4, .80), (-.72, w, .60)])


def yurt(loc=(0, 0, 0), s=1., n=0, lit=True):
    """A round felt house of the desert people, with a carpet band and a wooden door."""
    E = K.empty("yrt", loc)
    E.scale = (s,) * 3
    fe = K.pbr("f_flt%d" % (n % 2), ((.52, .42, .25), (.40, .29, .15))[n % 2], .95, bump=.7, bscale=14)
    V.lathe("yrt", [(.98, 0), (1.0, .05), (1.0, .78), (.96, .84), (.50, 1.28), (.16, 1.42), (.14, 1.46), (0, 1.46)], fe, E, n=80)
    V.lathe("yrt", [(1.015, .56), (1.02, .58), (1.02, .74), (1.015, .76)], S0.TOM(), E, n=80)
    for i in range(26):
        a = 2 * PI * i / 26
        hb(MUST(), E, (1.024 * math.cos(a), 1.024 * math.sin(a), .66), (.045, .045, .006), (PI / 2, PI / 4, a + PI / 2), bevel=0)
    hb(O.WOOD(1), E, (0, -1.0, .36), (.25, .04, .36), bevel=.02)
    hb(PETR(), E, (0, -1.045, .35), (.19, .012, .29), bevel=.01)
    if lit:
        hb(glow("f_yw", (1, .62, .20), 1.4), E, (0, -1.06, .52), (.075, .006, .075), bevel=0)
    return E


def rig(loc=(0, 0, 0), s=1., par=None):
    """A drilling tower: a lattice of brown steel, 3.2 high; returns (empty, the drill)."""
    E = K.empty("rig", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("f_rig", (.19, .105, .050), .6, metal=.3, bump=.4, bscale=20)
    P4 = [(q, w) for q in (-1, 1) for w in (-1, 1)]
    for q, w in P4:
        K.tube("rig", [(q * .62, w * .62, 0), (q * .10, w * .10, 3.0)], .034, m, E)
    for i in range(6):
        z0, z1 = i * .5, (i + 1) * .5
        r0, r1 = lerp(.62, .10, z0 / 3), lerp(.62, .10, z1 / 3)
        for w in (-1, 1):
            K.tube("rig", [(-r0, w * r0, z0), (r1, w * r1, z1)], .016, m, E)
            K.tube("rig", [(r0, w * r0, z0), (-r1, w * r1, z1)], .016, m, E)
            K.tube("rig", [(-r1, w * r1, z1), (r1, w * r1, z1)], .018, m, E)
    cyl(BRAS(), E, (0, 0, 3.05), .16, .06, (PI / 2, 0, 0), n=40)
    D = K.empty("dri", (0, 0, 0), E)
    cyl(STEEL(), D, (0, 0, 1.3), .040, 2.8, n=30)
    for i in range(7):
        ring(BRAS(), D, (0, 0, .1 + .11 * i), .055, .016, (.35, 0, 0))
    return E, D


class Micro:
    """Tiny sea creatures drawn big: kind 0 a sun with rays, 1 a boat of glass, 2 a coiled shell, 3 a bean with a tail. put(loc, rot, s, look, blink, wide)."""

    def __init__(self, kind=0, c=0, par=None, face=True):
        self.E = E = K.empty("mic", (0, 0, 0), par)
        m = K.pbr("f_mi%d" % (c % 5), ((.62, .42, .065), (.080, .30, .17), (.60, .19, .045), (.30, .34, .075), (.060, .22, .20))[c % 5], .35, coat=.7, bump=.4, bscale=14, sss=.2)
        self.k = kind % 4
        if self.k == 0:
            ball(m, E, (0, 0, 0), (.20, .12, .20))
            for i in range(14):
                a = 2 * PI * i / 14
                K.tube("mic", [(.17 * math.cos(a), .02, .17 * math.sin(a)), (.33 * math.cos(a), .03, .33 * math.sin(a))], .013, IVOR(), E, [1.2, .3])
        elif self.k == 1:
            ball(m, E, (0, 0, 0), (.36, .11, .125))
            for i in range(9):
                x = -.28 + .07 * i
                h = .125 * math.sqrt(max(.02, 1 - (x / .36) ** 2))
                K.tube("mic", [(x, -.05, -h), (x, -.118 * h / .125, 0), (x, -.05, h)], .006, IVOR(), E)
        elif self.k == 2:
            for i in range(9):
                a = .75 * i
                r = .04 + .021 * i
                ball(m, E, (r * math.cos(a), .02 * (i % 2), r * math.sin(a)), (.040 + .013 * i,) * 3)
        else:
            K.tube("mic", [(-.10, 0, .0), (.06, 0, .05), (.20, 0, 0)], .125, m, E, [.9, 1.15, .8])
            K.tube("mic", [(-.19, 0, 0), (-.34, 0, .08), (-.46, 0, -.03), (-.60, 0, .05)], .017, m, E, [1.2, 1, .8, .3])
        self.ey = Eyes(E, ((0, -.125, .04), (.16, -.13, .04), (.06, -.17, .08), (.10, -.14, .07))[self.k], .62, .080) if face else None

    def put(self, loc, rot=(0, 0, 0), s=1., look=(0, 0), blink=9., wide=1., brow=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (max(1e-4, s),) * 3
        if self.ey:
            self.ey.put(look, wide, blink, brow)


class Germ:
    """One who lives at the bottom: a sausage with a cook's calm, short legs, sun glasses. put(t, loc, rot, s, look, blink, hop, arm 0..1)."""

    def __init__(self, c=0, glasses=False, par=None):
        self.E = E = K.empty("grm", (0, 0, 0), par)
        m = K.pbr("f_gr%d" % (c % 4), ((.52, .36, .050), (.13, .31, .085), (.56, .20, .035), (.050, .24, .19))[c % 4], .3, coat=.8, sss=.25, bump=.25, bscale=20)
        self.B = B = K.empty("grb", (0, 0, .15), E)
        K.tube("grm", [(-.24, 0, .10), (-.10, 0, .13), (.10, 0, .13), (.24, 0, .10)], .165, m, B, [.85, 1.05, 1.05, .85])
        for i in range(3):
            ball(K.pbr("f_grs", (.70, .55, .18), .5), B, (-.20 + .16 * i, -.02, .285 - .01 * (i % 2)), (.030, .030, .012))
        self.ey = Eyes(B, (0, -.165, .17), .85, .085)
        if glasses:
            for q in (-1, 1):
                ball(K.pbr("f_sgl", (.035, .030, .015), .06, coat=1.), B, (q * .082, -.225, .165), (.070, .016, .058))
            K.tube("gsg", [(-.15, -.21, .19), (0, -.24, .19), (.15, -.21, .19)], .010, BRAS(), B)
        K.tube("grs", [(-.05, -.185, .055), (0, -.192, .038), (.05, -.185, .055)], .008, INK(), B)
        self.l = [(i, q, K.tube("grl", [(0, 0, 0), (0, 0, -.05), (0, 0, -.1)], .026, m, E)) for i, q in ((-.17, -.06), (-.06, .05), (.07, -.06), (.18, .05))]
        self.a = [(q, K.tube("gra", [(0, 0, 0), (0, 0, .05), (0, 0, .1)], .022, m, E, [1, .9, 1.3])) for q in (-1, 1)]

    def put(self, t, loc, rot=0., s=1., look=(0, 0), blink=9., hop=0., arm=0., wide=1., brow=.0):
        self.E.location, self.E.rotation_euler, self.E.scale = (loc[0], loc[1], loc[2] + hop), (0, 0, rot), (max(1e-4, s),) * 3
        w = .012 * math.sin(6 * t)
        self.B.location.z = .15 + w
        self.ey.put(look, wide, blink, brow)
        for i, (x, y, o) in enumerate(self.l):
            A.pts(o, [(x, y, .17 + w), (x + .015, y - .02, .08), (x + .03 * math.sin(5 * t + 2 * i) * min(1, 9 * hop), y - .03, .02)])
        for q, o in self.a:
            up = arm + .25 * arm * math.sin(9 * t + q)
            A.pts(o, [(q * .27, -.06, .25 + w), (q * .37, -.10, .25 + .06 * up), (q * (.42 - .04 * up), -.12, .15 + .32 * up)])


class Mountain:
    """An old mountain that sleeps with a fire in its belly: a face of stone, brows of dry grass. put(t, look, lid 0..1, talk); mouth of smoke at .top."""

    def __init__(self, c=(0, 11.), w=5., h=3.3, m=None):
        n, k = 130, 60
        X, Y = np.meshgrid(np.linspace(-w * 1.5, w * 1.5, n), np.linspace(-4.2, 5, k))
        q = np.exp(-(X / (w * .62)) ** 2 - (Y / 2.6) ** 2)
        Z_ = h * (np.clip(q - .075, 0, 1) / .925) ** .8 - .12 * np.clip(.09 - q, 0, 1) / .09 + .10 * np.sin(3.1 * X + 1.7 * Y) * q + .05 * np.sin(7 * X - 4 * Y) * q - .10
        self.o = K.mesh("mnt", np.stack([X + c[0], Y + c[1], Z_], -1).reshape(-1, 3), OK.grid(n, k), m or K.pbr("f_mnt", (.21, .16, .060), .95, bump=1.1, bscale=3.4, col2=(.30, .19, .070), cscale=.9), None)
        self.h, self.c = h, c
        self.F = F = K.empty("mnf", (c[0], c[1] - 2.35, .56 * h), None)
        F.rotation_euler = (-.55, 0, 0)
        st = K.pbr("f_mst", (.27, .19, .080), .95, bump=1., bscale=6)
        self.ey = Eyes(F, (0, -.30, .30), 3.0, .125, brow=K.pbr("f_hay", (.52, .36, .10), .95, bump=1.2, bscale=20))
        self.ld = [(d, ball(st, F, (0, 0, 0), .2)) for d in (-1, 1)]
        ball(st, F, (0, -.36, -.22), (.27, .25, .34))
        self.mo = ball(K.pbr("f_mou", (.10, .035, .010), .9), F, (0, -.28, -.78), (.42, .10, .08))
        self.gl = ball(FM(1), F, (0, -.33, -.80), (.30, .06, .03))
        self.top = (c[0], c[1], h - .1)

    def put(self, t, look=(0, 0), lid=.6, talk=0., wide=1.):
        self.ey.put(look, wide, 9, -.3)
        for d, o in self.ld:
            o.location = (d * .375, -.33, .30 + lerp(.36, .02, lid))
            o.scale = (.33, .20, lerp(.16, .30, lid))
        o = .05 + .20 * talk + .05 * (1 + math.sin(1.6 * t)) * lid
        self.mo.scale = (.40 - .10 * talk, .10, o)
        self.gl.scale = (.27, .06, .45 * o)
        self.gl.location.z = -.80 - .3 * o


class Gas:
    """The invisible one, drawn so that we see him: a cloud of soft green balls with eyes, about 1 wide. put(t, loc, s, look, wide, blink, brow, talk, sq = squash, hands)."""

    def __init__(self, seed=1, dark=False, par=None):
        self.E = E = K.empty("gsb", (0, 0, 0), par)
        m = K.pbr("f_smd", (.20, .155, .095), 1., bump=.6, bscale=3, sss=.1) if dark else K.pbr("f_gas", (.24, .40, .070), .5, sss=.4, coat=.4, emit=(.30, .5, .06), es=.10)
        r = random.Random(seed)
        self.b = [(ball(m, E, (0, 0, 0), .3), x, y, z_, s, r.uniform(0, 6)) for x, y, z_, s in ((0, 0, .34, .33), (-.30, .04, .28, .23), (.30, .05, .27, .24), (-.15, .06, .56, .22), (.17, .05, .54, .21), (0, .10, .70, .16), (-.42, .08, .16, .14), (.43, .08, .15, .14))]
        self.F = K.empty("gsf", (0, -.31, .42), E)
        self.ey = Eyes(self.F, (0, 0, 0), .95, .095, brow=K.pbr("f_gbw", (.07, .10, .02), .8))
        self.mo = ball(INK(), self.F, (0, -.02, -.16), (.06, .02, .015))
        self.h = [(q, K.tube("gsa", [(0, 0, .1 * i) for i in range(4)], .045, m, E, [1.2, 1, .9, 1.5])) for q in (-1, 1)]

    def put(self, t, loc, s=1., look=(0, 0), wide=1., blink=9., brow=.3, talk=0., sq=1., hands=None, lean=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, lean, 0), (max(1e-4, s) * sq ** -.5, max(1e-4, s) * sq ** -.5, max(1e-4, s) * sq)
        for o, x, y, z_, r, f in self.b:
            o.location = (x + .025 * math.sin(2.1 * t + f), y, z_ + .025 * math.sin(1.7 * t + 2 * f))
            o.scale = (r * (1 + .05 * math.sin(2.6 * t + f)),) * 3
        self.ey.put(look, wide, blink, brow)
        self.mo.scale = (.065 - .015 * talk, .02, .014 + .05 * talk)
        for q, o in self.h:
            p = hands[0 if q > 0 else 1] if hands else (q * .56, -.12, .20 + .02 * math.sin(2 * t + q))
            a, b = Vector((q * .36, -.05, .34)), Vector(p)
            A.pts(o, [a, a.lerp(b, .35) + Vector((q * .04, 0, .03)), a.lerp(b, .7) + Vector((q * .04, 0, .02)), b])


def well(loc=(0, 0, 0), s=1., par=None):
    """A gas well head: pipes, a big wheel, a pressure clock. Returns (empty, wheel, needle)."""
    E = K.empty("wel", loc, par)
    E.scale = (s,) * 3
    m = PETR()
    cyl(LEATHER(), E, (0, 0, .05), .36, .10, n=60)
    cyl(m, E, (0, 0, .50), .11, .90, n=50)
    for z_ in (.22, .60, .92):
        cyl(BRAS(), E, (0, 0, z_), .17, .06, n=8, bevel=.01)
    K.tube("wel", [(0, 0, .70), (.32, 0, .70), (.44, 0, .60), (.44, 0, .0), (.46, 0, -.2)], .070, m, E)
    W_ = K.empty("whe", (0, -.22, .42), E)
    ring(RED(), W_, (0, 0, 0), .19, .024, (PI / 2, 0, 0))
    for i in range(3):
        a = PI * i / 3
        K.tube("whe", [(-.18 * math.cos(a), 0, -.18 * math.sin(a)), (.18 * math.cos(a), 0, .18 * math.sin(a))], .014, RED(), W_)
    cyl(BRAS(), E, (0, -.15, .42), .03, .14, (PI / 2, 0, 0), n=20)
    cyl(BRAS(), E, (0, -.02, 1.10), .16, .07, (PI / 2, 0, 0), n=60)
    cyl(IVOR(), E, (0, -.060, 1.10), .135, .01, (PI / 2, 0, 0), n=60)
    N_ = K.empty("ndl", (0, -.072, 1.10), E)
    hb(INK(), N_, (0, 0, .055), (.010, .003, .055), bevel=0)
    return E, W_, N_

