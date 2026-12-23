"""FILM 14, scene 2: one night. Told only with lamps and silence.

Lines: 0 Z we are in Cameroon, forty years ago | 1 B I see small houses. And people are having supper | 2 Z at nine in the evening they heard a far sound, as if rocks were falling | 3 B and what did they see? | 4 Z white mist that came out of this lake |
(the lamps go out one by one) 5 B Ziad... everything has gone silent | 6 Z in that night more than one thousand seven hundred people fell asleep... and did not wake up | 7 B I will not joke now. I want to know who did this | 8 Z so do I
"""
import math
import random

try:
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
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Smithsonian Magazine"), (4, 4, "Smithsonian Magazine"), (6, 6, "Nature 2021")]
HUTS = [(-3.0, 5.2, 1.), (-.9, 4.3, 1.1), (1.7, 4.9, 1.), (3.8, 6.4, 1.05), (-4.8, 7.6, 1.), (-2.0, 7.4, 1.1), (.5, 7.0, 1.), (2.6, 8.8, 1.), (-6.6, 10.4, 1.05), (-3.4, 10.6, 1.), (-.4, 10.2, 1.1), (5.6, 10.2, 1.), (3.4, 12.4, 1.), (.8, 13.2, 1.), (-5.0, 13.8, 1.), (7.8, 13.6, 1.1)]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_hill)), dict(t0=w(1) - .3, f=live(s_supper)), dict(t0=w(2) - .3, f=live(s_sound)), dict(t0=w(3) - .3, f=live(s_what)), dict(t0=w(4) - .3, f=live(s_mist)), dict(t0=T.we(4) + .3, f=live(s_lamps)),
            dict(t0=w(5) - .3, f=live(s_silent)), dict(t0=w(6) - .3, f=live(s_lights)), dict(t0=w(7) - .3, f=live(s_want)), dict(t0=w(8) - .3, f=live(s_too))]


def vale(x, y):
    """A long valley that falls away from us, slopes on both sides."""
    return .055 * max(0, abs(x) - 5) ** 1.7 - .06 * min(16, max(0, y)) + .9 * K.fbm(x * .12, y * .12, 8., 3) + .035 * max(0, y - 17) ** 1.6 + 1.25 * seg(y, .8, -1.6)


def valley(k=1., moon=(9, 15), **a):
    return L.Country("night", None, h=vale, trees=30, clear=((-7, 8.6), (-9, 15)), moon=moon, k=k, bush=34, **a)


def s_hill(S, T):
    """We are in Cameroon, forty years ago. A clear night; in the valley round houses with straw roofs, in each a warm window; glow-worms over the grass; the two sit on the hill."""
    W_ = valley(grass=900)
    VI = L.Village(vale, HUTS)
    ff = G.fireflies(46, 3, ((-4, 4), (0, 7), (.2, 2.4)))
    b, z = L.burghi(), L.ziad((.55, -1.3, vale(.55, -1.3)), 2.75)
    L.visor(0)

    def anim(t, lt, u):
        W_.grass.set(t)
        if callable(ff):
            ff(t)
        bu(T, t, lt, b, -.40, -1.35, 2.9, z=vale(-.4, -1.35), look=(.2, 0), arms=(1., .9), tilt=.03 * math.sin(lt))
        zi(T, t, z, (.42, -.36, 1.18, -.9, .3), None, ease(seg(lt, .8, 1.4)), blink=9)
        cam((lerp(-2.4, .5, ease(u)), lerp(-5.0, -4.2, ease(u)), lerp(4.2, 3.0, ease(u))), (lerp(.2, .0, u), 3.4, lerp(1.15, 1.6, u)), 29, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_supper(S, T):
    """Small houses, people at supper. A clay pot bubbles over a fire; round it stools, bowls that steam, a small pair of sandals at the door, a wooden toy car."""
    W_ = L.Country("night", None, h=lambda x, y: .06 * K.fbm(x * .8, y * .8, 2., 3) + .05 * max(0, y - 6) ** 1.4, trees=14, clear=((-6, 6), (-9, 7)), bush=16, grass=300)
    VI = L.Village(lambda x, y: 0, [(1.15, 1.7, 1.9), (-2.6, 3.4, 1.7), (3.8, 4.6, 1.6)], 4)
    ck = Q.mat("cly", (.34, .12, .05), .7, bump=.4, bscale=14)
    P = K.empty("pot", (-.55, .05, 0))
    V.lathe("pt", [(0, .22), (.16, .23), (.27, .33), (.30, .46), (.25, .59), (.205, .63), (.225, .67), (.20, .675), (.185, .63), (.18, .60)], ck, P, n=60)
    K.prim("cylinder", "pt", K.pbr("sup", (.72, .30, .03), .3, coat=.6), P, loc=(0, 0, .60), radius=.19, depth=.02, vertices=40)
    for i in range(3):
        a = 2.1 * i + .4
        K.prim("ico_sphere", "stn", Q.mat("stn", (.16, .14, .09), .9, bump=.6, bscale=5), P, loc=(.24 * math.cos(a), .24 * math.sin(a), .10), subdivisions=3, radius=.12)
    F = G.Flames(.17, .34) if False else None
    fl = [K.prim("cone", "flm", K.pbr("flm", (1, .5, .08), .6, emit=(1, .30, .02), es=5., alpha=.85), P, loc=(.10 * math.cos(i * 1.6), .10 * math.sin(i * 1.6), .13), radius1=.055, radius2=.004, depth=.26, vertices=20) for i in range(7)]
    LI = K.light("POINT", (-.55, -.35, .42), 42, (1, .46, .12), .14)
    LI.visible_glossy = False
    ST = L.Mist(30, (.95, .92, .80), .10, .12, 3)
    q = np.random.default_rng(1)
    p0, x0 = q.uniform(0, 1, 30), q.normal(0, .06, (30, 2))
    for i, (x, y) in enumerate(((-1.45, -.10), (-1.10, .75), (.20, -.35), (.10, .75))):
        K.prim("cylinder", "stl", L.WOOD(), None, loc=(x, y, .15), radius=.17, depth=.30, vertices=36, bevel=.02)
        V.lathe("bwl", [(0, 0), (.05, .0), (.12, .06), (.135, .10), (.125, .10), (.11, .06), (0, .02)], (ck, L.CREAM(), ck, L.CREAM())[i], K.empty("bw", (x, y, .30)), n=40)
        K.prim("cylinder", "bwl", K.pbr("sup", (.72, .30, .03), .3, coat=.6), None, loc=(x, y, .375), radius=.108, depth=.012, vertices=36)
    for s in (-1, 1):
        o = K.prim("uv_sphere", "sdl", L.ORNG(), None, loc=(.72 + s * .055, .62, .035), scale=(.042, .092, .016), segments=30, ring_count=16)
        K.tube("sdl", [(.72 + s * .055 - .038, .61, .04), (.72 + s * .055, .58, .080), (.72 + s * .055 + .038, .61, .04)], .008, L.WOOD())
    CR = K.empty("toy", (.62, -.62, .05))
    Q.box((0, 0, .06), (.12, .055, .03), L.WOOD(), CR, bev=.008)
    Q.box((.02, 0, .11), (.055, .05, .028), L.ORNG(), CR, bev=.01)
    for x in (-.075, .075):
        for s in (-1, 1):
            K.prim("cylinder", "toy", L.CREAM(), CR, loc=(x, s * .062, .03), rot=(PI / 2, 0, 0), radius=.032, depth=.018, vertices=26)
    CR.rotation_euler.z = .5

    def anim(t, lt, u):
        W_.grass.set(t)
        for i, o in enumerate(fl):
            o.scale = (1, 1, .8 + .5 * math.sin(t * (9 + i) + i * 2) ** 2)
            o.rotation_euler = (.15 * math.sin(t * 7 + i), .15 * math.cos(t * 6 + i * 2), 0)
        LI.data.energy = 42 * (1 + .12 * math.sin(t * 13) + .08 * math.sin(t * 21))
        a = (p0 + t * .28) % 1
        P_ = np.stack([-.55 + x0[:, 0] * (1 + 2 * a) + .06 * np.sin(a * 6 + t), .05 + x0[:, 1] * (1 + 2 * a), .66 + .75 * a], 1)
        ST.set([tuple(v) for v in P_], .06 + .14 * a * (1 - .6 * a), .9)
        cam((lerp(-1.7, .7, u), lerp(-2.6, -3.0, u), lerp(1.0, 1.35, u)), (lerp(-.25, .15, u), .2, lerp(.52, .66, u)), 31, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_sound(S, T):
    """At nine they heard a far sound, like rocks falling. The lake in its ring of hills under the moon; the dark water shivers in a thousand small rings; a goat lifts its head and turns its ears."""
    W_ = L.Country("night", L.INK, c=(0, 10), r=(9, 7), grass=800, moon=(-7, 16), trees=26, clear=((-3.4, 3.4), (-9, 2.4)), k=1.15, amp=1.5)
    g = H_.Goat()
    E = next(v for v in vars(g).values() if isinstance(v, bpy.types.Object) and v.type == "EMPTY" and v.parent is None)
    E.location, E.rotation_euler = (-.75, .15, W_.h(-.75, .15)), (0, 0, .6)

    def anim(t, lt, u):
        k = seg(u, .22, .34)
        W_.wave(lambda X, Y: .010 * k * np.sin(X * 11 + lt * 21) * np.sin(Y * 11 - lt * 19) + .005 * np.sin(X * 2 + lt))
        W_.grass.set(t + .3 * k * math.sin(lt * 25))
        E.rotation_euler.z = lerp(.6, 2.3, ease(seg(u, .34, .50)))
        s = .012 * k * math.sin(lt * 33) * (1 - .5 * seg(u, .6, 1))
        cam((lerp(-2.0, 1.0, ease(u)) + s, lerp(-3.4, -2.6, u), lerp(2.7, 2.1, u) + s), (lerp(-.4, 0, u), 3.4, lerp(.75, 1.05, u)), 31, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_what(S, T):
    """And what did they see? Burghi kneels in the high grass with a night lamp in his claw, very quiet; Ziad behind him looks up to the rim."""
    W_ = L.Country("night", None, h=lambda x, y: .3 * K.fbm(x * .4, y * .4, 2., 3) + .12 * max(0, y - 2) ** 1.35, trees=20, clear=((-2.4, 2.4), (-9, 4)), bush=20, grass=1100, moon=(-9, 17))
    b, z = L.burghi(), L.ziad((.62, .55, W_.h(.62, .55)), -.10)
    r, fl, li = V.candle((0, 0, 0), .05, None, 46)
    r0 = r if isinstance(r, bpy.types.Object) else None
    KL = K.light("POINT", (.0, -.75, 1.05), 22, (1, .55, .18), .08)
    KL.visible_glossy = False
    for o in (r0, fl, li):
        if o:
            o.hide_render = True

    def anim(t, lt, u):
        W_.grass.set(t)
        KL.data.energy = 22 * (1 + .08 * math.sin(t * 12))
        bu(T, t, lt, b, -.38, -.10, .15, z=W_.h(-.38, -.1) - .12, look=(.4, .55), wide=.7, brow=.6, arms=(1.0, 1.4), blink=lt - 1.)
        zi(T, t, z, (.36, -.30, 1.10, -.8, .4), None, ease(seg(lt, .2, .6)), brows=.6, yaw=.25, pitch=-.18, blink=lt - 1.3)
        cam((lerp(.9, -.3, u), lerp(-2.9, -2.6, u), lerp(1.0, 1.25, u)), (.05, 0, 1.28), 32, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_mist(S, T):
    """White mist that came out of this lake. It stands up over the dark water, thick as milk, reaches the lowest place of the rim, and begins to pour over it like out of a bowl."""
    W_ = L.Country("night", L.INK, c=(0, 11), r=(9, 7.4), grass=600, moon=(8, 17), trees=30, amp=1.5, k=1.1, clear=((-3.4, 3.4), (-9, 3)))
    n = 150
    M = L.Mist(n, a=.12, es=.12)
    q = np.random.default_rng(4)
    a, r, p, s = q.uniform(0, 6.3, n), np.sqrt(q.uniform(0, 1, n)), q.uniform(0, 1, n), q.uniform(.9, 1.9, n)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t, lambda x, y: (0 * x, -.75 * seg(u, .45, .9) * np.exp(-(x / 2.6) ** 2)))
        P, R_ = [], []
        g = ease(seg(u, .0, .45))
        for i in range(n):
            if i < 90:
                P.append((6.6 * r[i] * math.cos(a[i] + .1 * lt), 11 + 5.2 * r[i] * math.sin(a[i] + .1 * lt), (.10 + 1.5 * g * p[i]) * (1 - .7 * r[i])))
                R_.append(s[i] * (.65 + .5 * p[i]) * g)
            else:
                k = seg(u, .28 + .45 * p[i], 1.05 + .45 * p[i])
                y = lerp(6.0, -3.6, k)
                P.append((lerp(1.6, 1.1, k) * math.sin(a[i]), y, max(0, W_.h(0, y)) + .22 + .25 * p[i]))
                R_.append(s[i] * .48 * seg(k, 0, .15))
        M.set(P, R_, .62)
        cam((lerp(1.8, -.7, ease(u)), lerp(-4.6, -3.9, u), lerp(2.7, 2.2, u)), (0, 5, lerp(1.0, .85, u)), 31, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_lamps(S, T):
    """The valley from above. Slowly, without a sound, the lamps go out: first the lowest houses, then the next, up the slope. The last one is a window on the hill; it stays."""
    W_ = valley(k=1.05, grass=600)
    P = HUTS + [(-7.6, 5.6, 1.)]
    VI = L.Village(vale, P)
    o = sorted(range(len(HUTS)), key=lambda i: -HUTS[i][1] + .25 * abs(HUTS[i][0]))
    n = 90
    M = L.Mist(n, a=.10, es=.07)
    q = np.random.default_rng(5)
    x, p, s = q.uniform(-5, 5, n), q.uniform(0, 1, n), q.uniform(1., 2., n)

    def anim(t, lt, u):
        W_.grass.set(t)
        for j, i in enumerate(o):
            VI.lamp(i, 1 - seg(u, .10 + .045 * j, .135 + .045 * j))
        k = lerp(16, 3, ease(seg(u, 0, .92)))
        P_ = [(x[i], k + 12 * p[i], vale(x[i], k + 12 * p[i]) + .25) for i in range(n)]
        M.set(P_, [s[i] * .85 * seg(u, 0, .15) for i in range(n)], .40)
        cam((lerp(1.6, -.8, u), lerp(-3.6, -2.7, u), lerp(4.1, 3.5, u)), (0, 6.4, lerp(.3, .1, u)), 33, roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_silent(S, T):
    """Everything has gone silent. His face behind the glass; one small warm point is mirrored in it, trembles, and is gone; only the moon remains."""
    W_ = L.Country("night", None, h=lambda x, y: .2 * K.fbm(x * .4, y * .4, 2., 3) + .10 * max(0, y - 2) ** 1.35, trees=16, clear=((-2.4, 2.4), (-9, 5)), bush=16, grass=300)
    b = L.burghi()
    PT = K.prim("uv_sphere", "rfl", K.pbr("rfl", (1, .6, .2), .5, emit=(1, .46, .10), es=5.), None, radius=.016, segments=20, ring_count=14)
    LI = K.light("POINT", (.5, -1.3, 1.5), 14, (1, .52, .16), .1)
    LI.visible_glossy = False

    def anim(t, lt, u):
        k = 1 - seg(u, .48, .56)
        bu(T, t, lt, b, 0, 0, .10, z=W_.h(0, 0), look=(.35, -.15), wide=.5, brow=.7, nod=.04, arms=(.5, .5), blink=lt - 1.2)
        L.visor(1)
        PT.location = (.15 + .01 * math.sin(lt * 2), -.425, W_.h(0, 0) + 1.40)
        PT.scale = (max(1e-3, k),) * 3
        LI.data.energy = 14 * k
        cam((lerp(.55, -.25, u), lerp(-1.9, -1.6, u), 1.5), (0, 0, 1.42), 31, roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_lights(S, T):
    """In that night more than one thousand seven hundred people fell asleep and did not wake up. On the black water 1,746 small lights, one for each; they drift quietly to the far shore."""
    W_ = L.Country("night", L.INK, c=(0, 12), r=(13, 11.5), grass=200, trees=30, amp=1.6, k=.75, rise=1.2)
    n = 1746
    D = W.Dots(n, (1, .55, .16), 3.2, "cnd")
    q = np.random.default_rng(8)
    x, y, p = [], [], q.uniform(0, 6.3, n)
    while len(x) < n:
        a, b = q.uniform(-11, 11), q.uniform(1.9, 21.5)
        if math.hypot(a / 12.2, (b - 12) / 10.4) < .92 and all((a - c) ** 2 + (b - d) ** 2 > .05 for c, d in zip(x[-400:], y[-400:])):
            x.append(a)
            y.append(b)
    x, y = np.array(x), np.array(y)

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .008 * np.sin(X * 1.6 + lt * .8) * np.sin(Y * 1.4 - lt * .6))
        k = np.clip((lt * 1.5 - (y - 2) * .10) / .8, 0, 1)
        D.set(np.stack([x + .10 * np.sin(lt * .3 + p), y + .10 * lt, .045 + .010 * np.sin(lt * 1.3 + p)], 1), .030 * k * (1 + .12 * np.sin(lt * 5 + p)) * (.8 + .035 * y))
        cam((lerp(-1.0, .8, u), lerp(-1.6, -.6, u), lerp(1.0, 3.6, ease(u))), (0, 9, lerp(.7, .2, u)), 32, roll=lerp(.03, -.02, u))
        return {}
    return anim


def s_want(S, T):
    """I will not joke now. He has taken off the helmet and holds it before his chest; behind him the lights on the water."""
    W_ = L.Country("night", L.INK, c=(0, 11), r=(12, 10), grass=600, trees=26, k=.95, clear=((-2.4, 2.4), (-9, 2)))
    b = L.burghi()
    n = 420
    D = W.Dots(n, (1, .55, .16), 3., "cnd")
    q = np.random.default_rng(8)
    x, y, p = q.uniform(-7, 7, n), q.uniform(4, 17, n), q.uniform(0, 6.3, n)
    E = bpy.data.objects["lhat"]
    E.parent = None
    h0 = W_.h(0, 0)

    def anim(t, lt, u):
        W_.wave(t=t * .5)
        W_.grass.set(t)
        D.set(np.stack([x + .08 * np.sin(lt * .3 + p), y, .05 + .01 * np.sin(lt + p)], 1), .030 * (1 + .12 * np.sin(lt * 5 + p)))
        bu(T, t, lt, b, 0, 0, .10, z=h0, look=(lerp(.5, .05, seg(u, .2, .4)), lerp(-.4, .05, seg(u, .2, .4))), wide=.2, brow=lerp(.5, -.5, seg(u, .4, .6)), nod=lerp(.12, 0, seg(u, .15, .4)), arms=(1.15, 1.15), blink=lt - 1.3)
        E.location, E.rotation_euler, E.scale = (.05, -.47, h0 + .55), (.25, .08 * math.sin(lt * .8), .15), (.8,) * 3
        cam((lerp(-.8, .5, u), lerp(-3.1, -2.6, u), h0 + lerp(1.15, 1.3, u)), (0, 0, h0 + 1.12), 32, roll=lerp(-.03, .03, u))
        return {}
    return anim


def s_too(S, T):
    """So do I. Both from behind, side by side at the water; over the hills the first green stripe of a new day."""
    W_ = L.Country("dawn", L.INK, c=(0, 12), r=(12, 10.5), grass=600, trees=30, k=.30, clear=((-2, 2), (-9, 2.2)))
    b, z = L.burghi(), L.ziad((.36, .10, W_.h(.36, .1)), 3.0)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        bu(T, t, lt, b, -.42, .05, 3.0, z=W_.h(-.42, .05), look=(0, 0), arms=(.6, .6))
        L.visor(0)
        zi(T, t, z, None, (-.44, -.05, 1.22, -.6, .4), ease(seg(lt, .3, .8)), yaw=.2, blink=9)
        cam((lerp(.5, -.3, u), lerp(-2.6, -3.4, u), lerp(1.7, 1.9, u)), (0, 2, lerp(1.25, 1.2, u)), 32, roll=lerp(.02, -.02, u))
        return {}
    return anim
