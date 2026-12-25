"""FILM 47, scene 7: the green men.

Lines: 0 Z and this second one... a star that beats like a clock! | 1 B tick... tick... tick... this star is never quiet! | 2 Z Jocelyn Bell heard it as a student... one beat every second and a third! | 3 B a beat so regular? somebody must be making it! | 4 Z that crossed their minds! so they called it, as a joke, the green men! | 5 B and were they really green? | 6 Z no! it was a dead star that turns like a lighthouse! | 7 B I have found it! he owns the shoe! | 8 Z no... the lighthouse comes back every time! and Wow never came back!"""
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
SOURCES = [(2, 2, "APS"), (4, 4, "APS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_beat)), dict(t0=w(1) - .3, f=live(s_tick)), dict(t0=w(2) - .3, f=live(s_field)), dict(t0=w(3) - .3, f=live(s_maker)),
            dict(t0=w(4) - .3, f=live(s_joke)), dict(t0=w(5) - .3, f=live(s_green)), dict(t0=w(6) - .3, f=live(s_light)), dict(t0=w(7) - .3, f=live(s_found)),
            dict(t0=w(8) - .3, f=live(s_never))]


def s_beat(S, T):
    """The hall goes dark; a white-gold ray sweeps over the walls like a hand of a clock, once, twice; at every pass all guests duck; in the middle a small round star turns on one mustard sock; Ziad ducks too, one beat late."""
    palace(.55, True, garland=False)
    pu = Pulsar()
    gs = Guests(16, 71)
    z = B0.ziad((-1.05, 3.55, 0))
    SW = spot(None, (.5, 4.0, 0), .5, .030)
    assert SW or True
    keylight(.7, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .25))
        pu.put(t, (.45, lerp(5.6, 4.25, k), .0 + .06 * abs(math.sin(2 * PI * t / 1.33 / 2))), 0, 1.25, look=(-.3, 0), wide=.7, blink=lt - 2.)
        a = 2 * PI * t / 1.33
        c = max(0, math.cos(a)) ** 6
        d = max(0, math.cos(a - .6)) ** 6
        gs.put(t, .2, look=(0, 0), wide=1.3, z=-.16 * c)
        z.location = (-1.05, 3.55, -.10 * d)
        zi(T, t, z, (lerp(.42, .24, d), -.22, lerp(1.15, 1.42, d), .1, .3), (-.28, -.24, lerp(1.0, 1.38, d), -.1, .3), 1, yaw=.6, pitch=.16 * d, brows=lerp(.6, 1.3, d), blink=.05 if d > .7 else lt - 1.4)
        dolly(u, (-.35, -.35, .85), (.25, -.15, 1.35), (-.05, 4.2, .95), (-.12, 4.1, .98), 26, (-.05, .05))
        return {}
    return anim


def s_tick(S, T):
    """Burghi tries to sleep in a four poster bed, the dead star sits on the bedside table like an alarm clock; every tick lights the room; he pulls the pillow over his ears, puts it under the bell jar, in the drawer: light comes out of every crack."""
    P.air("nite47", .9)
    floor47()
    hb(CAPE(), None, (0, 6.2, 1.8), (5, .06, 1.9), bevel=0)
    hb(O.WOOD(0), None, (-.75, 4.6, .24), (.95, .62, .12), bevel=.03)
    hb(CREAM(), None, (-.75, 4.6, .42), (.92, .58, .10), bevel=.06)
    hb(PETR(), None, (-.45, 4.55, .53), (.66, .60, .05), bevel=.04)
    for x in (-1.68, .18):
        for y in (4.0, 5.2):
            cyl(GILD(), None, (x, y, .95), .03, 1.9)
            ball(GILD(), None, (x, y, 1.93), .06)
    for i in range(12):
        K.tube("drp", [(-1.68 + .169 * i, 5.18, 1.9), (-1.66 + .169 * i, 5.12, 1.2), (-1.69 + .169 * i, 5.16, .5)], .07, MUST(), None)
    hb(O.WOOD(1), None, (.92, 4.3, .32), (.36, .26, .32), bevel=.02)
    DW = K.empty("drw", (.92, 4.03, .42))
    hb(O.WOOD(0), DW, (0, 0, 0), (.30, .02, .12), bevel=.01)
    ball(GILD(), DW, (0, -.03, 0), .025)
    lk = [hb(glow("b_key", (1, .70, .26), 2.4), None, p, s, bevel=.002) for p, s in (((.92, 4.035, .555), (.30, .010, .008)), ((.92, 4.035, .285), (.30, .010, .008)), ((.605, 4.035, .42), (.008, .010, .13)), ((1.235, 4.035, .42), (.008, .010, .13)))]
    pu = Pulsar()
    b = prince(False)
    PI_ = ball(CREAM(), None, (0, 0, -9), (.34, .20, .12))
    fl = K.light("POINT", (.9, 3.2, 1.0), 0, (1, .80, .46), .3)
    keylight(.75, (0, 2.8, 1.3))

    def anim(t, lt, u):
        P_ = 1.33 / 2
        c = max(0, math.cos(2 * PI * t / P_)) ** 6
        ind = u > .62
        dr = math.sin(PI * seg(u, .54, .66))
        DW.location = (.92, 4.03 - .30 * dr, .42)
        pu.put(t, (.92, lerp(4.3, 3.80, seg(u, .52, .58)), lerp(.64, .30, seg(u, .56, .62))) if not ind else (0, 0, -9), -.3, .72, period=P_, look=(-.5, 0), wide=1.1)
        for o in lk:
            o.location.z = abs(o.location.z) if ind else -abs(o.location.z)
        fl.data.energy = 46 * c * (1 if not ind else .7)
        j = c * (1 if u < .5 else .5)
        g = seg(u, .28, .36)
        x = -.85
        up = seg(u, .50, .56) * (1 - seg(u, .68, .74))
        bu(T, t, lt, b, x, 4.35, .25, z=.24 + .10 * j + .1 * up, look=(.6, -.1), wide=lerp(.6, 1.6, j), brow=lerp(-.7, 1., j), tilt=lerp(-.10, .05, j) + .14 * g * math.sin(9 * t) * (1 - up), arms=(lerp(1.6, 2.7, g), lerp(1.7, 2.8, g)), blink=lt - 1.1)
        PI_.location = Vector(b.location) + Vector((0, .05, 1.42)) if g > .5 else (-1.25, 4.8, .58)
        dolly(u, (-.65, .35, .95), (.25, .25, 1.40), (-.05, 4.4, .92), (.0, 4.3, .85), 27, (.05, -.05))
        return {}
    return anim


def s_field(S, T):
    """1967: a field in England with a thousand posts and wires like washing lines, frost, a young woman in a scarf with a paper strip in her hands as long as the field; on it a scruff, the scruff becomes pulses; Ziad taps a glass at each pulse."""
    P.air("dawn47", 1.15)
    ground((.36, .36, .19), (.27, .29, .13))
    for i in range(9):
        for j in range(7):
            cyl(O.WOOD(1), None, (-3.6 + .9 * i, 5.0 + .9 * j, .40), .022, .80)
    for j in range(7):
        for q in (.55, .78):
            K.tube("wir", [(-3.6 + .45 * i, 5.0 + .9 * j, q - .03 * (i % 2)) for i in range(17)], .006, O.BRASS(), None)
    f = Z.folk("lady", (0, 0, 0))
    n = 200
    PP = K.mesh("ppr", np.zeros((2 * n, 3)), OK.grid(n, 2), K.pbr("b_pap", (.80, .70, .48), .9, bump=.05), None)
    TR = K.tube("trc", [(0, 0, 0)] * n, .0075, K.pbr("b_red", (.62, .030, .012), .5), None)
    GL_ = V.lathe("gls", [(0, 0), (.05, .0), (.065, .20), (.06, .20), (.045, .01)], GLASS(.10), None, n=40)
    GL_.location = (1.32, 3.35, .72)
    hb(O.WOOD(0), None, (1.32, 3.35, .36), (.20, .18, .36), bevel=.02)
    SP_ = cyl(GILD(), None, (0, 0, 0), .010, .24)
    z = B0.ziad((.92, 3.55, 0))
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .010, (0, 0, 0)) for _ in range(3)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        f.R.location, f.R.rotation_euler = (-.60, 4.0, 0), (0, 0, -.10)
        f.pose(t, look=(.2, -.6), wide=lerp(1.0, 1.6, seg(u, .3, .42)), brow=lerp(.1, 1.2, seg(u, .3, .42)), nod=.08, blink=lt - 1.6, a=(.30, -.40, .84), b=(-.30, -.40, .84))
        r = .9 * t
        xs = np.linspace(-2.6, 1.9, n)
        zs = .84 + .015 * np.sin(5 * xs + 3 * t) - .20 * np.clip(np.abs(xs + .60) - .45, 0, 9) ** 1.3 * .7
        ys = 3.52 + .05 * np.sin(2 * xs)
        A.put(PP, np.array([(x, y, q + h) for h in (-.13, .13) for x, y, q in zip(xs, ys, zs)]))
        k = seg(u, .12, .42)
        ph = (xs + r) / .42
        pulse = np.exp(-(((ph % 1) - .5) / .07) ** 2) * .15
        noise = .035 * np.sin(31 * (xs + r)) * np.sin(17.3 * (xs + r))
        A.pts(TR, [(x, y - .010, q - .05 + a) for x, y, q, a in zip(xs, ys, zs, noise * (1 - .7 * k) + pulse * k)])
        c = max(0, math.cos(2 * PI * t / 1.33)) ** 8 * (u > .3)
        SP_.location, SP_.rotation_euler = (1.22 - .05 * (1 - c), 3.22, .93), (0, .9 + .5 * (1 - c), 0)
        e = (t / 1.33 + .02) % 1
        for i, o in enumerate(RG):
            o.location, o.scale = (1.32, 3.35, .95 + .3 * e + .05 * i) if u > .3 else (0, 0, -9), (.06 + .22 * e,) * 3
        zi(T, t, z, (.30, -.32, 1.0 + .04 * (1 - c), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.35, brows=.8, blink=lt - 2.1)
        dolly(u, (-.65, .75, 1.15), (.35, -.35, 1.45), (-.25, 4.0, .85), (.15, 4.0, .92), 27, (.05, -.04))
        return {}
    return anim


def s_maker(S, T):
    """What Burghi pictures: inside the star sits a machine room: himself in overalls at a giant drum, a lever, a kettle with a whistle; a small crew hits it exactly in time from a clock with one hand; at every hit a flash goes out of the window."""
    P.air("home47", 1.0)
    ground((.36, .18, .065), (.30, .15, .05))
    hb(BRICK(), None, (0, 6.4, 1.6), (4, .08, 1.8), bevel=0)
    for i in range(3):
        x = -1.9 + 1.9 * i
        K.tube("pip", [(x, 6.2, 0), (x, 6.1, 1.6), (x + .5, 6.0, 2.0), (x + 1.4, 6.1, 2.0)], .07, O.BRASS(), None)
        cyl(CREAM(), None, (x, 5.98, 1.35), .15, .05, (PI / 2, 0, 0), n=50)
        ring(GILD(), None, (x, 5.95, 1.35), .15, .02, (PI / 2, 0, 0))
    cyl(IRON(), None, (.0, 6.28, 1.45), .52, .06, (PI / 2, 0, 0), n=80)
    WN = cyl(glow("b_wfl", (1, .78, .40), 1.2), None, (.0, 6.22, 1.45), .46, .05, (PI / 2, 0, 0), n=80)
    DM = K.empty("drm", (.62, 4.5, .52))
    cyl(S0.TOM(), DM, (0, 0, 0), .62, .86, n=100)
    hd = cyl(CREAM(), DM, (0, 0, .44), .60, .03, n=100)
    for q in (-.42, .43):
        ring(GILD(), DM, (0, 0, q), .625, .03)
    for i in range(10):
        a = 2 * PI * i / 10
        K.tube("drc", [(.63 * math.cos(a), .63 * math.sin(a), -.40), (.63 * math.cos(a + .31), .63 * math.sin(a + .31), .40)], .010, CREAM(), DM)
    CL = K.empty("clk", (1.75, 5.7, 1.45))
    cyl(CREAM(), CL, (0, 0, 0), .42, .05, (PI / 2, 0, 0), n=80)
    ring(GILD(), CL, (0, -.02, 0), .42, .035, (PI / 2, 0, 0))
    HN = K.empty("hnd", (0, -.05, 0), CL)
    hb(INK(), HN, (0, 0, .16), (.018, .008, .19), bevel=.004)
    b = prince(False)
    ML = K.empty("mal", (0, 0, 0))
    cyl(O.WOOD(1), ML, (0, 0, .32), .022, .66)
    ball(MUST(), ML, (0, 0, .70), .13)
    CW = []
    for i in range(4):
        E = K.empty("crw", (0, 0, 0))
        ball((MUST(), PETR(), CREAM(), BRICK())[i], E, (0, 0, .16), (.12, .11, .15))
        ey = Eyes(E, (0, -.105, .21), .42)
        s_ = K.empty("stk", (.13, -.03, .18), E)
        cyl(O.WOOD(1), s_, (0, 0, .13), .010, .28)
        CW.append((E, ey, s_, i))
    fl = K.light("POINT", (0, 5.2, 1.6), 0, (1, .80, .44), .4)
    keylight(1.1, (0, 2.8, 1.3))
    assert WN and hd

    def anim(t, lt, u):
        P_ = 1.33 / 2
        p = (t / P_) % 1
        h = seg(p, .55, 1.) ** 3 if p > .55 else 1 - ease(seg(p, .0, .40))
        c = math.exp(-p * 7)
        HN.rotation_euler = (0, 2 * PI * (t / 1.33), 0)
        DM.scale = (1 + .02 * c, 1 + .02 * c, 1 - .03 * c)
        fl.data.energy = 90 * c
        bu(T, t, lt, b, -.40, 4.05, .85, z=.10 * (1 - h), look=(.6, -.2 + .5 * (1 - h)), wide=1.3, brow=.9, tilt=-.10 * (1 - h) + .06 * h, arms=(lerp(2.7, 1.9, h), lerp(2.6, 1.9, h)), blink=lt - 1.9)
        ML.location, ML.rotation_euler = (-.06, 3.98, lerp(1.45, .98, h)), (0, lerp(-.5, 1.45, h), .1)
        for E, ey, s_, i in CW:
            a = 2.4 + .55 * i
            E.location = (.62 + .98 * math.cos(-a + .9), 4.45 + .62 * math.sin(-a + .9) * .6 - .3, .10 * (1 - h))
            E.rotation_euler = (0, 0, .2)
            ey.put(look=(0, .5), wide=1.2, blink=t + i)
            s_.rotation_euler = (0, .9 * h - .3, 0)
        dolly(u, (.55, -.35, 1.55), (-.25, -.10, 1.30), (.15, 4.7, 1.02), (.25, 4.8, 1.05), 27, (-.05, .05))
        return {}
    return anim


def s_joke(S, T):
    """A long paper strip on a laboratory wall; a big hand of light writes nothing: Ziad pins four paper dolls cut out of green sheet onto the pulses, they have antennae and moustaches; the scientists shake with laughing, one doll waves, all fall silent."""
    P.air("home47", 1.2)
    hb(K.pbr("b_kfl2", (.10, .22, .16), .4, coat=.4), None, (0, 4, -.03), (5, 4, .03), bevel=0)
    hb(K.pbr("b_kw3", (.60, .40, .15), .8, bump=.2, bscale=20), None, (0, 6.0, 1.8), (5, .06, 1.8), bevel=0)
    hb(O.WOOD(0), None, (.25, 5.90, 1.45), (2.0, .04, .62), bevel=.02)
    hb(CREAM(), None, (.25, 5.85, 1.45), (1.92, .02, .40), bevel=.004)
    xs = np.linspace(-1.60, 2.10, 260)
    K.tube("trc", [(x, 5.82, 1.20 + .34 * math.exp(-((((x + 1.6) / .92) % 1 - .5) / .06) ** 2)) for x in xs], .010, K.pbr("b_red", (.62, .030, .012), .5), None)
    DL = []
    for i in range(4):
        E = K.empty("dol", (-1.60 + .92 * (i + .5), 5.79, 1.50))
        g = GREEN(1 + i % 2)
        for p_, s_ in (((0, 0, .17), (.085, .008, .085)), ((0, 0, -.02), (.065, .008, .12)), ((-.045, 0, -.18), (.024, .008, .08)), ((.045, 0, -.18), (.024, .008, .08))):
            ball(g, E, p_, s_)
        for q in (-1, 1):
            K.tube("ant", [(q * .03, 0, .24), (q * .07, 0, .33)], .007, g, E)
            ball(g, E, (q * .07, 0, .34), .016)
            ball(INK(), E, (q * .032, -.012, .19), .014)
        K.tube("mst", [(-.05, -.012, .135), (0, -.012, .155), (.05, -.012, .135)], .009, INK(), E)
        AR = K.empty("arm", (.055, -.004, .06), E)
        ball(g, AR, (.075, 0, 0), (.09, .007, .020))
        ball(g, E, (-.12, -.004, .03), (.08, .007, .020), (0, .5, 0))
        cyl(S0.TOM(), E, (0, -.016, .245), .016, .012, (PI / 2, 0, 0), n=20)
        DL.append((E, AR, i))
    FO = [(Z.folk(k, (0, 0, 0)), i) for i, k in enumerate(("expert1", "clerk2"))]
    z = B0.ziad()
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .05, .50) * 4
        for E, AR, i in DL:
            e = ease(min(1, max(0, k - i)))
            E.scale = (e + .001,) * 3
            E.rotation_euler = (0, .10 * math.sin(3 * t + i), 0)
            AR.rotation_euler = (0, -.7 + (.55 * math.sin(12 * t) if i == 2 and u > .74 else 0), 0)
        i = min(3, int(k))
        x = lerp(-1.25, 1.0, seg(u, .02, .50))
        bk = seg(u, .54, .62)
        z.location = (lerp(x - .30, .92, bk), lerp(5.0, 4.6, bk), 0)
        zi(T, t, z, (lerp(.36, .28, bk), lerp(.30, -.30, bk), lerp(1.42, 1.05, bk), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(2.1, .25, bk) if u < .54 or bk < 1 else .25, brows=lerp(.5, 1.1, seg(u, .75, .8)), blink=lt - 2.6)
        q = 1 - seg(u, .76, .80)
        for f, j in FO:
            f.R.location, f.R.rotation_euler = ((-1.55, -.75)[j], (4.0, 4.35)[j], .05 * q * abs(math.sin(11 * t + j))), (0, 0, (.35, .2)[j])
            f.pose(t, look=(.4, .5), wide=lerp(1.8, .6, q), brow=lerp(1.4, .7, q), talk=q * (.5 + .5 * math.sin(16 * t + j)), tilt=.10 * q * math.sin(8 * t + j), blink=9. if q < .5 else .05, a=(.22, -.32, .80), b=(-.22, -.32, .80))
        dolly(u, (-.55, .35, 1.45), (.25, .55, 1.35), (.0, 5.2, 1.20), (.05, 5.2, 1.22), 27, (.05, -.04))
        return {}
    return anim


def s_green(S, T):
    """Burghi looks for the truth with paint pots: three small beings on a turntable in three greens, he holds colour cards against them like a painter: apple? olive? moss?; he falls into the pot himself and comes up green, one eye open."""
    P.air("home47", 1.2)
    ground((.36, .18, .065), (.30, .15, .05))
    TB = K.empty("tbl", (.62, 4.5, 0))
    cyl(O.WOOD(1), TB, (0, 0, .28), .85, .08, n=100)
    cyl(IRON(), None, (.62, 4.5, .12), .10, .26)
    AL = []
    for i in range(3):
        a = 2 * PI * i / 3
        E = K.empty("aln", (.48 * math.cos(a), .48 * math.sin(a), .32), TB)
        g = GREEN((0, 2, 4)[i])
        ball(g, E, (0, 0, .20), (.13, .11, .20))
        ball(g, E, (0, 0, .52), (.20, .16, .17))
        for q in (-1, 1):
            K.tube("ant", [(q * .07, 0, .66), (q * .12, 0, .80)], .010, g, E)
            ball(MUST(), E, (q * .12, 0, .82), .03)
        AL.append((E, Eyes(E, (0, -.150, .55), .62), a, i))
    PT = K.empty("pot", (-1.02, 3.75, 0))
    V.lathe("pot", [(0, 0), (.40, 0), (.42, .52), (.45, .54), (.40, .54), (.38, .03), (0, .02)], IRON(), PT, n=90)
    cyl(GREEN(2), PT, (0, 0, .46), .39, .02, n=90)
    ring(GILD(), PT, (0, 0, .40), .425, .015)
    b = prince()
    FA = K.empty("fan", (0, 0, 0))
    for i in range(6):
        c = hb(GREEN(i) if i % 2 else (MUST(), PETR(), S0.TOM())[i // 2], FA, (.17 * math.sin(-.9 + .36 * i), 0, .17 * math.cos(-.9 + .36 * i)), (.045, .004, .15), (0, -.9 + .36 * i, 0), bevel=.004)
        assert c
    DR = [(ball(GREEN(2), None, (0, 0, -9), .035), i) for i in range(16)]
    HD = []
    for q in (0, 1):
        o = ball(GREEN(2), None, (0, 0, -9), (.31, .29, .10))
        HD.append(o)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        TB.rotation_euler = (0, 0, .9 * t)
        for E, ey, a, i in AL:
            E.rotation_euler = (0, 0, -.9 * t - .25)
            ey.put(look=(-.7, 0), wide=1.2, blink=t + i, brow=.6)
        k = seg(u, .50, .60)
        up = ease(seg(u, .68, .78))
        x = lerp(-.55, -1.02, ease(k))
        zz = .55 * math.sin(PI * k) + (lerp(0, -.75, seg(k, .55, 1.)) if k > .55 else 0)
        zz = lerp(zz, -.18, up) if u > .66 else zz
        bu(T, t, lt, b, x, 3.75, lerp(.75, .20, k), z=zz, look=(.5 if u < .5 else .1, 0), wide=lerp(1.0, 1.5, up), brow=lerp(.2, 1.2, k), tilt=lerp(.10 * math.sin(3 * t), .05 * math.sin(4 * t), k), arms=(1.8 + 1. * k * (1 - up), 2.2 + .6 * k * (1 - up)), blink=lt - 1.3)
        FA.location, FA.rotation_euler = (x + .52, 3.52, 1.05) if u < .5 else (-.30, 3.2, .04), (0, .12 * math.sin(4 * t), .2) if u < .5 else (PI / 2 - .1, 0, .4)
        sp = seg(u, .58, .74)
        for o, i in DR:
            a = 2 * PI * i / 16
            o.location = (-1.02 + .8 * sp * math.cos(a), 3.75 + .6 * sp * math.sin(a), .55 + 1.5 * 4 * sp * (1 - sp) * (.6 + .4 * (i % 3) / 2)) if 0 < sp < 1 else (0, 0, -9)
        HD[0].location = Vector(b.location) + Vector((0, .02, 1.60)) if up > 0 else (0, 0, -9)
        HD[1].location, HD[1].scale = (Vector(b.location) + Vector((.02, -.05, .82)) if up > 0 else (0, 0, -9)), (.26, .24, .07)
        dolly(u, (.45, -.35, 1.35), (-.45, -.15, 1.25), (.10, 4.2, .85), (-.12, 4.1, .82), 27, (-.05, .05))
        return {}
    return anim


def s_light(S, T):
    """The truth: a lighthouse on a cliff over a night sea; Ziad on the gallery lifts the roof of the lamp: in there sits the small star and turns; a ship far out gets the light in its face at every turn: tick, tick; the sea glitters in amber."""
    P.air("nite47", 1.25)
    stars(320, 88)
    Se = Sea()
    HI = V.lathe("clf", [(0, .92), (.8, .90), (1.1, .70), (1.3, .20), (1.7, -.4)], K.pbr("b_clf", (.19, .13, .07), .9, bump=1.2, bscale=4), None, n=60)
    HI.location = (.55, 6.0, -.25)
    V.lathe("clf", [(0, 0), (.9, -.01), (1.15, -.10), (1.3, -.6)], K.pbr("b_clf", (.19, .13, .07), .9, bump=1.2, bscale=4), None, n=60).location = (-.9, 3.4, .0)
    LT = K.empty("lth", (.55, 6.0, .62))
    for i in range(6):
        r0, r1 = .46 - .035 * i, .46 - .035 * (i + 1)
        V.lathe("lth", [(r0, .30 * i), (r1, .30 * (i + 1))], (CREAM(), S0.TOM())[i % 2], LT, n=60)
    cyl(IRON(), LT, (0, 0, 1.82), .40, .05, n=60)
    for i in range(12):
        a = 2 * PI * i / 12
        cyl(IRON(), LT, (.37 * math.cos(a), .37 * math.sin(a), 1.93), .008, .20)
    ring(IRON(), LT, (0, 0, 2.03), .37, .012)
    RF = V.lathe("rof", [(0, .30), (.10, .24), (.30, .02), (.31, 0), (0, .01)], S0.TOM(), LT, n=60)
    pu = Pulsar()
    SP = K.empty("shi", (-2.1, 9.5, .05))
    SHU = V.lathe("shu", [(0, 0), (.20, .05), (.30, .20), (.31, .26), (0, .25)], BRICK(), SP, n=40)
    SHU.scale = (1.6, .7, 1)
    for x in (-.1, .16):
        cyl(O.WOOD(0), SP, (x, 0, .55), .012, .7)
        hb(CREAM(), SP, (x, -.01, .62), (.11, .006, .20), bevel=.02)
    es = Eyes(SP, (0, -.225, .17), .55)
    sl = K.light("POINT", (-2.1, 8.6, .6), 0, (1, .80, .44), .2)
    z = B0.ziad()
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, [])
        k = ease(seg(u, .20, .44))
        RF.location = (.0, .0, lerp(2.42, 2.85, k) + .02 * math.sin(3 * t))
        RF.rotation_euler = (0, .35 * k, 0)
        pu.put(t, (.55, 6.0, 2.42), 0, .62, look=(-.3, -.1), wide=1.0)
        c = max(0, math.cos(2 * PI * t / 1.33 + .9)) ** 8
        sl.data.energy = 60 * c
        SP.location, SP.rotation_euler = (lerp(-2.4, -1.9, u), 9.5, .05 + .05 * math.sin(1.6 * t)), (0, .06 * math.sin(1.3 * t), 0)
        es.put(look=(.5, .4), wide=.8 + .9 * c, blink=t if c < .3 else 9., brow=1.2 * c)
        z.location = (-.62, 3.6, .0)
        zi(T, t, z, (lerp(.36, .46, k), -.12, lerp(1.1, 1.52, k), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.65, pitch=-.16, brows=.9, blink=lt - 1.7)
        dolly(u, (-.35, -.55, 1.15), (.25, -.35, 1.75), (.0, 5.6, 1.35), (.05, 5.6, 1.95), 25, (.05, -.05))
        return {}
    return anim


def s_found(S, T):
    """Burghi is certain: he lifts the star onto his shoulders like a champion, showers of paper, guests cheer, a winner's stand with a golden cup; he pushes the shoe onto the mustard sock: it fits, almost; the star turns and the shoe flies off in a circle."""
    palace(1., True)
    gs = Guests(20, 99)
    pu = Pulsar()
    b = prince()
    sh = Shoe()
    for i, (x, h) in enumerate(((.35, .42), (-.45, .28), (1.15, .18))):
        hb(MARB(i % 2), None, (x, 4.2, h / 2), (.39, .30, h / 2), bevel=.02)
        U.number("123"[i], .20, S0.TOM(), None, (x, 3.885, h / 2), ext=.012)
    r = random.Random(6)
    CF = [(hb((MUST(), S0.TOM(), CREAM(), PETR())[i % 4], None, (0, 0, -9), (.035, .025, .003), bevel=0), r.uniform(-2.4, 2.4), r.uniform(3.0, 5.6), r.random()) for i in range(80)]
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, 1.4, look=(0, .2), wide=1.4)
        for o, x, y, p in CF:
            f = (p + .28 * t) % 1
            o.location, o.rotation_euler = (x + .1 * math.sin(6 * t + 9 * p), y, 2.6 * (1 - f)), (5 * t + 9 * p, 3 * t, 7 * p)
        k = ease(seg(u, .30, .42))
        fl = seg(u, .62, 1.)
        P_ = lerp(1.33, .5, fl)
        x, zz = .35, .42 + .05 * abs(math.sin(5 * t))
        pu.put(t, (x, 4.2, zz), 0, 1.0, period=P_, look=(-.2, -.4), wide=1.2, talk=.4, lift=k * (1 - fl))
        a = 9 * (t - T.w(7)) * (fl > 0)
        if fl > 0:
            R_ = .30 + 1.0 * fl
            p = Vector((x + R_ * math.sin(a), 4.2 - R_ * .7 * math.cos(a), zz + .15 + .9 * fl))
            sh.put(p, (0, 0, a), 1.0, (6 * t) % 7)
        else:
            sh.put(Vector((lerp(-.25, x + .02, k), lerp(3.40, 3.88, k), lerp(1.0, zz + .14, k))), (0, 0, lerp(-.8, .1, k)), 1.0, (3 * t) % 7)
        bu(T, t, lt, b, -.72, 3.5, .75, z=.05 * abs(math.sin(6 * t)), look=(.6, .3 * fl), wide=1.4 + .3 * fl, brow=1.1, tilt=.08 * math.sin(5 * t), arms=(2.5 - .5 * k, 2.4 - .3 * k + .3 * fl), blink=lt - 1.5)
        dolly(u, (.45, -.45, .95), (-.15, -.35, 1.45), (.05, 4.1, .98), (.08, 4.1, 1.10), 27, (-.05, .05))
        return {}
    return anim


def s_never(S, T):
    """A calendar as a long wall of little doors at night; in the row below a lamp goes on behind every door, tick tick tick, the lighthouse; in the row above one single door lights up once, at its first; Ziad walks past the rest: dark, dark, dark."""
    P.air("nite47", 1.05)
    floor47()
    hb(CAPE(), None, (0, 5.4, 1.35), (5, .08, 1.35), bevel=.01)
    hb(GILD(), None, (0, 5.38, 2.72), (5, .10, .04), bevel=.01)
    ga = glow("b_dr", (1, .66, .26), 1.1)
    DD = []
    for j in range(2):
        for i in range(12):
            x, zz = -2.45 + .52 * i, .62 + 1.12 * j
            hb(K.pbr("b_hol%d" % (i + 12 * j), (.045, .035, .025), .9), None, (x, 5.31, zz), (.19, .015, .38), bevel=.004)
            g_ = hb(ga, None, (x, 5.295, -9), (.185, .010, .375), bevel=.004)
            D_ = K.empty("ddr", (x - .19, 5.285, zz))
            hb((O.WOOD(0), PETR())[j], D_, (.19, -.012, 0), (.185, .014, .37), bevel=.008)
            ball(GILD(), D_, (.31, -.035, 0), .020)
            DD.append((D_, g_, i, j, zz))
    n1 = U.number("Q", .34, S0.TOM(), None, (-2.45 + .52 * 1, 5.26, 1.74), ext=.02)
    pu = Pulsar()
    z = B0.ziad()
    l_ = K.light("POINT", (0, 4.8, .7), 0, (1, .70, .28), .2)
    keylight(.95, (0, 2.8, 1.3))
    assert n1

    def anim(t, lt, u):
        q = seg(u, .02, .94) * 12
        for D_, g_, i, j, zz in DD:
            if j == 0:
                c = 1. if q - i > 0 else 0.
                c = c * max(.45, math.exp(-(q - i) * 1.2))
                op = ease(min(1, max(0, (q - i) * 2)))
            else:
                op = 1. if i == 1 else .10 * math.exp(-((q - i - .3) / .5) ** 2)
                c = 1. if i == 1 else 0
            D_.rotation_euler = (0, 0, -1.9 * op if j == 0 or i == 1 else -.6 * op)
            g_.location.z = zz if c > 0 else -9
        x = -2.45 + .52 * q
        l_.location, l_.data.energy = (x, 4.75, .8), 20
        pu.put(t, (min(2.6, x + .10), 4.72, .05 * abs(math.sin(5 * t))), 0, .62, period=.66, look=(.4, 0), wide=1.)
        zx = lerp(-1.75, .85, ease(seg(u, .05, .95)))
        z.location = (zx, 3.75, 0)
        g = seg(u, .62, .72)
        zi(T, t, z, (lerp(.34, .30, g), lerp(.10, -.30, g), lerp(1.42, 1.02, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.9, .15, g), brows=lerp(.8, 1.0, g), blink=lt - 1.9)
        dolly(u, (lerp(-1.6, .4, u), .25, 1.25), (lerp(-1.6, .4, u) + .3, .05, 1.40), (lerp(-1.45, .4, u), 5.0, 1.28), (lerp(-1.45, .4, u), 5.0, 1.28), 26, (.05, -.05))
        return {}
    return anim
