"""FILM 41, scene 14: the closed door.

Lines: 0 B here is the curtain! we shall see the wedding at last! | 1 Z we shall see nothing, Burghi. | 2 B why?! I brought a cake! | 3 Z until today... no human being has seen what happens there! | 4 B and not one egg?! with all these ships?! | 5 Z not one egg! they searched here in 2026... and the door is still closed! | 6 B look! Lady Lawlab is drawing us a heart... | 7 Z farewell, Lady Lawlab. you have found your cradle. | 8 B I am not crying! this is sea water!"""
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
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "SLU"), (5, 5, "SLU")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_curtain)), dict(t0=w(1) - .3, f=live(s_nothing)), dict(t0=w(2) - .3, f=live(s_cake)), dict(t0=w(3) - .3, f=live(s_audience)),
            dict(t0=w(4) - .3, f=live(s_ships)), dict(t0=w(5) - .3, f=live(s_door)), dict(t0=w(6) - .3, f=live(s_sign)), dict(t0=w(7) - .3, f=live(s_farewell)),
            dict(t0=w(8) - .3, f=live(s_tears))]


def _lady(r=.10, **k):
    e = Eel(r=r, **k)
    e.silver(1.)
    e.big = 1.7
    return e


def _gold(i):
    return mat("e_wd%d" % (i % 3), ((.66, .42, .050), (.50, .34, .040), (.78, .54, .09))[i % 3], .6, coat=.4, sss=.1)


class Drape:
    """A closed curtain of golden weed: strands side by side from top to bottom. set(t, open 0..1, x of the slit)."""

    def __init__(self, y=5.0, n=58, w=3.6, top=3.6, bot=-.4, seed=2, r=.040):
        g = np.random.default_rng(seed)
        self.S, self.top, self.bot, self.y = [], top, bot, y
        for i in range(n):
            x = -w + 2 * w * i / (n - 1)
            o = K.tube("drp", [(0, 0, 0)] * 10, r, _gold(i), None, [1] * 9 + [.4])
            LV = []
            for j in range(8):
                q = ball(_gold(i + j), None, (0, 0, 0), (.055, .055, .06) if j % 4 == 0 else (.13, .014, .050))
                LV.append((q, (j + g.uniform(.1, .9)) / 8, g.uniform(-.08, .08)))
            self.S.append((o, LV, x, g.uniform(0, 6), g.uniform(-.12, .12)))

    def set(self, t, open_=0., x0=0., wide=.95):
        for o, LV, x, ph, dy in self.S:
            d = x - x0
            push = open_ * math.copysign(1, d if d else 1) * max(0, wide - .55 * abs(d)) if abs(d) < wide / .55 else 0
            P_ = []
            for j in range(10):
                f = j / 9
                P_.append(Vector((x + push * math.sin(PI * min(1, .15 + f)) ** .7 * (.35 + .65 * f) + .06 * math.sin(1.2 * t + ph + 3 * f), self.y + dy + .05 * math.sin(1.0 * t + ph), lerp(self.top, self.bot, f))))
            A.pts(o, P_)
            for q, f, dx in LV:
                k = f * 9
                i = min(8, int(k))
                q.location = P_[i].lerp(P_[i + 1], k - i) + Vector((dx, -.05, 0))
                q.rotation_euler = (0, .6 * math.sin(7 * f + ph) + .15 * math.sin(1.4 * t + ph), 0)


def _deep(k=1., tgt=(0, 3.4, 1.2)):
    S0.under(.95 * k, tgt=tgt)
    keylight(.9 * k, tgt)
    return S0.Motes(130)


def _glow_behind(k=1.):
    """Light behind the curtain that nobody may see."""
    K.light("AREA", (0, 7.5, 1.6), 260 * k, (1, .62, .20), 2.6, (0, 4, 1.3)).visible_glossy = False
    ball(K.beam_mat("e_gbh", (1, .62, .20), .55), None, (0, 6.6, 1.6), (2.6, .3, 2.3))


