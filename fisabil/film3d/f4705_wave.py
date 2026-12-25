"""FILM 47, scene 5: everybody's wave.

Lines: 0 Z the strangest thing in it: the place where she sang! | 1 B does singing have a place? | 2 Z she sang by the wave of hydrogen! the most plentiful thing in the universe! | 3 B every star has hydrogen! even my oil has hydrogen! | 4 Z that is why two scientists said: whoever wants to greet the universe will choose this wave! | 5 B like the town square! all who are lost meet there! | 6 Z and on Earth nobody may broadcast on it... so that we hear the sky! | 7 B and even so... somebody sang there! | 8 Z that is why their hearts jumped, and the search began!"""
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
    from circus import Lens, spot, moss, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    import ballkit as B0
    from ballkit import BigEar, CAPE, Cloud, Comet, GILD, Guests, HERS, Lady, MARB, Oven, Pulsar, Sat, Scrap, Shoe, coach, column, crown, cushion, floor47, foot, palace, prince, printout, six, stairs
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "NPR"), (4, 4, "NPR"), (6, 6, "NTIA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dial)), dict(t0=w(1) - .3, f=live(s_place)), dict(t0=w(2) - .3, f=live(s_hydro)), dict(t0=w(3) - .3, f=live(s_oil)),
            dict(t0=w(4) - .3, f=live(s_greet)), dict(t0=w(5) - .3, f=live(s_square)), dict(t0=w(6) - .3, f=live(s_hush)), dict(t0=w(7) - .3, f=live(s_some)),
            dict(t0=w(8) - .3, f=live(s_hearts))]


def _lamps(n=5):
    for i in range(n):
        x = -3.6 + 7.2 * i / (n - 1)
        cyl(IRON(), None, (x, 5.6, .75), .025, 1.5)
        ball(glow("b_lmp", (1, .72, .30), 1.5), None, (x, 5.6, 1.58), .085)


def s_dial(S, T):
    """A radio dial as long as a street, Ziad pushes its coral needle along like a handcart; at every mark another tiny band plays; he goes by them all; then a stretch with nothing on it, dark grass; the needle stops, one gold note stands there."""
    P.air("ball47", 1.15)
    stars(200, 5)
    ground((.36, .18, .065), (.30, .15, .05))
    dm = K.pbr("b_dlp", (.66, .44, .17), .5, emit=(1, .56, .18), es=.10)
    hb(dm, None, (0, 5.0, 1.0), (6, .05, .80), bevel=.03)
    hb(GILD(), None, (0, 4.98, 1.84), (6, .09, .05), bevel=.02)
    hb(GILD(), None, (0, 4.98, .16), (6, .09, .05), bevel=.02)
    for i in range(61):
        x = -4.5 + .15 * i
        if .55 < x < 1.75:
            continue
        hb(INK(), None, (x, 4.93, 1.55 - (.10 if i % 5 == 0 else .05)), (.010, .006, .20 if i % 5 == 0 else .10), bevel=0)
    BN = []
    for i, x in enumerate((-2.3, -1.5, -.7, .1, 2.2)):
        E = K.empty("bnd", (x, 4.62, .20))
        for q in (-1, 1):
            ball((S0.TOM(), PETR(), MUST(), BRICK(), CREAM())[i], E, (q * .13, 0, .16), (.10, .09, .16))
            Eyes(E, (q * .13, -.09, .22), .40)
            c = cyl(GILD(), E, (q * .13 + .08, -.10, .13), .022, .20, (.6, .7 * q, 0))
            assert c
        BN.append((E, i))
    ND = K.empty("ndl", (0, 4.72, 0))
    hb(S0.TOM(), ND, (0, 0, 1.05), (.030, .03, .92), bevel=.01)
    ball(GILD(), ND, (0, 0, 2.0), .07)
    cyl(INK(), ND, (0, 0, .12), .12, .06, (PI / 2, 0, 0), n=40)
    cyl(GILD(), ND, (-.14, -.12, .92), .018, .30, (0, PI / 2, 0))
    NO = K.empty("one", (1.38, 4.55, .55))
    U.number("Q", .52, GILD(), NO, (0, 0, 0), ext=.05)
    nl = K.light("POINT", (1.38, 4.0, .9), 0, (1, .70, .28), .2)
    z = B0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .66))
        x = lerp(-2.15, .95, k)
        ND.location = (x, 4.72, 0)
        z.location = (x - .52, 4.15, .015 * abs(math.sin(9 * t)))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35) if u < .72 else (.60, -.20, 1.12, .1, .3), (.02, -.36, .98, .1, .2), 1, yaw=.75, lean=.12 * (1 - seg(u, .66, .74)), brows=lerp(.4, 1.3, seg(u, .7, .78)), blink=lt - 1.7)
        for E, i in BN:
            E.location.z = .20 + .08 * abs(math.sin(9 * t + i)) * math.exp(-abs(E.location.x - x))
        g = seg(u, .66, .80)
        NO.scale, NO.rotation_euler = (.9 + .3 * g,) * 3, (0, 0, .3 * math.sin(2 * t))
        nl.data.energy = 40 * g
        dolly(u, (lerp(-1.6, .7, k), .75, 1.05), (lerp(-1.9, .55, k), .60, 1.40), (x + .05, 4.6, .98), (x + .12, 4.6, 1.02), 27, (.05, -.03))
        return {}
    return anim


