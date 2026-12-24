"""FILM 37, scene 5: the scale at the door.

Lines: 0 Z scientists uncovered another secret. on this door is a scale! | 1 B a scale? I don't step on a scale before people! | 2 Z it seems that Zuzu weighs itself once every four years | 3 B and if it is light? | 4 Z back to the juice... four more years! | 5 B and if it is heavy? | 6 Z its eyes turn red. and it goes out the next spring! | 7 B its eyes are red! Zuzu is ready! | 8 Z but some of them make a mistake... and come out four years before everybody | 9 B poor thing! it sings alone... for the chairs!"""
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
SOURCES = [(2, 2, "Kyoto University"), (4, 4, "Kyoto University"), (6, 6, "Kyoto University"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_gate)), dict(t0=w(1) - .3, f=live(s_shy)), dict(t0=w(2) - .3, f=live(s_weigh)), dict(t0=w(3) - .3, f=live(s_light)),
            dict(t0=w(4) - .3, f=live(s_back)), dict(t0=w(5) - .3, f=live(s_heavy)), dict(t0=w(6) - .3, f=live(s_red)), dict(t0=w(7) - .3, f=live(s_ready)),
            dict(t0=w(8) - .3, f=live(s_early)), dict(t0=w(9) - .3, f=live(s_chairs))]


class Scale:
    """A big fairground scale: a brass plate, a round dial with four quarters, a pointer. set(k 0..1, press)."""

    def __init__(self, loc=(0, 3.0, 0), s=1.):
        E = self.E = K.empty("scl", loc)
        E.scale = (s,) * 3
        gr, g = mat("n_scg", (.030, .17, .125), .35, coat=.8), R.GOLD()
        box(gr, E, (0, .30, .85), (.34, .22, 1.5), bevel=.05)
        box(gr, E, (0, 0, .09), (1.35, 1.0, .18), bevel=.04)
        self.P = K.empty("scp", (0, -.06, .22), E)
        cyl(g, self.P, (0, 0, 0), .55, .06, bevel=.02)
        for i in range(5):
            ring(g, self.P, (0, 0, .032), .10 + .09 * i, .006)
        cyl(gr, E, (0, .26, 1.90), .62, .20, (PI / 2, 0, 0), bevel=.05)
        ring(g, E, (0, .15, 1.90), .585, .030, (PI / 2, 0, 0))
        cyl(R.CREAM(), E, (0, .155, 1.90), .56, .02, (PI / 2, 0, 0), bevel=0)
        self.q = []
        for i, c in enumerate(((.30, .42, .10), (.80, .56, .10), (.80, .30, .05), (.62, .060, .015))):
            a = np.linspace(-2.2 + 1.1 * i, -2.2 + 1.1 * (i + 1) - .06, 16)
            v = [(r * math.sin(b), .138, 1.90 + r * math.cos(b)) for r in (.36, .52) for b in a]
            K.mesh("scq", v, [(j, j + 1, j + 17, j + 16) for j in range(15)], mat("n_sq%d" % i, c, .6), E, smooth=False)
        self.N = K.empty("scn", (0, .115, 1.90), E)
        box(R.IRON(), self.N, (0, 0, .20), (.028, .012, .50), bevel=.004)
        ball(g, self.N, (0, -.01, 0), (.06, .025, .06))
        self.lm = glow("n_scl", (1, .070, .012), .05)
        ball(self.lm, E, (0, .16, 2.66), (.095, .095, .11))
        cyl(g, E, (0, .16, 2.56), .09, .05, bevel=.01)
        self.lt = K.light("POINT", (0, -.05, 2.66), .1, (1, .20, .05), .08, None, E)

    def set(self, k, red=0.):
        self.N.rotation_euler.y = -2.2 + 4.3 * k
        self.P.location.z = .22 - .05 * k
        OK.ES(self.lm, .05 + 4 * red)
        self.lt.data.energy = .1 + 26 * red


def gate(k=1., seed=21, door=True, dx=-2.35):
    """The stage door under the ground: clay hall, a round wooden door with an iron band and a row of bulbs round it. Returns (door, bulbs material)."""
    R.soil(((2.9, 2.3, .55),), k, seed=seed)
    m, _ = R.bulbs([(dx + 1.02 * math.cos(a), 3.06, 1.42 + 1.02 * math.sin(a)) for a in np.linspace(-.5, PI + .5, 17)], 5., .045)
    if not door:
        return None, m
    D = K.empty("dor", (dx - .82, 3.08, 1.30))
    wd = O.WOOD(1)
    for i in range(7):
        x = .82 + (-.70 + .235 * i)
        h = 2 * math.sqrt(max(.05, .86 ** 2 - (x - .82) ** 2))
        box(wd, D, (x, 0, .06), (.225, .10, h), bevel=.012)
    for z in (-.35, .45):
        box(R.IRON(), D, (.82, -.06, z), (1.5, .02, .07), bevel=.004)
    ball(R.GOLD(), D, (1.40, -.10, .05), (.055,) * 3)
    import radar as RD
    RD.star(D, .20, R.GOLD(), (.82, -.09, .16))
    cyl(mat("n_drk", (.010, .007, .004), 1.), None, (dx, 3.18, 1.36), .90, .02, (PI / 2, 0, 0), bevel=0)
    return D, m


def s_gate(S, T):
    """On this door is a scale: a round stage door with a star and bulbs under the earth; before it the big scale; Ziad pulls a cloth from it."""
    D, m = gate(1.1)
    C = Scale((.70, 3.0, 0), .95)
    z = R.ziad((-.62, 2.35, 0), .35)
    n = 40
    gx = np.linspace(0, 1, n)
    cl = K.mesh("clo", np.zeros((n * n, 3)), OK.grid(n, n), mat("n_clo", (.50, .13, .030), .85, bump=.3, bscale=40, sss=.05))
    a, b = np.meshgrid(gx - .5, gx)

    def anim(t, lt, u):
        k = seg(u, .30, .62) ** 1.6
        x = .70 + a * (1.5 - .5 * k) + .10 * np.sin(9 * b + 5 * t) * k - 1.1 * k * (1 - b * .4)
        y = 2.72 - .22 * np.sin(PI * (a + .5)) - .25 * k + .05 * np.sin(14 * a + 3 * b)
        zc = 2.62 - 2.2 * b - np.maximum(0, np.abs(a) * 2 - .62) * .8 * (b < .2)
        zc = np.maximum(.02 + .02 * np.sin(20 * a), zc - 2.7 * k ** 1.5 * (1.0 - .2 * b))
        A.put(cl, np.stack([x, y, zc], -1).reshape(-1, 3))
        C.set(.02 + .02 * math.sin(3 * t))
        zi(T, t, z, (lerp(.62, .40, k), -.25, lerp(1.52, .95, k), .2, .1), (-.40, -.24, 1.05, .8, .1), 1, yaw=.38, brows=.8, blink=lt - 1.1)
        dolly(u, (-1.1, -1.25, 1.35), (.05, -1.45, 1.50), (-.4, 2.8, 1.30), (-.05, 2.8, 1.38), 21, (-.05, .04))
        return {}
    return anim


def s_shy(S, T):
    """I don't step on a scale before people! he rolls backwards round it, one claw before the dial, the other over his belly; the needle twitches at his mere look."""
    gate(1.1, 22)
    C = Scale((.55, 2.9, 0), .95)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .15, .7))
        C.set(.05 + .55 * abs(math.sin(9 * t)) * math.exp(-4 * ((u - .5) / .2) ** 2))
        bu(T, t, lt, b, lerp(-.10, -1.0, k), lerp(2.0, 2.2, k), lerp(.5, .15, k), z=.0, look=(.8, .2), wide=1.3, brow=-.7 + 1.2 * (u > .5), tilt=-.16 * k, arms=(1.1, 1.8), shake=.3, blink=lt - 1.2)
        dolly(u, (-.55, -1.0, 1.10), (.15, -1.1, 1.30), (-.05, 2.4, 1.15), (-.15, 2.5, 1.18), 22, (.05, -.05))
        return {}
    return anim


def s_weigh(S, T):
    """Zuzu climbs up onto the plate, pulls its belly out, the pointer swings; behind, a wall calendar where four suns turn over, once, twice."""
    gate(1.1, 23, dx=-2.6)
    C = Scale((.35, 2.9, 0), 1.0)
    q = Zeez("nymph", .92)
    z = R.ziad((-1.25, 2.35, 0), .42)
    SN = [R.bulbs([(1.55 + .30 * i, 3.0, 2.10)], .05, .085)[0] if False else (glow("n_sn%d" % i, (1, .62, .14), .05), 1.45 + .36 * i) for i in range(4)]
    for m, x in SN:
        ball(m, None, (x, 3.05, 2.35), (.11, .05, .11))
        for j in range(8):
            a = 2 * PI * j / 8
            K.tube("ray", [(x + .14 * math.cos(a), 3.05, 2.35 + .14 * math.sin(a)), (x + .175 * math.cos(a), 3.05, 2.35 + .175 * math.sin(a))], .010, m, None)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .34))
        w = .42 * ease(seg(u, .36, .5)) + .08 * math.sin(14 * t) * math.exp(-7 * max(0, u - .42)) * (u > .40)
        C.set(max(0, w))
        q.pose(t, (lerp(1.5, .35, k), lerp(2.2, 2.84, k), lerp(.0, .23, k) + .25 * math.sin(PI * k)), .25 * (1 - k), stand=k, wide=.9 + .3 * (u > .4), look=(-.2, .6), nod=-.10, walk=lt * (k < 1), arms=((-.06, 0, .10), (.06, 0, .10)), blink=lt - 1.6)
        for i, (m, x) in enumerate(SN):
            OK.ES(m, .05 + 2.0 * seg(u, .50 + .09 * i, .54 + .09 * i))
        zi(T, t, z, (.55, -.18, 1.36, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.42, brows=.6, blink=lt - 2.)
        dolly(u, (.85, -1.35, 1.30), (.15, -1.45, 1.55), (.0, 2.8, 1.20), (.25, 2.8, 1.42), 21, (.04, -.04))
        return {}
    return anim


def s_light(S, T):
    """And if it is light? the next one steps up, thin as a straw: the pointer does not even move; a feather comes down and pushes it further."""
    gate(1.1, 24)
    C = Scale((.45, 2.9, 0), 1.0)
    q = Zeez("nymph", .55)
    b = R.burghi()
    f = K.empty("fth", (0, 0, 0))
    P.feather(.42, .11, "mid", f)

    def anim(t, lt, u):
        k = seg(u, .15, .62)
        f.location = (.55 + .22 * math.sin(7 * k), 2.55, lerp(2.7, .42, k))
        f.rotation_euler = (1.2 + .4 * math.cos(7 * k), .5 * math.cos(7 * k), .4)
        C.set(.02 + .16 * ease(seg(u, .62, .72)))
        q.pose(t, (.42, 2.82, .24), -.1, stand=.95, wide=1.2, look=(.2, .8 - 1.2 * k), arms=((.06, 0, .05), (-.06, 0, .05)), blink=lt - 1.3)
        bu(T, t, lt, b, -.78, 2.25, .45, z=.0, look=(.8, .4 - .6 * k), wide=1.1, brow=.7, tilt=.10, arms=(.8, 1.4), blink=lt - .9)
        dolly(u, (-.55, -.95, 1.20), (.35, -1.0, 1.25), (-.10, 2.6, 1.05), (.05, 2.6, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_back(S, T):
    """Back to the juice, four more years: a trapdoor opens under the plate, the light one slides down a root like a slide, back into its room, with the straw already out."""
    R.soil(((1.75, .92, .78), (-3.0, 2.6, .5)), 1.1, seed=25)
    sl = [(-2.0, 2.95, 3.10), (-1.5, 2.85, 2.45), (-.5, 2.80, 1.95), (.5, 2.85, 1.65), (1.2, 3.0, 1.25), (1.62, 3.2, .72)]
    for d in (-.16, .16):
        K.tube("sld", [(x, y + d - .1, z_ - .05) for x, y, z_ in sl], .06, R.ROOT(), None)
    R.root([(2.7, 3.05, 4), (2.2, 3.0, 2.4), (1.95, 3.1, 1.5), (1.95, 3.35, .8)], .09, 4, 10)
    q = Zeez("nymph", .58)
    z = R.ziad((-1.0, 2.05, 0), .35)
    pa = R.Sap.__new__(R.Sap)
    pa.P = [Vector(p) for p in sl]

    def anim(t, lt, u):
        k = seg(u, .10, .62) ** 1.5
        p = pa.at(min(.999, k))
        dn = seg(u, .62, .72)
        q.pose(t, (p.x, p.y - .05, p.z + .10 - .22 * dn), lerp(-.5, .1, dn), stand=.55 + .3 * dn, wide=1.3 - .7 * dn, look=(.5, -.2 + .6 * dn), arms=((.05, -.05, .55 * (1 - dn) + .15), (-.05, -.05, .55 * (1 - dn) + .1)), blink=9 if dn < 1 else (lt % 1.8), tilt=.15 * math.sin(9 * t) * (1 - dn))
        zi(T, t, z, (.55, -.15, lerp(1.55, 1.10, k), .3, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.15 + .40 * k, pitch=.10 * k, brows=.5, blink=lt - 1.4)
        dolly(u, (-.75, -1.30, 1.75), (.65, -1.15, 1.25), (-.70, 2.8, 1.75), (.70, 2.8, 1.15), 22, (-.06, .05))
        return {}
    return anim


def s_heavy(S, T):
    """And if it is heavy? Zuzu, round and proud, lands on the plate: the whole hall jumps, dust falls, the pointer runs to the last field."""
    gate(1.1, 26)
    C = Scale((.35, 2.9, 0), 1.0)
    q = Zeez("nymph", 1.0)
    b = R.burghi()
    D = W.Dots(120, (.30, .16, .07), .05, "dst")
    r = np.random.default_rng(2).random((120, 3))

    def anim(t, lt, u):
        f = seg(u, .16, .34)
        on = u > .34
        j = math.exp(-6 * (u - .34) * 3) * abs(math.sin(22 * u)) if on else 0
        C.set((.93 + .05 * math.sin(20 * t) * math.exp(-5 * (u - .34) * 3)) if on else .02)
        q.pose(t, (.35, 2.84, lerp(2.9, .20, f ** 2) + .10 * j), 0, stand=1., wide=1.3 if not on else .8, look=(-.3, .0), nod=-.08, arms=((-.10, -.02, .02), (.10, -.02, .02)) if on else ((.1, 0, .5), (-.1, 0, .5)), blink=(lt - 1.8), lean=0)
        D.set(np.column_stack([-3 + 6 * r[:, 0], 2.2 + .8 * r[:, 1], np.maximum(.02, 3.4 - 2.6 * np.maximum(0, u - .34) * 3 * (.4 + r[:, 2]))]), .014 * on)
        bu(T, t, lt, b, -.95, 2.25, .45, z=.0 + .16 * j, look=(.8, .4), wide=1.0 + .4 * on, brow=.9, tilt=.12 * j, arms=(1.0 + .7 * on, 1.0 + .7 * on), blink=9)
        sx, sz = M.shock(t, .05 * j)
        dolly(u, (.55, -1.05 + sz, 1.15), (-.10, -1.15 + sz, 1.30), (-.15, 2.7, 1.15), (-.10, 2.7, 1.18), 22, (.05, -.05))
        return {}
    return anim


def s_red(S, T):
    """Its eyes turn red: very near Zuzu's face: the cream runs out of the eyes like tea with a drop of ruby in it, until both glow; the lamp over the scale goes on."""
    gate(.9, 27)
    C = Scale((0, 2.85, 0), 1.0)
    q = Zeez("nymph", 1.25)
    K.light("AREA", (-.7, .2, 1.9), 26, (1, .84, .56), .5, (0, 2.6, 1.3)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .10, .42))
        C.set(.95, ease(seg(u, .36, .46)))
        q.pose(t, (0, 2.62, .25), .06 * math.sin(1.4 * t), stand=1., wide=lerp(.9, 1.4, k), look=(.3 * math.sin(1.7 * t), .1), tilt=.10 * math.sin(1.3 * t), red=k, blink=lt - .5 if k < .5 else 9, arms=((0, 0, -.05), (0, 0, -.05)))
        dolly(ease(u), (.45, .30, 1.62), (-.05, -.85, 1.60), (0, 2.6, 1.42), (0, 2.6, 1.50), 27, (.05, -.04))
        return {}
    return anim


def s_ready(S, T):
    """Zuzu is ready! Burghi puts sunglasses... no: he hangs a round pass on a ribbon round its neck; both strike a pose, the bulbs of the door run in a circle."""
    D, m = gate(1.1, 28, dx=.0)
    b = R.burghi()
    q = Zeez("nymph", .95)
    pp = K.empty("pas", (0, 0, 0))
    ring(mat("n_rib", (.62, .20, .030), .6), pp, (0, .10, .20), .15, .012, (.5, 0, 0))
    cyl(R.GOLD(), pp, (0, -.03, 0), .075, .014, (PI / 2, 0, 0), bevel=.004)
    import radar as RD
    RD.star(pp, .042, R.CREAM(), (0, -.042, 0))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .32))
        OK.ES(m, 3.5 + 2.5 * math.sin(14 * t))
        pose_ = ease(seg(u, .5, .62))
        q.pose(t, (.55, 2.35, .02), -.15 - .2 * pose_, stand=1., wide=1.1, look=(-.4 + .6 * pose_, .1), red=1., tilt=-.15 * pose_, arms=((.05 + .06 * pose_, 0, .05 + .36 * pose_), (-.05, 0, .10)), blink=lt - 1.3, bob=.05 * pose_)
        pp.location = (.54, 2.02, lerp(1.35, .52, k) + .05 * pose_ * abs(math.sin(5 * t)))
        bu(T, t, lt, b, -.42, 2.35, .10, z=.0 + .05 * pose_ * abs(math.sin(5 * t)), look=(.6 - .6 * pose_, .0), wide=1.3, brow=.9, tilt=.16 * pose_, arms=(1.2 + .9 * pose_, 1.6 - .4 * k), blink=9)
        dolly(u, (.55, -.85, 1.0), (-.20, -1.15, 1.15), (.10, 2.5, .95), (.05, 2.6, 1.05), 22, (.06, -.05))
        return {}
    return anim


def s_early(S, T):
    """But some make a mistake: a lawn in a cold early spring; one small singer comes out of the only hole, dressed up, looks left, looks right: nobody."""
    es = R.street(.95, "eve37", ((0, 1.9, .10),), 29, 26000, lit=.35, es=1.6)
    key(.75, (0, 2.0, .5))
    q = Zeez("adult", .42)
    K.light("SPOT", (0, .9, 3.2), 160, (1, .84, .54), .06, (0, 1.9, .1), angle=16, blend=.4).visible_glossy = False
    z = R.ziad((-1.35, 3.0, 0), .5)

    def anim(t, lt, u):
        k = ease(seg(u, .08, .34))
        q.pose(t, (0, 1.85, -.42 + .44 * k), .7 * math.sin(2.2 * t) * seg(u, .4, .5), stand=1., wide=1.2, look=(.7 * math.sin(2.2 * t), .2), arms=((.02, 0, .05), (-.02, 0, .05)), blink=(lt - 1.) % 2.4)
        zi(T, t, z, (.42, -.26, 1.10, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, 0, .3)), yaw=.35, pitch=.14, brows=-.1, blink=lt - 1.5)
        dolly(ease(u), (.45, -.35, .40), (-.15, -1.35, 1.35), (0, 2.0, .35), (0, 2.6, .60), 22, (-.04, .04))
        return {}
    return anim


def s_chairs(S, T):
    """It sings alone, for the chairs: rows of empty folding chairs on the lawn in the moonlight, one small singer in a round light; Burghi, alone in the last row, claps with two claws."""
    es = R.street(.8, "nit37", (), 30, 22000, lit=.25)
    q = Zeez("adult", .50)
    b = R.burghi()
    wd, ir = O.WOOD(1), R.IRON()

    def chair(x, y, r):
        E = K.empty("chr", (x, y, 0))
        E.rotation_euler.z = r
        box(wd, E, (0, 0, .30), (.30, .28, .025), bevel=.006)
        for i in range(2):
            box(wd, E, (0, .16 + .02 * i, .46 + .10 * i), (.30, .02, .065), (-.15, 0, 0), .005)
        for s in (-1, 1):
            K.tube("chr", [(s * .15, -.14, 0), (s * .15, .20, .62)], .011, ir, E)
            K.tube("chr", [(s * .13, .18, 0), (s * .13, -.13, .31)], .011, ir, E)
        return E
    r = random.Random(4)
    for j in range(4):
        for i in range(7):
            if j == 0 and i == 4:
                continue
            chair(-1.8 + .6 * i, .75 + .55 * j, PI + r.uniform(-.12, .12))
    cyl(wd, None, (0, 4.05, .14), .62, .28, bevel=.02)
    K.light("SPOT", (0, 2.6, 4.2), 420, (1, .84, .54), .06, (0, 4.05, .3), angle=22, blend=.35).visible_glossy = False
    N = R.notes(5, 2)
    key(.55, (0, 2.0, .6))

    def anim(t, lt, u):
        N(t, (0, 3.95, .75), .7, .6, 1.0)
        q.pose(t, (0, 4.02, .29), .10 * math.sin(2 * t), stand=1., wide=.7, look=(0, .3), sing=1., arms=((.10, 0, .20 + .06 * math.sin(3 * t)), (-.10, 0, .20)), blink=9 if lt % 2 > .5 else .08)
        c = abs(math.sin(8 * t))
        bu(T, t, lt, b, .60, .85, PI + .10 + 0 * u, z=.02, look=(0, .1), wide=1., arms=(1.0 + .3 * c, 1.0 + .3 * c), tilt=.06 * math.sin(3 * t), blink=9)
        dolly(u, (-1.15, -1.85, 1.75), (-.15, -1.65, 1.55), (.05, 3.4, .55), (.05, 3.6, .60), 23, (-.04, .04))
        return {}
    return anim
