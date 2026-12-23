"""FILM 14, scene 11: the straw.

Lines: 0 B a juice straw?! Two hundred metres long?! | 1 Z a long pipe, from the surface of the water to the bottom | 2 B and who is going to suck all of this? My cheek is small! | 3 Z we suck one time only |
4 Z when the bottom water rises, its gas wakes up and pushes the water all by itself | 5 B without electricity? And without fuel? | 6 Z yes; a bomb that empties itself! | 7 B this is the cleverest straw in the world! |
8 Z they tried it in the nineties and it worked; then they waited for the money for years | 9 B and the bomb does not wait for anybody!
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Smithsonian Magazine"), (4, 4, "PNAS 2005"), (8, 8, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    m = w(8) + .47 * (T.we(8) - w(8))
    return [dict(t0=0, f=live(s_long)), dict(t0=w(1) - .3, f=live(s_pipe)), dict(t0=w(2) - .3, f=live(s_suck)), dict(t0=w(3) - .3, f=live(s_once)), dict(t0=w(4) - .3, f=live(s_within)), dict(t0=w(5) - .3, f=live(s_plug)),
            dict(t0=w(6) - .3, f=live(s_self)), dict(t0=w(7) - .3, f=live(s_clever)), dict(t0=w(8) - .3, f=live(s_test)), dict(t0=m, f=live(s_wait)), dict(t0=w(9) - .3, f=live(s_tick))]


def straw(r=.05, n=30, h=.10, par=None, m1=None, m2=None):
    """A straw with orange and cream rings, foot at the origin, n rings of height h."""
    E = K.empty("stw", (0, 0, 0), par)
    a, b = m1 or L.mat("st1", (.90, .28, .015), .3, coat=.6), m2 or L.mat("st2", (.95, .88, .68), .3, coat=.6)
    for i in range(n):
        V.lathe("sw", [(r * .80, 0), (r, 0), (r, h * 1.01), (r * .80, h * 1.01)], a if i % 2 else b, K.empty("s", (0, 0, h * i), E), n=36)
    return E


def s_long(S, T):
    """A juice straw?! Two hundred metres long?! Out in the morning he embraces the foot of a striped straw as thick as a tree; the camera goes up along it, over the trees, over the hills, over a bird... there is no end."""
    W_ = L.Country("day", c=(1.0, 11), r=(10, 8.6), seed=16., grass=900, clear=((-3, 3), (-9, 2.4)), k=1.05)
    h0 = W_.h(0, .1)
    b = L.burghi()
    SW = straw(.30, 60, .46)
    SW.location = (.30, .75, h0 - .1)
    C_ = L.Mist(40, (.95, 1, .92), .10, .25, 3, 3.)
    q = np.random.default_rng(3)
    P = [(q.uniform(-7, 7), q.uniform(3, 12), q.uniform(9.5, 13)) for _ in range(40)]
    BD = K.empty("brd", (0, 0, 0))
    wg = [K.mesh("bw", [(0, -.10, 0), (s * .52, 0, .04), (s * .20, .14, 0), (0, .12, 0)], [(0, 1, 2, 3)], L.CREAM(), BD, False) for s in (-1, 1)]
    K.prim("uv_sphere", "bb", L.CREAM(), BD, scale=(.07, .22, .07), segments=16, ring_count=10)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        C_.set([(x + .15 * lt, y, z) for x, y, z in P], [1.3 + .5 * math.sin(i) for i in range(40)], .5)
        bu(T, t, lt, b, -.45, .10, .75, z=h0, look=(.3, .8), wide=1., brow=.9, nod=-.30, arms=(1.5, 1.9), blink=9)
        L.visor(0)
        a = lt * 1.6
        BD.location, BD.rotation_euler = (.3 + 1.5 * math.cos(a), .75 + 1.5 * math.sin(a), h0 + 5.6), (0, .3, a + PI)
        for o, s in zip(wg, (-1, 1)):
            o.rotation_euler.y = -s * (.15 + .5 * math.sin(lt * 10))
        e = ease(seg(u, .22, .98))
        cam((lerp(-1.1, 1.5, u), lerp(-3.6, -5.4, e), h0 + lerp(1.15, 2.6, e)), (.05, .5, h0 + lerp(1.10, 9.6, e)), lerp(29, 23, e), roll=lerp(-.05, .07, u))
        return {}
    return anim


def cut(look="day"):
    """The section of scene 7 with sheets of water and gold at the bottom. Returns (h, floor, set(level 0..1, t))."""
    from f1407_breath import section, water
    h, fl = section(look)
    water(fl, [(.10, .60, .44), (.04, .42, .35), (.015, .29, .26), (.006, .18, .18)], .84)
    n = 620
    D = W.Dots(n, (1, .64, .12), 2.6, "gld")
    q = np.random.default_rng(4)
    a, z, p = q.uniform(-1, 1, n), q.uniform(0, 1, n), q.uniform(0, 1, n)

    def f(k, t):
        zz = -3.9 + 1.9 * k * z ** 1.5
        x = a * (1.5 + 1.5 * z * k)
        D.set(np.stack([x + .02 * np.sin(t + p * 9), np.full(n, -.16), zz], 1), .040 * np.clip((k * 1.15 - p) / .1, 0, 1))
    return h, fl, f


def s_pipe(S, T):
    """A long pipe, from the surface of the water to the bottom. In the cut: from a raft small as a match box the striped pipe grows down, ring by ring, through every sheet of blue, until its mouth stands in the gold."""
    h, fl, gold = cut()
    from f1407_breath import section
    RF, WH, top = L.raft((0, .35, -.02), .62)
    RG = straw(.085, 36, .108)
    RG.rotation_euler = (PI, 0, 0)
    for i in range(6):
        x = (-1 if i % 2 else 1) * (5.6 + 1.3 * (i // 2))
        L.flattree((x, .9 + .5 * (i % 3), h(x) - .1), .9, i)
    b = L.burghi()
    b.scale = (.42,) * 3

    def anim(t, lt, u):
        gold(1., t)
        k = ease(seg(u, .04, .82))
        ln = 3.80
        RG.location = (0, -.12, .28 + ln * (1 - k) * .0)
        for i, c in enumerate(RG.children):
            c.scale = (1, 1, 1) if i / 36 < k else (1e-3,) * 3
        RF.location.z = -.02 + .02 * math.sin(lt * 2)
        b.location, b.rotation_euler = (-.36, .25, .12 + .02 * math.sin(lt * 2)), (0, 0, .5)
        C.act(t, 0, look=(.4, -.5), wide=.6, arms=(1.4 + .3 * math.sin(lt * 8), 1.4 - .3 * math.sin(lt * 8)), blink=lt - 1.)
        L.visor(0)
        zc = lerp(.6, -2.4, ease(seg(u, .1, .85)))
        cam((lerp(-1.8, 1.4, u), lerp(-7.0, -8.6, u), zc + .4), (0, 0, zc), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_suck(S, T):
    """And who is going to suck all of this? My cheek is small! At the end of the pier he sucks at the thick straw with all his strength: the head shakes, two cheeks swell up like tennis balls, in the straw nothing moves."""
    W_ = L.Country("day", c=(0, 9), r=(11, 9.4), seed=16., grass=500, k=1.05)
    L.jetty(0, -2.4, .9, w=.9)
    b = L.burghi()
    SW = straw(.095, 16, .115)
    H = bpy.data.objects["b_head"]
    ck = L.mat("chk", (.03, .34, .38), .3, coat=.6)
    CH = [K.prim("uv_sphere", "chk", ck, H, loc=(s * .20, -.30, -.12), radius=.10, segments=36, ring_count=24) for s in (-1, 1)]

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        g = seg(u, .22, .62) * (1 - seg(u, .72, .75))
        pf = seg(u, .72, .76)
        bu(T, t, lt, b, -.10, -.35, .35 + .03 * math.sin(lt * 34) * g, z=.34 + .03 * abs(math.sin(lt * 17)) * g, look=(lerp(.3, -.2, pf), lerp(-.1, .1, pf)), wide=.5 + .7 * g, brow=.9 * g - .2, nod=.10 - .16 * g, shake=g, arms=(1.4 + .4 * g, 1.4 + .4 * g), blink=lt - (T.we(2) - T.w(2)) * .9)
        L.visor(0)
        for o in CH:
            o.scale = (.02 + 1.35 * g,) * 3
        SW.location, SW.rotation_euler = (.62, -1.20, -.62), (-.42, -.34, 0)
        d = Matrix.Rotation(-.42, 3, "X") @ Matrix.Rotation(-.34, 3, "Y") @ Vector((0, 0, 1.84))
        SW.location = Vector((.05, -.84, 1.60)) - d
        cam((lerp(1.5, -.2, u), lerp(-3.7, -3.0, u), lerp(1.25, 1.6, u)), (.05, -.3, lerp(1.22, 1.32, u)), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_once(S, T):
    """We suck one time only. On the raft a hand pump; Ziad presses the long lever down once, slowly, all his weight on it; at the glass pipe the water climbs one arm's length... and does not stop."""
    W_ = L.Country("day", c=(0, 8), r=(13, 11), seed=16., grass=0, k=1.05)
    RF, WH, top = L.raft((0, 1.0, 0), 1.45)
    WH.hide_render = True
    z = L.ziad((-.72, .80, .30), .75)
    PM = K.empty("pmp", (.42, .75, .30))
    K.prim("cylinder", "pm", L.mat("trk2", (.03, .30, .20), .3, coat=.7), PM, loc=(0, 0, .30), radius=.13, depth=.60, vertices=40, bevel=.02)
    K.prim("cylinder", "pm", L.STEEL(), PM, loc=(0, 0, .62), radius=.05, depth=.12, vertices=30)
    LV = K.empty("lev", (.10, 0, .68), PM)
    K.tube("pm", [(.12, 0, 0), (-.30, -.10, 0), (-.78, -.28, .02)], .024, L.ORNG(), LV)
    gp = L.mat("fgl", (.80, .92, .70), .02, coat=1., alpha=.14)
    K.prim("cylinder", "gp", gp, None, loc=(.95, .55, 1.05), radius=.075, depth=1.55, vertices=40).visible_shadow = False
    wt = K.prim("cylinder", "gw", K.pbr("gwt", (.42, .70, .22), .06, coat=.3, emit=(.5, .8, .2), es=.30, alpha=.85), None, loc=(.95, .55, 0), radius=.062, depth=1, vertices=36)
    n = 60
    D = W.Dots(n, (1, .70, .20), 1.6, "gld")
    q = np.random.default_rng(3)
    a, r, p = q.uniform(0, 6.3, n), np.sqrt(q.uniform(0, 1, n)), q.uniform(0, 1, n)

    def anim(t, lt, u):
        W_.wave(t=t)
        bob = .02 * math.sin(lt * 1.7)
        RF.location.z = bob
        k = ease(seg(u, .16, .62))
        LV.rotation_euler = (0, lerp(.42, -.42, k), 0)
        lv = seg(u, .30, .66) * .75 + .72 * seg(u, .70, 1.) ** 1.6
        wt.location.z, wt.scale.z = .28 + lv / 2, max(1e-3, lv)
        zz = .28 + lv * p
        D.set(np.stack([.95 + .05 * r * np.cos(a), .55 + .05 * r * np.sin(a), zz], 1), np.where(p < (u - .5) * 2, .010, 1e-5))
        bpy.context.view_layer.update()
        hp = LV.matrix_world @ Vector((-.74, -.27, .02))
        qv = Matrix.Rotation(-.75, 3, "Z") @ (hp - z.location)
        zi(T, t, z, (qv.x + .06, qv.y, qv.z + .03, -.6, .3), (qv.x - .10, qv.y + .02, qv.z + .03, -.6, .3), 1, brows=-.3, yaw=.15, pitch=lerp(.05, .28, k), lean=lerp(.05, .40, k), blink=lt - .8)
        cam((lerp(-1.4, .7, u), lerp(-2.8, -2.6, u), lerp(1.35, 1.55, u)), (lerp(0, .25, u), .8, lerp(1.28, 1.16, u)), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_within(S, T):
    """When the bottom water rises, its gas wakes up and pushes the water all by itself. We ride up inside the pipe: deep down the golden ones still sleep in their caps; higher they open their eyes; higher still they grow, laugh, push the water over them, faster and faster into the light."""
    from f1406_inside import Sleeper
    from f1408_suspects import Bub
    K.world((.02, .06, .045), 1)
    n, HH = 60, 34.
    gm = K.pbr("pin", (.05, .34, .26), .25, coat=.6, emit=(.04, .40, .28), es=.16, bump=.1, bscale=2)
    om = K.pbr("pin2", (.62, .20, .015), .35, coat=.5, emit=(1, .30, .02), es=.12)
    m = 34
    for j in range(m):
        z0, z1 = HH * j / m, HH * (j + 1) / m
        a = [lerp(-.35, PI + .35, i / n) for i in range(n + 1)]
        K.mesh("pin", [(1.55 * math.cos(x), .3 + 1.55 * math.sin(x), z) for z in (z0, z1) for x in a], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], om if j % 2 else gm)
    q = random.Random(4)
    SL, BB = [], []
    for i in range(20):
        a, d = q.uniform(0, 6.3), q.uniform(.1, 1.)
        SL.append((Sleeper((1.05 * d * math.cos(a), .3 + .7 * d * math.sin(a), 0), q.uniform(.13, .19), i), i / 20))
    for i in range(26):
        a, d = i * 2.4, q.uniform(.15, 1.)
        BB.append((Bub(), a, d, i / 26, q.uniform(.8, 1.2)))
    D = W.Dots(700, (.90, 1, .80), .7, "fz")
    r = np.random.default_rng(5)
    X = r.uniform((-1.3, -.7, 0), (1.3, 1.4, 1), (700, 3))
    KY = K.light("AREA", (-1.2, -2.4, 0), 70, (1, .80, .46), 1.3)
    KY.visible_glossy = False
    TP = K.light("AREA", (0, .3, HH + 3), 1500, (.9, 1, .8), 2., (0, .3, 0))
    TP.visible_glossy = False
    H_.gradient((0, 40, HH - 4), (80, 30), [(0, (.4, .8, .55)), (1, (.9, 1, .8))], 1.4)

    def anim(t, lt, u):
        c = lerp(1.6, HH - 5.5, u ** 1.75)                                              # where the camera is
        v = 1 + 2.5 * u
        for s, p in SL:
            s.set(t)
            z = c - 3.4 + ((p * 7.5 + lt * .12) % 7.5)
            k = 1 - seg(z, 5.0, 7.0)
            s.E.location.z = z
            s.E.scale = [max(1e-3, e * k) for e in s.E.scale]
        for i, (b, a, d, p, w) in enumerate(BB):
            z = c - 4.0 + ((p * 8 + lt * (.25 + 1.0 * u) * w) % 8)
            g = seg(z, 5.4, 7.6)
            rr = (.13 + .20 * seg(z, 7, HH - 6)) * g * w
            wo = .10 * math.sin(lt * 6 + i) * g
            b.set((min(1.30, 1.25 - rr) * d * math.cos(a + .3 * math.sin(lt + i)), .3 + .6 * d * math.sin(a), z), rr, t, (.3 * math.sin(lt * 2 + i), .5), seg(z, 6.0, 7.6) if (t + i * .6) % 3 > .1 else .08, seg(z, 7, 13), wo)
        P = X.copy()
        P[:, 2] = c - 4 + (X[:, 2] * 8 + lt * v * 1.6) % 8
        D.set(P, .016 * np.clip((P[:, 2] - 8) / 12, 0, 1) + 1e-5)
        KY.location.z = c + 1.4
        KY.rotation_euler = (1.15, 0, -.4)
        cam((lerp(-.5, .5, u) + .06 * math.sin(lt * 9) * u, -3.1, c), (0, .3, c + lerp(.15, 1.5, u)), 26, roll=lerp(-.06, .10, u) + .02 * math.sin(lt * 14) * u)
        return {}
    return anim


def s_plug(S, T):
    """Without electricity? And without fuel? On the raft he holds a plug with cable in the left claw and a fuel can in the right, looks for a hole for one or the other; no hole; lets both fall."""
    W_ = L.Country("day", c=(0, 8), r=(13, 11), seed=16., grass=0, k=1.05)
    RF, WH, top = L.raft((.15, 1.35, 0), 1.45)
    b = L.burghi()
    PL = K.empty("plg", (0, 0, 0))
    dk = L.mat("ste", (.03, .10, .08), .4, coat=.6)
    V.lathe("pg", [(0, .0), (.03, .0), (.045, .04), (.075, .10), (.075, .17), (0, .17)], dk, PL, n=40)
    for s in (-1, 1):
        K.prim("cylinder", "pg", L.STEEL(), PL, loc=(s * .032, 0, .215), radius=.011, depth=.10, vertices=16)
    CB = K.tube("cab", [(0, 0, 0)] * 6, .016, dk)
    FC = K.empty("can", (0, 0, 0))
    r_ = L.mat("can", (.62, .10, .008), .35, coat=.6)
    Q.box((0, 0, -.22), (.15, .075, .19), r_, FC, bev=.03)
    K.tube("fc", [(-.09, 0, -.03), (-.08, 0, .04), (.07, 0, .04), (.08, 0, -.03)], .018, r_, FC)
    K.tube("fc", [(.11, 0, -.05), (.17, 0, .02), (.24, 0, .05)], .026, L.CREAM(), FC)
    for s in (-1, 1):
        K.tube("fc", [(-.10, -.078, -.10), (0, -.080, -.22), (.10, -.078, -.34)] if s > 0 else [(.10, -.078, -.10), (0, -.080, -.22), (-.10, -.078, -.34)], .010, r_, FC)

    def anim(t, lt, u):
        W_.wave(t=t)
        bob = .02 * math.sin(lt * 1.7)
        RF.location.z = bob
        dr = seg(u, .74, .92)
        tw = .7 * math.sin(lt * 2.3) * (1 - seg(u, .6, .7))
        bu(T, t, lt, b, .12, .40, tw * .6, z=.30 + bob, look=(tw, -.2 + .4 * seg(u, .6, .7)), wide=.5 + .4 * seg(u, .6, .7), brow=lerp(-.3, .8, seg(u, .6, .7)), arms=(1.55, 1.55), blink=lt - 1.1)
        L.visor(0)
        c, s = math.cos(tw * .6), math.sin(tw * .6)
        pt = lambda x, y, z: Vector((.12 + x * c - y * s, .40 + x * s + y * c, .30 + bob + z))
        p = pt(.50, -.26, .92)
        PL.location, PL.rotation_euler = p + Vector((.15 * dr, 0, -1.3 * dr * dr)), (.2 + 3 * dr, .3, tw * .6)
        f = pt(-.50, -.26, .84)
        FC.location, FC.rotation_euler = f + Vector((-.15 * dr, 0, -1.3 * dr * dr)), (0, .10 * math.sin(lt * 5) - 2 * dr, tw * .6)
        for i, k in enumerate(CB.data.splines[0].bezier_points):
            e = i / 5
            k.co = PL.location.lerp(Vector((1.5, .2, .30)), e) - Vector((0, 0, .5 * math.sin(PI * e) * (1 - dr)))
        cam((lerp(-1.2, .8, u), lerp(-3.3, -2.9, u), lerp(1.2, 1.5, u)), (.10, .4, lerp(1.18, 1.22, u)), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_self(S, T):
    """Yes: a bomb that empties itself! The whole cut again: out of the pipe over the raft stands a fountain, higher and higher; in the depth the gold grows less, runs to the mouth of the pipe like sand in a glass."""
    h, fl, gold = cut()
    RF, WH, top = L.raft((0, .35, -.02), .62)
    RG = straw(.085, 36, .108)
    RG.rotation_euler, RG.location = (PI, 0, 0), (0, -.12, .28)
    FO = L.Fountain((0, .45, .62), 1700, .045, .20, 3)
    n = 260
    D = W.Dots(n, (1, .70, .18), 3., "gup")
    q = np.random.default_rng(3)
    p, e, a = q.uniform(0, 1, n), q.normal(0, .035, n), q.uniform(-1, 1, n)
    for i in range(8):
        x = (-1 if i % 2 else 1) * (5.6 + 1.3 * (i // 2))
        L.flattree((x, .9 + .5 * (i % 3), h(x) - .1), .9, i)

    def anim(t, lt, u):
        gold(lerp(1., .35, ease(u)), t)
        up = ease(seg(u, .10, .60))
        FO.set(t, .1 + 4.3 * up, .06 * math.sin(lt))
        k = (p + lt * (.25 + .4 * up)) % 1
        x = np.where(k < .3, a * 2.0 * (1 - k / .3) ** 1.5, e)
        z = np.where(k < .3, -3.6 + .3 * np.sin(k * 10), -3.55 + (k - .3) / .7 * 4.0)
        D.set(np.stack([x, np.full(n, -.24), z], 1), .034 * up * np.minimum(1, k * 8))
        cam((lerp(2.2, -1.6, u), lerp(-10.5, -13.5, u), lerp(.4, 2.2, u)), (0, 0, lerp(-.6, .6, u)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_clever(S, T):
    """This is the cleverest straw in the world! He has put round glasses and a square scholar's cap on the straw, stands beside it with folded claws, proud like a father; the straw bows."""
    W_ = L.Country("day", c=(-.5, 11), r=(11, 9), seed=16., grass=900, clear=((-3, 3), (-9, 2.4)), k=1.05)
    h0 = W_.h(.4, 0)
    b = L.burghi()
    E = K.empty("cst", (.48, 0, h0))
    R_ = [K.empty("sg", (0, 0, 0)) for _ in range(15)]
    a_, b_ = L.mat("st1", (.90, .28, .015), .3, coat=.6), L.mat("st2", (.95, .88, .68), .3, coat=.6)
    for i, e in enumerate(R_):
        K.prim("cylinder", "sw", a_ if i % 2 else b_, e, loc=(0, 0, .05), radius=.105, depth=.108, vertices=44, bevel=.008)
    G_ = K.empty("ggl", (0, 0, 0))
    Y = Q.eyes(G_, .066, .085, -.085, 0)
    for s in (-1, 1):
        K.prim("torus", "gl", L.mat("ltb", (.62, .36, .07), .3, .9), G_, loc=(s * .088, -.165, 0), rot=(PI / 2, 0, 0), major_radius=.080, minor_radius=.009, major_segments=44)
    K.tube("gl", [(-.02, -.165, .01), (0, -.170, .025), (.02, -.165, .01)], .007, L.mat("ltb", ()), G_)
    CP = K.empty("cap", (0, 0, 0))
    ck = L.mat("cpk", (.015, .10, .075), .85, bump=.3, bscale=60)
    K.prim("cylinder", "cp", ck, CP, loc=(0, 0, .05), radius=.125, depth=.10, vertices=40)
    Q.box((0, 0, .11), (.21, .21, .010), ck, CP, (0, 0, PI / 4), .004)
    TS = K.tube("cp", [(0, 0, .125), (.16, -.12, .125), (.20, -.15, .02), (.20, -.15, -.10)], .009, L.ORNG(), CP)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        bw = ease(seg(u, .55, .75)) * (1 - .4 * ease(seg(u, .85, 1.)))
        p, an = Vector((.48, 0, h0 - .02)), .10 * math.sin(lt * 1.6)
        for i, e in enumerate(R_):
            f = i / 14
            ry = an * f + .02 * math.sin(lt * 3 + i * .5)
            rx = 1.1 * bw * f ** 2
            e.location, e.rotation_euler = p, (rx, ry, 0)
            M = Matrix.Rotation(ry, 3, "Y") @ Matrix.Rotation(rx, 3, "X") if False else e.rotation_euler.to_matrix()
            p = p + M @ Vector((0, 0, .10))
            if i == 11:
                G_.location, G_.rotation_euler = p, (rx, ry, -.15)
            if i == 14:
                CP.location, CP.rotation_euler = p, (rx, ry, .2)
        for o, _ in Y:
            o.scale = (1, 1, .08 if (t % 2.6) < .1 else 1)
            o.rotation_euler = (0, 0, -.35 + .5 * seg(u, .3, .4))
        bu(T, t, lt, b, -.50, .05, .22, z=W_.h(-.5, .05), look=(lerp(.6, 0, seg(u, .4, .5)), .15), wide=.2, brow=-.2, tilt=-.08 * math.sin(lt * 2), nod=-.08, arms=(1.0, 1.5 + .1 * math.sin(lt * 5)), blink=lt - 1.2)
        L.visor(0)
        cam((lerp(1.0, -.5, u), lerp(-3.4, -3.0, u), h0 + lerp(1.1, 1.35, u)), (0, 0, h0 + 1.05), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_test(S, T):
    """They tried it in the nineties and it worked. The green boat, the man with the straw hat; next to him out of a thin pipe jumps a small clear fountain as high as he; he throws his hat into the air."""
    from f1405_lid import sampler
    W_, BO, F = sampler(S)
    hat = [o for o in F.H.children if o.name.startswith("sth")]
    HT = K.empty("hat", (0, 0, 0))
    for o in hat:
        o.parent = HT
    FO = L.Fountain((.95, 1.55, .55), 1300, .022, .22, 3)
    K.prim("cylinder", "tpp", L.STEEL(), None, loc=(.95, 1.55, .1), radius=.05, depth=.95, vertices=30)

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .008 * np.sin(X * 2.1 + t) * np.sin(Y * 1.7 - t) + .02 * np.sin(11 * np.hypot(X - .95, Y - 1.55) - lt * 9) * np.exp(-1.1 * np.hypot(X - .95, Y - 1.55)))
        hv = .02 * math.sin(lt * 1.8)
        BO.location.z, BO.rotation_euler = hv, (.03 * math.sin(lt * 2.1), .02 * math.sin(lt * 1.5), 0)
        up = ease(seg(u, .06, .42))
        FO.set(t, .05 + 1.75 * up)
        F.R.location.z = .06 + hv + .05 * abs(math.sin(lt * 8)) * seg(u, .4, .5)
        k = seg(u, .44, .98)
        j = seg(u, .40, .48)
        F.pose(t, look=(.5, .3 + .5 * j), wide=.6 * up, brow=.6, yaw=.25, nod=-.12 * j, talk=.6 * j, blink=lt - .4, a=(.50, -.20, lerp(.8, 1.45, j)), b=(-.45, -.22, lerp(.7, 1.45, j)))
        bpy.context.view_layer.update()
        if k <= 0:
            HT.matrix_world = F.H.matrix_world.copy()
        else:
            HT.location = F.H.matrix_world.translation + Vector((-.25 * k, -.05, 2.6 * k - 2.2 * k * k))
            HT.rotation_euler = (1.3 * math.sin(k * 6), 6 * k, 0)
        cam((lerp(-1.4, .3, u), lerp(-1.9, -1.7, u), lerp(1.2, 1.4, u)), (.25, 2, lerp(1.10, 1.42, u)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wait(S, T):
    """Then they waited for the money for years. The pier in evening light: on it an empty tin with a slot; a spider has spun its net from the tin to the post; a snail crawls over the lid; sun up, sun down."""
    W_ = L.Country("dusk", c=(0, 9), r=(11, 9.4), seed=16., grass=700, k=2.)
    L.jetty(0, -2.4, 1.2, w=.9)
    TN = K.empty("tin", (.0, -.65, .34))
    m = L.mat("tin", (.50, .54, .42), .35, .85, bump=.3, bscale=16)
    K.prim("cylinder", "ti", m, TN, loc=(0, 0, .19), radius=.17, depth=.38, vertices=60, bevel=.008)
    for z in (.03, .13, .25, .35):
        K.prim("torus", "ti", m, TN, loc=(0, 0, z), major_radius=.172, minor_radius=.008, major_segments=60)
    Q.box((0, 0, .384), (.065, .010, .004), Q.BLACK(), TN, bev=.001)
    PO = Vector((.62, -.45, .34))
    K.prim("cylinder", "wp", L.WOOD(), None, loc=(PO.x, PO.y, .75), radius=.05, depth=.9, vertices=24, bevel=.01)
    wm = K.pbr("web", (.95, 1, .9), .3, emit=(.9, 1, .8), es=.22)
    A, B_, C_, D_ = Vector((.17, -.65, .70)), Vector((.58, -.47, 1.15)), Vector((.58, -.47, .50)), Vector((.17, -.65, .42))
    mid = (A + B_ + C_ + D_) / 4 + Vector((.02, 0, .02))
    AN = [A, A.lerp(B_, .5), B_, B_.lerp(C_, .33), B_.lerp(C_, .66), C_, C_.lerp(D_, .5), D_, D_.lerp(A, .5)]
    WB = [K.tube("web", [tuple(mid), tuple(p)], .0022, wm) for p in AN]
    for k in range(1, 8):
        WB.append(K.tube("web", [tuple(mid.lerp(p, k / 8.4) - Vector((0, 0, .004))) for p in AN + AN[:1]], .0018, wm))
    SP = K.empty("spi", (0, 0, 0))
    bk = L.mat("spb", (.05, .035, .015), .5, coat=.4)
    K.prim("uv_sphere", "sp", bk, SP, radius=.028, segments=24, ring_count=16)
    K.prim("uv_sphere", "sp", bk, SP, loc=(0, -.004, .032), radius=.017, segments=20, ring_count=12)
    for i in range(8):
        s = -1 if i % 2 else 1
        a = -.7 + .45 * (i // 2)
        K.tube("sp", [(s * .015, 0, .02), (s * .05, -.03, .02 + .05 * math.sin(a)), (s * .075, 0, .02 + .09 * math.sin(a))], .0035, bk, SP)
    from sea5 import snail, snail_move
    SN = None
    SH = K.empty("sna", (0, 0, 0))
    sk = L.mat("snk", (.55, .36, .14), .4, coat=.6, sss=.3)
    K.prim("uv_sphere", "sn", sk, SH, loc=(0, 0, .014), scale=(.030, .095, .018), segments=30, ring_count=18)
    K.tube("sn", [(0, -.07, .02), (0, -.10, .045), (0, -.115, .075)], .018, sk, SH, [1, .9, .8])
    for s in (-1, 1):
        K.tube("sn", [(s * .008, -.112, .085), (s * .022, -.125, .125)], .004, sk, SH)
        K.prim("uv_sphere", "sn", Q.BLACK(), SH, loc=(s * .022, -.125, .128), radius=.007, segments=12, ring_count=8)
    sh = L.mat("shl", (.72, .28, .04), .35, coat=.6, bump=.3, bscale=30)
    K.tube("shl", [((.052 * (1 - i / 34)) * math.sin(i * .55) * 0 + .012 * (i / 34), .02 + (.052 * (1 - i / 34)) * math.cos(i * .55), .065 + (.052 * (1 - i / 34)) * math.sin(i * .55)) for i in range(34)], .026, sh, SH, [1 - .8 * i / 33 for i in range(34)])
    SU = K.prim("uv_sphere", "suu", K.pbr("suu", (1, .7, .2), .5, emit=(1, .52, .10), es=3.), None, radius=1.5, segments=40, ring_count=26)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        a = lt * 2.1
        SU.location = (-9 + 9 * math.cos(a), 40, 3.5 + 8 * math.sin(a))
        day = .5 + .5 * math.sin(a)
        W_.sun.data.energy = 1.0 + 3.0 * day
        SP.location = mid + Vector((.05 * math.sin(lt * 1.4), -.012, .06 * math.cos(lt * 1.1)))
        SP.rotation_euler.y = lt * .6
        y = lerp(.13, -.10, u)
        SH.location, SH.rotation_euler = (.03, -.65 + y, .727), (0, 0, .35)
        SH.scale = (1.25, 1.25 * (1 + .10 * math.sin(lt * 4)), 1.25)
        cam((lerp(-.75, .35, u), lerp(-2.25, -1.95, u), lerp(1.05, .92, u)), (.17, -.5, lerp(.66, .70, u)), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_tick(S, T):
    """And the bomb does not wait for anybody! At her bed he counts on his claws; the lake's cheeks are full to bursting, the blankets stand like a hill, gold shines through all seams, she begins to tremble."""
    from f1407_breath import Lady
    W_ = L.Country("night", None, h=lambda x, y: .05 * K.fbm(x * .5, y * .5, 1., 3) + 1.9 * seg(math.hypot(x / 1.25, y - 3), 4.5, 15) ** 1.2 * (1.2 + K.fbm(x * .2, y * .2, 3., 3)) * (y > -1), clear=((-3.6, 3.6), (-9, 5)), grass=700, trees=34, k=1.7)
    LD = Lady(7)
    b = L.burghi()
    b.scale = (.80,) * 3
    n2 = 260
    G_ = W.Dots(n2, (1, .62, .12), 3., "gld")
    q = np.random.default_rng(3)
    a, r, z = q.uniform(0, 6.3, n2), np.sqrt(q.uniform(0, 1, n2)), q.uniform(0, 1, n2)

    def anim(t, lt, u):
        W_.grass.set(t)
        j = seg(u, .2, .9)
        LD.set(t, .35 * math.sin(lt * 27) * j * .35, .8 + .55 * u)
        LD.Hd.location.x = -.92 + .012 * math.sin(lt * 37) * j
        k = np.clip(.55 + u * 1.2 - z * .6, 0, 1)
        G_.set(np.stack([.30 + (.95 * r) * np.cos(a), -.88 + .10 * np.sin(a), .72 + .85 * z * (.7 + .6 * u)], 1), .026 * k * (1 + .4 * np.sin(lt * 9 + a)))
        bu(T, t, lt, b, 1.55, -1.15, -.75 + .06 * math.sin(lt * 21) * j, z=0, look=(-.6, .4), wide=1., brow=.9, shake=.6 * j, arms=(2.0 + .3 * math.sin(lt * 7), 1.7), blink=lt - 1.2)
        L.visor(0)
        cam((lerp(1.1, -.6, u), lerp(-4.9, -4.3, u), lerp(1.7, 1.5, u)), (lerp(.35, .10, u), 0, 1.10), 28, roll=lerp(-.05, .05, u) + .010 * j * math.sin(lt * 31))
        return {}
    return anim
