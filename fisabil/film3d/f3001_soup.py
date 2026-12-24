"""FILM 30, scene 1: something ticks in Burghi's soup.

Lines: 0 B my soup is ticking! | 1 Z do not eat! give me the spoon | 2 B this is not a potato... | 3 Z a box, more than two thousand years old | 4 B and it still ticks? | 5 Z and it knows when the sun goes dark: the month, the hour | 6 B then inside it there is... a tiny scholar! | 7 Z I do not think so | 8 B and they live in there without rent! | 9 Z come, let us look for them"""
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
SOURCES = [(3, 3, "National Geographic"), (5, 5, "Freeth, 2014")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_rings)), dict(t0=w(0) - .3, f=live(s_ear)), dict(t0=w(1) - .3, f=live(s_spoon)), dict(t0=w(2) - .3, f=live(s_potato)), dict(t0=w(3) - .3, f=live(s_age)), dict(t0=w(4) - .3, f=live(s_still)),
            dict(t0=w(5) - .3, f=live(s_dark)), dict(t0=g(5, .52), f=live(s_hour)), dict(t0=w(6) - .3, f=live(s_tiny)), dict(t0=w(7) - .3, f=live(s_no)), dict(t0=w(8) - .3, f=live(s_rent)), dict(t0=w(9) - .3, f=live(s_enter))]


def beat(t):
    """One tick a second: 1 at the tick, then quickly 0."""
    return math.exp(-7 * (t % 1))


SOUP = (.80, .20, .025)


class Rings:
    """Waves on the soup: one ring with every tick, inside a pot at loc (scale s)."""

    def __init__(self, loc, s=1.):
        self.l, self.s = loc, s
        self.o = [K.prim("torus", "rip", K.pbr("z_rip", (.95, .36, .06), .1, coat=1., emit=(.95, .30, .03), es=.35), None, major_radius=1, minor_radius=.05, major_segments=80) for _ in range(3)]

    def set(self, t):
        for i, o in enumerate(self.o):
            a = t % 1 + i
            r = self.s * .27 * min(1, a / 2.2)
            o.scale = (r, r, .10 * r + .001)
            o.location = (self.l[0], self.l[1], self.l[2] + self.s * .262)
            o.hide_render = a > 2.2


def s_rings(S, T):
    """Night in the blue kitchen. A pot of red soup on the table; no fire under it. From above we sink towards it: with every tick a ring runs over the soup."""
    Z.kitchen(.75)
    P.table(0, 1.35, .63, .85)
    p = OK.Pot((0, 1.35, .63), 1.15, lid=False, soup=SOUP, seed=30)
    r = Rings((0, 1.35, .63), 1.15)
    sp = P.spoon((.62, 1.0, .66))
    sp.rotation_euler.z = -.5

    def anim(t, lt, u):
        p.set(t, .10, .25)
        r.set(t)
        p.E.rotation_euler = (.012 * beat(t), .02 * beat(t), 0)
        sp.location.z = .66 + .012 * beat(t)
        k = ease(u)
        cam((lerp(.05, -.40, k), lerp(.35, -.55, k), lerp(2.75, 1.75, k)), (0, lerp(1.36, 1.5, k), lerp(.80, 1.0, k)), lerp(26, 24, u), roll=lerp(-.20, .03, k))
        return {}
    return anim


def s_ear(S, T):
    """My soup is ticking! Burghi, colander on, lays his head on the pot; jumps with every tick."""
    Z.kitchen(.85)
    P.table(.42, 1.35, .63, .72)
    p = OK.Pot((.45, 1.35, .63), .95, lid=False, soup=SOUP, seed=30)
    r = Rings((.45, 1.35, .63), .95)
    b = Z.burghi()

    def anim(t, lt, u):
        q = beat(t)
        p.set(t, .10, .3)
        r.set(t)
        p.E.rotation_euler = (0, .05 * q, 0)
        bu(T, t, lt, b, -.42 - .04 * q, 1.45, .35, z=.05 * q, look=(.9, -.3), brow=lerp(-.3, .7, u), wide=.4 + .6 * q, tilt=.30 - .16 * q, arms=(1.3, 1.9 + .3 * q), blink=lt - 1.3)
        cam((lerp(-.75, .10, ease(u)), lerp(-.85, -.65, u), lerp(1.25, 1.45, u)), (.02, 1.4, 1.02), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_spoon(S, T):
    """Do not eat! Ziad's hand shoots over the table; the ladle flies from claw to hand."""
    Z.kitchen(.85, win=None)
    P.table(.0, 1.25, .63, .85)
    p = OK.Pot((.10, 1.30, .63), .95, lid=False, soup=SOUP, seed=30)
    z, b = Z.ziad((-.72, 1.95, 0), .40), Z.burghi()
    sp = P.spoon((0, 0, 0))
    sp.scale = (1.9,) * 3

    def anim(t, lt, u):
        p.set(t, .10, .3)
        k = seg(u, .30, .52)
        x, y, h = lerp(.52, -.36, k), lerp(1.45, 1.42, k), lerp(1.12, 1.26, k) + .35 * math.sin(PI * k)
        sp.location, sp.rotation_euler = (x, y, h), (.3, 2 * PI * k, .4)
        zi(T, t, z, (.46, -.46, lerp(1.10, 1.30, ease(seg(u, .05, .3))), -.4, .4), (-.40, -.24, lerp(.95, 1.35, seg(u, .0, .15)), -.4, .5), 1, yaw=.45, pitch=.05, brows=.5, blink=lt - 1.5)
        bu(T, t, lt, b, .80, 1.62, -.45, look=(-.8, .3 * k), wide=.3 + .7 * seg(u, .2, .4), brow=-.4, arms=(1.0 + .9 * (1 - k), 1.2), blink=lt - 1.2)
        cam((lerp(.45, -.15, ease(u)), lerp(-1.25, -1.0, u), lerp(1.65, 1.40, u)), (.05, 1.6, 1.14), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_potato(S, T):
    """This is not a potato... From the soup, close: the ladle lifts something square; soup runs off it; two great eyes behind."""
    Z.kitchen(.8, win=None)
    P.table(0, 1.0, .63, .85)
    p = OK.Pot((0, .95, .63), 1.15, lid=False, soup=SOUP, seed=30)
    r = Rings((0, .95, .63), 1.15)
    x = Z.Box(.30)
    sp = P.spoon((0, 0, 0))
    sp.scale = (2.2,) * 3
    b = Z.burghi()
    D = W.Dots(60, SOUP, .4, "drp")
    q = np.random.default_rng(2).random((60, 4))

    def anim(t, lt, u):
        p.set(t, .10, .5)
        r.set(t)
        k = ease(seg(u, .08, .55))
        zz = lerp(.72, 1.13, k)
        x.set(door=0)
        x.E.location, x.E.rotation_euler = (.0, .93, zz), (.10 * math.sin(2 * t), .10 * math.sin(1.7 * t), .35 + .25 * u)
        sp.location, sp.rotation_euler = (.0, 1.02, zz - .01), (0, 0, PI)
        a = (q[:, 0] + 1.3 * t) % 1
        D.set(np.column_stack([.0 + .20 * (q[:, 1] - .5), .93 + .10 * (q[:, 2] - .5), zz - (zz - .93) * a ** 2]), .012 * (.3 + q[:, 3]) * (zz > .95) * (1 - .6 * u))
        bu(T, t, lt, b, .0, 1.78, .0, look=(0, lerp(-.6, .1, k)), wide=.9 * k, brow=-.7, tilt=.10 * math.sin(2 * lt), arms=(1.5, 1.5), blink=lt - 2.)
        cam((lerp(.40, -.22, ease(u)), lerp(-.55, -.40, u), lerp(1.55, 1.32, u)), (0, 1.3, lerp(1.0, 1.20, u)), 23, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_age(S, T):
    """A box; more than two thousand years old! It stands on the table, the camera walks round it; sand, shells and salt fall off, the bronze begins to shine."""
    Z.air("nav30", .8)
    Z.lamps(1.1, (0, 1.6, 1.1))
    P.table(0, 1.6, .55, .8)
    x = Z.Box(1.05)
    x.E.location = (0, 1.6, .55)
    D = W.Dots(420, (.56, .44, .24), 0, "crs")
    q = np.random.default_rng(3).random((420, 5))

    def anim(t, lt, u):
        x.set(.4 + .25 * t, 3.2 * t, 1.2 * t, .1, ease(seg(u, .30, .65)))
        x.E.rotation_euler.z = lerp(-.55, .25, u)
        k = np.clip((u - .10 - .45 * q[:, 0]) / .22, 0, 1)
        a = x.E.rotation_euler.z
        X, Y_ = .72 * (q[:, 1] - .5), np.full(420, -.20)
        px, py = X * math.cos(a) - Y_ * math.sin(a), X * math.sin(a) + Y_ * math.cos(a)
        D.set(np.column_stack([px * (1 + .7 * k), 1.6 + py - .30 * k, np.maximum(.57, .58 + 1.05 * q[:, 2] - 1.3 * k ** 2)]), .030 * (.35 + q[:, 3]))
        cam((lerp(-.55, .35, ease(u)), lerp(-.55, -.80, u), lerp(1.35, 1.55, u)), (.0, 1.6, 1.10), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_still(S, T):
    """Two thousand years, and it still ticks? Burghi upside down over the box, colander falling to his brow, one eye at the keyhole."""
    Z.kitchen(.85)
    P.table(0, 1.35, .55, .8)
    x = Z.Box(.62)
    x.E.location = (-.30, 1.35, .55)
    b = Z.burghi()

    def anim(t, lt, u):
        q = beat(t)
        x.set(.4, 2 * t, 0, .1, .12 * q)
        x.E.location.z = .55 + .012 * q
        bu(T, t, lt, b, .50, 1.55, -.30, z=.02 * q, look=(-1, -.4), brow=lerp(-.2, .8, u), wide=.35 + .5 * q, tilt=-.35 + .1 * math.sin(3 * lt), arms=(1.8, 1.1), blink=lt - 1.4)
        cam((lerp(.35, -.35, ease(u)), lerp(-.60, -.75, u), lerp(1.05, 1.30, u)), (.05, 1.45, 1.05), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_dark(S, T):
    """And it knows when the sun goes dark. The box, doors open, on a dark hill; the moon slides over the sun behind it."""
    Z.air("ecl30", 1.)
    a, b_ = np.meshgrid(np.linspace(-9, 9, 90), np.linspace(-3, 12, 60))
    K.mesh("hil", np.stack([a, b_, .52 - .035 * (a ** 2 + .5 * (b_ - 1.8) ** 2) + .04 * CO.noise(a, b_, 4)], -1).reshape(-1, 3), OK.grid(90, 60), K.pbr("z_hil", (.11, .10, .07), .95, bump=1., bscale=8, col2=(.05, .07, .06), cscale=2), None)
    x = Z.Box(.95)
    x.E.location = (-.42, 1.8, .50)
    x.E.rotation_euler.z = .30
    s = Z.Sun((2.6, 16, 5.5), 1.5)
    K.light("AREA", (-1.7, -.4, 1.9), 42, (1, .78, .46), .8, (-.4, 1.8, 1.0)).visible_glossy = False

    def anim(t, lt, u):
        x.set(.4 + .1 * t, .4 + .1 * t + 1.2 * (1 - u), t, .3 + .1 * u, 1)
        s.set(lerp(-.75, .0, min(1, u / .80)), t)
        cam((lerp(-.70, -.10, ease(u)), lerp(-1.20, -1.35, u), lerp(.95, 1.12, u)), (.10, 1.9, lerp(1.20, 1.36, u)), 23, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_hour(S, T):
    """In which month, and at which hour! Close to the dial: the needle runs over the gold marks; the pointer stops, a spark."""
    Z.air("nav30", .8)
    Z.lamps(1., (0, 1.6, 1.3))
    x = Z.Box(2.6, doors=False)
    x.E.location = (0, 1.9, -.45)
    D = W.Dots(50, (1, .72, .22), 2., "spk")
    q = np.random.default_rng(5).random((50, 3))

    def anim(t, lt, u):
        a = lerp(-2.4, .85, ease(seg(u, .0, .62)))
        x.set(a, a - .02, 0, .2)
        k = seg(u, .62, .95)
        r = .30 * k * (.4 + q[:, 0])
        c = (.62 * math.sin(.85), 1.44, 1.11 + .62 * math.cos(.85))
        D.set(np.column_stack([c[0] + r * np.cos(2 * PI * q[:, 1]), np.full(50, c[1]), c[2] + r * np.sin(2 * PI * q[:, 1])]), .012 * (.3 + q[:, 2]) * math.sin(PI * k))
        cam((lerp(-.75, .40, ease(u)), lerp(.05, -.10, u), lerp(1.10, 1.45, u)), (lerp(-.15, .20, u), 1.5, lerp(1.10, 1.25, u)), 24, roll=lerp(-.10, .06, u))
        return {}
    return anim


def room():
    """The home of the tiny scholar, as Burghi sees it: a cut-open box with a bed, a desk, a lamp, a shelf of rolls, a small window with a moon."""
    Z.air("nav30", .6)
    Z.lamps(.5, (0, 1.8, 1.1))
    w = Z.WD(1)
    for x in (-1.05, 1.05):
        K.prim("cube", "rom", w, None, loc=(x, 1.9, 1.05), scale=(.045, .55, .80), size=2, bevel=.01)
    for z in (.27, 1.84):
        K.prim("cube", "rom", w, None, loc=(0, 1.9, z), scale=(1.09, .55, .035), size=2, bevel=.01)
    for i in range(7):
        K.prim("cube", "rom", Z.WD(i), None, loc=(-.90 + .30 * i, 2.44, 1.05), scale=(.147, .03, .80), size=2, bevel=.008)
    for i, (x, z, r, n) in enumerate(((-.62, 1.38, .30, 28), (-.12, 1.52, .22, 20), (.72, 1.42, .30, 28))):
        Z.gear(r, n, None, (x, 2.36, z), None, .04)
    K.prim("cube", "dsk", O.WOOD(1), None, loc=(.38, 1.75, .66), scale=(.36, .20, .022), size=2, bevel=.008)
    for x in (.08, .68):
        K.prim("cube", "dsk", O.WOOD(0), None, loc=(x, 1.75, .47), scale=(.022, .16, .18), size=2)
    K.prim("cube", "bed", O.WOOD(1), None, loc=(-.66, 1.85, .40), scale=(.32, .28, .06), size=2, bevel=.02)
    K.prim("cube", "bed", Z.TERRA(), None, loc=(-.66, 1.85, .49), scale=(.31, .27, .055), size=2, bevel=.05)
    K.prim("uv_sphere", "bed", O.IVOR(), None, loc=(-.88, 1.85, .57), scale=(.10, .18, .05), segments=30, ring_count=20)
    for i in range(6):
        K.prim("cylinder", "rol", Z.CREAM(), None, loc=(.20 + .09 * (i % 3), 1.85, .71 + .07 * (i // 3)), rot=(PI / 2, 0, 0), radius=.034, depth=.22, vertices=24)
    K.prim("ico_sphere", "lmp", K.pbr("z_lmp", (1, .8, .45), .3, emit=(1, .62, .20), es=1.6), None, loc=(.62, 1.72, .80), scale=(.05, .05, .07), subdivisions=4)
    K.light("POINT", (.52, 1.50, 1.05), 11, Z.AMB, .08)


def s_tiny(S, T):
    """Then inside it lives... a tiny scholar! Burghi's dream: the box cut open, a small old scholar at a small desk writes by lamplight, looks up, waves."""
    room()
    f = Z.folk("expert1", (.02, 1.72, .30), -.35, .62)
    q_ = K.empty("qil", (0, 0, 0))
    K.tube("qil", [(0, 0, 0), (.02, .02, .10), (.05, .03, .19)], .010, O.IVOR(), q_, [.3, 1.2, .3])

    def anim(t, lt, u):
        k = ease(seg(u, .50, .68))
        f.pose(t, look=(lerp(.7, -.1, k), lerp(-.6, .1, k)), yaw=lerp(.35, -.15, k), nod=lerp(.22, 0, k), wide=.6 * k, talk=0, a=(.55, -.35, lerp(.62, .66, k) + .01 * math.sin(20 * t) * (1 - k)), b=(-.50, -.25, lerp(.55, 1.25 + .08 * math.sin(11 * t), k)), blink=lt - 1.2)
        q_.location = (.36 + .03 * math.sin(4 * t) * (1 - k), 1.55, .70)
        cam((lerp(-.65, .10, ease(u)), lerp(-1.55, -.80, ease(u)), lerp(1.45, 1.05, u)), (.05, 1.8, lerp(1.05, .98, u)), 24, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_no(S, T):
    """I do not think so, Burghi. Ziad behind the box, chin on it, looks at us."""
    Z.kitchen(.85)
    P.table(0, 1.35, .55, .8)
    x = Z.Box(.48)
    x.E.location = (.10, 1.25, .55)
    z = Z.ziad((-.12, 1.85, 0), .05)

    def anim(t, lt, u):
        x.set(.4, 2 * t, 0, .1, .4)
        zi(T, t, z, (.36, -.46, 1.02, -.3, .5), (-.34, -.44, 1.05, -.3, .5), 1, yaw=.12 * math.sin(2.6 * lt), pitch=.06, tilt=.14 * u, brows=.6, blink=lt - .9)
        cam((lerp(.40, .05, u), lerp(-.75, -.55, u), lerp(1.45, 1.35, u)), (.0, 1.6, 1.24), 23, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_rent(S, T):
    """And lives there without rent! Burghi unrolls a bill, longer and longer; it falls over the table's edge and runs over the floor to us."""
    Z.kitchen(.85, win=None)
    b = Z.burghi()
    n = 90
    s_, v_ = np.meshgrid(np.linspace(0, 1, n), (-1, 1))
    pp = K.mesh("bil", np.zeros((2 * n, 3)), OK.grid(n, 2), K.pbr("z_bil", (.80, .68, .46), .85, emit=(.8, .65, .4), es=.06), None)
    pp.modifiers.new("t", "SOLIDIFY").thickness = .004
    L_ = [K.prim("cube", "blt", G.INK() if i % 4 else Z.TERRA(), None, scale=(.07 - .02 * (i % 3), .003, .006), size=2) for i in range(22)]

    def path(s):
        """Point and tangent of the paper at length s from the claw: down, a curve, along the floor to the camera."""
        if s < .72:
            return 1.16, 1.02 - s, 0.
        if s < 1.03:
            a = (s - .72) / .20
            return 1.16 - .20 * (1 - math.cos(min(a, PI / 2))), .30 - .0 - .20 * math.sin(min(a, PI / 2)) - .07, min(a, PI / 2)
        return .96 - (s - 1.03), .030 + .012 * math.sin(9 * s), PI / 2

    def anim(t, lt, u):
        L = lerp(.25, 2.3, ease(seg(u, .06, .80)))
        P_ = np.array([path(L * s) for s in s_[0]])
        A.put(pp, np.concatenate([np.column_stack([np.full(n, .02 + q * .13), P_[:, 0], P_[:, 1]]) for q in (-1, 1)]))
        for i, o in enumerate(L_):
            s = .10 + .10 * i
            y, z, a = path(s)
            o.hide_render = s > L - .04
            o.location, o.rotation_euler = (.0, y - .006 * math.cos(a), z + .006 * math.sin(a)), (-a, 0, 0)
        bu(T, t, lt, b, .02, 1.60, .02, look=(0, lerp(.1, -.6, u)), brow=.9, wide=.4, tilt=.07 * math.sin(5 * lt), arms=(1.55, 1.55), blink=lt - 1.1)
        cam((lerp(-.60, .30, ease(u)), lerp(-1.05, -1.45, u), lerp(1.10, 1.50, u)), (.0, 1.35, lerp(1.0, .78, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_enter(S, T):
    """Come, let us look for them. The box as high as a house; the doors swing open, honey light falls out; two small figures walk in."""
    Z.air("nav30", .9)
    Z.lamps(.8, (0, 2.6, 1.4))
    O.parquet(-4, 7, 9)
    x = Z.Box(3.1)
    x.E.location = (0, 4.4, 0)
    z, b = Z.ziad((-.35, 1.4, 0), PI), Z.burghi()
    m = K.pbr("z_glo", (1, .8, .4), .5, emit=(1, .60, .18), es=0)
    K.prim("cube", "glo", m, None, loc=(0, 3.905, 1.62), scale=(.86, .01, 1.48), size=2)
    l = K.light("AREA", (0, 3.75, 1.5), 0, Z.AMB, 1.6, (0, 1, .6))
    l.visible_camera = False

    def anim(t, lt, u):
        k = ease(seg(u, .10, .60))
        x.set(.4, 2 * t, 0, .1, k)
        OK.ES(m, 1.3 * k)
        l.data.energy = 190 * k
        y = lerp(1.35, 2.7, u)
        z.location = (-.38, y, 0)
        s = math.sin(7 * t)
        zi(T, t, z, (.26, -.14 * s, .92, -.1, .7), (-.26, .14 * s, .92, -.1, .7), 1, yaw=.25, blink=lt - 1.)
        bu(T, t, lt, b, .42, y - .12, PI - .25, look=(.5, .3), wide=.6, brow=.5, tilt=.05 * s, arms=(1.2 + .3 * s, 1.2 - .3 * s), blink=lt - 1.2)
        cam((lerp(.85, -.30, ease(u)), lerp(-1.75, -1.30, u), lerp(.75, 1.25, u)), (0, 3.0, lerp(1.55, 1.40, u)), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim
