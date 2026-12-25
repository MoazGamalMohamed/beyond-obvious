"""FILM 51, scene 4: spines as tall as a man.

Lines: 0 Z in 1912 a collector of bones found something strange! | 1 B he found it? great! the report is closed! | 2 Z not yet! the bones came to a scholar named Stromer! | 3 B and what did he see in the crate? | 4 Z a long jaw... teeth... and spines about two metres long! | 5 B perhaps this is a giraffe upside down! | 6 Z no, a dinosaur nobody had seen the like of before! | 7 B and where is his head? where are his legs? | 8 Z they did not find them! so he imagined the rest!"""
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
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, clerk, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman, ziad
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
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Scientific American"), (4, 4, "Scientific American"), (8, 8, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_find)), dict(t0=w(1) - .3, f=live(s_close)), dict(t0=w(2) - .3, f=live(s_train)), dict(t0=w(3) - .3, f=live(s_crate)),
            dict(t0=w(4) - .3, f=live(s_parts)), dict(t0=w(5) - .3, f=live(s_giraffe)), dict(t0=w(6) - .3, f=live(s_unique)), dict(t0=w(7) - .3, f=live(s_missing)),
            dict(t0=w(8) - .3, f=live(s_imagine))]


def s_find(S, T):
    """A white-hot plain, one tent; the collector brushes sand away with a broom, and up out of the ground, one after another, a fence of enormous blades rises around him; his hat flies up; the shadow of the row creeps over the tent."""
    P.air("sand51", 1.4)
    h = dunes(0, 11, (1.2, 26), (-14, 14), .10)
    TN = K.empty("ten", (3.6, 10.5, 0))
    K.mesh("ten", np.array([(-1.5, -.9, 0), (1.5, -.9, 0), (0, -.9, 1.9), (-1.5, 1.2, 0), (1.5, 1.2, 0), (0, 1.2, 1.9)]), [(0, 2, 5, 3), (1, 4, 5, 2)], IVOR(), TN, smooth=False)
    K.mesh("ten", np.array([(-1.5, -.88, 0), (1.5, -.88, 0), (0, -.88, 1.9)]), [(0, 1, 2)], LEATHER(), TN, smooth=False)
    f = person("mason", bag=True)
    HT = K.empty("hat", (0, 0, 0))
    V.lathe("hat", [(.42, .0), (.43, .015), (.27, .03), (.25, .15), (.16, .22), (0, .23)], IVOR(), HT, n=50)
    V.lathe("hat", [(.273, .035), (.262, .085)], S0.TOM(), HT, n=50)
    BR = K.empty("bro", (0, 0, 0))
    K.tube("bro", [(0, 0, .55), (0, 0, 0)], .018, O.WOOD(2), BR)
    K.prim("cone", "bro", MUST(), BR, loc=(0, 0, -.10), radius1=.12, radius2=.03, depth=.22, vertices=24)
    SP = [spine(None, (0, 0, -9), 1.45 + .75 * math.sin(PI * (i + .6) / 8.2), (.05, .06 * (i - 3.5), 0)) for i in range(8)]
    r = random.Random(3)
    SA = [(ball(DUNE(), None, (0, 0, -9), r.uniform(.03, .07)), r.randrange(8), r.uniform(-1, 1), r.uniform(.5, 1.2)) for _ in range(40)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        for i, E in enumerate(SP):
            a = .28 + .055 * i
            q = ease(seg(u, a, a + .14))
            x = -1.9 + .66 * i
            E.location = (x, 7.6, h(x, 7.6) - 2.6 + 2.62 * q)
            E.rotation_euler = (.05, .06 * (i - 3.5) + .03 * math.sin(30 * t) * (0 < q < 1), 0)
        for o, i, q, v in SA:
            e = seg(u, .28 + .055 * i, .44 + .055 * i)
            o.location = (-1.9 + .66 * i + .5 * q * e, 7.4, h(0, 7.4) + 1.5 * v * e - 2.0 * e * e) if 0 < e < 1 else (0, 0, -9)
        su = ease(seg(u, .34, .44))
        sw = math.sin(8 * t) * (1 - su)
        f.R.location = (-1.35, 5.3, h(-1.35, 5.3) + .25 * math.sin(PI * seg(u, .34, .50)))
        f.R.rotation_euler.z = lerp(.45, -.05, su)
        a_ = (.40 + .12 * sw, -.40, lerp(.55, .80, su))
        f.pose(t, (.6 * su, lerp(-.8, .7, su)), lerp(.2, 1.2, su), lerp(.1, 1., su), 0, lerp(.22, -.10, su), 0, lerp(.22, -.04, su), 0, lt - 1.1, a=a_, b=(-.42, -.24, lerp(.55, 1.18, su)))
        bpy.context.view_layer.update()
        BR.matrix_world = f.B.matrix_world @ Matrix.Translation(a_) @ Matrix.Rotation(.3 * sw, 4, "Y")
        fl = seg(u, .36, .62)
        if fl <= 0:
            HT.matrix_world = f.H.matrix_world @ Matrix.Translation((0, 0, .21))
        else:
            p = f.H.matrix_world @ Vector((0, 0, .23))
            HT.location = p + Vector((-.3 * fl, 0, 4 * 1.0 * fl * (1 - fl)))
            HT.rotation_euler = (0, 6.283 * fl, 0)
            HT.scale = (.95,) * 3
        dolly(ease(u), (-.2, .4, .85), (-.75, -1.0, 1.55), (-.85, 6, .85), (.20, 7, 1.35), lerp(28, 22, ease(u)), (.05, -.05))
        return {}
    return anim


def s_close(S, T):
    """The office: Burghi leaps on a tower of ledgers and swings the stamp like a hammer thrower: down it comes; Ziad's hand with a cushion is quicker; the stamp sinks into the cushion; feathers."""
    P.air("offi51", 1.3)
    shelves(8.0, -6, 6, seed=61)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(5.4, 2.3, .62, 0)
    RP = Report(None, .95)
    CU = ball(MUST(), None, (0, 0, 0), (.38, .24, .10))
    ST = stamp(None, 2.0)
    BK = [hb((S0.TOM(), PETR(), LEATHER(), OLIV())[i % 4], None, (1.15 + .05 * math.sin(3 * i), 4.55, .07 + .14 * i), (.40, .28, .062), (0, 0, .12 * math.sin(5 * i)), bevel=.012) for i in range(5)]
    del BK
    z = ziad((0, 0, 0))
    b = clerk()
    r = random.Random(9)
    FE = [(ball(IVOR(), None, (0, 0, -9), (.05, .008, .018)), r.uniform(-1, 1), r.uniform(.4, 1.3), r.uniform(-1, 1)) for _ in range(34)]
    keylight(1.35, (0, 2.2, 1.6))

    def anim(t, lt, u):
        RP.put((.05, 5.25, .69), (-1.45, 0, .05), 1, 0)
        w = seg(u, .10, .50)
        dn = ease(seg(u, .50, .56))
        a = 4 * PI * ease(w)
        up = Vector((.75 + .55 * math.cos(a) * w, 4.6, 1.95 + .35 * math.sin(a) * w))
        top = up.lerp(Vector((.05, 5.15, .92)), dn)
        ST.location, ST.rotation_euler = top, (0, (.5 * math.sin(a)) * (1 - dn), 0)
        c = ease(seg(u, .44, .52))
        sq = math.exp(-6 * max(0, u - .56) * 3) * (u > .55)
        CU.location, CU.scale = (lerp(-1.2, .05, c), lerp(5.6, 5.20, c), lerp(1.15, .80, c)), (.38 + .08 * sq, .24, .10 - .05 * sq)
        z.location = (-1.05, 6.05, 0)
        zi(T, t, z, (lerp(.35, .72, c), lerp(-.30, -.62, c), lerp(1.15, .92, c), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.38, pitch=.14 * c, lean=.10 * c, brows=lerp(1.1, .3, c), blink=lt - 2.9)
        bu(T, t, lt, b, 1.15, 4.55, -.55, z=.70 + .25 * math.sin(PI * seg(u, .48, .56)), look=(-.6, lerp(.4, -.6, dn)), wide=1.2, brow=lerp(.7, 1.3, seg(u, .58, .66)), tilt=.20 * math.sin(a) * (1 - dn), arms=(1.6, lerp(2.5, 1.2, dn)), blink=lt - 1.0)
        for o, q, v, s in FE:
            e = seg(u, .56, 1.15)
            o.location = (.05 + 1.5 * q * min(1, 2.2 * e), 5.0 + .4 * s, .85 + 2.2 * v * min(1, 2.5 * e) * (1 - .55 * e) + .08 * math.sin(9 * e + 5 * q)) if e > 0 else (0, 0, -9)
            o.rotation_euler = (3 * e * s, 4 * e + q, 5 * e * q)
        dolly(u, (-.75, .35, 1.45), (.35, .85, 1.55), (.0, 5.4, 1.25), (.10, 5.4, 1.15), lerp(24, 26, u), (.05, -.06))
        return {}
    return anim


def s_train(S, T):
    """Ink and parchment: a small steam engine crosses the whole map on a drawn line, over paper hills and a paper sea on a paper bridge; on its only wagon a crate twice its size; at the end stands Stromer on the platform and waves a handkerchief."""
    P.air("inkp51", 1.4)
    pm = K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6)
    hb(pm, None, (0, 7, -.05), (12, 7, .05), bevel=0)
    r = random.Random(4)
    for j in range(3):
        n = 60
        x = np.linspace(-9, 9, n)
        y0 = .5 + .35 * j + .32 * np.sin(.9 * x + 2 * j) + .16 * np.sin(2.3 * x + j)
        K.mesh("hil", np.concatenate([np.stack([x, 0 * x + 9.6 - .8 * j, 0 * x - .1], -1), np.stack([x, 0 * x + 9.6 - .8 * j, 1.9 - .55 * j + .8 * (y0 - .5)], -1)]), OK.grid(n, 2), (LEATHER(), MUST(), K.pbr("b_cpp", (.52, .23, .070), .9))[j], None)
        K.tube("hil", [(x[i], 9.57 - .8 * j, 1.9 - .55 * j + .8 * (y0[i] - .5)) for i in range(0, n, 2)], .016, INK(), None)
    # the line: a bridge over a blue-green strip
    hb(PETR(), None, (-.6, 6.6, .005), (1.7, 1.6, .006), bevel=0)
    for i in range(5):
        for a in range(8):
            K.tube("wav", [(-2.0 + .38 * a, 5.3 + .45 * i, .02), (-1.9 + .38 * a, 5.3 + .45 * i, .07), (-1.8 + .38 * a, 5.3 + .45 * i, .02)], .010, IVOR(), None)
    hb(O.WOOD(0), None, (0, 6.4, .60), (9, .26, .03), bevel=0)
    for q in (-1, 1):
        cyl(INK(), None, (0, 6.4 + .16 * q, .65), .018, 18, (0, PI / 2, 0), n=12)
    for i in range(19):
        hb(O.WOOD(1), None, (-8.5 + .95 * i, 6.4, .28), (.05, .20, .30), bevel=.004)
    EN = K.empty("eng", (0, 0, 0))
    cyl(PETR(), EN, (-.05, 0, .42), .20, .80, (0, PI / 2, 0), n=40)
    hb(S0.TOM(), EN, (-.50, 0, .52), (.20, .22, .32), bevel=.02)
    hb(INK(), EN, (-.50, -.225, .62), (.10, .004, .10), bevel=0)
    hb(S0.TOM(), EN, (-.50, 0, .87), (.26, .26, .025), bevel=.01)
    cyl(INK(), EN, (.22, 0, .74), .065, .30, n=24)
    V.lathe("eng", [(.06, .86), (.11, .95), (.10, .97)], BRAS(), EN, n=24).location.x = .22
    ball(BRAS(), EN, (-.05, 0, .66), (.08, .08, .09))
    WH = []
    for x in (-.50, -.12, .24):
        for q in (-1, 1):
            w = cyl(INK(), EN, (x, q * .20, .16), .155, .05, (PI / 2, 0, 0), n=30)
            WH.append(w)
            hb(BRAS(), w, (0, 0, .03 * -q), (.12, .014, .006), bevel=0)
    WG = K.empty("wag", (0, 0, 0))
    hb(LEATHER(), WG, (0, 0, .30), (.85, .24, .05), bevel=.01)
    for x in (-.6, .6):
        for q in (-1, 1):
            WH.append(cyl(INK(), WG, (x, q * .20, .15), .14, .05, (PI / 2, 0, 0), n=30))
    CR = crate(WG, 1.5)
    CR.location = (0, 0, .36)
    for i in range(4):
        spine(CR, (-.30 + .19 * i, 0, .25), .95 + .2 * (i % 2), (0, .20 * (i - 1.5), 0))
    straw(CR, (0, 0, .42), n=46)
    PF = [(ball(IVOR(), None, (0, 0, -9), .1), i / 14) for i in range(14)]
    f = stromer()
    hb(O.WOOD(1), None, (4.3, 5.6, .30), (1.2, .9, .30), bevel=.02)
    HK = K.mesh("hk", np.zeros((36, 3)), OK.grid(6, 6), IVOR(), None)
    X, Z_ = np.meshgrid(np.linspace(0, 1, 6), np.linspace(0, -1, 6))
    keylight(1.35, (0, 1.6, 2.0))
    del r

    def anim(t, lt, u):
        x = lerp(-5.6, 1.75, ease(seg(u, -.05, .92)))
        bo = .02 * abs(math.sin(13 * t))
        EN.location, WG.location = (x + .95, 6.4, .68 + bo), (x - .72, 6.4, .68 + .8 * bo)
        for w in WH:
            w.rotation_euler = (PI / 2, 0, 0)
            w.rotation_euler.rotate_axis("Z", -5 * x)
        CR.rotation_euler = (0, .035 * math.sin(6 * t), 0)
        for o, p in PF:
            e = (.7 * t + p) % 1
            o.location = (x + 1.17 - 1.9 * e, 6.45, 1.68 + 1.1 * e)
            o.scale = (.06 + .24 * e,) * 3
        f.R.location, f.R.rotation_euler.z = (4.05, 5.7, .60), -.55
        wv = math.sin(6 * t)
        P1 = (-.46 + .10 * wv, -.26, 1.30)
        f.pose(t, (-.5, .1), .5, .8, 0, 0, .05 * wv, 0, 0, lt - 1.4, a=(.40, -.30, .62), b=P1)
        bpy.context.view_layer.update()
        p = f.B.matrix_world @ Vector(P1)
        A.put(HK, np.stack([p.x - .34 * X - .05 * wv, p.y - .04 + .05 * np.sin(5 * X + 8 * t) * X, p.z + .30 * Z_ + .06 * np.sin(4 * X + 9 * t) * X + .05], -1).reshape(-1, 3))
        dolly(ease(u), (-2.0, -.1, 1.45), (1.6, -.5, 1.55), (-2.4, 6.4, 1.10), (1.75, 6.4, 1.15), lerp(25, 24, u), (-.05, .05))
        return {}
    return anim


def s_crate(S, T):
    """A study by lamp light: the crate stands like a sleeping animal; two iron hands lift the lid with a crowbar; golden light and straw; Stromer's spectacles become two bright discs; Burghi peeps out from under the table."""
    P.air("nite51", 1.45)
    room(1, 8.0, 3)
    TB_ = table(0, 5.6, 1.7, .62, .70)
    del TB_
    C = crate(None, 1.55)
    C.location = (.15, 5.6, .72)
    straw(C, (0, 0, .36), n=70)
    LD = K.empty("lid", (.15 - .78, 5.6, 1.56))
    for i in range(4):
        hb(O.WOOD(1 + i % 2), LD, (.78, -.36 + .24 * i, .02), (.80, .11, .02), bevel=.006)
    for q in (.2, 1.36):
        hb(O.WOOD(0), LD, (q, 0, .055), (.06, .48, .016), bevel=.004)
    GL = ball(glow("b_gld", (1, .70, .26), 1.1), C, (0, 0, .30), (.40, .22, .06))
    LI = K.light("POINT", (.15, 5.45, 1.55), 1, (1, .72, .34), .2)
    f = stromer(1.05)
    SPX = []
    for q in (-1, 1):
        SPX.append(cyl(glow("b_spk", (1, .74, .32), 1.0), f.H, (q * .105, -.320, .185), .088, .004, (PI / 2, 0, 0), n=40))
    b = clerk()
    CB = K.empty("crw", (0, 0, 0))
    K.tube("crw", [(0, 0, .55), (0, 0, 0), (.02, 0, -.10), (.10, 0, -.14)], .022, IRON(), CB)
    r = random.Random(3)
    DU = [(ball(MUST(), None, (0, 0, -9), .010), r.uniform(-.7, .7), r.random(), r.uniform(-.3, .3)) for _ in range(50)]
    K.light("POINT", (-2.4, 4.6, 2.6), 170, (1, .78, .46), .2)
    keylight(1.05, (0, 2.0, 1.7))

    def anim(t, lt, u):
        op = ease(seg(u, .30, .52))
        jr = .03 * math.sin(26 * t) * seg(u, .08, .14) * (1 - seg(u, .28, .32))
        LD.rotation_euler = (0, -1.95 * op - .05 * seg(u, .1, .28) + jr, 0)
        LI.data.energy = 90 * op * (1 + .1 * math.sin(9 * t))
        GL.scale = (.40 * max(.01, op), .22, .06)
        CB.location, CB.rotation_euler = (lerp(.98, 1.9, op), 5.05, lerp(1.62, 1.0, op) - (9 if u > .6 else 0)), (0, .9 - .8 * seg(u, .08, .3) - jr * 4, 0)
        f.R.location, f.R.rotation_euler.z = (1.75, 5.55, .12), -.72
        ln = ease(seg(u, .46, .66))
        f.pose(t, (-.6, -.5), .4 + .9 * ln, .5 + .5 * ln, 0, .18 * ln, 0, .12 * ln, 0, lt - 9, a=(.34, -.30, lerp(.80, .62, ln)), b=(-.44, -.34, lerp(.95 + jr * 2, .74, ln)))
        for o in SPX:
            k = ease(seg(u, .52, .60))
            o.scale = (max(.001, k),) * 2 + (1,)
        for o, x, p, y in DU:
            e = (.35 * t + p) % 1
            o.location = (.15 + x * (1 + .5 * e), 5.6 + y, 1.45 + 1.2 * e) if op > .5 else (0, 0, -9)
        q = ease(seg(u, .10, .24))
        bu(T, t, lt, b, -1.75, lerp(5.3, 4.55, q), .55, z=-.62 + .62 * ease(seg(u, .40, .56)), look=(.75, .5), wide=1.2 + .3 * op, brow=.9 + .3 * op, tilt=.06 * math.sin(3 * t), arms=(1.6, 1.8), blink=lt - 2.3)
        dolly(ease(u), (.75, .55, 1.55), (-.35, .95, 2.05), (.10, 5.6, 1.35), (.10, 5.6, 1.45), lerp(25, 26, u), (.04, -.05))
        return {}
    return anim


def s_parts(S, T):
    """The bones come out and hang themselves in the air, sorted: jaw, a row of teeth like a xylophone, then the spines, one, two, three; the last one shoots through the ceiling; plaster falls; Ziad plays the teeth with a little mallet."""
    P.air("offi51", 1.35)
    hb(K.pbr("b_wgr", (.10, .115, .050), .9, bump=.2, bscale=14), None, (0, 8.2, 2.6), (9, .05, 3.0), bevel=0)
    for i in range(24):
        hb(K.pbr("b_wg2", (.125, .140, .062), .9), None, (-6.9 + .6 * i, 8.14, 2.6), (.10, .006, 3.0), bevel=0)
    hb(O.WOOD(1), None, (0, 8.1, .5), (9, .05, .5), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(IVOR(), None, (0, 6, 3.62), (9, 3, .06), bevel=0)
    JW = K.empty("jaw", (0, 0, 0))
    K.tube("jaw", [(-.62, 0, .05), (-.2, 0, -.04), (.25, 0, -.03), (.62, 0, .03), (.74, 0, .08)], .105, BONE(), JW, [1.3, 1.0, .72, .85, .5])
    for i in range(9):
        K.prim("cone", "jaw", IVOR(), JW, loc=(-.18 + .10 * i, -.03, .09 + .01 * (i % 2)), radius1=.026, radius2=.004, depth=.13, vertices=14)
    TT = []
    for i in range(7):
        E = K.empty("xyl", (0, 0, 0))
        L_ = .46 - .04 * i
        K.tube("xyl", [(0, 0, 0), (.012, 0, -.5 * L_), (.03, 0, -L_)], .052, K.pbr("a_tth", (.62, .36, .10), .22, coat=.8, bump=.2, bscale=20, col2=(.30, .15, .04), cscale=4), E, [1.1, .85, .12])
        K.tube("xyl", [(0, 0, .02), (0, 0, .32)], .006, LEATHER(), E)
        TT.append((E, i))
    hb(BRAS(), None, (-1.0, 5.4, 2.03), (.86, .015, .015), bevel=0)
    SPS = [spine(None, (0, 0, -9), 1.75 + .20 * i) for i in range(4)]
    r = random.Random(2)
    PL = [(ball(IVOR(), None, (0, 0, -9), r.uniform(.03, .10)), r.uniform(-.6, .6), r.uniform(0, 1), r.uniform(-.3, .3)) for _ in range(22)]
    ML = K.empty("mal", (0, 0, 0))
    K.tube("mal", [(0, 0, 0), (0, 0, .34)], .012, O.WOOD(2), ML)
    ball(S0.TOM(), ML, (0, 0, .36), .045)
    z = ziad((0, 0, 0))
    keylight(1.35, (0, 2.0, 1.8))

    def anim(t, lt, u):
        q = ease(seg(u, .02, .16))
        JW.location, JW.rotation_euler = (-1.0, 5.6, lerp(-.5, 2.55, q) + .03 * math.sin(2 * t)), (0, .06 * math.sin(1.7 * t), .3 * (1 - q))
        k = 9 * t
        for E, i in TT:
            a = ease(seg(u, .18 + .02 * i, .26 + .02 * i))
            hit = max(0, math.sin(k / 2 - .9 * i)) ** 12
            E.location, E.rotation_euler = (-1.72 + .24 * i, 5.4, lerp(3.3, 1.70, a)), (0, .22 * hit * math.sin(30 * t), 0)
        for i, E in enumerate(SPS):
            a = seg(u, .46 + .09 * i, .56 + .09 * i)
            E.location = (.55 + .62 * i, 5.9, -2.6 + 2.62 * ease(a) + .85 * (i == 3) * ease(seg(u, .84, .92)))
            E.rotation_euler = (0, .03 * math.sin(2 * t + i), 0)
        for o, x, p, y in PL:
            e = seg(u, .86 + .05 * p, 1.02 + .05 * p)
            o.location = (2.42 + x * (1 + e), 5.8 + y, 3.55 - 3.5 * e * e) if e > 0 else (0, 0, -9)
        z.location = (-2.35, 4.7, 0)
        m = .10 * math.sin(k)
        P1 = (.62 + .28 * math.sin(k / 6), -.34, 1.22 + m)
        zi(T, t, z, P1 + (.1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=-.08, lean=.04, brows=1., blink=lt - 1.6)
        ML.location, ML.rotation_euler = Vector(z.location) + Vector((P1[0], P1[1] - .02, P1[2])), (-.3, .5 + 2 * m, 0)
        dolly(ease(u), (-1.0, .7, 1.55), (.55, .1, 1.55), (-.95, 5.8, 1.75), (.30, 6, 1.75), lerp(26, 22, u), (.05, -.05))
        return {}
    return anim


def s_giraffe(S, T):
    """Burghi's drawing on a blackboard comes alive: a giraffe that stands on its head, the spines are its legs; it is terribly embarrassed; the customer looks at the drawing, then at his own feet."""
    P.air("offi51", 1.3)
    shelves(8.4, -6, 6, seed=67)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(K.pbr("b_bbd", (.020, .060, .048), .8, bump=.2, bscale=10), None, (.15, 6.8, 1.85), (1.55, .04, 1.25), bevel=.01)
    for q in (-1, 1):
        hb(O.WOOD(2), None, (.15 + 1.60 * q, 6.76, 1.85), (.06, .07, 1.33), bevel=.012)
        hb(O.WOOD(2), None, (.15, 6.76, 1.85 + 1.30 * q), (1.66, .07, .06), bevel=.012)
    G_ = K.empty("gir", (.15, 6.66, 0))
    gm, gs = MUST(), LEATHER()
    bd = K.tube("gir", [(-.42, 0, 1.62), (0, 0, 1.68), (.42, 0, 1.60)], .24, gm, G_, [1.0, 1.15, .95])
    bd.scale.y = .25
    LG = [(K.tube("gir", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .048, BONE(), G_, [1.3, .9, 1.1]), x) for x in (-.42, -.20, .20, .42)]
    NK = K.tube("gir", [(.42, 0, 1.55), (.50, 0, 1.2), (.40, 0, .95)], .10, gm, G_, [1.2, .95, .8])
    HD = K.empty("gih", (.32, -.03, .92), G_)
    ball(gm, HD, (-.06, 0, 0), (.20, .05, .11))
    ball(gs, HD, (-.22, -.02, -.01), (.07, .045, .075))
    for q in (0, .10):
        K.tube("gih", [(.04 + q, 0, -.08), (.06 + q, 0, -.20)], .016, gs, HD)
        ball(gs, HD, (.06 + q, 0, -.21), .028)
    ge = Eyes(HD, (.0, -.06, .05), .60, .085, lid=gm)
    for i in range(12):
        a = random.Random(i)
        ball(gs, G_, (a.uniform(-.48, .48), -.065, 1.64 + a.uniform(-.15, .15)), (.05, .008, .04))
    b = clerk()
    CK = cyl(IVOR(), None, (0, 0, 0), .022, .14, n=20)
    Sp = Spino("croc", "short", "thin")
    keylight(1.35, (0, 2.2, 1.7))

    def anim(t, lt, u):
        g = ease(seg(u, .05, .30))
        for i, (o, x) in enumerate(LG):
            q = ease(seg(u, .08 + .06 * i, .20 + .06 * i))
            s = .14 * math.sin(5 * t + 1.7 * i) * seg(u, .4, .5)
            A.pts(o, [(x, 0, 1.75), (x * 1.05 + .4 * s, 0, 1.75 + .50 * q), (x * 1.12 + s, 0, 1.75 + 1.0 * q)])
        w = .05 * math.sin(3 * t)
        A.pts(NK, [(.42, 0, 1.55), (.52 + w, 0, 1.24), (.36 + w, 0, .98)])
        HD.location = (.32 + w, -.03, .92)
        HD.rotation_euler = (0, .10 * math.sin(3 * t), 0)
        G_.scale = (g, 1, 1)
        ge.put((-.3 + .5 * math.sin(1.5 * t), .3), 1.3, lt - 2.1, 1.2)
        bu(T, t, lt, b, -1.85, 5.6, lerp(.75, .15, seg(u, .45, .55)), z=.0, look=(.6, .4), wide=1.1, brow=.8, tilt=.07 * math.sin(3 * t), arms=(1.5, 2.2 + .15 * math.sin(16 * t) * (u < .4)), blink=lt - 1.2)
        CK.location = (-1.28, 5.35, 1.55 + .05 * math.sin(16 * t) * (u < .4))
        CK.rotation_euler = (.6, .5, 0)
        dn = ease(seg(u, .60, .74))
        Sp.put(t, (4.55, 5.9, 0), PI, 1.42, .05, (.60, .46 - .20 * dn, -.10 - .45 * dn), 0, (lerp(-.6, -.1, dn), lerp(.2, -.8, dn)), 1.2, lt - 1.7, 1.3, .08)
        dolly(u, (-.35, .75, 1.75), (.45, .15, 1.45), (.05, 6.4, 1.75), (.35, 6.4, 1.55), lerp(26, 23, u), (.06, -.06))
        return {}
    return anim


def s_unique(S, T):
    """The book of all animals flips its pages in the wind, rhino, bird, fish, crocodile, silhouettes: at the end a page with nothing on it but a question; Stromer dips the pen and draws a sail around the emptiness."""
    P.air("inkp51", 1.35)
    hb(K.pbr("b_dsk", (.16, .085, .034), .6, coat=.3, bump=.5, bscale=8), None, (0, 5.5, .30), (5, 3, .30), bevel=.02)
    BKL = K.empty("bok", (.05, 5.7, 1.62))
    BKL.rotation_euler = (-.12, 0, 0)
    hb(LEATHER(), BKL, (0, .06, 0), (1.72, .03, 1.02), bevel=.02)
    for q in (-1, 1):
        hb(IVOR(), BKL, (q * .82, .015, 0), (.80, .025, .95), bevel=.004)
    n, k = 16, 3
    X, V_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, k))
    PG = [K.mesh("lef", np.zeros((n * k, 3)), OK.grid(n, k), IVOR() if i % 2 else PAPR(), BKL) for i in range(6)]
    # pictures on the left page, one after another, cut out of ink
    AN = []
    e0 = K.empty("an0", (-.82, -.035, 0), BKL)                       # a fish
    ball(INK(), e0, (0, 0, 0), (.38, .006, .20))
    K.mesh("an0", np.array([(.30, 0, 0), (.58, 0, .22), (.58, 0, -.22)]), [(0, 1, 2)], INK(), e0, smooth=False)
    AN.append(e0)
    e1 = K.empty("an1", (-.82, -.035, 0), BKL)                       # a bird
    ball(INK(), e1, (0, 0, .05), (.26, .006, .19))
    ball(INK(), e1, (-.24, 0, .27), (.11, .006, .11))
    K.mesh("an1", np.array([(-.33, 0, .31), (-.33, 0, .22), (-.52, 0, .25)]), [(0, 1, 2)], INK(), e1, smooth=False)
    K.mesh("an1", np.array([(.15, 0, .10), (.52, 0, .20), (.50, 0, .02)]), [(0, 1, 2)], INK(), e1, smooth=False)
    for q in (-.05, .06):
        K.tube("an1", [(q, 0, -.1), (q, 0, -.42), (q - .10, 0, -.44)], .012, INK(), e1)
    AN.append(e1)
    e2 = K.empty("an2", (-.82, -.035, 0), BKL)                       # an elephant
    ball(INK(), e2, (.08, 0, .10), (.38, .006, .27))
    ball(INK(), e2, (-.32, 0, .18), (.19, .006, .19))
    K.tube("an2", [(-.45, 0, .14), (-.56, 0, -.10), (-.50, 0, -.34)], .055, INK(), e2, [1.2, .9, .6]).scale.y = .1
    for x in (-.18, .02, .20, .36):
        hb(INK(), e2, (x, 0, -.25), (.06, .004, .20), bevel=0)
    AN.append(e2)
    MI = Spino("none", "short", "thin", par=BKL)
    f = stromer(1.05)
    PN = K.empty("pen", (0, 0, 0))
    K.tube("pen", [(0, 0, 0), (.10, -.06, .14), (.30, -.18, .42)], .020, S0.TOM(), PN, [.2, 1, .7])
    n2 = 30
    QL = K.tube("sai", [(0, 0, .1 * i) for i in range(n2)], .020, S0.TOM(), BKL)
    keylight(1.3, (0, 2.0, 2.0))

    def anim(t, lt, u):
        for i, o in enumerate(PG):
            a = seg(u, .03 + .085 * i, .16 + .085 * i)
            th = PI * ease(a)
            be = .5 * math.sin(PI * a)
            A.put(o, np.stack([.03 + 1.56 * X * np.cos(th + be * X) * 1.0, -.03 - .004 * (i if a < .5 else 6 - i) * 0 - (.012 + .004 * i if a >= 1 else .012 + .004 * (6 - i)) - 1.56 * X * abs(math.sin(th)) * .9 * np.cos(.4 * X), .93 * V_ + .06 * math.sin(PI * a) * X], -1).reshape(-1, 3))
        for i, e in enumerate(AN):
            on = .10 + .17 * i < u < .27 + .17 * i
            e.location = (-.82, -.075, 0) if on else (0, 0, -30)
            e.scale = (1 + .04 * math.sin(6 * t),) * 3
        on = seg(u, .64, .70)
        MI.put(t, (-1.28, -.10, -.58) if on > 0 else (0, 0, -30), 0, .56 * max(.01, on), .05, (.4, .4, 0), tail=.03)
        MI.B.children[0].hide_render = False
        s = ease(seg(u, .72, .94))
        pts = [(-1.30 + .62 * 1.0 * (i / (n2 - 1)) * s, -.16, -.17 + .54 * math.sin(PI * (i / (n2 - 1)) * s) ** .7) for i in range(n2)]
        A.pts(QL, pts if s > 0 else [(0, 0, -30 - .1 * i) for i in range(n2)])
        BKL.location = (.05, 5.7, 1.62)
        bpy.context.view_layer.update()
        tip = BKL.matrix_world @ Vector(pts[-1]) if s > 0 else Vector((1.05, 4.9, 1.35 + .03 * math.sin(4 * t)))
        PN.location = tip
        f.R.location, f.R.rotation_euler.z = (2.35, 5.0, .15), -.75
        h_ = f.R.matrix_world.inverted() @ (tip + Vector((.30, -.18, .42)))
        L_ = Vector((-.30, -.40, 1.0))
        P1 = tuple(L_.lerp(h_, .0 if s <= 0 else .35))
        f.pose(t, (-.7, .2), .7, .7, 0, 0, .04 * math.sin(2 * t), .05, 0, lt - 1.8, a=(.34, -.28, .70), b=P1)
        dolly(ease(u), (.55, .35, 1.75), (-.55, 1.15, 1.75), (.30, 5.7, 1.55), (-.25, 5.7, 1.58), lerp(24, 27, u), (-.04, .04))
        return {}
    return anim


def s_missing(S, T):
    """The bones hang together in the shape of him in the dark hall, but the neck ends in nothing and under the hips there is air: Burghi comes with a pumpkin on a pole and holds it where the head should be, and two table legs."""
    P.air("nite51", 1.5)
    room(0, 8.6, 5)
    BN = Bones(None, 1.0, K.pbr("b_bo2", (.86, .70, .42), .5, coat=.3, bump=.4, bscale=15))
    WI = [K.tube("wir", [(x, 6.3, 2.4), (x, 6.3, 5.5)], .008, BRAS(), None) for x in (-.9, .1, 1.1)]
    del WI
    PK = K.empty("pmk", (0, 0, 0))
    for i in range(8):
        a = i * PI / 4
        ball(K.pbr("b_pmk", (.78, .30, .040), .5, coat=.3), PK, (.13 * math.cos(a), .10 * math.sin(a), 0), (.15, .14, .21))
    K.tube("pmk", [(0, 0, .18), (.03, 0, .30), (.10, 0, .34)], .030, OLIV(), PK, [1.2, .9, .7])
    PO = K.tube("pol", [(0, 0, 0), (0, 0, 1), (0, 0, 2)], .022, O.WOOD(2), None)
    LG = []
    for i in range(2):
        E = K.empty("tlg", (0, 0, 0))
        V.lathe("tlg", [(0, 0), (.05, 0), (.07, .05), (.045, .12), (.075, .30), (.05, .52), (.09, .62), (.09, .72), (0, .72)], O.WOOD(1), E, n=40)
        LG.append(E)
    b = clerk()
    K.light("SPOT", (-1.5, 2.4, 4.6), 700, (1, .82, .52), .3, (.2, 6.3, 1.2), angle=60)
    keylight(1.05, (0, 1.8, 1.8))

    def anim(t, lt, u):
        BN.put(t, {k: 1. for k in ("spine", "ribs", "sail")}, .10, (-.75, 6.3, .32 + .03 * math.sin(1.4 * t)), 0, 1.55)
        q = ease(seg(u, .12, .34))
        hd = Vector((lerp(2.9, 1.62, q), 6.0, lerp(1.2, 2.15, q) + .03 * math.sin(4 * t)))
        PK.location, PK.rotation_euler = hd, (0, .10 * math.sin(4 * t), -.2)
        h0 = Vector((1.9, 4.85, .95))
        A.pts(PO, [h0, h0.lerp(hd, .5) + Vector((0, 0, .02)), hd - Vector((0, 0, .15))])
        for i, E in enumerate(LG):
            a = seg(u, .52 + .10 * i, .64 + .10 * i)
            E.location = (lerp(2.2, -.95 + .42 * i, ease(a)), lerp(4.9, 5.9 + .3 * i, a), .45 * math.sin(PI * a) * 1.6 + .0) if a > 0 else (0, 0, -9)
            E.rotation_euler = (0, 6.283 * ease(a), 0)
            E.scale = (1, 1, 1.35)
        bu(T, t, lt, b, 2.15, 4.75, -.45, z=0, look=(-.5, .6), wide=1.1, brow=.8, tilt=.05 * math.sin(3 * t), arms=(1.9 + .8 * math.sin(PI * seg(u, .5, .74) * 2) ** 2, 1.7), blink=lt - 1.3)
        dolly(ease(u), (.45, -.15, 1.25), (-.45, .25, 1.75), (.35, 6.2, 1.45), (.30, 6.2, 1.38), lerp(24, 25, u), (.05, -.05))
        return {}
    return anim


def s_imagine(S, T):
    """Night at the desk; out of the scholar's sleeping head a thought cloud of paper: heads try themselves on the bones like hats: a horse's, a bird's, a lizard's; at last a box head with teeth stays and clicks; legs unfold as long as stilts."""
    P.air("inkp51", 1.25)
    hb(K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6), None, (0, 6, -.05), (12, 7, .05), bevel=0)
    table(-2.3, 5.3, .85, .45, .62)
    f = stromer(1.0)
    hb(IVOR(), None, (-1.95, 5.15, .64), (.26, .18, .006), (0, 0, .2), bevel=0)
    K.tube("cnd", [(-2.85, 5.25, .64), (-2.85, 5.25, .86)], .035, IVOR(), None)
    FL = ball(glow("b_cfl", (1, .66, .22), 2.6), None, (-2.85, 5.25, .92), (.022, .022, .05))
    CL = []
    r = random.Random(4)
    for i in range(13):
        a = 2 * PI * i / 13
        CL.append((ball(K.pbr("b_cld", (.74, .60, .36), .95), None, (1.15 + 1.85 * math.cos(a), 7.6, 2.05 + 1.22 * math.sin(a)), (.62 + .12 * r.random(), .10, .50)), i))
    ball(K.pbr("b_cld", (.74, .60, .36), .95), None, (1.15, 7.65, 2.05), (2.05, .10, 1.35))
    for i, s in enumerate((.07, .12, .19)):
        ball(K.pbr("b_cld", (.74, .60, .36), .95), None, (-1.85 + .36 * i, 6.3 + .4 * i, 1.50 + .16 * i), (s, .06, s * .8))
    Sp = Spino("box", "long", "thin")
    HS = []
    e0 = K.empty("hd0", (0, 0, 0))                                   # a horse
    K.tube("hd0", [(-.10, 0, .10), (.12, 0, .06), (.42, 0, -.16)], .17, LEATHER(), e0, [1.0, 1.05, .7]).scale.y = .12
    for q in (0, .10):
        K.prim("cone", "hd0", LEATHER(), e0, loc=(-.10 + q, 0, .32), radius1=.05, radius2=.004, depth=.18, vertices=12)
    HS.append(e0)
    e1 = K.empty("hd1", (0, 0, 0))                                   # a bird
    ball(S0.TOM(), e1, (0, 0, .06), (.22, .03, .21))
    K.mesh("hd1", np.array([(.15, 0, .15), (.15, 0, -.04), (.62, 0, .02)]), [(0, 1, 2)], MUST(), e1, smooth=False)
    HS.append(e1)
    e2 = K.empty("hd2", (0, 0, 0))                                   # a snail
    ball(OLIV(), e2, (0, 0, .04), (.26, .03, .16))
    for q in (-.02, .12):
        K.tube("hd2", [(q, 0, .12), (q + .05, 0, .36)], .018, OLIV(), e2)
        ball(IVOR(), e2, (q + .05, -.02, .38), .050)
    HS.append(e2)
    K.light("POINT", (-2.6, 4.7, 1.3), 60, (1, .68, .30), .1)
    keylight(1.15, (0, 1.6, 2.0))

    def anim(t, lt, u):
        FL.scale = (.022, .022, .05 * (1 + .2 * math.sin(17 * t)))
        for o, i in CL:
            o.scale.z = .50 + .03 * math.sin(1.4 * t + i)
        f.R.location, f.R.rotation_euler.z = (-2.35, 6.05, .10), .1
        f.pose(t, (0, -.8), .0, .2, .2, .34 + .03 * math.sin(1.5 * t), .16, .10, 0, .05, a=(.30, -.42, .62), b=(-.30, -.42, .62))
        up = ease(seg(u, .66, .84))
        H_ = Sp.put(t, (.95, 7.2, 1.12 - .72 * up * .5), 0, .80, lerp(.05, .75, up), (.34, .34, .05), .5 * abs(math.sin(5 * t)) * (u > .86), (.2, -.2), 1.1, lt - 6.0, .8, .06, 0, None)
        k = max(.30, up)
        for d, o, toe in Sp.G:
            for a in o:
                a.scale.z = 1
        del k
        w = Sp.E.matrix_basis @ H_
        ok = ease(seg(u, .56, .64))
        Sp.H.scale = (max(.001, ok),) * 3
        for i, e in enumerate(HS):
            a, z_ = .06 + .165 * i, .06 + .165 * i + .165
            on = ease(seg(u, a, a + .05))
            off = ease(seg(u, z_ - .03, z_ + .05))
            e.location = (w.x + .02, 7.12, w.z + 1.3 * (1 - on) + .06 * math.sin(7 * t)) if u > a and off < 1 else (0, 0, -9)
            e.location.x += 2.2 * off
            e.location.z -= 1.2 * off * off
            e.rotation_euler = (0, .2 * math.sin(6 * t) + 3 * off, 0)
            e.scale = (.95,) * 3
        dolly(ease(u), (-1.6, .35, 1.35), (.35, -.1, 1.75), (-1.35, 6.4, 1.35), (.10, 6.8, 1.72), lerp(27, 23, ease(u)), (.05, -.05))
        return {}
    return anim
