"""FILM 29, scene 7: who gathered the raisins? invisible breathers, a river, a trap of oil.

Lines: 0 Z but it was scattered; a grain here... a grain there | 1 B and who gathered all this? | 2 Z beings we cannot see made all this oxygen | 3 B thank you, Sir Alga! | 4 Z and with oxygen, the uranium melted into the water... and travelled | 5 B a trip without a ticket! And where did it get off? | 6 Z in deep sand, with old oil in it | 7 B a trap made of oil! like my frying pan | 8 Z grain upon grain... until it was a big heap"""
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
try:
    from f2906_fresh import oldearth
except ImportError:
    pass
SOURCES = [(2, 2, "ScienceABC"), (4, 4, "Wikipedia"), (6, 6, "Gauthier-Lafaye, 2002")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_choir)), dict(t0=w(0) - .3, f=live(s_scatter)), dict(t0=w(1) - .3, f=live(s_who)), dict(t0=w(2) - .3, f=live(s_oxygen)), dict(t0=w(3) - .3, f=live(s_thanks)), dict(t0=w(4) - .3, f=live(s_melt)),
            dict(t0=g(4, .55), f=live(s_travel)), dict(t0=w(5) - .3, f=live(s_ticket)), dict(t0=w(6) - .3, f=live(s_sand)), dict(t0=w(7) - .3, f=live(s_pan)), dict(t0=w(8) - .3, f=live(s_heap))]


def under(k=1., far=30.):
    """Under the old jade sea: light from above, a bed of pale mounds in rings (mats of microbes)."""
    P.air("nite27", .5 * k, (0, 3, 1.))
    K.world((.010, .085, .055), 1.)
    n, h = 170, 120
    a, b_ = np.meshgrid(np.linspace(-12, 12, n), np.linspace(-4, 18, h))
    K.mesh("bed", np.stack([a, b_, .10 * np.sin(1.1 * a) * np.sin(.9 * b_ + 1) + .03 * np.sin(4 * a + b_) - .05], -1).reshape(-1, 3), U.grid(n, h), K.pbr("o_bed", (.30, .26, .12), .9, bump=.7, bscale=9, col2=(.16, .22, .10), cscale=3), None)
    K.light("SUN", (0, 0, 9), 2.0 * k, (.62, 1, .74), .3, (.6, 1, 0))
    K.light("AREA", (-2.2, -1.2, 2.8), 130 * k, (1, .82, .48), 1., (0, 2, .7)).visible_glossy = False


def mound(x, y, s=1., seed=0):
    """A stromatolite: a stone cushion in layers, green on the top."""
    m = K.pbr("o_str", (.30, .25, .12), .9, bump=.8, bscale=12, col2=(.20, .17, .08), cscale=6)
    g_ = K.pbr("o_stg", (.07, .30, .06), .55, coat=.4, sss=.3, bump=.8, bscale=12, col2=(.15, .42, .06), cscale=5)
    h = .55 + .15 * math.sin(3 * seed)
    prof = [(.34, 0)]
    for j in range(7):
        z = h * (j + .5) / 7
        prof += [(.40 - .03 * j + .02, z - .02), (.36 - .035 * j, z + .025)]
    o = V.lathe("mnd", prof + [(0, h)], m, None, n=60)
    o.location, o.scale = (x, y, -.05), (s, s, s)
    t = K.prim("ico_sphere", "mnd", g_, None, loc=(x, y, (h - .07) * s), scale=(.215 * s, .215 * s, .10 * s), subdivisions=4)
    return (x, y, (h + .02) * s)


