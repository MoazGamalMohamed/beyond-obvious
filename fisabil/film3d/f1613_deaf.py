"""FILM 16, scene 13: not deaf.

Lines: 0 B and they? do they hear him? | 1 Z the scientist Christopher Clark says: yes | 2 Z he says that the whales are not deaf, and they hear this voice | 3 B then why do we say that he is lonely? | 4 Z because we loved this story |
5 B I wept over him a whole hour! | 6 Z many people wrote songs and letters to him | 7 B and perhaps he was eating with his friends now? | 8 Z perhaps! we do not know; and this is the truest answer we have | 9 B I grieved for a whale... that is having dinner! |
(in the studio, far away, a telephone rings; and then a second one) 10 B Ziad... why do two telephones ring?
"""
import math
import random

try:
    import bpy
    import cast as C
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 2, "Smithsonian 2015")]


def shots(T):
    w = T.w
    r = w(10) - 1.9
    return [dict(t0=0, f=live(s_over)), dict(t0=w(1) - .3, f=live(s_choir)), dict(t0=w(2) - .3, f=live(s_doctor)), dict(t0=w(3) - .3, f=live(s_why)), dict(t0=w(4) - .3, f=live(s_cinema)), dict(t0=w(5) - .3, f=live(s_wept)), dict(t0=w(6) - .3, f=live(s_letters)),
            dict(t0=w(7) - .3, f=live(s_guess)), dict(t0=w(8) - .3, f=live(s_know)), dict(t0=w(9) - .3, f=live(s_dinner)), dict(t0=r, f=live(s_two)), dict(t0=w(10) - .2, f=live(s_look))]


def night_boat(moon=(-7, 15), amp=.08):
    import f1601_phone as F1
    SE = F1.night(amp, moon)
    return (SE,) + tuple(F1.crew(SE, 0, .4, 0)) + (F1.sit,)


def s_over(S, T):
    """And they? Do they hear him? We look up out of the water: Burghi hangs head and arms over the edge of the boat, and his nose almost touches the mirror; his eyes shine in it."""
    SE, E, b, z, mv, sit = night_boat((-3, 13), .06)
    D.key(1.7, (.1, -.2, .8))
    l = K.light("AREA", (.4, -1.6, .15), 16, (.45, 1, .66), .8, (.1, -.1, .8))
    l.visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t * .5)
        M = mv(t * .5)
        sit(M, z, (-.85, .16, .05), .4)
        zi(T, t, z, None, None, 1., brows=.2, yaw=.2, blink=lt - 1.)
        k = ease(seg(u, 0, .4))
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(.5 * math.sin(lt * 2), -.7), wide=.7, brow=.6, nod=.30 * k, tilt=.06 * math.sin(lt * 1.3), arms=(1.3, 1.3), blink=lt - 1.3)
        sit(M, b, (.12, -.10, .12), 0)
        b.rotation_euler.x += .55 * k
        cam((lerp(.95, -.6, ease(u)), lerp(-2.6, -2.2, u), lerp(.32, .5, u)), (.02, -.1, lerp(1.0, .82, u)), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_choir(S, T):
    """The scientist Clark says: yes. Deep under the boat a ring of giants; the gold thread comes in the middle; one after the other they turn their heads towards it, and every eye catches a small gold light."""
    tk = D.deep(1.1, "green", 240, ((-9, 9), (-4, 16), (-5, 6)))
    WH = []
    for i in range(7):
        a = -.35 + 3.85 * i / 6
        WH.append((D.Whale(.52, (D.BLUE, D.FIN)[i % 3 == 1], i, (0, 0, 0)), a))
    VO = D.Voice(260)
    a_ = np.linspace(0, 1, 200)
    l = K.light("POINT", (0, 6, 0), 900, (1, .62, .20), .4)
    l.visible_glossy = False
    K.light("AREA", (-4, -4, 6), 3200, (.60, 1, .74), 4, (0, 5, 0)).visible_glossy = False
    BT = K.empty("bt", (0, 6, 5.2))
    K.prim("uv_sphere", "bt", R.mat("bth", (.05, .10, .06), .7), BT, scale=(1.0, .42, .22), segments=40, ring_count=20)

    def anim(t, lt, u):
        tk(t)
        for i, (H, a) in enumerate(WH):
            k = ease(seg(u, .10 + .08 * i, .34 + .08 * i))
            x, y = 5.6 * math.cos(a), 6.5 + 4.6 * math.sin(a)
            H.E.location = (x, y, -.5 + .5 * math.sin(i * 2.1) + .06 * math.sin(lt + i))
            face = math.atan2(-(6 - y), -(0 - x))
            tang = a + PI / 2
            d = (face - tang + PI) % (2 * PI) - PI
            H.E.rotation_euler.z = tang + d * k
            H.bend(lt * 2 + i, .22)
            H.look(0, 0, .1, .8 * k)
        VO.set(np.column_stack([.15 * np.sin(a_ * 9 + lt), 6 + .15 * np.cos(a_ * 9 + lt), lerp(4.8, -2.4, a_)]), t, .12, .05, 1., 22, 8)
        l.data.energy = 380 + 120 * math.sin(lt * 8)
        BT.rotation_euler.y = .05 * math.sin(lt)
        cam((lerp(-3.4, 2.6, ease(u)), lerp(-4.6, -3.0, u), lerp(2.8, 1.2, u)), (0, 6, lerp(.3, .0, u)), 22, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_doctor(S, T):
    """The whales are not deaf, and they hear this voice. At the ear doctor's: a whale with headphones as big as tractor tyres, Ziad in front of it with a tuning fork as tall as himself, he strikes it, gold rings go out; the whale lifts one fin: heard!"""
    tk = D.deep(1.3, "gold", 180, ((-6, 6), (-3, 9), (-3, 5)))
    H = D.Whale(.95, D.BLUE, 1, (3.5, 3.4, .1), .22)
    D.key(4.4, (0, 2, .1))
    for s in (-1, 1):
        p = Vector(H.eye(s)) + Vector((1.75, .16 * s, .30))
        K.prim("torus", "hd", D.LEATH(), H.E, loc=p, rot=(PI / 2, 0, 0), major_radius=.38, minor_radius=.14, major_segments=60)
        K.prim("cylinder", "hd", D.BRASS(), H.E, loc=p, rot=(PI / 2, 0, 0), radius=.34, depth=.26, vertices=60, bevel=.05)
    q0 = Vector(H.eye(1)) + Vector((1.75, .16, .30))
    K.tube("hd", [(q0.x, q0.y * math.cos(a), q0.z + 1.05 * math.sin(a)) for a in np.linspace(0, PI, 24)], .07, D.BRASS(), H.E)
    z = D.ziad((-1.75, 1.2, -1.45), .75)
    FK = K.empty("fk", (-1.12, 1.0, -1.45))
    st = D.STEEL()
    K.tube("fk", [(0, 0, 0), (0, 0, .75)], .045, st, FK)
    TI = [K.tube("fk", [(0, 0, .75), (s * .10, 0, .80), (s * .15, 0, .95), (s * .15, 0, 1.3), (s * .15, 0, 1.75)], .042, st, FK) for s in (-1, 1)]
    K.prim("cylinder", "fk", D.WOOD(), FK, loc=(0, 0, .02), radius=.18, depth=.10, vertices=40, bevel=.02)
    gm = K.pbr("grg", (.95, .5, .08), .4, emit=(1, .48, .05), es=.8)
    RG = [K.prim("torus", "rg", gm, None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.018, major_segments=80) for _ in range(6)]
    PF = K.empty("pf", (-3.0, -1.05, -.35), H.E)
    K.prim("uv_sphere", "pf", R.mat("pfm", (.13, .25, .23), .4, coat=.6), PF, loc=(0, 0, .55), scale=(.20, .08, .62), segments=40, ring_count=24)

    def anim(t, lt, u):
        tk(t)
        H.bend(lt * 1.4, .12)
        k = ease(seg(u, .45, .60))
        H.look(-.2, -.2, .05 + .9 * (0 < lt - 1.3 < .15), .5 * k)
        PF.rotation_euler = (.35 + .15 * math.sin(lt * 9) * k, 0, lerp(-2.4, 0, k))
        PF.rotation_euler.y = lerp(2.2, .0, k)
        s = seg(u, .12, .18)
        v = .035 * math.sin(lt * 60) * s * math.exp(-max(0, lt - 1) * .5)
        for o, sd in zip(TI, (-1, 1)):
            for i, bp in enumerate(o.data.splines[0].bezier_points):
                bp.co.x = sd * (.0, .10, .15, .15, .15)[i] + sd * v * max(0, i - 2)
        hit = math.exp(-((lt - .5) / .12) ** 2)
        zi(T, t, z, (.46 - .10 * hit, -.34, 1.36, -1.2, .4), None, 1., brows=.4, yaw=-.4, blink=lt - 1.8)
        for i, r in enumerate(RG):
            f = (lt * .55 + i / 6) % 1
            q = (.05 + .5 * f) * s + 1e-4
            r.location, r.scale = (-1.0 + 1.7 * f, 1.05 + .8 * f, -.0 + .15 * f), (q, q, 1)
            r.rotation_euler = (0, PI / 2, .4)
        cam((lerp(-2.2, .2, ease(u)), lerp(-4.2, -3.7, u), lerp(.7, .1, u)), (lerp(-.7, -.3, u), 2, lerp(-.15, -.05, u)), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_why(S, T):
    """Then why do we say that he is lonely? Burghi, on the edge of the boat, feet over the water, takes his headphones off, holds them like a small animal, and looks at Ziad from below."""
    SE, E, b, z, mv, sit = night_boat((5, 15), .06)
    D.key(1.7, (0, .3, 1.1))

    def anim(t, lt, u):
        SE.tick(t * .5)
        M = mv(t * .5)
        sit(M, z, (-.55, .12, .05), .45)
        zi(T, t, z, None, None, 1., brows=.0, yaw=.45, pitch=.10, blink=lt - 1.6)
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(-.8, .3), wide=.3, brow=.7, tilt=.12, nod=-.06, arms=(1.2, 1.2 + .4 * math.sin(lt * 3)), blink=lt - 1.1)
        sit(M, b, (.42, -.02, .02), -.45)
        cam((lerp(1.0, .1, ease(u)), lerp(-2.5, -2.1, u), lerp(1.7, 1.25, u)), (.0, .3, 1.12), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_cinema(S, T):
    """Because we loved this story. An old small cinema: rows of green velvet chairs, all of them full of things that weep: tins with eyes, the telephone, a herring, the wind-up ship, handkerchiefs; on the screen, big, black and gold, one small whale alone under a moon."""
    K.world((.020, .024, .013), 1)
    K.prim("cube", "wl", R.mat("cw", (.09, .045, .018), .9), None, loc=(0, 9.6, 2), scale=(8, .1, 5), size=2)
    SC = K.empty("sc", (0, 9.2, 2.75))
    K.prim("cube", "sc", K.pbr("scr", (.03, .10, .07), 1., emit=(.10, .52, .32), es=.55), SC, scale=(3.0, .02, 1.7), size=2)
    K.prim("uv_sphere", "sc", K.pbr("scm", (1, .7, .3), 1., emit=(1, .62, .16), es=2.0), SC, loc=(1.6, -.06, .90), scale=(.40, .02, .40), segments=50, ring_count=20)
    wv = K.pbr("scv", (.01, .03, .02), 1.)
    import f1610_who as F
    WH = K.empty("scw", (0, -.05, .05), SC)
    n = len(F.OUT)
    K.mesh("scw", [(1.35 * x, 0, 1.15 * y) for x, y in F.OUT] + [(1.35 * x, .02, 1.15 * y) for x, y in F.OUT], [tuple(range(n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], K.pbr("scb", (.9, .5, .1), 1., emit=(1, .50, .07), es=.8), WH, smooth=False)
    WV = [K.tube("scw", [(-3 + .3 * i, -.08 - .01 * j, 0) for i in range(21)], .05, K.pbr("sl%d" % j, (.02, .09, .06), 1., emit=(.02, .2 - .04 * j, .12), es=.5), SC) for j in range(3)]
    vl = R.mat("vel", (.62, .085, .018), .9, bump=.3, bscale=14)
    for s in (-1, 1):
        V_ = [(s * (3.05 + 1.6 * i / 40), 9.05 + .16 * math.sin(i * 1.3), z) for i in range(41) for z in (.3, 5)]
        K.mesh("cur", V_, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(40)], vl, None)
    ch = R.mat("chm", (.03, .20, .11), .85, bump=.3, bscale=14)
    AU = []
    for r in range(3):
        for i in range(6 + r % 2):
            x, y, z = (i - (5 + r % 2) / 2) * 1.02, 1.7 + 1.5 * r, 0
            K.prim("cube", "ch", ch, None, loc=(x, y, .50), scale=(.42, .10, .50), size=2, bevel=.09)
            for s in (-1, 1):
                K.prim("cube", "ch", D.WOOD(), None, loc=(x + s * .47, y + .22, .40), scale=(.045, .30, .40), size=2, bevel=.02)
            k = (i * 2 + r) % 5
            if k == 0:
                e = D.beans((0, 0, 0), 4.2, None, i)
                h = .52
            elif k == 1:
                P = D.Phone((0, 0, 0), 1.5)
                e, h = P.E, .62
            elif k == 2:
                e = D.Herring(1.6).E
                h = .7
            elif k == 3:
                e = K.empty("bk", (0, 0, 0))
                K.prim("uv_sphere", "bk", D.MUST(), e, scale=(.27, .25, .30), segments=40, ring_count=24)
                h = .95
            else:
                e = K.empty("bk", (0, 0, 0))
                K.prim("cylinder", "bk", D.LEATH(), e, radius=.25, depth=.36, vertices=50, bevel=.08)
                K.prim("cylinder", "bk", D.LEATH(), e, loc=(0, 0, .16), radius=.36, depth=.03, vertices=50)
                h = .95
            HK = K.empty("hk", (.24, -.15, .15), None)
            K.prim("ico_sphere", "hk", R.mat("hkm", (.80, .74, .50), .9, bump=.4, bscale=8), HK, scale=(.12, .05, .13), subdivisions=3)
            AU.append((e, HK, x, y + .28, h + .08, r + i * 1.7))
    K.light("AREA", (0, 8.6, 2.8), 260, (.72, 1, .55), 3, (0, 2, .8)).visible_glossy = False
    K.light("AREA", (0, .4, 4.6), 420, (1, .78, .44), 2.4, (0, 4, .8)).visible_glossy = False
    TR = W.Dots(60, (.7, 1, .8), .7, "tr")

    def anim(t, lt, u):
        for j, o in enumerate(WV):
            for i, bp in enumerate(o.data.splines[0].bezier_points):
                bp.co.z = -.62 - .32 * j + .09 * math.sin(i * .9 + lt * 1.6 + j)
        WH.location.z = .0 + .08 * math.sin(lt * 1.6)
        WH.rotation_euler.y = .05 * math.sin(lt * 1.6 + 1)
        for e, h, x, y, z, p in AU:
            s = abs(math.sin(lt * 5 + p)) ** 3
            e.location = (x, y, z + .05 * s)
            e.rotation_euler = (0, .10 * math.sin(lt * 2.5 + p), e.rotation_euler.z)
            h.location = (x + .20, y - .22, z + .10 + .10 * math.sin(lt * 5 + p))
        P = []
        for i in range(60):
            e, h, x, y, z, p = AU[i % len(AU)]
            f = (lt * .9 + i * .37) % 1
            P.append((x + (-1) ** i * (.2 + .3 * f), y - .3, z + .1 + .5 * f - .9 * f * f))
        TR.set(P, .022)
        cam((lerp(-1.7, 1.0, ease(u)), lerp(-2.6, -1.8, u), lerp(2.2, 2.6, u)), (0, 6, lerp(1.75, 2.0, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wept(S, T):
    """I wept over him a whole hour! Burghi sits up to his chest in the water of his own tears in the boat, two bright jets out of his eyes like a garden fountain; Ziad scoops with a tin and holds his hat over himself."""
    SE, E, b, z, mv, sit = night_boat((-5, 14), .10)
    D.key(1.8, (0, .3, 1.1))
    wm = K.pbr("wtb", (.30, .80, .58), .03, coat=1., alpha=.55, emit=(.2, .8, .5), es=.10)
    WA = K.prim("uv_sphere", "wtb", wm, E, scale=(1.15, .50, .02), segments=60, ring_count=20)
    TR = W.Dots(420, (.62, 1, .82), .7, "tr")
    BN = D.beans((0, 0, 0), 2.6, None, 3)
    A = np.random.default_rng(2).random((420, 3))

    def anim(t, lt, u):
        SE.tick(t)
        M = mv(t)
        WA.location = (0, 0, lerp(.30, .46, u))
        s = math.sin(lt * 5)
        sit(M, z, (-.62, .12, .05), .35)
        zi(T, t, z, (.34, -.36, .85 + .25 * s, -1.2, .4), None, 1., brows=.2, yaw=-.3, blink=lt - .8)
        bpy.context.view_layer.update()
        BN.location = z.matrix_world @ Vector((.36, -.42, .88 + .25 * s))
        BN.rotation_euler = (.9 * s, 0, 0)
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(0, .5), wide=.4, brow=.9, tilt=.10 * math.sin(lt * 3.5), nod=-.12, arms=(1.9 + .2 * s, 1.9 - .2 * s), blink=9)
        sit(M, b, (.38, -.02, .06), -.05)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        f = (lt * 1.4 + A[:, 0]) % 1
        sd = np.where(np.arange(420) % 2, 1., -1.)
        L_ = np.column_stack([sd * (.17 + .95 * f + .05 * A[:, 1]), -.36 - .55 * f + .05 * A[:, 2], .34 + 1.5 * f - 3.0 * f * f + .04 * A[:, 1]])
        TR.set([tuple(H @ Vector(p)) for p in L_], (.010 + .016 * A[:, 1]) * (f < min(1, lt * 1.5)))
        cam((lerp(-1.0, .9, ease(u)), lerp(-3.1, -2.7, u), lerp(1.5, 1.2, u)), (.05, .3, 1.02), 27, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_letters(S, T):
    """Many people wrote songs and letters to him. A post box stands on the sea floor; letters sink down like snow, envelopes with red seals, a guitar among them; a whale's eye looks at one through the slot of light."""
    tk = D.deep(1.3, "gold", 200, ((-6, 6), (-3, 9), (-3, 5)))
    K.terrain("bed", R.mat("bed", (.30, .27, .12), .95, bump=.5, bscale=3, col2=(.14, .18, .08), cscale=.6), (40, 40), 100, lambda x, y: -1.5 + .25 * K.fbm(x * .2, y * .2, 5, 4), None).location = (0, 8, 0)
    PB = K.empty("pb", (-.75, 1.7, -1.5))
    K.prim("cylinder", "pb", D.REDB(), PB, loc=(0, 0, .85), radius=.42, depth=1.7, vertices=70, bevel=.05)
    K.prim("uv_sphere", "pb", D.REDB(), PB, loc=(0, 0, 1.68), scale=(.50, .50, .20), segments=50, ring_count=20)
    K.prim("cube", "pb", D.BLACK(), PB, loc=(0, -.405, 1.32), scale=(.24, .03, .035), size=2)
    K.prim("cube", "pb", D.CREAM(), PB, loc=(0, -.41, .85), scale=(.17, .02, .22), size=2, bevel=.01)
    H = D.Whale(1.0, D.MIXED, 1, (4.4, 3.8, .3), .20)
    D.key(4.2, (0, 2, .1))
    cr, rd = D.CREAM(), D.REDB()
    q = random.Random(4)
    EN = []
    for i in range(46):
        e = K.empty("env", (0, 0, 0))
        w, h = .26, .17
        K.prim("cube", "en", cr, e, scale=(w, .010, h), size=2)
        K.tube("en", [(-w, -.014, h), (0, -.014, -.02), (w, -.014, h)], .006, D.WOOD(), e)
        K.prim("cylinder", "en", rd, e, loc=(0, -.016, -.01), rot=(PI / 2, 0, 0), radius=.035, depth=.014, vertices=24)
        EN.append((e, q.uniform(-3.2, 3.2), q.uniform(.4, 4.0), q.random(), q.uniform(0, 6), q.uniform(.6, 1.1)))
    for i in range(60):
        a, r = q.uniform(0, 2 * PI), q.uniform(.45, 1.5)
        o = K.prim("cube", "en", cr, None, loc=(-.75 + r * math.cos(a), 1.7 + .8 * r * math.sin(a), -1.42 + .22 * max(0, 1.2 - r) * q.random()), rot=(PI / 2 + q.uniform(-.3, .3), q.uniform(-.2, .2), q.uniform(0, 6)), scale=(.26, .010, .17), size=2)
    GT = K.empty("gt", (.75, 1.2, 0))
    wd = D.WOOD()
    K.prim("uv_sphere", "gt", wd, GT, loc=(0, 0, -.32), scale=(.30, .07, .28), segments=40, ring_count=20)
    K.prim("uv_sphere", "gt", wd, GT, loc=(0, 0, .0), scale=(.22, .07, .22), segments=40, ring_count=20)
    K.prim("cylinder", "gt", D.BLACK(), GT, loc=(0, -.068, -.12), rot=(PI / 2, 0, 0), radius=.085, depth=.02, vertices=40)
    K.prim("cube", "gt", D.LEATH(), GT, loc=(0, -.03, .55), scale=(.035, .025, .45), size=2)
    K.prim("cube", "gt", wd, GT, loc=(0, -.03, 1.05), scale=(.06, .025, .10), size=2, bevel=.01)
    for s in (-1, 0, 1):
        K.tube("gt", [(s * .02, -.082, -.40), (s * .02, -.065, 1.0)], .004, D.BRASS(), GT)

    def anim(t, lt, u):
        tk(t)
        for e, x, y, p, r, v in EN:
            f = (p + lt * .11 * v) % 1
            e.location = (x + .35 * math.sin(lt * 1.3 + r), y, 3.4 - 4.8 * f)
            e.rotation_euler = (.7 * math.sin(lt * 1.3 + r + 1), .6 * math.sin(lt * 1.1 + r), r + .4 * lt)
        GT.location.z = lerp(1.5, .1, u)
        GT.rotation_euler = (.2, .5 + .25 * math.sin(lt * 1.5), .3)
        H.bend(lt * 1.2, .12)
        H.look(-.3, .3 - .8 * u, .15 + .9 * (0 < lt - 1.7 < .15), .4)
        cam((lerp(-2.3, .5, ease(u)), lerp(-3.7, -3.1, u), lerp(.3, .9, u)), (lerp(-.1, .3, u), 2.4, lerp(.1, .15, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_guess(S, T):
    """And perhaps he was eating with his friends now? Burghi, still with two last drops on his cheeks, stops, one claw up, a very slow thought crosses his face."""
    SE, E, b, z, mv, sit = night_boat((-5, 14), .06)
    D.key(1.8, (0, .3, 1.2))
    TR = W.Dots(2, (.62, 1, .82), .7, "tr")

    def anim(t, lt, u):
        SE.tick(t * .5)
        M = mv(t * .5)
        sit(M, z, (-.80, .30, .05), .35)
        zi(T, t, z, None, None, 1., brows=.4, yaw=.4, blink=lt - 1.)
        k = ease(seg(u, .2, .5))
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(lerp(-.2, .7, k), lerp(-.2, .7, k)), wide=.2 + .7 * k, brow=lerp(.7, -.3, k), tilt=.14 * k, arms=(1.0, 1.2 + 1.2 * k), blink=lt - .8)
        sit(M, b, (.20, 0, .12), 0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        TR.set([tuple(H @ Vector((s * .21, -.42, .12 - .22 * seg(u, .1 * (s + 1), .9)))) for s in (-1, 1)], .028)
        cam((lerp(-.6, .45, ease(u)), lerp(-1.95, -1.65, u), lerp(1.2, 1.45, u)), (.12, .3, 1.24), 30, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_know(S, T):
    """Perhaps! We do not know; and this is the truest answer we have. Ziad stands up in the boat and opens a big wooden box in which our answers lie: the box is empty; only a warm light and a small moth come out; he holds it to us and is content with it."""
    import f1601_phone as F1
    SE = F1.night(.05, (4, 14))
    E, b, z, mv = F1.crew(SE, 0, .4, 0)
    BX = K.empty("bx", (0, 0, 0))
    wd, br = D.WOOD(), D.BRASS()
    for x, y, sx, sy in ((0, -.20, .34, .02), (0, .20, .34, .02), (-.33, 0, .02, .20), (.33, 0, .02, .20)):
        K.prim("cube", "bx", wd, BX, loc=(x, y, 0), scale=(sx, sy, .15), size=2, bevel=.008)
    K.prim("cube", "bx", wd, BX, loc=(0, 0, -.14), scale=(.33, .20, .015), size=2)
    LD = K.empty("ld", (0, .20, .155), BX)
    K.prim("cube", "bx", wd, LD, loc=(0, -.20, .015), scale=(.35, .21, .018), size=2, bevel=.008)
    K.prim("uv_sphere", "bx", br, LD, loc=(0, -.43, .01), radius=.03, segments=20, ring_count=12)
    for s in (-1, 1):
        for h in (-.10, .10):
            K.prim("cube", "bx", br, BX, loc=(s * .335, -.205, h), scale=(.03, .012, .035), size=2)
    l = K.light("POINT", (0, 0, .02), 9, (1, .66, .24), .08)
    l.parent = BX
    l.visible_glossy = False
    MO = K.empty("mo", (0, 0, 0))
    K.prim("uv_sphere", "mo", D.CREAM(), MO, scale=(.012, .03, .012), segments=16, ring_count=10)
    MW = []
    for s in (-1, 1):
        e = K.empty("mw", (0, 0, 0), MO)
        K.mesh("mw", [(0, .02, 0), (s * .07, .045, 0), (s * .08, 0, 0), (s * .045, -.035, 0), (0, -.02, 0)], [(0, 1, 2, 3, 4)], K.pbr("mwm", (.9, .72, .36), .8, emit=(1, .7, .3), es=.3), e)
        MW.append((e, s))
    D.key(1.5, (0, .3, 1.3))

    def anim(t, lt, u):
        SE.tick(t * .5)
        M = mv(t * .5)
        k = ease(seg(u, .08, .28))
        sit_ = F1.sit
        sit_(M, z, (-.20, .0, .10), .08)
        zi(T, t, z, (.27, -.45, .90, -1.4, .9), (-.27, -.45, .90, -1.4, .9), 1., brows=.5 * k, pitch=.12 * (1 - seg(u, .4, .55)), blink=lt - 2.)
        bpy.context.view_layer.update()
        BX.matrix_world = z.matrix_world @ Matrix.Translation((0, -.52, .90)) @ Matrix.Rotation(.18, 4, "X")
        LD.rotation_euler.x = -2.5 * k
        l.data.energy = 11 * k
        f = seg(u, .22, 1)
        p = BX.matrix_world.translation
        MO.location = p + Vector((.30 * math.sin(lt * 2.1) * f, -.10 - .15 * f, .02 + .85 * f + .04 * math.sin(lt * 7)))
        MO.rotation_euler = (.7, 0, .8 * math.sin(lt * 2.1))
        MO.scale = (1.4 * min(1, f * 12) + 1e-4,) * 3
        for e, s in MW:
            e.rotation_euler.y = s * (.2 + .9 * abs(math.sin(lt * 16)))
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(-.5, .7 - .2 * f), wide=.7, brow=.6, tilt=-.10, arms=(1.1, 1.1), blink=lt - 1.5)
        sit_(M, b, (.72, .10, .02), -.5)
        cam((lerp(1.0, -.5, ease(u)), lerp(-2.7, -2.2, u), lerp(1.9, 1.55, u)), (.08, .1, 1.28), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_dinner(S, T):
    """I grieved for a whale... that is having dinner! In Burghi's head: a long table on the sea floor under a lamp of jellyfish; four whales with napkins round their necks, silver covers, candles; he, the lonely one, at the head, laughs, a spoon in the soup."""
    tk = D.deep(1.05, "gold", 160, ((-6, 6), (-2, 9), (-2, 5)))
    K.terrain("bed", R.mat("bed", (.26, .24, .11), .95, bump=.5, bscale=3, col2=(.12, .16, .07), cscale=.6), (40, 40), 100, lambda x, y: -1.7 + .2 * K.fbm(x * .2, y * .2, 5, 4), None).location = (0, 8, 0)
    K.prim("cube", "tb", D.CREAM(), None, loc=(0, 2.3, -.55), scale=(3.0, .72, .05), size=2, bevel=.03)
    n = 90
    V_ = []
    for i in range(n):
        f = i / (n - 1)
        x = -3.0 + 6 * f
        V_ += [(x, 1.58, -.56), (x, 1.52 - .07 * math.sin(i * 1.1), -1.72)]
    K.mesh("tb", V_, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], D.CREAM(), None)
    WH = [(D.Whale(.44, c, i, (x, y, z), r), i) for i, (c, x, y, z, r) in enumerate(((D.BLUE, -4.0, 2.7, .20, PI - .10), (D.FIN, -2.5, 4.4, .42, PI - .45), (D.BLUE, 2.7, 4.3, .42, .45), (D.MIXED, 4.0, 2.7, .20, .10)))]
    nm = R.mat("nap", (.70, .11, .02), .9, bump=.4, bscale=16)
    for H, i in WH:
        K.mesh("np", [(-3.5, -.80, -.30), (-3.5, .80, -.30), (-4.3, .0, -.72), (-3.6, 0, -1.75)], [(0, 2, 3), (2, 1, 3)], nm, H.E).modifiers.new("t", "SOLIDIFY").thickness = .06
    st = D.STEEL()
    LI = []
    for i, x in enumerate((-2.1, -.7, .7, 2.1)):
        K.prim("cylinder", "di", st, None, loc=(x, 2.2, -.48), radius=.36, depth=.03, vertices=60, bevel=.01)
        e = K.empty("lid", (x, 2.2, -.46))
        K.prim("uv_sphere", "di", st, e, loc=(0, 0, .0), scale=(.29, .29, .25), segments=50, ring_count=26)
        K.prim("uv_sphere", "di", D.BRASS(), e, loc=(0, 0, .28), radius=.045, segments=20, ring_count=12)
        LI.append((e, i))
        for k in range(26):
            a_, r_ = k * 2.4, .17 * math.sqrt(k / 26)
            K.prim("uv_sphere", "di", nm if k % 3 else D.MUST(), None, loc=(x + r_ * math.cos(a_), 2.2 + r_ * math.sin(a_), -.45 + .15 * (1 - k / 26)), rot=(a_, .5, a_), scale=(.055, .024, .024), segments=14, ring_count=9)
    FL = []
    for x in (-1.4, 0, 1.4):
        K.tube("cn", [(x, 2.0, -.50), (x, 2.0, -.15)], .035, D.CREAM())
        K.prim("cylinder", "cn", D.BRASS(), None, loc=(x, 2.0, -.47), radius=.12, depth=.05, vertices=36, bevel=.01)
        FL.append(K.prim("uv_sphere", "cn", D.AMBER(5.), None, loc=(x, 2.0, -.06), scale=(.030, .030, .075), segments=20, ring_count=14))
        K.light("POINT", (x, 1.8, .15), 34, (1, .62, .22), .12).visible_glossy = False
    D.key(3.2, (0, 2.4, .1))

    def anim(t, lt, u):
        tk(t)
        for H, i in WH:
            s = abs(math.sin(lt * 4 + i))
            H.bend(lt * 2 + i, .10)
            H.E.location.z = .26 + .16 * (i in (1, 2)) + .07 * s
            H.look(-.2 + .5 * math.sin(lt * 1.4 + i), -.2, .55 * (i == 3) + .1, .2)
            H.E.rotation_euler.y = .06 * math.sin(lt * 4 + i)
        for e, i in LI:
            e.location.z = -.46 + .34 * ease(seg(u, .10 + .08 * i, .25 + .08 * i)) + .03 * math.sin(lt * 5 + i)
            e.rotation_euler.x = -.9 * ease(seg(u, .10 + .08 * i, .25 + .08 * i))
        for i, f in enumerate(FL):
            f.scale = (.030, .030, .075 * (1 + .18 * math.sin(lt * 17 + i * 2)))
        cam((lerp(-2.4, 1.2, ease(u)), lerp(-3.9, -3.2, u), lerp(1.3, .7, u)), (0, 3, lerp(.05, .1, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_two(S, T):
    """In the studio, far away, a telephone rings; and then a second one. The room is empty, the lamp swings; on the desk the red telephone jumps; the camera goes past it; behind it in the dark stands another one, dusty, and it also starts to ring."""
    tk = D.studio(seed=4, sign=True)
    P1, P2 = D.Phone((-.35, -.10, .80), 1., .3), D.Phone((.62, .34, .80), 1., -.4)
    TN = D.beans((.30, -.12, .80), .8, None, 1)

    def anim(t, lt, u):
        tk(t, on=1.)
        P1.ring(lt, 1.)
        k = seg(u, .45, .5)
        P2.ring(lt, 1.6 * k)
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.75, -1.05, u), lerp(1.25, 1.18, u)), (lerp(-.32, .55, ease(seg(u, .25, .75))), .15, .92), 32, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_look(S, T):
    """Ziad... why do two telephones ring? Far over the sea the lighthouse window blinks twice; the two in the boat look at each other, then together to us."""
    SE, E, b, z, mv, sit = night_boat((-9, 16), .06)
    LH, bm = D.lighthouse()
    LH.location, LH.scale = (6.4, 26, 0), (.62,) * 3
    K.light("AREA", (2, 15, 5), 900, (1, .74, .36), 2, (6.4, 26, 3)).visible_glossy = False
    D.key(1.7, (0, .3, 1.1))

    def anim(t, lt, u):
        SE.tick(t * .5)
        bm(lt * 1.2, 1.)
        M = mv(t * .5)
        k = ease(seg(u, .55, .7))
        sit(M, z, (-.50, .05, .05), .1)
        zi(T, t, z, None, None, 1., brows=.7, yaw=lerp(.6, .0, k), blink=lt - 1.2)
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(lerp(-.9, 0, k), .2), wide=.9 + .3 * k, brow=.7, tilt=lerp(-.10, 0, k), arms=(1.1, 1.8), blink=lt - .9)
        sit(M, b, (.45, 0, .12), lerp(-.5, 0, k))
        cam((lerp(-.7, .35, ease(u)), lerp(-3.0, -2.2, u), lerp(1.7, 1.45, u)), (.05, .3, 1.2), 27, roll=lerp(-.04, .03, u))
        return {}
    return anim
