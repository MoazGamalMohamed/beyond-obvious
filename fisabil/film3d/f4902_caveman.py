"""FILM 49, scene 2: the cave man.

Lines: 0 Z this happened to a real scientist! he put on a mask... and caught seven crows! | 1 B a mask? what mask? | 2 Z a cheap and frightening mask... of the cave man! | 3 B and did he eat them? | 4 Z no! he put rings on their legs... then he let them go! | 5 B this is a short story! and they lived happily! | 6 Z after some days he wore the mask a second time... and walked among the trees! | 7 B and what happened? | 8 Z screaming... from every tree!"""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import roost as N0
    import milky as Y0
    from milky import Milk, Boat, insp, room, BRAS, IVOR, LUM, OLIV, STEEL
    from roost import Car, Crow, Flock, Half, Leaves, RUBB, STONE9, SHELL, BARK, COPP, FEAT, BEAK, aim, chimney, disguise, fug, litter, mask, masked, noscrew, nut, ridge, roofs, screw, tree, wanted, ziad
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(0, 0, "University of Washington"), (2, 2, "NPR"), (4, 4, "University of Washington"), (6, 6, "National Wildlife"), (8, 8, "National Wildlife")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_net)), dict(t0=w(1) - .3, f=live(s_boxes)), dict(t0=w(2) - .3, f=live(s_shop)), dict(t0=w(3) - .3, f=live(s_plate)),
            dict(t0=w(4) - .3, f=live(s_rings)), dict(t0=w(5) - .3, f=live(s_happy)), dict(t0=w(6) - .3, f=live(s_walk)), dict(t0=w(7) - .3, f=live(s_popcorn)),
            dict(t0=w(8) - .3, f=live(s_scream))]


def s_net(S, T):
    """A misty morning in the park: peanuts on the grass, seven crows eat; the bush behind them has two eyebrows; whoosh: a net like a large tea strainer sails over them; the cave man stands there and is himself surprised."""
    P.air("park49", 1.0)
    ground((.18, .19, .060), (.24, .15, .050), amp=.05, seed=12)
    litter(60, 14)
    for i in range(5):
        tree((-5.6 + 2.9 * i, 9.5 + .8 * (i % 2), 0), 1.5, 41 + i, 1.15, i)
    r = random.Random(3)
    for i in range(26):
        ball(K.pbr("n_pea", (.70, .48, .20), .7, bump=.6), None, (r.uniform(-1.2, 1.2), r.uniform(3.6, 4.8), .02), (.040, .024, .022), (0, 0, r.uniform(0, 3)))
    F_ = Flock(7, 0, (None, "specs", None, "tie", None, "bow", None))
    BU = [ball(COPP(3 if i % 3 else 1), None, (.1 + .34 * (i % 5 - 2), 5.7 + .2 * (i % 2), .35 + .28 * (i // 5)), (.36, .32, .30)) for i in range(12)]
    f, m = masked("curator", "cave", (0, 0, 0), 0, 1.15)
    NE = K.empty("net", (0, 0, 0))
    n, k = 28, 7
    WE = [K.tube("net", [(0, 0, 0)] * (n + 1), .009, IVOR(), NE) for _ in range(k)] + [K.tube("net", [(0, 0, 0)] * 8, .009, IVOR(), NE) for _ in range(14)]
    ring(BRAS(), NE, (0, 0, 0), 1.45, .030, (0, 0, 0))
    z = ziad((-2.25, 4.6, 0))
    keylight(1.0, (0, 2.8, 1.2))
    assert BU and m

    def anim(t, lt, u):
        rise = ease(seg(u, .30, .42))
        ca = seg(u, .44, .56)
        hv = lerp(.65, .55, ca)
        for j in range(k):
            f_ = (j + 1) / k
            A.pts(WE[j], [(1.45 * (1 - f_ * .85) * math.cos(a), 1.45 * (1 - f_ * .85) * math.sin(a), hv * math.sin(f_ * PI / 2) * 1.2 + .03 * math.sin(5 * a + 6 * t)) for a in np.linspace(0, 2 * PI, n + 1)])
        for i in range(14):
            a = 2 * PI * i / 14
            A.pts(WE[k + i], [(1.45 * (1 - q * .85) * math.cos(a), 1.45 * (1 - q * .85) * math.sin(a), hv * math.sin(q * PI / 2) * 1.2) for q in np.linspace(0, 1, 8)])
        NE.location = (lerp(1.7, .0, ca), lerp(6.2, 4.2, ca), lerp(1.9, .03, ca ** 2) + .5 * math.sin(PI * ca)) if u > .28 else (0, 9, -9)
        NE.rotation_euler = (lerp(-1.1, 0, ca), lerp(.9, 0, ca), 0)
        pl = [(-.95 + .32 * i, 3.75 + .42 * (i % 3), 0, .7 * (-1) ** i + .3 * i) for i in range(7)]
        for i, (c, p) in enumerate(zip(F_.C, pl)):
            pk = max(0, math.sin(5 * t + 1.7 * i)) * (u < .40)
            j = u > .56
            c.put(t, (p[0], p[1], .18 * abs(math.sin(13 * t + i)) * j * math.exp(-3 * max(0, u - .56) * 3)), p[3], .95, (0, .3 * j - .4 * pk), lerp(.3, -.8, j), .9 * j * abs(math.sin(9 * t + i)), 0, .75 * pk, 0, 0, .7 + .7 * j)
        f.R.location = (.25, 6.0, lerp(-1.15, -.12, rise))
        th = ease(seg(u, .40, .52))
        f.pose(t, (0, -.3), 1.2, .3, .06 * math.sin(3 * t), .16 * th, blink=lt - 9, a=hnd(1, lerp(1.2, 1.8, th), -.3), b=hnd(-1, lerp(1.2, 1.8, th), -.3))
        zi(T, t, z, (lerp(.32, .44, rise), -.26, lerp(1.02, 1.18, rise), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.85, pitch=.05, brows=.6 + .4 * rise, blink=lt - 2.0)
        dolly(u, (-.55, .15, 1.25), (.35, -.55, 1.55), (-.20, 4.6, .85), (-.10, 4.8, .92), lerp(25, 22, u), (-.04, .05))
        return {}
    return anim


def s_boxes(S, T):
    """Burghi rummages in a chest of masks and pulls them on one by one: a sun, a fried egg, a cat, a cactus... this one?; Ziad shakes his head each time from behind the lid."""
    P.air("room49", 1.05)
    room(3)
    CH = K.empty("cst", (.75, 4.4, 0))
    hb(O.WOOD(1), CH, (0, 0, .30), (.62, .38, .30), bevel=.03)
    for x in (-.45, .45):
        hb(BRAS(), CH, (x, -.385, .30), (.04, .01, .30), bevel=.004)
    LD = K.empty("lid", (0, .38, .60), CH)
    hb(O.WOOD(1), LD, (0, -.38, .05), (.62, .38, .06), bevel=.03)
    LD.rotation_euler = (-1.75, 0, 0)
    MK = []
    su = K.empty("ms0", (0, 0, 0))
    ball(MUST(), su, (0, 0, 0), (.26, .06, .26))
    for i in range(12):
        a = PI * i / 6
        K.prim("cone", "ms0", S0.TOM(), su, loc=(.34 * math.cos(a), 0, .34 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.06, radius2=.004, depth=.14, vertices=12)
    eg = K.empty("ms1", (0, 0, 0))
    for i in range(9):
        a = 2 * PI * i / 9
        ball(IVOR(), eg, (.20 * math.cos(a), 0, .18 * math.sin(a)), (.17, .045, .15))
    ball(MUST(), eg, (.02, -.05, 0), (.13, .07, .13))
    ct = K.empty("ms2", (0, 0, 0))
    ball(LEATHER(), ct, (0, 0, 0), (.29, .08, .25))
    for q in (-1, 1):
        K.prim("cone", "ms2", LEATHER(), ct, loc=(q * .19, 0, .24), rot=(0, q * .3, 0), radius1=.09, radius2=.006, depth=.18, vertices=4)
        for j in range(3):
            K.tube("ms2", [(q * .07, -.08, -.05 - .02 * j), (q * .36, -.09, .02 - .06 * j)], .006, IVOR(), ct)
    ball(S0.TOM(), ct, (0, -.09, -.02), (.035, .03, .026))
    cs = K.empty("ms3", (0, 0, 0))
    ball(OLIV(), cs, (0, 0, 0), (.24, .10, .32))
    for i in range(18):
        a, h = 2.4 * i, -.24 + .027 * i
        K.prim("cone", "ms3", IVOR(), cs, loc=(.20 * math.cos(a) * (1 - h * h * 6), -.09, h), rot=(PI / 2, 0, 0), radius1=.010, radius2=.001, depth=.06, vertices=8)
    MK = [su, eg, ct, cs]
    for m in MK:
        for q in (-1, 1):
            ball(INK(), m, (q * .095, -.085, .045), (.045, .030, .052))
            ball(IVOR(), m, (q * .095 - .01, -.112, .060), (.014, .008, .014))
    b = fug()
    z = ziad((1.65, 5.2, 0))
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        f = min(3.99, u * 4.4)
        i, e = int(f), f - int(f)
        on = ease(seg(e, .05, .30)) * (1 - ease(seg(e, .80, 1.)) * (i < 3))
        hd = Vector((-.20, 3.62, 1.02))
        for j, m in enumerate(MK):
            if j == i:
                m.location = Vector((.65, 4.3, .55)).lerp(hd, on) + Vector((0, 0, .4 * math.sin(PI * on) * (on < 1)))
                m.rotation_euler = (0, .16 * math.sin(7 * t) * on, 0)
                m.scale = (1.15,) * 3
            else:
                m.location = (.55 + .18 * j, 4.3, .58)
                m.rotation_euler = (-1., .4 * j, 0)
                m.scale = (.75,) * 3
        bu(T, t, lt, b, -.20, 4.0, .10, z=.0, look=(.6, -.4), wide=1.2, brow=.9, tilt=.16 * math.sin(7 * t) * on, nod=.02, arms=(2.1 + .3 * math.sin(6 * t), lerp(1.3, 2.3, on)), blink=lt - 9)
        no = math.sin(13 * t) * (.35 < e < .75)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.44, -.26, 1.20, -.2, .5), 1, yaw=-.45 + .28 * no, brows=.2, blink=lt - 1.2)
        dolly(u, (-.65, .25, 1.45), (.45, -.15, 1.60), (.35, 4.5, .92), (.45, 4.6, .96), 27, (-.05, .05))
        return {}
    return anim


def s_shop(S, T):
    """The window of a joke shop: on a revolving stand noses, moustaches, ears; and in the middle on a cushion the cave man, with a price tag; Ziad's torch goes over him; he looks as if he were looking back; the price tag swings."""
    P.air("dusk49", .75)
    hb(PETR(), None, (0, 6.6, 2.), (6, .08, 2.6), bevel=0)
    hb(O.WOOD(1), None, (0, 4.6, .42), (2.6, .9, .42), bevel=.02)
    hb(S0.TOM(), None, (0, 3.68, .62), (2.6, .02, .16), bevel=.01)
    for i in range(13):
        ball(S0.TOM() if i % 2 else IVOR(), None, (-2.55 + .425 * i, 3.55, 3.05), (.22, .30, .16))
    ST = K.empty("std", (1.55, 4.9, .84))
    cyl(BRAS(), ST, (0, 0, .75), .02, 1.5)
    for j in range(3):
        for i in range(6):
            a = PI * i / 3 + .5 * j
            p = (.36 * math.cos(a), .36 * math.sin(a), .35 + .42 * j)
            K.tube("std", [(0, 0, p[2] + .06), (p[0], p[1], p[2] + .05)], .007, BRAS(), ST)
            if (i + j) % 3 == 0:
                ball(S0.TOM(), ST, p, .065)
            elif (i + j) % 3 == 1:
                for q in (-1, 1):
                    ball(LEATHER(), ST, (p[0] + q * .035 * math.sin(a), p[1] - q * .035 * math.cos(a), p[2]), (.05, .05, .022))
            else:
                ring(IVOR(), ST, p, .045, .008, (PI / 2, 0, a))
    hb(MUST(), None, (.10, 4.35, .92), (.34, .28, .08), bevel=.06)
    for q in (-1, 1):
        ball(S0.TOM(), None, (.10 + q * .34, 4.08, .92), .035)
    MK = mask("cave", None, (.10, 4.35, 1.30), 1.45)
    TG_ = K.empty("tag", (.42, 4.10, 1.20))
    K.tube("tag", [(-.06, .05, .12), (0, 0, 0)], .004, IVOR(), TG_)
    hb(IVOR(), TG_, (.03, 0, -.10), (.075, .004, .10), bevel=.01)
    ball(S0.TOM(), TG_, (.03, -.006, -.10), (.030, .003, .030))
    fl = [ball(OLIV(), None, (-1.6 + .22 * i, 4.9, .92 + .06 * (i % 2)), (.10, .10, .08)) for i in range(5)]
    z = ziad((-1.35, 3.35, 0))
    TC = K.empty("tch", (0, 0, 0))
    cyl(PETR(), TC, (0, .06, 0), .032, .20, (PI / 2, 0, 0))
    cyl(BRAS(), TC, (0, -.06, 0), .050, .06, (PI / 2, 0, 0))
    sp = K.light("SPOT", (-.9, 3.0, 1.35), 260, (1, .84, .52), .05, tgt=(.1, 4.3, 1.3), angle=26)
    keylight(.75, (0, 2.8, 1.4))
    assert fl

    def anim(t, lt, u):
        ST.rotation_euler = (0, 0, .7 * t)
        TG_.rotation_euler = (0, .25 * math.sin(3 * t), 0)
        MK.rotation_euler = (.02 * math.sin(2 * t), 0, -.25 * ease(seg(u, .3, .8)) + .05)
        h = Vector((z.location.x + .42, 3.35 - .20, 1.28 + .05 * math.sin(2.5 * t)))
        zi(T, t, z, (h.x - z.location.x, h.y - 3.35, h.z, .1, .1), (-.40, -.18, lerp(1.0, 1.28, seg(u, .4, .55)), -.1, .5), 1, yaw=1.0, pitch=.02, brows=.7, blink=lt - 1.7)
        z.rotation_euler = (0, 0, .55)
        tg = Vector((lerp(1.4, .10, ease(seg(u, .05, .35))), 4.3, 1.32 + .06 * math.sin(3 * t)))
        d = tg - h
        TC.location, TC.rotation_euler = h, (d.to_track_quat("-Y", "Z")).to_euler()
        sp.location, sp.rotation_euler = h + d.normalized() * .1, d.to_track_quat("-Z", "Y").to_euler()
        dolly(ease(u), (-.75, -.35, 1.55), (.15, .75, 1.40), (-.15, 4.3, 1.22), (.05, 4.3, 1.28), lerp(23, 27, u), (-.05, .04))
        return {}
    return anim


def s_plate(S, T):
    """Burghi's worst idea: a festive table, silver covers, the cave man with a bib and a fork; Burghi lifts his own cover to look: no crow, a boiled turnip; everybody breathes again; the turnip has a feather."""
    P.air("room49", 1.05)
    room(0)
    hb(IVOR(), None, (0, 4.6, .78), (2.0, .62, .05), bevel=.03)
    n, k = 60, 8
    a, f_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    K.mesh("tbc", np.stack([2.0 * a, 3.97 - .04 * np.sin(30 * a) * f_, .80 - .46 * f_], -1).reshape(-1, 3), OK.grid(n, k), S0.TOM(), None)
    CV = []
    for x in (-1.15, 0, 1.15):
        cyl(STEEL(), None, (x, 4.40, .845), .27, .02)
        e = K.empty("cvr", (x, 4.40, .855))
        V.lathe("cvr", [(.25, 0), (.235, .10), (.16, .20), (0, .24)], K.pbr("n_slv", (.50, .52, .42), .10, metal=1.), e, n=60)
        ball(BRAS(), e, (0, 0, .27), .035)
        CV.append(e)
    TU = K.empty("tur", (1.15, 4.40, .92))
    ball(IVOR(), TU, (0, 0, 0), (.13, .13, .10))
    ball(K.pbr("n_tur", (.46, .16, .08), .5), TU, (0, 0, .035), (.115, .115, .070))
    for i in range(3):
        K.tube("tur", [(0, 0, .09), (.03 * (i - 1), 0, .19), (.08 * (i - 1), 0, .25)], .012, OLIV(), TU)
    FE = ball(FEAT(0), None, (0, 0, -9), (.018, .006, .10))
    f, m = masked("mason", "cave", (-.35, 5.7, .0), 0, 1.05)
    hb(IVOR(), f.R, (0, -.30, .62), (.17, .012, .17), (-.1, 0, 0), bevel=.02)
    FO = K.empty("frk", (0, 0, 0))
    cyl(STEEL(), FO, (0, 0, 0), .012, .26)
    for i in range(3):
        cyl(STEEL(), FO, (-.025 + .025 * i, 0, .18), .006, .10)
    b = fug()
    for x in (-1.7, .55):
        cyl(BRAS(), None, (x, 4.85, .95), .02, .26)
        ball(glow("n_cdl", (1, .74, .34), 2.2), None, (x, 4.85, 1.13), (.020, .020, .040))
    keylight(1.05, (0, 2.8, 1.4))
    assert m

    def anim(t, lt, u):
        o = ease(seg(u, .44, .56))
        CV[2].location = (1.15 + .28 * o, 4.30, .855 + .50 * o)
        CV[2].rotation_euler = (0, .55 * o, 0)
        for i in (0, 1):
            CV[i].location.z = .855 + .012 * abs(math.sin(16 * t + i)) * (u < .44)
        TU.rotation_euler = (0, .10 * math.sin(4 * t) * (u > .56), 0)
        e = seg(u, .58, 1.)
        FE.location, FE.rotation_euler = (1.15 + .14 * math.sin(6 * t), 4.2, 1.60 - .45 * e) if u > .56 else (0, 0, -9), (.4, 1.2 * math.sin(5 * t), 0)
        f.pose(t, (.6, -.3), 1.2, .2, .08 * math.sin(3 * t), .05, blink=lt - 9, a=hnd(1, .8, -.3), b=(-.35, -.33, 1.05))
        FO.location, FO.rotation_euler = (-.72, 5.35, 1.12 + .05 * math.sin(10 * t)), (.1, -.2, 0)
        r_ = seg(u, .60, .66)
        bu(T, t, lt, b, 1.15, 5.35, -.08, z=.05, look=(-.2 - .5 * (u < .40), lerp(-.8, -.5, o)), wide=1.5 - .4 * r_, brow=lerp(1.4, .3, r_), tilt=.04 * math.sin(22 * t) * (u < .56), nod=.10, arms=(1.9, lerp(1.9, 2.6, o)), blink=lt - 2.6)
        dolly(u, (.65, .05, 1.65), (-.35, -.15, 1.55), (.20, 4.8, 1.12), (.38, 4.8, 1.14), 27, (.05, -.05))
        return {}
    return anim


def s_rings(S, T):
    """The jeweller of the crows: a queue; each lays a leg on a velvet cushion, gets a tomato ring, admires it like a bride, hops to the window sill, off she goes; the seventh wants a second one; Ziad opens the window wide."""
    P.air("room49", 1.05)
    y = 5.8
    wl = K.pbr("n_wl1", (.10, .13, .075), .85, bump=.3, bscale=6)
    hb(wl, None, (-3.35, y, 2.), (3.2, .08, 2.6), bevel=0)
    hb(wl, None, (4.7, y, 2.), (2.35, .08, 2.6), bevel=0)
    hb(wl, None, (1.1, y, .45), (1.3, .08, .62), bevel=0)
    hb(wl, None, (1.1, y, 3.75), (1.3, .08, .95), bevel=0)
    hb(IVOR(), None, (1.1, y - .12, 1.09), (1.35, .18, .05), bevel=.01)
    hb(O.WOOD(0), None, (0, 2.9, -.06), (9, 3.0, .05), bevel=0)
    hb(glow("n_sky", (1, .72, .32), .9), None, (0, 17, 3), (14, .05, 6), bevel=0)
    tree((2.4, 10, -.5), 1.4, 51, 1.1)
    WI = [K.empty("win", (1.1 + q * 1.15, y - .12, 1.98)) for q in (-1, 1)]
    for q, w_ in zip((-1, 1), WI):
        for a_, b_ in (((0, 0, .84), (.575, .03, .035)), ((0, 0, -.84), (.575, .03, .035)), ((.54, 0, 0), (.035, .03, .84)), ((-.54, 0, 0), (.035, .03, .84)), ((0, 0, 0), (.54, .02, .02))):
            hb(IVOR(), w_, (-q * .575 + a_[0], a_[1], a_[2]), b_, bevel=.008)
    hb(O.WOOD(1), None, (-.40, 4.4, .80), (1.45, .42, .035), bevel=.015)
    for x in (-1.7, .9):
        hb(O.WOOD(0), None, (x, 4.4, .40), (.05, .36, .40), bevel=.01)
    hb(MUST(), None, (-.10, 4.25, .87), (.16, .14, .05), bevel=.04)
    V.lathe("bwl", [(0, 0), (.13, 0), (.18, .10), (.165, .10), (.12, .02), (0, .02)], PETR(), None, n=40).location = (.55, 4.35, .835)
    for i in range(9):
        ring(S0.TOM(), None, (.55 + .08 * math.cos(2.4 * i), 4.35 + .08 * math.sin(2.4 * i), .91 + .006 * i), .030, .011, (.4 * (i % 3), .3, 0))
    F_ = [Crow(i, True, (None, None, "bow", None, "specs", None, "tie")[i]) for i in range(7)]
    f, m = masked("curator", "cave", (-.95, 5.05, .0), .3, 1.05)
    z = ziad((2.55, 4.6, 0))
    K.light("AREA", (1.2, 6.6, 2.6), 170, (1, .76, .40), 2.0, tgt=(-.2, 4.0, .8))
    keylight(1.0, (0, 2.8, 1.4))
    assert m

    def anim(t, lt, u):
        op = ease(seg(u, .06, .18))
        for q, w_ in zip((-1, 1), WI):
            w_.rotation_euler = (0, 0, -q * 1.9 * op)
        g = 7.4 * u - .4
        for i, c in enumerate(F_):
            e = g - i
            if e < 0:                                                        # the queue
                c.put(t, (-.62 - .40 * min(4.2, -e) + .3, 4.42, .835), .95, .85, (.3, .1), .6, 0, .4 * (e > -.3), 0, 0, 0, 1.0)
            elif e < .55:
                c.put(t, (-.10, 4.36, .87), .35, .95, (.0, -.7), .9, .5 * (e > .35), 0, .35, .12 * math.sin(4 * t), 0, 1.2)
            elif e < 1.0:
                k = ease((e - .55) / .45)
                c.put(t, (lerp(-.10, 1.0, k), lerp(4.36, 5.62, k), lerp(.87, 1.14, k) + .35 * math.sin(PI * k)), lerp(.6, 2.6, k), .95, (0, 0), .8, 0, 0, 0, 0, 0, 1., math.sin(PI * k))
            else:
                k = min(1, (e - 1.0) / 1.2)
                c.put(t, (1.0 + 1.9 * k, 5.62 + 6 * k, 1.14 + 2.2 * k ** .7), 2.6, .95, (0, 0), .6, .6 * abs(math.sin(8 * t)), 0, 0, 0, 0, 1., min(1, 8 * k))
        w = .5 + .5 * math.sin(2 * PI * g)
        f.pose(t, (.5, -.6), 1.1, .4, .05 * math.sin(3 * t), .16, blink=lt - 9, a=(lerp(.45, .85, w), -.45, .98), b=(.30, -.42, .98))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.28, -.60, seg(u, .02, .10)), lerp(-.24, -.18, op), lerp(1.0, 1.40, seg(u, .02, .10)) + .05 * math.sin(4 * t), -.2, .5), 1, yaw=-.65, brows=.9, blink=lt - 2.2)
        dolly(u, (-.45, .15, 1.75), (.55, .35, 1.55), (.20, 4.8, 1.20), (.62, 5.0, 1.32), 25, (-.05, .05))
        return {}
    return anim


def s_happy(S, T):
    """Burghi closes the book of the story: THE END in gold stars, a paper sun set, two crows with veils of leaves on a swing, violins; he wipes a tear, bows; behind the paper sky a real, strict eye opens in a hole."""
    P.air("room49", .9)
    hb(O.WOOD(1), None, (0, 4.4, .16), (2.6, 1.0, .16), bevel=.03)
    for q in (-1, 1):
        for i in range(6):
            cyl(S0.TOM(), None, (q * (1.75 + .22 * i), 3.95 + .08 * (i % 2), 1.9), .14, 3.6)
    for i in range(13):
        ball(S0.TOM(), None, (-2.7 + .45 * i, 3.85, 3.35), (.27, .12, .30))
    hb(K.pbr("n_psk", (.86, .55, .19), .9, bump=.2, emit=(1, .56, .18), es=.18), None, (0, 6.0, 1.9), (3.2, .04, 1.8), bevel=0)
    SU = cyl(K.pbr("n_psu", (.80, .25, .070), .8, emit=(1, .32, .08), es=.3), None, (-.55, 5.9, 1.5), .55, .03, (PI / 2, 0, 0))
    for j in range(3):
        n = 40
        x = np.linspace(-2.6, 2.6, n)
        h = .75 - .14 * j + .20 * np.sin(1.4 * x + 2.1 * j) + .07 * np.sin(4 * x + j)
        yy = 5.75 - .2 * j
        K.mesh("phl", np.concatenate([np.stack([x, 0 * x + yy, h], -1), np.stack([x, 0 * x + yy, 0 * x + .2], -1)]), OK.grid(n, 2), (OLIV(), COPP(1), COPP(0))[j], None).modifiers.new("s", "SOLIDIFY").thickness = .02
    SW = K.empty("swg", (.75, 4.75, 3.5))
    for q in (-1, 1):
        K.tube("swg", [(q * .50, 0, 0), (q * .50, 0, -1.95)], .012, LEATHER(), SW)
    hb(O.WOOD(1), SW, (0, 0, -1.97), (.58, .11, .02), bevel=.01)
    A_, B_ = Crow(0, True, "bow"), Crow(1, True, "tie")
    ST = [ball(glow("n_gst", (1, .76, .30), 1.6), None, (-1.45 + .24 * i, 4.6, 3.0 - .35 * math.sin(PI * i / 12)), .035) for i in range(13)]
    HO = cyl(INK(), None, (1.75, 5.94, 2.45), .001, .02, (PI / 2, 0, 0))
    EY = Eyes(None, (0, 0, -9), 1.5, brow=FEAT(0))
    b = fug()
    TE = ball(K.pbr("n_oil", (.10, .06, .025), .1, coat=1.), None, (0, 0, -9), .03)
    spot(None, (-.65, 4.05, .335), .62)
    keylight(.95, (0, 2.8, 1.5))
    assert ST

    def anim(t, lt, u):
        SU.location.z = lerp(1.75, 1.10, u)
        a = .32 * math.sin(2.1 * t)
        SW.rotation_euler = (0, a, 0)
        for q, c in ((-1, A_), (1, B_)):
            p = Vector((.75, 4.75, 3.5)) + Vector((q * .24 * math.cos(a) - 1.95 * math.sin(a), 0, -1.95 * math.cos(a) - q * .24 * math.sin(a)))
            c.put(t, p, 0, .85, (-q * .6, .1), 1., .4 * abs(math.sin(5 * t + q)), 0, 0, -q * .22, -q * .5, .5)
            c.E.rotation_euler = (0, a, 0)
        bw = math.sin(PI * seg(u, .55, .72))
        wp = seg(u, .22, .30) * (1 - seg(u, .46, .52))
        bu(T, t, lt, b, -.65, 4.05, .15, z=.32, look=(.4, .3), wide=.9, brow=1.2, tilt=.12 * math.sin(2 * t), nod=.45 * bw, arms=(1.6 + .4 * bw, lerp(1.7, 2.75, wp) + .3 * bw), blink=lt - 1.4)
        e = seg(u, .12, .30)
        TE.location = (-.53, 3.72, 1.42 - .40 * e) if 0 < e < 1 else (0, 0, -9)
        o = ease(seg(u, .72, .80))
        HO.scale = (520 * o + .001, 380 * o + .001, 1)
        EY.E.location = (1.75, 5.92, 2.45) if o > .5 else (0, 0, -9)
        EY.E.scale = (1.5 * o + .001,) * 3
        EY.put((-.9, -.5), .8, blink=lt - 9, brow=-1.)
        dolly(u, (.45, -.55, 1.55), (-.25, -.05, 1.75), (.10, 4.6, 1.45), (.25, 4.6, 1.60), lerp(22, 24, u), (.04, -.04))
        return {}
    return anim


def s_walk(S, T):
    """The avenue in the morning light: the cave man strolls, hands behind his back, whistling, in quite another coat; on every bough a round back; when he has passed, each head turns after him; the leaves stop falling."""
    P.air("park49", 1.05)
    ground((.20, .18, .060), (.25, .155, .050), amp=.04, seed=15)
    hb(K.pbr("n_pth", (.42, .31, .16), .95, bump=.8, bscale=12), None, (0, 8, .0), (.95, 7.5, .012), bevel=0)
    litter(110, 16)
    PL = []
    for j in range(4):
        for q in (-1, 1):
            _, Q = tree((q * 2.35, 5.0 + 2.5 * j, 0), 1.35, 61 + 2 * j + (q > 0), .95, j)
            PL += [p for p in Q[:4] if (p[0] - q * 2.35) * q < 0][:2]
    F_ = Flock(len(PL), 0, (None, None, "specs", None, None, "tie"))
    f, m = masked("officer", "cave", (0, 0, 0), 0, 1.1)
    for o in list(f.H.children):
        if o.name.startswith("cph"):
            o.location.z = -90
    LV = Leaves(34, 18)
    z = ziad((-1.25, 3.55, 0))
    keylight(1.0, (0, 2.8, 1.3))
    assert m

    def anim(t, lt, u):
        LV.put(t if u < .72 else t, 1. if u < .72 else .0)
        y = lerp(10.5, 4.6, u)
        w = math.sin(7 * t)
        f.R.location = (.35 + .05 * w, y, .03 * abs(w))
        f.R.rotation_euler = (0, .04 * w, 0)
        f.pose(t, (.5 * math.sin(2 * t), 0), 1., .6, .08 * w, -.05, blink=lt - 9, a=(.36, .22, .55 + .03 * w), b=(-.36, .22, .55 - .03 * w))
        for i, (c, p) in enumerate(zip(F_.C, PL)):
            k = ease(seg(p[1] - y, -1.2, .4))
            r_ = PI * .5 * (1 if p[0] < 0 else -1)
            yw, lk = aim(p, r_ * (1 - .6 * k), (.35, y, 1.2))
            c.put(t, p, r_ * (1 - .6 * k), 1.05, (lk[0] * k, lk[1] * k), lerp(.3, -1., k), 0, 0, .18 * k, 0, yw * k, .7 + .2 * k)
        zi(T, t, z, (.42, -.14, 1.22 + .03 * math.sin(4 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55 + .2 * u, pitch=-.02, brows=.6 + .5 * seg(u, .7, .8), blink=lt - 2.4)
        dolly(ease(u), (-.35, .15, 1.45), (.45, -.45, 1.75), (.10, 6, 1.35), (.05, 5, 1.45), lerp(24, 22, u), (-.03, .04))
        return {}
    return anim


def s_popcorn(S, T):
    """Burghi in a cinema seat, a bucket of roasted chestnuts on his knee, leaning further and further forward; round him in all the seats crows with paper cups; he asks his neighbour: what happens now?; the neighbour looks at him very slowly."""
    P.air("dusk49", .7)
    hb(K.pbr("n_wl2", (.20, .12, .050), .85, bump=.3, bscale=6), None, (0, 9.6, 2.4), (8, .08, 3.0), bevel=0)
    for j in range(3):
        for i in range(8):
            x, y, h = -3.5 + 1.0 * i + .5 * (j % 2), 4.4 + 1.35 * j, .30 * j
            hb(S0.TOM(), None, (x, y + .22, h + .72), (.40, .09, .44), (-.12, 0, 0), bevel=.08)
            hb(S0.TOM(), None, (x, y - .05, h + .36), (.38, .30, .09), bevel=.07)
            for q in (-1, 1):
                hb(O.WOOD(0), None, (x + q * .45, y, h + .48), (.04, .28, .04), bevel=.02)
        hb(O.WOOD(0), None, (0, 4.4 + 1.35 * j, .30 * j - .10), (6, .68, .12), bevel=0)
    PL = [(-.5, 4.30, .45), (-1.5, 4.30, .45), (1.5, 4.30, .45), (0, 5.65, .75), (-1, 5.65, .75), (1, 5.65, .75), (2, 5.65, .75), (-2, 5.65, .75), (-.5, 7.0, 1.05), (.5, 7.0, 1.05), (1.5, 7.0, 1.05), (-1.5, 7.0, 1.05)]
    F_ = Flock(12, 0, ("specs", None, "bow", None, "tie", None, "cap"))
    CP = []
    for i in range(4):
        E = K.empty("cup", (0, 0, 0))
        V.lathe("cup", [(0, 0), (.055, 0), (.075, .17), (0, .17)], (IVOR(), MUST())[i % 2], E, n=30)
        cyl(S0.TOM(), E, (.02, 0, .22), .007, .16, (.2, .15, 0))
        CP.append(E)
    b = fug()
    BK = K.empty("pop", (0, 0, 0))
    V.lathe("pop", [(0, 0), (.13, 0), (.18, .26), (0, .24)], IVOR(), BK, n=40)
    for i in range(6):
        hb(S0.TOM(), BK, (.155 * math.cos(-PI * (i + .5) / 6), .155 * math.sin(-PI * (i + .5) / 6), .13), (.016, .010, .12), (0, 0, 0), bevel=0)
    for i in range(16):
        ball(SHELL(), BK, (.12 * math.cos(2.4 * i) * (i / 16) ** .5, .12 * math.sin(2.4 * i) * (i / 16) ** .5, .26 + .03 * (i % 3)), .042)
    li = K.light("AREA", (0, 1.2, 2.2), 60, (1, .80, .48), 2.4, tgt=(0, 5, .9))
    keylight(.7, (0, 2.8, 1.4))

    def anim(t, lt, u):
        li.data.energy = 60 + 26 * math.sin(9 * t) * math.sin(3.7 * t)
        fw = ease(seg(u, .0, .5))
        ask = ease(seg(u, .55, .66))
        for i, (c, p) in enumerate(zip(F_.C, PL)):
            nb = ease(seg(u, .72, .92)) if i == 0 else 0
            c.put(t, p, 0, .95, (.5 * nb, .1), lerp(.0, -1., nb), 0, 0, 0, 0, 1.15 * nb, .8)
        for i, E in enumerate(CP):
            p = PL[(0, 1, 2, 3)[i]]
            E.location = (p[0] + .16, p[1] - .24, p[2] + .02)
        bu(T, t, lt, b, .5, 4.35 - .10 * fw, .45 * ask, z=.10, look=(lerp(0, -.7, ask), .1), wide=lerp(1.0, 1.6, fw), brow=.9, tilt=-.10 * ask, nod=.10 * fw, arms=(1.5, 1.5 + .7 * max(0, math.sin(6 * t)) * (u < .5)), blink=lt - 1.3)
        BK.location = (.52, 3.82 - .10 * fw, .70)
        dolly(u, (.55, .35, 1.35), (-.25, .25, 1.55), (.12, 4.6, 1.02), (.02, 4.6, 1.08), lerp(24, 28, u), (.04, -.04))
        return {}
    return anim


def s_scream(S, T):
    """From every tree at once: a storm of crows round the cave man, wings, open beaks, whirling leaves; he runs in a circle, loses a shoe; above, more and more; Ziad holds on to a tree that bends."""
    P.air("gold49", 1.0)
    ground((.20, .18, .060), (.25, .155, .050), amp=.05, seed=17)
    litter(90, 20)
    for i in range(5):
        tree((-5.4 + 2.7 * i, 9.0 + 1.0 * (i % 2), 0), 1.6, 71 + i, 1.1, i)
    F_ = Flock(17, 7)
    f, m = masked("curator", "cave", (0, 0, 0), 0, 1.15)
    z = ziad((-1.95, 4.4, 0))
    cyl(BARK(), None, (-1.62, 4.35, 1.4), .11, 3.4)
    LV = [(ball(COPP(i), None, (0, 0, -9), (.060, .040, .006)), i) for i in range(60)]
    SH = K.empty("sho", (0, 0, 0))
    ball(LEATHER(), SH, (0, -.04, .03), (.055, .11, .045))
    keylight(1.0, (0, 2.8, 1.4))
    assert m

    def anim(t, lt, u):
        st = ease(seg(u, .04, .30))
        g = 1.9 * t
        fx, fy = .75 + .45 * math.cos(g), 5.0 + .35 * math.sin(g)
        w = math.sin(16 * t)
        f.R.location = (fx, fy, .07 * abs(w))
        f.R.rotation_euler = (.12, .10 * w, g + PI / 2 - PI / 2 + PI)
        f.pose(t, (0, .5), 1.4, 1.2, .16 * w, -.12, blink=lt - 9, a=hnd(1, 2.7 + .3 * w), b=hnd(-1, 2.7 - .3 * w))
        for i, c in enumerate(F_.C):
            a = 2.4 * i + (1.3 + .25 * (i % 3)) * t
            R_ = lerp(4.6, .85 + .55 * ((i * 7) % 5) / 4, st)
            zc = lerp(3.2, 1.0 + 1.75 * ((i * 5) % 7) / 6, st) + .15 * math.sin(3 * t + i)
            c.put(t, (.75 + R_ * math.cos(a), 5.0 + .8 * R_ * math.sin(a), zc), a + PI + .9, .95, (.2, -.2), -1., abs(math.sin(9 * t + 1.3 * i)), 0, -.1, 0, 0, 1.0, 1.)
        for o, i in LV:
            a = 2.4 * i + 2.2 * t
            R_ = .6 + 2.2 * ((i * 13) % 10) / 10
            h = (i / 60 + .25 * t) % 1
            o.location = (.75 + R_ * math.cos(a), 5.0 + R_ * math.sin(a), 3.6 * h)
            o.rotation_euler = (5 * t + i, 3 * t, i)
        e = min(1, (u - .30) / .22)
        SH.location, SH.rotation_euler = ((lerp(fx, -.6, e) if e < 1 else -.6, lerp(5, 3.7, max(0, e)), .02 + 1.3 * math.sin(PI * e)) if e > 0 else (0, 0, -9)), (6 * max(0, e), 0, .6)
        zi(T, t, z, (.36, -.14, 1.22, .1, .1), (.20, -.24, 1.42, -.1, .1), 1, yaw=.9, pitch=-.10, lean=.05 * math.sin(4 * t), brows=1.2, blink=lt - 1.6)
        dolly(ease(u), (.25, .15, 1.25), (-.35, -1.25, 2.05), (.15, 5, 1.35), (.0, 5.2, 1.60), lerp(24, 21, u), (.06, -.07))
        return {}
    return anim