def s_place(S, T):
    """Burghi carries a singing canary in a cage from room to room to find the place of song: a bathtub, a wardrobe, a cooking pot; doors on a turning stage go by behind him; in the tub it sounds best."""
    P.air("home47", 1.2)
    ground((.36, .18, .065), (.30, .15, .05))
    TB = K.empty("tbl", (0, 5.3, .0))
    cyl(O.WOOD(1), TB, (0, 0, .04), 2.0, .10, n=120)
    for i in range(3):
        a = 2 * PI * i / 3
        E = K.empty("rom", (0, 0, .09), TB)
        E.rotation_euler = (0, 0, a)
        m = (PETR(), MUST(), BRICK())[i]
        for q in (-1, 1):
            hb(m, E, (q * .75, -.95, 1.15), (.72, .03, 1.15), (0, 0, q * -.55), bevel=.01)
        if i == 0:
            ball(CREAM(), E, (0, -1.55, .30), (.58, .30, .26))
            ball(DROP(), E, (0, -1.55, .42), (.50, .25, .16))
            for q in range(12):
                ball(CREAM(), E, (.42 * math.cos(q * 2.4) * (q / 12) ** .5, -1.55 + .18 * math.sin(q * 2.4), .57), .07 + .02 * (q % 3))
        elif i == 1:
            hb(O.WOOD(0), E, (0, -1.35, .75), (.42, .20, .75), bevel=.02)
            for q in (-1, 1):
                hb(O.WOOD(1), E, (q * .20, -1.565, .75), (.185, .015, .68), bevel=.01)
                ball(GILD(), E, (q * .05, -1.60, .75), .025)
        else:
            V.lathe("pot", [(0, 0), (.42, .0), (.46, .10), (.46, .60), (.49, .62), (.45, .60), (.43, .1), (0, .05)], O.BRASS(), E, n=80).location = (0, -1.5, .0)
    b = prince()
    CG = K.empty("cag", (0, 0, 0))
    cyl(GILD(), CG, (0, 0, .01), .15, .02)
    for i in range(12):
        a = 2 * PI * i / 12
        K.tube("cgw", [(.14 * math.cos(a), .14 * math.sin(a), 0), (.14 * math.cos(a), .14 * math.sin(a), .20), (.09 * math.cos(a), .09 * math.sin(a), .29), (0, 0, .33)], .004, GILD(), CG)
    ring(GILD(), CG, (0, 0, .37), .035, .007, (PI / 2, 0, 0))
    CA = K.empty("can", (0, 0, .08), CG)
    ball(MUST(), CA, (0, 0, .04), (.055, .07, .055))
    ball(MUST(), CA, (0, -.05, .10), .042)
    K.prim("cone", "cnb", S0.TOM(), CA, loc=(0, -.10, .10), rot=(PI / 2, 0, 0), radius1=.014, radius2=.001, depth=.04, vertices=10)
    NT = [(ball(glow("b_nt%d" % (i % 6), (1, .70, .24), 2.2), None, (0, 0, -9), .03), i) for i in range(8)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = 3 * seg(u, .0, .96)
        i, f = int(min(2.999, q)), q % 1
        TB.rotation_euler = (0, 0, -2 * PI / 3 * (i + ease(seg(f, .72, 1.)) * (i < 2)) + 4 * PI / 3)
        bu(T, t, lt, b, -.62, 3.15, .55, z=.03 * abs(math.sin(6 * t)), look=(.4, -.1), wide=1.2, brow=.8, tilt=.07 * math.sin(4 * t), arms=(1.8, 2.05), blink=lt - 1.2)
        CG.location, CG.rotation_euler = (.02, 2.88, 1.0 + .03 * abs(math.sin(6 * t))), (0, .15 * math.sin(5 * t), 0)
        CA.location.z = .08 + .02 * abs(math.sin(14 * t))
        for o, j in NT:
            e = (.8 * t + j / 8) % 1
            o.location = (.04 + .12 * math.sin(5 * e + j), 2.84, 1.28 + .7 * e)
            o.scale = (.032 * (1 - e) + .001,) * 3
        dolly(u, (.45, -.55, 1.25), (-.10, -.25, 1.38), (.0, 4.0, 1.0), (-.12, 4.0, 1.02), 27, (-.05, .04))
        return {}
    return anim


def s_hydro(S, T):
    """The simplest thing there is: one gold ball, one small bead that runs around it on a ring; Ziad starts it with a finger like a top; then a second, ten, hundreds, up to the sky: all the glitter of the night is made of them."""
    P.air("nite47", 1.1)
    floor47()
    r = random.Random(6)
    big = K.empty("hyd", (.45, 4.0, 1.25))
    ball(MUST(), big, (0, 0, 0), .20)
    ring(GILD(), big, (0, 0, 0), .52, .009)
    bd = ball(S0.TOM(), big, (0, 0, 0), .065)
    MO = []
    for i in range(170):
        y = 4.8 + 9 * r.random() ** 1.4
        s = r.uniform(.05, .09) * (1 + .05 * y)
        E = K.empty("hyd", (r.uniform(-.55, .55) * y, y, .4 + r.random() * .62 * y))
        ball(MUST(), E, (0, 0, 0), s)
        ring(GILD(), E, (0, 0, 0), 2.5 * s, .10 * s)
        MO.append((E, ball(glow("b_nt%d" % (i % 6), (1, .70, .24), 2.2), E, (0, 0, 0), .32 * s), s, r.random() * 6, r.random()))
    z = B0.ziad((-.72, 3.55, 0))
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        w = 6 * seg(u, .10, .2)
        a = 5.5 * t if u > .1 else 0.
        big.rotation_euler = (.45, .12, 0)
        bd.location = (.52 * math.cos(PI + a), .52 * math.sin(PI + a), 0)
        for E, o, s, p, q in MO:
            k = ease(seg(u, .26 + .55 * q, .36 + .55 * q))
            E.scale, E.rotation_euler = (k + .001,) * 3, (.5 + .3 * math.sin(p), .2 * math.cos(p), 0)
            o.location = (2.5 * s * math.cos(4 * t + p), 2.5 * s * math.sin(4 * t + p), 0)
        g = seg(u, .28, .42)
        assert w >= 0
        zi(T, t, z, (lerp(.52, .36, g), lerp(-.02, -.30, g), lerp(1.12, 1.25, g), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.85, .55, g), pitch=lerp(0, -.16, g), brows=lerp(.5, 1.2, g), blink=lt - 1.6)
        dolly(u, (.15, 1.35, 1.35), (-.20, -.35, 1.15), (.12, 4.0, 1.20), (.05, 4.4, 1.55), 27, (.04, -.05))
        return {}
    return anim


def s_oil(S, T):
    """Burghi opens a flap on his own belly to prove it: he taps his oil into a wine glass like a waiter, holds it to the light, swirls it, sniffs, small gold beads with rings swim in it; he drinks through a straw to his own wheel."""
    P.air("home47", 1.2)
    ground((.36, .18, .065), (.30, .15, .05))
    for i in range(6):
        for j in range(3):
            cyl(O.WOOD(1), None, (-2.4 + .96 * i, 6.2, .46 + .92 * j), .44, .8, (PI / 2, 0, 0), n=60)
            for q in (-.22, .22):
                ring(IRON(), None, (-2.4 + .96 * i, 5.79, .46 + .92 * j), .40 + q * .2, .016, (PI / 2, 0, 0))
    b = prince()
    GL = K.empty("wgl", (0, 0, 0))
    V.lathe("wgl", [(0, 0), (.11, 0), (.11, .012), (.012, .02), (.012, .22), (.06, .25), (.135, .36), (.125, .52), (.118, .52), (.125, .36), (.05, .265), (0, .255)], GLASS(.09), GL, n=60)
    OL = V.lathe("oil", [(0, .262), (.05, .268), (.118, .36), (.112, .43), (0, .43)], K.pbr("b_oil", (.62, .28, .03), .08, coat=1.), GL, n=60)
    MO = []
    for i in range(6):
        E = K.empty("hyd", (0, 0, 0), GL)
        ball(CREAM(), E, (0, 0, 0), .014)
        ring(CREAM(), E, (0, 0, 0), .028, .0028, (.8, 0, 0))
        MO.append((E, i))
    ST = K.tube("jet", [(0, 0, 0)] * 8, .013, K.pbr("b_oil", (.62, .28, .03), .08, coat=1., alpha=.72), None)
    TP = K.empty("tap", (0, 0, 0))
    cyl(O.BRASS(), TP, (0, 0, 0), .022, .12, (PI / 2, 0, 0))
    hb(S0.TOM(), TP, (0, -.03, .045), (.045, .010, .010), bevel=.004)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        g = ease(seg(u, .44, .58))
        bu(T, t, lt, b, -.25, 3.30, .30, look=(.35, lerp(-.8, .2, g)), wide=lerp(.9, 1.35, g), brow=lerp(.1, .9, g), tilt=lerp(.02, .07 * math.sin(3 * t), g), nod=.05 * (1 - g), arms=(1.7, lerp(1.5, 2.25, g)), blink=lt - 1.9)
        tp = (.03, 2.88, .62)
        TP.location, TP.rotation_euler = tp, (0, 0, .30)
        w = .03 * g
        GL.location = (lerp(.06, .44, g) + w * math.cos(6 * t), lerp(2.76, 2.82, g) + w * math.sin(6 * t), lerp(.02, .92, g))
        GL.rotation_euler = (.10 * g * math.sin(6 * t), .10 * g * math.cos(6 * t), 0)
        fi = seg(u, .10, .42)
        OL.scale = (max(.02, fi ** .4), max(.02, fi ** .4), 1)
        OL.location = (0, 0, -.12 * (1 - fi) * .4)
        A.pts(ST, [(tp[0] + .03 * f, tp[1] - .06 - .06 * f, lerp(tp[2] - .02, .32, f)) for f in np.linspace(0, 1, 8)] if .10 < u < .42 else [(0, 0, -9)] * 8)
        for E, i in MO:
            a = 2.2 * t + i * 1.05
            E.location = (.065 * math.cos(a), -.06 + .04 * math.sin(a), .315 + .085 * ((i * .37 + .2 * t) % 1)) if fi >= 1 else (0, 0, -9)
        dolly(u, (-.10, .95, .85), (.35, .15, 1.30), (.02, 3.2, .62), (.02, 3.1, 1.08), 28, (.05, -.04))
        return {}
    return anim


def s_greet(S, T):
    """1959, on a park bench by night, two men in hats who both write one letter; the letter folds into a bird of paper, flies over a ladder of glowing waves; all steps are empty, it sits down on the gold one; Ziad holds the ladder."""
    P.air("nite47", 1.15)
    stars(260, 15)
    ground((.12, .14, .055), (.085, .105, .045))
    for q in (-1, 1):
        hb(IRON(), None, (-1.15 + q * .62, 4.3, .22), (.03, .22, .22), bevel=.01)
    for j in range(3):
        hb(O.WOOD(1), None, (-1.15, 4.14 + .14 * j, .46), (.75, .055, .02), bevel=.01)
        hb(O.WOOD(1), None, (-1.15, 4.50, .62 + .15 * j), (.75, .02, .055), bevel=.01)
    f1, f2 = Z.folk("mason", (0, 0, 0)), Z.folk("expert1", (0, 0, 0))
    LD = []
    for i in range(6):
        on = i == 3
        m = GILD() if on else (PETR(), BRICK(), MUST())[i % 3]
        o = K.tube("wav", [(0, 0, 0)] * 60, .026 if on else .015, m, None)
        LD.append((o, i))
    BI = K.empty("pbd", (0, 0, 0))
    v = np.array([(0, -.22, 0), (0, .16, .05), (-.24, .06, .10), (.24, .06, .10), (0, .02, -.06), (0, .26, .12)])
    PB = K.mesh("pbd", v, [(0, 1, 2), (0, 3, 1), (0, 4, 1), (1, 4, 5)], CREAM(), BI)
    z = B0.ziad((1.50, 3.35, 0))
    keylight(1.05, (0, 2.8, 1.3))
    lt3 = K.light("POINT", (.5, 4.6, 1.6), 0, (1, .70, .28), .2)
    assert PB

    def anim(t, lt, u):
        for f, x, p in ((f1, -1.50, 0.), (f2, -.80, 1.)):
            f.R.location, f.R.rotation_euler = (x, 4.15, .12), (0, 0, .25 if x < -1 else -.20)
            g = seg(u, .40, .50)
            f.pose(t, look=(.3 + .2 * g, lerp(-.6, .5, g)), wide=1.1, brow=.6, nod=lerp(.14, -.10, g), blink=lt - 1.5 - p, a=(.20, -.42, .92), b=(-.20 + .02 * math.sin(14 * t + p) * (1 - g), -.42, .94))
        for o, i in LD:
            a = .05 + .02 * (i == 3)
            A.pts(o, [(lerp(-.2, 2.1, q), 5.4, .65 + .34 * i + a * math.sin((9 + 5 * i) * q + 3 * t)) for q in np.linspace(0, 1, 60)])
        k = ease(seg(u, .36, .80))
        P0, P1, P2 = Vector((-1.15, 3.75, .95)), Vector((-.6, 4.2, 2.7)), Vector((.85, 5.3, 1.80))
        p = P0 * (1 - k) ** 2 + P1 * 2 * k * (1 - k) + P2 * k ** 2
        BI.location, BI.rotation_euler = p + Vector((0, 0, .03 * math.sin(7 * t))), (.2 * math.sin(9 * t) * (k < 1), .4 * math.sin(11 * t) * (0 < k < 1), 1.3)
        s = .3 + .7 * seg(u, .22, .36)
        BI.scale = (s, s, s)
        lt3.data.energy = 60 * seg(u, .78, .88)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.10, 1.42, -.1, .3), 1, yaw=-.6, pitch=-.10, brows=.9, blink=lt - 2.4)
        dolly(u, (-.70, .45, 1.10), (.35, -.55, 1.50), (-.75, 4.4, 1.0), (.10, 4.7, 1.35), 27, (-.05, .05))
        return {}
    return anim


def s_square(S, T):
    """A round town square at dusk with a fountain that is one gold note; from all alleys come lost ones: an astronaut with a map the wrong way round, a snail with a suitcase, a diver, a small ship on wheels; Burghi sells lemonade to them."""
    P.air("dawn47", 1.2)
    cobbles()
    for i in range(7):
        a = -1.15 + 2.3 * i / 6
        house((4.9 * math.sin(a), 4.6 + 4.6 * math.cos(a), 0), 1.05, i % 3)
    cyl(STONE(), None, (.55, 5.4, .14), .80, .28, n=90)
    cyl(DROP(), None, (.55, 5.4, .275), .70, .03, n=90)
    NO = K.empty("one", (.55, 5.4, 1.02))
    U.number("Q", 1.0, GILD(), NO, (0, 0, 0), ext=.09)
    JT = [(K.tube("jet", [(.55 + .25 * math.cos(a) * (1 + 1.4 * f), 5.4 + .25 * math.sin(a) * (1 + 1.4 * f), .3 + 1.3 * f - 1.3 * f * f) for f in np.linspace(0, 1, 9)], .013, GLASS(.5), None)) for a in np.linspace(0, 2 * PI, 9)[:-1]]
    LO = []
    for i in range(3):
        f = Z.folk(("diver", "sailor", "lady")[i], (0, 0, 0))
        mp = hb(CREAM(), None, (0, 0, 0), (.17, .004, .12), bevel=.002)
        LO.append((f, mp, i))
    SN = K.empty("snl", (0, 3.1, 0))
    ball(MUST(), SN, (0, 0, .05), (.24, .07, .05))
    ball(BRICK(), SN, (.05, 0, .19), (.15, .10, .15))
    hb(LEATHER(), SN, (.05, 0, .40), (.10, .05, .07), bevel=.01)
    for q in (-1, 1):
        K.tube("snh", [(-.20, q * .03, .07), (-.25, q * .04, .20)], .008, MUST(), SN)
        ball(INK(), SN, (-.25, q * .04, .21), .018)
    b = prince()
    hb(O.WOOD(0), None, (-1.15, 3.35, .36), (.52, .20, .36), bevel=.02)
    for i in range(4):
        V.lathe("lmg", [(0, 0), (.04, 0), (.05, .14), (.045, .14), (.035, .01)], K.pbr("b_lmo", (.86, .64, .10), .1, coat=1., alpha=.7), None, n=30).location = (-1.5 + .20 * i, 3.30, .72)
    keylight(1.2, (0, 2.8, 1.3))
    assert JT

    def anim(t, lt, u):
        NO.rotation_euler = (0, 0, .7 * math.sin(.9 * t))
        for f, mp, i in LO:
            k = ease(seg(u, .05 + .10 * i, .55 + .12 * i))
            x, y = (lerp(3.2, 1.50, k), lerp(-2.6, -.25, k), lerp(2.9, .60, k))[i], (4.5, 4.55, 3.75)[i]
            w = 1 - seg(u, .5 + .12 * i, .56 + .12 * i)
            f.R.location, f.R.rotation_euler = (x, y, .04 * w * abs(math.sin(7 * t + i))), (0, 0, (-.9, .8, -.7)[i] * w)
            f.pose(t, look=(.5 * math.sin(3 * t + i) * w, -.3 * w), wide=1.2, brow=.8, tilt=.05 * math.sin(3 * t + i), blink=lt - 1. - .5 * i, a=(.18, -.40, .78), b=(-.18, -.40, .78))
            mp.location, mp.rotation_euler = Vector((x, y, .82)) + Vector((.44 * math.sin(f.R.rotation_euler[2]), -.44 * math.cos(f.R.rotation_euler[2]), 0)), (-.4, .1 * math.sin(4 * t), f.R.rotation_euler[2])
        SN.location.x = lerp(1.25, .85, u)
        bu(T, t, lt, b, -1.15, 3.85, .25, look=(.5, 0), wide=1.2, brow=.9, tilt=.08 * math.sin(4 * t), arms=(2.0 + .3 * math.sin(4 * t), 2.35), blink=lt - 1.4)
        dolly(u, (-.35, -.35, 1.05), (.30, -.65, 1.60), (-.20, 4.4, .90), (.05, 4.4, .92), 26, (.05, -.05))
        return {}
    return anim


def s_hush(S, T):
    """A row of radio masts, bells, horns, a loud speaker van, all busy over the town; Ziad walks along before them as a watchman and puts a big knitted cap on each: one by one still; above them the sky with a million lights grows clear."""
    P.air("nite47", 1.05)
    sk = stars(420, 77)
    ground((.12, .14, .055), (.085, .105, .045))
    for i in range(7):
        house((-6.6 + 2.2 * i, 9 + (i % 2), 0), 1.0, i % 3)
    MA = []
    for i in range(5):
        x = -1.9 + .95 * i
        E = K.empty("mst", (x, 4.9, 0))
        for q in (-1, 1):
            K.tube("mst", [(q * .20, 0, 0), (q * .05, 0, 1.45)], .016, IRON(), E)
        for j in range(4):
            zz = .25 + .30 * j
            K.tube("mst", [(-.17 + .035 * j, 0, zz), (.13 - .03 * j, 0, zz + .28)], .009, IRON(), E)
        V.lathe("hrn", [(.02, 0), (.04, .12), (.15, .32), (.16, .33), (.13, .31), (.02, .1)], O.BRASS(), E, n=40).location = (0, 0, 1.45)
        CP = K.empty("cap", (0, 0, -9), E)
        c = (S0.TOM(), MUST(), PETR(), BRICK(), CREAM())[i]
        ball(c, CP, (0, 0, .06), (.20, .20, .20))
        ring(CREAM(), CP, (0, 0, -.02), .195, .038)
        ball(CREAM(), CP, (0, 0, .29), .065)
        RG = [ring(glow("b_rng", (1, .66, .24), 1.6), E, (0, 0, -9), 1., .014, (0, 0, 0)) for _ in range(3)]
        MA.append((E, CP, RG, i, x))
    z = B0.ziad()
    keylight(1.0, (0, 2.8, 1.3))
    assert sk is None or sk is not None

    def anim(t, lt, u):
        q = seg(u, .02, .84) * 5
        for E, CP, RG, i, x in MA:
            k = ease(min(1, max(0, (q - i - .35) / .4)))
            CP.location = (0, 0, lerp(2.5, 1.74, k)) if q > i + .3 else (0, 0, -9)
            CP.scale = (1, 1, 1 - .25 * math.sin(PI * min(1, max(0, (q - i - .75) * 4))))
            E.rotation_euler = (0, .03 * math.sin(20 * t + i) * (1 - k), 0)
            for j, o in enumerate(RG):
                f = (1.4 * t + j / 3 + .2 * i) % 1
                o.location = (0, 0, 1.78 + .55 * f) if k < .6 else (0, 0, -9)
                s = .10 + .30 * f
                o.scale = (s, s, 1)
        i = min(4, int(q))
        f = min(1, max(0, (q - i - .75) / .25)) if q < 5 else 0
        x = -1.9 + .95 * min(4, i + ease(f)) - .32
        w = math.sin(PI * f) if q < 5 else 0
        z.location = (x, 4.35, .05 * w)
        up = 1 - w
        g = seg(u, .86, .94)
        zi(T, t, z, (.34, -.05, lerp(1.62, 1.12, max(w, g)), .1, .3), (-.24, -.22, lerp(1.45, 1.05, max(w, g)), -.1, .3), 1, yaw=lerp(.5, .1, g), pitch=-.14 * up, brows=.7, blink=lt - 1.3)
        dolly(u, (-1.15, .05, 1.10), (.25, -.35, 1.10), (-.85, 4.8, 1.25), (.55, 4.8, 1.52), 27, (.05, -.05))
        return {}
    return anim


def s_some(S, T):
    """A long corridor of closed doors, on each a sign: a finger on lips; Burghi tiptoes with felt shoes, a candle in his claw; from under the last door light and six notes; he drops the candle, puts his eye to the keyhole: a gold eye of light."""
    P.air("nite47", 1.0)
    floor47()
    hb(CREAM(), None, (0, 6.5, 1.5), (.01, .01, .01), bevel=0)
    for q in (-1, 1):
        hb(CAPE(), None, (q * 1.75, 6.0, 1.5), (.05, 4.5, 1.6), bevel=0)
        for i in range(4):
            y = 3.9 + 1.25 * i
            hb(O.WOOD(1), None, (q * 1.68, y, .95), (.03, .40, .95), bevel=.02)
            ball(GILD(), None, (q * 1.62, y - q * .30, .92), .04)
            cyl(GILD(), None, (q * 1.63, y, 1.45), .13, .02, (0, PI / 2, 0), n=50)
            Eyes(K.empty("sgn", (q * 1.61, y, 1.47), None, ), (0, 0, 0), .35, rot=(0, 0, -q * PI / 2))
    hb(CAPE(), None, (0, 9.2, 1.5), (1.8, .05, 1.6), bevel=0)
    hb(O.WOOD(0), None, (.35, 5.6, 1.0), (.55, .05, 1.0), bevel=.03)
    hb(GILD(), None, (.35, 5.545, 1.0), (.42, .010, .82), bevel=.02)
    hb(O.WOOD(1), None, (.35, 5.53, 1.0), (.39, .010, .79), bevel=.02)
    hb(CAPE(), None, (-.95, 5.66, 1.5), (.78, .04, 1.6), bevel=0)
    hb(CAPE(), None, (1.35, 5.66, 1.5), (.47, .04, 1.6), bevel=0)
    hb(CAPE(), None, (.35, 5.66, 2.55), (.6, .04, .56), bevel=0)
    km = glow("b_key", (1, .70, .26), 2.4)
    cyl(km, None, (.10, 5.51, 1.00), .040, .012, (PI / 2, 0, 0), n=40)
    hb(km, None, (.10, 5.51, .94), (.016, .006, .055), bevel=.003)
    hb(km, None, (.35, 5.50, .012), (.50, .012, .012), bevel=.003)
    L1 = K.light("POINT", (.3, 5.2, .15), 0, (1, .66, .24), .15)
    NT = [(U.number("6EQUJ5"[i], .16, glow("b_nt%d" % i, (1, .70, .24), 2.2), None, (0, 0, -9), ext=.012), i) for i in range(6)]
    b = prince()
    CD = K.empty("cdl", (0, 0, 0))
    cyl(CREAM(), CD, (0, 0, .08), .022, .16)
    cyl(GILD(), CD, (0, 0, 0), .06, .015)
    FL = ball(glow("b_cfl", (1, .62, .18), 2.4), CD, (0, 0, .20), (.018, .018, .038))
    cl = K.light("POINT", (0, 0, 0), 14, (1, .66, .30), .08)
    keylight(.75, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .52))
        s = six(t, T.w(7) + 1.3, .28)
        on = seg(u, .30, .36)
        x, y = lerp(-.95, -.42, k), lerp(3.2, 4.65, k)
        st = abs(math.sin(4 * t)) * (1 - seg(u, .5, .54))
        bu(T, t, lt, b, x, y, lerp(.55, 1.75, ease(seg(u, .44, .62))), z=.06 * st, look=(.5, .0), wide=lerp(.8, 1.6, on), brow=lerp(-.3, 1.2, on), tilt=.07 * math.sin(4 * t) * (1 - on), nod=.05, arms=(1.8, 2.0), blink=lt - 1.)
        d = seg(u, .36, .44)
        CD.location = (x + .46, y - .30, 1.0) if d <= 0 else (lerp(-.35, -.25, d), 3.75, max(.04, 1.0 - 1.0 * d * d))
        CD.rotation_euler = (0, 1.5 * d, 0)
        FL.scale = (.018, .018, (.038 + .006 * math.sin(18 * t)) * (1 - d) + .0005)
        cl.location, cl.data.energy = Vector(CD.location) + Vector((0, -.1, .25)), 14 * (1 - d)
        L1.data.energy = 46 * on * (.8 + .2 * math.sin(9 * t))
        for o, i in NT:
            e = seg(t, T.w(7) + 1.3 + .28 * i, T.w(7) + 3.1 + .28 * i)
            o.location = (.35 + .10 * i * e - .25, 5.4 - 1.0 * e, .10 + .9 * e + .06 * B0.SIX[i] / 9 + .05 * math.sin(5 * t + i)) if 0 < e < 1 else (0, 0, -9)
        dolly(u, (.45, .15, 1.15), (.55, 2.05, 1.30), (-.15, 4.8, .95), (-.05, 5.2, 1.02), 27, (.04, -.05))
        return {}
    return anim


def s_hearts(S, T):
    """The search begins: the control room of the ear: five people in jerkins jump up from their chairs, five red paper hearts on springs burst from their chests; papers snow; Ziad rolls out a star map over all their heads, the coach waits outside."""
    P.air("home47", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    for i in range(5):
        x = -2.4 + 1.2 * i
        hb(O.WOOD(0), None, (x, 6.2, 1.0), (.55, .25, 1.0), bevel=.03)
        for j in range(4):
            cyl((GILD(), S0.TOM(), CREAM(), MUST())[(i + j) % 4], None, (x - .30 + .20 * j, 5.93, 1.45), .055, .04, (PI / 2, 0, 0), n=30)
        cyl(glow("b_dil", (1, .66, .28), .7), None, (x, 5.94, 1.05), .22, .03, (PI / 2, 0, 0), n=60)
        hb(CREAM(), None, (x, 5.93, .55), (.38, .02, .15), bevel=.01)
    FO = [(Z.folk(k, (0, 0, 0)), i) for i, k in enumerate(("clerk1", "expert1", "lady", "mason", "clerk2"))]
    hm = K.pbr("b_hrt", (.66, .055, .020), .5, coat=.5)
    HT = []
    for f, i in FO:
        E = K.empty("hrt", (0, 0, -9))
        for q in (-1, 1):
            ball(hm, E, (q * .055, 0, .04), (.085, .045, .115), (0, q * .60, 0))
        SP = K.tube("spr", [(0, 0, 0)] * 40, .007, GILD(), None)
        HT.append((E, SP))
    MP = K.empty("map", (0, 0, 0))
    hb(PETR(), MP, (0, 0, 0), (.85, .006, .42), bevel=.003)
    r = random.Random(5)
    for i in range(60):
        ball(glow("b_spk", (1, .76, .36), 2.2), MP, (r.uniform(-.8, .8), -.010, r.uniform(-.38, .38)), r.uniform(.006, .016))
    for q in (-1, 1):
        cyl(GILD(), MP, (q * .87, 0, 0), .022, .92)
    SH = [(hb(CREAM(), None, (0, 0, -9), (.12, .09, .003), bevel=0), r.uniform(-2.3, 2.3), r.uniform(3.2, 5.4), r.random()) for _ in range(34)]
    z = B0.ziad((.0, 3.05, 0))
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for (f, i), (E, SP) in zip(FO, HT):
            p = (0, .5, .2, .7, .35)[i]
            h = .28 * abs(math.sin(5.5 * t + p * 3)) * (1 - .6 * seg(u, .6, .8))
            x, y = -2.0 + 1.0 * i, 4.65 + .15 * (i % 2)
            f.R.location, f.R.rotation_euler = (x, y, h), (0, 0, -.12 * (i - 2))
            f.pose(t, look=(0, .1), wide=1.5, brow=1.2, talk=.5 + .5 * math.sin(9 * t + i), tilt=.06 * math.sin(5 * t + i), blink=lt - 1.2 - .3 * i, a=(.40, -.16, 1.45 + .1 * math.sin(9 * t + i)), b=(-.40, -.16, 1.45 - .1 * math.sin(9 * t + i)))
            k = min(1.15, 1.3 * seg(u, .06 + .05 * i, .16 + .05 * i)) + .12 * math.sin(11 * t + i)
            a, c = Vector((x, y - .16, h + .66)), Vector((x + .02, y - .20 - .42 * k, h + .66 + .04 * math.sin(11 * t)))
            E.location, E.scale = c, (.8 + .3 * abs(math.sin(5.5 * t + i)),) * 3
            A.pts(SP, [tuple(a.lerp(c, q) + Vector((.045 * math.cos(30 * q), 0, .045 * math.sin(30 * q)))) for q in np.linspace(0, 1, 40)])
        for o, x, y, p in SH:
            f = (p + .22 * t) % 1
            o.location, o.rotation_euler = (x + .2 * math.sin(4 * t + 9 * p), y, 2.5 * (1 - f)), (.7 * math.sin(3 * t + 9 * p), .6 * math.cos(3 * t + 5 * p), 9 * p)
        k = ease(seg(u, .40, .58))
        MP.location, MP.scale = (.0, 2.74, lerp(.55, .98, k) + .01 * math.sin(3 * t)), (max(.02, k) * .62, 1, .62)
        MP.rotation_euler = (-.10, 0, .03 * math.sin(2 * t))
        zi(T, t, z, (max(.10, .56 * k), -.24, lerp(.9, 1.03, k), .1, .2), (-max(.10, .56 * k), -.24, lerp(.9, 1.03, k), -.1, .2), 1, yaw=.12 * math.sin(2 * t), brows=1., blink=lt - 1.)
        dolly(u, (-.30, -.75, 1.35), (.25, -.35, 1.55), (.0, 4.2, 1.15), (.0, 4.0, 1.20), 26, (-.05, .05))
        return {}
    return anim
