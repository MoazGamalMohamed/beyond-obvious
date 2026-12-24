"""FILM 40, scene 11: the shelves of words.

Lines: 0 B perhaps he forgot how to speak! is his memory good? | 1 Z his memory is smaller than one picture in your phone! | 2 B poor thing! does he remember his name? | 3 Z years ago he began to rave! speech without meaning! | 4 B like me when I am hungry! | 5 Z one shelf broke in his memory... and the words were lost! | 6 B did they send him a repair man? | 7 Z nobody can reach him! they moved the words to other shelves... from here! | 8 B they tidied his room... from the end of the world?!"""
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
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    import post as S0
    from post import TOM, Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "NASA"), (5, 5, "NASA"), (7, 7, "IEEE Spectrum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_peek)), dict(t0=w(1) - .3, f=live(s_scale)), dict(t0=w(2) - .3, f=live(s_mirror)), dict(t0=w(3) - .3, f=live(s_rave)),
            dict(t0=w(4) - .3, f=live(s_hungry)), dict(t0=w(5) - .3, f=live(s_break)), dict(t0=w(6) - .3, f=live(s_tractor)), dict(t0=w(7) - .3, f=live(s_move)),
            dict(t0=w(8) - .3, f=live(s_duster))]


MCS = ((.74, .42, .05), (.56, .13, .030), (.09, .30, .12), (.045, .26, .24), (.72, .60, .36), (.36, .20, .08))


def marbles(n, s=.045, seed=1, par=None):
    """Words are glass marbles here: n balls of six colours."""
    r = random.Random(seed)
    return [ball(mat("s_mb%d" % (i % 6), MCS[i % 6], .12, coat=1.), par, (0, 0, -9), s * r.uniform(.85, 1.15)) for i in range(n)]


def s_peek(S, T):
    """The postman in a barber's chair, a towel round him; Burghi on a stool lifts his ivory dish like a lid and shines a torch in: a beam stands out, two moths come."""
    st, LS = S0.office(1.1, seed=121, window=(-1.0, 1.4))
    keylight(1., (0, 2.6, 1.3))
    V.lathe("chr", [(0, 0), (.36, 0), (.37, .03), (.09, .07), (.075, .34), (.30, .38), (.33, .44), (.28, .47), (0, .47)], S0.TOM(), None, n=80).location = (.30, 2.75, 0)
    hb(S0.LEATHER(), None, (.30, 3.12, .95), (.30, .06, .44), bevel=.05)
    v = Postman(False, bag=False, s=.92)
    TW = V.lathe("twl", [(.31, .0), (.40, -.10), (.46, -.32), (.44, -.34), (.36, -.12), (.30, -.01)], S0.CREAM(), None, n=80)
    b = S0.burghi()
    hb(S0.WALN(1), None, (-.62, 2.55, .22), (.24, .22, .22), bevel=.02)
    TC = K.empty("trc", (0, 0, 0))
    V.lathe("trc", [(0, -.16), (.035, -.16), (.035, .06), (.060, .12), (.060, .16), (0, .15)], O.BRASS(), TC, n=40)
    ball(glow("s_tcl", (1, .84, .52), 5.), TC, (0, 0, .15), (.05, .05, .015))
    cone = K.prim("cone", "cne", glow("s_cne", (1, .74, .32), .30), None, loc=(0, 0, 0), vertices=60, radius1=.34, radius2=.10, depth=1.2, end_fill_type="NOTHING")
    m_ = cone.data.materials[0]
    MT = [K.empty("mth", (0, 0, 0)) for _ in range(3)]
    for e in MT:
        ball(S0.WALN(1), e, (0, 0, 0), (.012, .035, .012))
        for s in (-1, 1):
            K.mesh("mtw", [(0, -.03, 0), (s * .07, -.05, .02), (s * .08, .02, .02), (s * .04, .05, .01), (0, .03, 0)], [(0, 1, 2, 3, 4)], U.SAFF(), e, smooth=False)
    li = K.light("POINT", (.30, 2.72, 1.62), 14, (1, .78, .40), .05)

    def anim(t, lt, u):
        st(t)
        o = ease(seg(u, .10, .34))
        v.E.location = (.30, 2.68, .10)
        v.pose(t, look=(-.8 * o, .7 * o), wide=.7 + .5 * o, brow=.7, blink=lt - .7, dish=(0, 0), smile=-.1, feet=((-.16, -.36, .42), (.16, -.36, .42)))
        v.D.location, v.D.rotation_euler = (.0 + .10 * o, -.02 + .10 * o, 1.52 + .20 * o), (0, 1.05 * o + .03 * math.sin(6 * t) * o, 0)
        TW.location = (.30, 2.66, 1.02)
        bu(T, t, lt, b, -.52, 2.40, .55, z=.52, look=(.8, -.4), wide=.5 + .7 * o, brow=.6, tilt=-.14 * o, nod=.10 * o, arms=(1.3, 2.35 + .1 * math.sin(3 * t)), blink=lt - 1.3)
        TC.location, TC.rotation_euler = (.02, 2.38, 1.98), (-.45, 2.35, 0)
        for q in O.under(TC):
            q.hide_render = o < .3
        cone.location = (.30, 2.72, 2.06)
        cone.rotation_euler = (PI, -.05, 0)
        cone.hide_render = True
        li.data.energy = 14 * o
        for i, e in enumerate(MT):
            f = seg(u, .36 + .1 * i, 1)
            a = 5 * t + 2.1 * i
            e.location = (.30 + (.10 + .28 * f) * math.cos(a), 2.6 + .15 * math.sin(a), 1.50 + .75 * f + .05 * math.sin(3 * a))
            e.scale = (1, 1, 1)
            for k_, w_ in enumerate(e.children[1:]):
                w_.rotation_euler.y = (1 if k_ else -1) * .9 * math.sin(38 * t + i)
            for w_ in O.under(e):
                w_.hide_render = f <= 0
        dolly(u, (.75, -.75, 1.55), (-.40, -.65, 1.70), (0, 2.6, 1.28), (.02, 2.6, 1.42), 25, (.06, -.05))
        return {}
    return anim


def s_scale(S, T):
    """A brass balance: on one pan a phone as large as a door with one single picture on it, a cat... a camel... a kitten; on the other a matchbox of marbles; the matchbox shoots up to the ceiling."""
    st, LS = S0.office(1.1, seed=122)
    keylight(1.1, (0, 2.7, 1.2))
    V.lathe("sst", [(0, 0), (.42, 0), (.44, .05), (.12, .12), (.050, .22), (.040, 1.90), (.07, 1.94), (0, 2.02)], O.BRASS(), None, n=80).location = (0, 2.8, 0)
    BM = K.empty("bem", (0, 2.72, 1.92))
    K.tube("bem", [(-1.0, 0, 0), (-.5, 0, .06), (0, 0, .03), (.5, 0, .06), (1.0, 0, 0)], .028, O.BRASS(), BM)
    PN = []
    for s in (-1, 1):
        e = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, -.10), (.30, -.06), (.46, .0), (.47, .012), (.44, .010), (.28, -.045), (0, -.08)], O.BRASS(), e, n=80)
        for a in (.5, 2.6, 4.7):
            K.tube("chn", [(.45 * math.cos(a), .45 * math.sin(a), 0), (0, 0, .92)], .007, O.BRASS(), e)
        PN.append(e)
    PH_ = K.empty("phn", (0, -.02, .43), PN[0])
    PH_.rotation_euler = (-.10, 0, .10)
    hb(S0.INK(), PH_, (0, 0, 0), (.27, .028, .44), bevel=.05)
    scr = mat("s_scr", (.16, .34, .10), .5)
    hb(glow("s_scr", (.62, .42, .10), .55), PH_, (0, -.030, 0), (.235, .004, .395), bevel=.01)
    CTT = K.empty("ktt", (0, -.045, -.05), PH_)
    fur = mat("s_ktt", (.70, .32, .055), .9, bump=.6, bscale=26)
    ball(fur, CTT, (0, 0, .02), (.15, .02, .13))
    ball(fur, CTT, (0, .002, -.20), (.17, .016, .14))
    for s in (-1, 1):
        K.mesh("ear", [(s * .14, -.012, .09), (s * .04, -.012, .14), (s * .13, -.012, .22)], [(0, 1, 2), (2, 1, 0)], fur, CTT, smooth=False)
        ball(S0.CREAM(), CTT, (s * .06, -.022, .04), (.036, .006, .036))
        ball(S0.INK(), CTT, (s * .055, -.028, .04), (.018, .004, .024))
        for q in (-1, 0, 1):
            K.tube("wsk", [(s * .05, -.026, -.02), (s * .17, -.030, -.02 + .03 * q)], .003, S0.CREAM(), CTT)
    ball(S0.TOM(), CTT, (0, -.026, -.01), (.014, .008, .010))
    BX = K.empty("mbx", (0, 0, .03), PN[1])
    for x, y, w, d in ((0, -.06, .11, .006), (0, .06, .11, .006), (-.105, 0, .006, .06), (.105, 0, .006, .06)):
        hb(S0.TOM(), BX, (x, y, .035), (w, d, .035), bevel=.002)
    MB = marbles(9, .024, 3, BX)
    b = S0.burghi()

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .10, .32))
        a = lerp(-.10, .40, k) + .10 * math.exp(-5 * max(0, u - .32) * 3) * math.sin(22 * (u - .32)) * (u > .32)
        BM.rotation_euler.y = -a
        for s, e in zip((-1, 1), PN):
            p = Vector((s * 1.0 * math.cos(a), 2.72, 1.92 + s * math.sin(a)))
            e.location = p - Vector((0, 0, .92))
            e.rotation_euler = (0, .05 * math.sin(3 * t + s), 0)
        jm = seg(u, .26, .60)
        for i, o in enumerate(MB):
            o.location = (-.08 + .04 * (i % 5), -.03 + .05 * (i // 5), .06 + (1.1 + .3 * math.sin(i * 2.)) * jm * (1 - jm) * 2.)
        bu(T, t, lt, b, 1.72, 2.35, -.55, z=.12, look=(.35 + .1 * math.sin(3 * t), .1 + .8 * k), wide=.6 + .7 * k, brow=.8, tilt=.05, arms=(1.2, 1.2 + .8 * k), blink=lt - 1.4)
        dolly(u, (-.95, -1.15, 1.05), (.40, -1.35, 1.35), (.22, 2.7, 1.25), (.22, 2.7, 1.38), 21, (-.07, .05))
        return {}
    return anim


def s_mirror(S, T):
    """The postman before a tall mirror: he lifts his dish politely to the gentleman in it, offers him a letter, waits for him to go first."""
    st, LS = S0.office(1.1, seed=123, window=(-2.6, -.6))
    keylight(1.1, (0, 2.4, 1.2))
    K.light("AREA", (-1.8, 1.4, 2.8), 70, (1, .84, .56), 1., (-.4, 2.6, 1.2))
    MR = K.empty("mrr", (.62, 2.75, 1.25))
    MR.rotation_euler.z = -.92
    hb(mat("s_mir", (.90, .88, .80), .02, metal=1.), MR, (0, 0, 0), (.58, .01, 1.02), bevel=0)
    for p, h in (((0, -.01, 1.07), (.66, .05, .06)), ((0, -.01, -1.07), (.66, .05, .06)), ((.62, -.01, 0), (.05, .05, 1.02)), ((-.62, -.01, 0), (.05, .05, 1.02))):
        hb(GOLD(), MR, p, h, bevel=.02)
    ball(GOLD(), MR, (0, -.02, 1.20), (.17, .05, .12))
    v = Postman(False)
    lt_ = S0.letter(None, (0, 0, 0), .75, 1)

    def anim(t, lt, u):
        st(t)
        lf = math.sin(PI * seg(u, .10, .46))
        gv = ease(seg(u, .52, .72))
        v.E.location, v.E.rotation_euler = (-.55, 2.35, .02), (0, .05 * lf + .04 * gv, .62)
        v.pose(t, look=(.8, .05), wide=.7, brow=.8, blink=lt - 1.0, smile=1.5, dish=(-.30 * lf, .20 * lf), hands=((lerp(-.46, -.30, lf), -.12, lerp(.86, 1.62, lf)), (lerp(.46, .66, gv), -.22, lerp(.86, 1.12, gv))))
        v.D.location.z = 1.52 + .10 * lf
        p = v.E.matrix_basis @ Vector((lerp(.46, .74, gv), -.26, lerp(.86, 1.14, gv)))
        lt_.location, lt_.rotation_euler = p, (0, -.2, .9)
        dolly(u, (-.95, -.85, 1.05), (-1.35, -.25, 1.42), (-.05, 2.6, 1.10), (.05, 2.6, 1.22), 24, (-.05, .05))
        return {}
    return anim


def s_rave(S, T):
    """He rides loops through space, eyes turning in opposite directions; from his mouth come a fish, a spoon, an umbrella, a sock, a teapot, letters upside down... never a word."""
    st = S0.night(1200, 124)
    S0.sunlight((-.5, .66, -.42), 3.)
    keylight(1.2, (0, 3.4, 1.3))
    v = Postman(True, s=.85)
    TH = []
    for k in range(2):
        e = K.empty("fsh", (0, 0, 0))
        m = mat("s_fs%d" % k, ((.74, .36, .05), (.06, .28, .22))[k], .35, coat=.8)
        ball(m, e, (0, 0, 0), (.17, .055, .10))
        K.mesh("ftl", [(.14, 0, 0), (.30, 0, .10), (.26, 0, 0), (.30, 0, -.10)], [(0, 1, 2), (0, 2, 3), (2, 1, 0), (3, 2, 0)], m, e, smooth=False)
        ball(S0.CREAM(), e, (-.10, -.045, .03), .024)
        ball(S0.INK(), e, (-.105, -.066, .03), .012)
        TH.append(e)
        e = K.empty("spn", (0, 0, 0))
        cyl(O.BRASS(), e, (0, 0, -.06), .011, .28)
        ball(O.BRASS(), e, (0, 0, .12), (.045, .016, .062))
        TH.append(e)
        e = K.empty("umb", (0, 0, 0))
        V.lathe("umb", [(0, .20), (.12, .17), (.21, .08), (.23, .02), (.20, .07), (0, .185)], S0.TOM() if k else U.SAFF(), e, n=10)
        K.tube("umb", [(0, 0, .19), (0, 0, -.16), (.03, 0, -.20), (.06, 0, -.17)], .009, S0.WALN(1), e)
        TH.append(e)
        e = K.empty("sok", (0, 0, 0))
        K.tube("sok", [(0, 0, .18), (0, 0, .0), (.02, 0, -.06), (.13, 0, -.08)], .050, mat("s_sk%d" % k, ((.10, .30, .12), (.62, .46, .20))[k], .95, bump=.6, bscale=40), e, [1., .95, 1.1, .9])
        TH.append(e)
        e = K.empty("tpt", (0, 0, 0))
        ball(S0.CREAM() if k else mat("s_tpt", (.055, .26, .23), .3, coat=.9), e, (0, 0, 0), (.13, .12, .11))
        K.tube("tpt", [(.10, 0, 0), (.18, 0, .03), (.23, 0, .11)], .020, O.BRASS(), e, [1.4, 1, .7])
        ring(O.BRASS(), e, (-.14, 0, .01), .06, .012, (PI / 2, 0, 0))
        ball(O.BRASS(), e, (0, 0, .125), .022)
        TH.append(e)
        TH.append(S0.letter(None, (0, 0, 0), .7, k))

    def anim(t, lt, u):
        st(t)
        a = 1.9 * lt - .6
        c = Vector((-.62 + .62 * math.cos(a), 3.5, 1.02 + .55 * math.sin(a)))
        ro = -a - PI / 2
        ro = .55 * math.sin(a + .6)
        R_ = K.empty if False else None
        v.E.rotation_euler = (.12 * math.sin(3 * t), ro, .20 * math.sin(1.7 * t))
        off = Vector((math.sin(ro) * .9, 0, math.cos(ro) * .9))
        v.E.location = c - off
        v.pose(t, go=9 * t, look=(0, 0), wide=1.2, brow=.6 * math.sin(6 * t), blink=9, hum=1.1, dish=(.10 * math.sin(7 * t), .16 * math.sin(5 * t)), smile=.6)
        v.Z5.look(v.ey[:1], math.cos(8 * t), math.sin(8 * t), .092, 9, 1.2)
        v.Z5.look(v.ey[1:], math.cos(-7 * t + 2), math.sin(-7 * t + 2), .092, 9, 1.2)
        mo = v.E.location + Vector((math.sin(ro) * .87, -.32, math.cos(ro) * .87))
        n = len(TH)
        for i, e in enumerate(TH):
            f = (i / n + .30 * t) % 1
            sp = .75 * math.sin(4.3 * i)
            e.location = mo.lerp(Vector((1.7, 2.6 + .5 * math.sin(2.1 * i), 1.15)), ease(f)) + Vector((.5 * f, 0, sp * f + .10 * math.sin(6 * f + i)))
            e.scale = (.30 + 1.15 * min(1, 3 * f),) * 3
            e.rotation_euler = (.6 * math.sin(2 * t + i), 2.5 * t + 2 * i, .4)
            for w_ in O.under(e):
                w_.hide_render = f < .03 or f > .97
        dolly(u, (.95, -1.05, .80), (-.35, -1.35, 1.45), (.10, 3.4, 1.10), (.15, 3.4, 1.15), 21, (.09, -.07))
        return {}
    return anim


def s_hungry(S, T):
    """Burghi lies... leans over an empty plate; round his head turn, as in a dream, a chicken leg, a cheese, a sandwich with legs that runs away; he bites the table."""
    S0.kitchen(1.05, y=3.6, seed=15)
    b = S0.burghi()
    hb(S0.WALN(1), None, (0, 1.85, .74), (1.15, .42, .032), bevel=.012)
    for s in (-1, 1):
        hb(S0.WALN(0), None, (s * 1.0, 1.85, .36), (.035, .32, .36), bevel=.006)
    V.lathe("plt", [(0, 0), (.14, .004), (.24, .030), (.25, .034), (.15, .014), (0, .010)], S0.CREAM(), None, n=80).location = (0, 1.72, .775)
    TH = []
    e = K.empty("ckn", (0, 0, 0))
    ball(mat("s_ckn", (.52, .22, .045), .45, bump=.6, bscale=12, coat=.5), e, (0, 0, .04), (.10, .09, .14))
    K.tube("ckn", [(0, 0, -.06), (0, 0, -.22)], .020, S0.CREAM(), e)
    for s in (-1, 1):
        ball(S0.CREAM(), e, (s * .022, 0, -.235), .026)
    TH.append(e)
    e = K.empty("chs", (0, 0, 0))
    K.mesh("chs", [(-.15, -.07, -.08), (.15, -.07, -.08), (.15, .09, -.08), (-.15, -.07, .07), (.15, -.07, .07), (.15, .09, .07)], [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5), (3, 4, 5), (0, 2, 1)], mat("s_chs", (.80, .50, .070), .5, sss=.1), e, smooth=False)
    for x, z_, r_ in ((-.05, .0, .030), (.06, .02, .022), (.02, -.05, .018), (.10, -.04, .024)):
        ball(mat("s_chh", (.50, .27, .030), .8), e, (x, -.070, z_), (r_, .008, r_))
    TH.append(e)
    e = K.empty("snd", (0, 0, 0))
    bk = mat("s_brd", (.56, .29, .080), .75, bump=.6, bscale=7, col2=(.72, .45, .16), cscale=2)
    ball(bk, e, (0, 0, .055), (.17, .10, .060))
    hb(mat("s_sld", (.12, .32, .06), .6), e, (0, 0, .010), (.17, .105, .010), bevel=.006)
    hb(S0.TOM(), e, (0, 0, -.012), (.15, .095, .010), bevel=.006)
    ball(bk, e, (0, 0, -.045), (.165, .10, .032))
    LG = [K.tube("sdl", [(0, 0, 0)] * 5, .012, S0.INK(), e) for _ in range(2)]
    TH.append(e)

    def anim(t, lt, u):
        bt = seg(u, .62, .70)
        ch = .06 * abs(math.sin(9 * t)) * (u > .70)
        dn = ease(bt)
        bu(T, t, lt, b, .0 + .42 * dn, 2.35 - .10 * dn, .1 - .2 * dn, z=.32 - .22 * dn + ch, look=(math.sin(2.6 * t) * (1 - dn), .8 * (1 - dn)), wide=.6 + .4 * dn, brow=.8, tilt=.16 * math.sin(2.6 * t) * (1 - dn) + .20 * dn, nod=.20 * dn, arms=(1.2, 1.2), blink=lt - 1.0)
        for i, e in enumerate(TH):
            a = -2.6 * t + 2 * PI * i / 3
            e.location = (.62 * math.cos(a), 2.42 + .42 * math.sin(a), 1.95 + .06 * math.sin(5 * t + i))
            e.scale = (1.15,) * 3
            e.rotation_euler = (0, .15 * math.sin(6 * t + i), 0)
        for i, o in enumerate(LG):
            q = 12 * t + PI * i
            s = -.06 + .12 * i
            A.pts(o, [(s, 0, -.07), (s + .03 * math.sin(q), 0, -.12), (s + .06 * math.sin(q), 0, -.17), (s + .06 * math.sin(q) - .01, 0, -.20), (s + .06 * math.sin(q) - .05, -.01, -.205)])
        dolly(u, (-.70, -.75, 1.20), (.40, -.70, 1.45), (.05, 2.2, 1.20), (.08, 2.2, 1.28), 24, (-.06, .05))
        return {}
    return anim


def shelves(k0=0, n=5, w=1.7, gone=2):
    """Thin green shelves on brass posts, marbles in a row on each. Returns (list of shelf empties, list of (marble, shelf, slot))."""
    SH, MB = [], []
    gm = mat("s_shg", (.045, .19, .10), .4, coat=.6)
    for x in (-w, w):
        cyl(O.BRASS(), None, (x, 3.2, 1.3), .030, 2.9)
        ball(GOLD(), None, (x, 3.2, 2.78), .06)
    for j in range(n):
        e = K.empty("shf", (0, 3.2, .30 + .50 * j))
        hb(gm, e, (0, 0, 0), (w, .17, .022), bevel=.008)
        hb(O.BRASS(), e, (0, -.175, .012), (w, .006, .018), bevel=0)
        SH.append(e)
        for i in range(13):
            o = marbles(1, .092, 100 * j + i)[0]
            o.data.materials.clear()
            c = (i * 5 + j * 2) % 6
            o.data.materials.append(mat("s_mb%d" % c, MCS[c], .12, coat=1.))
            MB.append((o, j, -w + .22 + (2 * w - .44) * i / 12))
    return SH, MB


def s_break(S, T):
    """Inside a very small memory: five shelves of glass words; the middle one cracks, tips, and its words roll away, jump over the edge and pour past us into the dark."""
    P.air("arc40", .8)
    st = O.stars(300, 125, 60., .6)
    K.light("AREA", (-2.0, -.6, 3.6), 190, (1, .84, .56), 1.4, (0, 3.2, 1.3))
    K.light("AREA", (2.4, .2, 1.4), 90, (.60, 1, .70), 1.2, (0, 3.2, 1.2))
    SH, MB = shelves()
    P2 = K.empty("shb", (0, 3.2, 1.30))
    gm = mat("s_shg", (.045, .19, .10), .4, coat=.6)
    for o in O.under(SH[2]):
        o.hide_render = True
    HL = [K.empty("hlf", (s * 1.7, 3.2, 1.30)) for s in (-1, 1)]
    for s, e in zip((-1, 1), HL):
        hb(gm, e, (-s * .85, 0, 0), (.85, .17, .022), bevel=.008)
        hb(O.BRASS(), e, (-s * .85, -.175, .012), (.85, .006, .018), bevel=0)
    CH = [hb(gm, None, (0, 0, -9), (.035, .03, .018), (i, i * 2, 0), .004) for i in range(8)]
    g = np.random.default_rng(6).random((13, 4))

    def anim(t, lt, u):
        st(t)
        tb = 1.05                                               # seconds till it breaks
        q = max(0, lt - tb)
        an = .62 * min(1, 5 * q * q) + .05 * math.exp(-4 * q) * math.sin(18 * q)
        sh = .015 * math.sin(50 * t) * (lt > tb - .5) * (q == 0)
        HL[0].rotation_euler.y, HL[1].rotation_euler.y = an + sh, -an - sh
        k = 0
        for o, j, x in MB:
            z = .30 + .50 * j + .114
            if j != 2:
                o.location = (x, 3.2, z)
                o.rotation_euler = (0, 0, 0)
                continue
            i = k
            k += 1
            s = -1 if x < 0 else 1
            d = max(0, q - .10)
            r0 = 1.7 - abs(x)
            r_ = r0 + .5 * 9.8 * math.sin(.62) * d * d * .5
            if r_ < 1.62:
                p = Vector((s * 1.7 - s * r_ * math.cos(an), 3.2, 1.30 - r_ * math.sin(an) + .114))
            else:
                t1 = math.sqrt(max(0, (1.62 - r0) / (.25 * 9.8 * math.sin(.62))))
                f = d - t1
                p = Vector((-s * (.02 + .5 * f * (.4 + g[i, 0])) + s * .10, 3.2 - f * (2.2 + 2.2 * g[i, 1]), 1.30 - 1.62 * math.sin(.62) + .114))
                z1 = p.z
                y_ = z1 + (1.0 + .8 * g[i, 2]) * f - 2.6 * f * f
                p.z = y_
            o.location = p
            o.rotation_euler = (9 * d, 5 * d, 0)
        for i, o in enumerate(CH):
            o.location = (.04 * (i - 4), 3.0 - 1.1 * q, 1.30 + (1.1 + .2 * i) * q - 3 * q * q) if q > 0 else (0, 0, -9)
            o.rotation_euler = (9 * t + i, 7 * t, i)
        dolly(u, (.85, -.55, 1.55), (-.45, -.75, .95), (0, 3.2, 1.25), (0, 3.2, 1.10), 23, (.07, -.06))
        return {}
    return anim


def s_tractor(S, T):
    """Burghi with tool box, ladder and a bent chimney pipe drives a tiny tractor along the Milky Way at walking pace; a snail with a letter overtakes him."""
    st = S0.night(1500, 126)
    S0.sunlight((-.5, .66, -.45), 2.8)
    keylight(1.2, (0, 3.2, 1.0))
    g = np.random.default_rng(12)
    n = 900
    RDt = W.Dots(n, (.86, .72, .42), .35, "s_mwy")
    q = g.random((n, 4))
    TR = K.empty("trc", (0, 0, 0))
    gr = mat("s_trg", (.10, .28, .08), .35, coat=.8)
    hb(gr, TR, (.34, 0, .46), (.34, .15, .15), bevel=.03)
    hb(gr, TR, (-.16, 0, .36), (.26, .20, .07), bevel=.03)
    for s in (-1, 1):
        ball(glow("s_hdl", (1, .80, .44), 3.), TR, (.68, s * .10, .50), .038)
    EX = V.lathe("exh", [(.022, 0), (.022, .30), (.036, .32), (.030, .40), (0, .40)], S0.INK(), TR, n=30)
    EX.location = (.46, .02, .60)
    WH = []
    for x, y, r_, w_ in ((-.22, -.30, .33, .085), (-.22, .30, .33, .085), (.48, -.22, .19, .06), (.48, .22, .19, .06)):
        e = K.empty("twh", (x, y, r_), TR)
        ring(Q.RUBBER(), e, (0, 0, 0), r_ - w_, w_, (PI / 2, 0, 0))
        cyl(U.SAFF(), e, (0, 0, 0), r_ * .52, .05, (PI / 2, 0, 0), 40, .01)
        for i in range(12):
            a = 2 * PI * i / 12
            hb(Q.RUBBER(), e, (r_ * math.cos(a), 0, r_ * math.sin(a)), (.020, w_ * .8, .030), (0, -a, .3), .004)
        WH.append((e, r_))
    K.tube("stw", [(.02, 0, .52), (-.06, 0, .82)], .015, S0.INK(), TR)
    ring(S0.INK(), TR, (-.07, 0, .84), .11, .013, (0, -.35, 0))
    LD = K.empty("ldr", (-.45, .16, .95), TR)
    for s in (-1, 1):
        cyl(S0.WALN(2), LD, (0, s * .10, 0), .015, 1.9, (0, PI / 2 - .12, 0))
    for i in range(7):
        cyl(S0.WALN(2), LD, (-.78 + .26 * i, 0, .095 - .032 * i), .011, .20, (PI / 2, 0, 0))
    hb(S0.TOM(), TR, (-.52, -.02, .54), (.14, .18, .10), bevel=.02)
    b = S0.burghi()
    SNL = K.empty("snl", (0, 0, 0))
    K.tube("snl", [(-.26, 0, .035), (-.05, 0, .05), (.14, 0, .06), (.22, 0, .15)], .050, U.SAFF(), SNL, [.3, 1.1, 1.1, .95])
    for i in range(3):
        ring(S0.TOM() if i % 2 else mat("s_shl", (.36, .17, .06), .4, coat=.7), SNL, (-.04, 0, .20), (.125, .075, .025)[i], (.050, .042, .034)[i], (PI / 2, 0, 0))
    import sea5 as Z5
    for s in (-1, 1):
        K.tube("snh", [(.21, s * .03, .17), (.25, s * .05, .27)], .010, U.SAFF(), SNL)
        ball(S0.CREAM(), SNL, (.255, s * .055, .285), .024)
        ball(S0.INK(), SNL, (.272, s * .064 - .008, .287), .011)
    LTR = S0.letter(SNL, (-.04, .0, .40), .55, 1)
    SM_ = S0.Smoke(12, (.66, .54, .36), 5, "s_exs")

    def anim(t, lt, u):
        st(t)
        x = lerp(-.55, -.05, u)
        RDt.set(np.stack([-7 + 14 * q[:, 0], 1.8 + 3.4 * q[:, 1], -.10 + .08 * q[:, 2] - .12 * np.abs(q[:, 1] - .45) + .0 * q[:, 0]], 1), .010 + .030 * q[:, 3] ** 3)
        jt = .012 * math.sin(41 * t)
        TR.location, TR.rotation_euler = (x, 3.3, jt), (0, .015 * math.sin(33 * t), .0)
        for e, r_ in WH:
            e.rotation_euler.y = x / r_
        bu(T, t, lt, b, x - .24, 3.3, .55, z=.36 + jt, look=(.3 if u < .45 else .9, -.1 if u < .45 else -.6), wide=.6 + .6 * (u > .5), brow=.6, tilt=.03 * math.sin(33 * t), arms=(1.45, 1.55), blink=lt - 1.3)
        SNL.location, SNL.rotation_euler = (lerp(-1.75, 1.35, u ** .9), 2.35, .0 + .012 * math.sin(9 * t)), (0, 0, -.05)
        SNL.scale = (1.15 * (1 + .07 * math.sin(9 * t)), 1.15, 1.15)
        P_, R_ = [], []
        for i in range(12):
            f = (i / 12 + .9 * t) % 1
            P_.append((x + .46 + .25 * f + .05 * math.sin(5 * i), 3.35, 1.02 + 1.15 * f))
            R_.append(.02 + .075 * f * (1 - f) * 3)
        SM_.set(np.array(P_), np.array(R_))
        dolly(u, (.95, -1.25, .55), (-.40, -1.35, 1.05), (-.10, 3.2, .78), (.05, 3.1, .80), 23, (.07, -.05))
        return {}
    return anim


def s_move(S, T):
    """Ziad at the window of the post office turns a crank; a brass grabber arm, folded like scissors, reaches out link after link through the stars to the far shelves and sets one word, two words, in the free places."""
    P.air("nit40", 1.)
    st = O.stars(1100, 127, 70., 1.)
    keylight(1.1, (-1.0, 2.6, 1.2))
    K.light("AREA", (2.2, 1.6, 3.), 90, (1, .84, .56), 1., (1.9, 5.0, 1.2))
    U.planks(1.6, 3.6, 3., 0)
    z = S0.ziad((-1.12, 2.75, 0), .55)
    CKB = K.empty("ckb", (-.60, 2.45, 0))
    hb(S0.WALN(1), CKB, (0, 0, .42), (.17, .15, .42), bevel=.02)
    CK_ = K.empty("ckk", (0, -.19, .78), CKB)
    cyl(O.BRASS(), CK_, (0, .02, 0), .13, .03, (PI / 2, 0, 0), 50, .006)
    K.tube("ckk", [(0, 0, 0), (.13, 0, 0), (.13, -.09, 0)], .016, O.BRASS(), CK_)
    ball(S0.TOM(), CK_, (.13, -.10, 0), .032)
    N = 9
    LK = [[hb(O.BRASS(), None, (0, 0, 0), (.27, .012, .022), bevel=.008) for _ in range(2)] for _ in range(N)]
    PV = [cyl(S0.TOM(), None, (0, 0, 0), .026, .06, (PI / 2, 0, 0), 24, .004) for _ in range(N + 1)]
    JW = [K.tube("jaw", [(0, 0, 0)] * 6, .018, O.BRASS(), None) for _ in range(2)]
    gm = mat("s_shg", (.045, .19, .10), .4, coat=.6)
    SX, SY = 2.45, 6.0
    for s in (-1, 1):
        cyl(O.BRASS(), None, (SX + s * .85, SY, 1.55), .026, 2.5)
        ball(GOLD(), None, (SX + s * .85, SY, 2.85), .05)
    for j in range(4):
        hb(gm, None, (SX, SY, .55 + .62 * j), (.85, .16, .020), bevel=.008)
    MB = marbles(20, .105, 5)
    k = 0
    for j in range(4):
        for i in range(6):
            if (j == 2 and i in (0, 1)) or (j == 0) or k >= 18:
                continue
            MB[k].location = (SX - .65 + .26 * i, SY, .55 + .62 * j + .125)
            k += 1
    for o in MB[k:-2]:
        o.location = (0, 0, -9)
    CA = MB[-2:]

    def anim(t, lt, u):
        st(t)
        ph = seg(u, .02, .98) * 2
        i = min(1, int(ph))
        f = ph - i
        go = ease(seg(f, 0, .48))
        bk = ease(seg(f, .62, 1.)) * (i == 0)
        ex = go * (1 - bk)
        a0 = Vector((-.42, 2.55, 1.12))
        tg = Vector((SX - .65 + .26 * i, SY - .02, .55 + .62 * 2 + .30))
        st0 = Vector((.10, 2.95, 1.30))
        e = st0.lerp(tg, ex)
        e.z += .16 * math.sin(PI * ex)
        d = e - a0
        L_ = d.length
        th = math.acos(min(1, L_ / N / .54))
        ax = d.normalized()
        yw, pt = math.atan2(ax.y, ax.x), -math.asin(ax.z)
        for q in range(N):
            c = a0 + ax * (L_ * (q + .5) / N)
            for s, o in zip((-1, 1), LK[q]):
                o.location = c + Vector((0, -.014 * s, 0))
                o.rotation_euler = (0, pt + s * th, yw)
        for q in range(N + 1):
            PV[q].location = a0 + ax * (L_ * q / N)
        held = f < .52
        op = .055 if not held else .115
        for s, o in zip((-1, 1), JW):
            A.pts(o, [tuple(e + Vector((s * op * math.sin(PI * .9 * r_ / 5), 0, -.25 * r_ / 5 + .02))) for r_ in range(6)])
        for r_, o in enumerate(CA):
            home = Vector((SX - .65 + .26 * r_, SY, .55 + .62 * 2 + .125))
            o.location = home if r_ < i or (r_ == i and not held) else (e - Vector((0, 0, .15)) if r_ == i else Vector((0, 0, -9)))
        CK_.rotation_euler.y = -14 * ex
        c = Vector((-.60, 2.26, .78)) + Vector((.13 * math.cos(14 * ex), -.10, .13 * math.sin(14 * ex)))
        zi(T, t, z, (.36, -.36, .84 + .10 * math.sin(14 * ex), .6, .7), (-.34, -.18, .98, .3, .4), 1, yaw=.35, pitch=.0, lean=.05, brows=.5, blink=lt - 1.2)
        dolly(u, (-1.35, -1.1, 1.45), (.10, -1.55, 1.85), (.35, 3.6, 1.20), (.75, 3.8, 1.35), 21, (-.06, .05))
        return {}
    return anim


def s_duster(S, T):
    """Burghi leans from the edge of the deck, a feather duster on a pole of thirty broomsticks in his claws, and dusts, far far away, the small postman, who sneezes; the pole bends like a fishing rod."""
    st = S0.night(1400, 128)
    S0.sunlight((-.5, .66, -.42), 2.4)
    keylight(1.2, (-.9, 2.6, 1.2))
    U.planks(1.6, 3.6, 2.2, 0)
    bpy.context.view_layer.update()
    b = S0.burghi()
    PO = K.tube("pol", [(0, 0, 0)] * 30, .020, S0.WALN(2), None, list(np.linspace(1.3, .6, 30)))
    KN = [ring((S0.TOM(), U.SAFF())[i % 2], None, (0, 0, 0), .026, .010) for i in range(9)]
    FE = []
    for i in range(26):
        FE.append(K.tube("fth", [(0, 0, 0)] * 6, .050, (U.SAFF(), S0.TOM(), mat("s_fgr", (.10, .30, .12), .8))[i % 3], None, [.3, .9, 1.1, 1., .7, .2]))
    v = Postman(True, s=.95)
    K.light("POINT", (1.6, 6.6, 3.0), 60, (1, .84, .56), .3)
    dr = W.Dots(200, (.70, .56, .32), .15, "s_dsd")
    g = np.random.default_rng(3).random((200, 4))
    r = np.random.default_rng(7).random((26, 3))

    def anim(t, lt, u):
        st(t)
        sw = math.sin(7 * t)
        sn = math.sin(PI * seg(u, .66, .80))
        v.E.location, v.E.rotation_euler = (2.25, 8.0, .75 + .05 * math.sin(2 * t) + .10 * sn), (0, -.10 * sn, -.35)
        v.pose(t, go=2 * t, look=(-.4, .6), wide=.7 - .9 * sn, lids=.9 * sn, brow=.6, blink=lt - .9, smile=.2, dish=(.25 * sn, .05 * sw))
        a = Vector((-1.02, 2.35, 1.12 + .03 * sw))
        e = Vector((2.0 + .22 * sw, 7.7, 2.62 + .06 * math.cos(7 * t)))
        m_ = (a + e) / 2 + Vector((0, 0, .62 + .10 * sw))
        pts = [S0._bez(a, m_, e, i / 29) for i in range(30)]
        A.pts(PO, pts)
        for i, o in enumerate(KN):
            p, q = Vector(pts[2 + 3 * i]), Vector(pts[3 + 3 * i])
            o.location = p
            o.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler()
        for i, o in enumerate(FE):
            d = Vector((r[i, 0] - .5, -(r[i, 1] * .6), r[i, 2] - .75)).normalized()
            A.pts(o, [tuple(e + d * (.45 * k_ / 5) + Vector((-.10 * sw * (k_ / 5) ** 2, 0, -.12 * (k_ / 5) ** 2))) for k_ in range(6)])
        f = (g[:, 0] + .7 * t) % 1
        dr.set(np.array(e) + np.stack([.9 * (g[:, 1] - .5) * (1 + f), -.5 * g[:, 2], -.2 - .9 * f * g[:, 3]], 1), .012 * (1 - f))
        bu(T, t, lt, b, -1.15, 2.55, .55, z=.12, look=(.8, .4), wide=.7, brow=.7, tilt=.06 * sw - .06, arms=(1.75 + .1 * sw, 1.75 + .1 * sw), blink=lt - 1.2)
        dolly(u, (-1.45, -1.0, 1.05), (-.05, -1.45, 1.55), (.20, 4.2, 1.35), (.45, 4.2, 1.48), 21, (-.07, .06))
        return {}
    return anim
