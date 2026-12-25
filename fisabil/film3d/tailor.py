"""The kit of film 54: two tailors look for the seam in an animal that a museum scholar of 1799 took for a trick, the platypus.

Look: everything is made of cloth: patchwork hills with running stitches, rivers of thread, a button for a moon, towers of spools, needles like masts; a shop with walls full of cloth rolls.
"""
import math
import random

try:
    import bpy
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    import godwit as P
    import club
    from mathutils import Matrix, Vector
    from milky import BRAS, IVOR, OLIV, STEEL
    from milpa import glow
    from post import CREAM, INK, LEATHER, hb
    from rogue import ball, cyl, lerp, ring
    from strata import Eyes, _dye
    from taxi import MUST, PETR
    A.SKY.update({
        "day54": ((.095, .092, .058), [(0, (.12, .11, .045)), (.27, (.96, .74, .38)), (.5, (.36, .54, .40)), (1, (.030, .23, .22))], (4, -5, 7), 2.6, (1, .90, .68)),
        "eve54": ((.075, .056, .036), [(0, (.10, .055, .022)), (.27, (.92, .44, .11)), (.5, (.36, .29, .13)), (1, (.022, .095, .085))], (-5, -4, 4), 2.4, (1, .80, .50)),
        "shop54": ((.092, .070, .044), [(0, (.050, .032, .016)), (.4, (.32, .20, .085)), (1, (.080, .065, .040))], (-3, -4, 7), 2.1, (1, .85, .60)),
        "muse54": ((.070, .068, .048), [(0, (.034, .032, .018)), (.4, (.17, .18, .10)), (1, (.040, .070, .054))], (3, -4, 7), 2.1, (1, .87, .64)),
        "rivr54": ((.042, .062, .048), [(0, (.016, .040, .026)), (.35, (.085, .21, .13)), (.6, (.12, .30, .19)), (1, (.26, .46, .27))], (1, -3, 8), 1.9, (.86, 1, .74)),
        "nite54": ((.026, .034, .034), [(0, (.012, .018, .016)), (.3, (.040, .085, .072)), (1, (.006, .016, .022))], (-4, -4, 6), 1.5, (.86, .96, .78)),
        "dino54": ((.085, .066, .040), [(0, (.12, .070, .025)), (.27, (.98, .60, .19)), (.5, (.50, .42, .19)), (1, (.045, .16, .13))], (-5, -4, 5), 2.6, (1, .84, .54))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- cloth
FC = ((.50, .115, .030), (.66, .39, .055), (.045, .17, .145), (.19, .24, .050), (.70, .57, .34), (.30, .145, .050), (.085, .28, .17), (.60, .24, .055))


def FELT(i=0):
    """Felt in eight colours: 0 rust, 1 mustard, 2 petrol, 3 olive, 4 cream, 5 brown, 6 bottle green, 7 orange-brown."""
    c = FC[i % 8]
    return K.pbr("h_flt%d" % (i % 8), c, .97, bump=1.1, bscale=70, col2=tuple(q * 1.25 for q in c), cscale=9)


def THR(i=0):
    c = FC[i % 8]
    return K.pbr("h_thr%d" % (i % 8), c, .55, coat=.25, bump=.8, bscale=90)


def FUR():
    return K.pbr("h_fur", (.20, .105, .040), .92, bump=1.4, bscale=46, col2=(.29, .16, .060), cscale=4)


def PAPER():
    return K.pbr("h_ppr", (.74, .62, .40), .9, bump=.25, bscale=30)


def stitches(paths, m=None, L=.13, gap=.09, w=.016, h=.012, par=None):
    """Running stitches along lines of points: one mesh of little cushions."""
    v, f = [], []
    for p in paths:
        p = [Vector(q) for q in p]
        d = [0]
        for a, b in zip(p, p[1:]):
            d.append(d[-1] + (b - a).length)

        def at(s):
            s = min(max(s, 0), d[-1])
            for i in range(len(p) - 1):
                if s <= d[i + 1]:
                    return p[i].lerp(p[i + 1], (s - d[i]) / max(1e-6, d[i + 1] - d[i]))
            return p[-1]
        s = gap / 2
        while s + L <= d[-1] + .01:
            a, b = at(s), at(s + L)
            t = (b - a).normalized()
            n = t.cross(Vector((0, 0, 1)))
            n = (n if n.length > .05 else t.cross(Vector((0, 1, 0)))).normalized() * w
            u = n.cross(t).normalized() * h
            if u.z < 0:
                u = -u
            k = len(v)
            c = (a + b) / 2
            v += [a, c + n, b, c - n, a.lerp(b, .25) + u, a.lerp(b, .75) + u]
            f += [(k, k + 1, k + 4), (k + 1, k + 5, k + 4), (k + 1, k + 2, k + 5), (k + 2, k + 3, k + 5), (k + 3, k + 4, k + 5), (k + 3, k, k + 4)]
            s += L + gap
    return K.mesh("sti", v, f, m or THR(4), par) if v else None


def patch(z=0., seed=1, y=(.8, 26), x=(-15, 15), amp=.35, cell=2.2, flat=8., cols=(1, 3, 0, 6, 4, 7, 5, 2), seams=True):
    """Hills of patchwork: a quilt over the land, every patch puffed up, stitched along the seams. Nearly flat before y = flat. Returns h(x, y)."""
    n, k = 170, 140
    X, Y = np.meshgrid(np.linspace(*x, n), np.linspace(*y, k))

    def h(a, b):
        f = np.clip((b - flat + 2) / 5, .06, 1.8)
        q = np.abs(np.sin(PI * a / cell)) * np.abs(np.sin(PI * b / cell))
        return z + amp * f * (np.sin(.42 * a + .30 * b + seed) + .6 * np.sin(.9 * a - .45 * b + 2 * seed)) + .10 * np.sqrt(q) - .05
    o = K.mesh("ptc", np.stack([X, Y, h(X, Y)], -1).reshape(-1, 3), OK.grid(n, k), FELT(cols[0]), None)
    for c in cols[1:]:
        o.data.materials.append(FELT(c))
    r = random.Random(seed)
    tb = {}
    for p in o.data.polygons:
        c = p.center
        q = (math.floor(c.x / cell), math.floor(c.y / cell))
        if q not in tb:
            nb = {tb.get((q[0] + a, q[1] + b)) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))}
            tb[q] = r.choice([i for i in range(len(cols)) if i not in nb])
        p.material_index = tb[q]
    if seams:
        L = []
        y1 = min(y[1], 17)
        for i in range(math.ceil(x[0] / cell), math.floor(x[1] / cell) + 1):
            L.append([(i * cell, b, h(i * cell, b) + .035) for b in np.arange(max(y[0], 1.6), y1, .30)])
        for i in range(math.ceil(max(y[0], 1.6) / cell), math.floor(y1 / cell) + 1):
            L.append([(a, i * cell, h(a, i * cell) + .035) for a in np.arange(max(x[0], -9), min(x[1], 9), .30)])
        stitches(L, THR(4), .15, .11, .020, .016)
    return h


