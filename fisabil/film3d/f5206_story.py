"""FILM 52, scene 6: the first story.

Lines: 0 B I have a question: who lit it? I want his name! | 1 Z the famous story says: workers were drilling here! | 2 B and what did they want? | 3 Z they were looking for gas... and they found it! | 4 B congratulations to them! where is the problem? | 5 Z the ground fell in under them... and the gas ran away! | 6 B so they called the fire brigade? | 7 Z no! they lit it! they said: it will be over in a few weeks! | 8 B weeks?! these are the longest weeks in history!"""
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
    from firehole import Blaze, Camel, Engine, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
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
SOURCES = [(1, 1, "Popular Science"), (3, 3, "Popular Science"), (5, 5, "National Geographic"), (7, 7, "Popular Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lineup)), dict(t0=w(1) - .3, f=live(s_reel)), dict(t0=w(2) - .3, f=live(s_finds)), dict(t0=w(3) - .3, f=live(s_genie)),
            dict(t0=w(4) - .3, f=live(s_cake)), dict(t0=w(5) - .3, f=live(s_sinks)), dict(t0=w(6) - .3, f=live(s_plug)), dict(t0=w(7) - .3, f=live(s_match)),
            dict(t0=w(8) - .3, f=live(s_wait))]


def _worker(i=0, s=.86):
    """A driller: a mustard or olive helmet, dust on the trousers."""
    f = person(("mason", "sailor", "captain", "clerk1")[i % 4] if i % 4 != 2 else "mason", i % 2 == 0, False, s)
    V.lathe("wkh", [(.30, .24), (.262, .26), (.255, .34), (.20, .44), (.08, .485), (0, .49)], (MUST(), OLIV(), S0.TOM())[i % 3], f.H, n=60)
    return f


def s_lineup(S, T):
    """A wall with height lines; before it stand the suspects: a match, a candle, a sun the size of a football, a toaster; each blinks into the lamp; Burghi marches past with a notebook and stops before the candle: it goes out from fright."""
    P.air("offi51", 1.55)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 7.4, 2.4), (8, .08, 2.6), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    for i in range(9):
        hb(LEATHER(), None, (0, 7.31, .35 + .28 * i), (3.9 if i % 2 else 4.4, .006, .010 if i % 2 else .018), bevel=0)
    MT = K.empty("mch", (0, 0, 0))
    hb(O.WOOD(2), MT, (0, 0, .62), (.075, .075, .62), bevel=.015)
    ball(S0.TOM(), MT, (0, 0, 1.33), (.135, .135, .19))
    e0 = Eyes(MT, (0, -.10, .95), .72, .080)
    CD = K.empty("cnd", (0, 0, 0))
    V.lathe("cnd", [(0, 0), (.21, 0), (.20, .70), (.16, .74), (0, .70)], IVOR(), CD, n=50)
    K.tube("cnd", [(-.19, -.05, .70), (-.215, -.06, .55), (-.21, -.06, .44)], .035, IVOR(), CD, [.8, 1, 1.2])
    e1 = Eyes(CD, (0, -.20, .46), .85, .088)
    cf = Flames([(0, 0, 0, .32)], 3, CD)
    SU = K.empty("sun", (0, 0, 0))
    ball(FM(2), SU, (0, 0, .40), .30)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cone", "sry", FM(1), SU, loc=(.40 * math.cos(a), .02, .40 + .40 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.065, radius2=.004, depth=.16, vertices=16)
    e2 = Eyes(SU, (0, -.28, .45), .92, .09)
    TO = K.empty("tst", (0, 0, 0))
    hb(STEEL(), TO, (0, 0, .27), (.33, .19, .23), bevel=.09)
    e3 = Eyes(TO, (0, -.20, .32), .82, .09)
    TS = [hb(K.pbr("f_tos", (.46, .24, .070), .9, bump=.8, bscale=20), TO, (0, -.06 + .12 * j, .46), (.19, .025, .15), bevel=.03) for j in range(2)]
    b = burghi()
    BK = K.empty("nbk", (0, 0, 0))
    hb(LEATHER(), BK, (0, 0, 0), (.13, .018, .17), bevel=.01)
    hb(IVOR(), BK, (0, -.012, 0), (.115, .016, .155), bevel=0)
    LP = K.light("SPOT", (-1.2, 2.0, 4.6), 950, (1, .86, .56), .15, (.8, 7, .8), None, 56, .4)
    sm = K.pbr("f_smk", (.34, .28, .17), .95, alpha=.55)
    SM = [(ball(sm, None, (0, 0, -30), .05), i / 8) for i in range(8)]
    keylight(1.35, (0, 2.0, 1.7))
    X = (-1.75, -.35, .95, 2.35)

    def anim(t, lt, u):
        LP.data.energy = 950
        b1 = seg(u, .0, .60)
        bx = lerp(-3.1, .30, ease(b1))
        out = u > .68
        st = abs(math.sin(9 * t)) * (0 < b1 < 1)
        for E, i in ((MT, 0), (CD, 1), (SU, 2), (TO, 3)):
            n = math.exp(-((bx - X[i]) / .8) ** 2)
            E.location = (X[i], 6.75, .015 + .012 * abs(math.sin(20 * t)) * n)
            E.rotation_euler = (0, .03 * math.sin(3 * t + i) + .012 * math.sin(41 * t) * n, 0)
        for e, i in ((e0, 0), (e1, 1), (e2, 2), (e3, 3)):
            e.put((max(-1, min(1, .8 * (bx - X[i]))), .1), 1.25 + .4 * (i == 1 and u > .6), lt - .9 - .45 * i, .6)
        cf.put(t, 0. if out else 1 - .5 * seg(u, .60, .68), 0, (0, 0, .73))
        for o, f in SM:
            q = (.8 * t + f) % 1
            o.location = (X[1] + .08 * math.sin(7 * q + 3 * f), 6.7, .85 + .8 * q) if out else (0, 0, -30)
            o.scale = (.025 + .06 * q,) * 3
        for j, o in enumerate(TS):
            o.location.z = .46 + .75 * math.sin(PI * seg(u, .74 + .03 * j, .92 + .03 * j))
        bu(T, t, lt, b, bx, 5.6, .55 + .3 * seg(u, .55, .65), z=.02 + .06 * st, look=(.2, .3), wide=1.1, brow=-.5, tilt=.06 * math.sin(9 * t) * (b1 < 1) + .10 * seg(u, .6, .66), arms=(2.05, 1.9), blink=lt - 2.8)
        BK.location, BK.rotation_euler = (bx + .56, 5.32, 1.18 + .06 * st), (-.3, 0, .35)
        dolly(ease(u), (-1.05, .35, 1.45), (.35, .65, 1.45), (-.55, 6, 1.10), (.35, 6, 1.08), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def _ghost(i, m, s=1.):
    """A cut-out worker for the old film: shadow with a helmet and a spade."""
    E = K.empty("gho", (0, 0, 0))
    E.scale = (s,) * 3
    P_ = [(-.10, 0), (-.03, 0), (-.02, .34), (.03, .34), (.05, 0), (.13, 0), (.12, .38), (.16, .72), (.10, .80), (.11, .90), (.15, .93), (.06, 1.05), (-.05, 1.05), (-.14, .93), (-.09, .90), (-.08, .80), (-.15, .72), (-.13, .38)]
    K.mesh("gho", [(x, 0, z_) for x, z_ in P_], [tuple(range(len(P_)))], m, E, smooth=False)
    A_ = K.empty("gha", (.10, -.005, .70), E)
    K.mesh("gho", [(0, 0, -.03), (.30, 0, -.03), (.30, 0, .03), (0, 0, .03)], [(0, 1, 2, 3)], m, A_, smooth=False)
    K.mesh("gho", [(.26, 0, -.52), (.29, 0, -.52), (.29, 0, .28), (.26, 0, .28)], [(0, 1, 2, 3)], m, A_, smooth=False)
    K.mesh("gho", [(.18, 0, -.74), (.37, 0, -.74), (.36, 0, -.52), (.19, 0, -.52)], [(0, 1, 2, 3)], m, A_, smooth=False)
    return E, A_


def s_reel(S, T):
    """The station turned into a cinema: Ziad turns the crank of an old projector; a dusty beam; on a bed sheet the shadows of small workers dig, a tower stands, a drill goes up and down; scratches run over the picture; Burghi eats popcorn."""
    P.air("film52", .85)
    hb(K.pbr("f_drk2", (.085, .060, .028), .95), None, (0, 8.6, 2.4), (9, .08, 3.2), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    sc = K.pbr("f_scr", (.74, .60, .34), .95, emit=(1, .78, .40), es=.36)
    n, m = 50, 24
    X, Z_ = np.meshgrid(np.linspace(-2.15, 2.15, n), np.linspace(0, 1, m))
    SH = K.mesh("sht", np.zeros((n * m, 3)), OK.grid(n, m), sc, None)
    K.tube("rop", [(-2.9, 7.6, 3.35), (.6, 7.6, 3.18), (4.0, 7.6, 3.35)], .015, LEATHER(), None)
    bk = K.pbr("f_shw", (.075, .040, .016), 1.)
    W_ = [_ghost(i, bk, .74 + .08 * (i % 2)) for i in range(4)]
    RG, DR = rig((.95, 7.36, .80), .60)
    for o in bpy.data.objects:
        q = o
        while q is not None and q is not RG:
            q = q.parent
        if q is RG and o.type in ("MESH", "CURVE"):
            o.data.materials.clear()
            o.data.materials.append(bk)
    RG.scale = (.60, .012, .60)
    hb(bk, None, (.6, 7.40, .74), (2.1, .004, .075), bevel=0)
    SCR = [hb(bk, None, (0, 0, -30), (.004, .002, 1.05), bevel=0) for _ in range(4)] + [ball(bk, None, (0, 0, -30), (.03, .004, .02)) for _ in range(6)]
    PJ = K.empty("prj", (-2.35, 4.7, 0))
    hb(LEATHER(), PJ, (0, 0, 1.12), (.17, .30, .20), bevel=.03)
    for i in range(3):
        a = 2.1 * i
        K.tube("prj", [(0, 0, .95), (.32 * math.cos(a), .32 * math.sin(a), 0)], .025, O.WOOD(1), PJ)
    RL_ = [K.empty("rel", (0, .20 - .44 * j, 1.62), PJ) for j in range(2)]
    for E in RL_:
        ring(BRAS(), E, (0, 0, 0), .24, .022, (0, PI / 2, 0))
        for i in range(3):
            a = PI * i / 3
            K.tube("rel", [(0, -.23 * math.cos(a), -.23 * math.sin(a)), (0, .23 * math.cos(a), .23 * math.sin(a))], .015, BRAS(), E)
        cyl(INK(), E, (0, 0, 0), .13, .05, (0, PI / 2, 0), n=40)
    CR = K.empty("crk", (.20, -.08, 1.12), PJ)
    K.tube("crk", [(0, 0, 0), (.06, 0, 0), (.06, 0, .20), (.16, 0, .20)], .018, STEEL(), CR)
    BM = K.mesh("bem", [(-2.25, 5.05, 1.20), (-1.55, 7.45, .75), (2.75, 7.45, .75), (2.75, 7.45, 3.05), (-1.55, 7.45, 3.05)], [(0, 1, 4), (0, 3, 2), (0, 4, 3), (0, 2, 1)], K.pbr("f_bem", (1, .84, .5), 1., emit=(1, .80, .42), es=.10, alpha=.045), None, smooth=False)
    BM.visible_shadow = False
    z, b = B0.ziad(), burghi()
    PC = K.empty("pop", (0, 0, 0))
    V.lathe("pop", [(0, 0), (.13, 0), (.18, .28), (.16, .28), (0, .24)], S0.TOM(), PC, n=40)
    CN = [ball(IVOR(), PC, (.07 * math.cos(2.4 * i), .07 * math.sin(2.4 * i), .28 + .02 * (i % 3)), .038) for i in range(12)]
    del CN
    PP = [(ball(IVOR(), None, (0, 0, -30), .035), i) for i in range(5)]
    K.light("AREA", (.6, 6.6, 1.9), 95, (1, .78, .42), 2.4, (0, 4.5, .9))
    keylight(.8, (0, 2.0, 1.7))

    def anim(t, lt, u):
        fl = 1 + .05 * math.sin(37 * t) + .04 * math.sin(23 * t)
        for nd in sc.node_tree.nodes:
            if "Emission Strength" in nd.inputs:
                nd.inputs["Emission Strength"].default_value = .36 * fl
        A.put(SH, np.stack([.6 + X, 7.50 + .04 * np.sin(2.3 * X + 1.1 * t) * (1 - Z_ * .5), .55 + 2.62 * Z_ - .10 * (1 - (X / 2.15) ** 2) * Z_], -1).reshape(-1, 3))
        jt = .008 * math.sin(31 * t)
        for i, (E, A_) in enumerate(W_):
            E.location = (-1.1 + .52 * i + .05 * (i > 2), 7.34 - .01 * i, .80 + jt + .02 * abs(math.sin(5 * t + i)))
            A_.rotation_euler = (0, .55 + .45 * math.sin(5 * t + 1.3 * i), 0)
        RG.location.z = .80 + jt
        DR.location.z = .22 * math.sin(6 * t)
        k = int(12 * t)
        for i, o in enumerate(SCR):
            r_ = random.Random(31 * k + i)
            o.location = (r_.uniform(-1.4, 2.6), 7.33, 1.85 if i < 4 else r_.uniform(.9, 2.9)) if r_.random() < .55 else (0, 0, -30)
        for E in RL_:
            E.rotation_euler = (-6 * t, 0, 0)
        w = 8 * t
        CR.rotation_euler = (w, 0, 0)
        z.location, z.rotation_euler = (-1.62, 4.75, .02), (0, 0, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.18 - .10 * math.sin(w), 1.12 + .14 * math.cos(w), -.2, .2), 1, yaw=.35 * math.sin(.9 * t) + .1, tilt=.03 * math.sin(3 * t), brows=1.0, blink=lt - 2.1)
        bu(T, t, lt, b, 2.35, 4.7, -.45, z=.02, look=(-.6, .4), wide=1.4, brow=1.0, tilt=.05 * math.sin(2 * t), arms=(1.8, 1.85), blink=lt - 1.6)
        PC.location, PC.rotation_euler = (1.86, 4.42, .98), (0, .08 * math.sin(3 * t), 0)
        for o, i in PP:
            e = (1.1 * t + i / 5) % 1
            o.location = Vector((1.86, 4.42, 1.28)).lerp(Vector((2.24, 4.44, 1.24)), e) + Vector((0, 0, 1.0 * e * (1 - e)))
        dolly(ease(u), (.25, .25, 1.70), (.45, 1.15, 1.70), (.10, 6, 1.45), (.40, 6, 1.62), lerp(23, 25, u), (.04, -.04))
        return {}
    return anim


def s_finds(S, T):
    """Three workers dig like mad, only the spades and the helmets are seen; over the edge fly: a boot, a teapot, a wheel, a bathtub duck, a trombone; at last a mole in his nightcap comes up, hands them their boot back and is cross."""
    P.air("gold52", 1.65)
    dunes(0, 61, (5.8, 34), (-18, 18), .14)
    pt = K.pbr("f_unf", (.30, .18, .075), .95, bump=.9, bscale=8)
    hb(DUNE(), None, (0, 2.0, -.10), (9, 2.6, .10), bevel=0)
    hb(pt, None, (0, 5.55, -1.0), (2.3, .06, 1.0), bevel=0)
    for x in (-5.6, 5.6):
        hb(DUNE(), None, (x, 5.2, -.10), (3.4, .6, .10), bevel=0)
    F_ = [_worker(i) for i in range(3)]
    SP_ = []
    for i in range(3):
        E = K.empty("spd", (0, 0, 0))
        cyl(O.WOOD(2), E, (0, 0, .35), .022, 1.0, n=14)
        hb(STEEL(), E, (0, 0, -.28), (.12, .015, .17), bevel=.03)
        SP_.append(E)
    IT = [K.empty("itm", (0, 0, 0)) for _ in range(5)]
    K.tube("itm", [(0, 0, .24), (0, 0, 0), (.02, -.03, -.12), (.18, -.03, -.14)], .085, LEATHER(), IT[0], [1.1, 1, 1.15, .85])
    V.lathe("itm", [(0, -.12), (.14, -.10), (.19, .02), (.12, .12), (0, .14)], S0.TOM(), IT[1], n=40)
    K.tube("itm", [(.16, 0, -.02), (.26, 0, .02), (.32, 0, .12)], .028, S0.TOM(), IT[1])
    K.tube("itm", [(-.15, 0, .07), (-.28, 0, .07), (-.27, 0, -.06), (-.15, 0, -.07)], .020, S0.TOM(), IT[1])
    ring(LEATHER(), IT[2], (0, 0, 0), .24, .035, (PI / 2, 0, 0))
    for i in range(4):
        a = PI * i / 4
        K.tube("itm", [(-.23 * math.cos(a), 0, -.23 * math.sin(a)), (.23 * math.cos(a), 0, .23 * math.sin(a))], .014, O.WOOD(2), IT[2])
    ball(BRAS(), IT[3], (0, 0, 0), (.20, .13, .12))
    ball(BRAS(), IT[3], (-.15, 0, .16), .09)
    ball(LAVA(), IT[3], (-.25, 0, .15), (.05, .035, .016))
    K.tube("itm", [(-.30, 0, .05), (.28, 0, .05), (.34, 0, 0), (.28, 0, -.05), (-.22, 0, -.05)], .016, BRAS(), IT[4])
    o = V.lathe("itm", [(.018, 0), (.03, .10), (.13, .20), (.125, .20), (.02, .10)], BRAS(), IT[4], n=36)
    o.location, o.rotation_euler = (-.30, 0, .05), (0, -PI / 2, 0)
    MO = K.empty("mol", (0, 0, 0))
    mm = K.pbr("f_mol", (.105, .062, .032), .9, bump=1.2, bscale=60)
    V.lathe("mol", [(0, -.4), (.28, -.4), (.30, 0), (.25, .28), (.14, .42), (0, .45)], mm, MO, n=60)
    ball(LAVA(), MO, (0, -.31, .20), (.055, .055, .045))
    me = Eyes(MO, (0, -.235, .30), .60, .085, lid=mm)
    K.tube("mol", [(0, 0, .40), (.05, 0, .52), (.17, 0, .56), (.26, 0, .44)], .14, S0.TOM(), MO, [1.1, .8, .45, .15])
    ball(IVOR(), MO, (.27, 0, .41), .05)
    MA = [K.tube("mla", [(0, 0, 0)] * 3, .055, mm, MO, [1.1, .9, 1.2]) for _ in range(2)]
    DS = Splash(60, 5, pt)
    b = burghi()
    keylight(1.4, (0, 1.9, 1.7))

    def anim(t, lt, u):
        ml = ease(seg(u, .66, .74))
        dg = 1 - seg(u, .66, .70)
        for i, (f, E) in enumerate(zip(F_, SP_)):
            w = 9 * t + 2.1 * i
            s = math.sin(w) * dg
            f.R.location = (-1.35 + 1.05 * i - (.45 if i == 2 else 0) * ml, 5.05, -.78 + .06 * s + .10 * ml)
            f.pose(t, look=(.4 * (1 - i) * ml, .2 * ml), wide=.8 + .5 * ml, brow=.8, yaw=.5 * (1 - i) * ml, lean=.10 * s, tilt=.05 * s, blink=lt - 1.5 - .4 * i, a=(.34, -.30, 1.00 + .28 * s), b=(-.10, -.34, .90 + .24 * s))
            E.location = (f.R.location.x + .12, 4.72, .10 + .32 * s)
            E.rotation_euler = (0, .5 + .9 * s, .2)
        for i, E in enumerate(IT):
            a = .05 + .11 * i
            q = seg(u, a, a + .30)
            back = i == 0 and u > .74
            if back:
                E.location, E.rotation_euler = (1.05, 4.72, .80 + .02 * math.sin(6 * t)), (0, .1, 0)
            else:
                E.location = (-.9 + .45 * i + (1.9 - .8 * i) * q * (1 if i % 2 else -1), 5.0 - .9 * q, -.2 + 4.6 * q - 4.6 * q * q) if 0 < q < 1 else (0, 0, -30)
                E.rotation_euler = (5 * q, 8 * q, 3 * q)
        e = (2.86 * t) % 1
        DS.put((-1.2 + 1.0 * (int(2.86 * t) % 3), 5.0, .0), (.5 * (-1) ** int(2.86 * t), -.6, 3.4), e if dg > .3 else 1.5, .06, 3.2, .35)
        MO.location = (1.35, 4.85, lerp(-.9, .22, ml))
        MO.rotation_euler = (0, .05 * math.sin(14 * t) * (u > .8), -.35)
        me.put((-.6, .1), .7, lt - 3.2, -1.3)
        A.pts(MA[0], [(-.24, -.10, .10), (-.36, -.20, .25), (-.30, -.26, .52)])
        A.pts(MA[1], [(.24, -.10, .10), (.34, -.18, .0), (.26, -.26, -.05)])
        bu(T, t, lt, b, 2.95, 5.2, -.55, z=.02, look=(-.7, -.2), wide=1.35, brow=1.0, tilt=.05 * math.sin(3 * t), arms=(1.7, 1.95), blink=lt - 1.3)
        dolly(ease(u), (-.65, .35, 1.65), (.45, .75, 1.45), (-.15, 6, .95), (.35, 6, .80), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_genie(S, T):
    """The drill touches something: a hiss; out of the hole rises a green giant like out of a lamp, polite, folds his arms, bows; the workers throw their helmets in the air and dance in a ring round the tower."""
    P.air("gold52", 1.65)
    dunes(0, 62, (1.2, 34), (-18, 18), .14)
    RG, DR = rig((-.95, 7.2, 0), .92)
    gm = K.pbr("f_gen", (.28, .40, .09), .25, emit=(.40, .58, .09), es=.22, coat=.6, alpha=.62)
    n, m = 44, 34
    a_, v_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    GB = K.mesh("gen", np.zeros((n * m, 3)), OK.grid(n, m), gm, None)
    HD = K.empty("ghd", (0, 0, 0))
    ball(gm, HD, (0, 0, 0), (.36, .32, .38))
    ge = Eyes(HD, (0, -.29, .06), 1.05, .10)
    K.tube("gmu", [(-.17, -.30, -.10), (-.07, -.345, -.06), (0, -.35, -.09), (.07, -.345, -.06), (.17, -.30, -.10)], .022, INK(), HD, [.3, 1, .7, 1, .3])
    K.tube("gtf", [(0, 0, .34), (.03, 0, .52), (.16, 0, .58), (.20, 0, .46)], .07, gm, HD, [1.1, .9, .6, .2])
    AR = [K.tube("gar", [(0, 0, 0)] * 4, .10, gm, None, [1.2, 1, .85, .95]) for _ in range(2)]
    F_ = [_worker(i, .72) for i in range(5)]
    HL = [V.lathe("wkh", [(.22, 0), (.19, .02), (.185, .08), (.145, .15), (.06, .19), (0, .195)], (MUST(), OLIV(), S0.TOM())[i % 3], None, n=40) for i in range(5)]
    keylight(1.4, (0, 1.9, 1.8))

    def anim(t, lt, u):
        up = ease(seg(u, .16, .46))
        dr = u < .18
        DR.location.z = -.25 + .30 * math.sin(9 * t) * dr
        RG.location.x = -.95 + .02 * math.sin(41 * t) * seg(u, .08, .16) * (1 - seg(u, .2, .3))
        bw = ease(seg(u, .60, .72)) * (1 - ease(seg(u, .82, .92)))
        zt = lerp(.2, 2.35, up)
        x0, y0 = -.95, 6.9
        w = .16 * np.sin(4.5 * v_ - 3 * t) * (1 - v_ * .7)
        r = (.05 + .52 * np.sin(PI * np.clip(v_, 0, 1) * .62) ** 2.2) * up + .012
        A.put(GB, np.stack([x0 + (1.75 * v_ ** 1.6) * up + w + r * np.cos(a_), y0 - .9 * v_ * up + .8 * r * np.sin(a_) - .5 * bw * v_ ** 2, zt * v_ - .35 * bw * v_ ** 3], -1).reshape(-1, 3))
        hx = x0 + 1.75 * up
        HD.location = (hx, y0 - .95 * up - .75 * bw, zt + .30 - .62 * bw) if up > .05 else (0, 0, -30)
        HD.rotation_euler, HD.scale = (.55 * bw, .04 * math.sin(2 * t), -.1), (max(.01, up),) * 3
        ge.put((-.1, -.4), 1.0, lt - 2.4 if bw < .5 else .05, .5)
        for j, o in enumerate(AR):
            q = -1 if j == 0 else 1
            sh = Vector((hx + q * .46, y0 - .95 - .5 * bw, zt - .30 - .35 * bw))
            A.pts(o, [sh, sh + Vector((q * .24, -.18, -.25)), sh + Vector((-q * .10, -.42, -.30 + .06 * j)), sh + Vector((-q * .62, -.44, -.26 + .06 * j))] if up > .8 else [(0, 0, -30 - .1 * i) for i in range(4)])
        d = seg(u, .36, .44)
        for i, f in enumerate(F_):
            a = 2 * PI * i / 5 + 1.6 * t * d + .5
            f.R.location = (-.95 + 1.55 * math.cos(a), 6.7 + 1.0 * math.sin(a), .02 + .16 * abs(math.sin(8 * t + i)) * d)
            f.R.rotation_euler = (0, 0, .5 * math.sin(a))
            up_ = 1.18 + .10 * math.sin(8 * t + i)
            f.pose(t, look=(.2, .6), wide=1.0, brow=1.0, yaw=.2 * math.sin(3 * t + i), tilt=.10 * math.sin(8 * t + i) * d, blink=lt - 1 - .5 * i, a=(.42, -.14, up_) if d > 0 else None, b=(-.42, -.14, up_) if d > 0 else None)
            e = (.55 * t + .21 * i) % 1
            HL[i].location = (f.R.location.x, f.R.location.y - .1, 1.35 + 2.6 * e * (1 - e) + .1) if d > 0 else (0, 0, -30)
            HL[i].rotation_euler = (2 * PI * e, 0, 5 * e)
        dolly(ease(u), (-1.15, .25, 1.25), (.15, -.15, 1.55), (-.55, 6.5, 1.35), (.05, 6.5, 1.62), lerp(23, 22, u), (-.05, .05))
        return {}
    return anim


def s_cake(S, T):
    """A party on the drilling floor: garlands, a table; Burghi brings a cake as high as a man with a burning candle; green bubbles float everywhere; Ziad dives through the air with a glass bowl and puts it over the candle; nobody breathes."""
    P.air("dusk51", 1.7)
    dunes(0, 63, (1.2, 34), (-18, 18), .14)
    rig((2.6, 9.6, 0), .95)
    cs = (S0.TOM(), MUST(), PETR(), OLIV())
    for k in range(2):
        for i in range(17):
            f = (i + .5) / 17
            x = -4.2 + 8.4 * f
            z_ = 2.95 - .45 * math.sin(PI * f * 2) ** 2 + .15 * k
            K.mesh("grl", [(x - .10, 7.4 + k, z_), (x + .10, 7.4 + k, z_), (x, 7.38 + k, z_ - .24)], [(0, 1, 2)], cs[(i + k) % 4], None, smooth=False)
    CK = K.empty("cak", (0, 0, 0))
    for i, (r, h_, z_) in enumerate(((.46, .30, 0), (.34, .26, .30), (.22, .22, .56))):
        V.lathe("cak", [(0, 0), (r, 0), (r + .01, h_ - .04), (r - .03, h_), (0, h_)], (K.pbr("f_ck", (.50, .27, .10), .8, bump=.6, bscale=30), IVOR(), MUST())[i], CK, n=70).location = (0, 0, z_)
        for j in range(14):
            a = 2 * PI * j / 14
            ball((IVOR(), S0.TOM(), LAVA())[i], CK, (r * math.cos(a), r * math.sin(a), z_ + h_ - .02), .045)
    cyl(IVOR(), CK, (0, 0, .87), .035, .22, n=24)
    CF = Flames([(0, 0, 0, .30)], 4, CK)
    PL = K.light("POINT", (0, -.1, 1.15), 45, (1, .60, .20), .05, None, CK)
    gm = K.pbr("f_gas", (.30, .44, .10), .2, emit=(.42, .62, .10), es=.30, coat=.6, alpha=.72)
    r = random.Random(4)
    BB = [(ball(gm, None, (0, 0, 0), .1), r.uniform(-3.2, 3.2), r.uniform(5.0, 8.0), r.uniform(.4, 2.8), r.uniform(.05, .13), r.uniform(0, 6)) for _ in range(34)]
    BW = V.lathe("bwl", [(.24, 0), (.26, .10), (.22, .26), (.10, .36), (0, .38)], K.pbr("f_jar", (.60, .66, .44), .05, coat=1., alpha=.22), None, n=60)
    z, b = B0.ziad(), burghi()
    keylight(1.35, (0, 1.9, 1.8))

    def anim(t, lt, u):
        w = ease(seg(u, .0, .36))
        cx = lerp(-3.2, -.15, w)
        CK.location = (cx, 5.35, .72 + .02 * abs(math.sin(9 * t)) * (w < 1))
        CK.rotation_euler = (0, .04 * math.sin(9 * t) * (w < 1), 0)
        cov = seg(u, .66, .70)
        CF.put(t, 1 - ease(seg(u, .72, .88)), 0, (0, 0, .98))
        PL.data.energy = 45 * (1 - ease(seg(u, .72, .88)))
        bu(T, t, lt, b, cx - .95, 5.55, .60, z=.02 + .05 * abs(math.sin(9 * t)) * (w < 1), look=(.6, .3 + .3 * (u > .6)), wide=1.3 + .4 * (u > .55), brow=1.1, tilt=.06 * math.sin(4 * t), arms=(1.75 + .8 * seg(u, .56, .62), 1.75), blink=lt - 2.6)
        for o, x, y, z_, s, f in BB:
            o.location = (x + .25 * math.sin(.9 * t + f), y, z_ + .18 * math.sin(1.3 * t + 2 * f))
            o.scale = (s * (1 + .06 * math.sin(4 * t + f)),) * 3
        d = seg(u, .44, .68)
        ln = ease(seg(u, .68, .76))
        if d < 1:
            z.location = (lerp(4.2, .95, d), 5.5, .35 + 1.9 * d * (1 - d) + .45 * d)
            z.rotation_euler = (0, -1.25 * math.sin(PI * min(1, d * 1.15) / 2), 0)
            zi(T, t, z, (.14, -.24, 1.72, -1.2, .2), (-.12, -.24, 1.76, -1.2, .2), 1, brows=1.4, blink=9)
            BW.location = (z.location.x - 1.55 * math.sin(-z.rotation_euler.y) * 1.1, 5.35, z.location.z + 1.0 * math.cos(z.rotation_euler.y) + .55) if d > 0 else (0, 0, -30)
        else:
            z.location = (.95, 5.45, lerp(.60, .02, ln))
            z.rotation_euler = (0, lerp(-1.1, 0, ln), 0)
            zi(T, t, z, (.30, -.24, 1.05, .6, .3), (lerp(-.12, -.62, ln), -.30, lerp(1.7, 1.50, ln), lerp(-1.2, .0, ln), .2), 1, yaw=-.3 * ln, pitch=-.05, brows=1.2, blink=9)
            BW.location = (cx, 5.35, lerp(1.95, 1.585, cov if u < .7 else 1))
        dolly(ease(u), (-1.05, .15, 1.55), (.15, .75, 1.55), (-.45, 6, 1.35), (.05, 6, 1.40), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_sinks(S, T):
    """The ground gives a crack like a biscuit, in a circle; slowly, with dignity, the floor sinks with the tower on it like a lift; the workers jump over the crack with their glasses of tea; the tower waves with its last bar; green comes up."""
    P.air("gold52", 1.65)
    PT = Pit((0, 9.0), 3.0, 2.2, K.pbr("f_unf", (.30, .18, .075), .95, bump=.9, bscale=8, col2=(.42, .24, .085), cscale=1.2), 26, lit=0)
    dk = K.pbr("f_crk", (.020, .014, .008), 1.)
    CL = K.empty("cap", (0, 9.0, 0))                                          # the floor that sinks, in eight pieces
    PC = []
    rs = random.Random(8)
    for i in range(9):
        a0, a1 = 2 * PI * i / 9, 2 * PI * (i + 1) / 9
        n = 7
        V3 = [(0, 0, 0)] + [((2.98 + .05 * math.sin(9 * a)) * math.cos(a), .95 * (2.98 + .05 * math.sin(9 * a)) * math.sin(a), 0) for a in np.linspace(a0, a1, n)]
        o = K.mesh("pie", V3, [tuple(range(n + 1))], DUNE(), CL, smooth=False)
        o.modifiers.new("s", "SOLIDIFY").thickness = -.28
        PC.append((o, .5 * (a0 + a1), rs.random()))
    CRK = [K.tube("crk", [(rr * math.cos(2 * PI * i / 9 + .10 * math.sin(5 * rr)), .95 * rr * math.sin(2 * PI * i / 9 + .10 * math.sin(5 * rr)), .012) for rr in (0, .8, 1.6, 2.4, 3.0)], .030, dk, CL) for i in range(9)]
    RG, DR = rig((0, 0, .02), .92, CL)
    AR = K.tube("arm", [(0, 0, 0)] * 3, .045, K.pbr("f_rig", (.19, .105, .050), .6, metal=.3, bump=.4, bscale=20), CL)
    HK = hb(IVOR(), CL, (0, 0, -30), (.16, .01, .11), bevel=.01)
    F_ = [_worker(i, .74) for i in range(3)]
    GL_ = [cyl(K.pbr("f_tea", (.50, .20, .030), .1, coat=1.), None, (0, 0, -30), .045, .11, n=24) for _ in range(3)]
    PF = Puffs(16, (.36, .46, .12), .5)
    DU = [(ball(K.pbr("f_dst", (.60, .46, .24), .95, alpha=.5), None, (0, 0, -30), .05), 2 * PI * i / 26, rs.random()) for i in range(26)]
    PT.o.location.z = -.015
    z = B0.ziad()
    keylight(1.4, (0, 1.9, 2.0))

    def anim(t, lt, u):
        cr = seg(u, .06, .22)
        q = seg(u, .24, .86) ** 1.5
        sh = .025 * math.sin(40 * t) * seg(u, .05, .15) * (1 - seg(u, .8, .9))
        CL.location = (sh, 9.0, -2.35 * q)
        CL.rotation_euler = (0, .05 * math.sin(2 * t) * q, 0)
        for o, a, p in PC:
            g = seg(u, .24 + .2 * p, .9)
            o.location = (.12 * cr * math.cos(a), .12 * cr * math.sin(a), -.25 * g * p)
            o.rotation_euler = (.18 * g * math.sin(a), -.18 * g * math.cos(a), 0)
        for i, o in enumerate(CRK):
            o.scale = (max(.001, cr),) * 3
        RG.rotation_euler = (0, .10 * math.sin(1.6 * t) * q, 0)
        wv = math.sin(6 * t)
        s_ = ease(seg(u, .36, .46))
        A.pts(AR, [(.10, -.1, 2.35), (.10 + .35 * s_, -.14, 2.45 + .15 * s_), (.10 + .62 * s_, -.16, 2.62 + .30 * s_ + .10 * wv * s_)])
        HK.location = (.80 + .06 * wv, -.18, 2.86 + .10 * wv) if s_ > .9 else (0, 0, -30)
        HK.rotation_euler = (0, .4 * wv, 0)
        for i, f in enumerate(F_):
            a = .16 + .07 * i
            j = seg(u, a, a + .20)
            sx = (-1, 1, 1)[i]
            st, en = Vector((sx * (.9 + .3 * i), 7.3, 0)), Vector((sx * (2.35 + .55 * i) - (1.55 if i == 2 else 0), 5.7 - .25 * i + .2, 0))
            p = st.lerp(en, j)
            f.R.location = (p.x, p.y, .02 + 1.1 * math.sin(PI * j) - (2.35 * q if j < .02 else 0))
            f.pose(t, look=(-.4 * sx, .0), wide=1.2, brow=1.2, yaw=-.4 * sx * (j == 1), lean=.10 * math.sin(PI * j), blink=lt - 1.6 - .3 * i, a=(.44, -.26, .92), b=(-.42, -.10, 1.15 if 0 < j < 1 else .80))
            M_ = f.R.location
            GL_[i].location = (M_.x + .33, M_.y - .21, M_.z + .74)
        PF.put(t, (.3, 8.2, -1.2), (.2, 0, 2.4), .34 * seg(u, .55, .8))
        for o, a, p in DU:
            e = seg(u, .22 + .35 * p, .50 + .40 * p)
            o.location = ((3.0 + .5 * e) * math.cos(a), 9 + (2.8 + .5 * e) * math.sin(a), .1 + .6 * e) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.05 + .13 * math.sin(PI * e),) * 3
        z.location = (-2.95, 4.9, .02)
        zi(T, t, z, (.44, -.34, 1.30, -.6, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.06, lean=.03, brows=1.2, blink=lt - 2.2)
        dolly(ease(u), (-.35, .15, 1.65), (.35, .55, 2.35), (-.10, 8, 1.25), (.05, 8, .35), lerp(23, 24, u), (.04, -.06))
        return {}
    return anim


def s_plug(S, T):
    """A yellow telephone box alone in the desert, big as a wardrobe; a worker dials; his finger is stuck in the hole; a second one pulls the cord out of the sand, looks at the end: nothing on it; a scorpion takes the call."""
    P.air("dusk51", 1.75)
    dunes(0, 64, (1.2, 34), (-18, 18), .14)
    BX = K.empty("box", (.85, 6.7, .02))
    hb(MUST(), BX, (0, .52, 1.10), (.60, .04, 1.10), bevel=.02)
    for x in (-.58, .58):
        for y in (-.5, .5):
            hb(MUST(), BX, (x, y, 1.10), (.05, .05, 1.10), bevel=.01)
        hb(K.pbr("f_jar", (.60, .66, .44), .05, coat=1., alpha=.16), BX, (x, 0, 1.25), (.010, .44, .85), bevel=0)
    hb(MUST(), BX, (0, 0, 2.26), (.70, .62, .07), bevel=.03)
    hb(S0.TOM(), BX, (0, 0, 2.40), (.52, .46, .08), bevel=.03)
    hb(MUST(), BX, (0, 0, .04), (.66, .58, .04), bevel=.01)
    PH = K.empty("pho", (.10, .40, 1.28), BX)
    hb(LEATHER(), PH, (0, 0, 0), (.24, .08, .30), bevel=.03)
    DI = K.empty("dia", (0, -.10, .03), PH)
    cyl(BRAS(), DI, (0, 0, 0), .16, .03, (PI / 2, 0, 0), n=60)
    for i in range(10):
        a = .5 + .56 * i
        cyl(INK(), DI, (.115 * math.cos(a), -.018, .115 * math.sin(a)), .024, .01, (PI / 2, 0, 0), n=20)
    f1, f2 = _worker(0, .86), _worker(1, .86)
    RC = K.empty("rcv", (0, 0, 0))
    K.tube("rcv", [(0, 0, -.14), (.05, 0, -.06), (.05, 0, .06), (0, 0, .14)], .030, INK(), RC)
    for q in (-1, 1):
        ball(INK(), RC, (-.02, 0, q * .14), (.040, .055, .055))
    CO = K.tube("cor", [(0, 0, 0)] * 10, .022, INK(), None)
    SC = K.empty("sco", (0, 0, 0))
    sm = K.pbr("f_scp", (.36, .16, .040), .4, coat=.7)
    ball(sm, SC, (0, 0, .10), (.16, .10, .075))
    K.tube("sco", [(.12, 0, .12), (.26, 0, .17), (.30, 0, .32), (.20, 0, .40)], .035, sm, SC, [1.2, 1, .8, .3])
    CW = [ball(sm, SC, (-.24, q * .13, .13), (.075, .045, .05)) for q in (-1, 1)]
    del CW
    for q in (-1, 1):
        K.tube("sco", [(-.10, q * .07, .10), (-.18, q * .13, .11), (-.24, q * .13, .13)], .020, sm, SC)
        for i in range(3):
            K.tube("sco", [(-.06 + .07 * i, q * .08, .10), (-.07 + .08 * i, q * .17, .13), (-.08 + .09 * i, q * .21, .005)], .012, sm, SC)
    se = Eyes(SC, (-.09, -.085, .16), .42, .070)
    b = burghi()
    keylight(1.35, (0, 1.9, 1.7))

    def anim(t, lt, u):
        dl = (t * 1.1) % 1
        DI.rotation_euler = (0, 2.2 * math.sin(PI * dl) * (u < .5) + .25 * math.sin(20 * t) * (u >= .5), 0)
        f1.R.location, f1.R.rotation_euler = (.55, 6.05, .10), (0, 0, .0)
        f1.pose(t, look=(.4, .1), wide=1.0, brow=1.0, yaw=.4, lean=.02 + .05 * math.sin(20 * t) * (u > .5), blink=lt - 1.9, a=(.44, .16, 1.22), b=(-.30, -.16, 1.24))
        RC.location, RC.rotation_euler = (.55 - .28, 5.88, 1.33), (0, 0, 0)
        pu = ease(seg(u, .24, .44))
        f2.R.location = (-1.35 - .45 * pu, 5.4, .02)
        f2.pose(t, look=(.3, -.2), wide=.9 + .5 * pu, brow=1.0, yaw=.3 * pu, lean=-.10 * math.sin(PI * seg(u, .24, .44)), blink=lt - 1.2, a=(.40, -.26, lerp(.60, 1.00, pu)), b=(-.12, -.32, lerp(.55, .92, pu)))
        en = Vector((f2.R.location.x + .34, 5.17, lerp(.52, .88, pu)))
        A.pts(CO, [en + Vector((.05, 0, -.18 - .02 * math.sin(4 * t))), en] + [en.lerp(Vector((.45, 6.3, .08)), i / 7) - Vector((0, 0, (.45 * pu) * math.sin(PI * i / 7) * (1 - .3 * i / 7))) for i in range(1, 8)] + [Vector((.72, 6.95, .9))])
        s = seg(u, .50, .72)
        SC.location = (lerp(3.8, 1.95, s), 5.0, .02 + .02 * abs(math.sin(22 * t)) * (0 < s < 1))
        se.put((-.5, .5), 1.2, lt - 2.9, .5)
        bu(T, t, lt, b, -2.85, 5.9, .55, z=.02, look=(.7, .1), wide=1.4, brow=1.1, tilt=.05 * math.sin(3 * t), arms=(2.1, 1.65), blink=lt - 2.2)
        dolly(ease(u), (-.55, .35, 1.35), (.25, .75, 1.35), (-.30, 6, 1.22), (.05, 6, 1.12), lerp(23, 25, u), (-.04, .05))
        return {}
    return anim


def s_match(S, T):
    """Slow as a feather: a match as tall as a tree turns end over end against the evening sky, one eye shut; it falls past us into the green breath of the hole; a dot; then the ring of the rim lights up tongue by tongue, left and right, until it closes."""
    P.air("dusk51", 1.6)
    PT = Pit((0, 11.0), 4.6, 2.4, None, 24, lit=420)
    r = random.Random(5)
    RM = []
    for i in range(120):
        a = 2 * PI * i / 120
        x, y, z_ = (float(v) for v in PT.f(np.float64(a), np.float64(.575)))
        RM.append((x, y, z_, r.uniform(.55, 1.0)))
    IN = PT.spots(170, 23, .4, (.5, 1.1))
    FL, F2 = Flames(RM, 24), Flames(IN, 25)
    AN = np.array([abs(((2 * PI * i / 120 - 1.5 * PI + PI) % (2 * PI)) - PI) / PI for i in range(120)])
    MT = K.empty("mch", (0, 0, 0))
    hb(O.WOOD(2), MT, (0, 0, -.15), (.055, .055, .62), bevel=.012)
    ball(S0.TOM(), MT, (0, 0, .55), (.10, .10, .145))
    me = Eyes(MT, (0, -.075, .20), .62, .072)
    MF = Flames([(0, 0, 0, .62), (.05, .02, 0, .45)], 6, MT)
    ML = K.light("POINT", (0, 0, .8), 160, (1, .55, .18), .1, None, MT)
    GB = [(ball(K.pbr("f_gas", (.30, .44, .10), .2, emit=(.42, .62, .10), es=.30, coat=.6, alpha=.72), None, (0, 0, -30), .1), r.uniform(-3, 3), r.uniform(8.6, 13), r.random(), r.uniform(.07, .20)) for _ in range(40)]
    BG_ = K.light("POINT", (0, 9.0, 1.6), 0, (1, .55, .18), 1.)
    F_ = [_worker(i, .74) for i in range(3)]
    keylight(1.2, (0, 1.9, 2.0))

    def anim(t, lt, u):
        e = seg(u, .0, .46)
        a = 2 * PI * 1.4 * e
        MT.location = (lerp(-2.6, .15, e), lerp(5.2, 9.4, e), 1.6 + 5.4 * e * (1 - e) - 3.0 * e * e) if e < 1 else (0, 0, -40)
        MT.rotation_euler = (0, a, 0)
        me.put((.3, .1), 1.2, 9, .6)
        MF.put(t, 1, 0, (0, 0, .60))
        ML.data.energy = 160 * (e < 1)
        q = seg(u, .48, .74)
        k = np.clip((q * 1.12 - AN) / .10, 0, 1) if q > 0 else 0 * AN
        FL.put(t, k * (1 + .8 * np.exp(-((q * 1.12 - AN) / .10) ** 2)) + 0)
        g = seg(u, .60, .84)
        F2.put(t, ease(g) if g > 0 else 0.)
        PT.light(t, ease(g))
        BG_.data.energy = 900 * math.exp(-8 * max(0, u - .74)) * (u > .70)
        for o, x, y, p, s in GB:
            c = (.16 * t + p) % 1
            o.location = (x + .3 * math.sin(5 * c + 9 * p), y, -2.2 + 4.6 * c) if u < .5 + .14 * p else (0, 0, -30)
            o.scale = (s * (.6 + .6 * c),) * 3
        for i, f in enumerate(F_):
            x = (-2.9, 2.35, 3.15)[i]
            bk = ease(seg(u, .56, .70))
            f.R.location = (x + .25 * bk * (1 if x > 0 else -1), 5.7 - .3 * bk + .25 * (i % 2), .02)
            f.R.rotation_euler = (0, 0, 0)
            f.pose(t, look=(-.4 if x > 0 else .5, .4 - .3 * e), wide=1.0 + .4 * bk, brow=1.1, yaw=(-.5 if x > 0 else .5), lean=-.08 * bk, blink=lt - 1.7 - .4 * i, a=(.42, -.24, 1.22) if bk > .5 else ((.52, -.20, 1.05) if i == 0 and u < .1 else None), b=(-.42, -.24, 1.22) if bk > .5 else None)
        kq = ease(u)
        cam((lerp(-.9, .3, kq), lerp(.7, .1, kq), lerp(1.3, 2.6, kq)), (lerp(-.55, .0, kq), 9, lerp(1.75, .45, kq)), lerp(22, 21, kq), roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_wait(S, T):
    """Round the burning hole three workers on kitchen chairs, waiting, one with an alarm clock; days fly over; their beards grow over the knees, over the ground, into the camel's mouth, who eats; one looks at the clock and shrugs."""
    P.air("nite52", 1.9)
    stars(180, 65, (24, 44))
    PT = Pit((0, 12.5), 5.0, 2.4, None, 24, lit=520)
    FL = Flames(PT.spots(230, 26, .45, (.4, 1.0)), 26)
    F_ = [_worker(i, .86) for i in range(3)]
    XS = (-1.75, -.10, 1.50)
    CH = []
    for i, x in enumerate(XS):
        E = K.empty("chr", (x, 6.15, .02))
        hb(O.WOOD(1), E, (0, .12, .30), (.30, .28, .025), bevel=.01)
        for q in (-1, 1):
            for y in (-.12, .36):
                cyl(O.WOOD(1), E, (q * .25, y, .15), .024, .30, n=14)
            cyl(O.WOOD(1), E, (q * .25, .38, .66), .024, .72, n=14)
        for j in range(2):
            hb(O.WOOD(1), E, (0, .38, .68 + .22 * j), (.25, .018, .05), bevel=.01)
        CH.append(E)
    bm = K.pbr("f_brd", (.55, .47, .32), .95, bump=1.3, bscale=30)
    n, m = 24, 40
    a_, v_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    BD = [K.mesh("brd", np.zeros((n * m, 3)), OK.grid(n, m), bm, None) for _ in range(3)]
    AC = K.empty("alc", (0, 0, 0))
    cyl(S0.TOM(), AC, (0, .02, 0), .15, .10, (PI / 2, 0, 0), n=60, bevel=.02)
    cyl(IVOR(), AC, (0, -.035, 0), .12, .01, (PI / 2, 0, 0), n=50)
    for q in (-1, 1):
        ball(BRAS(), AC, (q * .085, .02, .155), (.055, .05, .040), (0, q * .5, 0))
    HN = [K.empty("aln", (0, -.045, 0), AC) for _ in range(2)]
    for j, h_ in enumerate(HN):
        hb(INK(), h_, (0, 0, .045 - .01 * j), (.008, .003, .05 - .012 * j), bevel=0)
    C1 = Camel()
    MN = ball(glow("f_mon", (.86, .80, .55), .95), None, (0, 0, 0), .9)
    b = burghi()
    keylight(1.2, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        PT.light(t)
        g = ease(seg(u, .06, .80))
        d = 6 * t * (.4 + g)
        MN.location = (14 * math.cos(-d * .5), 32, 1 + 11 * math.sin(d * .5))
        L_ = (2.0 * g, 1.6 * g, 3.4 * g)
        for i, f in enumerate(F_):
            x = XS[i]
            f.R.location = (x, 6.05, .30 - .14)
            f.R.rotation_euler = (0, 0, 0)
            sr = ease(seg(u, .80, .88)) if i == 1 else 0
            f.pose(t, look=(0, -.5 if i == 1 and u > .5 else .0), wide=.6 - .3 * g + .6 * sr, brow=-.2, nod=.08 * math.sin(1.6 * t + i) + .10 * g * (i != 1), tilt=.08 * math.sin(1.1 * t + 2 * i), blink=lt - 1.1 - .6 * i if i != 0 or u < .5 else .05, a=(.30 + .12 * sr, -.36, .62 + .25 * sr), b=(-.30 - .12 * sr, -.36, .62 + .25 * sr))
            ln = .25 + L_[i]
            s = v_ * ln
            top = Vector((x, 6.05 - .235, 1.04))
            dn = np.minimum(s, .95)
            fw = np.maximum(0, s - .95)
            side = (0, 0, 1)[i]
            wx = .17 * (1 - .45 * v_) * (1 + .12 * np.sin(9 * v_ + i))
            X = top.x + wx * np.cos(a_) + side * fw * .92 + .03 * np.sin(6 * s + t) * (fw > 0)
            Y = top.y - .10 * np.minimum(1, s * 5) - .14 * np.sin(np.minimum(1, s / .6) * PI / 2) + .065 * np.sin(a_) - (1 - side) * fw * .85 - side * fw * .30
            Z_ = top.z - dn + .06 + .05 * np.sin(a_) * (fw > 0) + side * np.maximum(0, fw - 1.5) * 1.05
            A.put(BD[i], np.stack([X, Y, np.maximum(.03 + .03 * np.sin(a_), Z_)], -1).reshape(-1, 3))
        AC.location = (XS[1] + .02, 5.45, .86 + .02 * math.sin(9 * t))
        HN[0].rotation_euler, HN[1].rotation_euler = (0, 5 * d, 0), (0, .45 * d, 0)
        C1.put(t, (3.65, 5.9, .02), PI, 1.15, None, -.85, (-.4, -.5), lt - 2.0, 1. * (g > .8), .7, .0)
        bu(T, t, lt, b, -3.05, 5.4, .55, z=.02, look=(.7, .0), wide=1.35, brow=1.0, tilt=.05 * math.sin(4 * t), arms=(2.2 + .1 * math.sin(6 * t), 1.65), blink=lt - 2.4)
        dolly(ease(u), (-.85, .65, 1.55), (.45, .35, 1.65), (-.35, 6, 1.05), (.25, 6, 1.10), lerp(24, 22, u), (-.05, .05))
        return {}
    return anim
