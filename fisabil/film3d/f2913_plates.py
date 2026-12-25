"""FILM 29, scene 13: who washed the plates? Nobody: the ashes stayed where they were for two billion years, and a guard of clay stood there.

Lines: 0 B and who washed the plates? | 1 Z nobody; and that is the most beautiful part of the story! | 2 B a restaurant that is not clean; one star! | 3 Z we ask today: where do we put the ashes of the reactors? | 4 B not in my drawer! | 5 Z here most of the ashes stayed in place; they moved centimetres only! | 6 B in two billion years?! my sock moves more! | 7 Z but the gases ran away; and the clay guarded most of the rest | 8 B a guard of clay, and without a salary! | 9 Z and from it the scientists learn how to bury our ashes"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as U
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
import f2907_gather as E9
import f2908_recipe as E8
SOURCES = [(3, 3, "Scientific American"), (5, 5, "Wikipedia"), (7, 7, "Gauthier-Lafaye, 2002"), (9, 9, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_plates)), dict(t0=w(0) - .3, f=live(s_who)), dict(t0=w(1) - .3, f=live(s_nobody)), dict(t0=w(2) - .3, f=live(s_star)), dict(t0=w(3) - .3, f=live(s_where)), dict(t0=w(4) - .3, f=live(s_drawer)),
            dict(t0=w(5) - .3, f=live(s_stayed)), dict(t0=w(6) - .3, f=live(s_sock)), dict(t0=w(7) - .3, f=live(s_gases)), dict(t0=w(7) + .48 * (e(7) - w(7)), f=live(s_clay)), dict(t0=w(8) - .3, f=live(s_salary)), dict(t0=w(9) - .3, f=live(s_learn))]


def s_plates(S, T):
    """A mountain range of plates in the lamp light of the rock kitchen: we fly over it like over snow peaks; one plate on top turns, turns, and lies down with a small sound."""
    E7.rock(4.4, .7, (0, 2.6, 1.3))
    U.lamplight(1., (0, 2.4, 1.0))
    top = U.platemountain(170, (0, 2.8), 1.7, 3)
    hi = max(top, key=lambda o: o.location.z)
    p = U.plate(None, (0, 0, 0), 1.)
    p.location = (hi.location.x, hi.location.y, hi.location.z + .12)
    x0, y0, z0 = p.location

    def anim(t, lt, u):
        k = 1 - ease(seg(u, .1, .85))
        f = 14 * lt + 22 * lt * lt * .25
        p.location.z = z0 - .08 + .10 * k
        p.rotation_euler = (.75 * k * math.sin(f), .75 * k * math.cos(f), 0)
        cam((lerp(-1.6, .55, ease(u)) + x0 * .5, lerp(.35, .10, u), lerp(1.05, z0 + .55, ease(u))), (lerp(-.2, x0, ease(u)), 2.7, lerp(.75, z0 - .12, ease(u))), 21, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_who(S, T):
    """And who washed the plates? The chef between plate towers with a dry sponge, a tower on his arm that leans, leans..."""
    E7.rock(3.6, .7, (0, 2.6, 1.3))
    U.lamplight(1., (0, 1.9, 1.1))
    U.platemountain(130, (.1, 3.1), 1.6, 5)
    b = U.burghi("chef")
    q = random.Random(3)
    ms = [mat("o_pl%d" % i, k, .18, coat=1.) for i, k in enumerate(((.78, .68, .45), (.045, .26, .17), (.62, .33, .07), (.30, .42, .24)))]
    TW = K.empty("twr", (0, 0, 0))
    PL = []
    for i in range(22):
        PL.append(U.plate(TW, (0, 0, .040 * i), 1., ms[(i // 3) % 4]))
    sp = K.prim("cube", "spg", U.SPONGE(), None, scale=(.09, .055, .05), size=2, bevel=.02)

    def anim(t, lt, u):
        l = .10 + .16 * math.sin(2.6 * lt) * (1 + u)
        TW.location, TW.rotation_euler = (.46, 1.15, .92), (0, .3 * l, 0)
        for i, p in enumerate(PL):
            p.location.x = l * (i / 21) ** 2 * .9
        sp.location, sp.rotation_euler = (-.46, 1.05, 1.02 + .03 * math.sin(5 * lt)), (.1, .3, .2)
        bu(T, t, lt, b, -.02, 1.60, .05, look=(.7 * (u > .4), .1 + .4 * (u > .4)), brow=-.5, wide=.3 + .6 * (u > .4), tilt=.5 * l, arms=(1.5, 1.5), blink=lt - .6)
        cam((lerp(-.55, .25, ease(u)), lerp(-1.0, -.70, u), lerp(1.0, 1.35, u)), (.08, 1.5, 1.20), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody. And that is the most beautiful part of the story! Ziad sits on a stack of plates like on a throne, turns a plate on a finger."""
    E7.rock(3.6, .7, (0, 2.6, 1.3))
    U.lamplight(1.05, (0, 1.8, 1.2))
    U.platemountain(120, (.5, 3.2), 1.6, 7)
    z = P.ziad((-.20, 1.75, 0), .10)
    p = U.plate(None, (0, 0, 0), .95)

    def anim(t, lt, u):
        k = ease(seg(u, .18, .36))
        x, y, zz = lerp(.34, .44, k), -.34, lerp(1.10, 1.34, k)
        zi(T, t, z, (x, y, zz, -1.45, 0), (-.30, -.34, lerp(.98, 1.16, k), -.4, .9), 1, yaw=.25 - .2 * seg(u, .5, .7), brows=.8, blink=lt - .9)
        p.location = (-.20 + x + .01 * math.sin(9 * t), 1.75 + y - .03, zz + .17)
        p.rotation_euler = (.10 * math.sin(8 * t), .10 * math.cos(8 * t), 18 * t)
        cam((lerp(.60, -.15, ease(u)), lerp(-.75, -.55, u), lerp(1.25, 1.42, u)), (.04, 1.7, 1.28), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_star(S, T):
    """A restaurant that is not clean; one star! He is the critic now: moustache, monocle, a napkin; holds up a row of five stars: four of them drop off."""
    E7.rock(3.6, .8, (0, 2.6, 1.3))
    U.lamplight(1.0, (0, 1.8, 1.2))
    b = U.burghi("sleuth")
    K.tube("rod", [(-.62, 1.02, 1.86), (.62, 1.02, 1.86)], .012, O.BRASS(), None)
    ST = []
    for i in range(5):
        e_ = K.empty("sta", (-.48 + .24 * i, 1.02, 1.70))
        v, f = [], []
        for s in (-.018, .018):
            v += [(0, s * 2.2, 0)] + [((.10 if j % 2 == 0 else .045) * math.sin(j * PI / 5), s * .5, (.10 if j % 2 == 0 else .045) * math.cos(j * PI / 5)) for j in range(10)]
        for q in (0, 11):
            f += [(q, q + 1 + j, q + 1 + (j + 1) % 10) for j in range(10)]
        f += [(1 + j, 1 + (j + 1) % 10, 12 + (j + 1) % 10, 12 + j) for j in range(10)]
        K.mesh("sta", v, f, O.GOLD(), e_, smooth=False)
        K.tube("sta", [(0, 0, .09), (0, 0, .16)], .004, O.BRASS(), e_)
        ST.append(e_)

    def anim(t, lt, u):
        for j, i in enumerate((4, 1, 3, 0)):
            d = max(0, u - .40 - .10 * j) * 2.6
            ST[i].location.z = 1.70 - 3.2 * d * d
            ST[i].rotation_euler = (0, 3 * d, .4 * math.sin(3 * t + i) * (d == 0))
        ST[2].rotation_euler = (0, .15 * math.sin(3 * t), 0)
        bu(T, t, lt, b, .0, 1.55, .05, look=(.2 * math.sin(5 * lt), lerp(-.1, .7, seg(u, .35, .5))), brow=.7, wide=.1, tilt=-.06, arms=(2.1, 2.1), blink=lt - .6)
        cam((lerp(-.45, .20, u), lerp(-.95, -.70, u), lerp(1.15, 1.35, u)), (.0, 1.4, 1.36), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_where(S, T):
    """We ask today: where do we put the ashes of the reactors? Ziad on a small globe with a closed yellow-green barrel in his arms, turns around himself: here? there? the arrows of a sign post all point at him."""
    P.air("noon27", .85, (0, 3, 1.3))
    G_ = K.prim("uv_sphere", "hil", K.pbr("o_hil", (.13, .27, .07), .9, bump=.8, bscale=9, col2=(.36, .24, .08), cscale=1.4), None, loc=(0, 2.3, -2.6), radius=2.75, segments=120, ring_count=80)
    z = P.ziad((-.05, 1.95, .13), .10)
    BR = K.empty("brl", (0, 0, 0))
    V.lathe("brl", [(0, 0), (.17, 0), (.18, .015), (.18, .13), (.19, .145), (.18, .16), (.18, .30), (.19, .315), (.18, .33), (.18, .45), (.17, .46), (0, .46)], mat("o_brl", (.62, .46, .06), .35, coat=.6), BR, n=70)
    K.prim("torus", "brl", G.INK(), BR, loc=(0, 0, .46), major_radius=.15, minor_radius=.008, major_segments=60)
    SG = K.empty("spt", (.92, 2.7, .05))
    K.tube("spt", [(0, 0, 0), (0, 0, 1.95)], .035, O.WOOD(0), SG)
    AR = []
    for i in range(4):
        e_ = K.empty("spa", (0, -.02, 1.85 - .24 * i), SG)
        v = [(-.30, 0, -.075), (.22, 0, -.075), (.36, 0, 0), (.22, 0, .075), (-.30, 0, .075)]
        o = K.mesh("spa", v, [(0, 1, 2, 3, 4)], (O.WOOD(1), mat("o_ar%d" % i, ((.05, .30, .19), (.62, .33, .07))[i % 2], .6))[i % 2], e_, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .03
        AR.append(e_)

    def anim(t, lt, u):
        yw = .55 * math.sin(2.2 * lt)
        z.rotation_euler.z = .10 + yw * .7
        BR.location, BR.rotation_euler = (-.05 + .36 * math.sin(yw * .7 + .10), 1.95 - .38 * math.cos(yw * .7), .98), (0, .05 * math.sin(4 * lt), 0)
        for i, a in enumerate(AR):
            a.rotation_euler.z = 1.4 * math.sin(1.9 * lt + 1.3 * i) + PI * (i % 2)
        zi(T, t, z, (.20, -.42, 1.02, -.3, .9), (-.20, -.42, 1.02, -.3, .9), 1, yaw=.4 * math.sin(2.2 * lt + .6), pitch=.02, brows=.7, blink=lt - 1.1)
        cam((lerp(-.65, .35, ease(u)), lerp(-1.1, -.80, u), lerp(1.05, 1.35, u)), (.15, 2.0, 1.22), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_drawer(S, T):
    """Not in my drawer! He opens his chest drawer: spoons, a duck, a sock; pushes it shut with both claws; locks it; swallows the key."""
    P.kitchen(.8, win=None)
    b = U.burghi("plain")
    C_ = K.empty("chs", (.50, 1.55, 0))
    gw = mat("o_gw", (.045, .24, .15), .35, coat=.6)
    K.prim("cube", "chs", gw, C_, loc=(0, 0, .48), scale=(.36, .26, .48), size=2, bevel=.03)
    for zz in (.22, .50):
        K.prim("cube", "chs", O.WOOD(1), C_, loc=(0, -.27, zz), scale=(.32, .02, .12), size=2, bevel=.012)
        K.prim("uv_sphere", "chs", O.BRASS(), C_, loc=(0, -.31, zz), radius=.028)
    D_ = K.empty("drw", (0, 0, .79), C_)
    K.prim("cube", "drw", O.WOOD(1), D_, loc=(0, -.27, 0), scale=(.32, .02, .12), size=2, bevel=.012)
    K.prim("uv_sphere", "drw", O.BRASS(), D_, loc=(0, -.31, 0), radius=.028)
    K.prim("cube", "drw", O.WOOD(0), D_, loc=(0, -.02, -.05), scale=(.30, .24, .06), size=2)
    dk = K.empty("dck", (.10, -.10, .05), D_)
    yl = mat("o_dck", (.78, .46, .04), .2, coat=1.)
    K.prim("ico_sphere", "dck", yl, dk, loc=(0, 0, .04), scale=(.09, .07, .06), subdivisions=4)
    K.prim("ico_sphere", "dck", yl, dk, loc=(-.05, 0, .12), radius=.050, subdivisions=4)
    K.prim("ico_sphere", "dck", G.SAFF(), dk, loc=(-.105, 0, .115), scale=(.026, .024, .010), subdivisions=3)
    sk = [K.tube("sck", [(-.18, -.12, .02), (-.17, -.16, .10), (-.10, -.20, .13), (-.04, -.26, .06)], .035, mat("o_sck", (.60, .20, .05), .9), D_)]

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25)) * (1 - seg(u, .55, .63))
        D_.location.y = -.30 * k
        dk.rotation_euler.z = .3 * math.sin(9 * t)
        s = .03 * math.exp(-8 * max(0, u - .63)) * math.sin(60 * lt) * (u > .63)
        C_.rotation_euler.y = s
        bu(T, t, lt, b, -.36, lerp(1.45, 1.38, seg(u, .5, .63)), .55, look=(.8, lerp(-.5, .1, seg(u, .65, .8))), brow=lerp(.0, -.8, u), wide=.4 + .4 * (u > .5), tilt=.10 * seg(u, .5, .63) - .05, arms=(1.0 + .6 * seg(u, .45, .6), 1.5), blink=lt - .8)
        cam((lerp(-.55, .15, u), lerp(-.95, -.70, u), lerp(1.55, 1.35, u)), (.08, 1.4, 1.05), 21, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_stayed(S, T):
    """Here most of the ashes stayed in place; they moved centimetres only! In the cut rock the burnt out lens with ash-green specks; continents and mountains slide past above, day by day; the specks wiggle a finger's width; Ziad measures with a tiny ruler."""
    E7.rock(3.8, .75, (0, 2.6, 1.3))
    U.lamplight(.95, (0, 2.0, 1.1))
    a, r = np.meshgrid(np.linspace(0, 2 * PI, 90), np.linspace(0, 1, 30))
    R_ = 1 + .10 * np.sin(3 * a + 2) + .05 * np.sin(7 * a)
    K.mesh("lns", np.stack([.45 + .95 * r * R_ * np.cos(a), 2.42 - .16 * np.sqrt(np.clip(1 - r * r, 0, 1)), 1.18 + .36 * r * R_ * np.sin(a)], -1).reshape(-1, 3), U.grid(90, 30), K.pbr("o_lnx", (.055, .045, .03), .5, coat=.4, bump=1.3, bscale=6, col2=(.10, .11, .06), cscale=5), None)
    q = np.random.default_rng(4)
    n = 170
    aa, rr = q.random(n) * 2 * PI, np.sqrt(q.random(n)) * .88
    X0 = np.column_stack([.45 + .95 * rr * np.cos(aa), 2.42 - .17 * np.sqrt(1 - rr ** 2) - .015, 1.18 + .36 * rr * np.sin(aa)])
    D_ = W.Dots(n, (.46, .72, .20), .55, "ash")
    F_ = q.random((n, 3)) * 6.28
    z = P.ziad((-.80, 1.85, 0), .45)
    rl = K.empty("rlr", (0, 0, 0))
    K.prim("cube", "rlr", O.BRASS(), rl, scale=(.17, .006, .032), size=2, bevel=.003)
    for i in range(11):
        K.prim("cube", "rlr", G.INK(), rl, loc=(-.15 + .03 * i, -.007, .018), scale=(.002, .001, .013 if i % 5 else .020), size=2)

    def anim(t, lt, u):
        D_.set(X0 + .022 * np.column_stack([np.sin(1.4 * t + F_[:, 0]), 0 * F_[:, 0], np.cos(1.2 * t + F_[:, 1])]), .015 * (.6 + .5 * np.sin(F_[:, 2])))
        k = ease(seg(u, .30, .55))
        rl.location, rl.rotation_euler = (lerp(-.30, .06, k), lerp(1.35, 1.95, k), lerp(1.05, 1.22, k)), (0, lerp(.6, .05, k), 0)
        zi(T, t, z, (lerp(.42, .62, k), lerp(-.42, -.22, k), lerp(1.04, 1.18, k), -.5, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.5, pitch=.10, brows=.6, blink=lt - 1.3)
        cam((lerp(-.60, .30, ease(u)), lerp(-.90, -.35, ease(u)), lerp(1.40, 1.25, u)), (lerp(-.15, .12, u), 2.0, 1.18), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sock(S, T):
    """In two billion years?! My sock moves more! The orange sock crawls like a caterpillar over the floor past Burghi, up the fridge."""
    P.kitchen(.8, win=None)
    U.fridge((.75, 1.95, 0), -.06, 1.0)
    b = U.burghi("plain")
    n = 26
    m = mat("o_sck", (.60, .20, .05), .9)
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 30), np.linspace(0, 1, n))
    o = K.mesh("sck", np.zeros((30 * n, 3)), U.grid(30, n), m, None)
    r1 = K.mesh("sck", np.zeros((30 * n, 3)), U.grid(30, n), mat("o_sc2", (.72, .60, .32), .9), None)

    def anim(t, lt, u):
        h = .5 + .5 * math.sin(9 * lt)
        x0 = lerp(-.95, .30, u)
        L_ = lerp(.52, .34, h)
        s = c
        X_ = x0 + L_ * (s - .5)
        Z_ = .075 + .20 * h * np.sin(PI * s) ** 1.4
        r = .070 * np.minimum(1, 6 * (1.02 - s)) ** .5 * (1 + .10 * (s < .15))
        P_ = np.stack([X_ + r * np.sin(a) * .3 * np.cos(PI * s) * h, 1.02 + r * np.cos(a), Z_ + r * np.sin(a)], -1)
        A.put(o, P_.reshape(-1, 3))
        A.put(r1, np.where((s < .16)[..., None], np.stack([X_, 1.02 + 1.08 * r * np.cos(a), Z_ + 1.08 * r * np.sin(a)], -1), np.stack([X_, 1.02 + .5 * r * np.cos(a), Z_ + .5 * r * np.sin(a)], -1)).reshape(-1, 3))
        bu(T, t, lt, b, -.12, 1.62, .15, look=(clamp_(1.4 * (x0 + .12)), -.8), brow=-.5, wide=.6, tilt=.06, arms=(1.3, 1.5), blink=lt - .7)
        cam((lerp(.45, -.20, u), lerp(-1.15, -.90, u), lerp(.55, .80, u)), (lerp(-.20, .10, u), 1.4, lerp(.72, .82, u)), 19, roll=lerp(.05, -.05, u))
        return {}
    return anim


def clamp_(x):
    return max(-1., min(1., x))


def s_gases(S, T):
    """But the gases ran away. Gold bubbles with wings of steam escape up a crack in the rock in a line, on tiptoe, one looks back and winks."""
    E7.rock(3.2, .55, (0, 2.6, 1.4))
    U.lamplight(.75, (0, 1.9, 1.3))
    K.prim("cube", "crk", K.pbr("o_blk", (.012, .009, .006), .95), None, loc=(.10, 2.44, 2.2), rot=(0, .22, 0), scale=(.16, .05, 1.6), size=2, bevel=.05)
    GB = []
    for i in range(13):
        e_ = K.empty("gsg", (0, 0, 0))
        K.prim("uv_sphere", "gsg", K.pbr("o_gsg", (.95, .55, .10), .12, coat=1., emit=(1, .45, .06), es=.35), e_, radius=.13, segments=50, ring_count=30)
        for q in (-1, 1):
            K.prim("uv_sphere", "gsg", O.IVOR(), e_, loc=(q * .045, -.10, .035), radius=.036, segments=30, ring_count=20)
            K.prim("uv_sphere", "gsg", G.INK(), e_, loc=(q * .045, -.131, .035), radius=.015, segments=20, ring_count=14)
            K.prim("ico_sphere", "gsg", K.pbr("o_wng", (.80, .74, .56), .6, sss=.4, alpha=.7), e_, loc=(q * .16, .04, .06), rot=(0, q * -.5, 0), scale=(.09, .015, .045), subdivisions=4)
        GB.append(e_)

    def anim(t, lt, u):
        for i, e_ in enumerate(GB):
            k = (.30 * lt + i / 13) % 1
            zz = -.1 + 3.6 * k
            e_.location = (-.30 + .22 * zz + .10 * math.sin(6 * k + i) + (.5 - k) * .8 * (k < .5) * (-1) ** i, 1.95, zz + .05 * abs(math.sin(11 * lt + i)))
            e_.rotation_euler = (.3, .2 * math.sin(5 * lt + i), .6 * math.sin(2 * lt + i))
            s = .8 + .25 * math.sin(2.3 * i)
            e_.scale = (s, s, s * (1 + .06 * math.sin(12 * lt + i)))
        cam((lerp(-.55, .35, ease(u)), lerp(-.75, -.45, u), lerp(.95, 1.55, u)), (.05, 2.0, lerp(1.15, 1.65, u)), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_clay(S, T):
    """And the clay guarded most of the rest. Two guards of clay, one each side of the black lens, shoulder to shoulder, spears crossed; green specks try to slip by, and stay in."""
    E7.rock(3.4, .7, (0, 2.6, 1.1))
    U.lamplight(1.0, (0, 1.9, .9))
    K.prim("ico_sphere", "lns", K.pbr("o_lnx", (.055, .045, .03), .5, coat=.4, bump=1.3, bscale=6, col2=(.10, .11, .06), cscale=5), None, loc=(0, 2.35, .85), scale=(.72, .22, .42), subdivisions=5)
    n = 90
    q = np.random.default_rng(5)
    D_, F_ = W.Dots(n, (.46, .72, .20), .55, "ash"), q.random((n, 4))
    G1, G2 = U.Guard(1.25), U.Guard(1.25)

    def anim(t, lt, u):
        a = 6.28 * F_[:, 0] + .8 * t * (F_[:, 1] - .3)
        r = .5 + .5 * np.abs(np.sin(2.6 * t + 6.28 * F_[:, 2]))
        D_.set(np.column_stack([.74 * r * np.cos(a), 2.10 + 0 * a, .85 + .44 * r * np.sin(a)]), .017 * (.5 + F_[:, 3]))
        G1.set(t, -.68, 1.75, .30 + .3 * math.sin(2.4 * lt), .0)
        G2.set(t, .68, 1.75, -.30 + .3 * math.sin(2.4 * lt + 1.), .0)
        cam((lerp(.70, -.20, ease(u)), lerp(-1.0, -.55, u), lerp(.75, 1.10, u)), (.0, 1.9, .82), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_salary(S, T):
    """A guard of clay, and without a salary! Burghi puts a raisin into the clay hand; the guard salutes; a small crumb of clay falls like a tear."""
    E7.rock(3.2, .8, (0, 2.6, 1.1))
    U.lamplight(1.0, (0, 1.8, 1.0))
    G1 = U.Guard(1.45)
    b = U.burghi("chef")
    r, m = U.raisin(None, .55, (0, 0, 0), 2)

    def anim(t, lt, u):
        k = ease(seg(u, .20, .45))
        s = ease(seg(u, .55, .68))
        G1.set(t, .50, 1.75, -.40, s, .3 * (1 - k))
        r.location = (lerp(-.12, .16, k), lerp(1.10, 1.28, k), lerp(1.02, .50, k) + .15 * math.sin(PI * k) + .12 * k)
        r.rotation_euler = (0, 0, .4)
        bu(T, t, lt, b, -.55, 1.55, .55, look=(.7, .0), brow=lerp(-.4, .8, s), wide=.3, tilt=.07 * math.sin(4 * lt), arms=(1.0 + 1.2 * s, 1.6 - .4 * k), blink=lt - .9)
        cam((lerp(-.45, .25, ease(u)), lerp(-1.0, -.70, u), lerp(1.25, 1.12, u)), (.0, 1.6, .98), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_learn(S, T):
    """And from it the scientists learn how to bury our ashes. Three small scientists sit on school chairs in front of the guard, who stands at a slate and draws: layers, and a barrel deep in them."""
    E7.rock(3.6, .8, (0, 2.8, 1.2))
    U.lamplight(1.05, (0, 2.2, 1.1))
    G1 = U.Guard(1.30)
    K.prim("cube", "slt", mat("o_slt", (.03, .10, .07), .7), None, loc=(.25, 2.70, 1.35), scale=(.78, .03, .52), size=2, bevel=.01)
    for x, z, w_, h in ((.25, 1.90, .82, .03), (.25, .80, .82, .03), (-.55, 1.35, .03, .58), (1.05, 1.35, .03, .58)):
        K.prim("cube", "slt", O.WOOD(1), None, loc=(x, 2.67, z), scale=(w_, .035, h), size=2, bevel=.008)
    ck = mat("o_chk", (.74, .70, .56), .9)
    LN = []
    for i in range(4):
        pts = [(-.42 + 1.34 * j / 24, 2.655, 1.72 - .20 * i + .03 * math.sin(.6 * j + i)) for j in range(25)]
        for j in range(24):
            LN.append(K.tube("chk", [pts[j], pts[j + 1]], .007, ck, None))
    BL = [(.12, 1.02), (.12, .90), (.38, .90), (.38, 1.02), (.12, 1.02)]
    for j in range(4):
        LN.append(K.tube("chk", [(BL[j][0], 2.655, BL[j][1]), (BL[j + 1][0], 2.655, BL[j + 1][1])], .009, ck, None))
    F_ = [CO.folk(k, (x, 1.55 + .1 * (i % 2), .02), PI, .62) for i, (k, x) in enumerate((("lady", -.62), ("expert1", .02), ("clerk1", .66)))]

    def anim(t, lt, u):
        n = int(lerp(0, len(LN), seg(u, .10, .85)))
        for i, o in enumerate(LN):
            o.hide_render = i >= n
        G1.set(t, 1.02, 2.30, .45, .55 + .25 * math.sin(6 * lt))
        for i, f in enumerate(F_):
            f.pose(t, look=(.2, .4), nod=.12 * abs(math.sin(3 * lt + i)), a=None, b=None, bob=.01)
        cam((lerp(-.75, .30, ease(u)), lerp(-.95, -.55, u), lerp(1.65, 1.45, u)), (lerp(.05, .25, u), 2.3, 1.12), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim
