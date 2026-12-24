"""FILM 46, scene 1: opening night, and the ring is empty.

Lines: 0 B ladies and gentlemen! we present the most stubborn animal in the world! | 1 Z Burghi... the ring is empty! | 2 B empty?! where did the star go?! Dabdoub! | 3 Z do not move! he stands on your wheel! | 4 B I see nobody! is he a ghost? | 5 Z no, a very small bear... half a millimetre long! | 6 B half a what?! I sold a thousand tickets! | 7 Z take the lens... and look well! | 8 B oh my! he has eight legs!"""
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
SOURCES = [(5, 5, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_open)), dict(t0=w(1) - .3, f=live(s_empty)), dict(t0=w(2) - .3, f=live(s_search)), dict(t0=w(3) - .3, f=live(s_wheel)),
            dict(t0=w(4) - .3, f=live(s_ghost)), dict(t0=w(5) - .3, f=live(s_half)), dict(t0=w(6) - .3, f=live(s_tickets)), dict(t0=w(7) - .3, f=live(s_lens)),
            dict(t0=w(8) - .3, f=live(s_eight))]


def s_open(S, T):
    """The big top is full; the follow spot wanders over the sand, finds the top of a tall hat, then all of ringmaster Burghi, who rises out of a drum and throws his arms up; bulbs flicker on."""
    P.air("tent46", 1.1)
    tent()
    pu = Public(64)
    b = master()
    sp = spot()
    cyl(S0.TOM(), None, (0, 4.4, .28), .62, .56, n=70)
    for z_ in (.03, .53):
        ring(O.BRASS(), None, (0, 4.4, z_), .625, .03)
    for i in range(14):
        a = 2 * PI * i / 14
        K.tube("drm", [(.635 * math.cos(a), 4.4 + .635 * math.sin(a), .05), (.635 * math.cos(a + .22), 4.4 + .635 * math.sin(a + .22), .51)], .012, CREAM(), None)
    keylight(1.2, (0, 3.4, 1.7))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .30))
        q = seg(u, 0, .22)
        sp.location = (2.2 * math.cos(3.4 * q * PI) * (1 - ease(q)), 4.4 - .7 * math.sin(3 * q * PI) * (1 - q), .57 * ease(seg(u, .16, .22)))
        pu.put(t, .15 + .9 * seg(u, .55, .75), .2 + .8 * seg(u, .6, .7))
        up = ease(seg(u, .42, .52))
        bu(T, t, lt, b, 0, 4.4, .10 * math.sin(1.2 * t), z=lerp(-1.0, .56, k), look=(.25 * math.sin(1.3 * t), .15), wide=1.15, brow=.8, tilt=.07 * math.sin(2.2 * t), arms=(lerp(1.1, 2.5, up) + .06 * math.sin(6 * t), lerp(1.1, 2.5, up) - .06 * math.sin(6 * t)), blink=lt - 1.9)
        dolly(u, (-.65, -2.4, 1.5), (.10, -.55, 1.75), (.0, 5.2, 1.75), (0, 5.0, 1.62), 30, (-.05, .03))
        return {}
    return anim


def s_empty(S, T):
    """The round light on the sand: nothing. A tiny podium of the size of a drum stands in it: nothing. A beetle crosses the light and bows. Ziad beside it, hands in the air."""
    P.air("tent46", 1.1)
    tent()
    pu = Public(56)
    sp = spot(None, (.45, 3.9, 0), .62)
    V.lathe("pod", [(0, .34), (.20, .34), (.21, .32), (.27, .02), (.29, 0)], S0.TOM(), None, n=60).location = (.45, 3.9, 0)
    ring(O.BRASS(), None, (.45, 3.9, .335), .20, .014)
    BT = K.empty("btl", (0, 0, 0))
    ball(PETR(), BT, (0, 0, .045), (.05, .07, .04))
    ball(INK(), BT, (0, -.075, .04), .03)
    LG = [K.tube("btl", [(0, 0, 0), (q * .05, 0, .02), (q * .085, 0, -.03)], .007, INK(), BT) for q in (-1, 1) for _ in range(3)]
    for i, o in enumerate(LG):
        o.location = (0, -.04 + .04 * (i % 3), .035)
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .05, .1)
        k = seg(u, .10, .9)
        BT.location = (lerp(1.55, .05, k), 3.25 + .1 * math.sin(4 * k), .02)
        BT.rotation_euler = (.35 * math.sin(PI * seg(u, .55, .75)), 0, -PI / 2 * .9)
        for i, o in enumerate(LG):
            o.rotation_euler.z = .5 * math.sin(18 * t + PI * (i % 2) + i)
        z.location = (-.62, 3.35, 0)
        s = ease(seg(u, .35, .55))
        zi(T, t, z, (lerp(.30, .52, s), -.28, lerp(1.0, 1.20, s), .1, .8), (lerp(-.28, -.46, s), -.26, lerp(1.0, 1.18, s), -.1, .8), 1, yaw=lerp(.45, .10, s), pitch=.06, tilt=.05 * math.sin(2 * t), brows=.9, blink=lt - 1.)
        dolly(u, (.55, -.55, 1.25), (.10, -.95, 1.50), (.20, 3.9, .75), (.02, 4.0, 1.10), 31, (.05, -.03))
        return {}
    return anim


def s_search(S, T):
    """Burghi searches: under the drum, in his own hat, under a lady's cushion, and lifts the whole sand like a carpet; what is under it: his lost sandwich."""
    P.air("tent46", 1.15)
    tent(floor=False)
    hb(K.pbr("o_grd", (.13, .080, .040), .95, bump=1., bscale=14), None, (0, 5, -.06), (10, 9, .05), bevel=0)
    pu = Public(56)
    n = 50
    CA = K.mesh("cpt", np.zeros((n * 20, 3)), OK.grid(n, 20), SAND(), None)
    CA.modifiers.new("s", "SOLIDIFY").thickness = .03
    HT = K.empty("hh", (0, 0, 0))
    tophat(HT, .95)
    SW = K.empty("sdw", (.25, 3.55, .03))
    for i, (m, h) in enumerate(((MUST(), .03), (GREEN(1), .012), (S0.TOM(), .014), (GREEN(0), .012), (MUST(), .03))):
        hb(m, SW, (0, 0, .02 + .045 * i), (.17 - .01 * (i % 2), .14, h), (0, 0, .1 * i), .012)
    BR = [ball(K.pbr("o_drm", (.60, .42, .18), .9), None, (0, 0, -9), .012) for _ in range(20)]
    b = master(False)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .3, .5)
        k = ease(seg(u, .50, .68))
        x, y = np.meshgrid(np.linspace(-2.4, 2.4, n), np.linspace(0, 1, 20))
        yy = 3.0 + 2.6 * y
        lift = k * 1.02 * np.exp(-((x + .35) / 1.1) ** 2) * (1 - y) ** 2.2
        zz = .01 + lift + .02 * np.sin(9 * x + 7 * t) * k * (1 - y)
        yy = yy + .8 * k * (1 - y) ** 2 * np.exp(-((x + .35) / 1.2) ** 2)
        A.put(CA, np.stack([x, yy, zz], -1).reshape(-1, 3))
        s = math.sin(9 * t) * (u < .45)
        bu(T, t, lt, b, lerp(.1 + .25 * math.sin(2.4 * t), -.75, ease(seg(u, .36, .50))), 3.35, lerp(.6 * math.sin(3 * t), .35, k), look=(lerp(.7 * math.sin(5 * t), .5, k), lerp(-.2, -.5, k)), wide=1.35, brow=1., tilt=.10 * s, arms=(lerp(1.8 + .5 * s, 1.9, k), lerp(1.8 - .5 * s, 1.55, k)), blink=lt - .9)
        f = seg(u, .02, .38)
        HT.location, HT.rotation_euler = (lerp(.45, .75, f), 2.95, 1.25 + .1 * math.sin(6 * t) - 1.2 * ease(seg(u, .38, .5))), (2.6 * math.sin(PI * min(1, 1.5 * f)), 5 * f, 0)
        for i, o in enumerate(BR):
            o.location = (.25 + .3 * math.cos(2.4 * i) * (i / 20) ** .5, 3.5 + .2 * math.sin(2.4 * i), .02) if k > .3 else (0, 0, -9)
        dolly(u, (-.45, .15, 1.30), (.35, .05, 1.10), (.05, 3.6, 1.05), (-.10, 3.7, .80), 31, (-.05, .05))
        return {}
    return anim


def s_wheel(S, T):
    """Close by the sand: the great wheel stops in the air above a grain; Ziad, flat on his belly, one finger up: stop! Little arrows of chalk point at one spoke; there something glitters."""
    P.air("tent46", 1.1)
    tent()
    pu = Public(40)
    WE = K.empty("whl", (.42, 3.6, .80))
    ring(INK(), WE, (0, 0, 0), .72, .115, (0, PI / 2, 0))
    for i in range(26):
        a = 2 * PI * i / 26
        hb(K.pbr("o_trd", (.035, .032, .026), .8), WE, (0, .83 * math.cos(a), .83 * math.sin(a)), (.10, .045, .022), (a - PI / 2 + PI, 0, 0), .006)
    ring(PETR(), WE, (0, 0, 0), .56, .045, (0, PI / 2, 0))
    for i in range(6):
        a = PI * i / 6
        cyl(O.BRASS(), WE, (0, 0, 0), .020, 1.10, (a, 0, 0))
    cyl(CREAM(), WE, (0, 0, 0), .10, .20, (0, PI / 2, 0))
    TW = glow("o_twk", (1, .86, .46), 2.)
    ST = [K.prim("cone", "twk", TW, None, loc=(.42, 2.72, 1.20), rot=(0, i * PI / 2, 0), radius1=.022, radius2=.001, depth=.20, vertices=6) for i in range(4)]
    AR = []
    for i, (x, zz, a) in enumerate(((-.12, 1.55, 2.2), (.95, 1.60, -2.2), (1.05, .95, -1.0))):
        E = K.empty("arw", (x, 2.75, zz))
        E.rotation_euler = (0, a, 0)
        hb(CREAM(), E, (0, 0, .10), (.018, .008, .10), bevel=.004)
        for q in (-1, 1):
            hb(CREAM(), E, (q * .045, 0, -.0 + .030), (.012, .008, .070), (0, -q * .8, 0), .004)
        AR.append((E, Vector((x, 2.75, zz))))
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.1))

    def anim(t, lt, u):
        pu.put(t, .05, .6)
        k = ease(seg(u, .06, .20))
        WE.rotation_euler = (lerp(1.6, 0, k) + .05 * math.sin(12 * t) * math.exp(-3 * lt), 0, .35)
        WE.location = (.42, 3.6, .80 + .05 * k)
        for i, o in enumerate(ST):
            q = .5 + .5 * math.sin(6 * t)
            o.location = Vector((.44, 2.74, 1.22)) + Vector((.10 * math.sin(i * PI / 2), 0, .10 * math.cos(i * PI / 2))) * (.6 + .4 * q)
            o.scale = ((.6 + .5 * q) * (u > .45) + .001,) * 3
        for i, (E, p) in enumerate(AR):
            d = (Vector((.44, 2.75, 1.22)) - p).normalized()
            E.location = p + d * (.05 * math.sin(7 * t + i))
            E.scale = (max(.001, ease(seg(u, .48 + .06 * i, .54 + .06 * i))),) * 3
        z.location = (-.80, 3.2, 0)
        s = ease(seg(u, .05, .15))
        zi(T, t, z, (lerp(.30, .46, s), -.38, lerp(1.0, 1.38, s), .0, .9), (-.40, -.34, lerp(1.0, 1.25, s) + .02 * math.sin(9 * t), -.1, .8), 1, yaw=.45, lean=.12, brows=1., blink=lt - .9)
        dolly(u, (.15, .0, 1.05), (.45, .45, 1.20), (-.05, 3.5, 1.05), (.10, 3.5, 1.12), 30, (.04, -.05))
        return {}
    return anim


def s_ghost(S, T):
    """The round lens of Burghi's fear: he bends down to his own wheel, sees nothing, hugs a tent pole; a sheet with two holes on the washing line of the circus turns out to be the elephant's handkerchief."""
    P.air("tent46", .95)
    tent(k=.7)
    pu = Public(40)
    cyl(O.WOOD(1), None, (.55, 3.7, 2.2), .075, 4.6)
    for i in range(5):
        ring(MUST(), None, (.55, 3.7, .4 + .45 * i), .082, .016)
    n, k_ = 40, 24
    CL = K.mesh("hdk", np.zeros((n * k_, 3)), OK.grid(n, k_), MUST(), None)
    CL.modifiers.new("s", "SOLIDIFY").thickness = .012
    K.tube("lin", [(-3.2, 4.8, 2.5), (-1.3, 4.7, 2.32), (.55, 3.9, 2.45)], .012, LEATHER(), None)
    PG = [hb(O.WOOD(2), None, (x, 4.68, 2.40), (.02, .03, .06), bevel=.006) for x in (-1.75, -.65)]
    HO = [ball(INK(), None, (x, 4.63, 1.85), (.075, .012, .10)) for x in (-1.38, -1.04)]
    b = master()
    keylight(1.0, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .1, .8)
        x, z_ = np.meshgrid(np.linspace(-1.80, -.60, n), np.linspace(0, 1, k_))
        yy = 4.68 + .10 * np.sin(5 * x + 3 * t) * z_ + .05 * np.sin(9 * x - 4 * t) * z_
        A.put(CL, np.stack([x + .05 * math.sin(2 * t) * z_, yy, 2.36 - 1.15 * z_ + .05 * np.cos(9 * x) * z_], -1).reshape(-1, 3))
        for q, o in zip((0, 1), HO):
            o.location.x = (-1.38, -1.04)[q] + .02 * math.sin(2 * t)
            o.location.y = 4.60 + .05 * math.sin(3 * t + 5 * o.location.x)
        k = ease(seg(u, .36, .52))
        s = .02 * math.sin(38 * t) * k
        bu(T, t, lt, b, lerp(-.25, .30, k) + s, 3.35, lerp(-.2, .55, k), look=(lerp(.0, -.8, k), lerp(-.8, .3, k)), wide=lerp(1., 1.6, k), brow=lerp(.2, 1.2, k), tilt=lerp(.05, .14, k), nod=.25 * (1 - k), arms=(lerp(1.3, 2.0, k), lerp(1.3, 1.9, k)), blink=lt - .8 if k < .5 else 9)
        dolly(u, (.45, .05, 1.25), (.10, .55, 1.55), (-.05, 3.8, 1.15), (-.25, 4.0, 1.42), 30, (.04, .04))
        return {}
    return anim


def s_half(S, T):
    """Ziad with a ruler of a man's height: between two of its smallest strokes there is a dot; next to it a grain of sand like a football; the dot waves a flag."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(40)
    RU = K.empty("rul", (.55, 3.6, .95))
    hb(MUST(), RU, (0, 0, 0), (.62, .03, 1.0), bevel=.02)
    for i in range(5):
        hb(INK(), RU, (-.20, -.034, -.80 + .40 * i), (.42, .004, .012), bevel=0)
    for i in range(4):
        for j in range(1, 4):
            hb(INK(), RU, (-.42, -.034, -.80 + .40 * i + .10 * j), (.20 if j != 2 else .28, .004, .005), bevel=0)
    GR = P.rock if False else None                                                         # noqa: F841
    sa = K.prim("ico_sphere", "grn", K.pbr("o_grs", (.72, .50, .22), .3, bump=.8, bscale=5, coat=.5), None, loc=(.98, 3.42, .52), radius=.30, subdivisions=3)
    d = Dab()
    FL = K.empty("flg", (0, 0, 0))
    cyl(O.WOOD(1), FL, (0, 0, .10), .006, .22)
    fl = K.mesh("flg", np.zeros((24, 3)), OK.grid(12, 2), S0.TOM(), FL)
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .1, .3)
        k = ease(seg(u, .42, .60))
        RU.rotation_euler = (0, .05 * math.sin(1.4 * t), -.12)
        sa.rotation_euler = (.3 * math.sin(t), .5 * t, 0)
        s = lerp(.05, .30, k)
        c = Vector((.42, 3.40, .95 + .02 * math.sin(3 * t)))
        d.put(t, (c.x, c.y, c.z - .10 * k), .35, up=1., wave=1., look=(-.3, .1), wide=1.2, blink=lt - 1.6, s=s, brow=.6)
        FL.location, FL.scale, FL.rotation_euler = c + Vector((.30 * s, -.12, .95 * s)), (s * 2.2,) * 3, (0, .5 * math.sin(8 * t), 0)
        x = np.linspace(0, .16, 12)
        A.put(fl, np.concatenate([np.stack([x, .02 * np.sin(30 * x + 9 * t), 0 * x + q], -1) for q in (.12, .21)]))
        z.location = (-.55, 3.3, 0)
        q = ease(seg(u, .20, .34))
        zi(T, t, z, (lerp(.32, .60, q), -.18, lerp(1.0, 1.08, q), .1, .4), (-.26, -.30, lerp(1.05, 1.30, q), -.1, .3), 1, yaw=.40 - .2 * q, brows=.9, blink=lt - .9)
        dolly(u, (-.30, -.95, 1.45), (.28, .15, 1.15), (-.05, 3.6, 1.10), (.18, 3.6, 1.02), 30, (-.04, .04))
        return {}
    return anim


def s_tickets(S, T):
    """A roll of tickets shoots out of Burghi's coat like water out of a hose, winds round him up to the eyes; the audience turns its heads, row by row; one drops the popcorn."""
    P.air("tent46", 1.1)
    tent()
    pu = Public(64)
    b = master()
    m = 420
    TI = K.mesh("tik", np.zeros((2 * m, 3)), OK.grid(m, 2), CREAM(), None)
    TI.modifiers.new("s", "SOLIDIFY").thickness = .006
    TB = K.mesh("tib", np.zeros((2 * m, 3)), OK.grid(m, 2), S0.TOM(), None)
    PC = [ball(CREAM(), None, (0, 0, -9), (random.Random(i).uniform(.02, .045),) * 3) for i in range(40)]
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .1, .9, .7 * math.sin(4 * seg(u, .4, .9)))
        k = seg(u, .06, .80)
        s = np.linspace(0, 1, m) * k * 9.5
        a = 2 * PI * s * .82 + 5 * k
        g = np.clip(s / 1.2, 0, 1)
        r = .40 + .10 * np.sin(3 * a) + .22 * np.exp(-s)
        z_ = .16 + .10 * s + .03 * np.sin(5 * a + 3 * t)
        x, y = .02 + r * np.sin(a) * g + .16 * (1 - g), 3.45 - r * np.cos(a) * g * .9
        z_ = z_ * g + .72 * (1 - g)
        for o, w, dy in ((TI, .055, 0), (TB, .016, -.008)):
            A.put(o, np.concatenate([np.stack([x + dy * np.sin(a) * -1, y - abs(dy) * np.cos(a) * 1.0, z_ + q * w], -1) for q in (-1, 1)]))
        f = .02 * math.sin(33 * t)
        bu(T, t, lt, b, f, 3.45, .10 * math.sin(3 * t), look=(.4 * math.sin(5 * t), -.5), wide=1.6, brow=1.2, tilt=.08 * math.sin(4 * t), arms=(2.4 + .15 * math.sin(9 * t), 2.4 - .15 * math.sin(9 * t)), blink=lt - 1.)
        for i, o in enumerate(PC):
            e = (u - .52) * lt / max(u, 1e-6) - .01 * i
            zz = 1.55 + 1.3 * e - 3.5 * e * e
            o.location = (1.35 + .5 * math.sin(2.4 * i) * (.3 + e), 6.7 - .9 * e, max(.03, zz)) if e > 0 else (0, 0, -9)
        dolly(u, (.45, .75, 1.20), (-.20, -.75, 1.45), (.0, 3.7, 1.10), (.0, 4.3, 1.20), 30, (.05, -.05))
        return {}
    return anim


def s_lens(S, T):
    """Ziad rolls in a magnifying glass as big as a door, like a wheel; it stops upright; the crowd leans over; first only a blur of honey gold stirs in it."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56, lens=True)
    LE = Lens()
    d = Dab(par=LE.I)
    b = master()
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .44))
        pu.put(t, .2, .3)
        LE.put((lerp(2.9, .62, k), 3.75, 1.20), .92, (0, -2.1 * (1 - k), 0))
        q = ease(seg(u, .55, .80))
        d.put(t, (.05 + .45 * (1 - q), .10, -.42), .30, walk=1. - .8 * q, look=(-.3, .1), wide=1., blink=lt - .9, s=.95, brow=.5)
        d.E.scale = (.95 * (u > .50) + .001,) * 3
        z.location = (lerp(1.55, -.62, k), 3.05, 0)
        g = math.sin(8 * t) * (k < 1)
        zi(T, t, z, (.42, -.12, 1.10 + .06 * g, .1, .7), (-.30, -.26, 1.0 - .05 * g, -.1, .5), 1, yaw=lerp(.7, .5, k), lean=.10 * (1 - k), brows=.9, blink=lt - 1.)
        bu(T, t, lt, b, -1.55, 4.1, .55, look=(.8, .1), wide=1.35, brow=.9, tilt=.06 * math.sin(2 * t), arms=(1.5, 1.9), blink=lt - 1.4)
        dolly(u, (.55, -.35, 1.35), (.10, .05, 1.35), (.25, 4.0, 1.15), (-.05, 4.0, 1.20), 30, (.06, -.04))
        return {}
    return anim


def s_eight(S, T):
    """In the glass: Dabdoub, big, with a coral bow, eight paws; he counts them himself, takes a bow, trips; Burghi's eyes as large as the lens; the house rises."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56)
    LE = Lens()
    d = Dab(par=LE.I)
    b = master()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        pu.put(t, 1.2 * seg(u, .4, .6), 1.)
        LE.put((-.38, 3.6, 1.28), 1.06, (0, .03 * math.sin(2 * t), .10))
        up = ease(seg(u, .20, .36))
        dn = ease(seg(u, .82, .92))
        d.put(t, (.02, .10, -.52), lerp(.75, .12, up) + .05 * math.sin(2 * t), walk=1 - up, up=up * (1 - .0 * dn), wave=1., look=(.3 + .3 * math.sin(3 * t), -.2 + .3 * up), wide=1.25, blink=lt - 1.1, s=.92, brow=.7, nod=.4 * dn, jaw=.7 * up)
        k = ease(seg(u, .10, .22))
        bu(T, t, lt, b, lerp(1.6, 1.08, k), 3.15, -.55, look=(-.8, .15), wide=1.6, brow=1.2, tilt=-.08 - .05 * math.sin(3 * t), arms=(2.2, 2.0 + .1 * math.sin(8 * t)), blink=lt - 1.7)
        dolly(u, (-.25, -.15, 1.30), (.12, .45, 1.35), (.05, 3.8, 1.20), (.15, 3.8, 1.25), 30, (-.05, .04))
        return {}
    return anim
