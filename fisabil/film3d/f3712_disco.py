"""FILM 37, scene 12: the haunted dancer.

Lines: 0 B Ziad... this dancer... half of him has fallen off! | 1 Z don't go near! this is a fungus that was waiting with them in the soil | 2 B his half is on the floor! and he is still dancing! | 3 Z the fungus makes a substance that keeps him from getting tired or hungry | 4 B and why does it want him to dance? | 5 Z to spread the dust over everyone... like a flying salt shaker! | 6 B you're fired from the band! take your half with you! | 7 Z don't worry. it doesn't harm people... and Zuzu is far away from it | 8 B Zuzu! don't shake hands with anybody!"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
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
    import band as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from band import Zeez, home, key, lawn
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Science News"), (5, 5, "WVU")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_half)), dict(t0=w(1) - .3, f=live(s_fungus)), dict(t0=w(2) - .3, f=live(s_floor)), dict(t0=w(3) - .3, f=live(s_tireless)),
            dict(t0=w(4) - .3, f=live(s_why)), dict(t0=w(5) - .3, f=live(s_shaker)), dict(t0=w(6) - .3, f=live(s_fired)), dict(t0=w(7) - .3, f=live(s_safe)),
            dict(t0=w(8) - .3, f=live(s_hands))]


def disco(k=1., seed=1, tiles=True, look="und37"):
    """The dance cellar under the roots: a floor of lit tiles, clay walls, roots like curtains, a mirror ball, old mirrors. Returns set(t, k) for floor + ball."""
    R.soil((), .62 * k, 4.6, seed=seed, lamp=False)
    T_ = []
    C = ((1, .42, .05), (.10, .62, .16), (.95, .66, .16))
    ms = [glow("n_tl%d" % i, c, .5) for i, c in enumerate(C)]
    if tiles:
        r = random.Random(seed)
        for i in range(9):
            for j in range(6):
                T_.append((box(ms[(i * 2 + j * 5 + (i * j) % 2) % 3], None, (-2.52 + .63 * i, 1.35 + .60 * j, .0), (.60, .57, .05), bevel=.012)))
        box(mat("n_dkf", (.030, .020, .012), .6), None, (0, 2.85, -.03), (5.8, 3.7, .05), bevel=0)
    for i, x in enumerate((-3.1, -2.1, 2.2, 3.2)):
        R.root([(x, 4.0, 4.4), (x + .2, 3.9, 2.6), (x - .15, 3.8, 1.2 + .3 * (i % 2))], .12, seed + i)
    MB = K.empty("mbl", (.1, 3.5, 2.75))
    ball(K.pbr("n_mbc", (.30, .22, .10), .3, 1.), MB, (0, 0, 0), (.30,) * 3)
    mr = K.pbr("n_mbt", (.98, .84, .56), .06, 1.)
    n_ = 0
    for i in range(13):
        a = -PI / 2 + PI * (i + .5) / 13
        m = max(4, int(26 * math.cos(a)))
        for j in range(m):
            b = 2 * PI * j / m
            box(mr, MB, (.31 * math.cos(a) * math.cos(b), .31 * math.cos(a) * math.sin(b), .31 * math.sin(a)), (.012, .062, .062), (0, -a, b), .002)
    K.tube("mbs", [(.1, 3.5, 3.05), (.1, 3.5, 4.4)], .010, R.IRON(), None)
    sp = []
    for i, (x, c) in enumerate(((-2.2, (1, .62, .20)), (2.4, (.50, 1, .48)), (.2, (1, .86, .55)))):
        l = K.light("SPOT", (x, 1.4, 3.6), 260 * k, c, .05, (0, 3, .5), angle=34, blend=.5)
        l.visible_glossy = False
        sp.append((l, x))
    D_ = W.Dots(90, (1, .80, .42), 1.0, "mbd")                                       # spots of light that wander over the wall
    q = np.random.default_rng(seed).random((90, 3))
    K.light("AREA", (0, .4, 2.6), 60 * k, (1, .84, .58), 1.6, (0, 2.8, .8)).visible_glossy = False
    key(.65 * k, (0, 2.5, .9))

    def f(t, g=1.):
        for i, m in enumerate(ms):
            OK.ES(m, (.10 + .75 * max(0, math.sin(4.2 * t + 2.1 * i)) ** 2) * g)
        MB.rotation_euler.z = .7 * t
        for i, (l, x) in enumerate(sp):
            p = Vector((1.3 * math.sin(1.1 * t + 2 * i), 3.0, .2))
            l.rotation_euler = (p - l.location).to_track_quat("-Z", "Y").to_euler()
        a = q[:, 0] * 2 * PI + .25 * t
        D_.set(np.column_stack([3.9 * np.sin(a), np.full(90, 4.38), 1.9 + 1.7 * (q[:, 1] * 2 - 1)]), .022 * g + .0001)
    return f


class Ghoul:
    """The haunted dancer: most of the belly is gone; in its place a plug of ivory powder that dusts."""

    def __init__(self, s=.9, dust=160):
        self.z, self.s = Zeez("adult", s), s
        P_ = K.empty("plg", (0, .27, .25), self.z.E)
        pm = mat("n_pwd", (.88, .76, .50), 1., bump=1., bscale=30, col2=(.72, .56, .30), cscale=9)
        r = random.Random(3)
        for _ in range(22):
            a, q = r.uniform(0, 2 * PI), r.random() ** .5
            ball(pm, P_, (.12 * q * math.cos(a), r.uniform(-.02, .06), .11 * q * math.sin(a)), (r.uniform(.035, .065),) * 3)
        self.D = W.Dots(dust, (1, .74, .34), .30, "pdr")
        self.q = np.random.default_rng(4).random((dust, 4))

    def pose(self, t, loc, rot=0., k=1., dust=1., hop=1., **kw):
        b = 6.2
        j = abs(math.sin(b * t / 2)) * hop
        w = math.sin(b * t / 2) * hop
        kw.setdefault("arms", ((.16 + .10 * w, 0, .28 + .20 * w), (-.16 + .10 * w, 0, .28 - .20 * w)))
        kw.setdefault("wide", 1.0)
        self.z.pose(t, (loc[0] + .08 * w, loc[1], loc[2] + .16 * j - .10 * self.s), rot + .35 * w, stand=1., tilt=.35 * w, wing=.30 + .15 * j, **kw)
        self.z.Ab.scale = (1, .28, 1)
        q = self.q
        f = (q[:, 0] + .45 * t) % 1
        a = 2 * PI * q[:, 1]
        c = np.column_stack([loc[0] + (.10 + .75 * f * q[:, 2]) * np.cos(a), loc[1] + (.10 + .75 * f * q[:, 2]) * np.sin(a), loc[2] + np.maximum(.02, .42 * self.s * (1 - f) + .30 * q[:, 3] * f)])
        self.D.set(c, np.where(q[:, 3] < dust, .010, .0001))


def half(loc, rot=0., s=.9):
    """The half he lost: a ringed belly on the floor."""
    E = K.empty("hlf", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    b, d = R._skin("adult")["b"], R._skin("adult")["d"]
    o = K.prim("uv_sphere", "hlf", b, E, loc=(0, 0, .15), scale=(.17, .36, .15), segments=50, ring_count=34)
    K.keep(o, lambda v: v.y > -.18)
    for i in range(4):
        y = -.09 + .095 * i
        r = math.sqrt(1 - (y / .36) ** 2)
        o = K.prim("torus", "hlf", d, E, loc=(0, y, .15), rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.045, major_segments=50, minor_segments=8)
        o.scale = (.171 * r, .151 * r, .16)
    pm = mat("n_pwd", (.88, .76, .50), 1., bump=1., bscale=30, col2=(.72, .56, .30), cscale=9)
    q = random.Random(6)
    for _ in range(18):
        a, g = q.uniform(0, 2 * PI), q.random() ** .5
        ball(pm, E, (.12 * g * math.cos(a), -.18 + q.uniform(-.03, .03), .15 + .10 * g * math.sin(a)), (q.uniform(.03, .055),) * 3)
    return E


class Floor:
    """The dancers around: n singers who hop to the beat."""

    def __init__(self, n=8, seed=1, s=.55, y=(2.9, 4.0), skip=None):
        r = random.Random(seed)
        self.Q = [(Zeez("adult", s * r.uniform(.9, 1.1), detail=0), (-2.4 + 4.8 * (i + .5) / n + r.uniform(-.1, .1), y[0] + (y[1] - y[0]) * (i % 2) + r.uniform(-.1, .1), .03), r.random() * .6) for i in range(n)]

    def __call__(self, t, k=1., look=None):
        for z, p, f in self.Q:
            w = math.sin(3.1 * t + f)
            z.pose(t, (p[0], p[1], p[2] + .10 * abs(w) * k), .3 * w * k, stand=1., wide=.9 + (.4 if look else 0), look=look(p) if look else (.3 * w, 0), tilt=.22 * w * k, arms=((.12, 0, .16 + .18 * w * k), (-.12, 0, .16 - .18 * w * k)), blink=(t + 5 * f) % 3.2)


def s_half(S, T):
    """Half of him has fallen off! a disco cellar: lit tiles, the mirror ball; in the middle one dancer whirls; click: the back half drops, rolls away; Burghi's glass... jaw drops."""
    f = disco(1., 1)
    fl = Floor(8, 1)
    g = Ghoul(.95)
    h = half((0, 0, -9), 1.2)
    b = R.burghi()

    def anim(t, lt, u):
        f(t)
        k = seg(u, .38, .60)
        fl(t, 1 - .8 * k)
        g.pose(t, (.45, 2.35, .03), dust=k)
        if u < .38:
            g.z.Ab.scale = (1, 1, 1)
        h.location = (.55 + .75 * ease(k), 2.25 - .35 * ease(k), .02 + .35 * abs(math.cos(2.5 * PI * k)) * (1 - k)) if k > 0 else (0, 0, -9)
        h.rotation_euler = (0, 0, 1.2 + 4 * ease(k))
        s = ease(seg(u, .42, .5))
        bu(T, t, lt, b, -.95, 2.05, .55, z=.03 + .05 * abs(math.sin(3.1 * t)) * (1 - s), look=(.7, -.3 * s), wide=1.1 + .4 * s, brow=.6 + .4 * s, tilt=.14 * math.sin(3.1 * t) * (1 - s), arms=(1.4 + .4 * math.sin(6.2 * t) * (1 - s), 1.4 - .4 * math.sin(6.2 * t) * (1 - s)), blink=lt - 1.)
        dolly(u, (.65, -1.35, 1.35), (.0, -1.05, 1.20), (0, 2.7, .98), (.05, 2.6, .85), 22, (.06, -.05))
        return {}
    return anim


def s_fungus(S, T):
    """Don't go near! Ziad's arm bars the way; in the wall of clay a pocket of soil under a big magnifier: pale threads and little round spores next to a sleeping child: they waited together."""
    f = disco(.95, 2)
    g = Ghoul(.70)
    E = K.empty("mgl", (.95, 2.55, 1.35))
    ring(R.GOLD(), E, (0, 0, 0), .56, .040, (PI / 2, 0, 0))
    cyl(mat("n_sol", (.13, .062, .026), .95, bump=1., bscale=9), E, (0, .07, 0), .55, .06, (PI / 2, 0, 0), bevel=0)
    K.tube("mgh", [(.40, 0, -.40), (.80, .05, -.85)], .040, O.WOOD(1), E, [1, 1.3])
    n = Zeez("nymph", .52)
    n.E.parent = E
    r = random.Random(5)
    th = mat("n_thr", (.86, .74, .48), .8, emit=(.9, .72, .40), es=.12)
    for i in range(15):
        a = r.uniform(0, 2 * PI)
        p = [Vector((.50 * math.cos(a), .02, .50 * math.sin(a)))]
        for _ in range(4):
            p.append(p[-1] * .80 + Vector((r.uniform(-.07, .07), 0, r.uniform(-.07, .07))))
        K.tube("thr", p, .008, th, E, [1.2, .8, .3])
    SP = [(ball(th, E, (0, 0, 0), (.028,) * 3), r.uniform(0, 2 * PI), r.uniform(.34, .48)) for _ in range(20)]
    z = R.ziad((-1.0, 2.2, 0), .35)

    def anim(t, lt, u):
        f(t, .7)
        g.pose(t, (2.35, 3.5, .03))
        for i, (o, a, q) in enumerate(SP):
            o.location = (q * math.cos(a + .12 * t), -.02, q * math.sin(a + .12 * t))
            o.scale = (.026 * (1 + .25 * math.sin(3 * t + i)),) * 3
        n.pose(t, (0, -.06, -.12), PI / 2 - .5, wide=-.5, grow=1, blink=.08)
        zi(T, t, z, (.56, -.18, 1.24, .1, 1.1), (-.50, -.25, 1.15, .1, 1.1), ease(seg(u, .02, .12)), yaw=.30, brows=-.4, lean=.04, blink=lt - 1.9)
        dolly(u, (-.55, -1.05, 1.25), (.25, -.95, 1.32), (.0, 2.5, 1.22), (.15, 2.5, 1.26), 23, (-.05, .05))
        return {}
    return anim


def s_floor(S, T):
    """His half is on the floor and he still dances! low camera behind the lost half on the glowing tiles; beyond it the dancer spins on without noticing; Burghi points down, up, down."""
    f = disco(1., 3)
    fl = Floor(7, 3)
    g = Ghoul(1.05)
    half((.75, 1.45, .03), .9, 1.05)
    b = R.burghi()

    def anim(t, lt, u):
        f(t)
        fl(t, .4, lambda p: ((.2 - p[0]) * .5, -.2))
        g.pose(t, (.25, 2.75, .03))
        d = .5 + .5 * math.sin(4 * t)
        bu(T, t, lt, b, -.95, 2.10, .50, z=.03, look=(.7, lerp(-.8, .2, d)), wide=1.5, brow=1., tilt=-.12 * d, arms=(1.2, 1.9 - .7 * d), blink=lt - 1.6)
        dolly(u, (.85, -.55, .55), (.35, -.75, .85), (.10, 2.4, .72), (.05, 2.4, .82), 23, (.06, -.06))
        return {}
    return anim


def s_tireless(S, T):
    """Never tired, never hungry: a clock's hands spin; a plate with sap goes past untouched, a pillow too; the others fall asleep one after the other, he dances on; a mirror shows it."""
    f = disco(1., 4)
    fl = Floor(6, 4, y=(3.1, 3.9))
    g = Ghoul(.95)
    z = R.ziad((-1.55, 2.0, 0), .5)
    C_ = K.empty("clk", (1.95, 4.0, 2.05))
    cyl(O.WOOD(1), C_, (0, .05, 0), .44, .10, (PI / 2, 0, 0), bevel=.02)
    cyl(R.CREAM(), C_, (0, -.005, 0), .38, .02, (PI / 2, 0, 0), bevel=0)
    for i in range(12):
        a = PI * i / 6
        box(O.INK(), C_, (.32 * math.sin(a), -.018, .32 * math.cos(a)), (.016, .004, .055), (0, a, 0), 0)
    hs = [K.empty("hnd", (0, -.022 - .004 * i, 0), C_) for i in range(2)]
    box(O.INK(), hs[0], (0, 0, .13), (.020, .004, .28), bevel=0)
    box(O.INK(), hs[1], (0, 0, .09), (.028, .004, .19), bevel=0)
    cu = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.09, .005), (.115, .06), (.12, .13), (.108, .13), (.10, .06), (0, .02)], R.CREAM(), cu, n=40)
    cyl(mat("n_sap", (.90, .46, .06), .1, coat=1.), cu, (0, 0, .105), .106, .006, bevel=0)

    def anim(t, lt, u):
        f(t, .9)
        for i, (q, p, h) in enumerate(fl.Q):
            k = 1 - ease(seg(u, .15 + .10 * i, .25 + .10 * i))
            w = math.sin(3.1 * t + h) * k
            q.pose(t, (p[0], p[1], p[2] + .10 * abs(w)), .3 * w, stand=.35 + .65 * k, wide=.9 * k - .5 * (1 - k), tilt=.22 * w + .3 * (1 - k), arms=((.12, 0, .16 + .18 * w), (-.12, 0, .16 - .18 * w)), blink=9 if k > .5 else .08)
        g.pose(t, (.42, 2.55, .03))
        hs[0].rotation_euler.y, hs[1].rotation_euler.y = 9 * lt, .75 * lt
        cu.location = (lerp(2.4, -1.0, seg(u, .2, .75)), 1.95, .55 + .03 * math.sin(5 * t))
        zi(T, t, z, (.55, -.22, 1.12, .9, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.35, brows=.5, blink=lt - 1.5)
        dolly(u, (-.45, -1.30, 1.25), (.25, -1.25, 1.25), (-.05, 2.8, .98), (.10, 2.8, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_why(S, T):
    """Why does it want him to dance? Burghi with a magnifier in front of the powder on the tiles, runs one claw through it, the claw is ivory; he looks up, slowly."""
    f = disco(.9, 5)
    g = Ghoul(.85)
    b = R.burghi()
    pw = mat("n_pwd", (.88, .76, .50), 1., bump=1., bscale=30, col2=(.72, .56, .30), cscale=9)
    ball(pw, None, (.12, 1.72, .025), (.34, .24, .035))
    ball(pw, None, (.42, 1.95, .025), (.20, .16, .028))
    MG = K.empty("mgg", (0, 0, 0))
    ring(R.GOLD(), MG, (0, 0, 0), .15, .018, (PI / 2, 0, 0))
    cyl(K.pbr("n_mgl", (.80, .95, .80), .02, coat=1., alpha=.15), MG, (0, 0, 0), .145, .010, (PI / 2, 0, 0), bevel=0)
    cyl(O.WOOD(1), MG, (0, 0, -.27), .020, .24, bevel=.004)

    def anim(t, lt, u):
        f(t, .8)
        g.pose(t, (1.05, 3.1, .03))
        k = ease(seg(u, .60, .85))
        bu(T, t, lt, b, -.20, 2.15, .10 + .5 * k, z=-.02, look=(.2 + .6 * k, -.9 + 1.0 * k), wide=1.0 + .4 * k, brow=-.6 + 1.5 * k, nod=.28 * (1 - k), tilt=.05, arms=(.9, 1.3), blink=lt - 1.2)
        MG.location = (.16, 1.72, .72 - .06 * k)
        MG.rotation_euler = (.5, .2, 0)
        dolly(u, (.55, -.55, .95), (.0, -.75, 1.05), (.05, 2.2, .70), (.15, 2.3, .82), 23, (.05, -.05))
        return {}
    return anim


def s_shaker(S, T):
    """Like a flying salt shaker: he flies in circles below the mirror ball, a brass cap with holes on his end; ivory snow sinks on every head; Ziad holds an umbrella of ... a lid over himself."""
    f = disco(1., 6)
    fl = Floor(8, 6)
    g = Zeez("adult", .85)
    cp = V.lathe("shk", [(0, .22), (.10, .20), (.165, .12), (.175, .0), (.165, -.10), (.0, -.10)], U.STEEL(), None, n=50)
    cp.parent = g.E
    cp.location, cp.rotation_euler = (0, .46, .25), (-PI / 2, 0, 0)
    for i in range(7):
        a = PI * i / 3
        r_ = .07 if i < 6 else 0
        ball(O.INK(), g.E, (r_ * math.cos(a), .665 - (.02 if i < 6 else 0), .25 + r_ * math.sin(a)), (.016, .010, .016))
    D = W.Dots(420, (1, .74, .34), .35, "snw")
    q = np.random.default_rng(9).random((420, 3))
    z = R.ziad((-1.55, 2.05, 0), .5)

    def anim(t, lt, u):
        f(t)
        fl(t, .7, lambda p: (0, .8))
        a = lambda tt: 1.5 * tt
        P0 = lambda tt: np.column_stack([.25 + 1.25 * np.sin(a(tt)), 2.95 + .65 * np.cos(a(tt)), 1.85 + .12 * np.sin(3 * tt)])
        p = P0(np.array([t]))[0]
        g.pose(t, tuple(p), PI / 2 + a(t) * -1 + PI, wide=1.0, look=(0, 0), wing=.85 + .15 * math.sin(38 * t), sing=.3)
        g.E.rotation_euler = (0, .25, math.atan2(math.cos(a(t)) * 1.25, .65 * math.sin(a(t))) + 0)
        life = (q[:, 0] + .55 * t) % 1
        b_ = P0(t - life / .55)
        D.set(np.column_stack([b_[:, 0] + .22 * (q[:, 1] - .5) * (1 + 2 * life), b_[:, 1] + .22 * (q[:, 2] - .5) * (1 + 2 * life), np.maximum(.04, b_[:, 2] - 1.9 * life ** 1.3)]), .010)
        zi(T, t, z, (.55, -.22, 1.50, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.35, pitch=-.12, brows=.8, blink=lt - 1.8)
        dolly(u, (.55, -1.35, 1.15), (-.15, -1.45, 1.35), (0, 2.9, 1.18), (.02, 2.9, 1.22), 22, (.06, -.05))
        return {}
    return anim


def s_fired(S, T):
    """You're fired! he holds out the lost half at arm's length on a dustpan, points at the stairs; the dancer whirls past him with a wave."""
    f = disco(1., 7)
    fl = Floor(6, 7, y=(3.3, 4.0))
    g = Ghoul(.95)
    b = R.burghi()
    E = K.empty("pan", (0, 0, 0))
    box(R.SAFF(), E, (0, 0, .01), (.44, .36, .02), bevel=.005)
    for x, y, w_, d in ((-.22, 0, .02, .36), (.22, 0, .02, .36), (0, .18, .46, .02)):
        box(R.SAFF(), E, (x, y, .05), (w_, d, .10), bevel=.004)
    cyl(O.WOOD(1), E, (0, .34, .06), .022, .34, (PI / 2 - .2, 0, 0), bevel=.004)
    h = half((0, -.02, .03), .4, .60)
    h.parent = E

    def anim(t, lt, u):
        f(t)
        fl(t, .6)
        x = lerp(-.1, 2.0, ease(seg(u, .3, 1.)))
        g.pose(t, (x, 2.75, .03))
        j = math.sin(15 * t)
        bu(T, t, lt, b, -.62, 2.05, .35, z=.03, look=(.7, .0), wide=1.2, brow=-1., tilt=.03 * j, arms=(1.35, 1.95 + .06 * j), shake=.5, blink=lt - 1.9)
        E.location, E.rotation_euler = (-1.02, 1.62, .72 + .01 * j), (.12, .05 * j, -.3)
        dolly(u, (.35, -.95, 1.20), (-.05, -.85, 1.15), (.0, 2.4, .95), (.10, 2.4, .95), 23, (-.05, .05))
        return {}
    return anim


def s_safe(S, T):
    """It doesn't harm people, and Zuzu is far from it: Ziad's calming hands; up in the clean bright tree Zuzu in a bubble of leaves... the picture shows both floors of the world: below the disco, above through the ceiling a hole with evening light and Zuzu on the edge, waving."""
    f = disco(.9, 8)
    g = Ghoul(.60)
    z = R.ziad((-.55, 2.15, 0), .20)
    HL = K.empty("hol", (1.05, 3.55, 1.95))
    ring(mat("n_sol2", (.20, .095, .036), .95, bump=1., bscale=8), HL, (0, 0, 0), .60, .12, (PI / 2, 0, 0))
    cyl(glow("n_evl", (1, .56, .18), .55), HL, (0, .10, 0), .58, .02, (PI / 2, 0, 0), bevel=0)
    R.leaves([(1.05, 3.45, 2.50, .22), (.60, 3.45, 2.35, .20), (1.52, 3.45, 2.32, .20)], 90, .17, 3, (.060, .19, .035), (.22, .38, .05), 0, .3)
    q = Zeez("adult", .58)
    K.light("POINT", (1.05, 3.0, 2.0), 22, (1, .74, .40), .2)

    def anim(t, lt, u):
        f(t, .7)
        g.pose(t, (2.3, 3.4, .03))
        w = math.sin(8 * t)
        q.pose(t, (1.05, 3.35, 1.52), -.15, stand=1., wide=.9, look=(-.5, -.3), arms=((.10, 0, .10), (-.18, 0, .34 + .10 * w)), tilt=.08 * math.sin(2 * t), blink=lt - 1.3)
        zi(T, t, z, (.50, -.28, 1.36, .4, .1), (-.44, -.34, 1.00 + .02 * math.sin(3 * t), .1, .9), ease(seg(u, .05, .25)), yaw=.20, tilt=.05, brows=.5, blink=lt - 1.8)
        dolly(u, (-.45, -1.05, 1.25), (.20, -1.10, 1.38), (.10, 2.6, 1.22), (.18, 2.6, 1.32), 23, (-.05, .05))
        return {}
    return anim


def s_hands(S, T):
    """Don't shake hands with anybody! through a leaf rolled into a megaphone he shouts up to the tree; Zuzu, with six tiny mittens, hides all its hands behind its back at once."""
    P.air("nit37", 1.05)
    R.lawn("nit37", 1., (), 72, 20000)
    R.oak((1.5, 3.7, 0), 5.0, .40, 31, 1.2, 3000)
    R.home((-4.6, 9.4, 0), 1.0, .2, 1, 1.)
    R.home((5.6, 10.4, 0), 1.0, -.2, 0, 1.)
    K.tube("bgh", [(1.5, 3.6, 1.75), (.7, 2.9, 1.55), (-.1, 2.6, 1.60)], .10, R.bark(), None, [1.5, 1, .6])
    key(1.1, (0, 2.3, 1.1))
    q, q2 = Zeez("adult", .72), Zeez("adult", .55)
    b = R.burghi()
    mg = V.lathe("mgp", [(.05, 0), (.07, .12), (.12, .26), (.20, .38), (.19, .38), (.11, .26), (.06, .12), (.04, 0)], mat("n_mgp", (.075, .22, .04), .55, coat=.5, bump=.3, bscale=9), None, n=50)

    def anim(t, lt, u):
        k = ease(seg(u, .50, .62))
        q.pose(t, (.62, 2.62, 1.68), -.35, stand=1., wide=.8 + .6 * k, brow=.5 * k, look=(-.8, -.3), arms=((lerp(.16, -.10, k), 0, lerp(.26, .02, k)), (lerp(-.16, .10, k), 0, lerp(.26, .02, k))), blink=lt - 1.2)
        q2.pose(t, (-.02, 2.55, 1.66), .35, stand=1., wide=.9, look=(.6, 0), arms=((.22, 0, .22 + .05 * math.sin(9 * t)), (-.08, 0, .10)), blink=lt - 1.7)
        bu(T, t, lt, b, -1.05, 1.95, .55, z=.04 + .05 * abs(math.sin(5 * t)), look=(.6, .6), wide=1.4, brow=.8, nod=-.16, tilt=.05, arms=(1.4, 1.95), blink=9)
        mg.location, mg.rotation_euler = (-.78, 1.55, 1.13 + .05 * abs(math.sin(5 * t))), (PI / 2 - 1.05, .55, 0)
        dolly(u, (.35, -1.05, .95), (-.05, -1.15, 1.30), (-.05, 2.4, 1.28), (-.02, 2.4, 1.42), 22, (.05, -.06))
        return {}
    return anim
