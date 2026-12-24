"""FILM 36, scene 14: a road without lamps.

Lines: 0 Z and now Burghi... I'll put out the lamps | 1 B why? I'm afraid of the dark! | 2 Z scientists estimate that around us now... ten thousand travellers! | 3 B what?! and I have one book! | 4 Z all of them nearer than Neptune, they pass in silence | 5 B will they crash into us?! | 6 Z don't fear. space is very, very wide | 7 B and how do we see one of them from close by? | 8 Z a craft will stand in space and wait for a new traveller | 9 B a policeman who never sleeps! just like me!"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import radar as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from radar import Mumu, Radar, Round, Siren, Ticket, Trail, key, road
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_off)), dict(t0=w(1) - .3, f=live(s_afraid)), dict(t0=w(2) - .3, f=live(s_tenk)), dict(t0=w(3) - .3, f=live(s_book1)),
            dict(t0=w(4) - .3, f=live(s_silent)), dict(t0=w(5) - .3, f=live(s_crash)), dict(t0=w(6) - .3, f=live(s_wide)), dict(t0=w(7) - .3, f=live(s_howsee)),
            dict(t0=w(8) - .3, f=live(s_wait)), dict(t0=w(9) - .3, f=live(s_never))]


class Crowd:
    """Many small stones that drift slowly, each with a faint honey edge. set(t, k)."""

    def __init__(self, n=420, seed=5, box_=((-6, 6), (3.2, 26), (-.2, 7)), s=(.03, .10), es=.30, v=.12):
        r = np.random.default_rng(seed)
        self.n = n
        self.p = np.stack([r.uniform(a, b, n) for a, b in box_], -1)
        self.v = np.stack([r.uniform(.4, 1.3, n) * r.choice([-1, 1], n), r.uniform(-.5, .5, n), r.uniform(-.25, .25, n)], -1) * v
        self.sz = r.uniform(*s, n) * (1 + 1.5 * r.random(n) ** 6)
        self.w = r.uniform(-.8, .8, (n, 3))
        self.a = r.uniform(0, 6, (n, 3))
        self.ph = r.random(n)
        sh = []
        b = np.array([(-1, 0, 0), (1, 0, 0), (0, -.45, 0), (0, .45, 0), (0, 0, -.34), (0, 0, .34), (.55, -.32, .2), (-.5, .3, -.22), (.5, .25, .22), (-.55, -.3, .18)])
        self.b = b * np.array((1, .8, .8))
        import mathutils
        bm = __import__("bmesh").new()
        for q in self.b:
            bm.verts.new(q)
        __import__("bmesh").ops.convex_hull(bm, input=bm.verts)
        bm.verts.index_update()
        self.b = np.array([q.co[:] for q in bm.verts])
        self.f = [[q.index for q in f.verts] for f in bm.faces]
        bm.free()
        m = K.pbr("q_crw%d" % int(es * 100), (.30, .115, .045), .85, emit=(1, .42, .10), es=es)
        k = len(self.b)
        self.o = K.mesh("crw", np.zeros((n * k, 3)), [[i * k + j for j in f] for i in range(n) for f in self.f], m, None, smooth=False)

    def set(self, t, k=1.):
        p = self.p + self.v * t
        c, s = np.cos(self.a + self.w * t), np.sin(self.a + self.w * t)
        b = self.b[None] * (self.sz * (self.ph < k))[:, None, None]
        x, y, z = b[..., 0], b[..., 1], b[..., 2]
        x, y = x * c[:, 2:3] - y * s[:, 2:3], x * s[:, 2:3] + y * c[:, 2:3]
        x, z = x * c[:, 1:2] + z * s[:, 1:2], -x * s[:, 1:2] + z * c[:, 1:2]
        A.put(self.o, (np.stack([x, y, z], -1) + p[:, None]).reshape(-1, 3))
        return p


def dim(k=1., tgt=(0, 2.6, 1.)):
    a = K.light("AREA", (-2.2, -.8, 2.4), 34 * k, (.45, 1, .82), 1., tgt)
    b = K.light("AREA", (2.2, 3.8, 2.0), 46 * k, (1, .66, .30), .6, tgt)
    a.visible_glossy = b.visible_glossy = False


def s_off(S, T):
    """I'll put out the lamps: a brass main switch as tall as Ziad; he pulls it down: along the road one street lamp after the other goes out, towards us; last the great one."""
    ST = O.stars(1000, 101, 70, 1.5, up=True)
    road()
    ky = [K.light("AREA", (-2.4, -1.2, 2.9), 80, (1, .84, .58), 1., (0, 2.4, 1.)), K.light("AREA", (2.8, .8, 1.9), 34, (.45, 1, .78), 1., (0, 2.4, 1.))]
    for l_ in ky:
        l_.visible_glossy = False
    dim(.8)
    HD, SP = [], []
    for i in range(7):
        for s in (-1, 1):
            x, y = s * (1.9 + .12 * i) + .3, 15.0 - 1.75 * i
            cyl(R.IRON(), None, (x, y, 1.2), .04, 2.4)
            m = K.pbr("q_lo%d" % i, (.3, .2, .08), .2, emit=(1, .64, .24), es=6)
            ball(m, None, (x, y, 2.45), (.13,) * 3)
            if s < 0:
                HD.append(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
            l_ = K.light("POINT", (x, y - .1, 2.2), 60, (1, .66, .28), .1)
            l_.visible_glossy = False
            SP.append((l_, i))
    z = R.ziad((-.75, 2.8, 0), .60)
    box(R.IRON(), None, (.05, 2.95, .62), (.46, .16, 1.24), bevel=.02)
    box(R.CREAM(), None, (.05, 2.865, .72), (.34, .01, .60), bevel=0)
    LV = K.empty("lvr", (.05, 2.84, .72))
    cyl(R.GOLD(), LV, (0, -.10, .22), .022, .44)
    ball(R.TERRA(), LV, (0, -.10, .46), (.055,) * 3)
    cyl(R.GOLD(), LV, (0, -.04, 0), .06, .10, (PI / 2, 0, 0))

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .40, .52))
        a = lerp(-.35, 2.5, k)
        LV.rotation_euler = (0, a, 0)
        for i, s in enumerate(HD):
            s.default_value = 6 * (u < .52 + .055 * i) + .02
        for l_, i in SP:
            l_.data.energy = 60 * (u < .52 + .055 * i)
        q = 1 - .93 * ease(seg(u, .88, .93))
        for l_, e in zip(ky, (80, 34)):
            l_.data.energy = e * q
        h = Vector((.05 + .46 * math.sin(a), 2.66, .72 + .46 * math.cos(a)))
        zi(T, t, z, (h.x * .98, h.y - 2.80 + .02, h.z, .3, .1), (-.36, -.22, 1.02, .9, 0), 1, yaw=.25, pitch=.05 - .06 * k, brows=.5, blink=lt - 1.5)
        dolly(u, (.55, -.75, 1.10), (-.10, -.95, 1.35), (.0, 3.4, 1.12), (.05, 3.6, 1.18), 21, (.04, -.05))
        return {}
    return anim


def s_afraid(S, T):
    """I'm afraid of the dark! only two white eyes in black; then a match: Burghi clings to a traffic cone."""
    P.air("blk36", .35)
    dim(.35)
    b = R.burghi()
    R.cone((.38, 1.95, .02), 1.7)
    mt = K.empty("mtc", (0, 0, 0))
    cyl(O.WOOD(1), mt, (0, 0, 0), .007, .16)
    fl = ball(glow("w_ofl", (1, .46, .06), 9), mt, (0, 0, .11), (.018, .018, .04))
    lp = K.light("POINT", (0, 0, 0), 0, (1, .62, .24), .04)
    lp.visible_glossy = False
    for s in (-1, 1):
        o = bpy.data.objects["b_eye.%d" % s]
    wt = K.light("AREA", (0, .6, 1.3), 5, (.8, 1, .85), .3, (0, 2.2, 1.12))
    wt.visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .38, .42)
        q = k * (1 + .10 * math.sin(17 * t) + .06 * math.sin(31 * t))
        mt.location = (-.42, 1.80, 1.00)
        fl.scale = (.018 * q + 1e-5, .018 * q + 1e-5, .042 * q + 1e-5)
        lp.location, lp.data.energy = (-.42, 1.72, 1.15), 34 * q
        sh = math.sin(38 * t) * .008
        bu(T, t, lt, b, .0 + sh, 2.25, .08, z=.02, look=(.9 * math.sin(3.1 * t), .1), wide=1.5, brow=-.95, tilt=.04 * math.sin(3 * t), arms=(1.55, 1.15), blink=lt - .6)
        dolly(u, (.30, -.40, 1.10), (-.20, -.25, 1.15), (.0, 2.2, 1.0), (.0, 2.2, 1.04), 23, (.05, -.05))
        return {}
    return anim


def s_tenk(S, T):
    """Around us now: ten thousand travellers! first black; then edges of honey light up, near and far, more and more, until the whole night is full of small slow stones; Ziad and Burghi very small below."""
    P.air("blk36", .7)
    ST = O.stars(500, 102, 70, 1.0, up=True)
    road("nit36", .55)
    dim(1.3, (0, 4.4, 1.))
    C = Crowd(900, 5, ((-9, 9), (4.8, 30), (.4, 11)), (.045, .13), .55)
    z = R.ziad((-.55, 4.4, 0), .30)
    b = R.burghi()

    def anim(t, lt, u):
        ST(t)
        C.set(lt, seg(u, .22, .92) ** 1.6 * 1.02)
        zi(T, t, z, (.55, -.10, 1.50, .4, 0), (-.55, -.10, 1.50, .4, 0), ease(seg(u, .25, .5)), yaw=.2 * math.sin(.8 * t), pitch=-.25, brows=.8, blink=lt - 3.)
        bu(T, t, lt, b, .55, 4.5, .1, z=.02, look=(.6 * math.sin(1.2 * t), .9), wide=.8 + .8 * seg(u, .3, .6), brow=.5, tilt=.10 * math.sin(1.1 * t), arms=(1.0, 1.0), blink=9)
        dolly(u, (.35, -.35, .85), (-.35, -1.35, 1.15), (.05, 5, 1.45), (.0, 5, 2.35), 20, (.03, -.04))
        return {}
    return anim


def s_book1(S, T):
    """What?! and I have one book! he holds a book as small as a matchbox; behind him the stones queue to the horizon."""
    P.air("blk36", .8)
    ST = O.stars(400, 103, 70, 1.0, up=True)
    road("nit36", .6)
    dim(1.7, (0, 2.2, 1.))
    K.light("AREA", (-1.6, .2, 2.2), 45, (1, .84, .58), .7, (0, 2.2, 1.)).visible_glossy = False
    b = R.burghi()
    r = np.random.default_rng(6)
    Q = [Mumu(("cigar", "cake", "stone")[i % 3], .22 + .10 * r.random(), seed=i + 3) for i in range(16)]
    bk = K.empty("bkk", (0, 0, 0))
    box(K.pbr("q_cov", (.33, .10, .025), .5, coat=.5), bk, (0, 0, 0), (.13, .035, .17), bevel=.006)
    box(R.CREAM(), bk, (.004, 0, 0), (.125, .025, .162), bevel=0)

    def anim(t, lt, u):
        ST(t)
        for i, m in enumerate(Q):
            y = 3.0 + .75 * i
            m.set((.80 + .55 * math.sin(.45 * i + .3) + .06 * i, y, .62 + .05 * i + .06 * abs(math.sin(4 * t + i))), .5 * t + i)
        bk.location, bk.rotation_euler = (-.42, 1.80, .92 + .03 * math.sin(9 * t)), (0, .15 * math.sin(5 * t), .3)
        k = math.sin(2.2 * t)
        bu(T, t, lt, b, -.12, 2.15, .10 + .15 * k, z=.02, look=(.9 * k, -.1), wide=1.4, brow=-.9, tilt=.06 * math.sin(9 * t), arms=(1.5, 1.2 + .6 * abs(math.sin(7 * t))), blink=lt - 1.4)
        dolly(u, (-.35, -.65, 1.05), (.25, -.75, 1.45), (.05, 2.6, .98), (.15, 3, .92), 21, (.05, -.06))
        return {}
    return anim


def s_silent(S, T):
    """All nearer than Neptune, they pass in silence: from high above: the whole roundabout with all its lanes, through it in every direction slow honey specks."""
    P.air("blk36", .8)
    ST = O.stars(900, 104, 70, 1.3)
    Q = Round((0, 9, -1.2), 1.25, 420)
    C = Crowd(900, 8, ((-8, 8), (1.6, 17), (-1.6, 1.5)), (.018, .045), 1.0, .22)
    n = 900 * 6
    TL = W.Dots(n, (1, .56, .16), .8, "tls")
    f = np.tile(np.arange(1, 7), 900)
    idx = np.repeat(np.arange(900), 6)

    def anim(t, lt, u):
        ST(t)
        Q.set(.5 * t)
        p = C.set(lt)
        v = C.v / np.linalg.norm(C.v, axis=1)[:, None]
        TL.set(p[idx] - v[idx] * (.05 + .035 * f)[:, None], .0065 * (1 - f / 7.5))
        dolly(u, (-.95, .9, 1.9), (.75, .3, 2.6), (.05, 8, -.55), (.0, 8, -.75), 22, (.10, -.05))
        return {}
    return anim


def s_crash(S, T):
    """Will they crash into us?! Burghi under a cooking pot and behind an umbrella; a stone floats past at walking pace, he follows it with the umbrella."""
    P.air("nit36", .75)
    ST = O.stars(600, 105, 70, 1.2, up=True)
    road("nit36", .75)
    key(.75)
    dim(1.)
    b = R.burghi(hat=False)
    pt = K.empty("pot", (0, .05, .30), bpy.data.objects["b_head"])
    pt.scale, pt.rotation_euler = (1.28,) * 3, (-.14, .08, 0)
    V.lathe("pot", [(.25, -.02), (.262, .0), (.25, .20), (.23, .22), (0, .22)], R.IRON(), pt, n=60)
    for s in (-1, 1):
        K.tube("pot", [(s * .25, 0, .10), (s * .34, 0, .13), (s * .34, 0, .06), (s * .25, 0, .04)], .012, R.IRON(), pt)
    UM = K.empty("umb", (0, 0, 0))
    q = np.linspace(0, 1, 9)
    V.lathe("umb", [(.58 * a, .26 * (1 - a * a)) for a in q] + [(.58 * a, .26 * (1 - a * a) - .012) for a in q[::-1]], K.pbr("q_umb", (.50, .13, .03), .7, coat=.2), UM, n=10)
    cyl(R.IRON(), UM, (0, 0, -.18), .012, .85)
    m = Mumu("cigar", .36, seed=9)

    def anim(t, lt, u):
        ST(t)
        x = lerp(-1.9, 1.9, u)
        m.set((x, 1.95 + .55 * (x / 1.9) ** 2 - .15, 1.45 + .05 * math.sin(2 * t)), .5 * t)
        a = max(-1.1, min(1.1, 1.0 * x))
        UM.scale = (.72,) * 3
        UM.location = (.30 + .32 * math.sin(a), 2.05, .92)
        UM.rotation_euler = (.95, .9 * math.sin(a), 0)
        bu(T, t, lt, b, .0 + .006 * math.sin(36 * t), 2.55, .25 * a, z=-.06, look=(.9 * math.sin(a), .4), wide=1.4, brow=-.9, tilt=.10 * math.sin(a), arms=(1.35, 1.35), blink=9)
        dolly(u, (.35, -.95, 1.15), (-.30, -.85, 1.25), (.0, 2.4, 1.10), (.0, 2.4, 1.12), 21, (-.05, .05))
        return {}
    return anim


def s_wide(S, T):
    """Don't fear, space is very wide: Ziad puts one grain of sand on his finger; the camera flies back: floor, road, town, plain... he and the grain vanish in a huge empty dark."""
    P.air("blk36", .9)
    ST = O.stars(1300, 106, 90, 1.7, up=True)
    box(K.pbr("q_wdf", (.028, .085, .070), .35, bump=.15, bscale=2, coat=.4), None, (0, 40, -.05), (160, 160, .1))
    key(1.1, (0, 2.6, 1.1))
    dim(.8)
    z = R.ziad((0, 2.6, 0), .10)
    g = ball(glow("q_grn", (1, .66, .22), 6), None, (0, 0, 0), (.018,) * 3)
    lp = K.light("POINT", (0, 0, 0), 5, (1, .66, .28), .02)
    lp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        p = Vector((.20, 2.10, 1.42 + .01 * math.sin(2 * t)))
        g.location, lp.location = p, p + Vector((0, -.06, .05))
        zi(T, t, z, (.22, -.42, 1.33, .2, .1), (-.36, -.20, 1.02, .9, 0), 1, yaw=.10, pitch=.05, brows=.5, blink=lt - 1.)
        k = ease(seg(u, .30, 1.))
        q = k ** 1.9
        cam((lerp(.10, 1.2, k), lerp(.75, -16, q), lerp(1.45, 7.5, q)), (lerp(.08, .0, k), 2.6 + 6 * q, lerp(1.40, 2.6, q)), 26, roll=.03 * math.sin(2 * k))
        return {}
    return anim


def s_howsee(S, T):
    """And how do we see one from close by? Burghi has tied three spyglasses together; the end hangs down like a tired elephant's trunk... he props it with a broom."""
    P.air("nit36", .85)
    ST = O.stars(700, 107, 70, 1.3, up=True)
    road("nit36", .8)
    key(.95)
    dim(.9)
    b = R.burghi()
    SG = []
    par = None
    for i in range(4):
        e = K.empty("spy", (0, 0, 0))
        e.parent = par
        c = [K.pbr("q_ts0", (.03, .24, .18), .3, coat=.8), K.pbr("q_ts1", (.50, .13, .03), .3, coat=.8), R.SAFF(), K.pbr("q_ts0", (.03, .24, .18), .3, coat=.8)][i]
        cyl(c, e, (.21, 0, 0), .050 + .014 * i, .40, (0, PI / 2, 0))
        cyl(R.GOLD(), e, (.40, 0, 0), .060 + .014 * i, .05, (0, PI / 2, 0))
        SG.append(e)
        par = e

    def anim(t, lt, u):
        ST(t)
        dr = ease(seg(u, .30, .75))
        SG[0].location, SG[0].rotation_euler = (.02, 1.93, 1.14), (0, -.15 + .10 * dr, -.10)
        for i in (1, 2, 3):
            SG[i].location = (.42, 0, 0)
            SG[i].rotation_euler = (0, (.05 + .42 * dr) + .06 * math.sin(3 * t - i) * dr, 0)
        bu(T, t, lt, b, -.40, 2.2, .45, z=.02, look=(.8, .1 - .6 * dr), wide=1. + .3 * dr, brow=.9 - 1.6 * dr, tilt=.08, yaw=.2, arms=(.6, 1.7), blink=lt - 1.)
        dolly(u, (.45, -.95, 1.05), (.05, -.80, 1.15), (.20, 2.3, 1.02), (.25, 2.3, .98), 21, (-.05, .05))
        return {}
    return anim


def s_wait(S, T):
    """A craft will stand in space and wait: a small brass craft with folded sails hangs still, one warm window; two small sisters beside it; slowly it opens one eye when a speck comes from the dark."""
    P.air("blk36", 1.)
    ST = O.stars(1200, 108, 60, 1.4)
    key(1.1, (0, 3.2, 1.2))
    dim(1., (0, 3.2, 1.2))
    E = K.empty("ci", (.05, 3.2, 1.15))
    sk, pn = K.pbr("q_hst", (.55, .46, .30), .28, metal=.7, bump=.15, bscale=18), K.pbr("q_pnl", (.02, .13, .12), .15, coat=1.)
    box(sk, E, (0, 0, 0), (.62, .56, .50), bevel=.03)
    for s in (-1, 1):
        cyl(R.IRON(), E, (s * .42, 0, 0), .02, .3, (0, PI / 2, 0))
        for i in range(3):
            box(pn, E, (s * (.72 + .36 * i), 0, 0), (.33, .02, .52), bevel=.004)
            box(R.GOLD(), E, (s * (.72 + .36 * i), -.012, 0), (.33, .012, .015), bevel=0)
    V.lathe("dsc", [(0, 0), (.14, .02), (.27, .10), (.27, .112), (.13, .035), (0, .012)], R.CREAM(), E, n=60).location = (0, 0, .28)
    cyl(R.GOLD(), E, (0, 0, .44), .010, .24)
    H_ = K.empty("ce", (0, -.29, .02))
    H_.parent = E
    ring(R.GOLD(), H_, (0, 0, 0), .165, .026, (PI / 2, 0, 0))
    g = K.pbr("q_cee", (.10, .07, .03), .06, coat=1., emit=(1, .60, .18), es=1.6)
    ball(g, H_, (0, .02, 0), (.15, .05, .15))
    LD = []
    for s in (-1, 1):
        l_ = box(R.IRON(), H_, (0, -.045, 0), (.31, .012, .155), bevel=.004)
        LD.append((l_, s, l_.scale.z))
    SI = []
    for x, z_ in ((-1.05, .62), (1.15, .55)):
        e = K.empty("sis", (x, 3.5, z_))
        box(sk, e, (0, 0, 0), (.20, .20, .20), bevel=.015)
        for s in (-1, 1):
            box(pn, e, (s * .24, 0, 0), (.24, .012, .16), bevel=.003)
        ball(glow("q_sse", (1, .60, .18), 3), e, (0, -.10, 0), (.035, .015, .035))
        SI.append(e)
    m = Mumu("stone", .16, seed=11)
    lp = K.light("POINT", (.05, 2.5, 1.2), 0, (1, .64, .24), .1)
    lp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .48, .68))
        E.rotation_euler = (.04 * math.sin(.8 * t), .05 * math.sin(.6 * t), .22 * math.sin(.4 * t) + .15)
        for l_, s, z0 in LD:
            l_.location.z = s * (.078 + .15 * k)
            l_.scale.z = z0 * (1 - .85 * k)
        lp.data.energy = 16 * k
        for i, e in enumerate(SI):
            e.location.z = (.62, .55)[i] + .05 * math.sin(1.1 * t + 2 * i)
            e.rotation_euler = (.1 * math.sin(t + i), .2 * math.sin(.5 * t + i), .3 * math.sin(.7 * t + i))
        m.set((lerp(2.8, .95, seg(u, .3, 1.)), lerp(12, 2.6, seg(u, .3, 1.)), lerp(3.6, 1.80, seg(u, .3, 1.))), .6 * t)
        dolly(u, (-.65, -.65, 1.30), (.40, -.45, 1.20), (0, 3.2, 1.15), (.10, 3.2, 1.22), 23, (.06, -.05))
        return {}
    return anim


def s_never(S, T):
    """A policeman who never sleeps, just like me! he stands to attention, chest out; the eyes close; he sleeps standing, whistles in his sleep; the small craft in the sky closes and opens its eye."""
    P.air("nit36", .95)
    ST = O.stars(800, 109, 70, 1.4, up=True)
    road("nit36", .9)
    key(1.05)
    b = R.burghi()
    s_ = ball(glow("q_wss", (1, .66, .24), 5), None, (1.5, 9, 3.6), (.09,) * 3)

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .50, .66))
        s = math.sin(2 * PI * lt / 1.9)
        s_.scale = (.09, .09, .09 * (.15 + .85 * (math.sin(2.4 * t) > -.7)))
        bu(T, t, lt, b, .0, 2.2, .05, z=.05 - .03 * k + .015 * s * k, look=(0, .3 - .8 * k), wide=1.1 - .8 * k, brow=.8 * (1 - k), tilt=(.18 + .05 * s) * k, nod=.16 * k - .06 * (1 - k), arms=(.25, 2.75 - 2.5 * k), blink=.09 if k > .6 else 9)
        dolly(u, (.35, -.60, .85), (-.25, -.45, 1.15), (.0, 2.3, 1.10), (.05, 2.3, 1.08), 22, (-.05, .05))
        return {}
    return anim
