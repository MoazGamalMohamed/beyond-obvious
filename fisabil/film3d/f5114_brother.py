"""FILM 51, scene 14: a brother with a sword.

Lines: 0 B do you have a family, sir? | 1 Z yes! the scientists found him a brother in Niger! | 2 B and who led them to him? | 3 Z a man on a motorbike... he saw big bones in the desert! | 4 B once a moustache... and once a motorbike! these are the heroes! | 5 Z and on the head of the brother is a crest... like a curved sword! | 6 B sir! your brother is more beautiful than you! | 7 Z he lived far from the sea... about a thousand kilometres! | 8 B all this sword... to catch fish in the river?!"""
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
SOURCES = [(1, 1, "University of Chicago"), (3, 3, "University of Chicago"), (5, 5, "University of Chicago"), (7, 7, "University of Chicago")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_album)), dict(t0=w(1) - .3, f=live(s_brother)), dict(t0=w(2) - .3, f=live(s_trail)), dict(t0=w(3) - .3, f=live(s_bike)),
            dict(t0=w(4) - .3, f=live(s_heroes)), dict(t0=w(5) - .3, f=live(s_sword)), dict(t0=w(6) - .3, f=live(s_mirror)), dict(t0=w(7) - .3, f=live(s_far)),
            dict(t0=w(8) - .3, f=live(s_fish))]


def OCHR():
    return K.pbr("b_och", (.46, .235, .055), .55, bump=.7, bscale=34, col2=(.30, .13, .035), cscale=3., coat=.2)


def brother(real=True):
    """The brother from Niger: ochre skin, petrol sail, a crest like a sword."""
    return Spino("croc", "short", "oar", crest=True, real=real, sail=K.pbr("b_sl2", (.040, .22, .17), .5, bump=.5, bscale=20, col2=(.10, .34, .20), cscale=2.4, coat=.3), m=OCHR())


def bike(par=None, m=None):
    """A desert motorbike, nose to +x, 1.5 long: (E, wheels, bars)."""
    E = K.empty("bik", (0, 0, 0), par)
    m = m or S0.TOM()
    W = []
    for x in (-.52, .56):
        w = K.empty("bkw", (x, 0, .29), E)
        ring(INK(), w, (0, 0, 0), .245, .055, (PI / 2, 0, 0))
        for j in range(4):
            K.tube("bkw", [(-.24 * math.cos(j * PI / 4), 0, -.24 * math.sin(j * PI / 4)), (.24 * math.cos(j * PI / 4), 0, .24 * math.sin(j * PI / 4))], .008, STEEL(), w)
        cyl(STEEL(), w, (0, 0, 0), .05, .10, (PI / 2, 0, 0), n=24)
        W.append(w)
    K.tube("bik", [(-.52, 0, .29), (-.20, 0, .38), (.10, 0, .34), (.34, 0, .72)], .034, STEEL(), E)
    K.tube("bik", [(-.52, 0, .29), (-.34, 0, .66), (.30, 0, .74)], .030, STEEL(), E)
    ball(LEATHER(), E, (0, 0, .40), (.17, .12, .14))
    for i in range(4):
        hb(STEEL(), E, (.0, 0, .34 + .045 * i), (.13, .125, .009), bevel=0)
    ball(m, E, (.14, 0, .78), (.25, .13, .13), (0, .12, 0))
    ball(INK(), E, (-.30, 0, .78), (.30, .12, .065))
    K.tube("bik", [(.05, -.10, .30), (-.25, -.13, .24), (-.62, -.13, .32)], .034, BRAS(), E, [.8, 1, 1.4])
    BR = K.empty("bar", (.37, 0, .70), E)
    K.tube("bar", [(.19, -.05, -.41), (.08, -.05, -.05), (-.04, -.05, .30)], .026, STEEL(), BR)
    K.tube("bar", [(-.12, -.30, .34), (-.04, -.12, .31), (-.04, .12, .31), (-.12, .30, .34)], .018, INK(), BR)
    ball(STEEL(), BR, (.08, 0, .14), (.10, .10, .10))
    L = ball(glow("b_hlt", (1, .80, .44), 1.8), BR, (.145, 0, .14), (.045, .080, .080))
    ball(m, BR, (.17, 0, -.10), (.20, .075, .04), (0, -.15, 0))
    ball(OLIV(), E, (-.62, 0, .93), (.17, .17, .13))
    return E, W, BR, L


def s_album(S, T):
    """The family album: Burghi blows dust off a wall of oval frames: a crocodile in a bow tie, a heron with a pearl chain, a hen with glasses; only one frame is empty, a dotted outline; the customer looks at it for a long time, a paper tear falls into a bucket."""
    P.air("offi51", 1.4)
    hb(K.pbr("b_wlp", (.075, .14, .095), .9), None, (0, 8.6, 2.4), (8, .05, 2.6), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(O.WOOD(1), None, (0, 8.5, .42), (8, .04, .42), bevel=.01)
    FR = []
    for i, x in enumerate((-3.35, -1.85, -.30)):
        E = K.empty("frm", (x, 8.45, 2.25 + .10 * (-1) ** i))
        o = ring(BRAS(), E, (0, 0, 0), .52, .060, (PI / 2, 0, 0))
        o.scale = (1, 1.28, 1)
        ball(K.pbr("b_pic", (.50, .40, .22), .9), E, (0, .03, 0), (.52, .012, .66))
        FR.append(E)
    # crocodile
    g = SKIN()
    ball(g, FR[0], (.08, -.04, .16), (.17, .05, .13))
    ball(g, FR[0], (-.16, -.05, .10), (.20, .05, .055))
    Eyes(FR[0], (.02, -.09, .27), .7, .08).put((-.3, 0), 1.0, 9, .4)
    ball(g, FR[0], (.12, -.02, -.24), (.22, .03, .26))
    for q in (-1, 1):
        K.prim("cone", "bow", S0.TOM(), FR[0], loc=(.08 + q * .07, -.08, -.02), rot=(0, -q * PI / 2, 0), scale=(1, .4, 1), radius1=.07, radius2=.012, depth=.13, vertices=20)
    # heron
    ball(IVOR(), FR[1], (.04, -.04, .22), (.12, .05, .10))
    K.prim("cone", "bek", MUST(), FR[1], loc=(-.20, -.05, .20), rot=(0, -PI / 2, 0), radius1=.035, radius2=.004, depth=.32, vertices=16)
    K.tube("nck", [(.06, -.03, .16), (.13, -.03, -.02), (.02, -.03, -.20), (.08, -.03, -.45)], .055, IVOR(), FR[1])
    Eyes(FR[1], (.02, -.09, .26), .55, .07).put((-.3, 0), 1.0, 9, .4)
    for i in range(7):
        ball(BRAS(), FR[1], (.13 - .028 * i, -.085, -.05 - .030 * math.sin(PI * i / 6)), .020)
    # hen
    ball(COPP(), FR[2], (.03, -.04, .14), (.14, .05, .14))
    ball(COPP(), FR[2], (.06, -.02, -.26), (.24, .035, .24))
    for i in range(3):
        ball(S0.TOM(), FR[2], (-.03 + .06 * i, -.05, .30 - .02 * abs(i - 1)), (.035, .02, .045))
    K.prim("cone", "bek", MUST(), FR[2], loc=(-.13, -.06, .12), rot=(0, -PI / 2, 0), radius1=.032, radius2=.004, depth=.10, vertices=16)
    Eyes(FR[2], (.0, -.09, .18), .55, .07).put((-.3, 0), 1.0, 9, .4)
    # the empty one
    E4 = K.empty("frm", (1.35, 8.45, 2.35))
    o = ring(BRAS(), E4, (0, 0, 0), .62, .070, (PI / 2, 0, 0))
    o.scale = (1, 1.28, 1)
    ball(K.pbr("b_pc2", (.17, .15, .085), .9), E4, (0, .03, 0), (.62, .012, .79))
    DT = []
    for i in range(20):
        a = i * PI / 10
        DT.append(ball(glow("b_dot", (1, .78, .36), 1.2), E4, (.30 * math.cos(a), -.03, .05 + .40 * math.sin(a)), .018))
    Sp = Spino("croc", "short", "oar")
    TE = ball(ICE(), None, (0, 0, -9), .05)
    BK = K.empty("bck", (.10, 4.85, 0))
    V.lathe("bck", [(0, 0), (.15, 0), (.21, .32), (.195, .32), (.14, .03), (0, .03)], STEEL(), BK, n=40)
    b = clerk()
    DU = [(ball(K.pbr("b_dst", (.60, .44, .24), .95), None, (0, 0, -9), .05), i) for i in range(18)]
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        for i, E in enumerate(FR):
            E.rotation_euler = (0, .10 * math.sin(9 * t) * math.exp(-6 * max(0, u - .10 - .09 * i)) * (u > .10 + .09 * i), 0)
        k = ease(seg(u, .0, .36))
        up = seg(u, .46, .56)
        H_ = Sp.put(t, (3.15, 6.3, .02), PI, 1.42, .05, (.54, lerp(.46, .60, up), lerp(-.15, .18, up)), .10, (-.4, lerp(.1, .8, up)), 1.35, lt - 1.7 if u < .7 else (.05 if .72 < u < .75 else 9), 1.5, .05, 0, None, ((.26, -.36), (.34, -.32)))
        e = Sp.E.matrix_basis @ (H_ + Vector((.14, -.10, .10)))
        q = seg(u, .76, .88)
        TE.location = (lerp(e.x, .10, min(1, 2 * q)), 4.95, lerp(e.z, .30, q ** 2)) if 0 < q < 1 else (0, 0, -9)
        TE.scale = (.05, .05, .075)
        BK.location.z = .10 * math.sin(PI * seg(u, .88, .95))
        bx = lerp(-3.3, -1.05, k)
        bu(T, t, lt, b, bx, 6.0, .3 + .4 * seg(u, .4, .5), z=.02, look=(.2 + .5 * seg(u, .42, .5), .6 - .3 * seg(u, .42, .5)), wide=1.2, brow=.9, tilt=.07 * math.sin(4 * t), arms=(1.7, lerp(2.6 + .2 * math.sin(14 * t), 2.35, seg(u, .38, .46))), blink=lt - 2.4)
        for o, i in DU:
            e_ = (1.2 * t + i / 18) % 1
            o.location = (bx + .3 + .7 * e_, 7.6, 2.4 + .35 * math.sin(2.4 * i) - .5 * e_ * e_) if u < .38 else (0, 0, -9)
            o.scale = (.05 * (1 - e_) + .008,) * 3
        for i, o in enumerate(DT):
            o.scale = (.018 * (1 + .5 * math.sin(4 * t - i * .63)),) * 3
        dolly(ease(u), (-.95, .45, 1.65), (.65, .55, 1.70), (-1.0, 7, 1.70), (.95, 7, 1.60), lerp(25, 25, u), (.05, -.04))
        return {}
    return anim


def s_brother(S, T):
    """Niger, a dune: something curved comes up behind it, red and gold, like a shark fin, wanders along the edge; then the head beneath it, the sail, all of him: the brother comes over the dune, stops, shakes the sand off; the paper customer drops his suitcase."""
    P.air("sand51", 1.6)
    n, m = 90, 40
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.5, 8.2, m))
    dn = K.pbr("b_dn2", (.56, .30, .10), .95, bump=.5, bscale=18, col2=(.48, .235, .070), cscale=1.4)

    def ht(x, y):
        """A dune with an edge: soft before it, steep behind it."""
        r = 1.55 * math.exp(-((x - 1.1) / 3.2) ** 2)
        return r * ease(max(0, min(1, (y - 4.6) / 2.6)))
    K.mesh("dn2", np.array([[x, y, ht(x, y) + .02 * math.sin(6 * x + 9 * y)] for x, y in zip(X.ravel(), Y.ravel())]), OK.grid(n, m), dn, None)
    dunes(-.2, 141, (8.6, 26), (-16, 16), .30, dn)
    Br = brother()
    Sp = Spino("croc", "short", "oar")
    SC = K.empty("cas", (0, 0, 0))
    hb(LEATHER(), SC, (0, 0, .20), (.28, .10, .20), bevel=.04)
    K.tube("cas", [(-.08, 0, .40), (0, 0, .48), (.08, 0, .40)], .018, BRAS(), SC)
    SA = [(ball(dn, None, (0, 0, -9), .03), i, (i * .618) % 1) for i in range(40)]
    keylight(1.45, (0, 1.6, 2.0))

    def anim(t, lt, u):
        q = ease(seg(u, .02, .34))
        up = ease(seg(u, .34, .62))
        x = lerp(5.6, 2.75, q) - .1 * up
        zz = lerp(-1.62, 1.42, up)
        y = lerp(8.35, 7.7, up)
        sk = math.sin(24 * t) * seg(u, .66, .69) * (1 - seg(u, .80, .84))
        Br.put(t, (x, y, zz), PI, 1.35, .05, (.55, .50, .0 + .10 * sk), .5 * seg(u, .86, .92), (-.3, -.2), 1.2, lt - 3.0, .8, .12, 0, 7 * t if u < .62 else None, ((.30, -.42), (.38, -.36)), 0, .03 * sk)
        for o, i, p in SA:
            e = (1.6 * t + p) % 1
            o.location = (x - 1.2 + 2.0 * p + .3 * math.sin(i) * e, 7.4, zz + 1.2 + 1.0 * math.sin(i * 1.7) * e - .9 * e * e) if .66 < u < .86 else (0, 0, -9)
        gs = seg(u, .50, .60)
        Sp.put(t, (-3.05, 5.2, .02), 0, 1.15, .06 + .16 * gs, (.50, .50, .0 + .15 * gs), .9 * gs, (.5, .4), 1.2 + .5 * gs, lt - 1.6, 1.3 * gs, .10, 0, None, ((.36, -.34 + .3 * gs), (.44, -.30 + .3 * gs)))
        SC.location = (-1.15, 4.8, lerp(.42, 0, seg(u, .52, .57) ** 2))
        SC.rotation_euler = (0, .30 * ease(seg(u, .57, .62)) * 0, 0)
        dolly(ease(u), (-.75, -.25, 1.15), (.35, -.55, 1.75), (.10, 6, 1.45), (.35, 6, 1.65), lerp(23, 21, u), (-.05, .05))
        return {}
    return anim


