"""FILM 46, scene 6: the box of cold.

Lines: 0 B now to the first act! the box of cold! | 1 Z scientists of Japan took a plant from the land of ice... and put it into the freezer! | 2 B and when did they take it out? after lunch? | 3 Z after thirty years! | 4 B thirty years?! even ice cream gets bored! | 5 Z they poured a little water... and two bears moved! | 6 B good morning! you have missed everything! | 7 Z and even the frozen egg... hatched as well! | 8 B an egg thirty years old... was born today!"""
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
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "CBC"), (3, 3, "CBC"), (5, 5, "CBC"), (7, 7, "CBC")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_act)), dict(t0=w(1) - .3, f=live(s_plant)), dict(t0=w(2) - .3, f=live(s_lunch)), dict(t0=w(3) - .3, f=live(s_thirty)),
            dict(t0=w(4) - .3, f=live(s_bored)), dict(t0=w(5) - .3, f=live(s_two)), dict(t0=w(6) - .3, f=live(s_morning)), dict(t0=w(7) - .3, f=live(s_egg)),
            dict(t0=w(8) - .3, f=live(s_born))]


def _fridge(par=None, loc=(0, 0, 0), s=1.):
    """A round shouldered freezer, petrol; returns (root, door, lamp): the door hangs on its left side, opens with rot z < 0."""
    E = K.empty("frg", loc, par)
    E.scale = (s,) * 3
    sh = PETR()
    for x in (-.62, .62):
        hb(sh, E, (x, .35, 1.08), (.05, .38, 1.0), bevel=.03)
    hb(sh, E, (0, .35, 2.06), (.67, .38, .06), bevel=.05)
    hb(sh, E, (0, .35, .12), (.67, .38, .08), bevel=.03)
    hb(K.pbr("o_fin", (.70, .74, .60), .4, coat=.4), E, (0, .70, 1.08), (.60, .02, .95), bevel=0)
    for z_ in (.62, 1.12, 1.60):
        hb(K.pbr("o_fsh", (.62, .66, .52), .2, coat=.8), E, (0, .38, z_), (.58, .30, .012), bevel=0)
    for x in (-.5, .5):
        for y in (.1, .6):
            cyl(O.BRASS(), E, (x, y, .03), .04, .08)
    D = K.empty("frd", (-.66, -.04, 1.08), E)
    hb(sh, D, (.66, 0, 0), (.67, .055, 1.02), bevel=.05)
    hb(CREAM(), D, (.66, .065, 0), (.58, .012, .92), bevel=.02)
    hb(O.BRASS(), D, (1.20, -.10, .15), (.022, .02, .24), bevel=.01)
    for z_ in (-.05, .35):
        hb(O.BRASS(), D, (1.20, -.07, z_), (.02, .035, .02), bevel=.006)
    return E, D


def _frost(par, n=60, seed=2, box_=((-.58, .58), (.10, .64), (.22, 1.98))):
    r = random.Random(seed)
    m = K.pbr("o_fro", (.80, .84, .70), .9, sss=.4)
    for i in range(n):
        y = r.uniform(*box_[1])
        z_ = r.choice((.635, 1.135, 1.615, .21))
        ball(m, par, (r.uniform(*box_[0]), y, z_), (r.uniform(.03, .10), r.uniform(.03, .08), r.uniform(.010, .035)))
    for i in range(22):
        x, y, z_ = r.uniform(-.55, .55), r.uniform(.08, .20), r.choice((.61, 1.11, 1.59, 1.99))
        l = r.uniform(.06, .20)
        K.prim("cone", "ici", m, par, loc=(x, y, z_ - l / 2), rot=(PI, 0, 0), radius1=.016, radius2=.001, depth=l, vertices=8)


def _moss_tuft(par, loc, s=1., n=60, seed=1, dry=False):
    E = K.empty("tft", loc, par)
    E.scale = (s,) * 3
    r = random.Random(seed)
    ball(GREEN(2), E, (0, 0, .02), (.16, .13, .06))
    for i in range(n):
        a, q = r.uniform(0, 6.28), .13 * math.sqrt(r.random())
        K.prim("cone", "tft", GREEN(i), E, loc=(q * math.cos(a), q * math.sin(a), .10), rot=(-3 * q * math.sin(a), 3 * q * math.cos(a), 0), radius1=.014, radius2=.002, depth=r.uniform(.10, .18), vertices=5)
    return E


def s_act(S, T):
    """The ring: a freezer rolls in on a circus wagon pulled by a string of penguin shaped... no: by Burghi himself, drum roll; he throws the door open: a wall of cold air, frost runs up his nose, an icicle grows on it."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56)
    E, D = _fridge(None, (0, 0, 0))
    WG = K.empty("wgn", (0, 0, 0))
    hb(O.WOOD(1), WG, (0, .35, .20), (.85, .48, .05), bevel=.015)
    W_ = []
    for x in (-.6, .6):
        q = K.empty("whl", (x, -.17, .14), WG)
        ring(S0.TOM(), q, (0, 0, 0), .13, .022, (PI / 2, 0, 0))
        for i in range(3):
            hb(CREAM(), q, (0, 0, 0), (.12, .012, .012), (0, PI * i / 3, 0), bevel=0)
        W_.append(q)
    _frost(E)
    b = master()
    IC = K.prim("cone", "ici", K.pbr("o_ice", (.72, .82, .66), .05, coat=1., alpha=.75), bpy.data.objects["b_head"], loc=(0, -.33, -.14), rot=(PI, 0, 0), radius1=.035, radius2=.002, depth=.24, vertices=12)
    PF = Puffs(16, (.86, .88, .76), .30)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .4 + .6 * (u < .3), .8)
        k = ease(seg(u, .0, .38))
        x = lerp(2.6, .55, k)
        WG.location = (x, 3.65, 0)
        E.location = (x, 3.65, .26)
        for q in W_:
            q.rotation_euler = (0, x / .13, 0)
        o = ease(seg(u, .56, .68))
        D.rotation_euler = (0, 0, -2.0 * o)
        PF.put(.8 * t, (x - .1, 3.2, .5), (-1.1, -.4, .5), .34 if u > .57 else 0.)
        c = ease(seg(u, .66, .84))
        IC.scale = (c + .001,) * 3
        sh = .02 * math.sin(40 * t) * c
        bu(T, t, lt, b, lerp(1.35, -.86, k) + sh, 3.25, lerp(-.3, .45, seg(u, .35, .45)), look=(.7 * (u > .4), 0), wide=lerp(1., 1.6, o), brow=lerp(.3, 1.2, o), tilt=.05 * math.sin(3 * t) + sh, arms=(lerp(1.5, 2.6, ease(seg(u, .4, .5))) - .9 * c + 3 * sh, 1.8 - 3 * sh), blink=lt - 1.)
        dolly(u, (-.45, .05, 1.35), (.15, .35, 1.25), (.10, 4.0, 1.15), (-.05, 4.0, 1.15), 29, (-.04, .04))
        return {}
    return anim


def s_plant(S, T):
    """A sea of ice under a low amber sun, a ship far off; a scientist in a coral parka picks a tuft of moss from a rock with tweezers; Ziad opens the freezer that stands in the middle of the ice."""
    P.air("cold46", 1.25)
    n = 70
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(.5, 18, n))
    im = K.pbr("o_snw", (.78, .76, .60), .7, sss=.4, bump=.5, bscale=6)
    K.mesh("snw", np.stack([X, Y, .05 * np.sin(1.3 * X) * np.cos(.9 * Y) + .30 * np.clip(Y - 7, 0, 9) ** 1.1 * (.35 + .3 * np.sin(1.1 * X + 2)) - .03], -1).reshape(-1, 3), OK.grid(n, n), im, None)
    r = random.Random(3)
    for i in range(9):
        x = r.uniform(-7, 7)
        K.prim("ico_sphere", "brg", K.pbr("o_brg", (.60, .72, .60), .25, coat=.7, sss=.4), None, loc=(x, r.uniform(8, 13), .8), subdivisions=1, radius=r.uniform(.7, 1.6), rot=(r.random() * 3, r.random() * 3, 0))
    ball(glow("o_sun", (1, .70, .18), 1.1), None, (-3.4, 22, 4.4), 1.0)
    RK = K.prim("ico_sphere", "rck", K.pbr("o_rck", (.22, .13, .07), .85, bump=.8, bscale=5), None, loc=(-.62, 3.35, .12), subdivisions=3, radius=.46)
    RK.scale = (1.2, .9, .75)
    TF = _moss_tuft(None, (0, 0, 0), 1.25, seed=2)
    _moss_tuft(None, (-.85, 3.15, .42), 1.0, seed=4)
    f = Z.folk("sailor", (0, 0, 0)) if False else None
    assert f is None
    E, D = _fridge(None, (1.15, 3.9, 0), .92)
    _frost(E, 40)
    b = master()
    z = C0.ziad()
    TW = K.empty("twz", (0, 0, 0))
    for q in (-1, 1):
        K.tube("twz", [(0, 0, .34), (q * .05, 0, .16), (q * .025, 0, 0)], .010, O.BRASS(), TW)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .30))
        g = ease(seg(u, .44, .72))
        a = Vector((-.42, 3.02, .52))
        p = a + Vector((0, 0, .55 * k))
        p = p.lerp(Vector((1.02, 3.75, 1.14)), g) + Vector((0, -.25 * math.sin(PI * g), .30 * math.sin(PI * g)))
        TF.location, TF.rotation_euler = p, (0, .3 * math.sin(3 * t) * k * (1 - g), 0)
        TW.location = p + Vector((0, 0, .16)) if u < .76 else Vector((1.0, 3.2, 1.5))
        D.rotation_euler = (0, 0, -2.1 * ease(seg(u, .20, .36)) * (1 - ease(seg(u, .82, .94))))
        z.location = (lerp(-1.02, .10, g), lerp(2.66, 2.80, g), 0)
        h = TW.location + Vector((0, -.02, .22)) - Vector(z.location)
        zi(T, t, z, (h.x, h.y, min(1.55, h.z), .1, .25), (-.28, -.28, 1.0 + .03 * math.sin(3 * t), -.1, .5), 1, yaw=.55, pitch=lerp(.14, .02, k), brows=.7, blink=lt - 1.)
        bu(T, t, lt, b, -1.55, 4.3, .5, look=(.6, 0), wide=1.2, brow=.7, tilt=.03 * math.sin(38 * t), arms=(1.0 + .05 * math.sin(40 * t), 1.0), blink=lt - 1.4)
        dolly(u, (-.65, .10, 1.10), (.25, .30, 1.30), (-.20, 3.8, .95), (.25, 3.9, 1.10), 29, (.04, -.04))
        return {}
    return anim


def s_lunch(S, T):
    """Burghi with a napkin and a sandwich at a small table before the shut freezer, looks at the wall clock, at the freezer, bites, knocks: ready?"""
    P.air("eve46", 1.15)
    ground((.40, .22, .08), (.33, .165, .055))
    hb(K.pbr("o_wlk", (.60, .36, .13), .9), None, (0, 6.2, 2.5), (6, .05, 3), bevel=0)
    for i in range(9):
        hb(K.pbr("o_wls", (.52, .29, .095), .9), None, (-4 + i, 6.14, 2.5), (.22, .02, 3), bevel=0)
    E, D = _fridge(None, (1.0, 4.0, 0), 1.0)
    CK = K.empty("clk", (-.35, 6.05, 2.25))
    cyl(O.BRASS(), CK, (0, 0, 0), .46, .06, (PI / 2, 0, 0), n=60)
    cyl(CREAM(), CK, (0, -.04, 0), .40, .02, (PI / 2, 0, 0), n=60)
    for j in range(12):
        g = 2 * PI * j / 12
        hb(INK(), CK, (.33 * math.sin(g), -.055, .33 * math.cos(g)), (.012, .004, .030), (0, g, 0), bevel=0)
    H1, H2 = K.empty("hnd", (0, -.06, 0), CK), K.empty("hnd", (0, -.065, 0), CK)
    hb(INK(), H1, (0, 0, .13), (.012, .003, .13), bevel=0)
    hb(S0.TOM(), H2, (0, 0, .15), (.007, .003, .17), bevel=0)
    cyl(O.WOOD(1), None, (-.72, 2.85, .62), .42, .04, n=60)
    cyl(O.WOOD(1), None, (-.72, 2.85, .31), .05, .62)
    cyl(CREAM(), None, (-.72, 2.85, .65), .24, .015, n=50)
    SW = K.empty("sdw", (0, 0, 0))
    bm = K.pbr("o_brd", (.62, .36, .12), .8, bump=.5, bscale=20)
    for i, (m, h, w) in enumerate(((bm, .035, .15), (GREEN(1), .012, .165), (S0.TOM(), .014, .14), (MUST(), .012, .155), (bm, .035, .15))):
        hb(m, SW, (0, 0, -.07 + .040 * i), (w, .11, h), bevel=.012)
    b = master()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        H1.rotation_euler, H2.rotation_euler = (0, .4 + .15 * u, 0), (0, 2 * PI * .5 * lt, 0)
        bite = math.sin(PI * seg(u, .16, .40))
        kn = ease(seg(u, .60, .72))
        c = Vector((-.42, 2.55, .82)).lerp(Vector((-.60, 2.86, 1.20)), bite)
        SW.location, SW.rotation_euler = c, (.1, -.2 * bite, .3)
        SW.scale = (1. if u < .32 else .72, 1, 1)
        ch = .5 + .5 * math.sin(14 * t)
        bu(T, t, lt, b, lerp(-.72, -.10, kn), lerp(3.25, 3.3, kn), lerp(.10, .65, kn), look=(lerp(-.1, .8, seg(u, .40, .48)), lerp(.5, 0, seg(u, .05, .15)) if u < .5 else 0), wide=1.1, brow=.5, tilt=.10 * kn + .03 * math.sin(3 * t), nod=.04 * ch * (.36 < u < .6), arms=(1.4, lerp(1.5 + .5 * bite, 2.05 + .22 * math.sin(20 * t) * (u > .74), kn)), blink=lt - 1.1)
        dolly(u, (-.45, .05, 1.35), (.15, .15, 1.30), (-.20, 3.8, 1.15), (.22, 3.8, 1.15), 29, (.04, -.03))
        return {}
    return anim


def s_thirty(S, T):
    """The freezer stands still; round it thirty years run by: seasons on the wall, telephones pile up from dial to smart, Ziad's hair... moustaches of passers by; calendar leaves fly like birds; frost climbs."""
    P.air("eve46", 1.15)
    ground((.40, .22, .08), (.33, .165, .055))
    hb(K.pbr("o_wlk", (.60, .36, .13), .9), None, (0, 6.2, 2.5), (6, .05, 3), bevel=0)
    E, D = _fridge(None, (.35, 4.0, 0), 1.0)
    fr = K.pbr("o_fro", (.80, .84, .70), .9, sss=.4)
    r = random.Random(4)
    FB = []
    for i in range(150):
        x = r.uniform(-.66, .66)
        zz = r.random() ** 1.6 * 2.0
        FB.append((ball(fr, E, (x, -.10, .05 + zz), 1.), zz / 2.0, r.uniform(.03, .085)))
    WN = K.empty("wdw", (-1.75, 6.1, 1.75))
    PN = [hb(glow("o_ssn%d" % i, c, .7), WN, (0, .0, 0), (.62, .01, .62), bevel=0) for i, c in enumerate(((.50, .66, .22), (.95, .66, .18), (.80, .34, .10), (.76, .78, .62)))]
    for q in (-1, 1):
        hb(O.WOOD(1), WN, (q * .65, -.04, 0), (.05, .05, .70), bevel=.01)
        hb(O.WOOD(1), WN, (0, -.04, q * .65), (.70, .05, .05), bevel=.01)
    hb(O.WOOD(1), WN, (0, -.04, 0), (.62, .03, .025), bevel=0)
    hb(O.WOOD(1), WN, (0, -.04, 0), (.025, .03, .62), bevel=0)
    TR = K.tube("wtr", [(.0, -.02, -.60), (.02, -.02, -.15), (-.03, -.02, .20)], .045, LEATHER(), WN, [1.3, 1, .6])
    CR = ball(GREEN(1), WN, (0, -.03, .20), (.30, .02, .28))
    assert TR
    LV = [(hb(CREAM(), None, (0, 0, -9), (.12, .004, .15), bevel=.003), r.uniform(0, 1), r.uniform(-.8, .8), r.uniform(2, 5)) for _ in range(30)]
    PH = []
    for i in range(6):
        Q = K.empty("pho", (0, 0, 0))
        m = (S0.TOM(), MUST(), PETR(), CREAM(), INK(), MUST())[i]
        w = (.24, .22, .10, .07, .075, .10)[i]
        h = (.12, .10, .20, .13, .15, .19)[i]
        hb(m, Q, (0, 0, h), (w, .10 if i < 2 else .04, h), bevel=.03)
        if i < 2:
            cyl(CREAM(), Q, (0, -.105, h), .085, .02, (PI / 2, 0, 0), n=30)
            K.tube("pho", [(-w, 0, 2 * h + .05), (0, 0, 2 * h + .09), (w, 0, 2 * h + .05)], .035, m, Q, [1.6, .8, 1.6])
        else:
            hb(glow("o_phs", (.98, .74, .34), .6), Q, (0, -.045, h * 1.2), (w * .75, .006, h * (.35 if i < 4 else .70)), bevel=.004)
            if i == 2:
                K.tube("pho", [(.07, 0, 2 * h), (.07, 0, 2 * h + .22)], .014, INK(), Q)
        PH.append(Q)
    z = C0.ziad()
    BD = K.empty("bea", (0, -.10, -.02), None)
    for i in range(16):
        q = (i % 8) / 7 * 2 - 1
        K.prim("cone", "bea", CREAM(), BD, loc=(.075 * q, -.01 - .02 * (1 - q * q), -.09 - .06 * (1 - q * q)), rot=(PI, 0, 0), radius1=.032, radius2=.004, depth=.17 + .10 * (1 - q * q), vertices=8)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .06, .90)
        for i, o in enumerate(PN):
            o.location.y = 0 if int(k * 16) % 4 == i else .3
            o.hide_render = int(k * 16) % 4 != i
        s = int(k * 16) % 4
        CR.scale = ((.30, .02, .28), (.33, .02, .30), (.24, .02, .22), (.03, .02, .03))[s]
        for o, f, q in FB:
            o.scale = (q * ease(seg(k, f * .8, f * .8 + .2)) + .0005,) * 3
            o.scale.y *= .4
        for i, (o, p, y, w) in enumerate(LV):
            f = (k * 5 + p) % 1
            o.location = (lerp(2.8, -2.8, f), 3.5 + y, 1.6 + .7 * math.sin(2.5 * f + 6 * p)) if .06 < u < .92 else (0, 0, -9)
            o.rotation_euler = (w * lt, .7 * w * lt, p * 6)
        for i, Q in enumerate(PH):
            f = seg(k, .10 + .14 * i, .16 + .14 * i)
            zz = (0, .32, .60, .02, .30, .62)[i]
            Q.location = (-.72 + .02 * (-1) ** i + (.0 if i < 3 else 1.98), 3.35, zz + 2.4 * (1 - ease(f))) if f > 0 else (0, 0, -9)
        z.location = (-1.35, 3.15, 0)
        zi(T, t, z, (.42, -.26, 1.18, .1, .7), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, brows=.8, blink=lt - .8)
        dolly(u, (-.45, -.10, 1.40), (.35, .15, 1.20), (-.15, 4.0, 1.15), (.10, 4.0, 1.15), 28, (.05, -.05))
        BD.location = (0, 0, -9)
        return {}
    return anim


def s_bored(S, T):
    """In the freezer: an ice cream cone with eyes, yawns, plays cards with a fish finger, looks at its watch; Burghi's face upside down in the door; the ice cream has grown a beard of icicles."""
    P.air("cold46", .95)
    hb(K.pbr("o_fnb", (.16, .34, .30), .4, coat=.4), None, (0, 5.2, 1.5), (5, .05, 3), bevel=0)
    hb(K.pbr("o_fsf", (.72, .76, .62), .25, coat=.7, bump=.2, bscale=8), None, (0, 4.2, .30), (5, 1.6, .05), bevel=.01)
    fr = K.pbr("o_fro", (.80, .84, .70), .9, sss=.4)
    r = random.Random(7)
    for i in range(60):
        x, y = r.uniform(-2.6, 2.6), r.uniform(3.4, 5.0)
        ball(fr, None, (x, y, .35), (r.uniform(.06, .24), r.uniform(.05, .18), r.uniform(.02, .10)))
    for i in range(36):
        l = r.uniform(.12, .55)
        K.prim("cone", "ici", K.pbr("o_ice", (.72, .82, .66), .05, coat=1., alpha=.75), None, loc=(r.uniform(-2.6, 2.6), r.uniform(3.9, 5.0), 2.45 - l / 2), rot=(PI, 0, 0), radius1=.05, radius2=.002, depth=l, vertices=10)
    IC = K.empty("icm", (.52, 3.6, .35))
    V.lathe("icm", [(0, .0), (.035, .02), (.24, .62), (.25, .66), (.22, .66)], K.pbr("o_wfl", (.62, .34, .10), .8, bump=1.2, bscale=26), IC, n=50)
    for c, zz, q in ((S0.TOM(), .74, .26), (CREAM(), 1.02, .22), (MUST(), 1.26, .17)):
        ball(c, IC, (0, 0, zz), (q, q, q * .86))
    ie = Eyes(IC, (0, -.215, 1.06), 1.15)
    MO = ball(K.pbr("o_mth", (.10, .025, .012), .5), IC, (0, -.225, .84), .05)
    for i in range(7):
        K.prim("cone", "ici", fr, IC, loc=(-.15 + .05 * i, -.20, .60), rot=(PI, 0, 0), radius1=.022, radius2=.002, depth=.18 + .10 * math.sin(PI * i / 6), vertices=8)
    WH = K.empty("wch", (.30, -.24, .60), IC)
    cyl(O.BRASS(), WH, (0, 0, 0), .06, .03, (PI / 2, 0, 0), n=30)
    cyl(CREAM(), WH, (0, -.02, 0), .048, .01, (PI / 2, 0, 0), n=30)
    AR = K.tube("arm", [(.20, -.08, .78), (.36, -.16, .74), (.30, -.24, .60)], .022, INK(), IC)
    FI = K.empty("ffn", (-.55, 3.7, .35))
    hb(K.pbr("o_ffn", (.78, .42, .10), .9, bump=1.5, bscale=40), FI, (0, 0, .34), (.15, .11, .33), bevel=.05)
    fe = Eyes(FI, (0, -.12, .46), .80)
    CD = []
    for i in range(5):
        c = K.empty("crd", (0, 0, 0))
        hb(CREAM(), c, (0, 0, 0), (.075, .004, .11), bevel=.003)
        hb((S0.TOM(), PETR())[i % 2], c, (0, -.006, 0), (.030, .002, .030), (0, PI / 4, 0), bevel=0)
        CD.append(c)
    assert AR
    keylight(1.2, (0, 2.6, 1.3))
    b = master(hat_=False)

    def anim(t, lt, u):
        y = math.sin(PI * seg(u, .18, .48))
        IC.rotation_euler = (0, .05 * math.sin(1.4 * t), -.05)
        IC.scale = (1, 1, 1 + .06 * y)
        MO.scale = (.030 + .035 * y, .012, .012 + .075 * y)
        q = seg(u, .52, .60)
        ie.put(look=(lerp(-.1, .6, q), lerp(-.1, -.7, q)), wide=lerp(.75, 1., q) * (1 - .6 * y), brow=lerp(-.3, .5, q), blink=lt - 1.4)
        WH.rotation_euler = (0, 0, .1 * math.sin(5 * t))
        fe.put(look=(.6, -.2), wide=.8, brow=.0, blink=lt - .8)
        for i, c in enumerate(CD):
            if i < 3:
                c.location, c.rotation_euler = (-.42 + .055 * i, 3.45 - .01 * i, .74), (0, -.35 + .3 * i, .2)
            else:
                f = ease(seg(u, .22 + .25 * (i - 3), .34 + .25 * (i - 3)))
                c.location, c.rotation_euler = Vector((-.40, 3.4, .70)).lerp(Vector((.02 + .10 * (i - 3), 3.2, .365 + .01 * i)), f) + Vector((0, 0, .3 * math.sin(PI * f))), (-1.5 * f, 0, 3 * f)
        k = ease(seg(u, .64, .80))
        bu(T, t, lt, b, lerp(-2.9, -1.35, k), 3.2, .7, z=.10, look=(.8, 0), wide=1.5, brow=1.1, tilt=.25 * k, arms=(1.8, 2.1), blink=lt - 2.2)
        dolly(u, (.45, .35, 1.25), (-.15, .15, 1.15), (.10, 3.8, 1.05), (-.10, 3.8, 1.02), 30, (-.04, .04))
        return {}
    return anim


def s_two(S, T):
    """A glass dish, a brown tuft; Ziad tips a kettle: water; two little barrels roll out, swell, eight paws each, one stretches, the other looks for its glasses."""
    P.air("moss46", 1.2)
    ground((.36, .24, .09))
    n = 80
    V.lathe("dsh", [(0, .30), (1.18, .30), (1.24, .34), (1.26, .62), (1.24, .64), (1.21, .60), (1.18, .37)], K.pbr("o_dsh", (.70, .76, .58), .05, coat=1., alpha=.12), None, n=n).location = (.42, 3.7, 0)
    cyl(O.WOOD(1), None, (.42, 3.7, .14), 1.45, .28, n=70)
    WT = cyl(DROP(), None, (.42, 3.7, .33), 1.16, .02, n=70)
    T1, T2 = _moss_tuft(None, (.52, 4.25, .32), 2.6, 80, 3), None
    dm = K.pbr("o_dmo", (.42, .27, .085), .9)
    TD = _moss_tuft(None, (.52, 4.25, .32), 2.6, 80, 3)
    for o in TD.children:
        o.data = o.data.copy()
        o.data.materials.clear()
        o.data.materials.append(dm)
    d1, d2 = Dab(), Dab(bow=False)
    GS = K.empty("gls", (0, -.235, .115), d2.H)
    for q in (-1, 1):
        ring(INK(), GS, (q * .092, 0, 0), .080, .010, (PI / 2, 0, 0))
    KT = K.empty("ktl", (0, 0, 0))
    V.lathe("ktl", [(0, -.16), (.17, -.15), (.19, -.05), (.15, .10), (.06, .16), (.02, .20), (0, .22)], S0.TOM(), KT, n=60)
    K.tube("ktl", [(.15, 0, -.05), (.27, 0, .02), (.33, 0, .14)], .030, S0.TOM(), KT, [1.3, 1, .8])
    K.tube("ktl", [(-.14, 0, .10), (-.24, 0, .16), (-.22, 0, -.06), (-.16, 0, -.08)], .018, LEATHER(), KT)
    ST = K.tube("stm", [(0, 0, 0)] * 10, .035, DROP(), None)
    z = C0.ziad()
    assert T2 is None
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        p = ease(seg(u, .06, .16)) * (1 - ease(seg(u, .44, .52)))
        z.location = (-1.02, 3.05, 0)
        c = Vector((-.52, 2.95, 1.42))
        KT.location, KT.rotation_euler = c, (0, .75 * p, 0)
        sp = c + Vector((.33 * math.cos(.75 * p) + .14 * math.sin(.75 * p), 0, .14 * math.cos(.75 * p) - .33 * math.sin(.75 * p)))
        on = .14 < u < .46
        A.pts(ST, [sp + Vector((.42 * f, .35 * f, -(sp.z - .36) * f * f)) if on else (0, 0, -9 - .01 * f) for f in np.linspace(0, 1, 10)])
        w = seg(u, .16, .50)
        WT.scale = (1, 1, 1 + 5 * w)
        gk = ease(seg(u, .34, .56))
        T1.scale, TD.scale = (2.6 * max(.001, gk),) * 3, (2.6 * max(.001, 1 - gk),) * 3
        for i, d in enumerate((d1, d2)):
            r_ = ease(seg(u, .26 + .06 * i, .44 + .06 * i))
            k = 1 - ease(seg(u, .46 + .10 * i, .72 + .10 * i))
            x = lerp(.50, (-.08, .98)[i], r_)
            d.put(t, (x, lerp(4.1, 3.35, r_), .33), (.35, -.45)[i], tun=k, walk=.3 * (k < .1), up=.75 * ease(seg(u, .80 + .04 * i, .92 + .04 * i)), look=((.3, -.4)[i], 0), wide=(.8, 1.2)[i], brow=.6, s=.62, wave=1. - i, blink=lt - 2.1 - .2 * i, jaw=.7 * (i == 0) * (u > .84))
        GS.scale = (1,) * 3 if u > .70 else (.001,) * 3
        zi(T, t, z, (.36, -.12, 1.42, .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.10, brows=.8, blink=lt - 1.1)
        dolly(u, (-.40, .05, 1.55), (.30, .45, 1.15), (.0, 3.8, .95), (.15, 3.7, .78), 29, (.05, -.04))
        return {}
    return anim


def s_morning(S, T):
    """Burghi with coffee, slippers and a pile of thirty years' newspapers to the ceiling; the two bears on pillows, hair on end; he tells them everything with his hands, the pile topples."""
    P.air("eve46", 1.2)
    ground((.42, .24, .09), (.34, .175, .06))
    hb(K.pbr("o_wlk", (.60, .36, .13), .9), None, (0, 6.4, 2.5), (6, .05, 3), bevel=0)
    hb(glow("o_mrn", (1, .74, .32), .8), None, (.2, 6.3, 2.0), (.95, .01, .75), bevel=0)
    for x in (-.8, .2, 1.2):
        hb(O.WOOD(1), None, (x, 6.25, 2.0), (.05, .05, .80), bevel=.01)
    for zz in (1.22, 2.0, 2.78):
        hb(O.WOOD(1), None, (.2, 6.25, zz), (1.05, .05, .045), bevel=.01)
    BD = K.empty("bed", (.95, 3.75, 0))
    hb(O.WOOD(0), BD, (0, 0, .22), (.80, .45, .08), bevel=.02)
    hb(CREAM(), BD, (0, 0, .36), (.76, .42, .09), bevel=.05)
    hb(PETR(), BD, (0, -.10, .43), (.77, .34, .05), bevel=.04)
    for x in (-.8, .8):
        for y in (-.4, .4):
            cyl(O.WOOD(0), BD, (x, y, .25), .04, .5)
    ds = [Dab(), Dab(bow=False)]
    for d in ds:
        for i in range(7):
            K.prim("cone", "har", LEATHER(), d.H, loc=(-.09 + .03 * i, .0, .235), rot=(0, -.6 + .2 * i, 0), radius1=.012, radius2=.001, depth=.12, vertices=6)
    r = random.Random(5)
    NP = [(hb((CREAM(), K.pbr("o_nws", (.62, .48, .24), .9))[i % 2], None, (0, 0, -9), (.26, .19, .030), bevel=.008), r.uniform(-.03, .03), r.uniform(-.25, .25), r.uniform(-1, 1), r.uniform(.2, 1.)) for i in range(34)]
    for o, *_ in NP:
        hb(INK(), o, (0, -.192 / 1, .0), (.20, .002, .010), bevel=0)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, -.08), (.07, -.08), (.085, .07), (.075, .07), (.06, -.06)], S0.TOM(), CP, n=40)
    ring(S0.TOM(), CP, (.10, 0, 0), .04, .012, (PI / 2, 0, 0))
    PF = Puffs(6, (.80, .66, .42), .12)
    b = master()
    keylight(1.2, (0, 2.8, 1.3))
    tp = .60

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        f = max(0, u - tp) * dur
        for i, (o, dx, a, vx, vz) in enumerate(NP):
            zz = .035 + .062 * i
            ln = .10 * math.sin(6 * t) * (i / 34) ** 2 * seg(u, .3, tp)
            x, y, zq, rx = -1.35 + dx + ln, 3.55, zz, 0
            if f > 0:
                h = i / 34
                g = max(0, f - .05 * (1 - h))
                x += (.9 + .8 * vz) * g * h * 1.2
                y -= .6 * abs(vx) * g * h
                zq = max(.035 + .03 * (i % 4), zz + .5 * g * vz - 3.2 * g * g)
                rx = 3 * vx * min(g, .55) if zq > .15 else 0
            o.location, o.rotation_euler = (x, y, zq), (rx, rx * .6, a)
        s = math.sin(6 * t)
        q = ease(seg(u, tp, tp + .12))
        CP.location = Vector((-.05, 2.86, 1.12 + .03 * s))
        PF.put(.6 * t, CP.location + Vector((0, 0, .10)), (0, 0, .4), .08)
        bu(T, t, lt, b, -.42, 3.2, lerp(.5, -.2, q), look=(lerp(.8, -.6, q), lerp(-.1, .3, q)), wide=lerp(1.1, 1.6, q), brow=lerp(.4, 1.2, q), tilt=.06 * s, arms=(lerp(1.7 + .5 * s, 2.6, q), 1.9 + .06 * s), blink=lt - 1.)
        for i, d in enumerate(ds):
            d.put(t, (.62 + .66 * i, 3.72, .40), -.35 + .1 * i, up=.8, look=(-.6, .1), wide=lerp(.55, 1.3, q) + .1 * i, brow=lerp(-.1, 1., q), blink=lt - .7 - .5 * i, s=.60, jaw=.9 * math.sin(PI * seg(u, .15 + .2 * i, .38 + .2 * i)))
        dolly(u, (.45, .10, 1.40), (-.10, .30, 1.20), (.05, 3.8, 1.0), (.0, 3.8, .95), 29, (.04, -.05))
        return {}
    return anim


