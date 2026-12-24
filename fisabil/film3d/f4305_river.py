"""FILM 43, scene 5: the river is questioned.

Lines: 0 B Mr River! where were you on the night of the theft? | 1 Z it is he who dug this canyon! | 2 B so he is the thief! I will catch him now! | 3 Z you catch a river?! with a butterfly net?! | 4 B he leaks! he laughs at me! | 5 Z but the river's age here is about six million years! | 6 B six?! and the pages were lost before five hundred million! | 7 Z when they were lost this river was not born yet! | 8 B innocent! he opened the book and stole nothing!"""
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
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "National Park Service"), (5, 5, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_chair)), dict(t0=w(1) - .3, f=live(s_dug)), dict(t0=w(2) - .3, f=live(s_catch)), dict(t0=w(3) - .3, f=live(s_net)),
            dict(t0=w(4) - .3, f=live(s_laugh)), dict(t0=w(5) - .3, f=live(s_cake)), dict(t0=w(6) - .3, f=live(s_rows)), dict(t0=w(7) - .3, f=live(s_cradle)),
            dict(t0=w(8) - .3, f=live(s_free))]


def _cell(k=1.):
    """The questioning room: bands of rock, one green lamp, a walnut table."""
    P.air("lib43", .55 * k)
    S0.flags((12, 11), 3.6)
    strata([(-7, -2), (-3.9, 1.6), (-3.4, 4.9), (0, 5.4), (3.4, 4.9), (3.9, 1.6), (7, -2)], 0, 5., 15, 25, .12, .25, rough=.06)
    hb(S0.WAL(0), None, (0, 2.55, .72), (1.0, .42, .035), bevel=.015)
    for x in (-.9, .9):
        for y in (2.22, 2.88):
            cyl(S0.WAL(0), None, (x, y, .35), .04, .70)


def _chair(par=None, loc=(0, 0, 0)):
    CH = K.empty("chr", loc, par)
    hb(S0.WAL(1), CH, (0, 0, .46), (.28, .27, .03), bevel=.01)
    for x in (-.25, .25):
        for y in (-.23, .23):
            cyl(S0.WAL(1), CH, (x, y, .23), .024, .46)
        cyl(S0.WAL(1), CH, (x, .24, .80), .024, .70)
    for j in range(3):
        hb(S0.WAL(2), CH, (0, .24, .68 + .18 * j), (.25, .012, .05), bevel=.01)
    return CH


def _butter(par=None, s=1.):
    """A butterfly net. The origin is in the hand; the handle points to +x."""
    E = K.empty("net", (0, 0, 0), par)
    E.scale = (s,) * 3
    cyl(S0.WAL(2), E, (.35, 0, 0), .016, 1.1, (0, PI / 2, 0))
    ring(O.BRASS(), E, (1.16, 0, 0), .27, .012)
    m = mat("s_nets", (.70, .62, .40), .9)
    for i in range(14):
        a = 2 * PI * i / 14
        K.tube("net", [(1.16 + .27 * math.cos(a), .27 * math.sin(a), 0), (1.16 + .22 * math.cos(a + .2), .22 * math.sin(a + .2), -.25), (1.16 + .10 * math.cos(a + .4), .10 * math.sin(a + .4), -.50), (1.16, 0, -.58)], .0035, m, E)
        K.tube("net", [(1.16 + .27 * math.cos(a), .27 * math.sin(a), 0), (1.16 + .22 * math.cos(a - .2), .22 * math.sin(a - .2), -.25), (1.16 + .10 * math.cos(a - .4), .10 * math.sin(a - .4), -.50), (1.16, 0, -.58)], .0035, m, E)
    for z_, r_ in ((-.12, .25), (-.25, .22), (-.38, .165)):
        ring(m, E, (1.16, 0, z_), r_, .0035)
    return E


def s_chair(S, T):
    """A dark room, a table, one lamp: on the chair sits a river, poured into a heap, with a moustache of foam and a guilty look; Burghi grabs the lamp and turns it into his face; the river drips."""
    _cell()
    _chair(None, (.35, 3.45, 0))
    r = River(.23)
    b = S0.burghi()
    LP = K.empty("lmp", (-.10, 2.45, 1.75))
    V.lathe("lmp", [(.03, .20), (.08, .17), (.13, .11), (.25, .02), (.275, 0), (.245, .012), (.06, .13)], S0.SHADE(), LP, n=50)
    ball(glow("s_blb", (1, .64, .24), 5.), LP, (0, 0, .035), .055)
    CB = K.tube("cbl", [(0, 0, 0)] * 6, .010, O.BRASS(), None)
    SP = K.light("SPOT", (0, 0, 0), 420, (1, .76, .42), .10, (0, 0, -1), angle=80, blend=.7)
    SP.visible_glossy = False
    keylight(.75, (0, 2.8, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .36))
        w = math.exp(-3.2 * max(0, lt - .36 * lt / max(u, 1e-6))) if u > .36 else 0
        LP.location = (lerp(-.10, -.22, k) + .06 * w * math.sin(14 * lt), 2.45 - .1 * k, lerp(1.95, 1.90, k))
        LP.rotation_euler = (lerp(0, .95, k), .10 * math.sin(1.4 * t) * (1 - k), lerp(0, .20, k))
        bpy.context.view_layer.update()
        SP.matrix_world = LP.matrix_world @ Matrix.Translation((0, 0, .02))
        A.pts(CB, [tuple(Vector((0, 2.6, 4.6)).lerp(LP.matrix_world @ Vector((0, 0, .2)), j / 5) + Vector((0, 0, -.15 * math.sin(PI * j / 5) * k))) for j in range(6)])
        dk = .10 * k
        r.put(t, [(1.15, 3.1, .05), (.80, 3.0, .10), (.15, 3.15, .30), (.55, 3.6, .56), (.35, 3.45, .85), (.36, 3.42 + dk, 1.20), (.36, 3.40 + dk, 1.62)], look=(-.5 + .9 * seg(u, .55, .7) - .9 * seg(u, .80, .9), .1), wide=lerp(.5, 1.25, k), brow=.9, yaw=-.12, blink=lt - .9)
        bu(T, t, lt, b, -1.02, 2.25, .72, look=(.5, .3), wide=.6, brow=-.9, tilt=.05, arms=(.6, lerp(1.0, 2.2, k)), blink=lt - 1.2)
        dolly(u, (1.5, -.35, 1.70), (.15, -.85, 1.40), (-.1, 3.2, 1.15), (-.15, 3.2, 1.15), 25, (-.06, .05))
        return {}
    return anim


def s_dug(S, T):
    """On the table a striped cake of a whole land: the river, small, lies down on it and saws; layer after layer he sinks in, crumbs spray to both sides, until a canyon stands there."""
    P.air("riv43", 1.)
    S0.flags((14, 12), 3.6)
    n = 12
    r_ = random.Random(6)
    z0, hs = .10, []
    PL = []
    z = z0
    for j in range(n):
        h = .115 + r_.uniform(-.025, .03)
        g = .20 + .060 * j
        m = SCHIST(j) if j < 3 else ROCK((6, 1, 4, 2, 0, 5, 3, 1, 7)[(j - 3) % 9])
        for q in (-1, 1):
            hb(m, None, (q * (g + 2.6) / 2, 3.5, z + h / 2), ((2.6 - g) / 2, 1.5, h / 2), bevel=.02)
        PL.append((hb(m, None, (0, 3.5, z + h / 2), (g + .02, 1.5, h / 2), bevel=.02), g, z, h))
        hs.append(z + h)
        z += h
    top = z
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    for i in range(120):
        x = r_.uniform(1.0, 2.55) * r_.choice((-1, 1))
        o = K.prim("cone", "pin", gr, None, loc=(x, r_.uniform(2.1, 4.9), top + .06), radius1=.045, radius2=.002, depth=.15, vertices=9)
        o.scale = (r_.uniform(.7, 1.3),) * 3
    r = River(.17)
    CR = [(ball(ROCK(i), None, (0, 0, -9), r_.uniform(.014, .038)), r_.random(), r_.uniform(-1, 1), r_.uniform(.6, 1.6), r_.uniform(1.6, 3.)) for i in range(70)]
    zd = S0.ziad()
    keylight(1.35, (0, 3, 1.1))

    def anim(t, lt, u):
        f = ease(seg(u, .08, .86)) * n * .97
        zr = top - (top - z0 - .12) * f / n
        for i, (o, g, zz, h) in enumerate(PL):
            k = seg(f, n - 1 - i, n - i)
            o.scale.z = h / 2 * max(.0001, 1 - k)
            o.location.z = zz + h / 2 * (1 - k) if k < .999 else -9
        a = .10 * math.sin(6 * t)
        r.put(t, [(-.10 + a, 5.2, zr + .05), (.10 - a, 4.4, zr + .05), (-.09 + a, 3.6, zr + .05), (.05, 2.8, zr + .06), (.0, 2.05, zr + .10), (.0, 1.72, zr + .30), (0, 1.65, zr + .56)], look=(.3 * math.sin(t), -.1), wide=.8, brow=.3, blink=lt - .9)
        for o, p, x, vx, vz in CR:
            g = (p + 1.1 * lt) % 1
            on = .06 < u < .88
            o.location = (.18 * x + vx * x * g, 1.95 + 1.5 * p, zr + .2 + vz * g - 3.2 * g * g) if on else (0, 0, -9)
        zd.location = (-1.9, 1.75, 0)
        zi(T, t, zd, (.52, -.24, 1.25, .5, .2), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.55, brows=.6, blink=lt - .8)
        dolly(u, (1.7, -1.6, 2.5), (.55, -1.9, 1.75), (0, 3.2, 1.15), (0, 3.2, .95), 25, (.08, -.06))
        return {}
    return anim


def s_catch(S, T):
    """The chase: along the reading room shoots the river, over the ladder, round the lamp; Burghi after him with a butterfly net, on one wheel, leaning like a racer; the net swishes, and misses."""
    S0.library(1.05)
    r = River(.20)
    b = S0.burghi()
    N_ = _butter(None, 1.05)
    ld = S0.Ladder(-1.3, 5.2, 2.7)
    del ld
    keylight(1.25, (0, 2.8, 1.2))

    def path(s):
        return (-5.5 + 1.0 * s, 3.4 + .55 * math.sin(.9 * s), .75 + .55 * math.sin(1.35 * s + .6))

    def anim(t, lt, u):
        s = lerp(3.2, 9.4, u)
        r.put(t, [path(s - 3.4 + .48 * j) for j in range(8)], look=(-.9, .1), wide=1.1, brow=.7, yaw=.55, blink=lt - 1.1, nod=.05)
        x = lerp(-3.6, 1.5, u)
        hop = abs(math.sin(5 * lt))
        bu(T, t, lt, b, x, 2.65, .75, z=.10 * hop, look=(.6, .3), wide=1., brow=-.8, tilt=.22, arms=(1.0, 2.0 + .5 * math.sin(5 * lt)), blink=lt - 1.2)
        sw = math.sin(5 * lt)
        N_.location = (x + .32, 2.45, 1.02 + .10 * hop)
        N_.rotation_euler = (.2, -.55 - .55 * sw, .30)
        dolly(u, (-1.4, -1.0, 1.25), (1.0, -1.25, 1.45), (-1.2, 3.1, 1.05), (.9, 3.1, 1.05), 24, (-.08, .08))
        return {}
    return anim


def s_net(S, T):
    """He has him! The net comes down over the river's head... and the river pours through the holes, as twenty thin streams, and stands up again on the other side, with raised brows."""
    _cell(1.5)
    r = River(.21)
    b, z = S0.burghi(), S0.ziad()
    N_ = _butter(None, 1.35)
    m = S0.WATER()
    ST = [(K.tube("jet", [(0, 0, 0)] * 6, .017, m, None, [1.2, 1, .9, .8, .7, .5]), 2 * PI * i / 20, .7 + .3 * ((i * 7) % 5) / 5) for i in range(20)]
    PD = K.mesh("pdl", [(math.cos(a) * q, math.sin(a) * q, .012 * (1 - q)) for q in np.linspace(0, 1, 8) for a in np.linspace(0, 2 * PI, 40)], OK.grid(40, 8), m, None)
    keylight(1.1, (0, 2.8, 1.1))

    def anim(t, lt, u):
        d = ease(seg(u, .10, .22))
        p = ease(seg(u, .26, .46))
        up = ease(seg(u, .46, .68))
        hx, hy, hz = .55, 1.75, 1.72
        if u < .46:
            h = lerp(1.45, .12, p)
            r.put(t, [(.95, 1.9, .06), (.62, 1.65, .10), (.40, 1.85, .25 * (1 - p) + .05), (hx, hy, .45 * h), (hx, hy, .75 * h), (hx, hy, h)], look=(-.3, .6), wide=1.2, brow=.9, blink=9)
        else:
            h = lerp(.12, 1.40, up)
            x = -.35
            r.put(t, [(.9, 1.7, .05), (.5, 1.5, .06), (.0, 1.75, .06), (x, 1.7, .40 * h), (x + .03, 1.72, .72 * h), (x, 1.7, h)], look=(.8 - 1.2 * seg(u, .8, .9), .1), wide=.6, brow=.9 * seg(u, .7, .8) - .1, blink=lt - .9, yaw=.1)
        N_.location = (hx - .95 - .35 * (1 - d) - .15 * up, hy + .15, lerp(2.25, 1.30, d) + .15 * up)
        N_.rotation_euler = (0, lerp(-.8, .0, d) + .05 * math.sin(9 * t) * d, 0)
        for o, a, k in ST:
            f = seg(u, .24, .30) * (1 - seg(u, .46, .54))
            c, s = math.cos(a), math.sin(a)
            cx, cz = hx + .30, 1.20
            q = [(cx + (.20 + .42 * k * v) * c, hy + .15 + (.20 + .42 * k * v) * s, max(.02, cz - .1 + .5 * k * v - 1.75 * v * v)) for v in np.linspace(0, 1, 6)]
            A.pts(o, q if f > .5 else [(0, 0, -9)] * 6)
        PD.location = (lerp(.6, .1, up), 1.8, .012)
        k = lerp(.001, 1., seg(u, .28, .46)) * (1 - .45 * up)
        PD.scale = (.85 * k, .55 * k, 1)
        z.location = (-1.35, 2.85, 0)
        zi(T, t, z, (.28, -.30, 1.22 + .15 * up, .3, .3), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.35, brows=.8, tilt=.05, blink=lt - .8)
        bu(T, t, lt, b, .55 - .95 + .10, 2.45, .35, look=(.6 - 1.0 * up, .1 - .5 * p), wide=lerp(.6, 1.3, p), brow=lerp(-.6, 1., p), tilt=.05, arms=(1.9 - .5 * d, 2.1 - .6 * d), blink=lt - 1.)
        dolly(u, (1.5, -1.15, 1.6), (-.35, -1.35, 1.30), (.1, 2.2, 1.0), (-.1, 2.2, .95), 25, (.05, -.05))
        return {}
    return anim


def s_laugh(S, T):
    """The river winds round Burghi like a rope round a mast, tickles him under the arm, looks over his shoulder and laughs till the foam flies; Burghi wrings out his own arm."""
    S0.library(1.0)
    r = River(.13)
    b = S0.burghi()
    rr = random.Random(3)
    fo = mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16)
    FO = [(ball(fo, None, (0, 0, -9), rr.uniform(.012, .034)), rr.random(), rr.uniform(0, 2 * PI), rr.uniform(.4, 1.1)) for _ in range(40)]
    keylight(1.25, (0, 2.4, 1.1))

    def anim(t, lt, u):
        g = ease(seg(u, .02, .42))
        w = .03 * math.sin(13 * t)
        p = []
        n = 15
        for j in range(n):
            f = j / (n - 1)
            a = -1.0 + 4.1 * PI * f * g + .5 * t * (1 - g)
            R_ = lerp(.60, .46, f) + (1 - g) * .9 * f
            p.append((R_ * math.sin(a), 2.55 - R_ * math.cos(a), lerp(.07, 1.42 * g + .2, f) + w * f))
        hx = p[-1]
        p += [(lerp(hx[0], .62, g), lerp(hx[1], 2.35, g), hx[2] + .20), (lerp(hx[0], .66, g), lerp(hx[1], 2.25, g), hx[2] + .42 + 1.5 * w)]
        ha = abs(math.sin(6.5 * lt))
        r.put(t, p, look=(-.7, -.2), wide=.35 + .3 * ha, brow=.8, yaw=-.35, head=1.35, nod=-.15 * ha, blink=9)
        for o, q, a, v in FO:
            f = (q + 1.3 * lt) % 1
            o.location = (.66 + v * f * math.cos(a), 2.1 + .3 * f * math.sin(a), 1.75 + .5 * f + .3 * v * math.sin(a) * f - 1.4 * f * f) if u > .40 else (0, 0, -9)
        bu(T, t, lt, b, .02 * math.sin(22 * t), 2.55, .12 * math.sin(3 * t), look=(.8 * g, .5), wide=1.3, brow=1.0, tilt=.10 * math.sin(6 * t), nod=.05, arms=(2.2 + .3 * math.sin(11 * t), 2.2 - .3 * math.sin(11 * t)), blink=lt - 1.)
        dolly(u, (-1.1, -.55, 1.05), (.75, -.75, 1.45), (.05, 2.6, 1.05), (.15, 2.6, 1.15), 27, (-.07, .06))
        return {}
    return anim


def s_cake(S, T):
    """The river's birthday: a cake of rock layers with six candles; at every candle Ziad raises a finger; the river, a paper hat on the wave, takes a deep breath, blows, and puts everything under water."""
    S0.library(1.0)
    hb(S0.WAL(0), None, (0, 2.45, .70), (1.6, .62, .04), bevel=.02)
    hb(ROCK(3), None, (0, 2.55, .34), (1.45, .48, .32), bevel=.03)
    for j, (w, h) in enumerate(((.46, .10), (.44, .07), (.45, .09), (.42, .06), (.43, .08))):
        zz = .74 + (0, .10, .17, .26, .32)[j]
        cyl(ROCK((3, 1, 0, 5, 2)[j]), None, (.10, 2.40, zz + h / 2), w, h, n=60)
    CD = []
    for i in range(6):
        a = PI + PI * (i + .5) / 6
        x, y = .10 + .32 * math.cos(a), 2.42 + .22 * math.sin(a) - .02
        cyl(S0.CREAM() if i % 2 else K.pbr("s_grc", (.035, .20, .11), .4), None, (x, y, 1.23), .020, .18, n=16)
        CD.append((ball(glow("s_flm", (1, .55, .14), 7.), None, (x, y, 1.35), (.017, .017, .038)), x, y))
    LL = K.light("POINT", (.1, 2.2, 1.45), 9, (1, .62, .25), .12)
    LL.visible_glossy = False
    r = River(.20)
    HT = K.prim("cone", "hat", K.pbr("s_yel", (.62, .36, .045), .5), r.H, loc=(0, .02, .42), radius1=.13, radius2=.004, depth=.30, vertices=40)
    ball(S0.TOM(), HT, (0, 0, .16), .035)
    z = S0.ziad()
    rr = random.Random(3)
    m = S0.WATER()
    DR = [(ball(m, None, (0, 0, -9), rr.uniform(.012, .036)), rr.random(), rr.uniform(-1, 1), rr.uniform(-1, 1)) for _ in range(90)]
    keylight(1.1, (0, 2.4, 1.2))

    def anim(t, lt, u):
        br = ease(seg(u, .62, .74)) * (1 - seg(u, .76, .79))
        bl = seg(u, .77, .80)
        r.put(t, [(1.8, 3.3, .06), (1.5, 3.1, .10), (1.25, 3.05, .45), (1.12 + .10 * br, 2.95, .95), (1.02 + .16 * br - .12 * bl, 2.85, 1.35 + .06 * br), (.95 + .20 * br - .18 * bl, 2.75, 1.72 + .08 * br - .08 * bl)], look=(-.7, -.4), wide=lerp(.8, 1.3, br), brow=.5, yaw=-.45, head=1.15 + .35 * br - .2 * bl, blink=lt - .9)
        for i, (o, x, y) in enumerate(CD):
            f = (u < .79) * (.9 + .1 * math.sin(17 * t + 2 * i))
            o.scale = (.017 * max(f, .001), .017 * max(f, .001), .038 * max(f, .001))
            o.location = (x - .006 * math.sin(9 * t + i), y, 1.35)
        LL.data.energy = 9 * (u < .79) + .01
        for o, q, a, c in DR:
            g = (q + 2.0 * lt) % 1
            o.location = (.80 - 1.6 * g, 2.62 - .45 * g + .22 * a * g, 1.52 - .15 * g + .20 * c * g - .5 * g * g) if u > .78 else (0, 0, -9)
        n = 6 * seg(u, .10, .58)
        z.location = (-1.02, 3.05, 0)
        zi(T, t, z, (.30, -.32, 1.32 + .05 * abs(math.sin(PI * n)), .3, .6), (-.22, -.32, 1.18, -.1, .4), 1, yaw=.35 * (1 - bl), brows=.7 + .3 * bl, tilt=-.10 * bl, blink=lt - .8)
        dolly(u, (-.85, -.35, 1.75), (.55, -.35, 1.55), (.05, 2.7, 1.25), (.10, 2.7, 1.25), 26, (-.06, .05))
        return {}
    return anim


def s_rows(S, T):
    """Next to the little cake with its six flames lies the other cake: it is as long as an avenue: five hundred candles in five rows, up to the horizon; Burghi rolls along it with a match and is out of breath."""
    P.air("lib43", .8)
    S0.flags((22, 60), 28)
    for q in (-1, 1):
        strata([(q * 4.6 + .3 * math.sin(.4 * y), y) for y in np.arange(-3, 62, 3.)], 0, 6., 14, 31 + q, .2, .5, side=-q, step=.6)
    zz = 0
    for j, h in enumerate((.12, .08, .11, .07, .10)):
        hb(ROCK((3, 1, 0, 5, 2)[j]), None, (.75, 29.6, zz + h / 2), (.80 - .012 * j, 27.4, h / 2), bevel=.03)
        zz += h
    V_, F_, VF, FF = [], [], [], []
    c8 = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * PI, 9)[:-1]]
    for i in range(100):
        for j in range(5):
            x, y = .75 + .28 * (j - 2), 2.55 + .54 * i + .10 * (j % 2)
            b0 = len(V_)
            V_ += [(x + .026 * a, y + .026 * c, zz + h_) for h_ in (0, .22) for a, c in c8]
            F_ += [(b0 + k, b0 + (k + 1) % 8, b0 + 8 + (k + 1) % 8, b0 + 8 + k) for k in range(8)] + [tuple(range(b0 + 8, b0 + 16))]
            b0 = len(VF)
            VF += [(x + .022 * a * w, y + .022 * c * w, zz + .24 + h_) for h_, w in ((0, .5), (.03, 1.), (.09, .12)) for a, c in c8]
            FF += [(b0 + 8 * q + k, b0 + 8 * q + (k + 1) % 8, b0 + 8 * q + 8 + (k + 1) % 8, b0 + 8 * q + 8 + k) for q in (0, 1) for k in range(8)]
    K.mesh("cnd", V_, F_, S0.CREAM(), None)
    K.mesh("flm", VF, FF, glow("s_flm", (1, .55, .14), 7.), None)
    for y in (4, 9, 17, 30):
        q = K.light("AREA", (.75, y, 1.5), 60 * (1 + y / 8), (1, .62, .25), 2., (.75, y, 0))
        q.visible_glossy = False
    TB = (-1.15, 2.75)
    cyl(S0.WAL(0), None, (TB[0], TB[1], .30), .34, .60, n=40)
    for j in range(3):
        cyl(ROCK((3, 1, 0)[j]), None, (TB[0], TB[1], .64 + .07 * j), .24, .07, n=40)
    for i in range(6):
        a = 2 * PI * i / 6
        cyl(S0.CREAM(), None, (TB[0] + .15 * math.cos(a), TB[1] + .15 * math.sin(a), .90), .014, .14, n=12)
        ball(glow("s_flm", (1, .55, .14), 7.), None, (TB[0] + .15 * math.cos(a), TB[1] + .15 * math.sin(a), 1.00), (.013, .013, .028))
    b = S0.burghi()
    r = River(.13)
    MT = K.empty("mch", (0, 0, 0))
    cyl(S0.WAL(2), MT, (0, 0, .12), .010, .26)
    ball(glow("s_flm", (1, .55, .14), 7.), MT, (0, 0, .28), (.022, .022, .045))
    keylight(1.1, (0, 3, 1.1))

    def anim(t, lt, u):
        r.put(t, [(-2.2, 3.4, .05), (-1.9, 3.2, .08), (-1.75, 3.0, .35), (-1.72, 2.95, .75), (-1.68, 2.9, 1.10), (-1.62, 2.85, 1.38)], look=(.8, .1), wide=1., brow=.9, yaw=.35, blink=lt - .9)
        x, y = -.42, lerp(2.4, 4.3, ease(seg(u, .3, .95)))
        bu(T, t, lt, b, x, y, lerp(.45, 1.5, seg(u, .25, .4)), look=(.5, .1), wide=1.2, brow=1., tilt=.05, arms=(1.0, 1.9), blink=lt - 1.)
        MT.location = (x + .42, y - .22, .92)
        MT.rotation_euler = (0, .4, 0)
        dolly(u, (-1.15, .15, 1.25), (-.35, .05, 2.35), (-.3, 4.5, .85), (.45, 9, .65), 23, (-.05, .06))
        return {}
    return anim


def s_cradle(S, T):
    """A cradle of walnut under the stars, and it is empty; Ziad rocks it. A cloud with a sleepy face comes, one single drop falls into it... and opens two eyes."""
    P.air("lib43", .85)
    S0.flags((16, 12), 3.6)
    strata([(-9, 1), (-4.5, 5.2), (0, 6.2), (4.5, 5.2), (9, 1)], 0, 2.4, 9, 41, .2, .6)
    rr = random.Random(4)
    for _ in range(80):
        ball(glow("s_str", (1, .86, .56), 3.), None, (rr.uniform(-34, 34), 60, rr.uniform(8, 40)), rr.uniform(.05, .14))
    C = K.empty("crd", (.35, 2.6, 0))
    n, k = 24, 12
    K.mesh("crd", [(.62 * math.cos(a) * (1 + .22 * f), .36 * math.sin(a) * (1 + .22 * f), .22 + .42 * f + (.18 * max(0, math.cos(a)) ** 2 * f)) for f in np.linspace(0, 1, k) for a in np.linspace(0, 2 * PI, n)], OK.grid(n, k), S0.WAL(1), C).modifiers.new("s", "SOLIDIFY").thickness = .03
    hb(S0.CREAM(), C, (0, 0, .40), (.42, .22, .07), bevel=.06)
    hb(K.pbr("s_grc", (.035, .20, .11), .6), C, (-.12, 0, .48), (.30, .23, .035), bevel=.03)
    for q in (-1, 1):
        K.tube("crd", [(q * .42, .36 * math.sin(a), .36 - .36 * math.cos(a) + .012) for a in np.linspace(-1.1, 1.1, 14)], .028, S0.WAL(0), C)
    CL = K.empty("cld", (0, 0, 0))
    cm = frost.PUFF(.55)
    for i in range(16):
        a = 2 * PI * i / 16
        ball(cm, CL, (.42 * math.cos(a) * rr.uniform(.6, 1.1), .22 * math.sin(a), .12 * math.sin(2.4 * i)), rr.uniform(.17, .28))
    ball(cm, CL, (0, -.05, .05), (.42, .30, .27))
    CE = S0.Eyes(CL, (0, -.36, .04), 1.1, gap=.13, brow=S0.INK())
    DP = K.empty("drp", (0, 0, 0))
    V.lathe("drp", [(0, -.10), (.055, -.085), (.085, -.03), (.075, .03), (.035, .10), (0, .17)], S0.WATER(), DP, n=30)
    DE = S0.Eyes(DP, (0, -.080, -.01), .42, gap=.085)
    z = S0.ziad()
    keylight(1.1, (0, 2.6, 1.0))

    def anim(t, lt, u):
        rk = .16 * math.sin(2.4 * t)
        C.rotation_euler = (rk, 0, 0)
        cx = lerp(2.9, .55, ease(seg(u, .10, .50)))
        CL.location = (cx, 2.8, 1.75 + .05 * math.sin(1.6 * t))
        CE.put((-.2, -.8), .25, lt - .7, .4)
        f = seg(u, .58, .68)
        zz = lerp(1.50, .60, f * f)
        w = ease(seg(u, .68, .74))
        DP.location = (.55, 2.55, zz + .05 * abs(math.sin(9 * lt)) * w)
        s = 1.0 * ease(seg(u, .46, .58)) + .75 * w
        DP.scale = (s, s, s * (1 + .3 * (0 < f < 1))) if s > .01 else (.0001,) * 3
        DE.put((-.4, .5), 1.1 * w, lt - 1.3, .8)
        z.location = (-.72, 2.75, 0)
        zi(T, t, z, (.42, -.28, .98 + .05 * math.sin(2.4 * t), .2, .1), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.55, pitch=.22, brows=.6, blink=lt - .8)
        dolly(u, (-1.2, -.35, 1.45), (.75, -.15, 1.35), (.1, 2.8, 1.05), (.25, 2.7, .95), 27, (-.05, .05))
        return {}
    return anim


