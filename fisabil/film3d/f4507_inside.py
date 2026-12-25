"""FILM 45, scene 7: inside the ice, how a crumb of wood stops a crack.

Lines: 0 B how can crumbs beat my hammer?! | 1 Z come, we enter the ice... and run with the crack! | 2 B it is running! faster... it gets away! | 3 Z do you see what is before it? a thread of wood! | 4 B the crack stopped! the wood holds it! | 5 Z every thread pulls the two sides of the crack together! | 6 B like iron in the heart of a wall! | 7 Z and when its surface melts... the wood stays on it like a coat! | 8 B ice that wears a coat like me! a secret agent!"""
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
    import iceship as D0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(5, 5, "99% Invisible")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_beaten)), dict(t0=w(1) - .3, f=live(s_enter)), dict(t0=w(2) - .3, f=live(s_race)), dict(t0=w(3) - .3, f=live(s_thread)),
            dict(t0=w(4) - .3, f=live(s_stop)), dict(t0=w(5) - .3, f=live(s_pull)), dict(t0=w(6) - .3, f=live(s_wall)), dict(t0=w(7) - .3, f=live(s_coat)),
            dict(t0=w(8) - .3, f=live(s_twin))]


def _hall(n=44, seed=3, y0=2., y1=16.):
    """The inside of the ice: a hall of slanting crystal columns, green and cold, light behind."""
    r = random.Random(seed)
    M_ = [K.pbr("i_cr%d" % i, c, .10, coat=1., bump=.3, bscale=2) for i, c in enumerate(((.10, .36, .29), (.20, .50, .40), (.05, .24, .21), (.34, .62, .48)))]
    for i in range(n):
        q = r.choice((-1, 1))
        y = r.uniform(y0, y1)
        s = r.uniform(.18, .55)
        hb_ = K.prim("cylinder", "cry", M_[r.randrange(4)], None, loc=(q * r.uniform(1.9, 4.2), y, r.uniform(.6, 2.6)), rot=(r.uniform(-.5, .5), q * r.uniform(.1, .7), r.random() * 3), radius=s, depth=r.uniform(3, 5.5), vertices=6, bevel=.03)
    hb(M_[2], None, (0, 9, -.06), (6, 11, .06), bevel=0)
    for i in range(26):
        s = r.uniform(.05, .22)
        q = r.choice((-1, 1))
        K.prim("cylinder", "cry", M_[r.randrange(4)], None, loc=(q * r.uniform(1.1, 2.), r.uniform(y0, y1), .1), rot=(r.uniform(-.4, .4), r.uniform(-.4, .4), 0), radius=s, depth=r.uniform(.3, 1.), vertices=6, bevel=.01)
    return M_


class Crik:
    """The crack as a creature: a jagged white bolt with a big-eyed head that runs along the floor. put(t, head, back) back = function of distance to the point."""

    def __init__(self, n=26):
        m = K.pbr("i_crk", (.93, .96, .82), .3)
        self.n = n
        self.T = K.tube("crk", [(0, 0, 0)] * n, .055, m, None, [1.3] + [1.] * (n - 6) + [.9, .8, .6, .4, .2])
        self.SP = [K.tube("crk", [(0, 0, 0)] * 3, .026, m, None, [1, .7, .1]) for _ in range(10)]
        self.H = K.empty("crh", (0, 0, 0))
        K.prim("cone", "crh", m, self.H, loc=(0, 0, 0), rot=(-PI / 2, 0, 0), radius1=.17, radius2=.02, depth=.42, vertices=5)
        self.ey = Eyes(self.H, (0, -.16, .13), .85)
        self.LG = [K.tube("crg", [(0, 0, 0)] * 3, .022, m, None) for _ in range(2)]

    def put(self, t, head, path, step=.16, run=1., look=(0, 0), wide=1.2, brow=-.6, yaw=0., blink=9.):
        """path(d): the point d behind the head, on the ground."""
        self.H.location = Vector(head) + Vector((0, 0, .34 + .04 * run * abs(math.sin(14 * t))))
        self.H.rotation_euler = (0, 0, yaw)
        self.ey.put(look=look, wide=wide, brow=brow, blink=blink)
        P_ = [Vector(self.H.location) if i == 0 else Vector(path(step * i)) + Vector((.13 * (-1) ** i, 0, .05 + .24 * max(0, 1 - i / 3))) for i in range(self.n)]
        A.pts(self.T, P_)
        for j, o in enumerate(self.SP):
            i = 2 + 2 * j
            p = P_[i]
            q = (-1) ** j
            A.pts(o, [p, p + Vector((q * .24, .03, .0)), p + Vector((q * .50, .16, .0))])
        for q, o in zip((-1, 1), self.LG):
            s = math.sin(14 * t + (q > 0) * PI) * run
            h = self.H.location
            A.pts(o, [h + Vector((q * .07, .05, -.10)), h + Vector((q * .11, -.05 + .10 * s, -.20)), Vector((h.x + q * .10, h.y + .18 * s, .02 + .06 * max(0, s)))])


def s_beaten(S, T):
    """The kitchen after the blow: the headless hammer handle in his claw, Burghi walks round the block, knocks at it with his knuckle, puts the magnifier on it, pulls the moustache straight: offended."""
    P.air("warm45", 1.1)
    hb(TOBA(), None, (0, 5.4, 1.7), (5, .05, 2.2), bevel=0)
    hb(O.WOOD(1), None, (0, 3.6, -.05), (5, 2.4, .05), bevel=0)
    hb(STONE(), None, (.35, 3.55, .30), (.55, .42, .30), bevel=.03)
    BL = block(None, (.35, 3.55, .92), (.40, .32, .32), True)
    b, ts = agent()
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .17, .02, (PI / 2, 0, 0))
    gl = cyl(K.pbr("i_gla", (.80, .84, .62), .03, coat=1., alpha=.10), MG, (0, 0, 0), .165, .01, (PI / 2, 0, 0), n=50)
    gl.visible_shadow = False
    cyl(O.WOOD(1), MG, (0, 0, -.30), .02, .26)
    HN = cyl(O.WOOD(1), None, (0, 0, 0), .034, .62)
    r = random.Random(4)
    for i in range(26):
        K.prim("ico_sphere", "shd", K.pbr("i_irn", (.24, .25, .20), .3, metal=.9), None, loc=(r.uniform(-1.1, 1.3), r.uniform(2.8, 3.4), .03), radius=r.uniform(.02, .05), subdivisions=1)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .85))
        x = lerp(-.80, .02, k)
        s = math.sin(2.6 * t)
        bu(T, t, lt, b, x, 2.70 + .05 * s, lerp(.75, .30, k), look=(.5, -.2 + .2 * s), wide=.85, brow=-.7, tilt=.06 * s, nod=.10, arms=(1.75, 1.0), blink=lt - 1.2)
        ts.put(t, .35)
        MG.location, MG.rotation_euler = (x + .30, 2.42, 1.16 + .05 * s), (0, .15, .1)
        HN.location, HN.rotation_euler = (x - .42, 2.56, .82), (.2, .5 + .1 * s, 0)
        dolly(u, (-.35, -.95, 1.45), (.25, -.65, 1.40), (-.10, 3.3, 1.02), (.10, 3.3, 1.05), 27, (-.04, .04))
        return {}
    return anim


def s_enter(S, T):
    """Down into it: through the face of the block between the crystals into a hall of green columns; Ziad runs in, coat tails... arms going, looks back, waves Burghi after him; a thin white line shoots between them."""
    P.air("lake45", 1.15)
    _hall()
    K.light("POINT", (0, 9, 2.6), 420, (.75, 1, .78), 1.).visible_glossy = False
    b, ts = agent()
    z = D0.ziad()
    n = 40
    m = K.pbr("i_crk", (.93, .96, .82), .3)
    C_ = K.tube("crk", [(0, 0, 0)] * n, .035, m, None, [1.] * (n - 4) + [.8, .6, .4, .1])
    keylight(1.0, (0, 3., 1.3))

    def anim(t, lt, u):
        s = math.sin(11 * t)
        yz, yb = lerp(2.6, 4.6, u), lerp(2.1, 3.9, u)
        z.location = (-.55, yz, .05 * abs(math.cos(11 * t)))
        zi(T, t, z, (.30, -.24 - .12 * s, 1.08 + .14 * s, .1, .2), (-.38, -.20 + .12 * s, lerp(1.08 - .14 * s, 1.45, seg(u, .4, .5)), -.1, .6), 1, yaw=.30, lean=.10, tilt=.04 * s, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, .62, yb, -.25, look=(-.5, .1), wide=1.35, brow=.9, tilt=.10 * s, arms=(1.8 + .4 * s, 1.8 - .4 * s), blink=lt - 1.1)
        ts.put(t, .3)
        k = seg(u, .12, .80)
        ln = lerp(-1.6, 13, k)
        A.pts(C_, [Vector((.08 + .10 * (-1) ** i + .25 * math.sin(.9 * (ln - .14 * i)), ln - .14 * (n - 1 - i) if True else 0, .04)) for i in range(n)])
        dolly(u, (.15, -2.6, 2.1), (.05, .15, 1.45), (.05, 4.5, 1.05), (.05, 6.2, 1.10), 25, (.10, -.03))
        return {}
    return anim


def s_race(S, T):
    """Side by side with it: the crack runs, jagged, with wild eyes and little legs, throwing chips; Burghi on his wheel behind it, coat flying, reaches out: it hops away; the columns fly past."""
    P.air("lake45", 1.15)
    r = random.Random(3)
    M_ = [K.pbr("i_cr%d" % i, c, .10, coat=1., bump=.3, bscale=2) for i, c in enumerate(((.10, .36, .29), (.20, .50, .40), (.05, .24, .21), (.34, .62, .48)))]
    hb(M_[2], None, (0, 6, -.06), (9, 7, .06), bevel=0)
    CO = []
    for i in range(26):
        o = K.prim("cylinder", "cry", M_[r.randrange(4)], None, loc=(0, 0, 1.4), rot=(r.uniform(-.3, .3), r.uniform(-.5, .5), r.random()), radius=r.uniform(.2, .55), depth=5., vertices=6, bevel=.03)
        CO.append((o, r.uniform(-7, 7), r.uniform(5.2, 9.5)))
    for i in range(14):
        o = K.prim("cylinder", "cry", M_[r.randrange(4)], None, loc=(0, 0, .05), rot=(r.uniform(-.4, .4), r.uniform(-.4, .4), 0), radius=r.uniform(.06, .16), depth=r.uniform(.2, .6), vertices=6, bevel=.01)
        CO.append((o, r.uniform(-7, 7), r.uniform(2.3, 5.)))
    CK = Crik()
    b, ts = agent()
    CH = [(K.prim("ico_sphere", "shd", WICE(), None, loc=(0, 0, -9), radius=1, subdivisions=1, scale=(.05, .03, .04)), r.uniform(-.4, .4), r.random()) for i in range(30)]
    keylight(1.1, (0, 3., 1.3))

    def anim(t, lt, u):
        v = 4.2 * t
        for o, x, y in CO:
            o.location.x, o.location.y = (x - v + 7) % 14 - 7, y
        g = max(0, math.sin(3.1 * t))
        hx = .78 + .16 * math.sin(2.2 * t) + .25 * g ** 4
        CK.put(t, (hx, 3.25, .30 * g ** 4), lambda d: (hx - d, 3.25 + .05 * math.sin(4 * d - 9 * t), 0), look=(-.4, .1), wide=1.35, brow=-.5, yaw=-.85)
        s = math.sin(13 * t)
        bu(T, t, lt, b, -.55 + .12 * math.sin(1.7 * t), 2.75, .75, z=.03 * abs(s), look=(.7, 0), wide=1.2, brow=-.4, tilt=.18 + .03 * s, arms=(2.0 + .25 * s, 1.75 + .3 * g), blink=lt - 1.)
        ts.put(t, .45)
        for o, y, p in CH:
            f = (2.4 * t + p) % 1
            o.location = (hx - .2 - 1.3 * f, 3.2 + y, 1.5 * f * (1 - f))
            o.rotation_euler = (7 * t, 9 * t * y, 0)
        dolly(u, (.25, -1.15, .95), (-.05, -.85, 1.15), (.10, 3.6, .92), (.12, 3.6, .92), 27, (.06, -.05))
        return {}
    return anim


def _fibre(pts, r=.17, name="fib", s=None):
    """A thread of wood seen from very near: a rope of strands."""
    P_ = [Vector(p) for p in pts]
    n = 60
    L = []
    for i in range(n):
        f = i / (n - 1) * (len(P_) - 1)
        j = min(len(P_) - 2, int(f))
        L.append(P_[j].lerp(P_[j + 1], f - j))
    out = [K.tube(name, L, r * .72, O.WOOD(0), None)]
    ax = (P_[-1] - P_[0]).normalized()
    e1 = ax.cross(Vector((0, 0, 1)) if abs(ax.z) < .9 else Vector((1, 0, 0))).normalized()
    e2 = ax.cross(e1)
    for k in range(7):
        out.append(K.tube(name, [p + (e1 * math.cos(.16 * i + k * .9) + e2 * math.sin(.16 * i + k * .9)) * r * .70 for i, p in enumerate(L)], r * .36, O.WOOD(k % 3), None))
    return out


def s_thread(S, T):
    """The crack's own view past its nose: columns rush by, ahead across the whole hall lies a rope of wood as thick as a tree; Ziad sits on it, legs... leans on it, thumbs it; the crack brakes with both legs."""
    P.air("lake45", 1.15)
    _hall(50, 8, 2.5, 15)
    K.light("POINT", (0, 10, 2.6), 420, (.75, 1, .78), 1.).visible_glossy = False
    _fibre([(-4, 7.0, .55), (-1, 6.8, .75), (1, 6.8, .75), (4, 7.1, 1.0)], .34)
    _fibre([(-4, 8.5, 2.7), (4, 8.0, 1.9)], .24)
    _fibre([(-3.6, 9.5, 0), (-1.4, 9.2, 4.)], .22)
    CK = Crik()
    z = D0.ziad()
    keylight(1.05, (0, 4.6, 1.3))
    sp = [(K.prim("ico_sphere", "shd", WICE(), None, loc=(0, 0, -9), radius=1, subdivisions=1, scale=(.05, .03, .04)), random.Random(i).uniform(-1, 1), random.Random(i + 9).random()) for i in range(24)]

    def anim(t, lt, u):
        k = 1 - (1 - min(1, u / .85)) ** 2
        y = lerp(2.0, 4.9, k)
        CK.put(t, (.35 * math.sin(3 * u), y, 0), lambda d: (.35 * math.sin(3 * u) * max(0, 1 - d / 3), y - d, 0), run=1 - k, look=(.2, .5 * seg(u, .4, .6)), wide=1.2 + .5 * seg(u, .4, .7), brow=lerp(-.6, 1.2, seg(u, .4, .7)), yaw=lerp(PI, .35, ease(seg(u, .62, .78))), blink=lt - 2.6)
        for o, x, p in sp:
            f = (2.2 * t + p) % 1
            o.location = (.4 * x * f + .35 * math.sin(3 * u), y - .1 - .2 * f, 1.2 * f * (1 - f)) if 0 < u < .85 else (0, 0, -9)
        z.location = (.95, 6.15, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.28, 1.28 + .03 * math.sin(4 * t), -.4, .8), 1, yaw=-.25, brows=.9, blink=lt - .8)
        dolly(ease(u), (-.35, -2.0, 1.15), (-.55, 1.75, 1.30), (.10, 6.0, 1.05), (.25, 6.2, .98), 25, (-.08, .02))
        return {}
    return anim


def s_stop(S, T):
    """Bump: the crack runs into the rope, folds like an accordion, stars round the head; the rope gives like a spring and holds; it tries left: a rope; right: a rope; sits down. Burghi lifts his hat to the rope."""
    P.air("lake45", 1.15)
    _hall(40, 12, 3.5, 13)
    K.light("POINT", (0, 9, 2.6), 380, (.75, 1, .78), 1.).visible_glossy = False
    F_ = [K.tube("fib", [(0, 0, 0)] * 24, .20, O.WOOD(0), None)] + [K.tube("fib", [(0, 0, 0)] * 24, .105, O.WOOD(k % 3), None) for k in range(6)]
    _fibre([(-3.6, 5.2, 0), (-2.0, 5., 4.)], .20)
    _fibre([(3.5, 5.2, 0), (2.0, 5., 4.)], .20)
    CK = Crik(22)
    ST = [K.prim("ico_sphere", "str", MUST(), None, loc=(0, 0, -9), radius=.05, subdivisions=1) for _ in range(5)]
    b, ts = agent(hat_=False)
    h_ = hat(None, (0, 0, 0))
    keylight(1.1, (0, 3.4, 1.3))
    hit = .16

    def anim(t, lt, u):
        d = max(0, u - hit) * lt / max(u, 1e-6)
        k = min(1, u / hit)
        bo = .55 * math.sin(9 * d) * math.exp(-2.2 * d) if d > 0 else 0
        x = lerp(-3.2, .10, k) + (bo if d > 0 else 0) * .8
        L = [Vector((.62 + max(0, bo) * math.exp(-((f - .30) * 4) ** 2), 3.9 + 0 * f, -.2 + 3.6 * f)) for f in np.linspace(0, 1, 24)]
        A.pts(F_[0], L)
        for j, o in enumerate(F_[1:]):
            A.pts(o, [p + Vector((math.cos(.45 * i + j * 1.05), math.sin(.45 * i + j * 1.05), 0)) * .155 for i, p in enumerate(L)])
        sq = 1 if d <= 0 else 1 - .62 * min(1, 6 * d)
        try_ = .5 * math.sin(4.2 * max(0, d - .5)) * (.5 < d) * (u < .72)
        CK.put(t, (x + .12 * try_, 3.35, 0), lambda q: (x - q * sq, 3.35 + .05 * math.sin(5 * q), 0), run=1. if u < hit or .3 < u < .7 else 0, look=(.8 * try_, 0), wide=1.5 if u < .5 else .8, brow=1.1 if u < .5 else -.9, yaw=-.75 if u < hit + .04 else -.35 + try_, blink=lt - 1.8)
        for i, o in enumerate(ST):
            a = 5 * t + i * 2 * PI / 5
            o.location = (x + .24 * math.cos(a), 3.30 + .20 * math.sin(a), .78) if .03 < d and u < .62 else (0, 0, -9)
        g = ease(seg(u, .40, .55))
        bw = math.sin(PI * seg(u, .60, .92))
        bu(T, t, lt, b, lerp(-2.3, -.92, g), 2.85, .75, look=(.7, .1), wide=1.25, brow=.9, tilt=.05, nod=.15 * bw, arms=(1.3, lerp(1.2, 2.5, ease(seg(u, .52, .62)))), blink=lt - 2.4)
        ts.put(t, .2)
        bx = lerp(-2.3, -.92, g)
        h_.location, h_.rotation_euler = (bx - .02 - .30 * bw, 2.90, 1.52 + .28 * bw), (0, -.5 * bw, 0)
        dolly(u, (.35, -.95, 1.15), (-.25, -1.15, 1.35), (.05, 3.8, .95), (-.10, 3.8, 1.02), 26, (.05, -.05))
        return {}
    return anim


def s_pull(S, T):
    """Two cliffs of ice want to part; between them dozens of wooden threads, each a team of small wooden men pulling: ho-ruck; the gap closes hand by hand; Ziad stands across it, one hand on each side, hair up, laughing."""
    P.air("lake45", 1.2)
    r = random.Random(3)
    dm = K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)
    CL = []
    for q in (-1, 1):
        E = K.empty("clf", (0, 0, 0))
        for i in range(9):
            K.prim("cylinder", "cry", dm, E, loc=(q * (.85 + r.uniform(0, .3)), 3.6 + .55 * i * .8, .1 + r.uniform(-.5, .5)), rot=(0, 0, r.random()), radius=.75, depth=2.4 + r.uniform(0, 2.2), vertices=6, bevel=.04)
        hb(dm, E, (q * 2.6, 6, .6), (1.5, 3.5, 1.4), bevel=.1)
        CL.append((q, E))
    RP = [(K.tube("rop", [(0, 0, 0)] * 10, .038, O.WOOD(i % 3), None), 3.05 + .02 * i if i < 3 else 3.2 + .3 * i, (.55, 1.15, 1.72, .8, 1.5, 2.0, 1.1, 1.7)[i]) for i in range(8)]
    MN = []
    for i in range(3):
        for q in (-1, 1):
            for j in range(3):
                E = K.empty("wmn", (0, 0, 0))
                m = O.WOOD((i + j) % 3)
                cyl(m, E, (0, 0, .10), .030, .13)
                ball(m, E, (0, 0, .205), .042)
                for g in (-1, 1):
                    ball(INK(), E, (g * .016, -.038, .212), .008)
                    K.tube("wmn", [(g * .02, 0, .04), (g * .045, 0, -.06)], .011, m, E)
                    K.tube("wmn", [(g * .03, 0, .14), (-q * .07, -.02, .12)], .010, m, E)
                MN.append((E, i, q, j))
    z = D0.ziad()
    keylight(1.1, (0, 3., 1.3))

    def anim(t, lt, u):
        p = (6 * u) % 1
        gp = lerp(.62, .10, (int(6 * u) + ease(min(1, 2 * p))) / 6) + .02 * math.sin(20 * t) * (p < .5)
        for q, E in CL:
            E.location = (q * gp, 0, 0)
        for i, (o, y, zz) in enumerate(RP):
            sg = .10 * (1 - min(1, 2 * p)) + .01
            A.pts(o, [(lerp(-.55 - gp, .55 + gp, f), y - .25, zz - sg * 4 * f * (1 - f)) for f in np.linspace(0, 1, 10)])
        ln = .45 * math.sin(PI * min(1, 2 * p))
        for E, i, q, j in MN:
            E.location = (q * (gp + .32 + .19 * j), 2.72, (.42, 1.02, 1.59)[i])
            E.rotation_euler = (0, q * (.15 + ln), 0)
        z.location = (0, 4.15, .55)
        zi(T, t, z, (gp * .5 + .36, -.20, 1.22, .3, .9), (-gp * .5 - .36, -.20, 1.22, -.3, .9), 1, tilt=.04 * math.sin(6 * t), lean=0, brows=1., blink=lt - .8)
        dolly(u, (.45, -1.45, 1.65), (-.25, -1.05, 1.55), (.0, 3.6, 1.22), (0, 3.6, 1.32), 27, (.05, -.05))
        return {}
    return anim


def s_wall(S, T):
    """A wall cut open like a cake: grey stone with iron bars in it, next to it the same in ice with wooden threads; Burghi knocks on both in turn, lays his ear on: the same tone; he puts his own hat on the ice wall."""
    P.air("warm45", 1.1)
    hb(TOBA(), None, (0, 6.0, 1.7), (5, .05, 2.2), bevel=0)
    hb(STONE(), None, (0, 3.6, -.05), (5, 2.6, .05), bevel=0)
    cm = K.pbr("i_cnc", (.30, .27, .20), .95, bump=1.2, bscale=14, col2=(.40, .36, .27), cscale=5)
    ir = K.pbr("i_irn", (.24, .25, .20), .3, metal=.9)
    r = random.Random(5)
    for x0, m, bar in ((-.98, cm, ir), (.98, WICE(), None)):
        for i in range(6):
            w = .74 - .05 * i
            hb(m, None, (x0, 4.3, .16 + .30 * i), (w + r.uniform(-.03, .03), .30, .152), bevel=.03)
        for i in range(5):
            x = x0 - .48 + .24 * i
            if bar:
                cyl(bar, None, (x, 4.02, 1.10), .028, 2.35)
                for j in range(20):
                    ring(bar, None, (x, 4.02, .10 + .115 * j), .029, .006, (.3, 0, 0))
            else:
                K.tube("fib", [(x + .05 * math.sin(3 * q + i), 4.0, 2.3 * q) for q in np.linspace(0, 1, 14)], .030, O.WOOD(i % 3), None)
        for j in range(3):
            if bar:
                cyl(bar, None, (x0, 3.98, .45 + .6 * j), .022, 1.5, (0, PI / 2, 0))
            else:
                K.tube("fib", [(x0 - .72 + 1.44 * q, 3.97, .45 + .6 * j + .06 * math.sin(5 * q + j)) for q in np.linspace(0, 1, 14)], .024, O.WOOD(j % 3), None)
    b, ts = agent(hat_=False)
    h_ = hat(None, (0, 0, 0))
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        g = ease(seg(u, .36, .56))
        x = lerp(-.55, .30, g)
        c = max(0, math.sin(11 * t)) * ((.08 < u < .32) or (.60 < u < .76))
        q = ease(seg(u, .80, .92))
        bu(T, t, lt, b, x, 3.0, lerp(.55, -.55, ease(seg(u, .30, .60))) if u < .6 else -.55 + .4 * q, look=(lerp(-.6, .6, g), .1), wide=lerp(.95, 1.3, seg(u, .7, .8)), brow=lerp(0, 1., seg(u, .68, .78)), tilt=lerp(-.14, .14, g), arms=(1.6 + .3 * c * (g > .5), 1.6 + .3 * c * (g < .5)), blink=lt - 1.1)
        ts.put(t, .2)
        a = Vector((x, 3.05, 1.52))
        h_.location = a.lerp(Vector((1.0, 4.25, 1.98)), q) + Vector((0, 0, .5 * math.sin(PI * q)))
        h_.rotation_euler = (0, .3 * q, 0)
        dolly(u, (-.65, -1.05, 1.45), (.55, -1.05, 1.45), (-.32, 4.0, 1.12), (.32, 4.0, 1.18), 26, (-.05, .05))
        return {}
    return anim


def s_coat(S, T):
    """Sun on the block: the outermost ice runs off in drops, and what stays grows: a fur of golden wood, thicker and thicker, till only the eyes look out; it shivers no more; Ziad fans himself and gives it buttons."""
    P.air("sun44", 1.15)
    hb(O.WOOD(1), None, (0, 3.8, -.05), (5, 2.2, .05), bevel=.0)
    hb(STONE(), None, (.35, 3.8, .22), (.62, .48, .22), bevel=.03)
    BL = K.empty("cub", (.35, 3.8, .95))
    IC = hb(PYK(), BL, (0, 0, 0), (.46, .36, .50), bevel=.05)
    ey = Eyes(BL, (0, -.46, .16), 1.25)
    r = random.Random(4)
    HR = []
    for i in range(560):
        f = r.randrange(4)
        a_, b_ = r.uniform(-1, 1), r.uniform(-1, 1)
        if f == 0:
            p, d = Vector((.46 * a_, -.36, .50 * b_)), Vector((0, -1, -.6))
            if abs(p.x) < .30 and .02 < p.z < .32:
                continue
        elif f == 1:
            p, d = Vector((.46, .36 * a_, .50 * b_)), Vector((1, 0, -.6))
        elif f == 2:
            p, d = Vector((-.46, .36 * a_, .50 * b_)), Vector((-1, 0, -.6))
        else:
            p, d = Vector((.46 * a_, .36 * b_, .50)), Vector((a_ * .8, -.3 + b_ * .5, .5))
        d = (d + Vector((r.uniform(-.4, .4), r.uniform(-.4, .4), r.uniform(-.4, .4)))).normalized()
        o = K.prim("cone", "hai", O.WOOD(i % 3) if i % 4 else CREAM(), BL, loc=(0, 0, 0), radius1=.022, radius2=.003, depth=1., vertices=6)
        o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        HR.append((o, p, d, r.uniform(.10, .20), r.random()))
    BT = [cyl(S0.TOM(), BL, (0, -.50, -.08 - .16 * i), .042, .03, (PI / 2, 0, 0)) for i in range(3)]
    im = ICE(.8)
    DR = [(ball(im, None, (0, 0, -9), (.018, .018, .028)), r.uniform(-.5, .5), r.random()) for _ in range(26)]
    z = D0.ziad()
    FN = K.empty("fan", (0, 0, 0))
    for i in range(9):
        a = -.75 + .19 * i
        hb((MUST(), CREAM())[i % 2], FN, (.13 * math.sin(a), 0, .13 * math.cos(a)), (.024, .003, .13), (0, a, 0), 0)
    keylight(1.25, (0, 2.8, 1.4))

    def anim(t, lt, u):
        g = seg(u, .16, .72)
        sh = .010 * math.sin(44 * t) * (1 - g)
        BL.location = (.35 + sh, 3.8, .95)
        for o, p, d, l, q in HR:
            k = ease(max(0, min(1, (g - .5 * q) / .5)))
            ln = max(.001, l * k)
            o.scale = (1, 1, ln)
            o.location = p + d * ln * .5
        IC.scale = tuple(IC_ * (1 - .05 * g) for IC_ in S_)
        ey.put(look=(-.6 if u > .55 else 0, 0), wide=lerp(1.4, .85, g), brow=lerp(.9, .3, g), blink=lt - .9)
        for i, o in enumerate(BT):
            q = seg(u, .74 + .05 * i, .78 + .05 * i)
            o.scale = (max(.001, q * (1 + .4 * math.sin(PI * q))),) * 3
        for o, x, p in DR:
            f = (1.1 * t + p) % 1
            o.location = (.35 + x, 3.36, .95 + .4 * (1 - f * f) - .5) if g < .95 and u > .05 else (0, 0, -9)
        z.location = (-.88, 3.45, 0)
        s = math.sin(9 * t)
        q = ease(seg(u, .66, .76))
        zi(T, t, z, (lerp(.34, .62, q), -.24, lerp(1.12, 1.0, q), .2, .6), (-.30, -.26, 1.24, -.2 + .2 * s, .8), 1, yaw=.45, brows=.9, blink=lt - .8)
        FN.location, FN.rotation_euler = (-1.18, 3.15, 1.28), (0, -.1 + .30 * s, .2)
        dolly(u, (-.45, -.95, 1.35), (.15, -.75, 1.40), (-.10, 3.6, 1.05), (-.05, 3.6, 1.05), 27, (-.04, .05))
        return {}
    S_ = tuple(IC.scale)
    return anim


def s_twin(S, T):
    """Under the lamp in the lane two agents with collars up: Burghi and beside him the block in the same coat, the same hat, the same moustache; they turn heads to each other, away, whistle; both moustaches fall."""
    P.air("noir45", 1.2)
    hb(K.pbr("i_wet", (.050, .045, .034), .12, bump=1.6, bscale=8, coat=1., kind="voronoi"), None, (0, 6, -.05), (5, 9, .05), bevel=0)
    hb(BRICK(), None, (0, 5.4, 1.7), (4, .06, 2.), bevel=0)
    for x in (-1.6, 1.75):
        hb(glow("i_wnd", (1, .60, .20), 1.1), None, (x, 5.33, 2.0), (.28, .02, .36), bevel=0)
        hb(INK(), None, (x, 5.30, 2.0), (.018, .01, .36), bevel=0)
    K.tube("lmp", [(0.05, 4.7, 0), (.05, 4.7, 2.75), (.05, 4.4, 2.95)], .04, INK(), None)
    V.lathe("lmp", [(.17, -.10), (.12, .06), (0, .10)], INK(), None, n=30).location = (.05, 4.38, 2.92)
    ball(glow("i_blb", (1, .72, .34), 2.4), None, (.05, 4.38, 2.80), .08)
    l = K.light("SPOT", (.05, 4.2, 2.8), 420, (1, .74, .38), .2)
    l.data.spot_size = 1.4
    l.rotation_euler = (.28, 0, 0)
    b, ts = agent()
    CU = K.empty("cub", (.62, 3.05, 0))
    HD = K.empty("cuh", (0, 0, 1.12), CU)
    hb(WICE(), HD, (0, 0, .0), (.30, .24, .25), bevel=.05)
    ey = Eyes(HD, (0, -.265, .05), 1.1)
    cm = K.pbr("i_ct2", (.30, .175, .062), .85, bump=.6, bscale=20)
    V.lathe("cut", [(.40, .10), (.41, .12), (.33, .60), (.35, .84), (.20, .92), (0, .93)], cm, CU, n=50, sy=.8)
    for q in (-1, 1):
        hb(cm, CU, (q * .17, -.23, .95), (.15, .03, .14), (.35, 0, q * .35), .03)
        K.tube("cua", [(q * .34, 0, .78), (q * .44, -.10, .55), (q * .30, -.26, .42)], .075, cm, CU)
    for i in range(3):
        cyl(O.BRASS(), CU, (0, -.29 - .012 * i, .70 - .16 * i), .03, .02, (PI / 2, 0, 0))
    hat(HD, (0, .02, .24), 1.)
    t2 = Tash(HD)
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        a = ease(seg(u, .20, .30)) - ease(seg(u, .44, .52)) + ease(seg(u, .62, .70))
        k = ease(seg(u, .74, .80))
        bu(T, t, lt, b, -.52, 3.05, .75 * a - .15, look=(.7 * a, .1 * (1 - a) + .5 * (.46 < u < .62)), wide=lerp(.9, 1.3, k), brow=.5 + .5 * k, tilt=.04 * math.sin(3 * t), arms=(1.0, 1.0), blink=lt - 1.2)
        ts.put(t, min(1, seg(u, .78, .86)))
        HD.rotation_euler = (0, 0, -.75 * a + .15)
        ey.put(look=(-.7 * a, .1 * (1 - a) + .5 * (.46 < u < .62)), wide=lerp(.9, 1.3, k), blink=lt - 1.25, brow=.5 + .5 * k)
        t2.put(t, min(1, seg(u, .82, .90)))
        CU.rotation_euler = (0, .03 * math.sin(3 * t + 1), 0)
        dolly(u, (.55, -1.05, 1.15), (-.10, -.85, 1.40), (.05, 3.4, 1.15), (.05, 3.4, 1.12), 27, (.06, -.04))
        return {}
    return anim
