"""FILM 26, scene 2: the cellar of needles. An ordinary earthquake scribbles; this one combs. One beat in a minute and a half, for nine days."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import neigh as G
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
SOURCES = [(2, 2, "UCL"), (3, 5, "Science"), (7, 7, "Science"), (9, 9, "UCL")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_cellar)), dict(t0=w(0) - .3, f=live(s_row)), dict(t0=w(1) - .3, f=live(s_angry)), dict(t0=w(2) - .3, f=live(s_macro)), dict(t0=w(3) - .3, f=live(s_date)), dict(t0=e(3) + .15, f=live(s_all)),
            dict(t0=w(4) - .3, f=live(s_comb)), dict(t0=w(5) - .3, f=live(s_beat)), dict(t0=w(6) - .3, f=live(s_ask)), dict(t0=w(7) - .3, f=live(s_nine)), dict(t0=w(8) - .3, f=live(s_sing)), dict(t0=w(9) - .3, f=live(s_note))]


def cellar(k=1., y=3.2, tgt=(0, .6, 1.0), lamps=((-1.6, 1.3, 2.4), (1.6, 1.3, 2.4))):
    """Brick vaults in ochre, copper pipes, brass drums."""
    A.air("night26", k, tgt)
    O.parquet(-3, y + .2, 6)
    G.paper_((.20, .105, .040), y, 22, 5, 2, 2)
    f = G.pipes(y, 11, 4, n=6)
    for x in (-7.2, -3.6, 0, 3.6, 7.2):
        K.tube("va", [(x + 1.8 * math.cos(a), y - .25, 1.7 + 1.5 * math.sin(a)) for a in np.linspace(0, PI, 30)], .16, mat("n_vlt", (.33, .16, .060), .9, bump=1.2, bscale=9), None)
        K.prim("cube", "va", mat("n_vlt", (.33, .16, .060), .9, bump=1.2, bscale=9), None, loc=(x + 1.8, y - .25, .85), scale=(.17, .17, .85), size=2, bevel=.03)
    for p in lamps:
        O.lamp(p, 1.05, 60 * k)
    O.key(.8 * k, tgt)
    return f


def s_cellar(S, T):
    """Down in the cellar: rows of turning drums with paper, a needle on each; the light of one lamp slides over them."""
    f = cellar(1.0)
    D = []
    for j in range(4):
        for i in range(-3, 4):
            D.append((G.Drum((i * .95 + .25 * (j % 2), .1 + .85 * j, .0 + .28 * j), "quake" if (i * 3 + j) % 4 else "comb", s=1.0), i * 1.3 + j))
            if j:
                K.prim("cube", "sh", O.WOOD(1), None, loc=(i * .95 + .25 * (j % 2), .1 + .85 * j, .13 * j), scale=(.44, .28, .14 * j), size=2)

    def anim(t, lt, u):
        f(t, .7)
        for d, p in D:
            d.set(.9 * t + p)
        cam((lerp(-2.2, 1.2, ease(u)), lerp(-1.4, -1.8, u), lerp(1.10, 1.75, u)), (lerp(-.6, .4, ease(u)), 1.4, .75), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_row(S, T):
    """Here in the cellar are needles that feel every tremor of the planet. Ziad bends over the first drum with a lantern; Burghi stamps his wheel and every needle jumps."""
    f = cellar(1.)
    D = [G.Drum((-1.0 + .85 * i, .35, .62), "quake", s=1.0) for i in range(4)]
    K.prim("cube", "tb", O.WOOD(1), None, loc=(.3, .35, .58), scale=(1.9, .33, .035), size=2, bevel=.01)
    for x in (-1.5, 2.1):
        K.prim("cube", "tb", O.WOOD(1), None, loc=(x, .35, .28), scale=(.05, .28, .28), size=2)
    z, b = G.ziad(), G.burghi()

    def anim(t, lt, u):
        f(t, .5)
        h = abs(math.sin(2.1 * lt)) ** .6 if u > .55 else 0
        for i, d in enumerate(D):
            d.set(.7 * t + i, 1 + .6 * (h < .25) * (u > .55))
        z.location, z.rotation_euler = (-.75, 1.05, 0), (0, 0, .15)
        zi(T, t, z, (.05, -.42, 1.12, -.3, .8), None, 1, yaw=.25, pitch=.30, brows=.4, lean=.16, blink=lt - .8)
        bu(T, t, lt, b, .95, 1.15, -.35, z=.10 * h, look=(-.5, -.5), wide=.4, brow=.5, tilt=.05 * math.sin(4 * lt), arms=(1.5, 1.9), blink=lt - 1.3)
        cam((lerp(-1.5, -.2, u), lerp(-1.6, -1.45, u), lerp(1.75, 1.55, u)), (lerp(-.2, .1, u), .7, 1.0), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_angry(S, T):
    """This needle draws like an angry child! Burghi's face follows a needle that scribbles wildly; ink spots on his cheek."""
    f = cellar(1.)
    d = G.Drum((.0, .15, .55), "quake", s=1.15)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .15, .50), scale=(.8, .34, .04), size=2, bevel=.01)
    b = G.burghi()
    H = bpy.data.objects["b_head"]
    q = random.Random(8)
    SP = [K.prim("uv_sphere", "ink", G.INK(), H, loc=(-.27 + .10 * q.random(), -.205 - .02 * i % .03, -.10 + .05 * i), scale=(.020 + .012 * q.random(), .014, .022), segments=20, ring_count=12) for i in range(4)]

    def anim(t, lt, u):
        f(t, .8)
        a = 2 * PI * (.24 + .16 * ((1.1 * lt) % 1.5))
        d.set(a, 1.1)
        for i, o in enumerate(SP):
            o.hide_render = u < .25 + .15 * i
        n = d.N.location.x
        bu(T, t, lt, b, .0, .85, 0, z=.22, look=(4 * n, -.8), wide=.7, brow=-.6, tilt=.8 * n, arms=(2.0, 2.0), blink=9)
        cam((lerp(.70, -.20, u), lerp(-1.15, -.95, u), lerp(1.45, 1.36, u)), (0, .4, lerp(1.08, 1.14, u)), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_macro(S, T):
    """This is an ordinary earthquake. Lines upon lines. The needle from very near: fast black strokes grow, shrink, die."""
    f = cellar(.9, lamps=((.9, 1.3, 1.9),))
    d = G.Drum((0, 0, .5), "quake", s=1.6)
    K.light("AREA", (-.8, -.9, 1.7), 26, (1, .84, .55), .4, (0, 0, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        d.set(2 * PI * lerp(.18, .56, u))
        n = d.N.location.x * 1.6
        cam((lerp(-.62, .30, u), lerp(-.92, -.78, u), lerp(1.45, 1.25, u)), (lerp(-.10, .06, u) + .15 * n, -.12, 1.10), 27, roll=lerp(-.14, .06, u))
        return {}
    return anim


def s_date(S, T):
    """And this is what they drew in September 2023. Ziad pulls a cloth from a larger drum in the middle of the vault; golden dust."""
    f = cellar(1.1)
    d = G.Drum((.25, .55, .30), "comb", s=1.9)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(.25, .55, .15), scale=(.85, .55, .15), size=2, bevel=.02)
    z = G.ziad()
    n, m = 50, 40
    CL = K.mesh("clo", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], O.MUST(), None)
    CL.modifiers.new("s", "SOLIDIFY").thickness = .01
    U_, V_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m))

    def anim(t, lt, u):
        f(t, .8)
        d.set(.9 * t)
        z.location, z.rotation_euler = (-1.05, .75, 0), (0, 0, .55)
        k = ease(seg(u, .12, .42))
        zi(T, t, z, (lerp(.42, .30, k), -.36, lerp(1.45, 1.22, k), -.2, .9), None, 1, yaw=.45, pitch=.05, brows=.4, blink=lt - .9)
        x = .25 + .85 * U_ - 1.35 * k * (1 + .25 * U_)
        y = .55 + .62 * V_ - .25 * k
        z_ = 1.48 - .55 * np.clip(np.abs(U_) - .60, 0, 1) - .55 * np.clip(np.abs(V_) - .55, 0, 1) + .04 * np.sin(9 * U_ + 5 * V_ + 5 * t)
        z_ = z_ * (1 - k) + k * (1.05 - .95 * (np.abs(V_)) ** .7 * .8 + .22 * np.sin(4 * U_ + 6 * t) * (1 - .5 * k))
        A.put(CL, np.stack([x, y, np.maximum(.02, z_)], -1).reshape(-1, 3))
        cam((lerp(1.45, .55, u), lerp(-2.0, -1.75, u), lerp(1.45, 1.50, u)), (lerp(-.10, .0, u), .6, 1.12), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_all(S, T):
    """All the needles of the cellar fall, one after another, into the same slow swing."""
    f = cellar(1.)
    D = []
    for j in range(3):
        for i in range(-3, 4):
            K.prim("cube", "sh", O.WOOD(1), None, loc=(i * .85, .2 + .85 * j, .10 + .17 * j), scale=(.42, .28, .10 + .17 * j), size=2, bevel=.01)
            D.append((G.Drum((i * .85, .2 + .85 * j, .20 + .34 * j), "comb"), G.Drum((i * .85, .2 + .85 * j, .20 + .34 * j), "quake"), abs(i) + 1.2 * j))
    al = [([o for o in O.under(a.E)], [o for o in O.under(b.E)], a, b, p) for a, b, p in D]

    def anim(t, lt, u):
        f(t, 1.2)
        for A_, B_, a, b, p in al:
            k = u > .10 + .11 * p
            for o in A_:
                o.hide_render = not k
            for o in B_:
                o.hide_render = k
            a.set(1.1 * t)
            b.set(1.7 * t + p)
        cam((lerp(.2, -.9, ease(u)), lerp(-1.1, -1.9, u), lerp(1.35, 1.65, u)), (0, 1.0, .95), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_comb(S, T):
    """A wave... then a wave... then a wave. Like a comb! He has torn off a strip, holds it against his cap and combs himself with it."""
    f = cellar(1.)
    b = G.burghi()
    E = K.empty("stp", (0, 0, 0))
    n = 160
    K.mesh("st", [(x, y, 0) for y in (-.10, .10) for x in np.linspace(-.42, .42, n)], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], G.PAPR(), E).modifiers.new("s", "SOLIDIFY").thickness = .004
    for s in (-1, 1):
        K.tube("st", [(float(x), .070 * math.sin(2 * PI * 11 * (x + .42) / .84), s * .006) for x in np.linspace(-.41, .41, 300)], .0055, G.INK(), E)

    def anim(t, lt, u):
        f(t, .8)
        k = ease(seg(u, .60, .74))
        s = math.sin(5.5 * lt)
        bu(T, t, lt, b, .0, .8, .05, z=.05, look=(.5 * s * (1 - k) + .5 * k, lerp(-.3, .6, k)), wide=lerp(.2, .7, k), brow=lerp(0, 1, k), tilt=.10 * s, arms=(1.75 + .65 * k, 1.75 + .75 * k + .12 * s * k), blink=lt - .8)
        bpy.context.view_layer.update()
        a, c = O.claw(-1), O.claw(1)
        m = (a + c) / 2 + Vector((0, -.06, .03))
        d = c - a
        E.location = m if k < .5 else c + Vector((-.16, -.05, .10))
        E.rotation_euler = (PI / 2 + .25, 0, 0) if k < .5 else (PI / 2 + .1, .8 + .15 * s, 0)
        E.scale = (min(1.1, d.length / .84),) * 3 if k < .5 else (.8,) * 3
        cam((lerp(.45, -.15, u), lerp(-1.15, -.85, u), lerp(1.20, 1.36, u)), (0, .7, lerp(1.08, 1.22, u)), 22, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_beat(S, T):
    """One beat every minute and a half. No faster, no slower. The big brass watch and the drum: each time the red hand passes, the needle turns back."""
    import f2508_fall as f8
    f = cellar(1.)
    d = G.Drum((-.55, .35, .30), "comb", s=1.6)
    E, H = f8.watch(1.0)
    E.location, E.rotation_euler = (.70, .75, 1.08), (-.05, 0, -.25)
    K.tube("hk", [(.70, .75, 1.85), (.70, .75, 3.4)], .010, O.BRASS(), None)

    def anim(t, lt, u):
        f(t, .7)
        a = 2.2 * lt
        d.set(a / 13 * 1.0)
        E.rotation_euler.y = .05 * math.sin(2.2 * lt)
        H.rotation_euler.y = a
        cam((lerp(-.75, .25, u), lerp(-1.75, -1.45, u), lerp(1.35, 1.12, u)), (lerp(-.05, .12, u), .5, 1.02), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_ask(S, T):
    """And how long did it go on like this? Burghi's head sticks through a ring of paper, his claws count on the needle."""
    f = cellar(1.)
    b = G.burghi()
    d = G.Drum((.72, .35, .42), "comb", s=1.25)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(.72, .35, .20), scale=(.5, .33, .20), size=2, bevel=.02)

    def anim(t, lt, u):
        f(t, .7)
        d.set(1.0 * t)
        bu(T, t, lt, b, -.30, .80, .35, z=.06, look=(.7, lerp(-.4, .2, u)), wide=.3, brow=.4, tilt=.08 * math.sin(3 * lt), arms=(1.4, 1.65), blink=lt - .6)
        cam((lerp(-1.0, -.55, u), lerp(-1.05, -.95, u), lerp(1.05, 1.25, u)), (.02, .7, 1.08), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nine(S, T):
    """Nine days. Without a stop. Past nine round windows the sun rises and falls; below runs the paper with the same wave, without an end."""
    A.air("night26", 1., (0, 2, 1))
    G.paper_((.20, .105, .040), 2.6, 26, 5, 2, 1)
    O.parquet(-2, 3, 13)
    SU = []
    for i in range(9):
        x = -6.4 + 1.6 * i
        K.prim("torus", "wi", O.WOOD(1), None, loc=(x, 2.54, 1.72), rot=(PI / 2, 0, 0), major_radius=.60, minor_radius=.055, major_segments=80)
        m = K.pbr("n_sk%d" % i, (.0, .02, .02), .6, emit=(.62, .30, .06), es=.8)
        K.prim("cylinder", "wi", m, None, loc=(x, 2.56, 1.72), rot=(PI / 2, 0, 0), radius=.58, depth=.02, vertices=80)
        s = K.prim("uv_sphere", "wi", O.AMB(4.), None, loc=(x, 2.52, 1.7), scale=(.12, .012, .12), segments=40, ring_count=20)
        SU.append((x, m.node_tree.nodes["Principled BSDF"], s, i))
    n = 700
    BD = K.mesh("bd", [(0, 0, 0)] * (2 * 60), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(59)], G.PAPR(), None)
    A.put(BD, [p for i in range(60) for p in ((-9 + 18 * i / 59, 2.2, .28), (-9 + 18 * i / 59, 2.28, .92))])
    IK = K.mesh("ik", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], G.INK(), None)
    b = G.burghi()
    O.key(1., (0, 1.5, 1.2))

    def anim(t, lt, u):
        X_ = lerp(-6.4, 6.4, u)
        for x, nd, s, i in SU:
            f = max(-.2, min(1.2, 9 * u - i + .10))
            h = math.sin(PI * max(0, min(1, f)))
            s.location = (x - .45 + .9 * f, 2.52, 1.42 + .55 * h)
            s.hide_render = not 0 < f < 1 or math.hypot(s.location.x - x, s.location.z - 1.72) > .46
            nd.inputs["Emission Strength"].default_value = .05 + .75 * h
        x = np.linspace(-9, 9, n)
        z = .60 + .20 * np.sin(5.2 * x - 7 * t)
        d_ = np.gradient(z, x)
        q = .012 * np.sqrt(1 + d_ ** 2)
        A.put(IK, np.column_stack([np.repeat(x, 2), np.full(2 * n, 2.19), np.column_stack([z - q, z + q]).ravel()]))
        bu(T, t, lt, b, X_ + .35, 1.35, .9, z=.04 * abs(math.sin(9 * lt)), look=(.4, .1), wide=lerp(.8, -.4, u), brow=lerp(.4, -1, u), tilt=lerp(0, .22, u), arms=(1.3, 1.3), blink=9)
        cam((X_ + lerp(-.9, .5, u), -1.7, lerp(1.25, 1.45, u)), (X_, 2.0, 1.15), 20, roll=.05 * math.sin(3 * u))
        return {}
    return anim


def s_sing(S, T):
    """I am tired after a single song! He stands on a box with a wooden spoon as a microphone, arms spread, then folds up like a deck chair."""
    f = cellar(1.)
    b = G.burghi()
    K.prim("cube", "bx", O.WOOD(1), None, loc=(0, .8, .14), scale=(.42, .36, .14), size=2, bevel=.02)
    SP = K.empty("spn", (0, 0, 0))
    K.tube("sp", [(0, 0, -.22), (0, 0, .10)], .015, O.WOOD(0), SP)
    K.prim("uv_sphere", "sp", O.WOOD(0), SP, loc=(0, 0, .15), scale=(.045, .020, .065), segments=30, ring_count=20)
    K.light("SPOT", (0, -1.0, 3.6), 260, (1, .80, .46), .1, (0, .8, .9), angle=34)

    def anim(t, lt, u):
        f(t, .5)
        k = ease(seg(u, .62, .80))
        bu(T, t, lt, b, .0, .8, lerp(.12, -.1, u), z=.28 - .10 * k, look=(0, lerp(.7, -.7, k)), wide=lerp(.0, -.6, k), brow=lerp(1, -1, k), tilt=lerp(.14 * math.sin(4 * lt), .30, k), nod=lerp(-.18, .30, k), arms=(lerp(1.9, .5, k), lerp(1.75, .6, k)), blink=9)
        bpy.context.view_layer.update()
        SP.location, SP.rotation_euler = O.claw(1) + Vector((-.03, -.03, .10 - .1 * k)), (.35, -.5 + 1.4 * k, 0)
        cam((lerp(-.70, -.10, u), lerp(-1.65, -1.35, u), lerp(.85, 1.05, u)), (0, .8, lerp(1.18, 1.05, u)), 20, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_note(S, T):
    """And the scholars wrote in the book: something shakes, and we do not know what it is. A great open book; the ink wave runs over both pages by itself and ends in a question mark."""
    A.air("night26", 1., (0, 0, 1))
    K.prim("cube", "dk", O.WOOD(1), None, loc=(0, .3, -.05), scale=(1.6, 1.0, .05), size=2, bevel=.02)
    n, m = 60, 16
    for s in (-1, 1):
        K.mesh("pg", [(s * (.02 + .78 * i / (n - 1)), -.42 + 1.0 * j / (m - 1), .05 + .075 * math.sin(PI * min(1, .12 + .9 * i / (n - 1))) ** .8) for j in range(m) for i in range(n)], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], G.PAPR(), None)
    K.prim("cube", "pg", G.RUST(), None, loc=(0, .08, .015), scale=(.84, .54, .012), size=2, bevel=.01)
    H_z = lambda x: .056 + .075 * math.sin(PI * min(1, .12 + .9 * max(0, abs(x) - .02) / .78)) ** .8
    N_ = 320
    L_ = []
    for i in range(N_):
        f = i / (N_ - 1)
        x = lerp(-.74, .34, f)
        L_.append((x, .10 + .13 * math.sin(2 * PI * 9 * f), H_z(x)))
    q = [(.56 - .11 * math.cos(a), .19 + .11 * math.sin(a)) for a in np.linspace(PI * 1.0, -PI * .45, 40)] + [(.56, .05), (.56, -.02)]
    q = [(1.12 - x, y) for x, y in q]                                  # Arabic question mark: open to the other side
    L2 = [(x, y, H_z(x)) for x, y in q]
    A_ = K.mesh("ikw", [(0, 0, 0)] * (2 * N_), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N_ - 1)], G.INK(), None)
    P = np.array(L_)
    d = np.gradient(P, axis=0)
    nn = np.column_stack([-d[:, 1], d[:, 0]]) / np.linalg.norm(d[:, :2], axis=1)[:, None]
    QM = K.tube("ikq", L2, .013, G.INK(), None)
    DT = K.prim("uv_sphere", "ikq", G.INK(), None, loc=(.56, -.10, H_z(.56)), scale=(.020, .020, .008), segments=24, ring_count=12)
    PEN = K.empty("pen", (0, 0, 0))
    K.tube("pn", [(0, 0, 0), (.0, 0, .10), (.0, 0, .62)], .020, O.BRASS(), PEN, [.12, 1, .8])
    O.key(1.1, (0, .1, 0))
    K.light("POINT", (-.75, .75, .55), 12, (1, .66, .30), .05)

    def anim(t, lt, u):
        k = ease(seg(u, .04, .72))
        j = max(2, int(N_ * k))
        w_ = np.where(np.arange(N_) < j, .006, 0)[:, None]
        V_ = np.empty((2 * N_, 3))
        Q = P.copy()
        Q[j:] = P[j - 1]
        V_[0::2, :2], V_[1::2, :2] = Q[:, :2] - w_ * nn, Q[:, :2] + w_ * nn
        V_[:, 2] = np.repeat(Q[:, 2] + .003, 2)
        A.put(A_, V_)
        q2 = seg(u, .76, .88)
        QM.hide_render, DT.hide_render = q2 < .5, q2 < .95
        p = Vector(Q[min(j, N_ - 1)]) if q2 <= 0 else Vector(L2[min(len(L2) - 1, int(q2 * (len(L2) - 1)))]) if q2 < .95 else Vector((.62, -.16, .18))
        PEN.location, PEN.rotation_euler = p + Vector((0, 0, .01)), (.55, .35, 0)
        cam((lerp(-.65, .35, u), lerp(-1.05, -.80, u), lerp(1.00, .95, u)), (lerp(-.30, .20, u), .08, .06), 23, roll=lerp(-.10, .05, u))
        return {}
    return anim
