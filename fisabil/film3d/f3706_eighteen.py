"""FILM 37, scene 6: eighteen degrees.

Lines: 0 B everything is ready! why don't they come out? | 1 Z they wait for warmth. eighteen degrees in the soil! | 2 B sixteen... seventeen... hurry up, soil! | 3 Z here is the seventeenth spring... here the ground opens! | 4 B one! ten! a hundred! I haven't got chairs for all of these! | 5 Z more than three hundred can come out... in one square metre! | 6 B and what are these small towers? | 7 Z some of them build them of mud over the door. and we don't know why! | 8 B that's the ticket office, of course!"""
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
SOURCES = [(1, 1, "UConn"), (5, 5, "Wikipedia"), (7, 7, "UConn")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ready)), dict(t0=w(1) - .3, f=live(s_wait)), dict(t0=w(2) - .3, f=live(s_hurry)), dict(t0=w(3) - .3, f=live(s_opens)),
            dict(t0=w(4) - .3, f=live(s_hundred)), dict(t0=w(5) - .3, f=live(s_square)), dict(t0=w(6) - .3, f=live(s_towers)), dict(t0=w(7) - .3, f=live(s_whymud)),
            dict(t0=w(8) - .3, f=live(s_ticket))]


HL = [(-1.7, 2.2, .070), (-1.1, 3.2, .070), (-.6, 1.5, .060), (.25, 3.5, .075), (.65, 1.2, .060), (1.35, 2.7, .070), (1.95, 1.7, .060), (-2.5, 3.7, .070), (2.6, 3.6, .075), (-.1, 2.5, .065), (-2.4, 1.4, .06), (2.7, 2.4, .06)]


class Thermo:
    """A thermometer as tall as a lamp post, its bulb deep in the lawn. set(c): degrees 10..20."""

    def __init__(self, loc=(0, 3, 0), s=1.):
        E = self.E = K.empty("thm", loc)
        E.scale = (s,) * 3
        box(O.WOOD(1), E, (0, .06, 1.25), (.52, .06, 2.5), bevel=.05)
        cyl(K.pbr("n_gls", (.70, .92, .74), .03, coat=1., alpha=.16), E, (0, -.03, 1.30), .060, 2.1, bevel=.02)
        ball(glow("n_thm", (1, .12, .02), 1.3), E, (0, -.03, .20), (.13, .11, .13))
        self.L = K.prim("cylinder", "thl", glow("n_thm", (1, .12, .02), 1.3), E, loc=(0, -.03, .3), radius=.034, depth=1.)
        for i in range(11):
            z = .55 + .165 * i
            box(R.IRON(), E, (.12, .025, z), (.10 if i % 2 == 0 else .06, .01, .014), bevel=0)
        for v in (10, 12, 14, 16, 18, 20):
            U.number(str(v), .135, R.TERRA() if v == 18 else R.IRON(), E, (.205, .02, .505 + .165 * (v - 10)))
        ring(R.GOLD(), E, (0, -.03, .55 + .165 * 8), .085, .012)

    def set(self, c):
        z = .55 + .165 * (c - 10)
        self.L.location.z = (.25 + z) / 2
        self.L.scale.z = z - .25


def yard(k=.95, n=26000, holes=HL, es=2., **kw):
    return R.street(k, "nit37", holes, 31, n, lit=.9, es=es, **kw)