def s_curtain(S, T):
    """A curtain of golden weed from the roof of the sea to the dark; warm light glimmers through its gaps; Burghi with bow tie and opera glasses has put up three folding chairs and wipes the first one."""
    MT = _deep(1.05)
    _glow_behind()
    DP = Drape()
    b, z, e = S0.burghi(), S0.ziad(), _lady(.10)
    for s in (-1, 1):
        ball(TOM(), b, (s * .085, -.255, .845), (.075, .025, .050), (0, s * .3, 0))
    CH = []
    for i in range(3):
        E = K.empty("chr", (-1.55 + .95 * i, 3.7, .05 + .04 * i))
        E.rotation_euler = (0, 0, .15 - .15 * i)
        hb(TOM(), E, (0, 0, .46), (.24, .22, .035), bevel=.02)
        hb(TOM(), E, (0, .22, .84), (.24, .025, .16), (-.12, 0, 0), .02)
        for x in (-.22, .22):
            K.tube("chl", [(x, -.20, 0), (x, .22, .95)], .020, O.BRASS(), E)
            K.tube("chl", [(x, .22, 0), (x, -.18, .46)], .020, O.BRASS(), E)
        CH.append(E)
    OG = K.empty("ogl", (0, 0, 0))
    for s in (-1, 1):
        cyl(O.BRASS(), OG, (s * .13, 0, 0), .085, .20, (PI / 2, 0, 0), 40)
        cyl(S0.INK(), OG, (s * .13, -.105, 0), .070, .01, (PI / 2, 0, 0), 40)
    cyl(O.BRASS(), OG, (0, 0, 0), .025, .16, (0, PI / 2, 0))
    cyl(S0.WALN(0), OG, (.24, 0, -.18), .018, .34)

    def anim(t, lt, u):
        MT.set(t, .06)
        DP.set(t, .10 * max(0, math.sin(1.4 * t)))
        fl = .04 * math.sin(1.5 * t)
        for i, E in enumerate(CH):
            E.location.z = .05 + .04 * math.sin(1.2 * t + i)
        k = ease(seg(u, .30, .44)) - ease(seg(u, .78, .88))
        bu(T, t, lt, b, .95, 2.95, -.35 + .2 * math.sin(2 * t), z=.08 + fl, look=(-.4, .1), wide=1., brow=1.1, tilt=.08 * math.sin(3 * t), arms=(1.45, 1.2 + .3 * math.sin(6 * t) * (1 - k)), blink=lt - 1.2)
        a = Vector((.52, 2.45, 1.05 + fl))
        c = Vector((.88, 2.50, 1.60 + fl))
        OG.location, OG.rotation_euler = a.lerp(c, k), (0, .1, -.35)
        z.location = (1.95, 3.6, .06 - fl)
        zi(T, t, z, (.24, -.34, 1.0, .1, .1), (-.24, -.34, 1.0, -.1, .1), 1, yaw=-.45, brows=.4, tilt=.05, blink=lt - .8)
        e.put(S0.swim(t, (-1.25, 3.0, 1.62), 1.8, 90, .10, 0, 0, 3.4), t, look=(.3, .5), wide=.4, yaw=.45, blink=lt - 1.6, brow=.9, smile=1.4)
        dolly(u, (-.65, -.95, 1.05), (.35, -.65, 1.50), (.0, 3.8, 1.30), (.05, 3.9, 1.35), 21, (-.05, .05))
        return {}
    return anim


def s_nothing(S, T):
    """Ziad comes between him and the curtain, very quiet, shakes his head; the light behind it goes softly down."""
    MT = _deep(.9)
    GL = K.light("AREA", (0, 7.5, 1.6), 220, (1, .62, .20), 2.6, (0, 4, 1.3))
    GL.visible_glossy = False
    BM = ball(K.beam_mat("e_gbh", (1, .62, .20), .50), None, (0, 6.6, 1.6), (2.6, .3, 2.3))
    DP = Drape(4.6)
    b, z = S0.burghi(), S0.ziad()

    def anim(t, lt, u):
        MT.set(t, .06)
        DP.set(t)
        dm = 1 - .75 * ease(seg(u, .3, .9))
        GL.data.energy = 220 * dm
        BM.scale = (2.6, .3, 2.3 * (.4 + .6 * dm))
        fl = .04 * math.sin(1.5 * t)
        z.location = (lerp(.95, .38, ease(seg(u, .0, .3))), 3.0, .02 + fl)
        sh = .30 * math.sin(5.2 * lt) * (seg(u, .30, .36) - seg(u, .72, .85))
        zi(T, t, z, (.38, -.34, 1.02, .3, .1), (-.34, -.44, 1.12, -.2, .3), 1, yaw=-.32 + sh, pitch=.04, brows=.25, blink=lt - .9)
        bu(T, t, lt, b, -.85, 2.65, .75, z=.05 - fl, look=(.6, .25), wide=.9, brow=lerp(.5, 1.2, u), tilt=-.10 * u, arms=(.9 - .3 * u, 1.2 - .5 * u), blink=lt - .7)
        dolly(u, (.25, -.10, 1.35), (-.15, .20, 1.40), (-.05, 3.0, 1.18), (-.02, 3.0, 1.22), 25, (.03, -.03))
        return {}
    return anim


def s_cake(S, T):
    """A wedding cake of five tiers, taller than Burghi, with two marzipan eels on top; cream drifts off in the current; it leans; he balances after it round in a circle."""
    MT = _deep(1.05)
    DP = Drape(5.2)
    b, z = S0.burghi(), S0.ziad()
    CK = K.empty("cke", (0, 0, 0))
    cr = K.pbr("e_icg", (.80, .68, .44), .6, sss=.25, bump=.15, bscale=20)
    TI = []
    zz = 0.
    cyl(O.BRASS(), CK, (0, 0, -.02), .50, .03, (0, 0, 0), 70)
    for i in range(5):
        r_, h = .44 - .075 * i, .23
        E = K.empty("tier", (0, 0, zz), CK)
        V.lathe("tir", [(0, 0), (r_, 0), (r_ + .008, .02), (r_, .05), (r_, h - .03), (r_ - .02, h), (0, h)], cr, E, n=70)
        n = int(26 * r_ / .44)
        for j in range(n):
            a = 2 * PI * j / n
            ball(U.SAFF() if i % 2 else TOM(), E, (r_ * math.cos(a), r_ * math.sin(a), .022), .026)
            ball(cr, E, (r_ * math.cos(a) * .95, r_ * math.sin(a) * .95, h), (.036, .036, .028))
        for j in range(8):
            a = 2 * PI * j / 8 + .3 * i
            K.tube("gar", [((r_ + .010) * math.cos(a + q * .10), (r_ + .010) * math.sin(a + q * .10), h * .72 - .05 * (1 - (q / 3.5) ** 2)) for q in (-3.5, -2, 0, 2, 3.5)], .010, U.SAFF() if i % 2 == 0 else TOM(), E)
        TI.append((E, zz))
        zz += h
    TP = K.empty("top", (0, 0, zz), CK)
    for s in (-1, 1):
        K.tube("mzp", [(s * .07 + s * .03 * math.sin(2.4 * q), 0, .20 * q) for q in np.linspace(0, 1, 7)], .024, mat("e_mz%d" % s, ((.40, .38, .10), (.56, .54, .40))[s > 0], .5), TP, [.5, .8, 1, 1, 1, 1, 1.2])
        for q in (-1, 1):
            ball(S0.CREAM(), TP, (s * .09 + q * .014, -.028, .215), .013)
            ball(S0.INK(), TP, (s * .09 + q * .014, -.040, .215), .006)
    CD = [ball(cr, None, (0, 0, -5), .04) for _ in range(16)]
    g = np.random.default_rng(3).random((16, 4))

    def anim(t, lt, u):
        MT.set(t, .06)
        DP.set(t)
        fl = .04 * math.sin(1.5 * t)
        ln = .20 * math.sin(3.6 * lt) * (.4 + u)
        bx = .20 + .5 * math.sin(3.6 * lt - .5) * (.3 + .7 * u)
        bu(T, t, lt, b, bx, 2.95, .10 * math.sin(3 * t), z=.03 + fl, look=(.8 * ln * 3, .7), wide=1.1, brow=1.1, tilt=.8 * ln, arms=(1.35, 1.35), blink=lt - 1.0)
        CK.location = (bx - .02, 2.42, .98 + fl)
        CK.scale = (.80,) * 3
        CK.rotation_euler = (0, .35 * ln, .5 * math.sin(t))
        for i, (E, z0) in enumerate(TI):
            E.location = (.055 * i * i * ln * 1.6, 0, z0)
            E.rotation_euler.y = .28 * ln * i / 4
        TP.location = (.055 * 25 * ln * 1.4, 0, zz)
        TP.rotation_euler.y = .5 * ln
        for i, o in enumerate(CD):
            f = (g[i, 0] + .28 * t) % 1
            o.location = (bx + .4 * (g[i, 1] - .5) + .9 * f * (g[i, 2] - .3), 2.5 + .3 * g[i, 3], 1.1 + 1.0 * g[i, 1] + .9 * f)
            o.scale = (.038 * (1 - f),) * 3
        z.location = (-1.55, 3.3, .05 - fl)
        zi(T, t, z, (.50, -.36, 1.24 + .1 * ln, .4, .3), (-.22, -.40, 1.16, -.1, .3), 1, yaw=.45, brows=.8, tilt=.08, blink=lt - .7)
        dolly(u, (.45, -.70, 1.25), (-.35, -.55, 1.45), (.0, 3.1, 1.32), (.05, 3.1, 1.36), 22, (.05, -.05))
        return {}
    return anim


