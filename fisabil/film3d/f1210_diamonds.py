"""FILM 12, scene 10: Neptune, perhaps a rain of diamonds, and the word that opens the secret.

Lines: 0 B Neptune! I read that it rains diamonds! | 1 Z perhaps. In its depths, where nobody arrives | 2 B and how did they know? | 3 Z they struck a piece of plastic with a strong laser. And very small diamonds appeared | 4 B plastic became diamonds?! Where is my lunch box? |
5 Z they were too small for you to see | 6 B I will open my umbrella upside down, and collect the diamonds! | 7 Z stop! What did you say? | 8 B I said: an umbrella upside down... collects the rain! | 9 Z Burghi! You have solved the secret!
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_laser",)
SOURCES = [(1, 1, "SLAC, Stanford"), (3, 3, "SLAC, Stanford")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_neptune)), dict(t0=w(1) - .3, f=live(s_perhaps)), dict(t0=w(1, 1) - .3, f=live(s_depth)), dict(t0=w(2) - .3, f=live(s_how)), dict(t0=w(3) - .3, f=live(s_laser)), dict(t0=w(3, 5) - .3, f=live(s_small)), dict(t0=w(4) - .3, f=live(s_plastic)),
            dict(t0=w(4, 3) - .3, f=live(s_lunch)), dict(t0=w(5) - .3, f=live(s_toosmall)), dict(t0=w(6) - .3, f=live(s_collect)), dict(t0=w(7) - .3, f=live(s_stop)), dict(t0=w(8) - .3, f=live(s_said)), dict(t0=w(9) - .3, f=live(s_solved))]


def deep(k=1., key=(-2.6, -3.6, 2.8), rays=True):
    """The deep of Neptune: teal above, black below; broad soft shafts of light."""
    K.world((.004, .030, .036), 1)
    G.H_.gradient((0, 60, -50), (330, 150), [(0, (.001, .006, .010)), (.28, (.004, .05, .065)), (.46, (.012, .17, .20)), (.7, (.03, .36, .38)), (1, (.05, .50, .50))], 1.)
    K.light("SUN", (0, 0, 9), 2.0 * k, (.55, 1., .92), .05, None).rotation_euler = (-.35, .45, 0)
    K.light("AREA", key, 120 * k, (1, .88, .66), 1.7, (0, 0, 1.2)).visible_glossy = False
    K.light("AREA", (2.8, 2.6, 2.4), 95 * k, (.25, .95, .90), 1.5, (0, 0, 1.2)).visible_glossy = False
    if rays:
        m = K.beam_mat("ry", (.10, .55, .52), .10, 1.6)
        for i, (x, y, a) in enumerate(((-9, 26, .18), (-2, 34, .06), (6, 28, -.12), (13, 36, -.22))):
            o = K.prim("cone", "ry", m, None, loc=(x, y, 6), rot=(0, a, 0), radius1=3.2, radius2=1.4, depth=44, vertices=40, end_fill_type="NOTHING")
            o.visible_shadow = False


class Gems:
    """Falling diamonds: cut stones that turn and blink. set(t, v, avoid point, radius)."""

    def __init__(self, n=70, box=((-4.5, 4.5), (-.8, 9), (-2, 5)), r=(.03, .085), seed=1):
        q = np.random.default_rng(seed)
        self.n, self.box = n, np.array(box, float)
        self.P, self.r, self.w = q.uniform(0, 1, (n, 3)), q.uniform(*r, n), q.uniform(-2, 2, (n, 3))
        self.O = []
        p = diamond()
        p.hide_render = True
        for i in range(n):
            o = bpy.data.objects.new("gm", p.data)
            K.link(o)
            o.visible_shadow = False
            self.O.append(o)
        self.sp = W.Dots(n, (.94, 1, .96), 9., "spk")
        self.X = np.zeros((n, 3))

    def set(self, t, v=.8, keep=None):
        lo, hi = self.box[:, 0], self.box[:, 1]
        z = (self.P[:, 2] - t * v / (hi[2] - lo[2]) * (.8 + .4 * self.P[:, 0])) % 1
        X = np.stack([lo[0] + self.P[:, 0] * (hi[0] - lo[0]), lo[1] + self.P[:, 1] * (hi[1] - lo[1]), lo[2] + z * (hi[2] - lo[2])], 1)
        k = np.clip(np.minimum(z, 1 - z) * 12, 0, 1)
        if keep is not None:
            k = k * keep(X)
        self.X = X
        for o, p, r, w, s in zip(self.O, X, self.r, self.w, k):
            o.location, o.rotation_euler, o.scale = p, tuple(w * t + w * 3), (max(1e-4, r * s),) * 3
        b = np.clip(np.sin(t * 5 * self.w[:, 0] + self.w[:, 1] * 9) - .82, 0, 1) * 5
        self.sp.set(X + (0, -1, .3) * self.r[:, None], self.r * .22 * b * k)


def diamond(par=None, r=1., col=(.72, .96, .94), es=.10):
    """A cut stone, radius 1."""
    n = 16
    v = [(0, 0, -.92)]
    for R0, z, o in ((1., 0, 0), (1., .06, 0), (.80, .26, .5), (.56, .38, 0)):
        v += [(R0 * math.cos(2 * PI * (i + o) / n), R0 * math.sin(2 * PI * (i + o) / n), z) for i in range(n)]
    f = [(0, 1 + (i + 1) % n, 1 + i) for i in range(n)]
    for a in range(3):
        for i in range(n):
            f.append((1 + a * n + i, 1 + a * n + (i + 1) % n, 1 + (a + 1) * n + (i + 1) % n, 1 + (a + 1) * n + i))
    f.append(tuple(1 + 3 * n + i for i in range(n)))
    o = K.mesh("gem", v, f, K.pbr("gem", col, .02, .55, emit=(.25, .80, .78), es=es, coat=1., alpha=.96), par, smooth=False)
    o.scale = (r,) * 3
    return o


def s_neptune(S, T):
    """Neptune! I read that it rains diamonds! The teal world turns below with its white feather clouds; he hangs head first over the rail with a book, a jeweller's glass on his eye."""
    R.space(1., sun=(.5, .9))

    def nep(c):
        s = .6 * math.sin(c.z * 9 + 1.2 * K.fbm(c.x * 2, c.y * 2, c.z * 3, 3)) + K.fbm(c.x * 2, c.y * 2, c.z * 9, 4)
        a = TB.mix((.006, .14, .20), (.03, .44, .48), seg(s, -1.1, 1.1))
        w = seg(K.fbm(c.x * 2.2 + 4, c.y * 2.2, c.z * 15, 5), .30, .62)
        return (*TB.mix(a, (.86, .97, .92), .8 * w), .05 + .5 * seg(-c.x * .55 - c.y * .6 + c.z * .35, -.35, .6))
    B = R.ball((3.0, 30, -5.5), 12, nep, name="nep", seg_=320, glow=.7, air=(.06, .55, .60))
    H = R.Ship((0, 0, 0))
    b = R.burghi()
    BK = K.empty("bk", (0, 0, 0))
    for s in (-1, 1):
        K.prim("cube", "bk", K.pbr("prt", R.VERM, .6), BK, loc=(s * .125, .012, 0), rot=(0, 0, s * .22), scale=(.125, .010, .16), size=2, bevel=.005)
        K.prim("cube", "bk", R.PAPER(), BK, loc=(s * .120, -.010, 0), rot=(0, 0, s * .22), scale=(.112, .014, .145), size=2)
    G_ = diamond(BK, .05)
    G_.location = (.12, -.035, .03)
    G_.rotation_euler.x = -1.2

    def anim(t, lt, u):
        H.set(t)
        B.rotation_euler.z = lt * .05
        s = T.amp(t, "B")
        place(b, -.45, -.50, .05 * abs(math.sin(lt * 6)), .35)
        C.act(t, s, look=(.2, lerp(-.6, .3, seg(lt, .9, 1.2))), wide=.7, brow=.9, tilt=.10 * math.sin(lt * 5), arms=(2.6 + .2 * math.sin(lt * 9), 1.85), blink=lt - 1.0)
        R.hold(b, BK, 1, (-.05, -.10, .12), (-.35, .06 * math.sin(lt * 4), .1))
        cam((lerp(-1.7, .2, ease(u)), lerp(-3.8, -3.2, u), lerp(1.8, 1.5, u)), (lerp(.0, .25, u), 0, 1.22), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_perhaps(S, T):
    """Perhaps. Ziad weighs it with one hand, this way, that way."""
    deep()
    GE = Gems(26, box=((-5, 5), (4, 10), (-2, 5)), r=(.03, .06), seed=2)
    H = R.Ship((0, 0, 0))
    z = R.ziad((.06, -.35, 0), 0)

    def anim(t, lt, u):
        GE.set(t, .6)
        H.set(t)
        w = math.sin(lt * 6)
        hands(z, HANG, ((.40, -.40, 1.20, -.4 + .7 * w, .3), (-.38, -.12, 1.0, .2, .5)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=.10 * w, blink=lt - .6)
        S3.wear(z)
        cam((lerp(.6, .1, u), lerp(-2.5, -2.3, u), lerp(1.4, 1.5, u)), (.05, 0, 1.42), 22, roll=.05 * w)
        return {}
    return anim


def s_depth(S, T):
    """In its depths, where nobody arrives. We let the ship go and sink, faster, past layer after layer, teal, deep teal, black; the little lamp far above us is a star; and there the first splinters of light drift by."""
    deep(.8)
    H = R.Ship((0, 7, 0), .6)
    GE = Gems(110, box=((-5, 5), (1, 12), (-17, -7)), r=(.04, .13), seed=3)
    BU = W.Dots(200, (.30, .85, .82), .5, "bu")
    q = np.random.default_rng(5)
    P = np.stack([q.uniform(-5, 5, 200), q.uniform(0, 10, 200), q.uniform(-14, 4, 200)], 1)
    BU.set(P, q.uniform(.006, .022, 200))
    L = K.light("AREA", (0, -2, -10), 90, (.5, 1., .92), 2., (0, 5, -12))
    L.visible_glossy = False

    def anim(t, lt, u):
        H.set(t)
        GE.set(t, .5)
        k = u ** 1.3
        c = lerp(1.2, -11.5, k)
        cam((lerp(-1.6, .8, u), lerp(-3.0, -2.2, u), c), (0, 7, c + lerp(1.4, .6, k)), 20, roll=lerp(-.15, .12, ease(u)))
        return {}
    return anim


def qmark(n=64):
    """Points along an Arabic question mark (mirrored), 2 units tall."""
    P = []
    for i in range(n - 8):
        k = i / (n - 9)
        if k < .72:
            a = lerp(.95 * PI + .15, -.62 * PI, k / .72)
            P.append((.55 * math.cos(a), .95 + .52 * math.sin(a)))
        else:
            g = (k - .72) / .28
            P.append((lerp(-.20, 0, min(1, g * 2)), lerp(.47, -.18, g)))
    for i in range(8):
        a = 2 * PI * i / 8
        P.append((.09 * math.cos(a), -.55 + .09 * math.sin(a)))
    return [(-x, z) for x, z in P]


def s_how(S, T):
    """And how did they know? He writes a big question mark with bubbles into the dark, a claw on his hip."""
    deep()
    b = R.burghi()
    GE = Gems(40, box=((-5, 5), (2, 9), (-2, 5)), seed=4)
    P = np.array(qmark(64)) * .30
    BU = W.Dots(64, (.98, .62, .10), .7, "qm")

    def anim(t, lt, u):
        s = T.amp(t, "B")
        GE.set(t, .6)
        place(b, -.35, 0, .05 * math.sin(lt * 2), .30)
        C.act(t, s, look=(.7, .3), wide=.6, brow=.4, yaw=.15, tilt=.10, arms=(1.0, 2.0 + .3 * math.sin(lt * 5)), blink=lt - .9)
        X = np.stack([.66 + P[:, 0], -.45 + 0 * P[:, 0], 1.46 + P[:, 1]], 1)
        BU.set(X + .008 * np.sin(lt * 5 + np.arange(64)[:, None]), np.where(np.arange(64) / 64 < seg(lt, .05, .8), .024, 0))
        cam((lerp(.8, .1, ease(u)), lerp(-3.0, -2.7, u), lerp(1.2, 1.35, u)), (.12, 0, 1.32), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_laser(S, T):
    """They struck a piece of plastic with a strong laser. A dark hall of pipes and brass; a piece of clear plastic no bigger than a stamp in a holder; two threads of green-white light, and for a blink everything is white."""
    K.world((.010, .016, .015), 1)
    G.H_.gradient((0, 14, -5), (50, 24), [(0, (.01, .03, .03)), (.4, (.06, .22, .19)), (1, (.005, .02, .02))], 1.)
    K.prim("cube", "fl", K.pbr("mtl", (.14, .16, .15), .30, .8, bump=.2, bscale=20), None, loc=(0, 3, -.05), scale=(12, 9, .05), size=2)
    K.light("AREA", (-2.4, -3.0, 3.0), 330, (1, .80, .52), 1.6, (0, 0, .9)).visible_glossy = False
    K.light("AREA", (2.6, 2.4, 2.4), 260, (.3, .95, .75), 1.4, (0, 0, 1.0)).visible_glossy = False
    st = K.pbr("stl", (.62, .60, .52), .30, .25, coat=.6)
    for i in range(7):
        K.tube("pp", [(-6, 4 + .5 * (i % 3), .4 + .45 * i), (6, 4 + .5 * (i % 3), .4 + .45 * i)], .09 + .03 * (i % 2), K.pbr("ppt", (.03, .22, .20), .35, coat=.5) if i % 2 else K.pbr("ppb", (.62, .34, .06), .35, coat=.5))
    for s in (-1, 1):
        E = K.empty("gun", (s * 2.1, .4, 1.55))
        E.rotation_euler = (0, s * (PI / 2 + .24), 0)
        V.lathe("gun", [(0, -.95), (.24, -.95), (.26, -.70), (.18, -.60), (.18, .15), (.24, .20), (.22, .32), (.06, .50), (.05, .40), (0, .38)], st, E, n=50)
        for z in (-.5, -.3, -.1):
            K.prim("torus", "gun", R.GOLD(), E, loc=(0, 0, z), major_radius=.19, minor_radius=.022, major_segments=50)
        K.prim("cylinder", "gun", st, None, loc=(s * 2.3, .4, .7), radius=.06, depth=1.5, vertices=24)
    K.prim("cylinder", "hl", R.GOLD(), None, loc=(0, 0, .5), radius=.045, depth=1.0, vertices=30)
    K.prim("torus", "hl", R.GOLD(), None, loc=(0, 0, 1.16), rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.018, major_segments=60)
    PL = K.prim("cube", "pl", K.pbr("pls", (.96, .62, .20), .08, coat=1., alpha=.55, sss=.3), None, loc=(0, 0, 1.16), scale=(.12, .010, .12), size=2, bevel=.008)
    bm = K.pbr("bm", (.6, 1., .85), .5, emit=(.45, 1., .72), es=9.)
    BM = []
    for s in (-1, 1):
        o = K.tube("bm", [(s * 1.62, .28, 1.44), (0, 0, 1.16)], .010, bm)
        o.visible_shadow = False
        BM.append(o)
    L = K.light("POINT", (0, -.3, 1.2), 0, (.75, 1., .88), .05)
    SP = W.Dots(300, (1, .92, .60), 6., "sp")
    q = np.random.default_rng(2)
    N = q.normal(0, 1, (300, 3))
    N /= np.linalg.norm(N, axis=1)[:, None]
    v = q.uniform(.3, 2.4, 300)
    d = T.w(3, 5) - T.w(3)
    h = d * .66

    def anim(t, lt, u):
        g = lt - h
        for o in BM:
            o.hide_render = not 0 <= g < .16
        L.data.energy = 900 * math.exp(-9 * g) if g > 0 else 0
        PL.scale = (.12, .010, .12) if g < .03 else (.0001,) * 3
        gg = max(0, g)
        SP.set(np.array((0, 0, 1.16)) + N * (v * (1 - math.exp(-2.6 * gg)) * .7)[:, None] - np.array((0, 0, 1.2 * gg * gg)), .011 * math.exp(-1.6 * gg) * (g > 0))
        cam((lerp(-1.5, .5, ease(u)), lerp(-3.4, -1.9, u), lerp(1.7, 1.35, u)), (0, 0, lerp(1.12, 1.16, u)), 23, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_small(S, T):
    """And very small diamonds appeared. Into the drifting smoke, deeper, a hundred times deeper: there, grain beside grain, small bright stones grow out of black dust and turn."""
    K.world((.006, .012, .012), 1)
    G.H_.gradient((0, 20, -20), (90, 40), [(0, (.004, .02, .02)), (.5, (.03, .12, .11)), (1, (.004, .02, .02))], 1.)
    K.light("AREA", (-2, -3, 3), 170, (1, .90, .70), 1.4, (0, 0, 0))
    K.light("AREA", (2.4, 1.2, -1.4), 130, (.2, 1., .85), 1.3, (0, 0, 0))
    K.light("AREA", (0, -1, 4), 90, (.9, 1., .95), .8, (0, 0, 0))
    q = random.Random(5)
    DS = W.Dots(700, (.03, .04, .04), 0., "ds")
    r_ = np.random.default_rng(4)
    P = r_.uniform(-1, 1, (700, 3)) * (2.8, 2.2, 1.7)
    Rr = r_.uniform(.012, .05, 700)
    L = []
    for i in range(24):
        o = diamond(None, 1.)
        L.append((o, Vector((q.uniform(-1.5, 1.5), q.uniform(-.6, 1.8), q.uniform(-.85, .85))), q.uniform(.12, .27), q.uniform(0, 1), Vector((q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1)))))
    SK = W.Dots(24, (1, 1, .95), 9., "sk")

    def anim(t, lt, u):
        pull = ease(seg(u, .1, .7))
        DS.set(P * (1 - .25 * pull) + .02 * np.sin(lt * 1.5 + P[:, ::-1] * 4), Rr * (1 - .55 * pull))
        X, S_ = [], []
        for o, p, r, a, w in L:
            k = ease(seg(u, .10 + .4 * a, .40 + .45 * a))
            o.location = p + Vector((0, 0, .03 * math.sin(lt * 2 + a * 6)))
            o.scale = (max(1e-4, r * k),) * 3
            o.rotation_euler = w * (lt * 1.2 + 3)
            X.append((p.x, p.y - r, p.z + .3 * r))
            S_.append(.022 * k * max(0, math.sin(lt * 6 + a * 20) - .75) * 4)
        SK.set(np.array(X), np.array(S_))
        cam((lerp(.8, -.4, ease(u)), lerp(-4.8, -2.9, ease(u)), lerp(.5, .1, u)), (0, .4, 0), 26, roll=lerp(.15, -.15, u))
        return {}
    return anim


def s_plastic(S, T):
    """Plastic became diamonds?! His head shoots up out of the picture and comes back down on its spring."""
    deep()
    b = R.burghi()
    GE = Gems(50, box=((-5, 5), (1.6, 9), (-2, 5)), seed=6)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        GE.set(t, .6)
        place(b, 0, 0, .04 * math.sin(lt * 2), .05)
        g = max(0, lt - .25)
        C.act(t, s, look=(0, .2), wide=1., brow=-.4, tilt=.06 * math.sin(lt * 20) * math.exp(-2 * g), arms=(2.4, 2.4), blink=lt - 1.2)
        bpy.data.objects["b_head"].location.z += .42 * math.exp(-2.4 * g) * abs(math.sin(g * 9)) * (g > 0)
        cam((lerp(-.6, .3, ease(u)), lerp(-2.7, -2.4, u), lerp(1.2, 1.35, u)), (0, 0, 1.40), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_lunch(S, T):
    """Where is my lunch box? He has it already on the anvil of his knee, the plastic lunch box, a sandwich looks out, and takes aim at it with a torch."""
    deep()
    b = R.burghi()
    GE = Gems(40, box=((-5, 5), (1.6, 9), (-2, 5)), seed=7)
    E = K.empty("lb", (0, 0, 0))
    m = K.pbr("lbx", (.95, .50, .04), .25, coat=.6)
    K.prim("cube", "lb", m, E, loc=(0, 0, 0), scale=(.21, .13, .075), size=2, bevel=.03)
    LI = K.empty("li", (0, .13, .075), E)
    K.prim("cube", "lb", K.pbr("lbt", R.TEAL, .25, coat=.6), LI, loc=(0, -.13, .02), scale=(.215, .135, .02), size=2, bevel=.015)
    K.prim("cube", "lb", K.pbr("brd", (.80, .50, .20), .9, bump=.4, bscale=30), E, loc=(-.03, 0, .09), rot=(0, .2, 0), scale=(.11, .09, .025), size=2, bevel=.02)
    K.prim("cube", "lb", K.pbr("let_", (.12, .42, .05), .7), E, loc=(-.03, 0, .115), rot=(0, .2, 0), scale=(.12, .10, .008), size=2, bevel=.006)
    TR = K.empty("tr", (0, 0, 0))
    K.prim("cylinder", "tr", R.GOLD(), TR, rot=(0, PI / 2, 0), radius=.035, depth=.24, vertices=30, bevel=.006)
    K.prim("cone", "tr", R.GOLD(), TR, loc=(.15, 0, 0), rot=(0, -PI / 2, 0), radius1=.065, radius2=.035, depth=.09, vertices=30)
    LS = K.light("SPOT", (0, 0, 0), 60, (.6, 1., .8), .02, None, angle=30)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        GE.set(t, .6)
        place(b, 0, .05, 0, .06)
        C.act(t, s, look=(.1, -.8), wide=.5, brow=.9, nod=.16, tilt=.12, arms=(2.1, 1.35), blink=lt - .9)
        E.location, E.rotation_euler = (.18, -.52, .84), (0, .04 * math.sin(lt * 9), .15)
        LI.rotation_euler.x = -2.6 * ease(seg(lt, .15, .45))
        TR.location, TR.rotation_euler = (-.32, -.50, 1.18), (0, .55 + .05 * math.sin(lt * 7), .1)
        LS.location = (-.18, -.52, 1.10)
        LS.rotation_euler = (Vector((.18, -.52, .84)) - LS.location).to_track_quat("-Z", "Y").to_euler()
        cam((lerp(.9, -.2, ease(u)), lerp(-2.8, -2.4, u), lerp(1.5, 1.35, u)), (.02, -.2, 1.12), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_toosmall(S, T):
    """They were too small for you to see. Ziad shows him with thumb and finger: nothing, less than nothing; between the fingers one single point of light."""
    deep()
    GE = Gems(30, box=((-5, 5), (4, 10), (-2, 5)), r=(.03, .06), seed=8)
    H = R.Ship((0, 0, 0))
    z = R.ziad((0, -.40, 0), .08)
    P = W.Dots(1, (1, 1, .9), 12., "pt")

    def anim(t, lt, u):
        GE.set(t, .6)
        H.set(t)
        hands(z, HANG, ((.20, -.46, 1.50, .3, .15), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, .0, .35)))
        K.face(z, brows=.3, lids=.25, jaw=T.amp(t, "Z"), yaw=.12, pitch=.03, blink=lt - 1.2)
        S3.wear(z)
        bpy.context.view_layer.update()
        c = z.matrix_world @ Vector((.18, -.56, 1.60))
        P.set(np.array([c]), .0055 + .003 * math.sin(lt * 9))
        cam((lerp(-.6, .25, ease(u)), lerp(-2.5, -1.9, u), lerp(1.45, 1.5, u)), (.10, -.2, 1.50), 24, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_collect(S, T):
    """I will open my umbrella upside down, and collect the diamonds! He turns it over, holds it up like a cup, and the glittering stones fall in from all sides and rattle."""
    deep()
    b = R.burghi()
    U = R.Um(1, .74, .86)
    GE = Gems(110, box=((-3.4, 3.6), (-1.0, 6), (-1.5, 4.6)), r=(.03, .075), seed=9)
    HP = []
    q = random.Random(3)
    p = diamond()
    p.hide_render = True
    for i in range(34):
        o = bpy.data.objects.new("hp", p.data)
        K.link(o)
        a, r = i * 2.4, .34 * (i / 34) ** .5
        HP.append((o, Vector((r * math.cos(a), r * math.sin(a), .035 + .10 * (r / .34) ** 2 + q.uniform(0, .05))), q.uniform(.035, .06), Vector((q.random() * 6, q.random() * 6, 0))))
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .2, .8))
        place(b, -.25, .05, .04 * math.sin(lt * 2), .22)
        C.act(t, s, look=(.6, lerp(.2, .7, k)), wide=.6, brow=1., yaw=.12, tilt=.07 * math.sin(lt * 5), arms=(2.4 + .3 * math.sin(lt * 7), 2.15), blink=lt - 1.3)
        R.hold(b, U.E, 1, (.06, -.10, lerp(-.06, .86, k)), rot=(PI * k, 0, lt * .4))
        c = np.array(U.E.location) + (0, 0, -.86)
        GE.set(t, .9, (lambda X: np.where((np.hypot(X[:, 0] - c[0], X[:, 1] - c[1]) < .60) & (X[:, 2] < c[2] + .18) & (X[:, 2] > c[2] - 2.5), 0., 1.)) if k > .9 else None)
        for i, (o, v, r, w) in enumerate(HP):
            g = seg(lt, .9 + (d - .9) * i / 34, 1.05 + (d - .9) * i / 34)
            o.location = Vector(tuple(c)) + v + Vector((0, 0, 1.2 * (1 - g)))
            o.scale, o.rotation_euler = ((r if g > 0 else 1e-4),) * 3, w
        cam((lerp(-1.2, .6, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.9, ease(u))), (.10, 0, lerp(1.35, 1.40, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_stop(S, T):
    """Stop! What did you say? Everything stops: every diamond hangs still in the dark. Only Ziad moves; he comes quite close to the glass, both palms on it, eyes wide."""
    deep()
    GE = Gems(80, box=((-4, 4), (1.6, 8), (-2, 5)), r=(.03, .08), seed=9)
    H = R.Ship((0, 0, 0))
    z = R.ziad((0, .1, 0), 0)
    t0 = [None]

    def anim(t, lt, u):
        if t0[0] is None:
            t0[0] = t - lt
        GE.set(t0[0] + min(lt, .28), .9)
        H.set(t0[0] + min(lt, .28))
        k = ease(seg(lt, .25, .75))
        z.location = (0, lerp(.1, -.72, k), 0)
        hands(z, HANG, ((.30, -.50, 1.46, -1.1, .1), (-.30, -.50, 1.46, -1.1, .1)), ease(seg(lt, .05, .4)))
        K.face(z, brows=1., jaw=T.amp(t, "Z"), pitch=.02, blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(.4, 0, ease(u)), lerp(-3.4, -2.6, ease(u)), 1.48), (0, 0, 1.46), lerp(20, 24, u), roll=lerp(.05, 0, u))
        return {}
    return anim


def s_said(S, T):
    """I said: an umbrella upside down... collects the rain! He says it, hears himself say it, looks down into the cup full of light, and up at us, and his eyes grow and grow."""
    deep()
    b = R.burghi()
    U = R.Um(1, .74, .86)
    GE = Gems(80, box=((-4, 4), (1.6, 8), (-2, 5)), r=(.03, .08), seed=9)
    q = random.Random(3)
    p = diamond()
    p.hide_render = True
    HP = []
    for i in range(46):
        o = bpy.data.objects.new("hp", p.data)
        K.link(o)
        a, r = i * 2.4, .42 * (i / 46) ** .5
        HP.append((o, Vector((r * math.cos(a), r * math.sin(a), .04 + .13 * (r / .42) ** 2 + q.uniform(0, .07)))))
        o.scale, o.rotation_euler = (q.uniform(.035, .065),) * 3, (q.random() * 6, q.random() * 6, 0)
    L = K.light("POINT", (0, 0, 0), 16, (.55, 1., .92), .15)
    L.visible_glossy = False
    d = T.we(8) - T.w(8) + .4
    a_ = T.w(8, 3) - T.w(8) + .3 if len(T.lines[8]["words"]) > 3 else d * .55

    def anim(t, lt, u):
        s = T.amp(t, "B")
        GE.set(0, .9)
        k = ease(seg(lt, a_ - .4, a_))
        g = ease(seg(lt, a_ + .2, d))
        place(b, 0, .10, .02 * math.sin(lt * 2), .05)
        C.act(t, s, look=(0, lerp(.1, -.9, k) * (1 - g)), wide=.3 + .7 * g, brow=lerp(.2, .9, g), nod=lerp(0, .16, k) * (1 - g), tilt=lerp(.10, 0, g), arms=(1.7, 1.7), blink=lt - a_ - .15)
        c = Vector((0, -.62, .62))
        U.E.location, U.E.rotation_euler = c + Vector((0, 0, .86)), (PI, 0, .39)
        for ch in U.E.children:
            if ch.type == "CURVE":
                ch.hide_render = True
        for o, v in HP:
            o.location = c + v
        L.location = c + Vector((0, 0, .36))
        cam((lerp(-.7, 0, ease(u)), lerp(-3.4, -2.7, ease(u)), lerp(1.7, 1.55, u)), (0, 0, lerp(1.10, 1.20, u)), 22, roll=lerp(-.05, 0, u))
        return {}
    return anim


def s_solved(S, T):
    """Burghi! You have solved the secret! The stop breaks: all the diamonds fall at once like a curtain; the ship rushes up through them, Ziad and Burghi at the rail, arms high."""
    deep(1.1)
    H = R.Ship((0, 6, 0), .8)
    b, z = R.burghi(), R.ziad((0, 0, 0), .2)
    b.scale = z.scale = (.8,) * 3
    GE = Gems(230, box=((-6, 6), (1.5, 12), (-3, 8)), r=(.04, .12), seed=11)

    def anim(t, lt, u):
        GE.set(t, 6.5)
        H.set(t, 1., .6)
        c = Vector((lerp(-1.0, .5, ease(u)), 5.5, lerp(-1.6, 3.6, u ** 1.5)))
        H.E.location, H.E.rotation_euler = c, (0, .10 * math.sin(lt * 4), 0)
        z.location = c + Vector((-.42, -.72, 0))
        hands(z, HANG, UP, ease(seg(lt, 0, .3)))
        K.face(z, brows=1., jaw=T.amp(t, "Z"), yaw=.25, blink=lt - .8)
        S3.wear(z)
        place(b, c.x + .45, c.y - .72, c.z + .10 * abs(math.sin(lt * 9)), -.1)
        C.act(t, 0, look=(-.3, .2), wide=1., brow=1., arms=(2.9, 2.9), blink=lt - 1.0)
        cam((lerp(-1.6, .9, ease(u)), lerp(-2.2, -1.6, u), lerp(1.0, 2.0, u)), (c.x * .7, 5, lerp(.5, 3.4, u) + .7), 20, roll=lerp(-.12, .10, u))
        return {}
    return anim