def s_ready(S, T):
    """Everything is ready! rows of small stools, garlands of bulbs between the trees, a poster on a board; Burghi in the middle with a pocket watch... and nobody comes."""
    yard()
    key(1., (0, 2.2, .8))
    R.garland((-3.4, 4.6, 3.0), (.1, 4.9, 3.0), 13, .35)
    R.garland((.1, 4.9, 3.0), (3.6, 4.6, 3.0), 13, .35)
    b = R.burghi()
    pb = R.sheet_("s37_poster.png", .84, 1.155, None, (-1.35, 2.95, .98), (-.06, 0, .22))
    for s in (-1, 1):
        box(O.WOOD(1), None, (-1.35 + .36 * s, 3.05, .22), (.05, .05, .50), bevel=.006)
    r = random.Random(3)
    for i in range(16):
        x, y = -.9 + .42 * (i % 8), 1.05 + .42 * (i // 8)
        cyl(R.CREAM(), None, (x, y, .13), .075, .025, bevel=.006)
        for a in range(3):
            K.tube("stl", [(x + .05 * math.cos(2.1 * a), y + .05 * math.sin(2.1 * a), .12), (x + .08 * math.cos(2.1 * a), y + .08 * math.sin(2.1 * a), 0)], .008, O.WOOD(1), None)

    def anim(t, lt, u):
        bu(T, t, lt, b, .55 + .25 * math.sin(1.8 * t), 2.6, -.10 + .3 * math.cos(1.8 * t), z=.02, look=(.5 * math.sin(3 * t), -.5), wide=1.1, brow=.6 * math.sin(2 * t), arms=(1.4 + .3 * math.sin(6 * t), .9), tilt=.06 * math.sin(3 * t), blink=lt - 1.2)
        dolly(u, (1.5, -1.5, 1.75), (.35, -1.35, 1.35), (-.10, 2.8, 1.0), (-.15, 2.8, 1.0), 21, (.05, -.04))
        return {}
    return anim


def s_wait(S, T):
    """They wait for warmth: the giant thermometer in the lawn; Ziad's hand on the ground, then on the glass; the red thread stands at sixteen."""
    yard(holes=HL[:6])
    key(1., (0, 2.4, 1.))
    H_ = Thermo((.55, 2.9, 0), .95)
    z = R.ziad((-.62, 2.55, 0), .35)

    def anim(t, lt, u):
        H_.set(15.2 + .8 * ease(u))
        zi(T, t, z, (.62, .0, 1.0 + .5 * ease(seg(u, .35, .6)), .2, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.42, pitch=-.04, brows=.7, blink=lt - 1.2)
        dolly(u, (.95, -.95, .60), (.25, -1.15, 1.35), (.05, 2.7, 1.15), (.05, 2.7, 1.25), 22, (.07, -.05))
        return {}
    return anim


def s_hurry(S, T):
    """Sixteen, seventeen, hurry up, soil! Burghi lies on the lawn and warms it: with his breath, with a hair dryer, at last with both claws; the red thread climbs."""
    yard(holes=HL[:6])
    key(1., (0, 2.2, .8))
    H_ = Thermo((-.75, 2.9, 0), .95)
    b = R.burghi()
    E = K.empty("fan", (0, 0, 0))
    cyl(mat("n_fan", (.70, .22, .03), .35, coat=.8), E, (0, 0, 0), .10, .26, (PI / 2, 0, 0), bevel=.03)
    cyl(R.GOLD(), E, (0, -.16, 0), .080, .08, (PI / 2, 0, 0), bevel=.01)
    K.tube("fan", [(0, .04, -.06), (0, .06, -.24)], .034, mat("n_fan", (.70, .22, .03), .35, coat=.8), E)
    D = W.Dots(40, (1, .42, .06), 2.2, "htd")
    r = np.random.default_rng(3).random((40, 3))
    K.light("POINT", (.35, 1.35, .35), 9, (1, .50, .16), .08)

    def anim(t, lt, u):
        H_.set(16 + 1.95 * ease(seg(u, .05, .95)))
        E.location, E.rotation_euler = (.42 + .10 * math.sin(3 * t), 1.72, .62), (.75, 0, -.35 + .3 * math.sin(3 * t))
        f = (r[:, 0] + 1.6 * t) % 1
        D.set(np.column_stack([.42 + .10 * math.sin(3 * t) - .30 * f + .16 * f * (r[:, 1] - .5), 1.55 - .45 * f, .52 - .48 * f + .10 * f * (r[:, 2] - .5)]), .010 * (1 - f))
        bu(T, t, lt, b, .62, 2.15, -.30, z=.02, look=(-.8, .2 * math.sin(2 * t)), wide=1.2, brow=-.6, nod=.18, tilt=.08 * math.sin(5 * t), arms=(1.3, .8), shake=.4, blink=lt - 1.)
        dolly(u, (.85, -.95, .85), (.10, -1.05, 1.25), (0, 2.4, .85), (-.10, 2.5, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_opens(S, T):
    """The seventeenth spring: the thread touches the gold ring: a bell; the lawn breathes in: in a wave from the front to the back a hundred holes light up, and out of each climbs a small shadow."""
    r0 = random.Random(7)
    hs = [(r0.uniform(-3.4, 3.4), r0.uniform(.9, 6.2), r0.uniform(.045, .065)) for _ in range(46)]
    yard(.95, 30000, hs, 2.4)
    key(.8, (0, 2.6, .7))
    z = R.ziad((-1.25, 3.3, 0), .3)
    CR = R.crowd("nymph", 46, lambda i, r: ((hs[i][0], hs[i][1], -.25), (0, 0, r.uniform(-1.2, 1.2))), (.17, .24), 3)
    for i in range(12):
        K.light("POINT", (hs[i][0], hs[i][1], .22), 3.0, (1, .62, .22), .04)

    def anim(t, lt, u):
        for i, (o, l, r) in enumerate(CR):
            h = .12 + .07 * (l.y - .9) + .10 * r
            k = ease(seg(u, h, h + .16))
            v = max(0, u - h - .16)
            o.location = l + Vector((.7 * v * math.sin(o.rotation_euler.z), -.7 * v * math.cos(o.rotation_euler.z), .262 * k + .015 * abs(math.sin(14 * t + i))))
            o.rotation_euler.x = -.9 * (1 - seg(u, h + .1, h + .2))
        zi(T, t, z, (.60, -.20, 1.0 + .5 * ease(seg(u, .3, .5)), .2, .1), (-.60, -.20, 1.0 + .5 * ease(seg(u, .3, .5)), .2, .1), 1, yaw=.15 * math.sin(2 * t), pitch=.12, brows=.9, blink=lt - 1.6)
        dolly(ease(u), (.6, -.55, .42), (-.20, -1.65, 1.75), (0, 2.2, .40), (0, 3.2, .45), 21, (-.05, .04))
        return {}
    return anim


def s_hundred(S, T):
    """One! ten! a hundred! the lawn moves; Burghi hands out stools, then gives the pile away, then stands in the middle with one on his head: they walk over it, over him."""
    yard(.95, 22000)
    key(1., (0, 2.2, .7))
    b = R.burghi()
    CR = R.crowd("nymph", 120, lambda i, r: ((r.uniform(-3.2, 3.2), r.uniform(.8, 5.6), .012), (0, 0, r.uniform(-.7, .7))), (.17, .26), 5)
    ON = [Zeez("nymph", .26, detail=0) for _ in range(3)]
    st = K.empty("sto", (0, 0, 0))
    cyl(R.CREAM(), st, (0, 0, .0), .13, .035, bevel=.008)
    for a in range(3):
        K.tube("stl", [(.08 * math.cos(2.1 * a), .08 * math.sin(2.1 * a), .01), (.13 * math.cos(2.1 * a), .13 * math.sin(2.1 * a), .20)], .012, O.WOOD(1), st)

    def anim(t, lt, u):
        for i, (o, l, r) in enumerate(CR):
            y = .7 + (l.y - .7 - (.25 + .20 * r) * lt) % 5.2
            x = l.x + .15 * math.sin(.8 * t + 6 * r)
            d = math.hypot(x - 0, y - 2.3)
            if d < .42:
                x += (.42 - d) * (1 if x > 0 else -1) * 1.6
            o.location = (x, y, .012 + .015 * abs(math.sin(13 * t + i)))
            o.rotation_euler.y = .08 * math.sin(13 * t + i)
        j = abs(math.sin(5 * t))
        bu(T, t, lt, b, 0, 2.3, .15 * math.sin(2 * t), z=.02 + .05 * j, look=(.8 * math.sin(4 * t), -.4), wide=1.45, brow=1., tilt=.08 * math.sin(4 * t), arms=(1.6 + .5 * j, 1.6 + .5 * (1 - j)), blink=9)
        st.location = (.02, 2.30, 1.63 + .05 * j)
        st.rotation_euler = (PI, 0, t * .4) if False else (.08 * math.sin(4 * t), .08, 0)
        ON[0].pose(t, (.30, 2.16, .98 + .05 * j), .6, wide=1.2, walk=lt)
        ON[1].pose(t, (-.05, 2.20, 1.69 + .05 * j), .2 * math.sin(t), stand=.6, wide=1.3, blink=lt - 1.)
        ON[2].pose(t, (-.38, 2.12, .80 + .05 * j), -.5, wide=1.2, walk=lt)
        dolly(u, (-.95, -1.05, .75), (.35, -1.30, 1.45), (0, 2.3, .75), (0, 2.4, .75), 22, (.06, -.06))
        return {}
    return anim


def s_square(S, T):
    """More than three hundred in one square metre: a square of cream ribbon on the lawn seen from above, packed like a dance floor; Ziad's shoes at its edge."""
    yard(.95, 26000, (), skip=lambda x, y: (np.abs(x) < .98) & (np.abs(y - 2.4) < .98))
    key(1.2, (0, 2.4, .1))
    K.light("AREA", (.5, 1.2, 3.6), 70, (1, .84, .56), 1.2, (0, 2.4, 0)).visible_glossy = False
    for a, b_, w, h in ((0, 1.40, 2.06, .05), (0, 3.40, 2.06, .05), (-1.0, 2.40, .05, 2.0), (1.0, 2.40, .05, 2.0)):
        box(R.CREAM(), None, (a, b_, .055), (w, h, .012), bevel=.003)
    n = 306
    CR = R.crowd("nymph", n, lambda i, r: ((-.93 + 1.86 * ((i % 18) + .5 * ((i // 18) % 2) + .25) / 18 + r.uniform(-.02, .02), 1.47 + 1.86 * (i // 18 + .5) / 17 + r.uniform(-.02, .02), .010), (0, 0, r.uniform(-3, 3))), (.105, .135), 9)
    z = R.ziad((-1.38, 2.75, 0), .85)

    def anim(t, lt, u):
        for i, (o, l, r) in enumerate(CR):
            k = ease(seg(u, .02 + .42 * r, .10 + .42 * r))
            o.location.z = -.2 + .21 * k + .01 * abs(math.sin(9 * t + i))
            o.rotation_euler.z += .010 * math.sin(3 * t + i)
        zi(T, t, z, (.40, -.42, 1.05, .4, .1), (-.34, -.22, 1.02, .9, 0), ease(seg(u, .05, .3)), yaw=.05, pitch=.30, brows=.8, blink=lt - 1.6)
        dolly(u, (.95, -.35, 2.3), (.25, .25, 3.1), (0, 2.4, .10), (-.10, 2.45, .05), 23, (.12, -.10))
        return {}
    return anim


def s_towers(S, T):
    """And what are these small towers? the camera runs low between mud chimneys like between houses of a tiny town, a light in each; Burghi's big eye comes down behind them."""
    yard(.95, 20000, (), h=(.05, .10))
    key(1., (0, 1.8, .5))
    TW = towers(26, 5)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .15, .5))
        bu(T, t, lt, b, .30, 2.75, -.08, z=.02 - .10 * k, look=(-.4 * math.sin(2 * t), -.8), wide=1.3, brow=.8, nod=.32 * k, tilt=.14 * math.sin(2 * t), arms=(.7, 1.3), blink=lt - 1.4)
        dolly(u, (-1.05, .15, .20), (.10, -.10, .42), (-.15, 2.2, .32), (.20, 2.5, .62), 21, (-.06, .05))
        return {}
    return anim


def towers(n=22, seed=1, box_=((-2.4, 2.4), (.9, 3.6)), h=(.16, .42), keep=None):
    """Chimneys of mud balls, each with a honey light in its mouth."""
    q = random.Random(seed)
    m = mat("n_twr", (.27, .135, .055), .95, bump=.8, bscale=26, col2=(.38, .21, .095), cscale=9)
    g = glow("n_hgl", (1, .56, .12), 2.2)
    P_ = []
    for i in range(n):
        for _ in range(30):
            p = (q.uniform(*box_[0]), q.uniform(*box_[1]))
            if all(math.hypot(p[0] - a, p[1] - b) > .34 for a, b, _ in P_) and not (keep and keep(*p)):
                break
        hh = q.uniform(*h)
        P_.append((*p, hh))
        a, z = np.meshgrid(np.linspace(0, 2 * PI, 44), np.linspace(0, 1, 34))
        r = (.105 - .035 * z) * (1 + .10 * np.sin(z * hh * 95 + 2 * a) + .16 * CO.noise(a * 2 + i, z * hh * 24, 3))
        lean = q.uniform(-.06, .06)
        K.mesh("twr", np.stack([p[0] + r * np.cos(a) + lean * z, p[1] + r * np.sin(a), z * hh], -1).reshape(-1, 3), OK.grid(44, 34), m)
        cyl(g, None, (p[0] + lean, p[1], hh - .012), .058, .01, bevel=0)
    return P_


def s_whymud(S, T):
    """Some build them of mud over the door: near: a young one puts the last ball on its chimney, pats it, looks at us, shrugs; Ziad behind it shrugs too."""
    yard(.95, 20000, (), h=(.05, .10))
    key(1.1, (0, 1.9, .5))
    TW = towers(16, 6, ((-2.6, 2.6), (2.6, 4.4)))
    q = Zeez("nymph", .52)
    m = mat("n_twr", (.27, .135, .055), .95, bump=.8, bscale=26)
    a, zz = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 50))
    r = (.24 - .07 * zz) * (1 + .08 * np.sin(zz * 34 + 2 * a) + .14 * CO.noise(a * 2, zz * 9, 3))
    K.mesh("twr", np.stack([.38 + r * np.cos(a), 1.75 + r * np.sin(a), zz * .62], -1).reshape(-1, 3), OK.grid(60, 50), m)
    cyl(glow("n_hgl", (1, .56, .12), 2.2), None, (.38, 1.75, .60), .15, .01, bevel=0)
    K.light("POINT", (.38, 1.65, .75), 5, (1, .62, .22), .05)
    bl = K.prim("ico_sphere", "mdb", m, None, loc=(0, 0, 0), scale=(.075,) * 3, subdivisions=3)
    z = R.ziad((-.95, 2.75, 0), .30)

    def anim(t, lt, u):
        k = ease(seg(u, .12, .34))
        s = ease(seg(u, .60, .70)) * (1 - ease(seg(u, .88, .98)))
        pat = abs(math.sin(16 * t)) * (.36 < u < .52)
        q.pose(t, (-.10, 1.72, .02), .75 - .75 * seg(u, .5, .6), stand=1., wide=1.1, look=(.6 * (1 - s), .2), arms=((.06 + .10 * s, -.02, lerp(.0, .22, k) + .06 * pat + .12 * s), (.05 - .15 * s, -.02, lerp(.0, .22, k) + .06 * pat + .12 * s)), tilt=.2 * s, blink=lt - 2.)
        bl.location = (lerp(.02, .27, k), lerp(1.50, 1.64, k), lerp(.42, .645, k) + .10 * math.sin(PI * k))
        zi(T, t, z, (.42, -.36, 1.02 + .14 * s, .3, .2), (-.42, -.36, 1.02 + .14 * s, .3, .2), ease(seg(u, .5, .62)), yaw=.25, tilt=.12 * s, brows=.8, blink=lt - 1.4)
        dolly(u, (.95, -.55, .62), (.05, -.70, .85), (.05, 2.0, .62), (-.15, 2.1, .78), 23, (.05, -.05))
        return {}
    return anim


def s_ticket(S, T):
    """The ticket office, of course! Burghi has put a tiny awning and a board on the tallest chimney; a queue of little ones before it; he tears a ticket off a roll that is bigger than they are."""
    yard(.95, 20000, (), h=(.05, .10))
    key(1.1, (0, 1.9, .6))
    b = R.burghi()
    m = mat("n_twr", (.27, .135, .055), .95, bump=.8, bscale=26)
    a, zz = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 50))
    r = (.26 - .06 * zz) * (1 + .08 * np.sin(zz * 34 + 2 * a) + .14 * CO.noise(a * 2, zz * 9, 3))
    K.mesh("twr", np.stack([-.55 + r * np.cos(a), 2.0 + r * np.sin(a), zz * .78], -1).reshape(-1, 3), OK.grid(60, 50), m)
    box(glow("n_hgl", (1, .56, .12), 2.2), None, (-.55, 1.765, .46), (.22, .02, .18), bevel=.0)
    for i in range(7):
        box(mat("n_aw%d" % (i % 2), ((.60, .16, .030), (.90, .74, .44))[i % 2], .7), None, (-.79 + .08 * i, 1.70, .66), (.078, .26, .014), (.45, 0, 0), .002)
    R.sheet_("s37_tickets.png", .60, .252, None, (-.55, 1.86, .94))
    N = [Zeez("nymph", .27, detail=0) for _ in range(6)]
    rl = cyl(mat("n_tkt", (.92, .62, .16), .7), None, (0, 0, 0), .12, .09, (0, PI / 2, 0), bevel=.004)
    tk = box(mat("n_tkt", (.92, .62, .16), .7), None, (0, 0, -9), (.09, .004, .16), bevel=.002)

    def anim(t, lt, u):
        for i, q in enumerate(N):
            x = -.20 + .30 * i - .30 * ease(seg(u, .55, .70))
            q.pose(t + i, (x, 1.45 + .05 * (i % 2), .02), -PI / 2 + .5 if i else -.3, stand=.75, wide=1.2, look=(-.3, .4), bob=.15, blink=(lt + .7 * i) % 2.5)
        rl.location = (.36, 1.86, .86)
        rl.rotation_euler = (-6 * ease(seg(u, .2, .5)), PI / 2, 0)
        k = ease(seg(u, .2, .5))
        g = ease(seg(u, .52, .70))
        tk.location = (lerp(.36, -.12, g), lerp(1.735, 1.42, g), lerp(.86 - .10 * k, .42, g))
        tk.scale.z = .16 * (.1 + .9 * k)
        bu(T, t, lt, b, .55, 2.35, -.35, z=.02, look=(-.7, -.7), wide=1.1, brow=.8, nod=.15, tilt=.10 * math.sin(3 * t), arms=(1.35, .8), blink=lt - 1.1)
        dolly(u, (.55, -.75, .70), (-.25, -.85, .95), (.05, 2.0, .72), (.0, 2.0, .72), 23, (-.05, .05))
        return {}
    return anim
