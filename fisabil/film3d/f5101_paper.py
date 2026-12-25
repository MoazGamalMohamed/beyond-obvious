"""FILM 51, scene 1: a customer of paper.

Lines: 0 B Ziad! we have a customer... a dinosaur made of paper! | 1 Z do not be afraid! this is the lost property office... and every customer matters! | 2 B did you lose your umbrella, sir? | 3 Z he is pointing at himself, Burghi! | 4 B he has lost himself?! that is not on the shelves! | 5 Z write down: all his bones are lost! | 6 B all of them?! and when? | 7 Z twice! once in the sand... and once in the fire! | 8 B lost twice?! this is the strangest customer in history!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_door)), dict(t0=w(1) - .3, f=live(s_ladder)), dict(t0=w(2) - .3, f=live(s_umbrella)), dict(t0=w(3) - .3, f=live(s_self)),
            dict(t0=w(4) - .3, f=live(s_search)), dict(t0=w(5) - .3, f=live(s_write)), dict(t0=w(6) - .3, f=live(s_hollow)), dict(t0=w(7) - .3, f=live(s_twice)),
            dict(t0=w(8) - .3, f=live(s_bow))]


def umb(m, par=None, loc=(0, 0, 0), s=1.):
    """An open umbrella on its stick, root at the handle; returns (E, canopy)."""
    E = K.empty("umo", loc, par)
    E.scale = (s,) * 3
    K.tube("umo", [(.05, 0, -.02), (.02, 0, -.06), (0, 0, 0), (0, 0, .4), (0, 0, .80)], .014, O.WOOD(2), E)
    C = K.empty("umc", (0, 0, .80), E)
    n, k = 40, 9
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    r = .46 * q * (1 - .06 * np.abs(np.sin(4 * a)) * q)
    K.mesh("umo", np.stack([r * np.cos(a), r * np.sin(a), .03 - .24 * q ** 2.1 + .02 * np.abs(np.sin(4 * a)) * q], -1).reshape(-1, 3), OK.grid(n, k), m, C)
    ball(BRAS(), C, (0, 0, .05), .018)
    return E, C


def s_door(S, T):
    """Night rain on a glass door with a brass handle; a shadow with a sail grows behind it; the door flies open, and a long paper snout, a neck, one eye, come in over the counter and drip ink; Burghi with the green eye shade goes stiff."""
    P.air("offi51", 1.15)
    shelves(8.4, -6.4, -1.0, seed=2, back=False)
    shelves(8.4, 3.0, 7.8, seed=3, back=False)
    for x, w, zz, hh in ((-4.6, 3.76, 2.6, 2.9), (6.6, 3.76, 2.6, 2.9), (1.0, 1.84, 4.45, 1.0)):
        hb(K.pbr("b_wal", (.13, .080, .032), .85, bump=.3, bscale=6), None, (x, 8.72, zz), (w, .05, hh), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    for q in (-1, 1):
        hb(O.WOOD(0), None, (1.0 + q * 1.75, 8.3, 1.7), (.09, .10, 1.7), bevel=.02)
    hb(O.WOOD(0), None, (1.0, 8.3, 3.42), (1.84, .10, .09), bevel=.02)
    hb(glow("b_out", (.040, .16, .125), .9), None, (1.0, 12.5, 2.2), (5.5, .05, 3.4), bevel=0)
    ball(glow("b_mo5", (1, .80, .44), 1.2), None, (2.0, 12.2, 3.0), .30)
    DO = []
    for q in (-1, 1):
        E = K.empty("dor", (1.0 + q * 1.66, 8.3, 0))
        for w in (0, 1):
            hb(O.WOOD(2), E, (-q * (.05 + 1.50 * w), 0, 1.66), (.07, .04, 1.64), bevel=.01)
        for zz in (.12, 1.2, 3.2):
            hb(O.WOOD(2), E, (-q * .80, 0, zz), (.78, .04, .09), bevel=.01)
        hb(K.pbr("b_gls", (.60, .74, .56), .05, alpha=.10, coat=1.), E, (-q * .80, 0, 2.15), (.72, .012, 1.0), bevel=0)
        ball(BRAS(), E, (-q * 1.46, -.09, 1.25), .06)
        DO.append((E, q))
    counter(5.0, 1.55, .78, -1.15)
    Sp = Spino("croc", "short", "thin")
    RN = rain(90, 3, ((-1.2, 3.2), (9.3, 11.8), (0, 3.6)))
    b = clerk()
    INKD = [(ball(INK(), None, (0, 0, -9), .03), i / 5) for i in range(5)]
    LP = K.empty("lmp", (-.9, 5.6, 2.75))
    K.prim("cone", "lmp", S0.SHADE(), LP, radius1=.30, radius2=.06, depth=.22, vertices=50)
    ball(glow("b_blb", (1, .78, .40), 2.6), LP, (0, 0, -.10), .09)
    K.tube("lmp", [(0, 0, .1), (0, 0, 2)], .010, INK(), LP)
    K.light("POINT", (-.9, 5.3, 2.4), 130, (1, .80, .48), .15)
    keylight(1.1, (0, 2.6, 1.5))

    def anim(t, lt, u):
        RN(t)
        op = ease(seg(u, .24, .34))
        for E, q in DO:
            E.rotation_euler = (0, 0, q * 1.75 * op + .02 * math.sin(20 * t) * math.exp(-8 * max(0, u - .34)) * (u > .34))
        go = ease(seg(u, .26, .74))
        x, y = lerp(3.6, 2.05, go), lerp(10.4, 6.9, go)
        H_ = Sp.put(t, (x, y, 0), PI + .22, 1.42, .06, (lerp(.35, .72, go), lerp(.25, .52, go), -.10 + .05 * math.sin(2 * t)), .25 * seg(u, .7, .8), (.2, -.3), 1.1, lt - 3.3, 1.2, .08, 0, 7 * t if .26 < u < .74 else None)
        w = Sp.E.matrix_basis @ (H_ + Vector((.6, 0, -.08)))
        for o, p in INKD:
            e = (.9 * t + p) % 1
            o.location = (w.x + .1 * math.sin(9 * p), w.y - .05, w.z - 1.3 * e * e) if u > .72 else (0, 0, -9)
            o.scale = (.018, .018, .028)
        j = seg(u, .36, .42)
        bu(T, t, lt, b, -1.55 - .12 * j, 5.65, .55 * j, z=.42 + .30 * math.sin(PI * j), look=(lerp(-.3, .85, j), lerp(-.5, .45, j)), wide=.9 + .6 * j, brow=lerp(.1, 1.3, j), tilt=-.12 * j + .03 * math.sin(14 * t) * j, nod=.1 * (1 - j), arms=(1.5 + .8 * j, 1.5 + .7 * j), blink=lt - 1.)
        LP.rotation_euler = (0, .10 * math.sin(2 * t) * (1 + go), 0)
        dolly(ease(u), (-.95, .45, 1.35), (.35, -.15, 1.70), (-.25, 7, 1.35), (.10, 7, 1.50), lerp(25, 23, u), (-.05, .05))
        return {}
    return anim


def s_ladder(S, T):
    """The whole office in one sweep: shelves up to the ceiling, a brass rail; Ziad glides in on a rolling ladder past clocks and tubas, one hand out in welcome; the paper dinosaur between the shelves tries to be small; his tail sweeps down a hat."""
    P.air("offi51", 1.25)
    shelves(8.2, -7.2, 7.2, seed=7, rows=(.45, 1.1, 1.75, 2.4, 3.05, 3.7))
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    cyl(BRAS(), None, (0, 7.80, 3.55), .03, 14, (0, PI / 2, 0))
    LD = K.empty("lad", (0, 0, 0))
    for q in (-1, 1):
        K.tube("lad", [(q * .24, 7.05, .06), (q * .22, 7.78, 3.6)], .032, O.WOOD(2), LD)
        cyl(BRAS(), LD, (q * .24, 7.03, .06), .07, .04, (0, PI / 2, 0))
    for i in range(10):
        cyl(O.WOOD(1), LD, (0, 7.08 + .072 * i, .35 + .35 * i), .020, .46, (0, PI / 2, 0))
    Sp = Spino("croc", "short", "thin")
    z = ziad((0, 0, 0))
    b = clerk()
    HA = K.empty("hat", (0, 0, 0))
    V.lathe("hat", [(.19, .0), (.19, .012), (.115, .02), (.105, .14), (0, .15)], S0.TOM(), HA, n=36)
    for x in (-2.6, 0, 2.6):
        E = K.empty("lmp", (x, 5.8, 3.2))
        K.prim("cone", "lmp", S0.SHADE(), E, radius1=.26, radius2=.05, depth=.20, vertices=50)
        ball(glow("b_blb", (1, .78, .40), 2.6), E, (0, 0, -.09), .08)
        K.tube("lmp", [(0, 0, .1), (0, 0, 2)], .010, INK(), E)
    keylight(1.2, (0, 2.6, 1.8))

    def anim(t, lt, u):
        g = ease(seg(u, .0, .46))
        x = lerp(-4.2, -1.55, g)
        LD.location.x = x
        z.location = (x, 6.72, .95)
        we = seg(u, .42, .52)
        zi(T, t, z, (lerp(.36, .62, we), -.34, lerp(1.35, 1.22, we), .1, .2), (-.26, .18, 1.32, .1, .1), 1, yaw=.45, pitch=.05, lean=.05, brows=.9, blink=lt - 1.8)
        Sp.put(t, (1.55, 6.3, 0), .0 + PI, 1.18, .04, (.42, .30 + .10 * we, -.22), .0, (.4, .4), 1.05, lt - 1.1, 1.3, .16, 0, None, ((.20, -.30), (.28, -.26)))
        k = seg(u, .30, .52)
        HA.location = (lerp(3.65, 3.45, k), 6.0, lerp(2.42, .02, k * k))
        HA.rotation_euler = (0, 3 * k * (1 - k) * 4, 5 * k)
        bu(T, t, lt, b, -3.0, 5.1, .35, z=0, look=(.8, .3), wide=1.3, brow=1.0, tilt=.08 * math.sin(3 * t), arms=(1.6, 1.8), blink=lt - 2.4)
        dolly(u, (-1.05, .15, 1.75), (.55, .55, 1.45), (-.55, 7, 1.55), (.15, 7, 1.35), lerp(22, 21, u), (.05, -.05))
        return {}
    return anim


def s_umbrella(S, T):
    """Burghi snaps open one umbrella after another: tomato, petrol, mustard, one with holes; he holds each over the customer's snout; one sits on his head like a hat; the paper dinosaur shakes his head slowly."""
    P.air("offi51", 1.25)
    shelves(8.0, -6, 6, seed=11)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(5.6, 2.6, .72, .2)
    Sp = Spino("croc", "short", "thin")
    UM = [umb(m) for m in (S0.TOM(), PETR(), MUST())]
    b = clerk()
    keylight(1.25, (0, 2.6, 1.6))

    def anim(t, lt, u):
        no = math.sin(5.2 * t) * seg(u, .55, .65)
        Sp.put(t, (2.95, 6.7, 0), PI, 1.42, .05, (.66 + .02 * no, .42, -.05 + .05 * no), 0, (.55 * no, .1), 1.0, lt - 1.9, 1.1, .1, 0, None, ((.26, -.25), (.32, -.22)))
        Sp.H.rotation_euler = (0, .05, .35 * no)
        for i, (E, C) in enumerate(UM):
            a = .04 + .26 * i
            q = seg(u, a, a + .06)
            fly = ease(seg(u, a + .14, a + .24))
            hand = Vector((-.62, 4.85, 1.22))
            goal = (Vector((.98, 6.5, 1.88)), Vector((3.05, 6.6, 2.05)), Vector((-.62, 4.85, 1.22)))[i]
            E.location = hand.lerp(goal, fly if i < 2 else 0) + Vector((0, 0, .7 * math.sin(PI * fly) * (i < 2))) if q > 0 else (0, 0, -9)
            E.rotation_euler = (0, .35 - .30 * fly + .06 * math.sin(4 * t + i), 6 * fly)
            C.scale = (.10 + .90 * ease(q) + .10 * math.sin(PI * q),) * 2 + (1.8 - .8 * q,)
        s = abs(math.sin(PI * 1.0 * seg(u, 0, .8) * 3))
        bu(T, t, lt, b, -1.05, 5.0, -.15, z=.0, look=(.75, .35), wide=1.1, brow=.8, tilt=.06 * math.sin(3 * t), arms=(1.4, 1.95 + .15 * s), blink=lt - 1.2)
        dolly(u, (-.85, .45, 1.25), (.45, .75, 1.55), (-.05, 6.1, 1.28), (.30, 6.1, 1.35), lerp(23, 25, u), (.05, -.04))
        return {}
    return anim


def s_self(S, T):
    """Very near: a paper claw points at a paper breast, tap, tap, a dry sound; two big wet eyes, an ink tear runs along the snout; Ziad leans in at the side and lays a hand on the paper shoulder."""
    P.air("offi51", 1.3)
    shelves(8.0, -6, 6, seed=13)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    Sp = Spino("croc", "short", "thin")
    z = ziad((0, 0, 0))
    TE = [ball(INK(), None, (0, 0, -9), .03) for _ in range(2)]
    PU = cyl(INK(), None, (0, 0, -9), .10, .006, n=30)
    keylight(1.3, (0, 2.4, 1.5))

    def anim(t, lt, u):
        tp = abs(math.sin(6 * t)) * (u < .62)
        H_ = Sp.put(t, (2.85, 5.6, 0), PI, 1.55, .10, (.50, .36, -.10 - .08 * seg(u, .5, .7)), 0, (lerp(.1, -.3, seg(u, .5, .6)), -.4), 1.25, lt - 1.5, 1.4, .05, 0, None, ((.02 + .05 * tp, -.10 - .02 * tp), (.30, -.30)))
        for i, o in enumerate(TE):
            e = (.42 * t + .5 * i) % 1
            p = Sp.H.matrix_basis @ Vector((.12 + .70 * min(1, 1.5 * e), -.065, .10 - .10 * min(1, 1.5 * e)))
            w = Sp.E.matrix_basis @ p
            o.location = w + Vector((0, 0, -3.2 * max(0, e - .67) ** 1.2))
            o.scale = (.020, .014, .026)
        PU.location = (.45, 5.45, .006)
        PU.scale = (.4 + 1.6 * u, .3 + 1.0 * u, 1)
        z.location = (-1.45, 5.25, 0)
        r = ease(seg(u, .40, .56))
        zi(T, t, z, (lerp(.40, .62, r), lerp(-.30, -.22, r), lerp(1.12, 1.18, r), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.62, pitch=.0, lean=.05 + .06 * r, brows=lerp(.8, .2, r), blink=lt - 1.2)
        dolly(ease(u), (-.45, .95, 1.35), (.25, 1.65, 1.55), (.0, 5.4, 1.32), (.05, 5.5, 1.42), lerp(26, 29, u), (-.04, .04))
        return {}
    return anim


def s_search(S, T):
    """Burghi climbs into the shelf itself: out fly a sock, a tuba, a moon with a label, a rubber dinosaur the size of a mouse; he holds the little one beside the big one, compares, throws it over his shoulder."""
    P.air("offi51", 1.2)
    shelves(6.6, -5.4, 5.4, seed=17, rows=(.35, 1.75, 2.6, 3.4))
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    b = clerk()
    Sp = Spino("croc", "short", "thin")
    TY = Spino("croc", "short", "thin", real=True)
    MO = ball(glow("b_moo", (1, .82, .48), .9), None, (0, 0, -9), .22)
    TA = K.empty("tag", (0, 0, 0))
    hb(IVOR(), TA, (.10, -.05, -.16), (.09, .004, .055), (0, .2, 0), bevel=.004)
    K.tube("tag", [(0, -.05, .0), (.04, -.06, -.06), (.05, -.055, -.11)], .006, LEATHER(), TA)
    FL = []
    for i in range(7):
        E = K.empty("fly", (0, 0, 0))
        m = (S0.TOM(), PETR(), MUST(), LEATHER())[i % 4]
        if i % 3 == 0:
            K.tube("sck", [(0, 0, .18), (0, 0, 0), (.05, 0, -.08), (.13, 0, -.09)], .045, m, E, [1, .95, 1, .8])
        elif i % 3 == 1:
            V.lathe("hat", [(.19, .0), (.19, .012), (.115, .02), (.105, .14), (0, .15)], m, E, n=36)
        else:
            K.tube("trm", [(-.16, 0, 0), (.02, 0, 0), (.12, 0, .01), (.18, 0, .01)], .018, BRAS(), E, [1, 1, 1.8, 4.2])
        FL.append((E, i))
    keylight(1.2, (0, 2.6, 1.5))

    def anim(t, lt, u):
        dg = u < .62
        for E, i in FL:
            e = seg(u, .02 + .08 * i, .20 + .08 * i)
            q = (-1) ** i
            E.location = (-.9 + q * 1.7 * e, 5.5 - 1.6 * e, 1.0 + 2.4 * e - 3.3 * e * e) if 0 < e < 1 else (0, 0, -9)
            E.rotation_euler = (4 * e, 6 * e * q, 3 * e)
        m = seg(u, .30, .52)
        MO.location = (-.9 - 1.5 * m, 5.2 - .7 * m, 1.1 + 2.3 * m - 1.3 * m * m) if 0 < m < 1 else ((-2.4, 4.5, 2.1 + .05 * math.sin(3 * t)) if m >= 1 else (0, 0, -9))
        TA.location = MO.location
        o = seg(u, .60, .68)
        w = math.sin(17 * t)
        bu(T, t, lt, b, -.95, lerp(6.05, 5.25, o), lerp(PI - .3, .35, o), z=.38 - .38 * o, look=(.5, .3), wide=1.15, brow=.8, tilt=.10 * w * dg, arms=(1.8 + .6 * w * dg, lerp(1.8 - .6 * w * dg, 1.95, o)), blink=lt - 2.)
        TY.put(t, (-.18, 4.92, 1.02 if o > .5 else -9), 0, .30, .05, (.5, .4, 0), .5, (0, 0), 1.2, 9, 0, .15)
        Sp.put(t, (3.15, 5.4, 0), PI, 1.40, .05, (.58, .34 + .12 * o, -.12), 0, (.5, .1), 1.1, lt - 1.4, .9, .1)
        dolly(u, (-.75, .35, 1.65), (.35, .95, 1.25), (-.25, 5.8, 1.22), (.30, 5.8, 1.20), lerp(23, 25, u), (.06, -.05))
        return {}
    return anim


def s_write(S, T):
    """The report, as tall as a door, hangs over the counter from a brass clip; Ziad dictates, a pen as long as an oar writes by itself; line after line; at the drawing of a bone the pen crosses it out; the customer reads along from above."""
    P.air("offi51", 1.25)
    shelves(8.4, -6, 6, seed=19)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(6.2, 2.9, .62, 0)
    RP = Report(None, 1.75)
    ball(BRAS(), None, (.35, 6.0, 2.62), .06)
    K.tube("clp", [(.35, 6.0, 2.62), (.35, 6.05, 4.4)], .012, LEATHER(), None)
    PN = K.empty("pen", (0, 0, 0))
    K.tube("pen", [(0, 0, 0), (.12, -.12, .28), (.32, -.30, .80)], .035, S0.TOM(), PN, [.25, 1, .9])
    K.prim("cone", "pen", BRAS(), PN, loc=(.015, -.015, .035), rot=(PI + .55, .40, 0), radius1=.035, radius2=.003, depth=.10, vertices=20)
    Sp = Spino("croc", "short", "thin")
    z = ziad((0, 0, 0))
    b = clerk()
    keylight(1.3, (0, 2.6, 1.8))

    def anim(t, lt, u):
        k = seg(u, .05, .90)
        RP.put((.35, 5.9, 1.62), (.04, .015 * math.sin(1.7 * t), 0), k, 0)
        i = min(7, int(8 * k))
        f = 8 * k - i
        w = .10 + .05 * ((i * 5) % 4)
        PN.location = (.35 + 1.75 * (-.18 + 2 * w * min(1, f)), 5.86, 1.62 + 1.75 * (.32 - .085 * i) + .012 * math.sin(40 * t))
        z.location = (-1.55, 5.2, 0)
        zi(T, t, z, (.40 + .06 * math.sin(3 * t), -.36, 1.28 + .05 * math.sin(5 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, pitch=.02, lean=.03, brows=.7, blink=lt - 1.3)
        Sp.put(t, (3.75, 7.2, 0), PI, 1.75, .12, (.72, .34, -.30), 0, (.4, -.6), 1.1, lt - .9, 1.0, .06)
        bu(T, t, lt, b, 1.75, 4.6, -.65, z=0, look=(-.6, .5), wide=1.15, brow=.7, tilt=.05 * math.sin(3 * t), arms=(1.9 + .1 * math.sin(20 * t), 1.5), blink=lt - 1.9)
        dolly(u, (.85, .55, 1.55), (-.35, .95, 1.65), (.15, 6, 1.50), (.10, 6, 1.45), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_hollow(S, T):
    """The customer lifts a flap in his paper belly like a coat: inside nothing at all but dark and one moth, that flies out and sits down on Burghi's nose; Burghi puts his whole head in and calls: his voice comes back."""
    P.air("offi51", 1.25)
    shelves(8.0, -6, 6, seed=23)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    Sp = Spino("croc", "short", "thin")
    HO = ball(INK(), None, (0, 0, 0), (.30, .010, .19))
    FP = K.empty("flp", (0, 0, 0))
    ball(PAPR(), FP, (0, 0, -.19), (.31, .010, .20))
    ring(INK(), FP, (0, -.006, -.19), .305, .010, (PI / 2, 0, 0)).scale = (1, .66, 1)
    MT = K.empty("mot", (0, 0, 0))
    ball(LEATHER(), MT, (0, 0, 0), (.018, .018, .045))
    WG = []
    for q in (-1, 1):
        w = K.empty("mow", (0, 0, .01), MT)
        ball(MUST(), w, (q * .055, 0, .015), (.055, .006, .045))
        WG.append((w, q))
    b = clerk()
    keylight(1.3, (0, 2.6, 1.4))

    def anim(t, lt, u):
        op = ease(seg(u, .06, .22))
        Sp.put(t, (1.95, 6.0, 0), PI, 1.72, .04, (.62, .46, -.35), 0, (.2, -.8), 1.0, lt - 1.7, 1.2, .08, 0, None, ((-.18, -.05 + .08 * op), (.30, -.32)))
        c = Sp.E.matrix_basis @ Vector((.55, -.07, .68))
        HO.location = (c.x, 5.86, c.z)
        FP.location = (c.x, 5.845, c.z + .19)
        FP.rotation_euler = (2.2 * op, 0, 0)
        m = seg(u, .22, .50)
        n0, n1 = Vector((c.x, 5.7, c.z)), Vector((-.42, 4.62, 1.58))
        MT.location = n0.lerp(n1, ease(m)) + Vector((.25 * math.sin(9 * m), 0, .35 * math.sin(PI * m) + .06 * math.sin(30 * m))) if m > 0 else (0, 0, -9)
        for w, q in WG:
            w.rotation_euler = (0, 0, q * (.9 * math.sin(26 * t) if m < 1 else .7 + .2 * math.sin(3 * t)))
        l_ = seg(u, .60, .74)
        bu(T, t, lt, b, lerp(-.45, .10, l_), lerp(4.95, 5.0, l_), lerp(.45, .62, l_), z=0, look=(lerp(.5, .8, l_), lerp(-.1, .1, l_)), wide=1.35, brow=1.2, tilt=.14 * l_, nod=.08 * l_, arms=(1.7, 1.9 + .5 * l_), blink=lt - 2.3)
        dolly(u, (-.95, .85, 1.35), (-.15, 1.65, 1.45), (.05, 5.8, 1.22), (.25, 5.8, 1.28), lerp(24, 28, u), (.05, -.04))
        return {}
    return anim


def s_twice(S, T):
    """On the counter two pop-up pictures fold themselves out of an old folder: left a dune of paper that buries a tiny skeleton; right a house of paper in which small copper flames of foil dance; Ziad between them raises first one finger, then two."""
    P.air("offi51", 1.1)
    shelves(8.6, -6, 6, seed=29)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(5.2, 2.6, .66, 0, bell=False)
    n, k = 40, 12
    DN = K.mesh("pdn", np.zeros((n * k, 3)), OK.grid(n, k), DUNE(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    BN = Bones(None, .34)
    HS = K.empty("phs", (1.25, 5.15, .70))
    hb(IVOR(), HS, (0, .10, .28), (.42, .015, .28), bevel=.004)
    K.mesh("phs", np.array([(-.50, .085, .56), (.50, .085, .56), (0, .085, .86)]), [(0, 1, 2)], S0.TOM(), HS, smooth=False)
    for q in (-1, 0, 1):
        hb(INK(), HS, (.24 * q, .080, .30), (.065, .004, .11), bevel=0)
    FL = [(K.mesh("pfl", np.zeros((3, 3)), [(0, 1, 2)], glow("b_fl%d" % (i % 3), ((1, .30, .040), (1, .55, .10), (.92, .18, .030))[i % 3], 1.2), HS, smooth=False), -.46 + .084 * i, i) for i in range(12)]
    L_ = K.light("POINT", (1.25, 4.6, 1.1), 60, (1, .50, .18), .12)
    z = ziad((0, 0, 0))
    b = clerk()
    Sp = Spino("croc", "short", "thin")
    keylight(1.05, (0, 2.6, 1.6))

    def anim(t, lt, u):
        a = ease(seg(u, .22, .36))
        c = ease(seg(u, .56, .68))
        h = .42 * np.exp(-(X * 1.6) ** 2) * (.7 + .3 * np.sin(5 * X + 1)) + .10 * np.exp(-((X - .5) * 3) ** 2)
        cover = ease(seg(u, .34, .52))
        A.put(DN, np.stack([-1.35 + .85 * X, 4.92 + .5 * Y, .70 + a * (h * (.25 + .95 * cover)) * np.sin(PI * np.clip(Y * 1.05, 0, 1)) + .002], -1).reshape(-1, 3))
        BN.put(t, dict.fromkeys(BN.g, a), 0, (-1.45, 5.2, .72 - .36 * cover), 0, .34 * max(.001, a))
        HS.rotation_euler = (1.5 * (1 - c), 0, 0)
        HS.scale = (1, 1, max(.02, c))
        for o, x, i in FL:
            f = c * (.22 + .10 * math.sin(9 * t + 2 * i) + .08 * math.sin(17 * t + i))
            A.put(o, np.array([(x - .07, .05 - .008 * i, 0), (x + .07, .05 - .008 * i, 0), (x + .03 * math.sin(11 * t + i), .05 - .008 * i, max(.002, f) * 1.6)]))
        L_.data.energy = 60 * c * (1 + .3 * math.sin(13 * t))
        z.location = (0, 6.0, 0)
        zi(T, t, z, (lerp(.34, .50, c), -.40, lerp(1.10, 1.42, max(a * (1 - c), c)) - .05, .1, .3), (lerp(-.34, -.52, a * (1 - c)), -.40, lerp(1.08, 1.38, a), -.1, .3), 1, yaw=lerp(-.3 * a, .3, c), pitch=.10, lean=.04, brows=.9 - .8 * c, blink=lt - 1.5)
        bu(T, t, lt, b, 1.75, 4.05, .6, z=0, look=(-.7, .0), wide=1.1 + .3 * c, brow=.9, tilt=.05 * math.sin(3 * t), arms=(1.6, 1.5), blink=lt - 1.1)
        Sp.put(t, (-3.6, 6.9, 0), 0, 1.45, .10, (.55, .30, -.25), 0, (.5, -.6), 1.1, lt - 2.2, 1.4, .06)
        dolly(ease(u), (-.75, .75, 1.65), (.55, 1.05, 1.45), (-.35, 5.4, 1.12), (.35, 5.4, 1.12), lerp(24, 26, u), (.04, -.04))
        return {}
    return anim


def s_bow(S, T):
    """Burghi topples backwards off his stool into a mountain of lost hats, only his wheel turns in the air; the customer bows politely over the counter to look, his sail turns the lamp round and round; it rains hats."""
    P.air("offi51", 1.25)
    shelves(8.2, -6, 6, seed=31)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    Sp = Spino("croc", "short", "thin")
    b = clerk()
    HT = []
    r = random.Random(5)
    for i in range(38):
        E = K.empty("hat", (0, 0, 0))
        m = (S0.TOM(), PETR(), MUST(), OLIV(), LEATHER(), IVOR())[i % 6]
        V.lathe("hat", [(.21, .0), (.21, .012), (.125, .02), (.115, .15), (0, .16)], m, E, n=30)
        a, q = r.uniform(0, 2 * PI), r.random() ** .6
        HT.append((E, -1.05 + .95 * q * math.cos(a), 5.1 + .55 * q * math.sin(a), .40 * (1 - q) + .02, r, i, [r.uniform(-.7, .7) for _ in range(3)], r.random()))
    LP = K.empty("lmp", (.55, 6.0, 2.95))
    K.prim("cone", "lmp", S0.SHADE(), LP, radius1=.30, radius2=.06, depth=.22, vertices=50)
    ball(glow("b_blb", (1, .78, .40), 2.6), LP, (0, 0, -.10), .09)
    K.tube("lmp", [(0, 0, .1), (0, 0, 2)], .010, INK(), LP)
    keylight(1.25, (0, 2.6, 1.5))

    def anim(t, lt, u):
        fa = ease(seg(u, .16, .30))
        for E, x, y, zz, _, i, e, p in HT:
            if i < 26:
                E.location, E.rotation_euler = (x, y, zz + .12 * math.sin(PI * seg(u, .28, .40)) * p), tuple(e)
            else:
                q = seg(u, .34 + .40 * p, .56 + .40 * p)
                E.location = (x + .2 * math.sin(7 * q), y - .3, lerp(3.6, zz + .12, q)) if q > 0 else (0, 0, -9)
                E.rotation_euler = (e[0] + 3 * q, e[1], 5 * q)
        b.rotation_mode = "XYZ"
        bu(T, t, lt, b, -1.05, 5.0, .5 * (1 - fa), z=lerp(.45, .62, fa) + .5 * math.sin(PI * fa), look=(.6 * (1 - fa), .5), wide=1.5, brow=1.3, tilt=.0, arms=(2.3 + .3 * math.sin(9 * t), 2.3 - .3 * math.sin(9 * t)), blink=lt - 2.2)
        b.rotation_euler = (0, -2.05 * fa + .06 * math.sin(6 * t) * fa, 0)
        bw = ease(seg(u, .40, .62))
        Sp.put(t, (2.9, 6.1, 0), PI, 1.50, .08 - .16 * bw, (lerp(.50, .82, bw), lerp(.46, .10, bw), lerp(-.1, -.35, bw)), 0, (.3, -.5), 1.2, lt - 1.3, 1.4, .14, 0, None, ((.16, -.18), (.28, -.26)))
        LP.rotation_euler = (.12 * math.cos(7 * t) * bw, .30 * math.sin(7 * t) * bw, 0)
        dolly(u, (.75, .35, 1.75), (-.55, .75, 1.35), (.15, 5.8, 1.22), (.0, 5.6, 1.10), lerp(23, 25, u), (-.06, .06))
        return {}
    return anim
