"""FILM 28, scene 10: one plane for one passenger.

Lines: 0 B Captain Burghi here! our mission is secret: to fetch... a fish! | 1 Z six men in the plane, and not one of them laughs | 2 B I laugh... only in my heart | 3 Z the professor got off running and asked: where is the fish? | 4 B and did not say: hello? | 5 Z they opened the box... and he wept. And the men wept with him | 6 B did he weep for joy... or because of the smell? | 7 Z fourteen years, Burghi | 8 B I do not weep. This is oil | 9 Z and the prime minister looked into the box and said: how ugly she is! | 10 B do not translate this sentence for her!"""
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
try:
    import f2802_fin as E2
    import f2805_mummy as E5
    import f2806_telegram as E6
    import f2809_call as E9
except ImportError:
    pass
SOURCES = [(1, 1, "SA Military History"), (3, 3, "SA Military History"), (5, 5, "SA Military History"), (9, 9, "SA Military History")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_fly)), dict(t0=w(0) - .3, f=live(s_pilot)), dict(t0=w(1) - .3, f=live(s_six)), dict(t0=w(2) - .3, f=live(s_heart)), dict(t0=e(2) + .1, f=live(s_land)), dict(t0=w(3) - .3, f=live(s_run)), dict(t0=w(4) - .3, f=live(s_hello)),
            dict(t0=w(5) - .3, f=live(s_open)), dict(t0=g(5, .55), f=live(s_weep)), dict(t0=w(6) - .3, f=live(s_smell)), dict(t0=w(7) - .3, f=live(s_fourteen)), dict(t0=w(8) - .3, f=live(s_oil)), dict(t0=w(9) - .3, f=live(s_ugly)), dict(t0=w(10) - .3, f=live(s_ears))]


def s_fly(S, T):
    """Two propellers over a sea of honey clouds; the plane comes from the side, banks and shows its belly, on which a fish is chalked."""
    P.air("sout27", 1.1, (0, 6, 0))
    A.clouds(-3.4, seed=6)
    PL = X.Plane((0, 0, 0), 0, .62)
    f = K.empty("chk", (0, .2, .60), PL.E)
    f.rotation_euler = (PI, 0, PI / 2)
    E5.sketch(f, 1.7, 0) if False else None
    K.light("AREA", (-6, -4, 9), 1500, (1, .80, .44), 3, (0, 5, 0)).visible_camera = False
    K.light("AREA", (6, 2, -3), 300, (.6, 1, .78), 3, (0, 5, 0)).visible_camera = False

    def anim(t, lt, u):
        PL.E.location = (lerp(5.2, -3.6, ease(u)), lerp(9, 5.5, u), lerp(.2, .9, u) + .08 * math.sin(2 * t))
        PL.E.rotation_euler = (.05 * math.sin(1.4 * t), .55 * math.sin(PI * u), -1.25 + .25 * u)
        PL.set(t, 1, 1.)
        cam((lerp(.5, -.5, u), -1.5, 1.1), (lerp(1.8, -2.2, ease(u)), 7, lerp(.6, 1.1, u)), 19, roll=lerp(-.10, .09, u))
        return {}
    return anim


def cabin(k=1.):
    """The inside of the plane: ribs, round windows with moving clouds behind, two benches. Looks towards the tail (+y)."""
    P.air("sout27", .9 * k, (0, 4, 0))
    A.clouds(-3.4, seed=2)
    m = K.pbr("c_cab", (.13, .19, .12), .55, .25, bump=.15, bscale=10)
    rb = K.pbr("c_rib", (.50, .40, .22), .45, .3)
    n, L_, R0 = 60, 5.6, 1.35
    WN = [(.9 + 1.05 * i, s) for i in range(5) for s in (-1, 1)]
    V_, F_ = [], []
    ys, As = np.linspace(-.6, L_, 150), np.linspace(-.25, PI + .25, 110)
    for y in ys:
        for a in As:
            V_.append((R0 * math.cos(a), y, .95 + R0 * .98 * math.sin(a)))
    nn = len(As)
    for j in range(len(ys) - 1):
        for i in range(nn - 1):
            y, a = (ys[j] + ys[j + 1]) / 2, (As[i] + As[i + 1]) / 2
            z = .95 + R0 * .98 * math.sin(a)
            if any((y - wy) ** 2 + (z - 1.42) ** 2 < .27 ** 2 and math.copysign(1, math.cos(a)) == s for wy, s in WN):
                continue
            F_.append((j * nn + i, j * nn + i + 1, (j + 1) * nn + i + 1, (j + 1) * nn + i))
    K.mesh("cab", V_, F_, m, None)
    for wy, s in WN:
        K.prim("torus", "cbw", O.BRASS(), None, loc=(s * 1.26, wy, 1.42), rot=(0, PI / 2 - .35 * s * 1, 0), major_radius=.28, minor_radius=.030, major_segments=50)
    for i in range(6):
        K.tube("rib", [(1.32 * math.cos(a), .38 + 1.05 * i, .95 + 1.30 * math.sin(a)) for a in np.linspace(-.2, PI + .2, 20)], .035, rb, None)
    K.prim("cube", "cbf", O.WOOD(0), None, loc=(0, 2.5, -.03), scale=(1.4, 3.1, .03), size=2)
    for s in (-1, 1):
        K.prim("cube", "cbf", K.pbr("c_ben", (.40, .27, .10), .85, bump=.4, bscale=40), None, loc=(s * .98, 2.6, .36), scale=(.24, 2.6, .05), size=2, bevel=.02)
        K.prim("cube", "cbf", rb, None, loc=(s * 1.1, 2.6, .16), scale=(.03, 2.6, .16), size=2)
    K.prim("uv_sphere", "cbf", m, None, loc=(0, L_, .95), scale=(1.4, .3, 1.4), segments=50, ring_count=30)
    K.light("AREA", (0, -.5, 2.0), 40 * k, (1, .78, .46), .8, (0, 2, .9)).visible_glossy = False
    for s in (-1, 1):
        K.light("AREA", (s * 2.6, 2.4, 2.2), 260 * k, (1, .82, .46) if s < 0 else (.70, 1, .80), 2.2, (0, 2.4, .8)).visible_camera = False


def tin(loc=(0, 0, 0), rot=0., s=1., word=True):
    """The tin box with ropes; returns (E, lid)."""
    tn = K.pbr("c_tin", (.42, .43, .34), .35, .8, bump=.2, bscale=8)
    B = K.empty("box", loc)
    B.rotation_euler.z, B.scale = rot, (s,) * 3
    for a, b_ in (((0, -.36, .27), (.95, .015, .27)), ((0, .36, .27), (.95, .015, .27)), ((-.95, 0, .27), (.015, .36, .27)), ((.95, 0, .27), (.015, .36, .27)), ((0, 0, .02), (.95, .36, .02))):
        K.prim("cube", "bx", tn, B, loc=a, scale=b_, size=2, bevel=.006)
    L_ = K.empty("lid", (0, .36, .55), B)
    K.prim("cube", "bx", tn, L_, loc=(0, -.36, .01), scale=(.98, .39, .015), size=2, bevel=.006)
    K.prim("cube", "bx", G.SAFF(), B, loc=(0, -.378, .27), scale=(.95, .003, .05), size=2)
    return B, L_


def s_pilot(S, T):
    """Captain Burghi here! Goggles, a scarf that stands straight out, a wheel in his claws; round him clouds rush by; at the last word he looks left and right and whispers it."""
    P.air("sout27", 1., (0, 6, 1))
    A.clouds(-2.6, seed=9)
    b = CO.burghi(snorkel=False)
    H = bpy.data.objects["b_head"]
    lm = K.pbr("c_ptr2", (.5, .8, .6), .02, coat=1., alpha=.30)
    for s in (-1, 1):
        K.prim("torus", "gog", O.BRASS(), H, loc=(s * .155, -.27, .30), rot=(PI / 2 - .6, 0, 0), major_radius=.105, minor_radius=.024, major_segments=50)
        K.prim("cylinder", "gog", lm, H, loc=(s * .155, -.27, .30), rot=(PI / 2 - .6, 0, 0), radius=.10, depth=.012, vertices=40)
    f = P.ribbon(50, .10, G.SAFF())[1]
    yk = K.empty("yok", (0, 0, 0))
    K.tube("yk", [(-.24, 0, .12), (-.27, 0, .0), (-.20, 0, -.10), (0, 0, -.12), (.20, 0, -.10), (.27, 0, .0), (.24, 0, .12)], .026, G.INK(), yk)
    K.tube("yk", [(0, 0, -.12), (0, .10, -.55)], .03, O.BRASS(), yk)
    K.prim("cube", "pnl", O.WOOD(1), None, loc=(0, 1.15, .42), scale=(1.2, .16, .20), size=2, bevel=.05)
    nd = []
    for i in range(5):
        x = -.84 + .42 * i
        K.prim("cylinder", "pnl", O.IVOR(), None, loc=(x, .985, .46), rot=(PI / 2, 0, 0), radius=.115, depth=.02, vertices=50)
        K.prim("torus", "pnl", O.BRASS(), None, loc=(x, .975, .46), rot=(PI / 2, 0, 0), major_radius=.118, minor_radius=.014, major_segments=50)
        e = K.empty("ndl", (x, .968, .46))
        K.prim("cube", "pnl", P.RUST(), e, loc=(0, 0, .042), scale=(.007, .003, .050), size=2)
        nd.append(e)
    K.light("AREA", (-2.2, -1.2, 3.0), 110, (1, .80, .46), 1.2, (0, 2, 1))
    K.light("AREA", (2.2, -1., 1.6), 40, (.6, 1, .78), 1.2, (0, 2, 1))

    def anim(t, lt, u):
        r = .09 * math.sin(1.5 * lt)
        w = ease(seg(u, .70, .78))
        bu(T, t, lt, b, 0, 1.95, 0, z=.18, look=(.8 * math.sin(9 * (u - .7)) if .66 < u < .84 else 0, -.1 * w), wide=.2, brow=lerp(.7, -.4, w), tilt=r, arms=(1.35, 1.35), blink=lt - 1.0)
        yk.location, yk.rotation_euler = (0, 1.38, .98), (0, 2.2 * r, 0)
        s = np.linspace(0, 1, 50)
        f(np.column_stack([.12 + 1.5 * s, 1.95 + .25 * np.sin(6 * s - 14 * t) * s, 1.03 + .10 * s + .16 * np.sin(8 * s - 13 * t) * s]))
        for i, e in enumerate(nd):
            e.rotation_euler.y = 1.6 * math.sin(1.1 * t + 1.7 * i) + .06 * math.sin(40 * t)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.05, -.35, ease(u)), lerp(1.45, 1.30, u)), (lerp(.12, .05, u), 2.0, 1.12), 21, roll=-r * 1.6 + lerp(-.03, .03, u))
        return {}
    return anim


def s_six(S, T):
    """Six men in the plane, and not one of them laughs. Three on each bench, stiff, hands on knees; the plane hops in a hole of air: all six fly up together and sit down again with the same face."""
    cabin()
    F = []
    for i, (k, s, y) in enumerate((("clerk1", -1, 1.5), ("mason", -1, 2.55), ("clerk1", -1, 3.6), ("clerk1", 1, 1.65), ("clerk1", 1, 3.7))):
        F.append((CO.folk(k, (s * .86, y, -.06), s * -.62 if s < 0 else -.62, .86), s, y))
    pr = E6.prof((.86, 2.68, -.06), -.62)
    pr.R.scale = (.86,) * 3
    F.append((pr, 1, 2.68))
    b = CO.burghi()

    def anim(t, lt, u):
        h = seg(u, .50, .66)
        z = .42 * math.sin(PI * h)
        for i, (f, s, y) in enumerate(F):
            f.R.location.z = -.06 + z * (1 - .08 * i)
            f.R.rotation_euler.z = -s * .62
            f.pose(t, look=(.0, .0), brow=-.7, tilt=.02 * math.sin(2 * t + i), a=(.20, -.34, .56 + .3 * z), b=(-.20, -.34, .56 + .3 * z), blink=(lt - .5 - .37 * i) % 2.1)
        bu(T, t, lt, b, .0, 4.35, 0, z=.05 + 1.2 * z, look=(.5 * math.sin(3 * lt), .1), wide=.2, brow=.6, arms=(.8 + z, .8 + z), blink=lt - 1.2)
        cam((lerp(-.25, .18, u), lerp(-.95, -.25, u), lerp(1.55, 1.35, u) + .3 * z), (0, 2.6, .92 + .3 * z), 17, roll=.05 * math.sin(2.2 * lt))
        return {}
    return anim


