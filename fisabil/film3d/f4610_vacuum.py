"""FILM 46, scene 10: no air and no shade.

Lines: 0 Z the door opened... and he was alone before the emptiness! | 1 B why do I hear nothing?! | 2 Z there is no air there... so no sound! | 3 B and a human without a suit... how long does he last? | 4 Z he faints after seconds! | 5 B and Dabdoub? how many minutes will he last? | 6 Z ten whole days! | 7 B ten days?! that is a holiday... not an act! | 8 Z but the Sun of space burns... and there is no shade!"""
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
SOURCES = [(6, 6, "Discover")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_alone)), dict(t0=w(1) - .3, f=live(s_hear)), dict(t0=w(2) - .3, f=live(s_bell)), dict(t0=w(3) - .3, f=live(s_human)),
            dict(t0=w(4) - .3, f=live(s_seconds)), dict(t0=w(5) - .3, f=live(s_minutes)), dict(t0=w(6) - .3, f=live(s_days)), dict(t0=w(7) - .3, f=live(s_holiday)),
            dict(t0=w(8) - .3, f=live(s_sun))]


def s_alone(S, T):
    """Silence. The golden capsule over the Earth opens its lid slowly; in it on a cushion the small barrel with a ticket; the camera floats nearer; the bow tie rises by itself and sails off."""
    P.air("orb46", 1.0)
    stars()
    ea = earth()
    CP = Capsule()
    CP.E.scale = (1.5,) * 3
    IN_ = K.empty("ins", (0, -.05, .06), CP.E)
    ball(S0.TOM(), IN_, (0, 0, -.10), (.38, .36, .14))
    d = Dab(par=IN_)
    BW = K.empty("bwt", (0, 0, 0))
    for q in (-1, 1):
        ball(S0.TOM(), BW, (q * .075, 0, 0), (.070, .030, .046), (0, q * .2, 0))
    ball(CREAM(), BW, (0, -.02, 0), (.026, .022, .026))
    TK = hb(MUST(), None, (0, 0, 0), (.12, .004, .07), bevel=.006)
    U.number("1", .09, INK(), TK, (0, -.008, 0), (PI / 2, 0, 0), ext=.002)
    l = K.light("SUN", (6, -4, 6), 2.6, (1, .88, .66), .02)
    l.rotation_euler = (.7, .7, 0)
    keylight(.7, (0, 2.6, 1.3))

    def anim(t, lt, u):
        ea.rotation_euler = (0, 0, .04 * t)
        op = ease(seg(u, .12, .52))
        CP.put((.05, 4.4, 1.05 + .03 * math.sin(.8 * t)), (.40 + .04 * math.sin(.6 * t), .08 * math.sin(.5 * t), .18 * math.sin(.4 * t)), op)
        d.put(0, (0, .0, .0), 0, tun=1., s=.55, rot=(0, 0, -1.1))
        d.E.scale = (.55 * (op > .02) + .001,) * 3
        f = seg(u, .48, 1.)
        BW.location, BW.rotation_euler = ((.05 + .9 * f, 3.9 - .5 * f, 1.4 + .75 * f) if op > .5 else (0, 0, -9)), (1.6 * f, 2.4 * f, .8 * f)
        TK.location, TK.rotation_euler = ((-.25 - 1.0 * f, 4.0 - .5 * f, 1.35 + .35 * f) if op > .5 else (0, 0, -9)), (.9 * f, 1.7 * f, -.8 * f)
        k = ease(u)
        dolly(k, (-1.1, -1.9, 1.9), (.25, 1.05, 1.95), (.0, 5.2, .75), (.05, 4.4, 1.20), lerp(27, 30, k), (.10, -.04))
        return {}
    return anim


