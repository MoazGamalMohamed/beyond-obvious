"""FILM 28, scene 3: Burghi drives the taxi; his passenger weighs as much as a man and does not pay.

Lines: 0 B taxi! where to, gentlemen? | 1 Z to the museum. And we have... a passenger | 2 B this is no passenger. This is lunch! | 3 Z her weight is 58 kilos, like any passenger | 4 B and the smell? I count it as a second passenger! | 5 Z mind the tail! | 6 B why does she look at me in the mirror? | 7 Z because her eyes do not close | 8 B take her out! And I will sell the car!"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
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
SOURCES = [(1, 1, "Smithsonian"), (3, 3, "PBS NOVA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_come)), dict(t0=w(0) - .3, f=live(s_where)), dict(t0=w(1) - .3, f=live(s_guest)), dict(t0=w(2) - .3, f=live(s_lunch)), dict(t0=w(3) - .3, f=live(s_weigh)), dict(t0=w(4) - .3, f=live(s_smell)),
            dict(t0=e(4) + .1, f=live(s_hill)), dict(t0=w(5) - .3, f=live(s_tail)), dict(t0=w(6) - .3, f=live(s_mirror)), dict(t0=w(7) - .3, f=live(s_eye)), dict(t0=w(8) - .3, f=live(s_out)), dict(t0=g(8, .55), f=live(s_sell))]


def cap(b=None):
    """The driver's cap on Burghi's head."""
    H = bpy.data.objects["b_head"]
    m = mat("c_cap", (.045, .13, .10), .7, bump=.4, bscale=40)
    e = K.empty("cap", (0, .03, .355), H)
    e.rotation_euler.x = -.10
    V.lathe("cp", [(.30, 0), (.31, .05), (.37, .12), (.33, .18), (0, .20)], m, e, n=60)
    K.prim("torus", "cp", G.SAFF(), e, loc=(0, 0, .03), scale=(1, 1, 1.5), major_radius=.307, minor_radius=.016, major_segments=60)
    K.prim("cylinder", "cp", G.INK(), e, loc=(0, -.24, .0), rot=(.18, 0, 0), scale=(.95, .75, 1), radius=.23, depth=.018, vertices=50, bevel=.005)
    K.prim("uv_sphere", "cp", O.GOLD(), e, loc=(0, -.352, .10), scale=(.035, .012, .035), segments=24, ring_count=14)


def driver():
    b = CO.burghi(snorkel=False)
    cap()
    return b


def taxi(loc=(0, 0, 0), s=1.):
    """The lemon yellow round car with a chequered belt and a lamp on the roof; drives to +x."""
    E, wh = GR.car(loc, s, (.90, .55, .035))
    for i in range(14):
        for sd in (-1, 1):
            K.prim("cube", "chq", G.INK() if i % 2 else O.IVOR(), E, loc=(-.86 + .125 * i, sd * .535, .655), scale=(.0625, .008, .035), size=2)
    K.prim("cube", "chq", K.pbr("c_txl", (1, .74, .28), .3, emit=(1, .62, .16), es=1.1), E, loc=(-.10, 0, 1.34), scale=(.10, .20, .055), size=2, bevel=.025)
    return E, wh


def town(k=1., look="sout27", n=22, seed=3, y=(3.2, 5.0), tgt=(0, 1, 1)):
    """A sunny street: houses in sand, honey, rust and green with awnings, cobbles, palms. Returns nothing; things stand still, the camera and the car move."""
    P.air(look, k, tgt)
    q = random.Random(seed)
    K.prim("plane", "std", mat("c_str", (.40, .285, .15), .85, bump=.6, bscale=26, col2=(.31, .21, .10), cscale=2), None, loc=(0, 0, 0), size=160)
    C_ = [(.74, .50, .22), (.62, .27, .08), (.08, .26, .18), (.82, .64, .36), (.55, .38, .16), (.035, .17, .14)]
    ms = [mat("c_hs%d" % i, c, .8, bump=.3, bscale=10) for i, c in enumerate(C_)]
    x = -17.
    i = 0
    while x < 17:
        w, h = q.uniform(1.7, 2.6), q.uniform(2.0, 3.6)
        y0 = y[0] + q.uniform(0, .25)
        K.prim("cube", "hs", ms[i % 6], None, loc=(x + w / 2, y0 + 1.2, h / 2), scale=(w / 2 - .02, 1.2, h / 2), size=2, bevel=.03)
        K.prim("cube", "hs", ms[(i + 3) % 6], None, loc=(x + w / 2, y0 + 1.1, h + .05), scale=(w / 2 + .05, 1.32, .06), size=2, bevel=.02)
        nw = 2 if w < 2.2 else 3
        for j in range(nw):
            for l in range(1, int(h / 1.0)):
                xx = x + w * (j + .5) / nw
                K.prim("cube", "hw", mat("c_wg", (.05, .12, .085), .08, coat=1.), None, loc=(xx, y0 - .005, l * 1.0 + .45), scale=(.17, .02, .27), size=2, bevel=.01)
                for sd in (-1, 1):
                    K.prim("cube", "hw", ms[(i + 2) % 6], None, loc=(xx + sd * .27, y0 - .02, l * 1.0 + .45), scale=(.085, .015, .28), size=2, bevel=.005)
        K.prim("cube", "hd", ms[(i + 4) % 6], None, loc=(x + w * .3, y0 - .01, .42), scale=(.22, .03, .42), size=2, bevel=.01)
        a = K.empty("awn", (x + w * .62, y0, .98))
        for l in range(6):
            K.prim("cube", "aw", O.IVOR() if l % 2 else ms[(i + 1) % 6], a, loc=(-.375 + .15 * l, -.24, 0), rot=(.38, 0, 0), scale=(.074, .26, .012), size=2)
        x += w
        i += 1


def ride(T_, wh, t, v=1., hop=0.):
    T_.location.z = .03 * abs(math.sin(9 * t)) * v + hop
    T_.rotation_euler.y = .03 * math.sin(7 * t) * v
    for o in wh:
        o.rotation_euler.y = 8 * t * v


def s_come(S, T):
    """A horn. A lemon yellow taxi shoots round into the sunny street and stops in front of us with a nod."""
    town()
    X_, wh = taxi((0, 1.3, 0), 1.0)
    b = driver()
    P.key(.4, (0, 1.2, .8))

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, 0, .66)) ** 3
        ride(X_, wh, t * (1 - k) + 0, 1 - k)
        X_.location.x = lerp(-9, -.15, k)
        X_.rotation_euler.y = .10 * math.sin(PI * seg(u, .60, .80)) + .02 * math.sin(20 * t) * (u > .66)
        bu(T, t, lt, b, X_.location.x + .10, 1.0, .25, z=.32 + X_.location.z, look=(.4, 0), brow=.6, arms=(1.1, 1.1), blink=lt - 1.5)
        cam((lerp(2.6, .5, u), lerp(-1.6, -2.0, u), lerp(.40, 1.05, u)), (lerp(-1.6, .0, ease(seg(u, 0, .7))), 1.3, .85), 21, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """Taxi! Where to, gentlemen? He leans out at the side with the cap; the meter ticks; he polishes the lamp with his elbow."""
    town(seed=4)
    X_, wh = taxi((0, 1.6, 0), 1.15)
    b = driver()
    P.key(.5, (0, 1.0, 1.))

    def anim(t, lt, u):
        ride(X_, wh, 0, 0)
        X_.location.z = .008 * math.sin(38 * t)
        bu(T, t, lt, b, .30, .62, -.10 + .15 * math.sin(2 * lt), look=(-.2, .1), brow=.8, tilt=-.12, arms=(1.55 + .15 * math.sin(6 * lt), .5), blink=lt - .8)
        cam((lerp(-.65, .75, u), lerp(-1.65, -1.40, u), lerp(1.35, 1.10, u)), (.16, 1.0, lerp(.95, 1.0, u)), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_guest(S, T):
    """To the museum. And we have... a passenger. Ziad steps aside: behind him she sits upright on a suitcase, very much a lady, in a head scarf."""
    town(seed=5)
    z = P.ziad((-.10, 1.2, 0), 0)
    F, act = CO.cola(None, 1.7)
    I.stone if False else None
    K.prim("cube", "cas", P.LEAT(), None, loc=(.42, 1.75, .19), scale=(.42, .22, .19), size=2, bevel=.04)
    for x in (.22, .62):
        K.prim("cube", "cas", O.BRASS(), None, loc=(x, 1.525, .20), scale=(.025, .01, .19), size=2, bevel=.003)
    P.key(.5, (0, 1.4, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .42, .62))
        z.location.x = lerp(.38, -.62, k)
        F.location, F.rotation_euler = (.45, 1.72, 1.12), (0, 1.05 + .02 * math.sin(2 * t), PI / 2 - .95)
        act(t, .05, .12, 0, (.3, -.3), tail=.6)
        zi(T, t, z, (.55 * k + .22, -.30, lerp(.95, 1.12, k), -.7, .5), (-.30, -.10, .9, -.2, .6), 1, yaw=lerp(.0, .45, k), brows=.5, blink=lt - .9)
        cam((lerp(-.6, .35, u), lerp(-1.5, -1.05, u), lerp(1.35, 1.15, u)), (lerp(.25, .02, u), 1.5, lerp(1.15, 1.05, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_lunch(S, T):
    """This is no passenger. This is lunch! Burghi with a napkin round his neck, a brass fork in each claw; her eye turns slowly towards the fork."""
    town(seed=6)
    F, act = CO.cola(None, 2.0)
    b = driver()
    K.prim("cube", "npk", O.IVOR(), bpy.data.objects["b_body"], loc=(0, -.29, .30), rot=(.1, PI / 4, 0), scale=(.13, .012, .13), size=2, bevel=.006)
    f1, f2 = K.empty("frk", (0, 0, 0)), K.empty("frk", (0, 0, 0))
    for f in (f1, f2):
        K.tube("fr", [(0, 0, -.12), (0, 0, .10)], .009, O.BRASS(), f)
        for i in range(3):
            K.tube("fr", [(0, 0, .10), (.022 * (i - 1), 0, .125), (.022 * (i - 1), 0, .19)], .0055, O.BRASS(), f)
    P.key(.5, (0, 1.2, 1.))

    def anim(t, lt, u):
        F.location, F.rotation_euler = (.56, 1.55, 1.02), (0, .55, PI / 2 - .55)
        act(t, .05, .2, 0, (.8, -.2), brow=.7 * seg(u, .6, .7))
        bu(T, t, lt, b, -.48, 1.15, .35, look=(.7, .1), brow=.7, tilt=.08 * math.sin(6 * lt), arms=(1.5, 1.5 + .2 * math.sin(7 * lt)), blink=lt - 1.2)
        d = .02 * math.sin(7 * lt)
        f1.location, f2.location = (-.95, .92, 1.08), (-.10, .86, 1.10 + d)
        f1.rotation_euler, f2.rotation_euler = (0, -.2, 0), (0, .35, 0)
        cam((lerp(.55, -.45, u), lerp(-1.35, -1.05, u), lerp(1.15, 1.45, u)), (.02, 1.25, 1.05), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_weigh(S, T):
    """Her weight is like that of any passenger. A big beam scale in the street: she in one pan, Ziad's double in the other, a man with a suitcase; it balances exactly."""
    town(seed=7)
    F, act = CO.cola(None, 1.8)
    M_ = CO.folk("clerk1", (0, 0, 0))
    b = K.empty("bem", (0, 1.9, 2.25))
    K.tube("bm", [(-1.35, 0, 0), (0, 0, .06), (1.35, 0, 0)], .045, O.BRASS(), b, [.6, 1.3, .6])
    K.tube("pos", [(0, 1.95, 0), (0, 1.95, 2.45)], .07, O.BRASS(), None)
    V.lathe("pos", [(.45, 0), (.42, .06), (.10, .12), (0, .12)], O.BRASS(), None, n=60).location = (0, 1.95, 0)
    PN = []
    for s in (-1, 1):
        p = K.empty("pan", (s * 1.2, 1.75, .6))
        V.lathe("pn", [(0, -.05), (.40, -.02), (.58, .06), (.60, .06), (.42, -.05), (0, -.08)], O.BRASS(), p, n=70)
        for a in (0, 2.1, 4.2):
            K.tube("pn", [(.57 * math.cos(a), .57 * math.sin(a), .06), (0, .10, 1.65)], .008, O.BRASS(), p)
        PN.append(p)
    P.key(.5, (0, 1.6, 1.))

    def anim(t, lt, u):
        a = .16 * math.cos(5 * lt) * math.exp(-1.7 * lt)
        b.rotation_euler.y = a
        for s, p in zip((-1, 1), PN):
            p.location.z = .55 - s * 1.2 * math.sin(a)
        F.location, F.rotation_euler = (-1.2, 1.72, PN[0].location.z + .30), (-.2, 0, .1)
        act(t, .05, .15, 0, (.2, .3))
        M_.R.location = (1.2, 1.75, PN[1].location.z - .02)
        M_.pose(t, look=(-.6, -.1), wide=.6, brow=-.4, a=(.40, -.1, .75), b=(-.40, -.1, .75), blink=lt - 1.2)
        cam((lerp(-1.3, .5, ease(u)), lerp(-1.9, -2.2, u), lerp(.75, 1.35, u)), (lerp(-.35, .02, u), 1.8, 1.12), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_smell(S, T):
    """And the smell? I count it as a second passenger! The smell itself: a big honey green cloud with two sleepy eyes that takes its seat beside her; Burghi, a clothes peg on his beak, sets the meter to two."""
    town(seed=8)
    b = driver()
    F, act = CO.cola(None, 1.6)
    q = random.Random(4)
    m = K.pbr("c_sml", (.46, .47, .10), .9, sss=.6, alpha=.75, emit=(.30, .32, .04), es=.10)
    E = K.empty("sml", (0, 0, 0))
    PF = [(K.prim("ico_sphere", "sm", m, E, radius=q.uniform(.13, .23), subdivisions=4), q.uniform(0, 6)) for _ in range(16)]
    HM = [(.30 * math.cos(i * 2.4) * (i / 16) ** .5, .16 * math.sin(i * 2.4) * (i / 16) ** .5, .30 * math.sin(i * 1.3)) for i in range(16)]
    ey = Z5.eyes(E, .055, .09, -.33, .06)
    H = bpy.data.objects["b_head"]
    for s in (-1, 1):
        K.prim("cube", "peg", O.WOOD(1), H, loc=(s * .035, -.375, .02), rot=(0, s * .15, 0), scale=(.012, .05, .05), size=2, bevel=.004)
    K.prim("cube", "bnc", P.LEAT(), None, loc=(.45, 1.9, .28), scale=(.95, .30, .10), size=2, bevel=.05)
    K.prim("cube", "bnc", P.LEAT(), None, loc=(.45, 2.16, .72), scale=(.95, .08, .36), size=2, bevel=.05)
    P.key(.5, (0, 1.4, 1.))

    def anim(t, lt, u):
        for (o, p), h in zip(PF, HM):
            o.location = (h[0] + .04 * math.sin(2 * t + p), h[1] + .03 * math.cos(1.7 * t + p), h[2] + .04 * math.sin(1.4 * t + 2 * p))
        E.location = (lerp(.2, .92, ease(seg(u, .1, .4))), 1.72, .82 + .05 * math.sin(2 * t))
        Z5.look(ey, -.3, 0, .055, 9, 0)
        for e_, _ in ey:
            e_.scale.z = .55
        F.location, F.rotation_euler = (.10, 1.75, 1.0), (0, 1.0, PI / 2 + .85)
        act(t, .05, .1, 0, (.6, .2), tail=.5, brow=.2)
        bu(T, t, lt, b, -.72, 1.10, .30, look=(.7, .1), brow=-.6, wide=.4, tilt=-.10, arms=(1.0, 1.5 + .3 * math.sin(5 * lt) * (u > .5)), blink=lt - 1.0)
        cam((lerp(-.6, .4, u), lerp(-1.45, -1.25, u), lerp(1.40, 1.15, u)), (.06, 1.5, .98), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hill(S, T):
    """The taxi leaps over a hill in the sun, all four wheels in the air, the great tail out of the back window like a flag."""
    P.air("sout27", 1., (0, 2, 1))
    n = 120
    X_, Y_ = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-3, 22, n))
    h = lambda x, y: 1.15 * np.exp(-((x + .8) / 1.9) ** 2 - np.minimum(0, y - .2) ** 2 * 1.2) + .8 * np.sin(.5 * y + .3 * x) * np.clip((y - 4) / 8, 0, 1)
    K.mesh("hil", np.stack([X_, Y_, h(X_, Y_)], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], mat("c_hil", (.30, .27, .08), .9, bump=.7, bscale=7, col2=(.45, .31, .11), cscale=.6), None)
    C_, wh = taxi((0, 0, 0), 1.0)
    F, act = CO.cola(C_, 2.1)
    F.location, F.rotation_euler = (-.62, 0, 1.02), (0, -.10, PI)
    b = driver()
    q = np.random.default_rng(3).random((160, 4))
    DU = W.Dots(160, (.62, .43, .20), 0., "dst")

    def anim(t, lt, u):
        x = lerp(-5.2, 4.2, u)
        g_ = float(h(np.array(x), np.array(1.5)))
        k = seg(u, .42, .82)
        air_ = 1.35 * math.sin(PI * k) if 0 < k < 1 else 0
        C_.location = (x, 1.5, max(g_, 0) * (1 - (k > 0)) + (lerp(1.05, 0, k) + air_ if k > 0 else 0))
        C_.rotation_euler = (0, lerp(-.42, .30, k) if k > 0 else -.38 * seg(u, .15, .3), 0)
        for o in wh:
            o.rotation_euler.y = 14 * lt
        act(t, .4, .5, 0, tail=.8 * math.sin(9 * lt))
        bu(T, t, lt, b, x + .15, 1.18, .5, z=C_.location.z + .30, look=(.6, .3), wide=1, brow=.8, arms=(1.8, 1.8), blink=9)
        f = np.maximum(0, lt * 1.2 - q[:, 0] * 1.2)
        DU.set(np.column_stack([lerp(-5.2, 4.2, 1) * 0 - 4.5 + 6 * q[:, 0] + .4 * f * (q[:, 1] - .8), 1.5 + .8 * (q[:, 2] - .5), h(-4.5 + 6 * q[:, 0], 0 * q[:, 0] + 1.5) + .5 * f * q[:, 3]]), .07 * q[:, 1] * np.exp(-1.6 * f) * (f > 0) * (q[:, 0] * 6 - 4.5 < min(x, -.6)))
        cam((lerp(.4, 1.0, u), lerp(-3.6, -3.0, u), lerp(.45, .75, u)), (lerp(-1.6, 1.0, ease(u)), 1.5, lerp(1.0, 1.35, u)), 19, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_tail(S, T):
    """Mind the tail! Inside the taxi: the great fan of the tail beats against the horn with every bump: beep, beep; Ziad, squeezed under her, only half to be seen."""
    inside()
    z = P.ziad((.42, 1.75, -.25), 0)
    F, act = CO.cola(None, 2.5)
    b = driver()

    def anim(t, lt, u):
        h = .05 * abs(math.sin(7 * lt))
        F.location, F.rotation_euler = (.12, 1.28, .84 + h), (.15, .06 * math.sin(7 * lt), .10)
        act(t, .1, .4, 0, (.3, -.2), tail=.9 * math.sin(7 * lt))
        z.location.z = -.25 + h
        zi(T, t, z, (.45, -.42, 1.45, -1., .5), (-.40, -.42, 1.45, -1., .5), 1, yaw=.4 * math.sin(2 * lt), brows=.9, pitch=-.1, blink=lt - .7)
        bu(T, t, lt, b, -.62, 1.75, .2, z=.30 + h, look=(.5, .3), wide=.6, brow=-.5, arms=(1.2, 1.2), blink=lt - .9)
        moving(t)
        cam((lerp(-.35, .30, u), lerp(-.95, -.70, u), lerp(1.35, 1.20, u) + .3 * h), (.05, 1.4, 1.12 + .2 * h), 20, roll=.04 * math.sin(7 * lt))
        return {}
    return anim


_MV = []


def inside(k=1.):
    """The inside of the taxi, looking back from the dashboard: honey leather, two windows with houses that run past."""
    P.air("sout27", .7, (0, 1.4, 1.1))
    le, y_ = P.LEAT(), K.pbr("cpt0.90", (.90, .55, .035), .22, coat=1.)
    K.prim("cube", "ins", le, None, loc=(0, 2.15, .62), scale=(1.35, .14, .55), size=2, bevel=.08)
    for i in range(9):
        K.tube("ins", [(-1.2 + .3 * i, 2.0, .15), (-1.2 + .3 * i, 1.99, 1.12)], .010, G.INK(), None)
    K.prim("cube", "ins", le, None, loc=(0, 1.7, .10), scale=(1.35, .55, .10), size=2, bevel=.05)
    for a, b in (((-1.5, 2.3, 1.1), (-1.35, 2.3, 1.95)), ((1.5, 2.3, 1.1), (1.35, 2.3, 1.95)), ((0, 2.32, 1.1), (0, 2.32, 1.95))):
        K.tube("ins", [a, b], .06, y_, None)
    K.prim("cube", "ins", y_, None, loc=(0, 1.5, 2.02), scale=(1.6, 1.1, .06), size=2, bevel=.04)
    K.prim("cube", "ins", y_, None, loc=(0, 2.3, 1.12), scale=(1.6, .07, .07), size=2, bevel=.03)
    q = random.Random(8)
    _MV.clear()
    C_ = [(.74, .50, .22), (.62, .27, .08), (.08, .26, .18), (.82, .64, .36), (.55, .38, .16), (.035, .17, .14)]
    for i in range(14):
        h = q.uniform(1.6, 3.4)
        e = K.empty("mvh", (0, 0, 0))
        K.prim("cube", "mvh", mat("c_hs%d" % (i % 6), C_[i % 6], .8), e, loc=(0, 0, h / 2), scale=(.95, .5, h / 2), size=2, bevel=.03)
        for j in (-1, 1):
            K.prim("cube", "mvh", mat("c_wg", (.05, .12, .085), .08, coat=1.), e, loc=(j * .42, -.51, 1.45), scale=(.17, .02, .25), size=2)
        _MV.append((e, i))
    K.light("AREA", (-1.2, -1.2, 2.6), 60 * k, (1, .82, .52), 1., (0, 1.5, 1.)).visible_glossy = False
    K.light("AREA", (1.6, -.9, 1.4), 24 * k, (.6, 1, .78), 1., (0, 1.5, 1.)).visible_glossy = False


def moving(t, v=6.):
    for e, i in _MV:
        e.location = ((i * 2.2 - v * t) % 30.8 - 15.4, 8.5, -.3)


def s_mirror(S, T):
    """Why does she look at me in the mirror? A brass rear view mirror fills the picture; in it one big golden eye; below, Burghi's eyes, which look up, away, up again."""
    inside(.8)
    b = driver()
    M_ = K.empty("mir", (.10, .72, 1.62))
    K.prim("uv_sphere", "mir", O.BRASS(), M_, loc=(0, .02, 0), scale=(.46, .035, .165), segments=60, ring_count=30)
    K.tube("mir", [(0, .03, .14), (0, .05, .40)], .02, O.BRASS(), M_)
    K.prim("uv_sphere", "mir", K.pbr("c_mir", (.016, .085, .085), .12, coat=1.), M_, loc=(0, -.012, 0), scale=(.42, .028, .135), segments=60, ring_count=30)
    ey = K.empty("eye", (0, -.045, 0), M_)
    K.prim("uv_sphere", "eye", K.pbr("c_eye", (.95, .74, .30), .06, coat=1., emit=(1, .70, .18), es=.10), ey, scale=(.115, .020, .112), segments=60, ring_count=36)
    pu = K.prim("uv_sphere", "eye", K.pbr("5k", (.01, .01, .02), .04, coat=1.), ey, loc=(0, -.016, 0), scale=(.055, .010, .066), segments=40, ring_count=26)
    K.prim("torus", "eye", O.GOLD(), ey, loc=(0, -.010, 0), rot=(PI / 2, 0, 0), major_radius=.123, minor_radius=.007, major_segments=70)
    for x, z_, r in ((-.27, .03, .035), (.26, -.04, .03), (-.21, -.06, .018), (.22, .06, .02)):
        K.prim("uv_sphere", "eye", K.pbr("c_sp", (.80, .66, .40), .4), M_, loc=(x, -.030, z_), scale=(r, .010, r), segments=20, ring_count=14)

    def anim(t, lt, u):
        moving(t)
        a = 1 if (int(lt / .8) % 2) == 0 else 0
        M_.rotation_euler = (0, .03 * math.sin(7 * lt), 0)
        pu.location = (.030 * math.sin(.9 * lt), -.016, -.030)
        bu(T, t, lt, b, -.22, 1.10, .05, z=.08 + .03 * abs(math.sin(7 * lt)), look=(.35 * a - .5 * (1 - a), .9 * a - .1), wide=.6 * a, brow=-.8, arms=(1.4, 1.4), blink=(lt % .8) - .02)
        cam((lerp(-.35, .20, u), lerp(-.95, -.62, u), lerp(1.12, 1.45, u)), (lerp(-.05, .04, u), 1.0, lerp(1.30, 1.42, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_eye(S, T):
    """Because her eyes do not close. Close on her: the gold ring of the eye, houses run through its shine; Ziad's hand waves in front of it: nothing."""
    inside(1.)
    F, act = CO.cola(None, 3.0)
    z = P.ziad((-.62, 1.65, -.35), .35)

    def anim(t, lt, u):
        moving(t)
        F.location, F.rotation_euler = (1.05, 1.15, 1.10 + .02 * abs(math.sin(7 * lt))), (0, .05, .35)
        act(t, .05, .2, .08, (.2, .1))
        w_ = .16 * math.sin(9 * lt) * (u < .75)
        zi(T, t, z, (.42 + w_, -.62, 1.42, -.2, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.05, brows=.6, lean=.06, blink=(lt - .5) % 1.1)
        cam((lerp(-.65, -.20, u), lerp(-.75, -.35, u), lerp(1.45, 1.25, u)), (lerp(-.18, -.05, u), 1.3, 1.18), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_out(S, T):
    """Take her out! Take her out! He jumps up and down beside the open car, cap in the air."""
    town(seed=9)
    C_, wh = taxi((.65, 1.9, 0), 1.1)
    F, act = CO.cola(None, 2.1)
    b = driver()
    P.key(.5, (0, 1.2, 1.))

    def anim(t, lt, u):
        C_.location.z = .02 * abs(math.sin(6 * lt))
        F.location, F.rotation_euler = (.95, 1.65, 1.15), (.1, .12, .15)
        act(t, .15, .5, .3 * abs(math.sin(4 * lt)), (.6, .1), tail=.4 * math.sin(4 * lt), brow=.6)
        j = abs(math.sin(5.2 * lt))
        bu(T, t, lt, b, -.52, .95, .2, z=.24 * j, look=(.5, .3), wide=1, brow=-1, tilt=.12 * math.sin(5.2 * lt), arms=(2.1 + .4 * j, 2.1 + .4 * j), blink=lt - 1.0)
        cam((lerp(-1.0, .1, u), lerp(-1.7, -1.5, u), lerp(.75, 1.25, u)), (lerp(-.1, .1, u), 1.3, 1.02), 21, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_sell(S, T):
    """And I will sell the car! The taxi alone in the street, green flies round it like a halo, a cat... no, a gull walks by, stops, and faints."""
    town(seed=10)
    C_, wh = taxi((.1, 1.9, 0), 1.2)
    gu = H_.gull((0, 0, 0), 1.25)
    q = np.random.default_rng(5).random((60, 4))
    FL = W.Dots(60, (.04, .09, .03), 0., "fly")
    P.key(.5, (0, 1.2, 1.))

    def anim(t, lt, u):
        k = seg(u, .55, .70)
        H_.gull_walk(gu, t, 7 if u < .42 else 0, .5 * seg(u, .42, .5))
        gu[0].location = (lerp(-1.7, -.15, seg(u, 0, .42)), .62, .06 * math.sin(PI * k))
        gu[0].rotation_euler = (0, 1.45 * k, PI / 2 + .3)
        a = 2 * PI * q[:, 0] + (3 + 3 * q[:, 1]) * lt
        FL.set(np.column_stack([.1 + (.9 + .5 * q[:, 1]) * np.cos(a), 1.9 + .7 * np.sin(a), 1.55 + .35 * q[:, 2] + .08 * np.sin(7 * t + 9 * q[:, 3])]), .011 + .006 * q[:, 3])
        cam((lerp(.7, -.55, u), lerp(-1.9, -1.55, u), lerp(1.25, .55, u)), (lerp(.1, .0, u), 1.6, lerp(.95, .72, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim
