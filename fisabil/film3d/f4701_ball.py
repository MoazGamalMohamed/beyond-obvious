"""FILM 47, scene 1: the ball of the stars.

Lines: 0 B I am prince Burghi! and this is the great ball of the stars! | 1 Z who is she that came in? she sings! | 2 B her voice climbs... and climbs! how lovely! | 3 Z she danced 72 seconds... then she was gone! | 4 B don't go! you forgot your shoe! | 5 Z this is no shoe... this is a signal from the sky! it came in 1977! | 6 B and who is its owner, Ziad? | 7 Z nobody knows... for half a century! | 8 B I shall find the owner of this shoe... even if I go round the universe!"""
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_open)), dict(t0=w(1) - .3, f=live(s_enter)), dict(t0=w(2) - .3, f=live(s_climb)), dict(t0=w(3) - .3, f=live(s_dance)),
            dict(t0=w(4) - .3, f=live(s_gone)), dict(t0=w(5) - .3, f=live(s_signal)), dict(t0=w(6) - .3, f=live(s_who)), dict(t0=w(7) - .3, f=live(s_years)),
            dict(t0=w(8) - .3, f=live(s_vow))]


def s_open(S, T):
    """The doors of the ballroom: two star footmen pull a coral curtain open; Burghi slides down the banister of the lit stairs with his cape flying, stops with a pirouette, the crown keeps turning; the stars bow."""
    palace()
    gs = Guests(18)
    b = prince()
    n, m = 60, 16
    CU = [K.mesh("cur", np.zeros((n * m, 3)), OK.grid(n, m), CAPE(), None) for _ in (0, 1)]
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        o = ease(seg(u, .0, .22))
        for q, c in zip((-1, 1), CU):
            w = lerp(2.2, .42, o)
            A.put(c, np.stack([q * (2.25 - w + w * a), 1.7 + .07 * np.sin(38 * a + 1.5 * t) * (1 + o), 3.6 - 3.6 * f], -1).reshape(-1, 3))
        gs.put(t, .7 * (1 - .8 * seg(u, .5, .6)))
        k = ease(seg(u, .10, .46))
        y, zz = lerp(6.6, 3.15, k), 1.05 * (1 - seg(u, .12, .36))
        r = 2 * PI * ease(seg(u, .40, .58))
        bu(T, t, lt, b, lerp(1.0, -.25, k), y, .15 + r, z=zz, look=(0, .1), wide=1.2, brow=.7, tilt=.10 * math.sin(6 * t) * (1 - k), arms=(lerp(2.4, 1.5, seg(u, .6, .68)), 2.3 + .15 * math.sin(4 * t)), blink=lt - 3.1)
        dolly(u, (.25, -1.3, 1.30), (-.10, .25, 1.42), (.0, 4.2, 1.30), (-.10, 3.8, 1.25), 27, (-.04, .02))
        return {}
    return anim


def s_enter(S, T):
    """The top of the stairs: the dark window, and in it a light the size of a candle; it becomes a gown, a round head without a face; she comes down one step, two, every step rings; all the guests turn round."""
    palace(.85)
    gs = Guests(16, 5)
    ld = Lady()
    z = B0.ziad((-1.25, 3.0, 0))
    ST = [ball(glow("b_nt%d" % i, (1, .70, .24), 2.2), None, (0, 0, -9), .02) for i in range(12)]
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .15, look=(.01, .4), wide=1.5)
        k = ease(seg(u, .0, .35))
        n = 5.2 * seg(u, .25, 1.)
        i, f = int(n), ease(n % 1)
        y, zz = 7.95 - .34 * (i + f), 1.36 - .15 * (i + f)
        ld.put(t, (.35, y, zz + .06 * math.sin(PI * f)), .95 * k + .001, k, turn=.25 * math.sin(1.4 * t), arms=.4)
        for j, o in enumerate(ST):
            q = (t * .9 + j / 12) % 1
            a = 2 * PI * j / 12
            o.location = (.35 + (.3 + .8 * q) * math.cos(a), y - .1 + .3 * math.sin(a), zz + .10 + .25 * q)
            o.scale = (.020 * (1 - q) * k + .0003,) * 3
        zi(T, t, z, (.34, -.30, 1.15, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.2, .75, ease(seg(u, .1, .3))), pitch=-.10, brows=1.1, blink=lt - 2.)
        dolly(u, (-.55, .0, 1.25), (-.15, .75, 1.55), (-.05, 5.2, 1.35), (.12, 5.6, 1.42), 27, (.03, -.03))
        return {}
    return anim


def s_climb(S, T):
    """She sings: rings of gold go out of her to all sides, higher and higher; the lamps of the garland jump one by one; Burghi floats off his wheel with the tone, his crown over his eyes."""
    palace(.95, garland=False)
    gs = Guests(16, 7)
    ld = Lady()
    b = prince()
    gm = glow("b_rng", (1, .66, .24), 1.6)
    RG = [ring(gm, None, (0, 0, -9), 1., .012, (0, 0, 0)) for _ in range(7)]
    LM = [(ball(glow("b_lmp", (1, .72, .30), 1.5), None, (0, 0, -9), .05), i) for i in range(25)]
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .9)
        ld.put(t, (.55, 4.4, .02 + .25 * u), 1.05, 1., turn=.8 * t, arms=.6 + .5 * u)
        for i, o in enumerate(RG):
            f = (.55 * t + i / 7) % 1
            o.location, o.scale = (.55, 4.4, .75 + 1.9 * f * (.5 + .7 * u)), (.25 + 1.3 * f, .25 + 1.3 * f, 1. * (1 - f) + .02)
        for o, i in LM:
            q = i / 24
            hop = max(0, math.sin(7 * t - .55 * i)) ** 4
            o.location = (-3.2 + 6.4 * q, 4.7, 3.0 + 1.0 * (2 * q - 1) ** 2 + .22 * hop)
            o.scale = (.042 + .035 * hop,) * 3
        k = ease(u)
        bu(T, t, lt, b, -.80, 3.05, .55, z=.42 * k + .03 * math.sin(3 * t), look=(.65, .1 + .2 * k), wide=1.45, brow=1.0, tilt=.12 * math.sin(2 * t), arms=(2.1 + .4 * k, 2.3 + .3 * k), blink=lt - 2.4)
        dolly(u, (.30, -.10, 1.10), (-.30, .10, 1.55), (.0, 3.9, 1.15), (.0, 3.9, 1.50), 27, (.05, -.05))
        return {}
    return anim


def s_dance(S, T):
    """The dance from above: she turns across the lozenges, sparks draw her way; a great clock over the window runs 72 strokes; at the last she thins to a thread of light and goes out; Ziad's hand is left in the air."""
    palace(.95)
    gs = Guests(18, 9)
    ld = Lady(90)
    z = B0.ziad((1.35, 3.1, 0))
    CK = K.empty("clk", (0, 5.2, 2.75))
    cyl(CREAM(), CK, (0, 0, 0), .52, .05, (PI / 2, 0, 0), n=90)
    ring(GILD(), CK, (0, -.02, 0), .54, .045, (PI / 2, 0, 0))
    TI = [(hb(INK(), CK, (.45 * math.sin(2 * PI * i / 36), -.032, .45 * math.cos(2 * PI * i / 36)), (.006, .004, .026), (0, 2 * PI * i / 36, 0), bevel=0)) for i in range(36)]
    assert TI
    HA = K.empty("clh", (0, -.045, 0), CK)
    hb(S0.TOM(), HA, (0, 0, .18), (.014, .006, .20), bevel=.003)
    ball(GILD(), CK, (0, -.05, 0), .035)
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .8)
        HA.rotation_euler = (0, 2 * PI * seg(u, .0, .72), 0)
        a = 5.2 * u
        k = 1 - ease(seg(u, .70, .84))
        ld.put(t, (.95 * math.sin(a) - .15, 3.9 + .55 * math.cos(a), .02 + .5 * (1 - k)), 1.05, max(.0, k), turn=2.4 * t, arms=.7)
        g = ease(seg(u, .72, .84))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.32, -.52, g), -.34, lerp(1.10, 1.28, g), -.1, .1), 1, yaw=lerp(-.55, -.35, g), brows=lerp(.8, 1.4, g), blink=lt - 1.3)
        dolly(u, (.0, .15, 3.05), (.05, -.75, 1.75), (.0, 4.2, .85), (.05, 4.4, 1.35), 26, (.10, -.02))
        return {}
    return anim


def s_gone(S, T):
    """Burghi runs up the empty stairs after the last spark, trips over his cape; on the red carpet of the fifth step stands a shoe of golden glass; he looks up, looks at it; its pipes light one by one."""
    palace()
    gs = Guests(12, 11)
    b = prince()
    sh = Shoe()
    SP = [(ball(glow("b_spk", (1, .76, .36), 2.2), None, (0, 0, -9), .012), i) for i in range(26)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .1, wide=1.4)
        for o, i in SP:
            f = (.5 * t + i / 26) % 1
            o.location, o.scale = (.5 * math.sin(7 * f + i), 6.2 + 1.8 * f, 1.4 + 2.2 * f), (.016 * (1 - f) * (1 - seg(u, .3, .5)) + .0003,) * 3
        sh.put((.42, 5.0, .165), (0, 0, .55), 1.9, six(t, T.w(4) + 1.2, .30))
        k = ease(seg(u, .0, .28))
        d = ease(seg(u, .30, .42))
        bu(T, t, lt, b, lerp(-1.6, -.42, k), lerp(3.2, 4.25, k), lerp(-.9, .75, d) if k < 1 or d > 0 else -.9, z=.10 * abs(math.sin(9 * t)) * (1 - k), look=(.6, lerp(.6, -.75, d)), wide=1.5, brow=1.1, tilt=lerp(-.12, .16, d), nod=.14 * d, arms=(lerp(2.6, 1.6, d), lerp(2.6, 2.0, d)), blink=lt - 2.9)
        dolly(u, (.35, 1.0, 1.50), (.35, 2.05, 1.05), (.0, 5.2, 1.15), (.12, 4.9, .72), 27, (-.05, .04))
        return {}
    return anim


def s_signal(S, T):
    """Close: the shoe on the cushion in Ziad's hands; behind it the sky opens: a wave of gold runs in from the stars through the window, swells and shrinks as wide as the six pipes are high, and slips into the shoe."""
    palace(.95)
    sh, cu = Shoe(), cushion(None, (.0, 0, 0), 1.15)
    z = B0.ziad((.0, 3.45, 0))
    WV = K.mesh("wav", np.zeros((400, 3)), OK.grid(200, 2), glow("b_wv", (1, .64, .20), 1.5), None)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = np.linspace(0, 1, 200)
        am = .05 + .42 * np.exp(-((q - .5 - .25 * math.sin(.9 * t)) / .16) ** 2)
        x = np.array([lerp(-1.6, .32, f) for f in q])
        y = 8.2 - 5.45 * q
        zz = 3.4 - 2.15 * q ** .8 + am * np.sin(52 * q - 9 * t) * (1 - q ** 6)
        w = .018 * (seg(u, .06, .2)) + .0003
        A.put(WV, np.concatenate([np.stack([x, y, zz - w], -1), np.stack([x, y, zz + w], -1)]))
        h = .02 * math.sin(2 * t)
        cu.location = (.06, 2.98, 1.02 + h)
        sh.put((.06, 2.98, 1.145 + h), (0, 0, -.95), 1.25, (2.2 * t) % 7)
        zi(T, t, z, (.30, -.42, 1.00 + h, .2, .2), (-.20, -.42, 1.00 + h, -.2, .2), 1, yaw=.12 * math.sin(.9 * t), pitch=lerp(.18, -.02, seg(u, .3, .5)), brows=.9, blink=lt - 1.4)
        dolly(u, (-.35, 1.0, 1.45), (.35, .85, 1.35), (.0, 3.4, 1.22), (.0, 3.5, 1.28), 28, (.04, -.03))
        return {}
    return anim


