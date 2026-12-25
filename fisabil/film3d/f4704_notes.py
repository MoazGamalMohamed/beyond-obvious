"""FILM 47, scene 4: the code that is no code.

Lines: 0 B six marks! it is a password! I shall solve it! | 1 Z no Burghi! it is not speech... it is steps of loudness! | 2 B like the volume knob on the radio? | 3 Z yes! we count from one to nine... then the letters begin! | 4 B so the later the letter... the louder the sound! | 5 Z and at the top... she was stronger than the sky's whisper thirty times! | 6 B sing to us, o shoe! | 7 Z six notes... they climb a mountain... then come down! | 8 B how lovely! but... what does she say?"""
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "NPR"), (5, 5, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lock)), dict(t0=w(1) - .3, f=live(s_steps)), dict(t0=w(2) - .3, f=live(s_knob)), dict(t0=w(3) - .3, f=live(s_count)),
            dict(t0=w(4) - .3, f=live(s_letters)), dict(t0=w(5) - .3, f=live(s_whisper)), dict(t0=w(6) - .3, f=live(s_sing)), dict(t0=w(7) - .3, f=live(s_mount)),
            dict(t0=w(8) - .3, f=live(s_ask))]


def _glyphs(par=None, y=0., s=.5, gap=.62, z=.6, mat_=None):
    """The six marks as solid gold figures in a row, each on its own small foot."""
    o = []
    for i, ch in enumerate(B0.NOTE):
        E = K.empty("gly", ((i - 2.5) * gap, y, z), par)
        U.number(ch, s, mat_ or GILD(), E, (0, 0, 0), ext=.06)
        o.append(E)
    return o


def s_lock(S, T):
    """A vault door as big as a house front with six brass wheels, on each a mark; Burghi as a safe breaker, stethoscope on the door, turns with both claws; click, click... the door opens a finger wide: behind it a brick wall."""
    P.air("nite47", 1.1)
    floor47()
    hb(BRICK(), None, (0, 6.3, 2), (4, .1, 2.2), bevel=0)
    for j in range(8):
        for i in range(12):
            hb(K.pbr("b_brk%d" % ((i * 3 + j) % 3), ((.44, .15, .055), (.38, .125, .045), (.50, .19, .07))[(i * 3 + j) % 3], .9, bump=.6, bscale=12), None, (-3 + .54 * i + (.27 if j % 2 else 0), 6.18, .2 + .31 * j), (.255, .05, .145), bevel=.015)
    D_ = K.empty("vlt", (2.05, 5.6, 0))
    st_ = K.pbr("b_stl", (.34, .29, .19), .30, metal=.7, bump=.25, bscale=18)
    cyl(st_, D_, (-1.35, 0, 1.55), 1.35, .34, (PI / 2, 0, 0), n=120)
    ring(GILD(), D_, (-1.35, -.18, 1.55), 1.27, .05, (PI / 2, 0, 0))
    for i in range(16):
        a = 2 * PI * i / 16
        ball(GILD(), D_, (-1.35 + 1.10 * math.cos(a), -.19, 1.55 + 1.10 * math.sin(a)), .055)
    WH = []
    for i, ch in enumerate(B0.NOTE):
        E = K.empty("whl", (-1.35 + .50 * ((i % 3) - 1), -.22, 1.80 - .52 * (i // 3)), D_)
        cyl(CREAM(), E, (0, 0, 0), .20, .05, (PI / 2, 0, 0), n=60)
        ring(GILD(), E, (0, -.02, 0), .20, .022, (PI / 2, 0, 0))
        U.number(ch, .25, S0.TOM(), E, (0, -.032, 0), ext=.010)
        for q in range(8):
            a = 2 * PI * q / 8
            cyl(INK(), E, (.165 * math.cos(a), -.030, .165 * math.sin(a)), .010, .006, (PI / 2, 0, 0), n=12)
        WH.append(E)
    b = prince(False)
    SC = K.tube("stc", [(0, 0, 0)] * 12, .014, S0.TOM(), None)
    CP_ = cyl(O.BRASS(), None, (0, 0, 0), .055, .03, (PI / 2, 0, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .74, .84)
        D_.rotation_euler = (0, 0, .62 * ease(k))
        for i, E in enumerate(WH):
            e = seg(u, .06 + .10 * i, .15 + .10 * i)
            E.rotation_euler = (0, (1 - ease(e)) * (3.1 + i), 0)
        i = min(5, int(max(0, (u - .06) / .10)))
        g = ease(seg(u, .84, .92))
        tx = .70 + .50 * ((i % 3) - 1)
        x = lerp(lerp(-.62, -.42 + .10 * (i % 3), seg(u, .05, .12)), -.70, g)
        bu(T, t, lt, b, x, 4.35, lerp(1.35, .55, g), look=(lerp(.45, .4, g), lerp(.35 - .5 * (i // 3), .1, g)), wide=lerp(1.0, 1.7, g), brow=lerp(-.6, 1.3, g), tilt=.06 * math.sin(5 * t) * (1 - g), arms=(1.8, lerp(2.2 - .3 * (i // 3), 1.6, g)), blink=lt - 1.5)
        c = Vector((min(tx, .9), 5.33, 1.32 - .1 * (i // 3))) if k < .1 else Vector((-.2, 4.0, .7))
        CP_.location = c
        h = Vector((x + .10, 4.20, 1.18))
        A.pts(SC, [tuple(h.lerp(c, f) - Vector((0, 0, .28 * math.sin(PI * f)))) for f in np.linspace(0, 1, 12)])
        dolly(u, (-.95, 1.0, 1.25), (.10, .75, 1.45), (.45, 5.4, 1.40), (.30, 5.4, 1.38), 27, (.05, -.03))
        return {}
    return anim


def s_steps(S, T):
    """Ziad makes a staircase of the six marks: six gold blocks shoot out of the floor, low, higher, high, highest, lower, low; he runs up and down over them, every step has its tone, the top one makes his scarf fly."""
    palace(.95, False)
    HT = [.12 + .040 * q for q in B0.SIX]
    BL_ = []
    for i, ch in enumerate(B0.NOTE):
        E = K.empty("blk", (0, 0, 0))
        hb(MARB(0), E, (0, 0, -.75), (.27, .34, .75), bevel=.02)
        hb(GILD(), E, (0, 0, -.02), (.285, .355, .025), bevel=.01)
        U.number(ch, .30, S0.TOM(), E, (0, -.36, -.24), ext=.02)
        BL_.append(E)
    z = B0.ziad()
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .014, (0, 0, 0)) for _ in range(6)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        hs = []
        for i, E in enumerate(BL_):
            k = ease(seg(u, .06 + .05 * i, .16 + .05 * i))
            h = HT[i] * k + .02
            hs.append(h)
            E.location = (-1.55 + .60 * i + .05, 4.2, h)
        q = seg(u, .38, .94) * 5.999
        i, f = int(q), q % 1
        j = min(5, i + 1)
        m = ease(min(1, max(0, (f - .45) / .55)))
        x0 = -1.50 + .60 * i
        zz = lerp(hs[i], hs[j], m) + .22 * math.sin(PI * m)
        w = seg(u, .28, .38)
        z.location = (lerp(-2.15, x0 + .60 * m, w), lerp(3.9, 4.15, w), zz * w)
        for n_, o in enumerate(RG):
            e = (q - n_) / 1.1
            on = 0 < e < 1 and w >= 1
            o.location = (-1.50 + .60 * n_, 4.1, hs[n_] + .03) if on else (0, 0, -9)
            o.scale = (.3 + .9 * e, .3 + .9 * e, 1) if on else (1, 1, 1)
        zi(T, t, z, (.46, -.12, 1.30 + .06 * math.sin(7 * t), .1, .6), (-.46, -.12, 1.30 - .06 * math.sin(7 * t), -.1, .6), 1, yaw=.40, brows=.9, blink=lt - 1.3)
        dolly(u, (.40, -1.05, 1.15), (-.25, -.95, 1.45), (-.05, 4.2, 1.10), (.10, 4.2, 1.42), 25, (-.05, .05))
        return {}
    return anim


def s_knob(S, T):
    """A wooden radio as big as a wardrobe; Burghi turns its loudness knob with both arms: whisper, a small wind; talk; at the last mark his cape, crown and three stars are blown out of the picture backwards."""
    P.air("home47", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    R_ = K.empty("rad", (.85, 4.4, 0))
    hb(O.WOOD(0), R_, (0, 0, .95), (.85, .36, .85), bevel=.14)
    for q in (-1, 1):
        ball(O.WOOD(1), R_, (q * .65, -.15, .06), .10)
    cl = K.pbr("b_spk2", (.52, .34, .10), .9, bump=1.2, bscale=60)
    cyl(cl, R_, (-.02, -.36, 1.12), .46, .04, (PI / 2, 0, 0), n=90)
    ring(GILD(), R_, (-.02, -.38, 1.12), .47, .030, (PI / 2, 0, 0))
    for i in range(-3, 4):
        hb(GILD(), R_, (-.02 + .13 * i, -.40, 1.12), (.012, .010, .44 * math.sqrt(1 - (i / 3.7) ** 2)), bevel=.004)
    KN = K.empty("knb", (-.42, -.42, .42), R_)
    cyl(S0.TOM(), KN, (0, 0, 0), .16, .12, (PI / 2, 0, 0), n=60)
    hb(CREAM(), KN, (0, -.065, .10), (.016, .008, .05), bevel=.003)
    TK = [(ball(glow("b_nt%d" % (i % 6), (1, .70, .24), 2.2), R_, (-.42 + .24 * math.sin(a), -.385, .42 + .24 * math.cos(a)), .014), i) for i, a in enumerate(np.linspace(-2.2, 2.2, 12))]
    cyl(glow("b_dil", (1, .66, .28), .7), R_, (.32, -.365, .42), .20, .02, (PI / 2, 0, 0), n=60)
    b = prince()
    WD = [(K.tube("wnd", [(0, 0, 0)] * 8, .010, CREAM(), None, [.2, 1, 1, .2]), i) for i in range(12)]
    ST = [ball(glow("b_gs%d" % (i % 3), ((1, .80, .42), (1, .60, .20), (.98, .42, .12))[i], .55), None, (0, 0, -9), .13) for i in range(3)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .72))
        KN.rotation_euler = (0, lerp(-2.2, 2.2, k), 0)
        for o, i in TK:
            o.scale = ((.016 if i / 11 <= k else .007),) * 3
        v = k ** 2
        R_.scale = (1 + .02 * v * math.sin(40 * t), 1, 1 + .02 * v * math.cos(40 * t))
        for o, i in WD:
            f = (1.5 * t + i / 12) % 1
            x = lerp(.6, -2.6, f)
            y, zz = 3.5 + .4 * math.sin(5 * i), .5 + 1.4 * ((i * .381) % 1)
            A.pts(o, [(x - .6 * v * q, y - .3 * f, zz + .06 * math.sin(6 * q + 5 * t)) for q in np.linspace(0, 1, 8)] if v > .15 else [(0, 0, -9)] * 8)
        fl = seg(u, .74, .96)
        for i, o in enumerate(ST):
            o.location = (-1.4 - .2 * i - 4 * fl, 4.6 + .3 * i, .6 + .3 * i + 1.6 * fl) if u < .95 else (0, 0, -9)
        bu(T, t, lt, b, lerp(-.25, -.55, k) - 1.5 * fl ** 2, 3.45, lerp(.95, .7, k), z=.9 * fl ** 2, look=(.6, -.2 * (1 - fl)), wide=lerp(1.0, 1.7, k), brow=lerp(.2, 1.3, k), tilt=-.38 * v - .7 * fl, arms=(1.75 + .6 * fl, 1.9 + .7 * fl + .1 * math.sin(5 * t)), blink=lt - 1.2)
        dolly(u, (-.35, -.05, 1.25), (.25, -.45, 1.35), (.10, 4.0, 1.0), (-.05, 4.0, 1.12), 27, (-.04, .06))
        return {}
    return anim


def s_count(S, T):
    """Nine dancers in a row are the numbers one to nine, each one a head taller than the one before; after nine there is a wall; Ziad opens a small door in it: the letters come out in hats, still taller, up through the roof."""
    palace(1., False, stars_=True)
    mm = (S0.TOM(), MUST(), CREAM())
    LT = []
    for i, ch in enumerate(list("123456789") + list("ABCD")):
        E = K.empty("dnc", (0, 0, 0))
        s = .36 + .062 * i
        o = U.number(ch, s * 1.05, mm[i % 3] if i < 9 else GILD(), E, (0, 0, .13 + .40 * s), ext=.05)
        for q in (-1, 1):
            cyl(INK(), E, (q * .055, 0, .07), .012, .15)
            ball(LEATHER(), E, (q * .055, -.03, .015), (.03, .05, .018))
        ey = Eyes(E, (0, -.07, .13 + .52 * s), .32 + .1 * s)
        if i >= 9:
            h = K.empty("tph", (0, 0, .13 + .80 * s), E)
            tophat(h, .55)
        LT.append((E, ey, i, s))
        assert o
    DR = K.empty("dor", (1.18, 4.35, 0))
    hb(PETR(), None, (1.62, 4.72, 1.25), (.62, .05, 1.25), bevel=.02)
    ring(GILD(), None, (1.62, 4.66, 2.48), .40, .03, (PI / 2, 0, 0))
    hb(O.WOOD(0), DR, (.30, .25, .62), (.30, .025, .62), bevel=.02)
    ball(GILD(), DR, (.52, .20, .62), .03)
    z = B0.ziad((1.95, 3.35, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        op = ease(seg(u, .46, .58))
        DR.rotation_euler = (0, 0, -1.7 * op)
        for E, ey, i, s in LT:
            hop = .10 * max(0, math.sin(8 * t - .7 * i)) ** 3
            if i < 9:
                k = ease(seg(u, .04 + .04 * i, .14 + .04 * i))
                E.location = (lerp(-3.4, -1.95 + .345 * i, k), 4.6 - .05 * i, hop)
            else:
                k = ease(seg(u, .56 + .08 * (i - 9), .74 + .08 * (i - 9)))
                E.location = (lerp(1.45, 1.25 - .52 * (i - 9), k), lerp(4.9, 3.55, k), hop + (0 if k > .02 else -9))
            E.scale = (1, 1, 1)
            ey.put(look=(.4, 0), wide=1.0, blink=t + i)
        zi(T, t, z, (.24, -.26, 1.0, .1, .3), (-.44, -.12, lerp(1.0, 1.15, op), -.1, .3), 1, yaw=-.55, brows=.8, blink=lt - 1.)
        dolly(u, (-.60, -.35, 1.25), (.35, -.35, 1.45), (-.45, 4.4, .95), (.25, 4.3, 1.10), 27, (.05, -.04))
        return {}
    return anim


def s_letters(S, T):
    """Burghi has understood: he walks along a shelf of 26 trumpets, each larger, plays every one: small peeps, then deeper, louder; at the last, tall as a chimney, he takes a run, blows in at the wrong end, comes out of the bell."""
    P.air("home47", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    TP = []
    for i in range(9):
        s = .22 + .17 * i
        E = K.empty("tpt", (-1.95 + .22 * i + .032 * i * i, 4.6, .0))
        o = V.lathe("tpt", [(.03, 0), (.035, .5), (.06, .85), (.12, 1.05), (.26, 1.22), (.27, 1.23), (.24, 1.21), (.10, 1.02), (.02, .8)], GILD(), E, n=50)
        o.scale = (s, s, s)
        ring(S0.TOM(), E, (0, 0, .5 * s), .055 * s, .02 * s)
        cyl(O.WOOD(0), E, (0, 0, .03), .10 + .07 * s, .06, n=40)
        TP.append((E, s, i))
    NT = [(K.empty("nte", (0, 0, -9)), i) for i in range(12)]
    for E, i in NT:
        ball(glow("b_nt%d" % (i % 6), (1, .70, .24), 2.2), E, (0, 0, 0), (.045, .02, .034), (0, .4, 0))
        cyl(INK(), E, (.036, 0, .075), .006, .15)
    b = prince()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = seg(u, .04, .62) * 8
        i = int(q)
        for E, s, j in TP:
            a = math.exp(-((q - j) / .5) ** 2) if u < .64 else (1. if j == 8 and u > .72 else 0)
            E.scale = (1 + .08 * a * math.sin(30 * t), 1 + .08 * a * math.sin(30 * t), 1 + .10 * a)
        x8 = TP[8][0].location.x
        s8 = TP[8][1]
        for E, j in NT:
            f = (.9 * t + j / 12) % 1
            k = min(i, 8) if u < .66 else 8
            on = u < .64 or u > .74
            xx = TP[k][0].location.x
            E.location = (xx + .5 * math.sin(4 * j) * f, 4.5 - .3 * f, 1.25 * TP[k][1] + .9 * f) if on else (0, 0, -9)
            E.scale = (.6 + .18 * k,) * 3
        k = seg(u, .66, .74)
        p = ease(seg(u, .76, .84))
        x = lerp(lerp(-1.95, TP[7][0].location.x, q / 8) - .10, x8, ease(k))
        if u < .75:
            bu(T, t, lt, b, x, 3.72, .1, z=.0, look=(.2, .1), wide=1.2, brow=.7, tilt=.08 * math.sin(8 * t), arms=(1.9, 2.3 + .2 * math.sin(8 * t)), blink=lt - 2.)
        else:
            bu(T, t, lt, b, x8, 4.55, .1, z=lerp(.3, 1.30 * s8, p), look=(0, 0), wide=1.7, brow=1.2, tilt=.14 * math.sin(9 * t), arms=(2.6, 2.6), blink=9.)
        dolly(u, (-.95, -.05, 1.05), (.55, -.85, 1.70), (-.75, 4.3, .85), (.30, 4.5, 1.40), 27, (-.05, .05))
        return {}
    return anim


def s_whisper(S, T):
    """Thirty: in a dark field thirty small bells hang on thirty reeds, that is the sky's whisper, one of them rings; then the lady of light comes and all thirty ring at once, stacked up into one tower of sound; Ziad holds on to his scarf."""
    P.air("nite47", 1.1)
    stars(300, 41)
    ground((.12, .14, .055), (.085, .105, .045))
    BE = []
    r = random.Random(9)
    for i in range(30):
        E = K.empty("bll", (0, 0, 0))
        V.lathe("bll", [(.0, .12), (.03, .115), (.045, .05), (.075, 0), (.068, 0), (.035, .05), (0, .10)], GILD(), E, n=36)
        ball(S0.TOM(), E, (0, 0, -.01), .016)
        BE.append((E, r.uniform(-2.2, 2.6), r.uniform(3.8, 6.2), r.uniform(.45, .95), i))
        x, y, h, _ = BE[-1][1:]
        K.tube("red", [(x + .10, y, 0), (x + .09, y, h * .8), (x + .04, y, h + .18), (x, y, h + .13)], .009, GREEN(i), None)
    ld = Lady(80)
    z = B0.ziad((-1.25, 3.0, 0))
    TW = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .010, (0, 0, 0)) for i in range(30)]
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .50))
        for E, x, y, h, i in BE:
            a = .55 * math.sin(22 * t + i) * (k if i else max(k, .8))
            E.location, E.rotation_euler = (x, y, h), (0, a, 0)
        ld.put(t, (.75, 4.9, .02), 1.10, k, turn=1.5 * t, arms=.8 * k)
        for i, o in enumerate(TW):
            on = k * 30 > i
            o.location = (.75, 4.9, 1.42 + .045 * i + .008 * math.sin(9 * t + i)) if on else (0, 0, -9)
            s = .20 + .013 * i + .04 * math.sin(7 * t + .5 * i)
            o.scale = (s, s, 1)
        zi(T, t, z, (lerp(.30, .22, k), -.32, lerp(1.0, 1.38, k), .1, .2), (-.24, -.28, lerp(1.0, 1.28, k), -.1, .2), 1, yaw=.5, tilt=-.08 * k, lean=-.05 * k, pitch=-.08 * k, brows=lerp(.5, 1.4, k), blink=lt - 1.9)
        dolly(u, (.35, -.10, .95), (-.15, -.75, 1.55), (.05, 4.4, .85), (.10, 4.5, 1.35), 27, (.04, -.05))
        return {}
    return anim


def s_sing(S, T):
    """The shoe on a piano stool in the light, very small; Burghi as a conductor in front of it with a baton, the whole orchestra of stars behind holds its breath; he gives the sign; it sings; he melts, slides down the desk, sighs."""
    palace(.9)
    gs = Guests(18, 21)
    sh = Shoe()
    cyl(CAPE(), None, (.55, 3.6, .60), .26, .10, n=60)
    cyl(GILD(), None, (.55, 3.6, .30), .05, .60)
    cyl(GILD(), None, (.55, 3.6, .03), .24, .05, n=50)
    DS_ = K.empty("dsk", (-.45, 3.0, 0))
    cyl(GILD(), DS_, (0, 0, .42), .022, .84)
    hb(O.WOOD(0), DS_, (0, 0, .92), (.24, .02, .15), (-.5, 0, 0), bevel=.01)
    b = prince()
    BA = K.empty("btn", (0, 0, 0))
    cyl(CREAM(), BA, (0, 0, .16), .008, .36)
    ball(S0.TOM(), BA, (0, 0, -.02), .022)
    SL = spot(None, (.55, 3.6, .0), .55, .030)
    assert SL or True
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        s = six(t, T.w(6) + .9, .28)
        gs.put(t, .7 if s > -1 else 0., look=(.01, -.2), wide=1.3)
        sh.put((.55, 3.6, .655 + .03 * (s > -1) * abs(math.sin(9 * t))), (0, 0, .5), 1.35, s)
        m = ease(seg(u, .66, .95))
        c = math.sin(5.5 * t)
        g = seg(u, .22, .30) * (1 - m)
        bu(T, t, lt, b, lerp(-1.02, -.92, m), 3.15, lerp(.85, .6, m), z=-.32 * m, look=(.7, -.1), wide=lerp(1.2, .55, m), brow=lerp(.6, .9, m), tilt=lerp(.05 * c, .32, m), arms=(lerp(1.7 + .3 * c * g, 1.2, m), lerp(2.2 - .3 * c * g, 1.4, m)), blink=lt - 2.6)
        BA.location, BA.rotation_euler = (-.60 + .06 * c * g, 2.80, lerp(1.10, .70, m) + .06 * abs(c) * g), (.2, .4 + .5 * c * g, 0)
        dolly(u, (-.55, -.10, 1.30), (.25, .75, 1.15), (-.05, 3.8, 1.02), (.18, 3.7, .92), 27, (.05, -.04))
        return {}
    return anim


def s_mount(S, T):
    """The six notes as a landscape: six hills one behind another at dawn, low, higher, highest; a golden ball hops from top to top, each hill rings and grows flowers of light; Ziad hops along on the ridge in front, slides down the last on his seat."""
    P.air("dawn47", 1.2)
    ground((.30, .30, .075), (.17, .24, .050))
    HL = []
    hm = [K.pbr("b_hl%d" % i, c, .9, bump=.5, bscale=9, sss=.1) for i, c in enumerate(((.24, .30, .070), (.30, .30, .075), (.18, .26, .060)))]
    for i, q in enumerate(B0.SIX):
        h = .30 + .058 * q
        o = V.lathe("hll", [(0, 1), (.10, .985), (.24, .90), (.42, .66), (.62, .36), (.85, .12), (1.1, 0)], hm[i % 3], None, n=70)
        x = -2.35 + .92 * i
        o.location, o.scale = (x, 5.6 - .1 * (i % 2), -.06), (.72, .72, h)
        FL = [ball(glow("b_nt%d" % i, (1, .70, .24), 2.2), None, (0, 0, -9), .02) for _ in range(12)]
        HL.append((x, h - .06, FL))
    BA = ball(HERS(), None, (0, 0, 0), .13)
    z = B0.ziad()
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = seg(u, .08, .86) * 5.999
        i, f = int(q), q % 1
        j = min(5, i + 1)
        x, zz = lerp(HL[i][0], HL[j][0], f), lerp(HL[i][1], HL[j][1], f) + .55 * math.sin(PI * f) + .12
        BA.location = (x, 5.5, zz)
        BA.scale = (.13, .13, .13 * (1 - .3 * max(0, 1 - 8 * f)))
        for n_, (hx, hz_, FL) in enumerate(HL):
            k = min(1, max(0, (q - n_) * 1.5)) if u > .08 else 0
            for m, o in enumerate(FL):
                a = 2 * PI * m / 12
                rr = .16 + .10 * (m % 3)
                o.location = (hx + rr * math.cos(a), 5.5 + rr * math.sin(a) - .1, hz_ - 1.1 * rr * rr / .10 * .25 + .08) if k > 0 else (0, 0, -9)
                o.scale = (.026 * k + .0004,) * 3
        zx = lerp(-1.45, 1.35, ease(u))
        z.location = (zx, 3.4, .10 * abs(math.sin(5 * t)))
        a = math.sin(5 * t)
        zi(T, t, z, (.46, -.14, 1.20 + .15 * a, .1, .5), (-.46, -.14, 1.20 - .15 * a, -.1, .5), 1, yaw=.25 * a, tilt=.05 * a, brows=.9, blink=lt - 1.4)
        dolly(u, (-.50, -.70, 1.05), (.35, -.55, 1.40), (-.45, 4.8, 1.20), (.40, 4.8, 1.18), 26, (.05, -.05))
        return {}
    return anim


def s_ask(S, T):
    """Night on the palace steps: the two sit beside the shoe; Burghi turns the pages of a dictionary as thick as he is wide, back, forward, upside down; a question mark of sparks comes out of the shoe and stays hanging over them."""
    palace(.9)
    b = prince()
    z = B0.ziad()
    sh = Shoe()
    BK = K.empty("dic", (-.70, 3.35, .40))
    hb(LEATHER(), BK, (0, 0, .0), (.44, .28, .02), (0, 0, 0), bevel=.01)
    for q in (-1, 1):
        hb(CREAM(), BK, (q * .21, 0, .07), (.20, .26, .06), (0, q * .10, 0), bevel=.02)
    PG = [hb(CREAM(), BK, (0, 0, 0), (.20, .25, .004), bevel=0) for _ in range(3)]
    QM = []
    for i in range(34):
        f = i / 33
        if f < .72:
            a = PI * (1.05 - 1.55 * f / .72)
            p = (-.26 * math.cos(PI - a) * -1, .62 + .26 * math.sin(a))
        elif f < .90:
            e = (f - .72) / .18
            p = (0.0 + .06 * (1 - e), .33 - .20 * e)
        else:
            p = (0, 0)
        QM.append((ball(glow("b_spk", (1, .76, .36), 2.2), None, (0, 0, -9), .02), -p[0], p[1], f))
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        fl = u > .55
        BK.rotation_euler = (.35, 0, PI * ease(seg(u, .55, .62)))
        for i, o in enumerate(PG):
            f = (1.6 * t + i / 3) % 1
            a = PI * f * (1 if not fl else -1)
            o.location, o.rotation_euler = (.20 * math.cos(a), 0, .13 + .20 * abs(math.sin(a))), (0, -a, 0)
        bu(T, t, lt, b, -.78, 3.95, .05, z=.22, look=(.3 * math.sin(3 * t) if u < .72 else .6, -.7 if u < .72 else .5), wide=lerp(1.0, 1.5, seg(u, .7, .8)), brow=.9, tilt=.10 * math.sin(2 * t), nod=.10 * (u < .72), arms=(1.7, 1.8), blink=lt - 1.1)
        sh.put((.18, 4.25, .012), (0, 0, .3), 1.35, (1.8 * t) % 7)
        z.location = (1.05, 3.9, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.34, -.34, 1.12, -.1, .2), 1, yaw=-.4, pitch=lerp(.12, -.12, seg(u, .70, .8)), brows=1., blink=lt - .9)
        for o, x, zz, f in QM:
            k = seg(u, .52 + .22 * f, .62 + .22 * f)
            o.location = (.18 + x * k + .01 * math.sin(3 * t + 9 * f), 4.25, lerp(.35, 1.45 + zz * 1.15, ease(k))) if k > 0 else (0, 0, -9)
            o.scale = (.026 + .008 * math.sin(6 * t + 11 * f),) * 3
        dolly(u, (.30, .40, 1.45), (.05, -.30, 1.40), (-.10, 4.0, .95), (.05, 4.2, 1.35), 27, (-.04, .03))
        return {}
    return anim
