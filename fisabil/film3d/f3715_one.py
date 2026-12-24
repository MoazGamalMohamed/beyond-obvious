"""FILM 37, scene 15: one.

Lines: 0 Z their mother left hundreds of eggs here | 1 B they fall like rain! how small they are! | 2 Z they dig the soil... and vanish for seventeen years | 3 B and they will never meet Zuzu? | 4 Z never. but they will sing his song! | 5 B sh... listen. under the grass... one! | 6 Z the count has begun again. we meet in 2038! | 7 B I've booked the first row! and I have the grandmother's chair! | 8 Z follow us. in the next film a little boxer on the sea floor... its punch breaks glass! | 9 B I won't go into the ring with it!"""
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
SOURCES = [(0, 0, "UConn"), (2, 2, "UConn"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_eggs)), dict(t0=w(1) - .3, f=live(s_rain)), dict(t0=w(2) - .3, f=live(s_dig)), dict(t0=w(3) - .3, f=live(s_never)),
            dict(t0=w(4) - .3, f=live(s_song)), dict(t0=w(5) - .3, f=live(s_one)), dict(t0=w(6) - .3, f=live(s_again)), dict(t0=w(7) - .3, f=live(s_booked)),
            dict(t0=w(8) - .3, f=live(s_boxer)), dict(t0=w(9) - .3, f=live(s_ring))]


class Baby:
    """A child just out of the egg: ivory, two dark dots of eyes, six thread legs."""

    def __init__(self, s=.12):
        E = self.E = K.empty("bby", (0, 0, 0))
        E.scale = (s,) * 3
        m = mat("n_bb", (.94, .82, .56), .4, coat=.6, emit=(1, .78, .42), es=.12)
        ball(m, E, (0, .10, .22), (.17, .30, .16))
        ball(m, E, (0, -.22, .26), (.20, .18, .18))
        for q in (-1, 1):
            ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), E, (q * .095, -.365, .29), (.045, .03, .055))
            ball(mat("n_glt", (1, .97, .88), .2, emit=(1, .97, .88), es=.7), E, (q * .095 + .015, -.394, .31), (.014, .008, .016))
            K.tube("bba", [(q * .07, -.34, .40), (q * .13, -.42, .54)], .012, m, E)
            for j in range(3):
                y = -.20 + .17 * j
                K.tube("bbl", [(q * .12, y, .18), (q * .30, y - .04, .20), (q * .36, y - .06, .0)], .022, m, E, [1.3, .9, .4])

    def pose(self, t, loc, rot=(0, 0, 0)):
        self.E.location, self.E.rotation_euler = loc, rot


def meadow(k=1., seed=1, look="sum37", n=26000, oakx=2.6):
    P.air(look, k)
    R.lawn(look, k, (), seed, n)
    if oakx is not None:
        R.oak((oakx, 5.4, 0), 6.2, .46, seed + 2, 1.15, 3000)
    R.home((-4.8, 9.8, 0), 1.0, .2, 1, 0 if look == "sum37" else .8)
    R.home((5.8, 10.6, 0), 1.0, -.2, 0, 0 if look == "sum37" else .8)
    key(.7, (0, 2.1, .9))


def s_eggs(S, T):
    """Their mother left hundreds of eggs here: along a sunlit twig as long as the picture, slit after slit opens and a tiny ivory face looks out of each, one after the other."""
    P.air("sum37", 1.)
    R.leaves([(-3.0, 6.0, 2.2, 1.3), (-.6, 7.0, 2.9, 1.4), (2.0, 6.6, 2.4, 1.3), (4.0, 5.6, 1.2, 1.2), (-4.4, 5.6, .8, 1.2)], 1700, .34, 4, (.070, .20, .035), (.28, .42, .055))
    key(.8, (0, 2.0, 1.2))
    bk = R.bark()
    K.tube("twg", [(-3.6, 2.6, .55), (-1.6, 2.15, .92), (.4, 2.05, 1.05), (2.2, 2.2, 1.18), (3.8, 2.6, 1.55)], .22, bk, None, [1.2, 1.1, 1., .9, .8])
    R.leaves([(1.9, 2.1, 1.62, .16), (-1.9, 2.15, 1.28, .14), (3.0, 2.4, 1.1, .2)], 34, .34, 11, (.070, .20, .035), (.28, .42, .055), 0, .3)
    dk = mat("n_slt", (.050, .022, .010), .95)
    Q = []
    for i in range(9):
        x = -.55 + .25 * i
        z0 = 1.02 + .055 * x
        ball(dk, None, (x, 1.86, z0 + .02), (.085, .035, .055), (0, -.3, 0))
        Q.append((Baby(.20), x, z0))
    z = R.ziad((-1.15, 1.95, -.25), .5)

    def anim(t, lt, u):
        for i, (b, x, z0) in enumerate(Q):
            k = ease(seg(u, .10 + .08 * i, .20 + .08 * i))
            b.pose(t, (x, lerp(2.02, 1.83, k), z0 - .03 + .008 * math.sin(4 * t + i)), (.10 * math.sin(3 * t + i), 0, .4 * math.sin(1.5 * t + 2 * i)))
        zi(T, t, z, (.56, -.18, 1.28, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .04, .2)), yaw=.40, pitch=.06, brows=.8, blink=lt - 1.7)
        dolly(u, (.15, -.55, 1.25), (.55, -.35, 1.18), (-.10, 2.0, 1.05), (.30, 2.0, 1.05), 25, (-.04, .04))
        return {}
    return anim


def s_rain(S, T):
    """They fall like rain: hundreds of ivory sparks sink slowly from the crown, each turning; Burghi catches one in his open claw, squints at it; it waves."""
    meadow(1., 101)
    B_ = [Baby(.055 + .035 * (i % 3) / 2) for i in range(90)]
    r = np.random.default_rng(3).random((90, 5))
    b = R.burghi()
    me = Baby(.17)

    def anim(t, lt, u):
        for i, o in enumerate(B_):
            f = (r[i, 0] + (.16 + .08 * r[i, 1]) * t) % 1
            o.pose(t, (-2.6 + 5.2 * r[i, 2] + .10 * math.sin(3 * t + 9 * r[i, 3]), 1.0 + 3.4 * r[i, 3], 3.4 * (1 - f)), (2 * math.sin(t + 5 * r[i, 4]), 3 * r[i, 1] * t, 6 * r[i, 4]))
        k = ease(seg(u, .10, .40))
        me.pose(t, (-.02, 1.60, lerp(2.4, .86, k) + .01 * math.sin(5 * t)), (0, .2 * math.sin(6 * t), .2))
        bu(T, t, lt, b, -.45, 2.05, .25, z=.02, look=(.5, .9 - 1.4 * k), wide=1.3, brow=.9, nod=.10 * k - .10, tilt=.08, arms=(1.8 - .4 * k, 1.55), blink=lt - 1.5)
        dolly(u, (.50, -1.05, .95), (.05, -.65, 1.10), (-.08, 2.2, 1.05), (-.05, 2.2, 1.0), 23, (.04, -.05))
        return {}
    return anim


def s_dig(S, T):
    """They dig and vanish: low in the grass between blades as tall as trees: twenty children in a row at tiny holes; each gives a nod, jumps in, pulls a grain of soil over itself like a lid."""
    P.air("gol37", 1.)
    K.mesh("gnd", [(-9, -2, 0), (9, -2, 0), (9, 40, 0), (-9, 40, 0)], [(0, 1, 2, 3)], mat("n_mud", (.13, .062, .026), .95, bump=1., bscale=6, col2=(.22, .11, .045), cscale=2.5))
    r = random.Random(8)
    R.grass(520, (-4.5, 4.5), (3.4, 9.0), (1.6, 3.2), 5, w=.075)
    R.grass(26, (-3.4, -1.7), (1.2, 2.6), (1.2, 2.2), 6, w=.075)
    R.grass(22, (1.9, 3.4), (1.2, 2.6), (1.2, 2.2), 7, w=.075)
    for _ in range(60):
        ball(mat("n_gr%d" % r.randint(0, 2), ((.20, .10, .045), (.15, .075, .03), (.27, .16, .07))[r.randint(0, 2)], .95, bump=.8, bscale=12), None, (r.uniform(-3, 3), r.uniform(1.0, 4), .02), (r.uniform(.03, .08),) * 3)
    key(.9, (0, 2.2, .5))
    Q = []
    for i in range(11):
        x, y = -1.55 + .56 * (i % 6) + .28 * (i // 6), 2.05 + .75 * (i // 6)
        cyl(mat("n_blk", (.008, .006, .004), 1.), None, (x, y, .004), .15, .008, bevel=0)
        ring(mat("n_mud2", (.19, .092, .038), .95, bump=1., bscale=10), None, (x, y, .02), .17, .045)
        ld = ball(mat("n_gr2", (.27, .16, .07), .95, bump=.8, bscale=12), None, (x + .30, y, .07), (.15, .15, .075))
        Q.append((Baby(.62), ld, x, y))
    z = None

    def anim(t, lt, u):
        for i, (b, ld, x, y) in enumerate(Q):
            a = .12 + .062 * ((i * 5) % 11)
            k = seg(u, a, a + .12)
            c = ease(seg(u, a + .12, a + .20))
            b.pose(t, (x, y + .42 * (1 - k), .02 + .55 * math.sin(PI * min(1, k * 1.25)) * (k < .8) - .75 * seg(k, .6, 1.)), (.9 * seg(k, .4, .8), 0, .12 * math.sin(6 * t + i) * (k <= 0)))
            ld.location = (lerp(x + .30, x, c), y, .07 + .16 * math.sin(PI * c))
        dolly(u, (.70, -.75, .85), (-.05, -.65, 1.05), (.10, 2.4, .38), (-.05, 2.4, .38), 23, (.05, -.05))
        return {}
    return anim


def s_never(S, T):
    """And they will never meet Zuzu? Burghi holds the little bow tie in his claw above one of the tiny holes; a child looks up at it; then down it goes."""
    meadow(1., 103, "gol37", oakx=-3.0)
    b = R.burghi()
    SF = mat("n_bow2", (.86, .42, .035), .5, coat=.5)
    E = K.empty("bwt", (0, 0, 0))
    for s in (-1, 1):
        ball(SF, E, (s * .075, 0, 0), (.075, .032, .050), (0, s * .3, 0))
    ball(SF, E, (0, -.01, 0), (.028,) * 3)
    ml = ball(mat("n_mud2", (.19, .092, .038), .95, bump=1., bscale=10), None, (.55, 1.75, .0), (.34, .28, .12))
    cyl(mat("n_blk", (.008, .006, .004), 1.), None, (.55, 1.72, .115), .10, .03, bevel=0)
    c = Baby(.34)

    def anim(t, lt, u):
        k = ease(seg(u, .60, .85))
        E.location, E.rotation_euler = (.10, 1.55, .72 + .012 * math.sin(2 * t)), (0, .10 * math.sin(2 * t), .2)
        c.pose(t, (.55, 1.72, .11 - .22 * k), (-.35, .06 * math.sin(3 * t), .5))
        bu(T, t, lt, b, -.42, 2.05, .40, z=.0, look=(.6, -.6), wide=.7, brow=.9, nod=.14, tilt=.08, arms=(.9, 1.3), blink=lt - 1.3)
        dolly(u, (.50, -.80, .95), (.15, -.40, .95), (.05, 2.0, .70), (.08, 2.0, .66), 24, (.04, -.04))
        return {}
    return anim


def s_song(S, T):
    """But they will sing his song: Ziad draws with his hand a bow in the air: out of golden notes the shape of Zuzu forms above the grass, sings one bar and breaks up into sparks that sink into the holes."""
    meadow(.62, 104, "nit37", 20000, oakx=3.3)
    z = R.ziad((-1.0, 2.15, 0), .40)
    n = 900
    q = np.random.default_rng(6).random((n, 4))
    D = W.Dots(n, (1, .60, .16), .75, "sng")
    # Zuzu in sparks: head, two eyes, chest, belly, two wings (screen plane x, z)
    pt = np.zeros((n, 3))
    for i in range(n):
        a, s, k = 2 * PI * q[i, 0], math.sqrt(q[i, 1]), i % 20
        if k < 3:
            p = (.20 * math.cos(a), .66 + .12 * math.sin(a))
        elif k < 7:
            p = ((-1) ** k * .20 + .10 * math.cos(a), .74 + .10 * math.sin(a))
        elif k < 10:
            p = (.20 * s * math.cos(a), .42 + .18 * s * math.sin(a))
        elif k < 14:
            h = round(q[i, 1] * 6) / 6
            p = (.17 * math.cos(a) * math.sqrt(max(.05, 1 - (h * 1.0) ** 2)), .20 - .62 * h + .03 * math.sin(a))
        else:
            g = -1 if k % 2 else 1
            f = q[i, 1]
            w = .34 * math.sin(PI * f ** .7)
            e = 1 if q[i, 2] > .35 else q[i, 3]
            p = (g * (.14 + .80 * f), .46 - .55 * f + (w * e if q[i, 0] > .5 else -w * e * .4))
        pt[i] = (p[0], 0, p[1])
    C0 = np.array([.72, 2.55, 1.05])

    def anim(t, lt, u):
        k, o = ease(seg(u, .12, .45)), ease(seg(u, .74, 1.))
        fl = 1 + .10 * math.sin(9 * t)
        p = pt.copy()
        w = np.arange(n) % 20 >= 14
        p[w, 0] *= fl
        a = 2 * PI * q[:, 2] + 1.2 * t
        far = np.column_stack([-1.2 + 3.6 * q[:, 0], 1.6 + 2.2 * q[:, 3], .1 + .5 * q[:, 1]])
        d = np.clip((k * 1.5 - .5 * q[:, 3]), 0, 1)[:, None]
        x = far * (1 - d) + (C0 + p + .012 * np.column_stack([np.cos(a), 0 * a, np.sin(a)])) * d
        e = np.clip(o * 1.4 - .4 * q[:, 2], 0, 1)
        x[:, 2] = x[:, 2] * (1 - e) + .03 * e
        x[:, 0] += .5 * (q[:, 0] - .5) * e
        D.set(x, .0085 + .003 * np.sin(6 * t + 9 * q[:, 0]))
        zi(T, t, z, (.52, -.26, 1.05 + .55 * ease(seg(u, .08, .35)) - .35 * o, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .03, .12)), yaw=.35, pitch=-.06, brows=.8, blink=lt - 1.8)
        dolly(u, (-.40, -1.15, 1.20), (.20, -.95, 1.30), (.0, 2.4, 1.15), (.10, 2.4, 1.15), 23, (-.04, .04))
        return {}
    return anim


def s_one(S, T):
    """Sh. Listen. Under the grass... One! Burghi lies with the ear cup of the headphones on the grass; the camera goes through the lawn into the dark: a tiny child at a root hair with a tiny lamp makes the first mark on a big empty wall: tock."""
    P.air("nit37", .85)
    R.lawn("nit37", .85, (), 105, 18000, x=(-6, 6), y=(2.5, 9), mud=False)
    R.home((-4.6, 9.4, 0), 1.0, .2, 0, 1.)
    R.home((4.8, 9.6, 0), 1.0, -.2, 1, 1.)
    n, m = 150, 70
    x, z = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-4.2, .02, m))
    y = 2.5 + .10 * CO.noise(x * 3 + 9, z * 3 + 9, 5) + .05 * CO.noise(x * 9 + 3, z * 9 + 5, 6)
    K.mesh("cut", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(n, m), mat("n_ct", (.12, .058, .024), .95, bump=1., bscale=10, col2=(.21, .11, .046), cscale=3))
    R.root([(.9, 2.45, .0), (.75, 2.36, -.8), (.42, 2.30, -1.6), (.50, 2.32, -2.4)], .07, 44)
    K.light("POINT", (-.05, 1.75, -1.35), 13, (1, .66, .30), .06)
    K.light("AREA", (0, .2, -1.4), 26, (1, .80, .54), 1.0, (0, 2.5, -1.8)).visible_glossy = False
    key(.95, (0, 2.0, .6))
    c = Baby(.62)
    mk = box(glow("n_mk", (1, .60, .18), 1.5), None, (-.52, 2.33, -1.45), (.040, .05, .32), bevel=.01)
    b = R.burghi()

    def anim(t, lt, u):
        h = ease(seg(u, .05, .22))
        bu(T, t, lt, b, -.45, 2.1, .1, z=.02 - .10 * h, look=(.2, -.8), wide=.9, brow=.5, nod=.20 * h, tilt=.55 * h, arms=(1.0, 1.75), blink=.08 if .24 < u < .30 else 9)
        k = ease(seg(u, .32, .66))
        w = T.w(6) - .3 - (T.w(6) - T.w(5)) * .20
        g = seg(t, w, w + .12)
        mk.scale.z = .16 * g + .0001
        c.pose(t, (-.18 + .02 * math.sin(3 * t), 2.02 - .03 * g, -1.72), (-.10 - .15 * math.sin(PI * seg(t, w - .3, w + .2)), 0, .75 - .3 * seg(t, w + .3, w + .6)))
        cam((lerp(.35, -.02, k), lerp(-1.0, -.30, k), lerp(.95, -1.35, k)), (lerp(-.12, -.12, k), 2.3, lerp(.72, -1.55, k)), lerp(23, 26, k), roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_again(S, T):
    """The count has begun again; we meet in 2038: four seasons pass over the same tree in one breath: green, amber, bare, green; in the lawn big numbers of flowers... of lanterns: 2038 light up."""
    P.air("gol37", 1.)
    R.lawn("gol37", 1., (), 106, 26000)
    R.home((-5.4, 9.8, 0), 1.0, .2, 2, .8)
    R.home((5.4, 10.2, 0), 1.0, -.2, 1, .8)
    CR = []
    R.oak((0.4, 5.6, 0), 6.0, .48, 61, .01, 20)
    for i, (c, g) in enumerate((((.070, .20, .035), (.26, .40, .055)), ((.42, .17, .020), (.68, .36, .045)), ((.080, .24, .035), (.34, .50, .065)))):
        CR.append(R.leaves([(-.9, 5.4, 4.4, 1.35), (1.5, 5.5, 4.5, 1.4), (.35, 5.4, 5.3, 1.35), (-1.7, 5.6, 3.7, 1.0), (2.4, 5.7, 3.8, 1.0)], 2100, .22, 70 + i, c, g))
    C_ = np.array([.35, 5.4, 4.5])
    V0 = [np.array([v.co for v in o.data.vertices]).reshape(-1, 6, 3) for o in CR]
    rn = [np.random.default_rng(i).random((len(v), 3)) for i, v in enumerate(V0)]
    m = glow("n_38", (1, .62, .20), 1.6)
    Z_ = []
    for i, d in enumerate("2038"):
        E = K.empty("num", (-1.35 + .92 * i, 3.05, .55))
        U.number(d, .92, m, E, (0, 0, 0))
        Z_.append(E)
    K.light("POINT", (0, 2.2, .7), 30, (1, .70, .32), .5)
    z = R.ziad((-1.95, 2.35, 0), .45)
    key(.8, (0, 2.2, 1.))

    def anim(t, lt, u):
        s = [1 - ease(seg(u, .10, .20)), ease(seg(u, .12, .24)), ease(seg(u, .46, .60))]
        f = seg(u, .28, .50)                                                        # the amber leaves fall
        for i, (o, v, r) in enumerate(zip(CR, V0, rn)):
            g = v[:, :1] + (v - v[:, :1]) * max(.0001, s[i])
            if i == 1 and f > 0:
                e = np.clip(f * 2.2 - 1.2 * r[:, 0], 0, 1)[:, None, None]
                d = np.zeros_like(g)
                d[..., 0] = (.5 * np.sin(6 * e[..., 0] + 9 * r[:, 1:2]))
                g = g + d * e
                g[..., 2] = g[..., 2] * (1 - e[..., 0]) + (.05 + .02 * r[:, 2:3]) * e[..., 0]
            A.put(o, g.reshape(-1, 3))
        for i, E in enumerate(Z_):
            k = seg(u, .56 + .06 * i, .66 + .06 * i)
            E.location.z = lerp(-.9, .50, ease(k)) + .12 * math.sin(PI * k)
            E.rotation_euler = (0, .05 * math.sin(2 * t + i), 0)
        zi(T, t, z, (.55, -.25, 1.20, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.35, brows=.8, blink=lt - 1.9)
        dolly(ease(u), (.45, -1.85, 1.55), (-.05, -1.95, 1.35), (.05, 3.6, 1.85), (-.15, 3.4, 1.55), 20, (.03, -.03))
        return {}
    return anim


def s_booked(S, T):
    """First row, with the grandmother's chair: Burghi has put the rocking chair alone in the middle of the empty meadow, sits in it with a blanket, popcorn... a cup, and a ticket on a string around the neck; crickets; he looks at his watch."""
    meadow(1., 107, "eve37", oakx=-3.2)
    b = R.burghi()
    w = O.WOOD(1)
    E = K.empty("rkr", (.0, 2.35, 0))
    for q in (-1, 1):
        K.tube("rkr", [(q * .34, -.62, .14), (q * .34, -.25, .03), (q * .34, .15, .025), (q * .34, .55, .10), (q * .34, .75, .19)], .028, w, E)
        for y, z in ((-.30, .60), (.30, 1.62)):
            K.tube("rkl", [(q * .34, y, .04), (q * (.34 + .02 * (z > 1)), y + .16 * (z > 1), z)], .026, w, E)
        K.tube("rka", [(q * .36, -.36, .62), (q * .37, .0, .64), (q * .35, .36, .62)], .032, w, E)
    box(w, E, (0, 0, .20), (.72, .66, .05), bevel=.015)
    for i in range(5):
        box(w, E, (-.24 + .12 * i, .42, 1.02), (.055, .025, 1.05), (-.15, 0, 0), .008)
    box(w, E, (0, .50, 1.60), (.76, .045, .13), (-.15, 0, 0), .02)
    sg = R.sheet_("s37_first.png", .62, .36, None, (1.15, 2.15, .62), (0, .06, -.15))
    for x in (.95, 1.35):
        cyl(w, None, (x, 2.20, .24), .016, .5, bevel=.002)
    BB = [Baby(.16) for _ in range(5)]

    def anim(t, lt, u):
        r = .07 * math.sin(2.2 * t)
        E.rotation_euler = (r, 0, .12)
        bu(T, t, lt, b, .0, 2.28 - .3 * r, .12, z=.16, look=(-.3 + .6 * seg(u, .5, .6), -.1 + .4 * seg(u, .6, .7)), wide=.9 + .3 * seg(u, .6, .7), brow=.7, tilt=.06 * math.sin(2.2 * t), arms=(1.4, 1.4 + .3 * seg(u, .4, .5)), blink=.08 if .74 < u < .80 else lt - 1.4)
        for i, o in enumerate(BB):
            o.pose(t, (-1.1 + .14 * i + .10 * lt, 1.55 + .06 * (i % 2), .05 + .03 * abs(math.sin(7 * t + i))), (0, .1 * math.sin(7 * t + i), 1.3))
        dolly(u, (.45, -.95, 1.0), (.05, -1.75, 1.30), (.05, 2.2, .85), (.08, 2.6, .98), 22, (.04, -.04))
        return {}
    return anim


def s_boxer(S, T):
    """Next film: a little boxer on the sea floor whose punch breaks glass: under green water, a glass jar; behind sand a shape with two folded clubs and two stalk eyes; a wink... a flash of bubbles: the pane cracks into a star."""
    P.air("nit37", .5)
    bpy.context.scene.world.color = (.01, .05, .05)
    n, m = 120, 60
    x, y = np.meshgrid(np.linspace(-6, 6, n), np.linspace(.4, 9, m))
    K.mesh("snd", np.stack([x, y, .10 * CO.noise(x * 1.5 + 9, y * 1.5 + 9, 4) + .03 * np.sin(9 * y + 2 * x)], -1).reshape(-1, 3), OK.grid(n, m), mat("n_snd", (.42, .33, .17), .95, bump=.6, bscale=40))
    bg = box(glow("n_sea", (.015, .16, .15), .55), None, (0, 9, 2.5), (20, .05, 9), bevel=0)
    r = random.Random(4)
    for i in range(16):
        xx = r.choice((-1, 1)) * r.uniform(1.6, 4.6)
        yy = r.uniform(3.6, 7)
        h = r.uniform(.5, 1.5)
        c = ((.55, .22, .04), (.12, .30, .16), (.60, .42, .08), (.36, .10, .035))[i % 4]
        for j in range(5):
            a = r.uniform(0, 2 * PI)
            K.tube("crl", [(xx, yy, 0), (xx + .15 * math.cos(a), yy + .15 * math.sin(a), h * .5), (xx + .34 * math.cos(a), yy + .3 * math.sin(a), h * r.uniform(.8, 1.1))], .07, mat("n_cr%d" % (i % 4), c, .7, bump=.8, bscale=20), None, [1.3, 1., .7])
    for i, X in enumerate((-1.6, .6, 2.4)):
        R.beam((X + 1.4, 5.0, 5.0), (X - .4, 3.8, 0), .6, (.40, 1, .72), .045)
    K.light("AREA", (.6, 1.6, 4.0), 210, (.62, 1, .80), 2.0, (0, 3, .5)).visible_glossy = False
    K.light("AREA", (-2.2, .2, 1.6), 50, (1, .74, .42), .8, (0, 2.8, .8)).visible_glossy = False
    key(.7, (0, 2.6, .8))
    # the boxer: seen as a dark outline with bright eyes
    E = K.empty("bxr", (.95, 4.1, .05))
    dk = mat("n_bxd", (.030, .12, .070), .35, coat=.8, bump=.2, bscale=10, col2=(.10, .19, .045), cscale=3)
    og = mat("n_bxo", (.78, .26, .03), .35, coat=.8)
    for i in range(6):
        ball(dk, E, (0, .20 * i, .38 + .10 * math.sin(.9 * i) - .03 * i), (.25 - .012 * i, .16, .22 - .012 * i))
    ball(dk, E, (0, -.10, .62), (.22, .17, .28))
    ey = []
    for s in (-1, 1):
        K.tube("bxs", [(s * .07, -.16, .82), (s * .13, -.22, 1.02)], .026, og, E)
        e = K.empty("bxe", (s * .15, -.24, 1.10), E)
        ball(mat("n_bxw", (.90, .80, .50), .15, coat=1., emit=(1, .78, .40), es=.25), e, (0, 0, 0), (.095, .080, .110))
        box(O.INK(), e, (0, -.076, 0), (.13, .012, .022), bevel=.004)
        K.tube("bxa", [(s * .05, -.22, .84), (s * .18, -.42, 1.02), (s * .46, -.45, 1.18)], .010, og, E)
        ey.append(e)
    CL = [K.empty("clb", (s * .24, -.24, .55), E) for s in (-1, 1)]
    for c_ in CL:
        ball(og, c_, (0, -.06, .10), (.060, .085, .17), (.4, 0, 0))
        ball(mat("n_bxr", (.62, .075, .015), .3, coat=1.), c_, (0, -.15, -.03), (.105, .115, .105))
    gl = K.empty("pan", (.55, 2.95, 1.02))
    fr = R.GOLD()
    for a, b_, w_, h_ in ((0, .74, 1.62, .07), (0, -.74, 1.62, .07), (.78, 0, .07, 1.5), (-.78, 0, .07, 1.5)):
        box(fr, gl, (a, 0, b_), (w_, .08, h_), bevel=.012)
    box(K.pbr("n_pgl", (.70, 1, .85), .25, alpha=.05), gl, (0, 0, 0), (1.5, .02, 1.42), bevel=0)
    ck = K.empty("crk", (.18, -.02, -.16), gl)
    cm = glow("n_crk", (.86, 1, .90), .9)
    q = random.Random(9)
    for i in range(13):
        a = 2 * PI * i / 13 + q.uniform(-.15, .15)
        L = q.uniform(.35, .75)
        P_ = [(0, 0, 0)]
        for j in range(1, 5):
            aa = a + q.uniform(-.16, .16)
            P_.append((max(-.90, min(.54, L * j / 4 * math.cos(aa))), 0, max(-.52, min(.82, L * j / 4 * math.sin(aa)))))
        K.tube("crk", P_, .006, cm, ck, [1.6, 1, .8, .5, .2])
    for k_ in (.12, .24):
        K.tube("crk", [(k_ * (1 + .15 * math.sin(5 * a)) * math.cos(a), 0, k_ * (1 + .15 * math.sin(5 * a)) * math.sin(a)) for a in np.linspace(0, 2 * PI, 14)], .004, cm, ck)
    fsh = ball(glow("n_fsh", (1, .86, .52), 3), None, (0, 0, -9), (1, 1, 1))
    BU = W.Dots(140, (.60, 1, .84), .35, "bub")
    rr = np.random.default_rng(2).random((140, 4))
    z = R.ziad((-1.15, 2.45, 0), .40)

    def anim(t, lt, u):
        p = .74
        k = seg(u, p, p + .012)
        rec = ease(seg(u, p + .03, p + .14))
        E.location.x = lerp(1.7, .80, ease(seg(u, .20, .50)))
        E.location.z = .05 + .015 * math.sin(2 * t)
        for s, e in zip((-1, 1), ey):
            e.rotation_euler = (.2 * math.sin(1.3 * t + s), .6 * math.sin(1.1 * t + 2 * s), .4 * math.sin(.9 * t + s))
        CL[0].location = Vector((-.24, -.24 - .72 * k * (1 - rec), .55 + .20 * k * (1 - rec)))
        CL[1].location.y = -.24 - .03 * math.sin(3 * t)
        ck.scale = (max(.0001, seg(u, p + .010, p + .030)),) * 3
        gl.rotation_euler = (0, .02 * math.sin(50 * t) * (1 - seg(u, p, p + .12)) * (u > p), 0)
        f = seg(u, p, p + .035)
        fsh.location = (.70, 3.05, .85) if 0 < f < 1 else (0, 0, -9)
        fsh.scale = (.05 + .16 * f,) * 3
        g = (rr[:, 0] + .35 * t) % 1
        w = np.where(rr[:, 3] < .35, 1, np.clip((u - p) * 12, 0, 1))
        BU.set(np.column_stack([.7 + (rr[:, 1] - .5) * (3.8 * (rr[:, 3] < .35) + .8), 3.2 + rr[:, 2] * 1.4, .1 + 2.8 * g]), (.008 + .014 * rr[:, 2]) * w + .0001)
        zi(T, t, z, (.52, -.25, 1.15, .6, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.38, brows=.8, lean=-.07 * ease(seg(u, p, p + .05)), blink=lt - 1.8)
        dolly(u, (-.40, -1.05, 1.10), (.20, -.75, 1.15), (.0, 2.8, .98), (.12, 2.8, .98), 23, (-.05, .05))
        return {}
    return anim


def s_ring(S, T):
    """I won't go into the ring with it: Burghi on the porch street in huge boxing gloves, mouth guard, knees shaking; his own glove hits the bell beside him: ding; he runs out of the picture, the bell swings, the evening goes on."""
    meadow(1., 109, "eve37", oakx=3.2)
    b = R.burghi()
    gm = mat("n_glv", (.62, .075, .015), .35, coat=.9)
    GV = [K.empty("glv", (0, 0, 0)) for _ in range(2)]
    for i, g in enumerate(GV):
        ball(gm, g, (0, 0, 0), (.17, .17, .18))
        ball(gm, g, ((.13 if i else -.13), -.05, .04), (.06, .08, .09))
        cyl(R.CREAM(), g, (0, .02, -.17), .105, .09, bevel=.02)
    box(O.WOOD(1), None, (1.05, 2.25, .62), (.09, .09, 1.25), bevel=.01)
    BL = K.empty("bel", (1.05, 2.12, 1.32))
    V.lathe("bel", [(.0, .0), (.05, -.01), (.12, -.07), (.17, -.18), (.20, -.22), (.18, -.22), (.11, -.08), (0, -.02)], R.GOLD(), BL, n=50)
    ball(R.IRON(), BL, (0, 0, -.20), (.035,) * 3)
    for (x0, y0) in ((-1.9, 2.0), (1.9, 2.0), (-1.9, 3.7), (1.9, 3.7)):
        cyl(O.WOOD(1), None, (x0, y0, .45), .045, .9, bevel=.01)
        ball(R.GOLD(), None, (x0, y0, .93), (.06,) * 3)
    for z_ in (.40, .74):
        for a, b_ in (((-1.9, 3.7, z_), (1.9, 3.7, z_)), ((-1.9, 2.0, z_), (-1.9, 3.7, z_)), ((1.9, 2.0, z_), (1.9, 3.7, z_))):
            K.tube("rop", [a, tuple((p + q) / 2 - (.03 if i == 2 else 0) for i, (p, q) in enumerate(zip(a, b_))), b_], .020, R.CREAM(), None)

    def anim(t, lt, u):
        j = math.sin(24 * t)
        h = seg(u, .38, .43)
        run = ease(seg(u, .56, .92))
        x = lerp(.0, -4.6, run)
        w = -.05 + .5 * math.sin(PI * h)
        bu(T, t, lt, b, x + .015 * j * (run <= 0), 2.35, .10 - 1.2 * seg(u, .52, .60), z=.02 + .05 * abs(math.sin(11 * t)) * (run > 0), look=(.6 * seg(u, .42, .47) * (run <= 0) - .6 * (run > 0), .1), wide=1.0 + .5 * seg(u, .42, .48), brow=-.5 + 1.5 * seg(u, .42, .48), tilt=.03 * j, arms=(1.7, 1.7), shake=.8, blink=9)
        s = 0 if run <= 0 else .06 * math.sin(11 * t)
        GV[0].location = (x - .42, 1.98, .92 + .015 * j + s)
        GV[1].location = (x + lerp(.42, .86, math.sin(PI * h)), 1.98, .92 + .30 * math.sin(PI * h) - .015 * j - s)
        for g in GV:
            g.rotation_euler = (.25, 0, 0)
        d = max(0, t - (t - lt) - 0)
        th = lt - .40 * (lt / u if u > 0 else 1)
        BL.rotation_euler = (0, .75 * math.exp(-1.1 * th) * math.sin(8 * th) if th > 0 else 0, 0)
        dolly(u, (.45, -1.15, 1.05), (.0, -1.55, 1.20), (.10, 2.3, .95), (.05, 2.6, 1.05), 22, (.04, -.03))
        return {}
    return anim