def s_free(S, T):
    """The handcuffs fall through his wrists of water and splash; the river bows, runs under the heavy cover of the great book, and lifts it: he opened it, and the pages shine; Burghi stamps his forehead."""
    S0.library(1.1)
    BK = S0.Book((.35, 2.7, .60), 1.0)
    hb(ROCK(3), None, (.35, 2.75, .28), (1.35, .80, .27), bevel=.04)
    r = River(.17)
    b = S0.burghi()
    HC = K.empty("hcf", (0, 0, 0))
    for q in (-1, 1):
        ring(O.BRASS(), HC, (q * .13, 0, 0), .10, .017, (PI / 2, 0, 0))
    for i in range(3):
        ring(O.BRASS(), HC, (-.035 + .035 * i, 0, 0), .022, .006, (PI / 2 * (i % 2), 0, 0))
    L_ = K.light("AREA", (.35, 2.6, .92), 1, (1, .70, .30), .8, (.35, 2.3, 3))
    L_.visible_glossy = False
    keylight(1.2, (0, 2.6, 1.1))

    def anim(t, lt, u):
        f = seg(u, .04, .16)
        HC.location = (-.95, 1.85, lerp(1.0, .03, f * f))
        HC.rotation_euler = (1.4 * f, .6 * f, .3)
        op = ease(seg(u, .40, .70))
        BK.set(op, op)
        L_.data.energy = 60 * op + .01
        g = ease(seg(u, .20, .40))
        q0 = [(-1.9, 2.4, .05), (-1.5, 2.1, .08), (-1.2, 2.05, .35), (-1.05, 2.0, .72), (-.98, 1.98, 1.05), (-.95, 1.95, 1.35)]
        q1 = [(-2.0, 2.3, .05), (-1.5, 2.0, .10), (-1.0, 1.95, .45), (-.55, 2.1, .95), (-.35, 2.2, 1.25 + .15 * op), (-.42 - .25 * op, 2.1, 1.60 + .12 * op)]
        r.put(t, [l3(a, c, g) for a, c in zip(q0, q1)], look=(.6 * g, .1), wide=.8, brow=.6, yaw=.3 * g, nod=.35 * math.sin(PI * seg(u, .16, .28)), blink=lt - .9)
        bu(T, t, lt, b, 1.85, 2.45, -.55, look=(-.5, -.1), wide=.9 + .3 * op, brow=.8, tilt=.05 * math.sin(3 * t), arms=(1.9, 1.2 + .6 * op), blink=lt - 1.)
        dolly(u, (-1.4, -.65, 1.35), (.5, -.75, 1.95), (-.2, 2.6, .95), (.15, 2.6, .95), 25, (-.06, .05))
        return {}
    return anim
