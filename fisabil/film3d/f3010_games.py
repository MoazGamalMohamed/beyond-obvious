"""FILM 30, scene 10: a small dial for the games, and its hand runs the wrong way.

Lines: 0 Z and here is a small dial... for sport! | 1 B sport?! in a computer of bronze? | 2 Z it tells them when the Olympic games begin! | 3 B a box that knows the sky... and the match table! | 4 Z one full turn in four years | 5 B and why does this hand run backwards? | 6 Z no other one turns the wrong way | 7 B stubborn! I like it! | 8 Z Burghi... you too are running the wrong way"""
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
    import oklo as OK
    import bronze as Z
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
R1, R2 = (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6)      # hands at rest
SOURCES = [(0, 0, "Linda Hall Library"), (2, 2, "Linda Hall Library"), (4, 4, "Linda Hall Library"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_stadium)), dict(t0=w(0) - .3, f=live(s_small)), dict(t0=w(1) - .3, f=live(s_sport)), dict(t0=w(2) - .3, f=live(s_when)), dict(t0=g(2, .52), f=live(s_start)), dict(t0=w(3) - .3, f=live(s_table)),
            dict(t0=w(4) - .3, f=live(s_four)), dict(t0=w(5) - .3, f=live(s_back)), dict(t0=w(6) - .3, f=live(s_all)), dict(t0=w(7) - .3, f=live(s_stub)), dict(t0=w(8) - .3, f=live(s_wrong))]


def track(k=1., look="hon30", y0=5.):
    """A round dial that is a stadium: a sand track with stone edges, four fields in the middle (four years), stone steps with little people round it, gold evening."""
    Z.air(look, k, (0, y0, .8))
    E = K.empty("trk", (0, y0, 0))
    K.prim("cylinder", "trk", K.pbr("z_snd", (.50, .30, .12), .95, bump=.6, bscale=20), E, loc=(0, 0, -.05), radius=3.1, depth=.10, vertices=120)
    fs = (mat("z_f0", (.30, .16, .06), .8), K.pbr("z_f1", (.42, .27, .10), .8, bump=.3, bscale=12))
    for i in range(4):
        a = np.linspace(i * PI / 2 + .03, (i + 1) * PI / 2 - .03, 24)
        V_ = [(0, 0, .02)] + [(1.95 * math.cos(x), 1.95 * math.sin(x), .02) for x in a]
        K.mesh("trk", V_, [(0, j, j + 1) for j in range(1, 24)], fs[i % 2], E, smooth=False)
    for r in (1.98, 3.08):
        K.prim("torus", "trk", Z.CREAM(), E, loc=(0, 0, .02), major_radius=r, minor_radius=.035, major_segments=120)
    for r in (2.35, 2.72):
        K.prim("torus", "trk", Z.CREAM(), E, loc=(0, 0, .0), major_radius=r, minor_radius=.010, major_segments=120)
    q = np.random.default_rng(3)
    for j in range(5):
        K.prim("torus", "trk", (Z.CREAM(), K.pbr("z_och", (.56, .33, .10), .9, bump=.3, bscale=9, col2=(.46, .25, .075), cscale=1.3))[j % 2], E, loc=(0, 0, .10 + .20 * j), major_radius=3.55 + .42 * j, minor_radius=.24, major_segments=120, minor_segments=4)
    ms = ((.62, .20, .06), (.80, .68, .48), (.03, .09, .26), (.85, .50, .08), (.05, .30, .22))
    W_ = []
    for m in range(5):
        n = 74
        a = q.uniform(.02 * PI, .98 * PI, n) if False else q.uniform(-.25 * PI, 1.25 * PI, n)
        j = q.integers(0, 5, n)
        r = 3.52 + .42 * j
        D_ = W.Dots(n, ms[m], 0, "crw%d" % m)
        H = W.Dots(n, (.52, .30, .17), 0, "crh%d" % m)
        W_.append((D_, H, np.column_stack([r * np.cos(a), y0 + r * np.sin(a), .42 + .20 * j]), q.random(n)))

    def crowd(t, k=1.):
        for D_, H, X_, p in W_:
            h = np.zeros_like(X_)
            h[:, 2] = .09 * k * np.maximum(0, np.sin(6 * t + 7 * p + 1.5 * np.arctan2(X_[:, 1] - y0, X_[:, 0])))
            D_.set(X_ + h, .095)
            H.set(X_ + h + (0, 0, .14), .062)
    return E, crowd


def hand_(E=None, l=2.85, z=.16):
    """The hand of the dial: a long gold pointer with a point, turning at the middle."""
    o = K.empty("hnd", (0, 0, z), E)
    K.prim("cube", "hnd", O.GOLD(), o, loc=(l * .45, 0, 0), scale=(l * .45, .055, .022), size=2, bevel=.01)
    K.prim("cone", "hnd", O.GOLD(), o, loc=(l * .95, 0, 0), rot=(0, PI / 2, 0), radius1=.16, radius2=.005, depth=.34, vertices=40)
    K.prim("cylinder", "hnd", Z.BRZ(), o, radius=.20, depth=.12, vertices=60, bevel=.02)
    return o


def s_stadium(S, T):
    """A horn. We fly over stone steps full of small people into a round stadium; in its middle lies a gold hand like in a clock."""
    E, cr = track()
    h = hand_(E)

    def anim(t, lt, u):
        cr(t, .5 + .5 * u)
        h.rotation_euler.z = .5 + .7 * t
        k = ease(u)
        cam((lerp(-2.6, .4, k), lerp(-1.6, .6, k), lerp(4.6, 2.3, k)), (0, lerp(5.2, 5.6, k), lerp(.2, .5, k)), lerp(20, 21, u), roll=lerp(-.16, .02, k))
        return {}
    return anim


def small(k=.9, s=6.2, x=-.9):
    """The back of the box, near, with the small games dial before it as a disc of its own, 0.9 m wide."""
    Z.air("nav30", .8 * k)
    Z.lamps(1.05 * k, (0, 2.2, 1.3))
    O.parquet(-4, 6, 9)
    B_ = Z.Box(s, back=True, doors=False)
    B_.E.location = (x, 4.2, 1.6 - .72 * s)
    E = K.empty("gms", (.52, 2.35, 1.38))
    K.prim("cylinder", "gms", Z.BRZ(), E, rot=(PI / 2, 0, 0), radius=.47, depth=.06, vertices=100, bevel=.012)
    K.prim("cylinder", "gms", Z.CREAM(), E, loc=(0, -.034, 0), rot=(PI / 2, 0, 0), radius=.42, depth=.01, vertices=100)
    ln = Z.BRZ()
    for a in (0, PI / 2):
        K.prim("cube", "gms", ln, E, loc=(0, -.043, 0), rot=(0, a + PI / 4, 0), scale=(.006, .004, .415), size=2)
    for i in range(4):
        a = i * PI / 2
        R_ = K.empty("wth", (.25 * math.sin(a), -.045, .25 * math.cos(a)), E)
        for j in range(11):                                              # an olive wreath in each field
            c = -.5 * PI + .35 + (2 * PI - .7) * j / 10 + PI
            K.prim("uv_sphere", "gms", mat("z_olv", (.16, .24, .05), .5, coat=.3), R_, loc=(.075 * math.cos(c), -.004, .075 * math.sin(c)), rot=(0, -c + .6, 0), scale=(.026, .006, .011), segments=16, ring_count=10)
    H = K.empty("gmh", (0, -.075, 0), E)
    K.prim("cube", "gms", O.GOLD(), H, loc=(0, 0, .17), scale=(.012, .006, .19), size=2, bevel=.003)
    K.prim("cone", "gms", O.GOLD(), H, loc=(0, 0, .37), radius1=.034, radius2=.001, depth=.08, vertices=30)
    K.prim("cylinder", "gms", Z.BRZ(), H, rot=(PI / 2, 0, 0), radius=.045, depth=.03, vertices=40, bevel=.006)

    def f(t):
        B_.set(0, 0, 0, .3 + .01 * t)
        H.rotation_euler.y = -.55 * t                                  # the wrong way round
    f.E, f.H = E, H
    return f