def spool(par=None, loc=(0, 0, 0), s=1., i=0, rot=(0, 0, 0)):
    """A wooden spool full of thread, 1 high."""
    E = K.empty("spo", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    for z in (0, .88):
        V.lathe("spo", [(0, z), (.33, z), (.35, z + .02), (.35, z + .09), (.31, z + .12), (0, z + .12)], O.WOOD(0), E, n=50)
    V.lathe("spt", [(.265 + .018 * math.cos(14 * PI * q) + .03 * math.sin(PI * q), .11 + .78 * q) for q in np.linspace(0, 1, 64)], THR(i), E, n=50)
    return E


def needle(par=None, loc=(0, 0, 0), L=1., rot=(0, 0, 0)):
    """A sewing needle, point down at the origin, the eye on top."""
    E = K.empty("ndl", loc, par)
    E.rotation_euler = rot
    K.tube("ndl", [(0, 0, 0), (0, 0, .06 * L), (0, 0, .5 * L), (0, 0, .92 * L)], .018 * L ** .6, STEEL(), E, [.05, .7, 1, 1])
    o = ring(STEEL(), E, (0, 0, .965 * L), .030 * L ** .7, .010 * L ** .6, (PI / 2, 0, 0))
    o.scale.y = 1.7
    return E


def pin(par=None, loc=(0, 0, 0), i=0, rot=(0, 0, 0), s=1.):
    E = K.empty("pin", loc, par)
    E.rotation_euler, E.scale = rot, (s,) * 3
    cyl(STEEL(), E, (0, 0, .09), .006, .18, n=12)
    ball(K.pbr("h_pin%d" % (i % 8), FC[i % 8], .15, coat=1.), E, (0, 0, .19), .028)
    return E


def button(par=None, loc=(0, 0, 0), r=.2, i=1, rot=(PI / 2, 0, 0), holes=4, m=None):
    """A round button with a rim; its face looks along +z before rot (default: at us)."""
    E = K.empty("btn", loc, par)
    E.rotation_euler, E.scale = rot, (r,) * 3
    m = m or K.pbr("h_btn%d" % (i % 8), FC[i % 8], .22, coat=1.)
    V.lathe("btn", [(0, -.08), (.86, -.08), (1, .0), (1, .10), (.93, .16), (.80, .13), (.70, .06), (0, .05)], m, E, n=80)
    for k in range(holes):
        a = PI / 4 + 2 * PI * k / holes
        cyl(INK(), E, (.27 * math.cos(a), .27 * math.sin(a), .055), .105, .02, n=30)
    for q in ((-1, 1) if holes == 4 else ()):
        K.tube("btt", [(-.19, q * .19, .07), (0, q * .19, .13), (.19, q * .19, .07)], .045, THR(4), E)
    return E


def cushion(par=None, loc=(0, 0, 0), s=1., seed=1, n=12):
    """A pin cushion like a tomato."""
    E = K.empty("csh", loc, par)
    E.scale = (s,) * 3
    a, v = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 20))
    r_ = .30 * np.sin(PI * v) ** .7 * (1 - .10 * np.abs(np.cos(4 * a)) ** 6)
    K.mesh("csh", np.stack([r_ * np.cos(a), r_ * np.sin(a), .19 - .19 * np.cos(PI * v)], -1).reshape(-1, 3), OK.grid(60, 20), FELT(0), E)
    for k in range(6):
        b = 2 * PI * k / 6
        ball(FELT(3), E, (.07 * math.cos(b), .07 * math.sin(b), .375), (.075, .035, .012)).rotation_euler = (0, .15, b)
    r = random.Random(seed)
    for k in range(n):
        b, c = r.uniform(0, 2 * PI), r.uniform(.25, 1.05)
        d = Vector((math.cos(b) * math.sin(c), math.sin(b) * math.sin(c), math.cos(c)))
        pin(E, Vector((0, 0, .19)) + .22 * d, k, tuple(Vector((0, 0, 1)).rotation_difference(d).to_euler()), .9)
    return E


class Sciss:
    """Tailor's scissors, about 1.1 long, points up (+z), flat towards us: put(loc, rot, s, open 0..1)."""

    def __init__(self, par=None, i=0):
        E = self.E = K.empty("sci", (0, 0, 0), par)
        self.B = []
        for q in (-1, 1):
            e = K.empty("scb", (0, q * .012, 0), E)
            o = K.mesh("scb", [(-q * .02, 0, -.10), (q * .055, 0, -.08), (q * .070, 0, .05), (q * .045, 0, .40), (0, 0, .66), (-q * .012, 0, .30)], [(0, 1, 2, 3, 4, 5)], STEEL(), e, smooth=False)
            o.modifiers.new("s", "SOLIDIFY").thickness = .018
            K.tube("sch", [(q * .018, 0, -.06), (-q * .05, 0, -.17), (-q * .10, 0, -.24)], .030, THR(i), e)
            g = ring(THR(i), e, (-q * .145, 0, -.36), .105, .030, (PI / 2, 0, 0))
            g.scale.y = 1.30
            self.B.append((q, e))
        cyl(BRAS(), E, (0, -.03, 0), .032, .03, (PI / 2, 0, 0), n=30)

    def put(self, loc=(0, 0, 0), rot=(0, 0, 0), s=1., op=.4):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (s,) * 3
        for q, e in self.B:
            e.rotation_euler = (0, q * (.06 + .50 * op), 0)


def ribbon(name, pts, w=.10, m=None, par=None, up=(0, 0, 1), ticks=True):
    """A tape measure along points; its width lies across. Returns the mesh object (move it with A.put)."""
    p = [Vector(q) for q in pts]
    v = []
    for i, q in enumerate(p):
        d = (p[min(len(p) - 1, i + 1)] - p[max(0, i - 1)]).normalized()
        n = d.cross(Vector(up)).normalized() * w / 2
        v += [q - n, q + n]
    o = K.mesh(name, v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(p) - 1)], m or THR(1), par)
    o.modifiers.new("s", "SOLIDIFY").thickness = .010
    if ticks:
        tv, tf = [], []
        for i in range(1, len(p) - 1):
            a, b = Vector(v[2 * i]), Vector(v[2 * i + 1])
            d = (p[i + 1] - p[i - 1]).normalized() * .008
            c = a.lerp(b, .75 if i % 5 == 0 else .4)
            u = (b - a).cross(d).normalized() * .012
            if u.dot(Vector(up)) < 0:
                u = -u
            k = len(tv)
            tv += [a - d + u, a + d + u, c + d + u, c - d + u]
            tf += [(k, k + 1, k + 2, k + 3)]
        K.mesh(name, tv, tf, INK(), par, smooth=False)
    return o


# ---------------------------------------------------------------- the shop
def shop(kind=0, y=8., seed=1, floor=True):
    """The far wall of the shop: 0 rolls of cloth in pigeon holes, 1 shelves of spools, 2 drawers with buttons, 3 paper patterns on threads, 4 curtains and a round window, 5 quilts on a line."""
    r = random.Random(seed + 7 * kind)
    if floor:
        hb(K.pbr("h_flr", (.24, .125, .048), .45, bump=.3, bscale=9, coat=.35, col2=(.31, .17, .065), cscale=1.4), None, (0, y / 2, -.06), (9, y / 2 + .1, .05), bevel=0)
        for i in range(13):
            hb(INK(), None, (-6 + 1. * i, y / 2, -.0085), (.006, y / 2, .002), bevel=0)
    w = K.pbr("h_wl%d" % kind, ((.15, .075, .030), (.055, .115, .085), (.24, .125, .045), (.20, .175, .070), (.20, .21, .10), (.27, .17, .070))[kind], .9, bump=.4, bscale=40)
    hb(w, None, (0, y + .1, 2.8), (9, .08, 3.0), bevel=0)
    hb(O.WOOD(1), None, (0, y, .12), (9, .06, .14), bevel=.02)
    if kind == 0:
        for z in (.55, 1.35, 2.15, 2.95, 3.75):
            hb(O.WOOD(1), None, (0, y - .30, z - .08), (7, .34, .03), bevel=.006)
            for i in range(13):
                x = -5.4 + .90 * i + .1
                if z == .55:
                    hb(O.WOOD(2), None, (x - .45, y - .30, 2.1), (.025, .33, 1.7), bevel=.005)
                n_ = r.choice((3, 3, 2))
                for k in range(n_):
                    c = r.randrange(8)
                    p = (x - .20 + .20 * (k % 3) if n_ == 3 else x - .13 + .26 * k, y - .28, z + .11 + (.17 if k == 1 and n_ == 3 else 0))
                    cyl(FELT(c), None, p, .115 if n_ == 3 else .125, .56, (PI / 2, 0, 0), n=30)
                    cyl(IVOR(), None, (p[0], y - .57, p[2]), .035, .02, (PI / 2, 0, 0), n=20)
                    ring(FELT(c + 4), None, (p[0], y - .565, p[2]), .078, .006, (PI / 2, 0, 0))
    elif kind == 1:
        for z in (.45, 1.15, 1.85, 2.55, 3.25, 3.95):
            hb(O.WOOD(1), None, (0, y - .24, z), (7, .26, .028), bevel=.006)
            for i in range(24):
                if r.random() > .10:
                    spool(None, (-5.3 + .46 * i + r.uniform(-.03, .03), y - .24, z + .03), r.uniform(.44, .56), r.randrange(8))
    elif kind == 2:
        for j in range(6):
            for i in range(12):
                x, z = -5.2 + .95 * i, .42 + .62 * j
                hb(O.WOOD((i + j) % 2 + 1), None, (x, y - .12, z), (.45, .14, .28), bevel=.02)
                button(None, (x, y - .28, z), .13, r.randrange(8))
    elif kind == 3:
        for i in range(9):
            x = -5 + 1.25 * i
            K.tube("pth", [(x, y - .15, 5.4), (x, y - .20, 3.4 - .2 * (i % 3))], .007, INK(), None)
            z = 3.3 - .2 * (i % 3)
            pts = ([(-.40, 0), (-.12, .06), (.12, .06), (.40, 0), (.48, -.40), (.30, -.46), (.34, -1.4), (-.34, -1.4), (-.30, -.46), (-.48, -.40)],
                   [(-.30, 0), (.30, 0), (.38, -.6), (.42, -1.9), (.06, -1.9), (0, -.8), (-.06, -1.9), (-.42, -1.9), (-.38, -.6)],
                   [(-.12, 0), (.12, 0), (.50, -1.3), (.30, -1.42), (0, -1.46), (-.30, -1.42), (-.50, -1.3)])[i % 3]
            o = K.mesh("ptp", [(x + a, y - .20, z + b) for a, b in pts], [tuple(range(len(pts)))], (PAPER(), FELT(4), PAPER())[i % 3], None, smooth=False)
            o.modifiers.new("s", "SOLIDIFY").thickness = .010
            stitches([[(x + .86 * a, y - .222, z - .04 + .90 * b) for a, b in pts + pts[:1]]], THR((0, 2, 5)[i % 3]), .08, .06, .010, .008)
    elif kind == 4:
        cyl(glow("h_win", (.98, .82, .42), .85), None, (0, y + .0, 2.35), 1.02, .04, (PI / 2, 0, 0), n=70)
        ring(O.WOOD(1), None, (0, y - .03, 2.35), 1.06, .085, (PI / 2, 0, 0))
        for a in (.5, 1.55, 2.6):
            K.tube("wbr", [(1.02 * math.cos(a), y - .05, 2.35 + 1.02 * math.sin(a)), (-1.02 * math.cos(a), y - .05, 2.35 - 1.02 * math.sin(a))], .026, O.WOOD(1), None)
        n, m = 90, 16
        for q in (-1, 1):
            u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
            wd = 1.7 - .75 * np.sin(PI * np.clip(v * 1.25, 0, 1)) ** 1.5
            K.mesh("crt", np.stack([q * (1.15 + .15 * np.sin(PI * v) + wd * u), y - .30 + .09 * np.sin(38 * u), 4.6 - 4.5 * v], -1).reshape(-1, 3), OK.grid(n, m), FELT(0), None).modifiers.new("s", "SOLIDIFY").thickness = .02
            for k in range(4):
                x = q * (3.35 + .85 * k)
                hb(FELT((6, 1, 2, 7)[k]), None, (x, y - .02, 2.2), (.36, .02, 1.5), bevel=.01)
                button(None, (x, y - .06, 2.9), .12, 4)
    else:
        K.tube("qln", [(-6, y - .3, 4.05), (0, y - .3, 3.85), (6, y - .3, 4.05)], .016, IVOR(), None)
        for i in range(5):
            x = -4.7 + 2.35 * i
            for a in range(4):
                for b in range(5):
                    hb(FELT(r.randrange(8)), None, (x - .75 + .50 * a, y - .30, 3.62 - .56 * b), (.245, .035, .275), bevel=.035)
            stitches([[(x - .5 + .5 * a, y - .345, 3.88 - .1 * k) for k in range(28)] for a in range(3)] + [[(x - 1 + .1 * k, y - .345, 3.34 - .56 * b) for k in range(21)] for b in range(4)], THR(4), .08, .06, .011, .010)


def bench(x=0., y=5.4, w=1.2, d=.5, h=.72, i=2):
    """The tailor's table: thick wood, a felt cover, two drawers."""
    hb(O.WOOD(1), None, (x, y, h - .05), (w, d, .05), bevel=.012)
    hb(FELT(i), None, (x, y, h + .006), (w - .06, d - .06, .010), bevel=.004)
    for a in (-1, 1):
        for b in (-1, 1):
            cyl(O.WOOD(2), None, (x + a * (w - .12), y + b * (d - .10), h / 2 - .05), .045, h - .1)
    hb(O.WOOD(2), None, (x, y - d + .03, h - .17), (w - .15, .02, .08), bevel=.01)
    for q in (-1, 1):
        button(None, (x + q * w * .4, y - d - .0, h - .17), .045, 1)
    return h + .016


class Mach:
    """The sewing machine, .75 high: black with brass, a wheel, a needle that runs. put(t, loc, rot, s, run)."""

    def __init__(self, par=None):
        E = self.E = K.empty("mch", (0, 0, 0), par)
        bk = K.pbr("f_blk", (.030, .028, .020), .25, coat=1.)
        hb(O.WOOD(1), E, (0, 0, .05), (.52, .22, .05), bevel=.015)
        hb(bk, E, (0, 0, .12), (.47, .18, .025), bevel=.015)
        K.tube("mca", [(.30, 0, .12), (.31, 0, .35), (.27, 0, .55), (.12, 0, .62), (-.16, 0, .62), (-.30, 0, .58), (-.32, 0, .40)], .085, bk, E, [1.2, 1, 1, .95, .9, .95, .75])
        for x in (-.10, .06, .20):
            ring(BRAS(), E, (x, 0, .62), .083, .007, (0, PI / 2, 0))
        W_ = self.W = K.empty("mcw", (.44, 0, .50), E)
        ring(bk, W_, (0, 0, 0), .15, .024, (0, PI / 2, 0))
        for k in range(3):
            hb(BRAS(), W_, (0, 0, 0), (.010, .012, .14), (PI * k / 3, 0, 0), bevel=0)
        cyl(BRAS(), W_, (0, 0, 0), .035, .10, (0, PI / 2, 0), n=24)
        self.N = K.empty("mcn", (-.32, 0, .30), E)
        cyl(STEEL(), self.N, (0, 0, 0), .011, .22, n=16)
        ring(STEEL(), self.N, (0, 0, -.10), .022, .007, (PI / 2, 0, 0))
        spool(E, (.05, 0, .69), .17, 0)
        self.th = K.tube("mth", [(.05, -.04, .78), (-.15, -.06, .76), (-.33, -.07, .55), (-.32, -.02, .22)], .005, THR(0), E)

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., run=1.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        self.W.rotation_euler = (14 * t * run, 0, 0)
        self.N.location.z = .30 + .055 * math.sin(28 * t) * (run > 0)


# ---------------------------------------------------------------- the two tailors
def thimble(par=None, loc=(0, 0, 0), s=1.):
    """A brass thimble as a hat, about .35 high."""
    E = K.empty("thb", loc, par)
    E.scale = (s,) * 3
    V.lathe("thb", [(.265, 0), (.280, .015), (.265, .035), (.248, .045), (.225, .25), (.19, .31), (.10, .335), (0, .34)], BRAS(), E, n=80)
    for j in range(5):
        for i in range(20):
            a = 2 * PI * (i + .5 * (j % 2)) / 20
            r = lerp(.244, .222, j / 4)
            ball(INK(), E, (r * math.cos(a), r * math.sin(a), .085 + .042 * j), .0085)
    return E


def burghi():
    """Burghi the tailor: a thimble for a hat, a tape measure round his neck, a waistcoat of patches with pins. Returns (robot, the thimble)."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    TH = thimble(H_, (0, 0, .225), .95)
    n, j = 14, 10
    for q in (-1, 1):
        a, v = np.meshgrid(np.linspace(-PI / 2 + q * .30, -PI / 2 + q * 1.55, n), np.linspace(0, 1, j))
        z_ = -.13 + .33 * v
        r = np.sqrt(np.maximum(.004, .287 ** 2 - z_ ** 2)) + .006
        o = K.mesh("wst", np.stack([r * np.cos(a), r * np.sin(a), z_], -1).reshape(-1, 3), OK.grid(n, j), FELT(1 if q < 0 else 0), B)
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
        e = -PI / 2 + q * .34
        stitches([[((math.sqrt(max(.004, .287 ** 2 - z * z)) + .020) * math.cos(e), (math.sqrt(max(.004, .287 ** 2 - z * z)) + .020) * math.sin(e), z) for z in np.linspace(-.12, .19, 9)]], THR(4), .045, .03, .008, .006, B)
    for q in (-1, 1):
        K.tube("tpm", [(0, .21, .245), (q * .17, .10, .245), (q * .19, -.13, .19), (q * .15, -.255, .08), (q * .15, -.30, -.08), (q * .145, -.30, -.17)], .022, THR(1), B)
    return b, TH


def ziad(loc=(0, 0, 0), rot=0., hat=True):
    """Ziad the tailor: a rust-red coat, petrol trousers, an olive scarf, a round patchwork cap with a needle in it."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.36, .095, .030), (.27, .068, .022)), ("z_o25", (.045, .125, .110), (.030, .090, .080)), ("v_scf", (.62, .42, .085), (.48, .30, .060))))
    if hat:
        bpy.context.view_layer.update()
        E = K.empty("zsc", (0, 0, 0))
        C_ = K.empty("zcp", (0, .005, .262), E)
        C_.rotation_euler, C_.scale = (-.06, .05, 0), (.98,) * 3
        for k in range(6):
            a, v = np.meshgrid(np.linspace(2 * PI * k / 6, 2 * PI * (k + 1) / 6, 9), np.linspace(0, 1, 7))
            r_ = np.interp(v, [0, .35, .75, 1], [.168, .185, .125, 0])
            K.mesh("zcp", np.stack([r_ * np.cos(a), r_ * np.sin(a), np.interp(v, [0, .35, .75, 1], [0, .075, .125, .135])], -1).reshape(-1, 3), OK.grid(9, 7), FELT((1, 2, 4, 1, 6, 4)[k]), C_)
        V.lathe("zcb", [(.166, -.012), (.176, -.010), (.178, .028), (.170, .032)], FELT(2), C_, n=60)
        needle(C_, (.10, -.13, .02), .20, (.2, .5, 0))
        ball(FELT(0), C_, (0, 0, .14), .022)
        club.S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.480)))
    return z


# ---------------------------------------------------------------- the customers
class Plat:
    """The animal, .95 long, nose to -y: put(t, loc, rot, s, look, wide, blink, brow, tail, bob, open, yaw, nod, pitch, swim, shut)."""

    def __init__(self, par=None, m=None):
        E = self.E = K.empty("plp", (0, 0, 0), par)
        fur = m or FUR()
        be = K.pbr("h_blly", (.56, .39, .17), .92, bump=1.2, bscale=46)
        bl = K.pbr("h_bill", (.075, .085, .055), .45, coat=.5, bump=.3, bscale=30)
        ft = K.pbr("h_foot", (.42, .23, .070), .6, bump=.4, bscale=20)
        ball(fur, E, (0, .05, .17), (.205, .32, .155))
        ball(fur, E, (0, .26, .16), (.165, .17, .125))
        ball(be, E, (0, .02, .125), (.170, .27, .125))
        T_ = self.T = K.empty("plt", (0, .38, .15), E)
        ball(fur, T_, (0, .19, 0), (.135, .23, .042))
        for i in range(3):
            for q in (-1, 1):
                hb(bl, T_, (q * .035, .12 + .085 * i, .040 - .004 * i), (.050, .006, .003), (0, 0, q * .6), bevel=.001)
        H = self.H = K.empty("plh", (0, -.24, .215), E)
        ball(fur, H, (0, -.02, .015), (.135, .155, .115))
        ball(bl, H, (0, -.165, -.010), (.105, .060, .050))
        ball(bl, H, (0, -.255, -.012), (.115, .125, .024))
        self.J = K.empty("plj", (0, -.15, -.040), H)
        ball(bl, self.J, (0, -.09, 0), (.095, .115, .018))
        for q in (-1, 1):
            ball(INK(), H, (q * .030, -.335, .012), (.009, .009, .005))
        self.ey = Eyes(H, (0, -.105, .105), .62, .115)
        self.li = [K.tube("pli", [(q * .115 * .62 - .035, -.150, .110), (q * .115 * .62, -.158, .098), (q * .115 * .62 + .035, -.150, .110)], .007, INK(), H) for q in (-1, 1)]
        self.F = []
        for x, y in ((-1, -.13), (1, -.13), (-1, .22), (1, .22)):
            e = K.empty("plw", (x * .185, y, .05), E)
            K.mesh("plw", [(0, .02, 0), (x * .05, -.10, -.030), (x * .10, -.115, -.030), (x * .15, -.10, -.030), (x * .175, -.055, -.030), (x * .165, -.005, -.030), (x * .06, .035, 0)], [tuple(range(7))], ft, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .016
            for a, b in ((.05, -.10), (.10, -.115), (.15, -.10), (.175, -.055)):
                ball(bl, e, (x * a, b, -.030), (.010, .018, .008))
            self.F.append((x, y, e))
        self.ch = [ball(fur, H, (q * .10, -.05, -.045), .02) for q in (-1, 1)]

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), wide=.8, blink=9., brow=.2, tail=.3, bob=0., open=0., yaw=0., nod=0., pitch=0., swim=0., shut=False, cheek=0., roll=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (pitch, roll, rot), (s,) * 3
        self.T.rotation_euler = (tail * math.sin(7 * t) + .12 * (1 - swim), 0, .1 * math.sin(3 * t))
        self.H.rotation_euler = (nod + .04 * math.sin(2.2 * t), 0, yaw)
        self.H.location.z = .215 + bob
        self.J.rotation_euler = (.55 * open, 0, 0)
        self.ey.put(look, wide, blink, brow)
        for o in self.li:
            o.location.z = 0 if shut else -30
        if shut:
            for q, w, p, h, li, b in self.ey.o:
                w.scale = p.scale = h.scale = (1e-4,) * 3
        for x, y, e in self.F:
            k = math.sin(9 * t + (0 if x > 0 else PI)) if y < 0 else .2 * math.sin(4 * t)
            e.rotation_euler = (swim * .5 * k, swim * x * (.35 - .3 * k), .10 * math.sin(3 * t + 3 * y) + swim * x * .7 * k)
        for q, o in zip((-1, 1), self.ch):
            o.scale = (.02 + .055 * cheek, .03 + .06 * cheek, .02 + .055 * cheek)


def baby(par=None, s=1.):
    """A platypus child the size of a bean, blind, curled: returns (E, tail)."""
    E = K.empty("bby", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("h_bby", (.58, .32, .15), .5, coat=.4, sss=.15)
    ball(m, E, (0, .02, .10), (.10, .15, .09))
    ball(m, E, (0, -.13, .12), (.075, .085, .065))
    ball(K.pbr("h_bbb", (.34, .17, .075), .5, coat=.4), E, (0, -.21, .105), (.055, .05, .020))
    for q in (-1, 1):
        K.tube("bbe", [(q * .05, -.185, .148), (q * .038, -.200, .142), (q * .024, -.205, .148)], .005, INK(), E)
        ball(m, E, (q * .09, -.03, .04), (.04, .05, .02))
    e = K.empty("bbt", (0, .15, .09), E)
    ball(m, e, (0, .05, 0), (.045, .07, .020))
    return E, e


class Duck:
    """The angry duck: a green velvet head, a cream collar, .75 high, faces -y. .T = place on her head for a hat.
    put(t, loc, rot, s, look, wide, blink, brow, jaw, flap, step, yaw, nod)."""

    def __init__(self, par=None):
        E = self.E = K.empty("dku", (0, 0, 0), par)
        g, w, br = K.pbr("h_dkg", (.030, .15, .070), .35, coat=.7, bump=.6, bscale=50), FELT(4), K.pbr("h_dkb", (.27, .145, .060), .92, bump=.9, bscale=40)
        gr = K.pbr("h_dky", (.52, .45, .32), .92, bump=.9, bscale=40)
        ye = K.pbr("h_dkl", (.78, .42, .035), .35, coat=.6)
        B = self.B = K.empty("dkb", (0, 0, .26), E)
        ball(gr, B, (0, .08, 0), (.20, .30, .17))
        ball(br, B, (0, -.10, .02), (.175, .18, .17))
        K.tube("dkt", [(0, .32, .03), (0, .42, .10), (0, .44, .18), (0, .39, .20)], .040, g, B, [1.3, .8, .5, .2])
        K.tube("dkn", [(0, -.17, .08), (0, -.21, .20), (0, -.20, .32)], .080, g, B, [1.25, .95, .95])
        ring(w, B, (0, -.200, .165), .083, .020, (.15, 0, 0))
        H = self.H = K.empty("dkh", (0, -.21, .37), B)
        ball(g, H, (0, 0, .02), (.115, .125, .115))
        self.T = K.empty("dkp", (0, .01, .12), H)
        K.mesh("dki", [(-.040, -.09, .015), (.040, -.09, .015), (.066, -.23, -.005), (.045, -.285, -.010), (-.045, -.285, -.010), (-.066, -.23, -.005)], [(0, 1, 2, 3, 4, 5)], ye, H, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .022
        self.J = K.empty("dkj", (0, -.09, -.018), H)
        K.mesh("dkj", [(-.036, 0, 0), (.036, 0, 0), (.055, -.13, -.004), (.036, -.175, -.004), (-.036, -.175, -.004), (-.055, -.13, -.004)], [(0, 1, 2, 3, 4, 5)], ye, self.J, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .014
        self.ey = Eyes(H, (0, -.085, .065), .55, .10)
        self.W = []
        for q in (-1, 1):
            e = K.empty("dkw", (q * .175, -.02, .07), B)
            ball(br, e, (q * .02, .13, -.05), (.040, .20, .11))
            hb(K.pbr("h_dks", (.045, .17, .19), .4, coat=.5), e, (q * .055, .17, -.05), (.010, .06, .035), bevel=.008)
            self.W.append((q, e))
        self.L = []
        for q in (-1, 1):
            e = K.empty("dkf", (q * .085, .02, .13), E)
            cyl(ye, e, (0, 0, -.05), .018, .12, n=16)
            K.mesh("dkf", [(0, .03, -.115), (-.060, -.11, -.12), (0, -.13, -.12), (.060, -.11, -.12)], [(0, 1, 2, 3)], ye, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .014
            self.L.append((q, e))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), wide=.8, blink=9., brow=-.6, jaw=0., flap=0., step=None, yaw=0., nod=0.):
        self.E.location, self.E.scale = loc, (s,) * 3
        k = 0 if step is None else math.sin(step)
        self.E.rotation_euler = (0, .10 * k, rot)
        self.B.location.z = .26 + (.015 * abs(k) if step is not None else .004 * math.sin(3 * t))
        self.H.rotation_euler = (nod, 0, yaw)
        self.J.rotation_euler = (.60 * jaw, 0, 0)
        self.ey.put(look, wide, blink, brow)
        for q, e in self.W:
            e.rotation_euler = (0, -q * flap * (.9 + .5 * math.sin(20 * t)), q * .15 * flap)
        for q, e in self.L:
            e.rotation_euler = (.55 * q * k, 0, 0)


class Beaver:
    """The beaver: a barrel of fur with orange front teeth, a flat tail with scales; sits up, faces -y, .95 high.
    put(t, loc, rot, s, look, wide, blink, brow, chew, yaw, nod, tail, a / b = points of the hands (right / left on the screen))."""

    def __init__(self, par=None):
        E = self.E = K.empty("bvr", (0, 0, 0), par)
        fu = K.pbr("h_bvr", (.25, .115, .038), .95, bump=1.5, bscale=34, col2=(.36, .18, .065), cscale=5)
        be = K.pbr("h_bvb", (.46, .27, .11), .95, bump=1.4, bscale=34)
        dk = K.pbr("h_bvt", (.080, .058, .036), .6, coat=.4, bump=.5, bscale=14)
        ball(fu, E, (0, .04, .34), (.29, .27, .35))
        ball(be, E, (0, -.08, .30), (.205, .17, .26))
        H = self.H = K.empty("bvh", (0, -.05, .74), E)
        ball(fu, H, (0, 0, 0), (.205, .19, .175))
        for q in (-1, 1):
            ball(fu, H, (q * .155, .03, .135), (.050, .030, .050))
            ball(be, H, (q * .075, -.150, -.060), (.092, .070, .065))
            for k in (-1, 0, 1):
                K.tube("bvw", [(q * .10, -.20, -.055 + .012 * k), (q * .27, -.21, -.045 + .035 * k)], .0028, INK(), H)
        ball(INK(), H, (0, -.215, -.005), (.045, .030, .032))
        self.J = K.empty("bvj", (0, -.12, -.115), H)
        ball(be, self.J, (0, -.02, -.015), (.075, .060, .035))
        tm = K.pbr("h_tth", (.86, .52, .13), .3, coat=.6)
        for q in (-1, 1):
            hb(tm, H, (q * .024, -.212, -.125), (.022, .012, .050), bevel=.008)
        self.ey = Eyes(H, (0, -.155, .070), .66, .105)
        self.T = K.empty("bvt", (0, .24, .06), E)
        ball(dk, self.T, (0, .24, 0), (.155, .28, .028))
        stitches([[(-.12 + .06 * i, .05 + .03 * k, .028) for k in range(14)] for i in range(5)], K.pbr("h_bvl", (.16, .115, .070), .6), .035, .025, .022, .008, self.T)
        self.A = [K.tube("bva", [(0, 0, .1 * i) for i in range(3)], .055, fu, E, [1.2, 1, .8]) for _ in range(2)]
        self.P = [ball(dk, E, (0, 0, 0), (.045, .045, .035)) for _ in range(2)]
        for q in (-1, 1):
            ball(dk, E, (q * .16, -.18, .035), (.085, .14, .035))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), wide=.8, blink=9., brow=-.2, chew=0., yaw=0., nod=0., tail=0., a=(.17, -.30, .42), b=(-.17, -.30, .42), tilt=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, tilt, rot), (s,) * 3
        self.H.rotation_euler = (nod + .05 * chew * math.sin(20 * t), 0, yaw)
        self.J.location.z = -.115 - .030 * chew * (.5 + .5 * math.sin(20 * t))
        self.ey.put(look, wide, blink, brow)
        self.T.rotation_euler = (tail, 0, 0)
        for q, p, o, h in zip((1, -1), (a, b), self.A, self.P):
            p = Vector(p)
            s_ = Vector((q * .23, -.03, .54))
            A.pts(o, [s_, (s_ + p) / 2 + Vector((q * .07, .0, -.06)), p])
            h.location = p


class Otter:
    """The otter, a fox of the water: long, sleek, a cream throat; stands up on his hind legs, faces -y, 1.05 high.
    put(t, loc, rot, s, look, wide, blink, brow, yaw, nod, tilt, a, b)."""

    def __init__(self, par=None):
        E = self.E = K.empty("ott", (0, 0, 0), par)
        fu = K.pbr("h_ott", (.21, .105, .045), .55, coat=.5, bump=.9, bscale=40, col2=(.31, .17, .075), cscale=4)
        be = K.pbr("h_otb", (.64, .47, .24), .85, bump=.9, bscale=40)
        self.BD = K.tube("otb", [(0, 0, .1 * i) for i in range(6)], .150, fu, E, [1.25, 1.35, 1.15, .95, .85, .75])
        self.BE = K.tube("otc", [(0, 0, .1 * i) for i in range(5)], .105, be, E, [.7, 1.25, 1.15, 1., .8])
        H = self.H = K.empty("oth", (0, -.03, .90), E)
        ball(fu, H, (0, 0, 0), (.165, .160, .125))
        for q in (-1, 1):
            ball(fu, H, (q * .135, .03, .085), (.035, .022, .035))
            ball(be, H, (q * .055, -.130, -.045), (.072, .060, .048))
            for k in (-1, 0, 1):
                K.tube("otw", [(q * .08, -.17, -.045 + .010 * k), (q * .24, -.17, -.045 + .035 * k)], .0026, INK(), H)
        ball(be, H, (0, -.07, -.075), (.105, .090, .055))
        ball(INK(), H, (0, -.182, -.010), (.036, .024, .026))
        self.ey = Eyes(H, (0, -.125, .055), .58, .105)
        self.T = K.tube("ott", [(0, 0, .1 * i) for i in range(5)], .085, fu, E, [1.2, 1, .75, .5, .15])
        self.A = [K.tube("ota", [(0, 0, .1 * i) for i in range(3)], .045, fu, E, [1.2, 1, .8]) for _ in range(2)]
        self.P = [ball(fu, E, (0, 0, 0), (.045, .045, .032)) for _ in range(2)]
        for q in (-1, 1):
            ball(fu, E, (q * .12, -.10, .035), (.065, .13, .035))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), wide=.8, blink=9., brow=0., yaw=0., nod=0., tilt=0., a=(.13, -.24, .52), b=(-.13, -.24, .52), stretch=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, tilt, rot), (s,) * 3
        w = .03 * math.sin(2.4 * t)
        k = 1 + .35 * stretch
        A.pts(self.BD, [(0, .06, .10), (.3 * w, .05, .24 * k), (.8 * w, .02, .42 * k), (w, .0, .60 * k), (.8 * w, -.01, .74 * k), (.5 * w, -.02, .86 * k)])
        A.pts(self.BE, [(0, -.07, .16), (.3 * w, -.115, .28 * k), (.8 * w, -.110, .44 * k), (w, -.095, .60 * k), (.7 * w, -.085, .76 * k)])
        self.H.location = (.5 * w, -.03, .92 * k)
        self.H.rotation_euler = (nod, 0, yaw)
        self.ey.put(look, wide, blink, brow)
        A.pts(self.T, [(0, .14, .08), (.05, .32, .06), (.16 + w, .46, .055), (.30 + 2 * w, .50, .05), (.42 + 3 * w, .44, .05)])
        for q, p, o, h in zip((1, -1), (a, b), self.A, self.P):
            p = Vector(p)
            s_ = Vector((q * .12 + w, -.02, .66 * k))
            A.pts(o, [s_, (s_ + p) / 2 + Vector((q * .06, .0, -.05)), p])
            h.location = p


class Viper:
    """The viper lady: a coil of olive cord with a mustard zigzag, tears if need be, a small hat; faces -y.
    put(t, loc, rot, s, rise .3...1.1, look, wide, blink, brow, tongue, tears, yaw)."""

    def __init__(self, par=None, hat=True):
        E = self.E = K.empty("vip", (0, 0, 0), par)
        m = K.pbr("h_vip", (.17, .20, .045), .5, coat=.5, bump=.8, bscale=50, col2=(.25, .27, .065), cscale=5)
        ye = K.pbr("h_viy", (.62, .42, .085), .6)
        n = 46
        self.co = []
        P_ = [(.26 * math.cos(a) * (1 - .10 * a / (2 * PI)), .26 * math.sin(a) * (1 - .10 * a / (2 * PI)), .065 + .085 * a / (2 * PI)) for a in np.linspace(.6, 4 * PI + 4.2, n)]
        K.tube("vic", P_, .072, m, E, [.15 + .85 * min(1, i / 9) for i in range(n)])
        for i in range(8, n, 2):
            p = Vector(P_[i])
            d = Vector((p.x, p.y, 0)).normalized()
            ball(ye, E, p + d * .060 + Vector((0, 0, .028)), (.024, .024, .020))
        self.end = Vector(P_[-1])
        self.N = K.tube("vin", [(0, 0, .1 * i) for i in range(7)], .066, m, E, [1.08, 1.05, 1, .95, .9, .85, .8])
        self.D = [ball(ye, E, (0, 0, 0), (.030, .014, .024)) for _ in range(5)]
        H = self.H = K.empty("vih", (0, 0, .7), E)
        ball(m, H, (0, -.06, .0), (.115, .150, .065))
        ball(ye, H, (0, -.07, -.030), (.095, .130, .040))
        self.ey = Eyes(H, (0, -.105, .075), .62, .100)
        self.tg = K.tube("vit", [(0, 0, 0), (0, -.1, 0), (0, -.2, 0)], .008, K.pbr("h_tng", (.50, .060, .020), .5, coat=.5), H, [1, 1, .4])
        self.tr = [ball(K.pbr("h_ter", (.62, .78, .60), .05, coat=1., alpha=.6), E, (0, 0, -30), .02) for _ in range(8)]
        if hat:
            h = K.empty("vil", (0, .0, .085), H)
            V.lathe("vil", [(.13, 0), (.075, .012), (.070, .085), (0, .095)], FELT(0), h, n=40)
            K.tube("vif", [(.06, 0, .04), (.10, .03, .16), (.16, .06, .20)], .018, FELT(1), h, [.6, 1.2, .2])

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., rise=.8, look=(0, 0), wide=.8, blink=9., brow=.2, tongue=0., tears=0., yaw=0., nod=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        w = .05 * math.sin(1.8 * t)
        e = self.end
        P_ = [e, Vector((.6 * e.x, .6 * e.y - .02, e.z + .09)), Vector((.15 * e.x, -.02, e.z + .16 + .10 * rise)), Vector((w, .02, e.z + .20 + .28 * rise)), Vector((1.5 * w, .04, e.z + .20 + .48 * rise)), Vector((w, .03, e.z + .22 + .66 * rise)), Vector((0, -.02, e.z + .26 + .78 * rise))]
        A.pts(self.N, P_)
        for i, o in enumerate(self.D):
            p = P_[2].lerp(P_[5], i / 4)
            o.location = p + Vector((.03 * (-1) ** i, -.062, 0))
        self.H.location, self.H.rotation_euler = P_[-1] + Vector((0, 0, .02)), (nod, 0, yaw)
        self.ey.put(look, wide, blink, brow)
        k = tongue * max(0, math.sin(6 * t))
        A.pts(self.tg, [(0, -.18, -.02), (0, -.20 - .06 * k, -.022), (.015 * math.sin(30 * t), -.20 - .13 * k, -.03)])
        for i, o in enumerate(self.tr):
            q = (.9 * t + i / 8) % 1
            c = P_[-1]
            o.location = c + Vector(((-1) ** i * (.07 + .05 * q), -.17 - .06 * q, .04 - .9 * q * q)) if tears > 0 else (0, 0, -30)
            o.scale = (.016 * tears + 1e-4, .016 * tears + 1e-4, .026 * tears + 1e-4)


class Hen:
    """A russet hen with a knitted shawl, .55 high, faces -y: put(t, loc, rot, s, look, wide, blink, brow, jaw, nod, flap, sit)."""

    def __init__(self, par=None):
        E = self.E = K.empty("hnn", (0, 0, 0), par)
        m, d = K.pbr("h_hen", (.40, .155, .045), .95, bump=1.4, bscale=30, col2=(.54, .27, .080), cscale=5), K.pbr("h_hed", (.17, .070, .025), .95, bump=1.2, bscale=30)
        r_ = K.pbr("h_cmb", (.56, .040, .015), .5, coat=.4)
        ye = K.pbr("h_dkl", (.78, .42, .035), .35, coat=.6)
        B = self.B = K.empty("hnb", (0, 0, .24), E)
        ball(m, B, (0, .04, 0), (.18, .23, .17))
        ball(m, B, (0, -.12, .09), (.115, .11, .15))
        for i in range(5):
            K.tube("hnt", [(0, .20, .05), ((i - 2) * .035, .32, .17), ((i - 2) * .07, .34, .27 - .02 * abs(i - 2))], .035, d, B, [1.2, 1, .3])
        ring(FELT(6), B, (0, -.10, .09), .150, .035, (.35, 0, 0))
        H = self.H = K.empty("hnh", (0, -.15, .27), B)
        ball(m, H, (0, 0, 0), (.085, .090, .085))
        for i in range(3):
            ball(r_, H, (0, -.045 + .045 * i, .095 + .012 * (i == 1)), (.014, .030, .034))
        self.w = ball(r_, H, (0, -.095, -.055), (.016, .016, .032))
        K.prim("cone", "hnk", ye, H, loc=(0, -.110, -.005), rot=(PI / 2, 0, 0), radius1=.030, radius2=.003, depth=.075, vertices=20)
        self.ey = Eyes(H, (0, -.068, .035), .42, .095)
        self.W = []
        for q in (-1, 1):
            e = K.empty("hnw", (q * .16, -.02, .05), B)
            ball(d, e, (q * .015, .09, -.04), (.035, .15, .095))
            self.W.append((q, e))
        self.L = [K.tube("hnl", [(q * .07, .02, .12), (q * .075, .0, .02), (q * .08, -.07, .012)], .014, ye, E) for q in (-1, 1)]

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), wide=.8, blink=9., brow=.1, jaw=0., nod=0., flap=0., sit=0., yaw=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        self.B.location.z = .24 - .10 * sit
        for o in self.L:
            o.location.z = -30 * (sit > .5)
        self.H.rotation_euler = (nod + .10 * max(0, math.sin(5 * t)) * (sit < .5), 0, yaw)
        self.ey.put(look, wide, blink, brow)
        for q, e in self.W:
            e.rotation_euler = (0, -q * flap * (.8 + .5 * math.sin(22 * t)), 0)


def shrimp(par=None, s=1.):
    """A river shrimp of glazed cloth, curled like a comma in the x-z plane, about .6 across, head to +x."""
    E = K.empty("shr", (0, 0, 0), par)
    E.scale = (s,) * 3
    a, b = K.pbr("h_shr", (.58, .22, .075), .4, coat=.6), K.pbr("h_shs", (.74, .38, .14), .4, coat=.6)
    A_ = [.10 * PI + .95 * PI * i / 8 for i in range(9)]
    for i, q in enumerate(A_):
        r = (.105, .118, .112, .104, .094, .082, .070, .056, .040)[i]
        ball((a, b)[i % 2], E, (.28 * math.cos(q), 0, .28 * math.sin(q)), (r * .62, r, r), (0, PI / 2 - q, 0))
    for q in (-1, 0, 1):
        ball(b, E, (-.31 + .02 * abs(q), q * .045, -.14 - .02 * abs(q)), (.030, .030, .075), (q * .5, .3, 0))
    for i in range(5):
        c = Vector((.28 * math.cos(A_[1 + i]), -.03, .28 * math.sin(A_[1 + i])))
        K.tube("shl", [c * .72, c * .46 + Vector((.03, -.02, -.03)), c * .30 + Vector((.06, -.02, -.08))], .009, a, E)
    for q in (-1, 1):
        K.tube("sha", [(.33, q * .03, .12), (.52, q * .06, .24), (.74, q * .10, .06)], .006, IVOR(), E)
        ball(IVOR(), E, (.335, q * .075, .150), (.036, .030, .036))
        ball(INK(), E, (.350, q * .096, .152), (.018, .014, .020))
    return E


def egg(par=None, s=1.):
    """The small egg of the platypus: like thin leather, cream; .20 long at s = 1."""
    return ball(K.pbr("h_egg", (.78, .62, .40), .6, coat=.25, bump=.3, bscale=30, sss=.12), par, (0, 0, 0), (.080 * s, .080 * s, .098 * s))


class Moth:
    """A butterfly of cloth; ink = blots on the wings. put(t, loc, rot, s, beat)."""

    def __init__(self, par=None, i=1, ink=0):
        E = self.E = K.empty("mth", (0, 0, 0), par)
        K.tube("mtb", [(0, .10, 0), (0, 0, .01), (0, -.12, 0)], .020, INK(), E, [.4, 1, .7])
        for q in (-1, 1):
            K.tube("mta", [(0, -.12, .01), (q * .04, -.18, .04), (q * .07, -.21, .035)], .004, INK(), E)
        self.W = []
        for q in (-1, 1):
            e = K.empty("mtw", (0, 0, 0), E)
            for pts, c in (([(0, -.08), (.12, -.20), (.26, -.20), (.29, -.10), (.20, .0), (0, .02)], i), ([(0, .0), (.18, .02), (.21, .13), (.12, .21), (.03, .12)], i + 3)):
                K.mesh("mtw", [(q * a, b, 0) for a, b in pts], [tuple(range(len(pts)))], FELT(c), e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
            for a, b in ((.18, -.12), (.11, .10)):
                cyl(FELT(4), e, (q * a, b, .006), .030, .006, n=24)
            self.ik = getattr(self, "ik", []) + [ball(INK(), e, (q * a, b, .010), .03) for a, b in ((.14, -.13), (.22, -.14), (.09, .08))[:ink]]
            self.W.append((q, e))

    def put(self, t, loc=(0, 0, 0), rot=(0, 0, 0), s=1., beat=9., ink=1.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (s,) * 3
        for q, e in self.W:
            e.rotation_euler = (0, -q * (.35 + .75 * math.sin(beat * t)) if beat else 0, 0)
        for o in self.ik:
            o.scale = (.034 * ink + 1e-4, .030 * ink + 1e-4, .006)


def moon(loc=(2.4, 24, 6.2), r=1.3, i=4):
    """A cream button hangs in the sky for a moon."""
    return button(None, loc, r, i, (PI / 2, .2, 0))


def threadriver(pts, w=1.6, n=16, seed=1, z=.03):
    """A river of threads along (x, y) points: returns the list of (tube, side, phase); move it with flow()."""
    r = random.Random(seed)
    return [(K.tube("trv", [(0, 0, .1 * i) for i in range(len(pts))], .5 * w / n * 1.12, THR((2, 6, 2, 4, 6, 2)[r.randrange(6)]), None), (k + .5) / n - .5, r.uniform(0, 6.28)) for k in range(n)], pts, w, z


def flow(R_, t):
    L, pts, w, z = R_
    for o, k, p in L:
        q = []
        for i, (x, y) in enumerate(pts):
            a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
            d = Vector((b[0] - a[0], b[1] - a[1], 0)).normalized()
            q.append((x - d.y * k * w, y + d.x * k * w, z + .028 * math.sin(1.4 * i - 5 * t + p)))
        A.pts(o, q)
