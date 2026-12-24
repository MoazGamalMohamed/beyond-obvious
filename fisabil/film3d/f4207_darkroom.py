"""FILM 42, scene 7: the photographer was the sand.

Lines: 0 Z the photographer was the sand! and this is its picture! | 1 B she is sitting! sitting on top of her nest! | 2 Z her legs in the heart of the ring... and her arms round the eggs! | 3 B like the hen at my grandmother's! | 4 Z like the birds of today exactly! | 5 B I tried this way of sitting... and broke three eggs! | 6 Z because you do not know the secret! | 7 B a secret?! what secret?! | 8 Z how does a heavy animal sit on eggs... and not break them?"""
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
SOURCES = [(0, 0, "Nature"), (2, 2, "Nature"), (4, 4, "Nature")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_tray)), dict(t0=w(1) - .3, f=live(s_develop)), dict(t0=w(2) - .3, f=live(s_plan)), dict(t0=w(3) - .3, f=live(s_granny)),
            dict(t0=w(4) - .3, f=live(s_wire)), dict(t0=w(5) - .3, f=live(s_three)), dict(t0=w(6) - .3, f=live(s_whisper)), dict(t0=w(7) - .3, f=live(s_safe)),
            dict(t0=w(8) - .3, f=live(s_weigh))]


def _boards():
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)


def _wall(col, y=5.2):
    hb(mat("e_ocw%d" % int(col[0] * 1000), col, .95, bump=.4, bscale=5, col2=tuple(c * .8 for c in col)), None, (0, y, 2.0), (6.5, .08, 2.6), bevel=0)


def _dark(k=1.):
    """A darkroom in amber light: bottles, clips on a line, a lamp behind orange glass."""
    P.air("bak42", .28 * k)
    _wall((.24, .105, .035))
    _boards()
    hb(S0.WALN(0), None, (0, 4.85, 1.95), (2.6, .20, .03), bevel=.008)
    r = random.Random(4)
    for i in range(17):
        c = ((.30, .13, .03), (.05, .16, .08), (.42, .26, .07))[r.randrange(3)]
        h = r.uniform(.20, .38)
        V.lathe("btl", [(0, 0), (.07, 0), (.075, .02), (.075, h * .7), (.03, h * .85), (.03, h), (0, h)], K.pbr("e_bt%d" % int(c[0] * 100), c, .12, coat=1.), None, n=30).location = (-2.4 + .30 * i, 4.85, 1.98)
    ball(glow("e_saf", (1, .40, .08), 2.6), None, (0, 5.0, 2.95), (.24, .10, .24))
    K.light("AREA", (0, 3.6, 3.1), 120 * k, (1, .52, .18), 1.2, (0, 2.9, .8)).visible_glossy = False
    keylight(.42 * k, (0, 2.8, 1.1))


def _sit(par, loc, s, rot=(0, 0, 0)):
    """The fossil: a sitting skeleton on its ring of eggs, seen from above; built of Bones and a Nest."""
    E = K.empty("fos", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    m = K.pbr("e_fsa", (.50, .23, .085), .95, bump=1., bscale=12, col2=(.40, .17, .06))
    ball(m, E, (0, 0, -.13), (1.02, .92, .16))
    S0.Bones((0, 0, .03), 1.25).E.parent = E
    return E


def s_tray(S, T):
    """A darkroom in orange light; Ziad rocks a tray as big as a table; in it no water but red sand; it ripples; the grains run aside in rings, and out of them a rib rises."""
    _dark()
    z, b = S0.ziad(), S0.burghi(visor=True)
    TR = K.empty("tra", (.05, 2.55, .82))
    cr = K.pbr("e_trm", (.60, .44, .18), .3, coat=1.)
    hb(cr, TR, (0, 0, 0), (.92, .50, .015), bevel=.005)
    for s in (-1, 1):
        hb(cr, TR, (s * .92, 0, .07), (.015, .50, .07), bevel=.005)
        hb(cr, TR, (0, s * .50, .07), (.92, .015, .07), bevel=.005)
    for x in (-.7, .7):
        for y in (2.2, 2.9):
            hb(S0.WALN(1), None, (x, y, .39), (.045, .045, .39), bevel=.008)
    hb(S0.WALN(0), None, (0, 2.55, .76), (1.0, .55, .03), bevel=.01)
    n, m = 130, 70
    a, c = np.meshgrid(np.linspace(-.90, .90, n), np.linspace(-.48, .48, m))
    SN = K.mesh("sdt", np.stack([a, c, 0 * a], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("v_san", (.46, .175, .055), .95, bump=.5, bscale=40, col2=(.58, .27, .085), cscale=.8), TR)
    bo = K.pbr("e_xbo", (.80, .66, .40), .6, bump=.5, bscale=30)
    RB = K.empty("rib", (0, 0, 0), TR)
    for i in range(7):
        h = .11 - .008 * abs(i - 3)
        x = -.42 + .14 * i
        K.tube("rib", [(x, -.24, -.02), (x + .02, -.17, h), (x + .03, 0, h * 1.5), (x + .02, .17, h), (x, .24, -.02)], .014, bo, RB)
    K.tube("rib", [(-.60, 0, .13), (-.3, 0, .165), (0, 0, .17), (.3, 0, .165), (.60, 0, .12)], .020, bo, RB)

    def anim(t, lt, u):
        rk = math.sin(3.2 * t)
        TR.rotation_euler = (0, .035 * rk, 0)
        up = ease(seg(u, .34, .85))
        d = np.hypot(a, c * 1.3)
        h = .075 + .016 * np.sin(22 * d - 8 * t) * np.exp(-1.2 * d) + .020 * a * rk + .010 * np.sin(9 * a + 3 * t)
        h -= .05 * up * np.exp(-((a / .62) ** 4 + (c / .30) ** 4))
        A.put(SN, np.stack([a, c, h], -1).reshape(-1, 3))
        RB.location.z = lerp(-.16, .02, up)
        z.location = (-1.32, 2.75, 0)
        zi(T, t, z, (.44, -.22, .98 + .04 * rk, .5, .1), (.10, -.42, .98 + .04 * rk, .2, .1), 1, yaw=.42, pitch=.22, lean=.06, brows=.6, blink=lt - .8)
        bu(T, t, lt, b, 1.42, 2.85, -.45, z=0, look=(-.6, -.6), wide=.9 + .4 * up, brow=.5 + .6 * up, nod=.08, tilt=.06 * math.sin(2 * t), arms=(1.1, 1.0 + .5 * up), blink=lt - 1.2)
        dolly(u, (.45, -.35, 1.75), (-.15, .05, 1.55), (.02, 2.75, .98), (.02, 2.70, .92), 24, (.05, -.04))
        return {}
    return anim


def s_develop(S, T):
    """From above into the tray: the sand draws back like a tide, and the whole picture comes up: a sitting skeleton, long arms round a ring of eggs; Burghi's round shadow and claws at the edge."""
    P.air("bak42", .55)
    n = 220
    a, c = np.meshgrid(np.linspace(-5.2, 5.2, n), np.linspace(-1.2, 9.2, n))
    SN = K.mesh("sdt", np.zeros((n * n, 3)), OK.grid(n, n), K.pbr("v_san", (.46, .175, .055), .95, bump=.6, bscale=30, col2=(.58, .27, .085), cscale=.8), None)
    _sit(None, (.10, 2.9, .03), 1.02)
    b = S0.burghi()
    K.light("AREA", (-2.2, 1.6, 3.2), 330, (1, .72, .38), .8, (0, 3, 0)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .06, .74))
        d = np.hypot((a - .10) / 1.12, c - 2.9)
        R_ = 1.55 * k
        h = .30 / (1 + np.exp(-(d - R_) * 8)) + .10 * np.exp(-((d - R_ - .22) / .20) ** 2) * min(1, 5 * k) + .008 * np.sin(14 * a + 5 * np.sin(2 * c) + 2 * t)
        h = h - .06 * (1 - 1 / (1 + np.exp(-(d - R_) * 8)))
        A.put(SN, np.stack([a, c, h], -1).reshape(-1, 3))
        bu(T, t, lt, b, 1.95, 2.75, -.75, z=.05 + .10 * abs(math.sin(7 * t)) * (u > .6), look=(-.8, -.7), wide=1.2, brow=1.1, nod=.22, tilt=.08, arms=(1.5, 1.8), blink=lt - 1.2)
        dolly(u, (-.35, .55, 3.35), (.25, .35, 3.05), (.25, 2.85, .25), (.35, 2.9, .30), 24, (-.14, .10))
        return {}
    return anim


def s_plan(S, T):
    """A glowing drawing over the fossil: Ziad kneels beside it with the chalk: first the two folded legs light up in the middle, then the arms like brackets round the ring, egg by egg."""
    S0.gobi(.62, "dus42", flat=9)
    _sit(None, (.20, 3.05, .16), 1.0, (.30, 0, 0))
    z = S0.ziad()
    gm = glow("e_chk", (1, .70, .26), 1.6)
    PT = [[(q * .06, .28), (q * .27, .11), (q * .21, .42), (q * .17, .57)] for q in (-1, 1)] + [[(q * .20, -.27), (q * .46, -.33), (q * .60, -.12), (q * .66, .10), (q * .60, .28), (q * .48, .50)] for q in (-1, 1)]
    TB = []
    for p in PT:
        q = np.array(p, float)
        s = np.linspace(0, len(p) - 1, 30)
        X_ = np.stack([np.interp(s, range(len(p)), q[:, i]) for i in (0, 1)], 1)
        for _ in range(3):
            X_[1:-1] = (X_[:-2] + X_[1:-1] + X_[2:]) / 3
        X_ *= 1.25
        P_ = np.stack([.20 + X_[:, 0], 3.05 + X_[:, 1] * .955 - .10, .16 + .27 + X_[:, 1] * .296], 1)
        TB.append((K.tube("chk", [tuple(x) for x in P_], .022, gm, None), P_))
    RG = ring(gm, None, (.20, 3.03, .42), .55, .010, (.30, 0, 0))
    keylight(.95, (0, 3, .9))
    TP = ball(glow("e_tip", (1, .72, .30), 4.), None, (0, 0, 0), .030)

    def anim(t, lt, u):
        tip = None
        for i, (o, P_) in enumerate(TB):
            f = seg(u, (.06, .20, .46, .62)[i], (.20, .34, .62, .78)[i])
            m = max(1, int(f * 29))
            X_ = P_.copy()
            X_[m:] = P_[m]
            A.pts(o, [tuple(x) for x in X_])
            o.scale = (1, 1, 1) if f > 0 else (.0001,) * 3
            if 0 < f < 1:
                tip = P_[m]
        w = tip if tip is not None else np.array((-.35, 2.8, .7))
        TP.location = tuple(w) if tip is not None else (0, 0, -9)
        RG.scale = (max(.0001, ease(seg(u, .78, .88))),) * 3
        z.location = (-1.28, 2.75, -.12)
        zi(T, t, z, (max(.35, min(.66, w[0] + 1.28)), -.05, .78 + .3 * w[2], .4, .1), (-.22, -.30, .95, -.1, .1), 1, yaw=.50, pitch=.30, lean=.20, brows=.6, blink=lt - .8)
        dolly(u, (.55, -.15, 2.15), (-.05, .15, 2.05), (.02, 2.95, .55), (.10, 2.95, .50), 25, (.07, -.05))
        return {}
    return anim


def _hen(name="hen", s=1.):
    """A fat hen. put(t, loc, yaw, look, puff)."""
    E = K.empty(name, (0, 0, 0))
    m = K.pbr("e_hen", (.42, .155, .045), .95, bump=1.2, bscale=18, col2=(.58, .27, .075), cscale=5.)
    B_ = ball(m, E, (0, 0, .27), (.25, .32, .24))
    for i in range(5):
        ball(m, E, ((i - 2) * .055, .30, .44 - .02 * abs(i - 2)), (.030, .06, .17), (-.6, 0, (i - 2) * .22))
    for x in (-1, 1):
        ball(K.pbr("e_hew", (.30, .10, .032), .95, bump=1., bscale=18), E, (x * .23, .02, .28), (.055, .20, .14), (.15, 0, 0))
    H_ = K.empty(name + "h", (0, -.20, .42), E)
    K.tube(name, [(0, .02, -.08), (0, -.02, .06), (0, -.04, .15)], .095, m, H_, [1.5, 1.1, .9])
    ball(m, H_, (0, -.05, .19), .098)
    for i in range(4):
        ball(TOM(), H_, (0, -.10 + .045 * i, .285 + .012 * (i % 2)), (.016, .030, .042))
    ball(TOM(), H_, (0, -.145, .115), (.022, .018, .042))
    V.lathe(name, [(0, 0), (.022, .02), (.036, .06)], U.SAFF(), H_, n=24).location = (0, -.205, .175)
    H_.children[-1].rotation_euler = (-PI / 2 - .15, 0, 0)
    EY = []
    for x in (-1, 1):
        ball(S0.CREAM(), H_, (x * .055, -.095, .215), .042)
        EY.append((x, ball(S0.INK(), H_, (x * .060, -.132, .215), (.019, .010, .022))))
    E.scale = (s,) * 3

    def put(t, loc, yaw=0., look=(0, 0), puff=0.):
        E.location, E.rotation_euler = loc, (0, 0, yaw)
        B_.scale = (.25 * (1 + .3 * puff), .32 * (1 + .1 * puff), .24 * (1 + .12 * puff + .015 * math.sin(3 * t)))
        H_.rotation_euler = (.12 * math.sin(2.6 * t) + .12 * (math.sin(7 * t) > .6), 0, .35 * math.sin(1.1 * t))
        for x, p in EY:
            p.location = (x * .060 + .016 * look[0], -.132, .215 + .014 * look[1])
    return put, E


def s_granny(S, T):
    """A hen house in morning light: straw, a grandmother robot with an apron and spectacles, knitting; a fat hen sits, puffs up and looks at us as if we had come without knocking; Burghi in short trousers holds a basket."""
    P.air("bak42", 1.)
    r = random.Random(3)
    for i in range(20):
        hb(K.pbr("e_pl%d" % (i % 3), ((.40, .22, .075), (.34, .17, .055), (.46, .27, .095))[i % 3], .9, bump=.6, bscale=7), None, (-4.8 + .5 * i, 5.0, 2.0), (.24, .06, 2.4), bevel=.01)
    st = [K.pbr("e_st%d" % i, c, .8) for i, c in enumerate(((.72, .47, .13), (.60, .36, .085), (.80, .56, .20)))]
    hb(K.pbr("e_hfl", (.42, .23, .07), .95, bump=.8, bscale=9), None, (0, 3, -.05), (6, 5, .05), bevel=0)
    for i in range(520):
        a, q = r.uniform(0, 6.3), r.uniform(0, .52)
        nst = i < 300
        x, y = (.25 + q * math.cos(a), 2.85 + q * math.sin(a) * .8) if nst else (r.uniform(-3, 3), r.uniform(1.9, 4.8))
        h = .60 + .10 * (1 - q) + r.uniform(0, .05) if nst else .01
        cyl(st[i % 3], None, (x, y, h), .007, r.uniform(.15, .32), (PI / 2 + r.uniform(-.25, .25), 0, r.uniform(0, 3.1)))
    V.lathe("bsk", [(.34, 0), (.46, .10), (.54, .30), (.52, .30), (.40, .10)], S0.WALN(1), None, n=40).location = (.25, 2.85, .34)
    hb(S0.WALN(0), None, (.25, 2.85, .17), (.42, .34, .17), bevel=.02)
    put, E = _hen(s=1.55)
    g = S0.burghi(visor=False, bow=False)
    b = S0.burghi(visor=False)
    b.scale = (.72,) * 3
    KN = K.empty("knt", (0, 0, 0))
    ball(K.pbr("e_knw", (.09, .24, .085), .95, bump=1.6, bscale=22), KN, (0, 0, -.10), (.13, .03, .17))
    for s in (-1, 1):
        cyl(O.BRASS(), KN, (s * .05, -.02, .02), .007, .30, (0, s * 1.0, 0))
    HR = ball(K.pbr("e_bun", (.55, .43, .24), .95, bump=1., bscale=20), None, (0, 0, 0), (.15, .14, .13))
    AP = ball(K.pbr("e_apr", (.62, .40, .10), .9, bump=.4, bscale=30), None, (0, 0, 0), (.20, .03, .20))
    BK_ = K.empty("bas", (0, 0, 0))
    V.lathe("bas", [(0, 0), (.13, 0), (.18, .14), (.165, .14)], S0.WALN(2), BK_, n=30)
    K.tube("bas", [(-.17, 0, .13), (-.10, 0, .30), (.10, 0, .30), (.17, 0, .13)], .012, S0.WALN(2), BK_)
    keylight(1.15, (0, 2.9, 1.))
    DS = S0.dust(110)

    def anim(t, lt, u):
        DS(t)
        put(t, (.25, 2.85, .62), .25 * math.sin(.9 * t), look=(-.3 * math.sin(1.3 * t), .1), puff=ease(seg(u, .25, .5)) + .06 * math.sin(9 * t))
        bu(T, t, lt, g, -1.18, 3.15, .35, z=0, look=(.4, -.3 + .5 * (math.sin(2 * t) > 0)), wide=.35, brow=.2, tilt=.08 * math.sin(1.6 * t), arms=(1.35 + .10 * math.sin(9 * t), 1.35 - .10 * math.sin(9 * t)), blink=lt - 1.)
        KN.location = (-1.08, 2.66, .78 + .012 * math.sin(18 * t))
        HR.location, AP.location = (-1.18, 3.20, 1.52), (-1.13, 2.83, .52)
        bu(T, t, lt, b, 1.42, 2.75, -.50, z=.05 * abs(math.sin(4 * t)), look=(-.6, .3), wide=1.1, brow=.9, tilt=.10 * math.sin(3 * t), arms=(1.35, 1.0), blink=lt - 1.3)
        BK_.location = (1.08, 2.42, .52 + .04 * abs(math.sin(4 * t)))
        dolly(u, (.55, -.45, 1.05), (-.10, -.25, 1.30), (.05, 2.9, .92), (.10, 2.9, .95), 25, (.05, -.05))
        return {}
    return anim


def s_wire(S, T):
    """A long wire against the evening: on it, in one row, sparrow, hen, owl, stork, and between them Rishe, all brooding on little nests in just the same way, wings out; all turn their heads at once; the wire sags under her."""
    P.air("dus42", 1.1)
    ball(glow("e_sun", (1, .56, .16), .9), None, (1.3, 24, 3.0), (3.2, .1, 3.2))
    a, c = np.meshgrid(np.linspace(-30, 30, 90), np.linspace(8, 40, 60))
    K.mesh("hll", np.stack([a, c, -2.6 + 1.2 * np.sin(.3 * a + .2 * c) + .06 * c], -1).reshape(-1, 3), OK.grid(90, 60), K.pbr("e_hil", (.17, .10, .035), .95, bump=.8, bscale=2), None)
    WR = K.tube("wir", [(0, 0, 0)] * 41, .018, S0.INK(), None)
    v = Rishe(False, .92)
    hp, hE = _hen("hen", 1.05)
    BD = []
    for i, (x, s, m, bl) in enumerate(((-2.05, .62, K.pbr("e_spw", (.34, .20, .08), .95, bump=1., bscale=24), .05), (1.32, .95, K.pbr("e_owl", (.42, .29, .12), .95, bump=1.2, bscale=16), .04), (2.18, 1.05, K.pbr("e_sto", (.74, .64, .44), .9, bump=.7, bscale=20), .24))):
        E = K.empty("brd", (0, 0, 0))
        E.scale = (s,) * 3
        ball(m, E, (0, 0, .22), (.20, .24, .20))
        for q in (-1, 1):
            ball(m, E, (q * .23, -.02, .17), (.15, .10, .045), (0, q * .55, 0))
        H_ = K.empty("brh", (0, -.12, .42 if i < 2 else .62), E)
        if i == 2:
            K.tube("brd", [(0, -.08, .30), (0, -.16, .45), (0, -.12, .62)], .045, m, E)
        ball(m, H_, (0, 0, 0), (.15, .13, .13) if i == 1 else .11)
        V.lathe("brb", [(0, 0), (.018, bl * .5), (.026, bl)], TOM() if i == 2 else U.SAFF(), H_, n=20).location = (0, -.10 - bl, -.02)
        H_.children[-1].rotation_euler = (-PI / 2, 0, 0)
        for q in (-1, 1):
            ball(S0.CREAM(), H_, (q * .052, -.085, .035), .050 if i == 1 else .036)
            ball(S0.INK(), H_, (q * .055, -.125 if i == 1 else -.112, .035), .020)
        BD.append((x, E, H_, s))
    NT = []
    st = K.pbr("e_st1", (.60, .36, .085), .8, bump=1.5, bscale=14)
    for x, q in ((-2.05, .17), (-1.12, .34), (.10, .44), (1.32, .27), (2.18, .30)):
        E = K.empty("nst", (0, 0, 0))
        ring(st, E, (0, 0, .0), q, q * .28)
        for i in range(5):
            egg(E, (q * .72 * math.cos(1.25 * i), q * .72 * math.sin(1.25 * i), .05), 9 * q * .28 + .4, (.2, .3, i), i)
        NT.append((x, E))
    keylight(1.1, (0, 3, 1.2))

    def wz(x, t):
        return .74 - .30 * math.exp(-((x - .1) / 1.1) ** 2) + .02 * math.sin(2.1 * t + x)

    def anim(t, lt, u):
        A.pts(WR, [(-4 + .2 * i, 3.0, wz(-4 + .2 * i, t)) for i in range(41)])
        for x, E in NT:
            E.location = (x, 3.0, wz(x, t) + .05)
        tr = .75 * math.sin(PI * seg(u, .18, .42)) - .75 * math.sin(PI * seg(u, .48, .72))
        for x, E, H_, s in BD:
            E.location, H_.rotation_euler = (x, 3.0, wz(x, t) + .06), (.08 * math.sin(3 * t + x), 0, tr)
        hp(t, (-1.12, 3.0, wz(-1.12, t) - .02), 0, look=(1.3 * tr, 0), puff=.7)
        v.put(t, (.10, 3.05, wz(.10, t) - .06), 0, crouch=1., look=(tr * .8, .1), wide=.6, blink=lt - .9, brow=.5, wing=.95, turn=tr, lift=-.08)
        dolly(u, (-1.05, -.85, .95), (.75, -.75, 1.15), (-.25, 3.0, 1.0), (.25, 3.0, 1.0), 24, (-.05, .06))
        return {}
    return anim


def s_three(S, T):
    """Burghi demonstrates: three eggs in a row on velvet, he lowers himself with great dignity; crack; he smiles; crack; he stops smiling; crack; yellow runs down his wheel; Rishe covers the eyes of an egg in her bag."""
    P.air("grn42", .95)
    _wall((.34, .20, .055))
    _boards()
    hb(TOM(), None, (-.15, 2.75, .16), (.80, .42, .16), bevel=.04)
    b, v = S0.burghi(), Rishe(True, 1.08)
    EG = [S0.egg(None, (-.60 + .45 * i, 2.62, .42), 2.4, (0, 0, 0), i) for i in range(3)]
    sm = K.pbr("e_yo2", (.88, .44, .045), .15, coat=1., sss=.2)
    YK = [ball(sm, None, (-.60 + .45 * i, 2.60, .33), .001) for i in range(3)]
    DR = [K.tube("yk", [(0, 0, 0)] * 6, .030, sm, None, [1., .8, .7, .7, .9, 1.3]) for _ in range(3)]
    SP = [S0.Splash(26, (.88, .50, .10), .3, 5 + i, .013) for i in range(3)]
    SL = []
    for i in range(3):
        for j in range(9):
            SL.append((i, j, ball(S0.TEAL(i), None, (0, 0, -9), (.050, .010, .038))))
    q = np.random.default_rng(3).random((27, 4))
    keylight(1.1, (0, 2.9, 1.0))

    def anim(t, lt, u):
        D = lt / max(u, 1e-6)
        c = (.20, .44, .68)
        n = sum(u > x for x in c)
        i = min(2, n)
        x0 = -.60 + .45 * i
        x1 = -.60 + .45 * max(0, n - 1)
        f = seg(u, (0, .24, .48, .70)[min(3, n)], (c + (.95,))[min(3, n)])
        dn = ease(seg(f, .45, 1.)) if n < 3 else 1
        x = lerp(x1, x0, ease(seg(f, .05, .40))) if n else x0
        h = .34 + lerp(.42, .26, dn) + (.18 * math.sin(PI * seg(f, .05, .40)) if n < 3 else -.10)
        for j, E in enumerate(EG):
            E.location.z = .42 if u < c[j] else -9
            g = seg(u, c[j], c[j] + .06)
            YK[j].scale = (max(.0001, .19 * g), max(.0001, .15 * g), max(.0001, .022 * g))
            L_ = .30 * seg(u, c[j], c[j] + .35)
            A.pts(DR[j], [(-.60 + .45 * j + .05 * (j - 1), 2.325, .33 - L_ * k / 5) for k in range(6)])
            DR[j].scale = (1 if u > c[j] else .0001,) * 3
            if u > c[j]:
                SP[j].set(lt, c[j] * D, (-.60 + .45 * j, 2.6, .40), .55)
            else:
                SP[j].set(0, 1, (0, 0, -9), .1)
        for k, (j, m, o) in enumerate(SL):
            g = seg(u, c[j], c[j] + .10)
            if g > 0:
                an = 2 * PI * m / 9 + q[k, 0]
                rr = .10 + (.16 + .22 * q[k, 1]) * g
                o.location = (-.60 + .45 * j + rr * math.cos(an), 2.60 + rr * math.sin(an) * .7, max(.335, .42 + .5 * g - .75 * g * g * 1.1))
                o.rotation_euler = (4 * g * q[k, 2], 3 * g, an)
            else:
                o.location = (0, 0, -9)
        bu(T, t, lt, b, x, 2.72, .05, z=h - .33, look=(.2, .3 if n < 2 else -.5), wide=lerp(.5, 1.25, min(1, n / 2)), brow=(.3, .6, 1.1, 1.2)[n], tilt=.10 * math.sin(3 * t), arms=((1.6, 1.4, 1.2, .8)[n], (1.6, 1.4, 1.2, .8)[n]), blink=lt - 1.3)
        v.put(t, (1.40, 3.15, 0), -.50, look=(-.7, -.2), wide=lerp(.6, 1.2, n / 3), blink=lt - .9, brow=.9, wing=.10, wing2=.55, jaw=.7 * (0 < (n > 0) * (1 - f) < 1 and f < .3), head=(-.04, .02 * n, 0), tilt=.06)
        dolly(u, (-.55, -.95, 1.25), (.35, -1.05, 1.20), (.10, 2.9, 1.02), (.15, 2.9, 1.02), 24, (-.05, .05))
        return {}
    return anim


def s_whisper(S, T):
    """A forest of long curtains; Ziad's finger beckons from a fold; Burghi rolls after him from fold to fold; Rishe's head comes out between them, looks left and right, and nods to both."""
    P.air("ngt42", .8)
    _boards()
    CT = []
    for j, (y, col) in enumerate(((4.6, (.040, .105, .060)), (3.75, (.34, .075, .030)), (3.05, (.030, .13, .070)))):
        for s in (-1, 1):
            x0, x1 = (-5, -.55 - .45 * (j == 2)) if s < 0 else (.62 + .50 * (j == 2), 5)
            a, c = np.meshgrid(np.linspace(0, 1, 130), np.linspace(0, 1, 10))
            CT.append((j, s, x0, x1, y, a, c, K.mesh("cu%d" % j, np.zeros((1300, 3)), OK.grid(130, 10), K.pbr("e_cu%d" % j, col, .9, bump=.3, bscale=40, coat=.1), None)))
    hb(glow("e_bkg", (1, .55, .16), .40), None, (0, 6.6, 1.6), (3, .02, 1.8), bevel=0)
    K.light("AREA", (0, 5.6, 2.2), 130, (1, .66, .30), 1.4, (0, 3, .8)).visible_glossy = False
    z, b, v = S0.ziad(), S0.burghi(), Rishe(False, 1.02)
    keylight(.95, (0, 2.7, 1.1))

    def anim(t, lt, u):
        for j, s, x0, x1, y, a, c, o in CT:
            X_ = x0 + (x1 - x0) * a
            A.put(o, np.stack([X_ + .02 * np.sin(2 * t + 3 * c), y + (.075 + .02 * c) * np.sin(15 * X_ + .6 * np.sin(1.4 * t + X_)), 3.4 * (1 - c)], -1).reshape(-1, 3))
        z.location = (-1.02, 2.78, 0)
        bk = math.sin(8 * t)
        zi(T, t, z, (.34, -.44, 1.42 + .02 * bk, .2, 1.0), (.02, -.40, 1.58, .2, 1.1) if u < .5 else (-.24, -.30, 1.0, -.1, .1), 1, yaw=.40, brows=.5, tilt=.08, lean=.06, blink=lt - .8)
        k = ease(seg(u, .10, .55))
        bu(T, t, lt, b, lerp(1.75, .62, k), lerp(3.4, 2.62, k), -.30, z=.04 * abs(math.sin(9 * t)) * (k < 1), look=(-.7, .3), wide=1.0, brow=.8, tilt=-.12 * k, nod=-.04, arms=(1.2, 1.5), blink=lt - 1.2)
        h = ease(seg(u, .42, .58))
        v.put(t, (lerp(.95, .22, h), 3.62, 0), 0, look=(.8 * math.sin(4.5 * t) * (u < .85), .1), wide=.9, blink=lt - .9, brow=.4, turn=.55 * math.sin(4.5 * t) * (u < .85), nod=.25 * max(0, math.sin(14 * t)) * (u > .85), wing2=.0)
        dolly(u, (-.65, -.55, 1.35), (.25, -.35, 1.30), (-.10, 3.0, 1.18), (.0, 3.0, 1.15), 25, (-.05, .05))
        return {}
    return anim


def s_safe(S, T):
    """A safe as high as a house with an egg-shaped wheel; Burghi with a stethoscope turns it: click, click; the door swings: behind it a smaller safe, behind it a smaller one, and in the last, tiny: a ring-shaped cake crumb."""
    P.air("pre42", .9)
    _wall((.055, .115, .060), 6.2)
    _boards()
    ir = K.pbr("e_saf", (.045, .070, .050), .35, metal=.75, bump=.25, bscale=20, coat=.4)
    DO = []
    for i, s in enumerate((1., .62, .37)):
        y = 4.25 + .26 * i
        zc = 1.32 - .10 * i
        for q in (-1, 1):
            hb(ir, None, (.35 + q * 1.12 * s, y + .3, zc), (.12 * s, .5 * s, 1.20 * s), bevel=.02 * s)
            hb(ir, None, (.35, y + .3, zc + q * 1.12 * s), (1.0 * s, .5 * s, .12 * s), bevel=.02 * s)
        H_ = K.empty("hng", (.35 + 1.0 * s, y - .16 * s, zc))
        hb(ir, H_, (-1.0 * s, 0, 0), (1.0 * s, .08 * s, 1.0 * s), bevel=.03 * s)
        for q in (-1, 1):
            hb(O.BRASS(), H_, (-1.0 * s, -.085 * s, q * .86 * s), (.90 * s, .01, .025 * s), bevel=.003)
            hb(O.BRASS(), H_, (-1.0 * s + q * .86 * s, -.085 * s, 0), (.025 * s, .01, .86 * s), bevel=.003)
        W_ = K.empty("whl", (-1.0 * s, -.16 * s, 0), H_)
        ball(S0.TEAL(i), W_, (0, 0, 0), (.13 * s, .09 * s, .21 * s))
        ring(O.BRASS(), W_, (0, 0, 0), .34 * s, .025 * s, (PI / 2, 0, 0))
        for k in range(4):
            cyl(O.BRASS(), W_, (0, 0, 0), .016 * s, .68 * s, (0, PI * k / 4, 0))
        DO.append((H_, W_))
    hb(S0.WALN(0), None, (.35, 5.4, .84), (.40, .5, .02), bevel=.004)
    CK = K.empty("cke", (.35, 4.98, .95))
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 50), np.linspace(0, 2 * PI, 24))
    K.mesh("cke", np.stack([(.13 + .06 * np.cos(c)) * np.cos(a), .06 * np.sin(c), (.13 + .06 * np.cos(c)) * np.sin(a)], -1).reshape(-1, 3), OK.grid(50, 24), K.pbr("e_cak", (.62, .32, .085), .8, bump=.8, bscale=20), CK)
    LC = K.light("POINT", (.35, 4.8, 1.0), 0, (1, .70, .30), .1)
    LC.visible_glossy = False
    b = S0.burghi()
    ST = K.tube("stc", [(0, 0, 0)] * 12, .013, S0.INK(), None)
    CP = cyl(O.BRASS(), None, (0, 0, 0), .045, .03, (PI / 2, 0, 0))
    keylight(1., (0, 3.4, 1.3))

    def anim(t, lt, u):
        for i, (H_, W_) in enumerate(DO):
            s0 = (.30, .52, .68)[i]
            W_.rotation_euler = (0, 2.2 * math.sin(3.2 * t) * (u < s0), 0)
            H_.rotation_euler = (0, 0, 1.95 * ease(seg(u, s0, s0 + .18)))
        CK.rotation_euler = (0, 0, 1.6 * t)
        CK.scale = (1.2,) * 3
        LC.data.energy = 12 * ease(seg(u, .72, .85))
        bk = ease(seg(u, .28, .42))
        x, y = lerp(-.55, -1.12, bk), lerp(3.35, 3.05, bk)
        bu(T, t, lt, b, x, y, .42, z=.06 * abs(math.sin(8 * t)) * (u > .8), look=(.7, .2 - .3 * bk), wide=lerp(.5, 1.25, bk), brow=lerp(-.3, 1.1, bk), tilt=.06, arms=(1.1, lerp(1.7, 1.4, bk)), blink=lt - 1.2)
        p1 = Vector((.05, 4.0, 1.32)).lerp(Vector((x + .12, y - .32, .70)), bk)
        p0 = Vector((x + .30, y - .05, 1.25))
        A.pts(ST, [tuple(p0.lerp(p1, i / 11) + Vector((0, -.06, -.22 * math.sin(PI * i / 11)))) for i in range(12)])
        CP.location = p1
        dolly(u, (-.75, -.75, 1.05), (.15, .35, 1.35), (.0, 4.2, 1.22), (.22, 4.2, 1.18), 23, (-.05, .04))
        return {}
    return anim


def s_weigh(S, T):
    """A fairground scale: Rishe steps on with one toe, the hand turns all the way round and the spring pops out; under her, at the foot of the scale, a single egg on a cushion; she begins to sit down slowly; the shadow falls on the egg; cut."""
    S0.gobi(1., "dus42", flat=9)
    PL = K.empty("pla", (-.75, 3.35, 0))
    hb(TOM(), PL, (0, 0, .10), (.62, .46, .05), bevel=.02)
    hb(S0.WALN(0), None, (-.75, 3.35, .03), (.70, .52, .03), bevel=.01)
    cyl(O.BRASS(), None, (-.75, 3.78, 1.0), .05, 1.9)
    cyl(S0.CREAM(), None, (-.75, 3.76, 2.12), .40, .08, (PI / 2, 0, 0), 60)
    ring(O.BRASS(), None, (-.75, 3.71, 2.12), .40, .035, (PI / 2, 0, 0))
    for i in range(12):
        g = 2 * PI * i / 12
        hb(S0.INK(), None, (-.75 + .33 * math.sin(g), 3.715, 2.12 + .33 * math.cos(g)), (.008, .003, .035), (0, g, 0), 0)
    HN = K.empty("hnd", (-.75, 3.69, 2.12))
    hb(TOM(), HN, (0, 0, .13), (.014, .006, .15), bevel=.002)
    sp = np.linspace(0, 1, 90)
    SP = K.tube("spr", [(0, 0, 0)] * 90, .012, O.BRASS(), None)
    ball(U.SAFF(), None, (.98, 2.55, .09), (.32, .28, .10))
    EG = S0.egg(None, (.98, 2.50, .27), 2.3, (0, 0, 0), 1)
    v = Rishe(False, 1.18)
    b = S0.burghi()
    keylight(1.05, (0, 3, 1.1))

    def anim(t, lt, u):
        on = ease(seg(u, .04, .12))
        PL.location.z = -.03 * on
        HN.rotation_euler = (0, 7.5 * ease(seg(u, .06, .28)) + .25 * math.sin(25 * t) * seg(u, .2, .28) * (u < .5), 0)
        k = ease(seg(u, .28, .34))
        wob = .18 * math.sin(11 * t) * math.exp(-4 * max(0, u - .30)) * k
        L_ = .85 * k * (1 + .3 * wob)
        A.pts(SP, [(-.75 + .07 * math.cos(50 * s) + wob * s * 1.5 + .15 * s * s, 3.65 - .35 * L_ * s, 2.12 + L_ * s * .55 + .07 * math.sin(50 * s)) if k > 0 else (0, 0, -9) for s in sp])
        g = ease(seg(u, .36, .58))
        sd = ease(seg(u, .60, .98))
        v.put(t, (lerp(-.75, 1.0, g), lerp(3.35, 2.98, g), lerp(.14, .32, g) + .14 * math.sin(PI * g) - .34 * sd), 0, step=9 * t if 0 < g < 1 else 0, crouch=.45 * sd, look=(.3 * (1 - g), lerp(.4, -.8, g)), wide=lerp(1.1, .6, g), blink=lt - .9, brow=.7, wing=.35 * g + .4 * sd, lift=.25 * sd, head=(0, -.05 * g, -.05 * sd), nod=.25 * g)
        EG.rotation_euler = (0, .05 * math.sin(22 * t) * sd, .3)
        bu(T, t, lt, b, -.05, 2.35, .35 * g - .2, z=0, look=(-.5 + 1.2 * g, .4 - .7 * g), wide=1.2, brow=1.2, tilt=.05 * math.sin(3 * t), arms=(1.3, 1.3 + .5 * sd), blink=lt - 1.2)
        dolly(u, (-.65, -1.15, 1.25), (.75, -.75, .95), (-.30, 3.1, 1.28), (.62, 2.9, .98), 23, (-.05, .05))
        return {}
    return anim
