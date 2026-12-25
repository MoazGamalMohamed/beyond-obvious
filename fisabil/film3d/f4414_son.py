"""FILM 44, scene 14: the son of Krakatoa.

Lines: 0 B and what does this poor thing eat all alone? | 1 Z what falls from the sky! and after him came the grass! | 2 B then the trees! then the birds! it is a party! | 3 Z and after forty-four years... the sea boiled anew! | 4 B oh my! a small island comes out of the water! | 5 Z they named it Anak Krakatau... it means the son of Krakatoa! | 6 B a child! and has he inherited his father's voice?! | 7 Z he is learning! and the scientists watch him! | 8 B sleep, my little one... sleep a thousand years!"""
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
SOURCES = [(1, 1, "Krakatau Fauna and Flora"), (3, 3, "Krakatau Fauna and Flora"), (5, 5, "Natural History Museum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_table)), dict(t0=w(1) - .3, f=live(s_sky)), dict(t0=w(2) - .3, f=live(s_party)), dict(t0=w(3) - .3, f=live(s_boil)),
            dict(t0=w(4) - .3, f=live(s_born)), dict(t0=w(5) - .3, f=live(s_name)), dict(t0=w(6) - .3, f=live(s_voice)), dict(t0=w(7) - .3, f=live(s_learn)),
            dict(t0=w(8) - .3, f=live(s_sleep))]


def _ash(n=0):
    return (K.pbr("t_as0", (.20, .185, .145), .98, bump=1., bscale=9, col2=(.29, .265, .20), cscale=2), K.pbr("t_as1", (.12, .11, .085), .98, bump=1., bscale=6))[n]


def _dunes(seed=1, y=(1.4, 22), h=1.):
    """Grey dunes of ash. Returns the height function."""
    n, q = 110, 60
    a, d = np.meshgrid(np.linspace(-11, 11, n), np.linspace(y[0], y[1], q))

    def f(x, y_):
        far = np.clip((y_ - 4.5) / 4, 0, 1)
        return h * far * (.55 * np.sin(.55 * x + seed + .3 * y_) + .35 * np.sin(1.1 * x - .5 * y_ + 2 * seed) + .5) + .020 * np.sin(7 * y_ + 1.5 * np.sin(1.2 * x))
    K.mesh("ash", np.stack([a, d, f(a, d)], -1).reshape(-1, 3), OK.grid(n, q), _ash(), None)
    return lambda x, y_: float(f(np.array(float(x)), np.array(float(y_))))


class Spider:
    """The one survivor: a ball with a mustard spot, eight thin legs with little socks, two big and two small eyes; about .8 wide, .5 high, front to -y.
    put(t, loc, yaw, look, wide, blink, brow, step, wave, s)"""

    def __init__(self, scarf=True):
        E = self.E = K.empty("spd", (0, 0, 0))
        m = K.pbr("t_spb", (.115, .060, .030), .7, bump=.8, bscale=30)
        ball(m, E, (0, .13, .27), (.17, .19, .16))
        ball(MUST(), E, (0, .10, .415), (.055, .075, .018))
        ball(m, E, (0, -.08, .25), (.135, .12, .12))
        self.y = Eyes(E, (0, -.185, .275), .56)
        for q in (-1, 1):
            ball(INK(), E, (q * .115, -.165, .325), .019)
        if scarf:
            ring(S0.TOM(), E, (0, .02, .22), .125, .030, (PI / 2 - .3, 0, 0))
        self.L = [(K.tube("spl", [(0, 0, 0)] * 4, .014, m, E), ball(CREAM(), E, (0, 0, 0), (.022, .030, .020)), q, i) for q in (-1, 1) for i in range(4)]

    def put(self, t, loc=(0, 3, 0), yaw=0., look=(0, 0), wide=1., blink=9., brow=.3, step=0., wave=0., s=1., hang=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, yaw), (s,) * 3
        self.y.put(look=look, wide=wide, blink=blink, brow=brow)
        for o, sk, q, i in self.L:
            a = (-.95 + .62 * i)
            k = math.sin(step + PI * ((i + (q > 0)) % 2))
            R_ = .40
            f = Vector((q * R_ * math.cos(a), R_ * math.sin(a) * 1.05 + .06 * k, .06 * max(0, math.cos(step + PI * ((i + (q > 0)) % 2))) * (step != 0)))
            if i == 0 and q > 0 and wave > 0:
                f = f.lerp(Vector((.34, -.22, .56 + .06 * math.sin(11 * t))), wave)
            f = f.lerp(Vector((q * (.16 + .04 * i), -.12 + .10 * i, .02 + .05 * math.sin(3 * t + i))), hang)
            kn = Vector((q * .26 * math.cos(a), .24 * math.sin(a), .43 + .03 * k))
            A.pts(o, [(q * .09, .02 + .10 * math.sin(a), .25), tuple(kn), tuple(kn.lerp(f, .55) + Vector((q * .03, 0, 0))), tuple(f)])
            sk.location = f + Vector((0, 0, .01))


class Kid:
    """Anak Krakatau as a baby: a small round cone, .75 high, two big eyes, a mouth, a tuft of smoke on top like hair.
    put(t, loc, s, yaw, tilt, look, wide, blink, brow, jaw, puff)"""

    def __init__(self, par=None, sleeps=False):
        E = self.E = K.empty("kid", (0, 0, 0), par)
        n, m = 90, 40
        a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
        R_ = np.interp(f, [0, .25, .55, .85, .95, 1.], [.86, .60, .40, .235, .20, .10])
        R_ = R_ * (1 + .05 * np.sin(5 * a + 3 * f) + .025 * np.sin(13 * a))
        z = np.interp(f, [0, .95, 1.], [-.12, .78, .70])
        K.mesh("kid", np.stack([R_ * np.cos(a), R_ * np.sin(a), z], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("t_kid", (.115, .066, .040), .92, bump=1., bscale=9, col2=(.20, .115, .060), cscale=2), E)
        ball(glow("t_vnt", (1, .28, .045), 2.2), E, (0, 0, .70), (.14, .14, .03))
        self.y = Eyes(E, (0, -.40, .40), 1.35, gap=.125, brow=LAVA(0))
        self.MO = ball(K.pbr("t_mth", (.11, .018, .010), .5), E, (0, -.545, .175), (.05, .03, .02))
        sm = K.pbr("t_ksm", (.52, .40, .22), 1., bump=.6, bscale=3, sss=.2)
        self.S = [(ball(sm, E, (0, 0, -9), 1), i / 14, 2.4 * i) for i in range(14)]

    def put(self, t, loc=(0, 3, 0), s=1., yaw=0., tilt=0., look=(0, 0), wide=1.15, blink=9., brow=.5, jaw=.1, puff=.5):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, tilt, yaw), (s,) * 3
        self.y.put(look=look, wide=wide, blink=blink, brow=brow)
        self.MO.scale = (.045 + .05 * jaw, .016, .012 + .10 * jaw)
        for o, p, a in self.S:
            f = (p + .30 * t) % 1
            q = (.05 + .15 * f) * puff * min(1, 6 * (1 - f)) + .001
            o.location = (.10 * f * math.cos(a) + .12 * f * f, .10 * f * math.sin(a), .74 + .62 * f)
            o.scale = (q, q, .85 * q)


def _palm(loc, h=1.3, s=1., seed=1, par=None):
    """A bent palm. Returns put(t, k): k = how hard the push bends it."""
    r = random.Random(seed)
    E = K.empty("plm", loc, par)
    lean = r.uniform(-.25, .25)
    P0 = [(lean * (i / 9) ** 2 * h, 0, h * i / 9) for i in range(10)]
    K.tube("plm", P0, .055 * s, O.WOOD(1), E, [1 - .05 * i for i in range(10)])
    TP = K.empty("plt", P0[-1], E)
    g = K.pbr("t_plm", (.10, .24, .045), .6)
    for i in range(9):
        a = i * 2 * PI / 9 + r.uniform(-.2, .2)
        n = 9
        V_, F = [], []
        for j in range(n):
            f = j / (n - 1)
            q = .72 * s * f
            zz = .20 * s * math.sin(PI * f * .9) - .34 * s * f ** 2
            w = .105 * s * math.sin(PI * min(.98, f + .08)) ** .7
            for sd in (-1, 1):
                V_.append((q * math.cos(a) - sd * w * math.sin(a), q * math.sin(a) + sd * w * math.cos(a), zz - .3 * w))
            V_.append((q * math.cos(a), q * math.sin(a), zz))
        for j in range(n - 1):
            F += [(3 * j, 3 * j + 2, 3 * j + 5, 3 * j + 3), (3 * j + 2, 3 * j + 1, 3 * j + 4, 3 * j + 5)]
        K.mesh("lef", V_, F, g, TP)
    for i in range(3):
        ball(O.WOOD(1), TP, (.09 * math.cos(2 * i), .09 * math.sin(2 * i), -.05), .06 * s)

    def put(t, k=0.):
        E.rotation_euler = (0, .02 * math.sin(1.3 * t + seed) + .22 * k, 0)
        TP.rotation_euler = (0, .05 * math.sin(1.7 * t + seed) + .5 * k, .05 * math.sin(t))
    return put


def s_table(S, T):
    """The spider at a table of stone: a napkin round the neck, a knife and a fork, a silver dome on the plate; it lifts the dome: nothing but a little ash; the big eyes go to us; Burghi's face, huge, looks in over the edge full of pity."""
    P.air("grey44", 1.2)
    h = _dunes(9, (.4, 24), 1.3)
    ball(_ash(1), None, (0, 2.75, .02), (.95, .62, .34))
    cyl(CREAM(), None, (0, 2.62, .375), .27, .012, n=60)
    ring(O.BRASS(), None, (0, 2.62, .385), .25, .008)
    DM = K.empty("dom", (0, 2.62, .39))
    V.lathe("dom", [(.235, 0), (.225, .08), (.17, .17), (.08, .215), (0, .225)], O.BRASS(), DM, n=60)
    ball(O.BRASS(), DM, (0, 0, .25), .028)
    PL = V.lathe("pil", [(.075, 0), (.04, .025), (0, .045)], _ash(), None, n=30)
    PL.location = (0, 2.62, .388)
    for q in (-1, 1):
        hb(O.BRASS(), None, (q * .36, 2.52, .385), (.010, .10, .005), (0, 0, -.1 * q), .003)
    sp = Spider()
    ball(CREAM(), sp.E, (0, -.175, .13), (.085, .02, .10))
    b = T0.burghi()
    keylight(1.2, (0, 2.8, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .46))
        DM.location = (.22 * k, 2.62, .39 + .55 * k)
        DM.rotation_euler = (0, .7 * k, 0)
        g = seg(u, .56, .62)
        sp.put(t, (0, 3.02, .33 + .02 * math.sin(3 * t)), .1 * math.sin(1.2 * t) * (1 - k), look=(0, lerp(-.5, .1, g)), wide=lerp(.9, 1.35, g), blink=lt - .8, brow=lerp(.3, 1.2, g), step=0, s=.95)
        bu(T, t, lt, b, lerp(1.6, .92, ease(seg(u, .02, .24))), 3.75, -.35, z=h(.9, 3.75) - .10, look=(-.5, -.6), wide=1.1, brow=1.1, tilt=-.14, nod=.16, arms=(1.0, 2.0 + .1 * math.sin(6 * t)), blink=lt - 1.3)
        dolly(u, (-.55, -.45, 1.45), (.10, -.10, 1.25), (.25, 3.0, .88), (.18, 3.0, .82), 27, (-.05, .04))
        return {}
    return anim


def s_sky(S, T):
    """From the sky it rains the menu: gnats with parasols of down, seeds like small helicopters; the spider catches one gnat with a net of silk like a trampoline; round it green blades shoot out of the grey, first one, then a whole wave of green."""
    P.air("morn44", 1.2)
    _dunes(4, (.4, 24), 1.1)
    sp = Spider()
    r = random.Random(8)
    sm = K.pbr("t_slk", (.86, .80, .60), .3, coat=.5, emit=(1, .85, .5), es=.12)
    CX, CY, CZ = .55, 2.85, .62
    for i in range(12):
        a = i * PI / 6
        K.tube("web", [(CX, CY, CZ - .10), (CX + .52 * math.cos(a), CY + .40 * math.sin(a), CZ)], .005, sm, None)
    for k in range(1, 6):
        K.tube("web", [(CX + .104 * k * math.cos(i * PI / 6), CY + .08 * k * math.sin(i * PI / 6), CZ - .10 + .02 * k) for i in range(13)], .005, sm, None)
    for q in (-1, 1):
        K.tube("stk", [(CX + q * .54, CY, -.05), (CX + q * .52, CY, .64)], .018, O.WOOD(1), None)
    dn = K.pbr("t_dwn", (.86, .78, .56), .7, alpha=.75)
    FA = []
    for i in range(20):
        E = K.empty("fal", (0, 0, 0))
        if i % 3:
            ball(O.WOOD(1), E, (0, 0, 0), (.022, .022, .035))
            for j in range(9):
                a = j * 2 * PI / 9
                K.tube("fal", [(0, 0, .03), (0, 0, .12), (.075 * math.cos(a), .075 * math.sin(a), .17)], .003, dn, E)
        else:
            ball(INK(), E, (0, 0, 0), (.020, .034, .020))
            ball(CREAM(), E, (-.012, -.034, .012), .009)
            ball(CREAM(), E, (.012, -.034, .012), .009)
            for q in (-1, 1):
                ball(dn, E, (q * .035, .01, .022), (.035, .018, .004), (0, -.4 * q, 0))
        FA.append((E, r.uniform(-2.2, 2.2), r.uniform(2.3, 5.5), r.random(), r.uniform(0, 6)))
    gm = [K.pbr("t_gr%d" % i, c, .6) for i, c in enumerate(((.13, .30, .045), (.22, .38, .055), (.075, .20, .035)))]
    GR = []
    for i in range(330):
        x, y = r.uniform(-3.4, 3.4), r.uniform(2.2, 6.6)
        hh = r.uniform(.12, .34)
        E = K.empty("grs", (x, y, 0))
        l_ = r.uniform(-.10, .10)
        K.tube("grs", [(0, 0, -.02), (l_ * .3, 0, hh * .6), (l_, 0, hh)], .014, gm[i % 3], E, [1., .8, .1])
        GR.append((E, math.hypot(x + .55, y - 2.8), r.uniform(0, 6)))
    z = T0.ziad()
    keylight(1.25, (0, 2.9, 1.2))

    def anim(t, lt, u):
        for E, x, y, p, w in FA:
            f = (.20 * t + p) % 1
            E.location = (x + .18 * math.sin(2 * t + w), y, 3.4 - 3.5 * f)
            E.rotation_euler = (.2 * math.sin(3 * t + w), .3 * math.sin(2.3 * t + w), 3 * t + w)
        E = FA[0][0]
        f = seg(u, .02, .28)
        d = max(0, (u - .28) * lt / max(u, 1e-6))
        E.location = (CX, CY, lerp(2.6, CZ - .03, f) + (.28 * abs(math.sin(5 * d)) * math.exp(-1.2 * d)))
        hop = abs(math.sin(5 * d)) * math.exp(-1.2 * d) if d > 0 else 0
        sp.put(t, (-.42, 2.75, .02 + .14 * hop), -.45, look=(.5, .45), wide=1.2, blink=lt - .9, brow=.9, step=0, wave=.8, s=1.05)
        k = seg(u, .44, .98) * 5.2
        for G, r_, w in GR:
            q = min(1, max(0, 1.7 * (k - r_)))
            G.scale = (1, 1, max(.001, q * (1 + .25 * math.sin(PI * q))))
            G.rotation_euler = (.08 * math.sin(2 * t + w), .10 * math.sin(1.7 * t + w), 0)
        z.location = (1.62, 3.6, .02)
        zi(T, t, z, (.48, -.30, 1.32 + .05 * math.sin(2 * t), .3, .9), (-.24, -.30, 1.02, -.1, .1), 1, yaw=-.45, pitch=-.12, brows=.9, blink=lt - .8)
        dolly(u, (-.45, -.95, 1.15), (.35, -1.15, 1.45), (.30, 3.0, .92), (.30, 3.1, .92), 26, (-.05, .05))
        return {}
    return anim


def s_party(S, T):
    """The green island as a party: palms pop up like from a jack in the box, birds land in a swing, one drums on a coconut, the spider spins round a glitter ball of dew, paper garlands of leaves; Burghi dances in the middle."""
    P.air("sun44", 1.15)
    GN = K.pbr("t_mos", (.10, .22, .045), .95, bump=1., bscale=9, col2=(.17, .30, .060), cscale=2)
    ball(GN, None, (0, 5.0, -2.62), (6.4, 4.8, 2.70))
    PM = []
    for i, (x, y, hh) in enumerate(((-1.75, 4.3, 1.5), (1.85, 4.4, 1.7), (-2.7, 5.6, 2.0), (2.95, 5.7, 1.9), (-.75, 5.9, 2.1), (.95, 6.1, 1.9))):
        E = K.empty("plr", (x, y, .0))
        PM.append((E, _palm((0, 0, 0), hh, .95, i + 1, E), .02 + .05 * i))
    from f4410_seven import _dove
    cols = ((.62, .20, .045), (.70, .42, .055), (.10, .25, .15), (.36, .24, .10))
    BD = [_dove("bd%d" % i, K.pbr("t_bd%d" % (i % 4), cols[i % 4], .6)) for i in range(7)]
    CC = ball(O.WOOD(1), None, (-1.15, 2.95, .16), (.20, .20, .18))
    DB = K.empty("dbl", (0, 0, 0))
    ball(K.pbr("t_dew", (.82, .74, .48), .04, coat=1., metal=.7), DB, (0, 0, 0), .16)
    r = random.Random(3)
    for i in range(90):
        a, c = r.uniform(0, 2 * PI), r.uniform(-1, 1)
        s_ = math.sqrt(1 - c * c)
        ball(O.BRASS(), DB, (.158 * s_ * math.cos(a), .158 * s_ * math.sin(a), .158 * c), .015)
    LS = [K.light("SPOT", (0, 3.4, 2.05), 90, c, .05) for c in ((1, .72, .30), (.80, 1, .45), (1, .48, .22))]
    for l in LS:
        l.data.spot_size, l.data.spot_blend = .5, .5
        l.visible_glossy = False
    TH = K.tube("dth", [(0, 0, 0)] * 2, .005, K.pbr("t_slk", (.86, .80, .60), .3, coat=.5, emit=(1, .85, .5), es=.12), None)
    for k in range(17):
        q = k / 16
        ball((S0.TOM(), MUST(), GN)[k % 3], None, (lerp(-1.75, 1.85, q), 4.1, 1.90 - .55 * math.sin(PI * q) + .1 * q), (.075, .02, .10))
    sp = Spider()
    b = T0.burghi()
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for E, put, a0 in PM:
            q = seg(u, a0, a0 + .12)
            E.scale = (max(.001, ease(q)), max(.001, ease(q)), max(.001, ease(q) * (1 + .3 * math.sin(PI * q))))
            put(t, .25 * math.sin(6 * t + 9 * a0))
        bt = abs(math.sin(6.5 * t))
        ends = ((-1.15, 2.95, .34), (1.35, 3.0, .10), (.95, 3.6, .10), (-1.9, 3.5, .10), (1.95, 3.7, .10), (-.95, 4.2, .10), (2.3, 3.1, .02))
        for i, (put, e) in enumerate(zip(BD, ends)):
            k = ease(seg(u, .26 + .05 * i, .46 + .05 * i))
            s0 = Vector((3.5 * (-1) ** i, 7, 3.4))
            p = s0.lerp(Vector(e), k) + Vector((0, 0, .5 * math.sin(PI * k) + (.05 * abs(math.sin(6.5 * t + i)) if k >= 1 else 0)))
            put(t + .1 * i, p, (0 if e[0] > 0 else PI) + .35 * math.sin(3.2 * t + i) + (.6 if e[0] > 0 else -.6), 1. if k < 1 else 0., .5 * math.sin(13 * t + i), 1.35)
        CC.scale = (.20 + .015 * bt, .20 + .015 * bt, .18 - .02 * bt)
        DB.location, DB.rotation_euler = (.42, 3.45, 1.98), (0, 0, 2.2 * t)
        A.pts(TH, [(.42, 3.45, 2.1), (.42, 3.45, 5)])
        for i, l in enumerate(LS):
            l.location = (.42, 3.40, 1.98)
            l.rotation_euler = (.9 + .3 * math.sin(1.4 * t + i), 0, 1.9 * t + 2.1 * i)
        a = 2.6 * t
        sp.put(t, (.42 + .34 * math.cos(a), 3.45 + .20 * math.sin(a), 1.62 + .06 * math.sin(6 * t)), .5 * math.sin(a), look=(0, 0), wide=1.1, blink=lt - 1.5, brow=1., step=9 * t, s=.62, hang=.4)
        w = math.sin(6.5 * t)
        bu(T, t, lt, b, -.12 + .10 * w, 2.75, .30 * w, z=.07 + .06 * bt, look=(.3 * w, .2), wide=1.05, brow=.9, tilt=.12 * w, arms=(1.9 + .6 * w, 1.9 - .6 * w), blink=lt - 1.)
        dolly(u, (.55, -1.05, 1.35), (-.45, -1.15, 1.55), (.10, 3.2, 1.05), (.10, 3.2, 1.12), 27, (.06, -.06))
        return {}
    return anim


def s_boil(S, T):
    """Years later on the calm sea: Burghi in a brass bath tub, a rubber duck, a scrubbing brush, blissful; the water round him starts to simmer, bubbles as big as melons, steam; the duck jumps; he looks at the tap: closed; Ziad in the rowing boat points down."""
    P.air("morn44", 1.2)
    sea = Sea()
    TB = K.empty("tub", (0, 0, 0))
    o = V.lathe("tub", [(.30, .02), (.48, .06), (.60, .28), (.66, .52), (.71, .56), (.66, .57), (.60, .52), (.54, .30), (.42, .12), (0, .10)], O.BRASS(), TB, n=80)
    o.scale = (1.25, .92, 1)
    wt = cyl(K.pbr("t_wtb", (.50, .62, .42), .06, coat=1., alpha=.85), TB, (0, 0, .43), .60, .02, n=60)
    wt.scale = (1.25 * wt.scale[0], .92 * wt.scale[1], wt.scale[2])
    r = random.Random(6)
    fm = K.pbr("t_foa", (.88, .82, .64), .5, sss=.4)
    for i in range(34):
        a = r.uniform(0, 2 * PI)
        q = r.uniform(.70, .95)
        ball(fm, TB, (.70 * q * math.cos(a), .52 * q * math.sin(a), .46), r.uniform(.04, .085))
    K.tube("tap", [(.72, 0, .45), (.72, 0, .82), (.60, 0, .90), (.50, 0, .80)], .032, O.BRASS(), TB)
    DK = K.empty("dck", (0, 0, 0))
    ball(MUST(), DK, (0, 0, .06), (.12, .085, .075))
    ball(MUST(), DK, (-.08, 0, .16), .06)
    ball(S0.TOM(), DK, (-.145, 0, .15), (.035, .03, .012))
    ball(INK(), DK, (-.115, -.04, .18), .011)
    b = T0.burghi()
    BO = rowboat((1.75, 4.2, 0), -.5, .85, (.42, .10, .030))
    z = T0.ziad()
    bm = K.pbr("t_bub", (.80, .80, .58), .04, coat=1., alpha=.35)
    BB = [(ball(bm, None, (0, 0, -9), 1), r.uniform(-1.9, 2.0), r.uniform(1.75, 4.6), r.random(), r.uniform(.05, .17)) for _ in range(70)]
    ST = Puffs(26, (.84, .78, .60), .28)
    keylight(1.25, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .62))
        sea.a = 1 + 1.3 * k
        sea.put(t)
        s_ = math.sin(24 * t) * .02 * k
        tz = sea.at(-.42, 2.85)
        TB.location, TB.rotation_euler = (-.42 + s_, 2.85, tz - .10), (0, .05 * math.sin(1.4 * t) + s_, .15)
        c = seg(u, .50, .56)
        bu(T, t, lt, b, -.50 + s_, 2.86, .10, z=tz - .10 + .02 * math.sin(2 * t), look=(.7 * c, -.4 * c), wide=lerp(.30, 1.4, c), brow=lerp(.4, 1.1, c), tilt=.07 * math.sin(2 * t) * (1 - c), nod=-.10 * (1 - c), arms=(lerp(2.0 + .3 * math.sin(7 * t), 2.3, c), lerp(1.2, 2.3, c)), blink=9)
        j = abs(math.sin(7 * t)) * k
        DK.location = (.12 + s_, 2.42, tz + .36 + .34 * j)
        DK.rotation_euler = (0, .5 * math.sin(9 * t) * k, .4)
        for o, x, y, p, s in BB:
            f = (1.1 * t + p) % 1
            q = s * k * min(1, 3 * f) * (1 + .4 * (f > .85))
            o.location = (x, y, sea.at(x, y) + .3 * q) if f < .95 and k > .02 else (0, 0, -9)
            o.scale = (q + .001,) * 3
        ST.put(t, (-.3, 3.3, .1) if k > .1 else (0, 0, -9), (.1, .1, .7), .34 * k + .001)
        BO.location = (1.75, 4.2, sea.at(1.75, 4.2) + .05)
        z.location, z.rotation_euler = (1.55, 4.1, sea.at(1.75, 4.2) + .14), (0, 0, 0)
        zi(T, t, z, (.44, -.30, .92 + .04 * math.sin(3 * t), .3, -.2), (-.30, -.34, 1.10, -.2, .2), 1, yaw=-.45, pitch=.12, brows=.9, blink=lt - .8)
        dolly(u, (-.75, -1.15, 1.75), (.30, -.95, 1.65), (.22, 3.2, .98), (.22, 3.2, .98), 26, (-.05, .05))
        return {}
    return anim


def s_born(S, T):
    """Steam opens like a curtain: out of the water comes one black tip, a breath, then two huge eyes, water runs over them, they blink into the light; the baby island stands there and hiccups a small ring; Burghi in the tub, duck on his head, melts."""
    P.air("morn44", 1.2)
    sea = Sea()
    kd = Kid()
    r = random.Random(6)
    DR = [(ball(K.pbr("t_drp", (.62, .72, .50), .04, coat=1., alpha=.7), None, (0, 0, -9), r.uniform(.015, .035)), r.uniform(0, 2 * PI), r.random(), r.uniform(.6, 1.2)) for _ in range(70)]
    LP, RP = Puffs(16, (.84, .78, .60), .5), Puffs(16, (.84, .78, .60), .5)
    RG = ring(K.pbr("t_rgs", (.74, .60, .36), 1., alpha=.7, sss=.3), None, (0, 0, -9), 1, .22)
    b = T0.burghi()
    TB = K.empty("tub", (0, 0, 0))
    o = V.lathe("tub", [(.30, .02), (.48, .06), (.60, .28), (.66, .52), (.71, .56), (.66, .57), (.60, .52), (.54, .30), (.42, .12), (0, .10)], O.BRASS(), TB, n=80)
    o.scale = (1.25, .92, 1)
    H_ = bpy.data.objects["b_head"]
    DK = K.empty("dck", (0, .02, .40), H_)
    ball(MUST(), DK, (0, 0, .06), (.12, .085, .075))
    ball(MUST(), DK, (-.08, 0, .16), .06)
    ball(S0.TOM(), DK, (-.145, 0, .15), (.035, .03, .012))
    ball(INK(), DK, (-.115, -.04, .18), .011)
    keylight(1.25, (0, 2.9, 1.2))

    def anim(t, lt, u):
        k = .45 * ease(seg(u, .04, .24)) + .55 * ease(seg(u, .36, .62))
        x, y = .50, 3.4
        sea.put(t, [(x, y, .4 + 2.8 * ((.7 * lt + i / 3) % 1), .07 * (1 - ((.7 * lt + i / 3) % 1)) * (.4 + k), .16) for i in range(3)])
        op = seg(u, .66, .70)
        hc = max(0, (u - .80) * lt / max(u, 1e-6))
        j = .10 * math.exp(-9 * hc) * (hc > 0)
        kd.put(t, (x, y, lerp(-1.75, -.02, k) + j), 1.85, .02, .04 * math.sin(2 * t), look=(-.45 * op, -.05), wide=lerp(.35, 1.35, op), blink=(u - .74) * lt / max(u, 1e-6), brow=.8, jaw=.15 + .7 * math.exp(-5 * hc) * (hc > 0), puff=.7 * seg(u, .5, .7))
        for o, a, p, v in DR:
            f = (1.2 * t + p) % 1
            q = .5 + .5 * f * v
            o.location = (x + (1 - .55 * k * (1 - f)) * 1.1 * q * math.cos(a), y - .15 + 1.0 * q * math.sin(a), lerp(1.2 * k, 0, f * f)) if 0 < k < .999 or u < .8 else (0, 0, -9)
        g = seg(u, .02, .5)
        LP.put(t, (x - .3 - 1.8 * g, 2.9, .1), (-.5, 0, .6), .40 * (1 - .8 * g))
        RP.put(t, (x + .3 + 1.8 * g, 2.9, .1), (.5, 0, .6), .40 * (1 - .8 * g))
        RG.location = (x, y, 1.45 + .8 * hc) if hc > 0 else (0, 0, -9)
        s = .16 + .30 * hc
        RG.scale = (s, s, s)
        tz = sea.at(-1.02, 3.0)
        TB.location, TB.rotation_euler = (-1.12, 3.0, tz - .10), (0, .05 * math.sin(1.4 * t), .15)
        bu(T, t, lt, b, -1.14, 3.0, .45, z=tz - .10, look=(.7, lerp(-.3, .25, k)), wide=1.35, brow=1.1, tilt=.10 * op * math.sin(3 * t), arms=(lerp(1.2, 2.2, op), lerp(1.2, 2.2, op)), blink=lt - 1.)
        dolly(u, (.45, -1.25, 1.15), (-.45, -.85, 1.35), (-.15, 3.2, .85), (-.15, 3.2, .92), 26, (.05, -.05))
        return {}
    return anim


def s_name(S, T):
    """A birth certificate as large as a door: ink foot print, little cord; Ziad stamps it; Burghi ties a bib round the baby island and hands it a rattle made of a pumice stone; on the wall hangs the picture of the father, very big, very cross, the same brows."""
    P.air("morn44", 1.2)
    sea = Sea(amp=.7)
    kd = Kid()
    bib = K.pbr("t_bib", (.80, .72, .48), .9)
    n, m = 40, 10
    a, f = np.meshgrid(np.linspace(-1.15, 1.15, n), np.linspace(0, 1, m))
    R_ = .74 + .22 * f
    K.mesh("bib", np.stack([R_ * np.sin(a) * (1 + .1 * f), -R_ * np.cos(a), .10 - .16 * f * np.cos(a * 1.2)], -1).reshape(-1, 3), OK.grid(n, m), bib, kd.E)
    ball(S0.TOM(), kd.E, (0, -.86, .03), (.05, .015, .04))
    PF = K.empty("pic", (-1.55, 4.7, 1.62))
    hb(O.BRASS(), PF, (0, 0, 0), (.80, .05, .66), bevel=.04)
    hb(K.pbr("t_pcb", (.40, .20, .055), .8), PF, (0, -.045, 0), (.70, .01, .56), bevel=0)
    IS = Isle((-1.60, 4.60, 1.28), .15, True, True)
    IS.E.scale = (.145, .03, .19)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (-1.55 + q * .55, 4.78, .7), (.03, .03, 1.2), bevel=.01)
    PC = K.empty("crt", (1.38, 3.55, .95))
    hb(CREAM(), PC, (0, 0, 0), (.52, .012, .70), bevel=.004)
    for q in (-1, 1):
        hb(O.BRASS(), PC, (q * .47, -.016, 0), (.008, .003, .62), bevel=0)
        hb(O.BRASS(), PC, (0, -.016, q * .62), (.47, .003, .008), bevel=0)
    for zz, w in ((-.08, .32), (-.17, .26), (-.26, .30)):
        hb(INK(), PC, (0, -.016, zz), (w, .003, .010), bevel=0)
    K.prim("cone", "ico", LEATHER(), PC, loc=(0, -.02, .28), rot=(0, 0, 0), radius1=.24, radius2=.06, depth=.30, vertices=40).scale = (1, .04, 1)
    for i in range(3):
        ball(LEATHER(), PC, (.03 * i, -.02, .47 + .05 * i), (.035 + .015 * i, .006, .03 + .012 * i))
    SM = cyl(S0.TOM(), PC, (.28, -.018, -.45), .11, .006, (PI / 2, 0, 0), n=50)
    ST = K.empty("stm", (0, 0, 0))
    cyl(O.WOOD(1), ST, (0, 0, .03), .11, .06, n=40)
    cyl(O.BRASS(), ST, (0, 0, .13), .03, .16)
    ball(O.WOOD(1), ST, (0, 0, .23), .055)
    ST.rotation_euler = (PI / 2, 0, 0)
    z, b = T0.ziad(), T0.burghi()
    RT = K.empty("rat", (0, 0, 0))
    ball(K.pbr("t_pum", (.52, .46, .32), .95, bump=1.6, bscale=22), RT, (0, 0, .26), .10)
    cyl(S0.TOM(), RT, (0, 0, .08), .018, .24)
    keylight(1.25, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        IS.put(t, .35, look=(.5, -.4), wide=.65, blink=lt - 2., brow=-1., v=.10)
        w = math.sin(12 * t)
        kd.put(t, (-.15, 3.35, .0), 1.25, 0, .05 * math.sin(3 * t), look=(-.6 + .1 * w, .15), wide=1.25, blink=lt - 1.2, brow=.8, jaw=.35 + .2 * math.sin(5 * t), puff=.6)
        hit = ease(seg(u, .30, .38)) - ease(seg(u, .44, .54))
        SM.location = (.28, -.018, -.45) if u > .38 else (0, 5, 0)
        hx = Vector((1.66, lerp(3.20, 3.50, hit), .50))
        ST.location = hx
        z.location = (1.95, 3.05, .05)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (hx.x - 1.95, hx.y - 3.05 - .24, hx.z - .02, .1, .2), 1, yaw=-.5, pitch=.05, lean=-.05, brows=.8, blink=lt - .8)
        bu(T, t, lt, b, -1.32, 2.95, .55, z=.0, look=(.6, -.2), wide=1.1, brow=1., tilt=.08 * math.sin(3 * t), nod=.05, arms=(1.2, 1.75 + .12 * w), blink=lt - 1.)
        RT.location = (-.72, 2.55, 1.02 + .03 * w)
        RT.rotation_euler = (.2, .35 * w, 0)
        dolly(u, (-.35, -1.35, 1.55), (.25, -.95, 1.45), (.08, 3.5, 1.10), (.12, 3.5, 1.05), 26, (-.05, .05))
        return {}
    return anim


def s_voice(S, T):
    """The baby breathes in deep; Ziad, Burghi with tin pots on their ears, the scholars behind sand bags; a dreadful moment; the mouth opens: out comes one tiny Sound no bigger than an apple, squeaks, says good day and falls into the water with a plop."""
    P.air("ash44", 1.25)
    sea = Sea(amp=.7)
    kd = Kid()
    bm = Boom("sml", case=True)
    b, z = T0.burghi(), T0.ziad()
    H_ = bpy.data.objects["b_head"]
    V.lathe("pot", [(.30, 0), (.31, .16), (.22, .24), (0, .25)], O.BRASS(), H_, n=50).location = (0, .02, .16)
    sb = K.pbr("t_sbg", (.46, .36, .18), .95, bump=.8, bscale=30)
    hb(O.WOOD(1), None, (-1.35, 3.1, -.02), (1.05, .85, .05), bevel=.03)
    for k in range(3):
        for i in range(5 - k):
            ball(sb, None, (-1.95 + .32 * i + .16 * k, 2.55, .12 + .17 * k), (.19, .13, .10))
    keylight(1.2, (0, 2.9, 1.2))

    def anim(t, lt, u):
        e = seg(u, .60, .64)
        br = ease(seg(u, .08, .52)) * (1 - e)
        d = max(0, (u - .62) * lt / max(u, 1e-6))
        x = lerp(.35, -.10, min(1, 1.6 * d))
        zz = .55 + .75 * d - 1.35 * d * d
        sp_ = d > 0 and zz < 0
        sea.put(t, [(-.1, 2.35, 1.1 * max(0, d - .98), .05 * math.exp(-2 * max(0, d - .98)) * (d > .98), .08)])
        kd.put(t, (.95, 3.4, .0), 1.55 * (1 + .16 * br), -.10, .02 * math.sin(26 * t) * br, look=(-.3, lerp(.3, -.2, e)), wide=lerp(1.1, .35, br) + .25 * e, blink=lt - .7, brow=lerp(.6, -.4, br) + .5 * e, jaw=.05 + .95 * e * math.exp(-2 * d), puff=.35 + .8 * br)
        bm.put(t, (x, 2.35, zz) if d > 0 and not sp_ else (0, 0, -30), .20 * min(1, 5 * d + .1), .1, look=(0, 0), wide=1.1, blink=9, brow=.8, jaw=.5, amp=.6, arms=(1.2, 1.2))
        r_ = seg(u, .80, .88)
        bu(T, t, lt, b, -1.70, 3.1, .45, z=.03 - .10 * br, look=(.6, -.2 * r_), wide=lerp(.45, 1.25, r_), brow=lerp(-.2, 1., r_), tilt=.02 * math.sin(26 * t) * br, arms=(2.35, 2.35), blink=9)
        z.location = (-.92, 3.25, .03)
        zi(T, t, z, (.22, -.12, lerp(1.56, 1.2, r_), .1, .8), (-.22, -.12, lerp(1.56, 1.2, r_), -.1, .8), 1, yaw=.55, pitch=.06, lean=.10 * br, brows=.9, blink=(u - .1) * lt / max(u, 1e-6))
        dolly(u, (.45, -1.05, 1.15), (-.25, -.75, 1.25), (-.22, 3.2, .92), (-.18, 3.1, .80), 27, (.05, -.05))
        return {}
    return anim


def s_learn(S, T):
    """The small one at a school desk on the beach: he practises puffs: a round one, a square one, a heart... no: a star of ash falls apart; three scholars in a boat behind their needle write every hiccup down; the line only makes small waves; Ziad nods like a proud uncle."""
    P.air("morn44", 1.2)
    sea = Sea(amp=.8)
    kd = Kid()
    hb(O.WOOD(1), None, (.85, 2.72, .30), (.52, .22, .025), bevel=.01)
    for q in (-1, 1):
        hb(O.WOOD(2), None, (.85 + q * .44, 2.72, .05), (.03, .18, .26), bevel=.01)
    hb(CREAM(), None, (.80, 2.66, .335), (.20, .13, .010), (0, 0, .1), .003)
    PN = cyl(MUST(), None, (0, 0, 0), .014, .24, (0, 0, 0))
    pm = K.pbr("t_ksm", (.52, .40, .22), 1., bump=.6, bscale=3, sss=.2)
    PF = []
    for k in range(3):
        E = K.empty("shp", (0, 0, -9))
        for i in range(26):
            a = i * 2 * PI / 26
            if k == 0:
                p = (math.cos(a), math.sin(a))
            elif k == 1:
                q = max(abs(math.cos(a)), abs(math.sin(a)))
                p = (.9 * math.cos(a) / q, .9 * math.sin(a) / q)
            else:
                f = (3 * a / (2 * PI)) % 1
                j = int(3 * a / (2 * PI)) % 3
                A_, B_ = [(1.25 * math.sin(2 * PI * w / 3), 1.25 * math.cos(2 * PI * w / 3)) for w in (j, j + 1)]
                p = (lerp(A_[0], B_[0], f), lerp(A_[1], B_[1], f))
            ball(pm, E, (.26 * p[0], 0, .26 * p[1]), .062)
        PF.append(E)
    BO = rowboat((-1.62, 4.2, 0), .25, 1.05, (.05, .17, .14))
    FK = [Z.folk(k, (0, 0, 0), 0, .78) for k in ("expert1", "lady")]
    ND = Needle((0, 0, 0), .72, .15)
    z = T0.ziad()
    RK = ball(LAVA(1), None, (-.35, 2.9, -.10), (.50, .42, .20))
    del RK
    keylight(1.25, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        n = 3
        q = u * n
        i, f = min(n - 1, int(q)), q - int(q)
        jw = math.exp(-((f - .22) / .10) ** 2)
        kd.put(t, (.85, 3.55, .0), 1.40 * (1 + .05 * jw), -.12, .05 * math.sin(2 * t), look=(-.1, lerp(-.6, .6, jw)), wide=1.1, blink=lt - .9, brow=.5 + .5 * jw, jaw=.12 + .4 * jw, puff=.25)
        for k, E in enumerate(PF):
            d = q - k - .20
            E.location = (.85 + .04 * math.sin(3 * t), 3.4, 1.18 + .85 * d) if 0 < d < 1.15 else (0, 0, -9)
            s = min(1, 4 * max(0, d)) * (1 + .5 * max(0, d - .6))
            E.scale = (s, s, s)
            E.rotation_euler = (0, .15 * math.sin(4 * t), .1)
        PN.location = (.92 + .05 * math.sin(9 * t), 2.62, .45)
        PN.rotation_euler = (.3, .3 + .15 * math.sin(9 * t), 0)
        bz = sea.at(-1.25, 4.2)
        BO.location, BO.rotation_euler = (-1.62, 4.2, bz + .04), (0, .03 * math.sin(1.5 * t), PI / 2 - .1)
        for j, o in enumerate(FK):
            o.R.location = (-2.08 + .92 * j, 4.35, bz + .16)
            o.pose(t + j, look=(.5, .1), wide=1.15, brow=.6, yaw=.35, nod=.10 * abs(math.sin(4 * t + j)), tilt=.04 * math.sin(2 * t + j), talk=.2, blink=(t + j) % 3 - 1, a=(.32, -.34, .98), b=(-.30, -.32, 1.0 + .05 * math.sin(9 * t + j)), bob=.01)
        ND.E.location = (-1.66, 3.95, bz + .30)
        ND.put(t, lambda s: .16 * math.sin(5 * (t - s)) * math.sin(.9 * (t - s)) ** 2, .9)
        z.location = (-.26, 2.95, .08)
        zi(T, t, z, (.36, -.34, 1.12 + .03 * math.sin(2 * t), .2, .4), (-.20, -.30, 1.05, -.1, .2), 1, yaw=.55, pitch=.03 + .05 * math.sin(4 * t), brows=.8, blink=lt - .8)
        dolly(u, (.55, -1.25, 1.55), (-.25, -1.15, 1.45), (-.12, 3.4, 1.12), (-.08, 3.4, 1.12), 26, (.05, -.05))
        return {}
    return anim


def s_sleep(S, T):
    """Night: a mobile of taxi, moon and clouds turns over the island; the sea rocks it, Burghi in a boat has pulled a patchwork quilt up to its nose, sings, puts a finger to his mouth; the eyes fall shut; on its top the spider sleeps too."""
    P.air("nit44", 1.15)
    stars(160, 90, (18, 34))
    sea = Sea(amp=1.1)
    kd = Kid()
    n = 60
    a, f = np.meshgrid(np.linspace(-1.75, 1.75, n), np.linspace(0, 1, 30))
    Q = K.mesh("qlt", np.zeros((n * 30, 3)), OK.grid(n, 30), CREAM(), None)
    ms = [S0.TOM(), MUST(), K.pbr("t_q3", (.075, .20, .14), .9), K.pbr("t_q4", (.72, .62, .40), .9)]
    for m in ms:
        Q.data.materials.append(m)
    for i, p in enumerate(Q.data.polygons):
        c_, r_ = i % (n - 1), i // (n - 1)
        p.material_index = 1 + (c_ // 7 + r_ // 5 * 3) % 4
    Q.modifiers.new("s", "SOLIDIFY").thickness = .03
    MB = K.empty("mob", (.45, 3.35, 2.62))
    for q in (0, PI / 2):
        K.tube("mob", [(-.72 * math.cos(q), -.72 * math.sin(q), 0), (.72 * math.cos(q), .72 * math.sin(q), 0)], .012, O.WOOD(1), MB)
    K.tube("mob", [(0, 0, 0), (0, 0, 2.5)], .006, CREAM(), MB)
    HG = []
    mn = glow("t_mon", (1, .84, .46), 1.1)
    for i in range(4):
        a_ = i * PI / 2
        E = K.empty("mhg", (.72 * math.cos(a_), .72 * math.sin(a_), 0), MB)
        K.tube("mhg", [(0, 0, 0), (0, 0, -.40)], .004, CREAM(), E)
        if i == 0:
            ball(mn, E, (0, 0, -.52), .13)
        elif i == 2:
            for q in (-1, 0, 1):
                ball(K.pbr("t_cmb", (.72, .64, .42), 1., sss=.4), E, (.10 * q, 0, -.50 + .03 * (q == 0)), (.10, .07, .075))
        elif i == 1:
            hb(MUST(), E, (0, 0, -.50), (.17, .08, .055), bevel=.03)
            hb(INK(), E, (0, 0, -.42), (.09, .07, .045), bevel=.02)
            for q in (-1, 1):
                cyl(INK(), E, (q * .10, -.08, -.55), .04, .02, (PI / 2, 0, 0))
        else:
            K.prim("cone", "mcn", LEATHER(), E, loc=(0, 0, -.50), radius1=.13, radius2=.03, depth=.20, vertices=30)
        HG.append(E)
    sp = Spider()
    BO = rowboat((-1.12, 3.0, 0), .9, .95, (.42, .10, .030))
    b = T0.burghi()
    keylight(1.0, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        rk = .09 * math.sin(1.9 * t)
        k = ease(seg(u, .20, .66))
        kd.put(t, (.45, 3.4, .0), 1.65, -.05, rk, look=(-.4, .2 * (1 - k)), wide=lerp(.85, .10, k), blink=9, brow=.3, jaw=.10 + .10 * abs(math.sin(1.2 * t)) * k, puff=.25)
        R_ = 1.02 + .75 * f
        zz = .30 - .28 * f + .03 * np.sin(5 * a + 2 * t) * f + .02 * np.sin(1.9 * t)
        A.put(Q, np.stack([.45 + R_ * np.sin(a) + .6 * rk * zz, 3.4 - 1.02 * R_ * np.cos(a), zz], -1).reshape(-1, 3))
        MB.rotation_euler = (0, 0, .7 * t)
        for i, E in enumerate(HG):
            E.rotation_euler = (.10 * math.sin(1.6 * t + i), .10 * math.cos(1.4 * t + i), -.7 * t)
        sp.put(t, (.45 + 1.38 * rk, 3.28, 1.24 + .01 * math.sin(2 * t)), .1, look=(0, 0), wide=.06, blink=9, brow=.2, step=0, s=.55)
        bz = sea.at(-1.12, 3.0)
        BO.location, BO.rotation_euler = (-1.12, 3.0, bz + .04), (0, .04 * math.sin(1.5 * t), .35)
        w = math.sin(1.9 * t)
        bu(T, t, lt, b, -1.10, 3.0, .50, z=bz + .14, look=(.6, .0), wide=.85, brow=.8, tilt=.10 * w, arms=(2.0 + .2 * w, 1.5 + .1 * w), blink=lt - 1.2)
        dolly(u, (.45, -1.25, 1.35), (-.20, -1.45, 1.85), (-.18, 3.2, 1.10), (-.12, 3.3, 1.32), 26, (.05, -.04))
        return {}
    return anim
