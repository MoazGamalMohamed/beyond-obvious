"""FILM 30, scene 2: a small Greek island in 1900; sponge divers, and a man who comes up afraid.

Lines: 0 Z a small Greek island, the year 1900 | 1 B who are these? | 2 Z divers, they look for sponges; the wind stopped them here | 3 B sponges for the dishes? I need a big one! | 4 Z one of them went down about 45 metres... and came back afraid | 5 B what did he see? | 6 Z he said: on the bottom a heap of people and horses! | 7 B I will wait on the boat! | 8 Z the captain did not believe him; he went down himself, and came back with... a hand! | 9 B whose hand?!"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as OK
    import bronze as Z
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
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
R1, R2 = (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6)      # hands at rest
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]
DK = .545                                                            # the deck of the big boat


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_bay)), dict(t0=w(0) - .3, f=live(s_year)), dict(t0=w(1) - .3, f=live(s_who)), dict(t0=w(2) - .3, f=live(s_divers)), dict(t0=g(2, .55), f=live(s_wind)), dict(t0=w(3) - .3, f=live(s_dish)),
            dict(t0=w(4) - .3, f=live(s_down)), dict(t0=g(4, .66), f=live(s_afraid)), dict(t0=w(5) - .3, f=live(s_what)), dict(t0=w(6) - .3, f=live(s_heap)), dict(t0=w(7) - .3, f=live(s_mast)), dict(t0=w(8) - .3, f=live(s_captain)),
            dict(t0=g(8, .66), f=live(s_hand)), dict(t0=w(9) - .3, f=live(s_whose))]


def sail(par, w=1.5, h=1.5, m=None):
    """A square sail that flaps. Returns set(t, k)."""
    n, k = 40, 24
    a, b = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    o = K.mesh("sal", np.zeros((n * k, 3)), OK.grid(n, k), m or K.pbr("z_sal", (.78, .62, .38), .9, bump=.4, bscale=40, col2=(.62, .33, .12), cscale=2.5), par)

    def f(t, q=1.):
        A.put(o, np.stack([a * w / 2, q * (.22 * np.cos(a * 1.4) * np.sin(PI * b) + .07 * np.sin(5 * a + 9 * t) * b + .05 * np.sin(9 * b - 11 * t)), -h * b], -1).reshape(-1, 3))
    return f


def s_bay(S, T):
    """Blue. We skim over the water towards a little bay: cream houses, honey rocks, a red-brown boat with sponges, spray."""
    s = Z.island()
    b = Z.Boat(1.7)
    fl = [sail(None, .5, .28, Z.TERRA()) for _ in range(1)]

    def anim(t, lt, u):
        s.set(t, .3, .05)
        b.set(t, lerp(1.6, .5, u), 5.2, 0, .25)
        k = ease(u)
        cam((lerp(-2.6, -.7, k), lerp(-3.4, -.6, k), lerp(.22, 1.35, k)), (lerp(.8, .5, k), 6.0, lerp(.9, 1.2, k)), lerp(20, 24, u), roll=lerp(-.09, .03, k))
        return {}
    return anim


def quay(k=1., look="aeg30"):
    """A stone quay in front of the bay."""
    s = Z.island(k, look, 11.)
    for i in range(7):
        for j in range(3):
            K.prim("cube", "qua", K.pbr("z_qu%d" % ((i + j) % 2), ((.52, .40, .24), (.44, .32, .18))[(i + j) % 2], .9, bump=.8, bscale=7), None, loc=(-2.7 + .9 * i, .70 + .62 * j, -.12), scale=(.44, .30, .13), size=2, bevel=.03)
    K.light("AREA", (-2., -1.4, 2.8), 70 * k, (1, .84, .58), 1.2, (0, 1.6, 1.1)).visible_glossy = False
    return s


def s_year(S, T):
    """Ziad and Burghi on the quay with a suitcase and a rubber ring; the wind takes the scarf; behind them the harbour."""
    s = quay()
    bo = Z.Boat(1.4)
    z, b = Z.ziad((-.50, 1.55, .01), .10), Z.burghi("swim")
    rg = K.prim("torus", "rng", Z.TERRA(), None, major_radius=.27, minor_radius=.075, major_segments=70)

    def anim(t, lt, u):
        s.set(t, .3, .03)
        bo.set(t, 1.9, 6.2, 0, -.3)
        zi(T, t, z, (.44, -.30, 1.18, -.6, .5), (-.30, -.19, .98, 1.05, .35), 1, yaw=.15, brows=.4, blink=lt - 1.4)
        bu(T, t, lt, b, .42, 1.5, -.12, look=(lerp(-.6, .8, ease(seg(u, .4, .6))), .2), wide=.4, brow=.5, tilt=.05 * math.sin(3 * t), arms=(1.3, 1.6), blink=lt - 2.)
        rg.location, rg.rotation_euler = (.42, 1.5, .30), (.12 * math.sin(2 * t), .1, 0)
        cam((lerp(-.75, .15, ease(u)), lerp(-1.3, -1.05, u), lerp(1.05, 1.42, u)), (.0, 1.7, 1.12), 21, roll=lerp(.05, -.03, u))
        return {}
    return anim


def crew(bo, kinds=("captain", "diver", "sailor"), x=(-.95, -.2, .95)):
    f = []
    for k, q in zip(kinds, x):
        a = Z.folk(k, (0, 0, 0), 0, .92)
        a.x0 = q
        f.append(a)
    return f


def put(fk, bo, y=0., rz=0.):
    """Stand a figure on the deck."""
    p = bo.E.location
    fk.R.location, fk.R.rotation_euler = (p.x + fk.x0, p.y + y, p.z + DK), (0, 0, rz)


def s_who(S, T):
    """And who are these? Burghi leans far over the rail of the quay; three men on a boat look up at the same moment."""
    s = quay()
    bo = Z.Boat(1.7)
    F_ = crew(bo)
    b = Z.burghi("swim")

    def anim(t, lt, u):
        s.set(t, .3, .03)
        bo.set(t, .75, 3.9, 0, 0, .5)
        k = ease(seg(u, .35, .55))
        for i, f in enumerate(F_):
            put(f, bo, 0, -.25)
            f.pose(t, look=(lerp(.6, -.8, k), 0), yaw=lerp(.3, -.45, k), wide=.5 * k, blink=lt - .8 - .2 * i, a=None, b=None, bob=.01)
        bu(T, t, lt, b, -.82, 1.55, .75, look=(.9, .1), wide=.5, brow=.6, tilt=.18 + .05 * math.sin(4 * lt), arms=(1.2, 2.3 + .2 * math.sin(9 * lt)), blink=lt - 1.)
        cam((lerp(-1.35, -.35, ease(u)), lerp(-1.1, -1.0, u), lerp(1.55, 1.35, u)), (.12, 2.6, 1.12), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_divers(S, T):
    """Divers. One gets his helmet screwed on, the pump wheel turns, sponges fly in a chain into the hold."""
    s = Z.island()
    bo = Z.Boat(1.7)
    c, d, l_ = crew(bo, x=(-.98, .20, .92))
    h = Z.brasshat(None, (0, 0, 0), 1.10)
    sp = [Z.sponge((0, 0, 0), .12, i) for i in range(6)]
    K.light("AREA", (-2., .2, 2.8), 60, (1, .84, .58), 1.2, (0, 3.2, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        s.set(t, .3, .03)
        bo.set(t, 0, 3.3, 0, 0, .5)
        for f, q in ((c, .5), (d, 0), (l_, -.3)):
            put(f, bo, -.05, q)
        k = ease(seg(u, .20, .55))
        c.pose(t, look=(.6, .2), yaw=.3, a=(.62, -.32, lerp(1.35, 1.20, k)), b=(.10, -.42, lerp(1.35, 1.20, k)), blink=lt - 1.)
        d.pose(t, look=(0, .4 * (1 - k)), wide=.4, a=None, b=None, blink=lt - .6)
        l_.pose(t, look=(-.4, -.3), yaw=-.3, a=(.35, -.35, .75 + .12 * math.sin(3 * t)), b=(-.30, -.38, .75 - .12 * math.sin(3 * t)), blink=lt - 1.6)
        p = d.R.location
        h.location = (p.x, p.y, p.z + lerp(1.75, 1.02, k))
        h.rotation_euler.z = lerp(2.6, 0, ease(seg(u, .20, .80)))
        for i, o in enumerate(sp):
            q = (1.1 * t + i / 6) % 1
            o.location = (lerp(1.9, -.9, q), 3.0, .9 + 1.35 * math.sin(PI * q))
            o.rotation_euler = (3 * t + i, 2 * t, 0)
        cam((lerp(.70, -.45, ease(u)), lerp(-.35, .15, u), lerp(1.25, 1.65, u)), (.05, 3.2, 1.25), 23, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_wind(S, T):
    """The wind stopped them here: waves with foam, a big sail bangs like a drum, the houses' shutters clap; the captain holds on to his cap."""
    s = Z.island(.85, "hon30")
    bo = Z.Boat(1.7, pump=False)
    f = sail(bo.E, 1.7, 1.5)
    o = [q for q in bo.E.children if q.name.startswith("sal")][0]
    o.location = (.15, -.06, 2.35)
    o.rotation_euler.y = -.24
    c = crew(bo, ("captain",), (-.9,))[0]
    D = W.Dots(260, (.86, .82, .66), .1, "spr")
    q = np.random.default_rng(4).random((260, 4))

    def anim(t, lt, u):
        s.set(t, .8, .30)
        bo.set(t, .1, 4.4, .08, .12, 3.2)
        f(1.6 * t, 1.)
        put(c, bo, -.05, -.35)
        c.pose(t, look=(.5, .5), yaw=.2, brow=-.6, lean=.10 * math.sin(2 * t), a=(.18, -.12, 1.55), b=(-.55, -.2, 1.0), blink=lt - .7)
        a = (q[:, 0] + .9 * t) % 1
        D.set(np.column_stack([4 - 8 * a, 2.4 + 4 * q[:, 1], .1 + 2.2 * q[:, 2] * a + .2 * np.sin(9 * a)]), .012 * (.3 + q[:, 3]))
        cam((lerp(-1.1, .35, ease(u)), lerp(-.2, -.6, u), lerp(.75, 1.15, u)), (.05, 4.4, 1.75), 21, roll=.09 * math.sin(1.4 * t))
        return {}
    return anim


def s_dish(S, T):
    """Sponges for the dishes? I need a big one! Burghi hugs a sponge twice his size, foam bubbles rise; he slides down behind it."""
    s = quay()
    b = Z.burghi("swim")
    o = Z.sponge((0, 0, 0), .52, 3)
    B_ = CO.Bub(50, 1.2, .035, .6, 7)

    def anim(t, lt, u):
        s.set(t, .3, .03)
        q = 1 + .07 * math.sin(5 * lt)
        o.location, o.scale = (.30, 1.35, .48), (.52 * q, .47, .42 / q)
        B_.set(t, (.30, 1.3, .7), 1.)
        bu(T, t, lt, b, -.22, 1.65, .30, look=(.5, -.2), wide=.4, brow=.9, tilt=.12 * math.sin(5 * lt), arms=(1.7, 2.0 + .25 * math.sin(5 * lt)), blink=lt - 1.)
        cam((lerp(-.65, .35, ease(u)), lerp(-1.0, -.75, u), lerp(1.35, 1.10, u)), (.02, 1.5, .98), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_down(S, T):
    """One of them went down, about forty five metres. We fall with him: the line, the pearls of air, the light above gets smaller, marks on the rope run by."""
    Z.air("deep30", 1.)
    K.world((.006, .035, .062), 1.)
    d = Z.folk("diver", (0, 2.2, 0), .1, .95)
    Z.brasshat(d.H, (0, 0, -.02), 1.15)
    K.tube("rop", [(.06, 2.25, 1.2), (.10, 2.3, 9)], .012, Z.CREAM(), None)
    N_ = [K.prim("torus", "mrk", Z.TERRA(), None, major_radius=.035, minor_radius=.016, major_segments=30) for _ in range(9)]
    D = W.Dots(220, (.62, .90, .95), .35, "bub")
    q = np.random.default_rng(6).random((220, 4))
    F_ = W.Dots(300, (.30, .55, .60), .1, "mot")
    K.light("AREA", (-1.6, -.4, 3.4), 130, (.72, .92, 1), 1., (0, 2.2, 1)).visible_glossy = False
    K.light("AREA", (2.0, .4, 1.2), 40, (1, .80, .5), .8, (0, 2.2, 1)).visible_glossy = False
    rng = np.random.default_rng(8).random((300, 4))

    def anim(t, lt, u):
        d.R.rotation_euler = (.10 * math.sin(1.3 * t), .06 * math.sin(1.7 * t), .1 + .5 * u)
        d.R.location.z = .10 * math.sin(1.1 * t)
        d.pose(t, look=(0, -.6), wide=.6, a=(.55, -.25, 1.25 + .1 * math.sin(2 * t)), b=(-.55, -.25, 1.2 - .1 * math.sin(2 * t)), blink=lt - 1.)
        for i, o in enumerate(N_):
            z_ = (i * .9 + 2.6 * t) % 8.1 + .9
            o.location = (.06 + .005 * z_, 2.25 + .006 * z_, z_ + .4)
        a = (q[:, 0] + .8 * t) % 1
        D.set(np.column_stack([.10 * np.sin(9 * a + 9 * q[:, 1]) + .5 * (q[:, 1] - .5) * a, 2.1 + .5 * (q[:, 2] - .5), 1.35 + 4 * a]), .035 * q[:, 3] ** 2 * (1 - .3 * a) + .003)
        h = (rng[:, 0] + .7 * t) % 1
        F_.set(np.column_stack([6 * (rng[:, 1] - .5), 1.2 + 4 * rng[:, 2], -1 + 5 * h]), .008 * (.3 + rng[:, 3]))
        cam((lerp(.85, -.65, ease(u)), lerp(-1.1, -.5, u), lerp(-.10, 1.9, ease(u))), (0, 2.2, lerp(1.25, .85, u)), 22, roll=lerp(-.08, .10, u))
        return {}
    return anim


def s_afraid(S, T):
    """...and came back afraid! He bursts out of the water next to the boat; helmet off; eyes like plates; he shakes so hard that drops fly."""
    s = Z.island()
    bo = Z.Boat(1.7)
    d = Z.folk("diver", (0, 0, 0), 0, 1.)
    D = W.Dots(160, (.66, .86, .94), .15, "drp")
    q = np.random.default_rng(9).random((160, 4))
    K.light("AREA", (-1.6, -.2, 2.4), 55, (1, .84, .58), 1., (0, 2.1, .8)).visible_glossy = False

    def anim(t, lt, u):
        s.set(t, .3, .05)
        bo.set(t, 1.5, 4.6, 0, .2)
        k = seg(u, .0, .16)
        j = .018 * math.sin(46 * t)
        d.R.location = (-.10 + j, 2.1, lerp(-1.5, -.42, 1 - (1 - k) ** 3))
        d.pose(t, look=(.25 * math.sin(6 * t), 0), wide=1., brow=-1, talk=.5 + .5 * math.sin(31 * t), a=(.42, -.38, 1.30 + .1 * math.sin(17 * t)), b=(-.42, -.38, 1.30 - .1 * math.sin(17 * t)), blink=9)
        a = np.clip((lt - .02 - .15 * q[:, 0]) / .9, 0, 1)
        c, r = 2 * PI * q[:, 1], (.3 + 1.0 * q[:, 2]) * a
        D.set(np.column_stack([-.1 + r * np.cos(c), 2.1 + r * np.sin(c), 1.9 * a * (.5 + q[:, 3]) - 2.6 * a ** 2]), .022 * q[:, 3] * (a > 0) * (a < 1))
        cam((lerp(.35, -.25, u), lerp(-.75, -.30, ease(u)), lerp(.55, .85, u)), (-.05, 2.1, .85), 23, roll=.03 * math.sin(9 * t) * (1 - u))
        return {}
    return anim


def s_what(S, T):
    """What did he see? Burghi whispers, snorkel askew, eyes from side to side; the sea behind him suddenly quiet."""
    s = quay(.9)
    b = Z.burghi("swim")

    def anim(t, lt, u):
        s.set(t, .1, .0)
        bu(T, t, lt, b, .0, 1.42, .0, look=(.9 * math.sin(2.4 * lt), .1), wide=.8, brow=-.8, tilt=.05, arms=(1.9, 1.9), blink=lt - .9)
        cam((lerp(.45, .10, u), lerp(-.35, -.10, ease(u)), lerp(1.10, 1.22, u)), (.0, 1.4, 1.18), 25, roll=lerp(-.06, .02, u))
        return {}
    return anim


def s_heap(S, T):
    """On the bottom: a heap of people and horses! Dark blue; a beam of light moves; out of the haze come arms, heads, a horse's jaw."""
    Z.deep(.42)
    P_ = [("mason", -.95, 3.0, .5, .5), ("expert1", -.15, 3.4, -.2, -1.15), ("lady", 1.15, 3.1, -.6, .35), ("mason", .55, 2.9, 1.2, -1.3), ("clerk1", -1.5, 3.7, .9, 1.2)]
    for k_, x, y, r, tl in P_:
        f = Z.statue(k_, (x, y, .05 if abs(tl) < 1 else .30), r, .95)
        f.pose(0, a=(.55, -.45, 1.5), b=(-.35, -.4, 1.1))
        f.R.rotation_euler = (0, tl * .5 if abs(tl) < 1 else tl, r)
    Z.horse((.15, 4.0, .05), .45, 1.05)
    h = Z.horse((1.9, 4.2, .35), -.9, .9)
    h.rotation_euler.y = .7
    Z.bhand(None, (-.35, 2.4, -.12), 1.)
    l = K.light("SPOT", (0, .2, 2.0), 420, (.66, .95, 1), .25, (0, 3.2, .8), angle=34, blend=.8)

    def anim(t, lt, u):
        a = lerp(-1.6, 1.3, ease(u))
        l.rotation_euler = Vector((a, 3.0, -1.2)).to_track_quat("-Z", "Y").to_euler()
        cam((lerp(-1.1, .55, ease(u)), lerp(-1.0, -.55, u), lerp(.65, 1.15, u)), (.10, 3.1, .85), 22, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_mast(S, T):
    """I will wait on the boat! Burghi hangs high up on the mast, all arms round it, spinning slowly."""
    s = Z.island()
    bo = Z.Boat(1.7)
    b = Z.burghi("swim")

    def anim(t, lt, u):
        s.set(t, .3, .05)
        bo.set(t, -.6, 3.2, 0, .0, 1.)
        k = 1 - (1 - seg(u, 0, .3)) ** 3
        x, y = -.6 + .35 * 1.7, 3.2
        bu(T, t, lt, b, x + .05, y - .42, .15 * math.sin(3 * t), z=lerp(.6, 1.75, k) + .03 * math.sin(16 * t), look=(.4 * math.sin(5 * t), -.8), wide=1., brow=-1, tilt=.08 * math.sin(13 * t), arms=(2.0, 2.0), blink=lt - 1.)
        cam((lerp(.9, -.5, ease(u)), lerp(-.7, -.35, u), lerp(1.0, 2.1, k)), (.0, 3.0, lerp(1.7, 2.55, k)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_captain(S, T):
    """The captain did not believe him, he went down himself. Cap off, helmet on, he steps from the rail: a column of water."""
    s = Z.island()
    bo = Z.Boat(1.7)
    c, l_ = crew(bo, ("captain", "sailor"), (.0, -.95))
    h = Z.brasshat(None, (0, 0, 0), 1.10)
    D = W.Dots(420, (.70, .88, .95), .2, "spl")
    q = np.random.default_rng(12).random((420, 4))
    K.light("AREA", (-2., .2, 2.8), 60, (1, .84, .58), 1.2, (0, 3.0, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        s.set(t, .3, .03)
        bo.set(t, .1, 3.7, 0, 0, .5)
        put(l_, bo, 0, .3)
        l_.pose(t, look=(.7, -.2), yaw=.3, wide=.5, a=None, b=None, blink=lt - 1.)
        put(c, bo, -.05, 0)
        k, j = ease(seg(u, .10, .38)), seg(u, .55, .78)
        p = c.R.location
        c.R.location = (p.x + .10 * j, p.y - 1.25 * min(1, j * 2.2), p.z + .9 * j - 3.4 * j ** 2)
        c.pose(t, look=(-.6 * (1 - k), 0), yaw=-.25 * (1 - k), brow=.4, nod=.0, a=(.35, -.30, 1.35) if .05 < u < .45 else (.62, -.1, 1.0 + .5 * j), b=(-.35, -.30, 1.35) if .05 < u < .45 else (-.62, -.1, 1.0 + .5 * j), blink=lt - .6)
        w_ = c.R.location
        h.location = (w_.x, w_.y, w_.z + lerp(1.85, 1.07, k))
        a = np.clip((u - .70 - .04 * q[:, 0]) * (T.dur * 0 + 4.5), 0, 1)
        r, f = (.10 + .75 * q[:, 1] ** 2) * a, 2 * PI * q[:, 2]
        D.set(np.column_stack([.2 + r * np.cos(f), 2.4 + r * np.sin(f), -.08 + (3.2 * (.4 + .9 * q[:, 3])) * a - 3.6 * a ** 2]), .030 * (.2 + q[:, 3] ** 2) * (a > 0) * (a < 1))
        cam((lerp(-.85, .30, ease(u)), lerp(-.75, -.95, u), lerp(1.55, 1.10, u)), (.05, 3.0, lerp(1.35, .95, u)), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_hand(S, T):
    """...and came back with... a hand! Quiet water; a ring; slowly a green hand rises out of the sea, the sun on its fingers."""
    s = Z.island(1., "hon30")
    h = Z.bhand(None, (0, 1.9, -1), 1.25)
    R_ = [K.prim("torus", "rip", Z.AEGW(), None, major_radius=1, minor_radius=.02, major_segments=90) for _ in range(4)]
    D = W.Dots(90, (.72, .86, .90), .2, "drp")
    q = np.random.default_rng(14).random((90, 4))
    K.light("AREA", (1.6, -.2, 1.4), 60, (1, .70, .32), .8, (0, 1.9, .4)).visible_glossy = False

    def anim(t, lt, u):
        s.set(t, .05, .0)
        k = ease(seg(u, .12, .85))
        z_ = lerp(-1.15, -.10, k)
        h.location, h.rotation_euler = (.0, 1.9, z_), (0, .05 * math.sin(2 * t), lerp(-.7, .25, u))
        for i, o in enumerate(R_):
            r = .10 + ((lt * .35 + i * .25) % 1) * 1.1
            o.location, o.scale = (0, 1.9, -.085), (r, r, .3)
        a = (q[:, 0] + 1.2 * t) % 1
        top = z_ + 1.25 * (.15 + .55 * q[:, 1])
        D.set(np.column_stack([.16 * (q[:, 2] - .5), 1.82 + 0 * a, top - (top + .1) * a ** 2]), .010 * (.3 + q[:, 3]) * (top > 0))
        cam((lerp(-.55, .30, ease(u)), lerp(-.10, -.30, u), lerp(.14, .55, u)), (0, 1.9, lerp(.25, .42, u)), 24, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_whose(S, T):
    """Whose hand?! Burghi, checking both his own claws; the bronze hand taps him on the shoulder from below."""
    s = quay()
    b = Z.burghi("swim")
    h = Z.bhand(None, (0, 0, 0), 1.15)

    def anim(t, lt, u):
        s.set(t, .3, .03)
        k = ease(seg(u, .30, .50))
        tp = .05 * abs(math.sin(9 * t)) * k
        h.location, h.rotation_euler = (.52, 1.50, lerp(-.75, .16, k) - tp), (.0, -.42, -.2)
        q = seg(u, .55, .62)
        bu(T, t, lt, b, -.12, 1.5, .05, z=.10 * math.sin(PI * seg(u, .58, .75)), look=(lerp(-.7, .9, q) if u > .3 else .7, lerp(-.3, .1, q)), wide=.4 + .6 * q, brow=-.8, tilt=-.05, arms=(lerp(2.0, 1.4, q), lerp(1.7, 1.2, k)), blink=lt - .7)
        cam((lerp(-.40, .30, ease(u)), lerp(-.95, -.65, u), lerp(1.40, 1.22, u)), (.10, 1.5, 1.03), 22, roll=lerp(.04, -.05, u))
        return {}
    return anim
