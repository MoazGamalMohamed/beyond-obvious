"""FILM 25, scene 10: the bath. A black hole does not swallow a star in one bite: the water turns, and turns."""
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
SOURCES = [(2, 2, "Simons Foundation"), (4, 4, "Simons Foundation"), (6, 6, "Simons Foundation"), (8, 8, "Simons Foundation"), (10, 10, "Simons Foundation")]
LEV = .60


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_plug)), dict(t0=w(0) - .3, f=live(s_bite)), dict(t0=w(1) - .3, f=live(s_notso)), dict(t0=w(2) - .3, f=live(s_whirl)), dict(t0=w(3) - .3, f=live(s_boat)), dict(t0=w(4) - .3, f=live(s_boil)), dict(t0=g(4, .52), f=live(s_stream)),
            dict(t0=w(5) - .3, f=live(s_ask)), dict(t0=w(6) - .3, f=live(s_cups)), dict(t0=e(6) + .15, f=live(s_duck)), dict(t0=w(7) - .3, f=live(s_up)), dict(t0=w(8) - .3, f=live(s_dust)), dict(t0=w(9) - .3, f=live(s_plate)), dict(t0=w(10) - .3, f=live(s_glow))]


def bathroom(k=1., seed=131):
    """The bath stands on a raft of green and cream tiles in the middle of the stars."""
    O.space(.4 * k)
    st = O.stars(900, seed)
    n = 9
    a, b = mat("o_t1", (.030, .16, .095), .2, coat=.8), mat("o_t2", (.74, .64, .42), .25, coat=.8)
    for i in range(-n, n):
        for j in range(-n + 2, n):
            if (i + .5) ** 2 + (j + .5) ** 2 < 62 + 14 * math.sin(3 * i + 5 * j):
                K.prim("cube", "tl", a if (i + j) % 2 else b, None, loc=(.32 * i + .16, 1.0 + .32 * j + .16, -.03), scale=(.156, .156, .03), size=2, bevel=.008)
    K.tube("pp", [(1.35, 1.0, -.03), (1.35, 1.0, 1.05), (1.28, 1.0, 1.20), (1.08, 1.0, 1.24), (.98, 1.0, 1.14)], .035, O.BRASS())
    for s in (-1, 1):
        K.prim("cylinder", "pp", O.BRASS(), None, loc=(1.35, 1.0 + s * .10, 1.02), rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=8)
    K.light("AREA", (-1.8, -1.2, 3.0), 120 * k, (1, .84, .58), 1.2, (0, 1.0, .7)).visible_glossy = True
    K.light("AREA", (2.2, 2.6, 2.4), 80 * k, (.62, 1, .74), .9, (0, 1.0, .7)).visible_glossy = False
    return st


def s_plug(S, T):
    """Plop. Close over still green water: a claw pulls a brass chain; the plug comes up, dripping; under it the water bends down and starts to turn."""
    st = bathroom()
    TB = O.Tub((0, 1.0, 0))
    b = O.burghi()
    PG = K.empty("plg", (0, 0, 0))
    V.lathe("pg", [(0, 0), (.055, 0), (.065, .03), (.070, .05), (.03, .06), (0, .06)], mat("o_pgm", (.72, .20, .02), .5, coat=.4), PG, n=50)
    CH = [K.prim("torus", "pg", O.BRASS(), None, major_radius=.016, minor_radius=.0045, major_segments=22) for _ in range(22)]

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .30, .50))
        TB.set(t, ease(seg(u, .38, 1)), LEV)
        bu(T, t, lt, b, -.55, 1.95, .35, z=.12 + .10 * k, look=(.4, -.7), wide=.7, brow=.5, tilt=.08, nod=.18, arms=(1.0, 1.55 + .45 * k), blink=lt - .8)
        bpy.context.view_layer.update()
        P = O.claw(1) + Vector((.0, -.05, -.03))
        z = lerp(.40, P.z - .30, k)
        PG.location = (lerp(0, P.x, k), lerp(1.0, P.y, k), z)
        a, c = Vector(PG.location) + Vector((0, 0, .07)), P
        for i, o in enumerate(CH):
            f = i / 21
            p = a.lerp(c, f)
            p.z -= .10 * math.sin(PI * f) * (1 - k)
            o.location, o.rotation_euler = p, (PI / 2, 0, PI / 2 * (i % 2))
        cam((lerp(.95, .35, u), lerp(-1.25, -.95, u), lerp(1.70, 1.85, u)), (-.15, 1.25, lerp(.88, .98, u)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_bite(S, T):
    """I see. It swallowed the whole star in one bite! He holds a star biscuit with a sugar face, opens wide, and it is gone; both cheeks full, crumbs."""
    O.back(2.8, seed=132, w=11, h=6)
    b = O.burghi()
    SR = O.Star((0, 0, 0), .125, es=.45, flames=14)
    H = bpy.data.objects["b_head"]
    CK = [K.prim("uv_sphere", "chk", H.children[0].data.materials[0] if H.children[0].type == "MESH" and H.children[0].data.materials else O.EMER(), H, loc=(s * .20, -.17, .10), scale=(.10, .09, .09), segments=34, ring_count=22) for s in (-1, 1)]
    CR = W.Dots(26, (.82, .44, .08), .0, "o_crm")
    q = np.random.default_rng(4).random((26, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .42, .56))
        g_ = u > .56
        bu(T, t, lt, b, 0, .45, .06, z=0, look=(.3 * (1 - k), -.1), wide=lerp(.3, 1, k) if not g_ else .1, brow=.8, tilt=.06 * math.sin(5 * lt) + .05 * g_ * math.sin(15 * lt), arms=(1.1, lerp(1.65, 2.05, k) - 1.0 * ease(seg(u, .60, .75))), blink=lt - .7)
        bpy.context.view_layer.update()
        P = O.claw(1) + Vector((.02, -.06, .10))
        M = H.matrix_world @ Vector((0, -.30, .11))
        SR.E.location = P.lerp(M, ease(seg(u, .46, .56)))
        SR.E.scale = (.125 * (1 - .8 * seg(u, .52, .56)),) * 3
        SR.set(t, (0, .3), k, .1 + k, 9, .8, 1, brow=-.8 * k, tilt=.2 * math.sin(3 * lt))
        for o in O.under(SR.E):
            o.hide_render = g_
        for s, o in zip((-1, 1), CK):
            c = g_ * (.75 + .25 * math.sin(15 * lt + s)) * (1 - seg(u, .93, 1))
            o.scale = (.10 * max(c, .01), .09 * max(c, .01), .09 * max(c, .01))
        a = np.clip((u - .55) * 3 - .5 * q[:, 0], 0, 1)
        CR.set(np.array(M) + np.column_stack([.5 * a * (q[:, 1] - .5), -.06 - .10 * a * q[:, 2], .10 * a - .9 * a * a]), .010 * (a > 0) * (a < 1) * (.5 + q[:, 3]))
        cam((lerp(.35, -.15, u), lerp(-1.50, -1.15, u), 1.14), (.02, .4, 1.14), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_notso(S, T):
    """Not that fast. We fly up to the raft: a claw foot bath alone among the stars, Ziad on its rim with bare calm, Burghi in the water up to his chest."""
    st = bathroom()
    TB = O.Tub((0, 1.0, 0))
    z, b = O.ziad(), O.burghi()

    def anim(t, lt, u):
        st(t)
        TB.set(t, .25, LEV)
        z.location, z.rotation_euler = (-1.42, 1.0, 0), (0, 0, .75)
        zi(T, t, z, (.34, -.36, 1.18, -.3, .8), None, ease(seg(lt, .1, .5)), yaw=.10, brows=.3, blink=lt - .8)
        bu(T, t, lt, b, .25, 1.05, -.35, z=.16 + .02 * math.sin(2 * lt), look=(-.5, .2), wide=.5, brow=.2, tilt=.06 * math.sin(2 * lt), arms=(1.4, 1.4), blink=lt - 1.1)
        cam((lerp(2.0, .5, ease(u)), lerp(-3.6, -2.0, ease(u)), lerp(2.6, 1.6, ease(u))), (-.15, 1.0, lerp(.45, .85, u)), 20, roll=lerp(.12, -.03, u))
        return {}
    return anim


def s_whirl(S, T):
    """Have you seen the water of the bath when you pull the plug? Straight from above, slowly turning: the green funnel with its foam lines; Ziad's hand draws the circle over it."""
    st = bathroom()
    TB = O.Tub((0, 1.0, 0))
    z = O.ziad()
    DK = O.duck(.42)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .0, .5))
        TB.set(t, .3 + .75 * k, LEV)
        z.location, z.rotation_euler = (-.62, 2.05, 0), (0, 0, .12)
        a = 2.4 * lt
        zi(T, t, z, (.42 + .10 * math.cos(a), -.55 + .08 * math.sin(a), 1.12, -.9, .4), None, 1, yaw=.12, pitch=.32, lean=.14, brows=.2, blink=lt - .8)
        an = -1.2 + 1.3 * lt
        DK.location = TB.at(t, .62, an, .3 + .75 * k)
        DK.rotation_euler = (.1 * math.sin(3 * lt), .1, an + PI / 2)
        cam((lerp(.25, .02, u), lerp(-.15, .45, ease(u)), lerp(2.35, 2.05, u)), (0, 1.12, .55), 20, roll=lerp(-.25, .35, u))
        return {}
    return anim


def rider(TB, BT, b, t, a, r, k, T, lt, s=.62, **kw):
    """Burghi in the paper boat on the whirl at angle a; returns the place."""
    P = TB.at(t, r, a, k)
    BT.location = P + Vector((0, 0, .02))
    BT.rotation_euler = (.16 * math.sin(3 * lt) - .10, .10 * math.sin(4 * lt), a + PI / 2 + .1)
    b.scale = (s,) * 3
    bu(T, t, lt, b, P.x, P.y, kw.pop("rot", 0.), z=P.z - .13, **kw)
    return P


def s_boat(S, T):
    """It turns! And I turn with it! Stop the bath! He sits in a paper boat and races round the funnel, both arms up, his eyes going round the other way."""
    st = bathroom()
    TB = O.Tub((0, 1.0, 0), 1.6)
    BT = O.boat(.62)
    b = O.burghi()

    def anim(t, lt, u):
        st(t)
        TB.set(t, 1, LEV)
        a = -2.2 + 2.6 * lt
        P = rider(TB, BT, b, t, a, .60, 1, T, lt, .55, rot=.5 * math.sin(a), look=(.8 * math.cos(9 * lt), .8 * math.sin(9 * lt)), wide=1, brow=-.8, tilt=.20 * math.sin(a), arms=(2.6 + .3 * math.sin(14 * lt), 2.6 - .3 * math.sin(14 * lt)), blink=9)
        cam((lerp(.9, -.4, u), lerp(-1.25, -.95, u), lerp(2.35, 2.05, u)), (P.x * .7, 1.0 + (P.y - 1.0) * .5, lerp(1.26, 1.32, u)), 24, roll=lerp(-.10, .12, u))
        return {}
    return anim


def s_boil(S, T):
    """And so is the gas. It was boiling and moving... The skin of the star: gold bubbles rise, swell, sink; each drifts its own way."""
    K.world((.030, .012, .004), 1.)
    g_ = [K.pbr("o_bb%d" % i, (.40, .10, .004), .35, emit=c, es=.55, coat=.5) for i, c in enumerate(((1, .30, .006), (1, .42, .02), (.85, .20, .003)))]
    q = random.Random(3)
    BB = []
    for i in range(170):
        a = 2.39996 * i
        r = .29 * math.sqrt(i)
        BB.append((K.prim("uv_sphere", "bb", g_[i % 3], None, radius=1., segments=36, ring_count=22), r * math.cos(a), 3.2 + r * math.sin(a), q.random(), q.uniform(-1, 1)))
    K.light("AREA", (-2, -1, 3.5), 120, (1, .82, .5), 1.5, (0, 3, 0))
    K.light("AREA", (3, 6, 2.5), 160, (.7, 1, .6), 1.5, (0, 3, 0)).visible_glossy = False

    def anim(t, lt, u):
        for o, x, y, p, d in BB:
            f = (p + .28 * t) % 1
            s = .34 * (.72 + .55 * math.sin(PI * f))
            o.location = (x + .16 * d * math.sin(2 * PI * f), y + .12 * d * math.cos(2 * PI * f), -.30 + .42 * math.sin(PI * f))
            o.scale = (s, s, s * .72)
        cam((lerp(-1.2, .6, u), lerp(-.9, -.4, u), lerp(1.75, 1.45, u)), (0, 2.1, .0), 21, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_stream(S, T):
    """...so now it turns and does not fall. The gold gas in a wide wheel round the black ball; Burghi's paper boat rides on it past the camera, small and proud."""
    O.space()
    st = O.stars(1000, 133)
    HO = O.Hole((0, 4.6, 0), .55, .30, n=5200)
    BT = O.boat(.32)
    b = O.burghi()
    b.scale = (.28,) * 3
    O.key(.8, (0, 3.2, 0))

    def anim(t, lt, u):
        st(t)
        HO.set(t)
        a = lerp(-2.45, -.95, u)
        P = Vector((1.75 * math.cos(a), 4.6 + 1.75 * math.sin(a), .55 * math.sin(a) * math.sin(.30) * 1.75 + .02))
        BT.location, BT.rotation_euler = P + Vector((0, 0, .03)), (.12 * math.sin(3 * lt), .08 * math.sin(4 * lt), a + PI / 2)
        bu(T, t, lt, b, P.x, P.y, .3, z=P.z - .05, look=(.3, .1), wide=.8, brow=.6, tilt=.1 * math.sin(4 * lt), arms=(1.4, 2.6), blink=lt - .6)
        cam((lerp(-.8, .5, u), lerp(.2, .6, u), lerp(1.3, .95, u)), (lerp(-.35, .25, u), 4.0, -.08), 21, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_ask(S, T):
    """And how long does it stay like this? The camera sits in the boat with him: his face steady, the bath rim and the stars fly round behind; he has a wet waistcoat and asks very politely."""
    st = bathroom()
    TB = O.Tub((0, 1.0, 0), 1.6)
    BT = O.boat(.62)
    b = O.burghi()

    def anim(t, lt, u):
        st(t)
        TB.set(t, .9, LEV)
        a = .6 + 1.9 * lt
        P = TB.at(t, .60, a, .9)
        d = Vector((math.cos(a), math.sin(a) * .7, 0)).normalized()
        P = rider(TB, BT, b, t, a, .60, .9, T, lt, .55, rot=math.atan2(-math.cos(a), .7 * math.sin(a)), look=(.1, .25), wide=.2, brow=-.2, tilt=.08 * math.sin(4 * lt), arms=(1.3, 1.3), blink=lt - .8)
        C_ = P + d * -1.05 + Vector((0, 0, .72))
        cam(tuple(C_), (P.x, P.y, P.z + .50), 19, roll=.10 * math.sin(2 * lt))
        return {}
    return anim


def s_cups(S, T):
    """Tens of years. And of every hundred cups, one cup falls in. A hundred gold cups stand in rows on a green cloth; the black pip in the middle of the table pulls: one cup only slides and tips over its edge."""
    O.back(3.6, seed=134, w=12, h=6)
    K.prim("cube", "tb", O.EMER(), None, loc=(0, .8, .80), scale=(1.5, 1.05, .03), size=2, bevel=.012)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .8, .74), scale=(1.45, 1.0, .04), size=2)
    CU = []
    g_ = [O.GOLD(), mat("o_cu", (.80, .66, .40), .35, coat=.6)]
    lq = K.pbr("o_lq", (.40, .10, .004), .2, emit=(1, .32, .01), es=.7, coat=1.)
    for i in range(10):
        for j in range(10):
            E = K.empty("cup", (-1.17 + .26 * i, .02 + .175 * j, .83))
            V.lathe("cu", [(0, .004), (.035, .004), (.050, .030), (.062, .095), (.067, .10), (.060, .098), (.046, .034), (0, .02)], g_[(i + j) % 2], E, n=30)
            K.prim("cylinder", "cu", lq, E, loc=(0, 0, .078), radius=.056, depth=.004, vertices=30)
            K.tube("cu", [(.060, 0, .085), (.092, 0, .075), (.090, 0, .045), (.052, 0, .035)], .007, g_[(i + j) % 2], E)
            CU.append((E, i, j))
    HO = O.Hole((0, -.42, .96), .10, .22)

    def anim(t, lt, u):
        HO.set(t)
        for E, i, j in CU:
            if (i, j) == (5, 0):
                k = ease(seg(u, .55, .92))
                p0 = Vector((-1.17 + .26 * i, .02, .83))
                E.location = p0.lerp(Vector((0, -.40, .95)), k) + Vector((0, 0, .10 * math.sin(PI * k)))
                E.rotation_euler = (1.6 * k, 0, .3 * k)
                s = 1 - .92 * seg(k, .75, 1)
                E.scale = (s,) * 3
            else:
                E.rotation_euler = (.04 * math.sin(17 * lt + i) * (u > .4), .04 * math.sin(19 * lt + j) * (u > .4), 0)
        cam((lerp(-1.5, .25, ease(u)), lerp(-1.5, -1.35, u), lerp(2.0, 1.42, ease(u))), (lerp(-.1, .05, u), lerp(.8, .1, ease(u)), .86), 21, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_duck(S, T):
    """Once more round; a big rubber duck overtakes the boat on the inside, looks at us; he looks after it, insulted."""
    st = bathroom()
    TB = O.Tub((0, 1.0, 0), 1.6)
    BT = O.boat(.62)
    b = O.burghi()
    DK = O.duck(1.15)

    def anim(t, lt, u):
        st(t)
        TB.set(t, .9, LEV)
        a = lerp(.75, 2.35, u)
        P = rider(TB, BT, b, t, a, .72, .9, T, lt, .55, rot=.1, look=(lerp(.7, -.8, ease(u)), -.2), wide=.6, brow=-1, tilt=.05 * math.sin(4 * lt), arms=(1.2, 1.2), blink=9)
        c = lerp(-.05, 3.0, u)
        Q_ = TB.at(t, .48, c, .9)
        DK.location = Q_ + Vector((0, 0, -.02))
        DK.rotation_euler = (.08 * math.sin(4 * lt), .06, c + PI / 2 - .15)
        cam((lerp(.3, -.3, u), -1.15, lerp(2.35, 2.15, u)), (lerp(.30, -.30, u), 1.2, 1.18), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_up(S, T):
    """And where does the rest go? He stands dripping by the bath with a towel on his shoulders and looks up: a long gold veil of gas pours over his head out into the black."""
    st = bathroom(.8)
    b = O.burghi()
    n = 3000
    q = np.random.default_rng(5)
    p = q.random((n, 4))
    D1, D2 = W.Dots(n // 2, (1, .46, .06), 1.6, "o_g1"), W.Dots(n // 2, (1, .28, .01), 1.2, "o_g2")
    K.prim("torus", "tw", mat("o_tw", (.84, .52, .10), .95, bump=1.2, bscale=60), bpy.data.objects["b_body"], loc=(0, .02, .44), scale=(1, .95, 1.5), major_radius=.20, minor_radius=.055, major_segments=60)
    DR_ = [K.prim("uv_sphere", "swt", mat("o_wa", (.03, .40, .28), .04, coat=1.), None, radius=1., segments=16, ring_count=12) for _ in range(8)]

    def anim(t, lt, u):
        st(t)
        a = (p[:, 0] + .16 * t) % 1
        w_ = (p[:, 1] - .5) * (1.0 + 2.4 * a)
        X_ = np.column_stack([-3.2 + 7.5 * a, 2.2 + 1.6 * a + w_ + .3 * np.sin(5 * a + 2 * w_), 1.2 + 2.0 * np.sin(1.7 * a + .3) + .22 * np.sin(9 * a + 4 * w_ + .8 * t) + .25 * (p[:, 2] - .5)])
        s_ = (.007 + .014 * p[:, 3]) * np.sin(PI * a) ** .5
        D1.set(X_[:n // 2], s_[:n // 2])
        D2.set(X_[n // 2:], s_[n // 2:])
        bu(T, t, lt, b, -.05, .70, .25, z=0, look=(.3, .9), wide=.8, brow=.3, tilt=.12, nod=-.22, arms=(1.2, lerp(1.2, 2.3, ease(seg(u, .2, .5)))), blink=lt - .9)
        for i, o in enumerate(DR_):
            f = (.9 * lt + i / 8) % 1
            o.location = (-.05 + .26 * math.sin(2.4 * i), .60 + .1 * math.cos(3 * i), .75 - .75 * f * f)
            o.scale = (.012, .012, .020)
        cam((lerp(-.75, -.25, u), lerp(-1.65, -1.40, u), lerp(.70, .85, u)), (.12, .9, lerp(1.20, 1.36, u)), 18, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_dust(S, T):
    """It flies far away, cools down, and becomes dust. We fly with it: gold sparks turn copper, then brown grains, then a wall of soft grey-brown dust with little crystals."""
    O.space()
    st = O.stars(900, 135)
    G = []
    q = random.Random(8)
    cs = [K.pbr("o_du%d" % i, (.30, .19, .09), .95, bump=1.5, bscale=20, emit=(1, .30, .01), es=0) for i in range(6)]
    for i in range(400):
        o = K.prim("ico_sphere", "du", cs[i % 6], None, subdivisions=2, radius=1.)
        o.data = o.data.copy()
        for v in o.data.vertices:
            v.co *= 1 + .28 * math.sin(7 * v.co.x + i) * math.sin(6 * v.co.y + 2 * i)
        G.append((o, q.uniform(-2.8, 2.8), q.random(), q.uniform(-1.7, 1.7), q.uniform(.025, .10), q.random()))
    K.light("AREA", (-3, 0, 3), 160, (1, .80, .5), 1.5, (0, 3.5, 0))
    K.light("AREA", (3, 6, 2), 130, (.65, 1, .7), 1.5, (0, 3, 0)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        h = 1 - ease(seg(u, .10, .75))
        for i, m in enumerate(cs):
            b_ = m.node_tree.nodes["Principled BSDF"]
            b_.inputs["Emission Strength"].default_value = 1.5 * h ** 1.5 * (1 + .3 * math.sin(3 * t + i))
            b_.inputs["Emission Color"].default_value = (1, lerp(.08, .38, h), .008, 1)
        for o, x, y, z, r, p in G:
            f = (y - .10 * t) % 1
            s = r * lerp(.45, 1.15, 1 - h) * min(1, f * 5) * min(1, (1 - f) * 8)
            o.location = (x * (1 + .5 * (1 - f)), 1.0 + 5.0 * f, z)
            o.scale = (s, s * .8, s * .9)
            o.rotation_euler = (t * p, 1.3 * t * (1 - p), 6 * p)
        cam((lerp(-.6, .4, u), lerp(-.6, -.2, u), lerp(-.3, .3, u)), (0, 3.4, 0), 21, roll=lerp(-.15, .18, u))
        return {}
    return anim


def s_plate(S, T):
    """Even black holes do not finish their food! A laid table: the black ball sits on a chair with a napkin, before it a plate as high as a hill of gold noodles, one tiny bite gone; it pushes the plate away; Burghi as a waiter."""
    O.back(2.9, seed=136, w=11, h=6)
    K.prim("cylinder", "tb", mat("o_cl", (.80, .68, .42), .85, bump=.2, bscale=60), None, loc=(.25, .55, .72), radius=.78, depth=.03, vertices=100, bevel=.01)
    V.lathe("tb", [(.40, .0), (.38, .03), (.08, .07), (.06, .70)], O.WOOD(1), K.empty("tbe", (.25, .55, 0)), n=60)
    HO = O.Hole((.42, 1.18, 1.16), .27, .18, disc=False)
    NP = K.mesh("npk", [(.42 + x, 1.18 - .20 - .05 * (1 - abs(x) * 4), z) for x, z in ((-.17, 1.00), (.17, 1.00), (.10, .84), (0, .74), (-.10, .84))], [(0, 1, 2, 3, 4)], O.EMER(), None, smooth=False)
    PT = K.empty("plt2", (.25, .40, .74))
    V.lathe("pt", [(0, .0), (.14, .0), (.25, .03), (.26, .035), (.24, .028), (.14, .012), (0, .012)], O.IVOR(), PT, n=70)
    q = random.Random(5)
    nd = [K.pbr("o_nd%d" % i, (.42, .12, .004), .4, emit=(1, c, .008), es=.42, coat=.4) for i, c in enumerate((.26, .36, .46))]
    for i in range(60):
        a0, r0, z0 = q.uniform(0, 6.28), .17 * q.random() ** .6, .02 + .20 * q.random()
        P = []
        for j in range(10):
            a = a0 + .55 * j
            r = (r0 + .02 * math.sin(3 * j + i)) * (1 - .75 * z0 / .26) + .015
            P.append((r * math.cos(a), r * math.sin(a), z0 * (1 + .05 * math.sin(j)) * (1 - .8 * (r / .20) ** 2 * .5)))
        K.tube("nd", P, .011, nd[i % 3], PT)
    for s, k in ((-1, 0), (1, 1)):
        E = K.empty("ctl", (.25 + s * .34, .40, .742))
        K.tube("ct", [(0, -.14, 0), (0, .02, .006), (0, .10, .003)], .008, O.BRASS(), E)
        if k:
            K.prim("uv_sphere", "ct", O.BRASS(), E, loc=(0, .13, .004), scale=(.024, .036, .006), segments=20, ring_count=12)
        else:
            for h in (-.014, 0, .014):
                K.tube("ct", [(h, .09, .003), (h, .16, .003)], .0035, O.BRASS(), E)
    b = O.burghi()

    def anim(t, lt, u):
        HO.set(t, .8 + .2 * math.sin(3 * t))
        HO.E.location.z = 1.16 + .015 * math.sin(2.2 * lt)
        k = ease(seg(u, .35, .6))
        PT.location.y = lerp(.52, .24, k)
        bu(T, t, lt, b, -.80, .55, .85, z=0, look=(.8, -.2), wide=.6, brow=-.4, tilt=.08 * math.sin(4 * lt), arms=(1.0, 1.7), blink=lt - .7)
        cam((lerp(.55, -.05, u), lerp(-1.75, -1.50, u), lerp(1.45, 1.30, u)), (-.08, .6, 1.0), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_glow(S, T):
    """And that is why a little warmth stayed in its place; we see it to this day. The witness with its black glasses before a brown cloud; in the heart of the cloud a soft red-gold glow breathes; it takes its glasses for a better look."""
    O.space()
    st = O.stars(900, 137)
    n = 11000
    q = np.random.default_rng(11)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    r = .35 + 1.15 * q.random(n) ** .7
    P = np.array([.55, 4.2, .05]) + d * (r * (1 + .25 * np.sin(4 * d[:, 0] + 3 * d[:, 2])))[:, None] * np.array([1.3, 1, .8])
    c = r < .85
    D1, D2 = W.Dots(int(c.sum()), (.72, .20, .02), .55, "o_c1"), W.Dots(int((~c).sum()), (.34, .20, .09), .05, "o_c2")
    s_ = .016 + .048 * q.random(n) ** 2.5
    GL = K.prim("uv_sphere", "glw", K.pbr("o_em", (.4, .05, .002), .6, emit=(1, .20, .006), es=1.6), None, loc=(.55, 4.2, .05), radius=.16, segments=40, ring_count=26)
    l = K.light("POINT", (.55, 4.2, .05), 90, (1, .36, .06), .16)
    W1 = O.Witness((-.95, 1.7, -.10), 0, .52)
    O.key(.7, (-.9, 1.7, 0))

    def anim(t, lt, u):
        st(t)
        k = 1 + .22 * math.sin(2.4 * lt)
        l.data.energy = 90 * k
        GL.scale = (k,) * 3
        a = .12 * t
        X_ = P - np.array([.55, 4.2, .05])
        X_ = np.column_stack([X_[:, 0] * math.cos(a) - X_[:, 1] * math.sin(a), X_[:, 0] * math.sin(a) + X_[:, 1] * math.cos(a), X_[:, 2]]) + np.array([.55, 4.2, .05])
        D1.set(X_[c], s_[c])
        D2.set(X_[~c], s_[~c])
        W1.set(t, (.6, .1), 0, 0, .0, .4, 9)
        W1.E.rotation_euler.z = lerp(.2, PI - .9, ease(seg(u, .15, .55)))
        cam((lerp(-.8, .25, u), lerp(-1.3, -.7, u), lerp(.5, .15, u)), (lerp(-.4, .0, u), 3.0, 0), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim
