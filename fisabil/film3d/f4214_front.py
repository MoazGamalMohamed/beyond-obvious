"""FILM 42, scene 14: the front page.

Lines: 0 B not a thief! the best guard in the desert! to the press! | 1 Z but there is a problem... her name will not change! | 2 B what?! after all this?! | 3 Z in the law of names... the first name stays! | 4 B so she stays a thief for ever?! | 5 Z on paper! but we... know the truth! | 6 B from me she has a new title: the warmest hug in history! | 7 Z she is dancing, Burghi! and her tail is a fan of feathers! | 8 B and I dance with her! where is my tail?!"""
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
    import marac as L
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import rishe as S0
    from rishe import FEA, TEAL, TOM, Chick, Nest, Rishe, egg, hb, keylight, page
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "ICZN"), (7, 7, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_press)), dict(t0=w(1) - .3, f=live(s_plate)), dict(t0=w(2) - .3, f=live(s_chisel)), dict(t0=w(3) - .3, f=live(s_law)),
            dict(t0=w(4) - .3, f=live(s_forever)), dict(t0=w(5) - .3, f=live(s_paper)), dict(t0=w(6) - .3, f=live(s_title)), dict(t0=w(7) - .3, f=live(s_dance)),
            dict(t0=w(8) - .3, f=live(s_tail))]


def _confetti(n=90, seed=3):
    cs = [(.62, .14, .035), (.86, .52, .08), (.055, .26, .14), (.84, .70, .42)]
    O_ = [hb(mat("e_cf%d" % (i % 4), cs[i % 4], .8), None, (0, 0, -9), (.022, .002, .016), bevel=0) for i in range(n)]
    q = np.random.default_rng(seed).random((n, 5))

    def f(t, on=1., w=2.6, y0=1.8, y1=4.6, top=3.2):
        for i, o in enumerate(O_):
            a = (t * (.22 + .14 * q[i, 0]) + q[i, 1]) % 1
            o.location = (-w + 2 * w * q[i, 2] + .12 * math.sin(4 * t + 9 * q[i, 3]), y0 + (y1 - y0) * q[i, 4], top * (1 - a)) if q[i, 3] < on else (0, 0, -9)
            o.rotation_euler = (6 * t * q[i, 0] + i, 5 * t * q[i, 1], i)
    return f


def _stage(k=1., look="bak42"):
    """The front page as a stage: a floor of paper, columns of ink left and right, a headline of thick bars as a frieze, lamps along the edge."""
    P.air(look, .95 * k)
    pp = mat("e_stp", (.66, .54, .32), .9, bump=.2, bscale=30)
    hb(pp, None, (0, 4, -.03), (7, 6, .03), bevel=0)
    hb(pp, None, (0, 6.6, 2.4), (7, .06, 2.6), bevel=0)
    r = random.Random(5)
    x = -2.7
    while x < 2.6:
        w = r.uniform(.12, .30)
        hb(S0.INK(), None, (min(x + w, 2.75), 6.50, 2.85), (w * .85, .04, .20), bevel=.01)
        x += 2 * w + .05
    for z, m in ((2.48, TOM()), (2.42, S0.INK())):
        hb(m, None, (0, 6.50, z), (2.8, .02, .014), bevel=0)
    for s in (-1, 1):
        for c in range(2):
            for j in range(17):
                hb(S0.INK(), None, (s * (2.05 + .95 * c) - (.10 if j % 6 == 5 else 0), 6.51, 2.22 - .13 * j), (.38 - (.10 if j % 6 == 5 else 0), .015, .022), bevel=0)
    for j in range(5):
        for s in (-1, 1):
            hb(S0.INK(), None, (s * 2.6, 1.2 + .75 * j, .003), (.55, .035, .003), bevel=0)
    keylight(1.1 * k, (0, 3, 1.1))


def s_press(S, T):
    """The press sings: pages with the nest shoot out, one after the other, whirl through the hall like birds and hang themselves on the line; Burghi conducts with the giant pen; Rishe, Ziad, all in a shower of paper."""
    PR = S0.newsroom(1.1)
    PR.E.location = (.35, 4.7, 0)
    b, v, z = S0.burghi(), Rishe(True, 1.0), S0.ziad()
    PG_ = [S0.page(None, (0, 0, -9), .60, kind="nest") for _ in range(12)]
    q = np.random.default_rng(6).random((12, 4))
    PN = K.empty("pen", (0, 0, 0))
    V.lathe("pen", [(0, 0), (.022, .06), (.050, .16), (.045, .22)], O.BRASS(), PN, n=24)
    V.lathe("pnh", [(.045, .22), (.055, .45), (.035, .75), (0, .90)], S0.TEAL(0), PN, n=24)
    keylight(1.05, (0, 3, 1.1))
    CF = _confetti(70)

    def anim(t, lt, u):
        CF(t, seg(u, .1, .4))
        PR.set(7 * lt, 1.)
        PR.E.scale = (1.05, 1.05, 1.05 * (1 + .015 * math.sin(14 * t)))
        for i, p in enumerate(PG_):
            f = (lt * .42 + i / 12) % 1
            a = 2 * PI * (1.15 * f) + .6 * q[i, 0] - PI / 2
            rr = .3 + 1.7 * f
            p.location = (.35 + rr * math.cos(a) * 1.15, 4.0 + .45 * math.sin(a) - .6 * math.sin(PI * f), .95 + 1.75 * f + .15 * math.sin(6 * f + i))
            p.rotation_euler = (-1.1 * (1 - f) + .25 * math.sin(5 * t + i), .3 * math.sin(4 * t + 2 * i), .6 * math.sin(3 * t + i))
            p.scale = (.60 * min(1, 7 * f, 9 * (1 - f)) + .0001,) * 3
        bt = math.sin(6.2 * t)
        bu(T, t, lt, b, -.95, 2.75, .25, z=.10 * abs(bt), look=(.4, .3), wide=1.1, brow=.9, tilt=.12 * bt, arms=(1.4 - .3 * bt, 1.7 + .4 * bt), blink=lt - 1.2)
        PN.location, PN.rotation_euler = (-.42, 2.5, 1.02 + .10 * abs(bt) + .16 * bt), (0, .5 - .6 * bt, 0)
        v.put(t, (1.35, 3.0, .05 * abs(math.sin(6.2 * t + 1))), -.40, look=(-.5, .3), wide=1., blink=lt - .9, brow=.8, wing=.45, wing2=.20, lift=.25 * bt, tilt=.12 * bt, jaw=.5 * (bt > .3))
        z.location = (-1.80, 3.4, 0)
        zi(T, t, z, (.40, -.36, 1.45 + .08 * bt, .4, .7), (-.40, -.36, 1.45 - .08 * bt, -.4, .7), 1, yaw=.35, brows=.9, tilt=.06 * bt, blink=lt - .8)
        dolly(u, (.65, -.95, 1.35), (-.35, -.75, 1.55), (.0, 3.4, 1.18), (.05, 3.4, 1.25), 22, (.06, -.06))
        return {}
    return anim


def s_plate(S, T):
    """A brass plate on a marble column: on it only strokes, but under them the masked thief; Ziad unscrews it: another one like it is behind it; and behind that another; a whole stack springs out like a pack of cards."""
    P.air("pre42", .95)
    _bd()
    hb(mat("e_ocw", (.055, .125, .065), .95, bump=.4, bscale=5, col2=(.045, .10, .052)), None, (0, 5.6, 2.0), (6.5, .08, 2.6), bevel=0)
    V.lathe("col", [(.42, 0), (.42, .10), (.32, .16), (.30, .75), (.36, .82), (.38, .92), (0, .92)], K.pbr("e_mrb", (.62, .50, .32), .3, bump=.2, bscale=4, coat=.5, col2=(.48, .35, .20)), None, n=70).location = (.42, 3.0, 0)

    def plate(par):
        E = K.empty("plt", (0, 0, 0), par)
        hb(O.BRASS(), E, (0, 0, 0), (.42, .018, .30), bevel=.012)
        for sx in (-1, 1):
            for sz in (-1, 1):
                ball(S0.INK(), E, (sx * .37, -.022, sz * .25), (.020, .010, .020))
        r = random.Random(4)
        x = -.30
        while x < .27:
            w = r.uniform(.03, .06)
            hb(S0.INK(), E, (min(x + w, .30), -.020, .15), (w * .8, .004, .035), bevel=.002)
            x += 2 * w + .015
        for p, s, a in (((.05, -.08), (.10, .055), 0), ((-.06, .0), (.026, .065), -.4), ((-.10, .05), (.045, .036), 0), ((.17, -.05), (.08, .016), -.3)):
            ball(S0.INK(), E, (p[0], -.022, p[1]), (s[0], .008, s[1]), (0, a, 0))
        hb(TOM(), E, (-.105, -.032, .058), (.052, .003, .012), bevel=0)
        return E
    PL = [plate(None) for _ in range(12)]
    z, b, v = S0.ziad(), S0.burghi(), Rishe(True, 1.0)
    keylight(1.05, (0, 2.9, 1.1))
    q = np.random.default_rng(3).random((12, 3))

    def anim(t, lt, u):
        for i, E in enumerate(PL):
            if i < 3:
                t0 = (.10, .32, .50)[i]
                f = ease(seg(u, t0, t0 + .14))
                E.location = (lerp(.42, -.35, f), lerp(2.93 + .03 * i, 2.45, f), lerp(1.24, 1.12, f) - (.9 * seg(u, t0 + .16, t0 + .22) if i < 2 else 0) - (9 if i < 2 and u > t0 + .22 else 0))
                E.rotation_euler = (-.10 * f, 0, -.25 * f)
            else:
                f = seg(u, .70 + .012 * i, .92 + .012 * i)
                g = 2 * PI * (i - 3) / 9
                E.location = (.42 + 1.05 * f * math.cos(g) * 1.2, 2.98 + .012 * i - .7 * f * abs(math.sin(2 * g)), 1.24 + 1.15 * math.sin(g) * f * .7 + .9 * f * (1 - f) - .3 * f * f)
                E.rotation_euler = (.4 * f * q[i, 0], 1.3 * f * (q[i, 1] - .5) * 2, .5 * f * (q[i, 2] - .5))
        z.location = (-.92, 2.95, 0)
        zi(T, t, z, (.42, -.42, 1.18 + .02 * math.sin(14 * t), .4, .5), (-.22, -.32, 1.02, -.1, .2), 1, yaw=.40, brows=lerp(.5, 1.1, u), tilt=.05, lean=.05 - .14 * seg(u, .70, .76), blink=lt - .8)
        bu(T, t, lt, b, 1.60, 2.75, -.50, z=0, look=(-.6, .2), wide=lerp(.8, 1.3, seg(u, .4, .7)), brow=lerp(.2, 1.2, seg(u, .4, .7)), tilt=.06 * math.sin(3 * t), arms=(1.1, 1.1 + .7 * seg(u, .7, .76)), blink=lt - 1.2)
        v.put(t, (-2.05, 3.7, 0), .50, look=(.6, .1), wide=.5, blink=lt - .9, brow=-.5, tilt=.08)
        dolly(u, (.55, -.75, 1.15), (-.25, -.55, 1.40), (.05, 3.0, 1.15), (.05, 3.0, 1.18), 24, (.05, -.05))
        return {}
    return anim


def _bd():
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)


def s_chisel(S, T):
    """Burghi goes at the plate: with an eraser as big as bread, with a chisel, with a kiss of a plunger; every time the letters fill up again like dough; at the end the plate is stuck to the plunger and the plunger to him."""
    P.air("grn42", .95)
    _bd()
    hb(mat("e_ocw", (.36, .21, .060), .95, bump=.4, bscale=5, col2=(.30, .17, .05)), None, (0, 4.6, 2.0), (6.5, .08, 2.6), bevel=0)
    b, v = S0.burghi(), Rishe(True, 1.05)
    PL = K.empty("plt", (.55, 4.42, 1.15))
    hb(O.BRASS(), PL, (0, 0, 0), (.78, .03, .50), bevel=.02)
    LT_ = []
    r = random.Random(4)
    x = -.62
    while x < .60:
        w = r.uniform(.045, .085)
        LT_.append(hb(S0.INK(), PL, (min(x + w, .66), -.036, .20), (w * .8, .012, .085), bevel=.006))
        x += 2 * w + .025
    for p, s, a in (((.05, -.15), (.18, .10), 0), ((-.12, .0), (.045, .10), -.4), ((-.19, .02), (.075, .055), 0), ((.28, -.10), (.13, .026), -.3)):
        LT_.append(ball(S0.INK(), PL, (p[0], -.036, p[1]), (s[0], .016, s[1]), (0, a, 0)))
    s0 = [tuple(o.scale) for o in LT_]
    ER = hb(K.pbr("e_ers", (.80, .42, .14), .9, bump=.3, bscale=30), None, (0, 0, 0), (.15, .09, .085), bevel=.03)
    CH = K.empty("chi", (0, 0, 0))
    cyl(S0.WALN(2), CH, (0, -.24, 0), .035, .22, (PI / 2, 0, 0))
    hb(S0.INK(), CH, (0, -.05, 0), (.040, .09, .010), bevel=.002)
    PU = K.empty("plu", (0, 0, 0))
    V.lathe("plu", [(.13, 0), (.12, .05), (.06, .10), (.02, .11), (0, .11)], TOM(), PU, n=40).rotation_euler = (PI / 2, 0, 0)
    cyl(S0.WALN(2), PU, (0, -.32, 0), .018, .46, (PI / 2, 0, 0))
    CR = S0.Splash(40, (.80, .42, .14), .1, 5, .014)
    keylight(1.05, (0, 3.0, 1.1))

    def anim(t, lt, u):
        n = 0 if u < .30 else 1 if u < .56 else 2
        f = (seg(u, .02, .30), seg(u, .30, .56), seg(u, .56, .95))[n]
        wx = .55 + .55 * math.sin(11 * t)
        # the letters shrink where he works and swell again
        for i, (o, s) in enumerate(zip(LT_, s0)):
            if n < 2:
                d = abs(PL.location.x + o.location.x - (wx if n == 0 else .30 + .5 * f))
                k = 1 - .92 * math.exp(-(d / .22) ** 2) * math.sin(PI * min(1, f)) ** .5 if 0 < f < 1 else 1
            else:
                k = 1 + .25 * abs(math.sin(9 * t + i)) * math.exp(-6 * f)
            o.scale = (s[0] * k, s[1], s[2] * k)
        ER.location = (wx, 4.24, 1.34 + .05 * math.sin(17 * t)) if n == 0 else (0, 0, -9)
        h = abs(math.sin(16 * t))
        CH.location = (.30 + .5 * f, 4.30 - .10 * h, 1.34) if n == 1 else (0, 0, -9)
        CR.set(lt, int(lt / .35) * .35, (wx if n == 0 else .30 + .5 * f, 4.2, 1.3), .45) if n < 2 else CR.set(0, 1, (0, 0, -9), .1)
        pop = ease(seg(u, .74, .80))
        pl = Vector((.55, 4.36, 1.10))
        if n == 2:
            back = Vector((-.55, 3.25, 1.10))
            p = pl.lerp(back, pop) + Vector((.04 * math.sin(30 * t) * (.60 < u < .74), 0, .25 * math.sin(PI * pop)))
            PU.location = p
            PU.rotation_euler = (0, .2 * math.sin(6 * t) * pop, .0)
            PL.location = p + Vector((0, .06, .05))
            PL.rotation_euler = (0, .2 * math.sin(6 * t) * pop, 0)
        else:
            PU.location = (0, 0, -9)
            PL.location, PL.rotation_euler = (.55, 4.42, 1.15), (0, 0, 0)
        bx = (wx - .75) if n == 0 else (-.35 + .5 * f) if n == 1 else lerp(.05, -.55, pop)
        by = 3.55 if n < 2 else lerp(3.55, 2.75, pop)
        bu(T, t, lt, b, bx, by, lerp(2.2, .25, pop) if n == 2 else 1.6, z=.05 * abs(math.sin(11 * t)) * (n < 2) + .20 * math.sin(PI * pop), look=(.5, .2), wide=lerp(.8, 1.3, pop), brow=lerp(-.9, 1.2, pop), tilt=.10 * math.sin(11 * t) * (n < 2), arms=(1.4, 1.6), blink=lt - 1.2)
        v.put(t, (1.75, 3.25, 0), -.5, look=(-.6, .1), wide=.8, blink=lt - .9, brow=.4, turn=-.15 + .1 * math.sin(2 * t), jaw=.6 * (pop > .5) * (math.sin(16 * t) > 0))
        dolly(u, (-.65, -.55, 1.30), (.25, -.75, 1.25), (.10, 3.6, 1.10), (.05, 3.4, 1.10), 24, (-.05, .05))
        return {}
    return anim


def s_law(S, T):
    """The hall of names: millions of little drawers up to the vault, in each a creature as a tin figure with a label; a very old clerk on a ladder of books stamps labels: once stamped, never opened; beside him a book as thick as a house wall, chained up."""
    P.air("bak42", .85)
    r = random.Random(5)
    _bd()
    for i in range(26):
        for j in range(16):
            a = -.95 + 1.9 * i / 25
            x, y = 6.2 * math.sin(a), 1.2 + 6.2 * math.cos(a)
            E = K.empty("nic", (x, y, .20 + .30 * j))
            E.rotation_euler = (0, 0, -a)
            hb(S0.WALN((i + 2 * j) % 3), E, (0, 0, 0), (.225, .10, .142), bevel=.010)
            hb(S0.CREAM(), E, (0, -.105, -.075), (.12, .004, .030), bevel=0)
            if (i + j) % 2 == 0:
                m = (O.BRASS(), S0.TEAL(0), TOM(), U.SAFF())[r.randrange(4)]
                ball(m, E, (0, -.12, .03), (.075, .03, .040))
                ball(m, E, (-.075, -.12, .070), (.030, .025, .028))
                K.tube("nic", [(.06, -.12, .03), (.12, -.12, .06), (.15, -.12, .02)], .010, m, E, [1.4, 1, .4])
            else:
                ball(O.BRASS(), E, (0, -.11, .03), .020)
    F_ = Z.folk("curator", (.45, 3.35, 1.0), 0, 1.05)
    S0.specs(F_)
    BR = ball(K.pbr("e_brd", (.62, .56, .42), .95, bump=1.2, bscale=16), None, (0, 0, 0), (.14, .07, .26))
    cs = [(.46, .10, .035), (.055, .20, .13), (.55, .33, .08), (.30, .14, .045)]
    for i in range(7):
        w = r.uniform(.36, .46)
        hb(K.pbr("e_bk%d" % (i % 4), cs[i % 4], .6, bump=.2, bscale=20), None, (.45 + r.uniform(-.04, .04), 3.35, .07 + .143 * i), (w, .28, .068), (0, 0, r.uniform(-.15, .15)), .010)
        hb(S0.CREAM(), None, (.45, 3.33, .07 + .143 * i), (w - .03, .285, .050), (0, 0, 0), 0)
    BK = K.empty("law", (1.75, 3.4, 0))
    BK.rotation_euler = (0, 0, -.35)
    hb(K.pbr("e_lwb", (.055, .16, .085), .5, bump=.4, bscale=14, coat=.2), BK, (0, 0, .85), (.48, .24, .85), bevel=.03)
    hb(S0.CREAM(), BK, (.03, -.0, .85), (.47, .20, .82), bevel=0)
    ring(GOLD(), BK, (0, -.25, 1.05), .20, .020, (PI / 2, 0, 0))
    hb(GOLD(), BK, (0, -.25, 1.05), (.014, .012, .15), bevel=.003)
    for i in range(17):
        a = .30 * i
        ring(S0.INK(), BK, (-.50 + .0625 * i, -.285, .48 + .06 * math.sin(a * 2)), .045, .014, (PI / 2 * (i % 2), .3, 0))
    SM = K.empty("stm", (0, 0, 0))
    V.lathe("stm", [(0, 0), (.075, 0), (.075, .03), (.022, .05), (.030, .15), (0, .17)], S0.WALN(0), SM, n=30)
    hb(S0.WALN(1), None, (.10, 2.75, 1.02), (.34, .20, .02), bevel=.006)
    hb(S0.WALN(1), None, (.10, 2.80, .50), (.03, .03, .50), bevel=.006)
    CD = [hb(S0.CREAM(), None, (0, 0, 0), (.10, .07, .003), bevel=0) for _ in range(6)]
    z = S0.ziad()
    keylight(1.05, (0, 3, 1.3))
    K.light("AREA", (0, 3, 4.6), 260, (1, .78, .42), 2.5, (0, 5.5, 2)).visible_glossy = False

    def anim(t, lt, u):
        c = lt / .62
        f = c % 1
        hit = max(0, 1 - abs(f - .5) / .22)
        F_.pose(t, look=(-.4, -.6), wide=.35, brow=-.1, yaw=-.12, nod=.12 + .05 * hit, tilt=.05, lean=0, talk=0, blink=lt - 1.5, a=(-.38, -.50, lerp(.62, .26, hit)), b=(.24, -.40, .55), bob=.01)
        SM.location = (.08, 2.75, lerp(1.42, 1.05, hit))
        BR.location, BR.rotation_euler = (.43, 3.03, 1.86 + .01 * math.sin(3 * t)), (.12, 0, .04 * math.sin(3 * t))
        for i, o in enumerate(CD):
            g = (c + .5 - i) % 6
            o.location = (.10, 2.75, 1.045) if g < 1 else (.10 - .55 * min(1, (g - 1)) - .1, 2.75 - .3 * min(1, g - 1), 1.045 + .3 * math.sin(PI * min(1, g - 1)) - 1.03 * max(0, min(1, (g - 1))) ** 2) if g < 2 else (-.45 - .10 * (i % 3), 2.42 + .1 * (i % 2), .01 + .004 * i)
            o.rotation_euler = (0, 0, i * .7 if g >= 1 else 0)
        z.location = (-1.32, 3.0, 0)
        zi(T, t, z, (.46, -.40, 1.35, .5, .5), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.40, pitch=-.08, brows=.6, tilt=.05, blink=lt - .8)
        dolly(u, (-.65, -.95, 1.05), (.30, -.65, 1.55), (.05, 3.5, 1.35), (.12, 3.5, 1.45), 22, (-.05, .05))
        return {}
    return anim


def s_forever(S, T):
    """Burghi sinks together, his neck spring gives way; his eyeshade falls over his face; Rishe comes, puts down her bag, sets the eyeshade straight with her beak and pats him with a wing: feathers in his face; he sneezes."""
    S0.newsroom(.95, press=False)
    b, v = S0.burghi(visor=False), Rishe(False, 1.12)
    BG = K.empty("bg0", (1.42, 2.65, .445))
    S0.handbag(BG, s=1.05)
    VS = K.empty("hat", (0, 0, 0))
    V.lathe("hat", [(.16, .08), (.36, .0), (.352, -.008), (.152, .068)], K.pbr("e_vis", (.030, .20, .085), .2, coat=1.), VS, n=50)
    ring(O.BRASS(), VS, (0, 0, .08), .165, .016)
    PF = [ball(S0.FEA(i), None, (0, 0, -9), (.018, .005, .055)) for i in range(16)]
    q = np.random.default_rng(3).random((16, 4))
    keylight(1.05, (0, 2.8, 1.1))

    def anim(t, lt, u):
        dn = ease(seg(u, .02, .22))
        fx = ease(seg(u, .46, .58))
        pt = seg(u, .60, .84)
        sn = seg(u, .86, .89) * (1 - seg(u, .93, .97))
        hz = -.16 * dn + .10 * fx
        bx = -.42
        bu(T, t, lt, b, bx, 2.75, .25, z=hz, look=(.2 * fx, lerp(-.8, .3, fx)), wide=lerp(.6, 1.0, fx), brow=1.25, nod=.30 * dn * (1 - fx) + .35 * sn, tilt=.16 * dn * (1 - fx), arms=(.8, .8), blink=lt - 1.3)
        VS.location = (bx + .02, lerp(2.72, 2.62, dn * (1 - fx)), hz + lerp(1.48, 1.22, dn * (1 - fx)) + .30 * sn)
        VS.rotation_euler = (.55 * dn * (1 - fx) - .05, .30 * dn * (1 - fx), 0)
        k = ease(seg(u, .20, .42))
        nd = ease(seg(u, .42, .50)) * (1 - ease(seg(u, .56, .64)))
        v.put(t, (lerp(2.2, .62, k), 3.05, 0), lerp(-1.2, -.75, k), step=10 * t if 0 < k < 1 else 0, look=(-.5, -.3), wide=.65, blink=lt - .9, brow=.8, head=(-.12 * nd, -.24 * nd, -.10 * nd), nod=.3 * nd, wing=(.45 + .25 * math.sin(11 * t)) * (0 < pt < 1), wing2=.05, lift=.25 * (0 < pt < 1), tilt=.08)
        for i, o in enumerate(PF):
            f = max(0, lt - .87 * lt / max(u, 1e-6)) if u > .87 else 0
            o.location = (bx + (.4 + 1.8 * q[i, 0]) * f * math.cos(6.3 * q[i, 1]), 2.4 - .8 * f * q[i, 2], hz + 1.05 + (1.6 * q[i, 3]) * f - .8 * f * f) if f > 0 else (0, 0, -9)
            o.rotation_euler = (9 * f * q[i, 0], 9 * f * q[i, 1], i)
        dolly(u, (-.45, -.45, 1.15), (.20, -.25, 1.25), (.05, 2.9, 1.00), (.05, 2.9, 1.05), 26, (-.04, .04))
        return {}
    return anim


def s_paper(S, T):
    """Two sheets hang in the sun: on the left one the name plate as a small dry label; on the right one everything we know: nest, wings, eggs, painted in colours that run on over the edge of the paper, onto the wall, the floor, over Ziad's sleeve."""
    P.air("bak42", 1.)
    _bd()
    hb(mat("e_wlx", (.60, .47, .26), .95, bump=.3, bscale=8), None, (0, 4.8, 2.0), (6.5, .06, 2.6), bevel=0)
    hb(S0.CREAM(), None, (-1.35, 4.70, 1.40), (.42, .01, .56), bevel=.002)
    hb(S0.INK(), None, (-1.35, 4.685, 1.40), (.20, .004, .012), bevel=0)
    hb(S0.INK(), None, (-1.35, 4.685, 1.33), (.12, .004, .008), bevel=0)
    hb(S0.CREAM(), None, (.75, 4.70, 1.45), (.82, .01, .72), bevel=.002)
    cs = [K.pbr("e_pn%d" % i, c, .6, bump=.4, bscale=12, coat=.15) for i, c in enumerate(((.60, .22, .040), (.055, .26, .16), (.80, .48, .07), (.40, .10, .035), (.07, .20, .075)))]
    ST = []

    def dab(m, p, s, a, t0):
        o = ball(m, None, p, s, a)
        ST.append((o, tuple(o.scale), t0))
    r = random.Random(4)
    dab(cs[0], (.75, 4.68, 1.36), (.42, .015, .22), (0, 0, 0), .10)                      # the body
    dab(cs[1], (.75, 4.67, 1.70), (.085, .015, .26), (0, 0, 0), .16)
    dab(cs[1], (.72, 4.66, 1.97), (.14, .015, .11), (0, 0, 0), .20)
    dab(cs[3], (.73, 4.655, 2.10), (.030, .012, .085), (0, .1, 0), .23)
    dab(S0.INK(), (.62, 4.645, 1.94), (.06, .012, .035), (0, .4, 0), .24)
    dab(S0.CREAM(), (.70, 4.640, 2.0), (.032, .010, .034), (0, 0, 0), .25)
    dab(S0.INK(), (.695, 4.630, 2.0), (.014, .008, .016), (0, 0, 0), .25)
    for q in (-1, 1):
        for i in range(8):                                                              # the wings run on over the edge
            dab(cs[(0, 1, 2)[i % 3]], (.75 + q * (.45 + .16 * i), 4.665 - .004 * i, 1.32 - .055 * i), (.24, .012, .065), (0, q * (.30 + .06 * i), 0), .26 + .025 * i)
    for i in range(11):
        dab(cs[1], (.75 + .16 * (i - 5), 4.655, .92 + .012 * abs(i - 5) ** 1.5), (.065, .014, .105), (0, .08 * (i - 5), 0), .34 + .02 * i)
    for i in range(38):                                                                 # flowers of paint on the floor and wall
        x, k = r.uniform(-1.0, 2.6), r.random()
        if k < .5:
            dab(cs[r.randrange(5)], (x, r.uniform(2.2, 4.6), .004), (r.uniform(.06, .20), r.uniform(.05, .14), .004), (0, 0, r.uniform(0, 3)), .55 + .3 * r.random())
        else:
            dab(cs[r.randrange(5)], (r.choice((r.uniform(1.75, 2.8), r.uniform(-.6, -.2))), 4.70, r.uniform(.3, 2.6)), (r.uniform(.05, .15), .010, r.uniform(.05, .15)), (0, r.uniform(0, 3), 0), .50 + .3 * r.random())
    z, b = S0.ziad(), S0.burghi()
    SL = [ball(cs[i % 5], None, (0, 0, -9), (.035, .030, .028)) for i in range(5)]
    keylight(1.1, (0, 3, 1.1))
    K.light("AREA", (2.6, 1.4, 3.6), 210, (1, .80, .46), 1., (.6, 4.6, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        for o, s, t0 in ST:
            f = seg(u, t0, t0 + .10)
            k = max(.0001, ease(f) * (1 + .15 * math.sin(PI * f)))
            o.scale = tuple(c * k for c in s)
        z.location = (-.42, 3.25, 0)
        p = ease(seg(u, .06, .20))
        zi(T, t, z, (lerp(.20, .52, p), -.05, 1.40 + .06 * math.sin(4 * t), .5, .6), (-.44, -.20, lerp(1.38, 1.05, p), -.5, .4), 1, yaw=lerp(-.35, .30, p), brows=.6, tilt=.05, blink=lt - .8)
        for i, o in enumerate(SL):
            o.location = (-.42 + .28 + .05 * i, 3.10 - .012 * i, 1.16 + .045 * i) if u > .60 + .04 * i else (0, 0, -9)
        bu(T, t, lt, b, 1.70, 2.75, -.45, z=0, look=(-.4, .5), wide=lerp(.7, 1.1, u), brow=lerp(1.1, .7, u), tilt=.08 * math.sin(2 * t), arms=(1.2, 1.2 + .4 * seg(u, .5, .7)), blink=lt - 1.2)
        dolly(u, (-.55, -.55, 1.25), (.25, -.85, 1.40), (-.10, 3.8, 1.25), (.20, 3.8, 1.28), 23, (-.04, .04))
        return {}
    return anim


def s_title(S, T):
    """A red carpet of feathers in the hall: Burghi hangs a medal on Rishe: a golden heart with a small wing; she looks at it, looks at him, and wraps him up completely in her wings; only his claw is left outside and waves."""
    _stage()
    b, v = S0.burghi(), Rishe(False, 1.22)
    hb(K.pbr("e_crp", (.44, .085, .030), .95, bump=.8, bscale=40), None, (0, 3.6, .006), (.75, 4.5, .008), bevel=0)
    MD = K.empty("mdl", (0, 0, 0))
    for q in (-1, 1):
        ball(GOLD(), MD, (q * .040, 0, .020), (.052, .020, .052))
        ball(GOLD(), MD, (q * .028, 0, -.030), (.030, .019, .080), (0, q * -.62, 0))
    RB = K.tube("rib", [(0, 0, 0)] * 7, .016, S0.TEAL(0), None)
    CF = _confetti(80)
    F = [Z.folk(k, (x, 4.7, 0), 0, 1.) for k, x in (("expert1", -1.75), ("lady", -1.05), ("clerk1", 1.15), ("curator", 1.85))]
    S0.specs(F[0])

    def anim(t, lt, u):
        CF(t, seg(u, .30, .55))
        for i, f in enumerate(F):
            cl = .10 * math.sin(16 * t + i)
            f.pose(t + i, look=(-.3 if i > 1 else .3, -.1), wide=.8, brow=.8, yaw=0, nod=.05, tilt=.05 * math.sin(3 * t + i), lean=0, talk=0, blink=lt - .4 * i, a=(-.10 + cl * .5, -.42, 1.12), b=(.10 - cl * .5, -.42, 1.12), bob=.03)
        k = ease(seg(u, .08, .30))
        hg = ease(seg(u, .46, .62))
        v.put(t, (.25, 3.35, 0), -.10 * (1 - hg), look=(-.3 * (1 - hg), lerp(-.6, -.3, hg)), wide=lerp(.9, .20, hg), blink=lt - 1., brow=.9, wing=lerp(.02, .85, hg), lift=.10 * hg, turn=lerp(-.15, -.45, hg), nod=.15 * k, head=(-.10 * hg, -.05 * hg, -.10 * hg), tilt=.12 * hg)
        s0 = Vector((-.35, 2.65, 1.05))
        MD.location = s0.lerp(Vector((.24, 2.92, .92)), k) + Vector((0, -.02, .10 * math.sin(PI * k)))
        MD.rotation_euler = (0, 0, .25 * math.sin(3 * t))
        nk = Vector((.24, 3.10, 1.22))
        A.pts(RB, [tuple(MD.location + Vector((0, 0, .05))), tuple(MD.location.lerp(nk, .5) + Vector((-.09, .0, .02))), tuple(nk + Vector((-.13, .06, 0))), tuple(nk + Vector((0, .16, .02))), tuple(nk + Vector((.13, .06, 0))), tuple(MD.location.lerp(nk, .5) + Vector((.09, 0, .02))), tuple(MD.location + Vector((0, 0, .05)))] if k > .9 else [tuple(MD.location + Vector((.08 * math.sin(i), 0, .05 + .04 * i))) for i in range(7)])
        bx = lerp(-.95, -.42, ease(seg(u, .40, .54)))
        by = lerp(2.65, 2.95, hg)
        bu(T, t, lt, b, bx, by, lerp(.55, .15, hg), z=0, look=(.6, .4), wide=lerp(.8, 1.25, hg), brow=1.0, tilt=.12 * hg, arms=(1.0 + .8 * hg + .3 * math.sin(9 * t) * (u > .74), lerp(1.7, 1.0, k)), blink=lt - 1.2)
        dolly(u, (.55, -.75, 1.25), (-.15, -.35, 1.30), (.0, 3.4, 1.12), (.08, 3.3, 1.10), 24, (.05, -.05))
        return {}
    return anim


def s_dance(S, T):
    """The page becomes a dance floor: Rishe bows, turns, and opens the fan of her tail: feather by feather in green and gold; the wings beat the time; the columns of ink left and right bounce like a band's equaliser."""
    _stage(1.0, "dus42")
    v, z = Rishe(False, 1.25), S0.ziad()
    EQ = []
    for s in (-1, 1):
        for i in range(6):
            EQ.append((s, i, hb((S0.INK(), TOM(), S0.TEAL(0))[i % 3], None, (s * (1.45 + .30 * i), 5.6, .5), (.11, .10, .5), bevel=.02)))
    e0 = [o.scale.z for _, _, o in EQ]
    SP = [K.light("SPOT", (x, 1.2, 4.6), 620, c, .12, (.2, 3.3, .6), angle=30, blend=.4) for x, c in ((-2.4, (1, .70, .28)), (2.4, (.62, 1, .55)))]
    for l in SP:
        l.visible_glossy = False
    CF = _confetti(80, 5)

    def anim(t, lt, u):
        CF(t, 1.)
        bt = 6.6 * t
        for (s, i, o), z0 in zip(EQ, e0):
            h = .35 + .65 * abs(math.sin(bt * (.5 + .13 * i) + 1.3 * i + s))
            o.scale.z = z0 * h
            o.location.z = .5 * h
        k = ease(seg(u, .10, .34))
        tn = 2 * PI * ease(seg(u, .56, .82))
        v.put(t, (.25 + .22 * math.sin(bt / 2), 3.3, .07 * abs(math.sin(bt))), -.75 * k * (1 - ease(seg(u, .50, .56))) + tn, look=(.2 * math.sin(bt / 2), .2), wide=.9, blink=lt - .9, brow=.7, wing=.55 + .35 * math.sin(bt), wing2=.55 - .35 * math.sin(bt), lift=.25 * math.sin(bt), fan=k * (1 + .06 * math.sin(2 * bt)), crouch=.18 * abs(math.sin(bt)), jaw=.6 * (math.sin(bt) > .2), turn=.35 * math.sin(bt / 2), nod=-.05, tilt=.12 * math.sin(bt / 2 + 1), step=bt)
        for i, l in enumerate(SP):
            d = Vector((.25 + .22 * math.sin(bt / 2), 3.3, .6)) - l.location
            l.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        z.location = (-1.50, 3.0, 0)
        c = .09 * math.sin(2 * bt)
        zi(T, t, z, (.12 - c, -.42, 1.30, .1, .8), (-.12 + c, -.42, 1.30, -.1, .8), 1, yaw=.40, brows=.9, tilt=.08 * math.sin(bt / 2), lean=.04 * math.sin(bt / 2), blink=lt - .8)
        dolly(u, (-.65, -.95, .95), (.45, -.65, 1.35), (.0, 3.2, 1.10), (.10, 3.2, 1.12), 23, (-.07, .07))
        return {}
    return anim


def s_tail(S, T):
    """Burghi has tied himself a tail: a bundle of pens, a feather duster and a folded newspaper that opens to a fan; he turns after it like a cat; he and Rishe back to back, tail to tail, wiggle; all the others join in behind."""
    _stage(1.05)
    b, v, z = S0.burghi(), Rishe(False, 1.15), S0.ziad()
    TL = K.empty("tal", (0, 0, 0))
    n = 11
    for i in range(n):
        a = -1.15 + 2.3 * i / (n - 1)
        hb(U.SAFF() if i % 2 else TOM(), TL, (.27 * math.sin(a), .02 * (i % 2), .27 * math.cos(a)), (.050, .003, .25), (0, a, 0), 0)
        hb(S0.INK(), TL, (.34 * math.sin(a), .02 * (i % 2) - .006, .34 * math.cos(a)), (.030, .002, .010), (0, a, 0), 0)
    for i in range(3):
        cyl((TOM(), S0.TEAL(0), U.SAFF())[i], TL, (.16 * (i - 1), -.04, .30), .014, .60, (0, .35 * (i - 1), 0))
    CF = _confetti(90, 6)
    F = [Z.folk(k, (x, 4.75, 0), 0, 1.) for k, x in (("expert1", -1.9), ("lady", -1.1), ("clerk1", 1.2), ("curator", 1.95))]
    S0.specs(F[0])

    def anim(t, lt, u):
        CF(t, 1.)
        bt = 6.6 * t
        sp = seg(u, .08, .42)
        wg = u > .46
        yaw = 2 * PI * 2 * ease(sp) + (PI / 2 + .30) * ease(seg(u, .42, .50))
        bx = lerp(-.55, -.50, seg(u, .42, .5))
        y = .10 * abs(math.sin(bt))
        bu(T, t, lt, b, bx, 2.85, yaw + .18 * math.sin(2 * bt) * wg, z=y, look=(-.7 if not wg else .3, -.2), wide=1.1, brow=.9, tilt=.12 * math.sin(bt), arms=(1.4 + .4 * math.sin(bt), 1.4 - .4 * math.sin(bt)), blink=lt - 1.2)
        yw = yaw + .30 * math.sin(2 * bt)
        back = Vector((-math.sin(yaw), math.cos(yaw), 0)) * .24
        TL.location = Vector((bx, 2.85, .48 + y)) + back
        TL.rotation_euler = (-.35 * math.cos(yaw), 0, yw)
        TL.scale = (1.15,) * 3
        v.put(t, (.95, 3.10, .06 * abs(math.sin(bt + 1))), -PI / 2 - .35 + .18 * math.sin(2 * bt), look=(.2, .2), wide=.9, blink=lt - .9, brow=.7, wing=.5 + .3 * math.sin(bt), wing2=.5 - .3 * math.sin(bt), lift=.2, fan=1. + .05 * math.sin(2 * bt), jaw=.6 * (math.sin(bt) > .2), turn=.4 * math.sin(bt / 2), crouch=.15 * abs(math.sin(bt)), step=bt)
        for i, f in enumerate(F):
            f.pose(t + i, look=(.3 * math.sin(bt / 2 + i), .1), wide=.8, brow=.8, yaw=.25 * math.sin(bt / 2 + i), nod=.05, tilt=.12 * math.sin(bt / 2 + i), lean=0, talk=0, blink=lt - .4 * i, a=(-.34, -.30, 1.35 + .25 * math.sin(bt + i)), b=(.34, -.30, 1.35 - .25 * math.sin(bt + i)), bob=.06)
        z.location = (-1.78, 3.35, .04 * abs(math.sin(bt)))
        zi(T, t, z, (.40, -.30, 1.45 + .14 * math.sin(bt), .4, .7), (-.40, -.30, 1.45 - .14 * math.sin(bt), -.4, .7), 1, yaw=.35, brows=.9, tilt=.10 * math.sin(bt / 2), lean=.06 * math.sin(bt / 2), blink=lt - .7)
        dolly(u, (.65, -1.05, 1.15), (-.35, -1.05, 1.55), (.05, 3.4, 1.05), (.05, 3.4, 1.05), 22, (.07, -.07))
        return {}
    return anim
