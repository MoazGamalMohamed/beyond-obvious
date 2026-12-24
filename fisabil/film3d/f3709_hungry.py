"""FILM 37, scene 9: the hungry audience.

Lines: 0 B the rain has started! where is the umbrella? | 1 Z that isn't rain, Burghi. who drinks a lot... sprays a lot! | 2 B no! don't finish! my jacket! | 3 Z look... the audience has arrived! | 4 B birds! squirrels! an elegant dog! but... why do they carry forks? | 5 Z they did not come for the singing... all came for dinner! | 6 B they are eating my stars?! stop the concert! | 7 Z and the cicada doesn't sting and doesn't bite... and hardly runs away | 8 B what are they waiting for?! why don't they fly?! | 9 Z this is the plan, Burghi. be patient a little"""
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
SOURCES = [(1, 1, "Scientific American"), (7, 7, "UConn")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_rain)), dict(t0=w(1) - .3, f=live(s_spray)), dict(t0=w(2) - .3, f=live(s_finish)), dict(t0=w(3) - .3, f=live(s_arrive)),
            dict(t0=w(4) - .3, f=live(s_forks)), dict(t0=w(5) - .3, f=live(s_dinner)), dict(t0=w(6) - .3, f=live(s_eating)), dict(t0=w(7) - .3, f=live(s_harmless)),
            dict(t0=w(8) - .3, f=live(s_waiting)), dict(t0=w(9) - .3, f=live(s_plan))]


GUEST = (("squirrel", -2.05, .92), ("robin", -1.05, .86), ("dog", 0., 1.12), ("turtle", 1.10, .95), ("fox", 2.10, 1.0))


def umbr(s=1.):
    """A saffron umbrella with brass tips; the pole's middle is its origin."""
    E = K.empty("umb", (0, 0, 0))
    m = mat("n_umb", (.86, .42, .035), .55, coat=.5, bump=.15, bscale=40)
    V.lathe("umb", [(.0, .62), (.12, .605), (.27, .55), (.40, .46), (.50, .34), (.545, .24), (.53, .25), (.39, .44), (.26, .53), (.12, .585), (0, .60)], m, E, n=64)
    cyl(O.WOOD(1), E, (0, 0, .12), .013, 1.05, bevel=.002)
    ball(R.GOLD(), E, (0, 0, .66), (.022,) * 3)
    for i in range(8):
        a = PI * i / 4
        ball(R.GOLD(), E, (.545 * math.cos(a), .545 * math.sin(a), .238), (.016,) * 3)
    E.scale = (s,) * 3
    return E


class Rain:
    """Drops of honey-coloured sap; they fall from z1 to a floor function."""

    def __init__(self, n, x, y, z1=3.6, seed=1, r=.012):
        self.q = np.random.default_rng(seed).random((n, 5))
        self.x, self.y, self.z1 = x, y, z1
        self.D = W.Dots(n, (1, .66, .20), .42, "rnd")
        self.r = r

    def __call__(self, t, k=1., roof=None):
        q = self.q
        f = (q[:, 0] + (.9 + .3 * q[:, 1]) * t) % 1
        x, y = lerp(self.x[0], self.x[1], q[:, 2]), lerp(self.y[0], self.y[1], q[:, 3])
        z = self.z1 * (1 - f)
        R_ = np.where(q[:, 4] < k, self.r, .0001)
        if roof is not None:
            c, rad, h = roof
            R_ = np.where((np.hypot(x - c[0], y - c[1]) < rad) & (z < h), .0001, R_)
        self.D.set(np.column_stack([x, y, z]), R_)


def supper(look="gol37", k=1., seed=1, plates=True, napkin=True, food=2, sing=False):
    """The long table under the oak: five guests, lanterns, plates. Returns the guests and the live food."""
    P.air(look, k)
    R.lawn(look, k, (), seed, 22000)
    R.oak((-3.3, 6.4, 0), 6.6, .44, seed + 3)
    R.oak((3.4, 6.8, 0), 6.4, .42, seed + 4)
    R.home((-6.6, 10.5, 0), 1.0, .2, 0, .7)
    R.home((6.4, 10.5, 0), 1.0, -.2, 1, .7)
    R.garland((-3.2, 5.2, 3.0), (3.3, 5.4, 3.0), 17, .5)
    R.bench((0, 2.75, 0), 5.3, .72, .62)
    box(mat("n_clt", (.070, .20, .085), .9, bump=.3, bscale=70), None, (0, 2.75, .632), (4.9, .50, .012), bevel=.004)
    key(.9, (0, 2.5, .9))
    G_, F_ = [], []
    for i, (kd, x, s) in enumerate(GUEST):
        G_.append(R.Beast(kd, (x, 3.42, .22), 0, s, napkin))
        box(O.WOOD(0), None, (x, 3.5, .11), (.66, .56, .22), bevel=.02)
        if plates:
            R.dish((x, 2.60, .64), 1.35)
            for j in range(food):
                F_.append((Zeez("adult", .20, detail=0), (x - .10 + .20 * j, 2.58 - .04 * j, .68), random.Random(i * 7 + j).random() * 6))
    return G_, F_


def show(F_, t, lt, sing=0.):
    for z, p, f in F_:
        z.pose(t, p, .5 * math.sin(.8 * t + f), stand=1., wide=.8, look=(.4 * math.sin(t + f), .2), sing=sing, tilt=.12 * math.sin(4 * t + f) * sing, blink=(lt + f) % 3.3)


def s_rain(S, T):
    """The rain has started: warm drops fall glittering out of the crown of the oak; Burghi runs up with the saffron umbrella, happy under it, one claw out."""
    P.air("gol37", 1.)
    R.lawn("gol37", 1., (), 51, 26000)
    R.oak((.3, 3.9, 0), 4.9, .42, 12, 1.25, 3400)
    R.home((-5.6, 9.5, 0), 1.0, .2, 0, .7)
    R.home((5.8, 9.5, 0), 1.0, -.2, 1, .7)
    key(1., (0, 2.1, .9))
    b = R.burghi()
    U_ = umbr(1.25)
    r_ = Rain(520, (-2.4, 2.4), (.4, 4.2), 3.6, 4)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .35))
        x = lerp(-1.6, .05, k)
        o = ease(seg(u, .20, .40))
        bu(T, t, lt, b, x, 2.15, .5 * (1 - k), z=.02 + .04 * abs(math.sin(9 * t)) * (k < 1), look=(.3, .9 * (1 - o) + .3), wide=1.2, brow=.7, tilt=.07 * math.sin(2.4 * t), arms=(1.9, 1.3 + .3 * math.sin(3 * t)), blink=lt - 1.7)
        U_.location = (x - .40, 1.92, 1.40)
        U_.rotation_euler = (.0, .16 + .05 * math.sin(3 * t), 1.5 * t)
        U_.scale = (1.25 * lerp(.18, 1, o), 1.25 * lerp(.18, 1, o), 1.25)
        r_(t, 1., ((x - .40, 1.92), .68, 1.75))
        dolly(u, (.80, -1.55, .95), (-.15, -1.75, 1.35), (-.15, 2.1, 1.20), (0, 2.1, 1.25), 21, (.05, -.05))
        return {}
    return anim


def s_spray(S, T):
    """Who drinks a lot sprays a lot: on a high bough a row of the band, each with a straw into the bark; from behind each a fine bow of drops, like a garden sprinkler; below, Ziad, a hand over the brow, steps aside."""
    P.air("gol37", 1.)
    bk = R.bark()
    K.tube("bgh", [(-4.2, 3.3, 1.55), (-1.8, 3.0, 1.75), (.8, 2.9, 1.72), (4.2, 3.2, 1.95)], .20, bk, None, [1.4, 1.1, .9, .7])
    K.tube("bgh", [(1.4, 2.95, 1.76), (2.4, 3.2, 2.6), (2.9, 3.5, 3.6)], .10, bk, None, [1.2, .8, .5])
    R.leaves([(-3.4, 4.8, 2.9, 1.1), (-.8, 5.4, 3.4, 1.1), (1.6, 5.4, 3.3, 1.1), (3.8, 4.8, 2.7, 1.1), (3.0, 3.6, 3.4, .7)], 2600, .20, 3)
    key(1., (0, 2.8, 1.6))
    Q = [Zeez("adult", .62) for _ in range(4)]
    X = (-1.35, -.40, .55, 1.45)
    D = W.Dots(420, (1, .66, .20), .45, "spr")
    q = np.random.default_rng(5).random((420, 3))
    z = R.ziad((-.95, 2.05, -.62), .35)

    def anim(t, lt, u):
        k = ease(seg(u, .22, .40))
        for i, c in enumerate(Q):
            c.pose(t + i, (X[i], 2.72, 1.90), PI / 2 - .25, wide=.8, look=(.3, .2), blink=(lt + i) % 2.7, wing=.10)
        i = np.arange(420) % 4
        f = (q[:, 0] + 1.3 * t) % 1
        on = (np.sin(2.2 * t + 1.7 * i) > -.4) & (q[:, 2] < k)
        x0 = np.array(X)[i] - .52
        P_ = np.column_stack([x0 - .75 * f * (.8 + .4 * q[:, 1]), 2.60 - .30 * f, 1.93 + .55 * f - 2.6 * f * f])
        D.set(P_, np.where(on, .011, .0001))
        zi(T, t, z, (.42, -.30, 1.62, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.30, pitch=-.20, lean=-.06, brows=.8, blink=lt - 1.5)
        dolly(u, (.70, -.95, 1.45), (.0, -1.05, 1.85), (.0, 2.7, 1.55), (.05, 2.7, 1.62), 22, (-.05, .05))
        return {}
    return anim


def s_finish(S, T):
    """Don't finish! My jacket! he dives under the bench, the umbrella upside down like a bowl; the golden sleeve is wrung out."""
    P.air("gol37", 1.)
    R.lawn("gol37", 1., (), 53, 26000)
    R.oak((-2.6, 5.4, 0), 5.6, .42, 14)
    R.oak((2.9, 5.8, 0), 5.6, .42, 15)
    R.home((0, 10.5, 0), 1.1, 0, 2, .7)
    key(1., (0, 2.0, .9))
    b = R.burghi()
    U_ = umbr(1.25)
    r_ = Rain(420, (-2.4, 2.4), (.6, 4.0), 3.6, 6)
    dr = W.Dots(30, (1, .66, .20), .45, "drp")

    def anim(t, lt, u):
        j = math.sin(17 * t)
        bu(T, t, lt, b, .02 + .02 * j, 2.0, .10 * j, z=.02, look=(-.2, -.7 + .9 * seg(u, .5, .6)), wide=1.5, brow=1. - 1.8 * seg(u, .45, .55), nod=.08, tilt=.05 * j, arms=(1.5 + .3 * j, 1.5 - .3 * j), shake=1., blink=9)
        f = ease(seg(u, .05, .30))
        U_.location = (lerp(-.4, 1.25, f), lerp(1.8, 1.65, f), lerp(1.45, .33, f) + .5 * math.sin(PI * f))
        U_.rotation_euler = (.0, PI * f + .06 * math.sin(3 * t), .3)
        r_(t, .8)
        q = np.arange(30)
        g = (q / 30 + 1.8 * t) % 1
        s = np.where(q % 2, 1, -1)
        dr.set(np.column_stack([s * .43, np.full(30, 1.72), .62 - .60 * g * g]), .013)
        dolly(u, (-.45, -1.05, 1.05), (.15, -.80, 1.15), (.10, 2.0, .95), (.08, 2.0, 1.0), 23, (.06, -.06))
        return {}
    return anim


def s_arrive(S, T):
    """The audience has arrived: down the garden path between lanterns they walk in the evening light: dog with a bow... a napkin, squirrel, turtle, fox, robin, each with cutlery; Ziad opens the garden gate."""
    P.air("gol37", 1.05)
    R.lawn("gol37", 1., (), 54, 20000, skip=None)
    R.home((-4.4, 10.8, 0), 1.0, .15, 0, .8)
    R.home((4.4, 10.8, 0), 1.0, -.15, 1, .8)
    R.oak((-5.6, 6.6, 0), 6.0, .42, 16)
    R.oak((5.8, 6.6, 0), 6.0, .42, 17)
    R.fence(-6, 6, 4.6, .75, gap=((-1.3, 1.3),))
    for i in range(6):
        for s in (-1, 1):
            cyl(O.WOOD(1), None, (s * 1.25, 1.6 + .9 * i, .22), .022, .44, bevel=.004)
            ball(glow("n_ltn", (1, .66, .24), 3.5), None, (s * 1.25, 1.6 + .9 * i, .50), (.07,) * 3)
    key(1., (0, 2.4, .8))
    O_ = [R.Beast(kd, (0, 0, 0), 0, s * .98) for kd, s in (("dog", 1.08), ("squirrel", .9), ("turtle", .92), ("fox", 1.), ("robin", .85))]
    z = R.ziad((-1.55, 3.7, 0), .55)

    def anim(t, lt, u):
        for i, o in enumerate(O_):
            y = 6.6 + .75 * i - lerp(0, 3.7, u) * (1 - .04 * i)
            hop = abs(math.sin(5.5 * t + 1.3 * i))
            o.E.location = ((-.42, .46, -.40, .44, .0)[i], y, .02 + .10 * hop)
            o.E.rotation_euler = (0, .07 * math.sin(5.5 * t + 1.3 * i), 0)
            o.pose(t + i, (.3 * math.sin(t + i), .1), jaw=.3, a=.7 + .3 * hop, wide=.8, blink=(lt + i) % 2.9, full=.05)
        zi(T, t, z, (.55, -.20, 1.12, .9, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.30, brows=.8, blink=lt - 1.2)
        dolly(u, (.45, -1.0, .85), (-.10, -1.5, 1.15), (0, 3.6, .80), (0, 3.4, .85), 22, (.04, -.05))
        return {}
    return anim


def s_forks(S, T):
    """An elegant dog, but why the forks? near: the dog bows politely, raises the fork; Burghi with the tickets shakes its paw, sees the fork, eyes on the fork."""
    P.air("gol37", 1.)
    R.lawn("gol37", 1., (), 55, 24000)
    R.oak((-3.0, 6.0, 0), 6.0, .42, 18)
    R.home((2.8, 9.6, 0), 1.0, -.1, 1, .8)
    R.fence(-6, 6, 5.0, .75)
    key(1., (0, 2.1, .9))
    d = R.Beast("dog", (.62, 2.30, .02), -.35, 1.35)
    s1 = R.Beast("squirrel", (1.55, 3.0, .02), -.4, 1.05)
    s2 = R.Beast("robin", (-1.75, 3.2, .02), .4, 1.0)
    s3 = R.Beast("turtle", (2.35, 3.7, .02), -.5, 1.05)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .45, .58))
        d.pose(t, (-.5, .2), jaw=.35 * abs(math.sin(5 * t)), lean=.12 * math.sin(PI * seg(u, .08, .35)), a=(1.25 * k + .5, .5), wide=.9, blink=lt - 1.4)
        for i, o in enumerate((s1, s2, s3)):
            o.pose(t + i, (-.4, .2), jaw=.2, a=.5 + .9 * k * (.8 + .2 * math.sin(4 * t + i)), wide=.8, blink=(lt + i) % 2.6)
        bu(T, t, lt, b, -.62, 2.1, .42, z=.02, look=(.8, -.1 + .3 * k), wide=1.0 + .5 * k, brow=.7 + .3 * k, tilt=.06 - .16 * k, nod=.05, arms=(1.3, 1.5 - .5 * k), blink=lt - 1.8)
        dolly(u, (.15, -1.05, 1.05), (.05, -.65, 1.15), (.05, 2.2, .85), (.10, 2.2, .92), 23, (-.05, .05))
        return {}
    return anim


def s_dinner(S, T):
    """All came for dinner: the camera flies along the laid table: everyone sits, napkin, knife and fork; on each plate two singers sing on."""
    G_, F_ = supper(seed=6)
    z = R.ziad((-1.55, 1.75, 0), .35)

    def anim(t, lt, u):
        for i, g in enumerate(G_):
            g.pose(t + i, (.2 * math.sin(t), -.5), jaw=.25 + .25 * math.sin(5 * t + i), a=.55 + .35 * abs(math.sin(3 * t + i)), wide=.8, blink=(lt + .7 * i) % 3.1)
        show(F_, t, lt, .8)
        zi(T, t, z, (.55, -.25, 1.05, .9, .1), (-.55, -.25, 1.05, .9, .1), ease(seg(u, .08, .28)), yaw=.20, brows=.8, blink=lt - 1.6)
        dolly(ease(u), (1.35, -.85, 1.15), (.10, -1.65, 1.45), (.85, 2.9, .85), (.0, 2.9, .90), 21, (.06, -.04))
        return {}
    return anim


def s_eating(S, T):
    """They're eating my stars! He runs along the table and pulls plates away; the squirrel's fork stabs the empty cloth; the dog licks its nose."""
    G_, F_ = supper(seed=7, food=1)
    b = R.burghi()

    def anim(t, lt, u):
        for i, g in enumerate(G_):
            c = (2.2 * t + .35 * i) % 1
            g.pose(t + i, (.0, -.4), jaw=.9 * (c > .5), nod=.18 * (c < .5), a=(1.35 * (c > .5) + .25, .5), wide=.7, full=.25 * u, blink=(lt + .7 * i) % 3.1)
        show(F_, t, lt, .5)
        x = 1.35 * math.sin(2.1 * t)
        bu(T, t, lt, b, x, 1.85, .6 * math.cos(2.1 * t), z=.02 + .05 * abs(math.sin(10 * t)), look=(.4 * math.cos(2.1 * t), .1), wide=1.5, brow=-.7, tilt=.12 * math.sin(6 * t), arms=(2.1, 2.1), shake=1., blink=9)
        dolly(u, (-.75, -1.35, 1.25), (.50, -1.45, 1.35), (-.15, 2.6, .90), (.10, 2.6, .92), 21, (-.05, .05))
        return {}
    return anim


def s_harmless(S, T):
    """It doesn't sting, doesn't bite, hardly runs away: very near: Zuzu on Ziad's open hand smiles, waves; a small shield, a small sword: no: only two empty claws; it strolls instead of running."""
    P.air("gol37", 1.)
    R.lawn("gol37", 1., (), 58, 12000)
    R.oak((-2.9, 6.4, 0), 6.0, .42, 21)
    R.oak((3.4, 7.4, 0), 6.0, .42, 22)
    R.home((.6, 11, 0), 1.1, 0, 2, .8)
    key(1., (0, 1.9, 1.2))
    z = R.ziad((-.42, 2.05, 0), .25)
    q = Zeez("adult", .46)

    def anim(t, lt, u):
        h = (.52, -.42, 1.12 + .012 * math.sin(2 * t), 1.0, .9)
        zi(T, t, z, h, (-.38, -.22, 1.05, .9, 0), 1, yaw=.38, pitch=.06, brows=.6, blink=lt - 1.9)
        p = Vector(z.p("handL")) if hasattr(z, "p") else Vector((.13, 1.55, 1.16))
        w = math.sin(9 * t) * (.45 < u < .75)
        q.pose(t, (.19, 1.75, 1.165 + .012 * math.sin(2 * t)), -.25, stand=1., wide=.8, look=(-.3, .2), arms=((.10, 0, .10), (-.18 - .06 * w, 0, .36 + .08 * w * (1 if .45 < u < .75 else 0))) if .42 < u < .78 else ((.10, 0, .08), (-.10, 0, .08)), tilt=.10 * math.sin(2 * t), blink=lt - 1.1)
        dolly(u, (.55, -.55, 1.45), (.10, -.35, 1.42), (-.05, 2.0, 1.32), (-.02, 2.0, 1.34), 24, (.05, -.05))
        return {}
    return anim


