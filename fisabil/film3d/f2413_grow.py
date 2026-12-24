"""FILM 24, scene 13: the house that grows. The cooks are builders too, their mortar is acid, and the next room takes a thousand years."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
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
SOURCES = [(1, 1, "BBC Wildlife"), (3, 3, "BBC Wildlife")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_tape)), dict(t0=g(0, .50), f=live(s_twice)), dict(t0=w(1) - .3, f=live(s_builders)), dict(t0=g(1, .56), f=live(s_pipe)), dict(t0=w(2) - .3, f=live(s_umbrella)), dict(t0=w(3) - .3, f=live(s_snailrace)), dict(t0=g(3, .56), f=live(s_widen)),
            dict(t0=w(4) - .3, f=live(s_eat)), dict(t0=w(5) - .3, f=live(s_cake)), dict(t0=g(5, .52), f=live(s_cakeroom)), dict(t0=w(6) - .3, f=live(s_rooms)), dict(t0=g(6, .55), f=live(s_rich)), dict(t0=w(7) - .3, f=live(s_age)), dict(t0=w(8) - .3, f=live(s_why)),
            dict(t0=w(9) - .3, f=live(s_thousand)), dict(t0=w(10) - .3, f=live(s_wait)), dict(t0=e(10) + .1, f=live(s_grains)), dict(t0=w(11) - .3, f=live(s_out))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def room(seed, k=.8, doors=((-1.9, 1.4, .95), (2.0, 1.3, .85)), kind=0, **kw):
    return U.hall((5.4, 4.8, 3.2), (0, 1.4), seed=seed, kind=kind, k=k, doors=doors, puddles=0, stones=kw.pop("stones", 5), **kw)


ACID = lambda: K.pbr("u_acd", (.42, .66, .05), .05, coat=1., emit=(.36, .72, .04), es=.55)
LIME = lambda: mat("u_lme", (.62, .50, .28), .85, bump=1.1, bscale=9, col2=(.44, .32, .14), cscale=3)


def helmet(c, col=(.72, .40, .04)):
    """A builder's helmet for a cook without hat."""
    m = K.pbr("u_bhl", col, .3, coat=.8)
    V.lathe("bh", [(.150, c.h - .085), (.152, c.h - .078), (.118, c.h - .070), (.112, c.h - .02), (.085, c.h + .035), (.04, c.h + .055), (0, c.h + .058)], m, c.B, n=44)
    K.prim("cube", "bh", m, c.B, loc=(0, 0, c.h + .025), scale=(.016, .085, .035), size=2, bevel=.012)
    return c


def hammer():
    E = K.empty("ham", (0, 0, 0))
    K.prim("cylinder", "hm", U.WALN(), E, loc=(0, 0, .06), radius=.011, depth=.19, vertices=16)
    K.prim("cylinder", "hm", U.IRON(), E, loc=(0, 0, .155), rot=(PI / 2, 0, 0), radius=.026, depth=.095, vertices=24, bevel=.005)
    return E


def s_tape(S, T):
    """Strange! A yellow tape across the whole hall; Burghi pulls it tight at the wall; behind his back the wall takes one little step back; the tape hums."""
    h = U.hall((5.4, 4.6, 3.2), (0, 1.4), seed=221, kind=0, k=.95, doors=((1.7, 1.3, .9),), puddles=0, stones=4)
    b = U.burghi(lamp=False)
    WL = K.prim("ico_sphere", "wal", LIME(), None, loc=(-2.35, .9, 1.1), scale=(.75, 1.0, 1.25), radius=1, subdivisions=5)
    q = np.array([v.co for v in WL.data.vertices])
    WL.data.vertices.foreach_set("co", (q * (1 + .10 * np.array([K.fbm(*(3 * p), 4) for p in q]))[:, None]).astype(np.float32).ravel())
    TP = U.Tape()
    CS = [helmet(U.Cook((-1.75 + .05 * i, 1.75 - .5 * i, 0), -.9, .8, i, hat=False)) for i in range(2)]
    U.key(.68, (0, .4, 1.0))

    def anim(t, lt, u):
        k = .5 * ease(seg(u, .50, .58)) + .5 * ease(seg(u, .76, .84))
        WL.location.x = -2.10 - .34 * k
        for i, c in enumerate(CS):
            c.set(t + i, talk=.5, look=(.8, .3), L=(.20, -.12, .34 + .1 * math.sin(9 * lt)), R=(-.20, -.10, .3), hop=abs(math.sin(8 * lt + i)) * .4)
            c.E.location.x = -1.60 - .28 * k + .08 * i
        bu(T, t, lt, b, .55, .40, -.35, z=h(.5, .4), look=(-.7, .05), wide=.8, brow=.7, tilt=.06 * math.sin(3 * lt), arms=(1.75, 1.3), blink=lt - 1.1)
        bpy.context.view_layer.update()
        TP.set(claw(-1) + Vector((-.05, -.07, .02)), (-1.42 - .34 * k, .22, h(0, 0) + 1.0), sag=.05 + .02 * math.sin(40 * lt) * (abs(k - .25) < .24 or abs(k - .75) < .24))
        cam((lerp(.35, -.35, ease(u)), lerp(-1.95, -1.75, u), lerp(1.2, 1.1, u)), (lerp(.10, -.35, ease(u)), .4, lerp(.95, .92, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_twice(S, T):
    """I have measured this wall twice. The house is growing! Three notches in the wall, each further to the side than the last; his eyes go from notch to notch, then into the lens."""
    h = room(222, .85, kind=2)
    b = U.burghi(lamp=False)
    K.prim("cube", "slb", LIME(), None, loc=(-.30, .98, h(0, .9) + .92), scale=(1.45, .16, .62), size=2, bevel=.06)
    rd = U.RUST()
    NT = []
    for i, x in enumerate((-.95, -.42, .28)):
        o = K.tube("nt", [(x, .80, h(0, .9) + 1.18), (x + .015, .795, h(0, .9) + .98), (x, .80, h(0, .9) + .78)], .018, rd, None)
        o2 = K.tube("nt", [(x - .10, .80, h(0, .9) + 1.10), (x, .795, h(0, .9) + 1.20), (x + .10, .80, h(0, .9) + 1.10)], .014, rd, None)
        NT.append((o, o2))
    U.key(.68, (0, .4, 1.0))

    def anim(t, lt, u):
        for i, (o, o2) in enumerate(NT):
            g = seg(u, .04 + .20 * i, .14 + .20 * i)
            for q in (o, o2):
                q.data.bevel_factor_end = max(.001, g)
                q.hide_render = g <= 0
        x = lerp(-.62, .62, ease(seg(u, .05, .50)))
        e_ = seg(u, .66, .76)
        bu(T, t, lt, b, x + .30, .30, lerp(-.4, 0, e_), z=h(0, .3), look=(lerp(-.7, 0, e_), .1), wide=lerp(.7, 1.3, e_), brow=1, tilt=.05 * math.sin(4 * lt), arms=(lerp(2.0, 1.6, e_), 1.6), blink=lt - 1.6)
        cam((lerp(-.45, .30, ease(u)), lerp(-1.90, -1.65, u), lerp(1.15, 1.20, u)), (lerp(-.12, .20, u), .5, lerp(1.0, .98, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_builders(S, T):
    """Our cooks work on the building too. A scaffold of matches along the wall; six of them with yellow helmets hammer, haul, shout; one eats his breakfast on the top plank."""
    h = room(223, .95, kind=1)
    K.prim("cube", "slb", LIME(), None, loc=(0, 1.55, 1.1), scale=(1.9, .30, 1.35), size=2, bevel=.10)
    w = K.pbr("u_mch", (.66, .44, .17), .8, bump=.4, bscale=18)
    rd = mat("u_mhd", (.55, .11, .025), .6)
    for x in (-1.35, -.45, .45, 1.35):
        for y in (.62, 1.12):
            K.prim("cylinder", "mt", w, None, loc=(x, y, .92), radius=.030, depth=1.80, vertices=8)
            K.prim("uv_sphere", "mt", rd, None, loc=(x, y, 1.86), scale=(.052, .052, .075), segments=18, ring_count=12)
    for z_ in (.62, 1.22):
        K.prim("cube", "mt", w, None, loc=(0, .87, z_), scale=(1.55, .27, .018), size=2, bevel=.005)
    for q in (-1, 1):
        K.prim("cylinder", "mt", w, None, loc=(.9 * q, .60, .92), rot=(0, .84 * q, 0), radius=.020, depth=1.35, vertices=8)
    P = ((-1.05, .88, .64, PI - .3), (.05, .88, .64, PI + .2), (1.0, .90, .64, .2), (-.75, .86, 1.24, .35), (.35, .90, 1.24, PI), (1.05, .86, 1.24, -.3), (-.55, .25, .03, .3), (.75, .20, .03, -.4))
    CS = [helmet(U.Cook((x, y, z_), r, .92, i, hat=False)) for i, (x, y, z_, r) in enumerate(P)]
    HM = [hammer() for _ in range(5)]
    U.key(.72, (0, .7, .9))
    FL = K.light("AREA", (.2, -1.9, 1.6), 46, (1, .84, .54), 1., (0, .8, .9))
    FL.visible_glossy = False

    def anim(t, lt, u):
        for i, c in enumerate(CS):
            a = 8 * lt + 1.3 * i
            up = .5 + .5 * math.sin(a)
            R_ = (-.18, -.16, .16 + .26 * up)
            c.set(t + i, talk=.6 * abs(math.sin(5 * lt + i)), look=(.6 * math.sin(1.3 * t + i), .2), L=(.20, -.12, .22 + .06 * math.sin(a + 1)), R=R_, hop=.3 * abs(math.sin(4 * lt + i)) * (i > 5))
            if i < 5:
                bpy.context.view_layer.update()
                HM[i].location = c.E.matrix_world @ Vector(R_)
                HM[i].rotation_euler = (1.4 * (1 - up) * (1 if abs(P[i][3]) < 1 else -1), 0, P[i][3])
        cam((lerp(-1.05, .75, ease(u)), lerp(-1.55, -1.35, u), lerp(.65, 1.25, ease(u))), (lerp(-.35, .25, ease(u)), .8, lerp(.72, 1.05, ease(u))), 20, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_pipe(S, T):
    """Their kitchen gives off acid. Out of the pot into a copper pipe, along the wall, to a tap; one cook turns the tap; a green drop falls on the white stone: psssh, a hole."""
    h = room(224, .8, kind=3)
    st_ = U.Stove((-1.25, 1.0, h(-1.2, 1.)), .95)
    st_.set(0, 1.)
    cp = U.COPPER()
    P = [(-1.25, 1.0, h(0, 1.) + 1.05), (-1.1, 1.0, 1.55), (-.55, .98, 1.72), (.0, .95, 1.62), (.30, .72, 1.50), (.34, .55, 1.28), (.34, .52, 1.12)]
    K.tube("pip", P, .055, cp, None)
    for p in P[2:6]:
        K.prim("uv_sphere", "pip", U.BRASS(), None, loc=p, radius=.072, segments=26, ring_count=18)
    TW = K.empty("tap", (.34, .44, 1.20))
    K.prim("torus", "tp", U.RUST(), TW, rot=(PI / 2, 0, 0), major_radius=.062, minor_radius=.013, major_segments=40)
    BK = K.empty("blk", (.34, .45, h(.3, .4)))
    n = 70
    G_ = np.linspace(-1, 1, n)
    XX, YY = np.meshgrid(G_, G_)
    TOP = K.mesh("lst", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], LIME(), BK)
    ns = np.array([[K.fbm(2 * a, 2 * b_, 5, 4) for a in G_] for b_ in G_])
    AC = ACID()
    DR = [K.prim("uv_sphere", "acd", AC, None, radius=1, segments=22, ring_count=16) for _ in range(3)]
    PD = K.prim("uv_sphere", "acd", AC, BK, radius=1, segments=40, ring_count=20)
    HZ = U.Haze(6, ((.15, .55), (.30, .55), (.55, 1.0)), 6, a=.13, r=(.06, .14))
    c = helmet(U.Cook((.82, .55, h(.8, .5) + .42), -1.1, .95, 2, hat=False))
    K.prim("cylinder", "std", LIME(), None, loc=(.82, .55, h(.8, .5) + .20), radius=.20, depth=.44, vertices=40, bevel=.03)
    U.key(.68, (0, .4, .9))

    def anim(t, lt, u):
        st_.set(t, 1.)
        d = lerp(.02, .34, u)
        r = lerp(.10, .30, u)
        R2 = np.sqrt((XX * .46) ** 2 + (YY * .40) ** 2)
        ed = np.maximum(np.abs(XX), np.abs(YY))
        z = .56 + .05 * ns - d * np.exp(-(R2 / r) ** 4) - 1.2 * np.maximum(0, ed - .82) ** .8
        TOP.data.vertices.foreach_set("co", np.stack([XX * .46 * (1 + .1 * ns), YY * .40 * (1 + .1 * ns), np.maximum(z, -.05)], -1).astype(np.float32).ravel())
        TOP.data.update()
        PD.location, PD.scale = (0, 0, .57 - d * .92), (r * .85, r * .85, .02)
        for i, o in enumerate(DR):
            q = (lt * 1.5 + i / 3) % 1
            s = .030 * min(1, 6 * q)
            o.location, o.scale = (.34, .515, lerp(1.09, .58 - d, q * q)), (s, s, s * 1.35)
        HZ.set(t)
        TW.rotation_euler.y = 1.6 * ease(seg(u, .05, .3)) * 2
        c.set(t, talk=.5, look=(-.8, .3), L=(.20, -.05, .15), R=(-.20, -.26, .40 + .05 * math.sin(6 * lt)), lean=.1)
        cam((lerp(-.85, .25, ease(u)), lerp(-1.65, -1.05, ease(u)), lerp(1.45, 1.15, u)), (lerp(-.35, .30, ease(u)), .5, lerp(1.05, .72, ease(u))), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_umbrella(S, T):
    """Acid?! On the walls? He opens the straw parasol against the green drip; psst, psst, psst: it has holes like a sieve; he looks at us through the biggest."""
    h = room(225, .85, kind=2)
    b = U.burghi(lamp=False)
    n, m = 80, 22
    PA = K.empty("par", (0, 0, 0))
    q = random.Random(3)
    HO = [(q.uniform(0, 6.28), q.uniform(.25, .85), q.uniform(.06, .12)) for _ in range(11)] + [(-1.5, .55, .17)]
    v = [(.78 * (j / (m - 1)) * math.cos(2 * PI * i / n), .78 * (j / (m - 1)) * math.sin(2 * PI * i / n), .34 * (1 - (j / (m - 1)) ** 2) - .02 * abs(math.sin(4 * 2 * PI * i / n)) * (j / (m - 1))) for j in range(m) for i in range(n)]
    V_ = np.array(v)
    FC = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    st = K.pbr("u_psl", (.70, .47, .16), .8, bump=.6, bscale=60, col2=(.12, .30, .15), cscale=2.2)
    O_ = []
    for k in range(len(HO) + 1):                                      # one mesh for every number of holes
        F_ = [f for f in FC if all(math.hypot(V_[list(f)].mean(0)[0] - .78 * r * math.cos(a), V_[list(f)].mean(0)[1] - .78 * r * math.sin(a)) > s for a, r, s in HO[:k])]
        o = K.mesh("ps", v, F_, st, PA)
        O_.append(o)
    K.prim("cylinder", "ps", U.WALN(), PA, loc=(0, 0, -.12), radius=.016, depth=.95, vertices=20)
    AC = ACID()
    DR = [K.prim("uv_sphere", "acd", AC, None, scale=(.022, .022, .032), radius=1, segments=16, ring_count=12) for _ in range(14)]
    r_ = np.random.default_rng(3).random((14, 3))
    U.key(.68, (0, .3, 1.0))

    def anim(t, lt, u):
        k = int(min(len(HO), seg(u, .12, .80) * (len(HO) + .9)))
        for i, o in enumerate(O_):
            o.hide_render = i != k
        e_ = seg(u, .72, .82)
        bu(T, t, lt, b, .05, .45, .05, z=h(0, .4), look=(.1, lerp(.7, .1, e_)), wide=1.0 + .3 * e_, brow=1, tilt=.05 * math.sin(4 * lt), arms=(1.4, 2.35), blink=lt - 1.)
        bpy.context.view_layer.update()
        c = claw(1)
        PA.location = c + Vector((-.16, -.05, .52))
        PA.rotation_euler = (lerp(.62, 1.0, ease(e_)), -.22, .2 * lt)
        for i, o in enumerate(DR):
            f = (lt * 1.3 + r_[i, 0]) % 1
            o.location = (1.4 * (r_[i, 1] - .5) + .1, .0 + .8 * r_[i, 2], 2.5 - 1.05 * f * f - (1.2 * f * f if r_[i, 2] > .6 else 0))
        cam((lerp(.45, -.20, ease(u)), lerp(-1.80, -1.55, u), lerp(1.15, 1.25, u)), (lerp(.05, .0, u), .4, lerp(1.18, 1.22, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_snailrace(S, T):
    """Acid that eats the rock, very slowly. A race: the green drop against the snail. The starting flag falls, the snail is already over the finish line, the drop has made a dent."""
    h = room(226, .95, kind=0)
    K.prim("cube", "trk", LIME(), None, loc=(0, .55, .32), scale=(1.65, .62, .30), size=2, bevel=.05)
    z0 = .625
    for x in (-1.15, 1.10):
        for j in range(8):
            for i in range(2):
                K.prim("cube", "fin", U.INK() if (i + j) % 2 else U.CREAM(), None, loc=(x + .07 * i, .02 + .145 * j, z0 + .001), scale=(.035, .0725, .002), size=2)
    SE, st = U.snail(.62)
    AC = ACID()
    PD = K.prim("uv_sphere", "acd", AC, None, loc=(-1.0, .22, z0), scale=(.10, .10, .02), segments=36, ring_count=18)
    DR = K.prim("uv_sphere", "acd", AC, None, scale=(.03, .03, .045), radius=1, segments=18, ring_count=12)
    CS = [helmet(U.Cook((x, 1.45, .62), r, .85, i, hat=False)) for i, (x, r) in enumerate(((-.95, .2), (-.2, .1), (.55, -.1), (1.25, -.3)))]
    K.prim("cube", "trb", U.WALN(), None, loc=(.15, 1.45, .30), scale=(1.65, .18, .30), size=2, bevel=.03)
    FG = K.empty("flg", (0, 0, 0))
    K.prim("cylinder", "fg", U.WALN(), FG, loc=(0, 0, .16), radius=.009, depth=.36, vertices=12)
    K.mesh("fg", [(.0, 0, .34), (.20, .01, .30), (.20, -.01, .19), (0, 0, .17)], [(0, 1, 2, 3)], mat("u_flg", (.60, .30, .05), .8), FG)
    U.key(.68, (0, .5, .7))

    def anim(t, lt, u):
        x = lerp(-.95, 1.25, ease(seg(u, .06, .92)))
        SE.location, SE.rotation_euler = (x, .72, z0), (0, 0, 0)
        st(t * 2, .6)
        q = (lt * 1.4) % 1
        DR.location = (-1.0, .22, lerp(1.9, z0, q * q))
        s = .10 + .03 * u
        PD.scale = (s, s, .015 + .008 * math.sin(PI * q))
        for i, c in enumerate(CS):
            up = .15 * abs(math.sin(8 * lt + i))
            c.set(t + i, talk=abs(math.sin(7 * lt + i)), look=(lerp(-.8, .8, u), -.1), L=(.21, -.04, .36 + up), R=(-.21, -.04, .36 + up), hop=abs(math.sin(8 * lt + i)))
        bpy.context.view_layer.update()
        FG.location = CS[0].E.matrix_world @ Vector((-.21, -.04, .34))
        FG.rotation_euler = (0, -1.2 + .6 * math.sin(7 * lt), 0)
        cam((lerp(-1.05, .75, ease(u)), lerp(-1.25, -1.35, u), lerp(1.05, 1.15, u)), (lerp(-.70, .55, ease(u)), .6, .78), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_widen(S, T):
    """And so the cave grows wider. A cut through the rock: a bubble as big as a cupboard; the cooks hammer, the moons fly; it becomes a room, a hall, a hall with side rooms."""
    n, m = 150, 100
    X_, Z_ = np.meshgrid(np.linspace(-2.5, 2.5, n), np.linspace(-1.6, 1.7, m))
    ns = np.array([K.fbm(x * 1.3, 2., z * 1.3, 4) for x, z in zip(X_.ravel(), Z_.ravel())]).reshape(X_.shape)
    n2 = np.array([K.fbm(x * 3.2, 6., z * 3.2, 3) for x, z in zip(X_.ravel(), Z_.ravel())]).reshape(X_.shape)
    o = K.mesh("cut", [(x, 0, z) for x, z in zip(X_.ravel(), Z_.ravel())], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .85, 1.2, 7), None)
    base = np.array([[.50, .36, .15]]) * (1 + .35 * ns.ravel()[:, None] + .22 * np.sin(9 * Z_ + 2.5 * ns).ravel()[:, None])
    U.paint(o, np.clip(base, .02, 1))
    K.world((.030, .022, .010), .8)
    K.light("AREA", (-1.8, -2.8, 2.2), 120, (1, .78, .46), 1.0, (0, 0, 0)).visible_glossy = False
    K.light("AREA", (2.2, -2.2, .4), 60, (.55, .95, .62), 1.0, (0, 0, 0)).visible_glossy = False
    LI = K.light("POINT", (0, .35, .1), 20, (1, .62, .20), .10)
    L2 = [K.light("POINT", (x, .30, z), 0, c, .08) for x, z, c in ((-1.45, .35, (.60, 1, .30)), (1.5, -.15, (1, .50, .16)), (.35, 1.0, (.9, 1, .4)))]
    CS = [helmet(U.Cook((0, 0, 0), 0, .42, i, hat=False)) for i in range(5)]

    def anim(t, lt, u):
        k = ease(seg(u, .04, .90))
        a, c = lerp(.38, 1.05, k), lerp(.30, .68, k)
        d = np.hypot(X_ / a, (Z_ + .10) / c)
        for i, (x, z, r) in enumerate(((-1.45, .30, .48), (1.5, -.20, .44), (.35, 1.02, .36))):
            f = max(.02, r * ease(seg(u, .35 + .14 * i, .75 + .08 * i)))
            d = np.minimum(d, np.hypot((X_ - x) / f, (Z_ - z) / (f * .8)))
            L2[i].data.energy = 9 * (f / r) ** 3
        d = d + .13 * n2
        y = -.10 * ns + np.where(d < 1, 1.0 * np.sqrt(np.maximum(0, 1 - np.minimum(d, 1) ** 5)) * (.55 + .45 * k), 0)
        o.data.vertices.foreach_set("co", np.stack([X_, y, Z_], -1).astype(np.float32).ravel())
        o.data.update()
        LI.data.energy = lerp(10, 26, k)
        for i, c_ in enumerate(CS):
            x = (i - 2) * .36 * a
            fl = -.10 - c * math.sqrt(max(0, 1 - (x / a) ** 2)) * .92
            c_.z0 = fl
            c_.E.location = (x, .12, fl)
            c_.set(t + i, talk=.5, look=(.6 * math.sin(2 * lt + i), .3), L=(.20, -.1, .24 + .16 * math.sin(9 * lt + i)), R=(-.20, -.1, .24 - .16 * math.sin(9 * lt + i)), hop=.5 * abs(math.sin(6 * lt + i)))
        cam((lerp(-.35, .25, ease(u)), lerp(-1.65, -3.0, ease(u)), lerp(-.05, .25, u)), (0, 0, lerp(-.12, .08, u)), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_eat(S, T):
    """So they eat the house... while they are in it? Cooks in a row at the wall, forks in the stone, round cheeks; crunch; through the hole looks Burghi."""
    h = room(227, .95, kind=3)
    n, m = 120, 70
    X_, Z_ = np.meshgrid(np.linspace(-1.7, 1.7, n), np.linspace(-.05, 1.75, m))
    ns = np.array([K.fbm(x * 1.6, 3., z * 1.6, 4) for x, z in zip(X_.ravel(), Z_.ravel())]).reshape(X_.shape)
    d = np.minimum(np.hypot((X_ - .10) / .44, (Z_ - 1.12) / .46), 9) + .10 * ns
    F_ = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1) if min(d[j, i], d[j + 1, i + 1]) > 1]
    bite = sum(np.exp(-(np.hypot(X_ - x, Z_ - z) / .17) ** 4) for x, z in ((-1.1, .52), (-.62, .42), (.75, .50), (1.25, .46), (-.95, .80), (1.0, .78)))
    Y_ = .95 + .10 * ns + .16 * np.minimum(1, bite)
    K.mesh("wll", [(x, y, z) for x, y, z in zip(X_.ravel(), Y_.ravel(), Z_.ravel())], F_, LIME(), None).modifiers.new("s", "SOLIDIFY").thickness = -.16
    b = U.burghi(lamp=False)
    CS = [helmet(U.Cook((x, .55, h(x, .5)), r, .95, i, hat=False)) for i, (x, r) in enumerate(((-1.12, .75), (-.55, .5), (.72, -.5), (1.25, -.8)))]
    FK, CH = [], []
    for i in range(4):
        E = K.empty("fk", (0, 0, 0))
        K.tube("fk", [(0, 0, -.10), (0, 0, .08)], .009, U.BRASS(), E)
        for x in (-.024, 0, .024):
            K.tube("fk", [(0, 0, .08), (x, 0, .10), (x, 0, .17)], .005, U.BRASS(), E)
        FK.append(E)
        CH.append(K.prim("ico_sphere", "crm", LIME(), None, radius=.055, subdivisions=2))
    n_ = 60
    D_ = W.Dots(n_, (.66, .54, .30), .0, "u_crb")
    r_ = np.random.default_rng(3).random((n_, 4))
    U.key(.68, (0, .4, .9))

    def anim(t, lt, u):
        bu(T, t, lt, b, .10, 1.45, 0, z=h(0, 1.4) + .10, look=(.7 * math.sin(3 * lt), -.6), wide=1.2, brow=1, tilt=.06 * math.sin(3 * lt), nod=.08, arms=(1.1, 1.1), blink=lt - 1.2)
        for i, c in enumerate(CS):
            q = (lt * 1.3 + .27 * i) % 1
            g = ease(seg(q, .15, .60))
            H = (-.10 * g - .22 * (1 - g), lerp(-.14, -.22, g), lerp(.30, .20, g))
            c.set(t + i, talk=.9 * abs(math.sin(12 * lt)) if q > .6 else g, look=(.5, .2), L=(.19, -.12, .16), R=H, lean=.04)
            bpy.context.view_layer.update()
            FK[i].location = c.E.matrix_world @ Vector(H)
            FK[i].rotation_euler = (-.35, .5 * g, 0)
            CH[i].location = FK[i].matrix_basis @ Vector((0, 0, .18)) if hasattr(FK[i], "matrix_basis") else FK[i].location
            CH[i].scale = (max(.001, 1 - seg(q, .55, .65)),) * 3
        q = (lt * .9 + r_[:, 0]) % 1
        x = np.array([-1.12, -.55, .72, 1.25])[(r_[:, 1] * 4).astype(int)] + .2 * (r_[:, 2] - .5)
        D_.set(np.column_stack([x, .36 - .1 * r_[:, 3], .30 - .32 * q * q]), (.005 + .010 * r_[:, 3]) * (q < .95) + 1e-6)
        cam((lerp(-.75, .40, ease(u)), lerp(-1.55, -1.35, u), lerp(.85, 1.0, u)), (lerp(-.12, .08, u), .6, lerp(.68, .78, u)), 20, roll=lerp(-.05, .06, u))
        return {}
    return anim


def layercake(seed=1, hole=None, w=3.4, d=2.4, h=2.3):
    """A block of cake, cut open at the front: sponge, cream, apricot. hole(k) opens the room in it. Returns set(k)."""
    n, m = 130, 90
    X_, Z_ = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(0, h, m))
    ns = np.array([K.fbm(x * 4, 2., z * 4 + seed, 4) for x, z in zip(X_.ravel(), Z_.ravel())]).reshape(X_.shape)
    o = K.mesh("cke", [(x, 0, z) for x, z in zip(X_.ravel(), Z_.ravel())], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cke", .85, 1.6, 26), None)
    C_ = np.zeros((n * m, 3))
    z = (Z_ + .02 * ns).ravel()
    sp, cr, ap = np.array((.66, .40, .12)), np.array((.86, .78, .56)), np.array((.78, .30, .03))
    for i in range(n * m):
        f = (z[i] / h * 5) % 1
        C_[i] = cr if f > .84 or z[i] > h * .975 else ap if f > .76 else sp * (1 + .45 * ns.ravel()[i])
    U.paint(o, np.clip(C_, .02, 1))
    ic = K.pbr("u_icg", (.86, .78, .56), .35, coat=.8, sss=.3)
    K.prim("cube", "ck", ic, None, loc=(0, d / 2 + .02, h + .03), scale=(w / 2 + .04, d / 2 + .05, .07), size=2, bevel=.06)
    q = random.Random(seed)
    for i in range(15):                                              # the icing runs down
        x = lerp(-w / 2, w / 2, i / 14)
        l = q.uniform(.10, .38)
        K.tube("ck", [(x, -.05, h + .05), (x, -.085, h - .05), (x, -.075, h - l)], .075, ic, None, [1, .9, .75])
    for q_ in (-1, 1):
        K.prim("cube", "ck", K.pbr("u_spn", tuple(sp), .9, bump=1.2, bscale=30), None, loc=(q_ * w / 2, d / 2, h / 2), scale=(.03, d / 2, h / 2), size=2)

    def set(k):
        a, c = lerp(.88, 1.38, k), lerp(.98, 1.06, k)
        dd = np.maximum(np.abs(X_) / a, np.abs(Z_ - (.12 + c * .86)) / (c * .92)) * .6 + .4 * np.hypot(X_ / a, (Z_ - (.12 + c * .86)) / (c * .95)) + .05 * ns
        y = np.where(dd < 1, 1.9 * np.sqrt(np.maximum(0, 1 - np.minimum(dd, 1) ** 9)), 0) + .03 * ns
        o.data.vertices.foreach_set("co", np.stack([X_, y, Z_], -1).astype(np.float32).ravel())
        o.data.update()
    return set


def s_cake(S, T):
    """As if you were eating a cake... A whole house of cake: sponge, cream, apricot; in the middle a small room with an armchair; in it Burghi with a spoon as big as a shovel."""
    A.air("noon24", .75)
    H_.gradient((0, 26, -9), (50, 34), [(0, (.10, .20, .10)), (.27, (.62, .56, .20)), (.45, (.20, .46, .30)), (1, (.02, .20, .20))], 1.)
    K.prim("cylinder", "plt", K.pbr("u_plt", (.72, .62, .40), .10, coat=1.), None, loc=(0, 1.2, -.08), radius=2.9, depth=.14, vertices=120, bevel=.06)
    K.prim("cube", "tbl", U.WALN(), None, loc=(0, 3, -.40), scale=(14, 9, .25), size=2)
    st = layercake(3)
    b = U.burghi(lamp=False)
    SPN = K.empty("spn", (0, 0, 0))
    K.tube("sp", [(0, 0, -.35), (0, 0, .15), (0, .02, .32)], .020, U.BRASS(), SPN)
    K.prim("uv_sphere", "sp", U.BRASS(), SPN, loc=(0, .03, .45), scale=(.105, .035, .15), segments=36, ring_count=22)
    LP = K.light("POINT", (.0, .8, 1.5), 26, (1, .78, .42), .15)
    ch = K.pbr("u_chy", (.55, .06, .010), .12, coat=1., sss=.2)
    for i, x in enumerate((-1.3, -.45, .45, 1.3)):
        K.prim("uv_sphere", "chy", ch, None, loc=(x, .55, 2.62), radius=.17, segments=44, ring_count=28)
        K.tube("chy", [(x, .55, 2.75), (x + .05, .55, 2.95), (x + .16, .55, 3.08)], .010, U.WALN(), None)
    U.key(.55, (0, .3, 1.2))

    def anim(t, lt, u):
        st(.06 * u)
        s = math.sin(5 * lt)
        bu(T, t, lt, b, .05, .85, .05, z=.14, look=(.5 * s, .1), wide=.8, brow=.8, tilt=.05 * s, arms=(1.3, 2.0 + .35 * s), blink=lt - .8)
        bpy.context.view_layer.update()
        SPN.location = claw(1) + Vector((.02, -.05, .12))
        SPN.rotation_euler = (.1, .5 + .5 * s, 0)
        cam((lerp(-1.3, .55, ease(u)), lerp(-3.4, -2.35, ease(u)), lerp(2.0, 1.45, u)), (0, .4, lerp(1.35, 1.12, u)), 23, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_cakeroom(S, T):
    """...and your room gets wider. He eats left, he eats right, the walls go apart, his belly too; the lamp hangs higher and higher."""
    A.air("noon24", .6)
    K.prim("cube", "tbl", U.WALN(), None, loc=(0, 3, -.22), scale=(14, 9, .20), size=2)
    st = layercake(3)
    b = U.burghi(lamp=False)
    BL = bpy.data.objects["b_body"]
    LP = K.light("POINT", (.0, .6, 1.5), 26, (1, .78, .42), .15)
    LM = K.empty("lam", (0, 1.0, 1.6))
    V.lathe("lm", [(.03, .16), (.05, .14), (.20, .0), (.19, -.01), (.04, .12)], U.COPPER(), LM, n=50)
    K.prim("uv_sphere", "lm", X.AMB(3.), LM, loc=(0, 0, .02), radius=.055, segments=24, ring_count=16)
    CR = K.tube("lm", [(0, 0, .15), (0, 0, .8), (0, 0, 1.6)], .006, U.INK(), LM)
    n = 90
    D_ = W.Dots(n, (.78, .50, .18), .0, "u_ckc")
    r_ = np.random.default_rng(3).random((n, 4))
    U.key(.55, (0, .3, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .85))
        st(k)
        s = math.sin(6.5 * lt)
        x = .55 * k * math.sin(3.2 * lt)
        bu(T, t, lt, b, x, .65, .5 * math.sin(3.2 * lt), z=.14, look=(.7 * s, .1), wide=.9, brow=.9, tilt=.10 * s, arms=(1.7 + .6 * s, 1.7 - .6 * s), blink=9)
        BL.scale = (1 + .32 * k, 1 + .28 * k, 1 + .06 * k) if len(BL.children) == 0 else BL.scale
        LM.location = (.05 * math.sin(2 * lt), 1.25, lerp(1.35, 1.80, k))
        LP.location = (0, .55, lerp(1.4, 1.75, k))
        q = (lt * 1.2 + r_[:, 0]) % 1
        sg = np.where(r_[:, 1] > .5, 1, -1)
        D_.set(np.column_stack([sg * lerp(.62, 1.25, k) - sg * .6 * q * r_[:, 2], .3 + .7 * r_[:, 3], .5 + 1.0 * r_[:, 2] + .5 * q - 1.6 * q * q]), (.008 + .020 * r_[:, 3]) * (u < .9) + 1e-6)
        cam((lerp(.40, -.30, ease(u)), lerp(-1.75, -2.35, ease(u)), lerp(1.05, 1.2, u)), (0, .5, lerp(.98, 1.08, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_rooms(S, T):
    """New rooms, for free! From a cardboard model of the cave pop new rooms like popcorn: plop, plop, plop, each with a little lamp; Burghi conducts with a key."""
    h = room(228, .8, kind=0)
    b = U.burghi(lamp=False)
    K.prim("cylinder", "tbm", U.WALN(), None, loc=(-.55, .25, .52), radius=.62, depth=.05, vertices=80, bevel=.015)
    K.prim("cylinder", "tbm", U.WALN(), None, loc=(-.55, .25, .26), radius=.06, depth=.5, vertices=30)
    q = random.Random(8)
    cs = [K.pbr("u_rm%d" % i, c, .75, bump=.3, bscale=20) for i, c in enumerate(((.62, .42, .16), (.14, .36, .20), (.62, .24, .05), (.74, .60, .30)))]
    P = [(0, 0, 0, .19)]
    while len(P) < 15:
        a = q.choice(P)
        d, e_ = q.uniform(0, 6.28), q.choice((0, 0, .9))
        p = (a[0] + .27 * math.cos(d), a[1] + .20 * math.sin(d), a[2] + .24 * e_)
        if abs(p[0]) < .50 and abs(p[1]) < .30 and p[2] < .62 and all(math.dist(p, b_[:3]) > .19 for b_ in P):
            P.append((*p, q.uniform(.10, .15)))
    P.sort(key=lambda p: p[2] * 1.4 + math.hypot(p[0], p[1]))
    O_ = []
    for i, (x, y, z_, r) in enumerate(P):
        E = K.empty("rm", (-.55 + x, .25 + y, .56 + z_))
        V.lathe("rm", [(0, 0), (r, 0), (r * 1.02, .02), (r * .98, r * .8), (r * .6, r * 1.35), (0, r * 1.5)], cs[i % 4], E, n=40)
        K.prim("uv_sphere", "rm", X.AMB(3.), E, loc=(0, -r * .92, r * .55), scale=(r * .34, r * .14, r * .36), segments=22, ring_count=14)
        O_.append(E)
    U.key(.68, (0, .3, 1.0))

    def anim(t, lt, u):
        for i, E in enumerate(O_):
            g = seg(u, .02 + .058 * i, .08 + .058 * i)
            s = g * (1 + .5 * math.sin(PI * g))
            E.scale = (max(.001, s),) * 3
        s = math.sin(9 * lt)
        bu(T, t, lt, b, .55, .45, -.55, z=h(.5, .4) + .04 * abs(s), look=(-.7, -.2), wide=.95, brow=1, tilt=.07 * s, arms=(2.0 + .5 * s, 1.9 - .5 * s), blink=9)
        cam((lerp(-.85, .10, ease(u)), lerp(-1.55, -1.70, u), lerp(1.05, 1.25, u)), (lerp(-.35, -.02, u), .3, lerp(.82, .95, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_rich(S, T):
    """Ziad, I am going to be rich! He lies on a mountain of keys and coins, sunglasses of copper on, throws keys in the air; they rain."""
    h = room(229, .95, kind=3)
    b = U.burghi(lamp=False)
    HD = bpy.data.objects["b_head"]
    for q in (-1, 1):
        K.prim("cylinder", "sgl", K.pbr("u_sgl", (.03, .02, .01), .06, coat=1.), HD, loc=(q * .125, -.315, .205), rot=(PI / 2, 0, 0), radius=.105, depth=.012, vertices=40, bevel=.004)
        K.prim("torus", "sgl", U.BRASS(), HD, loc=(q * .125, -.317, .205), rot=(PI / 2, 0, 0), major_radius=.105, minor_radius=.012, major_segments=40)
    K.prim("cylinder", "sgl", U.BRASS(), HD, loc=(0, -.32, .22), rot=(0, PI / 2, 0), radius=.010, depth=.06, vertices=14)
    gd = K.pbr("u_cng", (.80, .50, .09), .22, .55, coat=1.)
    q = random.Random(4)
    for i in range(420):
        r, a = 1.25 * math.sqrt(q.random()), q.uniform(0, 6.283)
        z_ = .62 * (1 - (r / 1.3) ** 1.5) + q.uniform(-.02, .03)
        K.prim("cylinder", "cn", gd if i % 4 else U.COPPER(), None, loc=(r * math.cos(a), .75 + .75 * r * math.sin(a), max(.02, z_)), rot=(q.uniform(-.7, .7), q.uniform(-.7, .7), a), radius=.075, depth=.016, vertices=22)
    KY = []
    for i in range(26):
        E = K.empty("ky", (0, 0, 0))
        K.prim("torus", "ky", gd, E, loc=(0, 0, .055), rot=(PI / 2, 0, 0), major_radius=.034, minor_radius=.010, major_segments=22)
        K.prim("cylinder", "ky", gd, E, loc=(0, 0, -.03), radius=.009, depth=.12, vertices=10)
        K.prim("cube", "ky", gd, E, loc=(.02, 0, -.075), scale=(.018, .005, .012), size=2)
        KY.append((E, q.uniform(-1.1, 1.1), q.uniform(.1, 1.0), q.random(), q.uniform(3, 9)))
    U.key(.72, (0, .4, 1.0))

    def anim(t, lt, u):
        s = math.sin(5 * lt)
        bu(T, t, lt, b, .0, .72, .15 * math.sin(1.4 * lt), z=.50 + .03 * abs(s), look=(0, .2), wide=.8, brow=1, tilt=.12 * math.sin(2.2 * lt), nod=-.10, arms=(2.3 + .4 * s, 2.3 - .4 * s), blink=9)
        for E, x, y, p, w_ in KY:
            f = (lt * .75 + p) % 1
            E.location = (x, y, 2.6 - 2.5 * f * f - .2 * f)
            E.rotation_euler = (w_ * lt, .7 * w_ * lt, p * 6)
        cam((lerp(.70, -.45, ease(u)), lerp(-1.70, -1.50, u), lerp(.95, 1.25, u)), (0, .6, lerp(1.05, 1.18, u)), 20, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_age(S, T):
    """How old are you? Ziad, arms folded behind him, one eyebrow up; between the two faces a small coin still spins and falls."""
    h = room(230, .8, kind=1)
    z, b = U.ziad(), U.burghi(lamp=False)
    CN = K.prim("cylinder", "cn", K.pbr("u_cng", (.80, .50, .09), .22, .55, coat=1.), None, radius=.05, depth=.010, vertices=36, bevel=.002)
    U.key(.65, (0, .4, 1.3))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.36, .55, h(-.3, .5)), (0, 0, .30)
        k = ease(seg(u, .15, .40))
        zi(T, t, z, None, (-.10, -.42, lerp(1.0, 1.22, k), -.2, .5), 1, yaw=.35, pitch=.08, tilt=.08, brows=lerp(.2, .9, k), lids=-.15, blink=lt - .7)
        bu(T, t, lt, b, .58, .62, -.65, z=h(.5, .6), look=(-.6, .35), wide=.8, brow=.6, tilt=.05, arms=(1.5, 1.5), blink=lt - 1.)
        f = seg(u, .0, .8)
        CN.location = (.12, .05, 1.95 - 1.7 * f * f)
        CN.rotation_euler = (14 * lt, .4, 9 * lt)
        cam((lerp(.35, -.10, ease(u)), lerp(-1.35, -1.10, u), lerp(1.45, 1.50, u)), (lerp(.02, -.06, u), .4, lerp(1.35, 1.42, u)), 24, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_why(S, T):
    """Why do you ask? He counts his birthdays on the claws, looks left, looks right, whispers behind his hat; one cook at his foot holds up a cake with three candles."""
    h = room(231, .85, kind=2)
    b = U.burghi(lamp=False)
    c = helmet(U.Cook((-.62, -.05, h(-.6, 0)), .35, 1.1, 0, hat=False))
    CK = K.empty("ckk", (0, 0, 0))
    K.prim("cylinder", "ck", K.pbr("u_icg", (.86, .78, .56), .35, coat=.8, sss=.3), CK, radius=.11, depth=.09, vertices=44, bevel=.02)
    K.prim("cylinder", "ck", K.pbr("u_spn", (.66, .40, .12), .9), CK, loc=(0, 0, -.04), radius=.112, depth=.03, vertices=44)
    FL = []
    for i in range(3):
        a = 2.094 * i
        K.prim("cylinder", "ck", mat("u_cdl", (.16, .40, .22), .5), CK, loc=(.055 * math.cos(a), .055 * math.sin(a), .075), radius=.009, depth=.07, vertices=14)
        FL.append((U.flame(K.empty("cf", (.055 * math.cos(a), .055 * math.sin(a), .11), CK), .22), a))
    LF = K.light("POINT", (0, 0, 0), 3, (1, .60, .20), .05)
    U.key(.68, (0, .3, 1.0))

    def anim(t, lt, u):
        up = .03 * math.sin(6 * lt)
        c.set(t, talk=.3, look=(.6, .7), L=(.16, -.16, .52 + up), R=(-.16, -.16, .52 + up), hop=.3 * abs(math.sin(5 * lt)))
        bpy.context.view_layer.update()
        CK.location = c.E.matrix_world @ Vector((0, -.16, .60 + up))
        LF.location = CK.location + Vector((0, -.05, .22))
        for f, a in FL:
            f(1., t + a)
        bu(T, t, lt, b, .18, .42, -.25, z=h(.1, .4), look=(.75 * math.sin(3.2 * lt), .1), wide=.7, brow=.5, tilt=.08, arms=(1.35, 2.2), blink=lt - .7)
        cam((lerp(-.45, .20, ease(u)), lerp(-1.65, -1.45, u), lerp(.95, 1.15, u)), (lerp(-.10, .05, u), .3, lerp(.88, 1.0, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_thousand(S, T):
    """Because the next room will need a thousand years. A birthday cake as big as a hill, storey upon storey, a thousand burning candles; at the bottom Burghi draws breath to blow."""
    K.world((.030, .020, .008), .8)
    K.prim("cylinder", "flo", mat("u_flr", (.22, .13, .045), .5, bump=.5, bscale=6, coat=.4), None, loc=(0, 2.6, -.05), radius=14, depth=.1, vertices=90)
    ic = K.pbr("u_icg", (.86, .78, .56), .35, coat=.8, sss=.3)
    R_ = ((2.10, .0, .62), (1.62, .62, .58), (1.18, 1.20, .54), (.74, 1.74, .50), (.36, 2.24, .42))
    P = []
    for r, z_, hh in R_:
        V.lathe("ck", [(0, 0), (r, 0), (r + .02, .03), (r, .06), (r, hh - .05), (r - .05, hh), (0, hh)], K.pbr("u_spn", (.66, .40, .12), .9, bump=.8, bscale=26), K.empty("tr", (0, 2.6, z_)), n=110)
        V.lathe("ck", [(r + .035, hh * .55), (r + .045, hh * .8), (r + .02, hh + .015), (r - .06, hh + .03), (0, hh + .03)], ic, K.empty("tr", (0, 2.6, z_)), n=160, wave=.05)
        for rr in (r - .10, r - .22, r - .34):
            if rr > .05:
                n = int(2 * PI * rr / .085)
                P += [(rr * math.cos(2 * PI * i / n), 2.6 + rr * math.sin(2 * PI * i / n), z_ + hh + .03) for i in range(n)]
    P = np.array(P)
    n = len(P)
    cs = [mat("u_cd%d" % i, c, .5) for i, c in enumerate(((.14, .42, .22), (.80, .50, .10), (.72, .24, .05)))]
    V_, F_, M_ = [], [], []
    for j, p in enumerate(P):
        a = len(V_)
        for i in range(6):
            q = 1.0472 * i
            V_ += [(p[0] + .013 * math.cos(q), p[1] + .013 * math.sin(q), p[2]), (p[0] + .013 * math.cos(q), p[1] + .013 * math.sin(q), p[2] + .12)]
        F_ += [(a + 2 * i, a + 2 * ((i + 1) % 6), a + 2 * ((i + 1) % 6) + 1, a + 2 * i + 1) for i in range(6)] + [tuple(a + 2 * i + 1 for i in range(6))]
        M_ += [j % 3] * 7
    o = K.mesh("cds", V_, F_, cs[0], None, smooth=False)
    for m in cs[1:]:
        o.data.materials.append(m)
    o.data.polygons.foreach_set("material_index", M_)
    FL = W.Dots(n, (1, .55, .12), 5., "u_fls")
    F2 = W.Dots(n, (1, .78, .30), 7., "u_fl2")
    r_ = np.random.default_rng(3).random(n) * 6.28
    for z_, e_ in ((.9, 90), (1.6, 70), (2.8, 60)):
        K.light("POINT", (0, .2, z_ + .3), e_, (1, .60, .22), .5).visible_glossy = False
    b = U.burghi(lamp=False)
    K.light("AREA", (-1.4, -2.4, 1.6), 26, (1, .80, .50), .6, (0, -.3, .9)).visible_glossy = False

    def anim(t, lt, u):
        w_ = .012 * np.sin(7 * t + r_)
        FL.set(P + np.column_stack([w_, 0 * w_, np.full(n, .150)]), .021 + .004 * np.sin(13 * t + r_))
        F2.set(P + np.column_stack([1.6 * w_, 0 * w_, np.full(n, .182)]), .011 + .003 * np.sin(11 * t + r_))
        k = ease(seg(u, .55, .85))
        bu(T, t, lt, b, -.35, -.55, lerp(.2, PI - .5, ease(seg(u, .15, .45))), z=0, look=(0, .8), wide=1.2, brow=1, tilt=.03 * math.sin(6 * lt), nod=-.18 * k, arms=(1.4 + .5 * k, 1.4 + .5 * k), blink=lt - .6)
        cam((lerp(-.9, .7, ease(u)), lerp(-1.95, -3.0, ease(u)), lerp(.75, 1.25, u)), (lerp(-.2, .0, u), 1.4, lerp(1.15, 1.42, u)), 19, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_wait(S, T):
    """I will wait in the corridor. He sits on a chair, hands folded; the lamp flickers through the years: a web from hat to wall, a beard of lime, a drip stone on his hat; the same snail passes for the third time."""
    h = U.hall((3.8, 5.0, 3.0), (0, 1.8), seed=232, kind=1, k=.85, doors=((0, 1.2, 1.2),), puddles=0, stones=3)
    b = U.burghi(lamp=False)
    HD = bpy.data.objects["b_head"]
    w = U.WALN()
    CH = K.empty("chr", (.15, .85, h(.1, .8)))
    for x in (-.20, .20):
        K.prim("cylinder", "ch", w, CH, loc=(x, .30, .72), radius=.020, depth=1.35, vertices=16)
        K.prim("cylinder", "ch", w, CH, loc=(x, -.10, .20), radius=.020, depth=.40, vertices=16)
    for z_ in (.95, 1.12, 1.29):
        K.prim("cube", "ch", w, CH, loc=(0, .30, z_), scale=(.20, .012, .034), size=2, bevel=.008)
    K.prim("cube", "ch", w, CH, loc=(0, .10, .40), scale=(.23, .22, .022), size=2, bevel=.012)
    lm = K.pbr("u_stl", (.70, .56, .30), .4, bump=.5, bscale=9, coat=.7)
    BD = [K.tube("brd", [(x, -.27, .10 - .02 * abs(x) * 10), (x * 1.05, -.30, -.10), (x * .9, -.29, -.30 + 1.6 * abs(x))], .030, lm, HD, [1, .9, .2]) for x in (-.15, -.10, -.05, 0, .05, .10, .15)]
    SG = K.empty("stg", (0, -.02, .575), HD)
    V.lathe("stg", [(.12, 0), (.07, .06), (.045, .22), (.03, .42), (0, .48)], lm, SG, n=36)
    WB = U.web((-.62, .95, h(0, .9) + 1.15), .62, 11, 8, None, 5, .35, drops=30)
    SE, st = U.snail(.42)
    LL = K.light("AREA", (-.9, -1.4, 2.0), 50, (1, .80, .48), .6, (.1, .6, 1.0))
    LL.visible_glossy = False
    U.key(.40, (0, .5, 1.0))

    def anim(t, lt, u):
        k = seg(u, .22, .95)
        fl = 1 - .55 * max(0, math.sin(PI * ((u * 9) % 1))) ** 6 * (u > .2)
        LL.data.energy = 50 * fl
        bu(T, t, lt, b, .15, .80, .05, z=h(.1, .8) + .10, look=(.5 * math.sin(1.6 * lt), .1), wide=lerp(.9, .3, k), brow=lerp(.7, -.1, k), tilt=lerp(.0, .16, k), arms=(1.15, 1.15), blink=lt - .8)
        for i, o in enumerate(BD):
            g = ease(seg(k, .10, .85))
            o.data.bevel_factor_end = max(.001, g)
            o.hide_render = g <= 0
        s = ease(seg(k, .2, 1.))
        SG.scale = (.4 + .6 * s, .4 + .6 * s, max(.001, s))
        for o in (WB if isinstance(WB, (list, tuple)) else [WB]):
            if hasattr(o, "scale"):
                s = ease(seg(k, .05, .55))
                o.scale = (max(.001, s),) * 3
        f = (u * 3.0) % 1
        SE.location, SE.rotation_euler = (lerp(-1.6, 1.7, f), .30, h(0, .3) + .02), (0, 0, 0)
        st(t * 3)
        cam((lerp(-.60, .35, ease(u)), lerp(-1.70, -1.40, u), lerp(1.0, 1.15, u)), (lerp(.05, .12, u), .6, lerp(.92, 1.02, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_grains(S, T):
    """The hourglass. The last grains slide through the neck, five, four, three; behind the glass, bent and huge, two faces; the last one hangs, thinks about it, falls."""
    h = room(233, .6, kind=0)
    HG = U.Glass((0, -.25, .62), 1.)
    HG.set(.97)
    K.prim("cylinder", "std", LIME(), None, loc=(0, -.25, .30), radius=.34, depth=.62, vertices=70, bevel=.05)
    z, b = U.ziad(), U.burghi(lamp=False)
    G_ = [K.prim("ico_sphere", "grn", K.pbr("u_grn", (.80, .48, .08), .5, emit=(1, .55, .08), es=.6), None, radius=.012, subdivisions=2) for _ in range(6)]
    U.key(.60, (0, .2, 1.1))
    LB = K.light("AREA", (.2, 1.0, 1.9), 40, (1, .72, .36), .6, (0, -.2, 1.0))
    LB.visible_glossy = False

    def anim(t, lt, u):
        HG.set(lerp(.955, 1., seg(u, 0, .6)))
        for i, o in enumerate(G_):
            q = seg(u, .06 + .11 * i + (.12 if i == 5 else 0), .20 + .11 * i + (.12 if i == 5 else 0))
            o.location = (.003 * math.sin(9 * i), -.25, .62 + lerp(.52, .12, q * q))
            o.hide_render = q >= 1
        z.location, z.rotation_euler = (-.48, .70, h(-.4, .7) - .12), (.10, 0, .5)
        zi(T, t, z, None, None, 1, yaw=.2, pitch=.12, brows=.9, lids=.25, blink=9)
        bu(T, t, lt, b, .52, .60, -.6, z=h(.5, .6), look=(-.6, -.1), wide=1.25, brow=1, tilt=.02 * math.sin(40 * lt), arms=(1.2, 1.2), blink=9)
        cam((lerp(-.30, .15, ease(u)), lerp(-1.75, -1.10, ease(u)), lerp(1.25, 1.12, u)), (0, -.1, lerp(1.10, 1.08, u)), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_out(S, T):
    """You will not wait. The air is finished! On Ziad's chest the round dial jumps into the red; he pulls the mask up, grabs Burghi's claw and tears him out of the picture; the chair falls."""
    h = room(234, .85, kind=1)
    z, b = U.ziad(mask=True), U.burghi(lamp=False)
    DI = K.empty("dia", (0, 0, 0))
    V.lathe("di", [(0, .0), (.105, .0), (.118, .012), (.118, .045), (.098, .050), (.095, .03), (0, .03)], U.BRASS(), DI, n=60).rotation_euler.x = PI / 2
    K.prim("cylinder", "di", K.pbr("u_brd", (.70, .60, .36), .7), DI, loc=(0, -.034, 0), rot=(PI / 2, 0, 0), radius=.094, depth=.006, vertices=50)
    for i in range(9):
        a = -2.2 + .55 * i
        K.prim("cube", "di", U.INK() if i < 7 else mat("u_mhd", (.55, .11, .025), .6), DI, loc=(.076 * math.sin(a), -.040, .076 * math.cos(a)), rot=(0, a, 0), scale=(.005, .002, .014), size=2)
    ND = K.empty("nd", (0, -.043, 0), DI)
    K.prim("cube", "di", U.RUST(), ND, loc=(0, 0, .032), scale=(.006, .003, .040), size=2)
    LR = K.light("POINT", (0, 0, 0), 0, (1, .30, .06), .08)
    LR.visible_glossy = False
    U.key(.62, (0, .4, 1.2))

    def anim(t, lt, u):
        g = ease(seg(u, .62, 1.))
        z.location, z.rotation_euler = (-.32 - 1.9 * g, .50, h(-.3, .5)), (.05 * (g > 0), 0, lerp(.35, -.9, ease(seg(u, .55, .75))))
        zi(T, t, z, (.42, -.30, 1.12, -.2, .5), (-.22, -.34, 1.18, -.2, .5), 1, yaw=.25 * (1 - g), pitch=.06, brows=1., lids=.2, blink=9)
        bu(T, t, lt, b, .52 - 1.9 * g, .58, -.75 + .5 * g, z=h(.5, .5) + .06 * g, look=(-.6, .2), wide=1.3, brow=1, tilt=-.35 * g + .03 * math.sin(30 * lt), arms=(1.9, 1.4 + .9 * g), blink=9)
        p = z.matrix_world @ Vector((.02, -.26, 1.17))
        DI.location, DI.rotation_euler = p, (0, 0, z.rotation_euler.z)
        k = ease(seg(u, .05, .30))
        ND.rotation_euler.y = lerp(-1.4, 2.0, k) + .10 * math.sin(40 * lt) * k
        LR.location, LR.data.energy = p + Vector((0, -.25, .05)), 7 * k * (.5 + .5 * math.sin(14 * lt))
        cam((lerp(-.05, .15, ease(u)), lerp(-1.0, -1.65, ease(u)), lerp(1.28, 1.35, u)), (lerp(-.22, .0, u), .3, lerp(1.22, 1.15, u)), 24, roll=lerp(-.05, .08, u) + .01 * math.sin(30 * lt))
        return {}
    return anim
