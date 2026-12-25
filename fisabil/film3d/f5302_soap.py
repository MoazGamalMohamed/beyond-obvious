"""FILM 53, scene 2: soap with a taste of kebab.

Lines: 0 Z we are in Kentucky, in the year 1876! | 1 B and who is this lady? what is she cooking? | 2 Z she is not cooking, she is making soap! | 3 B and suddenly... something fell in front of her! | 4 Z pieces of meat! they came down round her for whole minutes! | 5 B minutes?! and how big were they? | 6 Z most were small... and some as big as a palm! | 7 B and did they fall into the soap? soap with a taste of kebab! | 8 Z they covered a yard ninety metres long!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import Blaze, Camel, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, phone, rig, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import skymeat as M3
    from skymeat import BONEW, FAT, Puff, cloud, plate, rtable, yard, FEA, GRASS, MEAT, VANY, Cat, Flyer, Jelly, Kettle, Scope, Shower, Star, Van, Waiter, burghi, cap, crouch, doctor, farmer, farmhouse, fence, fork, glass, grandson, joker, ladle, meadow, mjar, postman, prof, steak, taster, toque, trapper, tree, ziad
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Scientific American"), (4, 4, "Wikipedia"), (6, 6, "Mental Floss"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_wheel)), dict(t0=w(1) - .3, f=live(s_sip)), dict(t0=w(2) - .3, f=live(s_bar)), dict(t0=w(3) - .3, f=live(s_first)),
            dict(t0=w(4) - .3, f=live(s_rainy)), dict(t0=w(5) - .3, f=live(s_watch)), dict(t0=w(6) - .3, f=live(s_palm)), dict(t0=w(7) - .3, f=live(s_tub)),
            dict(t0=w(8) - .3, f=live(s_tape))]


def s_wheel(S, T):
    """A gate in the meadow with four wooden number boards: 2026; the van honks, the boards spin like slot machine wheels: 1876; it drives through; behind the gate the light is honey, in front of it green."""
    P.air("yard53", 1.7)
    h = yard(21, (3.9, 15.5), -.35, ((-6.4, 14, 1.4, 1), (7.6, 16, 1.5, 2)), ((-9, -2.6, 9.6), (2.6, 9, 9.6)))
    for q in (-1, 1):
        hb(O.WOOD(1), None, (q * 2.05, 7.2, 1.55), (.12, .14, 1.60), bevel=.03)
        ball(BRAS(), None, (q * 2.05, 7.2, 3.22), .13)
    hb(O.WOOD(2), None, (0, 7.2, 3.02), (2.2, .10, .07), bevel=.02)
    hb(O.WOOD(2), None, (0, 7.2, 2.12), (2.2, .10, .05), bevel=.02)
    BD = []
    for i, (a, c) in enumerate((("2", "1"), ("0", "8"), ("2", "7"), ("6", "6"))):
        E = K.empty("brd", (-1.42 + .95 * i, 7.2, 2.57))
        hb(IVOR(), E, (0, 0, 0), (.42, .035, .37), bevel=.02)
        for tx, rz in ((c, 0), (a, PI)):
            F = K.empty("brf", (0, 0, 0), E)
            F.rotation_euler.x = rz
            V.digits(tx, INK(), .95, .012, .004, F, (0, -.045, -.30))
        BD.append(E)
    VN = Van(1.0)
    z, b = None, burghi()
    PF = [Puff(12, (.46, .42, .18), .45, i) for i in range(2)]
    keylight(1.3, (0, 1.6, 1.9))

    def anim(t, lt, u):
        for i, E in enumerate(BD):
            q = ease(seg(u, .08 + .05 * i, .40 + .08 * i))
            E.rotation_euler.x = PI + (5 + 2 * i) * PI * q if i < 3 else 6 * PI * q
        d = seg(u, .0, .26)
        g = seg(u, .66, 1.0) ** 1.5
        y = lerp(3.2, 5.6, ease(d)) + 5.5 * g
        VN.put((lerp(-2.4, 0, ease(d)) + .05, y, .02), PI / 2 - .55 * (1 - ease(d)), t, y * 1.2, -.06 * math.sin(PI * seg(u, .24, .34)), 1.1)
        bu(T, t, lt, b, lerp(-2.4, .05, ease(d)), y - 1.30, .0, z=.24 + .02 * math.sin(20 * t), look=(.2 * math.sin(2 * t), .7), wide=1.3, brow=1.0, tilt=.05 * math.sin(3 * t), arms=(1.8, 1.8 + .6 * math.sin(9 * t) * (u > .6)), blink=lt - 2.0)
        for i, p in enumerate(PF):
            p.put((1.4 * t + i / 2) % 1 if (d < 1 or g > 0) else 0, (lerp(-2.4, 0, ease(d)), y - 1.2, .1), .6, .6)
        dolly(ease(u), (.75, -.6, 1.25), (-.30, .1, 1.75), (0, 7, 1.65), (0, 7, 1.85), lerp(21, 23, u), (.05, -.03))
        return {}
    return anim


def s_sip(S, T):
    """A black kettle on a fire, Mrs. Crouch stirs with a paddle as long as she is; Burghi, very polite, dips his ladle, sips: a pause; he hiccups: a soap bubble; another; a third one with the cat's face behind it."""
    P.air("noon53", 1.6)
    yard(22, (4.0, 13), -.25, ((-5.6, 13.5, 1.3, 2),), ((-9, .5, 11.0),))
    KT = Kettle((.35, 5.6, 0), .88)
    f = crouch(1.0)
    b = burghi()
    CT = Cat()
    L_ = ladle(None, .60)
    BB = [ball(K.pbr("g_bub", (.86, .88, .62), .03, coat=1., alpha=.22), None, (0, 0, -30), .1) for _ in range(6)]
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        st = 2.6 * t
        KT.put(t, 1, st)
        p = KT.top(st)
        f.R.location = (1.45, 5.95, .0)
        R0 = Vector(f.R.location)
        h1, h2 = p - R0 + Vector((.03, -.02, -.50)), p - R0 + Vector((.03, -.02, -.72))
        f.pose(t, look=(-.9, -.3) if u < .4 else (-1, .2), wide=.8 + .3 * (u > .5), brow=.3 + .5 * (u > .5), yaw=-.35, blink=lt - 2.3, b=tuple(h1), a=tuple(h2))
        dp, sp, hc = ease(seg(u, .04, .16)), ease(seg(u, .20, .34)), [seg(u, .50 + .13 * i, .56 + .13 * i) for i in range(4)]
        j = sum(math.sin(PI * q) for q in hc)
        bu(T, t, lt, b, -1.05, 5.05, .35, z=.02 + .07 * j, look=(.7, -.2) if u < .22 else (.1, .1) if u < .48 else (0, .5), wide=1.2 + .5 * (u > .46), brow=.9 + .3 * j, tilt=.05 * math.sin(3 * t), nod=-.12 * sp * (u < .46), arms=(1.5, 2.0 + .5 * sp), blink=lt - 1.2)
        a, m = Vector((-.12, 5.12, 1.02)), b.matrix_basis @ Vector((.12, -.40, 1.18))
        q = Vector((-.42, 4.75, 1.10)).lerp(a, math.sin(PI * seg(u, .02, .20))).lerp(m, sp * (u < .46) + (1 - ease(seg(u, .46, .52))) * (u >= .46))
        L_.location, L_.rotation_euler = q, (.2, lerp(1.0, -1.0, sp), .3)
        for i, o in enumerate(BB):
            e = seg(u, .50 + .13 * (i % 4) + .03 * (i // 4), .50 + .13 * (i % 4) + .46)
            o.location = b.matrix_basis @ Vector((0, -.42, 1.24)) + Vector((-.45 * e + .10 * math.sin(6 * e + i), -.3 * e, 1.2 * e)) if 0 < e < 1 else (0, 0, -30)
            o.scale = ((.05 + .11 * min(1, 4 * e)) * (1 + .1 * math.sin(9 * t + i)),) * 3
        CT.put(t, (-2.05, 5.2, 0), .5, 1.0, (.7, .5) if u < .5 else (.3, .9), 1.0 + .3 * (u > .5), lt - 2.0, .2, -.15 * (u > .5), 0, 0, .1)
        dolly(ease(u), (-.75, .75, 1.65), (.35, .95, 1.45), (-.05, 6, 1.0), (-.20, 6, 1.12), lerp(23, 25, u), (-.05, .04))
        return {}
    return anim


def s_bar(S, T):
    """She cuts soap out of a long wooden mould like bread; the slices slide down a plank one by one; the last one hits Burghi's face: it is wiped once left, once right: he shines like a mirror, a star of light."""
    P.air("yard53", 1.65)
    yard(23, (-4.6, 13.5), .3, ((5.2, 14, 1.3, 1),), ((.5, 9, 11.5),))
    f = crouch(1.0)
    b = burghi()
    so = K.pbr("g_soa", (.74, .58, .24), .35, coat=.6, sss=.1)
    hb(O.WOOD(1), None, (.85, 5.15, .78), (.95, .36, .035), bevel=.01)
    for x in (.05, 1.65):
        hb(O.WOOD(1), None, (x, 5.15, .38), (.05, .30, .38), bevel=.01)
    LF = hb(so, None, (0, 0, 0), (.42, .15, .13), bevel=.02)
    KN = K.empty("knf", (0, 0, 0))
    hb(STEEL(), KN, (0, 0, .0), (.012, .26, .09), bevel=.004)
    K.tube("knf", [(0, -.26, .05), (0, -.40, .06)], .026, LEATHER(), KN)
    SL = [hb(so, None, (0, 0, -30), (.030, .15, .13), bevel=.015) for _ in range(6)]
    hb(O.WOOD(2), None, (-.42, 5.15, .52), (.46, .20, .018), (0, -.62, 0), bevel=.006)
    ST = [hb(K.pbr("g_shi", (1, .95, .7), .2, emit=(1, .92, .6), es=1.6), None, (0, 0, -30), (.10, .004, .012), (0, PI / 2 * i, 0), bevel=.003) for i in range(2)]
    BB = [ball(K.pbr("g_bub", (.86, .88, .62), .03, coat=1., alpha=.22), None, (0, 0, -30), .1) for _ in range(9)]
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        f.R.location = (1.05, 5.80, .0)
        c = 5.5 * seg(u, .02, .62)
        k = c % 1
        kz = 1.12 - .22 * math.sin(PI * min(1, k * 1.6)) if u < .62 else 1.15
        f.pose(t, look=(-.4, -.6), wide=.8, brow=.3 + .4 * (u > .66), yaw=-.15, nod=.1, blink=lt - 2.0, b=(-.42, -.52, kz + .06), a=(.36, -.48, 1.05))
        KN.location = (.60 - .02, 5.18, kz)
        LF.scale = (max(.05, .42 - .060 * c), .15, .13)
        LF.location = (.62 + LF.scale.x, 5.15, .945)
        for i, o in enumerate(SL):
            e = seg(c, i + .62, i + 2.3)
            if e <= 0:
                o.location = (0, 0, -30)
            elif i < 4:
                a = Vector((.52, 5.15, .945)).lerp(Vector((-.78, 5.15, .22)), min(1, e * 1.35))
                o.location = a if e < .75 else a + Vector((-1.2 * (e - .75), -.6 * (e - .75) * i, -.20))
                o.rotation_euler = (0, -PI / 2 * min(1, 2 * e) * .8, .3 * i * (e > .75))
        w = seg(u, .60, .86)
        fc = b.matrix_basis @ Vector((0, -.42, 1.32))
        o = SL[5]
        if 0 < w < 1:
            q = min(1, w * 4)
            o.location = Vector((.40, 5.05, .9)).lerp(fc, q) + Vector((.26 * math.sin(2 * PI * seg(w, .25, 1) * 2), 0, .45 * math.sin(PI * q) + .10 * math.cos(2 * PI * seg(w, .25, 1) * 2) * (w > .25)))
            o.rotation_euler = (0, 0, PI / 2 + .2)
        else:
            o.location = (0, 0, -30)
        bu(T, t, lt, b, -1.55, 5.0, .25, z=.02, look=(.7, -.2) if u < .6 else (0, .2), wide=1.2 if u < .62 else .5 if w < 1 else 1.4, brow=.9, tilt=.05 * math.sin(3 * t) + .10 * math.sin(2 * PI * seg(w, .25, 1) * 2) * (w < 1), arms=(1.6, 1.7) if w < 1 else (2.4, 2.4), blink=lt - 1.2)
        g = seg(u, .86, .97)
        for i, s_ in enumerate(ST):
            s_.location = b.matrix_basis @ Vector((.20, -.30, 1.50)) if g > 0 else (0, 0, -30)
            s_.scale = (.22 * math.sin(PI * g) + 1e-4, .004, .018)
        for i, o in enumerate(BB):
            e = (w * 1.3 - .08 * i)
            o.location = fc + Vector((.5 * math.sin(2.4 * i) * e, -.1, .2 * math.cos(2.4 * i) + .9 * e)) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.05 + .015 * (i % 3),) * 3
        dolly(ease(u), (.75, .55, 1.65), (-.45, .85, 1.45), (.05, 6, 1.0), (-.25, 6, 1.05), lerp(23, 26, u), (.05, -.04))
        return {}
    return anim


def s_first(S, T):
    """Close to the grass: her shoes, the hem of the dress, the cat asleep; a small shadow grows; plop: a flake of meat between shoes and cat; the cat opens one eye; a second one, plop; her face comes down into the picture upside down... no, she bends: very big eyes."""
    P.air("yard53", 1.6)
    h = meadow(-.03, 24, (.4, 30), (-18, 18), .08)
    farmhouse((3.6, 14, 0), 1.1, -.3)
    tree((-5, 14, 0), 1.3, 1)
    GR = []
    r = random.Random(4)
    for i in range(110):
        x, y = r.uniform(-3, 3), r.uniform(1.5, 5.4)
        a = r.uniform(-.3, .3)
        GR.append(K.tube("grb", [(x, y, 0), (x + .3 * a * .3, y, .08), (x + a * .22, y, r.uniform(.12, .20))], .009, K.pbr("g_gb%d" % (i % 2), ((.13, .24, .045), (.22, .29, .06))[i % 2], .8), None, [1, .8, .2]))
    f = crouch(1.0)
    CT = Cat()
    SK = [steak(3, None, 1.0), steak(3, None, .8), steak(0, None, .7)]
    HIT = ((.10, 2.9, .18), (-.42, 2.6, .48), (.62, 3.3, .72))
    PF = [Puff(9, (.40, .42, .14), .45, i) for i in range(3)]
    keylight(1.35, (0, 1.2, 1.6))

    def anim(t, lt, u):
        bd = ease(seg(u, .28, .44))
        f.R.location, f.R.rotation_euler = (.55, 4.25, 0), (.55 * bd, 0, .1)
        f.pose(t, look=(-.3, -.8) if u < .74 else (0, .9), wide=.9 + .6 * bd, brow=.4 + .8 * bd, yaw=-.1, nod=-.2 * bd, blink=lt - 1.0, a=(.38, -.2, .72), b=(-.38, -.2, .72))
        for (o, p, (x, y, a)) in zip(SK, PF, HIT):
            q = seg(u, a - .11, a)
            w = max(0, u - a)
            s = math.exp(-30 * w) * math.cos(70 * w) * (w > 0)
            o.location = (x, y, .06 + 3.6 * (1 - q * q) + .06 * abs(s)) if q > 0 else (0, 0, -30)
            o.rotation_euler = (-PI / 2 + .25 if q >= 1 else 6 * q, 0, x * 1.2)
            p.put(seg(u, a, a + .13), (x, y, .05), .45, .6)
        aw = seg(u, .20, .24)
        CT.put(t, (-.95, 3.35, .0), .45, 1.05, (.6, -.7) if u < .5 else (.3, -.8), .35 if u < .20 else 1.35, 0.05 if u < .20 else lt - 1.9, .3 if u > .2 else -.3, .30 * (1 - aw), 0, 0, .1 * aw)
        dolly(ease(u), (-.35, .10, .42), (.25, .20, .62), (-.05, 4, .42), (.02, 4, .72), lerp(24, 21, u), (-.05, .05))
        return {}
    return anim


def s_rainy(S, T):
    """The full shower: the yard from the roof's height, flakes and chops tumble out of a clean sky; Mrs. Crouch stands under her paddle, the boy runs with a bucket on his head, the cat runs from piece to piece like in a sweet shop."""
    P.air("noon53", 1.7)
    h = yard(25, (4.2, 13.0), -.3, ((-6.0, 14, 1.4, 2), (8.4, 17, 1.5, 1)), ((-10, .6, 11.5),))
    KT = Kettle((-.55, 7.0, .02), .9, False)
    f, g = crouch(1.0), grandson(.74)
    BK, _ = bucket(None, .80, False)
    PD = K.empty("pdl", (0, 0, 0))
    K.tube("pdl", [(0, 0, -.7), (0, 0, .4)], .030, O.WOOD(2), PD)
    hb(O.WOOD(2), PD, (0, 0, .62), (.17, .02, .24), bevel=.03)
    CT = Cat()
    SH = Shower(64, 9, ((-5, 5), (3.6, 13)), (.55, 1.05), (3, 3, 0, 3, 1), 6.5, 5.5, h)
    b = burghi()
    keylight(1.4, (0, 1.6, 2.2))

    def anim(t, lt, u):
        SH.put(lt + 1.6)
        KT.put(t, 1)
        f.R.location = (.55 + .05 * math.sin(5 * t), 6.6, .0)
        f.pose(t, look=(.2 * math.sin(3 * t), .8), wide=1.4, brow=1.1, yaw=.2 * math.sin(2 * t), blink=lt - 2.2, a=(.30, -.30, 1.30), b=(-.05, -.42, 1.24))
        PD.location, PD.rotation_euler = Vector(f.R.location) + Vector((.14, -.36, 1.55)), (.1, -.85 + .05 * math.sin(6 * t), 0)
        x = lerp(3.6, -3.6, u)
        g.R.location, g.R.rotation_euler = (x, 5.2, .06 * abs(math.sin(11 * t))), (0, .1 * math.sin(11 * t), -.9)
        g.pose(t, look=(0, 0), wide=1, a=(.34, -.10, 1.10), b=(-.34, -.10, 1.10))
        BK.location, BK.rotation_euler = (x - .02, 5.18, 1.14 + .06 * abs(math.sin(11 * t))), (PI, .1 * math.sin(11 * t), 0)
        k = 4 * u
        i, e = int(k), ease(min(1, (k % 1) / .6))
        P_ = ((-2.6, 4.9), (-1.2, 4.3), (.3, 4.6), (1.6, 4.2), (2.6, 4.8))
        a, c = P_[i % 5], P_[(i + 1) % 5]
        CT.put(t, (lerp(a[0], c[0], e), lerp(a[1], c[1], e), .22 * math.sin(PI * e)), .9 * (0 < e < 1), .95, (0, -.7), 1.3, lt - 2.5, .6, .55 * (e >= 1), 1.0 * (e >= 1), .25 * u)
        bu(T, t, lt, b, -2.3, 6.4, .5, z=.02, look=(.4 * math.sin(2 * t), .9), wide=1.6, brow=1.2, tilt=.06 * math.sin(4 * t), arms=(2.5, 2.5), blink=lt - 3.0)
        dolly(ease(u), (.95, -.35, 2.85), (-.55, .35, 2.10), (.05, 6.6, .85), (.0, 6.6, 1.00), lerp(21, 23, u), (.05, -.05))
        return {}
    return anim


def s_watch(S, T):
    """Ziad under an open umbrella with a pocket watch as big as a plate: the hand moves on, and on; things drum on the cloth; Burghi holds a piece against his folding rule, the rule folds up and pinches him."""
    P.air("yard53", 1.55)
    h = yard(26, (-4.4, 14), .3, ((5.6, 13, 1.4, 1),), ((.2, 9, 12),))
    z, b = ziad(), burghi()
    UM = K.empty("umb", (0, 0, 0))
    n, m = 64, 10
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .95 * np.sin(v * 1.25) / math.sin(1.25) * (1 - .07 * np.abs(np.sin(4 * a)) * v ** 2)
    K.mesh("umb", np.stack([rr * np.cos(a), rr * np.sin(a), .42 * np.cos(v * 1.45)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("g_umb", (.60, .16, .040), .7, bump=.2, bscale=40), UM).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.tube("umb", [(0, 0, .48), (0, 0, -.45), (0, 0, -.72), (.09, 0, -.80), (.14, 0, -.70)], .018, LEATHER(), UM)
    W_ = K.empty("wat", (0, 0, 0))
    cyl(BRAS(), W_, (0, 0, 0), .24, .05, (PI / 2, 0, 0), n=70, bevel=.015)
    cyl(IVOR(), W_, (0, -.028, 0), .205, .006, (PI / 2, 0, 0), n=70)
    for i in range(12):
        c, s = math.cos(PI * i / 6), math.sin(PI * i / 6)
        hb(INK(), W_, (.172 * c, -.033, .172 * s), (.018 if i % 3 == 0 else .010, .002, .005), (0, -PI * i / 6, 0), bevel=.001)
    HN = [K.empty("hnd", (0, -.036, 0), W_) for _ in range(2)]
    hb(INK(), HN[0], (0, 0, .07), (.008, .002, .08), bevel=.001)
    hb(RED(), HN[1], (0, -.004, .06), (.004, .002, .10), bevel=.001)
    ring(BRAS(), W_, (0, 0, .285), .045, .011, (PI / 2, 0, 0))
    RU = [hb(MUST(), None, (0, 0, 0), (.16, .008, .022), bevel=.004) for _ in range(5)]
    SK = steak(3, None, 1.1)
    SH = Shower(44, 12, ((-6, 6), (6.2, 15)), (.5, .95), (3, 3, 0, 1), 7, 5, h)
    BN = [steak((3, 3, 0)[i % 3], None, .60) for i in range(6)]
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        SH.put(lt + 2)
        z.location = (.95, 5.0, .02)
        zi(T, t, z, (.26, -.30, 1.28, -.3, .1), (-.30, -.46, 1.16, -.4, .2), 1, yaw=-.12, pitch=.10, brows=.8, blink=lt - 1.8)
        Z0 = Vector(z.location)
        UM.location, UM.rotation_euler = Z0 + Vector((.28, -.28, 2.05)), (0, .10 + .02 * math.sin(3 * t), 0)
        W_.location, W_.rotation_euler = Z0 + Vector((-.32, -.56, 1.30)), (-.10, .04 * math.sin(2 * t), 0)
        HN[0].rotation_euler.y, HN[1].rotation_euler.y = 1.2 * lt, 9 * lt
        for i, o in enumerate(BN):
            q = seg(u, .06 + .15 * i, .24 + .15 * i)
            x0 = .95 + .28 + (-.4, .35, 0, -.6, .5, .1)[i]
            if 0 < q < .4:
                o.location = (x0, 4.8, lerp(5.5, 2.62, (q / .4) ** 1.4))
            elif q < 1 and q > 0:
                e = (q - .4) / .6
                o.location = (x0 + (1 if i % 2 else -1) * 1.5 * e, 4.6, 2.62 + 1.0 * e - 3.6 * e * e)
            else:
                o.location = (0, 0, -30)
            o.rotation_euler = (9 * q, 4 * q, i)
        op = seg(u, .10, .34) * (1 - seg(u, .72, .78))
        bu(T, t, lt, b, -1.20, 4.8, .25, z=.02 + .10 * math.sin(PI * seg(u, .78, .86)), look=(.2, -.6) if u < .74 else (.5, .5), wide=1.2 + .4 * (u > .76), brow=.9, tilt=.05 * math.sin(3 * t), arms=(1.8, 1.8), blink=lt - 2.5)
        c0 = Vector((-1.72, 4.25, .92))
        SK.location, SK.rotation_euler = (-1.10, 4.22, 1.10), (.1, .05 * math.sin(3 * t), 0)
        p = c0
        for i, o in enumerate(RU):
            a_ = (1 - op) * 1.45 * (-1 if i % 2 else 1)
            d = Vector((math.cos(a_) * .30, 0, math.sin(a_) * .30))
            o.location, o.rotation_euler = p + d / 2 + Vector((0, -.018 * (i % 2), 0)), (0, -a_, 0)
            p = p + d
        dolly(ease(u), (-.55, .55, 1.35), (.35, .85, 1.55), (.0, 6, 1.45), (.05, 6, 1.40), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def s_palm(S, T):
    """A wooden palm as big as a chair on a stump, like a shop sign; Ziad puts pieces on it: small, small, small; then one that covers the palm from edge to edge; the wooden fingers close on it and do not give it back; Burghi pulls."""
    P.air("noon53", 1.6)
    yard(27, None, 0, ((-4.8, 13, 1.4, 1), (4.4, 12.5, 1.2, 2), (8, 17, 1.6, 1)), ((-3, 3.4, 12),))
    cyl(LEATHER(), None, (0, 5.0, .28), .52, .60, n=70, bevel=.02)
    cyl(K.pbr("g_stp", (.64, .44, .20), .85, bump=.4, bscale=30), None, (0, 5.0, .585), .50, .012, n=70)
    H_ = K.empty("plm", (0, 5.0, .62))
    wd = K.pbr("g_plm", (.66, .46, .20), .6, coat=.3, bump=.4, bscale=12)
    V.lathe("plm", [(.16, -.02), (.15, .10), (.19, .20)], wd, H_, n=40, sy=.6)
    ball(wd, H_, (0, 0, .42), (.31, .085, .32))
    FN = []
    for i, (x, zt, a) in enumerate(((-.23, .66, -.20), (-.08, .72, -.06), (.08, .70, .06), (.22, .64, .20))):
        J = K.empty("fng", (x, -.02, zt - .03), H_)
        J2 = K.empty("fn2", (0, 0, .23), J)
        K.tube("fng", [(0, 0, 0), (0, 0, .23)], .068, wd, J)
        K.tube("fng", [(0, 0, 0), (0, 0, .20)], .062, wd, J2, [1, .85])
        ball(wd, J, (0, 0, .23), .068)
        FN.append((J, J2, a))
    TH = K.empty("thm", (.27, -.02, .32), H_)
    K.tube("thm", [(0, 0, 0), (.14, 0, .12), (.19, -.01, .28)], .070, wd, TH, [1.2, 1, .8])
    SK = [steak(3, None, .55), steak(3, None, .48), steak(3, None, .60), steak(0, None, 1.15)]
    z, b = ziad(), burghi()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        cl = ease(seg(u, .66, .74))
        pl = seg(u, .76, 1.0)
        H_.rotation_euler = (-.12, .03 * math.sin(20 * t) * (pl > 0), 0)
        for J, J2, a in FN:
            J.rotation_euler, J2.rotation_euler = (1.15 * cl, a, 0), (1.25 * cl, 0, 0)
        TH.rotation_euler = (.5 * cl, -.7 * cl, 0)
        z.location = (1.35, 5.2, .02)
        S0_ = Vector((.95, 4.72, 1.20))
        for i, o in enumerate(SK):
            a_ = .06 + .14 * i if i < 3 else .50
            q = ease(seg(u, a_, a_ + .10))
            e = Vector(((-.14, .12, -.02)[i], 4.84, (1.16, 1.02, .86)[i])) if i < 3 else Vector((0, 4.78, 1.06))
            o.location = S0_.lerp(e, q) + Vector((0, -.12 * math.sin(PI * q), .15 * math.sin(PI * q))) if seg(u, a_ - .08, a_) > 0 or i == 0 else (0, 0, -30)
            if i < 3 and u > .52:
                w = seg(u, .52, .62)
                o.location = e + Vector((0, -.25 * w, .1 * w - 1.6 * w * w)) if w < 1 else (0, 0, -30)
            o.rotation_euler = (-.12, .3 * i, 0)
        n = sum(math.sin(PI * seg(u, a_, a_ + .10)) for a_ in (.06, .20, .34, .50))
        h2 = Vector((-.40, -.44, 1.18)) + Vector((-.45, -.02, -.02)) * min(1, n)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (h2.x, h2.y, h2.z, -.2, .1), 1, yaw=-.40, pitch=.08, brows=.8, blink=lt - 2.0)
        bk = .10 * math.sin(26 * t) * (pl > 0)
        bu(T, t, lt, b, -1.10 - .12 * (pl > 0) + bk * .4, 4.85, .75, z=.02, look=(.7, .1), wide=1.2 + .4 * (pl > 0), brow=.9 if pl == 0 else -.6, tilt=-.25 * (pl > 0) + .05 * math.sin(3 * t), arms=(1.6, 1.7) if pl == 0 else (1.9, 2.1), blink=lt - 2.6)
        dolly(ease(u), (.25, .75, 1.55), (-.20, 1.05, 1.45), (.05, 6, 1.10), (.05, 6, 1.08), lerp(24, 26, u), (.04, -.04))
        return {}
    return anim


def s_tub(S, T):
    """Burghi in a wooden tub full of foam, a skewer of kebab as a back brush; he scrubs, smells his arm: delicious; the cat stands on its hind legs at the rim and licks the foam."""
    P.air("yard53", 1.6)
    yard(28, (4.4, 13), -.3, ((-5.6, 13, 1.4, 2),), ((-9, 1.6, 10.8),))
    w = O.WOOD(1)
    TB = K.empty("tub", (0, 5.0, 0))
    for i in range(26):
        a = 2 * PI * i / 26
        hb(w, TB, (.92 * math.cos(a), .78 * math.sin(a), .34), (.105, .030, .36), (0, 0, a + PI / 2), bevel=.012)
    for z_ in (.16, .54):
        ring(BRAS(), TB, (0, 0, z_), .955, .018).scale.y = .855
    r = random.Random(3)
    fo = K.pbr("g_foa", (.86, .78, .54), .35, coat=.6, sss=.1)
    FO = [(ball(fo, TB, (0, 0, 0), .1), r.uniform(0, 6.28), .86 * math.sqrt(r.random()), r.uniform(.10, .19), r.uniform(0, 6)) for _ in range(72)]
    b = burghi()
    SKW = K.empty("skw", (0, 0, 0))
    cyl(STEEL(), SKW, (0, 0, 0), .012, 1.05)
    for i in range(5):
        ball((MEAT(), K.pbr("g_onn", (.80, .66, .36), .4, coat=.4), MEAT(), K.pbr("g_ppr", (.12, .30, .04), .4, coat=.5), MEAT())[i], SKW, (0, 0, -.05 + .125 * i), (.090, .085, .062))
    BB = [(ball(K.pbr("g_bub", (.86, .88, .62), .03, coat=1., alpha=.22), None, (0, 0, -30), .1), r.random(), r.uniform(-1, 1), r.uniform(.05, .13)) for _ in range(12)]
    CT = Cat()
    DU = K.empty("dck", (0, 0, 0))
    ball(MUST(), DU, (0, 0, .06), (.12, .16, .09))
    ball(MUST(), DU, (0, -.10, .19), .075)
    hb(K.pbr("g_dbk", (.78, .24, .03), .4), DU, (0, -.185, .18), (.035, .04, .010), bevel=.006)
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        for o, a, q, k, p in FO:
            o.location = (.92 * q * math.cos(a + .1 * t), .78 * q * math.sin(a + .1 * t), .70 + .03 * math.sin(3 * t + p))
            o.scale = (k * (1 + .10 * math.sin(4 * t + p)),) * 3
        sm = ease(seg(u, .56, .64)) * (1 - ease(seg(u, .84, .92)))
        sc = math.sin(9 * t) * (1 - sm)
        bu(T, t, lt, b, .05 + .03 * sc, 5.1, .05, z=.22 + .02 * math.sin(3 * t), look=(.3 * math.sin(2 * t), .2) if sm < .5 else (.5, -.3), wide=1.1, brow=.8, tilt=.08 * sc + .10 * sm, arms=(1.8 + .5 * sm, 2.2 + .25 * sc), blink=.05 if .66 < u < .80 else lt - 1.3)
        SKW.location, SKW.rotation_euler = (.62 + .06 * sc, 4.98, 1.22 + .20 * sc), (.1, -.35 + .15 * sc, 0)
        for o, p, x, k in BB:
            e = (.30 * t + p) % 1
            o.location, o.scale = (x + .2 * math.sin(5 * e + 9 * p), 4.7, .8 + 1.9 * e), (k * min(1, 5 * e) * (e < .96) + 1e-4,) * 3
        CT.put(t, (-1.18, 4.40, .36), -.75, 1.15, (.3, -.2), .9, lt - 2.2, .2, .35, 1., .2 * u, 0)
        DU.location, DU.rotation_euler = (.46 + .1 * math.sin(t), 4.48, .72 + .03 * math.sin(3 * t)), (0, .1 * math.sin(3 * t), .4 + .3 * math.sin(.8 * t))
        dolly(ease(u), (.55, .75, 1.85), (-.45, 1.05, 1.50), (.0, 6, .85), (-.05, 6, .98), lerp(23, 26, u), (.05, -.05))
        return {}
    return anim


def s_tape(S, T):
    """From high up: the yard like a football field of meat; Ziad runs with the end of a yellow tape from left to right, the tape gets longer and longer, the van is a toy; Burghi rides on the reel, which spins too fast."""
    P.air("noon53", 1.8)
    h = yard(29, (5.6, 17.5), -.35, ((-9.5, 19, 1.8, 1), (11, 21, 1.9, 2), (-3.5, 23, 1.7, 1)), ((-12, 12, 15.2),))
    r = random.Random(8)
    for i in range(110):
        x, y = r.uniform(-9, 9), r.uniform(5.2, 14.6)
        o = steak((3, 3, 3, 0)[i % 4], None, r.uniform(.55, 1.15))
        o.location, o.rotation_euler = (x, y, h(x, y) + .04), (-PI / 2, 0, r.uniform(0, 6))
    VN = Van(.9)
    z, b = ziad(), burghi()
    RL_ = K.empty("rel", (0, 0, 0))
    cyl(MUST(), RL_, (0, 0, 0), .52, .20, (PI / 2, 0, 0), n=80, bevel=.02)
    for q in (-1, 1):
        cyl(LEATHER(), RL_, (0, q * .13, 0), .60, .03, (PI / 2, 0, 0), n=80, bevel=.01)
        for i in range(4):
            ball(BRAS(), RL_, (.40 * math.cos(PI / 2 * i), q * .15, .40 * math.sin(PI / 2 * i)), .045)
    TP = hb(MUST(), None, (0, 0, 0), (1, .055, .006), bevel=0)
    TK = [hb(INK(), None, (0, 0, -30), (.014, .055, .003), bevel=0) for _ in range(22)]
    keylight(1.5, (0, 1.6, 3.0))

    def anim(t, lt, u):
        VN.put((-7.2, 12.2, .02), .25, t)
        x0 = -4.6
        k = lerp(0, 1, ease(seg(u, .02, .92)))
        x = lerp(x0 + 1.0, 5.4, k)
        y = 8.2
        z.location = (x, y, h(x, y) + .02 + .06 * abs(math.sin(10 * t)) * (k < 1))
        zi(T, t, z, (.42 + .06 * math.sin(10 * t), -.35, 1.10, .2, .2), (-.46, -.05, .95, .4, .2), 1, yaw=.55, lean=.12, brows=.9, blink=lt - 2)
        z.rotation_euler.z = .75
        RL_.location, RL_.rotation_euler = (x0, y, .62), (0, -(x - x0) / .52, 0)
        TP.location, TP.scale = ((x0 + x) / 2, y - .02, .92), ((x - x0) / 2, .055, .006)
        TP.rotation_euler = (1.2, 0, 0)
        for i, o in enumerate(TK):
            xx = x - .45 * (i + 1)
            o.location, o.rotation_euler = ((xx, y - .03, .93) if xx > x0 + .3 else (0, 0, -30)), (1.2, 0, 0)
        w = 5.2 * t
        bu(T, t, lt, b, x0 + .05 * math.sin(w), y + .02, .2, z=1.24 + .05 * abs(math.sin(2 * w)), look=(.5 * math.sin(w), -.3), wide=1.6, brow=1.2, tilt=.20 * math.sin(w), arms=(2.6 + .4 * math.sin(w), 2.6 - .4 * math.sin(w)), blink=lt - 2.4)
        dolly(ease(u), (-2.2, -.6, 3.9), (1.6, -.2, 4.6), (-1.6, 9, .55), (1.1, 9, .55), lerp(24, 20, u), (-.05, .05))
        return {}
    return anim