def s_audience(S, T):
    """The other way round: rows of seats in the deep, and in them everyone who ever wanted to see it: the Greek with his wreath, the Roman, the student with his glasses, Schmidt with his ruler, a lady with a net; all look over our heads at the closed curtain and wait."""
    MT = _deep(1.0, (0, 3.6, 1.0))
    F_ = []

    def seat(x, y, z_):
        hb(TOM(), None, (x, y + .24, z_ + .62), (.31, .05, .50), bevel=.08)
        for s in (-1, 1):
            hb(S0.WALN(1), None, (x + s * .35, y + .02, z_ + .42), (.035, .24, .30), bevel=.02)
    L_ = [("expert1", -1.35, 2.75, 0), ("mason", -.45, 2.75, 0), ("sailor", .45, 2.75, 0), ("captain", 1.35, 2.75, 0), ("lady", -1.9, 3.85, .42), ("clerk1", -.92, 3.85, .42), ("officer", .0, 3.85, .42), ("lady", .92, 3.85, .42), ("curator", 1.9, 3.85, .42)]
    for i, (k, x, y, z_) in enumerate(L_):
        f = Z.folk(k, (x, y, z_ - .06), 0, .95)
        if i == 0:
            S0.robe(f, (.78, .68, .46), TOM(), True)
        elif i == 1:
            S0.robe(f, (.74, .60, .34), mat("e_sg", (.10, .24, .08), .8), True)
        elif i in (2, 3):
            S0.specs(f)
            if i == 2:
                S0.coat(f, (.70, .62, .42))
        F_.append((f, x))
        seat(x, y, z_)
    for j, (y, z_) in enumerate(((3.05, -.02), (4.2, .40))):
        hb(S0.WALN(j), None, (0, y, z_ - .22), (2.8 + .3 * j, .62, .20), bevel=.02)
    S0.ruler(None, (1.05, 2.22, .86), .62, .09, (-.3, 0, 0), 8)
    b, z = S0.burghi(), S0.ziad()
    for f, _ in F_:
        for o in f.H.children:
            if o.name.startswith("vs"):
                o.hide_render = True
    K.light("AREA", (0, -1.2, 2.2), 70, (1, .68, .28), 2.2, (0, 3.2, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        MT.set(t, .06)
        for i, (f, x) in enumerate(F_):
            w = seg(u, .30 + .03 * i, .36 + .03 * i) - seg(u, .52 + .03 * i, .58 + .03 * i)
            f.pose(t, look=(-.10 * x + .35 * w * (-1) ** i, .25), yaw=.4 * w * (-1) ** i, brow=.5, wide=.5, a=(.22, -.36, .80), b=(-.22, -.36, .80), blink=(lt - .27 * i) % 2.6, tilt=.05 * math.sin(1.1 * t + i), lean=.04 + .05 * math.sin(.9 * t + 2 * i))
        z.location = (2.45, 3.0, -.05 + .04 * math.sin(1.4 * t))
        zi(T, t, z, (.24, -.34, 1.0, .1, .1), (-.52, -.26, 1.12, -.5, .2), ease(seg(u, .06, .2)), yaw=-.30, brows=.4, blink=lt - .8)
        bu(T, t, lt, b, -2.55, 3.0, .35, z=-.02, look=(.4 + .3 * math.sin(1.6 * t), .1), wide=.9, brow=1., tilt=.08, arms=(.8, .9), blink=lt - 1.2)
        dolly(u, (-1.0, -1.35, 1.45), (.75, -1.15, 1.75), (-.10, 3.4, 1.05), (.10, 3.4, 1.08), 22, (-.04, .04))
        return {}
    return anim


def s_ships(S, T):
    """From below: dark keels of many ships close up the roof of the sea; from each hang lamps, nets, buckets, cameras on cables; Burghi swims from net to net and turns each inside out: nothing, nothing, a boot."""
    S0.under(1.15, tgt=(0, 3.4, 1.2))
    keylight(.95, (0, 3.2, 1.2))
    MT = S0.Motes(130)
    hm = [mat("e_kl%d" % i, c, .6, coat=.4, bump=.4, bscale=8) for i, c in enumerate(((.20, .085, .035), (.055, .10, .060), (.24, .16, .06)))]
    SH, HG = [], []
    spots = ((-2.6, 5.2, 1.25, .3), (.5, 4.6, 1.35, -.2), (3.1, 6.2, 1.2, .5), (-.9, 7.4, 1.2, 0), (-4.6, 7.8, 1.2, .2), (4.9, 8.4, 1.2, -.3))
    for i, (x, y, s, a) in enumerate(spots):
        E = K.empty("kel", (x, y, 3.05))
        n, m = 30, 13
        v = []
        for p in range(n):
            q = 2 * p / (n - 1) - 1
            w = .42 * (1 - abs(q) ** 2.6) ** .8 + .004
            for j in range(m):
                g_ = PI * j / (m - 1)
                v.append((1.55 * q, w * math.cos(g_), -.62 * math.sin(g_) ** .8 * (1 - .25 * abs(q) ** 3)))
        K.mesh("klm", v, OK.grid(m, n), hm[i % 3], E)
        hb(hm[(i + 1) % 3], E, (0, 0, -.62), (1.1, .03, .08), bevel=.01)
        PR = K.empty("prp", (-1.52, 0, -.35), E)
        for j in range(3):
            hb(O.BRASS(), PR, (0, .11 * math.cos(2.1 * j), .11 * math.sin(2.1 * j)), (.012, .055, .11), (2.1 * j + PI / 2, .35, 0), .01)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, a)
        SH.append((E, PR, x, y))
        for d in ((-.7, 0), (.55, 1)):
            L_ = 1.0 + .35 * ((i * 2 + d[1]) % 3)
            H = K.empty("hng", (x + d[0] * s, y - .1, 2.4))
            cyl(S0.INK(), H, (0, 0, -L_ / 2), .010, L_)
            G_ = K.empty("hgg", (0, 0, -L_), H)
            if (i + d[1]) % 3 == 0:
                cyl(O.BRASS(), G_, (0, 0, .05), .06, .05)
                ball(glow("e_lml", (1, .64, .24), 3.), G_, (0, 0, -.04), .075)
            elif (i + d[1]) % 3 == 1:
                nm = mat("e_net", (.72, .56, .26), .8)
                ring(O.BRASS(), G_, (0, 0, 0), .20, .014)
                for j in range(10):
                    c = 2 * PI * j / 10
                    K.tube("nts", [(.20 * math.cos(c) * (1 - .8 * q ** 1.6), .20 * math.sin(c) * (1 - .8 * q ** 1.6), -.42 * q) for q in (0, .35, .7, 1)], .006, nm, G_)
                for q in (.35, .7):
                    ring(nm, G_, (0, 0, -.42 * q), .20 * (1 - .8 * q ** 1.6), .005)
            else:
                hb(U.SAFF(), G_, (0, 0, -.06), (.11, .08, .08), bevel=.02)
                cyl(S0.INK(), G_, (0, -.09, -.06), .05, .05, (PI / 2, 0, 0), 30)
            HG.append((H, i + d[1]))
    b, z = S0.burghi(), S0.ziad()
    NT = K.empty("nt2", (0, 0, 0))
    nm = mat("e_net", (.72, .56, .26), .8)
    ring(O.BRASS(), NT, (0, 0, 0), .24, .016)
    for j in range(12):
        c = 2 * PI * j / 12
        K.tube("nts", [(.24 * math.cos(c) * (1 - .75 * q ** 1.6), .24 * math.sin(c) * (1 - .75 * q ** 1.6), .50 * q) for q in (0, .35, .7, 1)], .007, nm, NT)
    for q in (.35, .7):
        ring(nm, NT, (0, 0, .50 * q), .24 * (1 - .75 * q ** 1.6), .006)
    BO = K.empty("boo", (0, 0, 0))
    K.tube("bot", [(0, 0, .30), (0, 0, .05), (.03, 0, -.05), (.18, 0, -.07)], .085, mat("e_boo", (.20, .11, .045), .5, coat=.5), BO, [1, 1, 1.05, .7])
    hb(S0.INK(), BO, (.07, 0, -.14), (.17, .075, .02), bevel=.01)

    def anim(t, lt, u):
        MT.set(t, .08)
        for i, (E, PR, x, y) in enumerate(SH):
            E.location.z = 3.05 + .05 * math.sin(1.1 * t + i)
            E.rotation_euler.x = .06 * math.sin(1.0 * t + i)
            PR.rotation_euler.x = 3 * t
        for i, (H, k) in enumerate(HG):
            H.rotation_euler = (.05 * math.sin(1.3 * t + i), .10 * math.sin(1.1 * t + 1.7 * i), 0)
        fl = .06 * math.sin(1.8 * t)
        bu(T, t, lt, b, .02 + .10 * math.sin(2 * t), 2.75, .15, z=.28 + fl, look=(.3, .6 - 1.0 * seg(u, .5, .6)), wide=1.1, brow=1.1, tilt=.12 * math.sin(4 * t), arms=(1.2, 1.55), blink=lt - 1.0)
        NT.location, NT.rotation_euler = (.62, 2.38, 1.72 + fl), (.08 * math.sin(13 * t), .20 * math.sin(11 * t), 0)
        q = max(0, lt - .48 * lt / max(u, 1e-6)) if u > .48 else 0
        BO.location = (.62, 2.32, 1.75 + fl - .75 * q) if q > 0 else (0, 0, -5)
        BO.rotation_euler = (0, .9 * q, .5 * q)
        z.location = (-1.45, 3.1, .10 - fl)
        zi(T, t, z, (.46, -.32, 1.16 + .06 * math.sin(3 * t), .4, .1), (-.46, -.32, 1.16 + .06 * math.sin(3 * t), -.4, .1), 1, yaw=.4, pitch=-.08, brows=.8, tilt=.08, blink=lt - .8)
        dolly(u, (.55, -.95, .55), (-.35, -.85, .85), (.0, 3.6, 1.50), (.0, 3.6, 1.60), 20, (.06, -.06))
        return {}
    return anim


def s_door(S, T):
    """2026: a small yellow diving boat with one round eye glides up to the curtain; in the middle of it is a real door of woven weed with a shell for a knocker; the boat knocks, waits, its lamp goes round the frame; light under the door; nobody opens."""
    MT = _deep(.95)
    DP = Drape(5.0, 58, 3.8)
    DO = K.empty("dor", (.35, 4.55, .10))
    for i in range(9):
        x = -.52 + .13 * i
        h = 1.55 + .42 * math.sqrt(max(0, 1 - (x / .60) ** 2))
        K.tube("dow", [(x + .02 * math.sin(5 * q), 0, h * q) for q in np.linspace(0, 1, 8)], .072, _gold(i), DO)
    for j in range(4):
        K.tube("doh", [(-.60 + 1.2 * q, -.07 - .02 * math.cos(4 * PI * q), .28 + .40 * j) for q in np.linspace(0, 1, 9)], .040, _gold(j + 1), DO)
    K.tube("dof", [(-.68, 0, 0), (-.68, 0, 1.45), (-.50, 0, 1.88), (0, 0, 2.08), (.50, 0, 1.88), (.68, 0, 1.45), (.68, 0, 0)], .075, S0.WALN(0), DO)
    KN = K.empty("knk", (0, -.13, 1.25), DO)
    V.lathe("shk", [(0, 0), (.07, .015), (.11, .05), (.12, .07), (0, .06)], S0.CREAM(), KN, n=40).rotation_euler = (PI / 2, 0, 0)
    ring(O.BRASS(), KN, (0, -.09, -.07), .075, .013, (PI / 2, 0, 0))
    LG = ball(K.beam_mat("e_ldr", (1, .62, .20), 1.3), None, (.35, 4.30, .12), (.62, .30, .07))
    K.light("AREA", (.35, 4.2, .15), 18, (1, .62, .20), .6, (.35, 3.0, .6)).visible_glossy = False
    SU = K.empty("sub", (0, 0, 0))
    ball(U.SAFF(), SU, (0, 0, 0), (.62, .36, .36))
    ball(K.pbr("e_sgl", (.10, .26, .20), .04, coat=1.), SU, (.42, -.12, .04), (.25, .26, .25))
    ring(O.BRASS(), SU, (.40, -.10, .04), .27, .035, (0, PI / 2 - .2, -.3))
    ball(S0.CREAM(), SU, (.53, -.24, .08), (.12, .10, .13))
    PU = ball(S0.INK(), SU, (.60, -.325, .08), (.055, .035, .065))
    cyl(U.SAFF(), SU, (-.10, 0, .38), .16, .16, (0, 0, 0), 40)
    ring(O.BRASS(), SU, (-.10, 0, .46), .16, .02)
    PR = K.empty("prp", (-.66, 0, 0), SU)
    for j in range(3):
        hb(O.BRASS(), PR, (0, .11 * math.cos(2.1 * j), .11 * math.sin(2.1 * j)), (.012, .055, .12), (2.1 * j + PI / 2, .35, 0), .01)
    ARM = K.tube("arm", [(0, 0, 0)] * 6, .026, O.BRASS(), None)
    CLW = ball(O.BRASS(), None, (0, 0, 0), .05)
    BM = ball(K.beam_mat("e_sbm", (1, .84, .50), .6), None, (0, 0, 0), (.9, .24, .24))
    N_ = S0.number("2026", .36, None, (-1.55, 4.2, 2.22))
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.85,) * 3

    def anim(t, lt, u):
        MT.set(t, .06)
        DP.set(t)
        fl = .04 * math.sin(1.5 * t)
        x = lerp(-2.7, -1.05, ease(seg(u, .0, .30)))
        SU.location, SU.rotation_euler = (x, 3.75, 1.28 + fl), (.04 * math.sin(1.3 * t), .04 * math.sin(1.1 * t), .30)
        PR.rotation_euler.x = 9 * t
        kn = max(0, math.sin(2 * PI * 2.6 * lt)) ** 2 * (seg(u, .32, .34) - seg(u, .52, .54))
        r_ = ease(seg(u, .26, .33)) - ease(seg(u, .60, .70))
        p0 = Vector((x + .30, 3.62, 1.02 + fl))
        p1 = Vector((x + .55, 3.6, .85 + fl)).lerp(Vector((.22, 4.28 + .10 * kn, 1.22)), r_)
        A.pts(ARM, [tuple(p0.lerp(p1, j / 5) - Vector((0, 0, .14 * math.sin(PI * j / 5)))) for j in range(6)])
        CLW.location = p1
        KN.rotation_euler.x = -.3 * kn
        a = 2 * PI * seg(u, .62, .95)
        PU.location = (.60 + .035 * math.cos(a), -.325, .08 + .045 * math.sin(a))
        g = Vector((.35 + .62 * math.sin(a), 4.2, 1.15 + .85 * math.cos(a)))
        s0 = Vector((x + .55, 3.5, 1.3 + fl))
        BM.location = s0.lerp(g, .5)
        BM.scale = ((g - s0).length * .5, .20, .20)
        BM.rotation_euler = (g - s0).to_track_quat("X", "Z").to_euler()
        LG.scale = (.62 * (1 + .04 * math.sin(3 * t)), .30, .07)
        n = ease(seg(u, .34, .42))
        N_.scale = (n + .001,) * 3
        z.location = (1.75, 3.3, .02 - fl)
        zi(T, t, z, (.26, -.36, 1.02, .1, .2), (-.42, -.30, 1.14, -.4, .2), ease(seg(u, .1, .25)), yaw=-.35, brows=.4, blink=lt - .8)
        bu(T, t, lt, b, 1.12, 2.55, -.35, z=.0 + fl, look=(-.5, .2), wide=.9, brow=1.1, tilt=-.10, nod=.0, arms=(.9, .9), blink=lt - 1.2)
        dolly(u, (.55, -.90, 1.15), (-.30, -.55, 1.40), (-.05, 3.8, 1.22), (-.02, 3.9, 1.26), 22, (.05, -.05))
        return {}
    return anim


