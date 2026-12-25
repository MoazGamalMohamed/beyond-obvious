"""FILM 53, scene 3: a sky without a cloud.

Lines: 0 B where is the cloud that did this? | 1 Z there is no cloud! the sky was clear! | 2 B rain without a cloud? that is cheating! | 3 Z her small grandson thought that winter was back! | 4 B and did he play with it? balls of meat! | 5 Z and the next day... they found the meat on the fence! | 6 B perhaps it fell from a balloon! a man who lost his lunch! | 7 Z they said that too! but the lunch of one man does not fill a yard! | 8 B my lunch fills two yards!"""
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
    from skymeat import BONEW, FAT, bear, bear_arms, deer, frog, sheep, Puff, cloud, plate, rtable, yard, FEA, GRASS, MEAT, VANY, Cat, Flyer, Jelly, Kettle, Scope, Shower, Star, Van, Waiter, burghi, cap, crouch, doctor, farmer, farmhouse, fence, fork, glass, grandson, joker, ladle, meadow, mjar, postman, prof, steak, taster, toque, trapper, tree, ziad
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
SOURCES = [(1, 1, "Scientific American"), (3, 3, "Mental Floss"), (5, 5, "Scientific American"), (7, 7, "Mental Floss")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_arrest)), dict(t0=w(1) - .3, f=live(s_wipe)), dict(t0=w(2) - .3, f=live(s_card)), dict(t0=w(3) - .3, f=live(s_sledge)),
            dict(t0=w(4) - .3, f=live(s_balls)), dict(t0=w(5) - .3, f=live(s_pickets)), dict(t0=w(6) - .3, f=live(s_balloon)), dict(t0=w(7) - .3, f=live(s_ants)),
            dict(t0=w(8) - .3, f=live(s_boxes))]


def s_arrest(S, T):
    """Burghi as a sheriff with a poster (a cloud, WANTED by its picture) compares it with a sheep in the grass: round, cream, soft; he takes its measure, puts a small hand cuff on it; the sheep chews; baa."""
    P.air("noon53", 1.6)
    yard(31, (4.8, 13.5), -.3, ((-5.4, 13, 1.3, 2),), ((-9, 2, 11),))
    E, ey = sheep(None, 1.05)
    b = burghi()
    PO = K.empty("pst", (0, 0, 0))
    hb(L0.PAPR(), PO, (0, 0, 0), (.27, .006, .34), bevel=.002)
    m = K.pbr("g_cpt", (.36, .30, .17), .9)
    for x, z_, r in ((-.12, .02, .07), (-.05, .06, .09), (.05, .07, .085), (.12, .02, .07), (0, .0, .08)):
        ball(m, PO, (x, -.008, z_ + .02), (r, .004, r))
    for k in range(3):
        hb(INK(), PO, (0, -.008, -.16 - .05 * k), (.16 - .03 * k, .002, .010), bevel=.001)
    hb(INK(), PO, (0, -.008, .27), (.18, .002, .022), bevel=.001)
    for q in (-1, 1):
        ball(INK(), PO, (q * .035, -.014, .06), (.012, .003, .016))
    CU = [ring(STEEL(), None, (0, 0, -30), .075, .014, (PI / 2, 0, 0)) for _ in range(2)]
    CH = K.tube("chn", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .010, STEEL(), None)
    ST = [K.empty("stm", (0, 0, 0)) for _ in range(1)]
    p = [((.10 if i % 2 == 0 else .045) * math.sin(PI * i / 5), (.10 if i % 2 == 0 else .045) * math.cos(PI * i / 5)) for i in range(10)]
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        E.location, E.rotation_euler = (1.0, 5.1, .02), (0, .02 * math.sin(3 * t), -.55 + .25 * ease(seg(u, .72, .80)))
        ey.put((-.7, .1) if u < .74 else (0, .1), .9 + .3 * (u > .74), lt - 1.5, .1 if u < .74 else .9)
        c = ease(seg(u, .10, .24))
        bu(T, t, lt, b, -.95 + .22 * c, 5.0, .55, z=.02, look=(.8 * math.cos(3 * t * (.2 < u < .5)), -.1), wide=1.3, brow=-.6, tilt=.05 * math.sin(3 * t), arms=(1.9 + .3 * c, 1.7), blink=lt - 2.6)
        PO.location, PO.rotation_euler = Vector((-.62, 4.50, 1.10)).lerp(Vector((-.02, 4.35, 1.05)), c * (1 - ease(seg(u, .56, .64)))), (-.05, .05 * math.sin(2 * t), .25)
        k = ease(seg(u, .60, .72))
        h1 = b.matrix_basis @ Vector((.40, -.12, .60))
        a, d = h1 + Vector((0, -.04, 0)), Vector((.70, 4.74, .40))
        q = h1.lerp(d, k)
        for o, v in zip(CU, (a, q)):
            o.location = v if u > .58 else (0, 0, -30)
        A.pts(CH, [a, (a + q) / 2 + Vector((0, 0, -.10 * k)), q] if u > .58 else [(0, 0, -30), (0, 0, -30.1), (0, 0, -30.2)])
        dolly(ease(u), (-.45, .55, 1.25), (.35, .85, 1.45), (.05, 6, 1.0), (.10, 6, .95), lerp(24, 26, u), (-.05, .04))
        return {}
    return anim


def s_wipe(S, T):
    """The sky is a pane of glass: Mrs. Crouch on a ladder wipes it with a squeegee, it squeaks, it shines; a brass cock on the roof turns once and shrugs; far and wide not a single cloud."""
    P.air("yard53", 1.8)
    h = meadow(-.03, 32)
    farmhouse((2.5, 9.0, 0), 1.35, -.25)
    tree((-6, 14, 0), 1.5, 1)
    f = crouch(.95)
    for q in (-1, 1):
        K.tube("ldr", [(-1.35 + q * .17, 5.05, 0), (-1.35 + q * .14, 5.55, 2.15)], .028, O.WOOD(2), None)
    for i in range(8):
        K.tube("ldr", [(-1.35 - .16, 5.05 + .5 * (i + .7) / 8.6, 2.15 * (i + .7) / 8.6), (-1.35 + .16, 5.05 + .5 * (i + .7) / 8.6, 2.15 * (i + .7) / 8.6)], .020, O.WOOD(2), None)
    SQ = K.empty("sqg", (0, 0, 0))
    hb(BRAS(), SQ, (0, 0, .0), (.24, .02, .022), bevel=.006)
    hb(INK(), SQ, (0, 0, .034), (.24, .012, .014), bevel=.003)
    K.tube("sqg", [(0, 0, 0), (0, 0, -.42)], .020, O.WOOD(1), SQ)
    TR = [K.mesh("wsh", np.zeros((2 * 18, 3)), OK.grid(18, 2), K.pbr("g_wsh", (.96, .92, .70), .1, emit=(1, .95, .72), es=.45, alpha=.16), None) for _ in range(1)]
    DR = [ball(K.pbr("g_drw", (.70, .84, .70), .05, coat=1., alpha=.5), None, (0, 0, -30), .02) for _ in range(12)]
    CK = K.empty("cck", (3.0, 9.0, 3.75))
    K.tube("cck", [(0, 0, -.45), (0, 0, .1)], .022, BRAS(), CK)
    CB = K.empty("ccb", (0, 0, .15), CK)
    K.tube("cck", [(-.42, 0, .02), (.42, 0, .02)], .016, BRAS(), CB)
    ball(BRAS(), CB, (0, 0, .20), (.20, .05, .14))
    K.tube("cck", [(.12, 0, .24), (.19, 0, .38), (.20, 0, .46)], .055, BRAS(), CB, [1.3, .9, .8])
    for i in range(4):
        K.tube("cck", [(-.14, 0, .22), (-.27 - .03 * i, 0, .36 - .07 * i), (-.34, 0, .40 - .13 * i)], .022, BRAS(), CB, [1, 1, .4])
    for i in range(3):
        ball(RED(), CB, (.17 + .035 * i, 0, .52), .030)
    ce = Eyes(CB, (.20, -.045, .46), .30, .11)
    b = burghi()
    keylight(1.4, (0, 1.6, 2.2))

    def anim(t, lt, u):
        a = lerp(-1.1, 1.0, .5 - .5 * math.cos(2 * PI * seg(u, .05, .95) * 1.5))
        f.R.location = (-1.35, 4.95, 1.10)
        hd = Vector((-1.35 + 1.05 * math.sin(a), 4.35, 2.65 + .55 * math.cos(a)))
        SQ.location, SQ.rotation_euler = hd, (-.12, a, 0)
        gr = hd + Matrix.Rotation(a, 3, "Y") @ Vector((0, 0, -.40))
        h1 = (gr - Vector(f.R.location)) / .95
        f.pose(t, look=(.6 * math.sin(a), .8), wide=.8, brow=.4, yaw=.25 * math.sin(a), nod=-.15, blink=lt - 2.0, a=tuple(h1), b=tuple(h1 + Vector((-.06, .0, -.12))))
        v = []
        for r_ in (.95, 1.30):
            for i in range(18):
                q = a - .85 * i / 17 * (1 if math.cos(2 * PI * seg(u, .05, .95) * 1.5 + PI / 2) < 0 else -1)
                v.append((-1.35 + (r_ + .35) * math.sin(q) * .72, 4.42, 2.10 + (r_ + .35) * math.cos(q) * .72))
        A.put(TR[0], np.array(v))
        for i, o in enumerate(DR):
            e = (.8 * t + i * .618) % 1
            o.location = (-1.35 + 1.0 * math.sin(i * 2.4), 4.4, 3.1 - 2.6 * e * e)
            o.scale = (.018, .018, .030)
        CB.rotation_euler.z = 2 * PI * ease(seg(u, .40, .66)) + .25 * math.sin(3 * t) * (u < .4)
        ce.put((0, -.2), 1.0, lt - 2.5, .8)
        bu(T, t, lt, b, .55, 5.1, -.25, z=.02, look=(-.3 + .6 * seg(u, .3, .6), .9), wide=1.4, brow=1.1, tilt=.05 * math.sin(3 * t), arms=(1.4, 1.5), blink=lt - 3.0)
        dolly(ease(u), (-.55, .25, 1.05), (.45, .15, 1.30), (-.35, 6, 1.85), (.15, 6, 1.95), lerp(20, 21, u), (-.05, .05))
        return {}
    return anim


