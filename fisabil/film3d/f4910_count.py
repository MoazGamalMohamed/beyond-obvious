"""FILM 49, scene 10: how many times did they call?

Lines: 0 B caw! caw! what are they saying? | 1 Z perhaps they are counting! | 2 B do birds count?! | 3 Z three crows learned to call by number... one... two... up to four! | 4 B and did they make mistakes? | 5 Z sometimes! they forget one on the way! | 6 B just like me... when I count the biscuits! | 7 Z and now... how many times did they call? | 8 B four times... and I see three! where is their friend?!"""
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
SOURCES = [(3, 3, "NPR"), (5, 5, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ear)), dict(t0=w(1) - .3, f=live(s_beads)), dict(t0=w(2) - .3, f=live(s_school)), dict(t0=w(3) - .3, f=live(s_show)),
            dict(t0=w(4) - .3, f=live(s_judge)), dict(t0=w(5) - .3, f=live(s_steps)), dict(t0=w(6) - .3, f=live(s_biscuits)), dict(t0=w(7) - .3, f=live(s_wires)),
            dict(t0=w(8) - .3, f=live(s_where))]


class Bub:
    """A cloud of speech: k = 0..1 how far it has opened."""

    def __init__(self, m):
        self.E = K.empty("bub", (0, 0, 0))
        for i in range(7):
            a = 2 * PI * i / 7
            ball(m, self.E, (.16 * math.cos(a), 0, .10 * math.sin(a)), (.115, .035, .09))
        ball(m, self.E, (0, 0, 0), (.20, .036, .12))
        ball(m, self.E, (-.20, 0, -.20), (.035, .02, .03))
        ball(m, self.E, (-.25, 0, -.26), (.020, .014, .018))

    def put(self, p, k):
        self.E.location, self.E.scale = p, (max(.001, k),) * 3


def s_ear(S, T):
    """Burghi has a gramophone horn at his ear, larger than himself, and points it at the roof opposite: caw!, the sound comes in as gold rings and shakes him from top to wheel; he tries to answer in their language: they look at each other."""
    P.air("gold49", 1.1)
    hb(O.WOOD(1), None, (-1.4, 4.4, -.06), (1.6, 1.1, .05), bevel=.02)
    for i in range(7):
        cyl(O.WOOD(0), None, (-2.9 + .48 * i, 5.35, .32), .03, .66)
    hb(O.WOOD(0), None, (-1.45, 5.35, .66), (1.55, .05, .03), bevel=.01)
    roofs(9.2, 8, 33, -1.6, 1.5, .5)
    ridge(5.6, 1.7, .30, 0)
    HN = K.empty("hrn", (0, 0, 0))
    V.lathe("hrn", [(.035, 0), (.05, .30), (.11, .60), (.24, .82), (.52, .98), (.50, .98), (.23, .84), (.10, .62), (.04, .30)], BRAS(), HN, n=80)
    RG = [ring(glow("n_rgg", (1, .72, .24), 1.7), None, (0, 0, -9), .3, .012, (0, PI / 2, 0)) for _ in range(5)]
    C_ = [Crow(i, hat=(None, "cap", None)[i]) for i in range(3)]
    b = fug()
    LV = Leaves(24, 61)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t)
        an = seg(u, .44, .50) * (1 - seg(u, .80, .86))
        hit = (int(1.7 * t) % 2 == 0) * (u < .44)
        sh = .03 * math.sin(60 * t) * hit
        bu(T, t, lt, b, -1.30 + sh, 4.45, lerp(.75, .55, an), z=0, look=(.6, .1), wide=1.1 + .4 * hit, brow=lerp(-.2, 1.0, an), tilt=-.10 + sh * 2, nod=-.25 * an * abs(math.sin(5 * t)), arms=(lerp(2.1, 2.6, an), 1.7), blink=lt - 9)
        HN.location = Vector((-1.02 + sh, 4.32, 1.12)).lerp(Vector((-.95, 4.10, .82)), an)
        HN.rotation_euler = (0, lerp(PI / 2 - .12, PI / 2 + .55, an), .0)
        for i, o in enumerate(RG):
            e = (1.7 * t + i / 5) % 1
            o.location = (lerp(1.25, -.05, e), 4.6 - .2 * e, 1.05 + .12 * math.sin(3 * e)) if u < .44 else (0, 0, -9)
            k = lerp(.6, 1.7, e)
            o.scale = (k, k, k)
        for i, c in enumerate(C_):
            x = .62 + .55 * i
            nb = seg(u, .60, .66) * (1 - seg(u, .88, .92))
            c.put(t, (x, 5.55, .335), -.55, 1.1, (-.5 * (1 - nb), -.1), lerp(-.6, .8, nb), .95 * hit * abs(math.sin(9 * t + i)), .4 * hit, -.12 * hit, 0, (.9, -.9, -.8)[i] * nb, .85)
        dolly(u, (-.75, .15, 1.15), (.45, .25, 1.35), (-.35, 4.9, .92), (-.10, 4.9, .95), 24, (.05, -.05))
        return {}
    return anim


def s_beads(S, T):
    """Ziad stands behind an abacus as tall as himself in the grass; at every call from the tree he lets a walnut bead slide: tock, tock, tock; the beads have eyes; the last one slides by itself."""
    P.air("park49", 1.15)
    ground((.20, .18, .060), (.25, .155, .050), amp=.05, seed=63)
    litter(80, 64)
    for i in range(5):
        tree((-6 + 3 * i, 9.4 + (i % 2), 0), 1.6, 181 + i, 1.1, i)
    for x in (-.75, 1.75):
        hb(O.WOOD(1), None, (x, 4.6, .80), (.06, .07, .80), bevel=.02)
    for z_ in (.12, 1.56):
        hb(O.WOOD(1), None, (.5, 4.6, z_), (1.30, .07, .05), bevel=.02)
    BD, EY = [], []
    for j in range(4):
        z_ = 1.33 - .34 * j
        cyl(BRAS(), None, (.5, 4.6, z_), .013, 2.44, (0, PI / 2, 0))
        for i in range(6):
            E = K.empty("bed", (0, 4.6, z_))
            nut(E, (0, 0, 0), 1.9)
            ey = Eyes(E, (0, -.135, .03), .26)
            BD.append((E, j, i))
            EY.append(ey)
    z = ziad((-1.35, 4.85, 0))
    C_ = [Crow(i, hat=(None, "specs", "bow")[i]) for i in range(3)]
    K.tube("bgh", [(3.2, 5.9, 2.5), (1.8, 5.8, 2.22), (.6, 5.8, 2.15), (-.4, 5.9, 2.2)], .06, BARK(), None, [1.5, 1.2, .9, .4])
    LV = Leaves(26, 65)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t)
        n = 5.2 * u
        hx = None
        for (E, j, i), ey in zip(BD, EY):
            k = 5 - i
            nt = (2, 4, 1, 3)[j]
            if j == 1:
                e = ease(seg(n, 5 - i + .05, 5 - i + .45)) if i >= 1 else 0
                if 0 < e < 1:
                    hx = -.55 + .27 * i + .58 * e
            else:
                e = 1 if k < nt else 0
            E.location.x = -.52 + .27 * i + .60 * e
            E.rotation_euler = (0, .1 * math.sin(3 * t + i + j), 0)
            ey.put((.4 * math.sin(1.7 * t + i), .2), .8, blink=t + .7 * i + j, brow=.3)
        for i, c in enumerate(C_):
            c.put(t, (.75 + .55 * i, 5.72, 2.23 + .05 * i), -.2, .95, (-.3, -.4), .2, .95 * (abs((n % 1) - .1) < .14) * ((int(n) + i) % 3 == 0), .3, 0, 0, -.2, .85)
        w = ease(seg(n % 1, .0, .4))
        ls = u > .84
        zi(T, t, z, (lerp(.42, .62, w) if not ls else .32, -.30, .99 if not ls else 1.15, .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.65, pitch=.06 - .25 * (n % 1 < .3), brows=.7 + .5 * ls, blink=lt - 2.1)
        dolly(u, (-.75, .25, 1.35), (.65, .35, 1.45), (-.10, 4.8, 1.12), (.25, 4.8, 1.18), lerp(25, 28, u), (-.04, .04))
        return {}
    return anim


def s_school(S, T):
    """What Burghi imagines: a duck at a cash till, a goose as a tax clerk with a stamp, a hen checks eggs with a slide rule, an owl teacher; all look up at him over their specs: do you have an appointment?"""
    P.air("room49", 1.1)
    room(1, 7.6, 7)
    hb(O.WOOD(1), None, (.35, 4.85, .40), (2.1, .28, .40), bevel=.03)
    hb(LEATHER(), None, (.35, 4.80, .82), (2.18, .36, .03), bevel=.02)

    def bird(x, m, bk, s_, neck, flat):
        E = K.empty("brd", (x, 5.35, .80))
        E.scale = (1.35 * s_,) * 3
        ball(m, E, (0, .05, .12), (.24, .28, .24))
        H_ = K.empty("brh", (0, -.05, .34 + neck), E)
        if neck > .05:
            K.tube("brn", [(0, 0, .2), (0, -.02, .2 + neck * .6), (0, -.05, .34 + neck)], .075, m, E, [1.5, 1, 1])
        ball(m, H_, (0, 0, 0), (.15, .15, .145))
        if flat:
            ball(bk, H_, (0, -.19, -.045), (.075, .10, .022))
        else:
            K.prim("cone", "brb", bk, H_, loc=(0, -.18, -.02), rot=(PI / 2, 0, 0), radius1=.045, radius2=.005, depth=.11, vertices=16)
        ey = Eyes(H_, (0, -.125, .035), .30)
        for q in (-1, 1):
            ring(BRAS(), H_, (q * .055, -.175, .015), .048, .006, (PI / 2, 0, 0))
        return E, H_, ey

    D_ = bird(-1.15, MUST(), S0.TOM(), 1.0, .0, True)
    G_ = bird(-.15, IVOR(), COPP(1), 1.05, .26, True)
    H1 = bird(.85, K.pbr("n_hen", (.40, .16, .06), .8, bump=.5), MUST(), 1.05, .02, False)
    for i in range(3):
        ball(S0.TOM(), H1[1], (0, -.06 + .06 * i, .15), (.022, .04, .045))
    OW = bird(1.85, HTAN(), LEATHER(), 1.15, .0, False)
    for q in (-1, 1):
        K.prim("cone", "owe", HTAN(), OW[1], loc=(q * .10, 0, .14), rot=(0, q * .5, 0), radius1=.04, radius2=.004, depth=.11, vertices=12)
    TL = K.empty("til", (-1.15, 4.75, .85))
    hb(PETR(), TL, (0, 0, .09), (.20, .13, .09), bevel=.02)
    for i in range(8):
        cyl(IVOR(), TL, (-.12 + .08 * (i % 4), -.135, .12 - .05 * (i // 4)), .022, .02, (PI / 2, 0, 0))
    hb(BRAS(), TL, (0, .05, .24), (.12, .02, .06), bevel=.01)
    SM = K.empty("stm", (0, 0, 0))
    cyl(O.WOOD(0), SM, (0, 0, .07), .028, .14)
    cyl(S0.TOM(), SM, (0, 0, 0), .055, .03)
    for i in range(5):
        hb(IVOR(), None, (-.15, 4.68, .86 + .012 * i), (.13, .09, .005), (0, 0, .1 * (-1) ** i), bevel=0)
    EG = [ball(IVOR(), None, (0, 0, 0), (.055, .055, .072)) for _ in range(6)]
    RU = hb(MUST(), None, (.98, 4.60, .90), (.16, .012, .022), bevel=.004)
    b = fug()
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        lk = ease(seg(u, .58, .66))
        for i, (E, H_, ey) in enumerate((D_, G_, H1, OW)):
            x = E.location.x
            yw = max(-.9, min(.9, -.35 * (x + 2.3)))
            H_.rotation_euler = (.35 * (1 - lk) + .18 * lk, 0, yw * lk + .06 * math.sin(2 * t + i))
            ey.put((lerp(.3 * math.sin(3 * t + i), -.5, lk), lerp(-.5, .55, lk)), lerp(.7, .55, lk), blink=t + i, brow=lerp(.0, -.6, lk))
        st = (1 - lk) * abs(math.sin(7 * t))
        SM.location = (-.15, 4.66, .93 + .22 * st)
        for i, o in enumerate(EG):
            o.location = (((.5 + .16 * i + .25 * t * (1 - lk)) % .96) + .42, 4.68, .92)
        RU.rotation_euler = (0, .15 * math.sin(4 * t) * (1 - lk), .1)
        TL.location.z = .85 + .015 * abs(math.sin(9 * t)) * (1 - lk)
        bu(T, t, lt, b, -2.15, 4.35, .55 + .1 * math.sin(2 * t), z=0, look=(.75, .2), wide=1.2 + .4 * lk, brow=.9 + .5 * lk, tilt=.06 * math.sin(4 * t), arms=(1.8, 1.6), blink=lt - 9)
        dolly(u, (.45, .25, 1.55), (-.35, .35, 1.45), (.0, 4.9, 1.02), (-.25, 4.9, 1.05), 24, (.04, -.04))
        return {}
    return anim


def s_show(S, T):
    """A small variety show: a large screen lights up with one acorn: the first crow calls once; two pears: the second twice; three leaves: the third; then four: all; each call comes as a cloud of speech in its own colour; Ziad turns the pages."""
    P.air("dusk49", .95)
    hb(O.WOOD(1), None, (0, 5.3, .12), (3.0, 1.3, .12), bevel=.02)
    for q in (-1, 1):
        for i in range(4):
            cyl(S0.TOM(), None, (q * (2.35 + .22 * i), 4.8 + .08 * (i % 2), 2.0), .14, 3.8)
    hb(BRAS(), None, (.2, 6.3, 2.02), (1.30, .05, .70), bevel=.04)
    SC = K.pbr("n_scr", (.30, .26, .14), .6, emit=(1, .82, .48), es=.25)
    hb(SC, None, (.2, 6.24, 2.02), (1.20, .01, .61), bevel=0)
    SY = []
    for n in range(1, 5):
        E = K.empty("sym", (.2, 6.18, 2.02))
        for i in range(n):
            x = (i - (n - 1) / 2) * .52
            if n == 1:
                ball(SHELL(), E, (x, 0, -.03), (.15, .05, .20))
                ball(LEATHER(), E, (x, -.01, .15), (.17, .055, .09))
            elif n == 2:
                ball(OLIV(), E, (x, 0, -.08), (.16, .05, .16))
                ball(OLIV(), E, (x, 0, .10), (.09, .045, .13))
                K.tube("sym", [(x, 0, .2), (x + .03, 0, .32)], .015, LEATHER(), E)
            elif n == 3:
                ball(COPP(1), E, (x, 0, 0), (.13, .02, .21), (0, .35, 0))
                hb(LEATHER(), E, (x - .03, -.02, -.08), (.008, .004, .20), (0, .35, 0), bevel=0)
            else:
                ball(MUST(), E, (x, 0, 0), (.15, .05, .15))
                for k in range(6):
                    a = PI * k / 3
                    ball(S0.TOM(), E, (x + .17 * math.cos(a), .01, .17 * math.sin(a)), (.07, .03, .07))
        SY.append(E)
    F_ = [Crow(i, hat=("tie", "bow", "specs")[i]) for i in range(3)]
    BB = [Bub((MUST(), S0.TOM(), OLIV(), COPP(3))[i]) for i in range(4)]
    z = ziad((-1.75, 4.9, .24))
    for i in range(3):
        cyl(O.WOOD(0), None, (-.55 + .78 * i, 4.75, .36), .22, .24)
    keylight(1.0, (0, 2.8, 1.6))

    def anim(t, lt, u):
        g = min(3.999, 4 * seg(u, .16, .97)) if u > .16 else -1
        n = int(g) + 1 if g >= 0 else 0
        e = g - int(g) if g >= 0 else 0
        for i, E in enumerate(SY):
            k = ease(seg(e, .0, .12)) if n == i + 1 else 0
            E.scale = (max(.001, k * (1 + .04 * math.sin(6 * t))),) * 3
        cl = int(min(n - .001, seg(e, .22, .92) * n)) if e > .22 and n else -1
        ph = (seg(e, .22, .92) * n) % 1 if cl >= 0 else 0
        for i, c in enumerate(F_):
            me = cl >= 0 and (n == 4 or i == n - 1)
            c.put(t, (-.55 + .78 * i, 4.75, .48), -.10 * (i - 1), 1.15, (0, .1 + .5 * (e < .2)), .3 + .4 * me, 1. * me * (ph < .6), .3 * me, -.12 * me, 0, 0, .9)
        for i, o in enumerate(BB):
            on = 0
            if cl >= i and n:
                on = ease(seg(seg(e, .22, .92) * n - i, 0, .25)) * (1 - seg(e, .94, 1.))
            bx = -.55 + .78 * ((n - 1) if n < 4 else 1)
            o.put((bx + .34, 4.55 + .02 * i, 1.42 + .27 * i), on * .85)
        pt = .5 + .5 * math.sin(2 * PI * g) if g >= 0 else 0
        zi(T, t, z, (.42, -.12, 1.25 + .14 * pt, .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=-.06, brows=.7 + .3 * pt, blink=lt - 2.4)
        dolly(u, (-.55, -.25, 1.45), (.45, .35, 1.55), (-.10, 5, 1.38), (.15, 5, 1.42), lerp(23, 26, u), (.04, -.04))
        return {}
    return anim


def s_judge(S, T):
    """Burghi as a strict examiner behind a desk full of papers; with a tomato pencil he checks: right, right, right, ha!... he lifts the sheet into the light and looks at a crow through the hole he has rubbed; the crow has already eaten the corner."""
    P.air("room49", 1.1)
    room(0, 7.6, 9)
    hb(O.WOOD(1), None, (.0, 4.6, .74), (1.45, .52, .05), bevel=.02)
    hb(O.WOOD(0), None, (.0, 4.55, .35), (1.25, .40, .35), bevel=.02)
    r = random.Random(5)
    for q, n in ((-1.05, 22), (1.12, 13)):
        for i in range(n):
            hb(IVOR(), None, (q + r.uniform(-.02, .02), 4.65, .80 + .022 * i), (.20, .26, .009), (0, 0, r.uniform(-.12, .12)), bevel=0)
    V.lathe("lmp", [(0, 0), (.10, 0), (.02, .05), (.015, .44), (.18, .46), (.08, .66), (0, .66)], OLIV(), None, n=40).location = (.72, 4.85, .79)
    K.light("POINT", (.72, 4.55, 1.18), 14, (1, .78, .42), .06)
    PP = K.empty("ppr", (0, 0, 0))
    # a sheet with a hole: four strips
    for c, s_ in (((0, 0, .17), (.21, .004, .10)), ((0, 0, -.17), (.21, .004, .10)), ((-.14, 0, 0), (.07, .004, .075)), ((.14, 0, 0), (.07, .004, .075))):
        hb(IVOR(), PP, c, s_, bevel=0)
    for j in range(4):
        for i in range(j + 1):
            ball(INK(), PP, (-.15 + .05 * i, -.007, .23 - .035 * j), (.014, .003, .012))
    PC = K.empty("pcl", (0, 0, 0))
    cyl(S0.TOM(), PC, (0, 0, .12), .017, .24)
    K.prim("cone", "pcl", IVOR(), PC, loc=(0, 0, -.02), rot=(PI, 0, 0), radius1=.017, radius2=.002, depth=.05, vertices=12)
    b = fug()
    H_ = bpy.data.objects["b_head"]
    for q in (-1, 1):
        ring(BRAS(), H_, (q * .118, -.300, .235), .095, .010, (PI / 2, 0, 0))
    C_ = Crow(0, hat="tie")
    CR_ = [ball(IVOR(), None, (0, 0, -9), (.02, .004, .014)) for _ in range(7)]
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        up = ease(seg(u, .52, .64))
        w = math.sin(11 * t) * (u < .50)
        rb = u > .34 and u < .50
        bu(T, t, lt, b, -.18, 5.15, .10 + .25 * up, z=.12, look=(.15 * w + .5 * up, lerp(-.7, .0, up)), wide=lerp(.8, 1.2, up), brow=lerp(-.7, -.3, up), tilt=.05 * w, nod=.16 * (1 - up), arms=(lerp(1.7, 2.45, up), 1.8 + .12 * w), blink=lt - 1.6)
        PP.location = Vector((-.10, 4.50, .80)).lerp(Vector((.18, 4.62, 1.40)), up)
        PP.rotation_euler = (lerp(-PI / 2, -.05, up), 0, .1)
        PC.location, PC.rotation_euler = (-.32 + .06 * w, 4.48, .86 + .02 * abs(w) if not rb else .84), (.5, -.5, 0)
        mu = seg(u, .66, .72)
        C_.put(t, (1.05, 4.45, 1.08), -.75, 1.15, (-.6, .0), .3 + .5 * mu, .5 * abs(math.sin(10 * t)) * mu, 0, .18 * abs(math.sin(10 * t)) * mu, 0, -.15, .8)
        for i, o in enumerate(CR_):
            e = (1.4 * t + i / 7) % 1
            o.location = (.88 + .10 * math.sin(3 * i), 4.22, 1.42 - .32 * e) if mu else (0, 0, -9)
            o.rotation_euler = (5 * e, 4 * e, i)
        dolly(u, (-.45, .55, 1.45), (.35, .85, 1.55), (.0, 4.8, 1.18), (.15, 4.8, 1.25), lerp(27, 30, u), (-.03, .03))
        return {}
    return anim


def s_steps(S, T):
    """A crow carries four calls like four golden balls in a wheelbarrow over stepping stones: one, two... at the third jump one ball rolls out, falls into the brook, floats away with a duck face; at the end he counts: three?; Ziad fishes the fourth out with an umbrella."""
    P.air("park49", 1.15)
    for q, y0 in ((-1, 2.6), (1, 7.7)):
        hb(K.pbr("n_grs", (.17, .20, .055), .95, bump=1.2, bscale=14), None, (0, y0 + (1.2 if q > 0 else -.6), -.06), (9, 1.7 if q > 0 else 1.0, .10), bevel=.03)
    n, m = 90, 24
    X, Y = np.meshgrid(np.linspace(-6, 6, n), np.linspace(3.0, 7.4, m))
    WT = K.mesh("brk", np.stack([X, Y, 0 * X - .02], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("n_brk", (.10, .22, .15), .12, coat=1.), None)
    SX = [-1.55, -.85, -.12, .62, 1.35]
    for i, x in enumerate(SX):
        ball(STONE9(), None, (x, 5.0 + .12 * (-1) ** i, .02), (.30, .24, .09))
    for i in range(16):
        q = -1 if i % 2 else 1
        K.tube("red", [(-4 + .55 * i, 7.2 + .1 * q, 0), (-4 + .55 * i + .05 * q, 7.2, .5), (-4 + .55 * i + .12 * q, 7.2, .9)], .014, OLIV(), None)
        ball(LEATHER(), None, (-4 + .55 * i + .10 * q, 7.2, .80), (.028, .028, .10))
    for i in range(5):
        tree((-6 + 3 * i, 10.5, 0), 1.5, 191 + i, 1.1, i)
    C_ = Crow(0, hat="cap")
    BR = K.empty("wbr", (0, 0, 0))
    V.lathe("wbr", [(.10, 0), (.24, .16), (.22, .16), (.09, .02)], S0.TOM(), BR, n=4).location = (0, 0, .12)
    cyl(INK(), BR, (.24, 0, .07), .07, .04, (PI / 2, 0, 0))
    for q in (-1, 1):
        K.tube("wbr", [(.24, q * .06, .08), (-.10, q * .10, .16), (-.38, q * .10, .28)], .012, O.WOOD(1), BR)
    gb = K.pbr("n_gbl", (.92, .60, .14), .15, coat=1., emit=(1, .66, .18), es=.25)
    GB = [ball(gb, None, (0, 0, -9), .085) for _ in range(4)]
    RP = [ring(IVOR(), None, (0, 0, -9), .2, .006) for _ in range(3)]
    z = ziad((2.15, 6.35, .04))
    UM = K.empty("umb", (0, 0, 0))
    cyl(O.WOOD(1), UM, (0, 0, 0), .012, 1.1)
    K.prim("cone", "umb", PETR(), UM, loc=(0, 0, .22), radius1=.02, radius2=.075, depth=.6, vertices=16)
    K.tube("umb", [(0, 0, -.55), (0, 0, -.62), (.05, 0, -.68), (.10, 0, -.63)], .012, O.WOOD(1), UM)
    LV = Leaves(24, 67)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t)
        A.put(WT, np.stack([X, Y, -.02 + .012 * np.sin(5 * X - 4 * t + 2 * Y) + .008 * np.sin(11 * X - 7 * t)], -1).reshape(-1, 3))
        g = 4 * seg(u, .03, .78)
        i = min(3, int(g))
        e = ease(seg(g - i, .25, .95))
        x = lerp(SX[i], SX[i + 1], e)
        h = .30 * math.sin(PI * e)
        yy = 5.0
        rk = .25 * math.sin(PI * e)
        C_.put(t, (x - .28, yy, .10 + h), 1.25, 1.05, (.4, -.2), .3, .5 * (.3 < e < .7), 0, .1, 0, -.2 - .5 * seg(u, .82, .88), .85, .5 * (0 < e < 1))
        BR.location, BR.rotation_euler = (x + .16, yy - .05, .10 + h), (0, -rk, -.15)
        u3 = .03 + .75 * (2.55 / 4)
        for k, o in enumerate(GB):
            p = Vector((x + .10 + .11 * (k % 2), yy - .09 + .10 * (k // 2) - .02, .10 + h + .32 + .02 * abs(math.sin(9 * t + k)) + .06 * (k == 3)))
            if k == 3 and u > u3:
                f = seg(u, u3, u3 + .10)
                w = seg(u, u3 + .10, .90)
                p = Vector((lerp(.45, .50, f), lerp(4.9, 4.35, f), lerp(.75, .04, f) + .25 * math.sin(PI * f))) if f < 1 else Vector((lerp(.50, 1.85, w), lerp(4.35, 4.75, w), .04 + .015 * math.sin(5 * t)))
            o.location = p
        for k, o in enumerate(RP):
            f = seg(u, u3 + .10 + .03 * k, u3 + .24 + .03 * k)
            o.location = (.5, 4.35, .0) if 0 < f < 1 else (0, 0, -9)
            o.scale = (.2 + 2.2 * f,) * 3
        r_ = ease(seg(u, .66, .84))
        hd = Vector((1.92, 6.05, 1.02 + .12 * (1 - r_)))
        tip = Vector((1.95, lerp(5.6, 4.95, r_), lerp(1.7, .12, r_)))
        d = (tip - hd).normalized()
        UM.location, UM.rotation_euler = hd + d * .55, d.to_track_quat("-Z", "Y").to_euler()
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (hd.x - 2.15, hd.y - 6.35, hd.z - .04, -.1, .1), 1, yaw=-.55, pitch=.12, brows=.6 + .4 * r_, blink=lt - 1.9)
        dolly(u, (-.65, .35, 1.25), (.55, .15, 1.45), (-.35, 5.1, .62), (.65, 5.1, .75), lerp(26, 24, u), (.04, -.04))
        return {}
    return anim


def s_biscuits(S, T):
    """A plate with a tower of biscuits; Burghi counts: one, two, (crunch), two, three, (crunch), three...; the tower shrinks, his belly dial climbs; the last one he puts back with a bite in it: three, exactly!"""
    P.air("room49", 1.15)
    room(4, 7.2, 5)
    hb(O.WOOD(1), None, (0, 4.5, .62), (1.7, .52, .05), bevel=.02)
    hb(S0.TOM(), None, (.15, 4.5, .675), (.62, .42, .004), bevel=0)
    V.lathe("plt", [(0, 0), (.24, .01), (.36, .06), (.35, .07), (.23, .025), (0, .02)], IVOR(), None, n=60).location = (.32, 4.35, .68)
    bm = K.pbr("n_bis", (.62, .36, .11), .8, bump=.8, bscale=20)
    ch = K.pbr("n_chp", (.10, .045, .018), .5)
    r = random.Random(8)
    BI = []
    for i in range(9):
        E = K.empty("bis", (0, 0, 0))
        cyl(bm, E, (0, 0, 0), .165, .045, n=40)
        for k in range(8):
            a, R_ = r.uniform(0, 2 * PI), .13 * math.sqrt(r.random())
            ball(ch, E, (R_ * math.cos(a), R_ * math.sin(a), .022), (.020, .020, .014))
        BI.append(E)
    for k in range(4):
        ball(IVOR(), BI[8], (.17 * math.cos(-1.9 + .32 * k), .17 * math.sin(-1.9 + .32 * k), 0), (.045, .045, .04)).scale = (.0001,) * 3
    V.lathe("jar", [(0, 0), (.20, 0), (.23, .12), (.22, .34), (.15, .40), (0, .40)], PETR(), None, n=50).location = (-1.05, 4.65, .67)
    b = fug()
    CB = [ball(bm, None, (0, 0, -9), .014) for _ in range(16)]
    C_ = Crow(1)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        g = 6 * seg(u, .04, .84)
        i, e = int(min(5.999, g)), g - int(min(5.999, g))
        eat = 1 if u < .84 else 0
        for k, E in enumerate(BI):
            if k == 8 - i and eat and i < 6:
                f = ease(seg(e, .15, .50))
                gone = e > .72
                E.location = Vector((.32, 4.35, .72 + .05 * k)).lerp(Vector((.05, 4.42, 1.16)), f) if not gone else (0, 0, -9)
                E.rotation_euler = (1.2 * f, 0, 0)
            elif k > 8 - i or (not eat and k > 2):
                E.location = (0, 0, -9)
            else:
                E.location, E.rotation_euler = (.32 + .012 * math.sin(5 * k), 4.35, .72 + .05 * k), (0, 0, k)
        cr = eat and e > .50
        ch_ = abs(math.sin(16 * t)) * cr
        bk = seg(u, .88, .94)
        bu(T, t, lt, b, .02, 5.0, .0, z=.10, look=(lerp(.45, 0, bk), lerp(-.55, .1, bk)), wide=lerp(.95, .7, bk), brow=lerp(.4, 1.0, bk), tilt=.07 * math.sin(16 * t) * cr, nod=.08 + .05 * ch_, arms=(lerp(1.5, 2.35, ease(seg(e, .15, .5)) * eat * (e < .75)), 1.7 + .3 * math.sin(2 * PI * g) * eat), blink=lt - 9)
        for k, o in enumerate(CB):
            q = (2.2 * t + k / 16) % 1
            o.location = (.02 + .20 * math.sin(2.4 * k) * (1 + q), 4.58, 1.10 - .40 * q) if cr else (0, 0, -9)
        C_.put(t, (-1.05, 4.65, 1.07), .75, .95, (.4, -.1), -.3, 0, 0, .05, 0, .1, .8)
        dolly(u, (.55, .75, 1.45), (-.35, .95, 1.40), (.10, 4.7, 1.08), (.05, 4.7, 1.05), lerp(27, 30, u), (.03, -.03))
        return {}
    return anim


def s_wires(S, T):
    """Dusk; five wires like a stave; three crows sit on them like notes; Ziad below at an open piano of leaves holds a finger at his ear: caw... caw... caw... and one more, from nowhere; each call lights one lantern in the street: four."""
    P.air("dusk49", 1.05)
    T0.cobbles()
    T0.street(9.4, 9, 35, -6.4, 1.55, 1.3, .02, 0)
    for q in (-1, 1):
        cyl(O.WOOD(0), None, (q * 3.1, 6.6, 1.7), .065, 3.6)
        for j in range(5):
            hb(O.WOOD(0), None, (q * 3.1, 6.6, 1.92 + .22 * j), (.16, .04, .02), bevel=.004)
    for j in range(5):
        K.tube("wir", [(x, 6.58, 1.95 + .22 * j - .10 * (1 - (x / 3.1) ** 2)) for x in np.linspace(-3.1, 3.1, 30)], .010, INK(), None)
    F_ = [Crow(i, hat=(None, "specs", "bow")[i]) for i in range(3)]
    PL = [(-.95, 0), (.15, 2), (1.25, 1)]
    LM_ = []
    for i in range(4):
        x = -2.25 + 1.5 * i
        cyl(PETR(), None, (x, 5.6, .62), .025, 1.25)
        m = glow(f"n_ln{i}", (1, .72, .28), .04)
        ball(m, None, (x, 5.6, 1.33), (.10, .10, .13))
        K.prim("cone", "lnc", PETR(), None, loc=(x, 5.6, 1.48), radius1=.12, radius2=.01, depth=.09, vertices=24)
        LM_.append((m, K.light("POINT", (x, 5.3, 1.3), 0, (1, .74, .36), .1)))
    BB = [Bub(MUST()) for _ in range(4)]
    z = ziad((-.35, 4.3, 0))
    b = fug()
    keylight(.85, (0, 2.8, 1.5))

    def anim(t, lt, u):
        s_ = (.30, .44, .58, .76)
        for i, (m, l) in enumerate(LM_):
            on = ease(seg(u, s_[i], s_[i] + .03))
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .04 + 2.2 * on
            l.data.energy = 26 * on
        for i, c in enumerate(F_):
            x, j = PL[i]
            z_ = 1.96 + .22 * j - .10 * (1 - (x / 3.1) ** 2)
            cw = s_[i] < u < s_[i] + .08
            w = u > .76
            c.put(t, (x, 6.56, z_), 0, 1.0, (0, -.3) if not w else (.8 * math.sin(6 * t + i), .1), .1 + .7 * w, 1.0 * cw, .3 * cw, -.15 * cw, 0, .7 * math.sin(3 * t + 2 * i) * w, .85)
        for i, o in enumerate(BB):
            k = ease(seg(u, s_[i], s_[i] + .03)) * (1 - seg(u, s_[i] + .10, s_[i] + .13))
            p = (PL[i][0] + .42, 6.3, 2.72 + .22 * PL[i][1]) if i < 3 else (2.45, 5.2, .62)
            o.put(p, k)
        ls = seg(u, .76, .80)
        zi(T, t, z, (.24, -.12, 1.52, .1, .1), (-.36, -.34, 1.18 + .05 * math.sin(4 * t), -.2, .5), 1, yaw=.25 * math.sin(1.1 * t) + .6 * ls, pitch=-.10, tilt=-.10, brows=.7 + .5 * ls, blink=lt - 1.5)
        bu(T, t, lt, b, .85, 4.55, .2, z=0, look=(.6 * math.sin(2 * t), .7), wide=1.2 + .3 * ls, brow=.9, tilt=.10 * math.sin(3 * t), arms=(1.6, 1.8 + .5 * ls), blink=lt - 2.2)
        dolly(u, (-.65, -.15, 1.15), (.55, .05, 1.35), (-.05, 5.4, 1.58), (.15, 5.4, 1.50), 26, (-.04, .04))
        return {}
    return anim


def s_where(S, T):
    """Burghi counts on his claws: four calls; three beaks...; he looks under a pot, in the letter box, behind the lamp; the camera sinks slowly behind him and shows us first what he does not see: the fourth one sits on the handle bar of his wheel... with a long, serious face and looks to the ground at a small dark feather."""
    P.air("dusk49", 1.05)
    T0.cobbles()
    T0.street(8.4, 9, 37, -6.0, 1.45, 1.0, .02, 0)
    F_ = [Crow(i, hat=(None, "specs", "bow")[i]) for i in range(3)]
    hb(O.WOOD(1), None, (-1.55, 5.7, .30), (.85, .10, .30), bevel=.03)
    C4 = Crow(4)
    PT = K.empty("pot", (.0, 0, 0))
    V.lathe("pot", [(0, .26), (.13, .26), (.18, 0), (.165, 0), (.12, .24), (0, .24)], K.pbr("n_ter", (.46, .17, .065), .8, bump=.3), PT, n=40)
    LB = K.empty("lbx", (1.55, 5.6, 0))
    cyl(O.WOOD(0), LB, (0, 0, .42), .035, .84)
    hb(S0.TOM(), LB, (0, 0, .95), (.17, .20, .13), bevel=.05)
    LL = K.empty("lbl", (0, -.20, .84), LB)
    hb(MUST(), LL, (0, -.008, .11), (.13, .008, .10), bevel=.01)
    FE = K.empty("fea", (.55, 4.05, .02))
    ball(FEAT(0), FE, (0, 0, .012), (.035, .13, .006))
    hb(IVOR(), FE, (0, .0, .019), (.003, .15, .002), bevel=0)
    b = fug()
    LV = Leaves(20, 69)
    keylight(1.0, (0, 2.8, 1.4))

    def anim(t, lt, u):
        LV.put(t, 1, .6)
        for i, c in enumerate(F_):
            x = -2.05 + .50 * i
            c.put(t, (x, 5.65, .60), .5, 1.05, (.4, -.1), .5 - 1.0 * seg(u, .8, .9), 0, 0, .15 * seg(u, .8, .9), 0, .1 * math.sin(2 * t + i), .7)
        a, b_ = ease(seg(u, .20, .28)), ease(seg(u, .44, .54))
        x = lerp(lerp(.15, -.45, a), 1.02, b_)
        lft = math.sin(PI * seg(u, .26, .42))
        PT.location, PT.rotation_euler = (-.72, 4.45, .55 * lft), (0, -.7 * lft, 0)
        op = ease(seg(u, .56, .62))
        LL.rotation_euler = (1.7 * op, 0, 0)
        bu(T, t, lt, b, x, 4.75, .25 if u < .2 else lerp(.5, -.55, b_), z=0, look=(lerp(-.5, .7, b_), lerp(.1, -.6, lft)), wide=1.2, brow=1.0, tilt=.08 * math.sin(4 * t), nod=.15 * lft, arms=(lerp(1.7, 2.1, op), lerp(2.2 + .2 * math.sin(8 * t) if u < .2 else 1.7, 2.0, lft)), blink=lt - 9)
        f = ease(seg(u, .66, .78))
        C4.put(t, (lerp(3.4, .55, f), lerp(5.2, 4.55, f), lerp(2.2, .02, f)), lerp(-1.0, -.1, f), 1.15, (0, -.7), .7, 0, 0, .45 * f, 0, 0, .6, 1 - seg(f, .85, 1.))
        k = ease(seg(u, .62, .98))
        dolly(k, (-.45, .25, 1.45), (.35, 1.35, .85), (-.10, 5, .98), (.42, 4.6, .42), lerp(23, 28, k), (.03, -.03))
        return {}
    return anim
