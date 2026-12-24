"""FILM 23, scene 6: the city of cells.

Lines: 0 B round houses! But... what does the snow do in the street? | 1 Z these houses are cells. And the water between them freezes. And that is allowed | 2 B allowed?! And when is it forbidden? | 3 Z if the ice gets into the house. Its needles tear everything |
4 B like the strawberry in my fridge! In went a strawberry, and out came soup. (squish) | 5 Z and the ice is thirsty. It drinks the water of the houses through the walls | 6 B thief! Stop him! | 7 Z and if it drinks all the water, the house falls in |
8 Z the sugar will stop it. It holds the water inside | 9 B hurry with the syrup! House by house! And do not forget the neighbours! (lamps) | 10 Z ice in the street, and syrup in the houses. The city is saved!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "National Park Service"), (3, 3, "National Park Service"), (5, 5, "University of Alaska"), (7, 8, "University of Alaska")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .36
    m1 = w(1) + (e(1) - w(1)) * .42
    m9 = w(9) + (e(9) - w(9)) * .55
    return [dict(t0=0, f=live(s_arrive)), dict(t0=m0, f=live(s_street)), dict(t0=w(1) - .3, f=live(s_cells)), dict(t0=m1, f=live(s_allowed)), dict(t0=w(2) - .3, f=live(s_forbid)), dict(t0=w(3) - .3, f=live(s_tear)), dict(t0=w(4) - .3, f=live(s_berry)), dict(t0=e(4) + .05, f=live(s_squish)),
            dict(t0=w(5) - .3, f=live(s_thirst)), dict(t0=w(6) - .3, f=live(s_thief)), dict(t0=w(7) - .3, f=live(s_fall)), dict(t0=w(8) - .3, f=live(s_hold)), dict(t0=w(9) - .3, f=live(s_hurry)), dict(t0=m9, f=live(s_next)), dict(t0=e(9) + .1, f=live(s_lamps)), dict(t0=w(10) - .2, f=live(s_saved))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


SYR = lambda es=.45: K.pbr("syr%d" % (es * 100), (.72, .27, .016), .08, coat=1., emit=(1, .30, .012), es=es * .42)


class House:
    """One round house, large: a clear skin that can wrinkle and shrink, a lamp inside (the nucleus), small furniture. set(t, shrink=0..1, fill=0..1 syrup, lit)."""

    def __init__(self, c=(0, 0, 0), r=1.2, seed=1, a=.20):
        self.c, self.r, self.seed = Vector(c), r, seed
        n, m = 90, 46
        self.n, self.m = n, m
        A_, B_ = np.meshgrid(np.linspace(0, 2 * PI, n, endpoint=False), np.linspace(.001, PI - .001, m), indexing="ij")
        self.d = np.stack([np.cos(A_) * np.sin(B_), np.sin(A_) * np.sin(B_), np.cos(B_)], -1)
        self.wr = np.array([[K.fbm(*(self.d[i, j] * 2.2 + seed), 4) for j in range(m)] for i in range(n)])
        sk = K.pbr("hsk%d" % seed, (.56, .80, .48), .06, coat=1., alpha=a, emit=(.4, .8, .36), es=.07)
        f = [(i * m + j, i * m + j + 1, ((i + 1) % n) * m + j + 1, ((i + 1) % n) * m + j) for i in range(n) for j in range(m - 1)]
        self.O = K.mesh("ho", np.zeros((n * m, 3)), f, sk, None)
        self.sy = K.pbr("hsy%d" % seed, (.72, .27, .016), .10, coat=1., alpha=.50, emit=(1, .30, .012), es=.14)
        self.F = K.mesh("ho", np.zeros((n * m, 3)), f, self.sy, None)
        X.thin(self.O, self.F)
        self.E = K.empty("he", c)
        self.mn = K.pbr("hnu%d" % seed, (.45, .12, .016), .4, coat=.6, emit=(1, .27, .02), es=.05)
        self.N = K.prim("uv_sphere", "ho", self.mn, self.E, loc=(0, .1 * r, .05 * r), radius=r * .28, segments=44, ring_count=28)
        self.G = []
        q = random.Random(seed)
        for i in range(7):
            b, h = i * .9 + .3, q.uniform(-.45, .35)
            col = ((.12, .34, .12), (.55, .26, .05), (.60, .46, .12))[i % 3]
            o = K.prim("uv_sphere", "ho", mat("hg%d" % (i % 3), col, .5, coat=.7, bump=.4, bscale=9), self.E, loc=(.58 * r * math.cos(b), .58 * r * math.sin(b), h * r), rot=(.4 * i, .3, b), scale=(.16 * r, .075 * r, .075 * r), segments=28, ring_count=18)
            self.G.append((o, o.location.copy()))
        self.L = K.light("POINT", (0, -.35 * r, .1 * r), 0, (1, .56, .16), .15, None, self.E)
        self.L.visible_glossy = False

    def set(self, t, shrink=0., fill=0., lit=.1, dent=None):
        k = 1 - .34 * shrink
        w = .018 * np.sin(3 * self.d[..., 0] + 2 * self.d[..., 2] + 1.7 * t) * (1 - shrink)
        R_ = self.r * (k + w - .62 * shrink * np.abs(self.wr) ** .8 * .9 + .10 * shrink)
        P = self.d * R_[..., None]
        P[..., 2] *= .92 * (1 - .28 * shrink)
        lo = -.80 * self.r
        P[..., 2] = np.maximum(P[..., 2] - .22 * self.r * shrink, lo)
        if dent is not None:
            c, a = dent
            dd = P - np.array(c)
            q = np.exp(-(dd ** 2).sum(-1) / (.22 * self.r) ** 2)
            P -= self.d * (q * a)[..., None]
        self.P = P
        self.O.data.vertices.foreach_set("co", (P + np.array(self.c)).astype(np.float32).ravel())
        self.O.data.update()
        top = lerp(lo - .02, 1.02 * self.r, fill)
        Q_ = P * .95
        Q_[..., 2] = np.minimum(Q_[..., 2], top + .03 * np.sin(4 * Q_[..., 0] + 3 * t) * (fill < .97))
        self.F.data.vertices.foreach_set("co", (Q_ + np.array(self.c)).astype(np.float32).ravel())
        self.F.data.update()
        self.F.hide_render = fill < .02
        next(x for x in self.mn.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = .03 + .32 * lit * (1 + .06 * math.sin(3 * t))
        self.L.data.energy = 42 * lit * self.r ** 2
        for i, (o, p) in enumerate(self.G):
            o.location = p * (1 - .40 * shrink) + Vector((0, 0, -.25 * shrink * self.r + .02 * math.sin(t * 1.4 + i)))
        self.N.location = (0, .1 * self.r, .05 * self.r - .25 * shrink * self.r)


class Keg:
    """A small barrel with a band of brass and amber at the bung."""

    def __init__(self, s=1.):
        E = self.E = K.empty("kg", (0, 0, 0))
        E.scale = (s,) * 3
        V.lathe("kg", [(0, -.17), (.11, -.17), (.145, 0), (.11, .17), (0, .17)], mat("kg_w", (.34, .17, .05), .6, coat=.2, bump=.8, bscale=12), E, n=44)
        for z in (-.11, .11):
            K.prim("torus", "kg", X.BRASS(), E, loc=(0, 0, z), major_radius=.130, minor_radius=.010, major_segments=44)
        K.prim("uv_sphere", "kg", SYR(.6), E, loc=(0, -.140, 0), scale=(.045, .02, .045), segments=20, ring_count=12)


def town(seed=1, k=1., **kw):
    X.inside(k)
    return X.City(seed=seed, **kw)


def ice_floor(x=1.0):
    """The street, already glass."""
    K.mesh("sf", [(-x, -1.6, .055), (x, -1.6, .055), (x, 16, .055), (-x, 16, .055)], [(0, 1, 2, 3)], K.pbr("sfi", (.40, .62, .46), .06, coat=1., bump=.25, bscale=2.5, col2=(.62, .76, .58), cscale=.8), None, smooth=False)


def s_arrive(S, T):
    """Round houses! The barrel boat shoots out of an amber pipe, skids along the street between glowing round houses and turns once round itself; Burghi's hat comes later."""
    C_ = town(1, 1.1)
    ice_floor()
    BT = K.empty("bt", (0, 0, 0))
    V.lathe("bt", [(0, -.28), (.36, -.28), (.46, -.02), (.42, .22), (.38, .22), (.41, -.02), (.32, -.22), (0, -.22)], mat("bt_w", (.32, .16, .05), .7, bump=1., bscale=9), BT, n=60)
    for z_, r in ((-.16, .425), (.10, .455)):
        K.prim("torus", "bt", X.BRASS(), BT, loc=(0, 0, z_), major_radius=r, minor_radius=.018, major_segments=60)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    n = 160
    D_ = W.Dots(n, (.86, .94, .74), .4, "sn")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(1.0, (0, 1.5, 1.2))

    def anim(t, lt, u):
        C_.set(t, .75, .35, .12, es=.9)
        k = 1 - (1 - seg(u, 0, .85)) ** 2.4
        y = lerp(9.5, .75, k)
        a = lerp(0, 2 * PI, k) + .0
        BT.location, BT.rotation_euler = (.35 * math.sin(3 * k), y, .36), (.10 * (1 - k), .12 * math.sin(6 * k), a)
        c, s = math.cos(a), math.sin(a)
        w_ = math.sin(lt * 9) * (1 - k)
        x0 = BT.location.x
        z.location, z.rotation_euler = (x0 - .19 * c - .04 * s, y - .19 * s + .04 * c, -.20), (0, 0, a + .1)
        zi(T, t, z, (.40, -.24, 1.40, .1, .3), (-.40, -.24, 1.35, .1, .3), 1, yaw=.1, pitch=.02, brows=.8, blink=lt - 1.2)
        bu(T, t, lt, b, x0 + .20 * c - .04 * s, y + .20 * s + .04 * c, a - .1, z=-.12, look=(.5 * math.sin(lt * 3), .1), wide=1, brow=1, tilt=.12 * w_, arms=(2.2, 2.2), blink=9)
        f = (r_[:, 0] + lt * 1.8) % 1
        q = (1 - k) * 1.6
        D_.set(np.column_stack([x0 + (r_[:, 1] - .5) * (.9 + 2 * f), y + .5 + 1.2 * f, .08 + 1.5 * f * r_[:, 2] - 1.4 * f * f * r_[:, 2]]), (.012 + .022 * r_[:, 3]) * (1 - f) * min(1, q) + 1e-6)
        cam((lerp(-.8, .55, ease(u)), lerp(-3.4, -2.6, u), lerp(2.2, 1.0, ease(u))), (lerp(.0, .05, u), 2.0, lerp(1.0, 1.0, u)), 20, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_street(S, T):
    """But what does the snow do in the street? Burghi skates helplessly over the glassy street, needles of ice as high as his knee grow left and right; he holds on to one: it breaks off."""
    C_ = town(2, 1.05)
    ice_floor()
    b = X.burghi()
    ic = X.ICE()
    NE = K.empty("ne", (0, 0, 0))
    K.prim("cone", "ne", ic, NE, loc=(0, 0, .34), radius1=.085, radius2=.004, depth=.70, vertices=6)
    A.key(1.05, (0, .6, 1.))

    def anim(t, lt, u):
        C_.set(t, .75, .55 + .15 * u, .12, es=.9)
        s = math.sin(lt * 7)
        x = lerp(-.65, .35, ease(seg(u, 0, .55))) + .04 * s
        k = seg(u, .55, .72)
        bu(T, t, lt, b, x, .55, lerp(-.45, .15, u), z=.055, look=(lerp(-.4, .45, seg(u, .4, .5)), lerp(-.45, -.35, k)), wide=1, brow=lerp(.6, 1, k), tilt=.16 * s * (1 - .7 * k), arms=(1.5 + .5 * s, lerp(1.4 - .4 * s, 1.75, k)), blink=lt - 2.2)
        bpy.context.view_layer.update()
        c = claw(1)
        NE.location = (.74, .42, .05) if k <= 0 else tuple(Vector((.74, .42, .05)).lerp(Vector((c.x, c.y - .02, c.z - .22)), ease(k)))
        NE.rotation_euler = (0, .10 + .20 * k + .1 * s * k, .3)
        cam((lerp(.85, -.45, ease(u)), lerp(-1.9, -1.65, u), lerp(.75, 1.1, u)), (lerp(-.15, .15, u), .6, lerp(.95, 1.05, u)), 21, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_cells(S, T):
    """These houses are cells. Ziad lays his palm on a round wall: the lamp inside, the nucleus, answers and brightens; its small inhabitants wave; behind it a thousand more go on into the depth."""
    C_ = town(3, 1.0, n=(9, 8), gap=1.9, street=2.2, y0=2.6)
    H = House((.55, 1.35, 1.0), 1.25, 1)
    K.prim("torus", "rg", K.pbr("x_crg", (.30, .52, .32), .3, coat=.8), None, loc=(.55, 1.35, .10), major_radius=.92, minor_radius=.09, major_segments=70)
    z = X.ziad((0, 0, 0), 0)
    A.key(.95, (-.3, .6, 1.2))

    def anim(t, lt, u):
        C_.set(t, .8, .15, .10, es=.9)
        k = ease(seg(u, .25, .5))
        H.set(t, 0, .0, .25 + .75 * k, (tuple(Vector((-.72, -.62, .32))), .07 * k))
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-.72, .55, 0), (0, 0, .35)
        zi(T, t, z, (lerp(.30, .50, k), lerp(-.25, -.12, k), lerp(1.05, 1.34, k), .0, -.1), (-.26, -.26, 1.05 + .01 * g, .2, .3), 1, yaw=.55, pitch=.0, brows=.7, blink=lt - 1.)
        cam((lerp(-1.3, .25, ease(u)), lerp(-1.9, -1.6, u), lerp(1.0, 1.35, u)), (lerp(-.2, .08, u), .9, lerp(1.12, 1.18, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_allowed(S, T):
    """The water between them freezes. And that is allowed. The camera sinks into the street: ferns and columns of ice grow up between the walls, bend round every house like hedges, and never touch; Ziad walks between them."""
    C_ = town(4, 1.0)
    ice_floor(.9)
    z = X.ziad((0, 0, 0), 0)
    ic = X.ICE()
    q = random.Random(6)
    N = []
    for i in range(60):
        s = -1 if i % 2 else 1
        y = -.4 + .17 * i
        E = K.empty("ib", (s * q.uniform(.60, .95), y, .05))
        E.rotation_euler = (q.uniform(-.2, .2), -s * q.uniform(.0, .3), q.uniform(0, 6))
        for j in range(3):
            l = q.uniform(.4, 1.1)
            K.prim("cone", "ib", ic, E, loc=(.07 * math.cos(2.1 * j), .07 * math.sin(2.1 * j), l * .45), rot=(.25 * math.sin(2.1 * j), .25 * math.cos(2.1 * j), 0), radius1=.055, radius2=.003, depth=l, vertices=6)
        N.append((E, y))
    A.key(.95, (0, 1.0, 1.1))

    def anim(t, lt, u):
        C_.set(t, .8, lerp(.2, 1., ease(u)), .10, es=.9)
        for E, y in N:
            E.scale = (max(.001, ease(seg(u * 13 - y, -1, 2.0))),) * 3
        w_ = lt * 5.5
        zy = lerp(3.4, 1.5, u)
        z.location, z.rotation_euler = (.05, zy, .055 + .012 * abs(math.sin(w_))), (0, 0, .05 * math.sin(w_))
        zi(T, t, z, (lerp(.32, .50, seg(u, .4, .6)), -.20, 1.10 + .02 * math.sin(w_), .1, .3), (lerp(-.32, -.50, seg(u, .4, .6)), -.20, 1.10 - .02 * math.sin(w_), .1, .3), 1, yaw=.25 * math.sin(lt * 1.4), pitch=.03, brows=.7, blink=lt - 1.3)
        cam((lerp(.45, -.25, ease(u)), lerp(-1.6, -1.1, u), lerp(2.0, .70, ease(u))), (.0, lerp(1.6, 2.0, u), lerp(.75, 1.0, u)), 20, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_forbid(S, T):
    """Allowed?! And when is it forbidden? Burghi, the broken ice needle in his claw, turns with a question... its point is a finger from the wall of a house; the lamp inside ducks."""
    C_ = town(5, 1.0, n=(9, 8), gap=1.9, street=2.2, y0=2.8)
    H = House((.95, 1.05, .95), 1.15, 2)
    b = X.burghi()
    ic = X.ICE()
    NE = K.empty("ne", (0, 0, 0))
    K.prim("cone", "ne", ic, NE, loc=(0, 0, .26), radius1=.060, radius2=.002, depth=.62, vertices=6)
    A.key(1.05, (-.2, .4, 1.1))

    def anim(t, lt, u):
        C_.set(t, .8, .7, .1, es=.9)
        k = ease(seg(u, .35, .55))
        s = math.sin(lt * 6)
        H.set(t, .0, 0, .9 - .5 * k)
        H.N.location = (.35 * k, .1 + .35 * k, .05 - .25 * k)
        bu(T, t, lt, b, -.50, .45, lerp(-.35, .35, k), z=.0, look=(lerp(-.3, .3, k), .1), wide=.7, brow=lerp(.9, .3, k), tilt=.06 * s, arms=(1.4, lerp(1.2, 1.65, k)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        c = claw(1)
        NE.location = c + Vector((0, -.03, .02))
        NE.rotation_euler = (lerp(.3, .1, k), lerp(-.3, 1.35, k) + .03 * s, 0)
        cam((lerp(-1.1, .15, ease(u)), lerp(-1.85, -1.6, u), lerp(1.25, 1.30, u)), (lerp(-.3, .10, u), .5, lerp(1.12, 1.12, u)), 22, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_tear(S, T):
    """If the ice gets into the house, its needles tear everything. Inside: a small round living room of the cell; the wall bulges, a crystal bursts through, a second, a third; the lamp swings, the furniture is cut; splinters."""
    K.world((.03, .06, .035), .9)
    n, m_ = 100, 50
    v, f = [], []
    R0 = 2.6
    for i in range(n):
        for j in range(m_):
            a, th = 2 * PI * i / n, PI * (j + .02) / (m_ - .96)
            v.append((R0 * math.cos(a) * math.sin(th), 1.0 + R0 * math.sin(a) * math.sin(th), 1.35 + .85 * R0 * math.cos(th)))
    f = [(i * m_ + j, i * m_ + j + 1, ((i + 1) % n) * m_ + j + 1, ((i + 1) % n) * m_ + j) for i in range(n) for j in range(m_ - 1) if math.sin(2 * PI * (i + .5) / n) * math.sin(PI * (j + .5) / m_) > -.62]
    K.mesh("rm", v, f, K.pbr("rmw", (.20, .34, .15), .35, coat=.8, bump=.5, bscale=3, sss=.1, emit=(.20, .5, .15), es=.06, col2=(.12, .26, .14), cscale=1.5), None)
    LM = K.empty("lm", (0, 1.1, 3.2))
    K.tube("lm", [(0, 0, 0), (0, 0, -1.0)], .015, X.BRASS(), LM)
    nu = K.pbr("nu", (.5, .2, .03), .4, coat=.6, emit=(1, .46, .06), es=.95)
    K.prim("uv_sphere", "lm", nu, LM, loc=(0, 0, -1.35), radius=.36, segments=48, ring_count=30)
    LL = K.light("POINT", (0, 0, -1.9), 120, (1, .62, .22), .25, None, LM)
    G = []
    for i in range(9):
        a = i * .7
        c = ((.12, .34, .12), (.55, .26, .05), (.60, .46, .12))[i % 3]
        o = K.prim("uv_sphere", "fu", mat("fu%d" % (i % 3), c, .5, coat=.7, bump=.4, bscale=9), None, loc=(1.5 * math.cos(a), 1.0 + .9 * math.sin(a), .35 + .7 * (i % 3) * .8), rot=(.4 * i, .3, a), scale=(.30, .14, .14), segments=36, ring_count=22)
        G.append((o, o.location.copy()))
    ic = X.ICE()
    N = []
    for i, (p, d, l) in enumerate((((-2.3, 1.2, 1.9), (1, -.1, -.25), 2.6), ((2.2, 1.6, .8), (-1, -.15, .20), 2.3), ((-1.2, 2.6, 2.9), (.5, -.7, -.8), 2.4), ((1.0, 2.9, 2.5), (-.25, -1, -.45), 2.2), ((-1.8, .3, .1), (.8, .2, .7), 1.9))):
        E = K.empty("tn", p)
        E.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler()
        K.prim("cone", "tn", ic, E, loc=(0, 0, l * .5), radius1=.26, radius2=.004, depth=l, vertices=6)
        for j in range(4):
            K.prim("cone", "tn", ic, E, loc=(.14 * math.cos(1.6 * j), .14 * math.sin(1.6 * j), l * .22), rot=(.35 * math.sin(1.6 * j), .35 * math.cos(1.6 * j), 0), radius1=.09, radius2=.003, depth=l * .5, vertices=6)
        N.append((E, Vector(p), Vector(d).normalized(), l, .10 + .15 * i))
    n2 = 260
    D_ = W.Dots(n2, (.86, .95, .74), .5, "sh")
    r_ = np.random.default_rng(2).random((n2, 4))
    K.light("AREA", (0, -2.0, 3.2), 70, (.6, 1, .7), 1.4, (0, 1, 1)).visible_glossy = False

    def anim(t, lt, u):
        P_ = []
        for E, p, d, l, t0 in N:
            k = seg(u, t0, t0 + .09)
            E.location = p - d * l * (1 - ease(k)) * 1.05
            P_.append((k, p))
        sw = sum(math.exp(-4 * max(0, u - t0) * 6) * (u > t0) for *_, t0 in N)
        LM.rotation_euler = (.12 * math.sin(lt * 7) * sw, .30 * math.sin(lt * 6) * min(1.2, sw + .2), 0)
        LL.data.energy = 120 * (1 - .75 * seg(u, .55, .95)) * (1 - .5 * (math.sin(lt * 37) > .7) * seg(u, .3, .5))
        for i, (o, p) in enumerate(G):
            f_ = seg(u, .12 + .08 * i, .5 + .08 * i)
            o.location = (p.x, p.y, max(.16, p.z - 2.2 * f_ * f_) if i % 2 else p.z + .03 * math.sin(lt * 3 + i))
            o.rotation_euler.x = .4 * i + 3 * f_ * (i % 2)
        i_ = (np.arange(n2) % 5)
        t0 = np.array([a[4] for a in N])[i_]
        f = np.clip((u - t0) / .30, 0, 1)
        C0 = np.array([a[1] + a[2] * .3 for a in N])[i_]
        V0 = np.array([a[2] for a in N])[i_] * (1.0 + 1.4 * r_[:, :1]) + 1.6 * (r_[:, 1:4] - .5)
        Q_ = C0 + V0 * f[:, None]
        Q_[:, 2] -= 1.6 * f ** 2
        D_.set(Q_, (.010 + .022 * r_[:, 0]) * (f > 0) * (f < 1) + 1e-6)
        sh = .02 * math.sin(lt * 55) * min(1, sw)
        cam((lerp(.9, -.7, ease(u)) + sh, lerp(-1.4, -.95, u), lerp(1.0, 1.55, u)), (lerp(-.1, .1, u), 1.2, 1.35 + sh), 18, roll=lerp(-.10, .10, u) + sh)
        return {}
    return anim


def berry(par=None, s=1.):
    """A strawberry with a sad face; key 0 = plump, 1 = soup. Returns (E, set(k))."""
    E = K.empty("sb", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, m = 70, 40
    a_, b_ = np.meshgrid(np.linspace(0, 2 * PI, n, endpoint=False), np.linspace(0, 1, m), indexing="ij")
    f = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + j + 1, i * m + j + 1) for i in range(n) for j in range(m - 1)]
    rd = K.pbr("sb_r", (.56, .055, .012), .22, coat=1., sss=.12, bump=.15, bscale=12)
    O = K.mesh("sb", np.zeros((n * m, 3)), f, rd, E)
    sd = mat("sb_s", (.78, .55, .16), .5)
    SE = []
    for i in range(60):
        a, h = i * 2.399, .06 + .84 * ((i * .618) % 1)
        SE.append((K.prim("uv_sphere", "sb", sd, E, scale=(.008, .008, .013), segments=10, ring_count=6), a, h))
    LV = []
    for i in range(6):
        l = X.leaf(E, (0, 0, .5), .095, 2, rot=(0, .35, i * PI / 3), seed=1, stalk=False)
        LV.append(l)
    st = K.tube("sb", [(0, 0, .48), (.01, 0, .56), (.04, 0, .62)], .012, mat("sb_g", (.12, .30, .04), .6), E)
    EY = [K.prim("uv_sphere", "sb", X.CREAM() if j < 2 else X.INK(), E, scale=(.040, .018, .048) if j < 2 else (.018, .010, .022), segments=22, ring_count=14) for j in range(4)]
    MO = K.tube("sb", [(0, 0, 0)] * 5, .007, X.INK(), E)

    def prof(h, k):
        r = .235 * math.sin(PI * min(1, .04 + h * .92)) ** .62 * (.72 + .42 * h)
        z = .50 * h
        r2 = .50 * (1 - h) ** .5 * (1 + .0 * h) if h < .97 else .06
        return lerp(r, r2 if h > .001 else .47, k), lerp(z, .012 + .05 * h ** .7, k)

    def set_(k, t=0.):
        w = 1 + .10 * k * np.sin(5 * a_ + .7) + .06 * k * np.sin(9 * a_)
        PR = np.array([prof(h, k) for h in np.linspace(0, 1, m)])
        r, z = PR[:, 0][None, :] * w, np.repeat(PR[:, 1][None, :], n, 0)
        O.data.vertices.foreach_set("co", np.stack([r * np.cos(a_), r * np.sin(a_), z], -1).astype(np.float32).ravel())
        O.data.update()
        for o, a, h in SE:
            r1, z1 = prof(h, k)
            r1 *= 1 + .10 * k * math.sin(5 * a + .7) + .06 * k * math.sin(9 * a)
            o.location = (r1 * math.cos(a), r1 * math.sin(a), z1 + .003)
        for i, l in enumerate(LV):
            l.location = (.07 * math.cos(i * PI / 3), .07 * math.sin(i * PI / 3), lerp(.505, .075, k))
        st.location = (0, 0, lerp(0, -.43, k))
        for j, o in enumerate(EY):
            q = -1 if j % 2 else 1
            o.location = (q * .070, lerp(-.218 if j < 2 else -.236, -.26, k), lerp(.31, .055, k))
            o.rotation_euler = (lerp(0, -1.2, k), 0, 0)
        A.pts(MO, [(.045 * (i - 2) / 2, lerp(-.232, -.335, k), lerp(.225 - .016 * ((i - 2) / 2) ** 2, .035, k)) for i in range(5)])
    set_(0)
    return E, set_


def s_berry(S, T):
    """Like the strawberry in my fridge! Burghi pulls a small round fridge on wheels out of his belly flap, opens it: light and fog fall out; on a plate a frosty strawberry in the best mood."""
    C_ = town(6, 1.0, n=(9, 7), gap=1.9, street=2.4, y0=3.0)
    b = X.burghi()
    FR = K.empty("fr0", (.62, .55, .0))
    cr = K.pbr("frg", (.12, .34, .22), .25, coat=1.)
    for x, sx, y, sy in ((-.33, .025, 0, .25), (.33, .025, 0, .25), (0, .33, .25, .025)):
        K.prim("cube", "fg", cr, FR, loc=(x, y, .72), scale=(sx, sy, .55), size=2, bevel=.02)
    for z_ in (.17, 1.27):
        K.prim("cube", "fg", cr, FR, loc=(0, 0, z_), scale=(.355, .275, .035), size=2, bevel=.03)
    for q in (-1, 1):
        K.prim("cylinder", "fg", X.INK(), FR, loc=(q * .24, -.1, .07), rot=(0, PI / 2, 0), radius=.07, depth=.05, vertices=30)
    K.prim("cube", "fg", K.pbr("frs", (.80, .92, .74), .05, coat=1., alpha=.4), FR, loc=(0, 0, .62), scale=(.31, .22, .010), size=2)
    DO = K.empty("do", (.355, -.26, .72), FR)
    K.prim("cube", "fg", cr, DO, loc=(-.355, -.02, 0), scale=(.345, .03, .54), size=2, bevel=.03)
    K.prim("cylinder", "fg", X.BRASS(), DO, loc=(-.62, -.08, .05), radius=.014, depth=.24, vertices=20)
    LL = K.light("POINT", (0, -.05, 1.12), 0, (.80, 1, .82), .08, None, FR)
    B_, sb = berry(FR, .95)
    B_.location = (0, -.02, .635)
    K.prim("cylinder", "fg", X.CREAM(), FR, loc=(0, -.02, .632), radius=.24, depth=.014, vertices=50)
    fz = W.Dots(150, (.90, .95, .82), .4, "fo")
    r_ = np.random.default_rng(3).random((150, 4))
    A.key(1.05, (0, .4, 1.1))

    def anim(t, lt, u):
        C_.set(t, .8, .7, .1, es=.9)
        k = ease(seg(u, .20, .42))
        s = math.sin(lt * 7)
        DO.rotation_euler.z = 1.9 * k
        LL.data.energy = 9 * k
        sb(0)
        B_.rotation_euler = (0, .10 * s * k, .12 * s)
        B_.location.z = .640 + .03 * abs(s) * k
        bu(T, t, lt, b, -.38, .50, .30, look=(.5, -.25), wide=.5, brow=.8, tilt=.05 * s, arms=(1.2, lerp(1.7, 1.45, k)), blink=lt - 1.3)
        f = (r_[:, 0] + lt * .7) % 1
        D = np.column_stack([.62 + .6 * (r_[:, 1] - .5), .25 - .7 * f, .62 + .45 * r_[:, 2] - .75 * f * f])
        fz.set(D, (.010 + .016 * r_[:, 3]) * k * np.sin(PI * f) + 1e-6)
        cam((lerp(-.85, .35, ease(u)), lerp(-1.75, -1.40, u), lerp(1.20, 1.10, u)), (lerp(-.05, .30, u), .4, lerp(1.0, .92, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_squish(S, T):
    """In went a strawberry, out came soup. Close: the thawing strawberry on the plate; its smile sinks, it sinks after it... squish: a red puddle with two eyes and a leaf hat."""
    C_ = town(7, .9, n=(9, 7), gap=1.9, street=2.4, y0=3.0)
    B_, sb = berry(None, 1.)
    B_.location = (0, .2, .93)
    K.prim("cylinder", "pl", X.CREAM(), None, loc=(0, .2, .91), radius=.62, depth=.03, vertices=80, bevel=.012)
    K.prim("torus", "pl", K.pbr("plg", (.10, .34, .20), .3, coat=1.), None, loc=(0, .2, .925), major_radius=.60, minor_radius=.016, major_segments=80)
    K.prim("cylinder", "pl", X.WALN(), None, loc=(0, .2, .86), radius=.80, depth=.07, vertices=80, bevel=.02)
    K.tube("pl", [(0, .2, .85), (0, .2, 0)], .08, X.WALN(), None)
    D_ = W.Dots(60, (.60, .07, .015), .1, "sq")
    r_ = np.random.default_rng(3).random((60, 4))
    A.key(1.05, (0, .2, 1.1))

    def anim(t, lt, u):
        C_.set(t, .8, .7, .1, es=.9)
        k = ease(seg(u, .10, .42)) * .16 + .84 * ease(seg(u, .42, .60))
        k = min(1, k + .05 * math.sin(20 * (u - .6)) * math.exp(-9 * (u - .6)) * (u > .6))
        sb(k)
        B_.scale = (1 + .03 * math.sin(lt * 30) * (.1 < u < .45),) * 3
        f = seg(u, .50, .80)
        a = 6.28 * r_[:, 0]
        v = .4 + .5 * r_[:, 1]
        D_.set(np.column_stack([v * f * np.cos(a), .2 + v * f * np.sin(a), .97 + 1.3 * f * r_[:, 2] - 1.5 * f * f]), (.008 + .012 * r_[:, 3]) * (0 < f < 1) + 1e-6)
        cam((lerp(-.55, .30, ease(u)), lerp(-1.25, -1.0, u), lerp(1.35, 1.55, u)), (.0, .15, lerp(1.17, 1.03, ease(seg(u, .4, .7)))), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim


def thief(s=1.):
    """The ice as a figure: a tall crystal with a mask-dark brow, small eyes and a drinking straw."""
    E = K.empty("th", (0, 0, 0))
    E.scale = (s,) * 3
    ic = K.pbr("thi", (.46, .72, .56), .06, coat=1., bump=.15, bscale=4, alpha=.80, sss=.2, emit=(.25, .6, .4), es=.10)
    K.prim("cone", "th", ic, E, loc=(0, 0, .72), radius1=.30, radius2=.05, depth=1.30, vertices=6)
    for i, (a, l, t_) in enumerate(((.4, .8, .35), (2.3, .7, .42), (3.6, .9, .30), (5.2, .62, .5))):
        K.prim("cone", "th", ic, E, loc=(.22 * math.cos(a), .22 * math.sin(a), l * .45), rot=(-t_ * math.sin(a), t_ * math.cos(a), 0), radius1=.12, radius2=.008, depth=l, vertices=6)
    for q in (-1, 1):
        K.prim("uv_sphere", "th", X.CREAM(), E, loc=(q * .075, -.165, .88), scale=(.052, .035, .046), segments=24, ring_count=16)
        K.prim("uv_sphere", "th", X.INK(), E, loc=(q * .070, -.198, .87), scale=(.020, .012, .022), segments=16, ring_count=10)
        o = K.prim("cube", "th", X.INK(), E, loc=(q * .078, -.185, .945), rot=(0, q * .35, 0), scale=(.062, .012, .013), size=2)
    return E


def s_thirst(S, T):
    """And the ice is thirsty. A tall crystal with small eyes slides up to a house, puts a long straw to the wall and sucks: silver water climbs the straw; it grows fatter, the house grows smaller, its lamp dim."""
    C_ = town(8, 1.0, n=(9, 7), gap=1.9, street=2.6, y0=3.2)
    H = House((.75, 1.0, .95), 1.15, 3)
    TH = thief(1.)
    ST = K.tube("sw", [(0, 0, 0)] * 5, .028, K.pbr("swg", (.80, .92, .70), .05, coat=1., alpha=.35), None)
    WA = [K.prim("uv_sphere", "wa", K.pbr("wam", (.62, .86, .66), .05, coat=1., emit=(.5, .9, .6), es=.45), None, radius=.034, segments=18, ring_count=12) for _ in range(9)]
    A.key(1.0, (0, .6, 1.))

    def anim(t, lt, u):
        C_.set(t, .75, .8, .1, es=.8)
        k = ease(seg(u, .30, 1.0))
        a = ease(seg(u, .0, .24))
        H.set(t, .85 * k, 0, .9 - .7 * k)
        g = math.sin(lt * 9)
        TH.location = (lerp(-1.6, -.82, a), .55, .02)
        TH.rotation_euler = (0, .10 * (1 - a) + .02 * g * (u > .28), .45)
        w_ = 1 + .55 * k + .03 * g * (u > .28)
        TH.scale = (w_, w_, 1 + .22 * k)
        bpy.context.view_layer.update()
        p0 = TH.matrix_world @ Vector((.02, -.20, .74))
        i = np.argmin(((H.P + np.array(H.c) - np.array([p0.x + .2, p0.y, 1.05])) ** 2).sum(-1))
        p1 = Vector(H.P.reshape(-1, 3)[i] + np.array(H.c)) + Vector((.05, 0, 0))
        q = ease(seg(u, .16, .30))
        p1 = p0.lerp(p1, q)
        C2 = [p0.lerp(p1, f) + Vector((0, -.10 * math.sin(PI * f), .16 * math.sin(PI * f))) for f in np.linspace(0, 1, 5)]
        A.pts(ST, [tuple(p) for p in C2])
        for j, o in enumerate(WA):
            f = 1 - ((j / 9 + lt * .8) % 1)
            o.location = p0.lerp(p1, f) + Vector((0, -.10 * math.sin(PI * f), .16 * math.sin(PI * f)))
            o.hide_render = u < .30
        cam((lerp(-1.1, .45, ease(u)), lerp(-2.1, -1.85, u), lerp(1.25, 1.05, u)), (lerp(-.35, .02, u), .7, lerp(.95, .92, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_thief(S, T):
    """Thief! Stop him! Burghi, a whistle between his teeth, races round a corner after the crystal; the ice slips on its own ice, straw high; two workers with nets come from the other side."""
    C_ = town(9, 1.05)
    ice_floor()
    b = X.burghi()
    TH = thief(1.0)
    K.tube("sw", [(0, -.2, .74), (.15, -.35, .95), (.25, -.35, 1.30)], .022, K.pbr("swg", (.80, .92, .70), .05, coat=1., alpha=.5), TH)
    D_ = [X.Drop((0, 0, 0), 0, .8, cap=True) for _ in range(2)]
    n = 120
    P_ = W.Dots(n, (.86, .94, .74), .4, "sn")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(1.05, (0, 1.0, 1.))

    def anim(t, lt, u):
        C_.set(t, .75, .8, .1, es=.8)
        y = lerp(5.6, 1.1, u ** .9)
        s = math.sin(lt * 9)
        TH.location = (.28 * math.sin(lt * 4), y - .55, .06)
        TH.rotation_euler = (.0, .22 * math.sin(lt * 4 + 1), .3 * math.sin(lt * 4))
        bx = -.45 + .25 * math.sin(lt * 3)
        bu(T, t, lt, b, bx, y + 1.0, .12 * s, z=.055, look=(.2, -.1), wide=.9, brow=-.9, tilt=.10 * s, arms=(2.3 + .2 * s, 1.75), blink=9)
        for i, d in enumerate(D_):
            d.E.location.x, d.E.location.y = .62 + .16 * i + .1 * s * (i - .5), y + 1.6 + 1.0 * i
            d.E.rotation_euler.z = -.05
            d.set(t, talk=.8 * abs(math.sin(lt * 8 + i)), look=(-.3, .1), L=(.38, -.2, .85 + .1 * s), R=(-.36, -.2, .82 - .1 * s), walk=lt * 16 + i)
        f = (r_[:, 0] + lt * 2.0) % 1
        P_.set(np.column_stack([TH.location.x + (r_[:, 1] - .5) * (.6 + f), y - .3 + .9 * f, .07 + .8 * f * r_[:, 2] * (1 - f)]), (.010 + .018 * r_[:, 3]) * (1 - f))
        cam((lerp(.75, -.55, ease(u)), lerp(.9, -1.75, u ** .9), lerp(.55, 1.0, u)), (0, y, lerp(.85, .95, u)), 20, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_fall(S, T):
    """If it drinks all the water, the house falls in. The wrinkled house sinks into itself like an old balloon; the lamp inside flickers and lies on its side; Ziad catches the leaning door."""
    C_ = town(10, .9, n=(9, 7), gap=1.9, street=2.6, y0=3.2)
    H = House((.45, 1.0, .95), 1.15, 4, .34)
    z = X.ziad((0, 0, 0), 0)
    A.key(.9, (0, .6, .9))

    def anim(t, lt, u):
        C_.set(t, .55, .85, .1, es=.7)
        k = ease(u)
        H.set(t, lerp(.55, 1.28, k), 0, (.35 - .3 * k) * (1 - .8 * (math.sin(lt * 23) > .4)))
        g = math.sin(lt * 2)
        q = ease(seg(u, .1, .4))
        z.location, z.rotation_euler = (-.98, .42, 0), (0, 0, .50)
        zi(T, t, z, (lerp(.28, .46, q), lerp(-.26, -.30, q), lerp(1.05, lerp(1.30, 1.02, k), q), .0, .1), (-.26, -.28, 1.05 + .01 * g, .2, .3), 1, yaw=.40, pitch=lerp(.05, .15, k), brows=lerp(.5, .1, u), blink=lt - 1.)
        cam((lerp(.95, -.45, ease(u)), lerp(-1.9, -1.65, u), lerp(1.35, 1.10, u)), (lerp(.05, -.10, u), .7, lerp(.98, .90, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_hold(S, T):
    """The sugar will stop it. It holds the water inside. A worker plugs a keg into the wall: amber streams in and rises; inside small sugar cubes with arms take round water drops by the hand; the house swells smooth, the lamp glows; outside the crystal sucks at its straw: nothing."""
    C_ = town(11, 1.0, n=(9, 7), gap=1.9, street=2.8, y0=3.4)
    H = House((.10, 1.0, .98), 1.22, 5, .16)
    kg = Keg(1.5)
    d = X.Drop((-1.30, .35, 0), .9, .95)
    TH = thief(.85)
    m_ = K.pbr("x_sug", (.86, .80, .60), .75, coat=.2, bump=1.0, bscale=30, sss=.35)
    wa = K.pbr("wam", (.40, .72, .52), .05, coat=1., emit=(.4, .8, .5), es=.25)
    PR = []
    q = random.Random(4)
    for i in range(9):
        E = K.empty("pr", (0, 0, 0))
        X.cube(E, .13, (0, 0, 0), m=m_)
        for j in range(2):
            s = -1 if j else 1
            K.prim("uv_sphere", "pr", wa, E, loc=(s * .19, 0, .02), radius=.062, segments=24, ring_count=16)
            K.tube("pr", [(s * .06, -.04, 0), (s * .11, -.07, .03), (s * .145, -.05, .02)], .010, X.INK(), E)
            K.prim("uv_sphere", "pr", X.INK(), E, loc=(s * .022, -.068, .018), radius=.009, segments=10, ring_count=8)
        a = i * 2.4
        PR.append((E, Vector((.70 * math.cos(a) * (.5 + .5 * (i % 3) / 2), -.42 - .25 * abs(math.sin(a)), -.55 + 1.05 * i / 9)), q.uniform(0, 6)))
    A.key(1.0, (0, .6, 1.))

    def anim(t, lt, u):
        C_.set(t, .8, .8, .15, es=.9)
        k = ease(seg(u, .12, .75))
        H.set(t, .8 * (1 - k), k, .15 + .85 * k)
        next(x for x in H.sy.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Alpha"].default_value = .30
        kg.E.location, kg.E.rotation_euler = (-.98, .55, .62), (0, PI / 2 + .1, 0)
        d.set(t, talk=.2, look=(.6, .1), bob=.4, L=(.22, -.42, .60), R=(-.18, -.44, .58))
        for E, p, ph in PR:
            f = ease(seg(k * 1.25 - (p.z + .55) * .9, .05, .3))
            E.location = Vector(H.c) + p * (.6 + .4 * k) + Vector((.03 * math.sin(lt * 2 + ph), 0, .03 * math.sin(lt * 1.6 + ph)))
            E.rotation_euler = (0, .25 * math.sin(lt * 1.8 + ph), .2 * math.sin(lt + ph))
            E.scale = (max(.001, f),) * 3
        g = math.sin(lt * 14)
        TH.location, TH.rotation_euler = (1.62, .45, .02), (0, .03 * g, -.5)
        TH.scale = (.85 * (1 - .10 * abs(g)), .85, .85)
        cam((lerp(-1.25, .50, ease(u)), lerp(-1.95, -1.6, u), lerp(1.15, 1.05, u)), (lerp(-.30, .22, u), .7, lerp(1.0, .98, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hurry(S, T):
    """Hurry with the syrup! House by house! Burghi on a crate directs the traffic, two flags of leaf; workers roll kegs past him in both directions; one keg takes him along."""
    C_ = town(12, 1.1)
    b = X.burghi()
    D_ = [X.Drop((0, 0, 0), 0, .85, cap=i % 3 != 1) for i in range(5)]
    KG = [Keg(1.9) for _ in range(5)]
    K.prim("cube", "cr", X.WALN(), None, loc=(0, .9, .22), scale=(.36, .30, .22), size=2, bevel=.02)
    FL = [X.leaf(None, (0, 0, 0), .17, i) for i in (0, 2)]
    A.key(1.1, (0, .6, 1.2))

    def anim(t, lt, u):
        C_.set(t, lerp(.4, .7, u), .8, lerp(.05, .5, u), es=1.)
        s, c = math.sin(lt * 7), math.cos(lt * 3.5)
        bu(T, t, lt, b, 0, .95, .25 * c, z=.44, look=(.7 * c, -.15), wide=.9, brow=.4, tilt=.08 * s, arms=(1.5 + .9 * max(0, s), 1.5 + .9 * max(0, -s)), blink=lt - 2.)
        bpy.context.view_layer.update()
        for i, (l, q) in enumerate(zip(FL, (-1, 1))):
            l.location = claw(q) + Vector((q * .07, -.03, .13))
            l.rotation_euler = (PI / 2, -PI / 2 + q * .5, 0)
        for i, (d, k_) in enumerate(zip(D_, KG)):
            sd = 1 if i % 2 else -1
            f = ((lt * .42 + i * .37) % 1.6) / 1.6
            x = sd * lerp(-3.0, 3.0, f)
            y = .10 if sd > 0 else .42
            y -= .55
            d.E.location.x, d.E.location.y = x, y + .12
            d.E.rotation_euler.z = sd * PI / 2 - sd * .25
            d.set(t, talk=.3 * abs(math.sin(lt * 7 + i)), look=(0, .1), L=(.2, -.40, .55), R=(-.2, -.40, .55), walk=lt * 12 + i)
            k_.E.location = (x + sd * .56, y, .27)
            k_.E.rotation_euler = (PI / 2, sd * lt * 5, 0)
        cam((lerp(-1.2, .8, ease(u)), lerp(-2.9, -2.5, u), lerp(1.7, 1.05, u)), (0, .6, lerp(1.10, 1.15, u)), 21, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_next(S, T):
    """And do not forget the neighbours! A chain of hands over the roofs: from worker to worker a keg flies over the round houses; under each flight a house goes amber."""
    C_ = town(13, 1.05, n=(7, 6), gap=2.0, street=.0, y0=2.0)
    P = sorted(C_.C, key=lambda c: c[0].location.y)[:14]
    P = sorted(P, key=lambda c: c[0].location.x)
    top = [(c[0].location.x, c[0].location.y, c[0].location.z + c[3] * .90) for c in P[::2]][:7]
    D_ = [X.Drop(p, 0, .72, cap=i % 2 == 0) for i, p in enumerate(top)]
    KG = [Keg(1.2) for _ in range(3)]
    A.key(1.0, (0, 2.0, 1.6))

    def anim(t, lt, u):
        C_.set(t, .5 + .3 * u, .8, .0, es=1.)
        n = len(top)
        g = lt * 2.3
        for (E, m, s, r, p, d_) in C_.C:
            i = min(range(n), key=lambda j: abs(top[j][0] - E.location.x))
            f = ease(seg(g - i * 1.0, .2, 1.4))
            s.scale = (r * .94 * max(.02, f ** .5),) * 2 + (r * .86 * max(.02, f),)
            s.location.z = -r * .80 * (1 - f) * .9
        for j, k_ in enumerate(KG):
            f = (g - 1.6 * j) % (n + 1.5)
            i = int(f)
            if i < n - 1:
                a, b_ = Vector(top[i]), Vector(top[i + 1])
                q = f - i
                k_.E.location = a.lerp(b_, q) + Vector((0, -.12, .80 + .75 * 4 * q * (1 - q) * .5))
                k_.E.rotation_euler = (0, 6.28 * q, .3)
            else:
                k_.E.location = (0, 0, -9)
        for i, d in enumerate(D_):
            nr = min((abs((g - 1.6 * j) % (n + 1.5) - i) for j in range(3)))
            h = 1.05 if nr < .35 else .72
            d.set(t, talk=.6 * abs(math.sin(lt * 8 + i)), look=(.5 * math.sin(lt * 4 + i), .5), bob=.6, L=(.20, -.18, h), R=(-.20, -.18, h))
        cam((lerp(-2.2, 1.4, ease(u)), lerp(-1.6, -1.3, u), lerp(1.7, 2.3, u)), (lerp(-1.0, .7, ease(u)), 2.4, lerp(1.45, 1.45, u)), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_lamps(S, T):
    """Taps open; low over the frozen street: round lamps light up amber, one after the other, house after house, away into the depth, and the ice hedges begin to glitter gold."""
    C_ = town(14, .75)
    ice_floor()

    def anim(t, lt, u):
        C_.set(t, lerp(.03, 1., ease(seg(u, .05, .9))), 1., lerp(.0, 1., ease(seg(u, .0, .85))), es=1.15)
        cam((lerp(.35, -.15, ease(u)), lerp(-1.7, .8, ease(u)), lerp(.45, 1.15, u)), (0, lerp(3., 6., u), lerp(.85, .95, u)), 19, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_saved(S, T):
    """Ice in the street, and syrup in the houses. The city is saved! From above: a honeycomb of amber lamps in a net of white; Ziad and Burghi on a roof, workers throw their caps."""
    C_ = town(15, .9, n=(11, 9), gap=1.75, street=.0, y0=1.9)
    P = min(C_.C, key=lambda c: math.hypot(c[0].location.x, c[0].location.y - 1.9))
    h = P[0].location.z + P[3] * .90
    x0, y0 = P[0].location.x, P[0].location.y
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    Q_ = sorted(C_.C, key=lambda c: math.hypot(c[0].location.x - x0, c[0].location.y - y0))[1:7]
    D_ = [X.Drop((c[0].location.x, c[0].location.y, c[0].location.z + c[3] * .90), .25 * (x0 - c[0].location.x), .7, cap=False) for c in Q_]
    CP = [K.prim("cylinder", "cp", X.RUST(), None, radius=.10, depth=.055, vertices=36, bevel=.012) for _ in Q_]
    A.key(1.05, (0, 1.6, 2.))

    def anim(t, lt, u):
        C_.set(t, 1.1, 1., 1., es=1.05)
        s = math.sin(lt * 5)
        z.location, z.rotation_euler = (x0 - .24, y0, h), (0, 0, .12)
        zi(T, t, z, (.30, -.24, 1.15, .1, .3), (-.42, -.18, 1.55 + .03 * s, .1, .3), 1, yaw=.1, pitch=.05, brows=.9, blink=lt - 1.4)
        bu(T, t, lt, b, x0 + .26, y0, -.15, z=h, look=(-.2, .2), wide=.5, brow=1, tilt=.07 * s, arms=(2.2 + .2 * s, 2.2 - .2 * s), blink=lt - 1.)
        for i, (d, c) in enumerate(zip(D_, CP)):
            f = (lt * .7 + i * .23) % 1
            d.set(t, talk=.8, look=(0, .9), bob=1., L=(.26, -.1, 1.0), R=(-.26, -.1, 1.0))
            c.location = (d.E.location.x, d.E.location.y, d.z0 + .72 + 2.6 * f * (1 - f))
            c.rotation_euler = (6.28 * f, 0, 3 * f)
        cam((lerp(-1.6, .9, ease(u)), lerp(-1.6, -3.0, ease(u)), lerp(2.5, 4.2, ease(u))), (lerp(.0, .0, u), lerp(1.9, 2.6, u), lerp(1.85, 1.15, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim
