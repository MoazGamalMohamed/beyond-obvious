"""FILM 26, scene 10: the mountain is not the neighbour: it fell in minutes. Three days later a grey ship stands on flat water right on top of the culprit, and sees nothing."""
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
SOURCES = [(1, 1, "Quanta Magazine"), (3, 3, "University of Oxford"), (5, 5, "University of Oxford")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_stamp)), dict(t0=w(1) - .3, f=live(s_minutes)), dict(t0=g(1, .48), f=live(s_nine)), dict(t0=w(2) - .3, f=live(s_who)), dict(t0=w(3) - .3, f=live(s_ship)), dict(t0=w(4) - .3, f=live(s_bridge)),
            dict(t0=w(5) - .3, f=live(s_flat)), dict(t0=e(5) + .1, f=live(s_gull)), dict(t0=w(6) - .3, f=live(s_under)), dict(t0=w(7) - .3, f=live(s_front)), dict(t0=w(8) - .3, f=live(s_worst))]


def pin(par, loc):
    K.prim("uv_sphere", "pn", G.RUST(), par, loc=loc, radius=.030, segments=20, ring_count=12)


def s_stamp(S, T):
    """A rubber stamp comes down. On the wanted board hangs the picture of a mountain, crossed threads around it; Burghi has hung a medal on himself: we have him, the mountain is our neighbour!"""
    f = G.flat((.105, .125, .042), 2, 2.6, 24, 1.05, 3, pipe=6, lamps=((-1.5, .9, 2.8), (1.5, .9, 2.8)))
    K.prim("cube", "bd", mat("n_crk", (.52, .30, .13), .95, bump=1.6, bscale=40), None, loc=(.55, 2.35, 1.35), scale=(1.15, .03, .80), size=2, bevel=.01)
    for p, c in (((.55, 2.33, 2.17), (1.2, .04, .04)), ((.55, 2.33, .53), (1.2, .04, .04)), ((-.63, 2.33, 1.35), (.04, .04, .86)), ((1.73, 2.33, 1.35), (.04, .04, .86))):
        K.prim("cube", "bd", O.WOOD(1), None, loc=p, scale=c, size=2, bevel=.01)
    import f2608_fjord as f8
    P_ = K.empty("pc", (.55, 2.28, 1.42))
    f8.picture(P_, .9, .60)
    pts = [(-.35, 1.95), (1.45, 2.0), (-.40, .80), (1.5, .78)]
    for i, (x, z) in enumerate(pts):
        e = K.empty("cd", (x, 2.30, z))
        e.rotation_euler.y = .12 * (-1) ** i
        K.prim("cube", "cd", G.PAPR(), e, scale=(.20, .004, .14), size=2, bevel=.002)
        s_ = G.sign(e, ("quake", "volcano", "ice", "quake")[i])
        s_.location, s_.scale = (0, -.010, 0), (.8,) * 3
        pin(None, (x, 2.28, z + .11))
        K.tube("th", [(x, 2.27, z + .11), (.55, 2.235, 1.74)], .006, mat("n_th1", (.80, .16, .012), .5, coat=.3), None)
    pin(None, (.55, 2.23, 1.74))
    ST = O.Stamp(1.5) if False else None
    RG = K.tube("rg", [(.52 * math.cos(a) * (1 + .01 * math.sin(9 * a)), 0, .36 * math.sin(a)) for a in np.linspace(0, 2 * PI, 90)], .016, G.RUST(), K.empty("rge", (.55, 2.24, 1.42)))
    b = G.burghi()
    B = bpy.data.objects["b_body"]
    K.prim("cylinder", "md", O.GOLD(), B, loc=(-.13, -.285, .14), rot=(PI / 2, 0, 0), radius=.062, depth=.016, vertices=40, bevel=.004)
    K.prim("cube", "md", G.RUST(), B, loc=(-.13, -.27, .25), scale=(.026, .006, .06), size=2)

    def anim(t, lt, u):
        f(t, .4)
        q = seg(lt, .75, .95)
        RG.parent.scale = (lerp(3.2, 1, q ** 2),) * 3
        RG.parent.location.y = lerp(1.4, 2.215, q ** 2)
        RG.hide_render = lt < .72
        P_.rotation_euler.y = .06 * math.sin(30 * lt) * math.exp(-5 * max(0, lt - .95)) * (lt > .95)
        h = abs(math.sin(5 * lt)) * (lt > 1.6)
        bu(T, t, lt, b, -.78, 1.05, .45, z=.05 + .10 * h, look=(lerp(.7, .1, seg(u, .4, .5)), .2), wide=.3, brow=1, tilt=.08 * math.sin(5 * lt), arms=(1.5, 2.6), blink=lt - 2.0)
        s = .03 * math.exp(-7 * max(0, lt - .95)) * (lt > .95)
        cam((lerp(.75, -.35, u) + s * math.sin(50 * t), lerp(-.35, -.95, u), lerp(1.45, 1.30, u) + s * math.sin(43 * t)), (lerp(.45, -.02, u), 1.9, lerp(1.38, 1.22, u)), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_minutes(S, T):
    """No. The mountain fell in minutes. The brass watch: its hand goes three times round, on the table the row of mountain books falls over, and it is over."""
    import f2508_fall as f8_
    A.air("night26", 1.05, (0, .8, 1.))
    G.paper_((.105, .125, .042), 2.6, 24, 5.4, 3, 2)
    O.parquet(-3, 2.8, 9)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, 1.0, .40), scale=(2.6, .7, .05), size=2, bevel=.015)
    f = G.books((-.35, 1.05, .45), .85)
    E, H = f8_.watch(1.0)
    E.location = (-1.25, .55, .98)
    O.lamp((-.2, .7, 2.7), 1.1, 80)
    O.key(1.1, (0, .8, 1.))

    def anim(t, lt, u):
        k = seg(u, .22, .72)
        f(1., k ** 1.3, 0)
        E.rotation_euler = (0, .04 * math.sin(3 * t), -.12)
        H.rotation_euler.y = 2 * PI * 3 * min(1, u / .76)
        s = .02 * math.exp(-8 * max(0, u - .72)) * (u > .6)
        cam((lerp(-1.6, .15, u) + s * math.sin(50 * t), lerp(-1.3, -1.6, u), lerp(1.45, 1.20, u) + s * math.sin(44 * t)), (lerp(-.85, -.15, u), .8, lerp(1.0, .92, u)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_nine(S, T):
    """And the humming stayed for nine days. Nine candles in a row on a window sill burn down one after the other; the glass of water beside them still trembles."""
    A.air("night26", .75, (0, .6, .9))
    G.paper_((.105, .125, .042), 2.2, 24, 5.4, 3, 0)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .8, .60), scale=(4, .5, .05), size=2, bevel=.015)
    G.win((-1.4, 1.75), 2.2, .62)
    CD = []
    for i in range(9):
        x = -1.25 + .235 * i
        e = K.empty("can", (x, .75, .66))
        K.prim("cylinder", "cn", (G.IVOR(), G.SAFF())[i % 2], e, loc=(0, 0, .25), radius=.045, depth=.50, vertices=30, bevel=.006)
        K.prim("cylinder", "cn", O.BRASS(), None, loc=(x, .75, .655), radius=.075, depth=.016, vertices=40, bevel=.004)
        fl = K.prim("uv_sphere", "fl", O.AMB(5.), None, scale=(.018, .018, .042), segments=20, ring_count=14)
        l = K.light("POINT", (x, .70, 1.2), 5, (1, .60, .22), .03)
        CD.append((e, fl, l, x, i))
    GE, L_ = G.glass((1.10, .55, .65), 1.7)
    SM = W.Dots(180, (.62, .56, .42), .10, "n_smk")
    q = np.random.default_rng(2).random((180, 4))

    def anim(t, lt, u):
        P, R_ = [], []
        for e, fl, l, x, i in CD:
            f = max(0, min(1, 9.4 * u - i))
            h = lerp(1, .10, f)
            e.scale.z = h
            on = f < 1
            z = .66 + .5 * h
            fl.hide_render = not on
            fl.location, fl.rotation_euler = (x, .75, z + .055), (0, .15 * math.sin(11 * t + i), 0)
            l.location.z, l.data.energy = z + .10, (5 + 1.2 * math.sin(13 * t + 2 * i)) * on
            w_ = max(0, 9.4 * u - i - 1)
            k = q[i * 20:(i + 1) * 20]
            g_ = np.clip(w_ * .8 - .35 * k[:, 0], 0, 1)
            P.append(np.column_stack([x + .05 * np.sin(7 * g_ + 6 * k[:, 1]), np.full(20, .75), z + .02 + .6 * g_]))
            R_.append((.006 + .02 * g_) * np.sin(PI * g_) + 1e-5)
        SM.set(np.concatenate(P), np.concatenate(R_))
        L_.set(t, 0, .035 * (.7 + .3 * math.sin(3 * t)))
        cam((lerp(-1.1, .95, u), lerp(-.95, -.65, u), lerp(1.20, 1.10, u)), (lerp(-.65, .60, u), .75, lerp(1.0, .92, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_who(S, T):
    """Then who went on knocking?! He tears the medal off, holds a magnifying glass at us: one eye as large as the picture."""
    f = G.flat((.30, .115, .030), 2, 2.6, 24, 1., 5, pipe=6, lamps=((-1.5, .9, 2.8),))
    b = G.burghi()
    E = K.empty("mgl", (0, 0, 0))
    K.prim("torus", "mg", O.BRASS(), E, rot=(PI / 2, 0, 0), major_radius=.21, minor_radius=.018, major_segments=80)
    K.tube("mg", [(0, 0, -.22), (0, 0, -.52)], .026, O.WOOD(1), E)
    X.thin(K.prim("cylinder", "mg", K.pbr("n_gg", (.95, 1, .95), .02, coat=1., alpha=.12), E, rot=(PI / 2, 0, 0), radius=.20, depth=.01, vertices=70))
    e = bpy.data.objects["b_eye.1"]

    def anim(t, lt, u):
        f(t, .5)
        k = ease(seg(u, .28, .50))
        bu(T, t, lt, b, 0, .75, .05, z=.05, look=(.35 * math.sin(4 * lt), 0), wide=.5, brow=-.7, tilt=.06 * math.sin(3 * lt), arms=(1.3, lerp(1.2, 2.5, k)), blink=lt - .5)
        e.scale = tuple(v * (1 + .85 * k) for v in (e.scale if e.scale.x < 1.6 else (1, 1, 1)))
        bpy.context.view_layer.update()
        p = e.matrix_world.translation
        E.location, E.rotation_euler = Vector((lerp(.75, p.x, k), lerp(.35, p.y - .20, k), lerp(.8, p.z, k))), (0, -.45, 0)
        cam((lerp(-.55, .12, u), lerp(-1.15, -.65, u), lerp(1.15, 1.30, u)), (lerp(0, .06, u), .7, 1.24), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def gull(loc, s=1.):
    """A plump cream gull; returns (E, wing setter)."""
    E = K.empty("gul", loc)
    E.scale = (s,) * 3
    m, d = mat("n_gu", (.80, .74, .56), .8, bump=.5, bscale=30, sss=.1), mat("n_gu2", (.22, .22, .15), .8, bump=.5, bscale=30)
    K.prim("ico_sphere", "gu", m, E, loc=(0, .02, .17), scale=(.10, .17, .11), subdivisions=5)
    K.prim("ico_sphere", "gu", m, E, loc=(0, -.13, .30), scale=(.070, .078, .068), subdivisions=5)
    K.tube("gu", [(0, -.08, .20), (0, -.12, .28)], .060, m, E)
    K.prim("cone", "gu", K.pbr("n_gub", (.86, .42, .03), .4, coat=.4), E, loc=(0, -.235, .285), rot=(PI / 2 + .15, 0, 0), radius1=.024, radius2=.004, depth=.09, vertices=16)
    ey = G.Z5.eyes(E, .024, .040, -.185, .325)
    W_ = []
    for x in (-1, 1):
        w = K.empty("guw", (x * .085, .0, .22), E)
        K.prim("ico_sphere", "gu", d, w, loc=(x * .16, .06, 0), scale=(.19, .075, .016), subdivisions=4)
        K.tube("gu", [(x * .035, .02, .08), (x * .035, .0, .0), (x * .035, -.05, .0)], .008, K.pbr("n_gub", (.86, .42, .03), .4, coat=.4), E)
        W_.append((w, x))

    def f(k, look=(0, 0), blink=9.):
        for w, x in W_:
            w.rotation_euler = (0, x * k, 0) if k is not None else (0, x * .35, x * 1.32)
        G.Z5.look(ey, look[0], look[1], .024, blink, .2)
    return E, f


def s_ship(S, T):
    """After three days a Danish ship sailed into this strait. Grey green, one mast, small between the walls, on water like a mirror; morning."""
    F = G.Fjord(0, .3, "fjord26", 1.05, tgt=(0, 5, 1.2))
    E = G.ship("navy", (0, 0, 0), .62)
    WK = W.Dots(700, (.80, .88, .62), .30, "n_wak")
    Q_ = np.random.default_rng(3).random((700, 4))
    BG = [gull((0, 0, 0), .8) for _ in range(3)]

    def anim(t, lt, u):
        F.water(t, 0, None, .006)
        y = lerp(1.5, 5.4, u)
        E.location, E.rotation_euler = (.10, y, .06), (0, .008 * math.sin(1.7 * t), PI / 2)
        d = Q_[:, 0] * 3.4
        s = np.sign(Q_[:, 1] - .5)
        WK.set(np.column_stack([.10 + s * (.12 + .28 * d) + .08 * (Q_[:, 2] - .5), y - .8 - d, np.full(700, .02)]), .014 * np.exp(-d * .5) * (.3 + Q_[:, 3]))
        for i, (e, f) in enumerate(BG):
            a = .8 * t + 2.1 * i
            e.location, e.rotation_euler = (.1 + .9 * math.cos(a), y - .2 + .9 * math.sin(a), 1.35 + .2 * i), (0, .3, a + PI)
            f(.5 * math.sin(9 * t + i))
        cam((lerp(1.15, -.55, u), lerp(-2.1, .4, u), lerp(2.2, .85, u)), (lerp(-.1, .1, u), y + .9, lerp(.65, .85, u)), 19, roll=lerp(-.09, .05, u))
        return {}
    return anim


def sailor(i, loc, rot=0.):
    """A scholar of the crowd in a knitted cap and jumper."""
    F = G.folk(i, loc, rot, 1.0)
    K.prim("uv_sphere", "cp", (G.OLIV(), G.RUST(), O.EMER())[i % 3], F.H, loc=(0, .02, .36), scale=(.235, .225, .19), segments=50, ring_count=30)
    K.prim("torus", "cp", (G.OLIV(), G.RUST(), O.EMER())[i % 3], F.H, loc=(0, .01, .345), scale=(1, .95, 1.5), major_radius=.225, minor_radius=.026, major_segments=60)
    return F


def s_bridge(S, T):
    """And what did the sailors see? On deck: three of them in woollen caps with long glasses to the left, to the right, behind themselves; Burghi sticks his head between them."""
    F = G.Fjord(0, .3, "fjord26", 1.05, tgt=(0, 2, 1.2))
    m = mat("n_na", (.16, .20, .155), .5, coat=.3)
    K.prim("cube", "dk", O.WOOD(1), None, loc=(0, .2, .30), scale=(2.6, 1.1, .05), size=2, bevel=.01)
    for z in (.62, .92, 1.18):
        K.tube("rl", [(-2.6, 1.15, z), (2.6, 1.15, z)], .020, m, None)
    for x in np.linspace(-2.4, 2.4, 9):
        K.tube("rl", [(x, 1.15, .30), (x, 1.15, 1.18)], .022, m, None)
    FS = [sailor(i, (x, .55, .35), r) for i, (x, r) in enumerate(((-.95, .5), (.05, -.1), (1.05, -.6)))]
    GL = []
    for i in range(3):
        e = K.empty("gls%d" % i, (0, -.30, .262), FS[i].H)
        for s_ in (-1, 1):
            K.prim("cone", "gl", G.INK(), e, loc=(s_ * .072, -.05, 0), rot=(PI / 2, 0, 0), radius1=.062, radius2=.045, depth=.18, vertices=30)
        GL.append(e)
    b = G.burghi()

    def anim(t, lt, u):
        F.water(t, 0, None, .006)
        for i, f_ in enumerate(FS):
            a = .8 * math.sin(1.6 * lt + 2.1 * i)
            f_.pose(t, (0, 0), 0, 0, a, .05, .05 * math.sin(2 * t + i), 0, 0, 9, (.20, -.40, 1.02), (-.20, -.40, 1.02))
        k = ease(seg(u, .30, .5))
        bu(T, t, lt, b, .55, lerp(.95, .45, k), -.05, z=lerp(-.45, .40, k), look=(.6 * math.sin(3 * lt), .1), wide=.6, brow=.3, tilt=.06, arms=(1.2, 2.2), blink=lt - 1.2)
        cam((lerp(-1.1, .55, u), lerp(-2.0, -1.65, u), lerp(1.55, 1.35, u)), (lerp(-.1, .25, u), .6, 1.22), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_flat(S, T):
    """They saw a calm sea and nothing else. From high above: the walls, the ship as small as a toy, the water without one wrinkle, a mirror for the sky."""
    F = G.Fjord(0, .3, "fjord26", 1.1, tgt=(0, 5, 0))
    E = G.ship("navy", (.0, 5.2, .05), .42, PI / 2)

    def anim(t, lt, u):
        F.water(t, 0, None, .003)
        E.location.y = 5.2 + .06 * lt
        cam((lerp(-.6, .5, u), lerp(1.6, 3.2, u), lerp(2.3, 5.4, ease(u))), (.05, lerp(6.2, 5.6, u), .0), 19, roll=lerp(-.10, .14, u))
        return {}
    return anim


def s_gull(S, T):
    """A gull sits on the water; one single bubble comes up beside it: blup. It looks at the bubble. It looks at us."""
    F = G.Fjord(0, .3, "fjord26", 1.05, tgt=(0, 1.2, .3))
    E, f = gull((-.10, 1.1, -.05), 1.25)
    BU = X.thin(K.prim("uv_sphere", "bb", K.pbr("n_bub", (.75, 1, .85), .03, coat=1., alpha=.25), None, radius=.07, segments=50, ring_count=30)) or bpy.data.objects.get("bb")
    BU = [o for o in bpy.data.objects if o.name.startswith("bb") and o.type == "MESH"][0]

    def anim(t, lt, u):
        c = (.38, 1.05)
        p = max(0, u - .52) * 3.5
        F.water(t, 0, lambda x, y: .03 * np.sin(26 * np.hypot(x - c[0], y - c[1]) - 16 * p) * np.exp(-np.hypot(x - c[0], y - c[1]) * 2.2 - p * .6) * (p > 0), .004)
        z = lerp(-.30, .045, ease(seg(u, .10, .40)))
        BU.location, BU.scale = (c[0], c[1], z), ((1 + .10 * math.sin(16 * t)) * lerp(.6, 1.1, seg(u, .1, .5)),) * 3
        BU.hide_render = u > .52
        E.location.z = -.05 + .008 * math.sin(2.4 * t)
        k = ease(seg(u, .30, .38)) * (1 - ease(seg(u, .68, .76)))
        E.rotation_euler.z = .25 + .75 * k
        f(None, (0, -.2 * k), (lt - 1.55) if u > .7 else 9)
        cam((lerp(.45, .05, u), lerp(-.35, .05, u), lerp(.42, .36, u)), (.12, 1.1, lerp(.16, .20, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_under(S, T):
    """And the whole planet rang under their feet! The cut Earth as a bell: the tiny ship on top of it, the globe swings on a rope like a big bell, rings run through the space."""
    O.space()
    st = O.stars(800, 81)
    P_ = K.empty("piv", (0, 2.2, 3.6))
    E = G.earth((0, 0, -2.6), 1.45)
    E.parent = P_
    G.aim(E, -27, 60, (0, -.45, 1))
    K.tube("rp", [(0, 0, 0), (0, 0, -1.15)], .025, O.WOOD(0), P_)
    K.prim("torus", "rp", O.GOLD(), P_, loc=(0, 0, -1.10), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.028, major_segments=40)
    sh = G.ship("navy", (.30, -.62, -1.31), .17, .3)
    sh.parent = P_
    sh.rotation_euler = (.42, .20, .2)
    RG = []
    for i in range(6):
        o = K.prim("torus", "rg", K.pbr("n_rng", (.95, .60, .12), .4, emit=(1, .52, .08), es=.8), None, rot=(PI / 2, 0, 0), major_radius=1., minor_radius=.008, major_segments=120)
        RG.append((o, i))
    O.key(1.6, (0, .6, 1))

    def anim(t, lt, u):
        st(t)
        a = .20 * math.sin(2.0 * lt)
        P_.rotation_euler.y = a
        c = Vector((-2.6 * math.sin(a), 2.4, 3.6 - 2.6 * math.cos(a)))
        for o, i in RG:
            f = (.35 * lt + i / 6) % 1
            o.location, r = c, 1.5 + 2.6 * f
            o.scale = (r, r, r * (1 - f) + .01)
        cam((lerp(-1.4, .6, u), lerp(-3.0, -2.5, u), lerp(1.9, 1.35, u)), (0, 2.0, lerp(1.45, 1.25, u)), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_front(S, T):
    """Our neighbour was right in front of them; and nobody saw him. Ziad on the empty deck looks over the rail; below, in the dark green water, two huge calm eyes open and close again."""
    F = G.Fjord(0, .3, "fjord26", .95, tgt=(0, 2.6, .6))
    m = mat("n_na", (.16, .20, .155), .5, coat=.3)
    K.prim("cube", "dk", O.WOOD(1), None, loc=(-1.0, .1, .62), scale=(1.1, 1.0, .05), size=2, bevel=.01)
    for z in (.95, 1.22, 1.48):
        K.tube("rl", [(-2.1, 1.05, z), (.08, 1.05, z), (.08, -.9, z)], .020, m, None)
    for x, y in [(x, 1.05) for x in np.linspace(-2, .08, 5)] + [(.08, y) for y in (-.6, 0, .5)]:
        K.tube("rl", [(x, y, .62), (x, y, 1.48)], .022, m, None)
    z = G.ziad()
    EY = K.empty("eys", (.85, 2.9, .015))
    EY.scale = (1.35,) * 3
    LD = []
    for s_ in (-1, 1):
        K.prim("cylinder", "ey", K.pbr("n_ewt", (.45, .62, .36), .3, coat=1., emit=(.25, .42, .18), es=.18), EY, loc=(s_ * .42, 0, 0), scale=(1, .62, 1), radius=.34, depth=.012, vertices=80)
        K.prim("cylinder", "ey", G.INK(), EY, loc=(s_ * .42 - .10, -.02, .008), scale=(1, .8, 1), radius=.15, depth=.012, vertices=60)
        LD.append(K.prim("cylinder", "ey", G.WATER(), EY, loc=(s_ * .42, 0, .016), scale=(1.05, .66, 1), radius=.34, depth=.012, vertices=80))

    def anim(t, lt, u):
        F.water(t, 0, None, .003)
        k = ease(seg(u, .38, .50)) * (1 - ease(seg(u, .84, .92)))
        k *= 1 - .95 * math.exp(-((u - .68) / .025) ** 2)
        for o in LD:
            o.location.y = .45 * k
            o.scale.y = .66 * (1 - .96 * k)
            o.hide_render = k > .97
        EY.location.z = lerp(-.05, .018, seg(u, .30, .40))
        z.location, z.rotation_euler = (-.95, .55, .67), (0, 0, 2.45)
        zi(T, t, z, (.22, -.42, .92, 0, .8), (-.20, -.44, .92, 0, .8), 1, yaw=.1, pitch=.16, brows=.3, blink=lt - 1.0)
        cam((lerp(-1.35, -.55, u), lerp(-1.35, -.75, u), lerp(2.15, 2.55, u)), (lerp(.0, .35, u), 2.0, lerp(1.0, .55, u)), 19, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_worst(S, T):
    """An invisible neighbour! That is the worst kind of neighbour! Burghi on the deck hands out complaint letters to the empty air; one is taken by the wind."""
    F = G.Fjord(0, .3, "fjord26", 1.05, tgt=(0, 1.2, 1.2))
    m = mat("n_na", (.16, .20, .155), .5, coat=.3)
    K.prim("cube", "dk", O.WOOD(1), None, loc=(0, .4, .30), scale=(2.6, 1.0, .05), size=2, bevel=.01)
    for z in (.62, .92, 1.18):
        K.tube("rl", [(-2.6, 1.35, z), (2.6, 1.35, z)], .020, m, None)
    for x in np.linspace(-2.4, 2.4, 9):
        K.tube("rl", [(x, 1.35, .30), (x, 1.35, 1.18)], .022, m, None)
    b = G.burghi()
    q = random.Random(6)
    SH = []
    for i in range(14):
        e = O.sheet((0, 0, 0), .20, .27, 0, seed=i)
        SH.append((e, q.uniform(0, 1), q.uniform(-1, 1), q.uniform(0, 6)))

    def anim(t, lt, u):
        F.water(t, 0, None, .006)
        s = math.sin(6 * lt)
        bu(T, t, lt, b, 0, .55, .15 * math.sin(2 * lt), z=.38 + .06 * abs(s), look=(.5 * s, .1), wide=.4, brow=-.9, tilt=.10 * s, arms=(2.1 + .5 * s, 2.1 - .5 * s), blink=lt - 1.4)
        for e, p, y, h in SH:
            f = (.45 * lt + p) % 1
            e.location = (lerp(.15, 2.8, f) * (1 if h > 2 else -1), .45 + .5 * y * f, 1.2 + .8 * f + .25 * math.sin(6 * f + h))
            e.rotation_euler = (1.2 + 5 * f, 3 * f + h, 2 * f)
            e.scale = (min(1, 6 * f),) * 3
        cam((lerp(.75, -.25, u), lerp(-1.55, -1.25, u), lerp(1.05, 1.50, u)), (.02, .6, lerp(1.35, 1.42, u)), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim
