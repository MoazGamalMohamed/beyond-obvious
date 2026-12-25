"""FILM 53, scene 14: a sweet nobody asks for

Lines: 0 Z the story did not end! a professor found a jar in an old cupboard! | 1 B a jar? are there pickled cucumbers in it? | 2 Z in it is a piece of that rain! | 3 B what?! it stayed all these years? | 4 Z they asked it in the laboratory: who are you? and it did not answer! | 5 B it is right! it is old! | 6 Z then they made a sweet with its taste! | 7 B a sweet with the taste of meat rain?! this is a second crime! | 8 Z and nobody asked for a second one!"""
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
    from skymeat import BONEW, FAT, HEADR, bear, bear_arms, deer, frog, sheep, Puff, cloud, plate, rtable, yard, FEA, GRASS, MEAT, VANY, Cat, Flyer, Jelly, Kettle, Scope, Shower, Star, Van, Waiter, burghi, cap, crouch, doctor, farmer, farmhouse, fence, fork, glass, grandson, joker, ladle, meadow, mjar, postman, prof, steak, taster, toque, trapper, tree, ziad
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
SOURCES = [(0, 0, "Atlas Obscura"), (2, 2, "Atlas Obscura"), (4, 4, "Atlas Obscura"), (6, 6, "Atlas Obscura"), (8, 8, "Atlas Obscura")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_cupboard)), dict(t0=w(1) - .3, f=live(s_loaf)), dict(t0=w(2) - .3, f=live(s_through)), dict(t0=w(3) - .3, f=live(s_passing)),
            dict(t0=w(4) - .3, f=live(s_witness)), dict(t0=w(5) - .3, f=live(s_granny)), dict(t0=w(6) - .3, f=live(s_works)), dict(t0=w(7) - .3, f=live(s_crimes)),
            dict(t0=w(8) - .3, f=live(s_nobody))]


def _sweets(n, par=None, seed=1, s=.035):
    """n shiny beans in the four colours of the machine."""
    r = random.Random(seed)
    ms = [K.pbr("g_sw%d" % i, c, .12, coat=1.) for i, c in enumerate(((.56, .060, .020), (.70, .40, .040), (.16, .30, .045), (.20, .080, .030)))]
    return [ball(ms[i % 4], par, (0, 0, -30), (s * 1.35, s, s * .85)) for i in range(n)], r


def s_cupboard(S, T):
    """A cupboard as tall as a house, doors tied with cobwebs; a professor on a ladder pulls: an avalanche of globes, boots, clocks and paper pours past; when the dust falls, one jar shines on the empty shelf, and the professor wears a lampshade."""
    P.air("labo53", 1.6)
    room(0, 9.0)
    wd, w2 = O.WOOD(2), O.WOOD(1)
    X, Y_ = .55, 6.6
    hb(wd, None, (X, Y_ + .55, 1.75), (1.05, .04, 1.75), bevel=.01)
    for q in (-1, 1):
        hb(wd, None, (X + q * 1.05, Y_ + .22, 1.75), (.05, .36, 1.75), bevel=.012)
    for zz in (.06, .75, 1.42, 2.12, 2.80, 3.46):
        hb(w2, None, (X, Y_ + .22, zz), (1.02, .34, .035), bevel=.008)
    DR = []
    for q in (-1, 1):
        e = K.empty("cdr", (X + q * 1.05, Y_ - .14, 1.75))
        hb(wd, e, (-q * .52, 0, 0), (.515, .035, 1.70), bevel=.012)
        for zz in (-.85, .85):
            hb(w2, e, (-q * .52, -.036, zz), (.36, .016, .66), bevel=.02)
        ball(BRAS(), e, (-q * .94, -.07, -.1), .045)
        DR.append((q, e))
    r = random.Random(14)
    IT = []
    for i in range(46):
        k = i % 6
        e = K.empty("itm", (0, 0, -30))
        if k == 0:
            cyl((MUST(), RED(), PETR(), OLIV())[i // 6 % 4], e, (0, 0, 0), .10, .20, n=30, bevel=.01)
        elif k == 1:
            hb((RED(), PETR(), LEATHER(), MUST())[i // 6 % 4], e, (0, 0, 0), (.14, .10, .035), bevel=.008)
            hb(L0.PAPR(), e, (.008, 0, 0), (.136, .102, .028), bevel=0)
        elif k == 2:
            hb(L0.PAPR(), e, (0, 0, 0), (.11, .15, .002), bevel=0)
        elif k == 3:
            ball(PETR(), e, (0, 0, 0), .12)
            ring(BRAS(), e, (0, 0, 0), .15, .010, (PI / 2, 0, 0))
        elif k == 4:
            ball(LEATHER(), e, (0, -.05, -.05), (.055, .12, .05))
            cyl(LEATHER(), e, (0, .03, .06), .05, .18, n=24)
        else:
            cyl(BRAS(), e, (0, 0, 0), .11, .05, (PI / 2, 0, 0), n=40)
            cyl(IVOR(), e, (0, -.027, 0), .09, .006, (PI / 2, 0, 0), n=40)
        IT.append((e, X + r.uniform(-.85, .85), r.choice((.12, .80, 1.48, 2.18, 2.86)), r.uniform(0, .20), r.uniform(-1, 1), r.uniform(-1, 1), k))
    J_, _p = mjar(3, None, 1.35)
    J_.location = (X, Y_ + .20, 1.455)
    gl = glow("g_glt", (1, .95, .75), 1.2)
    SP = [ball(gl, None, (0, 0, -30), .012) for _ in range(10)]
    f = prof(0, 1.0)
    LS = K.empty("lsh", (0, 0, -30))
    V.lathe("lsh", [(.34, 0), (.19, .30), (.185, .30), (.33, 0)], K.pbr("g_lsh", (.62, .42, .12), .8, sss=.2), LS, n=50)
    LD = K.empty("ldr", (-1.15, 5.65, 0))
    for q in (-1, 1):
        hb(w2, LD, (q * .22, 0, .80), (.025, .03, .80), bevel=.005)
    for i in range(5):
        hb(w2, LD, (0, 0, .22 + .30 * i), (.21, .03, .018), bevel=.004)
    PF = Puff(16, (.60, .48, .28), .5, 3)
    keylight(1.35, (.2, 1.6, 2.4))

    def anim(t, lt, u):
        o = ease(seg(u, .12, .20))
        for q, e in DR:
            e.rotation_euler = (0, 0, -q * (1.95 * o + .015 * math.sin(40 * t) * (u < .12)))
        for e, x, zz, d, a, b, k in IT:
            q = seg(u, .16 + d, .16 + d + .22)
            zf = .05 + .10 * abs(b)
            y = Y_ + .10 - 2.0 * ease(q) - .6 * abs(a) * q
            z_ = zz + .12 + (.35 * q * (1 - q) * 4 if q < 1 else 0)
            z_ = lerp(z_, zf, q * q)
            e.location = (x + (1.1 * a + .3) * q, y, z_)
            e.rotation_euler = (5 * a * q, 4 * b * q, 3 * a * q)
        f.R.location, f.R.rotation_euler = (-1.15, 5.95 - .25, .62), (0, .06 * math.sin(30 * t) * (.14 < u < .5), .75)
        sh = u > .52
        f.pose(t, look=(.8, .1), wide=1.3, brow=1.0, nod=.05, talk=0, blink=lt - 3.0, a=(.36, -.30, 1.06 + .10 * o), b=(-.32, -.16, .72) if not sh else (-.14, -.40, 1.12))
        g = Vector((-1.15, 5.70, .62))
        q = seg(u, .36, .48)
        LS.location = Vector((.4, 6.3, 3.1)).lerp(g + Vector((0, 0, 1.42)), ease(q)) if q > 0 else (0, 0, -30)
        LS.rotation_euler = (6 * (1 - q), .12 + .05 * math.sin(6 * t), 0)
        PF.put(seg(u, .30, .80), (X - .1, 5.2, .15), .70)
        for i, o_ in enumerate(SP):
            a = 2 * PI * i / 10 + .8 * t
            w_ = (.5 + .5 * math.sin(5 * t + 2 * i)) * (u > .60)
            o_.location = (X + .34 * math.cos(a), Y_ - .05, 1.72 + .34 * math.sin(a))
            o_.scale = (.004 + .012 * w_,) * 3
        k = ease(seg(u, .55, 1.0))
        dolly(ease(u), (-.35, .30, 1.35), (.35, 1.6, 1.62), (-.05, 6, 1.62), (.35, 6.6, 1.66), lerp(20, 27, k), (-.04, .03))
        return {}
    return anim


def s_loaf(S, T):
    """Burghi has cut open a loaf as long as a boat, a napkin round his neck; he puts the jar into it like a filling and opens his mouth; the professor's hand pulls the jar out on a string; he bites into empty bread, crumbs fly; the cat had the string."""
    P.air("labo53", 1.6)
    room(3, 7.8)
    table(.05, 5.6, 1.70, .50, .70)
    br = K.pbr("g_brd", (.55, .30, .085), .8, bump=.6, bscale=12, col2=(.66, .42, .15), cscale=3)
    cr = K.pbr("g_crm", (.80, .66, .38), .9, bump=1., bscale=30)
    LO = K.empty("lof", (.15, 5.45, .72))
    ball(br, LO, (0, 0, .06), (.95, .27, .10))
    hb(cr, LO, (0, 0, .125), (.80, .20, .012), bevel=.01)
    for i in range(9):
        o = ball(K.pbr("g_lef", (.17, .32, .050), .6, bump=.6, bscale=10, sss=.1), LO, (-.70 + .175 * i, -.20, .145 + .012 * (i % 2)), (.13, .09, .018))
        o.rotation_euler = (.25, .2 * (-1) ** i, .3 * i)
    TP = K.empty("lot", (0, 0, 0), LO)
    ball(br, TP, (0, 0, .06), (.97, .28, .17))
    for i in range(5):
        hb(cr, TP, (-.56 + .28 * i, -.02, .224 - .035 * abs(i - 2) ** 1.4), (.022, .13, .006), (0, 0, .35), bevel=.003)
    J_, _p = mjar(3, None, 1.05)
    b = burghi()
    f = prof(0, 1.0)
    ST = K.tube("str", [(0, 0, .1 * i) for i in range(7)], .010, RED(), None)
    CT = Cat()
    CB = [(ball(cr, None, (0, 0, -30), .02), i) for i in range(16)]
    FK = fork(None, .9)
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        pl = ease(seg(u, .62, .72))
        dn = ease(seg(u, .42, .54))
        bite = seg(u, .74, .80)
        sq = .06 * math.sin(PI * bite)
        TP.location = (0, .02, lerp(.62, .28, dn) - .24 * ease(seg(u, .72, .78)) - sq)
        TP.rotation_euler = (0, lerp(-.10, .02, dn), 0)
        c0 = Vector((.10, 5.42, .855))
        tw = c0 + Vector((0, 0, 1.0 * (1 - ease(seg(u, .08, .30)))))
        c1 = Vector((1.62, 5.05, 1.05))
        J_.location = tw if pl <= 0 else c0.lerp(c1, pl) + Vector((0, -.35 * math.sin(PI * pl), .25 * math.sin(PI * pl)))
        J_.rotation_euler = (0, -.5 * math.sin(PI * pl), .3)
        h = Vector((1.72, 4.98, 1.16))
        p0, p1 = Vector(J_.location) + Vector((0, 0, .36)), h
        A.pts(ST, [p0.lerp(p1, i / 6) + Vector((0, 0, -.22 * math.sin(PI * i / 6) * (1 - pl))) for i in range(7)])
        bu(T, t, lt, b, -.45, 6.15, .05, z=.02 + .14 + .02 * abs(math.sin(8 * t)) * (u < .4), look=(.3, -.5) if u < .74 else (.5, .1), wide=1.2 if u < .80 else 1.5, brow=.8 - 1.0 * (u > .86), nod=.12 + .25 * math.sin(PI * bite), arms=(1.9 - .5 * dn + .1 * math.sin(4 * t), 1.9 - .5 * dn), blink=lt - 1.5)
        FK.location, FK.rotation_euler = (-1.25, 5.35, .98 + .03 * math.sin(5 * t)), (-.3, .25 * math.sin(5 * t), 0)
        f.R.location, f.R.rotation_euler = (1.72, 5.45, 0), (0, 0, -.55)
        f.pose(t, look=(-.7, -.1), wide=1.2, brow=.8, talk=0, blink=lt - 2.2, lean=-.10 * pl, a=(.34, -.14, .66), b=(-.20, -.44, 1.10 + .06 * pl))
        CT.put(t, (1.10, 5.45, .71), .3, .72, (-.8, .2), 1.0, lt - 2.7, .6, .1 * math.sin(3 * t), .7 * (u > .8), 0, 0)
        for o, i in CB:
            q = seg(u, .76, .96)
            a = 2.4 * i
            o.location = (.10 + .9 * math.cos(a) * q, 5.2 - .5 * q, .95 + (.8 + .3 * math.sin(3 * i)) * q - 1.6 * q * q) if 0 < q < 1 else (0, 0, -30)
        dolly(ease(u), (-.55, .85, 1.75), (.35, 1.05, 1.45), (.05, 6, 1.12), (.20, 6, 1.12), lerp(22, 24, u), (.04, -.03))
        return {}
    return anim


def s_through(S, T):
    """Very near: honey light, the piece turns slowly like a planet in the jar, small bubbles climb; Ziad's face comes close behind the glass, huge and bent, his eye goes round the piece; a tiny diver in a bell helmet (a waiter's plate) knocks on it."""
    P.air("labo53", 1.6)
    room(1, 9.0)
    table(.0, 5.2, 1.5, .62, .55)
    J_, p = mjar(0, None, 4.1)
    J_.location = (.10, 5.15, .56)
    p.scale = (.50,) * 3
    z = ziad()
    BB = [(ball(K.pbr("g_bub", (.86, .88, .62), .03, coat=1., alpha=.22), None, (0, 0, -30), .02), i * .37 % 1, i) for i in range(18)]
    # a fly in a diving bell on a thread
    DB = K.empty("dbl", (0, 0, 0))
    ball(BRAS(), DB, (0, 0, .055), (.055, .055, .055))
    cyl(BRAS(), DB, (0, 0, .008), .062, .022, n=40)
    ring(BRAS(), DB, (0, -.050, .055), .028, .008, (PI / 2, 0, 0))
    ball(IVOR(), DB, (0, -.040, .055), (.026, .016, .026))
    ball(INK(), DB, (0, -.056, .055), (.010, .006, .010))
    ball(LEATHER(), DB, (0, 0, -.055), (.045, .040, .060))
    for q in (-1, 1):
        K.tube("dba", [(q * .04, 0, -.03), (q * .085, -.03, -.03), (q * .10, -.06, -.01)], .012, LEATHER(), DB)
        K.tube("dbg", [(q * .02, 0, -.10), (q * .03, 0, -.15), (q * .035, -.02, -.165)], .013, LEATHER(), DB)
    TH = K.tube("dbt", [(0, 0, .1 * i) for i in range(5)], .006, RED(), None)
    ck = [o for o in bpy.data.objects if o.name.startswith("crk")]
    keylight(1.5, (.3, 1.6, 2.0))

    def anim(t, lt, u):
        for o in ck:
            o.location = (0, 0, .06 * ease(seg(u, 0, .1)))
        p.rotation_euler = (.25 * math.sin(.9 * t), .5 * math.sin(.7 * t), .75 * math.sin(.8 * t))
        p.location = (.012 * math.sin(1.3 * t), .02, .155 + .012 * math.sin(1.7 * t))
        for o, q0, i in BB:
            q = (.28 * t + q0) % 1
            a = 2.4 * i
            o.location = (.10 + .40 * math.cos(a) + .02 * math.sin(7 * t + i), 5.15 + .30 * math.sin(a), .64 + .90 * q)
            o.scale = (.010 + .016 * q + .006 * (i % 3),) * 3
        k = ease(seg(u, .10, .50))
        z.location = (lerp(1.35, .62, k), 6.35 - .25 * k, .16)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.36, -.40, 1.05, .5, .1), 1, yaw=.10 - .35 * k + .10 * math.sin(1.5 * t), pitch=.06, brows=1.0, blink=lt - 2.4)
        kn = max(0, math.sin(9 * t)) * (u > .5)
        c = Vector((-.20 + .05 * kn, 4.98, lerp(1.60, 1.18, ease(seg(u, .12, .45))) + .015 * math.sin(3 * t)))
        DB.location, DB.rotation_euler, DB.scale = c, (0, .15 + .12 * kn, .5), (1.15,) * 3
        A.pts(TH, [c + Vector((.01 * i, 0, .11 + (2.6 - c.z) * i / 4)) for i in range(5)])
        dolly(ease(u), (-.75, 1.75, 1.35), (.35, 1.95, 1.18), (.10, 6, 1.28), (.12, 6, 1.24), lerp(27, 30, u), (-.04, .04))
        return {}
    return anim


def s_passing(S, T):
    """The jar does not move from its shelf; the world runs past behind it: a lady with a candle, a postman, an oil lamp, a painter, a man with a gramophone horn, a telephone, a robot; the lamps above change; Burghi runs along and then back, to the jar again."""
    P.air("labo53", 1.6)
    room(4, 9.6)
    hb(O.WOOD(1), None, (0, 4.55, .86), (3.4, .26, .05), bevel=.012)
    hb(O.WOOD(2), None, (0, 4.75, .40), (3.4, .03, .42), bevel=.01)
    J_, p = mjar(3, None, 1.75)
    J_.location = (.0, 4.50, .912)
    DU = [ball(K.pbr("g_dus", (.50, .42, .27), .98, bump=1., bscale=60, alpha=.55), J_, (0, 0, -30), .05) for _ in range(5)]
    F_ = [f(1.0) if k is None else f(k, 1.0) for f, k in ((crouch, None), (postman, None), (trapper, None), (taster, 0), (doctor, None), (prof, 1), (farmer, None), (joker, None), (prof, 2))]
    PR = []
    for i, f in enumerate(F_):
        e = K.empty("prp", (0, 0, 0))
        k = i % 5
        if k == 0:
            cyl(IVOR(), e, (0, 0, .10), .025, .20, n=20)
            ball(glow("g_flm", (1, .62, .18), 1.2), e, (0, 0, .24), (.022, .022, .045))
        elif k == 1:
            V.lathe("oil", [(.0, 0), (.07, 0), (.08, .05), (.03, .10), (.06, .16), (.05, .26), (.03, .32)], BRAS(), e, n=40)
        elif k == 2:
            V.lathe("grm", [(.02, 0), (.03, .10), (.07, .22), (.20, .33), (.19, .33), (.05, .20), (.0, .02)], BRAS(), e, n=50)
            e.rotation_euler = (.9, 0, 0)
        elif k == 3:
            cyl(INK(), e, (0, 0, .03), .07, .05, n=30)
            hb(INK(), e, (0, 0, .14), (.13, .03, .025), bevel=.012)
        else:
            hb(MUST(), e, (0, 0, .11), (.13, .06, .10), bevel=.02)
            for q in (-1, 1):
                cyl(BRAS(), e, (q * .06, -.062, .12), .035, .01, (PI / 2, 0, 0), n=30)
        PR.append(e)
    b = burghi()
    LP = K.tube("lpc", [(1.0, 5.2, 4.2), (1.0, 5.2, 2.75)], .008, INK(), None)
    LA = []
    for i in range(3):
        e = K.empty("lpp", (1.0, 5.2, 2.62))
        if i == 0:
            cyl(BRAS(), e, (0, 0, 0), .10, .02)
            cyl(IVOR(), e, (0, 0, .08), .025, .14)
            ball(glow("g_flm", (1, .62, .18), 1.2), e, (0, 0, .20), (.03, .03, .06))
        elif i == 1:
            V.lathe("lpo", [(.03, .20), (.20, .06), (.20, .04), (0, .05)], K.pbr("g_lsg", (.13, .32, .11), .2, coat=1.), e, n=40)
            ball(glow("g_flm", (1, .62, .18), 1.2), e, (0, 0, .02), .05)
        else:
            ball(glow("g_glb", (1, .85, .55), 1.2), e, (0, 0, .03), .085)
            cyl(BRAS(), e, (0, 0, .13), .04, .06)
        LA.append(e)
    keylight(1.4, (0, 1.4, 2.0))

    def anim(t, lt, u):
        sp = 11.5 * ease(seg(u, .10, .95)) + .3 * u
        for i, (f, e) in enumerate(zip(F_, PR)):
            x = 2.6 + 1.42 * i - sp
            f.R.location = (x, 6.15 + .22 * (i % 2), .04 * abs(math.sin(8 * t + i)))
            f.R.rotation_euler = (0, .05 * math.sin(8 * t + i), .55)
            f.pose(t, look=(-.3 - .35 * x, -.4), wide=.9, brow=.5, talk=0, blink=(t + .5 * i) % 3.1, a=(.34, -.16, .66), b=(-.20, -.42, 1.12))
            rt = Matrix.Rotation(.55, 3, "Z")
            e.location = Vector(f.R.location) + rt @ Vector((-.20, -.47, 1.10))
        for i, e in enumerate(LA):
            on = i == min(2, int(3 * seg(u, .10, .90)))
            e.scale = (1 if on else 1e-3,) * 3
            e.rotation_euler = (0, .10 * math.sin(2.2 * t), 0)
        for i, o in enumerate(DU):
            g = ease(seg(u, .15 * i + .1, .15 * i + .35))
            o.location, o.scale = (.075 * math.cos(1.3 * i), .075 * math.sin(1.3 * i), .405), (.055 * g + 1e-4, .055 * g + 1e-4, .010 * g + 1e-4)
        p.rotation_euler = (.1 * math.sin(t), .3 * math.sin(.6 * t), .6 * math.sin(.7 * t))
        k = math.sin(PI * seg(u, .15, .85))
        bu(T, t, lt, b, -.98 - .55 * k, 5.35, .55, z=.02 + .05 * abs(math.sin(11 * t)) * (.15 < u < .85), look=(.7, 0), wide=1.5, brow=1.1, tilt=.08 * math.sin(11 * t) * (.15 < u < .85), arms=(2.1 + .4 * math.sin(11 * t), 1.6 - .4 * math.sin(11 * t)), blink=lt - 2.9)
        dolly(ease(u), (-.55, .55, 1.65), (.30, 1.25, 1.35), (-.05, 6, 1.42), (-.05, 6, 1.32), lerp(22, 27, u), (.05, -.04))
        return {}
    return anim


def s_witness(S, T):
    """A round hall: the jar sits on a witness's chair on three cushions, a swinging lamp over it; two experts lean over with ear trumpets; a needle draws a line without a bump; Ziad turns the trumpet round; the piece only turns its back."""
    P.air("labo53", 1.6)
    room(1, 8.2)
    wd = O.WOOD(2)
    X, Y_ = -.05, 5.7
    hb(wd, None, (X, Y_, .62), (.34, .32, .035), bevel=.012)
    for x, y in ((-.30, -.28), (.30, -.28), (-.30, .28), (.30, .28)):
        cyl(wd, None, (X + x, Y_ + y, .30), .032, .60)
    hb(wd, None, (X, Y_ + .31, 1.35), (.36, .035, .72), bevel=.02)
    for i, m in enumerate((RED(), MUST(), PETR())):
        ball(m, None, (X, Y_, .70 + .085 * i), (.31 - .015 * i, .28, .060))
    J_, p = mjar(3, None, 1.25)
    LM = K.empty("lmp", (X, Y_ - .1, 4.4))
    cyl(INK(), LM, (0, 0, -.7), .010, 1.4)
    V.lathe("lms", [(.04, -1.35), (.10, -1.42), (.36, -1.62), (.355, -1.63), (.05, -1.44)], PETR(), LM, n=60)
    ball(glow("g_glb", (1, .85, .55), 1.2), LM, (0, 0, -1.60), .075)
    F_ = [prof(1, 1.0), prof(2, 1.0)]
    HR = []
    for q in (-1, 1):
        e = K.empty("ear", (0, 0, 0))
        V.lathe("ear", [(.014, 0), (.018, .20), (.05, .36), (.12, .46), (.115, .46), (.03, .33), (.0, .05)], BRAS(), e, n=40)
        HR.append(e)
    # the needle that draws
    MA = K.empty("mac", (1.72, 4.75, .0))
    hb(wd, MA, (0, 0, .42), (.36, .26, .42), bevel=.02)
    cyl(IVOR(), MA, (0, -.02, .98), .155, .56, (0, PI / 2, 0), n=60)
    LI = [hb(INK(), MA, (-.24 + .035 * i, -.176, .985), (.019, .002, .006), bevel=0) for i in range(14)]
    ND = K.empty("ndl", (.25, .12, 1.22), MA)
    K.tube("ndl", [(0, 0, 0), (0, -.18, -.02), (0, -.30, -.20)], .010, BRAS(), ND)
    z = ziad()
    keylight(1.25, (0, 1.3, 2.3))

    def anim(t, lt, u):
        J_.location = (X, Y_ - .02, .925)
        J_.rotation_euler = (0, .02 * math.sin(3 * t), 0)
        p.rotation_euler = (.1 * math.sin(t), 0, .6 + PI * ease(seg(u, .74, .84)))
        LM.rotation_euler = (0, .20 * math.sin(2.0 * t) * (1 - .5 * u), 0)
        k = ease(seg(u, .16, .32))
        for i, (f, e) in enumerate(zip(F_, HR)):
            q = -1 if i == 0 else 1
            x = X + q * (1.00 - .16 * k)
            f.R.location, f.R.rotation_euler = (x, 5.75, 0), (0, -q * .05 * k, -q * .85)
            f.pose(t, look=(-q * .5, -.3), wide=1.0 + .3 * (u > .8), brow=.8, tilt=-q * .10 * k, talk=.6 * abs(math.sin(9 * t)) * (.2 < u < .42), blink=lt - 1.7 - i, a=(.30, -.36, 1.12) if q > 0 else (.34, -.14, .64), b=(-.30, -.36, 1.12) if q < 0 else (-.34, -.14, .64))
            h = Vector((x - q * .16, 5.46, 1.30))
            e.location = h
            d = (Vector((X, Y_ - .10, 1.18)) - h).normalized()
            e.rotation_euler = Vector((0, 0, 1)).rotation_difference(d).to_euler()
            e.scale = (.92,) * 3
        z.location = (-1.95, 5.35, .02)
        zi(T, t, z, (.42, -.36, 1.06 + .05 * math.sin(3 * t), .3, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.42, pitch=.03, brows=.8, blink=lt - 2.6)
        n = 14 * ((.35 * t) % 1)
        for i, o in enumerate(LI):
            o.scale.x = .019 if i < n else 1e-4
        ND.location.x = -.24 + .035 * n
        dolly(ease(u), (.55, .45, 1.70), (-.30, .85, 1.45), (-.05, 6, 1.32), (.00, 6, 1.26), lerp(21, 23, u), (.04, -.04))
        return {}
    return anim


def s_granny(S, T):
    """A rocking chair by a tiled stove: the jar sits in it with a knitted shawl, a cap and spectacles; Burghi tucks it in, brings a hot water bag, reads to it; the cat sleeps at its foot; the spectacles slide, he pushes them up with one finger."""
    P.air("kitc53", 1.6)
    room(4, 8.2)
    # stove
    hb(K.pbr("g_til", (.14, .34, .20), .25, coat=1., bump=.2, bscale=6), None, (1.75, 6.9, .95), (.52, .42, .95), bevel=.03)
    for i in range(3):
        for j in range(5):
            hb(K.pbr("g_tl%d" % ((i + j) % 2), ((.17, .38, .23), (.56, .38, .10))[(i + j) % 2], .25, coat=1.), None, (1.42 + .33 * i, 6.47, .22 + .36 * j), (.150, .012, .165), bevel=.012)
    hb(BRAS(), None, (1.75, 6.44, .62), (.27, .03, .21), bevel=.02)
    ball(glow("g_fir", (1, .42, .08), 1.2), None, (1.75, 6.41, .60), (.19, .012, .13))
    RC = K.empty("rkc", (0, 0, 0))
    wd = O.WOOD(1)
    for q in (-1, 1):
        K.tube("rkr", [(q * .36, -.62, .13), (q * .36, -.3, .03), (q * .36, .1, 0), (q * .36, .5, .05), (q * .36, .75, .15)], .030, wd, RC)
        cyl(wd, RC, (q * .36, -.28, .27), .025, .50)
        cyl(wd, RC, (q * .36, .30, .27), .025, .50)
        K.tube("rkb", [(q * .36, .30, .50), (q * .36, .38, 1.0), (q * .34, .52, 1.55)], .028, wd, RC)
        hb(wd, RC, (q * .40, .02, .82), (.045, .32, .020), bevel=.01)
        cyl(wd, RC, (q * .40, -.24, .66), .020, .32)
    hb(wd, RC, (0, 0, .50), (.38, .34, .030), bevel=.012)
    for i in range(5):
        cyl(wd, RC, (-.24 + .12 * i, .42, 1.02), .016, .92, (-.16, 0, 0))
    hb(wd, RC, (0, .53, 1.55), (.40, .035, .10), bevel=.03)
    ball(RED(), RC, (0, .02, .58), (.33, .30, .07))
    J_, p = mjar(3, RC, 1.75, lid=False)
    J_.location = (0, .02, .62)
    # shawl round the jar, with knots of wool; a cap with a frill
    n, m = 60, 9
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    fr_ = np.exp(-((np.abs(np.angle(np.exp(1j * (a + PI / 2)))) / .45) ** 2))
    rr = .255 + .07 * v + .012 * np.sin(14 * a) * v
    K.mesh("shw", np.stack([rr * np.cos(a), rr * np.sin(a) + .02, 1.10 - (.36 - .20 * fr_) * v], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("g_shw", (.50, .16, .045), .98, bump=1.6, bscale=26, col2=(.62, .36, .08), cscale=5), RC)
    ball(IVOR(), RC, (0, .03, 1.28), (.215, .215, .12))
    for i in range(18):
        q = 2 * PI * i / 18
        ball(IVOR(), RC, (.215 * math.cos(q), .03 + .215 * math.sin(q), 1.225), .038)
    ball(RED(), RC, (0, -.19, 1.31), (.05, .025, .035))
    SG = K.empty("spg", (0, -.265, 1.00), RC)
    for q in (-1, 1):
        ring(BRAS(), SG, (q * .092, 0, 0), .070, .010, (PI / 2, 0, 0))
        K.tube("spt", [(q * .165, 0, 0), (q * .24, .10, .01), (q * .26, .24, .0)], .007, BRAS(), SG)
    K.tube("spn", [(-.024, 0, .01), (0, -.01, .02), (.024, 0, .01)], .008, BRAS(), SG)
    b = burghi()
    BK = K.empty("bok", (0, 0, 0))
    for q in (-1, 1):
        o = hb(PETR(), BK, (q * .13, 0, 0), (.135, .012, .17), (0, 0, q * .35), bevel=.005)
        hb(L0.PAPR(), BK, (q * .125, -.03, 0), (.122, .014, .155), (0, 0, q * .30), bevel=.004)
    CT = Cat()
    keylight(1.3, (0, 1.5, 2.0))

    def anim(t, lt, u):
        rk = .10 * math.sin(2.1 * t)
        RC.location, RC.rotation_euler = (.42, 5.75, .02), (rk, 0, -.25)
        sl = seg(u, .18, .48) * (1 - ease(seg(u, .56, .64)))
        SG.location = (0, -.265 - .03 * sl, 1.00 - .13 * sl)
        SG.rotation_euler = (.25 * sl, .10 * sl, 0)
        p.rotation_euler = (0, 0, .3 * t)
        ps = math.sin(PI * seg(u, .50, .72))
        bu(T, t, lt, b, -.72 + .10 * ps, 5.35, .85, z=.02, look=(.7, .05 + .2 * math.sin(2 * t)), wide=.85, brow=.7, tilt=.06 * math.sin(2.1 * t), nod=.08, arms=(1.55 + .45 * ps, 1.5), blink=lt - 1.4)
        BK.location, BK.rotation_euler = (-1.02, 4.78, 1.02), (-.35, 0, .55)
        CT.put(t, (1.20, 5.05, .02), .5, .85, (0, 0), .1, .05, .2, 0, 0, .15, 0)
        dolly(ease(u), (-.60, .35, 1.75), (.45, 1.15, 1.35), (-.05, 6, 1.12), (.10, 6, 1.06), lerp(21, 25, u), (-.04, .04))
        return {}
    return anim


def s_works(S, T):
    """The sweet machine: the piece hangs over a brass funnel and one drop falls; wheels turn, bellows breathe, steam rings fly, coloured beans roll down a glass spiral into a bowl; three professors pull three levers in turn; Ziad catches a bean in his cap."""
    P.air("labo53", 1.6)
    room(3, 8.2)
    hb(RED(), None, (.0, 6.5, .95), (.95, .42, .55), bevel=.06)
    hb(BRAS(), None, (.0, 6.07, .95), (.80, .02, .42), bevel=.03)
    for x in (-.78, .78):
        cyl(BRAS(), None, (x, 6.5, .20), .06, .40)
    V.lathe("fun", [(.06, 1.48), (.08, 1.66), (.42, 1.98), (.45, 1.98), (.10, 1.62), (.08, 1.48)], COPP(), None, n=60).location = (-.45, 6.45, 0)
    WH = []
    for x, zz, r_, m in ((-.42, .98, .26, MUST()), (.06, 1.14, .18, PETR()), (.44, .92, .24, COPP())):
        e = K.empty("whl", (x, 6.00, zz))
        ring(m, e, (0, 0, 0), r_, .034, (PI / 2, 0, 0))
        cyl(m, e, (0, 0, 0), .05, .06, (PI / 2, 0, 0))
        for i in range(5):
            hb(m, e, (r_ * .5 * math.cos(2 * PI * i / 5), 0, r_ * .5 * math.sin(2 * PI * i / 5)), (r_ * .5, .012, .016), (0, -2 * PI * i / 5, 0), bevel=.003)
        for i in range(12):
            a = 2 * PI * i / 12
            hb(m, e, ((r_ + .04) * math.cos(a), 0, (r_ + .04) * math.sin(a)), (.022, .022, .022), (0, -a, 0), bevel=.004)
        WH.append((e, r_))
    CH = cyl(COPP(), None, (.55, 6.6, 1.85), .11, .75, n=40)
    hp = [Vector((1.25 + .30 * math.cos(a), 6.0 + .30 * math.sin(a), 1.62 - 1.05 * a / (6 * PI))) for a in np.linspace(0, 6 * PI, 60)]
    K.tube("spi", [(.70, 6.15, 1.42), (.95, 6.05, 1.60)] + [tuple(p) for p in hp], .050, K.pbr("g_jar", (.80, .86, .64), .04, coat=1., alpha=.10), None)
    cyl(BRAS(), None, (1.25, 6.0, .95), .035, 1.9, n=30)
    table(1.25, 5.62, .42, .30, .40)
    V.lathe("bwl", [(0, .42), (.16, .42), (.30, .60), (.285, .60), (.15, .44), (0, .44)], GOLDF(), None, n=60).location = (1.25, 5.62, 0)
    B1, r = _sweets(26, None, 2, .034)
    B2, r2 = _sweets(26, None, 4, .036)
    ho = [(r2.uniform(-.17, .17), r2.uniform(-.17, .17), .47 + .006 * i) for i in range(26)]
    PM = steak(3, None, .55)
    HK = K.tube("hok", [(-.45, 6.45, 4.2), (-.45, 6.45, 2.62)], .010, STEEL(), None)
    DP = ball(HONEY(), None, (0, 0, -30), .035)
    F_ = [prof(i, .92) for i in range(3)]
    LV = []
    for i, m in enumerate((RED(), MUST(), PETR())):
        e = K.empty("lev", (-1.85 + .44 * i, 5.62, .52))
        hb(IRON(), None, (-1.85 + .44 * i, 5.62, .26), (.07, .10, .26), bevel=.015)
        cyl(STEEL(), e, (0, 0, .28), .016, .56)
        ball(m, e, (0, 0, .58), .055)
        LV.append(e)
    PF = [Puff(8, (.66, .58, .40), .5, i) for i in range(3)]
    keylight(1.4, (0, 1.5, 2.1))

    def anim(t, lt, u):
        for e, r_ in WH:
            e.rotation_euler = (0, (1 if r_ > .2 else -1) * 1.0 * t / r_ * .5, 0)
        PM.location, PM.rotation_euler = (-.45, 6.45, 2.42 + .03 * math.sin(3 * t)), (0, .15 * math.sin(2 * t), .5 * t)
        q = (.8 * t) % 1
        DP.location = (-.45, 6.30, lerp(2.30, 1.85, q * q))
        DP.scale = (.022, .022, .034)
        n = len(hp)
        nb = 26 * seg(u, .16, 1.0)
        for i, o in enumerate(B1):
            v = (.42 * t + i / 26) % 1
            if u > .10 + .3 * v:
                x = v * (n - 1)
                k = int(x)
                o.location = hp[k].lerp(hp[min(n - 1, k + 1)], x - k)
                o.rotation_euler = (0, 0, 9 * v)
            else:
                o.location = (0, 0, -30)
        for i, o in enumerate(B2):
            o.location = (1.25 + ho[i][0], 5.62 + ho[i][1], ho[i][2] + .05) if i < nb else (0, 0, -30)
        for i, (f, e) in enumerate(zip(F_, LV)):
            s_ = .5 + .5 * math.sin(3.2 * t + 2.1 * i)
            e.rotation_euler = (-.5 + 1.0 * s_, 0, 0)
            hd = Vector((-1.85 + .44 * i, 5.62 + .58 * math.sin(.5 - 1.0 * s_), .52 + .58 * math.cos(-.5 + 1.0 * s_)))
            f.R.location, f.R.rotation_euler = (-1.98 + .44 * i, 6.22, .06 * s_), (0, 0, .05)
            f.pose(t, look=(.6, .2), wide=1.0, brow=.7, talk=0, nod=.12 * s_, blink=(t + i) % 3.3, a=(.13, max(-.52, hd.y - 6.22), hd.z + .02), b=(-.32, -.14, .64))
        for i, p_ in enumerate(PF):
            v = (.9 * t + i / 3) % 1
            p_.put(v, (.55, 6.6, 2.30 + .45 * v), .55)
        dolly(ease(u), (-.75, .35, 1.95), (.55, .85, 1.55), (-.15, 6, 1.35), (.25, 6, 1.22), lerp(20, 24, u), (.05, -.04))
        return {}
    return anim


def s_crimes(S, T):
    """One bean on a plate under a glass bell; Burghi in a yellow raincoat hood has put tape around it and a chalk ring; he looks through a lens, jumps back, blows a whistle; the cat licks the bean, her face folds like a paper bag, she walks off sideways."""
    P.air("labo53", 1.6)
    room(0, 7.8)
    rtable((.35, 5.35, 0), .60, .70)
    PL = plate(None, 1.0)
    PL.location = (.35, 5.30, .71)
    BN = ball(K.pbr("g_sw0", (.56, .060, .020), .12, coat=1.), None, (.35, 5.26, .775), (.085, .060, .055))
    CK = K.tube("chk", [(.35 + (.40 + .015 * math.sin(5 * a)) * math.cos(a), 5.32 + .38 * math.sin(a), .728) for a in np.linspace(0, 2 * PI, 40)], .009, IVOR(), None)
    PS = [(-.95, 4.75), (1.55, 4.75), (1.75, 6.15), (-1.05, 6.25)]
    for x, y in PS:
        cyl(O.WOOD(2), None, (x, y, .45), .028, .90)
        ball(RED(), None, (x, y, .93), .05)
    TP = [K.tube("tap", [(0, 0, .1 * i) for i in range(12)], .028, VANY(), None) for _ in range(4)]
    b = burghi()
    LE = K.empty("len", (0, 0, 0))
    ring(BRAS(), LE, (0, 0, 0), .16, .020, (PI / 2, 0, 0))
    ball(K.pbr("g_lnz", (.80, .86, .64), .03, coat=1., alpha=.15), LE, (0, 0, 0), (.15, .02, .15))
    cyl(O.WOOD(1), LE, (0, 0, -.28), .022, .24)
    WS = K.empty("wst", (0, 0, 0))
    cyl(BRAS(), WS, (0, 0, 0), .045, .05, (PI / 2, 0, 0), n=30)
    hb(BRAS(), WS, (0, .06, .02), (.018, .05, .014), bevel=.004)
    CT = Cat()
    keylight(1.4, (0, 1.6, 2.1))

    def anim(t, lt, u):
        for k, o in enumerate(TP):
            (x0, y0), (x1, y1) = PS[k], PS[(k + 1) % 4]
            A.pts(o, [(lerp(x0, x1, i / 11), lerp(y0, y1, i / 11), .80 - .10 * math.sin(PI * i / 11) + .02 * math.sin(3 * t + i)) for i in range(12)])
        jb = seg(u, .34, .42)
        wh = u > .46
        x = lerp(-.55, -1.00, ease(jb))
        bu(T, t, lt, b, x, lerp(5.10, 5.45, ease(jb)), .60, z=.02 + .35 * math.sin(PI * jb) + .03 * abs(math.sin(13 * t)) * (wh and u < .72), look=(.7, -.45) if u < .72 else (.6, -.1), wide=1.2 + .5 * (u > .34), brow=.3 + .8 * (u > .34), nod=.16 * (u < .34), tilt=.06 * math.sin(13 * t) * (wh and u < .72), arms=(1.75 if u < .34 else 1.2, 1.5 + .75 * wh), blink=lt - 2.0)
        LE.location, LE.rotation_euler = ((.12 + .06 * math.sin(3 * t), 4.92, 1.06), (.25, .35, .2)) if u < .34 else ((-.52, 4.9, .82), (.4, 1.2, 0))
        WS.location, WS.rotation_euler = ((x - .06, 4.92, 1.22), (0, 0, .6)) if wh else ((x - .3, 5.0, .85), (0, 0, 0))
        li = seg(u, .52, .66)
        bd = ease(seg(u, .66, .74))
        go = seg(u, .84, 1.05)
        CT.put(t, (1.05 + .9 * go, 5.12 - .3 * go, .71), -.95 * (1 - bd) - .1, .80, (-.7, -.6) if bd < .5 else (.8 * math.sin(7 * t), .6), .9 + .7 * bd * (1 - go), 9, -.8 * bd + .3, .30 * math.sin(PI * li) + .1 * bd * math.sin(30 * t), max(0, math.sin(3 * PI * li)) + .8 * bd, 0, .2 * bd * math.sin(14 * t))
        dolly(ease(u), (.55, 1.05, 1.75), (-.30, 1.15, 1.45), (.05, 6, 1.06), (.12, 6, 1.10), lerp(23, 24, u), (.04, -.05))
        return {}
    return anim


def s_nobody(S, T):
    """A long shop counter: a tower of sweets under a cloth sign; the bell rings, folk come in, taste, and leave through the window, one after another; a vulture waiter comes, sniffs, thinks, bows politely and backs out; Ziad alone, elbow on the counter, smiles at us."""
    P.air("kitc53", 1.6)
    room(2, 8.6)
    hb(O.WOOD(1), None, (.55, 5.9, .46), (1.55, .36, .46), bevel=.03)
    hb(MUST(), None, (.55, 5.53, .46), (1.40, .02, .34), bevel=.02)
    hb(O.WOOD(2), None, (.55, 5.9, .95), (1.65, .44, .035), bevel=.012)
    B_, r = _sweets(130, None, 7, .050)
    k = 0
    for lv in range(9):
        R_ = .36 * (1 - lv / 9.5)
        nn = max(1, int(2 * PI * R_ / .115))
        for ring_ in range(1 if lv > 5 else 2):
            q_ = R_ * (1 - .42 * ring_)
            for i in range(nn if ring_ == 0 else nn // 2):
                if k < 130:
                    a = 2 * PI * i / (nn if ring_ == 0 else nn // 2) + .4 * lv
                    B_[k].location = (.85 + q_ * math.cos(a), 5.82 + q_ * math.sin(a), 1.055 + .080 * lv)
                    B_[k].rotation_euler = (0, 0, a)
                    k += 1
    cyl(GOLDF(), None, (.85, 5.82, .995), .46, .025, n=70)
    # window with a frame, open to the yard's light
    hb(glow("g_win", (.95, .80, .42), .9), None, (-1.9, 8.44, 1.65), (.62, .02, .62), bevel=0)
    for a_, b_ in (((-1.9, 8.40, 2.30), (.70, .05, .05)), ((-1.9, 8.40, 1.00), (.70, .10, .05)), ((-2.55, 8.40, 1.65), (.05, .05, .70)), ((-1.25, 8.40, 1.65), (.05, .05, .70))):
        hb(O.WOOD(1), None, a_, b_, bevel=.01)
    F_ = [farmer(.95), taster(0, .95), doctor(.95), joker(.95)]
    W_ = Waiter()
    z = ziad()
    CT = Cat()
    keylight(1.4, (0, 1.6, 2.1))

    def anim(t, lt, u):
        for i, f in enumerate(F_):
            q = seg(u, .02 + .135 * i, .02 + .135 * i + .24)
            st = Vector((-.10, 5.15, 0))
            if q <= 0 or q >= 1:
                f.R.location = (0, 0, -30)
                f.pose(t)
                continue
            if q < .32:
                p, ro, ta = Vector((-3.4, 4.7, 0)).lerp(st, ease(q / .32)), 1.2, 0
            elif q < .55:
                p, ro, ta = st, 2.3 - 1.9 * ease((q - .40) / .1 if q > .40 else 0) * (q > .40), 1
            else:
                v = (q - .55) / .45
                p, ro, ta = st.lerp(Vector((-1.9, 8.2, .55)), v) + Vector((0, 0, 1.0 * math.sin(PI * v))), PI - .4, 0
            f.R.location = p + Vector((0, 0, .05 * abs(math.sin(14 * t)) * (ta == 0)))
            f.R.rotation_euler = (.5 * (q > .55), .10 * math.sin(14 * t) * (ta == 0), ro)
            f.pose(t, look=(0, 0), wide=1.0 + .6 * (q > .42), brow=1.0 - 1.8 * (q > .42), talk=.8 * ta, blink=9, a=(.12, -.40, 1.18) if ta else (.40, -.20, 1.0 + .5 * (q > .55)), b=(-.34, -.14, .64) if q < .55 else (-.40, -.20, 1.5))
        k = ease(seg(u, .60, .70))
        bk = ease(seg(u, .88, 1.02))
        bw = math.sin(PI * seg(u, .80, .90))
        W_.put(t, (lerp(-3.3, -.42, k) - 1.6 * bk, 5.05, 0), 1.15 - .2 * bk, 1.0, (.6, .1), .8 + .5 * (u > .74), lt - 4.0, .3 - .8 * (u > .74), 0, .7 * bw, 0, .15 * math.sin(8 * t) * (.70 < u < .78), 0, 9 * t if (0 < k < 1 or bk > 0) else None)
        z.location = (1.72, 6.75, .06)
        zi(T, t, z, (.32, -.42, 1.02, -.3, .1), (-.34, -.44, 1.02, .2, .1), 1, yaw=-.35 * (u < .86), pitch=.05, tilt=.07, brows=.5 + .4 * (u > .86), blink=lt - 2.2)
        CT.put(t, (1.75, 5.62, .985), -.2, .62, (-.7, .1), .7, lt - 1.8, .1, 0, 0, 0, 0)
        dolly(ease(u), (-.55, .15, 1.85), (.45, .75, 1.55), (-.10, 6, 1.12), (.20, 6, 1.18), lerp(20, 22, u), (-.05, .04))
        return {}
    return anim
