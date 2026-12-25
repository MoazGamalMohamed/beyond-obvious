"""FILM 30, scene 13: everything stops.

Lines: 0 B Ziad! everything stopped! it was not me! | 1 Z its teeth are triangles, and some may get stuck in others | 2 B a computer that stops... like my computer! | 3 Z they tried it on the computer: it stopped after four months! | 4 B I want my money back! | 5 Z but the salt ate from it for two thousand years; perhaps it was more exact when it was new | 6 B I too was more exact when I was new... | 7 Z a drop of oil... and a small push... | 8 B it turns! it turns!"""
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
SOURCES = [(1, 1, "Live Science"), (3, 3, "Live Science"), (5, 5, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_stop)), dict(t0=w(0) - .3, f=live(s_notme)), dict(t0=w(1) - .3, f=live(s_teeth)), dict(t0=w(2) - .3, f=live(s_like)), dict(t0=w(3) - .3, f=live(s_model)), dict(t0=w(4) - .3, f=live(s_money)),
            dict(t0=w(5) - .3, f=live(s_salt)), dict(t0=g(5, .55), f=live(s_new)), dict(t0=w(6) - .3, f=live(s_old)), dict(t0=w(7) - .3, f=live(s_drop)), dict(t0=g(7, .52), f=live(s_push)), dict(t0=w(8) - .3, f=live(s_turns))]


def jerk(t, t0):
    """How the wheels stop: they run till t0, then two hard jerks, then nothing. Angle."""
    if t < t0:
        return .9 * t
    v = t - t0
    return .9 * t0 + .05 * math.exp(-7 * v) * math.sin(34 * v)


def s_stop(S, T):
    """The corridor of wheels runs... KRRK. One jerk, dust falls from the beams, a tooth jumps out: ping, ping. Silence."""
    st = Z.town(1.)
    D = W.Dots(260, (.62, .46, .24), 0, "dst")
    q = np.random.default_rng(4).random((260, 4))
    o = K.prim("cone", "tth", Z.BRZ(), None, radius1=.035, radius2=.004, depth=.08, vertices=3)
    t0 = .9

    def anim(t, lt, u):
        st(jerk(lt, t0))
        v = max(0, lt - t0)
        D.set(np.column_stack([4 * (q[:, 0] - .5), 1.2 + 2.6 * q[:, 1], np.maximum(.02, 2.7 - .3 * q[:, 2] - (.5 + q[:, 2]) * v - .6 * v * v)]), .012 * (v > 0) * (.3 + q[:, 3]))
        h = abs(math.sin(4.2 * v)) * math.exp(-1.1 * v)
        o.location, o.rotation_euler = ((.2 + .30 * v, 1.9 - .55 * v, .03 + 1.0 * h) if v > 0 else (0, 50, 0)), (5 * v, 7 * v, 0)
        s = .05 * math.exp(-5 * v) * math.sin(40 * v) * (v > 0)
        cam((lerp(-.75, .25, ease(u)), lerp(-.95, -.40, u), lerp(1.55, .80, ease(u)) + s), (.10, 2.2, lerp(1.35, .75, ease(u)) - s), 21, roll=lerp(-.05, .03, u) + s)
        return {}
    return anim


def s_notme(S, T):
    """Ziad! Everything stopped! It was not me! Burghi before the still wheels, both claws up; behind his back a spanner that he slowly lets go: clonk."""
    st = Z.town(1.05)
    b = Z.burghi()
    w_ = K.empty("spn", (0, 0, 0))
    K.prim("cube", "spn", O.BRASS(), w_, scale=(.020, .010, .13), size=2, bevel=.005)
    for s in (-1, 1):
        K.prim("torus", "spn", O.BRASS(), w_, loc=(0, 0, s * .15), rot=(PI / 2, 0, 0), major_radius=.036, minor_radius=.013, major_segments=30)

    def anim(t, lt, u):
        st(1.1)
        k = seg(u, .55, .60)
        v = max(0, lt * (1 - .60 / max(u, 1e-3)))
        w_.location, w_.rotation_euler = (.47, 1.52, max(.05, 1.12 - 4.9 * v * v)), (0, .15 + 4 * v * (v < .46), 0)
        bu(T, t, lt, b, .02, 1.6, .05, look=(lerp(-.5, .6, seg(u, .66, .76)), lerp(.2, -.5, seg(u, .66, .76))), wide=.9, brow=-.7, tilt=.06 * math.sin(6 * lt), arms=(2.3 + .1 * math.sin(9 * lt), 1.9 + .3 * k), blink=lt - 1.2)
        cam((lerp(-.45, .20, ease(u)), lerp(-1.0, -.70, u), lerp(1.25, 1.18, u)), (.06, 1.7, 1.02), 21, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_teeth(S, T):
    """Its teeth are triangles, and some may get stuck in others. Very close: two bronze wheels, three-cornered teeth; tooth climbs on tooth, trembles, sticks; a red glow at the place."""
    Z.air("nav30", .8)
    Z.lamps(1.05, (0, 2.3, 1.3))
    m2 = mat("z_br2", (.50, .22, .060), .28, coat=.8)
    r1, r2 = .95, .62
    a_ = Z.gear(r1, 44, None, (-.98, 2.3, 1.15), m2, .12, 5)
    b_ = Z.gear(r2, 29, None, (.555, 2.3, 1.32), mat("z_br3", (.80, .46, .11), .42, coat=.6), .12, 4)
    gl = K.light("POINT", (.0, 2.05, 1.27), 0, (1, .30, .08), .05)
    D = W.Dots(60, (1, .52, .12), 3., "spk")
    q = np.random.default_rng(6).random((60, 4))

    def anim(t, lt, u):
        t0 = .42 * lt / max(u, 1e-3)
        if u < .42:
            a = .16 * lt
        else:
            v = lt - t0
            a = .16 * t0 + .010 * math.sin(30 * v) * (.5 + .5 * math.sin(3 * v))
        a_.rotation_euler.y = a
        b_.rotation_euler.y = -a * r1 / r2 + .05 + (.03 * seg(u, .36, .42))
        s = seg(u, .42, .5) * (.7 + .3 * math.sin(20 * t))
        gl.data.energy = 5 * s
        j = (q[:, 0] + 1.8 * t) % 1
        D.set(np.column_stack([.0 + .5 * j * (q[:, 1] - .5), 2.2 - .3 * j * q[:, 2], 1.27 + .5 * j * (q[:, 3] - .3) - .3 * j * j]), .007 * s * (1 - j))
        cam((lerp(-.55, .35, ease(u)), lerp(.25, .85, ease(u)), lerp(1.65, 1.35, u)), (.0, 2.3, 1.26), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_like(S, T):
    """A computer that stops... like my computer! Burghi next to an old computer: on its screen an hourglass turns; he gives it a kick; a cuckoo comes out."""
    Z.town(.9)(1.1)
    b = Z.burghi()
    P.table(.62, 1.75, .62, .42)
    pc = K.empty("pc", (.62, 1.70, .62))
    K.prim("cube", "pc", Z.CREAM(), pc, loc=(0, 0, .28), scale=(.27, .22, .23), size=2, bevel=.03)
    K.prim("cube", "pc", K.pbr("z_scr", (.02, .07, .10), .2, coat=1., emit=(.04, .16, .20), es=.7), pc, loc=(0, -.225, .30), scale=(.21, .01, .165), size=2, bevel=.02)
    K.prim("cube", "pc", Z.CREAM(), pc, loc=(0, -.36, .03), scale=(.25, .09, .018), size=2, bevel=.008)
    h = K.empty("hgl", (0, -.245, .30), pc)
    gm = K.pbr("z_hgl", (1, .7, .2), .4, emit=(1, .62, .18), es=1.6)
    for s in (0, PI):
        K.prim("cone", "hgl", gm, h, loc=(0, 0, .035 * (1 if s else -1)), rot=(s, 0, 0), radius1=.055, radius2=.004, depth=.07, vertices=30)
    cu = K.empty("cko", (0, 0, 0))
    K.prim("uv_sphere", "cko", O.GOLD(), cu, scale=(.05, .07, .05), segments=26, ring_count=18)
    K.prim("uv_sphere", "cko", O.GOLD(), cu, loc=(0, -.06, .05), radius=.036, segments=26, ring_count=18)
    K.prim("cone", "cko", Z.TERRA(), cu, loc=(0, -.11, .05), rot=(PI / 2, 0, 0), radius1=.014, radius2=.002, depth=.05, vertices=16)

    def anim(t, lt, u):
        h.rotation_euler.y = PI * ease(seg((1.1 * lt) % 1, .3, .9)) + PI * int(1.1 * lt)
        k = seg(u, .50, .56)
        v = max(0, lt * (1 - .56 / max(u, 1e-3)))
        s = .10 * math.exp(-5 * v) * math.sin(38 * v) * (v > 0)
        pc.rotation_euler.y = s
        out = ease(seg(u, .60, .66)) * (.75 + .25 * math.cos(16 * v))
        cu.location = (.62, 1.72 - .30 * out, 1.185 + .02 * out) if u > .6 else (0, 50, 0)
        bu(T, t, lt, b, -.22 + .06 * math.sin(PI * k), 1.55, .25, look=(.7, -.1 + .4 * seg(u, .6, .66)), wide=.3 + .6 * seg(u, .6, .66), brow=-.9, tilt=.30 * math.sin(PI * k), arms=(1.4, 1.5 + .3 * math.sin(7 * lt)), blink=lt - .7)
        cam((lerp(-.45, .30, ease(u)), lerp(-.85, -.60, u), lerp(1.30, 1.20, u)), (.16, 1.6, 1.02), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_model(S, T):
    """They tried it on the computer: it stopped after four months! On a dark screen as high as a house a model of thin gold lines turns; four moons light up above; then the lines stand still."""
    Z.air("nav30", .7)
    Z.lamps(.7, (0, 2.0, 1.3))
    O.parquet(-4, 6, 9)
    K.prim("cube", "big", Z.WD(2), None, loc=(.45, 3.35, 1.55), scale=(1.42, .05, 1.0), size=2, bevel=.03)
    K.prim("cube", "big", K.pbr("z_bsc", (.004, .020, .034), .25, coat=1.), None, loc=(.45, 3.28, 1.55), scale=(1.34, .02, .92), size=2)
    lm = K.pbr("z_lin", (1, .7, .3), .4, emit=(1, .60, .18), es=1.6)
    R_ = []
    for x, z, r, n in ((.10, 1.42, .50, 40), (.88, 1.55, .32, 26), (1.32, 1.22, .22, 18), (.62, .98, .20, 16)):
        e_ = K.empty("wir", (x, 3.24, z))
        P_ = []
        for i in range(n):
            for d, q in ((0, 1.), (.5, 1.10)):
                a = 2 * PI * (i + d) / n
                P_.append((q * r * math.sin(a), 0, q * r * math.cos(a)))
        K.tube("wir", P_ + [P_[0]], .006, lm, e_)
        K.prim("torus", "wir", lm, e_, rot=(PI / 2, 0, 0), major_radius=.78 * r, minor_radius=.005, major_segments=80)
        for i in range(4):
            a = PI * i / 4
            K.tube("wir", [(.78 * r * math.sin(a), 0, .78 * r * math.cos(a)), (-.78 * r * math.sin(a), 0, -.78 * r * math.cos(a))], .005, lm, e_)
        R_.append((e_, r))
    M_ = []
    for i in range(4):
        m = K.pbr("z_4m%d" % i, (.95, .90, .75), .4, emit=(1, .90, .66), es=0)
        K.prim("ico_sphere", "fmo", m, None, loc=(-.45 + .60 * i, 3.18, 2.24), radius=.085, subdivisions=5)
        M_.append(m)
    z = Z.ziad((-.62, 1.85, 0), .45)

    def anim(t, lt, u):
        t0 = .72 * lt / max(u, 1e-3)
        a = .9 * lt if u < .72 else jerk(lt, t0)
        for i, (e_, r) in enumerate(R_):
            e_.rotation_euler.y = a * .5 / r * (1 if i % 2 == 0 else -1)
        for i, m in enumerate(M_):
            OK.ES(m, 1.5 * seg(u, .22 + .14 * i, .27 + .14 * i))
        OK.ES(lm, 1.6 if u < .72 else 1.1 + .7 * (math.sin(16 * t) > 0))
        zi(T, t, z, (.56, -.30, lerp(1.25, 1.40, ease(seg(u, .1, .3))), -.7, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.5, .1, seg(u, .74, .84)), brows=.6, blink=lt - 1.2)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.0, -.75, u), lerp(1.25, 1.45, u)), (.10, 2.4, 1.40), 20, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_money(S, T):
    """I want my money back! Burghi at a ticket window in the wall of the box with a very long receipt; behind the little window nobody; the shutter falls."""
    st = Z.town(1.)
    st(1.1)
    b = Z.burghi()
    K.prim("cube", "tkt", Z.TERRA(), None, loc=(.70, 2.0, .80), scale=(.42, .14, .80), size=2, bevel=.03)
    K.prim("cube", "tkt", K.pbr("z_tkl", (1, .8, .5), .5, emit=(1, .66, .28), es=1.1), None, loc=(.70, 1.855, 1.18), scale=(.26, .01, .22), size=2)
    K.prim("cube", "tkt", O.WOOD(1), None, loc=(.70, 1.76, .93), scale=(.34, .12, .02), size=2, bevel=.006)
    sh = K.prim("cube", "tkt", Z.NAVY(), None, loc=(.70, 1.835, 1.62), scale=(.28, .012, .23), size=2, bevel=.006)
    for i in range(5):
        K.prim("cube", "tkt", O.BRASS(), sh, loc=(0, -1.2, -.8 + .4 * i), scale=(.95, .3, .02), size=2)
    n = 60
    a = np.linspace(0, 1, n)
    pp = K.mesh("rcp", np.zeros((n * 2, 3)), OK.grid(n, 2), Z.CREAM(), None, smooth=False)
    pp.modifiers.new("t", "SOLIDIFY").thickness = .003

    def anim(t, lt, u):
        k = seg(u, .58, .64)
        sh.location.z = lerp(1.62, 1.18, k ** 2) + .02 * math.exp(-6 * max(0, u - .64) * 3) * abs(math.sin(40 * max(0, u - .64)))
        w = .07 * math.sin(10 * lt)
        x = .28 + w * (1 - a) + .05 * np.sin(9 * a + 5 * t)
        y = 1.18 - .30 * a + .04 * np.cos(11 * a)
        z_ = np.maximum(.02 + .015 * np.sin(30 * a), 1.45 + w - 1.75 * a)
        A.put(pp, np.concatenate([np.stack([x - .06, y, z_], -1), np.stack([x + .06, y, z_], -1)]))
        bu(T, t, lt, b, -.12, 1.55, .55 - .5 * seg(u, .7, .8), look=(.8 - .8 * seg(u, .7, .8), .1), wide=.6, brow=-1., tilt=w, arms=(1.4, 2.25 + w), blink=lt - .8)
        cam((lerp(-.40, .25, ease(u)), lerp(-.90, -.70, u), lerp(1.35, 1.22, u)), (.16, 1.7, 1.04), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_salt(S, T):
    """But the salt ate from it for two thousand years. Close: a green wheel under water; white crystals grow on its teeth like little mouths; pieces crumble off."""
    Z.deep(1., ruins=False)
    g_ = Z.gear(.75, 34, None, (0, 2.3, 1.15), Z.PAT(0), .11, 4)
    q = np.random.default_rng(9)
    C_ = []
    sm = K.pbr("z_slt", (.86, .88, .84), .25, coat=1., sss=.3)
    for i in range(70):
        a, r = q.uniform(0, 2 * PI), q.uniform(.56, .80)
        o = K.prim("cube", "slt", sm, None, loc=(r * math.sin(a), 2.3 - .07, 1.15 + r * math.cos(a)), rot=tuple(q.uniform(0, 3, 3)), scale=(.022, .022, .022), size=2, bevel=.003)
        C_.append((o, q.random(), q.uniform(.6, 1.7)))
    D = W.Dots(150, (.12, .34, .28), 0, "crb")
    p = q.random((150, 5))

    def anim(t, lt, u):
        for o, d, s in C_:
            k = ease(seg(u, .05 + .5 * d, .35 + .5 * d))
            o.scale = (max(.0005, .022 * s * k),) * 3
        j = (p[:, 0] + .28 * t) % 1
        a = 2 * PI * p[:, 1]
        D.set(np.column_stack([.76 * np.sin(a) + .10 * j * (p[:, 2] - .5), 2.2 - .3 * j * p[:, 2], 1.15 + .76 * np.cos(a) - .9 * j * j]), .014 * (1 - j) * (.3 + p[:, 4]) * seg(u, .1, .4))
        g_.rotation_euler.y = .02 * math.sin(t)
        cam((lerp(.75, -.20, ease(u)), lerp(.70, 1.05, u), lerp(1.95, 1.55, u)), (lerp(.20, .10, u), 2.3, lerp(1.35, 1.45, u)), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_new(S, T):
    """Perhaps it was more exact when it was new. The same wheel without rust: like gold, sharp teeth, runs like silk with two others; Ziad's face behind them."""
    Z.air("nav30", .85)
    Z.lamps(1.1, (0, 2.1, 1.3))
    tr = Z.Train([(-.42, 1.10, .46, 36), (.36, 1.42, .34, 27, 0), (.86, 1.02, .28, 22, 1)], 1.75, None, .06)
    z = Z.ziad((.02, 2.35, .12), .0)

    def anim(t, lt, u):
        tr.set(1.1 * t)
        zi(T, t, z, R1, R2, 1, yaw=.25 * math.sin(.9 * t), brows=.6, blink=lt - .9)
        cam((lerp(-.55, .45, ease(u)), lerp(-.35, -.10, u), lerp(1.25, 1.45, u)), (.08, 1.9, lerp(1.30, 1.42, u)), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_old(S, T):
    """I too was more exact when I was new... Burghi looks at a small framed picture: himself, shiny, with a bow; a screw falls from him: tik."""
    Z.town(.85)(1.1)
    b = Z.burghi()
    fr = K.empty("pic", (0, 0, 0))
    K.prim("cube", "pic", O.GOLD(), fr, scale=(.14, .012, .17), size=2, bevel=.008)
    K.prim("cube", "pic", Z.NAVY(), fr, loc=(0, -.010, 0), scale=(.115, .006, .145), size=2)
    tl = K.pbr("z_tel", (.02, .34, .32), .25, coat=1.)
    K.prim("uv_sphere", "pic", tl, fr, loc=(0, -.02, .035), scale=(.052, .012, .050), segments=40, ring_count=26)
    K.prim("uv_sphere", "pic", tl, fr, loc=(0, -.02, -.065), scale=(.042, .012, .046), segments=40, ring_count=26)
    for s in (-1, 1):
        K.prim("uv_sphere", "pic", O.IVOR(), fr, loc=(s * .021, -.033, .050), scale=(.018, .005, .022), segments=24, ring_count=16)
        K.prim("uv_sphere", "pic", G.INK(), fr, loc=(s * .018, -.038, .050), scale=(.008, .004, .010), segments=18, ring_count=12)
        K.prim("cone", "pic", Z.TERRA(), fr, loc=(s * .018, -.034, -.022), rot=(0, s * PI / 2, 0), radius1=.016, radius2=.004, depth=.03, vertices=18)
    sc = K.prim("cylinder", "scr", O.BRASS(), None, radius=.016, depth=.05, vertices=6)

    def anim(t, lt, u):
        fr.location, fr.rotation_euler = (.27, 1.10, 1.05 + .008 * math.sin(2 * t)), (-.15, 0, .35)
        v = max(0, lt * (1 - .66 / max(u, 1e-3)))
        sc.location = (-.25, 1.35, max(.03, .95 - 4.9 * v * v) + .10 * abs(math.sin(10 * v)) * math.exp(-4 * v) * (v > .43)) if v > 0 else (0, 50, 0)
        sc.rotation_euler = (3 * v, 8 * v, 0)
        k = seg(u, .70, .80)
        bu(T, t, lt, b, -.08, 1.55, .20, look=(lerp(.6, -.6, k), lerp(-.2, -.8, k)), wide=.3, brow=-.8, tilt=.14, arms=(1.0, 1.9), blink=lt - 1.)
        cam((lerp(.45, .0, u), lerp(-.75, -.45, ease(u)), lerp(1.40, 1.25, u)), (.03, 1.5, 1.06), 23, roll=lerp(-.03, .05, u))
        return {}
    return anim


def oilcan(par=None):
    """A little oil can with a long thin spout to the left (-x)."""
    E = K.empty("oil", (0, 0, 0), par)
    V.lathe("oil", [(0, 0), (.10, 0), (.10, .10), (.03, .17), (.02, .20), (0, .20)], O.BRASS(), E, n=50)
    K.tube("oil", [(0, 0, .18), (-.05, 0, .27), (-.20, 0, .33), (-.30, 0, .28)], .008, O.BRASS(), E)
    K.tube("oil", [(.09, 0, .03), (.16, 0, .06), (.15, 0, .14), (.05, 0, .16)], .009, O.BRASS(), E)
    return E


def s_drop(S, T):
    """A drop of oil... Very close: from the thin spout a golden drop grows, hangs, in it the whole corridor upside down; it falls on the teeth."""
    Z.town(.8)(1.1)
    Z.gear(.50, 30, None, (-.25, 1.55, .72), mat("z_br2", (.50, .22, .060), .28, coat=.8), .09, 5)
    Z.gear(.34, 21, None, (.62, 1.55, .78), mat("z_br3", (.80, .46, .11), .42, coat=.6), .09, 4)
    c = oilcan()
    c.scale = (1.15,) * 3
    d = K.prim("uv_sphere", "drp", K.pbr("z_oil", (1., .60, .06), .04, coat=1., sss=.3, emit=(1, .55, .06), es=.25), None, radius=1, segments=44, ring_count=30)
    ri = K.prim("torus", "drp", d.data.materials[0], None, major_radius=1, minor_radius=.12, major_segments=50)

    def anim(t, lt, u):
        c.location, c.rotation_euler = (.60, 1.48, lerp(1.35, 1.24, ease(seg(u, 0, .25)))), (0, -.16, 0)
        sx, sz = .245, c.location.z + .345
        k = seg(u, .15, .62)
        v = max(0, lt * (1 - .64 / max(u, 1e-3)))
        z_ = sz - .02 - .035 * k - 4.9 * v * v
        r = .012 + .024 * k
        hit = z_ < 1.18
        d.location, d.scale = ((sx, 1.48, z_) if not hit else (0, 50, 0)), (r, r, r * (1.15 + .5 * min(1, 3 * v)))
        h = seg(u, .80, 1.) if hit else 0
        ri.location, ri.scale = ((sx, 1.50, 1.10) if hit else (0, 50, 0)), (.02 + .12 * h, .02 + .06 * h, .03 * (1 - h) + .002)
        cam((lerp(.45, .05, ease(u)), lerp(.55, .75, u), lerp(1.62, 1.42, u)), (lerp(.28, .20, u), 1.5, lerp(1.48, 1.25, ease(seg(u, .5, .9)))), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_push(S, T):
    """...and a small push... Ziad's fingertip on the great wheel; he holds his breath; Burghi behind him has crossed all his claws."""
    st = Z.town(1.)
    g_ = Z.gear(.58, 34, None, (.72, 1.65, 1.05), mat("z_br3", (.80, .46, .11), .42, coat=.6), .07, 5)
    z, b = Z.ziad((-.12, 1.75, 0), .55), Z.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .35, .70))
        a = .05 * k + .5 * max(0, u - .75) ** 2 * 8
        g_.rotation_euler.y = a
        st(1.1 + a)
        zi(T, t, z, (lerp(.45, .52, k), lerp(-.52, -.50, k), lerp(1.15, 1.22, k), -.4, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.04, brows=.8, blink=lt - .4)
        bu(T, t, lt, b, -.78, 2.05, .5, look=(.9, .1), wide=.9, brow=-.6, tilt=.04 * math.sin(20 * t), arms=(1.75, 1.75), blink=9)
        cam((lerp(-.55, .10, ease(u)), lerp(-.95, -.70, u), lerp(1.45, 1.32, u)), (.08, 1.8, 1.18), 21, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_turns(S, T):
    """It turns! It turns! All the wheels run, light goes through the corridor; Burghi rides on the great wheel round and round, arms up."""
    st = Z.town(1.15)
    R_ = .82
    g_ = Z.gear(R_, 40, None, (.10, 2.1, 1.12), mat("z_br3", (.80, .46, .11), .42, coat=.6), .10, 5)
    b = Z.burghi()
    D = W.Dots(200, (1, .74, .28), 2.2, "glt")
    q = np.random.default_rng(5).random((200, 5))
    l = K.light("AREA", (0, .1, 2.4), 60, Z.AMB, 1., (0, 2, 1.1))
    l.visible_glossy = False

    def anim(t, lt, u):
        st(1.6 * t)
        a = 1.5 * lt
        g_.rotation_euler.y = a
        c = a - .9
        bu(T, t, lt, b, .10 + .62 * R_ * math.sin(c), 1.90, .0, z=1.12 + .62 * R_ * math.cos(c) - .62, look=(.4 * math.sin(5 * t), .4), wide=.6, brow=1., tilt=.10 * math.sin(6 * t), arms=(2.5 + .2 * math.sin(11 * t), 2.5 - .2 * math.sin(11 * t)), blink=lt - .9)
        j = (q[:, 0] + .3 * t) % 1
        D.set(np.column_stack([3.4 * (q[:, 1] - .5), 1.2 + 1.8 * q[:, 2], 2.8 - 2.6 * j]), .010 * (.3 + q[:, 3]) * (.5 + .5 * np.sin(9 * t + 40 * q[:, 4])) * np.sin(PI * j))
        cam((lerp(.55, -.45, ease(u)), lerp(-1.35, -1.05, u), lerp(.95, 1.45, u)), (.06, 2., 1.22), 20, roll=lerp(-.07, .07, u))
        return {}
    return anim
