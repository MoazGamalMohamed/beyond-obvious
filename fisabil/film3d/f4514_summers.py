"""FILM 45, scene 14: the model that refused to die.

Lines: 0 Z they left the model alone in the lake... and switched the motor off! | 1 B poor thing! it will melt before lunch! | 2 Z then came the first summer... and it was hot! | 3 B strange! it is still here! | 4 Z then the second summer... then the third! | 5 B three hot summers! how stubborn it is! | 6 Z and in the end it slept on the floor of the lake... and its pipes are still there! | 7 B I see a small plate under the water! | 8 Z so that every diver knows... that a dream of ice slept here!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "99% Invisible")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_alone)), dict(t0=w(1) - .3, f=live(s_lunch)), dict(t0=w(2) - .3, f=live(s_summer)), dict(t0=w(3) - .3, f=live(s_still)),
            dict(t0=w(4) - .3, f=live(s_years)), dict(t0=w(5) - .3, f=live(s_stubborn)), dict(t0=w(6) - .3, f=live(s_sleep)), dict(t0=w(7) - .3, f=live(s_plate)),
            dict(t0=w(8) - .3, f=live(s_dream))]


class Hut:
    """The model as a person: hull of planks, roof as a hat, eyes in the windows. put(t, loc, rot, melt 0..1, look, wide, brow, blink). melt lets the roof sink and moss and flowers grow."""

    def __init__(self, s=1., moss=0):
        self.E = E = K.empty("hut", (0, 0, 0))
        E.scale = (s,) * 3
        self.B = B = K.empty("hub", (0, 0, 0), E)
        for i in range(7):
            hb(O.WOOD(i % 3), B, (0, -.60 - .02 * i, .09 + .17 * i), (1.25 + .02 * i, .035, .080), bevel=.012)
            for q in (-1, 1):
                hb(O.WOOD((i + 1) % 3), B, (q * (1.26 + .02 * i), 0, .09 + .17 * i), (.035, .60, .080), bevel=.012)
        hb(PYK(), B, (0, 0, .55), (1.20, .56, .55), bevel=.02)
        self.R = R = K.empty("hur", (0, 0, 1.25), B)
        for q in (-1, 1):
            hb(O.WOOD(0), R, (0, q * .36, .25), (1.45, .46, .035), (-q * .55, 0, 0), .01)
            K.mesh("gab", np.array([(q * 1.28, -.62, 0), (q * 1.28, .62, 0), (q * 1.28, 0, .41)]), [(0, 1, 2) if q > 0 else (0, 2, 1)], O.WOOD(2), R)
        for q in (-1, 1):
            hb(INK(), B, (q * .42, -.728, .78), (.23, .012, .24), bevel=.03)
        self.ey = Eyes(B, (0, -.75, .78), 1.75, .24)
        self.MO = K.tube("hmo", [(0, 0, 0)] * 9, .020, INK(), B)
        r = random.Random(4)
        self.G = []
        gm = K.pbr("i_mos", (.10, .26, .035), 1., bump=2., bscale=30)
        for i in range(70 if moss else 0):
            x, f = r.uniform(-1.4, 1.4), r.random()
            y = -.75 + .72 * f
            o = ball(gm, R, (x, y, .05 + .44 * f), (r.uniform(.05, .16), r.uniform(.05, .11), .035))
            self.G.append((o, tuple(o.scale), r.random()))
            if i % 4 == 0:
                o = ball((MUST(), S0.TOM(), CREAM())[i // 4 % 3], R, (x, y - .02, .13 + .44 * f), (.035, .035, .030))
                self.G.append((o, tuple(o.scale), .5 + .5 * r.random()))

    def put(self, t, loc=(0, 5, 0), rot=0., melt=0., look=(0, 0), wide=1., brow=.4, blink=9., smile=.5, moss=0., tilt=0.):
        self.E.location, self.E.rotation_euler = loc, (0, tilt, rot)
        self.R.location = (0, 0, 1.25 - .10 * melt)
        self.R.rotation_euler = (0, .06 * melt, 0)
        self.ey.put(look=look, wide=wide, brow=brow, blink=blink)
        A.pts(self.MO, [(.06 * (i - 4), -.735, .36 - .10 * smile * (1 - ((i - 4) / 4) ** 2)) for i in range(9)])
        for o, s, q in self.G:
            k = ease(max(0, min(1, (moss - .7 * q) / .3)))
            o.scale = tuple(max(.001, v * k) for v in s)


def _summer(y=9., n=30, seed=2, deck=True):
    """The same lake in summer: warm light, green banks, blue-green water."""
    sea = Sea()
    alps(5, (17, 27), 6., None, .82)
    r = random.Random(seed)
    gm = K.pbr("i_gr0", (.075, .27, .045), .95, bump=1., bscale=30)
    for i in range(12):
        q = r.choice((-1, 1))
        ball(gm, None, (q * r.uniform(2.6, 9), y + r.uniform(1, 5), -.1), (r.uniform(1., 2.4), r.uniform(.6, 1.2), r.uniform(.2, .5)))
    for i in range(n):
        q = r.choice((-1, 1))
        fir((q * r.uniform(2.4, 9), y + r.uniform(1, 5), .1), r.uniform(.8, 1.7))
    if deck:
        for i in range(9):
            hb(O.WOOD(i % 3), None, (-1.9 + .24 * i, 2.9, .12), (.112, .72, .025), bevel=.008)
        for x in (-1.8, -.1):
            cyl(O.WOOD(0), None, (x, 2.3, -.2), .05, .8)
    return sea


def s_alone(S, T):
    """The last lamp goes out; the men in fur caps row away in a row, one after the other lifts his cap; a hand turns the brass wheel: the motor hiccups, tok... tok... t; the thing stays behind, eyes growing big, on the wide grey lake."""
    P.air("cold45", 1.05)
    sea = Sea()
    alps(5, (17, 27), 6.)
    r = random.Random(3)
    for i in range(26):
        q = r.choice((-1, 1))
        fir((q * r.uniform(2.6, 9), r.uniform(10, 15), 0), r.uniform(.8, 1.7))
    H_ = Hut(.80)
    LM = glow("i_wnd2", (1, .60, .20), 1.2)
    LP = ball(LM, None, (1.95, 5.4, 1.35), .09)
    K.tube("pol", [(1.95, 5.45, 0), (1.95, 5.45, 1.45)], .025, O.WOOD(1), None)
    ll = K.light("POINT", (1.95, 5.1, 1.35), 40, (1, .66, .28), .1)
    ll.visible_glossy = False
    BT, ff = [], []
    for i, k in enumerate(("mason", "expert1", "clerk1")):
        BT.append(rowboat((0, 0, 0), 0, .8, ((.62, .15, .055), (.72, .40, .06), (.03, .22, .20))[i]))
        ff.append(D0.sci(k, .74))
    z = D0.ziad()
    rb = rowboat((0, 0, 0), 0, 1., (.42, .22, .07))
    keylight(1.0, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .03 * math.sin(1.3 * t)
        off = seg(u, .55, .60)
        LP.scale = (LP_[0] * (1 - .999 * off),) * 3
        ll.data.energy = 40 * (1 - off) * (1 - .5 * (.45 < u < .55) * (math.sin(40 * t) > 0))
        H_.put(t, (.75, 6.0, w - .08), -.10, 0, look=(-.7 * (1 - off), -.2 * (1 - off)), wide=lerp(1., 1.45, seg(u, .6, .75)), brow=lerp(.4, 1.1, seg(u, .6, .75)), blink=lt - 1.1, smile=lerp(.3, -.5, seg(u, .6, .75)))
        for i, (o, f) in enumerate(zip(BT, ff)):
            x = lerp(.35 - .95 * i, -1.35 - 1.3 * i, u)
            y = 4.35 + .35 * i
            ww = .03 * math.sin(1.5 * t + i)
            o.location, o.rotation_euler = (x, y, .02 + ww), (0, .04 * math.sin(1.7 * t + i), PI / 2 + .2)
            c = math.sin(PI * seg(u, .20 + .12 * i, .42 + .12 * i))
            f.R.location, f.R.rotation_euler = (x, y, -.10 + ww), (0, 0, .5)
            f.pose(t, look=(.6, .1), wide=1., brow=.3, yaw=.35, nod=.10 * c, tilt=0, lean=0, talk=0, blink=lt - 1.2 - .3 * i, a=(.30, -.34, .92 + .06 * math.sin(3 * t)), b=(-.24, -.10, lerp(.95, 1.62, c)), bob=0)
        rb.location, rb.rotation_euler = (1.05, 3.25, .02 + w), (0, .04 * math.sin(1.3 * t), -.9)
        z.location = (1.05, 3.2, .12 + w)
        s = math.sin(5 * t)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.40, -.18, 1.42 + .10 * s, -.3, .9), 1, yaw=-.45, brows=.4, blink=lt - .8)
        dolly(u, (.55, -1.45, 1.55), (.15, -1.75, 1.75), (.0, 5, 1.0), (.25, 5, 1.05), 25, (.03, -.03))
        return {}
    LP_ = tuple(LP.scale)
    return anim


def s_lunch(S, T):
    """Burghi on the shore has laid the table: cloth, bell, a black ribbon... a coral one for the mourning, a glass with a straw ready for the melt water, a stop watch; checks; one drop falls: plip; he writes; nothing more comes."""
    P.air("sun44", 1.15)
    sea = _summer()
    H_ = Hut(.86)
    TB = K.empty("tbl", (-.55, 3.0, .14))
    cyl(O.WOOD(1), TB, (0, 0, .28), .035, .55)
    n = 60
    a = np.linspace(0, 2 * PI, n)
    K.mesh("clt", np.concatenate([np.stack([q * np.cos(a) * (1 + w_ * np.sin(9 * a)), q * np.sin(a) * (1 + w_ * np.sin(9 * a)), 0 * a + zz], -1) for q, zz, w_ in ((.001, .57, 0), (.44, .57, 0), (.47, .52, .03), (.50, .34, .07))]), OK.grid(n, 4), CREAM(), TB)
    V.lathe("gls", [(.05, 0), (.055, .01), (.075, .22)], K.pbr("i_gla", (.80, .84, .62), .03, coat=1., alpha=.25), TB, n=40).location = (.20, -.12, .575)
    K.tube("strw", [(.18, -.12, .59), (.24, -.12, .84), (.30, -.13, .88)], .011, S0.TOM(), TB)
    V.lathe("bel", [(.09, 0), (.08, .03), (.05, .08), (0, .10)], O.BRASS(), TB, n=40).location = (-.02, -.26, .575)
    ball(O.BRASS(), TB, (-.02, -.26, .69), .016)
    WT = K.empty("wat", (0, 0, 0))
    cyl(O.BRASS(), WT, (0, 0, 0), .10, .035, (PI / 2, 0, 0), n=40)
    cyl(CREAM(), WT, (0, -.02, 0), .083, .01, (PI / 2, 0, 0), n=40)
    WH = K.empty("wh", (0, -.03, 0), WT)
    hb(INK(), WH, (0, 0, .03), (.006, .002, .036), bevel=0)
    b, ts = agent(hat_=False)
    H2 = bpy.data.objects["b_head"]
    V.lathe("sht", [(.56, -.01), (.55, .0), (.30, .03), (.28, .16), (.20, .22), (0, .23)], K.pbr("i_str", (.66, .43, .13), .9, bump=1., bscale=24), H2, n=70).location = (0, .05, .28)
    DP = ball(ICE(.8), None, (0, 0, -9), (.035, .035, .055))
    RG = ring(CREAM(), None, (0, 0, -9), 1., .02)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .03 * math.sin(1.3 * t)
        H_.put(t, (.95, 6.0, w - .10), -.12, .05, look=(-.6, -.2), wide=1.0, brow=.4, blink=lt - 1.4, smile=.6)
        f = seg(u, .40, .55) ** 2
        DP.location = (-.15, 5.10, lerp(1.0, .02, f)) if .30 < u < .55 else (0, 0, -9)
        q = seg(u, .55, .75)
        RG.location, RG.scale = ((-.15, 5.10, .03) if 0 < q < 1 else (0, 0, -9)), (.05 + .5 * q,) * 3
        l = seg(u, .55, .62)
        bu(T, t, lt, b, -1.15, 2.95, .55, z=.14, look=(lerp(.6, .1, l), lerp(0, -.4, l) + .4 * seg(u, .8, .86)), wide=lerp(1.1, .8, l), brow=.3 + .6 * seg(u, .8, .86), tilt=.05 * math.sin(2 * t), arms=(1.65, 1.0), blink=lt - 1.)
        ts.put(t, 0)
        WT.location, WT.rotation_euler = (-.78, 2.55, 1.18), (0, .1 * math.sin(3 * t), .1)
        WH.rotation_euler = (0, 5 * lt, 0)
        dolly(u, (-.55, -.95, 1.35), (.05, -1.15, 1.40), (-.05, 4.2, 1.0), (.05, 4.2, 1.02), 26, (-.04, .04))
        return {}
    return anim


def s_summer(S, T):
    """July: the sun with a sweat band presses down; butter runs, a candle bows, a crow fans itself, the thermometer jumps out of its glass; Ziad in the water to his chin; only the thing knits on a scarf... whistles, in the midst of it."""
    P.air("sun44", 1.3)
    sea = _summer(deck=False)
    H_ = Hut(.92)
    SU = K.empty("sun", (-1.25, 9.0, 3.05))
    ball(glow("i_sn4", (1, .60, .12), 1.1), SU, (0, 0, 0), .62)
    RY = []
    for i in range(14):
        E = K.empty("ray", (0, 0, 0), SU)
        E.rotation_euler = (0, i * 2 * PI / 14, 0)
        K.prim("cone", "ray", MUST(), E, loc=(0, 0, .88), radius1=.10, radius2=.01, depth=.36, vertices=4)
        RY.append(E)
    ey = Eyes(SU, (0, -.60, .08), 1.7)
    hb(S0.TOM(), SU, (0, -.02, .38), (.56, .56, .07), bevel=.06)
    MO = K.tube("smo", [(-.18 + .045 * i, -.60, -.20 - .09 * (1 - (i / 4 - 1) ** 2)) for i in range(9)], .025, INK(), SU)
    z = D0.ziad()
    RG = ring(S0.TOM(), None, (0, 0, 0), .42, .11)
    CD = K.empty("cnd", (1.35, 3.0, 0))
    hb(O.WOOD(1), CD, (0, 0, .22), (.34, .26, .03), bevel=.01)
    for q in (-1, 1):
        cyl(O.WOOD(0), CD, (q * .25, 0, 0), .03, .45)
    CN = K.tube("cnd", [(0, 0, 0)] * 8, .055, CREAM(), CD, [1.1] * 8)
    BU = ball(K.pbr("i_btt", (.88, .60, .13), .3, coat=.8), CD, (-.18, -.05, .30), (.10, .08, .07))
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .03 * math.sin(1.3 * t)
        s = math.sin(3 * t)
        for i, E in enumerate(RY):
            v = 1 + .14 * math.sin(6 * t + 2.2 * i)
            E.scale = (1, 1, v)
        SU.rotation_euler = (0, .06 * s, 0)
        SU.location = (-1.25, 9.0, lerp(3.6, 2.75, ease(seg(u, .0, .45))))
        ey.put(look=(.6, -.5), wide=lerp(1., .65, seg(u, .3, .5)), brow=-.8, blink=lt - 1.6)
        H_.put(t, (.55, 6.2, w - .08), -.08 + .03 * s, .10, look=(-.4, .5 * seg(u, .5, .6)), wide=.75, brow=.2, blink=lt - 1.1, smile=.8, tilt=.02 * s)
        z.location = (-.85, 3.55, -.92 + .5 * w)
        zi(T, t, z, (.42, -.20, 1.12 + .03 * s, .3, .6), (-.42, -.20, 1.12 - .03 * s, -.3, .6), 1, yaw=.35, tilt=.05 * s, brows=.5, blink=lt - .8)
        RG.location = (-.85, 3.55, .10 + .5 * w)
        k = ease(seg(u, .15, .9))
        A.pts(CN, [(.10 + .22 * k * (i / 7) ** 2, 0, .25 + .055 * i * (1 - .45 * k * (i / 7)) - .16 * k * (i / 7) ** 4) for i in range(8)])
        BU.scale = (.10 * (1 + 1.1 * k), .08 * (1 + .9 * k), .07 * (1 - .8 * k))
        BU.location = (-.18, -.05, .30 - .04 * k)
        dolly(u, (-.35, -1.35, 1.55), (.15, -1.15, 1.35), (.0, 5, 1.32), (.02, 5, 1.15), 25, (-.04, .04))
        return {}
    return anim


def s_still(S, T):
    """Autumn leaves fall; Burghi rows round the thing, taps: solid; rubs his eyes, rubs the window: two eyes look back very near: he falls backwards into the boat, only the wheel is seen; the thing giggles."""
    P.air("warm45", 1.25)
    sea = _summer(10., 30, 4, False)
    H_ = Hut(.98)
    rb = rowboat((0, 0, 0), 0, 1., (.62, .15, .055))
    b, ts = agent()
    r = random.Random(4)
    LF = []
    for i in range(40):
        o = ball((S0.TOM(), MUST(), LEATHER())[i % 3], None, (0, 0, 0), (.06, .045, .006))
        LF.append((o, r.uniform(-2.4, 2.4), r.uniform(2.6, 6.5), r.random(), r.uniform(.10, .22)))
    PL = Puffs(10, (.62, .72, .52), .12)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .03 * math.sin(1.3 * t)
        k = ease(seg(u, .0, .30))
        e = seg(u, .56, .60)
        f = ease(seg(u, .60, .70))
        H_.put(t, (.45, 5.6, w - .10 + .03 * abs(math.sin(16 * t)) * (u > .72)), -.10, .2, look=(-.45, -.35), wide=lerp(.0, 1.25, e), brow=.8, blink=0 if u < .56 else (u - .8) * 6, smile=.5 + .5 * e)
        bx = lerp(-2.4, -.62, k)
        rb.location, rb.rotation_euler = (bx, 3.95, .02 + w), (0, .05 * math.sin(1.4 * t) - .22 * math.sin(PI * f), 1.2)
        kn = max(0, math.sin(18 * t)) * (.32 < u < .44)
        rub = math.sin(12 * t) * (.46 < u < .56)
        bu(T, t, lt, b, bx + .02 - .35 * f, 3.85, .85, z=.16 + w - .45 * f, look=(.6, 0), wide=lerp(.95, 1.6, e), brow=lerp(.2, 1.2, e), tilt=-1.05 * f, arms=(1.7 + .35 * kn + .15 * rub, lerp(1.2, 2.8, f)), blink=lt - .7)
        ts.put(t, f)
        for o, x, y, p, v in LF:
            g = (v * t + p) % 1
            o.location = (x + .25 * math.sin(5 * g + 9 * p), y, max(.03, 3.0 * (1 - g)))
            o.rotation_euler = (3 * g + p, 5 * g, 9 * p)
        dolly(u, (-.65, -.75, 1.45), (.05, -.45, 1.40), (-.10, 4.8, .95), (-.05, 4.8, .92), 26, (-.04, .05))
        return {}
    return anim


def s_years(S, T):
    """The year as a carousel: sun, leaves, snow, sun, leaves, snow, sun; the thing in the middle does not move, only grows moss, flowers, a stork's nest, a beard of icicles... and off again; calendar sheets fly like gulls."""
    P.air("sun44", 1.15)
    sea = Sea()
    alps(5, (17, 27), 6., None, .75)
    gm = K.pbr("i_gr0", (.075, .27, .045), .95, bump=1., bscale=30)
    DS = K.empty("dsk", (.0, 6.6, 0))
    r = random.Random(4)
    sm = K.pbr("i_snw", (.74, .80, .64), .8, sss=.3)
    for i in range(54):                                                                      # a ring of trees round the lake: green third, orange third, white third
        a = i * 2 * PI / 54 + r.uniform(-.04, .04)
        k = int((a % (2 * PI)) / (2 * PI / 3)) % 3
        R = r.uniform(3.6, 5.4)
        p = (R * math.cos(a), R * math.sin(a), 0)
        s = r.uniform(.8, 1.4)
        if k == 1:
            cyl(O.WOOD(0), DS, (p[0], p[1], .35 * s), .06 * s, .7 * s)
            for j in range(4):
                ball((S0.TOM(), MUST(), LEATHER())[(i + j) % 3], DS, (p[0] + r.uniform(-.2, .2) * s, p[1] + r.uniform(-.2, .2) * s, (.85 + .2 * r.random()) * s), .28 * s)
        else:
            cyl(O.WOOD(0), DS, (p[0], p[1], .15 * s), .06 * s, .4 * s)
            for j in range(4):
                K.prim("cone", "fr2", sm if k == 2 else K.pbr("i_fr2", (.030, .16, .060), .9), DS, loc=(p[0], p[1], (.45 + .32 * j) * s), radius1=(.45 - .09 * j) * s, radius2=.03 * s, depth=.46 * s, vertices=12)
        ball((gm, LEATHER(), sm)[k], DS, (p[0] * 1.0, p[1] * 1.0, -.12), (.65, .65, .20))
    H_ = Hut(.92, 1)
    NS = K.empty("nst", (.55, 0, .52), H_.R)
    for i in range(18):
        a = i * PI / 9
        K.tube("nst", [(.17 * math.cos(a), .17 * math.sin(a), .02 * (i % 3)), (.17 * math.cos(a + .9), .17 * math.sin(a + .9), .03 + .02 * (i % 2))], .016, O.WOOD(i % 3), NS)
    ball(CREAM(), NS, (0, 0, .18), (.13, .18, .12))
    K.tube("stk", [(0, -.12, .22), (0, -.20, .38), (0, -.17, .52)], .035, CREAM(), NS)
    ball(CREAM(), NS, (0, -.18, .55), .06)
    BK = K.prim("cone", "stk", S0.TOM(), NS, loc=(0, -.33, .54), rot=(PI / 2, 0, 0), radius1=.022, radius2=.004, depth=.24, vertices=12)
    PG = [K.empty("pag", (0, 0, 0)) for _ in range(22)]
    for i, E in enumerate(PG):
        hb(CREAM(), E, (0, 0, 0), (.10, .003, .12), bevel=0)
        hb(S0.TOM(), E, (0, -.004, .09), (.10, .003, .03), bevel=0)
        for j in range(3):
            hb(INK(), E, (0, -.005, .02 - .04 * j), (.07, .002, .006), bevel=0)
    keylight(1.15, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .03 * math.sin(1.3 * t)
        k = 2.0 * (u + .15 * math.sin(2 * PI * u) / (2 * PI) * 0)
        DS.rotation_euler = (0, 0, 2 * PI * k + PI / 6 + PI * 1.17)
        g = seg(u, .02, .9)
        H_.put(t, (0, 6.4, w - .10), .05 * math.sin(2 * t), .3 * u, look=(.5 * math.sin(4 * t), .2), wide=.95, brow=.4, blink=lt * 1.3 % 2.2 - .6, smile=.7, moss=g)
        n = ease(seg(u, .36, .44))
        NS.scale = (max(.001, n),) * 3
        for i, E in enumerate(PG):
            f = (.55 * t + i / 22) % 1
            E.location = (lerp(-2.6, 2.6, f), 4.2 + .8 * math.sin(3 * i), 1.0 + 1.1 * math.sin(PI * f) + .35 * math.sin(5 * i))
            E.rotation_euler = (2 * math.sin(4 * f + i), 3 * f + i, .8 * math.sin(6 * f + i))
        dolly(u, (.45, -.75, 1.85), (-.15, -.25, 1.65), (.0, 6, .98), (0, 6, .95), 26, (.04, -.04))
        return {}
    return anim


def s_stubborn(S, T):
    """Arm wrestling on a barrel: the sun with its last ray against a plank arm of the thing; both tremble; the sun sweats, pales, goes down behind the mountain with a hiss; Burghi as referee lifts the plank: winner."""
    P.air("sun44", 1.2)
    sea = _summer(11., 30, 6, False)
    H_ = Hut(.98)
    cyl(O.WOOD(1), None, (-.38, 4.55, .38), .32, .76, n=50)
    for zz in (.15, .62):
        ring(O.BRASS(), None, (-.38, 4.55, zz), .325, .018)
    SU = K.empty("sun", (0, 0, 0))
    ball(glow("i_sn4", (1, .60, .12), 1.1), SU, (0, 0, 0), .52)
    RY = []
    for i in range(14):
        E = K.empty("ray", (0, 0, 0), SU)
        E.rotation_euler = (0, i * 2 * PI / 14, 0)
        K.prim("cone", "ray", MUST(), E, loc=(0, 0, .74), radius1=.085, radius2=.01, depth=.30, vertices=4)
        RY.append(E)
    ey = Eyes(SU, (0, -.50, .06), 1.45)
    MO = K.tube("smo", [(0, 0, 0)] * 9, .022, INK(), SU)
    AR = K.tube("sar", [(0, 0, 0)] * 8, .06, MUST(), None, [1.3, 1.1, 1, 1, 1, 1, 1.1, 1.4])
    A2 = K.tube("har", [(0, 0, 0)] * 8, .065, O.WOOD(1), None, [1.2, 1, 1, 1, 1, 1, 1.1, 1.5])
    SW = [ball(ICE(.8), None, (0, 0, -9), (.028, .024, .045)) for _ in range(6)]
    b, ts = agent()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .02 * math.sin(1.3 * t)
        win = ease(seg(u, .58, .66))
        sk = ease(seg(u, .70, .92))
        tr = .03 * math.sin(34 * t) * (1 - win)
        SU.location = (-1.65, 5.2 + 1.5 * sk, 1.25 - 1.9 * sk)
        for i, E in enumerate(RY):
            E.scale = (1, 1, max(.2, 1 + .14 * math.sin(6 * t + 2.2 * i) - .5 * win))
        ey.put(look=(.7, -.2), wide=lerp(.8, 1.5, win), brow=lerp(-.9, 1., win), blink=9)
        A.pts(MO, [(-.14 + .035 * i, -.51, -.18 + (.05 if win > .5 else -.03) * (1 - (i / 4 - 1) ** 2)) for i in range(9)])
        H_.put(t, (1.25, 5.9, w - .10), -.35, .2, look=(-.7, -.1), wide=lerp(.65, 1.15, win), brow=lerp(-.8, .8, win), blink=lt - 2.2, smile=lerp(-.2, 1., win))
        a = lerp(.12 * math.sin(3 * t) + tr, -1.35, win)
        el = Vector((-.38, 4.45, .80))
        hd = el + Vector((.46 * math.sin(a), 0, .46 * math.cos(a)))
        s0 = Vector(SU.location) + Vector((.45, -.2, -.05))
        h0 = Vector((.62, 4.95, .80))
        up = ease(seg(u, .70, .80))
        hd2 = hd.lerp(Vector((-.30, 4.2, 1.72)), up)
        gone = sk > .05
        A.pts(AR, [s0.lerp(el + Vector((-.16, 0, .0)), i / 4) if i < 5 else (el + Vector((-.16, 0, 0))).lerp(hd, (i - 4) / 3) for i in range(8)] if not gone else [s0 + Vector((.05 * i, 0, -.02 * i)) for i in range(8)])
        A.pts(A2, [h0.lerp(el + Vector((.16, 0, .0)), i / 4) if i < 5 else (el + Vector((.16, 0, 0))).lerp(hd2, (i - 4) / 3) for i in range(8)])
        for i, o in enumerate(SW):
            f = (1.2 * t + i / 6) % 1
            q = 1 if i % 2 else -1
            o.location = (SU.location[0] + q * (.45 + .25 * f), 4.6, SU.location[2] + .30 - .6 * f * f) if u < .8 else (0, 0, -9)
        l = seg(u, .70, .78)
        bu(T, t, lt, b, -.55, 3.15, .15 + .3 * l, look=(lerp(.2 * math.sin(6 * t), 0, l), lerp(.2, 0, l)), wide=1.3, brow=.9, tilt=.05 * math.sin(6 * t), arms=(lerp(1.6, 2.75, l), 1.2), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (.45, -.95, 1.55), (-.05, -1.15, 1.50), (-.10, 4.8, 1.08), (-.05, 4.8, 1.08), 26, (.05, -.04))
        return {}
    return anim


def _under():
    """The floor of the lake: sand, stones, weeds, light from above."""
    hb(K.pbr("i_deep", (.012, .115, .098), .9), None, (0, 13, 2), (12, .05, 7), bevel=0)
    n = 50
    x, y = np.meshgrid(np.linspace(-6, 6, n), np.linspace(.5, 12.5, n))
    K.mesh("snd", np.stack([x, y, .08 * np.sin(1.3 * x + .7 * y) + .05 * np.sin(2.9 * y - x) + .02 * np.sin(9 * y + 3 * np.sin(x))], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("i_sdl", (.24, .30, .17), .95, bump=.8, bscale=30), None)
    r = random.Random(6)
    for i in range(24):
        s = r.uniform(.08, .32)
        K.prim("ico_sphere", "stn", K.pbr("i_stl", (.10, .19, .14), .9, bump=1., bscale=6), None, loc=(r.uniform(-3.5, 3.5), r.uniform(4.6, 9), .3 * s), radius=1, subdivisions=2, scale=(s * 1.3, s, s * .7), rot=(0, 0, r.random() * 3))
    WD = []
    for i in range(26):
        q = r.choice((-1, 1))
        p = (q * r.uniform(1.3, 3.6), r.uniform(3.4, 9.), 0)
        WD.append((K.tube("wed", [(0, 0, 0)] * 8, .05, K.pbr("i_wed%d" % (i % 2), ((.05, .24, .05), (.12, .30, .04))[i % 2], .6), None, [1, 1, 1, .9, .8, .6, .4, .1]), p, r.uniform(.7, 1.7), r.uniform(0, 6)))
    for i in range(3):
        l = K.light("SPOT", (-1.5 + 1.5 * i, 4 + i, 6), 500, (.70, 1, .72), .3)
        l.data.spot_size = .35
        l.rotation_euler = (.15 * (i - 1), .12 * (1 - i), 0)
    BB = [ball(K.pbr("i_bbl", (.7, .82, .62), .05, coat=1., alpha=.4), None, (0, 0, -9), 1) for _ in range(20)]

    def put(t, p=None):
        for o, (x0, y0, z0), h, f in WD:
            A.pts(o, [(x0 + .16 * h * (i / 7) ** 1.5 * math.sin(1.3 * t + f - .5 * i), y0, z0 + h * i / 7) for i in range(8)])
        for i, o in enumerate(BB):
            f = (.45 * t + i / 20) % 1
            if p is None:
                o.location = (0, 0, -9)
            else:
                o.location = (p[0] + .10 * math.sin(9 * f + i), p[1], p[2] + 1.9 * f)
            o.scale = (.012 + .02 * ((i * 7) % 5) / 5,) * 3
    return put


def s_sleep(S, T):
    """Night light: slowly, with a yawn, the thing goes down like someone sinking into a feather bed, lands softly in the sand, sand rises; fish pull a blanket of weeds up; only the brass pipes stick out like an organ and play bubbles."""
    P.air("lake45", 1.0)
    un = _under()
    H_ = Hut(.86, 1)
    PP = K.empty("org", (0, 0, 0))
    for i in range(7):
        h = .45 + .16 * (3 - abs(i - 3))
        cyl(O.BRASS(), PP, (-.42 + .14 * i, 0, h / 2), .045, h)
        ring(O.BRASS(), PP, (-.42 + .14 * i, 0, h), .05, .014)
    PF = Puffs(24, (.36, .42, .26), .3)
    BB = [ball(K.pbr("i_bbl", (.7, .82, .62), .05, coat=1., alpha=.4), None, (0, 0, -9), 1) for _ in range(21)]
    F_ = []
    for i in range(4):
        E = K.empty("fsh", (0, 0, 0))
        m = (MUST(), S0.TOM())[i % 2]
        ball(m, E, (0, 0, 0), (.16, .055, .09))
        K.prim("cone", "fsh", m, E, loc=(.19, 0, 0), rot=(0, -PI / 2, 0), radius1=.09, radius2=.01, depth=.13, vertices=14).scale = (1, .3, 1)
        ball(INK(), E, (-.10, -.05, .025), .016)
        F_.append(E)
    keylight(.95, (0, 3.2, 1.2))
    n, k_ = 40, 14
    BL = K.mesh("blk", np.zeros((n * k_, 3)), OK.grid(n, k_), K.pbr("i_wed1", (.12, .30, .04), .6, bump=1.5, bscale=20), None)

    def anim(t, lt, u):
        un(t)
        k = ease(seg(u, .0, .46))
        zz = lerp(2.7, .04, k)
        tl = .14 * math.sin(3.2 * t) * (1 - k)
        g = seg(u, .50, .66)
        H_.put(t, (-.05, 5.4, zz), .10, 1., look=(0, lerp(-.3, 0, k)), wide=lerp(1.0, .35, k), brow=.3, blink=lt - .9 if g <= 0 else 0, smile=.8, moss=1., tilt=tl)
        PF.put(t, (0, 4.5, .12), (.0, -.35, .22), .22 * math.sin(PI * seg(u, .42, .70)) + .001)
        PP.location = (1.42, 5.0, .02)
        for i, o in enumerate(BB):
            j, p = i % 7, i // 7
            f = (.55 * t + .37 * j + p / 3) % 1
            h = .45 + .16 * (3 - abs(j - 3))
            o.location, o.scale = (1.42 - .42 + .14 * j + .04 * math.sin(8 * f + j), 5.0, h + .05 + 1.4 * f), (.025 + .035 * f,) * 3
        b_ = ease(seg(u, .60, .88))
        x = np.linspace(-1.25, 1.25, n)
        P_ = []
        for j in range(k_):
            f = j / (k_ - 1)
            zt = .05 + .42 * f * b_
            P_.append(np.stack([-.05 + x, 4.58 - .55 * (1 - f) + .03 * np.sin(5 * x + 6 * f), zt + .04 * np.sin(4 * x + 2 * t) * f + .05 * np.sin(PI * f) + .0 * x], -1))
        A.put(BL, np.concatenate(P_) if b_ > .01 else np.concatenate(P_) - np.array([0, 0, 9]))
        for i, E in enumerate(F_):
            x0 = -1.15 + .75 * i
            c = ease(seg(u, .50, .60))
            E.location = (lerp(x0 + 2.5 * (-1) ** i, x0, c), 4.45, lerp(1.4, .55 * max(.35, b_) + .08, c) + .03 * math.sin(7 * t + i))
            E.rotation_euler = (0, .35, .2 * math.sin(11 * t + i))
        dolly(u, (.45, -.95, 1.85), (-.05, -.65, 1.10), (.15, 5, 1.55), (.20, 5, .82), 26, (.04, -.03))
        return {}
    return anim


def s_plate(S, T):
    """Burghi in a diving bell of glass sinks past; his lamp runs over weeds, a boot, a surprised pike, and stops on a brass plate with a ship on it; he wipes it with his moustache; it blinks in the light."""
    P.air("lake45", .85)
    un = _under()
    ST = K.empty("sto", (.62, 4.0, 0))
    K.prim("ico_sphere", "stb", K.pbr("i_stl", (.10, .19, .14), .9, bump=1., bscale=6), ST, loc=(0, .12, .28), radius=1, subdivisions=3, scale=(.62, .34, .55))
    PL = K.empty("plt", (0, -.30, .42), ST)
    PL.rotation_euler = (-.28, 0, 0)
    hb(O.BRASS(), PL, (0, 0, 0), (.38, .025, .26), bevel=.02)
    for x in (-.33, .33):
        for zz in (-.21, .21):
            ball(INK(), PL, (x, -.03, zz), .018)
    ink = INK()
    K.tube("shd", [(-.24, -.032, .02), (-.18, -.032, -.09), (.18, -.032, -.09), (.26, -.032, .04), (-.24, -.032, .02)], .010, ink, PL)
    K.tube("shd", [(-.04, -.032, .03), (-.04, -.032, .11), (.08, -.032, .11), (.08, -.032, .03)], .009, ink, PL)
    K.tube("shd", [(-.28 + .056 * i, -.032, -.14 + .015 * (-1) ** i) for i in range(11)], .007, ink, PL)
    DS = [ball(K.pbr("i_sdl", (.24, .30, .17), .95, bump=.8, bscale=30), PL, (random.Random(i).uniform(-.33, .33), -.03, random.Random(i + 40).uniform(-.21, .21)), (.07, .012, .06)) for i in range(34)]
    b, ts = agent(hat_=False, coat=False)
    H_ = bpy.data.objects["b_head"]
    hm = K.pbr("i_glb", (.80, .88, .66), .03, coat=1., alpha=.06)
    G = ball(hm, H_, (0, 0, .20), .50)
    G.visible_shadow = False
    ring(O.BRASS(), H_, (0, 0, -.17), .33, .05)
    lm = K.light("SPOT", (0, 0, 1), 260, (1, .88, .58), .06)
    lm.data.spot_size = .55
    TR = K.empty("trc", (0, 0, 0))
    cyl(O.BRASS(), TR, (0, 0, 0), .045, .22, (PI / 2, 0, 0))
    cyl(glow("i_blb", (1, .72, .34), 1.6), TR, (0, -.115, 0), .06, .02, (PI / 2, 0, 0))
    keylight(.85, (0, 3., 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .40))
        x = lerp(-1.25, -.48, k)
        zz = lerp(.75, .22, k) + .03 * math.sin(2 * t)
        un(t, (x - .05, 3.3, zz + 1.75))
        w = seg(u, .54, .84)
        s = math.sin(15 * t) * (0 < w < 1)
        bu(T, t, lt, b, x, 3.35, .70, z=zz, look=(.6, -.5), wide=lerp(.95, 1.45, seg(u, .40, .5)), brow=.9, tilt=.06 * math.sin(2 * t), nod=.15, arms=(1.45 + .2 * s, 1.75), blink=lt - 1.)
        ts.put(t, 0)
        for i, o in enumerate(DS):
            q = seg(w, .02 * i, .02 * i + .15)
            o.scale = tuple(max(.001, v * (1 - q)) for v in (.07, .012, .06))
        TR.location = (x - .30, 2.95, zz + .95)
        tg = Vector((-1.2, 4.6, .4)).lerp(Vector((.62, 3.68, .45)), ease(seg(u, .18, .42)))
        d = (tg - Vector(TR.location)).normalized()
        TR.rotation_euler = d.to_track_quat("-Y", "Z").to_euler()
        lm.location = Vector(TR.location) + d * .15
        lm.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        dolly(ease(u), (-.45, -.95, 1.35), (.25, .35, 1.05), (-.20, 4.0, .95), (.38, 3.8, .58), 27, (-.04, .04))
        return {}
    return anim


def s_dream(S, T):
    """Three divers with round helmets hang in the green light round the stone, lamps in their hands like candles; over the plate the ship rises as a figure of bubbles and light, whole, large, gives a horn... sails up and away; Ziad's hand waves from above."""
    P.air("lake45", 1.0)
    un = _under()
    K.prim("ico_sphere", "stb", K.pbr("i_stl", (.10, .19, .14), .9, bump=1., bscale=6), None, loc=(0, 5.2, .22), radius=1, subdivisions=3, scale=(.55, .34, .45))
    hb(O.BRASS(), None, (0, 4.86, .36), (.30, .02, .20), (-.28, 0, 0), .02)
    DV = []
    for i, k in enumerate(("diver", "diver", "diver")):
        f = Z.folk(k, (0, 0, 0), 0, .82)
        l = ball(glow("i_cdl", (1, .72, .30), 1.5), None, (0, 0, -9), .055)
        DV.append((f, l))
    r = random.Random(5)
    P_ = []
    for i in range(420):                                                                     # the ship as a cloud of bubbles
        q = r.random()
        if q < .55:
            x = r.uniform(-1, 1)
            zz = r.choice((0., .34)) if r.random() < .6 else r.uniform(0, .34)
            P_.append((x * (1.05 + .20 * zz / .34 * (x > 0)), r.uniform(-.1, .1), zz))
        elif q < .75:
            P_.append((r.uniform(-1.05, 1.22), r.uniform(-.1, .1), .34))
        else:
            zz = r.uniform(.34, .82)
            P_.append((r.choice((-.18, .30)) + r.uniform(-.02, .02) if r.random() < .6 else r.uniform(-.18, .30), r.uniform(-.06, .06), zz if r.random() < .6 else r.choice((.60, .82))))
    bm = K.pbr("i_bbs", (.72, .90, .60), .1, coat=1., emit=(.62, .95, .55), es=.35)
    BS = [ball(bm, None, (0, 0, -9), r.uniform(.014, .030)) for _ in P_]
    l2 = K.light("POINT", (0, 4.8, 1.6), 60, (.8, 1, .6), .4)
    l2.visible_glossy = False
    z = D0.ziad()
    keylight(.95, (0, 3.2, 1.2))

    def anim(t, lt, u):
        un(t, (1.3, 4.2, 1.2))
        for i, (f, l) in enumerate(DV):
            x, y = ((-1.35, 4.9), (1.40, 5.0), (-.75, 6.4))[i]
            w = .06 * math.sin(1.4 * t + 2 * i)
            f.R.location, f.R.rotation_euler = (x, y, .30 + w), (-.12, 0, (.75, -.75, .2)[i])
            f.pose(t, look=((.4, -.4, .2)[i], .4), wide=1.2, brow=.8, yaw=0, nod=-.10, tilt=0, lean=0, talk=0, blink=lt - .9 - .4 * i, a=(.16, -.42, 1.12), b=(-.30, -.20, .95), bob=.01)
            bpy.context.view_layer.update()
            l.location = f.R.matrix_world @ Vector((.16, -.46, 1.20))
        k = ease(seg(u, .06, .42))
        up = ease(seg(u, .50, 1.0))
        c = Vector((.05 + .5 * up, 5.0, 1.02 + 1.25 * up))
        l2.data.energy = 60 * k * (1 - .5 * up)
        l2.location = c + Vector((0, -.5, .2))
        for i, (o, p) in enumerate(zip(BS, P_)):
            e = max(0, min(1, k * 1.6 - .6 * (i % 97) / 97))
            q = Vector(p) + Vector((.012 * math.sin(3 * t + i), 0, .012 * math.cos(2.6 * t + 2 * i)))
            s0 = Vector((.12 * math.sin(i), 4.86, .4))
            o.location = s0.lerp(c + q * (1 + .1 * up), e) + Vector((.25 * math.sin(PI * e) * math.sin(3 * i), 0, 0)) if e > 0 else (0, 0, -9)
        z.location = (1.02, 3.3, -.10 + .05 * math.sin(1.5 * t))
        s = math.sin(4 * t)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.34, -.20, 1.40 + .08 * s, -.3 + .2 * s, .9), 1, yaw=-.55, pitch=-.10 * up, tilt=.04 * math.sin(1.5 * t), brows=.8, blink=lt - .8)
        dolly(u, (-.35, -.95, 1.25), (.05, -1.25, 1.55), (.05, 5, 1.05), (.08, 5, 1.35), 26, (-.03, .03))
        return {}
    return anim
