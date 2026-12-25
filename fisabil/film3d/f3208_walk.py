"""FILM 32, scene 8: the rock that walks.

Lines: 0 B Ziad... why did everything turn green? | 1 Z this is a green mineral. and the rock here is full of it! | 2 B jewels! I will fill the whole pot with them! | 3 Z and this rock walks! a few centimetres every year | 4 B even the tortoise laughs at it! | 5 Z and it never stops. it is solid... and it walks! | 6 B and what is this that sinks beside us? | 7 Z an old piece of the sea floor! it has been sinking for millions of years | 8 B and on it is my shoe! I found my shoe!"""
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (7, 7, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_break)), dict(t0=w(1) - .3, f=live(s_gem)), dict(t0=w(2) - .3, f=live(s_fill)), dict(t0=w(3) - .3, f=live(s_walk)),
            dict(t0=w(4) - .3, f=live(s_turtle)), dict(t0=w(5) - .3, f=live(s_flow)), dict(t0=w(6) - .3, f=live(s_beside)), dict(t0=w(7) - .3, f=live(s_slab)),
            dict(t0=w(8) - .3, f=live(s_boot))]


def riders(p, z, b, m, T, t, lt, zl=(.30, -.42, 1.18, .1, .3), zr=(-.30, -.42, 1.18, .1, .3), look=(0, 0), **k):
    """Ziad, Burghi and the Moon in the pot."""
    c = p.at(-.34, .10)
    z.location = c
    zi(T, t, z, zl, zr, 1, yaw=k.get("yaw", .1), pitch=k.get("pitch", .08), brows=k.get("brows", .6), blink=lt - 1.)
    c = p.at(.40, .12)
    bu(T, t, lt, b, c[0], c[1], -.1, z=c[2], look=look, wide=k.get("wide", .9), brow=.7, tilt=.04 * math.sin(4 * t), arms=k.get("arms", (1.8, 1.9)), blink=lt - .7)
    c = p.at(.02, -.72, .95)
    m.set(t, (c[0], c[1] - .12, c[2] + .18), look, 1.1, lt - 1.4, 0, .4, smile=1)


def s_break(S, T):
    """Everything green: the drill breaks through the roof of a crystal hall, stones rain, the pot sinks with its lamp into a green glow; crystals chime."""
    H.cave(1.25, 2, (0, 2.8, 1.6))
    p = H.Pod(.80)
    z = H.ziad((0, 0, 0), .12)
    b = H.burghi()
    m = H.Moon(.20)
    B = H.Bits(110, H.GREENROCK(), "rock", seed=3)
    q = np.random.default_rng(3).random((110, 4))
    K.light("AREA", (-1.2, -1.4, 3.6), 90, (1, .84, .58), 1., (0, 2.8, 1.9)).visible_glossy = False

    def anim(t, lt, u):
        zz = lerp(4.6, .95, ease(seg(u, 0, .75))) + .02 * math.sin(3 * t)
        p.set(t, (0, 2.8, zz), 9, (0, .03 * math.sin(3 * t)), .8, .12 * math.sin(t))
        riders(p, z, b, m, T, t, lt, look=(.6 * math.sin(2 * t), .1), arms=(2.3, 2.3), wide=1.1)
        a = np.clip((1.5 * u + .2 * q[:, 3] - .05), 0, 1)
        B.set(np.stack([(q[:, 0] - .5) * 3.4, 2.8 + (q[:, 1] - .5) * 2.6, 5.4 - 6.4 * a ** 2], -1), .10 * (.3 + q[:, 2]) * (a < 1), 5 * a + q[:, 0])
        dolly(u, (-.9, -2.9, 1.0), (.35, -2.5, 1.5), (0, 2.8, 3.2), (0, 2.8, 1.75), 21, (-.06, .05))
        return {}
    return anim


def s_gem(S, T):
    """A green mineral: Ziad holds one big olive green crystal before his lamp; light runs in it, green spots dance over his face and the walls."""
    H.cave(.9, 4, (0, 2.4, 1.3))
    z = H.ziad((-.45, 2.0, 0), .18)
    c = H.crystal(None, (0, 0, 0), .62, (0, 0, 0), 1, 12)
    l = K.light("POINT", (0, 1.9, 1.4), 12, (.62, 1, .30), .05)
    l.visible_glossy = False
    SP = W.Dots(60, (.70, 1, .35), 2.2, "spt")
    q = np.random.default_rng(9).random((60, 3))
    K.light("AREA", (-1.6, -1.2, 2.4), 60, (1, .84, .58), 1., (-.4, 2., 1.2)).visible_glossy = False

    def anim(t, lt, u):
        zi(T, t, z, (.46, -.46, 1.40, .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.42, pitch=.0, brows=.7, blink=lt - 1.4)
        c.location, c.rotation_euler = (.03, 1.50, 1.28), (.18, .25, 1.6 * t)
        l.location = (.05, 1.75, 1.6)
        l.data.energy = 12 + 5 * math.sin(3 * t)
        a = 6.28 * q[:, 0] + .5 * t
        SP.set(np.stack([.05 + 1.5 * np.cos(a) * (.4 + q[:, 1]), 2.4 + 1.2 * np.sin(a), .5 + 2. * q[:, 2] + .1 * np.sin(2 * t + 9 * q[:, 1])], -1), .008 + .008 * np.sin(4 * t + 20 * q[:, 0]) ** 2)
        dolly(u, (.70, -.85, 1.25), (.20, -.35, 1.45), (-.12, 2, 1.36), (-.10, 2, 1.42), 23, (-.05, .05))
        return {}
    return anim


def s_fill(S, T):
    """Jewels! Burghi shovels green stones into his pot with both arms: a fountain; he himself disappears up to the eyes; the Moon rolls over the heap."""
    H.cave(1., 6, (0, 2.2, 1.1))
    b = H.burghi()
    m = H.Moon(.21)
    V.lathe("cpt", [(0, 0), (.44, .0), (.52, .08), (.54, .46), (.57, .47), (.57, .49), (.52, .49), (.50, .10), (0, .06)], H.COPPER(), None, n=90).location = (.55, 2.0, .02)
    B = H.Bits(260, H.PERI(0), "gem", seed=5)
    q = np.random.default_rng(5).random((260, 5))
    K.light("AREA", (-1.8, -1.4, 2.6), 85, (1, .84, .58), 1., (0, 2, .8)).visible_glossy = False

    def anim(t, lt, u):
        a = (q[:, 0] + .9 * t) % 1
        f = q[:, 4] < .30
        hp = 6.28 * q[:, 1]
        r = .46 * np.sqrt(q[:, 2])
        lvl = lerp(.12, .62, u)
        x = np.where(f, lerp(-.35, .55, a) + .15 * (q[:, 2] - .5), .55 + r * np.cos(hp))
        y = np.where(f, 1.75 + .25 * a + .1 * q[:, 3], 2 + r * np.sin(hp))
        zz = np.where(f, .25 + 4.4 * a * (1 - a) * (.8 + .4 * q[:, 3]) + .3 * a, .05 + lvl * q[:, 3] * (1.25 - r))
        B.set(np.stack([x, y, zz], -1), .055 + .05 * q[:, 3], np.where(f, 9 * a, 6 * q[:, 1]))
        k = math.sin(8 * t)
        bu(T, t, lt, b, -.52, 2.0, .5, look=(.6, -.2), wide=1.1, brow=1, tilt=.08 * k, nod=.10 * k, arms=(1.4 + .7 * k, 1.4 - .7 * k), blink=lt - 1.)
        m.set(t, (.55 + .16 * math.sin(3 * t), 1.95, .30 + lvl + .16 * abs(math.sin(6 * t))), (-.6, .1), 1.1, lt - .8, 0, .4, roll=.5 * math.sin(3 * t), smile=1)
        dolly(u, (.55, -1.55, 1.15), (-.10, -1.45, 1.15), (.0, 2, .78), (.05, 2, .85), 21, (.05, -.05))
        return {}
    return anim


def s_walk(S, T):
    """This rock walks: a whole green wall slides with wrinkles from right to left; at its foot a tiny signpost and a snail-slow measuring stick with centimetre marks; Ziad leans on the wall and is carried off without noticing."""
    H.under((.016, .026, .014))
    n, k = 200, 110
    x, z_ = np.meshgrid(np.linspace(-8, 8, n), np.linspace(-.2, 5.5, k))
    f0 = lambda s: .55 * CO.noise(.55 * (x + s), .8 * z_, 5) + .16 * CO.noise(2.4 * (x + s), 2.2 * z_, 7)
    V0 = np.stack([x, 3.1 - f0(0) - .25 * z_ * 0, z_], -1).reshape(-1, 3)
    o = K.mesh("wlk", V0, OK.grid(n, k), H.GREENROCK(), None)
    gx, gy = np.meshgrid(np.linspace(-8, 8, 90), np.linspace(-3.5, 4, 60))
    K.mesh("flr", np.stack([gx, gy, .02 * CO.noise(gx, gy, 2)], -1).reshape(-1, 3), OK.grid(90, 60), K.pbr("t_wfl", (.10, .085, .035), .8, bump=1., bscale=5, col2=(.16, .14, .05), cscale=1.5), None)
    z = H.ziad((0, 0, 0), .0)
    CL = [H.cluster((0, 0, 0), .5 + .1 * (i % 3), (PI / 2 - .3, 0, 0), 7, 90 + i) for i in range(5)]
    st = K.empty("rul", (0, 1.35, .04))
    box(U.CREAM(), st, (0, 0, 0), (3.0, .12, .03), bevel=.004)
    for i in range(31):
        box(O.INK(), st, (-1.45 + .097 * i, -.02, .017), (.008, .075 if i % 5 == 0 else .04, .004), bevel=0)
    ar = K.empty("arw", (0, 0, 0))
    K.prim("cone", "arw", U.TERRA(), ar, loc=(0, 0, 0), rot=(PI, 0, 0), radius1=.06, radius2=0, depth=.14, vertices=24)
    K.light("AREA", (-2.4, -1.8, 3.0), 240, (1, .84, .58), 1.2, (0, 2.6, 1.1)).visible_glossy = False
    K.light("AREA", (2.6, -.8, 2.2), 130, (.55, 1, .55), 1.2, (0, 2.6, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        s = .16 * lt
        w = V0.copy()
        w[:, 1] = (3.1 - f0(s)).reshape(-1)
        A.put(o, w)
        for i, c in enumerate(CL):
            c.location = ((-3.6 + 1.75 * i - s), 2.75, .55 + .85 * ((i * 2) % 3))
        X = .55 - s
        z.location = (X, 2.25, 0)
        zi(T, t, z, (.40, -.30, 1.12, .1, .7), (-.42, .10, 1.10, .1, .4), 1, yaw=.05, pitch=.02, tilt=.05, brows=.5, blink=lt - 1.)
        ar.location = (X, 1.35, .15 + .02 * math.sin(5 * t))
        dolly(u, (.6, -1.45, .80), (-.30, -1.25, 1.15), (.15, 2.4, .95), (-.10, 2.4, 1.0), 22, (.05, -.05))
        return {}
    return anim


def s_turtle(S, T):
    """Even the tortoise laughs: a clay tortoise with a racing cap overtakes the creeping rock, turns round, laughs till its shell rattles; Burghi waves a chequered flag."""
    H.cave(1.05, 8, (0, 2.2, .8))
    b = H.burghi()
    E = K.empty("trt", (0, 0, 0))
    sh = K.pbr("t_shl", (.20, .115, .025), .4, coat=.8, bump=1.2, bscale=5, col2=(.42, .25, .05), cscale=2.2)
    sk = mat("t_tsk", (.33, .30, .09), .7, bump=.8, bscale=20)
    SH = K.empty("trs", (0, 0, .30), E)
    ball(sh, SH, s=(.42, .34, .28))
    ring(sh, SH, (0, 0, -.06), .395, .045).scale.y = .82
    HD = K.empty("trh", (-.50, -.04, .36), E)
    ball(sk, HD, s=(.17, .15, .15))
    K.tube("trn", [(-.30, 0, .24), (-.42, -.02, .27), (-.48, -.03, .33)], .07, sk, E)
    ey = H.Eyes(HD, .145, .42, .45, .30, O.INK())
    mo = K.empty("trm", (-.02, -.135, -.05), HD)
    ball(mat("t_mou", (.18, .030, .012), .7), mo, s=(.062, .022, .045))
    cyl(U.TERRA(), HD, (0, 0, .13), .115, .07)
    ball(U.TERRA(), HD, (-.02, -.12, .105), (.09, .07, .012))
    FT = [ball(sk, E, (0, 0, 0), (.09, .10, .09)) for _ in range(4)]
    fl = K.empty("flg", (0, 0, 0))
    K.tube("flg", [(0, 0, -.1), (0, 0, .62)], .012, O.WOOD(1), fl)
    for i in range(5):
        for j in range(4):
            box(O.INK() if (i + j) % 2 else U.CREAM(), fl, (.05 + .08 * i, .012 * math.sin(i), .36 + .075 * j), (.08, .006, .075), bevel=0)
    K.light("AREA", (-1.8, -1.5, 2.4), 90, (1, .84, .58), 1., (0, 2, .6)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .45, .55)
        x = lerp(1.25, .05, ease(seg(u, 0, .5)))
        lg = abs(math.sin(11 * t)) * k
        E.location, E.rotation_euler = (x, 1.75, .03 * lg), (0, .05 * lg, .55 * k)
        SH.rotation_euler = (.04 * math.sin(30 * t) * k, .05 * math.sin(26 * t) * k, 0)
        HD.rotation_euler = (-.25 * lg, .15 * math.sin(5 * t) * k, .2 * k)
        mo.scale = (1, 1, .3 + 1.3 * lg)
        ey.set((-.4, 0), 1 - .75 * k, lt - .7)
        for i, f in enumerate(FT):
            a = 7 * t + PI * (i % 2) + PI * (i > 1)
            f.location = ((-.25, .25)[i % 2] + .06 * math.cos(a) * (1 - k), (-.20, .20)[i // 2], .07 + .04 * max(0, math.sin(a)) * (1 - k))
        bu(T, t, lt, b, -.75, 2.1, .4, look=(.6, -.5), wide=.7, brow=.6, tilt=.08 * math.sin(9 * t) * k, arms=(1.3, 2.4 + .4 * math.sin(8 * t)), blink=lt - 1.1)
        fl.location, fl.rotation_euler = (-.40, 1.80, 1.12 + .05 * math.sin(8 * t)), (0, .3 + .35 * math.sin(8 * t), 0)
        dolly(u, (.45, -1.35, .75), (-.20, -1.25, .95), (.05, 2, .62), (-.15, 2, .70), 21, (-.05, .05))
        return {}
    return anim


def s_flow(S, T):
    """Solid and it walks: a huge slow wheel of rock: from the side we see how the green and honey bands rise hot, bend at the top, sink cold on the other side; the pot, tiny, goes through the middle."""
    H.under((.018, .022, .012))
    n, k = 210, 120
    x, z_ = np.meshgrid(np.linspace(-7.5, 7.5, n), np.linspace(-2.8, 5.2, k))
    o = K.mesh("cnv", np.stack([x, 6 + .4 * CO.noise(.8 * x, .8 * z_, 3), z_], -1).reshape(-1, 3), OK.grid(n, k), H.CE.vcol("t_cnv", .85, 1.2, 6), None)
    p = H.Pod(.42)
    X, Z_ = x, z_ - 1.2
    R = np.hypot(X / 1.55, Z_)
    TH_ = np.arctan2(Z_, X / 1.55)
    hot = np.clip(.5 + .5 * X / 5.5, 0, 1)
    K.light("AREA", (-2.6, -1.9, 4.0), 260, (1, .84, .58), 1.6, (0, 5.6, 1.2)).visible_glossy = False
    K.light("AREA", (3.6, 2., -1.0), 220, (1, .52, .16), 1.6, (2, 6, 1.2)).visible_glossy = False
    D = W.Dots(150, (1, .80, .34), 2.4, "flw")
    q = np.random.default_rng(2).random((150, 3))

    def anim(t, lt, u):
        ph = TH_ - .25 * t / (.35 + .30 * R)
        f = np.sin(4 * ph + 5.2 * R + .6 * CO.noise(1.2 * x, 1.2 * z_, 5))
        c = np.array((.055, .125, .030)) * (1 - hot)[..., None] + np.array((.42, .135, .022)) * hot[..., None]
        c = c * (1 + .75 * f)[..., None]
        H.CE.paint(o, np.clip(c, .004, 1).reshape(-1, 3))
        r = .8 + 2.6 * q[:, 0]
        a = 6.28 * q[:, 1] + .8 * t / (.4 + .35 * r)
        D.set(np.stack([1.55 * r * np.cos(a), 5.35 + .1 * q[:, 2], 1.2 + r * np.sin(a)], -1), .016 + .014 * q[:, 2])
        p.set(t, (lerp(-.5, .5, u), 4.6, lerp(2.4, -.2, u)), 8, (0, .10 * math.sin(2 * t)), .5)
        dolly(u, (-1.4, -2.0, 2.3), (.9, -1.4, .9), (0, 6, 1.3), (.0, 6, 1.1), 22, (-.08, .07))
        return {}
    return anim


def slab(par=None, w=7., seed=3):
    """An old piece of sea floor: a thick grey-brown plate with ripples, shells, dead corals, an anchor, a bottle."""
    E = K.empty("slb", (0, 0, 0), par)
    n, m = 140, 80
    x, y = np.meshgrid(np.linspace(-w / 2, w / 2, n), np.linspace(-1.5, 1.5, m))
    e = np.clip((1.5 - np.abs(y)) / .3, 0, 1) * np.clip((w / 2 - np.abs(x)) / .4, 0, 1)
    top = .10 * np.sin(5 * y + .8 * np.sin(1.6 * x)) * e + .16 * CO.noise(1.2 * x, 1.2 * y, seed)
    K.mesh("slb", np.stack([x, y + .10 * CO.noise(3 * x, y, 2), top - .10 * (1 - e)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("t_slb", (.33, .24, .115), .9, bump=1.2, bscale=10, col2=(.17, .20, .125), cscale=1.5), E)
    b = K.pbr("t_slu", (.055, .075, .050), .85, bump=1.4, bscale=3, col2=(.11, .10, .05), cscale=1.2)
    q = random.Random(seed)
    for i in range(34):
        xx = -w / 2 + .3 + (w - .6) * i / 33
        ball(b, E, (xx, q.uniform(-1.2, 1.1), -.52 + q.uniform(-.1, .1)), (q.uniform(.3, .55), q.uniform(.3, .5), q.uniform(.22, .32)))
        ball(b, E, (xx, -1.22, -.46 + q.uniform(-.1, .1)), (q.uniform(.22, .4), .25, q.uniform(.20, .27)))
    for i in range(9):
        xx, yy = q.uniform(-w / 2 + .5, w / 2 - .5), q.uniform(-1.0, 1.1)
        c = K.empty("crl", (xx, yy, .02), E)
        for j in range(6):
            a = q.uniform(0, 6.28)
            K.tube("crl", [(0, 0, 0), (.10 * math.cos(a), .10 * math.sin(a), .16), (.16 * math.cos(a), .16 * math.sin(a), q.uniform(.26, .44))], .026, mat("t_crl", (.58, .36, .15), .9, bump=1., bscale=40), c, [1.3, 1, .6])
    for i in range(12):
        a = K.empty("shl", (q.uniform(-w / 2 + .4, w / 2 - .4), q.uniform(-1.2, .3), .09), E)
        a.rotation_euler = (.5, 0, q.uniform(0, 6))
        for j in range(7):
            K.tube("shl", [(0, 0, 0), (.085 * math.sin(-.8 + .27 * j), .085 * math.cos(-.8 + .27 * j), .012)], .014, U.CREAM(), a, [.4, 1.2])
    return E


def s_beside(S, T):
    """What sinks beside us? From inside the pot: Burghi's back... his face at the rim: a dark huge edge glides down past the window, as long as a street, a fish skeleton hangs on it."""
    H.under((.016, .024, .014))
    sh = H.tube(4.6, 14, H.GREENROCK(), 4, .30, c=(0, 4), gap=1.)
    s = slab(None, 8.)
    s.rotation_euler = (.42, -.22, .1)
    p = H.Pod(.80)
    z = H.ziad((0, 0, 0), .5)
    b = H.burghi()
    m = H.Moon(.20)
    K.light("AREA", (-1.6, -1.2, 3.4), 150, (1, .84, .58), 1.2, (0, 2.8, 1.7)).visible_glossy = False
    K.light("AREA", (2.4, 1., 4.4), 190, (.60, 1, .60), 1.4, (.6, 5, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        sh(.5 * t)
        s.location = (1.2, 5.3, lerp(4.4, .5, ease(u)))
        p.set(t, (-.75, 2.6, .95 + .03 * math.sin(2 * t)), 6, (0, .03 * math.sin(2 * t)), .5)
        riders(p, z, b, m, T, t, lt, (.44, -.36, 1.25, .1, .8), look=(.7, .3 - .5 * u), yaw=.55, pitch=-.05, wide=1.15, arms=(1.4, 2.2))
        dolly(u, (.1, -2.2, 1.15), (.45, -2.0, 1.75), (.05, 3.4, 1.9), (.1, 3.4, 1.65), 21, (.05, -.05))
        return {}
    return anim


def s_slab(S, T):
    """An old piece of sea floor: the camera flies along over it: ripples in the sand, corals of stone, shells, an anchor; it bends slowly down into the green dark; above it, small, the blue... teal sea closes."""
    H.under((.016, .024, .014))
    H.tube(6.5, 18, H.GREENROCK(), 7, .25, c=(0, 6), gap=1.)(0)
    s = slab(None, 9., 5)
    an = K.empty("anc", (1.1, -.2, .10), s)
    an.rotation_euler = (.9, .3, .4)
    ir = K.pbr("t_rus", (.24, .075, .022), .8, bump=1., bscale=12, col2=(.12, .050, .025), cscale=3)
    K.tube("anc", [(0, 0, 0), (0, 0, .95)], .045, ir, an)
    K.tube("anc", [(-.38, 0, .28), (-.24, 0, .06), (0, 0, 0), (.24, 0, .06), (.38, 0, .28)], .045, ir, an, [.4, 1, 1.1, 1, .4])
    K.tube("anc", [(-.22, 0, .80), (.22, 0, .80)], .03, ir, an)
    ring(ir, an, (0, 0, 1.03), .08, .022, (PI / 2, 0, 0))
    D = W.Dots(200, (.80, .72, .44), .8, "snd")
    q = np.random.default_rng(4).random((200, 4))
    K.light("AREA", (-2.4, .2, 4.6), 260, (1, .84, .58), 1.6, (0, 4.5, 1)).visible_glossy = False
    K.light("AREA", (3.0, 2., 3.2), 130, (.55, 1, .60), 1.6, (0, 5, 1)).visible_glossy = False

    def anim(t, lt, u):
        s.location, s.rotation_euler = (0, 4.6, lerp(1.3, .55, u)), (.30, .34 + .05 * math.sin(.8 * t), .08)
        a = (q[:, 0] + .22 * t) % 1
        D.set(np.stack([-4 + 8 * q[:, 1] + .3 * np.sin(2 * t + 9 * q[:, 2]), 3.2 + 2.6 * q[:, 2], .3 + 3.2 * a], -1), .010 * (.4 + q[:, 3]))
        dolly(u, (-2.4, .2, 2.7), (1.5, .4, 2.3), (-1.0, 4.6, 1.2), (.7, 4.6, .75), 21, (-.08, .08))
        return {}
    return anim


def s_boot(S, T):
    """My shoe! Burghi jumps onto the slab, digs between the shells, pulls out one old yellow rubber boot (he has only a wheel), water and a crab fall out; he kisses... presses it to his chest."""
    H.under((.016, .024, .014))
    H.tube(5.2, 16, H.GREENROCK(), 9, .28, c=(0, 4), gap=1.)(0)
    s = slab(None, 6., 8)
    s.location = (0, 3.0, 0)
    b = H.burghi()
    E = K.empty("bot", (0, 0, 0))
    m = mat("t_boo", (.80, .46, .035), .25, coat=1.)
    V.lathe("bot", [(.10, 0), (.115, .10), (.12, .30), (.135, .42), (.145, .43), (.145, .46), (.12, .46), (.10, .30), (.09, .05), (0, .05)], m, E, n=60)
    ball(m, E, (0, -.10, .02), (.105, .20, .085))
    box(U.TERRA(), E, (0, -.08, -.055), (.21, .40, .05), bevel=.02)
    D = W.Dots(60, (.20, .60, .52), .3, "wtr")
    q = np.random.default_rng(1).random((60, 3))
    cr = K.empty("crb", (0, 0, -3))
    ball(U.TERRA(), cr, s=(.08, .06, .045))
    for i in (-1, 1):
        ball(O.IVOR(), cr, (.03 * i, -.045, .05), .018)
        ball(O.INK(), cr, (.03 * i, -.061, .052), .009)
        ball(U.TERRA(), cr, (.12 * i, -.05, .02), (.035, .02, .025))
        for j in range(3):
            K.tube("crb", [(.06 * i, .02 * (j - 1), 0), (.12 * i, .035 * (j - 1), .02), (.14 * i, .04 * (j - 1), -.045)], .008, U.TERRA(), cr)
    m_ = H.Moon(.20)
    K.light("AREA", (-1.8, -1.0, 3.0), 130, (1, .84, .58), 1.2, (0, 2.6, .8)).visible_glossy = False
    K.light("AREA", (2.2, 0., 2.4), 60, (.55, 1, .60), 1.2, (0, 2.6, .8)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .10, .30))
        hp = .10 * abs(math.sin(8 * t)) * seg(u, .3, .4)
        bu(T, t, lt, b, -.22, 2.5, .15, z=.12 + hp, look=(.4, .5 * k - .3), wide=1.15, brow=1, tilt=.10 * math.sin(6 * t) * k, arms=(1.2 + .5 * k, .8 + 1.8 * k), blink=lt - 1.)
        E.location = (lerp(.12, .20, k), 2.06, lerp(.10, 1.12, k) + hp)
        E.rotation_euler = (0, lerp(.8, 2.6 if u < .55 else 2.6 - 2.4 * ease(seg(u, .55, .7)), k), -.4)
        a = np.clip((1.6 * (u - .28) - .3 * q[:, 0]) * 2.4, 0, 1)
        D.set(np.stack([.38 + .10 * q[:, 1], 2.03 + .06 * q[:, 2], .95 - .9 * a ** 2], -1), .016 * (a > 0) * (a < 1))
        ca = seg(u, .34, .48)
        cr.location = (.40 + .5 * seg(u, .5, 1), 1.95, .98 - .80 * ca ** 2 + .01 * abs(math.sin(20 * t)))
        m_.set(t, (.95, 2.4, .42 + .15 * abs(math.sin(5 * t))), (-.7, .2), 1.2, lt - .8, 0, .4, smile=1)
        dolly(u, (.55, -1.25, 1.35), (.0, -1.15, 1.25), (.08, 2.5, .80), (.12, 2.5, .88), 21, (-.05, .05))
        return {}
    return anim
