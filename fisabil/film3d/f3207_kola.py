"""FILM 32, scene 7: the deepest hole in the world.

Lines: 0 Z the deepest hole that people ever made... is this one | 1 B this? it is smaller than my plate! | 2 Z but it is twelve kilometres deep! | 3 B and how far is it still to her? | 4 Z about two thousand nine hundred kilometres | 5 B so we are still in the skin of the apple! | 6 Z they drilled for about twenty years. then the rock became hot and soft, and they stopped | 7 B they had no cook with them! I made a machine out of the soup pot! | 8 Z this is a journey of our imagination. nobody can do it | 9 B hold tight! the Moon sits in front!"""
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
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 2, "EarthDate"), (4, 4, "National Geographic"), (6, 6, "EarthDate")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_tundra)), dict(t0=g(0, .5), f=live(s_lid)), dict(t0=w(1) - .3, f=live(s_plate)), dict(t0=w(2) - .3, f=live(s_deep)),
            dict(t0=w(3) - .3, f=live(s_far)), dict(t0=w(4) - .3, f=live(s_cut)), dict(t0=w(5) - .3, f=live(s_apple)), dict(t0=w(6) - .3, f=live(s_drill)),
            dict(t0=g(6, .52), f=live(s_soft)), dict(t0=w(7) - .3, f=live(s_pot)), dict(t0=w(8) - .3, f=live(s_dream)), dict(t0=w(9) - .3, f=live(s_go))]


def tundra(k=1.):
    """A northern hill land in low honey light: moss, stones, dwarf birches, a few rusty beams, one small lid."""
    P.air("har31", k)
    n, m = 200, 170
    x, y = np.meshgrid(np.linspace(-26, 26, n), np.linspace(-4, 60, m))
    h = .10 * CO.noise(.9 * x, .9 * y, 3) * np.clip(np.hypot(x, y - 2) - 1, 0, 1) + 2.6 * np.clip((y - 16) / 26, 0, 1) * (.5 + CO.noise(.12 * x, .1 * y, 5))
    o = K.mesh("tun", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(n, m), H.CE.vcol("t_tun", .95, 1.4, 14), None)
    f = CO.noise(.8 * x, .8 * y, 9)
    c = np.array((.115, .105, .030)) * (1 + .5 * f)[..., None]
    s = np.clip(CO.noise(1.3 * x, 1.3 * y, 12) * 2 - .5, 0, 1)[..., None]
    H.CE.paint(o, np.clip(c * (1 - s) + np.array((.26, .105, .022)) * s, .004, 1).reshape(-1, 3))
    q = random.Random(6)
    st = K.pbr("t_tst", (.20, .17, .13), .9, bump=1.2, bscale=7, col2=(.30, .25, .15), cscale=2)
    for i in range(60):
        a, b = q.uniform(-9, 9), q.uniform(2.6, 22)
        if abs(a) < 1.9 and b < 4.4:
            continue
        r = q.uniform(.06, .34)
        ball(st, None, (a, b, r * .3), (r * 1.3, r, r * .8), (0, 0, q.uniform(0, 3)))
    for i in range(46):
        a, b = q.uniform(-9, 9), q.uniform(4.2, 24)
        e = K.empty("bch", (a, b, 0))
        for j in range(5):
            w = q.uniform(-.5, .5)
            K.tube("bch", [(0, 0, 0), (.25 * w, .1 * w, .3), (.6 * w, .1, .55 + .1 * j)], .012, O.WOOD(1), e, [1, .4])
            ball(mat("t_blf%d" % (j % 3), ((.55, .28, .03), (.42, .13, .02), (.24, .26, .045))[j % 3], .9), e, (.6 * w, .1, .56 + .1 * j), (.13, .11, .09))
    ru = K.pbr("t_rus", (.24, .075, .022), .8, bump=1., bscale=12, col2=(.12, .050, .025), cscale=3)
    for a, b, r in ((-3.4, 7.5, .5), (-2.6, 8.2, -.6), (3.6, 9, .9)):
        box(ru, None, (a, b, .7), (.14, .14, 2.6), (0, r, .3))
    K.light("SUN", (0, 0, 9), 2.4, (1, .74, .42), .06, (9, 8, 6)).visible_glossy = False
    K.light("AREA", (-2.4, -2.2, 2.6), 110 * k, (1, .84, .58), 1.4, (0, 2.2, .8)).visible_glossy = False


def lid(loc=(0, 2.0, 0), s=1.):
    """The welded steel cap of the borehole: a small rusty disc with bolts."""
    E = K.empty("kol", loc)
    E.scale = (s,) * 3
    ru = K.pbr("t_rus", (.24, .075, .022), .8, bump=1., bscale=12, col2=(.12, .050, .025), cscale=3)
    cyl(ru, E, (0, 0, .05), .20, .12)
    cyl(ru, E, (0, 0, .13), .155, .06)
    for i in range(10):
        a = 2 * PI * i / 10
        cyl(U.IRON(), E, (.128 * math.cos(a), .128 * math.sin(a), .168), .017, .022, n=6)
    cyl(O.INK(), E, (0, 0, .165), .070, .012)
    cyl(ru, E, (0, 0, .172), .066, .014)
    return E


def s_tundra(S, T):
    """A wide golden tundra, an empty rusty place, wind; three small figures walk in a row to... nothing special."""
    tundra()
    lid((.35, 2.1, 0))
    z = H.ziad((0, 4, 0), -.3)
    b = H.burghi()
    m = H.Moon(.20)

    def anim(t, lt, u):
        zi(T, t, z, RL, RR, 1, yaw=-.1, pitch=.15, brows=.3, blink=lt - 1.)
        z.location = (lerp(-1.6, -.35, u), 2.75, .02 * abs(math.sin(6 * t)))
        bu(T, t, lt, b, lerp(-2.6, -1.15, u), 2.6, .7, z=.02 * abs(math.sin(9 * t)), look=(.6, 0), wide=.7, arms=(1, 1), blink=lt - .8)
        m.set(t, (lerp(-.7, .85, u), 2.4, .22 + .2 * abs(math.sin(6 * t))), (.5, 0), 1., lt - .7, 0, .3, roll=1.2 * u)
        dolly(u, (1.7, -4.2, 2.6), (.5, -2.2, 1.3), (0, 4, .9), (0, 3, .8), 25, (.05, -.05))
        return {}
    return anim


def s_lid(S, T):
    """...is this one: the camera falls to the ground: a rusty lid no bigger than a soup plate; moss round it, one beetle walks over; Ziad's shoe and hand beside it."""
    tundra()
    lid((0, 2.0, 0), 1.0)
    z = H.ziad((-.62, 2.35, 0), .55)
    bt = K.empty("btl", (0, 0, 0))
    ball(U.TEAL(), bt, (0, 0, .018), (.016, .026, .013))
    ball(O.INK(), bt, (0, -.028, .016), .010)

    def anim(t, lt, u):
        a = lerp(-2.4, .4, u)
        bt.location = (.15 * math.cos(a), 2 + .15 * math.sin(a), .16)
        bt.rotation_euler.z = a + PI
        zi(T, t, z, (.42, -.40, .82, .2, .8), RR, 1, yaw=.4, pitch=.42, brows=.6, blink=lt - 1.)
        dolly(u, (.95, -.6, 1.9), (.45, .55, .62), (-.15, 2.1, .55), (-.05, 2.0, .20), 26, (.06, -.06))
        return {}
    return anim


def s_plate(S, T):
    """Smaller than my plate: Burghi holds his soup plate over the lid: it covers it completely; looks under it, puts it on again; scandal."""
    tundra()
    lid((.18, 1.75, 0), 1.0)
    b = H.burghi()
    p = OK.plate(None, (0, 0, 0), 1.25)
    m = H.Moon(.20)

    def anim(t, lt, u):
        k = .5 + .5 * math.cos(3.2 * lt)
        p.location, p.rotation_euler = (.18, 1.72, .22 + .42 * k), (.15 * k, .30 * k, 0)
        bu(T, t, lt, b, -.40, 1.95, .45, look=(.6, -.8), wide=.9, brow=1, tilt=.06, nod=.10, arms=(1.8, .5 + .7 * k), blink=lt - 1.3)
        m.set(t, (.88, 1.85, .21), (-.8, -.2), 1.1, lt - .8, 0, .3)
        dolly(u, (.65, -1.15, 1.35), (.05, -1.0, 1.05), (.08, 1.85, .70), (.05, 1.85, .72), 22, (-.05, .05))
        return {}
    return anim


def s_deep(S, T):
    """Twelve kilometres: cut through the ground: the camera falls along a thread-thin shaft between coloured layers; a coin falls and falls beside it, past whole mountains turned upside down."""
    H.under((.020, .012, .007))
    n, k = 150, 420
    x, v = np.meshgrid(np.linspace(-7, 7, n), np.linspace(0, 1, k))
    z = 1 - 27 * v
    f = CO.noise(.7 * x, 1.0 * z, 4)
    g = .55 * CO.noise(.35 * x, .5 * z, 8)
    o = K.mesh("lay", np.stack([x, 4 + .30 * f + 1.4 * np.exp(-(x / .5) ** 2) * 0, z], -1).reshape(-1, 3), OK.grid(n, k), H.CE.vcol("t_lay", .9, 1.3, 7), None)
    pal = np.array([(.20, .15, .040), (.40, .20, .050), (.16, .085, .040), (.50, .30, .10), (.26, .085, .030), (.11, .13, .055), (.44, .15, .035), (.62, .24, .045)])
    w = 1.1 * (z + g)
    i0 = np.floor(w).astype(int)
    c = pal[i0 % 8] * (1 + .35 * f)[..., None] * (1 + .9 * v ** 2)[..., None]
    H.CE.paint(o, np.clip(c, .004, 1).reshape(-1, 3))
    K.tube("sha", [(0, 3.66, 1), (0, 3.66, -26)], .055, O.INK())
    K.tube("shr", [(-.075, 3.64, 1), (-.075, 3.64, -26)], .018, U.IRON())
    K.tube("shr", [(.075, 3.64, 1), (.075, 3.64, -26)], .018, U.IRON())
    co = K.empty("coi", (0, 3.5, 0))
    cyl(U.GOLD(), co, (0, 0, 0), .10, .022, (PI / 2, 0, 0))
    L = K.light("AREA", (-2, .4, 1), 150, (1, .82, .52), 1.6, (0, 4, 0))
    L.visible_glossy = False
    L2 = K.light("POINT", (.2, 3.0, 0), 14, (1, .72, .30), .1)
    L2.visible_glossy = False
    q = random.Random(3)
    for i in range(50):
        ball(K.pbr("t_tst", (.20, .17, .13), .9, bump=1.2, bscale=7, col2=(.30, .25, .15), cscale=2), None, (q.choice((-1, 1)) * q.uniform(.5, 3.4), 3.72, -q.uniform(0, 24)), tuple(q.uniform(.06, .28) for _ in range(3)))

    def anim(t, lt, u):
        z_ = lerp(.6, -24, u ** 1.35)
        co.location = (.0, 3.45, z_)
        co.rotation_euler = (5 * t, 3 * t, 0)
        L.location.z, L2.location.z = z_ + 1.6, z_
        L.rotation_euler = (1.05, 0, -.5)
        a = .4 * math.sin(3 * u)
        cam((1.0 * a, -.9, z_ + .55), (.2 * a, 4, z_ - .15), 23, roll=.10 * math.sin(4 * u))
        return {}
    return anim


def s_far(S, T):
    """How far is it still? Burghi lies with one eye over the open little hole, a string with a spoon is let down; the Moon looks into the hole as well; heads bump."""
    tundra()
    lid((.10, 1.85, 0), 1.0)
    b = H.burghi()
    m = H.Moon(.22)
    K.tube("str", [(.10, 1.80, 1.35), (.10, 1.80, .15)], .006, U.CREAM())
    sp = P.spoon((.10, 1.80, 1.4), (0, 0, 0), None, .6)
    for j in range(4):
        ring(U.CREAM(), None, (-1.0, 1.5, .03 + .035 * j), .22 - .02 * j, .018)

    def anim(t, lt, u):
        sp.location = (.10 + .03 * math.sin(4 * t), 1.76, lerp(1.25, .42, ease(u)))
        kn = math.exp(-((u - .72) / .03) ** 2)
        bu(T, t, lt, b, -.42 - .06 * kn, 1.95, .5, look=(.5, -.9), wide=1., brow=.7, tilt=.10, nod=.20, arms=(1.0, 1.5), blink=lt - 1.)
        m.set(t, (.58 - .16 * ease(seg(u, .5, .72)) + .08 * kn, 1.72, .50 + .02 * math.sin(3 * t)), (-.7, -.7), 1.1, lt - 1.7, .2, .4, roll=-.2 * u)
        dolly(u, (-.3, -1.1, 1.2), (.35, -.95, .95), (.0, 1.85, .75), (.05, 1.85, .72), 22, (.05, -.05))
        return {}
    return anim


def s_cut(S, T):
    """About 2,900 kilometres: the cut-open Earth as big as a house; on the rim a pin's prick of light = our hole; a golden line starts there and runs all the long way down to the dark lump on the core."""
    P.air("spc32", .9)
    O.stars(500, big=2.3)(0)
    E, _ = H.cutaway((0, 6, 1.0), 2.2)
    K.light("AREA", (-2, -1.5, 4), 90, (1, .84, .60), 2., (0, 6, 1)).visible_glossy = False
    a0 = math.radians(38)
    n = 60
    D = W.Dots(n, (1, .86, .40), 5., "pth", E)
    p0 = np.array((2.03 * math.cos(a0), -2.16, 2.03 * math.sin(a0)))
    p1 = np.array((1.42 * math.cos(.10), -2.16, 1.42 * math.sin(.10)))
    K.tube("prk", [tuple(p0), tuple(p0 * (.985, 1, .985))], .016, glow("t_prk", (1, .30, .03), 5.), E)
    rg = ring(glow("t_prk", (1, .30, .03), 5.), E, tuple(p0), .10, .010, (PI / 2, 0, 0))
    z = H.ziad((-1.75, 3.0, -.62), .8)

    def anim(t, lt, u):
        k = seg(u, .15, .80)
        s = np.linspace(0, 1, n)
        P_ = p0 + (p1 - p0) * s[:, None]
        D.set(P_, np.where(s < k, .012 + .010 * (np.arange(n) % 5 == 0), 0) + .022 * (np.abs(s - k) < .012) * (k > 0))
        rg.scale = (.6 + .8 * ((1.5 * t) % 1),) * 3
        zi(T, t, z, (.48, -.30, 1.30, .1, .8), RR, 1, yaw=.7, pitch=-.03, brows=.5, blink=lt - 1.2)
        dolly(u, (1.7, -1.0, 2.1), (.1, -1.7, 1.1), (.5, 6, 1.4), (.0, 6, 1.0), 22, (.07, -.05))
        return {}
    return anim


def s_apple(S, T):
    """Still in the skin of the apple: Burghi peels an apple as big as himself: the red skin comes off as one long thin spiral; he stands inside the skin; bites; the camera close at the cut."""
    c = U.Cafe("stage", .85)
    E = K.empty("apl", (.50, 2.2, .72))
    n, k = 120, 80
    a, b = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, PI, k))
    r = .70 * (1 - .22 * np.exp(-(b / .35) ** 2) - .14 * np.exp(-((b - PI) / .3) ** 2)) * (1 + .03 * np.cos(5 * a) * (b / PI))
    D = np.stack([np.sin(b) * np.cos(a), np.sin(b) * np.sin(a), np.cos(b)], -1)
    K.mesh("apl", (D * r[..., None]).reshape(-1, 3), OK.grid(n, k), K.pbr("t_apf", (.80, .62, .28), .5, bump=.3, bscale=30, coat=.3), E)
    sk = K.pbr("t_aps", (.46, .035, .018), .22, coat=1., col2=(.60, .16, .03), cscale=3)
    v = (D * (r * 1.018)[..., None])
    kk = int(k * .46)
    K.mesh("aps", v[kk:].reshape(-1, 3), OK.grid(n, k - kk), sk, E)
    K.tube("ast", [(0, 0, .52), (.02, 0, .70), (.08, 0, .84)], .022, O.WOOD(1), E)
    th = np.linspace(0, 5 * PI, 150)
    pv = []
    for q in th:
        w = q / (5 * PI)
        rr = .74 + .10 * w
        for d in (0, .17):
            pv.append((rr * math.cos(-q - .6), rr * math.sin(-q - .6), .0 + .12 - .75 * w + d - .05))
    pl = K.mesh("apk", pv, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(149)], sk, E)
    pl.modifiers.new("s", "SOLIDIFY").thickness = .012
    bu_ = H.burghi()
    key = K.light("AREA", (-2.0, -1.6, 2.8), 100, (1, .84, .58), 1.2, (.3, 2.1, .8))
    key.visible_glossy = False
    kn = K.empty("knf", (0, 0, 0))
    box(U.IRON(), kn, (0, 0, .13), (.045, .008, .26), bevel=.003)
    box(O.WOOD(1), kn, (0, 0, -.06), (.035, .03, .13))

    def anim(t, lt, u):
        c.set(t)
        E.rotation_euler.z = -1.6 * t
        bu(T, t, lt, bu_, -.62, 2.0, .5, look=(.7, -.2), wide=.8, brow=.7, tilt=.06 * math.sin(4 * t), arms=(1.3, 1.5), blink=lt - .9)
        kn.location, kn.rotation_euler = (-.24, 1.68, .86 + .02 * math.sin(8 * t)), (.2, .9, 0)
        dolly(u, (.75, -1.5, 1.55), (.0, -1.35, 1.15), (.05, 2.1, .82), (.05, 2.1, .82), 21, (.05, -.05))
        return {}
    return anim


def s_drill(S, T):
    """They drilled twenty years: a model drill tower of wood and brass on the table of the tundra; its rod turns, a calendar flies page after page past, snow, sun, snow; Ziad beside it gets a longer scarf... and older light."""
    tundra(.9)
    TW = K.empty("twr", (.55, 3.2, 0))
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        K.tube("twr", [(.55 * sx, .55 * sy, 0), (.14 * sx, .14 * sy, 2.7)], .035, O.WOOD(1), TW)
    for i in range(5):
        z0, w0 = .5 * i + .2, lerp(.52, .17, i / 5)
        w1 = lerp(.52, .17, (i + 1) / 5)
        for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((-1, 1), (1, 1)), ((-1, -1), (-1, 1))):
            K.tube("twr", [(w0 * a[0], w0 * a[1], z0), (w1 * b[0], w1 * b[1], z0 + .5)], .016, U.GOLD(), TW)
            K.tube("twr", [(w0 * a[0], w0 * a[1], z0), (w0 * b[0], w0 * b[1], z0)], .018, O.WOOD(1), TW)
    wh = ring(U.GOLD(), TW, (0, -.16, 2.62), .17, .025, (PI / 2, 0, 0))
    rd = K.empty("rod", (0, 0, 0), TW)
    K.tube("rod", [(0, 0, -.1), (0, 0, 2.6)], .035, U.IRON(), rd)
    K.tube("rod", [(.05 * math.cos(9 * z_), .05 * math.sin(9 * z_), z_) for z_ in np.linspace(0, 2.5, 90)], .010, U.GOLD(), rd)
    lid((.55, 3.2, 0), 1.2)
    pg = [box(U.CREAM(), None, (0, 0, -5), (.20, .005, .26), bevel=0) for _ in range(20)]
    for o in pg:
        for i in range(4):
            box(U.TERRA() if not i else O.INK(), o, (0, -.004, .08 - .05 * i), (.13, .003, .018 if not i else .008), bevel=0)
    z = H.ziad((-1.0, 2.5, 0), .5)
    q = np.random.default_rng(3).random((20, 4))
    sun = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"][0]

    def anim(t, lt, u):
        rd.rotation_euler.z = 11 * t
        wh.rotation_euler.y = 5 * t
        sun.rotation_euler.z = .8 * math.sin(5 * t)
        sun.data.energy = 1.6 + 1.3 * math.sin(4 * t)
        for i, o in enumerate(pg):
            a = (q[i, 0] + .75 * t) % 1
            o.location = (.3 + 2.6 * a, 3.0 - 3.2 * a * q[i, 1], .9 + 1.4 * a * q[i, 2] + .3 * math.sin(5 * a + i))
            o.rotation_euler = (3 * a + i, 5 * a, 2 * a)
        zi(T, t, z, (.44, -.34, 1.30, .1, .8), RR, 1, yaw=.6, pitch=-.08, brows=.4, blink=lt - 1.)
        dolly(u, (1.0, -2.2, 1.0), (-.3, -1.7, 1.4), (.1, 3, 1.25), (.05, 3, 1.2), 23, (-.05, .06))
        return {}
    return anim


def s_soft(S, T):
    """Hot and soft: down at the bit: the drill bores in rock that glows like toffee, the bit bends like a noodle, sticks, strings are pulled; stops with a hiccup."""
    H.under((.030, .012, .004))
    n = 150
    x, y = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-2.4, 9, 140))
    r0 = np.hypot(x, y - 2.4)
    V0 = np.stack([x, y, .16 * CO.noise(.9 * x, .9 * y, 6) + 1.6 * np.clip((r0 - 2.6) / 4, 0, 1) ** 1.3], -1).reshape(-1, 3)
    m = K.pbr("t_tof", (.40, .105, .012), .45, coat=.8, bump=.5, bscale=2.5, col2=(.82, .34, .040), cscale=.9, emit=(1, .26, .015), es=.22)
    o = K.mesh("tof", V0, OK.grid(n, 140), m, None)
    r = r0.reshape(-1)
    st = U.IRON()
    N = 16
    RG = [K.tube("rd%d" % i, [(0, 0, -.16), (0, 0, .16)], .105 if i else .17, st if i % 3 else U.GOLD()) for i in range(N)]
    TH = [K.tube("tfs", [(0, 0, 0), (0, 0, 1)], .030, m, None, [1.5, .5, 1.5]) for _ in range(6)]
    K.light("AREA", (-2, -1.6, 3), 110, (1, .78, .44), 1.3, (0, 2.4, .7)).visible_glossy = False
    K.light("AREA", (2.4, .6, 2.4), 50, (.52, .92, .76), 1.3, (0, 2.4, .9)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .15, .75))
        sp = (1 - seg(u, .6, .8))
        w = V0.copy()
        w[:, 2] += .30 * np.exp(-((r - .55) / .22) ** 2) * k - .5 * np.exp(-(r / .3) ** 2) + .05 * np.sin(6 * r - 5 * t) * np.exp(-r)
        A.put(o, w)
        for i, s in enumerate(RG):
            v = i / (N - 1)
            b = 1.05 * k * math.sin(PI * 1.5 * min(1, 1.3 * v)) * (1 - v * .4)
            s.location = (.55 * b * (1 - v) + .02 * sp * math.sin(37 * t), 2.4, .05 + .30 * i * (1 - .12 * k))
            s.rotation_euler = (0, .9 * k * math.cos(PI * 1.5 * min(1, 1.3 * v)) * (1 - v), 9 * t * sp)
        for i, s in enumerate(TH):
            a = 2 * PI * i / 6
            s.location = (.55 * math.cos(a), 2.4 + .55 * math.sin(a), .1)
            s.rotation_euler = (.45 * math.sin(a), -.45 * math.cos(a), 0)
            s.scale = (1, 1, .15 + .75 * k * (.7 + .3 * math.sin(i)))
        dolly(u, (-1.1, -1.7, 1.5), (.5, -1.6, 1.0), (0, 2.4, 1.15), (.1, 2.4, .95), 22, (-.06, .06))
        return {}
    return anim


def s_pot(S, T):
    """They had no cook: Burghi pulls a chequered cloth away: the pot machine with whisk drill, spoons as pillars, a lid as a roof; it blows steam and blinks."""
    c = U.Cafe("stage", 1.)
    p = H.Pod(.72)
    b = H.burghi()
    n = 46
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    cm = K.pbr("t_clt", (.72, .26, .04), .9, bump=.4, bscale=40, col2=(.86, .66, .34), cscale=4)
    cl = K.mesh("clt", np.zeros((n * n, 3)), OK.grid(n, n), cm, None)
    ST = W.Dots(70, (.90, .76, .52), .35, "stm")
    q = np.random.default_rng(7).random((70, 3))
    K.light("AREA", (-2.2, -1.8, 3.0), 130, (1, .84, .58), 1.2, (.2, 2.4, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        c.set(t)
        p.set(t, (.42, 2.6, .98), 9 * seg(u, .4, .6), (0, .02 * math.sin(3 * t)), .8 * (u > .45), .15 * math.sin(t), .10 * abs(math.sin(7 * t)) * (u > .45))
        k = ease(seg(u, .12, .42))
        r = np.hypot(x, y)
        z = np.where(r < .55, 2.72, 2.72 - 3.0 * (r - .55)) + .06 * np.sin(5 * np.arctan2(y, x) + 3 * t) * r
        X = .42 + 1.05 * x * (1 + .0 * r) - 3.4 * k * (1 + .5 * y)
        Y = 2.6 + 1.05 * y - .8 * k
        A.put(cl, np.stack([X, Y, np.maximum(.05, z + .9 * math.sin(PI * k) - 1.3 * k * (x + 1) * .5)], -1).reshape(-1, 3))
        a = (q[:, 0] + .8 * t) % 1
        ST.set(np.stack([.42 + .9 * (q[:, 1] - .5) * (1 + a), 2.5 + .4 * (q[:, 2] - .5), 2.6 + .8 * a], -1), .05 * a * (1 - a) * 3.5 * seg(u, .5, .7))
        bu(T, t, lt, b, -.82, 1.95, .35, look=(.7, .3), wide=.9, brow=.8, tilt=-.08, nod=-.06, arms=(1.3 + .9 * k, 2.2), blink=lt - 1.2)
        dolly(u, (.65, -2.25, .95), (-.15, -2.05, 1.35), (-.05, 2.4, 1.15), (.0, 2.4, 1.15), 21, (.05, -.05))
        return {}
    return anim


def s_dream(S, T):
    """A journey of our imagination: Ziad comes out from behind the cardboard wall of the set for a moment: the cave behind him is painted, on wheels; he knocks on it, a prop crystal falls; he winks at us."""
    P.air("gld32", .7)
    U.planks(-4, 12, 8)
    W_ = K.empty("wal", (.85, 3.0, 0))
    q = random.Random(5)
    for i, (dy, col, h) in enumerate(((.0, (.26, .080, .026), 2.3), (.35, (.52, .19, .035), 2.7), (.7, (.13, .22, .055), 3.1))):
        t_ = [(-1.7 + .17 * j, 0, h * (.72 + .28 * math.sin(.16 * j + i) * abs(math.sin(1.1 * j + 2 * i)) ** .5)) for j in range(21)]
        o = K.mesh("wal", [(-1.7, 0, 0)] + t_ + [(1.7, 0, 0)], [tuple(range(23))], K.pbr("t_wal%d" % i, col, .95, bump=.3, bscale=20), W_, smooth=False, loc=(.0, dy, .12))
        o.modifiers.new("s", "SOLIDIFY").thickness = .04
        for x in (-1.3, 1.3):
            cyl(O.INK(), W_, (x, dy, .06), .06, .05, (0, PI / 2, 0))
    for i in range(9):
        H.crystal(W_, (-1.4 + .35 * i, -.10, .10), .55 + .3 * q.random(), (0, q.uniform(-.4, .4), 0), i, i)
    pr = H.crystal(None, (0, 0, 0), .55, (0, 0, 0), 1, 40)
    for x in (-3.0, 3.1):
        K.tube("lst", [(x, 2.4, 0), (x, 2.4, 2.6)], .03, U.IRON())
        ball(glow("t_ltn", (1, .66, .26), 3.), None, (x * .96, 2.3, 2.6), .12)
    z = H.ziad((-.65, 1.9, 0), .1)
    K.light("AREA", (-2.0, -1.8, 2.8), 100, (1, .84, .58), 1.2, (-.2, 2.2, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        kn = math.exp(-((u - .32) / .03) ** 2) + math.exp(-((u - .42) / .03) ** 2)
        W_.rotation_euler = (.03 * kn, 0, .02 * math.sin(2 * t))
        a = seg(u, .44, .58)
        pr.location = (.30, 2.1, 2.3 - 2.15 * a * a + .22 * abs(math.sin(PI * seg(u, .58, .70))))
        pr.rotation_euler = (3 * a, 1.5 * a, 0)
        zi(T, t, z, (lerp(.34, .56, seg(u, .1, .28)), -.12 - .1 * kn, 1.30, .1, .5), RR, 1, yaw=lerp(-.05, .35, seg(u, .15, .3)) - .35 * seg(u, .7, .8), pitch=.04, brows=.8, blink=lt - 1. if u < .85 else .05)
        dolly(u, (.35, -1.9, 1.35), (-.25, -1.6, 1.4), (.05, 2.4, 1.20), (-.10, 2.3, 1.25), 21, (.04, -.05))
        return {}
    return anim


def s_go(S, T):
    """Hold tight: the pot over the tundra: Ziad and Burghi in it, the Moon sits in front on a cushion like a figurehead; the drill touches the ground, sods of earth fly, it goes down with a jolt."""
    tundra(1.)
    p = H.Pod(.85)
    z = H.ziad((0, 0, 0), .15)
    b = H.burghi()
    m = H.Moon(.21)
    B = H.Bits(160, K.pbr("t_sod", (.075, .040, .018), .95, bump=1.2, bscale=9, col2=(.12, .13, .035), cscale=3), "chip", seed=4)
    q = np.random.default_rng(6).random((160, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .35, 1.))
        zz = lerp(1.35, -.55, k) + .02 * math.sin(3 * t)
        p.set(t, (0, 2.8, zz), 8 + 6 * u, (0, .03 * math.sin(4 * t)), 1.2 * seg(u, .3, .4), .0, .06 * abs(math.sin(9 * t)) * (u > .4))
        c = p.at(-.34, .10)
        z.location = c
        zi(T, t, z, (.30, -.42, 1.18, .1, .3), (-.30, -.42, 1.18, .1, .3), 1, yaw=.2, pitch=.15, brows=1, blink=lt - 1.)
        c = p.at(.40, .12)
        bu(T, t, lt, b, c[0], c[1], -.1, z=c[2], look=(-.2, -.2), wide=1., brow=.8, tilt=.05 * math.sin(6 * t), arms=(2.2, 2.4 + .3 * math.sin(7 * t)), blink=lt - .6)
        c = p.at(.02, -.72, .95)
        m.set(t, (c[0], c[1] - .12, c[2] + .18), (0, -.2), 1.2, lt - 1.3, 0, .55, sq=.05 * math.sin(9 * t), smile=1)
        a = (q[:, 0] + 1.3 * t) % 1
        g = 6.28 * q[:, 1]
        r = .55 + 1.6 * a * (.4 + q[:, 2])
        on = seg(u, .36, .46)
        B.set(np.stack([r * np.cos(g), 2.8 + r * np.sin(g), 1.6 * a * (1 - a) * 4 * (.3 + .5 * q[:, 3])], -1), .05 * (.4 + q[:, 2]) * on, 6 * a)
        dolly(u, (.8, -2.6, 1.7), (-.25, -2.35, 1.35), (0, 2.8, 1.65), (0, 2.8, 1.0), 22, (.05, -.05))
        return {}
    return anim
