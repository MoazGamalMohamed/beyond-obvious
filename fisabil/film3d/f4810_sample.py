"""FILM 48, scene 10: the only sample.

Lines: 0 Z and one single time... a research ship was in the right place! | 1 B when? I shall calculate the fine! | 2 Z about forty years ago! | 3 B and what did they find in the water? | 4 Z they found those bacteria... they live on small algae! | 5 B so the algae are the house... and they are the supper! | 6 Z but it is one sample... and one witness is not enough! | 7 B I bear witness with her! what did I see? | 8 Z nothing! you were asleep!"""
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
    import milky as Y0
    from milky import BRAS, Bac, Bill, Boat, Bucket, Crow, Eye, Fish, IVOR, LUM, Meter, Milk, Noct, OLIV, STEEL, Yacht, insp, room, specks, spoon, swim
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Colorado State"), (2, 2, "Colorado State"), (4, 4, "Colorado State"), (6, 6, "Colorado State")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ship)), dict(t0=w(1) - .3, f=live(s_fine)), dict(t0=w(2) - .3, f=live(s_forty)), dict(t0=w(3) - .3, f=live(s_net)),
            dict(t0=w(4) - .3, f=live(s_algae)), dict(t0=w(5) - .3, f=live(s_house)), dict(t0=w(6) - .3, f=live(s_court)), dict(t0=w(7) - .3, f=live(s_witness)),
            dict(t0=w(8) - .3, f=live(s_asleep))]


def tube(par=None, n=26, seed=1, s=1.):
    """The one sample: a big glass tube with a cork, in it the shining water. Returns (E, grains)."""
    E = K.empty("smp", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("smp", [(0, 0), (.09, .01), (.12, .06), (.12, .58), (.135, .60)], K.pbr("w_bkg", (.62, .74, .56), .08, alpha=.16, coat=.6), E, n=60)
    V.lathe("smp", [(0, .02), (.08, .03), (.108, .07), (.108, .46), (0, .46)], K.pbr("w_smw", (.10, .24, .14), .06, alpha=.45, coat=.5, emit=(.60, 1., .40), es=.22), E, n=50)
    cyl(LEATHER(), E, (0, 0, .63), .105, .12)
    r = random.Random(seed)
    G = [(ball(LUM(2.0), E, (0, 0, 0), .011 * r.uniform(.7, 1.3)), 6.28 * r.random(), .09 * r.random() ** .5, .07 + .36 * r.random()) for _ in range(n)]
    return E, G


def swirl(t, G):
    for o, a, q, h in G:
        o.location = (q * math.cos(a + .5 * t), q * math.sin(a + .5 * t), h + .010 * math.sin(1.3 * t + 5 * a))


def desmo(m, m2, n=6, par=None):
    """A little alga: a stalk of round glass beads with a tuft at the end. Returns its empty; 1 long along z."""
    E = K.empty("alg", (0, 0, 0), par)
    for i in range(n):
        ball(m if i % 2 else m2, E, (.012 * (-1) ** i, 0, .09 + .16 * i), (.085, .085, .092))
    for i in range(5):
        a = 1.257 * i
        K.tube("alg", [(0, 0, .16 * n), (.06 * math.cos(a), .06 * math.sin(a), .16 * n + .10), (.13 * math.cos(a), .13 * math.sin(a), .16 * n + .12)], .016, m2, E, [1, .4])
    return E


def s_ship(S, T):
    """Fog, a research ship with a mustard funnel gropes along with one lamp; its bow crosses a line: from one metre to the next the sea shines, the fog itself glows green gold; on the bridge the horn cries out."""
    P.air("nite48", .95)
    stars(220, 101)
    Se = Milk(amp=.7)
    from eel import ship
    SH, MS, FU = ship(None, 1.15)
    n = 150
    DK = K.mesh("drk", np.zeros((n * 60, 3)), OK.grid(n, 60), K.pbr("w_drk", (.010, .040, .034), .15, coat=.6), None)
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, 60))
    FG = []
    r = random.Random(4)
    for i in range(16):
        o = ball(K.pbr("w_fog%d" % (i % 2), (.30, .42, .24), 1., alpha=(.10, .07)[i % 2], emit=(.52, .85, .36), es=.05), None, (r.uniform(-6, 6), 7.5 + 7 * r.random(), .3 + .8 * r.random()), (2.0 + r.random(), .8, .32 + .3 * r.random()))
        FG.append((o, o.location.x, r.random() * 6))
    PF = [ball(IVOR(), None, (0, 0, -9), .1) for _ in range(7)]
    li = K.light("AREA", (1.0, 3.2, .1), 0, (.75, 1., .50), 3.5, tgt=(0, 6, 1.3))
    keylight(1.1, (0, 2.8, 1.5))
    assert MS

    def anim(t, lt, u):
        Se.put(t)
        x = lerp(-2.4, .35, ease(u) * .6 + u * .4)
        ed = .15
        X = ed - 14 * (1 - a) + .35 * np.sin(2.2 * (4 + 40 * f ** 1.6)) * a + .15 * np.sin(5 * f * 9 + t)
        Y = -1 + 55 * f ** 1.6
        A.put(DK, np.stack([X, Y, .02 + .06 * np.sin(1.1 * X + 1.2 * t) * np.cos(.8 * Y - t) - .22 * a ** 30], -1).reshape(-1, 3))
        SH.location, SH.rotation_euler = (x, 6.6, .04 + .05 * math.sin(1.4 * t)), (.03 * math.sin(1.2 * t), .04 * math.sin(1.5 * t), .10)
        for o, x0, p in FG:
            o.location.x = x0 + .35 * math.sin(.25 * t + p) + .25 * t % 3
        k = seg(x + 2.0, 1.9, 2.7)
        li.data.energy = 70 * k
        for i, o in enumerate(PF):
            e = (.7 * t + i / 7) % 1
            o.location, o.scale = (x + FU[0] * 1.15 - .9 * e, 6.6, FU[2] * 1.15 + .1 + 1.0 * e), (.08 + .22 * e,) * 3
        dolly(u, (-.95, -.65, 1.05), (.55, -.35, 1.55), (-.45, 6, 1.05), (.35, 6, 1.10), 23, (-.06, .05))
        return {}
    return anim


def s_fine(S, T):
    """Burghi in a lift made of a big desk calendar: the leaves fly up past him, years as thin as paper; he pulls a lever, needs more; his bill printer smokes; he counts on claws, wheels, bolts."""
    P.air("room48", 1.1)
    room(1)
    CB = K.empty("cab", (.05, 4.2, 0))
    for q in (-1, 1):
        cyl(BRAS(), CB, (q * .82, 0, 1.3), .035, 2.7)
        ring(BRAS(), CB, (q * .82, 0, 2.2), .075, .02, (PI / 2, 0, 0))
    hb(PETR(), CB, (0, 0, .06), (.95, .45, .06), bevel=.03)
    BK = [K.mesh("lea", np.zeros((9 * 9, 3)), OK.grid(9, 9), (IVOR(), IVOR(), CREAM())[i % 3], None) for i in range(20)]
    a, f = np.meshgrid(np.linspace(-1, 1, 9), np.linspace(0, 1, 9))
    HD = [hb((S0.TOM(), MUST(), PETR())[i % 3], None, (0, 0, -9), (.30, .004, .05), bevel=0) for i in range(20)]
    b = insp()
    LV = K.empty("lev", (-1.25, 3.85, 0))
    hb(S0.TOM(), LV, (0, 0, .25), (.16, .16, .25), bevel=.04)
    LA = K.empty("lva", (0, 0, .45), LV)
    cyl(BRAS(), LA, (0, 0, .28), .022, .56)
    ball(MUST(), LA, (0, 0, .58), .065)
    PR = K.empty("prn", (1.35, 3.95, 0))
    hb(MUST(), PR, (0, 0, .45), (.30, .24, .45), bevel=.06)
    hb(INK(), PR, (0, -.245, .62), (.20, .01, .02), bevel=0)
    BL = Bill(50, 24)
    PF = [ball(K.pbr("w_smk", (.30, .27, .18), 1., alpha=.35), None, (0, 0, -9), .1) for _ in range(10)]
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        rt = 1.6 + 3.2 * seg(u, .25, .6)
        for i, (o, h) in enumerate(zip(BK, HD)):
            e = (rt * lt * .30 + i / 20) % 1
            x = .05 + (.62 if i % 2 else -.62) * (.4 + .9 * e) + .25 * math.sin(5 * e + i)
            z_ = .1 + 3.3 * e
            w = .5 * np.sin(2.4 * f + 6 * t + i)
            A.put(o, np.stack([x + .24 * a, 4.75 + .12 * w, z_ - .55 * f * .9], -1).reshape(-1, 3))
            h.location = (x, 4.75 - .01, z_ - .03)
            h.scale = (.48, .010, .10)
        ju = .02 * math.sin(37 * t) * seg(u, .3, .6)
        ct = 9.5 * t
        pl = .5 + .5 * math.sin(4.5 * t)
        LA.rotation_euler = (0, -.75 + 1.1 * pl, 0)
        bu(T, t, lt, b, -.10 + ju, 4.1, -.25 + .15 * math.sin(3 * t), z=.12, look=(-.4 + .3 * math.sin(4 * t), -.4 + .5 * math.sin(ct) * .5), wide=1.2, brow=.2, tilt=.05 * math.sin(6 * t), nod=.06, arms=(2.0 + .25 * pl, 2.3 + .25 * math.sin(ct)), blink=lt - 1.7)
        g = 1.8 * u
        q = np.linspace(0, 1, 14)
        BL.put([(1.35 + .06 * math.sin(6 * s_ + 3 * t), 3.68 - .55 * min(1, s_ * 2.2) * g * .5 - .02, max(.03, .62 - 1.5 * s_ * g * .9)) for s_ in q], .17, (1, 0, 0), (0, -1, .3))
        PR.rotation_euler = (0, .03 * math.sin(41 * t) * seg(u, .2, .5), 0)
        for i, o in enumerate(PF):
            e = (.9 * t + i / 10) % 1
            on = u > .35
            o.location, o.scale = (1.35 + .2 * math.sin(4 * e + i), 4.1, .95 + 1.4 * e) if on else (0, 0, -9), (.05 + .16 * e,) * 3
        dolly(u, (.55, -.55, 1.05), (-.35, -.25, 1.55), (.05, 4.3, 1.15), (.10, 4.3, 1.15), 25, (.05, -.05))
        return {}
    return anim


def s_forty(S, T):
    """Forty years are a walk: Ziad goes along a row of telephones, radios, lamps, screens that become younger or older with every step, the wall paper changes behind him, till he stands in front of a ship's radio with round knobs and turns it: a green gold eye lights up."""
    P.air("room48", 1.05)
    hb(O.WOOD(0), None, (0, 4, -.06), (14, 4.2, .05), bevel=0)
    WP = [(HONEY, OLIV), (PETR, MUST), (LEATHER, IVOR), (OLIV, S0.TOM)]
    for i in range(4):
        x = -3.9 + 2.6 * i
        hb(WP[i][0](), None, (x, 6.6, 2.4), (1.3, .06, 2.6), bevel=0)
        r = random.Random(i)
        for j in range(26):
            u_, v = -1.05 + .42 * (j % 6) + (.21 if (j // 6) % 2 else 0), .8 + .62 * (j // 6)
            if i == 0:
                ring(WP[i][1](), None, (x + u_, 6.53, v), .12, .025, (PI / 2, 0, 0))
            elif i == 1:
                hb(WP[i][1](), None, (x + u_, 6.53, v), (.09, .006, .09), (0, PI / 4, 0), bevel=0)
            elif i == 2:
                hb(WP[i][1](), None, (x + u_, 6.53, v), (.012, .006, .24), bevel=0)
            else:
                ball(WP[i][1](), None, (x + u_, 6.53, v), (.07, .010, .12), (0, r.random(), 0))
    TB = [hb(O.WOOD(1), None, (-3.9 + 2.6 * i, 5.6, .55), (1.05, .35, .04), bevel=.015) for i in range(4)]
    for i in range(4):
        for q in (-1, 1):
            cyl(O.WOOD(1), None, (-3.9 + 2.6 * i + q * .9, 5.6, .27), .03, .52)
    sc = K.pbr("w_scr", (.10, .22, .14), .1, coat=.8, emit=(.55, .95, .40), es=.30)
    x = -3.9
    hb(INK(), None, (x - .4, 5.6, .95), (.42, .03, .27), bevel=.02)
    hb(sc, None, (x - .4, 5.565, .95), (.39, .004, .24), bevel=0)
    hb(INK(), None, (x - .4, 5.6, .62), (.12, .08, .06), bevel=.01)
    hb(PETR(), None, (x + .55, 5.5, .60), (.09, .17, .012), bevel=.008)
    x += 2.6
    hb(IVOR(), None, (x - .35, 5.65, .95), (.36, .30, .32), bevel=.05)
    hb(sc, None, (x - .35, 5.345, .98), (.28, .01, .21), bevel=.02)
    hb(S0.TOM(), None, (x + .55, 5.5, .64), (.10, .20, .05), bevel=.03)
    cyl(INK(), None, (x + .62, 5.68, .85), .010, .30)
    x += 2.6
    hb(S0.TOM(), None, (x - .35, 5.6, .72), (.26, .20, .10), bevel=.05)
    cyl(IVOR(), None, (x - .35, 5.42, .76), .12, .03, (1.1, 0, 0))
    K.tube("hdl", [(x - .60, 5.6, .84), (x - .58, 5.6, .95), (x - .35, 5.6, .97), (x - .12, 5.6, .95), (x - .10, 5.6, .84)], .045, S0.TOM(), None)
    hb(O.WOOD(0), None, (x + .50, 5.6, .85), (.34, .20, .25), bevel=.04)
    for q in (-1, 1):
        cyl(BRAS(), None, (x + .50 + q * .17, 5.39, .85), .12, .03, (PI / 2, 0, 0))
    x += 2.6
    hb(PETR(), None, (x, 5.6, 1.05), (.75, .26, .46), bevel=.05)
    for i in range(4):
        cyl(BRAS(), None, (x - .50 + .33 * i, 5.31, .78), .075, .05, (PI / 2, 0, 0))
        hb(INK(), None, (x - .50 + .33 * i, 5.28, .81), (.008, .004, .04), bevel=0)
    for i in range(9):
        hb(BRAS(), None, (x + .42, 5.335, .98 + .045 * i), (.22, .008, .010), bevel=0)
    cyl(INK(), None, (x - .30, 5.33, 1.18), .19, .03, (PI / 2, 0, 0))
    ring(BRAS(), None, (x - .30, 5.315, 1.18), .195, .022, (PI / 2, 0, 0))
    ey = K.pbr("w_eye", (.05, .10, .05), .2, coat=.8, emit=(.60, 1., .40), es=0.)
    cyl(ey, None, (x - .30, 5.315, 1.18), .165, .02, (PI / 2, 0, 0))
    ei = ey.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    HN = hb(INK(), None, (x - .30, 5.295, 1.18), (.010, .004, .07), bevel=0)
    z = Y0.ziad()
    li = K.light("POINT", (x - .3, 4.8, 1.3), 0, (.75, 1., .5), .15)
    keylight(1.1, (0, 2.8, 1.5))
    LA = K.light("AREA", (0, 3.0, 3.6), 110, (1, .84, .55), 3.0, tgt=(0, 6, 1.0))
    assert TB

    def anim(t, lt, u):
        k = ease(seg(u, .0, .66))
        xz = lerp(-3.3, 2.75, k)
        st = 11 * k
        gt = seg(u, .66, .74)
        z.location = (xz, 4.55, .03 * abs(math.sin(PI * st)))
        sw = .18 * math.sin(PI * st) * (k < .99)
        zi(T, t, z, (lerp(.30 + .3 * sw, .54, gt), lerp(-.10 - 1.0 * sw, .30, gt), lerp(.98, 1.06, gt), .1, .3), (-.30, -.10 + 1.0 * sw, .98, -.1, .3), 1, yaw=lerp(.95, .75, gt), pitch=.08, lean=.08 * (1 - gt), brows=.6 + .5 * gt, blink=lt - 1.3)
        on = seg(u, .76, .84) * (.9 + .1 * math.sin(30 * t))
        ei.default_value, li.data.energy = 1.1 * on, 12 * on
        HN.rotation_euler = (0, 1.1 * math.sin(3 * t) * on, 0)
        LA.location = (xz, 3.0, 3.6)
        cx = lerp(-2.7, 2.75, k)
        cam((cx + .3 * math.sin(3 * u), -.55 + .5 * u, 1.45), (cx + .25, 5, 1.05), lerp(24, 27, u), roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_net(S, T):
    """Burghi lies on his belly on the edge of the ship and hangs into the picture with a sieve; out of the water he lifts: a boot, a teapot, an octopus's glove... and a glass with something in it that he takes for nothing; he wants to throw it away: stop!"""
    P.air("nite48", 1.05)
    stars(420, 104)
    Se = Milk(amp=.6)
    hb(IVOR(), None, (-1.65, 4.3, .30), (1.25, .8, .42), bevel=.05)
    hb(S0.TOM(), None, (-1.65, 4.3, .70), (1.30, .85, .035), bevel=.02)
    for i in range(4):
        cyl(BRAS(), None, (-2.6 + .62 * i, 4.95, 1.0), .018, .6)
    K.tube("rai", [(-2.9, 4.95, 1.30), (-.5, 4.95, 1.30)], .018, BRAS(), None)
    b = insp()
    SV = K.empty("siv", (0, 0, 0))
    ring(BRAS(), SV, (0, 0, 0), .27, .022, (0, 0, 0))
    V.lathe("siv", [(.26, 0), (.20, -.14), (.0, -.20)], K.pbr("w_net", (.44, .34, .13), .8, alpha=.55), SV, n=40)
    cyl(O.WOOD(1), SV, (-.62, 0, .16), .020, .80, (0, 1.32, 0))
    BO = K.empty("bot", (0, 0, -9))
    V.lathe("bot", [(.07, .05), (.075, .30), (.085, .31)], LEATHER(), BO, n=30)
    ball(LEATHER(), BO, (.07, 0, .05), (.14, .065, .06))
    TP = K.empty("tpt", (0, 0, -9))
    ball(S0.TOM(), TP, (0, 0, .12), (.15, .15, .12))
    ball(MUST(), TP, (0, 0, .25), .025)
    K.tube("tpt", [(.13, 0, .10), (.21, 0, .16), (.25, 0, .24)], .025, S0.TOM(), TP)
    K.tube("tpt", [(-.13, 0, .18), (-.24, 0, .16), (-.22, 0, .05), (-.13, 0, .06)], .016, S0.TOM(), TP)
    SM, G_ = tube(s=.62)
    DR = [ball(LUM(1.2), None, (0, 0, -9), .02) for _ in range(14)]
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c = min(2, int(3 * u / .92))
        f = 3 * u / .92 - c
        up = ease(seg(f, .10, .42)) * (1 - ease(seg(f, .80, .98)) * (c < 2))
        Se.put(t, [(.55, 3.75, .3 + 2 * f, .07 * (f < .5), .15)])
        zz = lerp(.05, .92, up)
        SV.location, SV.rotation_euler = (.55, 3.72, zz), (.05 * math.sin(5 * t), .05 * math.sin(4 * t), 0)
        fl = seg(f, .55, .80)
        for i, E in enumerate((BO, TP, SM)):
            if i == c:
                E.location = (.55 + (1.6 * fl if i < 2 else 0), 3.72 - (.3 * fl if i < 2 else 0), zz - .13 + (1.3 * fl - 2.2 * fl * fl if i < 2 else 0))
                E.rotation_euler = (0, 5 * fl if i < 2 else .5 * (1 - seg(f, .5, .7)), 0)
            else:
                E.location = (0, 0, -9)
        swirl(t, G_)
        nn = c == 2 and f > .5
        bu(T, t, lt, b, -.62, 4.15, .75, z=.74, look=(.6, -.6), wide=1.0 + .4 * up, brow=-.3 if nn else .6, tilt=.12 + .05 * math.sin(4 * t), nod=.22, arms=(1.7, 1.75 + .35 * up), blink=lt - 2.)
        for i, o in enumerate(DR):
            e = (1.7 * t + i / 14) % 1
            o.location = (.55 + .22 * math.cos(2.4 * i), 3.6, zz - .15 - 1.0 * e * e) if zz > .3 and zz - .15 - e * e > .05 else (0, 0, -9)
        dolly(u, (.95, .55, .65), (.25, -.35, 1.25), (-.05, 4, .85), (-.10, 4, 1.05), 26, (.06, -.05))
        return {}
    return anim


def s_algae(S, T):
    """Under a lens as large as a window: the alga is a village of round glass beads; on every bead sit rods with folding chairs, a parasol, washing on a line; they shine; Ziad draws the lens over the tube like a lamp over a book."""
    P.air("deep48", 1.2)
    LN = Lens(K.pbr("w_lbk", (.24, .34, .13), .8, emit=(.40, .62, .22), es=.26))
    LN.put((.62, 4.6, 1.38), 1.12)
    m1, m2 = K.pbr("w_al1", (.26, .46, .12), .25, coat=.7, sss=.3), K.pbr("w_al2", (.44, .50, .12), .25, coat=.7, sss=.3)
    AL = desmo(m1, m2, 7)
    AL.scale = (2.1,) * 3
    A2 = desmo(m2, m1, 5)
    A2.scale = (1.3,) * 3
    RD = [Bac() for _ in range(9)]
    PT = [(-.62, 1.72, .5), (-.30, 1.30, .4), (.02, 1.62, -.2), (.32, 1.12, -.4), (.62, 1.32, .3), (-.52, .98, .9), (.0, .92, 1.6), (.30, 1.98, -.3), (.72, .82, -.9)]
    PS = K.empty("prs", (0, 0, 0))
    K.prim("cone", "prs", S0.TOM(), PS, loc=(0, 0, .30), radius1=.17, radius2=.01, depth=.10, vertices=10)
    cyl(O.WOOD(1), PS, (0, 0, .14), .008, .30)
    z = Y0.ziad((-1.20, 3.80, 0))
    li = K.light("POINT", (.62, 3.6, 1.5), 10, (.75, 1., .5), .3)
    SPK = specks(60, .012, .9, seed=31)
    keylight(1.0, (0, 2.8, 1.4))
    assert li

    def anim(t, lt, u):
        dx = .10 * math.sin(.8 * t)
        LN.put((.62 + dx, 4.6, 1.38 + .04 * math.sin(1.3 * t)), 1.12)
        AL.location, AL.rotation_euler = (-.12, 4.52, .82 + .02 * math.sin(t)), (0, 1.05 + .05 * math.sin(.7 * t), .0)
        A2.location, A2.rotation_euler = (.95, 4.66, .58), (.0, -.35 + .06 * math.sin(.9 * t), 0)
        k = [ease(seg(u, .10 + .05 * i, .20 + .05 * i)) for i in range(9)]
        for i, (c, (x, zz, a)) in enumerate(zip(RD, PT)):
            c.put(t, (.62 + x + (0 if i % 2 else .02 * math.sin(3 * t)), 4.26, zz + .25 - .10 + .04 * abs(math.sin(3 * t + i))), .72 * (.3 + .7 * k[i]), (0, .35 * a + .10 * math.sin(3 * t + i), 0), k[i] * (.85 + .15 * math.sin(5 * t + i)), (.4 * math.sin(2 * t + i), .1), 1.0, .5 * abs(math.sin(5 * t + 2 * i)))
        PS.location, PS.rotation_euler = (.62 - .16, 4.14, 1.40), (0, .15 * math.sin(2 * t), 0)
        PS.scale = (1.3,) * 3
        zi(T, t, z, (.56, .15, 1.02, .2, .3), (lerp(-.28, -.42, seg(u, .3, .45)), -.26, lerp(1.0, 1.28, seg(u, .3, .45)), -.1, .4), 1, yaw=.72, pitch=-.02, brows=.9, blink=lt - 2.4)
        for i, (o, p, q, h) in enumerate(SPK):
            o.location = (9 * (p - .5), 5.6 + 4 * q, 4 * h + .1 * math.sin(.7 * t + i))
        dolly(ease(u), (-.35, -.55, 1.35), (.45, .85, 1.45), (-.10, 4.3, 1.20), (.42, 4.4, 1.35), lerp(24, 27, u), (.05, -.05))
        return {}
    return anim


def s_house(S, T):
    """Burghi demonstrates it on himself: a house made of ginger bread; he moves in with a suitcase, hangs up his cap, then bites a piece out of the window frame, the door, the roof; the house becomes smaller and he larger; at last he stands with the chimney in his claw in the open."""
    P.air("day48", 1.05)
    ground((.15, .15, .050), (.10, .16, .045), amp=.06, seed=13)
    for i in range(10):
        x = -5.4 + 1.2 * i
        cyl(O.WOOD(0), None, (x, 8.2 + .5 * (i % 3), .5), .07, 1.2)
        for j in range(3):
            ball((GREEN(0), GREEN(1), OLIV())[(i + j) % 3], None, (x + .25 * math.cos(2.1 * j), 8.2 + .5 * (i % 3), 1.35 + .35 * (j == 1)), (.52, .4, .48))
    gb = K.pbr("w_gng", (.40, .20, .060), .8, bump=.4, bscale=9)
    HS = K.empty("hse", (.35, 5.0, 0))
    PC = []

    def pc(o, n_):
        PC.append((o, n_, tuple(o.location), tuple(o.scale)))
    for j in range(3):
        for i in range(5):
            if i == 2 and j < 2:
                continue
            pc(hb(gb, HS, (-.80 + .40 * i, 0, .22 + .42 * j), (.19, .55, .20), bevel=.05), 2 * i + 3 * j)
    for i in range(6):
        for q in (-1, 1):
            pc(hb((S0.TOM(), IVOR())[i % 2], HS, (-.90 + .36 * i, q * .32, 1.62), (.18, .42, .045), (-q * .62, 0, 0), bevel=.03), 12 + i)
    for i in range(7):
        pc(ball(MUST(), HS, (-.90 + .30 * i, -.60, 1.36), .06), 3 + i)
    CH = K.empty("chm", (0, 0, 0))
    hb(LEATHER(), CH, (0, 0, 0), (.11, .11, .22), bevel=.03)
    hb(IVOR(), CH, (0, 0, .22), (.14, .14, .04), bevel=.03)
    b = insp()
    r = random.Random(2)
    CB = [(ball(gb, None, (0, 0, -9), .022), r.random(), r.random()) for _ in range(20)]
    keylight(1.0, (0, 2.8, 1.4))

    def anim(t, lt, u):
        e_ = seg(u, .16, .80) * 19
        for o, n_, l_, s_ in PC:
            k = max(0, min(1, (e_ - n_) * 1.2))
            o.scale = tuple(q * max(.001, 1 - k) for q in s_)
        g = 1 + .28 * seg(u, .16, .80)
        chw = abs(math.sin(10 * t)) * (.16 < u < .80)
        b.scale = (g, g, g)
        x = lerp(-.95, .35, ease(seg(u, .0, .14)))
        bu(T, t, lt, b, x, lerp(4.05, 4.15, u), .12 * math.sin(4 * t), look=(.6 * math.sin(3 * t), .2), wide=lerp(1.0, 1.5, seg(u, .8, .9)), brow=.8, tilt=.06 * math.sin(10 * t), nod=.06 * chw, arms=(2.0 + .5 * chw, 2.0 + .5 * (1 - chw) * (.16 < u < .8) + .4 * seg(u, .82, .9)), blink=lt - 2.8)
        up = ease(seg(u, .72, .86))
        CH.location = Vector((.95, 5.0, 1.95)).lerp(Vector((1.02, 3.72, 1.62)), up)
        for o, p, q in CB:
            e = (1.6 * t + p) % 1
            o.location = (x + .6 * (q - .5), 3.6, 1.35 + .3 * e - 1.4 * e * e) if .18 < u < .8 else (0, 0, -9)
        dolly(u, (-.75, -.75, 1.05), (.45, -.45, 1.25), (.05, 4.5, 1.05), (.30, 4.5, 1.10), 24, (-.05, .05))
        return {}
    return anim


def s_court(S, T):
    """A very big witness stand for a very small tube: a hundred empty chairs behind; Ziad in front of it goes along the rows with a lantern: nobody; he lifts the one tube into the light: alone it stands on its cushion."""
    P.air("room48", .80)
    room(0)
    for j in range(3):
        for i in range(9):
            x, y = -3.6 + .90 * i, 5.9 + .75 * j
            hb((S0.TOM(), PETR(), OLIV())[j], None, (x, y, .42 + .16 * j), (.25, .22, .04), bevel=.02)
            hb((S0.TOM(), PETR(), OLIV())[j], None, (x, y + .22, .80 + .16 * j), (.25, .025, .30), bevel=.02)
            for q in (-1, 1):
                cyl(O.WOOD(1), None, (x + q * .20, y - .16, .20 + .08 * j), .018, .42 + .16 * j)
    WS = K.empty("wst", (.55, 4.4, 0))
    hb(O.WOOD(0), WS, (0, 0, .42), (.46, .34, .42), bevel=.04)
    hb(O.WOOD(1), WS, (0, 0, .87), (.54, .40, .035), bevel=.02)
    for i in range(5):
        cyl(BRAS(), WS, (-.36 + .18 * i, -.36, .42), .022, .62)
    CU = ball(S0.TOM(), WS, (0, -.02, .95), (.27, .20, .08))
    for q in (-1, 1):
        for w in (-1, 1):
            ball(MUST(), WS, (q * .24, -.02 + w * .17, .95), .032)
    SM, G_ = tube(s=.95, n=40)
    sl = K.light("SPOT", (.55, 3.0, 4.4), 210, (1, .84, .52), .15, tgt=(.55, 4.4, 1.0))
    pl = K.light("POINT", (.55, 4.0, 1.35), 7, (.75, 1., .5), .12)
    z = Y0.ziad()
    LA = K.empty("ltn", (0, 0, 0))
    cyl(BRAS(), LA, (0, 0, .13), .075, .025)
    cyl(BRAS(), LA, (0, 0, -.10), .075, .025)
    cyl(glow("w_can", (1, .70, .28), 2.4), LA, (0, 0, .01), .045, .15)
    ring(BRAS(), LA, (0, 0, .20), .055, .008, (PI / 2, 0, 0))
    l2 = K.light("POINT", (0, 0, 0), 16, (1, .74, .40), .06)
    keylight(.90, (0, 2.8, 1.4))
    assert CU and sl and pl

    def anim(t, lt, u):
        k = ease(seg(u, .0, .46))
        tn = ease(seg(u, .46, .58))
        z.location = (lerp(-1.75, -.42, k), lerp(4.7, 3.95, k), 0)
        zi(T, t, z, (lerp(.30, .46, tn), lerp(-.34, -.02, tn), lerp(1.24, 1.12, tn), .1, .3), (lerp(-.44, -.52, tn), -.30, lerp(1.24, 1.06, tn), -.1, .3), 1, yaw=lerp(-.6 + .5 * math.sin(3 * t), .62, tn), pitch=.05, brows=lerp(.3, .8, tn), blink=lt - 2.0)
        LA.location = Vector(z.location) + Vector((lerp(-.46, -.54, tn), -.38, lerp(1.08, .90, tn)))
        LA.rotation_euler = (0, .14 * math.sin(3 * t), 0)
        l2.location = Vector(LA.location) + Vector((0, -.15, 0))
        lf = math.sin(PI * seg(u, .62, .95))
        SM.location = (.55, 4.36, 1.02 + .06 * lf)
        SM.rotation_euler = (0, 0, .4 * t)
        swirl(t, G_)
        dolly(ease(u), (.45, -1.35, 2.05), (.05, .75, 1.35), (-.20, 5, 1.05), (.15, 4.4, 1.12), lerp(22, 27, u), (.05, -.04))
        return {}
    return anim


def s_witness(S, T):
    """Burghi squeezes into the stand next to the tube, claw on the heart of brass, the other one raised, medals of milk bottle tops; swears; thinks; the claw sinks; a bubble of thought over him with... nothing in it."""
    P.air("room48", 1.05)
    room(0)
    hb(O.WOOD(0), None, (0, 4.3, .42), (.95, .34, .42), bevel=.04)
    hb(O.WOOD(1), None, (0, 4.3, .87), (1.05, .40, .035), bevel=.02)
    for i in range(9):
        cyl(BRAS(), None, (-.80 + .20 * i, 3.94, .42), .022, .62)
    SM, G_ = tube(s=.95, n=36)
    b = insp()
    B_ = bpy.data.objects["b_body"]
    for i in range(3):
        cyl((MUST(), S0.TOM(), BRAS())[i], B_, (-.12 + .10 * i, -.262, .12 - .02 * (i == 1)), .042, .012, (PI / 2, 0, 0))
    TH = [ball(IVOR(), None, (0, 0, -9), 1.) for _ in range(3)]
    n = 60
    CL = K.mesh("cld", [(0, 0, 0)] + [((.62 + .07 * math.cos(9 * a)) * math.cos(a), 0, (.36 + .05 * math.cos(9 * a)) * math.sin(a)) for a in np.linspace(0, 2 * PI, n, endpoint=False)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], IVOR(), None)
    CL.modifiers.new("s", "SOLIDIFY").thickness = .05
    MO = K.empty("mth", (0, 0, -9))
    ball(OLIV(), MO, (0, 0, 0), (.018, .018, .035))
    WG = [ball(CREAM(), MO, (q * .035, 0, .01), (.035, .006, .025)) for q in (-1, 1)]
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        SM.location = (.62, 4.25, .91)
        swirl(t, G_)
        sq = ease(seg(u, .0, .14))
        dn = ease(seg(u, .56, .74))
        bu(T, t, lt, b, lerp(-1.5, -.22, sq), 4.75, 0, z=.30, look=(lerp(.1, .4 * math.sin(2.2 * t), dn), lerp(.2, .8, dn)), wide=lerp(1.0, 1.3, dn), brow=lerp(-.2, 1.2, dn), tilt=.04 * math.sin(3 * t) + .14 * dn, nod=-.05, arms=(lerp(2.85, 1.9, dn), lerp(2.2, 2.65 + .08 * math.sin(9 * t), dn)), blink=lt - 1.5)
        for i, o in enumerate(TH):
            k = ease(seg(u, .60 + .05 * i, .66 + .05 * i))
            o.location, o.scale = (.18 + .13 * i, 4.5, 1.82 + .10 * i), ((.030 + .018 * i) * k + .001,) * 3
        k = ease(seg(u, .74, .84))
        CL.location, CL.scale = (.98, 4.6, 2.42 + .02 * math.sin(2 * t)), (max(.001, k),) * 3
        f = (u - .84) / .16
        MO.location = (.45 + 1.1 * f, 4.5, 2.42 + .10 * math.sin(9 * f)) if f > 0 else (0, 0, -9)
        for q, o in zip((-1, 1), WG):
            o.rotation_euler = (0, q * .8 * math.sin(30 * t), 0)
        dolly(u, (-.55, .25, .95), (.25, -.55, 1.45), (.0, 4.4, 1.18), (.12, 4.4, 1.42), 25, (-.05, .05))
        return {}
    return anim


def s_asleep(S, T):
    """What he did that night: the sea shines as bright as never, whales jump, flying fish, lights, a sailor plays the accordion... and in the front of it Burghi in a hammock with a sleeping cap, his back to it all, snores a bubble; Ziad takes a picture with a sigh."""
    P.air("nite48", 1.10)
    stars(480, 109)
    Se = Milk(amp=.7, k=.42)
    hb(O.WOOD(1), None, (0, 3.75, .06), (4.0, .95, .06), bevel=.01)
    for i in range(10):
        hb(O.WOOD(0), None, (0, 2.9 + .19 * i, .122), (4.0, .006, .002), bevel=0)
    for x in (-1.75, 1.35):
        cyl(O.WOOD(0), None, (x, 3.95, 1.0), .055, 1.9)
    HM = K.mesh("ham", np.zeros((40 * 12, 3)), OK.grid(40, 12), S0.TOM(), None)
    HM.modifiers.new("s", "SOLIDIFY").thickness = .015
    a, f = np.meshgrid(np.linspace(-1, 1, 40), np.linspace(-1, 1, 12))
    b = insp(cap=False, bag=False)
    H_ = bpy.data.objects["b_head"]
    K.tube("slp", [(0, .02, .20), (.0, .02, .38), (.12, .0, .52), (.30, -.04, .50), (.42, -.05, .36)], .20, MUST(), H_, [1.35, 1.1, .7, .4, .15])
    ball(IVOR(), H_, (.43, -.05, .32), .055)
    BB = ball(GLASS(.16), None, (0, 0, -9), .1)
    WH = []
    for i in range(2):
        E = K.empty("whl", (0, 0, -9))
        ball(PETR(), E, (0, 0, 0), (1.0, .36, .38))
        ball(IVOR(), E, (-.18, -.05, -.12), (.72, .32, .28))
        ball(INK(), E, (-.70, -.27, .04), .035)
        for q in (-1, 1):
            ball(PETR(), E, (1.10, q * .20, .08), (.16, .26, .04), (0, -.3, q * .4))
        WH.append(E)
    FF = []
    for i in range(7):
        E = K.empty("fly", (0, 0, -9))
        ball(MUST(), E, (0, 0, 0), (.15, .05, .05))
        for q in (-1, 1):
            ball(IVOR(), E, (.0, q * .10, .03), (.06, .10, .008), (q * .4, 0, 0))
        FF.append((E, i))
    DRP = specks(70, .022, 2.0, seed=41)
    z = Y0.ziad((1.85, 3.55, .12))
    CA = K.empty("cam", (0, 0, 0))
    hb(PETR(), CA, (0, 0, 0), (.13, .06, .09), bevel=.02)
    cyl(BRAS(), CA, (0, -.09, 0), .062, .10, (PI / 2, 0, 0))
    fl = K.light("POINT", (1.2, 2.6, 1.5), 0, (1, .92, .72), .2)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, [(-2.2, 9., 1.5 * lt, .10, .1), (2.2, 10.5, 1.4 * lt + 1, .10, .1)])
        sw = .10 * math.sin(1.5 * t)
        sg = .62 * (1 - a ** 2)
        A.put(HM, np.stack([-.20 + 1.52 * a, 3.95 + .34 * f * (1 - .85 * a ** 6) + sw * (1 - a ** 2), 1.42 - sg + .20 * f ** 2 * (1 - a ** 2) ** .5], -1).reshape(-1, 3))
        sn = .5 + .5 * math.sin(1.9 * t)
        bu(T, t, lt, b, -.80, 3.92 + sw, 0, z=.98, look=(0, -.4), wide=.03, brow=.9, arms=(.9, .9 + .1 * sn), blink=0)
        b.rotation_euler = (0, PI / 2 - .12, 0)
        b.location = (-.72, 3.80 + sw, 1.02)
        BB.location = (.60, 3.42 + sw, 1.12 + .02 * sn)
        BB.scale = (.05 + .13 * sn,) * 3
        for i, E in enumerate(WH):
            e = (.24 * t + .5 * i) % 1
            g = seg(e, .0, .62)
            E.location = (-2.9 + 5.0 * i + (1.5 - 3 * g) * (1 if i else -1) * .6, 9.2 + 1.6 * i, -1.2 + 4.3 * math.sin(PI * g) * .75) if e < .62 else (0, 0, -9)
            E.rotation_euler = (0, (1 if i else -1) * lerp(.9, -.9, g), 0 if i else PI)
        for E, i in FF:
            e = (.45 * t + i / 7) % 1
            E.location = (-3.4 + 6.6 * e, 6.0 + .3 * (i % 3), .15 + 1.05 * abs(math.sin(2 * PI * e)))
            E.rotation_euler = (0, -.7 * math.cos(2 * PI * e) * (1 if math.sin(2 * PI * e) > 0 else -1), 0)
        for i, (o, p, q, h) in enumerate(DRP):
            e = (.7 * t + p) % 1
            o.location = (-2.6 + 5 * (i % 2) + 1.8 * (q - .5) * (.4 + e), 9 + h, .2 + 2.4 * e * (1.2 - e) * (.4 + h))
        z.location = (1.95, 3.45, .12)
        zi(T, t, z, (.14, -.38, 1.42, .1, .3), (-.14, -.38, 1.42, -.1, .3), 1, yaw=-.55, pitch=.06, tilt=.06 * math.sin(2 * t), brows=.2, blink=lt - 1.1)
        CA.location = Vector(z.location) + Vector((-.06, -.46, 1.44))
        CA.rotation_euler = (0, 0, -.5)
        fl.data.energy = 90 * math.exp(-((u - .62) / .02) ** 2)
        dolly(u, (.35, -.75, 1.35), (-.15, -1.15, 1.65), (.10, 4.4, 1.22), (.15, 5, 1.30), 23, (.05, -.05))
        return {}
    return anim