def s_egg(S, T):
    """One golden egg with knobs on a cushion of ice under Ziad's lamp; ice runs off; a crack, two; a small paw with claws comes out, then another, waves for help."""
    P.air("cold46", 1.0)
    ground((.40, .24, .09))
    IB = K.empty("icb", (.30, 3.45, 0))
    K.prim("ico_sphere", "icb", K.pbr("o_brg", (.60, .72, .60), .25, coat=.7, sss=.4), IB, loc=(0, 0, .22), subdivisions=2, radius=.62).scale = (1.15, .9, .5)
    em = K.pbr("o_egg", (.86, .54, .14), .35, sss=.5, emit=(.9, .5, .12), es=.12)
    EG = K.empty("egg", (0, 0, .92), IB)
    TP, BO = K.empty("egt", (0, 0, 0), EG), K.empty("egb", (0, 0, 0), EG)
    nn, mm = 72, 20
    for pr, Q in ((np.linspace(.12, PI / 2, mm), TP), (np.linspace(-PI / 2, .12, mm), BO)):
        P_ = []
        for i, f in enumerate(pr):
            a = np.linspace(0, 2 * PI, nn)
            zz = .06 * (np.abs((a * 7 / PI) % 2 - 1) - .5) * (1 if (i == 0 and Q is TP) or (i == mm - 1 and Q is BO) else 0)
            P_.append(np.stack([.42 * math.cos(f) * np.cos(a), .42 * math.cos(f) * np.sin(a), .42 * math.sin(f) + zz], -1))
        K.mesh("egs", np.concatenate(P_), OK.grid(nn, mm), em, Q).modifiers.new("s", "SOLIDIFY").thickness = .025
    for j in range(60):
        zz = 1 - 2 * (j + .5) / 60
        if abs(zz - .12) < .10:
            continue
        a, q = 2.4 * j, math.sqrt(1 - zz * zz)
        ball(em, TP if zz > .12 else BO, (.43 * q * math.cos(a), .43 * q * math.sin(a), .43 * zz), .060)
    d = Dab(par=EG, kid=False)
    FR = [(ball(K.pbr("o_fro", (.80, .84, .70), .9, sss=.4), EG, (.43 * math.sin(1.3 * i) * .9, -.40 * abs(math.cos(1.3 * i)), .10 + .03 * i), 1.), i / 10) for i in range(10)]
    LA = K.empty("lan", (0, 0, 0))
    ball(glow("o_lan", (1, .72, .30), 1.5), LA, (0, 0, 0), (.07, .07, .09))
    for zz in (-.10, .10):
        cyl(O.BRASS(), LA, (0, 0, zz), .085, .02)
    l = K.light("POINT", (0, 0, 0), 22, (1, .74, .40), .12)
    l.visible_glossy = False
    z = C0.ziad()
    keylight(1.0, (0, 2.6, 1.3))

    def anim(t, lt, u):
        for o, f in FR:
            o.scale = (.09 * (1 - ease(seg(u, .05 + .3 * f, .25 + .3 * f))) + .0005,) * 3
        sh = .05 * math.sin(26 * t) * (seg(u, .28, .32) - seg(u, .36, .40) + seg(u, .46, .50) - seg(u, .56, .6))
        EG.rotation_euler = (0, sh, 0)
        k = ease(seg(u, .52, .72))
        TP.location, TP.rotation_euler = (.0, .0, .02 * seg(u, .30, .34) + .26 * k), (-.25 * k, .30 * k, 0)
        d.put(t, (0, .10, lerp(-.50, -.24, k)), 0, up=.95, look=(.2 * math.sin(3 * t), .2), wide=1.25, brow=.8, wave=1., s=.62 * (u > .48) + .001, blink=lt - 2.4)
        z.location = (-.95, 3.2, 0)
        c = Vector(z.location) + Vector((.44, -.30, 1.42))
        LA.location, l.location = c, c + Vector((.10, -.15, .05))
        zi(T, t, z, (.44, -.28, 1.54, .1, .3), (-.24, -.28, 1.0 + .1 * k, -.1, .5), 1, yaw=.50, pitch=.08, lean=.04, brows=lerp(.6, 1.1, k), blink=lt - 1.0)
        dolly(u, (.35, .35, 1.25), (-.10, .75, 1.15), (-.05, 3.5, 1.05), (.02, 3.5, 1.05), 30, (.04, -.04))
        return {}
    return anim


def s_born(S, T):
    """A birthday cake with thirty candles for a baby two minutes old, party cap; Burghi lights them, counts, they melt his moustache of cream; the baby blows: all thirty out, Burghi's hat smokes."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56)
    TB = K.empty("tbl", (.30, 3.15, 0))
    cyl(O.WOOD(1), TB, (0, 0, .30), .74, .60, n=70)
    cyl(CREAM(), TB, (0, 0, .605), .80, .03, n=70)
    for i, (r_, h, m) in enumerate(((.62, .20, CREAM()), (.44, .18, S0.TOM()), (.27, .16, MUST()))):
        z_ = (.62, .82, 1.0)[i]
        cyl(m, TB, (0, 0, z_ + h / 2), r_, h, n=70)
        for j in range(int(r_ * 40)):
            a = 2 * PI * j / int(r_ * 40)
            ball((S0.TOM(), CREAM(), CREAM())[i], TB, (r_ * math.cos(a), r_ * math.sin(a), z_ + .01), .036)
    FM = glow("o_flm2", (1, .62, .14), 1.8)
    FL = []
    for i in range(30):
        q = i % 3 if i < 24 else 2
        rr = (.54, .36, .20)[q]
        a = 2.4 * i
        zz = (.82, 1.0, 1.16)[q]
        cyl((MUST(), PETR(), S0.TOM())[i % 3], TB, (rr * math.cos(a), rr * math.sin(a), zz + .06), .012, .12, n=10)
        FL.append(ball(FM, TB, (rr * math.cos(a), rr * math.sin(a), zz + .155), 1.))
    d = Dab(kid=True, bow=False)
    PF = Puffs(16, (.60, .52, .38), .25)
    CF = [(hb((S0.TOM(), MUST(), PETR(), CREAM())[i % 4], None, (0, 0, -9), (.022, .002, .030), bevel=0), random.Random(i)) for i in range(70)]
    CQ = [(r.uniform(-2.2, 2.2), r.uniform(2.5, 4.6), r.random(), r.uniform(.5, 1.1), r.uniform(2, 6)) for _, r in CF]
    b = master()
    l = K.light("POINT", (.30, 2.7, 1.45), 14, (1, .66, .28), .3)
    l.visible_glossy = False
    keylight(1.15, (0, 2.8, 1.3))
    bl = .62

    def anim(t, lt, u):
        pu.put(t, .3 + .7 * (u > bl), .9)
        for i, o in enumerate(FL):
            on = seg(u, .04 + .012 * i, .06 + .012 * i) * (1 - seg(u, bl + .001 * i, bl + .02 + .001 * i))
            o.scale = (.020 * on + .0003, .020 * on + .0003, (.045 + .010 * math.sin(20 * t + i)) * on + .0003)
        l.data.energy = 14 * seg(u, .05, .4) * (1 - seg(u, bl, bl + .03)) + .01
        PF.put(.8 * t, (.30, 3.1, 1.2), (.1, 0, 1.), .28 if u > bl else 0.)
        for (o, _), (x, y, p, v, w) in zip(CF, CQ):
            f = (.30 * v * t + p) % 1
            o.location, o.rotation_euler = ((x + .1 * math.sin(4 * t + 6 * p), y, 3.0 - 3.0 * f) if u > bl + .02 else (0, 0, -9)), (w * t, .6 * w * t, 0)
        q = math.sin(PI * seg(u, bl - .12, bl + .10))
        d.put(t, (1.28, 3.0, .10 + .5), -.85, up=.75, look=(-.6, .1), wide=1.2, brow=.8, s=.52, jaw=1. * (abs(u - bl) < .09) + .5 * (u > .8), nod=.25 * q, blink=lt - 1.4, wave=1. * (u > .75))
        k = ease(seg(u, bl, bl + .06))
        bu(T, t, lt, b, -.78, 3.15, .45, look=(.7, lerp(-.2, .1, k)), wide=lerp(1.1, 1.5, k), brow=lerp(.5, 1.2, k), tilt=.05 * math.sin(4 * t) - .10 * k, arms=(lerp(1.5, 2.6, k), lerp(2.0 + .15 * math.sin(9 * t), 2.6, k)), blink=lt - 1.1)
        dolly(u, (-.35, .05, 1.55), (.30, .25, 1.30), (.10, 3.7, 1.15), (.10, 3.7, 1.12), 29, (-.05, .04))
        return {}
    return anim
