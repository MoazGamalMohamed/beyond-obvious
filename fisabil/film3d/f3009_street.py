"""FILM 30, scene 9: behind the box: a street that winds round itself, 223 steps, and at some doors the dark waits.

Lines: 0 Z and behind the box... the most important secret: a path that winds round itself | 1 B and how many steps has it? | 2 Z two hundred and twenty three; and every step is a month | 3 B and why this strange number? | 4 Z because the eclipse comes back after them, and looks like the first one! | 5 B like a series they show again! | 6 Z and on some of the months they wrote: sun or moon, and at which hour | 7 B an appointment with the dark! | 8 Z and the hours were not always exact; but... without electricity!"""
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
SOURCES = [(2, 2, "Scientific American"), (4, 4, "Freeth, 2014"), (6, 6, "Freeth, 2014"), (8, 8, "Freeth, 2014")]
N_ = 223
MARKS = [m for m in range(2, N_, 6)]                                 # the months with an appointment (about every sixth)


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_round)), dict(t0=w(0) - .3, f=live(s_behind)), dict(t0=g(0, .52), f=live(s_path)), dict(t0=w(1) - .3, f=live(s_many)), dict(t0=w(2) - .3, f=live(s_count)), dict(t0=w(3) - .3, f=live(s_odd)),
            dict(t0=w(4) - .3, f=live(s_again)), dict(t0=g(4, .55), f=live(s_twins)), dict(t0=w(5) - .3, f=live(s_series)), dict(t0=w(6) - .3, f=live(s_marks)), dict(t0=w(7) - .3, f=live(s_date)), dict(t0=w(8) - .3, f=live(s_hours)),
            dict(t0=g(8, .58), f=live(s_plug))]


def at(q, turns=4, r0=1.05, dr=.98):
    """Point and direction of the path at q = 0 (middle) .. 1 (outside). Steps have the same length."""
    r1 = r0 + dr * turns
    r = math.sqrt(r0 * r0 + q * (r1 * r1 - r0 * r0))
    a = -PI / 2 + 2 * PI * (r - r0) / dr
    return r * math.cos(a), r * math.sin(a), a + PI / 2


def road(c=(0, 5.2, 0), lamps_=True, k=1.):
    """The street of the months as a snail of stone slabs in the night; at the marked ones stand lamps: a gold sun or an ivory moon. Returns (E, lamps, slabs' set(i0) = up to which one they are lit)."""
    E = K.empty("rod", c)
    ms = [K.pbr("z_sl0", (.34, .24, .12), .7, bump=.7, bscale=9), K.pbr("z_sl1", (.27, .185, .095), .7, bump=.7, bscale=9), K.pbr("z_slm", (.62, .34, .07), .3, coat=.8, emit=(1, .52, .12), es=.25)]
    V_, F_ = [[], [], []], [[], [], []]
    for i in range(N_):
        q0, q1 = (i + .06) / N_, (i + .94) / N_
        p0, p1 = at(q0), at(q1)
        j = 2 if i in MARKS else i % 2
        v, f = V_[j], F_[j]
        n = len(v)
        for x, y, a in (p0, p1):
            nx, ny = math.cos(a - PI / 2), math.sin(a - PI / 2)
            for s in (-.36, .36):
                for z in (-.10, .04):
                    v.append((x + s * nx, y + s * ny, z))
        f += [(n + 1, n + 3, n + 7, n + 5), (n, n + 1, n + 5, n + 4), (n + 2, n + 6, n + 7, n + 3), (n, n + 2, n + 3, n + 1), (n + 4, n + 5, n + 7, n + 6)]
    for j in range(3):
        o = K.mesh("rod", V_[j], F_[j], ms[j], E, smooth=False)
        o.modifiers.new("b", "BEVEL").width = .008
    K.prim("cylinder", "rod", K.pbr("z_gr3", (.012, .030, .070), .5, bump=.3, bscale=5), E, loc=(0, 0, -.12), radius=9, depth=.06, vertices=90)
    L_ = []
    if lamps_:
        gs, gm = K.pbr("z_lsn", (1, .7, .2), .4, emit=(1, .56, .14), es=1.6), K.pbr("z_lmo", (.95, .92, .82), .4, emit=(1, .92, .74), es=1.1)
        for n, i in enumerate(MARKS):
            x, y, a = at((i + .5) / N_)
            x, y = x + .44 * math.cos(a - PI / 2), y + .44 * math.sin(a - PI / 2)
            K.tube("lmp", [(x, y, 0), (x, y, .55)], .012, O.BRASS(), E)
            L_.append(K.prim("ico_sphere", "lmp", gs if n % 5 in (1, 3) else gm, E, loc=(x, y, .62), radius=.065, subdivisions=4))
    return E, L_


def night(k=1., tgt=(0, 3.4, .8)):
    Z.air("nav30", .85 * k, tgt)
    K.world((.006, .011, .026), 1.)
    K.light("AREA", (-3.6, -1.0, 4.6), 300 * k, (1, .78, .46), 1.6, tgt).visible_glossy = False
    K.light("AREA", (4.2, 3.0, 4.2), 260 * k, Z.SKYL, 1.8, tgt).visible_glossy = False


def s_round(S, T):
    """The box from outside in the dark: we go round it, front, side... and at the back something shines through the slits: two great snails of light."""
    Z.air("nav30", .7)
    Z.lamps(.9, (0, 1.9, 1.2))
    O.parquet(-4, 6, 9)
    a_ = K.empty("two", (0, 2.1, .28))
    f, b = Z.Box(1.75, doors=False, par=a_), Z.Box(1.75, back=True, doors=False, par=a_)
    b.E.rotation_euler.z, b.E.location.y = PI, .02
    l = K.light("AREA", (0, .2, 1.6), 0, Z.AMB, .6, (0, 2, 1.2))
    l.visible_glossy = False

    def anim(t, lt, u):
        f.set(.6 + .2 * t, 2 + t, 1.5 * t)
        b.set(0, 0, 0, .1 + .10 * t)
        a_.rotation_euler.z = lerp(.35, PI + .10, ease(u))
        l.data.energy = 45 * seg(u, .55, .9)
        cam((lerp(-.45, .25, u), lerp(-.85, -.65, u), lerp(1.55, 1.25, u)), (0, 2.1, 1.18), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_behind(S, T):
    """And behind the box... the most important secret. Ziad pulls a dark curtain aside with one finger on his lips; gold light on his face."""
    Z.air("nav30", .7)
    Z.lamps(.7, (0, 1.8, 1.2))
    n, k = 90, 20
    a, b = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, k))
    cu = K.mesh("crt", np.zeros((n * k, 3)), OK.grid(n, k), Z.NAVY(), None)
    cu.modifiers.new("t", "SOLIDIFY").thickness = .012
    x = Z.Box(4.2, back=True, doors=False)
    x.E.location = (.55, 4.2, -.65)
    z = Z.ziad((-.55, 1.75, 0), .45)
    l = K.light("AREA", (.7, 3.0, 1.4), 0, Z.AMB, .7, (-.5, 1.6, 1.4))
    l.visible_glossy = False

    def anim(t, lt, u):
        q = ease(seg(u, .20, .75))
        x0 = lerp(-.30, 1.15, q)
        A.put(cu, np.stack([x0 + (2.6 - x0) * a, 2.35 + lerp(.05, .13, q) * np.sin(44 * a + .6 * np.sin(3 * b)), 3.2 * b], -1).reshape(-1, 3))
        x.set(0, 0, 0, .3 + .02 * t)
        l.data.energy = 70 * q
        zi(T, t, z, (lerp(.42, .85, q), -.10, 1.35, -.4, .3), (-.06, -.24, 1.42, -1.0, .1), 1, yaw=lerp(.0, .45, seg(u, .3, .45)), brows=.8, blink=lt - .7)
        cam((lerp(.45, -.20, ease(u)), lerp(-.85, -.55, u), 1.42), (.10, 2.0, 1.30), 22, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_path(S, T):
    """A path that winds round itself. From above: a snail of stone slabs with little lamps in the blue night, two small figures in the middle; we screw ourselves down to them."""
    night()
    E, L_ = road()
    z, b = Z.ziad((-.30, 5.1, .0), 0), Z.burghi()

    def anim(t, lt, u):
        E.rotation_euler.z = .06 * t
        zi(T, t, z, R1, R2, 1, yaw=.2, pitch=-.1, blink=9)
        bu(T, t, lt, b, .35, 5.0, .2, look=(.6 * math.sin(t), .8), wide=.8, arms=(1.4, 1.4), blink=9)
        k = ease(u)
        a = lerp(-2.4, -1.5, k)
        r = lerp(4.6, 5.6, k)
        cam((r * math.cos(a) * .8, 5.2 + r * math.sin(a), lerp(6.6, 2.9, k)), (0, 5.1, .1), 21, roll=lerp(.25, -.02, k))
        return {}
    return anim


def s_many(S, T):
    """And how many steps has it? Burghi puts his wheel on the first slab, counts on his claws, runs out of claws."""
    night(.9, (0, 2.2, .9))
    E, L_ = road((0, 3.0, 0))
    b = Z.burghi()

    def anim(t, lt, u):
        k = seg(u, .1, .5)
        bu(T, t, lt, b, lerp(-.40, .05, ease(k)), 1.85, .10, z=.05, look=(.3 * math.sin(5 * lt), lerp(-.7, .1, seg(u, .5, .65))), wide=.6, brow=-.4, tilt=.08 * math.sin(3 * lt), arms=(1.75 + .15 * math.sin(9 * lt), 1.75 - .15 * math.sin(9 * lt)), blink=lt - .8)
        cam((lerp(-.75, .30, ease(u)), lerp(-.75, -.45, u), lerp(1.75, 1.30, u)), (0, 2.1, .85), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_count(S, T):
    """Two hundred and twenty three; every step is a month. The camera flies low along the slabs, round after round; under Ziad's feet each slab lights up, clack, clack."""
    night(1.)
    E, L_ = road()
    z = Z.ziad((0, 0, 0), 0)
    GL_ = [K.prim("cube", "glw", K.pbr("z_gw%d" % i, (.9, .55, .15), .4, emit=(1, .55, .14), es=0), None, scale=(.10, .33, .012), size=2, bevel=.004) for i in range(9)]

    def anim(t, lt, u):
        q = lerp(.30, .46, u)
        x, y, a = at(q)
        z.location, z.rotation_euler = (x, 5.2 + y, .05 + .02 * abs(math.sin(9 * t))), (0, 0, a + PI / 2)
        s = math.sin(9 * t)
        zi(T, t, z, (.28, -.20 * s - .05, .95, -.1, .7), (-.28, .20 * s - .05, .95, -.1, .7), 1, yaw=.1, blink=9)
        i0 = int(q * N_)
        for j, o in enumerate(GL_):
            X, Y_, a2 = at((i0 - j + .5) / N_)
            o.location, o.rotation_euler = (X, 5.2 + Y_, .052), (0, 0, a2)
            OK.ES(o.data.materials[0], 1.5 * math.exp(-.5 * (j + (q * N_) % 1)))
        qc = q + .055
        cx, cy, _ = at(qc)
        f = 1.10
        cam((cx * f, 5.2 + cy * f, lerp(.95, 1.35, u)), (x, 5.2 + y, .95), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_odd(S, T):
    """And why this strange number? Burghi tries to divide the slabs: an abacus breaks; beads roll."""
    night(.9, (0, 1.9, .9))
    road((0, 3.6, 0))
    b = Z.burghi()
    fr = K.empty("aba", (.42, 1.25, .92))
    for x in (-.24, .24):
        K.prim("cube", "aba", Z.WD(2), fr, loc=(x, 0, 0), scale=(.014, .02, .20), size=2, bevel=.004)
    for z in (-.20, .20):
        K.prim("cube", "aba", Z.WD(2), fr, loc=(0, 0, z), scale=(.252, .02, .014), size=2, bevel=.004)
    B_ = []
    for j in range(4):
        K.tube("aba", [(-.24, 0, -.13 + .087 * j), (.24, 0, -.13 + .087 * j)], .004, O.BRASS(), fr)
        for i in range(6):
            o = K.prim("uv_sphere", "abb", (Z.TERRA(), O.IVOR(), O.GOLD(), mat("z_jd", (.05, .30, .22), .3, coat=.8))[j], None, scale=(.022, .030, .036), segments=24, ring_count=16)
            B_.append((o, i, j))
    q = np.random.default_rng(4).random((24, 3))

    def anim(t, lt, u):
        v = max(0, lt * (1 - .56 / max(u, 1e-3)))
        for n, (o, i, j) in enumerate(B_):
            x = -.17 + .045 * i + (.12 * (math.sin(8 * lt + 2 * j) > 0) if i > 2 else 0)
            z_ = .92 - .13 + .087 * j
            if v > 0:
                x += (q[n, 0] - .5) * 1.8 * v
                z_ = max(.09, z_ + (.6 + 1.2 * q[n, 1]) * v - 4.2 * v * v)
            o.location = (.42 + x, 1.25 - (.7 * q[n, 2] * v), z_)
        fr.rotation_euler.y = .10 * math.sin(9 * lt) * (v == 0) + min(.5, 1.2 * v)
        bu(T, t, lt, b, -.25, 1.6, .25, look=(.7, -.3), wide=.4 + .6 * (v > 0), brow=-.8, tilt=.12, arms=(1.2, 1.7 + .2 * math.sin(16 * lt) * (v == 0)), blink=lt - .6)
        cam((lerp(.40, -.15, u), lerp(-.70, -.50, u), lerp(1.40, 1.25, u)), (.08, 1.5, .98), 23, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_again(S, T):
    """Because the eclipse comes back after them. Over the snail street hangs a black sun with a crown; a gold spark runs from it along all four rounds, faster and faster..."""
    night(.75, (0, 5, .8))
    E, L_ = road()
    s = Z.Sun((-2.6, 15, 5.4), 1.05)
    o = K.prim("ico_sphere", "sprk", K.pbr("z_spr", (1, .8, .4), .4, emit=(1, .66, .22), es=2.6), None, radius=.10, subdivisions=4)
    l = K.light("POINT", (0, 0, 1), 26, Z.AMB, .15)
    TR = [K.prim("ico_sphere", "sprk", K.pbr("z_sq%d" % i, (1, .7, .3), .4, emit=(1, .56, .16), es=1.8 - .11 * i), None, radius=.075 - .004 * i, subdivisions=3) for i in range(14)]

    def anim(t, lt, u):
        s.set(0, t)
        q = seg(u, .10, .98) ** 1.4
        for j, p in enumerate([o] + TR):
            x, y, a = at(max(0, q - .006 * j * (1 + 2 * u)))
            p.location = (x, 5.2 + y, .16)
        l.location = (o.location.x, o.location.y, .5)
        cam((lerp(-.6, .5, ease(u)), lerp(-2.6, -3.2, u), lerp(2.6, 3.4, u)), (0, 5.6, lerp(1.5, 1.3, u)), 19, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_twins(S, T):
    """...and looks like the first one! At the end of the path a second black sun lights up: the same crown, the same moon; the two look at each other like twins."""
    Z.air("ecl30", .9)
    a, b_ = np.meshgrid(np.linspace(-9, 9, 90), np.linspace(-3, 12, 60))
    K.mesh("hil", np.stack([a, b_, .30 - .030 * (a ** 2 + .5 * (b_ - 1.8) ** 2) + .05 * CO.noise(a, b_, 4)], -1).reshape(-1, 3), OK.grid(90, 60), K.pbr("z_hil", (.11, .10, .07), .95, bump=1., bscale=8, col2=(.05, .07, .06), cscale=2), None)
    s1, s2 = Z.Sun((-2.4, 14, 5.0), 1.1), Z.Sun((2.4, 14, 5.0), 1.1)
    z, b = Z.ziad((-.45, 1.9, .29), PI - .1), Z.burghi()
    K.light("AREA", (-1.7, -.6, 2.2), 40, (1, .78, .46), .8, (0, 1.9, 1.)).visible_glossy = False

    def anim(t, lt, u):
        s1.set(0, t)
        s2.set(lerp(-.6, 0, ease(seg(u, .0, .55))), t)
        zi(T, t, z, (.55, -.25, 1.45, -.6, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.15, blink=9)
        bu(T, t, lt, b, .42, 1.85, PI + .15, z=.29, look=(.4, .6), arms=(1.4, 1.4), tilt=.10 * math.sin(3 * t), blink=9)
        cam((lerp(.45, -.30, ease(u)), lerp(-1.55, -1.85, u), lerp(1.10, 1.35, u)), (0, 3., lerp(1.60, 1.75, u)), 21, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_series(S, T):
    """Like a series they show again! Burghi on a sofa in the middle of the street, a bowl of nuts; on an old television the black sun rises; he knows the text by heart."""
    night(.85, (0, 1.9, .8))
    road((0, 4.2, 0))
    m = Z.TERRA()
    K.prim("cube", "sof", m, None, loc=(-.40, 1.95, .28), scale=(.52, .30, .16), size=2, bevel=.07)
    K.prim("cube", "sof", m, None, loc=(-.40, 2.22, .62), scale=(.52, .10, .32), size=2, bevel=.08)
    for x in (-.94, .14):
        K.prim("cube", "sof", m, None, loc=(x, 1.95, .42), scale=(.09, .30, .24), size=2, bevel=.07)
    tv = K.empty("tv", (.92, 1.55, .72))
    tv.rotation_euler.z = -.75
    K.prim("cube", "tv", Z.WD(2), tv, scale=(.34, .20, .27), size=2, bevel=.05)
    K.prim("cube", "tv", K.pbr("z_tvs", (.05, .10, .16), .2, coat=1., emit=(.10, .22, .34), es=.8), tv, loc=(-.05, -.205, 0), scale=(.24, .01, .20), size=2, bevel=.03)
    c1 = K.prim("cylinder", "tv", K.pbr("z_tvc", (1, .8, .4), .5, emit=(1, .72, .28), es=2.2), tv, loc=(-.05, -.225, 0), rot=(PI / 2, 0, 0), radius=.10, depth=.006, vertices=60)
    c2 = K.prim("cylinder", "tv", G.INK(), tv, loc=(-.05, -.235, 0), rot=(PI / 2, 0, 0), radius=.098, depth=.006, vertices=60)
    for z in (-.08, .04):
        K.prim("cylinder", "tv", O.BRASS(), tv, loc=(.265, -.205, z), rot=(PI / 2, 0, 0), radius=.026, depth=.03, vertices=30)
    for s in (-1, 1):
        K.tube("tv", [(0, 0, .26), (s * .18, 0, .56)], .007, O.BRASS(), tv)
    K.tube("tvl", [(.92, 1.55, 0), (.92, 1.55, .46)], .05, O.WOOD(1), None)
    l = K.light("POINT", (.55, 1.25, .85), 7, (.70, .86, 1), .12)
    b = Z.burghi()
    bw = V.lathe("bwl", [(.05, 0), (.13, .08), (.14, .10), (.12, .09), (.05, .02), (0, .02)], Z.CREAM(), None, n=50)
    bw.location = (-.18, 1.42, .72)

    def anim(t, lt, u):
        c2.location.x = -.05 + lerp(-.22, .0, ease(u))
        l.data.energy = 5 + 3 * math.sin(17 * t) * math.sin(5 * t)
        bu(T, t, lt, b, -.40, 1.62, .55, z=.10, look=(.9, .0), wide=.4, brow=.9, tilt=.08 * math.sin(5 * lt), arms=(1.6, 1.5 + .5 * abs(math.sin(5 * lt))), blink=lt - 1.)
        cam((lerp(-.75, .15, ease(u)), lerp(-1.05, -.85, u), lerp(1.45, 1.22, u)), (.12, 1.7, .88), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_marks(S, T):
    """And on some of the months they wrote: sun or moon, and at which hour. Between the lamps, low: a gold sun lamp, an ivory moon lamp; on the slabs lines of small old letters glow."""
    night(.8)
    E, L_ = road()
    tx = []
    G_ = ("Η", "Σ", "ΗΜ", "ΝΥ", "ΩΡ", "Α", "Ε", "Θ")
    for n, i in enumerate(MARKS[14:30]):
        x, y, a = at((i + .5) / N_)
        c = bpy.data.curves.new("grk", "FONT")
        c.body, c.size, c.align_x, c.align_y, c.extrude = G_[n % 8], .20, "CENTER", "CENTER", .004
        o = bpy.data.objects.new("grk", c)
        bpy.context.collection.objects.link(o)
        o.parent = E
        o.location, o.rotation_euler = (x, y, .052), (0, 0, a - PI / 2)
        m = K.pbr("z_gm%d" % n, (1, .8, .4), .3, emit=(1, .70, .26), es=1.2)
        c.materials.append(m)
        tx.append(m)

    def anim(t, lt, u):
        for n, m in enumerate(tx):
            OK.ES(m, 1. + .7 * math.sin(3 * t + n))
        q = lerp(.42, .55, u)
        x, y, a = at(q)
        x2, y2, _ = at(q + .060)
        cam((x * .97, 5.2 + y * .97, lerp(.62, .85, u)), (x2, 5.2 + y2, .10), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_date(S, T):
    """An appointment with the dark! Burghi straightens his bow tie under a moon lamp, a bunch of flowers in his claw, combs his colander; the lamp goes out."""
    night(.75, (0, 1.8, .9))
    road((0, 4.0, 0))
    b = Z.burghi()
    K.tube("pst", [(.62, 1.75, 0), (.62, 1.75, 1.42)], .022, O.BRASS(), None)
    lm = K.pbr("z_dtl", (.95, .92, .82), .4, emit=(1, .92, .74), es=1.4)
    K.prim("ico_sphere", "pst", lm, None, loc=(.62, 1.75, 1.54), radius=.13, subdivisions=5)
    l = K.light("POINT", (.55, 1.35, 1.50), 14, (1, .90, .68), .12)
    fl = K.empty("flw", (0, 0, 0))
    for i in range(6):
        a = 2 * PI * i / 6
        K.tube("flw", [(0, 0, -.14), (.05 * math.cos(a), .05 * math.sin(a), .10)], .006, mat("z_jd", (.05, .30, .22), .3, coat=.8), fl)
        for j in range(5):
            c = 2 * PI * j / 5
            K.prim("uv_sphere", "flw", (O.IVOR(), O.GOLD())[i % 2], fl, loc=(.06 * math.cos(a) + .022 * math.cos(c), .06 * math.sin(a) - .01, .115 + .022 * math.sin(c)), radius=.017, segments=16, ring_count=12)

    def anim(t, lt, u):
        on = 1 if u < .72 else (.25 if u < .80 else .0) if math.sin(60 * t) > 0 or u > .80 else .8
        OK.ES(lm, 1.4 * on)
        l.data.energy = 14 * on
        fl.location, fl.rotation_euler = (.36, 1.18, 1.02), (0, .15 + .05 * math.sin(4 * t), 0)
        k = seg(u, .72, .78)
        bu(T, t, lt, b, -.05, 1.55, .15, look=(.5 * (1 - k), .3 + .5 * k), wide=.3 + .7 * k, brow=.9 - 1.4 * k, tilt=.06 * math.sin(4 * lt), arms=(1.9 - .4 * k, 1.85), blink=lt - .8)
        cam((lerp(-.50, .20, ease(u)), lerp(-.80, -.60, u), lerp(1.20, 1.28, u)), (.10, 1.5, 1.08), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_hours(S, T):
    """And the hours were not always exact. The sun is already dark; Burghi's alarm clock rings only now; Ziad looks from one to the other and shrugs."""
    Z.air("ecl30", 1.)
    a, b_ = np.meshgrid(np.linspace(-9, 9, 90), np.linspace(-3, 12, 60))
    K.mesh("hil", np.stack([a, b_, -.030 * (a ** 2 + .5 * (b_ - 1.8) ** 2) + .05 * CO.noise(a, b_, 4)], -1).reshape(-1, 3), OK.grid(90, 60), K.pbr("z_hil", (.11, .10, .07), .95, bump=1., bscale=8, col2=(.05, .07, .06), cscale=2), None)
    s = Z.Sun((1.6, 16, 5.6), 1.2)
    z, b = Z.ziad((-.50, 1.75, 0), .12), Z.burghi()
    K.light("AREA", (-1.7, -.6, 2.4), 62, (1, .78, .46), .8, (0, 1.7, 1.1)).visible_glossy = False
    ck = K.empty("alm", (0, 0, 0))
    K.prim("cylinder", "alm", Z.TERRA(), ck, rot=(PI / 2, 0, 0), radius=.115, depth=.07, vertices=60, bevel=.012)
    K.prim("cylinder", "alm", O.IVOR(), ck, loc=(0, -.036, 0), rot=(PI / 2, 0, 0), radius=.098, depth=.008, vertices=60)
    for x, l_ in ((.6, .06), (-.9, .085)):
        K.prim("cube", "alm", G.INK(), ck, loc=(.5 * l_ * math.sin(x), -.043, .5 * l_ * math.cos(x)), rot=(0, x, 0), scale=(.006, .003, l_ / 2), size=2)
    for q in (-1, 1):
        K.prim("uv_sphere", "alm", O.BRASS(), ck, loc=(q * .075, 0, .115), scale=(.042, .042, .032), segments=28, ring_count=18)

    def anim(t, lt, u):
        s.set(lerp(-.25, 0, seg(u, 0, .22)), t)
        r = seg(u, .55, .60)
        ck.location, ck.rotation_euler = (.88 + .012 * r * math.sin(70 * t), 1.20, 1.06 + .012 * r * math.cos(61 * t)), (0, .16 * r * math.sin(66 * t), 0)
        k = ease(seg(u, .60, .75))
        zi(T, t, z, (.48, -.34, lerp(1.0, 1.18, k), -.3, .8), (-.46, -.34, lerp(1.0, 1.18, k), -.3, .8), 1, yaw=lerp(-.1, .40, seg(u, .55, .65)), tilt=.10 * k, brows=.8, blink=lt - 1.1)
        bu(T, t, lt, b, .52, 1.55, .05, look=(.5, lerp(.6, -.3, r)), wide=.4 + .5 * r, brow=-.5, tilt=-.08, arms=(1.2, 1.8), blink=lt - 1.6)
        cam((lerp(.45, -.20, ease(u)), lerp(-1.15, -.90, u), lerp(1.05, 1.30, u)), (.08, 1.9, 1.24), 22, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_plug(S, T):
    """But... without electricity! Burghi holds a plug and looks for a socket on the box: turns it over, all sides wood; plugs it into his own nose: his eyes light up."""
    night(.9, (0, 1.6, .9))
    road((0, 4.0, 0))
    b = Z.burghi()
    x = Z.Box(.62, back=True, doors=False)
    pl = K.empty("plg", (0, 0, 0))
    K.prim("cylinder", "plg", O.IVOR(), pl, rot=(PI / 2, 0, 0), radius=.030, depth=.06, vertices=36, bevel=.008)
    for s in (-1, 1):
        K.prim("cylinder", "plg", O.BRASS(), pl, loc=(s * .012, .045, 0), rot=(PI / 2, 0, 0), radius=.005, depth=.04, vertices=16)
    cb = K.tube("plg", [(0, -.03, 0), (.05, -.10, -.10), (.15, -.12, -.30), (.35, -.05, -.62), (.8, .1, -.92)], .009, G.INK(), pl)
    Z.plinth((.46, 1.45, 0), .46, .26, Z.WD(1))
    D = W.Dots(50, (1, .72, .22), 2.2, "zap")
    q = np.random.default_rng(6).random((50, 3))

    def anim(t, lt, u):
        x.set(0, 0, 0, .3)
        x.E.location, x.E.rotation_euler = (.46, 1.42, .47), (0, 0, 5 * ease(seg(u, .0, .55)))
        k = ease(seg(u, .55, .72))
        pl.location = (lerp(.12, -.22, k), lerp(1.10, 1.16, k), lerp(.95, 1.14, k))
        z_ = seg(u, .74, .78)
        r = .32 * ((3 * t) % 1)
        D.set(np.column_stack([-.22 + r * np.cos(2 * PI * q[:, 0]), 1.12 - .1 * q[:, 1], 1.15 + r * np.sin(2 * PI * q[:, 0])]), .010 * z_ * (1 - (3 * t) % 1) * (.3 + q[:, 2]))
        bu(T, t, lt, b, -.24, 1.50, .22 * (1 - k), look=(.8 * (1 - k), -.3 * (1 - k)), wide=.3 + .7 * z_, brow=.4, tilt=.05 * math.sin(50 * t) * z_, arms=(1.2 + .8 * z_, lerp(1.6, 1.9, k)), blink=lt - .7)
        cam((lerp(.50, -.10, ease(u)), lerp(-.70, -.45, u), lerp(1.35, 1.22, u)), (.05, 1.4, 1.0), 23, roll=lerp(.04, -.04, u))
        return {}
    return anim
