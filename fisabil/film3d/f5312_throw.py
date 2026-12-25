"""FILM 53, scene 12: why does he throw his dinner away?

Lines: 0 B so why does he throw away this delicious dinner? | 1 Z when the vulture gets a fright... he throws out all that is in his belly! | 2 B and I, when I get a fright... I throw screws! | 3 Z he gets light... and flees fast! | 4 B like a balloon that throws off its sandbags! | 5 Z and he throws it at his enemy... up to three metres! | 6 B this is the ugliest weapon in the world! | 7 Z and when one throws... his friends do the same! | 8 B rain of meat! we have found the kitchen!"""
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
SOURCES = [(1, 1, "Live Science"), (3, 3, "Live Science"), (5, 5, "Live Science"), (7, 7, "Science Focus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_after)), dict(t0=w(1) - .3, f=live(s_boo)), dict(t0=w(2) - .3, f=live(s_screws)), dict(t0=w(3) - .3, f=live(s_runway)),
            dict(t0=w(4) - .3, f=live(s_sand)), dict(t0=w(5) - .3, f=live(s_target)), dict(t0=w(6) - .3, f=live(s_museum)), dict(t0=w(7) - .3, f=live(s_domino)),
            dict(t0=w(8) - .3, f=live(s_found))]


def s_after(S, T):
    """After the meal: the vulture sits deep in an armchair, the belly round as a drum, eleven empty plates; he picks his beak with a fork; Burghi polishes the belly, looks at himself in it, knocks: boom; a button flies off the bow tie."""
    P.air("kitc53", 1.6)
    room(4, 7.8)
    ac = K.pbr("g_acr", (.36, .13, .040), .8, bump=.5, bscale=16)
    hb(ac, None, (.35, 6.25, .34), (.72, .52, .20), bevel=.12)
    hb(ac, None, (.35, 6.72, 1.02), (.78, .16, .82), (-.10, 0, 0), bevel=.14)
    for q in (-1, 1):
        hb(ac, None, (.35 + q * .80, 6.15, .52), (.16, .55, .34), bevel=.13)
    W_ = Waiter(None, True, False)
    BE = ball(FEA(2), None, (0, 0, 0), (.4, .4, .4))
    FK = fork(None, .55)
    PL = [plate(None, .72) for _ in range(11)]
    for i, o in enumerate(PL):
        o.location = (1.85 + .03 * math.sin(4 * i), 5.35 + .02 * math.cos(3 * i), .02 + .050 * i)
        o.rotation_euler = (.03 * math.sin(i), .03 * math.cos(2 * i), i)
    BO = [steak(1, None, .40) for _ in range(2)]
    for i, o in enumerate(BO):
        o.location, o.rotation_euler = (1.35 + .3 * i, 4.75, .06), (-PI / 2, 0, 2 * i)
    b = burghi()
    CLT = K.mesh("clt", [(-.12, 0, -.10), (.12, 0, -.10), (.12, 0, .10), (-.12, 0, .10)], [(0, 1, 2, 3)], RED(), None, smooth=False)
    CLT.modifiers.new("s", "SOLIDIFY").thickness = .02
    BT = cyl(BRAS(), None, (0, 0, -30), .035, .012, n=30)
    CT = Cat()
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        kn = sum(math.exp(-26 * max(0, u - a)) * (u > a) for a in (.62, .70))
        br = .03 * math.sin(2.2 * t)
        W_.put(t, (.35, 6.18, .38), 0, 1.25, (-.4, -.2), .32 + .7 * (u > .70), lt - 1.8, .1 + .8 * (u > .70), .25 * (u > .78) * abs(math.sin(9 * t)), -.10, -.12, .04 * math.sin(1.4 * t), 0, None, wa=(.10 + .02 * math.sin(7 * t), -.36, .80), wb=(-.46, -.18, .12))
        s = .47 + br + .03 * kn * math.sin(60 * t)
        c = Vector((.35, 5.86, .98))
        BE.location, BE.scale = c, (s, s * .88, s * .98)
        FK.location, FK.rotation_euler = (.40 + .03 * math.sin(7 * t), 5.40, 1.62), (0, -.7, 0)
        a = 5 * t
        rb = u < .56
        p = c + Vector((-.22 + .12 * math.cos(a), -.42, .05 + .12 * math.sin(a))) if rb else c + Vector((-.55, -.50, -.10))
        CLT.location, CLT.rotation_euler = p, (0, .3 * math.sin(a), 0)
        ky = max(0, math.sin(PI * seg(u, .58, .63))) + max(0, math.sin(PI * seg(u, .66, .71)))
        bu(T, t, lt, b, -.82, 5.35, .70, z=.02, look=(.6, .0), wide=1.0 + .5 * (u > .62), brow=.5 + .5 * (u > .62), tilt=.06 * math.sin(a) * rb, nod=.10, arms=(1.8 + .2 * math.sin(a) * rb + .35 * ky, 1.5), blink=lt - 1.4)
        q = seg(u, .74, .98)
        BT.location = Vector((.35, 5.98, 1.62)).lerp(Vector((-.1, 3.6, 1.55)), q) + Vector((0, 0, .5 * math.sin(PI * q))) if q > 0 else (0, 0, -30)
        BT.rotation_euler = (9 * q, 12 * q, 0)
        CT.put(t, (1.35, 5.9, 0), -.35, .95, (-.3, .5), 1.0, lt - 2.6, .4, 0, .5, 0, .2)
        dolly(ease(u), (-.55, .95, 1.55), (.35, 1.15, 1.45), (-.05, 6, 1.12), (.15, 6, 1.15), lerp(23, 25, u), (.04, -.04))
        return {}
    return anim


def _spit(n=26, seed=3, s=(.30, .55)):
    """Pieces that fly out of a beak; put(k 0..1, from, to (Vector), h)."""
    r = random.Random(seed)
    P_ = [(steak((3, 0, 3, 1, 3, 2)[i % 6], None, r.uniform(*s)), r.random() * .6, Vector((r.uniform(-.35, .35), r.uniform(-.25, .25), 0)), r.uniform(.7, 1.3), r.uniform(-3, 3)) for i in range(n)]

    def put(k, a, b, h=.7, floor=.06):
        for o, p, d, v, w in P_:
            q = (k * 1.6 - p) / 1.0
            if q <= 0:
                o.location = (0, 0, -30)
                continue
            f = min(1, q * 1.6)
            c = a.lerp(b + d, f) + Vector((0, 0, h * v * math.sin(PI * f)))
            c.z = max(floor, c.z)
            o.location = c
            o.rotation_euler = (-PI / 2 * f + (1 - f) * w, (1 - f) * 3 * w, w)
    return put


def s_boo(S, T):
    """On the fence the vulture digests and hums; the cat comes along the rail with a blown-up paper bag, sits down behind him, lifts a paw: bang; his eyes jump, all feathers on end; a whole dinner flies out like from a cannon; the cat looks at her paw, content."""
    P.air("noon53", 1.6)
    yard(122, (4.9, 14), -.3, ((-5.6, 13, 1.4, 1),), ())
    fence(-6, 6, 6.1, 11, 1.0)
    W_ = Waiter(None, True, False)
    CT = Cat()
    BG = K.empty("bag", (0, 0, 0))
    V.lathe("bag", [(0, 0), (.14, .02), (.19, .16), (.17, .30), (.06, .38), (.09, .46), (.05, .38), (0, .3)], K.pbr("g_bag", (.50, .34, .15), .95, bump=.8, bscale=12), BG, n=40)
    put = _spit(30, 5)
    ST_ = K.mesh("bng", [((.62 if i % 2 == 0 else .34) * math.sin(2 * PI * i / 22), 0, (.62 if i % 2 == 0 else .34) * math.cos(2 * PI * i / 22)) for i in range(22)], [tuple(range(22))], glow("g_bng", (1, .72, .20), 1.4), None, smooth=False)
    r = random.Random(2)
    FE = [(hb(FEA(1), None, (0, 0, -30), (.016, .003, .065), bevel=0), r.uniform(-1, 1), r.uniform(-.6, .6), r.uniform(0, 6)) for _ in range(16)]
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        bg = .50
        x = u - bg
        k = seg(u, bg, bg + .03)
        jp = math.sin(PI * seg(u, bg, bg + .16))
        W_.put(t, (-.35, 6.1, 1.0 + .5 * jp), -.55, 1.05, (0, 0), .35 if k <= 0 else 1.7 - .8 * seg(u, .75, .9), lt - 1.0 if k <= 0 else 9, .1 if k <= 0 else 1.1, 0 if k <= 0 else 1.0 * (u < .80), .10 * k, 0, -.12 * k, .08 * math.sin(3 * t) * (1 - k), None, wa=(.62, .0, .60 + .06 * math.sin(40 * t)) if 0 < jp else None, wb=(-.62, .0, .60 + .06 * math.sin(40 * t)) if 0 < jp else None, gulp=0)
        m = Vector((-.35, 6.1, 1.0 + .5 * jp)) + 1.05 * (Matrix.Rotation(-.55, 3, "Z") @ Vector((0, -.46, 1.16)))
        put(seg(u, bg + .02, .86), m, Vector((-1.75, 3.9, .04)), .75)
        wk = seg(u, .06, .34)
        cx = lerp(3.0, .55, wk)
        pw = math.sin(PI * seg(u, bg - .10, bg + .02))
        CT.put(t, (cx, 6.1, 1.02 + .03 * abs(math.sin(9 * t)) * (0 < wk < 1)), -.9 if wk < 1 else -.35, 1.0, (-.6, .2) if u < .62 else (-.2, -.4), 1.0, lt - 2.4, .3, -.05, .9 * (u > .72), 0, 0)
        BG.location = Vector((cx - .36, 5.86, 1.22 + .10 * pw)) if k <= 0 else (0, 0, -30)
        BG.rotation_euler, BG.scale = (0, .10 * math.sin(6 * t), 0), (1.15 - .35 * pw, 1.15 - .35 * pw, 1.15)
        ST_.location = (.18, 5.75, 1.42) if 0 < x < .08 else (0, 0, -30)
        ST_.scale = (min(1.4, 22 * max(0, x)) + .01,) * 3
        ST_.rotation_euler = (0, 5 * x, 0)
        for o, a, c, w in FE:
            q = seg(u, bg + .01, .98)
            o.location = (-.35 + 1.2 * a * q ** .5, 6.0 + c * q, 1.75 + .9 * math.sin(PI * min(1, q * 1.1)) - 1.0 * q + .1 * math.sin(6 * t + w)) if q > 0 else (0, 0, -30)
            o.rotation_euler = (2 * math.sin(3 * t + w), 2 * math.cos(2 * t + w), w)
        dolly(ease(u), (.55, .75, 1.55), (-.45, 1.05, 1.25), (.05, 6, 1.50), (-.25, 6, 1.28), lerp(23, 23, u), (-.04, .05))
        return {}
    return anim


def s_screws(S, T):
    """A mouse with a tiny lantern says squeak: Burghi shakes from bottom to top; screws, nuts, springs, a gear and a rubber duck rain out of him; his hat turns; the mouse holds up an umbrella, collects a nut like a loaf and goes home."""
    P.air("kitc53", 1.6)
    room(4, 7.4)
    b = burghi()
    MS = K.empty("mou", (0, 0, 0))
    g = K.pbr("g_mou", (.36, .27, .17), .9, bump=.8, bscale=40)
    ball(g, MS, (0, .02, .10), (.085, .11, .095))
    ball(g, MS, (0, -.075, .185), (.062, .075, .060))
    for q in (-1, 1):
        ball(g, MS, (q * .060, -.040, .250), (.048, .014, .048))
    ball(INK(), MS, (0, -.150, .185), .014)
    me = Eyes(MS, (0, -.120, .215), .30, .034)
    K.tube("mtl", [(0, .12, .06), (.06, .20, .05), (.02, .30, .09)], .012, g, MS, [1, 1, .4])
    UM = K.empty("umb", (.0, -.02, .10), MS)
    n, m = 40, 6
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .23 * v * (1 - .06 * (1 - np.abs(np.cos(4 * a))) * v)
    K.mesh("umb", np.stack([rr * np.cos(a), rr * np.sin(a), .33 - .11 * v ** 2], -1).reshape(-1, 3), OK.grid(n, m), MUST(), UM).modifiers.new("s", "SOLIDIFY").thickness = .006
    cyl(STEEL(), UM, (.0, 0, .16), .006, .34)
    r = random.Random(7)
    IT = []
    for i in range(46):
        e = K.empty("scw", (0, 0, 0))
        m_ = (BRAS(), STEEL(), COPP())[i % 3]
        if i % 4 == 0:
            cyl(m_, e, (0, 0, 0), .050, .035, n=6)
            cyl(INK(), e, (0, 0, .001), .024, .036, n=20)
        elif i % 4 == 3:
            K.tube("spr", [(.035 * math.cos(1.5 * k), .035 * math.sin(1.5 * k), .010 * k - .08) for k in range(17)], .007, m_, e)
        else:
            cyl(m_, e, (0, 0, -.03), .016, .12, n=16)
            cyl(m_, e, (0, 0, .04), .040, .022, n=6)
        IT.append((e, r.uniform(0, 2 * PI), r.uniform(.35, 1.35), r.uniform(.25, .75), r.uniform(.6, 1.9), r.uniform(-4, 4)))
    DK = K.empty("dck", (0, 0, 0))
    ball(MUST(), DK, (0, 0, .07), (.11, .085, .075))
    ball(MUST(), DK, (-.075, 0, .165), .062)
    ball(RED(), DK, (-.140, 0, .155), (.035, .030, .014))
    for q in (-1, 1):
        ball(INK(), DK, (-.105, q * .040, .185), .010)
    keylight(1.4, (0, 1.4, 1.6))

    def anim(t, lt, u):
        s0 = .26
        sh = seg(u, s0, s0 + .04) * (1 - seg(u, .66, .72))
        w = math.sin(58 * t) * sh
        bu(T, t, lt, b, -.35 + .035 * w, 5.3, .35, z=.02 + .06 * abs(math.sin(31 * t)) * sh, look=(.6, -.9) if u < .74 else (0, -.8), wide=1.0 + .8 * sh, brow=.4 + .8 * sh, tilt=.09 * math.sin(49 * t) * sh, nod=.10 * (1 - sh), arms=(1.4 + .9 * sh + .3 * w, 1.4 + .9 * sh - .3 * w), blink=lt - 1.0 if u < .25 else 9)
        for i, (e, a_, d, p, h, k) in enumerate(IT):
            q = seg(u, s0 + .36 * p, s0 + .36 * p + .16)
            f = Vector((-.35, 5.2, 1.15))
            if q <= 0:
                e.location = (0, 0, -30)
            else:
                e.location = (f.x + d * math.cos(a_) * q, f.y + .7 * d * math.sin(a_) * q - .15 * q, max(.03, f.z + h * 2.2 * q - (1.12 + h * 2.2) * q * q))
            e.rotation_euler = (k * 3 * q, 2 * k * q + 1.4, k)
        q = seg(u, .56, .74)
        DK.location = (-.35 + .95 * q, 5.1 - .5 * q, max(.02, 1.2 + 1.6 * q - 2.8 * q * q)) if q > 0 else (0, 0, -30)
        DK.rotation_euler = (0, -2 * PI * q, .4)
        go = seg(u, .80, 1.0)
        mx = lerp(2.6, 1.05, ease(seg(u, .02, .18))) + 1.4 * go
        MS.location, MS.rotation_euler = (mx, 4.35, .01 + .015 * abs(math.sin(18 * t)) * (go > 0 or u < .18)), (0, 0, -.9 + 2.2 * ease(seg(u, .76, .82)))
        MS.scale = (1.55,) * 3
        me.put((-.4, .8), 1.0, lt - 2.2, .6)
        UM.scale = (max(1e-3, ease(seg(u, s0 - .02, s0 + .04))),) * 3
        dolly(ease(u), (.65, 1.45, .75), (-.15, 1.15, 1.35), (.25, 6, 1.05), (.05, 6, 1.08), lerp(25, 24, u), (-.04, .04))
        return {}
    return anim


def s_runway(S, T):
    """A runway with cones in the meadow: the vulture runs, flaps, belly drags: he only hops; a scale shows him in the red; a whoop, everything out; the pointer drops to the green; he shoots up like a cork; Ziad waves him off with two table-tennis bats."""
    P.air("high53", 1.7)
    yard(124, None, 0, ((-6.4, 15, 1.5, 1), (6.4, 16, 1.6, 2)), ())
    hb(K.pbr("g_rwy", (.13, .12, .085), .9, bump=.4, bscale=20), None, (0, 6.0, -.02), (7.5, .85, .03), bevel=0)
    for i in range(9):
        hb(IVOR(), None, (-4 + 1.0 * i, 6.0, .012), (.28, .035, .003), bevel=0)
        K.prim("cone", "cne", RED(), None, loc=(-4 + 1.0 * i, 5.05, .14), rot=(0, 0, 0), radius1=.10, radius2=.02, depth=.28, vertices=30)
    FY = Flyer()
    BL = ball(FEA(2), None, (0, 0, 0), .4)
    put = _spit(26, 9)
    LG = [K.tube("leg", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .022, K.pbr("g_leg", (.62, .40, .16), .6, coat=.3), None, [1, 1, 1.4]) for _ in range(2)]
    GA = K.empty("gau", (-1.55, 7.6, 1.35))
    cyl(IVOR(), GA, (0, 0, 0), .58, .06, (PI / 2, 0, 0), n=80)
    ring(BRAS(), GA, (0, -.03, 0), .58, .040, (PI / 2, 0, 0))
    for k in range(15):
        a = PI * (1.12 - 1.24 * k / 14)
        hb((GRASS(), MUST(), RED())[min(2, k // 5)], GA, (.45 * math.cos(a), -.036, .45 * math.sin(a)), (.040, .004, .055), (0, PI / 2 - a, 0), bevel=0)
    ND = K.empty("ndl", (0, -.05, 0), GA)
    hb(INK(), ND, (0, 0, .20), (.014, .005, .22), bevel=0)
    ball(INK(), ND, (0, 0, 0), .045)
    cyl(O.WOOD(1), None, (-1.55, 7.66, .40), .05, .80)
    z = ziad()
    BA = [K.empty("bat", (0, 0, 0)) for _ in range(2)]
    for e in BA:
        cyl(RED(), e, (0, 0, .20), .11, .016, (PI / 2, 0, 0), n=40)
        cyl(O.WOOD(1), e, (0, 0, .04), .016, .14)
    PF = Puff(16, (.55, .46, .26), .5, 4)
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        a, c, d = seg(u, .0, .44), seg(u, .46, .60), seg(u, .60, .92)
        x = lerp(-2.6, .15, a)
        hp = abs(math.sin(8 * t)) * (a < 1)
        zz = .62 + .16 * hp
        out = ease(c)
        p = Vector((x + 3.6 * d ** 1.6, 6.0 - .6 * d, zz + 4.2 * d ** 1.5))
        fl = (.55 * math.sin(16 * t)) * (a < 1) + .75 * math.sin(20 * t) * (d > 0)
        FY.put(t, p, (-.12 - .55 * d, 0, 1.15), 1.35, .22, fl, (0, .1), 1.0 + .5 * (c > 0), lt - 1.4 if u < .4 else 9, .3 + .7 * (c > 0), 1.0 * (0 < c < 1), .15, .1)
        s = lerp(.44, .10, out)
        BL.location, BL.scale = p + Vector((.02, 0, -.16 - .28 * (1 - out))), (s, s * .9, s * .85)
        ph = 16 * t
        for q, o in zip((-1, 1), LG):
            b0 = p + Vector((.0, q * .12, -.25))
            if d <= 0:
                A.pts(o, [b0, b0 + Vector((.05, 0, -.14)), Vector((p.x + .16 * math.sin(ph + PI * (q > 0)) * (a < 1), b0.y - .03, .035 + .07 * max(0, math.cos(ph + PI * (q > 0))) * (a < 1)))])
            else:
                A.pts(o, [b0, b0 + Vector((-.14, 0, -.03)), b0 + Vector((-.30, 0, .0))])
        put(seg(u, .46, .72), p + Vector((.62, 0, .02)), Vector((1.75, 5.4, .05)), .35)
        PF.put(seg(u, .60, .80), (.3, 5.9, .12), 1.3, .6)
        ND.rotation_euler = (0, lerp(1.35, -1.35, out) + .05 * math.sin(30 * t), 0)
        z.location = (1.95, 7.1, .02)
        w = math.sin(7 * t)
        h1, h2 = (.42, -.22, 1.45 + .22 * w, -.9, .1), (-.42, -.22, 1.45 - .22 * w, -.9, .1)
        zi(T, t, z, h1, h2, 1, yaw=-.35 + .4 * d, pitch=.05 - .25 * d, brows=1.0, blink=lt - 2.0)
        for e, h in zip(BA, (h1, h2)):
            e.location, e.rotation_euler = Vector(z.location) + Vector((h[0], h[1] - .03, h[2] + .02)), (0, .4 * w, 0)
        dolly(ease(u), (-.55, .55, 1.25), (.45, .35, 1.65), (-.35, 6, 1.02), (.45, 6, 1.55), lerp(21, 20.5, u), (-.04, .06))
        return {}
    return anim


def s_sand(S, T):
    """Burghi hangs under a bunch of paper lanterns with a tea kettle, an anvil, a flat iron, a sack of flour on his belt; he hangs a hand over the grass; one after another he throws them down: he goes up by jerks; the last is a feather: whoosh, out of the picture; a shoe comes down."""
    P.air("yard53", 1.6)
    yard(125, (-4.9, 14), .3, ((5.6, 13, 1.4, 2),), ((.4, 9, 12),))
    b = burghi()
    LN = []
    cs = (MUST(), RED(), PETR(), IVOR(), OLIV())
    for i in range(7):
        e = K.empty("lnt", (0, 0, 0))
        ball(cs[i % 5], e, (0, 0, 0), (.30, .30, .26))
        for k in range(5):
            zz = -.18 + .09 * k
            ring(cs[i % 5], e, (0, 0, zz), .30 * math.sqrt(max(.05, 1 - (zz / .26) ** 2)), .010)
        cyl(INK(), e, (0, 0, .26), .10, .03, n=30)
        cyl(INK(), e, (0, 0, -.26), .10, .03, n=30)
        LN.append((e, K.tube("str", [(0, 0, 0), (0, 0, 1)], .006, IVOR(), None), Vector(((-.75, 0, .75, -.40, .40, -.62, .58)[i], (0, -.2, 0, .3, .3, .1, .15)[i], (.35, .20, .35, .72, .72, 1.05, 1.08)[i]))))
    IT = []
    e = K.empty("ket", (0, 0, 0))
    V.lathe("ket", [(0, 0), (.14, 0), (.17, .10), (.10, .20), (.03, .23), (0, .25)], COPP(), e, n=50)
    K.tube("ksp", [(.14, 0, .08), (.23, 0, .15), (.26, 0, .20)], .025, COPP(), e, [1.3, 1, .8])
    K.tube("khd", [(-.12, 0, .20), (0, 0, .36), (.12, 0, .20)], .012, INK(), e)
    IT.append(e)
    e = K.empty("anv", (0, 0, 0))
    ir = K.pbr("g_irn", (.045, .042, .034), .55, .35, bump=.6, bscale=30)
    hb(ir, e, (0, 0, .04), (.15, .10, .04), bevel=.01)
    hb(ir, e, (0, 0, .11), (.07, .06, .05), bevel=.01)
    hb(ir, e, (0, 0, .20), (.17, .09, .05), bevel=.01)
    K.prim("cone", "anv", ir, e, loc=(.27, 0, .21), rot=(0, PI / 2, 0), radius1=.065, radius2=.01, depth=.20, vertices=30)
    IT.append(e)
    e = K.empty("flr", (0, 0, 0))
    V.lathe("flr", [(0, 0), (.14, .01), (.17, .12), (.13, .26), (.06, .30), (.09, .36), (.05, .31), (0, .3)], CANV(), e, n=40)
    IT.append(e)
    FT = K.empty("fea", (0, 0, 0))
    hb(FEA(2), FT, (0, 0, .10), (.030, .004, .11), bevel=.004)
    SH = K.empty("sho", (0, 0, 0))
    K.tube("sho", [(0, 0, .16), (0, 0, .03), (.05, 0, -.02), (.16, 0, -.03)], .060, LEATHER(), SH, [1.1, 1, 1, .8])
    PF = [Puff(12, (.78, .72, .52), .6, 60 + i) for i in range(3)]
    CT = Cat()
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        dr = [.20, .36, .52]
        zb = .22
        for a in dr:
            q = seg(u, a, a + .10)
            zb += .42 * (1 - math.exp(-5 * q) * math.cos(9 * q)) if q > 0 else 0
        go = seg(u, .74, .86)
        zb += 6 * go ** 2
        x = -.15 + .06 * math.sin(1.7 * t)
        bu(T, t, lt, b, x, 5.4, .15, z=zb, look=(.4, -.8) if go <= 0 else (0, .8), wide=1.1 + .5 * (go > 0), brow=.9, tilt=.10 * math.sin(1.7 * t), arms=(1.6, 2.75), blink=lt - 1.3)
        hd = Vector((x + .32, 5.35, zb + 1.72))
        for e, s, d in LN:
            e.location = hd + Vector((d.x * .95 + .04 * math.sin(1.4 * t + 9 * d.x), d.y, d.z + .55))
            e.rotation_euler = (0, .1 * math.sin(1.6 * t + 5 * d.x), 0)
            A.pts(s, [hd, Vector(e.location) - Vector((0, 0, .27))])
        for i, (e, a) in enumerate(zip(IT, dr)):
            bz = Vector((x + (-.42, .42, 0)[i], 5.05, zb + (.30, .28, .10)[i]))
            q = seg(u, a, a + .08)
            if q <= 0:
                e.location = bz
            else:
                z0 = .22 + .42 * i + (.30, .28, .10)[i]
                e.location = (bz.x + (-.25, .35, .1)[i] * q, 4.95 - .1 * q, lerp(z0, .02, q * q))
            e.rotation_euler = (0, .2 * math.sin(4 * t) * (q <= 0), (0, .3, 0)[i])
            PF[i].put(seg(u, a + .08, a + .26), ((-.8, .65, 0)[i], 4.8, .1), .6 + .5 * (i == 2), .9)
        f = seg(u, .68, .98)
        FT.location = (x + .5 + .25 * math.sin(8 * f), 5.0, lerp(zb + .9 if f <= 0 else 2.3, .05, f)) if f > 0 else (x + .55, 5.05, zb + 1.0) if u > .60 else (0, 0, -30)
        FT.rotation_euler = (0, 1.1 * math.cos(8 * f), 0)
        q = seg(u, .88, .96)
        SH.location = (.55, 4.8, lerp(4.2, .06, q * q)) if q > 0 else (0, 0, -30)
        SH.rotation_euler = (0, 3 * (1 - q), 0)
        CT.put(t, (1.65, 5.3, 0), -.35, 1.10, (-.4, .4 + .5 * u), 1.1 + .4 * (go > 0), lt - 2.0, .8, -.05 - .2 * u, 0, 0, 0)
        dolly(ease(u), (.35, .85, .95), (-.25, .65, 1.35), (.05, 6, 1.35), (.05, 6, 1.75), lerp(21, 20, u), (.04, -.05))
        return {}
    return anim


def s_target(S, T):
    """Three flags in the grass: 1, 2, 3 metres; a bear creeps up with knife and fork; the vulture sees him, one eye; he aims along a wing, a short cough: over flag 1, 2, 3: splat, right in the face; the bear sits down, a drumstick on his nose, throws a small ivory flag."""
    P.air("yard53", 1.6)
    yard(126, (4.8, 15), -.3, ((-5.6, 13, 1.4, 1),), ((-9, .6, 12),))
    W_ = Waiter()
    E, H, ey, J, R_ = bear(None, .95)
    X = [-1.55 + 1.05 * (i + 1) for i in range(3)]
    for i, x in enumerate(X):
        cyl(O.WOOD(2), None, (x, 5.75, .36), .016, .72)
        K.mesh("flg", [(x, 5.75, .72), (x + .36, 5.75, .60), (x, 5.75, .44)], [(0, 1, 2)], (GRASS(), MUST(), RED())[i], None, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
        V.digits(str(i + 1), INK(), .22, .004, .002, None, (x + .12, 5.735, .52))
    put = _spit(20, 4, (.28, .50))
    SP = [(ball(MEAT(), None, (0, 0, -30), .05), random.Random(i).uniform(0, 6.28), random.Random(i + 5).uniform(.3, .9)) for i in range(12)]
    FK, KN = fork(None, .9), K.empty("knf", (0, 0, 0))
    hb(STEEL(), KN, (0, 0, .20), (.030, .006, .16), bevel=.004)
    cyl(LEATHER(), KN, (0, 0, -.02), .022, .16)
    DR = steak(1, None, .55)
    WF = K.empty("wfl", (0, 0, 0))
    cyl(O.WOOD(1), WF, (0, 0, .18), .012, .5)
    K.mesh("wfl", [(0, 0, .42), (.26, 0, .42), (.26, 0, .24), (0, 0, .24)], [(0, 1, 2, 3)], IVOR(), WF, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .01
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        cr = seg(u, .02, .36)
        hit = .58
        ht = seg(u, hit, hit + .03)
        si = ease(seg(u, hit + .02, hit + .12))
        bx = lerp(3.3, 1.85, cr)
        st = math.sin(7 * t) * (0 < cr < 1)
        E.location, E.rotation_euler = (bx + .15 * si, 5.9, .02 + .05 * abs(st) - .42 * si), (.0 - .20 * si, .05 * st, -1.05 + .55 * si)
        H.rotation_euler = (-.35 * math.sin(PI * seg(u, hit, hit + .14)), 0, 0)
        ey.put((-.1, 0) if u < .7 else (0, .6), .9 + .7 * ht, lt - 1.9 if u < .5 else 9, -.5 + 1.5 * ht)
        a_, b_ = (.58, -.42, 1.05 - .35 * si), (-.58, -.42, 1.05 - .35 * si)
        wf = seg(u, .80, .86)
        b2 = (-.62, -.38, 1.05 + .55 * wf - .35 * si + .08 * math.sin(9 * t) * wf)
        bear_arms(R_, a_, b2 if wf > 0 else b_)
        rt = Matrix.Rotation(E.rotation_euler.z, 3, "Z")
        for q, o, p in ((1, FK, a_), (-1, KN, b_)):
            w = Vector(E.location) + .95 * (rt @ Vector(p)) + Vector((0, -.12, .02))
            f = seg(u, hit + .02, hit + .12)
            o.location = w.lerp(Vector((w.x + .3 * q, 5.0, .05)), f) + Vector((0, 0, .5 * math.sin(PI * f)))
            o.rotation_euler = (0, (.1 + 6 * f) * q, 0) if f < 1 else (PI / 2, 0, q)
        WF.location = Vector(E.location) + .95 * (rt @ Vector(b2)) + Vector((0, -.12, .02)) if wf > 0 else (0, 0, -30)
        WF.rotation_euler = (0, .25 * math.sin(9 * t), 0)
        am = ease(seg(u, .34, .42)) * (1 - ease(seg(u, .62, .70)))
        co = math.sin(PI * seg(u, .46, .56))
        W_.put(t, (-1.65, 5.9, 0), .95 - .5 * seg(u, .72, .80), 1.25, (0, 0) if u > .3 else (.3, .1), .65 - .35 * am, lt - 1.2, -.7 if u < .7 else .3, .9 * co, .12 * co, 0, .06 * am - .18 * math.sin(PI * seg(u, .42, .48)), .0, None, wa=None, wb=(-.20, -.62, .70) if am > .1 else (-.26, -.30, .20))
        m = Vector((-1.65, 5.9, 0)) + 1.25 * (Matrix.Rotation(.95, 3, "Z") @ Vector((0, -.45, 1.14)))
        fc = Vector((bx - .18, 5.58, 1.42))
        put(seg(u, .47, .80), m, fc + Vector((-.25, -.12, -1.35 * seg(u, .62, .80))), .55)
        for o, a, v in SP:
            q = seg(u, hit, hit + .16)
            o.location = fc + Vector((v * math.cos(a) * q, -.4 * q, v * math.sin(a) * q + .3 * q - 1.0 * q * q)) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.05 * (1 - .5 * q),) * 3
        DR.location = Vector(E.location) + .95 * (rt @ Vector((0, -.42, 1.60))) if ht > 0 else (0, 0, -30)
        DR.rotation_euler = (0, .4 + .1 * math.sin(5 * t), E.rotation_euler.z)
        dolly(ease(u), (-.75, .35, 1.45), (.45, .75, 1.35), (-.15, 6, 1.15), (.35, 6, 1.12), lerp(21, 22, u), (.04, -.04))
        return {}
    return anim


def s_museum(S, T):
    """A museum of weapons: a cannon, a sword, a crossbow; in the middle under a glass on a cushion a small heap of dinner; Burghi in armour made of pots, a lid as a shield, reads the card, lifts the glass a finger wide: the smell; the visor falls shut, he falls over with a crash."""
    P.air("labo53", 1.6)
    room(0, 8.2)
    for x in (-1.9, .35, 2.2):
        hb(IVOR(), None, (x, 6.0, .36 if x != .35 else .44), (.40, .34, .36 if x != .35 else .44), bevel=.03)
    ir = K.pbr("g_irn", (.045, .042, .034), .55, .35, bump=.6, bscale=30)
    CN = K.empty("cnn", (-1.9, 5.95, .98))
    K.tube("cnn", [(.36, 0, -.05), (.0, 0, .04), (-.45, 0, .15)], .10, ir, CN, [1.35, 1.1, .85])
    for q in (-1, 1):
        ring(O.WOOD(1), CN, (.05, q * .15, -.08), .16, .028, (PI / 2, 0, 0))
    SW = K.empty("swd", (2.2, 5.95, .74))
    hb(STEEL(), SW, (0, 0, .62), (.035, .008, .46), bevel=.004)
    hb(BRAS(), SW, (0, 0, .14), (.15, .025, .022), bevel=.006)
    cyl(LEATHER(), SW, (0, 0, .05), .022, .16)
    hb(K.pbr("g_cs1", (.62, .36, .055), .7, bump=.5, bscale=40), None, (.35, 6.0, .92), (.28, .24, .045), bevel=.045)
    r = random.Random(3)
    for i in range(7):
        s = steak(3 if i % 3 else 0, None, .26)
        s.location, s.rotation_euler = (.35 + .11 * math.cos(1.05 * i) * (i < 6), 5.98 + .09 * math.sin(1.05 * i) * (i < 6), 1.0 + .04 * (i == 6)), (-PI / 2 + .2, 0, i)
    GL_ = K.empty("glb", (0, 0, 0))
    V.lathe("glb", [(.27, 0), (.27, .28), (.20, .42), (.05, .49), (0, .50)], K.pbr("g_gau", (.80, .86, .64), .04, coat=1., alpha=.10), GL_, n=70)
    ball(BRAS(), GL_, (0, 0, .52), .035)
    b = burghi()
    HM = K.empty("hlm", (0, 0, 0))
    V.lathe("hlm", [(.40, 0), (.41, .20), (.36, .34), (.20, .42), (0, .44)], STEEL(), HM, n=70)
    K.tube("hlf", [(0, .1, .42), (.04, .2, .62), (.02, .38, .66)], .05, RED(), HM, [.5, 1.2, .3])
    VS = K.empty("vis", (0, 0, .16), HM)
    n, m = 40, 6
    a, v = np.meshgrid(np.linspace(PI * 1.05, PI * 1.95, n), np.linspace(-1, 1, m))
    K.mesh("vis", np.stack([.44 * np.cos(a), .44 * np.sin(a), .17 * v], -1).reshape(-1, 3), OK.grid(n, m), COPP(), VS).modifiers.new("s", "SOLIDIFY").thickness = .012
    for k in range(5):
        hb(INK(), VS, (.17 * (k - 2) * .8, -.445 + .025 * abs(k - 2) ** 1.6 * .6, .0), (.030, .008, .014), bevel=0)
    SD = V.lathe("shd", [(0, .10), (.05, .10), (.06, .05), (.30, .035), (.36, 0), (.30, .02), (0, .03)], STEEL(), None, n=70)
    sm = K.pbr("g_scn2", (.55, .58, .12), .8, alpha=.5)
    SM = [(ball(sm, None, (0, 0, -30), .05), i / 18) for i in range(18)]
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        li = ease(seg(u, .40, .48)) * (1 - ease(seg(u, .70, .74)))
        GL_.location, GL_.rotation_euler = (.35 + .02 * li, 6.0, .965 + .10 * li), (0, .28 * li, 0)
        sm_ = seg(u, .44, .50) * (1 - seg(u, .72, .80))
        for i, (o, p) in enumerate(SM):
            q = (.9 * t + p) % 1
            c = Vector((.10, 5.80, 1.10)).lerp(Vector((-.62, 5.2, 1.62)), q) + Vector((0, 0, .12 * math.sin(7 * q + 5 * t)))
            o.location = c if i < 18 * sm_ else (0, 0, -30)
            o.scale = (.03 + .06 * q,) * 3
        fa = seg(u, .66, .78) ** 2
        bx = -.72
        ang = -1.45 * fa + .05 * math.sin(26 * t) * math.exp(-14 * max(0, u - .78)) * (u > .78)
        vs = seg(u, .58, .61)
        bu(T, t, lt, b, bx - .55 * fa, 5.2, .50 * (1 - fa), z=.02 + .26 * fa, look=(.7, .0), wide=.9 + .8 * seg(u, .48, .54), brow=.2 + .8 * seg(u, .48, .54), tilt=.03 * math.sin(3 * t), nod=0, arms=(1.8, 1.8), blink=lt - 1.5)
        b.rotation_euler.y = ang
        rt = Matrix.Rotation(ang, 3, "Y")
        c = Vector(b.location)
        HM.location = c + rt @ Vector((0, -.02, 1.66))
        HM.rotation_euler = (0, ang, .50 * (1 - fa))
        VS.rotation_euler = (-1.25 * (1 - vs), 0, 0)
        VS.location.z = .16 + .10 * (1 - vs)
        s0 = Vector((-1.18, 4.98, .95))
        q = seg(u, .66, .84)
        SD.location = s0 + Vector((-.3 * q, -.35 * q, .5 * q - 1.38 * q * q)) if q < 1 else (-1.48, 4.63, .07)
        SD.rotation_euler = (PI / 2 - PI / 2 * q, 0, .3)
        dolly(ease(u), (.55, .75, 1.55), (-.25, 1.05, 1.35), (.15, 6, 1.15), (-.05, 6, 1.05), lerp(23, 24, u), (-.04, .04))
        return {}
    return anim


def s_domino(S, T):
    """Seven vultures in a row on a long branch; the first has a hiccup... throws; the second looks, puffs his cheeks... throws; then all like dominoes down the row; the last, very small, looks left, right, throws one single crumb, is proud."""
    P.air("dusk53", 1.7)
    meadow(-.03, 128)
    tree((-6.6, 14, 0), 1.7, 1)
    tree((6.8, 15, 0), 1.6, 2)
    bk = K.pbr("g_tnk", (.24, .13, .055), .95, bump=1., bscale=14)
    K.tube("dbr", [(-3.6, 6.4, 1.02), (-1.6, 6.3, .88), (.4, 6.3, .92), (2.2, 6.35, .86), (4.2, 6.6, 1.10)], .095, bk, None, [1.2, 1, 1, 1, 1.3])
    cyl(bk, None, (3.4, 6.6, .45), .16, 1.0)
    cyl(bk, None, (-3.1, 6.5, .45), .14, 1.0)
    WS = [Waiter(None, i in (0, 3), False) for i in range(6)]
    SM = Waiter(None, True, False)
    puts = [_spit(9, 20 + i, (.28, .46)) for i in range(6)]
    CR = ball(MEAT(), None, (0, 0, -30), .035)
    keylight(1.35, (0, 1.6, 1.9))

    def anim(t, lt, u):
        for i, (W_, pt) in enumerate(zip(WS, puts)):
            a = .14 if i == 0 else .32 + .055 * i
            x = -2.05 + .72 * i
            zz = .95 - .03 * math.sin(2 * i)
            pf = math.sin(PI * seg(u, a - .08, a + .02))
            th = math.sin(PI * seg(u, a, a + .12))
            lk = (.8 if u < a - .06 and i == 0 else -.8) if u < a - .05 else 0
            if i > 0 and .14 < u < a - .05:
                lk = -.9
            W_.put(t, (x, 6.3, zz), .10 * math.sin(3 * i), .82 + .05 * (i % 2), (lk, .0), .7 + .8 * pf + .3 * th, lt - 1.0 - .5 * i, .2 + .7 * pf, th, .55 * th, -.45 * (lk < -.5), -.15 * pf, .04 * math.sin(2 * t + i), None, None, None, gulp=.95 * seg(u, a - .08, a) if pf > 0 and th <= 0 else 0)
            m = Vector((x, 5.75, zz + .78))
            pt(seg(u, a + .02, a + .30), m, Vector((x + .15, 4.5, .05)), .25)
        a = .80
        th = math.sin(PI * seg(u, a, a + .05))
        lx = -.8 if u < .70 else .8 if u < .77 else 0
        pr = seg(u, .88, .92)
        SM.put(t, (2.28, 6.3, .93), -.15, .52, (lx, .1), 1.0, lt - 2.6, .4 + .4 * pr, th, .4 * th, 0, -.18 * pr, 0, None, wa=(.40, -.05, .30) if pr > 0 else None, wb=(-.40, -.05, .30) if pr > 0 else None)
        q = seg(u, a + .02, a + .10)
        CR.location = (2.28, 5.95 - .5 * q, max(.04, 1.42 - 1.4 * q * q)) if q > 0 else (0, 0, -30)
        k = ease(u)
        dolly(k, (-.95, .85, 1.35), (.85, 1.15, 1.45), (-.75, 6, 1.18), (.95, 6, 1.18), lerp(21, 25, u), (.04, -.04))
        return {}
    return anim


def s_found(S, T):
    """The evening sky full of circling birds; from all sides pieces rain into the light; Burghi dances on the roof of the yellow van with an open umbrella like in an old film, kicks a chop; Ziad stamps a big red tick on the map on the van's side; the horn hoots."""
    P.air("dusk53", 1.8)
    yard(129, (-5.4, 14.5), .3, ((5.8, 13.5, 1.5, 2),), ((-9, 9, 12.5),))
    VN = Van()
    SH = Shower(60, 6, ((-4.5, 4.5), (4.4, 9)), (.40, .75), (3, 3, 0, 1, 3, 2), 7., 6., None)
    FY = [(Flyer(None, "fnd%d" % i), 1.4 + .35 * (i % 4), 3.7 + .42 * i, .5 - .03 * i, 1.7 * i) for i in range(7)]
    b, z = burghi(), ziad()
    UM = K.empty("umb", (0, 0, 0))
    n, m = 64, 8
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .62 * v * (1 - .05 * (1 - np.abs(np.cos(4 * a))) * v)
    K.mesh("umb", np.stack([rr * np.cos(a), rr * np.sin(a), .78 - .27 * v ** 2], -1).reshape(-1, 3), OK.grid(n, m), MUST(), UM).modifiers.new("s", "SOLIDIFY").thickness = .012
    cyl(STEEL(), UM, (0, 0, .36), .012, .88)
    KC = steak(0, None, .6)
    HN = [ring(K.pbr("g_wav", (.90, .74, .36), .3, alpha=.6), None, (0, 0, -30), 1., .06) for _ in range(4)]
    CT = Cat()
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        SH.put(t)
        bz = abs(math.sin(5 * t))
        VN.put((.35, 6.3, 0), 0, t, 0, .02 * math.sin(10 * t), 1.)
        for F, r_, hh, w, p in FY:
            q = w * t + p
            F.put(t, (r_ * 1.5 * math.cos(q) + .2, 10.5 + r_ * math.sin(q), hh), (.15, -.32, q + PI), 1.0, .20, .05 * math.sin(3 * t + p), (0, 0), .7, 9)
        k = math.sin(PI * seg(u, .48, .58))
        x = .15 + .45 * math.sin(2.5 * t)
        zb = 1.62 + .10 * bz
        bu(T, t, lt, b, x, 6.3, .45 * math.sin(2.5 * t), z=zb, look=(.4 * math.sin(3 * t), .5), wide=1.3, brow=1.0, tilt=.14 * math.sin(5 * t), arms=(2.5, 2.2 + .4 * math.sin(5 * t)), blink=lt - 1.6)
        UM.location, UM.rotation_euler = (x + .46, 6.1, zb + 1.18), (0, .22 + .25 * math.sin(5 * t), 0)
        q = seg(u, .50, .72)
        KC.location = (.25 - 2.2 * q, 6.0 - 1.2 * q, 1.7 + 1.9 * q - 3.6 * q * q) if q > 0 else (.25, 6.0, 1.68)
        KC.location.z = max(.07, KC.location.z)
        KC.rotation_euler = (-PI / 2 * (1 - q), 9 * q, 0)
        z.location = (-1.55, 5.5, .02 + .05 * abs(math.sin(5 * t + .5)))
        w = math.sin(5 * t)
        zi(T, t, z, (.42, -.20, 1.62 + .12 * w, -.9, .1), (-.42, -.20, 1.62 - .12 * w, -.9, .1), 1, yaw=.25, pitch=-.06, tilt=.05 * w, brows=1.1, blink=lt - 2.1)
        CT.put(t, (-.55, 4.75, 0), .1, 1.05, (.2 * math.sin(3 * t), .8), 1.2, lt - 2.4, .9, -.12, .8 * (u > .5), .3, 0)
        for i, o in enumerate(HN):
            q = (1.5 * t + i / 4) % 1
            on = (t % 1.6) < .9
            o.location = (1.95 + .8 * q, 5.6, .95 + .15 * q) if on else (0, 0, -30)
            o.rotation_euler, o.scale = (0, PI / 2 - .3, 0), (.05 + .20 * q,) * 3
        dolly(ease(u), (-.65, .25, 1.05), (.45, -.15, 1.65), (-.05, 6, 1.75), (.0, 6, 2.02), lerp(21, 21, u), (.05, -.05))
        return {}
    return anim
