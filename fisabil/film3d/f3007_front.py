"""FILM 30, scene 7: the front of the box: a gold sun, a moon that turns, and a sky with a hole in it.

Lines: 0 Z and this is the front of the box: here is the whole sky! | 1 B and what is this golden ball? | 2 Z this is the sun; they wrote about it: a small golden ball | 3 B and this one? half of it is dark, half of it is bright! | 4 Z this is the moon! the ball turns and we see the crescent... then the full moon! | 5 B a moon as big as a chickpea! | 6 Z and perhaps there were planets round it, on rings that turn | 7 B perhaps? why perhaps? | 8 Z only a third of the box is left | 9 B perhaps our friend went out to buy the rest!"""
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
SOURCES = [(2, 2, "Freeth, 2021"), (4, 4, "Freeth, 2021"), (6, 6, "Freeth, 2021"), (8, 8, "UCL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_gate)), dict(t0=w(0) - .3, f=live(s_sky)), dict(t0=w(1) - .3, f=live(s_ball)), dict(t0=w(2) - .3, f=live(s_sun)), dict(t0=w(3) - .3, f=live(s_half)), dict(t0=w(4) - .3, f=live(s_moon)),
            dict(t0=g(4, .45), f=live(s_phases)), dict(t0=w(5) - .3, f=live(s_pea)), dict(t0=w(6) - .3, f=live(s_planets)), dict(t0=w(7) - .3, f=live(s_why)), dict(t0=w(8) - .3, f=live(s_third)), dict(t0=w(9) - .3, f=live(s_shop))]


def front(k=1., s=5.6, y=3.8, cz=1.62, floor=True):
    """The front as a wall as high as a house, the dial in its middle at height cz."""
    Z.air("nav30", .8 * k)
    Z.lamps(1.5 * k, (0, 2.4, 1.4))
    if floor:
        O.parquet(-4, 6, 9)
    x = Z.Box(s, doors=False)
    x.E.location = (0, y, cz - .60 * s)
    return x


def twinkle(n=140, y=2.7, seed=2, col=(1, .84, .52), c=(0, 1.62), R=1.45):
    """Small lights before the dial. Returns set(t, k)."""
    q = np.random.default_rng(seed).random((n, 4))
    D = W.Dots(n, col, 1.6, "twk%d" % seed)

    def f(t, k=1.):
        r, a = R * np.sqrt(q[:, 0]), 2 * PI * q[:, 1] + .03 * t
        D.set(np.column_stack([c[0] + r * np.cos(a), y - .25 * q[:, 2], c[1] + r * np.sin(a)]), .009 * k * (.3 + q[:, 3]) * (.55 + .45 * np.sin(4 * t + 40 * q[:, 3])))
    return f


def s_gate(S, T):
    """From behind, out of the wheels' shadow: two great wings of a door swing open; blue and gold light falls on two small backs."""
    x = front(.9)
    Dn = []
    for s in (-1, 1):
        d = K.empty("gat", (s * 1.95, 2.0, 0))
        K.prim("cube", "gat", Z.WD(1), d, loc=(-s * .97, 0, 1.7), scale=(.96, .05, 1.7), size=2, bevel=.02)
        for j in range(4):
            K.prim("cube", "gat", O.BRASS(), d, loc=(-s * .97, -.06, .5 + .8 * j), scale=(.90, .012, .035), size=2, bevel=.006)
        Dn.append((d, s))
    z, b = Z.ziad((-.35, .9, 0), PI), Z.burghi()
    tw = twinkle()

    def anim(t, lt, u):
        x.set(.6 + .2 * t, 2.4 * t * .3, 0)
        k = ease(seg(u, .10, .80))
        for d, s in Dn:
            d.rotation_euler.z = -s * 1.75 * k
        tw(t, k)
        zi(T, t, z, R1, R2, 1, blink=9)
        bu(T, t, lt, b, .38, .85, PI, look=(0, .5), arms=(1.2, 1.2), tilt=.05 * math.sin(3 * t), blink=9)
        cam((lerp(-.25, .20, u), lerp(-1.9, -1.4, ease(u)), lerp(.95, 1.35, u)), (0, 2.4, lerp(1.25, 1.45, u)), 21, roll=lerp(-.04, .02, u))
        return {}
    return anim


def s_sky(S, T):
    """The whole sky! The dial, high as a house, ink blue with gold stars; sun and moon go round on their hands; Ziad opens his arms before it."""
    x = front()
    z, b = Z.ziad((-.60, 1.55, 0), .15), Z.burghi()
    tw = twinkle()

    def anim(t, lt, u):
        x.set(.9 + .25 * t, 2.2 + 1.1 * t, 0)
        tw(t)
        k = ease(seg(u, .1, .4))
        zi(T, t, z, (lerp(.35, .62, k), -.30, lerp(1.0, 1.52, k), -.6, .6), (lerp(-.35, -.60, k), -.25, lerp(1.0, 1.45, k), -.6, .6), 1, yaw=.12, pitch=-.06, brows=.8, blink=lt - 1.1)
        bu(T, t, lt, b, .62, 1.5, -.15, look=(-.3, .9), wide=1., brow=.8, tilt=-.10, arms=(1.4, 1.4), blink=lt - 1.7)
        cam((lerp(-.85, .55, ease(u)), lerp(-1.55, -1.75, u), lerp(.85, 1.35, u)), (.0, 2.2, 1.42), 20, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_ball(S, T):
    """What is this golden ball? The gold ball comes down on its hand right over Burghi's head; he sees himself in it, turned round and fat."""
    x = front(1., 5.6, 3.8, 1.45)
    b = Z.burghi()

    def anim(t, lt, u):
        x.set(lerp(1.0, 2.55, ease(seg(u, 0, .55))), 5.2 + .3 * t, 0)
        a = x.S.rotation_euler.y
        px, pz = .158 * 5.6 * math.sin(a), 1.45 + .158 * 5.6 * math.cos(a)
        bu(T, t, lt, b, .02, 2.1, .30, look=(px - .1, lerp(.9, .1, u)), wide=.8, brow=.7, tilt=.14 * math.sin(2 * lt), arms=(1.3, lerp(1.2, 2.0, ease(seg(u, .5, .7)))), blink=lt - 1.2)
        cam((lerp(-.65, .25, ease(u)), lerp(-.55, -.25, u), lerp(1.30, 1.15, u)), (.22, 2.4, lerp(1.35, 1.08, u)), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_sun(S, T):
    """This is the sun. They wrote about it: a small golden ball. Very close: gold with little rays before the blue; behind it Greek letters light up one after the other."""
    x = front(.8, 9., 4.2, 1.35, False)
    a = .55
    o = K.empty("txt", (0, 0, 0))
    ln = "ΧΡΥΣΟΥΝ ΣΦΑΙΡΙΟΝ"
    L_ = []
    for i, ch in enumerate(ln):
        if ch == " ":
            continue
        ch = "Ο" if ch == "Φ" else ch
        c = bpy.data.curves.new("grk", "FONT")
        c.body, c.size, c.align_x, c.extrude = ch, .105, "CENTER", .006
        q = bpy.data.objects.new("grk", c)
        bpy.context.collection.objects.link(q)
        an = lerp(-.95, .95, i / (len(ln) - 1))
        q.location = (.88 * math.sin(an) * 1.0, 2.70, 1.35 - .0 + .88 * math.cos(an) - .88 - .50)
        q.rotation_euler = (PI / 2, 0, 0)
        m = K.pbr("z_gk%d" % i, (.95, .62, .16), .25, coat=1., emit=(1, .62, .18), es=0)
        c.materials.append(m)
        L_.append((q, m, i))
        if ln[i] == "Φ":                                                  # the font has no clean Φ: a round letter and a stroke
            K.prim("cube", "grk", m, q, loc=(0, .036, .003), scale=(.0055, .056, .006), size=2)
    GS = K.pbr("z_gsn", (1, .62, .12), .22, coat=1., emit=(1, .50, .08), es=.35)
    b_ = K.prim("uv_sphere", "gsn", GS, None, loc=(0, 2.35, 1.48), radius=.30, segments=90, ring_count=60)
    for i in range(16):
        an = 2 * PI * i / 16
        K.prim("cone", "gsn", GS, b_, loc=(.42 * math.sin(an), 0, .42 * math.cos(an)), rot=(0, an, 0), radius1=.045, radius2=.003, depth=.17, vertices=24)
    x.S.hide_render = x.M.hide_render = True
    for q in list(x.S.children) + list(x.M.children_recursive):
        q.hide_render = True
    tw = twinkle(90, 2.9, 4)

    def anim(t, lt, u):
        x.set(0, 0, 0)
        tw(t)
        b_.rotation_euler.y = .35 * t
        for q, m, i in L_:
            OK.ES(m, .9 * seg(u, .40 + .025 * i, .46 + .025 * i))
        cam((lerp(.55, -.40, ease(u)), lerp(.70, .35, u), lerp(1.65, 1.35, u)), (0, 2.5, lerp(1.42, 1.32, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_half(S, T):
    """And this one? Half dark, half bright! Burghi walks round the moon ball, as large as his head: bright face, dark face; puts a torch to it."""
    x = front(.7)
    m = Z.moonball(None, (.38, 1.75, 1.12), .30)
    K.tube("mst", [(.38, 1.75, 0), (.38, 1.75, .82)], .028, O.BRASS(), None)
    b = Z.burghi()

    def anim(t, lt, u):
        x.set(.9 + .1 * t, 2.2, 0)
        m.rotation_euler.z = 1.55 + .15 * math.sin(2 * lt)
        k = math.sin(PI * ease(u) * 1.0)
        bu(T, t, lt, b, lerp(-.70, -.42, u), 1.55, .55, look=(.95, .1 + .2 * math.sin(4 * lt)), wide=.7, brow=.4, tilt=.20 * math.sin(2.4 * lt), arms=(1.2, 1.7 + .2 * math.sin(5 * lt)), blink=lt - 1.1)
        cam((lerp(-.60, .55, ease(u)), lerp(-.85, -.60, u), lerp(1.45, 1.22, u)), (.02, 1.7, 1.08), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_moon(S, T):
    """This is the moon! Ziad turns the ball with one finger."""
    x = front(.8)
    m = Z.moonball(None, (.30, 1.45, 1.20), .22)
    K.tube("mst", [(.30, 1.45, 0), (.30, 1.45, .98)], .022, O.BRASS(), None)
    z = Z.ziad((-.35, 1.80, 0), .35)

    def anim(t, lt, u):
        x.set(.9 + .1 * t, 2.2, 0)
        k = seg(u, .25, 1.)
        m.rotation_euler.z = PI - 2.2 * k
        zi(T, t, z, (.60 + .06 * math.sin(5 * lt) * k, -.52, 1.10, -.4, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, pitch=.05, brows=.6, blink=lt - .9)
        cam((lerp(.55, -.15, ease(u)), lerp(-.75, -.45, u), lerp(1.40, 1.32, u)), (.02, 1.6, 1.22), 23, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_phases(S, T):
    """The ball turns: crescent... then the full moon! Close; the ball turns before the stars; eight small moons light up in a bow under it."""
    x = front(.6, 9., 4.4, 1.35, False)
    for q in list(x.S.children) + list(x.M.children_recursive):
        q.hide_render = True
    m = Z.moonball(None, (0, 2.0, 1.52), .34)
    P_ = [Z.moonball(None, (.78 * math.sin(a), 1.95, 1.45 - .62 * math.cos(a) - .02), .065) for a in np.linspace(-1.15, 1.15, 7)]
    for i, p in enumerate(P_):
        p.rotation_euler.z = PI - PI * i / 6
    s0 = P_[0].scale.copy()
    tw = twinkle(120, 2.7, 6)

    def anim(t, lt, u):
        x.set(0, 0, 0)
        tw(t)
        k = ease(seg(u, .05, .85))
        m.rotation_euler.z = PI - PI * k
        for i, p in enumerate(P_):
            p.scale = s0 * max(.001, ease(seg(6 * k, i - .4, i + .2)) * (1 + .15 * math.sin(4 * t + i)))
        cam((lerp(-.40, .30, ease(u)), lerp(.10, -.10, u), lerp(1.55, 1.30, u)), (0, 2.0, 1.32), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pea(S, T):
    """A moon as big as a chickpea! Burghi has put it on a spoon next to a real chickpea; confuses them; looks at the audience."""
    Z.kitchen(.9, win=None)
    P.table(0, 1.2, .72, .75)
    b = Z.burghi()
    sp = P.spoon((0, 0, 0))
    sp.scale = (2.6,) * 3
    m = Z.moonball(None, (0, 0, 0), .045)
    c = K.prim("uv_sphere", "chk", K.pbr("z_chk", (.76, .52, .20), .6, bump=.4, bscale=30, sss=.2), None, scale=(.045, .042, .044), segments=36, ring_count=24)
    K.prim("cone", "chk", K.pbr("z_chk", (.76, .52, .20), .6), c, loc=(0, 0, 1.05), radius1=.35, radius2=.05, depth=.55, vertices=20)
    n = [K.prim("uv_sphere", "chk", c.data.materials[0], None, loc=(.42 + .09 * math.cos(2.4 * i) * (i % 4) * .4, 1.05 + .08 * math.sin(2.4 * i) * (i % 4) * .4, .765 + .05 * (i // 7)), radius=.036, segments=24, ring_count=16) for i in range(14)]

    def anim(t, lt, u):
        z_ = 1.12 + .02 * math.sin(4 * lt)
        x = -.02
        sp.location, sp.rotation_euler = (x + .03, 1.04, z_ - .05), (0, 0, -1.35)
        m.location, m.rotation_euler.z = (x - .055, 1.02, z_ + .02), 1.2 + 2 * t
        c.location = (x + .055, 1.02, z_ + .02)
        bu(T, t, lt, b, -.05, 1.62, .0, look=(.35 * math.sin(3.4 * lt) * (u < .7), lerp(-.3, .05, seg(u, .65, .75))), wide=.6, brow=.6, tilt=.09 * math.sin(2 * lt), arms=(1.1, 1.8), blink=lt - .8)
        cam((lerp(.40, -.10, ease(u)), lerp(-.40, .05, ease(u)), lerp(1.40, 1.24, u)), (.0, 1.3, 1.14), 24, roll=lerp(-.05, .03, u))
        return {}
    return anim


PL = ((.62, (.62, .56, .46), .040, 2.1), (.80, (.92, .80, .48), .055, 1.4), (1.16, (.62, .16, .04), .050, .75), (1.34, (.72, .42, .16), .085, .40), (1.52, (.56, .46, .20), .072, .26))


def rings(par, loc=(0, 2.6, 1.62), n=5):
    """Five planets, coloured stones on bronze rings. Returns set(t, k): k 0..1 how many are out."""
    E = K.empty("rng", loc, par)
    G_ = []
    for i, (r, c, s, v) in enumerate(PL[:n]):
        e_ = K.empty("rnp", (0, -.05 * i, 0), E)
        K.prim("torus", "rng", Z.BRZ(), e_, rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.013, major_segments=150)
        o = K.prim("uv_sphere", "rng", K.pbr("z_pl%d" % i, c, .2, coat=1., emit=c, es=.15), e_, loc=(0, -.03, r), radius=s, segments=44, ring_count=30)
        if i == 4:
            K.prim("torus", "rng", O.GOLD(), o, rot=(1.2, .3, 0), major_radius=.115, minor_radius=.010, major_segments=60)
        G_.append((e_, v))

    def f(t, k=1.):
        for i, (e_, v) in enumerate(G_):
            q = ease(seg(k * len(G_), i, i + 1))
            e_.scale = (max(.001, q),) * 3
            e_.rotation_euler.y = v * t + 1.3 * i
    return f


def s_planets(S, T):
    """And perhaps there were planets round it, on rings that turn. Ring after ring opens out of the middle; five bright stones run, each at its own pace; Ziad and Burghi get out of their way."""
    x = front(.85)
    r = rings(None)
    z, b = Z.ziad((-.85, 1.2, 0), .4), Z.burghi()
    tw = twinkle()

    def anim(t, lt, u):
        x.set(.9 + .15 * t, 2.2 + .8 * t, 0)
        r(1.1 * t, seg(u, .05, .70))
        tw(t)
        zi(T, t, z, (.55, -.32, 1.45, -.7, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.08, brows=.8, blink=lt - 1.3)
        bu(T, t, lt, b, .85, 1.15, -.5, look=(-.5 + .5 * math.sin(2.2 * t), .8), wide=.9, brow=.6, tilt=.12 * math.sin(2.2 * t), arms=(1.3, 1.3), blink=lt - 2.)
        cam((lerp(.70, -.55, ease(u)), lerp(-1.9, -1.65, u), lerp(.90, 1.45, u)), (0, 2.2, 1.45), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_why(S, T):
    """Perhaps? Why perhaps? Burghi holds a planet in his claw like an apple about to be bitten."""
    x = front(.8)
    b = Z.burghi()
    o = K.prim("uv_sphere", "apl", K.pbr("z_pl2", (.62, .16, .04), .2, coat=1., emit=(.62, .16, .04), es=.15), None, radius=.10, segments=50, ring_count=34)

    def anim(t, lt, u):
        x.set(.9 + .1 * t, 2.2, 0)
        o.location = (.40, 1.12, 1.10 + .015 * math.sin(5 * lt))
        o.rotation_euler.z = 1.5 * t
        bu(T, t, lt, b, .0, 1.5, .05, look=(lerp(.6, 0, seg(u, .3, .42)), 0), wide=.5, brow=-.9, tilt=.20 * ease(seg(u, .3, .6)), arms=(1.9, 1.95), blink=lt - .5)
        cam((lerp(.35, -.10, u), lerp(-.60, -.35, ease(u)), 1.28), (.04, 1.5, 1.12), 23, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_third(S, T):
    """Only a third of the box is left. The great front goes pale like a drawing; two thirds of it crumble and blow away as bronze leaves; a jagged green piece stays."""
    Z.air("nav30", .85)
    Z.lamps(1.05, (0, 2.4, 1.4))
    O.parquet(-4, 6, 9)
    q = np.random.default_rng(5)
    P_ = []
    ms = (Z.BRZ(), Z.NAVY(), O.GOLD())
    for i in range(15):
        for j in range(20):
            X, Z_ = -.98 + .14 * i, .12 + .14 * j
            d = math.hypot(X, Z_ - 1.45)
            m = ms[1] if d < .88 and not (.60 < d < .68) else ms[2] if .60 < d < .68 or .88 < d < .95 else ms[0]
            stay = (X + .30) ** 2 / .42 ** 2 + (Z_ - 1.10) ** 2 / .75 ** 2 + .25 * q.random() < 1
            o = K.prim("cube", "pcs", Z.PAT(i % 2) if stay else m, None, loc=(X, 2.6, Z_), scale=(.0685, .05, .0685), size=2, bevel=.006)
            P_.append((o, X, Z_, stay, q.random(4)))
    g_ = Z.gear(.36, 40, None, (-.30, 2.50, 1.10), Z.PAT(0), .05, 4)

    def anim(t, lt, u):
        for o, X, Z_, stay, r in P_:
            if stay:
                continue
            a = max(0, u - .22 - .30 * (Z_ / 2.8) * .8 - .12 * r[0]) * 3.2
            o.location = (X + a * a * (1.2 + 2.2 * r[1]), 2.6 - 1.0 * a * r[2], Z_ + a * (.7 * r[3] + .1) + .06 * math.sin(6 * a))
            o.rotation_euler = (5 * a * r[1], 6 * a * r[2], 4 * a * r[3])
        g_.rotation_euler.y = .1
        cam((lerp(.60, -.55, ease(u)), lerp(-1.35, -.55, ease(u)), lerp(1.20, 1.35, u)), (lerp(.10, -.22, ease(u)), 2.6, lerp(1.45, 1.15, u)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_shop(S, T):
    """Perhaps our friend went out to buy the rest! The dream: the tiny scholar with a shopping net full of gears stands at a tiny stall and pays with one coin."""
    Z.street(.95)
    f = Z.folk("expert1", (.30, 1.75, 0), -.5, .95)
    s_ = Z.folk("mason", (-.75, 2.35, .0), .35, 1.05)
    K.prim("cube", "stl", O.WOOD(1), None, loc=(-.62, 1.75, .62), scale=(.55, .24, .03), size=2, bevel=.01)
    K.prim("cube", "stl", Z.NAVY(), None, loc=(-.62, 1.55, .31), scale=(.53, .02, .29), size=2, bevel=.01)
    for i in range(7):
        Z.gear(.09 + .02 * (i % 3), 16 + 3 * (i % 3), None, (-1.05 + .15 * i, 1.72, .76 + .02 * (i % 3)), None, .03, 4, rot=(-.35, 0, 0))
    aw = K.empty("awn", (-.62, 1.85, 2.0))
    for i in range(8):
        K.prim("cube", "awn", (Z.TERRA(), Z.CREAM())[i % 2], aw, loc=(-.60 + .172 * i, -.05, 0), rot=(.42, 0, 0), scale=(.086, .42, .012), size=2, bevel=.004)
    for x in (-1.2, -.02):
        K.tube("awn", [(x, 1.5, 0), (x, 1.5, 1.82)], .018, O.BRASS(), None)
    net = K.empty("nt", (0, 0, 0))
    for i in range(6):
        Z.gear(.07, 14, net, (.05 * math.cos(2.1 * i), .05 * math.sin(2.1 * i), -.22 + .055 * i), None, .025, 4, rot=(.6 * i, 0, 1.1 * i))
    for i in range(8):
        a = i * PI / 4
        K.tube("nt", [(0, 0, .18), (.13 * math.cos(a), .13 * math.sin(a), -.05), (.09 * math.cos(a), .09 * math.sin(a), -.27), (0, 0, -.32)], .005, Z.CREAM(), net)
    cn = K.prim("cylinder", "con", O.GOLD(), None, radius=.035, depth=.010, vertices=40)

    def anim(t, lt, u):
        k = ease(seg(u, .25, .6))
        f.pose(t, look=(-.6, .2), yaw=-.35, brow=.4, a=(.50, -.15, .72), b=(-.55, -.42, lerp(.85, 1.02, k)), blink=lt - .8)
        s_.pose(t, look=(.5, -.2), yaw=.25, brow=.3, a=(.45, -.45, lerp(.8, .98, k)), b=(-.45, -.35, .8), blink=lt - 1.3, talk=.4 + .4 * math.sin(14 * t))
        net.location, net.rotation_euler = (.88, 1.52, .50), (0, .12 * math.sin(3 * t), 0)
        cn.location, cn.rotation_euler = (lerp(-.16, -.30, k), 1.42, .98 + .12 * math.sin(PI * k)), (6 * k, 0, 0)
        cam((lerp(.85, -.25, ease(u)), lerp(-1.15, -.95, u), lerp(1.0, 1.35, u)), (-.12, 1.9, 1.05), 21, roll=lerp(.05, -.03, u))
        return {}
    return anim
