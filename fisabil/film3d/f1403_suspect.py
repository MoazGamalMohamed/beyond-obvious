"""FILM 14, scene 3: the first suspect.

Lines: 0 B I know him! We are above an old volcano! He did it! | 1 Z many scientists thought so | 2 Z let the thermometer down to the bottom | (the line runs out) 3 B strange! The water at the bottom is cold! |
4 Z if it had been a volcano, the water would be hot | 5 B and where is its ash? And where is its lava? | 6 Z no ash here and no lava | 7 B then he is innocent! Sorry, volcano! | 8 Z innocent... but he knows something
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Smithsonian Magazine"), (3, 3, "EARTH Magazine"), (6, 6, "IFLScience")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_caught)), dict(t0=w(1) - .3, f=live(s_sweat)), dict(t0=w(2) - .3, f=live(s_reel)), dict(t0=T.we(2) + .25, f=live(s_down)), dict(t0=w(3) - .3, f=live(s_cold)), dict(t0=w(4) - .3, f=live(s_bath)),
            dict(t0=w(5) - .3, f=live(s_search)), dict(t0=w(6) - .3, f=live(s_clean)), dict(t0=w(7) - .3, f=live(s_free)), dict(t0=w(8) - .3, f=live(s_knows))]


def s_caught(S, T):
    """I know him! Burghi hauls the suspect over the rim on a rope: a small round volcano, tied up, stumbling, eyes like plates."""
    W_ = L.Country("day", c=(.5, 11), r=(10, 8.6), seed=4., grass=900, clear=((-3, 3.4), (-9, 2.2)))
    b = L.burghi()
    VO = L.Volcano((1., 0, 0), -.3, .95)
    rp = K.tube("lrp", [(0, 0, 0)] * 7, .018, L.ROPE())

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = ease(seg(u, .02, .55))
        bx, vx = lerp(.5, -.72, k), lerp(2.1, .72, ease(seg(u, .08, .62)))
        st = seg(u, .02, .1) * (1 - seg(u, .5, .62))
        bu(T, t, lt, b, bx, -.15, lerp(-1.0, .25, ease(seg(u, .5, .7))), z=W_.h(bx, -.15) + .03 * abs(math.sin(lt * 9)) * st, look=(.5, 0), brow=-.8, wide=.6, arms=(1.0, lerp(1.1, 2.0, seg(u, .6, .75))), blink=lt - 1.)
        VO.w = Vector((vx, .05, 0)), .95
        VO.E.location = (vx, .05, W_.h(vx, .05) + .05 * abs(math.sin(lt * 7)) * st)
        VO.E.rotation_euler.y = -.14 * st * math.sin(lt * 7)
        VO.set(t, (-.6 + .4 * math.sin(lt * 4), 0), 1., .6 * T.amp(t, "B") * 0 + .2, 1., .5, -.8)
        h = bpy.data.objects.get("lvis")
        a, e = Vector((bx + .30, -.42, W_.h(bx, 0) + .72)), VO.E.matrix_world @ Vector((-.42, -.28, .30))
        for i, p in enumerate(rp.data.splines[0].bezier_points):
            q = i / 6
            p.co = a.lerp(e, q) - Vector((0, 0, .10 * math.sin(PI * q) * (1 - .6 * st)))
        cam((lerp(1.3, -.5, ease(u)), lerp(-4.1, -3.5, u), lerp(1.7, 1.3, u)), (lerp(.75, .05, ease(u)), 0, lerp(1.2, 1.08, u)), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_sweat(S, T):
    """Many scientists thought so. The suspect from near: sweat runs down his slopes, the eyes go from left to right, a small nervous puff."""
    W_ = L.Country("day", c=(-1, 12), r=(10, 8.6), seed=4., grass=700, clear=((-3, 3), (-9, 2.2)))
    h0 = W_.h(0, 0)
    VO = L.Volcano((0, 0, h0), .1, 1.05)
    z = L.ziad((.98, .35, W_.h(.98, .35)), -.75)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        VO.set(t, (.9 * math.sin(lt * 2.6), .1 * math.cos(lt * 2)), .8, .12 + .08 * math.sin(lt * 14), 1., .7 * (math.sin(lt * 3) > .2) + .2, -1.)
        zi(T, t, z, (.44, -.34, 1.00, -.9, .4), (-.34, -.38, 1.05, -.6, .5), ease(seg(lt, .1, .5)), brows=.3, yaw=-.25, pitch=.16, lean=.14, blink=lt - 1.)
        cam((lerp(-.95, .25, u), lerp(-2.5, -2.2, u), h0 + lerp(.75, 1.15, u)), (.26, 0, h0 + .88), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_reel(S, T):
    """Let the thermometer down to the bottom. The end of the pier: Burghi at a wooden reel, the big thermometer hangs from the line and dips into the red water."""
    W_ = L.Country("day", c=(0, 10), r=(11, 10), seed=4., grass=500)
    L.jetty(0, -2.4, 1.2, w=.9)
    b, z = L.burghi(), L.ziad((.74, .62, .34), -.9)
    RL = K.empty("rel", (.02, .20, .34))
    for s in (-1, 1):
        K.tube("rl", [(s * .24, -.20, 0), (s * .21, 0, .52), (s * .24, .20, 0)], .024, L.WOOD(), RL)
    DR = K.empty("drm", (0, 0, .52), RL)
    K.prim("cylinder", "rl", L.WOOD(), DR, rot=(0, PI / 2, 0), radius=.03, depth=.62, vertices=20)
    for s in (-1, 1):
        K.prim("cylinder", "rl", L.WOOD(), DR, loc=(s * .165, 0, 0), rot=(0, PI / 2, 0), radius=.19, depth=.02, vertices=40, bevel=.005)
    for i in range(11):
        K.prim("torus", "rl", L.ROPE(), DR, loc=(-.145 + .029 * i, 0, 0), rot=(0, PI / 2, 0), major_radius=.125, minor_radius=.016, major_segments=40)
    K.prim("cylinder", "rl", L.ORNG(), DR, loc=(-.33, 0, .10), rot=(0, PI / 2, 0), radius=.020, depth=.10, vertices=18)
    K.prim("cube", "rl", L.WOOD(), DR, loc=(-.29, 0, .05), scale=(.010, .018, .06), size=2, bevel=.004)
    TH = L.Thermo((0, 1.35, 1), .85)
    TH.E.rotation_euler.z = 0
    A = K.tube("bm", [(0, .25, .36), (0, .9, 1.35), (0, 1.35, 1.62)], .030, L.WOOD())
    ln = K.tube("lin", [(0, 0, 0)] * 3, .008, L.ROPE())

    def anim(t, lt, u):
        zt = lerp(.42, -.95, ease(seg(u, .25, 1.)))
        rg = max(0, u - .30)
        W_.wave(lambda X, Y: .006 * np.sin(X * 2.1 + t) * np.sin(Y * 1.7) + .030 * min(1, rg * 6) * np.sin(16 * np.hypot(X, Y - 1.35) - lt * 9) * np.exp(-1.6 * np.hypot(X, Y - 1.35)))
        W_.grass.set(t)
        TH.E.location, TH.E.rotation_euler = (0, 1.35, zt), (0, .05 * math.sin(lt * 3), .25 * math.sin(lt * 1.2))
        DR.rotation_euler.x = -9 * ease(seg(u, .25, 1.))
        for p, q in zip(ln.data.splines[0].bezier_points, ((0, .32, .86), (0, 1.35, 1.62), (0, 1.38, zt + .92))):
            p.co, p.handle_left_type, p.handle_right_type = q, "VECTOR", "VECTOR"
        bu(T, t, lt, b, .10, -.42, 2.2, z=.34, look=(.4, -.3), wide=.3, brow=-.3, arms=(1.1, 1.2 + .5 * math.sin(DR.rotation_euler.x)), blink=lt - 1.3)
        L.visor(0)
        zi(T, t, z, (.42, -.30, 1.15, -.9, .3), None, ease(seg(lt, .1, .5)), brows=.2, yaw=.35, pitch=.10, blink=lt - .9)
        cam((lerp(-2.7, -2.0, u), lerp(-2.7, -2.4, u), lerp(1.75, 1.45, u)), (.05, .45, lerp(1.10, 1.0, u)), 31, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_down(S, T):
    """The line runs out. We fall with the thermometer: first rust red light, then dark green, then nearly black; metre marks rush by, the column falls and falls."""
    K.world((.012, .020, .012), 1)
    m = K.pbr("bck", (0, 0, 0), 1., emit=(.30, .03, .004), es=1.)
    bk = K.prim("plane", "bck", m, None, loc=(0, 9, 0), rot=(PI / 2, 0, 0), size=60)
    KY = K.light("AREA", (-1.6, -2.2, 2.4), 90, (1, .55, .30), 1.6, (0, 0, .3))
    K.light("AREA", (2.2, -1.4, .2), 26, (.40, 1, .75), 1.2, (0, 0, .4))
    TH = L.Thermo((0, 0, 0), 1.)
    ln = K.tube("lin", [(0, .06, 1.08), (.01, .06, 3), (0, .06, 9)], .010, L.ROPE())
    D = W.Dots(420, (.80, .90, .60), .5, "sno")
    q = np.random.default_rng(3)
    X = q.uniform((-4, -.8, 0), (4, 6, 9), (420, 3))
    n = 26                                                                             # marks on the rope
    MK = [K.prim("torus", "mrk", L.ORNG() if i % 5 else L.CREAM(), None, loc=(0, .06, 0), major_radius=.030, minor_radius=.016) for i in range(8)]

    def anim(t, lt, u):
        s = 26 * ease(seg(u, -.1, .92))
        c = [lerp(lerp(a, b_, seg(u, .15, .45)), d, seg(u, .45, .85)) for a, b_, d in zip((.42, .035, .004), (.03, .12, .06), (.002, .012, .012))]
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*c, 1)
        KY.data.energy = lerp(100, 34, seg(u, .1, .8))
        KY.data.color = [lerp(a, b_, seg(u, .15, .6)) for a, b_ in zip((1, .50, .25), (.70, 1, .75))]
        P = X.copy()
        P[:, 2] = (X[:, 2] + s) % 9 - 3.6
        D.set(P, np.full(420, .011))
        for i, o in enumerate(MK):
            o.location.z = 1.2 + (i * .6 + s) % 4.8
        TH.set(lerp(.78, .13, ease(seg(u, .12, .88))))
        k = 1 - seg(u, .84, .95)
        TH.E.rotation_euler = (.05 * math.sin(lt * 5) * k, .08 * math.sin(lt * 3.1) * k, .55 * math.sin(lt * 1.3) * k)
        TH.E.location.z = -.06 * math.exp(-max(0, u - .92) * 40) * (u > .92)
        cam((lerp(-1.1, .75, u), lerp(-2.7, -1.9, ease(u)), lerp(1.5, .35, u)), (.02, 0, lerp(.75, .48, u)), 31, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_cold(S, T):
    """The water at the bottom is cold! He has it back: cold drops, small ice on his claw as he touches the bulb; he shakes himself from the feet to the helmet."""
    W_ = L.Country("day", c=(-1, 11), r=(11, 10), seed=4., grass=700, clear=((-3, 3), (-9, 2)))
    h0 = W_.h(0, 0)
    b = L.burghi()
    TH = L.Thermo((.56, -.52, h0 + .35), .95)
    TH.set(.13)
    DR = [K.prim("ico_sphere", "drp", L.mat("vdr", (.65, .95, .90), .05, coat=1., alpha=.75), None, radius=.014, subdivisions=2) for _ in range(10)]

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = seg(u, .30, .36) * (1 - seg(u, .72, .80))
        TH.E.location = (.52, -.50, h0 + .42 + .01 * math.sin(lt * 3))
        TH.E.rotation_euler = (0, .10 + .03 * k * math.sin(lt * 40), .25)
        for i, o in enumerate(DR):
            q = (lt * 1.1 + i * .31) % 1
            o.location = (.52 + .10 * math.sin(i * 2.3), -.55, h0 + .40 - .6 * q * q)
        bu(T, t, lt, b, -.12, 0, .15 + .02 * k * math.sin(lt * 44), z=h0, look=(.55, .0), wide=.9, brow=.7, shake=k, arms=(lerp(2.3, 1.2, k), 1.45), tilt=.05 * k * math.sin(lt * 38), blink=lt - 1.2)
        L.visor(0)
        cam((lerp(-.7, .55, u), lerp(-2.8, -2.4, u), h0 + lerp(1.1, 1.3, u)), (.12, 0, h0 + 1.02), 31, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_bath(S, T):
    """If it were a volcano, the water would be hot. In thought: the lake is a steaming bath, Burghi sits in it to the chin with a rubber duck, and slowly turns red."""
    W_ = L.Country("dusk", (.02, .22, .16), c=(0, 7), r=(9, 7.4), seed=2., grass=700, k=1.1)
    b = L.burghi()
    M = L.Mist(44, (1, .90, .66), .055, .10, 5)
    q = np.random.default_rng(2)
    x, y, p, s = q.uniform(-4.5, 4.5, 44), q.uniform(.8, 9, 44), q.uniform(0, 1, 44), q.uniform(.35, .8, 44)
    DU = K.empty("dck", (.75, .75, 0))
    ye = L.mat("dcy", (.92, .52, .02), .35, coat=.6)
    K.prim("uv_sphere", "dk", ye, DU, loc=(0, 0, .05), scale=(.15, .19, .11), segments=36, ring_count=24)
    K.prim("uv_sphere", "dk", ye, DU, loc=(0, -.10, .20), radius=.095, segments=36, ring_count=24)
    K.prim("uv_sphere", "dk", L.ORNG(), DU, loc=(0, -.20, .185), scale=(.045, .045, .016), segments=20, ring_count=12)
    for a in (-1, 1):
        K.prim("uv_sphere", "dk", Q.BLACK(), DU, loc=(a * .042, -.175, .225), radius=.014, segments=14, ring_count=10)
    B = W.Dots(120, (.30, .75, .55), .06, "bbs")
    bx, by, bp = q.uniform(-2.6, 2.6, 120), q.uniform(-.1, 4.5, 120), q.uniform(0, 1, 120)

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .018 * np.sin(X * 4 + lt * 5) * np.sin(Y * 4.6 - lt * 4.4) + .010 * np.sin(X * 9 - lt * 7))
        W_.grass.set(t)
        a = (p + lt * .22) % 1
        M.set([(x[i] + .2 * math.sin(a[i] * 5 + i), y[i], .1 + 1.7 * a[i]) for i in range(44)], s * np.minimum(1, a * 5) * np.minimum(1, (1 - a) * 2.5), .8)
        c = (bp + lt * 1.4) % 1
        B.set(np.stack([bx, by, .012 + 0 * c], 1), .045 * np.sin(PI * c))
        bu(T, t, lt, b, -.20, 1.0, .12, z=-.62 + .015 * math.sin(lt * 2), look=(.3 * math.sin(lt), .1), wide=lerp(0, .9, seg(u, .5, .7)), brow=lerp(.2, .8, seg(u, .5, .7)), tilt=.10 * math.sin(lt * 1.4), arms=(2.0, 2.0), blink=lt - .7)
        L.visor(0)
        DU.location, DU.rotation_euler = (.72 + .08 * math.sin(lt * .9), .72, .02 * math.sin(lt * 4)), (.08 * math.sin(lt * 3), .10 * math.sin(lt * 2.4), .6 + .5 * math.sin(lt * .8))
        cam((lerp(1.2, -.5, u), lerp(-2.2, -1.8, u), lerp(1.25, .95, u)), (.12, 1, lerp(.55, .62, u)), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_search(S, T):
    """And where is its ash? And its lava? Nose near the ground, with the glass he crawls through the grass; his eye behind it as big as a football; a small beetle looks back."""
    W_ = L.Country("day", c=(0, 12), r=(10, 8), seed=4., grass=1500, clear=((-1.1, 1.1), (-9, 1.2)), k=1.05)
    h0 = W_.h(0, 0)
    b = L.burghi()
    LN = Q.lens(None, 1.75)
    ST = R.rock(None, .30, 4, (.10, .13, .08), sub=4)
    ST.location, ST.scale = (.42, -1.05, h0 + .24), (1, .8, 1)
    BT = K.empty("btl", (.30, -1.05, h0 + .53))
    BT.scale = (1.25,) * 3
    K.prim("uv_sphere", "be", L.mat("bee", (.02, .30, .16), .2, .5, coat=1.), BT, loc=(0, 0, .04), scale=(.060, .080, .045), segments=36, ring_count=22)
    K.prim("uv_sphere", "be", L.mat("beh", (.04, .05, .02), .3, coat=.6), BT, loc=(0, -.08, .035), radius=.032, segments=24, ring_count=16)
    lg = [K.tube("be", [(s * .03, y, .03), (s * .09, y - .01, .055), (s * .115, y - .02, 0)], .007, L.mat("beh", ()), BT) for s in (-1, 1) for y in (-.04, 0, .045)]
    an = [K.tube("be", [(s * .012, -.10, .05), (s * .035, -.14, .085), (s * .06, -.15, .10)], .005, L.mat("beh", ()), BT) for s in (-1, 1)]

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        x = lerp(-.55, .18, ease(seg(u, .0, .75)))
        bu(T, t, lt, b, x, 0, .2, z=h0 - .06 + .02 * abs(math.sin(lt * 5)), look=(.25, -.6), wide=.8, brow=-.5, nod=.22, tilt=.10 * math.sin(lt * 3), arms=(1.15, 1.0), blink=9)
        L.visor(0)
        LN.location, LN.rotation_euler = (x + .10 + .05 * math.sin(lt * 2), -.66, h0 + 1.10), (.35, .12 * math.sin(lt * 2), .05)
        BT.location.x, BT.rotation_euler.z = lerp(.62, .34, seg(u, .2, .5)), lerp(-1.3, 2.7, ease(seg(u, .55, .68)))
        for i, o in enumerate(lg):
            o.rotation_euler.x = .3 * math.sin(lt * 18 + i * 2) * (1 - seg(u, .5, .55))
        cam((lerp(-.5, .95, u), lerp(-2.5, -2.2, u), h0 + lerp(.75, .95, u)), (lerp(.0, .16, u), -.3, h0 + lerp(.86, .82, u)), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_clean(S, T):
    """No ash here, and no lava. Ziad runs a white cloth over a great leaf and shows it: clean, only one drop of dew runs off."""
    W_ = L.Country("day", c=(-2, 12), r=(10, 8), seed=5., grass=900, clear=((-2.6, 2.6), (-9, 2.4)))
    h0 = W_.h(0, 0)
    z = L.ziad((0, .1, h0), .15)
    LF = []
    gm = L.mat("bnl", (.05, .30, .04), .45, bump=.3, bscale=12, col2=(.14, .42, .05), cscale=2.5, coat=.3, sss=.2)
    for i, (x, y, a, r) in enumerate(((.95, .35, -.5, 1.), (1.25, .75, -1.3, 1.15), (.78, .95, .3, 1.1), (1.5, .3, -.2, .8), (-1.35, .7, .9, 1.))):
        E = K.empty("bn", (x, y, W_.h(x, y)))
        E.rotation_euler.z, E.scale = a, (r,) * 3
        n, m = 26, 11
        v = [(.21 * math.sin(PI * min(1, .06 + .94 * j / (n - 1))) ** .6 * (i_ / 5 - 1) * (1 + .05 * math.sin(j * 2.1)), -1.15 * (j / (n - 1)) ** 1.25 * .75, .25 + 1.25 * math.sin(1.9 * j / (n - 1)) + .06 * abs(i_ / 5 - 1)) for j in range(n) for i_ in range(m)]
        o = K.mesh("bnl", v, [(j * m + i_, j * m + i_ + 1, (j + 1) * m + i_ + 1, (j + 1) * m + i_) for j in range(n - 1) for i_ in range(m - 1)], gm, E)
        K.tube("bnl", [(0, 0, -.05), (0, -.02, .3), (0, -.14, .95), (0, -.55, 1.45), (0, -.83, 1.38)], .014, gm, E, [1.6, 1.4, 1, .7, .3])
        LF.append(E)
    n = 13
    CL = K.mesh("clt", [(0, 0, 0)] * n * n, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("clt", (.93, .90, .80), .9, bump=.3, bscale=70))
    CL.modifiers.new("s", "SUBSURF").render_levels = 2

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        for i, E in enumerate(LF):
            E.rotation_euler.x = .03 * math.sin(t * 1.4 + i)
        k = ease(seg(u, .32, .52))
        w = .08 * math.sin(lt * 7) * (1 - k)
        H = (lerp(.50, .34, k) + w, lerp(-.30, -.44, k), lerp(1.28, 1.30, k), -.9, .45)
        zi(T, t, z, H, (-.32, -.36, 1.12, -.8, .4), ease(seg(lt, 0, .3)), brows=.4, yaw=lerp(.3, 0, k), pitch=.05, blink=lt - 1.4)
        P = []
        for j in range(n):
            for i in range(n):
                a, d = (i / (n - 1) - .5) * .34, j / (n - 1) * .36
                P.append((H[0] + a, H[1] - .06 + .025 * math.sin(a * 28 + t * 2) * (j / n), h0 + H[2] + .06 - d))
        for v, p in zip(CL.data.vertices, P):
            v.co = p
        CL.data.update()
        cam((lerp(-.8, .55, u), lerp(-2.6, -2.2, u), h0 + lerp(1.25, 1.45, u)), (.18, 0, h0 + 1.30), 31, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_free(S, T):
    """Then he is innocent! Sorry, volcano! The rope falls, Burghi pats his slope; the volcano blushes, breathes out, and out comes one round happy smoke ring."""
    W_ = L.Country("day", c=(.5, 11.4), r=(10, 8.6), seed=4., grass=900, clear=((-3, 3), (-9, 2.2)))
    h0 = W_.h(.55, .1)
    b = L.burghi()
    VO = L.Volcano((.55, .1, h0), -.15, .95, rope=False)
    ro = [K.prim("torus", "vrp", L.ROPE(), None, loc=(.55, .1, 1), major_radius=.60, minor_radius=.020, major_segments=90) for i in range(3)]
    rg = K.prim("torus", "rng", K.pbr("rng", (.95, .88, .66), 1., alpha=.55, emit=(1, .9, .6), es=.2), None, major_radius=.20, minor_radius=.055, major_segments=60)
    rg.visible_shadow = False

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        f = seg(u, .10, .24) ** 2
        for i, o in enumerate(ro):
            z = lerp(.30 + .045 * i, .03 + .03 * i, f)
            r = lerp(VO.rad(z / .95) * .95 * 1.03 + .012, .93 + .05 * i, f)
            o.location.z, o.scale = h0 + z, (r / .60, r / .60, 1)
        j = seg(u, .28, .40) * (1 - seg(u, .52, .62))
        VO.set(t, (-.5, .2), .3, .25 + .5 * seg(u, .5, .56) * (1 - seg(u, .66, .72)), 1 - seg(u, .2, .4), .12, 0, squash=.10 * math.sin(lt * 9) * j)
        g = seg(u, .55, 1.)
        rg.location, rg.scale = (.55 + .10 * g, .1, h0 + 1.05 + 1.0 * g), ((.5 + 1.3 * g) * (g > 0) + 1e-3,) * 3
        rg.rotation_euler = (.35 * math.sin(lt * 2), .2, 0)
        p = seg(u, .30, .40)
        bu(T, t, lt, b, -.62, -.05, .55, z=W_.h(-.62, -.05), look=(.5, .1), wide=.4, brow=.5, tilt=.10 * math.sin(lt * 3), nod=.10 * seg(u, .6, .7), arms=(1.1, lerp(1.0, 1.75 + .25 * math.sin(lt * 9), p)), blink=lt - 1.1)
        L.visor(0)
        cam((lerp(-1.1, .6, u), lerp(-3.3, -2.9, u), h0 + lerp(.95, 1.35, u)), (.05, 0, h0 + lerp(.85, .98, u)), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_knows(S, T):
    """Innocent, but he knows something. Ziad squats down before him; the volcano looks away, whistles without a sound... and under his foot a crack in the ground glows gold for one breath."""
    W_ = L.Country("dusk", c=(0, 12), r=(10, 8.6), seed=4., grass=900, clear=((-3, 3), (-9, 2.2)), k=1.9)
    h0 = W_.h(.45, .1)
    VO = L.Volcano((.45, .1, h0), .1, 1.0, rope=False)
    z = L.ziad((-.72, .05, W_.h(-.72, .05)), .85)
    gm = K.pbr("crk", (.3, .12, .01), .6, emit=(1, .46, .06), es=2.)
    q = random.Random(2)
    for k in range(5):
        a = -1.2 - .22 * k * (1 if k % 2 else -1)
        P = [(.45 + (.70 + .20 * i) * math.cos(a) + q.uniform(-.04, .04), .1 + (.70 + .20 * i) * math.sin(a) + q.uniform(-.04, .04)) for i in range(6)]
        K.tube("crk", [(x, y, W_.h(x, y) + .001) for x, y in P], .016, gm, None, [1., 1.2, .9, .7, .5, .1])
    LI = K.light("POINT", (.55, -1.0, h0 + .18), 0, (1, .50, .10), .12)
    LI.visible_glossy = False

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        g = math.sin(PI * seg(u, .52, .98)) ** 1.5
        gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .05 + 3.4 * g
        LI.data.energy = 26 * g
        e = seg(u, .28, .36)
        VO.set(t, (lerp(-.7, .9, e), lerp(.1, .5, e) - 1.1 * seg(u, .6, .66) * (1 - seg(u, .74, .78))), .5 * g, .30 * e, .3, .25, -.7)
        zi(T, t, z, (.30, -.44, 1.05, -.8, .4), (-.30, -.34, .98, -.7, .3), ease(seg(lt, .1, .5)), brows=lerp(.1, .7, g), yaw=.10, pitch=.26, lean=.22, blink=lt - 1.)
        cam((lerp(.9, -.35, u), lerp(-3.2, -2.8, u), h0 + lerp(1.35, 1.05, u)), (-.08, 0, h0 + lerp(.98, .86, u)), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim
