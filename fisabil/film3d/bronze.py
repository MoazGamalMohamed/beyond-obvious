"""The kit of film 30 «الصندوق الذي يعرف متى تظلم الشمس»: the box of gears from the Antikythera ship, as a green lump and as it once was; gears of every size, a town of wheels, a sponge
boat and brass helmets, marble people and horses, jars, a museum in ochre, an X-ray machine, a kitchen at night in blue and honey, a black sun.

Look: bronze and gold on ink blue, terracotta, cream. Everything faces -y; a figure's (0, 0, 0) is the floor under it."""
import math
import random

try:
    import bpy
    import taiga as A
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import scute as Y
    import villa as V
    from club import bu, zi                                         # noqa: F401  (scenes take them from here)
    mat = G.mat
    from mathutils import Vector
    A.SKY.update({
        "aeg30": ((.105, .125, .150), [(0, (.05, .12, .20)), (.28, (.86, .80, .58)), (.35, (.52, .72, .78)), (.55, (.10, .32, .58)), (1, (.015, .10, .30))], (-6, -5, 8), 2.8, (1, .86, .60)),
        "nav30": ((.022, .034, .062), [(0, (.004, .010, .024)), (.28, (.040, .070, .125)), (.40, (.018, .040, .085)), (1, (.004, .012, .034))], (-5, -6, 9), .50, (.72, .84, 1)),
        "hon30": ((.100, .080, .058), [(0, (.12, .08, .04)), (.28, (1., .50, .10)), (.34, (.98, .62, .22)), (.46, (.44, .46, .40)), (.62, (.10, .22, .36)), (1, (.012, .06, .18))], (-7, -4, 5), 2.3, (1, .72, .38)),
        "deep30": ((.020, .055, .085), [(0, (.004, .022, .040)), (.30, (.012, .075, .125)), (.55, (.022, .15, .23)), (1, (.10, .42, .52))], (-2, -3, 9), 1.2, (.66, .90, 1)),
        "ecl30": ((.036, .042, .062), [(0, (.03, .025, .03)), (.27, (1., .40, .06)), (.31, (.80, .36, .10)), (.39, (.16, .15, .20)), (.55, (.030, .050, .110)), (1, (.006, .014, .045))], (-4, -6, 6), .55, (1, .80, .60))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi
seg, ease, lerp = (lambda t, a, b: max(0., min(1., (t - a) / (b - a) if b != a else float(t >= a)))), (lambda u: u * u * (3 - 2 * u)), (lambda a, b, u: a + (b - a) * u)
AMB, SKYL = (1, .50, .12), (.50, .74, 1)


# ---------------------------------------------------------------- colours
def ES(m, k):
    """Emission strength of a kit material."""
    m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = k


def BRZ():
    """Bronze as it once was."""
    return mat("z_brz", (.62, .34, .08), .24, coat=.8)


def PAT(n=0):
    """Bronze after two thousand years in the sea."""
    return K.pbr("z_pat%d" % n, (.045, .24, .22), .75, bump=1.5, bscale=13, col2=(.36, .20, .055), cscale=5)


def NAVY():
    return mat("z_nvy", (.018, .055, .15), .35, coat=.6)


def TERRA():
    return mat("z_ter", (.46, .135, .040), .75)


def CREAM():
    return mat("z_crm", (.74, .62, .42), .7)


def MARB():
    return K.pbr("z_mrb", (.70, .64, .52), .45, sss=.15, bump=.35, bscale=16, col2=(.48, .47, .42), cscale=2.2, coat=.15)


def WD(n=0):
    """Dark case wood."""
    return K.pbr("z_wd%d" % (n % 3), ((.15, .062, .025), (.115, .045, .018), (.19, .085, .036))[n % 3], .55, bump=.6, bscale=22, col2=(.075, .030, .013), cscale=4, coat=.3)


def air(look="nav30", k=1., tgt=(0, 3, 1.2), fill=.9):
    """The sky all round (P.air), but the soft fill light is blue instead of green."""
    P.air(look, k, tgt)
    l = max((o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "AREA"), key=lambda o: o.name)
    l.data.color, l.data.energy = SKYL, l.data.energy * fill * (.35 if look in ("nav30", "ecl30", "deep30") else 1)


def lamps(k=1., tgt=(0, 1.6, 1.2), blue=1.):
    """Honey key light, blue edge light."""
    K.light("AREA", (-2.3, -1.9, 3.2), 120 * k, (1, .78, .46), 1.2, tgt).visible_glossy = False
    K.light("AREA", (2.7, -.7, 2.3), 60 * k * blue, SKYL, 1.2, tgt).visible_glossy = False


# ---------------------------------------------------------------- the two
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in the box: an ink blue jumper, sand trousers, the honey scarf."""
    z = O.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.022, .085, .24), (.014, .055, .165)), ("z_o25", (.44, .30, .15), (.34, .23, .11))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def burghi(role="cook"):
    """cook = a copper colander for a helmet; swim = the colander and a brass snorkel; plain = only the bow tie."""
    b = P.burghi(cap=False, pillow=False)
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    import frost as X
    X.tie(B, (0, -.265, .40), 1.25, TERRA())
    if role != "plain":
        c = mat("z_cop", (.66, .25, .075), .18, coat=1.)
        E = K.empty("cld", (0, .035, .310), H)
        E.rotation_euler.x = -.16
        V.lathe("cld", [(.315, 0), (.335, .005), (.335, .022), (.31, .022), (.30, .09), (.25, .19), (.15, .265), (0, .285), (0, .270), (.14, .25), (.235, .18), (.285, .09), (.298, .015)], c, E, n=100)
        k = G.INK()
        for j, (r, z, n) in enumerate(((.297, .075, 20), (.268, .155, 16), (.205, .222, 11), (.115, .270, 6))):
            for i in range(n):
                a = 2 * PI * (i + .5 * (j % 2)) / n
                K.prim("uv_sphere", "cld", k, E, loc=(r * math.cos(a), r * math.sin(a), z), scale=(.0135,) * 3, segments=14, ring_count=9)
        for s in (-1, 1):
            K.tube("cld", [(s * .325, -.07, .012), (s * .40, -.06, .012), (s * .40, .06, .012), (s * .325, .07, .012)], .012, O.BRASS(), E)
    if role == "swim":
        K.tube("snk", [(.12, -.30, -.12), (.33, -.24, -.10), (.38, -.10, .05), (.38, .0, .42)], .018, O.BRASS(), H)
    return b


# ---------------------------------------------------------------- gears
def gear(r=.3, n=24, par=None, loc=(0, 0, 0), m=None, th=.05, spokes=4, tooth=None, hub=.16, rim=.22, rot=(0, 0, 0)):
    """One wheel in the x-z plane (faces -y) with n pointed teeth, a rim, spokes and a hub, all one mesh. Turn it with rotation_euler.y. Returns its empty."""
    E = K.empty("ger", loc, par)
    E.rotation_euler = rot
    m = m or BRZ()
    t = tooth or min(.10 * r + .010, 1.9 * r / n * 1.6)
    N = 2 * n
    a = np.arange(N) * PI / n
    ro = np.where(np.arange(N) % 2 == 0, r + t / 2, r - t / 2)
    ri = np.full(N, r * (1 - rim) - t / 2)
    v, f = [], []
    for y in (-th / 2, th / 2):
        for q in (ro, ri):
            v += [(q[i] * math.sin(a[i]), y, q[i] * math.cos(a[i])) for i in range(N)]
    for i in range(N):
        j = (i + 1) % N
        f += [(i, j, N + j, N + i), (2 * N + j, 2 * N + i, 3 * N + i, 3 * N + j), (j, i, 2 * N + i, 2 * N + j), (N + i, N + j, 3 * N + j, 3 * N + i)]
    K.mesh("ger", v, f, m, E, smooth=False)
    if spokes:
        for i in range(spokes):
            b = 2 * PI * i / spokes
            R_ = r * (1 - rim)
            K.prim("cube", "ger", m, E, loc=(R_ / 2 * math.sin(b), 0, R_ / 2 * math.cos(b)), rot=(0, b, 0), scale=(.055 * r + .004, th * .40, R_ / 2), size=2, bevel=.10 * th)
        K.prim("cylinder", "ger", m, E, rot=(PI / 2, 0, 0), radius=r * hub, depth=th * 1.35, vertices=50, bevel=.12 * th)
        K.prim("cylinder", "ger", O.GOLD(), E, rot=(PI / 2, 0, 0), radius=r * hub * .45, depth=th * 1.8, vertices=30, bevel=.12 * th)
    return E


class Train:
    """Gears that mesh: L = [(x, z, r, n)], every one touches the one before (or number `to`). set(a): the first turns by a, all the others follow."""

    def __init__(self, L, y=2.6, ms=None, th=.07, par=None):
        self.G = []
        for i, q in enumerate(L):
            x, z, r, n = q[:4]
            to = q[4] if len(q) > 4 else i - 1
            m = (ms or (BRZ(),))[i % len(ms or (1,))]
            g = gear(r, n, par, (x, y + (q[5] if len(q) > 5 else 0), z), m, th, 4 + i % 3)
            if i == 0:
                self.G.append((g, 1., 0.))
            else:
                k = -self.G[to][1] * L[to][3] / n
                X, Z = x - L[to][0], z - L[to][1]
                a = math.atan2(X, Z)                              # direction from the driver, clockwise from up
                p0 = self.G[to][2]
                # a tooth of the driver at angle a must meet a gap of this one at a + pi
                ph = (a + PI) + PI / n - (a - p0) * -L[to][3] / n
                self.G.append((g, k, ph))

    def set(self, a):
        for g, k, p in self.G:
            g.rotation_euler.y = k * a + p


TOWN = [(-.95, 1.10, .62, 46), (.20, 1.55, .615, 45), (1.10, .95, .467, 34), (1.95, 1.65, .634, 47), (1.05, 2.45, .57, 42, 1), (-.45, 2.60, .62, 46, 1), (-1.75, 2.25, .72, 54, 5), (-2.05, .55, .61, 45, 0), (2.75, .60, .67, 50, 3), (-3.05, 1.55, .80, 60, 7)]


def town(k=1., y=3.2, tgt=(0, 1.8, 1.2), floor=True):
    """Inside the box: a hall of dark wood, ribs, a wall of wheels in two layers, small lamps, a floor of planks with a brass rail. Returns set(a)."""
    air("nav30", .75 * k, tgt)
    lamps(1.0 * k, tgt)
    for i in range(17):
        K.prim("cube", "twl", WD(i), None, loc=(-4.4 + .55 * i, y + 1.25, 2.2), scale=(.268, .06, 2.4), size=2, bevel=.012)
    if floor:
        for j in range(12):
            K.prim("cube", "tfl", WD(j + 1), None, loc=(0, -1.6 + .55 * j, -.05), scale=(5, .268, .05), size=2, bevel=.010)
        K.tube("trl", [(-5, y - .45, .10), (5, y - .45, .10)], .022, O.BRASS(), None)
    for x in (-3.4, 3.4):
        K.prim("cube", "trb", WD(1), None, loc=(x, y + .6, 2.1), scale=(.16, .16, 2.3), size=2, bevel=.03)
    ms = (BRZ(), mat("z_br2", (.50, .22, .060), .28, coat=.8), mat("z_br3", (.72, .47, .15), .22, coat=.8))
    T1 = Train(TOWN, y, ms, .09)
    T2 = Train([(-.35 + 1.0, 3.35, .75, 40), (2.12, 3.15, .72, 38), (-.85, 3.55, .74, 39, 0)], y + .45, ms[1:], .09)
    for i, (x, z) in enumerate(((-2.6, 2.95), (.55, 2.15), (2.45, 2.45), (-1.35, 1.75), (3.1, 1.4))):
        K.prim("ico_sphere", "tlp", K.pbr("z_lmp", (1, .8, .45), .3, emit=(1, .62, .20), es=1.3), None, loc=(x, y - .18, z), scale=(.05, .05, .07), subdivisions=4)
        K.light("POINT", (x, y - .45, z), 9 * k, AMB, .06)
    return lambda a: (T1.set(a), T2.set(-.6 * a))


# ---------------------------------------------------------------- the box
def spiral(turns=4, r0=.10, r1=.26, n=220):
    """Points of a spiral in the x-z plane, from the middle out, starts below."""
    return [((r0 + (r1 - r0) * i / n) * math.sin(PI + 2 * PI * turns * i / n), 0, (r0 + (r1 - r0) * i / n) * math.cos(PI + 2 * PI * turns * i / n)) for i in range(n + 1)]


class Box:
    """The machine as it once was: a wooden case .60 x .30 x 1.0 (s = 1), a bronze front with sun and moon, a back with two spirals, a handle at the side, two doors.
    set(sun, moon, handle, month, door): angles, and the place on the lower spiral 0..1; door 0 shut .. 1 open."""

    def __init__(self, s=1., back=False, doors=True, par=None):
        E = self.E = K.empty("zbx", (0, 0, 0), par)
        E.scale = (s,) * 3
        bz, bg = BRZ(), O.GOLD()
        for x in (-.31, .31):
            K.prim("cube", "zbx", WD(0), E, loc=(x, 0, .52), scale=(.022, .15, .52), size=2, bevel=.008)
        for z in (.012, 1.03):
            K.prim("cube", "zbx", WD(1), E, loc=(0, 0, z), scale=(.335, .155, .024), size=2, bevel=.008)
        K.prim("cube", "zbx", WD(2), E, loc=(0, 0, .52), scale=(.29, .13, .49), size=2)
        K.prim("cube", "zbx", bz, E, loc=(0, -.142, .52), scale=(.288, .006, .485), size=2, bevel=.003)
        self.F = K.empty("zbf", (0, -.150, .60), E)
        k = NAVY()
        if not back:
            K.prim("cylinder", "zbx", k, self.F, rot=(PI / 2, 0, 0), radius=.262, depth=.008, vertices=120)
            for r in (.262, .222, .182):
                K.prim("torus", "zbx", bg, self.F, loc=(0, -.005, 0), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.004, major_segments=140)
            for i in range(72):
                a = 2 * PI * i / 72
                K.prim("cube", "zbx", bg, self.F, loc=(.243 * math.sin(a), -.006, .243 * math.cos(a)), rot=(0, a, 0), scale=(.0016, .002, .014 if i % 6 == 0 else .007), size=2)
            for i in range(26):
                a, r = 2.4 * i, .03 + .145 * math.sqrt((i * .618) % 1)
                K.prim("uv_sphere", "zbx", O.IVOR(), self.F, loc=(r * math.sin(a), -.005, r * math.cos(a)), radius=.0022 + .0016 * (i % 3), segments=10, ring_count=8)
            self.S, self.M = (K.empty("zbh", (0, -.012 - .008 * i, 0), self.F) for i in range(2))
            K.prim("cube", "zbh", bg, self.S, loc=(0, 0, .11), scale=(.0035, .0016, .11), size=2)
            K.prim("uv_sphere", "zbh", bg, self.S, loc=(0, -.004, .158), radius=.024, segments=40, ring_count=26)
            for i in range(12):
                a = 2 * PI * i / 12
                K.prim("cone", "zbh", bg, self.S, loc=(.036 * math.sin(a), -.002, .158 + .036 * math.cos(a)), rot=(0, a, 0), radius1=.005, radius2=0, depth=.018, vertices=10)
            K.prim("cube", "zbh", bz, self.M, loc=(0, 0, .095), scale=(.0032, .0016, .095), size=2)
            self.B = moonball(self.M, (0, -.006, .115), .021)
            K.prim("cylinder", "zbx", bg, self.F, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), radius=.017, depth=.03, vertices=30, bevel=.004)
            for x in (-.20, 0, .20):
                K.prim("cube", "zbx", k, self.F, loc=(x, -.002, -.36), scale=(.080, .002, .075), size=2)
                for j in range(5):
                    K.prim("cube", "zbx", bg, self.F, loc=(x + .008 * ((j * 7) % 3 - 1), -.005, -.315 - .022 * j), scale=(.058 - .010 * (j % 2), .001, .0022), size=2)
        else:
            self.P = []
            for zz, tn in ((.20, 5), (-.31, 4)):
                e_ = K.empty("zbs", (0, -.002, zz), self.F)
                K.prim("cylinder", "zbx", k, e_, rot=(PI / 2, 0, 0), radius=.232, depth=.006, vertices=100)
                K.tube("zbx", [(x, -.005, z) for x, _, z in spiral(tn, .10, .222)], .0036, bg, e_)
                p = K.empty("zbh", (0, -.014, 0), e_)
                K.prim("cube", "zbh", bg, p, loc=(0, 0, .10), scale=(.004, .002, .10), size=2)
                self.P.append(p)
        self.H = K.empty("zbk", (.335, 0, .52), E)
        K.tube("zbk", [(0, 0, 0), (.06, 0, 0), (.06, 0, .10), (.13, 0, .10)], .011, bg, self.H)
        K.prim("uv_sphere", "zbk", WD(2), self.H, loc=(.13, 0, .10), scale=(.034, .024, .024), segments=30, ring_count=20)
        self.D = []
        if doors:
            for s_ in (-1, 1):
                d = K.empty("zbd", (s_ * .33, -.158, .52), E)
                K.prim("cube", "zbd", WD(0), d, loc=(-s_ * .164, 0, 0), scale=(.160, .010, .50), size=2, bevel=.004)
                for j in range(9):
                    K.prim("cube", "zbd", bg, d, loc=(-s_ * .164, -.011, .36 - .085 * j), scale=(.115 - .02 * ((j * 5) % 3), .001, .006), size=2)
                self.D.append((d, s_))

    def set(self, sun=0., moon=0., handle=0., month=0., door=1.):
        if hasattr(self, "S"):
            self.S.rotation_euler.y, self.M.rotation_euler.y = sun, moon
            self.B.rotation_euler = (0, -moon, moon - sun)
        else:
            self.P[0].rotation_euler.y, self.P[1].rotation_euler.y = PI + 2 * PI * 5 * month, PI + 2 * PI * 4 * month
        self.H.rotation_euler.x = handle
        for d, s_ in self.D:
            d.rotation_euler.z = s_ * 2.3 * door


def moonball(par=None, loc=(0, 0, 0), r=.2):
    """Half dark blue, half ivory. Turn it with rotation_euler.z: 0 = the bright half looks at us."""
    E = K.empty("mbl", loc, par)
    for m, q in ((O.IVOR(), 1), (NAVY(), -1)):
        o = V.lathe("mbl", [(r * math.sin(PI / 2 * i / 24), r * math.cos(PI / 2 * i / 24)) for i in range(25)], m, E, n=90)
        o.rotation_euler.x = q * PI / 2
    K.prim("torus", "mbl", O.GOLD(), E, rot=(PI / 2, 0, 0), major_radius=r * 1.01, minor_radius=r * .03, major_segments=90)
    return E


class Lump:
    """The green stone from the sea, about .5 wide, that breaks in two; in the crack sits a gear. set(k): 0 whole .. 1 open."""

    def __init__(self, s=1., seed=3, par=None):
        E = self.E = K.empty("lmp", (0, 0, 0), par)
        E.scale = (s,) * 3
        self.H = []
        m = [PAT(1), K.pbr("z_crs", (.36, .30, .19), .95, bump=1.4, bscale=17, col2=(.07, .22, .19), cscale=4)]
        for q in (-1, 1):
            h = K.empty("lmh", (0, 0, .17), E)
            n, k = 60, 40
            a, b = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(-PI / 2, PI / 2, k))
            X, Y_, Z = np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)
            r = 1 + .16 * CO.noise(2.4 * X + 5, 2.4 * Z + 1.6 * Y_, seed) + .07 * CO.noise(7 * X, 7 * Z + 5 * Y_, seed + 1)
            x = .27 * r * X
            x = np.maximum(x, .004) if q > 0 else -np.maximum(-x, .004)
            K.mesh("lmp", np.stack([x, .15 * r * Y_, .17 * r * Z], -1).reshape(-1, 3), OK.grid(n, k), m[q > 0], h)
            self.H.append((h, q))
        self.G = gear(.105, 22, self.H[0][0], (.006, -.01, .01), mat("z_gg", (.30, .36, .16), .5, coat=.4), .02, 4, rot=(0, 0, PI / 2 + .35))

    def set(self, k):
        for h, q in self.H:
            h.location.x, h.rotation_euler = q * .20 * k, (0, 0, q * -.75 * k)
        self.G.scale = (max(.001, min(1, 5 * k)),) * 3


# ---------------------------------------------------------------- the island, the boat, the divers
def AEGW():
    return K.pbr("z_wat", (.010, .115, .24), .06, coat=1., bump=.12, bscale=2.2, col2=(.02, .20, .30), cscale=.35)


def island(k=1., look="aeg30", y=9., seed=4, houses=True, y0=-4):
    """Blue water, honey rocks, a stair of cream houses with terracotta doors and roofs. Returns the sea."""
    air(look, k, (0, 3, 1.))
    q = random.Random(seed)
    s = P.Sea(z=-.10, y=(y0, 160), n=170, m=120, col=AEGW())
    a, b = np.meshgrid(np.linspace(-17, 17, 130), np.linspace(0, 1, 50))
    h = (1.1 + 2.2 * np.exp(-((a - 3.5) / 5.) ** 2) + 1.2 * np.exp(-((a + 7) / 4.) ** 2)) * (.75 + .5 * CO.noise(.7 * a, 2.2 * b, seed))
    K.mesh("isl", np.stack([a, y + 5 * b + .8 * CO.noise(.8 * a, 3 * b + 4, seed), -.8 + (h + .8) * np.sin(PI / 2 * b) ** .6], -1).reshape(-1, 3), OK.grid(130, 50), K.pbr("z_rck", (.50, .30, .12), .9, bump=1.3, bscale=4, col2=(.26, .24, .11), cscale=1.1), None)
    if houses:
        for i in range(15):
            x, d = q.uniform(-1.2, 8.2), q.uniform(.9, 3.0)
            z = -.5 + .85 * d + .5 * math.exp(-((x - 3.5) / 3.) ** 2)
            w, hh = q.uniform(.30, .50), q.uniform(.30, .55)
            K.prim("cube", "hse", CREAM(), None, loc=(x, y + d, z + hh), scale=(w, .35, hh), size=2, bevel=.03)
            K.prim("cube", "hse", TERRA(), None, loc=(x, y + d, z + 2 * hh + .02), scale=(w + .04, .39, .04), size=2, bevel=.02)
            K.prim("cube", "hse", (TERRA(), mat("z_dr2", (.62, .38, .08), .6))[i % 2], None, loc=(x + w * .3, y + d - .355, z + .24), scale=(.08, .01, .20), size=2)
            K.prim("cube", "hse", NAVY(), None, loc=(x - w * .4, y + d - .355, z + hh * 1.2), scale=(.06, .01, .07), size=2)
    return s


class Boat:
    """The sponge boat, bow at +x, 3.4 long; deck at z = .34; mast, a furled sail, a net of sponges, the air pump with a wheel. set(t, x, y, z)."""

    def __init__(self, s=1., pump=True):
        E = self.E = K.empty("zbt", (0, 0, 0))
        E.scale = (s,) * 3
        n, k = 60, 18
        u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k))
        w = .52 * np.maximum(0, 1 - np.abs(u) ** 2.6) ** .75
        z = .44 + .30 * np.abs(u) ** 2.2 - (.62 + .1 * u * u) * (1 - np.abs(v) ** 2.6)
        o = K.mesh("bth", np.stack([1.7 * u, w * np.sign(v) * np.abs(v) ** .8, z], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("z_hul", (.42, .17, .055), .6, bump=.5, bscale=16, col2=(.30, .11, .035), cscale=3, coat=.3), E)
        o.modifiers.new("t", "SOLIDIFY").thickness = .035
        for q in (-1, 1):
            K.tube("bth", [(1.7 * a, q * .52 * max(0, 1 - abs(a) ** 2.6) ** .75, .455 + .30 * abs(a) ** 2.2) for a in np.linspace(-1, 1, 40)], .026, mat("z_rl", (.70, .45, .11), .45, coat=.5), E)
        for i in range(15):
            a = -.80 + 1.6 * i / 14
            K.prim("cube", "btd", O.WOOD(i % 2), E, loc=(1.7 * a, 0, .30), scale=(.092, .50 * max(.05, 1 - abs(a) ** 2.6) ** .75, .018), size=2, bevel=.005)
        K.tube("btm", [(.35, 0, .3), (.35, 0, 2.7)], .042, O.WOOD(1), E, [1, .7])
        K.tube("btm", [(-1.05, 0, 1.95), (1.35, 0, 2.55)], .028, O.WOOD(0), E)
        K.tube("bts", [(-1.0 + .235 * i, .02 * math.sin(3 * i), 1.90 + .058 * i - .03 * (i % 2)) for i in range(10)], .085, CREAM(), E, [.4, 1, 1.1, 1, 1.15, 1, 1.1, 1, .9, .4])
        for p in ((-1.62, 0, .72), (1.62, 0, .72)):
            K.tube("btm", [p, (.35, 0, 2.62)], .008, G.INK(), E)
        q = random.Random(2)
        for i in range(16):
            K.prim("ico_sphere", "spo", K.pbr("z_spo%d" % (i % 2), ((.70, .44, .12), (.56, .32, .08))[i % 2], .95, bump=2., bscale=22), E, loc=(-1.0 + q.uniform(-.22, .22), q.uniform(-.18, .18), .40 + .09 * (i % 3)), scale=(q.uniform(.09, .15),) * 3, subdivisions=4)
        self.W = None
        if pump:
            K.prim("cube", "pmp", TERRA(), E, loc=(.85, .02, .48), scale=(.17, .13, .16), size=2, bevel=.02)
            self.W = K.empty("pmw", (.85, -.16, .56), E)
            K.prim("torus", "pmp", O.BRASS(), self.W, rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.016, major_segments=70)
            for i in range(3):
                K.prim("cube", "pmp", O.BRASS(), self.W, rot=(0, PI * i / 3, 0), scale=(.010, .008, .19), size=2)

    def set(self, t, x=0., y=3., z=0., yaw=0., a=1.):
        self.E.location = (x, y, z + .035 * a * math.sin(1.3 * t))
        self.E.rotation_euler = (.045 * a * math.sin(1.1 * t + 1), .035 * a * math.sin(1.5 * t), yaw)
        if self.W:
            self.W.rotation_euler.y = 3. * t


def brasshat(par=None, loc=(0, 0, 0), s=1.):
    """A diver's helmet of brass: a round head with three windows, a collar with bolts, an air pipe stub."""
    E = K.empty("dhl", loc, par)
    E.scale = (s,) * 3
    b = O.BRASS()
    K.prim("uv_sphere", "dhl", b, E, loc=(0, 0, .24), scale=(.235, .235, .245), segments=70, ring_count=44)
    V.lathe("dhl", [(.20, .10), (.215, .05), (.30, -.02), (.345, -.10), (.33, -.11), (0, -.10)], mat("z_cop", (.66, .25, .075), .18, coat=1.), E, n=80)
    for i in range(10):
        a = 2 * PI * i / 10
        K.prim("cylinder", "dhl", b, E, loc=(.285 * math.cos(a), .285 * math.sin(a), .0), radius=.018, depth=.05, vertices=16)
    for a, r in ((0, .125), (-1.25, .085), (1.25, .085)):
        e = K.empty("dhw", (.0, 0, .25), E)
        e.rotation_euler.z = a
        K.prim("cylinder", "dhl", mat("z_dgl", (.020, .060, .10), .04, coat=1.), e, loc=(0, -.222, 0), rot=(PI / 2, 0, 0), radius=r, depth=.02, vertices=60)
        K.prim("torus", "dhl", b, e, loc=(0, -.230, 0), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.018, major_segments=60)
        for i in (-1, 0, 1):
            K.tube("dhl", [(i * r * .55, -.243, -r * math.sqrt(1 - (i * .55) ** 2)), (i * r * .55, -.243, r * math.sqrt(1 - (i * .55) ** 2))], .005, b, e)
    return E


KINDS = dict(
    captain=dict(skin=(.52, .29, .165), cloth=(.022, .070, .18), pants=(.30, .20, .10), hair=(.34, .31, .27), w=1.10, h=1.08),
    diver=dict(skin=(.50, .27, .15), cloth=(.62, .47, .25), pants=(.62, .47, .25), hair=(.05, .035, .025), w=1.02, h=1.04),
    sailor=dict(skin=(.56, .32, .18), cloth=(.48, .15, .045), pants=(.05, .09, .15), hair=(.06, .04, .025), w=1.0, h=1.0),
    officer=dict(skin=(.60, .36, .22), cloth=(.030, .075, .17), pants=(.020, .045, .10), hair=(.05, .035, .025), w=1.06, h=1.10),
    curator=dict(skin=(.66, .41, .27), cloth=(.10, .075, .055), pants=(.08, .06, .05), hair=(.22, .19, .16), w=.94, h=1.10))


def folk(kind, loc=(0, 0, 0), rot=0., s=1.):
    CO.KINDS.update(KINDS)
    f = CO.folk(kind, loc, rot, s)
    if kind in ("captain", "officer"):
        V.lathe("cph", [(.225, 0), (.232, .02), (.245, .10), (.20, .135), (0, .14), (0, .02)], NAVY(), f.H, n=60).location = (0, .04, .36)
        K.prim("cylinder", "cph", G.INK(), f.H, loc=(0, -.15, .372), rot=(.22, 0, 0), scale=(1, .62, 1), radius=.20, depth=.014, vertices=60)
        K.prim("torus", "cph", O.GOLD(), f.H, loc=(0, .04, .385), major_radius=.232, minor_radius=.007, major_segments=70)
    return f


def statue(kind="mason", loc=(0, 0, 0), rot=0., s=1.):
    """A person of marble (a figure whose every part is the same stone). Pose it once with .pose(0, a=..., b=...)."""
    f = CO.folk(kind, loc, rot, s)
    m = MARB()

    def walk(o):
        for c in o.children:
            yield c
            yield from walk(c)
    for o in walk(f.R):
        for sl in getattr(o, "material_slots", ()):
            sl.material = m
    return f


def horse(loc=(0, 0, 0), rot=0., s=1., m=None):
    """A horse of marble, looks along -x, one foreleg up."""
    E = K.empty("zhr", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    m = m or MARB()
    K.tube("hrs", [(.50, 0, .92), (.35, 0, .98), (0, 0, .93), (-.32, 0, .97), (-.48, 0, 1.05)], .215, m, E, [.72, 1.08, 1., 1.06, .8])
    K.tube("hrs", [(-.36, 0, 1.02), (-.55, 0, 1.25), (-.66, 0, 1.50), (-.70, 0, 1.62)], .135, m, E, [1.45, 1.1, .85, .8])
    K.tube("hrs", [(-.66, 0, 1.63), (-.80, 0, 1.60), (-.96, 0, 1.44), (-1.03, 0, 1.36)], .105, m, E, [1.05, 1.05, .75, .68])
    for q in (-1, 1):
        K.prim("cone", "hrs", m, E, loc=(-.655, q * .055, 1.765), rot=(q * -.15, .1, 0), radius1=.035, radius2=.004, depth=.13, vertices=20)
        K.prim("uv_sphere", "hrs", m, E, loc=(-.80, q * .092, 1.60), radius=.021, segments=20, ring_count=14)
        K.tube("hrs", [(.42, q * .12, .85), (.50, q * .13, .52), (.42, q * .13, .28), (.45, q * .13, .03)], .075, m, E, [1.5, .85, .58, .75])
    K.tube("hrs", [(-.36, -.12, .85), (-.36, -.13, .50), (-.36, -.13, .26), (-.37, -.13, .03)], .070, m, E, [1.4, .85, .6, .8])
    K.tube("hrs", [(-.36, .12, .85), (-.62, .13, .74), (-.66, .13, .50), (-.56, .13, .42)], .070, m, E, [1.4, .9, .6, .8])
    for i in range(11):
        k = i / 10
        K.prim("ico_sphere", "hrs", m, E, loc=(-.30 - .34 * k + .05, 0, 1.17 + .55 * k), rot=(0, .6, 0), scale=(.060, .030, .085), subdivisions=3)
    K.tube("hrs", [(.60, 0, 1.0), (.76, 0, .92), (.82, 0, .68), (.76, 0, .42)], .055, m, E, [.8, 1.2, 1.1, .3])
    return E


def amphora(loc=(0, 0, 0), s=1., rot=(0, 0, 0), m=None):
    E = K.empty("amp", loc)
    E.rotation_euler, E.scale = rot, (s,) * 3
    m = m or K.pbr("z_amp", (.44, .17, .06), .85, bump=.8, bscale=14, col2=(.30, .24, .15), cscale=4)
    V.lathe("amp", [(0, 0), (.035, .02), (.10, .16), (.155, .36), (.15, .50), (.075, .60), (.055, .74), (.075, .76), (.075, .79), (.045, .79), (.04, .62), (0, .60)], m, E, n=60)
    for q in (-1, 1):
        K.tube("amp", [(q * .13, 0, .53), (q * .17, 0, .66), (q * .12, 0, .73), (q * .06, 0, .72)], .017, m, E)
    return E


def deep(k=1., look="deep30", seed=5, ruins=True):
    """The sea floor at forty five metres: blue water, sand in waves, a slope of rock, old jars, light from above."""
    air(look, k, (0, 3, 1.))
    K.world((.008, .045, .075), 1.)
    a, b = np.meshgrid(np.linspace(-11, 11, 150), np.linspace(-4, 18, 120))
    K.mesh("snd", np.stack([a, b, .05 * np.sin(2.1 * b + .8 * np.sin(1.3 * a)) + .10 * CO.noise(a, b, seed) - .08 + .22 * np.clip((b - 4) / 3, 0, 9)], -1).reshape(-1, 3), OK.grid(150, 120), K.pbr("z_snd", (.40, .33, .20), .95, bump=.7, bscale=9, col2=(.20, .24, .20), cscale=1.2), None)
    q = random.Random(seed)
    for i in range(24):
        x, y = q.uniform(-7, 7), q.uniform(4.5, 11)
        r = q.uniform(.25, .9)
        K.prim("ico_sphere", "rok", K.pbr("z_rk%d" % (i % 2), ((.12, .15, .13), (.20, .17, .11))[i % 2], .95, bump=1.5, bscale=5), None, loc=(x, y, .22 * max(0, (y - 4) / 3)), scale=(r, r * .8, r * q.uniform(.6, 1.1)), rot=(0, 0, q.uniform(0, 3)), subdivisions=3)
    if ruins:
        for i in range(11):
            x = q.choice((-1, 1)) * q.uniform(.9, 3.2)
            amphora((x, q.uniform(2.2, 4.6), .04), q.uniform(.75, 1.1), (q.uniform(1.2, 1.7), 0, q.uniform(0, 6)))
    K.light("AREA", (-2.2, -1.4, 3.2), 120 * k, (1, .86, .58), 1., (0, 2.2, .9)).visible_glossy = False


# ---------------------------------------------------------------- the museum and the machine
def gallery(k=1., tgt=(0, 1.9, 1.2), look="hon30"):
    """The museum of 1902: ochre walls, a frieze in ink blue, high windows with honey light, a floor of big tiles, two glass cases."""
    air(look, .45 * k, tgt)
    lamps(1.05 * k, tgt)
    for i in range(18):
        for j in range(12):
            K.prim("cube", "gfl", (mat("z_t1", (.52, .38, .20), .22, coat=.8), mat("z_t2", (.30, .115, .045), .22, coat=.8))[(i + j) % 2], None, loc=(-5.95 + .7 * i, -1.6 + .7 * j, -.03), scale=(.345, .345, .03), size=2, bevel=.006)
    y = 4.6
    K.prim("cube", "gwl", K.pbr("z_och", (.56, .33, .10), .9, bump=.3, bscale=9, col2=(.46, .25, .075), cscale=1.3), None, loc=(0, y + .05, 2.2), scale=(8, .06, 2.4), size=2)
    K.prim("cube", "gwl", NAVY(), None, loc=(0, y - .02, .45), scale=(8, .04, .45), size=2)
    K.prim("cube", "gwl", NAVY(), None, loc=(0, y - .02, 3.25), scale=(8, .04, .14), size=2)
    for i in range(34):                                                  # the wave border
        x = -5.9 + .36 * i
        K.tube("gfr", [(x + .10 * math.sin(a), y - .065, 3.25 + .075 * math.cos(a) * (1 - a / 9)) for a in np.linspace(0, 6, 14)], .010, O.GOLD(), None)
    for x in (-2.7, 0, 2.7):
        K.prim("cube", "gwn", K.pbr("z_wn", (1, .85, .55), .5, emit=(1, .74, .36), es=.8), None, loc=(x, y - .02, 2.15), scale=(.42, .02, .62), size=2)
        K.prim("cylinder", "gwn", K.pbr("z_wn", (1, .85, .55), .5, emit=(1, .74, .36), es=.8), None, loc=(x, y - .02, 2.77), rot=(PI / 2, 0, 0), radius=.42, depth=.04, vertices=60)
        for q in (-.42, 0, .42):
            K.prim("cube", "gwn", WD(0), None, loc=(x + q, y - .06, 2.2), scale=(.022, .03, .68), size=2)
        for z in (1.5, 2.15, 2.77):
            K.prim("cube", "gwn", WD(0), None, loc=(x, y - .06, z), scale=(.45, .03, .022), size=2)


def plinth(loc=(0, 0, 0), h=.85, w=.34, m=None):
    K.prim("cube", "pli", m or CREAM(), None, loc=(loc[0], loc[1], h / 2), scale=(w * .82, w * .82, h / 2), size=2, bevel=.02)
    for z in (.05, h - .04):
        K.prim("cube", "pli", m or CREAM(), None, loc=(loc[0], loc[1], z), scale=(w, w, .045), size=2, bevel=.015)


class Xray:
    """The eight ton machine: a great ink blue ring with a copper mouth, two arms, a table that turns, three lamps. set(t, k)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("xry", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        nv, br = NAVY(), O.BRASS()
        K.prim("cube", "xry", nv, E, loc=(0, 0, .16), scale=(1.05, .50, .16), size=2, bevel=.05)
        for x in (-.86, .86):
            K.prim("cube", "xry", nv, E, loc=(x, .05, 1.0), scale=(.19, .36, .95), size=2, bevel=.06)
            for i in range(5):
                K.prim("cube", "xry", mat("z_vnt", (.006, .016, .045), .6), E, loc=(x, -.315, .60 + .09 * i), scale=(.12, .008, .018), size=2)
        K.prim("cube", "xry", nv, E, loc=(0, .05, 1.92), scale=(1.05, .36, .15), size=2, bevel=.05)
        V.lathe("xry", [(.20, 0), (.24, .02), (.12, .34), (.06, .42), (0, .42)], mat("z_cop", (.66, .25, .075), .18, coat=1.), E, n=60).location = (0, 0, 0)
        o = E.children[-1]
        o.rotation_euler, o.location = (0, PI / 2, 0), (-.68, -.05, 1.05)
        self.P = K.prim("cube", "xrp", K.pbr("z_pan", (.20, .55, .62), .2, emit=(.36, .85, 1), es=.5), E, loc=(.655, -.05, 1.05), scale=(.02, .26, .34), size=2, bevel=.01).data.materials[0]
        self.T = K.empty("xrt", (0, -.05, .32), E)
        K.prim("cylinder", "xry", br, self.T, loc=(0, 0, .16), radius=.05, depth=.34, vertices=40)
        K.prim("cylinder", "xry", br, self.T, loc=(0, 0, .345), radius=.24, depth=.035, vertices=80, bevel=.008)
        self.L = []
        for i in range(3):
            m = K.pbr("z_xl%d" % i, (.7, .4, .1), .3, emit=((1, .52, .10), (.36, .85, 1), (1, .30, .05))[i], es=0.)
            K.prim("uv_sphere", "xry", m, E, loc=(-.86 + .08 * (i - 1), -.32, 1.72), radius=.026, segments=24, ring_count=16)
            self.L.append(m)
        self.l = K.light("POINT", (.35, -.4, 1.05), 0, (.42, .84, 1), .2)
        self.l.parent = E

    def set(self, t, k=1.):
        self.T.rotation_euler.z = .8 * t
        ES(self.P, .3 + 1.0 * k)
        for i, m in enumerate(self.L):
            ES(m, 1.6 * (math.sin(5 * t + 2.1 * i) > 0) * max(.2, k))
        self.l.data.energy = 26 * k


# ---------------------------------------------------------------- the kitchen at night, the black sun
def kitchen(k=1., win=1.55, look="nav30"):
    """Our kitchen, late: tiles in ink blue and cream, honey lamp light."""
    mat("g_ktg", (.016, .062, .165), .16, coat=1.)
    mat("g_kti", (.66, .53, .33), .18, coat=1.)
    P.kitchen(k, win=win, look=look)
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "AREA" and o.data.color[1] > .95 and o.data.color[0] < .7:
            o.data.color = SKYL


class Sun:
    """The sun and the moon before it, a disc of radius r at loc (faces -y). set(d, t): d = -1 (moon left, far) .. 0 (dark) .. 1; the crown of light shows near 0."""

    def __init__(self, loc=(0, 30, 9), r=2.2):
        self.r, self.loc = r, loc
        E = self.E = K.empty("sun", loc)
        self.m = K.pbr("z_sun", (1, .8, .4), .5, emit=(1, .72, .28), es=3.)
        K.prim("cylinder", "sun", self.m, E, rot=(PI / 2, 0, 0), radius=r, depth=.02, vertices=120)
        self.M = K.prim("cylinder", "sun", K.pbr("z_blk", (.004, .008, .02), 1.), E, loc=(0, -.2, 0), rot=(PI / 2, 0, 0), radius=r * 1.035, depth=.02, vertices=120)
        n, k = 720, 5
        self.a, self.b = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
        self.R = []
        self.ln = 18
        for i in range(self.ln):
            x = i / (self.ln - 1)
            m = K.pbr("z_co%d" % i, (.9, .74, .46), 1., emit=(1, .86, .60), es=2.0 * (1 - x) ** 2 + .75, alpha=.45 * (1 - x) ** 2.2 + .045)
            self.R.append(K.mesh("cor", np.zeros((n * k, 3)), OK.grid(n, k), m, E))

    def set(self, d, t=0.):
        r = self.r
        self.M.location.x = 2.15 * r * d
        k = max(0., 1 - abs(d) / .03)
        a = self.a
        for i, o in enumerate(self.R):
            o.hide_render = k <= 0
            if k <= 0:
                continue
            x = i / (self.ln - 1)
            q = .60 * np.abs(np.cos(a + .35)) ** 3 + .32 * np.abs(np.cos(1.5 * a + .9)) ** 6 + .10 * np.sin(5 * a + .35 * i + .06 * t) + .06 * np.sin(13 * a - .5 * i - .05 * t) + .10 * np.abs(np.sin(31 * a + .15 * i)) ** 4
            R_ = r * (.99 + (.04 + 1.25 * x ** 1.5) * (.45 + 1.1 * q) * self.b * k)
            A.put(o, np.stack([R_ * np.sin(a), .05 + .02 * i + 0 * a, R_ * np.cos(a)], -1).reshape(-1, 3))


def bhand(par=None, loc=(0, 0, 0), s=1., m=None):
    """A forearm with an open hand, green bronze from the sea, .75 high: the arm grows up along +z, the palm looks to -y."""
    E = K.empty("bhd", loc, par)
    E.scale = (s,) * 3
    m = m or PAT(1)
    K.tube("bhd", [(0, 0, 0), (0, .01, .16), (0, 0, .34), (0, 0, .42)], .062, m, E, [1.15, 1.2, .85, .72])
    K.prim("uv_sphere", "bhd", m, E, loc=(0, 0, .50), scale=(.078, .036, .098), segments=40, ring_count=26)
    for i, (x, a, l) in enumerate(((-.055, -.16, .15), (-.020, -.05, .18), (.018, .05, .17), (.052, .17, .14))):
        P_ = [(x + math.sin(a) * l * q, -.012 - .05 * q * q, .56 + math.cos(a) * l * q) for q in (0, .35, .7, 1)]
        K.tube("bhd", P_, .019, m, E, [1.05, 1.1, .95, .7])
    K.tube("bhd", [(.055, -.01, .47), (.11, -.03, .52), (.14, -.045, .58)], .022, m, E, [1.1, 1.05, .75])
    return E


def sponge(loc=(0, 0, 0), s=.2, seed=0, par=None):
    """A sponge from the sea: a honey-coloured lump with holes."""
    o = K.prim("ico_sphere", "spg", K.pbr("z_spg%d" % (seed % 2), ((.72, .46, .13), (.60, .35, .09))[seed % 2], .95, bump=2., bscale=16), par, loc=loc, scale=(s, s * .9, s * .8), subdivisions=5)
    q = np.random.default_rng(seed)
    v = np.array([p.co for p in o.data.vertices])
    n = v / np.linalg.norm(v, axis=1)[:, None]
    r = 1 + .16 * np.sin(4 * n[:, 0] + seed) * np.cos(5 * n[:, 2]) + .10 * np.sin(9 * n[:, 1] + 2 * seed)
    for h in q.normal(size=(34, 3)):
        h /= np.linalg.norm(h)
        r -= .20 * np.exp(-((n - h) ** 2).sum(1) / .009)
    A.put(o, n * r[:, None])
    return o


def street(k=1., look="hon30", n=6, seed=2):
    """A street in Athens: warm paving, cream and ochre houses with blue shutters and balconies on both sides, washing lines, a gold evening."""
    air(look, k, (0, 3, 1.))
    q = random.Random(seed)
    for i in range(9):
        for j in range(18):
            K.prim("cube", "pav", K.pbr("z_pv%d" % ((i * 3 + j) % 3), ((.42, .32, .20), (.36, .26, .155), (.47, .37, .24))[(i * 3 + j) % 3], .85, bump=.6, bscale=9), None, loc=(-2.8 + .7 * i, -2.0 + .7 * j, -.05), scale=(.343, .343, .05), size=2, bevel=.012)
    C_ = (CREAM(), K.pbr("z_och", (.56, .33, .10), .9, bump=.3, bscale=9, col2=(.46, .25, .075), cscale=1.3), mat("z_hs3", (.60, .42, .25), .85))
    for s in (-1, 1):
        for i in range(n):
            y, h = -.6 + 2.0 * i, q.uniform(2.3, 3.7)
            K.prim("cube", "hou", C_[(i + (s > 0)) % 3], None, loc=(s * 3.9, y, h / 2), scale=(.95, .98, h / 2), size=2, bevel=.03)
            K.prim("cube", "hou", TERRA(), None, loc=(s * 3.9, y, h + .05), scale=(1.05, 1.02, .07), size=2, bevel=.03)
            for z in (1.0, 2.1):
                if z + .5 > h:
                    continue
                for d in (-.45, .45):
                    K.prim("cube", "hou", G.INK() if q.random() < .5 else K.pbr("z_wn", (1, .85, .55), .5, emit=(1, .74, .36), es=.8), None, loc=(s * 2.945, y + d, z), scale=(.02, .16, .27), size=2)
                    for e in (-1, 1):
                        K.prim("cube", "hou", NAVY(), None, loc=(s * 2.90, y + d + e * .24, z), rot=(0, 0, e * s * .5), scale=(.012, .085, .28), size=2, bevel=.004)
    for i in range(4):
        y = 2.2 + 2.1 * i
        K.tube("lin", [(-2.95, y, 2.75), (0, y, 2.52), (2.95, y, 2.75)], .008, CREAM(), None)
        for j in range(7):
            x = -2.0 + .66 * j
            K.prim("cube", "lin", (TERRA(), CREAM(), NAVY(), mat("z_dr2", (.62, .38, .08), .6))[(i + j) % 4], None, loc=(x, y, 2.33 + .012 * x * x), scale=(.15, .008, .20), size=2, bevel=.004)


def torch(par=None, loc=(0, 0, 0)):
    """A pocket torch that looks along -y. Returns (E, light)."""
    E = K.empty("tch", loc, par)
    K.prim("cylinder", "tch", TERRA(), E, loc=(0, .06, 0), rot=(PI / 2, 0, 0), radius=.030, depth=.20, vertices=40, bevel=.006)
    K.prim("cone", "tch", O.BRASS(), E, loc=(0, -.075, 0), rot=(PI / 2, 0, 0), radius1=.052, radius2=.030, depth=.07, vertices=40)
    K.prim("cylinder", "tch", K.pbr("z_tl", (1, .9, .6), .3, emit=(1, .80, .42), es=2.), E, loc=(0, -.112, 0), rot=(PI / 2, 0, 0), radius=.047, depth=.006, vertices=40)
    l = K.light("SPOT", (0, -.13, 0), 60, (1, .82, .50), .04, None, E, 40, .6)
    l.rotation_euler = (PI / 2, 0, 0)
    return E, l
