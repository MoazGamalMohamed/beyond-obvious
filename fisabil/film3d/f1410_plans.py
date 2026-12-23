"""FILM 14, scene 10: the bomb is filling again. A war room in a tent with three mad plans as toys.

Lines: 0 B at least it is empty now; come, let us sleep! | 1 Z no; it is filling up again, thousands of tons every year | 2 B I will never sleep again! | 3 B I have a plan! We blow it up first! |
4 Z they thought of that, but it is very dangerous | 5 B we throw mountains of lime into it! | 6 Z that is expensive | 7 B we dig a tunnel under the mountain! | 8 Z and that is even more expensive! |
9 B and what is left to us? | 10 Z something cheap... you drink your juice with it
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
SOURCES = [(1, 1, "Smithsonian Magazine"), (4, 8, "Smithsonian Magazine")]
TZ = .74                                                                               # the table top


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cot)), dict(t0=w(1) - .3, f=live(s_glass)), dict(t0=w(2) - .3, f=live(s_never)), dict(t0=w(3) - .3, f=live(s_plan1)), dict(t0=w(4) - .3, f=live(s_boom)), dict(t0=w(5) - .3, f=live(s_lime)),
            dict(t0=w(6) - .3, f=live(s_coins)), dict(t0=w(7) - .3, f=live(s_drill)), dict(t0=w(8) - .3, f=live(s_buried)), dict(t0=w(9) - .3, f=live(s_left)), dict(t0=w(10) - .3, f=live(s_straw))]


def tent(k=1., look="night", tgt=(0, .4, 1.)):
    """The inside of a big tent: canvas in folds, two poles, ropes, a lamp, an open flap with the night lake behind."""
    K.world((.016, .024, .018), 1)
    cv = K.pbr("cnv", (.42, .33, .13), .95, bump=.5, bscale=40, col2=(.30, .27, .11), cscale=1.4, sss=.1)
    n, m = 120, 40
    v = []
    for j in range(m):
        q = j / (m - 1)
        for i in range(n):
            z_ = lerp(0, 2.3, min(1, q / .42))
            w = .20 * (1 - min(z_, 1.95) / 2.6) + .04
            a = float(np.interp(i, [0, 38, 46, n - 1], [-2.05, -.62 - w, -.62 + w, 2.05]))     # open behind the camera
            r = lerp(4.4, .10, max(0, (q - .42) / .58) ** 1.1) * (1 + .022 * math.sin(a * 26) * (1 - .5 * q) + .02 * math.sin(a * 9 + 1))
            z = lerp(0, 2.3, min(1, q / .42)) if q < .42 else lerp(2.3, 4.3, ((q - .42) / .58) ** 1.25)
            v.append((r * math.sin(a), .6 + r * math.cos(a), z - .10 * math.sin(PI * q) * abs(math.sin(a * 4))))
    f = []
    for j in range(m - 1):
        for i in range(n - 1):
            if 38 <= i < 46 and v[j * n + i][2] < 1.95:
                continue                                                                # the flap
            f.append((j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i))
    K.mesh("cnv", v, f, cv).modifiers.new("t", "SOLIDIFY").thickness = .02
    K.mesh("tfl", [(-6, -6, 0), (6, -6, 0), (6, 7, 0), (-6, 7, 0)], [(0, 1, 2, 3)], K.pbr("tfl", (.10, .17, .045), .95, bump=1., bscale=12, col2=(.18, .15, .06), cscale=1.2))
    for x, y in ((-1.9, 2.5), (2.1, 2.4)):
        K.prim("cylinder", "tpo", L.WOOD(), None, loc=(x, y, 1.6), radius=.05, depth=3.2, vertices=24)
    H_.gradient((-9, 24, -6), (60, 26), [(0, (.003, .02, .02)), (.4, (.03, .15, .12)), (.6, (.012, .10, .11)), (1, (.004, .03, .045))], 1.)
    LA = K.empty("tlm", (.0, .55, 3.1))
    br = L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20)
    K.tube("lm", [(0, 0, 1.2), (0, 0, -.35)], .008, L.ROPE(), LA)
    V.lathe("lm", [(.03, -.33), (.05, -.38), (.24, -.52), (.25, -.54), (.22, -.53), (.04, -.41)], br, LA, n=50)
    K.prim("uv_sphere", "lm", K.pbr("lmb", (1, .7, .3), .4, emit=(1, .60, .22), es=6.), LA, loc=(0, 0, -.50), radius=.062, segments=24, ring_count=16)
    P = K.light("POINT", (0, -.05, -.62), 125 * k, (1, .66, .32), .10, None, LA)
    P.visible_glossy = False
    K.light("AREA", (-3.0, -3.6, 2.8), 150 * k, (.40, 1, .76), 2.2, tgt).visible_glossy = False
    K.light("AREA", (3.2, -3.0, 1.9), 95 * k, (1, .74, .42), 1.8, tgt).visible_glossy = False
    return LA


def dio(x, y):
    """Height of the model on the table (radius 1): hills round a lake; z over the table top."""
    d = math.hypot(x + .02, y)
    a = math.atan2(y, x)
    r = .40 * (1 + .08 * math.sin(3 * a) + .05 * math.sin(5 * a + 1))
    z = .055 + .20 * seg(d, r * .98, r * 1.55) * (.75 + .9 * K.fbm(x * 3.2, y * 3.2, 5., 4)) * (1 - .45 * seg(-y, .1, .7))
    return lerp(-.05, z, ease(seg(d, r * .90, r * 1.12))) * (1 - .55 * seg(d, .86, 1.0))


class Model:
    """The round table with the model of the lake. .W(x, y, z) = point of the model in the world. water(f), and toys are put on it by hand."""

    def __init__(self, at=(0, .35), tint=L.RED, s=1.05):
        self.at, self.s = at, s
        E = self.E = K.empty("mod", (at[0], at[1], TZ))
        E.scale = (s,) * 3
        K.prim("cylinder", "mt", L.WOOD(), E, loc=(0, 0, -.04), radius=1.08, depth=.07, vertices=90, bevel=.015)
        for a in range(4):
            K.prim("cylinder", "mt", L.WOOD(), E, loc=(.75 * math.cos(a * PI / 2 + .8), .75 * math.sin(a * PI / 2 + .8), -.40), radius=.05, depth=.68, vertices=20)
        n, m = 120, 60
        v = [((j / (m - 1)) * math.cos(2 * PI * i / n), (j / (m - 1)) * math.sin(2 * PI * i / n)) for j in range(m) for i in range(n)]
        K.mesh("mg", [(x, y, dio(x, y)) for x, y in v] + [(math.cos(2 * PI * i / n), math.sin(2 * PI * i / n), 0) for i in range(n)],
               [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], K.pbr("mgr", (.06, .28, .04), .95, bump=.9, bscale=30, col2=(.18, .36, .05), cscale=4.), E)
        g = 70
        self.X, self.Y = np.meshgrid(np.linspace(-.50, .48, g), np.linspace(-.49, .49, g))
        self.wm = K.pbr("mwt", tint, .12, coat=.5, emit=tint, es=.18)
        self.w = K.mesh("mwt", np.stack([self.X, self.Y, 0 * self.X + .03], 2).reshape(-1, 3), [(j * g + i, j * g + i + 1, (j + 1) * g + i + 1, (j + 1) * g + i) for j in range(g - 1) for i in range(g - 1)], self.wm, E)
        q = random.Random(4)
        lm = L.leafmat("day")
        self.T = []
        for i in range(34):
            a, d = q.uniform(0, 6.3), q.uniform(.60, .93)
            x, y = d * math.cos(a), d * math.sin(a)
            if y < -.35 and abs(x) < .5:
                continue
            t = K.empty("mtr", (x, y, dio(x, y)), E)
            K.prim("cylinder", "mtr", L.WOOD(), t, loc=(0, 0, .04), radius=.006, depth=.09, vertices=8)
            K.prim("ico_sphere", "mtr", lm, t, loc=(0, 0, .095), scale=(.055, .055, .024), subdivisions=3)
            self.T.append(t)

    def water(self, f=None):
        z = .03 + (f(self.X, self.Y) if f else 0 * self.X)
        self.w.data.vertices.foreach_set("co", np.stack([self.X, self.Y, z], 2).astype(np.float32).ravel())
        self.w.data.update()

    def P(self, x, y, z=None):
        return Vector((x, y, dio(x, y) if z is None else z))


COIN = lambda: L.mat("coin", (1, .62, .10), .30, .55, bump=.15, bscale=60)


class Coins:
    """n gold coins that fall and lie as a heap. P = resting places; set(t, k): k = 0..1 how many have come."""

    def __init__(self, P, r=.05, seed=1, top=2.6):
        q = random.Random(seed)
        self.P, self.top = P, top
        o0 = K.prim("cylinder", "coi", COIN(), None, radius=r, depth=r * .22, vertices=30, bevel=r * .04)
        self.O = [o0]
        for _ in P[1:]:
            o = o0.copy()
            bpy.context.scene.collection.objects.link(o)
            self.O.append(o)
        self.A = [(q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(0, 6), q.uniform(3, 9)) for _ in P]

    def set(self, k, lt=0.):
        n = len(self.P)
        for i, (o, p, (a, b, c, d)) in enumerate(zip(self.O, self.P, self.A)):
            f = max(0, min(1, (k * 1.18 - i / n) / .18))
            o.hide_render = f <= 0
            g = 1 - f * f
            o.location = (p[0], p[1], p[2] + self.top * g)
            o.rotation_euler = (a + d * g, b + d * .7 * g, c)


def heap(n, at, R_, H, r=.05, seed=2):
    """Places of coins that build a cone of radius R_ and height H, the lowest first."""
    q = random.Random(seed)
    P = []
    for i in range(n):
        z = 1 - (1 - i / n) ** (1 / 2.6)
        d = R_ * (1 - z) * (q.random() ** .5)
        if q.random() < .7:
            d = R_ * (1 - z) * q.uniform(.82, 1.02)
        a = q.uniform(0, 6.3)
        P.append((at[0] + d * math.cos(a), at[1] + d * math.sin(a), at[2] + z * H * (1 if d > R_ * (1 - z) * .8 else .9)))
    return P


def s_cot(S, T):
    """At least it is empty now; come, let us sleep! In the hammock in the tent: Burghi with the visor down and a tiny pillow, he rocks and is already far away."""
    LA = tent()
    b = L.burghi()
    HM = K.empty("ham", (0, .3, 1.55))
    n, m = 40, 12
    hm = L.mat("hmk", (.80, .28, .02), .9, bump=.7, bscale=50)
    v = [(lerp(-1.25, 1.25, i / (n - 1)), (j / (m - 1) - .5) * .95 * (1 - .75 * abs(2 * i / (n - 1) - 1) ** 4), -.72 * (1 - (2 * i / (n - 1) - 1) ** 2) + .30 * (2 * j / (m - 1) - 1) ** 2 * (1 - .6 * abs(2 * i / (n - 1) - 1) ** 4)) for j in range(m) for i in range(n)]
    o = K.mesh("ham", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], hm, HM)
    o.modifiers.new("t", "SOLIDIFY").thickness = .025
    for s in (-1, 1):
        K.tube("ham", [(s * 1.25, 0, 0), (s * 1.95, .9, .75)], .022, L.ROPE(), HM)
    K.prim("uv_sphere", "pil", L.CREAM(), HM, loc=(-.62, 0, -.32), scale=(.20, .30, .10), rot=(0, .6, 0), segments=40, ring_count=24)

    def anim(t, lt, u):
        LA.rotation_euler = (0, .03 * math.sin(lt * 1.3), 0)
        r = .24 * math.sin(lt * 1.7)
        HM.rotation_euler = (r, 0, 0)
        bu(T, t, lt, b, look=(.1, .2), wide=0, brow=.3, arms=(1.6, 1.6), blink=lt - (T.we(0) - T.w(0)) - .5 if u > .6 else 9)
        L.visor(0)
        c = Matrix.Rotation(r, 3, "X") @ Vector((.62, 0, -.42))
        b.location = Vector((0, .3, 1.55)) + c
        b.rotation_euler = (r, -1.12, .05)
        cam((lerp(-1.5, .4, u), lerp(-3.6, -3.2, u), lerp(1.9, 1.5, u)), (-.10, .3, 1.12), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_glass(S, T):
    """No; it is filling up again, thousands of tons every year. On the table an hour glass that runs the wrong way: gold climbs from below through the neck up into the red water; Ziad's eyes behind it."""
    LA = tent(1.05)
    z = L.ziad((-.42, .75, 0), .22)
    Q.box((0, -.10, TZ - .04), (1.5, .55, .04), L.WOOD(), bev=.015)
    E = K.empty("hgl", (.25, -.18, TZ))
    br = L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20)
    for zz in (.02, .98):
        K.prim("cylinder", "hg", br, E, loc=(0, 0, zz), radius=.30, depth=.045, vertices=60, bevel=.012)
    for i in range(3):
        a = i * 2.094 + .5
        K.prim("cylinder", "hg", L.WOOD(), E, loc=(.255 * math.cos(a), .255 * math.sin(a), .5), radius=.018, depth=.95, vertices=20)
    pr = [(.02, .045), (.17, .06), (.205, .16), (.18, .30), (.07, .44), (.026, .50), (.07, .56), (.18, .70), (.205, .84), (.17, .94), (.02, .955)]
    V.lathe("hgg", pr, L.mat("fgl", (.80, .92, .70), .02, coat=1., alpha=.14), E, n=70).visible_shadow = False
    V.lathe("hgw", [(.0, .53), (.028, .53), (.062, .56), (.168, .70), (.192, .80), (0, .80)], K.pbr("hgw", L.RED, .1, coat=.4, alpha=.55, emit=L.RED, es=.5), E, n=60).visible_shadow = False
    n = 900
    D = W.Dots(n, (1, .58, .08), 1.1, "gld", E)
    q = np.random.default_rng(2)
    a, r, p, f = q.uniform(0, 6.3, n), np.sqrt(q.uniform(0, 1, n)), np.sort(q.uniform(0, 1, n)), q.uniform(0, 1, n)
    w = lambda z: np.interp(z, [.06, .16, .30, .44, .50, .56, .70, .84], [.16, .19, .165, .055, .014, .055, .165, .19])

    def anim(t, lt, u):
        LA.rotation_euler = (0, .03 * math.sin(lt * 1.3), 0)
        E.rotation_euler.z = .25 * math.sin(lt * .5)
        k = np.clip((u * .85 + .30 - p) / .16, 0, 1)                                    # 0 lies below, 1 is above
        z0 = .07 + .20 * f * (1 - .5 * u)
        z1 = .80 - .24 * (1 - p) ** .5 * (.4 + .6 * f)
        h = z0 + (z1 - z0) * k
        rr = np.minimum(r * .9, 1) * w(h) * .93
        D.set(np.stack([rr * np.cos(a), rr * np.sin(a), h], 1), np.full(n, .0095))
        zi(T, t, z, (.30, -.52, .92, -.2, 1.), (-.32, -.50, .92, -.2, 1.), 1, brows=-.1, yaw=.18, pitch=.18, lean=.18, blink=lt - 1.8)
        cam((lerp(1.0, -.15, u), lerp(-2.6, -2.1, u), lerp(1.15, 1.35, u)), (.0, 0, lerp(1.28, 1.30, u)), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_never(S, T):
    """I will never sleep again! He sits straight up; to be sure, he has set two match sticks between his lids; next to him a pot of coffee as high as himself."""
    LA = tent(1.05)
    b = L.burghi()
    H = bpy.data.objects["b_head"]
    ST = K.empty("mts", (0, 0, 0))
    for s in (-1, 1):
        K.prim("cylinder", "mts", L.WOOD(), ST, loc=(s * .145, -.375, .03), rot=(.10, 0, 0), radius=.010, depth=.26, vertices=12)
        K.prim("uv_sphere", "mts", L.mat("mhd", (.60, .06, .008), .7), ST, loc=(s * .145, -.388, .165), scale=(.018, .018, .024), segments=16, ring_count=12)
    PO = K.empty("pot", (.88, .15, 0))
    ck = L.mat("jgc", (.05, .34, .24), .25, coat=.8, bump=.1, bscale=12)
    V.lathe("cp", [(0, 0), (.30, 0), (.33, .05), (.30, .40), (.22, .85), (.23, .92), (.26, .95), (.20, 1.0), (.05, 1.08), (.05, 1.12), (0, 1.15)], ck, PO, n=70)
    K.tube("cp", [(-.29, 0, .30), (-.46, 0, .52), (-.50, 0, .78), (-.60, 0, .90)], .055, ck, PO, [1.5, 1.1, .8, .8])
    K.tube("cp", [(.22, 0, .82), (.42, 0, .78), (.44, 0, .45), (.30, 0, .28)], .035, ck, PO)
    M = L.Mist(16, (.95, .92, .80), .12, .12, 3, 3.)

    def anim(t, lt, u):
        LA.rotation_euler = (0, .03 * math.sin(lt * 1.3), 0)
        j = math.exp(-lt * 3) * math.sin(lt * 22)
        bu(T, t, lt, b, -.15, .1, .18, z=.10 * abs(j), look=(.5 * math.sin(lt * 9), .1 * math.sin(lt * 13)), wide=1.1, brow=1., shake=.8, arms=(1.8, 1.8), blink=9)
        L.visor(0)
        bpy.context.view_layer.update()
        ST.matrix_world = H.matrix_world @ Matrix.Translation((0, 0, .17))
        M.set([(.30 + .10 * math.sin(i * 2 + lt), .15, .95 + .9 * ((lt * .5 + i / 16) % 1)) for i in range(16)], [.05 + .13 * ((lt * .5 + i / 16) % 1) * (1 - ((lt * .5 + i / 16) % 1)) * 3 for i in range(16)], 1.)
        cam((lerp(-.9, .5, u), lerp(-3.0, -2.2, ease(u)), lerp(1.2, 1.4, u)), (lerp(.12, -.10, u), 0, lerp(1.02, 1.24, u)), 30, roll=lerp(.06, -.06, u))
        return {}
    return anim


def bombs(E, n=5):
    """A bundle of toy dynamite with a fuse, lying at the origin."""
    m = L.mat("dyn", (.62, .06, .008), .5, coat=.3)
    for i in range(n):
        a = i * 2 * PI / n
        K.prim("cylinder", "dy", m, E, loc=(.028 * math.cos(a), 0, .035 + .028 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.017, depth=.15, vertices=20, bevel=.003)
    K.prim("torus", "dy", L.ROPE(), E, loc=(0, 0, .035), rot=(PI / 2, 0, 0), major_radius=.050, minor_radius=.007)
    K.tube("dy", [(0, -.07, .035), (.02, -.11, .06), (-.01, -.14, .09)], .004, L.ROPE(), E)


def s_plan1(S, T):
    """I have a plan! We blow it up first! The round table with the lake as a toy; he has put on a general's face and rolls a red bundle of toy dynamite on a small raft into the middle of the water."""
    LA = tent(1.1)
    M_ = Model()
    b = L.burghi()
    R_ = K.empty("rf", (0, 0, 0), M_.E)
    Q.box((0, 0, .012), (.09, .09, .010), L.WOOD(), R_, bev=.003)
    bombs(R_)
    FL = [K.empty("fg", M_.P(x, y), M_.E) for x, y in ((-.62, -.30), (-.30, -.66), (.34, -.62), (.66, -.25))]
    for f in FL:
        K.prim("cylinder", "fg", L.WOOD(), f, loc=(0, 0, .07), radius=.004, depth=.15, vertices=8)
        K.mesh("fg", [(0, 0, .14), (0, 0, .085), (.075, 0, .112)], [(0, 1, 2)], L.ORNG(), f, False)

    def anim(t, lt, u):
        LA.rotation_euler = (0, .03 * math.sin(lt * 1.3), 0)
        k = ease(seg(u, .25, .62))
        x, y = lerp(.10, .02, k), lerp(.42, .02, k)
        M_.water(lambda X, Y: .003 * np.sin(X * 26 + t * 2) * np.sin(Y * 22 - t) + .004 * np.sin(60 * np.hypot(X - x, Y - y) - lt * 9) * np.exp(-6 * np.hypot(X - x, Y - y)))
        R_.location, R_.rotation_euler = (x, y, .035), (.05 * math.sin(lt * 4), .05 * math.cos(lt * 5), .3 * math.sin(lt))
        bu(T, t, lt, b, .10, 1.62, .0, z=.12, look=(.05, -.75), wide=.4, brow=-.8, nod=.12, arms=(1.35, lerp(1.7, 1.2, k)), blink=lt - 1.3)
        L.visor(0)
        cam((lerp(-1.6, .6, ease(u)), lerp(-2.7, -2.3, u), lerp(1.9, 2.05, u)), (.03, .6, lerp(1.12, 1.05, u)), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_boom(S, T):
    """They thought of that, but it is very dangerous. Puff: from the toy lake a cloud of cotton jumps up and rolls over the whole table, flags fall, trees fall; out of the cotton looks his helmet, with a white moustache."""
    LA = tent(1.1)
    M_ = Model()
    b = L.burghi()
    z = L.ziad((-1.52, .55, 0), 1.15)
    n = 90
    m = L.mat("ctn", (.90, .90, .78), 1., bump=.8, bscale=26, sss=.4)
    q = random.Random(4)
    CT = []
    for i in range(n):
        E = K.empty("ct", (0, 0, 0))
        L.blob(E, (0, 0, 0), 1., m, i % 7, 1., .16, 3)
        a = i * 2.4
        d = (i / n) ** .5
        CT.append((E, Vector((1.08 * d * math.cos(a), .35 + 1.05 * d * math.sin(a), TZ + .10 + .75 * (1 - d) ** .8 * q.uniform(.5, 1.1) + .10)), q.uniform(.10, .19), d))
    MU = [L.blob(K.empty("mu", (0, 0, 0)), (0, 0, 0), .075, m, 3, .6, .2, 3).parent for _ in range(2)]

    def anim(t, lt, u):
        M_.water()
        t0 = .30
        k = max(0, lt - t0)
        for E, p, r, d in CT:
            e = 1 - math.exp(-5.5 * max(0, k - .10 * d))
            c = Vector((0, .35, TZ + .05)).lerp(p, e)
            c.z += .35 * math.sin(PI * min(1, e)) * math.exp(-k)
            E.location, E.scale = c, (max(1e-3, r * e * (1 + .03 * math.sin(lt * 3 + d * 20))),) * 3
        for i, tr in enumerate(M_.T):
            tr.rotation_euler = (0, 1.4 * seg(k, .05, .25) * (1 if i % 2 else -1), 0)
        jump = .18 * math.sin(PI * seg(k, .05, .45))
        bu(T, t, lt, b, .30, 1.55, -.1, z=.12 + jump, look=(-.6, 0) if u > .5 else (0, -.5), wide=1., brow=.8, arms=(2.2, 2.2) if k > 0 else (1.2, 1.2), blink=lt - 1.6)
        L.visor(0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        for i, E in enumerate(MU):
            s = -1 if i else 1
            E.location = H @ Vector((s * .10, -.40, -.17))
            E.rotation_euler, E.scale = (0, s * .5, 0), (1.1 * seg(k, .1, .2) + 1e-3, seg(k, .1, .2) + 1e-3, .8 * seg(k, .1, .2) + 1e-3)
        zi(T, t, z, (.42, -.34, 1.12, -1.2, .4), (-.34, -.42, 1.10, -1.2, .4), ease(seg(k, 0, .3)), brows=.2, yaw=-.3 + .25 * math.sin(lt * 5) * seg(u, .4, .5), pitch=.05, blink=lt - 1.2)
        cam((lerp(.9, -.3, u), lerp(-3.4, -3.1, u), lerp(1.85, 1.65, u)), (-.32, .6, 1.12), 27, roll=lerp(.05, -.05, u) + .02 * math.exp(-k * 5) * (k > 0) * math.sin(k * 45))
        return {}
    return anim


def lorry(E, i):
    """A toy tipper lorry on E, drives to -x; returns the tipping box."""
    c = L.ORNG() if i % 2 else L.mat("trk2", (.03, .30, .20), .3, coat=.7)
    Q.box((-.075, 0, .055), (.030, .038, .040), c, E, bev=.008)
    Q.box((-.098, 0, .068), (.008, .030, .014), L.mat("trw", (.7, .95, .85), .1, coat=1.), E, bev=.003)
    Q.box((.02, 0, .028), (.115, .032, .008), L.mat("ste", (.03, .10, .08), .4), E, bev=.003)
    for x in (-.07, .03, .09):
        for s in (-1, 1):
            K.prim("cylinder", "tw", L.mat("tyr", (.02, .022, .02), .8), E, loc=(x, s * .038, .020), rot=(PI / 2, 0, 0), radius=.021, depth=.016, vertices=24, bevel=.004)
    H = K.empty("tip", (.118, 0, .038), E)
    Q.box((-.075, 0, .012), (.076, .040, .006), c, H, bev=.002)
    for s in (-1, 1):
        Q.box((-.075, s * .038, .034), (.076, .004, .026), c, H, bev=.002)
    Q.box((-.149, 0, .034), (.004, .040, .026), c, H, bev=.002)
    L.blob(H, (-.075, 0, .046), .055, L.mat("lim", (.92, .90, .80), 1., bump=.8, bscale=60), i, .55, .25, 3)
    return H


def s_lime(S, T):
    """We throw mountains of lime into it! Small lorries drive in a queue along the shore, tip their boxes; white powder slides into the lake, a white mountain grows out of the water."""
    LA = tent(1.1)
    M_ = Model()
    TR = []
    for i in range(6):
        E = K.empty("lor", (0, 0, 0), M_.E)
        TR.append((E, lorry(E, i)))
    lm = L.mat("lim", (.92, .90, .80), 1., bump=.8, bscale=60)
    MT = K.prim("cone", "lmt", lm, M_.E, loc=(0, -.02, .02), radius1=.30, radius2=.012, depth=1, vertices=70)
    n = 160
    D = W.Dots(n, (.95, .93, .80), .15, "lpw", M_.E)
    q = np.random.default_rng(3)
    p, e = q.uniform(0, 1, n), q.normal(0, .018, (n, 2))
    b = L.burghi()

    def anim(t, lt, u):
        M_.water(lambda X, Y: .004 * np.sin(50 * np.hypot(X, Y + .02) - lt * 10) * np.exp(-3 * np.hypot(X, Y)))
        h = .04 + .34 * ease(u)
        MT.scale, MT.location.z = (.6 + .5 * u, .6 + .5 * u, h), .02 + h / 2
        for i, (E, H) in enumerate(TR):
            k = lt * .34 - i * .42 + 1.25                                              # angle along the shore, in front of us
            a = -PI / 2 + 1.35 - k
            r = .53 * (1 + .08 * math.sin(3 * a) + .05 * math.sin(5 * a + 1))
            x, y = r * math.cos(a), r * math.sin(a)
            E.location, E.rotation_euler = (x, y, dio(x, y) + .004), (0, 0, a - PI / 2 + PI)
            E.hide_render = False
            g = math.exp(-((a + 1.35) / .28) ** 2)
            H.rotation_euler = (0, 0, 0)
            H.rotation_euler.y = .9 * g
        a0 = -1.35
        s = Vector((.46 * math.cos(a0), .46 * math.sin(a0), .14))
        k = (p + lt * 1.3) % 1
        tgt = np.array((0, -.12, .06))
        P = np.array(s)[None] * (1 - k)[:, None] + tgt[None] * k[:, None]
        P[:, :2] += e
        P[:, 2] += .12 * np.sin(PI * k)
        D.set(P, .010 * (1 - .5 * k))
        bu(T, t, lt, b, .25, 1.66, .05, z=.12, look=(-.1, -.7), wide=.7, brow=.5, arms=(2.0 + .3 * math.sin(lt * 8), 2.0 - .3 * math.sin(lt * 8)), tilt=.07 * math.sin(lt * 4), blink=lt - 1.)
        L.visor(0)
        cam((lerp(1.25, -.3, ease(u)), lerp(-1.75, -1.55, u), lerp(1.55, 1.75, u)), (.03, .42, lerp(.98, 1.05, u)), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_coins(S, T):
    """That is expensive. Clink; one gold coin falls on the shore, a second, then it rains money; the lorries, the white mountain, all gone under a gold heap."""
    LA = tent(1.1)
    M_ = Model()
    E = K.empty("lor", M_.P(.30, -.50), M_.E)
    E.rotation_euler.z = 2.6
    lorry(E, 1)
    E2 = K.empty("lor", M_.P(-.30, -.52), M_.E)
    E2.rotation_euler.z = 3.4
    lorry(E2, 0)
    CO = Coins(heap(620, (0, .33, TZ + .05), .92, .80, .055), .055, top=2.2)
    z = L.ziad((1.42, .85, 0), -.85)

    def anim(t, lt, u):
        M_.water()
        CO.set(seg(u, .04, .95) ** 1.5)
        zi(T, t, z, (.32, -.36, 1.12, -1.2, .4), (-.44, -.36, 1.10, -1.2, .4), ease(seg(lt, 0, .3)), brows=.4, yaw=.25, pitch=.15, blink=lt - .9)
        cam((lerp(-1.1, .3, u), lerp(-2.6, -2.9, u), lerp(1.6, 1.75, u)), (.28, .45, lerp(1.02, 1.12, u)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_drill(S, T):
    """We dig a tunnel under the mountain! He turns the crank of a toy drill; it goes into the hill on the left, one hears it rumble round the lake, molehills run over the grass... and it comes out where nobody wanted it: under his own nose."""
    LA = tent(1.1)
    M_ = Model()
    b = L.burghi()
    DR = K.empty("drl", (0, 0, 0), M_.E)
    st = L.STEEL()
    n = 60
    K.prim("cone", "dr", st, DR, loc=(0, 0, 0), rot=(0, PI / 2, 0), radius1=.085, radius2=.004, depth=.24, vertices=40)
    K.tube("dr", [(-.12 + .24 * i / n, .090 * (1 - i / n) * math.cos(i * .55), .090 * (1 - i / n) * math.sin(i * .55)) for i in range(n)], .007, L.ORNG(), DR)
    BD = K.empty("drb", (0, 0, 0), M_.E)
    K.prim("cylinder", "dr", L.mat("trk2", (.03, .30, .20), .3, coat=.7), BD, loc=(-.24, 0, 0), rot=(0, PI / 2, 0), radius=.082, depth=.24, vertices=40, bevel=.012)
    gm = bpy.data.materials.get("mgr") or L.mat("mos", (.10, .28, .04), .95)
    er = K.pbr("mlh", (.22, .11, .04), 1., bump=1., bscale=40)
    HL = [L.blob(M_.E, (0, 0, 0), 1., er, i, .8, .3, 3) for i in range(16)]
    pth = lambda k: (lerp(-.78, .10, k) if k < .75 else lerp(-.78, .10, .75) + (k - .75) * 1.2, .10 + .52 * math.sin(PI * min(1, k)) ** .8 + .35 * seg(k, .6, 1.))
    q = random.Random(2)

    def anim(t, lt, u):
        M_.water(lambda X, Y: .003 * np.sin(X * 60 + lt * 30) * np.sin(Y * 50))
        k = seg(u, .10, .80)
        out = seg(u, .80, .90)
        if k < .14:
            x, y = lerp(-1.05, -.72, k / .14), .10
            DR.location, BD.location = (x, y, .14), (x, y, .14)
            ry = 0
        elif out <= 0:
            DR.location = BD.location = (0, 0, -.4)
            ry = 0
        else:
            DR.location = BD.location = (.12, .74, .10 + .26 * ease(out))
            ry = -PI / 2
        BD.rotation_euler = (0, ry, 0)
        DR.rotation_mode = "QUATERNION"
        DR.rotation_quaternion = Matrix.Rotation(ry, 3, "Y").to_quaternion() @ Matrix.Rotation(lt * 14, 3, "X").to_quaternion()
        for i, o in enumerate(HL):
            a = (i + 1) / 17
            x, y = lerp(-.72, .12, a), .10 + .60 * math.sin(PI * a * .5 + .0) ** 1.0
            g = ease(seg(k, .14 + .80 * a, .20 + .80 * a))
            s = max(1e-3, .075 * g * (1 + .12 * math.sin(i * 5)))
            o.location, o.scale = (x, y, max(.03, dio(x, y)) + .2 * s), (s, s, s)
        sh = .02 * math.sin(lt * 37) * (1 - out)
        hop = .22 * math.sin(PI * seg(u, .84, .97))
        bu(T, t, lt, b, .12, 1.66 + .10 * out, .0, z=.12 + hop, look=(lerp(-.7, .0, seg(k, 0, .9)), -.6), wide=.6 + .5 * out, brow=lerp(-.6, .9, out), nod=.10, arms=(1.2 + .5 * math.sin(lt * 9), lerp(1.2, 2.4, out)), tilt=sh, blink=lt - 1.2)
        L.visor(0)
        cam((lerp(-1.5, .5, ease(u)), lerp(-2.3, -2.0, u), lerp(1.75, 1.95, u)), (lerp(-.12, .08, u), .62, lerp(1.08, 1.12, u)), 28, roll=lerp(-.05, .05, u) + sh * .3)
        return {}
    return anim


def s_buried(S, T):
    """And that is even more expensive! Now it comes down as a waterfall: coins up to the lamp; only his helmet and one claw look out of the gold."""
    LA = tent(1.15)
    b = L.burghi()
    CO = Coins(heap(1100, (0, .45, 0), 1.75, 1.55, .075, 5), .075, 5, 2.8)
    z = L.ziad((-1.62, .35, 0), .85)

    def anim(t, lt, u):
        k = seg(u, 0, .85) ** 1.2
        CO.set(k)
        bu(T, t, lt, b, .05, .30, -.05 + .1 * math.sin(lt * 6), z=.30 * ease(k), look=(-.5, .2 * math.sin(lt * 3)), wide=1., brow=.8, arms=(1.0, 2.7 + .12 * math.sin(lt * 9)), tilt=.06 * math.sin(lt * 5), blink=lt - 1.3)
        L.visor(0)
        zi(T, t, z, (.42, -.38, 1.10, -1.2, .4), (-.30, -.34, 1.02, -.8, .4), ease(seg(lt, 0, .3)), brows=.3, yaw=.2, blink=lt - .8)
        cam((lerp(1.3, -.2, u), lerp(-4.0, -3.7, u), lerp(1.5, 1.75, u)), (-.30, .3, 1.08), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_left(S, T):
    """And what is left to us? He has laid his chin on the edge of the table, one coin on the helmet; round him the three plans in pieces; the lamp swings slowly."""
    LA = tent(.95)
    M_ = Model((0, .75))
    b = L.burghi()
    E = K.empty("lor", M_.P(.50, -.45), M_.E)
    E.rotation_euler = (1.6, 0, .6)
    lorry(E, 1)
    R_ = K.empty("rf", M_.P(-.48, -.42), M_.E)
    R_.rotation_euler = (.2, .3, .9)
    bombs(R_)
    q = random.Random(4)
    P = []
    for i in range(46):
        x, y = q.uniform(-.8, .8), q.uniform(-.9, -.3)
        if math.hypot(x, y) < .95:
            v = M_.E.location + Vector((x, y, max(.03, dio(x, y)))) * M_.s
            P.append((v.x, v.y, v.z + .01))
    Coins(P, .045).set(1.5)
    CN = K.prim("cylinder", "coi", COIN(), None, radius=.075, depth=.016, vertices=36, bevel=.003)

    def anim(t, lt, u):
        LA.rotation_euler = (0, .10 * math.sin(lt * 1.5), 0)
        M_.water()
        s = .012 * math.sin(lt * 1.8)
        bu(T, t, lt, b, .0, -.62, .10, z=-.42 + s, look=(.35 * math.sin(lt * .9), .55), wide=.1, brow=.9, tilt=.17, nod=.05, arms=(.5, .5), blink=lt - 1.)
        L.visor(0)
        bpy.context.view_layer.update()
        CN.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((.03, .02, .60)) @ Matrix.Rotation(.10, 4, "X")
        cam((lerp(-.8, .5, u), lerp(-2.9, -2.4, u), lerp(1.35, 1.2, u)), (0, .2, lerp(.98, .96, u)), 29, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_straw(S, T):
    """Something cheap... you drink your juice with it. Ziad pulls a striped straw out of his glass, holds it into the lamp light, a drop falls; slowly he puts it upright into the little red lake."""
    LA = tent(1.1)
    M_ = Model((.38, .10))
    z = L.ziad((-.72, .55, 0), .72)
    SW = K.empty("stw", (0, 0, 0))
    n = 26
    for i in range(n):
        m = L.mat("st1", (.90, .28, .015), .3, coat=.6) if i % 2 else L.mat("st2", (.95, .88, .68), .3, coat=.6)
        K.prim("cylinder", "sw", m, SW, loc=(0, 0, .0125 + .025 * i), radius=.013, depth=.0252, vertices=24)
    G_ = K.empty("jui", (-.98, -.32, TZ - .02))
    Q.box((-1.0, -.30, TZ - .05), (.22, .20, .025), L.WOOD(), bev=.01)
    K.prim("cylinder", "leg", L.WOOD(), None, loc=(-1.0, -.30, .34), radius=.04, depth=.70, vertices=18)
    V.lathe("ju", [(0, 0), (.055, 0), (.065, .01), (.078, .24)], L.mat("fgl", (.80, .92, .70), .02, coat=1., alpha=.14), G_, n=50).visible_shadow = False
    V.lathe("ju", [(0, .012), (.056, .014), (.069, .17), (0, .17)], K.pbr("juc", (.95, .42, .02), .1, coat=.4, emit=(1, .40, .02), es=.15), G_, n=50)
    DP = K.prim("ico_sphere", "jdr", K.pbr("juc", (.95, .42, .02), .1, coat=.4, emit=(1, .40, .02), es=.15), None, radius=.012, subdivisions=3)
    c = Vector((.38, .10, TZ))

    def anim(t, lt, u):
        LA.rotation_euler = (0, .03 * math.sin(lt * 1.3), 0)
        k1, k2 = ease(seg(u, .06, .34)), ease(seg(u, .56, .88))
        a, m_, e = Vector((-.98, -.32, TZ + .02)), Vector((-.32, -.36, TZ + .62)), c + Vector((.02, 0, .0))
        p = a.lerp(m_, k1).lerp(e, k2)
        SW.location, SW.rotation_euler = p, (0, lerp(lerp(.20, .55, k1), 0, k2), 0)
        rp = 1 if u > .86 else 0
        M_.water(lambda X, Y: rp * .008 * np.sin(55 * np.hypot(X, Y) - lt * 10) * np.exp(-4 * np.hypot(X, Y)))
        h = p + Vector((math.sin(SW.rotation_euler.y), 0, math.cos(SW.rotation_euler.y))) * .50
        q = Matrix.Rotation(-.72, 3, "Z") @ (h - Vector((-.72, .55, 0)))                # into Ziad's frame
        zi(T, t, z, (max(.10, min(.62, q.x)), max(-.66, q.y), q.z, -.9, .4), (-.30, -.30, 1.00, -.6, .3), ease(seg(lt, 0, .25)), brows=.35, yaw=lerp(.0, .15, k2), pitch=lerp(.02, .22, k2), lean=.12 * k2, blink=lt - 1.9)
        d = (seg(u, .38, .52)) ** 2
        DP.location = p + Vector((0, 0, -.01 - .9 * d))
        DP.hide_render = not (.36 < u < .52)
        cam((lerp(.6, -.2, u), lerp(-2.9, -2.5, u), lerp(1.45, 1.75, u)), (lerp(-.42, -.10, ease(seg(u, .4, .9))), .2, lerp(1.32, 1.20, u)), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim
