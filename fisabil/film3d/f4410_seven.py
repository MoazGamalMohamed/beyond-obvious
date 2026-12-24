"""FILM 44, scene 10: seven times.

Lines: 0 Z and he went round a second time! and the needles jumped once more! | 1 B the same cities! the same needles! I know every pigeon here! | 2 Z and every time he comes back weaker... and weaker! | 3 B he's smaller than my cup! is he ill? | 4 Z no! he gives his strength to the air... everywhere! | 5 B five days without sleep! who's ever seen a driver like me? | 6 Z seven times the needles wrote him... then he did not appear! | 7 B Ziad! where is he?! the seat is empty! | 8 Z he hasn't gone anywhere, Burghi... he's become calm air."""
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
SOURCES = [(0, 0, "Nautilus"), (6, 6, "Acoustics Today")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_again)), dict(t0=w(1) - .3, f=live(s_doves)), dict(t0=w(2) - .3, f=live(s_fade)), dict(t0=w(3) - .3, f=live(s_cup)),
            dict(t0=w(4) - .3, f=live(s_give)), dict(t0=w(5) - .3, f=live(s_sleepless)), dict(t0=w(6) - .3, f=live(s_seven)), dict(t0=w(7) - .3, f=live(s_empty)),
            dict(t0=w(8) - .3, f=live(s_calm))]


def _dove(name="dov", m=None):
    """A town pigeon, .34 long, beak to -x. Returns put(t, loc, yaw, fly, nod)."""
    E = K.empty(name, (0, 0, 0))
    m = m or K.pbr("t_dov", (.34, .32, .24), .6)
    ball(m, E, (0, 0, .13), (.15, .09, .10), (0, .25, 0))
    HD = K.empty(name, (-.12, 0, .22), E)
    ball(K.pbr("t_dvn", (.045, .17, .12), .3, coat=.6), HD, (0, 0, -.03), (.055, .05, .07))
    ball(m, HD, (-.01, 0, .05), .055)
    K.prim("cone", name, MUST(), HD, loc=(-.075, 0, .045), rot=(0, -PI / 2, 0), radius1=.017, radius2=.002, depth=.05, vertices=12)
    for q in (-1, 1):
        ball(CREAM(), HD, (-.028, q * .042, .065), .020)
        ball(INK(), HD, (-.034, q * .056, .066), .010)
    K.mesh(name, [(.12, -.05, .13), (.12, .05, .13), (.31, .07, .08), (.31, -.07, .08)], [(0, 1, 2, 3)], m, E)
    WG = []
    for q in (-1, 1):
        W_ = K.empty(name, (0, q * .07, .17), E)
        ball(K.pbr("t_dvw", (.50, .46, .34), .6), W_, (.03, q * .13, 0), (.10, .15, .016))
        WG.append((W_, q))
        cyl(S0.TOM(), E, (0, q * .035, .025), .007, .06)

    def put(t, loc, yaw=0., fly=0., nod=0., s=1.):
        E.location, E.rotation_euler, E.scale = loc, (0, -.3 * fly, yaw), (s,) * 3
        HD.rotation_euler = (0, -.9 * nod, 0)
        for W_, q in WG:
            W_.rotation_euler = (q * (lerp(-1.35, .9 * math.sin(26 * t), fly)), 0, 0)
    return put


def s_again(S, T):
    """A merry go round: the Earth as its middle, the gauges as horses going up and down, the taxi between them; each time the little one passes a gauge, its pen leaps; a counter of brass turns over from one to two."""
    P.air("wide44", 1.25)
    c = clouds(10, 51)
    cyl(S0.TOM(), None, (0, 4.6, .05), 2.35, .14, n=100)
    ring(O.BRASS(), None, (0, 4.6, .12), 2.35, .045)
    V.lathe("top", [(2.45, 2.75), (2.40, 2.95), (1.2, 3.35), (.1, 3.75), (0, 3.78)], MUST(), None, n=100, wave=.02, k=16).location = (0, 4.6, 0)
    for i in range(32):
        a = i * PI / 16
        ball(glow("t_blb", (1, .74, .34), 2.) if i % 2 else S0.TOM(), None, (2.47 * math.cos(a), 4.6 + 2.47 * math.sin(a), 2.75), .055)
    ea = Earth(.85, (0, 4.6, 1.35))
    cyl(O.BRASS(), None, (0, 4.6, 1.5), .06, 2.8)
    ND, PO = [], []
    for i in range(7):
        ND.append(Needle((0, 0, 0), .85))
        PO.append(cyl(O.BRASS(), None, (0, 0, 1.5), .022, 2.7))
    tx = Taxi(.62)
    b, z = T0.burghi(), T0.ziad()
    b.parent = tx.E
    z.parent = tx.E
    bm = T0.Boom()
    bm.E.parent = tx.E
    PT = cyl(O.BRASS(), None, (0, 0, 1.5), .03, 2.7)
    NB = K.empty("cnt", (1.95, 2.35, .35))
    hb(PETR(), NB, (0, 0, .12), (.24, .10, .26), bevel=.03)
    N1 = U.number("1", .36, CREAM(), NB, (0, -.11, .0), (PI / 2, 0, 0), .01)
    N2 = U.number("2", .36, CREAM(), NB, (0, -.11, .0), (PI / 2, 0, 0), .01)
    keylight(1.3, (0, 3.4, 1.5))

    def anim(t, lt, u):
        c(t)
        w = .95 * lt
        ea.E.rotation_euler = (.1, 0, -.8 * lt)
        for i, (N_, p) in enumerate(zip(ND, PO)):
            a = -PI / 2 + w + (i + 1) * PI / 4
            x, y = 1.85 * math.cos(a), 4.6 + 1.85 * math.sin(a)
            N_.E.location = (x, y, .75 + .22 * math.sin(2.4 * lt + 1.9 * i))
            N_.E.rotation_euler = (0, 0, a + PI / 2)
            p.location = (x, y, 1.5)
            N_.put(t, lambda s, i=i: 1.0 * max(0, math.sin(2.1 * (t - s) + 1.1 * i)) ** 6 * math.sin(22 * (t - s)), .4)
        a = -PI / 2 + w
        x, y = 1.85 * math.cos(a), 4.6 + 1.85 * math.sin(a)
        PT.location = (1.6 * math.cos(a), 4.6 + 1.6 * math.sin(a), 1.5)
        tx.put(t, (x, y, .62 + .18 * math.sin(2.4 * lt)), a + PI / 2 + .35, 0, 0, .10, km=41000 + int(300 * lt), puff=False, speed=0)
        bu(T, t, lt, b, -.33, -.12, 0, z=.13, look=(.4 * math.sin(2 * t), .1), wide=1.1, brow=.8, tilt=.10 * math.sin(3 * t), arms=(2.4 + .3 * math.sin(5 * t), 1.6), blink=lt - 1.)
        z.location, z.rotation_euler = (.37, -.10, .14), (0, 0, 0)
        zi(T, t, z, (.42, -.20, 1.45 + .05 * math.sin(6 * t), .2, .9), (-.24, -.34, 1.04, -.1, .1), 1, yaw=.3 * math.sin(1.3 * t), brows=1., blink=lt - .8)
        bm.put(t, (.02, -.60, .95), .24, 0, look=(0, .2), wide=1.1, brow=.8, jaw=.2, amp=.35, blink=lt - 1.4)
        sw = u > .62
        N1.location.z = -.0 if not sw else -30
        N2.location.z = .0 + .06 * math.exp(-8 * max(0, u - .62)) if sw else -30
        NB.rotation_euler = (0, 0, -.2 + 2 * PI * ease(seg(u, .56, .68)))
        dolly(u, (-.75, -1.35, 1.65), (.45, -1.65, 1.45), (.05, 3.6, 1.35), (.05, 3.6, 1.42), 23, (-.05, .05))
        return {}
    return anim


def s_doves(S, T):
    """On the gutter of the same town thirteen pigeons sit in a row; as the taxi comes past they look at the watch and turn their heads all together; Burghi greets each by lifting his cap; one pigeon has already laid out a cushion for the little one."""
    P.air("town44", 1.3)
    for i in range(8):
        house((-4.9 + 1.4 * i, 6.6 + .35 * (i % 2), -1.35), 1.55, i + 2, 0, lit=.6)
    cyl(O.WOOD(1), None, (0, 2.95, .52), .045, 9, (0, PI / 2, 0))
    hb(S0.TOM(), None, (0, 3.30, .44), (4.6, .40, .05), bevel=.02)
    ms = [None, K.pbr("t_dv2", (.52, .40, .22), .6), K.pbr("t_dv3", (.20, .23, .18), .6)]
    DV = [_dove("dv%d" % i, ms[i % 3]) for i in range(10)]
    ball(S0.TOM(), None, (1.62, 2.93, .60), (.16, .13, .045))
    tr = Trip(T)
    keylight(1.2, (0, 3.2, 1.6))

    def anim(t, lt, u):
        x = lerp(-2.9, 2.0, ease(u))
        tr.put(t, lt, (x, 4.6, .55 + .06 * math.sin(2 * t)), .55, 0, -.05, .22, km=52000 + int(200 * lt), speed=2., bm=dict(loc=(.02, -.58, .95), s=.23, look=(-.3, -.4), wide=1.1, brow=.8, jaw=.15, amp=.3),
               b=dict(look=(.1, -.5), wide=1.05, brow=.8, tilt=.12 * math.sin(6 * t), nod=.12 * max(0, math.sin(6 * t)), arms=(2.5 + .25 * math.sin(6 * t), 1.6)), zk=dict(yaw=-.2, pitch=.12, brows=.8))
        for i, d in enumerate(DV):
            xx = -2.35 + .52 * i
            a = math.atan2(4.6 - 2.95, x - xx)
            hop = max(0, math.sin(5 * t + 1.7 * i)) ** 8
            d(t, (xx, 2.95, .56 + .06 * hop), a + PI + .15 * math.sin(2 * t + i), .0, .5 * max(0, math.sin(4 * t + 2 * i)) ** 4, 1.15)
        dolly(u, (-.45, -.95, 1.05), (.45, -1.05, 1.20), (-.10, 3.6, 1.12), (.12, 3.6, 1.18), 25, (-.05, .05))
        return {}
    return anim


def s_fade(S, T):
    """A long stair of clouds, downwards: on every step a smaller copy of him in glass, from the first as big as a house down to a thimble; the real one hops down them; Ziad's hand accompanies him deeper and deeper; the notes on the steps get smaller too."""
    P.air("sun44", 1.1)
    c = clouds(14, 53, box_=((-9, 9), (9, 22), (-2.5, 3.5)), col=(.70, .46, .20))
    m = K.pbr("t_cl1", (.78, .68, .44), .95, bump=.4, bscale=8)
    r = random.Random(4)
    X_, SZ = [], []
    for i in range(7):
        x, zz, s_ = -2.55 + .80 * i, 1.62 - .24 * i, .95 * .70 ** i
        X_.append((x, zz))
        SZ.append(s_)
        for k in range(6):
            ball(m, None, (x + .11 * (k - 2.5), 4.2 + r.uniform(-.1, .1), zz - .10 + r.uniform(-.03, .03)), (.21, .30, .11))
    gm = K.pbr("t_gho", (1, .62, .32), .1, coat=1., alpha=.22)
    GH = []
    for i in range(7):
        o = V.lathe("gho", [(.62, 0), (.74, .18), (.68, .55), (.46, .95), (.22, 1.16), (0, 1.22)], gm, None, n=50)
        o.visible_shadow = False
        o.location, o.scale = (X_[i][0], 4.35, X_[i][1]), (SZ[i] * .86,) * 3
        GH.append(o)
    bm = T0.Boom()
    z = T0.ziad()
    hb(MUST(), None, (.35, 2.75, -.62), (.75, .5, .06), bevel=.04)
    keylight(1.2, (0, 3.2, 1.6))

    def anim(t, lt, u):
        c(t)
        f = 6 * seg(u, .05, .90)
        i = int(min(5, f))
        g = ease(min(1, (f - i) * 1.5))
        x, zz, s_ = lerp(X_[i][0], X_[i + 1][0], g), lerp(X_[i][1], X_[i + 1][1], g), lerp(SZ[i], SZ[i + 1], g)
        for k, o in enumerate(GH):
            o.location.z = X_[k][1] if f > k + .4 else -9
        bm.put(t, (x, 4.0, zz + .22 * math.sin(PI * g)), s_, 0, look=(.4, -.2), wide=.95, brow=.9, jaw=.12, amp=.9 * (1 - u) + .15, tilt=.08 * math.sin(5 * t), blink=lt - 1.3)
        z.location = (.35, 2.75, -.56)
        zi(T, t, z, (.42, -.20, lerp(1.55, .92, u), .1, .1), (lerp(-.46, -.30, u), -.20, lerp(1.66, 1.02, u), .2, .8 * (1 - u)), 1, yaw=lerp(-.7, .6, u), pitch=lerp(-.15, .15, u), brows=.5, blink=lt - .8)
        dolly(u, (-.75, -1.2, 1.35), (.65, -1.0, 1.05), (-.55, 3.8, 1.05), (.50, 3.8, .72), 25, (-.05, .05))
        return {}
    return anim