def s_trail(S, T):
    """Burghi on his knees with a magnifying glass as big as a wheel follows a single tyre mark through the desert; under the glass a lizard with sunglasses, a tea glass, a screw; the mark goes over his own back: oil stripe; a horn: he jumps."""
    P.air("sand51", 1.5)
    dn = K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6)
    h = dunes(0, 143, (1.5, 26), (-14, 14), .10, dn)
    TR = [hb(K.pbr("b_trk", (.33, .21, .095), .95, bump=.8, bscale=60), None, (x, 5.3 + .35 * math.sin(.9 * x), h(x, 5.3 + .35 * math.sin(.9 * x)) + .004), (.045, .085, .006), (0, 0, .35 + .32 * math.cos(.9 * x)), bevel=.003) for x in np.arange(-6.4, 6.4, .135)]
    del TR
    b = clerk()
    LN = K.empty("lns", (0, 0, 0))
    ring(BRAS(), LN, (0, 0, 0), .50, .045, (PI / 2, 0, 0))
    cyl(K.pbr("b_gl4", (.80, .84, .62), .02, alpha=.10, coat=1.), LN, (0, 0, 0), .48, .015, (PI / 2, 0, 0), n=60)
    K.tube("lns", [(-.36, 0, -.36), (-.72, 0, -.72)], .050, O.WOOD(0), LN, [.9, 1.1])
    # the lizard
    LZ = K.empty("liz", (0, 0, 0))
    K.tube("liz", [(-.55, 0, .03), (-.25, 0, .06), (.05, 0, .11), (.28, 0, .16), (.40, 0, .20)], .070, OLIV(), LZ, [.1, .5, 1.2, .9, .8])
    ball(OLIV(), LZ, (.45, 0, .22), (.13, .09, .075))
    for x in (-.05, .22):
        for q in (-1, 1):
            K.tube("liz", [(x, q * .05, .10), (x + .05, q * .15, .08), (x + .02, q * .18, .0)], .020, OLIV(), LZ)
    for q in (-1, 1):
        hb(INK(), LZ, (.50, q * .055 - .0, .265), (.050, .030, .032), bevel=.012)
    hb(INK(), LZ, (.50, 0, .285), (.012, .06, .008), bevel=0)
    TG = K.empty("tgl", (1.15, 5.0, 0))
    V.lathe("tgl", [(0, 0), (.06, 0), (.065, .06), (.05, .10), (.07, .20), (.065, .20), (.045, .10), (.055, .02), (0, .02)], K.pbr("b_gls", (.60, .74, .56), .05, alpha=.25, coat=1.), TG, n=30)
    cyl(LAVA(), TG, (0, 0, .09), .045, .12, n=24)
    E, W, BR, L = bike(None)
    keylight(1.45, (0, 1.5, 1.8))

    def anim(t, lt, u):
        x = lerp(-3.0, .35, seg(u, 0, .72))
        y = 5.3 + .35 * math.sin(.9 * (x + .75))
        j = math.sin(PI * seg(u, .80, .92))
        bu(T, t, lt, b, x, 5.75, .55, z=-.10 + .04 * abs(math.sin(8 * t)) * (u < .72) + .75 * j, look=(.6 if u < .78 else 1., -.6 + 1.0 * (u > .78)), wide=1.3 + .4 * (u > .78), brow=.3 + 1.0 * (u > .78), tilt=.20 + .05 * math.sin(4 * t) - .2 * j, nod=.25 * (u < .78), arms=(1.6 + 1.0 * j, 1.5 + 1.1 * j), blink=lt - 1.8)
        LN.location = (x + 1.10, lerp(y - .45, 4.9, 0), .70 + .03 * math.sin(3 * t) + .9 * j)
        LN.rotation_euler = (-.25, .15 * math.sin(2 * t), 0)
        LN.scale = (.95,) * 3
        q = seg(u, .28, .60)
        lx = lerp(-.4, 4.6, ease(q))
        LZ.location = (lx, 4.75, .02 + .03 * abs(math.sin(22 * t)) * (0 < q < 1))
        LZ.rotation_euler = (0, 0, .15 * math.sin(20 * t) * (0 < q < 1))
        LZ.scale = (1.25,) * 3
        bx = lerp(8.5, 3.15, ease(seg(u, .72, .90)))
        E.location = (bx, 7.0, h(bx, 7.0) + .03)
        E.rotation_euler, E.scale = (0, -.12 * math.sin(PI * seg(u, .86, .94)), PI), (1.25,) * 3
        for w in W:
            w.rotation_euler.y = -bx / .37
        dolly(ease(u), (-1.15, .35, 1.15), (.65, .55, 1.25), (-1.25, 5.8, .90), (.95, 5.8, 1.0), lerp(25, 24, u), (.05, -.05))
        return {}
    return anim


def s_bike(S, T):
    """The man on the motorbike flies over a dune, robe in the wind, a cloud of dust behind him; brakes; the headlight runs over the sand and stops on ribs and a jaw as long as his bike; he pushes up his goggles; whistles."""
    P.air("dusk51", 1.55)
    dn = K.pbr("b_dn2", (.56, .30, .10), .95, bump=.5, bscale=18, col2=(.48, .235, .070), cscale=1.4)

    def hh(x):
        return 1.05 * math.exp(-((x + 2.4) / 1.25) ** 2)
    n, m = 120, 30
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.4, 9.5, m))
    K.mesh("dn2", np.array([[x, y, hh(x) * math.exp(-((y - 6.3) / 2.6) ** 2) + .02 * math.sin(5 * x + 7 * y)] for x, y in zip(X.ravel(), Y.ravel())]), OK.grid(n, m), dn, None)
    dunes(-.05, 145, (9.2, 26), (-16, 16), .34, dn)
    E, W, BR, L = bike(None)
    f = guide(1.0)
    BN = Bones(None, 1.)
    SPT = K.light("SPOT", (0, 0, -9), 0, (1, .82, .50), .05, (1, 0, -9), angle=34)
    DU = [(ball(K.pbr("b_dst", (.60, .44, .24), .95), None, (0, 0, -9), .1), i / 30, (i * .618) % 1) for i in range(30)]
    SC_ = K.tube("scf", [(0, 0, 0), (-.1, 0, 0), (-.2, 0, 0), (-.3, 0, 0), (-.4, 0, 0)], .055, K.pbr("b_tur", (.62, .33, .070), .9, bump=.9, bscale=30), None, [1, 1, .9, .8, .3])
    keylight(1.3, (0, 1.6, 1.9))

    def pos(u):
        """(x, z, pitch) of the bike: up the dune, through the air, down, brake."""
        if u < .22:
            x = lerp(-7.5, -2.4, u / .22)
            return x, hh(x), .35 * (x > -4) * (1 - seg(x, -2.9, -2.4))
        if u < .40:
            q = (u - .22) / .18
            return lerp(-2.4, -.1, q), 1.05 * (1 - q * q) + 1.9 * q * (1 - q), lerp(.30, -.25, q)
        q = ease(seg(u, .40, .54))
        return lerp(-.1, .55, q), .05 * math.sin(PI * q), -.10 * math.sin(PI * q)

    def anim(t, lt, u):
        x, z_, p = pos(u)
        sp = 1 - seg(u, .44, .54)
        E.location, E.rotation_euler, E.scale = (x - .8, 6.1, z_ + .03), (0, -p, .0), (1.30,) * 3
        for w in W:
            w.rotation_euler.y = (x / .37)
        bpy.context.view_layer.update()
        seat = E.matrix_world @ Vector((-.16, 0, .42))
        st = ease(seg(u, .60, .70))
        f.R.location, f.R.rotation_euler = seat + Vector((0, 0, .0 + .12 * st)), (0, -p, PI / 2 * lerp(1, .75, st))
        f.pose(t, (.1, -.1), 1.0 + .6 * st, .8, 0, 0, 0, .18 * (1 - st), 0, lt - 3.4, a=(.30, -.62, lerp(.70, .95, st)), b=(-.30, -.62 + .2 * st, lerp(.70, 1.15, st)))
        nk = f.H.matrix_world @ Vector((.0, .22, .10))
        A.pts(SC_, [nk + Vector((-.20 * i * (.35 + .65 * sp), .02 * i, (.05 * math.sin(14 * t - i) * sp - .10 * i * (1 - sp)))) for i in range(5)])
        BN.put(t, {"ribs": 1, "spine": 1, "skull": 1, "sail": 1, "neck": 1}, 0, (2.05, 6.7, -.62), 0, 1.35)
        BN.E.rotation_euler = (.0, -.03, 0)
        on = seg(u, .50, .60)
        lp = E.matrix_world @ Vector((.55, 0, .84))
        SPT.location = lp
        d = Vector((lerp(2.0, 3.4, .5 + .5 * math.sin(2.2 * (u - .55) * 9)), 6.7, .4)) - lp
        SPT.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        SPT.data.energy = 900 * on
        for o, q0, r_ in DU:
            e = (.9 * t + q0) % 1
            k = sp if u > .40 else (1 if u < .22 else .25)
            o.location = (x - 1.5 - 2.2 * e, 6.0 + .5 * (r_ - .5), z_ * (u < .22 or u > .4) + .10 + .8 * e * r_) if k > .05 else (0, 0, -9)
            o.scale = ((.08 + .32 * e) * (1 - e) * k + .004,) * 3
        dolly(ease(u), (-1.35, -.05, 1.05), (1.15, .25, 1.35), (-1.55, 6, 1.15), (1.05, 6, .95), lerp(22, 23, u), (-.07, .05))
        return {}
    return anim


def s_heroes(S, T):
    """The hall of the unknown finders: two velvet columns; on one a golden moustache, on the other a golden motorbike turn round; Burghi pulls away the cloths, trumpets out of his ears, laurel; he kneels and polishes; between them a third column, empty, for the next one."""
    P.air("offi51", 1.45)
    room(3, 8.8, 15)
    PD = []
    for x in (-1.75, .55, 2.75):
        V.lathe("ped", [(0, 0), (.50, 0), (.50, .10), (.36, .16), (.30, .30), (.30, .95), (.38, 1.02), (.46, 1.05), (.46, 1.14), (0, 1.14)], K.pbr("b_mrb", (.62, .52, .32), .5, bump=.3, bscale=14, coat=.4), None, n=60).location = (x, 6.8, 0)
        hb(BRAS(), None, (x, 6.47, .62), (.18, .02, .09), bevel=.01)
        PD.append(x)
    gd = K.pbr("b_gd9", (.86, .52, .10), .24, metal=1.)
    MU = K.empty("mus", (PD[0], 6.8, 1.62))
    for q in (-1, 1):
        K.tube("mus", [(0, 0, 0), (q * .20, -.02, .07), (q * .46, 0, .0), (q * .62, 0, .10), (q * .58, 0, .26)], .13, gd, MU, [.9, 1.2, .9, .5, .15])
    cyl(gd, MU, (0, 0, -.26), .035, .44, n=20)
    BI = K.empty("bix", (PD[2], 6.8, 1.16))
    for x in (-.30, .32):
        ring(gd, BI, (x, 0, .17), .14, .032, (PI / 2, 0, 0))
    K.tube("bix", [(-.30, 0, .17), (-.05, 0, .24), (.18, 0, .42), (.10, 0, .60)], .030, gd, BI)
    K.tube("bix", [(.32, 0, .17), (.22, 0, .42), (.14, 0, .62)], .024, gd, BI)
    ball(gd, BI, (.05, 0, .46), (.16, .075, .075))
    ball(gd, BI, (-.20, 0, .45), (.18, .07, .04))
    ball(gd, BI, (-.02, 0, .26), (.10, .07, .09))
    K.tube("bix", [(.10, -.16, .64), (.14, 0, .62), (.10, .16, .64)], .016, gd, BI)
    CL = []
    n, m = 26, 14
    A_, V_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    for x in (PD[0], PD[2]):
        CL.append((K.mesh("clt", np.zeros((n * m, 3)), OK.grid(n, m), S0.TOM(), None), x))
    QS = [T0.K.empty("qst", (0, 0, 0)) for _ in (0,)][0]
    hb(MUST(), QS, (0, 0, 0), (.16, .06, .16), bevel=.02)
    ball(MUST(), QS, (0, 0, .24), .05)
    b = clerk()
    CF = [(hb((MUST(), S0.TOM(), OLIV(), PETR(), IVOR())[i % 5], None, (0, 0, -9), (.05, .003, .03), bevel=0), (i * .618) % 1, i) for i in range(60)]
    for x in (PD[0], PD[2]):
        K.light("SPOT", (x, 4.2, 4.6), 420, (1, .82, .50), .10, (x, 6.8, 1.5), angle=30)
    keylight(1.3, (0, 1.9, 1.7))

    def anim(t, lt, u):
        off = [ease(seg(u, .14, .30)), ease(seg(u, .40, .56))]
        for (o, x), q in zip(CL, off):
            wv = 1 + .06 * np.sin(5 * A_) * V_
            R_ = (.05 + .66 * np.minimum(1, V_ * 1.9)) * wv * (1 - .5 * q)
            Z_ = 2.15 - 1.35 * V_ ** 1.3
            sgn = 1 if x < 0 else -1
            A.put(o, np.stack([x + R_ * np.cos(A_) + sgn * 1.0 * q * (1 - .4 * V_), 6.8 + .8 * R_ * np.sin(A_) - .9 * q, Z_ - 2.1 * q * q * (.35 + .65 * (1 - V_)) + .5 * math.sin(PI * q)], -1).reshape(-1, 3) if q < 1 else np.zeros((n * m, 3)) + np.array([0, 0, -9]))
        MU.rotation_euler, BI.rotation_euler = (0, .05 * math.sin(3 * t), .45 * math.sin(1.2 * t)), (0, 0, 1.1 * t)
        QS.location, QS.rotation_euler = (PD[1], 6.8, 1.42 + .10 * abs(math.sin(3 * t))), (0, .1 * math.sin(3 * t), .5 * math.sin(2 * t))
        bx = lerp(-.65, 1.30, ease(seg(u, .30, .42)))
        pr = seg(u, .60, .68)
        bu(T, t, lt, b, bx, 5.2, .15 * math.sin(2 * t), z=.02 + .14 * abs(math.sin(7 * t)) * pr, look=(-.7 if u < .32 else .7, .4), wide=1.3, brow=1.1, tilt=.10 * math.sin(7 * t) * pr, arms=(1.8 + .8 * max(math.sin(PI * seg(u, .10, .26)), pr), 1.8 + .8 * max(math.sin(PI * seg(u, .38, .52)), pr)), blink=lt - 2.6)
        for o, r_, i in CF:
            e = seg(u, .30 + .04 * r_, .72 + .1 * r_) if i % 2 else seg(u, .56 + .04 * r_, .98 + .1 * r_)
            c = PD[0] if i % 2 else PD[2]
            a = i * 2.4
            o.location = (c + 1.1 * math.cos(a) * min(1, 3 * e), 6.2 + .3 * math.sin(a), 1.9 + 1.0 * math.sin(PI * min(.5, 3 * e)) - 2.6 * max(0, e - .16)) if 0 < e < 1 else (0, 0, -9)
            o.rotation_euler = (9 * e + i, 7 * e, i)
        dolly(ease(u), (-.45, .15, 1.35), (.65, .35, 1.65), (-.05, 6.4, 1.45), (.75, 6.4, 1.40), lerp(23, 23, u), (.05, -.05))
        return {}
    return anim


def s_sword(S, T):
    """The head of the brother in the evening sun, big: the crest glows, red to gold; beside it a curved sword of the same line turns once; both lie over each other: same curve; he bends down, cuts a melon in the air in two; it falls into Ziad's hands."""
    P.air("dusk51", 1.7)
    dunes(-.3, 147, (3.5, 26), (-14, 14), .20)
    ball(glow("b_sun", (1, .54, .16), 1.3), None, (3.2, 24, 4.6), 2.4)
    Br = brother()
    SW = K.empty("swd", (0, 0, 0))
    w = np.linspace(0, 1, 26)
    mid = np.stack([.10 + .10 * w - .42 * w ** 2.2, .13 + .62 * w - .12 * w ** 3], -1)
    wd = .060 * (1 - w) ** .5 + .003
    n2 = np.stack([np.gradient(mid[:, 1]), -np.gradient(mid[:, 0])], -1)
    n2 /= np.linalg.norm(n2, axis=1)[:, None]
    aa, bb = mid + n2 * wd[:, None], mid - n2 * wd[:, None]
    for y in (-.016, .016):
        K.mesh("swd", np.concatenate([np.stack([aa[:, 0], 0 * w + y, aa[:, 1]], -1), np.stack([bb[:, 0], 0 * w + y, bb[:, 1]], -1)]), OK.grid(26, 2), STEEL(), SW)
    K.tube("swd", [(aa[i][0], 0, aa[i][1]) for i in range(0, 26, 3)] + [(mid[-1][0], 0, mid[-1][1])], .013, STEEL(), SW)
    hb(BRAS(), SW, (.10, 0, .115), (.13, .035, .020), bevel=.008)
    K.tube("swd", [(.10, 0, .10), (.085, 0, -.05), (.10, 0, -.16)], .030, LEATHER(), SW)
    ball(BRAS(), SW, (.10, 0, -.18), .042)
    ML = []
    for q in (-1, 1):
        E = K.empty("mel", (0, 0, 0))
        n, m = 26, 9
        a, v = np.meshgrid(np.linspace(-PI / 2, PI / 2, n), np.linspace(0, PI, m))
        K.mesh("mel", np.stack([q * .24 * np.cos(a) * np.sin(v), .24 * np.sin(a) * np.sin(v), .24 * np.cos(v)], -1).reshape(-1, 3), OK.grid(n, m), OLIV(), E)
        cyl(LAVA(), E, (q * .002, 0, 0), .225, .006, (0, PI / 2, 0), n=40)
        for j in range(8):
            c = j * PI / 4
            ball(INK(), E, (-q * .006, .13 * math.cos(c), .13 * math.sin(c)), (.006, .012, .02))
        ML.append((E, q))
    z = ziad((0, 0, 0))
    r = random.Random(3)
    GL = [(ball(glow("b_glt", (1, .78, .34), 2.0), None, (0, 0, -9), .012), r.random(), r.random()) for _ in range(26)]
    keylight(1.35, (0, 1.6, 1.9))

    def anim(t, lt, u):
        k = seg(u, .72, .77)
        cut = math.sin(PI * seg(u, .70, .84))
        s = 2.35
        ang = -.02 - .75 * cut + .03 * math.sin(1.5 * t)
        H_ = Br.put(t, (4.4, 6.8, -1.55), PI, s, .02, (.52, .44 - .16 * cut, ang), .15 + .4 * (u > .8), (-.3, -.1), 1.05, lt - 1.9, .5, .05, 0, None, ((.2, -.4), (.3, -.4)))
        def W(p, y=0):
            c_, s_ = math.cos(ang), math.sin(ang)
            return Br.E.matrix_basis @ (H_ + Vector((p[0] * c_ - p[1] * s_, y, p[0] * s_ + p[1] * c_)))
        q = ease(seg(u, .36, .54))
        st = Vector((-1.55, 5.4, 1.75 + .05 * math.sin(2 * t)))
        SW.location = st.lerp(W((0, 0), -.10), q) if u < .66 else W((0, 0), -.10) + Vector((0, 0, 3.2 * ease(seg(u, .62, .70))))
        SW.rotation_euler = (0, lerp(0, ang, q), 2 * PI * ease(seg(u, .10, .34)))
        SW.scale = (-lerp(1.75, s, q), lerp(1.75, s, q), lerp(1.75, s, q))
        for E, d in ML:
            m0 = Vector((lerp(-3.6, .55, seg(u, .60, .745)), 5.9, 2.0 + 1.1 * math.sin(PI * .62 * seg(u, .60, .745))))
            e = seg(u, .745, .88)
            E.location = (m0 if e <= 0 else Vector((.55, 5.9, 3.02)).lerp(Vector((-2.35 + .33 * d, 5.05, 1.16)), e) + Vector((.25 * d * math.sin(PI * e), 0, .35 * math.sin(PI * e)))) if u > .58 else (0, 0, -9)
            E.rotation_euler = (0, 0, lerp(0, d * -1.2, e)) if e > 0 else (0, 3 * u, 0)
        z.location = (-2.35, 5.45, .02)
        g = ease(seg(u, .60, .72))
        zi(T, t, z, (lerp(.24, .30, g), lerp(-.20, -.40, g), lerp(.86, 1.02, g), .3, .4), (lerp(-.24, -.30, g), lerp(-.20, -.40, g), lerp(.86, 1.02, g), -.3, .4), 1, yaw=.45 * (1 - .4 * k), pitch=-.14, lean=.0, brows=1.0, blink=lt - 2.2)
        for o, a, c in GL:
            e = (.5 * t + a) % 1
            i = int(c * 21)
            o.location = W((mid[i][0], mid[i][1]), -.12 - .1 * e) + Vector((.2 * math.sin(9 * e), 0, .25 * e))
            o.scale = (.018 * math.sin(PI * e) + .001,) * 3
        dolly(ease(u), (-.35, .35, 1.65), (.25, .15, 1.85), (-.30, 6, 1.85), (.0, 6, 1.75), lerp(24, 23, u), (-.05, .05))
        return {}
    return anim


def s_mirror(S, T):
    """A photographer's studio: the two brothers side by side before a painted palm; Burghi under the black cloth with thumbs only for the ochre one; the paper one puts a croissant, a feather, at last a banana on his head as a crest; flash; the picture falls out: banana."""
    P.air("offi51", 1.5)
    hb(O.WOOD(1), None, (0, 5, -.06), (9, 6, .05), bevel=0)
    n, m = 60, 24
    X, V_ = np.meshgrid(np.linspace(-4.6, 4.6, n), np.linspace(0, 1, m))
    K.mesh("bck", np.stack([X, 8.2 - 1.6 * (1 - np.minimum(1, V_ * 3)) ** 2, .01 + 4.4 * np.maximum(0, V_ - .08)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("b_bk1", (.15, .27, .15), .95, bump=.2, bscale=14, col2=(.23, .36, .18), cscale=.8), None)
    PT_ = palm(None, (3.75, 7.9, .02), 2.5, .10, 3)
    del PT_
    Br, Sp = brother(), Spino("croc", "short", "oar")
    hb(S0.TOM(), None, (2.75, 7.25, .55), (1.45, .55, .55), bevel=.03)
    hb(MUST(), None, (2.75, 6.69, .98), (1.45, .012, .035), bevel=0)
    CM = K.empty("cam", (-2.05, 4.75, 0))
    for a in (-.4, .4, 0):
        K.tube("cam", [(0, 0, .98), (a, .3 * (a == 0), 0)], .024, O.WOOD(2), CM)
    hb(O.WOOD(0), CM, (.10, 0, 1.18), (.26, .19, .20), bevel=.02)
    cyl(BRAS(), CM, (.44, 0, 1.18), .105, .20, (0, PI / 2, 0), n=40)
    cyl(INK(), CM, (.545, 0, 1.18), .085, .01, (0, PI / 2, 0), n=40)
    b = clerk()
    HT = [K.empty("hut", (0, 0, 0)) for _ in range(3)]
    K.tube("hut", [(-.20, 0, .0), (-.10, 0, .13), (.05, 0, .16), (.18, 0, .06), (.20, 0, -.04)], .085, K.pbr("b_crs2", (.62, .32, .085), .6, bump=.8, bscale=14), HT[0], [.3, 1, 1.25, .9, .3])
    K.tube("hut", [(.0, 0, -.05), (.02, 0, .25), (-.08, 0, .55)], .012, IVOR(), HT[1])
    ball(S0.TOM(), HT[1], (-.02, 0, .32), (.075, .012, .24), (0, -.2, 0))
    K.tube("hut", [(.10, 0, -.04), (.14, 0, .18), (.06, 0, .42), (-.12, 0, .58), (-.20, 0, .60)], .070, MUST(), HT[2], [.5, 1.1, 1.15, .8, .25])
    FL = K.light("POINT", (-1.6, 4.3, 2.0), 0, (1, .92, .75), .2)
    PC = K.empty("pic", (0, 0, 0))
    hb(IVOR(), PC, (0, 0, 0), (.34, .006, .40), bevel=0)
    hb(K.pbr("b_pcb", (.15, .27, .15), .9), PC, (0, -.010, .05), (.29, .002, .29), bevel=0)
    K.tube("pcb", [(.12, -.02, -.12), (.15, -.02, .02), (.06, -.02, .18), (-.08, -.02, .26)], .040, MUST(), PC, [.5, 1.1, 1, .3])
    ball(PAPR(), PC, (.02, -.016, -.17), (.20, .006, .07))
    keylight(1.4, (0, 1.9, 1.8))

    def anim(t, lt, u):
        Br.put(t, (2.85, 7.2, 1.10), PI, 1.25, .06, (.54, .56, .10), .0, (-.3, .3), .8, lt - 2.4, .1, .10, 0, None, ((.30, -.42), (.38, -.36)))
        j = 0 if u < .32 else (1 if u < .52 else 2)
        tr = [ease(seg(u, a, a + .06)) for a in (.14, .34, .54)]
        nd = .10 * math.sin(6 * t) * (u > .60)
        H_ = Sp.put(t, (2.25, 5.7, .02), PI, 1.32, .02, (.50, .34, -.02 + nd), .3 * (u > .6), (-.6 if u > .6 else .2, .4), 1.3, lt - 1.4, 1.2, .08, 0, None, ((.34, -.2 + .3 * math.sin(PI * seg(u, .10, .22))), (.42, -.2 + .3 * math.sin(PI * seg(u, .32, .42)))))
        for i, E in enumerate(HT):
            p = Sp.E.matrix_basis @ (H_ + Vector((.02, -.02, .26)))
            E.location = p + Vector((0, 0, 1.6 * (1 - tr[i]))) if i == j and tr[i] > 0 else (0, 0, -9)
            E.scale, E.rotation_euler = (-1.25, 1.25, 1.25), (0, -nd, 0)
        fl = math.exp(-14 * max(0, u - .72)) * (u > .72)
        FL.data.energy = 900 * fl
        bu(T, t, lt, b, -2.75, 5.0, .55, z=.02 + .05 * abs(math.sin(6 * t)), look=(.7, .1), wide=1.25, brow=1.0, tilt=.08 * math.sin(3 * t), arms=(1.7, 2.25 + .15 * math.sin(6 * t)), blink=lt - 1.8)
        q = seg(u, .78, .92)
        PC.location = Vector((-1.75, 4.55, 1.10)).lerp(Vector((-.80, 4.2, 1.25)), ease(q)) if q > 0 else (0, 0, -9)
        PC.scale = (max(.01, ease(min(1, 2 * q))) * 1.15,) * 3
        PC.rotation_euler = (0, .15 * math.sin(5 * t) * (1 - q), 0)
        dolly(ease(u), (.35, -.15, 1.65), (-.25, .05, 1.75), (.25, 6, 1.55), (-.10, 6, 1.55), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def s_far(S, T):
    """A road from the sea to the brother: ten milestones; the camera flies along them, one after another, past a tired snail with a suitcase, a fish on a bicycle with a water glass on its head; at the end a river among ferns, there he stands and waves."""
    P.air("rive51", 1.55)
    gr = K.pbr("b_grs", (.17, .235, .060), .95, bump=.8, bscale=8, col2=(.24, .27, .080), cscale=1.)
    h = dunes(0, 149, (-2, 60), (-26, 26), .20, gr)

    def rd(q):
        """The road: from the sea (q 0) to the brother (q 1)."""
        return Vector((1.6 * math.sin(5.4 * q) * (1 - .3 * q), 4.0 + 34 * q, 0))
    n = 90
    Q_ = np.linspace(-.12, 1.03, n)
    v = []
    for d in (-.75, -.25, .25, .75):
        for q in Q_:
            p = rd(q)
            v.append((p.x + d, p.y, h(p.x + d, p.y) + .06))
    K.mesh("rod", np.array(v), OK.grid(n, 4), K.pbr("b_rod", (.50, .36, .17), .95, bump=.5, bscale=14), None)
    ST = []
    for i in range(10):
        p = rd((i + 1) / 10.5)
        E = K.empty("mst", (p.x + 1.15 * (-1) ** i, p.y, h(p.x + 1.15 * (-1) ** i, p.y)))
        V.lathe("mst", [(.24, 0), (.24, .62), (.20, .78), (.10, .87), (0, .89)], IVOR(), E, n=30)
        cyl(S0.TOM(), E, (0, 0, .70), .238, .12, n=30)
        for j in range(i + 1):                                        # as many strokes as hundreds of kilometres
            hb(INK(), E, (-.13 + .065 * (j % 5), -.245, .48 - .20 * (j // 5)), (.014, .010, .070), bevel=0)
        ST.append(E)
    r = random.Random(4)
    for i in range(46):
        q = r.uniform(0, 1.05)
        p = rd(q)
        x = p.x + r.choice((-1, 1)) * r.uniform(2.0, 6.5)
        palm(None, (x, p.y + 1, h(x, p.y + 1) - .05), r.uniform(1.6, 2.6), .12, i)
    SN = K.empty("snl", (0, 0, 0))
    K.tube("snl", [(-.35, 0, .03), (0, 0, .07), (.30, 0, .10), (.42, 0, .28)], .075, BRAS(), SN, [.3, 1.2, 1, .8])
    for i in range(3):
        ball((COPP(), S0.TOM(), COPP())[i], SN, (-.04 + .015 * i, 0, .24 + .03 * i), (.22 - .06 * i, .14 + .015 * i, .22 - .06 * i))
    for q in (-1, 1):
        K.tube("snl", [(.42, q * .03, .30), (.48, q * .06, .46)], .012, BRAS(), SN)
        ball(IVOR(), SN, (.48, q * .06, .48), .035)
        ball(INK(), SN, (.505, q * .062 - .01, .485), .016)
    hb(LEATHER(), SN, (-.05, 0, .55), (.15, .07, .10), bevel=.02)
    Br = brother()
    FN = []
    for i in range(16):
        a = r.uniform(0, 6.28)
        for j in range(5):
            b_ = a + j * 1.26
            p = rd(1.0) + Vector((r.uniform(-.1, .1) + (-1) ** i * (3.0 + .35 * i % 2.2), 1.6 + .2 * (i % 5), 0))
            K.tube("frn", [(p.x, p.y, 0), (p.x + .22 * math.cos(b_), p.y + .22 * math.sin(b_), .55), (p.x + .60 * math.cos(b_), p.y + .60 * math.sin(b_), .60)], .035, OLIV(), None, [1, .8, .1])
        FN.append(i)
    p1 = rd(1.0)
    wt = K.mesh("lak", np.array([(p1.x - 9, p1.y + .2, .16), (p1.x + 9, p1.y + .2, .16), (p1.x + 9, p1.y + 2.2, .16), (p1.x - 9, p1.y + 2.2, .16)]), [(0, 1, 2, 3)], M0.WAT(), None, smooth=False)
    del wt
    keylight(1.45, (0, 3.0, 4.0))
    K.light("SUN", (0, 0, 10), 1.6, (1, .88, .66), .05, (3, 14, 0))

    def anim(t, lt, u):
        q = lerp(-.10, .835, ease(seg(u, 0, .90)))
        c, l_ = rd(q), rd(q + .115)
        sq = .30
        s_ = rd(sq)
        SN.location = (s_.x + .28 + .05 * t % .3, s_.y, .08)
        SN.rotation_euler = (0, 0, 1.2)
        SN.scale = (1.3,) * 3
        wv = math.sin(6 * t)
        Br.put(t, (p1.x + 1.75, p1.y + 1.3, .02), PI, 1.75, .06, (.54, .50, .02), .5, (-.3, -.1), 1.3, lt - 3.2, .9, .12, 0, None, ((.44, .10 + .18 * wv), (.38, -.36)))
        cam((c.x, c.y, 1.30 + .25 * math.sin(PI * seg(u, 0, 1)) + .15 * ease(u)), (l_.x + .10, l_.y, lerp(.95, 1.45, ease(seg(u, .6, .95)))), lerp(24, 27, ease(u)), roll=.07 * math.cos(5.4 * q))
        return {}
    return anim


def s_fish(S, T):
    """The brother in the river, crest high like a knight, bows to one tiny fish; the fish lifts a toothpick as a sword; en garde; clink; Burghi as second holds the towel; the fish bows, jumps into Burghi's bucket and is away."""
    P.air("rive51", 1.55)
    W_ = Sea(.40, (1.4, 20), (-12, 12), (120, 74))
    dunes(-.12, 151, (12.5, 26), (-14, 14), .35)
    for i, x in enumerate((-6.0, -4.4, 4.4, 6.2)):
        palm(None, (x, 13.5, -.1), 2.5, .14, i + 33)
    Br = brother()
    FI = K.empty("fis", (0, 0, 0))
    ball(LAVA(), FI, (0, 0, 0), (.22, .085, .13))
    ball(IVOR(), FI, (.02, -.012, -.045), (.18, .080, .08))
    K.mesh("fis", np.array([(-.18, 0, 0), (-.36, 0, .13), (-.30, 0, 0), (-.36, 0, -.13)]), [(0, 1, 2), (0, 2, 3)], S0.TOM(), FI, smooth=False)
    K.mesh("fis", np.array([(-.10, 0, .11), (.12, 0, .11), (.0, 0, .24)]), [(0, 1, 2)], S0.TOM(), FI, smooth=False)
    ey = Eyes(FI, (.10, -.070, .045), .60, .08)
    TP = K.empty("pik", (0, 0, 0))
    K.tube("pik", [(0, 0, 0), (0, 0, .50)], .014, BRAS(), TP, [1.2, .3])
    hb(BRAS(), TP, (0, 0, .07), (.05, .02, .010), bevel=0)
    b = clerk()
    TW = hb(IVOR(), None, (0, 0, -9), (.17, .02, .24), bevel=.015)
    SP_ = [(ball(glow("b_spk", (1, .80, .36), 2.4), None, (0, 0, -9), .02), i * 2.4) for i in range(16)]
    DR = [(ball(ICE(), None, (0, 0, -9), .04), i * 2.4) for i in range(20)]
    keylight(1.45, (0, 1.6, 2.0))

    def anim(t, lt, u):
        W_.put(t)
        bw = math.sin(PI * seg(u, .08, .28))
        fg = seg(u, .34, .38) * (1 - seg(u, .68, .72))
        c = math.sin(9 * t) * fg
        ang = -.12 - .55 * bw - .45 * fg + .22 * c
        H_ = Br.put(t, (2.95, 6.2, -.24), PI, 1.55, .02 - .04 * bw, (.54, .46 - .14 * bw - .06 * fg, ang), .15 * fg, (-.4, -.5), 1.2, lt - 1.5, -.4 * fg + .4, .10, 0, None, ((.26, -.36), (.34, -.32)))
        co, si = math.cos(ang), math.sin(ang)
        tip = Br.E.matrix_basis @ (H_ + Vector((-.02 * co - .52 * si, -.02, -.02 * si + .52 * co)))
        del tip
        zz = float(W_.h(-.65, 5.5, t))
        ex = seg(u, .82, .94)
        fb = math.sin(PI * seg(u, .74, .82))
        p = Vector((-.75 + .10 * c, 5.45, zz + .42 + .05 * math.sin(5 * t)))
        FI.location = p.lerp(Vector((-2.05, 5.0, .55)), ex) + Vector((0, 0, 1.2 * math.sin(PI * ex))) if ex < 1 else (0, 0, -9)
        FI.rotation_euler = (0, .7 * bw + .6 * fb - .25 * fg - 5 * ex, 0)
        FI.scale = (1.35,) * 3
        ey.put((.5, .5), 1.1, lt - 1.9, -.5 * fg + .5)
        TP.location = p + Vector((.26, -.06, .05)) if ex <= 0 else (0, 0, -9)
        TP.rotation_euler = (0, lerp(.1, .85, fg) + .45 * c, 0)
        TP.scale = (1.4,) * 3
        k = (t * 9 / PI) % 1
        for o, a in SP_:
            o.location = (.02 + .55 * k * math.cos(a), 5.35, 1.12 + .55 * k * math.sin(a)) if fg > .9 and k < .8 else (0, 0, -9)
            o.scale = (.018 * (1 - k),) * 3
        for o, a in DR:
            e = seg(u, .82, .95)
            o.location = (-.75 + .6 * e * math.cos(a), 5.4 + .2 * math.sin(a), zz + 2.4 * e * (1 - e)) if 0 < e < 1 else (0, 0, -9)
        bu(T, t, lt, b, -2.75, 5.5, .45, z=.02 + .03 * math.sin(2 * t), look=(.7, .2), wide=1.3, brow=1.0, tilt=.10 * math.sin(4 * t), arms=(1.6, 1.55), blink=lt - 2.1)
        TW.location, TW.rotation_euler = (-2.18, 5.12, .78 + .03 * math.sin(2 * t)), (0, .10 * math.sin(5 * t), 0)
        dolly(ease(u), (-.55, .15, 1.05), (.25, .45, 1.45), (-.15, 6, 1.05), (.0, 6, 1.15), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim
