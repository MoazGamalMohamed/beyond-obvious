"""FILM 13, scene 7: the tower of glass.

Lines: 0 Z and here sits the greatest of the guests | 1 B where is he? I see nothing but a broken lamp! | 2 Z this is a sponge made of glass. Its rod is longer than two metres | 3 B and how old is it? | 4 Z about eleven thousand years! | 5 B eleven thousand?! And what did it do all this time? |
6 Z it was writing. Every layer in it tells of the warmth of the sea in its time | 7 B the longest diary in the world! And it mentions nothing but the weather! | 8 Z even this old one, his day will come | 9 B and the little one at the door says: my day does not come!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Max Planck Institute for Chemistry"), (4, 4, "Max Planck Institute for Chemistry"), (6, 6, "Max Planck Institute for Chemistry")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dark)), dict(t0=w(1) - .3, f=live(s_lamp)), dict(t0=w(2) - .3, f=live(s_sponge)), dict(t0=w(2, 4) - .3, f=live(s_tall)), dict(t0=w(3) - .3, f=live(s_how)), dict(t0=w(4) - .3, f=live(s_ice)), dict(t0=w(5) - .3, f=live(s_did)),
            dict(t0=w(6) - .3, f=live(s_writing)), dict(t0=w(7) - .3, f=live(s_diary)), dict(t0=w(8) - .3, f=live(s_day)), dict(t0=w(9) - .3, f=live(s_door))]


def snow(n=420, seed=2, box_=(5, 5, 6), k=1.):
    """Snow of the deep sea: crumbs that have been falling for weeks. Returns f(t)."""
    q = np.random.default_rng(seed)
    D = W.Dots(n, (.85, .95, .75), .8 * k, "msn")
    X, r = q.uniform(-1, 1, (n, 3)) * (box_[0], box_[1], 1) + (0, 2.0, 0), q.uniform(.005, .017, n)
    z0, v = q.uniform(0, box_[2], n), q.uniform(.12, .32, n)

    def f(t):
        P = X.copy()
        P[:, 0] += .18 * np.sin(t * .7 + z0 * 5)
        P[:, 2] = (z0 - v * t) % box_[2]
        D.set(P, r)
    return f


def s_dark(S, T):
    """Darkness and slow snow; then a fine rod of light, and the camera climbs along it, up and up, until the silk skirt opens above; at its foot two very small people."""
    bb = Q.seabed(.30, 6., rocks=7)
    sn = snow()
    G_ = Q.Sponge((0, 0, 0), 5.2, 1.)
    G_.E.scale = (1.5, 1.5, 1.)
    z, b = Q.ziad((-.95, -.1, 0), .5), Q.burghi()

    def anim(t, lt, u):
        bb(t)
        sn(t)
        G_.set(t)
        G_.L.data.energy = 60
        zi(T, t, z, (.35, -.30, 1.40, -.6, .5), None, ease(seg(lt, .1, .5)), brows=.5, yaw=.3, pitch=-.2)
        bu(T, t, lt, b, .95, -.15, -.5, look=(-.5, .8), wide=.7, nod=-.22)
        k = ease(u)
        cam((lerp(1.0, -1.2, k), lerp(-1.9, -5.6, k), lerp(.35, 2.3, k)), (0, 0, lerp(.5, 2.45, k)), 30, roll=lerp(-.07, .03, k))
        return {}
    return anim


def s_lamp(S, T):
    """Where is he? I see only a broken lamp! He has put a lampshade with tassels on it and pulls a cord; click, click, nothing."""
    bb = Q.hall(.75, 3.4, xs=(-3.6, 3.6))
    G_ = Q.Sponge((.45, .2, 0), 2.6, .95)
    b = Q.burghi()
    SH = K.empty("lsh", (.45, .2, 2.30))
    V.lathe("lsh", [(.20, .34), (.26, .30), (.44, .02), (.46, 0), (.44, -.01), (.25, .28)], Q.mat("lsm", (.80, .34, .03), .8, sss=.3, bump=.3, bscale=50), SH, n=70)
    for i in range(26):
        a = 2 * PI * i / 26
        K.prim("uv_sphere", "lsh", Q.GOLD(), SH, loc=(.45 * math.cos(a), .45 * math.sin(a), -.045), scale=(.014, .014, .04), segments=12, ring_count=8)
    CD = K.prim("cylinder", "cd", Q.GOLD(), None, radius=.006, depth=1., vertices=8)
    KN = K.prim("uv_sphere", "cd", Q.VELV(), None, radius=.035, segments=20, ring_count=14)

    def anim(t, lt, u):
        bb(t)
        G_.set(t)
        p = max(0, math.sin(lt * 5.5)) ** 3 * (u > .25)
        SH.rotation_euler = (0, .10 + .06 * p + .03 * math.sin(lt * 3), 0)
        KN.location = (.02, -.10, 1.30 - .12 * p)
        CD.location, CD.scale = (.02, -.10, 1.82 - .06 * p), (1, 1, 1.0 + .12 * p)
        bu(T, t, lt, b, -.50, .0, .5, look=(.8, .6 - .4 * p), wide=.2, brow=-.5, tilt=.18, arms=(.6, 2.15 - .25 * p), blink=lt - .8)
        cam((lerp(-1.2, .6, u), lerp(-3.7, -3.3, u), lerp(1.0, 1.5, u)), (.05, 0, 1.45), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sponge(S, T):
    """A sponge made of glass. Right up at the silk: through it runs the rod, three threads of light twine in it; an old, half-asleep face opens its eyes."""
    bb = Q.seabed(.5, 4., rocks=0)
    sn = snow(260, 5)
    G_ = Q.Sponge((0, 0, -.6), 3., 1., True)

    def anim(t, lt, u):
        bb(t)
        sn(t)
        G_.set(t)
        G_.L.data.energy = 26
        k = ease(seg(u, .3, .55))
        for q in G_.Y:
            q.scale = (1, 1, max(.12, k * (1 - .9 * (abs(u - .78) < .03))))
        a = lerp(-.9, .35, ease(u))
        cam((2.0 * math.sin(a), -2.0 * math.cos(a), lerp(.9, 1.55, u)), (0, 0, 1.42), 30, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_tall(S, T):
    """Longer than two metres. Ziad measures: a golden tape runs up the rod, a little lamp at every half metre; Burghi stands on Ziad's books and still does not reach the top."""
    bb = Q.hall(.95, 3.4, xs=(-3.4, 3.4))
    G_ = Q.Sponge((.10, .3, 0), 2.45, 1.)
    z, b = Q.ziad((-.85, 0, 0), .5), Q.burghi()
    BK = []
    for i in range(6):
        o = Q.box((.95 + .03 * math.sin(i * 2.2), .10, .055 + .11 * i), (.26, .19, .050), Q.mat("bkk%d" % (i % 3), ((.08, .30, .22), (.62, .10, .03), (.72, .44, .06))[i % 3], .7), None, (0, 0, .2 * math.sin(i * 3)), .01)
        BK.append(o)
    TP = Q.box((0, 0, 0), (.030, .004, .5), Q.GOLD(), None, bev=0)
    TK = [K.prim("uv_sphere", "tk", K.pbr("tk%d" % i, (1, .7, .3), .4, emit=(1, .50, .12), es=0), None, loc=(.36, .02, .5 * (i + 1)), radius=.045, segments=24, ring_count=16) for i in range(4)]

    def anim(t, lt, u):
        bb(t)
        G_.set(t)
        k = ease(seg(u, .05, .7))
        h = max(.02, 2.4 * k)
        TP.location, TP.scale.z = (.36, .06, h / 2), h
        for i, o in enumerate(TK):
            q = seg(h, .5 * (i + 1), .5 * (i + 1) + .1)
            o.active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3 * q
            o.scale = (max(1e-3, q * (1 + .5 * (1 - q))),) * 3
        zi(T, t, z, (.46, -.32, lerp(.85, 1.62, k), -.5, .4), None, ease(seg(lt, .1, .4)), brows=.5, yaw=.35, pitch=-.2 * k, blink=lt - 1.3)
        bu(T, t, lt, b, .95, .10, -.35, z=.66 + .06 * abs(math.sin(lt * 8)) * (u > .4), look=(-.5, .9), wide=.6, nod=-.2, arms=(2.7, 1.0))
        cam((lerp(.8, -.6, u), lerp(-4.2, -4.8, u), lerp(1.0, 1.7, u)), (.08, 0, lerp(1.05, 1.35, u)), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_how(S, T):
    """And how old is it? He stands ready with a cake and one candle; behind him a cart piled with a mountain of candles, just in case."""
    bb = Q.hall(1., 3.2, xs=(-3., 3.))
    b = Q.burghi()
    E, F = Q.cake((0, 0, 0), .52)
    q = np.random.default_rng(3)
    for i in range(90):
        x, y = q.normal(0, .28), q.normal(0, .16)
        zc = .32 + max(0, .62 - 1.5 * math.hypot(x, y * 1.4)) * q.uniform(.3, 1)
        o = K.prim("cylinder", "cnd", Q.mat("cn%d" % (i % 3), ((.95, .84, .58), (.72, .16, .04), (.16, .48, .36))[i % 3], .6, sss=.2), None, loc=(1.05 + x, .75 + y, zc), radius=.026, depth=.30, vertices=16, bevel=.004)
        o.rotation_euler = tuple(q.uniform(-1.4, 1.4, 3))
    Q.box((1.05, .75, .26), (.62, .34, .04), Q.VELV())
    for x in (.60, 1.50):
        K.prim("torus", "whl", Q.GOLD(), None, loc=(x, .42, .15), rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.03)

    def anim(t, lt, u):
        bb(t)
        E.location = (.0, -.62, .84 + .01 * math.sin(lt * 5))
        E.rotation_euler = (0, .03 * math.sin(lt * 4), lt * .2)
        bu(T, t, lt, b, -.05, 0, .1, look=(.3 * math.sin(lt * 2), .7), wide=.5, brow=.6, nod=-.08, arms=(1.35, 1.35), blink=lt - .7)
        cam((lerp(-1.0, .5, u), lerp(-3.4, -3.0, u), 1.45), (.25, 0, 1.05), 27, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_ice(S, T):
    """About eleven thousand years: as old as the end of the ice age. The number stands frozen in a block of ice; the ice cracks and melts away and the number is free."""
    K.world((.030, .060, .055), 1)
    Q.shaft(40)
    sn = snow(500, 8)
    ic = Q.mat("ics", (.16, .42, .36), .45, bump=.5, bscale=4, sss=.2)
    K.prim("plane", "gr", ic, None, loc=(0, 6, 0), size=60)
    q = random.Random(4)
    for i in range(16):
        x, y = q.uniform(-9, 9), q.uniform(4, 13)
        o = K.prim("cone", "ib", ic, None, loc=(x, y, .8), radius1=q.uniform(1, 2.4), radius2=.1, depth=q.uniform(1.8, 5), vertices=7)
        o.rotation_euler = (q.uniform(-.2, .2), q.uniform(-.2, .2), q.uniform(0, 6))
    V.digits("11000", Q.NUM(), 1.25, .14, .02, None, (0, 0, .38))
    g = K.pbr("icb", (.40, .90, .74), .10, coat=1., alpha=.30, bump=.6, bscale=5)
    BL = [Q.box((-1.28 + .64 * i, 0, .80), (.315, .34, .72), g, None, (0, 0, 0), .05) for i in range(5)]
    PD = K.prim("cylinder", "pud", K.pbr("pdm", (.10, .42, .34), .03, coat=1., alpha=.7), None, loc=(0, 0, .012), radius=1, depth=.02, vertices=70)
    K.light("AREA", (-2.6, -3.4, 3.2), 130, (1, .80, .50), 1.4, (0, 0, .8)).visible_glossy = False
    K.light("AREA", (2.4, 2.4, 2.4), 240, (.25, 1, .72), 1.4, (0, 0, .8)).visible_glossy = False

    def anim(t, lt, u):
        sn(t)
        for i, o in enumerate(BL):
            k = ease(seg(u, .20 + .07 * i, .55 + .07 * i))
            o.scale = (o.scale.x, o.scale.y, max(.004, 1 - k))
            o.location.z = .72 * max(.004, 1 - k) + .02
            o.hide_render = k >= .995
        k = ease(seg(u, .2, .9))
        PD.scale = (.3 + 1.9 * k, .2 + .9 * k, 1)
        cam((lerp(-1.6, 1.1, u), lerp(-4.0, -4.9, u), lerp(.7, 1.5, u)), (0, 0, .92), 27, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_did(S, T):
    """And what did it do all this time? He rolls in circles round the rod, looks at it from below, from above, on one wheel; it only stands there and glows."""
    bb = Q.seabed(.75, 5., rocks=5)
    sn = snow(260, 9)
    G_ = Q.Sponge((0, .4, 0), 2.6, 1., True)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        sn(t)
        G_.set(t)
        for i, q in enumerate(G_.Y):
            q.scale = (1, 1, .45 if u < .75 else .12)
        a = lerp(-2.5, .55, ease(u))
        x, y = 1.05 * math.sin(a), .4 - 1.05 * math.cos(a)
        bu(T, t, lt, b, x, y, a + PI if u < .7 else lerp(a + PI, .55 + 1.3, seg(u, .7, .9)), look=(.3, .8), wide=.5, brow=-.4, nod=-.2, tilt=.12 * math.sin(lt * 3), arms=(1.6, 1.4 + .6 * T.amp(t, "B")), blink=lt - 1.6)
        cam((lerp(.6, -.5, u), lerp(-4.0, -3.7, u), lerp(1.8, 1.2, u)), (.15, .2, 1.28), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_writing(S, T):
    """It was writing. The rod cut across, as big as a square: ring round ring, cold ones blue-green, warm ones amber; out of the middle a small light runs from ring to ring and draws the curve of the warmth of the sea in the air."""
    K.world((.008, .020, .018), 1)
    Q.shaft(40, k=.4)
    sn = snow(260, 11)
    q = np.random.default_rng(6)
    n = 26
    T_ = .5 + .45 * np.sin(np.linspace(0, 7.5, n)) * np.linspace(.6, 1, n) + q.normal(0, .06, n)
    RG = []
    for i in range(n):
        c = TB.mix((.01, .34, .30), (1., .36, .03), float(np.clip(T_[i], 0, 1)))
        m = K.pbr("rg%d" % i, tuple(c), .25, coat=.6, emit=tuple(c), es=.12)
        o = K.prim("cylinder", "rg", m, None, loc=(0, 0, .30 - .010 * i), radius=.10 + .085 * i, depth=.05, vertices=120, bevel=.008)
        RG.append((o, m))
    P = [(.10 + .085 * i, .62 + .85 * float(np.clip(T_[i], 0, 1))) for i in range(n)]
    CV = [K.prim("uv_sphere", "cv", Q.LAMP(2.2), None, loc=(x, 0, z), radius=.022, segments=16, ring_count=10) for x, z in P]
    LK = [K.tube("cv", [(P[i][0], 0, P[i][1]), (P[i + 1][0], 0, P[i + 1][1])], .009, Q.LAMP(1.4)) for i in range(n - 1)]
    PN = K.prim("uv_sphere", "pn", Q.LAMP(5), None, radius=.05, segments=24, ring_count=16)
    L = K.light("POINT", (0, 0, 1), 30, (1, .72, .34), .1)
    K.light("AREA", (-2.5, -3, 4), 190, (1, .85, .6), 1.8, (.8, 0, .3)).visible_glossy = False

    def anim(t, lt, u):
        sn(t)
        k = ease(seg(u, .06, .92)) * (n - 1)
        i = min(n - 2, int(k))
        f = k - i
        x, z = lerp(P[i][0], P[i + 1][0], f), lerp(P[i][1], P[i + 1][1], f)
        PN.location, L.location = (x, 0, z), (x, -.12, z)
        for j, o in enumerate(CV):
            o.hide_render = j > k
        for j, o in enumerate(LK):
            o.hide_render = j + .5 > k
        for j, (o, m) in enumerate(RG):
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .12 + 1.1 * math.exp(-(j - k) ** 2 / 1.5)
        cam((x + lerp(-.8, .5, u), lerp(-2.6, -4.6, ease(u)), lerp(1.7, 2.3, u)), (lerp(.3, 1.05, u), 0, lerp(.62, .72, u)), 30, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_diary(S, T):
    """The longest diary in the world, and nothing but the weather! A paper roll runs out of the hall over him: snowflake, cloud, drop, sun, and again; he reads and his eyelids fall."""
    bb = Q.hall(1., 3.2, xs=(-3.2, 3.2))
    b = Q.burghi()
    pp = Q.mat("dpp", (.90, .76, .46), .85, sss=.2, bump=.15, bscale=25)
    nu, nv = 150, 8
    PG = K.mesh("dpg", [(0, 0, 0)] * (nu * nv), [(j * nu + i, j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu - 1)], pp)
    ink = [Q.mat("dk0", (.02, .24, .20), .6), Q.mat("dk1", (.70, .20, .02), .6)]
    IC = []
    for i in range(18):
        E = K.empty("ic", (0, 0, 0))
        k = i % 4
        if k == 0:                                                        # a snowflake
            for a in range(3):
                Q.box((0, 0, 0), (.085, .006, .009), ink[0], E, (0, a * PI / 3, 0), 0)
                for s in (-1, 1):
                    o = Q.box((s * .06 * math.cos(a * PI / 3), 0, -s * .06 * math.sin(a * PI / 3)), (.022, .006, .007), ink[0], E, (0, a * PI / 3 + PI / 2, 0), 0)
        elif k == 1:                                                      # a cloud
            for x, z, r in ((-.05, -.01, .035), (0, .015, .05), (.05, -.01, .038)):
                K.prim("uv_sphere", "ic", ink[0], E, loc=(x, 0, z), scale=(r, .008, r), segments=20, ring_count=12)
        elif k == 2:                                                      # a sun
            K.prim("uv_sphere", "ic", ink[1], E, scale=(.042, .008, .042), segments=24, ring_count=14)
            for a in range(8):
                Q.box((.072 * math.cos(a * PI / 4), 0, -.072 * math.sin(a * PI / 4)), (.016, .006, .006), ink[1], E, (0, a * PI / 4, 0), 0)
        else:                                                             # drops
            for x, z in ((-.04, .02), (.01, -.03), (.05, .03)):
                K.prim("uv_sphere", "ic", ink[0], E, loc=(x, 0, z), rot=(0, .25, 0), scale=(.012, .007, .032), segments=16, ring_count=12)
        IC.append(E)

    def path(s):
        """Along the roll: out of the right side, over his claws, down to the floor on the left."""
        x = 2.6 - s * 1.0
        z = 1.05 + .16 * math.sin(s * 1.9) + .55 * max(0, .0 - x + .0) * 0
        if x < -.9:
            z -= .9 * ease(seg(-x, .9, 2.0))
        return x, z

    def anim(t, lt, u):
        bb(t)
        X = np.zeros((nv, nu, 3))
        for i in range(nu):
            s = 5.4 * i / (nu - 1)
            x, z = path(s)
            z += .02 * math.sin(s * 6 - lt * 6)
            for j in range(nv):
                q = j / (nv - 1) - .5
                X[j, i] = (x, -.62 - .05 * math.sin(s * 3 - lt * 2), z + .30 * q)
        PG.data.vertices.foreach_set("co", X.reshape(-1).astype(np.float32))
        PG.data.update()
        for i, E in enumerate(IC):
            s = (i * .30 + lt * .95) % 5.4
            x, z = path(s)
            E.location = (x, -.64 - .05 * math.sin(s * 3 - lt * 2), z + .02 * math.sin(s * 6 - lt * 6))
        d = seg(u, .55, .95)
        bu(T, t, lt, b, -.05, .0, .05, look=(.5 * math.sin(lt * 5) * (1 - d), -.8), wide=lerp(.5, 0, d), brow=lerp(.3, -.5, d), nod=.10 + .14 * d + .03 * math.sin(lt * 3), arms=(1.3, 1.3), blink=0 if d > .6 else lt - 1.4)
        cam((lerp(.9, -.5, u), lerp(-3.4, -3.0, u), lerp(1.7, 1.4, u)), (.05, 0, 1.18), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_day(S, T):
    """Even this old one, his day will come. The light in the rod sinks to a glow and comes back once more, slowly, like breath; Ziad lays a hand on the glass."""
    bb = Q.seabed(.42, 6., rocks=4)
    sn = snow(420, 13)
    G_ = Q.Sponge((.45, .1, 0), 2.7, 1., True)
    z = Q.ziad((-.42, -.05, 0), .9)

    def anim(t, lt, u):
        bb(t)
        sn(t)
        G_.set(t)
        k = .5 + .5 * math.cos(2 * PI * u)
        G_.L.data.energy = lerp(5, 34, k)
        for q in G_.Y:
            q.scale = (1, 1, lerp(.10, .55, k))
        zi(T, t, z, (.16, -.60, 1.30, -.8, .2), None, ease(seg(u, .1, .4)), brows=0, yaw=.1, pitch=-.10, blink=lt - 1.2)
        cam((lerp(-1.3, .3, u), lerp(-3.4, -3.8, u), lerp(1.2, 1.5, u)), (.05, 0, 1.38), 27, roll=lerp(-.03, .03, u))
        return {}
    return anim


def s_door(S, T):
    """And the little one at the door says: my day does not come! Far outside, in front of the great gate, behind the velvet rope, one tiny lamp bobs up and down with a card as big as itself; Burghi peeks through the gap."""
    bb = Q.seabed(.6, 2., rocks=5)
    D = Q.Door()
    Q.carpet(-6, 2.2)
    RP = Q.Rope()
    b = Q.burghi()
    J = Pd.Jelly(.34)
    CD = Q.card(None, 1.5)
    KL = K.light("POINT", (0, -1.4, 1.3), 9, (1, .42, .14), .12)
    KL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        RP.set(0, t)
        D.set(.30 + .06 * math.sin(lt * 1.5))
        J.E.location = (.35, -1.25, 1.12 + .10 * math.sin(lt * 3.4 + .6))
        J.E.rotation_euler = (.1 * math.sin(lt * 2), .12 * math.sin(lt * 1.6), 0)
        J.set(t, None, 0)
        KL.location = (.35, -1.45, 1.15 + .10 * math.sin(lt * 3.4 + .6))
        CD.location, CD.rotation_euler = (.35, -1.62, .74 + .10 * math.sin(lt * 3.4 + .3)), (0, .08 * math.sin(lt * 2), 0)
        bu(T, t, lt, b, -.42, 1.35, .25, look=(.6, -.5), wide=.3, brow=-.7, tilt=.22, arms=(.6, 1.5 + .6 * T.amp(t, "B")), blink=lt - 1.1)
        cam((lerp(1.5, -.4, ease(u)), lerp(-4.6, -5.4, u), lerp(.8, 1.4, u)), (.02, 0, lerp(1.10, 1.35, u)), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim
