"""The kit of film 50 «اشتريت جزيرة... فلم أجدها!»: Sandy Island, that stood on maps for 136 years and is not there; Burghi has bought it.

Look: a world of maps: parchment skies, a petrol-green sea with cream contour lines, tomato ink, brass; paper islands, a folding chair, stones that float.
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
    from milpa import glow
    from milky import BRAS, IVOR, OLIV, STEEL
    from post import INK, LEATHER, hb
    from rogue import ball, cyl, ring
    from strata import _dye
    from taxi import MUST, PETR
    A.SKY.update({
        "map50": ((.128, .112, .070), [(0, (.15, .12, .06)), (.27, (1.0, .84, .50)), (.5, (.66, .64, .40)), (1, (.20, .36, .28))], (-4, -4, 7), 2.9, (1, .88, .62)),
        "sea50": ((.112, .116, .078), [(0, (.10, .13, .08)), (.27, (.86, .86, .52)), (.5, (.40, .60, .42)), (1, (.075, .30, .25))], (4, -4, 7), 2.9, (1, .90, .66)),
        "eve50": ((.072, .060, .038), [(0, (.11, .065, .025)), (.27, (.74, .34, .085)), (.5, (.24, .20, .095)), (1, (.020, .065, .058))], (5, -4, 5), 2.3, (1, .78, .46)),
        "deep50": ((.030, .058, .048), [(0, (.008, .028, .022)), (.4, (.020, .105, .080)), (1, (.075, .27, .20))], (1, -3, 8), 1.7, (.86, 1, .74)),
        "room50": ((.112, .086, .046), [(0, (.050, .036, .016)), (.4, (.38, .26, .11)), (1, (.10, .078, .038))], (-3, -4, 7), 1.9, (1, .85, .57)),
        "nite50": ((.030, .038, .034), [(0, (.020, .026, .018)), (.4, (.045, .070, .052)), (1, (.008, .020, .020))], (-3, -4, 7), 1.5, (1, .86, .60)),
        "ice50": ((.060, .072, .052), [(0, (.10, .16, .10)), (.27, (.66, .46, .15)), (.42, (.20, .32, .19)), (1, (.018, .105, .090))], (-5, -4, 5), 2.5, (1, .80, .50))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- stuff
def PAP():
    return K.pbr("a_pap", (.70, .57, .34), .9, bump=.25, bscale=30, col2=(.62, .48, .26), cscale=1.6)


def CHRT():
    """The sea as printed on a chart."""
    return K.pbr("a_cht", (.060, .20, .165), .85, bump=.2, bscale=30, col2=(.075, .24, .19), cscale=1.2)


def SND():
    """Sand of an island that only exists on paper."""
    return K.pbr("a_snd", (.62, .42, .16), .92, bump=.6, bscale=22, col2=(.52, .33, .11), cscale=3.)


def WAT():
    return K.pbr("a_wat", (.032, .18, .145), .20, bump=.4, bscale=9, coat=.4)


def PUM(n=0):
    """Pumice: straw, sand, warm grey-olive."""
    c = ((.56, .45, .27), (.48, .36, .19), (.42, .38, .26))[n % 3]
    return K.pbr("a_pum%d" % (n % 3), c, .95, bump=2.4, bscale=24, col2=tuple(.55 * q for q in c), cscale=16.)


# ---------------------------------------------------------------- the sea
class Sea:
    """Water with a height function. put(t); h(x, y, t) gives the height of the surface at a place."""

    def __init__(self, amp=1., y=(2.0, 16.), x=(-10, 10), n=(100, 66), m=None):
        self.a = amp
        self.x, self.y = np.meshgrid(np.linspace(*x, n[0]), np.linspace(*y, n[1]))
        self.o = K.mesh("sea", np.stack([self.x, self.y, 0 * self.x], -1).reshape(-1, 3), OK.grid(*n), m or WAT(), None)

    def h(self, x, y, t):
        return self.a * (.075 * np.sin(1.3 * x + 1.6 * t) + .055 * np.sin(1.7 * y - 1.3 * t + .6 * x) + .022 * np.sin(3.7 * x + 2.2 * y + 2.6 * t))

    def put(self, t):
        A.put(self.o, np.stack([self.x, self.y, self.h(self.x, self.y, t)], -1).reshape(-1, 3))


def swell(S, t, x, y, k=1.):
    """(z, rx, ry) of a thing that rides at (x, y) on Sea S."""
    e = .25
    return float(S.h(x, y, t)), k * float(S.h(x, y + e, t) - S.h(x, y - e, t)) / (2 * e), -k * float(S.h(x + e, y, t) - S.h(x - e, y, t)) / (2 * e)


# ---------------------------------------------------------------- the island on paper
def coast(seed=0, n=48, r=.46):
    """The outline of an island: (angles, radii). Seed 0 is Sandy Island: long and thin when it is stretched by the caller."""
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    p = np.random.default_rng(500 + seed).uniform(0, 6, 3)
    return a, r * (1 + .13 * np.sin(3 * a + p[0]) + .08 * np.sin(5 * a + p[1]) + .04 * np.sin(9 * a + p[2]))


class Land:
    """An island of paper that lies flat (z up) on a map: a sand blob with tomato ink outline and cream depth lines. par = the map; put(grow) opens it like a stain."""

    def __init__(self, par=None, loc=(0, 0, 0), sx=1., sy=.45, seed=0, m=None, lines=3):
        self.E = E = K.empty("lnd", loc, par)
        a, r = coast(seed)
        n = len(a)
        K.mesh("lnd", np.stack([sx * r * np.cos(a), sy * r * np.sin(a), 0 * a + .006], -1), [tuple(range(n))], m or SND(), E, smooth=False)
        c = list(range(n)) + [0]
        K.tube("lnd", [(sx * r[i] * math.cos(a[i]), sy * r[i] * math.sin(a[i]), .008) for i in c], .011, S0.TOM(), E)
        for k in range(lines):
            q = 1.20 + .20 * k
            K.tube("lnd", [((sx * r[i] + .1 * k + .08) * math.cos(a[i]), (sy * r[i] + .1 * k + .08) * math.sin(a[i]), .006) for i in c], .004, IVOR(), E)
            assert q

    def put(self, g=1.):
        self.E.scale = (max(.001, g),) * 3


def palm(par=None, loc=(0, 0, 0), s=1., lean=.16, seed=1):
    """A paper palm, 1 high."""
    E = K.empty("plm", loc, par)
    E.scale = (s,) * 3
    K.tube("plm", [(lean * (i / 7) ** 2, 0, .92 * i / 7) for i in range(8)], .036, O.WOOD(1), E, [1.3, 1.1, 1, .95, .9, .85, .8, .8])
    r = random.Random(seed)
    n, m = 9, 5
    for k in range(8):
        w = 2 * PI * k / 8 + r.uniform(-.2, .2)
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m))
        d, h = .52 * a, .92 + .16 * np.sin(PI * .75 * a) - .30 * a ** 2
        q = .085 * f * np.sin(PI * np.clip(a * .94 + .06, 0, 1))
        K.mesh("plm", np.stack([lean + d * np.cos(w) - q * np.sin(w), d * np.sin(w) + q * np.cos(w), h - .05 * np.abs(f)], -1).reshape(-1, 3), OK.grid(n, m), OLIV(), E).modifiers.new("s", "SOLIDIFY").thickness = .006
    for k in range(3):
        ball(O.WOOD(1), E, (lean + .05 * math.cos(2.1 * k), .05 * math.sin(2.1 * k), .87), .038)
    return E


def isle(par=None, loc=(0, 0, 0), s=1., palms=1, hotel=False, sign=False):
    """The island as everybody dreams it: a sand hill 2 wide with palms (and a small hotel)."""
    E = K.empty("isl", loc, par)
    E.scale = (s,) * 3
    a, r = coast(2, 60)
    f = np.linspace(0, 1, 14)
    R_ = np.outer(1 - f ** 1.5, r) * 2.2
    K.mesh("isl", np.stack([R_ * np.cos(a), .62 * R_ * np.sin(a), np.repeat(.30 * np.sin(PI / 2 * f)[:, None], len(a), 1) - .05], -1).reshape(-1, 3), [(j * 60 + i, j * 60 + (i + 1) % 60, (j + 1) * 60 + (i + 1) % 60, (j + 1) * 60 + i) for j in range(13) for i in range(60)], SND(), E)
    for k in range(palms):
        palm(E, ((-.30, .42, .05)[k % 3], (.05, .12, -.1)[k % 3], (.20, .16, .24)[k % 3]), (1., .8, .65)[k % 3], (.16, -.2, .1)[k % 3], k + 1)
    if hotel:
        for j in range(4):
            hb(IVOR(), E, (.18, .10, .32 + .19 * j), (.30 - .02 * j, .16, .092), bevel=.01)
            hb(S0.TOM(), E, (.18, .10, .415 + .19 * j), (.32 - .02 * j, .18, .012), bevel=.004)
            for i in range(4):
                hb(glow("a_win", (1, .72, .34), .9), E, (.0 + .12 * i, -.062, .32 + .19 * j), (.036, .006, .050), bevel=0)
    if sign:
        cyl(O.WOOD(1), E, (-.55, -.25, .30), .018, .5)
        hb(IVOR(), E, (-.55, -.27, .52), (.20, .015, .10), bevel=.01)
    return E


class Chart:
    """A sea map, w x h, that hangs or lies: its own plane is x (right) and z (up), front to -y. kinds: 0 with the island, 1 without. put(loc, rot, s, roll 0..1): roll closes it to a rod from below."""

    def __init__(self, w=1.8, h=1.2, kind=0, seed=1, par=None, fold=True):
        self.E = E = K.empty("cht", (0, 0, 0), par)
        self.w, self.h_ = w, h
        self.B = B = K.empty("cht", (0, 0, 0), E)
        hb(PAP(), B, (0, .01, 0), (w / 2, .008, h / 2), bevel=0)
        hb(CHRT(), B, (0, .0, 0), (w / 2 - .06, .006, h / 2 - .06), bevel=0)
        r = random.Random(seed)
        for i in range(1, 6):
            hb(PETR(), B, (-w / 2 + w * i / 6, -.007, 0), (.003, .001, h / 2 - .06), bevel=0)
        for i in range(1, 4):
            hb(PETR(), B, (0, -.007, -h / 2 + h * i / 4), (w / 2 - .06, .001, .003), bevel=0)
        F = K.empty("cht", (0, -.004, 0), B)
        F.rotation_euler = (PI / 2, 0, 0)
        self.F = F                                                  # lay flat things on the map: x right, y up, z towards us
        a, rr = coast(seed + 3)
        for q, sx, sy in ((-1, .9, 1.4), (1, .7, 1.)):
            L_ = K.empty("cht", (q * (w / 2 - .06), r.uniform(-.2, .2) * h, 0), F)
            x = np.clip(sx * rr * np.cos(a) * w * .28, None if q < 0 else -9, 0 if q > 0 else None) if q > 0 else np.clip(sx * rr * np.cos(a) * w * .28, 0, None)
            y = np.clip(sy * rr * np.sin(a) * h * .5, -h * .22, h * .22)
            K.mesh("cht", np.stack([x, y, 0 * a + .006], -1), [tuple(range(len(a)))], OLIV(), L_, smooth=False)
        for i in range(int(16 * w * h)):
            x, z = r.uniform(-w / 2 + .15, w / 2 - .15), r.uniform(-h / 2 + .12, h / 2 - .12)
            K.tube("cht", [(x - .035, -.008, z), (x - .017, -.008, z + .012), (x, -.008, z), (x + .017, -.008, z + .012), (x + .035, -.008, z)], .0035, IVOR(), B)
        self.rose = rose(F, (-w * .30, -h * .28, .004), .16 * h)
        self.L = Land(F, (.12 * w, .08 * h, .002), .55 * h, .22 * h, 0) if kind == 0 else None
        if fold:
            for q in (-1, 1):
                hb(PAP(), B, (q * w / 6, -.0065, 0), (.0025, .001, h / 2), bevel=0)
        self.R = cyl(O.WOOD(1), E, (0, 0, h / 2), .030, w + .16, (0, PI / 2, 0))
        self.R2 = cyl(PAP(), E, (0, 0, -h / 2), .035, w, (0, PI / 2, 0))

    def put(self, loc, rot=(0, 0, 0), s=1., roll=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (s,) * 3
        k = max(.02, 1 - roll)
        self.B.scale, self.B.location = (1, 1, k), (0, 0, self.h_ / 2 * (1 - k))
        self.R2.location = (0, 0, self.h_ / 2 - self.h_ * k)
        self.R2.scale = (1 + 1.4 * roll, 1 + 1.4 * roll, 1)


def rose(par=None, loc=(0, 0, 0), r=.2):
    """A compass rose, flat (z up)."""
    E = K.empty("ros", loc, par)
    for k in range(8):
        a, L_ = PI * k / 4, r * (1 if k % 2 == 0 else .62)
        K.mesh("ros", np.array([(L_ * math.cos(a), L_ * math.sin(a), 0), (.2 * r * math.cos(a + .4), .2 * r * math.sin(a + .4), .004), (0, 0, .004), (.2 * r * math.cos(a - .4), .2 * r * math.sin(a - .4), .004)]), [(0, 1, 2), (0, 2, 3)], S0.TOM() if k == 2 else MUST(), E, smooth=False)
    ring(MUST(), E, (0, 0, 0), .72 * r, .02 * r)
    return E


# ---------------------------------------------------------------- the things of a buyer
class Chair:
    """The folding chair in tomato and cream. put(loc, rot, s, shut 0..1, tilt): shut folds it flat."""

    def __init__(self):
        self.E = E = K.empty("chr", (0, 0, 0))
        self.G = [K.empty("chr", (0, 0, .24), E) for _ in range(2)]
        for q in (-1, 1):
            hb(O.WOOD(0), self.G[0], (0, q * .24, 0), (.42, .016, .018), bevel=.004)
            hb(O.WOOD(0), self.G[1], (0, q * .20, 0), (.36, .016, .018), bevel=.004)
        for G_, L_ in zip(self.G, (.42, .36)):
            for x in (-L_, L_):
                cyl(O.WOOD(0), G_, (x, 0, 0), .014, .48, (PI / 2, 0, 0))
        self.C = [K.mesh("chr", np.zeros((30, 3)), OK.grid(10, 3), (S0.TOM(), IVOR(), S0.TOM(), IVOR(), S0.TOM())[k], E) for k in range(5)]
        for c in self.C:
            c.modifiers.new("s", "SOLIDIFY").thickness = .006

    def put(self, loc=(0, 0, 0), rot=0., s=1., shut=0., tilt=(0, 0)):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (tilt[0], tilt[1], rot), (s,) * 3
        k = 1 - shut
        a0, a1 = .06 + .62 * k, -.06 - .52 * k
        self.G[0].rotation_euler, self.G[1].rotation_euler = (0, a0, 0), (0, a1, 0)
        p = (-.42 * math.cos(a0), .24 + .42 * math.sin(a0))                       # head end
        q = (.36 * math.cos(a1), .24 - .36 * math.sin(a1))                         # foot end
        a, f = np.meshgrid(np.linspace(0, 1, 10), np.linspace(-1, 1, 3))
        for j, c in enumerate(self.C):
            y = -.19 + .076 * (j + .5) + .038 * f
            A.put(c, np.stack([p[0] + (q[0] - p[0]) * a, y, p[1] + (q[1] - p[1]) * a - (.04 + .15 * k) * np.sin(PI * a)], -1).reshape(-1, 3))


def deed(par=None, loc=(0, 0, 0), s=1., rot=(0, 0, 0), lines=7):
    """The deed of sale, .5 x .7, front to -y: lines, a drawn island, a large tomato seal."""
    E = K.empty("ded", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    hb(IVOR(), E, (0, 0, 0), (.25, .005, .35), bevel=.004)
    F = K.empty("ded", (0, -.007, .17), E)
    F.rotation_euler = (PI / 2, 0, 0)
    Land(F, (0, 0, 0), .34, .16, 0, lines=1)
    for i in range(lines):
        hb(INK(), E, (.01 * (i % 3), -.007, .02 - .036 * i), (.19 - .03 * ((i * 7) % 3), .001, .005), bevel=0)
    cyl(S0.TOM(), E, (.13, -.012, -.26), .055, .014, (PI / 2, 0, 0))
    ring(S0.TOM(), E, (.13, -.018, -.26), .040, .006, (PI / 2, 0, 0))
    return E


def owner(hat=True, bow=True):
    """Burghi as the owner of an island: a straw hat with a tomato band, a petrol bow."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        m = K.pbr("a_stw", (.62, .42, .16), .9, bump=2., bscale=26)
        E = K.empty("sth", (.02, .02, .42), H_)
        E.rotation_euler = (-.06, .10, 0)
        V.lathe("sth", [(.40, -.01), (.40, .01), (.225, .025), (.205, .17), (.18, .19), (0, .195)], m, E, n=70)
        V.lathe("sth", [(.228, .02), (.235, .03), (.222, .085), (.21, .085)], S0.TOM(), E, n=70)
    if bow:
        for q in (-1, 1):
            K.prim("cone", "bow", PETR(), B, loc=(q * .055, -.17, .455), rot=(0, -q * PI / 2, 0), radius1=.055, radius2=.012, depth=.10, vertices=24)
        ball(MUST(), B, (0, -.175, .455), .022)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad at sea: a mustard oilskin, olive trousers, a cream scarf."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.54, .33, .050), (.42, .25, .037)), ("z_o25", (.085, .092, .045), (.060, .066, .032)), ("v_scf", (.56, .46, .28), (.46, .36, .20))))
    return z


