"""FILM 30, scene 8: Burghi repairs the most beautiful idea in the box.

Lines: 0 B I found a mistake! this gear is crooked! | 1 Z do not repair it, Burghi! | 2 B I repaired it! you are welcome | 3 Z and where is the moon now? | 4 B it is late for its appointment... | 5 Z this is the cleverest thing in the box! our moon does not walk at one speed | 6 B does it get tired? | 7 Z near to us? it runs; far from us? it takes its time | 8 B and how did the box know that? | 9 Z with a small pin in a slot; and between the middles of the two gears... about one millimetre! | 10 B so it is... crooked on purpose!"""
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
SOURCES = [(5, 5, "Scientific American"), (9, 9, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_limp)), dict(t0=w(0) - .3, f=live(s_found)), dict(t0=w(1) - .3, f=live(s_no)), dict(t0=w(2) - .3, f=live(s_fixed)), dict(t0=w(3) - .3, f=live(s_where)), dict(t0=w(4) - .3, f=live(s_late)),
            dict(t0=w(5) - .3, f=live(s_clever)), dict(t0=g(5, .50), f=live(s_speed)), dict(t0=w(6) - .3, f=live(s_tired)), dict(t0=w(7) - .3, f=live(s_near)), dict(t0=w(8) - .3, f=live(s_how)), dict(t0=w(9) - .3, f=live(s_pin)),
            dict(t0=g(9, .50), f=live(s_middles)), dict(t0=w(10) - .3, f=live(s_purpose))]


class PinSlot:
    """Two wheels, one before the other, middles e apart: the back one carries a pin, the front one has a slot; the front one runs now faster, now slower. set(a)."""

    def __init__(self, loc=(0, 2.6, 1.3), r=.55, e=.075, par=None):
        self.e, self.p = e, r * .60
        E = self.E = K.empty("pns", loc, par)
        self.A = Z.gear(r, 50, E, (0, .07, 0), mat("z_br2", (.50, .22, .060), .28, coat=.8), .06, 5)
        self.B = Z.gear(r * .98, 50, E, (e, -.05, 0), mat("z_br3", (.80, .46, .11), .42, coat=.6), .05, 4)
        m = Z.BRZ()
        self.q = K.prim("cylinder", "pns", K.pbr("z_pin", (.86, .22, .03), .25, coat=1., emit=(1, .30, .04), es=.5), E, rot=(PI / 2, 0, 0), radius=.034, depth=.30, vertices=40, bevel=.008)
        for s in (-1, 1):                                                # the two cheeks of the slot
            K.prim("cube", "pns", Z.NAVY(), self.B, loc=(s * .052, -.03, self.p), scale=(.013, .016, .16), size=2, bevel=.005)
        for z in (-.16, .16):
            K.prim("cube", "pns", Z.NAVY(), self.B, loc=(0, -.03, self.p + z), scale=(.065, .016, .013), size=2, bevel=.005)
        self.C = [K.prim("uv_sphere", "pns", c, E, loc=(x, -.12, 0), radius=.028, segments=26, ring_count=18) for x, c in ((0, m), (e, O.IVOR()))]

    def set(self, a):
        x, z = self.p * math.sin(a), self.p * math.cos(a)
        self.q.location = (x, 0, z)
        b = math.atan2(x - self.e, z)
        self.A.rotation_euler.y, self.B.rotation_euler.y = a, b
        return b


def s_limp(S, T):
    """Tick, tock-tock, tick. In the corridor of the wheels one limps: it runs, waits, runs; the shadows on the planks limp along."""
    st = Z.town(.8)
    p = PinSlot((.10, 2.3, 1.25), .62, .10)
    l = K.light("SPOT", (-.4, .3, 2.6), 160, (1, .80, .46), .1, (.1, 2.3, 1.2), angle=44, blend=.7)

    def anim(t, lt, u):
        st(.30 * t)
        p.set(1.9 * t)
        cam((lerp(-1.1, .25, ease(u)), lerp(-.9, .25, ease(u)), lerp(.75, 1.35, u)), (.10, 2.3, 1.22), lerp(20, 24, u), roll=lerp(-.10, .03, u))
        return {}
    return anim


def s_found(S, T):
    """I found a mistake! This gear is crooked! Burghi with a pencil behind his ear and a spirit level on the wheel; the bubble runs away."""
    st = Z.town(.85)
    p = PinSlot((.55, 2.05, 1.15), .55, .10)
    b = Z.burghi()
    lv = K.empty("lvl", (0, 0, 0))
    K.prim("cube", "lvl", Z.TERRA(), lv, scale=(.24, .022, .030), size=2, bevel=.004)
    K.prim("cylinder", "lvl", K.pbr("z_lv", (.55, .85, .35), .05, coat=1., emit=(.4, .8, .2), es=.3), lv, loc=(0, -.008, .008), rot=(0, PI / 2, 0), radius=.022, depth=.14, vertices=30)
    bb = K.prim("uv_sphere", "lvl", O.IVOR(), lv, loc=(0, -.026, .012), scale=(.020, .012, .012), segments=20, ring_count=14)

    def anim(t, lt, u):
        st(.30 * t)
        p.set(1.5 * t)
        a = .22 * math.sin(3 * t)
        lv.location, lv.rotation_euler = (.55, 1.74, 1.80), (0, a, 0)
        bb.location.x = -.05 * math.sin(3 * t)
        bu(T, t, lt, b, -.32, 1.6, .40, look=(.8, .3), wide=.6, brow=-.8, tilt=a, arms=(1.4, 2.25), blink=lt - 1.)
        cam((lerp(-.75, .30, ease(u)), lerp(-.95, -.65, u), lerp(1.15, 1.45, u)), (.12, 1.8, 1.24), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_no(S, T):
    """Do not repair it! Ziad comes running down the corridor of wheels, both hands in front of him."""
    st = Z.town(.9)
    z = Z.ziad((0, 2.4, 0), 0)

    def anim(t, lt, u):
        st(.30 * t)
        s = math.sin(11 * t)
        z.location = (.05 * s, lerp(2.7, 1.35, ease(u)), .03 * abs(s))
        zi(T, t, z, (.40, -.46 + .06 * s, 1.40, -.9, .8), (-.40, -.46 - .06 * s, 1.40, -.9, .8), 1, yaw=.05 * s, tilt=.04 * s, brows=.9, blink=9)
        cam((lerp(.30, -.12, u), -.95, lerp(1.25, 1.40, u)), (0, 1.9, 1.28), 20, roll=.04 * s)
        return {}
    return anim


def s_fixed(S, T):
    """I repaired it! You are welcome. One blow with the hammer: clang; the wheel sits straight; Burghi bows; the pin lies on the floor and rolls away."""
    st = Z.town(.9)
    p = PinSlot((.55, 2.05, 1.15), .55, .10)
    b = Z.burghi()
    h = K.empty("ham", (0, 0, 0))
    K.prim("cylinder", "ham", O.WOOD(0), h, loc=(0, 0, .10), radius=.018, depth=.34, vertices=30)
    K.prim("cylinder", "ham", O.BRASS(), h, loc=(0, 0, .28), rot=(0, PI / 2, 0), radius=.048, depth=.17, vertices=40, bevel=.008)
    D = W.Dots(70, (1, .62, .16), 2.4, "spk")
    q = np.random.default_rng(6).random((70, 4))

    def anim(t, lt, u):
        st(.30 * t)
        k = seg(u, .16, .24)
        hit = u > .24
        v = max(0, lt * (1 - .24 / max(u, 1e-3)))
        if hit:
            p.B.location.x = 0
            p.A.rotation_euler.y = p.B.rotation_euler.y = 1.2 * t
            p.q.location = (.10 + .5 * v, -.55, max(-1.12, .10 - 3 * v * v))
            p.q.rotation_euler = (PI / 2, 9 * v, 0)
        else:
            p.set(1.5 * t)
        sw = lerp(-.9, .75, k ** 2) if not hit else lerp(.75, -.4, seg(u, .3, .45))
        h.location, h.rotation_euler = (lerp(-.02, .12, k), 1.55, 1.22 - .3 * seg(u, .4, .55)), (0, sw, 0)
        r = .7 * (1 - math.exp(-4 * v))
        D.set(np.column_stack([.45 + r * (q[:, 0] - .5) * 1.6, 1.75 - .4 * r * q[:, 1], 1.35 + r * (q[:, 2] - .4) - 1.2 * v * v]), .012 * hit * math.exp(-3 * v) * (.3 + q[:, 3]))
        bw = math.sin(PI * seg(u, .55, .92))
        bu(T, t, lt, b, -.45, 1.6, .30 * (1 - bw), look=(.7 * (1 - seg(u, .4, .5)), -.4 * bw), wide=.4 + .5 * k * (not hit), brow=.95, tilt=.14 * bw, z=-.06 * bw, arms=(1.1, lerp(2.4, 1.6, k) if not hit else 1.6), blink=lt - 1.3)
        s_ = .03 * math.exp(-7 * v) * math.sin(50 * v) * hit
        cam((lerp(.55, -.35, ease(u)), lerp(-.90, -.70, u), lerp(1.45, 1.25, u) + s_), (.05, 1.75, 1.08), 21, roll=lerp(-.04, .04, u) + s_)
        return {}
    return anim


def dial(s=5.2, y=3.7, cz=1.6, k=.85):
    Z.air("nav30", .8 * k)
    Z.lamps(1.05 * k, (0, 2.4, 1.4))
    O.parquet(-4, 6, 9)
    x = Z.Box(s, doors=False)
    x.E.location = (0, y, cz - .60 * s)
    return x


def s_where(S, T):
    """And where is the moon now? On the great dial the sun runs; where the moon should be, there is an empty hook; Ziad's finger on the empty place."""
    x = dial()
    for q in x.B.children_recursive + [x.B]:
        q.hide_render = True
    z = Z.ziad((-.30, 1.80, 0), .25)
    rg = K.prim("torus", "emp", K.pbr("z_emp", (.9, .4, .1), .4, emit=(1, .42, .08), es=1.), None, loc=(.42, 2.72, 1.98), rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.010, major_segments=60)

    def anim(t, lt, u):
        x.set(-1.0 + .3 * t, .80, 0)
        s = 1 + .10 * math.sin(7 * t)
        rg.location = (.115 * 5.2 * math.sin(.8), 2.70, 1.6 + .115 * 5.2 * math.cos(.8))
        rg.scale = (s, s, s)
        zi(T, t, z, (.62, -.12, 1.62, -.9, .1), (-.40, -.30, 1.05, -.3, .8), 1, yaw=lerp(.4, .0, seg(u, .45, .6)), brows=.8, blink=lt - .8)
        cam((lerp(-.65, .20, ease(u)), lerp(-1.05, -.75, u), lerp(1.15, 1.42, u)), (.08, 2.0, 1.38), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_late(S, T):
    """It is late for its appointment... The moon ball in a night cap comes round the corner, out of breath, hat askew; Burghi looks at his watch."""
    st = Z.town(.85)
    m = Z.moonball(None, (0, 0, 0), .27)
    ev = []
    for s in (-1, 1):
        e_ = K.empty("eye", (s * .09, -.245, .05), None)
        K.prim("uv_sphere", "eye", O.IVOR(), e_, scale=(.052, .030, .062), segments=30, ring_count=20)
        K.prim("uv_sphere", "eye", G.INK(), e_, loc=(0, -.024, -.008), scale=(.022, .012, .026), segments=24, ring_count=16)
        ev.append((e_, s))
    cp = K.empty("ncp", (0, 0, 0))
    V.lathe("ncp", [(.20, 0), (.21, .03), (.15, .14), (.08, .25), (.02, .32), (0, .33)], Z.NAVY(), cp, n=50)
    K.prim("uv_sphere", "ncp", O.GOLD(), cp, loc=(0, 0, .35), radius=.045, segments=26, ring_count=18)
    K.prim("torus", "ncp", O.GOLD(), cp, loc=(0, 0, .015), major_radius=.205, minor_radius=.028, major_segments=50)
    b = Z.burghi()

    def anim(t, lt, u):
        st(.30 * t)
        k = ease(seg(u, .05, .65))
        x, y = lerp(1.9, .48, k), 1.75
        z_ = .62 + .22 * abs(math.sin(6 * lt)) * (1 - .7 * k) + .03 * math.sin(9 * t)
        m.location, m.rotation_euler = (x, y, z_), (0, 0, .1)
        for e_, s in ev:
            e_.location = (x + s * .09, y - .250, z_ + .04)
        cp.location, cp.rotation_euler = (x + .04, y, z_ + .20), (0, .30 + .10 * math.sin(6 * lt), 0)
        bu(T, t, lt, b, -.40, 1.55, .35, look=(.5, lerp(-.7, .0, seg(u, .4, .5))), wide=.4, brow=-.5, tilt=.05, arms=(1.2, 1.75), blink=lt - 1.)
        cam((lerp(-.55, .25, ease(u)), lerp(-1.05, -.75, u), lerp(1.30, 1.10, u)), (.05, 1.7, .90), 21, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_clever(S, T):
    """This is the cleverest thing in the box! Ziad puts the pin back; the two wheels breathe again, one before the other; gold light on his face."""
    st = Z.town(.75)
    p = PinSlot((.42, 1.95, 1.22), .52, .10)
    z = Z.ziad((-.42, 1.70, 0), .45)
    K.light("POINT", (.1, 1.2, 1.5), 8, Z.AMB, .1)

    def anim(t, lt, u):
        st(.30 * t)
        k = ease(seg(u, .12, .42))
        a = 1.0 + 1.3 * max(0, lt - .42 * lt / max(u, 1e-3))
        p.set(a)
        zi(T, t, z, (lerp(.55, .62, k), -.50, lerp(1.10, 1.32, k), -.5, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.5, .1, seg(u, .55, .7)), brows=.8, blink=lt - 1.1)
        cam((lerp(.50, -.25, ease(u)), lerp(-.75, -.50, u), lerp(1.40, 1.32, u)), (.05, 1.7, 1.24), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def orbit(k=1.):
    """Space in ink blue: a small Earth, a stretched path, the moon on it. Returns set(M): place on the path from Kepler's law, e = .30 (much more than the real .055, so that one sees it)."""
    Z.air("nav30", .7 * k)
    K.world((.004, .008, .022), 1.)
    K.light("AREA", (-2.6, -1.2, 2.8), 160 * k, (1, .84, .56), 1., (0, 2.6, 1.3)).visible_glossy = False
    ec, A_ = .30, 1.30
    B_ = A_ * math.sqrt(1 - ec * ec)
    ea = K.prim("uv_sphere", "ear", K.pbr("z_ear", (.02, .20, .38), .35, coat=.6, bump=.2, bscale=6, col2=(.16, .30, .08), cscale=2.6), None, loc=(-A_ * ec * -1 - .39 + .0, 2.6, 1.3), radius=.24, segments=70, ring_count=46)
    ex = ea.location.x
    K.tube("orb", [(ex + A_ * (math.cos(a) - ec), 2.6, 1.3 + B_ * .62 * math.sin(a)) for a in np.linspace(0, 2 * PI, 120)], .006, O.GOLD(), None)
    m = Z.moonball(None, (0, 0, 0), .10)
    q = np.random.default_rng(3).random((260, 4))
    D = W.Dots(260, (1, .92, .76), 1.2, "str")
    D.set(np.column_stack([14 * (q[:, 0] - .5), 9 + 3 * q[:, 1], 1.3 + 8 * (q[:, 2] - .5)]), .012 * (.3 + q[:, 3]))
    TR = [K.prim("uv_sphere", "trl", K.pbr("z_tr%d" % i, (1, .8, .5), .5, emit=(1, .74, .36), es=1.2 - .10 * i), None, radius=.026 - .002 * i, segments=16, ring_count=12) for i in range(10)]

    def pos(M):
        E = M
        for _ in range(9):
            E = M + ec * math.sin(E)
        return ex + A_ * (math.cos(E) - ec), 1.3 + B_ * .62 * math.sin(E)

    def f(M):
        x, z = pos(M)
        m.location = (x, 2.6, z)
        for i, o in enumerate(TR):
            X, Z_ = pos(M - .09 * (i + 2))
            o.location = (X, 2.6, Z_)
        return x, z
    f.ea, f.m = ea, m
    return f


def s_speed(S, T):
    """Our moon does not walk at one speed. In space: the moon on its long path round the small Earth: there it rushes, there it strolls."""
    o = orbit()

    def anim(t, lt, u):
        o(2.4 * lt + 2.2)
        o.ea.rotation_euler.z = .5 * t
        cam((lerp(-.75, .55, ease(u)), lerp(-.75, -.45, u), lerp(2.1, 1.35, ease(u))), (-.15, 2.6, 1.28), 21, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_tired(S, T):
    """Does it get tired? Burghi fans the little moon with a pot lid; it sits on his claw and yawns."""
    st = Z.town(.85)
    b = Z.burghi()
    m = Z.moonball(None, (0, 0, 0), .16)
    mo = K.prim("uv_sphere", "mth", G.INK(), None, segments=30, ring_count=20)
    ey = [K.tube("eyl", [(-.026, 0, 0), (0, -.006, -.010), (.026, 0, 0)], .006, G.INK(), None) for _ in range(2)]
    ld = V.lathe("pld", [(.17, 0), (.17, .01), (.10, .04), (.02, .05), (.02, .08), (0, .08)], O.BRASS(), None, n=70)

    def anim(t, lt, u):
        st(.30 * t)
        z_ = 1.12 + .012 * math.sin(2 * t)
        m.location = (.32, 1.08, z_)
        y = max(0, math.sin(PI * seg(u, .30, .85)))
        mo.location, mo.scale = (.32, .930, z_ - .045), (.022 + .012 * y, .012, .006 + .036 * y)
        for o, s in zip(ey, (-1, 1)):
            o.location = (.32 + s * .052, .935, z_ + .035)
        f = math.sin(12 * lt)
        ld.location, ld.rotation_euler = (-.42 + .08 * f, 1.10, 1.20), (PI / 2 - .2, 0, .8 + .35 * f)
        bu(T, t, lt, b, -.08, 1.52, .12, look=(.6, .1), wide=.3, brow=-.7, tilt=.12, arms=(1.85 + .10 * f, 1.85), blink=lt - .8)
        cam((lerp(.45, -.10, ease(u)), lerp(-.70, -.45, u), lerp(1.35, 1.25, u)), (.02, 1.4, 1.12), 23, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_near(S, T):
    """Near to us? It runs. Far from us? It takes its time. We ride with the moon: close past the Earth, everything streaks; out there it slows down, and drinks tea."""
    o = orbit()
    cu = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.022, 0), (.036, .03), (.038, .055), (.034, .055), (.030, .03), (0, .008)], O.IVOR(), cu, n=40)
    K.prim("torus", "cup", O.IVOR(), cu, loc=(.044, 0, .030), rot=(PI / 2, 0, 0), major_radius=.015, minor_radius=.004, major_segments=24)

    def anim(t, lt, u):
        M = lerp(-.95, .75, ease(seg(u, .0, .48))) if u < .48 else lerp(PI - .75, PI + .15, seg(u, .48, 1.))
        x, z = o(M)
        o.ea.rotation_euler.z = .5 * t
        o.m.rotation_euler.z = .3
        k = u >= .48
        cu.location = (x + .15, 2.50, z + .02 + .02 * math.sin(3 * t)) if k else (0, 50, 0)
        cu.rotation_euler.y = -.5 * max(0, math.sin(2.2 * lt))
        if not k:
            cam((x + lerp(.65, .15, u * 2), 1.30, z + .30), (x - .12, 2.6, z - .02), 24, roll=lerp(-.20, .12, u * 2))
        else:
            v = seg(u, .48, 1.)
            cam((x + lerp(-.45, .10, v), lerp(1.35, 1.65, v), z + .14), (x + .06, 2.6, z), 26, roll=lerp(-.04, .03, v))
        return {}
    return anim


def s_how(S, T):
    """And how did the box know that? Burghi upside down between the wheels, a colander full of question... no: with his ear on the axle."""
    st = Z.town(.9)
    p = PinSlot((.50, 1.95, 1.05), .52, .10)
    b = Z.burghi()

    def anim(t, lt, u):
        st(.30 * t)
        p.set(1.4 * t)
        bu(T, t, lt, b, -.30, 1.62, .55, look=(.9 * math.cos(1.4 * t), .7 * math.sin(1.4 * t)), wide=.8, brow=-.5, tilt=.22, arms=(1.2, 1.9), blink=lt - 1.)
        cam((lerp(-.50, .35, ease(u)), lerp(-.80, -.60, u), lerp(1.35, 1.15, u)), (.08, 1.7, 1.06), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_pin(S, T):
    """With a small pin in a slot. Close: the red pin slides up and down in the slot of the front wheel; now it is near the middle, now far; the gold wheel hurries and waits."""
    Z.air("nav30", .8)
    Z.lamps(1.0, (0, 2.3, 1.3))
    p = PinSlot((.0, 2.3, 1.3), .85, .15)

    def anim(t, lt, u):
        p.set(1.5 * t)
        x, z = p.q.location.x, 1.3 + p.q.location.z
        k = ease(seg(u, .0, .35)) * (1 - ease(seg(u, .75, 1.)))
        cam((lerp(-.55, .40, ease(u)), lerp(-.35, .45, k), 1.45), (.5 * k * x, 2.3, lerp(1.3, .5 * (z + 1.3), k)), lerp(22, 25, k), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_middles(S, T):
    """Between the middles of the two wheels: about one millimetre! Ziad's finger and thumb show a hair; between them the two shining points."""
    Z.air("nav30", .8)
    Z.lamps(1.0, (0, 1.9, 1.3))
    p = PinSlot((.45, 2.05, 1.30), .62, .075)
    z = Z.ziad((-.42, 1.75, 0), .40)
    L_ = [K.pbr("z_md%d" % i, (1, .8, .4), .3, emit=c, es=0) for i, c in enumerate(((1, .55, .12), (1, .90, .62)))]
    for o, m in zip(p.C, L_):
        o.data.materials[0] = m
    p.C[0].location.y = p.C[1].location.y = -.13

    def anim(t, lt, u):
        p.set(1.2 * t)
        for m in L_:
            OK.ES(m, .8 + 1.4 * (.5 + .5 * math.sin(8 * t)))
        zi(T, t, z, (.60, -.42, 1.28, -.6, .05), (-.30, -.19, .98, 1.05, .35), 1, yaw=.42, pitch=.03, brows=.9, blink=lt - .8)
        cam((lerp(-.35, .50, ease(u)), lerp(-.65, -.05, ease(u)), lerp(1.45, 1.38, u)), (lerp(.05, .38, ease(u)), 1.9, 1.28), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_purpose(S, T):
    """So it is crooked... on purpose! Burghi tilts himself, his tie, his colander, the whole picture; very content."""
    st = Z.town(.95)
    p = PinSlot((.62, 2.10, 1.15), .52, .10)
    b = Z.burghi()

    def anim(t, lt, u):
        st(.30 * t)
        p.set(1.5 * t)
        k = ease(seg(u, .40, .62))
        bu(T, t, lt, b, -.18, 1.5, .08, look=(.6 * (1 - k), .2), wide=.4, brow=.95, tilt=.36 * k, arms=(1.3 + .5 * k, 1.3 + .9 * k), blink=lt - .7)
        cam((lerp(.35, -.15, u), lerp(-.80, -.55, u), lerp(1.30, 1.20, u)), (.05, 1.5, 1.08), 22, roll=lerp(0, .26, k))
        return {}
    return anim
