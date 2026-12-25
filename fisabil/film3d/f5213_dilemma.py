"""FILM 52, scene 13: put it out or leave it?

Lines: 0 B enough talk! let us put it out... and go home! | 1 Z wait! if we put it out, the gas escapes into the air! | 2 B and what is the problem? gas without fire! | 3 Z methane warms the earth... it is stronger than the gas of car exhausts! | 4 B how many times? | 5 Z more than twenty-eight times! | 6 B if we put it out: a problem! if we leave it: a problem! | 7 Z so we catch the gas before it arrives! | 8 B we close the restaurant... and the guest goes to sleep!"""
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
    from firehole import Blaze, Camel, Engine, Flames, Gas, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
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
SOURCES = [(3, 3, "EPA"), (5, 5, "EPA"), (7, 7, "RFE/RL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lid)), dict(t0=w(1) - .3, f=live(s_escape)), dict(t0=w(2) - .3, f=live(s_leash)), dict(t0=w(3) - .3, f=live(s_wrestle)),
            dict(t0=w(4) - .3, f=live(s_beads)), dict(t0=w(5) - .3, f=live(s_scales)), dict(t0=w(6) - .3, f=live(s_doors)), dict(t0=w(7) - .3, f=live(s_net)),
            dict(t0=w(8) - .3, f=live(s_shut))]


def _desert(seed, near=1.2, far=.30):
    P.air("nite52", 1.9)
    stars(160, seed, (24, 44))
    dunes(-.02, seed + 1, (near, 14.5), (-14, 14), .05, SCORCH())
    dunes(-.4, seed + 2, (13, 32), (-18, 18), far, SANDN())


def _potlid(par=None, r=2.1):
    """A pan lid as big as a house."""
    E = K.empty("lid", (0, 0, 0), par)
    V.lathe("lid", [(1.0 * r, 0), (1.03 * r, .02), (1.02 * r, .08), (.90 * r, .20), (.55 * r, .36), (.12 * r, .42), (0, .425)], COPP(), E, n=110)
    ring(BRAS(), E, (0, 0, .03), 1.02 * r, .045)
    cyl(O.WOOD(0), E, (0, 0, .52), .10, .20, n=40, bevel=.02)
    ball(O.WOOD(0), E, (0, 0, .68), (.24, .24, .13))
    return E


def s_lid(S, T):
    """The engine lifts a pan lid as big as a house on its ladder; Burghi conducts with a whistle and both arms; the flame in the hole looks up, licks a finger, tests the wind; the lid swings nearer, its shadow falls over the flame."""
    P.air("nite52", 1.9)
    stars(160, 151, (24, 44))
    PT = Pit((1.0, 7.6), 1.9, 1.2, None, 26, lit=430, seed=4)
    FL = Flames(PT.spots(90, 10, .4, (.7, 1.5)), 81)
    BZ = Blaze(1.35)
    LD = _potlid(None, 1.75)
    RP_ = [K.tube("rop", [(0, 0, 0)] * 2, .022, STEEL(), None) for _ in range(3)]
    b = burghi()
    keylight(1.3, (0, 1.9, 2.1))

    def anim(t, lt, u):
        PT.light(t)
        FL.put(t)
        q = ease(seg(u, .05, .95))
        sw = .10 * math.sin(2.2 * t)
        p = Vector((lerp(4.6, 1.3, q), 7.2, lerp(3.3, 2.55, q)))
        LD.location, LD.rotation_euler = p, (0, sw, 0)
        top = Vector((p.x + .3, 7.2, 6.4))
        for i, o in enumerate(RP_):
            a = 2 * PI * i / 3
            A.pts(o, [p + Vector((1.2 * math.cos(a), 1.2 * math.sin(a), .22)), top])
        f = seg(u, .22, .34)
        BZ.put((.95, 7.2, -.55), t, 1, (.5 * q, .3 + .5 * q), 1.1 + .4 * seg(u, .6, .8), lt - 1.8, .5 + .5 * q, .1, .25 * (1 - q), 0, ((.48, -.30, .60), (-.42 + .12 * f, -.36, .55 + .50 * f)), 1, .05 * math.sin(3 * t), mood=-.2 - .6 * seg(u, .5, .8))
        c = math.sin(2 * PI * 1.1 * lt)
        bu(T, t, lt, b, -1.75, 5.6, .35, z=.02 + .03 * abs(c), look=(.6, .5), wide=1.3, brow=1.0, tilt=.06 * c, arms=(2.45 + .40 * c, 2.45 - .40 * c), blink=lt - 2.9)
        dolly(ease(u), (-.65, .45, 1.25), (.45, .85, 1.75), (-.10, 6, 1.45), (.25, 6, 1.45), lerp(22, 23, u), (-.05, .05))
        return {}
    return anim


def s_escape(S, T):
    """The lid lies on the hole; it is dark and quiet, Ziad runs in with both hands up; the lid begins to hop like on a pot of beans; out squeezes the green one, thin as paper, then puffs up, dusts itself off and waves."""
    _desert(154)
    LD = _potlid(None, 1.75)
    for i in range(22):
        a = 2 * PI * i / 22
        ball(SCORCH(), None, (.9 + 2.05 * math.cos(a), 7.4 + 1.85 * math.sin(a), .02), (.34, .28, .16), (0, 0, a))
    LI = K.light("POINT", (.9, 5.4, .15), 30, (1, .48, .14), .3)
    G1 = Gas(1)
    z = B0.ziad()
    ga = K.pbr("f_gas", (.24, .40, .070), .5, sss=.4, coat=.4, emit=(.30, .5, .06), es=.10)
    PF = [(ball(ga, None, (0, 0, -30), .05), i / 12, (i * .618) % 1) for i in range(12)]
    keylight(1.35, (0, 1.9, 2.0))

    def anim(t, lt, u):
        hop = abs(math.sin(9 * lt)) * seg(u, .12, .26) * (1 - .7 * seg(u, .46, .60))
        LD.location = (.9, 7.4, .12 + .13 * hop)
        LD.rotation_euler = (.03 * math.sin(11 * lt) * hop, .07 * math.sin(9 * lt) * hop, 0)
        LI.data.energy = 30 * hop
        e = ease(seg(u, .30, .50))
        pu = ease(seg(u, .50, .60))
        sq = lerp(.16, 1.0, pu) + .22 * math.sin(PI * seg(u, .58, .66)) * math.cos(20 * seg(u, .58, .66))
        dst = seg(u, .66, .78)
        wv = seg(u, .80, .84)
        G1.put(t, (lerp(1.6, 1.15, e), lerp(6.6, 5.25, e), .06 + .30 * pu + .04 * math.sin(2.4 * t)), 1.15 if e > 0 else 0, (-.5 * (dst > 0), 0), 1.1, lt - 2.4, .3, .4 * wv, max(.14, sq), ((.56 - .35 * (0 < dst < 1), -.24, .24 + .08 * math.sin(22 * t) * (0 < dst < 1) + .45 * wv + .12 * wv * math.sin(9 * t)), (-.50 + .25 * (0 < dst < 1), -.28, .20 + .08 * math.sin(22 * t + 1) * (0 < dst < 1))))
        r = ease(seg(u, .0, .16))
        z.location = (lerp(-4.2, -1.15, r), 5.7, .02 + .05 * abs(math.sin(14 * lt)) * (r < 1))
        stp = 1 - ease(seg(u, .52, .66))
        zi(T, t, z, (.42, -.42, .98 + .50 * stp, .2, .3), (-.34, -.38, .98 + .46 * stp, .2, .3), 1, yaw=.35, pitch=.05, lean=.05 * stp, brows=1.2, blink=lt - 2.6)
        for o, p, c in PF:
            q = (.9 * t + p) % 1
            on = u > .5
            o.location = (1.15 + .9 * (c - .5), 5.3, .9 + 1.4 * q) if on else (0, 0, -30)
            o.scale = (.02 + .05 * math.sin(PI * q),) * 3
        dolly(ease(u), (.55, .35, 1.15), (-.35, .85, 1.35), (.10, 6, 1.05), (.15, 6, .98), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_leash(S, T):
    """Burghi walks the green one on a leash like a dog: polite people greet; it sniffs at a lamp post, does tricks for a biscuit; behind them ice cream melts in a boy's hand and a snowman becomes a puddle with a hat."""
    P.air("dawn52", 1.6)
    hb(K.pbr("f_pvm", (.40, .30, .16), .9, bump=.4, bscale=16), None, (0, 5.0, -.06), (12, 3.6, .06), bevel=0)
    for i in range(19):
        hb(K.pbr("f_grt2", (.24, .17, .09), 1.), None, (-9 + i, 5.0, .001), (.012, 3.6, .002), bevel=0)
    hb(OLIV(), None, (0, 10.6, .0), (12, 2, .10), bevel=0)
    for i in range(7):
        T0.house((-6.6 + 2.2 * i, 13.0, 0), .95, i) if i % 2 else K.tube("trk", [(-6.6 + 2.2 * i, 11.2, 0), (-6.55 + 2.2 * i, 11.2, 1.2)], .11, BARK(), None)
        if not i % 2:
            for j in range(4):
                ball(K.pbr("f_lf0", (.12, .27, .045), .8, sss=.2), None, (-6.6 + 2.2 * i + .32 * math.cos(1.6 * j), 11.2, 1.6 + .25 * math.sin(1.6 * j)), .48)
    cyl(IRON(), None, (2.35, 7.6, 1.3), .05, 2.6, n=20)
    ball(glow("f_yw", (1, .62, .20), 1.4), None, (2.35, 7.6, 2.72), .17)
    cyl(IRON(), None, (2.35, 7.6, .10), .13, .20, n=30, bevel=.02)
    G1 = Gas(2)
    CO_ = ring(S0.TOM(), None, (0, 0, 0), .30, .035)
    LS = K.tube("lsh", [(0, 0, 0)] * 8, .016, LEATHER(), None)
    b = burghi()
    SM_ = [ball(IVOR(), None, (3.75, 7.0, 0), .1) for _ in range(3)]
    PD = ball(K.pbr("f_pud", (.30, .44, .36), .05, coat=1.), None, (3.75, 7.0, .01), .1)
    CA = K.tube("crt", [(0, 0, 0), (-.13, -.02, -.01), (-.26, -.03, -.03)], .035, K.pbr("f_car", (.70, .24, .02), .6), None, [1, .7, .15])
    HT = K.empty("hat", (0, 0, 0))
    V.lathe("hat", [(.30, 0), (.29, .02), (.19, .025), (.18, .24), (.17, .26), (0, .265)], LEATHER(), HT, n=50)
    f = folk("lady", (0, 0, 0), 0, .84)
    IC_ = K.empty("ice", (0, 0, 0))
    K.prim("cone", "ice", K.pbr("f_wfl", (.52, .31, .10), .8, bump=.8, bscale=20), IC_, loc=(0, 0, -.10), rot=(PI, 0, 0), radius1=.075, radius2=.01, depth=.22, vertices=30)
    SC = ball(CREAM(), IC_, (0, 0, .05), .1)
    DP = [ball(CREAM(), IC_, (0, 0, -30), .02) for _ in range(4)]
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        w = u * 1.0
        x = lerp(-2.4, .10, w)
        st = 7 * t
        bu(T, t, lt, b, x, 5.5, .45, z=.02 + .03 * abs(math.sin(st)), look=(.5, 0) if u < .6 else (0, 0), wide=1.15, brow=.9, tilt=.05 * math.sin(st), arms=(2.0, 1.7 + .1 * math.sin(st)), blink=lt - 2.1)
        gx = x + 1.55
        tr = math.sin(PI * seg(u, .62, .80))
        G1.put(t, (gx, 5.45, .06 + .10 * abs(math.sin(st + 1)) + .75 * tr), .95, (.6, 0), 1.1, lt - 1.4, .5, .5, 1 + .10 * math.sin(2 * st), None, 2 * PI * seg(u, .64, .78))
        CO_.location, CO_.rotation_euler = (gx, 5.45, G1.E.location.z + .13), (.10, 0, 0)
        CO_.scale = (.95,) * 3 if tr < .02 else (.001,) * 3
        hd = Vector((x + .50, 5.16, 1.12))
        A.pts(LS, [hd.lerp(Vector((gx - .28, 5.35, G1.E.location.z + .16)), i / 7) + Vector((0, 0, -.22 * math.sin(PI * i / 7))) for i in range(8)])
        me = ease(seg(u, .05, .85))
        for i, o in enumerate(SM_):
            r0 = (.42, .31, .22)[i]
            z0 = (.36, .92, 1.36)[i]
            k = 1 - me * (1.0 if i == 0 else 1.05)
            o.location = (3.15 + .05 * math.sin(i + 3 * me), 7.0, z0 * max(.02, 1 - 1.02 * me))
            o.scale = (r0 * (1 + .25 * me) * max(.01, k) ** .4, r0 * max(.01, k) ** .4, r0 * max(.02, k))
        PD.location, PD.scale = (3.15, 6.95, .008), (.15 + .75 * me, .1 + .45 * me, .012)
        hz = lerp(1.54, .03, me)
        HT.location, HT.rotation_euler = (3.15, 7.0, hz), (0, .3 * me, 0)
        CA.location = (3.02, 6.78, max(.05, lerp(1.36, .04, me)))
        f.R.location, f.R.rotation_euler = (1.95, 8.2, .02), (0, 0, -.2)
        f.pose(t, look=(-.6, -.2), wide=1.0 + .6 * me, brow=.8, blink=lt - 1.7, talk=.3 * me, a=(.34, -.34, .84), b=(-.34, -.24, .60))
        IC_.location = (1.95 + .84 * .34 - .05, 8.2 - .84 * .42, .02 + .84 * .98)
        SC.scale = (.10 * (1 + .1 * me), .10, .10 * (1 - .7 * me))
        for i, o in enumerate(DP):
            e = (1.1 * t + i / 4) % 1
            o.location = (.05 * math.sin(3 * i), -.05, .0 - .7 * e * e)
            o.scale = (.016, .016, .026)
        dolly(ease(u), (-.95, .45, 1.15), (.55, .65, 1.25), (-.65, 6, 1.02), (.75, 6, 1.02), lerp(24, 24, u), (-.05, .05))
        return {}
    return anim


def s_wrestle(S, T):
    """Arm wrestling on a barrel: the small green one against the big grey cloud from an exhaust pipe; the grey one laughs, pushes, sweats; the green one yawns and lays its arm down: bang, the grey one flies back into the pipe; Ziad is the umpire."""
    P.air("film52", 1.5)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.8, 2.4), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4.5, .05), bevel=0)
    for i in range(3):
        K.tube("bnt", [(-6 + 4 * i, 8.6, 3.6), (-4 + 4 * i, 8.6, 3.2), (-2 + 4 * i, 8.6, 3.6)], .012, LEATHER(), None)
        for j in range(5):
            q = (j + .5) / 5
            K.mesh("bnf", [(-6 + 4 * i + 4 * q - .16, 8.58, 3.6 - 1.55 * q * (1 - q)), (-6 + 4 * i + 4 * q + .16, 8.58, 3.6 - 1.55 * q * (1 - q)), (-6 + 4 * i + 4 * q, 8.58, 3.22 - 1.55 * q * (1 - q))], [(0, 1, 2)], (MUST(), OLIV(), S0.TOM())[(i + j) % 3], None, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .01
    V.lathe("brl", [(.42, 0), (.50, .20), (.53, .42), (.50, .64), (.42, .84), (0, .84)], O.WOOD(1), None, n=80).location = (.10, 5.7, 0)
    for z_, r in ((.16, .49), (.66, .505)):
        ring(IRON(), None, (.10, 5.7, z_), r, .022)
    K.tube("exh", [(4.6, 7.6, .45), (3.3, 7.4, .45), (2.65, 7.1, .50)], .24, STEEL(), None)
    ring(INK(), None, (2.62, 7.09, .50), .16, .10, (0, PI / 2 + .1, .4))
    G1, G2 = Gas(3), Gas(4, True)
    z = B0.ziad()
    SW = [ball(K.pbr("f_drp", (.20, .42, .35), .08, coat=1.), None, (0, 0, -30), .03) for _ in range(5)]
    DU = [(ball(K.pbr("f_dst", (.60, .46, .24), .95, alpha=.5), None, (0, 0, -30), .05), i / 14, (i * .618) % 1) for i in range(14)]
    keylight(1.4, (0, 1.9, 1.8))

    def anim(t, lt, u):
        pr = seg(u, .10, .62)
        bg = ease(seg(u, .70, .76))
        a = -.35 * pr + .06 * math.sin(16 * t) * (0 < pr) * (bg <= 0) + 1.75 * bg
        J = Vector((.10, 5.55, .90))
        fist = J + Vector((.42 * math.sin(a), 0, .42 * math.cos(a)))
        fl = seg(u, .77, .94)
        ya = math.sin(PI * seg(u, .52, .70))
        g1 = Vector((-.95, 5.85, .28))
        s1 = .95
        loc2 = Vector((1.45, 6.0, .10)).lerp(Vector((2.55, 7.1, .30)), ease(fl))
        s2 = 1.65 * (1 - .85 * ease(fl))
        h1 = (fist - g1) / s1
        G1.put(t, tuple(g1), s1, (.7 * (ya < .2), 0), 1.0 - .5 * ya, .05 if ya > .4 else lt - 2.0, .1, .9 * ya + .3 * bg, 1, (tuple(h1), (-.50, -.2, .22 + .25 * bg)))
        h2 = (fist - loc2) / s2 if fl <= 0 else Vector((-.6, -.3, .5))
        G2.put(t, tuple(loc2), s2, (-.7, -.1), 1.1 + .5 * bg, lt - 1.6, -.8 + 1.6 * bg, .5 * abs(math.sin(9 * t)) * (u < .3) + .8 * bg, 1 + .05 * math.sin(16 * t) * (0 < pr) * (bg <= 0), ((.50, -.2, .30), tuple(h2)), .5 * ease(fl))
        for i, o in enumerate(SW):
            e = (1.6 * t + i / 5) % 1
            o.location = (1.0 + .25 * i, 5.35, 1.55 + .5 * e - 1.3 * e * e) if .28 < u < .72 else (0, 0, -30)
            o.scale = (.022, .022, .036)
        for o, p, c in DU:
            e = seg(u, .745 + .02 * p, .88 + .06 * p)
            o.location = (.55 + 1.2 * (c - .4) * e, 5.4 - .3 * e, .92 + .5 * e * p) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.04 + .13 * math.sin(PI * e),) * 3
        z.location = (.20, 6.75, .02)
        ar = ease(seg(u, .80, .88))
        zi(T, t, z, (.34, -.42, 1.00 + .05 * math.sin(3 * t), 0, .3), (lerp(-.34, -.42, ar), lerp(-.42, -.10, ar), lerp(1.0, 1.92, ar), 0, .4), 1, yaw=.4 * (pr < .4) - .4 * (pr >= .4), pitch=.14 * (1 - ar), brows=1.0 + .3 * bg, blink=lt - 2.7)
        dolly(ease(u), (-.65, .45, 1.45), (.45, .75, 1.35), (.05, 6, 1.12), (.25, 6, 1.08), lerp(25, 25, u), (-.05, .05))
        return {}
    return anim


def s_beads(S, T):
    """Burghi counts: on an abacus as big as a house front he shoves beads with his whole body, on roller skates from row to row; the last bead bounces back and pushes him out of the picture; his hand comes back and asks: how many?"""
    P.air("gold52", 1.55)
    dunes(-.02, 157, (1.0, 26), (-18, 18), .08)
    hb(O.WOOD(1), None, (.25, 7.0, .10), (2.75, .16, .12), bevel=.04)
    hb(O.WOOD(1), None, (.25, 7.0, 3.45), (2.75, .16, .12), bevel=.04)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (.25 + 2.65 * q, 7.0, 1.77), (.13, .16, 1.78), bevel=.04)
    MA = (S0.TOM(), MUST(), OLIV(), PETR(), LEATHER())
    BD = []
    for j in range(5):
        z_ = .58 + .60 * j
        cyl(STEEL(), None, (.25, 7.0, z_), .022, 5.2, (0, PI / 2, 0), n=16)
        for i in range(7):
            BD.append((ball(MA[j], None, (0, 7.0, z_), (.155, .25, .25)), i, j, z_))
    b = burghi()
    C1 = Camel()
    keylight(1.45, (0, 1.9, 2.0))

    def anim(t, lt, u):
        N = 3
        q = u / .74 * N
        r_ = min(N - 1, int(q))
        w = q - r_ if u < .74 else 1
        sg = 1 if r_ % 2 == 0 else -1
        px = lerp(-2.6 * sg, 1.35 * sg, ease(seg(w, .05, .85)))
        for o, i, j, z_ in BD:
            xl, xr = -2.25 + .31 * i, .85 + .31 * i
            if j > 2:
                x = -2.25 + .31 * i if i < 3 + j % 2 else .85 + .31 * i
            else:
                s = 1 if j % 2 == 0 else -1
                if j < r_ or (j == r_ and w >= 1):
                    v = 1
                elif j == r_:
                    v = None
                else:
                    v = 0
                a, c = (xl, xr) if s > 0 else (xr, xl)
                if v is None:
                    fr = px + .52 * s
                    idx = i if s > 0 else 6 - i
                    x = max(a, fr + .31 * idx) if s > 0 else min(a, fr - .31 * idx)
                    x = min(x, c) if s > 0 else max(x, c)
                else:
                    x = lerp(a, c, v)
            o.location.x = x
        out = ease(seg(u, .78, .86))
        z_ = .58 + .60 * r_
        bz = max(.02, z_ - .75)
        x = px if u < .74 else lerp(1.35 * sg, 5.2, out)
        bu(T, t, lt, b, x, 5.95, .85 * sg * (w < .9), z=bz * (1 - out) + .02, look=(.6 * sg, .2), wide=1.3 - .5 * (0 < w < .85), brow=1.0 - .7 * (w < .85), tilt=.20 * sg * (0 < w < .85) + .8 * out, arms=(2.0, 2.0), blink=lt - 2.4)
        C1.put(t, (lerp(-3.4, -2.55, ease(seg(u, .5, .7))), 5.2, .02), .15, 1.0, None, .08 * math.sin(2 * t), (.6, .3), lt - 1.8, .5, 1.0, .3)
        dolly(ease(u), (.55, .15, 1.25), (-.45, .55, 1.65), (.15, 6, 1.55), (.25, 6, 1.62), lerp(22, 21, u), (.05, -.05))
        return {}
    return anim


