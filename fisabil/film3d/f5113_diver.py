"""FILM 51, scene 13: the quarrel that is not over.

Lines: 0 Z one team says: his bones are heavy like the bones of the penguin... so he is a diver! | 1 B a diver! where are his glasses? | 2 Z and one team says: his sail is heavy... and swimming is hard for him! | 3 B and how did he eat? | 4 Z he stands in the water like the heron... and waits! | 5 B he waits? and he is longer than a bus? and who does not see him?! | 6 Z then he strikes fast... and the fish is in his mouth! | 7 B and who is the winner? | 8 Z nobody! they are still arguing... and that is how science grows!"""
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
SOURCES = [(0, 0, "University of Cambridge"), (2, 2, "University of Chicago"), (4, 4, "University of Chicago")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dense)), dict(t0=w(1) - .3, f=live(s_mask)), dict(t0=w(2) - .3, f=live(s_heavy)), dict(t0=w(3) - .3, f=live(s_menu)),
            dict(t0=w(4) - .3, f=live(s_heron)), dict(t0=w(5) - .3, f=live(s_bus)), dict(t0=w(6) - .3, f=live(s_strike)), dict(t0=w(7) - .3, f=live(s_ring)),
            dict(t0=w(8) - .3, f=live(s_grows))]


def penguin(par=None):
    """A penguin, front to -y, .95 high; returns (E, [two wings], eyes)."""
    E = K.empty("pen", (0, 0, 0), par)
    dk = K.pbr("b_pdk", (.030, .040, .042), .45, coat=.5)
    V.lathe("pen", [(0, .02), (.16, .04), (.25, .20), (.26, .38), (.20, .60), (.13, .72), (0, .74)], dk, E, n=40)
    ball(IVOR(), E, (0, -.085, .34), (.19, .185, .28))
    ball(dk, E, (0, 0, .80), (.155, .150, .150))
    for q in (-1, 1):
        ball(MUST(), E, (q * .115, -.045, .75), (.055, .09, .07))
        ball(BRAS(), E, (q * .10, -.12, .025), (.075, .12, .025))
    K.prim("cone", "pen", BRAS(), E, loc=(0, -.20, .775), rot=(PI / 2, 0, 0), radius1=.036, radius2=.004, depth=.14, vertices=16)
    W = []
    for q in (-1, 1):
        w = K.empty("pew", (q * .21, 0, .58), E)
        ball(dk, w, (q * .035, 0, -.17), (.040, .10, .20))
        W.append((w, q))
    ey = Eyes(E, (0, -.135, .835), .50, .06)
    return E, W, ey


def s_dense(S, T):
    """Under the river: a hollow bone floats up like a balloon and pulls a gull feather behind it; the bone of the penguin and the bone of the customer sink like stones, two sand clouds; the penguin shoots past like an arrow, turns, salutes with a wing."""
    P.air("wate51", 1.5)
    h = dunes(0, 133, (1.5, 26), (-14, 14), .16, K.pbr("b_rbd", (.24, .24, .085), .95, bump=.9, bscale=9))
    r = random.Random(8)
    for i in range(16):
        K.tube("wed", [(-6 + .8 * i + .1 * math.sin(j + i), 9.5 + (i % 3), .28 * j) for j in range(6)], .05, (OLIV(), SKIN(), PETR())[i % 3], None, [1, .9, .8, .6, .4, .1])

    def bone(m, k, L=.9):
        E = K.empty("bne", (0, 0, 0))
        K.tube("bne", [(0, 0, -L / 2), (.02, 0, 0), (0, 0, L / 2)], .085 * k, m, E, [1.4, .8, 1.4])
        for z_ in (-L / 2, L / 2):
            for q in (-1, 1):
                ball(m, E, (q * .07 * k, 0, z_), (.09 * k, .085 * k, .09 * k))
        return E
    B1, B2, B3 = bone(IVOR(), .7, .7), bone(BONE(), .8, .55), bone(BONE(), 1.35, 1.15)
    # the cut end shows the inside: a tube, and two full ones
    for E, z_, k, full in ((B1, .35, .7, 0), (B2, .28, .8, 1), (B3, .58, 1.35, 1)):
        o = K.empty("cut", (0, -.080 * k, z_), E)
        cyl(K.pbr("b_cut", (.80, .66, .40), .7), o, (0, -.012, 0), .085 * k, .02, (PI / 2, 0, 0), n=40)
        if not full:
            cyl(INK(), o, (0, -.026, 0), .060 * k, .012, (PI / 2, 0, 0), n=40)
        else:
            for j in range(7):
                a = j * 2 * PI / 7
                ball(LEATHER(), o, (.045 * k * math.cos(a), -.024, .045 * k * math.sin(a)), .007 * k)
    PE, W, ey = penguin()
    PF = [(ball(DUNE(), None, (0, 0, -9), .05), i) for i in range(24)]
    BB = [(ball(K.pbr("b_bub", (.75, .85, .62), .05, alpha=.35, coat=1.), None, (0, 0, -9), .03), r.random(), r.random()) for _ in range(40)]
    keylight(1.35, (0, 1.4, 1.8))

    def anim(t, lt, u):
        f = .06 * math.sin(2.4 * t)
        B1.location, B1.rotation_euler = (-2.35 + f, 6.2, lerp(1.0, 3.9, ease(seg(u, .12, .9)))), (.1, .35 + .2 * math.sin(2 * t), 0)
        g2, g3 = seg(u, .16, .40) ** 2, seg(u, .30, .52) ** 2
        B2.location, B2.rotation_euler = (-.35, 6.0, lerp(3.6, h(-.35, 6.0) + .24, g2)), (.1, .25 + 1.1 * g2, 0)
        B3.location, B3.rotation_euler = (1.65, 6.2, lerp(4.2, h(1.65, 6.2) + .40, g3)), (.1, -.3 - .9 * g3, 0)
        for o, i in PF:
            c, t0 = ((-.35, .40), (1.65, .52))[i % 2]
            e = seg(u, t0, t0 + .22)
            a = i * .55
            o.location = (c + (.3 + .7 * e) * math.cos(a), 5.75, .10 + .7 * e * abs(math.sin(a))) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.03 + .05 * e * (1 - e) * 4,) * 3
        q = seg(u, .48, .80)
        th = 2 * PI * ease(q)
        c = Vector((.35 - 2.2 * math.cos(th) * (1 - .0), 5.4, 1.75 + .95 * math.sin(th)))
        if q >= 1:
            c = Vector((-1.85, 5.4, 1.75))
        s = seg(u, .80, .88)
        PE.location = c if u > .44 else (-7 + 11 * max(0, u - .20), 7.4, 2.7)
        PE.rotation_euler = (.12, lerp(PI / 2 - (th if q < 1 else 2 * PI) + PI / 2 + PI / 2, 2 * PI, ease(s)) if u > .44 else PI / 2, lerp(-.2, .35, s))
        PE.scale = (1.15,) * 3
        for w, d in W:
            w.rotation_euler = (0, -d * (.35 + .35 * math.sin(16 * t) * (s <= 0)) - (d > 0) * 2.0 * ease(s), 0)
        ey.put((.2, 0), 1.1, lt - 2.6, .4)
        for o, a, k in BB:
            e = (.45 * t + a) % 1
            o.location = (c.x + .3 * (k - .5) - .5 * e, 5.7, c.z - .2 + 1.4 * e) if u > .44 else (-4 + 9 * k, 6.5 + k, .2 + 3.4 * e)
            o.scale = (.014 + .024 * k,) * 3
        dolly(ease(u), (.45, .25, 1.35), (-.35, -.05, 1.85), (.05, 6, 1.55), (-.05, 6, 1.60), lerp(22, 22, u), (-.05, .05))
        return {}
    return anim


def s_mask(S, T):
    """The optician's shop of the lost property office: Burghi fits masks on the customer: tiny swimmer's goggles, a brass diving helmet that only fits his nose, at last two round windows from a ship with a strap; he sees himself in the mirror: eyes like plates."""
    P.air("offi51", 1.45)
    shelves(8.4, -6, 6, seed=131)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    Sp = Spino("croc", "short", "oar")
    gl = K.pbr("b_gls2", (.60, .74, .56), .05, alpha=.12, coat=1.)
    G1, G2, G3 = K.empty("go1", (0, 0, 0)), K.empty("go2", (0, 0, 0)), K.empty("go3", (0, 0, 0))
    for q in (-1, 1):
        ring(S0.TOM(), G1, (q * .055, 0, 0), .045, .012, (PI / 2, 0, 0))
        ring(BRAS(), G3, (q * .150, 0, 0), .150, .034, (PI / 2, 0, 0))
        cyl(gl, G3, (q * .150, 0, 0), .140, .010, (PI / 2, 0, 0), n=50)
        for j in range(8):
            a = j * PI / 4
            ball(COPP(), G3, (q * .150 + .150 * math.cos(a), -.034, .150 * math.sin(a)), .013)
    hb(LEATHER(), G3, (.40, .02, 0), (.13, .010, .045), (0, .12, 0), bevel=0)
    ball(BRAS(), G2, (0, 0, .24), (.27, .25, .27))
    cyl(BRAS(), G2, (0, 0, .02), .30, .07, n=50)
    ring(COPP(), G2, (0, -.235, .26), .125, .026, (PI / 2, 0, 0))
    cyl(INK(), G2, (0, -.225, .26), .115, .02, (PI / 2, 0, 0), n=40)
    b = clerk()
    # the mirror
    MR = K.empty("mir", (-3.0, 6.2, 0))
    MR.rotation_euler = (0, 0, .35)
    ring(BRAS(), MR, (0, 0, 1.55), .62, .055, (PI / 2, 0, 0)).scale = (1, 1.35, 1)
    ball(STEEL(), MR, (0, .02, 1.55), (.61, .015, .82))
    cyl(BRAS(), MR, (0, 0, .36), .035, .70, n=20)
    cyl(BRAS(), MR, (0, 0, .03), .32, .05, n=40)
    PF = [ball(IVOR(), None, (0, 0, -9), .1) for _ in range(10)]
    keylight(1.4, (0, 2.0, 1.6))

    def anim(t, lt, u):
        k = 0 if u < .24 else (1 if u < .50 else 2)
        nx = .05 * math.sin(9 * t) * (k == 1)
        H_ = Sp.put(t, (1.35, 6.2, .02), PI, 1.55, .06, (.50, .44, -.05 + nx), .3, (.0, -.1) if k < 2 else (.5 * math.sin(2 * t), .1), 1.0 + .55 * (k == 2), lt - 1.8, .9, .10, 0, None, ((.30, -.36), (.38, -.30)))
        def W(p):
            return Sp.E.matrix_basis @ (H_ + Vector(p))
        e = W((.055, -.16, .175))
        q = [ease(seg(u, a, a + .07)) for a in (.04, .28, .54)]
        G1.location = e + Vector((0, -.05, 1.6 * (1 - q[0]))) if k == 0 else (0, 0, -9)
        G1.scale = (1.5,) * 3
        G2.location = W((.86, 0, -.06)) + Vector((0, 0, 1.8 * (1 - q[1]) - .12)) if k == 1 else (0, 0, -9)
        G2.rotation_euler = (0, .3 + .1 * math.sin(9 * t), 0)
        G3.location = e + Vector((0, -.10, 1.8 * (1 - q[2]))) if k == 2 else (0, 0, -9)
        G3.scale = (1.05,) * 3
        st = max(math.sin(PI * seg(u, a - .04, a + .09)) for a in (.04, .28, .54))
        for i, o in enumerate(PF):
            en = max(seg(u, .23, .31) if u < .4 else 0, seg(u, .49, .57))
            a = i * 2 * PI / 10
            o.location = e + Vector((-.1 + .8 * en * math.cos(a), -.35, .55 * en * math.sin(a))) if 0 < en < 1 else (0, 0, -9)
            o.scale = (.15 * (1 - en) + .01,) * 3
        bu(T, t, lt, b, -1.45, 4.95, .45, z=.02 + .28 * st, look=(.6, .4), wide=1.2, brow=1.0, tilt=.07 * math.sin(4 * t), arms=(1.6, 1.9 + .8 * st), blink=lt - 2.2)
        dolly(ease(u), (.45, .45, 1.55), (-.75, .75, 1.65), (.10, 6, 1.40), (-.45, 6, 1.45), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_heavy(S, T):
    """On the river: a gust; the sail catches it like a real sail; the customer is pushed over the water backwards, leans, leans, plop, on his side; legs in the air, the sail lies on the water like a table; two ducks sit down on it."""
    P.air("rive51", 1.5)
    W_ = Sea(.6, (1.4, 20), (-12, 12), (120, 74))
    dunes(-.12, 35, (12.5, 26), (-14, 14), .35)
    for i, x in enumerate((-5.4, -3.6, 4.8, 6.4)):
        palm(None, (x, 13.5, -.1), 2.5, .14, i + 3)
    Sp = Spino("croc", "short", "oar")
    WN = [K.tube("wnd", [(0, 0, .1 * i) for i in range(9)], .014, IVOR(), None, [.1, .6, 1, 1, 1, 1, .9, .5, .1]) for _ in range(8)]
    DK = []
    for i in range(2):
        E = K.empty("duk", (0, 0, 0))
        m = (BRAS(), OLIV())[i]
        ball(m, E, (0, 0, .09), (.20, .12, .11))
        ball(m, E, (-.17, 0, .25), .085)
        ball(S0.TOM(), E, (-.27, 0, .235), (.05, .035, .015))
        DK.append((E, Eyes(E, (-.20, -.055, .29), .34, .045)))
    SP_ = [(ball(ICE(), None, (0, 0, -9), .05), i) for i in range(30)]
    z = ziad((0, 0, 0))
    hb(O.WOOD(1), None, (-3.7, 5.6, .30), (.95, .55, .05), bevel=.01)
    for x in (-4.4, -3.0):
        cyl(O.WOOD(0), None, (x, 5.25, .0), .06, .9, n=16)
    keylight(1.45, (0, 1.5, 1.9))

    def anim(t, lt, u):
        W_.put(t)
        g = ease(seg(u, .14, .40))
        fall = seg(u, .44, .58) ** 1.6
        x = lerp(-.2, 1.75, g)
        zz = float(W_.h(x, 6.2, t))
        lean = .12 * math.sin(3 * t) * (1 - g) + .30 * g * (1 - fall)
        a = -(lean + 1.42 * fall) - .03 * math.sin(2 * t) * (fall >= 1)
        Sp.put(t, (x, 6.2, zz - .42 + .28 * fall), PI, 1.42, 0, (.54, .44, -.05 + .3 * g), .3 + .5 * g, (.3, .4), 1.2 + .4 * g, lt - 1.4, 1.4 * g, .10, 0, None, ((.40 + .2 * math.sin(11 * t) * g, .0 + .2 * g), (.46, .10 - .2 * math.sin(11 * t) * g)), 0, 0, (.2 * math.sin(10 * t) * fall, -.2 * math.sin(10 * t) * fall))
        Sp.E.rotation_euler = (a, 0, 0) if False else (0, .0, 0)
        Sp.E.rotation_euler = (0, -a if True else 0, 0)
        for i, o in enumerate(WN):
            e = (1.1 * t + i * .37) % 1.6 - .3
            x0 = -5.5 + 10 * e
            zv = 1.2 + .33 * i
            A.pts(o, [(x0 + .24 * j, 5.7 + .12 * (i % 3), zv + .10 * math.sin(1.4 * j + 5 * t + i)) for j in range(9)] if u < .62 else [(0, 0, -9 - .1 * j) for j in range(9)])
        bpy.context.view_layer.update()
        for i, (E, ey) in enumerate(DK):
            q = seg(u, .68 + .07 * i, .82 + .07 * i)
            tg = Vector((x + (.55 + .55 * i) * 1.42, 5.9, zz + .55))
            E.location = Vector((-6 + i, 6.0, 3.6)).lerp(tg, ease(q)) + Vector((0, 0, .3 * math.sin(PI * q))) if q > 0 else (0, 0, -9)
            E.rotation_euler, E.scale = (0, .25 * math.sin(20 * t) * (0 < q < 1), 0), (1.15,) * 3
            ey.put((-.2, -.1), 1.1, lt - 3.2 - i * .3, .4)
        for o, i in SP_:
            e = seg(u, .55, .74)
            an = i * PI / 29
            o.location = (x + .9 + (1.0 + 1.0 * e) * math.cos(an), 5.5, zz + .1 + 4.6 * e * (1 - e) * math.sin(an)) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.07 * (1 - .6 * e),) * 3
        z.location = (-3.75, 5.55, .36)
        zi(T, t, z, (.44, -.28, 1.16 + .05 * math.sin(3 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.48, pitch=-.03, lean=.02 + .04 * g, brows=.9, blink=lt - 1.9)
        dolly(ease(u), (-.85, .15, 1.15), (.35, -.05, 1.55), (-.55, 6, 1.20), (.15, 6, 1.10), lerp(23, 22, u), (.05, -.05))
        return {}
    return anim


def s_menu(S, T):
    """A table for two in the river: cloth, candles, silver; Burghi as a waiter with a tray lifts the dome: one lonely little fish; the customer with a napkin round his neck tries knife and fork with his short arms; they never reach the plate."""
    P.air("dusk51", 1.55)
    W_ = Sea(.35, (1.4, 20), (-12, 12), (120, 74))
    dunes(-.12, 37, (12.5, 26), (-14, 14), .35)
    for i, x in enumerate((-5.6, -4.0, 5.2)):
        palm(None, (x, 13.5, -.1), 2.5, .14, i + 13)
    Sp = Spino("croc", "short", "oar")
    TB = K.empty("tbl", (-.75, 5.45, 0))
    V.lathe("tbl", [(.66, .22), (.63, .55), (.60, .72), (.58, .75), (0, .755)], K.pbr("b_tcl", (.62, .10, .035), .9, bump=.6, bscale=50), TB, n=60)
    cyl(O.WOOD(0), TB, (0, 0, .2), .10, .8, n=30)
    cyl(IVOR(), TB, (.10, -.05, .775), .24, .02, n=50)
    cyl(BRAS(), TB, (-.35, .10, .90), .030, .28, n=20)
    FM = ball(glow("b_cdl", (1, .62, .18), 2.0), TB, (-.35, .10, 1.10), (.025, .025, .055))
    K.light("POINT", (-1.1, 5.2, 1.35), 26, (1, .66, .28), .08)
    KN, FK = K.empty("knf", (0, 0, 0)), K.empty("frk", (0, 0, 0))
    hb(STEEL(), KN, (0, 0, .16), (.020, .006, .13), bevel=.003)
    hb(LEATHER(), KN, (0, 0, -.02), (.018, .014, .07), bevel=.006)
    hb(STEEL(), FK, (0, 0, .10), (.012, .006, .10), bevel=.002)
    for i in range(3):
        hb(STEEL(), FK, (-.03 + .03 * i, 0, .26), (.006, .005, .07), bevel=0)
    n, k = 16, 12
    X, Z_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    NP = K.mesh("nap", np.zeros((n * k, 3)), OK.grid(n, k), IVOR(), None)
    b = clerk()
    FI = K.empty("fis", (0, 0, 0))
    ball(BRAS(), FI, (0, 0, 0), (.12, .05, .065))
    K.mesh("fis", np.array([(.10, 0, 0), (.20, 0, .07), (.20, 0, -.07)]), [(0, 1, 2)], BRAS(), FI, smooth=False)
    ey = Eyes(FI, (-.06, -.045, .035), .28, .05)
    DM = K.empty("dom", (0, 0, 0))
    V.lathe("dom", [(.25, 0), (.245, .10), (.18, .22), (.08, .28), (0, .29)], STEEL(), DM, n=50)
    ball(BRAS(), DM, (0, 0, .315), .03)
    keylight(1.35, (0, 1.6, 1.8))

    def anim(t, lt, u):
        W_.put(t)
        re = .5 + .5 * math.sin(5.5 * t)
        rc = seg(u, .38, .46)
        H_ = Sp.put(t, (2.55, 6.1, -.30), PI, 1.42, .06 + .03 * re * rc, (.54, .50, -.28), .25, (-.1, -.5), 1.25, lt - 2.1, .7, .10, 0, None, ((.34 + .06 * re * rc, -.02), (.42 + .05 * (1 - re) * rc, .04)))
        c, s_ = math.cos(.06), math.sin(.06)
        for E, i, r_ in ((KN, 0, re), (FK, 1, 1 - re)):
            h_ = Vector((1.08 * c - .10 + (.34, .42)[i] + (.06, .05)[i] * r_ * rc, -.10 - .06 * i, .60 + .03 + 1.08 * s_ - .06 + (-.02, .04)[i]))
            E.location = Sp.E.matrix_basis @ h_
            E.rotation_euler = (.15, -1.0 + .3 * r_ * rc + .25 * i, 0)
        w = Sp.E.matrix_basis @ (H_ + Vector((-.16, -.22, -.24)))
        A.put(NP, np.stack([w.x + (.10 + .24 * Z_) * X, w.y + .02 * np.sin(6 * X), w.z - .52 * Z_ + .02 * np.sin(5 * X + 3 * t)], -1).reshape(-1, 3))
        op = ease(seg(u, .16, .28))
        TB.location.z = 0
        FI.location = (-.65, 5.38, .845 + TB.location.z + .10 * abs(math.sin(9 * t)) * (u > .6))
        FI.rotation_euler = (0, .15 * math.sin(7 * t), 0)
        ey.put((.3, .3), 1.3, lt - 2.6, .4)
        DM.location = (-.65 - .75 * op, 5.38, .79 + .72 * op + TB.location.z)
        DM.rotation_euler = (0, -.6 * op, 0)
        FM.scale = (.025, .025, .055 + .012 * math.sin(17 * t))
        bu(T, t, lt, b, -2.15, 5.55, .45, z=.05 + .02 * math.sin(2 * t), look=(.7, .2), wide=1.1, brow=.9, tilt=.08 * math.sin(2.5 * t), arms=(1.45, 1.75 + .75 * op), blink=lt - 1.5)
        dolly(ease(u), (-.45, .55, 1.55), (.25, .85, 1.50), (-.10, 6, 1.10), (.15, 6, 1.15), lerp(24, 25, u), (-.05, .05))
        return {}
    return anim


def heron(par=None, s=1.):
    """A grey-brown heron, beak to -x, 1.5 high: returns put(t, k) with k = how far the neck is bent."""
    E = K.empty("her", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("b_her", (.30, .32, .24), .8, bump=.6, bscale=28)
    ball(m, E, (.05, 0, .78), (.30, .13, .15), (0, .25, 0))
    ball(PETR(), E, (.12, -.02, .81), (.27, .13, .10), (0, .30, 0))
    for q in (-1, 1):
        K.tube("her", [(.06, q * .05, .66), (.10, q * .05, .36), (.04, q * .05, .0)], .013, MUST(), E)
    NK = K.tube("her", [(0, 0, .1 * i) for i in range(7)], .050, IVOR(), E, [1.3, 1, .85, .75, .7, .7, .8])
    HD = K.empty("hed", (0, 0, 0), E)
    ball(IVOR(), HD, (0, 0, 0), (.095, .060, .062))
    K.prim("cone", "her", MUST(), HD, loc=(-.24, 0, -.015), rot=(0, -PI / 2, 0), radius1=.032, radius2=.003, depth=.36, vertices=16)
    K.tube("her", [(.02, 0, .05), (.16, 0, .06), (.32, 0, -.02)], .014, INK(), HD, [1.2, .9, .2])
    ey = Eyes(HD, (-.035, -.045, .035), .36, .05)

    def put(loc, t, k=0., lt=9.):
        E.location = loc
        a = [(-.20, .84), (-.36, .92), (-.36, 1.06), (-.22, 1.16), (-.16, 1.28), (-.24, 1.40), (-.32, 1.42)]
        c = [(-.20, .84), (-.34, .84), (-.48, .80), (-.60, .72), (-.70, .62), (-.78, .50), (-.84, .40)]
        p = [(lerp(x, v, k), 0, lerp(y, w, k)) for (x, y), (v, w) in zip(a, c)]
        A.pts(NK, p)
        HD.location, HD.rotation_euler = p[-1], (0, -.9 * k + .02 * math.sin(2 * t), 0)
        ey.put((-.4, -.4), 1.0, lt, .4)
    return put


def s_heron(S, T):
    """Morning, shallow water like a mirror: a heron on two thin legs, beside it, ten times as big, the customer in the same pose: neck bent, one hand behind him, nothing moves; only the shadow of the sun wanders; a dragonfly sits down on his nose; one eye squints at it."""
    P.air("dusk51", 1.65)
    W_ = Sea(.16, (1.4, 20), (-12, 12), (120, 74))
    ball(glow("b_sun", (1, .56, .18), 1.35), None, (-3.0, 24, 3.0), 1.5)
    dunes(-.12, 39, (13, 26), (-14, 14), .30)
    r = random.Random(12)
    RE = []
    for i in range(34):
        x = r.choice((-1, 1)) * r.uniform(3.1, 6.2)
        y, hh = r.uniform(6.0, 9.0), r.uniform(.9, 1.9)
        o = K.tube("ree", [(x, y, -.1), (x, y, hh * .6), (x + .1, y, hh)], .020, OLIV(), None, [1.2, 1, .4])
        RE.append((o, x, y, hh, r.uniform(0, 6)))
        if i % 3 == 0:
            cyl(LEATHER(), None, (x + .06, y, hh * .84), .045, .24, n=14)
    Sp = Spino("croc", "short", "oar", real=True)
    HP = heron(None, 1.0)
    DF = K.empty("drf", (0, 0, 0))
    K.tube("drf", [(-.05, 0, 0), (.05, 0, .01), (.22, 0, .03)], .013, S0.TOM(), DF, [1.4, 1, .5])
    WG = [(ball(K.pbr("b_wng", (.85, .80, .55), .1, alpha=.35, coat=1.), DF, (.02 + .05 * (i // 2), (-1) ** i * .11, .02), (.028, .11, .004)), (-1) ** i) for i in range(4)]
    RG = [ring(IVOR(), None, (0, 0, -9), .3, .006) for _ in range(4)]
    keylight(1.35, (0, 1.6, 1.8))

    def anim(t, lt, u):
        W_.put(.5 * t)
        lnd = seg(u, .46, .62)
        k = ease(seg(u, .10, .30))
        H_ = Sp.put(.35 * t, (2.45, 6.6, -.18), PI, 1.50, .03, (lerp(.55, .40, k), lerp(.46, .20, k), lerp(-.05, -.42, k)), .0, (lerp(-.3, -.9, ease(lnd)), -.4), 1.0 + .35 * (lnd >= 1), lt - 2.2, .5 * (lnd >= 1), .03, 0, None, ((.12, -.34), (.18, -.30)))
        HP((-1.75, 6.0, -.06), t, .22 * k + .02 * math.sin(1.2 * t), lt - 1.6)
        nz = Sp.E.matrix_basis @ (H_ + Vector((.68 * math.cos(-.42) + .02, 0, .68 * math.sin(-.42) + .10)))
        fl = Vector((-3.4 + 1.2 * math.sin(3 * t), 5.6, 2.4 + .4 * math.sin(5 * t)))
        DF.location = fl.lerp(nz, ease(lnd))
        DF.scale = (1.5,) * 3
        for o, q in WG:
            o.rotation_euler = (q * (.25 + .35 * math.sin((40 if lnd < 1 else 4) * t)), 0, 0)
        for o, x, y, hh, f in RE:
            s_ = .06 * math.sin(1.1 * t + f)
            A.pts(o, [(x, y, -.1), (x + .4 * s_, y, hh * .6), (x + .1 + s_, y, hh)])
        for i, o in enumerate(RG):
            e = (.22 * t + i / 4) % 1
            o.location = ((-1.70, 2.35)[i % 2], (6.0, 6.5)[i % 2], .035)
            o.scale = ((.4 + 2.4 * e) * (1 + (i % 2)),) * 2 + (1 - e,)
        dolly(ease(u), (.35, -.35, 1.05), (-.15, .25, 1.35), (-.15, 6.2, 1.20), (.10, 6.2, 1.20), lerp(22, 23, u), (-.03, .03))
        return {}
    return anim


def s_bus(S, T):
    """A long yellow bus stops in the river beside him: he is longer; from every window a fish looks out with binoculars; the customer hides behind one thin reed and closes his eyes; Burghi measures both with a tape and lifts his cap."""
    P.air("rive51", 1.5)
    W_ = Sea(.35, (1.4, 20), (-14, 14), (120, 74))
    dunes(-.12, 41, (13, 26), (-16, 16), .35)
    for i, x in enumerate((-7.4, 7.2)):
        palm(None, (x, 13.0, -.1), 2.7, .14, i + 23)
    BU = K.empty("bus", (0, 0, 0))
    hb(MUST(), BU, (0, 0, .78), (1.95, .42, .50), bevel=.10)
    hb(S0.TOM(), BU, (0, -.425, .50), (1.93, .008, .05), bevel=0)
    hb(IVOR(), BU, (0, 0, 1.30), (1.85, .38, .03), bevel=.02)
    for i in range(5):
        hb(INK(), BU, (-1.45 + .62 * i, -.415, .98), (.25, .012, .19), bevel=.01)
        hb(IVOR(), BU, (-1.45 + .62 * i, -.408, .98), (.275, .010, .215), bevel=.01)
    hb(PETR(), BU, (1.62, -.425, .76), (.17, .010, .38), bevel=.01)
    ball(glow("b_hlt", (1, .80, .44), 1.6), BU, (-1.95, -.22, .52), (.04, .08, .08))
    WH = [cyl(INK(), BU, (x, -.36, .28), .27, .16, (PI / 2, 0, 0), n=40) for x in (-1.2, 1.1)]
    for w in WH:
        cyl(STEEL(), w, (0, 0, .085), .13, .01, n=30)
        hb(INK(), w, (0, 0, .095), (.11, .02, .004), bevel=0)
    FS = []
    for i in range(5):
        E = K.empty("fpa", (-1.45 + .62 * i, -.47, .95), BU)
        m = (LAVA(), OLIV(), COPP(), BRAS(), PETR())[(3 * i) % 5]
        ball(m, E, (0, 0, 0), (.15, .05, .12))
        ball(m, E, (0, .02, .13), (.05, .012, .06))
        for q in (-1, 1):
            cyl(INK(), E, (q * .055, -.09, .035), .042, .11, (PI / 2, 0, 0), n=20)
            cyl(glow("b_len", (.95, .72, .30), .7), E, (q * .055, -.148, .035), .033, .006, (PI / 2, 0, 0), n=20)
            ball(m, E, (q * .13, -.06, -.01), (.05, .03, .025))
        FS.append((E, i))
    Sp = Spino("croc", "short", "oar", real=True)
    RD = K.tube("ree", [(0, 0, 0), (0, 0, .5), (0, 0, 1)], .030, OLIV(), None, [1.2, 1, .4])
    cyl(LEATHER(), None, (0, 0, -9), .05, .3)
    b = clerk()
    TP = hb(MUST(), None, (0, 0, -9), (1, .004, .035), bevel=0)
    keylight(1.45, (0, 1.6, 2.0))

    def anim(t, lt, u):
        W_.put(t)
        q = ease(seg(u, 0, .24))
        BU.location = (lerp(8.6, 1.55, q), 8.6, .02 + .03 * math.sin(3 * t))
        BU.rotation_euler = (0, .05 * math.sin(PI * seg(u, .18, .30)), 0)
        BU.scale = (1.15,) * 3
        for w in WH:
            w.rotation_euler = (PI / 2, 0, 0)
            w.rotation_euler.rotate_axis("Z", 3.7 * BU.location.x)
        for E, i in FS:
            e = ease(seg(u, .24 + .03 * i, .32 + .03 * i))
            E.location.z = lerp(.70, .97, e) + .012 * math.sin(6 * t + i)
            E.location.y = lerp(-.30, -.47, e)
            E.rotation_euler = (.25 * e, 0, .15 * math.sin(2 * t + i))
        hd = ease(seg(u, .34, .46))
        Sp.put(t, (1.75, 6.3, -.26), PI, 1.62, .03, (lerp(.55, .30, hd), lerp(.46, .44, hd), lerp(-.05, .55, hd)), 0, (-.2, .5), lerp(1.2, .55, hd), lt - 1.5 if u < .4 else (.05 if (1.2 * t) % 1 < .5 else 9), .9, .05, 0, None, ((lerp(.2, .10, hd), lerp(-.30, .10, hd)), (lerp(.26, .16, hd), lerp(-.26, .16, hd))))
        rx = lerp(-6, -.55, ease(seg(u, .34, .44)))
        A.pts(RD, [(rx, 5.7, -.1), (rx + .02 * math.sin(3 * t), 5.7, 1.3), (rx + .08 * math.sin(3 * t), 5.7, 2.7)])
        k = seg(u, .46, .76)
        bx = lerp(-3.0, -2.6, k)
        bu(T, t, lt, b, bx, 4.9, .45, z=.02 + .03 * math.sin(3 * t), look=(.8, .3), wide=1.3 + .3 * (u > .7), brow=1.1, tilt=.08 * math.sin(4 * t), arms=(1.6, lerp(1.6, 2.2, seg(u, .72, .80))), blink=lt - 1.7)
        ln = 2.75 * ease(k)
        TP.location, TP.scale = (bx + .55 + ln, 4.95, .74) if k > 0 else (0, 0, -9), (max(.01, ln), .004, .035)
        dolly(ease(u), (-.35, -.35, 1.35), (.15, -.95, 2.05), (-.05, 6.4, 1.20), (.05, 6.4, 1.15), lerp(22, 22, u), (.04, -.04))
        return {}
    return anim


def s_strike(S, T):
    """Half under, half above the water: a fat fish swims without a care; from above two jaws like tongs; zack; the water jumps up as a crown; when it falls the fish looks out of his mouth like a cigar without smoke; the heron claps its wings."""
    P.air("rive51", 1.55)
    dunes(-1.4, 43, (3.4, 26), (-14, 14), .20, K.pbr("b_rbd", (.24, .24, .085), .95, bump=.9, bscale=9))
    n, m = 110, 24
    X, Y = np.meshgrid(np.linspace(-8, 8, n), np.linspace(4.4, 16, m))
    SF = K.mesh("srf", np.stack([X, Y, 0 * X + .75], -1).reshape(-1, 3), OK.grid(n, m), M0.WAT(), None)
    FR = K.mesh("frt", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("b_wfr", (.10, .28, .14), .06, alpha=.30, coat=1.), None)
    r = random.Random(4)
    WD = []
    for i in range(18):
        o = K.tube("wed", [(0, 0, .1 * j) for j in range(6)], .035, (OLIV(), SKIN())[i % 2], None, [1, .9, .8, .6, .4, .1])
        WD.append((o, r.uniform(-5, 5), r.uniform(6.6, 8.5), r.uniform(.6, 1.4), r.uniform(0, 6)))
    Sp = Spino("croc", "short", "oar", real=True)
    FI = K.empty("fat", (0, 0, 0))
    ball(LAVA(), FI, (0, 0, 0), (.36, .13, .20))
    ball(BRAS(), FI, (-.02, -.02, -.07), (.30, .125, .12))
    TA = K.mesh("fat", np.array([(.30, 0, 0), (.58, 0, .19), (.50, 0, 0), (.58, 0, -.19)]), [(0, 1, 2), (0, 2, 3)], S0.TOM(), FI, smooth=False)
    K.mesh("fat", np.array([(-.12, 0, .16), (.18, 0, .15), (.12, 0, .31)]), [(0, 1, 2)], S0.TOM(), FI, smooth=False)
    ey = Eyes(FI, (-.19, -.115, .06), .62, .10)
    HP = heron(None, .95)
    DR = [(ball(ICE(), None, (0, 0, -9), .05), i, r.uniform(.6, 1.3)) for i in range(46)]
    z = ziad((0, 0, 0))
    hb(O.WOOD(1), None, (-3.55, 5.3, .92), (.75, .45, .05), bevel=.01)
    cyl(O.WOOD(0), None, (-3.15, 5.1, .0), .06, 1.8, n=16)
    keylight(1.45, (0, 1.6, 2.0))

    def anim(t, lt, u):
        hit = .46
        w = .45 * math.exp(-5 * max(0, u - hit)) * (u > hit)
        ZZ = .75 + .04 * np.sin(1.6 * X + 1.7 * t) + w * np.sin(3.2 * np.abs(X + .4) - 16 * t) * np.exp(-.5 * np.abs(X + .4))
        A.put(SF, np.stack([X, Y, ZZ], -1).reshape(-1, 3))
        A.put(FR, np.stack([np.stack([X[0], 0 * X[0] + 4.38, 0 * X[0] - 1.5], -1), np.stack([X[0], 0 * X[0] + 4.38, ZZ[0]], -1)]).reshape(-1, 3))
        for o, x, y, hh, f in WD:
            A.pts(o, [(x + .10 * j * math.sin(1.6 * t + f - .5 * j) * .7, y, -1.4 + hh * j / 5) for j in range(6)])
        dn, up = seg(u, .40, hit) ** 2, ease(seg(u, .56, .74))
        k = dn * (1 - up)
        ang = lerp(-.42, -.95, k) + .85 * up
        jw = seg(u, .36, .42) * (1 - seg(u, .455, .475)) + .42 * (u > .475)
        H_ = Sp.put(.4 * t, (2.75, 6.2, -.62), PI, 1.55, .03 - .10 * k, (lerp(.42, .55, max(k, up)), lerp(.42, -.10, k) + .10 * up, ang), jw, (-.2, -.5 if u < .5 else .4), 1.3, lt - 1.2, -.7 if u < .5 else .9, .06, 0, None, ((.20, -.30), (.26, -.26)))
        mo = Sp.E.matrix_basis @ (H_ + Vector((.62 * math.cos(ang) + .05 * math.sin(ang), -.10, .62 * math.sin(ang) - .11 * math.cos(ang))))
        fx = Vector((lerp(-3.2, -.35, seg(u, 0, hit)), 5.9, .14 + .08 * math.sin(3 * t)))
        q = seg(u, hit - .005, hit + .03)
        FI.location = fx.lerp(mo, q)
        FI.rotation_euler = (0, lerp(.0, .2 + .15 * math.sin(14 * t), q), 0)
        FI.scale = ((-1 if q <= 0 else 1) * 1.05, 1.05, 1.05)
        TA.rotation_euler = (0, 0, .5 * math.sin(12 * t))
        ey.put((.3, .1) if u < hit else (.0, .6), 1.0 + .7 * (u > hit), lt - .9, .4 + (u > hit))
        for o, i, v in DR:
            e = seg(u, hit, hit + .24 * v)
            a = i * 2.4
            o.location = (-.45 + 1.7 * e * math.cos(a) * v, 5.4 + .4 * math.sin(a), .75 + 5.8 * v * e * (1 - e)) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.065 * (1 - .5 * e) * (.5 + .5 * v),) * 3
        HP((-1.75, 7.4, .42), t, .1, lt - 1.8)
        z.location = (-3.65, 5.3, .97)
        zi(T, t, z, (.40, -.30, 1.10 + .25 * seg(u, .48, .56), .1, .3), (-.40, -.30, 1.05 + .25 * seg(u, .48, .56), -.1, .3), 1, yaw=.48, pitch=.06 * (u < .5), lean=.03, brows=1.0, blink=lt - 2.1)
        dolly(ease(u), (-.55, -.25, .75), (.15, .05, 1.35), (-.40, 6, .85), (.10, 6, 1.25), lerp(22, 23, u), (.03, -.05))
        return {}
    return anim


def s_ring(S, T):
    """A boxing ring on the sand under lamps: in the red corner a professor with a snorkel, in the green corner one with rubber boots; both hold boxing gloves made of books; Burghi as referee pulls down the microphone, wants to lift a hand: whose? his arms go up, down, crosswise."""
    P.air("nite51", 1.6)
    dunes(0, 135, (1.5, 26), (-14, 14), .08, K.pbr("b_dnn", (.16, .095, .040), .95, bump=.8, bscale=12))
    stars(160, 7, (22, 38))
    hb(LEATHER(), None, (0, 6.4, .20), (2.75, 1.5, .20), bevel=.03)
    hb(K.pbr("b_mat", (.52, .40, .22), .95, bump=.4, bscale=40), None, (0, 6.4, .405), (2.65, 1.4, .012), bevel=0)
    for x in (-2.6, 2.6):
        for y in (5.05, 7.75):
            cyl((S0.TOM(), OLIV())[x > 0], None, (x, y, 1.0), .075, 1.25, n=30)
            ball(BRAS(), None, (x, y, 1.66), .085)
    for z_ in (.85, 1.17, 1.49):
        A.pts(K.tube("rpp", [(0, 0, .1 * i) for i in range(3)], .022, MUST(), None), [(-2.6, 7.75, z_), (0, 7.78, z_ - .03), (2.6, 7.75, z_)])
        for x in (-2.6, 2.6):
            A.pts(K.tube("rpp", [(0, 0, .1 * i) for i in range(3)], .022, MUST(), None), [(x, 5.05, z_), (x, 6.4, z_ - .03), (x, 7.75, z_)])
    for i in range(4):
        x = -2.1 + 1.4 * i
        K.tube("lmp", [(x, 6.6, 3.4), (x, 6.6, 5.0)], .012, INK(), None)
        V.lathe("lmp", [(.34, 0), (.10, .20), (.05, .26), (0, .26)], PETR(), None, n=40).location = (x, 6.6, 3.2)
        ball(glow("b_lmp", (1, .70, .30), 1.3), None, (x, 6.6, 3.22), .11)
    K.light("AREA", (0, 5.8, 3.6), 260, (1, .78, .48), 3.0, (0, 6.2, .8))
    p1, p2 = person("expert1", False, False, 1.12), person("curator", False, False, 1.12)
    GV = []
    for f, m in ((p1, S0.TOM()), (p2, OLIV())):
        for _ in (0, 1):
            E = K.empty("glv", (0, 0, 0))
            hb(m, E, (0, 0, 0), (.15, .11, .125), bevel=.015)
            hb(IVOR(), E, (.012, 0, 0), (.148, .095, .108), bevel=0)
            GV.append((f, E, _))
    # the snorkel mask of the diver
    MK = K.empty("msk", (0, -.215, .10), p1.H)
    ring(S0.TOM(), MK, (0, 0, .02), .175, .024, (PI / 2, 0, 0))
    K.tube("snk", [(.03, -.03, -.13), (.22, -.02, -.15), (.27, .02, .05), (.27, .02, .46)], .024, S0.TOM(), MK)
    ball(BRAS(), MK, (.27, .02, .47), (.035, .035, .025))
    b = clerk()
    MI = K.empty("mic", (0, 0, 0))
    K.tube("mic", [(0, 0, .10), (0, 0, 3.6)], .010, INK(), MI)
    ball(STEEL(), MI, (0, 0, .02), (.07, .07, .11))
    ring(BRAS(), MI, (0, 0, .03), .072, .012)
    keylight(1.2, (0, 1.8, 1.8))

    def anim(t, lt, u):
        for i, (f, sd) in enumerate(((p1, -1), (p2, 1))):
            c = 4.6 * t + 2.4 * i
            f.R.location, f.R.rotation_euler.z = (sd * (1.55 + .12 * math.sin(c / 2)), 6.4, .42 + .07 * abs(math.sin(c))), -sd * .75
            f.pose(t, (-.6 * sd, .1), .6, -.7, 0, .05, .05 * math.sin(c), .05, .6 * abs(math.sin(9 * t + i)), lt - 1.3 - i * .5, a=(.26, -.40, .84 + .12 * math.sin(c)), b=(-.26, -.40, .84 - .12 * math.sin(c)))
        bpy.context.view_layer.update()
        for f, E, k in GV:
            sd = 0 if f is p1 else 1
            c = 4.6 * t + 2.4 * sd
            E.location = f.B.matrix_world @ Vector(((.26, -.26)[k], -.50, .86 + (.12, -.12)[k] * math.sin(c)))
            E.rotation_euler = (0, .2 * math.sin(c + k), f.R.rotation_euler.z)
        m = ease(seg(u, .06, .26))
        MI.location = (.36, 5.75, lerp(3.8, 1.72, m) + .02 * math.sin(4 * t))
        a = math.sin(5 * t)
        q = seg(u, .40, .50)
        bu(T, t, lt, b, 0, 6.1, .0, z=.44 + .05 * abs(math.sin(5 * t)) * q, look=(.8 * (1 if a > 0 else -1) * q, .1), wide=1.35, brow=1.2, tilt=.10 * a * q, arms=(lerp(1.6, 1.9 + .75 * a, q), lerp(2.2, 1.9 - .75 * a, q)), blink=lt - 1.8)
        dolly(ease(u), (-.65, .35, 1.15), (.45, .75, 1.65), (-.05, 6.3, 1.45), (.05, 6.3, 1.45), lerp(23, 25, u), (-.06, .06))
        return {}
    return anim


def s_grows(S, T):
    """The two quarrel over a flower pot; every speech bubble bursts into drops and waters it; a plant shoots up: leaves, a trunk of bones, big flowers in the shape of gears and eyes; it lifts Ziad on a leaf, he waves from above; the two do not notice."""
    P.air("sand51", 1.6)
    dunes(0, 137, (1.5, 26), (-14, 14), .08, K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6))
    p1, p2 = person("expert1", False, False, 1.05), person("curator", False, False, 1.05)
    V.lathe("pot", [(0, 0), (.32, 0), (.42, .46), (.48, .47), (.48, .58), (.40, .58), (.40, .52), (0, .52)], K.pbr("b_trc", (.52, .20, .070), .8), None, n=50).location = (0, 6.2, 0)
    ST = K.tube("plt", [(0, 0, .1 * i) for i in range(12)], .10, OLIV(), None, [1.2 - .07 * i for i in range(12)])
    LV = []
    for i in range(9):
        E = K.empty("lea", (0, 0, 0))
        n, m = 16, 7
        X, Y = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m))
        K.mesh("lea", np.stack([X, .26 * Y * np.sin(PI * X) ** .8, .30 * X - .42 * X ** 2 - .10 * np.abs(Y) * np.sin(PI * X)], -1).reshape(-1, 3), OK.grid(n, m), (OLIV(), SKIN())[i % 2], E)
        LV.append((E, .16 + .085 * i, (-1) ** i, .35 * math.sin(2 * i)))
    FL = []
    for i in range(5):
        E = K.empty("flo", (0, 0, 0))
        m = (MUST(), LAVA(), IVOR(), BRAS(), S0.TOM())[i]
        for j in range(8):
            a = j * PI / 4
            hb(m, E, (.22 * math.cos(a), 0, .22 * math.sin(a)), (.085, .03, .055), (0, -a, 0), bevel=.02)
        cyl(m, E, (0, 0, 0), .19, .07, (PI / 2, 0, 0), n=40)
        cyl((LEATHER(), BONE())[i % 2], E, (0, -.045, 0), .10, .03, (PI / 2, 0, 0), n=30)
        FL.append((E, .58 + .10 * i, (-1) ** (i // 1)))
    bm = K.pbr("b_bbl", (.80, .68, .44), .6)
    BL = []
    for i in range(8):
        E = K.empty("bbl", (0, 0, 0))
        ball(bm, E, (0, 0, 0), (.30, .04, .19))
        K.mesh("bbl", np.array([(-.10, 0, -.12), (.06, 0, -.16), (-.16, 0, -.32)]), [(0, 1, 2)], bm, E, smooth=False)
        hb(((S0.TOM(), OLIV())[i % 2]), E, (0, -.045, .04), (.17, .004, .016), bevel=0)
        hb(((S0.TOM(), OLIV())[i % 2]), E, (-.04, -.045, -.04), (.12, .004, .016), bevel=0)
        BL.append((E, i))
    DR = [(ball(ICE(), None, (0, 0, -9), .04), i) for i in range(40)]
    z = ziad((0, 0, 0))
    keylight(1.45, (0, 1.6, 2.0))

    def anim(t, lt, u):
        G = ease(seg(u, .06, .86))
        H = .15 + 3.15 * G
        pt = lambda q: Vector((.30 * math.sin(3.1 * q) * G + .05 * math.sin(1.4 * t + 3 * q) * q, 6.2, .50 + H * q))          # noqa: E731
        A.pts(ST, [pt(i / 11) for i in range(12)])
        for E, q, d, yw in LV:
            k = ease((G - q * .8) / .25) if G > q * .8 else 0
            E.location = pt(q)
            E.scale = (max(.001, 1.15 * k) * d, max(.001, 1.15 * k), max(.001, 1.15 * k))
            E.rotation_euler = (0, .10 * math.sin(2 * t + 5 * q), -.45 + yw)
        for E, q, d in FL:
            k = ease(seg(G, .55 + .07 * (q - .58) * 6, .70 + .07 * (q - .58) * 6))
            p = pt(q)
            E.location = p + Vector((d * .34 * (q < .95), -.20, .10))
            E.scale = (max(.001, 1.0 * k),) * 3
            E.rotation_euler = (.1, .8 * t * d, 0)
        for i, (f, sd) in enumerate(((p1, -1), (p2, 1))):
            c = 7 * t + 2 * i
            f.R.location, f.R.rotation_euler.z = (sd * 1.85, 6.0, .03 * abs(math.sin(c))), -sd * .85
            f.pose(t, (-.6 * sd, .1), .5, -.8, 0, .04 * math.sin(c), 0, .10, .7 * abs(math.sin(1.4 * c)), lt - 1.1 - .6 * i, a=(.36, -.38, .92 + .20 * math.sin(c)), b=(-.30, -.36, .72 - .10 * math.sin(c)))
        for E, i in BL:
            e = (.55 * t + i / 8 * 2.2) % 2.2
            sd = -1 if i % 2 else 1
            q = seg(e, 0, .8)
            E.location = Vector((sd * 1.65, 5.5, 1.75)).lerp(Vector((sd * .28, 5.6, 1.35)), q) + Vector((0, 0, .5 * math.sin(PI * q))) if 0 < e < .8 else (0, 0, -9)
            E.scale = ((1 if sd > 0 else -1) * min(1, 6 * q), min(1, 6 * q), min(1, 6 * q))
        for o, i in DR:
            e = (.9 * t + (i % 8) / 8 + .013 * i) % 1
            a = i * 2.4
            o.location = (.30 * math.cos(a), 5.75 + .25 * math.sin(a), 1.25 - .75 * e * e)
            o.scale = (.018 + .012 * (i % 3),) * 3
        lp = pt(LV[6][1]) if G > .75 else None
        zz = lerp(0, 1, ease(seg(u, .60, .86)))
        if lp is not None:
            LV[6][0].scale = (1.45, 1.45, 1.0)
        q = pt(LV[6][1])
        z.location = Vector((.0, 7.3, .02)) if zz <= 0 else Vector((lerp(.95, 1.00, zz), 6.05, lerp(-2.2, q.z + .02, zz)))
        if zz <= 0:
            z.location = (0, 0, -9)
        z.scale = (.72,) * 3
        zi(T, t, z, (.40, -.24, 1.34 + .10 * math.sin(6 * t), .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.15, pitch=.10, lean=.0, brows=1.0, blink=lt - 3.1)
        dolly(ease(u), (.45, .85, 1.25), (-.25, -.55, 2.25), (0, 6.2, 1.15), (.05, 6.2, 1.90), lerp(24, 22, u), (.03, -.03))
        return {}
    return anim
