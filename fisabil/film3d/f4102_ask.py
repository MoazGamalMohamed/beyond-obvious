"""FILM 41, scene 2: a question mark.

Lines: 0 Z she drew a question mark! what do you want, Lady Lawlab? | 1 B Lawlab (spiral)?! that is MY family's name! | 2 Z she wants to see her cradle... before she dies! | 3 B easy! where was she born? let us ask her mother! | 4 Z nobody knows! people have searched for more than two thousand years! | 5 B two thousand years?! did they ask at the hospital?! | 6 Z no eggs... no little ones... no wedding! nobody saw a thing! | 7 B then WE shall find it! come, cousin! | 8 Z we start with the cleverest man of the ancient world!"""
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
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "BBC Wildlife"), (6, 6, "BBC Wildlife")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_reads)), dict(t0=w(1) - .3, f=live(s_family)), dict(t0=w(2) - .3, f=live(s_cradle)), dict(t0=w(3) - .3, f=live(s_mama)),
            dict(t0=w(4) - .3, f=live(s_ages)), dict(t0=w(5) - .3, f=live(s_ward)), dict(t0=w(6) - .3, f=live(s_empty)), dict(t0=w(7) - .3, f=live(s_coach)),
            dict(t0=w(8) - .3, f=live(s_gate))]


def _night(k=1., tgt=(0, 3, 1.), houses=((-4.6, 9., .5, 0), (4.4, 10., -.45, 1), (-7.8, 14, .4, 2), (1.2, 16., .05, 0), (8., 15., -.5, 2)), blades=2000, h=.22, mn=(-9, 42, 13)):
    S0.green(k, blades=blades, tgt=tgt, h=h)
    for x, y, r, c in houses:
        S0.cottage((x, y, 0), 1.25, r, c)
    S0.moon(mn, 2.4)
    keylight(.95 * k, tgt)


def s_reads(S, T):
    """We look through the bow of the living question mark at Ziad, who squats in the grass and scratches his chin; she nods with her whole body."""
    _night(1.05, houses=((4.4, 9., -.45, 1), (-5.2, 11, .4, 2), (1.2, 16., .05, 0)))
    z = S0.ziad()
    e = Eel(r=.070)
    PB = ball(S0.CREAM(), None, (-.52, 2.0, .09), (.075, .070, .065))

    def anim(t, lt, u):
        bw = .05 * math.sin(3.4 * t)
        q = S0.sign("ask", (-.52, 2.0, .12), 1.10, wob=.006, t=t)
        q[:, 0] += bw * (q[:, 2] / 1.3) ** 2
        e.put(q, t, look=(.8, .0), wide=.6, yaw=.45, tilt=.10 * math.sin(3.4 * t), blink=lt - 1.0, brow=.5)
        PB.location.z = .075
        z.location = (.55, 2.95, -.30)
        zi(T, t, z, (.10, -.36, 1.30 + .015 * math.sin(8 * t), .1, .4), (-.36, -.44, 1.02 + .05 * math.sin(3 * t), -.3, .2), ease(seg(u, .05, .25)), yaw=-.42, pitch=.08, tilt=.12 * math.sin(1.3 * t), brows=.7, blink=lt - .7)
        dolly(u, (-1.25, -.05, .75), (-.20, -.25, 1.10), (.05, 2.6, .92), (.05, 2.6, 1.05), 24, (-.05, .05))
        return {}
    return anim


def s_family(S, T):
    """Burghi, moved to tears, holds the family album: his grandfather the corkscrew, his aunt the staircase, his cousin the snail shell, all in gold frames on a branch; the lady curls into a perfect spiral among them."""
    _night(.9, houses=((-5., 9., .5, 0), (5., 11., -.45, 1)), blades=1200)
    b = S0.burghi()
    e = Eel(r=.050)
    K.tube("bra", [(-2.4, 3.1, 2.35), (-1.0, 3.0, 2.28), (.6, 3.1, 2.40), (2.6, 3.2, 2.30)], .045, S0.WALN(1), None, [1.2, 1, .9, .5])
    FR = []
    for i, x in enumerate((-1.55, -.78, 1.42)):
        E = K.empty("frm", (x, 3.0, 2.2))
        K.tube("frs", [(-.10, 0, -.18), (0, 0, .10), (.10, 0, -.18)], .006, S0.CREAM(), E)
        hb(mat("e_bkf", (.12, .16, .075), .9), E, (0, .01, -.52), (.27, .012, .34))
        for a, c in (((0, -.18), (.30, .030)), ((0, -.86), (.30, .030)), ((-.28, -.52), (.030, .36)), ((.28, -.52), (.030, .36))):
            hb(GOLD(), E, (a[0], -.01, a[1]), (c[0], .028, c[1]), bevel=.012)
        c = O.BRASS()
        if i == 0:                                                 # the corkscrew
            K.tube("fcs", [(.045 * math.cos(a), -.03 - .02 * math.sin(a), -.48 - .021 * a) for a in np.linspace(0, 15, 60)], .012, c, E)
            hb(S0.WALN(0), E, (0, -.03, -.40), (.14, .030, .035), bevel=.03)
            y_ = -.40
        elif i == 1:                                               # the winding stair
            for k_ in range(15):
                a = .62 * k_
                hb(c, E, (.075 * math.cos(a), -.05, -.79 + .034 * k_), (.075, .025, .012), (0, 0, .3 * math.sin(a)), .003)
            cyl(c, E, (0, -.045, -.54), .012, .50)
            y_ = -.27
        else:                                                      # the shell
            K.tube("fsh", [((.012 + .0135 * a) * math.cos(a), -.03, -.54 + (.012 + .0135 * a) * math.sin(a)) for a in np.linspace(0, 14.5, 80)], .022, mat("e_shl", (.62, .32, .085), .4, coat=.8), E, list(np.linspace(.4, 1.2, 80)))
            y_ = -.52
        import sea5 as Z5
        FR.append((E, Z5.eyes(E, .030, .034, -.085, y_)))
    PP = K.empty("alb", (0, 0, 0))
    HD = S0.even(S0.SIGN["spiral"], 90)

    def anim(t, lt, u):
        import sea5 as Z5
        for i, (E, ey) in enumerate(FR):
            E.rotation_euler.y = .06 * math.sin(2.2 * t + i)
            Z5.look(ey, .7 * math.sin(.9 * t + i), .1, .030, (lt - .8 - .7 * i) % 2.6, .4)
        bu(T, t, lt, b, -.20, 2.55, .10 + .25 * math.sin(1.4 * t), z=.05, look=(.3 * math.sin(1.4 * t), .2), wide=.9, brow=.9, tilt=.12 * math.sin(2.3 * t), arms=(.7 + .4 * abs(math.sin(3 * t)), 1.15 + .25 * math.sin(4 * t)), blink=lt - 1.4)
        q = HD - np.array((0, .66))
        a = -2.2 * lt * (1 - .5 * u)
        c, s = math.cos(a), math.sin(a)
        k = .80 * ease(seg(u, .0, .2)) + .001
        X_ = np.stack([.62 + k * (q[:, 0] * c - q[:, 1] * s), 2.70 + 0 * q[:, 0], 1.50 + k * (q[:, 0] * s + q[:, 1] * c)], 1)
        X_[:, 1] -= np.linspace(.16, 0, 90)
        e.put(X_[::1], t, look=(-.4, .1), wide=.6, blink=lt - 1.8, yaw=-.2, fin=.5)
        dolly(u, (.55, -.55, 1.05), (-.25, -.75, 1.45), (.05, 2.7, 1.25), (0, 2.7, 1.42), 23, (.05, -.05))
        return {}
    return anim


def s_cradle(S, T):
    """She lies in the air as a cradle made of herself, and in it, drawn by fireflies, sleeps a tiny light; behind it an hourglass as high as a house lets its last grains run."""
    P.air("nit41", .8)
    O.stars(700, 9, 50., 1.0)
    S0.K.mesh("trf", [(-30, -4, 0), (30, -4, 0), (30, 50, 0), (-30, 50, 0)], [(0, 1, 2, 3)], K.pbr("e_trf", (.050, .090, .028), .95, bump=.8, bscale=16), None)
    S0.grass(1500, ((-6, 6), (1.2, 12)), .3, 4, (.10, .18, .045))
    keylight(1.15, (0, 3, 1.2))
    e = Eel(r=.075)
    HG = K.empty("hgl", (1.75, 5.2, .1))
    V.lathe("hgl", [(.62, .10), (.60, .55), (.36, 1.0), (.055, 1.32), (.36, 1.64), (.60, 2.1), (.62, 2.54)], K.pbr("e_hgg", (.80, .84, .60), .05, coat=1., alpha=.16), HG, n=80)
    for z_ in (.05, 2.59):
        cyl(S0.WALN(1), HG, (0, 0, z_), .74, .10, bevel=.03)
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        cyl(S0.WALN(0), HG, (.67 * math.cos(a), .67 * math.sin(a), 1.32), .035, 2.5)
    sd = glow("e_snd", (1, .58, .13), .55)
    LO = V.lathe("hgs", [(.56, .0), (.54, .28), (.30, .56), (0, .74)], sd, HG, n=60)
    LO.location = (0, 0, .11)
    UP = V.lathe("hgs", [(0, .0), (.28, .26), (.30, .27), (0, .22)], sd, HG, n=60)
    UP.location = (0, 0, 1.38)
    ST = cyl(sd, HG, (0, 0, 1.05), .012, .60, bevel=0)
    D = W.Dots(70, (1, .74, .28), 2.6, "e_ffl")
    r = np.random.default_rng(12).random((70, 3))
    BB = ball(glow("e_bbl", (1, .80, .42), 1.5), None, (0, 0, 0), (.13, .08, .08))

    def anim(t, lt, u):
        sw = .16 * math.sin(1.7 * t)
        q = S0.sign("cradle", (0, 0, 0), 1., wob=.004, t=t)
        c, s = math.cos(sw), math.sin(sw)
        X_ = np.stack([-.42 + q[:, 0] * c + (q[:, 2] - 1.5) * s, 2.9 + q[:, 1], 1.75 - .12 - q[:, 0] * s + (q[:, 2] - 1.5) * c + .16], 1)
        e.put(X_, t, look=(-.4, -.5), wide=.2, lids=.25, yaw=-.35, tilt=-.15, nod=.15, blink=lt - 1.5, brow=.8, smile=.6)
        o = np.array((-.42 - .9 * s, 2.88, .62))
        BB.location = tuple(o + np.array((0, 0, .03 * math.sin(2 * t))))
        th = 6.28 * r[:, 0] + .9 * t * (r[:, 1] - .5) * 2
        D.set(np.stack([o[0] + (.18 + .5 * r[:, 1]) * np.cos(th), o[1] + .2 * np.sin(th), o[2] + .10 + .30 * np.sin(th + 9 * r[:, 2]) * r[:, 1]], 1), .006 + .007 * np.abs(np.sin(3 * t + 9 * r[:, 2])))
        UP.scale = (max(.05, 1 - .75 * u),) * 3
        ST.scale = (1 + .3 * math.sin(20 * t), 1, 1)
        dolly(u, (.45, -.75, .75), (-.35, -.60, 1.25), (.15, 3.2, 1.10), (.20, 3.2, 1.12), 23, (.05, -.04))
        return {}
    return anim


def s_mama(S, T):
    """Burghi bends head first into the well, only his wheel looks out, and calls for the mother; the echo comes back and blows his cap out; Ziad holds him by the wheel."""
    _night(1.0, blades=1500, houses=((-5.2, 9., .5, 2), (3.4, 9.6, -.3, 0), (7.4, 13, -.4, 1)))
    wl = S0.Well((0, 3.0, 0), roof=True)
    b, z = S0.burghi(hat=False), S0.ziad()
    CP = S0.cap(None, (0, 0, 0), 1., (.34, .17, .050))
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP
    e = Eel(r=.065)
    RG = [ring(glow("e_ech", (1, .74, .30), .9), None, (0, 2.55, 1), .2, .006, (.75, 0, 0)) for _ in range(4)]

    def anim(t, lt, u):
        k = ease(seg(u, .10, .30))
        wl.set(.4, .10)
        b_ = .05 * math.sin(22 * t) * seg(u, .62, .70) * (1 - seg(u, .85, .95))
        bu(T, t, lt, b, -.80 + .12 * k, 2.38 + .10 * k, 2.25, z=.34 * k, look=(.2, -.5), wide=.9, brow=.4, tilt=.04, nod=.35, arms=(1.1, 1.2), blink=lt - .4)
        b.rotation_euler.x = 1.15 * k + b_
        z.location = (.98, 2.55, 0)
        zi(T, t, z, (.02, -.52, 1.10 + .3 * k, .4, .4), (-.44, -.40, .98 + .10 * k, -.2, .4), ease(seg(u, .08, .30)), yaw=-.40, pitch=.15, lean=-.06 * k, brows=.8, tilt=-.08, blink=lt - 1.2)
        q = seg(u, .66, .98)
        CPE.location = (-.05 - .5 * q, 2.62 - .5 * q, 1.0 + 2.8 * q - 2.1 * q * q) if q > 0 else (-.05, 3.0, -1)
        CPE.rotation_euler = (0, -7 * q, 0)
        for i, o in enumerate(RG):
            f = seg(u, .60 + .05 * i, .92 + .05 * i)
            o.scale = (max(.001, .4 + 3.0 * f),) * 3
            o.location = (0, 2.85 - .9 * f, .9 + 1.5 * f)
            o.hide_render = not 0 < f < 1
        e.put(S0.even([(-1.18, 2.45, .62 + .02 * math.sin(3 * t)), (-1.22, 2.52, .40), (-1.35, 2.6, .10), (-1.0, 2.75, .07), (-.75, 2.35, .07), (-1.0, 2.1, .07), (-1.35, 2.15, .07)]), t, look=(.7, .2), wide=.5, yaw=.5, tilt=.10, blink=lt - .9, brow=.7)
        dolly(u, (.7, -.65, 1.35), (-.35, -.70, 1.05), (0, 2.8, .95), (-.05, 2.8, 1.10), 23, (.05, -.05))
        return {}
    return anim


def s_ages(S, T):
    """Two thousand years of people with lanterns walk round and round a hill like the thread of a screw: robes, hoods, tall hats, white coats; every one looks under his own stone; on the top a small bed is empty."""
    P.air("nit41", .8, (0, 6, 2))
    O.stars(600, 4, 60., 1.1)
    S0.moon((9, 46, 15), 2.6)
    th = np.linspace(0, 6 * PI, 420)
    HL = K.pbr("e_hil", (.085, .13, .035), .95, bump=.9, bscale=12, col2=(.20, .20, .055), cscale=2.)
    n, m = 120, 60
    v = []
    for j in range(m):
        f = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            g = ((a / (2 * PI)) + f * 3) % 1
            r = 3.4 * (1 - f) ** .85 + .35 + .12 * (abs(g - .5) < .2)
            v.append((r * math.cos(a), 7.2 + r * math.sin(a), 3.3 * f - .1))
    K.mesh("hil", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], HL, None)
    K.mesh("trf", [(-60, -4, -.1), (60, -4, -.1), (60, 80, -.1), (-60, 80, -.1)], [(0, 1, 2, 3)], K.pbr("e_trf", (.045, .080, .026), .95), None)
    keylight(1.3, (0, 6, 1.8))
    K.light("AREA", (-3, .5, 5), 420, (1, .82, .5), 2.4, (0, 7, 1.5)).visible_glossy = False
    cs = [mat("e_ag%d" % i, c, .85, bump=.3, bscale=30) for i, c in enumerate(((.78, .68, .46), (.46, .11, .030), (.60, .36, .08), (.055, .16, .095), (.26, .15, .06), (.80, .74, .56)))]
    sk = [mat("e_as%d" % i, c, .6, sss=.2) for i, c in enumerate(((.62, .36, .20), (.40, .21, .11), (.24, .12, .06)))]
    lg = glow("e_agl", (1, .64, .22), 7.)
    PP = []
    for i in range(26):
        e = K.empty("agp", (0, 0, 0))
        V.lathe("agp", [(.105, 0), (.10, .05), (.07, .22), (.05, .32), (0, .34)], cs[i % 6], e, n=24)
        ball(sk[i % 3], e, (0, 0, .40), .070)
        if i % 4 == 0:
            cyl(S0.INK(), e, (0, 0, .47), .085, .012, n=24)
            cyl(S0.INK(), e, (0, 0, .53), .050, .11, n=24)
        elif i % 4 == 1:
            K.prim("cone", "agh", cs[(i + 1) % 6], e, loc=(0, .02, .47), radius1=.075, radius2=.0, depth=.16, vertices=24)
        elif i % 4 == 2:
            ball(S0.CREAM(), e, (0, -.045, .355), (.045, .030, .065))
        K.tube("aga", [(.05, -.02, .27), (.12, -.08, .24), (.16, -.12, .30)], .016, cs[i % 6], e)
        ball(lg, e, (.16, -.125, .25), (.022, .022, .032))
        PP.append(e)
    CR = M.cradle(None, .8)
    CE = CR[0] if isinstance(CR, (tuple, list)) else CR
    CE.location = (0, 7.0, 3.32)

    def anim(t, lt, u):
        for i, e in enumerate(PP):
            f = (i / 26 + .012 * lt) % 1
            a = 6 * PI * f + .2
            r = 3.4 * (1 - f) ** .85 + .42
            e.location = (r * math.cos(a), 7.2 + r * math.sin(a), 3.3 * f - .06 + .03 * abs(math.sin(8 * t + i)))
            e.rotation_euler = (.12 * math.sin(4 * t + i), .08 * math.sin(8 * t + i), a + PI)
        CE.rotation_euler = (0, .10 * math.sin(2 * t), .2)
        dolly(u, (-1.6, -.6, 1.0), (1.2, .4, 2.9), (0, 7, 1.55), (0, 7.1, 1.9), 26, (-.05, .05))
        return {}
    return anim


def s_ward(S, T):
    """The night desk of a hospital for babies: Burghi has rung the bell; the nurse turns every card in her box, shrugs; behind the glass, a row of tiny buckets with bows, one is empty and has a question mark on it."""
    P.air("ktc40" if "ktc40" in A.SKY else "rom41", .85, (0, 3, 1.))
    K.mesh("flr", [(-6, -4, 0), (6, -4, 0), (6, 8, 0), (-6, 8, 0)], [(0, 1, 2, 3)], mat("e_flt", (.42, .36, .20), .25, coat=.8), None)
    for i in range(17):
        hb(mat("e_wl%d" % (i % 2), ((.16, .28, .13), (.20, .33, .16))[i % 2], .8), None, (-4 + .5 * i, 4.2, 1.8), (.25, .05, 1.8), bevel=.004)
    hb(S0.CREAM(), None, (.0, 4.1, 1.62), (1.95, .05, .62), bevel=.03)
    hb(mat("e_wdk", (.50, .38, .16), .6), None, (.0, 4.04, 1.62), (1.85, .02, .53), bevel=.01)
    BK = []
    for i in range(5):
        q = S0.bucket(None, (-1.44 + .72 * i, 3.86, 1.14), .95, False)
        for s in (-1, 1):
            ball((U.SAFF(), TOM())[i % 2], q, (s * .045, -.185, .20), (.045, .016, .030), (0, s * .3, 0))
        if i != 3:
            ball(mat("e_bbs%d" % (i % 3), ((.60, .35, .20), (.38, .20, .11), (.24, .12, .065))[i % 3], .6, sss=.2), q, (0, -.02, .335), (.095, .090, .095))
            for s in (-1, 1):
                K.tube("bbe", [(s * .035 - .020, -.108, .345), (s * .035, -.112, .337), (s * .035 + .020, -.108, .345)], .004, S0.INK(), q)
            ball(S0.CREAM(), q, (0, .02, .385), (.10, .095, .06))
        BK.append(q)
    U.number("؟" if False else "0", .24, TOM(), BK[3], (0, -.20, .06)).hide_render = True
    K.tube("bkq", [(BK[3].location.x + .55 * a * .2, 3.655, 1.33 + .55 * c * .2) for a, c in S0.even(S0.SIGN["ask"], 24)], .011, TOM(), None)
    ball(TOM(), None, (BK[3].location.x, 3.65, 1.318), .014)
    hb(S0.WALN(0), None, (0, 2.75, .48), (1.7, .28, .48), bevel=.03)
    hb(S0.CREAM(), None, (0, 2.75, .985), (1.78, .34, .03), bevel=.015)
    keylight(.75, (0, 2.8, 1.2))
    f = Z.folk("lady", (-.20, 3.25, .22), .15, 1.05)
    V.lathe("nrs", [(.20, 0), (.225, .10), (.17, .16), (0, .17)], S0.CREAM(), f.H, n=40).location = (0, .03, .40)
    b = S0.burghi()
    BX = K.empty("bxc", (-.20, 2.66, 1.02))
    hb(S0.WALN(1), BX, (0, 0, .07), (.30, .11, .07), bevel=.01)
    CD = [hb(S0.PAPER(i % 3), BX, (-.26 + .0275 * i, 0, .16), (.004, .095, .080), bevel=.001) for i in range(20)]
    e = Eel(r=.055)
    BL = S0.bucket(None, (-1.28, 2.62, 1.01), .8)

    def anim(t, lt, u):
        p = (3.6 * u) % 1
        for i, c in enumerate(CD):
            c.rotation_euler.y = .10 + .55 * math.tanh(9 * (i / 20 - p)) * .8
        f.pose(t, look=(.1, -.6 if u < .7 else .1), yaw=0, brow=-.1 + .7 * seg(u, .72, .8), blink=lt - 1.0, wide=.4, talk=0, a=(.34 if u < .72 else .52, -.46, .86 + (.04 * math.sin(16 * t) if u < .72 else .38)), b=(-.02 if u < .72 else -.52, -.50, .88 + (.04 * math.cos(16 * t) if u < .72 else .36)))
        bu(T, t, lt, b, 1.45, 2.10, -.75, z=.12, look=(-.6, .2), wide=.8, brow=.3, tilt=.08, arms=(1.35 + .2 * math.sin(8 * t), .7), blink=lt - .6)
        h = (-1.26, 2.52, 1.62 + .02 * math.sin(3 * t))
        e.put(S0.even([h, (-1.26, 2.58, 1.45), (-1.30, 2.62, 1.25), (-1.24, 2.70, 1.20), (-1.20, 2.62, 1.20), (-1.28, 2.55, 1.20), (-1.34, 2.62, 1.19)]), t, look=(.6, .0), wide=.5, yaw=.4, blink=lt - 1.6, brow=.5, tilt=.08 * math.sin(2 * t))
        dolly(u, (-.8, -.75, 1.45), (.40, -.60, 1.70), (-.05, 3.0, 1.30), (.0, 3.0, 1.36), 23, (-.04, .05))
        return {}
    return anim


def s_empty(S, T):
    """Three pedestals under three warm lamps in a dark hall: under one glass bell a nest without an egg, under the second a rattle without a child, under the third two small wedding hats without heads. Dust. A spider yawns."""
    P.air("drk40" if "drk40" in A.SKY else "nit41", 1.)
    U.planks(-2, 8, 6., 1)
    GB = K.pbr("e_jar", (.78, .86, .62), .04, coat=1., alpha=.13)
    for i, x in enumerate((-1.45, 0, 1.45)):
        y = 3.2 - .25 * (i == 1)
        S0.column((x, y, 0), 1.05, .20)
        V.lathe("bgl", [(.36, 0), (.36, .42), (.27, .66), (.0, .76)], GB, None, n=70).location = (x, y, 1.08)
        ball(GOLD(), None, (x, y, 1.86), .030)
        cyl(S0.WALN(1), None, (x, y, 1.07), .39, .035)
        lp = K.light("SPOT", (x, y - .8, 4.2), 800, (1, .80, .46), .08, (x, y, 1.2))
        lp.visible_glossy = False
        lp.data.spot_size, lp.data.spot_blend = .42, .5
    r = random.Random(4)
    for i in range(60):
        a = r.uniform(0, 6.28)
        K.tube("nst", [(-1.45 + .20 * math.cos(a + q_), 3.2 + .20 * math.sin(a + q_), 1.10 + r.uniform(0, .10)) for q_ in (0, .5, 1.)], .008, mat("e_nst", (.40, .24, .080), .9), None)
    RT = K.empty("rtl", (0, 2.95, 1.12))
    RT.rotation_euler = (0, 1.15, .3)
    cyl(S0.WALN(0), RT, (0, 0, .0), .014, .26)
    ball(TOM(), RT, (0, 0, .16), .060)
    ring(U.SAFF(), RT, (0, 0, .16), .062, .012)
    for s, c in ((-1, S0.INK()), (1, S0.CREAM())):
        cyl(c, None, (1.45 + s * .13, 3.15, 1.10), .105, .012)
        if s < 0:
            cyl(c, None, (1.45 + s * .13, 3.15, 1.18), .068, .16)
        else:
            for k_ in range(9):
                a = 2 * PI * k_ / 9
                ball(U.SAFF(), None, (1.58 + .07 * math.cos(a), 3.15 + .07 * math.sin(a), 1.13), .026)
            ball(c, None, (1.58, 3.15, 1.14), (.06, .06, .05))
    D = W.Dots(150, (1, .78, .44), .7, "e_dus")
    g = np.random.default_rng(2).random((150, 4))
    b = S0.burghi()
    z = S0.ziad()

    def anim(t, lt, u):
        D.set(np.stack([-2.4 + 4.8 * g[:, 0] + .1 * np.sin(.5 * t + 9 * g[:, 1]), 1.8 + 2. * g[:, 1], (3.2 * g[:, 2] - .06 * t) % 3.2], 1), .003 + .004 * g[:, 3])
        z.location = (-.72, 4.2, .0)
        zi(T, t, z, (.42, -.34, 1.12, .3, .2), (-.44, -.30, 1.10, -.3, .2), ease(seg(u, .1, .3)) * (.8 + .2 * math.sin(3 * t)), yaw=.5 * math.sin(1.5 * t), pitch=.1, brows=.5, blink=lt - 1.1)
        x = lerp(-1.1, 1.0, ease(u))
        bu(T, t, lt, b, x, 2.35, 3.14 - .5 * math.sin(2 * t) if False else .0 + .4 * math.sin(2 * t), z=.05, look=(.6 * math.sin(2 * t), .3), wide=.9, brow=.8, tilt=.10 * math.sin(3 * t), arms=(.6, 1.0), blink=lt - .8)
        dolly(u, (-1.3, -.85, 1.55), (.9, -.70, 1.30), (-.35, 3.2, 1.10), (.25, 3.2, 1.12), 23, (-.04, .05))
        return {}
    return anim


def s_coach(S, T):
    """Off they go: Burghi pushes the lady's coach out of the village at a gallop, a copper bath with a parasol and a lantern; water splashes, geese scatter, she holds her bonnet with her tail."""
    _night(1.1, blades=2200, houses=((-6.0, 9., .5, 0), (-2.0, 11., .1, 1), (2.4, 10.5, -.2, 2), (6.4, 9.5, -.45, 0), (10.4, 11., -.45, 1)))
    S0.K.mesh("pth", [(-20, 2.3, .012), (20, 2.3, .012), (20, 4.0, .012), (-20, 4.0, .012)], [(0, 1, 2, 3)], K.pbr("e_pth", (.42, .31, .14), .95, bump=.8, bscale=9), None)
    C_ = S0.TubCart(1.)
    b = S0.burghi()
    e = Eel(r=.075)
    HN = [L.hen((x, y, 0)) for x, y in ((1.1, 2.0), (1.7, 4.4), (.6, 4.6))]
    HE = [h[0] if isinstance(h, (tuple, list)) else h for h in HN]
    SP = W.Dots(60, (.62, .74, .44), .3, "e_spl")
    r = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        x = lerp(-1.9, .75, u ** .9)
        bp = .035 * abs(math.sin(11 * t))
        C_.set((x, 3.1, bp), 9 * u * 2.2, t, 0, .05 * math.sin(11 * t))
        S0.ride(C_, e, t, look=(.8, .1), wide=.9, yaw=1.0, tilt=.12 * math.sin(9 * t), blink=lt - 1.0, brow=.5, open_=.8)
        bu(T, t, lt, b, x - 1.35, 3.05, 1.15, z=.04 + .06 * abs(math.sin(10 * t)), look=(.4, .1), wide=.9, brow=-.2, tilt=-.10, nod=.05, arms=(1.35, 1.35), blink=lt - .6)
        for i, h in enumerate(HE):
            f = seg(u, .30 + .12 * i, .75 + .1 * i)
            y0 = (2.0, 4.4, 4.6)[i]
            h.location = ((1.1, 1.7, .6)[i] + .9 * f, y0 + (-.9, .8, .9)[i] * f, 1.4 * math.sin(PI * f) * .5 + .02 * abs(math.sin(14 * t)))
            h.rotation_euler = (0, .4 * math.sin(18 * t) * (f > 0), .4 + 2 * f)
        f = (r[:, 0] + 1.6 * t) % 1
        SP.set(np.stack([x + (r[:, 1] - .5) * .9 - .8 * f, 3.1 + (r[:, 2] - .5) * .8 * (1 + f), .95 + 1.1 * f - 1.7 * f * f], 1), .006 + .012 * r[:, 3])
        dolly(u, (-1.2, -.80, .75), (.65, -.65, 1.05), (-1.0, 3.0, .95), (.45, 3.0, 1.0), 22, (-.06, .05))
        return {}
    return anim


def s_gate(S, T):
    """A sunrise like an apricot over the road; at its end two marble columns, and between them, small, dark, a man in a robe holds something up to the light and frowns."""
    P.air("mud41", 1.0, (0, 6, 1.4))
    a, b_ = np.meshgrid(np.linspace(-26, 26, 90), np.linspace(-4, 48, 90))
    K.mesh("trf", np.stack([a, b_, .5 * np.sin(.35 * a + 2) * np.clip((b_ - 5) / 8, 0, 1) * np.clip(np.abs(a) / 3, 0, 1) + .12 * np.clip(b_ - 4, 0, 6)], -1).reshape(-1, 3), OK.grid(90, 90), K.pbr("e_dry", (.46, .33, .12), .95, bump=.8, bscale=12, col2=(.30, .30, .09), cscale=.8), None)
    for x, y, h, br in ((-1.25, 9.4, 3.6, 0), (1.25, 9.4, 3.6, 0), (-2.9, 10.4, 3.6, .5), (3.0, 10.6, 3.6, .8), (-4.6, 11.4, 3.6, .9)):
        S0.column((x, y, .62), h, .26, br)
    hb(S0.MARBLE(), None, (0, 9.4, 4.36), (1.85, .34, .16), bevel=.02)
    for i in range(9):
        x = -7 + 1.9 * i + (2.8 if i > 3 else 0)
        ball(mat("e_olv", (.16, .20, .060), .9, bump=1., bscale=16), None, (x, 13 + (i % 3), 2.0), (.8, .8, .65))
        cyl(S0.WALN(1), None, (x, 13 + (i % 3), 1.0), .08, 1.3)
    ball(glow("e_sun", (1, .56, .16), 2.6), None, (1.6, 40, 5.2), 2.6)
    keylight(.55, (0, 3, 1.))
    f = Z.folk("mason", (0, 9.2, .64), 0, 1.15)
    S0.robe(f, sash=mat("e_ssh", (.44, .13, .040), .9), wreath=True, beard=(.62, .56, .42))
    WM = K.tube("wrm", [(0, 0, 0)] * 12, .03, mat("e_skw", (.12, .135, .030), .3, coat=1.), None)
    C_, bb, z, e = S0.TubCart(.95), S0.burghi(), S0.ziad(), Eel(r=.070)

    def anim(t, lt, u):
        y = lerp(2.2, 4.0, u)
        gz = lambda q_: .12 * max(0, min(6, q_ - 4))                    # noqa: E731
        C_.set((-.80, y, gz(y) + .02 * abs(math.sin(8 * t))), 5 * u, t, PI / 2 - .22, 0)
        S0.ride(C_, e, t, look=(.2, .3), wide=.6, yaw=2.3, tilt=.08 * math.sin(3 * t), blink=9)
        bu(T, t, lt, bb, -.52, y - 1.25, 2.6, z=.02 + .03 * abs(math.sin(8 * t)), look=(.2, .3), wide=.6, arms=(1.35, 1.35), blink=lt - 1.0)
        z.location = (.95, y - .35, gz(y))
        zi(T, t, z, None, (-.10, -.50, 1.42, .2, .1), ease(seg(u, .15, .40)), yaw=-.5, pitch=-.05, brows=.5, blink=lt - 1.2)
        z.rotation_euler.z = 2.6
        f.pose(t, look=(.4, .5), brow=-.8, wide=.2, lids=0 if False else 0, a=(.36, -.36, 1.45), b=(-.30, -.32, .86), blink=lt - 1.4) if False else f.pose(t, look=(.4, .5), brow=-.8, wide=.2, a=(.36, -.36, 1.45), b=(-.30, -.32, .86), blink=lt - 1.4)
        h = Vector((.40, 8.78, 2.32))
        A.pts(WM, [(h.x + .03 * math.sin(3 * t + i), h.y, h.z + .42 - .075 * i + .05 * math.sin(.8 * i)) for i in range(12)])
        dolly(u, (-1.1, -1.4, 1.35), (.25, -.35, 1.75), (0, 6, 1.45), (0, 7, 1.75), 24, (-.04, .04))
        return {}
    return anim
