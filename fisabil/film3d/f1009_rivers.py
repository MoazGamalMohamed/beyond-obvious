"""FILM 10, scene 9: the mad rivers. The step is missing; the river saws itself down; cities stand on filled canyons; under the Nile sleeps its big brother.

Lines: 0 Z and the rivers too went mad | 1 B why? | 2 Z imagine that you are going down the stairs... and suddenly there is no stair | 3 B that is what happened to me a little while ago! | 4 Z so the river dug downwards. The Rhone cut a deep valley into the rock | 5 B and where is this valley now?
6 Z buried! and above it are cities, and nobody feels it | 7 B a city over a hole?! who allowed this? | 8 Z and under the Nile is its big brother. Its depth is about two and a half kilometres! | 9 B so nobody stole it. Everybody fell with it!
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1008_thirst import WTR, WOOD, FOA
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_edge",)
SOURCES = [(4, 4, "Clauzon 1982"), (6, 6, "Springer 2023"), (8, 8, "Chumakov 1973")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_mad)), dict(t0=w(1) - .3, f=live(s_edge)), dict(t0=w(2) - .3, f=live(s_stairs)), dict(t0=w(3) - .3, f=live(s_me)), dict(t0=w(4) - .3, f=live(s_saw)), dict(t0=w(5) - .3, f=live(s_where)),
            dict(t0=w(6) - .3, f=live(s_buried)), dict(t0=w(7) - .3, f=live(s_street)), dict(t0=w(8) - .3, f=live(s_brother)), dict(t0=w(9) - .3, f=live(s_all))]


class River:
    """A river as a creature: a ribbon of water with a head, two eyes and foam. pose(path, t): path(s) for s 0 (tail) .. 1 (head)."""

    def __init__(self, r=.34, n=70, big=1.):
        self.r, self.n, m = r, n, 18
        self.m = m
        self.o = K.mesh("riv", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)] + [tuple(range((n - 1) * m, n * m))], K.pbr("rvm", (.01, .40, .42), .06, coat=1., emit=(0, .26, .28), es=.4, bump=.15, bscale=5), None)
        H = self.H = K.empty("rvh", (0, 0, 0))
        self.eyes = H_.Z5.eyes(H, r * .40, r * .52, -r * .82, r * .55)
        self.mo = K.prim("uv_sphere", "rv", K.pbr("sumo", (.26, .03, .005), .5), H, loc=(0, -r * 1.0, -r * .10), scale=(r * .3, r * .12, r * .1), segments=30, ring_count=18)
        for x, y, z, s in ((-.7, -.2, .95, .30), (-.25, -.35, 1.12, .36), (.28, -.35, 1.10, .34), (.72, -.18, .92, .28), (0, .1, 1.18, .34)):
            K.prim("ico_sphere", "rv", FOA(), H, loc=(x * r, y * r, z * r), scale=(s * r * 1.2, s * r, s * r * .8), subdivisions=3)
        self.rr = r

    def pose(self, path, t, look=(0, 0), wide=0., mouth=.2, blink=9., yaw=0., nod=0., w=1.):
        co, m, r = [], self.m, self.r
        P = [Vector(path(j / (self.n - 1))) for j in range(self.n)]
        for j, p in enumerate(P):
            d = (P[min(self.n - 1, j + 1)] - P[max(0, j - 1)]).normalized()
            sd = d.cross(Vector((0, 0, 1)))
            sd = sd.normalized() if sd.length > .05 else Vector((1, 0, 0))
            up = sd.cross(d)
            s = j / (self.n - 1)
            q = r * w * (.75 + .25 * s + .06 * math.sin(s * 30 - t * 9)) * (1 if s < .95 else math.sqrt(max(.03, 1 - ((s - .95) / .05) ** 2)))
            for i in range(m):
                a = 2 * PI * i / m
                v = p + sd * (q * 1.15 * math.cos(a)) + up * (q * .85 * math.sin(a))
                co += v[:]
        self.o.data.vertices.foreach_set("co", co)
        self.o.data.update()
        self.H.location = P[-3]
        self.H.rotation_euler = (nod, 0, yaw)
        H_.Z5.look(self.eyes, look[0], look[1], self.rr * .40, blink, wide)
        self.mo.scale = (self.rr * (.16 + .14 * mouth), self.rr * .12, self.rr * (.05 + .30 * mouth))


def meadow(fn, size=(26, 18), n=200, loc=(0, 4, 0), edge=None):
    G = K.terrain("gd", TB.painted("mdw", .95, .6, 5.), size, n, lambda x, y: fn(x + loc[0], y + loc[1]))
    G.location = (loc[0], loc[1], 0)
    TB.paint(G, lambda c, nn: H_.SALT if c.z < -6 else TB.mix(H_.strata(c.z, c.x, c.y, .42), (.20, .40, .06), seg(nn.z, .72, .90) * seg(c.z, -.35, -.05)))
    return G


def repaint(o, fn):
    """Paint again after the shape has changed: the old colours go first."""
    a = o.data.color_attributes.get("c")
    if a:
        o.data.color_attributes.remove(a)
    TB.paint(o, fn)


def trees(L):
    for x, y, z_, s in L:
        E = K.empty("tr", (x, y, z_))
        E.scale = (s,) * 3
        K.tube("tr", [(0, 0, 0), (.02, 0, .3), (0, 0, .6)], .06, K.pbr("trk", (.25, .11, .04), .9), E)
        for p, r in (((0, 0, .95), .38), ((.24, .05, .78), .26), ((-.24, 0, .80), .27)):
            K.prim("ico_sphere", "tr", K.pbr("trg2", (.10, .32, .04), .9, bump=1., bscale=9, col2=(.24, .42, .06), cscale=2.), E, loc=p, scale=(r, r, r * .9), subdivisions=3)


def s_mad(S, T):
    """The rivers went mad: down a green hill a river comes running like a dog with its tongue out, round a tree, over a stone, past Ziad, whose hat it takes along."""
    H_.air("day", tgt=(0, 0, .8), sunx=-12, y=60, z=-6)
    h = lambda x, y: .16 * max(0, y) + .25 * K.fbm(x * .25, y * .25, 2, 4) - .05
    G = K.terrain("gd", TB.painted("mdw", .95, .6, 5.), (50, 40), 200, lambda x, y: h(x, y + 14))
    G.location.y = 14
    TB.paint(G, lambda c, nn: TB.mix((.16, .36, .04), (.34, .46, .08), .5 + K.fbm(c.x * .5, c.y * .5, 0, 3)))
    q = random.Random(5)
    trees([(x, y, h(x, y), s) for x, y, s in ((-2.8, 3.6, 1.3), (3.4, 5.0, 1.6), (-5.0, 8.0, 1.8), (6.0, 9.5, 2.0), (1.6, 10, 1.7), (-1.5, 13, 2.0))])
    for i in range(60):
        x, y = q.uniform(-7, 7), q.uniform(-1.5, 9)
        c = ((1, .62, .04), (.95, .24, .02), (1, .92, .70))[i % 3]
        K.prim("uv_sphere", "fl", K.pbr("fl%d" % (i % 3), c, .6), None, loc=(x, y, h(x, y) + .10), scale=(.045, .045, .03), segments=12, ring_count=8)
    R = River(.36)
    z = H_.ziad((1.35, .35, h(1.35, .35)), -.35)
    DR = [(K.prim("uv_sphere", "dr", WTR(), None, segments=12, ring_count=8, radius=1), random.Random(i).random(), random.Random(i + 40).uniform(-1, 1), random.Random(i + 80).uniform(.5, 1.2)) for i in range(26)]
    d = T.we(0) - T.w(0) + .3

    def anim(t, lt, u):
        hd = lerp(9.0, -1.6, u ** .85)
        def path(s):
            y = hd + 7.5 * (1 - s)
            x = -.55 + 1.05 * math.sin(y * .75) * seg(y, -.5, 3)
            hp = .32 * abs(math.sin(y * 1.9 + 1)) * (.4 + .6 * s)
            return (x, y, h(x, y) + .22 + hp)
        R.pose(path, t, look=(.2 * math.sin(lt * 5), -.1), wide=.7, mouth=.8 + .2 * math.sin(lt * 9), yaw=.25 * math.sin(lt * 6), nod=.12 * math.sin(lt * 8), blink=lt - 1.3)
        p = R.H.location
        for o, a, x, v in DR:
            f = (lt * 1.8 + a) % 1
            o.location, o.scale = (p.x + x * .4 + x * .5 * f, p.y + .3 + 1.3 * f, p.z - .1 + v * f - 1.2 * f * f), (.045 * (1 - f) + .005,) * 3
        k = seg(lt, d * .55, d * .75)
        hands(z, HANG, ((.40, -.30, lerp(1.04, 1.5, k), .4, .5), (-.44, -.30, lerp(1.04, 1.4, k), .4, .5)), 1)
        K.face(z, brows=.5, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(-.6, .1, u), pitch=.05, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.8, .5, ease(u)), lerp(-3.6, -4.2, u), lerp(.7, 1.2, u)), (lerp(-.2, .25, u), 1.0, lerp(1.25, 1.12, u)), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_edge(S, T):
    """Why? The river brakes at the edge with both heels of foam; before it nothing; its eyes go down, then to us; Burghi in a rubber ring on its back asks into the camera."""
    H_.air("day", tgt=(0, 0, .6), sunx=12, y=70, z=-14)
    fn = lambda x, y: (-.02 + .08 * K.fbm(x * .5, y * .5, 1, 4)) if x < 1.3 + .3 * K.fbm(y * .6, 1, 0, 4) else -9.0 * seg(x, 1.3, 3.4) ** .6 + .5 * K.fbm(x * .8, y * .8, 3, 4)
    G = meadow(fn, (26, 16), 220, (0, 3, 0))
    H_.salt((120, 60), -8.9, 1.2, y0=-8)
    H_.walls(50, 9, 11, 130, z=-9)
    R = River(.42)
    b = H_.burghi()
    K.prim("torus", "rg", K.pbr("rgg0", (.90, .30, .03), .3, coat=.8), bpy.data.objects["b_body"], loc=(0, 0, -.05), scale=(1, .92, 1), major_radius=.36, minor_radius=.10, major_segments=60)
    PB = [(K.prim("ico_sphere", "pb", K.pbr("pbm", (.62, .30, .10), .9, bump=.6, bscale=12), None, subdivisions=2, radius=.05), random.Random(i).uniform(-.5, .5), random.Random(i + 7).uniform(0, .5)) for i in range(12)]
    trees([(-3.4, 3.5, 0, 1.4), (-1.2, 5.2, 0, 1.7), (-5.5, 6.5, 0, 2.)])

    def anim(t, lt, u):
        hd = lerp(-1.2, 1.55, 1 - (1 - seg(lt, 0, .45)) ** 3) + .06 * math.sin(lt * 20) * math.exp(-3 * lt)
        sq = .10 * math.exp(-4 * max(0, lt - .35)) * (lt > .35)
        def path(s):
            x = hd - 5.5 * (1 - s)
            return (x, .15 + .35 * math.sin(x * 1.1) * (1 - s), .30 + .28 * math.sin(PI * min(1, max(0, (s - .55) / .4))) * (1 + 2 * sq) + .22 * seg(s, .92, 1))
        dn = seg(lt, .4, .6) - seg(lt, .95, 1.1)
        R.pose(path, t, look=(.3 * dn, -1. * dn + .1), wide=1., mouth=.1 + .5 * seg(lt, .95, 1.1), yaw=lerp(.55, .12, seg(lt, .9, 1.1)), blink=lt - .95)
        for o, y, a in PB:
            f = max(0, lt - .35 - a * .5)
            o.location = (1.5 + .5 * f, .1 + y, -4.5 * f * f) if f else (0, 0, -30)
        sx = hd - 2.05
        place(b, sx, .15, .62 + .10 * sq + .03 * math.sin(lt * 4), .25)
        b.rotation_euler.y = .5 * sq * 3
        C.act(t, T.amp(t, "B"), look=(.4 * dn, 0), wide=.6, brow=.6, yaw=.1, arms=(1.7, 1.7), nod=.02, blink=lt - .7)
        cam((lerp(2.4, .9, ease(u)), lerp(-3.8, -4.3, u), lerp(.9, 1.6, u)), (lerp(.35, .1, u), 0, lerp(.85, .92, u)), 23, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_stairs(S, T):
    """Imagine you go down the stairs, and suddenly there is no stair. Ziad walks down a red-carpet staircase that hangs in the sky; the last steps drop away under his shoe, one by one; he stands with a foot in the air."""
    H_.air("copper", tgt=(0, 0, 1.4), sunx=-12, y=60, z=-14)
    H_.salt((120, 60), -6., 1.4, y0=-8)
    H_.walls(50, 8, 12, 130, z=-6)
    n = 9
    ST = []
    wd, cr = K.pbr("dkw2", (.36, .13, .04), .4, coat=.5, bump=.4, bscale=6), K.pbr("prt", H_.RED, .55)
    for i in range(n):
        E = K.empty("st", (-2.2 + .44 * i, .2, 2.05 - .30 * i))
        K.prim("cube", "st", wd, E, loc=(0, 0, -.06), scale=(.26, .75, .06), size=2, bevel=.015)
        K.prim("cube", "st", cr, E, loc=(0, 0, .008), scale=(.262, .42, .012), size=2, bevel=.005)
        for y in (-.70, .70):
            K.tube("st", [(0, y, 0), (0, y, .35), (0, y, .72)], .022, H_.GOLD(), E)
            K.prim("uv_sphere", "st", H_.GOLD(), E, loc=(0, y, .75), radius=.045, segments=16, ring_count=10)
        ST.append(E)
    z = H_.ziad((0, 0, 0), .9)
    d = T.we(2) - T.w(2) + .3
    h0 = d * .56
    last = 5                                                                               # the step he stops on

    def anim(t, lt, u):
        k = min(1, lt / h0) * last
        i = int(k)
        f = k - i
        x, zz = -2.2 + .44 * k, 2.05 - .30 * (i + ease(f)) + .06 * math.sin(PI * f)
        v = max(0, lt - h0)
        lean = .16 * math.sin(v * 7) * math.exp(-.6 * v) * (v > 0)
        z.location, z.rotation_euler = (x - .05, .2, zz), (0, lean, .9)
        s = math.sin(k * PI)
        fl = seg(v, 0, .2)
        hands(z, HANG, ((lerp(.36, .62, fl), lerp(-.25 * s, -.05, fl), lerp(1.08, 1.42 + .10 * math.sin(v * 15), fl), .3, .6), (lerp(-.36, -.62, fl), lerp(.25 * s, -.05, fl), lerp(1.08, 1.42 - .10 * math.sin(v * 15), fl), .3, .6)), 1)
        K.face(z, brows=lerp(.2, 1., fl), lids=-.2 * fl, jaw=T.amp(t, "Z"), yaw=lerp(-.55, .1, fl), pitch=lerp(.0, .38, fl), blink=lt - .8)
        S3.wear(z)
        for j, E in enumerate(ST):
            g = max(0, v - .04 - .13 * (j - last - 1)) if j > last else 0
            E.location.z = 2.05 - .30 * j - 4.9 * g * g
            E.rotation_euler = (0, 1.6 * g * (-1) ** j, .6 * g)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.6, -4.4, u), lerp(2.0, 1.4, u)), (lerp(-1.4, .25, ease(u)), .1, lerp(2.7, 1.25, ease(u))), 23, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_me(S, T):
    """That is what happened to me a little while ago! He shows himself: plaster on the head, a wheel like an egg, his cap squashed like an accordion; screws circle around him."""
    H_.air("day", tgt=(0, 0, 1.), sunx=11, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 47, 130)
    b = H_.burghi()
    CP, HD = bpy.data.objects["cap"], bpy.data.objects["b_head"]
    CP.scale.z *= .55
    PL = K.pbr("pls", (.98, .84, .62), .8, bump=.3, bscale=40)
    for a in (.7, -.7):
        o = K.prim("cube", "pl", PL, HD, loc=(-.22, -.215, .36), rot=(.35, a, -.5), scale=(.105, .010, .030), size=2, bevel=.008)
    BN = K.prim("torus", "bn", K.pbr("cre", H_.CREAM, .6), HD, loc=(0, 0, .335), rot=(.05, .12, 0), major_radius=.272, minor_radius=.035, major_segments=60)
    import sea6 as S6
    SC = [S6.screw("sc%d" % i, ((.95, .60, .18), (.75, .74, .68))[i % 2], .42) for i in range(5)]
    WH = [o for o in bpy.data.objects if o.name.startswith("b_") and "whe" in o.name.lower()]

    def anim(t, lt, u):
        bm = abs(math.sin(lt * 5))
        place(b, .05 * math.sin(lt * 5), 0, .10 * bm, .20 * math.sin(lt * 1.6))
        b.rotation_euler.y = .16 * math.sin(lt * 5)
        for o in WH:
            o.scale.x = 1.25
        w = math.sin(lt * 8)
        C.act(t, T.amp(t, "B"), look=(.5 * math.cos(lt * 5), .4 * math.sin(lt * 5)), wide=.5, brow=-.8, tilt=.12 * math.sin(lt * 3), arms=(2.3 + .2 * w, 1.0), nod=.04, blink=lt - 1.1)
        CP.rotation_euler = (0, .25 + .10 * w, 0)
        for i, s in enumerate(SC):
            a = lt * 3 + i * 2 * PI / 5
            s.location = (.62 * math.cos(a), .45 * math.sin(a), 1.86 + .05 * math.sin(lt * 6 + i))
            s.rotation_euler = (lt * 5 + i, .5, a)
        cam((lerp(1.2, -.6, ease(u)), lerp(-2.7, -3.1, u), lerp(.8, 1.3, u)), (0, 0, lerp(1.12, 1.18, u)), 25, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_saw(S, T):
    """The river dug downwards. A block of land, cut open in front: the river turns into a saw with teeth of foam and works itself down, step by step; the waterfall walks backwards into the land; a green gorge stays."""
    H_.air("day", tgt=(0, 0, 0), sunx=-12, y=60, z=-9)
    H_.salt((120, 60), -3.3, 1.4, y0=-10)
    H_.walls(50, 8, 13, 130, z=-3.3)
    n, ny = 190, 110
    X, Y = np.meshgrid(np.linspace(-4.2, 3.0, n), np.linspace(-1.6, 6, ny))
    F = np.array([[K.fbm(x * .7, y * .7, 4, 5) for x in X[0]] for y in Y[:, 0]])
    F2 = np.array([[K.fbm(x * 2.2, y * 2.2, 9, 4) for x in X[0]] for y in Y[:, 0]])
    ax = .25 * np.sin(Y * 1.0) - .6
    CO = [H_.strata(0, 0, 0, .4)]
    G = K.mesh("bl", np.stack([X, Y, 0 * X], -1).reshape(-1, 3).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(ny - 1) for i in range(n - 1)], TB.painted("blm", .95, .8, 5.), None)
    def height(k):
        back = np.clip((lerp(-1.7, 7.5, k) - Y) / 1.6, 0, 1)                               # the fall walks backwards
        dep = 3.0 * np.clip(k * 1.25, 0, 1) * back
        w = .20 + .42 * dep / 3
        q = np.clip(1 - (np.abs(X - ax) - .16) / (w * 1.5), 0, 1)
        z = -.10 * np.exp(-((X - ax) / .3) ** 2) + .16 * F - dep * q ** .8 + .10 * F2 * q
        return z
    def floor_(k, y):
        b_ = max(0, min(1, (lerp(-1.7, 7.5, k) - y) / 1.6))
        return -3.0 * min(1, k * 1.25) * b_ - .04
    nr = 34
    FR = K.mesh("fr", [(0, 0, 0)] * (nr * n), [((j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1, j * n + i) for j in range(nr - 1) for i in range(n - 1)], TB.painted("frm", .95, .8, 5., emit=.25), None, smooth=False)
    sd = K.mesh("sd", [(3.0, lerp(-1.6, 6, i / 60), lerp(.10, -3.4, j / 34)) for j in range(35) for i in range(61)], [((j + 1) * 61 + i, (j + 1) * 61 + i + 1, j * 61 + i + 1, j * 61 + i) for j in range(34) for i in range(60)], TB.painted("frm", .95, .8, 5., emit=.25), None, smooth=False)
    TB.paint(sd, lambda c, nn: H_.strata(c.z, c.x, c.y, .40))
    K.light("AREA", (3, -7, 2), 500, (1, .84, .6), 3, (0, 0, -1.5)).visible_glossy = False
    m = 80
    RB = K.mesh("rb", [(0, 0, 0)] * (2 * m), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(m - 1)], K.pbr("rvm", (.01, .40, .42), .06, coat=1., emit=(0, .26, .28), es=.4, bump=.15, bscale=5), None)
    TT = [K.prim("cone", "tt", FOA(), None, radius1=.12, radius2=.0, depth=.30, vertices=14) for _ in range(12)]
    trees([(-3.2, 1.2, .0, .8), (-2.5, 3.2, .0, .9), (1.3, 1.0, 0, .8), (2.2, 2.8, 0, 1.0), (-3.6, 4.2, 0, 1.), (1.6, 4.6, 0, 1.)])
    DB = [(K.prim("ico_sphere", "pb", K.pbr("pbm", (.62, .30, .10), .9, bump=.6, bscale=12), None, subdivisions=2, radius=.05), random.Random(i).uniform(-.5, .5), random.Random(i + 7).random()) for i in range(22)]
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        k = .98 * ease(seg(lt, .2, d * .92))
        z = height(k)
        G.data.vertices.foreach_set("co", np.stack([X, Y, z], -1).astype(np.float32).ravel())
        G.data.update()
        repaint(G, lambda c, nn: TB.mix(H_.strata(c.z, c.x, c.y, .40), (.20, .40, .06), seg(c.z, -.30, -.10)))
        FR.data.vertices.foreach_set("co", [q for j in range(nr) for i in range(n) for q in (X[0, i], -1.6, lerp(z[0, i], -3.4, j / (nr - 1)))])
        FR.data.update()
        repaint(FR, lambda c, nn: H_.strata(c.z, c.x, c.y, .40))
        co = []
        for i in range(m):
            y = lerp(6, -1.62, i / (m - 1))
            a = .25 * math.sin(y) - .6
            f = floor_(k, y) + .03 + .02 * math.sin(y * 9 + t * 9)
            co += (a - .15, y, f, a + .15, y, f)
        RB.data.vertices.foreach_set("co", co)
        RB.data.update()
        for i, o in enumerate(TT):                                                        # saw teeth at the fall
            y = lerp(-1.7, 7.5, k) - 1.5 + .16 * i + .22 * math.sin(lt * 16)
            a = .25 * math.sin(y) - .6
            o.location, o.rotation_euler = (a + .10 * (-1) ** i, y, floor_(k, y) + .06), (PI, 0, 0)
            o.scale = (1, 1, 1.) if k < .95 and y < 5.6 else (.001,) * 3
        for o, x, a in DB:
            f = (lt * 1.7 + a) % 1
            y = lerp(-1.7, 7.5, k) - .6
            o.location = (-.6 + x + x * f, y - .3 * f, floor_(k, y) + 2.2 * f - 2.6 * f * f)
            o.scale = (1.0 if k < .95 and y < 5.6 else .001,) * 3
        cam((lerp(2.6, -.2, ease(u)), lerp(-5.6, -5.2, u), lerp(1.9, 2.7, u)), (lerp(-.3, -.6, u), .6, lerp(-.5, -.95, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """And where is this valley now? He walks over a lawn with a magnifying glass as big as himself, lifts the corner of the grass like a carpet, and looks under it."""
    H_.air("day", tgt=(0, 0, .9), sunx=-13, y=60, z=-6)
    G = K.terrain("gd", TB.painted("mdw", .95, .6, 5.), (60, 50), 170, lambda x, y: .8 * seg(y + 25, 8, 40) * (1 + .6 * K.fbm(x * .12, y * .12, 1, 4)) - .03)
    G.location.y = 25 - 4
    TB.paint(G, lambda c, nn: TB.mix((.16, .36, .04), (.34, .46, .08), .5 + K.fbm(c.x * .5, c.y * .5, 0, 3)))
    trees([(-3.5, 5, .1, 1.5), (4.0, 6.5, .1, 1.8), (-6, 9, .2, 2.), (1.2, 11, .3, 2.)])
    n, m = 40, 30
    CP = K.mesh("lw", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("lwn", (.20, .44, .05), .95, bump=1., bscale=30, col2=(.34, .52, .08), cscale=4), None)
    CP.modifiers.new("t", "SOLIDIFY").thickness = .05
    HO = K.prim("cube", "ho", K.pbr("hol", (.05, .028, .016), .95, bump=.6, bscale=10), None, loc=(.75, -.15, .012), scale=(.85, .62, .004), size=2)
    b = H_.burghi()
    MG = K.empty("mg", (0, 0, 0))
    K.prim("torus", "mg", H_.GOLD(), MG, loc=(0, 0, .42), rot=(PI / 2, 0, 0), major_radius=.26, minor_radius=.028, major_segments=70)
    K.prim("cylinder", "mg", K.pbr("mgg", (.85, 1, .97), .02, coat=1., alpha=.15), MG, loc=(0, 0, .42), rot=(PI / 2, 0, 0), radius=.25, depth=.02, vertices=60)
    K.tube("mg", [(0, 0, .16), (0, 0, .0), (0, 0, -.22)], .032, WOOD(), MG)
    EW = [(H_.Z5.eyes(None, .05, .065, .12, .06)) for _ in range(1)]

    def anim(t, lt, u):
        k = ease(seg(lt, .45, 1.1))
        co = []
        for j in range(m):
            for i in range(n):
                q, y = i / (n - 1), lerp(-.80, .50, j / (m - 1))
                L = 1.75 * (1 - q)                                                         # distance from the hinge on the right
                a = 2.0 * k * (1 - q) ** .6
                co += (1.62 - L * math.cos(a * .55), y, .04 + L * math.sin(a * .55) * .75)
        CP.data.vertices.foreach_set("co", co)
        CP.data.update()
        place(b, lerp(-1.3, -.50, ease(seg(lt, 0, .5))), .05, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.6, -.6), wide=.6, brow=.3, yaw=-.05, nod=.24 * k, tilt=.10 * k, arms=(1.4, lerp(1.1, 1.75, k)), blink=lt - 1.)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        MG.location, MG.rotation_euler = (p.x, p.y - .03, p.z + .05), (.2, .12 * math.sin(lt * 3) + .2, .2)
        H_.Z5.look(EW[0], -.6, .3, .05, 9 if k > .9 else 0, .3)
        for e, _ in EW[0]:
            e.location.x = 1.05 + (.065 if e is EW[0][1][0] else -.065)
            e.location.z = .12
            e.scale = tuple(s * (k > .6) + .0005 for s in e.scale)
        cam((lerp(-1.9, .1, ease(u)), lerp(-3.1, -3.7, u), lerp(1.5, 1.05, u)), (lerp(-.15, .15, u), 0, lerp(1.0, .92, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


HC = ((.86, .52, .20), (.92, .84, .62), (.76, .30, .10), (.12, .40, .36), (.94, .66, .22))


def house(x, y, z_, s=1., k=0, par=None, h=1.):
    E = K.empty("hs", (x, y, z_), par)
    E.scale = (s,) * 3
    K.prim("cube", "hs", K.pbr("hsw%d" % (k % 5), HC[k % 5], .85, bump=.2, bscale=20), E, loc=(0, 0, .45 * h), scale=(.32, .28, .45 * h), size=2, bevel=.01)
    K.prim("cone", "hs", K.pbr("hsr%d" % (k % 2), ((.55, .14, .04), (.03, .22, .21))[k % 2], .8, bump=.6, bscale=16), E, loc=(0, 0, .90 * h + .17), rot=(0, 0, PI / 4), scale=(1, .9, 1), radius1=.52, radius2=0, depth=.36, vertices=4)
    wl = K.pbr("hsl", (1, .80, .42), .4, emit=(1, .64, .22), es=2.4)
    for r in range(int(2 * h)):
        for c in (-.15, .15):
            K.prim("cube", "hs", wl, E, loc=(c, -.283, .32 + .34 * r), scale=(.055, .004, .08), size=2)
    K.prim("cube", "hs", WOOD(), E, loc=(0, -.284, .10), scale=(.06, .006, .10), size=2)
    return E


def s_buried(S, T):
    """Buried! The camera sinks from the lit windows of an evening town through the pavement: under it, V-shaped, a canyon filled to the brim with layers of mud, shells and sand; a man in a bathtub at the top sings and notices nothing."""
    H_.air("dusk", tgt=(0, 0, 0), sunx=9, y=60, z=-14)
    n = 170
    xs = np.linspace(-9, 9, n)
    D = 6.4
    vz = lambda x: -D * max(0, 1 - abs(x - .3 - .25 * math.sin(x * 2)) / 3.1) ** .75 + .10 * K.fbm(x * 2, 1, 0, 4) * (abs(x) < 3.2)
    def poly(zt, zb, m, y):
        K.mesh("pl", [(x, y, zt(x)) for x in xs] + [(x, y, zb(x)) for x in xs], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m, None, smooth=False)
    rk = TB.painted("rkf", .95, .9, 4.)
    N2 = 60
    R_ = K.mesh("rk", [(x, .0, lerp(vz(x) if abs(x) < 3.4 else 0, -12, j / N2)) for j in range(N2 + 1) for x in xs], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(N2) for i in range(n - 1)], rk, None, smooth=False)
    TB.paint(R_, lambda c, nn: tuple(.8 * q for q in H_.strata(c.z, c.x, c.y, .75)[:3]))
    cs = ((.08, .30, .28), (.16, .38, .32), (.42, .46, .22), (.05, .24, .24), (.62, .52, .22), (.12, .34, .30), (.72, .56, .26))
    for k in range(7):
        a, b_ = -D + .02 + D * (k + 1) / 7 if k < 6 else 0., -D + D * k / 7
        poly(lambda x, a=a: max(vz(x), a + .05 * math.sin(x * 2 + k)) if a < -.01 else 0., lambda x, b_=b_: max(vz(x), b_ + .05 * math.sin(x * 2 + k - 1)) if b_ > -D + .01 else vz(x), K.pbr("fil%d" % k, cs[k], .9, bump=.8, bscale=6, col2=tuple(.8 * q for q in cs[k]), cscale=2.), .02 - .002 * k)
    q = random.Random(6)
    for i in range(40):                                                                    # shells and bones in the fill
        z_ = q.uniform(-5.4, -.6)
        w = 3.1 * (1 - (-z_ / D) ** 1.33) - .3
        x = .3 + q.uniform(-w, w)
        if i % 4:
            K.prim("torus", "sh", K.pbr("shl%d" % (i % 2), ((.96, .82, .58), (.95, .50, .16))[i % 2], .5), None, loc=(x, -.02, z_), rot=(PI / 2, 0, q.random()), major_radius=q.uniform(.05, .10), minor_radius=.025, major_segments=24)
        else:
            K.tube("bo", [(x - .16, -.02, z_), (x, -.03, z_ + .02), (x + .16, -.02, z_ + .01)], .03, K.pbr("bon", (.95, .90, .74), .7), None, [1.8, .8, 1.8])
    K.mesh("tp", [(-9, 0, .0), (9, 0, .0), (9, 7, .0), (-9, 7, .0)], [(0, 1, 2, 3)], K.pbr("pav", (.50, .36, .22), .85, bump=.6, bscale=7), None, smooth=False)
    for i in range(13):
        house(-4.8 + .8 * i, .55 + .15 * (i % 2), 0, 1., i, h=(1., 1.4, 1.2)[i % 3])
        if i % 2:
            house(-4.6 + .8 * i, 2.2, 0, 1.2, i + 2, h=1.6)
    TW = K.empty("tw", (.7, 1.9, 0))
    K.prim("cube", "tw", K.pbr("hsw1", HC[1], .85, bump=.2, bscale=20), TW, loc=(0, 0, 1.3), scale=(.30, .30, 1.3), size=2, bevel=.02)
    K.prim("cone", "tw", K.pbr("hsr1", (.03, .22, .21), .8), TW, loc=(0, 0, 3.0), rot=(0, 0, PI / 4), radius1=.48, radius2=0, depth=.9, vertices=4)
    K.prim("cylinder", "tw", K.pbr("clk", (1, .92, .70), .4, emit=(1, .74, .34), es=2.), TW, loc=(0, -.31, 2.2), rot=(PI / 2, 0, 0), radius=.20, depth=.02, vertices=40)
    F = TB.Farmer((-.55, .06, .28), 0, (.90, .84, .66), .62, False)
    V.lathe("tb", [(0, .0), (.30, .02), (.38, .30), (.40, .30), (.33, .0), (0, -.02)], K.pbr("tub", (.94, .90, .78), .18, coat=1.), None, n=50, sx=1.3).location = (-.55, .02, .02)
    FO = [K.prim("ico_sphere", "fo", FOA(), None, loc=(-.55 + .11 * (i - 3), -.16 + .05 * (i % 3), .33), scale=(.09, .09, .06), subdivisions=3) for i in range(7)]
    L = K.light("AREA", (-2.5, -6, 2), 420, (1, .82, .55), 2.4, (0, 0, 0))
    L.visible_glossy = False
    L2 = K.light("AREA", (3, -6, 0), 260, (.5, .95, .85), 2.4, (0, 0, 0))
    L2.visible_glossy = False
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .12, d * .66))
        cz = lerp(.75, -2.3, k)
        dist = lerp(-3.0, -10.4, k)
        L.location.z, L2.location.z = cz + 2.5, cz + .5
        w = math.sin(lt * 8)
        F.pose(t, look=(0, .8), mouth=.5 + .5 * w, arms=(2.7 + .25 * w, 2.7 - .25 * w), nod=-.18, yaw=.2 * math.sin(lt * 3), blink=9)
        cam((lerp(-1.6, .6, u), dist, cz + .35), (lerp(-.5, .3, k), 0, cz + lerp(-.05, -.35, k)), 24, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_street(S, T):
    """A city over a hole?! Who allowed this? On the street he clings to a lamp post with arms and wheel and dares not touch the ground; a small woman with a shopping net walks past and wonders."""
    H_.air("dusk", tgt=(0, 0, 1.1), sunx=-9, y=60, z=-6)
    K.mesh("gd", [(-30, -8, 0), (30, -8, 0), (30, 40, 0), (-30, 40, 0)], [(0, 1, 2, 3)], K.pbr("cob", (.46, .33, .20), .8, bump=1.2, bscale=14, col2=(.30, .20, .12), cscale=9), None, smooth=False)
    for i in range(9):
        house(-6.4 + 1.6 * i, 3.4 + .3 * (i % 2), 0, 2.0, i + 1, h=(1.4, 1.1, 1.7)[i % 3])
    LP = K.empty("lp", (.15, .25, 0))
    dk = K.pbr("lmp", (.02, .10, .10), .35, .6, coat=.4)
    K.tube("lp", [(0, 0, 0), (0, 0, 1.5), (0, 0, 3.0)], .05, dk, LP, [1.6, 1, .9])
    K.prim("cylinder", "lp", dk, LP, loc=(0, 0, .10), radius=.16, depth=.20, vertices=40, bevel=.02)
    K.prim("uv_sphere", "lp", K.pbr("lpg", (1, .85, .5), .3, emit=(1, .66, .26), es=3.2), LP, loc=(0, 0, 3.12), radius=.19, segments=30, ring_count=18)
    K.light("POINT", (.15, -.15, 2.85), 90, (1, .72, .36), .2)
    b = H_.burghi()
    F = TB.Farmer((2.4, -.45, 0), -.6, (.70, .14, .03), 1.25, True)
    NT = K.prim("ico_sphere", "nt", K.pbr("org", (1, .46, .03), .5, bump=.5, bscale=30), None, subdivisions=3, radius=.10)
    MH = K.prim("cylinder", "mh", K.pbr("mhl", (.10, .10, .09), .5, .7, bump=.6, bscale=16), None, loc=(-1.05, -.6, .01), radius=.32, depth=.02, vertices=50)

    def anim(t, lt, u):
        sl = .30 * ((lt * .55) % 1)
        s = T.amp(t, "B")
        place(b, -.22, .10, .95 - sl * .6 + .05 * math.sin(lt * 9), .30)
        b.rotation_euler.y = .16 + .03 * math.sin(lt * 9)
        C.act(t, s, look=(.1, -.9 + 1.0 * seg(lt, 1.2, 1.5)), wide=1., brow=-.9, nod=.14 - .14 * seg(lt, 1.2, 1.5), arms=(1.3, 1.7), blink=lt - 1.2, shake=.6)
        x = lerp(2.6, -.6, u)
        F.E.location, F.E.rotation_euler.z = (x, -.55, 0), -1.0 + .9 * seg(lt, 1.1, 1.6)
        F.pose(t, look=(.1, .8), wide=.3, yaw=.6 * math.sin(lt * 1.3), hop=.05 * abs(math.sin(lt * 7)), arms=(.6, .3 * math.sin(lt * 7)), nod=-.12, blink=lt - 1.6)
        NT.location = (x - .15, -.72, .34 + .02 * math.sin(lt * 7))
        cam((lerp(-1.9, .5, ease(u)), lerp(-4.2, -4.6, u), lerp(.6, 1.35, u)), (lerp(.05, .15, u), .1, lerp(1.45, 1.38, u)), 23, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_brother(S, T):
    """Under the Nile its big brother. Above, a small blue river with palms and a white sail; the cut goes down, two rods and a half, one per kilometre, through dark layers, and at the bottom sleeps a giant river, its head on its coils, and snores bubbles."""
    H_.air("day", tgt=(0, 0, 0), sunx=9, y=60, z=-14)
    n = 170
    xs = np.linspace(-9, 9, n)
    D = 7.5
    vz = lambda x: -D * min(1, max(0, 1 - abs(x + .2 * math.sin(x * 2)) / 3.5) * 1.9) ** .60 + .12 * K.fbm(x * 2, 1, 0, 4) * (abs(x) < 3.6)
    N2 = 60
    R_ = K.mesh("rk", [(x, .0, lerp(vz(x) if abs(x) < 3.7 else 0, -13, j / N2)) for j in range(N2 + 1) for x in xs], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(N2) for i in range(n - 1)], TB.painted("rkf", .95, .9, 4.), None, smooth=False)
    TB.paint(R_, lambda c, nn: tuple(.85 * q for q in H_.strata(c.z, c.x, c.y, .85)[:3]))
    def fill(zt, zb, m, y):
        K.mesh("fl", [(x, y, max(vz(x), zt)) for x in xs] + [(x, y, max(vz(x), zb)) for x in xs], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m, None, smooth=False)
    cs = ((.30, .17, .08), (.40, .26, .12), (.26, .15, .07), (.46, .30, .12), (.34, .20, .09))
    for k in range(5):
        fill(-.05 - .92 * k, -.05 - .92 * (k + 1), K.pbr("mdf%d" % k, cs[k], .95, bump=.9, bscale=6, col2=tuple(.75 * q for q in cs[k]), cscale=2.), .02)
    K.mesh("cv", [(-5, 1.0, -8.5), (5, 1.0, -8.5), (5, 1.0, -3.6), (-5, 1.0, -3.6)], [(0, 1, 2, 3)], K.pbr("cvb", (.08, .055, .03), .95, bump=1., bscale=5), None, smooth=False)
    G = K.mesh("tp", [(-9, 0, 0), (9, 0, 0), (9, 9, .2), (-9, 9, .2)], [(0, 1, 2, 3)], K.pbr("grs", (.24, .44, .06), .95, bump=.6, bscale=7, col2=(.70, .54, .22), cscale=.5), None, smooth=False)
    NL = K.mesh("nl", [(-.75, -.01, .02), (.75, -.01, .02), (1.3, 9, .22), (.2, 9, .22)], [(0, 1, 2, 3)], WTR(), None, smooth=False)
    K.mesh("nf", [(-.75, -.012, .02), (.75, -.012, .02), (.4, -.012, -.22), (-.4, -.012, -.22)], [(3, 2, 1, 0)], WTR(), None, smooth=False)
    PM = [TB.palm((x, y, .02), s, None, l, i) for i, (x, y, s, l) in enumerate(((-1.5, .5, .75, .2), (1.6, .7, .8, -.2), (-2.6, 1.6, .9, .1), (2.8, 1.8, 1.0, -.1), (-1.9, 3.5, 1.1, .2)))]
    BT = K.empty("bt", (0, .9, .06))
    H_.rowboat((0, 0, 0), (0, 0, 0), .42, (.80, .30, .04)).parent = BT
    K.tube("bt", [(0, 0, 0), (0, 0, .5), (0, 0, 1.0)], .015, WOOD(), BT)
    K.mesh("bt", [(0, 0, .25), (0, 0, 1.0), (.55, .06, .35)], [(0, 1, 2)], K.pbr("cre", H_.CREAM, .6), BT, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .01
    R = River(.62)
    R.H.scale = (1.15,) * 3
    BB = [(K.prim("uv_sphere", "bb", K.pbr("bbl", (.85, 1, .95), .02, coat=1., alpha=.35), None, segments=20, ring_count=12), i / 4) for i in range(4)]
    RD = []
    for i, L_ in enumerate((1., 1., .5)):
        E = K.empty("km", (2.55, -.14, -.05 - 2.75 * i))
        K.tube("km", [(0, 0, -.05), (0, 0, -1.37 * L_), (0, 0, -2.70 * L_)], .05, K.pbr("kmr%d" % (i % 2), ((.80, .10, .02), (.02, .28, .27))[i % 2], .4, coat=.5), E)
        for z_ in (-.03, -2.72 * L_):
            K.prim("uv_sphere", "km", H_.GOLD(), E, loc=(0, 0, z_), radius=.10, segments=24, ring_count=14)
        RD.append(E)
    PL = K.light("POINT", (-.3, -1.6, -5.2), 130, (.45, 1, .85), .4)
    L = K.light("AREA", (-2.5, -6, 2), 420, (1, .84, .60), 2.4, (0, 0, 0))
    L.visible_glossy = False
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .10, d * .62))
        cz = lerp(.75, -4.0, k)
        L.location.z = cz + 2.5
        br = math.sin(lt * 1.9)
        def path(s):                                                                       # coiled on the bottom, the head on top
            a = 1.0 + s * 3.4 * PI
            r = lerp(1.35, .20, s)
            return (r * 1.05 * math.cos(a) - .10, .35 + .20 * math.sin(a) - .35 * s, lerp(-6.9, -5.75, s) + .05 * br * (.3 + s))
        R.pose(path, t * .25, look=(0, 0), mouth=.25 + .20 * br, blink=.09, w=1 + .03 * br)
        R.H.rotation_euler = (.12, -.22, 0)
        for e, p_ in R.eyes:
            e.scale.z = .07
        for o, a in BB:
            f = (lt * .42 + a) % 1
            o.location, o.scale = (.25 + .5 * f + .06 * math.sin(f * 9), -.6, -5.2 + 1.5 * f), (.04 + .15 * f,) * 3
        BT.location.x = .10 * math.sin(lt * 1.3)
        BT.rotation_euler.y = .06 * math.sin(lt * 2)
        for i, E in enumerate(RD):
            v = lt - d * (.22 + .17 * i)
            E.scale = (1, 1, max(.001, min(1, v / .3)) if v > 0 else .001)
        cam((lerp(-1.3, .5, u), lerp(-4.2, -8.9, k), cz + .3), (lerp(0, .15, k), 0, cz + lerp(.0, .15, k)), 24, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_all(S, T):
    """So nobody stole it. Everybody fell with it! At the foot of a cliff they lie in one heap: the river with a plaster, the boat upside down, the fish in her bowl, crabs, the camel's legs in the air; he on top with a small white flag."""
    H_.air("dusk", tgt=(0, 0, .9), sunx=-11, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 9, 49, 130)
    H_.rowboat((-.55, .45, .52), (2.9, .15, .4), 1.25, (.02, .28, .28))
    H_.rowboat((.95, .65, .35), (1.2, .5, -.5), 1.0, (.80, .34, .04))
    R = River(.30)
    CM = H_.Camel((1.2, .25, 1.15), -.5, .75)
    F = H_.Fish((-1.45, -.25, 0), .35, .95, cart=False, case=False)
    CR = H_.crabs(4, (-.6, -.75, 0), 1.25)
    H_.suitcase((.35, -.55, .0), 1.1, (.70, .14, .03), None, .5)
    H_.suitcase((-1.0, .15, .05), .9, (.02, .28, .27), None, -.7)
    b = H_.burghi()
    FG = K.empty("fg", (0, 0, 0))
    K.tube("fg", [(0, 0, -.2), (0, 0, .2), (0, 0, .62)], .014, WOOD(), FG)
    n = 12
    CL = K.mesh("fg", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("cre", H_.CREAM, .6), FG)

    def anim(t, lt, u):
        def path(s):
            return (lerp(2.6, -.35, s) + .0, .55 - .95 * s + .25 * math.sin(s * 7), .30 + 1.05 * math.sin(PI * min(1, s * 1.05)) ** .8 * (1 - .35 * s) + .02 * math.sin(lt * 5 + s * 9))
        R.pose(path, t, look=(.3 * math.cos(lt * 5), .3 * math.sin(lt * 5)), wide=.3, mouth=.15, blink=lt - .8)
        CM.E.rotation_euler = (0, 2.6, -.4)
        g = lt * 7
        CM.pose(t, look=(.4, .2), mouth=.8, legs=[(.6 * math.sin(g + i * 1.6), .5 * math.cos(g + i * 1.6)) for i in range(4)], blink=lt - 1.2)
        F.pose(t, look=(.2, .6), wide=.7, yaw=.2 * math.sin(lt * 3), sad=.5, blink=lt - 1.5)
        for i, (E, mv, h) in enumerate(CR):
            mv(lt * 1.3 + i, .6)
        s = T.amp(t, "B")
        w = math.sin(lt * 7)
        place(b, -.55, .30, .56 + .03 * abs(w), .10 * w)
        b.rotation_euler.y = .08 * math.sin(lt * 4)
        C.act(t, s, look=(0, .1), wide=.6, brow=1., yaw=.12 * math.sin(lt * 3), arms=(1.3, 2.6 + .2 * w), blink=lt - 1.4)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        FG.location, FG.rotation_euler = (p.x, p.y - .02, p.z), (0, .30 * w, 0)
        co = []
        for i in range(n):
            q = i / (n - 1)
            y = .06 * math.sin(q * 6 - lt * 12) * q
            co += (.42 * q, y, .60 - .03 * q, .42 * q, y, .32 - .03 * q)
        CL.data.vertices.foreach_set("co", co)
        CL.data.update()
        cam((lerp(2.0, -.4, ease(u)), lerp(-4.2, -5.0, u), lerp(.7, 1.7, u)), (lerp(.05, .05, u), .1, lerp(1.15, 1.25, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim
