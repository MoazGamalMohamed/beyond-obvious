"""FILM 9, scene 8: Karen has vanished. A true story told as a night mystery; a hundred stones look back.

Lines: 0 B breaking news, Karen has vanished! | 1 Z it really happened, years later she wasn't in her place | 2 B a stone as heavy as a horse! who steals that? | 3 Z nobody carries her in two hands | 4 B Karen! Karen! don't be afraid! | (a hundred stones look back) | 5 Z in 96 a scientist found her | 6 B was she hiding?! | 7 Z perhaps she walked, when nobody looked | 8 B so she waits for us to look away! | 9 Z no, but there is a time when nobody comes | 10 B when? | 11 Z in winter
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from f905_devil import hatted
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_flashes",)
SOURCES = [(1, 1, "Wikipedia: Sailing stones"), (6, 6, "Wikipedia: Sailing stones")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_news)), dict(t0=w(1) - .3, f=live(s_hollow)), dict(t0=w(2) - .3, f=live(s_thief)), dict(t0=w(3) - .3, f=live(s_ants)), dict(t0=w(4) - .3, f=live(s_call)), dict(t0=T.we(4) + .15, f=live(s_hundred)),
            dict(t0=w(5) - .3, f=live(s_found)), dict(t0=w(6) - .3, f=live(s_bush)), dict(t0=w(7) - .3, f=live(s_flashes)), dict(t0=w(8) - .3, f=live(s_mirror)), dict(t0=w(9) - .3, f=live(s_gate)), dict(t0=w(10) - .3, f=live(s_when)), dict(t0=w(11) - .3, f=live(s_winter))]


def karen(s=.80, name="kar"):
    return R.stone(s, seed=5, name=name, col=(.25, .17, .13))


def lantern(par=None, loc=(0, 0, 0), k=1.):
    """A brass storm lantern, .30 high, hangs from its ring. Returns its root."""
    E = K.empty("ln", loc, par)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "ln", go, E, loc=(0, 0, -.27), radius=.075, depth=.05, vertices=36, bevel=.01)
    K.prim("cone", "ln", go, E, loc=(0, 0, -.055), radius1=.078, radius2=.02, depth=.06, vertices=36)
    K.prim("uv_sphere", "ln", K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.15), E, loc=(0, 0, -.165), scale=(.070, .070, .085), segments=30, ring_count=20)
    K.prim("uv_sphere", "ln", K.pbr("lnf", (1, .8, .4), .5, emit=(1, .60, .18), es=9.), E, loc=(0, 0, -.18), scale=(.022, .022, .045), segments=16, ring_count=12)
    K.prim("torus", "ln", go, E, loc=(0, 0, .01), rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.006, major_segments=30)
    K.light("POINT", (0, 0, -.18), 32 * k, (1, .62, .24), .05, parent=E)
    return E


def paper(par, s=1., back=False):
    """A newspaper page: a headline, a picture of a stone, columns. Upright, faces -y; back: printed on both sides."""
    E = K.empty("np", (0, 0, 0), par)
    E.scale = (s,) * 3
    if back:
        paper(E).rotation_euler.z = PI
    pp, ik = K.pbr("nwp", (.95, .78, .52), .8), K.pbr("ink", (.05, .02, .01), .6)
    K.prim("cube", "np", pp, E, scale=(.30, .004, .40), size=2)
    K.prim("cube", "np", K.pbr("bbd", R.RED, .5), E, loc=(0, -.005, .335), scale=(.28, .003, .045), size=2)
    K.prim("cube", "np", K.pbr("nwg", (.40, .28, .16), .8), E, loc=(0, -.005, .05), scale=(.25, .003, .17), size=2)
    P = [(-.19, -.07), (-.21, .03), (-.12, .13), (.03, .15), (.17, .09), (.21, -.02), (.18, -.08)]
    K.mesh("np", [(x, -.011, .05 + z_) for x, z_ in P], [tuple(range(7))], K.pbr("nwk", (.12, .07, .04), .8), E, smooth=False)
    for i in range(5):
        for x in (-.135, .135):
            K.prim("cube", "np", ik, E, loc=(x - .02 * (i == 4), -.005, -.17 - .04 * i), scale=(.115 - .02 * (i == 4), .003, .007), size=2)
    return E


def s_news(S, T):
    """Breaking news: Karen has vanished! He stands on a pile of newspapers with a paper boy's bag; the sheets fly past the camera like gulls."""
    R.lake("dusk", seed=100)
    q = random.Random(5)
    for i in range(9):
        K.prim("cube", "pl", K.pbr("nwp%d" % (i % 2), ((.95, .78, .52), (.80, .62, .38))[i % 2], .8), None, loc=(q.uniform(-.03, .03), .25 + q.uniform(-.03, .03), .035 + .065 * i), rot=(0, 0, q.uniform(-.12, .12)), scale=(.42, .32, .030), size=2, bevel=.008)
    for z_ in (.2, .45):
        K.tube("pl", [(-.44, -.09, z_), (0, -.10, z_), (.44, -.09, z_)], .008, K.pbr("dwd", (.42, .17, .05), .45, coat=.4))
    b = R.burghi()
    P0 = paper(None, s=.85)
    F = [(paper(None, q.uniform(.7, 1.), True), q.uniform(-2.6, 2.6), q.uniform(-1.4, 2.8), q.uniform(.8, 2.4), q.random(), q.uniform(2, 5), q.uniform(-1, 1)) for _ in range(9)]

    def anim(t, lt, u):
        place(b, 0, .25, .60 + .03 * abs(math.sin(lt * 10)), .12 * math.sin(lt * 5))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 3), .1), wide=1., brow=.8, yaw=.35 * math.sin(lt * 4), arms=(2.6 + .22 * math.sin(lt * 11), 1.1), blink=lt - 1.2)
        bpy.context.view_layer.update()
        P0.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((.0, -.05, .26))
        P0.rotation_euler = (0, .14 * math.sin(lt * 11), .1)
        for E, x, y, z_, p, r, d in F:
            s = (p + lt * .33) % 1
            E.location = (x + 6.5 * (s - .5), y, z_ + .5 * math.sin(s * 7 + p * 6))
            E.rotation_euler = (r * lt + p * 6, 1.1 * math.sin(lt * 2 + p * 6), d + lt * d)
        cam((lerp(1.3, -.5, ease(u)), lerp(-2.9, -3.7, u), lerp(.8, 1.35, u)), (lerp(.0, -.05, u), .2, lerp(1.45, 1.38, u)), 25, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_hollow(S, T):
    """This really happened. Years later she was no longer in her place. A hollow as big as a bath, a ring of ropes, and Ziad's lantern that goes slowly round it."""
    R.lake("night", seed=101, key=.55)
    g = K.pbr("hol", (.10, .045, .02), .95, bump=.5, bscale=14)
    n = 60
    ang = np.linspace(0, 2 * PI, n, endpoint=False)
    rad = lambda a: 1 + .12 * math.sin(2 * a + 1) + .06 * math.sin(5 * a)
    prof = [(1.32, .002), (1.12, .10), (1.0, .11), (.90, .03), (.7, .008), (0.02, .006)]
    K.mesh("ho", [(.78 * r * rad(a) * math.cos(a), .52 * r * rad(a) * math.sin(a), z_) for r, z_ in prof for a in ang], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(5) for i in range(n)], g, None).location = (.25, .25, 0)
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    PS = [(.25 + 1.45 * math.cos(a), .35 + 1.05 * math.sin(a)) for a in (.35, 1.4, 2.5, 3.6, 5.6)]
    for x, y in PS:
        K.tube("rp", [(x, y, 0), (x, y, .66)], .026, wd)
    for (x, y), (x1, y1) in zip(PS, PS[1:]):
        K.tube("rp", [(x, y, .60), ((x + x1) / 2, (y + y1) / 2, .46), (x1, y1, .60)], .018, K.pbr("wsc", R.RED, .6))
    SG = K.empty("sg", (1.05, .95, 0))
    K.tube("sg", [(0, 0, 0), (0, 0, .9)], .028, wd, SG)
    PC = paper(SG, s=1.05)
    PC.location, PC.rotation_euler = (0, -.03, 1.05), (0, .06, -.15)
    z = R.ziad((-1.05, .15, 0), .55)
    L = lantern(k=1.5)

    def anim(t, lt, u):
        sw = .05 * math.sin(lt * 2.4)
        hands(z, HANG, ((lerp(.30, .50, ease(u)), -.50, 1.02 + .02 * math.sin(lt * 2), .0, 1.2), (-.26, -.40, 1.06, .1, .8)), 1)
        z.rotation_euler.x = .12
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((lerp(.30, .50, ease(u)), -.52, .97))
        L.location, L.rotation_euler = h, (sw, sw, 0)
        K.face(z, brows=lerp(.1, .5, u), lids=.15, jaw=T.amp(t, "Z"), yaw=.30, pitch=.32, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.9, .6, ease(u)), lerp(-3.0, -3.4, u), lerp(1.0, 1.9, ease(u))), (lerp(-.15, .10, u), .25, lerp(.72, .58, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_thief(S, T):
    """A stone as heavy as a horse! Who steals that? In his mind: a very small burglar with a mask and a very big sack; one step; the sack wins."""
    R.lake("night", seed=102, key=.8)
    E, H, AR = R.lizard((.05, .42, .34), s=1.55)
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.prim("torus", "mk", bk, H, loc=(0, -.045, .105), rot=(.15, 0, 0), scale=(1.15, 1.05, 1.3), major_radius=.078, minor_radius=.022, major_segments=40)
    K.prim("uv_sphere", "mk", bk, H, loc=(0, -.01, .125), scale=(.098, .10, .055), segments=30, ring_count=16)
    SK = K.empty("sk", (0, 0, 0))
    m = K.pbr("sck", (.62, .34, .12), .9, bump=.8, bscale=60)
    o = K.prim("uv_sphere", "sk", m, SK, segments=90, ring_count=60, radius=1)
    for v in o.data.vertices:
        c = v.co
        f = 1 + .06 * math.sin(9 * math.atan2(c.y, c.x) + 2 * c.z) * max(0, c.z) + .10 * K.fbm(c.x * 2, c.y * 2, c.z * 2, 3)
        v.co = Vector((c.x * f * (1 - .55 * max(0, c.z) ** 3), c.y * f * (1 - .55 * max(0, c.z) ** 3), max(-.62, c.z * f)))
    o.scale, o.location = (.80, .62, .72), (0, 0, .45)
    K.prim("torus", "sk", K.pbr("wsc", R.RED, .6), SK, loc=(0, 0, 1.13), scale=(1, .8, 1), major_radius=.32, minor_radius=.030, major_segments=40)
    K.prim("cone", "sk", m, SK, loc=(0, 0, 1.24), rot=(PI, 0, 0), radius1=.36, radius2=.22, depth=.16, vertices=40)
    b = R.burghi()
    D = R.Dust(26, seed=4, size=.15)
    q = random.Random(4)
    hit = 1.55

    def anim(t, lt, u):
        fall = ease(seg(lt, hit - .22, hit))
        v = max(0, lt - hit)
        x = lerp(1.15, .72, seg(lt, .1, hit - .3))
        st = abs(math.sin(lt * 7)) * (lt < hit - .3)
        E.location = (x, -.05, .02 * st)
        E.scale = (1.55 * (1 + .5 * fall), 1.55 * (1 + .3 * fall), 1.55 * (1 - .80 * fall))
        E.rotation_euler = (0, .12 * math.sin(lt * 7) * (1 - fall), -.45)
        H.rotation_euler.z = .4 * math.sin(lt * 4) * (1 - fall)
        for i, a in enumerate(AR):
            a.rotation_euler = (0, 0, 0)
        SK.location = (x + .30 * (1 - fall) + .05, .22 - .20 * fall, .70 * (1 - fall) + .06 * st + .03 * abs(math.sin(v * 18)) * math.exp(-6 * v) + .05 * fall)
        SK.rotation_euler = (0, .30 * (1 - fall) + .06 * math.sin(lt * 7) * (1 - fall), 0)
        D.move(t, (.75, -.1), (.0, -.3), math.exp(-1.6 * v) * (v > 0), 1.)
        place(b, -.95, .10, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.7, .0), wide=lerp(.5, 1., fall), brow=lerp(-.5, .9, fall), yaw=.25, tilt=.10, arms=(2.2, .7), blink=lt - .7)
        cam((lerp(-1.7, .3, ease(u)), lerp(-3.1, -3.6, u), lerp(.55, 1.1, u)), (lerp(-.05, .05, u), .1, lerp(.80, .84, u)), 25, roll=lerp(-.06, .06, u) + .03 * math.exp(-7 * v) * math.sin(lt * 60) * (v > 0))
        return {}
    return anim


def s_ants(S, T):
    """Nobody carries her in two hands. Fourteen lizards with yellow helmets under a block like ants under a sugar cube; one ear of dust, one collective sigh."""
    R.lake("noon", seed=103, sunx=-6)
    KR = karen(.78)
    q = random.Random(8)
    hm = K.pbr("hlm", (1, .60, .03), .25, coat=1.)
    L = []
    for i in range(14):
        E, H, AR = R.lizard(R.Crowd.COL[i % 5], s=q.uniform(1.0, 1.25))
        K.keep(K.prim("uv_sphere", "hm", hm, H, loc=(0, -.03, .10), scale=(.115, .135, .10), segments=30, ring_count=18), lambda c: c.z > -.1)
        K.prim("cylinder", "hm", hm, H, loc=(0, -.06, .098), radius=.135, depth=.012, vertices=36, bevel=.004)
        j = i % 7
        L.append((E, H, AR, -.62 + .30 * j + q.uniform(-.03, .03), (-.62 if i < 7 else .62) + q.uniform(-.05, .05), q.uniform(0, 6)))
    z = R.ziad((-1.75, .35, 0), .75)
    D = R.Dust(22, seed=6, size=.12)
    gv = 1.9

    def anim(t, lt, u):
        up = ease(seg(lt, .3, .9)) * (1 - seg(lt, gv, gv + .10))
        w = math.sin(lt * 26)
        KR.location = (.30 + .008 * w * up, 0, .10 * up)
        KR.rotation_euler.y = .02 * w * up
        v = max(0, lt - gv - .1)
        for E, H, AR, x, y, p in L:
            E.location = (.30 + x + .3 * x * ease(min(1, v * 3)), y * (1 + .45 * ease(min(1, v * 3))), .15 * math.sin(PI * min(1, v * 3)))
            E.rotation_euler = (lerp(-.12, 1.35 if y < 0 else -1.35, ease(min(1, v * 3))) if y < 0 else lerp(.12, -1.35, ease(min(1, v * 3))), .06 * math.sin(lt * 26 + p) * up, 0 if y < 0 else PI)
            if y < 0:
                E.rotation_euler.x = lerp(-.12, 1.35, ease(min(1, v * 3)))
            H.rotation_euler.x = -.15
            for i, a in enumerate(AR):
                a.rotation_euler = (.3, 0, 0)
        D.move(t, (.3, -.3), (0, -.5), .8 * math.exp(-1.5 * v) * (v > 0), 1.)
        hands(z, HANG, ((.30, -.44, 1.30, -.9, .5), (-.24, -.44, 1.30, -.9, .5)), ease(seg(lt, .3, .8)))
        K.face(z, brows=.6, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(.45, .20, u), blink=lt - 1.)
        S3.wear(z)
        cam((lerp(1.5, -.1, ease(u)), lerp(-3.1, -3.8, u), lerp(.35, 1.0, u)), (lerp(.0, -.12, u), .1, lerp(.62, .78, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def horn(par):
    """A big brass speaking trumpet, mouth to -y."""
    H = K.empty("hn", (0, 0, 0), par)
    o = V.lathe("hn", [(.05, 0), (.045, .06), (.06, .20), (.10, .36), (.21, .50), (.225, .51), (.20, .50), (.09, .36), (.05, .20), (.035, .06)], K.pbr("gol", (1, .66, .22), .22, 1.), H, n=60)
    o.rotation_euler.x = PI / 2
    return H


def s_call(S, T):
    """O Karen! O Karen! Don't be afraid! A brass horn as big as himself, his hat pushed back, a lantern on a pole, and night."""
    R.lake("night", seed=104, key=.6)
    b = R.burghi()
    HN = horn(None)
    HN.scale = (1.25,) * 3
    L = lantern(None, (-.95, .15, 1.62), 1.8)
    K.tube("po", [(-1.25, .2, 0), (-1.22, .2, 1.1), (-1.15, .19, 1.62), (-.95, .15, 1.66)], .022, K.pbr("dwd", (.42, .17, .05), .45, coat=.4))
    RG = [K.prim("torus", "rg", K.pbr("rng", (1, .74, .30), .6, alpha=.5, emit=(1, .6, .2), es=.4), None, major_radius=1., minor_radius=.022, major_segments=70) for _ in range(5)]

    def anim(t, lt, u):
        a = T.amp(t, "B")
        yw = lerp(-.55, .75, ease(seg(lt, .8, 2.2)))
        place(b, -.10, .10, .02 * abs(math.sin(lt * 9)), yw)
        C.act(t, a, look=(0, .1), wide=.7, brow=.9, yaw=.0, nod=-.10, arms=(1.55, 1.55), blink=lt - 1.4, shake=.3 * a)
        bpy.context.view_layer.update()
        M = Matrix.Rotation(yw, 4, "Z")
        m = b.matrix_world.translation + (M @ Vector((0, -.42, .80)))
        HN.location, HN.rotation_euler = m, (-.10, 0, yw)
        d = M @ Vector((0, -1, .10))
        for i, o in enumerate(RG):
            s = (lt * 1.3 + i / 5) % 1
            o.location = m + d * (.72 + 1.0 * s)
            o.rotation_euler = (PI / 2 - .10, 0, yw)
            k = (.12 + .20 * s) * (1 if a > .08 else .0001)
            o.scale = (k, k, k * (1 - s))
        L.rotation_euler = (.1 * math.sin(lt * 3), .1 * math.sin(lt * 2.4), 0)
        cam((lerp(1.9, -.9, ease(u)), lerp(-2.9, -3.3, u), lerp(.6, 1.0, u)), (lerp(.05, -.02, u), -.1, lerp(.95, .98, u)), 25, roll=lerp(.06, -.07, u))
        return {}
    return anim


def s_hundred(S, T):
    """Silence. A hundred stones have opened their eyes and look at him. All of them blink together."""
    R.lake("night", seed=105, key=.75)
    q = random.Random(11)
    pr = [R.stone(1., seed=30 + i, name="sp%d" % i) for i in range(4)]
    ms = []
    for E in pr:
        o = next(c for c in E.children if c.type == "MESH")
        ms.append(o)
        E.location = (0, 0, -9)
    we, bk = K.pbr("eyw", (1, .80, .36), .3, emit=(1, .66, .20), es=1.3), K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    e0, p0 = K.prim("uv_sphere", "e0", we, None, radius=1, segments=18, ring_count=12), K.prim("uv_sphere", "p0", bk, None, radius=1, segments=14, ring_count=10)
    e0.location = p0.location = (0, 0, -9)
    EY, used = [], []
    b = R.burghi()
    while len(used) < 100:
        y = q.uniform(.7, 13)
        x = q.uniform(-1, 1) * (1.6 + .60 * (y + 3.4))
        s = q.uniform(.16, .34) * (1.15 if y > 5 else 1)
        if abs(x) < .8 and y < 1.6 or any((x - a) ** 2 + (y - c) ** 2 < (1.35 * (s + d)) ** 2 for a, c, d in used):
            continue
        used.append((x, y, s))
        E = K.empty("hs", (x, y, .47 * s))
        th = math.atan2(-x, y + 2.2)                                                       # they turn to the middle
        E.rotation_euler.z = -th * .8 if False else th * -.0
        o = bpy.data.objects.new("hs", q.choice(ms).data)
        bpy.context.scene.collection.objects.link(o)
        o.parent, o.scale = E, (s * q.uniform(.85, 1.1), s, s * q.uniform(.9, 1.2))
        dx = -x / (abs(x) + y + 2) * .5
        for g in (-1, 1):
            c = Vector((g * .20 * s, -.80 * s, .30 * s))
            for src, r, off in ((e0, .125, Vector((0, 0, 0))), (p0, .062, Vector((dx * .11 * s, -.10 * s, .0)))):
                k = bpy.data.objects.new("ey", src.data)
                bpy.context.scene.collection.objects.link(k)
                k.parent, k.location, k.scale = E, c + off, (r * s, r * s * (.55 if src is e0 else .5), r * s)
                EY.append((k, r * s, q.uniform(.15, .75)))
    HN = horn(None)
    HN.scale = (1.25,) * 3

    def anim(t, lt, u):
        yw = .35
        place(b, 0, -.35, 0, PI + .0 if False else 2.6)
        C.act(t, 0, look=(0, 0), wide=1., brow=1., yaw=.55 * math.sin(lt * 2.4), arms=(.7, .5), blink=9, shake=.35 * seg(lt, .9, 1.2))
        HN.location, HN.rotation_euler = (.55, -.75, .28), (0, 0, yw)
        for o, r, a in EY:
            op = ease(seg(lt, a, a + .12))
            bl = abs(math.cos(PI * min(1, max(0, (lt - 1.75) / .24)))) if 1.75 < lt < 1.99 else 1
            o.scale.z = max(.02, op * bl) * r
            o.hide_render = op < .05
        cam((lerp(-.5, .35, ease(u)), lerp(-2.7, -3.9, ease(u)), lerp(1.1, 2.0, ease(u))), (0, 1.6, lerp(.85, .60, u)), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_found(S, T):
    """And in the year ninety-six a scientist found her. A torch, a rucksack with an aerial, a long braid; the beam climbs a grey wall, and the wall is Karen."""
    R.lake("night", seed=106, key=.62)
    KR = karen(.92)
    KR.location, KR.rotation_euler.z = (.85, .55, 0), .15
    G, H, A = hatted(None, (.80, .36, .05), (.10, .30, .16), (.50, .27, .14))
    for o in list(H.children):                                                           # no moustache: she has a braid
        if o.type != "EMPTY" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith("mst"):
            bpy.data.objects.remove(o)
    for o in list(G.children):
        if o.type != "EMPTY" and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith("wsc"):
            bpy.data.objects.remove(o)
    hr = K.pbr("hrb", (.10, .035, .012), .5, bump=.6, bscale=40, coat=.3)
    K.prim("uv_sphere", "hr", hr, H, loc=(0, .030, .13), scale=(.148, .138, .165), segments=40, ring_count=24)
    K.tube("hr", [(.05, .13, .06), (.13, .15, -.08), (.17, .05, -.24), (.16, -.06, -.40)], .042, hr, H, [1.2, 1., .9, .5])
    K.tube("hr", [(-.05, -.137, .025), (0, -.150, .012), (.05, -.137, .025)], .010, K.pbr("lip", (.55, .10, .04), .4), H)
    G.location, G.rotation_euler.z = (-.62, -.10, 0), .85
    gr = K.pbr("rks", (.10, .30, .05), .8, bump=.3, bscale=50)
    K.prim("cube", "rk", gr, G, loc=(0, .24, 1.0), scale=(.19, .11, .25), size=2, bevel=.06)
    K.prim("cylinder", "rk", K.pbr("ppr", (1, .88, .64), .7), G, loc=(0, .24, 1.52), radius=.095, depth=.04, vertices=40, bevel=.015)
    K.tube("rk", [(0, .24, 1.2), (0, .24, 1.5)], .012, K.pbr("5s", (.75, .78, .80), .15, 1.), G)
    TC = K.empty("tc", (0, 0, 0))
    K.prim("cylinder", "tc", K.pbr("5k", (.012, .012, .02), .3, coat=.6), TC, rot=(PI / 2, 0, 0), radius=.032, depth=.20, vertices=30)
    K.prim("cylinder", "tc", K.pbr("tcl", (1, .85, .5), .4, emit=(1, .74, .34), es=9.), TC, loc=(0, -.105, 0), rot=(PI / 2, 0, 0), radius=.045, depth=.02, vertices=30)
    L = K.light("SPOT", (0, 0, 0), 420, (1, .80, .46), .04, (1, 1, 1), angle=46, blend=.5)
    z = R.ziad((-1.75, .60, 0), .7)

    def anim(t, lt, u):
        k = ease(seg(lt, .3, 1.7))
        A[1].rotation_euler = (-.95, 0, .1)
        A[0].rotation_euler = (lerp(-.2, -1.7, ease(seg(lt, 1.6, 1.9))), 0, 0)
        H.rotation_euler = (lerp(.25, -.12, k), 0, .05)
        bpy.context.view_layer.update()
        p = A[1].matrix_world @ Vector((.07, -.20, -.42))
        g = Vector((lerp(.05, .85, k), lerp(-.55, -.10, k), lerp(.0, .75, k)))
        d = (g - p).normalized()
        TC.location, TC.rotation_euler = p, d.to_track_quat("-Y", "Z").to_euler()
        L.location, L.rotation_euler = p + d * .14, d.to_track_quat("-Z", "Y").to_euler()
        hands(z, HANG, ((.34, -.40, 1.10, .1, .8), (-.34, -.36, 1.08, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=lerp(.3, .9, k), lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(.2, .45, k), blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(-1.3, .6, ease(u)), lerp(-3.0, -3.8, u), lerp(.6, 1.2, u)), (lerp(-.35, -.05, u), .2, lerp(.92, .98, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bush(S, T):
    """Was she hiding?! Behind a bush that would hide a cat, Karen, wide as a sofa, two twigs on her head."""
    R.lake("dusk", seed=107)
    KR = karen(.88)
    KR.location = (.35, .75, 0)
    q = random.Random(3)
    lf, tw = K.pbr("lrl", (.06, .34, .05), .4, coat=.4), K.pbr("twg", (.22, .09, .03), .8)
    BU = K.empty("bu", (.35, -.12, 0))
    for i in range(16):
        a, h = q.uniform(0, 2 * PI), q.uniform(.20, .42)
        e = (q.uniform(.08, .24) * math.cos(a), q.uniform(.08, .20) * math.sin(a), h)
        K.tube("bu", [(0, 0, 0), (e[0] * .4, e[1] * .4, h * .6), e], .008, tw, BU)
        for j in range(5):
            K.prim("uv_sphere", "bu", lf, BU, loc=(e[0] * q.uniform(.6, 1.1) + q.uniform(-.05, .05), e[1] + q.uniform(-.05, .05), h * q.uniform(.6, 1.1)), rot=(q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(0, 6)), scale=(.045, .020, .008), segments=12, ring_count=8)
    for x, a in ((.05, -.5), (.55, .5)):                                                  # twigs on her head
        H = K.empty("tw", (x, .55, .98))
        K.tube("tw", [(0, 0, 0), (a * .15, 0, .16), (a * .35, 0, .30)], .014, tw, H)
        for j in range(6):
            s = .3 + .12 * j
            K.prim("uv_sphere", "tw", lf, H, loc=(a * .35 * s, 0, .30 * s + .02), rot=(0, (-1) ** j * .9, 0), scale=(.065, .008, .026), segments=14, ring_count=8)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .7))
        place(b, lerp(-1.55, -.75, k), lerp(-.1, -.30, k), 0, lerp(1.0, .85, k))
        C.act(t, T.amp(t, "B"), look=(.7, .1), wide=.9, brow=lerp(-.4, .9, k), yaw=.30, tilt=.28 * k, arms=(.6, 1.6), blink=lt - .9)
        BU.rotation_euler = (.04 * math.sin(lt * 3), .06 * math.sin(lt * 2.3), 0)
        cam((lerp(1.5, .0, ease(u)), lerp(-2.6, -3.3, u), lerp(.5, 1.0, u)), (lerp(.1, -.05, u), .2, lerp(.70, .80, u)), 26, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_flashes(S, T):
    """Perhaps she walked, when nobody was looking. A storm night. Darkness; lightning: she stands there. Darkness; lightning: she stands here. Behind her the track gets longer each time."""
    R.lake("night", seed=108, key=.12, stars=False)
    KR = karen(.62)

    def way(q):
        return -2.6 + 4.6 * q + .1 * math.sin(q * 7), 3.4 - 4.0 * q
    TR = R.Track(way, .40, 120)
    F = K.light("AREA", (-3.0, -3.0, 4.6), 10, (.80, 1, .92), 1.4, (0, 0, 0))
    B2 = K.light("AREA", (2.0, 6.0, 5.0), 10, (1, .90, .66), 2., (0, 0, .3))
    q = random.Random(7)
    BO = []
    m = K.pbr("blt", (1, .90, .60), .5, emit=(1, .84, .46), es=12.)
    for x0 in (-5.5, 3.5, -1.0, 6.0):
        p, P = Vector((x0, 22, 14)), []
        while p.z > 1.5:
            P.append(p.copy())
            p = p + Vector((q.uniform(-.9, .9), 0, -q.uniform(.7, 1.5)))
        E = K.empty("bo", (0, 0, 0))
        for a, b_ in zip(P, P[1:]):
            K.tube("bo", [a, (a + b_) / 2, b_], .055, m, E)
        k = P[len(P) // 2]
        K.tube("bo", [k, k + Vector((1.2, 0, -1.2)), k + Vector((1.5, 0, -2.6))], .03, m, E)
        BO.append(E)
    d = T.w(8) - T.w(7)
    n = 4
    ts = [.12 + (d - .35) * i / n for i in range(n)]
    ps = (.18, .42, .68, .96)

    def anim(t, lt, u):
        i = max(0, sum(lt >= x for x in ts) - 1)
        v = lt - ts[i]
        f = (math.exp(-5.5 * v) + .8 * math.exp(-9 * max(0, v - .13)) * (v > .13)) if v >= 0 else 0
        TR.cut(ps[i])
        KR.location = (*way(ps[i]), 0)
        KR.rotation_euler.z = (.2, -.5, .6, -.1)[i]
        F.data.energy, B2.data.energy = 25 + 620 * f, 40 + 520 * f
        for k, E in enumerate(BO):
            for o in E.children:
                o.hide_render = k != i or v > .22
        cam((lerp(-.9, .9, ease(u)), lerp(-3.9, -4.1, u), lerp(1.5, 1.1, u)), (lerp(-.4, .5, u), .6, lerp(.7, .85, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_mirror(S, T):
    """So she waits for us to look away! He turns his back to the stone and looks at her in a car mirror. In the mirror she is, of course, a stone."""
    R.lake("dusk", seed=109)
    ST = R.bolt(.34)
    ST.location, ST.rotation_euler.z = (.55, 1.0, 0), -.1
    b = R.burghi()
    MR = K.empty("mr", (0, 0, 0))
    go, bk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.prim("uv_sphere", "mr", bk, MR, scale=(.27, .055, .13), segments=50, ring_count=26)
    K.prim("cylinder", "mr", K.pbr("mir", (.95, .95, .92), .01, 1.), MR, loc=(0, -.052, 0), rot=(PI / 2, 0, 0), scale=(.245, .112, 1), radius=1, depth=.006, vertices=80)
    K.tube("mr", [(0, .03, -.10), (0, .02, -.24)], .020, go, MR)
    IM = K.empty("im", (0, -.062, 0), MR)                                                 # what the mirror shows
    K.prim("cylinder", "im", K.pbr("ims", (.96, .52, .22), .6, emit=(.96, .52, .22), es=.25), IM, rot=(PI / 2, 0, 0), scale=(.236, .104, 1), radius=1, depth=.002, vertices=80)
    P = [(-.236 * math.cos(a), -.104 * math.sin(a)) for a in np.linspace(.15, PI - .15, 30)]
    K.mesh("im", [(x, -.003, z_) for x, z_ in P], [tuple(range(30))], K.pbr("img", (.70, .36, .15), .8), IM, smooth=False)
    s2 = R.stone(.060, seed=4, num=1, band=R.RED, name="bolt2")
    s2.parent, s2.location = IM, (.02, -.004, -.055)
    s2.scale = (1.25, .12, 1.25)

    def anim(t, lt, u):
        k = ease(seg(lt, .2, .8))
        place(b, -.35, -.05, 0, .35)
        C.act(t, T.amp(t, "B"), look=(.75, .25), wide=.5 + .4 * k, brow=lerp(-.6, .5, k), yaw=.30, arms=(.5, lerp(.8, 1.9, k)), blink=lt - 1.3)
        bpy.context.view_layer.update()
        MR.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.03, -.02, .25))
        MR.rotation_euler = (.05 * math.sin(lt * 3), .05 * math.sin(lt * 2), .12 + .06 * math.sin(lt * 2.4))
        s2.rotation_euler.y = .16 * math.sin(lt * 9) * (.9 < lt < 1.5)
        cam((lerp(-1.0, .65, ease(u)), lerp(-2.8, -2.5, u), lerp(.8, 1.25, u)), (lerp(.0, .12, u), .1, lerp(.98, 1.04, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_gate(S, T):
    """No. But there is a time when nobody comes here. The road: a barrier with a red lamp, a camp chair on its side, a ball of thorns that rolls by; far behind it, very small, the lake."""
    R.lake("storm", seed=110)
    rd = K.pbr("rdd", (.36, .20, .11), .95, bump=.5, bscale=20)
    K.mesh("rd", [(-1.5, -6, .004), (1.7, -6, .004), (.55, 14, .004), (.05, 14, .004)], [(0, 1, 2, 3)], rd, None, smooth=False)
    wd, cr, rdm = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("plc", (1, .74, .36), .4, coat=.4), K.pbr("bbd", R.RED, .5)
    for x in (-1.5, 1.75):
        K.prim("cube", "gt", wd, None, loc=(x, .7, .55), scale=(.09, .09, .55), size=2, bevel=.02)
    BR = K.empty("br", (1.75, .58, .88))
    for i in range(9):
        K.prim("cube", "br", (rdm, cr)[i % 2], BR, loc=(-.19 - .365 * i, 0, 0), scale=(.183, .035, .065), size=2, bevel=.006)
    K.prim("uv_sphere", "br", K.pbr("rlp", (1, .10, .01), .2, coat=1., emit=(1, .06, .0), es=2.5), BR, loc=(-1.65, -.03, .14), scale=(.07, .07, .09), segments=30, ring_count=18)
    TB = K.empty("tb", (0, 0, 0))
    q = random.Random(9)
    for i in range(34):
        a, c, e = q.uniform(0, 6.3), q.uniform(-1, 1), q.uniform(.15, .24)
        n = Vector((math.cos(a) * math.sqrt(1 - c * c), math.sin(a) * math.sqrt(1 - c * c), c))
        w = n.orthogonal().normalized()
        K.tube("tb", [e * (n * math.cos(s) + w * math.sin(s)) * (1 + .1 * math.sin(3 * s)) for s in np.linspace(0, 2.4, 7)], .006, K.pbr("thn", (.60, .34, .10), .8), TB)
    cv = K.pbr("cvs", (.02, .30, .22), .8, bump=.4, bscale=60)
    CH = K.empty("ch", (.95, -.15, .24))
    CH.rotation_euler = (.1, 1.45, .4)
    K.prim("cube", "ch", cv, CH, loc=(0, 0, 0), scale=(.22, .20, .015), size=2, bevel=.01)
    K.prim("cube", "ch", cv, CH, loc=(0, .21, .26), scale=(.22, .015, .18), size=2, bevel=.01)
    for x in (-.21, .21):
        K.tube("ch", [(x, .21, -.24), (x, .21, .42)], .014, wd, CH)
        K.tube("ch", [(x, -.19, -.24), (x, -.19, .0)], .014, wd, CH)
    z = R.ziad((-.62, -.10, 0), .30)

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .8))
        BR.rotation_euler.y = lerp(1.0, .0, k) + .05 * math.exp(-4 * max(0, lt - .8)) * math.sin(max(0, lt - .8) * 20)
        TB.location = (lerp(2.8, -2.8, seg(lt, .8, 3.6)), 1.6 - .3 * u, .24 + .22 * abs(math.sin(lt * 5)))
        TB.rotation_euler = (0, -lt * 7, 0)
        hands(z, HANG, ((.46, -.30, 1.12, .4, .7), (-.42, -.30, 1.12, .4, .7)), ease(seg(lt, .3, .8)) * (1 - .5 * seg(lt, 2.2, 2.7)))
        K.face(z, brows=.4, lids=lerp(.12, .3, u), jaw=T.amp(t, "Z"), yaw=lerp(.05, -.1, u), blink=lt - 1.7)
        S3.wear(z)
        cam((lerp(1.2, .1, ease(u)), lerp(-3.8, -3.2, u), lerp(.8, 1.45, u)), (lerp(.1, -.10, u), .3, lerp(1.0, 1.14, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_when(S, T):
    """When? Two eyes in the dark, very near, and a breath that becomes a small cloud."""
    R.lake("storm", seed=111)
    b = R.burghi()
    PF = [K.prim("uv_sphere", "pf", K.pbr("stm", (1, .92, .80), 1., alpha=.22), None, segments=20, ring_count=14) for _ in range(10)]
    q = random.Random(2)
    A0 = [(q.uniform(-.08, .08), q.uniform(-.05, .05), q.random()) for _ in PF]

    def anim(t, lt, u):
        place(b, 0, 0, 0, .10)
        C.act(t, T.amp(t, "B"), look=(-.3 * u, .1), wide=lerp(.3, 1., ease(u)), brow=lerp(.2, .9, u), yaw=-.10, nod=.05, tilt=-.10, arms=(1.2, 1.2), blink=lt - .25)
        for o, (x, z_, p) in zip(PF, A0):
            s = min(1, max(0, (lt - .45 - .25 * p) / .9))
            o.location = (.06 + x * (1 + 2.5 * s) + .16 * s, -.42 - .35 * s, .98 + z_ * (1 + 2 * s) + .20 * s)
            r = (.035 + .10 * s) * math.sin(PI * s) + .0001
            o.scale = (r, r, r * .8)
        cam((lerp(.35, -.12, ease(u)), lerp(-1.75, -1.35, u), lerp(1.05, 1.22, u)), (0, 0, lerp(1.10, 1.14, u)), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim


def flake(m, s=1.):
    """A snow crystal with six arms, thin, faces -y."""
    E = K.empty("fk", (0, 0, 0))
    for i in range(6):
        a = PI * i / 3
        c, n = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
        K.tube("fk", [(0, 0, 0), c * .5 * s, c * s], .040 * s, m, E, [1, .9, .5])
        for r, L in ((.45, .28), (.70, .20)):
            for q in (-1, 1):
                K.tube("fk", [c * r * s, c * (r + L * .6) * s + n * q * L * .8 * s], .030 * s, m, E, [1, .5])
    return E


def s_winter(S, T):
    """In winter. One single flake comes down, turns, takes its time, and sits down on the number one."""
    R.lake("storm", seed=112)
    ST = R.bolt(.42)
    ST.location, ST.rotation_euler.z = (.10, .10, 0), .12
    m = K.pbr("fkm", (1, .95, .82), .25, coat=.6, emit=(1, .85, .60), es=.35)
    F0 = flake(m, .060)
    q = random.Random(5)
    FF = [(flake(m, q.uniform(.02, .04)), q.uniform(-2.4, 2.4), q.uniform(-.8, 4), q.random(), q.uniform(.7, 1.3)) for _ in range(26)]
    z = R.ziad((-1.35, .75, 0), .70)
    d = T.dur - T.w(11) + .3 if hasattr(T, "dur") else 3.
    top = Vector((.16, -.23, .60))

    def anim(t, lt, u):
        k = ease(seg(lt, 0, min(2.2, d * .75)))
        F0.location = (top.x + .5 * (1 - k) * math.sin(k * 9), lerp(-.8, top.y, k), lerp(1.9, top.z, k))
        F0.rotation_euler = (.5 * math.sin(lt * 3) * (1 - k) - .10, lt * 1.6 * (1 - k * .8), .6 * math.sin(lt * 2) * (1 - k))
        for o, x, y, p, v in FF:
            s = (p + lt * .11 * v)
            o.location = (x + .2 * math.sin(lt * v + p * 9), y, 3.6 - 3.6 * (s % 1) if s > .75 or lt > 1.4 else 6)
            o.rotation_euler = (lt * v, lt * .8, p * 6)
        hands(z, HANG, ((.26, -.46, 1.34, -1.3, .9), (-.30, -.34, 1.04, .1, .8)), ease(seg(lt, .4, 1.)))
        K.face(z, brows=.7, lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(.1, .40, k), pitch=lerp(-.35, .20, k), blink=lt - 2.)
        S3.wear(z)
        cam((lerp(1.1, .15, ease(u)), lerp(-3.4, -2.6, ease(u)), lerp(1.7, .85, ease(u))), (lerp(-.3, -.12, u), .2, lerp(1.15, .80, ease(u))), 27, roll=lerp(-.05, .04, u))
        return {}
    return anim