def s_heart(S, T):
    """I laugh... only in my heart. Burghi between two airmen; behind the glass of his gauge a tiny Burghi rolls on the floor laughing."""
    cabin(.9)
    F1, F2 = CO.folk("clerk1", (-.78, 2.3, 0), .35, .95), CO.folk("mason", (.80, 2.35, 0), -.35, .95)
    b = CO.burghi()
    B = bpy.data.objects.get("b_body") or b
    hr = K.empty("hrt", (0, 0, 0))
    n = 70
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    hx, hz = 16 * np.sin(a) ** 3 / 17, (13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)) / 17
    V_, Fc = [], []
    for j, (r, y) in enumerate(((.0, -.42), (.5, -.36), (.82, -.22), (1., 0), (.82, .22), (.0, .3))):
        V_ += [(r * x, y, r * z) for x, z in zip(hx, hz)]
    for j in range(5):
        Fc += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    K.mesh("hr", V_, Fc, K.pbr("c_hrt", (.62, .13, .02), .15, coat=1., emit=(1, .20, .02), es=.6, sss=.3), hr)
    fc = K.empty("hfc", (0, -.38, .05), hr)
    for s in (-1, 1):
        K.tube("hr", [(s * .42 - .13, 0, .10), (s * .42, -.03, .24), (s * .42 + .13, 0, .10)], .045, G.INK(), fc)
    K.mesh("hr", [(0, -.05, -.12)] + [(.32 * math.cos(PI + PI * i / 16), -.05, -.12 + .34 * math.sin(PI + PI * i / 16)) for i in range(17)], [(0, i + 1, i + 2) for i in range(16)], G.INK(), fc)

    def anim(t, lt, u):
        for i, F in enumerate((F1, F2)):
            F.pose(t, look=((.7, -.7)[i] * (u > .3), 0), brow=-.7, a=(.20, -.34, .56), b=(-.20, -.34, .56), blink=lt - .6 - .4 * i)
        j = abs(math.sin(9 * lt))
        bu(T, t, lt, b, 0, 1.75, 0, z=.05, look=(0, 0), brow=-.6, arms=(.8, .8), blink=lt - 1.1)
        k = ease(seg(u, .40, .55))
        hr.location = (0, 1.42 - .30 * k, .62 + .06 * j * k)
        hr.scale = (max(.001, (.085 + .055 * k) * (1 + .10 * j) * (k > 0)),) * 3
        hr.rotation_euler = (0, .28 * math.sin(9 * lt) * k, 0)
        cam((lerp(-.35, .12, u), lerp(-.75, .05, ease(u)), lerp(1.30, 1.0, u)), (0, 1.8, lerp(1.05, .84, ease(u))), 22, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_land(S, T):
    """Wheels on a short strip between palms and sea: they touch, hop, the brakes scream, brown dust, the end of the strip comes; the nose stops over the water; a crab looks up."""
    P.air("sout27", 1.1, (0, 6, 1))
    sea = P.Sea(-.9, y=(-8, 170), col=K.pbr("c_trq", (.010, .17, .125), .07, coat=1., sss=.1))
    K.prim("cube", "stp", K.pbr("c_bch", (.78, .60, .32), .9, bump=.5, bscale=40), None, loc=(0, 23.5, -.6), scale=(8, 20, .58), size=2, bevel=.3)
    K.prim("cube", "stp", mat("c_str", (.40, .285, .15), .85, bump=.6, bscale=26, col2=(.31, .21, .10), cscale=2), None, loc=(0, 23.5, -.02), scale=(2.6, 19.6, .02), size=2)
    from f611_curtains import palm
    for i in range(12):
        palm(((-1) ** i * (4.6 + .5 * (i % 3)), 5.5 + 2.1 * i, 0), 1.7, i + 1)
    PL = X.Plane((0, 0, 0), 0, .80)
    import aqua as AQ
    cr = AQ.crab(None, s=.9)
    cr = cr[0] if isinstance(cr, tuple) else cr
    cr.location = (1.05, 3.75, .06)
    q = np.random.default_rng(3).random((700, 4))
    DU = W.Dots(700, (.66, .50, .28), .05, "dst")
    K.light("AREA", (-5, -3, 8), 900, (1, .82, .48), 2.5, (0, 6, 0)).visible_camera = False

    def anim(t, lt, u):
        sea.set(t, .4)
        d = 1 - (1 - min(1, u / .82)) ** 2.2
        y = lerp(30, 6.0, d)
        z = 2.4 * max(0, 1 - u / .16) ** 1.3 + .55 * abs(math.sin(PI * seg(u, .16, .34))) + .22 * abs(math.sin(PI * seg(u, .34, .46)))
        nd = .10 * seg(u, .50, .80) - .10 * ease(seg(u, .84, .95))
        PL.E.location, PL.E.rotation_euler = (.2 * math.sin(3 * u), y, z), (nd - .05 * (u < .2), .05 * math.sin(9 * t) * (u < .8), .05 * math.sin(6 * u))
        PL.set(t, max(.0, 1 - u), 1.)
        g_ = (q[:, 0] + .8 * t) % 1
        s = seg(u, .16, .22) * (1 - seg(u, .84, .98))
        DU.set(np.column_stack([1.4 * np.sign(q[:, 1] - .5) + 1.6 * (q[:, 2] - .5) * g_, y + 1.0 + 6 * g_, .1 + 1.6 * q[:, 3] * g_]), .05 * s * (1 - g_))
        cr.location.z = .06 + .05 * abs(math.sin(9 * t)) * (u > .8)
        cam((lerp(-1.9, .55, ease(u)), lerp(1.2, .6, u), lerp(1.0, .75, u)), (lerp(.0, .2, u), lerp(11, 5.5, ease(u)), lerp(1.7, 1.15, u)), 20, roll=lerp(-.06, .05, u) + .015 * math.sin(40 * t) * s)
        return {}
    return anim


def beach(k=1., plane=True, ship=False):
    P.air("sout27", 1.05 * k, (0, 4, 1))
    sea = P.Sea(-.25, y=(7.5, 170), col=K.pbr("c_trq", (.010, .17, .125), .07, coat=1., sss=.1))
    n = 90
    X_, Y_ = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-4, 9.5, n))
    K.mesh("bch", np.stack([X_, Y_, .05 * np.sin(1.3 * X_) * np.cos(1.1 * Y_) - .16 * np.clip(Y_ - 5.5, 0, 9)], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("c_bch", (.78, .60, .32), .9, bump=.5, bscale=40), None)
    from f611_curtains import palm
    for i, (x, y) in enumerate(((-3.7, 5.2), (4.3, 5.6), (-6.4, 6.0), (7.2, 5.0))):
        palm((x, y, 0), 1.7 + .1 * i, i + 2)
    if plane:
        X.Plane((3.4, 8.2, .0), -.75, .62).set(0, 0, .8)
    P.key(.65 * k, (0, 2.4, 1.), warm=(1, .84, .50))
    return sea


def s_run(S, T):
    """The professor got off running and asked: where is the fish? Hair on end, jacket open, he races along the beach, a line of sandals and airmen behind him; Ziad only just jumps out of the way."""
    sea = beach()
    pr = E6.prof((0, 0, 0), 0)
    F = [CO.folk("clerk1", (0, 0, 0)), CO.folk("mason", (0, 0, 0))]
    z = P.ziad((1.0, 3.4, 0), -.6)
    q = np.random.default_rng(4).random((160, 3))
    DU = W.Dots(160, (.78, .60, .32), .05, "dst")

    def anim(t, lt, u):
        sea.set(t, .3)
        k = min(1, u / .72)
        for i, f in enumerate([pr] + F):
            d = max(0, k - .10 * i)
            x, y = lerp(-4.2, .05 - .95 * i, ease(d)), lerp(5.0, 2.2 + .45 * i, ease(d))
            v = 1 - seg(u, .66, .74)
            f.R.location = (x, y, .16 * abs(math.sin(8 * lt + i)) * v)
            f.R.rotation_euler.z = lerp(1.05, .1 if i == 0 else .5, seg(u, .62, .74))
            s_ = math.sin(8 * lt + i) * v
            f.pose(t, look=(.6 * math.sin(5 * lt), 0) if i == 0 else (.4, 0), wide=.8 * (i == 0), brow=.7, lean=.22 * v, tilt=.10 * s_, a=(.42, -.25 - .2 * s_, .85 + .2 * s_) if i or u < .72 else (.52, -.30, 1.22), b=(-.42, -.25 + .2 * s_, .85 - .2 * s_) if i or u < .72 else (-.52, -.30, 1.22), blink=lt - 1.3 - i)
        a = (q[:, 0] + 2 * t) % 1
        DU.set(np.column_stack([pr.R.location.x - .9 * a, pr.R.location.y + .3 * (q[:, 1] - .5), .05 + .5 * q[:, 2] * a]), .022 * (1 - a) * (u < .72))
        zi(T, t, z, (.40, -.28, 1.25, -.5, .5), (-.40, -.28, 1.25, -.5, .5), 1, yaw=-.3, brows=.8, blink=lt - .9)
        cam((lerp(-1.5, .30, ease(u)), lerp(-.7, -.45, u), lerp(1.1, 1.35, u)), (lerp(-1.4, .25, ease(u)), 3.0, 1.05), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hello(S, T):
    """And he did not say: hello? Burghi with a wreath of flowers held out into empty air; the wreath slowly sinks; a parrot-green crab takes it."""
    sea = beach(plane=False)
    b = CO.burghi()
    e = K.empty("wrt", (0, 0, 0))
    for i in range(26):
        a = 2 * PI * i / 26
        K.prim("ico_sphere", "wr", (G.SAFF(), O.EMER(), P.RUST(), O.EMER())[i % 4], e, loc=(.23 * math.cos(a), .02 * (-1) ** i, .23 * math.sin(a)), scale=(.052, .040, .052), subdivisions=2)

    def anim(t, lt, u):
        sea.set(t, .3)
        k = ease(seg(u, .35, .8))
        bu(T, t, lt, b, -.10, 1.8, .15, look=(lerp(.9, 0, k), lerp(0, -.1, k)), brow=lerp(.5, -.9, k), wide=.2 * (1 - k), tilt=.08 * k, arms=(lerp(1.5, .9, k), lerp(1.5, 1.0, k)), blink=lt - 1.0)
        e.location, e.rotation_euler = (.12, 1.18, lerp(.92, .62, k)), (.15, .1 * math.sin(2 * t), 0)
        cam((lerp(.60, -.25, u), lerp(-1.05, -.65, u), lerp(1.05, 1.25, u)), (.02, 1.8, .98), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_open(S, T):
    """They opened the box... The camera lies in the box: light falls in as the lid goes up; round the edge faces look down, palms, sky; in the middle the professor."""
    P.air("sout27", 1.3, (0, 0, 6))
    K.light("AREA", (1.5, -1, 5), 160, (1, .84, .5), 2., (0, 0, 1)).visible_camera = False
    tn = K.pbr("c_tin", (.42, .43, .34), .35, .8, bump=.2, bscale=8)
    for a, b_ in (((0, -.62, .55), (1.15, .02, .5)), ((0, .62, .55), (1.15, .02, .5)), ((-1.15, 0, .55), (.02, .62, .5)), ((1.15, 0, .55), (.02, .62, .5))):
        K.prim("cube", "bx", tn, None, loc=a, scale=b_, size=2, bevel=.006)
    L_ = K.empty("lid", (0, .64, 1.06))
    K.prim("cube", "bx", tn, L_, loc=(0, -.64, .01), scale=(1.18, .66, .015), size=2, bevel=.006)
    FF = []
    pr = E6.prof((0, 0, 0), 0)
    for i, (f, a) in enumerate(((pr, 0), (CO.folk("clerk1"), .95), (CO.folk("mason"), -.95), (CO.folk("clerk1"), 2.2), (CO.folk("clerk1"), -2.2))):
        r = 1.18
        f.R.location = (r * 1.15 * math.sin(a), r * math.cos(a), .75)
        f.R.rotation_euler = (0, 0, -a)
        FF.append(f)
    CB = CO.cola(None, 1.0)[0] if False else None
    q = random.Random(3)
    for i in range(60):
        K.prim("cube", "slt", K.pbr("c_slt", (.86, .82, .66), .4, sss=.3), None, loc=(q.uniform(-1, 1), q.uniform(-.55, .55), q.uniform(0, .08)), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), scale=(.03,) * 3, size=2)

    def anim(t, lt, u):
        L_.rotation_euler.x = -2.0 * ease(seg(u, .08, .50))
        for i, f in enumerate(FF):
            k = ease(seg(u, .18 + .06 * i, .45 + .06 * i))
            f.pose(t, look=(0, -.9), wide=.8 * k, brow=.7, lean=lerp(.2, .62, k), nod=.35 * k, blink=lt - 1.2 - .2 * i)
        cam((lerp(.12, -.08, u), lerp(-.42, -.30, u), .16), (0, lerp(.35, .50, u), 1.9), 17, roll=lerp(-.12, .08, u))
        return {}
    return anim


def tears(n=60, seed=3):
    q = np.random.default_rng(seed).random((n, 3))
    D_ = W.Dots(n, (.55, .85, .66), .15, "ter%d" % seed)

    def f(t, eyes, k=1., r=.012):
        o, s = np.zeros((n, 3)), np.zeros(n)
        for i in range(n):
            e = eyes[i % len(eyes)]
            g_ = (q[i, 0] + 1.1 * t) % 1
            o[i] = (e[0] + .02 * (q[i, 1] - .5) + .03 * g_ * (1 if i % 2 else -1), e[1] - .02 - .03 * g_, e[2] - .75 * g_ * g_ - .05 * g_)
            s[i] = r * (.7 + .6 * q[i, 2]) * k
        D_.set(o, s)
    return f


def s_weep(S, T):
    """And he wept. And the men wept with him. A row of six, each with a handkerchief, each at a different pitch; the last one wrings his out."""
    sea = beach(plane=False)
    B, L_ = tin((0, 1.55, 0), 0)
    L_.rotation_euler.x = -2.8
    F_, act = CO.cola(None, 1.5)
    F_.location, F_.rotation_euler = (0, 1.64, .46), (-.5, 0, 0)
    pr = E6.prof((0, 2.45, .05), 0)
    F = [(pr, 0)] + [(CO.folk(k, (x, 2.55 + .10 * abs(x), 0), -.28 * x / 1.0), x) for k, x in (("clerk1", -.82), ("mason", .84), ("clerk1", -1.62), ("clerk1", 1.64))]
    hk = []
    for i in range(5):
        e = K.empty("hkf", (0, 0, 0))
        n = 14
        X_, Z_ = np.meshgrid(np.linspace(-.13, .13, n), np.linspace(-.26, 0, n))
        K.mesh("hk", np.stack([X_ * (1 + .5 * Z_), .03 * np.sin(26 * X_), Z_], -1).reshape(-1, 3), [(j * n + a, j * n + a + 1, (j + 1) * n + a + 1, (j + 1) * n + a) for j in range(n - 1) for a in range(n - 1)], (O.IVOR(), G.SAFF())[i % 2], e).modifiers.new("t", "SOLIDIFY").thickness = .006
        hk.append(e)
    tr = tears(130)

    def anim(t, lt, u):
        sea.set(t, .3)
        act(.4, .03, .1, .1, (.2, .9 if (u < .55 or u > .7) else -.3), lt - 1.5)
        E = []
        for i, ((f, x), h) in enumerate(zip(F, hk)):
            s_ = abs(math.sin(4.5 * lt + 1.3 * i))
            f.pose(t, look=(0, -.4), brow=.95, nod=.14 + .06 * s_, tilt=.10 * math.sin(2.2 * lt + i), bob=.03 * s_, talk=.7 * s_, a=(.17, -.42, 1.12 + .03 * s_), b=(-.30, -.32, .72), blink=(lt - .3 * i) % .8)
            bpy.context.view_layer.update()
            M4 = f.B.matrix_world
            h.location = M4 @ Vector((.17, -.47, 1.16 + .03 * s_))
            h.rotation_euler = (.1, .2 * math.sin(5 * lt + i), 0)
            H4 = f.H.matrix_world
            E += [H4 @ Vector((-.09, -.26, .02)), H4 @ Vector((.09, -.26, .02))]
        tr(t, E, seg(u, .05, .2))
        cam((lerp(-1.25, .45, ease(u)), lerp(-1.3, -1.15, u), lerp(1.55, 1.35, u)), (lerp(-.15, .08, u), 2.3, 1.02), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_smell(S, T):
    """Did he weep for joy... or because of the smell? Burghi with a clothes peg on his beak, voice through the nose; a cloud with small green curls passes; a palm leaf droops."""
    sea = beach(plane=False)
    b = CO.burghi()
    H = bpy.data.objects["b_head"]
    e = K.empty("peg", (0, -.44, -.02), H)
    for s in (-1, 1):
        K.prim("cube", "pg", O.WOOD(1), e, loc=(s * .030, 0, .0), rot=(0, s * .18, 0), scale=(.018, .022, .13), size=2, bevel=.008)
    K.prim("torus", "pg", O.BRASS(), e, rot=(PI / 2, 0, 0), major_radius=.032, minor_radius=.007, major_segments=30)
    q = np.random.default_rng(9).random((26, 4))
    CL_ = [K.tube("crl", [(.10 * (1 - f / 16) * math.cos(f * .55), 0, .10 * (1 - f / 16) * math.sin(f * .55)) for f in range(14)] + [], .014, K.pbr("c_crl", (.24, .42, .06), .5, alpha=.75, emit=(.16, .30, .03), es=.3), K.empty("ce", (0, 0, 0)), [1, .9, .5]) for _ in range(14)]
    B, L_ = tin((1.15, 2.7, 0), -.3)
    L_.rotation_euler.x = -1.9

    def anim(t, lt, u):
        sea.set(t, .3)
        for i, o in enumerate(CL_):
            k = (q[i, 0] + .35 * t) % 1
            o.parent.location = (lerp(1.2, -1.5, k) + .1 * math.sin(4 * t + i), 2.3 - .9 * q[i, 1], .8 + .7 * q[i, 2] + .25 * math.sin(PI * k))
            o.parent.rotation_euler = (0, 2.5 * t * (-1) ** i, .3)
            o.parent.scale = (max(.01, math.sin(PI * k)),) * 3
        bu(T, t, lt, b, -.25, 1.65, .15 * math.sin(1.7 * lt), look=(lerp(.8, .0, seg(u, .4, .55)), .1), brow=-.4, tilt=.10 * math.sin(2 * lt), arms=(1.0, lerp(.8, 2.0, seg(u, .45, .6))), blink=lt - 1.2)
        cam((lerp(-.65, .15, u), lerp(-.95, -.55, u), lerp(1.35, 1.22, u)), (lerp(-.05, -.12, u), 1.8, 1.08), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_fourteen(S, T):
    """Fourteen years, Burghi. Ziad sits on the edge of the box with a small smile; behind them the professor strokes the blue head; the sun is a coin on the sea."""
    P.air("dusk27", 1.05, (0, 5, 1))
    sea = P.Sea(-.25, y=(5.0, 170))
    K.prim("cube", "snd", K.pbr("c_bch", (.78, .60, .32), .9, bump=.5, bscale=40), None, loc=(0, .5, -.3), scale=(14, 4.8, .3), size=2)
    P.sun((2.6, 60, 5.0), 3.0, 1.2)
    B, L_ = tin((.75, 2.5, 0), -.1)
    L_.rotation_euler.x = -2.8
    F_, act = CO.cola(None, 1.5)
    F_.location, F_.rotation_euler = (.76, 2.58, .48), (-.4, 0, -.1)
    pr = E6.prof((.70, 3.35, .15), 0)
    z = P.ziad((-.75, 1.9, 0), .3)
    K.light("AREA", (-2.0, -1.4, 2.8), 90, (1, .74, .38), 1.2, (0, 2.2, 1))
    K.light("AREA", (2.4, -.6, 1.8), 30, (.6, 1, .78), 1.2, (0, 2.2, 1))

    def anim(t, lt, u):
        sea.set(t, .2)
        act(.4, .03, .1, .0, (.2, .7), lt - 1.2)
        pr.pose(t, look=(-.4, -.7), brow=.8, nod=.2, a=(.25, -.3, .7), b=(-.25 + .10 * math.sin(2 * lt), -.58, .80), blink=lt - .7)
        zi(T, t, z, (.14, -.32, 1.02, -.2, .4), (-.14, -.32, .98, -.2, .4), 1, yaw=lerp(.45, .1, ease(seg(u, .3, .6))), pitch=.05, brows=.5, blink=lt - 1.0)
        cam((lerp(-1.3, -.35, ease(u)), lerp(-1.0, -.75, u), lerp(1.15, 1.4, u)), (lerp(.05, -.05, u), 2.4, 1.10), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_oil(S, T):
    """I do not weep. This is oil. Very close: two golden drops run down his cheeks, one falls: plink; his lower lip trembles; he wipes with the bow tie."""
    sea = beach(plane=False)
    b = CO.burghi()
    H = bpy.data.objects["b_head"]
    m = K.pbr("c_oil", (.75, .42, .02), .03, coat=1., alpha=.9)
    DR = [K.prim("uv_sphere", "oil", m, None, radius=.026, segments=26, ring_count=18) for _ in range(4)]

    def anim(t, lt, u):
        sea.set(t, .3)
        bu(T, t, lt, b, 0, 1.75, .06, look=(0, .5), brow=-1, wide=.3, tilt=.03 * math.sin(20 * lt) * (u > .3), arms=(1.0, lerp(.8, 1.7, seg(u, .7, .85))), blink=lt - .6)
        bpy.context.view_layer.update()
        for i, o in enumerate(DR):
            s = 1 if i % 2 else -1
            k = (lt * .55 + .27 * i) % 1
            a, f = min(1, k / .55), max(0, (k - .55) / .45)
            p = H.matrix_world @ Vector((s * lerp(.17, .21, a), lerp(-.43, -.40, a), lerp(-.04, -.24, a)))
            o.location = (p.x, p.y - .03 * f, p.z - 1.1 * f * f)
            o.scale = (.8, .8, 1 + .5 * (1 - a) + .6 * f)
        cam((lerp(-.38, .12, u), lerp(-.30, .28, ease(u)), 1.26), (.0, 1.7, lerp(1.17, 1.22, u)), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_ugly(S, T):
    """And the prime minister looked into the box and said: how ugly she is! A tall dark hat bends over the box in a drawing room; the fish looks up at him with one eye; the hat falls into the box."""
    E9.den()
    for o in list(bpy.data.objects):
        if o.name.startswith("dsk") or o.name.startswith("glm"):
            o.hide_render = True
    B, L_ = tin((0, 1.55, .28), 0)
    K.prim("cube", "tbb", O.WOOD(1), None, loc=(0, 1.55, .13), scale=(1.15, .42, .13), size=2, bevel=.03)
    L_.rotation_euler.x = -2.8
    L_.parent = B
    F_, act = CO.cola(None, 1.5)
    F_.location, F_.rotation_euler = (0, 1.64, .76), (-.45, 0, 0)
    M_ = CO.folk("mason", (-.35, 2.45, .22), 0)
    ht = K.empty("hat", (0, 0, 0))
    K.prim("cylinder", "tph", G.INK(), ht, loc=(0, 0, .20), radius=.21, depth=.36, vertices=70, bevel=.02)
    K.prim("cylinder", "tph", G.INK(), ht, loc=(0, 0, .02), radius=.34, depth=.03, vertices=70, bevel=.01)
    K.prim("cylinder", "tph", G.SAFF(), ht, loc=(0, 0, .07), radius=.215, depth=.06, vertices=70)
    pr = E6.prof((.95, 2.35, .1), -.3)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .45))
        M_.pose(t, look=(.1, -.8), wide=.5 * k, brow=lerp(.1, -.8, seg(u, .5, .6)), lean=.42 * k, nod=.22 * k, a=(.26, -.32, .70), b=(-.30, -.34, .72), blink=lt - 1.2)
        act(.4, .05, .2, .5 * seg(u, .66, .72), (.4, 1), lt - 1.6, brow=-.2 if False else 0)
        bpy.context.view_layer.update()
        f = seg(u, .52, .66)
        p = M_.H.matrix_world @ Vector((0, .02, .33))
        q = M_.H.matrix_world.to_euler()
        e1 = Vector((-.55, 1.45, 1.02))
        ht.location = p.lerp(e1, f) + Vector((0, 0, .25 * math.sin(PI * f)))
        ht.rotation_euler = (lerp(q.x, .25, f) + 0, lerp(q.y, .35, f), 0)
        pr.pose(t, look=(-.7, -.1), wide=.6 * seg(u, .55, .65), brow=-.9, yaw=-.2, a=(.20, -.30, 1.05), b=(-.20, -.30, 1.05), blink=lt - .8)
        cam((lerp(.95, -.20, ease(u)), lerp(-1.1, -.80, u), lerp(1.35, 1.65, u)), (lerp(.10, .05, u), 1.9, 1.08), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ears(S, T):
    """Do not translate this sentence for her! Burghi has thrown himself on the box and holds his claws where her ears would be; the fish already looks very offended."""
    sea = beach(plane=False)
    B, L_ = tin((0, 1.75, 0), 0)
    L_.rotation_euler.x = -2.8
    F_, act = CO.cola(None, 1.8)
    b = CO.burghi()

    def anim(t, lt, u):
        sea.set(t, .3)
        F_.location, F_.rotation_euler = (.10, 1.70, .66), (-.25, .10, 0)
        act(.4, .04, .2, .15, (-.6, .4), lt - 1.1, brow=.8)
        bu(T, t, lt, b, -.35, 2.15, .25, z=.42 + .03 * math.sin(20 * lt) * (u < .5), look=(0, 0), wide=.5, brow=-.7, tilt=-.10, arms=(.9, .9), blink=lt - 1.4)
        cam((lerp(-1.0, .15, ease(u)), lerp(-1.0, -.55, u), lerp(1.25, 1.35, u)), (lerp(-.18, -.10, u), 1.9, lerp(.98, 1.02, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim
