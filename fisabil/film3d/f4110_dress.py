"""FILM 41, scene 10: the travelling dress.

Lines: 0 B you mean she must go back there?! she is an old lady! | 1 Z once in a lifetime! and she has a special travelling dress! | 2 B oh my! her colour has turned silver! | 3 Z and her eyes grow... to see in the deep! | 4 B like my eyes when I see the bill! | 5 Z and the strangest thing... her stomach disappears! | 6 B disappears?! and the sandwiches I made?! | 7 Z she will not eat one bite... to the end of the road! | 8 B no, madam! this is courage beyond the limit!"""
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
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_parlour)), dict(t0=w(1) - .3, f=live(s_wardrobe)), dict(t0=w(2) - .3, f=live(s_silver)), dict(t0=w(3) - .3, f=live(s_eyes)),
            dict(t0=w(4) - .3, f=live(s_bill)), dict(t0=w(5) - .3, f=live(s_shadow)), dict(t0=w(6) - .3, f=live(s_tower)), dict(t0=w(7) - .3, f=live(s_dinner)),
            dict(t0=w(8) - .3, f=live(s_leave))]


def _room(k=1., tgt=(0, 3, 1.1), wall=4.8, look="tri41", c=(.13, .22, .085), rug=True):
    """The lady's parlour at the bottom of the well: round stone wall, planks, a rug, a hanging lamp, a clock."""
    P.air(look, .75 * k, tgt)
    U.planks(-2, 6, 6., 0)
    for j in range(9):
        for i in range(17):
            a = -1.05 + 2.1 * (i + .5 * (j % 2)) / 16
            hb(S0.STONE((i * 3 + j) % 3), None, (5.0 * math.sin(a), wall - 5.0 + 5.0 * math.cos(a), .22 + .43 * j), (.31, .12, .20), (0, 0, -a), .05)
    if rug:
        cyl(mat("e_rug", (.40, .12, .040), .95, bump=.6, bscale=30), None, (0, 2.9, .008), 1.75, .014, (0, 0, 0), 80)
        ring(U.SAFF(), None, (0, 2.9, .012), 1.60, .018)
        ring(mat("e_rg2", (.10, .22, .08), .9), None, (0, 2.9, .012), 1.20, .018)
    keylight(.9 * k, tgt)


def _trunk(par=None, loc=(0, 0, 0), s=1.):
    """A small travelling trunk with brass corners; returns (E, lid) - the lid opens by rotation x."""
    E = K.empty("trk", loc, par)
    E.scale = (s,) * 3
    m = mat("e_trk", (.34, .13, .040), .6, coat=.5, bump=.4, bscale=20)
    for a in ((.40, .02, .17, 0, -.24), (.40, .02, .17, 0, .24)):
        hb(m, E, (0, a[4], .17), a[:3], bevel=.012)
    for x in (-.39, .39):
        hb(m, E, (x, 0, .17), (.02, .24, .17), bevel=.012)
    hb(m, E, (0, 0, .02), (.40, .24, .02), bevel=.005)
    L_ = K.empty("tkl", (0, .25, .34), E)
    hb(m, L_, (0, -.25, .05), (.41, .26, .05), bevel=.04)
    for x in (-.22, .22):
        hb(O.BRASS(), L_, (x, -.25, .052), (.03, .265, .055), bevel=.01)
        hb(O.BRASS(), E, (x, -.262, .17), (.03, .006, .17), bevel=.002)
    ring(O.BRASS(), L_, (0, -.52, .0), .05, .012, (PI / 2, 0, 0))
    return E, L_


def s_parlour(S, T):
    """At the bottom of the well is a parlour: the lady in a rocking chair, a shawl round her, knits; the ball of wool rolls away; Burghi stands before the door with spread arms and lets nobody out."""
    _room(1.)
    CH = K.empty("rkc", (-.62, 2.95, 0))
    w = S0.WALN(0)
    for s in (-1, 1):
        K.tube("rkr", [(-.62, s * .30, .16), (-.35, s * .30, .05), (0, s * .30, .02), (.35, s * .30, .05), (.62, s * .30, .14)], .030, S0.WALN(1), CH)
        for x in (-.28, .28):
            cyl(w, CH, (x, s * .28, .25), .024, .45)
        K.tube("rka", [(-.30, s * .32, .78), (0, s * .33, .80), (.32, s * .32, .74)], .030, S0.WALN(1), CH)
        cyl(w, CH, (.28, s * .31, .60), .018, .28)
        K.tube("rkb", [(-.28, s * .28, .45), (-.36, s * .28, .95), (-.46, s * .28, 1.42)], .030, w, CH)
    hb(w, CH, (0, 0, .47), (.32, .31, .025), bevel=.012)
    for i in range(5):
        hb(w, CH, (-.30 - .035 * i, 0, .60 + .19 * i), (.014, .27, .045), (0, -.18, 0), .008)
    ball(TOM(), CH, (-.18, 0, .56), (.22, .27, .10))
    e = Eel(r=.082)
    SW = [K.tube("shw", [(0, 0, 0)] * 8, .045, mat("e_shw%d" % (i % 2), ((.62, .16, .035), (.70, .46, .08))[i % 2], .95, bump=.7, bscale=60), None) for i in range(4)]
    ND = [cyl(O.BRASS(), None, (0, 0, 0), .010, .46) for _ in range(2)]
    KN = K.mesh("knt", [(0, 0, 0)] * 80, OK.grid(8, 10), mat("e_knt", (.60, .42, .10), .95, bump=.9, bscale=70), None)
    WB = ball(mat("e_knt", (.60, .42, .10), .95, bump=.9, bscale=70), None, (0, 0, 0), .13)
    YN = K.tube("yrn", [(0, 0, 0)] * 12, .008, mat("e_knt", (.60, .42, .10), .95), None)
    hb(S0.WALN(1), None, (1.45, 4.30, 1.05), (.52, .06, 1.05), bevel=.02)
    ball(O.BRASS(), None, (1.12, 4.20, 1.0), .05)
    U.Lantern
    b, z = S0.burghi(), S0.ziad()
    K.light("POINT", (-1.5, 2.4, 1.9), 30, (1, .68, .30), .12).visible_glossy = False

    def anim(t, lt, u):
        rk = .10 * math.sin(2.2 * t)
        CH.rotation_euler = (0, rk, -.35)
        bpy.context.view_layer.update()
        M_ = CH.matrix_world

        def c(x, y, z_):
            return tuple(M_ @ Vector((x, y, z_)))
        e.put(S0.even([c(.08, 0, 1.36), c(-.06, 0, 1.12), c(-.14, 0, .85), c(-.10, 0, .62), c(.12, .02, .56), c(.36, .06, .46), c(.44, .06, .22), c(.62, .02, .08), c(.88, .0, .05)]), t, look=(.7, -.3 + .5 * seg(u, .3, .4)), wide=.4, yaw=.65, tilt=-.08, blink=lt - 1.2, brow=.7, smile=1.2)
        for i, o in enumerate(SW):
            z_ = 1.10 - .10 * i
            A.pts(o, [c(-.09 + (.10 + .022 * i) * math.cos(a) - .012 * i, (.12 + .030 * i) * math.sin(a), z_ - .05 * math.cos(a)) for a in np.linspace(-PI, PI, 8)])
        k = math.sin(9 * t)
        p = Vector(c(.36, -.10, .92))
        for i, o in enumerate(ND):
            o.location = p + Vector((.03 * k * (1 if i else -1), -.05, .02))
            o.rotation_euler = (.3, (.75 + .15 * k) * (1 if i else -1), 0)
        A.put(KN, np.array([tuple(p + Vector((.030 * (i - 3.5), -.05 - .012 * math.sin(2 * t + j), -.045 * j + .006 * math.sin(3 * i)))) for j in range(10) for i in range(8)]))
        q = ease(seg(u, .10, .85))
        WB.location = (lerp(.10, .95, q), 2.25 - .15 * q, .13)
        WB.rotation_euler = (0, 7 * q, 0)
        p1 = WB.location
        A.pts(YN, [tuple(Vector((p.x, p.y - .05, p.z - .42)).lerp(p1, j / 11) - Vector((0, 0, .30 * math.sin(PI * j / 11)))) if j < 11 else tuple(p1) for j in range(12)])
        for v_ in (0,):
            pass
        bu(T, t, lt, b, 1.28, 3.55, -.30, z=0, look=(-.5, -.1), wide=.9, brow=-.3 + 1.1 * seg(u, .5, .6), tilt=.05 * math.sin(3 * t), arms=(1.35, 1.35), blink=lt - 1.0)
        z.location = (-1.85, 3.55, 0)
        zi(T, t, z, (.34, -.36, 1.08, .2, .2), (-.24, -.40, 1.06, -.2, .2), ease(seg(u, .5, .7)), yaw=.5, brows=.5, tilt=.10, blink=lt - .7)
        dolly(u, (-.75, -.45, 1.15), (.45, -.35, 1.45), (.0, 3.0, 1.02), (.15, 3.0, 1.05), 23, (-.05, .05))
        return {}
    return anim


def s_wardrobe(S, T):
    """A wardrobe as high as the room; its doors swing open by themselves, warm light pours out, inside, on a stand, a long narrow silver dress of scales; moths and coat hangers; Ziad bows like a tailor."""
    _room(.62, rug=False)
    WR = K.empty("wrb", (.25, 4.05, 0))
    hb(S0.WALN(1), WR, (0, .38, 1.30), (.90, .04, 1.30), bevel=.01)
    for x in (-.92, .92):
        hb(S0.WALN(1), WR, (x, 0, 1.30), (.04, .42, 1.30), bevel=.015)
    for z_ in (.04, 2.62):
        hb(S0.WALN(0), WR, (0, 0, z_), (1.02, .48, .06), bevel=.02)
    V.lathe("crw", [(0, .36), (.10, .33), (.32, .20), (.75, .06), (.98, 0)], S0.WALN(0), WR, n=60, sx=1., sy=.35).location = (0, 0, 2.66)
    cyl(O.BRASS(), WR, (0, 0, 2.35), .02, 1.8, (0, PI / 2, 0))
    hb(glow("e_wrl", (1, .64, .24), .55), WR, (0, .33, 1.3), (.86, .01, 1.24), bevel=0)
    DR = []
    for s in (-1, 1):
        E = K.empty("dor", (s * .93, -.42, 0), WR)
        hb(S0.WALN(0), E, (-s * .46, 0, 1.30), (.45, .03, 1.24), bevel=.015)
        for z_ in (.72, 1.85):
            hb(S0.WALN(1), E, (-s * .46, -.035, z_), (.32, .012, .44), bevel=.02)
        ball(O.BRASS(), E, (-s * .84, -.07, 1.30), .045)
        DR.append((E, s))
    HN = []
    for i, x in enumerate((-.66, -.48, .50, .68)):
        E = K.empty("hng", (x, 0, 2.33), WR)
        K.tube("hgh", [(0, 0, .02), (.03, 0, .0), (.0, 0, -.06), (0, 0, -.10)], .008, O.BRASS(), E)
        K.tube("hgb", [(0, -.15, -.18), (0, 0, -.10), (0, .15, -.18)], .015, S0.WALN(0), E)
        HN.append(E)
    sc = mat("e_scl", (.62, .60, .46), .28, coat=.8, metal=.65)
    DS = K.empty("drs", (0, -.05, 0), WR)
    n, m = 26, 20
    PS_ = []
    for j in range(n):
        q = j / (n - 1)
        r_ = .13 + .05 * math.sin(PI * q) - .07 * q ** 3
        for i in range(m):
            a = 2 * PI * (i + .5 * (j % 2)) / m
            PS_.append((r_ * math.cos(a), r_ * math.sin(a), 2.0 - 1.55 * q, a))
    for i, (x, y, z_, a) in enumerate(PS_):
        o = ball(sc, DS, (x, y, z_), (.030, .010, .048), (.25, 0, a + PI / 2))
    cyl(O.BRASS(), DS, (0, 0, .28), .022, .5)
    cyl(O.BRASS(), DS, (0, 0, .13), .20, .03, (0, 0, 0), 50)
    ball(S0.CREAM(), DS, (0, 0, 2.06), (.07, .07, .06))
    K.light("POINT", (.25, 3.55, 2.2), 45, (1, .74, .36), .12).visible_glossy = False
    MO = []
    for i in range(7):
        E = K.empty("mth", (0, 0, 0))
        w2 = []
        ball(mat("e_mth", (.62, .50, .28), .95), E, (0, 0, 0), (.012, .028, .012))
        for s in (-1, 1):
            w_ = K.empty("mw", (0, 0, 0), E)
            ball(mat("e_mth", (.62, .50, .28), .95), w_, (s * .035, 0, 0), (.034, .026, .003))
            w2.append((w_, s))
        MO.append((E, w2))
    z, b, e = S0.ziad(), S0.burghi(), Eel(r=.08)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .32))
        for E, s in DR:
            E.rotation_euler.z = s * -1.95 * k * (1 + .02 * math.sin(5 * t)) * -1 * -1
        DS.rotation_euler.z = .8 * t
        for i, E in enumerate(HN):
            E.rotation_euler.x = .25 * math.sin(3 * t + i) * k
        for i, (E, w2) in enumerate(MO):
            q = max(0, lt - .35 - .1 * i)
            a = 1.6 * q + i
            E.location = (.25 + (.2 + .22 * q) * math.cos(a + 2 * i), 3.6 - .35 * min(q, 2.5), 1.3 + .22 * i * min(1, q) + .3 * math.sin(1.4 * a)) if q > 0 else (0, 9, -5)
            E.rotation_euler = (.5, 0, a)
            for w_, s in w2:
                w_.rotation_euler.y = s * .9 * math.sin(24 * t + i)
        z.location = (1.62, 3.05, 0)
        bw = math.sin(PI * seg(u, .35, .62))
        zi(T, t, z, (.40, -.24, 1.02, .4, .1), (-.50, -.26, 1.22, -.5, .3), ease(seg(u, .10, .28)), yaw=-.30, pitch=.35 * bw, lean=.30 * bw, brows=.7, blink=lt - .9)
        bu(T, t, lt, b, -1.15, 2.75, .55, z=0, look=(.6, .3), wide=.8 + .4 * k, brow=1., tilt=.08, arms=(1.0, 1.2), blink=lt - 1.3)
        e.put(S0.even([(-.42, 2.45, 1.12 + .02 * math.sin(3 * t)), (-.45, 2.55, .85), (-.52, 2.7, .42), (-.30, 2.7, .09), (.15, 2.6, .08), (-.1, 2.4, .08), (-.6, 2.4, .08)]), t, look=(.5, .7), wide=.8, yaw=.45, nod=-.25, blink=lt - 1.7, brow=1., smile=1.5)
        dolly(u, (-.60, -.75, 1.05), (.35, -.35, 1.55), (.15, 3.4, 1.22), (.20, 3.5, 1.30), 22, (-.05, .05))
        return {}
    return anim


def s_silver(S, T):
    """A stage of mussel shells: she winds round a brass pole, and with every turn silver climbs her body from tail to head; spotlights, Burghi's claws fly to his cheeks; at the end she stands there like the moon in a river."""
    P.air("dep41", .55, (0, 3, 1.1))
    hb(mat("e_stb", (.10, .20, .085), .9, bump=.5, bscale=6), None, (0, 5.0, 2.2), (6, .08, 2.2))
    n = 9
    for i in range(n):
        a = PI * i / (n - 1)
        x, z_ = 1.55 * math.cos(a), 1.0 + 1.55 * math.sin(a)
        ball(mat("e_shl", (.58, .32, .10), .5, coat=.6, bump=.7, bscale=10), None, (x, 4.45, z_), (.34, .10, .44), (0, PI / 2 - a, 0))
        ball(glow("e_blb", (1, .70, .28), 2.4), None, (1.12 * math.cos(a), 4.32, 1.0 + 1.12 * math.sin(a)), .05)
    cyl(S0.WALN(0), None, (0, 3.4, .10), 1.55, .20, (0, 0, 0), 90)
    ring(U.SAFF(), None, (0, 3.4, .20), 1.52, .03)
    U.planks(-2, 6, 6., 0, -.01)
    cyl(O.BRASS(), None, (0, 3.4, 1.5), .035, 2.7)
    ball(O.BRASS(), None, (0, 3.4, 2.88), .09)
    BM = []
    for s in (-1, 1):
        E = K.empty("spb", (s * 2.3, 4.0, 3.1))
        ball(K.beam_mat("e_spb%d" % s, (1, .80, .44), .32), E, (0, 0, -1.7), (.42, .42, 1.7))
        BM.append((E, s))
    K.light("AREA", (0, 1.4, 3.2), 120, (1, .84, .55), .8, (0, 3.4, 1.3)).visible_glossy = True
    K.light("AREA", (-2.2, 2.4, 1.8), 40, (.8, 1, .62), .7, (0, 3.4, 1.3))
    e = Eel(r=.088)
    b, z = S0.burghi(), S0.ziad()
    r = random.Random(4)
    SP = [ball(glow("e_spk", (1, .84, .46), 2.2), None, (0, 0, 0), .012) for _ in range(40)]
    q = [(r.uniform(0, 6.28), r.uniform(.3, 2.3), r.uniform(.25, .8), r.uniform(0, 6)) for _ in SP]

    def anim(t, lt, u):
        k = ease(seg(u, .18, .70))
        e.silver(k)
        s = np.linspace(0, 1, 90)
        up = ease(seg(u, .0, .25))
        a = 2.2 * t - 11 * s * lerp(.75, .9, up)
        R_ = .19 + .05 * np.sin(5 * s)
        h = lerp(1.55, 2.02, up) - 1.62 * s
        X_ = np.stack([R_ * np.sin(a), 3.4 - R_ * np.cos(a), h], 1)
        hd = np.array((.16 * math.sin(1.2 * t), 3.05, lerp(1.7, 2.14, up)))
        f = np.clip(1 - s / .16, 0, 1)[:, None] ** 1.5
        X_ = X_ * (1 - f) + hd * f
        e.put(X_, t, look=(.2 * math.sin(t), -.3), wide=.5, yaw=.35 * math.sin(1.2 * t), nod=.10, blink=lt - 1.6, brow=.6, smile=1.7)
        for E, s_ in BM:
            E.rotation_euler = (.25, s_ * (.72 + .10 * math.sin(1.5 * t + s_)), 0)
        for o, (a_, z_, R2, ph) in zip(SP, q):
            tw = max(0, math.sin(5 * t + ph)) * k
            o.location = (R2 * math.cos(a_ + .4 * t), 3.4 + R2 * math.sin(a_ + .4 * t) * .7, z_ + .15 * math.sin(t + ph))
            o.scale = (.016 * tw + .0005,) * 3
        bu(T, t, lt, b, -1.52, 2.55, .62, z=0, look=(.6, .35), wide=.9 + .5 * k, brow=1.1, tilt=.08 * math.sin(2.5 * t), arms=(1.55, 1.55), blink=lt - 1.2)
        z.location = (1.62, 3.0, 0)
        cl = .06 * abs(math.sin(9 * t))
        zi(T, t, z, (.10 + cl, -.42, 1.24, .1, .3), (-.10 - cl, -.42, 1.24, -.1, .3), 1, yaw=-.45, pitch=-.12, brows=.8, blink=lt - .8)
        dolly(u, (.70, -.60, 1.05), (-.45, -.45, 1.65), (0, 3.2, 1.25), (0, 3.2, 1.38), 23, (.05, -.05))
        return {}
    return anim


