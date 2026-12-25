"""FILM 51, scene 15: do we close the report?

Lines: 0 B I close the report! we have found everything! | 1 Z not everything! many bones are still missing! | 2 B but what happened to him? he is no longer of paper! | 3 Z because every new bone... draws him anew! | 4 B goodbye, sir! and do not get lost a third time! | 5 Z and you... what have you lost? write to us and follow us! | 6 B Ziad! a new customer... he is fire! | 7 Z a fire that has been burning for decades... and nobody knows how it began! | 8 B who left the fire on?! where is the water?! where is the water?!"""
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
    import lostprop as L0
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, clerk, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman, ziad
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
SOURCES = [(7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_close)), dict(t0=w(1) - .3, f=live(s_gaps)), dict(t0=w(2) - .3, f=live(s_skin)), dict(t0=w(3) - .3, f=live(s_redraw)),
            dict(t0=w(4) - .3, f=live(s_bye)), dict(t0=w(5) - .3, f=live(s_you)), dict(t0=w(6) - .3, f=live(s_flame)), dict(t0=w(7) - .3, f=live(s_crater)),
            dict(t0=w(8) - .3, f=live(s_water))]


TONG = [[(d * x, 0, z_) for x, z_ in ((-.10, 0), (.12, 0), (.22, .12), (.25, .28), (.19, .46), (.10, .62), (.09, .80), (.15, 1.0), (.0, .88), (-.06, .72), (-.05, .60), (-.12, .66), (-.16, .56), (-.12, .44), (-.20, .32), (-.22, .16))] for d in (1, -1)]


def flame(par=None, s=1.):
    """A living flame, 1.0 high: tongues that lick, two eyes, a hat of sparks. Returns put(loc, t, k, look, wide, lt)."""
    E = K.empty("flm", (0, 0, 0), par)
    E.scale = (s,) * 3
    cs = ((.82, .19, 0), (.95, .34, 0), (1, .52, .010), (1, .68, .07))
    n, m = 34, 12
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    L = [(K.mesh("flm", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("b_fm%d" % i, c, .6, emit=c, es=(.12, .24, .36, .42)[i]), E), 1 - .24 * i, i) for i, c in enumerate(cs)]
    ey = Eyes(E, (0, -.34, .40), .95, .11)
    MO = ball(INK(), E, (0, -.36, .22), (.06, .015, .035))
    SK_ = [(ball(glow("b_spk", (1, .58, .16), 2.4), E, (0, 0, -9), .014), i / 16, (i * .618) % 1) for i in range(16)]

    def put(loc, t, k=1., look=(0, 0), wide=1.1, lt=9., talk=.4):
        E.location, E.scale = loc, (s * k,) * 3
        for o, q, i in L:
            hh = (.98 * q) * (1 + .07 * math.sin(7 * t + i))
            r = .34 * q * (np.sin(PI * np.minimum(1, .16 + .84 * v)) ** .75) * (1 + .10 * np.sin(3 * a + 5 * t + i) * v)
            sw = .11 * np.sin(4.2 * t + 3.2 * v + .4 * i) * v ** 1.6
            tip = 1 + .20 * v ** 3 * np.sin(5 * a + 9 * t)
            A.put(o, np.stack([r * np.cos(a) + sw, .75 * r * np.sin(a) - .05 * i, .02 + hh * v * tip], -1).reshape(-1, 3))
        ey.put(look, wide, lt, .5)
        MO.scale = (.06, .015, .02 + .045 * talk)
        for o, p, c in SK_:
            e = (.8 * t + p) % 1
            o.location = (.3 * (c - .5) + .12 * math.sin(9 * e + 6 * c), -.05, .8 + .9 * e)
            o.scale = (.018 * (1 - e) + .001,) * 3
    return put


def s_close(S, T):
    """The big form hangs over the counter like a flag, every line ticked; Burghi climbs with the stamp as big as a barrel, swings: stops an inch before the paper; a small bone knocks at the window; he blinks."""
    P.air("rain51", 1.4)
    shelves(8.6, -6, 6, seed=151)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    RP_ = Report(None, 2.5)
    ST = stamp(None, 3.2)
    b = clerk()
    TK = [K.tube("tck", [(0, 0, 0), (.05, 0, -.08), (.18, 0, .12)], .018, OLIV(), None) for _ in range(6)]
    CR = [crate(None, 1.) for _ in range(3)]
    for i, e in enumerate(CR):
        (e[0] if isinstance(e, tuple) else e).location = (-2.15 + .02 * i, 5.75, .0 + .42 * i)
    CF = [(hb((MUST(), S0.TOM(), OLIV(), PETR(), IVOR())[i % 5], None, (0, 0, -9), (.05, .003, .03), bevel=0), (i * .618) % 1, i) for i in range(50)]
    z = ziad((0, 0, 0))
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        RP_.put((.75, 6.4, 1.72 + .02 * math.sin(2 * t)), (0, .012 * math.sin(1.7 * t), 0), 1.2 * seg(u, .02, .36), 0)
        for i, o in enumerate(TK):
            q = ease(seg(u, .10 + .05 * i, .14 + .05 * i))
            o.location = (1.42, 6.32, 2.52 - .21 * i) if q > 0 else (0, 0, -9)
            o.scale = (max(.01, q),) * 3
        w = seg(u, .50, .60)
        sw = lerp(1.0, .0, w ** 2)
        hold = .02 * math.sin(40 * t) * (u > .60)
        bx = -1.35
        bu(T, t, lt, b, bx, 5.65, .5, z=1.22 * ease(seg(u, .20, .40)), look=(.8, .0), wide=1.3 + .4 * (u > .62), brow=1.1, tilt=.12 * sw - .10 * w, arms=(1.7, 2.45 - .8 * w + hold), blink=lt - 1.6 if u < .6 else (.05 if (1.5 * t) % 1 < .25 else 9))
        ST.location = (lerp(-1.0, .05, w) + hold, 5.55, lerp(2.75, 1.55, w ** 2))
        ST.rotation_euler = (lerp(0, 1.35, w), 0, lerp(-.4, 0, w))
        for o, r_, i in CF:
            e = seg(u, .16 + .3 * r_, .60 + .4 * r_)
            o.location = (-3.6 + 7.2 * ((i * .37) % 1), 5.4 + .4 * r_, 3.6 - 3.9 * e) if 0 < e < 1 else (0, 0, -9)
            o.rotation_euler = (9 * e + i, 7 * e, i)
        k = ease(seg(u, .58, .72))
        z.location = (lerp(4.6, 2.75, k), 5.1, .03 * abs(math.sin(16 * t)) * (0 < k < 1))
        zi(T, t, z, (.28, -.20, .98, 1.1, .1), (-.50, -.30, 1.34 + .03 * math.sin(3 * t), -.6, .3), 1, yaw=-.50, pitch=-.02, lean=.02, brows=1.0, blink=lt - 2.6)
        dolly(ease(u), (-.55, .55, 1.65), (.35, .25, 1.65), (-.35, 6, 1.60), (.30, 6, 1.55), lerp(25, 23, u), (-.05, .05))
        return {}
    return anim


def s_gaps(S, T):
    """The skeleton in the dark; half of it real bones, half only drawn with light dots; Ziad walks along with a lamp: where the lamp shines the gaps show: fingers, ribs, a piece of jaw; on the shelf empty boxes with question marks."""
    P.air("offi51", 1.15)
    hb(K.pbr("b_wlp", (.075, .14, .095), .9), None, (0, 9.4, 2.4), (9, .05, 2.6), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 6, .05), bevel=0)
    hb(O.WOOD(1), None, (0, 9.0, .95), (4.6, .30, .04), bevel=.01)
    for i in range(6):
        x = -3.6 + 1.45 * i
        E, L_ = carton(None, 1.15)
        E.location, E.rotation_euler = (x, 8.95, .99), (0, 0, .1 * math.sin(3 * i))
        # a question mark, mirrored as Arabic writes it
        K.tube("qmk", [(x + .10, 8.66, 1.27), (x + .07, 8.66, 1.34), (x - .02, 8.66, 1.35), (x - .08, 8.66, 1.28), (x - .02, 8.66, 1.22), (x, 8.66, 1.16)], .014, INK(), None)
        ball(INK(), None, (x, 8.66, 1.10), .018)
        for l, q in L_:
            l.rotation_euler = (q * -2.0, 0, 0)
    BN = Bones(None, 1.)
    GH = []
    gm = glow("b_dot", (1, .78, .36), 1.2)
    r = random.Random(5)
    for k, L in BN.g.items():                                          # a third of the bones is missing: only a small light hangs there
        for i, (o, p, c, j) in enumerate(L):
            if k != "skull" and r.random() < .40:
                o.hide_render = True
                GH.append((ball(gm, None, (0, 0, -9), .015), p.copy(), r.random()))
    z = ziad((0, 0, 0))
    LT = K.empty("lan", (0, 0, 0))
    V.lathe("lan", [(.09, 0), (.10, .03), (.08, .05), (.08, .22), (.10, .24), (.04, .30), (0, .31)], K.pbr("b_gls3", (.9, .72, .34), .1, alpha=.35, coat=1.), LT, n=30)
    ball(glow("b_lmp", (1, .70, .30), 1.6), LT, (0, 0, .13), .055)
    K.tube("lan", [(-.07, 0, .28), (0, 0, .42), (.07, 0, .28)], .010, BRAS(), LT)
    LI = K.light("POINT", (0, 0, 0), 150, (1, .76, .42), .08)
    b = clerk()
    keylight(.95, (0, 2.0, 1.7))

    def anim(t, lt, u):
        BN.put(t, {k: 1 for k in BN.g}, 0, (-1.15, 6.6, .02), 0, 1.50)
        lx = lerp(-3.2, 1.55, ease(seg(u, .0, .92)))
        for o, p, c in GH:
            w = Vector((-1.15, 6.6, .02)) + p * 1.50
            a = math.exp(-((w.x - lx) / .85) ** 2)
            o.location = w + Vector((0, -.05, .02 * math.sin(3 * t + 9 * c)))
            o.scale = (.012 + .030 * a * (1 + .3 * math.sin(6 * t + 9 * c)),) * 3
        st = 6 * t
        z.location = (lx - .55, 5.35, .025 * abs(math.sin(st)))
        P1 = (.46, -.36, 1.36 + .02 * math.sin(st))
        zi(T, t, z, P1 + (.1, .3), (-.28, -.17, .98, 1.15, .1), 1, yaw=.35, pitch=-.10, tilt=.02 * math.sin(st), lean=.03, brows=.9, blink=lt - 2.0)
        LT.location = Vector(z.location) + Vector((P1[0], P1[1] - .03, P1[2] - .46))
        LT.rotation_euler = (0, .10 * math.sin(st), 0)
        LI.location = LT.location + Vector((0, -.12, .15))
        bu(T, t, lt, b, 3.05, 5.6, -.45, z=.02, look=(-.6, .3), wide=1.4, brow=1.2, tilt=.06 * math.sin(3 * t), arms=(1.6, 1.6), blink=lt - 1.5)
        dolly(ease(u), (-1.05, .55, 1.55), (.55, .45, 1.45), (-1.05, 6.6, 1.20), (.35, 6.6, 1.20), lerp(25, 24, u), (.04, -.04))
        return {}
    return anim


def s_skin(S, T):
    """The office; from the customer's paper body flake after flake comes off, whirls up like leaves; beneath it shines green skin; Burghi catches paper in a butterfly net; at last a sneeze: all of it flies; there he stands, wet, shining, real; Burghi pokes him with a finger."""
    P.air("offi51", 1.45)
    shelves(8.4, -6, 6, seed=152)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    Sp, Re = Spino("croc", "short", "oar"), Spino("croc", "short", "oar", real=True)
    r = random.Random(6)
    pm = PAPR()
    FK = [(hb(pm, None, (0, 0, -9), (.07 + .07 * r.random(), .003, .06 + .05 * r.random()), bevel=0), r.uniform(-1.9, 1.7), r.uniform(.3, 2.0), r.random(), r.uniform(0, 6.28)) for _ in range(90)]
    LI = K.light("POINT", (1.6, 5.0, 1.6), 0, (1, .84, .50), .3)
    b = clerk()
    NT = K.empty("net", (0, 0, 0))
    K.tube("net", [(0, 0, -.30), (0, 0, .55)], .020, O.WOOD(2), NT)
    ring(BRAS(), NT, (0, 0, .75), .20, .014, (PI / 2, 0, 0))
    ball(K.pbr("b_ntt", (.72, .64, .42), .9, alpha=.35), NT, (0, .10, .75), (.19, .20, .19))
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        sn = .56
        a = u < sn
        tr = .03 * math.sin(38 * t) * seg(u, .36, .54) * a
        P_ = dict(jaw=(.2 + .8 * seg(u, .40, .54)) if a else .35 * math.exp(-9 * (u - sn)) + .15, look=(-.3, .5 * a), wide=1.4, blink=.05 if .53 < u < .59 else lt - 1.4, brow=1.2)
        hd = (.54, .46 + .16 * seg(u, .40, .54) * a - .10 * math.exp(-9 * max(0, u - sn)) * (not a), .30 * seg(u, .40, .54) * a - .25 * math.exp(-7 * max(0, u - sn)) * (not a))
        for S_, on in ((Sp, a), (Re, not a)):
            S_.put(t, (2.15 + tr, 6.3, .02) if on else (0, 0, -30), PI, 1.48, .05, hd, P_["jaw"], P_["look"], P_["wide"], P_["blink"], P_["brow"], .12, 0, None, ((.30, -.40), (.38, -.36)))
        for i, (o, x, z_, p, f) in enumerate(FK):
            if i % 3 == 0:                                       # these come off one by one before the sneeze
                e = seg(u, .06 + .40 * p, .06 + .40 * p + .42)
                q = Vector((2.0 + 1.05 * x, 5.95, z_ + .3))
                o.location = q + Vector((-.9 * e + .35 * math.sin(6 * e + f), -.5 * e, .9 * e - .6 * e * e)) if 0 < e < 1 else (0, 0, -9)
            else:
                e = seg(u, sn, sn + .22 + .22 * p)
                q = Vector((2.0 + 1.05 * x, 5.9, z_ + .3))
                o.location = q + Vector((-3.6 * e * (.4 + p), -1.0 * e * p, 1.3 * e * math.sin(f) + .5 * e - 1.3 * e * e)) if 0 < e < 1 else (0, 0, -9)
            o.rotation_euler = (7 * e + f, 9 * e, 5 * e + f)
        LI.data.energy = 260 * math.exp(-5 * max(0, u - sn)) * (u > sn) + 40 * (u > sn)
        c = math.sin(8 * t) * a
        bk = math.exp(-5 * max(0, u - sn)) * (u > sn)
        ap = ease(seg(u, .72, .84))
        bx = -1.75 + .25 * c - .7 * ease(seg(u, sn, sn + .06)) + 1.05 * ap
        bu(T, t, lt, b, bx, 5.1, .5, z=.02 + .10 * abs(c), look=(.7, .3), wide=1.35 + .3 * (u > sn), brow=1.1, tilt=.12 * c - .35 * bk, arms=(1.7, lerp(2.3 + .3 * c, 1.62, ap)), blink=lt - 2.7)
        NT.location, NT.rotation_euler = (bx + .52, 4.85, lerp(1.35 + .15 * c, .32, ap)), (0, lerp(.5 + .7 * c, 1.9, ap), 0)
        dolly(ease(u), (-.35, .45, 1.45), (.45, .65, 1.50), (.05, 6, 1.35), (.45, 6, 1.35), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_redraw(S, T):
    """A giant flip book stands open; pages turn by themselves with wind: the upright one of 1915, the one with the box head, the one with short legs, the one with the oar, all in the same place, he seems to move; a bone falls in as a bookmark at each page; Ziad blows; the last page is empty."""
    P.air("sand51", 1.5)
    dunes(0, 153, (1.5, 26), (-14, 14), .08, K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6))
    hb(LEATHER(), None, (.45, 6.85, 1.65), (2.55, .06, 1.62), bevel=.03)
    n, m = 30, 6
    X, V_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    pm = K.pbr("b_pg0", (.74, .64, .42), .9, bump=.2, bscale=60)
    hb(pm, None, (.45, 6.76, 1.65), (2.45, .02, 1.54), bevel=0)
    PG = [K.mesh("pge", np.zeros((n * m, 3)), OK.grid(n, m), pm, None) for _ in range(5)]
    for i in range(12):
        ring(BRAS(), None, (-2.05, 6.72, .30 + .25 * i), .085, .012, (0, 0, 0))
    ink = K.pbr("b_dr1", (.70, .56, .32), .9)
    KW = (("box", "long", "thin", .92), ("croc", "long", "thin", .55), ("croc", "short", "thin", .05), ("croc", "short", "oar", .05))
    SP_ = [Spino(h_, l_, tl) for h_, l_, tl, _ in KW]
    del ink
    BO = [K.empty("bob", (0, 0, 0)) for _ in range(4)]
    for E in BO:
        K.tube("bob", [(0, 0, -.35), (.02, 0, 0), (0, 0, .35)], .055, BONE(), E, [1.4, .8, 1.4])
        for z_ in (-.35, .35):
            for q in (-1, 1):
                ball(BONE(), E, (q * .045, 0, z_), .06)
    z = ziad((0, 0, 0))
    keylight(1.45, (0, 1.6, 2.0))

    def anim(t, lt, u):
        tt = [.20, .40, .60, .84]                                  # the pages turn at these moments
        k = sum(u > a + .035 for a in tt)
        for i, o in enumerate(PG):
            if i < 4:
                q = ease(seg(u, tt[i], tt[i] + .09))
                a = PI * .97 * q
                bend = .9 * math.sin(PI * q)
            else:
                q, a, bend = 0, 0, 0
            th = a - bend * X * .9
            x = -2.0 + 4.85 * X * np.cos(th)
            y = 6.70 - .004 * (4 - i) - 4.85 * X * np.sin(np.clip(th, 0, PI)) * .55
            A.put(o, np.stack([x, y, .14 + 3.02 * V_], -1).reshape(-1, 3) if 0 < q < 1 else np.zeros((n * m, 3)) + np.array([0, 0, -9]))
        for i, S_ in enumerate(SP_):
            tl_ = KW[i][3]
            on = i == k
            fl = .07 * math.sin(6 * t)
            loc = ((.35, 1.0, .55, .75)[i], 6.55, (.40, .36, .55, .55)[i])
            S_.put(t, loc if on else (0, 0, -30), PI, (1.02, 1.06, 1.22, 1.22)[i], tl_ + fl * .3, (.42, .40, -.12) if tl_ > .5 else (.52, .42, .0 + fl), .2 + .2 * math.sin(7 * t), (0, 0), 1.2, 9, .8, .16, 0, 6 * t, ((.3, -.2 + fl), (.4, -.2 - fl)))
        for i, E in enumerate(BO):
            a = tt[i] - .09
            q = seg(u, a, a + .08) ** 2
            e = seg(u, tt[i] + .02, tt[i] + .16)
            E.location = (-1.6 + .3 * i, 6.35 - .6 * e, lerp(4.4, 2.75, q) - 5.0 * e * e) if q > 0 and e < 1 else (0, 0, -9)
            E.rotation_euler = (0, .4 + 5 * e + (1 - q) * 2, 0)
        bl = max(math.sin(PI * seg(u, a - .05, a + .08)) for a in tt)
        z.location = (-3.25, 5.1, .02)
        zi(T, t, z, (.44, -.34, lerp(1.10, 1.32, bl), -.4, .5), (-.28, -.17, .98, 1.15, .1), 1, yaw=.50, pitch=.02, lean=.03 + .05 * bl, brows=1.0, blink=lt - 2.1)
        dolly(ease(u), (-.75, .05, 1.35), (.45, -.15, 1.75), (-.45, 6.2, 1.55), (.15, 6.2, 1.55), lerp(23, 23, u), (-.05, .05))
        return {}
    return anim