# ---------------------------------------------------------------- ships
class Hull:
    """A ship, bow to +x, deck at z = .40 s. kind "res": the research ship of 2012 (tomato hull, cream house, a crane); "old": the whaler Velocity (wood, three masts, sails). About 3 long. .E root; .D an empty on deck."""

    def __init__(self, kind="res", par=None):
        self.E = E = K.empty("shp", (0, 0, 0), par)
        self.D = K.empty("shp", (0, 0, .40), E)
        n, m = 26, 13
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m))
        w = .40 * np.clip(np.sin(PI * np.clip(a * .74 + .20, 0, 1)), 0, 1) ** .6
        z = .46 + .20 * np.clip(2 * a - 1, 0, 1) ** 2 + .06 * np.clip(1 - 2 * a, 0, 1) ** 2 - .72 * (1 - np.abs(f) ** 2.6)
        old = kind == "old"
        K.mesh("hul", np.stack([3.0 * a - 1.5 + .16 * np.abs(f) * a ** 4, w * f, z], -1).reshape(-1, 3), OK.grid(n, m), O.WOOD(1) if old else S0.TOM(), E).modifiers.new("s", "SOLIDIFY").thickness = .02
        hb(O.WOOD(0), E, (-.05, 0, .385), (1.30, .33, .015), bevel=0)
        for q in (-1, 1):
            K.tube("rai", [(3.0 * k - 1.5 + .16 * k ** 4, q * .40 * max(0, math.sin(PI * min(1, k * .74 + .20))) ** .6, .47 + .20 * max(0, 2 * k - 1) ** 2 + .06 * max(0, 1 - 2 * k) ** 2) for k in np.linspace(0, 1, 20)], .018, BRAS() if old else IVOR(), E)
        self.sail, self.spin = [], None
        if old:
            K.tube("bsp", [(1.35, 0, .62), (2.05, 0, .92)], .026, O.WOOD(1), E, [1, .6])
            for j, x in enumerate((-.85, .0, .78)):
                H = (1.7, 2.1, 1.8)[j]
                cyl(O.WOOD(1), E, (x, 0, .4 + H / 2), .030, H)
                for q in range(3):
                    zc, ww, hh = .4 + H * (.26, .55, .80)[q], (.52, .44, .32)[q], H * (.13, .115, .085)[q]
                    a, f = np.meshgrid(np.linspace(-1, 1, 12), np.linspace(-1, 1, 9))
                    K.mesh("sai", np.stack([x + .03 + .20 * np.cos(1.35 * a) * np.cos(1.2 * f), ww * a * (1 - .08 * f), zc + hh * f], -1).reshape(-1, 3), OK.grid(12, 9), K.pbr("a_sai", (.72, .58, .34), .9, bump=.4, bscale=24), E)
                    cyl(O.WOOD(1), E, (x, 0, zc + hh), .014, 2.1 * ww, (PI / 2, 0, 0))
            hb(O.WOOD(0), E, (-1.12, 0, .52), (.24, .26, .13), bevel=.02)
        else:
            hb(IVOR(), E, (.30, 0, .64), (.46, .27, .24), bevel=.04)
            hb(IVOR(), E, (.38, 0, 1.02), (.30, .24, .15), bevel=.03)
            for i in range(4):
                hb(K.pbr("a_gls", (.09, .17, .13), .08, coat=1.), E, (.17 + .14 * i, -.245, 1.05), (.055, .006, .060), bevel=.01)
                cyl(PETR(), E, (-.02 + .20 * i, -.275, .66), .050, .012, (PI / 2, 0, 0))
            cyl(MUST(), E, (-.02, 0, 1.12), .12, .42)
            cyl(PETR(), E, (-.02, 0, 1.24), .123, .08)
            cyl(IVOR(), E, (.45, 0, 1.42), .018, .55)
            self.spin = hb(BRAS(), E, (.45, 0, 1.58), (.17, .015, .035), bevel=.01)
            K.tube("crn", [(-1.05, 0, .40), (-1.05, 0, 1.15), (-1.62, 0, 1.45)], .035, MUST(), E)
            K.tube("crn", [(-1.60, 0, 1.44), (-1.60, 0, .75)], .007, INK(), E)
            ball(BRAS(), E, (-1.60, 0, .70), .07)

    def put(self, loc=(0, 0, 0), rot=0., s=1., tilt=(0, 0), t=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (tilt[0], tilt[1], rot), (s,) * 3
        if self.spin:
            self.spin.rotation_euler = (0, 0, 2.2 * t)


# ---------------------------------------------------------------- the stone that floats
def pum(par=None, loc=(0, 0, 0), s=.1, seed=1, holes=9):
    """One piece of pumice of radius s, full of holes."""
    r = random.Random(seed)
    E = K.empty("pum", loc, par)
    E.scale = (s,) * 3
    m = PUM(seed)
    ball(m, E, (0, 0, 0), (1, .82, .78))
    for _ in range(4):
        a, h = r.uniform(0, 2 * PI), r.uniform(-.5, .6)
        ball(m, E, (.55 * math.cos(a), .45 * math.sin(a), .45 * h), (r.uniform(.45, .65), r.uniform(.4, .6), r.uniform(.4, .55)))
    dk = K.pbr("a_hol", (.16, .115, .060), 1.)
    for _ in range(holes):
        a, h = r.uniform(PI, 2 * PI), r.uniform(-.35, .85)
        q = math.sqrt(1 - h * h)
        ball(dk, E, (1.04 * q * math.cos(a), .90 * q * math.sin(a), .82 * h), r.uniform(.06, .15))
    return E


class Raft:
    """A carpet of pumice on Sea S. at = function (i) -> (x, y) or a box; put(t, grow, off): off shifts it."""

    def __init__(self, S, n=220, box=((-3, 3), (3.4, 7)), seed=1, r=(.05, .15), edge=None):
        q = random.Random(seed)
        self.S, self.L = S, []
        while len(self.L) < n:
            x, y = q.uniform(*box[0]), q.uniform(*box[1])
            if edge and not edge(x, y):
                continue
            s = q.uniform(*r) * (1 if q.random() < .85 else 1.5)
            o = ball(PUM(q.randrange(3)), None, (x, y, 0), (s, s * q.uniform(.7, 1), s * q.uniform(.55, .85)), (q.uniform(-.4, .4), q.uniform(-.4, .4), q.uniform(0, 6)))
            self.L.append((o, x, y, s, q.random(), tuple(o.rotation_euler)))

    def put(self, t, grow=1., off=(0, 0)):
        for o, x, y, s, p, e in self.L:
            if p > grow:
                o.location = (0, 0, -9)
                continue
            X, Y = x + off[0] + .02 * math.sin(1.1 * t + 9 * p), y + off[1]
            o.location = (X, Y, float(self.S.h(X, Y, t)) + .20 * s + .008 * math.sin(3 * t + 20 * p))
            o.rotation_euler = (e[0] + .12 * math.sin(1.7 * t + 7 * p), e[1] + .12 * math.sin(1.4 * t + 9 * p), e[2])


# ---------------------------------------------------------------- the animals
class Crab:
    """A crab in tomato, about .3 wide, front to -y. put(t, loc, rot, s, claws, look, walk)."""

    def __init__(self, m=None):
        m = m or S0.TOM()
        self.E = E = K.empty("crb", (0, 0, 0))
        self.B = B = K.empty("crb", (0, 0, .08), E)
        ball(m, B, (0, 0, 0), (.13, .095, .070))
        self.e, self.c, self.g = [], [], []
        for q in (-1, 1):
            K.tube("crb", [(q * .045, -.05, .04), (q * .055, -.07, .12)], .010, m, B)
            e = K.empty("crb", (q * .055, -.075, .135), B)
            ball(IVOR(), e, (0, 0, 0), .034)
            self.e.append(ball(INK(), e, (0, -.026, 0), .016))
            C = K.empty("crb", (q * .11, -.05, .01), B)
            K.tube("crb", [(0, 0, 0), (q * .07, -.02, .03), (q * .10, -.04, .09)], .017, m, C)
            ball(m, C, (q * .11, -.045, .125), (.036, .028, .045))
            for w in (-1, 1):
                ball(m, C, (q * .11 + w * .020, -.05, .172), (.014, .014, .036), (0, w * .35, 0))
            self.c.append((C, q))
            for k in range(3):
                G_ = K.empty("crb", (q * .10, -.02 + .045 * k, -.01), B)
                K.tube("crb", [(0, 0, 0), (q * .07, 0, .035), (q * .11, 0, -.07)], .011, m, G_, [1, 1, .5])
                self.g.append((G_, q, k))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., claws=.3, look=(0, 0), walk=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        self.B.location.z = .08 + .010 * abs(math.sin(9 * t)) * walk
        for e in self.e:
            e.location = (.016 * look[0], -.026, .016 * look[1])
        for C, q in self.c:
            C.rotation_euler = (0, -q * claws * (.6 + .4 * math.sin(7 * t + q)), 0)
        for G_, q, k in self.g:
            G_.rotation_euler = (0, 0, .35 * walk * math.sin(14 * t + 2.1 * k + q))


class Whale:
    """A friendly whale, body 2.6 long, head to -x, back at z = 0 when loc z = 0. put(t, loc, rot, s, tail, blink, look, sad)."""

    def __init__(self):
        self.E = E = K.empty("whl", (0, 0, 0))
        n, m = 34, 30
        a, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 2 * PI, m))
        r = .62 * np.clip(np.sin(PI * np.clip(a, 0, 1) ** .62), 0, 1) ** .62 * (1 - .72 * a ** 2.2) + .012
        x = -1.35 + 2.7 * a
        z = -.62 + r * np.sin(w) * np.where(np.sin(w) < 0, .86, 1) + .30 * a ** 3
        K.mesh("whl", np.stack([x, .92 * r * np.cos(w), z], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("a_whl", (.050, .135, .125), .45, coat=.3, bump=.3, bscale=6), E)
        a, w = np.meshgrid(np.linspace(.004, .80, 30), np.linspace(PI + .42, 2 * PI - .42, 18))      # the pale belly
        r = 1.012 * (.62 * np.sin(PI * a ** .62) ** .62 * (1 - .72 * a ** 2.2) + .012)
        K.mesh("whl", np.stack([-1.35 + 2.7 * a, .92 * r * np.cos(w), -.62 + .86 * r * np.sin(w) + .30 * a ** 3], -1).reshape(-1, 3), OK.grid(30, 18), IVOR(), E)

        def side(x, z, o=.012):
            """The y of the skin (near side) at (x, z)."""
            a = (x + 1.35) / 2.7
            r = .62 * math.sin(PI * a ** .62) ** .62 * (1 - .72 * a ** 2.2) + .012
            h = (z + .62 - .30 * a ** 3) / (r * (.86 if z < -.62 else 1))
            return -.92 * r * math.sqrt(max(0, 1 - h * h)) - o
        for k in range(5):
            g = PI + .62 + .13 * k
            K.tube("whl", [(x, side(x, -.62 + .86 * .58 * math.sin(g) * (.80 + .20 * math.sin(PI * i / 8)), .006), -.62 + .86 * .58 * math.sin(g) * (.80 + .20 * math.sin(PI * i / 8))) for i, x in enumerate(np.linspace(-1.02, -.05, 9))], .009, K.pbr("a_whl", (.050, .135, .125), .45, coat=.3, bump=.3, bscale=6), E, [.3] + [1] * 7 + [.3])
        self.T = T = K.empty("whl", (1.30, 0, -.33), E)
        for q in (-1, 1):
            a, f = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-1, 1, 7))
            K.mesh("whl", np.stack([.05 + .42 * a + .16 * f * np.sin(PI * np.clip(a * .9 + .1, 0, 1)), q * .52 * a ** .8, .16 * a], -1).reshape(-1, 3), OK.grid(9, 7), K.pbr("a_whl", (.050, .135, .125), .45, coat=.3, bump=.3, bscale=6), T).modifiers.new("s", "SOLIDIFY").thickness = .05
        self.e = []
        for q in (-1, 1):
            e = K.empty("whl", (-.92, -q * side(-.92, -.50, -.035), -.50), E)
            e.scale = (1.3,) * 3
            ball(IVOR(), e, (0, 0, 0), (.095, .05, .095))
            p = ball(INK(), e, (0, q * .040, 0), (.045, .022, .050))
            l_ = ball(K.pbr("a_whl", (.050, .135, .125), .45, coat=.3, bump=.3, bscale=6), e, (0, 0, .10), (.115, .066, .075))
            self.e.append((p, l_, q))
        K.tube("whl", [(x, side(x, z), z) for x, z in ((-1.29, -.72), (-1.22, -.755), (-1.12, -.775), (-1.0, -.78), (-.88, -.765), (-.78, -.73), (-.70, -.68))], .016, INK(), E, [.6, 1, 1, 1, 1, .8, .4])

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., tail=.3, blink=0., look=(0, 0), sad=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, .03 * math.sin(1.2 * t), rot), (s,) * 3
        self.T.rotation_euler = (0, -tail * (.6 + .5 * math.sin(2.2 * t)), 0)
        for p, l_, q in self.e:
            p.location = (.035 * look[0], q * .040, .035 * look[1])
            l_.location = (0, 0, .10 - .085 * blink - .02 * sad)
            l_.rotation_euler = (0, .4 * sad, 0)