def s_small(S, T):
    """And here is a small dial... for sport! Behind the big street, on the back, a small round window; Ziad throws a gold apple up and points at it."""
    f = small()
    z = Z.ziad((-.35, 1.75, 0), .35)
    o = K.prim("uv_sphere", "apl", O.GOLD(), None, radius=.05, segments=40, ring_count=26)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .25, .5))
        j = (1.1 * lt) % 1
        o.location = (-.68, 1.38, 1.22 + 1.5 * j * (1 - j))
        zi(T, t, z, (lerp(.35, .58, k), -.42, lerp(1.0, 1.42, k), -.7, .2), (-.42, -.28, 1.10 + .05 * math.sin(2 * PI * j), -.2, 1.), 1, yaw=lerp(.0, .4, seg(u, .3, .5)), brows=.7, blink=lt - 1.)
        cam((lerp(-.60, .35, ease(u)), lerp(-.75, -.45, ease(u)), lerp(1.40, 1.36, u)), (lerp(.0, .22, u), 2.0, 1.32), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_sport(S, T):
    """Sport?! In a computer of bronze? Burghi puts on a sweatband over the colander and does one knee bend; a spring falls out."""
    f = small(.95)
    b = Z.burghi()
    bd = K.prim("torus", "swb", O.GOLD(), None, major_radius=.262, minor_radius=.026, major_segments=60)
    bd.scale.z = 1.6
    sp = K.tube("spr", [(.03 * math.cos(a), .03 * math.sin(a), .012 * a / 2) for a in np.linspace(0, 6 * 2 * PI, 160)], .005, O.BRASS(), None)

    def anim(t, lt, u):
        f(t)
        q = .10 * max(0, math.sin(5 * lt))
        bu(T, t, lt, b, -.12, 1.55, .1, z=-.0, look=(.3, .3), wide=.7, brow=.6, tilt=.10 * math.sin(2.5 * lt), arms=(2.0 - 7 * q, 2.0 - 7 * q), blink=lt - .7)
        bd.location, bd.rotation_euler = (-.12, 1.55, 1.335), (0, -.10 * math.sin(2.5 * lt), 0)
        v = max(0, lt * (1 - .5 / max(u, 1e-3)))
        sp.location = (.10 + .5 * v, 1.25 - .2 * v, max(.02, .75 + 1.2 * v - 4 * v * v) + (.20 * abs(math.sin(9 * v)) * math.exp(-2 * v) if v > .6 else 0))
        sp.rotation_euler = (3 * v, 5 * v, 0)
        cam((lerp(.40, -.20, u), lerp(-.75, -.50, ease(u)), lerp(1.10, 1.25, u)), (.02, 1.5, 1.05), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_when(S, T):
    """It tells them when the Olympic games begin. In the stadium: runners stand at the line; the long gold hand sweeps towards them..."""
    E, cr = track()
    h = hand_(E, 2.0, .55)
    F_ = [Z.folk(k, (.0, 0, 0), 0, .72) for k in ("sailor", "mason", "expert1")]

    def anim(t, lt, u):
        cr(t, .4)
        h.rotation_euler.z = lerp(.9, -PI / 2 + .25, ease(u))
        for i, f in enumerate(F_):
            f.R.location, f.R.rotation_euler = (.35, 5 - 2.10 - .37 * i + .05, 0), (0, 0, -PI / 2 + .25)
            f.pose(t + i, look=(-.5, .5), lean=.22, brow=-.3, a=(.32, -.34, .62), b=(-.36, .16, .70), blink=lt - .6 - .4 * i, bob=.01)
        cam((lerp(2.6, 1.75, ease(u)), lerp(.55, .95, u), lerp(1.15, .80, u)), (.10, lerp(3.4, 2.75, ease(u)), .55), 22, roll=lerp(.06, -.03, u))
        return {}
    return anim


def s_start(S, T):
    """...and begins! They race off round the track, dust behind them; the crowd jumps up; the camera runs in front of them."""
    E, cr = track()
    F_ = [Z.folk(k, (.0, 0, 0), 0, .72) for k in ("sailor", "mason", "expert1")]
    D = W.Dots(150, (.62, .42, .20), 0, "dst")
    q = np.random.default_rng(4).random((150, 4))

    def anim(t, lt, u):
        cr(t, 1.)
        P_ = []
        for i, f in enumerate(F_):
            r = 2.16 + .37 * i
            a = -PI / 2 + (.72 + .05 * (1 - i) * u) * lt + .10 * i
            s = math.sin(12 * lt + i)
            x, y = r * math.cos(a), 5 + r * math.sin(a)
            P_.append((x, y, a))
            f.R.location, f.R.rotation_euler = (x, y, .07 * abs(s)), (0, 0, a + PI)
            f.pose(t, look=(0, .1), lean=.25, wide=.5, brow=-.4, a=(.34, -.36 * s, .75), b=(-.34, .36 * s, .75), talk=.6, blink=9)
        for i in range(1):
            j = (q[:, 0] + 1.6 * t) % 1
            n = (q[:, 1] * 3).astype(int) % 3
            A_ = np.array([P_[m][2] for m in n]) - .12 - .55 * j
            R_ = 2.16 + .37 * n + .20 * (q[:, 2] - .5)
            D.set(np.column_stack([R_ * np.cos(A_), 5 + R_ * np.sin(A_), .03 + .28 * j * q[:, 3]]), .030 * (1 - j) * (.3 + q[:, 3]))
        a = P_[1][2] + lerp(.62, .50, u)
        cam((2.55 * math.cos(a), 5 + 2.55 * math.sin(a), lerp(.62, .85, u)), (P_[1][0], P_[1][1], .55), 20, roll=.03 * math.sin(6 * t))
        return {}
    return anim


def s_table(S, T):
    """A box that knows the sky... and the match table! Burghi in a fan's scarf, waving a gear on a stick; a second one says: go!"""
    f = small(1.)
    b = Z.burghi()
    m = [Z.TERRA(), O.GOLD()]
    n = 60
    a_ = np.linspace(0, 1, n)
    sc = []
    for i in range(10):
        sc.append(K.prim("torus", "scf", m[i % 2], None, major_radius=.085, minor_radius=.032, major_segments=30))
    fl = K.empty("fan", (0, 0, 0))
    K.tube("fan", [(0, 0, -.28), (0, 0, .28)], .012, O.WOOD(1), fl)
    Z.gear(.17, 20, fl, (0, 0, .42), O.GOLD(), .035, 5)

    def anim(t, lt, u):
        f(t)
        s = math.sin(7 * lt)
        for i, o in enumerate(sc):
            c = 2 * PI * i / 10
            o.location, o.rotation_euler, o.scale = (-.10 + .10 * math.cos(c), 1.55 + .10 * math.sin(c), .985), (PI / 2, 0, c), (.55, .55, 1)
        fl.location, fl.rotation_euler = (-.52, 1.30, 1.22), (0, .35 * s, 0)
        bu(T, t, lt, b, -.10, 1.55, .08, look=(lerp(-.2, .6, seg(u, .55, .7)), .4), wide=.5, brow=.9, tilt=.12 * s, arms=(2.2, 1.6 + .3 * s), blink=lt - 1.)
        cam((lerp(-.45, .25, ease(u)), lerp(-.85, -.60, u), lerp(1.05, 1.28, u)), (.0, 1.55, 1.12), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_four(S, T):
    """One full turn in four years. From above: the stadium as a clock; the long hand goes once round; in each of the four fields something grows: a sprout, a shrub, a tree, a tree with fruit."""
    E, cr = track()
    h = hand_(E, 2.85, 1.05)
    tr = []
    lf = K.pbr("z_lf2", (.10, .20, .04), .7, bump=.6, bscale=14)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        e_ = K.empty("tre", (1.15 * math.cos(a), 5 + 1.15 * math.sin(a), .02))
        k = (.22, .45, .75, 1.)[i]
        K.tube("tre", [(0, 0, 0), (.03 * k, 0, .30 * k), (0, .02, .55 * k)], .045 * k, O.WOOD(1), e_)
        for j in range(5):
            c = 2 * PI * j / 5
            K.prim("ico_sphere", "tre", lf, e_, loc=(.17 * k * math.cos(c) * (j > 0), .17 * k * math.sin(c) * (j > 0), .66 * k + .05 * k * (j % 2)), radius=.19 * k, subdivisions=4)
        if i == 3:
            for j in range(9):
                c = 2.4 * j
                K.prim("uv_sphere", "tre", O.GOLD(), e_, loc=(.30 * math.cos(c), .30 * math.sin(c), .62 + .04 * (j % 4)), radius=.045, segments=20, ring_count=14)
        tr.append((e_, i))

    def anim(t, lt, u):
        cr(t, .3)
        k = seg(u, .08, .92)
        h.rotation_euler.z = PI / 2 - 2 * PI * -k                       # the wrong way round: seen from above against the clock
        for e_, i in tr:
            e_.scale = (max(.001, ease(seg(4 * k, (i - 1) % 4 if False else i, i + .7))),) * 3
        a = lerp(-PI / 2 - .5, -PI / 2 + .35, u)
        cam((2.9 * math.cos(a), 5 + 2.9 * math.sin(a) - .6, lerp(4.4, 3.5, u)), (0, 4.9, .15), 21, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_back(S, T):
    """And why does this hand run backwards? Close at the dial: the gold point passes; Burghi's eyes go with it, his head too, until he is upside down."""
    f = small(.9)
    b = Z.burghi()

    def anim(t, lt, u):
        f(1.9 * t)
        k = ease(seg(u, .25, .85))
        bu(T, t, lt, b, .0, 1.85, .45, look=(.8 * math.cos(1.05 * t), .7 * math.sin(1.05 * t)), wide=.7, brow=-.5, tilt=-.75 * k, arms=(1.3, 1.3), blink=lt - .8)
        cam((lerp(.75, .25, ease(u)), lerp(-.30, -.05, u), lerp(1.55, 1.36, u)), (lerp(.40, .28, u), 2.1, 1.32), 23, roll=lerp(-.04, .10, u))
        return {}
    return anim


def s_all(S, T):
    """No other one turns the wrong way. Five round dials float in the blue; four gold hands go right, the small one left; Ziad's hand follows it."""
    Z.air("nav30", .85)
    Z.lamps(1.05, (0, 2.2, 1.3))
    H = []
    for i, (x, z, r) in enumerate(((-.95, 1.72, .36), (-.30, 2.02, .30), (.55, 1.92, .38), (1.12, 1.24, .30), (.42, 1.18, .24))):
        e_ = K.empty("dls", (x, 2.7, z))
        K.prim("cylinder", "dls", Z.NAVY() if i < 4 else Z.CREAM(), e_, rot=(PI / 2, 0, 0), radius=r, depth=.05, vertices=90, bevel=.01)
        K.prim("torus", "dls", Z.BRZ(), e_, rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.024, major_segments=90)
        for j in range(12):
            a = 2 * PI * j / 12
            K.prim("uv_sphere", "dls", O.GOLD(), e_, loc=(.84 * r * math.sin(a), -.03, .84 * r * math.cos(a)), radius=.012, segments=14, ring_count=10)
        h = K.empty("dlh", (0, -.045, 0), e_)
        K.prim("cone", "dls", O.GOLD() if i < 4 else Z.TERRA(), h, loc=(0, 0, .38 * r), radius1=.028, radius2=.002, depth=.80 * r, vertices=24)
        H.append((e_, h, i, z))
    z = Z.ziad((-.45, 1.7, 0), .40)

    def anim(t, lt, u):
        for e_, h, i, z0 in H:
            h.rotation_euler.y = (1.3 + .25 * i) * t * (1 if i < 4 else -1.4)
            e_.location.z = z0 + .02 * math.sin(1.6 * t + i)
            s = 1 + (.12 * (.5 + .5 * math.sin(6 * t)) * seg(u, .35, .5) if i == 4 else 0)
            e_.scale = (s, s, s)
        a = -1.8 * t
        zi(T, t, z, (.60 + .07 * math.sin(a), -.45, 1.20 + .07 * math.cos(a), -.8, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, brows=.7, blink=lt - 1.)
        cam((lerp(-.35, .45, ease(u)), lerp(-.60, -.35, u), lerp(1.45, 1.50, u)), (.16, 2.1, 1.50), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_stub(S, T):
    """Stubborn! I like it! Burghi puts an arm round the dial like round an old friend; the hand gives him a little slap."""
    f = small(1.)
    b = Z.burghi()

    def anim(t, lt, u):
        f(t)
        f.E.location = (.42, 1.62, 1.12 + .015 * math.sin(4 * t))
        k = seg(u, .55, .62)
        f.H.rotation_euler.y = -.55 * t if u < .55 else lerp(-.55 * t, -1.45, k) - .35 * math.exp(-6 * max(0, u - .62)) * math.sin(40 * max(0, u - .62))
        bu(T, t, lt, b, -.18, 1.62, .15, look=(.8, 0), wide=.3 + .6 * (u > .62), brow=.9 - 1.2 * (u > .62), tilt=.18 - .30 * seg(u, .61, .66), arms=(1.3, 1.75), blink=lt - .6)
        cam((lerp(-.35, .20, u), lerp(-.65, -.45, u), 1.25), (.08, 1.6, 1.12), 22, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_wrong(S, T):
    """Burghi... you too are running the wrong way. In the stadium: three runners come from the left, Burghi proudly from the right with a gold wreath; they part around him."""
    E, cr = track()
    F_ = [Z.folk(k, (.0, 0, 0), 0, .72) for k in ("sailor", "mason", "expert1")]
    b = Z.burghi()

    def anim(t, lt, u):
        cr(t, .8)
        x = lerp(1.7, -.35, ease(u))
        bu(T, t, lt, b, x, 2.42, -PI / 2 + .75 * seg(u, .6, .85), look=(0, .2), wide=.2 + .8 * seg(u, .6, .75), brow=.9 - 1.5 * seg(u, .6, .75), tilt=.08 * math.sin(9 * lt), arms=(2.2, 2.2), blink=9)
        for i, f in enumerate(F_):
            s = math.sin(12 * lt + i)
            X = lerp(-2.3, 1.0, u) - .25 * i
            f.R.location, f.R.rotation_euler = (X, 2.05 + .42 * i + (.35 if i else -.25) * math.exp(-6 * (X - x) ** 2), .07 * abs(s)), (0, 0, PI / 2 - .15)
            f.pose(t, look=(.0, .1), yaw=.0, wide=.8, lean=.2, a=(.34, -.36 * s, .75), b=(-.34, .36 * s, .75), talk=.6, blink=9)
        cam((lerp(-.65, .25, u), lerp(-1.10, -.85, u), lerp(1.95, 2.15, u)), (.0, 2.6, .72), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim
