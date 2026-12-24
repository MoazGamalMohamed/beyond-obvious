"""The kit of film 47 «سندريلا الفضاء»: a ball of the stars, a stranger who sings for 72 seconds, and the golden glass shoe she leaves on the stairs (the Wow! signal, 1977).

Look: a palace of night in petrol, amber and coral; everything that belongs to her is warm gold. The shoe carries six small pipes as high as the six marks on the paper: 6 E Q U J 5.
"""
import math
import random

try:
    import bpy
    import bronze as Z                                                                               # noqa: F401
    import circus as C0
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
    from post import CREAM, INK, LEATHER, hb
    from rogue import ball, cyl, ring
    from strata import Eyes, _dye
    from taxi import MUST, PETR
    A.SKY.update({
        "ball47": ((.085, .060, .034), [(0, (.030, .022, .014)), (.3, (.26, .13, .045)), (.6, (.060, .060, .034)), (1, (.014, .026, .022))], (-3, -4, 7), 1.5, (1, .82, .52)),
        "nite47": ((.050, .052, .036), [(0, (.012, .018, .014)), (.27, (.16, .105, .040)), (.5, (.030, .046, .034)), (1, (.006, .012, .012))], (5, -4, 7), 2.2, (1, .88, .62)),
        "dawn47": ((.100, .080, .042), [(0, (.070, .050, .020)), (.27, (.98, .58, .18)), (.5, (.46, .40, .18)), (1, (.075, .13, .085))], (-4, -4, 6), 2.2, (1, .82, .50)),
        "day47": ((.115, .110, .062), [(0, (.10, .085, .035)), (.27, (.95, .82, .42)), (.5, (.46, .58, .34)), (1, (.12, .28, .19))], (4, -4, 7), 2.8, (1, .90, .62)),
        "home47": ((.110, .080, .040), [(0, (.050, .034, .016)), (.4, (.42, .25, .085)), (1, (.10, .070, .032))], (-3, -4, 7), 1.7, (1, .82, .52))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi
SIX = (6, 14, 26, 30, 19, 5)                                         # 6 E Q U J 5 : how loud, in steps over the noise
NOTE = "6EQUJ5"


# ---------------------------------------------------------------- stuff
def HERS(a=1.):
    """Her gold: warm glass with a light in it."""
    return K.pbr("b_her%.2f" % a, (.86, .42, .045), .10, metal=.45, coat=1., sss=.2, emit=(1, .46, .06), es=.10, alpha=a)


def GILD():
    return K.pbr("b_gil", (.80, .50, .12), .24, metal=.85, bump=.4, bscale=20)


def CAPE():
    return K.pbr("b_cap", (.50, .075, .022), .75, sss=.15, bump=.3, bscale=60)


def MARB(n=0):
    return K.pbr("b_mrb%d" % n, ((.60, .50, .33), (.040, .135, .105), (.42, .30, .15))[n], .16, coat=.8, bump=.05, bscale=3, col2=((.50, .39, .23), (.026, .095, .078), (.34, .23, .105))[n], cscale=2.2)


# ---------------------------------------------------------------- the two
def crown(par, s=1., loc=(0, 0, 0)):
    """A crown for a round head, never straight."""
    E = K.empty("crw", loc, par)
    E.scale = (s,) * 3
    n = 60
    a = np.linspace(0, 2 * PI, n)
    top = .15 + .085 * np.abs(np.cos(3.5 * a)) ** 3
    K.mesh("crw", np.concatenate([np.stack([r * np.cos(a), r * np.sin(a), z], -1) for r, z in ((.215, 0 * a), (.235, top))]), OK.grid(n, 2), GILD(), E).modifiers.new("s", "SOLIDIFY").thickness = .018
    ring(S0.TOM(), E, (0, 0, .025), .222, .020)
    for i in range(7):
        b = PI * i / 3.5
        ball((MUST(), S0.TOM())[i % 2], E, (.238 * math.cos(b), .238 * math.sin(b), .245), .026)
        ball((CREAM(), PETR())[i % 2], E, (.232 * math.cos(b + .45), .232 * math.sin(b + .45), .085), .022)
    ball(CAPE(), E, (0, 0, .06), (.205, .205, .12))
    return E


def prince(cape=True):
    """Burghi the prince: a crown that slips, a coral cape, a gold sash."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    c = crown(H_, .98, (.03, .04, .285))
    c.rotation_euler = (-.10, .16, 0)
    if cape:
        n, m = 40, 14
        a, f = np.meshgrid(np.linspace(-1.35, 1.35, n), np.linspace(0, 1, m))
        r = .20 + .34 * f ** .8
        K.mesh("cap", np.stack([r * np.sin(a) * (1 + .04 * np.sin(9 * a) * f), .04 + r * np.cos(a) * .85, .42 - .86 * f + .02 * np.cos(9 * a) * f], -1).reshape(-1, 3), OK.grid(n, m), CAPE(), B).modifiers.new("s", "SOLIDIFY").thickness = .016
        for q in (-1, 1):
            ball(GILD(), B, (q * .15, -.17, .40), .040)
        K.tube("sash", [(.17 * q, -.18 - .035 * math.cos(PI * q * .5), .37 - .015 * math.cos(PI * q)) for q in np.linspace(-1, 1, 11)], .014, GILD(), B)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad the page: a coral jacket, dark green trousers, an amber scarf."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.36, .075, .022), (.27, .050, .016)), ("z_o25", (.035, .080, .052), (.022, .055, .036)), ("v_scf", (.76, .46, .10), (.60, .34, .06))))
    return z


# ---------------------------------------------------------------- the shoe and the lady
class Shoe:
    """A slipper of golden glass, .5 long, the toe points to -y; six pipes on its toe sing. put(loc, rot, s, sing=0..6 which pipe lights, a=1)."""

    def __init__(self, par=None, pipes=True):
        self.E = E = K.empty("sho", (0, 0, 0), par)
        n, m = 26, 40
        V_ = []
        for v in np.linspace(0, 1, m):                                                   # heel to toe
            y = .24 - .50 * v
            zb = .165 * max(0, 1 - 1.55 * v) ** 1.6 + .012                               # sole, high at the heel
            w = (.062 + .030 * math.sin(PI * min(1, v * 1.15)) + .022 * math.sin(PI * v) ** 2) * math.sqrt(max(.0008, 1 - max(0, (v - .80) / .2) ** 2))
            h = .088 + .055 * math.exp(-((v - .02) / .10) ** 2) + .020 * math.exp(-((v - .62) / .16) ** 2) - .045 * max(0, (v - .66) / .34) ** 1.5
            for j in range(n):
                a = 2 * PI * j / n
                c, s = math.cos(a), math.sin(a)
                V_.append((w * math.copysign(abs(c) ** .8, c), y, zb + h * (.5 + .5 * math.copysign(abs(s) ** .7, s))))
        F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)] + [tuple(range(n)), tuple(range((m - 1) * n, m * n))]
        K.mesh("sho", np.array(V_), F, HERS(), E)
        ball(K.pbr("b_ins", (.42, .17, .030), .5, sss=.2), E, (0, .105, .178), (.056, .118, .012), (.60, 0, 0))   # the hole for a foot
        cyl(HERS(), E, (0, .215, .085), .016, .17, (-.06, 0, 0))
        self.pp = []
        if pipes:
            for i, q in enumerate(SIX):
                h = .035 + .0062 * q
                x = -.075 + .030 * i                                                # noqa: E501
                e = K.empty("ppe", (x, -.165 + .5 * (x * x) / .12, .085), E)
                e.rotation_euler = (.22, x * 1.6, 0)
                cyl(GILD(), e, (0, 0, h / 2), .012, h, n=24)
                o = ball(glow("b_nt%d" % i, (1, .70, .24), 2.2), e, (0, 0, h + .008), .013)
                self.pp.append(o)

    def put(self, loc=(0, 0, 0), rot=(0, 0, 0), s=1., sing=-1.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (s,) * 3
        for i, o in enumerate(self.pp):
            k = math.exp(-((sing - i) / .55) ** 2)
            o.scale = (.011 + .022 * k,) * 3


def six(t, t0=0., d=.34):
    """Which of the six notes sounds at t (-9: none)."""
    q = (t - t0) / d
    return q if -.5 < q < 6 else -9.


class Lady:
    """The stranger: a gown of light, a round head of light, no face; small sparks go round her. put(t, loc, s, k=0..1 how loud, turn)."""

    def __init__(self, n=70):
        self.E = E = K.empty("ldy", (0, 0, 0))
        self.m = glow("b_ldy", (1, .55, .13), .85)
        prof = [(.040, 1.02), (.075, .96), (.095, .86), (.060, .74), (.085, .66), (.17, .52), (.29, .30), (.42, .06), (.44, 0)]
        self.g = V.lathe("ldg", prof, self.m, E, n=110, wave=.06, k=11)
        ball(self.m, E, (0, 0, 1.17), (.105, .10, .125))
        ball(glow("b_ld2", (1, .72, .30), 1.25), E, (0, .035, 1.27), (.075, .075, .060))
        ring(glow("b_ld3", (1, .82, .46), 1.7), E, (0, -.01, 1.245), .098, .010, (.25, 0, 0))
        self.ar = [K.tube("lda", [(0, 0, 0)] * 9, .026, self.m, E, [1.2, 1, .9, .8, .7]) for _ in (0, 1)]
        r = random.Random(3)
        self.sp = [(ball(glow("b_spk", (1, .76, .36), 2.2), E, (0, 0, 0), .012), r.random() * 7, r.uniform(.30, .75), r.uniform(.05, 1.5), r.uniform(.6, 1.6)) for _ in range(n)]
        self.L = K.light("POINT", (0, 0, 0), 0, (1, .66, .26), .5)
        self.L.parent = E
        self.L.location = (0, -.5, .9)

    def put(self, t, loc=(0, 0, 0), s=1., k=1., turn=0., arms=.5):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, turn), (s * max(.001, min(1, 3 * k)),) * 3
        self.L.data.energy = 60 * k * s
        for q, o in zip((-1, 1), self.ar):
            A.pts(o, [(q * (.08 + .34 * f), -.03 - .10 * math.sin(PI * f), .90 - .16 * math.sin(PI * f) + arms * .42 * f * f + .03 * math.sin(3 * t + q) * f) for f in np.linspace(0, 1, 9)])
        for o, a, r, z, v in self.sp:
            b = a + v * t
            o.location = (r * math.cos(b), r * math.sin(b), (z + .10 * v * t) % 1.6)
            o.scale = ((.006 + .010 * abs(math.sin(3 * v * t + a))) * k + .0004,) * 3


# ---------------------------------------------------------------- the palace
def stairs(n=9, y=5.0, w=2.3, h=.15, d=.34, lit=True):
    """Wide steps that go up and back, a gold line of light at every edge; returns the points where a foot can stand."""
    o = []
    for i in range(n):
        q = w * (1 - .035 * i)
        hb(MARB(0), None, (0, y + d * i + 1.2, h * (i + .5)), (q, 1.2, h / 2), bevel=.02)
        hb(CAPE(), None, (0, y + d * i + 1.19, h * (i + 1) - .0), (.62, 1.2, .012), bevel=.004)
        if lit:
            hb(glow("b_stp", (1, .60, .18), .9), None, (0, y + d * i - .006, h * (i + 1) - .03), (q - .04, .006, .010), bevel=0)
        o.append((0, y + d * i + d * .5, h * (i + 1) + .012))
    return o


def column(loc, h=4.6, r=.24):
    cyl(MARB(1), None, (loc[0], loc[1], h / 2), r, h, n=60)
    for z in (.12, h - .15):
        cyl(GILD(), None, (loc[0], loc[1], z), r * 1.35, .20, n=60)
    for i in range(3):
        ring(GILD(), None, (loc[0], loc[1], .9 + 1.2 * i), r * 1.03, .022)


def floor47(y=4., size=(16, 16)):
    """A dance floor of petrol and cream lozenges, polished."""
    hb(MARB(1), None, (0, y, -.05), (size[0] / 2, size[1] / 2, .05), bevel=0)
    for i in range(-7, 8):
        for j in range(-4, 7):
            if (i + j) % 2 == 0:
                hb(MARB(0), None, (i * .72, 2 + j * .72, .0), (.34, .34, .006), (0, 0, PI / 4), bevel=0)


def palace(k=1., steps=True, look="ball47", stars_=True, cols=True, garland=True, seed=2):
    """The ballroom: columns, a great window full of stars behind the stairs, garlands of small lamps."""
    P.air(look, k)
    floor47()
    if steps:
        stairs()
    wl = K.pbr("b_wal", (.030, .105, .082), .8, bump=.3, bscale=9, col2=(.024, .080, .064), cscale=2)
    y = 9.2
    for q in (-1, 1):
        hb(wl, None, (q * 5.3, y, 3), (2.9, .15, 3.2), bevel=0)
        for i in range(2):                                                                # gold panels
            hb(GILD(), None, (q * (3.6 + 2.0 * i), y - .16, 2.3), (.72, .02, 1.5), bevel=.01)
            hb(wl, None, (q * (3.6 + 2.0 * i), y - .175, 2.3), (.66, .02, 1.44), bevel=.01)
    n = 60
    a = np.linspace(0, PI, n)                                                             # the arch over the window
    R = 2.4
    f = [(R * np.cos(a), 2.5 + R * np.sin(a)), (R * np.cos(a), 6.4 + 0 * a)]
    K.mesh("arc", np.concatenate([np.stack([x, 0 * a + y - .15, np.maximum(z, 2.5)], -1) for x, z in f]), OK.grid(n, 2), wl)
    K.tube("arc", [(R, y - .2, 0)] + [(R * math.cos(b), y - .2, 2.5 + R * math.sin(b)) for b in np.linspace(0, PI, 40)] + [(-R, y - .2, 0)], .09, GILD())
    for x in (-.8, .8):
        cyl(GILD(), None, (x, y - .1, 2.4), .035, 4.8)
    hb(GILD(), None, (0, y - .1, 2.5), (R, .03, .035), bevel=0)
    if cols:
        for q in (-1, 1):
            for yy in (4.4, 7.6):
                column((q * 3.25, yy))
    if stars_:
        C0.stars(260, seed, y=(16, 34)) if False else P_stars(260, seed)
    if garland:
        for q in (-1, 1):
            for i in range(16):
                u = i / 15
                x = lerp_(q * 3.25, 0, u)
                ball(glow("b_lmp", (1, .72, .30), 1.5), None, (x, 4.6 + 1.2 * u, 3.55 - .8 * math.sin(PI * u) + .5 * u), .045)
    K.light("POINT", (0, 3.0, 4.2), 110 * k, (1, .78, .46), .6)


def lerp_(a, b, u):
    return a + (b - a) * u


def P_stars(n=260, seed=2, y=(16, 34)):
    import taxi as T0
    return T0.stars(n, seed, y)


class Guests:
    """Stars at the ball: round little lamps with eyes, bow ties and gowns; put(t, dance=0..1, look=(x, z))."""

    def __init__(self, n=16, seed=3, y=(4.6, 7.4), x=(1.7, 3.6), s=.55):
        r = random.Random(seed)
        self.o = []
        for i in range(n):
            q = -1 if i % 2 else 1
            E = K.empty("gst", (0, 0, 0))
            c = [(1, .80, .42), (1, .60, .20), (.98, .42, .12), (.98, .90, .66)][i % 4]
            body = ball(glow("b_gs%d" % (i % 4), c, .55), E, (0, 0, .62), (.27, .25, .27))
            for j in range(5):                                                            # a five pointed round star
                a = PI / 2 + 2 * PI * j / 5
                ball(body.data.materials[0], E, (.24 * math.cos(a), .02, .62 + .24 * math.sin(a)), (.085, .08, .085))
            if i % 3 == 0:
                V.lathe("gsk", [(.10, .42), (.20, .24), (.30, .02), (.29, 0)], (PETR(), S0.TOM(), MUST())[i // 3 % 3], E, n=60, wave=.05, k=8)
            else:
                for p in (-1, 1):
                    cyl(INK(), E, (p * .08, 0, .20), .018, .40)
                    ball(INK(), E, (p * .08, -.04, .03), (.045, .075, .03))
                    ball((S0.TOM(), PETR(), MUST())[i % 3], E, (p * .055, -.255, .44), (.055, .02, .035))
            ey = Eyes(E, (0, -.225, .66), .72)
            self.o.append((E, ey, q * r.uniform(*x), r.uniform(*y), r.uniform(.8, 1.15) * s, r.random() * 7))

    def put(self, t, dance=1., look=(0, 0), wide=1., z=0.):
        for E, ey, x, y, s, p in self.o:
            E.location = (x + .10 * dance * math.sin(1.7 * t + p), y + .10 * dance * math.cos(1.7 * t + p), z + .06 * dance * abs(math.sin(3.4 * t + p)))
            E.rotation_euler, E.scale = (0, .10 * dance * math.sin(3.4 * t + p), .35 * dance * math.sin(1.7 * t + p) - .10 * x), (s,) * 3
            ey.put(look=look if look[0] else (-.6 * math.copysign(1, x), 0), wide=wide, blink=t + p)


def cushion(par=None, loc=(0, 0, 0), s=1.):
    """A coral cushion with gold tassels for the shoe."""
    E = K.empty("csh", loc, par)
    E.scale = (s,) * 3
    ball(CAPE(), E, (0, 0, .05), (.27, .24, .065))
    for x in (-1, 1):
        for y in (-1, 1):
            ball(GILD(), E, (x * .20, y * .18, .045), .032)
            V.lathe("tsl", [(.010, 0), (.026, -.06), (.022, -.075)], MUST(), E, n=20).location = (x * .225, y * .20, .03)
    return E


# ---------------------------------------------------------------- the castle with an ear
class BigEar:
    """The telescope as it stood: a floor of metal, a tall flat mirror that leans, a wide curved wall opposite, two horns on a small cart in between. .E root; put(lean)."""

    def __init__(self, loc=(0, 9, 0), s=1., rot=0.):
        self.E = E = K.empty("ear", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        mt, dk = K.pbr("b_msh", (.52, .43, .27), .45, metal=.35, bump=.3, bscale=30), K.pbr("b_dkm", (.16, .11, .055), .6)
        hb(K.pbr("b_alu", (.42, .36, .24), .30, metal=.5, bump=.2, bscale=14), E, (0, 0, .02), (1.8, 2.5, .02), bevel=0)
        for i in range(9):
            cyl(dk, E, (-1.8 + .45 * i, 0, .045), .008, 5.0, (PI / 2, 0, 0))
        n, m = 50, 12                                                                     # the curved wall, right
        a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
        K.mesh("wll", np.stack([2.35 - .42 * a ** 2 + 0 * f, 2.5 * a, .05 + 1.05 * f], -1).reshape(-1, 3), OK.grid(n, m), mt, E).modifiers.new("s", "SOLIDIFY").thickness = .04
        for q in np.linspace(-1, 1, 11):
            x = 2.35 - .42 * q * q
            K.tube("wlp", [(x + .05, 2.5 * q, 1.08), (x + .05, 2.5 * q, .02)], .018, dk, E)
            K.tube("wlp", [(x + .05, 2.5 * q, .95), (x + .50, 2.5 * q, .02)], .014, dk, E)
        self.F = F = K.empty("flt", (-2.3, 0, .06), E)                                   # the flat one, left, leans
        for i in range(8):
            hb(mt, F, (0, -2.2 + .63 * i, .74), (.02, .30, .72), bevel=.006)
        for i in range(9):
            cyl(dk, F, (-.045, -2.5 + .625 * i, .74), .016, 1.5)
        for z in (.2, .74, 1.3):
            cyl(dk, F, (-.06, 0, z), .016, 5.05, (PI / 2, 0, 0))
        self.st = [K.tube("stt", [(0, 0, 0), (1, 0, 0)], .016, dk, E) for _ in range(5)]
        C = K.empty("hrn", (-.95, 0, .05), E)                                            # two horns side by side
        hb(S0.TOM(), C, (0, 0, .09), (.14, .30, .07), bevel=.02)
        self.h = []
        for q in (-1, 1):
            o = V.lathe("hrn", [(.035, 0), (.045, .10), (.13, .30), (.135, .31), (.12, .30), (.03, .10)], GILD(), C, n=40)
            o.location, o.rotation_euler = (.05, q * .15, .28), (0, PI / 2, 0)
            self.h.append(o)
        self.put(.5)

    def put(self, lean=.5):
        self.F.rotation_euler = (0, -lean, 0)
        for i, o in enumerate(self.st):
            y = -2.2 + 1.1 * i
            p = Vector((-2.3 - 1.05 * math.sin(lean), y, .06 + 1.05 * math.cos(lean)))
            A.pts(o, [tuple(p), (-3.2, y, .02)])


def printout(par=None, w=.62, h=.80, seed=1, circle=True, s=1.):
    """The sheet of numbers: rows of small digits, mostly 1 and 2; one column says 6 E Q U J 5; a red ring and one word by hand. Faces -y. Returns (empty, ring, word pieces)."""
    r = random.Random(seed)
    E = K.empty("prt", (0, 0, 0), par)
    E.scale = (s,) * 3
    hb(K.pbr("b_pap", (.80, .70, .48), .9, bump=.05), E, (0, 0, 0), (w / 2, .004, h / 2), bevel=.002)
    for i in range(12):                                                                   # the holes at its edges
        for q in (-1, 1):
            cyl(INK(), E, (q * (w / 2 - .02), -.0045, -h / 2 + (i + .5) * h / 12), .007, .002, (PI / 2, 0, 0), n=16)
    nx, nz, c = 9, 13, 5
    for j in range(nz):
        row = "".join(" " if 2 <= i <= 4 and 4 <= j <= 7 else NOTE[j - 3] if i == c and 3 <= j < 9 else (" " if r.random() < .52 else r.choice("11123")) for i in range(nx))
        for i, ch in enumerate(row):
            if ch != " ":
                hers = i == c and 3 <= j < 9
                U.number(ch, .056 if hers else .044, INK(), E, (-w / 2 + .07 + i * (w - .14) / (nx - 1), -.006, h / 2 - .06 - j * (h - .12) / (nz - 1)), ext=.0015)
    x0, dz = -w / 2 + .07 + c * (w - .14) / (nx - 1), (h - .12) / (nz - 1)
    z0 = h / 2 - .06 - 5.5 * dz
    red = K.pbr("b_red", (.62, .030, .012), .5, emit=(1, .06, .02), es=.10)
    pts_ = [(x0 + .050 * math.cos(b), -.010, z0 + (3.3 * dz) * math.sin(b)) for b in np.linspace(1.4, 1.4 + 2 * PI + .3, 60)]
    R_ = K.tube("prr", pts_, .0050, red, E)
    W_ = []
    for g in (((-.300, .055), (-.275, -.045), (-.250, .030), (-.225, -.045), (-.200, .055)), None, ((-.120, .012), (-.106, -.045), (-.092, .000), (-.078, -.045), (-.064, .012))):
        if g is None:
            q = [(-.160 + .024 * math.cos(b), -.018 + .028 * math.sin(b)) for b in np.linspace(0, 2 * PI, 20)]
        else:
            q = [(g[i][0] + (g[i + 1][0] - g[i][0]) * f, g[i][1] + (g[i + 1][1] - g[i][1]) * f) for i in range(4) for f in (0, .08, .3, .6, .92)] + [g[4]]
        W_.append(K.tube("prw", [(a + x0 - .025, -.010, b + z0) for a, b in q], .0055, red, E))
    W_.append(K.tube("prw", [(x0 - .070, -.010, z0 + .055 - .012 * i) for i in range(7)], .0055, red, E))
    ball(red, E, (x0 - .070, -.010, z0 - .044), .007)
    if not circle:
        for o in [R_] + W_:
            o.scale = (0, 0, 0)
    return E, R_, W_


# ---------------------------------------------------------------- the queue of feet
def foot(par, loc=(0, 0, 0), c=0, s=1.):
    """A short leg with a striped sock that hopes to be hers; the toe points to -y."""
    E = K.empty("fot", loc, par)
    E.scale = (s,) * 3
    a, b = (S0.TOM(), CREAM()) if c == 0 else (MUST(), PETR()) if c == 1 else (PETR(), CREAM())
    for i in range(5):
        cyl(a if i % 2 else b, E, (0, 0, .10 + .035 * i), .045, .036, n=30)
    ball(a, E, (0, -.055, .045), (.052, .115, .045))
    ball(b, E, (0, -.135, .042), (.042, .038, .036))
    return E


class Oven:
    """Mister Oven: a small microwave oven with eyes on its door and one hopeful sock. put(t, loc, yaw, open_, hop, look, talk)."""

    def __init__(self):
        self.E = E = K.empty("ovn", (0, 0, 0))
        self.B = B = K.empty("ovb", (0, 0, .28), E)
        m = K.pbr("b_ovn", (.66, .52, .28), .35, coat=.8)
        for l_, h in (((0, .23, .23), (.40, .02, .23)), ((0, 0, .01), (.40, .24, .02)), ((0, 0, .46), (.40, .24, .02)), ((-.39, 0, .23), (.02, .24, .23)), ((.28, 0, .23), (.12, .24, .23))):
            hb(m, B, l_, h, bevel=.015)
        for i in range(3):
            cyl((S0.TOM(), MUST(), PETR())[i], B, (.30, -.245, .36 - .11 * i), .032, .03, (PI / 2, 0, 0), n=30)
        self.G = ball(glow("b_ovg", (1, .52, .10), .9), B, (-.10, .02, .16), (.22, .15, .10))
        self.D = D = K.empty("ovd", (-.39, -.245, .23), B)
        hb(PETR(), D, (.275, -.012, 0), (.275, .014, .225), bevel=.012)
        hb(INK(), D, (.27, -.030, .02), (.215, .006, .155), bevel=.02)
        cyl(CREAM(), D, (.52, -.05, 0), .014, .30)
        self.ey = Eyes(D, (.27, -.060, .06), .95)
        self.mo = ball(K.pbr("o_mth", (.10, .025, .012), .5), D, (.27, -.040, -.095), (.060, .01, .012))
        self.f = [foot(E, (q * .17, 0, 0), 0, 1.1) for q in (-1, 1)]

    def put(self, t, loc=(0, 0, 0), yaw=0., open_=0., hop=0., look=(0, 0), wide=1., brow=.3, talk=0., blink=9., s=1., lift=0.):
        h = abs(math.sin(5 * t)) * hop
        self.E.location, self.E.rotation_euler, self.E.scale = (loc[0], loc[1], loc[2] + .07 * h), (0, .06 * math.sin(5 * t) * hop, yaw), (s,) * 3
        self.D.rotation_euler = (0, 0, -open_)
        self.ey.put(look=look, wide=wide, blink=blink, brow=brow)
        self.mo.scale = (.060, .010, .010 + .035 * talk)
        self.f[1].location, self.f[1].rotation_euler = (.17, -.20 * lift, .16 * lift), (-.35 * lift, 0, 0)
        self.G.scale = (.22, .15, .10 + .02 * math.sin(20 * t))


class Pulsar:
    """A small dead star that turns like a lighthouse, exact as a clock: two beams, sleepy eyes, one mustard sock. put(t, loc, s, period)."""

    def __init__(self):
        self.E = E = K.empty("pul", (0, 0, 0))
        self.m = glow("b_pul", (.98, .86, .58), .75)
        ball(self.m, E, (0, 0, .66), .30)
        self.R = Rr = K.empty("plr", (0, 0, .66), E)
        bm = K.pbr("b_plb", (1, .80, .40), 1., alpha=.045, emit=(1, .76, .34), es=.8)
        for q in (-1, 1):
            o = V.lathe("plb", [(.03, .24), (.08, 1.0), (.15, 2.1)], bm, Rr, n=40)
            o.rotation_euler = (q * PI / 2, 0, 0)
        for i in range(2):
            ring(GILD(), E, (0, 0, .66), .37 + .055 * i, .012, (.35 - .7 * i, .2, 0))
        self.ey = Eyes(E, (0, -.275, .70), .82, lid=K.pbr("b_plid", (.62, .45, .20), .5))
        self.mo = ball(K.pbr("o_mth", (.10, .025, .012), .5), E, (0, -.285, .54), (.030, .012, .030))
        self.f = foot(E, (0, 0, .0), 1, 1.35)
        self.L = K.light("POINT", (0, 0, 0), 0, (1, .84, .52), .2)
        self.L.parent = E

    def put(self, t, loc=(0, 0, 0), yaw=0., s=1., period=1.33, look=(0, 0), wide=.6, talk=0., lift=0., blink=9.):
        a = 2 * PI * t / period
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, yaw), (s,) * 3
        self.R.rotation_euler = (.12, 0, a / 2)
        k = max(0, math.cos(a)) ** 8
        self.L.data.energy, self.L.location = 40 * k * s, (0, -.8, .8)
        self.ey.put(look=look, wide=wide + .5 * k, blink=blink, brow=.2)
        self.mo.scale = (.030, .012, .010 + .030 * max(k, talk))
        self.f.location, self.f.rotation_euler = (0, -.16 * lift, .12 * lift), (-.3 * lift, 0, 0)


class Comet:
    """A dirty snowball in a grand mood: ice, dust, a long tail that points away, a coral sock. put(t, loc, yaw, s, sneeze)."""

    def __init__(self, seed=4):
        r = random.Random(seed)
        self.E = E = K.empty("cmt", (0, 0, 0))
        ic, du = K.pbr("b_cic", (.62, .66, .48), .35, coat=.6, sss=.3, bump=1.2, bscale=6, col2=(.44, .47, .32), cscale=3), K.pbr("b_cdu", (.20, .13, .065), .9)
        ball(ic, E, (0, 0, .62), (.36, .31, .33))
        for i in range(16):
            a, b = r.uniform(0, 2 * PI), r.uniform(-1.2, 1.2)
            ball(du if i % 3 else ic, E, (.33 * math.cos(a) * math.cos(b), .06 + .27 * abs(math.sin(a)) * math.cos(b), .62 + .30 * math.sin(b)), r.uniform(.05, .12))
        self.T = [(ball(glow("b_ctl", (.96, .84, .52), .7), E, (0, 0, 0), .05), r.random(), r.uniform(-1, 1), r.uniform(-1, 1)) for _ in range(70)]
        self.ey = Eyes(E, (0, -.29, .68), .95)
        self.mo = ball(K.pbr("o_mth", (.10, .025, .012), .5), E, (0, -.300, .50), (.045, .012, .020))
        self.f = [foot(E, (q * .13, 0, 0), 2, 1.15) for q in (-1, 1)]

    def put(self, t, loc=(0, 0, 0), yaw=0., s=1., look=(0, 0), wide=1., brow=.4, talk=0., lift=0., tail=1., blink=9.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, yaw), (s,) * 3
        for o, p, x, z in self.T:
            f = (p + .22 * t) % 1
            o.location = (.25 * x * (1 + 1.2 * f), .25 + 2.6 * f * tail, .72 + .22 * z * (1 + f) + .7 * f * f)
            o.scale = (.055 * (1 - f) * tail + .0005,) * 3
        self.ey.put(look=look, wide=wide, blink=blink, brow=brow)
        self.mo.scale = (.045, .012, .012 + .045 * talk)
        self.f[1].location, self.f[1].rotation_euler = (.13, -.18 * lift, .14 * lift), (-.35 * lift, 0, 0)


class Sat:
    """A vain satellite: gold foil, two petrol wings, a small dish for a hat, one sock."""

    def __init__(self):
        self.E = E = K.empty("sat", (0, 0, 0))
        hb(C0.GOLDF(), E, (0, 0, .68), (.22, .20, .27), bevel=.02)
        for q in (-1, 1):
            cyl(O.BRASS(), E, (q * .29, 0, .74), .015, .16, (0, PI / 2, 0))
            for i in range(3):
                hb(PETR(), E, (q * (.48 + .23 * i), 0, .74), (.108, .010, .17), bevel=.004)
                hb(O.BRASS(), E, (q * (.48 + .23 * i), -.012, .74), (.108, .003, .006), bevel=0)
        V.lathe("sad", [(0, 0), (.09, .015), (.17, .06), (.20, .10)], CREAM(), E, n=50).location = (0, 0, .97)
        cyl(O.BRASS(), E, (0, 0, 1.05), .008, .16)
        ball(S0.TOM(), E, (0, 0, 1.14), .022)
        self.ey = Eyes(E, (0, -.225, .77), .85)
        self.mo = ball(K.pbr("o_mth", (.10, .025, .012), .5), E, (0, -.212, .56), (.040, .010, .014))
        self.f = [foot(E, (q * .11, 0, .0), 0, 1.55) for q in (-1, 1)]

    def put(self, t, loc=(0, 0, 0), yaw=0., s=1., look=(0, 0), wide=1., brow=.3, talk=0., lift=0., tilt=0., blink=9.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, tilt, yaw), (s,) * 3
        self.ey.put(look=look, wide=wide, blink=blink, brow=brow)
        self.mo.scale = (.040, .010, .010 + .040 * talk)
        self.f[1].location, self.f[1].rotation_euler = (.11, -.18 * lift, .14 * lift), (-.35 * lift, 0, 0)


class Scrap:
    """Space junk in one heap: a tank, a glove, a spanner, a bent plate, one shy pair of eyes. put(t, loc, yaw, s)."""

    def __init__(self):
        self.E = E = K.empty("scr", (0, 0, 0))
        m = K.pbr("b_scm", (.36, .29, .18), .4, metal=.6, bump=.8, bscale=9)
        cyl(m, E, (0, .03, .52), .22, .46, (.1, .25, 0), n=50)
        for z in (.36, .66):
            ring(S0.TOM(), E, (.02, .03, z), .225, .014, (.1, .25, 0))
        self.P = [hb(C0.GOLDF(), E, (-.24, .05, .62), (.17, .012, .13), (.3, .4, .5), bevel=.004), cyl(O.BRASS(), E, (.26, .0, .70), .022, .42, (.3, .8, 0)), ring(O.BRASS(), E, (.40, -.03, .84), .055, .022, (PI / 2, 0, 0)),
                  hb(PETR(), E, (.16, -.02, .28), (.16, .010, .10), (.2, -.5, .2), bevel=.004), ball(CREAM(), E, (-.20, -.10, .36), (.085, .06, .10))]
        for i in range(4):
            K.tube("scw", [(.05 * i - .1, 0, .74), (.10 * i - .2, .02, .90), (.14 * i - .16, -.04, .98 + .03 * i)], .008, (S0.TOM(), MUST())[i % 2], E)
        self.ey = Eyes(E, (.0, -.215, .56), .80)
        self.f = [foot(E, (q * .11, 0, 0), 1, 1.25) for q in (-1, 1)]

    def put(self, t, loc=(0, 0, 0), yaw=0., s=1., look=(0, 0), wide=1., brow=-.6, rattle=0., lift=0., blink=9.):
        w = .05 * rattle * math.sin(31 * t)
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (w, w, yaw), (s,) * 3
        self.ey.put(look=look, wide=wide, blink=blink, brow=brow)
        self.f[1].location, self.f[1].rotation_euler = (.11, -.18 * lift, .14 * lift), (-.35 * lift, 0, 0)


class Cloud:
    """A cold cloud of hydrogen, 3 wide, that can light up from inside. put(t, loc, s, lit=0..1)."""

    def __init__(self, seed=5, n=34, eyes=False):
        r = random.Random(seed)
        self.E = E = K.empty("hcl", (0, 0, 0))
        self.m = m = K.pbr("b_hcl%d" % seed, (.115, .185, .145), 1., sss=.6, col2=(.17, .22, .15), cscale=1.5, emit=(1, .46, .085), es=.001)
        self.b = []
        for i in range(n):
            a, q = r.uniform(0, 2 * PI), r.random() ** .6
            s = .22 + .42 * (1 - q) * r.uniform(.8, 1.2)
            p = Vector((1.35 * q * math.cos(a), .55 * q * math.sin(a), .50 * q * math.sin(a * 2 + 1) * .8))
            self.b.append((ball(m, E, p, (s * 1.15, s, s * .9)), p, s, r.random() * 7))
        self.L = [K.light("POINT", (0, 0, 0), 0, (1, .62, .22), .3) for _ in range(3)]
        for i, l_ in enumerate(self.L):
            l_.parent, l_.location = E, (-.7 + .7 * i, -.75, .1)

    def put(self, t, loc=(0, 0, 0), s=1., lit=0.):
        self.E.location, self.E.scale = loc, (s,) * 3
        for o, p, q, f in self.b:
            w = 1 + .03 * math.sin(.9 * t + f)
            o.scale = (q * 1.15 * w, q * w, q * .9 * w)
        self.m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .60 * lit
        for l_ in self.L:
            l_.data.energy = 90 * lit * s * s


def coach(par=None, loc=(0, 0, 0), s=1.):
    """A round coach like a golden pumpkin on four thin wheels, 1.5 long, drives to -x. Returns (empty, wheels)."""
    E = K.empty("cch", loc, par)
    E.scale = (s,) * 3
    pm = K.pbr("b_pmk", (.72, .33, .045), .4, coat=.5, sss=.25)
    for i in range(10):
        a = 2 * PI * i / 10
        ball(pm, E, (.26 * math.cos(a), .20 * math.sin(a), .72), (.26, .22, .40), (0, 0, a))
    hb(PETR(), E, (0, -.435, .70), (.15, .012, .22), bevel=.05)
    ball(glow("b_lmp", (1, .72, .30), 1.0), E, (0, -.44, .80), (.09, .012, .09))
    K.tube("ccs", [(0, 0, 1.08), (.03, 0, 1.20), (.11, 0, 1.27)], .035, C0.GREEN(0), E, [1.2, 1, .7])
    K.tube("ccs", [(-.95, 0, .48), (-.5, 0, .30), (0, 0, .28), (.5, 0, .30), (.72, 0, .46)], .024, GILD(), E)
    WH = []
    for x, r in ((-.52, .22), (.50, .28)):
        for q in (-1, 1):
            W = K.empty("cwh", (x, q * .40, r), E)
            ring(GILD(), W, (0, 0, 0), r, .018, (PI / 2, 0, 0))
            for i in range(6):
                cyl(GILD(), W, (0, 0, 0), .008, 2 * r, (0, PI * i / 6, 0))
            ball(S0.TOM(), W, (0, 0, 0), .035)
            WH.append(W)
    return E, WH
