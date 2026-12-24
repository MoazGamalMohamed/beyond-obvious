"""FILM 26, scene 4: Mr Earthquake. Everything he owns stands on springs. He shouts once, very loudly, and then he is quiet: not our neighbour."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import neigh as G
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "UCL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_knock)), dict(t0=w(0) - .3, f=live(s_hello)), dict(t0=e(0) + .12, f=live(s_jump)), dict(t0=w(1) - .25, f=live(s_enough)), dict(t0=w(2) - .3, f=live(s_calm)), dict(t0=w(3) - .3, f=live(s_arm)),
            dict(t0=w(4) - .3, f=live(s_thousand)), dict(t0=g(4, .60), f=live(s_onenote)), dict(t0=w(5) - .3, f=live(s_singer)), dict(t0=w(6) - .3, f=live(s_strike)), dict(t0=w(7) - .3, f=live(s_bye))]


def coil(r=.07, h=.3, n=5, th=.014):
    """A spring that can be squeezed: an empty; scale.z = length."""
    E = K.empty("spg", (0, 0, 0))
    K.tube("sg", [(r * math.cos(a), r * math.sin(a), h * a / (2 * PI * n)) for a in np.linspace(0, 2 * PI * n, 26 * n)], th, G.IRON(), E)
    E["h"] = h
    return E


class Spring:
    """A thing on four springs: set(t, s) shakes it; the springs stretch with it."""

    def __init__(self, loc, build, feet=((-.3, -.2), (.3, -.2), (-.3, .2), (.3, .2)), h=.3, p=0., k=1.):
        self.R, self.h, self.p, self.k = K.empty("sth", loc), h, p, k
        self.T = K.empty("stt", (0, 0, h), self.R)
        self.C = []
        for x, y in feet:
            c = coil(h=h)
            c.parent, c.location = self.R, (x, y, 0)
            self.C.append(c)
        build(self.T)

    def set(self, t, s):
        p, k = self.p, self.k
        z = max(-.55 * self.h, .22 * k * s * math.sin(17 * t + p) + .10 * k * s * abs(math.sin(29 * t + 2 * p)) + .010 * math.sin(3 * t + p))
        self.T.location = (.07 * k * s * math.sin(23 * t + p), .04 * s * math.sin(19 * t), self.h + z)
        self.T.rotation_euler = (.12 * s * math.sin(21 * t + p), .20 * k * s * math.sin(15 * t + 2 * p), .1 * s * math.sin(13 * t + p))
        for c in self.C:
            c.scale.z = (self.h + z) / self.h


def chair(E):
    m = O.WOOD(0)
    K.prim("cube", "ch", G.SAFF(), E, loc=(0, 0, .06), scale=(.32, .30, .07), size=2, bevel=.05)
    K.prim("cube", "ch", G.SAFF(), E, loc=(0, .27, .48), rot=(-.12, 0, 0), scale=(.31, .07, .36), size=2, bevel=.05)
    for x in (-1, 1):
        K.prim("uv_sphere", "ch", m, E, loc=(x * .33, .02, .22), scale=(.06, .28, .05), segments=30, ring_count=18)
        K.tube("ch", [(x * .33, -.18, .05), (x * .33, -.18, .20)], .025, m, E)


def table(E):
    K.prim("cylinder", "tb", O.WOOD(1), E, loc=(0, 0, .42), radius=.48, depth=.05, vertices=70, bevel=.012)
    K.tube("tb", [(0, 0, .0), (0, 0, .42)], .05, O.WOOD(1), E)
    K.prim("cube", "tb", O.WOOD(1), E, loc=(0, 0, .0), scale=(.33, .24, .02), size=2, bevel=.01)
    for i in range(4):
        a = 1.3 * i + .4
        V.lathe("tb", [(0, 0), (.045, 0), (.062, .09), (.058, .09), (.042, .012), (0, .012)], (O.EMER, G.RUST)[i % 2](), K.empty("cup", (.27 * math.cos(a), .27 * math.sin(a), .447), E), n=40)


def shelf(E):
    for z in (0, .42, .84):
        K.prim("cube", "sf", O.WOOD(1), E, loc=(0, 0, z), scale=(.62, .17, .022), size=2, bevel=.006)
    for x in (-.62, .62):
        K.prim("cube", "sf", O.WOOD(1), E, loc=(x, 0, .56), scale=(.022, .17, .58), size=2, bevel=.006)
    q = random.Random(3)
    x = -.55
    for i in range(16):
        w_ = q.uniform(.028, .048)
        K.prim("cube", "sf", (O.EMER, G.RUST, G.SAFF, G.OLIV)[i % 4](), E, loc=(x + w_, -.02, .60), scale=(w_ * .9, .12, q.uniform(.11, .16)), size=2, bevel=.004)
        x += 2 * w_
        if x > .5:
            break
    for i in range(5):
        V.lathe("sf", [(0, 0), (.05, 0), (.07, .10), (.045, .17), (.05, .20), (.04, .20), (0, .1)], (G.RUST, G.IVOR, O.EMER)[i % 3](), K.empty("vas", (-.46 + .23 * i, 0, .02), E), n=40)


def den(k=1., tgt=(0, .7, 1.0), y=2.9, seed=6):
    """The flat of the earthquake: cracked terracotta paper, cups glued on, chairs on springs. Returns set(t, s)."""
    f = G.flat((.30, .100, .030), 2, y, 24, k, seed, tgt=tgt, lamps=(), pipe=4)
    q = random.Random(9)
    for i in range(5):                                             # cracks, neatly sewn together
        x, z = -3.2 + 1.6 * i + q.uniform(-.3, .3), q.uniform(2.0, 2.7)
        P = [(x, y - .012, z)]
        for j in range(7):
            P.append((P[-1][0] + q.uniform(-.12, .12), y - .012, P[-1][2] - .17))
        K.tube("wl", P, .012, G.INK(), None, [.2, 1, 1, .2])
        for a, b in zip(P[1:-1:2], P[2::2]):
            K.tube("wl", [(a[0] - .08, y - .02, a[2]), (a[0] + .08, y - .02, a[2] - .02)], .008, G.IVOR(), None)
    L_ = []
    for x in (-1.5, 1.5):
        e = K.empty("lmp", (x, 1.2, 3.6))
        O.lamp((0, 0, -.95), 1.05, 62 * k, e)
        K.tube("lp", [(0, 0, 0), (0, 0, -.9)], .008, G.INK(), e)
        L_.append(e)
    F = [Spring((-2.0, 1.75, 0), chair, p=0), Spring((2.15, 1.55, 0), chair, p=2), Spring((1.05, 2.05, 0), table, p=1), Spring((-1.05, 2.55, 0), shelf, feet=((-.5, 0), (.5, 0)), p=3, k=.6)]
    F[0].R.rotation_euler.z, F[1].R.rotation_euler.z = -.5, .6

    def g(t, s):
        f(t, 1 + 8 * s)
        for e, p in zip(L_, (0, 1.4)):
            e.rotation_euler = (.12 * s * math.sin(9 * t), .05 * math.sin(2 * t + p) + .55 * s * math.sin(11 * t + p), 0)
        for o in F:
            o.set(t, s)
    return g


def s_knock(S, T):
    """Three polite knocks. The brass knocker near; behind it, tiny, Burghi stands on his toes and straightens his cap."""
    f = G.flat((.10, .125, .042), 0, 2.6, 14, 1., 2, pipe=5, lamps=((-1.4, .9, 2.5), (1.7, .9, 2.5)))
    D = G.Door((.35, 2.45, 0), (.30, .070, .018), 1.)
    G.sign(D.S, "quake")
    b = G.burghi()

    def anim(t, lt, u):
        f(t, .8)
        k = max(0, math.sin(2 * PI * 1.9 * (lt - .45))) if .45 < lt < 2.05 else 0
        D.set(0, k, .25 * (k < .1) * (lt > .7), t)
        bu(T, t, lt, b, -.28, 1.80, -2.55, z=.14, look=(.1, .4), wide=.2, brow=.5, tilt=.05, arms=(1.4, 2.3 + .35 * k), blink=lt - 1.2)
        cam((lerp(1.55, .90, u), lerp(.35, .65, u), lerp(1.05, 1.42, u)), (lerp(.05, .12, u), 2.1, lerp(1.18, 1.28, u)), 22, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_hello(S, T):
    """The door swings in: a pile of rock slabs on springs with a hat fills the whole frame. Good evening! Are you the one who hums?"""
    f = den(1., (0, .9, 1.3))
    M_ = G.Tenant("quake", (.80, 1.35, 0), -.30, 1.15)
    b = G.burghi()

    def anim(t, lt, u):
        f(t, .02)
        M_.set(t, (-.4, -.35), .1, .05, lt - .9, .5 - 1.3 * seg(u, .7, 1), .04 + .10 * seg(u, .75, 1), (.1, .1), .10, 0)
        bu(T, t, lt, b, -.95, .50, 2.35, z=.04, look=(.3, .5), wide=.2, brow=.7, tilt=-.10, arms=(1.1, 2.1), blink=lt - .7)
        cam((lerp(-1.15, -.55, u), lerp(-1.55, -1.30, u), lerp(1.05, .85, u)), (lerp(.0, .12, u), .95, lerp(1.12, 1.25, u)), 19, roll=lerp(-.08, .03, u))
        return {}
    return anim


def s_jump(S, T):
    """The whole flat jumps: chairs to the ceiling, the lamps in circles, Burghi flies through the picture with the letter; one cup rolls."""
    f = den(1.1, (0, .9, 1.1))
    M_ = G.Tenant("quake", (.0, 1.25, 0), 0, 1.1)
    b = G.burghi()

    def anim(t, lt, u):
        s = ease(seg(u, .0, .08)) * (1 - .55 * seg(u, .75, 1))
        f(t, 1.25 * s)
        M_.set(t, (0, .1), 1., 1., 9, -1, 1. * s, (1.4 + .3 * math.sin(20 * t), 1.4 + .3 * math.sin(23 * t)), -.05)
        a = lerp(.2, 3.0, u)
        bu(T, t, lt, b, lerp(-1.2, 1.35, u), .55, lerp(-.4, 2.2, u), z=.15 + 1.2 * abs(math.sin(a)) + .05 * math.sin(40 * t), look=(.3, .2), wide=1., brow=-1, tilt=.5 * math.sin(5 * lt), arms=(2.8, 2.6), blink=9, shake=1.)
        b.rotation_euler.y = 2 * PI * ease(u)
        q = .035 * s
        cam((lerp(-.8, .4, u) + q * math.sin(39 * t), -1.95 + q * math.sin(33 * t), 1.15 + q * math.sin(45 * t)), (.05, 1.1, 1.15 + q * math.sin(37 * t)), 18, roll=.12 * math.sin(6 * lt) * s)
        return {}
    return anim


def s_enough(S, T):
    """Enough! Enough! We have understood, sir. Burghi clings to the lamp that still swings, one shade on his head."""
    f = den(1., (0, .8, 1.7))
    b = G.burghi()
    E = K.empty("swg", (0, .75, 3.7))
    K.tube("sw", [(0, 0, 0), (0, 0, -1.45)], .012, G.INK(), E)
    O.lamp((0, 0, -1.52), 1.1, 60, E)

    def anim(t, lt, u):
        s = .45 * (1 - u) ** 1.5
        f(t, s)
        a = lerp(.40, .16, u) * math.sin(2.6 * lt)
        E.rotation_euler.y = a
        r = 2.05
        bu(T, t, lt, b, -r * math.sin(a), .75, .1, z=3.7 - r * math.cos(a) - .62, look=(.2 * math.sin(3 * t), -.3), wide=.8, brow=-.8, tilt=a, arms=(3.0, 3.0), blink=lt - .8)
        b.rotation_euler.y = a
        cam((lerp(-.75, .15, u), lerp(-1.25, -.95, u), lerp(1.05, 1.45, u)), (-.12 * math.sin(a) * 4, .75, 1.82), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_calm(S, T):
    """Did you see? One great shout, then he calms down. The slabs settle one on top of the other; he sips from a very small cup; Ziad beside him with the paper of a needle: big, small, nothing."""
    f = den(1., (0, .7, 1.2))
    M_ = G.Tenant("quake", (.62, 1.15, 0), -.15, 1.0)
    C_ = K.empty("cp", (0, 0, 0))
    V.lathe("cp", [(0, 0), (.040, 0), (.055, .08), (.051, .08), (.038, .010), (0, .010)], O.EMER(), C_, n=40)
    z = G.ziad()

    def anim(t, lt, u):
        s = .5 * (1 - ease(seg(u, .25, .62)))
        f(t, .5 * s)
        M_.set(t, (-.4 * u, -.3 * u), .5 - .5 * u, .8 * s, lt - 2.2, lerp(-1, .5, u), s, (.4, lerp(.6, 1.05, ease(seg(u, .5, .8)))), 0, 0)
        bpy.context.view_layer.update()
        C_.location = M_.A[1][1].matrix_world.translation + Vector((0, -.05, .06))
        z.location, z.rotation_euler = (-.55, .95, 0), (0, 0, .35)
        zi(T, t, z, (.34, -.36, 1.22, -.4, .9), None, 1, yaw=.25, pitch=-.03, brows=.35, blink=lt - .7)
        cam((lerp(-.85, .10, u), lerp(-1.75, -1.35, u), lerp(1.35, 1.25, u)), (lerp(-.05, .12, u), .9, 1.22), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_arm(S, T):
    """And where is my second arm? He turns round himself; his arm sits in the armchair, one leg over the other, and waves."""
    f = den(1., (0, .8, .9))
    b = G.burghi()
    AR = bpy.data.objects["b_arm.1"]
    AR.scale = (.001,) * 3
    E = K.empty("arm2", (.92, 1.05, .52))
    Spring((.92, 1.15, 0), chair, p=0).R.rotation_euler.z = -.45
    stl, orr = K.pbr("n_stl", (.42, .44, .40), .3, 1.), K.pbr("n_orr", (.86, .23, .015), .4, coat=.5)
    K.tube("am", [(0, 0, -.05), (.03, 0, .12), (-.03, -.02, .26)], .030, stl, E)
    K.prim("uv_sphere", "am", orr, E, loc=(0, 0, -.05), radius=.052, segments=26, ring_count=16)
    H = K.empty("ah", (-.03, -.02, .28), E)
    K.prim("uv_sphere", "am", G.IVOR(), H, radius=.048, segments=26, ring_count=16)
    for s in (-1, 1):
        K.tube("am", [(s * .02, 0, .03), (s * .07, -.01, .08), (s * .035, -.02, .14)], .018, orr, H, [1, 1, .7])

    def anim(t, lt, u):
        f(t, .02)
        a = lerp(.6, -.35, ease(seg(u, 0, .7)))
        bu(T, t, lt, b, -.42, .85, a, z=.05, look=(lerp(-.7, .9, ease(seg(u, .45, .7))), -.2), wide=.4, brow=-.5, tilt=.10 * math.sin(4 * lt), arms=(1.9, 0), blink=lt - .6)
        E.rotation_euler = (0, .45 * math.sin(6 * lt), 0)
        cam((lerp(-.95, .15, u), lerp(-1.25, -1.10, u), lerp(1.25, 1.05, u)), (lerp(-.30, .24, ease(u)), .85, lerp(1.05, .90, u)), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_thousand(S, T):
    """Earthquakes have a thousand tones at once: a wall of bells, small, large, tin, brass; every one swings in its own time."""
    A.air("night26", 1.2, (0, 2, 1.4))
    G.paper_((.30, .100, .030), 2.8, 14, 5.4, 3, 2)
    B, q = [], random.Random(7)
    MB = (O.GOLD(), G.COP(), O.EMER(), G.IRON(), O.BRASS())
    for j in range(5):
        zz = 2.62 - .50 * j
        K.tube("rd", [(-4, 2.35, zz), (4, 2.35, zz)], .018, O.WOOD(1), None)
        for i in range(13):
            s = q.uniform(.9, 2.0)
            e = K.empty("bel", (-2.7 + .45 * i + q.uniform(-.05, .05), 2.35, zz))
            V.lathe("bl", [(0, 0), (.03, -.01), (.055, -.05), (.070, -.13), (.105, -.19), (.112, -.20), (.10, -.205), (.06, -.13), (0, -.03)], MB[q.randrange(5)], e, n=40)
            K.prim("uv_sphere", "bl", G.INK(), e, loc=(0, 0, -.20), radius=.022, segments=18, ring_count=10)
            e.scale = (s,) * 3
            B.append((e, q.uniform(9, 34) / s, q.uniform(0, 6)))
    O.key(1.3, (0, 2, 1.4))
    for x in (-1.6, 1.6):
        O.lamp((x, 1.2, 2.9), 1., 60)

    def anim(t, lt, u):
        for e, w_, p in B:
            e.rotation_euler = (.25 * math.sin(.8 * w_ * t + p), .75 * math.sin(w_ * t + p), 0)
        cam((lerp(-1.6, .5, u), lerp(-.35, -.95, u), lerp(1.95, 1.45, u)), (lerp(-.7, .3, u), 2.4, 1.50), 21, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_onenote(S, T):
    """And our neighbour has one single tone: the dark, one great bell under one lamp, slowly there... slowly back."""
    A.air("night26", .9, (0, 1, 1.4))
    G.paper_((.30, .100, .030), 5.0, 24, 5.4, 3, 2)
    O.parquet(-3, 6, 7)
    E = K.empty("big", (0, 1.4, 3.0))
    V.lathe("bg", [(0, 0), (.16, -.02), (.32, -.18), (.40, -.55), (.44, -.95), (.62, -1.30), (.68, -1.36), (.62, -1.38), (.38, -.95), (0, -.10)], G.COP(), E, n=100)
    for z_, r in ((-.42, .392), (-1.20, .565)):
        K.prim("torus", "bg", O.GOLD(), E, loc=(0, 0, z_), major_radius=r, minor_radius=.016, major_segments=90)
    K.tube("bg", [(0, 0, 0), (0, 0, 2)], .03, G.IRON(), None).location = (0, 1.4, 3.0)
    CL = K.empty("clp", (0, 1.4, 2.9))
    K.tube("bg", [(0, 0, 0), (0, 0, -1.35)], .022, G.IRON(), CL)
    K.prim("uv_sphere", "bg", O.GOLD(), CL, loc=(0, 0, -1.42), radius=.11, segments=36, ring_count=20)
    O.lamp((-1.5, .3, 2.7), 1.1, 150)
    K.light("SPOT", (1.6, -1.8, 3.6), 260, (1, .78, .42), .2, (0, 1.4, 1.8), angle=40)
    b = G.burghi()

    def anim(t, lt, u):
        a = math.sin(1.5 * lt)
        E.rotation_euler.y, CL.rotation_euler.y = .32 * a, .42 * math.sin(1.5 * lt - .35)
        bu(T, t, lt, b, -1.45, .80, -.5, z=0, look=(.75 * -a, .6), wide=.4, brow=.2, tilt=-.12 * a, arms=(1.3, 1.3), blink=lt - 1.2)
        cam((lerp(-1.1, .5, u), lerp(-2.1, -1.8, u), lerp(.75, 1.15, u)), (-.30, 1.2, 1.40), 18, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_singer(S, T):
    """One note, nine days: the worst singer in history! He sticks two corks where his ears would be and shakes his head."""
    f = den(1., (0, .7, 1.2), seed=8)
    b = G.burghi()
    H = bpy.data.objects["b_head"]
    CK = []
    for s in (-1, 1):
        e = K.empty("crk", (s * .40, 0, .23), H)
        K.prim("cylinder", "ck", mat("n_crk", (.52, .30, .13), .95, bump=1.6, bscale=40), e, rot=(0, PI / 2, 0), radius=.058, depth=.15, vertices=36, bevel=.010)
        CK.append((e, s))

    def anim(t, lt, u):
        f(t, .03)
        k = ease(seg(u, .10, .30))
        a = .16 * math.sin(6.5 * lt) * seg(u, .4, .5)
        for e, s in CK:
            e.location.x = s * lerp(.62, .395, k)
        bu(T, t, lt, b, 0, .75, .06, z=.05, look=(.2, .2), wide=lerp(.5, -.1, k), brow=-.7, yaw=a, tilt=.5 * a, arms=(lerp(2.6, 1.2, ease(seg(u, .32, .5))),) * 2, blink=lt - 1.6)
        cam((lerp(.70, -.25, u), lerp(-.95, -.72, u), lerp(1.12, 1.34, u)), (0, .7, 1.24), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_strike(S, T):
    """So it is not him. We cross out his name. The list with four small pictures; a pencil as thick as a tree strikes the first one through."""
    A.air("night26", 1., (0, 0, .1))
    O.parquet(-3, 4, 4)
    K.prim("cube", "ls", O.WOOD(1), None, loc=(0, 0, .02), scale=(.62, .84, .02), size=2, bevel=.012)
    K.prim("cube", "ls", G.PAPR(), None, loc=(0, -.02, .045), scale=(.55, .74, .005), size=2, bevel=.002)
    K.prim("cube", "ls", O.BRASS(), None, loc=(0, .77, .07), scale=(.16, .045, .025), size=2, bevel=.012)
    for i, k in enumerate(("quake", "volcano", "ice", "peak")):
        e = K.empty("row", (-.24, .50 - .33 * i, .060))
        s = G.sign(e, k)
        s.location, e.rotation_euler, e.scale = (0, 0, 0), (-PI / 2, 0, 0), (1.25,) * 3
        K.tube("ls", [(.08, .50 - .33 * i, .055), (.40, .50 - .33 * i, .055)], .004, G.OLIV(), None)
    P = [(lerp(-.52, .46, f), .50 + .035 * math.sin(9 * f) - .02 * f, .064) for f in np.linspace(0, 1, 60)]
    LN = [K.tube("lnx", P[i:i + 2], .013, G.RUST(), None) for i in range(59)]
    PE = K.empty("pen", (0, 0, 0))
    K.prim("cylinder", "pn", G.SAFF(), PE, loc=(0, 0, .62), radius=.052, depth=.90, vertices=6)
    K.prim("cone", "pn", G.IVOR(), PE, loc=(0, 0, .10), rot=(PI, 0, 0), radius1=.052, radius2=.012, depth=.15, vertices=24)
    K.prim("cone", "pn", G.RUST(), PE, loc=(0, 0, .015), rot=(PI, 0, 0), radius1=.014, radius2=.001, depth=.035, vertices=16)
    O.key(1.2, (0, .2, 0))
    O.lamp((-.9, .9, 1.35), .8, 30)

    def anim(t, lt, u):
        k = ease(seg(u, .38, .66))
        j = int(59 * k)
        for i, o in enumerate(LN):
            o.hide_render = i >= j
        q = Vector(P[min(59, j)])
        up = .22 * (1 - ease(seg(u, .22, .38))) + .20 * ease(seg(u, .70, .9))
        PE.location, PE.rotation_euler = q + Vector((0, 0, up)), (.45, .50 + .05 * math.sin(5 * t), 0)
        cam((lerp(-.55, .25, u), lerp(-.95, -.55, u), lerp(1.05, .95, u)), (lerp(.02, -.03, u), lerp(.05, .22, u), .05), 23, roll=lerp(-.14, .07, u))
        return {}
    return anim


def s_bye(S, T):
    """Sorry for the disturbance, sleep well! He bows and pulls the door shut, and the whole wall jumps once more: he lies flat on the floor with a plate on his head."""
    f = G.flat((.10, .125, .042), 0, 2.6, 14, 1., 2, pipe=5, lamps=((-1.4, .9, 2.5), (1.7, .9, 2.5)))
    D = G.Door((.35, 2.45, 0), (.30, .070, .018), 1.)
    G.sign(D.S, "quake")
    b, z = G.burghi(), G.ziad()

    def anim(t, lt, u):
        c = ease(seg(u, .42, .56))
        s = math.exp(-5 * (u - .60) * 1.6) if u > .60 else 0
        f(t, 1 + 14 * s)
        D.set(.75 * (1 - c), .8 * s * abs(math.sin(24 * t)), 1.4 * s, t)
        n = .35 * math.sin(PI * seg(u, .0, .40)) ** .7
        h = .42 * s * abs(math.sin(9 * (u - .6) * 3))
        bu(T, t, lt, b, .15, 1.45, -.45, z=.04 + h, look=(-.2, .1), wide=.2 + .8 * s, brow=.8 - 1.8 * s, nod=n, tilt=.25 * s * math.sin(20 * t), arms=(1.3 + 1.2 * s, 1.2 + 1.3 * s), blink=lt - .9, shake=s)
        z.location, z.rotation_euler = (-.80, 1.35, .10 * h), (0, 0, .35)
        zi(T, t, z, None, None, 1, yaw=.45, pitch=.05 - .1 * s, brows=.3 + .7 * s, lids=.2 + .5 * s, blink=lt - 1.4)
        q = .03 * s
        cam((lerp(-1.0, -.2, u) + q * math.sin(41 * t), lerp(-1.35, -1.15, u), 1.20 + q * math.sin(47 * t)), (-.08, 1.6, 1.18), 19, roll=lerp(-.05, .05, u) + .05 * s * math.sin(20 * t))
        return {}
    return anim
