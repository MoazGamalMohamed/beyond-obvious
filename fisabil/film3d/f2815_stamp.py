"""FILM 28, scene 15: the certificate is torn; a new one; a question; the pot boils on a cold stove.

Lines: 0 B in the name of our kitchen: this lady is alive! alive! alive! | 1 Z and sign here, please. With the fin | 2 B she says: thank you. And the tea was cold | 3 Z and you: which animal do you wish we would find alive? | 4 B I want the dodo! because it looks like my duck! | 5 Z follow us. In the coming film... a nuclear reactor, about two billion years old! | 6 B two billion?! and who built it? | 7 Z nobody | 8 B Ziad... the pot is boiling. And the fire is off!"""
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
    import f2807_album as E7
except ImportError:
    pass
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_tear)), dict(t0=w(0) - .3, f=live(s_alive)), dict(t0=w(1) - .3, f=live(s_sign)), dict(t0=w(2) - .3, f=live(s_tea)), dict(t0=w(3) - .3, f=live(s_you)), dict(t0=w(4) - .3, f=live(s_dodo)),
            dict(t0=w(5) - .3, f=live(s_follow)), dict(t0=g(5, .42), f=live(s_reactor)), dict(t0=w(6) - .3, f=live(s_who)), dict(t0=w(7) - .3, f=live(s_nobody)), dict(t0=e(7) + .1, f=live(s_bubble)), dict(t0=w(8) - .3, f=live(s_cold))]


