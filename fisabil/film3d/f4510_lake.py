"""FILM 45, scene 10: a thing on a lake in Canada that nobody can name.

Lines: 0 Z and on a lake among the mountains... the building began! | 1 B what is this, men? a house? a boat? | 2 Z they do not know! nobody told them what they build! | 3 B I am agent zero... and I do not know either! | 4 Z a small model of the ship... it weighs a thousand tons! | 5 B small?! and how many engines does it need to stay cold? | 6 Z one engine... with the power of a horse! | 7 B one horse cools a thousand tons?! | 8 Z as long as its coat is thick!"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lake)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_nobody)), dict(t0=w(3) - .3, f=live(s_zero)),
            dict(t0=w(4) - .3, f=live(s_thousand)), dict(t0=w(5) - .3, f=live(s_engines)), dict(t0=w(6) - .3, f=live(s_one)), dict(t0=w(7) - .3, f=live(s_horse)),
            dict(t0=w(8) - .3, f=live(s_thick))]


def _lake(y=9., trees=34, seed=2):
    dm = K.pbr("i_lak", (.10, .30, .25), .10, bump=.5, bscale=2, coat=1.)
    hb(dm, None, (0, 9, -.05), (14, 13, .05), bevel=0)
    alps(5, (17, 27), 6.)
    r = random.Random(seed)
    for i in range(trees):
        q = r.choice((-1, 1))
        fir((q * r.uniform(2.6, 9), r.uniform(y, y + 6), 0), r.uniform(.8, 1.7))
    sm = K.pbr("i_snw", (.74, .80, .64), .8, sss=.3)
    for i in range(16):
        q = r.choice((-1, 1))
        ball(sm, None, (q * r.uniform(2.4, 7), r.uniform(6, y + 3), -.05), (r.uniform(.5, 1.3), r.uniform(.4, .9), r.uniform(.12, .3)))


def _house(par=None, s=1.):
    """The prototype: a hull of ice in a wooden coat with a roof: a house that is a boat. 3.2 long along x, 1.2 deep."""
    E = K.empty("hou", (0, 0, 0), par)
    E.scale = (s,) * 3
    for i in range(7):
        hb(O.WOOD(i % 3), E, (0, -.60 - .02 * i, .09 + .17 * i), (1.55 + .02 * i, .035, .080), bevel=.012)
        for q in (-1, 1):
            hb(O.WOOD((i + 1) % 3), E, (q * (1.56 + .02 * i), 0, .09 + .17 * i), (.035, .60, .080), bevel=.012)
    hb(PYK(), E, (0, 0, .60), (1.50, .56, .60), bevel=.02)
    for q in (-1, 1):
        o = hb(O.WOOD(0), E, (0, q * .36, 1.50), (1.75, .46, .035), (-q * .55, 0, 0), .01)
    for q in (-1, 1):
        K.mesh("gab", np.array([(q * 1.58, -.62, 1.25), (q * 1.58, .62, 1.25), (q * 1.58, 0, 1.66)]), [(0, 1, 2) if q > 0 else (0, 2, 1)], O.WOOD(2), E)
    for x in (-.9, .9):
        hb(INK(), E, (x, -.725, .80), (.17, .012, .15), bevel=.01)
        hb(CREAM(), E, (x, -.735, .80), (.17, .008, .012), bevel=0)
        hb(CREAM(), E, (x, -.735, .80), (.012, .008, .15), bevel=0)
    hb(S0.TOM(), E, (0, -.72, .42), (.20, .02, .40), bevel=.01)
    return E


def _man(kind, s=.84, col=None):
    """A lumberjack: fur cap, thick scarf."""
    f = D0.sci(kind, s)
    K.tube("scf", [(.17 * math.cos(a), .02 + .16 * math.sin(a), -.27 + .02 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 22)], .05, col or S0.TOM(), f.H)
    return f


def s_lake(S, T):
    """From a bird's height down: a turquoise lake among white peaks; men in fur caps saw it like bread, long blocks slide along a wooden chute; a horse with a scarf pulls one; Ziad stands on a block as on a surf board."""
    P.air("cold45", 1.25)
    _lake()
    H_ = _house(None, .8)
    H_.location, H_.rotation_euler = (1.35, 6.6, 0), (0, 0, -.25)
    ff = [_man("mason"), _man("expert1", .84, MUST()), _man("clerk1", .82, PETR())]
    SW = [K.empty("saw", (0, 0, 0)) for _ in range(2)]
    for o in SW:
        hb(K.pbr("i_slv", (.62, .60, .46), .18, metal=.9), o, (0, 0, -.32), (.05, .005, .46), bevel=0)
        cyl(O.WOOD(1), o, (0, 0, .18), .02, .30, (0, PI / 2, 0))
    BK = [block(None, (0, 0, -9), (.34, .26, .16)) for _ in range(5)]
    for q in (-1, 1):
        K.tube("rai", [(-2.6, 5.0 + .28 * q, .10), (1.4, 5.6 + .28 * q, .12)], .035, O.WOOD(1), None)
    z = D0.ziad()
    keylight(1.1, (0, 3.4, 1.3))

    def anim(t, lt, u):
        for i, o in enumerate(BK):
            f = (.16 * t + i / 5) % 1
            o.location, o.rotation_euler = (lerp(-2.6, 1.3, f), lerp(5.0, 5.6, f), .30), (0, 0, .15)
        for i, (f, p) in enumerate(zip(ff, ((-1.35, 3.9), (.95, 4.1), (2.05, 5.0)))):
            s = math.sin(6 * t + 2 * i)
            f.R.location, f.R.rotation_euler = (*p, 0), (0, 0, (.5, -.4, -.9)[i])
            f.pose(t, look=(0, -.4), wide=.9, brow=-.1, yaw=0, nod=.12 + .05 * s, tilt=0, lean=.12 + .05 * s, talk=0, blink=lt - .8 - .4 * i, a=(.12, -.40, .85 + .10 * s), b=(-.12, -.40, .85 + .10 * s), bob=0)
            if i < 2:
                SW[i].location, SW[i].rotation_euler = (p[0] + (.18, -.15)[i], p[1] - .36, .70 + .09 * s), (0, 0, (.5, -.4)[i])
        x = lerp(-1.3, .35, ease(u))
        BK[0].location, BK[0].rotation_euler = (x, 2.95, .17), (0, 0, .12)
        z.location = (x, 2.95, .33)
        s = math.sin(3 * t)
        zi(T, t, z, (.55, -.12, 1.22 + .08 * s, .2, .9), (-.55, -.12, 1.22 - .08 * s, -.2, .9), 1, yaw=.25, tilt=.07 * s, lean=.03 * s, brows=1., blink=lt - .8)
        dolly(ease(u), (-.2, -1.8, 4.2), (.15, -1.35, 1.55), (.2, 6.2, .3), (.15, 4.2, 1.05), 25, (.06, -.03))
        return {}
    return anim


def s_what(S, T):
    """Burghi with the plan in his claws upside down, then sideways, before the wooden thing: it has a door like a house, a bow like a boat, a roof like a hat; he rings at it; an anchor comes out of the window."""
    P.air("cold45", 1.2)
    _lake(10.5, 26)
    H_ = _house(None, .92)
    H_.location, H_.rotation_euler = (.40, 4.9, 0), (0, 0, -.12)
    AN = K.empty("anc", (0, 0, 0))
    ir = K.pbr("i_irn", (.24, .25, .20), .3, metal=.9)
    cyl(ir, AN, (0, 0, -.18), .022, .36)
    ring(ir, AN, (0, 0, .04), .05, .014, (PI / 2, 0, 0))
    K.tube("anc", [(-.17, 0, -.25), (-.10, 0, -.37), (0, 0, -.40), (.10, 0, -.37), (.17, 0, -.25)], .022, ir, AN, [.4, 1, 1.1, 1, .4])
    CH = [ring(ir, None, (0, 0, -9), .028, .008) for _ in range(12)]
    b, ts = agent()
    PL = K.empty("pln", (0, 0, 0))
    hb(K.pbr("i_blu", (.035, .15, .20), .8), PL, (0, 0, 0), (.30, .004, .21), bevel=0)
    for p in ([(-.22, -.008, -.02), (.22, -.008, -.02), (.16, -.008, -.12), (-.18, -.008, -.12), (-.22, -.008, -.02)], [(-.10, -.008, -.02), (-.10, -.008, .08), (.02, -.008, .14), (.14, -.008, .08), (.14, -.008, -.02)]):
        K.tube("pln", p, .005, CREAM(), PL)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        r = PI * (ease(seg(u, .16, .24)) + .5 * ease(seg(u, .38, .46)) + .5 * ease(seg(u, .56, .64)))
        s = math.sin(2.4 * t)
        bu(T, t, lt, b, -.80, 2.95, .55, look=(.3 + .3 * s, -.3 if u < .66 else .3), wide=1.0 + .4 * seg(u, .7, .8), brow=lerp(-.3, 1., seg(u, .66, .76)), tilt=.5 * math.sin(r) * .4, arms=(1.75, 1.75), blink=lt - 1.)
        ts.put(t, 0)
        PL.location, PL.rotation_euler = (-.52, 2.52, 1.02), (-.35, r, .35)
        d = max(0, u - .68) * 3.2
        zz = max(.42, 1.0 - 1.6 * d * d) + .02 * math.sin(5 * t)
        AN.location = (1.20, 4.02 - .1 * (d > 0), zz) if u > .66 else (0, 0, -9)
        AN.rotation_euler = (0, .25 * math.sin(4 * t), 0)
        for i, o in enumerate(CH):
            h = zz + .06 + .05 * i
            o.location, o.rotation_euler = ((1.20, 4.02, h) if u > .66 and h < .98 else (0, 0, -9)), (PI / 2, 0, PI / 2 * (i % 2))
        dolly(u, (-.45, -1.05, 1.45), (.25, -1.25, 1.40), (-.10, 4.2, 1.02), (.10, 4.2, 1.0), 26, (-.05, .05))
        return {}
    return anim


def s_nobody(S, T):
    """Three builders in a row, hammer, saw, pipe; one after the other shrugs; above each a cloud pops up with what he thinks it is: a barn with a cow, a giant's coffin... no, a giant's bed, a cake with a cherry."""
    P.air("cold45", 1.2)
    _lake(9.5, 30, 5)
    ff = [_man("mason"), _man("expert1", .86, MUST()), _man("clerk1", .84, PETR())]
    fm = K.pbr("i_foa", (.86, .88, .74), .6, sss=.4)
    CL = []
    for i in range(3):
        E = K.empty("cld", (0, 0, 0))
        r = random.Random(i)
        for k in range(12):
            a = k * PI / 6
            ball(fm, E, (.42 * math.cos(a), .16, .25 * math.sin(a)), (.18, .06, .16))
        ball(fm, E, (0, .18, 0), (.46, .05, .28))
        for k in range(3):
            ball(fm, E, (-.02 * k, .1, -.44 - .10 * k), .055 - .013 * k)
        CL.append(E)
    e = CL[0]
    hb(S0.TOM(), e, (-.06, -.02, -.04), (.17, .05, .11), bevel=.005)
    K.mesh("rof", np.array([(-.26, -.08, .07), (.14, -.08, .07), (-.06, -.08, .21), (-.26, .05, .07), (.14, .05, .07), (-.06, .05, .21)]), [(0, 1, 2), (0, 2, 5, 3), (1, 4, 5, 2)], O.WOOD(0), e)
    hb(CREAM(), e, (-.06, -.075, -.08), (.06, .005, .07), bevel=0)
    ball(O.WOOD(2), e, (.24, -.04, -.08), (.075, .05, .05))
    ball(O.WOOD(2), e, (.17, -.06, -.02), .035)
    e = CL[1]
    hb(O.WOOD(1), e, (0, -.02, -.10), (.30, .06, .03), bevel=.01)
    hb(O.WOOD(1), e, (-.30, -.02, -.02), (.02, .07, .14), bevel=.01)
    hb(O.WOOD(1), e, (.30, -.02, -.06), (.02, .07, .10), bevel=.01)
    ball(CREAM(), e, (-.20, -.03, -.03), (.09, .06, .045))
    ball(PETR(), e, (.06, -.03, -.03), (.23, .07, .06))
    e = CL[2]
    for k in range(3):
        cyl((MUST(), CREAM(), S0.TOM())[k], e, (0, -.03, -.13 + .10 * k), .22 - .055 * k, .10, n=40)
    ball(S0.TOM(), e, (0, -.03, .16), .035)
    b, ts = agent()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        for i, f in enumerate(ff):
            k = ease(seg(u, .10 + .24 * i, .20 + .24 * i))
            q = math.sin(PI * seg(u, .10 + .24 * i, .34 + .24 * i))
            x = (-1.05, 0, 1.05)[i]
            f.R.location, f.R.rotation_euler = (x, 3.75, .03 * q), (0, 0, 0)
            f.pose(t, look=(0, .3 * q), wide=1. + .2 * q, brow=.3 + .8 * q, yaw=0, nod=0, tilt=.14 * q * (-1) ** i, lean=0, talk=0, blink=lt - .8 - .4 * i, a=(lerp(.24, .50, q), lerp(-.25, -.26, q), lerp(.88, 1.24, q)), b=(lerp(-.24, -.50, q), lerp(-.25, -.26, q), lerp(.88, 1.24, q)), bob=.01)
            CL[i].location, CL[i].scale = (x * 1.02, 4.0, 2.22 + .02 * math.sin(2 * t + i)), (max(.001, k * (1 + .25 * math.sin(PI * k))) * .92,) * 3
        dolly(u, (-.55, -1.35, 1.55), (.45, -1.35, 1.55), (-.25, 4.0, 1.45), (.25, 4.0, 1.50), 26, (-.03, .03))
        bu(T, t, lt, b, 0, 9, 0, z=-9)
        ts.put(t, 0)
        return {}
    return anim


def s_zero(S, T):
    """Burghi alone behind a fir, breaks the seal of his own secret orders, a letter in a letter in a letter, the last as small as a stamp; he puts his magnifier on it: nothing; a squirrel shows its own card: a zero too... it shrugs."""
    P.air("cold45", 1.2)
    _lake(8., 30, 7)
    for x, y, s in ((-1.7, 4.2, 1.5), (1.7, 4.8, 1.7), (.6, 6., 1.5)):
        fir((x, y, 0), s)
    b, ts = agent()
    EN = []
    for i in range(4):
        E = K.empty("env", (0, 0, 0))
        s = (.36, .25, .16, .085)[i]
        hb((K.pbr("i_ppr", (.42, .26, .11), .85, bump=.6, bscale=18), CREAM())[i % 2], E, (0, 0, 0), (s, .008, s * .68), bevel=.003)
        K.tube("env", [(-s, -.012, s * .66), (0, -.014, -.06 * s), (s, -.012, s * .66)], .004, LEATHER(), E)
        ball(S0.TOM(), E, (0, -.014, -.02 * s), (s * .13, .010, s * .13))
        EN.append(E)
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .15, .018, (PI / 2, 0, 0))
    cyl(O.WOOD(1), MG, (0, 0, -.26), .018, .22)
    SQ = K.empty("sqr", (.98, 3.0, 0))
    fm = K.pbr("i_sqr", (.42, .17, .045), .9, bump=1., bscale=30)
    cyl(O.WOOD(0), SQ, (0, 0, .25), .20, .50, n=30)
    ball(fm, SQ, (0, 0, .66), (.10, .09, .15))
    ball(fm, SQ, (0, -.03, .86), (.085, .085, .08))
    K.tube("sqr", [(.04, .10, .56), (.20, .14, .60), (.27, .15, .76), (.19, .15, .90), (.23, .15, 1.04), (.34, .15, 1.03), (.35, .15, .95)], .072, fm, SQ, [.5, 1., 1.25, 1.25, 1.1, .8, .25])
    ball(CREAM(), SQ, (0, -.030, .65), (.068, .070, .11))
    for q in (-1, 1):
        K.prim("cone", "sqe", fm, SQ, loc=(q * .055, -.02, .965), radius1=.030, radius2=.005, depth=.11, vertices=10)
    ey = Eyes(SQ, (0, -.108, .875), .30)
    AR = [K.empty("sqa", (q * .08, -.05, .72), SQ) for q in (-1, 1)]
    for q, o in zip((-1, 1), AR):
        K.tube("sqa", [(0, 0, 0), (q * .08, -.05, -.02)], .020, fm, o)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        cur = min(3, int(max(0, (u - .10)) / .14))
        q3 = ease(seg(u, .60, .68))
        bu(T, t, lt, b, -.42, 2.95, .20, look=(lerp(.1, .7, seg(u, .80, .86)), lerp(-.35, 0, seg(u, .80, .86))), wide=lerp(.95, 1.35, q3), brow=lerp(0, 1., seg(u, .7, .8)), tilt=.05 * math.sin(3 * t), nod=.12, arms=(1.75, 1.75), blink=lt - 1.)
        ts.put(t, 0)
        for i, E in enumerate(EN):
            f = max(0, u - (.10 + .14 * (i + 1))) * lt / max(u, 1e-6)
            if i > cur:
                E.location = (0, 0, -9)
            elif i < cur and i < 3:
                E.location = (-.30 + .5 * f * (-1) ** i, 2.5, 1.02 + 1.3 * f - 4 * f * f)
                E.rotation_euler = (3 * f, 5 * f, 0)
            else:
                E.location, E.rotation_euler = (-.32, 2.50, 1.02), (-.3, .04 * math.sin(6 * t), .1)
        MG.location = Vector((.4, 2.4, .5)).lerp(Vector((-.32, 2.40, 1.03)), q3) if u > .58 else (0, 0, -9)
        sh = math.sin(PI * seg(u, .82, .99))
        for q, o in zip((-1, 1), AR):
            o.rotation_euler = (0, -q * .8 * sh, 0)
        ey.put(look=(-.5, .0), wide=1.2, blink=lt - 1.7, brow=.4 + .6 * sh)
        SQ.rotation_euler = (0, .06 * sh, .25)
        dolly(u, (-.35, -.85, 1.35), (.25, -.75, 1.38), (-.15, 3.5, 1.12), (.12, 3.5, 1.08), 27, (-.04, .04))
        return {}
    return anim


def s_thousand(S, T):
    """The thing stands on a pair of scales like a parcel in a post office; the hand runs round: past everything, up to the end... the glass jumps out; Ziad opens a brass number for each round: 1000; the ice below cracks politely."""
    P.air("cold45", 1.2)
    _lake(9.5, 30, 4)
    PN = hb(O.BRASS(), None, (-.35, 4.9, .95), (1.55, .75, .05), bevel=.02)
    H_ = _house(None, .82)
    cyl(O.BRASS(), None, (-.35, 4.9, .62), .20, .62, n=50)
    hb(S0.TOM(), None, (-.35, 4.7, .28), (.95, .62, .28), bevel=.05)
    DL = K.empty("dia", (-.35, 4.02, .52))
    cyl(O.BRASS(), DL, (0, .02, 0), .50, .08, (PI / 2, 0, 0), n=80)
    cyl(CREAM(), DL, (0, -.03, 0), .45, .02, (PI / 2, 0, 0), n=80)
    for i in range(20):
        a = i * PI / 10
        hb(INK(), DL, (.40 * math.sin(a), -.045, .40 * math.cos(a)), (.008, .003, .035 if i % 5 == 0 else .018), (0, a, 0), 0)
    ND = K.empty("ndl", (0, -.06, 0), DL)
    hb(S0.TOM(), ND, (0, 0, .15), (.014, .004, .19), bevel=0)
    cyl(INK(), DL, (0, -.065, 0), .035, .02, (PI / 2, 0, 0))
    SPR = K.tube("spr", [(0, 0, 0)] * 30, .010, O.BRASS(), None)
    NB = K.empty("nbr", (0, 0, 0))
    hb(INK(), NB, (0, 0, 0), (.40, .02, .17), bevel=.02)
    U.number("1000", .27, MUST(), NB, (0, -.03, 0), (PI / 2, 0, 0), ext=.006)
    z = D0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .62))
        sg = .05 * k + .012 * math.sin(20 * t) * (1 - seg(u, .6, .8)) * k
        PN.location.z = .98 - sg
        H_.location, H_.rotation_euler = (-.35, 4.9, 1.03 - sg), (0, .01 * math.sin(17 * t) * k, 0)
        ND.rotation_euler = (0, 4 * PI * k * 1.45, 0)
        d = max(0, u - .62) * lt / max(u, 1e-6)
        p = Vector((-.35, 3.93, .52))
        A.pts(SPR, [p + Vector((.05 * math.cos(1.5 * i), -.02 * i * min(1, 6 * d) + .0, .05 * math.sin(1.5 * i) + .004 * i * math.sin(12 * t) * min(1, 6 * d))) for i in range(30)] if d > 0 else [(0, 0, -9 - .001 * i) for i in range(30)])
        q = ease(seg(u, .58, .72))
        z.location = (1.18, 3.55, 0)
        zi(T, t, z, (lerp(.26, .42, q), -.32, lerp(1.0, 1.30, q), .2, .6), (lerp(-.28, -.34, q), -.32, lerp(1.0, 1.30, q), -.2, .6), 1, yaw=lerp(-.45, 0, q), brows=.9, blink=lt - .8)
        NB.location, NB.scale = (1.22, 3.12, lerp(.98, 1.42, q)), (max(.001, q),) * 3
        dolly(u, (-.65, -1.35, 1.35), (.35, -1.35, 1.40), (-.10, 4.2, 1.10), (.18, 4.2, 1.12), 26, (-.05, .04))
        return {}
    return anim


def _motor(par=None, s=1.):
    """A small round motor on feet: petrol green, ribs, brass wheel, a funnel. Returns (E, wheel)."""
    E = K.empty("mot", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = PETR()
    cyl(m, E, (0, 0, .24), .17, .38, (0, PI / 2, 0), n=50)
    for i in range(6):
        ring(m, E, (-.13 + .052 * i, 0, .24), .175, .012, (0, PI / 2, 0))
    hb(INK(), E, (0, 0, .035), (.20, .15, .035), bevel=.01)
    cyl(O.BRASS(), E, (.05, 0, .46), .028, .14)
    W_ = K.empty("mow", (-.23, 0, .24), E)
    ring(O.BRASS(), W_, (0, 0, 0), .13, .022, (0, PI / 2, 0))
    for a in range(3):
        hb(O.BRASS(), W_, (0, 0, 0), (.010, .012, .12), (a * PI / 3, 0, 0), 0)
    return E, W_


def s_engines(S, T):
    """Burghi comes over the ice with a tower of motors on a sledge, eleven, one on the other, swaying, all puffing out of time; he looks round it; the top one waves with its belt; the tower bows to the left..."""
    P.air("cold45", 1.2)
    _lake(9., 30, 9)
    H_ = _house(None, .8)
    H_.location, H_.rotation_euler = (1.5, 7.4, 0), (0, 0, -.2)
    SL = K.empty("sld", (0, 0, 0))
    for q in (-1, 1):
        K.tube("sld", [(-.75, q * .26, .05), (.55, q * .26, .05), (.78, q * .26, .20), (.74, q * .26, .30)], .028, O.WOOD(1), SL)
    hb(O.WOOD(2), SL, (0, 0, .16), (.70, .32, .025), bevel=.01)
    MT = []
    k = 0
    for row, n in enumerate((3, 3, 2, 2, 1)):
        for i in range(n):
            E, W_ = _motor(SL, .92)
            MT.append((E, W_, (i - (n - 1) / 2) * .46, row, k))
            k += 1
    PF = [Puffs(6, (.42, .40, .32), .10) for _ in range(4)]
    b, ts = agent()
    RP = K.tube("rop", [(0, 0, 0)] * 6, .014, LEATHER(), None)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        x = lerp(-1.5, .25, ease(seg(u, 0, .85)))
        SL.location = (x, 3.5, 0)
        w = math.sin(3.2 * t)
        for E, W_, dx, r, i in MT:
            q = r * r * .018 * (w + 2.4 * seg(u, .8, 1))
            E.location = (dx + q, .02 * math.sin(23 * t + i), .19 + .435 * r + .008 * abs(math.sin(25 * t + 2 * i)))
            E.rotation_euler = (0, q * .5, 0)
            W_.rotation_euler = (14 * t + i, 0, 0)
        for j, p in enumerate(PF):
            i = (2, 5, 9, 10)[j]
            e = MT[i][0].location
            p.put(t + .37 * j, (x + e.x + .05, 3.5, e.z + .55), (-.1, 0, .5), .07)
        s = math.sin(9 * t) * (u < .85)
        bu(T, t, lt, b, x + 1.10, 3.05, lerp(.55, -.65, ease(seg(u, .55, .7))), look=(lerp(.3, -.6, seg(u, .55, .7)), lerp(0, .6, seg(u, .55, .7))), wide=1.1, brow=lerp(-.4, .9, seg(u, .55, .7)), tilt=.12 * s * .4 + .10, arms=(1.4, 1.4), blink=lt - 1.)
        ts.put(t, 0)
        h = Vector((x + .85, 2.92, .85))
        A.pts(RP, [h.lerp(Vector((x + .72, 3.4, .25)), i / 5) for i in range(6)])
        dolly(u, (.35, -1.55, 1.25), (-.15, -1.35, 1.55), (-.10, 3.8, 1.12), (.45, 3.8, 1.22), 25, (.05, -.05))
        return {}
    return anim


def s_one(S, T):
    """The hall inside: a single little motor, tok tok tok, on a stool with a cushion; from it a long pipe winds round the white wall, frost flowers grow along it; a bird warms its feet... no, it wears gloves; Ziad pats the motor."""
    P.air("cold45", 1.05)
    hb(O.WOOD(1), None, (0, 4, -.05), (5, 3, .05), bevel=0)
    for i in range(18):
        hb(O.WOOD(i % 3), None, (-3.1 + .37 * i, 6.2, 1.7), (.18, .05, 1.9), bevel=.02)
    for i in range(4):
        for j in range(4):
            block(None, (-.30 + .74 * i, 5.35, .26 + .52 * j), (.365, .35, .255), True, (0, 0, 0), i + 4 * j)
    ir = O.BRASS()
    pts = [(-.62, 3.55, .82), (-.62, 4.7, .82)]
    for j in range(4):
        zz = .40 + .50 * j
        pts += [(-.62, 4.93, zz), (2.2, 4.93, zz), (2.35, 4.93, zz + .25), (2.2, 4.93, zz + .5) if False else (2.2, 4.93, zz + .25), (-.62, 4.93, zz + .25)]
    K.tube("pip", pts, .035, ir, None)
    r = random.Random(4)
    FR = []
    fm = K.pbr("i_frs", (.70, .78, .60), .5, sss=.3, bump=1., bscale=20)
    for i in range(120):
        zz = .40 + .25 * r.randrange(8)
        x = r.uniform(-.6, 2.2)
        o = K.prim("cone", "fro", fm, None, loc=(x, 4.90, zz + r.uniform(-.04, .04)), rot=(PI / 2 + r.uniform(-.7, .7), r.uniform(-.8, .8), 0), radius1=.022, radius2=.002, depth=.12, vertices=6)
        FR.append((o, (x + .6) / 2.8 * .5 + .4 * r.random()))
    ST = K.empty("sto", (-.62, 3.45, 0))
    cyl(O.WOOD(0), ST, (0, 0, .48), .28, .05, n=50)
    ball(S0.TOM(), ST, (0, 0, .53), (.27, .24, .07))
    for a in range(4):
        K.tube("sto", [(.18 * math.cos(1.57 * a + .8), .18 * math.sin(1.57 * a + .8), .47), (.26 * math.cos(1.57 * a + .8), .26 * math.sin(1.57 * a + .8), 0)], .025, O.WOOD(0), ST)
    M_, W_ = _motor(None, 1.)
    ey = Eyes(M_, (.05, -.185, .28), .62)
    PF = Puffs(8, (.62, .62, .50), .08)
    z = D0.ziad()
    keylight(1.15, (0, 2.9, 1.3))
    l = K.light("POINT", (.6, 3.6, 2.9), 60, (1, .74, .38), .2)
    l.visible_glossy = False

    def anim(t, lt, u):
        s = abs(math.sin(9 * t))
        M_.location, M_.scale = (-.62, 3.45, .58 + .02 * s), (1 + .03 * s, 1, 1 - .04 * s)
        W_.rotation_euler = (9 * t, 0, 0)
        ey.put(look=(.5, .3), wide=1.1, blink=lt - 1., brow=.6)
        PF.put(t, (-.57, 3.45, 1.15), (.1, 0, .5), .06)
        for o, q in FR:
            k = ease(seg(u, q, q + .10))
            o.scale = (max(.001, k),) * 3
        z.location = (.18, 3.72, 0)
        p = ease(seg(u, .10, .22))
        g = ease(seg(u, .56, .66))
        zi(T, t, z, (lerp(.24, .34, g), -.30, lerp(1.0, 1.52, g), .1, .8), (lerp(-.26, -.62, p), -.30, lerp(1.0, 1.06 + .03 * s, p), -.2, .4), 1, yaw=lerp(-.45, 0, g), pitch=.10 * (1 - g), brows=.9, blink=lt - .8)
        dolly(u, (-.75, -.75, 1.15), (.35, -1.15, 1.45), (-.45, 3.8, .95), (.25, 4.4, 1.12), 27, (-.05, .05))
        return {}
    return anim


def s_horse(S, T):
    """A horse with a scarf and a fan in its teeth waves cold on the whole ship; stops; looks at Burghi, looks at the ship, looks at us; Burghi compares sizes with his thumb... claw; the horse goes on, faster."""
    P.air("cold45", 1.2)
    _lake(9.5, 30, 3)
    H_ = _house(None, 1.05)
    H_.location, H_.rotation_euler = (1.05, 6.2, 0), (0, 0, -.18)
    HO = K.empty("hor", (-.35, 4.0, 0))
    HO.rotation_euler = (0, 0, .45)
    m = K.pbr("i_hrs", (.25, .115, .045), .7, bump=.5, bscale=20)
    dk = K.pbr("i_hrm", (.055, .032, .016), .9, bump=1., bscale=30)
    ball(m, HO, (.0, 0, 1.02), (.62, .29, .33))
    ball(m, HO, (-.38, 0, 1.06), (.30, .29, .33))
    for x, y in ((-.42, -.15), (-.42, .15), (.40, -.15), (.40, .15)):
        K.tube("hol", [(x, y, .95), (x + .02, y, .50), (x, y, .10)], .085, m, HO, [1.4, .8, .8])
        cyl(INK(), HO, (x, y, .05), .085, .10)
    K.tube("hot", [(-.66, 0, 1.18), (-.84, 0, 1.02), (-.86, 0, .62)], .08, dk, HO, [.7, 1.2, .3])
    NK = K.empty("hon", (.46, 0, 1.18), HO)
    K.tube("hon", [(-.05, 0, -.10), (.12, 0, .22), (.20, 0, .46)], .17, m, NK, [1.4, 1., .8])
    HD = K.empty("hoh", (.22, 0, .52), NK)
    HD.rotation_euler = (0, 0, -1.0)                                                         # turned to us
    ball(m, HD, (0, 0, .02), (.15, .15, .16))
    K.tube("hoh", [(.0, 0, .0), (.25, 0, -.10), (.36, 0, -.14)], .115, m, HD, [1.2, .95, .95])
    ball(K.pbr("i_hr2", (.42, .27, .14), .7), HD, (.38, 0, -.145), (.09, .115, .10))
    for q in (-1, 1):
        ball(INK(), HD, (.45, q * .05, -.12), (.015, .02, .022))
        K.prim("cone", "hoe", m, HD, loc=(-.04, q * .09, .20), radius1=.045, radius2=.006, depth=.17, vertices=14)
    for i in range(8):
        ball(dk, NK, (.02 + .02 * i - .06, 0, .05 + .075 * i), (.07, .055, .08))
    ball(dk, HD, (.06, 0, .17), (.10, .07, .06))
    EY = Eyes(HD, (.10, 0, .08), .85)
    EY.E.rotation_euler = (0, 0, PI / 2) if hasattr(EY, "E") else 0
    K.tube("scf", [(.02 + .22 * math.cos(a) * 1.0, .20 * math.sin(a), .10 - .06 * math.cos(a)) for a in np.linspace(0, 2 * PI, 24)], .06, S0.TOM(), NK)
    FN = K.empty("fan", (.44, 0, -.20), HD)
    cyl(O.WOOD(1), FN, (.18, 0, 0), .014, .36, (0, PI / 2, 0))
    for i in range(9):
        a = -.8 + .2 * i
        hb((MUST(), CREAM())[i % 2], FN, (.36 + .24 * math.cos(a), 0, .24 * math.sin(a)), (.24, .004, .045), (0, -a, 0), 0)
    WD = [K.tube("wnd", [(0, 0, 0)] * 8, .009, CREAM(), None, [.2, .7, 1, 1, 1, 1, .7, .2]) for _ in range(6)]
    b, ts = agent()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        stp = seg(u, .40, .46) * (1 - seg(u, .78, .84))
        sp = 1 - stp
        s = math.sin((8 if u < .5 else 15) * t) * sp
        NK.rotation_euler = (0, .12 * s, .25 * stp)
        HD.rotation_euler = (0, .10 * s, lerp(-.35, lerp(-1.35, -.9, seg(u, .6, .66)), stp))
        FN.rotation_euler = (.0, .35 * s, 0)
        EY.put(look=(lerp(0, (.6 if u < .56 else -.3), stp), 0), wide=lerp(.8, 1.3, stp), blink=lt - 1.1, brow=lerp(-.3, .9, stp))
        for i, o in enumerate(WD):
            f = (1.1 * t + i / 6) % 1
            x0 = lerp(.55, 2.3, f)
            A.pts(o, [(x0 + .07 * j, 4.2 + .5 * f, 1.0 + .17 * i + .05 * math.sin(7 * (x0 + .07 * j) + i)) for j in range(8)] if sp > .5 else [(0, 0, -9 - .01 * j) for j in range(8)])
        bu(T, t, lt, b, 1.10, 3.0, -.35, look=(-.5, .1 + .4 * math.sin(4 * t) * stp), wide=1.3, brow=.9, tilt=.08 * math.sin(2 * t), arms=(1.2, 2.1 + .1 * math.sin(4 * t)), blink=lt - 1.4)
        ts.put(t, 0)
        dolly(u, (.05, -1.65, 1.45), (.25, -1.05, 1.45), (.30, 4.4, 1.12), (.28, 4.2, 1.18), 26, (.05, -.04))
        return {}
    return anim


def s_thick(S, T):
    """The thing is cut open: planks, a thick layer of wood crumbs, then the white heart with a face, warm... cold and content; Ziad does up the last wooden button and pulls the roof over its ears like a night cap."""
    P.air("cold45", 1.2)
    _lake(9.5, 30, 8)
    cu = K.empty("cut", (.35, 4.4, 0))
    gm = K.pbr("i_crb", (.52, .30, .095), .8, bump=1.5, bscale=18, col2=(.70, .46, .18), cscale=12)
    hb(PYK(), cu, (0, .06, .74), (.62, .50, .52), bevel=.03)
    for q in (-1, 1):
        hb(gm, cu, (q * .80, .06, .74), (.18, .50, .66), bevel=.02)
        for i in range(8):
            hb(O.WOOD(i % 3), cu, (q * 1.02, .04, .08 + .17 * i), (.045, .52, .080), bevel=.012)
    hb(gm, cu, (0, .075, .15), (.98, .50, .11), bevel=.02)
    hb(gm, cu, (0, .075, 1.33), (.98, .50, .09), bevel=.02)
    ey = Eyes(cu, (0, -.47, .92), 1.7)
    MO = K.tube("cmo", [(-.16 + .053 * i, -.46, .62 - .05 * (1 - (i / 3 - 1) ** 2)) for i in range(7)], .018, INK(), cu)
    RF = K.empty("rof", (0, 0, 0))
    for q in (-1, 1):
        hb(O.WOOD(0), RF, (q * .60, .02, .22), (.72, .56, .035), (0, q * .42, 0), .01)
    ball(S0.TOM(), RF, (0, -.1, .56), .11)
    BT = [cyl(S0.TOM(), None, (.35 + q * 1.02, 3.84, .40 + .32 * i), .06, .035, (PI / 2, 0, 0)) for q in (-1, 1) for i in range(3)]
    ZZ = [ball(CREAM(), None, (0, 0, -9), .03) for _ in range(3)]
    z = D0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        r = ease(seg(u, .12, .34))
        bo = .05 * math.sin(PI * seg(u, .34, .44))
        RF.location, RF.rotation_euler = (.35, 4.4, lerp(2.5, 1.36, r) + bo), (0, .12 * (1 - r) * math.sin(4 * t), 0)
        c = seg(u, .55, .85)
        ey.put(look=(-.5 * (1 - c), .3 * (1 - c)), wide=lerp(1.1, .45, c), brow=.4, blink=lt - .9 if u < .55 else 9)
        k = ease(seg(u, .40, .52))
        for i, o in enumerate(BT):
            q = 1 if i != 1 else k
            o.scale = (max(.001, q * (1 + .4 * math.sin(PI * q))),) * 3
        for i, o in enumerate(ZZ):
            f = (.6 * t + i / 3) % 1
            o.location, o.scale = ((.75 + .25 * f, 3.8, 1.25 + .5 * f) if u > .72 else (0, 0, -9)), (.5 + f,) * 3
        z.location = (-1.05, 3.45, 0)
        h = lerp(1.45, .74, ease(seg(u, .34, .44)))
        g = ease(seg(u, .60, .70))
        zi(T, t, z, (lerp(.40, .20, g), -.22 - .06 * g, lerp(h, 1.38, g), .2, .5), (-.30, -.19, .98, 1.05, .35), 1, yaw=.5, pitch=.08 * (1 - g), brows=.8, blink=lt - .8)
        dolly(u, (-.45, -1.05, 1.45), (.25, -1.05, 1.35), (.0, 4.0, 1.12), (.10, 4.0, 1.0), 27, (-.05, .04))
        return {}
    return anim
