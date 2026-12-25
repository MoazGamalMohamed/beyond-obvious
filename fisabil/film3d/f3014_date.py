"""FILM 30, scene 14: the box makes an appointment with us: 2 August 2027.

Lines: 0 Z let us try the box's rule: in the year 2009 there was a great eclipse | 1 B I add the months of the path... tick, tick, tick... | 2 Z and we arrive at the second of August 2027! | 3 B this summer?! | 4 Z yes! and the moon's shadow passes over many Arab countries! | 5 B over our house?! | 6 Z and perhaps over your house! and in some places the dark lasts six minutes! | 7 B six minutes?! that is enough for me to sleep! | 8 Z and do not look at the sun without eclipse glasses, ever! | 9 B I shall wear three!"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "EclipseWise"), (4, 4, "EclipseWise"), (6, 6, "EclipseWise")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_crank)), dict(t0=w(0) - .3, f=live(s_rule)), dict(t0=g(0, .48), f=live(s_past)), dict(t0=w(1) - .3, f=live(s_tick)), dict(t0=w(2) - .3, f=live(s_arrive)), dict(t0=w(3) - .3, f=live(s_summer)),
            dict(t0=w(4) - .3, f=live(s_shadow)), dict(t0=w(5) - .3, f=live(s_roof)), dict(t0=w(6) - .3, f=live(s_yours)), dict(t0=g(6, .50), f=live(s_dark)), dict(t0=w(7) - .3, f=live(s_sleep)), dict(t0=w(8) - .3, f=live(s_glasses)),
            dict(t0=w(9) - .3, f=live(s_three))]


def hill(z0=0., k=1.):
    a, b = np.meshgrid(np.linspace(-12, 12, 110), np.linspace(-3, 14, 70))
    return K.mesh("hil", np.stack([a, b, z0 - .024 * (a ** 2 + .4 * (b - 1.8) ** 2) + .05 * CO.noise(a, b, 4)], -1).reshape(-1, 3), OK.grid(110, 70), K.pbr("z_hil", (.26, .20, .06), .95, bump=1., bscale=8, col2=(.13, .16, .05), cscale=1.4), None)


def big_back(k=1., s=6.4, floor=True):
    """The back of the box as a wall: the spiral street fills the picture."""
    Z.air("nav30", .85 * k)
    Z.lamps(1.35 * k, (0, 2.4, 1.4))
    if floor:
        O.parquet(-4, 6, 9)
    x = Z.Box(s, back=True, doors=False)
    x.E.location = (0, 4.0, 1.50 - .80 * s)
    return x


def s_crank(S, T):
    """A handle turns by itself, faster and faster; behind it the great spiral; sparks of gold run along it."""
    x = big_back(1.)
    h = K.empty("hdl", (.55, 1.9, .95))
    K.tube("hdl", [(0, .6, 0), (0, 0, 0), (.0, 0, .26), (0, -.24, .26)], .030, O.BRASS(), h)
    K.prim("uv_sphere", "hdl", Z.TERRA(), h, loc=(0, -.28, .26), scale=(.055, .085, .055), segments=36, ring_count=24)

    def anim(t, lt, u):
        a = 2.2 * lt + 1.3 * lt * lt
        h.rotation_euler.y = a
        x.set(0, 0, 0, .05 + .012 * a)
        cam((lerp(.85, .10, ease(u)), lerp(-.35, -.75, u), lerp(1.45, 1.25, u)), (lerp(.40, .12, u), 2.4, 1.18), 22, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_rule(S, T):
    """Let us try the box's rule. Ziad takes the handle, looks at us; the hand on the spiral waits at the first step."""
    x = big_back(1.05)
    h = K.empty("hdl", (.42, 1.45, 1.12))
    K.tube("hdl", [(0, .6, 0), (0, 0, 0), (.0, 0, .16), (0, -.16, .16)], .022, O.BRASS(), h)
    K.prim("uv_sphere", "hdl", Z.TERRA(), h, loc=(0, -.19, .16), scale=(.042, .062, .042), segments=36, ring_count=24)
    z = Z.ziad((-.30, 1.75, 0), .35)

    def anim(t, lt, u):
        a = .35 * math.sin(2 * t)
        h.rotation_euler.y = a
        x.set(0, 0, 0, .02)
        zi(T, t, z, (.72 + .16 * math.sin(a), -.46, 1.12 + .16 * math.cos(a), -.4, .2), (-.32, -.22, .98, -.3, .7), 1, yaw=lerp(.4, .0, seg(u, .2, .4)), brows=.8, blink=lt - .8)
        cam((lerp(-.55, .20, ease(u)), lerp(-.85, -.60, u), lerp(1.40, 1.36, u)), (.08, 1.8, 1.24), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def globe(loc=(0, 3.2, 1.25), r=1.):
    """The Earth from space: blue sea, ochre and green land drawn from the project's own land table if there is one, else a painted ball."""
    e_ = K.empty("glb", loc)
    m = K.pbr("z_glb", (.02, .16, .32), .35, coat=.7, bump=.15, bscale=5, col2=(.34, .24, .08), cscale=1.7)
    K.prim("uv_sphere", "glb", m, e_, radius=r, segments=140, ring_count=90)
    K.prim("uv_sphere", "glb", K.pbr("z_clo", (.9, .92, .92), .9, alpha=.10), e_, radius=1.02 * r, segments=90, ring_count=60)
    return e_


def s_past(S, T):
    """In 2009 there was a great eclipse. The black sun with its crown over a sea of rice terraces at dawn; small people stand on the dykes and look up through dark glasses."""
    Z.air("ecl30", 1.)
    s = Z.Sun((.4, 24, 8.2), 1.9)
    wm = K.pbr("z_pdy", (.05, .10, .13), .06, coat=1.)
    dm = K.pbr("z_dyk", (.16, .15, .05), .95, bump=.8, bscale=14)
    for j in range(8):
        x = np.linspace(-9, 9, 60)
        y0 = 2.2 + 1.35 * j
        c = .45 * np.sin(.7 * x + j) + .2 * np.sin(1.9 * x + 2 * j)
        z = .16 * j - .5
        V_ = [(a, y0 + b, z) for a, b in zip(x, c)] + [(a, y0 + 2.2, z) for a in x]
        K.mesh("pdy", V_, OK.grid(60, 2), wm, None, smooth=False)
        K.tube("pdy", [(a, y0 + b, z + .02) for a, b in zip(x, c)], .07, dm, None)
    F_ = [Z.folk(k, (x, y, z), PI + r, .62) for k, x, y, z, r in (("sailor", -.95, 2.35, -.42, -.1), ("mason", -.15, 2.55, -.42, .15), ("expert1", .85, 2.0, -.42, -.2), ("captain", 1.5, 3.7, -.26, .1))]
    K.light("AREA", (-2.4, -1.0, 2.6), 60, (1, .76, .44), .9, (0, 2.6, .2)).visible_glossy = False

    def anim(t, lt, u):
        s.set(lerp(-.10, 0, seg(u, 0, .25)), t)
        for i, f in enumerate(F_):
            f.pose(t + i, look=(0, .8), a=(.45, -.10, .95 + .05 * math.sin(3 * t + i)), b=(-.45, -.10, .80), tilt=.05, blink=9)
        cam((lerp(-.7, .6, ease(u)), lerp(-1.9, -1.3, u), lerp(.55, .95, u)), (.1, 4., lerp(1.10, 1.35, u)), 19, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_tick(S, T):
    """I add the months of the path... tick, tick, tick. Burghi cranks like mad; the gold hand runs round the spiral; calendar leaves fly past his head."""
    x = big_back(1.05)
    b = Z.burghi()
    h = K.empty("hdl", (.46, 1.40, .98))
    K.tube("hdl", [(0, .6, 0), (0, 0, 0), (.0, 0, .15), (0, -.14, .15)], .022, O.BRASS(), h)
    K.prim("uv_sphere", "hdl", Z.TERRA(), h, loc=(0, -.17, .15), scale=(.042, .06, .042), segments=36, ring_count=24)
    L_ = []
    q = np.random.default_rng(3).random((22, 6))
    for i in range(22):
        e_ = K.empty("lef", (0, 0, 0))
        K.prim("cube", "lef", Z.CREAM(), e_, scale=(.075, .002, .09), size=2)
        K.prim("cube", "lef", (Z.TERRA(), Z.NAVY(), O.GOLD())[i % 3], e_, loc=(0, -.003, .072), scale=(.075, .002, .018), size=2)
        L_.append(e_)

    def anim(t, lt, u):
        a = 5 * lt + 1.5 * lt * lt
        h.rotation_euler.y = a
        x.set(0, 0, 0, min(1, .02 + .98 * ease(u)))
        for i, e_ in enumerate(L_):
            j = (q[i, 0] + .55 * t) % 1
            e_.location = (lerp(.9, -1.9, j) + .3 * (q[i, 1] - .5), 1.9 + 1.0 * q[i, 2], .9 + 1.1 * q[i, 3] + .35 * math.sin(PI * j))
            e_.rotation_euler = (7 * j + 6 * q[i, 4], .8 * math.sin(6 * j), 5 * j)
            e_.scale = (min(1, 6 * j, 6 * (1 - j)),) * 3
        bu(T, t, lt, b, -.08, 1.62, .30, look=(.6 + .2 * math.sin(a), .1 + .3 * math.cos(a)), wide=.6, brow=.3, tilt=.06 * math.sin(a), arms=(1.4, 1.6 + .35 * math.cos(a)), blink=lt - 1.2)
        cam((lerp(.45, -.30, ease(u)), lerp(-.95, -.70, u), lerp(1.15, 1.35, u)), (.08, 1.8, 1.16), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_arrive(S, T):
    """And we arrive at the second of August 2027! The gold hand clacks onto the last step of the spiral; round it light runs outward; a small black sun with a crown rises out of the step."""
    x = big_back(1.1, 9., False)
    s = Z.Sun((0, 2.55, 1.2), .20)
    z = Z.ziad((-.80, 2.0, 0), .50)
    R_ = [K.prim("torus", "rng", K.pbr("z_rg%d" % i, (1, .7, .3), .4, emit=(1, .60, .18), es=0), None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.012, major_segments=100) for i in range(3)]

    def anim(t, lt, u):
        k = seg(u, .22, .30)
        x.set(0, 0, 0, lerp(.90, 1., ease(k)) - .004 * math.exp(-8 * max(0, u - .30) * 3) * abs(math.sin(60 * u)))
        g_ = ease(seg(u, .36, .60))
        s.E.location = (.42, 2.45, lerp(1.05, 1.55, g_))
        s.E.scale = (max(.001, g_),) * 3
        s.set(0, t)
        for i, o in enumerate(R_):
            j = seg(u, .30 + .05 * i, .62 + .05 * i)
            r = .1 + 1.9 * j
            o.location, o.scale = (.42, 2.7, 1.45), (r, r, r)
            OK.ES(o.data.materials[0], 2.0 * (1 - j) * (j > 0))
            o.hide_render = j <= 0 or j >= 1
        zi(T, t, z, (lerp(.50, .62, g_), -.36, lerp(1.0, 1.42, g_), -.7, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.05, brows=.9, blink=lt - .9)
        cam((lerp(-.45, .30, ease(u)), lerp(-.55, -.80, u), lerp(1.50, 1.30, u)), (.0, 2.2, 1.35), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_summer(S, T):
    """This summer?! Burghi in a deck chair on the beach, sun glasses, a cold drink; he sits up so fast that the chair folds up."""
    Z.air("aeg30", 1.05)
    se = Z.island(1., "aeg30", 11., y0=2.3)
    K.prim("cube", "bch", K.pbr("z_bch", (.62, .44, .22), .95, bump=.7, bscale=26), None, loc=(0, .6, -.16), scale=(5, 1.8, .20), size=2, bevel=.05)
    b = Z.burghi()
    ch = K.empty("chr", (-.05, 1.62, .04))
    for s in (-1, 1):
        K.tube("chr", [(s * .30, -.45, .0), (s * .30, .35, .80)], .018, O.WOOD(0), ch)
        K.tube("chr", [(s * .30, .30, .0), (s * .30, -.35, .42)], .018, O.WOOD(0), ch)
    for i in range(7):
        K.prim("cube", "chr", (Z.TERRA(), Z.CREAM())[i % 2], ch, loc=(-.255 + .085 * i, .10, .44), rot=(-.86, 0, 0), scale=(.042, .008, .42), size=2)
    gl = K.empty("gls", (0, 0, 0))
    for s in (-1, 1):
        K.prim("cylinder", "gls", G.INK(), gl, loc=(s * .105, 0, 0), rot=(PI / 2, 0, 0), radius=.098, depth=.022, vertices=50, bevel=.006)
    K.tube("gls", [(-.03, 0, .02), (.03, 0, .02)], .010, G.INK(), gl)
    pr = K.empty("prs", (.95, 2.1, 0))
    K.tube("prs", [(0, 0, 0), (-.12, 0, 1.95)], .022, O.WOOD(1), pr)
    n = 8
    for i in range(n):
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n
        K.mesh("prs", [(-.12, 0, 2.0), (-.12 + .85 * math.cos(a0), .85 * math.sin(a0), 1.68), (-.12 + .85 * math.cos(a1), .85 * math.sin(a1), 1.68)], [(0, 1, 2)], (O.GOLD() if False else mat("z_pry", (.85, .50, .08), .7), Z.CREAM())[i % 2], pr, smooth=False)

    def anim(t, lt, u):
        se.set(t, 0, .03)
        k = ease(seg(u, .25, .42))
        f = seg(u, .62, .72)
        bu(T, t, lt, b, -.05, lerp(1.72, 1.50, k), .05, z=lerp(.05, .16, k) - .12 * f, look=(0, .1), wide=k, brow=.8 * k, tilt=.12 * (1 - k) + .08 * math.sin(20 * t) * f, arms=(1.4 + .8 * k, 1.8 + .4 * k), blink=lt - 1.3)
        ch.rotation_euler.x = .5 * f
        gl.location, gl.rotation_euler = (-.05, lerp(1.40, 1.18, k), lerp(1.17, 1.28, k) + .20 * k - .12 * f), (-.25 * k, .12 * (1 - k), 0)
        cam((lerp(-.65, .20, ease(u)), lerp(-1.30, -.90, ease(u)), lerp(.95, 1.25, u)), (.12, 1.8, 1.05), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_shadow(S, T):
    """The moon's shadow passes over many countries. From above: dunes, a long river between palms, white towns; a round dark spot runs over them; lamps go on where it is."""
    Z.air("hon30", 1.)
    a, b = np.meshgrid(np.linspace(-14, 14, 200), np.linspace(-4, 26, 200))
    r = 1.6 * np.sin(.42 * b) + .4 * np.sin(1.1 * b)
    d = np.abs(a - r)
    z = .55 * np.abs(CO.noise(.55 * a, .55 * b + .3 * a, 5)) * np.clip((d - .8) / 2., 0, 1) - .10 * np.exp(-(d / .55) ** 2)
    K.mesh("dun", np.stack([a, b, z], -1).reshape(-1, 3), OK.grid(200, 200), K.pbr("z_dun", (.62, .38, .14), .95, bump=.5, bscale=3, col2=(.50, .27, .09), cscale=.8), None)
    y = np.linspace(-4, 26, 160)
    c = 1.6 * np.sin(.42 * y) + .4 * np.sin(1.1 * y)
    K.mesh("riv", np.concatenate([np.stack([c - .48, y, 0 * y - .015], -1), np.stack([c + .48, y, 0 * y - .015], -1)]), OK.grid(160, 2), K.pbr("z_riv", (.02, .15, .24), .05, coat=1.), None, smooth=False)
    q = np.random.default_rng(4)
    H, L_ = [], []
    wm = [K.pbr("z_twn%d" % i, (1, .8, .4), .4, emit=(1, .62, .20), es=0) for i in range(8)]
    for i in range(8):
        yy = 1.0 + 2.6 * i
        s = 1 if i % 2 else -1
        x0 = 1.6 * math.sin(.42 * yy) + .4 * math.sin(1.1 * yy) + s * 1.55
        for j in range(13):
            x, y1, h, w_ = x0 + q.uniform(-.75, .75), yy + q.uniform(-.7, .7), q.uniform(.12, .32), q.uniform(.10, .17)
            K.prim("cube", "twn", Z.CREAM() if j % 3 else K.pbr("z_och", (.56, .33, .10), .9, bump=.3, bscale=9, col2=(.46, .25, .075), cscale=1.3), None, loc=(x, y1, h / 2 + .06), scale=(w_, w_, h / 2 + .06), size=2, bevel=.01)
            K.prim("cube", "twn", wm[i], None, loc=(x, y1 - w_ - .002, h * .6 + .05), scale=(.028, .004, .045), size=2)
            if j % 5 == 0:
                K.prim("uv_sphere", "twn", Z.CREAM(), None, loc=(x, y1, h + .12), radius=w_ * .8, segments=30, ring_count=20)
    lf = K.pbr("z_plm", (.10, .20, .04), .8)
    for i in range(46):
        yy = q.uniform(-1, 22)
        x = 1.6 * math.sin(.42 * yy) + .4 * math.sin(1.1 * yy) + (1 if i % 2 else -1) * q.uniform(.6, .95)
        h = q.uniform(.30, .5)
        K.tube("plm", [(x, yy, 0), (x + .04, yy, h)], .016, O.WOOD(1), None)
        for j in range(7):
            c_ = 2 * PI * j / 7
            K.tube("plm", [(x + .04, yy, h), (x + .04 + .11 * math.cos(c_), yy + .11 * math.sin(c_), h + .05), (x + .04 + .21 * math.cos(c_), yy + .21 * math.sin(c_), h - .03)], .013, lf, None)
    sh = K.empty("shd", (0, 0, 0))
    um = K.pbr("z_umb", (.004, .008, .03), 1., alpha=.17)
    for i in range(7):                                                   # a dark round spot with a soft edge
        K.prim("cylinder", "shd", um, sh, loc=(0, 0, .02 * i), radius=2.7 - .16 * i, depth=.002, vertices=120).visible_shadow = False

    def anim(t, lt, u):
        Y_ = lerp(1.0, 17., u)
        sh.location = (.5 * math.sin(.3 * Y_), Y_, .85)
        for i, m in enumerate(wm):
            yy = 1.0 + 2.6 * i
            OK.ES(m, 2.6 * math.exp(-((yy - Y_) / 2.4) ** 2))
        cam((lerp(-2.4, 1.6, ease(u)), lerp(-4.5, 5.5, u), lerp(4.8, 5.6, u)), (lerp(.0, .6, u), lerp(3., 13.5, u), .1), 21, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_roof(S, T):
    """Over our house?! Burghi on the flat roof between washing and a dish, looks up, opens an umbrella against the shadow."""
    Z.street(1.05)
    K.prim("cube", "rof", K.pbr("z_och", (.56, .33, .10), .9, bump=.3, bscale=9, col2=(.46, .25, .075), cscale=1.3), None, loc=(0, 1.9, .42), scale=(1.5, .75, .42), size=2, bevel=.02)
    K.prim("cube", "rof", Z.CREAM(), None, loc=(0, 1.18, .92), scale=(1.5, .05, .10), size=2, bevel=.015)
    V.lathe("dsh", [(0, 0), (.16, .02), (.28, .09), (.30, .09), (.16, .0), (0, -.02)], Z.CREAM(), None, n=60).location = (.98, 2.1, 1.35)
    K.tube("dsh", [(.98, 2.1, .84), (.98, 2.1, 1.35)], .02, O.BRASS(), None)
    b = Z.burghi()
    um = K.empty("umb", (0, 0, 0))
    K.tube("umb", [(0, 0, -.05), (0, 0, .92)], .012, O.WOOD(1), um)
    P_ = []
    n = 10
    for i in range(n):
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n
        P_.append((K.mesh("umb", [(0, 0, 0)] * 3, [(0, 1, 2)], (Z.TERRA(), Z.CREAM())[i % 2], um, smooth=False), a0, a1))

    def anim(t, lt, u):
        k = ease(seg(u, .45, .58))
        r, h = lerp(.05, .62, k), lerp(.25, .70, k)
        for o, a0, a1 in P_:
            A.put(o, np.array([(0, 0, .92), (r * math.cos(a0), r * math.sin(a0), h), (r * math.cos(a1), r * math.sin(a1), h)]))
        um.location, um.rotation_euler = (.30, 1.62, 1.68), (0, .06, 0)
        bu(T, t, lt, b, -.10, 1.85, .05, z=.84, look=(.1, lerp(.9, .3, k)), wide=.9 * (1 - .5 * k), brow=.7, tilt=-.08, arms=(1.3, 1.95), blink=lt - .9)
        cam((lerp(-.65, .30, ease(u)), lerp(-1.25, -.95, u), lerp(1.45, 1.85, u)), (.05, 1.9, 1.92), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_yours(S, T):
    """And perhaps over your house! Ziad steps to the edge of the picture and points straight at us; behind him the light over the hills goes to copper."""
    Z.air("hon30", 1.)
    hill()
    s = Z.Sun((-1.9, 22, 6.6), 1.3)
    z = Z.ziad((.12, 1.75, 0), -.05)

    def anim(t, lt, u):
        s.set(lerp(-.75, -.45, u), t)
        k = ease(seg(u, .15, .40))
        zi(T, t, z, (lerp(.32, .20, k), lerp(-.22, -.62, k), lerp(.98, 1.32, k), -.3, .05), (-.32, -.22, .98, -.3, .7), 1, yaw=.0, brows=.9, blink=lt - .7)
        cam((lerp(-.40, .15, ease(u)), lerp(-.85, -.45, ease(u)), lerp(1.45, 1.42, u)), (.08, 1.8, 1.32), 23, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_dark(S, T):
    """In some places the dark lasts six minutes! The moon slides before the sun; the crown bursts out, stars come; all round the horizon a ring of evening light; six small lights go on one after the other on the hill."""
    Z.air("ecl30", 1.05)
    hill()
    s = Z.Sun((0, 22, 7.6), 1.9)
    L_ = []
    for i in range(6):
        m = K.pbr("z_six%d" % i, (1, .8, .4), .4, emit=(1, .64, .20), es=0)
        x = -1.5 + .6 * i
        K.tube("six", [(x, 2.5, -.3), (x, 2.5, .42)], .012, O.BRASS(), None)
        K.prim("ico_sphere", "six", m, None, loc=(x, 2.5, .50), radius=.07, subdivisions=4)
        L_.append(m)
    z, b = Z.ziad((-.42, 1.55, 0), PI - .08), Z.burghi()
    D = W.Dots(160, (1, .94, .80), 2., "sta")
    q = np.random.default_rng(6).random((160, 4))
    P_ = np.column_stack([44 * (q[:, 0] - .5), 0 * q[:, 1] + 30, 4 + 16 * q[:, 2]])

    def anim(t, lt, u):
        d = lerp(-.40, 0, ease(seg(u, .0, .30)))
        s.set(d, t)
        D.set(P_, .040 * (.3 + q[:, 3]) * seg(u, .26, .40))
        for i, m in enumerate(L_):
            OK.ES(m, 2. * seg(u, .36 + .09 * i, .39 + .09 * i))
        zi(T, t, z, R1, (-.55, -.10, lerp(1.0, 1.50, ease(seg(u, .3, .5))), -.6, .5), 1, pitch=-.15, blink=9)
        bu(T, t, lt, b, .35, 1.45, PI, look=(0, .9), wide=1, arms=(1.8, 1.8), tilt=.05, blink=9)
        cam((lerp(.55, -.35, ease(u)), lerp(-1.75, -2.1, u), lerp(.75, 1.05, u)), (0, 3., lerp(1.45, 1.65, u)), 19, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_sleep(S, T):
    """Six minutes?! Enough for me to sleep! Under the black sun Burghi already lies in a bed on the hill, night cap, blanket up to his chin; sets the alarm clock."""
    Z.air("ecl30", 1.05)
    hill()
    s = Z.Sun((1.3, 22, 6.8), 1.5)
    K.light("AREA", (-1.8, -.7, 2.4), 55, (1, .78, .46), .8, (0, 1.6, .8)).visible_glossy = False
    b = Z.burghi()
    for y, h in ((2.25, 1.05),):
        K.prim("cube", "bed", O.WOOD(0), None, loc=(0, y, h / 2), scale=(.62, .04, h / 2), size=2, bevel=.03)
    K.prim("cube", "bed", O.WOOD(1), None, loc=(0, 1.55, .22), scale=(.60, .72, .06), size=2, bevel=.02)
    K.prim("cube", "bed", Z.CREAM(), None, loc=(0, 1.55, .34), scale=(.58, .70, .10), size=2, bevel=.06)
    K.prim("cube", "bed", Z.CREAM(), None, loc=(0, 2.05, .62), rot=(-.5, 0, 0), scale=(.36, .08, .20), size=2, bevel=.07)
    n, k_ = 60, 40
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k_))
    bl = K.mesh("bln", np.zeros((n * k_, 3)), OK.grid(n, k_), K.pbr("z_bln", (.02, .07, .22), .9, bump=.5, bscale=40), None)
    bl.modifiers.new("t", "SOLIDIFY").thickness = .02
    cp = K.empty("ncp", (0, 0, 0))
    V.lathe("ncp", [(.20, 0), (.21, .03), (.15, .14), (.08, .25), (.02, .32), (0, .33)], Z.NAVY(), cp, n=50)
    K.prim("uv_sphere", "ncp", O.GOLD(), cp, loc=(0, 0, .35), radius=.04, segments=26, ring_count=18)
    D = [K.tube("zzz", [(-.05, 0, .05), (.05, 0, .05), (-.05, 0, -.05), (.05, 0, -.05)], .010, O.GOLD(), None) for _ in range(3)]

    def anim(t, lt, u):
        s.set(0, t)
        k = ease(seg(u, .05, .45))
        top = lerp(1.05, 1.62, k)
        y = 0.86 + (top - .86) * c
        br = .02 * math.sin(2.2 * t)
        z_ = .46 + (.34 + br) * np.exp(-(a / .55) ** 2) * np.sin(PI * np.clip(c * 1.05, 0, 1) ** .7 * .62) - .24 * np.clip((np.abs(a) - .82) / .18, 0, 1) + .015 * np.sin(14 * a + 9 * c)
        A.put(bl, np.stack([.66 * a, y, z_], -1).reshape(-1, 3))
        sl = seg(u, .62, .74)
        bu(T, t, lt, b, 0, 1.80, .0, z=-.12, look=(.2 * (1 - sl), .3), wide=.5 * (1 - sl), brow=.7, tilt=.16 * sl, arms=(1.2, 1.2), blink=0 if False else (lt - .9 if sl < .5 else 0.05))
        cp.location, cp.rotation_euler = (.0, 1.82, 1.33), (-.12, .22 + .16 * sl, 0)
        for i, o in enumerate(D):
            j = (.33 * i + .45 * t) % 1
            o.location, o.rotation_euler = (.30 + .30 * j, 1.65, 1.25 + .65 * j), (0, .3 * math.sin(4 * j), 0)
            o.scale = (max(.001, sl * (.6 + 1.0 * j) * min(1, 5 * (1 - j))),) * 3
        cam((lerp(-.75, .35, ease(u)), lerp(-1.25, -.95, u), lerp(1.45, 1.55, u)), (.08, 1.8, .98), 20, roll=lerp(-.04, .05, u))
        return {}
    return anim


def goggle(par=None, loc=(0, 0, 0), s=1., m=None):
    """Eclipse glasses of card: two black panes in a coloured card frame."""
    e_ = K.empty("egl", loc, par)
    e_.scale = (s,) * 3
    K.prim("cube", "egl", m or Z.TERRA(), e_, scale=(.20, .006, .068), size=2, bevel=.012)
    for q in (-1, 1):
        K.prim("cube", "egl", K.pbr("z_pan", (.006, .006, .010), .12, coat=1.), e_, loc=(q * .098, -.007, 0), scale=(.078, .003, .044), size=2, bevel=.008)
        K.prim("cube", "egl", m or Z.TERRA(), e_, loc=(q * .195, .11, .01), scale=(.004, .11, .016), size=2)
    return e_


def s_glasses(S, T):
    """And do not look at the sun without eclipse glasses, ever! Ziad holds a pair before his eyes, shakes one finger: no, no; the thin gold edge of the sun is mirrored in the black panes."""
    Z.air("hon30", 1.)
    hill()
    s = Z.Sun((2.0, 22, 6.6), 1.2)
    z = Z.ziad((.0, 1.65, 0), .05)
    gl = goggle(None, (0, 0, 0), .66)

    def anim(t, lt, u):
        s.set(-.45, t)
        k = ease(seg(u, .10, .32))
        f = math.sin(9 * lt)
        gl.location, gl.rotation_euler = (lerp(-.34, .0, k), lerp(1.18, 1.44, k), lerp(1.28, 1.600, k)), (0, 0, .05)
        zi(T, t, z, (.34 + .035 * f, -.40, 1.42, -1.2, .05), (lerp(-.34, -.16, k), lerp(-.44, -.26, k), lerp(1.24, 1.555, k), -.8, .1), 1, yaw=0, brows=-.3, tilt=.03 * f, blink=9)
        cam((lerp(.40, -.15, ease(u)), lerp(-.55, -.25, u), lerp(1.42, 1.46, u)), (.04, 1.6, 1.42), 25, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_three(S, T):
    """I shall wear three! Burghi puts on glasses: one, two, three over each other; walks proudly forward against a pole: dong."""
    Z.street(1.)
    b = Z.burghi()
    G_ = [goggle(None, (0, 0, 0), 1.12 + .06 * i, m) for i, m in enumerate((Z.TERRA(), O.GOLD(), Z.NAVY()))]
    K.tube("pol", [(.42, 1.0, 0), (.42, 1.0, 3.4)], .045, Z.BRZ(), None)

    def anim(t, lt, u):
        w = seg(u, .55, .74)
        x, y = lerp(-.20, .20, w), lerp(1.75, 1.45, w)
        v = max(0, lt * (1 - .74 / max(u, 1e-3)))
        r = .16 * math.exp(-4 * v) * math.sin(30 * v) * (v > 0)
        tl = .06 * math.sin(6 * lt) * (1 - w) + r
        bu(T, t, lt, b, x, y, .15 + .35 * w, look=(0, 0), wide=.5, brow=.9 - 1.6 * (v > 0), tilt=tl, arms=(1.4 + .7 * (u < .5), 1.4 + .7 * (u < .5)), blink=9)
        for i, o in enumerate(G_):
            k = ease(seg(u, .06 + .15 * i, .16 + .15 * i))
            a = .15 + .35 * w
            d = .285 + .035 * i
            o.location = (x + d * math.sin(a) + .9 * (1 - k) * (-1) ** i, y - d * math.cos(a), 1.255 + .5 * (1 - k))
            o.rotation_euler = (0, tl + 2 * (1 - k), a)
        cam((lerp(-.45, .20, ease(u)), lerp(-.70, -.90, u), lerp(1.25, 1.20, u)), (.05, 1.5, 1.08), 21, roll=lerp(-.04, .05, u) + .3 * r)
        return {}
    return anim
