"""FILM 51, scene 6: the second loss.

Lines: 0 Z because the war came, Burghi! | 1 B and the bones were still on the wall? | 2 Z Stromer asked them to move them... time after time! | 3 B and they moved them... is it not so? | 4 Z no! nobody heard him! | 5 B I do not like this silence! | 6 Z and in a night of the month of April... the museum burned! | 7 B burned?! and the long spines? | 8 Z they became ash! only the paper was left of him!"""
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
SOURCES = [(2, 2, "Scientific American"), (4, 4, "National Geographic"), (6, 6, "National Geographic"), (8, 8, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_candle)), dict(t0=w(1) - .3, f=live(s_dark)), dict(t0=w(2) - .3, f=live(s_letters)), dict(t0=w(3) - .3, f=live(s_empty)),
            dict(t0=w(4) - .3, f=live(s_horn)), dict(t0=w(5) - .3, f=live(s_clock)), dict(t0=w(6) - .3, f=live(s_glow)), dict(t0=w(7) - .3, f=live(s_shadow)),
            dict(t0=w(8) - .3, f=live(s_leaf))]


def town51(y=9., seed=1, lit=.4, dim=1.):
    """A sleeping town of paper houses; most windows are dark."""
    r = random.Random(seed)
    L = []
    for i in range(15):
        w, h = r.uniform(.42, .62), r.uniform(.8, 1.7)
        x = -7 + 1.0 * i
        m = K.pbr("b_tw%d" % (i % 4), tuple(c * dim for c in ((.10, .085, .050), (.075, .095, .070), (.13, .075, .040), (.065, .070, .055))[i % 4]), .95)
        yy = y + .5 * (i % 3)
        hb(m, None, (x, yy, h), (w, .25, h), bevel=.01)
        K.mesh("rof", np.array([(x - w - .06, yy - .26, 2 * h), (x + w + .06, yy - .26, 2 * h), (x, yy - .26, 2 * h + .55), (x - w - .06, yy + .26, 2 * h), (x + w + .06, yy + .26, 2 * h), (x, yy + .26, 2 * h + .55)]), [(0, 1, 2), (1, 4, 5, 2), (4, 3, 5), (3, 0, 2, 5)], K.pbr("b_tr%d" % (i % 2), tuple(c * dim for c in ((.15, .060, .028), (.050, .060, .045))[i % 2]), .95), None, smooth=False)
        for a in range(2):
            for c in range(int(h * 2.2)):
                on = r.random() < lit
                o = hb(glow("b_tww", (1, .64, .24), .9) if on else INK(), None, (x + (a - .5) * .42, yy - .27, .35 + .62 * c), (.07, .008, .13), bevel=0)
                if on:
                    L.append(o)
    return L


def s_candle(S, T):
    """The museum hall at night, one candle in Ziad's hand; the light runs along the wall over the great spines; outside behind the tall windows the sky is without stars; the flame bends as if somebody had opened a door far away."""
    P.air("nite51", 1.35)
    hb(K.pbr("b_mwl", (.12, .165, .095), .9, bump=.12, bscale=20), None, (0, 8.6, 3.0), (10, .05, 3.4), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (10, 6, .05), bevel=0)
    for x in (-4.4, 4.7):
        hb(glow("b_nwi", (.035, .060, .050), .8), None, (x, 8.52, 3.0), (.70, .02, 1.7), bevel=0)
        for i in range(4):
            hb(O.WOOD(0), None, (x, 8.48, 1.5 + 1.0 * i), (.72, .02, .025), bevel=0)
        hb(O.WOOD(0), None, (x, 8.48, 3.0), (.025, .02, 1.7), bevel=0)
    for i in range(8):
        spine(None, (-2.6 + .62 * i, 8.38, 1.95), 1.05 + .85 * math.sin(PI * (i + .8) / 9))
    hb(BRAS(), None, (-.3, 8.46, 1.45), (1.0, .015, .16), bevel=.01)
    z = ziad((0, 0, 0))
    CN = K.empty("cnd", (0, 0, 0))
    V.lathe("cnd", [(0, 0), (.10, 0), (.11, .02), (.035, .03), (.035, .20), (0, .20)], IVOR(), CN, n=30)
    FL = ball(glow("b_cfl", (1, .66, .22), 2.6), CN, (0, 0, .27), (.026, .026, .06))
    LI = K.light("POINT", (0, 0, 0), 210, (1, .70, .34), .07)
    K.light("POINT", (.3, 6.8, 3.6), 110, (1, .76, .44), .6)
    keylight(.85, (0, 2.0, 1.8))

    def anim(t, lt, u):
        x = lerp(-2.6, .75, ease(u))
        z.location = (x, 5.6, .015 * abs(math.sin(5 * t)))
        P1 = (.46, -.34, 1.30 + .02 * math.sin(5 * t))
        zi(T, t, z, P1 + (.1, .1), (-.30, -.24, .92, -.1, .3), 1, yaw=.35 + .4 * math.sin(.8 * t), pitch=-.10, lean=.02, brows=.3, blink=lt - 1.4)
        p = Vector(z.location) + Vector(P1)
        be = .5 * seg(u, .55, .7) + .10 * math.sin(9 * t)
        CN.location = p + Vector((.02, -.04, -.08))
        FL.rotation_euler, FL.scale = (0, be, 0), (.026, .026, .06 * (1 + .15 * math.sin(17 * t)))
        LI.location = p + Vector((.05, .2, .30))
        LI.data.energy = 210 * (1 + .12 * math.sin(13 * t) - .35 * seg(u, .6, .7))
        dolly(ease(u), (-1.6, .6, 1.25), (1.0, .35, 1.75), (-1.35, 7, 1.70), (.65, 7, 1.95), lerp(24, 22, u), (.03, -.03))
        return {}
    return anim


