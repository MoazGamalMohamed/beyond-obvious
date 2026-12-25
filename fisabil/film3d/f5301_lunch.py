"""FILM 53, scene 1: a lunch nobody ordered.

Lines: 0 B meat on my head! and I ordered nothing! | 1 Z do not eat it! we do not know where it came from! | 2 B an excellent delivery service... and without a driver! | 3 Z no, this is an old case... a hundred and fifty years old! | 4 B meat comes down like rain? and I was not there?! | 5 Z I am the food inspector, you are the cook: we look for the kitchen! | 6 B which kitchen? is there one above the clouds? | 7 Z that is what we shall find out! give me the spoon and the loupe! | 8 B and the fork! do not forget the fork!"""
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
SOURCES = [(3, 3, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_drop)), dict(t0=w(1) - .3, f=live(s_stop)), dict(t0=w(2) - .3, f=live(s_scooter)), dict(t0=w(3) - .3, f=live(s_dust)),
            dict(t0=w(4) - .3, f=live(s_catch)), dict(t0=w(5) - .3, f=live(s_hats)), dict(t0=w(6) - .3, f=live(s_cloudk)), dict(t0=w(7) - .3, f=live(s_flap)),
            dict(t0=w(8) - .3, f=live(s_knight))]


def s_drop(S, T):
    """Straight in: an empty plate on a round table in a green meadow, Burghi behind it with a napkin and a sad face; a shadow grows on the cloth; plop: a chop on his head; it slides down over one eye and falls on the plate."""
    P.air("noon53", 1.6)
    meadow(-.03, 11)
    tree((4.6, 13, 0), 1.3, 1)
    tree((-6.2, 15, 0), 1.6, 2)
    b = P.burghi(cap=False, pillow=False)
    rtable((0, 4.35, 0), .62, .60)
    PL = plate(None, 1.05)
    PL.location = (0, 4.25, .605)
    NP = K.mesh("nap", [(-.16, 0, .05), (.16, 0, .05), (0, -.05, -.22)], [(0, 1, 2)], IVOR(), None, smooth=False)
    NP.modifiers.new("s", "SOLIDIFY").thickness = .014
    F_, L_ = fork(None, .46), ladle(None, .46)
    SK = steak(0, None, .95)
    PF = Puff(12, (.70, .62, .36), .45)
    keylight(1.35, (0, 1.6, 1.9))

    def anim(t, lt, u):
        h = seg(u, .16, .30)
        hit = max(0, u - .30)
        sq = math.exp(-26 * hit) * math.cos(55 * hit) * (hit > 0)
        sl = ease(seg(u, .56, .68))
        dn = seg(u, .68, .76)
        lk = (0, -.6) if u < .20 else (0, .8) if u < .31 else (0, .9) if u < .52 else (.0, .2) if u < .68 else (0, -.7)
        bu(T, t, lt, b, 0, 5.15, 0, z=.02 - .06 * abs(sq), look=lk, wide=1.0 + .75 * (hit > 0), brow=-.5 if u < .2 else 1.2, tilt=.06 * math.sin(3 * t) + .08 * sq, nod=-.05, arms=(1.35, 1.35), blink=lt - .4)
        for q, o in ((1, F_), (-1, L_)):
            o.location, o.rotation_euler = (q * .60, 4.72, .92 + .05 * abs(math.sin(5 * t)) * (u < .16) + .10 * (hit > 0) * abs(sq)), (0, q * .12, 0)
        NP.location, NP.rotation_euler = (0, 4.855, .92), (-.15, 0, .06 * math.sin(3 * t))
        top = Vector((0, 5.05, 1.70))
        if u < .30:
            SK.location, SK.rotation_euler = top + Vector((0, 0, 4.2 * (1 - h * h))), (-PI / 2, 0, 5 * (1 - h))
        else:
            a = top.lerp(Vector((.02, 4.72, 1.22)), sl)
            c = a.lerp(Vector((0, 4.25, .72)), dn ** 2)
            SK.location, SK.rotation_euler = c + Vector((0, 0, -.05 * sq + .06 * (dn >= 1) * abs(math.sin(26 * (u - .76))) * math.exp(-20 * max(0, u - .76)))), (lerp(-PI / 2, -.25, sl) if dn < 1 else -PI / 2 + .05, .25 * sl * (1 - dn), .1)
        SK.scale = (.95 * (1 + .22 * abs(sq)), .95 * (1 + .22 * abs(sq)), .95 * (1 - .15 * abs(sq)))
        PF.put(seg(u, .30, .44), (0, 5.0, 1.62), .8, .3)
        PL.location.z = .605 + .012 * math.sin(60 * u) * math.exp(-25 * max(0, u - .76)) * (u > .76)
        dolly(ease(u), (.0, .85, 1.75), (.10, 1.25, 1.45), (0, 5, 1.0), (0, 5, 1.08), lerp(22, 25, u), (-.03, .03))
        return {}
    return anim


def s_stop(S, T):
    """The fork with the chop goes to Burghi's mouth in slow motion; from the side a loupe as big as a pan slides between, the bite closes on glass: clink; Ziad holds the handle and shakes his head."""
    P.air("noon53", 1.6)
    meadow(-.03, 12)
    tree((-5.2, 13, 0), 1.4, 2)
    VN = Van(1.0)
    b = P.burghi(cap=False, pillow=False)
    z = ziad(hat=False)
    F_ = fork(None, .74)
    SK = steak(0, None, .72)
    G_ = glass(None, .95)
    DG = [ring(K.pbr("g_rng", (.82, .64, .24), .5, emit=(1, .75, .3), es=.5, alpha=.7), None, (0, 0, -30), .1, .012, (PI / 2, 0, 0)) for _ in range(3)]
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        VN.put((3.6, 10.5, .02), PI + .1, t, 0, 0, .3)
        k = ease(seg(u, .04, .30))
        bk = ease(seg(u, .60, .74))
        bu(T, t, lt, b, -.95, 4.9, .45, z=.02, look=(.7, -.1) if u < .34 else (.9, .3), wide=1.1 + .5 * (u > .34), brow=.6 + .6 * (u > .34), tilt=.05 * math.sin(3 * t) + .04 * math.sin(50 * u) * (.30 < u < .42), nod=.04, arms=(2.25, 1.3), blink=lt - 3.0)
        mouth = Vector((-.62, 4.36, 1.24))
        p = Vector((.05, 4.2, .85)).lerp(mouth + Vector((.12, .05, .0)), k).lerp(Vector((-.10, 4.25, .92)), bk)
        SK.location, SK.rotation_euler = p, (0, .25 * math.sin(2 * t), .3)
        d = p - Vector((-.42, 4.55, .72))
        F_.location, F_.rotation_euler = p + Vector((.06, -.02, -.34)), (0, -.15, .3)
        g = ease(seg(u, .20, .31))
        G_.location = Vector((2.2, 4.12, 1.75)).lerp(Vector((-.36, 4.12, 1.26)), g)
        G_.rotation_euler = (0, -1.05 + .02 * math.sin(3 * t), .25)
        hdl = G_.location + .95 * (Matrix.Rotation(G_.rotation_euler.y, 4, "Y") @ Vector((0, 0, -.72)))
        z.location = (lerp(2.6, 1.05, g), 4.85, .02 + .03 * abs(math.sin(10 * lt)) * (0 < g < 1))
        h2 = hdl - Vector(z.location)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (h2.x, h2.y, h2.z, -.3, .1), 1, yaw=.45 + .22 * math.sin(6 * t) * (.45 < u < .75), pitch=.02, brows=.6, blink=lt - 2.4)
        for i, o in enumerate(DG):
            e = seg(u, .30 + .05 * i, .42 + .05 * i)
            o.location = (-.36, 4.06, 1.26) if 0 < e < 1 else (0, 0, -30)
            o.scale = (2 + 3 * e, 2 + 3 * e, 1)
        dolly(ease(u), (.45, .55, 1.55), (-.15, 1.05, 1.40), (.15, 5, 1.22), (.10, 5, 1.20), lerp(24, 25, u), (.04, -.04))
        return {}
    return anim


def s_scooter(S, T):
    """A scooter rides through the meadow all by itself: a yellow box behind, on the saddle a chop with a small helmet and goggles; it stops, a stand folds out, a bell; Burghi signs a slip in the air and gives a coin to nobody."""
    P.air("yard53", 1.7)
    h = meadow(-.03, 13)
    for i, x in enumerate((-7, -3.6, 3.4, 6.6)):
        tree((x, 14 + 2 * (i % 2), 0), 1.2 + .2 * (i % 3), i)
    G_ = K.empty("sct", (0, 0, 0))
    y_, bk = VANY(), K.pbr("f_blk", (.030, .028, .020), .6)
    K.tube("sct", [(-.62, 0, .42), (-.30, 0, .46), (-.12, 0, .22), (.22, 0, .20), (.42, 0, .30)], .15, PETR(), G_, [1.1, 1.25, .8, .75, .7])
    K.tube("sct", [(.40, 0, .28), (.52, 0, .70), (.46, 0, 1.0)], .10, PETR(), G_, [1.5, 1.7, .9])
    K.tube("sct", [(.44, -.24, 1.05), (.46, 0, 1.02), (.44, .24, 1.05)], .026, bk, G_)
    ball(glow("f_hla", (1, .80, .44), 1.7), G_, (.60, 0, .86), (.05, .085, .085))
    hb(LEATHER(), G_, (-.30, 0, .64), (.26, .13, .055), bevel=.04)
    hb(y_, G_, (-.76, 0, .84), (.24, .24, .24), bevel=.04)
    hb(PETR(), G_, (-.76, -.245, .84), (.20, .006, .035), bevel=.003)
    WS = []
    for x in (-.52, .60):
        w = K.empty("scw", (x, 0, .17), G_)
        ring(bk, w, (0, 0, 0), .125, .05, (PI / 2, 0, 0))
        cyl(IVOR(), w, (0, 0, 0), .085, .06, (PI / 2, 0, 0), n=40)
        for i in range(3):
            ball(BRAS(), w, (.05 * math.cos(2.1 * i), -.035, .05 * math.sin(2.1 * i)), .014)
        WS.append(w)
    ST = K.tube("std", [(0, 0, 0), (.04, 0, -.24)], .018, STEEL(), G_)
    ST.location = (-.08, -.12, .22)
    SK = steak(0, G_, .95)
    SK.location, SK.rotation_euler = (-.24, -.02, .90), (0, -.1, .25)
    HL = V.lathe("hlm", [(.135, 0), (.13, .05), (.09, .11), (0, .13)], RED(), G_, n=50)
    HL.location = (-.24, -.02, 1.06)
    ey = Eyes(G_, (-.20, -.095, .97), .52, .10)
    b = P.burghi(cap=False, pillow=False)
    SLP = hb(L0.PAPR(), None, (0, 0, 0), (.13, .004, .17), bevel=.002)
    CN = cyl(BRAS(), None, (0, 0, -30), .055, .014, (PI / 2, 0, 0), n=40)
    PF = Puff(12, (.40, .40, .16), .5)
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        k = seg(u, .0, .42)
        e = 1 - (1 - k) ** 2.2
        x = lerp(-5.2, .10, e)
        G_.location = (x, 5.4, .02 + .05 * abs(math.sin(7 * lt)) * (1 - k))
        G_.rotation_euler = (0, .10 * math.sin(PI * seg(u, .34, .46)) - .04 * (k < .7), -.06)
        for w in WS:
            w.rotation_euler.y = x / .17
        ST.rotation_euler.y = lerp(1.4, 0, ease(seg(u, .43, .49)))
        ey.put((.9 if u < .45 else .8, .1), 1.0, lt - 2.2, .4)
        PF.put(seg(u, .36, .52), (.5, 5.2, .1), .8, .5)
        bu(T, t, lt, b, 1.95, 5.2, -.5, z=.02, look=(-.75, .1) if u < .72 else (-.4 + .5 * math.sin(5 * t), .5), wide=1.25, brow=1.0, tilt=.05 * math.sin(3 * t), arms=(1.4, 2.2 + .15 * math.sin(18 * t) * (.52 < u < .66)), blink=lt - 2.7)
        sp = ease(seg(u, .46, .54))
        SLP.location, SLP.rotation_euler = (1.42, 4.72, lerp(-.4, 1.02, sp)), (0, .1 * math.sin(3 * t), -.2)
        c = seg(u, .72, .96)
        CN.location = (lerp(1.30, .30, c), 4.75, 1.10 + 1.2 * math.sin(PI * c)) if 0 < c < 1 else (0, 0, -30)
        CN.rotation_euler = (PI / 2 + 20 * c, 0, 0)
        dolly(ease(u), (-.75, .55, 1.15), (.65, .85, 1.35), (.1, 6, .95), (.65, 6, .95), 24, (-.05, .04))
        return {}
    return anim


def s_dust(S, T):
    """Ziad drags a file as big as a door off a shelf: thump on the table, a cloud of dust; out of it climbs a spider with a little suitcase; the cover opens by itself, light comes out; Burghi has a nose of dust."""
    P.air("kitc53", 1.5)
    room(4, 8.35)
    r = random.Random(5)
    for k in range(3):
        hb(O.WOOD(1), None, (0, 8.0, 1.25 + .92 * k), (3.8, .30, .035), bevel=.01)
        x = -3.6
        while x < 3.5:
            w = r.uniform(.06, .14)
            q = r.uniform(.24, .36)
            hb(K.pbr("g_bk%d" % r.randrange(5), ((.34, .10, .035), (.045, .16, .13), (.56, .36, .07), (.16, .10, .05), (.26, .27, .10))[r.randrange(5)], .8), None, (x + w, 7.86, 1.285 + .92 * k + q), (w * .94, .18, q), (0, r.uniform(-.06, .06), 0), bevel=.012)
            x += 2 * w + .012
    hb(O.WOOD(1), None, (0, 5.0, .62), (1.55, .60, .045), bevel=.015)
    for x in (-1.4, 1.4):
        hb(O.WOOD(1), None, (x, 5.0, .30), (.06, .45, .30), bevel=.01)
    BK = K.empty("fil", (0, 0, 0))
    hb(L0.PAPR(), BK, (0, 0, .11), (.80, .46, .09), bevel=.01)
    hb(LEATHER(), BK, (0, 0, .012), (.86, .50, .014), bevel=.008)
    hb(LEATHER(), BK, (-.86, 0, .11), (.018, .50, .11), bevel=.012)
    CV = K.empty("cov", (-.86, 0, .21), BK)
    hb(LEATHER(), CV, (.86, 0, .010), (.86, .50, .014), bevel=.008)
    for q in (-1, 1):
        for p in (-1, 1):
            hb(BRAS(), CV, (.86 + q * .74, p * .38, .026), (.10, .10, .006), bevel=.004)
    c0 = steak(0, CV, .62)
    c0.location, c0.rotation_euler = (.86, 0, .05), (-PI / 2, 0, 0)
    LI = K.light("POINT", (.1, 4.8, 1.0), 0, (1, .70, .30), .25)
    SPD = K.empty("spi", (0, 0, 0))
    ball(INK(), SPD, (0, 0, .10), (.075, .085, .065))
    se = Eyes(SPD, (0, -.075, .13), .42, .10)
    LG = [K.tube("spl", [(0, 0, .08), (q * .13, .05 * k, .17), (q * .20, .07 * k, 0)], .008, INK(), SPD) for q in (-1, 1) for k in (-1.4, -.4, .5, 1.4)]
    SC = hb(LEATHER(), SPD, (.27, -.04, .055), (.075, .025, .05), bevel=.012)
    b, z = P.burghi(cap=False, pillow=False), ziad(hat=False)
    P1, P2 = Puff(20, (.60, .50, .30), .5, 2), Puff(16, (.60, .50, .30), .5, 3)
    DS = ball(K.pbr("g_dsn", (.56, .46, .27), .95, bump=1., bscale=30), None, (0, 0, -30), .08)
    keylight(1.3, (0, 1.6, 1.9))

    def anim(t, lt, u):
        f = ease(seg(u, .0, .14))
        BK.location = (.10, 4.90, .67 + 1.1 * (1 - f) + .04 * abs(math.sin(40 * (u - .14))) * math.exp(-30 * max(0, u - .14)) * (u > .14))
        BK.rotation_euler = (0, .35 * (1 - f), 0)
        op = ease(seg(u, .56, .74))
        CV.rotation_euler = (0, -2.75 * op, 0)
        LI.data.energy = 90 * op * (1 + .1 * math.sin(9 * t))
        P1.put(seg(u, .13, .46), (.1, 4.6, .78), 1.5, .9)
        P2.put(seg(u, .15, .52), (.1, 5.0, .85), 2.0, 1.4)
        w = seg(u, .26, .66)
        SPD.location, SPD.rotation_euler = (lerp(.3, 1.75, w), 4.36, lerp(.66, .66, w) + .02 * abs(math.sin(30 * w)) - 1.4 * seg(w, .92, 1) ** 2), (0, .06 * math.sin(30 * w), .3 * (w < .3))
        for i, o in enumerate(LG):
            o.rotation_euler.y = .18 * math.sin(40 * w + 1.6 * i) * (0 < w < 1)
        se.put((.7 if w > .3 else -.2, .2), .7, lt - 1.6, -.9)
        bu(T, t, lt, b, -1.75, 5.35, .4, z=.02, look=(.6, -.1), wide=1.2 + .3 * (u > .14), brow=.9, tilt=.05 * math.sin(3 * t), arms=(1.8, 1.7), blink=lt - 2.6)
        DS.location = b.matrix_basis @ Vector((0, -.36, 1.28)) if u > .2 else (0, 0, -30)
        z.location = (1.62, 5.75, .02)
        a = ease(seg(u, .50, .60))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.42, -.50, a), lerp(-.35, -.42, a), lerp(1.40 - .3 * f, 1.12, a), .1, .2), 1, yaw=-.45, pitch=.12, brows=.9, blink=lt - 2.0)
        dolly(ease(u), (-.35, .55, 2.05), (.35, .95, 1.75), (.05, 6, 1.10), (.05, 5.6, .98), lerp(22, 25, u), (.05, -.04))
        return {}
    return anim


def s_catch(S, T):
    """How it would have been: Burghi with a cooking pot as big as a bath runs left and right under a rain of chops and drum sticks, every one goes in; the last one is a carrot: he throws it out."""
    P.air("yard53", 1.7)
    h = yard(14, (4.6, 14), -.3, ((-5.4, 13.5, 1.3, 1),), ((-9, 2, 11.5),))
    b = P.burghi(cap=False, pillow=False)
    PT = K.empty("pot", (0, 0, 0))
    V.lathe("pot", [(0, 0), (.42, 0), (.46, .04), (.47, .50), (.50, .52), (.50, .55), (.45, .55), (.44, .06), (0, .05)], K.pbr("g_cop", (.62, .24, .070), .25, .85, coat=.4), PT, n=80)
    for q in (-1, 1):
        ring(BRAS(), PT, (q * .53, 0, .40), .080, .020, (PI / 2, 0, 0))
    IN = [steak(i % 2, PT, .55) for i in range(7)]
    n = 9
    XS = (-1.5, 1.1, -.4, 1.7, -1.8, .6, 1.8, -1.0, .3)
    FL = [steak((0, 1, 2)[i % 3], None, .95) for i in range(n - 1)]
    CR = K.empty("crt", (0, 0, 0))
    V.lathe("crt", [(0, -.34), (.035, -.26), (.085, .02), (.095, .16), (.05, .20), (0, .20)], K.pbr("g_car", (.86, .30, .03), .6, bump=.4, bscale=20), CR, n=36)
    for i in range(5):
        K.tube("crt", [(0, 0, .18), (.05 * math.cos(1.3 * i), .05 * math.sin(1.3 * i), .32), (.10 * math.cos(1.3 * i), .10 * math.sin(1.3 * i), .44)], .016, K.pbr("g_crg", (.10, .30, .05), .8), CR, [1, .8, .3])
    SH = Shower(26, 6, ((-8, 8), (8, 16)), (.4, .8), (3, 0, 1), 7, 4, h)
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        SH.put(lt + 2)
        q = min(n - 1e-6, u * n / .96)
        i, f = int(q), q % 1
        x0, x1 = XS[i - 1] if i else 0, XS[i]
        x = lerp(x0, x1, ease(min(1, f / .72)))
        v = (x1 - x0) * (f < .72)
        y = 5.2
        bu(T, t, lt, b, x, y, .10 * v, z=.02 + .05 * abs(math.sin(14 * t)), look=(.4 * v, .8), wide=1.35, brow=1.0, tilt=-.05 * v, arms=(2.55, 2.55), blink=lt - 1.9)
        PT.location, PT.rotation_euler = (x + .05 * v, y - .30, 1.92 + .05 * abs(math.sin(14 * t)) - .10 * math.exp(-10 * f) * (i > 0)), (.12, -.06 * v, 0)
        for j, o in enumerate(FL + [CR]):
            g = (q - j + .9) / 1.75
            if 0 < g < 1:
                o.location = (XS[j] + .3 * math.sin(3 * g + j) * (1 - g), y - .30, lerp(6.4, 2.25, g ** 1.3))
                o.rotation_euler = (3 * g + j, 5 * g, j)
            elif o is CR and g >= 1:
                w = seg(u, .965, 1.0)
                o.location, o.rotation_euler = (XS[j] + 1.6 * w, y - .5, 2.35 + 1.5 * w), (0, 6 * w, 0)
            else:
                o.location = (0, 0, -30)
        for j, o in enumerate(IN):
            o.location, o.rotation_euler = ((.24 * math.cos(2.4 * j), .22 * math.sin(2.4 * j), .50 + .02 * j) if j < q - .6 else (0, 0, -30)), (1.2 + .3 * j, .5 * j, j)
        dolly(ease(u), (.45, -.25, .95), (-.35, .10, 1.10), (.0, 6, 1.75), (.0, 6, 1.85), 22, (-.05, .05))
        return {}
    return anim


