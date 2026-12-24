"""FILM 49, scene 5: the news flies.

Lines: 0 B very well... one angry crow! and the others do not know me! | 1 Z but the news flies with them! | 2 B what? do they have a newspaper? | 3 Z most of those who screamed at the mask... nobody had caught them! | 4 B they screamed at him... and they do not know him?! | 5 Z they saw their neighbours scream... and they learned! | 6 B and the small children? | 7 Z they learned with their parents... then they screamed alone! | 8 B a whole family is chasing me... and their grandmother too!"""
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
    import roost as N0
    import milky as Y0
    from milky import Milk, Boat, insp, room, BRAS, IVOR, LUM, OLIV, STEEL
    from roost import Car, Crow, Flock, Half, Leaves, HTAN, RUBB, STONE9, SHELL, BARK, COPP, FEAT, BEAK, aim, chimney, disguise, fug, litter, mask, masked, noscrew, nut, ridge, roofs, screw, tree, wanted, ziad
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(1, 1, "Royal Society"), (3, 3, "Royal Society"), (5, 5, "Royal Society"), (7, 7, "Royal Society")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_bath)), dict(t0=w(1) - .3, f=live(s_roofs)), dict(t0=w(2) - .3, f=live(s_press)), dict(t0=w(3) - .3, f=live(s_legs)),
            dict(t0=w(4) - .3, f=live(s_march)), dict(t0=w(5) - .3, f=live(s_windows)), dict(t0=w(6) - .3, f=live(s_nest)), dict(t0=w(7) - .3, f=live(s_class)),
            dict(t0=w(8) - .3, f=live(s_chase))]


def s_bath(S, T):
    """Burghi in a bath tub on the roof terrace, foam up to his chin, a brush for a microphone: only one crow! On the tap in front of him that one crow sits and looks; he pulls the shower curtain between them; its shadow stays."""
    P.air("gold49", 1.1)
    roofs(8.8, 8, 13, -1.5, 1.5, .5)
    hb(O.WOOD(1), None, (0, 4.6, -.06), (2.6, 1.5, .05), bevel=.01)
    for i in range(11):
        hb(INK(), None, (-2.5 + .5 * i, 4.6, -.008), (.006, 1.5, .002), bevel=0)
    for x in np.linspace(-2.5, 2.5, 9):
        cyl(O.WOOD(0), None, (x, 6.0, .35), .035, .75)
    hb(O.WOOD(0), None, (0, 6.0, .74), (2.6, .05, .03), bevel=.01)
    TU = V.lathe("tub", [(0, .16), (.55, .16), (.80, .30), (.92, .62), (.97, .66), (.93, .70), (.86, .64), (.74, .34), (.50, .22), (0, .22)], IVOR(), None, n=90)
    TU.location, TU.scale = (.15, 4.6, 0), (1.12, .72, 1)
    for x in (-.45, .75):
        for y in (4.25, 4.95):
            ball(BRAS(), None, (x, y, .09), (.07, .07, .09))
    r = random.Random(3)
    FO = [(ball(K.pbr("n_foa", (.80, .72, .50), .5, sss=.2, coat=.5), None, (.15 + r.uniform(-.86, .86), 4.6 + r.uniform(-.50, .50), .66 + r.uniform(-.02, .08)), r.uniform(.09, .17)), r.random()) for _ in range(60)]
    BU = [(ball(K.pbr("n_bub", (.9, .8, .5), .03, alpha=.25, coat=1.), None, (0, 0, -9), .05), r.random(), r.random()) for _ in range(14)]
    K.tube("tap", [(1.45, 4.6, 0), (1.45, 4.6, .95), (1.30, 4.6, 1.05), (1.12, 4.6, 1.0), (1.10, 4.6, .92)], .04, BRAS(), None)
    C_ = Crow(0)
    n = 40
    rg = [(1.0, 3.6 + 2.0 * i / 39, 2.35) for i in range(n)]
    K.tube("rod", rg, .018, BRAS(), None)
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, 8))
    CU = K.mesh("cur", np.zeros((n * 8, 3)), OK.grid(n, 8), K.pbr("n_cur", (.70, .33, .07), .8, sss=.4), None)
    b = fug(False)
    BR = K.empty("bru", (0, 0, 0))
    cyl(O.WOOD(1), BR, (0, 0, .12), .022, .26)
    ball(S0.TOM(), BR, (0, 0, .29), (.055, .055, .075))
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        k = ease(seg(u, .56, .74))
        y = 3.62 + a * lerp(.25, 1.85, k)
        A.put(CU, np.stack([1.0 + .05 * np.sin(38 * a + 0) * (1.3 - .6 * k) + .03 * np.sin(2 * t + 5 * a) * f, y, 2.34 - 1.62 * f], -1).reshape(-1, 3))
        for i, (o, q) in enumerate(FO):
            o.location.z += .0006 * math.sin(3 * t + 9 * q)
        for i, (o, p, q) in enumerate(BU):
            e = (q + .22 * t) % 1
            o.location = (-.7 + 1.6 * p + .1 * math.sin(3 * t + i), 4.4 + .3 * q, .85 + 1.5 * e)
        bu(T, t, lt, b, -.15, 4.68, .30, z=-.20, look=(lerp(.2, .8, seg(u, .4, .5)) * (1 - k), .1), wide=.9 + .5 * seg(u, .4, .5) * (1 - k), brow=.7, tilt=.09 * math.sin(4 * t), arms=(1.7, 2.35), blink=lt - 1.2)
        BR.location, BR.rotation_euler = (-.60, 4.36, 1.02 + .02 * math.sin(6 * t)), (0, .35, 0)
        C_.put(t, (1.30, 4.58, 1.08), -1.15, 1.1, (-.3, .1), -1., 0, 0, .05, 0, .1, .7)
        dolly(u, (-.65, .15, 1.45), (.35, .05, 1.65), (.20, 4.6, 1.00), (.32, 4.6, 1.10), lerp(25, 28, u), (-.04, .04))
        return {}
    return anim


def s_roofs(S, T):
    """The town from the air at evening: one crow calls on a chimney; a gold ring runs over the roofs; wherever it passes, another crow pops up on its ridge and calls too: three, seven, twenty rings, to the edge of the picture."""
    P.air("dusk49", 1.0)
    ground((.20, .17, .060), (.25, .155, .050), amp=.02, seed=41)
    r = random.Random(8)
    PL, k = [], 0
    for j in range(6):
        for i in range(8):
            x, y = -5.2 + 1.45 * i + .35 * (j % 2), 3.6 + 1.55 * j
            s_ = r.uniform(.42, .55)
            T0.house((x, y, 0), s_ * 1.25, k % 5, 0, .8)
            if (i * 3 + j * 5) % 2 == 0:
                PL.append((x, y, 2.02 * s_ * 1.25 + .02))
            k += 1
    PL.sort(key=lambda p: math.hypot(p[0] + .2, p[1] - 6.5))
    PL = PL[:22]
    F_ = Flock(len(PL), 0, (None, None, "cap", None, "specs"))
    c0 = PL[0]
    RG = []
    for i in range(7):
        g = glow(f"n_rg{i}", (1, .72, .24), 1.6)
        o = ring(g, None, (0, 0, -9), 1., .012)
        RG.append(o)
    keylight(.95, (0, 3.4, 3.4))

    def anim(t, lt, u):
        w = 7.5 * u
        for i, (c, p) in enumerate(zip(F_.C, PL)):
            d = math.hypot(p[0] - c0[0], p[1] - c0[1])
            on = ease(seg(w, d + .1, d + .7)) if i else 1
            c.put(t, (p[0], p[1], p[2] - .55 * (1 - on)), .4 * math.sin(3 * i), .82, (0, .2), -1., .95 * abs(math.sin(8 * t + i)) * on, .5 * on, -.15, 0, .5 * math.sin(2 * t + i), .9)
            c.E.scale = (.82 * max(.001, on),) * 3
        for i, o in enumerate(RG):
            q = i if i < 3 else 0
            p = (c0, PL[5], PL[9])[i % 3]
            d0 = math.hypot(p[0] - c0[0], p[1] - c0[1])
            e = w - d0 - 1.1 * (i // 3)
            o.location = (p[0], p[1], p[2] + .25) if 0 < e < 3.2 else (0, 0, -9)
            R_ = max(.01, e * .95)
            o.scale = (R_, R_, max(.05, 1 - e / 3.2))
        dolly(ease(u), (-.25, -.95, 3.7), (.35, -2.3, 5.4), (.0, 5.6, .9), (.0, 6.6, .5), 24, (-.05, .05))
        return {}
    return anim


def s_press(S, T):
    """Inside a hollow tree: a printing press driven by crows on a tread wheel; page after page with Burghi's face slides out; the news boy with the cap grabs a bundle; Burghi in the queue buys one and hides behind it: his picture covers exactly his face."""
    P.air("room49", .95)
    for i in range(17):
        a = PI * i / 16
        cyl(BARK(), None, (4.2 * math.cos(a), 5.2 + 2.6 * math.sin(a), 2.2), .48, 5.)
    hb(O.WOOD(0), None, (0, 4.2, -.06), (6, 3.6, .05), bevel=0)
    for x in (-1.25, .15):
        hb(PETR(), None, (x, 5.6, .70), (.07, .45, .70), bevel=.03)
    DR_ = []
    for z_, rr, m in ((1.12, .26, BRAS()), (.58, .26, STEEL())):
        e = K.empty("drm", (-.55, 5.6, z_))
        cyl(m, e, (0, 0, 0), rr, 1.26, (0, PI / 2, 0))
        for i in range(8):
            a = PI * i / 4
            hb(INK(), e, (0, rr * math.cos(a), rr * math.sin(a)), (.60, .012, .012), bevel=0)
        DR_.append(e)
    WH = K.empty("whl", (-2.05, 5.6, .98))
    for q in (-1, 1):
        ring(O.WOOD(1), WH, (q * .22, 0, 0), .88, .035, (0, PI / 2, 0))
    for i in range(18):
        a = 2 * PI * i / 18
        hb(O.WOOD(0), WH, (0, .88 * math.cos(a), .88 * math.sin(a)), (.22, .035, .012), (a + PI / 2, 0, 0), bevel=0)
    for i in range(3):
        a = PI * i / 3
        hb(O.WOOD(0), WH, (-.24, 0, 0), (.012, .87, .02), (a, 0, 0), bevel=0)
    C1, C2, C3 = Crow(0), Crow(1, hat="tie"), Crow(2, hat="cap")
    PG = []
    for i in range(5):
        E = K.empty("pge", (0, 0, 0))
        wanted(E, (0, 0, 0), .55, 0)
        PG.append(E)
    WB = wanted(None, (0, 0, -9), .80, 0)
    b = fug()
    for x in (-3.0, 3.0):
        K.light("POINT", (x, 4.2, 2.3), 22, (1, .76, .40), .1)
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for e, q in zip(DR_, (1, -1)):
            e.rotation_euler = (q * 4 * t, 0, 0)
        WH.rotation_euler = (-1.6 * t, 0, 0)
        for c, y in ((C1, 5.35), (C2, 5.85)):
            c.put(t, (-2.05, y, .14 + .02 * abs(math.sin(9 * t))), 1.6, .80, (.3, 0), -.4, 0, 1., .05 * math.sin(9 * t), 0, -.6, .9)
        for i, E in enumerate(PG):
            e = (1.3 * t + i / 5 * 3) % 3
            E.location = (-.55, 5.15 - .55 * e, lerp(.92, .30, seg(e, .0, 2.2))) if e < 2.2 else (-.55, 5.6, -9)
            E.rotation_euler = (-1.0 - .25 * math.sin(3 * e), 0, .05 * math.sin(5 * e))
        g = ease(seg(u, .34, .46))
        C3.put(t, (lerp(.62, .85, g), 4.35, .0), lerp(-.4, .7, g), 1.15, (.4, .4), .5, .8 * abs(math.sin(8 * t)), .5, -.1, 0, 0, .9)
        cv = ease(seg(u, .52, .62))
        pk = ease(seg(u, .82, .88))
        bu(T, t, lt, b, 1.55, 4.75, -.15, z=0, look=(lerp(-.6, .0, cv), lerp(-.5, .5 * pk, cv)), wide=1.2 + .3 * pk, brow=1.1, tilt=.05 * math.sin(3 * t), arms=(lerp(1.6, 2.2, cv), lerp(1.7, 2.2, cv)), blink=lt - 1.)
        WB.location = Vector((1.15, 4.35, .62)).lerp(Vector((1.52, 4.28, 1.06 - .20 * pk)), cv) if u > .40 else (0, 0, -9)
        WB.rotation_euler = (0, .04 * math.sin(4 * t), -.12)
        WB.scale = (lerp(.45, .84, cv),) * 3
        dolly(u, (-.85, .15, 1.55), (.65, .25, 1.45), (-.55, 5, .98), (.55, 5, .98), 24, (.05, -.04))
        return {}
    return anim


def s_legs(S, T):
    """At the height of their knees: a long row of crow legs on a wall, Ziad's torch goes along them: a ring!... then no ring, no ring, no ring...; the owners bend down and look at us upside down between their own feet: we were never caught."""
    P.air("dusk49", .95)
    street_ = T0.street(9.5, 9, 14, -6.2, 1.5, .8, .02, 0)
    hb(STONE9(), None, (0, 4.6, .30), (7, .30, .30), bevel=.02)
    for i in range(14):
        hb(INK(), None, (-5.4 + .84 * i, 4.298, .30), (.006, .004, .28), bevel=0)
    F_ = [Crow(i, i in (1,), (None, None, "specs", None, "bow", None, None, "tie", None, None)[i]) for i in range(10)]
    sp = K.light("SPOT", (0, 2.6, .5), 130, (1, .86, .54), .03, tgt=(0, 4.5, .7), angle=17)
    sp.data.use_shadow = True
    keylight(.75, (0, 2.8, 1.3))
    assert street_ is None or True

    def anim(t, lt, u):
        g = lerp(-1.9, 2.6, ease(seg(u, .03, .90)))
        for i, c in enumerate(F_):
            x = -2.55 + .62 * i
            k = ease(seg(g - x, .10, .50)) * (1 if i != 1 else 0)
            k *= 1 - .0
            c.put(t, (x, 4.50, .60), 0, 1.35, (0, -.2 * (1 - k)), lerp(.1, -.8, k), .0, 0, 0, .0, 0, .8 + .4 * k)
            c.H.rotation_euler = (0, PI * k, 0)
            c.H.location = (0, lerp(-.075, -.25, k), lerp(.19, .02, k))
            c.B.rotation_euler = (.35 * k, 0, 0)
        d = (Vector((g, 4.42, .66)) - Vector((g - .7, 2.5, .8))).normalized()
        sp.location, sp.rotation_euler = (g - .7, 2.5, .8), d.to_track_quat("-Z", "Y").to_euler()
        dolly(ease(seg(u, .03, .90)), (-2.05, 1.95, .82), (1.95, 1.75, .88), (-1.75, 4.5, .80), (2.0, 4.5, .84), 25, (-.03, .03))
        return {}
    return anim


def s_march(S, T):
    """A demonstration of crows down the avenue with placards of Burghi's face; right in the middle marches Burghi himself in top hat and beard, shouts loudest of all, holds up his own picture; then he looks at the picture... and at us."""
    P.air("park49", 1.15)
    T0.cobbles((14, 12), 6.0)
    for q in (-1, 1):
        for j in range(5):
            T0.house((q * 3.6, 4.6 + 2.0 * j, 0), 1.35, (j + 2 * (q > 0)) % 5, -q * PI / 2, .4)
    tree((0, 15.5, 0), 1.9, 131, 1.3)
    F_ = Flock(14, 4, ("cap", None, "specs", None, "tie", None, "bow"))
    PW = []
    for i in range(6):
        E = K.empty("plc", (0, 0, 0))
        cyl(O.WOOD(1), E, (0, .02, -.45), .014, .9)
        wanted(E, (0, 0, .20), .52, i % 6)
        PW.append(E)
    b = fug()
    disguise("top")
    OWN = K.empty("own", (0, 0, 0))
    cyl(O.WOOD(1), OWN, (0, .02, -.35), .016, .9)
    wanted(OWN, (0, 0, .34), .68, 0)
    LV = Leaves(30, 43)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t)
        mv = 1.7 * u
        st = seg(u, .74, .80)
        for i, c in enumerate(F_.C):
            row, col = divmod(i, 4)
            x = -1.45 + .97 * col + .22 * (row % 2)
            y = 5.0 + 1.0 * row - mv * .5
            if row == 0 and col in (1, 2):
                x = (-.72, .95)[col - 1]
            if row == 1 and col in (1, 2):
                x += (-.35, .35)[col - 1]
            c.put(t, (x, y, 0), 0, 1.02, (0, .2), -1., .95 * abs(math.sin(7 * t + .3 * i)), 1., -.15 * abs(math.sin(7 * t)), .10 * math.sin(7 * t + i), 0, .8)
        for i, E in enumerate(PW):
            p = F_.C[(0, 3, 5, 6, 8, 11)[i]].E.location
            E.location, E.rotation_euler = (p[0] + .24, p[1] + .05, 1.30 + .08 * abs(math.sin(7 * t + i))), (0, .10 * math.sin(7 * t + i), 0)
        y = 5.0 - mv * .5
        bu(T, t, lt, b, .10, y, 0, z=.05 * abs(math.sin(7 * t)) * (1 - st), look=(lerp(.0, .8, seg(u, .62, .70)) * (1 - st), lerp(.2, .7, seg(u, .62, .70)) * (1 - st)), wide=1.1 + .6 * st, brow=lerp(-.6, 1.4, st), tilt=.08 * math.sin(7 * t) * (1 - st), arms=(2.55, 1.6 + .6 * abs(math.sin(7 * t)) * (1 - st)), blink=lt - .9)
        OWN.location, OWN.rotation_euler = (.50, y - .12, 1.52 - .22 * st + .05 * abs(math.sin(7 * t)) * (1 - st)), (0, .08 * math.sin(7 * t) * (1 - st), 0)
        dolly(u, (-.45, .25, 1.15), (.35, .05, 1.45), (.10, 5, 1.10), (.15, 5, 1.12), lerp(22, 28, u), (.05, -.05))
        return {}
    return anim


def s_windows(S, T):
    """An old house front with nine windows, in each lives a crow; in one the shutters fly open and it screams at the cave man on the pavement; its neighbour opens: what is it? looks down, looks at the neighbour, screams too; the whole house, window by window."""
    P.air("gold49", 1.0)
    hb(K.pbr("n_fac", (.58, .40, .19), .9, bump=.5, bscale=9), None, (0, 6.4, 2.6), (3.1, .12, 2.7), bevel=0)
    for z_ in (1.42, 2.62, 3.82):
        hb(IVOR(), None, (0, 6.24, z_ - .10), (3.12, .05, .035), bevel=.01)
    ground((.22, .18, .10), (.16, .12, .07), amp=.0, seed=1)
    T0.street(7.6, 5, 5, -7.6, 1.9, .6, .02, 0)
    T0.street(7.6, 4, 8, 3.4, 1.9, .6, .02, 0)
    ridge(6.3, 3.3, 5.0, 0)
    SH, F_, XY = [], [], []
    for j in range(3):
        for i in range(3):
            x, z_ = -1.75 + 1.55 * i, 1.55 + 1.12 * j
            XY.append((x, z_))
            hb(INK(), None, (x, 6.285, z_ + .36), (.36, .02, .38), bevel=0)
            hb(S0.TOM() if (i + j) % 2 else MUST(), None, (x, 6.12, z_ - .045), (.42, .10, .045), bevel=.02)
            for q in (-1, 1):
                E = K.empty("shu", (x + q * .37, 6.24, z_ + .36))
                hb(PETR(), E, (-q * .18, 0, 0), (.178, .018, .38), bevel=.01)
                for s_ in range(6):
                    hb(OLIV(), E, (-q * .18, -.022, -.28 + .11 * s_), (.13, .006, .030), (.4, 0, 0), bevel=0)
                SH.append((q, E, 3 * j + i))
            F_.append(Crow(3 * j + i, False, (None, "specs", None, "bow", None, "tie", None, "cap", None)[3 * j + i]))
    fo, m = masked("curator", "cave", (0, 0, 0), 0, 1.0)
    cyl(PETR(), None, (2.75, 5.0, 1.3), .05, 2.6)
    ball(glow("n_lmp", (1, .80, .42), 1.1), None, (2.75, 5.0, 2.72), .17)
    keylight(1.05, (0, 2.8, 1.8))
    OR_ = {4: .02, 1: .22, 5: .30, 7: .38, 3: .46, 0: .54, 8: .60, 2: .66, 6: .72}
    assert m

    def anim(t, lt, u):
        fx = lerp(-1.9, 1.0, ease(u))
        w = math.sin(8 * t)
        fo.R.location, fo.R.rotation_euler = (fx, 4.9, .03 * abs(w)), (0, .04 * w, .9)
        fo.pose(t, (.3, .9), 1.2, 1.1, .3 * math.sin(3 * t), -.25, blink=lt - 9, a=hnd(1, 2.2 + .2 * w), b=hnd(-1, 2.2 - .2 * w))
        for q, E, k in SH:
            o = ease(seg(u, OR_[k], OR_[k] + .035))
            E.rotation_euler = (0, 0, q * (2.75 * o + .10 * math.sin(26 * t) * math.exp(-60 * max(0, u - OR_[k] - .03)) * (o > 0)))
        for k, c in enumerate(F_):
            x, z_ = XY[k]
            o = ease(seg(u, OR_[k] + .01, OR_[k] + .05))
            sc = u > OR_[k] + (.05 if k == 4 else .10)
            nb = (0, 0) if sc else (.7 if x < 0 else -.7, 0)
            yw, lk = aim((x, 6.0, z_), 0, (fx, 4.9, 1.2))
            c.put(t, (x, lerp(6.45, 6.10, o), z_ if o > 0 else -9), 0, .92, lk if sc else nb, -1. if sc else .8, .95 * sc * abs(math.sin(9 * t + k)), 0, .35 * sc, 0, yw * .8 * sc + nb[0] * (not sc), .9 + .2 * (not sc))
        dolly(u, (-.35, -1.0, 1.35), (.35, -1.9, 1.95), (-.15, 6, 2.0), (.05, 6, 2.28), 22, (-.05, .05))
        return {}
    return anim


def s_nest(S, T):
    """High in the crown: a nest like a cradle, three chicks with bonnets asleep; Burghi on the ladder rocks it with one claw and hums; tap, tap; one eye opens, two, six; the beaks open wider than the chicks."""
    P.air("park49", 1.15)
    for i in range(3):
        K.tube("bgh", [(-4 + 1.2 * i, 5.4 + .3 * i, .2 + .4 * i), (-1, 4.9 + .2 * i, .62 + .3 * i), (1.6, 4.9, .74 + .2 * i), (4.5, 5.6, 1.4 + .3 * i)], .12 - .02 * i, BARK(), None, [1.4, 1.1, .9, .5])
    r = random.Random(7)
    for i in range(46):
        x, z_ = r.uniform(-4.5, 4.5), r.uniform(-.8, 4.2)
        if abs(x) < 1.7 and .3 < z_ < 2.6:
            continue
        ball(COPP(i), None, (x, r.uniform(6.2, 8.2), z_), (r.uniform(.4, .8), .4, r.uniform(.3, .55)))
    NS = K.empty("nst", (.45, 4.6, .82))
    V.lathe("nst", [(0, .02), (.38, .06), (.58, .26), (.52, .30), (.36, .14), (0, .10)], HTAN(), NS, n=60)
    for i in range(110):
        a, h = r.uniform(0, 2 * PI), r.uniform(0, .30)
        R_ = .40 + .62 * h + r.uniform(-.02, .03)
        K.tube("nst", [(R_ * math.cos(a + d), R_ * math.sin(a + d), h + r.uniform(-.03, .03)) for d in (-.30, 0, .30)], .012, (BARK(), LEATHER(), HTAN())[i % 3], NS)
    CH = [Crow(i) for i in range(3)]
    for i, c in enumerate(CH):
        c.E.parent = NS
        ball((MUST(), S0.TOM(), OLIV())[i], c.H, (0, .035, .035), (.140, .125, .130))
        for q in (-1, 1):
            ball((MUST(), S0.TOM(), OLIV())[i], c.H, (q * .035, -.105, -.115), (.032, .014, .022))
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (-.95 + q * .22, 4.5, .1), .03, 3.4, (-.10, 0, 0))
    for i in range(7):
        cyl(O.WOOD(1), None, (-.95, 4.62 - .035 * i, -.9 + .34 * i), .022, .44, (0, PI / 2, 0))
    b = fug()
    LV = Leaves(20, 45)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t, .8)
        rk = 1 - seg(u, .45, .52)
        NS.rotation_euler = (0, .12 * math.sin(2.8 * t) * rk, 0)
        for i, c in enumerate(CH):
            o = seg(u, (.46, .56, .64)[i], (.48, .58, .66)[i])
            sc = u > .74
            c.put(t, (-.27 + .27 * i, .02 * (i % 2), .12), .12 * (1 - i), .72, (-.9 if u < .74 else -.6, .3 * o), lerp(1., -1., seg(u, .70, .75)), 1.4 * sc * abs(math.sin(10 * t + i)), .5 * sc, lerp(.35, -.25 * sc, o), .22 * (1 - o) * (1 - i), -.5 * o, .2 + .9 * o)
            c.e.put((-.7 * o, .2 * o), .2 + .9 * o, blink=0 if o < .5 else 9, brow=lerp(1., -1., seg(u, .70, .75)))
        bk = seg(u, .74, .80)
        bu(T, t, lt, b, -.95 - .22 * bk, 4.22, -.35, z=.18 - .10 * bk, look=(.8, -.2), wide=.8 + .8 * bk, brow=lerp(.8, 1.5, bk), tilt=.10 * math.sin(2.8 * t) * rk - .15 * bk, nod=.08, arms=(lerp(2.0 + .15 * math.sin(2.8 * t), 2.7, bk), 1.4 + bk), blink=lt - 1.4)
        dolly(ease(u), (-.55, .55, 1.75), (.25, 1.35, 1.65), (-.15, 4.6, 1.15), (.12, 4.6, 1.18), lerp(26, 28, u), (.05, -.04))
        return {}
    return anim


def s_class(S, T):
    """Forest school: a blackboard with a face in chalk, father crow with a pointer, three pupils at a mushroom desk caw after him; the light goes round, evening: the father is gone; the smallest one alone on the desk, the cave man far behind the trees: it takes a deep breath and..."""
    W_ = P.air("park49", 1.1)
    assert W_ is None or True
    ground((.20, .18, .060), (.25, .155, .050), amp=.05, seed=47)
    litter(80, 48)
    for i in range(5):
        tree((-5.6 + 2.8 * i, 8.6 + .8 * (i % 2), 0), 1.5, 141 + i, 1.1, i)
    BD = K.empty("brd", (-.95, 5.6, 0))
    hb(PETR(), BD, (0, 0, 1.30), (.72, .03, .50), bevel=.01)
    hb(O.WOOD(1), BD, (0, .03, 1.30), (.78, .02, .56), bevel=.02)
    for q in (-1, 1):
        cyl(O.WOOD(1), BD, (q * .60, .10, .55), .028, 1.35, (.10, q * .08, 0))
    ck = IVOR()
    ring(ck, BD, (0, -.036, 1.32), .29, .009, (PI / 2, 0, 0))
    hb(ck, BD, (0, -.036, 1.44), (.20, .003, .022), bevel=0)
    for q in (-1, 1):
        ring(ck, BD, (q * .10, -.036, 1.36), .045, .008, (PI / 2, 0, 0))
        K.tube("chk", [(q * .20, -.036, 1.05), (q * .36, -.036, 1.16), (q * .34, -.036, 1.40)], .008, ck, BD)
    K.tube("chk", [(-.10, -.036, 1.16), (-.05, -.036, 1.19), (0, -.036, 1.16), (.05, -.036, 1.19), (.10, -.036, 1.16)], .008, ck, BD)
    DK = [(.35 + .62 * i, 4.55 + .10 * i) for i in range(3)]
    for i, (x, y) in enumerate(DK):
        cyl(IVOR(), None, (x, y, .16), .07, .34)
        V.lathe("msh", [(0, .20), (.10, .19), (.25, .06), (.23, .03), (0, .04)], (S0.TOM(), MUST(), COPP(1))[i], None, n=50).location = (x, y, .27)
        for j in range(5):
            ball(IVOR(), None, (x + .15 * math.cos(1.3 * j), y + .15 * math.sin(1.3 * j), .27 + .125), (.022, .022, .010))
    PA = Crow(0, hat="specs")
    F_ = [Crow(i + 4, hat=("bow", "tie", None)[i]) for i in range(3)]
    PO = cyl(O.WOOD(0), None, (0, 0, 0), .010, .62)
    fo, m = masked("curator", "cave", (0, 0, 0), .1, 1.0)
    li = keylight(1.05, (0, 2.8, 1.5))
    assert m
    EV = K.light("AREA", (-3.5, 6.5, 2.2), 0, (1, .46, .14), 2.6, tgt=(1.2, 4.5, .5))

    def anim(t, lt, u):
        nt = ease(seg(u, .50, .60))
        EV.data.energy = 320 * nt
        for o in bpy.data.lights:
            pass
        g = math.sin(6 * t)
        PA.put(t, (-1.75 - 2.5 * nt, 5.05, .02 + 1.8 * nt), .6 - 1.6 * nt, 1.35, (.4, .1), -.7, .9 * abs(g) * (int(1.6 * t) % 2 == 0), 0, 0, 0, .2, .9, min(1, 3 * nt))
        PO.location, PO.rotation_euler = ((-1.28, 4.98, .95 + .03 * g) if nt < .02 else (0, 0, -9)), (.25, .75 + .10 * g, 0)
        ls = u > .74
        for i, c in enumerate(F_):
            gone = nt if i < 2 else 0
            x, y = DK[i]
            sc = (int(1.6 * t) % 2 == 1) * (u < .5) if i < 2 or u < .5 else ls
            br = seg(u, .64, .73) * (u < .74) * (i == 2)
            c.put(t, (x + .4 * gone, y + 2.5 * gone, .45 + 1.9 * gone), -.75 + (2.4 * gone) + (.55 * nt if i == 2 else 0), .78 * (1 + .12 * br), (-.5, .1), -1. if sc else .4, 1.4 * sc * abs(math.sin(9 * t)), 1.0 * sc, -.2 * sc - .2 * br, 0, -.35, .9, min(1, 3 * gone))
        fo.R.location = (-1.05 + .5 * seg(u, .6, 1.), lerp(9.5, 7.2, seg(u, .58, .80)) - 0, 0) if u > .55 else (0, 30, -9)
        BD.location = (-.95 - 3.2 * nt, 5.6, 0)
        fo.pose(t, (.5, 0), 1.2 + .5 * ls, 1.2 * ls, .2 * math.sin(3 * t), 0, blink=lt - 9, a=hnd(1, .4 + 2. * ls), b=hnd(-1, .4 + 2. * ls))
        dolly(u, (-.65, .15, 1.45), (.75, .65, 1.05), (-.15, 5, .98), (.55, 5, .88), lerp(24, 27, u), (.04, -.04))
        return {}
    return anim


def s_chase(S, T):
    """Along the ridge from right to left: Burghi flees on his wheel, his head rattles; behind him father, mother, five children in a row, and last the grandmother with specs in a pram, knitting while she rolls, screaming like the rest."""
    P.air("dusk49", 1.1)
    roofs(9.0, 10, 15, -1.2, 1.6, 1.1)
    ridge(4.6, 9., -.02, 0)
    CHM = []
    for i in range(6):
        E = K.empty("chx", (0, 0, 0))
        chimney((0, 0, 0), .8, .8).parent = E
        CHM.append(E)
    b = fug()
    F_ = [Crow(i, i == 0, ("tie", "bow", None, None, None, None, None, "specs")[i]) for i in range(8)]
    PR = K.empty("prm", (0, 0, 0))
    V.lathe("prm", [(0, 0), (.22, .03), (.33, .20), (.31, .20), (.20, .06), (0, .04)], S0.TOM(), PR, n=50, sy=.7).location = (0, 0, .20)
    WL = []
    for x in (-.20, .20):
        for y in (-.17, .17):
            w = K.empty("pwl", (x, y, .11), PR)
            ring(BRAS(), w, (0, 0, 0), .10, .012, (PI / 2, 0, 0))
            for j in range(3):
                hb(BRAS(), w, (0, 0, 0), (.095, .004, .006), (0, PI * j / 3, 0), bevel=0)
            WL.append(w)
    NE = [cyl(STEEL(), PR, (0, 0, 0), .008, .34) for _ in range(2)]
    WO = ball(MUST(), None, (0, 0, 0), .07)
    KN = K.mesh("knt", np.zeros((48, 3)), OK.grid(12, 4), S0.TOM(), PR)
    for q in (-1, 1):
        K.tube("shw", [(q * .02, -.14, .33), (q * .14, -.10, .36), (q * .17, .05, .38)], .035, OLIV(), F_[7].E)
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        v = 2.6 * t
        for i, E in enumerate(CHM):
            E.location = (((i * 2.9 + v) % 17.4) - 8.7, 5.5, -.15)
        bx = -2.05 + .12 * math.sin(3 * t)
        hp = abs(math.sin(7 * t))
        bu(T, t, lt, b, bx, 4.55, -1.0, z=.10 + .10 * hp, look=(.6 + .3 * math.sin(3 * t), .1), wide=1.5, brow=1.5, tilt=.12 * math.sin(30 * t) - .1, arms=(2.5 + .3 * math.sin(14 * t), 2.5 - .3 * math.sin(14 * t)), blink=lt - 9)
        for i, c in enumerate(F_[:7]):
            s_ = (1.05, .98, .72, .66, .60, .54, .48)[i]
            x = (-1.05, -.35, .22, .66, 1.05, 1.40, 1.70)[i]
            fl = 1 if i in (0,) else 0
            c.put(t, (x + .05 * math.sin(4 * t + i), 4.55, .10 + .13 * abs(math.sin(9 * t + 1.1 * i)) + .55 * fl), -1.25, s_, (-.3, .1), -1., .95 * abs(math.sin(8 * t + i)), 0, .1, .10 * math.sin(9 * t + i), .1, .9, fl)
        px = 2.45 + .06 * math.sin(3 * t)
        PR.location, PR.rotation_euler = (px, 4.55, .08 + .04 * abs(math.sin(11 * t))), (0, .06 * math.sin(11 * t), 0)
        for w in WL:
            w.rotation_euler = (0, -v / .10, 0)
        F_[7].put(t, (px, 4.55, .34 + .04 * abs(math.sin(11 * t))), -1.0, .92, (-.3, -.3 + .5 * (int(1.5 * t) % 2)), -1., .9 * abs(math.sin(8 * t)), 0, .12, .05 * math.sin(5 * t), .1, .8)
        g = math.sin(12 * t)
        for q, o in zip((-1, 1), NE):
            o.location, o.rotation_euler = (-.24 + .03 * q, -.24, .52 + .02 * g * q), (.3, q * (.75 + .15 * g), 0)
        a_, f_ = np.meshgrid(np.linspace(0, 1, 12), np.linspace(-1, 1, 4))
        A.put(KN, np.stack([-.24 + 1.0 * a_, -.25 + .06 * f_ + .02 * np.sin(9 * a_ - 9 * t), .46 - .10 * a_ + .10 * a_ * np.sin(8 * a_ - 10 * t)], -1).reshape(-1, 3))
        WO.location, WO.rotation_euler = (px + .62, 4.25, .12 + .06 * abs(math.sin(8 * t))), (0, -9 * t, 0)
        dolly(u, (-.85, -.05, 1.15), (.75, -.25, 1.45), (-.10, 4.8, .85), (.15, 4.8, .88), 26, (-.05, .05))
        return {}
    return anim
