"""FILM 47, scene 13: the cloud that sang.

Lines: 0 Z and after half a century... scientists read these papers anew! | 1 B and did they find the princess?! | 2 Z they found that she had been stronger than we thought! | 3 B I was sure! her voice is great! | 4 Z and they found two signals that resemble her... weaker than she... by cold clouds! | 5 B clouds in space?! and do they rain? | 6 Z clouds of hydrogen! if a glare from an angry star hits them... they may flash a moment and go out! | 7 B like a lamp that lights inside a cloud! | 8 Z so perhaps... it was a cloud that sang!"""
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
SOURCES = [(2, 2, "arXiv"), (4, 4, "arXiv"), (6, 6, "arXiv")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_scan)), dict(t0=w(1) - .3, f=live(s_drawer)), dict(t0=w(2) - .3, f=live(s_strong)), dict(t0=w(3) - .3, f=live(s_sure)),
            dict(t0=w(4) - .3, f=live(s_sisters)), dict(t0=w(5) - .3, f=live(s_rain)), dict(t0=w(6) - .3, f=live(s_flare)), dict(t0=w(7) - .3, f=live(s_lamp)),
            dict(t0=w(8) - .3, f=live(s_sang))]


def s_scan(S, T):
    """A bridge of glowing paper: old pages rise out of a box, fly through a ring of light and come out as lines of bright beads that weave themselves into a curtain; Ziad walks through the curtain; the hill of the song appears on it, taller."""
    P.air("nite47", 1.05)
    stars(260, 261)
    floor47()
    hb(LEATHER(), None, (-1.75, 5.0, .22), (.38, .28, .22), bevel=.02)
    RL_ = ring(glow("b_rgl", (1, .66, .24), 1.2), None, (-.35, 5.0, 1.45), .52, .035, (0, PI / 2, 0))
    r = random.Random(3)
    PG = [(hb((CREAM(), CREAM(), STONE())[i % 3], None, (0, 0, -9), (.13, .10, .003), bevel=0), i / 22, r.uniform(-1, 1)) for i in range(22)]
    BD = []
    for i in range(26):
        for j in range(16):
            x, zz = .35 + .092 * i, .35 + .125 * j
            h = 1.9 * math.exp(-((i - 13) / 4.6) ** 2)
            on = .125 * j < h
            BD.append((ball(HERS() if on else glow("b_dmb", (.36, .30, .12), .5), None, (0, 0, -9), .036 if on else .016), x, zz, i, j))
    z = B0.ziad()
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        RL_.rotation_euler = (0, PI / 2 + .05 * math.sin(2 * t), 0)
        for o, p, q in PG:
            f = (p + .32 * t) % 1
            o.location = (lerp(-1.75, -.35, f), 5.0 + .12 * q * math.sin(PI * f), lerp(.45, 1.45, ease(f)) + .25 * math.sin(PI * f) + .10 * q)
            o.rotation_euler = (4 * f + q, 3 * f, 5 * q)
            q_ = 1 - .7 * seg(f, .85, 1.)
            o.scale = (.26 * q_, .20 * q_, .006)
        for o, x, zz, i, j in BD:
            k = seg(u, .08 + .020 * i, .16 + .020 * i)
            o.location = Vector((-.35, 5.0, 1.45)).lerp(Vector((x, 5.3 + .03 * math.sin(3 * t + .5 * i), zz + .010 * math.sin(4 * t + i))), ease(k)) if k > 0 else (0, 0, -9)
        z.location = (lerp(-1.05, -.55, u), 3.65, 0)
        g = seg(u, .45, .60)
        zi(T, t, z, (lerp(.30, .52, g), lerp(-.28, -.02, g), lerp(1.0, 1.38, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.62, pitch=-.04, brows=lerp(.6, 1.1, g), blink=lt - 1.9)
        dolly(u, (-.45, .05, 1.05), (.35, -.35, 1.45), (.0, 4.8, 1.12), (.25, 4.8, 1.18), 26, (.05, -.05))
        return {}
    return anim


def s_drawer(S, T):
    """A wall of a thousand little drawers; Burghi on a rolling ladder pulls them out: a moth, a spring, a snoring mouse, a hand of a clock; with the shoe under his arm; at last he is up to the wheel in the biggest one, looks out of another."""
    P.air("home47", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    r = random.Random(4)
    hb(O.WOOD(0), None, (0, 6.0, 1.5), (3.2, .10, 1.6), bevel=.01)
    ms = [K.pbr("b_dw%d" % i, c, .55, coat=.4) for i, c in enumerate(((.33, .16, .05), (.28, .13, .04), (.40, .20, .065)))]
    DW = {}
    for i in range(17):
        for j in range(9):
            E = K.empty("drw", (-2.72 + .34 * i, 5.88, .22 + .32 * j))
            hb(ms[r.randrange(3)], E, (0, 0, 0), (.155, .022, .145), bevel=.008)
            ball(GILD(), E, (0, -.035, 0), .020)
            hb(CREAM(), E, (0, -.024, .075), (.055, .003, .020), bevel=.001)
            DW[i, j] = E
    BIG = K.empty("big", (.95, 5.75, .55))
    for l_, h in (((0, -.40, 0), (.46, .03, .30)), ((-.44, -.15, 0), (.02, .26, .29)), ((.44, -.15, 0), (.02, .26, .29)), ((0, -.15, -.28), (.44, .26, .02))):
        hb(ms[0], BIG, l_, h, bevel=.008)
    ball(GILD(), BIG, (0, -.45, .05), .035)
    b = prince()
    sh = Shoe()
    LD = K.empty("ldr", (0, 5.3, 0))
    for q in (-1, 1):
        cyl(O.WOOD(1), LD, (q * .22, 0, 1.25), .028, 2.5, (-.16, 0, 0))
    for i in range(8):
        cyl(O.WOOD(1), LD, (0, -.18 + .05 * i, .20 + .30 * i), .020, .44, (0, PI / 2, 0))
    MT = K.empty("mth", (0, 0, -9))
    ball(STONE(), MT, (0, 0, 0), (.015, .05, .015))
    MW = []
    for q in (-1, 1):
        w = K.empty("mtw", (0, 0, 0), MT)
        ball(CREAM(), w, (q * .07, 0, 0), (.075, .06, .004))
        MW.append((w, q))
    SPR = K.tube("spr", [(0, 0, 0)] * 60, .010, IRON(), None)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = seg(u, .02, .62) * 3
        i = int(min(2.99, q))
        f = q - i if q < 3 else 1.
        C = ((3, 5), (6, 3), (9, 6))
        for k, (a, c) in enumerate(C):
            DW[a, c].location.y = 5.88 - .30 * (ease(seg(q, k + .35, k + .65)))
        X = [-2.72 + .34 * a - .45 for a, _ in C] + [.95]
        x = lerp(X[i], X[i + 1], ease(seg(f, .70, 1.))) if q < 3 else .95
        LD.location.x = x if u < .62 else lerp(.95, 2.6, seg(u, .62, .75))
        dv = seg(u, .64, .74)
        BIG.location.y = 5.75 - .22 * seg(u, .60, .66)
        if u < .74:
            bu(T, t, lt, b, x, lerp(4.75, 5.2, dv), lerp(.6, .1, dv), z=lerp(.55, .05, dv) + .5 * math.sin(PI * dv), look=(.6 - .4 * dv, -.5 * dv), wide=1.2, brow=.8, tilt=.05 * math.sin(4 * t) + 1.2 * math.sin(PI * dv * .5) * (dv > .3), arms=(1.8, 2.45), blink=lt - 1.2)
        else:
            e = ease(seg(u, .76, .86))
            bu(T, t, lt, b, .95, 5.30, .0, z=lerp(-1.05, -.42, e), look=(.5 * math.sin(4 * t), .2), wide=1.5, brow=1.1, tilt=.08 * math.sin(3 * t), arms=(2.4, 2.4), blink=lt - 3.)
        sh.put((x - .42, 4.55, .55 + 1.05) if u < .62 else (lerp(.5, .15, seg(u, .62, .72)), 4.2, lerp(1.5, .02, seg(u, .62, .72) ** 2)), (0, .5 if u < .62 else 0, .3), .85, (2 * t) % 7)
        m = seg(u, .12, .60)
        MT.location = (-2.72 + 1.02 + 1.6 * m + .15 * math.sin(7 * t), 5.4 - .5 * m, 1.9 + .4 * m + .10 * math.sin(9 * t)) if 0 < m < 1 else (0, 0, -9)
        for w, s in MW:
            w.rotation_euler = (0, s * .9 * math.sin(23 * t), 0)
        L_ = .55 * abs(math.sin(PI * seg(u, .28, .60))) * (1 + .2 * math.sin(20 * t))
        A.pts(SPR, [(-.68 + .06 * math.cos(1.0 * j), 5.55 + .06 * math.sin(1.0 * j), 1.20 + L_ * j / 59) for j in range(60)] if L_ > .02 else [(0, 0, -9)] * 60)
        dolly(u, (.45, -.35, 1.25), (-.10, -.35, 1.45), (.0, 5.0, 1.22), (.12, 5.0, 1.20), 25, (-.05, .05))
        return {}
    return anim


def s_strong(S, T):
    """A tug of war with scales: on one pan the old number in small print, on the other the lady of light; the beam tips so hard that Ziad on the other side is hurled up like from a seesaw, hangs on a star; she grows till her crown touches the arch."""
    palace(.9, True, garland=False)
    cyl(GILD(), None, (.35, 4.7, .65), .07, 1.3)
    cyl(GILD(), None, (.35, 4.7, .04), .42, .08, n=70)
    BM = K.empty("bem", (.35, 4.7, 1.30))
    hb(GILD(), BM, (0, 0, 0), (1.30, .045, .035), bevel=.012)
    ball(S0.TOM(), BM, (0, -.02, .0), .09)
    PN = []
    for q in (-1, 1):
        E = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.30, .02), (.42, .09), (.43, .09), (.30, 0), (0, -.02)], O.BRASS(), E, n=80)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("chn", [(.40 * math.cos(a), .40 * math.sin(a), .08), (0, 0, .62)], .007, GILD(), E)
        PN.append((E, q))
    ld = Lady(80)
    z = B0.ziad()
    ll = K.light("POINT", (1.5, 4.0, 1.4), 0, (1, .72, .32), .3)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .44))
        a = lerp(-.10, .30, k) + .05 * math.sin(9 * t) * math.exp(-10 * max(0, u - .44)) * (u > .44)
        BM.rotation_euler = (0, a, 0)
        pos = []
        for E, q in PN:
            p = Vector((.35 + q * 1.28 * math.cos(a), 4.7, 1.30 - q * 1.28 * math.sin(a)))
            E.location = p - Vector((0, 0, .62))
            pos.append(p)
        g = seg(u, .22, .34)
        big = lerp(.62, 1.15, ease(seg(u, .40, .85)))
        ld.put(t, tuple(pos[1] - Vector((0, 0, .60 - .8 * (1 - ease(g))))), big, max(.02, g), turn=1.4 * t, arms=.9)
        ll.data.energy = 60 * g * big
        ll.location = (pos[1].x, 4.0, pos[1].z)
        fl = seg(u, .32, .50)
        x0 = pos[0]
        z.location = (x0.x, 4.62, x0.z - .60 + .02 + .35 * math.sin(PI * fl) * (fl < 1))
        w = math.sin(9 * t) * fl
        zi(T, t, z, (.44, -.14, lerp(1.0, 1.45, fl) + .04 * w, .1, .5), (-.44, -.14, lerp(1.0, 1.45, fl) - .04 * w, -.1, .5), 1, yaw=.55, brows=lerp(.6, 1.3, fl), lean=-.08 * fl, blink=lt - 1.6)
        dolly(u, (-.35, -.55, 1.05), (.25, -.85, 1.55), (.30, 4.7, 1.05), (.32, 4.7, 1.32), 25, (.06, -.05))
        return {}
    return anim


def s_sure(S, T):
    """Burghi as her biggest fan: with a scarf, a banner of notes, a foam claw, on a grandstand of guests who do the wave; the shoe sings: the wind of it blows all the hats back; he faints happily into the arms of the row."""
    P.air("ball47", 1.25)
    stars(200, 263)
    mm = (S0.TOM(), MUST(), PETR())
    for j in range(4):
        hb(O.WOOD(1), None, (0, 5.0 + .62 * j, .14 + .28 * j), (2.9, .31, .14 + .28 * j), bevel=.01)
    ground((.36, .18, .065), (.30, .15, .05))
    PP = []
    r = random.Random(8)
    for j in range(4):
        for i in range(12):
            x, y, zz = -2.55 + .46 * i + .1 * (j % 2), 4.95 + .62 * j, .28 + .56 * j
            E = K.empty("fan", (x, y, zz))
            c = glow("b_st%d" % ((i + j) % 3), ((1, .78, .36), (1, .60, .22), (.92, .84, .58))[(i + j) % 3], .55)
            for q in range(5):
                a = PI / 2 + 2 * PI * q / 5
                ball(c, E, (.10 * math.cos(a), 0, .22 + .10 * math.sin(a)), (.075, .05, .06), (0, -a, 0))
            ball(c, E, (0, 0, .22), (.11, .07, .11))
            h = None
            if (i * 3 + j) % 4 == 0:
                h = K.empty("tph", (0, 0, .36), E)
                tophat(h, .42)
            PP.append((E, Eyes(E, (0, -.065, .24), .34), i, j, h, zz))
    b = prince()
    SF = K.tube("scf", [(0, 0, 0)] * 10, .055, MUST(), None)
    HD = K.empty("fom", (0, 0, 0))
    ball(MUST(), HD, (0, 0, .16), (.15, .06, .16))
    for i in range(3):
        ball(MUST(), HD, (-.09 + .09 * i, 0, .32 + .03 * (i == 1)), (.045, .05, .11))
    sh = Shoe()
    cyl(MARB(1), None, (1.35, 3.75, .32), .20, .64, n=60)
    WV = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .014, (PI / 2 - .5, -.5, 0)) for _ in range(6)]
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        s = seg(u, .40, .62)
        bl = math.sin(PI * s)
        for E, ey, i, j, h, zz in PP:
            w = max(0, math.sin(4.5 * t - .55 * i)) ** 3
            E.location.z = zz + .16 * w * (1 - bl)
            E.rotation_euler = (-.45 * bl, .05 * math.sin(5 * t + i), 0)
            ey.put(look=(.1, 0), wide=1.0 + .7 * bl, blink=t + .4 * i + j if bl < .2 else 9., brow=.5 + .6 * bl)
            if h:
                h.location, h.rotation_euler = (0, 2.2 * s, .36 + .9 * bl), (-4 * s, 0, 0)
        sh.put((1.35, 3.75, .64), (0, 0, -.6), 1.15, 6.9 * seg(u, .36, .64) if .36 < u < .66 else -1)
        for i, o in enumerate(WV):
            f = (1.3 * t + i / 6) % 1
            o.location = Vector((1.30, 3.75, 1.0)).lerp(Vector((-.6, 4.8, 1.7)), f) if bl > .05 else (0, 0, -9)
            o.scale = (.10 + .7 * f,) * 3
        fa = ease(seg(u, .70, .80))
        x, y = -.62, 3.65
        jm = .10 * abs(math.sin(7 * t)) * (1 - fa) * (u < .4)
        bu(T, t, lt, b, x - .1 * fa, y + .55 * fa, lerp(.45, .1, fa), z=jm + .42 * fa, look=(.5 * (1 - fa), .2), wide=lerp(1.4, .5, fa), brow=1.0, tilt=lerp(.06 * math.sin(6 * t), 0, fa), nod=-.12 * bl, arms=(2.3 + .1 * fa, lerp(2.7, 2.2, fa)), blink=lt - 1.3)
        b.rotation_euler = (-1.0 * fa, 0, lerp(.45, .1, fa))
        HD.location, HD.rotation_euler = (x + .50, y - .22, 1.35 + jm) if fa < .3 else (x + .7, 3.4, .06), (0, .25 * math.sin(7 * t), .3) if fa < .3 else (PI / 2, 0, .4)
        A.pts(SF, [(x + .21 * math.cos(q), y + .19 * math.sin(q), .98 + jm) for q in np.linspace(-1.2, 2 * PI - 1.4, 10)] if fa == 0 else [(0, 0, -9)] * 10)
        dolly(u, (.45, -.35, 1.05), (-.15, -.45, 1.45), (.05, 4.4, 1.08), (.05, 4.4, 1.12), 26, (-.05, .05))
        return {}
    return anim


def s_sisters(S, T):
    """Cold green clouds drift like sleeping whales in the dark; Ziad on a rowboat with lantern between them; far on the right two small light figures, thinner, paler, shyer, each at a cloud's rim, sing three notes and slip back behind; frost on his scarf."""
    P.air("nite47", .95)
    stars(480, 265)
    CL = [Cloud(5, 30), Cloud(6, 26), Cloud(7, 26)]
    L_ = [Lady(26), Lady(26)]
    BT = K.empty("bot", (0, 0, 0))
    V_ = V.lathe("hul", [(0, 0), (.22, .02), (.36, .14), (.42, .28), (.40, .28), (.32, .14), (0, .05)], O.WOOD(0), BT, n=60)
    V_.scale = (1.75, .85, 1)
    hb(O.WOOD(1), BT, (.0, 0, .20), (.08, .30, .015), bevel=.005)
    K.tube("pst", [(.62, 0, .22), (.80, 0, .55), (.72, 0, .80)], .022, O.WOOD(0), BT)
    LA = K.empty("lan", (.72, 0, .58), BT)
    cyl(IRON(), LA, (0, 0, .0), .055, .02)
    cyl(glow("b_lmp", (1, .72, .30), 1.5), LA, (0, 0, .07), .040, .11)
    cyl(IRON(), LA, (0, 0, .135), .055, .02)
    ll = K.light("POINT", (0, 0, 0), 18, (1, .72, .36), .08)
    z = B0.ziad()
    FR = [(ball(CREAM(), None, (0, 0, -9), .012), i) for i in range(30)]
    l2 = [K.light("POINT", (0, 0, 0), 0, (1, .72, .34), .2) for _ in range(2)]
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        CL[0].put(t, (1.25 - .15 * u, 6.0, 1.75), .72, 0.)
        CL[1].put(t, (-1.75 + .1 * u, 7.4, 2.3), .80, 0.)
        CL[2].put(t, (2.6, 8.2, .75), .95, 0.)
        for i, (l_, c) in enumerate(zip(L_, ((.72, 5.45, 1.15), (1.85, 6.6, .62)))):
            a, e = .30 + .22 * i, .58 + .22 * i
            g = seg(u, a, a + .08) * (1 - seg(u, e, e + .10))
            l_.put(t, (c[0] - .35 * g + .2, c[1], c[2]) if g > 0 else (0, 0, -9), .46, .62 * g + .01, turn=1.2 * t, arms=.4)
            l2[i].location, l2[i].data.energy = (c[0] - .2, c[1] - .6, c[2] + .4), 14 * g
        sw = .04 * math.sin(1.4 * t)
        BT.location, BT.rotation_euler = (lerp(-1.25, -.75, u), 4.1, .10 + sw), (.03 * math.sin(1.1 * t), .05 * math.sin(1.4 * t + 1), 0)
        ll.location = Vector(BT.location) + Vector((.72, -.12, .72))
        z.location = Vector(BT.location) + Vector((-.15, 0, .05))
        g = seg(u, .32, .44)
        zi(T, t, z, (lerp(.34, .50, g), lerp(-.24, -.06, g), lerp(1.02, 1.32, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.65, brows=lerp(.5, 1.1, g), blink=lt - 2.2)
        for o, i in FR:
            f = (.10 * t + .31 * i) % 1
            o.location = (-2 + 4 * ((.37 * i) % 1), 3.4 + 2 * ((.61 * i) % 1), 2.4 - 2.3 * f)
        dolly(u, (-.45, .05, .95), (.35, -.45, 1.40), (-.05, 4.8, 1.05), (.25, 4.8, 1.12), 25, (.05, -.05))
        return {}
    return anim


def s_rain(S, T):
    """Burghi under a cloud no bigger than a sofa, with a raincoat, boots on the wheel, umbrella up, waits; holds out a claw; not a drop; he tickles the cloud with the umbrella's tip: it giggles, out falls one single bead with a ring: plink."""
    P.air("nite47", 1.15)
    stars(300, 267)
    ground((.62, .52, .32), (.55, .45, .27), amp=.03)
    CL = Cloud(9, 30)
    ey = Eyes(None, (0, 0, 0), .95)
    mo = ball(K.pbr("o_mth", (.10, .025, .012), .5), None, (0, 0, -9), (.06, .02, .03))
    b = prince(False)
    UM = K.empty("umb", (0, 0, 0))
    pts = [(.62 * math.sin(a), .36 * math.cos(a) - .36) for a in np.linspace(0, 1.25, 9)]
    V.lathe("umb", [(r_, zz) for r_, zz in pts], S0.TOM(), UM, n=8).location = (0, 0, 1.0)
    cyl(IRON(), UM, (0, 0, .50), .012, 1.05)
    K.tube("umh", [(0, 0, 0), (0, 0, -.06), (.05, 0, -.10), (.09, 0, -.06)], .018, O.WOOD(0), UM)
    CO_ = V.lathe("rct", [(.16, .22), (.27, .10), (.34, -.14), (.42, -.36), (.40, -.36), (.30, -.12), (.14, .20)], MUST(), None, n=60)
    HY = K.empty("hyd", (0, 0, -9))
    ball(MUST(), HY, (0, 0, 0), .05)
    ring(GILD(), HY, (0, 0, 0), .11, .008, (1.1, .2, 0))
    RP = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .016, (0, 0, 0)) for _ in range(3)]
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        tk = seg(u, .50, .58) * (1 - seg(u, .74, .78))
        j = .04 * math.sin(21 * t) * tk
        CL.put(t, (.42 + j, 4.35, 2.02 + j), .60, .12 * tk)
        ey.E.location = (.42 + j, 3.80, 2.04)
        ey.put(look=(-.3, -.6), wide=lerp(.8, .45, tk), blink=lt - 1.4, brow=.8 * tk)
        mo.location, mo.scale = (.42 + j, 3.76, 1.82), (.055 + .02 * tk, .015, .012 + .035 * tk * abs(math.sin(12 * t)))
        up = lerp(1.0, 1.30, tk)
        bu(T, t, lt, b, -.18, 3.55, .30, look=(.4, .8 if u < .82 else -.6), wide=1.2, brow=.8, tilt=.05 * math.sin(3 * t), nod=-.10 * (u < .82), arms=(lerp(1.6, 2.1, seg(u, .2, .3)), 2.35), blink=lt - 2.)
        CO_.location, CO_.rotation_euler = (-.18, 3.55, .74), (0, 0, .3)
        UM.location, UM.rotation_euler = (.28, 3.28, up - .02 * math.sin(18 * t) * tk), (0, lerp(-.25, .80, tk), 0)
        UM.scale = (lerp(1, .22, seg(u, .40, .48)), lerp(1, .22, seg(u, .40, .48)), 1)
        f = seg(u, .78, .88)
        HY.location = (.55, 3.35, lerp(1.75, .07, f * f)) if f > 0 else (0, 0, -9)
        for i, o in enumerate(RP):
            e = min(1, max(0, seg(u, .88, .99) * 1.4 - .2 * i))
            o.location, o.scale = (.55, 3.35, .06) if 0 < e < 1 else (0, 0, -9), (.05 + .45 * e, .05 + .45 * e, .4)
        dolly(u, (-.35, .05, .95), (.25, -.15, 1.35), (.10, 4.0, 1.18), (.10, 4.0, 1.12), 27, (.05, -.05))
        return {}
    return anim


def s_flare(S, T):
    """The experiment in the big: an angry small star, red-gold, stamps, swells, shoots a glare like a whip through space; it strikes the sleeping cloud: that lights up from inside gold, all its beads ring; one moment; dark again; Ziad shields his eyes."""
    P.air("nite47", .95)
    stars(420, 269)
    floor47()
    CL = Cloud(11, 36)
    SR = K.empty("ang", (0, 0, 0))
    am = K.pbr("b_ang", (.62, .13, .02), .6, emit=(1, .26, .03), es=.6)
    ball(am, SR, (0, 0, 0), .30)
    SP = []
    for i in range(14):
        a = 2 * PI * i / 14
        SP.append((K.prim("cone", "agp", am, SR, loc=(.36 * math.cos(a), 0, .36 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.085, radius2=.004, depth=.22, vertices=10), a))
    ey = Eyes(SR, (0, -.275, .06), .85)
    mo = ball(K.pbr("o_mth", (.10, .025, .012), .5), SR, (0, -.295, -.11), (.07, .015, .02))
    WH = [K.tube("whp", [(0, 0, 0)] * 30, .035 - .008 * i, glow("b_whp", (1, .50, .12), 1.6), None, [1, 1, .8, .5, .2]) for i in range(3)]
    HY = []
    r = random.Random(3)
    for i in range(24):
        E = K.empty("hyd", (0, 0, -9))
        ball(MUST(), E, (0, 0, 0), .035)
        ring(GILD(), E, (0, 0, 0), .075, .006, (r.uniform(0, 2), r.uniform(0, 1), 0))
        HY.append((E, r.uniform(-1., 1.), r.uniform(-.45, .45), r.random() * 6))
    z = B0.ziad((-1.25, 3.55, 0))
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        an = seg(u, .12, .38)
        sn = math.sin(PI * seg(u, .38, .46))
        s = 1 + .30 * an * (1 - seg(u, .40, .50)) + .06 * an * math.sin(22 * t) * (u < .5)
        SR.location = (-.42 + .06 * an * math.sin(27 * t) * (u < .4) + .10 * sn, 5.2, 2.08 + .05 * abs(math.sin(9 * t)) * an)
        SR.scale = (s,) * 3
        am.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .50 + .55 * an * (1 - seg(u, .5, .6))
        for o, a in SP:
            o.scale = (1, 1, 1 + .5 * math.sin(11 * t + 5 * a) * an)
        ey.put(look=(.7, -.2), wide=lerp(.8, 1.3, an), brow=lerp(-.3, -1.4, an), blink=lt - .7 if an < .5 else 9.)
        mo.scale = (.07, .015, .02 + .05 * sn + .02 * an)
        f = seg(u, .42, .52)
        out = seg(u, .52, .62)
        p0, p1 = Vector((-.10, 5.15, 2.05)), Vector((1.15, 5.0, 1.25))
        for i, o in enumerate(WH):
            A.pts(o, [tuple(p0.lerp(p1, lerp(out, f, q)) + Vector((0, 0, (.16 - .10 * i) * math.sin(7 * q + 30 * t + 2 * i) * math.sin(PI * q)))) for q in np.linspace(0, 1, 30)] if 0 < f and out < 1 else [(0, 0, -9)] * 30)
        lit = seg(u, .51, .55) * (1 - ease(seg(u, .72, .88)))
        CL.put(t, (1.30, 5.3, 1.10), .80, lit)
        for E, x, y, q in HY:
            E.location = (1.30 + x * .95, 4.55, 1.12 + y + .06 * math.sin(20 * t + q) * lit) if lit > .05 else (0, 0, -9)
            E.scale = (lit + .01,) * 3
        zi(T, t, z, (lerp(.30, .24, sn), -.26, lerp(1.0, 1.40, max(sn, lit * .6)), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=-.06, lean=-.06 * sn, brows=lerp(.4, 1.2, lit), blink=.05 if sn > .3 else lt - 2.)
        dolly(u, (-.35, .05, 1.05), (.25, -.65, 1.45), (.05, 4.9, 1.35), (.12, 4.9, 1.38), 26, (.05, -.05))
        return {}
    return anim


def s_lamp(S, T):
    """Burghi reaches into the cloud up to the shoulder, feels around, a pull cord: click: it lights like a lantern of paper; click: off; click: on; moths of stars come; the cloud laughs; he takes it by the cord like a balloon and floats up."""
    P.air("nite47", 1.2)
    stars(300, 271)
    ground((.36, .18, .065), (.30, .15, .05))
    CL = Cloud(12, 34)
    b = prince()
    CD = K.tube("crd", [(0, 0, 0)] * 6, .010, GILD(), None)
    KB = ball(S0.TOM(), None, (0, 0, 0), .040)
    MT = []
    for i in range(9):
        E = K.empty("mth", (0, 0, -9))
        ball(glow("b_spk", (1, .76, .36), 2.2), E, (0, 0, 0), (.012, .035, .012))
        w = []
        for q in (-1, 1):
            e = K.empty("mtw", (0, 0, 0), E)
            ball(CREAM(), e, (q * .045, 0, 0), (.048, .040, .003))
            w.append((e, q))
        MT.append((E, w, i))
    HS = [house((-5.5 + 2.2 * i, 10, 0), 1.0, i % 3) for i in range(6)]
    keylight(1.05, (0, 2.8, 1.3))
    assert HS

    def anim(t, lt, u):
        ck = (.26, .40, .52)
        lit = 1. if ck[0] < u < ck[1] or u > ck[2] else 0.
        pl = sum(math.sin(PI * seg(u, q - .03, q + .03)) for q in ck)
        fl = ease(seg(u, .68, 1.))
        c = Vector((.45, 4.15, 1.98 + .55 * fl + .03 * math.sin(2 * t) - .05 * pl))
        CL.put(t, tuple(c), .62, lit * (.9 + .1 * math.sin(7 * t)))
        zz = .42 * fl
        g = seg(u, .02, .20)
        bu(T, t, lt, b, -.30, 3.60, .45, z=zz, look=(.5, .5), wide=1.1 + .5 * lit, brow=lerp(.2, 1.2, lit), tilt=.05 * math.sin(3 * t) + .10 * fl, nod=-.08, arms=(1.9 + .5 * fl, lerp(2.4, 2.75, g) - .25 * pl), blink=lt - 1.1 if pl < .1 else .05)
        h = Vector((.17, 3.45, 1.20 + zz - .10 * pl))
        A.pts(CD, [tuple((c + Vector((-.15, -.25, -.20))).lerp(h, q)) for q in np.linspace(0, 1, 6)])
        KB.location = h
        for E, w, i in MT:
            a = 2.1 * t + 2 * PI * i / 9
            k = seg(u, .54, .70)
            R_ = lerp(2.2, .80 + .12 * (i % 3), ease(k))
            E.location = (c.x + R_ * math.cos(a), c.y - .5 + .4 * math.sin(a), c.z + .25 * math.sin(2 * a + i)) if k > 0 else (0, 0, -9)
            E.rotation_euler = (.3, 0, a)
            for e, q in w:
                e.rotation_euler = (0, q * .9 * math.sin(25 * t + i), 0)
        dolly(u, (.45, .05, .95), (-.15, -.45, 1.35), (.08, 4.0, 1.22), (.08, 4.0, 1.45), 27, (-.05, .05))
        return {}
    return anim


def s_sang(S, T):
    """The ball again as in the first scene, but on top of the stairs no lady: a small cloud with a crown rolls down step by step, glows, sings six notes; the guests bow, unsure; Ziad kneels, holds the shoe out to it: where is the foot?"""
    palace(1.05, True)
    gs = Guests(20, 103)
    CL = Cloud(14, 30)
    CR = K.empty("crc", (0, 0, 0))
    crown(CR, .85)
    sh = Shoe()
    z = B0.ziad()
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .010, (0, 0, 0)) for _ in range(6)]
    SL = K.light("POINT", (0, 0, 0), 0, (1, .70, .30), .2)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .0, .60)
        n = 9 * k
        i, f = int(n), n % 1
        y, zz = lerp(7.8, 4.55, ease(k)), lerp(1.65, .58, ease(k))
        hop = .07 * abs(math.sin(PI * n))
        s = six(t, T.w(8) + 1.2, .30)
        lit = .35 + .55 * (s > -1) * (.6 + .4 * math.sin(12 * t))
        CL.put(t, (.55, y, zz + hop), .44, lit)
        CR.location, CR.rotation_euler = (.55 + .02 * math.sin(5 * t), y - .02, zz + hop + .30), (0, .15 * math.sin(5 * t), 0)
        SL.location, SL.data.energy = (.55, y - .9, zz + .5), 26 * lit
        for j, o in enumerate(RG):
            e = (.5 * t + j / 6) % 1
            o.location = (.55, y, zz + .4 + 1.2 * e) if s > -1 else (0, 0, -9)
            o.scale = (.25 + .7 * e, .25 + .7 * e, 1)
        gs.put(t, .3, look=(0, .1), wide=1.4, z=-.10 * math.sin(PI * seg(u, .5, .9)))
        g = ease(seg(u, .55, .72))
        z.location = (lerp(-1.05, -.65, g), lerp(3.6, 3.85, g), -.06 * g)
        zi(T, t, z, (lerp(.30, .56, g), lerp(-.28, .02, g), lerp(1.0, .92, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.62, lean=.08 * g, brows=lerp(.8, 1.3, g), blink=lt - 1.8)
        sh.put((z.location[0] + lerp(.34, .60, g), z.location[1] + lerp(-.34, .0, g), lerp(1.03, .96, g) - .06 * g), (0, 0, -.7), .85, -1)
        dolly(u, (-.35, -.55, .85), (.25, .05, 1.35), (.05, 5.0, 1.05), (.05, 4.6, .92), 26, (.05, -.05))
        return {}
    return anim