def s_sign(S, T):
    """Before the curtain she stops, comes back once more, and lays her silver body slowly in the figure of a heart; it fills the picture; small lights gather along it."""
    MT = _deep(1.0)
    _glow_behind(1.1)
    DP = Drape(5.2)
    e = _lady(.092)
    LT = W.Dots(260, (1, .70, .26), 1.8, "e_hlt")
    q = np.random.default_rng(3).random((260, 4))
    b, z = S0.burghi(), S0.ziad()

    def anim(t, lt, u):
        MT.set(t, .06)
        DP.set(t, .12)
        k = ease(seg(u, .08, .46))
        a = S0.swim(t, (.10, 3.5, 1.5), 2.6, 90, .12, PI, 0, 3.4)
        h = S0.sign("heart", (.0, 3.4, .52), 1.48 * (1 + .03 * math.sin(2 * PI * 1.1 * t) * k), wob=.010, t=t)
        P_ = S0.mix(a, h, k)
        e.put(P_, t, look=(0, -.1), wide=.3, lids=.15, yaw=-.5 * (1 - k), blink=lt - 2.2, brow=1., smile=1.7)
        i = (q[:, 0] * 89).astype(int)
        s = ease(seg(u, .42, .70))
        r_ = (.75 - .62 * s)
        LT.set(P_[i] + np.stack([(q[:, 1] - .5) * 2 * r_ + .03 * np.sin(3 * t + 9 * q[:, 3]), -.12 - .1 * q[:, 2], (q[:, 2] - .5) * 2 * r_], 1), (.006 + .012 * q[:, 3]) * (.2 + .8 * s))
        fl = .04 * math.sin(1.5 * t)
        bu(T, t, lt, b, -1.55, 2.75, .62, z=.02 + fl, look=(.5, .3), wide=.9, brow=1.2, tilt=.10, arms=(1.25, 1.3), blink=lt - 1.3)
        z.location = (1.58, 3.0, .0 - fl)
        zi(T, t, z, (.20, -.36, 1.0, .1, .1), (-.10, -.40, 1.18, .05, .2), ease(seg(u, .3, .5)), yaw=-.45, pitch=-.03, brows=.5, tilt=.06, blink=lt - .8)
        dolly(u, (-.45, -.75, 1.15), (.25, -.30, 1.42), (.0, 3.4, 1.35), (.0, 3.4, 1.40), 23, (-.04, .04))
        return {}
    return anim


