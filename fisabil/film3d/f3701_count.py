"""FILM 37, scene 1: the ground is counting.

Lines: 0 B Ziad! something under my street is counting! | 1 Z listen well... what does it say? | 2 B fifteen... sixteen... | 3 Z seventeen! Burghi, the time has come! | 4 B the time for what?! | 5 Z under your feet is a band... millions strong! | 6 B millions?! and since when do they live here? | 7 Z for seventeen years! | 8 B and never paid the rent once?! | 9 Z they are cicadas. and tonight they all come out together!"""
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
SOURCES = [(5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hum)), dict(t0=w(1) - .3, f=live(s_listen)), dict(t0=w(2) - .3, f=live(s_ear)), dict(t0=w(3) - .3, f=live(s_seventeen)),
            dict(t0=w(4) - .3, f=live(s_what)), dict(t0=w(5) - .3, f=live(s_feet)), dict(t0=w(6) - .3, f=live(s_millions)), dict(t0=w(7) - .3, f=live(s_years)),
            dict(t0=w(8) - .3, f=live(s_rent)), dict(t0=w(9) - .3, f=live(s_tonight))]


HOLES = [(-1.9, 2.0, .060), (-1.2, 3.1, .070), (-.55, 1.35, .055), (.25, 3.6, .075), (.62, 1.05, .058), (1.35, 2.75, .070), (1.95, 1.60, .060), (-2.6, 3.9, .070), (2.7, 3.7, .075), (-.1, 4.7, .070), (-1.6, 5.1, .070), (1.5, 4.9, .070)]


def pulse(t, a=1.1):
    """The count of the ground: a soft beat a little over once a second."""
    x = (t * a) % 1
    return math.exp(-5 * x) * min(1, 14 * x)


def s_hum(S, T):
    """A quiet street at dusk. The camera glides low over the grass; in the lawn small holes glow and breathe, again, again: like lamps that count. Burghi rolls out of the dark in his golden jacket and stops dead."""
    es = R.street(1., "eve37", HOLES, 1, 34000)
    key(.7, (.2, 2.4, .8))
    b = R.burghi()
    LP = [K.light("POINT", (x, y - .05, .16), 1., (1, .62, .22), .04) for x, y, _ in HOLES[:7]]

    def anim(t, lt, u):
        p = pulse(t)
        es(.8 + 5.5 * p)
        for q in LP:
            q.data.energy = .4 + 5 * p
        k = ease(seg(u, .20, .62))
        bu(T, t, lt, b, lerp(3.0, .48, k), lerp(3.4, 2.45, k), lerp(-1.1, -.10, k), z=.02 + .02 * abs(math.sin(8 * t)) * (k < 1), look=(-.3, -.7), wide=1.0 + .4 * k, brow=.8, tilt=.10 * math.sin(2 * t), arms=(.5 + .8 * k, .5 + .8 * k), blink=lt - 2.)
        dolly(ease(u), (-1.5, -.95, .32), (-.10, -1.05, .95), (-.9, 3.4, .55), (.10, 3.0, .92), 20, (.05, -.03))
        return {}
    return anim


def s_listen(S, T):
    """Listen: Ziad kneels low, a hand at his ear, a finger on his lips; the light of the holes comes and goes on his face."""
    es = R.street(1., "eve37", HOLES, 2, 26000)
    key(.6, (0, 2.2, .7))
    z = R.ziad((-.10, 2.35, -.34), .10)
    lp = K.light("POINT", (.30, 1.55, .20), 1., (1, .60, .20), .05)

    def anim(t, lt, u):
        p = pulse(t)
        es(.8 + 5.5 * p)
        lp.data.energy = 2 + 16 * p
        zi(T, t, z, (.44, -.06, 1.54, 1.3, .1), (-.10, -.36, 1.40, .1, .1), ease(seg(u, .05, .25)), yaw=.18, pitch=.14, tilt=.16, brows=.6, blink=lt - 1.2)
        dolly(u, (.75, -.35, .55), (.30, -.10, .72), (-.10, 2.3, .98), (-.05, 2.3, 1.02), 27, (-.05, .04))
        return {}
    return anim


def s_ear(S, T):
    """Fifteen... sixteen: Burghi lies on the lawn, one ear in the grass; with every count the holes flare and he is lifted a little."""
    es = R.street(1., "eve37", HOLES, 3, 30000, h=(.05, .10))
    key(.7, (0, 1.9, .5))
    b = R.burghi()
    lp = K.light("POINT", (-.55, 1.25, .16), 1., (1, .60, .20), .05)
    N = [U.number(x, .34, glow("n_num", (1, .52, .08), 1.25), None, (0, 0, -9)) for x in ("15", "16")]

    def anim(t, lt, u):
        h = [T.w(2) + .75, T.we(2) - .35]
        p = max(math.exp(-4 * (t - q)) * min(1, 12 * (t - q)) if t > q else 0 for q in h)
        es(.8 + 7 * p)
        lp.data.energy = 2 + 22 * p
        for i, (o, q) in enumerate(zip(N, h)):
            v = seg(t, q - .10, q + 1.3)
            o.location = (-.80 + .75 * i, 1.55, .16 + .62 * ease(v)) if 0 < v < 1 else (0, 0, -9)
            o.scale = (.7 + .5 * v,) * 3
        bu(T, t, lt, b, .85, 2.05, -.05, z=.24 + .06 * p, look=(-.8, -.4 + .6 * p), wide=.8 + .8 * p, brow=.8, tilt=.05, arms=(.8, 1.1), blink=lt - .8)
        b.rotation_euler = (0, -1.28 + .05 * p, 0)
        dolly(u, (.15, -.95, .42), (-.05, -.70, .60), (-.02, 2.0, .42), (-.05, 2.0, .45), 24, (.05, -.05))
        return {}
    return anim


def s_seventeen(S, T):
    """Seventeen! all holes blaze at once, the light shoots up out of the ground in thin beams; Ziad throws both arms up."""
    es = R.street(1., "eve37", HOLES, 4, 26000, es=2.)
    key(.7, (0, 2.4, .9))
    z = R.ziad((.0, 2.65, 0), .0)
    BM = [R.beam((x, y, 2.6), (x, y, .02), .10 + r, (1, .66, .26), .02) for x, y, r in HOLES]
    o = U.number("17", .85, glow("n_num", (1, .52, .08), 1.25), None, (1.35, 2.9, .72))

    def anim(t, lt, u):
        k = ease(seg(t, T.w(3) + .1, T.w(3) + .5))
        es(1 + 8 * k)
        for i, q in enumerate(BM):
            q.scale.z = .02 + k * (.65 + .35 * math.sin(5 * t + i))
            q.location.z = 1.31 * q.scale.z
        o.scale = (.01 + .99 * k * (1 + .06 * math.sin(6 * t)),) * 3
        zi(T, t, z, (.56, -.18, 1.0 + .72 * k, .2, .1), (-.56, -.18, 1.0 + .72 * k, .2, .1), 1, yaw=.10 * math.sin(2 * t), pitch=-.06, brows=.9, blink=lt - 1.6)
        dolly(u, (-.7, -.55, .65), (-.15, -1.15, 1.05), (.15, 2.7, 1.05), (.25, 2.7, 1.12), 21, (-.06, .05))
        return {}
    return anim


def s_what(S, T):
    """The time for what? Burghi's face very near, his gold bow tie crooked; he turns round himself, looks under his own wheel."""
    es = R.street(1., "eve37", HOLES, 5, 18000)
    key(1.0, (0, 1.9, .9))
    b = R.burghi()

    def anim(t, lt, u):
        es(1.4 + 3 * pulse(t))
        q = seg(u, .55, .9)
        bu(T, t, lt, b, 0, 2.0, .10 - .4 * q, z=.02, look=(.3 * math.sin(4 * t), .1 - .9 * q), wide=1.4, brow=1.0 * (1 - q) - .3 * q, nod=.35 * q, tilt=.15 * math.sin(3 * t), arms=(1.3, 1.3), blink=9)
        dolly(u, (.45, .30, .16), (.10, .55, .22), (0, 2.0, .98), (0, 2.0, .92), 22, (.10, -.08))
        return {}
    return anim


def s_feet(S, T):
    """Under your feet is a band: the picture cuts through the ground: above, the lawn with Ziad's shoes and Burghi's wheel; below, hundreds of small red and pale eyes in the dark earth, who play on roots."""
    P.air("eve37", 1.)
    n, m = 330, 150
    a, z_ = np.meshgrid(np.linspace(-5, 5, n), np.linspace(-3.4, 0, m))
    em = mat("n_soi9", (.135, .066, .030), .95, bump=1., bscale=22, col2=(.21, .110, .050), cscale=3.2)
    K.mesh("cut", np.stack([a, 2.0 - .16 * CO.noise(a * .9, z_ * .9, 4), z_], -1).reshape(-1, 3), OK.grid(n, m), em)
    K.mesh("top", [(-9, 1.95, 0), (9, 1.95, 0), (9, 30, 0), (-9, 30, 0)], [(0, 1, 2, 3)], mat("n_erd", (.050, .070, .022), .95, bump=.7, bscale=24))
    R.grass(16000, (-5, 5), (1.95, 5.5), (.05, .12), 3)
    R.home((-3.4, 8.4, 0), 1.05, .12, 0, 1.)
    R.home((3.2, 9.2, 0), 1., -.05, 1, 1.)
    R.fence(-9, 9, 7.2)
    key(.8, (0, 2.4, .8))
    K.light("AREA", (-1.8, -1.2, -.6), 70, (1, .72, .40), 1.2, (0, 2, -1.3)).visible_glossy = False
    b, z = R.burghi(), R.ziad((-.72, 2.55, 0), .35)
    for i in range(5):
        x = -2.4 + 1.2 * i
        R.root([(x, 1.85, .0), (x + .15, 1.78, -.6), (x - .10, 1.80, -1.3), (x + .1 * (i % 2), 1.82, -2.1)], .045, i, 9)
    q = random.Random(4)
    Z_ = []
    for i in range(34):
        s = q.uniform(.26, .36)
        o = Zeez("nymph", s, detail=0) if i < 9 else None
        Z_.append((o, (-2.5 + .62 * i, 1.52, -.55 - .62 * (i % 3) - .15), q.random()))
    CR = R.crowd("nymph", 70, lambda i, r: ((r.uniform(-3.6, 3.6), 1.72, r.uniform(-2.7, -.35)), (-1.0, 0, r.uniform(-.5, .5))), s=(.10, .20), seed=6)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        for i, (o, p, r) in enumerate(Z_[:9]):
            o.pose(t + r, p, .3 * math.sin(i), stand=1., wide=1.2, look=(0, .3), arms=((.02, -.05, .20 + .10 * math.sin(9 * t + i)), (-.02, -.05, .20 - .10 * math.sin(9 * t + i))), blink=lt - .5 - 2 * r, tilt=.12 * math.sin(4 * t + i))
        for o, l, r in CR:
            o.location.z = l.z + .02 * math.sin(6 * t + 6 * r)
        bu(T, t, lt, b, .75, 2.6, -.2, z=.02, look=(-.2, -.9), wide=1.3, brow=.8, nod=.25, arms=(1.2, 1.2), blink=lt - 2.)
        zi(T, t, z, (.42, -.40, 1.0, .5, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.25, pitch=.16, brows=.8, blink=lt - 1.)
        dolly(k, (0, -1.6, 1.0), (.10, -1.9, -.55), (0, 2.6, .95), (.05, 2.2, -.50), 22, (.03, -.04))
        return {}
    return anim


def s_millions(S, T):
    """Millions?! Burghi on tiptoe... he does not dare to put his wheel down; he counts on his claws, gives up."""
    es = R.street(1., "eve37", HOLES, 7, 26000)
    key(.9, (0, 2.2, .8))
    b = R.burghi()
    for x, y, _ in HOLES[:9]:
        K.light("POINT", (x, y - .05, .20), 3.5, (1, .62, .22), .04)

    def anim(t, lt, u):
        es(1.4 + 3 * pulse(t))
        j = abs(math.sin(4.2 * t))
        bu(T, t, lt, b, .15 + .35 * math.sin(2.1 * t), 2.3, .2 * math.sin(2.1 * t), z=.03 + .16 * j, look=(.5 * math.sin(5 * t), -.6), wide=1.4, brow=1., tilt=.12 * math.sin(4.2 * t), arms=(1.7 + .3 * j, 1.7 + .3 * j), blink=9)
        dolly(u, (-.75, -.35, 3.1), (.55, .10, 3.5), (.10, 2.45, .30), (.10, 2.55, .30), 22, (.10, -.10))
        return {}
    return anim


def s_years(S, T):
    """For seventeen years: Ziad in the lawn; behind him the house changes in the lamp of memory: seventeen lamps on the fence light one after another."""
    es = R.street(.9, "eve37", HOLES, 8, 26000, trees=False)
    key(.8, (-.4, 2.4, 1.))
    z = R.ziad((-.95, 2.6, 0), .20)
    Q = [glow("n_yr%d" % i, (1, .68, .24), .05) for i in range(17)]
    for i in range(17):
        x = -1.9 + .24 * i
        ball(Q[i], None, (x, 5.0 - .02 * abs(i - 8), 1.15 + .012 * (i - 8) ** 2 * .4), (.065, .065, .080))
        cyl(R.IRON(), None, (x, 5.0 - .02 * abs(i - 8), 1.24 + .012 * (i - 8) ** 2 * .4), .025, .04)
    K.tube("wir", [(-1.9 + .24 * i, 5.0, 1.27 + .012 * (i - 8) ** 2 * .4) for i in range(17)], .008, R.IRON(), None)

    def anim(t, lt, u):
        es(1.4 + 3 * pulse(t))
        for i, m in enumerate(Q):
            OK.ES(m, .05 + 6 * ease(seg(u, .08 + .035 * i, .12 + .035 * i)))
        zi(T, t, z, (.58, -.18, 1.38, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.35, brows=.7, blink=lt - 1.2)
        dolly(u, (-.35, -1.05, 1.15), (.20, -1.15, 1.28), (-.10, 3.2, 1.12), (.05, 3.2, 1.15), 22, (-.04, .04))
        return {}
    return anim


def s_rent(S, T):
    """And never paid the rent? he unrolls a bill, longer, longer, over the lawn and straight into a hole: something down there pulls it in."""
    es = R.street(1., "eve37", HOLES, 9, 26000)
    key(.9, (0, 2.2, .8))
    b = R.burghi()
    pp = K.pbr("n_ppr", (.88, .78, .54), .8)
    N = 60
    o = K.mesh("bil", np.zeros((N * 2, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N - 1)], pp)
    o.modifiers.new("t", "SOLIDIFY").thickness = .004
    B0, H0 = np.array([.36, 1.92, .86]), np.array([-.55, 1.35, -.02])
    ln = [box(mat("n_lin", (.06, .05, .03), .9), None, (0, 0, -9), (.10, .004, .010), bevel=0) for _ in range(12)]

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        es(1.4 + 3 * pulse(t))
        q = np.linspace(0, 1, N) * max(.05, k)
        x = B0[None] * (1 - q[:, None]) + H0[None] * q[:, None]
        x[:, 2] = np.maximum(.86 - 1.9 * q + 1.0 * q ** 2 + .05 * np.sin(12 * q - 7 * t) * (1 - q), -.03) * (q < 1.01)
        x[:, 1] -= .30 * np.sin(PI * q)
        v = np.stack([x + [-.02, .0, 0] + np.array([-.10, .06, 0]), x + np.array([.10, -.06, 0])], 1)
        A.put(o, v.reshape(-1, 3))
        for i, c in enumerate(ln):
            j = int((.06 + .075 * i + .10 * (t % 1) * (k >= 1) * 0) * N)
            c.location = Vector(x[min(N - 2, j)]) + Vector((0, -.012, .012))
            d = x[min(N - 1, j + 1)] - x[j]
            c.rotation_euler = (math.atan2(d[2], abs(d[1]) + abs(d[0])), 0, -.55)
        bu(T, t, lt, b, .55, 2.35, -.25, z=.02, look=(-.5, -.6 + .3 * k), wide=1.1, brow=-.9, tilt=.06 * math.sin(5 * t), arms=(1.45, 1.0), shake=.4, blink=lt - 1.1)
        dolly(u, (.55, -.85, 1.0), (-.20, -.90, .95), (.15, 2.1, .62), (.02, 2.0, .60), 23, (-.05, .05))
        return {}
    return anim


def s_tonight(S, T):
    """Cicadas, and tonight they all come out: the camera sinks to a hole; two big eyes rise in the honey light, turn from cream to red; behind, Ziad and Burghi small in the dusk."""
    es = R.street(1., "eve37", [(0, 1.0, .30)] + [(x, y + 1.2, r) for x, y, r in HOLES], 10, 30000, y=(.2, 9))
    key(.8, (0, 2.6, .8))
    b, z = R.burghi(), R.ziad((-.95, 3.4, 0), .2)
    q = Zeez("nymph", .55)
    K.light("POINT", (0, .85, .10), 7, (1, .62, .22), .06)
    K.light("AREA", (.4, -.7, .9), 9, (1, .82, .52), .5, (0, 1, .15)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .22, .55))
        es(2.)
        q.pose(t, (0, 1.12, -.62 + .60 * k), 0, stand=.55, wide=lerp(.4, 1.3, k), look=(.6 * math.sin(1.6 * t) * k, .3), arms=((-.02, -.05, .26 * k), (.02, -.05, .26 * k)), red=ease(seg(u, .55, .75)), blink=(lt - 1.7) * (u > .3))
        bu(T, t, lt, b, .85, 3.3, -.15, z=.02, look=(-.4, -.8), wide=1.3, brow=.8, arms=(1.4, 1.4), blink=9)
        zi(T, t, z, (.52, -.30, 1.25, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, 0, .2)), yaw=.20, pitch=.12, brows=.8, blink=lt - 1.4)
        dolly(ease(u), (.35, -1.10, 1.05), (.12, -.62, .42), (-.05, 3.0, .95), (0, 1.6, .38), 22, (.04, -.03))
        return {}
    return anim