def s_tear(S, T):
    """Paper tears: riiip: the old certificate splits in a zigzag, the halves fly off to both sides; behind it her face in the sink."""
    CO.basin()
    A_, B_ = K.empty("ha", (0, 0, 0)), K.empty("hb", (0, 0, 0))
    q = random.Random(3)
    zz = [(.03 * (-1) ** j + q.uniform(-.015, .015), .40 - .80 * j / 14) for j in range(15)]
    pm = K.pbr("c_ppr2", (.86, .74, .50), .85)
    for E, s in ((A_, -1), (B_, 1)):
        V_ = [(x, 0, z) for x, z in zz] + [(s * .30, 0, z) for x, z in zz]
        K.mesh("hp", V_, [(j, j + 1, 15 + j + 1, 15 + j) for j in range(14)], pm, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .004
        for i in range(6):
            K.prim("cube", "ln", G.INK(), E, loc=(s * .165, -.005, .10 - .055 * i), scale=(.095 - .02 * (i % 2), .001, .005), size=2)
    e = K.empty("crs", (.17, -.006, -.30), B_)
    for a in (.075, .056):
        K.prim("torus", "cr", P.RUST(), e, rot=(PI / 2, 0, 0), major_radius=a, minor_radius=.0045, major_segments=48)
    F, act = CO.cola(None, 1.35)
    b = CO.burghi()

    def anim(t, lt, u):
        k = seg(u, .22, .48)
        f = seg(u, .48, .95)
        for E, s in ((A_, -1), (B_, 1)):
            E.location = (s * (.02 + .05 * k + 1.5 * f), .85, 1.35 + .25 * f - .9 * f * f)
            E.rotation_euler = (.25 * math.sin(20 * lt) * k * (1 - k), s * (.45 * k + 2.2 * f), s * .9 * f)
        F.location, F.rotation_euler = (-.12, 1.75, 1.22 + .02 * math.sin(2 * t)), (0, .55, .75)
        act(t, .1, .6, .3 * seg(u, .5, .7), (.6, .3), lt - 1.0)
        bu(T, t, lt, b, .95, 1.25, -.35, look=(-.6, .2), brow=.9, wide=.4, arms=(1.8, 1.8), blink=lt - 1.3)
        cam((lerp(-.45, .15, u), lerp(-.55, -.75, u), 1.40), (lerp(0, .12, u), 1.4, lerp(1.35, 1.25, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_alive(S, T):
    """In the name of our kitchen: this lady is alive! alive! alive! Burghi with a new certificate as green as spring; three times the stamp comes down: bang bang bang; the pots on the wall jump in time."""
    CO.basin()
    F, act = CO.cola(None, 1.35)
    b = CO.burghi()
    c = CO.cert(None, .54, .66, "s28_alive.png", old=False)
    K.prim("cylinder", "stl", O.WOOD(1), None, loc=(.18, .92, .84), radius=.34, depth=.04, vertices=60, bevel=.01)
    K.tube("stl", [(.18, .92, 0), (.18, .92, .83)], .04, O.WOOD(1), None)
    c.location, c.rotation_euler = (.18, .90, .895), (-1.15, 0, 0)
    st = K.empty("stm", (0, 0, 0))
    V.lathe("sm", [(0, 0), (.095, 0), (.10, .012), (.10, .04), (.07, .06), (.035, .10), (.035, .18), (.07, .22), (.06, .28), (0, .30)], O.WOOD(1), st, n=60)
    PT = []
    for i in range(3):
        e = K.empty("ptw", (.85 + .34 * i, 2.50, 1.95))
        V.lathe("pw", [(0, 0), (.13, .01), (.14, .03), (.13, .09), (.125, .09), (.12, .02), (0, .015)], O.BRASS(), e, n=50)
        e.rotation_euler.x = PI / 2
        K.tube("pw", [(0, .12, .03), (0, .36, .03)], .014, O.WOOD(0), e)
        PT.append(e)
    w_ = [T.w(0) + (T.we(0) - T.w(0)) * f for f in (.66, .80, .94)]

    def anim(t, lt, u):
        k, j = 0, 0
        for h in w_:
            d = t - h
            k = max(k, math.exp(-(d / .07) ** 2))
            if d > 0:
                j += math.exp(-7 * d) * math.sin(40 * d)
        st.location = (.30, .84, lerp(1.32, .98, k))
        st.rotation_euler = (.0, .10, 0)
        for i, e in enumerate(PT):
            e.rotation_euler.y = .25 * j * (-1) ** i
        F.location, F.rotation_euler = (.62, 1.80, 1.22 + .03 * j), (0, .65, .55)
        act(t, .1, .8, .35 * k, (.6, .1), lt - 1.4)
        bu(T, t, lt, b, -.55, 1.15, .30, z=.05 * abs(j), look=(.5, -.3), brow=.9, wide=.3, tilt=.05, arms=(1.0, lerp(1.75, 1.15, k)), blink=lt - .9)
        cam((lerp(-.75, .25, u), lerp(-1.15, -.95, u), lerp(1.55, 1.40, u)), (.03, 1.3, 1.14 + .02 * j), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_sign(S, T):
    """And sign here, please. With the fin. Ziad holds the paper over the rim; a wet blue fin comes out of the water, presses: a perfect fan print of water stays under the word."""
    CO.basin()
    F, act = CO.cola(None, 1.5)
    z = P.ziad((.80, 1.10, .0), -.35)
    c = CO.cert(None, .54, .66, "s28_alive.png", old=False)
    pr = K.empty("prn", (-.08, -.020, -.20), c)
    CO.fan(pr, K.pbr("c_wfn", (.10, .30, .28), .1, coat=1.), K.pbr("c_wfr", (.05, .20, .20), .2), 9, .15, -.8, .8, .01)
    pr.rotation_euler = (0, -PI / 2, 0)
    pr.scale = (1, .05, 1)
    fn = K.empty("ffn", (0, 0, 0))
    CO.fan(fn, CO.skin(), K.pbr("c_ryy", (.03, .20, .26), .3), 11, .26, -.8, .8, .02)
    K.tube("st", [(0, 0, 0), (-.14, .06, -.04), (-.30, .16, -.18)], .045, CO.skin(), fn, [.7, 1, 1.2])
    dr = E10_tears()

    def anim(t, lt, u):
        F.location, F.rotation_euler = (-.42, 1.80, 1.18 + .02 * math.sin(2 * t)), (0, .50, .35 + PI)
        act(t, .08, .3, .1, (.6, .2), lt - 1.1)
        k = ease(seg(u, .42, .58)) * (1 - ease(seg(u, .70, .84)))
        c.location, c.rotation_euler = (.20, 1.02, 1.42), (-.12, .03 * math.sin(2 * t), .10)
        fn.location = (lerp(-.38, .10, k), lerp(1.25, .97, k), lerp(1.05, 1.22, k))
        fn.rotation_euler = (0, lerp(.2, -1.25, k), 0)
        pr.scale = (1, .05, 1) if u > .60 else (.001,) * 3
        zi(T, t, z, (.05, -.36, 1.50, -.3, .4), (-.42, -.36, 1.44, -.4, .4), 1, yaw=-.30, pitch=.05, brows=.5, blink=lt - .9)
        dr(t, [(fn.location.x + .05, .95, fn.location.z), (.02, .95, 1.18)], 1 if u > .45 else 0, .008)
        cam((lerp(.35, -.10, u), lerp(-.85, -.35, ease(u)), lerp(1.55, 1.42, u)), (lerp(.12, .10, u), 1.2, 1.36), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def E10_tears():
    import f2810_flight as E10
    return E10.tears(40, 5)


def s_tea(S, T):
    """She says: thank you. And the tea was cold. She sips from a cup with her small finger ray out; the empty cup comes back on its saucer with one scale in it."""
    CO.basin()
    F, act = CO.cola(None, 1.6)
    b = CO.burghi()
    c = P.cup((0, 0, 0), 1.0)
    c = c[0] if isinstance(c, tuple) else c

    def anim(t, lt, u):
        F.location, F.rotation_euler = (.42, 1.72, 1.25 + .02 * math.sin(2 * t)), (0, .62, .45)
        s_ = seg(u, .55, .70) * (1 - seg(u, .84, .94))
        act(t, .08, .7, .25 * abs(math.sin(6 * lt)) * (u < .5) + .35 * s_, (.6, .1), lt - 1.2, brow=.5 * s_)
        c.location = (lerp(-.05, -.12, s_), lerp(1.12, 1.45, s_), lerp(1.12, 1.48, s_))
        c.rotation_euler = (0, .7 * s_, 0)
        bu(T, t, lt, b, -.68, 1.18, .45, look=(.8, .2), brow=.6, tilt=.06 * math.sin(3 * lt), arms=(1.0, 1.45), blink=lt - .8)
        cam((lerp(.75, -.20, ease(u)), lerp(-.95, -.55, u), lerp(1.50, 1.42, u)), (lerp(.0, -.08, u), 1.5, 1.26), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_you(S, T):
    """And you: which animal do you wish we would find alive? Ziad comes close to us; behind him on the kitchen wall large shadows walk by, one after the other: a mammoth, a big bird, a wide winged thing; they bow."""
    P.kitchen(.55, win=None)
    z = P.ziad((.0, 1.0, 0), 0)
    dk = K.pbr("c_shw", (.045, .075, .050), .95)
    def flat(pts, e, y=0):
        K.mesh("shw", [(x, y, zz) for x, zz in pts], [tuple(range(len(pts)))], dk, e, smooth=False)
    M_, D_, W_ = (K.empty("sh%d" % i, (0, 0, 0)) for i in range(3))
    def blob(e, cx, cz, rx, rz, n=40):
        flat([(cx + rx * math.cos(2 * PI * i / n), cz + rz * math.sin(2 * PI * i / n)) for i in range(n)], e)
    # mammoth
    blob(M_, 0, .95, .62, .45), blob(M_, -.55, 1.30, .32, .34)
    LG = []
    for i, x in enumerate((-.38, -.12, .20, .44)):
        g_ = K.empty("lg", (x, .0, .70), M_)
        flat([(-.10, 0), (.10, 0), (.09, -.68), (-.09, -.68)], g_)
        LG.append(g_)
    K.tube("shw", [(-.78, 0, 1.25), (-.95, 0, .95), (-.95, 0, .55), (-1.08, 0, .42)], .075, dk, M_, [1.2, 1, .8, .5])
    K.tube("shw", [(-.72, 0, 1.08), (-1.0, 0, .80), (-1.25, 0, .92), (-1.28, 0, 1.12)], .035, dk, M_, [1.2, 1, .8, .3])
    # a giant bird
    blob(D_, 0, 1.0, .42, .32), blob(D_, -.36, 2.02, .15, .11)
    K.tube("shw", [(-.22, 0, 1.12), (-.42, 0, 1.45), (-.30, 0, 1.75), (-.36, 0, 2.02)], .06, dk, D_, [1.5, 1, .9, 1])
    flat([(-.48, 2.06), (-.72, 1.98), (-.48, 1.95)], D_)
    LD = []
    for x in (-.08, .12):
        g_ = K.empty("lg", (x, .0, .80), D_)
        K.tube("shw", [(0, 0, 0), (.05, 0, -.40), (0, 0, -.76), (-.16, 0, -.78)], .035, dk, g_)
        LD.append(g_)
    # wide wings
    blob(W_, 0, 0, .12, .10)
    WG = []
    for s in (-1, 1):
        g_ = K.empty("wg", (0, 0, 0), W_)
        flat([(0, .06), (s * .55, .32), (s * 1.25, .02), (s * .70, .02), (s * .30, -.10), (0, -.06)], g_)
        WG.append((g_, s))
    flat([(-.06, .08), (-.50, .20), (-.08, -.02)], W_)

    def anim(t, lt, u):
        bw = lambda a: .18 * math.sin(PI * seg(u, a, a + .08))
        M_.location, M_.rotation_euler = (lerp(3.4, -4.6, seg(u, .02, .72)), 2.52, .02 + .03 * abs(math.sin(5 * lt))), (0, -bw(.32), 0)
        D_.location, D_.rotation_euler = (lerp(3.4, -4.2, seg(u, .28, .95)), 2.50, .02 + .03 * abs(math.sin(6 * lt))), (0, -bw(.56), 0)
        W_.location = (lerp(3.8, -3.2, seg(u, .45, 1.1)), 2.48, 2.25 + .10 * math.sin(5 * lt))
        for i, g_ in enumerate(LG):
            g_.rotation_euler.y = .32 * math.sin(5 * lt + PI * i)
        for i, g_ in enumerate(LD):
            g_.rotation_euler.y = .45 * math.sin(6 * lt + PI * i)
        for g_, s in WG:
            g_.rotation_euler.y = s * .30 * math.sin(5 * lt)
        zi(T, t, z, (.34, -.46, 1.16, -.6, .3), (-.30, -.14, .92, -.1, .6), 1, yaw=.05 * math.sin(1.4 * lt), brows=.6, blink=lt - 1.2)
        cam((lerp(-.55, .25, u), lerp(-1.35, -.75, ease(u)), 1.42), (lerp(-.05, .05, u), 1.0, 1.36), 21, roll=lerp(-.03, .03, u))
        return {}
    return anim


def dodo(s=1.):
    """A round grey green bird with a big hooked beak, tiny wings, a tuft for a tail. Faces -y. act(t, walk, look)."""
    E = K.empty("ddo", (0, 0, 0))
    E.scale = (s,) * 3
    m = K.pbr("c_ddo", (.24, .25, .17), .85, bump=.9, bscale=22, col2=(.36, .33, .20), cscale=6)
    fc = K.pbr("c_ddf", (.62, .46, .24), .5, sss=.2, bump=.2, bscale=12)
    bk = K.pbr("c_ddb", (.42, .32, .10), .3, coat=.6)
    B = K.empty("db", (0, 0, .46), E)
    K.prim("ico_sphere", "dd", m, B, scale=(.27, .34, .28), subdivisions=5)
    K.prim("ico_sphere", "dd", m, B, loc=(0, -.20, .04), scale=(.20, .20, .21), subdivisions=5)
    K.tube("dd", [(0, -.20, .12), (0, -.33, .28), (0, -.30, .44)], .105, m, B, [1.5, 1, .95])
    H = K.empty("dh", (0, -.31, .50), B)
    K.prim("ico_sphere", "dd", m, H, loc=(0, .02, .03), scale=(.135, .145, .135), subdivisions=4)
    K.prim("ico_sphere", "dd", fc, H, loc=(0, -.06, .02), scale=(.105, .10, .10), subdivisions=4)
    K.tube("dd", [(0, -.11, .01), (0, -.24, .01), (0, -.34, -.01), (0, -.38, -.09)], .058, bk, H, [1.15, 1, 1.15, .35])
    JW = K.empty("dj", (0, -.10, -.03), H)
    K.tube("dd", [(0, 0, -.01), (0, -.12, -.03), (0, -.22, -.045)], .038, bk, JW, [1.2, 1, .5])
    EY = []
    for q in (-1, 1):
        K.prim("uv_sphere", "dd", O.IVOR(), H, loc=(q * .085, -.095, .075), radius=.042, segments=30, ring_count=20)
        EY.append((K.prim("uv_sphere", "dd", G.INK(), H, loc=(q * .095, -.130, .075), radius=.019, segments=20, ring_count=14), q))
        w = K.empty("dw", (q * .25, -.02, .06), B)
        for j in range(4):
            K.prim("ico_sphere", "dd", m if j % 2 else fc, w, loc=(q * .03, .05 + .045 * j, -.03 * j), rot=(.4, 0, 0), scale=(.025, .085, .042), subdivisions=3)
        EY.append((w, 2 * q))
    for j in range(7):
        a = -.8 + 1.6 * j / 6
        K.tube("dd", [(0, .30, .10), (.08 * math.sin(a), .42, .20), (.17 * math.sin(a), .40, .32 + .03 * math.cos(a))], .030, O.IVOR(), B, [1, 1.1, .3])
    LG = []
    for q in (-1, 1):
        l = K.empty("dl", (q * .11, .0, .26), E)
        K.tube("dd", [(0, 0, .06), (0, 0, -.14), (0, -.01, -.25)], .036, bk, l)
        for a in (-.6, 0, .6):
            K.tube("dd", [(0, 0, -.25), (.12 * math.sin(a), -.13 * math.cos(a), -.25)], .022, bk, l, [1, .6])
        LG.append((l, q))

    def act(t, walk=0., look=(0, 0), jaw=0., f=6.):
        s_ = math.sin(f * t) * walk
        for l, q in LG:
            l.rotation_euler.x = .5 * s_ * q
        B.rotation_euler = (0, .10 * s_, .05 * s_)
        B.location.z = .46 + .02 * abs(s_)
        H.rotation_euler = (-.4 * look[1], 0, .5 * look[0])
        JW.rotation_euler.x = .35 * jaw
        for o, q in EY:
            if abs(q) == 2:
                o.rotation_euler = (0, q * (.1 + .25 * abs(math.sin(11 * t)) * (walk + jaw)), 0)
    return E, act


def s_dodo(S, T):
    """I want the dodo! Because it looks like my duck! Burghi with the duck on his palm; beside him, in his thought, a dodo with the same expression; both turn their heads at the same moment."""
    P.kitchen(.85, win=1.55)
    b = CO.burghi()
    d = O.duck(1.1)
    E, act = dodo(1.35)
    K.prim("cylinder", "stl", O.WOOD(1), None, loc=(.18, 1.10, .60), radius=.24, depth=.04, vertices=60, bevel=.01)
    K.tube("stl", [(.18, 1.10, 0), (.18, 1.10, .59)], .04, O.WOOD(1), None)

    def anim(t, lt, u):
        k = ease(seg(u, .20, .42))
        h = .8 * math.sin(3.2 * lt)
        E.location, E.rotation_euler = (lerp(2.4, .92, k), 1.45, 0), (0, 0, lerp(-1.2, -.25, k))
        act(t, 1 - seg(u, .40, .45), (h * .8, .1), .8 * (seg(u, .62, .66) - seg(u, .74, .78)))
        d.location, d.rotation_euler = (.18, 1.10, .62), (0, 0, -PI / 2 - .25 + .45 * h * (u > .42))
        bu(T, t, lt, b, -.62, 1.45, .35, look=(lerp(.2, .8, k), .0), brow=.9, wide=.5, tilt=.05 * math.sin(6 * lt), arms=(1.1, 1.6), blink=lt - 1.0)
        cam((lerp(-.75, .30, u), lerp(-1.35, -1.10, u), lerp(1.25, 1.10, u)), (lerp(-.10, .16, u), 1.4, lerp(1.0, .92, u)), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_follow(S, T):
    """Follow us. In the coming film... Ziad puts his hand on the wall of the kitchen: behind the tiles a glow of amber pulses, like something asleep."""
    P.kitchen(.35, win=None)
    z = P.ziad((-.35, 1.55, 0), .0)
    l = K.light("POINT", (.62, 2.1, 1.15), 0, (1, .50, .10), .12)
    m = K.pbr("c_crk", (1, .50, .08), .3, emit=(1, .40, .04), es=0.)
    q = random.Random(7)
    for i in range(7):
        a = 2 * PI * i / 7 + .3
        p, pts = Vector((.62, 2.515, 1.18)), []
        for j in range(6):
            pts.append(tuple(p))
            p = p + Vector((.13 * math.cos(a) + q.uniform(-.05, .05), 0, .13 * math.sin(a) + q.uniform(-.05, .05)))
        K.tube("crk", pts, .011, m, None, [1.4, 1, .8, .6, .4, .1])

    def anim(t, lt, u):
        p = seg(u, .25, .5) * (.55 + .45 * math.sin(4.2 * lt))
        l.data.energy = 70 * p
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.0 * p
        k = ease(seg(u, .10, .42))
        zi(T, t, z, (lerp(.30, .62, k), lerp(-.14, .20, k), lerp(.92, 1.20, k), lerp(-.1, -1.0, k), lerp(.6, .2, k)), (-.30, -.14, .92, -.1, .6), 1, yaw=lerp(-.05, .35, k) * (1 - .7 * seg(u, .7, .85)), brows=.3, blink=lt - .9)
        cam((lerp(-.65, .20, ease(u)), lerp(-1.05, -.55, u), lerp(1.45, 1.35, u)), (lerp(-.10, .20, u), 1.9, 1.24), 21, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_reactor(S, T):
    """...a nuclear reactor, about two billion years old! Deep in layered rock of an earth without a tree: a lens of black ore; water trickles in; it lights up from inside amber gold, breathes out steam, goes dark; and again, slowly, like a heart."""
    E7.rock(3.0, .55, (0, 2.6, 1.3))
    m = K.pbr("c_ore", (.030, .024, .016), .35, coat=.6, bump=1.3, bscale=6, col2=(1, .36, .03), cscale=5, emit=(1, .30, .02), es=0.)
    n, h = 120, 60
    a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, h))
    R_ = 1 + .10 * np.sin(3 * a + 1) + .05 * np.sin(7 * a)
    X_, Z_ = 1.75 * r * R_ * np.cos(a), 1.35 + .52 * r * R_ * np.sin(a) + .10 * np.sin(1.8 * r * np.cos(a))
    K.mesh("ore", np.stack([X_, 2.72 - .22 * np.sqrt(np.clip(1 - r * r, 0, 1)) + .02 * np.sin(17 * X_) * np.sin(15 * Z_), Z_], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(h - 1) for i in range(n - 1)], m, None)
    wt = K.pbr("c_ptr2", (.5, .8, .6), .02, coat=1., alpha=.55)
    q = np.random.default_rng(4).random((900, 4))
    WT = W.Dots(300, (.45, .85, .62), .5, "wtr")
    SM = W.Dots(600, (.80, .74, .54), .25, "stm")
    l = K.light("POINT", (0, 2.1, 1.35), 0, (1, .46, .08), .5)
    E7.lights(.35)

    def anim(t, lt, u):
        p = max(0, math.sin(2 * PI * (u * 1.8 - .20))) ** .8
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5 * p
        l.data.energy = 90 * p
        a_ = (q[:300, 0] + .35 * t) % 1
        s_ = np.floor(q[:300, 1] * 7)
        x0 = -1.5 + .5 * s_
        WT.set(np.column_stack([x0 + .10 * np.sin(6 * a_ + s_), 2.70 - .10 * a_, 3.1 - (3.1 - 1.7) * a_]), .012 * (.5 + q[:300, 3]) * (1 - p))
        b_ = (q[300:, 0] + .45 * t) % 1
        SM.set(np.column_stack([-1.5 + 3 * q[300:, 1] + .12 * np.sin(5 * b_ + 9 * q[300:, 2] + t), 2.40 - .4 * b_ * q[300:, 3], 1.7 + 1.5 * b_]), .020 * p * np.sin(PI * b_) * (.4 + q[300:, 3]))
        cam((lerp(-1.3, .55, ease(u)), lerp(-1.4, -.65, u), lerp(1.75, 1.25, u)), (lerp(-.15, .05, u), 2.6, lerp(1.45, 1.40, u)), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_who(S, T):
    """Two billion?! And who built it? Burghi with a yellow helmet and a rolled plan in the hall of stone, looks for the builders behind a rock; his voice echoes."""
    E7.rock(3.0, 1., (0, 2.4, 1.2))
    E7.lights(.9)
    b = CO.burghi(snorkel=False)
    H = bpy.data.objects["b_head"]
    V.lathe("hlm", [(.43, .0), (.35, .02), (.345, .10), (.28, .23), (.14, .31), (0, .33), (0, .31), (.27, .21), (.33, .09), (.34, .0), (.43, -.01)], G.SAFF(), H, n=70).location = (0, .02, .25)
    for x in (-.10, .10):
        K.tube("hlm", [(x, -.26, .33), (x, -.16, .50), (x, .05, .575), (x, .25, .47)], .016, G.SAFF(), H)
    pl = K.empty("pln", (0, 0, 0))
    K.prim("cylinder", "pl", O.IVOR(), pl, rot=(0, PI / 2, 0), radius=.035, depth=.50, vertices=30)
    K.prim("cylinder", "pl", P.RUST(), pl, rot=(0, PI / 2, 0), radius=.037, depth=.05, vertices=30)
    q = random.Random(4)
    for i in range(9):
        K.prim("ico_sphere", "bld", E7.ROCK(), None, loc=(q.choice((-1, 1)) * q.uniform(1.1, 2.6), q.uniform(1.6, 2.6), .1), scale=(q.uniform(.25, .5), q.uniform(.2, .4), q.uniform(.25, .6)), subdivisions=4)

    def anim(t, lt, u):
        y = .55 * math.sin(2.6 * lt)
        bu(T, t, lt, b, .0, 1.55, y, look=(1.0 * math.sin(2.6 * lt + .4), .1), wide=.7, brow=.6, arms=(1.0, 1.7), blink=lt - .9)
        pl.location, pl.rotation_euler = (.50 * math.cos(y) + .1, 1.15 + .3 * math.sin(y), 1.12), (0, -.5 + .1 * math.sin(6 * lt), y)
        cam((lerp(.85, -.20, u), lerp(-1.0, -.60, u), lerp(1.05, 1.28, u)), (.03, 1.7, 1.12), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody. Ziad's face in the pulse of the amber light; it goes out."""
    E7.rock(3.0, .35, (0, 2.4, 1.2))
    z = P.ziad((.05, 1.6, 0), 0)
    l = K.light("POINT", (-.75, .9, 1.0), 0, (1, .48, .10), .25)
    K.light("AREA", (1.6, -.4, 2.0), 22, (.5, 1, .74), 1., (0, 1.6, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        l.data.energy = 46 * (math.sin(PI * min(1, u * 1.15)) ** 1.2) + 3
        zi(T, t, z, None, None, 0, yaw=lerp(-.12, .05, u), pitch=.03, brows=lerp(.4, .1, u), blink=lt - .35)
        cam((lerp(-.28, .10, u), lerp(-.55, -.10, ease(u)), 1.50), (.05, 1.5, 1.47), 25, roll=lerp(-.03, .03, u))
        return {}
    return anim


def stove(cold=True):
    """The iron stove in the kitchen with a copper pot. Returns (lid, bubbles set)."""
    ir = K.pbr("c_irn", (.030, .038, .030), .45, .4, coat=.4, bump=.3, bscale=12)
    K.prim("cube", "stv", ir, None, loc=(0, 1.75, .42), scale=(.75, .42, .42), size=2, bevel=.03)
    K.prim("cube", "stv", ir, None, loc=(0, 1.72, .86), scale=(.80, .47, .025), size=2, bevel=.012)
    K.prim("cube", "stv", O.BRASS(), None, loc=(0, 1.275, .80), scale=(.72, .012, .010), size=2)
    K.prim("cube", "stv", mat("c_ovd", (.02, .10, .07), .3, coat=.8), None, loc=(-.18, 1.325, .38), scale=(.42, .012, .24), size=2, bevel=.02)
    KN = []
    for i in range(3):
        e = K.empty("knb", (.40 + .14 * i, 1.31, .70))
        K.prim("cylinder", "kn", O.IVOR(), e, rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=40, bevel=.008)
        K.prim("cube", "kn", P.RUST(), e, loc=(0, -.030, .018), scale=(.006, .005, .022), size=2)
        KN.append(e)
    for r in (.10, .17, .24):
        K.prim("torus", "stv", ir, None, loc=(0, 1.72, .89), major_radius=r, minor_radius=.010, major_segments=60)
    cu = K.pbr("c_cop", (.62, .22, .06), .18, .85, coat=.4, bump=.12, bscale=18)
    V.lathe("pot", [(0, 0), (.27, 0), (.30, .03), (.31, .30), (.33, .32), (.33, .335), (.30, .33), (.285, .05), (0, .02)], cu, None, n=90).location = (0, 1.72, .90)
    for s in (-1, 1):
        K.tube("pot", [(s * .30, 1.66, 1.14), (s * .42, 1.66, 1.17), (s * .42, 1.78, 1.17), (s * .30, 1.78, 1.14)], .018, O.BRASS(), None)
    L_ = K.empty("lid", (0, 1.72, 1.235))
    V.lathe("ld", [(.325, 0), (.325, .012), (.20, .055), (.05, .075), (.03, .10), (.05, .13), (0, .14)], cu, L_, n=80)
    n = 60
    a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 30))
    m = K.pbr("c_sou", (.95, .46, .05), .10, coat=1., emit=(1, .40, .03), es=.5, sss=.3)
    o = K.mesh("sou", np.zeros((n * 30, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(29) for i in range(n - 1)], m, None)
    q = np.random.default_rng(6).random((60, 4))
    BB = W.Dots(60, (1, .60, .14), 1.2, "sob")
    qs = np.random.default_rng(7).random((360, 4))
    SM = W.Dots(360, (.82, .74, .52), .22, "sos")

    def f(t, k):
        A.put(o, np.stack([.285 * r * np.cos(a), 1.72 + .285 * r * np.sin(a), 1.16 + .012 * k * np.sin(26 * r * np.cos(a) + 9 * t) * np.sin(22 * r * np.sin(a) - 7 * t)], -1).reshape(-1, 3))
        g_ = (q[:, 0] + 1.7 * t) % 1
        rr = .26 * np.sqrt(q[:, 1])
        BB.set(np.column_stack([rr * np.cos(9 * q[:, 2]), 1.72 + rr * np.sin(9 * q[:, 2]), 1.155 + .025 * g_]), .042 * k * np.sin(PI * g_) * (.4 + q[:, 3]))
        s_ = (qs[:, 0] + .55 * t) % 1
        an = 2 * PI * qs[:, 1]
        SM.set(np.column_stack([(.31 + .10 * s_) * np.cos(an) + .05 * np.sin(5 * s_ + 7 * qs[:, 2]), 1.72 + (.31 + .1 * s_) * np.sin(an), 1.25 + .75 * s_]), .017 * k * np.sin(PI * s_) * (.4 + qs[:, 3]))
        j = k * abs(math.sin(17 * t)) * (.6 + .4 * math.sin(5 * t))
        L_.location.z, L_.rotation_euler = 1.235 + .035 * j, (.10 * j, .09 * k * math.sin(15 * t), .1 * t * k)
    return L_, f, KN


def s_bubble(S, T):
    """A pot begins to bubble. Close: under the copper no flame, the ring is black and cold, even a spider's thread on the burner; and the lid begins to dance."""
    P.kitchen(.55, win=None)
    L_, f, KN = stove()
    l = K.light("POINT", (0, 1.72, 1.17), 0, (1, .44, .06), .15)

    def anim(t, lt, u):
        k = seg(u, .18, .60)
        f(t, k)
        l.data.energy = 5 * k * (.8 + .2 * math.sin(11 * t))
        cam((lerp(-.95, .45, ease(u)), lerp(.15, .25, u), lerp(.98, 1.30, u)), (lerp(-.05, .03, u), 1.7, lerp(.97, 1.18, ease(u))), 23, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_cold(S, T):
    """Ziad... the pot is boiling. And the fire is off! Burghi points at the knob: it stands on zero; amber light out of the pot on his face, the lid hops off; from the sink the blue fish looks over the rim; all three lean back very slowly."""
    P.kitchen(.6, win=1.75)
    L_, f, KN = stove()
    b = CO.burghi()
    F, act = CO.cola(None, 1.2)
    l = K.light("POINT", (0, 1.60, 1.45), 0, (1, .46, .08), .18)

    def anim(t, lt, u):
        k = lerp(.7, 1.0, u)
        f(t, k)
        h = seg(u, .74, .92)
        if h > 0:
            L_.location = (.55 * h, 1.72 - .55 * h, 1.27 + .9 * h - 1.45 * h * h)
            L_.rotation_euler = (2.0 * h, 1.4 * h, 0)
        l.data.energy = lerp(5, 34, seg(u, .6, .9)) * (.85 + .15 * math.sin(13 * t))
        q = ease(seg(u, .35, .48))
        w = ease(seg(u, .80, .98))
        bu(T, t, lt, b, -.78 - .12 * w, 1.25, lerp(.35, .6, q), look=(lerp(-.1, .8, q), lerp(.1, -.4, q) + .5 * w), wide=lerp(.3, 1, q), brow=-.8, tilt=-.10 * w, arms=(1.0, lerp(1.0, 1.45, q)), blink=lt - 1.0)
        F.location, F.rotation_euler = (1.12, 1.95, lerp(.62, 1.08, ease(seg(u, .5, .7)))), (0, .85 - .2 * w, .35)
        act(t, .05, .5, .5 * w, (.7, .3), lt - 2.2)
        cam((lerp(.60, -.15, ease(u)), lerp(-1.15, -.85, u), lerp(1.35, 1.40, u)), (lerp(-.22, .02, u), 1.6, lerp(1.08, 1.20, u)), 20, roll=lerp(.05, -.06, u))
        return {}
    return anim
