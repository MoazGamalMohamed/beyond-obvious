"""FILM 41, scene 7: hot and cold.

Lines: 0 Z in 1904 Johannes Schmidt went out to search! | 1 B how do you look for a cradle in a whole ocean?! | 2 Z with the ruler! the little ones grow while they travel... | 3 B so if he finds a big one... it is far from its home! | 4 Z and if he finds a smaller one... he is nearer! | 5 B hot! cold! I love this game! | 6 Z the first one was as long as a finger! | 7 B cold! very cold! turn the ship round! | 8 Z and he turned it... for about eighteen years!"""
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
SOURCES = [(0, 0, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_sail)), dict(t0=w(1) - .3, f=live(s_carpet)), dict(t0=w(2) - .3, f=live(s_grow)), dict(t0=w(3) - .3, f=live(s_far)),
            dict(t0=w(4) - .3, f=live(s_near)), dict(t0=w(5) - .3, f=live(s_game)), dict(t0=w(6) - .3, f=live(s_first)), dict(t0=w(7) - .3, f=live(s_wheel)),
            dict(t0=w(8) - .3, f=live(s_years))]


def _schmidt(loc=(0, 0, 0), rot=0., s=1.1):
    """A mild man with round glasses in a captain's coat."""
    f = Z.folk("captain", loc, rot, s)
    S0.specs(f)
    return f


def _deck(k=1., tgt=(0, 3, 1.1), o=True):
    """The deck of the ship: planks, a rail with a rope, the mast, a sea behind."""
    P.air("sea41", 1. * k, tgt)
    U.planks(-2, 4.9, 6., 0)
    for x in range(-6, 7):
        cyl(S0.WALN(1), None, (.9 * x, 4.85, .42), .035, .84)
    for z_ in (.45, .84):
        cyl(U.SAFF() if z_ > .5 else S0.CREAM(), None, (0, 4.85, z_), .030 if z_ > .5 else .018, 12, (0, PI / 2, 0))
    keylight(.9 * k, tgt)
    if o:
        oc = U.Ocean(U.GLASSW(1), y=(5.4, 60), z=-1.1, foam=0)
        return oc


def _net(par, r=.26, L=1.5):
    """A round net on a long pole: opening at the origin, pole towards -x."""
    ring(O.BRASS(), par, (0, 0, 0), r, .018)
    cyl(S0.WALN(0), par, (-r - L / 2, 0, 0), .020, L, (0, PI / 2, 0))
    m = mat("e_net", (.72, .56, .26), .8)
    for i in range(12):
        a = 2 * PI * i / 12
        K.tube("nts", [(r * math.cos(a) * (1 - .75 * q ** 1.6), r * math.sin(a) * (1 - .75 * q ** 1.6), -.42 * q) for q in (0, .3, .6, .85, 1)], .006, m, par)
    for q in (.25, .5, .75, 1.):
        ring(m, par, (0, 0, -.42 * q), r * (1 - .75 * q ** 1.6), .005)


def s_sail(S, T):
    """A wooden ship with a ruler for a bowsprit climbs over green swells; at the bow a man with a telescope, on the funnel's roof Burghi; the lady swims alongside and leaps like a dolphin."""
    P.air("sea41", 1.1, (0, 6, 1))
    oc = U.Ocean(U.GLASSW(1), foam=0)
    E, M_, fn = S0.ship(None, 1.25)
    f = _schmidt((1.15, 0, .54), 0, .56)
    f.R.parent = E
    TL = K.empty("tls", (0, 0, 0), E)
    for i in range(3):
        cyl(O.BRASS() if i % 2 else S0.WALN(1), TL, (.10 + .15 * i, 0, 0), .040 + .010 * i, .17, (0, PI / 2, 0))
    SM = [ball(mat("e_smk", (.62, .52, .34), 1.), None, (0, 0, 0), .2) for _ in range(16)]
    b, e = S0.burghi(), Eel(r=.075)
    b.scale = (.62,) * 3
    keylight(1., (0, 5.5, 1.4))

    def anim(t, lt, u):
        oc.set(1.25 * t, .62)
        x = lerp(-.9, .45, u)
        oc.ride(E, x, 6.0, -.14, .75, .02)
        bpy.context.view_layer.update()
        W_ = E.matrix_world
        f.R.rotation_euler = (0, 0, PI / 2 - .35)
        f.pose(t, look=(.2, .1), brow=.6, wide=.3, a=(.30, -.42, 1.42), b=(.02, -.46, 1.44), blink=9)
        TL.location, TL.rotation_euler = (1.28, -.06, 1.36), (0, -.10 + .05 * math.sin(2 * t), -.12)
        p = W_ @ Vector((-.35, -.10, 1.18))
        bu(T, t, lt, b, p.x, p.y, .30, z=p.z, look=(.5, .1), wide=.7, brow=.8, tilt=.12 * math.sin(1.7 * t), arms=(1.5 + .15 * math.sin(8 * t), .9), blink=lt - 1.1)
        q = W_ @ Vector(fn)
        for i, o in enumerate(SM):
            h = (.45 * t + i / 16) % 1
            o.location = (q.x - 2.6 * h - .3 * h * math.sin(9 * i), q.y + .3 * h, q.z + 1.2 * h ** .7)
            o.scale = (.10 + .42 * h,) * 3
        ph = .55 * lt
        s = np.linspace(0, 1.9, 90)
        a = 2 * PI * (ph - s / 2.3)
        X_ = np.stack([1.75 - 1.6 * u * .3 - s, np.full(90, 4.55), .20 + .62 * np.sin(a)], 1)
        X_[:, 2] += .1 * np.array([oc.at(v, 4.55) for v in X_[:, 0]])
        e.put(X_, t, look=(.4, .3), wide=.6, yaw=.9, tilt=.3 * math.cos(2 * PI * ph), blink=lt - 1.8, smile=1.4)
        dolly(u, (-.95, -1.4, 1.05), (.55, -1.0, 1.75), (.0, 5.6, 1.35), (.15, 5.6, 1.45), 23, (.05, -.06))
        return {}
    return anim