def s_waiting(S, T):
    """Why don't they fly? Burghi flaps his arms in front of a row of singers on the table edge, jumps, shows them how; they copy him with small arms and stay seated."""
    G_, F_ = supper(seed=9, food=0)
    b = R.burghi()
    Q = [Zeez("adult", .44) for _ in range(5)]

    def anim(t, lt, u):
        f = math.sin(13 * t)
        for i, g in enumerate(G_):
            g.pose(t + i, (.0, .1), jaw=.1, a=.6, wide=.9, full=.3, blink=(lt + .7 * i) % 3.1)
        for i, q in enumerate(Q):
            g_ = seg(u, .45, .55) * math.sin(13 * t - .6)
            q.pose(t + i, (-.55 + .52 * i, 2.52, .65), PI * .0, stand=1., wide=.9, look=(-.6, .3), arms=((.16, 0, .10 + .22 * g_), (-.16, 0, .10 + .22 * g_)), blink=(lt + i) % 2.7, wing=.04)
        bu(T, t, lt, b, -1.15, 1.75, .75, z=.06 + .22 * abs(f), look=(.7, .1), wide=1.4, brow=.6, tilt=.05 * f, arms=(1.6 + .7 * f, 1.6 + .7 * f), blink=9)
        dolly(u, (.55, -1.0, 1.05), (.20, -.95, 1.25), (-.15, 2.4, .92), (-.05, 2.4, .92), 22, (.05, -.05))
        return {}
    return anim


def s_plan(S, T):
    """This is the plan. Be patient: Ziad sits... leans at the end of the table, a finger at his lips, pulls out a pocket watch; behind him from the grass more and more come walking to the plates."""
    G_, F_ = supper(seed=10, food=2)
    z = R.ziad((-.55, 1.70, 0), .15)
    w = K.empty("wtc", (0, 0, 0))
    cyl(R.GOLD(), w, (0, 0, 0), .070, .020, (PI / 2, 0, 0), bevel=.006)
    cyl(R.CREAM(), w, (0, -.011, 0), .058, .003, (PI / 2, 0, 0), bevel=0)
    hn = box(O.INK(), w, (0, -.015, 0), (.006, .002, .045), bevel=0)
    O_ = [Zeez("adult", .26, detail=0) for _ in range(14)]
    q = random.Random(4)
    V_ = [(q.uniform(-2.4, 2.4), q.random()) for _ in O_]

    def anim(t, lt, u):
        for i, g in enumerate(G_):
            c = (1.8 * t + .35 * i) % 1
            g.pose(t + i, (.0, -.3), jaw=.8 * (c > .5), a=(1.2 * (c > .5) + .25, .5), wide=.7, full=.4 + .3 * u, blink=(lt + .7 * i) % 3.1)
        show(F_, t, lt, .4)
        for i, o in enumerate(O_):
            f = (V_[i][1] + .10 * t) % 1
            o.pose(t + i, (V_[i][0], lerp(1.0, 2.3, f), .03 + .02 * abs(math.sin(8 * t + i))), PI, stand=1., wide=.8, tilt=.12 * math.sin(8 * t + i))
        k = ease(seg(u, .10, .30))
        zi(T, t, z, (.13, -.42, 1.47, .4, .1), (-.42, -.38, 1.12, .7, .4), k, yaw=.12, tilt=.06, brows=.8, blink=.08 if .55 < u < .60 else lt - 2.2)
        w.location = Vector((-1.02, 1.22, 1.14)) if k > .9 else Vector((0, 0, -9))
        w.rotation_euler = (0, .1 * math.sin(2 * t), .1)
        hn.rotation_euler.y = 2 * t
        dolly(u, (.60, -.95, 1.25), (.15, -.85, 1.40), (-.10, 2.3, 1.12), (-.12, 2.3, 1.18), 23, (.04, -.04))
        return {}
    return anim
