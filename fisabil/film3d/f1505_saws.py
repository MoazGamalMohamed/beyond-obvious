"""FILM 15, scene 5: the saws.

Lines: 0 B what is this sound? like a saw! | 1 Z this is the jaw of an ant; it shakes like an electric saw | 2 Z and there is zinc metal in it, so that it stays sharp | 3 B teeth of metal! we are relatives! | 4 B and what happens when she grows old? | 5 Z her jaw becomes weak, and she needs three times as long |
6 B this is sad! do they throw her out? | 7 Z no; she leaves the saw to her sisters and becomes a carrier | 8 B I like this company! | 9 Z but tell me: where does all this leaf go? | 10 B we shall walk behind them, and we shall know!
"""
import math
import random

try:
    import ants as A
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Science 1995"), (2, 7, "University of Oregon 2010")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sound)), dict(t0=w(1) - .3, f=live(s_jaw)), dict(t0=w(2) - .3, f=live(s_zinc)), dict(t0=w(3) - .3, f=live(s_kin)), dict(t0=w(4) - .3, f=live(s_old)), dict(t0=w(5) - .3, f=live(s_slow)), dict(t0=w(6) - .3, f=live(s_sad)),
            dict(t0=w(7) - .3, f=live(s_gives)), dict(t0=w(8) - .3, f=live(s_company)), dict(t0=w(9) - .3, f=live(s_where)), dict(t0=w(10) - .3, f=live(s_follow))]


BITE = [(3.4, -2.9, 1.15), (5.0, -2.8, 1.0), (4.2, 2.7, 1.2), (6.3, 2.3, .9)]


def crown(k=1., bite=BITE, seed=1, far=14):
    """High in the crown of a tree: one leaf as big as a square under our feet, others hang behind it, big soft fruits of light between them. Returns z(x, y)."""
    L.sky("day", 60, k)
    o, z = A.bigleaf(10., 3.3, 1, bite)
    q = random.Random(seed)
    ref = []
    for k_ in range(3):
        E = K.empty("lfb", (0, 0, -70))
        A.bigleaf(9., 2.8, (0, 2, 3)[k_], (), 50, 24, .5, E)
        ref.append(E)
    for i in range(far):
        E = L.copy(ref[i % 3], (q.uniform(-12, 12), q.uniform(6, 22), q.uniform(-6, 9)), q.uniform(.7, 1.3))
        E.rotation_euler = (q.uniform(-.7, .7), q.uniform(-.6, .8), q.uniform(0, 6.3))
    tw = R.mat("twg", (.30, .16, .06), .9, bump=.9, bscale=12)
    K.tube("twg", [(-9, 1, -1.8), (-3.5, .2, -.6), (-.5, 0, .02)], .30, tw, None, [1.5, 1.0, .5])
    K.tube("twg", [(-12, 9, -3), (0, 12, 1), (13, 10, 4)], .8, tw, None, [1.5, 1.0, .6])
    fr = R.mat("frt", (.72, .30, .02), .35, coat=.6, sss=.3, bump=.1)
    for i in range(7):
        K.prim("uv_sphere", "frt", fr, None, loc=(q.uniform(-9, 9), q.uniform(8, 13), q.uniform(-1, 6)), radius=q.uniform(.5, .9), segments=40, ring_count=26)
    return z


def dustf(n=80, seed=1, col=(.30, .70, .06)):
    """Green sawdust that flies out of a cut. set(t, c, k)"""
    D = W.Dots(n, col, .15, "swd")
    q = np.random.default_rng(seed)
    p, v = q.uniform(0, 1, n), q.normal(0, 1, (n, 3)) * (.6, .4, .3) + (-.5, -.3, .9)

    def f(t, c, k=1.):
        g = (p + t * 1.6) % 1
        D.set(np.array(c) + v * g[:, None] * .9 - np.array((0, 0, 1.6)) * (g ** 2)[:, None], .030 * k * (1 - g) + 1e-5)
    return f


def warm(x=-1.4, k=1., c=(0, 0, 1.)):
    K.light("AREA", (c[0] + x, c[1] - 2.4, c[2] + 1.1), 70 * k, (1, .82, .50), .8, c).visible_glossy = False


def s_sound(S, T):
    """What is this sound? Like a saw! On a leaf as big as a square high in the crown; everything trembles; Burghi bounces like a coin on a drum, his spoons ring."""
    z_ = crown(1.1)
    b = A.burghi()
    b.location = (4, 0, 0)
    warm(c=(4, 0, 1.2))
    AN = [A.Ant(.85)]
    AN += [A.clone(AN[0]) for _ in range(2)]

    def anim(t, lt, u):
        j = .035 * abs(math.sin(lt * 38))
        bu(T, t, lt, b, 4.0, -.3, .15 + .5 * math.sin(lt * 1.5), z=z_(4., -.3) + .04 + j, look=(.7 * math.sin(lt * 2.4), -.5), wide=.9, brow=-.4, nod=.1, shake=1., arms=(2.0 + .1 * math.sin(lt * 37), 2.0 + .1 * math.sin(lt * 41)), blink=lt - 1.2)
        A.jiggle(t * 3, 1.5)
        for i, a in enumerate(AN):
            x, y, r = ((2.3, -1.5, -.9), (5.6, 1.6, 1.0), (6.6, -.9, -.7))[i]
            a.put(x, y, z_(x, y) + .04, r)
            a.set(t, 0, pitch=.25, jaw=.5 + .5 * math.sin(t * 50), roll=.04 * math.sin(t * 45), blink=lt - i * .7)
        cam((lerp(2.4, 5.2, ease(u)), lerp(-5.2, -4.3, u), lerp(3.3, 2.0, ease(u))), (4.1, .2, lerp(.9, 1.35, u)), 27, roll=lerp(-.08, .06, u) + .004 * math.sin(lt * 40))
        return {}
    return anim


def s_jaw(S, T):
    """This is the jaw of an ant; it shakes like an electric saw. Close by: the toothed jaw runs through the green, lines of vibration run over the leaf, green dust flies."""
    z_ = crown(1.1, BITE + [(1.9, -2.2, .75)])
    a = A.Ant(1.5)
    f = dustf(110)
    warm(1.4, .8, (3, -1.6, 1))
    M_ = []
    for i in range(5):
        M_.append(K.prim("torus", "vib", K.pbr("vib%d" % i, (.9, .8, .3), .5, emit=(1, .80, .15), es=.5, alpha=.5), None, loc=(0, 0, 0), major_radius=1, minor_radius=.012, major_segments=80))

    def anim(t, lt, u):
        x, y = lerp(2.0, 2.55, u), -1.35
        a.put(x - .1, y + .55, z_(x, y) + .06, -1.05)
        s = math.sin(t * 55)
        a.set(t, 0, pitch=.42, yaw=-.15, jaw=.30 + .30 * s, roll=.03 * s, wide=.1, brow=.6, feel=.6, blink=lt - 1.6)
        bpy.context.view_layer.update()
        p = a.H.matrix_world @ Vector((.36, 0, -.06))
        f(t, p)
        for i, o in enumerate(M_):
            g = (lt * 1.3 + i / 5) % 1
            o.location = (p.x, p.y, z_(p.x, p.y) + .06)
            o.scale = (.2 + 1.7 * g, .2 + 1.7 * g, 1)
            o.active_material.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .55 * (1 - g) ** 2
        cam((p.x + lerp(1.4, -.7, ease(u)), p.y + lerp(-1.9, -1.6, u), p.z + lerp(.75, .55, u)), (p.x - .05, p.y + .15, p.z + .12), 30, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_zinc(S, T):
    """And there is zinc metal in it, so that it stays sharp. One jaw as big as a gate before a green dawn; the teeth shine up like metal one after the other, a light runs along the edge."""
    K.world((.02, .04, .025), 1)
    H_.gradient((0, 30, -10), (120, 60), [(0, (.02, .06, .03)), (.45, (.05, .20, .10)), (1, (.02, .12, .10))], 1.)
    m = K.pbr("jw", (.22, .060, .014), .28, coat=.9, bump=.3, bscale=6, col2=(.12, .03, .01), cscale=2)
    E = K.empty("jaw", (0, 0, 1))
    n, k_ = 80, 24
    P = lambda f: Vector((-1.9 + 3.6 * f, 0, .55 * math.sin(PI * f) - .75 * f ** 2.2))
    v = []
    for j in range(n):
        f = j / (n - 1)
        c, r = P(f), .62 * (1 - f) ** .55 + .06
        for i in range(k_):
            a = 2 * PI * i / k_
            v.append((c.x + .1 * r * math.sin(a), .42 * r * math.cos(a), c.z + r * .72 * math.sin(a)))
    K.mesh("jw", v, [(j * k_ + i, j * k_ + (i + 1) % k_, (j + 1) * k_ + (i + 1) % k_, (j + 1) * k_ + i) for j in range(n - 1) for i in range(k_)], m, E)
    TH = []
    for i in range(8):
        f = .24 + .098 * i
        c, r = P(f), .62 * (1 - f) ** .55 + .06
        mt = K.pbr("tth%d" % i, (.30, .10, .03), .3, 0., coat=.6, emit=(1, .82, .45), es=0.)
        o = K.prim("cone", "tth", mt, E, loc=(c.x, 0, c.z - .72 * r - .07), rot=(PI, .25, 0), scale=(1, .55, 1), radius1=.150 - .008 * i, radius2=.004, depth=.36 - .012 * i, vertices=40)
        TH.append(mt.node_tree.nodes["Principled BSDF"].inputs)
    l = K.light("AREA", (0, -2.2, 2.6), 170, (1, .86, .55), .7, (0, 0, 1))
    K.light("AREA", (2.4, 1.6, 1.8), 150, (.4, 1, .6), .8, (0, 0, 1)).visible_glossy = False
    n = 90
    D = W.Dots(n, (1, .84, .45), 2., "znk")
    q = np.random.default_rng(1)
    X, ph = q.uniform((-2, -.5, -.2), (2.2, .3, 2.2), (n, 3)), q.uniform(0, 6.3, n)

    def anim(t, lt, u):
        for i, I in enumerate(TH):
            k = seg(u, .15 + .06 * i, .25 + .06 * i)
            I["Metallic"].default_value = k
            I["Base Color"].default_value = tuple(lerp(a, b, k) for a, b in zip((.30, .10, .03, 1), (.80, .74, .58, 1)))
            I["Roughness"].default_value = lerp(.35, .14, k)
            I["Emission Strength"].default_value = .9 * math.sin(PI * seg(u, .15 + .06 * i, .32 + .06 * i))
        l.location.x = lerp(-2.4, 2.6, u)
        E.rotation_euler = (.12 * math.sin(lt), .06 * math.sin(lt * 1.3), lerp(.35, -.35, u))
        w = seg(u, .1, .7)
        D.set(np.stack([X[:, 0], X[:, 1] - .3, X[:, 2] + .1 * np.sin(ph + lt)], 1), .010 * (.5 + .5 * np.sin(ph * 3 + lt * 5)) * (X[:, 0] < -2 + 4.4 * w) + 1e-5)
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-3.2, -2.7, u), lerp(.55, .95, u)), (lerp(-.35, .15, u), 0, .95), 32, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_kin(S, T):
    """Teeth of metal! We are relatives! He throws his arms round the astonished ant's head, forehead to forehead, and knocks with a claw on his own chest: clang."""
    z_ = crown(1.1, seed=2)
    b = A.burghi()
    a = A.Ant(1.15)
    warm(c=(4, 0, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .32))
        zz = z_(4, -.2)
        bu(T, t, lt, b, lerp(3.0, 3.55, k), -.2, lerp(.6, 1.15, k), z=zz + .05 + .06 * abs(math.sin(lt * 9)) * seg(u, .4, .5), look=(.7, 0), wide=.6, brow=.9, tilt=-.10 * k, arms=(lerp(1.2, 1.9, k), lerp(1.2, 2.0, k)), blink=lt - 1.4)
        A.jiggle(t, 1.4)
        a.put(4.85, .05, zz + .05, PI + .30)
        a.set(t, 0, yaw=.25 * math.sin(lt * 9) * seg(u, .35, .45), wide=.9 * k, brow=-.3, jaw=.3 * k, look=(-.4, .1), feel=2, blink=lt - 2.1)
        cam((lerp(5.4, 3.7, ease(u)), lerp(-3.3, -2.9, u), zz + lerp(1.1, 1.4, u)), (4.0, 0, zz + 1.08), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_old(S, T):
    """And what happens when she grows old? An old ant, one feeler bent, trembling, tries a cut and only squeaks; Burghi watches with folded claws."""
    z_ = crown(1.05, seed=3)
    b = A.burghi()
    a = A.Ant(1.1, "old")
    warm(1.4, c=(4, 0, 1.2))

    def anim(t, lt, u):
        zz = z_(4, -.2)
        a.put(3.55 + .012 * math.sin(lt * 23), -.35, zz + .05, -.75)
        a.set(t * .6, 0, pitch=.22 + .03 * math.sin(lt * 21), yaw=.3 * math.sin(lt * 1.2), jaw=.25 + .15 * math.sin(lt * 4), lid=.42, brow=-.7, feel=.5, blink=lt - 1.3)
        bu(T, t, lt, b, 5.0, .25, -.55, z=z_(5, .25) + .04, look=(-.6, -.2), wide=.6, brow=-.8, tilt=-.12, arms=(1.4, 1.4), blink=lt - 1.8)
        A.jiggle(t, .5)
        cam((lerp(5.0, 3.7, ease(u)), lerp(-3.1, -2.8, u), zz + lerp(1.4, 1.1, u)), (4.15, 0, zz + lerp(.9, .95, u)), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_slow(S, T):
    """Her jaw becomes weak, and she needs three times as long. Three young ants and the old one start together at four lines; three pieces fall, she is only at the first third; she wipes her brow."""
    z_ = lambda x, y: .06 * math.sin(x * 1.1)
    L.sky("day", 60, 1.1)
    K.mesh("flr", [(lerp(-7, 7, i / 60), lerp(-4, 9, j / 40), z_(lerp(-7, 7, i / 60), 0)) for j in range(41) for i in range(61)], [(j * 61 + i, j * 61 + i + 1, (j + 1) * 61 + i + 1, (j + 1) * 61 + i) for j in range(40) for i in range(60)], A.leafmat(0))
    vn = R.mat("a_vn", (.34, .50, .10), .5, coat=.3)
    for i in range(5):
        x = -3.6 + 1.8 * i
        K.tube("vn", [(x, -4, z_(x, 0) + .02), (x, 9, z_(x, 0) + .02)], .06, vn)
    y0 = K.pbr("prg", (.95, .62, .06), .4, emit=(1, .55, .03), es=.7)
    TR = [K.prim("cube", "prg", y0, None, scale=(.045, 1, .012), size=2) for _ in range(4)]
    AN = [A.Ant(.8) for _ in range(1)]
    AN += [A.clone(AN[0]), A.clone(AN[0]), A.Ant(.8, "old")]
    PC = [A.piece(None, .75, 30 + i, 1) for i in range(3)]
    ff = [dustf(40, i) for i in range(4)]
    warm(c=(0, 0, .8), k=1.4)

    def anim(t, lt, u):
        for i, a in enumerate(AN):
            x = -2.7 + 1.8 * i
            old = i == 3
            k = seg(u, .08, .55) if not old else seg(u, .08, .55 + .94) 
            y = lerp(3.0, -1.0, k)
            done = k >= 1
            zz = z_(x, 0) + .02
            a.put(x, y + .35, zz, -PI / 2)
            wipe = old and u > .72
            a.set(t * (.5 if old else 1) + i * .1, .5 if not done and not wipe else 0, pitch=-.2 if done or wipe else .30, jaw=.3 + .3 * math.sin(t * (50 if not old else 9)) * (not done), lid=.4 if old else 0, brow=-.7 if old else .5, wide=.0, blink=lt - .8 * i, look=((.5 if done else 0), 0))
            TR[i].location, TR[i].scale = (x, (3.0 + y) / 2, zz + .02), (.055, max(.002, (3.0 - y) / 2), .012)
            ff[i](t, (x, y - .2, zz + .1), 0 if done or wipe else (.3 if old else 1))
            if not old:
                PC[i].location, PC[i].rotation_euler = (x + .1, y + .1, zz + .15 + (.75 * ease(seg(u, .57, .66)) if done else -5)), (0, 0, .1)
        cam((lerp(-1.6, 1.7, ease(u)), lerp(-4.6, -3.9, u), lerp(2.6, 1.9, u)), (lerp(-.2, .9, ease(u)), .4, lerp(.2, .55, u)), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_sad(S, T):
    """This is sad! Do they throw her out? He sniffles, a drop of oil runs down; he puts his arm round her."""
    z_ = crown(1.05, seed=4)
    b = A.burghi()
    a = A.Ant(1.05, "old")
    dr = K.prim("uv_sphere", "tea", R.mat("oil", (.012, .012, .008), .05, coat=1.), bpy.data.objects["b_head"], radius=.022, segments=24, ring_count=16)
    warm(c=(4, 0, 1.2))

    def anim(t, lt, u):
        zz = z_(4, -.2)
        bu(T, t, lt, b, 3.55, -.15, .30, z=zz + .04, look=(.3, .3), wide=.9, brow=-1., nod=.04 + .02 * math.sin(lt * 13), arms=(1.2, lerp(1.0, 1.7, ease(seg(u, .4, .6)))), blink=lt - 1.1)
        A.jiggle(t, .5)
        f = seg(u, .25, .8)
        dr.location, dr.scale = (-.16, -.292 + .02 * f, lerp(.17, .02, f)), (1, .8, 1.4)
        a.put(4.85, .15, zz + .05, PI + .75)
        a.set(t * .6, 0, yaw=.25, pitch=.05, lid=.35, brow=-.6, feel=.5, blink=lt - 1.9)
        cam((lerp(3.0, 4.6, ease(u)), lerp(-2.7, -2.3, u), zz + lerp(1.05, 1.25, u)), (4.0, 0, zz + 1.08), 31, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_gives(S, T):
    """No; she leaves the saw to her sisters and becomes a carrier. A young one cuts the last edge, the old one takes the sail; she straightens up, and walks off proudly under a leaf bigger than herself."""
    z_ = crown(1.1, seed=5)
    a, c = A.Ant(1.05, "old"), A.Ant(1.)
    E = A.piece(None, 1.25, 33, 1)
    warm(c=(4, 0, 1.2))

    def anim(t, lt, u):
        g = ease(seg(u, .22, .40))
        x = lerp(4.0, 6.0, seg(u, .48, 1.))
        a.put(x, -.35, z_(x, -.35) + .05, -.12)
        w = seg(u, .48, .54)
        a.set(t, .8 * w, pitch=lerp(.1, -.22, g), jaw=.12, lid=lerp(.42, .10, g), brow=lerp(-.6, .5, g), yaw=lerp(.4, -.3, g), feel=.8, blink=lt - 1.5)
        bpy.context.view_layer.update()
        q = a.H.matrix_world @ Vector((.30, 0, -.02))
        E.location = Vector((2.9, .25, z_(2.9, .2) + .5)).lerp(q, g)
        E.rotation_euler = (0, lerp(.2, -.25, g) + .05 * math.sin(lt * 7) * w, .30)
        c.put(2.0, .35, z_(2., .35) + .05, -.15)
        c.set(t, 0, pitch=.05 + .15 * math.sin(lt * 5) * seg(u, .5, .55), jaw=.4 * (1 - g), wide=.3, blink=lt - 2.2)
        cam((lerp(3.0, 5.0, ease(u)), lerp(-4.0, -3.5, u), lerp(2.0, 1.5, u)), (lerp(3.4, 5.1, ease(u)), 0, 1.1), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_company(S, T):
    """I like this company! He pins himself a badge of leaf on the cardboard, stands in the row of the ants and marches on the spot."""
    z_ = crown(1.1, seed=6)
    b = A.burghi()
    a0 = A.Ant(.9)
    AN = [a0, A.clone(a0), A.clone(a0)]
    bg = K.empty("bdg", (.12, -.285, .30), bpy.data.objects["b_body"])
    G.leaf(bg, .11, col=(.20, .55, .05))
    warm(c=(4, 0, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        bg.scale = (max(1e-3, seg(u, .12, .2)),) * 3
        bu(T, t, lt, b, 4.0, -.35, .1, z=z_(4, -.3) + .04 + .06 * abs(s), look=(.1, .3), wide=.4, brow=.9, tilt=.06 * s, nod=-.10, arms=(1.6 + .6 * s, 1.6 - .6 * s), blink=lt - 1.6)
        A.jiggle(t, 1.2, .8)
        for i, a in enumerate(AN):
            x = (2.4, 5.5, 6.9)[i]
            a.put(x, .3, z_(x, .3) + .05, -PI / 2 + .1)
            a.set(t, .9, pitch=-.1, blink=lt - .6 * i, wide=.2)
        cam((lerp(5.6, 3.6, ease(u)), lerp(-4.2, -3.5, u), lerp(1.0, 1.7, u)), (4.1, 0, 1.15), 29, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """But tell me: where does all this leaf go? Ziad at the rim of the leaf; far below them the highway like a green thread that runs through the towers and ends in a black point."""
    L.sky("day", 60, 1.1)
    o, z_ = A.bigleaf(6., 1.25, 1, [(4.9, -.9, .6)])
    z = A.ziad((2.2, -.2, z_(2.2, -.2) + .06), -.5)
    g = K.pbr("fgr", (.16, .085, .03), .95, bump=.6, bscale=.6, col2=(.10, .17, .03), cscale=.12)
    K.prim("plane", "fgr", g, None, loc=(0, 80, -16), scale=(300, 150, 1), size=1)
    q = random.Random(2)
    gc = R.mat("fgc", (.06, .26, .03), .7, sss=.1)
    pth = lambda s: Vector((4 + 9 * math.sin(s * 5.2) * (1 - .3 * s), 14 + 46 * s, -15.9))
    c0 = K.prim("cone", "fgc", gc, None, loc=(0, 26, -40), radius1=.6, radius2=.04, depth=5, vertices=6)
    for i in range(1100):
        x, y = q.uniform(-55, 62), q.uniform(12, 100)
        s = (y - 14) / 46
        if 0 < s < 1 and abs(x - pth(s).x) < 2.6 or math.hypot(x - pth(1).x, y - pth(1).y) < 5:
            continue
        o = c0.copy()
        bpy.context.scene.collection.objects.link(o)
        o.location, o.rotation_euler, o.scale = (x, y, -13.8), (q.uniform(-.2, .2), q.uniform(-.2, .2), 0), (1, 1, q.uniform(.6, 1.4))
    K.tube("rdd", [tuple(pth(s)) for s in np.linspace(0, 1, 60)], 1.5, R.mat("rdd", (.40, .24, .09), .9), None).scale.z = 1
    K.prim("cylinder", "hle", Q.BLACK(), None, loc=tuple(pth(1) + Vector((0, 0, 1.6))), radius=2.0, depth=.1, vertices=50)
    K.prim("torus", "hle", R.mat("rdd", (.40, .24, .09), .9), None, loc=tuple(pth(1) + Vector((0, 0, 1.0))), major_radius=2.9, minor_radius=1.2, major_segments=50)
    D = W.Dots(420, (.10, .55, .04), .25, "grn")
    qq = np.random.default_rng(1)
    p, off = qq.uniform(0, 1, 420), qq.uniform(-.9, .9, 420)
    warm(1.4, 1., (2.2, 0, 1.4))

    def anim(t, lt, u):
        s = (p + lt * .012) % 1
        D.set(np.array([tuple(pth(a) + Vector((o_, 0, 1.7))) for a, o_ in zip(s, off)]), .30)
        zi(T, t, z, (.30, -.42, 1.10, -1.2, .3), (-.24, -.45, 1.25, -1.35, .3), ease(seg(u, .1, .3)), brows=.6, yaw=lerp(.35, -.05, seg(u, .3, .5)), pitch=.12, blink=lt - 1.2)
        cam((lerp(.6, 1.7, ease(u)), lerp(-3.3, -2.9, u), lerp(2.5, 3.4, ease(u))), (lerp(2.4, 2.9, u), 6, lerp(-1.6, -3.4, ease(u))), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_follow(S, T):
    """We shall walk behind them, and we shall know! He puts a sail on his own shoulder, winks, and slips into the green line; only his wheel shows below."""
    M = A.Meadow("day", 1.05, clear=2.3, seed=31)
    b = A.burghi()
    E = A.piece(None, 1.15, 12, 0)
    a0 = A.Ant(1.)
    AN = [a0] + [A.clone(a0) for _ in range(4)]
    PP = [A.hold(a, A.piece(None, 1.1, 40 + i), .2, .3) for i, a in enumerate(AN)]

    def anim(t, lt, u):
        M.set(t)
        for i, a in enumerate(AN):
            x = 4.6 - 2.15 * i - .85 * lt + (.0 if i < 2 else -.2)
            a.put(x, .75 + .1 * math.sin(i * 2), 0, PI)
            a.set(t + .2 * i, .9, pitch=-.12, jaw=.12, blink=lt - .4 * i)
        k = ease(seg(u, .42, .62))
        x, y = lerp(.0, -.85, seg(u, .5, 1.)), lerp(-.55, .55, k)
        bu(T, t, lt, b, x, y, lerp(.1, -1.35, k), z=.04 * abs(math.sin(lt * 9)) * k, look=(.2, 0), wide=.4, brow=.9, arms=(1.2, 2.4), blink=lt - .32 * lt / max(u, .01))
        A.jiggle(t, 1.3, k)
        G.hold(b, E, 1, (-.15, .0, -.28), (0, -.25, .15))
        cam((lerp(1.0, -.8, ease(u)), lerp(-3.5, -4.0, u), lerp(1.3, .95, u)), (lerp(.0, -.4, u), 0, lerp(1.15, .95, u)), 28, roll=lerp(.05, -.06, u))
        return {}
    return anim