def s_card(S, T):
    """Cheating! Burghi in the middle of a chalk field with a whistle shows the sky a red card; the sky answers: a flake falls on the card; he blows so hard that he rolls backwards."""
    P.air("noon53", 1.65)
    meadow(-.03, 33)
    tree((-5.6, 13.5, 0), 1.3, 1)
    tree((6.4, 15, 0), 1.6, 2)
    ck = K.pbr("g_chk", (.80, .74, .54), .95)
    ring(ck, None, (0, 6.0, .055), 2.1, .035, (0, 0, 0)).scale.z = .25
    hb(ck, None, (0, 6.0, .045), (7, .035, .015), bevel=0)
    for q in (-1, 1):
        K.tube("gol", [(q * 5.0 - .9, 11.5, 0), (q * 5.0 - .9, 11.5, 1.5), (q * 5.0 + .9, 11.5, 1.5), (q * 5.0 + .9, 11.5, 0)], .045, IVOR(), None)
    b = P.burghi(cap=False, pillow=False)
    CD = hb(RED(), None, (0, 0, 0), (.15, .008, .21), bevel=.02)
    WH = K.empty("whi", (0, 0, 0))
    cyl(BRAS(), WH, (0, 0, 0), .055, .06, (0, PI / 2, 0), n=40)
    hb(BRAS(), WH, (0, .07, .035), (.028, .07, .018), bevel=.006)
    SK = [steak(3, None, .9), steak(3, None, .7), steak(0, None, .8)]
    LN = [hb(K.pbr("g_wln", (.95, .85, .50), .5, emit=(1, .85, .45), es=.7), None, (0, 0, -30), (.09, .006, .010), bevel=.003) for _ in range(6)]
    CT = Cat()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        rb = seg(u, .62, .96)
        y = 5.0 + 2.2 * ease(rb)
        up = ease(seg(u, .06, .16))
        bl = (u > .10) * (u < .30) + (u > .58) * (u < .94)
        bu(T, t, lt, b, 0 + .10 * math.sin(8 * rb), y, .0, z=.02, look=(0, .8) if u < .62 else (0, .1), wide=1.3, brow=-1.0, tilt=.05 * math.sin(3 * t) + .10 * math.sin(20 * rb) * (0 < rb < 1), nod=-.10 * bl, arms=(1.6, 1.4 + 1.6 * up), blink=lt - 2.2)
        M_ = b.matrix_basis
        CD.location, CD.rotation_euler = M_ @ Vector((-.52, -.12, .95 + 1.12 * up)), (0, .05 * math.sin(9 * t), 0)
        WH.location, WH.rotation_euler = M_ @ Vector((0, -.50, 1.20)), (0, 0, 0)
        for i, o in enumerate(LN):
            a = -1.0 + .4 * i
            e = (3 * t + .3 * (i % 2)) % 1
            o.location = M_ @ Vector((0, -.56, 1.22)) + Vector((math.sin(a) * (.16 + .18 * e), 0, math.cos(a) * (.16 + .18 * e))) if bl else (0, 0, -30)
            o.rotation_euler = (0, a + PI / 2, 0)
        for i, (o, x, a) in enumerate(zip(SK, (-.52, 1.1, -1.7), (.40, .52, .70))):
            q = seg(u, a - .12, a)
            e = Vector((x, 4.86 if i == 0 else 5.0, 2.32 if i == 0 else .05))
            w = max(0, u - a)
            if q <= 0:
                o.location = (0, 0, -30)
            elif i == 0 and w > .08:
                g = min(1, (w - .08) / .10)
                o.location = e + Vector((-.55 * g, -.1 * g, .2 * g - 2.4 * g * g))
            else:
                o.location = e + Vector((0, 0, 4 * (1 - q * q)))
            o.rotation_euler = (-PI / 2 + 7 * (1 - q), 0, i)
        CT.put(t, (1.75, 5.7, .02), -.4, 1.0, (-.4, .3), .9, lt - 1.7, .2, 0, 0, .1, .1 * math.sin(2 * t))
        dolly(ease(u), (.35, .25, .70), (-.25, .55, 1.30), (0, 6, 1.45), (0, 6, 1.10), lerp(23, 23, u), (.05, -.05))
        return {}
    return anim


def s_sledge(S, T):
    """The boy believes it: winter! scarf up to the nose, mittens, a sledge; he pulls it through green grass and buttercups, tongue out for the flakes; one lands on it; he thinks; he swallows; he shrugs: salty."""
    P.air("yard53", 1.65)
    h = yard(34, (-4.4, 14), .3, ((5.4, 13.5, 1.3, 2),), ((0, 9, 11.5),))
    r = random.Random(3)
    for i in range(46):
        x, y = r.uniform(-5, 5), r.uniform(3.4, 9)
        K.tube("btc", [(x, y, 0), (x, y, .17)], .008, K.pbr("g_gb0", (.13, .24, .045), .8), None)
        ball(MUST(), None, (x, y, .19), (.040, .040, .022))
    g = grandson(.92)
    sc = K.pbr("g_scf", (.50, .105, .030), .95, bump=1., bscale=40, col2=(.70, .44, .10), cscale=9.)
    for i in range(3):
        ring(sc, g.H, (0, .0, .0 + .055 * i), .205, .058, (.06 * (-1) ** i, 0, 0))
    SF = K.tube("scf", [(0, 0, 0), (0, 0, .1), (0, 0, .2), (0, 0, .3)], .055, sc, None, [1, 1.1, 1.1, 1.2])
    TG = ball(K.pbr("g_tng", (.62, .15, .060), .45, coat=.5), g.H, (0, 0, -30), (.045, .09, .016))
    SL = K.empty("sld", (0, 0, 0))
    for q in (-1, 1):
        K.tube("sld", [(.62, q * .20, .30), (.55, q * .20, .06), (.30, q * .20, .02), (-.55, q * .20, .02)], .024, O.WOOD(2), SL)
    for i in range(5):
        hb(O.WOOD(1), SL, (-.45 + .20 * i, 0, .20), (.075, .25, .016), bevel=.006)
    for x in (-.35, .30):
        for q in (-1, 1):
            cyl(O.WOOD(2), SL, (x, q * .20, .11), .020, .18)
    LS = [steak(3, SL, .7), steak(3, SL, .9), steak(0, SL, .8)]
    for i, o in enumerate(LS):
        o.location, o.rotation_euler = (-.30 + .28 * i, .02 * i, .25 + .03 * i), (-PI / 2, 0, i)
    RP = K.tube("rpe", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .012, LEATHER(), None)
    SH = Shower(36, 21, ((-5, 5), (6, 13)), (.4, .8), (3, 3, 3, 0), 7, 5, h)
    ON = steak(3, None, .42)
    keylight(1.4, (0, 1.6, 1.7))

    def anim(t, lt, u):
        SH.put(lt + 2.5)
        w = ease(seg(u, .0, .46))
        x = lerp(-2.2, .55, w)
        mv = 0 < seg(u, 0, .46) < 1
        g.R.location, g.R.rotation_euler = (x, 4.9, .02 + .04 * abs(math.sin(9 * t)) * mv), (0, .05 * math.sin(9 * t) * mv, .5 * (1 - ease(seg(u, .44, .52))))
        sw = ease(seg(u, .72, .78))
        op = ease(seg(u, .46, .52)) * (1 - sw)
        hdp = (x - .34 * (1 - w * .2) - g.R.location.x, .10, .62)
        g.pose(t, look=(0, .9) if u < .66 else (0, -.7) if u < .74 else (0, 0), wide=1.0 + .4 * (u > .62), brow=.8, nod=-.28 * (u < .62) * (u > .44), talk=op, blink=lt - 2.4, a=(.34, -.12, .70) if u < .8 else (.44, -.16, .98), b=(-.36, .05, .66) if u < .8 else (-.44, -.16, .98))
        TG.location = (0, -.30, .085) if op > .3 else (0, 0, -30)
        bpy.context.view_layer.update()
        m = g.H.matrix_world
        e = seg(u, .50, .62)
        tp = m @ Vector((0, -.35, .11))
        ON.location = tp + Vector((.2 * math.sin(4 * e), 0, 3.4 * (1 - e) ** 1.2)) if 0 < e and sw < .5 else (0, 0, -30)
        ON.rotation_euler = (-PI / 2 + 6 * (1 - e), 0, 2 * e)
        nk = m @ Vector((.10, .20, .02))
        fl = .08 * math.sin(6 * t)
        A.pts(SF, [nk, nk + Vector((-.08, .10, -.10)), nk + Vector((-.22 - .1 * mv, .14, -.22 + fl)), nk + Vector((-.36 - .2 * mv, .14, -.42 + .2 * mv - fl))])
        SL.location = (x - 1.35, 4.95, .03 + .02 * abs(math.sin(7 * t)) * mv)
        hd = Vector(g.R.location) + .92 * Vector((-.36, .05, .66))
        A.pts(RP, [hd, (hd + Vector((x - .75, 4.95, .30))) / 2 + Vector((0, 0, -.05)), Vector((x - .75, 4.95, .30))])
        dolly(ease(u), (-.75, .55, 1.05), (.30, 1.05, 1.20), (-.45, 6, .85), (.30, 6, .98), lerp(23, 27, u), (-.04, .04))
        return {}
    return anim


def s_balls(S, T):
    """A snowball fight without snow: the boy and Burghi behind small walls throw meat balls; between them stands a man made of three big meat balls with a carrot and a straw hat; he takes one full in the face; the cat steals his button."""
    P.air("noon53", 1.65)
    yard(35, (0, 15.5), .0, ((-6, 13.5, 1.4, 1), (6.4, 14, 1.4, 2)), ((-10, 10, 12.8),))
    mb = K.pbr("g_mbl", (.34, .125, .045), .7, coat=.25, bump=1.2, bscale=16, col2=(.24, .075, .028), cscale=5)
    M_ = K.empty("mbm", (0, 6.4, 0))
    for z_, r in ((.42, .46), (1.05, .34), (1.52, .245)):
        ball(mb, M_, (0, 0, z_), r)
    CR = V.lathe("crt", [(.045, 0), (.035, .12), (0, .30)], K.pbr("g_car", (.86, .30, .03), .6, bump=.4, bscale=20), M_, n=30)
    CR.location, CR.rotation_euler = (0, -.22, 1.52), (PI / 2, 0, 0)
    V.lathe("sth", [(.36, .0), (.20, .01), (.19, .13), (.14, .18), (0, .19)], K.pbr("g_str", (.76, .56, .20), .85, bump=1.2, bscale=50), M_, n=60).location = (0, 0, 1.68)
    me = Eyes(M_, (0, -.225, 1.62), .60, .10)
    BT = [ball(IVOR(), M_, (0, -.335, .95 + .14 * i), (.035, .02, .035)) for i in range(3)]
    for q in (-1, 1):
        K.tube("twg", [(q * .28, 0, 1.12), (q * .55, -.05, 1.30), (q * .74, -.05, 1.52)], .022, LEATHER(), M_, [1.2, 1, .6])
        K.tube("twg", [(q * .55, -.05, 1.30), (q * .74, -.05, 1.32)], .014, LEATHER(), M_, [1, .6])
    for q in (-1, 1):
        for j in range(2):
            for i in range(5 - j):
                ball(mb, None, (q * 2.05 + .22 * (i - 2 + .5 * j), 4.85, .12 + .19 * j), .125)
    g, b = grandson(.86), burghi()
    CT = Cat()
    n = 8
    FB = [ball(mb, None, (0, 0, -30), .095) for _ in range(n)]
    HT = [[ball(mb, None, (0, 0, -30), .03) for _ in range(6)] for _ in range(2)]
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        th = [seg(u, .04 + .11 * i, .22 + .11 * i) for i in range(n)]
        bw = max([math.sin(PI * seg(u, -.02 + .11 * i, .10 + .11 * i)) for i in range(0, n, 2)])
        gw = max([math.sin(PI * seg(u, -.02 + .11 * i, .10 + .11 * i)) for i in range(1, n, 2)])
        bu(T, t, lt, b, -2.1, 5.3, .55, z=.02 + .08 * bw, look=(.8, .1), wide=1.4, brow=1.0, tilt=.12 * bw, arms=(1.8 + 1.0 * bw, 1.6), blink=lt - 2.6)
        g.R.location, g.R.rotation_euler = (2.05, 5.35, .02 + .10 * gw), (0, -.10 * gw, -.55)
        g.pose(t, look=(-.8, .1), wide=1.2, brow=.9, talk=.6, blink=lt - 1.7, b=(-.36 - .1 * gw, -.30, .70 + .55 * gw), a=(.34, -.2, .72))
        hit = 0
        for i, o in enumerate(FB):
            q, s = th[i], 1 if i % 2 == 0 else -1
            a = Vector((-1.75 * s, 5.0, 1.25 if s > 0 else 1.0))
            c = Vector((1.75 * s, 5.2, 1.0)) if i not in (3, 6) else Vector((-.05 * s, 6.05, 1.60))
            o.location = a.lerp(c, q) + Vector((0, 0, .85 * math.sin(PI * q))) if 0 < q < 1 else (0, 0, -30)
            if i in (3, 6):
                w = max(0, u - (.22 + .11 * i))
                hit += math.exp(-16 * w) * math.sin(40 * w) * (w > 0) * s
                for j, p in enumerate(HT[i == 6]):
                    e = min(1, w / .14)
                    d = 1.05 * j
                    p.location = Vector((0, 6.0, 1.60)) + Vector((.5 * math.cos(d) * e, -.25 * e, .35 * math.sin(d) * e + .15 * e - 1.1 * e * e)) if 0 < e < 1 else (0, 0, -30)
        M_.rotation_euler.y = .16 * hit
        me.put((.6 * math.sin(5 * t), .1), 1.1 + .5 * abs(hit), lt - 2.0, .6)
        k = seg(u, .50, .86)
        BT[0].scale = (.035, .02, .035) if k < .5 else (1e-4,) * 3
        cx = lerp(1.0, .28, ease(min(1, k * 2))) if k < .5 else lerp(.28, 1.6, ease(k * 2 - 1))
        CT.put(t, (cx, 5.65 - .4 * (k > .5) * (k * 2 - 1), .02 + .05 * abs(math.sin(22 * k))), -.5 if k < .5 else .9, .95, (-.3, .4), 1.1, lt - 2.4, .2, .15 * math.sin(PI * k))
        dolly(ease(u), (.45, .35, 1.75), (-.45, .75, 1.55), (.0, 6, 1.0), (.0, 6, 1.05), lerp(22, 24, u), (.05, -.05))
        return {}
    return anim