def s_eyes(S, T):
    """A dressing table with three mirrors, round bulbs; she looks in, her eyes begin to grow, in all the mirrors; Ziad holds a candle, blows it out: only the eyes still gather the light."""
    P.air("dep41", .50, (0, 3, 1.2))
    U.planks(-2, 6, 6., 0)
    hb(mat("e_stb", (.10, .20, .085), .9, bump=.5, bscale=6), None, (0, 5.0, 2.2), (6, .08, 2.2))
    hb(S0.WALN(0), None, (.1, 3.55, .72), (1.25, .36, .04), bevel=.015)
    for x in (-1.0, 1.2):
        hb(S0.WALN(1), None, (x, 3.55, .34), (.06, .30, .34))
    mr = K.pbr("e_mir", (.62, .74, .58), .03, metal=1.)
    BL = glow("e_blb", (1, .70, .28), 2.4)
    for i, (x, y, a, w_) in enumerate(((-.78, 3.62, .62, .30), (.10, 3.82, 0, .46), (.98, 3.62, -.62, .30))):
        E = K.empty("mir", (x, y, 1.42))
        E.rotation_euler = (.0, 0, a)
        hb(GOLD(), E, (0, .02, 0), (w_ + .05, .03, .62), bevel=.03)
        hb(mr, E, (0, -.015, 0), (w_, .008, .57), bevel=.004)
        if i == 1:
            for j in range(11):
                c = PI * j / 10
                ball(BL, E, (.52 * math.cos(c), -.04, .10 + .58 * math.sin(c)), .040)
    for i, (x, m_, h) in enumerate(((-.55, TOM(), .16), (-.30, S0.CREAM(), .10), (.62, U.SAFF(), .20), (.85, S0.CREAM(), .12))):
        V.lathe("btl", [(0, 0), (.055, 0), (.065, h * .5), (.022, h * .75), (.022, h), (0, h)], m_, None, n=40).location = (x, 3.45, .76)
    e = Eel(r=.105)
    e.silver(1.)
    dm = [Eel(r=.075, name="rf%d" % i, n=40) for i in range(3)]
    for d in dm:
        d.silver(1.)
    z, b = S0.ziad(), S0.burghi()
    CD = K.empty("cdl", (0, 0, 0))
    cyl(S0.CREAM(), CD, (0, 0, .10), .030, .20)
    cyl(O.BRASS(), CD, (0, 0, -.01), .075, .02)
    FL = ball(glow("e_fla", (1, .55, .14), 4.), CD, (0, 0, .25), (.022, .022, .045))
    LT = K.light("POINT", (1.45, 2.4, 1.6), 26, (1, .66, .28), .05)
    LT.visible_glossy = False
    KL = K.light("AREA", (-.8, .3, 2.2), 46, (1, .80, .48), 1.2, (0, 2.8, 1.3))
    KL.visible_glossy = False
    KE = KL.data.energy

    def anim(t, lt, u):
        g = ease(seg(u, .14, .62))
        off = seg(u, .66, .70)
        for d, (x, y, yw) in zip(dm, ((-.72, 3.66, .55), (.10, 3.76, 0), (.92, 3.66, -.55))):
            d.big = 1.7 * g
            zt = 1.42 + .015 * math.sin(2 * t)
            d.put(S0.even([(x, y - .02, zt), (x + .01, y + .05, zt - .2), (x + .03, y + .06, zt - .42), (x + .03, y + .06, zt - .56)], 40), t, look=(.1 * math.sin(t), .0), wide=.5 + .5 * g, yaw=yw, blink=lt - .9, brow=.8)
        e.big = 1.7 * g
        e.put(S0.even([(-.28, 2.35, 1.30 + .02 * math.sin(2 * t)), (-.32, 2.48, .98), (-.45, 2.6, .5), (-.25, 2.6, .11), (.3, 2.5, .10), (.1, 2.25, .10), (-.5, 2.3, .10)]), t, look=(.2, .1), wide=.5 + .7 * g, yaw=.25, tilt=.06 * math.sin(2 * t), blink=lt - .9, brow=.9, smile=1.2)
        FL.scale = (.022 * (1 - off) + .0001, .022 * (1 - off) + .0001, (.045 + .01 * math.sin(17 * t)) * (1 - off) + .0001)
        LT.data.energy = 26 * (1 - off)
        KL.data.energy = KE * (1 - .72 * off)
        z.location = (1.62, 3.0, 0)
        bl = math.sin(PI * seg(u, .60, .70))
        zi(T, t, z, (.26, -.36, 1.06, .2, .2), (-.14, -.46, 1.26, -.1, .3), 1, yaw=-.25, pitch=.10 * bl, lean=.10 * bl, brows=.6, blink=lt - 1.4)
        CD.location = (1.45, 2.50, 1.24)
        bu(T, t, lt, b, -1.55, 2.95, .50, z=0, look=(.6, .1), wide=.8 + .6 * g, brow=1., tilt=.07, arms=(.9, 1.0), blink=lt - 1.1)
        dolly(u, (.55, -.45, 1.20), (-.25, .05, 1.38), (.05, 3.0, 1.20), (.05, 3.0, 1.26), 23, (.05, -.04))
        return {}
    return anim


def s_bill(S, T):
    """A cafe table: the waiter owl sets down a tray, Burghi opens the bill; it unrolls over the table, across the floor, out of the picture; his eyes pop out on springs."""
    _room(1., rug=True)
    cyl(S0.WALN(0), None, (.25, 2.75, .74), .52, .045, (0, 0, 0), 70)
    cyl(O.BRASS(), None, (.25, 2.75, .37), .035, .72)
    cyl(O.BRASS(), None, (.25, 2.75, .02), .26, .03, (0, 0, 0), 60)
    for i, x in enumerate((.05, .45)):
        V.lathe("cup", [(0, 0), (.055, 0), (.075, .11), (.066, .11), (.05, .02), (0, .02)], S0.CREAM(), None, n=40).location = (x, 2.85 - .2 * i, .765)
        cyl(S0.CREAM(), None, (x, 2.85 - .2 * i, .768), .10, .010, (0, 0, 0), 40)
    b, z = S0.burghi(), S0.ziad()
    H_ = bpy.data.objects["b_head"]
    SG = [K.tube("spg", [(0, 0, 0)] * 40, .009, mat("e_chn", (.42, .36, .20), .3, metal=.9), H_) for _ in range(2)]
    BE = []
    for i in range(2):
        E = K.empty("bge", (0, 0, 0), H_)
        ball(S0.CREAM(), E, (0, 0, 0), (1, .8, 1))
        ball(S0.INK(), E, (0, -.68, 0), (.34, .16, .34))
        ball(glow("e_shn", (1, .95, .82), 1.2), E, (.15, -.80, .16), (.09, .04, .09))
        BE.append(E)
    n = 60
    PP = K.mesh("bil", np.zeros((n * 2, 3)), OK.grid(2, n), S0.PAPER(0), None)
    LN = [hb(S0.INK(), None, (0, 0, -5), (.05, .010, .002), bevel=0) for _ in range(44)]
    OW = L.owl(None, (1.55, 3.1, 1.18), 1.5)
    OE, OH = OW[0], OW[1]
    hb(S0.WALN(1), None, (1.55, 3.12, .59), (.05, .05, .59))
    hb(S0.WALN(1), None, (1.55, 3.10, 1.16), (.24, .05, .03), bevel=.01)
    ball(TOM(), OE, (-.045, -.20, .15), (.045, .02, .03))
    ball(TOM(), OE, (.045, -.20, .15), (.045, .02, .03))

    def path(s, bx):
        """The strip: from the claws over the table edge, along the floor towards us and off to the left."""
        P_ = [Vector((-.30, 2.45, 1.12)), Vector((-.10, 2.42, .86)), Vector((.12, 2.45, .79)), Vector((.22, 2.22, .77)), Vector((.18, 2.12, .5)), Vector((.05, 2.0, .10)), Vector((-.4, 1.95, .03)), Vector((-1.2, 2.1, .03)), Vector((-2.2, 2.0, .03)), Vector((-3.6, 2.2, .03))]
        f = s * (len(P_) - 1)
        i = min(len(P_) - 2, int(f))
        a = f - i
        p0, p1, p2, p3 = P_[max(0, i - 1)], P_[i], P_[i + 1], P_[min(len(P_) - 1, i + 2)]
        return .5 * ((2 * p1) + (p2 - p0) * a + (2 * p0 - 5 * p1 + 4 * p2 - p3) * a * a + (3 * p1 - p0 - 3 * p2 + p3) * a ** 3)

    def anim(t, lt, u):
        k = lerp(.06, 1., ease(seg(u, .08, .62)))
        C_ = [path(k * j / (n - 1), 0) for j in range(n)]
        V_ = []
        for j in range(n):
            d = (C_[min(n - 1, j + 1)] - C_[max(0, j - 1)]).normalized()
            w_ = Vector((d.y, -d.x, 0))
            w_ = w_.normalized() if w_.length > .12 else Vector((1, .2, 0)).normalized()
            if j and w_.dot(pw) < 0:                                                       # noqa: F821
                w_ = -w_
            pw = w_
            V_ += [tuple(C_[j] - w_ * .11), tuple(C_[j] + w_ * .11)]
        A.put(PP, np.array(V_))
        for i, o in enumerate(LN):
            s = (i + .5) / len(LN)
            if s < k * .98:
                p, p2 = path(s, 0), path(min(1, s + .01), 0)
                d = (p2 - p).normalized()
                o.location = p + Vector((0, -.006, .007))
                o.rotation_euler = (-math.asin(max(-1, min(1, abs(d.z)))) * 0 + (PI / 2 * min(1, abs(d.z) * 1.1)), 0, math.atan2(d.y, d.x) + PI / 2 if abs(d.z) < .5 else 0)
            else:
                o.location = (0, 0, -5)
        pop = seg(u, .42, .52)
        g = ease(pop) * (1 + .25 * math.sin(14 * max(0, u - .5) * 3) * math.exp(-5 * max(0, u - .5)))
        bu(T, t, lt, b, -.62, 2.85, .35, z=0, look=(.3, -.5), wide=1.2, brow=1.2, tilt=.06 * math.sin(3 * t), nod=.06, arms=(1.3, 1.25), blink=9)
        for i, (E, o) in enumerate(zip(BE, SG)):
            s = -1 if i == 0 else 1
            p0, p1 = Vector((s * .13, -.27, .09)), Vector((s * (.15 + .10 * g), -.32 - .52 * g, .09 + .06 * g + .02 * math.sin(9 * t + i)))
            E.location, E.scale = p1, ((.05 + .13 * g) * (g > .02) + .0001,) * 3
            A.pts(o, [tuple(p0.lerp(p1, j / 39) + Vector((.045 * math.cos(j * .95), 0, .045 * math.sin(j * .95))) * (min(1, j / 4))) for j in range(40)])
            o.hide_render = g < .05
        OH.rotation_euler = (0, .15 * math.sin(2 * t), -.4 + .6 * seg(u, .55, .7))
        z.location = (-1.95, 3.6, 0)
        zi(T, t, z, (.26, -.40, 1.10, .2, .2), (-.18, -.40, 1.40, -.1, .4), ease(seg(u, .5, .65)), yaw=.5, brows=.7, tilt=.12, blink=lt - .8)
        dolly(u, (.65, -.55, 1.45), (-.30, -.25, 1.35), (.05, 2.9, .98), (-.10, 2.9, 1.02), 23, (.05, -.05))
        return {}
    return anim


def s_shadow(S, T):
    """A paper screen lit from behind: her long shadow, and in it a round bag with a fish and an apple inside; Ziad taps the screen with a pointer: the bag shrinks, shrinks, plop, gone; the apple rolls out below."""
    P.air("rom41", .22, (0, 3, 1.1))
    U.planks(-2, 6, 6., 0)
    hb(glow("e_scr", (1, .70, .30), .85), None, (-.10, 3.6, 1.32), (1.60, .02, .92), bevel=0)
    for a in ((1.72, .05, .07, 0, 2.28), (1.72, .05, .07, 0, .36), (.07, .05, 1.03, -1.65, 1.32), (.07, .05, 1.03, 1.65, 1.32)):
        hb(S0.WALN(1), None, (-.10 + a[3], 3.56, a[4]), a[:3], bevel=.015)
    for x in (-1.6, 1.4):
        hb(S0.WALN(0), None, (x, 3.6, .15), (.06, .32, .05), bevel=.02)
    sh = mat("e_shd2", (.052, .036, .012), 1.)
    body = K.mesh("shb", np.zeros((60 * 2, 3)), OK.grid(2, 60), sh, None)
    HD = ball(sh, None, (0, 0, 0), (.115, .004, .09))
    HT = [hb(sh, None, (0, 0, 0), (.15, .004, .012), bevel=0), hb(sh, None, (0, 0, 0), (.07, .004, .05), bevel=0)]
    BG = cyl(glow("e_stk", (1, .46, .10), .75), None, (0, 0, 0), 1., .004, (PI / 2, 0, 0), 60)
    FS = K.empty("fsh", (0, 0, 0))
    ball(sh, FS, (0, 0, 0), (.075, .003, .034))
    K.prim("cone", "fst", sh, FS, loc=(-.095, 0, 0), rot=(0, PI / 2, 0), scale=(1, .08, 1), radius1=.045, radius2=.002, depth=.06, vertices=20)
    AS = ball(sh, None, (0, 0, 0), (.038, .003, .036))
    AP = K.empty("apl", (0, 0, 0))
    ball(TOM(), AP, (0, 0, 0), (.085, .085, .078))
    cyl(S0.WALN(1), AP, (0, 0, .085), .008, .05)
    z, b = S0.ziad(), S0.burghi()
    PT_ = cyl(S0.WALN(0), None, (0, 0, 0), .012, .80)
    K.light("AREA", (-.4, .3, 2.4), 44, (1, .74, .40), 1.2, (0, 3, 1.0)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .42, .74))
        wb = 1 + .06 * math.sin(16 * t) * (0 < seg(u, .36, .74) < 1)
        s = np.linspace(0, 1, 60)
        x = .95 - 2.15 * s
        zc = 1.42 + .10 * np.sin(5.5 * s - 2.2 * t) * (.3 + s)
        bl = .19 * (1 - k) * np.exp(-((s - .36) / .13) ** 2)
        h = .088 * np.where(s < .5, 1, 1 - (s - .5) / .5 * .9) + bl
        X_ = np.stack([np.stack([x, np.full(60, 3.565), zc - h - .3 * bl], 1), np.stack([x, np.full(60, 3.565), zc + h * .92], 1)], 1)
        A.put(body, X_.reshape(-1, 3))
        hz = float(zc[0])
        HD.location = (1.00, 3.563, hz + .01)
        HT[0].location, HT[1].location = (.98, 3.560, hz + .10), (.97, 3.560, hz + .15)
        i = int(.36 * 59)
        c = Vector((float(x[i]), 3.555, float(zc[i]) - .06 * (1 - k)))
        R_ = .20 * (1 - k) * wb + .0002
        BG.location, BG.scale = c, (R_, R_, 1)
        FS.location, FS.scale = c + Vector((-.03, -.006, .05 * (1 - k))), ((1 - k) * 1.05 + .0002,) * 3
        AS.location, AS.scale = c + Vector((.05 * (1 - k), -.007, -.08 * (1 - k))), (.038 * (1 - k) + .0001, .003, .036 * (1 - k) + .0001)
        q = max(0, u - .74) * (lt / max(u, 1e-6))
        fz = .62 - 4.9 * q * q
        AP.location = (float(c.x) + .8 * max(0, q - .3), 3.25, max(.08, fz) + .10 * abs(math.sin(9 * q)) * math.exp(-3 * q) * (fz < .08)) if q > 0 else (0, 0, -5)
        AP.rotation_euler.y = 9 * max(0, q - .3)
        z.location = (1.95, 2.95, 0)
        tp = .06 * math.sin(PI * seg(u, .34, .40))
        zi(T, t, z, (.26, -.34, 1.02, .2, .2), (-.52, -.16, 1.24 + tp, -.4, .2), 1, yaw=-.45, brows=.7, blink=lt - .8)
        a, c2 = Vector((1.42, 2.80, 1.24 + tp)), Vector((c.x + .28, 3.45, c.z + .05 + tp))
        c2 = a + (c2 - a).normalized() * .95
        PT_.location = (a + c2) / 2
        PT_.rotation_euler = (c2 - a).to_track_quat("Z", "Y").to_euler()
        bu(T, t, lt, b, -1.45, 2.55, .72, z=0, look=(.6, .2 - .9 * (q > .3)), wide=.7 + .7 * k, brow=1., tilt=.07 * math.sin(2 * t), arms=(1.0, 1.2), blink=lt - 1.3)
        dolly(u, (-.65, -.65, 1.10), (.45, -.45, 1.45), (.05, 3.2, 1.12), (.10, 3.2, 1.12), 23, (-.05, .05))
        return {}
    return anim


def s_tower(S, T):
    """Sandwiches up to the ceiling, layer on layer: bread, green, tomato, cheese; Burghi on a ladder with a trowel lays the last one; the tower sways, he sways with it, holds it with one wheel."""
    _room(1.05)
    r = random.Random(5)
    ms = [mat("e_brd1", (.62, .38, .13), .9, bump=.6, bscale=25), mat("e_ltc", (.16, .34, .060), .7, bump=.7, bscale=14), TOM(), U.SAFF(), mat("e_brd1", (.62, .38, .13), .9), mat("e_ckc", (.30, .44, .16), .6)]
    LY = []
    z_ = .80
    for i in range(44):
        m = ms[(0, 1, 2, 3, 4, 5)[i % 6]]
        h = (.045, .014, .020, .014, .045, .016)[i % 6]
        E = K.empty("lay", (0, 0, 0))
        if i % 6 in (1,):
            for j in range(8):
                a = 2 * PI * j / 8
                ball(m, E, (.22 * math.cos(a), .22 * math.sin(a), 0), (.12, .10, .016), (.3 * math.sin(a), .3 * math.cos(a), a))
        elif i % 6 in (2, 5):
            for j in range(4):
                cyl(m, E, (.13 * (1 if j % 2 else -1), .13 * (1 if j > 1 else -1), 0), .115, h * 1.4, (0, 0, 0), 30)
        else:
            hb(m, E, (0, 0, 0), (.27, .27, h), bevel=.014)
        E.rotation_euler.z = r.uniform(-.2, .2)
        z_ += h * 1.5 + .012
        LY.append((E, z_, r.uniform(-.02, .02), E.rotation_euler.z))
        z_ += h * .5
    top = z_
    cyl(S0.CREAM(), None, (.35, 3.2, .78), .48, .02, (0, 0, 0), 60)
    cyl(S0.WALN(0), None, (.35, 3.2, .74), .58, .05, (0, 0, 0), 70)
    cyl(S0.WALN(1), None, (.35, 3.2, .36), .07, .72)
    for s in (-1, 1):
        cyl(S0.WALN(0), None, (-.72 + s * .20, 3.35, .85), .026, 1.75, (-.10, 0, 0))
    for i in range(6):
        cyl(S0.WALN(0), None, (-.72, 3.42 - .028 * i, .18 + .28 * i), .020, .42, (0, PI / 2, 0))
    b, z, e = S0.burghi(), S0.ziad(), Eel(r=.082)
    e.silver(1.)
    e.big = 1.7
    LS = K.empty("lss", (0, 0, 0))
    hb(ms[0], LS, (0, 0, 0), (.26, .26, .04), bevel=.014)
    ball(TOM(), LS, (0, 0, .07), .045)
    OL = [ball(mat("e_olv", (.16, .20, .030), .3, coat=.8), None, (0, 0, -5), (.035, .035, .042)) for _ in range(8)]

    def anim(t, lt, u):
        am = lerp(.03, .24, u ** 1.5)
        sw = math.sin(2.4 * t)

        def at(h):
            q = (h - .8) / (top - .8)
            return Vector((.35 + am * sw * q ** 1.7 * 2.2 + .015 * math.sin(9 * h + 3 * t), 3.2, h))
        for E, h, dx, a in LY:
            E.location = at(h) + Vector((dx, 0, 0))
            E.rotation_euler = (0, am * sw * 1.6 * ((h - .8) / (top - .8)) ** .7, a)
        k = ease(seg(u, .06, .25))
        p = at(top + .05)
        LS.location = Vector((-.10, 3.0, 2.35)).lerp(p, k)
        LS.rotation_euler.y = am * sw * 1.6
        bu(T, t, lt, b, -.68, 3.0, .45, z=1.02 + .02 * math.sin(3 * t), look=(.7, .4), wide=1.0, brow=.9, tilt=.10 * sw, arms=(1.45 + .1 * math.sin(9 * t), 1.35), blink=lt - 1.0)
        for i, o in enumerate(OL):
            q = max(0, lt - .8 - .22 * i)
            o.location = (.35 + .3 * (1 if i % 2 else -1) + (.35 if i % 2 else -.2) * q, 2.85, max(.04, 2.2 - 3 * q * q)) if 0 < q else (0, 0, -5)
        z.location = (1.72, 3.05, 0)
        zi(T, t, z, (.36, -.30, 1.10, .3, .3), (-.48, -.36, 1.30 + .1 * sw, -.4, .3), ease(seg(u, .3, .5)), yaw=-.5, pitch=-.14, brows=.9, blink=lt - .7)
        e.put(S0.even([(-1.75, 2.7, 1.20 + .02 * math.sin(3 * t)), (-1.78, 2.82, .92), (-1.9, 3.0, .4), (-1.6, 3.0, .09), (-1.2, 2.8, .08), (-1.5, 2.6, .08), (-2.0, 2.7, .08)]), t, look=(.7, .5), wide=.7, yaw=.6, blink=lt - 1.5, brow=1.)
        dolly(u, (.55, -.95, .85), (-.35, -.85, 1.75), (.05, 3.2, 1.42), (.10, 3.2, 1.55), 21, (.06, -.06))
        return {}
    return anim


def s_dinner(S, T):
    """A table laid for a queen: candles, silver domes; Ziad lifts one dome after another, she turns her head away each time and pushes the plate back with her tail; the plates slide off to Burghi's end, who catches them."""
    _room(.8, look="rom41")
    hb(S0.CREAM(), None, (0, 2.95, .74), (1.50, .44, .02), bevel=.01)
    hb(S0.CREAM(), None, (0, 2.51, .56), (1.50, .01, .19), bevel=.004)
    for x in (-1.3, 1.3):
        hb(S0.WALN(1), None, (x, 2.95, .35), (.06, .34, .35))
    for x in (-.95, .95):
        cyl(O.BRASS(), None, (x, 3.2, .87), .022, .22)
        cyl(O.BRASS(), None, (x, 3.2, .77), .08, .02)
        cyl(S0.CREAM(), None, (x, 3.2, 1.08), .024, .20)
        ball(glow("e_fla", (1, .55, .14), 4.), None, (x, 3.2, 1.22), (.020, .020, .042))
        K.light("POINT", (x, 3.0, 1.35), 14, (1, .66, .28), .05).visible_glossy = False
    PL, DM = [], []
    for i in range(3):
        E = K.empty("plt", (0, 0, 0))
        V.lathe("plt", [(0, .008), (.13, .008), (.20, .03), (.20, .036), (.12, .016), (0, .016)], S0.CREAM(), E, n=60)
        ring(TOM(), E, (0, 0, .034), .19, .006)
        if i == 0:
            hb(mat("e_brd1", (.62, .38, .13), .9), E, (0, 0, .05), (.09, .08, .035), bevel=.012)
            hb(mat("e_ltc", (.16, .34, .060), .7), E, (0, 0, .09), (.10, .09, .008), bevel=.004)
            hb(mat("e_brd1", (.62, .38, .13), .9), E, (0, 0, .125), (.09, .08, .03), bevel=.012)
        elif i == 1:
            ball(U.SAFF(), E, (0, 0, .06), (.11, .11, .07))
            ball(TOM(), E, (0, 0, .14), .035)
        else:
            for j in range(7):
                a = 2 * PI * j / 6
                ball(mat("e_olv", (.16, .20, .030), .3, coat=.8), E, (.06 * math.cos(a) * (j < 6), .06 * math.sin(a) * (j < 6), .045 + .05 * (j == 6)), .034)
        PL.append(E)
        D_ = K.empty("dom", (0, 0, 0))
        V.lathe("dom", [(.175, 0), (.172, .06), (.14, .13), (.07, .18), (0, .19)], mat("e_slv", (.62, .60, .48), .15, metal=1., coat=.6), D_, n=60)
        ball(O.BRASS(), D_, (0, 0, .21), .026)
        DM.append(D_)
    e, z, b = Eel(r=.085), S0.ziad(), S0.burghi()
    e.silver(1.)
    e.big = 1.7

    def anim(t, lt, u):
        no = 0.
        for i, (E, D_) in enumerate(zip(PL, DM)):
            a = .06 + .27 * i
            up = ease(seg(u, a, a + .07)) - ease(seg(u, a + .22, a + .26)) * (i < 2)
            sl = ease(seg(u, a + .12, a + .24))
            x0 = (-.05, .28, .60)[i]
            E.location = (lerp(x0, -.62 - .18 * i, sl) if i < 2 else lerp(x0, -.25, sl), 2.72 - .05 * i, .76 + .10 * i * sl * 0)
            D_.location = (x0 + .10 * up, 2.75 - .05 * i, .78 + .55 * up)
            D_.rotation_euler = (0, .4 * up, 0)
            if i < 2 and sl > .02:
                D_.location = (x0, 2.75, .78 + .55 * up) if up > .02 else (0, 0, -5)
            no += math.sin(PI * seg(u, a + .06, a + .22))
        e.put(S0.even([(.05 + .03 * no, 3.35, 1.42 + .02 * math.sin(3 * t)), (.05, 3.42, 1.1), (.10, 3.5, .7), (.35, 3.5, .4), (.8, 3.4, .5), (.95, 3.05, .72), (.80, 2.82, .84), (lerp(.60, .25, min(1, no)), 2.68, .86)]), t, look=(.2 - 1.1 * min(1, no), .3), lids=.55 * min(1, no), wide=.5, yaw=.10 - .75 * min(1, no), nod=-.12 * min(1, no), blink=9, brow=.9, smile=-.3)
        z.location = (1.62, 3.35, 0)
        zi(T, t, z, (.30, -.30, 1.02, .2, .2), (-.50, -.44, 1.28 + .10 * math.sin(6 * t) * .3, -.4, .3), 1, yaw=-.5, brows=.6, blink=lt - .8)
        bu(T, t, lt, b, -1.62, 2.95, .55, z=0, look=(.6, -.3), wide=.9, brow=.8, tilt=.08 * math.sin(3 * t), arms=(1.0, 1.35), blink=lt - 1.2)
        dolly(u, (-.65, -.45, 1.55), (.40, -.30, 1.45), (.0, 3.0, 1.02), (.05, 3.0, 1.05), 23, (-.05, .05))
        return {}
    return anim


def s_leave(S, T):
    """At the round door of the well: a tiny trunk stands packed; Burghi has taken off his cap and kneels; she, silver, with huge eyes, sets the straw bonnet straight, gives him the tip of her tail like a hand; he kisses it."""
    _room(1.05, rug=True)
    cyl(glow("e_dor", (.96, .62, .24), .85), None, (.35, 4.62, 1.30), 1.02, .04, (PI / 2, 0, 0), 90)
    ring(S0.WALN(1), None, (.35, 4.55, 1.30), 1.06, .10, (PI / 2, 0, 0))
    K.light("AREA", (.35, 4.3, 1.6), 60, (1, .74, .36), 1.4, (.2, 2.8, .8)).visible_glossy = False
    TK, LI = _trunk(None, (.95, 2.45, 0), .9)
    TK.rotation_euler.z = -.35
    ball(TOM(), TK, (.1, 0, .36), (.09, .06, .05))
    e, b, z = Eel(r=.088), S0.burghi(hat=False), S0.ziad()
    e.silver(1.)
    e.big = 1.7
    CP = S0.cap(None, (0, 0, 0), 1., (.34, .17, .050))
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP

    def anim(t, lt, u):
        LI.rotation_euler.x = -1.1 * (1 - ease(seg(u, .08, .20))) + .10 * math.sin(PI * seg(u, .20, .26))
        k = ease(seg(u, .22, .42))
        bw = ease(seg(u, .40, .55)) - ease(seg(u, .74, .86))
        q = S0.even([(.42, 3.15, 1.52 + .02 * math.sin(2.5 * t)), (.44, 3.25, 1.20), (.52, 3.35, .75), (.60, 3.35, .25), (.35, 3.25, .10), (.02, 3.1, lerp(.09, .34, k)), (-.22, 2.9, lerp(.09, .72, k)), (-.36, 2.68, lerp(.09, .98, k))])
        e.put(q, t, look=(-.5, -.3), wide=.4, lids=.15, yaw=-.40, tilt=-.10, nod=.10, blink=lt - 1.6, brow=.9, smile=1.6)
        bu(T, t, lt, b, -.86, 2.80, .95, z=-.12 * k, look=(.6, .4 - .9 * bw), wide=.6, brow=1.2, tilt=.05, nod=.30 * bw, arms=(1.0, 1.25), blink=lt - 1.1)
        CPE.location, CPE.rotation_euler, CPE.scale = (-1.32, 2.42, 1.05 + .01 * math.sin(2 * t)), (.5, .3, .2), (.85,) * 3
        z.location = (1.78, 3.35, 0)
        zi(T, t, z, (.26, -.36, 1.02, .1, .2), (-.18, -.40, 1.26, -.1, .3), ease(seg(u, .3, .5)), yaw=-.45, brows=.5, tilt=.12, blink=lt - .8)
        dolly(u, (.65, -.50, 1.05), (-.35, -.20, 1.35), (.10, 3.0, 1.02), (.0, 3.0, 1.08), 23, (.05, -.05))
        return {}
    return anim
