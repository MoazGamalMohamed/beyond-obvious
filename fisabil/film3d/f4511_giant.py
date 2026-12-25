"""FILM 45, scene 11: the white giant on paper.

Lines: 0 B show me the large ship! open the file! | 1 Z she is six hundred metres long! and weighs more than two million tons! | 2 B this is no ship... it is a town! | 3 Z her wall is thicker than a house! twelve metres! | 4 B and if something makes a hole in her? | 5 Z we pour water... and it freezes! | 6 B a ship that heals her own wound! | 7 Z and on her deck a hundred and fifty planes! | 8 B and when do we sail? my bags are packed!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_file)), dict(t0=w(1) - .3, f=live(s_long)), dict(t0=w(2) - .3, f=live(s_town)), dict(t0=w(3) - .3, f=live(s_wall)),
            dict(t0=w(4) - .3, f=live(s_hole)), dict(t0=w(5) - .3, f=live(s_pour)), dict(t0=w(6) - .3, f=live(s_heal)), dict(t0=w(7) - .3, f=live(s_planes)),
            dict(t0=w(8) - .3, f=live(s_bags))]


def s_file(S, T):
    """A file as large as a bed on a table under a lamp; Burghi pulls the ribbon, the covers fall open and out of the fold rises, paper layer after paper layer, a white ship as in a children's book; sea, clouds, a paper sun."""
    P.air("noir45", 1.25)
    hb(TOBA(), None, (0, 6.2, 1.7), (5, .05, 2.2), bevel=0)
    hb(O.WOOD(0), None, (.10, 4.0, .60), (1.9, 1.0, .05), bevel=.02)
    lp = K.pbr("i_ppr", (.42, .26, .11), .85, bump=.6, bscale=18)
    CV = [K.empty("cov", (.10, 4.0, .67)) for _ in (0, 1)]
    for q, E in zip((-1, 1), CV):
        hb(lp, E, (q * .75, 0, 0), (.75, .72, .012), bevel=.005)
        hb(CREAM(), E, (q * .74, 0, .016), (.72, .69, .004), bevel=0)
    LY = []

    def lay(pts, m, y):
        E = K.empty("lay", (.10, 4.0 + y, .69))
        n = len(pts)
        P_ = np.array([(x, 0, z_) for x, z_ in pts])
        K.mesh("lay", P_, [tuple(range(n))], m, E).modifiers.new("s", "SOLIDIFY").thickness = .012
        LY.append(E)
        return E
    xs = np.linspace(-1.35, 1.35, 60)
    for i, (y, h, c) in enumerate(((-.52, .10, PETR()), (-.20, .17, K.pbr("i_pw2", (.05, .32, .23), .8)), (.52, .26, PETR()))):
        lay([(-1.35, 0)] + [(x, h + .035 * math.sin(9 * x + 2 * i)) for x in xs] + [(1.35, 0)], c, y)
    sp = CREAM()
    a = lay([(-1.05, .05), (1.12, .05), (1.30, .48), (-1.18, .48)], sp, .05)
    for i in range(12):
        cyl(INK(), a, (-.95 + .17 * i, -.015, .34), .026, .006, (PI / 2, 0, 0), n=20)
    lay([(-.50, .46), (.55, .46), (.55, .66), (.38, .66), (.38, .84), (-.28, .84), (-.28, .66), (-.50, .66)], sp, .12)
    fl = lay([(-.02, .82), (.02, .82), (.02, 1.22), (.34, 1.12), (.02, 1.02)], S0.TOM(), .16)
    lay([(.70 + .20 * math.cos(q), 1.32 + .20 * math.sin(q)) for q in np.linspace(0, 2 * PI, 40)[:-1]], MUST(), .55)
    for i in range(5):
        e = lay([(-.10, .0), (.10, .0), (.02, .13)], (S0.TOM(), MUST())[i % 2], .02)
    PLN = LY[-5:]
    l = K.light("SPOT", (.1, 3.4, 3.2), 380, (1, .80, .50), .2)
    l.data.spot_size = 1.1
    l.rotation_euler = (.15, 0, 0)
    b, ts = agent()
    RB = K.tube("rib", [(0, 0, 0)] * 8, .020, S0.TOM(), None)
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .20, .44))
        CV[1].rotation_euler = (0, 0, 0)
        CV[0].rotation_euler = (0, PI * .97 * (1 - k), 0)
        for i, E in enumerate(LY):
            q = ease(seg(u, .40 + .035 * i, .52 + .035 * i))
            v = q * (1 + .18 * math.sin(PI * q))
            E.rotation_euler = (PI / 2 * (1 - min(1.06, v)), 0, 0)
            E.scale = (1 if q > 0 else .001,) * 3
        for i, E in enumerate(PLN):
            E.location = (.10 - .85 + .40 * i, 4.02, .69 + (.49 + .02 * abs(math.sin(5 * t + i))) * ease(seg(u, .70, .80)))
        p = ease(seg(u, .06, .20))
        x = lerp(-.75, -1.15, p)
        bu(T, t, lt, b, x, 3.05, .55, look=(.6, lerp(-.2, .1, k)), wide=lerp(1., 1.45, seg(u, .45, .6)), brow=lerp(.2, 1., seg(u, .45, .6)), tilt=.05, arms=(lerp(1.4, 1.8, p), 1.2), blink=lt - 1.3)
        ts.put(t, 0)
        h = Vector((x + .42, 2.85, 1.05))
        e = Vector((lerp(-.05, -1.0, p), 3.32, .69))
        A.pts(RB, [h.lerp(e, i / 7) + Vector((0, 0, -.16 * math.sin(PI * i / 7))) for i in range(8)])
        dolly(u, (-.45, -.85, 1.75), (.15, -.65, 1.85), (-.15, 3.8, .98), (.0, 3.9, 1.12), 27, (-.04, .04))
        return {}
    return anim


def s_long(S, T):
    """A flight along her: bow, deck, deck, deck; on the deck six football pitches one behind the other, on each a tiny match; the bow is long gone in the haze when the stern comes; Ziad runs beside with a tape measure."""
    P.air("sea45", 1.25)
    sea = Sea()
    ic = WICE()
    L = 26.
    hb(ic, None, (0, 2 + L / 2, .28), (1.55, L / 2, .62), bevel=.12)
    K.prim("cone", "bow", ic, None, loc=(0, 1.4, .28), rot=(PI / 2, 0, 0), radius1=1.9, radius2=.05, depth=2.2, vertices=4).scale = (.82, .33 * 2, 1)
    gm = [K.pbr("i_gr%d" % i, c, .95, bump=1., bscale=30) for i, c in enumerate(((.075, .27, .045), (.11, .34, .06)))]
    r = random.Random(2)
    PLY = []
    for j in range(6):
        y0 = 2.6 + 4.1 * j
        for i in range(8):
            hb(gm[i % 2], None, (0, y0 + .235 + .47 * i, .912), (1.12, .235, .012), bevel=0)
        for x, y, a, b_ in ((0, y0, 1.1, .015), (0, y0 + 3.76, 1.1, .015), (-1.1, y0 + 1.88, .015, 1.88), (1.1, y0 + 1.88, .015, 1.88), (0, y0 + 1.88, 1.1, .012)):
            hb(CREAM(), None, (x, y, .928), (a, b_, .004), bevel=0)
        ring(CREAM(), None, (0, y0 + 1.88, .930), .32, .010)
        for q in (0, 1):
            y = y0 + 3.76 * q
            K.tube("gol", [(-.22, y, .92), (-.22, y, 1.14), (.22, y, 1.14), (.22, y, .92)], .014, CREAM(), None)
        for i in range(10):
            E = K.empty("ply", (0, 0, 0))
            m = (S0.TOM(), MUST())[i % 2]
            cyl(m, E, (0, 0, .09), .035, .12)
            ball(LEATHER(), E, (0, 0, .19), .035)
            PLY.append((E, r.uniform(-.85, .85), y0 + r.uniform(.4, 3.3), r.uniform(0, 6), j))
        PLY.append((ball(CREAM(), None, (0, 0, 0), .035), 0, y0 + 1.88, j * 1.3, -1))
    hb(ic, None, (1.05, 27.2, 1.5), (.35, .7, .7), bevel=.05)
    for i in range(24):
        cyl(INK(), None, (-1.56, 3 + 1.05 * i, .42), .06, .03, (0, PI / 2, 0), n=20)
    z = D0.ziad()
    TP = hb(MUST(), None, (0, 0, 0), (.02, 1, .003), bevel=0)
    SP = K.empty("tap", (0, 0, 0))
    cyl(S0.TOM(), SP, (0, 0, 0), .12, .07, (0, PI / 2, 0), n=40)
    keylight(1.0, (0, 3.5, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        yc = lerp(-1.6, 14.5, ease(u))
        for E, x, y, p, j in PLY:
            E.location = (x + .25 * math.sin(2.1 * t + p), y + .35 * math.sin(1.7 * t + 2 * p), .93 + (.03 * abs(math.sin(9 * t + p)) if j >= 0 else .04))
        yz = yc + 3.9
        s = math.sin(13 * t)
        z.location = (-1.30, yz, .915 + .04 * abs(s))
        zi(T, t, z, (.30, -.26 - .12 * s, 1.10 + .10 * s, .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, lean=.12, tilt=.03 * s, brows=1., blink=lt - .8)
        SP.location, SP.rotation_euler = (-1.0, yz - .30 - .12 * s, 2.02 + .10 * s), (20 * t, 0, 0)
        TP.location, TP.scale = (-1.30, (yz + 1.6) / 2, .935), (.03, max(.01, (yz - 1.6) / 2), .003)
        dolly(u, (.55, yc, 2.6), (.10, yc, 2.45), (-.45, yc + 6, .95), (-.35, yc + 5.2, 1.15), 25, (.06, -.05))
        return {}
    return anim


def s_town(S, T):
    """On the deck a small town: a tram rings, washing between the funnels, a baker, a school bell, a barber, a lamp lighter; Burghi with a town map asks a gull for the way to the bow."""
    P.air("sun44", 1.15)
    hb(WICE(), None, (0, 6, -.05), (4, 6, .05), bevel=0)
    r = random.Random(3)
    cl = (S0.TOM(), MUST(), PETR(), CREAM(), LEATHER())
    for q in (-1, 1):
        for i in range(5):
            h = r.uniform(1.3, 2.4)
            y = 3.9 + 1.5 * i
            m = cl[(i + (q > 0) * 2) % 5]
            hb(m, None, (q * 2.05, y, h / 2), (.62, .68, h / 2), bevel=.02)
            K.prim("cone", "rof", LEATHER() if m is not LEATHER() else S0.TOM(), None, loc=(q * 2.05, y, h + .25), rot=(0, 0, PI / 4), radius1=1.02, radius2=.05, depth=.5, vertices=4)
            for k in range(int(h / .55)):
                for d in (-.3, .3):
                    hb(glow("i_wnd", (1, .60, .20), .9) if (k + i) % 2 else INK(), None, (q * 1.425, y + d, .55 + .55 * k), (.012, .12, .15), bevel=0)
    LN = []
    for i in range(2):
        y = 4.6 + 1.6 * i
        K.tube("lin", [(-1.42, y, 2.0), (0, y, 1.82), (1.42, y, 2.0)], .008, INK(), None)
        for k in range(7):
            LN.append((hb(cl[(k + i) % 4], None, (0, 0, 0), (.13, .006, .15), bevel=0), -1.05 + .35 * k, y, k + 3 * i))
    TM = K.empty("trm", (0, 0, 0))
    hb(S0.TOM(), TM, (0, 0, .52), (.34, .62, .28), bevel=.05)
    hb(CREAM(), TM, (0, 0, .95), (.32, .60, .18), bevel=.04)
    hb(S0.TOM(), TM, (0, 0, 1.17), (.36, .66, .045), bevel=.03)
    hb(K.pbr("i_sky", (.22, .42, .36), .3, coat=1.), TM, (0, -.61, .95), (.25, .012, .13), bevel=.01)
    ball(glow("i_blb", (1, .72, .34), 1.6), TM, (0, -.63, .56), .055)
    BL = ball(O.BRASS(), TM, (0, -.45, 1.27), .07)
    for x in (-.24, .24):
        K.tube("rai", [(x + .35, 1.6, .012), (x + .35, 12, .012)], .014, INK(), None)
        for y in (-.35, .35):
            cyl(INK(), TM, (x, y, .13), .13, .05, (0, PI / 2, 0), n=30)
    for i in range(4):
        cyl(WICE(), None, (-.9 + .6 * i, 11.6, 1.8), .22, 2.8, n=40)
        cyl(S0.TOM(), None, (-.9 + .6 * i, 11.6, 3.1), .23, .3, n=40)
    f = Z.folk("lady", (0, 0, 0), 0, .80)
    c = Z.folk("mason", (0, 0, 0), 0, .80)
    V.lathe("tqe", [(.24, 0), (.25, .12), (.32, .20), (.28, .32), (0, .36)], CREAM(), c.H, n=40).location = (0, .02, .20)
    BRD = hb(K.pbr("i_brd2", (.52, .27, .080), .8, bump=1., bscale=9, col2=(.68, .43, .16), cscale=2), None, (0, 0, 0), (.30, .06, .05), bevel=.05)
    b, ts = agent()
    MP = K.empty("map", (0, 0, 0))
    for i in range(4):
        hb(CREAM(), MP, (-.225 + .15 * i, -.01 * (i % 2), 0), (.075, .003, .20), (0, 0, .25 * (-1) ** i), 0)
    K.tube("map", [(-.25, -.03, -.10), (-.05, -.03, .05), (.10, -.03, -.02), (.24, -.03, .12)], .008, S0.TOM(), MP)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for o, x, y, p in LN:
            s = .25 * math.sin(3 * t + p)
            zz = 1.82 + .18 * (x / 1.42) ** 2
            o.location, o.rotation_euler = (x, y + .07 * s, zz - .16), (s, 0, 0)
        y = lerp(9.5, 3.9, ease(seg(u, .0, .85)))
        TM.location, TM.rotation_euler = (.35, y, .02 * abs(math.sin(9 * t))), (0, .015 * math.sin(8 * t), 0)
        BL.location.x = .03 * math.sin(30 * t)
        w = math.sin(7 * t)
        f.R.location, f.R.rotation_euler = (1.12, 3.75, 0), (0, 0, -.5)
        f.pose(t, look=(-.3, 0), wide=1., brow=.6, yaw=0, nod=0, tilt=0, lean=0, talk=.4 * abs(w), blink=lt - 1.1, a=(.30, -.26, 1.0), b=(-.30, -.28, 1.45 + .08 * w), bob=.01)
        xc = lerp(-1.6, .1, u) * .5 - .9
        c.R.location, c.R.rotation_euler = (xc - .1, 4.7, .03 * abs(w)), (0, 0, .6)
        c.pose(t, look=(.3, 0), wide=1., brow=.6, yaw=0, nod=0, tilt=.03 * w, lean=0, talk=0, blink=lt - 1.6, a=(.25, -.38, 1.0), b=(-.25, -.38, 1.0), bob=.01)
        BRD.location, BRD.rotation_euler = (xc + .10, 4.36, .96), (0, 0, .6)
        bu(T, t, lt, b, -.42, 2.75, .2 + .3 * math.sin(1.6 * t), look=(.4 * math.sin(2.1 * t), -.3 * (u < .5)), wide=1.2, brow=.9, tilt=.10 * math.sin(2 * t), arms=(1.7, 1.7), blink=lt - 1.)
        ts.put(t, 0)
        MP.location, MP.rotation_euler = (-.38, 2.32, 1.02), (-.35, .05 * w, .1)
        dolly(u, (.45, -1.05, 1.65), (-.15, -1.25, 1.50), (.05, 4.6, 1.25), (0, 4.6, 1.22), 25, (.05, -.04))
        return {}
    return anim


def s_wall(S, T):
    """The wall cut through: in a niche of the ice stands a whole two storey house with garden and still there is ice left and right; Ziad stretches a folding rule from edge to edge, runs out of rule, lies down for the rest."""
    P.air("cold45", 1.2)
    hb(STONE(), None, (0, 5, -.05), (6, 4, .05), bevel=0)
    ic = WICE()
    hb(ic, None, (0, 6.6, 1.6), (2.5, .8, 1.75), bevel=.05)
    for q in (-1, 1):
        for i in range(6):
            hb(ic, None, (q * (1.72 + .06 * (i % 2)), 5.0, .27 + .54 * i), (.62, .95, .265), bevel=.04)
    hb(ic, None, (0, 5.0, 2.95), (2.4, .95, .32), bevel=.05)
    hs = K.empty("hse", (0, 5.0, 0))
    hb(MUST(), hs, (0, 0, .75), (.74, .5, .75), bevel=.02)
    K.mesh("rof", np.array([(-.86, -.6, 1.48), (.86, -.6, 1.48), (0, -.6, 2.18), (-.86, .6, 1.48), (.86, .6, 1.48), (0, .6, 2.18)]), [(0, 1, 2), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], S0.TOM(), hs)
    hb(PETR(), hs, (0, -.505, .33), (.14, .02, .33), bevel=.01)
    WN = [hb(glow("i_wnd", (1, .60, .20), 1.0), hs, (x, -.505, zz), (.13, .012, .15), bevel=0) for x in (-.45, .45) for zz in (.5, 1.12)]
    hb(BRICK(), hs, (.42, .1, 2.05), (.09, .09, .28), bevel=.01)
    PF = Puffs(8, (.62, .62, .50), .10)
    r = random.Random(4)
    for i in range(12):
        ball(K.pbr("i_bsh", (.05, .20, .035), .9, bump=1.5, bscale=14), None, (-.95 + .17 * i + (.35 if i > 5 else 0) * 0, 4.18, .08), (.11, .10, .12)) if abs(-.95 + .17 * i) > .22 else None
    RL = []
    for i in range(14):
        RL.append(hb((MUST(), CREAM())[i % 2], None, (0, 0, -9), (.172, .012, .028), bevel=.004))
    b, ts = agent()
    z = D0.ziad()
    keylight(1.15, (0, 3., 1.3))

    def anim(t, lt, u):
        PF.put(t, (.42, 5.1, 2.35), (.1, -.35, .15), .10)
        k = ease(seg(u, .04, .62))
        n = 14
        for i, o in enumerate(RL):
            q = max(0, min(1, k * n - i))
            o.location = (-2.32 + .172 + .335 * i, 3.72, .98 + .02 * (i % 2)) if q > 0 else (0, 0, -9)
            o.rotation_euler = (0, 1.4 * (1 - q), 0)
        x = lerp(-2.0, 1.75, k)
        s = math.sin(10 * t) * (0 < k < 1)
        z.location = (x, 3.25, .03 * abs(s))
        e = ease(seg(u, .64, .74))
        zi(T, t, z, (lerp(.46, .50, e), lerp(.22, -.24, e), lerp(1.02, 1.30, e), .2, .7), (lerp(-.22, -.50, e), lerp(-.28, -.24, e), lerp(1.0, 1.30, e), -.2, .7), 1, yaw=lerp(.55, 0, e), tilt=.03 * s, brows=1., blink=lt - .8)
        bu(T, t, lt, b, -1.15, 2.75, .65 + .2 * k, look=(.5, .2), wide=1.4, brow=1., tilt=.06, arms=(1.2, 1.8), blink=lt - 1.1)
        ts.put(t, 0)
        dolly(u, (-.95, -1.75, 1.45), (.55, -1.95, 1.55), (-.55, 4.6, 1.22), (.15, 4.6, 1.30), 25, (-.05, .04))
        return {}
    return anim


def _hull(hole=True):
    """The outside of her white wall seen from near, with a round hole in the middle at (.25, 1.15). Front face y 3.8."""
    ic = WICE()
    c, R = (.25, 1.18), .42
    n = 64
    a = np.linspace(0, 2 * PI, n)
    r = random.Random(3)
    jag = np.array([R * (1 + .10 * r.uniform(-1, 1)) for _ in range(n - 1)])
    jag = np.append(jag, jag[0])
    P0 = np.stack([c[0] + jag * np.cos(a), 0 * a + 3.8, c[1] + jag * np.sin(a)], -1)
    big = np.maximum(np.abs(np.cos(a)) / 4., np.abs(np.sin(a)) / 2.6)
    P1 = np.stack([c[0] + np.cos(a) / big, 0 * a + 3.8, c[1] + np.sin(a) / big], -1)
    Pb = P0 * 1.
    Pb[:, 1] = 4.9
    K.mesh("hul", np.concatenate([P1, P0, Pb]), OK.grid(n, 3), ic, None)
    for i in range(5):
        K.tube("sea", [(-4, 3.79, .02 + .62 * i), (4, 3.79, .02 + .62 * i)], .010, K.pbr("i_trk", (.26, .33, .27), .4), None) if i not in (1, 2) else [K.tube("sea", [(q * 4, 3.79, .02 + .62 * i), (c[0] + q * .50, 3.79, .02 + .62 * i)], .010, K.pbr("i_trk", (.26, .33, .27), .4), None) for q in (-1, 1)]
    return c, R, jag


def s_hole(S, T):
    """A sword fish with a dented nose swims off, embarrassed; behind it a round hole in the white wall and water jets through, thick as a barrel; Burghi puts his claw in, his hat, his own head: stuck, eyes on the other side."""
    P.air("sea45", 1.2)
    sea = Sea()
    c, R, jag = _hull()
    hb(INK(), None, (.25, 5.2, 1.2), (1, .05, 1), bevel=0)
    m = K.pbr("i_swf", (.07, .16, .17), .3, coat=.6)
    SF = K.empty("swf", (0, 0, 0))
    ball(m, SF, (0, 0, 0), (.55, .13, .17))
    ball(CREAM(), SF, (-.03, -.01, -.06), (.45, .12, .10))
    BN = K.tube("swn", [(.48, 0, .02), (.75, 0, .04), (.84, 0, .20), (.76, 0, .30), (.92, 0, .36)], .025, m, SF, [1.6, 1.1, 1., .8, .4])
    K.prim("cone", "swd", m, SF, loc=(.12, 0, .25), rot=(0, -.5, 0), radius1=.12, radius2=.01, depth=.30, vertices=14).scale = (1, .25, 1)
    K.mesh("swt", np.array([(-.48, 0, 0), (-.80, 0, .30), (-.66, 0, 0), (-.80, 0, -.30)]), [(0, 1, 2), (0, 2, 3), (2, 1, 0), (3, 2, 0)], m, SF)
    ey = Eyes(SF, (.34, -.115, .06), .5)
    b, ts = agent(hat_=False)
    h_ = hat(None, (0, 0, 0))
    wm = K.pbr("i_bwt", (.05, .34, .27), .04, coat=1.)
    r = random.Random(5)
    JT = [(ball(wm if i % 3 else CREAM(), None, (0, 0, -9), 1), r.uniform(-1, 1), r.uniform(-1, 1), r.random(), r.uniform(.05, .13)) for i in range(120)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        x = lerp(.95, 2.3, ease(seg(u, .10, .55)))
        SF.location, SF.rotation_euler = (x, 2.95, .42 + .10 * abs(math.sin(4 * t))), (0, .2 * math.sin(4 * t), 0)
        ey.put(look=(.5, .5), wide=1.0, blink=lt - .7, brow=1.)
        k = ease(seg(u, .60, .72))
        st = 1 - ease(seg(u, .66, .72))
        for o, a, h, p, s in JT:
            f = (1.9 * t + p) % 1
            q = s * (.6 + .8 * f) * max(st, .0)
            zz = 1.18 + .22 * h + .25 * f - 1.1 * f * f
            o.location, o.scale = (.25 + a * (.22 + .35 * f) - .20 * f * f, 3.8 - 1.1 * f, max(.03, zz)), (q + .001,) * 3
        p1 = ease(seg(u, .22, .32))
        bx = lerp(-1.15, lerp(-.70, .25, k), p1)
        by = lerp(3.0, 3.52, k)
        bu(T, t, lt, b, bx, by, lerp(.75, PI * .92, k), z=lerp(0, -.02, k), look=(.5, 0), wide=1.35, brow=1., tilt=.05 * math.sin(5 * t), nod=.25 * k, arms=(lerp(1.9, 2.3 + .4 * math.sin(14 * t), k), lerp(1.2, 2.3 - .4 * math.sin(14 * t), k)), blink=lt - 1.)
        ts.put(t, 0)
        f = seg(u, .36, .60)
        h_.location = (lerp(bx, -1.6, f), lerp(3.05, 2.4, f), 1.52 + 1.6 * f * (1 - f) - 1.3 * f)
        h_.rotation_euler = (-.16 + 3 * f, 4 * f, 0)
        if f >= 1:
            h_.location = (-1.0, 2.5, sea.at(-1.0, 2.5) + .02)
            h_.rotation_euler = (.05 * math.sin(2 * t), .1, .5)
        dolly(u, (.55, -1.05, 1.35), (-.15, -.85, 1.40), (.25, 3.6, 1.05), (.12, 3.6, 1.12), 26, (.05, -.05))
        return {}
    return anim


def s_pour(S, T):
    """Ziad on a plank swing before the wall with a tin watering can: he pours; the water in the hole stands still, whitens from the rim to the middle, crackling, closes like an eye; he wipes over it with a trowel, blows."""
    P.air("sea45", 1.2)
    sea = Sea()
    c, R, jag = _hull()
    hb(INK(), None, (.25, 5.2, 1.2), (1, .05, 1), bevel=0)
    n, k = 64, 8
    a = np.linspace(0, 2 * PI, n)
    wm = K.pbr("i_bwt", (.05, .34, .27), .04, coat=1.)
    WD = K.mesh("wds", np.zeros((n * 2, 3)), OK.grid(n, 2), wm, None)
    IR = K.mesh("ird", np.zeros((n * k, 3)), OK.grid(n, k), WICE(), None)
    CN = K.empty("can", (0, 0, 0))
    tm = K.pbr("i_tin", (.40, .44, .34), .3, metal=.8)
    V.lathe("can", [(0, 0), (.14, 0), (.15, .03), (.13, .26), (.12, .27)], tm, CN, n=50)
    K.tube("can", [(.12, 0, .06), (.28, 0, .18), (.38, 0, .32)], .025, tm, CN, [1.3, .9, .8])
    cyl(tm, CN, (.40, 0, .345), .06, .03, (0, .9, 0))
    K.tube("can", [(-.10, 0, .26), (-.04, 0, .40), (.10, 0, .26)], .014, tm, CN)
    DR = [(ball(wm, None, (0, 0, -9), (.012, .012, .02)), random.Random(i).uniform(-1, 1), random.Random(i + 60).random()) for i in range(40)]
    for q in (-1, 1):
        K.tube("rop", [(-.95 + .42 * q, 3.35, 4.), (-.95 + .42 * q, 3.35, .30)], .016, LEATHER(), None)
    hb(O.WOOD(1), None, (-.95, 3.35, .28), (.55, .24, .03), bevel=.01)
    TR = K.empty("trw", (0, 0, 0))
    K.mesh("trw", np.array([(-.02, 0, 0), (.16, 0, .07), (.24, 0, 0), (.16, 0, -.07)]), [(0, 1, 2, 3), (3, 2, 1, 0)], tm, TR)
    cyl(O.WOOD(1), TR, (-.10, -.03, 0), .022, .16, (0, PI / 2, 0))
    ST = [K.prim("ico_sphere", "str", MUST(), None, loc=(0, 0, -9), radius=.03, subdivisions=1) for _ in range(6)]
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        q = ease(seg(u, .26, .66))
        r_in = max(.001, 1 - q)
        P_ = lambda f, y: np.stack([c[0] + jag * f * np.cos(a), 0 * a + y, c[1] + jag * f * np.sin(a)], -1)
        A.put(WD, np.concatenate([P_(1., 3.86), P_(.001, 3.86)]))
        A.put(IR, np.concatenate([P_(1.03 - (1.03 - r_in) * j / (k - 1), 3.83 - .035 * math.sin(PI * (j / (k - 1)) * (q < 1)) * (q > 0) - .02 * q) for j in range(k)]))
        g = ease(seg(u, .60, .68))
        s = math.sin(8 * t)
        z.location = (-.95, 3.33, .31)
        pour = ease(seg(u, .08, .18)) * (1 - ease(seg(u, .54, .60)))
        hx = lerp(.52, .92 + .14 * s, g)
        zi(T, t, z, (lerp(.52, .78, g), lerp(-.14, .06, g), lerp(1.36, .98 + .10 * s, g), .3, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, lean=.05, brows=.9, blink=lt - .8)
        CN.location, CN.rotation_euler = (lerp(-.35, -.62, g), lerp(3.12, 3.05, g), lerp(1.58, 1.05, g)), (0, .75 * pour, 0)
        if g > .5:
            CN.location = (-1.22, 3.20, .31)
        TR.location, TR.rotation_euler = ((-.05 + .16 * s, 3.62, 1.26 + .12 * s), (0, -.3 + .2 * s, 0)) if g > .5 else ((0, 0, -9), (0, 0, 0))
        for o, x, p in DR:
            f = (2.2 * t + p) % 1
            o.location = (.08 + .10 * f + .04 * x, 3.35 + .40 * f, 1.50 + .05 * x - .35 * f * f) if pour > .6 else (0, 0, -9)
        for i, o in enumerate(ST):
            f = seg(u, .80, .98)
            an = i * PI / 3
            o.location = (c[0] + (.2 + .35 * f) * math.cos(an), 3.70, c[1] + (.2 + .35 * f) * math.sin(an)) if 0 < f < 1 else (0, 0, -9)
        dolly(u, (.45, -.85, 1.50), (.05, -.55, 1.42), (-.25, 3.6, 1.20), (-.12, 3.6, 1.20), 27, (.05, -.04))
        return {}
    return anim


def s_heal(S, T):
    """The ship herself: a plaster cross... a round plaster on her cheek, a doctor's hammer in a gull's beak; she sneezes snow, smiles, winks; Burghi with a stethoscope at her bow gets a kiss of frost on his front."""
    P.air("sea45", 1.25)
    sea = Sea()
    SH = Ship(True, 6, True, "shh")
    f = bpy.data.objects.get("shh")
    PT = K.empty("pls", (0, 0, 0))
    b, ts = agent()
    ST = K.tube("sts", [(0, 0, 0)] * 9, .016, INK(), None)
    SC = cyl(O.BRASS(), None, (0, 0, 0), .07, .035, (PI / 2, 0, 0))
    rb = rowboat((0, 0, 0), 0, 1., (.62, .15, .055))
    SN = Puffs(20, (.88, .92, .76), .3)
    r = random.Random(3)
    HF = [K.prim("ico_sphere", "hrt", CREAM(), None, loc=(0, 0, -9), radius=.03, subdivisions=1) for _ in range(12)]
    keylight(1.2, (0, 3., 1.3))

    def anim(t, lt, u):
        sea.put(t)
        w = .04 * math.sin(1.3 * t)
        e = seg(u, .44, .50) * (1 - seg(u, .54, .62))
        wk = seg(u, .72, .76) * (1 - seg(u, .86, .90))
        SH.put(t, (1.05, 5.9, -.10 + w), .50, .62, look=(-.5, -.3), wide=lerp(1.05, .5, e), brow=.8, jaw=.18 + .6 * e, blink=lt - 1.1 if u < .7 else (u - .74) * 8, pitch=.04 * math.sin(1.1 * t) - .10 * e)
        SN.put(t, (.15, 4.3, 1.15), (-.9, -.9, .1), .22 * e + .001)
        rb.location, rb.rotation_euler = (-1.0, 3.35, .02 + w), (0, .05 * math.sin(1.4 * t) - .12 * e, .9)
        bu(T, t, lt, b, -.95, 3.2, .75, z=.16 + w, look=(.6, .2), wide=lerp(1.1, 1.5, e), brow=.8, tilt=.08 * math.sin(2 * t) - .18 * e, arms=(1.75, 1.2), blink=lt - 1.5)
        ts.put(t, min(1, 1.2 * seg(u, .48, .52)))
        s_ = Vector((-.28, 3.55, 1.05 + w))
        SC.location, SC.rotation_euler = s_, (PI / 2, 0, .7)
        h = Vector((-.92, 2.95, 1.12 + w))
        A.pts(ST, [h.lerp(s_, i / 8) + Vector((0, -.05, -.30 * math.sin(PI * i / 8))) for i in range(9)])
        for i, o in enumerate(HF):
            q = seg(u, .74, .98)
            an = 2.4 * i
            o.location = (.10 - .9 * q + .16 * math.cos(an), 4.2 - .8 * q, 1.2 + .3 * q + .16 * math.sin(an)) if 0 < q < 1 else (0, 0, -9)
        dolly(u, (-.75, -1.45, 1.45), (.05, -1.05, 1.50), (.10, 4.6, 1.05), (.02, 4.4, 1.12), 26, (-.05, .05))
        return {}
    return anim


def s_planes(S, T):
    """A hundred and fifty planes in rows on the white deck, small as bees; one after the other takes a run and lifts, a spiral of planes over the ship draws a white ribbon in the sky; Ziad waves them off with two paddles."""
    P.air("sea45", 1.3)
    sea = Sea()
    hb(WICE(), None, (0, 9, -.25), (2.3, 8, .25), bevel=.05)
    hb(WICE(), None, (1.9, 9.5, .7), (.35, .9, .75), bevel=.05)
    m = [MUST(), S0.TOM(), CREAM(), PETR()]
    src = []
    for k in range(4):
        E = K.empty("bee", (0, 0, 0))
        V.lathe("bee", [(0, -.24), (.045, -.20), (.055, 0), (.03, .16), (.006, .24)], m[k], E, n=14).rotation_euler = (-PI / 2, 0, 0)
        hb(m[k], E, (0, -.06, 0), (.26, .05, .008), bevel=0)
        hb(m[k], E, (0, .20, .01), (.09, .03, .006), bevel=0)
        hb(m[k], E, (0, .21, .05), (.006, .03, .05), bevel=0)
        cyl(INK(), E, (0, -.245, 0), .10, .003, (PI / 2, 0, 0), n=20)
        src.append(E)
    PL = []
    for i in range(150):
        E = K.empty("pln", (0, 0, 0))
        for c in src[i % 4].children:
            o = c.copy()
            o.parent = E
            bpy.context.collection.objects.link(o)
        PL.append(E)
    for e in src:
        e.location = (0, 0, -9)
    for i in range(14):
        hb(INK(), None, (-.95, 2. + 1.05 * i, .006), (.02, .3, .003), bevel=0)
    z = D0.ziad()
    PD = [K.empty("pdl", (0, 0, 0)) for _ in (0, 1)]
    for o in PD:
        cyl(S0.TOM(), o, (0, 0, .20), .12, .015, (PI / 2, 0, 0))
        cyl(O.WOOD(1), o, (0, 0, .02), .014, .20)
    keylight(1.1, (0, 3.2, 1.3))

    def fly(q):
        """q seconds since it began to roll."""
        if q < 1.0:
            return Vector((-.95, 9.5 - 6.2 * q * q * .5 - .0, .07)), 0, 0
        d = q - 1.0
        y = 6.4 - 6.2 * d
        if d < .5:
            return Vector((-.95 + .5 * d, y, .07 + 2.2 * d * d * 1.6)), .25, 0
        a = 1.15 * (d - .5)
        R = 2.6
        return Vector((-.70 + R - R * math.cos(a) * 1. - 0, 3.3 - R * math.sin(a), .95 + .42 * a)), .12, a

    def anim(t, lt, u):
        sea.put(t)
        for i, E in enumerate(PL):
            q = lt * 1.25 - .06 * i + .9
            if q <= 0 or i > 95:
                col, row = i % 6, i // 6
                E.location, E.rotation_euler = (-.35 + .30 * col, 3.3 + .47 * row, .07), (0, 0, 0)
                if col >= 5 and row > 10:
                    E.location.x -= 0
            else:
                p, c, a = fly(q)
                p2, _, _ = fly(q + .03)
                d = p2 - p
                E.location = p
                E.rotation_euler = (-math.atan2(d.z, math.hypot(d.x, d.y)), .5 * (a > 0), math.atan2(d.x, -d.y))
        s = math.sin(5 * t)
        z.location = (-1.55 + 2.75 * 0, 2.55, 0)
        r1, r2 = (.44 + .10 * s, -.18, 1.42 + .20 * s), (-.44 - .10 * s, -.18, 1.42 - .20 * s)
        zi(T, t, z, (*r1, .3, .5), (*r2, -.3, .5), 1, yaw=.45, pitch=-.12, tilt=.04 * s, brows=1., blink=lt - .8)
        for o, h, q in zip(PD, (r1, r2), (1, -1)):
            o.location, o.rotation_euler = z.location + Vector(h) + Vector((q * .02, -.06, .06)), (0, q * .4, 0)
        dolly(u, (.55, -1.95, 1.45), (.05, -1.55, 1.75), (.05, 5, 1.15), (.0, 5, 1.55), 24, (.06, -.05))
        return {}
    return anim


def s_bags(S, T):
    """At the foot of the gangway Burghi between suitcases as high as a tower, sun hat over the agent's hat, swim ring, tennis racket; the gangway goes up without him; the lowest case bursts: rubber ducks for a whole navy."""
    P.air("sea45", 1.2)
    hb(O.WOOD(1), None, (0, 3.6, -.05), (5, 2., .05), bevel=0)
    for i in range(20):
        hb(O.WOOD(i % 3), None, (-3.3 + .35 * i, 3.6, .004), (.17, 2., .006), bevel=0)
    hb(WICE(), None, (1.2, 6.9, 1.6), (4, .7, 2.2), bevel=.08)
    GW = K.empty("gwy", (1.6, 5.9, 2.2))
    hb(O.WOOD(2), GW, (0, -1.25, 0), (.36, 1.25, .025), bevel=.005)
    for i in range(9):
        hb(O.WOOD(0), GW, (0, -.2 - .28 * i, .035), (.34, .02, .015), bevel=0)
    CS = []
    cl = (LEATHER(), S0.TOM(), MUST(), PETR(), LEATHER(), S0.TOM())
    r = random.Random(6)
    for i in range(6):
        E = K.empty("cas", (0, 0, 0))
        w = .52 - .055 * i
        hb(cl[i], E, (0, 0, 0), (w, .20, .15), bevel=.04)
        for q in (-1, 1):
            hb(O.BRASS(), E, (q * w * .6, -.205, .02), (.025, .01, .04), bevel=.005)
            hb(TOBA() if i % 2 else CREAM(), E, (q * w * .82, 0, 0), (.02, .205, .155), bevel=.02)
        K.tube("cas", [(-.08, -.19, .06), (-.06, -.26, .08), (.06, -.26, .08), (.08, -.19, .06)], .014, INK(), E)
        CS.append(E)
    DK = []
    for i in range(40):
        E = K.empty("dck", (0, 0, -9))
        ball(MUST(), E, (0, 0, .05), (.06, .085, .05))
        ball(MUST(), E, (0, -.055, .115), .042)
        ball(S0.TOM(), E, (0, -.10, .11), (.02, .026, .009))
        DK.append((E, r.uniform(0, 2 * PI), r.uniform(.5, 2.4), r.uniform(1.6, 4.2), r.uniform(-5, 5)))
    b, ts = agent()
    H_ = bpy.data.objects["b_head"]
    V.lathe("sht", [(.60, -.01), (.59, .0), (.31, .03), (.29, .18), (.20, .25), (0, .26)], K.pbr("i_str", (.66, .43, .13), .9, bump=1., bscale=24), H_, n=70).location = (0, .05, .42)
    RG = ring(S0.TOM(), bpy.data.objects["b_body"], (0, 0, .10), .34, .11)
    z = D0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .62))
        GW.rotation_euler = (lerp(-.95, .75, k) * -1, 0, 0)
        d = max(0, u - .60) * lt / max(u, 1e-6)
        s = math.sin(3 * t)
        for i, E in enumerate(CS):
            zz = .16 + .31 * i
            if d > 0:
                zz -= min(.31, 3.5 * max(0, d - .05) ** 2) * (i > 0)
            E.location = (-1.05 + .012 * i * i * s, 3.75, zz)
            E.rotation_euler = (0, .012 * i * s, .1 * (-1) ** i)
            if i == 0 and d > 0:
                E.scale = (1 + .2 * min(1, 5 * d), 1, max(.12, 1 - 3 * d))
                E.location.z = .16 * E.scale[2]
        for E, a, v, w, q in DK:
            if d <= 0:
                E.location = (0, 0, -9)
                continue
            te = (w + math.sqrt(w * w + 19.6 * .2)) / 9.8
            g = min(d, te)
            E.location = (-1.05 + v * g * math.cos(a), 3.55 - .55 * v * g * abs(math.sin(a)), max(.0, .2 + w * g - 4.9 * g * g))
            E.rotation_euler = (0, 0, a) if d >= te else (q * g, q * g, a)
        l = seg(u, .38, .46)
        bu(T, t, lt, b, .02, 3.05, lerp(-.2, .55, l) - .5 * seg(u, .64, .70), look=(lerp(0, .6, l) - 1.0 * seg(u, .64, .70), .2 * l), wide=lerp(1.1, 1.5, l), brow=.9, tilt=.05 * s, arms=(lerp(1.3, 2.3, l), 1.3), blink=lt - 1.)
        ts.put(t, 0)
        z.location = (1.25, 3.35, 0)
        g = ease(seg(u, .64, .74))
        zi(T, t, z, (.26, lerp(-.26, -.22, g), lerp(1.0, .98, g), .1, .2), (lerp(-.26, -.10, g), lerp(-.26, -.32, g), lerp(1.0, 1.45, g), -.1, .8), 1, yaw=-.45, pitch=.05, tilt=.05 * g, brows=1., blink=lt - .8 if u < .7 else (u - .76) * 8)
        dolly(u, (.45, -1.25, 1.45), (-.15, -1.45, 1.35), (.05, 4.0, 1.08), (.02, 4.0, 1.0), 26, (.05, -.05))
        return {}
    return anim