def s_carpet(S, T):
    """The ocean as a carpet in a hall: Burghi with a lantern lifts its corner and looks underneath; waves ripple through the cloth; under it a starfish sweeps the dust, annoyed."""
    P.air("rom41", .55, (0, 3, .8))
    U.planks(-2, 7, 6., 0)
    hb(mat("e_std", (.42, .22, .070), .9, bump=.2, bscale=9), None, (0, 6.4, 2.), (7, .08, 2.))
    for i in range(3):
        hb(GOLD(), None, (-2.6 + 2.6 * i, 6.28, 2.15), (.62, .04, .46), bevel=.02)
        hb(mat("e_fr%d" % i, ((.10, .24, .12), (.50, .30, .08), (.22, .30, .10))[i], .8, bump=.5, bscale=3), None, (-2.6 + 2.6 * i, 6.24, 2.15), (.54, .02, .38), bevel=.004)
    n = 120
    g = K.pbr("e_ocp", (.028, .20, .13), .6, coat=.5, bump=.4, bscale=40, col2=(.05, .30, .17), cscale=2.)
    CP = K.mesh("ocp", np.zeros((n * n, 3)), OK.grid(n, n), g, None)
    FR = W.Dots(700, (.82, .84, .62), .2, "e_frg")
    b, e = S0.burghi(), Eel(r=.07)
    SF = K.empty("sfs", (-.10, 2.45, .0))
    sm = mat("e_sfs", (.66, .26, .050), .8, bump=.6, bscale=40)
    for i in range(5):
        a = 2 * PI * i / 5 + PI / 2
        K.tube("sfa", [(0, 0, .16), (.10 * math.cos(a), 0, .16 + .10 * math.sin(a)), (.21 * math.cos(a), 0, .16 + .21 * math.sin(a))], .055, sm, SF, [1.1, .9, .35])
    for s in (-1, 1):
        ball(S0.CREAM(), SF, (s * .040, -.055, .20), .032)
        ball(S0.INK(), SF, (s * .036, -.085, .195), .014)
    BM = K.empty("brm", (0, 0, 0), SF)
    cyl(S0.WALN(0), BM, (0, 0, .14), .010, .40)
    for i in range(7):
        hb(U.SAFF(), BM, (-.045 + .015 * i, 0, -.10), (.006, .02, .05), (0, .15 * (i - 3) * -.4, 0), .002)
    LT = K.light("POINT", (-.5, 2.2, .7), 26, (1, .68, .30), .10)
    LT.visible_glossy = False
    keylight(1., (0, 3, .9))
    A_, C_ = np.meshgrid(np.linspace(-2.5, 2.7, n), np.linspace(2.35, 5.6, n))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .30))
        h = .10 + .07 * np.sin(2.1 * A_ + 1.6 * t) * np.sin(1.7 * C_ - 1.2 * t) + .05 * np.sin(5 * A_ + 2.3 * C_ + 2.4 * t)
        d = np.sqrt((A_ + .45) ** 2 + (1.4 * (C_ - 2.35)) ** 2)
        lf = np.exp(-(d / .85) ** 2) * (.95 + .03 * math.sin(4 * t)) * k
        X_ = np.stack([A_, C_ + .35 * lf, h + lf], -1)
        A.put(CP, X_.reshape(-1, 3))
        FR.set(X_[np.random.default_rng(1).integers(0, n, 700), np.random.default_rng(2).integers(0, n, 700)] + np.array((0, 0, .012)), np.where(np.arange(700) % 3, .009, .015))
        bu(T, t, lt, b, -1.18, 2.42, .75, z=.02, look=(.5, -.7), wide=.9, brow=.6, tilt=.10, nod=.16, arms=(.6, lerp(.8, 1.35, k)), blink=lt - 1.1)
        SF.scale = (max(.001, ease(seg(u, .22, .32))) * 1.25,) * 3
        BM.location, BM.rotation_euler = (.24 + .10 * math.sin(7 * t), -.06, .10), (0, .35 * math.sin(7 * t), 0)
        SF.rotation_euler = (0, .08 * math.sin(7 * t), .15)
        e.put(S0.swim(t, (1.05, 3.3, .75), 1.9, 90, .13, 0, 0), t, look=(-.6, .0), wide=.7, yaw=-.6, blink=lt - 1.8, brow=.7)
        dolly(u, (.65, -.70, 1.35), (-.50, -.35, 1.15), (.05, 3.0, .72), (-.15, 3.0, .75), 23, (.06, -.05))
        return {}
    return anim


def s_grow(S, T):
    """Under water: a ruler as long as a road; glass leaves swim along it from the left and grow with every mark; Ziad rides the last and largest and holds on to its fin."""
    S0.under(1.1, tgt=(0, 4, 1.2))
    K.mesh("snd", [(-22, -4, 0), (22, -4, 0), (22, 16, 0), (-22, 16, 0)], [(0, 1, 2, 3)], K.pbr("e_sea", (.34, .30, .13), .95, bump=.8, bscale=9), None)
    S0.ruler(None, (-3.4, 4.0, .42), 7.2, .62, (-.35, 0, 0), 40)
    LV = [S0.Leaf(1., name="gr%d" % i) for i in range(7)]
    z, e = S0.ziad(), Eel(r=.06)
    MT = S0.Motes(130)
    CR = K.empty("crd", (-3.15, 3.9, 1.0))

    def cr():
        V.lathe("crb", [(0, 0), (.20, .02), (.27, .14), (.28, .16), (.24, .15), (.17, .05), (0, .04)], S0.WALN(0), CR, n=50, sx=1.4, sy=.9)
        for s in (-1, 1):
            K.tube("crr", [(s * .22, -.22, .02), (s * .22, -.10, -.06), (s * .22, .10, -.06), (s * .22, .22, .02)], .022, S0.WALN(1), CR)
        ball(S0.CREAM(), CR, (0, 0, .12), (.25, .16, .06))
    cr()
    keylight(.8, (0, 3.6, 1.2))

    def anim(t, lt, u):
        MT.set(t)
        CR.rotation_euler.x = .15 * math.sin(2 * t)
        for i, l_ in enumerate(LV):
            f = ((i / 7) + .045 * lt) % 1
            s = .16 + 1.15 * f
            x = -2.9 + 5.6 * f ** 1.12
            y = 3.55
            z_ = 1.05 + .30 * f + .06 * math.sin(1.6 * t + i)
            l_.set((x, y, z_), t + i, 0, (.08 * math.sin(t + i), .06 * math.sin(1.3 * t + i), .10), s, look=(.3, .1), blink=(lt - .4 * i) % 2.6, wide=.6)
        f = (6 / 7 + .045 * lt) % 1 if (6 / 7 + .045 * lt) < 1 else .999
        x = -2.9 + 5.6 * f ** 1.12
        z.location = (x - .15, 3.5, .70 + .06 * math.sin(1.6 * t + 6))
        z.rotation_euler = (0, 0, 0)
        zi(T, t, z, (.44, -.26, 1.22 + .08 * math.sin(3 * t), .3, .3), (-.40, -.30, 1.16 + .06 * math.sin(3 * t + 1), -.3, .3), 1, yaw=-.35, pitch=.03, tilt=.06 * math.sin(2 * t), brows=.9, blink=lt - .9)
        e.put(S0.swim(t, (-1.0, 3.0, .62), 1.5, 90, .10, 0, 0), t, look=(.2, .6), wide=.6, yaw=.6, blink=lt - 1.3, smile=1.2)
        dolly(u, (-.95, -.75, 1.10), (.55, -.50, 1.55), (-.35, 3.7, 1.18), (.30, 3.7, 1.30), 21, (-.05, .05))
        return {}
    return anim


def _isle(k_size, dist, night=.0):
    """A tiny island of weed with a cradle on it, far away or near."""
    E = K.empty("isl", (0, dist, 0))
    r = random.Random(4)
    for i in range(60):
        a, q = r.uniform(0, 6.28), r.random() ** .5
        ball(mat("e_wd%d" % (i % 3), ((.66, .42, .050), (.50, .34, .040), (.78, .54, .09))[i % 3], .6, coat=.4, sss=.1), E, (1.1 * q * math.cos(a), .7 * q * math.sin(a), .10 * (1 - q)), (r.uniform(.12, .22), r.uniform(.1, .2), r.uniform(.05, .10)), (0, 0, a))
    CR = K.empty("crd", (0, 0, .30), E)
    V.lathe("crb", [(0, 0), (.30, .02), (.40, .20), (.42, .24), (.36, .22), (.26, .07), (0, .06)], S0.WALN(0), CR, n=50, sx=1.4, sy=.9)
    for s in (-1, 1):
        K.tube("crr", [(s * .34, -.32, .04), (s * .34, -.14, -.08), (s * .34, .14, -.08), (s * .34, .32, .04)], .032, S0.WALN(1), CR)
    ball(S0.CREAM(), CR, (0, 0, .18), (.38, .24, .09))
    V.lathe("crh", [(.30, 0), (.30, .04), (.22, .26), (.0, .34)], TOM(), CR, n=50).location = (-.38, 0, .22)
    E.scale = (k_size,) * 3
    return E, CR


def s_far(S, T):
    """On a tiny rowing boat: Burghi's net holds a leaf as large as a tray; he looks through the wrong end of a telescope: on the edge of the world stands a cradle, small as a seed."""
    P.air("sea41", 1.05, (0, 4, 1))
    oc = U.Ocean(U.GLASSW(1), foam=0)
    IS, CR = _isle(1.0, 26)
    IS.location.x = 3.4
    BT = K.empty("bot", (0, 0, 0))
    v = []
    for i in range(28):
        q = i / 27
        w_ = .52 * (1 - abs(2 * q - 1) ** 3) ** .8 + .02
        for j in range(11):
            a = PI * j / 10
            v.append((-1.15 + 2.3 * q, w_ * math.cos(a), .42 + .16 * (2 * q - 1) ** 2 - .46 * math.sin(a) ** .7))
    m = K.mesh("bth", v, OK.grid(11, 28), TOM(), BT)
    md = m.modifiers.new("s", "SOLIDIFY")
    md.thickness = .05
    for x in (-.55, .15):
        hb(S0.WALN(0), BT, (x, 0, .34), (.10, .46, .02))
    b, z = S0.burghi(), S0.ziad()
    N_ = K.empty("net", (0, 0, 0))
    _net(N_, .30, 1.1)
    l_ = Leaf(1.)
    TL = K.empty("tls", (0, 0, 0))
    for i in range(3):
        cyl(O.BRASS() if i % 2 else S0.WALN(1), TL, (0, .13 * i, 0), .075 - .014 * i, .15, (PI / 2, 0, 0))
    keylight(1., (0, 3.4, 1.4))

    def anim(t, lt, u):
        oc.set(1.1 * t, .34)
        oc.ride(BT, 0, 3.6, .10, .8, -.02)
        CR.rotation_euler.x = .2 * math.sin(2 * t)
        IS.location.z = oc.at(3.4, 26)
        h = BT.location.z
        bu(T, t, lt, b, -.42, 3.55, .55, z=h + .22, look=(.7, .1), wide=.9, brow=.7, tilt=.10 * math.sin(1.5 * t), arms=(1.35, 1.55), blink=lt - 1.0)
        N_.location, N_.rotation_euler = (.34, 3.05, h + 1.92 + .03 * math.sin(3 * t)), (0, -.85, .15)
        l_.set((.34, 3.0, h + 2.02 + .04 * math.sin(3 * t)), t, 0, (.3, .15 * math.sin(4 * t), .2), 1.05, look=(.3, .1), wide=1.1, blink=lt - 1.4, amp=1.2)
        z.location = (.95, 3.75, h - .10)
        z.rotation_euler = (0, 0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (.44, -.40, 1.44, .4, .5), ease(seg(u, .3, .5)), yaw=.55, pitch=.0, brows=.6, blink=lt - .7)
        TL.location, TL.rotation_euler = (-.50, 3.10, h + 1.68), (0, 0, .25)
        dolly(u, (-.75, -.35, 1.35), (.35, -.15, 1.50), (.30, 4.0, 1.25), (.55, 4.0, 1.30), 24, (-.06, .06))
        return {}
    return anim


def s_near(S, T):
    """The same boat, another sea, golden evening: now the leaf fits into a cup, and the cradle rocks so near that its shadow falls on them; Schmidt lifts his cap to it."""
    P.air("mud41", .95, (0, 4, 1))
    oc = U.Ocean(U.GLASSW(2), foam=0)
    IS, CR = _isle(1.5, 9.5)
    IS.location.x = 1.6
    BT = K.empty("bot", (0, 0, 0))
    v = []
    for i in range(28):
        q = i / 27
        w_ = .52 * (1 - abs(2 * q - 1) ** 3) ** .8 + .02
        for j in range(11):
            a = PI * j / 10
            v.append((-1.15 + 2.3 * q, w_ * math.cos(a), .42 + .16 * (2 * q - 1) ** 2 - .46 * math.sin(a) ** .7))
    m = K.mesh("bth", v, OK.grid(11, 28), mat("e_bt2", (.075, .20, .10), .5, coat=.6), BT)
    m.modifiers.new("s", "SOLIDIFY").thickness = .05
    f = _schmidt((0, 0, 0), 0, 1.0)
    e = Eel(r=.075)
    CU = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.075, 0), (.105, .15), (.095, .15), (.068, .02), (0, .02)], K.pbr("e_jar", (.78, .86, .62), .04, coat=1., alpha=.22), CU, n=50)
    V.lathe("cpw", [(0, .02), (.066, .02), (.088, .12), (0, .12)], K.pbr("e_twt", (.16, .40, .25), .05, alpha=.3, coat=1.), CU, n=50)
    l_ = Leaf(1.)
    g = random.Random(9)
    GL = [ball(glow("e_gls%d" % (i % 2), ((1, .72, .22), (1, .84, .42))[i % 2], 1.8), None, (g.uniform(-4, 5), g.uniform(5, 12), g.uniform(.4, 3.4)), .016) for i in range(50)]
    P0 = [o.location.copy() for o in GL]
    keylight(1., (0, 3.4, 1.4))

    def anim(t, lt, u):
        oc.set(1.1 * t, .30)
        oc.ride(BT, -.35, 3.6, -.12, .8, -.02)
        IS.location.z = oc.at(1.6, 9.5)
        CR.rotation_euler.x = .22 * math.sin(1.8 * t)
        h = BT.location.z
        k = ease(seg(u, .45, .65))
        f.R.location, f.R.rotation_euler = (-.30, 3.6, h + .20), (0, .05 * math.sin(1.3 * t), .15)
        f.pose(t, look=(lerp(.1, .8, k), lerp(-.4, .2, k)), yaw=.45 * k, brow=.4 + .5 * k, wide=.3 + .6 * k, a=(.32, -.46, 1.02), b=(-.38, lerp(-.30, -.15, k), lerp(.8, 1.45, k)), blink=lt - .8)
        CU.location = (.03, 3.10, h + 1.20 + .02 * math.sin(2 * t))
        l_.set((.03, 3.09, h + 1.275 + .02 * math.sin(2 * t)), t, 0, (0, .1 * math.sin(2 * t), .5 * math.sin(t)), .155, look=(.1, .1), wide=1., blink=lt - 1.5)
        e.put(S0.even([(-1.45, 2.95, h + .98 + .03 * math.sin(3 * t)), (-1.42, 3.1, h + .7), (-1.30, 3.25, h + .45), (-1.05, 3.4, h + .52), (-.75, 3.35, h + .56), (-.95, 3.5, h + .48)]), t, look=(.7, .2), wide=.8, yaw=.7, blink=lt - 1.1, brow=.9)
        for o, p in zip(GL, P0):
            o.location = p + Vector((.2 * math.sin(t + p.x), 0, .15 * math.sin(1.4 * t + 3 * p.y)))
        dolly(u, (.65, -.25, 1.40), (-.45, -.05, 1.30), (.05, 4.2, 1.25), (.25, 4.2, 1.35), 23, (.06, -.05))
        return {}
    return anim


def s_game(S, T):
    """Blind man's buff in the reeds of a golden sea floor: Burghi, a scarf over his eyes, gropes; when he turns the wrong way ice flowers grow on him, when he turns right little suns come up; the lady dances round him."""
    S0.under(1., tgt=(0, 3.4, 1.2))
    K.mesh("snd", [(-22, -4, 0), (22, -4, 0), (22, 16, 0), (-22, 16, 0)], [(0, 1, 2, 3)], K.pbr("e_sea", (.34, .30, .13), .95, bump=.8, bscale=9), None)
    WD = S0.Weed(26, ((-4, 4), (5.0, 8)), 4.2, (1.2, 2.6), 5)
    b, e = S0.burghi(), Eel(r=.08)
    H_ = bpy.data.objects["b_head"]
    SC = V.lathe("scf", [(.336, -.075), (.352, -.05), (.355, .05), (.338, .075)], TOM(), H_, n=70, sx=1.0, sy=.92)
    SC.location = (0, .015, .10)
    for s in (-1, 1):
        K.tube("sce", [(s * .02, .33, .10), (s * .16, .42, .16), (s * .30, .46, .02 + .08 * s)], .035, TOM(), H_, [1, .9, .5])
    ice = K.pbr("e_ice", (.62, .84, .70), .12, coat=1., bump=.3, bscale=30)
    r = random.Random(5)
    IC, SU = [], []
    for i in range(26):
        a = r.uniform(0, 6.28)
        E = K.empty("ice", (.40 * math.cos(a), .40 * math.sin(a), r.uniform(.1, 1.3)))
        for j in range(6):
            K.prim("cone", "icc", ice, E, loc=(.05 * math.cos(j * PI / 3), 0, .05 * math.sin(j * PI / 3)), rot=(0, PI / 2 - j * PI / 3, 0), radius1=.016, radius2=.002, depth=.10, vertices=6)
        IC.append((E, a, E.location.z))
    for i in range(9):
        SU.append((ball(glow("e_sun", (1, .52, .10), 1.5), None, (0, 0, 0), .07), i))
    keylight(.8, (0, 3.4, 1.2))

    def anim(t, lt, u):
        WD.set(t)
        cold, hot = seg(u, .28, .38) * 0 + (ease(seg(u, .30, .42)) - ease(seg(u, .50, .56))), ease(seg(u, .02, .10)) - ease(seg(u, .24, .30)) + ease(seg(u, .56, .68))
        rt = .7 * (hot - cold)
        bx = .55 * math.sin(1.1 * t)
        bu(T, t, lt, b, bx, 3.2, rt + .2 * math.sin(2 * t), z=.0, look=(0, 0), wide=.2, brow=.8, tilt=.10 * math.sin(2.3 * t) + .05 * cold * math.sin(40 * t), arms=(1.35 + .25 * math.sin(3 * t), 1.35 + .25 * math.sin(3 * t + 2)), blink=9)
        for i, (E, a, z_) in enumerate(IC):
            E.location = (bx + .46 * math.cos(a), 3.2 + .40 * math.sin(a) - .05, z_)
            E.rotation_euler.z = .3 * math.sin(i)
            E.scale = (max(.001, cold) * 1.25,) * 3
        for o, i in SU:
            a = 2 * PI * i / 9 + .9 * t
            o.location = (bx + .75 * math.cos(a), 3.2 + .45 * math.sin(a), .95 + .30 * math.sin(2 * a))
            o.scale = (max(.001, hot) * .075,) * 3
        s = np.linspace(0, 1, 90)
        a = 1.5 * t - 3.9 * s
        e.put(np.stack([bx * .6 + 1.25 * np.cos(a), 3.3 + 1.0 * np.sin(a), 1.0 + .35 * np.sin(2 * a + .5) + .1 * np.sin(6 * s - 5 * t)], 1), t, look=(.0, .0), wide=.6, yaw=.9 * math.copysign(1, -math.sin(1.5 * t)), blink=lt - 1.2, smile=1.6)
        dolly(u, (.55, -.85, 1.05), (-.50, -.65, 1.45), (.0, 3.3, 1.02), (.0, 3.3, 1.08), 22, (.06, -.06))
        return {}
    return anim


def s_first(S, T):
    """May 1904, a grey-gold morning on deck: a net is turned out, and a glass leaf slides on to the ruler; Schmidt and Ziad bend over it; it is as long as Burghi's claw."""
    oc = _deck(.95)
    hb(S0.WALN(0), None, (0, 2.9, .74), (1.35, .42, .04), bevel=.012)
    for x in (-1.2, 1.2):
        cyl(S0.WALN(1), None, (x, 2.9, .36), .05, .72)
    S0.ruler(None, (-.95, 2.72, .80), 1.9, .30, (-1.15, 0, 0), 19)
    f, z, b = _schmidt((-.95, 3.65, 0), .35, 1.1), S0.ziad(), S0.burghi()
    l_ = Leaf(1.)
    N_ = K.empty("net", (0, 0, 0))
    _net(N_, .24, 1.0)
    DR = [ball(K.pbr("e_drp", (.6, .8, .55), .03, coat=1., alpha=.5), None, (0, 0, -5), .018) for _ in range(16)]

    def anim(t, lt, u):
        oc.set(t, .4)
        dp = seg(u, .06, .26)
        N_.location, N_.rotation_euler = (-.25, 2.75, 1.58 + .3 * ease(seg(u, .3, .5))), (0, 2.3 * ease(seg(u, .02, .12)), .2)
        p = Vector((-.10, 2.75, 1.50)).lerp(Vector((.02, 2.64, .93)), dp ** 2)
        sl = .12 * math.sin(9 * max(0, u - .26)) * math.exp(-9 * max(0, u - .26))
        l_.set((p.x + sl, p.y, p.z), t, 0, (-.35, .0, .02), .62, look=(.1, .3), wide=1.1, blink=lt - 1.3, amp=.6)
        for i, o in enumerate(DR):
            q = (dp * 1.6 - .04 * i)
            o.location = (-.15 + .03 * (i % 5), 2.75 - .02 * (i % 3), 1.5 - 1.9 * q * q) if 0 < q < .65 else (0, 0, -5)
        k = ease(seg(u, .26, .42))
        f.pose(t, look=(.5, -.6), lean=.22 * k, yaw=.15, nod=.16, brow=.8 * k, wide=.9 * k, a=(.34, -.54, 1.10), b=(-.28, -.50, 1.0), blink=lt - .9)
        z.location = (.35, 3.75, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.18, -.52, 1.12, -.2, .3), ease(seg(u, .3, .45)), yaw=-.10, pitch=.26, lean=.10, brows=.8, blink=lt - .6)
        bu(T, t, lt, b, 1.45, 3.05, -.65, z=.04, look=(-.6, -.5), wide=.9, brow=.7, tilt=.08, nod=.10, arms=(1.35, .7), blink=lt - 1.6)
        dolly(u, (.70, -.40, 1.65), (-.35, .15, 1.50), (.05, 3.0, 1.12), (.02, 2.95, 1.08), 24, (.05, -.04))
        return {}
    return anim


def s_wheel(S, T):
    """Burghi at the wheel in an oilskin of ice: he spins it like a top; the horizon tilts, buckets, a stool, a cat and Schmidt slide past from right to left and back."""
    oc = _deck(1.)
    b, f = S0.burghi(), _schmidt((0, 0, 0), 0, 1.0)
    WH = K.empty("whl", (-.05, 2.52, .74))
    ring(S0.WALN(0), WH, (0, 0, 0), .44, .040, (PI / 2, 0, 0))
    cyl(O.BRASS(), WH, (0, 0, 0), .08, .10, (PI / 2, 0, 0))
    for i in range(8):
        a = PI * i / 4
        cyl(S0.WALN(1), WH, (.32 * math.cos(a), 0, .32 * math.sin(a)), .022, .62, (0, PI / 2 - a, 0))
    cyl(S0.WALN(1), None, (-.05, 2.70, .32), .09, .64)
    ice = K.pbr("e_ice", (.62, .84, .70), .12, coat=1., bump=.3, bscale=30)
    H_ = bpy.data.objects["b_head"]
    for i in range(9):
        K.prim("cone", "ici", ice, H_, loc=(-.24 + .06 * i, -.21 + .012 * abs(i - 4) ** 1.6, -.17 - .02 * (i % 3)), rot=(PI, 0, 0), radius1=.022, radius2=.002, depth=.13 + .05 * (i % 3), vertices=10)
    IT = []
    for i, (y, z_) in enumerate(((3.5, 0), (3.95, 0), (4.35, 0))):
        E = K.empty("itm", (0, y, z_))
        IT.append(E)
    S0.bucket(IT[0], (0, 0, 0), 1.)
    V.lathe("brl", [(0, 0), (.20, 0), (.27, .28), (.20, .56), (0, .56)], S0.WALN(0), IT[1], n=50)
    for z_ in (.12, .44):
        ring(O.BRASS(), IT[1], (0, 0, z_), .245, .014)
    c = mat("e_cat0", (.62, .30, .070), .95, bump=.6, bscale=40)
    ball(c, IT[2], (0, 0, .20), (.22, .13, .15))
    ball(c, IT[2], (.18, -.06, .42), (.13, .11, .115))
    for s in (-1, 1):
        K.prim("cone", "cea", c, IT[2], loc=(.18 + s * .075, -.05, .54), rot=(0, s * .2, 0), radius1=.04, radius2=.004, depth=.10, vertices=16)
        ball(glow("e_cye", (1, .78, .20), 1.6), IT[2], (.18 + s * .05, -.165, .43), (.026, .010, .030))
        ball(S0.INK(), IT[2], (.18 + s * .05, -.175, .43), (.007, .006, .024))
    K.tube("ctl", [(-.20, 0, .22), (-.36, 0, .34), (-.36, 0, .56)], .030, c, IT[2])

    def anim(t, lt, u):
        oc.set(t, .8)
        k = ease(seg(u, .10, .30))
        tl = .26 * k * math.sin(1.9 * max(0, lt - .35))
        WH.rotation_euler.y = 5.5 * max(0, lt - .3) ** 1.15
        shk = .02 * math.sin(38 * t) * (1 - k)
        bu(T, t, lt, b, -.05 + shk, 3.05, .02, z=0, look=(.4 * math.sin(3 * t), .1), wide=1.1, brow=-.3 + .8 * k, tilt=-.8 * tl, arms=(1.2 + .3 * math.sin(11 * t), 1.2 - .3 * math.sin(11 * t)), blink=lt - 1.1)
        for i, E in enumerate(IT):
            E.location.x = 2.0 * math.sin(1.9 * max(0, lt - .55 - .1 * i) + .9 - .7 * i) * (.6 + .4 * k)
            E.rotation_euler = (0, -.5 * tl, .8 * math.sin(2 * t + i) if i < 2 else 0)
        x = -2.1 * math.cos(1.9 * max(0, lt - .5))
        f.R.location, f.R.rotation_euler = (x, 3.85, 0), (0, .35 * math.sin(1.9 * lt), 0)
        f.pose(t, look=(.5, .2), brow=.9, wide=1.2, a=(.62, -.20, 1.10 + .15 * math.sin(9 * t)), b=(-.62, -.20, 1.10 - .15 * math.sin(9 * t)), blink=9)
        dolly(u, (-.55, -.70, 1.10), (.40, -.50, 1.35), (0, 3.2, 1.05), (0, 3.2, 1.12), 22, (.05 + tl, -.05 + tl))
        return {}
    return anim


def s_years(S, T):
    """From above: the sea is a round clock; the ship sails round and round on it like a hand, seasons run over the water, Schmidt's beard grows over the rail until it trails in the wake."""
    P.air("sea41", 1.15, (0, 5, 0))
    n = 160
    g = K.pbr("e_clk", (.028, .20, .13), .3, coat=.8, bump=.2, bscale=20, col2=(.05, .28, .16), cscale=1.5)
    th = np.linspace(0, 2 * PI, n)
    rr = np.linspace(0, 3.1, 60)
    TH, RR = np.meshgrid(th, rr)
    SE = K.mesh("ckw", np.zeros((60 * n, 3)), OK.grid(n, 60), g, None)
    ring(O.BRASS(), None, (0, 6, 0), 3.18, .14)
    ring(S0.WALN(1), None, (0, 6, -.08), 3.36, .10)
    for i in range(12):
        a = 2 * PI * i / 12
        E = K.empty("mrk", (2.72 * math.sin(a), 6 + 2.72 * math.cos(a), .16))
        E.rotation_euler.z = -a
        ball(U.SAFF(), E, (0, 0, 0), (.055, .055, .055) if i % 3 else (.10, .10, .08))
        hb(TOM() if i % 3 == 0 else S0.WALN(0), E, (0, 0, .07), (.012, .012, .10), bevel=.002)
    K.mesh("fl", [(-30, -10, -.4), (30, -10, -.4), (30, 40, -.4), (-30, 40, -.4)], [(0, 1, 2, 3)], mat("e_dsk", (.17, .10, .045), .6, coat=.4, bump=.4, bscale=3), None)
    E, M_, fn = S0.ship(None, .62)
    f = _schmidt((-1.55, 0, .54), 0, .75)
    f.R.parent = E
    BE = K.tube("brd", [(0, 0, 0)] * 24, .075, mat("e_brd", (.60, .46, .22), .95, bump=1., bscale=30), None, list(np.linspace(1.3, .35, 24)))
    LF = [ball(mat("e_sl%d" % (i % 4), ((.70, .46, .06), (.50, .19, .045), (.16, .30, .07), (.76, .68, .46))[i % 4], .7), None, (0, 0, 0), (.05, .035, .006)) for i in range(60)]
    q = np.random.default_rng(6).random((60, 5))
    keylight(1.1, (0, 5.8, .5))

    def anim(t, lt, u):
        h = .05 * np.sin(4 * RR - 2.4 * t) * np.sin(3 * TH) + .03 * np.sin(7 * RR * np.cos(TH) + 3 * t)
        A.put(SE, np.stack([RR * np.cos(TH), 6 + RR * np.sin(TH), h], -1).reshape(-1, 3))
        a = .9 + 2.6 * ease(u) * 2.4
        R_ = 1.85

        def pt(b_):
            return Vector((R_ * math.sin(b_), 6 + R_ * math.cos(b_), .06))
        E.location = pt(a) + Vector((0, 0, .03 * math.sin(3 * t)))
        E.rotation_euler = (.07 * math.sin(2 * t), .05 * math.sin(2.6 * t), -a)
        bpy.context.view_layer.update()
        f.R.rotation_euler = (0, 0, -.9)
        f.pose(t, look=(0, .1), brow=.4, wide=.2, a=(.30, -.40, .92), b=(-.30, -.40, .92), blink=lt - 1.)
        p0 = f.H.matrix_world @ Vector((0, -.20, -.02))
        L_ = .10 + 3.6 * ease(seg(u, .10, .95))
        P_ = []
        for i in range(24):
            s = i / 23
            b_ = a - (.62 + .50 * L_ * s)
            w_ = pt(b_) + Vector((.05 * math.sin(6 * s * L_ - 4 * t), 0, .07))
            k = ease(seg(s * L_, .0, .55))
            P_.append(tuple(p0.lerp(w_, k)))
        A.pts(BE, P_)
        for i, o in enumerate(LF):
            c = (q[i, 0] + .30 * lt * (.7 + .6 * q[i, 1])) % 1
            sea_ = int((u * 4 + q[i, 4] * .6) % 4)
            on = sea_ == i % 4
            o.location = (-3.6 + 7.2 * q[i, 2] + .4 * math.sin(5 * c + i), 3.4 + 5.2 * q[i, 3], 3.2 * (1 - c)) if on else (0, 0, -9)
            o.rotation_euler = (7 * c + i, 5 * c, i)
        dolly(u, (-1.1, .2, 4.6), (.9, .5, 5.2), (0, 5.75, .15), (0, 5.75, .1), 27, (-.08, .08))
        return {}
    return anim
