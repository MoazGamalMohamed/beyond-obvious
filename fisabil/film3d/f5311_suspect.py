"""FILM 53, scene 11: the last suspect

Lines: 0 Z this is the last suspect... a vulture with a red head! | 1 B his wings are longer than you, Ziad! | 2 Z and he flies six hours... and does not flap! | 3 B six hours?! how does he do that? | 4 Z he rides the warm air... like a lift! | 5 B and how does he find his food from above? | 6 Z with his nose! he smells a dead animal from far away! | 7 B but it is rotten food! does he not get ill? | 8 Z no! the acid of his belly is a hundred times stronger than ours!"""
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
SOURCES = [(1, 1, "Live Science"), (2, 2, "Center of the West"), (4, 4, "Center of the West"), (6, 6, "All About Birds"), (8, 8, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lineup)), dict(t0=w(1) - .3, f=live(s_span)), dict(t0=w(2) - .3, f=live(s_glide)), dict(t0=w(3) - .3, f=live(s_engine)),
            dict(t0=w(4) - .3, f=live(s_lift)), dict(t0=w(5) - .3, f=live(s_glasses)), dict(t0=w(6) - .3, f=live(s_scent)), dict(t0=w(7) - .3, f=live(s_menuold)),
            dict(t0=w(8) - .3, f=live(s_drum))]


def s_lineup(S, T):
    """A wall with height lines; the light goes on: in a row the cat, the vulture as a waiter, a frog, the jelly; three step back; the vulture stays, turns to the left, to the right, a flash; the red head; he puts his bow tie straight."""
    P.air("spac53", 1.7)
    hb(K.pbr("g_ltw", (.50, .40, .19), .9, bump=.2, bscale=6), None, (0, 7.6, 2.4), (6, .06, 2.6), bevel=0)
    hb(O.WOOD(0), None, (0, 5.0, -.06), (7, 3.4, .05), bevel=0)
    for i in range(9):
        hb(INK(), None, (0, 7.53, .42 + .30 * i), (3.6, .004, .012 if i % 2 else .022), bevel=0)
    W_ = Waiter()
    CT, F, J_ = Cat(), frog(None, 1.2, 0), Jelly(None, 1)
    LI = K.light("SPOT", (.1, 3.6, 4.6), 0, (1, .84, .54), .2)
    LI.data.spot_size, LI.data.spot_blend = 1.0, .5
    LI.rotation_euler = (.75, 0, 0)
    BD = K.empty("brd", (0, 0, 0))
    hb(INK(), BD, (0, 0, 0), (.20, .010, .12), bevel=.006)
    st = steak(0, BD, .30)
    st.location, st.scale = (0, -.016, 0), (.30, .08, .30)
    FLS = K.light("POINT", (.0, 3.4, 1.8), 0, (1, .95, .80), .3)
    z = ziad()
    KM = K.empty("cam", (0, 0, 0))
    hb(LEATHER(), KM, (0, 0, 0), (.13, .08, .10), bevel=.015)
    cyl(BRAS(), KM, (0, .11, 0), .055, .08, (PI / 2, 0, 0), n=40)
    V.lathe("rfl", [(.02, 0), (.13, .08), (.12, .085), (0, .02)], STEEL(), KM, n=40).location = (.17, .02, .14)
    keylight(.9, (0, 1.4, 1.9))

    def anim(t, lt, u):
        LI.data.energy = 420 * seg(u, .05, .09)
        st_ = ease(seg(u, .30, .42))
        CT.put(t, (-1.55 - 1.8 * st_, 6.6, 0), -.9 * (0 < st_ < 1), 1.2, (0, 0), 1.0, lt - 1.4, .6, 0, 0, 0, 0)
        F[0].location = (1.35 + 1.9 * st_, 6.6, .25 * abs(math.sin(9 * t)) * (0 < st_ < 1))
        F[1].put((0, 0), 1.2, lt - 1.8, .7)
        J_.put(t, (2.35 + 1.7 * st_, 6.7, .0), .95, 1., (0, 0), 1.0, lt - 2.2, .7, .6 + st_, -.2)
        yw = 0 if u < .50 else 1.1 if u < .64 else -1.1 if u < .78 else 0
        yy = lerp(0, 1.1, ease(seg(u, .50, .54))) + lerp(0, -2.2, ease(seg(u, .64, .69))) + lerp(0, 1.1, ease(seg(u, .78, .83)))
        ti = seg(u, .86, .92)
        W_.put(t, (.05, 6.35 - .45 * st_, 0), yy * .8, 1.18, (0, .0), .60, lt - 1.1, -.5 + .7 * ti, 0, 0, yy * .3, 0, 0, None, wa=(.05, -.34, .46) if ti > 0 else None, wb=(-.24, -.30, .12))
        BD.location = Vector((.05, 6.35 - .45 * st_, 0)) + Matrix.Rotation(yy * .8, 3, "Z") @ Vector((-.02, -.42, .58))
        BD.rotation_euler = (0, .03 * math.sin(3 * t), yy * .8)
        f_ = sum(math.sin(PI * seg(u, a, a + .035)) for a in (.58, .72, .84))
        FLS.data.energy = 260 * max(0, f_)
        z.location = (1.55, 4.0, .02)
        zi(T, t, z, (.16, .40, 1.42, -.5, .1), (-.10, .42, 1.42, -.5, .1), 1, yaw=PI * .86, pitch=.0, brows=.7, blink=lt - 2.4)
        z.rotation_euler.z = 0
        KM.location = (1.55 - .42, 4.55, 1.50)
        KM.rotation_euler = (0, 0, .5)
        dolly(ease(u), (-.75, .35, 1.65), (.15, 1.15, 1.45), (.0, 6, 1.18), (.02, 6, 1.12), lerp(22, 28, ease(seg(u, .3, .9))), (.03, -.04))
        return {}
    return anim


