"""FILM 44, scene 4: the needle of the gas works.

Lines: 0 Z here is a city a hundred and sixty kilometres away! | 1 B and what is this big tank? | 2 Z the gas works! and in it a needle writes what the air does! | 3 B it is asleep! a straight, boring line! | 4 Z hold on to your hat, Burghi! the passenger has arrived! | 5 B the needle jumped! it nearly left the paper! | 6 Z this is louder than a jet plane... standing beside you! | 7 B and the people here heard all this?! | 8 Z they heard it... and after it came something worse."""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Nautilus"), (6, 6, "Nautilus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_city)), dict(t0=w(1) - .3, f=live(s_tank)), dict(t0=w(2) - .3, f=live(s_works)), dict(t0=w(3) - .3, f=live(s_sleep)),
            dict(t0=w(4) - .3, f=live(s_arrive)), dict(t0=w(5) - .3, f=live(s_jump)), dict(t0=w(6) - .3, f=live(s_jet)), dict(t0=w(7) - .3, f=live(s_people)),
            dict(t0=w(8) - .3, f=live(s_worse))]


def _tank(loc=(0, 0, 0), s=1.):
    """A gas holder of 1883: a bell of iron plates that rises and sinks in a ring of columns. Returns the bell."""
    E = K.empty("tnk", loc)
    E.scale = (s,) * 3
    cyl(S0.LEATHER(), E, (0, 0, .30), 1.02, .60, n=80)
    ring(O.BRASS(), E, (0, 0, .60), 1.02, .035)
    B_ = K.empty("bel", (0, 0, 0), E)
    V.lathe("bel", [(.94, 0), (.94, 1.10), (.90, 1.20), (.55, 1.38), (0, 1.44)], S0.TOM(), B_, n=90)
    for zz in (.35, .75, 1.10):
        ring(IRON(), B_, (0, 0, zz), .945, .018)
    for i in range(30):
        a = i * PI / 15
        for zz in (.45, .65, .85, 1.0):
            ball(IRON(), B_, (.945 * math.cos(a), .945 * math.sin(a), zz), .018)
    for i in range(9):
        a = i * 2 * PI / 9 + .2
        p = (1.14 * math.cos(a), 1.14 * math.sin(a))
        cyl(PETR(), E, (p[0], p[1], 1.20), .040, 2.40)
        ball(O.BRASS(), E, (p[0], p[1], 2.45), .075)
    for zz in (1.25, 2.38):
        ring(PETR(), E, (0, 0, zz), 1.14, .028)
    return B_


def _gauge(loc, s=1.):
    """The writing gauge of the works as big as a door: cream paper that runs, a coral needle. Returns put(t, fn, pen angle)."""
    return Needle(loc, s)


def s_city(S, T):
    """A town with canals in the evening light: gabled houses mirrored in the water, a boat with fruit, lamps; the taxi glides down the canal between the roofs, the Sound far behind as an apricot dome on the horizon that comes nearer."""
    P.air("town44", 1.2)
    sea = Sea(SEA44(1), amp=.25)
    for q in (-1, 1):
        for i in range(8):
            house((q * (2.35 + .08 * (i % 3)), 2.6 + 1.25 * i, .22), 1.15, i + (q > 0) * 3, -q * PI / 2)
        hb(O.WOOD(1), None, (q * 2.15, 7, .10), (.62, 6.4, .13), bevel=.02)
        for i in range(5):
            cyl(INK(), None, (q * 1.62, 2.6 + 2. * i, .72), .022, 1.0)
            ball(glow("t_lmp", (1, .70, .30), 3.), None, (q * 1.62, 2.6 + 2. * i, 1.28), .08)
    bo = rowboat((-.95, 3.4, .06), .5, .5, (.62, .22, .055))
    r = random.Random(3)
    m = [S0.TOM(), MUST(), K.pbr("t_lme", (.24, .42, .07), .5, coat=.4)]
    BK = K.empty("bsk", (0, 0, 0))
    for i in range(26):
        ball(m[i % 3], BK, (r.uniform(-.30, .30), r.uniform(-.13, .13), .10 + .10 * r.random()), .06)
    tr = Trip(T)
    bm = T0.Boom("far", False)
    keylight(1.1, (0, 2.9, 1.5))

    def anim(t, lt, u):
        sea.put(t)
        y = lerp(6.2, 3.3, ease(u))
        tr.put(t, lt, (.25 * math.sin(.9 * t), y, .75 + .06 * math.sin(2 * t)), .10 * math.sin(.9 * t), 0, .06 * math.cos(.9 * t), .20, km=160, speed=1.2, b=dict(look=(.5 * math.sin(1.4 * t), .3), wide=1.1, brow=.7, arms=(2.2, .8)), zl=(.46, -.26, 1.34 + .04 * math.sin(4 * t), .1, .8), zk=dict(yaw=.35, brows=.8))
        bm.put(t, (.6, lerp(34, 27, u), -1.), 6.5, 0, look=(-.1, -.4), wide=1.1, brow=.5, jaw=.3, amp=1.2, clear=.25)
        bo.location = (-.95, 3.3, .05 + .02 * math.sin(2 * t))
        BK.location = (-.95, 3.3, .14 + .02 * math.sin(2 * t))
        dolly(u, (-.55, -1.6, 1.75), (.30, -1.35, 1.95), (0, 4.6, 1.30), (.05, 4.4, 1.42), 23, (-.04, .04))
        return {}
    return anim


def s_tank(S, T):
    """The huge red gas holder breathes: the bell rises, sinks, like a sleeping belly, with a snore from a small brass whistle; Burghi stands before it, puffs himself up in the same rhythm and taps it with his claw: it sounds like a gong."""
    P.air("town44", 1.25)
    cobbles((14, 11), 5)
    B_ = _tank((.75, 5.2, 0), 1.45)
    street(9.4, 9, 5, -7.5, 1.3)
    b = T0.burghi()
    PF = Puffs(12, (.78, .70, .46), .8)
    WH = V.lathe("whs", [(0, 0), (.05, 0), (.05, .16), (.08, .18), (.08, .22), (0, .24)], O.BRASS(), B_, n=30)
    WH.location = (0, 0, 1.42)
    keylight(1.25, (0, 2.8, 1.4))

    def anim(t, lt, u):
        br = .5 - .5 * math.cos(1.9 * lt)
        ta = [q for q in (.42, .62, .82) if u >= q]
        d = (u - ta[-1]) * lt / max(u, 1e-6) if ta else 9
        k = math.exp(-4 * d)
        B_.location.z = .18 + .55 * br
        B_.scale = (1 + .02 * k * math.sin(40 * d), 1 - .02 * k * math.sin(40 * d), 1)
        PF.put(t, (.75, 5.2, .26 + 1.45 * (1.70 + .55 * br)), (.15, -.1, .7), .16 * (br > .5) + .001)
        bu(T, t, lt, b, -.95, 2.75, .70 - .3 * k, z=.05 * br, look=(.5, .55), wide=1.0 + .35 * br, brow=.7, tilt=-.05 + .05 * math.sin(2 * t), nod=-.10, arms=(1.2 + .3 * br, 1.55 + .30 * k), blink=lt - 1.)
        dolly(u, (-1.05, -1.1, .72), (.10, -1.35, .95), (-.05, 3.9, 1.45), (.10, 3.9, 1.50), 24, (.05, -.05))
        return {}
    return anim


def s_works(S, T):
    """Inside the works: copper pipes like an organ, wheels, a valve that whistles; the camera follows a shining bubble of gas through the glass pipe right into the gauge: the pen writes a soft line; Ziad with a workman's cap turns the paper crank."""
    P.air("town44", .95)
    cobbles((14, 9), 4)
    for x in np.linspace(-6.4, 6.4, 22):
        hb(O.WOOD(1), None, (x, 6.6, 2.), (.29, .05, 2.4), bevel=.012)
    m = [S0.TOM(), O.BRASS(), PETR()]
    for i in range(9):
        x = -2.9 + .42 * i
        h = 1.5 + 1.1 * abs(math.sin(1.1 * i))
        cyl(m[i % 3], None, (x, 5.6, h / 2), .13, h)
        ball(m[i % 3], None, (x, 5.6, h), .13)
        for zz in (.5, 1.1):
            ring(O.BRASS(), None, (x, 5.6, zz), .135, .025)
    gp = [Vector(p) for p in ((-3.6, 3.9, 2.35), (-1.7, 3.9, 2.35), (-1.45, 3.9, 2.1), (-1.45, 3.9, 1.35), (-1.2, 3.9, 1.1), (.0, 3.75, 1.1), (.55, 3.55, 1.1), (.85, 3.4, 1.0))]
    n = 60
    PT = []
    for i in range(n):
        f = i / (n - 1) * (len(gp) - 1)
        j = min(int(f), len(gp) - 2)
        a_, b_ = gp[max(0, j - 1)], gp[j]
        c_, d_ = gp[j + 1], gp[min(len(gp) - 1, j + 2)]
        q = f - j
        PT.append(.5 * ((2 * b_) + (c_ - a_) * q + (2 * a_ - 5 * b_ + 4 * c_ - d_) * q * q + (3 * b_ - a_ - 3 * c_ + d_) * q ** 3))
    g = K.tube("gpp", PT, .085, K.pbr("t_gls", (.72, .78, .58), .03, coat=1., alpha=.16), None)
    g.visible_shadow = False
    BB = [ball(glow("t_gas", (1, .66, .18), 1.6), None, (0, 0, -9), .05) for _ in range(9)]
    N_ = _gauge((1.05, 3.35, .55), 1.25)
    hb(O.WOOD(1), None, (1.05, 3.35, .27), (.55, .45, .27), bevel=.03)
    CK = K.empty("crk", (1.62, 3.25, 1.05))
    cyl(O.BRASS(), CK, (.05, 0, 0), .025, .20, (0, PI / 2, 0))
    cyl(O.BRASS(), CK, (.14, 0, .08), .018, .20)
    ball(S0.TOM(), CK, (.20, 0, .18), .045)
    z = T0.ziad()
    WL = []
    for x, zz, s in ((-2.2, 1.25, .30), (-.5, 2.55, .22)):
        E = K.empty("vlv", (x, 5.2, zz))
        ring(S0.TOM(), E, (0, 0, 0), s, .03, (PI / 2, 0, 0))
        for k in range(3):
            cyl(O.BRASS(), E, (0, 0, 0), .015, 2 * s, (0, k * PI / 3, 0))
        WL.append(E)
    LM = K.light("POINT", (0, 3.0, 3.2), 110, (1, .72, .38), .2)
    LM.visible_glossy = False
    keylight(.9, (0, 3.2, 1.4))

    def anim(t, lt, u):
        for i, o in enumerate(BB):
            f = (.30 * lt + i / 9) % 1
            o.location = PT[min(n - 1, int(f * n))]
            o.scale = (.045 + .012 * math.sin(9 * t + i),) * 3
        for i, E in enumerate(WL):
            E.rotation_euler = (0, (1.5 - 3 * i) * math.sin(.8 * t), 0)
        N_.put(t, lambda s: .10 * math.sin(2.1 * (t - s)) + .05 * math.sin(5 * (t - s)), .35)
        a = 4.2 * t
        CK.rotation_euler = (a, 0, 0)
        z.location = (2.28, 3.22, 0)
        cr = Vector((1.82, 3.25 - .18 * math.sin(a), 1.05 + .18 * math.cos(a)))
        zi(T, t, z, (.24, -.32, 1.04, -.1, .1), tuple(cr - z.location) + (-.3, .2), 1, yaw=-.55, brows=.7, blink=lt - .8, lean=.03 * math.sin(a))
        dolly(u, (-2.2, -.9, 2.1), (.75, -.35, 1.45), (-1.7, 4.0, 1.75), (1.05, 3.4, 1.12), 26, (-.10, .04))
        return {}
    return anim


def s_sleep(S, T):
    """The needle has fallen asleep: it wears a night cap, its line is dead straight, a small Z of brass rises; Burghi yawns, draws with his claw a moustache on the paper, leans on the drum and falls asleep as well."""
    P.air("town44", .95)
    cobbles((14, 9), 4)
    for x in np.linspace(-6.4, 6.4, 22):
        hb(O.WOOD(1), None, (x, 6.2, 2.), (.29, .05, 2.4), bevel=.012)
    for i in range(12):
        cyl((S0.TOM(), O.BRASS(), PETR())[i % 3], None, (-4.4 + .8 * i, 5.6, 1.6), .14, 3.2)
    hb(O.WOOD(1), None, (.30, 3.3, .30), (.95, .55, .30), bevel=.03)
    N_ = _gauge((.30, 3.3, .60), 1.75)
    CP = K.empty("ncp", (0, 0, 0))
    V.lathe("ncp", [(.13, 0), (.125, .06), (.08, .19), (.03, .28), (0, .30)], S0.TOM(), CP, n=36, wave=.04, k=9)
    ring(CREAM(), CP, (0, 0, .01), .125, .035)
    ball(CREAM(), CP, (0, 0, .31), .045)
    ZZ = [U.number("Z", .26, O.BRASS(), None, (0, 0, -9), (PI / 2, 0, 0), .02) for _ in range(4)]
    b = T0.burghi()
    LM = K.light("POINT", (-.6, 2.6, 3.0), 80, (1, .72, .38), .2)
    LM.visible_glossy = False
    keylight(.9, (0, 3.0, 1.4))

    def anim(t, lt, u):
        N_.put(t, lambda s: .008 * math.sin(3 * (t - s)), .30)
        CP.location = (.30 + .02 * math.sin(1.5 * t), 3.3, .60 + 1.75 * .68)
        CP.rotation_euler = (.1, .25 + .08 * math.sin(1.5 * t), 0)
        for i, o in enumerate(ZZ):
            f = (.38 * t + i / 4) % 1
            o.location = (.62 + .30 * f + .08 * math.sin(6 * f + i), 3.1, 1.95 + .95 * f)
            o.scale = (.5 + .8 * f,) * 3
            o.rotation_euler = (PI / 2, .3 * math.sin(5 * f), 0)
        sl = ease(seg(u, .62, .80))
        ya = math.exp(-((u - .30) / .10) ** 2)
        bu(T, t, lt, b, -.95 + .22 * sl, 2.72, .62, z=.0, look=(.6, .2 * (1 - sl)), wide=lerp(.75 + .3 * ya, .18, sl), brow=lerp(-.2, .3, sl), tilt=.10 + .26 * sl + .02 * math.sin(1.7 * t), nod=.12 * sl - .15 * ya, arms=(lerp(1.0, .4, sl) + 1.4 * ya, lerp(1.75 + .12 * math.sin(6 * t), 1.3, sl)), blink=lt - 1.)
        dolly(u, (.65, -1.15, 1.45), (-.30, -.95, 1.60), (-.12, 3.1, 1.32), (-.10, 3.1, 1.35), 25, (.05, -.05))
        return {}
    return anim


def s_arrive(S, T):
    """The street of the town: over the roofs rises the forehead of the Sound, bigger than the church; his ring runs up the street towards us: cobbles jump, shutters fly open one after another, laundry stands straight out, all lamps bow; Ziad holds his scarf."""
    P.air("town44", 1.2)
    cobbles((9, 22), 9)
    H2 = []
    for q in (-1, 1):
        for i in range(7):
            y = 3.8 + 1.7 * i
            house((q * 2.25, y, 0), 1.25, i + (q > 0) * 2, -q * PI / 2)
            for zz in (.95, 1.6):
                E = K.empty("sht", (q * 1.60, y + .02, zz))
                hb(PETR() if i % 2 else S0.TOM(), E, (-q * .01, -.13, 0), (.012, .13, .19), bevel=.004)
                H2.append((E, q, y))
    ST = []
    r = random.Random(4)
    for _ in range(170):
        ST.append((ball(O.WOOD(1) if r.random() < .5 else S0.LEATHER(), None, (0, 0, -9), (.07, .06, .035)), r.uniform(-1.4, 1.4), r.uniform(1.8, 13), r.uniform(.5, 1.)))
    LN = []
    for y in (5.0, 8.4):
        K.tube("lin", [(-1.6, y, 2.1), (0, y, 1.98), (1.6, y, 2.1)], .008, INK(), None)
        for i in range(5):
            c, d = np.meshgrid(np.linspace(-1, 1, 10), np.linspace(0, 1, 12))
            LN.append((K.mesh("lau", np.zeros((120, 3)), OK.grid(10, 12), (CREAM(), MUST(), S0.TOM(), PETR(), CANV())[i], None), -1.15 + .57 * i, y, c, d))
    bm = T0.Boom("big", False)
    z = T0.ziad()
    b = T0.burghi()
    keylight(1.15, (0, 2.6, 1.4))

    def anim(t, lt, u):
        q0 = .40
        d = (u - q0) * lt / max(u, 1e-6)
        fr = 14 - 9.5 * d if d > 0 else 99
        bm.put(t, (0, 17.5 - 1.5 * u, lerp(-3.2, .2, ease(seg(u, .05, .55)))), 5.2, 0, look=(0, -.55), wide=1.1, brow=.6, jaw=.25 + .5 * (d > 0), amp=1.6, blink=9)
        for o, x, y, h in ST:
            g = (y - fr)
            k = math.exp(-1.1 * g) * abs(math.sin(4.2 * g)) if g > 0 else 0
            o.location = (x, y, .02 + .42 * h * k)
            o.rotation_euler = (3 * k, 2 * k, y)
        for E, q, y in H2:
            g = seg(y - fr, 0, .8)
            E.rotation_euler = (0, 0, q * (1.9 * g + .15 * math.sin(9 * t + y) * g * math.exp(-.2 * max(0, y - fr))))
        for o, x, y, c, d_ in LN:
            g = seg(y - fr, -.3, .8)
            a = lerp(.08 * math.sin(2 * t + x), 1.35 + .16 * math.sin(16 * t + 3 * x), g * math.exp(-.10 * max(0, y - fr)))
            A.put(o, np.stack([x + .20 * c, y - .50 * d_ * math.sin(a) + .03 * np.sin(8 * d_ + 14 * t) * d_, 2.0 - .50 * d_ * math.cos(a) + 0 * c], -1).reshape(-1, 3))
        hit = seg(2.7 - fr, 0, .6)
        z.location = (.62, 2.7, 0)
        zi(T, t, z, (.20, -.26, lerp(1.10, 1.50, hit), .1, .2), (lerp(-.42, -.18, hit), -.26, lerp(1.30, 1.55, hit), -.2, .6), 1, yaw=-.25, pitch=-.05, lean=-.10 * hit, brows=1., tilt=.04 * hit * math.sin(24 * t), blink=lt - .8)
        bu(T, t, lt, b, -.62, 2.75, .1, z=.05 * hit * abs(math.sin(11 * t)), look=(.3 * (1 - hit), .3), wide=1. + .4 * hit, brow=.4 + .7 * hit, tilt=-.10 * hit + .06 * hit * math.sin(26 * t), arms=(lerp(1.1, 2.8, hit), lerp(1.2, 2.8, hit)), blink=lt - 1.)
        dolly(u, (.55, -1.3, 1.05), (-.25, -1.45, 1.35), (0, 4., 1.32), (0, 4., 1.42), 24, (-.05, .05))
        return {}
    return anim


def s_jump(S, T):
    """The needle wakes: cap off; one leap up, down, up; it writes beyond the edge of the paper, on over the wall, over Burghi's belly, over the ceiling; the drum spits a mile of paper that winds round Burghi like a mummy."""
    P.air("town44", 1.0)
    cobbles((14, 9), 4)
    for x in np.linspace(-6.4, 6.4, 22):
        hb(O.WOOD(1), None, (x, 6.0, 2.), (.29, .05, 2.4), bevel=.012)
    hb(O.WOOD(1), None, (.45, 3.3, .30), (.95, .55, .30), bevel=.03)
    N_ = _gauge((.45, 3.3, .60), 1.75)
    CP = K.empty("ncp", (0, 0, 0))
    V.lathe("ncp", [(.13, 0), (.125, .06), (.08, .19), (.03, .28), (0, .30)], S0.TOM(), CP, n=36, wave=.04, k=9)
    ring(CREAM(), CP, (0, 0, .01), .125, .035)
    wl = K.tube("wln", [(0, 0, 0)] * 200, .016, INK(), None)
    r = random.Random(3)
    WP = []
    for i in range(200):
        f = i / 199
        WP.append((.9 + 2.9 * f - 7. * max(0, f - .45), 5.92, 1.5 + 1.0 * math.sin(46 * f) * math.exp(-1.2 * f) + .35 * math.sin(17 * f)))
    n, k_ = 160, 3
    RB = K.mesh("rib", np.zeros((n * 2, 3)), OK.grid(2, n), K.pbr("t_rib", (.80, .72, .50), .95), None)
    RB.modifiers.new("s", "SOLIDIFY").thickness = .004
    b = T0.burghi()
    LM = K.light("POINT", (-.6, 2.6, 3.0), 90, (1, .72, .38), .2)
    LM.visible_glossy = False
    keylight(.95, (0, 3.0, 1.4))
    del r

    def anim(t, lt, u):
        q = .10
        tj = t - lt + q * lt / max(u, 1e-6)
        fn = lambda s: (1.25 * math.exp(-.55 * (t - s - tj)) * math.sin(7.5 * (t - s - tj)) if t - s > tj else .01)  # noqa: E731
        N_.put(t, fn, .55)
        d = max(0, t - tj)
        CP.location = (.45 + .9 * d, 3.2 - .6 * d, 1.80 + 3.6 * d - 4.2 * d * d) if 1.80 + 3.6 * d - 4.2 * d * d > .05 else (0, 0, -9)
        CP.rotation_euler = (4 * d, 3 * d, 0)
        g = max(2, int(200 * seg(u, .18, .60)))
        A.pts(wl, WP[:g] + [WP[g - 1]] * (200 - g))
        bx = -.85
        w_ = seg(u, .34, .92)
        P_ = []
        for i in range(n):
            f = i / (n - 1)
            if f < .30:                                                                    # from the drum to him
                e = f / .30
                c_ = Vector((.15, 2.72, 1.15)).lerp(Vector((bx, 2.36, .55)), e) + Vector((0, -.10 * math.sin(PI * e), .16 * math.sin(3 * PI * e + 9 * t)))
            else:                                                                          # round and round
                e = (f - .30) / .70 * w_
                a = -PI / 2 + 2 * PI * 4.2 * e
                rr_ = .36 + .02 * math.sin(3 * a)
                c_ = Vector((bx + rr_ * math.cos(a), 2.72 + rr_ * math.sin(a), .50 + .62 * e))
            for h in (-.075, .075):
                P_.append((c_.x, c_.y, c_.z + h))
        A.put(RB, np.array(P_) if u > .30 else np.full((n * 2, 3), -9.))
        bu(T, t, lt, b, bx, 2.72, .45, z=.05 * abs(math.sin(9 * t)) * (u > q), look=(.6, .3), wide=1.4, brow=1.05, tilt=.08 * math.sin(16 * t) * (1 - .6 * w_), arms=(2.75 + .1 * math.sin(20 * t), 2.6), blink=9)
        dolly(u, (-.55, -.85, 1.45), (.30, -1.35, 1.55), (.12, 3.2, 1.35), (-.05, 3.2, 1.30), 25, (-.08, .08))
        return {}
    return anim


def s_jet(S, T):
    """On the roof ridge Ziad has set up a race of noise: on the left a jet engine as big as a room, howling, its flag stands straight; on the right the gauge of Batavia; the pointer of a scale leans to the gauge, the engine shrinks with shame to a hair dryer."""
    P.air("nit44", 1.3)
    stars(140, 4)
    street(9.5, 11, 8, -8, 1.3)
    hb(S0.LEATHER(), None, (0, 3.3, -.10), (4.2, 1.1, .10), bevel=.03)
    JE = K.empty("jet", (0, 0, 0))
    V.lathe("jet", [(.62, -.75), (.70, -.72), (.72, -.55), (.68, .20), (.46, .75), (.42, .75), (.55, .1), (.58, -.5), (.62, -.75)], CREAM(), JE, n=70).rotation_euler = (PI / 2, 0, 0)
    ring(O.BRASS(), JE, (0, -.72, 0), .66, .05, (PI / 2, 0, 0)).name = "jrg"
    FA = K.empty("fan", (0, .35, 0), JE)
    for i in range(16):
        a = i * PI / 8
        o = hb(IRON(), FA, (.31 * math.cos(a), 0, .31 * math.sin(a)), (.25, .012, .055), bevel=.004)
        o.rotation_euler = (.55, -a, 0)
    V.lathe("nos", [(.14, 0), (.10, .14), (0, .24)], S0.TOM(), FA, n=40).rotation_euler = (PI / 2, 0, 0)
    BA = K.empty("bal", (0, 3.2, .72))
    hb(MUST(), BA, (0, 0, 0), (1.62, .10, .035), bevel=.012)
    V.lathe("fot", [(0, 0), (.30, 0), (.30, .05), (.07, .14), (.05, .70), (0, .70)], O.BRASS(), None, n=50).location = (0, 3.2, 0)
    for q in (-1, 1):
        cyl(O.BRASS(), BA, (q * 1.35, 0, .05), .50, .04)
    N_ = _gauge((0, 0, 0), 1.0)
    root = N_.E if hasattr(N_, "E") else None
    z = T0.ziad()
    keylight(1.25, (0, 2.7, 1.4))

    def anim(t, lt, u):
        q = ease(seg(u, .34, .52))
        a = lerp(-.05, .20, q) + .02 * math.sin(9 * t) * q
        BA.rotation_euler = (0, a, 0)
        k = lerp(1., .32, ease(seg(u, .60, .74)))
        p = BA.matrix_basis @ Vector((-1.35, 0, .07))
        JE.location = (p.x + .012 * math.sin(60 * t), 3.2, p.z + .74 * k)
        JE.rotation_euler = (0, a, -.35)
        JE.scale = (k,) * 3
        FA.rotation_euler = (0, 26 * t, 0)
        p = BA.matrix_basis @ Vector((1.35, 0, .07))
        if root:
            root.location = p
        N_.put(t, lambda s: .9 * math.sin(8 * (t - s)) * math.exp(-1.1 * ((t - s) % 2.2)), .5)
        z.location = (0, 2.55, 0)
        zi(T, t, z, (.46, -.22, lerp(1.30, 1.05, q), .1, .7), (-.46, -.22, lerp(1.10, 1.45, q), .1, .7), 1, yaw=.55 * math.sin(1.1 * t), brows=.7 + .3 * q, tilt=.10 * q, blink=lt - .8)
        dolly(u, (-.85, -1.6, 1.35), (.45, -1.45, 1.60), (0, 3.2, 1.10), (0, 3.2, 1.15), 25, (-.05, .05))
        return {}
    return anim


