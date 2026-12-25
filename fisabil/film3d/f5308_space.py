"""FILM 53, scene 8: a kitchen in space

Lines: 0 Z and a famous journalist wrote a strange story! | 1 B I love strange stories! what did he write? | 2 Z a far planet... there were cows on it... then it blew up! | 3 B cows in space?! and who milks them? | 4 Z and round the sun there was a belt of meat! | 5 B and whenever we pass through it... lunch comes down on us! | 6 Z he was joking, Burghi! this is a joke! | 7 B a joke?! and I paid the price of the rocket! | 8 Z give the rocket back! we will look into the microscope!"""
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
SOURCES = [(0, 0, "Atlas Obscura"), (2, 2, "Atlas Obscura"), (4, 4, "Atlas Obscura"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_typer)), dict(t0=w(1) - .3, f=live(s_book)), dict(t0=w(2) - .3, f=live(s_boomp)), dict(t0=w(3) - .3, f=live(s_milk)),
            dict(t0=w(4) - .3, f=live(s_ringm)), dict(t0=w(5) - .3, f=live(s_earthm)), dict(t0=w(6) - .3, f=live(s_joke)), dict(t0=w(7) - .3, f=live(s_rocket)),
            dict(t0=w(8) - .3, f=live(s_giveback))]


def _planet(r_=1., par=None):
    """A small green planet."""
    E = K.empty("plt", (0, 0, 0), par)
    ball(K.pbr("g_plg", (.13, .26, .050), .85, bump=.8, bscale=7, col2=(.24, .33, .075), cscale=2.4), E, (0, 0, 0), r_)
    return E


def _on(E, o, r_, a, b=0., spin=0.):
    """Stand o on the ball E: a = angle from the top towards +x, b towards the viewer."""
    n = Vector((math.sin(a) * math.cos(b), -math.sin(b), math.cos(a) * math.cos(b)))
    o.parent = E
    o.location = n * r_
    o.rotation_euler = (Vector((0, 0, 1)).rotation_difference(n) @ Matrix.Rotation(spin, 3, "Z").to_quaternion()).to_euler()


def _rocket(par=None, s=1.):
    """Burghi's rocket: a dustbin, a funnel, three pans for fins, a round window. Returns (E, flames)."""
    E = K.empty("rkt", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("rkb", [(0, .30), (.24, .30), (.34, .50), (.37, 1.0), (.34, 1.50), (.30, 1.62)], STEEL(), E, n=70)
    for z_ in (.60, .95, 1.30):
        ring(STEEL(), E, (0, 0, z_), .365, .014)
    V.lathe("rkn", [(.36, 1.58), (.33, 1.64), (.10, 2.02), (.05, 2.26), (0, 2.28)], RED(), E, n=60)
    ring(BRAS(), E, (0, -.36, 1.18), .125, .026, (PI / 2, 0, 0))
    ball(K.pbr("g_wdw", (.16, .28, .20), .05, coat=1.), E, (0, -.335, 1.18), (.115, .03, .115))
    for i in range(3):
        a = 2 * PI * i / 3 - PI / 2 + .55
        e = K.empty("fin", (.36 * math.cos(a), .36 * math.sin(a), .42), E)
        e.rotation_euler = (0, 0, a)
        cyl(COPP(), e, (.14, 0, 0), .20, .035, (PI / 2, 0, 0), n=40)
        hb(O.WOOD(1), e, (.16, 0, -.28), (.026, .026, .17), bevel=.006)
    fl = Flames([(.10 * math.cos(2.1 * i), .10 * math.sin(2.1 * i), 0, .42) for i in range(5)], 8, E)
    return E, fl


def s_typer(S, T):
    """A typewriter as big as a piano; the journalist (joker) jumps from key to key in his socks; type bars fly up, a bell rings, the carriage runs; out of the paper grows a small paper planet; Ziad reads and lifts an eyebrow."""
    P.air("labo53", 1.6)
    room(0, 8.4)
    bk = K.pbr("f_blk", (.030, .028, .020), .6)
    X, Y_ = .25, 5.6
    hb(bk, None, (X, Y_ + .55, .32), (1.55, .75, .32), bevel=.08)
    hb(bk, None, (X, Y_ + .95, .92), (1.35, .30, .34), bevel=.10)
    KS = []
    for j in range(3):
        for i in range(8):
            e = K.empty("key", (X - 1.16 + .32 * i + .08 * j, Y_ - .55 + .30 * j, .26 + .13 * j))
            cyl(IVOR(), e, (0, 0, 0), .115, .035, n=40)
            ring(BRAS(), e, (0, 0, .012), .118, .012)
            cyl(STEEL(), e, (0, .02, -.12), .018, .22)
            KS.append(e)
    hb(bk, None, (X, Y_ - .20, .06), (1.55, .62, .06), bevel=.03)
    CR = K.empty("crg", (X, Y_ + 1.0, 1.36))
    cyl(INK(), CR, (0, 0, 0), .13, 2.7, (0, PI / 2, 0), n=60)
    for q in (-1, 1):
        cyl(BRAS(), CR, (q * 1.42, 0, 0), .16, .10, (0, PI / 2, 0), n=40)
    pp = K.pbr("g_npp", (.80, .72, .50), .9, bump=.2, bscale=30)
    PA = K.empty("ppa", (0, 0, 0), CR)
    hb(pp, PA, (0, 0, .62), (.80, .008, .66), bevel=0)
    TX = [hb(INK(), PA, (-.62 + .28 * (i % 5) + .02 * (i // 5 % 2), -.012, 1.08 - .13 * (i // 5)), (.11 - .03 * ((i * 7) % 3) / 2, .002, .014), bevel=0) for i in range(20)]
    PL = K.empty("pln", (0, 0, 0))
    ball(K.pbr("g_pla", (.62, .30, .07), .6, bump=.5, bscale=6, col2=(.80, .55, .18), cscale=3), PL, (0, 0, 0), .17)
    ring(MUST(), PL, (0, 0, 0), .28, .018, (.4, .3, 0))
    BR = [K.tube("tbr", [(0, 0, 0), (0, 0, .1)], .014, STEEL(), None) for _ in range(5)]
    f = joker(.80)
    z = ziad()
    keylight(1.4, (0, 1.6, 2.2))

    def anim(t, lt, u):
        n = 9
        q = u * n
        k = int(q)
        fr = q - k
        sq = (3, 9, 5, 12, 7, 2, 11, 6, 10, 4, 8)
        a, b = KS[sq[k % 11]], KS[sq[(k + 1) % 11]]
        e = ease(seg(fr, .25, 1))
        p = Vector(a.location).lerp(Vector(b.location), e) + Vector((0, 0, .02 + .50 * math.sin(PI * e)))
        for i, o in enumerate(KS):
            base = .26 + .13 * (i // 8)
            pr = (1 - seg(fr, .10, .30)) if i == sq[k % 11] else 0
            o.location.z = base - .07 * pr
        f.R.location, f.R.rotation_euler = p, (0, .10 * math.sin(PI * e) * (1 if b.location.x > a.location.x else -1), .10 * math.sin(3 * t))
        f.pose(t, look=(.2 * math.sin(3 * t), .1), wide=1.1, brow=1.0, talk=.7 * abs(math.sin(8 * t)), blink=lt - 1.8, a=hnd(1, 1.2 + .9 * math.sin(PI * e)), b=hnd(-1, 1.2 + .9 * math.sin(PI * e)))
        CR.location.x = X + .55 - 1.0 * ((u * 1.6) % 1)
        PA.location.z = -.75 + .75 * min(1, .25 + u)
        for i, o in enumerate(TX):
            o.scale.x = .11 - .03 * ((i * 7) % 3) / 2 if i < 20 * u * 1.05 else 1e-3
        for i, o in enumerate(BR):
            on = math.sin(PI * seg(fr, .0, .30)) * (i == k % 5)
            s0 = Vector((X - .5 + .25 * i, Y_ + .55, .70))
            A.pts(o, [s0, s0.lerp(Vector((X, Y_ + .80, 1.40)), on * .95 + .02)])
        g = ease(seg(u, .56, .76))
        PL.location = Vector((CR.location.x, Y_ + .85, 2.25 + .25 * g + .04 * math.sin(3 * t)))
        PL.scale, PL.rotation_euler = (max(1e-3, 1.3 * g),) * 3, (0, .2, 2 * t)
        z.location = (-1.85, 5.6, .02)
        zi(T, t, z, (.34, -.40, 1.12 + .02 * math.sin(4 * t), -.3, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.03 - .05 * g, tilt=.05, brows=.9, blink=lt - 2.4)
        dolly(ease(u), (-.75, .35, 1.75), (.25, .75, 2.05), (-.15, 6, 1.25), (.05, 6, 1.38), lerp(21, 22, u), (.04, -.04))
        return {}
    return anim


def s_book(S, T):
    """Burghi in an armchair with popcorn and a night cap; on his knees a book as wide as he is; he opens it: light; paper stars and a paper cow jump up on springs; the popcorn flies; he hides behind the cover and looks out with one eye."""
    P.air("spac53", 1.7)
    room(0, 7.8)
    ac = K.pbr("g_acr", (.36, .13, .040), .8, bump=.5, bscale=16)
    hb(ac, None, (0, 6.15, .38), (.66, .52, .22), bevel=.12)
    hb(ac, None, (0, 6.62, .98), (.72, .16, .72), (-.10, 0, 0), bevel=.14)
    for q in (-1, 1):
        hb(ac, None, (q * .72, 6.1, .56), (.15, .52, .32), bevel=.12)
        cyl(O.WOOD(2), None, (q * .55, 5.75, .08), .05, .16)
    b = burghi()
    BK = K.empty("bok", (0, 5.38, .98))
    CV = []
    for q in (-1, 1):
        e = K.empty("bcv", (0, 0, 0), BK)
        hb(PETR(), e, (q * .34, 0, -.012), (.34, .27, .012), bevel=.004)
        hb(IVOR(), e, (q * .325, 0, .022), (.315, .25, .022), bevel=.004)
        CV.append((q, e))
    LI = K.light("POINT", (0, 5.25, 1.25), 0, (1, .80, .44), .25)
    r = random.Random(2)
    ST_ = [(Star(), r.uniform(-1.2, 1.2), r.uniform(1.55, 2.6), r.uniform(.28, .55), K.tube("spr", [(0, 0, .01 * i) for i in range(24)], .007, BRAS(), None)) for _ in range(6)]
    CW, ch, cj = L.cow((0, 0, 0), .4, .34)[:3]
    CS = K.tube("spr", [(0, 0, .01 * i) for i in range(24)], .010, BRAS(), None)
    BO = V.lathe("pcb", [(0, 0), (.13, 0), (.18, .24), (.17, .24), (.12, .02), (0, .02)], RED(), None, n=50)
    PC = [(ball(K.pbr("g_pop", (.84, .72, .42), .8, bump=1, bscale=20), None, (0, 0, -30), r.uniform(.028, .042)), r.uniform(-1, 1), r.uniform(-1, .3), r.uniform(.6, 1.2)) for _ in range(34)]
    cyl(O.WOOD(1), None, (1.45, 5.75, .55), .28, .05, n=50)
    cyl(O.WOOD(2), None, (1.45, 5.75, .27), .04, .54)
    LP = K.light("POINT", (1.45, 5.5, 1.5), 34, (1, .72, .34), .2)
    V.lathe("lsd", [(.13, .98), (.24, .72), (.23, .72), (.12, .98)], glow("g_shd2", (1, .62, .24), .8), None, n=50).location = (1.45, 5.75, .1)
    cyl(BRAS(), None, (1.45, 5.75, .72), .02, .30)
    CT = Cat()
    keylight(.8, (0, 1.5, 1.8))

    def spring(o, a, c):
        d = c - a
        A.pts(o, [a + d * (i / 23) + Vector((.045 * math.cos(1.6 * i), .045 * math.sin(1.6 * i), 0)) for i in range(24)])

    def anim(t, lt, u):
        op = ease(seg(u, .44, .54))
        for q, e in CV:
            e.rotation_euler = (0, q * -(1.50 * (1 - op) - .12 * op), 0)
        BK.rotation_euler = (.35, 0, 0)
        LI.data.energy = 60 * op
        for i, (o, x, z_, s, sp) in enumerate(ST_):
            k = seg(u, .48 + .01 * i, .56 + .01 * i)
            w = k * (1 + .35 * math.sin(16 * (u - .5) * 5) * math.exp(-9 * max(0, u - .5))) if k > 0 else 0
            c = Vector((x * w, 5.3 - .05 * i, .98 + (z_ - .98) * w + .02 * math.sin(5 * t + i)))
            o.put(c if k > 0 else (0, 0, -30), (0, .15 * math.sin(4 * t + i), 0), s * max(.05, k))
            spring(sp, Vector((.05 * (i - 2.5), 5.34, 1.0)) if k > 0 else Vector((0, 0, -30)), c - Vector((0, 0, .1 * s)) if k > 0 else Vector((0, 0, -30.2)))
        k = seg(u, .50, .60)
        w = k * (1 + .30 * math.sin(60 * max(0, u - .55)) * math.exp(-12 * max(0, u - .55)))
        c = Vector((-.05, 5.12, .98 + .72 * w))
        CW.location = c if k > 0 else (0, 0, -30)
        CW.rotation_euler = (0, .12 * math.sin(5 * t), .4)
        cj.location.z = -.12 - .03 * abs(math.sin(8 * t)) * (k >= 1)
        spring(CS, Vector((0, 5.25, 1.0)) if k > 0 else Vector((0, 0, -30)), c + Vector((0, .04, .1)) if k > 0 else Vector((0, 0, -30.2)))
        hd = seg(u, .54, .60) * (1 - .0)
        bu(T, t, lt, b, 0, 5.98, 0, z=.42 - .16 * hd, look=(0, -.4) if u < .5 else (.2, .5), wide=1.0 + .7 * (u > .46), brow=.9, nod=.14 * (u < .46) - .12 * hd, tilt=.03 * math.sin(3 * t) - .08 * hd, arms=(1.5 + .5 * hd, 1.5 + .5 * hd), blink=lt - 1.2)
        fl = seg(u, .50, .56)
        BO.location, BO.rotation_euler = Vector((.62, 5.45, .90)).lerp(Vector((1.15, 5.0, .14)), fl) + Vector((0, 0, .5 * math.sin(PI * fl))), (0, 1.9 * fl, 0)
        for i, (o, a, bb, v) in enumerate(PC):
            q = seg(u, .50, .82)
            if q <= 0:
                o.location = (.62 + .11 * a, 5.45 + .10 * bb, 1.13 + .02 * v)
            else:
                o.location = (.62 + 1.3 * a * q, 5.45 + 1.0 * bb * q, max(.03, 1.13 + 3.0 * v * q - 4.6 * q * q))
        CT.put(t, (-1.45, 5.35, 0), .55, 1.10, (.6, .5), .9 + .5 * op, lt - 2.4, .5 + .4 * op, -.08 * op, 0, .1, 0)
        dolly(ease(u), (-.55, 1.25, 1.35), (.35, .85, 1.75), (.0, 6, 1.15), (.0, 6, 1.32), lerp(26, 24, u), (-.04, .04))
        return {}
    return anim


def s_boomp(S, T):
    """A green planet as small as a room turns in the dark: five cows walk round it, a fence, a tree; one cow eats the very last flower: a crack runs round, a cough, boom: grass, fence, cows and chops fly out in a ring; the last cow goes on chewing on a clod."""
    P.air("spac53", 1.6)
    stars(200, 5, (12, 26))
    PV = K.empty("piv", (0, 7.2, 1.35))
    E = _planet(1.15, PV)
    CO_ = []
    for i in range(5):
        c = L.cow((0, 0, 0), 0, .42)
        e = K.empty("std", (0, 0, 0))
        c[0].parent = e
        _on(E, e, 1.13, -1.9 + .95 * i, .15 * (-1) ** i, PI / 2)
        CO_.append((e, c, -1.9 + .95 * i))
    for i in range(12):
        e = K.empty("std", (0, 0, 0))
        hb(O.WOOD(1), e, (0, 0, .11), (.020, .020, .14), bevel=.004)
        _on(E, e, 1.12, 2 * PI * i / 12, -.35, 0)
    FL_ = K.empty("std", (0, 0, 0))
    K.tube("flw", [(0, 0, 0), (.02, 0, .18)], .012, K.pbr("g_gb0", (.13, .24, .045), .8), FL_)
    ball(MUST(), FL_, (.02, 0, .20), (.06, .06, .035))
    _on(E, FL_, 1.14, .48, .30, 0)
    CK = [K.tube("crk", [(1.158 * math.sin(a + .12 * j) * math.cos(b_), -1.158 * math.cos(a + .12 * j) * math.cos(b_), 1.158 * math.sin(b_)) for j, b_ in ((k, .16 * (-1) ** k + .10 * i - .1) for k in range(8))], .020, glow("g_crg", (1, .42, .06), 1.3), E, [.2, 1, 1, 1, 1, 1, 1, .2]) for i, a in enumerate((-1.3, -.45, .40))]
    r = random.Random(7)
    PC = []
    for i in range(46):
        if i % 3 == 0:
            o = steak((0, 1, 2)[i // 3 % 3], None, r.uniform(.45, .75))
        else:
            o = ball(K.pbr("g_plg", (.13, .26, .050), .85, bump=.8, bscale=7, col2=(.24, .33, .075), cscale=2.4) if i % 3 == 1 else K.pbr("g_soi", (.16, .090, .040), .95, bump=1.2, bscale=20), None, (0, 0, -30), (r.uniform(.10, .26), r.uniform(.10, .2), r.uniform(.08, .2)))
        a = 2 * PI * i / 46 + r.uniform(-.1, .1)
        PC.append((o, a, r.uniform(.5, 1.25), r.uniform(-.3, .3), r.uniform(-3, 3)))
    LI = K.light("POINT", (0, 6.4, 1.35), 0, (1, .62, .22), .5)
    SH = ring(glow("g_shk", (1, .66, .26), 1.1), None, (0, 7.2, 1.35), 1., .02, (PI / 2 - .35, 0, 0))
    CL = _planet(.36)
    LC = L.cow((0, 0, 0), 0, .62)
    keylight(1.6, (0, 1.4, 2.4))

    def anim(t, lt, u):
        bm = .62
        x = seg(u, bm, 1.0)
        sh = .05 * seg(u, .46, bm) * (x <= 0)
        E.location = (sh * math.sin(61 * t), 0, sh * math.sin(53 * t))
        E.rotation_euler = (.18, -.55 * min(t, 1e9) * .45, 0) if x <= 0 else (.18, 0, 0)
        E.scale = ((1 + .10 * seg(u, .54, bm)) if x <= 0 else 1e-4,) * 3
        for i, (e, c, a) in enumerate(CO_):
            c[1].rotation_euler.x = (.55 if i == 2 and .30 < u < .5 else .1 * math.sin(3 * t + i))
            c[0].location = (0, 0, .015 * abs(math.sin(9 * t + i)))
            c[2].location.z = -.12 - .03 * abs(math.sin(8 * t + i))
        FL_.scale = (1 if u < .40 else 1e-4,) * 3
        for i, o in enumerate(CK):
            o.scale = ((1 if u > .46 + .04 * i else 1e-4),) * 3
        e_ = 1 - (1 - x) ** 2.4
        for i, (o, a, d, w, sp) in enumerate(PC):
            R_ = 3.1 * d * e_ + .25
            o.location = (R_ * math.cos(a), 7.2 + R_ * math.sin(a) * .55 - .5 * e_, 1.35 + R_ * math.sin(a) * .42 + w * e_ + .10 * math.sin(a)) if x > 0 else (0, 0, -30)
            o.rotation_euler = (sp * x * 3, sp * x * 2 + i, i)
        LI.data.energy = 900 * math.sin(PI * seg(u, bm - .01, bm + .10))
        SH.location = (0, 7.2, 1.35) if 0 < x < .6 else (0, 0, -30)
        SH.scale = (4.5 * e_ + .01,) * 3
        k = ease(seg(u, bm + .10, bm + .24))
        CL.location = (.05, 5.9, lerp(-2.6, .50, k) + .04 * math.sin(2 * t)) if x > 0 else (0, 0, -30)
        CL.scale = (1.2, 1.0, .8)
        LC[0].location = Vector(CL.location) + Vector((.0, 0, .26))
        LC[0].rotation_euler = (0, .05 * math.sin(2 * t), .75)
        LC[2].location.z, LC[2].location.x = -.12 - .035 * abs(math.sin(6 * t)), .03 * math.sin(6 * t)
        dolly(ease(u), (-.45, 1.35, 1.75), (.35, .55, 1.35), (.0, 6, 1.32), (.0, 6, 1.25), lerp(28, 23, ease(seg(u, .4, .8))), (-.05, .06))
        return {}
    return anim


def s_milk(S, T):
    """Burghi in a goldfish bowl helmet on a three-legged stool milks a cow that floats with her legs up; the milk comes out in round balls and hangs in the air; the cat in her own small bowl swims after them; the cow blows a bubble and turns over, he turns with her."""
    P.air("spac53", 1.6)
    stars(200, 8, (12, 26))
    E_ = T0.Earth(2.4, (-5.0, 17, 5.2))
    C_ = K.empty("pvt", (.45, 5.6, 1.45))
    CW, ch, cj = L.cow((0, 0, -.80), 0, .95)[:3]
    CW.parent = C_
    hm = K.pbr("g_hlm", (.80, .88, .66), .03, coat=1., alpha=.10)
    ball(hm, ch, (0, -.10, .05), .46)
    ring(BRAS(), ch, (0, .14, -.26), .32, .030, (.7, 0, 0))
    for i in range(3):
        K.tube("udr", [(-.09 + .09 * i, .42, .42), (-.09 + .09 * i, .42, .30)], .032, K.pbr("l_muz", (.62, .33, .17), .55, coat=.4), CW, [1, .7])
    b = burghi()
    BH = ball(hm, None, (0, 0, 0), .50)
    CT = Cat()
    CH = ball(hm, None, (0, 0, 0), .30)
    mk = K.pbr("g_mlk", (.88, .82, .64), .15, coat=1., sss=.2)
    r = random.Random(4)
    MB = [(ball(mk, None, (0, 0, -30), r.uniform(.035, .10)), i / 22, r.uniform(-1, 1), r.uniform(-.6, .4)) for i in range(22)]
    SO = K.empty("sto", (0, 0, 0))
    cyl(O.WOOD(1), SO, (0, 0, 0), .20, .05, n=40)
    for i in range(3):
        a = 2 * PI * i / 3
        K.tube("stl", [(.12 * math.cos(a), .12 * math.sin(a), 0), (.20 * math.cos(a), .20 * math.sin(a), -.30)], .022, O.WOOD(2), SO)
    ro = K.tube("rop", [(0, 0, .1 * i) for i in range(6)], .014, K.pbr("g_rop", (.58, .42, .18), .95, bump=1., bscale=40), None)
    keylight(1.6, (0, 1.4, 2.0))

    def anim(t, lt, u):
        g = ease(seg(u, .62, .94))
        C_.location = (.50 + .05 * math.sin(1.3 * t), 5.6, 1.45 + .08 * math.sin(1.7 * t))
        C_.rotation_euler = (0, .18 * math.sin(1.2 * t) + 2 * PI * g, .95)
        cj.location.z = -.12 - .035 * abs(math.sin(6 * t))
        ch.rotation_euler = (.1 * math.sin(2 * t), 0, .35 * math.sin(1.4 * t))
        a = 2 * PI * g
        p = Vector((-.85, 5.35, .45 + .06 * math.sin(1.7 * t + 1)))
        c = Vector((.0, 5.5, 1.45))
        d = p - c
        p2 = c + Vector((d.x * math.cos(a) + d.z * math.sin(a), d.y, -d.x * math.sin(a) + d.z * math.cos(a)))
        bu(T, t, lt, b, p2.x, p2.y, .45, z=p2.z, look=(.7, .1), wide=1.2 + .4 * (g > 0) * (g < 1), brow=.9, tilt=.04 * math.sin(3 * t), arms=(1.7 + .30 * math.sin(9 * t), 1.7 - .30 * math.sin(9 * t)), blink=lt - 1.6)
        b.rotation_euler.y = a + .06 * math.sin(1.4 * t)
        rt = Matrix.Rotation(b.rotation_euler.y, 3, "Y")
        BH.location = p2 + rt @ Vector((0, -.02, 1.58))
        SO.location, SO.rotation_euler = p2 + rt @ Vector((0, .05, -.02)), (0, a, 0)
        for o, q0, x, y in MB:
            q = (.28 * t + q0) % 1
            o.location = Vector((.25, 5.2, .95)).lerp(Vector((.2 + 1.9 * x, 4.9 + y, 2.55 + .3 * y)), q ** .7) + Vector((.05 * math.sin(4 * t + 9 * q0), 0, 0))
            w = .12 * math.sin(9 * t + 20 * q0)
            k = o.get("k") or o.scale[0]
            o["k"] = k
            o.scale = (k * (1 + w), k, k * (1 - w))
        cx, cz = 1.75 + .15 * math.sin(1.1 * t), 1.05 + .5 * u + .1 * math.sin(2 * t)
        CT.put(t, (cx, 4.95, cz), -.6 - .2 * math.sin(t), .80, (-.5, .8), 1.2, lt - 2.0, .8, -.15, .7 * (math.sin(3 * t) > 0), 0, .2)
        CT.E.rotation_euler.y = -.35 + .25 * math.sin(1.6 * t)
        CH.location = Vector((cx, 4.95, cz)) + .80 * (CT.E.rotation_euler.to_matrix() @ Vector((0, -.05, .78)))
        A.pts(ro, [p2 + rt @ Vector((0, .1, .7)), p2 + Vector((-.6, .6, .5)), p2 + Vector((-1.2, 1.2, .9)), (-2.4, 7.2, 1.6), (-3.2, 9, 2.6), (-3.8, 11, 3.4)])
        dolly(ease(u), (-.35, .25, 1.35), (.30, .55, 1.65), (.05, 6, 1.42), (.10, 6, 1.48), lerp(23, 23, u), (.06, -.07))
        return {}
    return anim


def s_ringm(S, T):
    """A sun with a chef's hat of flames in the middle; round it like a ring turn hundreds of chops, drumsticks and strings of sausages; a comet with a fork flies through; Ziad sits on a drumstick with a parasol and rides by."""
    P.air("spac53", 1.6)
    stars(220, 9, (14, 28))
    C = Vector((0, 8.2, 1.45))
    SU = ball(glow("g_sun", (1, .70, .24), 1.8), None, tuple(C), .92)
    n = 26
    FL_ = [K.tube("sfl", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .15, glow("g_sun2", (1, .50, .10), 1.4), None, [1, .7, .08]) for _ in range(n)]
    r = random.Random(3)
    IT = [(steak(i % 4, None, r.uniform(.30, .62)), 2 * PI * i / 88 + r.uniform(-.05, .05), r.uniform(1.75, 2.85), r.uniform(-.10, .10), r.uniform(-2, 2)) for i in range(88)]
    LI = K.light("POINT", tuple(C - Vector((0, 1.2, 0))), 260, (1, .74, .36), .9)
    DR = steak(1, None, 2.3)
    z = ziad()
    UM = K.empty("umb", (0, 0, 0))
    k_, m = 64, 8
    a, v = np.meshgrid(np.linspace(0, 2 * PI, k_), np.linspace(0, 1, m))
    rr = .55 * v * (1 - .05 * (1 - np.abs(np.cos(4 * a))) * v)
    K.mesh("umb", np.stack([rr * np.cos(a), rr * np.sin(a), .80 - .24 * v ** 2], -1).reshape(-1, 3), OK.grid(k_, m), PETR(), UM).modifiers.new("s", "SOLIDIFY").thickness = .012
    cyl(STEEL(), UM, (0, 0, .36), .012, .90)
    FK = fork(None, 1.6)
    TL = [ball(glow("g_tal", (1, .84, .50), 1.2), None, (0, 0, -30), .08) for _ in range(16)]
    keylight(1.3, (0, 1.2, 1.9))
    TI = .42

    def pos(a, R_, w=0.):
        x, y, z_ = R_ * math.cos(a), R_ * math.sin(a), w
        return C + Vector((x, y * math.cos(TI), z_ + y * math.sin(TI)))

    def anim(t, lt, u):
        for i, o in enumerate(FL_):
            a = 2 * PI * i / n + .25 * t
            l_ = .26 + .16 * math.sin(5 * t + 2.3 * i)
            d = Vector((math.cos(a), 0, math.sin(a)))
            e = Vector((-math.sin(a), 0, math.cos(a)))
            A.pts(o, [C + d * .84, C + d * (.92 + l_ * .5) + e * .05, C + d * (.95 + l_) + e * .14 * math.sin(4 * t + i)])
        for o, a, R_, w, sp in IT:
            o.location = pos(a + .55 * t / (R_ / 2.2), R_, w)
            o.rotation_euler = (sp * t * .5, .6 * sp * t, sp)
        x = lerp(-1.75, 1.35, u)
        p = Vector((x, 4.75, .62 + .10 * math.sin(2 * t)))
        DR.location, DR.rotation_euler = p, (0, PI / 2 + .10 * math.sin(2 * t) - .1, 0)
        z.location = p + Vector((-.10, .22, -.48))
        zi(T, t, z, (.36, -.30, 1.32 + .02 * math.sin(3 * t), -.9, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.25, pitch=-.03, tilt=.06 * math.sin(2 * t), brows=.8, blink=lt - 1.8)
        UM.location = Vector(z.location) + Vector((.38, -.32, 1.36))
        UM.rotation_euler = (0, .15 + .06 * math.sin(2 * t), 0)
        q = seg(u, .30, .75)
        c = Vector((lerp(4.2, -4.4, q), 6.2, lerp(3.4, 1.9, q)))
        FK.location, FK.rotation_euler = c if 0 < q < 1 else (0, 0, -30), (0, -1.75, 0)
        for i, o in enumerate(TL):
            o.location = c + Vector((.14 * i + .5, .02 * i, .055 * i + .04 * math.sin(9 * t + i))) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.085 * (1 - i / 17),) * 3
        dolly(ease(u), (-.45, .25, 1.55), (.35, -.25, 2.05), (.0, 6, 1.45), (.0, 6, 1.40), lerp(21, 21, u), (.07, -.06))
        return {}
    return anim


def s_earthm(S, T):
    """The Earth with a napkin and big eyes flies along with fork and spoon; it comes to the belt of meat, opens wide: chops rain on it, they burn like small candles in the air above it; it chews, hiccups; the moon beside it holds out a small plate."""
    P.air("spac53", 1.6)
    stars(200, 11, (14, 28))
    G_ = K.empty("gst", (0, 0, 0))
    E = T0.Earth(1.05, (0, 0, 0))
    E.E.parent = G_
    FC = K.empty("fce", (0, -1.0, .22), G_)
    ey = Eyes(FC, (0, 0, .10), 2.0, .20)
    MO = ball(K.pbr("f_mth", (.14, .020, .004), .7), G_, (0, -.98, -.22), (.24, .10, .05))
    NK = K.mesh("nap", [(-.42, -.94, -.46), (.42, -.94, -.46), (0, -.90, -1.10)], [(0, 1, 2)], K.pbr("g_npk", (.60, .16, .045), .9), G_, smooth=False)
    NK.modifiers.new("s", "SOLIDIFY").thickness = .02
    FK, KN = fork(None, 1.7), ladle(None, 1.6)
    M_ = K.empty("mon", (0, 0, 0))
    ball(K.pbr("g_mon2", (.62, .56, .40), .9, bump=1.2, bscale=5), M_, (0, 0, 0), .34)
    me = Eyes(M_, (0, -.32, .06), .85, .10)
    PL = plate(M_, .75)
    PL.location = (.0, -.46, -.22)
    r = random.Random(5)
    IT = [(steak(i % 4, None, r.uniform(.40, .70)), r.uniform(-1.7, 1.7), r.uniform(-.5, .5), i / 40, r.uniform(-2, 2)) for i in range(40)]
    GL_ = [ball(glow("g_hot", (1, .50, .10), 1.4), None, (0, 0, -30), .05) for _ in IT]
    MP = steak(0, None, .45)
    keylight(1.7, (0, 1.3, 2.2))

    def anim(t, lt, u):
        x = lerp(-1.35, .05, ease(seg(u, .0, .34)))
        hc = math.sin(PI * seg(u, .84, .89))
        G_.location = (x, 6.2, 1.15 + .05 * math.sin(2 * t) + .16 * hc)
        G_.rotation_euler = (0, .08 * math.sin(2 * t), 0)
        E.E.rotation_euler = (0, 0, .0)
        on = seg(u, .28, .36) * (1 - seg(u, .74, .80))
        cw = abs(math.sin(8 * t))
        op = .5 + .5 * math.sin(7 * t)
        ey.put((0, .8 * on - .1), 1.0 + .4 * on - .6 * (.80 < u < .84), lt - 1.3, .6 + .4 * on)
        MO.scale = (.24, .10, .05 + .17 * on * op + .05 * cw * (u > .78) * (u < .84) + .14 * hc)
        for q, o in ((1, FK), (-1, KN)):
            o.location = Vector(G_.location) + Vector((q * 1.25, -.35, -.45 + .10 * math.sin(6 * t + q)))
            o.rotation_euler = (0, q * (.15 + .10 * math.sin(6 * t + q)), 0)
        for i, ((o, xx, yy, p, sp), g) in enumerate(zip(IT, GL_)):
            q = (.85 * t + p) % 1
            to = Vector((x + .10 * xx, 5.10, .98)) if i % 2 else Vector((x + .8 * xx * .6, 6.0 + yy, 2.15))
            pp = Vector((x + 1.3 * xx, 5.6 + yy, 4.4)).lerp(to, q)
            a = on > .02 and i < 40 * on + 4
            o.location = pp if a and q < .97 else (0, 0, -30)
            o.rotation_euler = (sp * 2 * q, 3 * sp * q, sp)
            g.location = pp + Vector((0, .05, .14)) if a and .45 < q < .97 else (0, 0, -30)
            g.scale = (.05, .05, .05 + .20 * q)
        M_.location = (x + 1.75, 5.4, 1.75 + .06 * math.sin(2.4 * t))
        M_.rotation_euler = (0, .1 * math.sin(2 * t), -.35)
        me.put((-.6, .1), .9, lt - 2.4, -.5 + 1.4 * seg(u, .7, .8))
        mp = seg(u, .66, .74)
        MP.location = Vector((x + 1.5, 5.2, 4.2)).lerp(Vector(M_.location) + Vector((-.12, -.50, -.14)), mp) if mp > 0 else (0, 0, -30)
        MP.rotation_euler = (-PI / 2 + .3, 6 * (1 - mp), .5)
        dolly(ease(u), (-.75, .55, 1.65), (.35, .25, 1.45), (-.10, 6, 1.42), (.15, 6, 1.40), lerp(22, 22, u), (.05, -.05))
        return {}
    return anim


def s_joke(S, T):
    """The stars hang on strings: the journalist sits on a crescent of card and laughs until it swings; he pricks the green planet with his pen: a balloon, it whizzes away; Ziad pulls the string of the lamp: light: a stage with paper scenery; Burghi stands there with his bowl on his head."""
    P.air("spac53", 1.8)
    WLL = hb(K.pbr("g_bkd", (.018, .040, .038), .9), None, (0, 9.2, 2.4), (6.5, .04, 2.6), bevel=0)
    for i in range(12):
        hb(O.WOOD(1), None, (0, 3.4 + .55 * i, -.05), (6.5, .268, .05), bevel=.008)
    SS = []
    r = random.Random(4)
    for i in range(12):
        s, x, y, z_ = Star(), -3.4 + .62 * i, r.uniform(6.6, 8.6), r.uniform(2.1, 3.5)
        st = K.tube("str", [(x, y, z_), (x, y, 7)], .006, IVOR(), None)
        SS.append((s, x, y, z_))
    n = 40
    a = np.linspace(-1.15, 1.15, n)
    mo = K.empty("mon", (0, 6.0, 1.35))
    v = [(.95 * math.cos(q) - .25, y, .95 * math.sin(q)) for y in (-.09, .09) for q in a] + [(.62 * math.cos(q * 1.18) - .15, y, .92 * math.sin(q * 1.08)) for y in (-.09, .09) for q in a]
    f_ = [(i, i + 1, 2 * n + i + 1, 2 * n + i) for i in range(n - 1)] + [(n + i, 3 * n + i, 3 * n + i + 1, n + i + 1) for i in range(n - 1)] + [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)] + [(2 * n + i, 2 * n + i + 1, 3 * n + i + 1, 3 * n + i) for i in range(n - 1)]
    cr = K.mesh("mon", v, f_, MUST(), mo, smooth=False)
    cr.rotation_euler = (0, PI / 2, 0)
    RP = [K.tube("str", [(0, 0, 0), (0, 0, 1)], .012, IVOR(), None) for _ in range(2)]
    f = joker(.85)
    BN = K.empty("bln", (0, 0, 0))
    ball(K.pbr("g_blg", (.16, .33, .055), .25, coat=1., bump=.1), BN, (0, 0, 0), (.42, .42, .45))
    K.prim("cone", "bln", K.pbr("g_blg", (.16, .33, .055), .25, coat=1.), BN, loc=(0, 0, -.47), rot=(0, 0, 0), radius1=.05, radius2=.01, depth=.07, vertices=20)
    for i in range(3):
        c = L.cow((0, 0, 0), 0, .14)
        e = K.empty("std", (0, 0, 0))
        c[0].parent = e
        _on(BN, e, .43, -.7 + .7 * i, .2, PI / 2)
    PN = K.tube("pen", [(0, 0, 0), (0, 0, .05), (0, 0, .38)], .020, INK(), None, [.2, 1, 1])
    z, b = ziad(), burghi()
    hm = K.pbr("g_hlm", (.80, .88, .66), .03, coat=1., alpha=.10)
    BH = ball(hm, None, (0, 0, 0), .50)
    LB = K.light("POINT", (0, 4.6, 3.4), 0, (1, .84, .56), .5)
    keylight(1.2, (0, 1.4, 2.0))

    def anim(t, lt, u):
        lf = 1 if u < .30 or u > .5 else .3
        sw = .16 * math.sin(2.4 * t) * lf
        for i, (s, x, y, z_) in enumerate(SS):
            s.put((x, y, z_), (0, .1 * math.sin(2 * t + i), .5 * math.sin(1.2 * t + 2 * i)), .75)
        mo.location, mo.rotation_euler = (.10 + .5 * sw, 6.0, 1.10), (0, -sw, 0)
        for q, o in zip((-1, 1), RP):
            p = Vector(mo.location) + Matrix.Rotation(-sw, 3, "Y") @ Vector((q * .80, 0, .32))
            A.pts(o, [p, (q * .80, 6.0, 5.2)])
        f.R.location = Vector(mo.location) + Vector((0, -.02, -.62))
        f.R.rotation_euler = (-.12 * abs(math.sin(9 * t)) * lf, -sw, 0)
        pk = seg(u, .36, .42)
        h = hnd(1, 1.5 + .2 * math.sin(3 * t)) if u < .30 else (.52, -.34, 1.02) if u < .5 else hnd(1, .8)
        f.pose(t, look=(0, .2) if u < .30 else (.8, .1), wide=.8, brow=1.0, talk=.9 * abs(math.sin(10 * t)) * lf, nod=-.10 * lf, blink=lt - 1.7, a=h, b=(-.16, -.36, .72) if lf == 1 else (-.34, -.14, .62))
        w = Vector(f.R.location) + .85 * Vector((h[0], h[1], h[2]))
        A.pts(PN, [w + Vector((.36, -.10, .06)), w + Vector((.31, -.09, .05)), w + Vector((.0, 0, 0))] if .30 < u < .5 else [(0, 0, -30), (0, 0, -30.1), (0, 0, -30.2)])
        go = seg(u, .42, .64)
        b0 = Vector((1.36, 5.55, 1.62 + .05 * math.sin(2 * t)))
        an = 15 * go
        BN.location = b0 + Vector((1.5 * go * math.sin(an), -.9 * go * math.cos(an) * .8, 1.1 * go + .5 * math.sin(1.4 * an) * go)) if go < 1 else (0, 0, -30)
        BN.scale = (1 - .80 * go,) * 3
        BN.rotation_euler = (0, 2.0 * an, an) if go > 0 else (0, .06 * math.sin(2 * t), .3)
        li = ease(seg(u, .66, .72))
        LB.data.energy = 150 * li
        z.location = (1.95, 5.2, .02)
        pl = math.sin(PI * seg(u, .60, .72))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.26, -.30, 1.66 - .24 * pl, -1.3, .1), 1, yaw=-.45, pitch=.02, brows=.4, blink=lt - 2.0)
        bu(T, t, lt, b, -1.65, 5.3, .5, z=.02, look=(.7, .3) if u < .7 else (0, .1), wide=1.1 + .5 * (u > .42), brow=.9 - 1.0 * (u > .74), tilt=.04 * math.sin(3 * t), arms=(1.5, 1.4), blink=lt - 2.8)
        BH.location = (-1.65, 5.28, 1.62)
        dolly(ease(u), (-.55, .55, 1.25), (.35, .85, 1.45), (-.05, 6, 1.32), (.15, 6, 1.35), lerp(22, 23, u), (-.05, .05))
        return {}
    return anim


def s_rocket(S, T):
    """The rocket of a dustbin and a funnel stands in the meadow with a price on a tag; Burghi turns out all his pockets: one button, one moth; the rocket coughs, a small flame, hops a hand high, falls over; the tag stays in the air."""
    P.air("noon53", 1.6)
    yard(88, (-5.0, 15), .3, ((5.4, 13.5, 1.4, 2),), ((-9, 9, 12.4),))
    R_, fl = _rocket(None, 1.0)
    TG = K.empty("tag", (0, 0, 0))
    hb(IVOR(), TG, (0, 0, -.18), (.20, .008, .13), bevel=.004)
    ring(BRAS(), TG, (0, -.010, -.09), .020, .006, (PI / 2, 0, 0))
    V.digits("999", RED(), .20, .004, .002, TG, (0, -.012, -.27))
    TS = K.tube("tgs", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .007, INK(), None)
    b = burghi()
    PK = [K.mesh("pkt", [(-.07, 0, 0), (.07, 0, 0), (.055, -.01, -.17), (-.055, -.01, -.17)], [(0, 1, 2, 3)], IVOR(), None, smooth=False) for _ in range(2)]
    for o in PK:
        o.modifiers.new("s", "SOLIDIFY").thickness = .03
    BU = K.empty("btn", (0, 0, 0))
    cyl(MUST(), BU, (0, 0, 0), .050, .014, n=40)
    for q in (-1, 1):
        cyl(INK(), BU, (q * .015, 0, .003), .007, .012, n=12)
    MT = K.empty("mth", (0, 0, 0))
    ball(K.pbr("g_mtb", (.42, .30, .15), .95), MT, (0, 0, 0), (.014, .040, .014))
    WQ = []
    for q in (-1, 1):
        e = K.empty("mtw", (0, 0, 0), MT)
        K.mesh("mtw", [(0, .02, 0), (q * .11, .05, 0), (q * .09, -.045, 0), (0, -.02, 0)], [(0, 1, 2, 3)], K.pbr("g_mtw", (.62, .48, .26), .95), e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .004
        WQ.append((q, e))
    PF = [Puff(14, (.50, .44, .30), .55, 41), Puff(18, (.50, .44, .30), .55, 42)]
    CT = Cat()
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        c1 = math.sin(PI * seg(u, .52, .58))
        h = math.sin(PI * seg(u, .62, .72))
        fa = seg(u, .72, .84) ** 2
        R_.location = (.95 + .02 * math.sin(41 * t) * (.50 < u < .62), 5.4, -.10 + .45 * h + .22 * fa)
        R_.rotation_euler = (0, .10 * h + 1.52 * fa + .06 * math.sin(20 * (u - .84) * 8) * math.exp(-20 * max(0, u - .84)) * (u > .84), .15)
        fl.put(t, 1. if .60 < u < .74 else c1)
        PF[0].put(seg(u, .53, .72), (.95, 5.2, .12), 1.0, .8)
        PF[1].put(seg(u, .82, 1.04), (1.6, 5.1, .15), 1.5, .7)
        tp = Vector((.62, 4.95, 1.45)) + Vector((0, 0, .45 * h))
        dn = seg(u, .90, .97)
        TG.location = tp if u < .72 else Vector((.62, 4.95, 1.45 - 1.15 * dn * dn))
        TG.rotation_euler = (0, .12 * math.sin(3 * t), 0)
        A.pts(TS, [Vector(R_.location) + Vector((-.10, -.38, 1.65)), Vector(TG.location) + Vector((.02, 0, .10)), Vector(TG.location) + Vector((0, -.01, -.09))] if u < .72 else [Vector(TG.location) + Vector((.10, 0, .02)), Vector(TG.location) + Vector((.04, 0, .03)), Vector(TG.location) + Vector((0, -.01, -.09))])
        o_ = ease(seg(u, .10, .20))
        bx = -.75
        bu(T, t, lt, b, bx, 5.2, .15, z=.02, look=(0, -.6) if u < .42 else (.85, .1), wide=1.0 + .6 * (u > .5), brow=-.3 + 1.3 * (u > .5), nod=.12 * (u < .42), tilt=.05 * math.sin(3 * t), arms=(1.3 + .3 * o_, 1.3 + .3 * o_), blink=lt - 1.5)
        for q, o in zip((-1, 1), PK):
            o.location = (bx + q * .24, 4.93, .58)
            o.rotation_euler = (.9 * (1 - o_) + .1, q * .25, 0)
            o.scale = (1, 1, max(.05, o_))
        q = seg(u, .20, .34)
        BU.location = (bx + .24 + .25 * q, 4.85 - .3 * q, max(.02, .45 - .9 * q * q)) if q > 0 else (0, 0, -30)
        BU.rotation_euler = (1.4 * (1 - q), 0, 3 * q)
        q = seg(u, .20, 1.0)
        MT.location = (bx - .30 - .25 * q + .12 * math.sin(7 * t), 4.75, .55 + 1.5 * q + .08 * math.sin(11 * t)) if q > 0 else (0, 0, -30)
        MT.rotation_euler = (.6, 0, .5 * math.sin(3 * t))
        for s, e in WQ:
            e.rotation_euler = (0, -s * (.2 + .9 * math.sin(34 * t)), 0)
        CT.put(t, (-1.85, 5.0, 0), .55, 1.05, (.3, .7) if u < .5 else (.8, .1), 1.0 + .4 * (u > .5), lt - 2.2, .6, -.05, 0, 0, .1)
        dolly(ease(u), (-.65, .75, 1.05), (.30, 1.05, 1.35), (-.10, 6, 1.15), (.25, 6, 1.05), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_giveback(S, T):
    """Burghi rolls the rocket with a bow on a hand cart out of the picture, wheel squeaking, and waves it goodbye with a napkin; Ziad pulls a sheet from the table: a brass microscope as high as he is flashes, with seven glass plates in a row before it."""
    P.air("labo53", 1.6)
    room(3, 8.0)
    table(.55, 5.35, 1.05, .52, .60)
    SC = Scope()
    R_, fl = _rocket(None, .62)
    fl.put(0, 0)
    ring(RED(), R_, (0, 0, 1.0), .385, .035)
    for q in (-1, 1):
        ball(RED(), R_, (q * .13, -.42, 1.0), (.13, .05, .085), (0, q * .3, 0))
    CA = K.empty("crt", (0, 0, 0))
    hb(O.WOOD(1), CA, (0, 0, .24), (.50, .30, .03), bevel=.01)
    WH = []
    for x in (-.32, .32):
        for q in (-1, 1):
            e = K.empty("whl", (x, q * .32, .12), CA)
            ring(BRAS(), e, (0, 0, 0), .10, .022, (PI / 2, 0, 0))
            for k in range(2):
                hb(BRAS(), e, (0, 0, 0), (.09, .010, .012), (0, PI / 2 * k, 0), bevel=0)
            WH.append(e)
    K.tube("hnl", [(.48, 0, .26), (.78, 0, .62), (.92, 0, .86)], .022, O.WOOD(2), CA)
    n, m = 34, 26
    SH = K.mesh("sht", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("g_sht", (.040, .190, .150), .85, bump=.4, bscale=30, col2=(.055, .24, .19), cscale=2), None)
    SH.modifiers.new("s", "SOLIDIFY").thickness = .012
    GP = []
    for i in range(7):
        e = K.empty("gls", (-.15 + .235 * i, 4.98, .612))
        hb(K.pbr("g_lns", (.70, .80, .62), .03, coat=1., alpha=.25), e, (0, 0, .004), (.095, .045, .004), bevel=0)
        s = steak(3, e, .15)
        s.location, s.rotation_euler = (0, 0, .018), (-PI / 2, 0, i)
        GP.append(e)
    FS = [K.mesh("fls", [(0, 0, .14), (.018, 0, .018), (.14, 0, 0), (.018, 0, -.018), (0, 0, -.14), (-.018, 0, -.018), (-.14, 0, 0), (-.018, 0, .018)], [tuple(range(8))], glow("g_fls", (1, .90, .62), 2.0), None, smooth=False) for _ in range(3)]
    z, b = ziad(), burghi()
    keylight(1.4, (0, 1.5, 2.0))

    def anim(t, lt, u):
        go = ease(seg(u, .0, .52))
        x = lerp(-1.55, -4.4, go)
        CA.location = (x, 5.0, .02)
        for e in WH:
            e.rotation_euler = (0, x / .12, 0)
        R_.location, R_.rotation_euler = (x - .02, 5.0, .22), (0, .04 * math.sin(11 * t), .2)
        bk_ = ease(seg(u, .60, .78))
        bx = lerp(x + 1.12, -.95, bk_)
        bu(T, t, lt, b, bx, 5.05, lerp(-.75, .55, bk_), z=.02, look=(-.6, -.1) if bk_ < .5 else (.8, .1), wide=1.0 + .5 * bk_, brow=-.4 + 1.4 * bk_, tilt=.05 * math.sin(4 * t), arms=(1.6, 1.7) if bk_ <= 0 else (1.5, 1.5), blink=lt - 2.2)
        SC.put(t, (.85, 5.45, .60), -.25, 1.05, 0, .3 * math.sin(2 * t) * (u > .8))
        k = ease(seg(u, .50, .64))
        a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
        sq = (abs(np.cos(a)) ** 5 + abs(np.sin(a)) ** 5) ** -.2                                 # a wide, square thing under a cloth
        rr = np.where(v < .42, v / .42, 1 + .06 * (v - .42) / .58) * sq * (1 + .035 * np.sin(13 * a) * v ** 2)
        zz = np.where(v < .42, 1.94 + .03 * np.cos(7 * rr), 1.96 - 1.34 * np.maximum(0, (v - .42) / .58) ** 1.1)
        X_, Y_, Z_ = .70 + .80 * rr * np.cos(a), 5.45 + .42 * rr * np.sin(a), zz
        X_ = X_ + 1.15 * k * (1 - .35 * v) + .10 * k * np.sin(9 * v + 12 * t)
        Z_ = Z_ + .9 * math.sin(PI * min(1, k)) * (1 - v) * .9 - 1.25 * k ** 2 * (1 - .75 * v)
        Y_ = Y_ - .30 * k
        A.put(SH, np.stack([X_, Y_, np.maximum(Z_, .06 if k > .5 else .61)], -1).reshape(-1, 3))
        z.location = (2.05, 5.75, .02)
        h = Vector((.85 + 1.15 * k + .02, 5.2, 2.05 - .75 * k)) - Vector(z.location)
        g = seg(u, .40, .50)
        if u < .40:
            zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.36, -.32, 1.30 + .04 * math.sin(6 * t), -.6, .1), 1, yaw=-.55, pitch=.02, brows=.4, blink=lt - 1.4)
        else:
            zi(T, t, z, (.30, -.19, .98, 1.05, .35), (max(-.62, h.x), h.y, min(1.60, h.z), -.6, .1), 1, yaw=-.35, pitch=.04, brows=.9, blink=lt - 3.0)
        for i, o in enumerate(FS):
            q = seg(u, .66 + .07 * i, .78 + .07 * i)
            o.location = ((.98, .72, .90)[i], 5.10, (1.95, 1.48, 1.10)[i])
            o.scale = (max(1e-4, 1.2 * math.sin(PI * q)),) * 3
            o.rotation_euler = (0, 1.2 * q, 0)
        dolly(ease(u), (-.95, .65, 1.45), (.45, 1.05, 1.55), (-.85, 6, 1.12), (.45, 6, 1.22), lerp(22, 25, u), (-.04, .04))
        return {}
    return anim