def s_hear(S, T):
    """Burghi drifts on a cord, his mouth moves, he bangs two pan lids together before his ear, blows a trumpet, looks into it; nothing; he turns a small knob at his ear."""
    P.air("orb46", 1.1)
    stars()
    ea = earth((1.6, 19, -9.0), 8.0)
    b = master()
    PL = [K.empty("pll", (0, 0, 0)) for _ in range(2)]
    for E in PL:
        V.lathe("pll", [(.26, 0), (.24, .02), (.10, .05), (0, .055)], O.BRASS(), E, n=60)
        ring(LEATHER(), E, (0, 0, .09), .045, .014, (PI / 2, 0, 0))
    TP = K.empty("tpt", (0, 0, 0))
    V.lathe("tpt", [(.022, 0), (.024, .34), (.045, .46), (.13, .58), (.14, .585)], O.BRASS(), TP, n=50)
    K.tube("tpt", [(0, 0, .08), (-.08, 0, .10), (-.10, 0, .20), (-.08, 0, .30), (0, 0, .32)], .016, O.BRASS(), TP)
    CO = K.tube("cor", [(0, 0, 0)] * 16, .018, S0.TOM(), None)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        ea.rotation_euler = (0, 0, .04 * t)
        r = .10 * math.sin(.8 * t)
        p = Vector((-.10 + .08 * math.sin(.7 * t), 3.3, .28 + .07 * math.sin(.9 * t)))
        on = u < .46
        s = abs(math.sin(8 * t)) if on else 1
        for q, E in zip((-1, 1), PL):
            c = p + Vector((q * (.10 + .30 * s), -.42, 1.02))
            f = seg(u, .46, .70)
            E.location = c if on else p + Vector((q * (.40 + 1.8 * f), -.42 + .4 * f, 1.02 + .9 * f))
            E.rotation_euler = (0, q * PI / 2 + (0 if on else 3 * f * q), 0)
        k = ease(seg(u, .50, .60))
        TP.location, TP.rotation_euler = (p + Vector((.05, -.42, 1.02)) if u > .48 else Vector((0, 0, -9))), (lerp(PI, PI / 2 + .15, k), 0, .25)
        a = p + Vector((-.25, .1, .35))
        A.pts(CO, [a.lerp(Vector((-3.4, 5.4, 1.2)), i / 15) + Vector((0, 0, .30 * math.sin(3 * PI * i / 15 + .8 * t) * math.sin(PI * i / 15))) for i in range(16)])
        q = ease(seg(u, .74, .84))
        bu(T, t, lt, b, p.x, p.y, .15 + .2 * math.sin(.6 * t), z=p.z, look=(.35 * math.sin(3 * t), lerp(-.1, .1, q)), wide=lerp(1.3, 1.6, q), brow=1.1, tilt=r + .12 * q, arms=((1.9 + .25 * s, 1.9 + .25 * s) if on else (lerp(2.0, 2.6, q), 2.0)), blink=lt - 1.3)
        dolly(u, (.45, .10, 1.55), (-.25, .35, 1.25), (.05, 3.8, 1.35), (-.05, 3.8, 1.35), 28, (-.10, .10))
        return {}
    return anim


def s_bell(S, T):
    """Ziad with a glass bell and an alarm clock that rings itself silly under it: rings of sound come to the glass; he works the pump, the rings fade, the hammer still beats, no ring left."""
    P.air("eve46", 1.1)
    ground((.36, .18, .065), (.30, .15, .05))
    cyl(O.WOOD(1), None, (.45, 3.7, .36), .95, .72, n=80)
    cyl(LEATHER(), None, (.45, 3.7, .735), .58, .03, n=70)
    V.lathe("bel", [(.52, .75), (.52, 1.35), (.44, 1.70), (.25, 1.92), (0, 1.98)], GLASS(.07), None, n=80).location = (.45, 3.7, 0)
    ring(O.BRASS(), None, (.45, 3.7, .77), .53, .022, (0, 0, 0))
    ball(O.BRASS(), None, (.45, 3.7, 2.02), .05)
    AC = K.empty("alc", (.45, 3.7, 1.12))
    cyl(S0.TOM(), AC, (0, 0, 0), .27, .16, (PI / 2, 0, 0), n=60)
    cyl(CREAM(), AC, (0, -.09, 0), .22, .02, (PI / 2, 0, 0), n=60)
    for j in range(12):
        g = 2 * PI * j / 12
        hb(INK(), AC, (.18 * math.sin(g), -.103, .18 * math.cos(g)), (.008, .003, .018), (0, g, 0), bevel=0)
    hb(INK(), AC, (.0, -.105, .06), (.009, .003, .08), bevel=0)
    hb(INK(), AC, (.05, -.105, .0), (.06, .003, .010), bevel=0)
    for q in (-1, 1):
        ball(O.BRASS(), AC, (q * .15, 0, .32), (.10, .10, .075), (0, q * .45, 0))
        K.tube("alc", [(q * .14, 0, -.22), (q * .20, 0, -.35)], .022, O.BRASS(), AC)
    HM = K.empty("hmr", (0, 0, .27), AC)
    K.tube("hmr", [(0, 0, 0), (0, 0, .13)], .012, INK(), HM)
    ball(INK(), HM, (0, 0, .14), (.045, .025, .025))
    RG = [K.mesh("rng", np.zeros((120, 3)), OK.grid(60, 2), glow("o_rgn", (1, .66, .20), .9), None) for _ in range(5)]
    a = np.linspace(0, 2 * PI, 60)
    PU = K.empty("pmp", (-.42, 3.15, 0))
    cyl(O.BRASS(), PU, (0, 0, .36), .085, .72, n=40)
    ring(PETR(), PU, (0, 0, .70), .09, .02, (0, 0, 0))
    RD = K.empty("rod", (0, 0, 0), PU)
    cyl(CREAM(), RD, (0, 0, .75), .018, .5)
    cyl(O.WOOD(0), RD, (0, 0, 1.0), .028, .34, (0, PI / 2, 0))
    K.tube("hos", [(-.42, 3.10, .10), (-.15, 2.85, .05), (.10, 3.0, .40), (.05, 3.25, .74)], .028, INK(), None)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        air = 1 - ease(seg(u, .24, .78))
        sh = .012 * math.sin(60 * t)
        AC.location, AC.rotation_euler = (.45 + sh, 3.7, 1.12), (0, .05 * math.sin(47 * t), 0)
        HM.rotation_euler = (0, .55 * math.sin(50 * t), 0)
        for i, o in enumerate(RG):
            f = (1.1 * t + i / 5) % 1
            r_ = .30 + 1.05 * f * (.35 + .65 * air)
            w = .020 * air * math.sin(PI * f) + .0002
            A.put(o, np.concatenate([np.stack([.45 + (r_ + q) * np.cos(a), 0 * a + 3.45, 1.15 + (r_ + q) * np.sin(a)], -1) for q in (-w, w)]) if air > .02 else np.zeros((120, 3)) - 9)
        p = .5 + .5 * math.sin(6.5 * t)
        on = seg(u, .18, .24) * (1 - seg(u, .80, .86))
        RD.location.z = .26 * p * on
        z.location = (-.62, 3.45, 0)
        q = ease(seg(u, .82, .92))
        zi(T, t, z, (lerp(.32, .40, q), lerp(-.30, -.10, q), lerp(1.0 + .26 * p * on, 1.5, q), .1, .2), (lerp(.08, -.26, q), -.30, lerp(1.0 + .26 * p * on, 1.0, q), -.1, .3), 1, yaw=.25, pitch=.10 * on, lean=.05 * p * on, brows=.8, blink=lt - 1.0)
        dolly(u, (-.35, .15, 1.45), (.30, .35, 1.30), (.05, 3.7, 1.20), (.18, 3.7, 1.20), 28, (.04, -.04))
        return {}
    return anim


def s_human(S, T):
    """Burghi measures Ziad with a stop watch: puts a fish bowl over his head, takes it off, Ziad folds his arms, eyebrow; behind them the big door of a ship with a warning sign."""
    P.air("orb46", 1.0)
    hb(K.pbr("o_hul", (.62, .54, .34), .45, metal=.3), None, (0, 5.6, 2.0), (6, .05, 3), bevel=0)
    for i in range(7):
        hb(K.pbr("o_hu2", (.46, .38, .22), .5, metal=.3), None, (-4.5 + 1.5 * i, 5.53, 2.0), (.04, .02, 3), bevel=0)
        for j in range(8):
            ball(O.BRASS(), None, (-4.4 + 1.5 * i, 5.52, .3 + .45 * j), .022)
    ground((.36, .20, .08), (.30, .16, .055))
    DR = K.empty("dor", (.25, 5.45, 1.35))
    cyl(PETR(), DR, (0, 0, 0), 1.05, .12, (PI / 2, 0, 0), n=90)
    ring(O.BRASS(), DR, (0, -.05, 0), 1.08, .09, (PI / 2, 0, 0))
    for i in range(12):
        ball(LEATHER(), DR, (1.08 * math.cos(i * PI / 6), -.14, 1.08 * math.sin(i * PI / 6)), .035)
    WL = K.empty("whl", (0, -.14, 0), DR)
    ring(S0.TOM(), WL, (0, 0, 0), .34, .035, (PI / 2, 0, 0))
    for i in range(3):
        cyl(S0.TOM(), WL, (0, 0, 0), .022, .68, (0, PI * i / 3, 0))
    b = master()
    z = C0.ziad()
    FB = K.empty("fbw", (0, 0, 0))
    ball(GLASS(.08), FB, (0, 0, 0), .30)
    ring(O.BRASS(), FB, (0, 0, -.24), .19, .022, (0, 0, 0))
    SW = K.empty("stw", (0, 0, 0))
    cyl(O.BRASS(), SW, (0, 0, 0), .12, .04, (PI / 2, 0, 0), n=50)
    cyl(CREAM(), SW, (0, -.022, 0), .10, .01, (PI / 2, 0, 0), n=50)
    cyl(O.BRASS(), SW, (0, 0, .14), .022, .05)
    H = hb(S0.TOM(), SW, (0, -.03, .035), (.006, .002, .045), bevel=0)
    assert H
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        WL.rotation_euler = (0, .5 * math.sin(.8 * t), 0)
        k = ease(seg(u, .06, .24))
        o = ease(seg(u, .60, .74))
        z.location = (.62, 3.35, 0)
        hd = Vector((.62, 3.33, 1.66))
        FB.location = hd.lerp(Vector((-.05, 2.9, 1.85)), 1 - k) if u < .6 else hd.lerp(Vector((-.05, 2.9, 1.95)), o)
        zi(T, t, z, (.20, -.26, 1.10, .1, .1), (-.18, -.30, 1.05, -.1, .1), 1, yaw=-.40, brows=lerp(.2, 1.1, seg(u, .3, .5)), tilt=.06 * seg(u, .3, .5), blink=lt - .8)
        SW.location, SW.rotation_euler = (-.98, 2.80, 1.22 + .02 * math.sin(4 * t)), (0, 0, .2)
        bu(T, t, lt, b, -.66, 3.2, .50, look=(lerp(.7, -.35, seg(u, .32, .40)) if u < .58 else .7, lerp(.2, -.3, seg(u, .32, .40)) if u < .58 else .2), wide=1.2, brow=.7, tilt=.05 * math.sin(3 * t), arms=(2.05, 2.5 if .02 < u < .24 or u > .58 else 1.6), blink=lt - 1.2)
        dolly(u, (.35, .05, 1.50), (-.10, .30, 1.40), (.0, 4.0, 1.30), (.05, 4.0, 1.32), 29, (-.04, .04))
        return {}
    return anim


def s_seconds(S, T):
    """A long bench with a wooden dummy in pyjamas; a row of ten lamps goes on one by one; at the tenth the dummy tips over like a tree onto a mattress; Ziad closes the book."""
    P.air("orb46", 1.1)
    stars(120)
    ground((.36, .20, .08), (.30, .16, .055))
    DM = K.empty("dmy", (.75, 3.6, .30))
    wm = O.WOOD(1)
    ball(wm, DM, (0, 0, .55), (.17, .13, .26))
    ball(wm, DM, (0, 0, 1.02), (.15, .14, .18))
    for q in (-1, 1):
        K.tube("dmy", [(q * .16, 0, .72), (q * .30, 0, .56), (q * .34, -.05, .36)], .050, wm, DM)
        K.tube("dmy", [(q * .08, 0, .34), (q * .10, 0, .16), (q * .10, 0, 0)], .060, wm, DM)
        ball(O.BRASS(), DM, (q * .30, 0, .56), .055)
        ball(LEATHER(), DM, (q * .10, -.05, .02), (.07, .12, .05))
    for i in range(4):
        ring((S0.TOM(), CREAM())[i % 2], DM, (0, 0, .42 + .08 * i), .155 - .02 * abs(i - 1.5) * .6, .035, (0, 0, 0))
    ey = Eyes(DM, (0, -.13, 1.05), .62)
    hb(PETR(), None, (.75, 3.6, .15), (.42, .34, .15), bevel=.02)
    hb(CREAM(), None, (1.95, 3.6, .12), (.72, .42, .12), bevel=.08)
    for i in range(5):
        hb(S0.TOM(), None, (1.40 + .28 * i, 3.6, .125), (.05, .425, .122), bevel=.05)
    LM = []
    for i in range(10):
        x = -1.15 + .30 * i
        cyl(LEATHER(), None, (x, 4.7, 2.10), .115, .08, (PI / 2, 0, 0), n=30)
        LM.append((ball(K.pbr("o_lof", (.34, .20, .08), .4, coat=.5), None, (x, 4.65, 2.10), .09), ball(glow("o_lon", (1, .72, .24), .95), None, (x, 4.64, 2.10), .092)))
    hb(O.WOOD(0), None, (.20, 4.78, 2.10), (1.75, .03, .17), bevel=.02)
    BK = [K.empty("bok", (0, 0, 0)) for _ in range(2)]
    for q, E in zip((-1, 1), BK):
        hb(S0.TOM(), E, (q * .10, .012, 0), (.10, .008, .14), bevel=.004)
        hb(CREAM(), E, (q * .095, -.004, 0), (.09, .012, .13), bevel=.003)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))
    fl = .66

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        n = 10 * seg(u, .06, fl)
        for i, (o, p) in enumerate(LM):
            p.location.y = 4.64 if n >= i + .8 else 4.95
        w = seg(u, .30, fl)
        f = max(0, u - fl) * dur
        a = min(PI / 2, 2.6 * f * f)
        bo = .10 * math.sin(14 * (f - .78)) * math.exp(-5 * (f - .78)) if f > .78 else 0
        DM.rotation_euler = (0, .10 * w * math.sin(4 * t) + a - abs(bo), 0)
        DM.location = (.75 + .30 * math.sin(a), 3.6, .30 + .02 * math.sin(a))
        ey.put(look=(.2 * math.sin(2 * t), .2 * w), wide=lerp(1.1, .5, w), brow=.7, blink=0. if a > .8 else lt - 1.1)
        z.location = (-.95, 3.25, 0)
        c = Vector(z.location) + Vector((.10, -.40, 1.14))
        q = ease(seg(u, .84, .90))
        for s, E in zip((-1, 1), BK):
            E.location, E.rotation_euler = c, (-.5, 0, s * (.18 + 1.35 * q))
        zi(T, t, z, (.20, -.36, 1.05, .1, .2), (-.02, -.38, 1.05, -.1, .2), 1, yaw=lerp(.15, .5, seg(u, .3, .4)), pitch=lerp(.12, .0, seg(u, .3, .4)), brows=.8, blink=lt - .9)
        dolly(u, (-.35, .0, 1.35), (.40, -.05, 1.30), (.0, 3.9, 1.18), (.35, 3.9, 1.10), 27, (.04, -.05))
        return {}
    return anim


def s_minutes(S, T):
    """The two of them on the ladder under the stars with a telescope: Burghi holds up claws, one, two, three; in the round picture of the glass the barrel drifts calmly past, a snoring bubble... a night cap."""
    P.air("orb46", 1.05)
    stars()
    LE = Lens(back=K.pbr("o_nsk", (.010, .016, .022), .9))
    for i in range(18):
        ball(glow("i_str", (1, .92, .66), 1.6), LE.I, (.85 * math.sin(2.4 * i) * math.sqrt(i / 18), .20, .85 * math.cos(2.4 * i) * math.sqrt(i / 18)), .012)
    d = Dab(par=LE.I)
    NC = K.empty("ncp", (0, 0, 0), LE.I)
    K.tube("ncp", [(0, 0, 0), (.03, 0, .10), (.12, 0, .17), (.22, 0, .13)], .10, MUST(), NC, [1.2, .9, .5, .2])
    ball(PETR(), NC, (.24, 0, .12), .045)
    ground((.30, .17, .07), (.25, .13, .05))
    b = master()
    TS = K.empty("tls", (-.92, 3.0, 1.25))
    cyl(O.BRASS(), TS, (.10, 0, .04), .075, .62, (0, PI / 2 - .35, 0), n=40)
    cyl(S0.TOM(), TS, (-.24, 0, -.09), .055, .20, (0, PI / 2 - .35, 0), n=40)
    for i in range(3):
        a = 2.1 * i + .4
        K.tube("tls", [(.08, 0, 0), (.08 + .30 * math.cos(a), .30 * math.sin(a), -1.25)], .020, O.WOOD(0), TS)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        LE.put((.62, 4.0, 1.42 + .03 * math.sin(.9 * t)), .98, (0, .02 * math.sin(.7 * t), 0))
        x = lerp(-.62, .42, u)
        d.put(0, (x, .0, .06 * math.sin(t) - .12), 0, tun=1., s=.68, rot=(.2 * math.sin(.6 * t), .55 * math.sin(.5 * t), -1.2))
        NC.location, NC.rotation_euler = (x - .32, -.02, .20 + .06 * math.sin(t)), (0, -.5 + .55 * math.sin(.5 * t), 0)
        n = int(min(2.99, 3 * seg(u, .30, .84)))
        p = math.sin(PI * ((3 * seg(u, .30, .84)) % 1)) if .30 < u < .84 else 0
        bu(T, t, lt, b, -1.02 + .35 * seg(u, .18, .28), 3.45, lerp(.5, .3, seg(u, .18, .28)), look=(lerp(.5, .7, u), .15), wide=1.2 + .1 * n, brow=.6 + .2 * n, tilt=.07 * (-1) ** n, arms=(1.4 + .1 * n, 1.8 + .75 * p), blink=lt - 1.4)
        dolly(u, (-.40, -.15, 1.35), (.20, .15, 1.45), (-.10, 4.0, 1.30), (.10, 4.0, 1.35), 28, (-.05, .05))
        return {}
    return anim


def s_days(S, T):
    """The Earth turns under him, day and night run over it ten times; ten little suns light up on a string like lanterns, one for each day; the barrel in the middle, unmoved."""
    P.air("orb46", 1.0)
    stars()
    ea = earth((0, 19, -8.8), 8.6)
    CP = Capsule()
    IN_ = K.empty("ins", (0, -.05, .06), CP.E)
    ball(S0.TOM(), IN_, (0, 0, -.10), (.38, .36, .14))
    d = Dab(par=IN_)
    K.tube("str", [(-2.4 + .40 * i, 4.4, 2.42 - .012 * (i - 6) ** 2 * -1) for i in range(13)], .012, LEATHER(), None)
    LN = []
    for i in range(10):
        x = -1.80 + .40 * i
        zz = 2.42 + .012 * ((x + 2.4) / .4 - 6) ** 2
        E = K.empty("lnt", (x, 4.4, zz - .20))
        ball(K.pbr("o_lof", (.34, .20, .08), .4, coat=.5), E, (0, 0, 0), (.13, .13, .15))
        on = ball(glow("o_ln1", (1, .68, .20), 1.0), E, (0, 0, 0), (.135, .135, .155))
        for q in (-1, 1):
            cyl(O.BRASS(), E, (0, 0, q * .15), .06, .03)
        U.number(str(i + 1), .17, INK(), E, (0, -.142, 0), (PI / 2, 0, 0), ext=.006)
        LN.append((E, on))
    SU = ball(glow("o_su2", (1, .84, .46), 1.6), None, (0, 0, -9), .34)
    l = K.light("SUN", (6, -4, 6), 2.6, (1, .88, .66), .02)
    z = C0.ziad()
    hb(PETR(), None, (-1.05, 3.4, -.10), (.45, .35, .06), bevel=.02)
    keylight(.9, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .10, .88)
        a = 2 * PI * 10 * k
        ea.rotation_euler = (0, 0, .5 * k)
        SU.location = (7.5 * math.sin(a), 24, 4.6 * math.cos(a) + .6)
        l.data.energy = 1.2 + 1.6 * max(0, math.cos(a))
        l.rotation_euler = (.7, .9 * math.sin(a), 0)
        for i, (E, on) in enumerate(LN):
            q = seg(10 * k, i + .45, i + .75)
            on.scale = (.135 * ease(q) + .001, .135 * ease(q) + .001, .155 * ease(q) + .001)
            E.rotation_euler = (0, .10 * math.sin(2 * t + i), 0)
        CP.put((.62, 4.0, .98 + .03 * math.sin(.8 * t)), (.42, .06 * math.sin(.6 * t), .15 * math.sin(.4 * t)), 1.)
        d.put(0, (0, 0, 0), 0, tun=1., s=.50, rot=(0, 0, -1.1))
        z.location = (-1.05, 3.4, -.04)
        zi(T, t, z, (.46, -.24, 1.30 + .10 * math.sin(2 * t), .1, .4), (-.46, -.24, 1.30 - .10 * math.sin(2 * t), -.1, .7), 1, yaw=.40, pitch=-.06, brows=1., blink=lt - 1.)
        dolly(u, (.35, -.35, 1.25), (-.25, -.10, 1.40), (-.10, 4.2, 1.40), (.0, 4.2, 1.42), 27, (-.06, .05))
        return {}
    return anim


def s_holiday(S, T):
    """The bear's idea of ten days: a sand spit on the capsule's roof, deck chair, a parasol, a drink that floats out of the glass as round balls; Burghi in a striped bathing suit arrives with a suitcase, no gravity, everything drifts off."""
    P.air("orb46", 1.15)
    stars()
    ea = earth((1.2, 19, -9.2), 8.4)
    IS = K.empty("isl", (.55, 3.8, .25))
    K.prim("ico_sphere", "isl", SAND(), IS, loc=(0, 0, 0), subdivisions=4, radius=1.).scale = (1.15, .70, .22)
    UM = K.empty("umb", (.45, .20, .05), IS)
    n, m = 49, 12
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .72 * f * (1 - .05 * np.abs(np.sin(4 * a)) * f)
    P_ = np.stack([rr * np.cos(a), rr * np.sin(a), 1.35 + .30 * (1 - f ** 2)], -1).reshape(-1, 3)
    for g in range(2):
        K.mesh("umb", P_, [q for i, q in enumerate(OK.grid(n, m)) if (((i % (n - 1)) // 6) % 2) == g], (S0.TOM(), CREAM())[g], UM).modifiers.new("s", "SOLIDIFY").thickness = .01
    cyl(O.WOOD(1), UM, (0, 0, .72), .022, 1.6)
    d = Dab()
    SG = K.empty("sgl", (0, -.20, .115), d.H)
    for q in (-1, 1):
        ball(INK(), SG, (q * .092, -.03, 0), (.088, .025, .070))
    hb(INK(), SG, (0, -.04, .03), (.05, .01, .010), bevel=.003)
    GB = K.empty("gbl", (0, 0, 0))
    V.lathe("gbl", [(0, 0), (.06, 0), (.085, .20), (.078, .20)], GLASS(.20), GB, n=40)
    K.tube("gbl", [(.02, 0, .04), (.05, 0, .26), (.10, 0, .31)], .010, S0.TOM(), GB)
    BB = [ball(K.pbr("o_jus", (.90, .50, .08), .08, coat=1., sss=.4), None, (0, 0, -9), .05) for _ in range(8)]
    b = master()
    B_ = bpy.data.objects["b_body"]
    for i in range(4):
        ring((S0.TOM(), CREAM())[i % 2], B_, (0, 0, -.16 + .085 * i), .300 - .012 * abs(i - 1.8) ** 2, .038, (0, 0, 0))
    SC = K.empty("stc", (0, 0, 0))
    hb(LEATHER(), SC, (0, 0, 0), (.24, .10, .17), bevel=.03)
    ring(O.BRASS(), SC, (0, 0, .19), .06, .014, (PI / 2, 0, 0))
    TH = [hb((MUST(), PETR(), CREAM(), S0.TOM())[i % 4], None, (0, 0, -9), (.10, .02, .07), bevel=.03) for i in range(7)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        ea.rotation_euler = (0, 0, .04 * t)
        IS.location = (.55, 3.8, .28 + .03 * math.sin(.8 * t))
        IS.rotation_euler = (0, .03 * math.sin(.6 * t), 0)
        d.put(t, (.42, 3.65, .42 + .03 * math.sin(.8 * t)), -.30, up=1.05, look=(0, 0), wide=1., brow=.0, s=.80, wave=.25, nod=-.12, tilt=.06 * math.sin(1.4 * t))
        c = Vector((-.02, 3.20, .92 + .03 * math.sin(.8 * t)))
        GB.location, GB.rotation_euler = c, (0, -.15, 0)
        for i, o in enumerate(BB):
            f = (.16 * t + i / 8) % 1
            o.location = c + Vector((.10 * math.sin(5 * f + i), .05 * math.cos(3 * i), .22 + 1.2 * f))
            o.scale = ((.022 + .035 * ((i * .37) % 1)) * math.sin(PI * f) ** .4,) * 3
        k = ease(seg(u, .06, .50))
        op = seg(u, .54, .60)
        p = Vector((lerp(-3.0, -.78, k), 3.2, lerp(.75, .28, k) + .04 * math.sin(1.3 * t)))
        SC.location, SC.rotation_euler = p + Vector((-.42, -.20, .55)) + Vector((-.25, 0, .35)) * ease(seg(u, .6, 1.)), (0, .25 * math.sin(1.1 * t) + 1.1 * ease(seg(u, .55, 1.)), 0)
        for i, o in enumerate(TH):
            f = max(0, (u - .56) * dur)
            a_ = 2.4 * i
            o.location = Vector(SC.location) + Vector((.30 * f * math.cos(a_), -.10 * f, .34 * f * abs(math.sin(a_)) + .1 * f)) if op > 0 else (0, 0, -9)
            o.rotation_euler = (f + i, .7 * f, i)
        bu(T, t, lt, b, p.x, p.y, lerp(.7, .45, k), z=p.z, look=(lerp(.8, .6, k) if u < .62 else -.7, lerp(0, .1, k) if u < .62 else -.1), wide=lerp(1.2, 1.5, op), brow=lerp(.6, 1.2, op), tilt=lerp(.25, -.05, k) + .05 * math.sin(1.2 * t), arms=(1.5 + 1.0 * op, 2.4 + .2 * math.sin(5 * t)), blink=lt - 1.2)
        dolly(u, (-.35, -.05, 1.15), (.20, .20, 1.40), (-.05, 4.0, 1.15), (-.02, 4.0, 1.15), 28, (.08, -.06))
        return {}
    return anim


def s_sun(S, T):
    """The Sun climbs over the Earth's edge, huge, boiling, too bright; hot light creeps over the line of small barrels in their open boxes; half of the boxes have a lid of brass, the others none; Ziad lifts a hand against it, his own shadow is long."""
    P.air("orb46", .9)
    stars(160)
    ea = earth((0, 19, -9.4), 8.6)
    SU = K.empty("sun", (0, 0, 0))
    ball(glow("o_s1", (1, .60, .16), 1.25), SU, (0, 0, 0), 2.1)
    r = random.Random(5)
    PR = [(K.tube("prm", [(0, 0, 0)] * 9, .10, glow("o_s2", (1, .42, .08), 1.3), SU, [1.2, 1, .8, .7, .7, .7, .8, 1, 1.2]), r.uniform(0, 6.28), r.uniform(.25, .7), r.uniform(.2, .45), r.uniform(.5, 1.5)) for _ in range(12)]
    BX = []
    for i in range(6):
        x = -.62 + .52 * i
        E = K.empty("bxx", (x, 3.55 + .05 * (i % 2), .62))
        hb(O.BRASS(), E, (0, 0, -.16), (.22, .20, .02), bevel=.006)
        for q in (-1, 1):
            hb(O.BRASS(), E, (q * .21, 0, -.06), (.012, .20, .10), bevel=.004)
        hb(O.BRASS(), E, (0, -.19, -.10), (.22, .012, .06), bevel=.004)
        d = Dab(par=E, bow=False)
        LD = None
        if i % 2 == 0:
            LD = hb(PETR(), E, (0, 0, .24), (.24, .22, .015), bevel=.006)
            for q in (-1, 1):
                cyl(O.BRASS(), E, (q * .20, .16, .10), .010, .28)
        BX.append((E, d, LD))
    hb(O.BRASS(), None, (.68, 3.6, .40), (1.75, .24, .03), bevel=.01)
    l = K.light("AREA", (.6, 9.5, 3.2), 10, (1, .66, .30), 2.4)
    l.rotation_euler = (-1.25, 0, 0)
    l.visible_glossy = False
    z = C0.ziad()
    hb(PETR(), None, (-1.15, 3.35, -.10), (.45, .35, .06), bevel=.02)
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .70))
        SU.location = (.9, 24, lerp(-2.6, 4.4, k))
        SU.scale = (1 + .02 * math.sin(3 * t),) * 3
        for o, a, w, h, v in PR:
            hh = h * (1.0 + .5 * math.sin(v * t + a))
            A.pts(o, [((2.05 + hh * 1.6 * math.sin(PI * i / 8)) * math.cos(a + w * (i / 8 - .5) + .05 * t), -.2, (2.05 + hh * 1.6 * math.sin(PI * i / 8)) * math.sin(a + w * (i / 8 - .5) + .05 * t)) for i in range(9)])
        l.data.energy = 30 + 620 * k
        for i, (E, d, LD) in enumerate(BX):
            hot = k * (LD is None)
            d.put(0, (.012 * math.sin(33 * t + i) * hot * (u > .6), 0, -.14), 0, tun=1., s=.42, rot=(0, 0, -1.1))
        z.location = (-1.15, 3.35, -.04)
        zi(T, t, z, (lerp(.30, .22, k), -.30, lerp(1.0, 1.66, k), .1, .5), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.45, .75, k), tilt=-.05 * k, brows=lerp(.8, -.1, k), blink=lt - 1.)
        dolly(u, (.30, .05, 1.30), (-.30, -.20, 1.25), (-.10, 4.0, 1.15), (.0, 4.4, 1.28), 28, (.05, -.05))
        return {}
    return anim
