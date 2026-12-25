"""FILM 50, scene 1: we shall hit the island!

Lines: 0 B stop the ship! we shall hit my island! | 1 Z we are in the middle of the sea, I see nothing! | 2 B it is before us! 25 km long! | 3 Z I see water... and waves... and a fish that yawns! | 4 B but I bought it yesterday! this is the deed! | 5 Z who sold you this island? | 6 B a very kind man... he was running! | 7 Z we are now exactly above its middle! | 8 B if we are above it... why is my wheel wet?!"""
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
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, ziad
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
SOURCES = [(2, 2, "phys.org")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_prow)), dict(t0=w(1) - .3, f=live(s_empty)), dict(t0=w(2) - .3, f=live(s_dots)), dict(t0=w(3) - .3, f=live(s_yawn)),
            dict(t0=w(4) - .3, f=live(s_deed)), dict(t0=w(5) - .3, f=live(s_who)), dict(t0=w(6) - .3, f=live(s_runner)), dict(t0=w(7) - .3, f=live(s_above)),
            dict(t0=w(8) - .3, f=live(s_wheel))]


def boat50(name=True):
    """Ziad's boat: a rowing boat with a short mast and a mustard flag."""
    B_ = Y0.Boat(False, False)
    ring(S0.TOM(), B_.E, (.25, -.62, .30), .16, .045, (PI / 2, 0, 0))
    return B_


def s_prow(S, T):
    """The bow comes at us through green waves; Burghi stands on it like a figurehead, straw hat, folding chair on his back, arms wide; a brass bell swings; spray; Ziad behind him pulls at the oars backwards."""
    P.air("sea50", 1.15)
    Se = Sea(1.5, (.6, 18))
    B_ = boat50()
    z = ziad((0, 0, 0))
    b = owner()
    CH = Chair()
    BL = K.empty("bel", (0, 0, 0))
    V.lathe("bel", [(0, .16), (.05, .15), (.075, .05), (.125, -.02), (.125, -.04), (.06, .0), (0, .01)], BRAS(), BL, n=40)
    ball(INK(), BL, (0, 0, -.05), .026)
    SP_ = [(ball(IVOR(), None, (0, 0, -9), .02), random.Random(i).random(), i) for i in range(46)]
    SK = mapsky(23., 4)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t * 1.6)
        y = lerp(9.6, 5.7, ease(seg(u, 0, .62)))
        h, a, c = swell(Se, 1.6 * t, 0, y, .8)
        br = math.sin(PI * seg(u, .55, .80))
        B_.put(t, (.05, y, h + .02), -PI / 2 + .12 * math.sin(1.1 * t), 1, 0, .05)
        B_.E.rotation_euler[0] += c
        B_.E.rotation_euler[1] += .14 * br
        bu(T, t, lt, b, .05 + .03 * math.sin(3 * t), y - .92, .05 * math.sin(2 * t), z=h + .30 + .10 * br, look=(0, .3 - .6 * (u > .5)), wide=1.35, brow=1.2, tilt=.10 * math.sin(3.2 * t) - .1 * br, nod=.2 * br, arms=(lerp(1.7, 2.8, seg(u, .3, .4)) + .15 * math.sin(9 * t), lerp(1.9, 2.7, seg(u, .3, .4)) + .15 * math.sin(9 * t + 1)), blink=lt - 1.7)
        CH.put((.05, y - .66, h + .92 + .10 * br), PI / 2, .95, .80, (0, -PI / 2 + .1))
        z.location = (.05, y + .55, h + .12)
        zi(T, t, z, (.42, -.40 + .14 * math.sin(4 * t), 1.05, .2, .2), (-.42, -.40 + .14 * math.sin(4 * t), 1.05, -.2, .2), 1, yaw=.12 * math.sin(2 * t), pitch=-.05, lean=-.12 - .1 * br, brows=.8, blink=lt - 1.1)
        BL.location = (-.62, y - .55, h + .95)
        BL.rotation_euler = (0, .8 * math.sin(9 * t), 0)
        for o, p, i in SP_:
            e = (1.1 * t + p) % 1
            q = 1 if i % 2 else -1
            o.location = (q * (.30 + 1.3 * e * (.5 + p)), y - 1.2 - .3 * p, h + .1 + (1.1 + p) * e - 2.1 * e * e)
            o.scale = ((.014 + .022 * p) * (1 - .5 * e),) * 3
        dolly(ease(seg(u, 0, .8)), (-1.0, -.1, .55), (.55, .55, .85), (0, 6.2, 1.0), (.05, 5.4, 1.12), lerp(27, 32, u), (.06, -.05))
        return {}
    return anim


def s_empty(S, T):
    """Ziad with a brass spy glass turns all the way round: nothing but sea; at the far end of the glass Burghi's eye."""
    P.air("sea50", 1.15)
    Se = Sea(1.1, (1.6, 24), (-14, 14))
    B_ = boat50()
    z = ziad((0, 0, 0))
    b = owner()
    TL = K.empty("tel", (0, 0, 0))
    for i, (r_, l_, x) in enumerate(((.040, .16, 0), (.052, .16, .15), (.066, .18, .31))):
        cyl((BRAS(), LEATHER(), BRAS())[i], TL, (x, 0, 0), r_, l_, (0, PI / 2, 0))
    ring(BRAS(), TL, (.40, 0, 0), .066, .012, (0, PI / 2, 0))
    CH = Chair()
    SK = mapsky(23., 9)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        h, a, c = swell(Se, t, 0, 5.4, .5)
        B_.put(t, (.1, 5.4, h + .02), .14, 1, 0, .05)
        z.location = (-.62, 5.25, h + .13)
        dn = ease(seg(u, .52, .66))
        yw = lerp(-.55, .72, ease(seg(u, .04, .50)))
        zi(T, t, z, (.44, -.34, lerp(1.50, 1.12, dn), .1, .2), (-.10, -.36, lerp(1.50, 1.16, dn), .1, .2), 1, yaw=yw * (1 - dn) + .55 * dn, pitch=.02, lean=.05 * (1 - dn), brows=.4 + .8 * dn, blink=lt - 2.6)
        TL.location = (-.62 + lerp(.12 * math.sin(yw) + .02, .34, dn), 4.84, h + lerp(1.66, 1.30, dn))
        TL.rotation_euler = (0, lerp(0, .5, dn), -PI / 2 + yw * (1 - dn) + 1.2 * dn)
        bu(T, t, lt, b, .92, 5.2, -.35 + .2 * math.sin(1.3 * t), z=h + .14 + .07 * abs(math.sin(5 * t)), look=(-.3 + .8 * math.sin(2.1 * t), .1), wide=1.3, brow=1.1, tilt=.07 * math.sin(3 * t), arms=(1.9 + .3 * math.sin(6 * t), 1.0), blink=lt - 1.3)
        CH.put((1.05, 5.55, h + .72), PI / 2, .9, .85, (0, -PI / 2 + .15))
        dolly(u, (1.4, .6, 1.0), (-1.0, .35, 1.45), (.1, 5.6, 1.12), (.15, 5.6, 1.10), lerp(22, 25, u), (-.05, .05))
        return {}
    return anim


def s_dots(S, T):
    """What Burghi sees: along the water a tomato dashed line draws the coast of a gigantic island, then paper palms, a hotel and a sign pop up out of the waves: as see-through as a wish; two brass arrows measure it."""
    P.air("eve50", 1.25)
    Se = Sea(.7, (1.5, 22), (-14, 14))
    b = owner()
    B_ = boat50()
    a, r = M0.coast(0, 90)
    DS = [(hb(glow("a_dsh", (1, .20, .05), 1.2), None, (0, 0, -9), (.13, .035, .02), (0, 0, 0), bevel=.01), 4.4 * r[i] / .46 * math.cos(a[i]) + .5, 9.8 + 2.1 * r[i] / .46 * math.sin(a[i]), i / 90) for i in range(0, 90, 1)]
    I_ = isle(None, (.7, 9.8, 0), 2.6, 3, True, True)
    AR = K.empty("arw", (0, 0, 0))
    cyl(BRAS(), AR, (0, 0, 0), .03, 7.6, (0, PI / 2, 0))
    for q in (-1, 1):
        K.prim("cone", "arc", BRAS(), AR, loc=(q * 3.9, 0, 0), rot=(0, q * PI / 2, 0), radius1=.13, radius2=.005, depth=.32, vertices=30)
        hb(BRAS(), AR, (q * 4.1, 0, 0), (.02, .03, .22), bevel=.005)
    SK = mapsky(24., 6, warm=True)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        for i, (o, x, y, p) in enumerate(DS):
            on = seg(u, .02 + .40 * p, .05 + .40 * p)
            q = DS[(i + 1) % 90]
            o.location = (x, y, float(Se.h(x, y, t)) + .05 if on else -9)
            o.rotation_euler = (0, 0, math.atan2(q[2] - y, q[1] - x))
            o.scale = (.075, .035, .02)
        g = O.pop(seg(u, .34, .58)) if hasattr(O, "pop") else ease(seg(u, .34, .58))
        I_.scale = (2.6 * max(.001, g),) * 3
        I_.location.z = -.05 + .05 * math.sin(1.5 * t)
        m = ease(seg(u, .60, .76))
        AR.location, AR.scale = (.5, 7.2, .62), (max(.001, m), 1, 1)
        h, _, _ = swell(Se, t, -.9, 4.5, .5)
        B_.put(t, (-1.3, 4.7, h + .02), .25, 1, 0, .05)
        bu(T, t, lt, b, -1.05, 4.45, -PI * .80 + .1 * math.sin(2 * t), z=h + .15 + .10 * abs(math.sin(6 * t)), look=(0, .4), wide=1.2, brow=1., tilt=.1 * math.sin(3 * t), arms=(lerp(1.2, 2.6, seg(u, .1, .3)), 2.4 + .2 * math.sin(7 * t)), blink=lt - 1.6)
        dolly(u, (-.9, .1, 1.35), (.55, -.35, 2.15), (.1, 8.0, 1.0), (.35, 8.6, .95), lerp(24, 21, u), (.04, -.03))
        return {}
    return anim