def s_choir(S, T):
    """A tiny choir of bubbles; a river of small carts. The camera glides over an amber dot field: raisins with eyes, each alone on its own bare hill; far off a choir in green."""
    under()
    q = random.Random(4)
    tops = [mound(x, y, s, i) for i, (x, y, s) in enumerate(((-.9, 2.2, 1.), (.1, 2.7, 1.25), (1.1, 2.1, .9), (-1.9, 3.4, 1.2), (2.2, 3.5, 1.3), (.9, 4.4, 1.1), (-.7, 4.8, 1.3)))]
    B_ = [CO.Bub(26, 1.6, .017, .22, i + 1) for i in range(len(tops))]
    A_ = [U.Alga(.55, i, hat=i == 1, monocle=i == 1) for i in range(3)]

    def anim(t, lt, u):
        for (p, b_) in zip(tops, B_):
            b_.set(t, p, 1.)
        for i, a in enumerate(A_):
            x, y, z_ = tops[i]
            k = abs(math.sin(5 * lt + 1.2 * i))
            a.set(t, x, y - .05, z_ - .02, 0, wide=.2, talk=k, blink=9, look=(0, .6))
        cam((lerp(-1.6, .25, ease(u)), lerp(-1.6, -.45, ease(u)), lerp(1.6, .95, u)), (lerp(-.4, .1, u), 2.4, .80), 21, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_scatter(S, T):
    """But it was scattered: a grain here... a grain there. A giant bare plain; one raisin on a rock, a second far, far off on the next hill; they wave to each other."""
    sea = oldearth(1., shore=4.4)
    r1, m1 = U.raisin(None, .85, (0, 0, 0), 1)
    r2, m2 = U.raisin(None, .85, (0, 0, 0), 2)
    r3, m3 = U.raisin(None, .85, (0, 0, 0), 3)
    rk = K.pbr("o_hil", (.36, .16, .06), .95, bump=1.2, bscale=4)
    for x, y, s in ((-.75, 1.5, .5), (1.3, 3.1, .8), (.35, 5.6, .9)):
        K.prim("ico_sphere", "rk", rk, None, loc=(x, y, .0), scale=(s, s * .8, .55 * s), subdivisions=5)

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        for r, m, p, f in ((r1, m1, (-.75, 1.45, .37), 0), (r2, m2, (1.3, 3.05, .53), 1.5), (r3, m3, (.35, 5.5, .60), 3)):
            r.location = (p[0], p[1], p[2] + .05 * abs(math.sin(4 * lt + f)))
            r.rotation_euler = (0, .18 * math.sin(4 * lt + f), (.6 if f == 0 else -.4) * math.sin(1.4 * lt + f))
            U.ES(m, .6)
        cam((lerp(-1.0, -.1, ease(u)), lerp(-.25, -.95, u), lerp(.55, 1.05, u)), (lerp(-.6, .25, ease(seg(u, .3, .8))), 2.2, lerp(.42, .52, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_who(S, T):
    """And who gathered all this? The chef with a tiny brush and dustpan on the endless plain: one raisin in the pan; he looks at the horizon."""
    sea = oldearth(1., shore=4.4)
    b = U.burghi("chef")
    pn = K.empty("pan", (0, 0, 0))
    K.prim("cube", "pan", mat("o_pan", (.03, .20, .13), .3, coat=.8), pn, scale=(.16, .12, .010), size=2, bevel=.004)
    for a, b_, c, d in ((0, .12, .16, .006), (-.16, 0, .006, .12), (.16, 0, .006, .12)):
        K.prim("cube", "pan", mat("o_pan", (.03, .20, .13), .3, coat=.8), pn, loc=(a, b_, .03), scale=(c, d, .03), size=2)
    K.tube("pan", [(0, .12, .02), (0, .34, .06)], .014, O.WOOD(1), pn)
    r, m = U.raisin(pn, .30, (0, -.02, .05), 4)

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        U.ES(m, .6)
        k = ease(seg(u, .4, .6))
        pn.location, pn.rotation_euler = (.42, 1.02, .98), (.15, 0, .2)
        bu(T, t, lt, b, -.05, 1.55, lerp(.2, -.5, k), look=(lerp(.7, -.7, k), lerp(-.5, .2, k)), brow=-.6, wide=.2 + .7 * k, tilt=.05, arms=(1.2, 1.55), blink=lt - .7)
        cam((lerp(.35, -.35, u), lerp(-.75, -1.25, u), lerp(1.35, 1.25, u)), (.05, 1.7, 1.05), 20, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_oxygen(S, T):
    """Beings we cannot see made all this oxygen! Into one drop: green coils and beads by the hundred, each breathes out one bright bubble; the bubbles go up like a crowd of lanterns."""
    P.air("nite27", .5, (0, 3, 1.))
    K.world((.012, .11, .062), 1.)
    q = random.Random(6)
    gm = [K.pbr("o_cy%d" % i, c, .3, coat=.8, sss=.4, emit=c, es=.18) for i, c in enumerate(((.05, .40, .09), (.12, .52, .07), (.03, .30, .13)))]
    C_ = []
    for i in range(16):
        e_ = K.empty("cya", (q.uniform(-2.8, 2.8), q.uniform(1.7, 6.0), q.uniform(-.4, 2.2)))
        n = q.randint(9, 16)
        for j in range(n):
            a = .55 * j
            K.prim("uv_sphere", "cya", gm[i % 3], e_, loc=(.11 * (j - n / 2), .10 * math.cos(a), .10 * math.sin(a)), scale=(.070, .075, .075) if j != n // 2 else (.095, .10, .10), segments=26, ring_count=18)
        e_.rotation_euler = (q.uniform(-1, 1), q.uniform(-.8, .8), q.uniform(-1, 1))
        C_.append((e_, Vector(e_.location), q.uniform(0, 6)))
    Q_ = np.random.default_rng(3).random((420, 4))
    D_ = W.Dots(420, (.62, 1, .72), .9, "oxy")
    z = P.ziad((.95, 1.55, -.06), -.40)
    K.light("AREA", (-2.2, -1.0, 3.0), 170, (1, .84, .50), 1., (0, 2.2, 1.)).visible_glossy = False
    K.light("AREA", (0, 3.5, 5), 260, (.55, 1, .70), 2.5, (0, 3.5, 0)).visible_glossy = False

    def anim(t, lt, u):
        for e_, p, f in C_:
            e_.location = p + Vector((.12 * math.sin(.8 * t + f), 0, .10 * math.sin(1.1 * t + 2 * f)))
            e_.rotation_euler.y = .4 * math.sin(.6 * t + f)
        n = seg(u, .15, .75)
        a = (Q_[:, 0] + .22 * t) % 1
        D_.set(np.column_stack([-3.4 + 6.8 * Q_[:, 1] + .12 * np.sin(6 * a + 9 * Q_[:, 2]), 1.8 + 4.5 * Q_[:, 2], -.8 + 4.2 * a]), .030 * (.3 + Q_[:, 3]) * (Q_[:, 3] * .9 < n) * np.minimum(1, 6 * a))
        zi(T, t, z, (.34, -.34, 1.08, -.7, .3), (-.44, -.22, lerp(1.1, 1.42, ease(seg(u, .3, .6))), -.9, .2), 1, yaw=.25, pitch=-.10, brows=.9, blink=lt - 1.1)
        cam((lerp(-1.1, .05, ease(u)), lerp(-1.4, -.95, u), lerp(.65, 1.30, u)), (lerp(-.4, .12, u), 2.0, 1.15), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_thanks(S, T):
    """Thank you, Sir Alga! The alga in the middle of its applause: it lifts the hat; below the hat sits a second, smaller alga with a smaller hat."""
    under()
    A_, B_ = U.Alga(1.9, 1), U.Alga(.55, 2)
    b = U.burghi("chef")

    def anim(t, lt, u):
        k = ease(seg(u, .25, .50))
        A_.set(t, .52, 1.75, 0, -.35, wide=.2, hat=1.5 * k, talk=.3 * abs(math.sin(8 * lt)), blink=lt - .8, look=(-.4, .3), bow=.25 * k)
        B_.set(t, .50, 1.72, .60 + .05 * k, -.35, wide=.8, hat=.8 * ease(seg(u, .60, .78)), blink=lt - 1.3)
        B_.E.scale = (.55 * max(.001, k),) * 3
        bu(T, t, lt, b, -.52, 1.75, .55, look=(.7, -.1), brow=.9, wide=.4, tilt=.08 * math.sin(7 * lt), arms=(1.5, 1.7), blink=lt - .7)
        cam((lerp(-.55, .20, u), lerp(-.75, -.55, u), lerp(1.05, 1.0, u)), (.05, 1.7, .88), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_melt(S, T):
    """And with oxygen, the uranium melted into the water. A raisin sits on a stone at the river bank; bubbles tickle it; it laughs, goes golden, thin, and slides in as a ribbon of light."""
    sea = oldearth(.9, z=.10, shore=1.75)
    rk = K.pbr("o_hil", (.36, .16, .06), .95, bump=1.2, bscale=4)
    K.prim("ico_sphere", "rk", rk, None, loc=(-.10, 2.0, .05), scale=(.42, .34, .30), subdivisions=5)
    r, m = U.raisin(None, 1.2, (0, 0, 0), 6)
    B_ = CO.Bub(34, .55, .022, .5, 3, (.62, 1, .72))
    Q_ = np.random.default_rng(3).random((380, 4))
    D_ = W.Dots(380, U.AMB, 2., "rbn")

    def anim(t, lt, u):
        sea.set(t, .10, .1)
        k = seg(u, .35, .85)
        B_.set(t, (-.10, 1.82, .22), 1.)
        w_ = .10 * math.sin(17 * lt) * (1 - k)
        r.location, r.rotation_euler = (-.10 + .1 * k, 1.90 - .1 * k, .46 - .10 * k), (0, w_, .2 * math.sin(3 * lt))
        r.scale = (1.2 * (1 + .1 * w_) * max(.001, 1 - k),) * 3
        U.ES(m, .3 + 1.6 * k)
        a = Q_[:, 0]
        f = np.clip(k * 1.5 - a, 0, 1)
        D_.set(np.column_stack([-.05 + 2.2 * f + .05 * np.sin(20 * a), 1.72 + .10 * np.sin(5 * f + 3 * t) + .16 * (Q_[:, 1] - .5) * (f + .2), .15 + .28 * (1 - np.minimum(1, 6 * f)) + .02 * Q_[:, 2]]), .016 * (.4 + Q_[:, 3]) * (f > 0))
        cam((lerp(-.75, .25, ease(u)), lerp(-.15, .05, u), lerp(1.0, .75, u)), (lerp(-.12, .30, u), 1.9, lerp(.42, .26, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_travel(S, T):
    """...and travelled. A river seen from above and then from inside the current: threads of amber light bend round stones between copper banks, down, down; the camera swims with them."""
    P.air("dusk27", .9, (0, 8, 0))
    m = K.pbr("o_hil", (.36, .16, .06), .95, bump=1.2, bscale=4, col2=(.24, .10, .035), cscale=2)
    n, h = 150, 260
    a, b_ = np.meshgrid(np.linspace(-8, 8, n), np.linspace(-5, 34, h))
    c_ = lambda y: 1.5 * np.sin(.33 * y) + .5 * np.sin(.8 * y + 1)
    d = np.abs(a - c_(b_))
    zz = -.55 + 1.5 * np.clip((d - .8) / 2.2, 0, 1) ** .8 + .16 * np.sin(1.7 * a) * np.sin(1.3 * b_) * np.clip(d - .8, 0, 1)
    K.mesh("rvr", np.stack([a, b_, zz - .04 * b_], -1).reshape(-1, 3), U.grid(n, h), m, None)
    a, b_ = np.meshgrid(np.linspace(-1.7, 1.7, 40), np.linspace(-5, 34, 400))
    wt = K.pbr("o_rwt", (.010, .17, .11), .05, coat=1.)
    o = K.mesh("rwt", np.zeros((16000, 3)), U.grid(40, 400), wt, None)
    Q_ = np.random.default_rng(5).random((900, 4))
    D_ = W.Dots(900, U.AMB, 2., "rbn")
    U.lamplight(.8, (0, 3, 0))

    def anim(t, lt, u):
        A.put(o, np.stack([a + c_(b_), b_, -.22 - .04 * b_ + .025 * np.sin(6 * a + 3 * b_ - 5 * t) + .02 * np.sin(4 * b_ - 6 * t)], -1).reshape(-1, 3))
        y = -4 + 36 * ((Q_[:, 0] + .10 * t) % 1)
        s = np.floor(Q_[:, 1] * 5) / 4 - .5
        x = c_(y) + 1.1 * s + .22 * np.sin(1.1 * y + 5 * s + t) + .05 * (Q_[:, 2] - .5)
        D_.set(np.column_stack([x, y, -.185 - .04 * y + .015 * np.sin(5 * y - 6 * t)]), .024 * (.4 + Q_[:, 3]))
        y0 = lerp(-4.0, 5.5, ease(u))
        x0, x1 = float(c_(y0)), float(c_(y0 + 5))
        cam((lerp(x0 + 1.6, x0, u), y0, lerp(3.2, .75, ease(u)) - .04 * y0), (x1, y0 + 5, -.35 - .04 * y0), 20, roll=.12 * math.sin(4 * u))
        return {}
    return anim


def s_ticket(S, T):
    """A trip without a ticket! And where did it get off? The chef in the river in a soup pot as a boat, a spoon for an oar, a string of glowing raisins behind him."""
    sea = oldearth(1., z=.12, shore=.2, hills=22)
    b = U.burghi("chef")
    p = U.Pot((0, 0, 0), 1.35, lid=False)
    p.o.hide_render = p.B.o.hide_render = p.S.o.hide_render = True
    sp = K.empty("oar", (0, 0, 0))
    K.tube("oar", [(0, 0, -.55), (0, 0, .55)], .022, O.WOOD(1), sp)
    K.prim("ico_sphere", "oar", O.WOOD(1), sp, loc=(0, 0, -.62), scale=(.10, .03, .14), subdivisions=4)
    RR = [U.raisin(None, .55, (0, 0, 0), i) for i in range(4)]

    def anim(t, lt, u):
        sea.set(t, .35, .1)
        x = lerp(-.85, .25, u)
        r = .06 * math.sin(2.3 * t)
        p.E.location, p.E.rotation_euler = (x, 2.1, .02 + .03 * math.sin(1.9 * t)), (0, r, 0)
        bu(T, t, lt, b, x + .02, 2.1, .25, z=.10 + .03 * math.sin(1.9 * t), look=(.4, .1), brow=.6, wide=.4, tilt=r, arms=(1.2, 1.5 + .3 * math.sin(4 * lt)), blink=lt - .8)
        sp.location, sp.rotation_euler = (x + .62, 1.75, .72), (.5 * math.sin(4 * lt), -.45, 0)
        for i, (r_, m) in enumerate(RR):
            r_.location = (x - .72 - .30 * i, 2.1 + .06 * math.sin(2 * t + i), .16 + .035 * math.sin(2.4 * t - i))
            U.ES(m, .7)
        cam((lerp(.75, -.05, u), lerp(-1.05, -.75, u), lerp(.70, 1.10, u)), (lerp(-.30, .05, u), 2.0, .92), 20, roll=.05 * math.sin(2 * lt))
        return {}
    return anim


def s_sand(S, T):
    """In deep sand, with old oil in it. Between round sand grains like honey marbles run amber threads; there are black pearls of oil; each raisin that touches one stops, sticks."""
    P.air("nite27", .7, (0, 3, 1.2))
    q = random.Random(4)
    ms = [K.pbr("o_sd%d" % i, c, .35, coat=.6, sss=.3, bump=.4, bscale=9) for i, c in enumerate(((.58, .38, .13), (.44, .30, .13), (.66, .48, .20)))]
    P_ = []
    for i in range(6000):
        p = (q.uniform(-4, 4), q.uniform(2.1, 7), q.uniform(-1.4, 4))
        r = q.uniform(.26, .46)
        if all(sum((a - b_) ** 2 for a, b_ in zip(p, s)) > (r + t_) ** 2 * .94 for s, t_ in P_):
            P_.append((p, r))
    for i, (p, r) in enumerate(P_):
        K.prim("ico_sphere", "snd", ms[i % 3], None, loc=p, scale=(r, r * .95, r * .9), subdivisions=4)
    ol = K.pbr("o_oil", (.010, .008, .004), .04, coat=1.)
    OL = [(-.75, 1.75, 1.15, .24), (.55, 1.70, 1.55, .20), (.10, 1.65, .72, .27), (1.15, 1.85, .95, .22), (-.30, 1.80, 1.80, .17)]
    OO = [K.prim("ico_sphere", "oil", ol, None, loc=o[:3], radius=o[3], subdivisions=5) for o in OL]
    rs = []
    for i in range(26):
        o = OL[i % 5]
        a, b_ = q.uniform(-.9, .9), q.uniform(-1.4, 1.4)
        d = Vector((math.sin(b_) * math.cos(a), -math.cos(b_) * math.cos(a), math.sin(a)))
        rs.append((U.raisin(None, .30, (0, 0, 0), i % 6)[0], Vector(o[:3]) + d * (o[3] + .02), q.uniform(.0, .62), q.uniform(-1, 1)))
    for m in bpy.data.materials:
        if m.name.startswith("o_rb"):
            U.ES(m, .8)
    U.lamplight(.95, (0, 2.2, 1.2))
    K.light("AREA", (0, 4.4, 1.2), 70, (1, .62, .24), 1.5, (0, 2, 1.2))

    def anim(t, lt, u):
        for i, o in enumerate(OO):
            o.scale = (1 + .04 * math.sin(3 * t + i), 1, 1 + .04 * math.cos(3 * t + i))
        for r, p, d, f in rs:
            k = ease(seg(u, d, d + .30))
            r.location = p + Vector((-2.2 * (1 - k), -.20 * math.sin(PI * k), (.5 * f + .35 * math.sin(4 * k + f)) * (1 - k)))
            r.rotation_euler = (0, 5 * (1 - k) * f, .3 * math.sin(2 * t + 5 * f))
        cam((lerp(-1.1, .30, ease(u)), lerp(-1.0, -.45, u), lerp(1.65, 1.25, u)), (lerp(-.25, .12, u), 1.9, 1.20), 22, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_pan(S, T):
    """A trap made of oil! Like my frying pan. The chef tips his pan: nothing falls, a year's worth of egg, a sock and the duck stick to it upside down."""
    P.kitchen(.9, win=None)
    b = U.burghi("chef")
    pn = K.empty("fpn", (0, 0, 0))
    V.lathe("fpn", [(0, 0), (.27, 0), (.33, .07), (.345, .075), (.28, -.012), (0, -.012)], K.pbr("o_irn", (.030, .038, .030), .30, .4, coat=.7), pn, n=80)
    K.tube("fpn", [(-.33, 0, .05), (-.75, 0, .10)], .026, O.WOOD(1), pn)
    V.lathe("fpn", [(0, .012), (.23, .010), (.26, .004), (.26, .0)], K.pbr("o_oil2", (.55, .30, .02), .04, coat=1., alpha=.8), pn, n=70)
    K.prim("ico_sphere", "fpn", O.IVOR(), pn, loc=(-.11, .05, .02), scale=(.12, .10, .014), subdivisions=4)
    K.prim("uv_sphere", "fpn", G.SAFF(), pn, loc=(-.11, .05, .03), scale=(.045, .045, .03), segments=30, ring_count=18)
    d = O.duck(.75)
    d.parent = pn
    d.location, d.rotation_euler = (.10, -.03, .01), (0, 0, -PI / 2 - .4)

    def anim(t, lt, u):
        k = ease(seg(u, .20, .55))
        s = .10 * math.sin(16 * lt) * seg(u, .55, .62) * (1 - seg(u, .85, .95))
        pn.location, pn.rotation_euler = (.62, 1.10, 1.10 + .18 * math.sin(PI * k) + .4 * s), (PI * k * .92 + s, 0, 0)
        bu(T, t, lt, b, -.35, 1.60, .32, look=(.8, .1), brow=.9, wide=.3, tilt=.06, arms=(1.0, 1.7 + .3 * math.sin(PI * k)), blink=lt - .9)
        cam((lerp(-.45, .25, u), lerp(-.85, -.65, u), 1.25), (.12, 1.4, 1.12), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_heap(S, T):
    """Grain upon grain... until it was a big heap. In a cave of sand raisins rain down into one heap, layer on layer; the light of it grows and Ziad in front of it is only a dark shape."""
    E7.rock(3.4, .35, (0, 2.8, 1.3))
    q = random.Random(7)
    m = K.pbr("o_hp", (.42, .12, .015), .35, coat=.8, emit=U.AMB, es=.7)
    RS = []
    for i in range(520):
        f = i / 520
        z_ = 1.35 * f
        r = 1.55 * (1 - f) ** .8
        a = q.uniform(0, 2 * PI)
        d = r * math.sqrt(q.random()) if q.random() < .15 else r * q.uniform(.86, 1)
        p = Vector((.15 + d * math.cos(a), 2.7 + .45 * d * math.sin(a), .04 + z_))
        RS.append((K.prim("ico_sphere", "hpr", m, None, scale=(.085, .068, .062), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), subdivisions=2), p, .80 * f))
    l = K.light("POINT", (.15, 1.75, .85), 5, U.AMB, .4)
    z = P.ziad((-.85, 1.55, 0), .55)
    E7.lights(.45)

    def anim(t, lt, u):
        for o, p, d in RS:
            k = seg(u, d, d + .10)
            o.location = p + Vector((0, 0, 3.2 * (1 - k * k)))
            o.scale = (.085, .068, .062) if k > 0 else (.0001,) * 3
        l.data.energy = 6 + 60 * u
        U.ES(m, .4 + .7 * u)
        zi(T, t, z, (.32, -.30, 1.08, -.6, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, pitch=lerp(.15, -.08, u), brows=.6, blink=lt - 1.2)
        cam((lerp(.65, -.15, ease(u)), lerp(-1.05, -1.25, u), lerp(.65, 1.25, u)), (lerp(.1, -.05, u), 2.2, lerp(.60, .92, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim
