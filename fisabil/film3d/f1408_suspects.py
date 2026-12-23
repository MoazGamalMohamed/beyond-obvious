"""FILM 14, scene 8: who shook the bottle?

Lines: 0 B so who shook the bottle? | 1 Z perhaps rocks that fell from this mountain | 2 B or a strong wind that shook her water! | 3 Z or a sudden cold that made the surface water dive | 4 B which of them did it? |
5 Z to this day nobody knows | 6 Z it is enough that a little of the bottom water rises; then it pulls the rest after it | 7 B like a train! Every wagon pulls its sister!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 3, "Smithsonian Magazine"), (5, 5, "IFLScience")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_row)), dict(t0=w(1) - .3, f=live(s_rock)), dict(t0=w(2) - .3, f=live(s_wind)), dict(t0=w(3) - .3, f=live(s_cold)), dict(t0=w(4) - .3, f=live(s_which)), dict(t0=w(5) - .3, f=live(s_dark)),
            dict(t0=w(6) - .3, f=live(s_first)), dict(t0=w(7) - .3, f=live(s_train))]


class Stone:
    """Suspect one: a heavy boulder with a low brow. 1.2 high. set(t, look, wide, talk, brow)"""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("sto", loc)
        E.scale = (s,) * 3
        m = L.mat("sto", (.20, .19, .13), .92, bump=1., bscale=8, col2=(.10, .13, .07), cscale=1.8)
        B = self.B = K.empty("sb", (0, 0, .60), E)
        L.blob(B, (0, 0, 0), .60, m, 3, .98, .16, 5)
        L.blob(B, (0, -.42, .30), .30, m, 5, .34, .16, 4)
        self.Y = Q.eyes(B, .095, .125, -.555, .12)
        self.M = K.prim("uv_sphere", "vmo", L.mat("vmo", (.10, .012, .004), .6), B, loc=(0, -.60, -.14), scale=(.13, .04, .02), segments=30, ring_count=18)
        for i in range(5):
            L.blob(B, (-.34 + .15 * i, -.10 + .05 * (i % 2), .52 - .03 * abs(i - 2)), .11, L.mat("mos", (.10, .28, .04), .95, bump=1., bscale=30), 10 + i, .5, .3, 3)

    def set(self, t, look=(0, 0), wide=0., talk=0., yaw=0., rock=0.):
        self.B.rotation_euler = (0, .05 * math.sin(t * 1.3) + rock, yaw)
        bl = .08 if (t % 3.4) < .10 else 1
        for q, p in self.Y:
            q.scale, q.rotation_euler = (1 + .1 * wide, 1, (.8 + .3 * wide) * bl), (-.5 * look[1], 0, .7 * look[0])
        self.M.scale = (.13 - .03 * talk, .04, .016 + .05 * talk)


class Wind:
    """Suspect two: a wind, a long curl of air that ends in a round face with full cheeks. set(t, look, blow)"""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("wnd", loc)
        E.scale = (s,) * 3
        m = self.m = K.pbr("wdm", (.62, .90, .74), .45, alpha=.80, coat=.3, emit=(.5, .9, .7), es=.10, sss=.3)
        H = self.H = K.empty("wh", (0, -.05, 1.0), E)
        K.prim("uv_sphere", "wd", m, H, scale=(.40, .36, .36), segments=60, ring_count=40)
        self.C = [K.prim("uv_sphere", "wd", m, H, loc=(s_ * .24, -.24, -.10), radius=.15, segments=36, ring_count=24) for s_ in (-1, 1)]
        for i in range(5):
            a = -.7 + .35 * i
            K.tube("wd", [(.22 * math.sin(a), .02, .30 + .04 * math.cos(a)), (.34 * math.sin(a) + .06, .08, .44), (.40 * math.sin(a) + .20, .12, .46), (.42 * math.sin(a) + .24, .12, .40)], .055, m, H, [1.2, 1, .6, .2])
        self.Y = Q.eyes(H, .080, .115, -.315, .07)
        self.M = K.prim("uv_sphere", "vmo", L.mat("vmo", (.10, .012, .004), .6), H, loc=(0, -.375, -.13), scale=(.05, .04, .05), segments=30, ring_count=18)
        self.T = [K.tube("wt", [(0, 0, 0)] * 14, .085, m, E, list(np.linspace(1.3, .10, 14))) for _ in range(2)]

    def set(self, t, look=(0, 0), wide=0., blow=0., yaw=0.):
        self.H.rotation_euler = (0, .10 * math.sin(t * 1.9), yaw)
        self.H.location = (.05 * math.sin(t * 1.5), -.05, 1.0 + .05 * math.sin(t * 2.2))
        for k, o in enumerate(self.T):
            for i, p in enumerate(o.data.splines[0].bezier_points):
                q = i / 13
                a = q * 9.5 - t * 3.2 + k * PI
                r = .34 * (1 - q) ** .8 + .03
                p.co = (r * math.cos(a), .05 + r * math.sin(a), .92 - .92 * q)
        bl = .08 if (t % 2.9) < .10 else 1
        for q, p in self.Y:
            q.scale, q.rotation_euler = (1, 1, (1 + .2 * wide) * bl), (-.5 * look[1], 0, .7 * look[0])
        for c in self.C:
            c.scale = (1 + .35 * blow,) * 3
        self.M.scale = (.05 - .015 * blow, .04, .03 + .02 * blow)


class Cold:
    """Suspect three: a small cold cloud with a scarf and icicles, it shivers. set(t, look)"""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("cld", loc)
        E.scale = (s,) * 3
        m = L.mat("clo", (.74, .88, .80), .95, bump=.4, bscale=10, sss=.4)
        B = self.B = K.empty("cb", (0, 0, 1.0), E)
        for i, (x, y, z, r) in enumerate(((0, 0, 0, .38), (-.36, .03, -.06, .27), (.36, .03, -.07, .28), (-.17, .02, .22, .27), (.20, .03, .20, .25), (-.58, .05, -.12, .17), (.58, .05, -.13, .17))):
            L.blob(B, (x, y, z), r, m, 20 + i, .92, .10, 4)
        self.Y = Q.eyes(B, .080, .115, -.340, .06)
        self.M = K.tube("vmo", [(-.07, -.385, -.10), (-.03, -.40, -.085), (0, -.40, -.105), (.03, -.40, -.085), (.07, -.385, -.10)], .011, L.mat("vmo", (.10, .012, .004), .6), B)
        ic = L.mat("ice", (.62, .95, .88), .05, coat=1., alpha=.7)
        for i in range(8):
            K.prim("cone", "ice", ic, B, loc=(-.49 + .14 * i, -.05 + .04 * (i % 2), -.36 - .04 * (i % 3)), rot=(PI, 0, 0), radius1=.045, radius2=.002, depth=.17 + .06 * (i % 3), vertices=16)
        sc = L.mat("clsc", (.80, .30, .03), .85, bump=.6, bscale=40)
        K.tube("sc", [(-.56, -.20, -.20), (-.25, -.36, -.27), (.10, -.39, -.27), (.42, -.30, -.22), (.62, -.12, -.17)], .062, sc, B, [.7, 1, 1.1, 1, .7])
        self.S = K.tube("sc", [(.22, -.40, -.26), (.25, -.42, -.42), (.24, -.40, -.60)], .058, sc, B, [1., 1.1, 1.])

    def set(self, t, look=(0, 0), wide=0., yaw=0., shiver=1.):
        self.B.location = (.012 * math.sin(t * 41) * shiver, 0, 1.0 + .05 * math.sin(t * 1.7))
        self.B.rotation_euler = (0, .04 * math.sin(t * 1.4), yaw)
        bl = .08 if (t % 3.7) < .10 else 1
        for q, p in self.Y:
            q.scale, q.rotation_euler = (1, 1, (1 + .2 * wide) * bl), (-.5 * look[1], 0, .7 * look[0])


def yard(k=1., lamp=True):
    """The place of the line-up: a high wall of planks with measuring stripes, wet ground, one hanging lamp, rain."""
    K.world((.012, .022, .018), 1)
    K.mesh("yfl", [(-14, -8, 0), (14, -8, 0), (14, 4, 0), (-14, 4, 0)], [(0, 1, 2, 3)], K.pbr("yfl", (.05, .065, .045), .22, bump=.5, bscale=5, coat=.6, col2=(.09, .10, .06), cscale=1.2))
    q = random.Random(2)
    for i in range(44):
        Q.box((-6.6 + .306 * i, 1.5 + q.uniform(-.015, .015), 1.7), (.146, .04, 1.9), L.mat("ypl", (.24, .15, .06), .85, bump=.7, bscale=9, col2=(.13, .085, .035), cscale=2.), None, (0, 0, q.uniform(-.01, .01)), .01)
    for i in range(7):
        Q.box((0, 1.445, .40 + .40 * i), (6.6, .006, .012 if i % 2 else .028), L.mat("yst", (.86, .74, .46), .7), bev=.001)
    LA = K.empty("lam", (0, -.55, 4.1))
    br = L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20)
    K.tube("lm", [(0, 0, 0), (0, 0, -1.05)], .010, L.mat("ste", (.03, .10, .08), .4), LA)
    V.lathe("lm", [(.03, -1.02), (.05, -1.08), (.28, -1.26), (.29, -1.28), (.26, -1.27), (.04, -1.11)], br, LA, n=50)
    K.prim("uv_sphere", "lm", K.pbr("lmb", (1, .7, .3), .4, emit=(1, .60, .22), es=6.), LA, loc=(0, 0, -1.22), radius=.075, segments=24, ring_count=16)
    SP = K.light("SPOT", (0, 0, -1.2), 900 * k, (1, .70, .36), .12, (0, 0, -4), LA, 104, .5)
    SP.visible_glossy = False
    K.light("AREA", (-4.2, -4.2, 3.4), 230 * k, (.35, 1, .75), 2.2, (0, .5, .8)).visible_glossy = False
    K.light("AREA", (4.4, -3.6, 2.4), 120 * k, (.55, 1, .70), 2., (0, .5, .8)).visible_glossy = False
    n = 520
    r = np.random.default_rng(3)
    X = r.uniform((-6, -3.0, 0), (6, 1.3, 5), (n, 3))
    m = K.pbr("rnm", (.75, 1, .85), .2, alpha=.38, emit=(.6, 1, .8), es=.18)
    o = K.mesh("rn", np.zeros((n * 4, 3)), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], m)
    o.visible_shadow = False
    D = W.Dots(150, (.8, 1, .85), .4, "spl")
    d0, dp = r.uniform((-5, -2.6), (5, 1.2), (150, 2)), r.uniform(0, 1, 150)

    def f(t, sw=.12):
        LA.rotation_euler = (0, sw * math.sin(t * 1.9), 0)
        z = (X[:, 2] - t * 7.5) % 5
        P = np.zeros((n, 4, 3))
        for j, (dx, dz) in enumerate(((-.004, 0), (.004, 0), (.020, .20), (.012, .20))):
            P[:, j, 0], P[:, j, 1], P[:, j, 2] = X[:, 0] + dx, X[:, 1], z + dz
        o.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        o.data.update()
        k_ = (dp + t * 2.4) % 1
        D.set(np.stack([d0[:, 0], d0[:, 1], .01 + .10 * k_ * (1 - k_) * 4], 1), .010 * (1 - k_))
    return f, LA, SP


def s_row(S, T):
    """So who shook the bottle? Rain, a wall with measuring stripes, a swinging lamp: three stand in a row, a stone, a wind and a cold cloud; Burghi rolls past them with a face like a general."""
    f, LA, SP = yard()
    ST, WI, CO = Stone((-1.75, .75, 0), 1.), Wind((0, .75, 0), 1.), Cold((1.75, .75, 0), 1.)
    b = L.burghi()

    def anim(t, lt, u):
        f(t)
        x = lerp(-2.6, 1.3, ease(seg(u, -.05, .85)))
        k = ease(seg(u, .80, .95))
        ST.set(t, (.5 * (x + 1.75), 0), .2)
        WI.set(t, (.5 * x, 0), .3)
        CO.set(t, (.5 * (x - 1.75), 0), .5)
        bu(T, t, lt, b, x, -.75, lerp(1.35, .25, k), z=0, look=(lerp(.5, 0, k), .05), wide=.1, brow=-.9, arms=(.6, .6), blink=lt - 2.)
        L.visor(0)
        cam((lerp(-2.6, 1.0, ease(u)), lerp(-5.3, -4.5, u), lerp(1.0, 1.5, u)), (lerp(-1.1, .3, ease(u)), .4, lerp(1.12, 1.05, u)), 29, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_rock(S, T):
    """Perhaps rocks that fell from this mountain. A cliff with a fresh light scar; the big stone rubs its eyes, tips over the edge, turns twice in the air and goes into the lake with a tower of water."""
    W_ = L.Country("day", (.004, .20, .19), c=(-1.4, 8.4), r=(7.4, 7.2), h=hcl, seed=12., grass=600, clear=((-3, 3), (-9, 2)), trees=24)
    ST = Stone((0, 0, 0), .95)
    n = 240
    D = W.Dots(n, (.85, 1, .90), .4, "spl")
    q = np.random.default_rng(5)
    a, v, w = q.uniform(0, 6.3, n), q.uniform(.2, 2.0, n), q.uniform(3., 7.5, n)
    er = K.pbr("scr", (.62, .36, .14), .9, bump=.9, bscale=5, col2=(.42, .22, .08), cscale=1.4)
    SC = K.prim("ico_sphere", "scr", er, None, loc=(4.35, 6.6, 3.1), scale=(.8, 1.0, 1.25), subdivisions=5)
    IM = Vector((2.6, 5.6, 0))

    def anim(t, lt, u):
        fz = seg(u, .36, .66)
        aft = max(0, (u - .66) * lt / max(u, 1e-3))
        W_.wave(lambda X, Y: .008 * np.sin(X * 2 + t) * np.sin(Y * 1.8 - t) + (aft > 0) * .16 * np.sin(4 * np.hypot(X - IM.x, Y - IM.y) - aft * 13) * np.exp(-.45 * np.hypot(X - IM.x, Y - IM.y)) * np.exp(-aft * .7))
        W_.grass.set(t)
        p0 = Vector((3.95, 6.0, 4.55))
        tip = seg(u, .16, .36)
        if fz <= 0:
            p = p0 + Vector((-.35 * tip, -.2 * tip, .03 * abs(math.sin(lt * 9)) * (tip > 0)))
            r = -.55 * tip ** 2
        else:
            p = Vector((lerp(p0.x - .35, IM.x, fz), lerp(p0.y - .2, IM.y, fz), lerp(p0.z, -.9, fz ** 2)))
            r = -.55 - 7. * fz
        ST.E.location = p
        ST.E.rotation_euler = (0, r, -.35)
        ST.set(t, (-.4, -.7), 1. * (tip > .2), .9 * (tip > .5))
        if aft > 0:
            ST.E.location.z = -4
        z = w * aft - 4.9 * aft * aft
        D.set(np.stack([IM.x + v * aft * np.cos(a), IM.y + v * aft * np.sin(a), np.maximum(-.1, z)], 1), np.where((aft > 0) & (z > -.05), .055, 1e-5))
        cam((lerp(-1.6, -.4, u), lerp(-3.6, -2.8, u), lerp(1.9, 2.3, u)), (lerp(2.9, 1.9, ease(u)), 6, lerp(3.9, 1.7, ease(seg(u, .3, .75)))), 30, roll=lerp(-.05, .05, u) + .02 * math.exp(-aft * 4) * (aft > 0) * math.sin(lt * 50))
        return {}
    return anim


_B = {}


def hcl(x, y):
    """The shore of the lake with a cliff on the right."""
    f = _B.setdefault("b", L.basin((-1.4, 8.4), (7.4, 7.2), 1., amp=1.2, seed=12.))
    z = f(x, y)
    w = ease(seg(x + .25 * math.sin(y * 1.3), 3.0, 3.9)) * ease(seg(y, 3.6, 5.2)) * (1 - seg(y, 12, 16))
    return lerp(z, max(z, 4.4 + .9 * K.fbm(x * .8, y * .8, 2., 4) + .12 * (x - 4)), w)


def s_wind(S, T):
    """Or a strong wind that shook her water! The wind takes a run and blows: waves pile up on one side of the lake, trees bend, and Burghi hangs like a flag from the post of the pier."""
    W_ = L.Country("day", c=(0, 8.6), r=(12, 9.6), seed=13., grass=900, clear=((-3, 3), (-9, 1)), k=.95)
    L.jetty(0, -2.4, 1.0, w=.9)
    K.prim("cylinder", "pst", L.WOOD(), None, loc=(-.35, .1, 1.1), radius=.055, depth=1.7, vertices=24, bevel=.01)
    b = L.burghi()
    b.scale = (.85,) * 3
    WI = Wind((-3.1, 1.6, .5), 1.25)
    n = 170
    r = np.random.default_rng(3)
    X = r.uniform((-6, -1.5, .3), (6, 5, 3.6), (n, 3))
    D = W.Dots(n, (.55, .62, .08), .3, "lvs")
    SR = [K.tube("str", [(0, 0, 0)] * 8, .016, K.pbr("strm", (.85, 1, .90), .6, alpha=.45, emit=(.8, 1, .85), es=.25), None, [.1, .7, 1, 1, 1, 1, .7, .1]) for _ in range(9)]
    for o in SR:
        o.visible_shadow = False

    def anim(t, lt, u):
        k = ease(seg(u, .12, .32))
        W_.wave(lambda X_, Y_: k * (.045 * X_ * .5 + .16 * np.sin(X_ * 1.5 - lt * 5 + .5 * np.sin(Y_)) + .06 * np.sin(X_ * 3.7 - lt * 9 + Y_)) + .006 * np.sin(X_ * 3 + t) - .12 * k)
        W_.grass.set(t * (1 + 3 * k), lambda x, y: (.95 * k + .12 * k * np.sin(t * 9 + x), 0 * y))
        for i, E in enumerate(W_.trees):
            E.rotation_euler.y = k * (.16 + .05 * math.sin(lt * 7 + i))
        WI.set(t, (.7, 0), .2, 1.6 * k, yaw=1.15)
        WI.E.location.x = lerp(-4.6, -2.75, ease(seg(u, 0, .2)))
        fl = .16 * math.sin(lt * 13) * k
        bu(T, t, lt, b, look=(-.4, .5), wide=1., brow=.9, arms=(2.7, 2.7), shake=k, blink=9)
        L.visor(0)
        a = lerp(0, 1.42, k) + fl
        b.location, b.rotation_euler = (lerp(.15, .02, k), .05, lerp(.34, 1.25, k) + .4 * fl), (0, a, .12)
        P = X.copy()
        P[:, 0] = (X[:, 0] + lt * 7 * (.6 + .4 * np.sin(X[:, 2] * 9))) % 12 - 6
        P[:, 2] += .2 * np.sin(lt * 6 + X[:, 1] * 5)
        D.set(P, .030 * k * np.ones(n))
        for i, o in enumerate(SR):
            s0 = ((lt * 1.1 + i * .37) % 1.6) * 7 - 5
            for j, p in enumerate(o.data.splines[0].bezier_points):
                x = s0 + .28 * j
                p.co = (x, -.6 + .7 * (i % 4), 1.0 + .26 * i + .10 * math.sin(x * 1.6 + i))
            o.hide_render = k < .3
        cam((lerp(1.3, -.4, u), lerp(-4.7, -4.2, u), lerp(1.3, 1.7, u)), (lerp(-.55, -.15, u), .3, 1.35), 27, roll=lerp(.03, -.09, k) + .01 * k * math.sin(lt * 23))
        return {}
    return anim


def s_cold(S, T):
    """Or a sudden cold that made the surface water dive. From under the water: above, through the bright skin, the small cloud bends down; the water under it goes milky, gets heavy and falls past us in a long cold curtain."""
    L.under(k=1.)
    H_.gradient((0, 26, -8), (90, 44), [(0, (.001, .012, .012)), (.45, (.008, .10, .075)), (.72, (.05, .34, .22)), (1, (.42, .72, .42))], 1.)
    n = 90
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-3, 16, n))
    sm = K.pbr("skn", (.30, .72, .50), .10, coat=.4, alpha=.45, emit=(.30, .75, .48), es=.42)
    SK = K.mesh("skn", np.stack([X, Y, 0 * X + 3.1], 2).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], sm)
    SK.visible_shadow = False
    CO = Cold((.2, 4.4, 3.25), 1.55)
    K.light("AREA", (0, 0, 2.2), 260, (.75, 1, .80), 3., (.2, 4.4, 4.6)).visible_glossy = False
    m = 150
    M = L.Mist(m, (.70, .96, .84), .040, .16, 6, 3.)
    r = np.random.default_rng(4)
    a, d, p, s = r.uniform(0, 6.3, m), np.sqrt(r.uniform(0, 1, m)), r.uniform(0, 1, m), r.uniform(.35, .75, m)
    DU = W.Dots(200, (.8, 1, .75), .45, "mot")
    DU.set(r.uniform((-5, -1, -2), (5, 9, 3), (200, 3)), np.full(200, .010))

    def anim(t, lt, u):
        z = 3.1 + .05 * np.sin(X * 1.8 + lt * 1.6) * np.sin(Y * 1.5 - lt)
        SK.data.vertices.foreach_set("co", np.stack([X, Y, z], 2).astype(np.float32).ravel())
        SK.data.update()
        CO.E.location.z = 3.25 - .55 * ease(seg(u, 0, .3))
        CO.set(t, (0, -1.), .6)
        P, R_ = [], []
        for i in range(m):
            k = seg(u * 1.5 - .75 * p[i] - .10, 0, .75)
            e = lerp(1.5, .75, min(1, k * 1.5)) + .7 * max(0, k - .6)
            P.append((.2 + e * d[i] * math.cos(a[i] + .8 * k), 4.2 - 1.0 * k + .7 * e * d[i] * math.sin(a[i] + .8 * k), 2.95 - 5.4 * k ** 1.5))
            R_.append(s[i] * (.8 + .7 * k) * seg(u, .08 + .4 * p[i], .22 + .4 * p[i]))
        M.set(P, R_, .85)
        cam((lerp(-1.3, 1.0, u), lerp(-2.4, -2.0, u), lerp(-.2, -.7, u)), (.15, 4, lerp(2.15, .9, ease(u))), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_which(S, T):
    """Which of them did it? The three from near under the lamp; the light swings from one to the next; the stone points with its eyes at the wind, the wind at the cloud, the cloud at the stone."""
    f, LA, SP = yard(1.05)
    ST, WI, CO = Stone((-1.15, .55, .10), 1.), Wind((0, .55, .15), 1.), Cold((1.22, .55, .15), 1.)
    b = L.burghi()

    def anim(t, lt, u):
        f(t, .42)
        g = lambda a: seg(u, a, a + .06)
        ST.set(t, (lerp(0, .95, g(.22)), .1), .8 * g(.22), .5 * g(.22) * abs(math.sin(lt * 9)), .1)
        WI.set(t, (lerp(-.6, .95, g(.42)), 0), .9 * g(.42), .3, .10)
        CO.set(t, (lerp(-.4, -1., g(.62)), .1), 1. * g(.62), -.12)
        bu(T, t, lt, b, -.95 + .5 * u, -1.55, 2.75, z=-.25, look=(0, 0), brow=-.6, arms=(.7, .7))
        L.visor(0)
        cam((lerp(.9, .2, u), lerp(-3.9, -3.4, u), lerp(1.45, 1.55, u)), (lerp(-.1, .12, u), .4, 1.02), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_dark(S, T):
    """To this day nobody knows. Click, the lamp goes out: only three pairs of eyes in the dark, they blink... and then, in the back row, a fourth pair opens."""
    f, LA, SP = yard(1.05)
    ST, WI, CO = Stone((-1.15, .55, .10), 1.), Wind((0, .55, .15), 1.), Cold((1.22, .55, .15), 1.)
    VO = L.Volcano((2.35, .75, 0), -.2, 1.0, rope=False)
    wm = bpy.data.materials.get("c_eyw2") or ST.Y[0][0].children[0].active_material
    ey = K.pbr("eyn", (.95, .92, .80), .3, emit=(.95, .92, .70), es=.9)
    for c in (ST, WI, CO, VO):
        for q, p in c.Y:
            for o in q.children:
                if o.name.startswith("ey") and o != p:
                    o.active_material = ey
    AR = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "AREA"]
    e0 = [o.data.energy for o in AR]
    bulb = bpy.data.materials.get("lmb")

    def anim(t, lt, u):
        on = 1 - seg(u, .20, .215)
        f(t, .10)
        SP.data.energy = 900 * on
        for o, e in zip(AR, e0):
            o.data.energy = e * lerp(.02, 1, on)
        ey.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = lerp(.9, 0, on)
        K_ = [m for m in bpy.data.materials if m.name.startswith("lmb")]
        for m in K_:
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6. * on
        look = lerp(.9 * math.sin(lt * 2.2), .95, seg(u, .74, .78))
        ST.set(t, (look, 0), .8)
        WI.set(t + 1.3, (look, 0), .8)
        CO.set(t + 2.2, (lerp(-.9 * math.sin(lt * 1.7), .95, seg(u, .76, .80)), 0), 1.)
        VO.set(1.0 + .1 * math.sin(lt), (-.8 * seg(u, .72, .78), 0), 1., .1)
        g = seg(u, .60, .64)
        for q, p in VO.Y:
            q.scale = (1.1, 1.1, max(.001, 1.1 * g))
            for o in q.children:
                o.hide_render = g < .02
        cam((lerp(-.5, .8, u), lerp(-4.4, -3.9, u), lerp(1.35, 1.2, u)), (lerp(.05, .75, ease(seg(u, .4, .8))), .4, 1.02), 28, roll=lerp(-.04, .04, u))
        return {}
    return anim


class Bub:
    """A bubble of gas with a face: golden, and awake. set(pos, r, t, ...)"""
    H = {}

    def __init__(self, cap=False):
        E = self.E = K.empty("bub", (0, 0, 0))
        m = L.mat("bbg", (1, .60, .14), .08, coat=1., alpha=.62, emit=(1, .52, .08), es=.38)
        K.prim("uv_sphere", "bub", m, E, radius=1, segments=50, ring_count=34).visible_shadow = False
        self.Y = Q.eyes(E, .27, .30, -.80, .16)
        self.M = K.prim("uv_sphere", "vmo", L.mat("vmo", (.10, .012, .004), .6), E, loc=(0, -.97, -.24), scale=(.16, .06, .06), segments=24, ring_count=16)
        dk = L.mat("bba", (.80, .36, .03), .4, coat=.6)
        self.A = [K.tube("bba", [(0, 0, 0)] * 4, .055, dk, None) for _ in range(2)]

    def set(self, p, r, t, look=(0, 0), open_=1., grin=.5, sq=0., up=None, down=None):
        self.E.location, self.E.scale = p, (max(1e-3, r * (1 + sq)), max(1e-3, r * (1 + sq)), max(1e-3, r * (1 - sq)))
        for q, _ in self.Y:
            q.scale, q.rotation_euler = (1, 1, max(.06, open_)), (-.5 * look[1], 0, .6 * look[0])
        self.M.scale = (.12 + .10 * grin, .06, .03 + .09 * grin)
        p = Vector(p)
        for o, e, s in ((self.A[0], up, 1), (self.A[1], down, -1)):
            o.hide_render = e is None
            if e is not None:
                e = Vector(e)
                a = p + (e - p).normalized() * r * .92
                for i, c in enumerate(o.data.splines[0].bezier_points):
                    c.co, c.radius = a.lerp(e, i / 3), min(1.4, r * 5)


def s_first(S, T):
    """It is enough that a little of the bottom water rises, then it pulls the rest after it. On the dark floor sleep hundreds of golden ones; one wakes, floats up, grows, gives its hand to the next, and that one to the next..."""
    from f1406_inside import Sleeper
    L.under(k=1.2)
    fl = K.terrain("lfl", K.pbr("lfl", (.10, .075, .035), .95, bump=.8, bscale=8, col2=(.05, .06, .03), cscale=1.2), (30, 24), 120, lambda x, y: .22 * K.fbm(x * .6, y * .6, 3., 4) + .03 * max(0, y - 3) ** 1.5)
    K.light("AREA", (-2.4, -2.6, 3.2), 95, (1, .72, .36), 1.6, (0, 0, .5)).visible_glossy = False
    K.light("AREA", (2.6, -1.4, 1.2), 55, (.35, 1, .72), 1.4, (0, 0, .5)).visible_glossy = False
    q = random.Random(5)
    SL = []
    for i in range(70):
        y = q.uniform(-.7, 5)
        x = q.uniform(-1, 1) * (2.2 + .7 * max(0, y))
        SL.append(Sleeper((x, y, .20 + .12 * q.random() + .22 * K.fbm(x * .6, y * .6, 3., 4)), q.uniform(.10, .17), i))
    n = 11
    B = [Bub() for _ in range(n)]
    X0 = [((-1) ** i * (.22 + .13 * i) * (i > 0), -.55 + .10 * i, .24) for i in range(n)]

    def anim(t, lt, u):
        for s in SL:
            s.set(t)
        P, R_ = [], []
        for i in range(n):
            a = .13 + .068 * i
            k = seg(u, a, a + .75)
            o = seg(u, a - .05, a)
            z = X0[i][2] + 6.4 * k ** 1.35
            w = min(1, k * 4)
            x = lerp(X0[i][0], .16 * math.sin(z * 2.1 + lt * 1.4), w)
            P.append(Vector((x, X0[i][1] * (1 - w) - .45 * w, z + .02 * math.sin(lt * 3 + i))))
            R_.append((.13 + .055 * min(3.2, z)) * (1 - .035 * i))
        for i, b in enumerate(B):
            k = seg(u, .13 + .068 * i, .25 + .068 * i)
            o = seg(u, .08 + .068 * i, .12 + .068 * i)
            nxt = i + 1 < n and u > .10 + .068 * (i + 1)
            hand = (lambda j: P[j].lerp(P[j - 1], .5 + .5 * (R_[j] - R_[j - 1]) / max(.05, (P[j] - P[j - 1]).length)))
            b.set(P[i], R_[i], t, (.0, .9 if i else (.2 if u < .2 else .8)), o, .3 + .7 * k, .06 * math.sin(lt * 7 + i) * k, hand(i) if i and k > 0 else None, hand(i + 1) if nxt else None)
        e = ease(seg(u, .28, 1.))
        cam((lerp(-1.1, .9, u), lerp(-2.6, -4.6, e), lerp(.55, 1.6, e)), (0, 0, lerp(.42, 1.75, e)), 30, roll=lerp(-.06, .05, u))
        return {}
    return anim


def track(s):
    """The way of the train: a spiral up through the lake."""
    a = 1.15 * s + 2.6
    r = 2.7 - .05 * s
    return Vector((r * math.cos(a), 1.9 + .75 * r * math.sin(a), -2.6 + .62 * s))


def s_train(S, T):
    """Like a train! Every wagon pulls its sister! On a spiral of light a toy train climbs through the green water: the engine a great bubble with a brass funnel, twelve golden wagons; Burghi in front, one claw at the whistle."""
    L.under(k=1.4)
    H_.gradient((0, 26, -10), (90, 46), [(0, (.002, .03, .028)), (.45, (.01, .15, .11)), (.72, (.06, .38, .24)), (1, (.50, .74, .40))], 1.)
    K.light("AREA", (-3.4, -3.6, 4.2), 330, (1, .78, .44), 2., (0, 1.5, .8)).visible_glossy = False
    K.light("AREA", (3.4, -2.4, .4), 150, (.40, 1, .74), 1.8, (0, 1.5, .8)).visible_glossy = False
    rm = K.pbr("trk", (.95, .62, .10), .3, .6, emit=(1, .52, .06), es=.35)
    S_ = np.linspace(-3, 16, 150)
    for d in (-.13, .13):
        pts = []
        for s in S_:
            p, q = track(s), track(s + .02)
            n_ = (q - p).normalized().cross(Vector((0, 0, 1))).normalized()
            pts.append(tuple(p + n_ * d - Vector((0, 0, .30))))
        K.tube("trk", pts, .014, rm)
    for s in np.arange(-3, 16, .16):
        p, q = track(s), track(s + .02)
        n_ = (q - p).normalized().cross(Vector((0, 0, 1))).normalized()
        K.tube("trk", [tuple(p + n_ * .20 - Vector((0, 0, .32))), tuple(p - n_ * .20 - Vector((0, 0, .32)))], .018, L.WOOD())
    n = 12
    B = [Bub() for _ in range(n)]
    br = L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20)
    EN = K.empty("eng", (0, 0, 0))
    m = L.mat("eng", (.03, .30, .20), .25, coat=.8)
    K.prim("cylinder", "en", m, EN, loc=(0, -.16, .06), rot=(PI / 2, 0, 0), radius=.21, depth=.62, vertices=50, bevel=.03)
    Q.box((0, .30, .16), (.24, .18, .30), m, EN, bev=.03)
    V.lathe("en", [(.05, .24), (.055, .40), (.11, .50), (.115, .52), (.07, .52)], br, K.empty("fu", (0, -.33, 0), EN), n=40)
    for y in (-.38, -.12, .14):
        K.prim("torus", "en", br, EN, loc=(0, y, .06), rot=(PI / 2, 0, 0), major_radius=.212, minor_radius=.014, major_segments=50)
    WH = []
    for y in (-.34, -.02, .32):
        for x in (-.20, .20):
            o = K.prim("cylinder", "en", br, EN, loc=(x, y, -.17), rot=(0, PI / 2, 0), radius=.12, depth=.04, vertices=30, bevel=.008)
            WH.append(o)
    K.prim("uv_sphere", "en", K.pbr("enl", (1, .8, .4), .3, emit=(1, .72, .30), es=5.), EN, loc=(0, -.50, .10), radius=.07, segments=24, ring_count=16)
    WL = [[K.prim("cylinder", "wg", br, None, radius=.075, depth=.05, vertices=24, bevel=.006) for _ in range(4)] for _ in range(n)]
    CA = [Q.box((0, 0, 0), (.17, .21, .05), L.ORNG() if i % 2 else m, None, bev=.02) for i in range(n)]
    b = L.burghi()
    b.scale = (.52,) * 3
    SM = L.Mist(24, (.92, 1, .86), .22, .25, 6, 2.)

    def anim(t, lt, u):
        s0 = lerp(2.6, 9.4, u)
        def frame(s):
            p = track(s)
            d = (track(s + .03) - track(s - .03)).normalized()
            return p, d
        p, d = frame(s0)
        R0 = d.to_track_quat("-Y", "Z")
        EN.location, EN.rotation_mode, EN.rotation_quaternion = p + Vector((0, 0, .02)), "QUATERNION", R0
        for o in WH:
            o.rotation_euler.x = -lt * 9
        for i, bb in enumerate(B):
            q, e = frame(s0 - .37 - .235 * (i + .4))
            Re = e.to_track_quat("-Y", "Z")
            CA[i].location, CA[i].rotation_mode, CA[i].rotation_quaternion = q + Vector((0, 0, -.12)), "QUATERNION", Re
            for o, (x, y) in zip(WL[i], ((-.15, -.12), (.15, -.12), (-.15, .12), (.15, .12))):
                o.location, o.rotation_mode, o.rotation_quaternion = q + Re @ Vector((x, y, -.19)), "QUATERNION", Re @ Matrix.Rotation(PI / 2, 3, "Y").to_quaternion()
            r = .20 * (1 + .05 * math.sin(lt * 8 + i))
            bb.set(q + Vector((0, 0, .08 + .02 * abs(math.sin(lt * 8 + i)))), r, t, (0, .3), 1. if (t + i * .7) % 3 > .1 else .08, .9)
            bb.E.rotation_mode, bb.E.rotation_quaternion = "QUATERNION", Re @ Matrix.Rotation(.75 * (1 if e.x > 0 else -1) * -1, 3, "Z").to_quaternion()
        C.act(t, T.amp(t, "B"), look=(.2, .1), wide=.7, brow=.6, arms=(1.2, 2.6 + .25 * math.sin(lt * 12)), blink=lt - 1.8)
        L.visor(1)
        c = R0 @ Vector((0, .30, .46))
        yw = math.atan2(d.y, d.x) + PI / 2
        b.location, b.rotation_euler = p + c, (0, .06 * math.sin(lt * 6), lerp(yw, 0, .45) if abs(yw) < PI else yw * .5)
        fu = p + R0 @ Vector((0, -.33, .55))
        P, R_ = [], []
        for i in range(24):
            k = (lt * .7 + i / 24) % 1
            back = frame(s0 - .9 * k)[0]
            P.append((lerp(fu.x, back.x, k), lerp(fu.y, back.y, k), fu.z + .9 * k))
            R_.append(.05 + .16 * k * (1 - k) * 2)
        SM.set(P, R_, 1.)
        cam((lerp(-1.6, 1.2, u), lerp(-4.4, -3.9, u), lerp(.4, 2.4, u)), (lerp(0, .1, u), 1.7, p.z - lerp(.30, .50, u)), 31, roll=lerp(-.07, .06, u))
        return {}
    return anim