def s_span(S, T):
    """Ziad lies on the grass, arms over his head, a tape beside him; behind him the vulture opens his wings, and opens, and opens, past his shoes, past his hands; Burghi walks along the tape, has to go on, and on; a small flag at the end."""
    P.air("noon53", 1.6)
    yard(111, None, 0, ((-6.0, 14, 1.4, 1), (6.2, 14, 1.5, 2)), ((-9, 9, 11.8),))
    FY = Flyer()
    TP = hb(MUST(), None, (0, 4.55, .012), (1.9, .055, .006), bevel=0)
    for i in range(20):
        hb(INK(), None, (-1.8 + .19 * i, 4.535, .020), (.006, .035 if i % 5 else .050, .001), bevel=0)
    z, b = ziad(hat=False), burghi()
    HT = K.empty("hat", (0, 0, 0))
    cap(HT)
    FG = K.empty("flg", (0, 0, 0))
    cyl(BRAS(), FG, (0, 0, .30), .014, .60)
    K.mesh("flg", [(0, 0, .60), (.30, 0, .50), (0, 0, .40)], [(0, 1, 2)], RED(), FG, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .01
    keylight(1.4, (0, 1.4, 1.6))

    def anim(t, lt, u):
        op = ease(seg(u, .10, .46))
        FY.put(t, (0, 6.1, 1.12), (-1.15, 0, 0), 1.80 * lerp(.92, 1.0, op), .10 + .55 * (1 - op), .5 * (1 - op), (0, -.2 + .3 * math.sin(t)), .75, lt - 1.8, .3, 0, 1 - op, .95)
        z.location = (.72, 5.0, .24)
        zi(T, t, z, (.16, -.10, 2.02, -1.2, .1), (-.16, -.10, 2.02, -1.2, .1), 1, yaw=.0, pitch=.35, brows=.9 + .3 * op, blink=lt - 2.2)
        z.rotation_euler = (0, -PI / 2, 0)
        k = seg(u, .16, .84)
        x = lerp(-2.0, 2.02, k)
        bu(T, t, lt, b, x, 7.2, .3 * (k < 1), z=.35, look=(.5, -.5) if k < 1 else (-.6, .2), wide=1.1 + .4 * (k > .8), brow=.9, tilt=.05 * math.sin(6 * t), nod=.10 * (k < 1), arms=(1.6, 1.5 + .3 * math.sin(7 * t)), blink=lt - 2.6)
        HT.location, HT.rotation_euler = (-1.40, 4.75, .10), (0, -.3, 0)
        fg = seg(u, .82, .88)
        FG.location = (1.88, 4.7, -.6 + .6 * ease(fg))
        dolly(ease(u), (-.65, .55, 1.95), (.35, .45, 1.55), (-.15, 6, .92), (.10, 6, .98), lerp(22, 20.5, u), (.03, -.03))
        return {}
    return anim


def s_glide(S, T):
    """High over hills in golden light the vulture hangs in the air with quiet wings, an alarm clock on a chain round his neck, reads the paper; under him passes Burghi with wings of card, beats them like mad, sinks, comes up, sinks for good; the bird turns a page."""
    P.air("high53", 1.6)
    h = meadow(-7.5, 112, y=(4, 60), x=(-40, 40), amp=1.6)
    r = random.Random(3)
    for i in range(30):
        x, y = r.uniform(-16, 16), r.uniform(12, 38)
        ball(K.pbr("g_tr%d" % (i % 2), ((.10, .17, .035), (.17, .19, .045))[i % 2], .9, bump=1, bscale=10), None, (x, y, h(x, y) + .5), (r.uniform(.5, 1.1), r.uniform(.5, 1), r.uniform(.5, .9)))
    farmhouse((-3.5, 17, h(-3.5, 17)), .9, .3)
    CL = [(cloud(None, r.uniform(.5, 1.3), i), r.uniform(-9, 9), r.uniform(11, 24), r.uniform(-2.5, 3.5), r.uniform(.6, 1.2)) for i in range(7)]
    FY = Flyer()
    CK = K.empty("alc", (0, 0, 0))
    cyl(RED(), CK, (0, 0, 0), .15, .09, (PI / 2, 0, 0), n=60)
    cyl(IVOR(), CK, (0, -.048, 0), .125, .006, (PI / 2, 0, 0), n=60)
    HA = K.empty("hnd", (0, -.056, 0), CK)
    hb(INK(), HA, (0, 0, .045), (.007, .002, .050), bevel=0)
    H2 = K.empty("hnd", (0, -.060, 0), CK)
    hb(INK(), H2, (0, 0, .030), (.009, .002, .034), bevel=0)
    for q in (-1, 1):
        ball(BRAS(), CK, (q * .09, 0, .16), (.055, .045, .04), (0, q * .6, 0))
    NW = K.empty("nws", (0, 0, 0))
    pp = K.pbr("g_npp", (.80, .72, .50), .9, bump=.2, bscale=30)
    NP = []
    for q in (-1, 1):
        e = K.empty("nwp", (0, 0, 0), NW)
        hb(pp, e, (q * .20, 0, 0), (.20, .004, .26), bevel=0)
        for k in range(6):
            hb(INK(), e, (q * .20, -.0055, .18 - .06 * k), (.15, .001, .007), bevel=0)
        NP.append((q, e))
    b = burghi()
    WQ = []
    cd = K.pbr("b_ctn", (.46, .28, .11), .9, bump=.4, bscale=30, col2=(.38, .22, .080), cscale=3.)
    for q in (-1, 1):
        e = K.empty("cwg", (0, 0, 0))
        K.mesh("cwg", [(0, 0, .16), (q * .55, 0, .30), (q * .95, 0, .22), (q * .90, 0, .0), (q * .72, 0, .06), (q * .60, 0, -.10), (q * .44, 0, .0), (q * .30, 0, -.14), (0, 0, -.12)], [tuple(range(9))], cd, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        WQ.append((q, e))
    PF = [ball(K.pbr("g_rdr", (.62, .74, .60), .05, coat=1., alpha=.45), None, (0, 0, -30), .03) for _ in range(8)]
    keylight(1.5, (0, 1.4, 2.0))

    def anim(t, lt, u):
        for c, x, y, z_, v in CL:
            c.location = ((x - v * t * .9 + 30) % 20 - 10, y, z_)
        p = Vector((.55 + .10 * math.sin(.8 * t), 6.0, 2.05 + .06 * math.sin(1.2 * t)))
        pg = math.sin(PI * seg(u, .80, .92))
        FY.put(t, p, (.12, .05 * math.sin(.9 * t), -.35), 1.55, .20, .02 * math.sin(1.1 * t), (-.1, -.6), .55, lt - 1.4, .1, 0, 0, .25)
        CK.location = p + Vector((-.18, -.50, -.50))
        CK.rotation_euler = (0, .10 * math.sin(2 * t), -.3)
        HA.rotation_euler, H2.rotation_euler = (0, 9 * t, 0), (0, .75 * t, 0)
        NW.location, NW.rotation_euler = p + Vector((-.38, -1.18, .02)), (.75, 0, -.2)
        for q, e in NP:
            e.rotation_euler = (0, 0, q * (.35 + (1.2 * pg if q > 0 else 0)))
        fa = seg(u, .74, .96)
        bx = lerp(-3.3, -1.05, ease(seg(u, .04, .5)))
        bz = .55 + .28 * math.sin(3.0 * t) - 5.0 * fa * fa
        w = math.sin(19 * t)
        bu(T, t, lt, b, bx, 5.6, .55, z=bz - .55, look=(.7, .5), wide=1.3, brow=1.0, tilt=.12 * math.sin(3 * t), arms=(1.95 + .5 * w, 1.95 + .5 * w), blink=9)
        for q, e in WQ:
            e.location = (bx + q * .28, 5.72, bz + .42)
            e.rotation_euler = (0, -q * (.15 + .70 * w), .5)
        for i, o in enumerate(PF):
            q = (1.6 * t + i / 8) % 1
            o.location = (bx + (-1) ** i * (.3 + .4 * q), 5.3, bz + 1.3 + .4 * q - .9 * q * q) if bx > -2.9 else (0, 0, -30)
        dolly(ease(u), (-.45, .15, 1.95), (.35, .35, 1.65), (.0, 6, 1.45), (.10, 6, 1.55), lerp(21, 22, u), (-.05, .06))
        return {}
    return anim


def s_engine(S, T):
    """Burghi searches the bird for the engine: lifts one wing, looks under with a lamp: nothing; taps the chest: hollow; looks for the key in the back, for the plug; pulls a tail feather: the vulture jumps up, straightens himself, very offended, holds out the bill."""
    P.air("labo53", 1.6)
    room(3, 7.8)
    cyl(O.WOOD(1), None, (.45, 5.5, .22), .62, .44, n=80, bevel=.02)
    W_ = Waiter()
    b = burghi()
    LM = K.empty("tch", (0, 0, 0))
    cyl(PETR(), LM, (0, 0, 0), .045, .24, (PI / 2, 0, 0), n=40)
    cyl(glow("g_blb", (1, .80, .40), 1.6), LM, (0, .125, 0), .06, .02, (PI / 2, 0, 0), n=40)
    LI = K.light("POINT", (0, 0, 0), 5, (1, .82, .48), .06)
    TF = K.empty("tfe", (0, 0, 0))
    hb(FEA(1), TF, (0, 0, .16), (.035, .008, .18), bevel=.006)
    BI = hb(L0.PAPR(), None, (0, 0, -30), (.13, .004, .20), bevel=0)
    TO = [K.empty("tol", (-1.75 + .26 * i, 4.65 + .1 * (i % 2), .03)) for i in range(4)]
    for i, e in enumerate(TO):
        cyl(STEEL(), e, (0, 0, 0), .020, .34, (PI / 2, 0, .4 * i))
        ring(STEEL(), e, (.17 * math.sin(.4 * i) * -1, .17 * math.cos(.4 * i), 0), .045, .016)
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        k = 0 if u < .34 else 1 if u < .60 else 2
        l1 = ease(seg(u, .06, .14)) * (1 - ease(seg(u, .30, .36)))
        pl = seg(u, .66, .70)
        jp = math.sin(PI * seg(u, .70, .82))
        bl = ease(seg(u, .84, .90))
        tk = math.sin(16 * t) * l1
        W_.put(t, (.45, 5.55, .44 + .55 * jp), -.15 + .5 * bl, 1.12, (-.7, -.3) if u < .66 else (0, 0) if u < .84 else (-.7, .1), .7 + .9 * (0 < jp) - .15 * bl, lt - 1.3 if u < .6 else 9, .4 if u < .66 else 1.0 if u < .84 else -.9, .8 * jp, 0, -.3 * (1 - bl), .05 * tk, .06 * tk, None, wa=None if jp <= .02 else (.72, -.1, .62), wb=(-.62, -.10, .52 + .02 * tk) if l1 > .05 else (-.70, -.1, .62) if jp > .02 else (-.44, -.32, .42) if bl > .05 else None)
        bx, by = ((-.62, 5.15), (-.55, 4.95), (1.45, 5.35))[k]
        x0, y0 = ((-.62, 5.15), (-.62, 5.15), (-.55, 4.95))[k]
        m = ease(seg(u, (0, .34, .60)[k], (0.01, .40, .66)[k]))
        bx, by = lerp(x0, bx, m), lerp(y0, by, m)
        kn = abs(math.sin(9 * t)) * (k == 1) * m
        bu(T, t, lt, b, bx, by, .65 if k < 2 else -.75, z=.02, look=(.6, .0) if k < 2 else (-.7, .1), wide=1.1 + .5 * (pl > 0), brow=.5 + .5 * (pl > 0), nod=.10 * l1, tilt=.12 * l1 + .04 * math.sin(3 * t), arms=(1.7 + .3 * kn, 1.6), blink=lt - 2.1)
        lp = Vector((bx + .42, by - .22, 1.12)) if k == 0 else Vector((bx - .35, by - .30, .85))
        LM.location, LM.rotation_euler = lp, (0, 0, -.9 if k == 0 else .3)
        LI.location = lp + Vector((.20, .12, .02))
        LI.data.energy = 6 * l1 + .5
        TF.location = (.62, 5.86, .52) if pl <= 0 else Vector((.62, 5.86, .52)).lerp(Vector((1.02, 5.08, 1.18)), ease(pl))
        TF.rotation_euler = (2.6 * (1 - pl), 0, .2)
        BI.location = (.45 - .52, 5.05, .44 + .42 * 1.12 + .55) if bl > .1 else (0, 0, -30)
        BI.rotation_euler = (0, .05 * math.sin(4 * t), .25)
        dolly(ease(u), (-.75, .95, 1.55), (.45, .85, 1.45), (-.15, 6, 1.18), (.35, 6, 1.18), lerp(24, 24, u), (.04, -.04))
        return {}
    return anim


def s_lift(S, T):
    """A lift of brass and warm air: in it the vulture as a liftboy pulls the gate shut; round the cage golden spirals of air turn upwards; the meadow sinks away, the arrow over the door goes 1, 2, 3; clouds pass; Ziad beside him holds his cap; at the top the gate opens onto the sky."""
    P.air("high53", 1.6)
    ME = K.empty("mdw", (0, 0, 0))
    h = meadow(0., 114, y=(2, 60), x=(-36, 36), amp=1.0)
    for o in list(bpy.context.scene.objects):
        if o.type == "MESH" and o.parent is None and o.dimensions.y > 30:
            o.parent = ME
    r = random.Random(4)
    for i in range(22):
        x, y = r.choice((-1, 1)) * r.uniform(3, 15), r.uniform(9, 32)
        ball(K.pbr("g_tr%d" % (i % 2), ((.10, .17, .035), (.17, .19, .045))[i % 2], .9, bump=1, bscale=10), ME, (x, y, h(x, y) + .6), (r.uniform(.6, 1.2), r.uniform(.6, 1), r.uniform(.6, 1.0)))
    E = K.empty("lft", (0, 6.0, 0))
    go = BRAS()
    for x in (-1.05, 1.05):
        for y in (-.62, .62):
            cyl(go, E, (x, y, 1.25), .035, 2.5)
    hb(PETR(), E, (0, 0, .04), (1.14, .70, .04), bevel=.01)
    hb(PETR(), E, (0, 0, 2.54), (1.14, .70, .06), bevel=.02)
    for i in range(7):
        cyl(go, E, (-.9 + .3 * i, .62, 1.25), .010, 2.5)
    ring(go, E, (0, -.70, 2.86), .30, .022, (PI / 2, 0, 0))
    cyl(IVOR(), E, (0, -.69, 2.86), .29, .02, (PI / 2, 0, 0), n=60)
    for i in range(5):
        a = PI * (1 - i / 4)
        ball(INK(), E, (.22 * math.cos(a), -.715, 2.80 + .22 * math.sin(a)), .018)
    AR = K.empty("arw", (0, -.72, 2.80), E)
    hb(RED(), AR, (0, 0, .09), (.012, .004, .10), bevel=0)
    GT = [K.tube("gte", [(0, 0, 0), (0, 0, 2.4)], .012, go, E) for _ in range(9)]
    W_ = Waiter(E)
    CP = K.empty("cp2", (0, -.01, .13), W_.H)
    V.lathe("cp2", [(.095, 0), (.10, .10), (.098, .11), (0, .11)], RED(), CP, n=50)
    ring(go, CP, (0, 0, .02), .098, .008)
    z = ziad(hat=True)
    SP = [(K.tube("wsp", [(0, 0, .1 * i) for i in range(11)], r.uniform(.018, .042), glow("g_wrm2", (1, .70, .28), .9), None, [.1] + [1] * 9 + [.1]), r.random(), r.uniform(0, 6.28), r.uniform(1.65, 2.3)) for _ in range(13)]
    CL = [(cloud(None, r.uniform(.6, 1.3), 20 + i), r.choice((-1, 1)) * r.uniform(2.6, 6), r.uniform(8, 16), 5 + 2.4 * i) for i in range(6)]
    keylight(1.5, (0, 1.4, 1.9))

    def anim(t, lt, u):
        g = ease(seg(u, .04, .14)) * (1 - ease(seg(u, .88, .97)))
        hgt = 15 * ease(seg(u, .14, .90))
        ME.location.z = -hgt * .55
        E.location = (0, 6.0, .02 + .015 * math.sin(9 * t))
        for i, o in enumerate(GT):
            o.location = (-1.0 + (1.95 * g + .18) * i / 8, -.64, .06)
        AR.rotation_euler = (0, -1.3 + 2.6 * hgt / 15, 0)
        W_.put(t, (-.48, .0, .08), .25, 1.05, (.5, .2) if u < .5 else (0, .5), .6, lt - 1.6, .2, .3 * abs(math.sin(8 * t)) * (.88 < u), 0, 0, 0, .04 * math.sin(2 * t), None, wa=(.10, -.44, .52), wb=(-.52, -.30, .30))
        z.location = (.55, 6.0, .10 + .015 * math.sin(9 * t))
        zi(T, t, z, (.16, -.16, 1.92, -1.5, .1), (-.30, -.24, 1.14, -.4, .2), 1, yaw=-.15, pitch=.10 - .20 * u, brows=1.0, blink=lt - 2.2)
        for o, p, f, R_ in SP:
            q = (p + .30 * t) % 1
            A.pts(o, [(R_ * math.cos(f + 2.2 * t + .20 * i), 6.1 + .75 * R_ * math.sin(f + 2.2 * t + .20 * i), -1.6 + 6.4 * q + .075 * i) for i in range(11)])
        for c, x, y, z0 in CL:
            c.location = (x, y, z0 - hgt * .9)
        dolly(ease(u), (-.45, .55, 1.15), (.25, .15, 1.75), (.0, 6, 1.42), (.0, 6, 1.55), lerp(22, 21, u), (.03, -.03))
        return {}
    return anim


def s_glasses(S, T):
    """Burghi on a barrel tries to see a pea on the ground: with spectacles, with field glasses, with a telescope as long as a boat, all one on top of the other; the vulture beside him takes away one after the other and taps on his own beak: with this."""
    P.air("yard53", 1.6)
    yard(115, (-4.8, 14.5), .3, ((5.4, 13.5, 1.4, 2),), ((.4, 9, 12.4),))
    cyl(O.WOOD(1), None, (-.75, 5.4, .30), .40, .60, n=60, bevel=.03)
    for z_ in (.12, .48):
        ring(BRAS(), None, (-.75, 5.4, z_), .405, .012)
    b = burghi()
    W_ = Waiter()
    TE = K.empty("tel", (0, 0, 0))
    for i, (r_, L_, m) in enumerate(((.075, .50, BRAS()), (.095, .50, LEATHER()), (.115, .55, BRAS()), (.140, .60, PETR()))):
        cyl(m, TE, (.25 + .48 * i, 0, 0), r_, L_, (0, PI / 2, 0), n=50)
        ring(BRAS(), TE, (.02 + .48 * i, 0, 0), r_ + .006, .012, (0, PI / 2, 0))
    K.tube("trp", [(.95, 0, -.10), (1.15, -.25, -1.42)], .022, O.WOOD(2), TE)
    K.tube("trp", [(.95, 0, -.10), (.75, -.25, -1.42)], .022, O.WOOD(2), TE)
    BI = K.empty("bin", (0, 0, 0))
    for q in (-1, 1):
        V.lathe("bnc", [(.045, 0), (.05, .10), (.075, .13), (.080, .25), (0, .25)], INK(), BI, n=40).location = (q * .10, 0, 0)
    hb(BRAS(), BI, (0, 0, .08), (.05, .02, .03), bevel=.005)
    SP = K.empty("spk", (0, 0, 0))
    for q in (-1, 1):
        ring(BRAS(), SP, (q * .125, 0, 0), .105, .013, (PI / 2, 0, 0))
        cyl(K.pbr("g_lns", (.70, .80, .62), .03, coat=1., alpha=.25), SP, (q * .125, 0, 0), .10, .006, (PI / 2, 0, 0), n=40)
    PEA = ball(K.pbr("g_pea", (.22, .42, .06), .3, coat=.8), None, (1.95, 4.4, .045), .045)
    keylight(1.4, (0, 1.4, 1.9))

    def anim(t, lt, u):
        hd = Vector((-.75, 5.05, 2.12))
        a = [seg(u, .02 + .10 * i, .08 + .10 * i) for i in range(3)]
        d = [seg(u, .50 + .09 * i, .58 + .09 * i) for i in range(3)]
        heap = Vector((1.75, 6.4, .2))
        def pos(i, p, order):
            q = ease(a[i])
            v = p + Vector((0, 0, 1.6 * (1 - q)))
            k = ease(d[order])
            return v.lerp(heap + Vector((.25 * order, 0, .1)), k) + Vector((0, 0, .7 * math.sin(PI * k)))
        SP.location, SP.rotation_euler = pos(0, hd + Vector((.10, 0, .0)), 2), (0, 0, .55)
        BI.location, BI.rotation_euler = pos(1, hd + Vector((.20, -.10, -.02)), 1), (PI / 2 + .1, 0, .55)
        TE.location, TE.rotation_euler = pos(2, hd + Vector((.36, -.20, -.02)), 0), (0, .10 + .02 * math.sin(3 * t), -.35)
        bare = seg(u, .76, .80)
        bu(T, t, lt, b, -.75, 5.4, .55, z=.62, look=(.7, -.3) if bare < .5 else (.8, .0), wide=1.1 + .3 * bare, brow=-.4 + 1.3 * bare, tilt=.06 * math.sin(3 * t), nod=.06, arms=(1.9, 1.9) if bare < .5 else (1.5, 1.5), blink=lt - 2.8)
        g = max(math.sin(PI * d[0]), math.sin(PI * d[1]), math.sin(PI * d[2]))
        tp = seg(u, .82, .86)
        kn = abs(math.sin(9 * t)) * tp
        W_.put(t, (.95, 5.9, 0), -.45 + .25 * tp, 1.22, (-.6, .2), .55, lt - 1.7, -.2 + .4 * tp, 0, 0, -.2, 0, 0, None, wa=(-.02 + .05 * kn, -.52, .74) if tp > 0 else None, wb=(-.62 + .2 * g, -.36, .60 + .2 * g) if g > .02 else (-.24, -.30, .14))
        dolly(ease(u), (.55, .35, 1.65), (-.15, .75, 1.55), (.15, 6, 1.30), (.10, 6, 1.32), lerp(22, 23, u), (-.04, .04))
        return {}
    return anim


def s_scent(S, T):
    """From a wood on the horizon a ribbon of smell the colour of old mustard rises and winds through the sky up to a beak; the vulture follows it in long curves, the eyes shut, as on rails; the ribbon runs through Ziad, who sits on the bird: his face goes green, he holds his nose."""
    P.air("high53", 1.6)
    h = meadow(-6.5, 116, y=(4, 70), x=(-44, 44), amp=1.8)
    r = random.Random(5)
    for i in range(50):
        x, y = r.gauss(3.5, 3.5), r.uniform(18, 34)
        ball(K.pbr("g_tr%d" % (i % 2), ((.10, .17, .035), (.17, .19, .045))[i % 2], .9, bump=1, bscale=10), None, (x, y, h(x, y) + .6), (r.uniform(.8, 1.4), r.uniform(.8, 1.3), r.uniform(.9, 1.6)))
    sm = K.pbr("g_scn", (.62, .52, .10), .7, emit=(.7, .55, .12), es=.18, alpha=.72)
    n, m = 90, 5
    RB = K.mesh("rib", np.zeros((n * m, 3)), OK.grid(n, m), sm, None)
    RB.modifiers.new("s", "SOLIDIFY").thickness = .02
    FY = Flyer()
    z = ziad()
    LN = [(ball(K.pbr("g_fly2", (.05, .045, .03), .6), None, (0, 0, -30), .03), i / 9) for i in range(9)]
    CL = [(cloud(None, r.uniform(.5, 1.2), 40 + i), r.uniform(-9, 9), r.uniform(12, 24), r.uniform(-1.5, 4.0)) for i in range(5)]
    keylight(1.5, (0, 1.4, 2.0))

    def path(q, t):
        """q 0 at the beak ... 1 in the wood."""
        q = np.asarray(q, float)
        x = .0 + 3.4 * q + 1.25 * np.sin(5.5 * q + .6 * t) * q ** .6 * (1 - .5 * q)
        y = 5.0 + 16 * q ** 1.6
        z_ = 1.42 - 6.6 * q ** 1.5 + .75 * np.sin(7 * q - 1.1 * t) * q ** .7 * (1 - q)
        return x, y, z_

    def anim(t, lt, u):
        g = .12 * math.sin(1.1 * t)
        c = np.linspace(0, 1, n)
        X_, Y_, Z_ = path(c, t)
        w = .05 + .55 * c ** .8
        k = np.linspace(-1, 1, m)[:, None]
        B0 = Vector((-.12 + g, 0, .05 * math.sin(1.7 * t)))
        X2 = X_[None] + B0.x * (1 - c)[None] - .25 + .25 * c[None] + k * w[None] * np.cos(3 * c + t)[None] * .5
        Z2 = Z_[None] + B0.z * (1 - c)[None] + k * w[None] * .5
        Y2 = np.broadcast_to(Y_[None], X2.shape)
        A.put(RB, np.stack([X2, Y2, Z2], -1).reshape(-1, 3))
        p = Vector((-.62 + g, 5.75, 1.55 + .05 * math.sin(1.7 * t)))
        FY.put(t, p, (.16, .22 * math.cos(1.1 * t), .62), 1.75, .20, .04 * math.sin(2 * t), (0, 0), .15 + .6 * (u < .12), .05 if u > .12 else 9, .5, .15 + .15 * math.sin(5 * t), 0, -.30 + .06 * math.sin(5 * t))
        z.location = p + Vector((.02, .18, -.60))
        nq = ease(seg(u, .34, .42))
        zi(T, t, z, (.30, -.24, .92, 1.0, .3), (-.02, -.30, 1.60, -1.0, .1) if nq > .5 else (-.30, -.24, .92, 1.0, .3), 1, yaw=.45, pitch=.04, tilt=.12 * nq * math.sin(2 * t), lean=.05, brows=.4 + .7 * nq, blink=.05 if nq > .5 and (t % 1.6) < .7 else lt - 1.8)
        for o, q0 in LN:
            q = 1 - (q0 + .16 * t) % 1
            x, y, zz = path(q, t)
            o.location = (float(x) + .3 * math.sin(9 * t + 9 * q0), float(y) - .2, float(zz) + .2 * math.cos(8 * t + 5 * q0))
        for o, x, y, zz in CL:
            o.location = (x - .25 * t, y, zz)
        dolly(ease(u), (-.75, .25, 1.75), (.25, .25, 2.05), (.15, 6, 1.35), (.35, 6, 1.42), lerp(21, 22, u), (-.05, .06))
        return {}
    return anim


def s_menuold(S, T):
    """A dinner for one: the vulture ties a bib; the covers go up: a fish skeleton, a boot with mould, a cheese with legs; flies; Burghi serves in a diver's helmet with tongs; the bird eats the boot like asparagus, dabs his beak, asks for more; Burghi's glass mists over."""
    P.air("kitc53", 1.6)
    room(4, 7.6)
    rtable((.35, 5.0, 0), .78, .62)
    W_ = Waiter(None, True, False)
    BB = K.mesh("nap", [(-.17, -.215, .44), (.17, -.215, .44), (0, -.24, .10)], [(0, 1, 2)], IVOR(), W_.B, smooth=False)
    BB.modifiers.new("s", "SOLIDIFY").thickness = .012
    PL = [plate(None, .75) for _ in range(3)]
    PX = [(-.10, 4.75), (.38, 4.62), (.86, 4.80)]
    for o, (x, y) in zip(PL, PX):
        o.location = (x, y, .625)
    FS = K.empty("fsk", (0, 0, 0))
    K.tube("fsk", [(-.20, 0, .03), (0, 0, .04), (.18, 0, .03)], .010, BONEW(), FS)
    for i in range(6):
        x = -.10 + .045 * i
        for q in (-1, 1):
            K.tube("fsr", [(x, 0, .04), (x + .03, q * (.075 - .007 * i), .035)], .007, BONEW(), FS, [1, .4])
    ball(BONEW(), FS, (-.23, 0, .045), (.065, .05, .045))
    ball(INK(), FS, (-.25, -.04, .055), .016)
    BT = K.empty("bot", (0, 0, 0))
    K.tube("bot", [(0, 0, .26), (0, 0, .07), (.06, 0, .0), (.20, 0, -.01)], .075, LEATHER(), BT, [1.15, 1, 1, .85])
    for i in range(7):
        ball(K.pbr("g_mld", (.38, .46, .18), .95, bump=1.5, bscale=30), BT, (.03 * math.cos(2 * i) + .02 * i, -.06, .02 + .035 * i), .026)
    CH = K.empty("chs", (0, 0, 0))
    K.mesh("chs", [(-.13, -.10, .05), (.13, 0, .05), (-.13, .10, .05), (-.13, -.10, .20), (.13, 0, .20), (-.13, .10, .20)], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], MUST(), CH, smooth=False)
    for x, z_, r_ in ((-.06, .13, .026), (.02, .10, .018), (-.02, .165, .014)):
        ball(HONEY(), CH, (x, -.072 + .03 * (x > 0), z_), r_)
    CL_ = [K.tube("chl", [(0, 0, 0), (0, 0, .1)], .010, INK(), CH) for _ in range(3)]
    DM = [V.lathe("dom", [(.24, 0), (.235, .02), (.22, .10), (.16, .20), (.05, .25), (.03, .29), (0, .29)], STEEL(), None, n=70) for _ in range(3)]
    r = random.Random(3)
    FL_ = [(ball(INK(), None, (0, 0, -30), (.014, .020, .012)), r.uniform(0, 6), r.uniform(.2, .6), r.uniform(.9, 1.4)) for _ in range(14)]
    b = burghi()
    HE = K.empty("dvr", (0, 0, 0))
    hm = COPP()
    ring(hm, HE, (0, -.34, .02), .24, .045, (PI / 2, 0, 0))
    GLS = ball(K.pbr("g_hlm", (.80, .88, .66), .03, coat=1., alpha=.10), HE, (0, 0, 0), .47)
    MS = ball(K.pbr("g_mst", (.72, .70, .52), .9, alpha=.75), HE, (0, -.30, .02), (.01, .05, .01))
    ring(hm, HE, (0, 0, -.36), .32, .05)
    for i in range(8):
        a = 2 * PI * i / 8
        ball(BRAS(), HE, (.24 * math.cos(a), -.38, .02 + .24 * math.sin(a)), .022)
    keylight(1.4, (0, 1.5, 1.8))

    def anim(t, lt, u):
        op = [ease(seg(u, .06 + .05 * i, .15 + .05 * i)) for i in range(3)]
        for o, (x, y), k, i in zip(DM, PX, op, range(3)):
            o.location = Vector((x, y, .645)).lerp(Vector((x + (i - 1) * .5, y - .5, 2.9)), k)
        FS.location = (*PX[0], .645)
        FS.rotation_euler = (0, 0, .15)
        bx, by = PX[1]
        ph = seg(u, .34, .72)
        s_ = 1 - ph
        up = ease(seg(u, .30, .36))
        beak = Vector((.38, 5.38, 1.50))
        BT.location = Vector((bx, by, .72)).lerp(beak + Vector((0, -.06, -.04 - .20 * s_)), up) if ph < 1 else (0, 0, -30)
        BT.rotation_euler = (0, .2 * math.sin(9 * t) * up, 0)
        BT.scale = (1, 1, 1) if ph <= 0 else (max(.3, 1 - .5 * ph), 1, max(.05, s_))
        cx = PX[2][0] + .9 * seg(u, .55, .95)
        CH.location, CH.rotation_euler = (cx, PX[2][1] - .1 * seg(u, .55, .95), (.645 if cx < 1.12 else max(.02, .645 - 3 * (cx - 1.12) ** 1.0 * .8)) + .02 * abs(math.sin(16 * t)) * (u > .55)), (0, .10 * math.sin(16 * t) * (u > .55), 0)
        for i, o in enumerate(CL_):
            x = -.09 + .08 * i
            A.pts(o, [(x, -.03, .055), (x + .03 * math.sin(16 * t + 2 * i) * (u > .55), -.03, .0)])
        cw = abs(math.sin(9 * t)) * (0 < ph < 1)
        db = seg(u, .76, .80) * (1 - seg(u, .90, .94))
        W_.put(t, (.38, 5.75, .30), 0, 1.15, (0, -.5) if u < .74 else (-.7, .2), .7, lt - 2.4, .5, .5 * cw, .06, 0, .08 * cw, 0, None, wa=(.10, -.36, .52) if .30 < u < .74 else (.05 + .05 * math.sin(12 * t), -.42, .66) if db > .2 else (.34, -.30, .30), wb=(-.10, -.36, .52) if .30 < u < .74 else (-.34, -.32, .30), gulp=2.2 * t if 0 < ph < 1 else 0)
        for o, f, d, z_ in FL_:
            o.location = (.38 + d * math.cos(4 * t + f), 4.75 + .5 * d * math.sin(4 * t + f), z_ + .06 * math.sin(7 * t + f))
        fg = seg(u, .55, .90)
        bu(T, t, lt, b, -1.25, 5.3, .45, z=.02, look=(.7, -.1), wide=1.2, brow=1.0, tilt=.04 * math.sin(3 * t), arms=(1.8, 1.4), blink=lt - 1.6)
        HE.location, HE.rotation_euler = (-1.25, 5.28, 1.58), (0, .04 * math.sin(3 * t), .45)
        MS.scale = (.02 + .20 * fg, .05, .02 + .20 * fg)
        dolly(ease(u), (-.55, 1.05, 1.75), (.35, 1.05, 1.45), (-.25, 6, 1.18), (.0, 6, 1.20), lerp(24, 25, u), (.04, -.04))
        return {}
    return anim


def s_drum(S, T):
    """The vulture with a round window in the belly like a washing machine; Ziad opens it, puts in a boot, a bone, a horseshoe, a spoon; behind the glass a mustard-coloured storm turns, everything gets smaller and is gone; he pulls the spoon back: only the handle; ping!"""
    P.air("labo53", 1.6)
    room(4, 7.9)
    cyl(O.WOOD(1), None, (-.15, 5.8, .10), .82, .20, n=90, bevel=.02)
    W_ = Waiter(None, True, False)
    s0 = 1.45
    WN = K.empty("wnd", (0, 0, 0))
    ring(STEEL(), WN, (0, 0, 0), .262, .034, (PI / 2, 0, 0))
    cyl(K.pbr("g_dkb", (.035, .028, .012), .6), WN, (0, .05, 0), .25, .02, (PI / 2, 0, 0), n=70)
    AC = [(ball(K.pbr("g_acd%d" % (i % 2), ((.66, .52, .05), (.46, .48, .06))[i % 2], .15, coat=1., emit=(.6, .5, .06), es=.25, alpha=.85), WN, (0, 0, 0), .05), 2 * PI * i / 24, .06 + .13 * ((i * .37) % 1), .035 + .035 * ((i * .61) % 1)) for i in range(24)]
    IT = []
    BO = K.empty("bot", (0, 0, 0))
    K.tube("bot", [(0, 0, .16), (0, 0, .03), (.04, 0, -.03), (.13, 0, -.035)], .048, LEATHER(), BO, [1.15, 1, 1, .85])
    IT.append(BO)
    BN = K.empty("bne", (0, 0, 0))
    K.tube("bne", [(-.13, 0, 0), (0, 0, .01), (.13, 0, 0)], .022, BONEW(), BN, [1.8, .8, 1.8])
    IT.append(BN)
    HS = K.empty("hsh", (0, 0, 0))
    K.tube("hsh", [(.10 * math.cos(a), 0, .12 * math.sin(a)) for a in np.linspace(-.9, PI + .9, 14)], .022, STEEL(), HS)
    IT.append(HS)
    DR = K.empty("dor", (0, 0, 0))
    ring(BRAS(), DR, (.27, 0, 0), .262, .022, (PI / 2, 0, 0))
    cyl(K.pbr("g_lns", (.70, .80, .62), .03, coat=1., alpha=.18), DR, (.27, 0, 0), .255, .012, (PI / 2, 0, 0), n=70)
    SP = K.empty("spn", (0, 0, 0))
    cyl(STEEL(), SP, (0, 0, 0), .014, .42)
    SB = ball(STEEL(), SP, (0, 0, -.25), (.055, .018, .075))
    BB = [(ball(K.pbr("g_acd0", (.66, .52, .05), .15, coat=1., emit=(.6, .5, .06), es=.25, alpha=.85), None, (0, 0, -30), .03), i / 10, (-1) ** i * (.02 + .02 * i)) for i in range(10)]
    z, b = ziad(), burghi()
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        run = seg(u, .38, .44) * (1 - seg(u, .72, .76))
        W_.put(t, (-.15 + .012 * math.sin(47 * t) * run, 5.85, .20), 0, s0, (.4, -.6) if u < .36 else (.4 * math.sin(5 * t) * run, .3), .8, lt - 1.8, .5, .25 * math.sin(PI * seg(u, .78, .84)), 0, 0, 0, .05 * math.sin(9 * t) * run, None, wa=(.40, -.10, .20), wb=(-.40, -.10, .20))
        c = Vector((-.15, 5.85 - .33 * s0, .20 + (.42 + .20) * s0))
        WN.location = c + Vector((0, -.02, 0))
        op = ease(seg(u, .04, .10)) * (1 - ease(seg(u, .34, .40))) + ease(seg(u, .72, .78))
        DR.location, DR.rotation_euler = c + Vector((-.27, -.05, 0)), (0, 0, -2.0 * op)
        for i, (o, a, r_, k) in enumerate(AC):
            w = a + (1.2 + 7 * run) * t * (1 + .3 * (i % 3))
            o.location = (r_ * math.cos(w), -.012 - .01 * (i % 3), r_ * math.sin(w) - .03 * (1 - run))
            o.scale = (k, .02, k)
        zp = Vector((1.05, 5.35, .02))
        for i, o in enumerate(IT):
            q = seg(u, .10 + .075 * i, .17 + .075 * i)
            h0 = zp + Vector((-.36, -.36, 1.15))
            if q < 1:
                o.location = h0.lerp(c + Vector((0, -.06, 0)), ease(q)) if q > 0 else (0, 0, -30)
                o.scale = (1.25,) * 3
            else:
                di = seg(u, .42 + .06 * i, .60 + .05 * i)
                w = 7 * t + 2.1 * i
                o.location = c + Vector((.12 * math.cos(w), -.055, .12 * math.sin(w)))
                o.scale = (max(1e-3, 1.0 * (1 - di)),) * 3
            o.rotation_euler = (0, 3 * t * (q >= 1) + 2 * q, 0)
        sq = ease(seg(u, .76, .82))
        si = ease(seg(u, .30, .34))
        pu = Vector((zp.x - .42, 4.90, 1.35))
        SP.location = pu.lerp(c + Vector((.05, -.14, .10)), si) if u < .5 else (0, 0, -30) if u < .76 else (c + Vector((.05, -.14, .10))).lerp(pu + Vector((.0, 0, .12)), sq)
        SP.rotation_euler = (0, .4 + .3 * si, 0)
        SB.scale = (.055, .018, .075) if u < .6 else (.014, .012, .020)
        for o, p, x in BB:
            q = (1.1 * t + p) % 1
            o.location = c + Vector((x, .05, .95 + .5 * q)) if run > .2 else (0, 0, -30)
            o.scale = (.045 * (1 - q) + .005,) * 3
        z.location = zp
        h = (Vector(SP.location) if u >= .76 else pu.lerp(c + Vector((.12, -.16, .15)), si)) if (u < .5 or u >= .76) else zp + Vector((-.30, -.19, .98))
        if .5 <= u < .76:
            zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.36, -.30, 1.24 + .04 * math.sin(6 * t), -.5, .2), 1, yaw=-.45, pitch=.10, brows=.8, blink=lt - 3.0)
        else:
            d = h - zp + Vector((.03, 0, .16))
            d.x = max(-.62, d.x)
            zi(T, t, z, (.30, -.19, .98, 1.05, .35), (d.x, d.y, d.z, -.5, .1), 1, yaw=-.40 + .3 * sq, pitch=.10 - .06 * sq, brows=.7 + .4 * sq, blink=lt - 2.0)
        bu(T, t, lt, b, -1.65, 5.5, .5, z=.02, look=(.7, .1), wide=1.1 + .5 * (u > .76), brow=1.0, tilt=.05 * math.sin(3 * t), arms=(1.5 + .5 * (u > .76), 1.4 + .5 * (u > .76)), blink=lt - 2.5)
        dolly(ease(u), (.35, .85, 1.45), (-.15, 1.25, 1.35), (-.15, 6, 1.18), (-.15, 6, 1.20), lerp(23, 25, u), (.04, -.04))
        return {}
    return anim