def s_who(S, T):
    """Burghi holds the shoe under his own face like a telephone, listens, shakes it, looks in with one eye: an eye of light looks back; he hides behind Ziad's arm; the guests all lift one foot out of their gowns."""
    palace()
    gs = Guests(16, 13)
    b = prince()
    sh = Shoe()
    z = B0.ziad((1.0, 3.35, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .4, wide=1.3)
        k = seg(u, .28, .36) * (1 - seg(u, .52, .58))
        j = .05 * math.sin(26 * t) * k
        g = ease(seg(u, .56, .66))
        bu(T, t, lt, b, lerp(-.55, -.25, g), 3.05, lerp(.15, .55, g), look=(lerp(.35, .75, g), lerp(-.4, .1, g)), wide=lerp(1.0, 1.5, g), brow=lerp(.4, 1.3, g), tilt=.16 * (1 - g) + j, arms=(1.9, 2.15 + j), blink=lt - 1.6)
        sh.put((lerp(-.10, .18, g) + j, 2.72, 1.12 + .03 * math.sin(3 * t)), (.25, 0, lerp(-1.3, -.8, g)), 1.05, 5 * abs(math.sin(2 * t)))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.28, -.34, g), -.30, lerp(.95, 1.12, g), -.1, .2), 1, yaw=-.50, tilt=.05, brows=.7, blink=lt - .8)
        dolly(u, (.30, .15, 1.25), (-.10, .45, 1.40), (.12, 3.4, 1.20), (.12, 3.4, 1.22), 27, (-.03, .04))
        return {}
    return anim