def s_hats(S, T):
    """Uniform! From above on two threads come down a cap and a tall cook's hat; they land on the wrong heads; a look; swish, they swap; an apron flies in and hits Burghi in the face, then sits. Behind them the van flashes its lamps."""
    P.air("noon53", 1.6)
    meadow(-.03, 15)
    tree((-6.4, 14, 0), 1.4, 1)
    VN = Van(1.25)
    b = burghi()
    z = ziad(hat=False)
    bh = bpy.data.objects["b_head"]
    TQ = [o for o in bpy.data.objects if o.name.startswith("tqe") and o.type == "EMPTY"][0]
    AP = [o for o in bpy.data.objects if o.name.startswith("apn")]
    CP = cap(None, (0, 0, 0), 1.0)
    base = TQ.matrix_basis.copy()
    TH = [K.tube("thr", [(0, 0, 0), (0, 0, 4)], .006, IVOR(), None) for _ in range(2)]
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        VN.put((.3, 8.4, .02), -.05, t, 0, 0, .5, .0)
        bu(T, t, lt, b, -.95, 5.0, .2, z=.02, look=(.0, .8) if u < .26 else (.8, .3) if u < .5 else (.3, 0), wide=1.25 + .3 * (.26 < u < .5), brow=.9, tilt=.05 * math.sin(3 * t), arms=(1.6, 1.7), blink=lt - 2.6)
        z.location = (.95, 5.0, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.30, -.19, .98, 1.05, .35) if u < .55 else (-.16, -.40, 1.08, -.4, .15), 1, yaw=-.25 * (.26 < u < .5) + .1 * (u > .5), pitch=-.12 * (u < .24), brows=1.0, blink=lt - 2.2)
        bpy.context.view_layer.update()
        d = ease(seg(u, .04, .24))
        sw = ease(seg(u, .42, .52))
        hb_ = (bh.matrix_world @ base).to_translation() if False else bh.matrix_world @ base.to_translation()
        hz = Vector(z.location) + Vector((0, .0, 1.745))
        up = Vector((0, 0, 2.6))
        arc = Vector((0, -.35 * math.sin(PI * sw), .75 * math.sin(PI * sw)))
        tq = (hz + Vector((0, -.02, .10)) + up * (1 - d)).lerp(hb_, sw) + arc
        cp = (hb_ + Vector((0, 0, .02)) + up * (1 - d)).lerp(hz, sw) + arc * 1.7
        TQ.matrix_world = Matrix.Translation(tq) @ Matrix.Rotation(.12 * math.sin(4 * t) * (1 - d) + .06 * d, 4, "Y") @ Matrix.Scale(lerp(.82, 1.12, sw), 4)
        CP.location, CP.rotation_euler, CP.scale = cp, (-.06, .10 * math.sin(4 * t) * (1 - d) + .05, 0), (lerp(1.30, .98, sw),) * 3
        for o, p in zip(TH, (tq + Vector((0, 0, .30)), cp + Vector((0, 0, .14)))):
            o.location = p if d < 1 else (0, 0, -30)
        a = seg(u, .56, .66)
        for o in AP:
            o.scale = (1, 1, 1) if a >= 1 else (1e-4,) * 3
        dolly(ease(u), (.25, .75, 1.45), (-.15, .95, 1.40), (0, 6, 1.35), (0, 6, 1.20), lerp(22, 25, u), (-.03, .03))
        return {}
    return anim


def s_cloudk(S, T):
    """Is there a kitchen above the clouds? Up there, on one fat cloud, stands a stove with three steaming pots, a chimney, a line with dish cloths, a chair; nobody is there; a pan turns a chop over by itself; it flies too far and drops through a hole in the cloud."""
    P.air("high53", 1.8)
    CL = [cloud(None, s, i) for i, s in enumerate((2.6, 1.5, 1.8, 1.2, 2.2, 1.4))]
    LO = ((0, 6.8, -.66), (-5.4, 13, -1.6), (5.6, 14, -.2), (-3.6, 9, -2.2), (2.5, 18, -2.8), (-8, 20, 1.2))
    CL[0].scale.z = 1.35
    ST = K.empty("stv", (0, 0, 0))
    hb(PETR(), ST, (0, 0, .42), (.72, .34, .40), bevel=.05)
    hb(K.pbr("f_blk", (.030, .028, .020), .6), ST, (0, 0, .84), (.78, .38, .030), bevel=.015)
    hb(K.pbr("g_ovn", (.05, .02, .008), .5, emit=(1, .42, .08), es=.9), ST, (.18, -.345, .40), (.26, .012, .16), bevel=.03)
    for i in range(4):
        ball(BRAS(), ST, (-.55 + .13 * i, -.36, .72), .030)
    K.tube("chm", [(.58, .10, .86), (.58, .10, 1.7), (.78, .10, 1.95)], .075, K.pbr("f_blk", (.030, .028, .020), .6), ST)
    PO = []
    for i, x in enumerate((-.52, -.08)):
        o = V.lathe("pt", [(0, 0), (.16, 0), (.17, .24), (.18, .25), (0, .24)], K.pbr("g_cop", (.62, .24, .070), .25, .85, coat=.4), ST, n=50)
        o.location = (x, 0, .87)
        l_ = V.lathe("pl", [(.18, 0), (.10, .05), (0, .06)], K.pbr("g_cop", (.62, .24, .070), .25, .85, coat=.4), ST, n=50)
        PO.append((l_, x, i))
    PN = K.empty("pan", (.38, -.10, .90), ST)
    V.lathe("pn", [(0, 0), (.20, 0), (.24, .06), (.225, .06), (.19, .015), (0, .015)], K.pbr("f_blk", (.030, .028, .020), .6), PN, n=50)
    K.tube("pn", [(.05, -.22, .05), (.12, -.55, .10)], .024, LEATHER(), PN)
    SK = steak(0, None, .70)
    SM = Puff(10, (.80, .76, .58), .35, 5)
    S2 = Puff(10, (.80, .76, .58), .35, 6)
    CH = K.empty("chr", (0, 0, 0))
    hb(O.WOOD(1), CH, (0, 0, .42), (.20, .20, .02), bevel=.01)
    hb(O.WOOD(1), CH, (0, .19, .74), (.20, .018, .16), bevel=.01)
    for x in (-.17, .17):
        for y in (-.17, .19):
            hb(O.WOOD(1), CH, (x, y, .21 if y < 0 else .42), (.018, .018, .21 if y < 0 else .42), bevel=.004)
    HT = toque(CH, .46, 1.0)
    HT.location = (0, 0, .50)
    for x in (-2.0, 1.9):
        K.tube("lin", [(x, 7.2, -.3), (x, 7.2, 1.75)], .030, O.WOOD(1), None)
    K.tube("lin", [(-2.0, 7.2, 1.7), (0, 7.2, 1.55), (1.9, 7.2, 1.7)], .008, IVOR(), None)
    CLO = [hb((MUST(), IVOR(), RED())[i], None, (-1.5 + .75 * i, 7.2, 1.36), (.22, .008, .20), bevel=.004) for i in range(3)]
    keylight(1.3, (0, 1.6, 2.4))

    def anim(t, lt, u):
        for i, (o, p) in enumerate(zip(CL, LO)):
            o.location = (p[0] + (.25 * t if i else 0) % 3, p[1], p[2] + .04 * math.sin(t + i))
        bz = .04 * math.sin(t)
        ST.location = (.10, 6.3, .02 + bz)
        CH.location, CH.rotation_euler = (-1.45, 6.0, .0 + bz), (0, 0, .4)
        for l_, x, i in PO:
            l_.location, l_.rotation_euler = (x, 0, 1.12 + .035 * abs(math.sin(13 * t + i))), (0, .08 * math.sin(13 * t + i), 0)
        for i, o in enumerate(CLO):
            o.rotation_euler = (.16 * math.sin(2.3 * t + i), 0, .06 * math.sin(3 * t + i))
        j = [seg(u, .14, .34), seg(u, .46, .95)]
        PN.rotation_euler.x = .30 * math.sin(PI * seg(u, .10, .18)) + .45 * math.sin(PI * seg(u, .42, .50))
        a = Vector((.48, 6.18, .98 + bz))
        if j[1] <= 0:
            SK.location, SK.rotation_euler = a + Vector((0, 0, .9 * math.sin(PI * j[0]))), (PI / 2 + 2 * PI * j[0], 0, 0)
        else:
            q = j[1]
            SK.location, SK.rotation_euler = a + Vector((1.45 * min(1, q * 1.5), -.9 * min(1, q * 1.5), 1.5 * math.sin(PI * min(1, q * 1.15)) - 4.2 * max(0, q - .55) ** 1.4 * 2)), (PI / 2 + 9 * q, 3 * q, 0)
        SM.put((.45 * t) % 1, (.88, 6.4, 2.0 + bz), .55, 2.)
        S2.put((.45 * t + .5) % 1, (.88, 6.4, 2.0 + bz), .55, 2.)
        dolly(ease(u), (-1.3, .25, 2.35), (.85, .55, 1.45), (.0, 6, .75), (.25, 6, .75), lerp(22, 24, u), (-.06, .05))
        return {}
    return anim


def s_flap(S, T):
    """The flap of the van opens: out fly spoon, loupe, ladle, a sieve, a rubber duck; Ziad catches them one after the other without looking; the duck lands on his cap: quack."""
    P.air("noon53", 1.65)
    meadow(-.03, 16)
    tree((6.4, 14, 0), 1.4, 2)
    tree((-6.8, 16, 0), 1.5, 1)
    VN = Van(1.45)
    z, b = ziad(), burghi()
    L_, G_ = ladle(None, .62), glass(None, .62)
    SV = K.empty("sve", (0, 0, 0))
    ring(BRAS(), SV, (0, 0, 0), .20, .018, (PI / 2, 0, 0))
    for i in range(7):
        w = math.sqrt(max(0, .04 - (.055 * (i - 3)) ** 2))
        K.tube("sv", [(-w, .02, .055 * (i - 3)), (0, .09, .055 * (i - 3)), (w, .02, .055 * (i - 3))], .004, STEEL(), SV)
        K.tube("sv", [(.055 * (i - 3), .02, -w), (.055 * (i - 3), .09, 0), (.055 * (i - 3), .02, w)], .004, STEEL(), SV)
    K.tube("sv", [(0, 0, -.20), (0, 0, -.52)], .020, LEATHER(), SV)
    DK = K.empty("dck", (0, 0, 0))
    ball(MUST(), DK, (0, 0, .09), (.15, .19, .11))
    ball(MUST(), DK, (0, -.12, .24), .095)
    hb(K.pbr("g_dbk", (.78, .24, .03), .4), DK, (0, -.225, .225), (.045, .05, .012), bevel=.008)
    K.tube("dk", [(0, .15, .12), (0, .24, .22)], .05, MUST(), DK, [1.2, .3])
    for q in (-1, 1):
        ball(INK(), DK, (q * .045, -.195, .275), .015)
    keylight(1.4, (0, 1.6, 1.9))
    OUT = Vector((-1.35, 7.0, 1.42))

    def anim(t, lt, u):
        VN.put((-.72, 7.8, .02), .0, t, 0, .02 * math.sin(20 * t) * (.08 < u < .75), .4, ease(seg(u, .02, .12)))
        z.location = (.85, 5.0, .02)
        g = [seg(u, .14 + .14 * i, .30 + .14 * i) for i in range(4)]
        A_ = Vector((.62, -.30, 1.22)) if g[2] < .9 else Vector((.60, -.34, 1.30))
        C_ = Vector((-.62, -.34, 1.26))
        l_ = ease(seg(u, .16, .27))
        r_ = ease(seg(u, .30, .41))
        zi(T, t, z, tuple(Vector((.30, -.19, .98)).lerp(A_, l_)) + (-.2, .1), tuple(Vector((-.30, -.19, .98)).lerp(C_, r_)) + (-.2, .1), 1, yaw=.04 * math.sin(2 * t), pitch=-.10 * (g[3] > .5), brows=.7 + .5 * (g[3] >= 1), blink=lt - 1.4)
        Z0 = Vector(z.location)
        for i, (o, e) in enumerate(((L_, Z0 + A_ + Vector((.0, -.05, .26))), (G_, Z0 + C_ + Vector((0, -.05, .34))), (SV, Z0 + A_ + Vector((.18, -.09, .30))), (DK, Z0 + Vector((0, -.02, 1.88))))):
            q = g[i]
            o.location = OUT.lerp(e, q) + Vector((0, 0, 1.1 * math.sin(PI * q))) if q > 0 else (0, 0, -30)
            o.rotation_euler = (0, 2 * PI * (1 - q) * (1 if i % 2 else -1) + (0, .1, .5, 0)[i], .3 * (i == 3))
            if i == 3 and q >= 1:
                s = math.exp(-9 * (u - .72) * 5) * math.cos(40 * (u - .72))
                o.scale = (1 + .2 * s, 1 + .2 * s, 1 - .3 * s)
        bu(T, t, lt, b, -.75, 4.75, .35, z=.02, look=(.5, .5), wide=1.2, brow=.9, tilt=.05 * math.sin(3 * t), arms=(1.5, 1.6), blink=lt - 2.4)
        dolly(ease(u), (.45, .65, 1.25), (-.10, .95, 1.50), (.05, 6, 1.28), (.10, 6, 1.28), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_knight(S, T):
    """The van drives off through the grass; it stops, comes back in reverse: on the grass lies a fork as long as a man; Burghi leans from the roof, picks it up like a lance, points it at the horizon, and off they go again."""
    P.air("dusk53", 1.8)
    h = meadow(-.03, 17, (.8, 34), (-20, 20))
    for i in range(6):
        tree((-9 + 3.4 * i, 17 + 2 * (i % 3), 0), 1.2 + .2 * (i % 3), i)
    VN = Van(1.25)
    b = burghi()
    F_ = fork(None, 1.75)
    PF = [Puff(12, (.46, .42, .18), .45, i) for i in range(3)]
    keylight(1.3, (0, 1.6, 1.9))

    def anim(t, lt, u):
        a, r_, c = ease(seg(u, 0, .26)), ease(seg(u, .32, .52)), seg(u, .74, 1.0) ** 1.6
        x = lerp(-.6, 3.4, a) - 3.6 * r_ + 8 * c
        VN.put((x, 6.4, .02), .0, t, x, .05 * (seg(u, .24, .34) * (1 - seg(u, .34, .40)) * 2) - .05 * (0 < c < .5), 1.4)
        rz = 1.72 + .02 * math.sin(21 * t)
        gr = ease(seg(u, .52, .60)) * (1 - ease(seg(u, .60, .68)))
        bu(T, t, lt, b, x + .35, 6.35, .55, z=rz - .10 * gr, look=(.7, -.1) if u < .3 else (-.3, -.8) if u < .62 else (.9, .1), wide=1.25, brow=1.0, tilt=.55 * gr * -1 + .05 * math.sin(3 * t), nod=.25 * gr, arms=(2.2 - 1.4 * gr, 1.7), blink=lt - 2.2)
        up = ease(seg(u, .58, .72))
        F_.location = Vector((-.1, 5.35, .10)).lerp(Vector((x + 1.15, 6.0, 2.62)), up)
        F_.rotation_euler = (lerp(PI / 2 - .1, 0, up), lerp(1.45, 1.05, up), lerp(.2, 0, up))
        for i, p in enumerate(PF):
            p.put((1.3 * t + i / 3) % 1 if (0 < a < 1 or 0 < c) else 0, (x - 1.4, 6.2, .1), .7, .6)
        dolly(ease(u), (.65, -.15, .55), (-.35, .25, 1.05), (.45, 6, 1.15), (.75, 6, 1.45), lerp(23, 21, u), (.05, -.05))
        return {}
    return anim