def s_farewell(S, T):
    """The curtain opens one hand wide; gold light falls out; she looks back, blinks, and slips in; the last we see is the tip of her tail that waves; the weed closes; her straw bonnet floats down before it."""
    MT = _deep(.95)
    _glow_behind(1.3)
    DP = Drape(4.7, 62, 3.6)
    e = _lady(.10, hat=False)
    HT = K.empty("hat", (0, 0, 0))
    V.lathe("e_ht", [(0, .075), (.045, .070), (.068, .045), (.072, .006), (.130, -.004), (.132, .002), (.076, .014)], mat("e_st", (.72, .48, .13), .85, bump=.7, bscale=60), HT, n=60)
    ring(TOM(), HT, (0, 0, .016), .072, .008)
    for s in (-1, 1):
        ball(TOM(), HT, (.070, s * .018 - .02, .020), (.010, .022, .014))
    b, z = S0.burghi(), S0.ziad()

    def anim(t, lt, u):
        MT.set(t, .06)
        op = ease(seg(u, .04, .22)) - ease(seg(u, .72, .86))
        DP.set(t, .85 * op, .25)
        s = np.linspace(0, 1, 90) * 2.4
        d = lerp(-.15, 4.6, ease(seg(u, .30, .84)))

        def path(v):
            """Along her way: before the curtain in a curve, then straight in."""
            y = np.clip(3.35 + .62 * v, 2.6, 9.)
            x = .25 - .95 * np.exp(-np.maximum(v + .9, 0) * 1.25) + .10 * np.sin(2.6 * v - 2.4 * t) * np.clip(1.6 - v, 0, 1)
            z_ = 1.30 + .10 * np.sin(2.2 * v - 1.4 * t) - .25 * np.clip(-v - .3, 0, 2)
            return np.stack([x, y, z_], 1)
        P_ = path(d + .9 - s)
        bk = ease(seg(u, .08, .16)) - ease(seg(u, .30, .40))
        w = np.clip(1 - np.linspace(0, 1, 90) / .16, 0, 1)[:, None] ** 1.4
        P_ = P_ + w * bk * np.array((-.05, -.42, .16))
        wv = ease(seg(u, .55, .62)) * np.clip((np.linspace(0, 1, 90) - .72) / .28, 0, 1) ** 1.5
        P_[:, 0] += .22 * wv * math.sin(8 * t)
        P_[:, 2] += .18 * wv
        e.put(P_, t, look=(-.2 * bk, -.05), wide=.3, lids=.2 * bk, yaw=lerp(2.9, -.15, bk), blink=lt - 1.0, brow=1., smile=1.5)
        q = ease(seg(u, .40, 1.0))
        on = P_[0] + np.array((0, .0, .13))
        if u < .40:
            HT.location, HT.rotation_euler = tuple(on), (-.2, .1, 0)
        else:
            HT.location = (.25 + .30 * math.sin(3.4 * q + .2), 3.75 - .35 * q, 1.62 - .72 * q)
            HT.rotation_euler = (.35 * math.sin(4 * q), .5 * math.sin(3.4 * q), 1.5 * q)
        HT.scale = (1.33 * 1.54,) * 3
        fl = .04 * math.sin(1.5 * t)
        z.location = (1.58, 3.1, .0 - fl)
        zi(T, t, z, (.22, -.34, 1.0, .1, .1), (-.36, -.36, 1.34 + .06 * math.sin(4 * t), -.3, .6), ease(seg(u, .3, .5)), yaw=-.40, brows=.45, blink=lt - .8)
        bu(T, t, lt, b, -1.45, 2.85, .70, z=.02 + fl, look=(.6, .2), wide=.7, brow=1.2, tilt=.12, arms=(.8, 1.3 + .15 * math.sin(5 * t)), blink=lt - 1.3)
        dolly(u, (.45, -.65, 1.25), (-.10, .0, 1.32), (.05, 3.8, 1.22), (.12, 3.8, 1.20), 23, (.03, -.03))
        return {}
    return anim


def s_tears(S, T):
    """Burghi holds the small bonnet in both claws; amber tears roll out of his eyes and rise as pearls; Ziad lays an arm round him; Burghi puts the bonnet on top of his cap."""
    MT = _deep(1.0)
    _glow_behind(.8)
    DP = Drape(5.0)
    b, z = S0.burghi(), S0.ziad()
    HT = K.empty("hat", (0, 0, 0))
    V.lathe("e_ht", [(0, .075), (.045, .070), (.068, .045), (.072, .006), (.130, -.004), (.132, .002), (.076, .014)], mat("e_st", (.72, .48, .13), .85, bump=.7, bscale=60), HT, n=60)
    ring(TOM(), HT, (0, 0, .016), .072, .008)
    for s in (-1, 1):
        ball(TOM(), HT, (.070, s * .018 - .02, .020), (.010, .022, .014))
    TR = [ball(K.pbr("e_tea", (.86, .62, .22), .04, coat=1., emit=(1, .62, .18), es=.25), None, (0, 0, -5), .03) for _ in range(24)]
    H_ = bpy.data.objects["b_head"]

    def anim(t, lt, u):
        MT.set(t, .06)
        DP.set(t)
        fl = .04 * math.sin(1.5 * t)
        sb = max(0, math.sin(9 * t)) * .04 * (u < .7)
        k = ease(seg(u, .60, .76))
        bu(T, t, lt, b, -.22, 2.80, .20, z=.02 + fl - sb, look=(.1, -.5 * (1 - k) + .1), wide=.5, brow=1.3, tilt=.12 * math.sin(1.7 * t), nod=.10 * (1 - k), arms=(lerp(1.05, 1.6, k), lerp(1.05, 1.6, k)), blink=lt - .8)
        bpy.context.view_layer.update()
        tp = H_.matrix_world @ Vector((.02, .02, .50))
        HT.location = Vector((-.13, 2.28, 1.12 + fl)).lerp(tp, k)
        HT.rotation_euler = (.35 * (1 - k), .12 * math.sin(3 * t), 0)
        HT.scale = (2.0,) * 3
        for i, o in enumerate(TR):
            s = -1 if i % 2 else 1
            f = (.42 * t + i / 24) % 1
            p = H_.matrix_world @ Vector((s * (.20 + .02 * math.sin(i)), -.30, .02))
            o.location = p + Vector((s * (.06 + .22 * f) + .05 * math.sin(7 * f + i), -.05, -.10 * math.sin(PI * min(1, f * 4)) + 1.25 * f * f))
            o.scale = ((.014 + .030 * min(1, 3 * f)),) * 3
        z.location = (.72, 3.10, .02 + fl)
        zi(T, t, z, (.24, -.30, .98, .1, .1), (-.56, -.20, 1.12, -.5, .1), ease(seg(u, .12, .3)), yaw=-.40, pitch=.10, brows=.5, tilt=.14, blink=lt - .9)
        dolly(u, (.35, -.15, 1.30), (-.10, -.45, 1.42), (.10, 3.0, 1.20), (.10, 3.0, 1.28), 25, (.04, -.03))
        return {}
    return anim