def s_pickets(S, T):
    """The next morning, long shadows: on every picket of the fence hangs a piece like a sock on a line; a gentleman with a bowler walks along, lifts his hat to each one; the cat balances behind him on the top rail and tastes them all."""
    P.air("porc53", 1.75)
    h = meadow(-.03, 36)
    farmhouse((4.8, 15, 0), 1.2, -.35)
    tree((-4.8, 13.5, 0), 1.5, 1)
    m = O.WOOD(1)
    r = random.Random(7)
    PC = []
    for i in range(15):
        x = -4.2 + .60 * i
        hb(m, None, (x, 6.2, .56), (.065, .040, .58), bevel=.02)
        o = steak((3, 0, 3, 2, 3, 1)[i % 6], None, r.uniform(.70, 1.0))
        PC.append((o, x, r.uniform(0, 6)))
    for z_ in (.38, .86):
        hb(m, None, (0, 6.27, z_), (4.6, .030, .060), bevel=.012)
    f = taster(0, .98)
    HT = [o for o in bpy.data.objects if o.name.startswith("bwl")]
    h0 = [o.location.copy() for o in HT]
    CT = Cat()
    keylight(1.3, (0, 1.6, 1.8))

    def anim(t, lt, u):
        x = lerp(-2.3, 1.5, u)
        for i, (o, px, a) in enumerate(PC):
            o.location, o.rotation_euler = (px, 6.12, 1.10 - .02 * (i % 2)), (.05 * math.sin(2.4 * t + a), .10 * math.sin(1.7 * t + a), .1 * math.sin(a))
        st = 8 * t
        f.R.location, f.R.rotation_euler = (x, 5.25, .02 + .035 * abs(math.sin(st))), (0, .05 * math.sin(st), 1.25)
        l_ = max(0, math.sin(2 * PI * u * 3.2 - .8)) ** .7
        f.pose(t, look=(-.7, .1), wide=.95, brow=.8, yaw=.55, nod=.10 * l_, blink=lt - 2.0, b=(-.34 + .06 * l_, -.18 - .06 * l_, .62 + .62 * l_), a=(.36, -.12 + .10 * math.sin(st), .60))
        for o, p in zip(HT, h0):
            o.location = p + Vector((-.05 * l_, -.04 * l_, .20 * l_))
        cx = lerp(-3.1, .75, u)
        CT.put(t, (cx, 6.30, 1.14), 1.05, .92, (.2, -.4), 1.0, lt - 2.6, .4, .28 * abs(math.sin(5 * t)), 1.0, .5 * u, 0)
        dolly(u, (-1.1, .75, 1.35), (.75, .95, 1.45), (-.85, 6, 1.08), (.65, 6, 1.08), 23, (-.03, .03))
        return {}
    return anim


def s_balloon(S, T):
    """High over the yard a striped balloon; a gentleman in the basket opens his lunch box; a gust: out flies everything, chops, sausages, a boiled egg; he bends after it, his hat goes too; down there the house is as big as a match box."""
    P.air("high53", 1.8)
    g_ = K.pbr("g_grs", (.115, .20, .040), .95, bump=.45, bscale=60, col2=(.20, .27, .060), cscale=1.2)
    hb(g_, None, (0, 26, -7.2), (40, 30, .1), bevel=0)
    farmhouse((-3.4, 15, -7.0), .62, .4)
    for i in range(9):
        tree((-9 + 2.3 * i, 18 + 3 * (i % 3), -7.0), .9, i)
    BL = K.empty("bln", (0, 0, 0))
    n, m = 96, 40
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = 1.75 * np.sin(PI * v ** .80) ** .72 * (1 + .025 * np.abs(np.sin(6 * a)))
    rr[0], zz = .16, -1.95 + 3.85 * v
    P_ = np.stack([rr * np.cos(a), rr * np.sin(a), zz], -1).reshape(-1, 3)
    F = OK.grid(n, m)
    o = K.mesh("bln", P_, F, K.pbr("g_bl0", (.78, .44, .055), .55, coat=.3), BL)
    o.data.materials.append(K.pbr("g_bl1", (.045, .20, .165), .55, coat=.3))
    for p in o.data.polygons:
        p.material_index = int((p.index % (n - 1)) / ((n - 1) / 12)) % 2
    BA = K.empty("bsk", (0, 0, -3.35), BL)
    w = K.pbr("g_wck", (.52, .32, .12), .85, bump=1.6, bscale=30)
    V.lathe("bsk", [(0, -.42), (.46, -.42), (.52, -.10), (.55, .16), (.52, .18), (.48, .14), (.44, -.36), (0, -.36)], w, BA, n=60)
    ring(LEATHER(), BA, (0, 0, .17), .54, .040)
    for i in range(6):
        c, s = math.cos(PI * i / 3), math.sin(PI * i / 3)
        K.tube("rp", [(.53 * c, .53 * s, -3.18), (.34 * c, .34 * s, -1.75)], .012, LEATHER(), BL)
    f = taster(1, .88)
    f.R.parent = BA
    LB = K.empty("lbx", (0, 0, 0), BA)
    hb(RED(), LB, (0, 0, 0), (.20, .13, .09), bevel=.02)
    LD = K.empty("ldd", (0, .13, .09), LB)
    hb(RED(), LD, (0, -.13, .02), (.20, .13, .018), bevel=.01)
    TH = [steak((0, 2, 1, 3, 0, 3)[i], None, .62) for i in range(6)]
    EG = ball(IVOR(), None, (0, 0, -30), (.07, .07, .09))
    HT = [o_ for o_ in bpy.data.objects if o_.name.startswith("bwl")]
    CL = [cloud(None, s, i) for i, s in enumerate((.9, 1.2))]
    keylight(1.3, (0, 1.6, 2.2))

    def anim(t, lt, u):
        gu = math.sin(PI * seg(u, .28, .60))
        BL.location, BL.rotation_euler = (.55 + .10 * math.sin(.8 * t), 6.2, 4.05 + .10 * math.sin(1.1 * t)), (0, .04 * math.sin(1.3 * t) + .16 * gu, 0)
        op = ease(seg(u, .14, .24))
        f.R.location = (0, .02, -.40)
        bd = ease(seg(u, .46, .58))
        f.R.rotation_euler = (.35 * bd, -.25 * bd, .1)
        f.pose(t, look=(0, -.8) if u < .44 else (-.5, -.9), wide=.9 + .6 * (u > .36), brow=.6 + .6 * (u > .36), nod=.05 + .15 * bd, blink=lt - 1.6, a=(.24, -.46, .84) if u < .46 else (.34, -.62, .70), b=(-.24, -.46, .84) if u < .46 else (-.44, -.60, .60))
        LB.location, LB.rotation_euler = (0, -.55, .36), (.10 + .5 * gu, .45 * gu, 0)
        LD.rotation_euler.x = -1.9 * op
        bpy.context.view_layer.update()
        p0 = LB.matrix_world.translation + Vector((0, 0, .12))
        for i, o_ in enumerate(TH + [EG]):
            q = seg(u, .31 + .035 * i, 1.02 + .035 * i)
            if q <= 0:
                o_.location = p0 + Vector((-.12 + .04 * i, .0, .0)) if op > .3 else (0, 0, -30)
            else:
                s = q * (1.4 + .1 * i)
                o_.location = p0 + Vector((-1.9 * s + .25 * math.sin(5 * q + i), -.25 * s, 1.1 * s - 4.2 * s * s))
            o_.rotation_euler = (5 * q + i, 7 * q, i)
        q = seg(u, .56, 1.05)
        for o_ in HT:
            o_.location, o_.rotation_euler = (-1.7 * q, -.2 * q, .9 * q - 2.6 * q * q), (0, -5 * q, 0)
        for i, o_ in enumerate(CL):
            o_.location = (-3.6 + 7.4 * i - .25 * t % 2, 11 + 4 * i, 1.2 + 2.2 * i)
        dolly(ease(u), (-.95, -.6, 2.35), (.35, -.4, 1.05), (.20, 6, 2.05), (-.10, 6, 1.35), lerp(20, 20, u), (.06, -.06))
        return {}
    return anim


def s_ants(S, T):
    """One lunch: a sandwich, an egg, a chop on a napkin as big as a hand in the middle of the empty yard; Ziad looks through the loupe, looks round; three ants carry the sandwich away; now the yard is really empty."""
    P.air("noon53", 1.65)
    h = yard(38, (4.8, 17), -.3, ((-7, 16, 1.5, 2), (10, 19, 1.7, 1)), ((-11, 11, 14.6),), 1.2)
    z = ziad()
    G_ = glass(None, .60)
    NP = hb(IVOR(), None, (-.35, 4.1, .065), (.30, .24, .008), bevel=.004)
    CP = steak(0, None, .42)
    CP.location, CP.rotation_euler = (-.50, 4.12, .10), (-PI / 2, 0, .4)
    EG = ball(IVOR(), None, (-.36, 4.24, .13), (.05, .06, .05))
    SW = K.empty("swc", (0, 0, 0))
    bd = K.pbr("g_brd2", (.70, .46, .18), .85, bump=.8, bscale=30)
    hb(bd, SW, (0, 0, .025), (.13, .09, .022), bevel=.012)
    hb(K.pbr("g_ltc", (.20, .36, .06), .7), SW, (0, 0, .053), (.14, .10, .007), bevel=.003)
    hb(MEAT(), SW, (0, 0, .068), (.125, .085, .009), bevel=.004)
    hb(bd, SW, (0, 0, .096), (.13, .09, .022), bevel=.012)
    AN = []
    for i in range(3):
        E = K.empty("ant", (0, 0, 0))
        for x, r in ((-.055, .032), (0, .020), (.045, .026)):
            ball(INK(), E, (x, 0, .045), (r * 1.2, r, r))
        for q in (-1, 1):
            for k in (-1, 0, 1):
                K.tube("ant", [(.015 * k, 0, .045), (.03 * k, q * .045, .065), (.045 * k, q * .075, 0)], .005, INK(), E)
            K.tube("ant", [(.06, 0, .06), (.10, q * .025, .09)], .004, INK(), E)
        e = Eyes(E, (.060, -.022, .062), .20, .10)
        AN.append((E, e))
    b = burghi()
    keylight(1.4, (0, 1.4, 1.6))

    def anim(t, lt, u):
        w = seg(u, .34, 1.0)
        x = -.25 - 2.1 * w ** 1.2
        for i, (E, e) in enumerate(AN):
            q = ease(seg(u, .10 + .04 * i, .32))
            tx = x - .10 + .11 * i
            E.location, E.rotation_euler = (lerp(1.6 + .3 * i, tx, q), 3.98 + .03 * (i % 2), .055 + .012 * abs(math.sin(20 * t + i))), (0, 0, PI)
            e.put((0, .3), 1.1, lt - 1.8 - .3 * i, -.5)
            e.E.rotation_euler.z = PI
            e.E.location.y = .022
        up = ease(seg(u, .32, .36))
        SW.location, SW.rotation_euler = (x if up > 0 else -.25, 4.0, .075 + .055 * up + .01 * abs(math.sin(20 * t)) * up), (0, .06 * math.sin(14 * t) * up, 0)
        kn = 1
        z.location = (.95, 5.35, .02)
        look_ = seg(u, .62, .80)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.42, -.36, look_), -.46, lerp(1.0, 1.10, look_), -.2, .1), 1, yaw=-.40 + .9 * math.sin(PI * look_), pitch=.30 * (1 - look_), lean=.10, brows=.8, blink=lt - 2.2)
        G_.location, G_.rotation_euler = Vector(z.location) + Vector((-.58, -.62, 1.22)), (.5, -.5, 0)
        bu(T, t, lt, b, 2.55, 6.4, -.3, z=.02, look=(-.6, -.4), wide=1.1, brow=.6, tilt=.05 * math.sin(3 * t), arms=(1.5, 1.4), blink=lt - 2.6)
        dolly(ease(u), (-.35, 1.65, .42), (.15, .35, 1.85), (-.15, 5, .42), (.05, 6, .72), lerp(27, 20, u), (-.03, .03))
        return {}
    return anim