def s_scales(S, T):
    """A market scale: in the left pan one little jar with the green one; into the right Ziad throws grey clouds in sacks: one, five, ten... twenty-eight; the jar still sits below and files its nails; the sacks pile up to the lamp and tip over."""
    P.air("film52", 1.55)
    hb(K.pbr("f_pl2", (.13, .27, .19), .9, bump=.4, bscale=20), None, (0, 8.8, 2.4), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4.5, .05), bevel=0)
    for i in range(3):
        hb(O.WOOD(1), None, (0, 8.55, 1.35 + .85 * i), (4.6, .20, .035), bevel=.01)
        r = random.Random(i)
        for j in range(15):
            V.lathe("jr", [(0, 0), (.13, 0), (.15, .05), (.15, .28), (.10, .36), (.11, .40), (0, .41)], (MUST(), LEATHER(), S0.TOM(), CREAM(), COPP())[r.randrange(5)], None, n=24).location = (-4.2 + .6 * j + r.uniform(-.08, .08), 8.5, 1.39 + .85 * i)
    PO_ = K.empty("pos", (.15, 6.3, 0))
    V.lathe("scl", [(.55, 0), (.52, .10), (.14, .18), (.07, .40), (.06, 2.2), (.12, 2.28), (0, 2.38)], BRAS(), PO_, n=70)
    BM = K.empty("bem", (.15, 6.22, 2.15))
    K.tube("bem", [(-1.45, 0, 0), (-.7, 0, .10), (0, 0, .06), (.7, 0, .10), (1.45, 0, 0)], .05, BRAS(), BM, [.6, 1, 1.3, 1, .6])
    PN, ST = [], []
    for i in range(2):
        E = K.empty("pnn", (0, 0, 0))
        V.lathe("pnn", [(0, 0), (.45, .02), (.62, .14), (.60, .14), (.43, .045), (0, .03)], BRAS(), E, n=80)
        PN.append(E)
        ST.append([K.tube("chn", [(0, 0, 0)] * 2, .010, BRAS(), None) for _ in range(3)])
    JR = K.empty("jar", (0, 0, 0))
    V.lathe("jar", [(0, 0), (.24, 0), (.27, .04), (.27, .50), (.21, .58), (.21, .64)], GLASS(), JR, n=60)
    cyl(BRAS(), JR, (0, 0, .67), .22, .07, n=50, bevel=.01)
    G1 = Gas(5)
    gm = K.pbr("f_smd", (.20, .155, .095), 1., bump=.6, bscale=3, sss=.1)
    SK = []
    rn = random.Random(7)
    lay = [(0, 9), (1, 8), (2, 6), (3, 4), (4, 1)]
    for l, c in lay:
        for j in range(c):
            a = 2 * PI * j / c + .5 * l
            rr = (.36, .30, .23, .14, 0)[l]
            E = K.empty("sck", (0, 0, 0))
            ball(gm, E, (0, 0, .11), (.155, .14, .125))
            ball(gm, E, (0, 0, .24), (.05, .05, .05))
            ring(MUST(), E, (0, 0, .215), .035, .012)
            SK.append((E, Vector((rr * math.cos(a), rr * math.sin(a), .07 + .19 * l)), rn.uniform(-.2, .2)))
    z = B0.ziad()
    FI = hb(STEEL(), None, (0, 0, 0), (.014, .006, .10), bevel=.003)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        n = len(SK)
        c = seg(u, .06, .74) * n
        tl = -.20 + .015 * math.sin(20 * t) * (c - int(c) > .8)
        BM.rotation_euler = (0, tl, 0)
        P2 = []
        for i, q in enumerate((-1, 1)):
            h = BM.location + Vector((q * 1.45 * math.cos(tl), 0, -q * 1.45 * math.sin(tl)))
            p = h + Vector((0, 0, -1.28))
            PN[i].location = p
            P2.append(p)
            for k, o in enumerate(ST[i]):
                a = 2 * PI * k / 3 + .5
                A.pts(o, [h, p + Vector((.60 * math.cos(a), .60 * math.sin(a), .14))])
        # the light side (sacks) is up, the jar is down
        lo, hi = (P2[0], P2[1]) if P2[0].z < P2[1].z else (P2[1], P2[0])
        JR.location = lo + Vector((0, 0, .04))
        G1.put(t, lo + Vector((0, 0, .08)), .46, (.6, .5) if u > .8 else (.0, -.6), .9, lt - 2.2, .1, .3 * (u > .8), 1, ((.30, -.36, .36), (-.28, -.36, .34 + .03 * math.sin(15 * t))))
        FI.location = lo + Vector((-.03, -.24, .26 + .02 * math.sin(15 * t)))
        FI.rotation_euler = (0, 1.0, 0)
        tp = ease(seg(u, .84, .98))
        hs = Vector((1.05, 5.45, 1.35)) if hi.x < .15 else Vector((-.95, 5.45, 1.35))
        for i, (E, p, f) in enumerate(SK):
            e = min(1, max(0, c - i))
            en = hi + p + Vector((0, 0, .02))
            if i >= n - 5:
                fa = seg(tp, .1 * (n - 1 - i) * .5, .7 + .05 * (n - 1 - i))
                en = en + Vector((-.95 * fa * (1 if hi.x < 0 else -1), -.5 * fa, .3 * math.sin(PI * fa) - (en.z - .02) * fa ** 2))
            E.location = hs.lerp(en, e) + Vector((0, 0, .45 * math.sin(PI * e))) if e > 0 else (0, 0, -30)
            E.rotation_euler = (0, 5 * (1 - e) + f, i)
        zx = 2.35 if hi.x > .15 else -2.0
        z.location = (zx - .1, 5.75, .02)
        cy = c - int(c)
        g = 1 if 0 < c < n else 0
        sd = -1 if zx > 0 else 1
        h1 = Vector((sd * (.30 + .25 * g * math.sin(PI * cy)), -.36, 1.05 + .35 * g * cy))
        ot = Vector((-sd * .30, -.19, .98))
        A1, B1 = (h1, ot) if sd > 0 else (ot, h1)
        zi(T, t, z, (A1.x, A1.y, A1.z, .3, .3), (B1.x, B1.y, B1.z, .3, .3), 1, yaw=sd * .4, pitch=0, lean=0, brows=1.0 + .3 * tp, blink=lt - 2.6)
        dolly(ease(u), (-.55, .35, 1.35), (.45, .65, 1.55), (.10, 6, 1.35), (.15, 6, 1.40), lerp(23, 23, u), (-.05, .05))
        return {}
    return anim


def s_doors(S, T):
    """A corridor with two doors: Burghi opens the left one: the green one falls out over him; shut; he opens the right one: flames up to the ceiling; shut; left, right, faster and faster; in the end he sits between the doors on a fire bucket, scorched and green."""
    P.air("film52", 1.5)
    hb(TILE(), None, (0, 7.4, .60), (9, .08, .62), bevel=0)
    hb(MUST(), None, (0, 7.33, 1.24), (9, .03, .035), bevel=.01)
    pl = K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20)
    hb(pl, None, (0, 7.4, 3.6), (9, .08, 2.35), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 3.4, .05), bevel=0)
    DR = []
    for i, x in enumerate((-1.75, 1.75)):
        hb(K.pbr("f_ovi", (.16, .070, .025), .8, bump=.4, bscale=12), None, (x, 7.31, 1.16), (.62, .02, 1.14), bevel=0)
        for q in (-1, 1):
            hb(O.WOOD(2), None, (x + q * .70, 7.28, 1.20), (.08, .06, 1.22), bevel=.02)
        hb(O.WOOD(2), None, (x, 7.28, 2.42), (.80, .06, .09), bevel=.02)
        D1 = K.empty("dor", (x - .62 if i == 0 else x + .62, 7.24, 0))
        m = (OLIV(), S0.TOM())[i]
        sg = 1 if i == 0 else -1
        hb(m, D1, (sg * .62, -.02, 1.15), (.61, .035, 1.12), bevel=.015)
        for zz in (.62, 1.68):
            hb(m, D1, (sg * .62, -.06, zz), (.42, .015, .36), bevel=.02)
        ball(BRAS(), D1, (sg * 1.10, -.11, 1.10), .05)
        DR.append((D1, sg))
    G1 = Gas(6)
    FL = Flames([(1.75 + .16 * i, 7.0 - .12 * (i % 2), .05, 1.15 + .35 * math.sin(3 * i)) for i in range(-3, 4)], 82)
    LI = K.light("POINT", (1.75, 6.2, 1.2), 0, (1, .5, .15), .3)
    E, wa = bucket(None, 1.15)
    E.location = (0, 5.7, .02)
    b = burghi()
    keylight(1.45, (0, 1.9, 1.8))
    PL_ = ((.05, .20, 0), (.27, .42, 1), (.48, .56, 0), (.60, .68, 1), (.71, .76, 0), (.78, .83, 1))

    def anim(t, lt, u):
        op = [0., 0.]
        tx = 0.
        for a, c, k in PL_:
            v = ease(seg(u, a, a + .28 * (c - a))) * (1 - ease(seg(u, c - .22 * (c - a), c)))
            op[k] = max(op[k], v)
        xs = [(0, 0.)]
        for a, c, k in PL_:
            xs += [(a, (-.85, .85)[k]), (c, (-.85, .85)[k])]
        xs += [(.88, 0.), (1.01, 0.)]
        for (a, x0), (c, x1) in zip(xs, xs[1:]):
            if a <= u < c or c == 1.01:
                tx = lerp(x0, x1, ease(seg(u, a, c)))
                if u < c:
                    break
        for (D1, sg), v in zip(DR, op):
            D1.rotation_euler = (0, 0, -sg * 1.55 * v)
        G1.put(t, (-1.75 + .10 * math.sin(3 * t), lerp(7.6, 6.75, op[0]), .20 + .55 * op[0]), 1.25 * op[0], (.6, -.3), 1.2, lt - 1.9, .6, .7 * op[0], 1 + .08 * math.sin(9 * t), ((.62, -.34, .55 + .1 * math.sin(8 * t)), (-.55, -.3, .5)))
        FL.put(t, op[1])
        LI.data.energy = 190 * op[1] * (1 + .15 * math.sin(12 * t))
        sit = ease(seg(u, .84, .90))
        mv = min(1, abs(tx) * 3)
        bu(T, t, lt, b, tx, lerp(6.0, 5.7, sit), 0 if sit > 0 else .5 * (1 if tx > 0 else -1), z=lerp(.02 + .05 * abs(math.sin(14 * t)) * (mv < 1), .42, sit), look=(.7 * (1 if tx > 0 else -1), 0) if sit <= 0 else (0, 0), wide=1.3 + .4 * max(op) - .3 * sit, brow=1.0 - .9 * sit, tilt=-.14 * tx * max(op) + .04 * math.sin(3 * t), nod=.06 * sit, arms=(1.9 + .5 * op[1], 1.9 + .5 * op[0]), blink=9 if sit <= 0 else lt - 5.5)
        dolly(ease(u), (.55, .15, 1.35), (-.25, .85, 1.35), (.05, 6, 1.25), (.0, 6, 1.12), lerp(22, 25, u), (.04, -.05))
        return {}
    return anim


def s_net(S, T):
    """The ground cut open: green bubbles walk along the crack to the hole in the middle, where the flame waits with a spoon; before they arrive Ziad catches them down there with a butterfly net and pours them into the pipe of a well; the flame holds an empty plate."""
    P.air("film52", 1.45)
    hb(K.pbr("f_erd", (.21, .125, .055), .95, bump=1., bscale=5, col2=(.13, .075, .035), cscale=1.2), None, (0, 8.0, 1.0), (9, .3, 3.0), bevel=0)
    hb(K.pbr("f_erd", (.21, .125, .055), .95, bump=1., bscale=5, col2=(.13, .075, .035), cscale=1.2), None, (0, 5.6, -.22), (9, 2.4, .22), bevel=.02)
    r = random.Random(31)
    for i in range(34):
        x, zz = r.uniform(-6, 6), r.uniform(.4, 3.6)
        s = r.uniform(.07, .24)
        ball(STONE9(), None, (x, 7.72, zz), (s * 1.3, .10, s))
    PT = K.empty("pit", (2.35, 7.2, 0))
    ball(K.pbr("f_ovi", (.16, .070, .025), .8, bump=.4, bscale=12), PT, (.25, .42, .85), (1.15, .12, 1.15))
    BZ = Blaze(1.12)
    LI = K.light("POINT", (2.3, 6.0, 1.3), 90, (1, .5, .15), .3)
    DS = V.lathe("pla", [(0, 0), (.13, .005), (.19, .03), (.185, .04), (.12, .018), (0, .015)], IVOR(), None, n=50)
    W1, WH, ND = well((-1.05, 7.0, .02), 1.25)
    K.tube("pip", [(-1.05, 7.0, 1.4), (-1.05, 7.0, 4.6)], .12, PETR(), None)
    FN = V.lathe("fun", [(.09, 0), (.10, .12), (.36, .42), (.34, .42), (.08, .13), (.07, 0)], COPP(), None, n=60)
    FN.location = (-.42, 6.75, .78)
    z = B0.ziad()
    NT = K.empty("net", (0, 0, 0))
    cyl(O.WOOD(2), NT, (0, 0, .42), .020, .95, n=14)
    ring(BRAS(), NT, (0, 0, 1.13), .25, .016, (PI / 2, 0, 0))
    A2, Q2 = np.meshgrid(np.linspace(0, 2 * PI, 25), np.linspace(0, 1, 8))
    NM = K.mesh("ntm", np.zeros((200, 3)), OK.grid(25, 8), CREAM(), NT)
    NM.modifiers.new("w", "WIREFRAME").thickness = .009
    ga = K.pbr("f_gas", (.24, .40, .070), .5, sss=.4, coat=.4, emit=(.30, .5, .06), es=.10)
    BU = []
    for i in range(10):
        E = K.empty("gbu", (0, 0, 0))
        ball(ga, E, (0, 0, 0), .115)
        BU.append((E, Eyes(E, (0, -.10, .03), .46, .075)))
    keylight(1.55, (0, 1.9, 2.0))

    def anim(t, lt, u):
        LI.data.energy = 90 * (1 + .15 * math.sin(12 * t))
        cy = 1.05
        c = lt / cy
        k = int(c)
        q = c - k
        sw = ease(seg(q, .05, .45)) - ease(seg(q, .60, .95))
        z.location = (.20, 6.0, .02)
        h1 = Vector((.40 - .14 * (1 - sw), -.40, .80 + .42 * (1 - sw)))
        h2 = Vector((.06 - .05 * (1 - sw), -.44, .66 + .30 * (1 - sw)))
        zi(T, t, z, (h1.x, h1.y, h1.z, -.2, .1), (h2.x, h2.y, h2.z, -.2, .1), 1, yaw=.35 * sw - .45 * (1 - sw), pitch=.14, lean=.04, brows=1.0, blink=lt - 2.2)
        NT.location = Vector(z.location) + h2 + Vector((0, -.05, -.05))
        an = lerp(-1.05, 1.30, sw)
        NT.rotation_euler = (0, an, 0)
        A.put(NM, np.stack([.25 * (1 - Q2 ** 2 * .75) * np.cos(A2), .45 * Q2, 1.13 + .25 * (1 - Q2 ** 2 * .75) * np.sin(A2)], -1).reshape(-1, 3))
        hoop = Vector(NT.location) + Vector((1.13 * math.sin(an), .10, 1.13 * math.cos(an)))
        for i, (E, ey) in enumerate(BU):
            d = i - k                                                    # number i is caught in swing i
            s = .5
            if d < 0:
                p = Vector((0, 0, -30))
            elif d == 0:
                g = Vector((1.55, 6.05, .82))
                if q < .42:
                    p = g + Vector((lerp(.42, 0, q / .42), 0, 0))
                elif q < .78:
                    p = hoop
                else:
                    e = (q - .78) / .22
                    p = hoop.lerp(Vector((-.42, 6.70, 1.10)), e) + Vector((0, 0, .25 * math.sin(PI * e)))
                    s = .5 * (1 - .4 * e)
            else:
                p = Vector((1.55 + .42 * (d - max(0, (q - .42) / .58) * (d >= 1)), 6.05, .82 + .06 * math.sin(6 * t + i)))
                if p.x > 2.0:
                    p = Vector((2.0, 6.05, .82)) + Vector((-.05, 1.0, 0)) * (p.x - 2.0) + Vector((0, 0, -.55 * (p.x - 2.0)))
                    if p.y > 7.0:
                        p = Vector((0, 0, -30))
            E.location = p
            E.scale = (2 * s,) * 3
            ey.put((.6, 0) if d > 0 else (-.4, .3), 1.0 + .5 * (d == 0), lt - .8 - .4 * i, .3)
        WH.rotation_euler = (0, 2.2 * t, 0)
        ND.rotation_euler = (0, -1.2 + 2.2 * u + .15 * math.sin(9 * t), 0)
        sa = ease(seg(u, .2, .8))
        BZ.put((2.75, 6.75, .05), t, 1 - .22 * sa, (-.8, -.1), 1.1, lt - 1.9, .3 + .7 * sa, .1, .15 + .25 * sa, 0, ((.40, -.40, .52), (-.46, -.38, .56)), 1 - .12 * sa, 0, mood=.4 - 1.2 * sa)
        DS.location = BZ.E.matrix_basis @ Vector((-.46, -.48, .62))
        DS.rotation_euler = (0, .15 * math.sin(3 * t), 0)
        dolly(ease(u), (.75, .55, 1.35), (-.15, .65, 1.45), (.65, 6, 1.15), (.45, 6, 1.18), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_shut(S, T):
    """The restaurant "hole" closes: Burghi in the cook's cap puts chairs on tables, turns off a lamp, pulls the shutter; the big flame, the last guest, sits with an empty plate, yawns, gets smaller and lays its head on the table; Burghi covers it with the table cloth."""
    P.air("film52", 1.15)
    hb(K.pbr("f_pl3", (.33, .115, .045), .9, bump=.4, bscale=20), None, (0, 8.8, 2.4), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 8.72, .55), (9, .05, .58), bevel=.01)
    hb(TILE(), None, (0, 5, -.06), (9, 4.5, .05), bevel=0)
    SH = K.empty("shu", (-1.9, 8.66, 0))
    hb(glow("f_dsk", (.55, .30, .10), .6), None, (-1.9, 8.70, 2.05), (1.05, .02, .95), bevel=0)
    for i in range(16):
        hb(OLIV(), SH, (0, -.03, 3.0 - .12 * i + 1.92), (1.08, .035, .055), bevel=.012)
    hb(O.WOOD(1), None, (-1.9, 8.60, 3.12), (1.20, .12, .12), bevel=.02)
    hb(O.WOOD(1), None, (-1.9, 8.60, 1.05), (1.20, .10, .05), bevel=.02)
    TB = []
    for i, (x, y) in enumerate(((.75, 6.1), (2.95, 7.2), (-3.3, 7.4))):
        cyl(IVOR(), None, (x, y, .72), .70, .045, n=80, bevel=.012)
        V.lathe("clt", [(.71, 0), (.74, -.10), (.72, -.24)], S0.TOM() if i != 1 else MUST(), None, n=80, wave=.06).location = (x, y, .73)
        cyl(O.WOOD(1), None, (x, y, .36), .055, .70, n=20)
        cyl(O.WOOD(1), None, (x, y, .03), .30, .05, n=40, bevel=.01)
        TB.append((x, y))

    def chair(s=1.):
        E = K.empty("chr", (0, 0, 0))
        hb(O.WOOD(2), E, (0, 0, 0), (.20, .20, .025), bevel=.01)
        hb(O.WOOD(2), E, (0, .19, .32), (.20, .02, .10), bevel=.01)
        for a in (-1, 1):
            cyl(O.WOOD(2), E, (a * .17, .19, .17), .018, .42, n=10)
            for c in (-1, 1):
                cyl(O.WOOD(2), E, (a * .17, c * .17, -.21), .018, .40, n=10)
        return E
    C3 = [chair() for _ in range(3)]
    for i, E in enumerate(C3[1:]):
        E.location, E.rotation_euler = ((2.75, 7.15, .80), (3.25, 7.3, .80))[i], (PI, 0, .4 + i)
    C4 = chair()
    C4.location, C4.rotation_euler = (-3.3, 7.4, .80), (PI, 0, .2)
    LP = []
    for i, x in enumerate((-1.2, .75, 2.9)):
        cyl(INK(), None, (x, 6.6, 3.9), .010, 1.4, n=8)
        V.lathe("lmp", [(.34, 0), (.30, .10), (.10, .26), (0, .28)], MUST(), None, n=50).location = (x, 6.6, 3.0)
        LP.append(K.light("SPOT", (x, 6.6, 2.98), 420, (1, .72, .36), .1, (x, 6.6, 0), None, 95, .6))
    BZ = Blaze(1.25, cap=False)
    PL_ = V.lathe("pla", [(0, 0), (.20, .005), (.29, .04), (.28, .05), (.18, .02), (0, .017)], IVOR(), None, n=60)
    PL_.location = (.75, 5.75, .745)
    b = burghi()
    HT = K.empty("cht", (0, 0, 0))
    V.lathe("cht", [(.30, 0), (.31, .12), (.30, .16)], IVOR(), HT, n=60)
    for i in range(7):
        a = 2 * PI * i / 7
        ball(IVOR(), HT, (.19 * math.cos(a), .19 * math.sin(a), .26), (.16, .16, .15))
    ball(IVOR(), HT, (0, 0, .33), (.17, .17, .13))
    LI = K.light("POINT", (.75, 5.5, 1.5), 80, (1, .5, .15), .3)
    ZZ = [K.tube("zzz", [(-.08, 0, .10), (.08, 0, .10), (-.08, 0, -.10), (.08, 0, -.10)], .014, CREAM(), None) for _ in range(3)]
    keylight(1.15, (0, 1.9, 1.8))

    def anim(t, lt, u):
        k = [1 - seg(u, .30, .31), 1 - .55 * seg(u, .60, .61), 1 - seg(u, .44, .45)]
        for l, v in zip(LP, k):
            l.data.energy = 420 * v
        sh = ease(seg(u, .14, .34))
        SH.location.z = -1.92 * sh
        sl = ease(seg(u, .46, .72))
        yw = math.sin(PI * seg(u, .26, .46))
        LI.data.energy = 80 * (1 - .5 * sl) * (1 + .12 * math.sin((12 - 8 * sl) * t))
        BZ.put((.80, 6.75, .28 - .06 * sl), t, 1 - .24 * sl, (-.4 * (1 - sl), -.2), 1, 9 if yw < .3 else .05, .3, .1, max(.25, sl) if yw < .3 else .8, yw, ((.44 - .12 * sl, -.50, .52), (-.44 + .12 * sl, -.50, .52 + .35 * yw)), 1 + .10 * sl, .16 * sl, mood=.4)
        a1, a2 = ease(seg(u, .0, .12)), ease(seg(u, .50, .66))
        bx = lerp(-3.0, -1.35, a1) + .55 * a2
        by = lerp(7.2, 6.9, a1) - 1.25 * a2
        pl = ease(seg(u, .13, .18)) * (1 - ease(seg(u, .34, .40)))
        bu(T, t, lt, b, bx, by, (.0 if pl > .3 else .5), z=.02 + .04 * abs(math.sin(9 * t)) * (0 < a1 < 1 or 0 < a2 < 1), look=(-.4 * pl + .7 * (1 - pl), .7 * pl), wide=1.2, brow=.9, tilt=.04 * math.sin(3 * t), nod=0, arms=(1.8 + .5 * ease(seg(u, .74, .82)), 1.7 + 1.1 * pl * (1 - .6 * sh)), blink=lt - 3.1)
        M_ = b.matrix_basis
        HT.location, HT.rotation_euler = M_ @ Vector((0, -.02, 1.36)), (0, .04 * math.sin(3 * t), .2)
        C3[0].location, C3[0].rotation_euler = (-1.9, 6.4, .45), (0, 0, .7)
        for i, o in enumerate(ZZ):
            e = (.42 * t + i / 3) % 1
            o.location = (1.25 + .5 * e + .06 * math.sin(6 * e), 6.0, 1.45 + 1.0 * e) if u > .72 else (0, 0, -30)
            o.scale = ((.4 + 1.1 * e) * (1 - seg(e, .85, 1)),) * 3
        dolly(ease(u), (-.75, .35, 1.45), (.45, .95, 1.45), (-.45, 6, 1.35), (.30, 6, 1.08), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim
