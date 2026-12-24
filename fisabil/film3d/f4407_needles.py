"""FILM 44, scene 7: fifty needles.

Lines: 0 B where has his voice gone? I hear nothing! | 1 Z he became too quiet for the ear... but he hasn't died! | 2 B and how do we know that he is here? | 3 Z we look at the needles! in every city there is a scale for the air! | 4 B Paris! Berlin! Rome! all the needles jumped! | 5 Z after half a day... and nobody there heard a thing! | 6 B my passenger passed over their heads... and nobody waved! | 7 Z fifty cities wrote down his passing... with a small line! | 8 B and the meter? oh my! I'll be the richest driver!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Nautilus"), (3, 3, "Discover Magazine"), (5, 5, "Nautilus"), (7, 7, "Nautilus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_where)), dict(t0=w(1) - .3, f=live(s_quiet)), dict(t0=w(2) - .3, f=live(s_know)), dict(t0=w(3) - .3, f=live(s_scale)),
            dict(t0=w(4) - .3, f=live(s_three)), dict(t0=w(5) - .3, f=live(s_night)), dict(t0=w(6) - .3, f=live(s_wave)), dict(t0=w(7) - .3, f=live(s_fifty)),
            dict(t0=w(8) - .3, f=live(s_rich))]


def s_where(S, T):
    """Burghi holds a stethoscope to the small Sound, to the seat, to Ziad's head: there it knocks; he shakes the small one next to his ear nail like a box of sweets; no sound; cream question marks from brass wire pop out of his cap."""
    P.air("nit44", 1.25)
    stars(120, 21)
    sea = Sea(SEA44(1))
    tr = Trip(T)
    ST = K.tube("stt", [(0, 0, 0)] * 30, .014, INK(), None)
    CP = K.empty("stc", (0, 0, 0))
    cyl(O.BRASS(), CP, (0, 0, 0), .055, .03, (PI / 2, 0, 0))
    QM = []
    for i in range(3):
        E = K.empty("qmk", (0, 0, 0))
        K.tube("qmk", [(-(.10 * math.cos(a)), 0, .22 + .10 * math.sin(a)) for a in np.linspace(PI, -PI / 3, 18)] + [(.0, 0, .08), (0, 0, .02)], .018, CREAM(), E)
        ball(CREAM(), E, (0, 0, -.05), .026)
        QM.append(E)
    keylight(1.2, (0, 2.9, 1.5))

    def anim(t, lt, u):
        sea.put(t)
        k1, k2 = ease(seg(u, .34, .44)), ease(seg(u, .66, .76))
        sh = seg(u, .74, .78)
        lo = Vector((.02, -.50, .92 + .03 * math.sin(3 * t)))
        tr.put(t, lt, (.0, 3.1, .35), .10, 0, .03 * math.sin(1.2 * t), .22, km=9000, speed=1.6, bm=dict(loc=tuple(lo + Vector((.03 * sh * math.sin(30 * t), 0, .02 * sh * math.cos(30 * t)))), s=.26, look=(-.4, .5), wide=1.05, brow=.9, jaw=.3 * abs(math.sin(5 * t)), amp=.3, tilt=.2 * sh * math.sin(30 * t)),
               b=dict(look=(.6, -.3 + .5 * k1), wide=1.0 + .3 * k2, brow=.6 + .4 * k2, tilt=.16 * (1 - k1) + .06 * math.sin(3 * t), arms=(1.9 + .6 * k1 * (1 - k2), 1.6)), zk=dict(yaw=-.45, brows=.9), zl=(.24, -.24, 1.05, .1, .2))
        a = Vector((-.26, 2.62, 1.42))
        p = Vector((.02, 2.42, 1.33)).lerp(Vector((.26, 2.68, 1.95)), k1).lerp(Vector((.05, 2.44, 1.30)), k2)
        CP.location = p
        A.pts(ST, [a.lerp(p, q) + Vector((0, -.05 * math.sin(PI * q), -.22 * math.sin(PI * q))) for q in np.linspace(0, 1, 30)])
        for i, E in enumerate(QM):
            f = (u - .78 - .05 * i) / .10
            E.location = (-.62 + .26 * i, 2.85, 2.05 + .16 * min(1, max(0, f)) + .03 * math.sin(4 * t + i)) if f > 0 else (0, 0, -9)
            E.rotation_euler = (0, -.25 + .25 * i, 0)
        dolly(u, (.55, -.85, 1.75), (-.25, -.75, 1.65), (.02, 3.0, 1.52), (.0, 3.0, 1.58), 27, (.05, -.05))
        return {}
    return anim


def s_quiet(S, T):
    """A long brass measuring rule through the night: at its top a jet, then a trumpet, a bee, a falling leaf; a red mark: the ear stops here; the small Sound climbs down below the mark, step by step, waves up; there he glows softly on."""
    P.air("nit44", 1.25)
    stars(130, 22)
    sea = Sea(SEA44(1))
    hb(O.WOOD(1), None, (.55, 3.6, 1.60), (.40, .05, 1.75), bevel=.02)
    for i in range(30):
        hb(O.BRASS(), None, (.23, 3.545, .10 + .104 * i), (.10 if i % 5 == 0 else .05, .004, .008), bevel=0)
    hb(glow("t_mrk", (1, .22, .035), 1.5), None, (.55, 3.53, 1.10), (.62, .012, .022), bevel=0)
    E = K.empty("ear", (1.38, 3.5, 1.10))
    fl = K.pbr("t_ear", (.62, .33, .16), .55)
    K.tube("ear", [(.10 * math.cos(a) * (1.25 if math.sin(a) > 0 else .8), 0, .15 * math.sin(a)) for a in np.linspace(-1.7, 3.6, 30)], .035, fl, E)
    K.tube("ear", [(.05 * math.cos(a), 0, .08 * math.sin(a)) for a in np.linspace(-1.2, 2.6, 20)], .022, fl, E)
    JT = K.empty("jt", (.62, 3.45, 2.95))
    V.lathe("jt", [(.0, -.26), (.10, -.18), (.12, 0), (.08, .22), (0, .26)], CREAM(), JT, n=40).rotation_euler = (0, PI / 2, 0)
    for q in (-1, 1):
        K.mesh("jtw", [(-.06, 0, 0), (.10, 0, 0), (-.10, -.04, q * .28), (-.18, -.04, q * .28)], [(0, 1, 2, 3)], S0.TOM(), JT)
    TR = K.empty("trp", (.62, 3.45, 2.30))
    V.lathe("trp", [(.02, -.24), (.025, .05), (.06, .16), (.13, .24), (.125, .24), (.05, .15), (0, .0)], O.BRASS(), TR, n=40).rotation_euler = (0, PI / 2, 0)
    BE = K.empty("bee", (.62, 3.45, 1.72))
    for i, m in enumerate((MUST(), INK(), MUST(), INK())):
        ball(m, BE, (-.06 + .04 * i, 0, 0), (.035, .06 - .010 * abs(i - 1), .06 - .010 * abs(i - 1)))
    WN = [ball(K.pbr("t_bwg", (.80, .76, .56), .2, alpha=.6), BE, (0, q * .02, .07), (.035, .012, .07)) for q in (-1, 1)]
    LF = K.mesh("lef", [(-.10, 0, 0), (0, -.04, .02), (.12, 0, .04), (0, .04, .02)], [(0, 1, 2, 3)], K.pbr("t_lef", (.20, .32, .055), .7), None)
    ST = [hb(O.WOOD(2), None, (-.02 - .20 * (i % 2), 3.50, 1.05 - .17 * i), (.14, .10, .015), bevel=.005) for i in range(6)]
    del ST
    bm = T0.Boom()
    z = T0.ziad()
    hb(MUST(), None, (-1.35, 3.0, -.02), (.75, .55, .06), bevel=.04)
    keylight(1.2, (0, 2.8, 1.5))

    def anim(t, lt, u):
        sea.put(t)
        JT.rotation_euler = (.1 * math.sin(3 * t), .06 * math.sin(5 * t), 0)
        TR.rotation_euler = (0, .12 * math.sin(7 * t), 0)
        BE.location = (.62 + .06 * math.sin(5 * t), 3.45, 1.72 + .04 * math.sin(7 * t))
        for q, o in zip((-1, 1), WN):
            o.rotation_euler = (q * (.5 + .5 * math.sin(60 * t)), 0, 0)
        LF.location = (.62 + .10 * math.sin(2 * t), 3.45, 1.32 + .05 * math.sin(3 * t))
        LF.rotation_euler = (0, .6 * math.sin(2 * t), t)
        f = 5 * ease(seg(u, .05, .72))
        i = int(min(4, f))
        g = f - i
        x = lerp(-.02 - .20 * (i % 2), -.02 - .20 * ((i + 1) % 2), g)
        zz = 1.07 - .17 * f + .10 * math.sin(PI * g) * (f < 5)
        s_ = lerp(.26, .15, u)
        wv = seg(u, .74, .80)
        bm.put(t, (x, 3.42, zz), s_, -.2, look=(.2, .7 * wv), wide=1., brow=.8, jaw=.2 * wv, amp=.3, arms=(.3 + 1.4 * wv + .3 * wv * math.sin(9 * t), .2), blink=lt - 1.2)
        z.location = (-1.35, 3.0, .04)
        zi(T, t, z, (.46, -.22, lerp(1.62, 1.02, u), .1, .1), (-.24, -.28, 1.02, -.1, .1), 1, yaw=.55, pitch=lerp(-.10, .20, u), brows=.8, blink=lt - .8)
        dolly(u, (-.55, -1.1, 1.75), (.25, -.85, 1.30), (-.20, 3.3, 1.52), (-.15, 3.3, 1.12), 27, (-.05, .05))
        return {}
    return anim