def s_years(S, T):
    """The same hall while fifty years go over it: day and night cross the floor, the guests' hats change, spider threads, dust on the steps; the shoe under a glass bell in the middle never dims; Ziad walks round it with a lamp."""
    palace(.9)
    sh = Shoe()
    cyl(MARB(2), None, (.25, 3.8, .36), .30, .72, n=60)
    ring(GILD(), None, (.25, 3.8, .72), .31, .025)
    V.lathe("bel", [(.36, 0), (.36, .34), (.25, .56), (0, .66)], GLASS(.05), None, n=80).location = (.25, 3.8, .74)
    ball(GILD(), None, (.25, 3.8, 1.43), .045)
    gs = Guests(12, 15)
    z = B0.ziad()
    LA = K.empty("lan", (0, 0, 0))
    V.lathe("lan", [(.055, 0), (.075, .02), (.065, .16), (.03, .20)], GLASS(.10), LA, n=30)
    ball(glow("b_lmp", (1, .72, .30), 1.5), LA, (0, 0, .09), (.026, .026, .045))
    for q in (0, .19):
        cyl(GILD(), LA, (0, 0, q), .075, .02)
    SL = K.light("AREA", (0, 0, 6), 0, (1, .84, .55), 1.2, (0, 4, 0))
    DU = [(ball(K.pbr("b_dst", (.70, .56, .34), 1.), None, (0, 0, -9), .008), i) for i in range(70)]
    CA = [(hb(CREAM(), None, (0, 0, -9), (.055, .002, .070), bevel=0), i) for i in range(30)]
    keylight(.9, (0, 2.8, 1.3))

    def anim(t, lt, u):
        d = (2.6 * t) % 1
        SL.location = (lerp(-4, 4, d), 3.6, 4.5)
        SL.data.energy = 260 * math.sin(PI * d)
        gs.put(4 * t, .5)
        sh.put((.25, 3.8, .74), (0, 0, .7 + .5 * t), 1.05, (1.6 * t) % 7)
        for o, i in DU:
            f = (.10 * t + i * .381) % 1
            o.location = (-1.8 + 4 * ((i * .618) % 1), 2.6 + 3 * ((i * .27) % 1), 2.6 * (1 - f))
        for o, i in CA:
            f = (.55 * t + i / 30) % 1
            o.location, o.rotation_euler = (lerp(-3, 3, f), 5.2 - 1.6 * ((i * .618) % 1), 1.6 + .8 * math.sin(3 * f + i)), (3 * t + i, 2 * t, i)
        a = lerp(-.55, .55, ease(u))
        z.location = (-.95 + .35 * u, 3.1 + .1 * math.sin(a), 0)
        zi(T, t, z, (.42, -.32, 1.12, .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.05, brows=.5, blink=lt - 1.2)
        LA.location = Vector(z.location) + Vector((.44, -.38, .90))
        dolly(u, (.55, -.05, 1.35), (-.25, .30, 1.30), (.0, 3.8, 1.12), (.0, 3.8, 1.10), 27, (.05, -.05))
        return {}
    return anim


def s_vow(S, T):
    """A golden pumpkin coach in the night before the palace: Burghi stands on its roof with the shoe on the cushion in the air, cape in the wind, the crown slips over his eyes; Ziad on the box with the reins of two very small stars."""
    P.air("nite47", 1.2)
    stars(320)
    ground((.12, .12, .05), (.085, .095, .045))
    E, WH = coach(None, (0, 0, 0), 1.25)
    hb(CAPE(), E, (.0, 0, 1.13), (.24, .20, .03), bevel=.02)
    b = prince()
    z = B0.ziad()
    sh, cu = Shoe(), cushion(None, (0, 0, 0), .85)
    H_ = [(ball(glow("b_gs%d" % i, ((1, .80, .42), (1, .60, .20))[i], .55), None, (0, 0, 0), .17), Eyes(None, (0, 0, 0), .5)) for i in (0, 1)]
    RN = [K.tube("rei", [(0, 0, 0)] * 8, .007, LEATHER(), None) for _ in (0, 1)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        r = 1.2 * math.sin(.4)
        x = lerp(.95, .35, ease(u))
        hop = .025 * abs(math.sin(7 * t))
        E.location, E.rotation_euler = (x, 4.2, hop), (0, .02 * math.sin(7 * t), .10)
        for W_ in WH:
            W_.rotation_euler = (0, -4.5 * t, 0)
        bu(T, t, lt, b, x, 4.10, .15, z=1.47 + hop, look=(.2, .3), wide=1.3, brow=.8, tilt=.05 * math.sin(3 * t), arms=(1.6, 2.75), blink=lt - 2.2)
        cu.location = (x + .50, 3.85, 2.42 + hop)
        sh.put((x + .50, 3.85, 2.51 + hop), (0, 0, -.8), .95, (2.2 * t) % 7)
        z.location = (x - .95, 4.05, .32 + hop)
        zi(T, t, z, (.20, -.42, 1.02, .1, .2), (-.26, -.42, 1.02, -.1, .2), 1, yaw=-.15, lean=.04, brows=.7, blink=lt - 1.)
        for i, (o, ey) in enumerate(H_):
            p = Vector((x - 1.95 - .22 * i, 3.75 + .45 * i, .75 + .10 * math.sin(6 * t + 2 * i)))
            o.location = p
            ey.E.location = p + Vector((-.02, -.155, .02))
            ey.put(look=(-.6, 0), wide=1.1, blink=t + i)
            h = Vector(z.location) + Vector((-.05, -.42, 1.0))
            A.pts(RN[i], [tuple(h.lerp(p, f) - Vector((0, 0, .14 * math.sin(PI * f)))) for f in np.linspace(0, 1, 8)])
        assert r
        dolly(u, (-.75, -.75, 1.0), (-.25, -.35, 1.35), (-.05, 4.2, 1.35), (-.05, 4.2, 1.52), 27, (-.06, .05))
        return {}
    return anim