def s_cup(S, T):
    """Burghi's tea cup next to the meter: the Sound climbs out of it, just as high as its handle; Burghi puts a claw on his forehead, a thermometer bigger than him in his mouth, a wool hat that slips down to his feet."""
    P.air("nit44", 1.25)
    stars(110, 54)
    sea = Sea(SEA44(1))
    hb(O.WOOD(1), None, (.1, 2.9, .60), (1.35, .50, .06), bevel=.03)
    CU = K.empty("cup", (.25, 2.75, .66))
    V.lathe("cup", [(0, .01), (.18, .01), (.30, .16), (.33, .40), (.305, .40), (.275, .17), (.16, .04), (0, .04)], CREAM(), CU, n=80)
    ring(S0.TOM(), CU, (0, 0, .30), .328, .010)
    K.tube("cuh", [(.32 + .16 * math.sin(a), 0, .22 - .12 * math.cos(a)) for a in np.linspace(.2, PI - .2, 20)], .028, CREAM(), CU)
    cyl(K.pbr("t_te2", (.30, .095, .016), .05, coat=1.), CU, (0, 0, .30), .295, .02)
    cyl(CREAM(), None, (.25, 2.75, .67), .42, .02, n=70)
    bm = T0.Boom()
    b = T0.burghi()
    TH = K.empty("thm", (0, 0, 0))
    cyl(K.pbr("t_gls", (.80, .82, .62), .02, coat=1., alpha=.35), TH, (0, 0, .18), .022, .36)
    cyl(glow("t_red", (1, .17, .030), 1.2), TH, (0, 0, .12), .009, .22)
    ball(glow("t_red", (1, .17, .030), 1.2), TH, (0, 0, -.01), .028)
    HT = K.empty("wht", (0, 0, 0))
    wm = K.pbr("t_wol", (.62, .17, .035), .98, bump=1.2, bscale=40)
    V.lathe("wht", [(.15, 0), (.15, .06), (.12, .15), (.05, .21), (0, .22)], wm, HT, n=50)
    ring(CREAM(), HT, (0, 0, .015), .150, .030)
    ball(CREAM(), HT, (0, 0, .24), .045)
    keylight(1.2, (0, 2.6, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .10, .30))
        p = Vector((.25, 2.75, .90)).lerp(Vector((.02, 2.42, .68)), k) + Vector((0, 0, .34 * math.sin(PI * k)))
        bm.put(t, p, .20, -.15, look=(-.4, .5), wide=.8, brow=1., jaw=.10, amp=.25, tilt=.08 * math.sin(3 * t), arms=(.2, .2), blink=lt - 1.2)
        fe = seg(u, .40, .48)
        bu(T, t, lt, b, -.72, 2.78, .62, z=.02, look=(.6, -.5), wide=1.15, brow=1., tilt=.14 + .05 * math.sin(2 * t), nod=.12, arms=(1.2, lerp(1.25, 1.55, fe) + .05 * math.sin(4 * t)), blink=lt - 1.)
        TH.location = (.05, 2.25, .78) if u > .56 else (0, 0, -9)
        TH.rotation_euler = (.9, .55 + .05 * math.sin(6 * t), 0)
        h = seg(u, .74, .78)
        s_ = ease(seg(u, .84, .92))
        HT.location = (.02, 2.42, lerp(1.5, .86, h) - .15 * s_) if u > .70 else (0, 0, -9)
        HT.rotation_euler = (.1, .12 * (1 - s_), 0)
        HT.scale = (1.15,) * 3
        dolly(u, (.45, .15, 1.45), (-.20, .25, 1.35), (-.10, 2.7, 1.02), (-.14, 2.7, 1.02), 29, (.05, -.05))
        return {}
    return anim


def s_give(S, T):
    """From above: he sits in the middle of a field of still air made of golden seeds; from him go threads of warmth into all directions: seed after seed he nudges, they sway, dance, pass it on; the whole field shines a little; he himself gets paler."""
    P.air("sun44", 1.0)
    r = random.Random(7)
    N = 420
    sm = [glow("t_sd%d" % i, c, .9) for i, c in enumerate(((1, .62, .20), (1, .40, .10), (.95, .78, .38)))]
    SD = []
    for i in range(N):
        a, q = r.uniform(0, 2 * PI), 5.8 * math.sqrt(r.random())
        x, y = q * math.cos(a), 5.0 + q * math.sin(a) * .85
        if q < .45 or y < .6:
            continue
        SD.append((ball(sm[i % 3], None, (0, 0, -9), .045), x, y, .55 + r.uniform(-.35, .55), r.uniform(0, 6), math.hypot(x, y - 5)))
    bm = T0.Boom("bom", False)
    z = T0.ziad()
    hb(MUST(), None, (-1.55, 2.85, -.02), (.75, .5, .06), bevel=.04)
    WM = K.pbr("t_wvs", (1, .84, .52), .5, alpha=.18, emit=(1, .72, .34), es=.45)
    RG = [ring(WM, None, (0, 5.0, .55), 1., .012) for _ in range(4)]
    keylight(1.15, (0, 3.0, 1.5))

    def anim(t, lt, u):
        for i, o in enumerate(RG):
            f = (.33 * lt + i / 4) % 1
            o.scale = (.3 + 5.6 * f, (.3 + 5.6 * f) * .85, 1.)
        for o, x, y, h, w, q in SD:
            f = seg(lt * 1.9 - q, 0, .6)
            k = f * (.5 + .5 * math.sin(3.2 * lt - 1.7 * q))
            o.location = (x + .10 * k * math.cos(w + 3 * t), y + .10 * k * math.sin(w + 3 * t), h + .16 * k * math.sin(4 * t + w))
            o.scale = (.045 * (.55 + k),) * 3
        bm.put(t, (0, 5.0, .30), .42 * (1 - .35 * u), 0, look=(.3 * math.sin(1.4 * t), .1), wide=.75, brow=.5, jaw=.05, amp=.5, arms=(1.4, 1.4), clear=.15 + .55 * u, blink=lt - 1.2)
        z.location = (-1.55, 2.85, .04)
        zi(T, t, z, (.46, -.24, 1.18 + .04 * math.sin(2 * t), .2, .8), (-.42, -.24, 1.14, .2, .8), 1, yaw=.45, pitch=.05, brows=.6, blink=lt - .8)
        dolly(u, (-.75, -1.35, 1.75), (.35, -1.05, 2.45), (-.15, 4.4, .82), (.0, 4.6, .70), 25, (-.05, .05))
        return {}
    return anim


def s_sleepless(S, T):
    """Burghi at the wheel: under his eyes hang two real tea bags, match sticks hold the lids, five empty cups on the bonnet as a tower, a beard of steel wool; he salutes proudly, sleeps in the middle of the salute, his head knocks on the horn: awake again."""
    P.air("morn44", 1.2)
    sea, c = Sea(), clouds(9, 57)
    tr = Trip(T, boom=False)
    CU = []
    for i in range(5):
        E = K.empty("cup", (0, 0, 0))
        V.lathe("cup", [(0, 0), (.07, 0), (.11, .13), (.10, .13), (.06, .015), (0, .015)], (CREAM(), S0.TOM(), PETR(), CREAM(), S0.TOM())[i], E, n=36)
        K.tube("cuh", [(.10 + .06 * math.sin(a), 0, .07 - .04 * math.cos(a)) for a in np.linspace(.2, PI - .2, 10)], .012, CREAM(), E)
        CU.append(E)
    H_ = bpy.data.objects["b_head"]
    for q in (-1, 1):
        E = K.empty("tbg", (q * .108, -.285, -.085), H_)
        hb(K.pbr("t_tbg", (.56, .40, .20), .95), E, (0, 0, 0), (.040, .010, .048), bevel=.008)
        K.tube("tbs", [(0, 0, .045), (0, -.01, .10)], .004, CREAM(), E)
    r = random.Random(3)
    wm = K.pbr("t_stw", (.20, .19, .15), .5)
    for i in range(70):
        a = r.uniform(-1.2, 1.2)
        p = Vector((.22 * math.sin(a), -.23 * math.cos(a), -.17 + r.uniform(-.04, .02)))
        K.tube("stw", [p, p + Vector((r.uniform(-.04, .04), -.02, -r.uniform(.04, .09)))], .006, wm, H_)
    HN = V.lathe("hrn", [(.02, 0), (.03, .10), (.10, .20), (.09, .20), (.0, .10)], O.BRASS(), None, n=40)
    keylight(1.3, (0, 2.8, 1.5))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .66
        sl = ease(seg(u, .38, q))
        wk = seg(u, q, q + .02)
        d = max(0, u - q) * lt / max(u, 1e-6)
        j = .06 * math.exp(-3 * d) * abs(math.sin(16 * d)) * (d > 0)
        tr.put(t, lt, (.05 * math.sin(1.3 * t), 3.1, .35 + .04 * math.sin(2 * t) + j), .06, .04 * j, .05 * math.sin(1.3 * t), .22, km=118000 + int(90 * lt), speed=1.7,
               b=dict(look=(0, lerp(.2, -.6, sl * (1 - wk))), wide=lerp(.95, .12, sl) if wk == 0 else 1.45, brow=lerp(.2, .1, sl) + .9 * wk, tilt=lerp(.02, .30, sl) * (1 - wk) + .12 * math.exp(-3 * d) * math.sin(25 * d) * wk, nod=.55 * sl * (1 - wk), arms=(lerp(2.75, 1.0, sl) if wk == 0 else 2.7, 1.3 + 1.2 * wk)), zk=dict(yaw=-.45, brows=.9 * (1 - .6 * wk) + .4 * wk), zl=(.24, -.26, 1.06, .1, .2))
        m = tr.x.E.matrix_basis
        for i, E in enumerate(CU):
            sw = .012 * i * math.sin(3 * t) + .05 * i * j * 6
            E.location = m @ Vector((.34 + sw, -1.05, .58 + .115 * i))
            E.rotation_euler = (0, .03 * i * math.sin(3 * t), .8 * i)
        HN.location = m @ Vector((-.62, -.55, .70))
        HN.rotation_euler = (PI / 2 + .1, 0, 0)
        HN.scale = (1.2 + 3 * j,) * 3
        dolly(u, (.45, -.75, 1.60), (-.25, -.60, 1.58), (-.10, 2.9, 1.32), (-.12, 2.9, 1.36), 27, (.05, -.05))
        return {}
    return anim


def s_seven(S, T):
    """A long paper strip on a clothes line, seven little humps on it, each lower than the one before, held with pegs; Ziad walks along, taps on each hump; the eighth place: a straight line; he holds the magnifying glass over it, lowers it slowly."""
    P.air("nit44", 1.2)
    stars(120, 58)
    hb(MUST(), None, (0, 3.3, -.02), (3.6, .8, .06), bevel=.04)
    for x in (-3.3, 3.3):
        cyl(O.WOOD(1), None, (x, 3.9, 1.05), .045, 2.1)
    K.tube("lin", [(-3.3, 3.9, 2.02), (0, 3.9, 1.94), (3.3, 3.9, 2.02)], .010, INK(), None)
    n = 80
    a, d = np.meshgrid(np.linspace(-3.0, 3.0, n), np.linspace(-1, 1, 6))
    PP = K.mesh("stp", np.zeros((n * 6, 3)), OK.grid(n, 6), K.pbr("t_stp", (.80, .72, .50), .95), None)
    PP.modifiers.new("s", "SOLIDIFY").thickness = .006
    AM = [.34, .27, .21, .155, .11, .075, .045]
    XH = [-2.6 + .72 * i for i in range(8)]
    fz = lambda x: 1.42 + sum(q * math.sin(16 * (x - h)) * math.exp(-((x - h) / .13) ** 2) for q, h in zip(AM, XH))  # noqa: E731
    IK = K.tube("ink", [(0, 0, 0)] * 500, .011, S0.TOM(), None)
    for i in range(9):
        E = K.empty("peg", (-2.9 + .725 * i, 3.87, 1.95))
        for q in (-1, 1):
            hb(O.WOOD(2), E, (q * .016, 0, -.02), (.012, .016, .07), (0, q * .1, 0), .003)
    NN_ = [U.number(str(i + 1), .15, INK(), None, (XH[i], 3.80, .99), (PI / 2, 0, 0), .003) for i in range(7)]
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .17, .018, (PI / 2, 0, 0))
    g = cyl(K.pbr("t_gls", (.80, .82, .62), .02, coat=1., alpha=.08), MG, (0, 0, 0), .165, .01, (PI / 2, 0, 0))
    g.visible_shadow = False
    cyl(O.WOOD(1), MG, (0, 0, -.30), .022, .28)
    z = T0.ziad()
    keylight(1.2, (0, 3.0, 1.4))

    def anim(t, lt, u):
        wv = lambda x: .035 * np.sin(2.2 * x + 1.6 * t)  # noqa: E731
        A.put(PP, np.stack([a, 3.86 + wv(a) * (1 - d) / 2, 1.42 + .50 * d], -1).reshape(-1, 3))
        A.pts(IK, [(x, 3.845 + float(wv(x)) * (1.0 - (fz(x) - 1.42) / .50) / 2, fz(x)) for x in np.linspace(-2.98, 2.98, 500)])
        f = 7 * ease(seg(u, .04, .66))
        i = min(6, int(f))
        x = lerp(XH[i], XH[i + 1], ease(min(1, (f - i) * 1.3)))
        for k, o in enumerate(NN_):
            o.location.z = .99 if f > k - .3 else -9
        lw = ease(seg(u, .82, 1.))
        zx = x - .52
        z.location = (zx, 3.05, .04 + .02 * abs(math.sin(5 * f)))
        zi(T, t, z, (.44, -.02, lerp(1.24, 1.0, lw), .1, .5), (-.24, -.28, 1.04 - .04 * lw, -.1, .1), 1, yaw=.55, pitch=.12 * lw, brows=.8 - .5 * lw, blink=lt - .8)
        MG.location = (zx + .50, 2.98, lerp(1.50, 1.24, lw))
        MG.rotation_euler = (0, .12, 0)
        dolly(u, (-1.75, -1.0, 1.35), (1.25, -.9, 1.50), (-1.55, 3.6, 1.20), (1.55, 3.6, 1.25), 26, (-.05, .05))
        return {}
    return anim


def s_empty(S, T):
    """The seat with the small nest: only the tiny suitcase stands there, open, empty, in it one button; Burghi's face over it from above, hat in the claws, looks under the seat, behind Ziad, in the exhaust; rain of single drops on the metal, dawn behind."""
    P.air("grey44", 1.1)
    sea, c = Sea(amp=.7), clouds(8, 59, col=(.44, .40, .26))
    tr = Trip(T, boom=False)
    NS = K.empty("nst", (0, 0, 0))
    V.lathe("nst", [(0, .02), (.22, .03), (.29, .12), (.27, .19), (.25, .18), (.24, .10), (0, .06)], K.pbr("t_nsc", (.62, .17, .035), .95, bump=1., bscale=30), NS, n=60)
    CS = K.empty("cse", (0, 0, 0))
    hb(O.BRASS(), CS, (0, 0, .03), (.13, .07, .030), bevel=.01)
    hb(INK(), CS, (0, 0, .055), (.115, .058, .008), bevel=0)
    LD = K.empty("cld", (0, .07, .06), CS)
    hb(O.BRASS(), LD, (0, 0, .07), (.13, .012, .07), bevel=.008)
    cyl(S0.TOM(), CS, (.02, -.01, .068), .022, .010)
    keylight(1.15, (0, 2.8, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        s1, s2 = seg(u, .26, .36), seg(u, .56, .66)
        lk = ease(s1) * (1 - ease(s2))
        tr.put(t, lt, (.0, 3.0, .35 + .03 * math.sin(1.6 * t)), .06, .03 * math.sin(1.6 * t), .03 * math.sin(1.2 * t) - .05 * lk, .12, km=140000, speed=.8, puff=False, bp=(-.40, -.16, 1.2 * lk),
               b=dict(look=(.5 + .1 * math.sin(9 * t), -.6 + .5 * ease(s2)), wide=1.35, brow=1.05, tilt=.22 * (1 - lk) + .1 * math.sin(5 * t), nod=.16 * (1 - ease(s2)), arms=(lerp(1.4, 2.6, ease(s2)), lerp(1.7, 2.6, ease(s2)))), zk=dict(yaw=-.40, pitch=.16, brows=.3), zl=(.18, -.26, 1.0, .0, .2), zr=(-.18, -.26, 1.0, .0, .2))
        m = tr.x.E.matrix_basis
        NS.location = m @ Vector((.02, -.66, .80))
        CS.location = m @ Vector((.02, -.68, .90))
        CS.rotation_euler = (.25, 0, .1)
        LD.rotation_euler = (-.5 + .05 * math.sin(3 * t), 0, 0)
        dolly(u, (.35, -.45, 1.85), (-.15, -.35, 1.70), (.0, 2.8, 1.35), (.0, 2.8, 1.40), 27, (.0, .0))
        return {}
    return anim


def s_calm(S, T):
    """Ziad opens his hand: a dandelion seed on it, not a breath; then it trembles very slightly, rises, floats past Burghi's eyes, up into a wide golden morning over a mirror sea; Burghi's cap is on again; he waves after it with one claw."""
    P.air("morn44", 1.25)
    sea = Sea(amp=.22)
    tr = Trip(T, boom=False)
    r = random.Random(4)
    SD = []
    wm = K.pbr("t_pap", (.86, .78, .56), .9)

    def seed():
        E = K.empty("pap", (0, 0, -9))
        cyl(O.WOOD(1), E, (0, 0, -.05), .003, .11, n=8)
        ball(O.WOOD(1), E, (0, 0, -.11), (.007, .007, .016))
        for i in range(16):
            a = i * PI / 8
            K.tube("pap", [(0, 0, 0), (.055 * math.cos(a), .055 * math.sin(a), .045)], .0022, wm, E)
        return E
    S1 = seed()
    for _ in range(16):
        SD.append((seed(), r.uniform(-2.5, 2.5), r.uniform(2.2, 6), r.uniform(.4, 1.8), r.uniform(0, 6)))
    keylight(1.25, (0, 2.9, 1.5))

    def anim(t, lt, u):
        sea.put(t * .5)
        tr.put(t, lt, (.05, 3.1, .22 + .02 * math.sin(1. * t)), .16, 0, .015 * math.sin(.9 * t), .05, km=140000, puff=False, speed=0, wob=.4, b=dict(look=(.4 - .4 * seg(u, .5, .9), -.2 + .9 * seg(u, .42, .8)), wide=.95, brow=.7, tilt=.08, nod=-.10 * seg(u, .5, .8), arms=(1.2 + 1.2 * seg(u, .62, .74) + .2 * math.sin(6 * t) * seg(u, .7, .75), 1.1)), zl=(.20, -.44, 1.26, .9, .9), zr=(-.22, -.26, 1.0, -.1, .1), zk=dict(yaw=-.15, pitch=.10 - .30 * seg(u, .45, .8), brows=.5))
        f = max(0, u - .36) / .64
        h = tr.x.E.matrix_basis @ Vector((.60, -.62, 1.60))
        S1.location = h + Vector((-.55 * f + .10 * math.sin(3 * f * PI), -.15 * f, 1.35 * f ** 1.3 + .006 * math.sin(20 * t) * seg(u, .28, .36)))
        S1.rotation_euler = (.25 * math.sin(2 * t), .25 * math.sin(1.7 * t), t)
        S1.scale = (1.7,) * 3
        for o, x, y, zz, w in SD:
            g = seg(u, .45, .60)
            o.location = (x + .15 * math.sin(.7 * t + w), y, zz + 1.4 * max(0, u - .45)) if g > 0 else (0, 0, -9)
            o.rotation_euler = (.2 * math.sin(t + w), .2 * math.sin(1.3 * t + w), w)
            o.scale = (1.3 * g + .001,) * 3
        dolly(u, (.55, -.75, 1.55), (-.35, -1.45, 1.55), (.12, 3.0, 1.42), (.08, 3.0, 1.75), 27, (.0, .0))
        return {}
    return anim