def seller(loc=(0, 0, 0), rot=0., s=1.):
    """The kind man who was running: a mustard hat, a suitcase from which islands peep. Returns (folk, suitcase)."""
    f = Z.folk("clerk1", loc, rot, s)
    cyl(MUST(), f.H, (0, .02, .40), .30, .02)
    cyl(MUST(), f.H, (0, .02, .49), .17, .17)
    cyl(INK(), f.H, (0, .02, .43), .175, .05)
    C = K.empty("cas", (0, 0, 0))
    hb(LEATHER(), C, (0, 0, 0), (.24, .09, .17), bevel=.03)
    K.tube("cas", [(-.06, 0, .17), (-.05, 0, .23), (.05, 0, .23), (.06, 0, .17)], .014, BRAS(), C)
    for q in (-1, 1):
        hb(BRAS(), C, (q * .13, -.092, .06), (.02, .006, .035), bevel=.004)
    palm(C, (.12, 0, .15), .30, .1, 3)
    return f, C


_ = STEEL


def mapsky(y=23., seed=1, n=5, sun=True, z0=.6, warm=False):
    """The sky of a map: degree lines, a drawn sun that is a compass rose, paper clouds with an ink outline. Returns put(t): the clouds drift."""
    r = random.Random(seed)
    ln = glow("a_deg", (.40, .30, .14) if not warm else (.62, .30, .10), .55)
    for i in range(9):
        x = -20 + 5. * i
        K.tube("deg", [(x * (1 + .02 * k), y + 1.2, z0 - 3 + 2. * k) for k in range(12)], .022, ln, None)
    for j in range(6):
        K.tube("deg", [(-24 + 4 * k, y + 1.2, z0 + 1. + 2.8 * j + .05 * (k - 6) ** 2 * .6) for k in range(13)], .022, ln, None)
    if sun:
        q = r.choice((-1, 1)) * r.uniform(5, 7.5)
        S_ = K.empty("sun", (q, y + .6, z0 + r.uniform(6.4, 7.6)))
        S_.rotation_euler = (PI / 2, 0, 0)
        for k in range(16):
            a, L_ = PI * k / 8, 1.75 if k % 2 == 0 else 1.35
            K.mesh("sun", np.array([(L_ * math.cos(a), L_ * math.sin(a), 0), (.9 * math.cos(a + .17), .9 * math.sin(a + .17), .01), (.9 * math.cos(a - .17), .9 * math.sin(a - .17), .01)]), [(0, 1, 2)], (glow("a_sn1", (.86, .20, .05), .8), glow("a_sn2", (.95, .62, .16), .9))[k % 2], S_, smooth=False)
        cyl(glow("a_sn2", (.95, .62, .16), .9), S_, (0, 0, .02), .86, .02, n=80)
        ring(glow("a_sn1", (.86, .20, .05), .8), S_, (0, 0, .05), .70, .03)
    CL = []
    for i in range(n):
        s, p = r.uniform(1.0, 1.9), r.uniform(0, 6)
        C = K.empty("pcl", (0, y - .5 - .35 * i, z0 + r.uniform(1.6, 6.2)))
        k = 60
        a = np.linspace(0, 2 * PI, k, endpoint=False)
        w = 1 + .16 * np.abs(np.sin(3.5 * a + p))
        x, z = 1.9 * s * w * np.cos(a), .62 * s * w * np.sin(a)
        z = np.where(z < -.30 * s, -.30 * s, z)
        K.mesh("pcl", np.stack([x, 0 * x, z], -1), [tuple(range(k))], glow("a_pcl", (.97, .84, .54) if not warm else (.98, .62, .30), 1.0), C, smooth=False)
        K.tube("pcl", [(x[j % k], -.03, z[j % k]) for j in range(k + 1)], .030, PETR() if i % 2 else S0.TOM(), C)
        CL.append((C, r.uniform(-13, 13), r.uniform(.12, .30)))

    def put(t):
        for C, x, v in CL:
            C.location.x = (x + v * t + 15) % 30 - 15
    put(0)
    return put


def town(par=None, loc=(0, 0, 0), s=1., n=7, seed=1):
    """A tiny town of paper houses on a round plate. Returns (E, houses)."""
    E = K.empty("twn", loc, par)
    E.scale = (s,) * 3
    r = random.Random(seed)
    HS = []
    for i in range(n):
        a = 2 * PI * i / n
        q = .0 if i == 0 else r.uniform(.32, .55)
        h, _ = T0.house((q * math.cos(a), q * math.sin(a), 0), r.uniform(.26, .36), i % 3, r.uniform(-.4, .4), 1., E)
        HS.append((h, i))
    return E, HS
