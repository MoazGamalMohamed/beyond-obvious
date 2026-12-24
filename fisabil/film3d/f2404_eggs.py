"""FILM 24, scene 4: the first hall. Air that smells of eggs, half of it missing; an hourglass begins to run."""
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
SOURCES = [(1, 1, "Science World"), (3, 3, "Science World"), (5, 5, "BBC Wildlife"), (7, 7, "Science World")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .42
    m3 = w(3) + (e(3) - w(3)) * .42
    m5 = w(5) + (e(5) - w(5)) * .52
    m7 = w(7) + (e(7) - w(7)) * .36
    return [dict(t0=0, f=live(s_goggle)), dict(t0=w(0) - .3, f=live(s_egg)), dict(t0=w(1) - .3, f=live(s_notme)), dict(t0=m1, f=live(s_gas)), dict(t0=w(2) - .3, f=live(s_perfume)), dict(t0=w(3) - .3, f=live(s_mask)), dict(t0=m3, f=live(s_flames)),
            dict(t0=w(4) - .3, f=live(s_half)), dict(t0=w(5) - .3, f=live(s_puff)), dict(t0=m5, f=live(s_hundred)), dict(t0=w(6) - .3, f=live(s_howlong)), dict(t0=w(7) - .3, f=live(s_hours)), dict(t0=m7, f=live(s_tomato)),
            dict(t0=w(8) - .3, f=live(s_guests)), dict(t0=e(8) + .2, f=live(s_turn)), dict(t0=w(9) - .3, f=live(s_begin))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


class Wisp:
    """A smell one can almost see: a green-gold ribbon that curls upwards. set(t, foot, height, k)."""

    def __init__(self, seed=0, r=.030):
        self.p, self.n = seed * 1.7, 9
        self.o = K.tube("wsp", [(0, 0, i * .1) for i in range(self.n)], r, X.PUFF(.35, (.62, .70, .16)), None, [.3, .7, 1.1, 1.4, 1.6, 1.6, 1.3, .8, .1])
        X.thin(self.o)

    def set(self, t, c, h=.8, k=1.):
        A.pts(self.o, [(c[0] + k * .10 * (i / 8) ** .7 * math.sin(2.1 * i / 2 - 2.6 * t + self.p), c[1] + k * .05 * (i / 8) * math.cos(1.6 * i / 2 - 2. * t + self.p), c[2] + h * i / 8) for i in range(self.n)])
        self.o.hide_render = k < .03


def s_goggle(S, T):
    """Breath in a mask. We look out through a round glass that fogs and clears; behind it a hall of honey-coloured stone; from a crack in the floor something hisses, green and gold."""
    h = U.hall((5.2, 6.4, 3.2), (0, 1.2), seed=41, k=1.1, doors=((-2.4, 1.1, .9), (2.2, 1.3, .8)))
    U.drips([(-1.5, 2.6, 3.0), (.6, 3.2, 3.2), (1.7, 2.2, 2.9), (-.4, 4.0, 3.3)], seed=4)
    R_ = K.empty("ggl", (0, 0, 0))
    K.prim("torus", "gg", K.pbr("u_rub", (.035, .030, .018), .55, coat=.3, bump=.2, bscale=30), R_, major_radius=.235, minor_radius=.095, major_segments=90, minor_segments=24)
    K.prim("torus", "gg", U.BRASS(), R_, loc=(0, 0, .02), major_radius=.150, minor_radius=.010, major_segments=90)
    for i in range(6):
        a = PI * i / 3 + .3
        K.prim("uv_sphere", "gg", U.BRASS(), R_, loc=(.205 * math.cos(a), .205 * math.sin(a), .085), scale=(.016, .016, .010), segments=16, ring_count=10)
    FG = [K.prim("uv_sphere", "fog", X.PUFF(.22, (.86, .84, .66)), R_, scale=(.12, .12, .01), segments=30, ring_count=14) for _ in range(5)]
    X.thin(*FG)
    WS = [Wisp(i) for i in range(5)]
    HZ = U.Haze(7, ((-1.2, 1.2), (1.6, 3.), (.1, .5)), 3, a=.25, r=(.4, .8))
    K.light("AREA", (-.4, -1.9, 1.7), 3, (1, .75, .42), .3, (0, -1.3, 1.3)).visible_glossy = False

    def anim(t, lt, u):
        c = Vector((lerp(-.5, .35, ease(u)), lerp(-1.7, -1.1, u), 1.35 + .02 * math.sin(3 * lt)))
        g = Vector((lerp(-.3, .3, u), 2.2, lerp(1.35, .95, u)))
        cam(tuple(c), tuple(g), 17, roll=.05 * math.sin(1.4 * lt))
        d = (g - c).normalized()
        R_.location = c + d * .21
        R_.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        b = .5 + .5 * math.sin(3.4 * lt)
        for i, f in enumerate(FG):
            a = 1.25 * i + .3
            f.location = (.085 * math.cos(a), .085 * math.sin(a) - .05, .01)
            f.scale = (.10 * b + .001, .07 * b + .001, .004)
        HZ.set(t)
        for i, w_ in enumerate(WS):
            w_.set(t, (-.5 + .3 * i, 2.1 + .2 * (i % 2), h(0, 2.1)), 1.1 + .2 * (i % 3), 1.6)
        return {}
    return anim


def s_egg(S, T):
    """Ziad! Have you eaten a rotten egg? Burghi holds an egg cup with an egg between two fingers, as far from himself as he can; green curls rise from it; he bends over to Ziad, full of suspicion."""
    h = U.hall((5., 5.6, 3.), (0, 1.), seed=42, k=1.2, doors=((-1.9, 1.2, .9),))
    z, b = U.ziad(mask=True), U.burghi(lamp=True)
    EG = K.empty("egg", (0, 0, 0))
    V.lathe("eg", [(0, .02), (.045, .035), (.066, .085), (.058, .145), (.030, .185), (0, .195)], K.pbr("u_egs", (.72, .56, .34), .5, sss=.2, bump=.1, bscale=60), EG, n=44)
    V.lathe("eg", [(0, -.10), (.045, -.10), (.040, -.085), (.012, -.06), (.012, -.02), (.055, .03), (.060, .055), (.052, .055), (.0, .02)], U.BRASS(), EG, n=44)
    for i in range(4):
        K.tube("eg", [(.020 - .018 * i, -.055, .15 - .005 * i), (.012 - .018 * i, -.060, .13), (.004 - .018 * i, -.058, .15)], .0025, U.INK(), EG)
    WS = [Wisp(i, .016) for i in range(3)]
    U.key(.62, (0, .3, 1.1))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.52, .45, h(-.52, .45)), (0, 0, .55)
        zi(T, t, z, (.20, -.24, 1.05, -.2, 1.2), None, 1, yaw=.35, pitch=.05, brows=.9, tilt=-.08, blink=lt - 1.)
        k = ease(seg(u, .05, .35))
        bu(T, t, lt, b, lerp(.55, .42, k), .40, -.55, z=h(.4, .4), look=(-.65, .15), wide=lerp(1, .45, k), brow=.5, tilt=lerp(0, -.16, k), nod=.10 * k, arms=(1.75, 1.3), blink=lt - 1.9)
        bpy.context.view_layer.update()
        EG.location = claw(-1) + Vector((-.02, -.04, .10))
        EG.rotation_euler = (0, .08 * math.sin(5 * lt), .2)
        for i, w_ in enumerate(WS):
            w_.set(t, EG.location + Vector((-.02 + .02 * i, 0, .19)), .42 + .08 * i, .8)
        cam((lerp(.45, -.15, ease(u)), lerp(-1.75, -1.35, u), 1.32), (0, .3, lerp(1.10, 1.18, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_notme(S, T):
    """That is not me! He lifts both hands; behind his back a crack in the stone lets out a long golden breath, exactly at the wrong moment."""
    h = U.hall((4.8, 4.4, 2.9), (0, 1.), seed=43, k=1.15, doors=((2.1, 1.2, .8),))
    z = U.ziad(mask=True)
    WS = [Wisp(i, .035) for i in range(6)]
    HZ = U.Haze(6, ((-.9, .5), (1.2, 2.), (.4, 1.1)), 5, a=.30, r=(.25, .5))
    U.key(.62, (0, .3, 1.2))

    def anim(t, lt, u):
        g = ease(seg(u, .35, .55))
        z.location, z.rotation_euler = (.06, .35, h(0, .35)), (0, 0, lerp(.1, -.25, g))
        s = .02 * math.sin(9 * lt)
        zi(T, t, z, (.36, -.30, 1.34 + s, -.7, .1), (-.36, -.30, 1.34 - s, -.7, .1), 1, yaw=lerp(-.1, .75, g), pitch=.04, brows=1., blink=lt - .9)
        HZ.set(t, .2 + g)
        for i, w_ in enumerate(WS):
            w_.set(t, (-.75 + .22 * i, 1.4, .15), .5 + (.6 + .1 * i) * g, .25 + 1.1 * g)
        cam((lerp(-.4, .3, ease(u)), lerp(-1.60, -1.30, u), 1.38), (0, .3, 1.28), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_gas(S, T):
    """A gas, carried by hot water. Under the green water: strings of bubbles climb from a glowing cleft; each bubble carries a small golden smell like a passenger; at the surface they burst and the passenger gets off."""
    K.world((.012, .050, .026), 1.2)
    wt = K.prim("cylinder", "wtr", K.pbr("u_wt2", (.10, .42, .22), .04, coat=1., alpha=.35, bump=.1, bscale=3), None, loc=(0, 1., 1.35), scale=(5, 4, 1), radius=1, depth=.012, vertices=80)
    X.thin(wt)
    rk = U.HONEY(0)
    q = random.Random(3)
    for i in range(22):
        s = (-1) ** i
        x = s * q.uniform(.45, 3.0)
        K.prim("uv_sphere", "rk", rk, None, loc=(x, q.uniform(.4, 3), q.uniform(-.4, .1)), scale=(q.uniform(.35, .7), q.uniform(.3, .6), q.uniform(.25, .55)), rot=(0, 0, q.uniform(0, 3)), segments=34, ring_count=20)
    bk = K.prim("uv_sphere", "rk", mat("u_grk", (.050, .17, .075), .8, bump=1.3, bscale=4, col2=(.12, .16, .045), cscale=1.4), None, loc=(0, 4.6, .6), scale=(6, 1.4, 3), segments=70, ring_count=40)
    L_ = K.light("POINT", (0, .9, -.15), 40, (1, .55, .16), .2)
    K.light("AREA", (-1.6, -1.6, 2.6), 120, (1, .80, .45), .8, (0, .9, .8)).visible_glossy = False
    K.light("AREA", (2, 0, 2.4), 70, (.4, 1, .6), .9, (0, 1.4, .3)).visible_glossy = False
    bm, sm = K.pbr("u_bbl", (.75, .95, .70), .02, coat=1., alpha=.20), K.pbr("u_yol", (.78, .47, .05), .4, coat=.5, emit=(1, .60, .08), es=.25)
    B = []
    for i in range(24):
        e = K.empty("bbl", (0, 0, 0))
        X.thin(K.prim("uv_sphere", "bb", bm, e, radius=.10, segments=36, ring_count=22))
        K.prim("uv_sphere", "bb", sm, e, scale=(.050, .050, .046), segments=26, ring_count=16)
        for s in (-1, 1):
            K.prim("uv_sphere", "bb", U.INK(), e, loc=(s * .016, -.046, .010), radius=.007, segments=12, ring_count=8)
        B.append((e, q.uniform(-.22, .22), q.uniform(.6, 1.2), q.uniform(.55, 1.15)))
    PP = [K.prim("uv_sphere", "pop", X.PUFF(.3, (.72, .66, .20)), None, segments=24, ring_count=14) for _ in range(24)]
    X.thin(*PP)

    def anim(t, lt, u):
        L_.data.energy = 40 * (1 + .15 * math.sin(5 * lt))
        for i, ((e, x, y, s), p) in enumerate(zip(B, PP)):
            f = (lt * .26 / s ** .4 + i / 24 + .37 * (i % 3)) % 1
            k = min(1, f / .72)
            z = lerp(-.2, 1.30, k)
            xx = x + .12 * math.sin(6 * f + i) + .5 * x * k * 2
            e.location = (xx, y, z)
            e.rotation_euler = (0, .3 * math.sin(4 * f + i), .3 * math.sin(3 * f + 2 * i))
            r = s * lerp(.55, 1.15, k) * (f < .72)
            e.scale = (max(r, .0001) * (1 + .06 * math.sin(20 * f)), max(r, .0001), max(r, .0001) * (1 - .06 * math.sin(20 * f)))
            g = seg(f, .72, 1.)
            p.location = (xx, y, 1.42 + .8 * g)
            p.scale = (max(.0001, .20 * s * g ** .5 * (1 - g ** 3) if g > 0 else .0001),) * 3
        cam((lerp(-.8, .6, ease(u)), lerp(-1.5, -1.2, u), lerp(.45, 1.55, ease(u))), (0, .9, lerp(.55, 1.12, u)), 21, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_perfume(S, T):
    """A natural perfume! I shall put it on the price. He has filled the smell into a crystal bottle with a rubber ball and puffs it into the air; the price tag round his neck climbs."""
    h = U.hall((5., 5.2, 3.), (0, 1.), seed=44, k=1.15, doors=((1.9, 1.3, .9),))
    b = U.burghi(lamp=True)
    BT = K.empty("bot", (0, 0, 0))
    V.lathe("bt", [(0, 0), (.075, .0), (.095, .03), (.095, .10), (.060, .14), (.025, .155), (.025, .185), (0, .185)], K.pbr("u_bot", (.42, .52, .08), .04, coat=1., emit=(.6, .7, .06), es=.10), BT, n=8)
    K.prim("uv_sphere", "bt", U.BRASS(), BT, loc=(0, 0, .20), radius=.026, segments=26, ring_count=16)
    K.tube("bt", [(0, 0, .20), (.06, 0, .215), (.11, 0, .19)], .007, U.BRASS(), BT)
    BL = K.prim("uv_sphere", "bt", K.pbr("u_bal2", (.46, .16, .05), .5, coat=.4), BT, loc=(.145, 0, .175), radius=.042, segments=30, ring_count=18)
    TG = U.Tag(None, (.0, 0, 0), 1.05)
    P_ = [K.prim("uv_sphere", "pf", X.PUFF(.35, (.72, .72, .24)), None, segments=24, ring_count=14) for _ in range(14)]
    X.thin(*P_)
    U.key(.66, (0, .3, 1.1))

    def anim(t, lt, u):
        bu(T, t, lt, b, .06, .40, .10, z=h(0, .4), look=(-.35, .35), wide=.75, brow=.9, tilt=.07 * math.sin(2.4 * lt), arms=(2.2, 1.35), blink=lt - 1.3)
        bpy.context.view_layer.update()
        c = claw(-1)
        BT.location = c + Vector((.02, -.05, -.02))
        BT.rotation_euler = (0, .10 * math.sin(3 * lt), 0)
        sq = max(0, math.sin(7 * lt))
        BL.scale = (1 - .3 * sq, 1 + .15 * sq, 1 + .15 * sq)
        for i, p in enumerate(P_):
            f = (lt * 1.1 + i / 14) % 1
            p.location = BT.location + Vector((-.05 - .55 * f, -.05 * math.sin(3 * i), .20 + .16 * math.sin(i * 2.3) * f + .14 * f))
            p.scale = (.012 + .075 * f * (1 - f ** 4),) * 3
        TG.E.location = claw(1) + Vector((.03, -.05, .0))
        TG.E.rotation_euler = (0, .12 * math.sin(4 * lt), -.1)
        TG.set(int(lerp(1, 4.99, seg(u, .35, .9))))
        cam((lerp(-.45, .30, ease(u)), lerp(-1.50, -1.25, u), lerp(1.05, 1.18, u)), (0, .3, lerp(1.02, 1.06, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_mask(S, T):
    """Do not take off your mask! Ziad presses his own firmly to his face; very close; his breath hums in the filter."""
    h = U.hall((4.6, 4.2, 2.8), (0, 1.), seed=45, k=1.2, doors=((-1.7, 1.5, .8),))
    z = U.ziad(mask=True)
    U.key(.66, (0, .3, 1.5))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (0, .45, h(0, .45)), (.04, 0, .05)
        zi(T, t, z, (.10, -.30, 1.40, .5, 1.1), (-.30, -.34, 1.22, -.5, .4), 1, yaw=lerp(-.2, .12, ease(u)), pitch=.02 + .03 * math.sin(4 * lt), brows=1., lids=-.2, blink=lt - .8)
        cam((lerp(.35, -.10, ease(u)), lerp(-1.05, -.78, u), lerp(1.44, 1.52, u)), (0, .3, 1.48), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def flame(par, s=1.):
    """A candle flame: three nested drops. Returns set(k, t)."""
    e = K.empty("flm", (0, 0, 0), par)
    P = [(0, 0), (.032, .025), (.040, .06), (.026, .12), (.010, .17), (0, .20)]
    for c, es, q in (((1, .42, .05), 3.2, 1.), ((1, .72, .20), 5, .62), ((1, .92, .60), 7, .34)):
        o = V.lathe("fl", [(r * q, .008 + z * lerp(1, q, .6)) for r, z in P], K.pbr("u_flm%.1f" % es, c, .6, emit=c, es=es, alpha=.55 if q == 1. else 1.), e, n=26)
        o.visible_shadow = False

    def f(k, t):
        e.scale = (s * k * (1 + .06 * math.sin(17 * t)), s * k, s * k * (1 + .12 * math.sin(11 * t) + .06 * math.sin(23 * t)))
        e.rotation_euler = (.05 * math.sin(7 * t), .10 * math.sin(5 * t), 0)
    return e, f


def s_flames(S, T):
    """Here is only half the oxygen that we know. Two candles on one stone: over the left one an open window of gold field air, the flame stands tall; the right one stands in the cave, and its flame ducks down to half, thin and weak."""
    h = U.hall((4.4, 3.8, 2.8), (0, 1.2), seed=46, k=.75, doors=(), stones=4)
    st = K.prim("uv_sphere", "stn", U.HONEY(1), None, loc=(0, .55, .32), scale=(1.15, .55, .42), segments=70, ring_count=40)
    wx = K.pbr("u_wax", (.74, .62, .38), .5, sss=.35, coat=.3)
    FL = []
    for x in (-.46, .46):
        e = K.empty("cnd", (x, .30, .66))
        V.lathe("cn", [(0, 0), (.16, .0), (.17, .02), (.10, .035), (.080, .05), (.080, .42), (.066, .435), (0, .425)], wx, e, n=50)
        for j in range(5):
            a = 1.3 * j + x
            K.prim("uv_sphere", "cn", wx, e, loc=(.080 * math.cos(a), .080 * math.sin(a), .33 - .05 * (j % 3)), scale=(.016, .016, .07), segments=16, ring_count=12)
        K.prim("cylinder", "cn", U.INK(), e, loc=(0, 0, .45), radius=.006, depth=.05, vertices=10)
        f_e, f = flame(e, 1.7)
        f_e.location = (0, 0, .455)
        FL.append((f, K.light("POINT", (x, .10, 1.45), 10, (1, .62, .25), .06)))
    WN = K.empty("win", (-.78, 2.1, 1.35))
    K.prim("cylinder", "wn", K.pbr("u_wsk", (.60, .40, .12), 1., emit=(1, .62, .20), es=.40), WN, rot=(PI / 2, 0, 0), radius=.62, depth=.02, vertices=70)
    K.prim("torus", "wn", U.WALN(), WN, rot=(PI / 2, 0, 0), major_radius=.64, minor_radius=.05, major_segments=70)
    for a in (0, PI / 2):
        K.prim("cube", "wn", U.WALN(), WN, loc=(0, -.03, 0), rot=(0, a, 0), scale=(.62, .02, .022), size=2)
    for i in range(26):
        x = -.5 + i * .04
        K.tube("wn", [(x, -.05, -.60 + .1 * abs(x)), (x + .02 * math.sin(i), -.06, -.36 + .06 * math.sin(3 * i))], .008, K.pbr("u_st0", (.66, .43, .11), .8), WN)
    K.light("AREA", (-1.4, -1.6, 2.0), 40, (1, .80, .48), .6, (0, .4, .9)).visible_glossy = False

    def anim(t, lt, u):
        k = lerp(1, .46, ease(seg(u, .18, .52)))
        for i, (f, l) in enumerate(FL):
            f(k if i else 1.05, t + i)
            l.data.energy = 11 * (k ** 1.5 if i else 1)
        cam((lerp(-.75, .45, ease(u)), lerp(-1.45, -1.15, u), lerp(1.5, 1.28, u)), (lerp(-.18, .12, ease(u)), .4, lerp(1.15, 1.12, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_half(S, T):
    """Half the air... for half the price! Big brass scissors cut the price tag in two; the lower half sails to the ground."""
    h = U.hall((5., 5.2, 3.), (0, 1.), seed=47, k=1.15, doors=((-1.9, 1.3, .9),))
    b = U.burghi(lamp=True)
    TG = U.Tag(None, (0, 0, 0), 1.5)
    TG.set(4)
    T2 = K.prim("cube", "tg2", K.pbr("u_pap", (.74, .64, .40), .85, bump=.2, bscale=20, sss=.15), None, scale=(.145, .006, .10), size=2, bevel=.004)
    SC = []
    for q in (-1, 1):
        e = K.empty("sci", (0, 0, 0))
        K.prim("cube", "sc", U.STEEL(), e, loc=(-.11, 0, 0), scale=(.11, .005, .016), size=2, bevel=.003)
        K.tube("sc", [(0, 0, 0), (.06, 0, -.01 * q), (.13, 0, .03 * q)], .010, U.BRASS(), e)
        K.prim("torus", "sc", U.BRASS(), e, loc=(.17, 0, .05 * q), rot=(PI / 2, 0, 0), major_radius=.042, minor_radius=.010, major_segments=34)
        SC.append((e, q))
    U.key(.66, (0, .3, 1.1))

    def anim(t, lt, u):
        c = seg(u, .30, .46)
        bu(T, t, lt, b, .12, .42, -.05, z=h(0, .4), look=(-.25, lerp(-.1, .2, seg(u, .5, .6))), wide=.8, brow=1, tilt=.06 * math.sin(3 * lt), arms=(1.9, 1.75), blink=lt - 1.7)
        P = Vector((-.10, -.02, h(0, 0) + 1.02))
        TG.E.location = P + Vector((0, 0, .15))
        TG.E.rotation_euler = (0, .03 * math.sin(4 * lt), 0)
        o = .45 * abs(math.sin(PI * min(1, u / .30) * 1.5)) * (1 - c) + .02
        for e, q in SC:
            e.location = P + Vector((lerp(.32, .22, c), -.05, -.10))
            e.rotation_euler = (0, q * o, 0)
        f = seg(u, .44, .95)
        T2.location = P + Vector((-.22 * math.sin(7 * f) * f, -.02 - .15 * f, -.205 - .75 * f))
        T2.rotation_euler = (1.2 * f, .7 * math.sin(7 * f), .5 * f)
        T2.hide_render = u < .44
        cam((lerp(.40, -.15, ease(u)), lerp(-1.45, -1.20, u), lerp(1.12, 1.02, u)), (lerp(-.02, .03, u), .2, 1.02), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def puffman(k=.45, s=1., col=(.74, .72, .46)):
    """A small cloud of breath with a sleepy face."""
    e = K.empty("pfm", (0, 0, 0))
    m = X.PUFF(k, col)
    for x, z, r in ((0, 0, .15), (-.13, -.03, .10), (.13, -.03, .10), (-.06, .08, .10), (.07, .075, .095)):
        X.thin(K.prim("uv_sphere", "pm", m, e, loc=(x, 0, z), radius=r, segments=26, ring_count=16))
    for q in (-1, 1):
        K.tube("pm", [(q * .05 - .022, -.155, .02), (q * .05, -.16, .008), (q * .05 + .022, -.155, .02)], .005, U.INK(), e)
    K.prim("uv_sphere", "pm", U.INK(), e, loc=(0, -.155, -.035), scale=(.012, .006, .009), segments=12, ring_count=8)
    e.scale = (s,) * 3
    return e


def s_puff(S, T):
    """And the gas that we breathe out of our chests: out on the field in the cool evening Ziad breathes out; one little cloud with a sleepy face sails off."""
    h = U.field("harvest", 1., 45)
    z0 = h(0, .4)
    z = U.ziad()
    PM = puffman(.55)
    U.key(.7, (0, .3, 1.4))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.28, .45, z0), (0, 0, .75)
        g = ease(seg(u, .12, .80))
        zi(T, t, z, None, None, 1, yaw=.45, pitch=-.08, brows=.4, lids=.35, blink=9)
        a = Vector((-.05, .22, z0 + 1.42))
        PM.location = a + Vector((.62 * g, -.22 * g, .22 * g + .03 * math.sin(4 * lt)))
        PM.scale = (max(.001, lerp(.05, .95, seg(u, .08, .5))),) * 3
        PM.rotation_euler = (0, .1 * math.sin(3 * lt), .1)
        cam((lerp(-.25, .20, ease(u)), lerp(-1.35, -1.15, u), 1.45 + z0), (lerp(.02, .12, u), .3, 1.42 + z0), 23, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_hundred(S, T):
    """Here there is a hundred times more of it. In the hall they are stacked to the roof, a hundred sleepy clouds, shoulder to shoulder; Burghi is stuck in the middle of them."""
    h = U.hall((4.4, 4.2, 3.1), (0, 1.2), seed=48, k=1.1, doors=((0, 1.6, 1.),))
    b = U.burghi(lamp=True)
    q = random.Random(8)
    PM = []
    src = [puffman(.62, col=c) for c in ((.74, .72, .46), (.66, .70, .36), (.78, .66, .38))]
    for s_ in src:
        s_.location = (0, -40, 0)
    for r in range(5):
        for lay in range(5):
            for i in range(4 + 0 * r):
                x, y, z_ = (-1.35 + .9 * i + .45 * ((r + lay) % 2)) * (1 + .10 * r), .35 + .55 * r, .22 + .42 * lay
                if r == 0 and abs(x - .05) < .55:
                    x += .75 if x > .05 else -.75
                e = K.empty("pfm", (x, y, z_ + q.uniform(-.05, .05)))
                e.scale = (q.uniform(1.15, 1.45),) * 3
                for o in src[q.randrange(3)].children:
                    c = o.copy()
                    c.parent = e
                    bpy.context.scene.collection.objects.link(c)
                PM.append((e, x, z_, q.uniform(0, 6)))
    U.key(.6, (0, .3, 1.1))

    def anim(t, lt, u):
        for e, x, z_, p in PM:
            s = 1 - ease(seg(u, .0, .22)) * 1.
            e.location.x = x * (1 + 1.2 * s)
            e.location.z = z_ + .035 * math.sin(2.2 * t + p)
            e.rotation_euler = (0, .10 * math.sin(1.7 * t + p), 0)
        bu(T, t, lt, b, .03, .30, .0, z=h(0, .3), look=(.6 * math.sin(3.5 * lt), .3), wide=1.1, brow=1, tilt=.08 * math.sin(5 * lt), arms=(2.5, 2.5), blink=lt - 1.)
        cam((lerp(-.7, .4, ease(u)), lerp(-1.3, -2.6, ease(u)), lerp(1.25, 1.45, u)), (0, .5, lerp(1.15, 1.10, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_howlong(S, T):
    """And how long can we stay? Burghi sits down on a stone, a folded map of the house on his knees, looks at his empty wrist."""
    h = U.hall((5., 5., 3.), (0, 1.), seed=49, k=1.2, doors=((1.8, 1.2, .9),))
    z, b = U.ziad(mask=True), U.burghi(lamp=True)
    U.key(.62, (0, .3, 1.1))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.60, .75, h(-.6, .75)), (0, 0, .45)
        zi(T, t, z, None, (-.20, -.25, 1.0, -.2, .8), 1, yaw=.4, pitch=.05, brows=.5, blink=lt - .6)
        g = ease(seg(u, .3, .5))
        bu(T, t, lt, b, .36, .35, -.30, z=h(.4, .35), look=(lerp(-.6, -.2, g), lerp(.3, -.5, g)), wide=.7, brow=.8, tilt=-.07, arms=(lerp(1.25, 1.9, g), 1.2), blink=lt - 1.4)
        cam((lerp(.55, .0, ease(u)), lerp(-1.55, -1.75, u), 1.15), (-.05, .4, 1.05), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hours(S, T):
    """A few hours. The shadow of an enormous hourglass wanders over the wall of the hall; before it, tiny, the two of them."""
    h = U.hall((5.4, 4.6, 3.4), (0, 1.4), seed=50, k=.20, doors=(), stones=6, amp=.10)
    HG = U.Glass((-.05, -.35, .60), 1.)
    HG.set(.35)
    LS = K.light("SPOT", (0, -2.4, .62), 900, (1, .72, .34), .02, (0, 3, 1.4), None, 70, .4)
    z, b = U.ziad(mask=True), U.burghi(lamp=True)

    def anim(t, lt, u):
        HG.set(lerp(.30, .60, u))
        a = lerp(-.35, .35, u)
        LS.location = (1.6 * math.sin(a), -2.1, .42)
        LS.rotation_euler = (Vector((0, -.35, .95)) - LS.location).to_track_quat("-Z", "Y").to_euler()
        z.location, z.rotation_euler = (-1.35, 2.3, h(-1.35, 2.3)), (0, 0, .5)
        zi(T, t, z, None, None, 1, yaw=.1, pitch=-.25, brows=.6, blink=9)
        bu(T, t, lt, b, 1.35, 2.2, -.5, z=h(1.35, 2.2), look=(-.2, .8), wide=.9, brow=.8, arms=(1.3, 1.3), blink=9)
        HG.E.location = (0, -.35, .60)
        cam((lerp(-1.5, -.8, ease(u)), lerp(-1.9, -1.6, u), lerp(.95, 1.15, u)), (lerp(-.1, .15, u), 1.8, lerp(1.25, 1.30, u)), 19, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_tomato(S, T):
    """Then the body grows tired and the skin turns red: a little round explorer of clay stands on Ziad's palm-sized stone; he yawns, sags, and his face ripens like a tomato."""
    h = U.hall((4.4, 3.8, 2.8), (0, 1.2), seed=51, k=1.05, doors=((1.6, 1.1, .8),))
    K.prim("uv_sphere", "stn", U.HONEY(1), None, loc=(0, .35, .05), scale=(1.0, .55, .30), segments=60, ring_count=34)
    M_ = A.Man((0, .25, .33), .0, (.55, .34, .08), hat="cap", beard=None, skin=(.601, .36, .22), pants=(.10, .12, .08))
    sk = bpy.data.materials["ms0.60"]
    ps = next(x for x in sk.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    for l in list(ps.inputs["Base Color"].links):
        sk.node_tree.links.remove(l)
    SW = [K.prim("uv_sphere", "swt", K.pbr("u_wtd", (.30, .52, .36), .04, coat=1.), None, scale=(.014, .014, .024), segments=16, ring_count=12) for _ in range(5)]
    U.key(.62, (0, .2, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .70))
        c = U.mix(np.array((.60, .36, .22)), np.array((.62, .075, .030)), k)
        ps.inputs["Base Color"].default_value = (*[float(v) for v in c], 1)
        M_.E.scale = (1 + .08 * k, 1 + .08 * k, 1 - .14 * k + .012 * math.sin(4 * lt))
        M_.E.rotation_euler = (.10 * k, .07 * math.sin(2 * lt) * k, .1 * math.sin(lt))
        M_.look(.4 * math.sin(2 * lt), -.4 * k, blink=lerp(1, .30, k), mouth=k * (.5 + .5 * math.sin(3 * lt)))
        for s in (-1, 1):
            M_.arm(s, (s * lerp(.36, .22, k), -.12, lerp(1.0, .62, k)))
        for i, o in enumerate(SW):
            f = (lt * .8 + i / 5) % 1
            s = (-1) ** i
            o.location = (s * (.16 + .20 * f), .10, 2.02 + .20 * f - .75 * f * f)
            o.hide_render = k < .35
        cam((lerp(-.45, .35, ease(u)), lerp(-1.55, -1.05, ease(u)), lerp(1.45, 1.62, u)), (0, .2, lerp(1.45, 1.72, ease(u))), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_guests(S, T):
    """Excellent! Guests who do not stay long. A little man with a suitcase comes in through the opening, sniffs, turns on his heel, goes out; the next one the same; Burghi rings his desk bell each time, delighted."""
    h = U.hall((5., 4.6, 3.), (0, 1.2), seed=52, k=1.15, doors=((-1.75, .95, 1.15),))
    b = U.burghi(lamp=True)
    MM = []
    for i in range(3):
        m = A.Man((0, 0, 0), 0, ((.55, .30, .05), (.06, .22, .12), (.42, .16, .04))[i], hat="cap", beard=((.16, .08, .03), None, None)[i], skin=((.60, .36, .22), (.42, .24, .14), (.26, .14, .08))[i], pants=(.10, .12, .08))
        m.E.scale = (.78,) * 3
        c = K.prim("cube", "cas", mat("u_bag", (.42, .17, .05), .6, bump=.4, bscale=30), None, scale=(.06, .16, .12), size=2, bevel=.02)
        MM.append((m, c))
    DB = K.empty("dbl", (.62, -.10, .92))
    K.prim("cylinder", "db", U.WALN(), None, loc=(.62, -.10, .44), radius=.17, depth=.92, vertices=50, bevel=.02)
    V.lathe("db", [(0, .10), (.05, .092), (.085, .05), (.095, .01), (.10, .0), (0, 0)], U.BRASS(), DB, n=50)
    BB = K.prim("uv_sphere", "db", U.BRASS(), DB, loc=(0, 0, .112), radius=.016, segments=18, ring_count=12)
    U.key(.55, (0, .5, 1.0))

    def anim(t, lt, u):
        for i, (m, c) in enumerate(MM):
            f = u * 3.0 - .85 * i + .35
            g = min(max(f, 0), 1)
            k = 1 - abs(2 * g - 1)
            x, y = lerp(-1.9, -.55, ease(k)), lerp(3.8, 1.0, ease(k))
            m.E.location = (x, y, h(x, y))
            back = ease(seg(g, .46, .54))
            m.E.rotation_euler.z = lerp(.35, PI + .35, back)
            m.walk(18 * t + i, .3 if .43 < g < .57 else 1)
            m.arm(1, (.30, -.05, .62))
            m.arm(-1, (-.05, -.24, 1.42) if .38 < g < .6 else (-.30, -.10, .7))
            m.look(0, .1, mouth=1. if .4 < g < .55 else 0)
            a = m.E.rotation_euler.z
            c.location = m.E.location + Matrix.Rotation(a, 3, "Z") @ Vector((.25, -.05, .36))
            c.rotation_euler.z = a
            for o in m.E.children_recursive + [c]:
                o.hide_render = not 0 < f < 1
        hit = max(0, math.sin(8 * lt))
        BB.location.z = .112 - .012 * hit
        bu(T, t, lt, b, .78, .42, -.45, z=h(.8, .4), look=(-.65, .0), wide=.8, brow=1, tilt=.06 * math.sin(4 * lt), arms=(1.25 + .12 * hit, 1.9), blink=lt - 1.3)
        cam((lerp(.55, -.15, ease(u)), lerp(-1.9, -1.65, u), 1.32), (lerp(.0, .05, u), .8, .98), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_turn(S, T):
    """The hourglass turns over. Very near: grains like golden peas begin to fall through the neck and build a hill."""
    h = U.hall((4.4, 3.8, 2.8), (0, 1.2), seed=53, k=.8, doors=((-1.6, 1.2, .8), (1.6, 1.0, .7)), stones=4)
    K.prim("uv_sphere", "stn", U.HONEY(1), None, loc=(0, .15, .20), scale=(.75, .50, .30), segments=60, ring_count=34)
    HP = K.empty("hgp", (0, .10, .78))
    HG = U.Glass((0, 0, -.28), 1., HP)
    K.light("AREA", (-.7, -1.0, 1.5), 22, (1, .78, .42), .3, (0, .1, .78)).visible_glossy = False
    K.light("AREA", (.8, .8, 1.2), 26, (.55, 1, .5), .3, (0, .1, .78)).visible_glossy = False
    G_ = W.Dots(46, (.86, .54, .12), .15, "u_grn")
    r_ = np.random.default_rng(6).random((46, 4))

    def anim(t, lt, u):
        a = ease(seg(u, .02, .34))
        HP.rotation_euler = (0, PI * (1 - a), 0)
        k = seg(u, .36, 1.)
        HG.set(0 if a < 1 else .001 + .12 * k)
        f = (lt * 2.2 + r_[:, 0]) % 1
        on = (a >= 1) & (k > .02)
        G_.set(np.column_stack([.006 * (r_[:, 1] - .5) * 2, .10 + .006 * (r_[:, 2] - .5) * 2, .78 - .205 * f * f]), (.0022 + .0020 * r_[:, 3]) * on + 1e-6)
        cam((lerp(-.35, .20, ease(u)), lerp(-1.05, -.42, ease(u)), lerp(.98, .80, u)), (0, .1, lerp(.80, .74, u)), 26, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_begin(S, T):
    """Our clock has started. Do not waste a breath. He hangs the glass on Burghi's belt; both walk off into a passage hung with something like threads."""
    h = U.hall((4.8, 5.2, 3.), (0, 1.2), seed=54, k=1.05, doors=((.55, 1.15, 1.25),))
    z, b = U.ziad(mask=True), U.burghi(lamp=True)
    HG = U.Glass((0, 0, 0), .62)
    WB = U.web((.50, 4.0, 1.5), 1.1, 13, 8, seed=5)
    U.key(.55, (0, .8, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .55, 1.))
        z.location, z.rotation_euler = (lerp(-.50, -.05, k), lerp(.40, 1.9, k), h(-.3, 1.) + .0), (0, 0, lerp(.55, 2.7, ease(seg(u, .48, .62))))
        zi(T, t, z, (.05, -.40, 1.05, -.1, .9), None, 1, yaw=.25 * (1 - k), pitch=.12 * (1 - k), brows=.7, blink=lt - .8)
        x, y = lerp(.42, .75, k), lerp(.42, 1.5, k)
        bu(T, t, lt, b, x, y, lerp(-.40, -2.6, ease(seg(u, .52, .68))), z=h(x, y), look=(-.4, lerp(-.5, .2, seg(u, .3, .4))), wide=.8, brow=.7, tilt=-.05, arms=(1.25, 1.35), blink=lt - 1.6)
        bpy.context.view_layer.update()
        HG.E.location = claw(-1) + Vector((-.02, -.03, -.34))
        HG.set(.13 + .02 * u)
        cam((lerp(-.35, .30, ease(u)), lerp(-1.40, -1.75, u), lerp(1.15, 1.30, u)), (lerp(.0, .20, u), .7, lerp(1.08, 1.12, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim
