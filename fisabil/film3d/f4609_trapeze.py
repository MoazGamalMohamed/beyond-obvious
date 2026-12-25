"""FILM 46, scene 9: the highest trapeze.

Lines: 0 B one act is left! the highest trapeze in the world! | 1 Z and how high is it? | 2 B two hundred and seventy kilometres! | 3 Z that is space, Burghi! | 4 B and where is his suit? and where is the helmet? | 5 Z without a suit! without a helmet! and without air! | 6 B stop the rocket! I have changed my mind! | 7 Z too late! it took off in the year two thousand and seven! | 8 B Dabdoub! send me a postcard!"""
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
SOURCES = [(2, 2, "Discover"), (7, 7, "Discover")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_trapeze)), dict(t0=w(1) - .3, f=live(s_high)), dict(t0=w(2) - .3, f=live(s_ladder)), dict(t0=w(3) - .3, f=live(s_space)),
            dict(t0=w(4) - .3, f=live(s_suit)), dict(t0=w(5) - .3, f=live(s_without)), dict(t0=w(6) - .3, f=live(s_stop)), dict(t0=w(7) - .3, f=live(s_launch)),
            dict(t0=w(8) - .3, f=live(s_card))]


def _rocket(loc=(0, 0, 0), s=1.):
    """A round bellied circus rocket, cream and coral, brass rings, three petrol fins; nozzle at z 0, 3.4 high. (root, flames)."""
    E = K.empty("rkt", loc)
    E.scale = (s,) * 3
    V.lathe("rkt", [(0, .18), (.30, .18), (.40, .55), (.50, 1.2), (.50, 1.9), (.40, 2.6)], CREAM(), E, n=80)
    V.lathe("rkt", [(.402, 2.6), (.26, 3.05), (.09, 3.36), (0, 3.42)], S0.TOM(), E, n=80)
    for z_, r_ in ((.56, .405), (1.25, .505), (2.58, .41)):
        ring(O.BRASS(), E, (0, 0, z_), r_, .025, (0, 0, 0))
    for i in range(3):
        F = K.empty("fin", (0, 0, 0), E)
        F.rotation_euler = (0, 0, 2 * PI * i / 3 + .52)
        pts = [(.36, .25), (.78, -.05), (.78, .30), (.46, 1.05)]
        o = K.mesh("fin", np.array([(x, y, z) for y in (-.03, .03) for x, z in pts]), [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], PETR(), F)
        assert o
    V.lathe("rkt", [(.12, .20), (.22, .0), (.20, .0), (.10, .18)], O.BRASS(), E, n=50)
    ring(O.BRASS(), E, (0, -.505, 1.62), .19, .035, (PI / 2, 0, 0))
    ball(K.pbr("o_ggl", (.30, .50, .42), .05, coat=1.), E, (0, -.44, 1.62), (.18, .09, .18))
    FL = [K.prim("cone", "rfl", glow("o_rf%d" % i, ((1, .36, .05), (1, .60, .14), (1, .84, .42))[i], (1.0, 1.2, 1.3)[i]), E, loc=(0, 0, -.5), rot=(PI, 0, 0), radius1=(.24, .17, .10)[i], radius2=.01, depth=(1.3, 1.0, .7)[i], vertices=40) for i in range(3)]
    return E, FL


def _burn(FL, t, k=1.):
    for i, o in enumerate(FL):
        h = k * (1 + .12 * math.sin(37 * t + 2 * i))
        o.scale = (max(.001, min(1, 2 * k)), max(.001, min(1, 2 * k)), max(.001, h))
        o.location = (0, 0, -(.65, .50, .35)[i] * h + .06)


def s_trapeze(S, T):
    """The top of the tent opens like a flower, stars; a trapeze bar hangs down out of the night on two endless ropes, Burghi points up until he topples over backwards."""
    P.air("tent46", 1.0)
    tent()
    pu = Public(56)
    TR = K.empty("trp", (0, 0, 0))
    cyl(MUST(), TR, (0, 0, 0), .030, .90, (0, PI / 2, 0))
    for q in (-1, 1):
        cyl(CREAM(), TR, (q * .42, 0, 6), .012, 12)
        ball(O.BRASS(), TR, (q * .46, 0, 0), .045)
    d = Dab()
    b = master()
    sp = spot(None, (.75, 3.45, .02), .85, .03)
    assert sp
    r = random.Random(3)
    ST = [ball(glow("i_str", (1, .92, .66), 1.6), None, (0, 0, -9), r.uniform(.008, .020)) for _ in range(30)]
    SQ = [(r.uniform(-.9, 2.3), r.uniform(3., 4.4), r.random(), r.uniform(.3, .8)) for _ in ST]
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        pu.put(t, .3, 1.)
        for o, (x, y, p, v) in zip(ST, SQ):
            f = (v * .5 * t + p) % 1
            o.location = (x, y, 3.2 - 3.1 * f)
        k = ease(seg(u, .0, .34))
        sw = .16 * math.sin(2.0 * t)
        TR.location, TR.rotation_euler = (.75 + 1.1 * sw, 3.45, lerp(3.6, 1.22, k)), (0, -.35 * sw, 0)
        q = ease(seg(u, .46, .58))
        d.put(t, (.75 + 1.1 * sw * q, 3.42, .05 + lerp(.0, .28, q) + .30 * math.sin(PI * seg(u, .44, .58))), -.1, up=.95 * ease(seg(u, .30, .44)), wave=.2 if q > .9 else 1., look=(-.1, .6), wide=1.2, brow=.6, s=.80, blink=lt - 1.8)
        f = ease(seg(u, .58, .82))
        bu(T, t, lt, b, -.72, 3.15, .30, look=(.4, .7), wide=1.35, brow=.9, tilt=-.10 - .16 * f, nod=-.25 - .15 * f, z=.02 * f, arms=(1.6 + .8 * f, 2.75), blink=lt - 1.)
        dolly(u, (-.45, .25, .95), (.15, .10, 1.20), (.05, 3.8, 1.20), (.05, 3.8, 1.35), 28, (-.05, .06))
        return {}
    return anim


def s_high(S, T):
    """Ziad with a folding ruler goes up and up out of the picture, he looks after it, steps back, holds his hat... shades his eyes; the ruler comes down again on the other side, bent."""
    P.air("orb46", 1.15)
    ground((.34, .18, .07), (.28, .14, .05))
    stars(120)
    TT = K.empty("btp", (2.2, 8.5, 0))
    n, m = 73, 12
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = 2.2 * (1 - f) ** .8 * (1 - .10 * np.sin(PI * f)) + .02
    P_ = np.stack([rr * np.cos(a), rr * np.sin(a), 1.2 + 1.7 * f], -1).reshape(-1, 3)
    for g in range(2):
        K.mesh("btp", P_, [q for i, q in enumerate(OK.grid(n, m)) if (((i % (n - 1)) // 6) % 2) == g], (S0.TOM(), CREAM())[g], TT)
        K.mesh("btp", np.concatenate([np.stack([2.2 * np.cos(a[0]), 2.2 * np.sin(a[0]), 0 * a[0] + z_], -1) for z_ in (0, 1.2)]), [q for i, q in enumerate(OK.grid(n, 2)) if ((i // 6) % 2) != g], (S0.TOM(), CREAM())[g], TT)
    hb(MUST(), TT, (.22, 0, 3.05), (.20, .01, .10), bevel=.01)
    cyl(O.WOOD(0), TT, (0, 0, 3.0), .02, .4)
    RL = [K.empty("rul", (0, 0, 0)) for _ in range(12)]
    for i, E in enumerate(RL):
        hb((MUST(), CREAM())[i % 2], E, (0, 0, .30), (.045, .012, .31), bevel=.004)
        for j in range(6):
            hb(INK(), E, (-.02 if j % 2 else -.012, -.014, .05 + .10 * j), (.024 if j % 2 else .032, .002, .004), bevel=0)
        cyl(O.BRASS(), E, (0, 0, 0), .040, .032, (PI / 2, 0, 0))
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        h = Vector((-.12, 3.05, 1.12))
        k = seg(u, .04, .58) * 9
        p = Vector(h)
        for i, E in enumerate(RL):
            op = ease(min(1, max(0, k - i * .8)))
            be = seg(u, .55, .95)
            a_ = (PI * .96 * (1 - op)) * (1 if i % 2 else -1) + (.0 if i % 2 else .0) + be * .30 * max(0, i - 1)
            E.location, E.rotation_euler = p + Vector((0, .004 * (i % 2), 0)), (0, a_, 0)
            p = p + Vector((.60 * math.sin(a_), 0, .60 * math.cos(a_)))
        z.location = (-.62, 3.3, 0)
        q = ease(seg(u, .30, .46))
        zi(T, t, z, (.48, -.26, 1.05, .1, .2), (lerp(-.28, -.22, q), lerp(-.26, -.30, q), lerp(1.0, 1.72, q), -.1, .9), 1, yaw=.15, pitch=-.24 * q, lean=-.05 * q, brows=1., blink=lt - .9)
        dolly(u, (-.35, .10, 1.45), (.30, -.10, 1.05), (.05, 3.8, 1.15), (.15, 3.9, 1.50), 27, (.05, -.05))
        return {}
    return anim


def s_ladder(S, T):
    """The camera rides up a rope ladder: roofs, a goose, clouds, an air balloon, the night, and Burghi climbs with a sign 270, out of breath, on the next rung sits Dabdoub knitting."""
    P.air("orb46", 1.15)
    stars(160)
    b = master()
    d = Dab()
    LD = K.empty("ldr", (0, 0, 0))
    for q in (-1, 1):
        cyl(CREAM(), LD, (q * .34, 0, 0), .016, 14)
    RG = [cyl(O.WOOD(1), LD, (0, 0, 0), .028, .76, (0, PI / 2, 0)) for _ in range(20)]
    CL = [(C0.cloud(i), i) for i in range(8)]
    r = random.Random(4)
    CQ = [((-1) ** i * r.uniform(1.4, 3.2), r.uniform(4.5, 8), r.uniform(0, 7)) for i in range(8)]
    GO = K.empty("goo", (0, 0, 0))
    ball(CREAM(), GO, (0, 0, 0), (.24, .13, .12))
    K.tube("goo", [(.18, 0, .04), (.32, 0, .16), (.46, 0, .18)], .045, CREAM(), GO, [1.3, .9, 1.])
    K.prim("cone", "goo", S0.TOM(), GO, loc=(.55, 0, .175), rot=(0, PI / 2, 0), radius1=.03, radius2=.006, depth=.12, vertices=12)
    WG = [K.empty("gow", (0, q * .08, .05), GO) for q in (-1, 1)]
    for q, w in zip((-1, 1), WG):
        ball(CREAM(), w, (-.04, q * .26, 0), (.12, .28, .02))
    BL = K.empty("bal", (0, 0, 0))
    n, m = 49, 20
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .62 * np.sin(PI * np.clip(.12 + .88 * f, 0, 1)) ** .8
    P_ = np.stack([rr * np.cos(a), rr * np.sin(a), .55 + 1.35 * f], -1).reshape(-1, 3)
    for g in range(2):
        K.mesh("bal", P_, [q for i, q in enumerate(OK.grid(n, m)) if (((i % (n - 1)) // 4) % 2) == g], (MUST(), PETR())[g], BL)
    hb(O.WOOD(1), BL, (0, 0, .08), (.15, .15, .11), bevel=.02)
    for q in (-1, 1):
        K.tube("bal", [(q * .13, 0, .18), (q * .22, 0, .60)], .008, CREAM(), BL)
    SG = K.empty("sgn", (0, 0, 0))
    hb(CREAM(), SG, (0, 0, 0), (.36, .02, .20), bevel=.02)
    U.number("270", .30, S0.TOM(), SG, (0, -.03, 0), (PI / 2, 0, 0), ext=.012)
    NE = [K.tube("ned", [(0, 0, 0), (0, 0, .30)], .010, O.WOOD(0), None) for _ in range(2)]
    SC = K.mesh("knt", np.zeros((60, 3)), OK.grid(6, 10), S0.TOM(), None)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        v = 7.5 * ease(u)
        for i, o in enumerate(RG):
            o.location = (0, 0, ((.45 * i - v) % 9) - 3.5)
        LD.location = (-.15, 3.55, 0)
        for (p, i), (x, y, zz) in zip(CL, CQ):
            p.location, p.scale = (x + .1 * math.sin(.5 * t + i), y, zz + 1.2 - v), (1.4,) * 3
        GO.location = (lerp(-3.2, 3.4, seg(u, .02, .55)), 4.3, 2.3 - .30 * v)
        for q, w in zip((-1, 1), WG):
            w.rotation_euler = (q * .7 * math.sin(9 * t), 0, 0)
        BL.location, BL.rotation_euler = (1.75, 5.6, 4.6 - v + .0), (0, .06 * math.sin(t), 0)
        s = math.sin(8 * t)
        bu(T, t, lt, b, -.15 + .03 * s, 3.25, .06 * s, z=.05 + .05 * abs(s), look=(lerp(.2, .8, seg(u, .72, .80)), lerp(.6, .1, seg(u, .72, .80))), wide=1.35, brow=1., tilt=.06 * s, arms=(2.5 + .3 * s, 2.5 - .3 * s) if u < .55 else (2.0, 2.4), blink=lt - 1.2)
        q = ease(seg(u, .50, .62))
        SG.location, SG.rotation_euler = (lerp(-2.6, -.88, q), 3.0, 1.52), (0, .06 * s, 0)
        k = ease(seg(u, .62, .80))
        c = Vector((.78, 3.35, lerp(3.2, .92, k)))
        d.put(t, c, -.35, up=.75, look=(-.2, -.4), wide=.8, brow=.2, s=.60, blink=lt - 2.1)
        w = math.sin(10 * t)
        for i, o in enumerate(NE):
            o.location, o.rotation_euler = c + Vector((-.13 + .22 * i, -.36, .36)), (.3, (-1) ** i * (-.7 + .15 * w), 0)
        g, h = np.meshgrid(np.linspace(-.09, .09, 6), np.linspace(0, 1, 10))
        A.put(SC, np.stack([c.x - .02 + g + .03 * np.sin(3 * t + 3 * h), 0 * g + c.y - .38, c.z + .38 - .55 * h * (.5 + .5 * u)], -1).reshape(-1, 3))
        dolly(u, (.45, .05, .95), (.10, .10, 1.35), (.05, 3.7, 1.35), (-.02, 3.7, 1.25), 28, (-.05, .04))
        return {}
    return anim


def s_space(S, T):
    """The trapeze hangs in front of the round Earth; a line of light in the blue; Ziad on the bar's other end... on the ladder's last rung taps against nothing: here the air stops; his scarf floats up."""
    P.air("orb46", 1.1)
    stars()
    ea = earth((-.8, 19, -9.0), 8.4)
    TR = K.empty("trp", (0, 0, 0))
    cyl(MUST(), TR, (0, 0, 0), .035, 1.25, (0, PI / 2, 0))
    for q in (-1, 1):
        cyl(CREAM(), TR, (q * .60, 0, 6), .014, 12)
        ball(O.BRASS(), TR, (q * .64, 0, 0), .055)
    d = Dab()
    z = C0.ziad()
    for q in (-1, 1):
        cyl(CREAM(), None, (-.62 + q * .42, 3.62, 0), .018, 3.2)
    for i in range(6):
        cyl(O.WOOD(1), None, (-.62, 3.62, -.42 + .42 * i), .030, .90, (0, PI / 2, 0))
    CP = C0.Capsule()
    RP = [ring(CREAM(), None, (0, 0, -9), 1., .008, (PI / 2, 0, 0)) for _ in range(3)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        ea.rotation_euler = (0, 0, .05 * t)
        sw = .30 * math.sin(1.2 * t)
        TR.location, TR.rotation_euler = (.88 + .5 * sw, 3.6, 1.55 - .1 * abs(sw)), (0, -.30 * sw, 0)
        d.put(t, (.88 + .5 * sw, 3.58, .72 - .1 * abs(sw)), -.10, up=1., look=(-.4, .1), wide=1.2, brow=.6, s=.92, wave=.7, rot=(0, -.30 * sw, 0), blink=lt - 1.3)
        CP.put((lerp(3.6, -3.2, u), 9.5, 3.2 + .1 * math.sin(t)), (.3, .2 * math.sin(.5 * t), .4 * t))
        z.location = (-.62, 3.35, .0)
        kn = math.sin(PI * ((u * 3) % 1)) * (.2 < u < .8)
        zi(T, t, z, (lerp(.30, .46, seg(u, .1, .25)), -.30, 1.45 + .05 * kn, .1, .2), (-.40, .10, 1.45, -.1, .2), 1, yaw=.30, brows=1., blink=lt - .9)
        for i, o in enumerate(RP):
            f = (1.4 * t + i / 3) % 1
            o.location, o.scale = ((-.12, 2.98, 1.50) if .25 < u < .8 else (0, 0, -9)), (.05 + .35 * f,) * 3
        dolly(u, (-.40, .0, 1.35), (.25, -.35, 1.45), (.05, 4.0, 1.30), (.10, 4.2, 1.35), 27, (-.06, .05))
        return {}
    return anim


def s_suit(S, T):
    """Wardrobe: Burghi throws clothes about, helmet as a fish bowl with a fish, a tiny space suit with eight legs on a hanger, he holds it to Dabdoub: too large, too small; a price tag."""
    P.air("eve46", 1.15)
    ground((.40, .22, .08), (.33, .165, .055))
    hb(K.pbr("o_wlk", (.60, .36, .13), .9), None, (0, 6.2, 2.5), (6, .05, 3), bevel=0)
    WD = K.empty("wrd", (-1.25, 4.6, 0))
    for x in (-.62, .62):
        hb(O.WOOD(0), WD, (x, 0, 1.15), (.05, .36, 1.15), bevel=.01)
    for z_ in (.05, 2.28):
        hb(O.WOOD(0), WD, (0, 0, z_), (.68, .40, .05), bevel=.012)
    hb(O.WOOD(2), WD, (0, .34, 1.15), (.60, .02, 1.1), bevel=0)
    cyl(O.BRASS(), WD, (0, 0, 2.0), .02, 1.2, (0, PI / 2, 0))
    for i in range(6):
        hb((S0.TOM(), MUST(), PETR(), CREAM(), LEATHER(), S0.TOM())[i], WD, (-.48 + .19 * i, 0, 1.45 - .05 * (i % 2)), (.055, .22, .50), bevel=.05)
    b = master()
    d = Dab()
    SU = K.empty("sut", (0, 0, 0))
    sm = CREAM()
    ball(sm, SU, (0, 0, 0), (.30, .16, .40))
    for j in range(4):
        for q in (-1, 1):
            K.tube("sut", [(q * .20, 0, .24 - .17 * j), (q * .40, 0, .20 - .19 * j), (q * .52, 0, .12 - .20 * j)], .068, sm, SU, [1.1, 1, .9])
            ring(S0.TOM(), SU, (q * .45, 0, .17 - .195 * j), .070, .018, (0, PI / 2, q * .3))
            ball(PETR(), SU, (q * .55, 0, .10 - .20 * j), .070)
    ring(O.BRASS(), SU, (0, 0, .38), .16, .03, (0, 0, 0))
    ball(GLASS(.10), SU, (0, 0, .56), .22)
    hb(MUST(), SU, (0, -.165, .05), (.10, .02, .07), bevel=.01)
    K.tube("sut", [(-.22, 0, .36), (0, 0, .84), (.22, 0, .36)], .010, O.BRASS(), SU)
    TG = hb(MUST(), SU, (.30, -.20, -.10), (.055, .004, .085), (0, .3, 0), bevel=.01)
    assert TG
    FB = K.empty("fbw", (1.72, 3.75, .80))
    ball(GLASS(.10), FB, (0, 0, .20), .26)
    ball(DROP(), FB, (0, 0, .16), (.235, .235, .19))
    FI = K.empty("fsh", (0, 0, .18), FB)
    ball(S0.TOM(), FI, (0, 0, 0), (.085, .035, .055))
    K.prim("cone", "fsh", S0.TOM(), FI, loc=(-.11, 0, 0), rot=(0, PI / 2, 0), radius1=.055, radius2=.008, depth=.08, vertices=10).scale = (1, .25, 1)
    ball(INK(), FI, (.05, -.032, .015), .012)
    cyl(O.WOOD(1), None, (1.72, 3.75, .40), .30, .80, n=50)
    TW = []
    r = random.Random(4)
    for i in range(7):
        TW.append((hb((S0.TOM(), MUST(), PETR(), CREAM(), LEATHER())[i % 5], None, (0, 0, -9), (.16, .03, .20), bevel=.06), r.uniform(.5, 1.7), r.uniform(-.8, .2), r.uniform(1.8, 2.8), r.uniform(3, 9)))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        for i, (o, vx, vy, vz, w) in enumerate(TW):
            f = (u - .04 - .055 * i) * dur
            o.location, o.rotation_euler = ((-.95 + vx * f, 3.9 + vy * f, 1.2 + vz * f - 2.6 * f * f) if 0 < f < 1.6 else (0, 0, -9)), (w * f, .6 * w * f, i)
        q = ease(seg(u, .44, .58))
        s = math.sin(9 * t) * (1 - q)
        SU.location, SU.rotation_euler = Vector((-1.2, 4.0, 1.4)).lerp(Vector((.12, 2.95, 1.12 + .02 * math.sin(3 * t))), q) if u > .42 else Vector((0, 0, -9)), (0, .10 * math.sin(3 * t), 0)
        FI.location, FI.rotation_euler = (.09 * math.cos(1.6 * t), .09 * math.sin(1.6 * t), .17 + .02 * math.sin(3 * t)), (0, 0, 1.6 * t + PI / 2)
        d.put(t, (.98, 3.25, .02), -.25, up=.9, look=(lerp(-.6, -.2, q), .1), wide=1.1, brow=.4, s=.70, wave=.5, blink=lt - 1.2, tilt=.12 * q)
        bu(T, t, lt, b, lerp(-.95, -.62, q), 3.25, lerp(-.5, .45, q), look=(lerp(-.4, .7, q), lerp(.1, -.1, q)), wide=1.3, brow=1.1, tilt=.06 * s, arms=(2.0 + .7 * s, 2.0 - .7 * s + .1 * q), blink=lt - 1.5)
        dolly(u, (.45, .0, 1.40), (-.05, .20, 1.30), (-.12, 3.9, 1.12), (.05, 3.8, 1.08), 28, (-.04, .04))
        return {}
    return anim


def s_without(S, T):
    """Ziad ticks a list held up by Dabdoub: a suit, crossed; a helmet, crossed; air: a balloon, bang; the bear stands naked but for the bow, proud, chest out, salutes."""
    P.air("orb46", 1.1)
    stars(140)
    ground((.34, .18, .07), (.28, .14, .05))
    d = Dab()
    cyl(S0.TOM(), None, (.72, 3.45, .20), .52, .40, n=60)
    ring(CREAM(), None, (.72, 3.45, .39), .53, .025, (0, 0, 0))
    IC = []
    for i in range(3):
        E = K.empty("ico", (0, 0, 0))
        cyl((MUST(), PETR(), MUST())[i], E, (0, .05, 0), .33, .05, (PI / 2, 0, 0), n=60)
        ring(CREAM(), E, (0, .02, 0), .33, .025, (PI / 2, 0, 0))
        if i == 0:
            ball(CREAM(), E, (0, 0, -.02), (.12, .05, .17))
            for q in (-1, 1):
                K.tube("ico", [(q * .08, -.01, .07), (q * .19, -.01, -.03)], .040, CREAM(), E)
                K.tube("ico", [(q * .05, -.01, -.12), (q * .08, -.01, -.24)], .045, CREAM(), E)
        elif i == 1:
            ball(CREAM(), E, (0, 0, .02), (.19, .05, .19))
            ball(INK(), E, (0, -.035, .02), (.13, .03, .10))
        else:
            BA = ball(S0.TOM(), E, (0, -.02, .04), .16)
            K.prim("cone", "ico", S0.TOM(), E, loc=(0, -.02, -.13), radius1=.035, radius2=.004, depth=.05, vertices=12)
        XX = K.empty("xxx", (0, -.12, 0), E)
        for q in (-1, 1):
            hb(S0.TOM() if i < 2 else INK(), XX, (0, 0, 0), (.31, .018, .038), (0, q * PI / 4, 0), bevel=.012)
        IC.append((E, XX))
    SH = [ball(S0.TOM(), None, (0, 0, -9), .025) for _ in range(12)]
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        for i, (E, XX) in enumerate(IC):
            k = ease(seg(u, .02 + .27 * i, .12 + .27 * i))
            E.location, E.scale = (-.02 + .74 * i, 4.15, 2.02 + .03 * math.sin(2 * t + i) + 1.4 * (1 - k)), (1,) * 3
            x = ease(seg(u, .17 + .27 * i, .21 + .27 * i))
            XX.scale = (lerp(2.2, 1, x),) * 3 if x > 0 else (.001,) * 3
        bg = .71
        BA.scale = (.16 * (1 + .25 * seg(u, .60, bg)),) * 3 if u < bg else (.001,) * 3
        for i, o in enumerate(SH):
            f = (u - bg) * dur
            a = 2 * PI * i / 12
            o.location = (1.46 + 1.4 * f * math.cos(a), 4.0, 2.05 + 1.4 * f * math.sin(a) - 1.5 * f * f) if 0 < f < .8 else (0, 0, -9)
        q = ease(seg(u, .76, .88))
        d.put(t, (.72, 3.42, .40), -.10, up=1., look=(lerp(.1, -.2, q), lerp(.5, .1, q)), wide=1.2, brow=lerp(.6, .1, q), s=.80 * (1 + .06 * q), wave=1. * (1 - q), blink=lt - 1.4)
        z.location = (-.90, 3.25, 0)
        i = min(2, int(max(0, u - .10) / .27))
        zi(T, t, z, (.46, -.22, 1.40 + .08 * math.sin(PI * seg(u, .10 + .27 * i, .24 + .27 * i)), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.50, pitch=-.05, brows=.9, blink=lt - 1.)
        dolly(u, (-.40, .05, 1.40), (.25, .15, 1.25), (.10, 3.9, 1.32), (.22, 3.9, 1.28), 27, (.05, -.04))
        return {}
    return anim


def s_stop(S, T):
    """Burghi rolls across the launch field in a panic, waving a stop sign, pushes against the rocket with both arms to hold it down; smoke comes out round his wheel; a fuse burns past him; he blows it, it burns faster."""
    P.air("eve46", 1.15)
    ground((.42, .25, .10), (.36, .20, .07))
    E, FL = _rocket((.95, 4.0, .28), .92)
    for i in range(3):
        a = 2 * PI * i / 3 + .4
        K.tube("pad", [(.95 + 1.0 * math.cos(a), 4.0 + 1.0 * math.sin(a), 0), (.95 + .55 * math.cos(a), 4.0 + .55 * math.sin(a), 1.2)], .035, O.WOOD(0), None)
    b = master()
    d = Dab(par=E)
    PF = Puffs(22, (.84, .72, .50), .5)
    FS = [(1.02, 3.15, .02), (.55, 2.85, .02), (.0, 2.75, .02), (-.6, 2.80, .02), (-1.3, 2.65, .02), (-2.2, 2.75, .02)]
    fu = K.tube("fus", FS, .016, LEATHER(), None)
    assert fu
    SK = [ball(glow("o_spk", (1, .66, .18), 1.6), None, (0, 0, -9), .018) for _ in range(12)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        _burn(FL, t, .25 * seg(u, .80, .90))
        E.rotation_euler = (0, .012 * math.sin(40 * t) * seg(u, .6, .9), 0)
        d.put(t, (0, -.36, 1.30), 0, up=.95, look=(-.4, -.3), wide=1.1, brow=.6, s=.30, wave=1.)
        k = ease(seg(u, .0, .36))
        q = ease(seg(u, .40, .50))
        s = math.sin(16 * t)
        f = seg(u, .04, .86) ** 1.4
        x = lerp(0, len(FS) - 1.001, 1 - f)
        i = int(x)
        p = Vector(FS[i]).lerp(Vector(FS[i + 1]), x - i)
        for j, o in enumerate(SK):
            g = (3 * t + j / 12) % 1
            a = 2.4 * j
            o.location = p + Vector((.20 * g * math.cos(a), .14 * g * math.sin(a), .06 + .26 * g - .3 * g * g)) if f < 1 else (0, 0, -9)
        PF.put(.8 * t, (.95, 3.6, .15), (-1.2, -.8, .5), .5 * seg(u, .72, .86))
        bu(T, t, lt, b, lerp(-2.6, lerp(-.75, -.10, q), k), lerp(3.1, 3.35, q), lerp(.7, .75, q), look=(lerp(.7, .2, 0), lerp(0, .2, q)), wide=1.6, brow=1.4, tilt=lerp(.10 * s, -.14, q), nod=.05 * q, arms=(lerp(2.5 + .5 * s, 2.0, q), lerp(2.5 - .5 * s, 2.1, q)), blink=lt - 1.6)
        dolly(u, (-.55, -.30, 1.20), (.05, -.10, 1.30), (-.05, 4.0, 1.22), (.15, 4.0, 1.25), 27, (-.06, .05))
        return {}
    return anim


def s_launch(S, T):
    """Fire, a tower of golden smoke, the rocket climbs with the tent's top as a skirt, bells of flags torn off; Ziad holds on to a post, his scarf flat in the wind, the hair too; the whole sky orange."""
    P.air("eve46", 1.25)
    ground((.42, .25, .10), (.36, .20, .07))
    E, FL = _rocket((0, 0, 0), 1.0)
    sm = K.pbr("o_smk", (.90, .56, .24), 1., sss=.5)
    SMK = [C0.cloud(i, sm) for i in range(16)]
    P2 = Puffs(26, (.86, .52, .22), .7)
    cyl(O.WOOD(0), None, (-1.15, 3.15, .8), .045, 1.6)
    BN = [(K.prim("cone", "bun", (S0.TOM(), MUST(), PETR(), CREAM())[i % 4], None, loc=(0, 0, -9), radius1=.10, radius2=.004, depth=.20, vertices=3), i) for i in range(16)]
    for o, _ in BN:
        o.scale.y = .1
    z = C0.ziad()
    SC = K.mesh("scf", np.zeros((48, 3)), OK.grid(4, 12), MUST(), None)
    l = K.light("POINT", (.7, 4.0, .5), 10, (1, .60, .22), .5)
    l.visible_glossy = False
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .14, 1.)
        h = .15 + 7.2 * k ** 2.3
        sh = .015 * math.sin(43 * t)
        E.location = (.75 + sh, 5.2, h)
        _burn(FL, t, 1.25 * ease(seg(u, .02, .10)))
        on = ease(seg(u, .05, .18))
        for i, c in enumerate(SMK):
            f = (.42 * t + i / 16) % 1
            c.location = (.75 + (1, -1)[i % 2] * (.2 + 2.1 * f) * (.5 + .5 * abs(math.sin(2.4 * i))), 5.2 - .9 * f * (i % 3) / 2, .05 + .55 * f) if on > 0 else (0, 0, -9)
            c.scale = ((.35 + .95 * f) * on * min(1, 6 * (1 - f)) + .001,) * 3
        P2.put(.7 * t, (.75, 5.3, max(.2, h - 1.1)), (.2, 0, -.6), .28 * ease(seg(u, .10, .24)))
        l.location, l.data.energy = (.75, 4.2, max(.5, h - .5)), 160 * ease(seg(u, .04, .12)) * (1 - .5 * k)
        w = ease(seg(u, .05, .2))
        for o, i in BN:
            f = (.8 * t + i / 16) % 1
            o.location, o.rotation_euler = (1.4 - 3.8 * f, 4.2 - 1.2 * ((i * .37) % 1), .5 + 1.9 * ((i * .61) % 1) + .15 * math.sin(6 * t + i)) if w > .5 else (0, 0, -9), (3 * t + i, 2 * t, i)
        z.location = (-.72, 3.2, .0)
        zi(T, t, z, (.20, -.30, 1.45, .1, .4), (-.40, -.06, 1.22, -.1, .1), 1, yaw=.42, lean=-.13 * w, pitch=-.12 * k, tilt=-.07 * w, brows=1.2, blink=lt - .9)
        g, f = np.meshgrid(np.linspace(-.05, .05, 4), np.linspace(0, 1, 12))
        A.put(SC, np.stack([-.80 - .85 * f * w - .05, 3.24 + 0 * g + .03 * np.sin(9 * f - 12 * t), 1.42 + g + .06 * f * np.sin(8 * f - 14 * t) + .05 * f], -1).reshape(-1, 3) if w > .1 else np.zeros((48, 3)) - 9)
        dolly(u, (-.35, -.35, 1.10), (.10, -.55, .85), (.05, 4.2, 1.20), (.10, 4.4, 2.15), 25, (.05 + .01 * math.sin(30 * t), -.05))
        return {}
    return anim


def s_card(S, T):
    """Burghi small on the empty field with a handkerchief; a rocket's star in the night; a letter box rolls up beside him; he sits down on his hat box, puts a stamp on nothing, waits; stars turn."""
    P.air("orb46", 1.15)
    ground((.36, .20, .08), (.30, .16, .055))
    stars(220)
    TL = K.tube("trl", [(1.0, 20, 2.6), (1.7, 21, 4.2), (2.9, 22, 6.2), (4.6, 23, 8.4)], .10, glow("o_trl", (1, .60, .20), .9), None, [2.0, 1.4, .8, .3])
    SR = ball(glow("o_srk", (1, .82, .42), 2.2), None, (0, 0, -9), .10)
    assert TL
    b = master()
    LB = K.empty("ltb", (.72, 3.4, 0))
    cyl(O.WOOD(0), LB, (0, 0, .42), .05, .84)
    hb(S0.TOM(), LB, (0, 0, 1.0), (.24, .20, .20), bevel=.05)
    cyl(S0.TOM(), LB, (0, 0, 1.19), .235, .40, (PI / 2, 0, 0), n=50)
    hb(INK(), LB, (0, -.205, 1.06), (.14, .008, .018), bevel=0)
    hb(CREAM(), LB, (0, -.205, .92), (.09, .006, .06), bevel=.004)
    FG = K.empty("flg", (.26, 0, 1.0), LB)
    hb(MUST(), FG, (.01, 0, .14), (.012, .012, .16), bevel=0)
    hb(MUST(), FG, (.01, -.05, .26), (.012, .07, .045), bevel=.004)
    HK = K.mesh("hnk", np.zeros((196, 3)), OK.grid(14, 14), CREAM(), None)
    SN = C0.snail("1", .55)
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        SR.location = (lerp(3.0, 5.2, u), 22, lerp(6.3, 9.2, u))
        SR.scale = (.10 * (1 + .3 * math.sin(9 * t)),) * 3
        s = math.sin(5 * t)
        w = 1 - ease(seg(u, .46, .56))
        c = Vector((-.98, 2.92, 1.72 + .05 * s))
        g = np.linspace(0, 1, 14)
        X, Y = np.meshgrid(g, g)
        A.put(HK, np.stack([c.x - .32 * X * math.copysign(1, 1) + .10 * s * X, c.y + .03 * np.sin(7 * X - 9 * t), c.z + .10 - .30 * Y - .08 * X + .04 * np.sin(6 * X - 9 * t)], -1).reshape(-1, 3) if w > .05 else np.zeros((196, 3)) - 9)
        q = 1 - w
        FG.rotation_euler = (-1.5 * (1 - ease(seg(u, .60, .68))), 0, 0)
        SN.location, SN.rotation_euler = (lerp(1.75, 1.30, u), 2.95, 0), (0, 0, PI)
        bu(T, t, lt, b, lerp(-.72, -.30, q), 3.2, lerp(.2, .75, q), look=(lerp(.5, .7, q), lerp(.7, -.05, q)), wide=lerp(1.2, 1.35, q), brow=lerp(1.2, .8, q), tilt=lerp(.08 * s, .10, q), nod=lerp(-.16, .05, q), arms=(lerp(2.7 + .25 * s, 1.3, q), lerp(1.4, 1.9, q)), blink=lt - 1.3)
        dolly(u, (-.35, .35, 1.05), (.10, -.55, 1.45), (.0, 3.8, 1.25), (.10, 4.2, 1.20), 27, (-.05, .04))
        return {}
    return anim