def s_bye(S, T):
    """The door of the office stands open to a golden river; the real customer goes out, a small suitcase in his hand, a ticket on a string round his neck; he turns, waves with the short arm; Burghi waves with a sheet, ties a bell to his tail; ding with each step."""
    P.air("dusk51", 1.75)
    wl = K.pbr("b_wlp", (.075, .14, .095), .9)
    for x, w in ((-4.3, 2.55), (5.2, 1.55)):
        hb(wl, None, (x, 7.2, 2.6), (w, .10, 2.8), bevel=0)
    hb(wl, None, (.95, 7.23, 4.55), (2.8, .10, .85), bevel=0)
    for x in (-1.72, 3.62):
        hb(O.WOOD(1), None, (x, 7.08, 1.86), (.10, .16, 1.88), bevel=.015)
    hb(O.WOOD(1), None, (.95, 7.08, 3.78), (2.77, .16, .10), bevel=.015)
    hb(O.WOOD(0), None, (0, 4.4, -.06), (9, 2.9, .05), bevel=0)
    W_ = Sea(.30, (9.5, 26), (-14, 14), (120, 60))
    dunes(-.02, 155, (7.2, 10.2), (-14, 14), .03)
    dunes(-.10, 156, (19, 30), (-16, 16), .40)
    ball(glow("b_sun", (1, .54, .16), 1.35), None, (3.0, 28, 3.0), 1.7)
    for i, x in enumerate((-1.2, 4.6)):
        palm(None, (x, 11.2, -.05), 2.6, .14, i + 51)
    Re = Spino("croc", "short", "oar", real=True)
    SC = K.empty("cas", (0, 0, 0))
    hb(LEATHER(), SC, (0, 0, -.22), (.26, .09, .18), bevel=.04)
    K.tube("cas", [(-.08, 0, -.05), (0, 0, .02), (.08, 0, -.05)], .016, BRAS(), SC)
    hb(S0.TOM(), SC, (.10, -.095, -.20), (.06, .004, .05), (0, .2, 0), bevel=0)
    TK = hb(MUST(), None, (0, 0, -9), (.11, .008, .07), bevel=.008)
    BL = K.empty("bel", (0, 0, 0))
    V.lathe("bel", [(.10, 0), (.085, .03), (.065, .11), (.03, .15), (0, .155)], BRAS(), BL, n=30)
    b = clerk()
    HK = K.mesh("hnk", np.zeros((16 * 8, 3)), OK.grid(16, 8), IVOR(), None)
    X, Y = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, 1, 8))
    keylight(1.2, (0, 1.9, 1.8))

    def anim(t, lt, u):
        q = seg(u, .0, .48)
        tn = ease(seg(u, .50, .60))
        go = u < .48
        x, y = lerp(-.6, 1.15, q), lerp(6.0, 8.7, q)
        wv = math.sin(8 * t) * tn
        s = 1.25
        H_ = Re.put(t, (x, y, .04), 0 if tn < .5 else PI, s, .05, (.54, .48, .05), .3 * tn, ((.3, .1), (-.4, -.1))[tn >= .5], 1.2, lt - 2.9, .8, .12, 0, 7 * t if go else None, ((.36, lerp(-.30, .24, tn) + .16 * wv), (.38, -.34)))
        M_ = Re.E.matrix_basis
        SC.location = M_ @ Vector((1.38, -.22, .28))
        SC.rotation_euler = (0, .10 * math.sin(7 * t) * go, 0)
        TK.location = M_ @ (H_ + Vector((-.16, -.22, -.42)))
        TK.rotation_euler = (0, .15 * math.sin(6 * t), 0)
        e = Re.T[0].data.splines[0].bezier_points[10].co
        BL.location = M_ @ (Vector((e.x, e.y - .10, e.z - .16)))
        BL.rotation_euler = (0, .5 * math.sin(14 * t) * (go or tn < 1), 0)
        w = math.sin(6 * t)
        bu(T, t, lt, b, -2.55, 5.4, .55, z=.03 + .12 * abs(w), look=(.7, .2), wide=1.3, brow=1.2, tilt=.12 * w, arms=(1.6, 2.65 + .2 * w), blink=lt - 1.8)
        hx, hz_ = -2.02 + .05 * w, 1.55 + .12 * abs(w)
        A.put(HK, np.stack([hx + .62 * X, 5.1 + .02 * X, hz_ + .10 * np.sin(5 * X - 9 * t) * X + .20 * w * X - .40 * Y], -1).reshape(-1, 3))
        dolly(ease(u), (-.85, .45, 1.45), (.35, .85, 1.55), (-.55, 6.8, 1.45), (.55, 6.8, 1.45), lerp(24, 26, u), (.05, -.05))
        return {}
    return anim


def s_you(S, T):
    """Ziad sits on the counter and leans to the viewer; from the shelves behind him things float out: one sock, a kite, a key, a toy duck, an umbrella; each opens a small light; an empty box comes to the front with its lid open: put your story in."""
    P.air("offi51", 1.45)
    shelves(8.4, -6, 6, seed=154)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(6.1, 2.6, .62, 0, True)
    z = ziad((0, 0, 0))
    IT = [K.empty("itm", (0, 0, 0)) for _ in range(6)]
    K.tube("itm", [(0, 0, .26), (0, 0, .0), (.02, 0, -.10), (.20, 0, -.14)], .080, S0.TOM(), IT[0], [1.1, 1, 1.15, .8])
    ring(IVOR(), IT[0], (0, 0, .22), .080, .022)
    K.mesh("itm", np.array([(0, 0, .30), (.22, 0, .02), (0, 0, -.32), (-.22, 0, .02)]), [(0, 1, 2, 3)], MUST(), IT[1], smooth=False)
    K.tube("itm", [(0, 0, -.32), (.06, 0, -.48), (-.04, 0, -.62), (.05, 0, -.78)], .012, INK(), IT[1])
    for i in range(3):
        hb(LAVA(), IT[1], (.02 * (-1) ** i, 0, -.46 - .13 * i), (.055, .004, .020), (0, .4 * (-1) ** i, 0), bevel=0)
    ring(BRAS(), IT[2], (0, 0, .20), .085, .024, (PI / 2, 0, 0))
    K.tube("itm", [(0, 0, .12), (0, 0, -.22)], .024, BRAS(), IT[2])
    for a in (-.20, -.12):
        hb(BRAS(), IT[2], (.055, 0, a), (.045, .015, .022), bevel=0)
    ball(BRAS(), IT[3], (0, 0, 0), (.20, .13, .12))
    ball(BRAS(), IT[3], (-.15, 0, .17), .095)
    ball(LAVA(), IT[3], (-.26, 0, .16), (.055, .04, .018))
    ball(INK(), IT[3], (-.18, -.085, .20), .015)
    V.lathe("itm", [(.34, 0), (.27, .12), (.12, .20), (0, .22)], PETR(), IT[4], n=8)
    K.tube("itm", [(0, 0, .26), (0, 0, -.32), (.05, 0, -.37), (.10, 0, -.32)], .014, O.WOOD(2), IT[4])
    hb(LEATHER(), IT[5], (0, 0, 0), (.17, .06, .22), bevel=.02)
    hb(IVOR(), IT[5], (.012, 0, 0), (.165, .050, .205), bevel=0)
    LG = [ball(glow("b_glt", (1, .78, .34), 1.6), None, (0, 0, -9), .02) for _ in range(36)]
    CB, LD = carton(None, 1.5)
    keylight(1.45, (0, 1.9, 1.7))

    def anim(t, lt, u):
        for i, E in enumerate(IT):
            q = ease(seg(u, .06 + .06 * i, .34 + .06 * i))
            a = i * PI / 3 + .45 * t
            tg = Vector((1.95 * math.cos(a), 6.6 - .75 * math.sin(a), 1.85 + .55 * math.sin(a) + .10 * math.sin(2 * t + i)))
            st = Vector((-3.4 + 1.35 * i, 8.0, 1.3 + .7 * (i % 3)))
            inn = ease(seg(u, .74 + .02 * i, .86 + .02 * i))
            E.location = st.lerp(tg, q).lerp(Vector((1.35, 4.65, .62)), inn)
            E.scale = (1.15 * (1 - .75 * inn),) * 3
            E.rotation_euler = (0, .3 * math.sin(2 * t + i) + 4 * inn, .5 * math.sin(t + 2 * i))
        for i, o in enumerate(LG):
            E = IT[i % 6]
            e = (.7 * t + i / 36 * 5) % 1
            o.location = Vector(E.location) + Vector((.25 * math.sin(i * 2.4), .1, -.1 - .35 * e))
            o.scale = (.020 * (1 - e),) * 3
        k = ease(seg(u, .40, .56))
        CB.location = (1.35, lerp(7.2, 4.65, k), lerp(-.8, .10, k) + .25 * math.sin(PI * k))
        CB.rotation_euler = (0, 0, .15 + .05 * math.sin(3 * t))
        for l, q in LD:
            l.rotation_euler = (q * -2.1 * ease(seg(u, .56, .64)), 0, 0)
        z.location = (-.55, 5.0, .02)
        g = ease(seg(u, .30, .42)) * (1 - ease(seg(u, .52, .60)))
        p = ease(seg(u, .60, .70))
        zi(T, t, z, (lerp(lerp(.26, .30, g), .56, p), lerp(lerp(-.30, -.52, g), -.34, p), lerp(lerp(1.10, 1.24, g), 1.08, p), lerp(-.3, .1, p), lerp(1.2, .5, p)), (-.28, -.20, lerp(1.0, 1.08, g), 1.0, .2), 1, yaw=.10 * math.sin(1.2 * t) + .25 * p, pitch=.0, tilt=.03 * math.sin(1.6 * t), lean=.05, brows=.9, blink=lt - 2.2)
        dolly(ease(u), (.25, 1.05, 1.50), (.15, 1.65, 1.48), (-.05, 6, 1.42), (.15, 6, 1.35), lerp(26, 27, u), (-.03, .03))
        return {}
    return anim


def s_flame(S, T):
    """Ding: on the counter stands a living flame, one metre high, polite, with a small hat; it hands in a form: the form burns; it takes a pen: burns; the bell melts; Burghi puts on an oven glove and shakes its hand; his cap smokes."""
    P.air("offi51", 1.25)
    shelves(8.6, -6, 6, seed=155)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(5.9, 2.3, .72, .55, False)
    FP = flame(None, 1.25)
    LI = K.light("POINT", (1.35, 5.0, 1.6), 140, (1, .55, .18), .2)
    RP_ = Report(None, .75)
    AS = [(ball(INK(), None, (0, 0, -9), .02), (i * .618) % 1, i) for i in range(30)]
    BE = dbell(None, (.25, 5.62, .74), 1.1)
    BE = BE.parent
    b = clerk()
    GL = K.empty("glo", (0, 0, 0))
    ball(S0.TOM(), GL, (0, 0, .04), (.13, .08, .17))
    ball(S0.TOM(), GL, (-.12, -.01, .0), (.05, .05, .09), (0, -.5, 0))
    cyl(IVOR(), GL, (0, 0, -.14), .095, .08, n=30)
    SMK = [(ball(K.pbr("b_smg", (.32, .30, .24), .95, alpha=.5), None, (0, 0, -9), .05), i / 9) for i in range(9)]
    keylight(1.2, (0, 1.9, 1.7))

    def anim(t, lt, u):
        jp = ease(seg(u, .0, .12))
        FP((1.55, 5.85, .74), t, .35 + .65 * jp, (-.5, .1), 1.2, lt - 1.8, .5 + .5 * math.sin(9 * t) * (.2 < u < .5))
        LI.data.energy = 150 * (1 + .14 * math.sin(13 * t) + .08 * math.sin(23 * t))
        q = seg(u, .14, .26)
        br = seg(u, .28, .46)
        RP_.put((lerp(1.25, .80, q), 5.35, lerp(1.05, 1.35, q)) if 0 < q and br < 1 else (0, 0, -9), (0, .08 * math.sin(5 * t), 0), .4, 0)
        RP_.E.scale = (.75 * (1 - .15 * br), .75, max(.01, .75 * (1 - br)))
        for o, p, i in AS:
            e = seg(br, .8 * p, .8 * p + .25) if br < 1 else seg(u, .40 + .06 * p, .62 + .06 * p)
            o.location = (.80 + .6 * (p - .5) + .10 * math.sin(9 * e + i), 5.3, 1.6 - .8 * p * br + .9 * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.022 * (1 - e), .004, .016)
        ml = ease(seg(u, .20, .70))
        BE.scale = (1.1 * (1 + .7 * ml), 1.1 * (1 + .4 * ml), 1.1 * (1 - .75 * ml))
        g = ease(seg(u, .56, .66))
        sh = .10 * math.sin(15 * t) * (u > .70)
        bx = lerp(-1.75, -.95, g)
        bu(T, t, lt, b, bx, 5.0, .50, z=.02, look=(.7, .2), wide=1.5, brow=1.2, tilt=.08 * math.sin(4 * t) - .12 * (1 - g) * (u > .3), arms=(1.65, lerp(2.4, 1.85, g) + sh), blink=lt - 1.5)
        GL.location, GL.rotation_euler = (lerp(bx + .52, .10, g * .6), 4.85, lerp(1.35, 1.10, g) + .6 * sh), (0, lerp(0, 1.35, g), 0)
        for o, p in SMK:
            e = (.7 * t + p) % 1
            o.location = (bx + .05 + .08 * math.sin(9 * e), 5.0, 2.0 + .8 * e) if u > .60 else (0, 0, -9)
            o.scale = (.03 + .08 * e,) * 3
        dolly(ease(u), (-.45, .55, 1.45), (.55, .95, 1.50), (-.05, 6, 1.35), (.35, 6, 1.40), lerp(24, 25, u), (-.05, .05))
        return {}
    return anim


def s_crater(S, T):
    """Night in a desert: a round hole as big as a stadium full of fire; thousands of small flames on its walls; the edge glows; two tiny figures stand there and look down, their shadows as long as roads; the camera climbs over the edge and looks in."""
    P.air("nite51", 1.5)
    stars(260, 9, (24, 44))
    n, m = 96, 40
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    cx, cy, R0 = 0., 12.5, 5.0
    ed = 1 + .035 * np.sin(5 * a + 1) + .02 * np.sin(11 * a)
    R_ = np.where(q < .42, (q / .42) * R0 * .80, np.where(q < .60, R0 * (.80 + .20 * (q - .42) / .18), R0 + (q - .60) / .40 * 22)) * np.where(q < .6, ed, 1 + (ed - 1) * (1 - (q - .6) / .4))
    Z_ = np.where(q < .42, -2.5 + .25 * np.sin(6 * a) * q, np.where(q < .60, -2.5 + 2.5 * ((q - .42) / .18) ** .8, .10 * np.sin(3 * a + 7 * q) * (q - .6)))
    P3 = np.stack([cx + R_ * np.cos(a), cy + .95 * R_ * np.sin(a), Z_], -1).reshape(-1, 3)
    rk = K.pbr("b_crt", (.20, .105, .045), .95, bump=1.2, bscale=5, col2=(.13, .070, .034), cscale=1.4)
    K.mesh("crt", P3, OK.grid(n, m), rk, None)
    r = random.Random(7)
    cs = ((.80, .19, 0), (.95, .35, 0), (1, .54, .008))
    FL = []
    for i in range(210):
        aa = r.uniform(0, 2 * PI)
        w = r.random()
        if w < .55:
            rr, z_ = R0 * .80 * math.sqrt(r.random()), -2.45
        else:
            k = r.random()
            rr, z_ = R0 * (.79 + .19 * k), -2.45 + 2.3 * k ** .8
        s = r.uniform(.25, .75) * (1. if w < .55 else .6)
        o = K.mesh("cfl", np.array(TONG[i % 2]), [tuple(range(len(TONG[0])))], K.pbr("b_cf%d" % (i % 3), cs[i % 3], .8, emit=cs[i % 3], es=(.16, .30, .46)[i % 3]), None, smooth=False)
        o.location = (cx + rr * math.cos(aa), cy + .95 * rr * math.sin(aa), z_)
        FL.append((o, s, r.uniform(0, 6)))
    for x, y in ((-2.4, 11), (2.4, 11), (0, 14), (0, 9.6)):
        K.light("POINT", (x, y, -1.2), 900, (1, .48, .14), .8)
    z = ziad((0, 0, 0))
    b = clerk()
    SPK = [(ball(glow("b_spk", (1, .58, .16), 2.4), None, (0, 0, -9), .02), r.uniform(-4, 4), r.uniform(9, 16), r.random()) for _ in range(70)]
    keylight(.7, (0, 1.6, 2.4))

    def anim(t, lt, u):
        for o, s, f in FL:
            o.scale = (s * (1 + .15 * math.sin(9 * t + f)), 1, s * (1.25 + .45 * math.sin(7 * t + 2 * f) + .2 * math.sin(15 * t + f)))
            o.rotation_euler = (0, .18 * math.sin(4 * t + f), 0)
        for o, x, y, p in SPK:
            e = (.22 * t + p) % 1
            o.location = (x + .5 * math.sin(6 * e + 9 * p), y, -2 + 7.5 * e)
            o.scale = (.030 * (1 - e) + .002,) * 3
        z.location = (-1.75, 6.55, .03)
        z.scale = (.80,) * 3
        zi(T, t, z, (.40, -.34, 1.30 + .04 * math.sin(2 * t), -.5, .4), (-.28, -.17, .98, 1.15, .1), 1, yaw=.75, pitch=-.05, lean=.02, brows=1.1, blink=lt - 2.0)
        bu(T, t, lt, b, -.75, 6.55, .85, z=.03, look=(.6, -.3), wide=1.5, brow=1.2, tilt=.05 * math.sin(3 * t), arms=(1.8, 2.0), blink=lt - 1.5)
        q = ease(u)
        cam((lerp(.6, 1.3, q), lerp(.9, 1.7, q), lerp(1.25, 4.6, q)), (lerp(-.4, .1, q), lerp(9, 11.5, q), lerp(1.05, -.55, q)), lerp(23, 21, q), roll=lerp(-.05, .05, q))
        return {}
    return anim


def s_water(S, T):
    """At the edge: Burghi with a garden hose, runs to and fro; a single drop comes out: psss; he throws a glass of tea, an ice cube, a goldfish bowl without a goldfish; at last he runs to the camera with an empty bucket, looks in, turns it over: a rubber duck falls out; black."""
    P.air("nite51", 1.5)
    stars(200, 11, (24, 44))
    dunes(-.02, 157, (1.2, 7.4), (-14, 14), .03, K.pbr("b_crt", (.20, .105, .045), .95, bump=1.2, bscale=5, col2=(.13, .070, .034), cscale=1.4))
    dunes(-.3, 158, (15, 30), (-18, 18), .30, K.pbr("b_dnn", (.16, .095, .040), .95, bump=.8, bscale=12))
    r = random.Random(9)
    cs = ((.80, .19, 0), (.95, .35, 0), (1, .54, .008))
    FL = []
    for i in range(70):
        o = K.mesh("cfl", np.array(TONG[i % 2]), [tuple(range(len(TONG[0])))], K.pbr("b_cf%d" % (i % 3), cs[i % 3], .8, emit=cs[i % 3], es=(.16, .30, .46)[i % 3]), None, smooth=False)
        o.location = (r.uniform(-6, 6), r.uniform(7.7, 11), -.25)
        FL.append((o, r.uniform(.5, 1.25), r.uniform(0, 6)))
    for x in (-3, 0, 3):
        K.light("POINT", (x, 7.6, .9), 260, (1, .48, .14), .6)
    b = clerk()
    HS = K.tube("hos", [(0, 0, .1 * i) for i in range(9)], .045, OLIV(), None)
    NZ = K.empty("noz", (0, 0, 0))
    cyl(BRAS(), NZ, (.12, 0, 0), .055, .30, (0, PI / 2, 0), n=24)
    DRP = ball(ICE(), None, (0, 0, -9), .07)
    PS = [(ball(K.pbr("b_smg", (.62, .56, .42), .95, alpha=.55), None, (0, 0, -9), .05), i) for i in range(9)]
    BK = K.empty("bck", (0, 0, 0))
    V.lathe("bck", [(0, 0), (.20, 0), (.28, .42), (.265, .42), (.19, .03), (0, .03)], S0.TOM(), BK, n=40)
    K.tube("bck", [(-.27, 0, .40), (0, 0, .62), (.27, 0, .40)], .014, STEEL(), BK)
    DK = K.empty("duk", (0, 0, 0))
    ball(BRAS(), DK, (0, 0, .09), (.17, .12, .11))
    ball(BRAS(), DK, (-.12, 0, .24), .080)
    ball(LAVA(), DK, (-.215, 0, .225), (.05, .035, .015))
    dy = Eyes(DK, (-.14, -.055, .28), .34, .045)
    IC = hb(ICE(), None, (0, 0, -9), (.12, .12, .12), bevel=.02)
    keylight(1.0, (0, 1.6, 1.8))

    def anim(t, lt, u):
        for o, s, f in FL:
            o.scale = (s * (1 + .15 * math.sin(9 * t + f)), 1, s * (1.35 + .45 * math.sin(7 * t + 2 * f) + .2 * math.sin(15 * t + f)))
        a, c = u < .36, u > .62
        run = seg(u, .36, .62)
        if a:
            bx, by, bz = -1.15, 5.8, .02
        elif not c:
            bx, by, bz = -1.15 + 2.6 * math.sin(2 * PI * run * 1.25), 5.8, .02 + .12 * abs(math.sin(16 * t))
        else:
            q = ease(seg(u, .62, .74))
            bx, by, bz = lerp(-1.15 + 2.6 * math.sin(2.5 * PI), -.15, q), lerp(5.8, 3.9, q), .02 + .10 * abs(math.sin(16 * t)) * (q < 1)
        ov = ease(seg(u, .82, .88))
        bu(T, t, lt, b, bx, by, .55 if a else (.6 * (1 if math.cos(2 * PI * run * 1.25) > 0 else -1) if not c else .15), z=bz, look=(.6, .2) if a else ((.2, -.5) if .74 < u < .82 else (0, .1)), wide=1.55, brow=1.2, tilt=.12 * math.sin(16 * t) * (not a and u < .74), arms=(1.8 if a else (2.6 if not c else 1.8), 1.75 if a else (2.6 if not c else lerp(1.8, 2.1, ov))), blink=lt - 1.2)
        NZ.location = (bx + .55, 5.55, 1.05) if a else (0, 0, -9)
        NZ.rotation_euler = (0, -.15 + .06 * math.sin(30 * t), 0)
        A.pts(HS, [Vector((-6 + .55 * i, 5.3 + .15 * math.sin(i), .06)).lerp(Vector((bx + .5, 5.55, 1.05)), (i / 8) ** 2.2) for i in range(9)] if a else [(0, 0, -9 - .1 * i) for i in range(9)])
        e = seg(u, .16, .26)
        DRP.location = (bx + .92 + 1.0 * e, lerp(5.55, 7.4, e), 1.02 + .8 * e - 1.3 * e * e) if 0 < e < 1 else (0, 0, -9)
        for o, i in PS:
            q = seg(u, .25, .36)
            o.location = (.75 + .25 * math.sin(2.4 * i) * q, 7.35, .5 + 1.1 * q * (.5 + .06 * i)) if 0 < q < 1 else (0, 0, -9)
            o.scale = (.10 * (1 - q) + .02 + .08 * q,) * 3
        q = seg(u, .42, .56)
        IC.location = (bx * (1 - q) + 1.6 * q, lerp(5.6, 8.2, q), 1.4 + 1.6 * q - 2.6 * q * q) if 0 < q < 1 else (0, 0, -9)
        IC.rotation_euler = (5 * q, 6 * q, 0)
        BK.location = (bx + .02, by - .42, bz + .52 + .25 * ov) if c else (0, 0, -9)
        BK.rotation_euler = (2.5 * ov, 0, 0)
        g = seg(u, .85, .92)
        DK.location = (bx, by - .60, lerp(.80, .02, g ** 2) + .15 * math.sin(PI * seg(u, .92, .96))) if u > .85 else (0, 0, -9)
        dy.put((-.2, .5), 1.2, 9, .5)
        dolly(ease(u), (-.55, .75, 1.35), (.05, .75, 1.20), (-.45, 6, 1.20), (-.08, 6, 1.02), lerp(24, 25, u), (-.05, .03))
        return {}
    return anim