def s_dark(S, T):
    """Burghi with a torch in the hall: the beam jumps from spine to spine: still here, still here; behind him the paper customer holds on to his arm and hides his snout under the green eye shade."""
    P.air("nite51", 1.4)
    hb(K.pbr("b_mwl", (.12, .165, .095), .9, bump=.12, bscale=20), None, (0, 8.6, 3.0), (10, .05, 3.4), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (10, 6, .05), bevel=0)
    for i in range(6):
        spine(None, (-.4 + .72 * i, 8.38, .95), 1.35 + .85 * math.sin(PI * (i + .8) / 7))
        ball(BRAS(), None, (-.4 + .72 * i, 8.34, 1.65), .03)
    b = clerk()
    Sp = Spino("croc", "short", "thin")
    TO = K.empty("tor", (0, 0, 0))
    cyl(STEEL(), TO, (0, 0, 0), .045, .24, n=30)
    V.lathe("tor", [(.045, .12), (.085, .20), (.08, .20)], STEEL(), TO, n=30)
    cyl(glow("b_tlt", (1, .84, .52), 2.4), TO, (0, 0, .195), .075, .01, n=30)
    SPT = K.light("SPOT", (0, 0, 0), 1500, (1, .84, .54), .04, (1, 8.4, 2), angle=19)
    keylight(.95, (0, 2.0, 1.6))

    def anim(t, lt, u):
        k = min(4, int(5.4 * seg(u, .1, .95)))
        f = ease(min(1, (5.4 * seg(u, .1, .95) - k) * 4))
        x = lerp(-.4 + .72 * max(0, k - 1), -.4 + .72 * k, f)
        tg = Vector((x + .3, 8.38, 1.95 + .3 * math.sin(2 * k)))
        bu(T, t, lt, b, -1.15, 5.0, .55, z=0, look=(.8, .3), wide=1.2, brow=.9, tilt=.03 * math.sin(30 * t), arms=(1.6, 1.95), blink=lt - 1.5)
        h = Vector((-.50, 4.80, 1.12))
        d = (tg - h).normalized()
        TO.location, TO.rotation_euler = h, d.to_track_quat("Z", "Y").to_euler()
        SPT.location = h + d * .25
        SPT.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        Sp.put(t, (-5.1, 6.0, 0), 0, 1.38, .03, (.62, .22, -.12), 0, (.6, .3), 1.35, lt - 2.2, 1.5, .03, 0, None, ((.62, .02 + .02 * math.sin(26 * t)), (.70, -.04 + .02 * math.sin(27 * t))))
        dolly(ease(u), (.35, .15, 1.35), (-.35, .45, 1.65), (-.55, 6.5, 1.55), (.0, 6.5, 1.60), lerp(23, 24, u), (-.04, .04))
        return {}
    return anim


def s_letters(S, T):
    """Stromer at a high desk writes a letter, and another; every one becomes a paper dove and flies to a tall door; the door has a slot: in goes one, two, ten; behind the door they fall on a mountain of doves that nobody opened."""
    P.air("inkp51", 1.15)
    hb(K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6), None, (0, 6, -.05), (12, 7, .05), bevel=0)
    hb(LEATHER(), None, (-2.9, 5.7, .86), (.62, .36, .035), (0, .10, 0), bevel=.01)
    for q in (-1, 1):
        hb(LEATHER(), None, (-2.9 + .5 * q, 5.75, .42), (.04, .28, .42), bevel=.01)
    f = stromer(1.0)
    # the wall with the door, cut open: left the letters come, right they lie
    hb(K.pbr("b_dr5", (.050, .13, .105), .7, coat=.2), None, (.95, 6.3, 1.65), (.09, 1.2, 1.65), bevel=.01)
    hb(BRAS(), None, (.84, 5.85, 1.62), (.02, .36, .09), bevel=.01)
    hb(BRAS(), None, (1.06, 5.85, 1.62), (.02, .36, .09), bevel=.01)
    r = random.Random(5)
    vb = np.array([(-.30, 0, .0), (.28, 0, .06), (0, 0, -.06), (-.02, -.26, .12), (-.02, .26, .12), (.12, 0, .0)])
    fb = [(0, 2, 5), (5, 2, 1), (0, 3, 5), (0, 5, 4)]
    HP = []
    for i in range(70):
        a, q = r.uniform(0, 2 * PI), r.random() ** .6
        o = K.mesh("dov", vb * .85, fb, IVOR() if i % 3 else PAPR(), None, smooth=False)
        o.rotation_euler = (r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 6))
        HP.append((o, 2.75 + 1.35 * q * math.cos(a), 5.8 + .7 * q * math.sin(a), 1.05 * (1 - q) * r.random() + .08))
    DV = []
    for i in range(12):
        o = K.mesh("dvf", vb.copy(), fb, IVOR(), None, smooth=False)
        DV.append((o, i / 12))
    PN = K.tube("pen", [(0, 0, 0), (.06, 0, .16), (.10, 0, .34)], .014, S0.TOM(), None, [.3, 1, 1.6])
    keylight(1.2, (0, 1.6, 2.0))

    def anim(t, lt, u):
        s = math.sin(13 * t)
        f.R.location, f.R.rotation_euler.z = (-2.95, 6.15, .10), .05
        f.pose(t, (.1, -.6), .2, .2, .05, .16, 0, .06, 0, lt - 1.6, a=(.24 + .05 * s, -.46, .93), b=(-.30, -.44, .90))
        PN.location = (-2.70 + .05 * s, 5.68, .93)
        for o, p in DV:
            e = (.42 * t + p) % 1
            if e < .72:
                q = e / .72
                P_ = Vector((-2.7, 5.6, 1.05)).lerp(Vector((.84, 5.85, 1.62)), q) + Vector((0, 0, .85 * math.sin(PI * q) + .06 * math.sin(20 * q)))
                o.rotation_euler = (0, -.5 * math.cos(PI * q), 0)
                sc = min(1, 5 * q) * (1 - .45 * max(0, q - .8) / .2)
            else:
                q = (e - .72) / .28
                P_ = Vector((1.06, 5.85, 1.62)) + Vector((1.5 * q, 0, .25 * q - 1.0 * q * q))
                o.rotation_euler = (2 * q, 3 * q, q)
                sc = .6
            fl = .20 * math.sin(16 * t + 9 * p) * (e < .72)
            v = vb.copy()
            v[3, 2] += fl
            v[4, 2] += fl
            A.put(o, v)
            o.location, o.scale = P_, (sc,) * 3
        for i, (o, x, y, z_) in enumerate(HP):
            g = seg(u, .0, .8)
            o.location = (x, y, z_) if i < 18 + 52 * g else (0, 0, -9)
        dolly(ease(u), (-1.5, .2, 1.45), (1.05, .35, 1.75), (-1.35, 5.8, 1.35), (.85, 5.8, 1.15), lerp(23, 22, u), (.04, -.04))
        return {}
    return anim


def s_empty(S, T):
    """A long corridor of doors; before each a chair and a crate that is ready and empty, open, with straw; Burghi rolls along, lifts one lid after another, looks hopefully inside; nothing; his own echo rolls behind him."""
    P.air("nite51", 1.5)
    hb(O.WOOD(0), None, (0, 9, -.06), (4, 10, .05), bevel=0)
    w1, w2 = K.pbr("b_cw1", (.085, .125, .080), .9, bump=.12, bscale=20), K.pbr("b_cw2", (.035, .075, .060), .9)
    for q in (-1, 1):
        hb(w1, None, (q * 2.75, 10, 2.2), (.05, 9, 2.2), bevel=0)
        hb(w2, None, (q * 2.68, 10, .55), (.04, 9, .55), bevel=0)
        for i in range(5):
            hb(O.WOOD(1), None, (q * 2.66, 5.0 + 3 * i, 1.35), (.05, .62, 1.30), bevel=.02)
            ball(BRAS(), None, (q * 2.56, 5.45 + 3 * i, 1.25), .05)
            ball(glow("b_lpc", (1, .72, .34), 1.6), None, (q * 2.50, 6.5 + 3 * i, 2.75), (.09, .09, .13))
            if i < 3:
                K.light("POINT", (q * 2.2, 6.5 + 3 * i, 2.75), 38, (1, .72, .40), .1)
    hb(w1, None, (0, 19, 2.2), (2.8, .05, 2.2), bevel=0)
    CR, LD = [], []
    for i, (x, y) in enumerate(((-1.55, 5.4), (1.55, 7.2), (-1.55, 9.4), (1.55, 11.8))):
        c = crate(None, 1.05)
        c.location, c.rotation_euler = (x, y, 0), (0, 0, .12 * (-1) ** i)
        straw(c, (0, 0, .05), (.44, .25, .10), 26, i)
        l_ = K.empty("lid", (0, .30, .56), c)
        hb(O.WOOD(2), l_, (0, -.30, .015), (.52, .32, .016), bevel=.004)
        CR.append(c)
        LD.append(l_)
    b = clerk()
    LN = K.empty("ltn", (0, 0, 0))
    cyl(BRAS(), LN, (0, 0, 0), .09, .04, n=30)
    cyl(glow("b_lat", (1, .72, .30), 1.3), LN, (0, 0, .11), .065, .16, n=30)
    V.lathe("ltn", [(.09, .19), (.04, .26), (0, .27)], BRAS(), LN, n=30)
    LI = K.light("POINT", (0, 0, 0), 60, (1, .74, .40), .08)
    keylight(1.0, (0, 1.6, 1.8))

    def anim(t, lt, u):
        ST = ((.02, .30, -.55, 5.0), (.34, .60, .55, 6.7), (.64, .92, -.55, 8.8))
        x, y = -.1, 3.6
        look = 0
        for a, c, xx, yy in ST:
            q = ease(seg(u, a, a + .10))
            x, y = lerp(x, xx, q), lerp(y, yy, q)
            look = max(look, math.sin(PI * seg(u, a + .10, c)))
        for i, l_ in enumerate(LD):
            a = ST[i][0] + .10 if i < 3 else 2
            l_.rotation_euler = (-1.75 * ease(seg(u, a, a + .06)), 0, 0)
        side = -1 if x < 0 else 1
        bu(T, t, lt, b, x, y, side * .9 * look, z=0, look=(side * .8 * look, -.6 * look), wide=1.2, brow=1.0 - .7 * look, tilt=side * .14 * look, nod=.10 * look, arms=(1.8, 1.5), blink=lt - 1.2)
        LN.location = (x + .62, y - .2, .78 + .03 * math.sin(4 * t))
        LI.location = (x + .62, y - .5, 1.05)
        dolly(ease(u), (.15, .0, 1.65), (-.10, 2.6, 1.45), (.05, 8, 1.15), (.0, 11, 1.05), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_horn(S, T):
    """Stromer calls through a paper funnel as long as a tree towards the big building; the words come out as ink birds, meet a wall, drop down as ink blots; at every window a blind is let down, clack, clack, clack."""
    P.air("inkp51", 1.0)
    hb(K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6), None, (0, 7, -.05), (12, 7, .05), bevel=0)
    hb(K.pbr("b_bld", (.36, .30, .155), .95, bump=.2, bscale=20), None, (2.9, 8.6, 2.4), (2.6, .5, 2.4), bevel=.02)
    K.mesh("ped", np.array([(.1, 8.05, 4.8), (5.7, 8.05, 4.8), (2.9, 8.05, 5.9)]), [(0, 1, 2)], K.pbr("b_bl2", (.42, .35, .185), .95), None, smooth=False)
    hb(O.WOOD(0), None, (2.9, 8.08, .85), (.55, .03, .85), bevel=.01)
    BL = []
    for j in range(2):
        for i in range(5):
            x, zz = .9 + 1.0 * i, 2.45 + 1.35 * j
            hb(glow("b_wiy", (1, .66, .26), .9), None, (x, 8.08, zz), (.27, .012, .44), bevel=0)
            hb(IVOR(), None, (x, 8.05, zz - .48), (.33, .05, .03), bevel=0)
            o = hb(PETR(), None, (x, 8.04, zz), (.28, .012, .45), bevel=0)
            BL.append((o, zz, .10 + .075 * ((3 * i + 5 * j) % 10)))
    f = stromer(1.05)
    HN = K.empty("hrn", (0, 0, 0))
    n, k = 40, 12
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    rr = .05 + .40 * q ** 1.6
    K.mesh("hrn", np.stack([1.75 * q, rr * np.cos(a), rr * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, k), IVOR(), HN).modifiers.new("s", "SOLIDIFY").thickness = .012
    ring(S0.TOM(), HN, (1.75, 0, 0), .45, .016, (0, PI / 2, 0))
    BD = []
    for i in range(10):
        E = K.empty("wrd", (0, 0, 0))
        ball(INK(), E, (0, 0, 0), (.10, .02, .055))
        w = [K.mesh("wrd", np.array([(-.04, 0, 0), (.06, 0, 0), (-.02, 0, .20)]), [(0, 1, 2)], INK(), E, smooth=False) for _ in range(2)]
        BD.append((E, w, i / 10))
    BT = [ball(INK(), None, (0, 0, -9), (.12, .08, .008)) for _ in range(10)]
    keylight(1.2, (0, 1.6, 2.0))

    def anim(t, lt, u):
        pf = abs(math.sin(5 * t))
        f.R.location, f.R.rotation_euler.z = (-3.1, 5.8, .02), .85
        f.pose(t, (.6, .4), .5, .3, 0, -.12, 0, -.05 - .05 * pf, pf, lt - 1.5, a=(.42, -.40, .98), b=(-.05, -.50, .95))
        HN.location, HN.rotation_euler = (-2.72, 5.35, 1.30), (0, -.26 + .02 * pf, .10)
        HN.scale = (1 + .04 * pf,) * 3
        for i, (E, w, p) in enumerate(BD):
            e = (.40 * t + p) % 1
            if e < .55:
                q = e / .55
                P_ = Vector((-.9, 5.6, 1.85)).lerp(Vector((1.3 + 1.6 * ((3 * i) % 5) / 5, 7.8, 2.6)), q) + Vector((0, 0, .35 * math.sin(PI * q)))
                E.rotation_euler = (0, 0, 0)
            else:
                q = (e - .55) / .45
                P_ = Vector((1.3 + 1.6 * ((3 * i) % 5) / 5 - .3 * q, 7.75, 2.6 * (1 - q * q) + .02))
                E.rotation_euler = (0, 5 * q, 0)
            E.location = P_
            for j, o in enumerate(w):
                o.rotation_euler = (.5 * (-1) ** j + .5 * math.sin(18 * t + i), 0, 0)
            on = u * (T.dur if hasattr(T, "dur") else 4) > 0 and i < 10 * seg(u, .2, .9)
            BT[i].location = (1.0 + 1.6 * ((3 * i) % 5) / 5, 7.6 - .12 * i, .012) if on else (0, 0, -9)
        for o, zz, a_ in BL:
            q = ease(seg(u, a_, a_ + .06))
            o.scale.z, o.location.z = max(.002, .45 * q), zz + .45 - .45 * q
        dolly(ease(u), (-1.5, -.6, 1.25), (.95, -.55, 2.0), (-1.3, 7, 1.85), (1.0, 7, 2.15), lerp(24, 22, u), (.05, -.05))
        return {}
    return anim


def s_clock(S, T):
    """The inside of a clock as tall as a tower: huge brass wheels that slow down, slower, and stop; the pendulum stays hanging askew; Burghi sits on a tooth of a wheel and holds his ears though there is nothing to hear; one mouse stops too."""
    P.air("nite51", 1.5)
    hb(K.pbr("b_ckw", (.050, .070, .050), .95, bump=.5, bscale=6), None, (0, 9.5, 3), (10, .05, 5), bevel=0)
    WH = []
    for x, y, zz, R_, n, w, m in ((-2.0, 8.2, 2.9, 1.30, 28, 1., BRAS()), (.42, 8.0, 1.55, 1.05, 22, -1.27, K.pbr("b_cop", (.42, .16, .050), .4, metal=.6)), (2.75, 8.3, 3.05, 1.45, 32, .88, BRAS()), (-3.6, 7.8, .85, .85, 18, -1.55, STEEL())):
        E = K.empty("whl", (x, y, zz))
        ring(m, E, (0, 0, 0), R_ * .88, R_ * .085, (PI / 2, 0, 0))
        cyl(m, E, (0, 0, 0), R_ * .17, .16, (PI / 2, 0, 0), n=40)
        for i in range(6):
            a = i * PI / 3
            hb(m, E, (R_ * .50 * math.cos(a), 0, R_ * .50 * math.sin(a)), (R_ * .36, .03, .045), (0, -a, 0), bevel=.01)
        for i in range(n):
            a = 2 * PI * i / n
            hb(m, E, (R_ * 1.0 * math.cos(a), 0, R_ * 1.0 * math.sin(a)), (R_ * .055, .07, R_ * .052), (0, -a, 0), bevel=.01)
        WH.append((E, w))
    PD = K.empty("pnd", (.5, 7.2, 5.2))
    cyl(BRAS(), PD, (0, 0, -1.8), .025, 3.6, n=16)
    cyl(BRAS(), PD, (0, 0, -3.7), .42, .07, (PI / 2, 0, 0), n=60)
    ring(S0.TOM(), PD, (0, -.04, -3.7), .30, .015, (PI / 2, 0, 0))
    hb(O.WOOD(0), None, (0, 6.4, -.08), (9, 2.4, .08), bevel=.01)
    b = clerk()
    MS = K.empty("mou", (0, 0, 0))
    ball(STONE9(), MS, (0, 0, .08), (.13, .075, .08))
    ball(STONE9(), MS, (-.12, 0, .10), (.075, .055, .055))
    for q in (-1, 1):
        ball(S0.TOM(), MS, (-.09, q * .05, .16), (.012, .04, .04))
    ball(INK(), MS, (-.155, -.04, .115), .012)
    TL = K.tube("mou", [(.12, 0, .06), (.24, 0, .04), (.34, .03, .08), (.44, 0, .06)], .012, S0.TOM(), MS, [1, .8, .6, .3])
    K.light("SPOT", (-2, 2.5, 5.5), 900, (1, .78, .44), .4, (.2, 8, 1.8), angle=60)
    keylight(1.05, (0, 1.6, 1.8))

    def anim(t, lt, u):
        # the turning runs out: phase = integral of a falling speed
        q = min(1, u / .62)
        ph = 2.4 * (q - q * q / 2)
        for E, w in WH:
            E.rotation_euler = (0, w * ph, 0)
        s = 1 - q
        PD.rotation_euler = (0, .32 * math.sin(3.2 * t) * s + .14 * (1 - s), 0)
        MS.location = (lerp(3.9, 1.35, ease(min(1, q * 1.05))), 5.3, .02 * abs(math.sin(20 * t)) * s)
        TL.rotation_euler = (0, 0, .3 * math.sin(9 * t) * s)
        c = ease(seg(u, .60, .74))
        bu(T, t, lt, b, -.95, 5.2, .15 + .5 * math.sin(1.2 * t) * c, z=0, look=(.7 * math.sin(1.7 * t), .5 * c), wide=1.1 + .3 * c, brow=.9 + .3 * c, tilt=0, arms=(lerp(1.5, 2.45, c), lerp(1.5, 2.45, c)), blink=lt - 3.4)
        dolly(ease(u), (.7, -.4, 1.25), (-.25, .75, 1.75), (.25, 7, 2.05), (-.35, 7, 1.70), lerp(22, 24, u), (-.05, .03))
        return {}
    return anim


def s_glow(S, T):
    """Told quietly, from far off: hills, the sleeping town, small; behind the roofs one warm light grows and breathes, sparks like fireflies go up into the clouds; on the hill Ziad with his back to us, and beside him the paper customer, his sail folded low."""
    P.air("nite51", 1.25)
    town51(11., 4, .10, .8)
    MU = K.empty("mus", (1.0, 13.4, 0))
    dk = K.pbr("b_mus", (.030, .024, .014), .95)
    hb(dk, MU, (0, 0, 1.75), (1.9, .3, 1.75), bevel=0)
    K.mesh("mus", np.array([(-2.05, -.31, 3.5), (2.05, -.31, 3.5), (0, -.31, 4.35)]), [(0, 1, 2)], dk, MU, smooth=False)
    WI = [hb(glow("b_wfi", (1, .42, .10), 1.4), MU, (-1.4 + .56 * i, -.32, 2.70), (.14, .01, .42), bevel=0) for i in range(6)]
    HL = []
    for i in range(9):                                               # nine thin rings of light: a soft glow
        w = (1 - i / 9) ** 1.7
        HL.append(ball(glow("b_ha%d" % i, (.030 + .75 * w, .032 + .27 * w, .022 + .045 * w), .5), None, (1.0, 15.5 + .1 * i, 3.3), (.1, .05, .1)))
    LI = K.light("POINT", (1.0, 12.4, 4.6), 10, (1, .48, .16), .6)
    r = random.Random(6)
    SK = [(ball(glow("b_spk2", (1, .58, .16), 2.4), None, (0, 0, -9), r.uniform(.014, .032)), r.uniform(-1.8, 1.8), r.random(), r.uniform(.6, 1.3)) for _ in range(90)]
    dunes(.0, 21, (2.5, 9.6), (-9, 9), .05, K.pbr("b_hl6", (.050, .062, .030), .95, bump=.9, bscale=9))
    z = ziad((-1.55, 5.6, .02))
    Sp = Spino("croc", "short", "thin")
    keylight(.75, (0, 1.6, 2.2))

    def anim(t, lt, u):
        g = ease(seg(u, .18, .70)) * (1 + .08 * math.sin(7 * t) + .05 * math.sin(11 * t))
        for i, o in enumerate(HL):
            k = max(.001, g)
            o.scale = ((2.4 + .55 * i) * k, .05, (1.5 + .36 * i) * k)
        for i, o in enumerate(WI):
            a = seg(u, .16 + .05 * ((5 * i) % 6), .26 + .05 * ((5 * i) % 6))
            o.scale = (max(.001, .14 * a), .01, max(.001, .42 * a))
        LI.data.energy = 600 * g
        for o, x, p, v in SK:
            e = (.16 * v * t + p) % 1
            o.location = (1.0 + x + .5 * math.sin(6 * e + 9 * p) - 1.2 * e, 12.6, 3.4 + 3.4 * e) if g > .35 else (0, 0, -9)
        z.location = (-1.75, 5.6, .02)
        zi(T, t, z, (.32, -.10, .86, .1, .3), (-.32, -.10, .86, -.1, .3), 1, yaw=.35, pitch=-.06, lean=0, brows=.1, blink=lt - 2.)
        z.rotation_euler = (0, 0, PI - .35)
        Sp.put(t, (4.6, 6.6, -.02), PI, 1.28, .0, (.50, lerp(.42, .10, seg(u, .5, .8)), lerp(-.05, -.5, seg(u, .5, .8))), 0, (-.6, lerp(.5, -.8, seg(u, .5, .8))), .8, lt - 1.9, 1.5, .02)
        dolly(ease(u), (-.2, -1.0, 1.65), (.15, -.35, 1.95), (.25, 9, 2.0), (.45, 9, 2.25), lerp(23, 24, u), (.02, -.02))
        return {}
    return anim


def s_shadow(S, T):
    """The empty wall the morning after: only the light patches where the bones hung, and their hooks; Burghi's hand traces the outline of the longest one from the floor up; soot falls like snow; he takes off his eye shade."""
    P.air("rain51", 1.05)
    hb(K.pbr("b_sot", (.045, .050, .032), .95, bump=.5, bscale=7, col2=(.022, .020, .012), cscale=.8), None, (0, 8.6, 3.0), (10, .05, 3.4), bevel=0)
    hb(K.pbr("b_sfl", (.060, .046, .026), .9, bump=1., bscale=10), None, (0, 5, -.06), (10, 6, .05), bevel=0)
    pale = K.pbr("b_pal", (.30, .33, .20), .95, bump=.12, bscale=20)
    for i in range(8):
        h = 1.15 + .95 * math.sin(PI * (i + .8) / 9)
        x = -2.4 + .64 * i
        o = K.tube("pal", [(x, 8.52, .55), (x + .01, 8.52, .55 + .3 * h), (x - .01, 8.52, .55 + .7 * h), (x + .02, 8.52, .55 + h)], .085, pale, None, [1.7, .95, .85, 1.0])
        o.scale.y, o.location.y = .05, 8.52 * .95
        ball(BRAS(), None, (x, 8.44, .55 + .55 * h), .028)
        K.tube("hok", [(x, 8.44, .55 + .55 * h), (x, 8.36, .53 + .55 * h), (x, 8.34, .60 + .55 * h)], .012, BRAS(), None)
    r = random.Random(4)
    for i in range(26):
        s = r.uniform(.06, .22)
        o = K.prim("cube", "rub", K.pbr("b_sfl", (.060, .046, .026), .9, bump=1., bscale=10), None, loc=(r.uniform(-4.5, 4.5), r.uniform(7.2, 8.3), .5 * s), scale=(s, s * .8, s * .6), rot=(r.uniform(-.4, .4), r.uniform(-.4, .4), r.uniform(0, 3)))
        o.modifiers.new("b", "BEVEL").width = .02
    AS = [(ball(K.pbr("b_ash", (.20, .19, .125), .95), None, (0, 0, -9), (.018, .006, .014)), r.uniform(-4.5, 4.5), r.random(), r.uniform(4.6, 8)) for _ in range(90)]
    b = clerk()
    OL = K.tube("oul", [(0, 0, .1 * i) for i in range(12)], .016, glow("b_oul", (1, .78, .40), 1.3), None)
    K.light("SPOT", (4.5, 3.0, 6.0), 900, (1, .82, .54), .5, (.2, 8.4, 1.4), angle=48)
    keylight(1.0, (0, 1.8, 1.7))

    def anim(t, lt, u):
        for o, x, p, y in AS:
            e = (.10 * t + p) % 1
            o.location = (x + .25 * math.sin(5 * e + 9 * p), y, 4.4 - 4.4 * e)
            o.rotation_euler = (3 * e, 5 * e, 0)
        q = ease(seg(u, .14, .62))
        x = -2.4 + .64 * 4
        h = 1.15 + .95 * math.sin(PI * 4.8 / 9)
        A.pts(OL, [(x - .13 + .02 * math.sin(3 * i / 11), 8.40, .55 + h * q * i / 11) for i in range(12)])
        up = .22 * ease(seg(u, .3, .6))
        bu(T, t, lt, b, -.85, 6.4, lerp(.75, .10, ease(seg(u, .74, .86))), z=up, look=(lerp(.7, 0, seg(u, .74, .86)), lerp(.2, -.6, seg(u, .74, .86))), wide=lerp(1.4, .8, seg(u, .7, .84)), brow=lerp(1.2, 1.5, seg(u, .7, .8)), tilt=.10 * seg(u, .74, .9), arms=(1.4, lerp(1.7, 2.45, q) - .9 * seg(u, .74, .86)), blink=lt - 1.0)
        dolly(ease(u), (.55, .9, 1.25), (-.15, 1.6, 1.55), (.0, 7.4, 1.35), (-.10, 7.4, 1.50), lerp(24, 25, u), (.03, -.03))
        return {}
    return anim


def s_leaf(S, T):
    """A single sheet of paper comes down slowly through the ash light, turns, turns; on it his drawing; Ziad catches it in both hands; the drawing opens its eyes and unfolds out of the sheet, step by step, into the customer as we know him."""
    P.air("dusk51", 1.1)
    hb(K.pbr("b_sfl", (.060, .046, .026), .9, bump=1., bscale=10), None, (0, 7, -.06), (12, 8, .05), bevel=0)
    for x, h, w in ((-4.6, 2.6, .5), (-3.2, 1.7, .4), (3.9, 2.2, .6), (5.3, 3.1, .45)):   # what is left standing: calm walls
        hb(K.pbr("b_rui", (.085, .060, .034), .95, bump=.5, bscale=8), None, (x, 11, h / 2), (w, .3, h / 2), bevel=.05)
        hb(glow("b_rsk", (.52, .23, .060), .5), None, (x, 10.68, h * .62), (.16, .01, .26), bevel=0)
    r = random.Random(9)
    AS = [(ball(K.pbr("b_ash", (.20, .19, .125), .95), None, (0, 0, -9), (.018, .006, .014)), r.uniform(-4.5, 4.5), r.random(), r.uniform(4.6, 9)) for _ in range(60)]
    SH = K.empty("sht", (0, 0, 0))
    hb(IVOR(), SH, (0, 0, 0), (.42, .004, .30), bevel=0)
    MI = Spino("croc", "short", "thin", par=SH)
    Sp = Spino("croc", "short", "thin")
    z = ziad((0, 0, 0))
    K.light("SPOT", (.5, 2.0, 7.0), 900, (1, .84, .56), .4, (0, 6, .8), angle=42)
    keylight(1.05, (0, 1.8, 1.7))

    def anim(t, lt, u):
        for o, x, p, y in AS:
            e = (.09 * t + p) % 1
            o.location = (x + .25 * math.sin(5 * e + 9 * p), y, 4.4 - 4.4 * e)
        d = seg(u, .0, .46)
        c = ease(seg(u, .40, .50))
        x = -.62 + 1.15 * math.sin(2.6 * PI * d) * (1 - d) ** .7
        z.location = (-1.35, 5.5, 0)
        zi(T, t, z, (lerp(.50, .82, c), lerp(-.34, -.32, c), lerp(1.45, 1.16, c), .1, .3), (lerp(.10, .30, c), -.42, lerp(1.35, 1.10, c), -.1, .3), 1, yaw=.40, pitch=lerp(-.25, .12, seg(u, .1, .5)), lean=.03, brows=.5, blink=lt - 1.4)
        gone = ease(seg(u, .56, .74))
        SH.location = (lerp(x, -.72, c), 5.02, lerp(3.4, 1.30, d ** .85))
        SH.rotation_euler = (.35 * math.sin(5 * PI * d) * (1 - c), .45 * math.sin(2.6 * PI * d + 1) * (1 - c), .3 * math.sin(3 * d) * (1 - c))
        MI.put(t, (-.10, -.012, -.17) if gone < .02 else (0, 0, -30), 0, .165, .05, (.5, .42, 0), 0, (0, 0), 1.0, 0 if u < .5 else 9, 1.0, .02)
        s = lerp(.165, 1.22, gone)
        Sp.put(t, (lerp(-.82, 1.35, gone), lerp(5.0, 6.1, gone), lerp(1.13, 0, gone) + .6 * math.sin(PI * gone)) if gone >= .02 else (0, 0, -30), 0, s, .04, (.55, .44, lerp(0, .02, gone)), 0, (lerp(0, -.7, seg(u, .8, .9)), .1), 1.1, lt - 5.2, 1.3, .08)
        dolly(ease(u), (-.6, .35, 1.65), (.25, -.05, 1.55), (-.55, 5.8, 1.85), (.55, 5.8, 1.35), lerp(26, 22, ease(u)), (.03, -.03))
        return {}
    return anim
