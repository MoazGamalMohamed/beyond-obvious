"""FILM 29, scene 2: a French factory, 1972; brass scales say three raisins too few, and then two hundred kilos.

Lines: 0 Z we are in France, 1972 | 1 B a very clean factory; what did they steal? | 2 Z here they weigh uranium; in it there is a rare kind that gives the energy | 3 B like raisins in a cake! | 4 Z yes; in every hundred thousand grains we find 720 raisins; always | 5 B and in this cake? | 6 Z 717! | 7 B three raisins?! you woke me for three raisins?! | 8 Z and when they added up all that had arrived, 200 kilos were missing! | 9 B 200 kilos of raisins?! this is a big thief!"""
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
    import oklo as U
    import f2807_album as E7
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
SOURCES = [(0, 0, "Scientific American"), (2, 2, "IAEA"), (4, 4, "Scientific American"), (6, 6, "Scientific American"), (8, 8, "George Cowan, 1976")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_hall)), dict(t0=w(1) - .3, f=live(s_clean)), dict(t0=w(2) - .3, f=live(s_weigh)), dict(t0=g(2, .55), f=live(s_rare)), dict(t0=w(3) - .3, f=live(s_like)), dict(t0=w(4) - .3, f=live(s_always)),
            dict(t0=w(5) - .3, f=live(s_this)), dict(t0=w(6) - .3, f=live(s_717)), dict(t0=w(7) - .3, f=live(s_three)), dict(t0=w(8) - .3, f=live(s_add)), dict(t0=w(9) - .3, f=live(s_big))]


def factory(k=1., y=4.6, desk=True, tgt=(0, 1.8, 1.2)):
    """A clean hall of 1972: sage green columns of brass drums joined by pipes, a honey floor, tall windows."""
    P.air("mud27", .55 * k, tgt)
    K.prim("cube", "flr", K.pbr("o_ter", (.44, .31, .14), .22, coat=.8, bump=.05, bscale=60, col2=(.34, .24, .11), cscale=40), None, loc=(0, 3, -.1), scale=(18, 9, .1), size=2)
    wl = K.pbr("o_wal", (.62, .55, .34), .8)
    K.prim("cube", "wal", wl, None, loc=(0, y + 2.2, 2.6), scale=(18, .1, 4.8), size=2)
    K.prim("cube", "wal", mat("o_wag", (.05, .20, .13), .4, coat=.6), None, loc=(0, y + 2.08, .55), scale=(18, .05, .60), size=2)
    for i in range(5):
        x = -5.6 + 2.8 * i
        K.prim("cube", "win", K.pbr("o_wni", (1, .80, .48), .5, emit=(1, .78, .42), es=.9), None, loc=(x, y + 2.05, 2.75), scale=(.70, .03, 1.15), size=2)
        for a in (-.72, 0, .72):
            K.prim("cube", "win", O.WOOD(0), None, loc=(x + a, y + 2.0, 2.75), scale=(.035, .05, 1.2), size=2)
        for b_ in (-1.15, 0, 1.15):
            K.prim("cube", "win", O.WOOD(0), None, loc=(x, y + 2.0, 2.75 + b_), scale=(.74, .05, .035), size=2)
    dr = mat("o_drm", (.13, .33, .20), .25, coat=.9)
    for i in range(7):
        x = -4.5 + 1.5 * i
        for r in range(2):
            V.lathe("drm", [(0, 0), (.36, 0), (.42, .06), (.42, .50), (.38, .56), (.38, .64), (.42, .70), (.42, 1.25), (.36, 1.34), (.12, 1.40), (.10, 1.56), (0, 1.58)], dr, None, n=60).location = (x + .7 * r, y + 1.0 * r - .3, 0)
            for z in (.03, .60, 1.28):
                K.prim("torus", "drm", O.BRASS(), None, loc=(x + .7 * r, y + 1.0 * r - .3, z), major_radius=.41 if z != 1.28 else .39, minor_radius=.016, major_segments=60)
        K.tube("drm", [(x, y - .3, 1.55), (x, y - .3, 1.85), (x + .2, y - .3, 2.0), (x + 1.3, y - .3, 2.0), (x + 1.5, y - .3, 1.85), (x + 1.5, y - .3, 1.55)], .045, O.BRASS(), None)
    if desk:
        K.prim("cube", "dsk", O.WOOD(1), None, loc=(0, 1.9, .76), scale=(1.35, .42, .035), size=2, bevel=.012)
        for x in (-1.2, 1.2):
            K.prim("cube", "dsk", O.WOOD(0), None, loc=(x, 1.9, .37), scale=(.05, .36, .37), size=2)
    K.light("AREA", (-2.2, -1.2, 3.4), 190 * k, (1, .82, .52), 1.2, tgt).visible_glossy = False
    K.light("AREA", (2.6, -.8, 1.8), 60 * k, (.56, 1, .78), 1., tgt).visible_glossy = False


def clerk(loc=(0, 0, 0), rot=0., s=1.):
    """The man with the scales: a honey coloured coat, spectacles of brass."""
    F = CO.folk("clerk1", loc, rot, s)
    for q in (-1, 1):
        K.prim("torus", "spc", O.BRASS(), F.H, loc=(q * .10, -.235, .135), rot=(PI / 2, 0, 0), major_radius=.082, minor_radius=.008, major_segments=50)
    return F


def s_hall(S, T):
    """A factory hums. We are in France; the year is 1972. The camera sails in between green drums with brass hoops, low sun; a clerk with a pencil walks along and stops."""
    factory(1., desk=False)
    F = clerk((1.0, 3.2, 0), -.4)
    z = P.ziad((-.72, 1.9, 0), .25)

    def anim(t, lt, u):
        x = lerp(1.9, .55, seg(u, 0, .6))
        F.R.location = (x, 3.1, .03 * abs(math.sin(7 * lt)) * (u < .6))
        F.pose(t, look=(-.5, .0), wide=.1 + .9 * (u > .62), yaw=.4, bob=0, b=U.hd(-1, .9), blink=lt - 1.4)
        zi(T, t, z, (.44, -.22, 1.16, -.6, .3), (-.30, -.14, .92, -.1, .6), 1, yaw=.12 * math.sin(1.4 * lt), brows=.3, blink=lt - 1.6)
        cam((lerp(-1.9, -.10, ease(u)), lerp(-3.0, -.75, ease(u)), lerp(2.3, 1.45, u)), (lerp(.5, -.10, u), 3.0, 1.30), 22, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_clean(S, T):
    """A very clean factory. What did they steal? Inspector Burghi drags his claw over a drum, looks at it through the magnifier: no dust; his eye behind the glass is enormous."""
    factory(1., desk=False)
    b = U.burghi()
    m = U.glass_(None, 1.0)
    e = K.empty("bge", (0, 0, 0), m)
    K.prim("uv_sphere", "bge", O.IVOR(), e, scale=(.135, .05, .135), segments=60, ring_count=36)
    K.prim("uv_sphere", "bge", G.INK(), e, loc=(0, -.045, 0), scale=(.058, .02, .058), segments=40, ring_count=24)

    def anim(t, lt, u):
        k = ease(seg(u, .30, .50))
        bu(T, t, lt, b, .0, 1.70, lerp(-.5, .05, k), look=(lerp(-.8, .0, k), .0), brow=.7, wide=.2, tilt=-.05, arms=(lerp(1.7, 1.0, k), lerp(1.0, 2.0, k)), blink=lt - .7)
        m.location, m.rotation_euler = (lerp(.42, .13, k), 1.13, lerp(1.05, 1.44, k)), (0, lerp(-.5, -.35, k), 0)
        e.scale = (max(.001, k),) * 3
        e.location.x = .012 * math.sin(3 * lt)
        cam((lerp(-.75, .15, ease(u)), lerp(-.65, -.45, u), lerp(1.15, 1.35, u)), (lerp(-.10, .05, u), 1.6, 1.25), 22, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_weigh(S, T):
    """Here they weigh uranium. The brass balance in window light: on one pan a small cake of ore, brown and gold, on the other weights; Ziad behind with his chin on his arms."""
    factory(.9)
    z = P.ziad((-.10, 2.50, 0), 0)
    B = U.Balance((0, 1.85, .795), .86)
    c = U.Cake(.17, .10, 16, (0, 0, -.60), B.A, 4)
    for i, r in enumerate((.075, .055, .04)):
        V.lathe("wgt", [(0, 0), (r, 0), (r, 1.4 * r), (.4 * r, 1.6 * r), (.3 * r, 1.9 * r), (.5 * r, 2.3 * r), (0, 2.5 * r)], O.BRASS(), B.B, n=40).location = (-.08 + .085 * i, -.03 * (i % 2), -.60)

    def anim(t, lt, u):
        B.set(.16 * math.exp(-2.2 * lt) * math.cos(5 * lt))
        c.glow(.0)
        zi(T, t, z, None, None, 0, yaw=.10, pitch=.10, brows=.3, blink=lt - 1.1)
        cam((lerp(-.85, -.20, u), lerp(-.30, .20, ease(u)), lerp(1.60, 1.45, u)), (lerp(-.12, -.15, u), 1.9, 1.33), 23, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_rare(S, T):
    """In it there is a rare kind that gives the energy. Into the crumb: grey-gold grains like boulders, and between them, few and far, amber ones that glow; one opens its eyes."""
    P.air("nite27", .8, (0, 3, 1.2))
    q = random.Random(4)
    ms = [K.pbr("o_gr%d" % i, c, .7, bump=1., bscale=8, coat=.2) for i, c in enumerate(((.34, .25, .12), (.24, .22, .13), (.42, .31, .15)))]
    P_ = []
    for i in range(5000):
        p = (q.uniform(-4, 4), q.uniform(1.6, 7.5), q.uniform(-1.2, 3.8))
        r = q.uniform(.22, .36)
        if all(sum((a - b_) ** 2 for a, b_ in zip(p, s)) > (r + t_) ** 2 * .84 for s, t_ in P_):
            P_.append((p, r))
        if len(P_) > 330:
            break
    R_, L_ = [], []
    for i, (p, r) in enumerate(P_):
        if i % 23 == 5:
            m = K.pbr("o_ra%d" % i, (.42, .12, .015), .35, coat=.8, bump=1.6, bscale=9, emit=U.AMB, es=1.)
            K.prim("ico_sphere", "grn", m, None, loc=p, scale=(r, .9 * r, .85 * r), subdivisions=4)
            R_.append((m, q.uniform(0, 6)))
            if len(L_) < 9:
                L_.append(K.light("POINT", (p[0], p[1] - r - .1, p[2]), 8, U.AMB, .2))
        else:
            K.prim("ico_sphere", "grn", ms[i % 3], None, loc=p, scale=(r, r, r), subdivisions=4)
    H, hm = U.raisin(None, 1.9, (.10, 1.35, 1.25))
    U.lamplight(.45, (0, 2.5, 1.2))

    def anim(t, lt, u):
        for m, p in R_:
            U.ES(m, .8 + .4 * math.sin(3 * t + p))
        U.ES(hm, .55)
        H.rotation_euler = (.1 * math.sin(2 * t), .12 * math.sin(1.7 * t), .3 * math.sin(1.2 * t))
        cam((lerp(-1.2, .05, ease(u)), lerp(-1.9, -.35, ease(u)), lerp(1.9, 1.30, u)), (lerp(-.3, .10, u), 1.8, 1.25), 24, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_like(S, T):
    """Like raisins in a cake! Burghi has a slice on his claw, face full of light: at last something he understands."""
    factory(1., desk=False)
    b = U.burghi()
    c = U.Cake(.24, .13, 22, (0, 0, 0), None, 6, cut=5.0)

    def anim(t, lt, u):
        c.glow(.5)
        c.E.location, c.E.rotation_euler = (.42, 1.04, 1.05 + .02 * math.sin(4 * lt)), (0, 0, .6 * math.sin(1.3 * lt) + PI / 2 + PI)
        bu(T, t, lt, b, -.05, 1.55, .12, look=(.7, -.05), wide=.5, brow=.9, tilt=.09 * math.sin(6 * lt), arms=(1.1, 1.65), blink=lt - .8)
        cam((lerp(-.55, .30, u), lerp(-.80, -.55, u), 1.28), (.10, 1.5, 1.14), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_always(S, T):
    """In every hundred thousand grains, 720 raisins. Always. Cakes from all corners of the Earth on a long belt, all alike, and each time the brass counter falls on the same number."""
    factory(1., desk=False)
    K.prim("cube", "blt", O.WOOD(0), None, loc=(0, 2.0, .70), scale=(5, .34, .05), size=2)
    K.prim("cube", "blt", G.INK(), None, loc=(0, 2.0, .755), scale=(5, .30, .01), size=2)
    for x in np.arange(-4.6, 4.7, .5):
        K.prim("cylinder", "blt", O.BRASS(), None, loc=(x, 1.66, .70), rot=(PI / 2, 0, 0), radius=.045, depth=.03, vertices=30)
    CK = [U.Cake(.27, .15, 22, (0, 2.0, .77), None, i) for i in range(5)]
    sg = U.sign("s29_720.png", .80, .36, None, (0, 2.32, 1.72), O.BRASS())
    for x in (-.36, .36):
        K.tube("blt", [(x, 2.36, .7), (x, 2.36, 1.60)], .02, O.BRASS(), None)
    z = P.ziad((-1.05, 1.30, 0), .45)

    def anim(t, lt, u):
        for i, c in enumerate(CK):
            x = 2.6 - ((i * 1.05 + .75 * lt) % 5.25)
            c.E.location.x = x
            c.glow(1.6 * math.exp(-(x / .28) ** 2))
        d = min(abs(c.E.location.x) for c in CK)
        sg.location.z = 1.72 + .035 * math.exp(-(d / .08) ** 2)
        zi(T, t, z, (.50, -.20, 1.24, -.7, .3), (-.30, -.14, .92, -.1, .6), 1, yaw=.12, brows=.3, blink=lt - 1.3)
        cam((lerp(1.3, .10, ease(u)), lerp(-1.35, -.95, u), lerp(1.75, 1.45, u)), (lerp(.0, -.10, u), 2.0, 1.22), 20, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_this(S, T):
    """And in this cake? Burghi's face at the height of the belt; a new, darker cake comes from the side and stops before his nose."""
    factory(1., desk=False)
    K.prim("cube", "blt", G.INK(), None, loc=(0, 1.25, .70), scale=(5, .30, .05), size=2)
    b = U.burghi()
    c = U.Cake(.27, .15, 12, (0, 1.2, .75), None, 9)

    def anim(t, lt, u):
        c.E.location.x = lerp(1.5, .06, ease(seg(u, .0, .55)))
        bu(T, t, lt, b, -.10, 2.0, .0, z=-.12, look=(lerp(.9, .15, seg(u, 0, .55)), -.35), brow=-.2, wide=.3, tilt=.08, arms=(1.0, 1.0), blink=lt - .9)
        cam((lerp(-.45, .15, u), lerp(-.65, -.35, u), lerp(1.05, 1.15, u)), (-.02, 1.7, 1.05), 23, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_717(S, T):
    """717! The counter falls, rattles past the old number and stops lower; the clerk's pencil breaks."""
    factory(.75, desk=False)
    F = clerk((-.62, 1.85, 0), .4)
    fr = K.empty("cnt", (.40, 1.8, 1.42))
    K.prim("cube", "cnt", O.BRASS(), fr, loc=(0, .10, 0), scale=(.60, .05, .32), size=2, bevel=.02)
    A_ = U.sign("s29_720.png", .98, .44, fr, (0, 0, 0), G.INK())
    B_ = U.sign("s29_717.png", .98, .44, fr, (0, 0, 0), G.INK())
    K.light("POINT", (.4, .9, 1.9), 14, (1, .62, .25), .3)

    def anim(t, lt, u):
        k = seg(u, .22, .40)
        A_.rotation_euler.x, A_.location.z = 1.5 * k, .0
        A_.scale = (1, 1, max(.001, 1 - k))
        B_.scale = (1, 1, max(.001, seg(u, .32, .48)))
        fr.rotation_euler.y = .05 * math.exp(-5 * max(0, u - .48) * 3) * math.sin(50 * u) * (u > .48)
        F.pose(t, look=(.9, .1), wide=.2 + .8 * (u > .48), yaw=-.5, tilt=.08, talk=.5 * (u > .5), b=U.hd(-1, 1.2), blink=lt - .5)
        cam((lerp(-.25, .15, u), lerp(-.55, -.15, ease(u)), 1.38), (lerp(.0, .10, u), 1.8, 1.38), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_three(S, T):
    """Three raisins?! You woke me for three raisins?! Three raisins with small eyes on his open claw; he looks from them to us; one of them waves... no, it only trembles."""
    factory(.9, desk=False)
    b = U.burghi()
    RR = [U.raisin(None, .52, (0, 0, 0), i) for i in range(3)]
    t_ = K.empty("try", (.10, .92, 1.02))
    V.lathe("try", [(0, 0), (.30, 0), (.33, .03), (.32, .03), (.29, .012), (0, .012)], O.BRASS(), t_, n=70)

    def anim(t, lt, u):
        for i, (r, m) in enumerate(RR):
            h = abs(math.sin(7 * lt + 1.1 * i)) * (.4 + .6 * (u > .5))
            r.location = (.10 - .19 + .19 * i, .90, 1.10 + .04 * h)
            r.rotation_euler = (0, .15 * math.sin(9 * lt + i), .2 * math.sin(3 * lt + i))
            U.ES(m, .35)
        bu(T, t, lt, b, .0, 1.62, .0, look=(.1, lerp(-.7, .1, ease(seg(u, .35, .55)))), brow=lerp(.0, -.9, seg(u, .4, .6)), wide=.3 + .7 * (u > .5), tilt=-.06, arms=(1.55, 1.55), blink=lt - .7)
        cam((lerp(.45, -.15, u), lerp(-.60, -.40, u), lerp(1.55, 1.35, u)), (.04, 1.4, lerp(1.12, 1.20, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_add(S, T):
    """And when they added up all that had arrived, 200 kilos were missing! Sacks walk into a store by themselves and stack; at the end a great hole in the stack, in the shape of a very big man with a bag."""
    factory(.8, desk=False)
    bg = K.pbr("o_sck", (.46, .33, .15), .95, bump=.6, bscale=40, col2=(.36, .25, .11), cscale=5)
    q = random.Random(2)
    SK = []
    for j in range(8):
        for i in range(12):
            x, z = -2.75 + .50 * i + .25 * (j % 2), .14 + .27 * j
            dx = x - .75
            hole = (abs(dx) < .40 and z < 1.45) or (dx ** 2 + (z - 1.65) ** 2 < .30 ** 2) or ((dx - .55) ** 2 + (z - 1.15) ** 2 < .42 ** 2)
            o = K.prim("ico_sphere", "sck", bg, None, scale=(.27, .20, .15), subdivisions=4)
            SK.append((o, x, z, hole, q.uniform(0, .25)))
    K.light("AREA", (.8, 3.9, 1.2), 60, (1, .56, .18), .9, (.8, 0, 1.0))
    z = P.ziad((-1.05, 1.45, 0), .35)

    def anim(t, lt, u):
        for i, (o, x, zz, hole, d) in enumerate(SK):
            a = .55 * i / len(SK)
            f = ease(seg(u, a, a + .10))
            y = 2.6
            o.location = (x, y, zz + 2.4 * (1 - f))
            s = f > 0
            if hole:
                k = seg(u, .66, .74)
                y = 2.6 + 3 * k
                o.location.y = y
                s = s and k < 1
            o.scale = (.27, .20, .15) if s else (.0001,) * 3
            o.rotation_euler.z = .3 * (d - .12)
        zi(T, t, z, (.46, -.28, lerp(1.0, 1.36, ease(seg(u, .5, .7))), -.7, .3), (-.30, -.14, .92, -.1, .6), 1, yaw=lerp(-.3, .25, seg(u, .5, .7)), brows=.5, blink=lt - 1.4)
        cam((lerp(.9, .05, ease(u)), lerp(-1.75, -1.25, u), lerp(1.65, 1.40, u)), (lerp(.2, .05, u), 2.2, 1.22), 19, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_big(S, T):
    """200 kilos of raisins?! This is a big thief! Burghi stands in the hole, stretches his arms: the edges are far, far away."""
    factory(.8, desk=False)
    bg = K.pbr("o_sck", (.46, .33, .15), .95, bump=.6, bscale=40, col2=(.36, .25, .11), cscale=5)
    for j in range(9):
        for i in range(14):
            x, z = -3.3 + .50 * i + .25 * (j % 2), .14 + .27 * j
            if (abs(x) < .72 and z < 1.55) or (x ** 2 + (z - 1.78) ** 2 < .42 ** 2) or ((x - .95) ** 2 + (z - 1.15) ** 2 < .55 ** 2):
                continue
            K.prim("ico_sphere", "sck", bg, None, loc=(x, 2.5, z), scale=(.27, .20, .15), subdivisions=4)
    K.light("AREA", (0, 4.2, 1.2), 90, (1, .56, .18), 1.2, (0, 0, 1.0))
    b = U.burghi()

    def anim(t, lt, u):
        k = abs(math.sin(5 * lt))
        bu(T, t, lt, b, .05, 2.05, .3 * math.sin(2.4 * lt), look=(.6 * math.sin(2.4 * lt), .5), wide=1., brow=-.5, tilt=.06 * math.sin(5 * lt), arms=(1.9 + .3 * k, 1.9 + .3 * k), blink=lt - .8)
        cam((lerp(-.55, .25, u), lerp(-1.35, -.65, ease(u)), lerp(.85, 1.25, u)), (.05, 2.2, lerp(1.10, 1.20, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim
