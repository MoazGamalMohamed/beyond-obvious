"""FILM 50, scene 6: one line in a log book.

Lines: 0 Z and the end of the thread is here: a hunting ship named Velocity! | 1 B in what year? I want my money! | 2 Z the year 1876! | 3 B I had not been built yet! | 4 Z the sailors saw breaking waves, and islands of sand! | 5 B did they land on it? did they put a chair? | 6 Z no! they wrote its place in the book, and went on! | 7 B one line in a book?! | 8 Z one line... made an island for 136 years!"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "NPR"), (8, 8, "Eos")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_velocity)), dict(t0=w(1) - .3, f=live(s_bridge)), dict(t0=w(2) - .3, f=live(s_drum)), dict(t0=w(3) - .3, f=live(s_unborn)),
            dict(t0=w(4) - .3, f=live(s_breakers)), dict(t0=w(5) - .3, f=live(s_land)), dict(t0=w(6) - .3, f=live(s_log)), dict(t0=w(7) - .3, f=live(s_line)),
            dict(t0=w(8) - .3, f=live(s_growline))]


def s_velocity(S, T):
    """The old three-master comes out of golden mist with full sails and passes so close that its hull fills the picture; a tomato thread is tied to its stern; at the thread's other end the rowing boat with the two is towed over the waves."""
    P.air("eve50", 1.35)
    SK = mapsky(24., 47, warm=True)
    Se = Sea(1.1, (1.2, 22), (-13, 13))
    V_ = Hull("old")
    B_ = Y0.Boat(False, False)
    z = ziad((0, 0, 0))
    b = owner()
    TH = K.tube("thr", [(0, 0, k * .1) for k in range(24)], .020, glow("a_thr", (.92, .14, .035), .8), None)
    FO = [(ball(K.pbr("a_fom", (.86, .78, .54), .7), None, (0, 0, -9), .05), i / 18, random.Random(i).random()) for i in range(18)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        x = lerp(-3.0, 2.2, u)
        h, rx, ry = swell(Se, t, x, 6.6, .5)
        V_.put((x, 6.6, h - .12), -.10, 1.5, (rx + .04 * math.sin(1.2 * t), ry), t)
        bx = x - 3.9
        hb_ = float(Se.h(bx, 5.4, t))
        B_.put(t, (bx, 5.4, hb_ + .02), -.12, 1, 0, .07)
        z.location = (bx + .35, 5.35, hb_ + .13)
        zi(T, t, z, (.44, -.30, 1.40, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.65, pitch=-.12, lean=-.05, brows=.9, blink=lt - 1.1)
        bu(T, t, lt, b, bx - .55, 5.3, .5, z=hb_ + .15 + .08 * abs(math.sin(5 * t)), look=(.8, .5), wide=1.3, brow=1.1, tilt=.12 * math.sin(3 * t), arms=(2.3 + .2 * math.sin(6 * t), 1.6), blink=lt - 2.)
        p0, p1 = Vector((bx + 1.25, 5.3, hb_ + .55)), Vector((x - 2.2, 6.6, h + .85))
        A.pts(TH, [tuple(p0.lerp(p1, k / 23) + Vector((0, 0, -.12 * math.sin(PI * k / 23) + .03 * math.sin(k + 7 * t)))) for k in range(24)])
        for o, p, q in FO:
            e = (1.1 * t + p) % 1
            o.location = (x + 2.1 - 1.6 * e, 5.95 - .7 * e * q, h + .1 + .55 * math.sin(PI * e) * q)
            o.scale = (.035 + .05 * e * (1 - e) * 4 * q,) * 3
        dolly(u, (.9, .1, .75), (-.4, .35, 1.5), (-.9, 6.2, 1.45), (.0, 6.2, 1.25), lerp(22, 20, u), (.05, -.05))
        return {}
    return anim


def s_bridge(S, T):
    """On the old deck: a mate at the wheel in a mustard coat, ropes, barrels, a brass binnacle; Burghi rolls up with the deed between the barrels and holds out an open hand for his money; the mate looks into the empty pocket."""
    P.air("eve50", 1.35)
    SK = mapsky(23., 53, warm=True)
    Se = Sea(1., (6.4, 22), (-14, 14))
    hb(O.WOOD(0), None, (0, 4.4, -.06), (7, 2.5, .05), bevel=0)
    for i in range(13):
        hb(INK(), None, (0, 2.1 + .37 * i, -.008), (7, .006, .002), bevel=0)
    hb(O.WOOD(1), None, (0, 6.8, .42), (7, .07, .42), bevel=.02)
    hb(BRAS(), None, (0, 6.78, .87), (7, .10, .03), bevel=.01)
    cyl(O.WOOD(1), None, (-2.6, 6.2, 3), .13, 6)
    for k in range(7):
        K.tube("shr", [(-2.6 + .18 * (k - 3), 6.75, .85), (-2.6, 6.2, 4.6)], .014, LEATHER(), None)
    WH = K.empty("whl", (-.45, 5.55, 1.02))
    ring(O.WOOD(1), WH, (0, 0, 0), .40, .035, (PI / 2, 0, 0))
    ring(BRAS(), WH, (0, 0, 0), .20, .016, (PI / 2, 0, 0))
    for k in range(8):
        a = PI * k / 4
        K.tube("spk", [(.06 * math.cos(a), 0, .06 * math.sin(a)), (.56 * math.cos(a), 0, .56 * math.sin(a))], .020, O.WOOD(0), WH)
    cyl(BRAS(), WH, (0, 0, 0), .075, .10, (PI / 2, 0, 0))
    hb(O.WOOD(1), None, (-.45, 5.75, .45), (.10, .10, .45), bevel=.02)
    for i, (x, y) in enumerate(((2.35, 6.1), (3.0, 5.8), (2.75, 6.35))):
        V.lathe("brl", [(0, 0), (.24, 0), (.31, .30), (.24, .62), (0, .62)], O.WOOD(1), None, n=30).location = (x, y, 0)
        for h in (.12, .50):
            ring(BRAS(), None, (x, y, h), .285, .014)
    f = folk("mason", (-.45, 6.15, 0), 0, 1.05)
    cyl(PETR(), f.H, (0, .02, .34), .25, .10, n=50)
    hb(INK(), f.H, (0, -.22, .30), (.16, .10, .012), bevel=.01)
    D = deed(None, (0, 0, 0), .8)
    b = owner()
    CH = Chair()
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        Se.o.location.z = -.8 + .12 * math.sin(1.2 * t)
        WH.rotation_euler = (0, .5 * math.sin(1.4 * t), 0)
        x = lerp(2.9, .95, ease(seg(u, 0, .32)))
        mv = 1 - seg(u, .28, .34)
        bu(T, t, lt, b, x, 4.75, -.40, z=.07 * abs(math.sin(9 * t)) * mv, look=(-.8, .6), wide=1.1, brow=-.7, tilt=-.14 * mv + .06 * math.sin(6 * t), arms=(1.3, 1.75 + .15 * math.sin(9 * t)), blink=lt - 1.3)
        CH.put((x + .42, 5.0, .74 + .07 * abs(math.sin(9 * t)) * mv), PI / 2, .95, .85, (0, -PI / 2 + .2))
        D.location = (x + .40, 4.42, .95)
        D.rotation_euler = (0, .08 * math.sin(5 * t), .25)
        pk = ease(seg(u, .55, .68))
        f.pose(t, (lerp(.7, -.3, pk), lerp(-.3, -.9, pk)), 1.0, .8, .25 * (1 - pk), .30 * pk, .05 * math.sin(2 * t), .05, blink=lt - 1.7, a=(lerp(.42, .36, pk), lerp(-.50, -.18, pk), lerp(.98, .62, pk)), b=(-.42, -.50, 1.02))
        dolly(u, (-1.0, .55, 1.1), (.55, .75, 1.4), (.10, 5.2, 1.08), (.25, 5.2, 1.05), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_drum(S, T):
    """A counter of years: four brass drums as large as mill wheels spin backwards, 2012, 1999, 1950... and slam to a stop at 1876; Ziad pulls the brake with his whole weight; sparks; a small engine and a paper balloon of that time roll by behind."""
    P.air("room50", 1.3)
    room(3, 8.0, 41)
    FR = K.empty("frm", (.35, 6.3, 1.5))
    hb(O.WOOD(1), FR, (0, .05, .82), (1.95, .40, .10), bevel=.03)
    hb(O.WOOD(1), FR, (0, .05, -.82), (1.95, .40, .10), bevel=.03)
    for q in (-1, 1):
        hb(BRAS(), FR, (q * 1.95, .05, 0), (.08, .42, .92), bevel=.03)
    DR = []
    for k in range(4):
        E = K.empty("drm", (-1.38 + .92 * k, .55, 0), FR)
        cyl(IVOR(), E, (0, 0, 0), .86, .80, (0, PI / 2, 0), n=90)
        for q in (-1, 1):
            ring(BRAS(), E, (q * .41, 0, 0), .87, .03, (0, PI / 2, 0))
        for d in range(10):
            a = 2 * PI * d / 10
            G_ = K.empty("dgt", (0, 0, 0), E)
            G_.rotation_euler = (a, 0, 0)
            U.number(str(d), .62, INK() if k != 3 else S0.TOM(), G_, (0, -.868, 0), ext=.012)
        DR.append((E, (1, 8, 7, 6)[k], (2, 0, 1, 2)[k], k))
    z = ziad((0, 0, 0))
    LV = K.empty("lvr", (-2.05, 5.5, .1))
    cyl(STEEL(), LV, (0, 0, .62), .035, 1.24)
    ball(S0.TOM(), LV, (0, 0, 1.28), .085)
    SP_ = [(ball(glow("a_spa", (1, .72, .26), 3.), None, (0, 0, -9), .02), i) for i in range(26)]
    b = owner()
    keylight(1.25, (0, 2.6, 1.8))

    def anim(t, lt, u):
        for E, d1, d0, k in DR:
            st = .40 + .10 * (3 - k) * .6 + .0
            q = seg(u, .04, .46 + .045 * k)
            n = (3, 6, 10, 14)[k]
            v = 1 - (1 - q) ** 1.6
            a0 = d0 - (n * 10 + ((d0 - d1) % 10)) * v
            bmp = .10 * math.exp(-9 * max(0, u - (.46 + .045 * k))) * math.sin(60 * (u - .46)) * (q >= 1)
            E.rotation_euler = (-(2 * PI / 10) * (a0 + bmp), 0, 0)
            assert st
        br = ease(seg(u, .30, .62))
        LV.rotation_euler = (0, lerp(.35, -.45, br), 0)
        hx = -2.05 + 1.2 * math.sin(lerp(.35, -.45, br))
        z.location = (lerp(-1.55, -2.05, br) - .0, 4.95, 0)
        zi(T, t, z, (hx - z.location.x + .06, -.0 + .28, 1.18, .1, .1), (hx - z.location.x - .10, .28, 1.05, .1, .1), 1, yaw=.3, pitch=.0, lean=-.08 - .12 * br, brows=.9, blink=lt - 1.2)
        for o, i in SP_:
            e = (2.2 * t + i / 26) % 1
            r = random.Random(i)
            on = .32 < u < .64
            o.location = (-1.55 + 3.8 * r.random(), 5.65 - .5 * e, .72 + .5 * e * r.random() - .6 * e * e) if on else (0, 0, -9)
            o.scale = (.016 * (1 - e) + .004,) * 3
        bu(T, t, lt, b, 2.35, 4.85, -.55, z=.10 * abs(math.sin(6 * t)) * seg(u, .62, .66), look=(-.7, .8), wide=1.3, brow=1.1, tilt=.06 * math.sin(4 * t), arms=(1.5, 2.2), blink=lt - 1.8)
        dolly(u, (-.95, .55, 1.05), (.55, .15, 1.55), (.10, 5.8, 1.35), (.15, 5.8, 1.40), lerp(23, 24, u), (-.05, .04))
        return {}
    return anim


def s_unborn(S, T):
    """A family album of robots: 1876: on a velvet cushion under a glass bell lie a single screw, a cork and a tea spoon: his great-grandparents; Burghi touches the glass, sentimental, and compares the spoon with his arm."""
    P.air("nite50", 1.5)
    room(0, 8.2, 43)
    hb(O.WOOD(1), None, (-.35, 5.4, .42), (.85, .62, .42), bevel=.05)
    ball(S0.TOM(), None, (-.35, 5.4, .90), (.62, .48, .13))
    for q in (-1, 1):
        for w in (-1, 1):
            K.prim("cone", "tsl", MUST(), None, loc=(-.35 + q * .58, 5.4 + w * .42, .88), radius1=.05, radius2=.01, depth=.13, vertices=16)
    N0.screw(None, (-.58, 5.30, 1.22), 1.5)
    V.lathe("crk", [(0, 0), (.075, 0), (.095, .20), (0, .20)], K.pbr("a_crk", (.55, .36, .17), .95, bump=1.5, bscale=20), None, n=30).location = (-.34, 5.25, 1.02)
    SN = K.empty("spn", (-.08, 5.30, 1.06))
    ball(STEEL(), SN, (0, 0, .36), (.085, .022, .12))
    K.tube("spn", [(0, 0, .26), (0, 0, 0)], .016, STEEL(), SN)
    V.lathe("bel", [(.66, 0), (.66, .55), (.55, .92), (.30, 1.14), (0, 1.20)], K.pbr("a_gbl2", (.85, .9, .72), .03, alpha=.06, coat=1.), None, n=80).location = (-.35, 5.4, .86)
    ball(BRAS(), None, (-.35, 5.4, 2.10), .05)
    ring(BRAS(), None, (-.35, 5.4, .87), .66, .025)
    b = owner()
    CH = Chair()
    for x in (-1.9, 1.35):
        FRM = K.empty("frm", (x, 7.6, 2.2))
        ring(BRAS(), FRM, (0, 0, 0), .42, .05, (PI / 2, 0, 0))
        cyl(IVOR(), FRM, (0, .02, 0), .41, .03, (PI / 2, 0, 0), n=60)
        if x < 0:
            V.lathe("ktl", [(0, 0), (.16, 0), (.20, .10), (.14, .24), (0, .27)], BRAS(), FRM, n=30).location = (0, -.08, -.18)
            ball(INK(), FRM, (-.06, -.27, .0), .018)
            ball(INK(), FRM, (.06, -.27, .0), .018)
        else:
            cyl(COPP(1), FRM, (0, -.06, -.05), .17, .10, (PI / 2, 0, 0))
            for q in (-1, 1):
                ball(IVOR(), FRM, (q * .065, -.13, .0), .042)
                ball(INK(), FRM, (q * .065, -.165, .0), .018)
    L_ = K.light("SPOT", (-.35, 4.6, 4.2), 320, (1, .82, .50), .2)
    L_.rotation_euler = (.24, 0, 0)
    keylight(1.0, (0, 2.6, 1.6))
    assert L_

    def anim(t, lt, u):
        k = ease(seg(u, .0, .25))
        c = ease(seg(u, .50, .64))
        SN.rotation_euler = (0, .12 * math.sin(4 * t) * c, 0)
        SN.location.z = 1.06 + .04 * abs(math.sin(4 * t)) * c
        bu(T, t, lt, b, lerp(2.1, .85, k), 4.95, -.55 + .3 * c, z=0, look=(-.7, lerp(.0, .3, c)), wide=1.15 + .3 * c, brow=lerp(.3, 1.2, c), tilt=-.16 * k + .10 * c, nod=.12 * k, arms=(1.2, lerp(1.9, 2.6 + .1 * math.sin(4 * t), c)), blink=lt - 1.4)
        CH.put((lerp(2.5, 1.27, k), 5.2, .74), PI / 2, .95, .85, (0, -PI / 2 + .2))
        dolly(u, (-.85, .75, 1.55), (.45, 1.35, 1.35), (.05, 5.4, 1.32), (.10, 5.4, 1.28), lerp(24, 28, u), (.04, -.04))
        return {}
    return anim


def s_breakers(S, T):
    """From the mast: far off white breakers in a row, and behind them low yellow backs that come up and go under again: sand? In the crow's nest a sailor and Ziad lean out side by side with spy glasses; everything sways."""
    P.air("eve50", 1.4)
    SK = mapsky(24., 59, warm=True)
    Se = Sea(1., (3.5, 23), (-15, 15), (130, 70))
    SB = []
    for i in range(4):
        a, r = M0.coast(i + 3, 40)
        f = np.linspace(0, 1, 8)
        R_ = np.outer(1 - f ** 1.6, r) / .46
        o = K.mesh("sbk", np.stack([(1.5 + .5 * (i % 2)) * R_ * np.cos(a), .5 * R_ * np.sin(a), np.repeat(.42 * np.sin(PI / 2 * f)[:, None], 40, 1) - .10], -1).reshape(-1, 3), [(j * 40 + k, j * 40 + (k + 1) % 40, (j + 1) * 40 + (k + 1) % 40, (j + 1) * 40 + k) for j in range(7) for k in range(40)], SND(), None)
        SB.append((o, -4.2 + 2.9 * i, 12.6 + .7 * (i % 2), i))
    FO = [(ball(K.pbr("a_fom", (.92, .84, .60), .7), None, (0, 0, -9), .05), random.Random(i).uniform(-6, 6.4), random.Random(i + 99).random()) for i in range(110)]
    NS = K.empty("nst", (0, 0, 0))
    cyl(O.WOOD(1), NS, (0, .25, -.5), .10, 5)
    V.lathe("nst", [(0, 0), (.62, 0), (.74, .55), (.70, .55), (.60, .05), (0, .04)], O.WOOD(1), NS, n=60)
    for h in (.12, .50):
        ring(BRAS(), NS, (0, 0, h), .66 + .12 * h, .022)
    z = ziad((0, 0, 0))
    f = folk("clerk2", (0, 0, 0), 0, .92)
    TB = []
    for _ in range(2):
        E = K.empty("tel", (0, 0, 0))
        cyl(BRAS(), E, (0, 0, 0), .040, .20, (PI / 2, 0, 0))
        cyl(LEATHER(), E, (0, -.17, 0), .052, .18, (PI / 2, 0, 0))
        TB.append(E)
    keylight(1.15, (0, 2.2, 3.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        for o, x, y, i in SB:
            o.location = (x, y, -.30 + .30 * math.sin(.9 * t + 1.6 * i) + .1)
        for o, x, p in FO:
            e = (.55 * t + p) % 1
            o.location = (x + .3 * e, 11.4 - .4 * e + .35 * math.sin(3 * x), float(Se.h(x, 11.2, t)) + .05 + .50 * math.sin(PI * e) * (.4 + p))
            o.scale = (.05 + .09 * math.sin(PI * e),) * 3
        sw = .10 * math.sin(1.3 * t)
        cx, cz = .25 + 1.6 * sw, 1.72
        NS.location, NS.rotation_euler = (cx, 4.6, cz), (0, sw, 0)
        z.location = (cx - .30, 4.62, cz + .06)
        zi(T, t, z, (.55, -.10, 1.34, .1, .3), (.02, -.38, 1.44, -.1, .3), 1, yaw=.45, pitch=.04, tilt=sw, lean=.06, brows=.9, blink=lt - 1.)
        f.R.location, f.R.rotation_euler = (cx + .34, 4.60, cz + .06), (0, sw, -.35)
        f.pose(t, (-.5, 0), 1.3, 1., -.3, .05, .05 * math.sin(3 * t), .05, blink=lt - 1.9, a=hnd(1, 2.5 + .2 * math.sin(8 * t)), b=(-.20, -.42, 1.05))
        TB[0].location, TB[0].rotation_euler = (cx - .26, 4.12, cz + 1.52), (0, sw, .5)
        TB[1].location, TB[1].rotation_euler = (cx + .14, 4.16, cz + 1.05), (.2, sw, -.3)
        dolly(u, (-.95, .75, 3.1), (.85, .55, 3.7), (-.10, 6.5, 2.25), (.2, 6.5, 2.05), lerp(22, 21, u), (.07, -.07))
        return {}
    return anim


def s_land(S, T):
    """What Burghi hopes: tiny sailors stand in line on the sand with folding chairs, all in the same tomato stripes, unfold them on command, one is caught in his; then the wave comes and wipes the picture away: only his own chair stays."""
    P.air("sea50", 1.25)
    SK = mapsky(23., 61)
    Se = Sea(.55, (1.2, 20), (-12, 12))
    I_ = isle(None, (.1, 6.4, -.05), 2.0, 2)
    fs = []
    for i in range(4):
        f = folk(("mason", "clerk2", "clerk1", "mason")[i], (-1.35 + .9 * i, 5.75 + .1 * (i % 2), .22), 0, .62)
        cyl(IVOR(), f.H, (0, .02, .36), .24, .09, n=50)
        ball(S0.TOM(), f.H, (0, .02, .44), .05)
        fs.append((f, Chair(), i))
    b = owner()
    CH = Chair()
    WV = K.mesh("wvv", np.zeros((60 * 12, 3)), OK.grid(60, 12), WAT(), None)
    keylight(1.2, (0, 2.6, 1.6))
    assert I_

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        g = ease(seg(u, .74, .92))
        for f, c, i in fs:
            f.R.location.z = .22 - 1.6 * g
            op = ease(seg(u, .22 + .06 * i, .32 + .06 * i))
            st = i == 2
            f.pose(t, (.5 * math.sin(2 * t + i), 0), 1.2, .8, 0, 0, .10 * math.sin(6 * t) * st, 0, blink=lt - i, a=hnd(1, lerp(1.2, 2.6, op) + .1 * math.sin(7 * t + i), -.2), b=hnd(-1, lerp(1.2, 2.6, op) + .1 * math.sin(7 * t + i), -.2), bob=.05 * abs(math.sin(5 * t + i)) * op)
            c.put((-1.35 + .9 * i, 5.25 + .1 * (i % 2), .20 - 1.6 * g + (.40 if st else 0)), .15, .72, .9 - (.9 * op if not st else .9 * (.5 + .5 * math.sin(7 * t)) * op), (0, .3 * math.sin(6 * t) * st))
        I_.location.z = -.05 - 1.5 * g
        a, h = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(0, 1, 12))
        q = seg(u, .66, .98)
        A.put(WV, np.stack([7.5 * a, lerp(9.5, 2.0, q) - 1.1 * h ** 2 * math.sin(PI * q) + .25 * np.sin(3 * a), -.10 + (1.05 * math.sin(PI * q)) * h + .05 * np.sin(9 * a + 5 * t) * h], -1).reshape(-1, 3))
        if not 0 < q < 1:
            WV.location.z = -9
        else:
            WV.location.z = 0
        h_ = float(Se.h(2.2, 4.6, t))
        bu(T, t, lt, b, 2.15, 4.7, -.6, z=max(.12, h_ + .12) + .08 * abs(math.sin(6 * t)), look=(-.8, .1), wide=1.3, brow=lerp(1., .5, g), tilt=.1 * math.sin(4 * t), arms=(1.4, 2.4 + .3 * math.sin(8 * t) * (1 - g)), blink=lt - 1.6)
        CH.put((2.62, 4.95, .86), PI / 2, .95, .85, (0, -PI / 2 + .2))
        dolly(u, (-.9, .35, 1.0), (.75, .55, 1.45), (.10, 5.5, .85), (.45, 5.5, .90), lerp(22, 24, u), (-.05, .05))
        return {}
    return anim


def s_log(S, T):
    """The captain's cabin by lamp light: a hand with a quill as long as an oar writes one short line in a huge book, taps a full stop, a drop of ink; the book is shut with a bang; the ship leaves through the window behind, already small."""
    P.air("room50", .95)
    hb(O.WOOD(1), None, (0, 7.6, 2.3), (5, .10, 2.4), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (5, 4, .05), bevel=0)
    for i in range(3):
        x = -1.35 + 1.35 * i
        hb(BRAS(), None, (x, 7.48, 2.35), (.60, .04, .80), bevel=.03)
        hb(glow("a_wsk", (.95, .60, .22), .9), None, (x, 7.43, 2.35), (.53, .02, .73), bevel=0)
        hb(PETR(), None, (x, 7.40, 1.88), (.53, .02, .26), bevel=0)
        hb(BRAS(), None, (x, 7.37, 2.35), (.012, .01, .73), bevel=0)
    SM = Hull("old")
    hb(O.WOOD(1), None, (0, 5.3, .74), (1.9, .85, .06), bevel=.03)
    BK = []
    for q in (-1, 1):
        G_ = K.empty("bkh", (0, 5.05, .83))
        hb(LEATHER(), G_, (q * .48, 0, 0), (.50, .47, .018), bevel=.01)
        hb(IVOR(), G_, (q * .46, 0, .035), (.45, .43, .022), bevel=.006)
        if q < 0:
            for j in range(9):
                hb(INK(), G_, (q * .47, .33 - .08 * j, .058), (.36 - .05 * ((j * 5) % 3), .007, .001), bevel=0)
        BK.append((G_, q))
    f = folk("expert1", (.75, 6.35, 0), .05, 1.12)
    cyl(PETR(), f.H, (0, .02, .36), .27, .10, n=50)
    hb(INK(), f.H, (0, -.24, .31), (.18, .11, .012), bevel=.01)
    QL = K.empty("qil", (0, 0, 0))
    K.tube("qil", [(0, 0, 0), (.10, .05, .30), (.26, .12, .78)], .010, IVOR(), QL)
    a, w = np.meshgrid(np.linspace(0, 1, 12), np.linspace(-1, 1, 5))
    K.mesh("qil", np.stack([.10 + .20 * a + .085 * w * np.sin(PI * (.12 + .88 * a)), .05 + .08 * a, .30 + .56 * a - .04 * np.abs(w)], -1).reshape(-1, 3), OK.grid(12, 5), S0.TOM(), QL)
    LN = [hb(INK(), None, (0, 0, -9), (.016, .010, .002), (0, 0, .3 * math.sin(3 * i)), bevel=0) for i in range(17)]
    DT = cyl(INK(), None, (0, 0, -9), .016, .004)
    LP = K.empty("lmp", (-1.45, 5.55, .80))
    cyl(BRAS(), LP, (0, 0, .05), .13, .10)
    ball(glow("a_lmp2", (1, .74, .36), 1.5), LP, (0, 0, .28), (.09, .09, .15))
    L_ = K.light("POINT", (-1.25, 5.0, 1.45), 55, (1, .76, .42), .1)
    keylight(1.0, (0, 2.6, 1.8))
    assert L_

    def anim(t, lt, u):
        SM.put((lerp(-1.1, 1.75, u), 7.33, 1.98 + .01 * math.sin(2 * t)), 0, .16, (0, .04 * math.sin(2 * t)), t)
        op = 1 - ease(seg(u, .80, .88))
        for G_, q in BK:
            G_.rotation_euler = (0, -q * (1 - op) * PI / 2 * .97, 0)
        n = seg(u, .12, .60)
        for i, o in enumerate(LN):
            o.location = (.14 + .040 * i, 5.12, .890) if (n * 17 > i and op > .95) else (0, 0, -9)
        x = .14 + .040 * 17 * n
        dt = seg(u, .62, .66)
        DT.location = (.14 + .040 * 17.5, 5.12, .890) if dt > .5 and op > .95 else (0, 0, -9)
        up = ease(seg(u, .68, .76))
        QL.location = (x + .012 * math.sin(40 * t) * (0 < n < 1), 5.12 + .012 * math.cos(31 * t) * (0 < n < 1), .895 + .10 * abs(math.sin(PI * dt)) + .5 * up)
        hx, hy, hz = x + .07 - .75, (5.12 - 6.35) + .0, QL.location.z + .18
        f.pose(t, (-.1, -.9 + 1.3 * up), .6 + .3 * up, -.2, .0, .30 * (1 - up), 0, .30 * (1 - up), blink=lt - 1.4, a=(max(-.2, min(.62, hx / 1.12 + .1)), -.62, hz / 1.12), b=(-.40, -.62, .92))
        dolly(u, (-.75, 1.75, 2.15), (.65, 1.35, 1.75), (.25, 5.4, 1.05), (.15, 5.8, 1.22), lerp(27, 24, u), (.05, -.04))
        return {}
    return anim


def s_line(S, T):
    """Burghi stands on the page itself, as small as a mouse, beside the one line, which is as long as a road; he walks it from end to end with his wheel counter, looks under it, lifts its last letter with a lever: nothing underneath."""
    P.air("map50", 1.2)
    hb(IVOR(), None, (0, 9, -.06), (12, 9, .05), bevel=0)
    for i in range(13):
        hb(K.pbr("a_rul", (.46, .52, .30), .9), None, (0, 2.2 + 1.15 * i, -.006), (12, .014, .002), bevel=0)
    hb(S0.TOM(), None, (-4.4, 9, -.005), (.018, 9, .002), bevel=0)
    r = random.Random(8)
    x = -3.6
    ik = K.pbr("a_ink", (.012, .020, .016), .25, coat=.6)
    WD = []
    for w in range(5):
        n = r.randrange(9, 16)
        pts = [(x + .11 * k, 5.6 + .19 * math.sin(2.2 * k + w) * (1.6 if r.random() < .25 else 1), .05) for k in range(n)]
        WD.append(K.tube("wrd", pts, .055, ik, None, [.5] + [1] * (n - 2) + [.4]))
        x += .11 * n + .24
    LT = K.empty("ltr", (x, 5.6, .02))
    K.tube("ltr", [(0, 0, .04), (.16, .16, .04), (.36, .10, .04), (.38, -.12, .04), (.18, -.18, .04), (.05, -.06, .04)], .06, ik, LT)
    cyl(ik, None, (x + .72, 5.52, .02), .10, .05, n=40)
    NB = S0.Book((-.8, 14.5, .4), 3.2)
    Q_ = K.empty("qil", (3.9, 9.5, 0))
    K.tube("qil", [(0, 0, 0), (.3, .4, 1.2), (.9, 1., 3.4)], .07, IVOR(), Q_)
    b = owner()
    LV = K.tube("lev", [(0, 0, 0), (0, 0, .1)], .025, BRAS(), None)
    CH = Chair()
    keylight(1.25, (0, 2.8, 1.8))
    assert NB

    def anim(t, lt, u):
        k = seg(u, .02, .55)
        bx = lerp(-3.4, x - .55, ease(k))
        li = ease(seg(u, .62, .76))
        LT.rotation_euler = (0, -.75 * li, 0)
        LT.location = (x + .38 * (1 - math.cos(.75 * li)), 5.6, .02 + .36 * math.sin(.75 * li))
        bu(T, t, lt, b, bx, 5.0, lerp(.75, .35, seg(k, .9, 1)), z=.04 * abs(math.sin(9 * t)) * (k < 1), look=(.6, -.8 + .3 * li), wide=1.1 + .4 * li, brow=.7 + .5 * li, tilt=.16 * (k < 1) + .22 * li, nod=.2 * li, arms=(lerp(1.3, 1.8, li), 1.2), blink=lt - 1.5)
        CH.put((bx - .40, 5.15, .76), PI / 2, .95, .85, (0, -PI / 2 - .2))
        A.pts(LV, [(bx + .42, 4.85, .95), (x + .02, 5.45, .05 + .1 * li)] if u > .56 else [(0, 0, -9), (0, 0, -9.1)])
        cam((bx + lerp(.9, -.2, u), .75, lerp(1.9, 1.25, u)), (bx + lerp(.55, .35, u), 5.5, .62), lerp(22, 25, u), roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_growline(S, T):
    """The ink line on the page begins to grow: it swells, bends up, closes into the coast of the island, sand fills it, a palm shoots up, waves run round it; candles, one row after another, a whole cake of 136; Ziad blows and they only burn brighter."""
    P.air("nite50", 1.55)
    stars(160, 31, (18, 30))
    hb(IVOR(), None, (0, 8.4, -.06), (9, 6.6, .05), bevel=0)
    for i in range(10):
        hb(K.pbr("a_rul", (.46, .52, .30), .9), None, (0, 2.6 + 1.15 * i, -.006), (9, .012, .002), bevel=0)
    a, r = M0.coast(0, 80)
    LN = K.tube("lin", [(0, 0, k * .1) for k in range(81)], .035, S0.TOM(), None)
    SN_ = K.mesh("snd", np.zeros((80, 3)), [tuple(range(80))], SND(), None, smooth=False)
    P1 = palm(None, (-.95, 6.9, .02), 1.5, .2, 3)
    CN = []
    rr = random.Random(5)
    while len(CN) < 136:
        x, y = rr.uniform(-1.9, 1.9), rr.uniform(-1.0, 1.0)
        th = math.atan2(y / 1.05, x / 2.0)
        q = float(np.interp(th % (2 * PI), a, r)) / .46
        if math.hypot(x / 2.0, y / 1.05) > .84 * q or any((x - c[1]) ** 2 + (y - c[2]) ** 2 < .020 for c in CN):
            continue
        E = K.empty("cnd", (x + .35, 6.6 + y, 0))
        cyl((S0.TOM(), MUST(), PETR(), OLIV())[len(CN) % 4], E, (0, 0, .11), .024, .22, n=12)
        fl = K.prim("uv_sphere", "fla", glow("a_fl", (1, .70, .26), 2.2), E, loc=(0, 0, .27), scale=(.020, .020, .042), segments=10, ring_count=8)
        CN.append((E, x, y, fl))
    CN.sort(key=lambda c: c[1])
    z = ziad((0, 0, 0))
    L_ = K.light("POINT", (.35, 5.8, 1.5), 1, (1, .66, .30), .5)
    keylight(.9, (0, 2.6, 2.))

    def anim(t, lt, u):
        g = ease(seg(u, .04, .30))
        s = np.linspace(0, 1, 81)
        cx = np.interp(s, np.linspace(0, 1, 81), np.append(2.0 * r * np.cos(a) / .46, 2.0 * r[0] / .46))
        cy = np.append(1.05 * r * np.sin(a) / .46, 0)
        lx, ly = 2.2 - 4.4 * s, .03 * np.sin(40 * s)
        A.pts(LN, [tuple(v) for v in np.stack([.35 + lx + (cx - lx) * g, 6.6 + ly + (cy - ly) * g, 0 * s + .02], -1)])
        f = ease(seg(u, .28, .40))
        A.put(SN_, np.stack([.35 + 2.0 * r * np.cos(a) / .46 * f, 6.6 + 1.05 * r * np.sin(a) / .46 * f, 0 * a + .012], -1))
        pq = ease(seg(u, .36, .48))
        P1.scale = (max(.001, 1.5 * pq * (1 + .2 * math.sin(PI * pq))),) * 3
        bl = math.sin(PI * seg(u, .80, .96))
        for i, (E, x, y, fl) in enumerate(CN):
            q = ease(seg(u, .42 + .30 * i / 136, .47 + .30 * i / 136))
            E.scale = (max(.001, q),) * 3
            fl.rotation_euler = (0, .7 * bl + .12 * math.sin(9 * t + i), 0)
            fl.scale = (.020 * (1 + .5 * bl), .020 * (1 + .5 * bl), .042 * (1 + .6 * bl + .15 * math.sin(11 * t + 2 * i)))
        L_.data.energy = 90 * seg(u, .42, .72) * (1 + .5 * bl) + 1
        z.location = (-1.95, 5.6, 0)
        zi(T, t, z, (.42 - .2 * bl, -.34, 1.16 + .14 * bl, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.70, pitch=.12, lean=.05 + .16 * bl, brows=.9, blink=lt - 1.6)
        dolly(u, (.75, .9, 3.1), (-.55, .55, 1.75), (.15, 6.3, .25), (-.10, 6.3, .75), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim
