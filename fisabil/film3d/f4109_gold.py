"""FILM 41, scene 9: the sea without a shore.

Lines: 0 Z the Sargasso sea... the sea that has no shore! | 1 B without a shore?! where do I put my umbrella?! | 2 Z its borders are currents that turn... and over it float forests of gold! | 3 B so this is the cradle! we found it! the film is over! | 4 Z wait! do you see one egg? | 5 B no... | 6 Z do you see one mother? | 7 B no! we found the cradle empty?! | 8 Z children without mothers! and the mothers are far... in the rivers of Europe!"""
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
SOURCES = [(0, 0, "SLU"), (2, 2, "NOAA"), (6, 6, "SLU")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_bucket)), dict(t0=w(1) - .3, f=live(s_umbrella)), dict(t0=w(2) - .3, f=live(s_ring)), dict(t0=w(3) - .3, f=live(s_end)),
            dict(t0=w(4) - .3, f=live(s_egg)), dict(t0=w(5) - .3, f=live(s_no)), dict(t0=w(6) - .3, f=live(s_mother)), dict(t0=w(7) - .3, f=live(s_empty)),
            dict(t0=w(8) - .3, f=live(s_europe))]


def _gold(i):
    return mat("e_wd%d" % (i % 3), ((.66, .42, .050), (.50, .34, .040), (.78, .54, .09))[i % 3], .6, coat=.4, sss=.1)


class Rafts:
    """Mats of golden weed that ride on the water: tufts with leaves and berries."""

    def __init__(self, n=40, box_=((-9, 9), (4, 30)), seed=1, s=(.4, 1.1), near=()):
        r = random.Random(seed)
        PR = []
        for v in range(4):
            q = random.Random(v)
            E = K.empty("rfp", (0, 0, -30))
            for i in range(46):
                a, d = q.uniform(0, 6.28), q.random() ** .6
                x, y = math.cos(a) * d, .6 * math.sin(a) * d
                h = .10 * (1 - d) + q.uniform(-.02, .05)
                if i % 4 == 0:
                    ball(_gold(2), E, (x, y, h + .04), .035)
                else:
                    ball(_gold(i), E, (x, y, h), (q.uniform(.12, .24), .045, .014), (q.uniform(-.5, .5), q.uniform(-.7, .3), q.uniform(0, 6.28)))
            PR.append(E)
        self.R = []
        P_ = [(r.uniform(*box_[0]), box_[1][0] + (box_[1][1] - box_[1][0]) * r.random() ** 1.6, r.uniform(*s)) for _ in range(n)] + list(near)
        for i, (x, y, k) in enumerate(P_):
            E = K.empty("rft", (x, y, 0))
            for c in PR[i % 4].children:
                d = c.copy()
                bpy.context.scene.collection.objects.link(d)
                d.parent = E
            E.scale = (k,) * 3
            self.R.append((E, x, y, r.uniform(0, 6.28)))

    def set(self, oc, t):
        for E, x, y, a in self.R:
            oc.ride(E, x + .12 * math.sin(.7 * t + y), y, a, .7, .03)


def s_bucket(S, T):
    """A calm sea of glass with golden forests to the horizon, no land anywhere; in the middle the well's own bucket, large as a boat, with the lady as its figurehead, Burghi and Ziad inside; the camera sails round it."""
    P.air("sea41", 1.15, (0, 5, 1))
    oc = U.Ocean(U.GLASSW(1), foam=0)
    RF = Rafts(46, ((-14, 14), (6.5, 36)), 3, (.6, 1.5), ((-2.3, 4.2, .8), (2.4, 4.0, .9), (3.3, 6., 1.)))
    BK = S0.bucket(None, (0, 0, 0), 4.2, water=False)
    BE = BK[0] if isinstance(BK, (tuple, list)) else BK
    b, z, e = S0.burghi(), S0.ziad(), Eel(r=.10)
    keylight(1., (0, 5, 1.4))

    def anim(t, lt, u):
        oc.set(.9 * t, .20)
        RF.set(oc, t)
        oc.ride(BE, 0, 5.0, .15 * t, .8, -.32)
        h = BE.location.z
        sw = .06 * math.sin(1.3 * t)
        bu(T, t, lt, b, -.36, 4.85, .25 + .3 * math.sin(.8 * t), z=h + .42, look=(.7 * math.sin(1.1 * t), .1), wide=.8, brow=.7, tilt=sw, arms=(1.0, 1.4), blink=lt - 1.2)
        z.location = (.42, 5.05, h + .15)
        zi(T, t, z, (.55, -.22, 1.32, .6, .3), (-.30, -.36, 1.10, -.2, .2), ease(seg(u, .15, .4)), yaw=.35 * math.sin(.9 * t), brows=.7, tilt=sw, blink=lt - .9)
        e.put(S0.even([(1.20, 4.15, h + 1.42 + .03 * math.sin(2 * t)), (1.10, 4.35, h + 1.15), (.90, 4.55, h + 1.02), (.62, 4.72, h + .92), (.55, 4.9, h + .6), (.3, 5.1, h + .5), (0, 5.2, h + .5)]), t, look=(.3, .2), wide=.4, yaw=.25, blink=lt - 1.8, brow=.8, smile=1.3)
        a = lerp(-.42, .32, u)
        dolly(u, (6.2 * math.sin(-.42), 5 - 6.2 * math.cos(-.42), 1.1), (6.2 * math.sin(.30), 5 - 6.2 * math.cos(.30), 2.0), (0, 5, 1.05), (0, 5, 1.05), 24, (-.04, .05))
        del a
        return {}
    return anim


def s_umbrella(S, T):
    """Burghi with a deck chair and a parasol walks along a golden mat, plants the parasol: blub, it is gone; he sits down on the chair and goes down too, holding the ice cream up; a small crab takes it."""
    P.air("sea41", 1.15, (0, 4, 1))
    oc = U.Ocean(U.GLASSW(1), foam=0)
    RF = Rafts(36, ((-12, 12), (6., 34)), 5, (.6, 1.5), ((0, 3.6, 1.5), (-1.9, 4.0, 1.2), (1.9, 3.9, 1.2)))
    PS = K.empty("prs", (0, 0, 0))
    cyl(S0.WALN(0), PS, (0, 0, .75), .028, 1.6)
    n, m = 49, 9
    v = []
    for j in range(m):
        for i in range(n):
            a, q = 2 * PI * i / (n - 1), j / (m - 1)
            v.append((.92 * q * math.cos(a), .92 * q * math.sin(a), 1.62 - .34 * q ** 1.8 + .02 * abs(math.sin(4 * a)) * q))
    for k in range(8):
        i0 = k * 6
        fv = [tuple(v[j * n + i0 + i]) for j in range(m) for i in range(7)]
        K.mesh("prc", fv, OK.grid(7, m), S0.CREAM() if k % 2 else TOM(), PS)
    ball(O.BRASS(), PS, (0, 0, 1.66), .045)
    IC = K.empty("icm", (0, 0, 0))
    K.prim("cone", "icn", mat("e_wfl", (.62, .36, .11), .8, bump=.6, bscale=30), IC, loc=(0, 0, 0), rot=(PI, 0, 0), radius1=.075, radius2=.004, depth=.22, vertices=30)
    ball(U.SAFF(), IC, (0, 0, .15), .085)
    ball(TOM(), IC, (0, 0, .25), .03)
    b, z = S0.burghi(), S0.ziad()
    CB = AQ.crab(None, (.62, .16, .035), .55)
    CBE = CB[0] if isinstance(CB, (tuple, list)) else CB
    SP = S0.Splash()
    BB = [ball(K.pbr("e_bbq", (.85, .95, .70), .03, coat=1., alpha=.45), None, (0, 0, -5), .05) for _ in range(16)]
    keylight(1., (0, 3.8, 1.2))

    def anim(t, lt, u):
        oc.set(.9 * t, .14)
        RF.set(oc, t)
        w = oc.at(.1, 3.4)
        d = seg(u, .22, .52)
        PS.location = (.95, 3.55, w + .30 * (1 - ease(seg(u, .10, .20))) - 2.3 * d ** 1.6)
        PS.rotation_euler = (.1, .22 * math.sin(3 * t) * d + .08, 0)
        g = ease(seg(u, .55, .92))
        bu(T, t, lt, b, .05, 3.25, .20, z=w + .02 - .92 * g, look=(.6 * (1 - g), -.4 * (d > 0) * (1 - g)), wide=.8 + .5 * (d > 0), brow=.8, tilt=.10 * math.sin(2 * t), arms=(.8 + .7 * g, 1.55), blink=lt - 1.0)
        IC.location, IC.rotation_euler = (.62 - .02 * g, 2.98, w + 1.38 - .50 * g + .02 * math.sin(3 * t)), (0, .1 * math.sin(2 * t), 0)
        CBE.location, CBE.rotation_euler = (1.35 - .30 * g, 3.15, w + .10 + .02 * math.sin(4 * t)), (0, 0, .10 * math.sin(6 * t))
        SP.set(t, t - lt + (.40 * lt / max(u, 1e-6)), (.95, 3.55, w), .7)
        for i, o in enumerate(BB):
            q = (1.1 * t + i / 16) % 1
            on = d > .3
            o.location = (.95 + .16 * math.sin(7 * i), 3.45, w - .05 + .10 * q) if on else (0, 0, -5)
            o.scale = (.03 + .05 * q,) * 3
        z.location = (-1.65, 3.7, w - .05)
        zi(T, t, z, (.44, -.34, 1.16, .3, .3), (-.34, -.34, 1.08, -.3, .3), ease(seg(u, .35, .5)), yaw=.5, brows=.8, tilt=.10, blink=lt - .7)
        dolly(u, (-.65, -.75, 1.05), (.45, -.55, 1.45), (.05, 3.7, 1.0), (.10, 3.7, .90), 22, (-.05, .05))
        return {}
    return anim


def s_ring(S, T):
    """From a gull's height: the sea is a slow wheel; four bright currents run after one another round it, and in its hub all the gold gathers; a tiny bucket turns in the middle."""
    P.air("sea41", 1.2, (0, 6, 0))
    n = 170
    rr, th = np.linspace(0, 1, 90), np.linspace(0, 2 * PI, n)
    TH, RR = np.meshgrid(th, 9.5 * rr ** 1.1)
    SE = K.mesh("ckw", np.zeros((90 * n, 3)), OK.grid(n, 90), K.pbr("e_whs", (.020, .17, .11), .18, coat=1., bump=.35, bscale=14, col2=(.045, .30, .17), cscale=.8), None)
    N = 2600
    q = np.random.default_rng(4).random((N, 5))
    CU = W.Dots(N, (.80, .90, .62), .5, "e_cur")
    G_ = 900
    h_ = np.random.default_rng(5).random((G_, 5))
    WD = [W.Dots(G_ // 3, c, .25, "e_wg%d" % i) for i, c in enumerate(((.80, .48, .040), (.62, .40, .035), (.92, .62, .08)))]
    BK = S0.bucket(None, (0, 0, 0), .9, water=False)
    BE = BK[0] if isinstance(BK, (tuple, list)) else BK
    AR = []
    for i in range(4):
        E = K.empty("arw", (0, 0, 0))
        o = K.tube("arc", [(0, 0, 0)] * 20, .11, S0.CREAM(), None, list(np.linspace(.15, 1.2, 20)))
        hd = K.prim("cone", "arh", S0.CREAM(), E, loc=(0, 0, 0), rot=(0, PI / 2, 0), scale=(.35, 1, 1), radius1=.30, radius2=.0, depth=.46, vertices=40)
        AR.append((E, o, hd))
    GU = [K.empty("gul", (0, 0, 0)) for _ in range(3)]
    GW = []
    for E in GU:
        ball(S0.CREAM(), E, (0, 0, 0), (.09, .035, .03))
        W2 = []
        for s in (-1, 1):
            w_ = K.empty("glw", (0, 0, .01), E)
            hb(S0.CREAM(), w_, (0, s * .13, 0), (.035, .13, .005), bevel=.003)
            hb(S0.INK(), w_, (0, s * .27, 0), (.022, .03, .005), bevel=.003)
            W2.append((w_, s))
        GW.append(W2)
    keylight(1.1, (0, 6, .5))

    def anim(t, lt, u):
        hz = .06 * np.sin(2.2 * RR - 1.8 * t + 2 * TH) + .035 * np.sin(5 * RR * np.cos(TH) + 2 * t) - .28 * np.exp(-(RR / 3.) ** 2)
        A.put(SE, np.stack([RR * np.cos(TH), 7 + RR * np.sin(TH), hz], -1).reshape(-1, 3))
        w = -.42 * t
        R_ = 4.0 + .55 * (q[:, 1] - .5) + .30 * np.sin(4 * PI * q[:, 0] + t)
        a = 2 * PI * q[:, 0] + w * (1.1 - .2 * q[:, 1])
        CU.set(np.stack([R_ * np.cos(a), 7 + R_ * np.sin(a), .10 + .03 * q[:, 2]], 1), .012 + .026 * q[:, 3])
        rg = 2.6 * h_[:, 1] ** .6
        ag = 2 * PI * h_[:, 0] + w * .55 / (.5 + .3 * rg) + .35 * np.floor(3 * h_[:, 4])
        X_ = np.stack([rg * np.cos(ag), 7 + rg * np.sin(ag), -.20 + .07 * rg + .04 * np.sin(3 * t + 9 * h_[:, 2])], 1)
        for i, d in enumerate(WD):
            m = np.arange(G_) % 3 == i
            d.set(X_[m], .035 + .075 * h_[m, 3] ** 2)
        for i, (E, o, hd) in enumerate(AR):
            a1 = PI / 2 * i + 1.05 * w
            aa = a1 + np.linspace(1.05, .06, 20)
            A.pts(o, [(4.0 * math.cos(c), 7 + 4.0 * math.sin(c), .24 + .05 * math.sin(5 * c + 3 * t)) for c in aa])
            E.location = (4.0 * math.cos(a1), 7 + 4.0 * math.sin(a1), .26)
            E.rotation_euler = (0, 0, a1 - PI / 2)
        BE.location, BE.rotation_euler = (.25 * math.cos(w), 7 + .25 * math.sin(w), -.22 + .03 * math.sin(2 * t)), (.08 * math.sin(2 * t), .08 * math.sin(1.7 * t), w)
        for i, (E, W2) in enumerate(zip(GU, GW)):
            c = .5 * t + 2.1 * i
            E.location = (1.7 * math.cos(c) + .3 * i, 4.6 + .9 * math.sin(c), 3.1 + .3 * i)
            E.rotation_euler = (.3, 0, c + PI / 2)
            for w_, s in W2:
                w_.rotation_euler.x = s * (.25 + .45 * math.sin(7 * t + i))
        a = lerp(-.25, .25, u)
        dolly(u, (6.4 * math.sin(-.25), .2, 5.6), (6.4 * math.sin(.25), .4, 6.4), (0, 6.7, 0), (0, 6.8, 0), 24, (-.10, .10))
        del a
        return {}
    return anim


def s_end(S, T):
    """Burghi has rolled out a red carpet over the weed, throws confetti; a velvet curtain with tassels drops over the whole sea; then one hand comes under its hem and lifts it: Ziad, with one raised finger."""
    P.air("sea41", 1.1, (0, 4, 1))
    oc = U.Ocean(U.GLASSW(1), foam=0)
    RF = Rafts(36, ((-12, 12), (6., 34)), 7, (.6, 1.5), ((0, 3.6, 1.6), (-2., 3.9, 1.3), (2., 3.9, 1.3)))
    n, m = 220, 26
    vel = K.pbr("e_cur", (.42, .045, .018), .85, bump=.35, bscale=40, col2=(.34, .036, .015), cscale=3.)
    CT = K.mesh("crt", np.zeros((n * m, 3)), OK.grid(n, m), vel, None)
    HM = K.tube("hem", [(0, 0, 0)] * 60, .045, U.SAFF(), None)
    b, z, e = S0.burghi(), S0.ziad(), Eel(r=.075)
    CF = [(ball((U.SAFF(), TOM(), S0.CREAM(), mat("e_cf3", (.12, .28, .10), .7))[i % 4], None, (0, 0, -5), (.026, .004, .018)), i) for i in range(90)]
    q = np.random.default_rng(3).random((90, 5))
    keylight(1.1, (0, 3, 1.2))
    K.light("AREA", (0, -.4, 2.8), 90, (1, .80, .5), 1.8, (0, 3, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(.9 * t, .12)
        RF.set(oc, t)
        w = oc.at(0, 3.2)
        dr = ease(seg(u, .40, .60))
        up = ease(seg(u, .72, .86))
        a, c = np.meshgrid(np.linspace(-3.6, 3.6, n), np.linspace(0, 1, m))
        zb = lerp(3.6, w + .06, dr) + .012 * np.sin(6 * a + 5 * t)
        lift = up * 1.75 * np.exp(-((a - .95) / .62) ** 2)
        ztop = lerp(5.6, 3.6, dr)
        Zc = ztop + (zb + lift - ztop) * c
        X_ = np.stack([a + .02 * np.sin(20 * a), 3.45 + .10 * np.sin(9 * a + .6 * np.sin(2 * t) * c) * (.6 + .4 * c) - .1 * c * up, Zc], -1)
        A.put(CT, X_.reshape(-1, 3))
        hem = X_[-1][np.linspace(0, n - 1, 60).astype(int)]
        A.pts(HM, [tuple(p) for p in hem])
        bu(T, t, lt, b, -.75 + .1 * math.sin(3 * t), 2.55, .25 + 2 * PI * ease(seg(u, .12, .36)), z=w + .06 + .10 * abs(math.sin(7 * t)) * (u < .6), look=(lerp(.1, .8, up), .1), wide=.7 + .5 * up, brow=.9 - .6 * up, tilt=.10 * math.sin(4 * t), arms=(1.6, 1.6) if u < .62 else (1.0, 1.0), blink=lt - 1.3)
        for (o, i) in CF:
            d = lt - .35 - .02 * i * .6
            p = Vector((-.75 + (q[i, 0] - .5) * 3.6 * min(1, d), 2.4 - .5 * q[i, 1], w + 1.7 + 2.0 * d * (.7 + .5 * q[i, 2]) - 1.2 * d * d)) if d > 0 else Vector((0, 0, -9))
            o.location = p if p.z > w + .05 else (p.x, p.y, w + .06)
            o.rotation_euler = (7 * d + i, 5 * d, i)
        z.location = (.98, lerp(4.15, 3.72, up), w)
        zi(T, t, z, (.44, -.34, 1.50, .3, .3), (-.28, -.44, 1.46 + .05 * math.sin(6 * t), -.1, .6), 1, yaw=-.30, brows=-.3, blink=lt - 3.2)
        e.put(S0.even([(1.75, 2.6, w + .95 + .02 * math.sin(3 * t)), (1.78, 2.75, w + .7), (1.85, 2.9, w + .3), (1.6, 2.9, w + .10), (1.2, 2.8, w + .10), (1.5, 2.6, w + .10), (1.9, 2.7, w + .10)]), t, look=(-.6, .1), wide=.5, yaw=-.6, blink=lt - 1.6, brow=.8)
        dolly(u, (.55, -.85, 1.05), (-.30, -.55, 1.40), (0, 3.2, 1.10), (.05, 3.2, 1.12), 22, (.05, -.04))
        return {}
    return anim


def _golden(k=1.):
    """Under the golden roof: weed from above, slanting light, no bottom."""
    S0.under(1.2 * k, tgt=(0, 3.4, 1.2))
    RY = [ball(K.beam_mat("e_ry%d" % i, (1, .76, .30), .28), None, (-2.8 + 1.9 * i, 7.5, 2.4), (.30, .05, 5.2), (0, .30, 0)) for i in range(4)]
    keylight(.9 * k, (0, 3.4, 1.2))
    return RY


def s_egg(S, T):
    """Under the golden roof: Burghi, monocle on, plucks the round berries of the weed one after the other, shakes them at his ear, taps one: pop; Ziad opens a tiny drawer in a leaf; everywhere berries, nowhere an egg."""
    _golden()
    WD = S0.Weed(44, ((-3.6, 3.6), (3.3, 6.6)), 2.95, (.6, 1.9), 7)
    MT = S0.Motes(120)
    r = random.Random(8)
    BR = [(ball(_gold(2), None, (0, 0, 0), .06), r.uniform(-2.4, 2.4), r.uniform(2.9, 4.2), r.uniform(.3, 2.4), r.uniform(0, 6)) for _ in range(38)]
    b, z = S0.burghi(), S0.ziad()
    H_ = bpy.data.objects["b_head"]
    ring(O.BRASS(), H_, (.150, -.345, .09), .125, .016, (PI / 2, 0, 0))
    BA = ball(_gold(2), None, (0, 0, 0), .11)
    SH = [ball(_gold(i), None, (0, 0, -5), (.035, .006, .030)) for i in range(10)]
    g = np.random.default_rng(2).random((10, 3)) - .5

    def anim(t, lt, u):
        WD.set(t)
        MT.set(t)
        for o, x, y, z_, ph in BR:
            o.location = (x + .10 * math.sin(.9 * t + ph), y, z_ + .08 * math.sin(1.2 * t + ph))
        fl = .05 * math.sin(1.4 * t)
        bu(T, t, lt, b, -.55, 2.75, .25, z=.30 + fl, look=(.6, .3), wide=.6 + .6 * (u > .7), brow=.6, tilt=.18 * math.sin(1.1 * t), arms=(1.0 + .2 * math.sin(3 * t), 1.55), blink=lt - 1.4)
        pp = seg(u, .70, .72)
        q = max(0, u - .71) * 4
        c = Vector((.02 + .015 * math.sin(26 * t) * (u < .68), 2.38, 1.62 + fl))
        BA.location, BA.scale = c, (.11 * (1 - pp) + .0001,) * 3
        for o, d in zip(SH, g):
            o.location = c + Vector(tuple(d * (1 - math.exp(-3 * q)) * 1.3)) + Vector((0, 0, -.1 * q)) if pp > 0 else (0, 0, -5)
            o.rotation_euler = (6 * q, 5 * d[0] * q, 4 * d[1])
        z.location = (1.25, 3.05, .22 - fl)
        zi(T, t, z, (.40, -.38, 1.36 + .1 * math.sin(1.5 * t), .3, .5), (-.40, -.40, 1.10 + .08 * math.sin(1.7 * t), -.3, .3), 1, yaw=-.35 + .5 * math.sin(.9 * t), pitch=.05, brows=.5, tilt=.10 * math.sin(t), blink=lt - .8)
        dolly(u, (.75, -.55, 1.25), (-.45, -.40, 1.50), (.10, 3.2, 1.25), (.10, 3.2, 1.35), 23, (.07, -.06))
        return {}
    return anim


def s_no(S, T):
    """One word: Burghi's head pushes through the weed upside down, very close, his cap falls upward past us; he shakes his head."""
    _golden(1.1)
    WD = S0.Weed(40, ((-2.4, 2.4), (2.6, 4.8)), 3.2, (.8, 1.9), 11)
    b = S0.burghi(hat=False)
    CP = S0.cap(None, (0, 0, 0), 1., (.34, .17, .050))
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP
    MT = S0.Motes(70)

    def anim(t, lt, u):
        WD.set(t, .5)
        MT.set(t)
        k = ease(seg(u, .0, .22))
        bu(T, t, lt, b, .0, 2.35, .0, z=0, look=(0, -.1), wide=.9, brow=1., tilt=.0, arms=(.9, .9), blink=lt - .9)
        b.rotation_euler = (0, PI, .30 * math.sin(6.5 * lt) * seg(u, .2, .3))
        b.location = (.05, 2.35, lerp(4.1, 2.62, k) + .03 * math.sin(2 * t))
        CPE.location, CPE.rotation_euler = (.62 + .1 * math.sin(2 * t), 2.2, 1.15 - .25 * lt + .0), (.4, .5 * math.sin(2 * t), t)
        dolly(u, (.16, .05, 1.10), (-.10, .20, 1.22), (0, 2.6, 1.25), (0, 2.6, 1.30), 26, (.05, -.05))
        return {}
    return anim


def s_mother(S, T):
    """Burghi shows a framed portrait of a mother eel to everyone he meets: a crab, two fish, a shrimp that shrug; Ziad's lamp sweeps through empty water; the lady looks at the portrait and knows nobody."""
    _golden()
    WD = S0.Weed(34, ((-4, 4), (4.6, 7.4)), 3.3, (.6, 1.9), 21)
    MT = S0.Motes(120)
    FR = K.empty("frm", (0, 0, 0))
    hb(GOLD(), FR, (0, 0, 0), (.27, .03, .33), bevel=.02)
    hb(mat("e_bkd", (.075, .17, .095), .9), FR, (0, -.028, 0), (.215, .01, .275), bevel=.004)
    pe = K.tube("ppe", [(x, -.045, z_) for x, z_ in S0.even([(.02, .10), (-.05, .02), (-.10, -.08), (-.02, -.17), (.09, -.19), (.13, -.12)], 30)], .040, mat("e_ppe", (.44, .38, .07), .5), FR, list(np.linspace(1, .4, 30)))      # noqa: F841
    ball(mat("e_ppe", (.44, .38, .07), .5), FR, (.02, -.05, .115), (.060, .03, .050))
    for s in (-1, 1):
        ball(S0.CREAM(), FR, (.02 + s * .025, -.082, .135), .020)
        ball(S0.INK(), FR, (.02 + s * .025, -.100, .135), .009)
    ring(S0.CREAM(), FR, (.02, -.055, .17), .045, .012, (.3, 0, 0))
    fs = [AQ.fish(None, (.72, .30, .045), (.10, .20, .08), .9, 1), AQ.fish(None, (.60, .42, .07), (.36, .13, .03), .75, 2)]
    fe = [f[0] if isinstance(f, (tuple, list)) else f for f in fs]
    CB = AQ.crab(None, (.62, .16, .035), .7)
    CBE = CB[0] if isinstance(CB, (tuple, list)) else CB
    RAF = K.empty("raf", (1.55, 3.0, .55))
    r = random.Random(3)
    for i in range(26):
        a, d = r.uniform(0, 6.28), r.random() ** .6
        ball(_gold(i), RAF, (.55 * d * math.cos(a), .3 * d * math.sin(a), -.06 * d), (r.uniform(.08, .15), .04, .015), (r.uniform(-.4, .4), r.uniform(-.4, .4), a))
    b, z, e = S0.burghi(), S0.ziad(), Eel(r=.075)
    BM = K.empty("bmm", (0, 0, 0))
    ball(K.beam_mat("e_tbm", (1, .80, .40), .5), BM, (0, 0, 1.6), (.30, .30, 1.6))

    def anim(t, lt, u):
        WD.set(t)
        MT.set(t)
        fl = .05 * math.sin(1.4 * t)
        bu(T, t, lt, b, -.35, 2.70, .45, z=.25 + fl, look=(.7, .1), wide=.7, brow=.9, tilt=.10 * math.sin(1.7 * t), arms=(1.0, 1.4), blink=lt - 1.3)
        FR.location, FR.rotation_euler = (.38, 2.30, 1.36 + fl), (0, .06 * math.sin(3 * t), .28)
        sh = abs(math.sin(4.2 * t)) * (u > .35)
        CBE.location, CBE.rotation_euler = (1.45, 2.85, .62 + .05 * sh), (0, .10 * math.sin(4.2 * t) * (u > .35), -.3)
        RAF.location.z = .58
        for i, E in enumerate(fe):
            E.location = (1.25 + .55 * i, 3.3 + .2 * i, 1.35 + .38 * i + .06 * math.sin(2 * t + i))
            E.rotation_euler = (.30 * math.sin(4 * t + i) * (u > .35), 0, PI + .25 * math.sin(6 * t + i) * (u > .35))
        z.location = (-1.75, 3.55, .15 - fl)
        zi(T, t, z, (.52, -.34, 1.30, .4, .3), (-.34, -.34, 1.10, -.3, .3), 1, yaw=.4 + .3 * math.sin(t), brows=.5, blink=lt - .8)
        BM.location, BM.rotation_euler = (-1.20, 3.25, 1.45), (-.5, 1.15 + .45 * math.sin(1.1 * t), 0)
        e.put(S0.even([(-1.02, 2.35, 1.02 + fl), (-1.12, 2.45, .78), (-1.35, 2.6, .55), (-1.7, 2.7, .50), (-2.1, 2.8, .60), (-2.45, 2.9, .52)]), t, look=(.8, .4), wide=.6, yaw=.65, tilt=-.12, blink=lt - 1.7, brow=1., smile=-.4)
        dolly(u, (-.60, -.60, 1.15), (.45, -.50, 1.45), (.05, 3.0, 1.08), (.15, 3.0, 1.12), 22, (-.06, .06))
        return {}
    return anim


def s_empty(S, T):
    """A huge cradle hangs from the golden roof on ropes of weed and rocks; all three look in over the edge; inside only a pillow with a small dent; one bubble rises from it."""
    _golden()
    WD = S0.Weed(40, ((-4, 4), (4.4, 7.4)), 3.6, (.6, 1.7), 31)
    MT = S0.Motes(110)
    CR = K.empty("crd", (0, 3.0, .35))
    v = []
    for i in range(41):
        for j in range(15):
            q, a = 2 * i / 40 - 1, PI * j / 14
            w_ = .55 * (1 - .12 * q * q)
            v.append((1.15 * q * (1 + .06 * math.cos(a) ** 2), w_ * math.cos(a), .52 + .16 * abs(q) ** 3 - .55 * math.sin(a) ** .8))
    m = K.mesh("crb", v, OK.grid(15, 41), S0.WALN(0), CR)
    m.modifiers.new("s", "SOLIDIFY").thickness = .06
    for s in (-1, 1):
        hb(S0.WALN(1), CR, (s * 1.18, 0, .42), (.045, .54, .42), bevel=.10)
        ball(GOLD(), CR, (s * 1.22, 0, .66), .06)
        for y in (-.42, .42):
            K.tube("crp", [(s * 1.12, y, .75), (s * 1.05, y * .7, 1.7), (s * .95, y * .5, 3.2)], .040, _gold(0), CR)
    PL = ball(S0.CREAM(), CR, (0, -.05, .30), (.98, .46, .17))                          # noqa: F841
    ball(mat("e_dnt", (.62, .52, .32), .95), CR, (0, -.10, .435), (.20, .12, .040))
    hb(mat("e_blk", (.10, .22, .10), .95, bump=.6, bscale=30), CR, (.62, -.05, .40), (.42, .45, .07), (0, .25, 0), .05)
    BB = ball(K.pbr("e_bbq", (.85, .95, .70), .03, coat=1., alpha=.45), None, (0, 0, 0), .06)
    b, z, e = S0.burghi(), S0.ziad(), Eel(r=.085)
    K.light("AREA", (0, 2.2, 3.2), 50, (1, .80, .42), .8, (0, 3, .7)).visible_glossy = False

    def anim(t, lt, u):
        WD.set(t)
        MT.set(t)
        CR.rotation_euler = (.10 * math.sin(1.5 * t), 0, 0)
        fl = .04 * math.sin(1.5 * t)
        k = ease(seg(u, .10, .30))
        bu(T, t, lt, b, -.52, 3.95, .15, z=.55 + .15 * k + fl, look=(.1, -.7 + .8 * seg(u, .55, .65)), wide=1.1, brow=1.1, nod=.16 * (1 - seg(u, .55, .65)), tilt=.07 * math.sin(2 * t), arms=(1.35, 1.35), blink=lt - 1.0)
        z.location = (.60, 3.95, .28 - fl)
        zi(T, t, z, (.34, -.40, 1.05, .3, .1), (-.28, -.40, 1.05, -.3, .1), 1, yaw=-.12, pitch=.26, brows=.9, lean=.06, blink=lt - .8)
        e.put(S0.even([(1.52, 2.55, 1.42 + fl), (1.66, 2.65, 1.15), (1.85, 2.8, .8), (1.75, 2.9, .45), (1.9, 3.1, .15), (2.3, 3.2, .05)]), t, look=(-.7, -.4), wide=.5, yaw=-.6, blink=lt - 1.5, brow=1.1, smile=-.7)
        q = seg(u, .38, .95)
        BB.location = (.0 + .06 * math.sin(7 * q), 2.75, .82 + 1.2 * q)
        BB.scale = (.055 * min(1, 8 * q) + .0001,) * 3
        dolly(u, (.55, -.35, 1.85), (-.30, .05, 2.05), (0, 3.2, 1.05), (0, 3.2, 1.08), 24, (.05, -.05))
        return {}
    return anim


def s_europe(S, T):
    """The Earth itself, near: over the ocean a swarm of glass leaves on its long road; and out of Europe's rivers, like needles in a cushion, stand small olive ladies and wave handkerchiefs."""
    P.air("nit41", .95, (0, 6, 0))
    O.stars(700, 6, 70., 1.5)
    E = G.earth((0, 6.2, -.2), 2.1)
    E = E[0] if isinstance(E, (tuple, list)) else E
    G.aim(E, -26, 42)
    bpy.context.view_layer.update()

    def at(lon, lat, h=1.0):
        return E.matrix_world @ (Vector(G.unit(lon, lat)) * h)
    TW = [(-7, 53), (-1, 46), (4, 51.5), (-8, 41), (10, 54), (12, 58), (12, 43)]
    LD = [Eel(r=.034, hat=True, n=40, name="ld%d" % i) for i in range(len(TW))]
    HK = [K.mesh("hkc", [(0, 0, 0)] * 36, OK.grid(6, 6), S0.CREAM(), None) for _ in TW]
    LV = [S0.Leaf(1., name="ev%d" % i) for i in range(9)]
    CR = K.empty("crd", (0, 0, 0))
    V.lathe("crb", [(0, 0), (.10, .01), (.14, .07), (.145, .08), (.12, .075), (.08, .02), (0, .02)], S0.WALN(0), CR, n=50, sx=1.4, sy=.9)
    ball(S0.CREAM(), CR, (0, 0, .06), (.13, .08, .03))
    DT = W.Dots(500, (1, .72, .26), 1.3, "e_way")
    q = np.random.default_rng(5).random((500, 3))
    a0, a1 = Vector(G.unit(-60, 27)), Vector(G.unit(-6, 48))
    om = math.acos(max(-1, min(1, a0.dot(a1))))

    def way(f, h=1.):
        p = (a0 * math.sin((1 - f) * om) + a1 * math.sin(f * om)) / math.sin(om)
        return E.matrix_world @ (p * h)
    keylight(1.1, (0, 4.5, .6))

    def anim(t, lt, u):
        G.aim(E, lerp(-34, -22, u), 41)
        bpy.context.view_layer.update()
        f = (q[:, 0] + .05 * t) % 1
        P_ = np.array([way(float(a), 1.01 + .02 * float(c)) for a, c in zip(f, q[:, 1])])
        P_ += (q - .5) * .10
        DT.set(P_, .006 + .010 * q[:, 2])
        c = way(0., 1.02)
        CR.location, CR.rotation_euler = c + Vector((0, -.02, 0)), (.25 * math.sin(2 * t), 0, .2)
        CR.scale = (1.5,) * 3
        for i, l_ in enumerate(LV):
            f = (i / 9 + .06 * lt) % 1
            p, p2 = way(f, 1.05), way(min(1, f + .02), 1.05)
            d = p2 - p
            l_.set(tuple(p + Vector((0, -.05, .04 * math.sin(2 * t + i)))), t + i, 0, (0, -math.atan2(d.z, abs(d.x) + 1e-6), 0), .10 + .16 * f, look=(.3, .1), blink=(lt - .3 * i) % 2.4, wide=.7)
        for i, ((lo, la), e, h) in enumerate(zip(TW, LD, HK)):
            p = at(lo, la, .99)
            n_ = (p - E.location).normalized()
            s = Vector((1, 0, 0)) * .05 * math.sin(3 * t + 1.7 * i)
            up = (n_ + Vector((0, -.25, .35))).normalized()
            L_ = .42 + .06 * (i % 3)
            e.put(S0.even([tuple(p + up * L_ + s), tuple(p + up * L_ * .7 + s * .4), tuple(p + up * L_ * .35 - s * .5), tuple(p)], 40), t, look=(-.6, -.3), wide=.4, yaw=-.4, blink=(lt - .35 * i) % 2.5, brow=.9)
            hx = p + up * L_ * .62 + Vector((.05, -.04, 0))
            A.put(h, np.array([tuple(hx + Vector((.035 * a + .01, -.01 * math.sin(9 * t + a + i), .06 + .028 * b_ + .02 * math.sin(8 * t + a + i)))) for b_ in range(6) for a in range(6)]))
        dolly(u, (-1.0, 1.2, 1.0), (.55, 1.6, 1.35), (-.15, 5, .45), (.30, 5, .62), 24, (-.06, .06))
        return {}
    return anim