def s_know(S, T):
    """The small Sound plays hide and seek: he has put on Burghi's cap and pretends to be a lamp; Burghi searches with a magnifying glass, looks into the bonnet, under the seat, straight past him; the cap gives him away: it hops."""
    P.air("nit44", 1.25)
    stars(120, 23)
    sea = Sea(SEA44(1))
    hb(MUST(), None, (0, 3.3, -.02), (3.2, 1.3, .06), bevel=.04)
    tx = Taxi(1.)
    b = T0.burghi(cap=False)
    bm = T0.Boom("hid", False)
    CP = K.empty("cpx", (0, 0, 0))
    V.lathe("cpx", [(.24, 0), (.26, .05), (.30, .13), (.26, .20), (0, .22)], PETR(), CP, n=60)
    ring(O.BRASS(), CP, (0, 0, .04), .255, .018)
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .17, .018, (PI / 2, 0, 0))
    g = cyl(K.pbr("t_gls", (.80, .82, .62), .02, coat=1., alpha=.10), MG, (0, 0, 0), .165, .01, (PI / 2, 0, 0))
    g.visible_shadow = False
    cyl(O.WOOD(1), MG, (0, 0, -.32), .022, .30)
    cyl(INK(), None, (1.55, 3.0, .55), .03, 1.1)
    keylight(1.25, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        tx.put(t, (-.05, 3.7, .30), 1.05, 0, 0, .02, spin=1, km=9200, puff=False, speed=0)
        x = lerp(-1.5, .75, ease(seg(u, .05, .62)))
        hp = max(0, math.sin(8 * t)) ** 3
        fd = seg(u, .74, .80)
        bm.put(t, (1.55, 3.0, 1.10 + .05 * hp), .26, -.2, look=(-.6, .1), wide=.9 + .3 * fd, brow=.6, jaw=.10 + .3 * fd, amp=.4, blink=9)
        CP.location = (1.55, 3.0, 1.10 + .43 + .12 * hp + .3 * fd * abs(math.sin(6 * t)))
        CP.rotation_euler = (0, .10 * math.sin(8 * t), 0)
        CP.scale = (.9,) * 3
        bu(T, t, lt, b, x, 2.65, .7, z=.03 * abs(math.sin(6 * lt)), look=(.6 * math.sin(2.6 * lt) * (1 - fd) + .7 * fd, .1), wide=1.0 + .4 * fd, brow=.2 + .8 * fd, tilt=.12 * math.sin(1.7 * t), arms=(2.0, 1.5), blink=lt - 1.)
        MG.location = (x + .34, 2.22, 1.36 + .03 * math.sin(3 * t))
        MG.rotation_euler = (0, .2, .1)
        dolly(u, (-.95, -1.2, 1.35), (.65, -1.05, 1.45), (-.45, 3.0, 1.05), (.45, 3.0, 1.12), 26, (.05, -.05))
        return {}
    return anim


def s_scale(S, T):
    """Ziad opens a tall wooden cupboard: behind each of its doors sits a small scale for the air: a glass box, a needle, a drum; clicking softly; he blows gently against one: its needle lifts; the needle of the neighbour turns its head in astonishment."""
    P.air("town44", 1.05)
    cobbles((14, 9), 4)
    for x in np.linspace(-6.4, 6.4, 33):
        hb(PETR(), None, (x, 6.0, 2.), (.195, .05, 2.4), bevel=.012)
    hb(O.WOOD(1), None, (.75, 4.0, 1.28), (1.32, .30, 1.28), bevel=.03)
    ND, DR = [], []
    for j in range(2):
        for i in range(3):
            x, zz = -.08 + .83 * i, .20 + 1.18 * j
            hb(K.pbr("t_cbd", (.045, .025, .014), .8), None, (x, 3.69, zz + .50), (.37, .02, .52), bevel=.01)
            ND.append(Needle((x + .0, 3.50, zz), .80, 0))
            D_ = K.empty("dor", (x - .38, 3.66, zz + .50))
            hb(O.WOOD(2), D_, (.38, -.015, 0), (.38, .018, .54), bevel=.01)
            ring(O.BRASS(), D_, (.66, -.045, 0), .035, .010, (PI / 2, 0, 0))
            DR.append((D_, j * 3 + i))
            LM = K.light("POINT", (x, 3.35, zz + .95), 7, (1, .72, .38), .06)
            LM.visible_glossy = False
    z = T0.ziad()
    keylight(1.15, (0, 3.0, 1.4))

    def anim(t, lt, u):
        for D_, i in DR:
            D_.rotation_euler = (0, 0, -2.45 * ease(seg(u, .06 + .05 * i, .22 + .05 * i)))
        q = .66
        d = max(0, u - q) * lt / max(u, 1e-6)
        for i, N_ in enumerate(ND):
            tj = t - d
            def fn(s, i=i):
                e = t - s - tj
                return (.9 if i == 3 else .25) * math.exp(-1.3 * e) * math.sin(9 * e) if e > (0 if i == 3 else .5) and d > 0 else .05 * math.sin(2.1 * (t - s) + i)
            N_.put(t, fn, .30)
        z.location = (-1.28, 3.05, 0)
        bl = seg(u, q - .10, q - .04)
        zi(T, t, z, (lerp(.44, .22, bl), -.30, lerp(1.45, 1.35, bl), .2, .8 - .3 * bl), (-.24, -.28, 1.04, -.1, .1), 1, yaw=.75, pitch=-.12, lean=.10 * bl, brows=.7 + .3 * bl, blink=lt - .8)
        dolly(u, (-1.05, -1.3, 1.45), (.35, -.85, 1.60), (.05, 3.6, 1.25), (.12, 3.6, 1.35), 26, (-.05, .05))
        return {}
    return anim


def s_three(S, T):
    """Three balconies in the air, three cities as little models of paper on their rails: an arch with cafe awnings, a gate with six columns, a round arena; on each a needle that jumps with a bang, so that the pen flies off; the taxi races by below."""
    P.air("nit44", 1.25)
    stars(150, 24)
    NN, EE = [], []
    st = CANV()
    for k, (x, y, zz) in enumerate(((-1.75, 4.6, .95), (.05, 5.0, 1.45), (1.85, 4.6, .95))):
        E = K.empty("blc", (x, y, zz))
        hb((S0.TOM(), PETR(), MUST())[k], E, (0, 0, -.05), (.80, .55, .06), bevel=.03)
        V.lathe("cns", [(.0, -.62), (.12, -.55), (.45, -.12), (.55, -.10)], (S0.TOM(), PETR(), MUST())[k], E, n=50)
        if k == 0:                                                                        # an arch
            for q in (-1, 1):
                hb(st, E, (-.42 + q * .19, .20, .32), (.10, .12, .32), bevel=.01)
            hb(st, E, (-.42, .20, .74), (.32, .13, .12), bevel=.01)
            K.tube("arc", [(-.42 + .12 * math.cos(a), .07, .52 + .12 * math.sin(a)) for a in np.linspace(0, PI, 16)], .02, O.BRASS(), E)
            for i in range(4):
                hb((S0.TOM(), CREAM())[i % 2], E, (-.70 + .09 * i, -.18, .30), (.045, .12, .012), (.5, 0, 0), 0)
        elif k == 1:                                                                      # a gate
            for i in range(6):
                cyl(st, E, (-.72 + .12 * i, .20, .28), .028, .56)
            hb(st, E, (-.42, .20, .60), (.40, .12, .05), bevel=.008)
            hb(st, E, (-.42, .20, .70), (.26, .10, .05), bevel=.008)
            for i in range(4):
                ball(O.BRASS(), E, (-.54 + .08 * i, .14, .82), (.030, .05, .06))
        else:                                                                             # an arena
            for j in range(3):
                for i in range(16):
                    a = i * PI / 8
                    if j == 2 and 2 < i < 8:
                        continue
                    hb(st, E, (-.36 + .32 * math.cos(a), .16 + .22 * math.sin(a), .10 + .17 * j), (.030, .030, .085), (0, 0, a), .004)
                ring(st, E, (-.36, .16, .18 + .17 * j), .32, .022).scale = (1, .69, 1)
        N_ = Needle((x + .36, y - .12, zz + .01), .85)
        NN.append((N_, .18 + .20 * k))
        EE.append(E)
    PE = [cyl(O.BRASS(), None, (0, 0, -9), .012, .26) for _ in range(3)]
    tr = Trip(T)
    keylight(1.2, (0, 3.6, 1.5))

    def anim(t, lt, u):
        for k, (N_, q) in enumerate(NN):
            d = (u - q) * lt / max(u, 1e-6)
            tj = t - d
            N_.put(t, lambda s, tj=tj: 1.15 * math.exp(-1.0 * (t - s - tj)) * math.sin(9 * (t - s - tj)) if t - s > tj else .02, .5)
            x, y, zz = EE[k].location
            PE[k].location = (x + .36 + .5 * d, y - .5 - 1.2 * d, zz + .6 + 1.9 * d - 2.4 * d * d) if 0 < d < 2 else (0, 0, -9)
            PE[k].rotation_euler = (7 * d, 5 * d, 0)
            EE[k].rotation_euler = (0, .03 * math.sin(30 * t) * math.exp(-3 * d) * (d > 0), 0)
        x = lerp(-3.4, 3.1, seg(u, .02, .98))
        tr.put(t, lt, (x, 3.2, -.30 + .08 * math.sin(2.5 * t)), .80, 0, -.10, .35, km=11000 + int(120 * lt), speed=3., bm=dict(loc=(.02, -.50, .95), s=.24, look=(0, .7), wide=1.1, brow=.7, jaw=.2, amp=.4),
               b=dict(look=(.2, .8), wide=1.35, brow=1., arms=(2.6, 1.6 + .5 * math.sin(6 * t))), zl=(.44, -.20, 1.5, .2, .8), zk=dict(yaw=.3, pitch=-.2, brows=1.))
        dolly(u, (-.55, -2.1, 1.55), (.45, -2.0, 1.65), (-.05, 4.2, 1.35), (.10, 4.2, 1.40), 24, (-.05, .05))
        return {}
    return anim


def s_night(S, T):
    """A street asleep: over the roofs the ring of the Sound passes, only a shimmer; behind the windows they snore; a night watchman with a lantern stops, looks at his watch, scratches himself behind his ear, walks on; only the weather cock turns once round itself."""
    P.air("nit44", 1.2)
    stars(140, 25)
    cobbles((14, 11), 5)
    street(6.2, 9, 12, -6.6, 1.55, lit=.45)
    WC = K.empty("wck", (.62, 5.6, 3.35))
    cyl(O.BRASS(), None, (.62, 5.6, 3.05), .015, .7)
    hb(O.BRASS(), WC, (0, 0, 0), (.24, .008, .012), bevel=0)
    ball(MUST(), WC, (0, 0, .10), (.12, .03, .08))
    ball(MUST(), WC, (.10, 0, .20), (.05, .025, .05))
    K.mesh("wtl", [(-.08, 0, .10), (-.26, 0, .28), (-.24, 0, .10), (-.18, 0, .03)], [(0, 1, 2, 3)], S0.TOM(), WC)
    ZZ = [U.number("Z", .24, CREAM(), None, (0, 0, -9), (PI / 2, 0, 0), .02) for _ in range(6)]
    f = Z.folk("officer", (0, 0, 0), 0, 1.)
    LN = K.empty("lan", (0, 0, 0))
    ring(INK(), LN, (0, 0, .15), .05, .008, (PI / 2, 0, 0))
    for zz in (-.10, .10):
        cyl(INK(), LN, (0, 0, zz), .075, .02)
    cyl(glow("t_lan", (1, .66, .24), 3.), LN, (0, 0, 0), .055, .18)
    LL = K.light("POINT", (0, 0, 0), 26, (1, .70, .36), .06)
    LL.visible_glossy = False
    WM = K.pbr("t_wvs", (1, .84, .52), .5, alpha=.16, emit=(1, .72, .34), es=.35)
    RG = [ring(WM, None, (0, 0, -9), 1., .020) for _ in range(3)]
    keylight(1.0, (0, 3.0, 1.5))

    def anim(t, lt, u):
        q = .40
        d = max(0, u - q) * lt / max(u, 1e-6)
        for i, o in enumerate(RG):
            r_ = 1 + 5.5 * d - .8 * i
            o.location = (-6.5, 7.6, 2.6) if d > 0 and r_ > .1 else (0, 0, -9)
            o.scale = (max(.01, r_ * 1.4),) * 3
            o.rotation_euler = (PI / 2 - .25, 0, 0)
        WC.rotation_euler = (0, 0, .3 + 2 * PI * ease(min(1, max(0, d - .35) / .9)))
        for i, o in enumerate(ZZ):
            g = (.30 * t + i / 6) % 1
            o.location = (-2.6 + 1.05 * i + .12 * math.sin(6 * g), 5.0, 1.6 + 1.1 * g)
            o.scale = (.4 + .8 * g,) * 3
        st = seg(u, .46, .52) * (1 - seg(u, .84, .88))
        x = -1.35 + 1.6 * ease(seg(u, 0, .46)) + .7 * seg(u, .88, 1.)
        k = math.sin(6 * lt) * (1 - st)
        f.R.location = (x, 3.2, .02 * abs(k))
        f.R.rotation_euler = (0, 0, .9 * (1 - st))
        f.pose(t, look=(.2 - .2 * st, .8 * st), wide=.75 + .3 * st, brow=.7 * st, yaw=.1 * math.sin(3 * t) * st, nod=-.10 * st, tilt=.12 * st, lean=.0, talk=0, blink=lt - 1.3, a=(.46, -.36, 1.02), b=(lerp(-.30, -.27, st), lerp(-.2, -.05, st), lerp(.72, 1.30 + .02 * math.sin(20 * t), st)), bob=.01)
        c_, s_ = math.cos(.9 * (1 - st)), math.sin(.9 * (1 - st))
        LN.location = (x + .46 * c_ + .36 * s_, 3.2 + .46 * s_ - .36 * c_, .80)
        LN.rotation_euler = (.12 * math.sin(6 * lt), .1 * math.sin(5 * lt), 0)
        LL.location = LN.location + Vector((0, -.12, 0))
        dolly(u, (-.65, -1.6, 1.25), (.35, -1.4, 1.35), (-.15, 4., 1.45), (.10, 4., 1.55), 23, (-.05, .05))
        return {}
    return anim


def s_wave(S, T):
    """From below: the taxi crosses the moon; Burghi leans out with a banner cloth and waves with both arms at the sleeping roofs; the small Sound waves with a handkerchief; nobody; only a cat on a chimney lifts one paw."""
    P.air("nit44", 1.3)
    stars(170, 26)
    cyl(glow("t_mon", (1, .84, .50), 1.0), None, (.35, 26, 6.6), 3.4, .1, (PI / 2, 0, 0), n=100)
    for i in range(8):
        house((-4.6 + 1.3 * i, 7.0 + .5 * (i % 2), -1.45), 1.5, i, 0, lit=.4)
    cyl(S0.TOM(), None, (-1.35, 4.2, .20), .22, 1.3)
    ring(O.BRASS(), None, (-1.35, 4.2, .84), .22, .03)
    fm = K.pbr("t_cat", (.30, .15, .05), .95)
    CT = K.empty("cat", (-1.35, 4.2, .86))
    ball(fm, CT, (0, 0, .17), (.14, .12, .19))
    HD = K.empty("chd", (0, -.05, .40), CT)
    ball(fm, HD, (0, 0, 0), .115)
    for q in (-1, 1):
        K.prim("cone", "ear", fm, HD, loc=(q * .06, 0, .115), radius1=.04, radius2=.002, depth=.09, vertices=16)
        ball(CREAM(), HD, (q * .042, -.095, .015), .030)
        ball(INK(), HD, (q * .042, -.120, .018), .014)
    PW = K.tube("paw", [(0, 0, 0)] * 6, .034, fm, CT)
    TL = K.tube("tal", [(0, 0, 0)] * 10, .030, fm, CT)
    n, m = 30, 8
    a, d = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m))
    BN = K.mesh("ban", np.zeros((n * m, 3)), OK.grid(n, m), S0.TOM(), None)
    BN.modifiers.new("s", "SOLIDIFY").thickness = .006
    tr = Trip(T)
    keylight(1.2, (0, 3.4, 1.8))

    def anim(t, lt, u):
        x = lerp(.75, .25, u)
        zz = 1.35 + .08 * math.sin(1.6 * t)
        w = math.sin(9 * t)
        tr.put(t, lt, (x, 4.0, zz), -.55 + .2 * u, 0, .10, .32, km=11900 + int(60 * lt), speed=2., bm=dict(loc=(.0, -.52, .92), s=.26, look=(-.4, -.6), wide=1.1, brow=.8, jaw=.3, amp=.4, arms=(1.4 + .4 * w, .4)),
               b=dict(look=(-.4, -.7), wide=1.2, brow=.8, tilt=.10 * w, arms=(2.6 + .35 * w, 2.6 - .35 * w)), zk=dict(yaw=-.4, pitch=.15, brows=.8), zl=(.42, -.20, 1.45 + .06 * w, .3 * w, .9))
        px, pz = x - .95, zz + 1.35 + .08 * w
        A.put(BN, np.stack([px - 1.0 * a, 3.6 + .10 * np.sin(8 * a - 9 * t) * a, pz + .17 * d + .10 * np.sin(6 * a - 8 * t) * a], -1).reshape(-1, 3))
        k = ease(seg(u, .55, .68))
        A.pts(PW, [(.08 + .10 * q * (1 - k * .3), -.08 - .06 * q, .24 + lerp(-.16, .26 + .05 * math.sin(8 * t), k) * q) for q in np.linspace(0, 1, 6)])
        A.pts(TL, [(-.10 - .22 * q, .02, .06 - .5 * q + .06 * math.sin(3 * t + 5 * q)) for q in np.linspace(0, 1, 10)])
        HD.rotation_euler = (-.35, .1 * math.sin(2 * t), .4)
        dolly(u, (-.95, -1.3, .75), (-.25, -1.5, .65), (-.20, 4.0, 1.62), (-.10, 4.0, 1.68), 24, (-.06, .06))
        return {}
    return anim


def s_fifty(S, T):
    """The round Earth with fifty brass needles like a hedgehog; the glowing ring of the Sound runs over her, and wherever it passes, a needle jumps and gives off a little paper flag; Ziad stands beside it and turns the globe with one finger."""
    P.air("spc44", 1.25)
    stars(230, 27)
    ea = Earth(1.12, (.62, 3.7, 1.32))
    r = random.Random(4)
    ND = []
    while len(ND) < 50:
        a, b, c, d = LN[r.randrange(len(LN))]
        lo, la = a + c * r.uniform(-.8, .8), b + d * r.uniform(-.8, .8)
        if any(math.hypot(lo - q[0], la - q[1]) < .13 for q in ND):
            continue
        E = K.empty("nde", ea.on(lo, la, .02), ea.E)
        E.rotation_euler = ea.on(lo, la).to_track_quat("Z", "Y").to_euler()
        cyl(O.BRASS(), E, (0, 0, .05), .008, .10)
        ball(O.BRASS(), E, (0, 0, .10), .016)
        F_ = K.mesh("nfl", [(0, 0, .10), (.09, 0, .075), (0, 0, .045)], [(0, 1, 2)], CREAM(), E)
        ND.append((lo, la, E, F_))
    hp = [ea.hoop(w=w) for w in (.016, .009)]
    V.lathe("std", [(0, 0), (.42, 0), (.42, .05), (.10, .14), (.07, .20), (0, .20)], O.BRASS(), None, n=60).location = (.62, 3.7, .0)
    z = T0.ziad()
    home = ea.on(*T0.HOME).normalized()
    keylight(1.3, (0, 2.9, 1.4))

    def anim(t, lt, u):
        ea.E.rotation_euler = (.25, .12, lerp(-1.9, .35, ease(u)))
        g = seg(u, .08, .92)
        an = PI * g
        for i, h in enumerate(hp):
            ea.lay(h, max(.02, an - .07 * i))
        for lo, la, E, F_ in ND:
            q = math.acos(max(-1, min(1, ea.on(lo, la).normalized().dot(home))))
            e = an - q
            k = math.exp(-((e - .05) / .10) ** 2)
            E.scale = (1 + .2 * k, 1 + .2 * k, 1 + 1.3 * k)
            F_.scale = (seg(e, 0, .10) + .0001,) * 3
        z.location = (-1.25, 3.05, 0)
        zi(T, t, z, (.58, -.12, 1.30 + .02 * math.sin(3 * t), .1, .05), (-.24, -.28, 1.04, -.1, .1), 1, yaw=.6, brows=.8, blink=lt - .8, lean=.04)
        dolly(u, (-.75, -1.1, 1.35), (.45, -.85, 1.55), (-.12, 3.4, 1.22), (.0, 3.4, 1.28), 27, (-.05, .05))
        return {}
    return anim


LN = [(-1.75, .85, .55, .42), (-1.45, .55, .35, .30), (-1.05, -.25, .36, .55), (.25, .15, .45, .60), (.35, .95, .50, .30), (1.35, .85, .85, .45), (1.75, .45, .42, .30), (2.35, -.42, .36, .24)]


def s_rich(S, T):
    """Close on the meter: its numbers whirl, smoke, springs, coins in the shape of gears pour out; Burghi bathes in gears, throws them up; the small Sound turns his empty suitcase over: only a button falls out."""
    P.air("nit44", 1.3)
    stars(110, 28)
    sea = Sea(SEA44(1))
    tr = Trip(T)
    r = random.Random(7)

    def gear(par, s_):
        E = K.empty("ger", (0, 0, -9), par)
        cyl(O.BRASS(), E, (0, 0, 0), .8 * s_, .25 * s_, n=24)
        for k in range(8):
            hb(O.BRASS(), E, (.9 * s_ * math.cos(k * PI / 4), .9 * s_ * math.sin(k * PI / 4), 0), (.17 * s_, .14 * s_, .12 * s_), (0, 0, k * PI / 4), 0)
        cyl(INK(), E, (0, 0, 0), .25 * s_, .27 * s_, n=16)
        return E
    GR_ = [(gear(None, r.uniform(.045, .075)), r.uniform(-.9, .9), r.uniform(.5, 1.7), r.uniform(1.6, 3.3), r.random()) for _ in range(46)]
    PIL = [(gear(tr.x.E, r.uniform(.05, .08)), r.uniform(-.55, .55), r.uniform(-.45, .15), r.random()) for _ in range(44)]
    BT = cyl(S0.TOM(), None, (0, 0, -9), .05, .015)
    keylight(1.3, (0, 2.8, 1.5))

    def anim(t, lt, u):
        sea.put(t)
        v = 12000 + int(500 * lt + 1300 * lt * lt)
        sh = .008 * math.sin(70 * t)
        th = math.sin(6 * t)
        tr.put(t, lt, (sh, 3.0, .35 + .04 * math.sin(2 * t)), .10, 0, .03 * math.sin(1.4 * t), .20, km=min(99999, v), speed=1.2, bm=dict(loc=(.02, -.66, 1.00), s=.25, look=(.1, -.6), wide=.95, brow=.9, jaw=.1, amp=.3, arms=(1.0, .9 + .2 * math.sin(9 * t)), tilt=.08 * math.sin(3 * t)),
               b=dict(look=(.3 * th, .4), wide=1.3, brow=1., tilt=.12 * math.sin(3 * t), arms=(2.3 + .45 * th, 2.3 - .45 * th)), zk=dict(yaw=-.5, brows=.9, tilt=.06), zl=(.10, -.22, 1.28, .2, .9))
        for o, x, vy, vz, p in GR_:
            f = (.75 * lt + p) % 1.25 if lt > .3 * p else 0
            o.location = (.05 + x * f, 2.30 - .55 * vy * f, 1.22 + vz * f - 2.6 * f * f) if f > 0 else (0, 0, -9)
            o.rotation_euler = (9 * f + p, 7 * f, 0)
        for i, (o, x, y, p) in enumerate(PIL):
            k = seg(u, .1 + .6 * p, .2 + .6 * p)
            o.location = (x, y, lerp(-2, .16 + .30 * u * (1 - abs(x) / .8) * p + .12 * p, k)) if k > 0 else (0, 0, -30)
            o.rotation_euler = (3 * p, 5 * p, i)
        d = (u - .55) * lt / max(u, 1e-6)
        BT.location = (.12, 2.2, 1.35 - 1.6 * d * d) if 0 < d < .8 else (0, 0, -9)
        BT.rotation_euler = (5 * d, 2 * d, 0)
        dolly(u, (.45, -.95, 1.65), (-.25, -.75, 1.60), (.0, 2.9, 1.30), (.02, 2.9, 1.38), 27, (.05, -.05))
        return {}
    return anim