def s_yawn(S, T):
    """Half above, half below the water: over it the boat with the two; under it a round tomato fish with a tiny pillow opens its mouth wider and wider, a string of bubbles rises and pops against the keel."""
    P.air("deep50", 1.3)
    Se = Sea(.55, (3.2, 14), (-9, 9), (90, 40))
    hb(glow("a_sky", (.80, .74, .44), .75), None, (0, 15, 6.4), (16, .1, 5.0), bevel=0)
    B_ = boat50()
    z = ziad((0, 0, 0))
    b = owner()
    F_ = Y0.Fish(None, None, False)
    PL = ball(IVOR(), None, (0, 0, 0), (.30, .16, .10))
    BB = [(ball(K.pbr("a_bub", (.62, .80, .62), .08, coat=1., alpha=.35), None, (0, 0, -9), .03), i / 14, random.Random(i).random()) for i in range(14)]
    SM = [(Y0.Fish(K.pbr("a_f%d" % (i % 2), ((.60, .38, .07), (.16, .26, .10))[i % 2], .5), IVOR(), False), i) for i in range(5)]
    WD = []
    for i in range(12):
        r = random.Random(i + 60)
        WD.append((K.tube("wed", [(0, 0, k * .2) for k in range(9)], .045, OLIV(), None, [1, 1, 1, .9, .8, .7, .5, .3, .1]), r.uniform(-4.6, 4.6), r.uniform(6.4, 8.4), r.uniform(.6, 1.2)))
    keylight(1.1, (0, 2.6, .8))

    def anim(t, lt, u):
        Se.put(t)
        Se.o.location = (0, 0, 1.55)
        h = 1.55 + float(Se.h(0, 5.4, t))
        B_.put(t, (.2, 5.4, h + .04), .05, 1, 0, .05)
        z.location = (-.35, 5.4, h + .14)
        zi(T, t, z, (.40, -.36, 1.15 + .05 * math.sin(3 * t), .1, .2), (-.46, -.38, 1.42, -.1, .3), 1, yaw=.25, pitch=.16, lean=.06, brows=.9, blink=lt - 1.5)
        bu(T, t, lt, b, .95, 5.3, -.3, z=h + .14, look=(-.2, -.7), wide=1.25, brow=.9, tilt=-.10, arms=(1.2, 1.5), blink=lt - 2.2)
        j = ease(seg(u, .46, .66)) - ease(seg(u, .82, .95))
        F_.put(t, (.35 + .05 * math.sin(t), 4.3, .44 + .05 * math.sin(1.6 * t)), (0, .10 * j, .62), 1.35 + .22 * j, j, (0, .5 - j))
        PL.location = (.62, 4.38, .10 + .05 * math.sin(1.6 * t))
        for o, p, q in BB:
            e = (.55 * t + p) % 1
            o.location = (-.22 + .16 * math.sin(6 * e + 5 * q), 4.0, .52 + 1.0 * e) if j > .1 else (0, 0, -9)
            o.scale = (.018 + .035 * q * (1 - .3 * e),) * 3
        for f, i in SM:
            f.put(t + i, (((-3.2 + 1.6 * i + .5 * t) % 9) - 4.5, 6.2 + .3 * (i % 3), .2 + .22 * (i % 4)), (0, 0, PI), .32, .2, (0, 0))
        for o, x, y, s in WD:
            A.pts(o, [(x + .10 * k / 8 * math.sin(1.4 * t + x + .5 * k), y, -.5 + s * .2 * k) for k in range(9)])
        dolly(u, (-.7, -.5, 1.95), (.35, -.1, 1.35), (.2, 5.4, 1.62), (.25, 5.0, 1.42), lerp(22, 23, u), (.03, -.04))
        return {}
    return anim


def s_deed(S, T):
    """The deed as large as a sail: seal, drawn island, lines that get smaller and smaller towards the end; Burghi holds it up from behind and looks round its edge; a gull reads it too."""
    P.air("map50", 1.15)
    Se = Sea(1., (2, 18))
    SK = mapsky(23., 6)
    B_ = boat50()
    D = deed(None, (0, 0, 0), 2.3)
    for i in range(9):
        hb(INK(), D, (.0, -.007, -.255 - .008 * i), (.08 - .006 * i, .001, .0016), bevel=0)
    b = owner()
    G_ = K.empty("gul", (0, 0, 0))
    ball(IVOR(), G_, (0, 0, 0), (.10, .16, .09))
    gh = K.empty("gul", (0, -.13, .11), G_)
    ball(IVOR(), gh, (0, 0, 0), .070)
    K.prim("cone", "glb", MUST(), gh, loc=(0, -.10, -.01), rot=(PI / 2, 0, 0), radius1=.024, radius2=.004, depth=.09, vertices=20)
    for q in (-1, 1):
        ball(INK(), gh, (q * .036, -.050, .022), .013)
        ball(K.pbr("a_gwg", (.42, .38, .27), .8), G_, (q * .085, .04, .02), (.03, .15, .06))
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        h = float(Se.h(0, 5.6, t))
        B_.put(t, (.2, 5.8, h + .02), .05, 1, 0, .05)
        up = ease(seg(u, .02, .22))
        D.location = (-.10, 4.75, h + lerp(-.6, 1.22, up) + .02 * math.sin(3 * t))
        D.rotation_euler = (.05 * math.sin(2 * t), .05 * math.sin(1.7 * t), .10 * math.sin(1.3 * t))
        pk = ease(seg(u, .30, .42)) - 2 * ease(seg(u, .60, .72)) + 0 * u
        bu(T, t, lt, b, .92 * pk + .02, 5.15, -.25 * pk, z=h + .20, look=(-.3 * pk, .1), wide=1.3, brow=1.1, tilt=.20 * pk, arms=(1.7, 1.7), blink=lt - 1.9)
        G_.location = (.18, 4.78, h + 2.10 - 1.8 * (1 - up))
        gh.rotation_euler = (.5 + .35 * math.sin(4 * t), 0, .5 * math.sin(2 * t))
        dolly(u, (.75, .55, 1.0), (-.45, .85, 1.35), (0, 4.9, 1.25), (0, 4.9, 1.22), lerp(23, 25, u), (-.05, .04))
        return {}
    return anim


def s_who(S, T):
    """Ziad bends down to him with a raised brow, one hand open; Burghi looks away and straightens his bow tie; the chair pops open between them and shuts again."""
    P.air("sea50", 1.15)
    Se = Sea(1., (1.6, 18))
    SK = mapsky(23., 14)
    B_ = boat50()
    z = ziad((0, 0, 0))
    b = owner()
    CH = Chair()
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        h = float(Se.h(0, 5.0, t))
        B_.put(t, (.05, 5.0, h + .02), -.08, 1, 0, .04)
        z.location = (-.66, 4.95, h + .13)
        zi(T, t, z, (.52, -.42, 1.18 + .05 * math.sin(3 * t), .2, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.62, pitch=.24, tilt=.10, lean=.24, brows=1.2, blink=lt - 1.0)
        bu(T, t, lt, b, .78, 4.85, -.10 + .5 * ease(seg(u, .3, .6)), z=h + .14, look=(.8, .5), wide=1.0, brow=.6, tilt=-.08, arms=(1.1, 1.6 + .1 * math.sin(8 * t)), blink=lt - .7)
        CH.put((.12, 5.45, h + .26), .25, .95, 1 - math.sin(PI * seg(u, .42, .80)))
        dolly(u, (-.75, 1.45, 1.55), (.35, 1.75, 1.35), (.0, 4.9, 1.18), (.08, 4.9, 1.10), lerp(27, 30, u), (.04, -.03))
        return {}
    return anim


def s_runner(S, T):
    """The harbour of paper houses at evening: the kind man in a mustard hat runs across it with a suitcase from which palms peep, bills fly behind him; he tips his hat to us while running; Burghi waves after him, happy."""
    P.air("eve50", 1.25)
    ground((.30, .19, .085), (.20, .12, .05), amp=.015, seed=50)
    street(8.6, 9, 5, -5.4, 1.2, 1.1)
    f, c = seller()
    b = owner()
    cyl(BRAS(), None, (-2.4, 6.6, 1.2), .05, 2.4)
    ball(glow("a_lmp", (1, .74, .36), 1.3), None, (-2.4, 6.6, 2.5), .17)
    BI = [(hb((IVOR(), MUST())[i % 2], None, (0, 0, -9), (.10, .004, .06), bevel=.002), random.Random(i).random(), i) for i in range(22)]
    DU = [(ball(K.pbr("a_dst", (.55, .40, .22), .95, alpha=.5), None, (0, 0, -9), .1), i / 12) for i in range(12)]
    SK = mapsky(24., 8, warm=True)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        x = lerp(-3.6, 3.9, u)
        st = 11 * t
        f.R.location = (x, 5.6, .06 * abs(math.sin(st)))
        f.R.rotation_euler = (0, .16, 1.25)
        tp = ease(seg(u, .40, .50)) - ease(seg(u, .66, .76))
        f.pose(t, a=hnd(1, .6 + .2 * math.sin(st), -.30), b=(-.30, lerp(-.1 + .2 * math.sin(st), -.12, tp), lerp(.75, 1.42, tp)))
        f.H.rotation_euler = (0, 0, -1.0 * tp)
        c.location = (x + .32, 5.25, .52 + .07 * math.sin(st))
        c.rotation_euler = (0, .25 * math.sin(st), .2)
        for o, p, i in BI:
            e = (.9 * t + p) % 1
            o.location = (x - .3 - 2.6 * e, 5.6 + .5 * math.sin(6 * p), .75 + .5 * math.sin(3 * e + 6 * p))
            o.rotation_euler = (4 * e + i, 3 * e, 2 * e + i)
        for o, p in DU:
            e = (1.6 * t + p) % 1
            o.location = (x - .1 - .9 * e, 5.6, .06 + .25 * e)
            o.scale = (.05 + .16 * e * (1 - e) * 2,) * 3
        bu(T, t, lt, b, 2.1 - .5 * seg(u, .6, .9), 4.3, .35 + .3 * u, z=.08 * abs(math.sin(5 * t)), look=(lerp(-.8, .7, u), .2), wide=1.1, brow=.9, tilt=.1 * math.sin(3 * t), arms=(1.0, 2.5 + .3 * math.sin(10 * t)), blink=lt - 1.4)
        dolly(u, (-1.1, .1, 1.05), (.75, .15, 1.35), (-.35, 5.6, 1.05), (.65, 5.6, 1.05), lerp(23, 25, u), (-.04, .04))
        return {}
    return anim


def s_above(S, T):
    """From above: the sea is a printed chart; the boat casts its shadow exactly on the drawn island whose ink floats on the water and breaks in the waves; a brass compass rose turns; Ziad points straight down."""
    P.air("map50", 1.15)
    Se = Sea(.55, (-1, 15), (-9, 9), (90, 70), K.pbr("a_wtc", (.045, .20, .165), .35, bump=.4, bscale=9, coat=.3))
    a, r = M0.coast(0, 110)
    LN = [K.tube("lin", [(0, 0, k * .01) for k in range(111)], (.040, .014, .010)[j], (S0.TOM(), IVOR(), IVOR())[j], None) for j in range(3)]
    RO = rose(None, (3.1, 8.4, .30), .95)
    B_ = boat50()
    z = ziad((0, 0, 0))
    b = owner()
    GR_ = [K.tube("grl", [(0, 0, k * .1) for k in range(40)], .010, MUST(), None) for _ in range(5)]
    keylight(1.2, (0, 2.8, 4.))

    def anim(t, lt, u):
        Se.put(t)
        for j, o in enumerate(LN):
            q = 1 + .17 * j
            x, y = q * 6.2 * r * np.cos(a), 5.6 + q * 3.3 * r * np.sin(a) + 0 * a
            p = np.stack([x, y, Se.h(x, y, t) + .03], -1)
            A.pts(o, [tuple(v) for v in p] + [tuple(p[0])])
        for j, o in enumerate(GR_):
            x = np.full(40, -5.6 + 2.8 * j)
            y = np.linspace(.6, 13, 40)
            A.pts(o, [tuple(v) for v in np.stack([x, y, Se.h(x, y, t) + .012], -1)])
        RO.rotation_euler = (0, 0, .5 * math.sin(.9 * t))
        h = float(Se.h(0, 5.6, t))
        B_.put(t, (0, 5.6, h + .02), .35 * u, 1, 0, .05)
        z.location = (-.45, 5.5, h + .13)
        zi(T, t, z, (.34, -.46, .86 + .06 * math.sin(6 * t), .1, .1), (-.44, -.30, 1.25, -.1, .3), 1, yaw=.35, pitch=-.15, lean=.10, brows=.9, blink=lt - 1.2)
        bu(T, t, lt, b, .62, 5.45, -.2, z=h + .14, look=(-.3, .8), wide=1.3, brow=1.1, tilt=.10 * math.sin(3 * t), arms=(1.6, 1.7), blink=lt - 2.)
        dolly(ease(u), (.3, 3.6, 2.6), (-.2, 1.3, 7.2), (0, 5.5, .8), (.2, 5.7, .1), lerp(24, 21, u), (.02, .14))
        return {}
    return anim


def s_wheel(S, T):
    """Close at the water line: Burghi hangs head up on a rope from the oar, his wheel drips into the sea; ripples; he lifts the wheel, looks at it, looks at us; a fish spits a small jet at him."""
    P.air("sea50", 1.15)
    Se = Sea(.65, (1.2, 16))
    SK = mapsky(23., 21)
    B_ = boat50()
    b = owner()
    RP = K.tube("rop", [(0, 0, k * .1) for k in range(10)], .020, LEATHER(), None)
    K.tube('pol', [(-1.75, 5.3, 1.0), (-.6, 5.2, 1.95), (.42, 5.18, 2.62)], .040, O.WOOD(1), None)
    z = ziad((0, 0, 0))
    F_ = Y0.Fish(None, None, False)
    RI = [ring(IVOR(), None, (0, 0, -9), .3, .010) for _ in range(4)]
    DR = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .02), i / 10) for i in range(10)]
    JT = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .02), i / 12) for i in range(12)]
    keylight(1.15, (0, 2.6, 1.2))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        h = float(Se.h(.35, 4.4, t))
        dp = 1 - ease(seg(u, .30, .46))
        sw = .10 * math.sin(2.1 * t)
        zb = h + lerp(.42, -.10, dp)
        B_.put(t, (-2.15, 5.7, h + .02), .2, 1, 0, .05)
        z.location = (-1.45, 5.6, h + .13)
        zi(T, t, z, (.36, -.36, 1.38, .1, .2), (.02, -.34, 1.10, -.1, .3), 1, yaw=.75, pitch=.12, lean=.12, brows=.9, blink=lt - 1.4)
        bu(T, t, lt, b, .35 + sw, 4.4, -.15 + .3 * math.sin(1.1 * t), z=zb, look=(0, lerp(-.95, .1, seg(u, .62, .72))), wide=1.25, brow=lerp(.4, 1.2, seg(u, .6, .7)), tilt=.8 * sw, nod=.22 * (u < .62), arms=(1.5 + .2 * math.sin(5 * t), 1.5 - .2 * math.sin(5 * t)), blink=lt - 2.2)
        A.pts(RP, [(lerp(.35 + sw, .35, k / 9), lerp(4.45, 5.18, k / 9), lerp(zb + 1.22, 2.52, k / 9)) for k in range(10)])
        for i, o in enumerate(RI):
            e = (.7 * t + i / 4) % 1
            o.location = (.35 + sw, 4.4, h + .02)
            o.scale = (.4 + 1.8 * e, .4 + 1.8 * e, 1 - e)
        for o, p in DR:
            e = (1.6 * t + p) % 1
            o.location = (.35 + sw + .18 * math.sin(9 * p), 4.32, zb + .02 - .5 * e * e) if dp < .3 else (0, 0, -9)
            o.scale = (.018, .018, .028)
        fu = ease(seg(u, .70, .78))
        F_.put(t, (1.55, 4.1, h - .45 + .48 * fu), (0, .35, .3), .75, .35 * fu, (0, .4))
        for o, p in JT:
            e = (1.8 * t + p) % 1
            o.location = (lerp(1.26, .66, e), 4.08, h + .12 + 1.0 * e - .55 * e * e) if fu > .8 else (0, 0, -9)
            o.scale = (.022,) * 3
        dolly(u, (-.75, .35, .65), (.55, .75, .80), (.15, 4.9, .95), (.25, 4.6, .78), lerp(22, 25, u), (-.05, .05))
        return {}
    return anim
