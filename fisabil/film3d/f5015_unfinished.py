"""FILM 50, scene 15: the map that is not finished.

Lines: 0 B is the drawing of the sea complete now? | 1 Z no! about three quarters of the sea floor... we have not drawn well until now! | 2 B so there are mountains that nobody knows?! | 3 Z and valleys... and volcanoes! waiting for whoever goes to see them! | 4 B and I have found my island! small... but it floats! | 5 Z Burghi... it is moving away! and your chair is on it! | 6 B and there is a tooth between the stones! a tooth longer than my face! | 7 Z this belongs to a dinosaur that was lost twice! follow us in the next film! | 8 B twice?! and I got lost only once! take me back!"""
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
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, town, ziad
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
SOURCES = [(1, 1, "Seabed 2030")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_colour)), dict(t0=w(1) - .3, f=live(s_quarter)), dict(t0=w(2) - .3, f=live(s_peaks)), dict(t0=w(3) - .3, f=live(s_valley)),
            dict(t0=w(4) - .3, f=live(s_mine)), dict(t0=w(5) - .3, f=live(s_away)), dict(t0=w(6) - .3, f=live(s_tooth)), dict(t0=w(7) - .3, f=live(s_twice)),
            dict(t0=w(8) - .3, f=live(s_back))]


def s_colour(S, T):
    """Burghi rolls over a sheet as big as a square and paints the sea with his own wheel: a green track in curves; proudly he sets the last dot, steps back, the camera rises: it is one corner of a sheet that goes on to the horizon, blank."""
    P.air("map50", 1.2)
    SK = mapsky(26., 347)
    hb(PAP(), None, (0, 11, -.03), (12, 10.2, .03), bevel=0)
    for i in range(12):
        hb(CHRT(), None, (-11 + 2 * i, 11, .004), (.012, 10, .002), bevel=0)
    for i in range(10):
        hb(CHRT(), None, (0, 1.6 + 2 * i, .004), (12, .012, .002), bevel=0)
    n = 150
    W_ = [(1.5 * math.sin(2 * PI * 2.5 * i / n) * (1 - .1 * i / n), 6.6 - 2.3 * i / n + .10 * math.sin(9 * i / n)) for i in range(n)]
    TR = [hb(WAT(), None, (x, y, .012), (.17, .13, .004), (0, 0, .7 * i), bevel=0) for i, (x, y) in enumerate(W_)]
    PT = K.empty("pot", (1.95, 4.6, 0))
    V.lathe("pot", [(.0, .0), (.20, 0), (.22, .30), (.205, .30), (.19, .04), (0, .03)], S0.TOM(), PT, n=50)
    cyl(WAT(), PT, (0, 0, .24), .20, .02)
    ring(BRAS(), PT, (0, 0, .30), .215, .012)
    b = owner()
    z = ziad((-2.0, 5.4, 0))
    keylight(1.25, (0, 2.8, 2.))

    def anim(t, lt, u):
        SK(t)
        k = seg(u, .0, .62)
        j = int(k * (n - 1))
        for i, o in enumerate(TR):
            o.location.z = .012 + .00004 * i if i <= j else -9
        x, y = W_[j]
        x2, y2 = W_[min(n - 1, j + 2)]
        dn = seg(u, .62, .70)
        bu(T, t, lt, b, x, y - .02, lerp(1.0 * (1 if x2 > x else -1), 0, dn) * .7, z=.0, look=(lerp(.4 * (1 if x2 > x else -1), -.7, dn), lerp(-.5, .2, dn)), wide=1.1, brow=1.0, tilt=lerp(.14 * (1 if x2 > x else -1), .0, dn), arms=(1.7 + .5 * dn, 1.7 + .5 * dn), blink=lt - 1.8)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.32, -.28, 1.12, -.1, .3), 1, yaw=.45, pitch=.08, lean=.03, brows=.6 + .4 * dn, blink=lt - 1.2)
        dolly(ease(u), (-.75, 1.0, 1.15), (.35, .3, 3.0), (-.15, 5.8, .85), (.0, 7.2, .75), lerp(25, 21, u), (.05, -.05))
        return {}
    return anim


def s_quarter(S, T):
    """The sea bed as a chocolate box of sixteen: four lids open, underneath mountains and valleys in fine green steps; twelve stay shut with a fog coloured lid; Ziad knocks on a shut one: hollow; Burghi lifts a corner: dark, two eyes."""
    P.air("room50", 1.3)
    room(4, 8.2, 349)
    hb(O.WOOD(1), None, (.2, 5.9, .62), (1.95, 1.35, .05), bevel=.02)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (.2 + q * 1.8, 5.9, .30), (.06, 1.2, .30), bevel=.01)
    c = .62
    LD = []
    n = 26
    for i in range(4):
        for j in range(4):
            x, y = .2 + (i - 1.5) * c * 1.42, 5.9 + (j - 1.5) * c
            sx = c * .71
            for q in (-1, 1):
                hb(BRAS(), None, (x + q * (sx - .012), y, .76), (.012, c / 2, .09), bevel=0)
                hb(BRAS(), None, (x, y + q * (c / 2 - .012), .76), (sx, .012, .09), bevel=0)
            op = (i, j) in ((0, 0), (0, 1), (1, 0), (1, 1))
            if op:
                g, h = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
                GX, GY = x + g * (sx - .02), y + h * (c / 2 - .02)
                zz = .10 + .10 * np.sin(3.1 * GX + 1) * np.cos(4.0 * GY) + .06 * np.sin(8 * GX - 3 * GY) + .04 * np.sin(13 * GY)
                zz = np.round(zz * 26) / 26
                zz[0], zz[-1], zz[:, 0], zz[:, -1] = 0, 0, 0, 0
                K.mesh("rlf", np.stack([GX, GY, .70 + np.maximum(zz, 0)], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("a_rl%d" % ((i + j) % 2), ((.055, .30, .22), (.32, .36, .10))[(i + j) % 2], .6, bump=.2, bscale=20), None, smooth=False)
            E = K.empty("lid", (x, y + c / 2, .86))
            hb(K.pbr("a_ld%d" % ((i + j) % 2), ((.58, .48, .28), (.50, .41, .23))[(i + j) % 2], .85, bump=.4, bscale=14), E, (0, -c / 2, 0), (sx - .01, c / 2 - .01, .022), bevel=.012)
            ball(BRAS(), E, (0, -c / 2, .045), .035)
            LD.append((E, op, i, j))
    EB = K.empty("eyb", (.2 + 1.5 * c * 1.42, 5.9 - 1.5 * c - .05, .76))
    EY = Eyes(EB, (0, -.02, .04), .55, .10)
    b = owner()
    z = ziad((-2.05, 5.4, 0))
    keylight(1.3, (0, 2.8, 2.2))

    def anim(t, lt, u):
        for E, op, i, j in LD:
            q = 0
            if op:
                q = 1.95 * ease(seg(u, .04 + .05 * (i + 2 * j), .16 + .05 * (i + 2 * j)))
            elif (i, j) == (3, 0):
                q = .75 * ease(seg(u, .62, .72))
            elif (i, j) == (2, 0):
                q = .04 * abs(math.sin(18 * t)) * (.42 < u < .58)
            E.rotation_euler = (-q, 0, 0)
        o = seg(u, .66, .72)
        EB.scale = (max(.001, o),) * 3
        EY.put((-.5 + math.sin(3 * t) * .5, .5), 1., lt - 4.6, 1.0)
        kn = (.42 < u < .58)
        s = ease(seg(u, .30, .42))
        z.location = (lerp(-2.05, -1.95, s), lerp(5.4, 4.62, s), 0)
        zi(T, t, z, (lerp(.52, .70, s), lerp(-.10, -.20, s), 1.10 - .06 * abs(math.sin(18 * t)) * kn, .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.12, lean=.10, brows=.8, blink=lt - 1.7)
        bu(T, t, lt, b, 2.05, 4.45, .85 - .3 * seg(u, .6, .7), z=0, look=(-.6, -.4), wide=1.1 + .4 * o, brow=.7 + .5 * o, tilt=-.10 * o, arms=(1.75 + .3 * o, 1.4), blink=lt - 2.6)
        dolly(u, (-.65, 1.0, 2.55), (.55, .85, 2.15), (-.05, 5.6, .95), (.25, 5.5, .92), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_peaks(S, T):
    """Down in the bell with a head light: Burghi, nose on the glass; the beam wanders into the dark, and from the dark come forth peaks, one behind another, never seen: each turns its face shyly to the light, one has snow of tiny shells."""
    P.air("deep50", 1.25)
    r = random.Random(8)
    for i in range(9):
        x, y = (-4.6, -2.9, -1.0, .7, 2.3, 4.2, -2.0, 1.5, 3.3)[i], (12, 9.2, 13, 10, 8.3, 11.5, 15, 15.5, 14)[i]
        h = (3.0, 2.0, 3.9, 2.7, 1.7, 3.3, 4.6, 5.0, 4.4)[i]
        n, k = 50, 18
        a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
        rr = (.05 + 1.0 * q ** 1.1) * h * .52 * (1 + .14 * np.sin(5 * a + i) * q + .08 * np.sin(11 * a + 7 * q + i))
        K.mesh("pek", np.stack([x + rr * np.cos(a), y + rr * np.sin(a), h * (1 - q) - .4 + .08 * np.sin(9 * q + 3 * a)], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("a_pk%d" % (i % 3), ((.10, .22, .14), (.26, .22, .09), (.07, .19, .16))[i % 3], .95, bump=1.4, bscale=5), None)
        if i % 2 == 0:
            for j in range(16):
                w, e = r.uniform(PI, 2 * PI), r.uniform(.02, .16)
                R_ = (.05 + e ** 1.1) * h * .56
                ball(IVOR(), None, (x + R_ * math.cos(w), y + R_ * math.sin(w), h * (1 - e) - .36), (.06, .06, .035))
    hb(K.pbr("a_flr", (.045, .10, .070), .95, bump=1.2, bscale=4), None, (0, 12, -.45), (14, 9, .05), bevel=0)
    BL = K.empty("bel", (0, 0, 0))
    ball(K.pbr("a_bgl", (.80, .92, .74), .03, alpha=.06, coat=1.), BL, (0, 0, .62), .62)
    ring(BRAS(), BL, (0, 0, .30), .56, .045)
    ring(BRAS(), BL, (0, 0, 1.06), .43, .035)
    V.lathe("blb", [(.56, .30), (.60, .10), (.40, -.10), (0, -.14)], BRAS(), BL, n=50)
    K.tube("blr", [(0, 0, 1.2), (0, .05, 2.5), (.1, .1, 5)], .025, LEATHER(), BL)
    LB = K.empty("lmb", (.50, -.20, .18), BL)
    cyl(S0.TOM(), LB, (0, 0, 0), .10, .20, (PI / 2, 0, 0))
    ball(glow("a_lm6", (1, .84, .5), 2.4), LB, (0, .10, 0), .08)
    L_ = K.light("SPOT", (0, 0, 0), 2600, (1, .84, .50), .08)
    L_.data.spot_size, L_.data.spot_blend = .52, .5
    b = owner()
    b.scale = (.70,) * 3
    PT_ = [(ball(glow("a_plk", (.95, .84, .42), 1.0), None, (0, 0, -9), .012), random.Random(i)) for i in range(60)]
    PT_ = [(o, q.uniform(-4, 4), q.uniform(5, 11), q.uniform(0, 4), q.random() * 6) for o, q in PT_]
    keylight(.75, (0, 2.6, 1.6))

    def anim(t, lt, u):
        h = lerp(1.05, .72, u)
        x = lerp(-1.45, -.95, u)
        BL.location, BL.rotation_euler = (x, 5.3, h + .04 * math.sin(1.5 * t)), (0, .05 * math.sin(1.2 * t), 0)
        bu(T, t, lt, b, x, 5.32, .9, z=h + .02 + .04 * math.sin(1.5 * t), look=(.8, .3), wide=1.4, brow=1.2, tilt=.06 * math.sin(2 * t), arms=(1.9, 2.3), blink=lt - 1.2)
        s = Vector((x + .52, 5.2, h + .20))
        k = 4 * seg(u, .02, .92)
        Q = [Vector((-2.8, 9, 1.0)), Vector((-1.0, 12, 2.4)), Vector((.9, 10, 1.6)), Vector((2.4, 8.4, 1.0)), Vector((2.0, 14, 3.4))]
        j = min(3, int(k))
        tg = Q[j].lerp(Q[j + 1], ease(k - j)) if k < 4 else Q[4]
        L_.location = s
        L_.rotation_euler = (tg - s).to_track_quat("-Z", "Y").to_euler()
        for o, a, y, z_, p in PT_:
            o.location = (a + .1 * math.sin(t + p), y, z_ + .1 * math.sin(.7 * t + p))
        dolly(u, (-.55, .55, 1.25), (.55, .15, 1.65), (-.05, 7.5, 1.35), (.20, 8, 1.55), lerp(23, 21, u), (-.05, .05))
        return {}
    return anim


def s_valley(S, T):
    """A flight in a yellow little submarine through a canyon under the sea: walls left and right, vents glow below, a giant jellyfish of lantern light sways, at the end of the canyon the next volcano waits with a red mouth; Ziad at the window points ahead."""
    P.air("deep50", 1.35)
    n, k = 100, 34
    for q in (-1, 1):
        Y, Z_ = np.meshgrid(np.linspace(1.5, 22, n), np.linspace(-1, 4.6, k))
        X = q * (2.2 + .55 * np.sin(.9 * Y + q) + .30 * np.sin(2.1 * Y) + .42 * Z_ + .16 * np.sin(4 * Z_ + Y)) + .5 * np.sin(.35 * Y)
        K.mesh("can", np.stack([X, Y, Z_ - .3], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("a_cn%d" % (q + 1), ((.12, .23, .13), (0, 0, 0), (.25, .20, .085))[q + 1], .95, bump=1.6, bscale=5), None)
    hb(K.pbr("a_flr", (.045, .10, .070), .95, bump=1.2, bscale=4), None, (0, 12, -.85), (8, 12, .05), bevel=0)
    for i in range(7):
        x, y = .9 * math.sin(2.2 * i), 6.5 + 1.7 * i
        K.prim("cone", "vnt", K.pbr("a_vlc", (.13, .12, .075), .9, bump=1.2, bscale=14), None, loc=(x, y, -.45), radius1=.34, radius2=.11, depth=.8, vertices=30)
        cyl(glow("a_lvv", (1, .22, .030), 1.2), None, (x, y, -.045), .10, .02)
    K.prim("cone", "vol", K.pbr("a_vlc", (.13, .12, .075), .9, bump=1.2, bscale=14), None, loc=(.8, 21, 1.0), radius1=3.0, radius2=.55, depth=3.6, vertices=60)
    cyl(glow("a_lvv", (1, .22, .030), 1.2), None, (.8, 21, 2.81), .53, .05, n=50)
    SM_ = [(ball(glow("a_sm8", (.95, .34, .07), .55), None, (0, 0, -9), .3), i / 12, i) for i in range(12)]
    SB = K.empty("sub", (0, 0, 0))
    ball(MUST(), SB, (0, 0, .75), (.95, .52, .62))
    ring(BRAS(), SB, (0, 0, .75), .56, .035, (0, PI / 2, 0))
    ring(BRAS(), SB, (.30, -.47, .84), .30, .040, (PI / 2 + .12, 0, .28))
    cyl(MUST(), SB, (-.1, 0, 1.44), .20, .26)
    ring(BRAS(), SB, (-.1, 0, 1.57), .20, .025)
    for q in (-1, 1):
        ball(S0.TOM(), SB, (-.85, q * .30, .75), (.22, .16, .04))
    ball(S0.TOM(), SB, (-.85, 0, 1.02), (.22, .04, .20))
    PR = K.empty("prp", (-1.02, 0, .75), SB)
    for i in range(3):
        w = 2 * PI * i / 3
        ball(BRAS(), PR, (0, .13 * math.cos(w), .13 * math.sin(w)), (.02, .05 + .09 * abs(math.cos(w)), .05 + .09 * abs(math.sin(w))))
    ball(glow("a_lm6", (1, .84, .5), 2.4), SB, (.94, 0, .70), .10)
    L_ = K.light("SPOT", (0, 0, 0), 1500, (1, .84, .50), .08)
    L_.data.spot_size = .7
    z = ziad((0, 0, 0))
    z.scale = (.62,) * 3
    JF = K.empty("jel", (0, 0, 0))
    V.lathe("jel", [(.0, .42), (.25, .38), (.42, .20), (.46, .0), (.40, -.03), (.36, .10), (0, .28)], K.pbr("a_jel", (.95, .62, .20), .3, coat=1., alpha=.75, emit=(1, .58, .16), es=.7), JF, n=60)
    TN = [K.tube("jet", [(0, 0, -.1 * i) for i in range(12)], .022, glow("a_jet", (1, .70, .28), .9), JF, [1] * 8 + [.8, .6, .4, .2]) for _ in range(7)]
    keylight(.9, (0, 2.6, 1.8))

    def anim(t, lt, u):
        x = lerp(-1.75, .55, ease(u) * .5 + u * .5)
        y = lerp(5.2, 6.4, u)
        h = .72 + .16 * math.sin(1.3 * t)
        SB.location, SB.rotation_euler = (x, y, h), (0, .06 * math.sin(1.3 * t), .25)
        PR.rotation_euler = (14 * t, 0, 0)
        z.location = (x + .12, y - .72, h + .52)
        z.location = (x - .08, y + .02, h + .98)
        zi(T, t, z, (.46, -.26, 1.22, .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, pitch=-.03, lean=.03, brows=1.0, blink=lt - 1.5)
        L_.location = (x + .92, y + .24, h + .70)
        L_.rotation_euler = (Vector((.8, 16, 1.2)) - L_.location).to_track_quat("-Z", "Y").to_euler()
        pu = .5 + .5 * math.sin(2.2 * t)
        JF.location = (1.95, 8.6, 2.15 + .25 * pu + .3 * u)
        JF.scale = (1.5 * (1 - .12 * pu), 1.5 * (1 - .12 * pu), 1.5 * (1 + .12 * pu))
        for i, o in enumerate(TN):
            w = 2 * PI * i / 7
            A.pts(o, [(.28 * math.cos(w) + .05 * j / 3 * math.sin(2 * t - .6 * j + i), .28 * math.sin(w), -.02 - .115 * j) for j in range(12)])
        for o, p, i in SM_:
            e = (.22 * t + p) % 1
            o.location = (.8 + .5 * math.sin(3 * e + i) * e, 20.4, 2.9 + 3.0 * e)
            o.scale = (.25 + .9 * e * (1 - .5 * e),) * 3
        dolly(u, (-.65, .25, 1.15), (.45, .95, 1.75), (-.25, 8, 1.35), (.35, 9, 1.55), lerp(22, 21, u), (.07, -.07))
        return {}
    return anim


def s_mine(S, T):
    """Hurray: Burghi on his very own raft: a heap of pumice with a chair, a paper palm, a door mat, a letter box with his face; he dances, plants the last little flag, it is too small, he is happy; one step to the left, and the stones slide after."""
    P.air("sea50", 1.25)
    SK = mapsky(24., 353)
    Se = Sea(.4, (.9, 23), (-13, 13), (130, 80))
    G_ = K.empty("ild", (0, 0, 0))
    r = random.Random(31)
    for i in range(46):
        a, q = r.uniform(0, 2 * PI), r.random() ** .5
        s = r.uniform(.16, .34)
        pum(G_, (1.25 * q * math.cos(a), .95 * q * math.sin(a), .02 + .10 * (1 - q)), s, i, 5)
    PA = K.empty("ppl", (.92, .25, .12), G_)
    cyl(O.WOOD(1), PA, (0, 0, .6), .03, 1.3)
    for i in range(6):
        w = 2 * PI * i / 6
        K.mesh("ppl", np.array([(0, 0, 1.24), (.30 * math.cos(w - .3), .30 * math.sin(w - .3), 1.34), (.58 * math.cos(w), .58 * math.sin(w), 1.12), (.30 * math.cos(w + .3), .30 * math.sin(w + .3), 1.34)]), [(0, 1, 2, 3)], (OLIV(), PETR())[i % 2], PA, smooth=False)
    LX = K.empty("lbx", (-1.02, -.30, .16), G_)
    cyl(O.WOOD(1), LX, (0, 0, .22), .025, .5)
    hb(S0.TOM(), LX, (0, 0, .54), (.17, .11, .11), bevel=.03)
    for q in (-1, 1):
        cyl(IVOR(), LX, (q * .06, -.115, .57), .045, .012, (PI / 2, 0, 0), n=30)
        cyl(INK(), LX, (q * .055, -.125, .57), .02, .012, (PI / 2, 0, 0), n=20)
    hb(INK(), LX, (0, -.112, .49), (.08, .004, .008), bevel=0)
    FG = K.empty("flg", (0, 0, 0))
    cyl(O.WOOD(1), FG, (0, 0, .17), .012, .36)
    hb(MUST(), FG, (.08, 0, .29), (.075, .006, .045), bevel=.003)
    CH = Chair()
    b = owner()
    DR = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .03), i / 24, random.Random(i).uniform(-1, 1)) for i in range(24)]
    keylight(1.2, (0, 2.6, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        h, rx, ry = swell(Se, t, 0, 5.4, .8)
        ti = .07 * math.sin(4.2 * t) * (u < .6)
        G_.location, G_.rotation_euler = (0, 5.4, h + .05), (rx, ry + ti, 0)
        CH.put((.45, 5.65, h + .28), .3, 1.05, 0, (rx, ry + ti))
        dn = u < .6
        x = -.32 + .24 * math.sin(4.2 * t) * dn
        hp = .13 * abs(math.sin(8.4 * t)) * dn
        pl = seg(u, .66, .76)
        bu(T, t, lt, b, x, 5.05, .35 * math.sin(4.2 * t) * dn + .25 * pl, z=h + .30 + hp, look=(.4 * math.sin(4 * t) if dn else .4, lerp(.2, -.6, pl)), wide=1.15, brow=1.1, tilt=.18 * math.sin(4.2 * t) * dn + .10 * pl, nod=.12 * pl, arms=(2.3 + .5 * math.sin(8.4 * t) * dn - .6 * pl, 2.3 - .5 * math.sin(8.4 * t) * dn - .85 * pl), blink=lt - 1.9)
        p = Vector((x + .55, 4.85, h + 1.05)).lerp(Vector((.30, 4.75, h + .30)), ease(pl))
        FG.location, FG.rotation_euler = p, (0, .15 * math.sin(6 * t), 0)
        FG.scale = (1.25,) * 3
        for o, q, s in DR:
            e = (1.1 * t + q) % 1
            o.location = (1.5 * s, 4.5 - .3 * e, h + .05 + .5 * math.sin(PI * e)) if dn else (0, 0, -9)
            o.scale = (.014 + .012 * abs(s),) * 3
        dolly(u, (.75, .75, 1.55), (-.55, .95, 1.10), (.05, 5.4, .98), (.0, 5.4, .88), lerp(23, 25, u), (-.06, .06))
        return {}
    return anim


def s_away(S, T):
    """Ziad in front in the boat turns to us, then to the back: behind him the island drifts from left to right through the picture, chair, box, palm and Burghi, who still waves cheerfully; then he notices the growing gap, and rolls against the direction of travel on the spot."""
    P.air("sea50", 1.25)
    SK = mapsky(24., 359)
    Se = Sea(.7, (.8, 25), (-14, 14), (140, 90))
    G_ = K.empty("ild", (0, 0, 0))
    r = random.Random(31)
    for i in range(40):
        a, q = r.uniform(0, 2 * PI), r.random() ** .5
        pum(G_, (1.25 * q * math.cos(a), .95 * q * math.sin(a), .02 + .10 * (1 - q)), r.uniform(.16, .34), i, 4)
    CH = Chair()
    b = owner()
    B_ = Y0.Boat(False, False)
    z = ziad((0, 0, 0))
    WK = [K.tube("wak", [(0, 0, -9 - .01 * i) for i in range(16)], .025, IVOR(), None, [.2] + [1] * 14 + [.2]) for _ in range(3)]
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        k = ease(u) * .5 + u * .5
        x, y = lerp(-.55, 2.5, k), lerp(7.0, 11.0, k)
        h, rx, ry = swell(Se, t, x, y, .8)
        G_.location, G_.rotation_euler = (x, y, h + .05), (rx, ry, .3 * u)
        CH.put((x + .55, y + .2, h + .28), .3, 1.05, 0, (rx, ry))
        no = seg(u, .46, .54)
        run = math.sin(15 * t) * (no >= 1)
        bu(T, t, lt, b, x - .30 - .22 * no + .05 * run, y - .3, lerp(-.2, -.9, no), z=h + .30 + .04 * abs(run), look=(-.6, -.1), wide=1.05 + .45 * no, brow=lerp(.8, 1.3, no), tilt=lerp(.10 * math.sin(4 * t), .16, no), arms=(lerp(2.5 + .3 * math.sin(7 * t), 2.3 + .5 * math.sin(15 * t), no), lerp(1.4, 2.3 - .5 * math.sin(15 * t), no)), blink=lt - 1.4)
        h2 = float(Se.h(-1.25, 5.0, t))
        B_.put(t, (-1.45, 5.15, h2 + .02), .06, 1, 0, .05)
        z.location = (-1.25, 5.05, h2 + .13)
        tr = ease(seg(u, .22, .34))
        zi(T, t, z, (lerp(.34, .62, tr), lerp(-.32, -.10, tr), lerp(1.02, 1.32, tr), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.05, .75, tr), pitch=.0, lean=.03, brows=1.0, blink=lt - 1.1)
        for j, o in enumerate(WK):
            A.pts(o, [(x - 1.5 - .16 * i, y - .4 - .11 * i + (j - 1) * (.18 + .05 * i), float(Se.h(x - 1.5 - .16 * i, y - .4 - .11 * i, t)) + .03) for i in range(16)] if u > .12 else [(0, 0, -9 - .01 * i) for i in range(16)])
        dolly(u, (-.95, .85, 1.35), (.35, .95, 1.65), (-.35, 6.5, 1.12), (.35, 7.5, 1.12), lerp(24, 23, u), (.05, -.05))
        return {}
    return anim


def s_tooth(S, T):
    """Between the stones something smooth, straight as a candle, amber coloured, with fine ridges: Burghi pulls with both arms, wheel braced: plop: a tooth, longer than his face; he holds it beside his cheek to measure; he looks into the water behind him."""
    P.air("sea50", 1.25)
    SK = mapsky(24., 367)
    Se = Sea(.4, (.9, 23), (-13, 13), (130, 80))
    RA = Raft(Se, 210, ((-2.0, 2.0), (3.6, 6.6)), 41, (.12, .26), edge=lambda x, y: (x / 2) ** 2 + ((y - 5.1) / 1.5) ** 2 < 1)
    TH = K.empty("tth", (0, 0, 0))
    n, k = 60, 30
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    rr = .125 * (1 - q) ** .80 * (1 + .045 * np.cos(14 * a)) + .004
    K.mesh("tth", np.stack([rr * np.cos(a) + .05 * q * q, .85 * rr * np.sin(a), .80 * q], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("a_tth", (.50, .22, .040), .22, coat=.8, bump=.2, bscale=20, col2=(.22, .085, .018), cscale=4), TH)
    V.lathe("ttr", [(.127, .0), (.115, -.10), (.08, -.17), (0, -.18)], K.pbr("a_trt", (.34, .24, .11), .8, bump=1., bscale=16), TH, n=50)
    CH = Chair()
    b = owner()
    SP_ = [(pum(None, (0, 0, -9), .05 + .03 * (i % 3), i, 3), random.Random(i).uniform(-1, 1), random.Random(i + 9).random()) for i in range(12)]
    FN = K.empty("fin", (0, 0, 0))
    m = 26
    w = np.linspace(0, PI, m)
    K.mesh("fin", np.concatenate([np.stack([1.25 * np.cos(w), 0 * w, 0 * w], -1), np.stack([1.25 * np.cos(w), 0 * w, 1.25 * np.sin(w) ** .8 * (1 + .05 * np.cos(12 * w))], -1)]), OK.grid(m, 2), K.pbr("a_fin", (.30, .13, .035), .7, bump=.6, bscale=8), FN, smooth=False)
    for i in range(9):
        x = -1.0 + .25 * i
        K.tube("fnr", [(x, -.02, 0), (x * 1.0, -.02, 1.2 * math.sin(math.acos(max(-1, min(1, x / 1.25)))) ** .8)], .028, K.pbr("a_fnr", (.13, .15, .07), .7), FN)
    keylight(1.2, (0, 2.6, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        RA.put(t)
        h = float(Se.h(0, 5, t))
        pu = seg(u, .06, .36)
        pp = seg(u, .36, .44)
        me = ease(seg(u, .50, .62))
        sh = math.sin(26 * t) * (0 < pu < 1)
        x = lerp(-.62, -.72, me)
        bu(T, t, lt, b, x - .10 * math.sin(PI * pp), 4.95, lerp(.45, -.05, me), z=h + .26 + .12 * math.sin(PI * pp), look=(lerp(.7, .6, me), lerp(-.5, .1, me)), wide=1.1 + .35 * pp, brow=lerp(-.2, 1.1, pp), tilt=-.14 * pu * (1 - pp) + .02 * sh, nod=.08 * (1 - pp), arms=(1.6, lerp(1.35, 1.95, me)), blink=lt - 2.2)
        p = Vector((.18, 4.75, h + .20 + .10 * pu)).lerp(Vector((.05, 4.72, h + 1.05)), ease(pp)).lerp(Vector((x + .62, 4.70, h + 1.10)), me)
        TH.location = p
        TH.rotation_euler = (0, -.35 + .03 * sh + (2 * PI) * ease(pp) + .35 * me, .5 * t * me)
        TH.scale = (1.15,) * 3
        for o, q, r in SP_:
            e = seg(u, .36, .50)
            o.location = (.18 + 1.0 * q * e, 4.75 - .3 * r * e, h + .2 + 1.7 * e * (.5 + r) - 2.0 * e * e) if 0 < e < 1 else (0, 0, -9)
        CH.put((-1.45, 5.7, h + .20), .3, 1.05, 0)
        f = seg(u, .60, 1.)
        FN.location = (lerp(5.2, 1.6, f), 11.5, float(Se.h(2, 11.5, t)) - 1.3 + 1.35 * ease(seg(f, 0, .4)))
        dolly(u, (.85, 1.0, 1.25), (-.35, 1.35, 1.25), (-.02, 5.2, .88), (-.15, 5.4, 1.08), lerp(25, 27, u), (-.05, .05))
        return {}
    return anim


def s_twice(S, T):
    """Night in a museum hall: Ziad lifts a lamp; out of the dark behind him steps bone after bone a giant: a long crocodile snout, a sail of tall spines; the bones appear, turn to dust, appear again elsewhere, turn to dust: lost twice."""
    P.air("nite50", 1.6)
    ground((.20, .13, .055), (.13, .085, .035), amp=.004, seed=79)
    bm = K.pbr("a_bon", (.62, .47, .22), .6, coat=.2, bump=.4, bscale=14, emit=(.9, .55, .18), es=.05)
    BN = []

    def bone(p, r, taper=None):
        BN.append(K.tube("bon", p, r, bm, None, taper))
    sp = [(-2.9 + .29 * i, 8.2, 1.95 + .55 * math.sin(PI * i / 20) - .010 * i) for i in range(21)]
    for i, (x, y, z_) in enumerate(sp):
        BN.append(ball(bm, None, (x, y, z_), (.12, .11, .10)))
        if 3 <= i <= 16:
            g = 1.75 * math.sin(PI * (i - 2) / 15) ** .8
            bone([(x, y, z_), (x + .03, y, z_ + .5 * g), (x + .02 * (i - 9), y, z_ + g)], .035, [1.2, 1, .7])
        if 5 <= i <= 14:
            for q in (-1, 1):
                bone([(x, y + q * .05, z_ - .05), (x - .05, y + q * .50, z_ - .45), (x - .02, y + q * .42, z_ - 1.0), (x + .05, y + q * .12, z_ - 1.25)], .028, [1.2, 1, .9, .5])
    for i in range(9):
        BN.append(ball(bm, None, (-3.1 - .27 * i, 8.2, 1.80 - .13 * i + .010 * i * i), (.11 - .008 * i,) * 3))
    for i in range(5):
        BN.append(ball(bm, None, (3.1 + .19 * i, 8.15, 1.86 + .17 * i), (.11, .10, .10)))
    sx, sz = 4.05, 2.62
    for up, zz, dz in ((0, .10, .0), (1, -.12, -.20)):
        bone([(sx - .15, 8.1, sz + zz), (sx + .45, 8.1, sz + zz + dz * .4 + .05 * (1 - up)), (sx + 1.35, 8.1, sz + zz + dz - .10), (sx + 1.62, 8.1, sz + zz + dz - .16)], .125 - .03 * up, [1.5, 1.2, .75, .8])
    for i in range(9):
        for d in (-1, 1):
            BN.append(K.prim("cone", "btt", K.pbr("a_tth", (.62, .36, .10), .22, coat=.8, bump=.2, bscale=20, col2=(.30, .15, .04), cscale=4), None, loc=(sx + .52 + .13 * i, 7.99, sz - .11 - .022 * i + (.03 if d > 0 else -.10)), rot=(PI if d > 0 else 0, 0, 0), radius1=.026, radius2=.003, depth=.14, vertices=12))
    for q, x in ((-1, 1.9), (1, 2.1), (-1, -1.3), (1, -1.1)):
        L_ = 1.0 if x > 0 else 1.0
        bone([(x, 8.2 + q * .35, 1.65), (x + .28 * L_, 8.2 + q * .42, 1.0), (x - .05, 8.2 + q * .42, .42), (x + .22, 8.2 + q * .42, .06)], .07, [1.3, .9, .9, .6])
    base = [(o, Vector(o.location), i) for i, o in enumerate(BN)]
    LG = K.light("POINT", (0, 0, 0), 190, (1, .72, .34), .12)
    LP = K.empty("lmp", (0, 0, 0))
    V.lathe("lmp", [(0, 0), (.10, 0), (.11, .03), (.05, .05), (.05, .08)], BRAS(), LP, n=40)
    ball(glow("a_ln6", (1, .70, .26), 2.2), LP, (0, 0, .15), .07)
    ball(K.pbr("a_bgl", (.80, .92, .74), .03, alpha=.06, coat=1.), LP, (0, 0, .16), .115)
    ring(BRAS(), LP, (0, 0, .33), .09, .010, (PI / 2, 0, 0))
    DU = [(ball(K.pbr("a_dus", (.62, .46, .20), .95, emit=(1, .62, .20), es=.25), None, (0, 0, -9), .03), random.Random(i)) for i in range(160)]
    DU = [(o, r.uniform(-3.2, 5.2), r.random(), r.uniform(-1, 1), r.random()) for o, r in DU]
    z = ziad((0, 0, 0))
    keylight(.65, (0, 2.6, 1.6))

    def anim(t, lt, u):
        # comes, is lost, comes, is lost
        def there(x):
            s = .10 * (x + 3) / 8
            return min(1, seg(u, .06 + s, .16 + s)) * (1 - seg(u, .32 + s, .38 + s)) + seg(u, .52 + s, .62 + s) * (1 - seg(u, .82 + s, .88 + s))
        for o, p, i in base:
            v = o.bound_box
            x = p.x if p.length > .01 else (v[0][0] + v[6][0]) / 2
            q = ease(max(0, min(1, there(x))))
            o.location = p + Vector((0, 0, -.25 * (1 - q)))
            if "k0" not in o:
                o["k0"] = tuple(o.scale)
            if q < .02:
                o.location.z = -19
        for o, x, p, q, r in DU:
            s = .10 * (x + 3) / 8
            e = 0
            for a in (.32, .82):
                e = max(e, seg(u, a + s, a + s + .17) if u < a + s + .17 else 0)
            o.location = (x + .35 * q * e, 7.6 + .5 * r, max(.03, .5 + 2.6 * p + .15 * q - 2.6 * e * e)) if e > 0 else (0, 0, -9)
            o.scale = (.012 + .03 * r,) * 3
        z.location = (-1.15, 4.75, 0)
        up = ease(seg(u, .0, .10))
        zi(T, t, z, (.44, -.36, lerp(1.0, 1.42, up) + .02 * math.sin(3 * t), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.12 + .3 * math.sin(PI * seg(u, .1, .4)), pitch=-.02, lean=.03, brows=1.0, blink=lt - 1.4)
        LP.location = (-.70, 4.36, lerp(.78, 1.20, up) + .02 * math.sin(3 * t))
        LG.location = (-.60, 4.55, lerp(1.0, 1.5, up))
        LG.data.energy = 190 + 20 * math.sin(11 * t) * math.sin(7 * t)
        dolly(ease(u), (-.55, .85, 1.25), (.55, -.25, 1.55), (-.35, 7, 1.35), (.65, 7.5, 1.70), lerp(25, 21, u), (-.05, .05))
        return {}
    return anim


def s_back(S, T):
    """The last picture: from high above, the evening sea like gold leaf; a tiny island with chair, palm and Burghi turns slowly like a gramophone record; around it circles the brown sail of the lost one; Burghi waves with both arms, climbs on the chair, waves with the hat."""
    P.air("eve50", 1.45)
    SK = mapsky(26., 373, warm=True)
    Se = Sea(.7, (-2, 25), (-14, 14), (140, 100))
    G_ = K.empty("ild", (0, 0, 0))
    r = random.Random(31)
    for i in range(46):
        a, q = r.uniform(0, 2 * PI), r.random() ** .5
        pum(G_, (1.25 * q * math.cos(a), .95 * q * math.sin(a), .02 + .10 * (1 - q)), r.uniform(.16, .34), i, 4)
    PA = K.empty("ppl", (.92, .25, .12), G_)
    cyl(O.WOOD(1), PA, (0, 0, .6), .03, 1.3)
    for i in range(6):
        w = 2 * PI * i / 6
        K.mesh("ppl", np.array([(0, 0, 1.24), (.30 * math.cos(w - .3), .30 * math.sin(w - .3), 1.34), (.58 * math.cos(w), .58 * math.sin(w), 1.12), (.30 * math.cos(w + .3), .30 * math.sin(w + .3), 1.34)]), [(0, 1, 2, 3)], (OLIV(), PETR())[i % 2], PA, smooth=False)
    CH = Chair()
    b = owner()
    FN = K.empty("fin", (0, 0, 0))
    m = 26
    w = np.linspace(0, PI, m)
    K.mesh("fin", np.concatenate([np.stack([1.1 * np.cos(w), 0 * w, 0 * w - .3], -1), np.stack([1.1 * np.cos(w), 0 * w, 1.0 * np.sin(w) ** .8 * (1 + .05 * np.cos(12 * w))], -1)]), OK.grid(m, 2), K.pbr("a_fin", (.30, .13, .035), .7, bump=.6, bscale=8), FN, smooth=False)
    for i in range(8):
        x = -.88 + .25 * i
        for d in (-1, 1):
            K.tube("fnr", [(x, d * .02, -.2), (x, d * .02, .97 * math.sin(math.acos(max(-1, min(1, x / 1.1)))) ** .8)], .026, K.pbr("a_fnr", (.13, .15, .07), .7), FN)
    RI = [ring(IVOR(), None, (0, 0, -9), 1., .010) for _ in range(3)]
    keylight(1.2, (0, 2.8, 2.4))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        x, y = lerp(-.25, .45, u), lerp(6.0, 8.6, u)
        h, rx, ry = swell(Se, t, x, y, .8)
        ro = .45 * t
        G_.location, G_.rotation_euler = (x, y, h + .05), (rx, ry, ro)
        c, s = math.cos(ro), math.sin(ro)
        cx, cy = x + .10 * c, y + .10 * s
        CH.put((cx, cy, h + .26), .2 + .25 * math.sin(ro), 1.15, 0, (rx, ry))
        cl = ease(seg(u, .30, .42))
        w_ = math.sin(9 * t)
        bu(T, t, lt, b, lerp(x - .45, cx, cl), lerp(y - .45, cy - .08, cl), .3 * math.sin(1.2 * t), z=h + lerp(.30, .82, cl) + .25 * math.sin(PI * cl) + .05 * abs(w_) * (cl >= 1), look=(-.2, .2), wide=1.45, brow=1.3, tilt=.10 * w_, arms=(2.55 + .4 * w_, 2.55 - .4 * w_), blink=lt - 1.6)
        a = .75 * t + 1.2
        fx, fy = x + 3.0 * math.cos(a), y + 1.0 + 2.3 * math.sin(a)
        FN.location = (fx, fy, float(Se.h(fx, fy, t)))
        FN.rotation_euler = (0, .05 * math.sin(2 * t), a + PI / 2)
        for i, o in enumerate(RI):
            q = (.4 * t + i / 3) % 1
            o.location = (x, y, h + .05)
            o.scale = (1.5 + 1.8 * q, 1.2 + 1.5 * q, 1 - q)
        dolly(ease(u), (-.45, .95, 1.75), (.55, -1.0, 4.1), (.0, 6.2, .95), (.15, 9.0, .75), lerp(24, 22, u), (.05, -.06))
        return {}
    return anim