def s_people(S, T):
    """Night cafe on the canal: everybody sits with cups at their ears; a waiter brings tea, it stands crooked in the cup; a cat with its fur on end like a brush on the lamp; Burghi goes from table to table and shakes little bells: they answer 'what?'"""
    P.air("town44", 1.05)
    cobbles((14, 9), 4)
    street(7.4, 9, 6, -6.4, 1.35)
    FK = []
    for i, (x, y) in enumerate(((-1.75, 4.0), (-.35, 4.5), (1.25, 3.9))):
        V.lathe("tbl", [(0, 0), (.20, 0), (.05, .05), (.04, .62), (.40, .64), (.40, .68), (0, .68)], O.WOOD(1), None, n=50).location = (x, y, 0)
        for q in (-1, 1):
            f = Z.folk(KINDS[2 * i + (q > 0)], (x + q * .62, y + .12, 0), 0, .92)
            CU = K.empty("cup", (0, 0, 0), f.R)
            V.lathe("cup", [(0, 0), (.05, 0), (.085, .12), (.078, .12), (.045, .015), (0, .015)], (S0.TOM(), PETR())[q > 0], CU, n=30)
            FK.append((f, CU))
        TC = V.lathe("tea", [(0, .01), (.05, .01), (.07, .10), (.063, .10), (.045, .02), (0, .02)], CREAM(), None, n=30)
        TC.location = (x, y - .10, .68)
    CT = K.empty("cat", (2.05, 4.6, 1.78))
    cyl(INK(), None, (2.05, 4.6, .82), .03, 1.64)
    LP = ball(glow("t_lmp", (1, .70, .30), 2.6), None, (2.05, 4.6, 1.60), .15)
    fm = K.pbr("t_cat", (.36, .17, .055), .95)
    ball(fm, CT, (0, 0, .16), (.20, .13, .13))
    ball(fm, CT, (-.18, -.05, .30), .10)
    r = random.Random(2)
    for i in range(130):
        a, e = r.uniform(0, 2 * PI), r.uniform(-.2, 1.4)
        d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        p = Vector((d.x * .19, d.y * .12, .16 + d.z * .12))
        K.tube("fur", [p, p + d * .11], .008, fm, CT, [1, .1])
    TL = K.tube("tal", [(.18, 0, .20), (.28, 0, .34), (.27, 0, .55)], .035, fm, CT)
    for q in (-1, 1):
        K.prim("cone", "ear", fm, CT, loc=(-.18 + q * .055, -.05, .40), radius1=.035, radius2=.002, depth=.08, vertices=16)
        ball(CREAM(), CT, (-.18 + q * .042, -.135, .31), .030)
        ball(INK(), CT, (-.18 + q * .042, -.160, .31), .014)
    b = T0.burghi()
    BL = K.empty("bll", (0, 0, 0))
    V.lathe("bll", [(.09, 0), (.075, .02), (.05, .10), (.0, .13)], O.BRASS(), BL, n=40)
    cyl(O.WOOD(1), BL, (0, 0, .19), .014, .14)
    keylight(1.1, (0, 3.0, 1.4))
    del LP, TL

    def anim(t, lt, u):
        x = lerp(-1.05, .55, ease(u))
        for i, (f, CU) in enumerate(FK):
            k = max(0, math.sin(2.4 * t + 1.9 * i))
            f.pose(t + i, look=(np.clip((x - f.R.location.x) * .6, -.8, .8), .1), wide=.95 + .2 * k, brow=.7, yaw=np.clip((x - f.R.location.x) * .35, -.6, .6), nod=.05, tilt=.16 * (1 if i % 2 else -1), lean=.05, talk=.8 * k, blink=(t + .6 * i) % 3 - 1, a=(.26, -.12, 1.30), b=(-.30, -.32, .74), bob=.01)
            CU.location, CU.rotation_euler = (.30, -.12, 1.33), (0, -PI / 2 + .2, 0)
        CT.rotation_euler = (0, .02 * math.sin(40 * t), 0)
        s_ = math.sin(17 * t)
        bu(T, t, lt, b, x, 2.75, .25, z=.03 * abs(math.sin(5 * t)), look=(.5 * math.sin(2 * t), .2), wide=1.05, brow=.5, tilt=.08 * math.sin(3 * t), arms=(2.35 + .1 * s_, 2.35 - .1 * s_), blink=lt - 1.)
        o = bpy.data.objects.get("b_hand1") or b
        BL.location = (x + .62, 2.55, 1.36) if o is b else o.matrix_world.translation
        BL.rotation_euler = (0, .5 * s_, 0)
        dolly(u, (-.95, -1.25, 1.35), (.55, -1.2, 1.50), (-.15, 3.7, 1.02), (.25, 3.7, 1.08), 24, (-.05, .05))
        return {}
    return anim


KINDS = ("mason", "lady", "captain", "curator", "clerk1", "expert1")


def s_worse(S, T):
    """The canal at the feet of the town sinks: boats settle on the mud, a fish flaps, the lamps flicker out one by one from the back to the front; Ziad kneels at the edge, looks at the wet line on the wall, and turns his head to the sea."""
    P.air("nit44", 1.05)
    for q in (-1, 1):
        for i in range(8):
            house((q * 2.75, 2.8 + 1.35 * i, .22), 1.2, i + (q > 0) * 3, -q * PI / 2, lit=.6)
        hb(S0.LEATHER(), None, (q * 2.35, 7.5, -.55), (.85, 7.4, .75), bevel=.02)
        hb(K.pbr("t_wet", (.035, .055, .035), .15, coat=1.), None, (q * 1.495, 7.5, -.62), (.012, 7.4, .50), bevel=0)
    md = K.pbr("t_mud", (.075, .060, .036), .25, coat=.7, bump=1., bscale=8)
    hb(md, None, (0, 7.5, -1.15), (1.6, 7.6, .05), bevel=0)
    c, d = np.meshgrid(np.linspace(-1.5, 1.5, 30), np.linspace(-.5, 15, 90))
    WT = K.mesh("cwt", np.stack([c, d, 0 * c], -1).reshape(-1, 3), OK.grid(30, 90), SEA44(1), None)
    LP = []
    for i in range(6):
        for q in (-1, 1):
            cyl(INK(), None, (q * 1.72, 3.2 + 1.9 * i, .72), .022, 1.0)
            o = ball(glow("t_lm%d%d" % (i, q > 0), (1, .70, .30), 3.), None, (q * 1.72, 3.2 + 1.9 * i, 1.28), .08)
            ball(INK(), None, (q * 1.72, 3.2 + 1.9 * i, 1.28), .072)
            LP.append((o, i))
    BO = [rowboat((x, y, 0), r_, .5, col) for x, y, r_, col in ((-.7, 4.6, .3, (.62, .22, .055)), (.6, 6.8, -.5, (.05, .17, .14)))]
    z = T0.ziad()
    b = T0.burghi()
    keylight(.85, (0, 2.8, 1.3))

    def anim(t, lt, u):
        g = ease(seg(u, .05, .75))
        zz = lerp(-.12, -1.09, g)
        A.put(WT, np.stack([c, d, zz + .015 * np.sin(5 * c + 3 * t) + .015 * np.sin(3 * d - 2 * t)], -1).reshape(-1, 3))
        for i, o in enumerate(BO):
            o.location.z = max(zz, -1.02) + .02
            o.rotation_euler = (.0, (.30 - .6 * i) * seg(g, .8, 1.), (.3, -.5)[i])
        for o, i in LP:
            off = u > .30 + .10 * (5 - i)
            fl = u > .24 + .10 * (5 - i) and math.sin(60 * t + i) > .2
            o.scale = ((.0001 if off or fl else .08),) * 3
        z.location = (1.80, 3.0, .20)
        tn = ease(seg(u, .55, .78))
        zi(T, t, z, (.24, -.30, 1.02, -.1, .1), (lerp(-.42, -.24, tn), -.24, lerp(.98, 1.12, tn), -.2, .3), 1, yaw=lerp(-.6, -.15, tn), pitch=lerp(.25, -.05, tn), brows=.2 + .6 * tn, lean=.05, blink=lt - .8)
        bu(T, t, lt, b, -1.78, 2.95, .5, z=.20, look=(.2, -.5 + .6 * tn), wide=.95 + .2 * tn, brow=.8, tilt=.05 * math.sin(1.5 * t), arms=(1.0, 1.1), blink=lt - 1.)
        dolly(u, (.45, -1.45, 2.1), (-.25, -1.35, 1.85), (0, 4.6, .55), (0, 4.6, .80), 25, (.05, -.05))
        return {}
    return anim
