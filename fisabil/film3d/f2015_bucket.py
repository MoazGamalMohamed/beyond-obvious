"""FILM 20, scene 15: a bucket of water.

Lines: 0 Z and you, Burghi? Do you stay in your job? | 1 B they closed the shop! And my wages were... a bucket of water! | 2 Z these are great wages: from it every living thing drinks | 3 B how lovely this sky is! There is nothing in it! | 4 Z except this one: small and sweet | (far off, very small: ding) |
5 B Ziad... who pressed the button? | 6 Z every big shop... began like this! | 7 B come, let us run! I shall never wear this hat again! | 8 Z and you, what would you buy from the cloud shop? | 9 B write to us! And follow us, before the door shuts! | 10 Z and in the next film: a creature with no brain drew the map of Tokyo! |
11 B no brain? That is my cousin! | 12 Z no: this one is yellow, and sticky, and it loves oats!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_job)), dict(t0=w(1) - .3, f=live(s_bucket)), dict(t0=w(2) - .3, f=live(s_drink)), dict(t0=w(3) - .3, f=live(s_sky)), dict(t0=w(4) - .3, f=live(s_small)), dict(t0=e(4) + .2, f=live(s_ding)), dict(t0=w(5) - .3, f=live(s_pressed)),
            dict(t0=w(6) - .3, f=live(s_began)), dict(t0=w(7) - .3, f=live(s_run)), dict(t0=w(8) - .3, f=live(s_you)), dict(t0=w(9) - .3, f=live(s_write)), dict(t0=w(10) - .3, f=live(s_map)), dict(t0=w(11) - .3, f=live(s_cousin)), dict(t0=w(12) - .3, f=live(s_oats))]


def meadow(seed=1, k=1.25, n=1500, box=((-5, 5), (.9, 9)), flow=70):
    """The washed morning: green hill with dew, blades and saffron flowers, far pines; a clean sky."""
    A.air("wash", k)
    gm = mat("t_gn", (.085, .24, .030), .95, bump=.8, bscale=9, col2=(.16, .32, .045), cscale=1.)
    h = A.ground((110, 90), 34, .16, 190 + seed, gm, 190, .035)
    q = random.Random(seed)
    v, f = [], []
    for i in range(n):
        x, y = q.uniform(*box[0]), box[1][0] + (box[1][1] - box[1][0]) * q.random() ** 1.5
        z, H, a, l = h(x, y), q.uniform(.08, .22), q.uniform(0, 6.3), q.uniform(.02, .09)
        c, s = math.cos(a), math.sin(a)
        b = len(v)
        v += [(x - .010 * s, y + .010 * c, z - .02), (x + .010 * s, y - .010 * c, z - .02), (x + .5 * l * c + .007 * s, y + .5 * l * s - .007 * c, z + .6 * H), (x + .5 * l * c - .007 * s, y + .5 * l * s + .007 * c, z + .6 * H), (x + l * c, y + l * s, z + H)]
        f += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 4)]
    K.mesh("gra", v, f, mat("t_gb", (.13, .34, .035), .7), None, smooth=False)
    for i in range(flow):
        x, y = q.uniform(*box[0]), box[1][0] + (box[1][1] - box[1][0]) * q.random() ** 1.3
        z = h(x, y)
        H = q.uniform(.14, .26)
        K.tube("fw", [(x, y, z), (x + .01, y, z + H)], .005, A.LEAF())
        K.prim("uv_sphere", "fw", (I.SAFF(), I.RED())[i % 3 == 0], None, loc=(x + .01, y, z + H), scale=(.030, .030, .016), segments=14, ring_count=8)
    D1 = W.Dots(500, (1, .90, .60), .9, "dew")
    qd = np.random.default_rng(seed).random((500, 3))
    X, Y = box[0][0] + (box[0][1] - box[0][0]) * qd[:, 0], box[1][0] + (box[1][1] - box[1][0]) * qd[:, 1] ** 1.5
    D1.set(np.column_stack([X, Y, [h(a, b) + .05 + .12 * c for a, b, c in zip(X, Y, qd[:, 2])]]), np.full(500, .0055))
    A.Wood(46, seed, box=(-24, 24, 18, 40), h=(3., 5.2), z=h)
    return h


def oldlift(h, x=1.2, y=2.6, s=1.):
    """The cage in the grass, crooked, its lamp off, a bird on the top."""
    L_ = I.Lift(loc=(x, y, h(x, y) - .08), lamp=0)
    L_.E.rotation_euler = (.03, -.09, .25)
    L_.E.scale = (s,) * 3
    L_.power(0)
    L_.dial(.02)
    for i in range(12):
        a = -PI / 2 + 1.15 + (2 * PI - 2.3) * i / 11
        P = [(1.28 * math.cos(a + .10 * math.sin(j * 1.3 + i)), 1.28 * math.sin(a + .10 * math.sin(j * 1.3 + i)), .22 * j) for j in range(3 + i % 5)]
        K.tube("iv", P, .012, A.LEAF(), L_.E)
        for p in P[1:]:
            K.prim("uv_sphere", "iv", A.LEAF(), L_.E, loc=p, rot=(0, .5, a), scale=(.05, .015, .06), segments=12, ring_count=8)
    return L_


def bucket(par=None, water=True):
    E = K.empty("bk", (0, 0, 0), par)
    V.lathe("bk", [(0, 0), (.115, 0), (.120, .01), (.165, .26), (.172, .265), (.172, .275), (.158, .272), (.112, .02), (0, .015)], I.GOLD(), E, n=60)
    K.tube("bk", [(-.168, 0, .25), (-.13, 0, .40), (0, 0, .46), (.13, 0, .40), (.168, 0, .25)], .008, A.STEEL(), E)
    if water:
        K.prim("cylinder", "bk", K.pbr("t_bw", (.02, .20, .16), .03, coat=1.), E, loc=(0, 0, .215), radius=.150, depth=.01, vertices=60)
    return E


def tiny(loc, s=.25, face=False):
    """The one small white cloud."""
    E = K.empty("ti", loc)
    E.scale = (s,) * 3
    for i, (p, r) in enumerate((((0, 0, 0), .52), ((-.52, 0, -.14), .36), ((.54, 0, -.12), .40), ((-.22, .05, .28), .34), ((.26, .04, .30), .32), ((.0, 0, -.22), .45))):
        I.puff(p, r, "lemon", E, i)
    EY = Q.eyes(E, .055, .15, -.52, .08) if face else []
    return E, EY


def s_job(S, T):
    """And you, Burghi? Do you stay in your job? Ziad leans on the crooked cage in the washed meadow; Burghi hangs a board on the bars, upside down, hammers the nail with his hat."""
    h = meadow(1)
    oldlift(h, .75, 2.3)
    b = I.burghi(hat=False)
    z = I.ziad((-.62, 1.05, h(-.62, 1.05)), .30)
    HT = I.pillbox(None, 1.)
    BD = K.empty("bd", (.42, .98, 1.42))
    K.prim("cube", "bd", A.WOOD(), BD, scale=(.30, .02, .17), size=2, bevel=.012)
    for s in (-1, 1):
        K.tube("bd", [(s * .20, 0, .16), (0, .02, .36)], .006, A.LEATH(), BD)
    K.mesh("bd", [(-.09, -.026, .08), (.09, -.026, .08), (0, -.026, -.09)], [(0, 2, 1)], I.RED(), BD, smooth=False)
    I.key(1.35, (0, .9, 1.2))

    def anim(t, lt, u):
        kn = lt * 2.2 % 1
        hit = math.exp(-kn * 6) * (u < .62)
        s = math.sin(lt * 2.)
        off = seg(u, .62, .70)
        bu(T, t, lt, b, .30, .40, lerp(-.35, .2, off), z=h(.3, .4) + .03, look=(lerp(.3, -.7, off), lerp(.6, .1, off)), wide=.8, brow=.5, nod=-.10 * (1 - off), tilt=.05 * s, arms=(1.2, lerp(2.3 - .45 * hit, 1.3, off)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        HT.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, .03, .02))
        HT.rotation_euler = (-.6 - .6 * hit, 0, 0)
        BD.rotation_euler = (0, .10 * math.sin(lt * 3) + .06 * hit, 0)
        zi(T, t, z, (.42, -.22, 1.18 + .03 * s, -1.3, .2), (-.36, -.24, 1.08 - .02 * s, -1.1, .3), ease(seg(u, .02, .14)), .2, yaw=.42, pitch=.04, brows=.6, blink=lt - 1.0)
        cam((lerp(-1.1, .15, ease(u)), lerp(-2.6, -2.0, u), lerp(1.15, 1.35, u)), (.02, 1.0, lerp(1.20, 1.26, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bucket(S, T):
    """They closed the shop! And my wages were... a bucket of water! Burghi holds it up proudly, tips it a little; looks into it: his own face, a duck of tin swims round it; a splash over his own wheel."""
    h = meadow(2)
    b = I.burghi()
    BK = bucket()
    DU = K.empty("du", (0, 0, .235), BK)
    K.prim("uv_sphere", "du", I.SAFF(), DU, loc=(0, 0, .02), scale=(.050, .036, .030), segments=26, ring_count=16)
    K.prim("uv_sphere", "du", I.SAFF(), DU, loc=(.036, 0, .062), radius=.026, segments=22, ring_count=14)
    K.prim("cone", "du", I.RED(), DU, loc=(.066, 0, .060), rot=(0, PI / 2, 0), radius1=.011, depth=.026, vertices=12)
    n = 160
    q = np.random.default_rng(3).random((n, 4))
    SP = W.Dots(n, (.40, .90, .66), .5, "sp")
    I.key(1.35, (0, .5, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        z0 = h(0, .6)
        k = ease(seg(u, .45, .58))
        bu(T, t, lt, b, 0, .62, .12 * s * (1 - k), z=z0 + .03, look=(0, -.7 * k), wide=.6 + .5 * k, brow=lerp(-.7, .8, k), nod=.12 * k, tilt=.08 * s, arms=(1.5 + .1 * s, 1.5 + .1 * s), blink=lt - 1.3)
        tp = .16 * math.sin(lt * 3.1) * k
        BK.location = (0, .12, z0 + lerp(.70, .84, k))
        BK.rotation_euler = (.10 + .10 * k, tp, 0)
        DU.location = (.085 * math.cos(lt * 1.6), .085 * math.sin(lt * 1.6), .222 + .004 * math.sin(lt * 7))
        DU.rotation_euler.z = lt * 1.6 + PI / 2
        g = np.clip((u - .72 - .06 * q[:, 0]) / .18, 0, 1)
        SP.set(np.column_stack([.17 + .22 * g + .10 * (q[:, 1] - .5), .10 - .12 * g * q[:, 2], z0 + 1.10 + .14 * g - 1.25 * g * g]), .016 * (.3 + q[:, 3]) * ((g > 0) & (g < 1)) + 1e-5)
        cam((lerp(.9, -.30, ease(u)), lerp(-1.65, -1.25, u), lerp(1.30, 1.55, u) + z0), (0, .45, lerp(1.06, 1.12, u) + z0), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_drink(S, T):
    """Great wages: from it every living thing drinks. Ziad lifts the bucket and pours a slow glass-clear arc over the meadow; where it falls flowers open; a sparrow, a beetle, a snail come to drink."""
    h = meadow(3, flow=26)
    z = I.ziad((-.42, 1.0, h(-.42, 1.0)), .22)
    BK = bucket()
    n = 900
    q = np.random.default_rng(3).random((n, 4))
    WT = W.Dots(n, (.36, .86, .62), .45, "wt")
    FL = []
    for i in range(9):
        a = i * 2.4
        x, y = .62 + .16 * math.sqrt(i) * math.cos(a), .72 + .11 * math.sqrt(i) * math.sin(a)
        E = K.empty("fl", (x, y, h(x, y)))
        K.tube("fl", [(0, 0, 0), (.01, 0, .10), (0, 0, .20 + .03 * (i % 3))], .007, A.LEAF(), E)
        P = []
        for j in range(9):
            X_ = K.empty("pe", (0, 0, .20 + .03 * (i % 3)), E)
            X_.rotation_euler = (0, 0, j * 2 * PI / 9)
            o = K.prim("uv_sphere", "fl", (I.SAFF(), I.RED(), mat("t_or", (.90, .24, .02), .7))[i % 3], X_, loc=(0, -.045, 0), scale=(.020, .045, .006), segments=14, ring_count=8)
            P.append(X_)
        K.prim("uv_sphere", "fl", I.GOLD(), E, loc=(0, 0, .205 + .03 * (i % 3)), radius=.020, segments=16, ring_count=10)
        FL.append((E, P, i))
    I.key(1.35, (0, .8, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 2.)
        k = ease(seg(u, .10, .26))
        c = Vector((.12, .52, lerp(1.0, 1.26, k) + .01 * s))
        BK.location, BK.rotation_euler = c, (0, 1.25 * k, 0)
        lip = BK.matrix_basis @ Vector((.165, 0, .27))
        g = (q[:, 0] + lt * 1.5) % 1
        tx, ty = .62 + .22 * (q[:, 1] - .5) * 2, .72 + .16 * (q[:, 2] - .5) * 2
        zt = h(.62, .72) + .05
        on = seg(u, .24, .32)
        P = np.column_stack([lip.x + (tx - lip.x) * g, lip.y + (ty - lip.y) * g, lip.z + .06 * g - (lip.z + .06 - zt) * g * g])
        WT.set(P, (.006 + .008 * q[:, 3]) * (q[:, 0] < on) + 1e-5)
        for E, P_, i in FL:
            o = ease(seg(u, .34 + .035 * i, .52 + .035 * i))
            E.scale = (.35 + .85 * o,) * 3
            for X_ in P_:
                X_.rotation_euler.x = lerp(1.35, .15 + .06 * math.sin(lt * 3 + i), o)
        zi(T, t, z, A.grip(z, c + Vector((.05, .02, .40 if k < .3 else .13)), -1., .9), A.grip(z, BK.matrix_basis @ Vector((-.13, .03, .03)), -.9, .8), ease(seg(u, .0, .10)), yaw=lerp(.35, .05, seg(u, .62, .74)), pitch=lerp(.22, .02, seg(u, .62, .74)), brows=.5, blink=lt - 1.4)
        cam((lerp(1.1, .0, ease(u)), lerp(-1.7, -1.5, u), lerp(.65, 1.20, u)), (.16, .8, lerp(.85, 1.08, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_sky(S, T):
    """How lovely this sky is! There is nothing in it! Burghi lies in the grass, claws behind his head, sunglasses on; the camera comes up out of the flowers, over him, into the clean sky, reflected in his glasses."""
    h = meadow(4, 1.3, box=((-4, 4), (-.6, 7)), n=1900)
    b = I.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    gl = K.pbr("t_sg", (.02, .035, .025), .04, coat=1.)
    for s in (-1, 1):
        K.prim("uv_sphere", "sg", gl, H, loc=(s * .125, -.30, .275), scale=(.125, .045, .100), segments=40, ring_count=24)
    K.tube("sg", [(-.33, -.10, .29), (-.25, -.28, .32), (0, -.345, .32), (.25, -.28, .32), (.33, -.10, .29)], .014, I.RED(), H)
    HT = I.pillbox(None, 1.)
    HT.location, HT.rotation_euler = (.62, .30, h(.62, .30) + .06), (.12, .1, .5)
    X = K.tube("gs", [(0, -.23, .13), (.04, -.36, .12), (.10, -.50, .17)], .007, A.LEAF(), H)
    I.key(1.35, (0, .4, .4))

    def anim(t, lt, u):
        s = math.sin(lt * 1.8)
        z0 = h(0, .6)
        b.location = (.40, .55, z0 + .30)
        b.rotation_euler = (-.95, -.95, .0)
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=.6, brow=.7, tilt=.07 * s, nod=-.05, arms=(2.75, 2.75), blink=9)
        k = ease(u)
        cam((lerp(-1.3, -.55, k), lerp(-1.5, -1.0, k), lerp(.30, 1.45, k) + z0), (lerp(-.2, -.15, k), .75, lerp(.50, .62, k) + z0), 22, roll=lerp(-.10, .10, k))
        return {}
    return anim


def s_small(S, T):
    """Except this one: small and sweet. Ziad stretches out a hand; over it, no bigger than a cat, a small white cloud sails along; he tickles it, it sneezes one drop."""
    h = meadow(5)
    z = I.ziad((-.46, 1.0, h(-.46, 1.0)), .28)
    E, EY = tiny((0, 0, 0), .30, True)
    DP = K.prim("uv_sphere", "dp", K.pbr("t_dr", (.36, .78, .64), .04, coat=1., emit=(.26, .80, .58), es=.2), None, scale=(.018, .018, .024), segments=20, ring_count=14)
    I.key(1.35, (0, .8, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 2.)
        k = ease(seg(u, 0, .34))
        sn = seg(u, .62, .65) * math.exp(-max(0, u - .65) * 14)
        c = Vector((lerp(1.9, .36, k), .55, 1.55 + .03 * s))
        E.location = c
        E.scale = (.30 * (1 + .12 * sn), .30 * (1 + .10 * sn), .30 * (1 - .14 * sn))
        E.rotation_euler.z = -.25
        for e_, p in EY:
            e_.scale.z = .15 if .55 < u < .67 else (.6 if .42 < u < .55 else 1)
            p.location.x = -.018
        g = seg(u, .64, .85)
        DP.location = (c.x, c.y - .10, c.z - .12 - 1.3 * g * g)
        DP.scale = tuple(v * (0 < g < 1) + 1e-5 for v in (.018, .018, .024))
        tk = seg(u, .40, .46) * (1 - seg(u, .58, .62))
        zi(T, t, z, A.grip(z, Vector((lerp(.06, .18, k), .50, 1.26 + .06 * tk + .02 * math.sin(lt * 14) * tk)), -.2, .9), (-.36, -.24, 1.08 - .02 * s, -1.1, .3), ease(seg(u, .02, .16)), .6 * seg(u, .30, .42), yaw=.40, pitch=-.04, brows=.7, blink=lt - 1.2)
        cam((lerp(-.9, .30, ease(u)), lerp(-1.9, -1.40, u), lerp(1.15, 1.45, u)), (.02, .8, lerp(1.32, 1.40, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ding(S, T):
    """Far away, very small: ding. Under the small cloud, on the green hill, no bigger than a thimble, a tiny brass cage lights its lamp; its needle jumps from nought to one; the camera flies down to it through the grass."""
    h = meadow(6, 1.2, box=((-3, 3), (-.4, 6)), n=2200)
    x, y = .10, 1.5
    L_ = I.Lift(loc=(x, y, h(x, y) + .01), lamp=2.0)
    L_.E.scale = (.16,) * 3
    E, EY = tiny((x, y, .98), .34, True)
    WM = I.warm(160, ((x - .10, x + .10), (y - .1, y + .1), (.05, .85)), 5, r=(.004, .009))
    I.key(1.3, (0, 1.4, .6))

    def anim(t, lt, u):
        on = seg(u, .34, .36)
        L_.L.data.energy = 2.4 * on
        bpy.data.materials[I.AMB_NAME()].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.4 * on
        L_.dial(lerp(.02, .14, on) + .03 * math.exp(-max(0, u - .36) * 9) * math.sin(max(0, u - .36) * 70) * on)
        L_.E.location.z = h(x, y) + .01 + .10 * ease(seg(u, .55, 1))
        WM(lt, .9, .02, seg(u, .40, .7))
        E.location = (x + .03 * math.sin(lt), y, .98 + .10 * ease(seg(u, .55, 1)))
        E.scale = (.34 * (1 + .12 * ease(seg(u, .6, 1))),) * 3
        for e_, p in EY:
            p.location.z = -.02
            e_.scale.z = .1 if .20 < u < .24 else 1
        k = ease(seg(u, 0, .6))
        cam((lerp(-1.4, -.22, k), lerp(-2.6, .10, k), lerp(1.6, .42, k)), (x, y, lerp(.7, .52, k)), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_pressed(S, T):
    """Ziad... who pressed the button? Burghi, very near, frozen; only the eyes go to the side; behind him, out of focus of nothing, the small cloud, now as big as a cow, peeps over his shoulder."""
    h = meadow(7)
    b = I.burghi()
    E, EY = tiny((.95, 2.0, 1.45), .85, True)
    LF = I.Lift(loc=(.95, 2.0, .1), lamp=10)
    LF.E.scale = (.26,) * 3
    I.key(1.35, (0, .6, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2)
        z0 = h(-.12, .5)
        k = ease(seg(u, .15, .8))
        E.location = (lerp(1.35, .72, k), 2.0, lerp(1.0, 1.72, k) + .03 * s)
        E.scale = (.62 + .30 * k,) * 3
        LF.E.location = (E.location.x, 2.0, .15 + .35 * k)
        for e_, p in EY:
            p.location.x = -.02
            e_.scale.z = .1 if .55 < u < .59 else 1
        e2 = seg(u, .45, .52)
        bu(T, t, lt, b, -.12, .50, .10, z=z0 + .03, look=(lerp(0, .9, e2), .1 + .2 * e2), wide=1.1, brow=-.6, tilt=.03 * math.sin(lt * 21) * e2, arms=(1.0 + .05 * s, 1.0 - .05 * s), blink=lt - .9)
        cam((lerp(.5, -.25, ease(u)), lerp(-1.35, -1.05, u), lerp(1.22, 1.30, u) + z0), (.10, .5, lerp(1.20, 1.26, u) + z0), 24, roll=lerp(.03, -.05, u))
        return {}
    return anim


def s_began(S, T):
    """Every big shop began like this! Ziad turns to us; behind his back the small cloud swells, puff by puff, gets a dark foot, a flat hat; in its belly the first light."""
    h = meadow(8, 1.15)
    z = I.ziad((-.42, .95, h(-.42, .95)), .14)
    PU = []
    q = random.Random(5)
    for i in range(70):
        f = i / 70
        a = i * 2.4
        if i < 46:
            r = 1.7 * math.sqrt((i % 23 + .5) / 23) * (1 - .25 * f)
            p = (2.0 + r * math.cos(a), 11 + .7 * r * math.sin(a), 2.0 + 5.2 * f / .66)
            R_ = q.uniform(.75, 1.05)
        else:
            r = 4.2 * math.sqrt((i - 46 + .5) / 24)
            p = (2.4 + r * math.cos(a), 11 + .6 * r * math.sin(a), 7.8)
            R_ = q.uniform(.7, .9)
        PU.append((I.puff((0, 0, 0), 1., "dark" if i < 12 else "storm" if i < 24 else "lemon", None, i), Vector(p), R_, f, i >= 46))
    l = K.light("POINT", (2.0, 8.2, 3.6), 0, (.60, .95, 1), .6)
    I.key(1.3, (0, .9, 1.4))

    def anim(t, lt, u):
        for o, p, R_, f, hat in PU:
            k = ease(seg(u, .06 + .66 * f, .20 + .66 * f))
            o.location = Vector((p.x, p.y, lerp(1.6, p.z, k)))
            rr = R_ * k + 1e-4
            o.scale = (rr * 1.2, rr, rr * (.5 if hat else 1))
        l.data.energy = 1800 * V.zap(lt, [2.2])
        s = math.sin(lt * 2.)
        zi(T, t, z, (.42, -.26, lerp(1.10, 1.42, ease(seg(u, .3, .45))) + .03 * s, -1.3, .2), (-.38, -.26, 1.12 - .03 * s, -1.2, .3), ease(seg(u, .02, .14)), .2, yaw=.05, pitch=.0, brows=lerp(.3, .9, seg(u, .4, .5)), blink=lt - 1.0)
        cam((lerp(-.8, .25, ease(u)), lerp(-1.7, -2.2, u), lerp(1.45, 1.10, u)), (lerp(-.1, .25, u), 1.2, lerp(1.38, 1.62, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_run(S, T):
    """Come, let us run! I shall never wear this hat again! Burghi throws the hat high over his shoulder and races towards us through the flowers; the wind takes the hat, up, up, onto the head of the cloud."""
    h = meadow(9, 1.3, box=((-4, 4), (.2, 14)), n=1900, flow=90)
    b = I.burghi(hat=False)
    HT = I.pillbox(None, 1.)
    E, EY = tiny((1.0, 7.5, 3.0), 1.9, True)
    n = 260
    q = np.random.default_rng(3).random((n, 4))
    PT = W.Dots(n, (1, .42, .05), .4, "pt")
    I.key(1.4, (0, 1.5, 1.2))

    def anim(t, lt, u):
        k = seg(u, .26, 1)
        y = lerp(3.0, .55, k ** 1.2)
        x = .28 * math.sin(lt * 2.2) * k - .25
        z0 = h(x, y)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, x, y, .10 * s * k, z=z0 + .03 + .05 * abs(s) * k, look=(.1, .1), wide=1.1, brow=-.5, nod=.10 * k, tilt=.10 * s * k, arms=(lerp(1.2, 2.3 + .3 * s, k), lerp(2.6, 2.3 - .3 * s, seg(u, .14, .3))), blink=lt - 1.6)
        g = seg(u, .16, .72)
        p0, p1 = Vector((.05, 3.0, z0 + 1.7)), E.matrix_basis @ Vector((.03, -.10, .60))
        c = p0.lerp(p1, g) + Vector((0, 0, 1.5 * math.sin(PI * g)))
        if g <= 0:
            bpy.context.view_layer.update()
            c = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, 0, .05))
        HT.location, HT.rotation_euler = c, (14 * g if g < 1 else .15, 0, .2)
        HT.scale = (1 + 2.0 * g,) * 3
        E.location = (1.0 + .1 * math.sin(lt), 7.5, 3.0 + .06 * math.sin(lt * 2))
        for e_, p in EY:
            p.location.z = .02 if g < 1 else -.0
            e_.scale.z = .55 if g >= 1 else 1
        a = q[:, 1] * 6.283
        f = (q[:, 0] + lt * 1.1) % 1
        PT.set(np.column_stack([x + (.2 + .7 * f) * np.cos(a), y + .3 + .8 * f * np.abs(np.sin(a)), z0 + .1 + .8 * f * q[:, 2] - .5 * f * f]), .014 * q[:, 3] * (1 - f) * min(1, k * 6) + 1e-5)
        cam((lerp(.8, -.15, ease(u)), lerp(-1.2, -1.5, u), lerp(.75, 1.05, u)), (lerp(.2, .0, u), 2.0, lerp(1.45, 1.35, u)), 21, roll=lerp(.06, -.08, u) + .01 * s * k)
        return {}
    return anim


def s_you(S, T):
    """And you, what would you buy from the cloud shop? Ziad with a tray round his neck like a pedlar: on it, on saffron cloth, a jar with lightning, a white hail onion, a small rain cloud, a drop as big as an egg; he shows one after the other."""
    h = meadow(10)
    z = I.ziad((0, 1.0, h(0, 1.0)), .0)
    TR = K.empty("tr", (0, .50, 1.0))
    K.prim("cube", "tr", A.WOOD(), TR, scale=(.46, .20, .015), size=2, bevel=.012)
    K.prim("cube", "tr", I.SAFF(), TR, loc=(0, 0, .018), scale=(.43, .17, .004), size=2)
    for s in (-1, 1):
        K.prim("cube", "tr", A.WOOD(), TR, loc=(0, s * .20, .03), scale=(.47, .010, .035), size=2, bevel=.006)
        K.prim("cube", "tr", A.WOOD(), TR, loc=(s * .46, 0, .03), scale=(.010, .20, .035), size=2, bevel=.006)
        K.tube("tr", [(s * .45, .10, .04), (s * .30, .34, .26), (s * .11, .47, .42)], .010, A.LEATH(), TR)
    o = V.lathe("jr", [(.02, 0), (.075, 0), (.085, .02), (.085, .16), (.06, .19), (.06, .21)], K.pbr("t_jr", (.60, .85, .68), .03, coat=1., alpha=.22), TR, n=50)
    o.location = (-.32, 0, .022)
    o.visible_shadow = False
    K.prim("cylinder", "jr", I.GOLD(), TR, loc=(-.32, 0, .245), radius=.068, depth=.03, vertices=40, bevel=.006)
    B = I.Bolt((-.32, 0, .20), (-.32, 0, .03), 5, .006, .30, 9, 3, par=TR, watt=3)
    I.halfstone((-.10, -.02, .10), .080, TR, 5, (0, 0, 0))
    E, EY = tiny((.12, 0, .17), .13, True)
    E.parent = TR
    DR = W.Dots(30, (.30, .90, .62), .6, "dr")
    q = np.random.default_rng(3).random((30, 3))
    DR.o.parent = TR
    v = V.lathe("dp", [(0, -.05), (.030, -.042), (.050, -.012), (.047, .016), (.024, .052), (.006, .085), (0, .095)], K.pbr("t_dr2", (.10, .50, .38), .04, coat=1., emit=(.10, .55, .38), es=.10), TR, n=40)
    v.location = (.33, 0, .075)
    I.key(1.4, (0, .8, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.)
        TR.location = (0, .50, 1.02 + .012 * s)
        TR.rotation_euler = (.12, .02 * s, 0)
        B.on(.8 * V.zap(lt % .9, [.2, .5]))
        g = (q[:, 0] + lt * 1.3) % 1
        DR.set(np.column_stack([.12 + .13 * (q[:, 1] - .5), .06 * (q[:, 2] - .5), .12 - .095 * g]), np.full(30, .0045))
        k = seg(u, .16, .80)
        x = lerp(-.32, .33, k)
        ri = ease(seg(u, .5, .6))
        zi(T, t, z, (lerp(.46, x, ri), lerp(-.36, -.50, ri), lerp(1.06, 1.34, ri) + .02 * s, lerp(-.8, .2, ri), .4), (lerp(x, -.46, ri), lerp(-.50, -.36, ri), lerp(1.34, 1.06, ri) + .02 * s, lerp(.2, -.8, ri), .4), ease(seg(u, .0, .10)), .5, yaw=.12 * math.sin(lt * 1.4), pitch=.04, brows=.8, blink=lt - 1.5)
        cam((lerp(-.8, .25, ease(u)), lerp(-1.6, -1.15, u), lerp(1.55, 1.48, u)), (0, .75, lerp(1.22, 1.26, u)), 23, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_write(S, T):
    """Write to us! And follow us, before the door shuts! Burghi stands in the closing door of the little cage: the brass gate slides from both sides; he holds it apart with claws and head, a letter flutters in."""
    h = meadow(11)
    L_ = I.Lift(loc=(0, 1.75, h(0, 1.75)), lamp=60, open_=.62)
    b = I.burghi()
    GT = []
    for s in (-1, 1):
        E = K.empty("gt", (s * .75, .42, h(0, 1.75)))
        for i in range(6):
            K.tube("gt", [(s * .10 * i, 0, .05), (s * .10 * i, 0, 2.25)], .016, I.GOLD(), E)
        for zz in (.05, .75, 1.5, 2.25):
            K.tube("gt", [(0, 0, zz), (s * .5, 0, zz)], .016, I.GOLD(), E)
        for j in range(3):
            K.tube("gt", [(0, 0, .05 + .75 * j), (s * .5, 0, .80 + .75 * j)], .009, I.GOLD(), E)
        GT.append((E, s))
    LT = [R.letter(None, .55) for _ in range(4)]
    I.key(1.35, (0, .8, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        g = lerp(.62, .36, ease(seg(u, .05, .40))) + .03 * s * seg(u, .4, .45)
        for E, d in GT:
            E.location.x = d * g
        z0 = h(0, 1.75)
        bu(T, t, lt, b, 0, .55, .10 * s, z=z0 + .03, look=(.1 * s, .0), wide=.9, brow=lerp(.7, -.5, seg(u, .4, .5)), nod=.05, tilt=.10 * s * seg(u, .4, .45), arms=(1.75, 1.75), blink=lt - 1.2)
        for i, o in enumerate(LT):
            f = (seg(u, .10 + .12 * i, .75 + .06 * i))
            p = Vector((-1.9 + 1.2 * i, -.7, 1.9 - .2 * i)).lerp(Vector((.10 * (i - 1.5), .75, 1.75)), f)
            o.location = p + Vector((.12 * math.sin(lt * 5 + i), 0, .10 * math.sin(lt * 7 + i)))
            o.rotation_euler = (1.2 + .5 * math.sin(lt * 5 + i), .4 * math.sin(lt * 4 + i), .5 * math.sin(lt * 3 + i))
            o.scale = (.55 * (1 if 0 < f < 1 else 1e-3),) * 3
        cam((lerp(.8, -.25, ease(u)), lerp(-2.0, -1.55, u), lerp(1.15, 1.25, u) + z0), (0, .5, lerp(1.10, 1.16, u) + z0), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def table(seed=1):
    """A dark green laboratory table in warm light, oat flakes on it at the places of towns."""
    A.air("cellar", .9)
    K.prim("cylinder", "ta", mat("t_tt", (.010, .055, .036), .35, coat=.5), None, loc=(0, 1.1, .72), radius=1.35, depth=.08, vertices=120, bevel=.02)
    K.prim("torus", "ta", I.GOLD(), None, loc=(0, 1.1, .755), major_radius=1.35, minor_radius=.028, major_segments=120)
    I.bank([(-6, 14, 2, 2.2), (6, 15, 2.4, 2.6), (0, 18, 3.5, 3)], "steam", 3)
    q = random.Random(11)
    N = [(.02, 1.02)]
    while len(N) < 30:
        a, r = q.uniform(0, 2 * PI), 1.12 * math.sqrt(q.random())
        p = (r * math.cos(a), 1.1 + r * math.sin(a))
        if min(math.hypot(p[0] - x, p[1] - y) for x, y in N) > .25 or len(N) < 9 and .13 < min(math.hypot(p[0] - x, p[1] - y) for x, y in N) and r < .4:
            N.append(p)
    ot = mat("t_oat", (.70, .50, .24), .9, bump=.8, bscale=40)
    O = []
    for i, (x, y) in enumerate(N):
        O.append([K.prim("uv_sphere", "oa", ot, None, loc=(x + .022 * math.cos(j * 2.1), y + .022 * math.sin(j * 2.1), .772 + .010 * j), rot=(.3 * j, .2, j), scale=(.040, .026, .011), segments=16, ring_count=10) for j in range(3)])
    # the net: nearest free town joins the net; then a few cross ways
    D_ = lambda a, b: math.hypot(N[a][0] - N[b][0], N[a][1] - N[b][1])
    inn, E = [0], []
    while len(inn) < len(N):
        a, b = min(((a, b) for a in inn for b in range(len(N)) if b not in inn), key=lambda k: D_(*k) + .10 * len([e for e in E if k[0] in e[:2]]))
        E.append((a, b))
        inn.append(b)
    for a in range(len(N)):
        for b in range(a):
            if D_(a, b) < .40 and (b, a) not in E and (a, b) not in E and q.random() < .35:
                E.append((b, a))
    dist = {0: 0.}
    for a, b in E:
        if b not in dist:
            dist[b] = dist.get(a, 0) + D_(a, b)
    ym = K.pbr("t_sl", (.92, .52, .010), .18, coat=1., emit=(1, .42, .01), es=.16, sss=.2, bump=.3, bscale=30)
    V_ = []
    for a, b in E:
        (x0, y0), (x1, y1) = N[a], N[b]
        nx, ny = -(y1 - y0), x1 - x0
        w = [q.uniform(-.10, .10) for _ in range(3)]
        P = [(x0, y0, .775)] + [(x0 + (x1 - x0) * f + nx * w[j], y0 + (y1 - y0) * f + ny * w[j], .782) for j, f in enumerate((.25, .5, .75))] + [(x1, y1, .775)]
        c = K.tube("sl", P, .020 if len(V_) < 14 else .012, ym)
        c.data.resolution_u = 8
        V_.append((c, dist.get(a, 0), D_(a, b)))
    BL = []
    for i, (x, y) in enumerate(N):
        o = K.prim("uv_sphere", "sl", ym, None, loc=(x, y, .775), scale=(.055, .055, .022), segments=26, ring_count=16)
        BL.append((o, dist.get(i, 0), .055 + .05 * (i == 0)))
    top = max(d + l for _, d, l in V_)

    def f(k, t=0.):
        r = k * top * 1.02
        for c, d, l in V_:
            c.data.bevel_factor_end = max(0., min(1., (r - d) / l))
            c.hide_render = r <= d
        for o, d, s in BL:
            g = min(1, max(0, (r - d) * 7))
            o.scale = (s * g * (1 + .10 * math.sin(t * 3 + d * 9)) + 1e-5, s * g * (1 + .10 * math.sin(t * 3 + d * 9 + 1)) + 1e-5, .024 * g + 1e-5)
    return f, N


def s_map(S, T):
    """And in the next film: a creature with no brain drew the map of Tokyo! On a dark table oat flakes lie; from the middle something yellow and shining creeps, branches, finds flake after flake, until the whole table is one glowing net of lines like the plan of an underground; Ziad's face over it."""
    G, N = table()
    z = I.ziad((-.05, 2.75, 0), .0)
    I.key(1.15, (0, 1.4, 1.0))
    l = K.light("POINT", (0, 1.1, 1.5), 7, (1, .74, .30), .3)

    def anim(t, lt, u):
        G(ease(seg(u, .06, .86)), lt)
        s = math.sin(lt * 2.)
        zi(T, t, z, (.50, -.46, 1.02 + .03 * s, -.9, .3), (-.50, -.46, 1.02 - .03 * s, -.9, .3), ease(seg(u, .0, .12)), yaw=.12 * math.sin(lt * 1.2), pitch=.24, brows=.7, blink=lt - 1.6)
        k = ease(u)
        cam((lerp(-1.1, .35, k), lerp(-.7, -1.35, k), lerp(1.35, 2.05, k)), (0, lerp(1.0, 1.75, k), lerp(.80, 1.02, k)), 22, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_cousin(S, T):
    """No brain? That is my cousin! Burghi leans over the table's edge, lifts the lid of his own head: it is empty, a spring jumps out; a yellow finger of the slime feels its way to his claw: they shake hands."""
    G, N = table()
    G(1.)
    b = I.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    sc = K.empty("sp", (0, 0, .44), H)
    SP = K.tube("sp", [(.05 * math.cos(i * 1.1), .05 * math.sin(i * 1.1), .016 * i) for i in range(26)], .009, A.STEEL(), sc)
    BB = K.prim("uv_sphere", "sp", I.RED(), sc, loc=(0, 0, .45), radius=.045, segments=26, ring_count=16)
    LD = K.empty("ld", (0, 0, 0))
    V.lathe("ld", [(0, .085), (.08, .075), (.15, .045), (.19, 0), (.18, -.005), (.14, .035), (0, .07)], K.pbr("t_hd", (.04, .42, .40), .35, coat=.6), LD, n=50)
    ym = bpy.data.materials["t_sl"]
    FG = K.tube("fi", [(.35, .60, .78), (.40, .50, .90), (.38, .42, 1.0), (.34, .36, 1.02)], .034, ym, None, [1.6, 1., .9, 1.2])
    TP = K.prim("uv_sphere", "fi", ym, None, radius=.055, segments=26, ring_count=16)
    I.key(1.3, (0, .5, 1.2))

    def anim(t, lt, u):
        G(1., lt)
        s = math.sin(lt * 7)
        op = ease(seg(u, .10, .22))
        bn = 1 + .35 * math.exp(-max(0, u - .18) * 7) * math.sin(max(0, u - .18) * 50) if u > .18 else .25
        sh = seg(u, .52, .60)
        b.scale = (1,) * 3
        bu(T, t, lt, b, -.22, .30, .25, z=.10, look=(.7 * sh, -.5 * sh), wide=.8, brow=.9, nod=.05, tilt=.10 * math.sin(lt * 4), arms=(lerp(1.2, 2.5, op), 1.55 + .16 * s * sh), blink=lt - 1.1)
        bpy.context.view_layer.update()
        sc.scale = (op + 1e-4, op + 1e-4, op * bn + 1e-4)
        top = H.matrix_world @ Vector((0, 0, .43))
        ha = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.02, .06))
        LD.location = top.lerp(ha, op)
        LD.rotation_euler = (0, -.5 * op, 0)
        h1 = bpy.data.objects["b_hand.1"].matrix_world.translation
        g = ease(seg(u, .30, .52))
        e = Vector((.42, .62, .80)).lerp(h1 + Vector((.04, .0, .03)), g)
        A.pts(FG, [(.46, .75, .77), Vector((.52, .60, .85)).lerp(e + Vector((.14, .12, -.04)), g), (e + Vector((.05, .05, -.01))), e])
        TP.location = e
        cam((lerp(.9, -.10, ease(u)), lerp(-1.6, -1.25, u), lerp(1.65, 1.50, u)), (.04, .45, lerp(1.10, 1.16, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_oats(S, T):
    """No: this one is yellow, and sticky, and it loves oats! Ziad holds a spoon of oats over the table; the yellow net rises like a cat, stretches a hundred fingers to it, takes the spoon out of his hand; last picture: two bubbles like eyes look at us."""
    G, N = table()
    z = I.ziad((-.62, 2.05, 0), .22)
    ym = bpy.data.materials["t_sl"]
    SPN = K.empty("spn", (0, 0, 0))
    K.prim("uv_sphere", "spn", I.GOLD(), SPN, scale=(.075, .050, .016), segments=30, ring_count=16)
    K.tube("spn", [(-.07, 0, .004), (-.20, 0, .03), (-.36, 0, .05)], .009, I.GOLD(), SPN)
    ot = bpy.data.materials["t_oat"]
    for i in range(12):
        K.prim("uv_sphere", "spn", ot, SPN, loc=(.045 * math.cos(i * 2.4) * math.sqrt(i / 12), .032 * math.sin(i * 2.4) * math.sqrt(i / 12), .020 + .004 * (i % 3)), rot=(.4 * i, .3, i), scale=(.022, .015, .006), segments=12, ring_count=8)
    AR = [(K.tube("fi", [(0, 0, 0)] * 4, .034, ym, None, [1.8, 1.1, .8, .45]), i) for i in range(17)]
    BD = K.prim("uv_sphere", "fi", ym, None, loc=(.10, 1.0, .78), segments=50, ring_count=30)
    ea = Q.eyes(K.empty("eb", (.10, 1.0, .9)), .050, .070, -.16, .10)
    EB = ea[0][0].parent
    I.key(1.3, (0, 1.2, 1.1))
    l = K.light("POINT", (.1, .8, 1.7), 6, (1, .74, .30), .3)

    def anim(t, lt, u):
        G(1., lt)
        s = math.sin(lt * 2.)
        k = ease(seg(u, .22, .50))
        tk = ease(seg(u, .55, .70))
        p0 = Vector((.02, 1.25, 1.42 + .015 * s))
        p = p0.lerp(Vector((.12, .95, 1.30 + .02 * math.sin(lt * 5))), tk)
        SPN.location = p
        SPN.rotation_euler = (0, .15 * tk * math.sin(lt * 6), lerp(.2, -.8, tk))
        H_ = .10 + .34 * k
        BD.location, BD.scale = (.12, .98, .77 + .10 * k), (.20 + .04 * k, .18 + .03 * k, .05 + .22 * k)
        EB.location = (.12, .98, .74 + .22 * k)
        for e_, q in ea:
            v = seg(u, .66, .74)
            e_.scale = (v + 1e-4, v + 1e-4, (.1 if .86 < u < .89 else 1) * v + 1e-4)
            q.location.x = 0
        for o, i in AR:
            a = i * 2.4
            r = .22 + .010 * i
            b0 = Vector((.12 + r * math.cos(a), .98 + .8 * r * math.sin(a), .77))
            tip = p + Vector((.05 * math.cos(a), .04 * math.sin(a), -.03 - .012 * (i % 5)))
            w = Vector((.03 * math.sin(lt * 4 + i), .03 * math.cos(lt * 3.3 + i), 0))
            e = b0.lerp(tip, k * (1 - .25 * (i % 3) * (1 - tk)))
            A.pts(o, [b0, b0.lerp(e, .35) + Vector((.10 * math.cos(a), .08 * math.sin(a), .02)) * k + w, b0.lerp(e, .72) + Vector((.05 * math.cos(a), .04 * math.sin(a), 0)) * k + w * .7, e])
        zi(T, t, z, A.grip(z, SPN.matrix_basis @ Vector((-.35, 0, .05)) if tk < .05 else p0 + Vector((-.30, .05, .06 + .10 * tk)), -1.0, .8), (-.36, -.26, 1.12 + .03 * s, -1.2, .3), ease(seg(u, .0, .08)), .5 * tk, yaw=lerp(.38, .05, seg(u, .74, .84)), pitch=lerp(.12, .0, seg(u, .74, .84)), brows=.6 + .3 * tk, blink=lt - 1.3)
        cam((lerp(1.0, .0, ease(u)), lerp(-1.0, -.75, u), lerp(1.55, 1.42, u)), (lerp(-.02, .04, u), 1.2, lerp(1.10, 1.14, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim
