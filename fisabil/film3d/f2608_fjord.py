"""FILM 26, scene 8: a mountain is missing. An old photograph is held against the real cliffs, and there is a gap. The mountain leaned on ice, as a book leans on a book."""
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
SOURCES = [(3, 3, "UCL"), (5, 5, "UCL"), (7, 7, "Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_enter)), dict(t0=w(1) - .3, f=live(s_photo)), dict(t0=w(2) - .25, f=live(s_gap)), dict(t0=w(3) - .3, f=live(s_ghost)), dict(t0=w(4) - .3, f=live(s_trip)), dict(t0=w(5) - .3, f=live(s_books)),
            dict(t0=e(5) + .1, f=live(s_thin)), dict(t0=w(6) - .3, f=live(s_puddle)), dict(t0=w(7) - .3, f=live(s_years)), dict(t0=w(8) - .3, f=live(s_morning))]


def rowboat(s=1.):
    """A small wooden boat, bow to +y; benches. Returns the empty."""
    E = K.empty("rbt", (0, 0, 0))
    E.scale = (s,) * 3
    n, P = 30, []
    for i in range(n):
        f = i / (n - 1)
        y = lerp(-1.0, 1.15, f)
        w = .44 * math.sqrt(max(.0, 1 - max(0, (f - .45) / .55) ** 2.4)) * (.80 + .20 * min(1, f * 3))
        h = .30 + .16 * max(0, f - .5) ** 1.5 * 2
        for a in np.linspace(-1, 1, 15):
            x = w * math.sin(a * PI / 2) if abs(a) < 1 else w * a
            z = -.13 + (h + .13) * abs(a) ** 2.6
            P.append((x, y, z))
    K.mesh("rb", P, [(i * 15 + j, i * 15 + j + 1, (i + 1) * 15 + j + 1, (i + 1) * 15 + j) for i in range(n - 1) for j in range(14)] + [tuple(range(15))], O.WOOD(1), E).modifiers.new("s", "SOLIDIFY").thickness = .035
    for sd in (0, 14):
        K.tube("rb", [P[i * 15 + sd] for i in range(n)], .026, G.SAFF(), E)
    for y in (-.45, .25):
        K.prim("cube", "rb", O.WOOD(0), E, loc=(0, y, .16), scale=(.38, .10, .015), size=2, bevel=.006)
    return E


def crew(T, t, lt, z, b, E, zk, bk):
    """Both in the boat: Ziad stands at the back, Burghi in the bow. zk, bk = pose arguments."""
    bpy.context.view_layer.update()
    m = E.matrix_world
    p, q = m @ Vector((0, -.42, -.02)), m @ Vector((0, .42, .0))
    z.location = p
    b_ = E.rotation_euler
    z.rotation_euler = (b_.x, b_.y, zk.pop("rz", 0))
    zi(T, t, z, zk.pop("L", None), zk.pop("R", None), 1, **zk)
    r = bk.pop("rz", 0)
    bu(T, t, lt, b, q.x, q.y, r, z=q.z, **bk)
    b.rotation_euler = (b_.x, b_.y, r)


def s_enter(S, T):
    """This is the strait. Two huge walls, and deep water between them. The camera falls down along the wall of ochre layers to the small boat with the lantern."""
    F = G.Fjord(0, 1, "fjord26", 1.05, tgt=(0, 3, 1.5))
    B = rowboat(.42)
    LG = K.prim("uv_sphere", "lg", O.AMB(3.), B, loc=(0, 1.05, .85), radius=.06, segments=20, ring_count=12)
    K.tube("lg", [(0, 1.05, .3), (0, 1.05, 1.0)], .015, O.BRASS(), B)
    K.light("POINT", (0, 1.0, .95), 10, (1, .62, .24), .05, None, B)
    z, b = G.ziad(), G.burghi()
    z.scale, b.scale = (.42,) * 3, (.42,) * 3

    def anim(t, lt, u):
        F.water(t, 0, None, .016)
        y = lerp(1.6, 2.9, u)
        B.location, B.rotation_euler = (.15, y, .05 + .010 * math.sin(2.4 * t)), (.03 * math.sin(1.8 * t), .04 * math.sin(2.3 * t), .05)
        crew(T, t, lt, z, b, B, dict(rz=.5, L=(.35, -.2, 1.55, -.4, .8), yaw=.3, pitch=-.12, brows=.4, blink=lt - .9), dict(rz=PI - .6, look=(.3, .8), wide=.7, brow=.2, nod=-.2, arms=(1.2, 1.4), blink=lt - 1.6))
        k = ease(u)
        cam((lerp(1.25, -.50, k), lerp(-1.6, .45, k), lerp(3.9, .75, k)), (lerp(-.4, .10, k), lerp(5.5, 3.2, k), lerp(2.3, .85, k)), lerp(17, 20, k), roll=lerp(-.16, .04, k))
        return {}
    return anim


def picture(E, w=1.0, h=.66, peak=True):
    """The old photograph: the fjord with its peak, in browns, as layers of paper (built, not printed)."""
    K.prim("cube", "pc", G.IVOR(), E, scale=(w / 2 + .05, .012, h / 2 + .05), size=2, bevel=.006)
    c = lambda i: mat("n_sep%d" % i, ((.62, .47, .27), (.42, .27, .13), (.25, .145, .065), (.13, .075, .035), (.78, .66, .44))[i], .8)
    K.prim("cube", "pc", c(0), E, loc=(0, -.013, 0), scale=(w / 2, .003, h / 2), size=2)

    def poly(P, i, y):
        K.mesh("pc", [(x * w, y, z * h) for x, z in P], [tuple(range(len(P)))], c(i), E, smooth=False)
    q = random.Random(2)
    rug = lambda x: .012 * math.sin(41 * x) + .010 * math.sin(67 * x + 1)
    L_ = [(x, .02 + .40 * max(0, -x - .02) + .05 + rug(x)) for x in np.linspace(-.5, .06, 26)]
    if peak:
        poly([(-.40, -.02)] + [(x, .47 - 2.6 * abs(x + .20) ** 1.25 + rug(x)) for x in np.linspace(-.40, .0, 26)] + [(.0, -.02)], 1, -.018)
        poly([(-.235, .375), (-.20, .465), (-.165, .375), (-.185, .35), (-.205, .385), (-.22, .35)], 4, -.020)
    poly([(-.5, -.5)] + L_ + [(.08, -.12), (-.02, -.5)], 2, -.022)
    poly([(.5, -.5), (.02, -.5), (-.0, -.14)] + [(x, -.02 + .62 * (x - .02) ** .8 + rug(x)) for x in np.linspace(.03, .5, 26)], 3, -.024)
    poly([(-.24, -.02), (-.18, -.04), (-.13, -.30), (-.17, -.31), (-.205, -.16)], 4, -.026)
    poly([(-.5, -.5), (.5, -.5), (.5, -.33), (-.5, -.33)], 0, -.028)
    for i in range(5):
        K.tube("pc", [((-.45 + .1 * j + .13 * i) * w * .62, -.031, (-.36 - .03 * i) * h) for j in range(3)], .0022, c(3), E)


def s_photo(S, T):
    """I shall compare it with the old pictures. Glacier: there. High peak... He holds the photo as large as himself against the cliffs, one eye shut; the camera looks over his cap; the glacier fits."""
    F = G.Fjord(0, 1, "fjord26", 1.05, tgt=(-1, 4, 1.8))
    b = G.burghi()
    E = K.empty("pic", (0, 0, 0))
    picture(E, 1.35, .89)
    B = rowboat(1.)

    def anim(t, lt, u):
        F.water(t, 0, None, .012)
        s = .02 * math.sin(2 * t)
        B.location, B.rotation_euler = (.35, .15, .06 + .3 * s), (s, .8 * s, 0)
        k = ease(seg(u, .0, .22))
        bu(T, t, lt, b, .98, .35, PI + .85, z=.12 + .3 * s, look=(.4, .3), wide=.2, brow=.2, tilt=lerp(0, .14, u), arms=(1.9, 1.9), blink=9)
        E.location = (lerp(.9, -.36, k), 1.05, lerp(.8, 1.62, k) + .4 * s)
        E.rotation_euler = (-.10, .05 * math.sin(1.4 * lt) * (1 - u), .22)
        cam((lerp(1.20, .75, u), lerp(-1.65, -1.25, u), lerp(1.35, 1.62, u)), (lerp(-.10, -.32, u), 1.2, lerp(1.45, 1.62, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_gap(S, T):
    """Ziad! A mountain is missing! The photo sinks out of the picture; behind it, exactly where the peak stood, there is only sky; he counts the peaks on his claw again."""
    F = G.Fjord(0, 1, "fjord26", 1.05, tgt=(-2, 6, 2.2))
    b = G.burghi()
    E = K.empty("pic", (0, 0, 0))
    picture(E, 2.0, 1.32)

    def anim(t, lt, u):
        F.water(t, 0, None, .012)
        k = ease(seg(u, .22, .48))
        E.location, E.rotation_euler = (-.55, 1.6, lerp(1.85, -.35, k)), (-.05 - .5 * k, .03 * math.sin(3 * t), .10)
        bu(T, t, lt, b, lerp(1.25, .78, ease(seg(u, .35, .6))), 1.0, -.25, z=.05 + .06 * abs(math.sin(7 * lt)) * seg(u, .5, .6), look=(-.8, .4), wide=1., brow=-1, tilt=.1 * math.sin(5 * lt), arms=(2.7, 1.3), blink=9)
        cam((lerp(.35, .10, u), lerp(-1.4, -1.65, u), lerp(1.35, 1.30, u)), (lerp(-.45, -.20, u), 1.8, lerp(1.72, 1.55, u)), lerp(21, 17, u), roll=lerp(-.03, .07, u))
        return {}
    return anim


def s_ghost(S, T):
    """It was here, and it was twelve hundred metres high. Points of golden light climb up in the gap and draw the mountain that is gone; Ziad's hand draws its line."""
    F = G.Fjord(0, 1, "fjord26", .85, tgt=(-3, 7, 2.4))
    H1 = G.Fjord.__new__(G.Fjord)
    q = np.random.default_rng(7).random((5200, 4))
    P = []
    for a, r, s, _ in q:
        x, y = -6.0 + 2.9 * r ** .6 * math.cos(6.283 * a), 9.0 + 2.9 * r ** .6 * math.sin(6.283 * a)
        g_ = math.exp(-(((x + 6.0) / 1.7) ** 2 + ((y - 9.0) / 1.7) ** 2))
        P.append((x, y, F.h(x, y) + 5.4 * g_ + .10 * math.sin(9 * x) * g_, g_))
    P = np.array(P)
    D = W.Dots(5200, (1, .62, .14), 1.1, "n_gho")
    z = G.ziad()

    def anim(t, lt, u):
        F.water(t, 0, None, .012)
        k = ease(seg(u, .08, .80))
        top = P[:, 2].min() + (P[:, 2].max() - P[:, 2].min()) * k
        on = (P[:, 2] < top) & (P[:, 3] > .10)
        near = np.exp(-((P[:, 2] - top) / .25) ** 2)
        D.set(P[:, :3], np.where(on, .022 + .022 * q[:, 2] ** 3 + .040 * near + .004 * np.sin(5 * t + 40 * q[:, 3]), 1e-5))
        z.location, z.rotation_euler = (.80, .95, -.35), (0, 0, -.45)
        a = lerp(1.15, 1.95, k)
        zi(T, t, z, None, (-.38, -.25, a, .4, .8), 1, yaw=-.45, pitch=lerp(.02, -.20, k), brows=.4, blink=lt - 1.0)
        cam((lerp(.55, .05, u), lerp(-1.5, -1.8, u), lerp(1.05, .85, u)), (lerp(-.75, -.60, u), 3.0, lerp(1.55, 2.25, u)), 18, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_trip(S, T):
    """How does a mountain fall? Did it stumble over something? In his thought a small mountain with a snow cap trots along on short legs, whistling, sees a pebble too late, and lies on its nose."""
    A.air("fjord26", .9, (0, .8, .7))
    K.terrain("gr", K.pbr("n_bch", (.46, .33, .150), .95, bump=1.0, bscale=16, col2=(.24, .23, .10), cscale=1.3), (26, 26), 120, lambda x, y: .06 * K.fbm(x, y, 3, 4) + 2.6 * max(0, (y - 5) / 7) ** 1.3 * (1 + .5 * K.fbm(x * .3, y * .3, 5, 4)), None)
    E = K.empty("mtn", (0, 0, 0))
    V_, Fc, n, m = [], [], 60, 26
    for j in range(m):
        f = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .50 * (1 - f) ** .8 * (1 + .16 * math.sin(5 * a + 3 * f) + .08 * math.sin(11 * a)) + .012
            V_.append((r * math.cos(a), r * .85 * math.sin(a), 1.02 * f + .03 * math.sin(7 * a) * (1 - f)))
    Fc = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    K.mesh("mt", V_, Fc[: 16 * n], G.SLATE(), E, loc=(0, 0, .20))
    K.mesh("mt", [(x * 1.05, y * 1.05, z + .01) for x, y, z in V_], Fc[15 * n:], G.SNOW(), E, loc=(0, 0, .20))
    LGS = []
    for x in (-1, 1):
        l = K.empty("leg", (0, 0, .28), E)
        K.tube("lg", [(x * .17, 0, 0), (x * .17, .0, -.14), (x * .17, 0, -.25)], .035, G.SLATE(), l)
        K.prim("uv_sphere", "lg", G.RUST(), l, loc=(x * .17, -.05, -.245), scale=(.065, .11, .040), segments=24, ring_count=14)
        LGS.append((l, x))
    ey = G.Z5.eyes(E, .070, .11, -.345, .62)
    MO = K.prim("uv_sphere", "mo", G.INK(), E, loc=(0, -.405, .455), scale=(.045, .02, .04), segments=20, ring_count=12)
    K.prim("ico_sphere", "pb", K.pbr("n_pbb", (.62, .33, .045), .8, bump=1., bscale=8), None, loc=(.32, .8, .06), scale=(.10, .08, .07), subdivisions=4)
    DU = W.Dots(260, (.62, .48, .26), .10, "n_dst")
    q = np.random.default_rng(3).random((260, 4))

    def anim(t, lt, u):
        k, c = seg(u, 0, .62), seg(u, .62, .78)
        x = lerp(-1.6, -.10, k) + .55 * ease(c)
        a = ease(c) ** 1.4 * 1.52 + .06 * math.sin(20 * u) * (c >= 1) * math.exp(-12 * (u - .78))
        E.rotation_euler = (0, 0, PI / 2 * .75)
        s = 9 * lt
        E.rotation_euler = (a if c else .05 * math.sin(s), .07 * math.sin(s) * (c <= 0), .95 * (1 - .25 * c))
        E.location = (x, .75, .05 * abs(math.sin(s)) * (c <= 0) + .30 * math.sin(PI * min(1, c)) + .30 * ease(c))
        for l, q_ in LGS:
            l.rotation_euler.x = (.7 * math.sin(s) * q_) if c <= 0 else -.4 + .3 * math.sin(14 * t + q_) * (1 - seg(u, .85, 1))
        G.Z5.look(ey, .1, -.1 if u < .58 else -.7, .070, lt - .7 if u < .8 else .09, 1. if .55 < u < .8 else .1)
        MO.scale = (.022 + .03 * (u > .58), .02, .022 + .05 * (u > .58))
        f = max(0, u - .76) * 4
        r = q[:, 0] * 1.3 * f ** .5
        DU.set(np.column_stack([x + .35 + r * np.cos(6.28 * q[:, 1]), .6 + r * np.sin(6.28 * q[:, 1]) * .7, .05 + .5 * f * q[:, 2]]), (f > 0) * (.02 + .05 * q[:, 3]) * max(0, 1 - f * .8) + 1e-5)
        cam((lerp(-.55, .35, u), lerp(-1.75, -1.45, u), lerp(.75, .85, u)), (lerp(-.45, .22, ease(u)), .8, lerp(.62, .48, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def shelf_(tgt=(0, .8, .9)):
    A.air("cold26", .75, tgt)
    G.paper_((.045, .12, .085), 2.8, 24, 5.4, 2, 1)
    K.prim("cube", "sh", O.WOOD(1), None, loc=(0, .85, .22), scale=(5.5, .85, .06), size=2, bevel=.015)
    K.prim("cube", "sh", O.WOOD(1), None, loc=(0, .10, .10), scale=(5.5, .04, .12), size=2, bevel=.01)
    O.lamp((-1.5, .6, 2.9), 1.1, 95)
    O.key(1.2, tgt)
    K.light("POINT", (1.9, .1, .9), 22, (.5, 1, .75), .15)


def s_books(S, T):
    """It leaned on the ice, as a book leans on a book. A shelf: mountains as giant books with small white peaks on their backs, at the end a book of ice holds them all; Ziad puts the last mountain to them."""
    shelf_()
    f = G.books((.0, .85, .28), 1.15)
    z = G.ziad()

    def anim(t, lt, u):
        f(0, 0)
        z.location, z.rotation_euler = (-2.0, .15, 0), (0, 0, .75)
        zi(T, t, z, (.12, -.52, 1.32, -.3, .9), None, 1, yaw=.30, pitch=.02, brows=.35, lean=.05, blink=lt - .9)
        cam((lerp(-1.6, -.10, u), lerp(-2.25, -1.95, u), lerp(1.55, 1.20, u)), (lerp(-1.0, -.35, u), .8, 1.02), 18, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_thin(S, T):
    """The book of ice sweats, gets thinner and thinner; drops run over the edge of the shelf; the row creaks and leans after it."""
    shelf_((.8, .8, .8))
    f = G.books((-.35, .85, .28), 1.15)
    D = W.Dots(160, (.40, .85, .66), .25, "n_wdr")
    q = np.random.default_rng(3).random((160, 4))

    def anim(t, lt, u):
        k = ease(u)
        f(.95 * k + .01 * math.sin(20 * t), 0)
        g_ = (q[:, 0] + .9 * t) % 1
        D.set(np.column_stack([.62 + .55 * q[:, 1] * (1 - .6 * k), .05 - .06 * q[:, 2], .30 - 1.0 * np.maximum(0, g_ - .35) ** 2 * 2.4]), .006 + .012 * q[:, 3])
        cam((lerp(2.1, 1.35, u), lerp(-1.25, -1.05, u), lerp(.62, .95, u)), (lerp(.80, .55, u), .7, .85), 23, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_puddle(S, T):
    """And the last book has melted? Burghi puts his claw into the puddle on the shelf, holds up the brass band that is left, and one foot already pushes against the row of mountains."""
    shelf_((.4, .7, .9))
    f = G.books((-.75, .95, .28), 1.15)
    b = G.burghi()
    PD = K.prim("cylinder", "pd", K.pbr("n_pud", (.10, .52, .38), .04, coat=1.), None, loc=(.72, .45, .285), scale=(1.35, .8, 1), radius=.30, depth=.010, vertices=70)

    def anim(t, lt, u):
        f(1., .05 * abs(math.sin(3 * t)))
        PD.scale = (1.35 + .2 * u, .8 + .1 * u, 1)
        s = math.sin(3 * lt)
        bu(T, t, lt, b, 1.02, .62, -.55, z=.28, look=(-.6, lerp(-.6, .3, ease(seg(u, .4, .6)))), wide=.6, brow=-.7, nod=.10 * (1 - u), tilt=-.10 + .04 * s, arms=(lerp(1.0, 1.9, ease(seg(u, .35, .6))), 1.2), blink=lt - .8)
        cam((lerp(-.35, .25, u), lerp(-1.55, -1.25, u), lerp(1.45, 1.30, u)), (lerp(.55, .62, u), .75, 1.10), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_years(S, T):
    """It melted little by little, for tens of years, because the Earth is warming. The gully with the glacier; suns fly over it, the shadow sweeps, and with every sweep the ice sinks and shrinks under the peak."""
    F = G.Fjord(1, 1, "fjord26", .9, tgt=(-4, 9, 2.0))
    F.Z0 = np.array([tuple(v.co) for v in F.G.data.vertices])
    N_ = F.Z0.copy()
    SU = K.light("SUN", (0, 0, 9), 2.4, (1, .80, .46), .03, (-4, 9, 2))
    D = W.Dots(300, (.45, .90, .70), .3, "n_wdr")
    q = np.random.default_rng(5).random((300, 4))

    def anim(t, lt, u):
        F.water(t, 0, None, .014)
        k = ease(u)
        a = 2 * PI * 5 * u
        SU.rotation_euler = (.75, 1.05 * math.sin(a), .3)
        SU.data.energy = 1.5 + 1.6 * math.cos(a) ** 2
        base = np.array([F.h(x, y) for x, y in F.Z0[:, :2]]) if not hasattr(F, "B0") else F.B0
        F.B0 = base
        P = F.Z0.copy()
        P[:, 2] = base + (F.Z0[:, 2] - base) * (1 - .72 * k) - .16 * k
        P[:, 1] = 9 + (P[:, 1] - 9) * (1 - .38 * k)
        front = np.clip((P[:, 0] - lerp(-2.0, -3.6, k)) / .3, 0, 1)
        P[:, 2] -= .8 * front
        A.put(F.G, P)
        g_ = (q[:, 0] + .5 * t) % 1
        x = lerp(-3.4, -1.9, 1) * g_ + -3.4 * (1 - g_)
        y = 9 + .35 * (q[:, 1] - .5)
        D.set(np.column_stack([x, y, [F.h(a_, b_) + .04 for a_, b_ in zip(x, y)]]), k * (.010 + .016 * q[:, 2]) + 1e-5)
        cam((lerp(.95, .30, u), lerp(4.6, 5.6, u), lerp(1.6, 2.35, u)), (lerp(-2.9, -3.5, u), 9.0, lerp(1.7, 2.2, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_morning(S, T):
    """And one morning... Absolute calm. The peak in the first light, mist in the gully; one single pebble comes loose and hops down, hop, hop, hop, plip."""
    F = G.Fjord(1, .35, "fjord26", 1.0, tgt=(-4, 9, 3))
    PB = K.prim("ico_sphere", "pb", G.SAFF(), None, radius=.075, subdivisions=3)
    DU = W.Dots(60, (.66, .50, .26), .1, "n_dst")
    q2 = np.random.default_rng(6).random((60, 3))
    X0 = [(-4.9, 8.4), (-4.3, 8.1), (-3.6, 7.95), (-3.0, 7.8), (-2.5, 7.7), (-2.1, 7.6), (-1.6, 7.5)]

    def anim(t, lt, u):
        r = max(0, u - .80) * 6
        F.water(t, 0, lambda x, y: (u > .80) * .06 * np.sin(14 * np.hypot(x + 1.6, y - 7.5) - 20 * (u - .8) * 6) * np.exp(-np.hypot(x + 1.6, y - 7.5) * 1.6), .008)
        k = seg(u, .18, .80) ** 1.25 * 6 * .9999
        i, f = int(k), k % 1
        a, b_ = X0[i], X0[i + 1]
        x, y = lerp(a[0], b_[0], f), lerp(a[1], b_[1], f)
        z0, z1 = max(0, F.h(*a)), max(0, F.h(*b_))
        PB.location = (x, y, lerp(z0, z1, f) + 1.5 * f * (1 - f) * (1 - .08 * i) + .06)
        PB.rotation_euler = (9 * t, 7 * t, 0)
        PB.hide_render = u > .80
        c = np.array((a[0], a[1], z0))
        DU.set(c + np.column_stack([(q2[:, 0] - .5) * .7 * f, (q2[:, 1] - .5) * .7 * f - .1, .3 * f * q2[:, 2]]), (u < .8) * (.012 + .02 * f) * (1 - f) + 1e-5)
        cam((lerp(.85, .35, u), lerp(2.7, 3.3, u), lerp(1.9, 1.15, u)), (lerp(-3.3, -2.2, ease(u)), 8.4, lerp(3.0, 1.15, ease(u))), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim
