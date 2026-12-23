"""The north: a sea that moves, a fog that drifts, a dragon ship with a striped sail, turf houses and a camp fire."""
import math
import random

import bpy
import kit as K
import villa as V
import wood as O
from mathutils import Vector

seg, ease, lerp = K.seg, K.ease, K.lerp
PI = math.pi


def swell(x, y, t):
    """The height of the sea."""
    return .10 * math.sin(.9 * x + .5 * y + 1.1 * t) + .07 * math.sin(-.7 * x + 1.3 * y + 1.5 * t) + .035 * math.sin(2.6 * x + 1.1 * y - 2.0 * t) + .018 * math.sin(5.1 * x - 3.2 * y + 3. * t)


class Sea:
    """Water from the camera to the fog."""

    def __init__(self, col=(.02, .16, .20), x=14., y0=-5., y1=22., n=150, m=130, k=1.):
        w = K.pbr("nsea%.2f" % col[1], col, .12, coat=1., sss=.1, bump=.12, bscale=7)
        self.k, self.n, self.m = k, n, m
        self.P = [(lerp(-x, x, i / n) * (1 + .8 * (j / m)), lerp(y0, y1, (j / m) ** 1.7)) for j in range(m + 1) for i in range(n + 1)]
        self.o = K.mesh("sea", [(a, b, 0) for a, b in self.P], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], w)

    def move(self, t):
        co = []
        for x, y in self.P:
            co += (x, y, self.k * swell(x, y, t))
        self.o.data.vertices.foreach_set("co", co)
        self.o.data.update()


def north(k=1., sky=(.42, .52, .55), warm=(1, .74, .46)):
    """Cold morning light through fog, with a low sun behind it."""
    K.world(sky, .85 * k)
    K.light("SUN", (-5, 8, 3.0), 2.4 * k, warm, .10, (0, 0, 0))
    K.light("AREA", (-3.4, -3.6, 3.2), 130 * k, (1, .78, .52), 1.2, (0, 0, 1))
    K.light("AREA", (3.6, -2.6, 2.8), 85 * k, (.40, .72, 1), 1.5, (0, 0, 1))


class Fog:
    """Slow white banks, one behind the other."""

    def __init__(self, n=12, seed=1, y=(2., 14), col=(.78, .84, .86), al=.16, z=.55, es=.25):
        q = random.Random(seed)
        self.O = []
        for i in range(n):
            m = K.pbr("nfg", col, 1., alpha=al, emit=col, es=es)
            yy = lerp(y[0], y[1], i / n)
            o = K.prim("uv_sphere", "fg", m, None, loc=(q.uniform(-1, 1) * (3 + .6 * yy), yy, z + q.uniform(-.2, .5)), scale=(q.uniform(2.6, 5.) * (1 + .06 * yy), .8, q.uniform(.45, .9) * (1 + .05 * yy)), segments=56, ring_count=32)
            o.visible_shadow = False
            self.O.append((o, o.location.x, q.uniform(0, 6)))

    def move(self, t, v=.9):
        for o, x, p in self.O:
            o.location.x = x + v * math.sin(t * .22 + p)


def ship(par=None, sail=True, oars=5, shields=True, L=2.7):
    """A dragon ship, 2 L long, bow towards +x, deck at z = .12. Returns (E, sail mover, oars)."""
    E = K.empty("sh", (0, 0, 0), par)
    wd = [K.pbr("shw%d" % i, c, .5, bump=.35, bscale=9, coat=.25) for i, c in enumerate(((.34, .14, .05), (.24, .09, .035)))]
    go, rd = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("shr", (.74, .08, .05), .5, coat=.3)
    W = lambda s: .62 * max(0, 1 - abs(s) ** 2.4) ** .8                                  # noqa: E731
    G = lambda s: .46 + .95 * abs(s) ** 4                                                # noqa: E731
    B = lambda s: -.24 + 1.10 * abs(s) ** 5                                              # noqa: E731
    n, m = 80, 24

    def P(s, j, o=1.):
        return (s * L, W(s) * j * o, lerp(B(s), G(s), abs(j) ** 2.4))
    v = [P(2 * i / n - 1, 2 * j / m - 1) for j in range(m + 1) for i in range(n + 1)]
    h = K.mesh("h", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], wd[0], E)
    h.modifiers.new("t", "SOLIDIFY").thickness = .035
    for j in (-1, -.93, -.86, -.78, -.68, .68, .78, .86, .93, 1):
        K.tube("st", [P(2 * i / 40 - 1, j, 1.02) for i in range(41)], .028 if abs(j) == 1 else .014, wd[1], E)
    K.mesh("dk", [(x, y * W(x / L) * .86, .12) for x in [lerp(-L * .82, L * .82, i / 30) for i in range(31)] for y in (-1, 1)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(30)], wd[1], E)
    # the dragon
    N_ = [(L * .96, 0, 1.18), (L * 1.10, 0, 1.55), (L * 1.10, 0, 1.95), (L * 1.02, 0, 2.28), (L * 1.10, 0, 2.52), (L * 1.24, 0, 2.52)]
    K.tube("dr", N_, .115, wd[0], E, [1.2, 1.05, .95, .95, 1.1, 1.])
    H = K.empty("dh", (L * 1.25, 0, 2.53), E)
    K.prim("ico_sphere", "d", wd[0], H, loc=(.02, 0, .02), scale=(1.35, .85, .80), subdivisions=5, radius=.17)
    K.prim("ico_sphere", "d", wd[0], H, loc=(.24, 0, -.02), scale=(1.5, .75, .50), subdivisions=5, radius=.13)
    K.prim("ico_sphere", "d", wd[0], H, loc=(.18, 0, -.17), rot=(0, .25, 0), scale=(1.7, .65, .28), subdivisions=4, radius=.12)
    for q in (-1, 1):
        K.prim("uv_sphere", "d", K.pbr("eyw", (.95, .94, .90), .12, coat=1.), H, loc=(.08, q * .115, .09), scale=(.052, .030, .052))
        K.prim("uv_sphere", "d", K.pbr("5k", (.01, .01, .02), .04, coat=1.), H, loc=(.10, q * .138, .09), scale=(.024, .016, .028))
        K.tube("d", [(-.08, q * .08, .13), (-.20, q * .12, .25), (-.32, q * .10, .28)], .035, go, H, [1.2, .9, .2])
        for i in range(4):
            K.prim("cone", "d", K.pbr("eyw", (.95, .94, .90), .12, coat=1.), H, loc=(.18 + .06 * i, q * .055, -.095), rot=(PI, 0, 0), radius1=.018, radius2=.001, depth=.05, vertices=12)
    for i in range(9):
        k = i / 8
        p = Vector(N_[0]).lerp(Vector(N_[4]), k) + Vector((-.12 - .06 * math.sin(PI * k) + (.10 if k < .7 else 0) * math.sin(PI * k), 0, 0))
        K.prim("cone", "d", rd, E, loc=p, rot=(0, -1.3, 0), radius1=.055, radius2=.003, depth=.15, vertices=14)
    K.tube("tl", [(-L * .96, 0, 1.18), (-L * 1.10, 0, 1.6), (-L * 1.08, 0, 2.05), (-L * .94, 0, 2.16), (-L * .90, 0, 1.98), (-L * .99, 0, 1.90)], .10, wd[0], E, [1.2, 1.1, 1, .85, .6, .3])
    pal = ((.80, .12, .06), (.95, .66, .16), (.06, .40, .42), (.90, .86, .76))
    if shields:
        for q in (-1, 1):
            for i in range(9):
                s = -.60 + 1.2 * i / 8
                K.prim("cylinder", "sd", K.pbr("sld%d" % (i % 4), pal[i % 4], .5, coat=.3), E, loc=(s * L, q * (W(s) + .055), G(s) - .06), rot=(PI / 2, 0, 0), radius=.20, depth=.035, vertices=44, bevel=.008)
                K.prim("uv_sphere", "sd", go, E, loc=(s * L, q * (W(s) + .075), G(s) - .06), scale=(.055, .035, .055))
                K.prim("torus", "sd", K.pbr("vir", (.36, .38, .42), .35, 1., bump=.15, bscale=20), E, loc=(s * L, q * (W(s) + .07), G(s) - .06), rot=(PI / 2, 0, 0), major_radius=.195, minor_radius=.012, major_segments=44)
    K.tube("ma", [(0, 0, .1), (0, 0, 3.3)], .055, wd[1], E, [1.1, .8])
    mv = None
    if sail:
        K.tube("yd", [(0, -1.5, 3.05), (0, 1.5, 3.05)], .042, wd[1], E)
        a, b = K.pbr("sla", (.78, .09, .05), .9, bump=.15, bscale=30, sss=.2), K.pbr("slb", (.95, .88, .74), .9, bump=.15, bscale=30, sss=.2)
        nn, mm = 56, 24
        S = K.mesh("sl", [(0, 0, 0)] * ((nn + 1) * (mm + 1)), [(j * (nn + 1) + i, j * (nn + 1) + i + 1, (j + 1) * (nn + 1) + i + 1, (j + 1) * (nn + 1) + i) for j in range(mm) for i in range(nn)], a, E)
        S.data.materials.append(b)
        for i, p in enumerate(S.data.polygons):
            p.material_index = ((i % nn) // 7) % 2
        S.modifiers.new("t", "SOLIDIFY").thickness = .012

        def mv(t):
            for j in range(mm + 1):
                for i in range(nn + 1):
                    y, z = 2 * i / nn - 1, j / mm
                    bl = .55 * (1 - y * y) ** .6 * math.sin(PI * min(1, .12 + .88 * z)) ** .8
                    S.data.vertices[j * (nn + 1) + i].co = (.06 + bl * (1 + .10 * math.sin(t * 2.2 + z * 4)) + .02 * math.sin(t * 6 + y * 7 + z * 5), 1.42 * y * (1 - .06 * z), 3.03 - 1.95 * z + .10 * z * y * y)
            S.data.update()
        mv(0)
    OA = []
    for q in (-1, 1):
        for i in range(oars):
            s = -.50 + 1.0 * i / max(1, oars - 1)
            o = K.empty("oa", (s * L + .16, q * W(s), G(s) - .02), E)
            K.tube("o", [(0, -q * .35, .10), (0, q * 1.35, -.62)], .020, wd[1], o)
            K.prim("cube", "o", wd[1], o, loc=(0, q * 1.42, -.65), rot=(-q * .47, 0, 0), scale=(.05, .20, .010), size=2, bevel=.006)
            OA.append((o, q, i))

    def row(t, v=2.2):
        for o, q, i in OA:
            a = t * v
            o.rotation_euler = (q * .13 * math.sin(a), 0, q * .34 * math.cos(a))
    return E, mv, row


def horns(par, s=1., z=.36, wood=False):
    """What the opera thinks a helmet is."""
    E = K.empty("hr", (0, 0, z), par)
    E.scale = (s,) * 3
    m = K.pbr("hrn", (.92, .84, .66), .35, coat=.5, bump=.3, bscale=18)
    out = []
    for q in (-1, 1):
        H = K.empty("hq", (q * .22, 0, .08), E)
        K.tube("h", [(0, 0, 0), (q * .16, 0, .04), (q * .28, 0, .18), (q * .27, 0, .38)], .062, m, H, [1.1, 1., .75, .1])
        K.prim("torus", "h", K.pbr("gol", (1, .66, .22), .22, 1.), H, loc=(q * .02, 0, 0), rot=(0, PI / 2, 0), major_radius=.066, minor_radius=.014, major_segments=30)
        out.append(H)
    return E, out


def helmet(par=None, col=(.36, .38, .42), s=1.):
    E = K.empty("hm", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("vh", [(.262, 0), (.255, .08), (.20, .18), (.10, .25), (0, .28)], K.pbr("hmt%.2f%.2f" % col[:2], col, .30, 1., bump=.15, bscale=20), E, n=56)
    K.prim("torus", "vh", K.pbr("vbz", (.80, .42, .14), .35, 1.), E, loc=(0, 0, .015), scale=(1, 1, 1.8), major_radius=.258, minor_radius=.017, major_segments=50)
    return E


def turf(loc=(0, 0, 0), rot=0., s=1., seed=1):
    """A house with a lawn on its roof."""
    E = K.empty("tf", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    g, so, wd = K.pbr("tfg", (.20, .42, .08), 1., bump=1., bscale=26, col2=(.12, .28, .05), cscale=4.), K.pbr("tfs", (.16, .09, .04), 1., bump=.9, bscale=12), K.pbr("shw0", (.34, .14, .05), .5, bump=.35, bscale=9, coat=.25)
    n, m = 40, 24
    v = []
    for j in range(m + 1):
        x = 2 * j / m - 1
        for i in range(n + 1):
            a = PI * i / n
            e = 1 - .10 * abs(x) ** 6
            v.append((x * 1.5, -.95 * math.cos(a) * e * (1 + .05 * K.fbm(x * 3 + seed, a * 3, 0, 3)), 1.25 * math.sin(a) ** .75 * e + .07 * K.fbm(x * 4, a * 4, seed, 3)))
    K.mesh("t", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], g, E)
    for q in (-1, 1):
        K.mesh("t", [(q * 1.42, 0, 0)] + [(q * 1.42, -.92 * math.cos(PI * i / 30), 1.2 * max(0, math.sin(PI * i / 30)) ** .75) for i in range(31)], [(0, i + 1, i + 2) for i in range(30)], so, E, smooth=False)
    K.prim("cube", "t", wd, E, loc=(-.35, -.93, .42), scale=(.30, .10, .44), size=2, bevel=.02)                  # the door
    K.prim("cube", "t", K.pbr("wdg", (1, .6, .2), .5, emit=(1, .50, .12), es=2.2), E, loc=(-.35, -1.035, .40), scale=(.20, .01, .34), size=2)
    K.prim("cube", "t", wd, E, loc=(-.27, -1.045, .40), scale=(.13, .012, .35), size=2, bevel=.01)
    q = random.Random(seed)
    for i in range(16):
        c = q.choice(((1, .85, .2), (.95, .92, .88), (.80, .40, .85)))
        x, a = q.uniform(-1.2, 1.2), q.uniform(.7, 2.0)
        K.prim("ico_sphere", "t", K.pbr("flw%.2f" % c[1], c, .8), E, loc=(x, -.97 * math.cos(a), 1.28 * math.sin(a) ** .75), subdivisions=2, radius=.032)
    return E


def fire(loc=(0, 0, 0), s=1., power=90):
    """A camp fire. Returns burn(t)."""
    wd = K.pbr("shw1", (.24, .09, .035), .5, bump=.35, bscale=9, coat=.25)
    E = K.empty("fi", loc)
    E.scale = (s,) * 3
    for i in range(6):
        a = i * PI / 3
        K.tube("l", [(.34 * math.cos(a), .34 * math.sin(a), .05), (-.05 * math.cos(a), -.05 * math.sin(a), .24)], .05, wd, E)
        K.prim("ico_sphere", "l", K.pbr("rkf", (.30, .28, .28), .9, bump=.8, bscale=8), E, loc=(.52 * math.cos(a + .5), .52 * math.sin(a + .5), .06), scale=(1.2, 1, .8), subdivisions=3, radius=.12)
    F = []
    for i, (c, r, h) in enumerate((((1, .22, .03), .20, .80), ((1, .42, .05), .15, .64), ((1, .75, .22), .09, .44))):
        for k in range(3):
            F.append((K.prim("cone", "f", K.pbr("ffl%d" % i, c, .6, emit=c, es=(.8, 1.0, 1.7)[i]), E, loc=(.09 * math.cos(k * 2.1 + i), .09 * math.sin(k * 2.1 + i), .12 + h / 2), radius1=r, radius2=.004, depth=h, vertices=24), h, i * 3 + k))
    L = K.light("POINT", (loc[0], loc[1] - .1, loc[2] + .8 * s), power, (1, .45, .14), .25)

    def burn(t):
        for o, h, i in F:
            k = 1 + .22 * math.sin(t * 9 + i * 1.7) + .10 * math.sin(t * 17 + i)
            o.scale = (1.1 - .1 * k, 1.1 - .1 * k, k)
            o.location.z = .10 + h * k / 2
            o.rotation_euler = (.12 * math.sin(t * 5 + i), .14 * math.sin(t * 6 + i * 2), 0)
        L.data.energy = power * (1 + .12 * math.sin(t * 11) + .08 * math.sin(t * 23))
    return burn


def shore(seed=1., col=(.16, .32, .08), y0=1.2):
    """Grass that runs down to the water: high in front, sea behind y0. Returns h(x, y)."""
    def h(x, y):
        return .10 * K.fbm(x * .5, y * .5, seed, 3) * ease(seg(math.hypot(x, y), 1.5, 5)) - 1.3 * ease(seg(y, y0 + 3.2 + .5 * math.sin(x * .6 + seed), y0 + 6.))
    n = 110
    v = [(lerp(-13, 13, i / n), lerp(-6, 9, j / n)) for j in range(n + 1) for i in range(n + 1)]
    K.mesh("gr", [(x, y, h(x, y)) for x, y in v], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], K.pbr("shg%.1f" % seed, col, 1., bump=.8, bscale=16, col2=tuple(.62 * c for c in col), cscale=.9))
    q = random.Random(int(seed * 7))
    for i in range(26):
        x, y = q.uniform(-7, 7), q.uniform(1.6, 5)
        K.prim("ico_sphere", "rk", K.pbr("rkf", (.30, .28, .28), .9, bump=.8, bscale=8), None, loc=(x, y, h(x, y) + .03), scale=(1.3, 1, .7), subdivisions=3, radius=q.uniform(.06, .20))
    return h


def boat(par=None):
    """A small rowing boat for two."""
    E = K.empty("bt", (0, 0, 0), par)
    wd = [K.pbr("btw%d" % i, c, .5, bump=.3, bscale=9, coat=.3) for i, c in enumerate(((.05, .36, .38), (.86, .80, .66), (.42, .17, .06)))]
    n, m, L = 60, 20, 1.55
    W = lambda s: .52 * max(0, 1 - max(0, s) ** 2.6 - .25 * max(0, -s) ** 3)             # noqa: E731
    v = [((2 * i / n - 1) * L, W(2 * i / n - 1) * (2 * j / m - 1), lerp(-.18 + .30 * max(0, 2 * i / n - 1) ** 4, .30 + .16 * (2 * i / n - 1) ** 2, abs(2 * j / m - 1) ** 2.2)) for j in range(m + 1) for i in range(n + 1)]
    o = K.mesh("b", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], wd[0], E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .03
    for j in (-1, 1):
        K.tube("b", [((2 * i / 30 - 1) * L, j * W(2 * i / 30 - 1), .31 + .16 * (2 * i / 30 - 1) ** 2) for i in range(31)], .030, wd[1], E)
    K.prim("cube", "b", wd[0], E, loc=(-L, 0, .14), scale=(.02, .37, .30), size=2)
    for x in (-.75, .25):
        K.prim("cube", "b", wd[2], E, loc=(x, 0, .13), scale=(.14, .46, .02), size=2)
    return E
