"""FILM 50, scene 14: passengers without tickets, and a farewell.

Lines: 0 B Ziad! on my carpet there are passengers without tickets! | 1 Z small corals... and crabs... and shells! | 2 B how many are they? I shall collect the rent! | 3 Z more than eighty kinds... they travelled five thousand kilometres! | 4 B without an engine?! and without a captain?! | 5 Z the water carried them for about eight months! | 6 B how beautiful this is! an island that brings everyone home! | 7 Z but your island... they rubbed it out! and the scientists wrote it a farewell! | 8 B farewell, my island! I did not know you well!"""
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
SOURCES = [(1, 1, "PLOS ONE"), (3, 3, "PLOS ONE"), (5, 5, "PLOS ONE"), (7, 7, "Eos")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ticket)), dict(t0=w(1) - .3, f=live(s_cabin)), dict(t0=w(2) - .3, f=live(s_rent)), dict(t0=w(3) - .3, f=live(s_line)),
            dict(t0=w(4) - .3, f=live(s_motor)), dict(t0=w(5) - .3, f=live(s_moons)), dict(t0=w(6) - .3, f=live(s_home)), dict(t0=w(7) - .3, f=live(s_rubber)),
            dict(t0=w(8) - .3, f=live(s_wave))]


def shell(par, loc, s=1., m=None, rot=(0, 0, 0)):
    """A little snail shell: a spiral of balls."""
    E = K.empty("shl", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    for k in range(9):
        a, r = .62 * k, .085 * .86 ** k
        ball(m or MUST(), E, (.105 * .86 ** k * math.cos(a), -.012 * k, .105 * .86 ** k * math.sin(a)), (r, r * .8, r))
    return E


def coral(par, loc, s=1., m=None, seed=1):
    """A small branching coral."""
    E = K.empty("crl", loc, par)
    E.scale = (s,) * 3
    r = random.Random(seed)
    for i in range(6):
        a = 2 * PI * i / 6 + r.uniform(-.3, .3)
        q = r.uniform(.08, .16)
        K.tube("crl", [(0, 0, 0), (q * .5 * math.cos(a), q * .5 * math.sin(a), .10), (q * math.cos(a), q * math.sin(a), r.uniform(.18, .28))], .022, m or S0.TOM(), E, [1.2, 1, .8])
        ball(m or S0.TOM(), E, (q * math.cos(a), q * math.sin(a), .22), .024)
    return E


def s_ticket(S, T):
    """The conductor: Burghi with a ticket punch and a lantern bends over the stones of the carpet: under every stone a pair of eyes; all duck; one crab whistles and looks at the sky; a shell hides behind a shell."""
    P.air("sea50", 1.25)
    SK = mapsky(24., 307)
    Se = Sea(.35, (.9, 23), (-13, 13), (130, 80))
    RA = Raft(Se, 330, ((-3.6, 3.6), (3.1, 7.6)), 23, (.09, .22))
    CB = [(Crab([None, MUST(), OLIV()][i % 3]), (-1.35, -.55, .15, 1.95, 2.45)[i], (4.0, 4.7, 3.85, 4.5, 3.9)[i], i) for i in range(5)]
    SH = [(shell(None, (0, 0, -9), 1.5, (PETR(), S0.TOM(), MUST())[i % 3]), (-2.0, -.95, 1.55)[i], (4.6, 3.75, 3.8)[i], i) for i in range(3)]
    b = owner()
    PU = K.empty("pch", (0, 0, 0))
    for q in (-1, 1):
        hb(BRAS(), PU, (.12, 0, q * .035), (.14, .025, .016), (0, q * .20, 0), bevel=.006)
    hb(S0.TOM(), PU, (-.05, 0, 0), (.05, .032, .055), bevel=.01)
    keylight(1.2, (0, 2.4, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        RA.put(t)
        wk = u < .30
        x = lerp(-1.6, .75, ease(seg(u, .0, .30)))
        du = seg(u, .34, .40)
        h = float(Se.h(x, 5.4, t)) + .16
        ck = abs(math.sin(9 * t))
        bu(T, t, lt, b, x, 5.45, lerp(.35, -.1, du), z=h + .05 * abs(math.sin(8 * t)) * wk, look=(lerp(.5, .7 * math.sin(2.6 * t), du), -.75), wide=1.0 + .35 * du, brow=lerp(-.4, 1.0, du), tilt=.08 * math.sin(3 * t), nod=.16, arms=(1.5, 1.65), blink=lt - 1.3)
        PU.location = (x + .52, 5.18, h + .80)
        PU.scale = (1.3, 1.3, 1.3 * (.8 + .4 * ck))
        for c, cx, cy, i in CB:
            q = seg(u, .10 + .05 * i, .16 + .05 * i) * (1 - (seg(u, .34, .38) if i != 3 else 0) * (1 - seg(u, .62 + .05 * i, .70 + .05 * i)))
            c.put(t + i, (cx, cy, float(Se.h(cx, cy, t)) - .16 + .32 * q), 0, 1.7, .4 + .5 * q, (.7, .9) if i == 3 else (.5 if cx < x else -.5, .7), 0)
        for e, cx, cy, i in SH:
            q = seg(u, .12 + .06 * i, .2 + .06 * i) * (1 - seg(u, .35, .40)) + seg(u, .72, .8)
            e.location = (cx, cy, float(Se.h(cx, cy, t)) - .10 + .30 * q)
            e.rotation_euler = (0, .3 * math.sin(3 * t + i), 0)
        dolly(u, (-.95, .85, 1.55), (.35, 1.25, .95), (-.35, 5.0, .88), (.35, 5.0, .72), lerp(23, 28, u), (-.05, .05))
        return {}
    return anim


def s_cabin(S, T):
    """One stone cut open like a doll's house: in every bubble lives somebody: a coral as a potted plant, a crab in a bath tub, a snail on the stairs, a crab with a night lamp; curtains; Ziad draws the big front door aside."""
    P.air("room50", 1.25)
    room(3, 8.4, 311)
    E = K.empty("dol", (.25, 6.2, 1.38))
    a = np.linspace(0, 2 * PI, 90, endpoint=False)
    r = 1.0 + .05 * np.sin(4 * a) + .03 * np.sin(9 * a)
    CT = K.pbr("a_cut", (.74, .56, .28), .9, bump=1.8, bscale=18)
    H_ = [(-.78, .52, .36), (0.02, .62, .40), (.82, .50, .36), (-.95, -.18, .33), (-.18, -.20, .38), (.62, -.24, .36), (-.42, -.84, .28), (.36, -.84, .30)]
    K.mesh("dol", np.stack([1.62 * r * np.cos(a), 0 * a + .30, 1.26 * r * np.sin(a)], -1), [tuple(range(90))], K.pbr("a_bk2", (.30, .20, .085), .95), E, smooth=False)
    # the front as a plate with round holes
    n, k = 170, 130
    X, Z_ = np.meshgrid(np.linspace(-1.8, 1.8, n), np.linspace(-1.45, 1.45, k))
    ins = np.hypot(X / 1.62, Z_ / 1.26) < np.interp(np.arctan2(Z_ / 1.26, X / 1.62) % (2 * PI), np.append(a, 2 * PI), np.append(r, r[0]))
    for x, z_, q in H_:
        ins &= np.hypot(X - x, Z_ - z_) > q
    F = [f for f in OK.grid(n, k) if all(ins.reshape(-1)[v] for v in f)]
    K.mesh("dol", np.stack([X, 0 * X - .10, Z_], -1).reshape(-1, 3), F, CT, E, smooth=False)
    for i, (x, z_, q) in enumerate(H_):
        ring((S0.TOM(), PETR(), MUST())[i % 3], E, (x, -.10, z_), q, .030, (PI / 2, 0, 0))
        hb(O.WOOD(i % 3), E, (x, .08, z_ - q * .66), (q * .72, .18, .012), bevel=0)
    fl = lambda i: (H_[i][0], .02, H_[i][1] - H_[i][2] * .66 + .015)
    coral(E, fl(0), 1.35, S0.TOM(), 3)
    coral(E, fl(5), 1.3, MUST(), 5)
    TB = K.empty("tub", fl(1), E)
    V.lathe("tub", [(.0, .0), (.17, .01), (.23, .12), (.215, .12), (.16, .03), (0, .025)], BRAS(), TB, n=50)
    C1, C2 = Crab(), Crab(OLIV())
    for c in (C1, C2):
        c.E.parent = E
    BB = [(ball(K.pbr("a_bub", (.62, .80, .62), .08, coat=1., alpha=.35), E, (0, 0, 0), .03), i / 9, i) for i in range(9)]
    for i, q in ((2, 1.6), (6, 1.3), (4, 1.0)):
        p = fl(i)
        shell(E, (p[0] - .06 * (i == 4), p[1], p[2] + .10 * q), q, (PETR(), S0.TOM(), OLIV())[i % 3])
    LP = ball(glow("a_ln6", (1, .70, .26), 2.2), E, (H_[3][0], .0, H_[3][1] + .16), .05)
    K.tube("lpc", [(H_[3][0], .0, H_[3][1] + .20), (H_[3][0], .0, H_[3][1] + .33)], .006, INK(), E)
    for q in (-1, 1):
        hb(S0.TOM(), E, (H_[7][0] + q * .22, .0, H_[7][1] + .05), (.05, .02, .24), bevel=.015)
    ring(BRAS(), None, (.25, 6.35, .06), 1.0, .06)
    b = owner()
    z = ziad((-2.05, 5.6, 0))
    DR = pum(None, (0, 0, 0), 1.0, 9, 26)
    keylight(1.35, (0, 2.8, 1.8))
    assert LP

    def anim(t, lt, u):
        o = ease(seg(u, .02, .26))
        DR.location = (lerp(.25, 2.75, o), lerp(5.55, 6.4, o), 1.35)
        DR.scale = (1.55, .30, 1.2)
        DR.rotation_euler = (0, 0, -.9 * o)
        p = fl(1)
        C1.put(t, (p[0], p[1], p[2] + .06), 0, 1.5, 1.0, (.4 * math.sin(2 * t), .5), 0)
        p = fl(3)
        C2.put(t, (p[0], p[1], p[2]), 0, 1.4, .3, (.7, .2), .6)
        for q, e0, i in BB:
            e = (.6 * t + e0) % 1
            q.location = (H_[1][0] + .15 * math.sin(3 * i), -.08, fl(1)[2] + .15 + .35 * e)
            q.scale = (.015 + .02 * e,) * 3
        E.rotation_euler = (0, .02 * math.sin(1.4 * t), .05 * math.sin(.8 * t))
        zi(T, t, z, (lerp(.62, .50, o), -.40, 1.25, .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.0, lean=.04, brows=1.0, blink=lt - 1.4)
        bu(T, t, lt, b, 1.75, 4.55, .75, z=0, look=(-.7, .3 * math.sin(2 * t)), wide=1.3, brow=1.0, tilt=.10 * math.sin(3 * t), arms=(1.9, 1.6), blink=lt - 2.)
        dolly(u, (-.85, .75, 1.65), (.45, 2.0, 1.30), (.0, 6.0, 1.30), (.10, 6.0, 1.42), lerp(24, 28, u), (.05, -.05))
        return {}
    return anim


def s_rent(S, T):
    """A cash desk on the beach stone: a queue of crabs with suitcases; Burghi stamps, moves abacus beads, holds out his hand: the first crab lays a snail shell in it; he bites it: genuine? the queue goes on to the horizon."""
    P.air("eve50", 1.4)
    SK = mapsky(24., 313, warm=True)
    Se = Sea(.35, (.9, 23), (-13, 13), (130, 80))
    RA = Raft(Se, 330, ((-4.0, 4.0), (3.0, 9.0)), 29, (.08, .18))
    D_ = K.empty("dsk", (1.0, 4.9, .14))
    hb(O.WOOD(1), D_, (0, 0, .30), (.62, .28, .30), bevel=.02)
    hb(O.WOOD(0), D_, (0, 0, .62), (.72, .34, .025), bevel=.01)
    AB = K.empty("aba", (.38, .05, .66), D_)
    for q in (-1, 1):
        hb(O.WOOD(2), AB, (q * .24, 0, .20), (.018, .02, .21), bevel=.004)
        hb(O.WOOD(2), AB, (0, 0, .20 + q * .20), (.25, .02, .014), bevel=.004)
    BE = []
    for j in range(4):
        cyl(BRAS(), AB, (0, 0, .07 + .09 * j), .005, .46, (0, PI / 2, 0))
        for i in range(6):
            BE.append((ball((S0.TOM(), PETR(), MUST(), IVOR())[j], AB, (0, 0, .07 + .09 * j), (.022, .036, .036)), i, j))
    CR = []
    for i in range(9):
        c = Crab([None, OLIV(), MUST()][i % 3])
        U_ = K.empty("cas", (0, 0, 0))
        hb((LEATHER(), PETR(), S0.TOM())[i % 3], U_, (0, 0, 0), (.085, .035, .06), bevel=.012)
        ring(BRAS(), U_, (0, 0, .07), .025, .007, (PI / 2, 0, 0))
        CR.append((c, U_, i))
    SL = shell(None, (0, 0, -9), 1.2, MUST())
    b = owner()
    keylight(1.2, (0, 2.6, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        RA.put(t)
        for o, i, j in BE:
            q = (i + j) % 6 / 6 < seg(u, .1 + .12 * j, .35 + .15 * j)
            o.location.x = -.20 + .045 * i + (.13 if q else 0)
        st = 4 * seg(u, .1, .9)
        m = int(st) + ease(min(1, 2.2 * (st - int(st))))
        for c, U_, i in CR:
            k = i - m * .55
            x, y = .18 - .62 * k, 4.55 + .42 * max(0, k)
            if k < -.4:
                x, y = .18 + .9 * (-k), 4.25
            h = float(Se.h(x, y, t)) + .20
            c.put(t + i, (x, y, h), .15, 1.6, .4 + .5 * abs(math.sin(2 * t + i)), (.6, .5), 1)
            U_.location = (x - .24, y - .12, h + .12)
            U_.rotation_euler = (0, .15 * math.sin(6 * t + i), 0)
        h = float(Se.h(1., 5.6, t)) + .16
        gi = seg(u, .28, .44)
        bt = seg(u, .50, .60) * (1 - seg(u, .74, .82))
        bu(T, t, lt, b, 1.0, 5.65, -.25, z=h + .10, look=(-.6 * (1 - bt), lerp(-.3, -.1, bt)), wide=1.1 + .2 * bt, brow=lerp(.3, 1., bt), tilt=.08 * math.sin(3 * t), nod=.05, arms=(1.6 + .5 * bt, 1.5 + .25 * abs(math.sin(5 * t))), blink=lt - 1.5)
        p = Vector((.30, 4.6, .55)).lerp(Vector((.55, 5.2, .92)), gi).lerp(Vector((.86, 5.2, 1.22)), ease(bt))
        SL.location = p if u > .26 else (0, 0, -9)
        SL.rotation_euler = (0, 2 * t, 0)
        dolly(u, (.85, .65, 1.15), (-.55, .75, 1.35), (.35, 5.2, .92), (.10, 5.2, .92), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_line(S, T):
    """The railway of the sea: a globe-round piece of ocean; along a dotted line runs a little train of pumice stones, every stone with passengers; stations with bells: volcano, atoll, reef, harbour; Ziad in station master's pose lifts the signal."""
    P.air("map50", 1.25)
    SK = mapsky(26., 317)
    R_ = 9.2
    n, k = 120, 50
    A_, B__ = np.meshgrid(np.linspace(-.62, .62, n), np.linspace(-.55, .55, k))
    X, Y, Z_ = R_ * np.sin(A_) * np.cos(B__), 9.0 + R_ * np.sin(B__), R_ * np.cos(A_) * np.cos(B__) - R_ + .55
    K.mesh("glb", np.stack([X, Y, Z_], -1).reshape(-1, 3), OK.grid(n, k), CHRT(), None)

    def P_(a, q, up=0.):
        r = R_ + up
        return Vector((r * math.sin(a) * math.cos(q), 9.0 + r * math.sin(q), r * math.cos(a) * math.cos(q) - R_ + .55))

    for i in range(9):
        a = -.56 + .14 * i
        K.tube("mer", [tuple(P_(a, -.2 + .045 * j, .012)) for j in range(17)], .012, IVOR(), None)

    def way(e):
        return -.40 + .80 * e, -.12 + .10 * math.sin(4.5 * e)
    for i in range(46):
        a, q = way(i / 45)
        o = hb(S0.TOM(), None, tuple(P_(a, q, .015)), (.045, .022, .008), (0, a, 0), bevel=0)
    for i, e in enumerate((0, .36, .68, 1.)):
        a, q = way(e)
        E = K.empty("sta", tuple(P_(a, q + .05, 0)))
        E.rotation_euler = (0, a, 0)
        cyl(O.WOOD(1), E, (.28, 0, .32), .022, .64)
        ball(BRAS(), E, (.28, -.02, .60), (.07, .07, .085))
        if i == 0:
            K.prim("cone", "vol", K.pbr("a_vlc", (.13, .12, .075), .9, bump=1.2, bscale=14), E, loc=(-.25, .3, .32), radius1=.55, radius2=.12, depth=.66, vertices=40)
            cyl(glow("a_lvv", (1, .22, .030), 1.2), E, (-.25, .3, .65), .11, .02)
        elif i == 1:
            ring(SND(), E, (-.2, .2, .03), .30, .075)
            palm(E, (.08, .25, .04), .55, .2, 3)
        elif i == 2:
            for j in range(4):
                coral(E, (-.4 + .22 * j, .25, 0), 1.2, (S0.TOM(), MUST(), OLIV())[j % 3], j)
        else:
            hb(IVOR(), E, (.55, .4, .25), (.16, .16, .25), bevel=.01)
            for j in range(3):
                hb((S0.TOM(), IVOR())[j % 2], E, (.55, .4, .58 + .16 * j), (.12 - .015 * j, .12 - .015 * j, .08), bevel=.01)
            ball(glow("a_ln6", (1, .70, .26), 2.2), E, (.55, .4, 1.06), .08)
    TR = []
    for i in range(6):
        E = K.empty("wag", (0, 0, 0))
        pum(E, (0, 0, .10), .17, i + 3, 8)
        TR.append((E, i))
    CB = [Crab([None, OLIV(), MUST()][i % 3]) for i in range(6)]
    for c, (E, i) in zip(CB, TR):
        c.E.parent = E
    LK = [K.tube("lnk", [(0, 0, -9 - .1 * i) for i in range(4)], .008, LEATHER(), None) for _ in range(5)]
    for i in range(17):
        hb(O.WOOD(i % 3), None, (-4 + .5 * i, 4.85, .03), (.24, .62, .035), bevel=.008)
    hb(MUST(), None, (0, 4.30, .072), (4.2, .05, .004), bevel=0)
    z = ziad((-1.55, 4.8, .07))
    SG = K.empty("sig", (-.75, 4.6, 1.42))
    cyl(O.WOOD(1), None, (-.75, 4.64, .76), .030, 1.42)
    hb(S0.TOM(), SG, (.24, 0, 0), (.26, .015, .055), bevel=.01)
    cyl(MUST(), SG, (.46, -.02, 0), .075, .03, (PI / 2, 0, 0), n=40)
    b = owner()
    keylight(1.3, (0, 2.8, 2.))

    def anim(t, lt, u):
        SK(t)
        k = ease(seg(u, .10, .94)) * .5 + seg(u, .10, .94) * .5
        P0 = []
        for E, i in TR:
            e = 1.16 * k - .032 * i - .0
            e = max(-.05, min(1.02, e))
            a, q = way(e)
            p = P_(a, q, .02 + .02 * abs(math.sin(7 * t + i)))
            E.location, E.rotation_euler = p, (0, a + .06 * math.sin(6 * t + i), 0)
            CB[i].put(t + i, (0, -.02, .24), 0, .85, .6 + .5 * math.sin(5 * t + i), (.6, .2), 0)
            P0.append(p + Vector((0, -.1, .10)))
        for i, o in enumerate(LK):
            A.pts(o, [tuple(P0[i].lerp(P0[i + 1], j / 3) - Vector((0, 0, .03 * math.sin(PI * j / 3)))) for j in range(4)])
        up = ease(seg(u, .06, .16))
        SG.rotation_euler = (0, .1 - .8 * up, 0)
        zi(T, t, z, (.50, -.26, lerp(1.10, 1.36, up), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.0, lean=.03, brows=1.0, blink=lt - 1.6)
        bu(T, t, lt, b, 1.85, 5.0, .55, z=.05, look=(lerp(-.8, .2, k), -.1), wide=1.25, brow=1.0, tilt=.10 * math.sin(3 * t), arms=(1.6, 1.9), blink=lt - 2.4)
        dolly(u, (-.95, -.1, 1.55), (.55, .55, 1.85), (-.30, 7.5, 1.0), (.30, 7.5, 1.02), lerp(23, 24, u), (.05, -.05))
        return {}
    return anim


def s_motor(S, T):
    """Half water, half air: above, the stone; below, Burghi hangs head down in the water with a spanner and looks for the engine: he knocks: only a barnacle opens its door; a fish shrugs with both fins; bubbles from his hat."""
    P.air("deep50", 1.45)
    Se = Sea(.35, (4.2, 16), (-9, 9), (90, 50))
    for o in [Se.o]:
        o.location.z = 1.75
    hb(K.pbr("a_skb", (.62, .56, .30), .9, emit=(.80, .60, .24), es=.35), None, (0, 16.5, 5.2), (16, .1, 3.45), bevel=0)
    WL = K.tube("wln", [(0, 0, .1 * i) for i in range(60)], .022, IVOR(), None)
    ST = pum(None, (0, 0, 0), .95, 9, 26)
    for i in range(7):
        w = 1.1 * PI + .8 * PI * i / 6
        E = K.empty("bcl", (.93 * math.cos(w), -.25, .86 * math.sin(w)), ST)
        K.prim("cone", "bcl", IVOR(), E, radius1=.075, radius2=.035, depth=.09, rot=(PI / 2, 0, 0), vertices=9)
        ball(INK(), E, (0, -.045, 0), .028)
    coral(ST, (-.55, -.35, .62), .9, S0.TOM(), 7)
    EY = Eyes(ST, (-.45, -.93, -.05), 1.2, .10)
    b = owner()
    FH = Y0.Fish(S0.TOM(), IVOR(), False)
    SP_ = K.empty("spn", (0, 0, 0))
    hb(STEEL(), SP_, (0, 0, .14), (.025, .014, .17), bevel=.006)
    for q in (-1, 1):
        hb(STEEL(), SP_, (q * .04, 0, .33), (.018, .014, .045), (0, q * .3, 0), bevel=.005)
    BB = [(ball(K.pbr("a_bub", (.62, .80, .62), .08, coat=1., alpha=.35), None, (0, 0, -9), .05), i / 20, random.Random(i).uniform(-1, 1)) for i in range(20)]
    keylight(1.15, (0, 2.6, 1.2))

    def anim(t, lt, u):
        Se.put(t)
        yy = 5.4
        A.pts(WL, [(-4.5 + 9 * i / 59, yy - .55, 1.75 + .05 * math.sin(.6 * i + 2 * t)) for i in range(60)])
        ST.location = (.45, yy + .35, 1.80 + .04 * math.sin(1.6 * t))
        ST.rotation_euler = (0, .05 * math.sin(1.4 * t), 0)
        EY.put((-.5, -.8), 1.0, lt - 1.8, 1.0)
        dv = ease(seg(u, .0, .14))
        kn = abs(math.sin(11 * t)) * (.18 < u < .46)
        x = -.72
        b.rotation_mode = "XYZ"
        bu(T, t, lt, b, x, 5.0, .2, z=lerp(2.9, 1.95, dv) + .03 * math.sin(2 * t), look=(.7, .2), wide=1.25, brow=1.0, tilt=.08 * math.sin(3 * t), arms=(1.6, 1.8 + .4 * kn), blink=lt - 1.4)
        b.rotation_euler = (0, PI + .14 * math.sin(1.7 * t), 0)
        SP_.location = (x + .40, 4.75, 1.18 + .06 * kn)
        SP_.rotation_euler = (0, .9 - .5 * kn, 0)
        s = seg(u, .55, .64)
        FH.put(t, (lerp(3.2, 1.35, ease(seg(u, .20, .50))), 4.6, .62 + .05 * math.sin(2 * t) + .06 * math.sin(PI * seg(u, .62, .74))), (0, 0, 0), .85, .4, (-.7, .5))
        for o, p, q in BB:
            e = (.7 * t + p) % 1
            o.location = (x + .25 * q, 4.85, lerp(.45, 1.72, e)) if dv > .9 else (0, 0, -9)
            o.scale = (.018 + .025 * abs(q),) * 3
        dolly(u, (.75, .55, 1.65), (-.45, .95, .95), (.05, 5.2, 1.35), (.05, 5.2, 1.12), lerp(24, 26, u), (.06, -.06))
        return {} if s >= 0 else {}
    return anim


def s_moons(S, T):
    """Eight months: eight paper moons on threads, one after another lights up while the raft glides beneath from left to right through the night; on the stones the passengers sleep in caps; Ziad in the boat winds the moons on with a crank."""
    P.air("nite50", 1.5)
    stars(200, 331, y=(24, 27))
    Se = Sea(.6, (.8, 25), (-14, 14), (140, 90), K.pbr("a_wtn", (.025, .10, .080), .16, coat=1.))
    MN = []
    for i in range(8):
        E = K.empty("mon", (-4.2 + 1.2 * i, 9.5, 3.0 + .55 * math.sin(PI * (i + .5) / 8)))
        gm = K.pbr("a_mo%d" % i, (.60, .46, .20), .8, emit=(1, .74, .34), es=.0)
        ph = i / 8
        a = np.linspace(-PI / 2, PI / 2, 24)
        c = math.cos(PI * (.12 + .88 * ph))
        out = np.concatenate([np.stack([.42 * np.cos(a), 0 * a, .42 * np.sin(a)], -1), np.stack([.42 * c * np.cos(a[::-1]), 0 * a, .42 * np.sin(a[::-1])], -1)])
        K.mesh("mon", out, [tuple(range(48))], gm, E, smooth=False)
        ring(BRAS(), E, (0, .02, 0), .44, .014, (PI / 2, 0, 0))
        K.tube("mot", [(0, 0, .44), (0, 0, 4)], .007, LEATHER(), E)
        MN.append((E, gm, i))
    RA = [(pum(None, (0, 0, -9), .20 + .10 * random.Random(i).random(), i + 1, 7), random.Random(i).uniform(-1.7, 1.7), random.Random(i + 50).uniform(5.4, 7.3), i) for i in range(20)]
    CB = [(Crab([None, OLIV(), MUST()][i % 3]), i) for i in range(5)]
    CA = []
    for i in range(5):
        E = K.empty("nap", (0, 0, 0))
        K.prim("cone", "nap", (S0.TOM(), PETR(), IVOR())[i % 3], E, loc=(0, 0, .08), radius1=.075, radius2=.008, depth=.18, vertices=24)
        ball(MUST(), E, (0, 0, .18), .022)
        CA.append(E)
    LG = K.light("POINT", (0, 7, 2.6), 90, (1, .76, .40), .3)
    B_ = Y0.Boat(False, False)
    z = ziad((0, 0, 0))
    CK = K.empty("crk", (0, 0, 0))
    ring(BRAS(), CK, (0, 0, 0), .16, .02, (PI / 2, 0, 0))
    hb(BRAS(), CK, (0, 0, 0), (.16, .012, .014), bevel=0)
    ball(S0.TOM(), CK, (.16, -.06, 0), .035)
    keylight(.75, (0, 2.8, 1.6))

    def anim(t, lt, u):
        Se.put(t)
        k = 8 * seg(u, .06, .94)
        for E, gm, i in MN:
            on = max(0, 1 - abs(k - i - .5) * 1.1) + .10 * (k > i)
            gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.35 * min(1, on)
            E.rotation_euler = (0, .10 * math.sin(1.3 * t + i), 0)
        x0 = lerp(-2.4, 2.5, seg(u, .06, .94))
        LG.location = (x0, 7.4, 2.7)
        for o, x, y, i in RA:
            X = x0 + x
            o.location = (X, y, float(Se.h(X, y, t)) + .08)
            o.rotation_euler = (.1 * math.sin(1.5 * t + i), .1 * math.sin(1.2 * t + 2 * i), i)
        for c, i in CB:
            o, x, y, _ = RA[i]
            r = o.scale[0]
            c.put(t * .3 + i, (x0 + x, y - .02, o.location.z + r * .72), 0, 1.35, .15, (0, -.9), 0)
            CA[i].location = (x0 + x, y - .02, o.location.z + r * .72 + .25)
            CA[i].rotation_euler = (0, .35 + .1 * math.sin(2 * t + i), 0)
        h = float(Se.h(-1.75, 4.9, t))
        B_.put(t, (-1.75, 5.1, h + .02), .06, 1, 0, .05)
        z.location = (-1.85, 5.05, h + .13)
        w = 5 * t
        CK.location, CK.rotation_euler = (-1.18, 4.75, h + 1.12), (0, w, 0)
        zi(T, t, z, (.62 + .16 * math.cos(w), -.38, .99 - .16 * math.sin(w), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.08, lean=.04, brows=.9, blink=lt - 1.6)
        dolly(u, (-.75, -.35, 1.25), (.55, -.05, 1.45), (-.25, 7, 1.75), (.35, 7, 1.75), lerp(21, 22, u), (.05, -.05))
        return {}
    return anim


def s_home(S, T):
    """The arrival at the reef: under the clear water a garden of coral with lanterns like a village; from above the stones float in; the crabs sail down on little parachutes of leaves with their suitcases; relatives wave; Burghi's face, touched, looks in through the surface."""
    P.air("deep50", 1.6)
    R0 = random.Random(5)
    ground((.42, .33, .15), (.28, .22, .09), amp=.10, seed=71)
    for i in range(26):
        x, y = R0.uniform(-4.2, 4.2), R0.uniform(5.6, 9.6)
        coral(None, (x, y, 0), R0.uniform(2.0, 4.6), (S0.TOM(), MUST(), OLIV(), COPP(1), PETR())[i % 5], i)
    for i in range(8):
        x, y = R0.uniform(-3.6, 3.6), R0.uniform(6.0, 8.5)
        ball((OLIV(), MUST(), PETR())[i % 3], None, (x, y, .1), (.45, .4, .32))
    LN_ = [(ball(glow("a_ln7", (1, .72, .30), 1.9), None, (-2.8 + 1.1 * i, 5.4 + .25 * (i % 2), .75 + .12 * math.sin(i)), .055), i) for i in range(6)]
    K.tube("gar", [(-3.4 + .14 * i, 5.4 + .12 * math.sin(.4 * i), .86 + .10 * math.cos(.8 * i)) for i in range(50)], .010, LEATHER(), None)
    CB = []
    for i in range(5):
        c = Crab([None, OLIV(), MUST()][i % 3])
        L_ = K.empty("par", (0, 0, 0))
        n, k = 24, 8
        a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
        K.mesh("par", np.stack([.30 * q * np.cos(a), .30 * q * np.sin(a), .16 * (1 - q * q) + .012 * np.cos(8 * a) * q], -1).reshape(-1, 3), OK.grid(n, k), (OLIV(), S0.TOM(), MUST())[i % 3], L_)
        for j in range(4):
            K.tube("prl", [(.28 * math.cos(PI / 2 * j + .4), .28 * math.sin(PI / 2 * j + .4), 0), (0, 0, -.38)], .004, IVOR(), L_)
        U_ = K.empty("cas", (0, 0, 0))
        hb((LEATHER(), S0.TOM(), PETR())[i % 3], U_, (0, 0, 0), (.085, .035, .06), bevel=.012)
        CB.append((c, L_, U_, i))
    FM = [(Crab([MUST(), None, OLIV()][i % 3]), i) for i in range(5)]
    ST = [(pum(None, (0, 0, -9), .22 + .06 * (i % 3), i + 4, 7), i) for i in range(7)]
    SF = hb(glow("a_srf", (.75, .72, .34), .55), None, (0, 9.2, 3.9), (9, 4.5, .02), bevel=0)
    b = owner()
    FI = [(Y0.Fish((S0.TOM(), MUST())[i % 2], IVOR(), False), i) for i in range(4)]
    keylight(1.35, (0, 2.8, 2.2))
    assert SF

    def anim(t, lt, u):
        for o, i in LN_:
            o.location.z = .75 + .10 * math.cos(.8 * i) + .03 * math.sin(2 * t + i)
        for o, i in ST:
            o.location = (-3.2 + 1.05 * i + .5 * u, 6.2 + .5 * (i % 2), 3.12 + .05 * math.sin(2 * t + i))
        for c, L_, U_, i in CB:
            e = seg(u, .04 + .09 * i, .52 + .09 * i)
            x = -1.9 + 1.0 * i + .22 * math.sin(3 * t + i) * (1 - e)
            z_ = lerp(3.0, .14, e)
            c.put(t + i, (x, 5.0, z_), 0, 1.6, .5 + .6 * (e >= 1), (0, -.6 if e < 1 else .4), .5)
            L_.location, L_.rotation_euler = (x, 5.0, z_ + .72 - .5 * seg(u, .56 + .09 * i, .62 + .09 * i)), (0, .15 * math.sin(3 * t + i), 0)
            L_.scale = (1.35 * max(.001, 1 - seg(u, .54 + .09 * i, .62 + .09 * i)),) * 3
            U_.location = (x + .26, 4.92, z_ + .12)
        for c, i in FM:
            c.put(t + 2 * i, (-2.4 + 1.0 * i, 4.55 - .1 * (i % 2), .10 + .08 * abs(math.sin(6 * t + i))), 0, 1.35, 1.6, (0, .9), 0)
        for h, i in FI:
            h.put(t + i, ((-4 + 2.2 * i + .5 * t) % 9 - 4.5, 7.2, 1.7 + .3 * math.sin(t + i)), (0, 0, PI), .5, .3, (0, .3))
        d = ease(seg(u, .10, .40))
        bu(T, t, lt, b, 1.85, 5.9, -.25, z=lerp(3.6, 2.35, d) + .03 * math.sin(2 * t), look=(-.6, -.8), wide=1.15, brow=lerp(.4, 1.1, d), tilt=-.12, nod=.16, arms=(1.6, 1.6), blink=lt - 2.)
        dolly(u, (-.85, .65, 2.2), (.35, -.15, 1.35), (-.15, 5.8, 1.95), (.05, 5.9, 1.38), lerp(23, 21, u), (-.05, .05))
        return {}
    return anim


def s_rubber(S, T):
    """The giant sheet map on the wall; Ziad and a scientist in a brown hat push a rubber as big as a sofa over the drawn island: swish: the outline turns to crumbs; a card with a black ribbon and a few lines is pinned below; Burghi takes off his hat."""
    P.air("room50", 1.25)
    ground((.36, .27, .13), (.25, .18, .08), amp=.004, seed=73)
    hb(K.pbr("a_wl9", (.13, .19, .12), .9, bump=.5, bscale=9), None, (0, 7.6, 1.8), (7, .05, 3), bevel=0)
    hb(PAP(), None, (.2, 7.0, 1.60), (2.05, .03, 1.22), bevel=.01)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (.2, 6.98, 1.60 + q * 1.24), .05, 4.3, (0, PI / 2, 0))
    for i in range(7):
        hb(CHRT(), None, (-1.55 + .58 * i, 6.965, 1.60), (.006, .004, 1.18), bevel=0)
    for i in range(4):
        hb(CHRT(), None, (.2, 6.965, .85 + .5 * i), (2.0, .004, .006), bevel=0)
    a, r = M0.coast(3)
    pt = [(.2 + 1.9 * r[i % 48] * math.cos(a[i % 48]), 6.955, 1.68 + 1.25 * r[i % 48] * math.sin(a[i % 48])) for i in range(49)]
    SG_ = []
    for i in range(48):
        o = K.tube("isl", [pt[i], tuple((np.array(pt[i]) + pt[i + 1]) / 2), pt[i + 1]], .020, S0.TOM(), None)
        SG_.append((o, (pt[i][0] + pt[i + 1][0]) / 2, i))
    for i in range(12):
        x = -.45 + .115 * i
        o = K.tube("hat", [(x, 6.955, 1.45 + .1 * math.sin(i)), (x + .08, 6.955, 1.60 + .1 * math.sin(i)), (x + .16, 6.955, 1.75 + .1 * math.sin(i))], .008, S0.TOM(), None)
        SG_.append((o, x + .08, 48 + i))
    RB = K.empty("rub", (0, 0, 0))
    hb(COPP(1), RB, (0, 0, .0), (.34, .17, .62), bevel=.06)
    hb(PETR(), RB, (0, 0, .16), (.355, .185, .30), bevel=.03)
    CR = [(ball(COPP(1), None, (0, 0, -9), (.02, .012, .012)), random.Random(i)) for i in range(60)]
    CR = [(o, r_.random(), r_.uniform(-1, 1), r_.random()) for o, r_ in CR]
    DD = deed(None, (0, 0, -9), 1.0)
    hb(INK(), DD, (.16, -.02, .22), (.12, .004, .022), (0, .78, 0), bevel=0)
    f = D0.sci("clerk1", 1.0, fur=False) if False else folk("clerk1", (0, 0, 0), 0, 1.02)
    b = owner()
    HD = bpy.data.objects["b_head"]
    HT = next(o for o in HD.children if o.name.startswith("sth"))
    HT.parent = None
    z = ziad((0, 0, 0))
    keylight(1.25, (0, 2.8, 1.8))

    def anim(t, lt, u):
        k = seg(u, .06, .50)
        w = math.sin(22 * t) * (0 < k < 1)
        x = lerp(-1.15, 1.75, ease(k) * .4 + k * .6)
        RB.location = (x, 6.72, 1.66 + .22 * w)
        RB.rotation_euler = (0, .16 + .05 * w, 0)
        for o, cx, i in SG_:
            o.scale = (.0001,) * 3 if x > cx + .05 else (1,) * 3
        for o, p, q, s in CR:
            t0 = .10 + .38 * p
            e = seg(u, t0, t0 + .16)
            X = lerp(-1.0, 1.4, p)
            o.location = (X + .25 * q * e, 6.6 - .5 * s * e, max(.02, 1.65 + .5 * q - 2.4 * e * e)) if e > 0 else (0, 0, -9)
        zx = x - .78
        z.location = (max(-1.85, min(zx, .35)) if k < 1 else lerp(.35, -.55, ease(seg(u, .52, .66))), 6.05, 0)
        q = x - z.location.x
        dn = seg(u, .50, .58)
        pn = seg(u, .62, .72)
        zi(T, t, z, (lerp(min(.72, q - .30), .42, dn), lerp(-.10, -.30, dn), lerp(1.45 + .16 * w, 1.05 + .25 * pn, dn), .1, .2), (lerp(-.05, -.32, dn), lerp(-.20, -.26, dn), lerp(1.30, 1.0, dn), -.1, .3), 1, yaw=lerp(.5, .15, dn), pitch=.0, lean=.05, brows=lerp(.6, -.1, dn), blink=lt - 1.8)
        f.R.location, f.R.rotation_euler = (min(2.25, x + .85), 6.0, 0), (0, 0, lerp(-1.4, -.4, dn))
        f.pose(t, (-.3 * (1 - dn), -.2 * dn), .8, -.2, 0, .12 * dn, 0, .05 * (1 - dn), 0, blink=lt - 2.2, a=(.20, -.42, 1.15 + .12 * w) if dn < .3 else hnd(1, .3), b=(-.20, -.42, 1.15 + .12 * w) if dn < .3 else hnd(-1, .3))
        p = ease(seg(u, .56, .72))
        DD.location = (lerp(-.2, .28, p), lerp(5.6, 6.90, p), lerp(1.2, 1.66, p)) if u > .56 else (0, 0, -9)
        ho = ease(seg(u, .72, .84))
        bu(T, t, lt, b, -1.55, 4.75, .45 - .2 * ho, z=0, look=(.6 * (1 - ho), lerp(.4, -.6, ho)), wide=lerp(1.35, .75, ho), brow=lerp(1.2, .5, ho), tilt=.10 * ho, nod=.10 * ho, arms=(1.5, 1.6 + .5 * math.sin(PI * ho)), blink=lt - 2.6)
        bpy.context.view_layer.update()
        hm = HD.matrix_world
        HT.location = (hm @ Vector((.02, .02, .42))).lerp(Vector((-1.12, 4.45, .85)), ho)
        HT.rotation_euler = (hm.to_euler()[0], hm.to_euler()[1] + 1.2 * ho, hm.to_euler()[2])
        dolly(u, (-.75, .75, 1.45), (.45, 1.15, 1.45), (.05, 6.2, 1.32), (-.20, 6.2, 1.28), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_wave(S, T):
    """Evening. On a pier Burghi waves a spotted handkerchief; far out lies his island as a mere line drawn on the air, with a dotted palm; it draws itself back, dot by dot, until only one dot is left, that twinkles like a star; he wrings out the handkerchief."""
    P.air("eve50", 1.4)
    SK = mapsky(25., 337, warm=True)
    Se = Sea(.7, (.9, 25), (-14, 14), (140, 90))
    for i in range(12):
        hb(O.WOOD(i % 3), None, (-1.15, 4.0 + .28 * i, .34), (.72, .125, .03), bevel=.008)
    for q in (-1, 1):
        for i in range(3):
            cyl(O.WOOD(1), None, (-1.15 + q * .66, 4.2 + 1.3 * i, .10), .06, 1.1)
            ball(BRAS(), None, (-1.15 + q * .66, 4.2 + 1.3 * i, .68), .075)
    DT = []
    x = np.linspace(-1, 1, 46)
    for v in x:
        DT.append((3.0 * v, .10 + 1.05 * max(0, 1 - v * v) ** .7 + .13 * math.sin(6 * v)))
    for v in x[::2]:
        DT.append((3.0 * v, .08))
    for i in range(9):
        DT.append((.4 + .22 * (i / 8) ** 2, 1.15 + 1.35 * i / 8))
    for j in range(5):
        w = PI * (.05 + .225 * j)
        for i in range(1, 5):
            DT.append((.62 + .20 * i * math.cos(w), 2.5 + .20 * i * math.sin(w) - .035 * i * i))
    gm = glow("a_dtt", (1, .78, .36), 1.25)
    DO = [(ball(gm, None, (0, 0, -9), .085), X, Z_, i) for i, (X, Z_) in enumerate(DT)]
    b = owner()
    a, w = np.meshgrid(np.linspace(0, 1, 18), np.linspace(-1, 1, 12))
    HK = K.mesh("hnk", np.zeros((18 * 12, 3)), OK.grid(18, 12), K.dots("a_hnk", (.92, .80, .52), (.62, .10, .03), 9.) if hasattr(K, "dots") else IVOR(), None)
    TE = [(ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), None, (0, 0, -9), .025), i / 6) for i in range(6)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        n = len(DO)
        for o, X, Z_, i in DO:
            r = random.Random(i).random()
            g = seg(u, .22 + .42 * r, .30 + .42 * r) if i != 60 else 0
            s = .085 * (1 - g) + (.05 + .04 * math.sin(9 * t)) * (i == 60) * seg(u, .7, .8)
            o.location = (1.35 + X + .3 * g * math.sin(9 * r), 14.0, .22 + Z_ + .05 * math.sin(1.4 * t) + .9 * g)
            o.scale = (max(.0001, s),) * 3
        wr = ease(seg(u, .74, .84))
        wv = math.sin(6 * t)
        bu(T, t, lt, b, -1.15, 4.9, lerp(.45, .15, wr), z=.37, look=(lerp(.6, .1, wr), lerp(.3, -.3, wr)), wide=lerp(1.2, .8, wr), brow=.9, tilt=.10 * wv * (1 - wr) + .10 * wr, arms=(1.5, lerp(2.55 + .22 * wv, 1.7, wr)), blink=lt - 1.6)
        c = Vector((lerp(-.70 + .10 * wv, -.62, wr), 4.72, lerp(1.72, 1.12, wr)))
        X = c.x + (.42 * a * (1 - .3 * wr)) * lerp(1, .25, wr) + .03 * np.sin(7 * a - 8 * t)
        Z_ = c.z + lerp(1, .22, wr) * .17 * w * (.6 + .4 * a) + .07 * a * np.sin(5 * a - 8 * t) * (1 - wr) - .30 * a * wr
        A.put(HK, np.stack([X, c.y + .06 * np.sin(6 * a + 3 * w - 7 * t), Z_], -1).reshape(-1, 3))
        for o, p in TE:
            e = (1.1 * t + p) % 1
            o.location = (c.x + .10, c.y, c.z - .35 - .6 * e) if wr > .9 else (0, 0, -9)
            o.scale = (.016, .016, .028)
        dolly(ease(u), (-.35, .75, 1.35), (.45, -.05, 1.85), (.05, 8, 1.35), (.25, 8, 1.40), lerp(25, 22, u), (.04, -.04))
        return {} if n else {}
    return anim