def s_boxes(S, T):
    """Burghi's lunch: he opens a lunch box with a nut, out comes a table cloth that runs and runs over the hills to the horizon, and on it plates, pots, cakes, a whole wheel of cheese, screws in sauce; he ties his napkin."""
    P.air("dusk53", 1.9)
    h = meadow(-.03, 39, (.8, 34), (-20, 20), .14)
    for i in range(6):
        x = (-9, -6, -3.6, 3.9, 6.4, 9.4)[i]
        tree((x, 13 + 3 * (i % 3), 0), 1.2 + .2 * (i % 3), i)
    n, m = 7, 90
    CL = K.mesh("tcl", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("g_tcl", (.72, .50, .16), .9, bump=.4, bscale=40, col2=(.62, .20, .055), cscale=2.2), None)
    r = random.Random(5)
    IT = []
    for i in range(34):
        y, x = 5.9 + .62 * (i // 2), (-.42 if i % 2 else .42) + r.uniform(-.08, .08)
        E = K.empty("dsh", (0, 0, -30))
        plate(E, .95)
        k = i % 6
        if k == 0:
            s = steak(0, E, .75)
            s.location, s.rotation_euler = (0, 0, .09), (-PI / 2, 0, r.uniform(0, 6))
        elif k == 1:
            V.lathe("cke", [(0, .03), (.20, .03), (.20, .20), (0, .22)], K.pbr("g_cke", (.62, .36, .12), .8), E, n=40)
            for j in range(6):
                ball(RED(), E, (.14 * math.cos(PI * j / 3), .14 * math.sin(PI * j / 3), .23), .030)
        elif k == 2:
            V.lathe("bwl", [(0, .03), (.12, .03), (.21, .16), (.19, .16), (0, .13)], PETR(), E, n=40)
            for j in range(8):
                cyl(STEEL(), E, (.10 * math.cos(2.4 * j), .10 * math.sin(2.4 * j), .17), .045, .03, (r.uniform(-.6, .6), r.uniform(-.6, .6), 0), n=6)
        elif k == 3:
            V.lathe("chs", [(0, .03), (.21, .03), (.21, .15), (0, .15)], MUST(), E, n=40)
        elif k == 4:
            s = steak(1, E, .85)
            s.location, s.rotation_euler = (0, 0, .14), (PI / 2, .3, r.uniform(0, 6))
        else:
            for j in range(9):
                ball(K.pbr("g_grp", (.20, .30, .05), .3, coat=.6), E, (.09 * math.cos(2.4 * j) * (j > 0), .09 * math.sin(2.4 * j) * (j > 0), .08 + .05 * (j % 3)), .055)
        IT.append((E, x, y))
    b = burghi()
    LB = K.empty("lbx", (0, 0, 0))
    hb(RED(), LB, (0, 0, .14), (.36, .24, .14), bevel=.03)
    LD = K.empty("ldd", (0, -.24, .28), LB)
    hb(RED(), LD, (0, .24, .02), (.36, .24, .025), bevel=.015)
    hb(BRAS(), LB, (0, -.25, .24), (.05, .014, .04), bevel=.006)
    z = ziad()
    CT = Cat()
    keylight(1.3, (0, 1.6, 1.9))

    def anim(t, lt, u):
        op = ease(seg(u, .04, .12))
        L = lerp(.1, 24, seg(u, .12, .72) ** 1.5)
        X, Y = np.meshgrid(np.linspace(-.85, .85, n), 5.55 + L * np.linspace(0, 1, m))
        Z_ = h(X, Y) + .045 + .10 * np.sin(8 * (Y - 9 * t * .3)) * (Y > 5.55 + L - 1.6) * (u < .74)
        A.put(CL, np.stack([X, Y, Z_], -1).reshape(-1, 3))
        for E, x, y in IT:
            q = seg(5.55 + L, y + .3, y + 1.6)
            E.location = (x, y, float(h(x, y)) + .06 + .9 * (1 - q) * (q > 0) - 30 * (q <= 0))
            E.scale = (max(1e-3, min(1, 1.6 * q)),) * 3
        LB.location = (0, 5.2, .06)
        LD.rotation_euler.x = -2.1 * op
        bu(T, t, lt, b, -1.35, 4.95, .45 * (1 - ease(seg(u, .70, .80))), z=.02 + .03 * abs(math.sin(8 * t)), look=(.5, .1) if u < .72 else (0, 0), wide=1.35, brow=1.0, tilt=.05 * math.sin(3 * t), arms=(2.0 + .5 * op, 1.5 + .8 * (u > .72)), blink=lt - 2.0)
        z.location = (1.45, 5.3, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.4 + 1.0 * ease(seg(u, .3, .6)), pitch=-.05, brows=1.4, blink=lt - 2.4)
        CT.put(t, (.62, 5.05, .02), -.2, .95, (-.2, .6 if u < .5 else .2), 1.5, lt - 1.8, .9)
        dolly(ease(u), (.25, .85, 1.15), (-.10, .25, 2.55), (0, 6, .85), (0, 8, .95), lerp(25, 21, u), (.04, -.04))
        return {}
    return anim
