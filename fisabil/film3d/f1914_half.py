"""FILM 19, scene 14: the lost half.

Lines: 0 B how I love this place! I will live here for ever! | 1 Z then you must know something; she has become half of what she was | 2 B half?! And who took the other half? | 3 Z your old friend | (the sea, very pleased) 4 B you! Give me back my island! | 5 Z the sea takes every year more than a football pitch |
6 B and will she vanish like her sisters? | 7 Z her heart is of strong rock; and perhaps she stays hundreds of years | 8 B so... she gets smaller every day, and grows in life! | 9 Z yes; the seals came and gave birth here, and the birds built their nests | 10 B then I will guard her, to the last stone!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
import f1913_gulls as G13

SOURCES = [(1, 1, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_love)), dict(t0=w(1) - .3, f=live(s_half)), dict(t0=w(2) - .3, f=live(s_edge)), dict(t0=w(3) - .3, f=live(s_friend)), dict(t0=e(3) + .25, f=live(s_plate)), dict(t0=w(4) - .3, f=live(s_you)), dict(t0=w(5) - .3, f=live(s_pitch)),
            dict(t0=w(6) - .3, f=live(s_worry)), dict(t0=w(7) - .3, f=live(s_heart)), dict(t0=w(8) - .3, f=live(s_both)), dict(t0=w(9) - .3, f=live(s_seals)), dict(t0=w(10) - .3, f=live(s_nests)), dict(t0=T.we(10) - 1.6, f=live(s_guard))]


def ground(seed, k=1.5, look="lemon", amp=.06, clear=2.2, n=16000, r=20, stones=24, c=(0, 8), R_=10.):
    """Green island ground; returns h, tick(t)."""
    h = I.lava(look=look, k=k, seed=seed, amp=amp, clear=clear, stones=stones)
    ME = I.Meadow(n, c, R_, h, 5, (.08, .24))
    return h, lambda t: ME.set(r, t)


def s_love(S, T):
    """How I love this place! I will live here for ever! Burghi has moved in: a hammock between two driftwood posts, sunglasses, a drink with a little umbrella, the cap on the post; the hammock swings in the green."""
    h, tick = ground(121, 1.55)
    P = [(-1.25, 1.95), (1.25, 1.95)]
    for x, y in P:
        K.tube("po", [(x, y, 0), (x + (.12 if x > 0 else -.12), y, 1.9)], .06, A.WOOD(), None)
    HM = M.sheet("hm", 40, 14, lambda a, b: (0, 0, 0), R.mat("hmk", (.60, .10, .018), .9, bump=.8, bscale=40, col2=(.86, .50, .04), cscale=3), None)
    a_, b_ = np.meshgrid(np.linspace(0, 1, 40), np.linspace(-1, 1, 14))
    RP = [K.tube("rp", [(0, 0, 0)] * 3, .012, A.LEATH(), None) for _ in range(4)]
    b = I.burghi(False)
    CP = I.officer(None, .95)
    CP.location, CP.rotation_euler = (1.38, 1.93, 1.90), (0, .25, .4)
    H = bpy.data.objects["b_head"]
    for q in (-1, 1):
        K.prim("uv_sphere", "sg", A.BLACK(), H, loc=(q * .115, -.30, .235), scale=(.110, .022, .085), segments=36, ring_count=20)
    K.tube("sg", [(-.30, -.10, .27), (-.02, -.33, .27), (.30, -.10, .27)], .012, I.GOLD(), H)
    GL = K.empty("gl", (0, 0, 0))
    V.lathe("gl", [(.045, 0), (.055, .15), (.06, .155), (.05, .15), (.04, .01), (0, .01)], K.pbr("glj", (.95, .55, .06), .05, alpha=.75, coat=1.), GL, n=36)
    K.tube("gl", [(.01, 0, .05), (.05, 0, .26)], .006, A.CREAM(), GL)
    K.prim("cone", "gl", I.VERM(), GL, loc=(-.03, 0, .23), rot=(.2, -.3, 0), radius1=.085, radius2=.004, depth=.045, vertices=10)
    I.key(1.5, (0, 1.8, 1.2))

    def anim(t, lt, u):
        tick(t)
        sw = .16 * math.sin(lt * 1.7)
        X = lerp(-1.36, 1.36, a_)
        sag = 4 * a_ * (1 - a_)
        wd = .10 + .34 * np.sin(PI * a_) ** .6
        Y = 1.95 + sw * sag + b_ * wd
        Z = 1.45 - .72 * sag + .20 * b_ ** 2 * sag
        A.put(HM, np.column_stack([X.ravel(), Y.ravel(), Z.ravel()]))
        for i, (x, s) in enumerate(((-1.36, -1), (-1.36, 1), (1.36, -1), (1.36, 1))):
            A.pts(RP[i], [Vector((x, 1.95 + s * .09, 1.46)), Vector((x + .02 * (1 if x > 0 else -1), 1.95, 1.50)), Vector((x, 1.95, 1.55))])
        s = math.sin(lt * 1.7)
        bu(T, t, lt, b, .05, 1.88 + sw, .12, z=.62, look=(0, .2), wide=.1, brow=.4, nod=-.12, tilt=.22 + .05 * s, arms=(1.62, 2.75), blink=9)
        b.rotation_euler = (-.30, .72, .15)
        bpy.context.view_layer.update()
        GL.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.05, -.02))
        GL.rotation_euler = (0, .12 * s, 0)
        cam((lerp(-1.1, .75, ease(u)), lerp(-1.05, -.65, u), lerp(1.15, 1.45, u)), (.03, 1.9, lerp(1.05, 1.12, u)), 23, roll=lerp(-.06, .05, u) + .1 * sw)
        return {}
    return anim


def isle(loc=(0, 0, 0), s=1., n=230):
    """The island as a small model: black with green, two craters. set(b 0..1): how much the sea has eaten from the rim."""
    f = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(f, f)
    R_ = np.hypot(X * .92, Y * 1.12)
    A_ = np.arctan2(Y, X)
    E = K.empty("isl", loc)
    E.scale = (s,) * 3
    N1 = np.array([[K.fbm(a * 5, b * 5, 4, 4) for a in f] for b in f])
    rim = .80 + .07 * np.sin(3 * A_ + 1) + .04 * np.sin(7 * A_)
    H = .20 + .10 * N1 + .30 * np.exp(-((X + .22) ** 2 + (Y - .10) ** 2) / .030) - .20 * np.exp(-((X + .22) ** 2 + (Y - .10) ** 2) / .006) + .26 * np.exp(-((X - .22) ** 2 + (Y - .16) ** 2) / .026) - .17 * np.exp(-((X - .22) ** 2 + (Y - .16) ** 2) / .005)
    m = R.mat("isg", (.030, .032, .026), .8, bump=1., bscale=14, col2=(.075, .24, .045), cscale=2.4)
    o = M.sheet("is", n, n, lambda a, b: (0, 0, 0), m, E)
    BT = np.zeros_like(X)
    q = random.Random(5)
    bites = []
    for i in range(26):
        a = i * 2.4
        bites.append((a, q.uniform(.08, .14)))

    def put(b):
        r = rim.copy()
        C_ = np.ones_like(X)
        k = b * 26
        for i, (a, w_) in enumerate(bites):
            g = min(1, max(0, k - i))
            if g <= 0:
                break
            rr = np.interp(a % (2 * PI) - PI, A_[0], rim[0]) if False else .80 + .07 * math.sin(3 * a + 1) + .04 * math.sin(7 * a)
            dd = rr - .06 - .09 * (i // 9)
            cx, cy = dd * math.cos(a) / .92, dd * math.sin(a) / 1.12
            C_ = np.minimum(C_, np.clip((np.hypot(X - cx, Y - cy) - (w_ + .08) * g) / .02, 0, 1))
        edge = np.clip((r - R_) / .035, 0, 1) * C_
        q_ = np.where(R_ > r, r / np.maximum(R_, 1e-6), 1)          # everything outside the rim slides under it: no square plate
        A.put(o, np.column_stack([(X * q_).ravel(), (Y * q_).ravel(), (H * edge - .12 * (1 - edge)).ravel()]))
    put(0)
    return E, put, bites


def s_half(S, T):
    """Then you must know something; she has become half of what she was. Ziad with a model of the island on a tray: like a biscuit in tea, bite after bite is missing at the rim, until half is left; he shows it to us, sorry."""
    h, tick = ground(122, 1.55)
    z = I.ziad((-.62, 1.75, h(-.62, 1.75) + .01), .35)
    K.prim("cylinder", "tb", A.WOOD(), None, loc=(.32, 1.25, .84), radius=.66, depth=.05, vertices=80, bevel=.012)
    K.tube("tb", [(.32, 1.25, .84), (.32, 1.25, 0)], .06, A.WOOD(), None)
    K.prim("torus", "tb", I.GOLD(), None, loc=(.32, 1.25, .90), major_radius=.60, minor_radius=.035, major_segments=90)
    W_ = M.sheet("wt", 50, 50, lambda a, b: (0, 0, 0), K.pbr("sea_m", (.012, .16, .105), .06, coat=1.), None)
    f = np.linspace(-1, 1, 50)
    X, Y = np.meshgrid(f, f)
    rr = np.maximum(1e-6, np.hypot(X, Y))
    kk = np.maximum(np.abs(X), np.abs(Y)) / rr
    X, Y = X * kk * .59, Y * kk * .59
    E, put, bites = isle((.32, 1.25, .905), .52, 170)
    I.key(1.5, (0, 1.6, 1.3))

    def anim(t, lt, u):
        tick(t)
        A.put(W_, np.column_stack([(.32 + X).ravel(), (1.25 + Y).ravel(), (.905 + .008 * np.sin(X * 22 + lt * 4) + .008 * np.sin(Y * 19 - lt * 3)).ravel()]))
        put(seg(u, .30, .88))
        E.rotation_euler.z = .25 * lt
        s = math.sin(lt * 2.2)
        zi(T, t, z, (.52, -.42, 1.20 + .04 * s, -.8, .9), (-.38, -.28, 1.14 + .03 * s, -1.1, .4), ease(seg(u, .03, .2)), yaw=.35 - .5 * seg(u, .66, .8), pitch=.16 * (1 - seg(u, .66, .8)), brows=.7, blink=lt - 1.2)
        cam((lerp(.95, -.20, ease(u)), lerp(-.65, -.45, u), lerp(1.65, 1.95, u)), (lerp(.05, .06, u), 1.5, lerp(1.10, 1.08, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_edge(S, T):
    """Half?! And who took the other half? Burghi on his unicycle at the new edge: his chair, half of his desk and the door mat end in the air; a piece of ground under him cracks and falls; he paddles back."""
    I.air("lemon", 1.5)
    tick, sh = I.sea(.16, w=16)
    f = lambda x, y: (1.05 + .08 * K.fbm(x, y, 4, 4)) * (.5 + .5 * math.tanh((x + .15 - .22 * math.sin(y * 1.9)) * 9)) - .5 * (1 - (.5 + .5 * math.tanh((x + .15 - .22 * math.sin(y * 1.9)) * 9)))
    K.terrain("cl", I.LAVA(), (9, 14), 260, lambda a, b: f(a + 3.6, b + 5.5), None).location = (3.6, 5.5, 0)
    ME = I.Meadow(9000, (4, 6), 5, lambda x, y: f(x, y) if x > .15 else -2, 5, (.10, .26))
    b = I.burghi()
    D_ = I.post((.32, 2.35, 1.10), 0., lamp=False)
    HC = K.prim("cube", "mt", I.VERM(), None, loc=(-.02, 1.05, 1.11), scale=(.34, .20, .02), size=2, bevel=.01)
    CK = M.chunk(None, .34, 5, I.LAVA(), .5, 5)
    SP = W.Dots(900, (.74, .80, .58), .25, "sp")
    d = np.random.default_rng(3).random((900, 6))
    I.key(1.5, (0, 1.8, 1.6))

    def anim(t, lt, u):
        tick(t)
        ME.set(20, t)
        k = seg(u, .42, .70)
        s = math.sin(lt * 9)
        back = ease(seg(u, .45, .62))
        bu(T, t, lt, b, lerp(.02, .72, back), 1.55, lerp(-.5, .5, back), z=1.10 + .02 * abs(s) * (0 < back < 1), look=(-.8, -.8) if u < .45 else (-.7, -.2), wide=1.2, brow=.9, nod=.22 * (1 - back), tilt=lerp(-.14, .18, back) + .05 * s, arms=(2.3 + .3 * s, 2.3 - .3 * s), blink=lt - 1.0)
        CK.location = (-.22, 1.45, .92 - 2.4 * k * k)
        CK.rotation_euler = (1.5 * k, -1.8 * k, 0)
        HC.location, HC.rotation_euler = (-.02 - .35 * k, 1.05, 1.11 - 2.6 * max(0, k - .15) ** 2), (0, -1.6 * k, .1)
        g = np.clip((u - .64) * 3 - .2 * d[:, 0], 0, 1.2)
        a = 6.283 * d[:, 1]
        r = .15 + (.2 + .7 * d[:, 2]) * g
        SP.set(np.column_stack([-.45 + r * np.cos(a), 1.35 + r * np.sin(a), (1.3 + 1.4 * d[:, 3]) * g - 2.0 * g * g]), (.004 + .014 * d[:, 4] ** 2) * (g > 0) + 1e-5)
        cam((lerp(-1.6, -.7, ease(u)), lerp(-1.2, -1.0, u), lerp(1.75, 1.95, u)), (lerp(.0, .15, u), 1.9, lerp(1.45, 1.50, u)), 21, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_friend(S, T):
    """Your old friend. Ziad jerks his thumb over the shoulder; behind him, slowly, two sleepy eyes come up out of the water, then the foam."""
    tick, sh = I.sea(.16, look="lemon", k=1.5, w=16)
    M.chunk(None, 1.4, 3, I.LAVA(), .26, 5).location = (-.4, 2.0, -.24)
    z = I.ziad((-.45, 1.9, .10), .10)
    SG = I.SeaGuy((.95, 6.6, -.1), 1.0, 3.0)
    I.key(1.45, (0, 2, 1.4))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .10, .95))
        SG.act(t, .10 + .80 * k, .25, .10 * seg(u, .7, 1.), (-.8, -.3), .6)
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.44, .02, 1.40 + .03 * s, -1.4, .2), (-.38, -.28, 1.12 + .02 * s, -1.1, .4), 1., yaw=.08, pitch=.04, brows=.5, blink=lt - .8, tilt=.05)
        cam((lerp(-.95, .15, ease(u)), lerp(-1.15, -.85, u), lerp(1.45, 1.40, u)), (.10, 2.4, lerp(1.25, 1.32, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_plate(S, T):
    """The sea, very pleased with itself: it has a napkin? before it on a flat rock lies the other half of the island as a biscuit with green; it takes a bite, crumbs, wipes the foam."""
    I.air("lemon", 1.5)
    tick, sh = I.sea(.14, w=16)
    SG = I.SeaGuy((0, 5.2, -.1), 1.05, 3.0)
    PL = K.prim("cylinder", "pl", A.CREAM(), None, loc=(0, 2.7, .30), radius=1.15, depth=.07, vertices=90, bevel=.02)
    K.prim("torus", "pl", I.VERM(), None, loc=(0, 2.7, .345), major_radius=1.02, minor_radius=.02, major_segments=90)
    E, put, bites = isle((0, 2.7, .40), .85, 200)
    CR = W.Dots(900, (.055, .06, .04), .0, "cr")
    d = np.random.default_rng(3).random((900, 6))
    I.key(1.5, (0, 3, 1.4))

    def anim(t, lt, u):
        tick(t)
        c = (u * 3) % 1
        bend = math.sin(PI * min(1, c * 1.6)) ** 2
        SG.E.location = (.15 * math.sin(lt), 5.2 - .75 * bend, -.1)
        SG.act(t, .92 - .10 * bend, .25 + .55 * bend, .15 + .75 * max(0, math.sin(PI * min(1, c * 2.2))) + .12 * abs(math.sin(lt * 14)) * (c > .5), (0, -.9 + .9 * (c > .6)), .45 + .35 * (c > .6))
        put(min(.95, (int(u * 3) + seg(c, .30, .36)) * .30))
        g = np.clip((c - .32) * 2.2 - .3 * d[:, 0], 0, 1)
        a = 6.283 * d[:, 1]
        CR.set(np.column_stack([(.15 + 1.0 * g * d[:, 2]) * np.cos(a), 3.1 + (.15 + .7 * g * d[:, 2]) * np.sin(a), .75 + .9 * g * d[:, 3] - 1.6 * g * g]), (.008 + .024 * d[:, 4] ** 2) * (g > 0) * (g < .95) + 1e-5)
        cam((lerp(-1.1, .8, ease(u)), lerp(-.8, -.5, u), lerp(1.75, 1.95, u)), (0, 3.2, lerp(1.00, 1.05, u)), 21, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_you(S, T):
    """You! Give me back my island! Burghi at the water's edge shakes both fists, blows the whistle, throws his little red card? hits the wave with the barrier's stump: the wave tickles, gives him a splash on the visor."""
    tick, sh = I.sea(.16, look="lemon", k=1.5, w=16)
    M.chunk(None, 1.5, 3, I.LAVA(), .26, 5).location = (-.45, 1.9, -.26)
    b = I.burghi()
    B = I.Barrier((0, 0, 0), .75, post=False, broken=True)
    SG = I.SeaGuy((.95, 5.0, -.1), .95, 2.8)
    SP = W.Dots(1500, (.74, .80, .58), .25, "sp")
    d = np.random.default_rng(3).random((1500, 6))
    I.key(1.45, (0, 2, 1.3))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 9)
        SG.act(t, .85, .25 + .45 * seg(u, .55, .7), .12 + .35 * (u > .6) * abs(math.sin(lt * 10)), (-.8, -.4), .4)
        bu(T, t, lt, b, -.50 + .03 * s, 1.75, .75, z=.10 + .05 * abs(s), look=(.7, .3), wide=.9, brow=-1., tilt=.05 * s, nod=-.05 - .15 * (.72 < u < .85), arms=(1.6 + .5 * s, 2.0 + .3 * s), blink=lt - 1.6 if u < .7 else 9)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        B.E.location = p + Vector((-.10, -.03, -.92))
        B.E.rotation_euler = (0, 0, .5)
        B.set(1.0 + .45 * s)
        g = np.clip((u - .66) * 3.4 - .2 * d[:, 0], 0, 1.2)
        k = np.minimum(g, 1)
        SP.set(np.column_stack([.75 - 1.15 * k + .5 * (d[:, 1] - .5) * (1 + g), 3.4 - 1.9 * k + .4 * (d[:, 2] - .5), 1.0 + (.9 + .5 * d[:, 3]) * k - .9 * k * k - 1.4 * np.maximum(0, g - .8) + .3 * (d[:, 5] - .5)]), (.005 + .018 * d[:, 4] ** 2) * (g > 0) + 1e-5)
        cam((lerp(-1.2, .20, ease(u)), lerp(-1.05, -.85, u), lerp(1.10, 1.30, u)), (.03, 2.2, lerp(1.08, 1.12, u)), 23, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_pitch(S, T):
    """The sea takes every year more than a football pitch. A green pitch with lines and goals lies at the edge of the black cliff; two teams of gulls play; the sea rolls it up from one end like a carpet and carries it off; the goal keeper hops away last."""
    I.air("lemon", 1.5)
    tick, sh = I.sea(.16, w=20)
    SG = I.SeaGuy((-4.6, 6.0, -.1), 1.1, 2.8)
    K.terrain("cl", I.LAVA(), (14, 18), 200, lambda a, b: (.42 + .10 * K.fbm(a, b, 4, 4)) * (.5 + .5 * math.tanh((a + 4.6) * 3)) - .4 * (1 - (.5 + .5 * math.tanh((a + 4.6) * 3))), None).location = (3.6, 7.5, 0)
    n, m_ = 150, 60
    PI_ = M.sheet("pt", n, m_, lambda a, b: (0, 0, 0), I.GREEN(), None)
    LI = []
    for x0, y0, x1, y1 in ((0, 0, 1, 0), (0, 1, 1, 1), (0, 0, 0, 1), (1, 0, 1, 1), (.5, 0, .5, 1), (0, .28, .16, .28), (.16, .28, .16, .72), (0, .72, .16, .72), (1, .28, .84, .28), (.84, .28, .84, .72), (1, .72, .84, .72)):
        LI.append((K.tube("li", [(0, 0, 0)] * 24, .024, A.CREAM(), None), [(lerp(x0, x1, i / 23), lerp(y0, y1, i / 23)) for i in range(24)]))
    LI.append((K.tube("li", [(0, 0, 0)] * 40, .024, A.CREAM(), None), [(.5 + .095 * math.cos(i / 39 * 6.283), .5 + .15 * math.sin(i / 39 * 6.283)) for i in range(40)]))
    X0, X1, Y0, Y1 = -.95, 3.7, 3.0, 6.0
    GO = K.empty("go", (X1 - .05, 4.5, .56))
    for a, c in (((0, -.6, 0), (0, -.6, .62)), ((0, -.62, .62), (0, .62, .62)), ((0, .6, .62), (0, .6, 0))):
        K.tube("go", [a, c], .035, A.CREAM(), GO)
    q = random.Random(3)
    PG = []
    for i in range(7):
        E, WG, H, _, _ = gull_((0, 0, 0), .34)
        PG.append((E, q.uniform(.30, .95), q.uniform(.12, .88), q.uniform(0, 6)))
    BA = K.prim("ico_sphere", "ba", A.CREAM(), None, radius=.10, subdivisions=3)
    I.key(1.5, (1, 4, 1.4))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .28, .92)) * .72
        x_ = lerp(X0, X1, k)
        L_ = X1 - X0
        r = .14 + .22 * k

        def pos(a, b):
            """a along, b across: flat ahead of the roll, wound up behind it."""
            d_ = a - k
            y = lerp(Y0, Y1, b)
            if d_ >= 0:
                return lerp(X0, X1, a), y, .60 + .02
            an = -d_ * L_ / r
            rr = max(.05, r - .008 * an)
            return x_ - rr * math.sin(an), y, .60 + r - rr * math.cos(an) + .02
        gx = np.linspace(0, 1, n)
        pr = np.array([pos(a, 0) for a in gx])
        V_ = np.stack([np.stack([pr[:, 0], np.full(n, lerp(Y0, Y1, j / (m_ - 1))), pr[:, 2]], 1) for j in range(m_)], 0)
        A.put(PI_, V_.reshape(-1, 3))
        for c, P in LI:
            A.pts(c, [Vector(pos(a, b)) + Vector((0, 0, .012)) for a, b in P])
        a = ease(seg(u, .06, .28))
        SG.E.location = (lerp(-5.2, -3.1, a) + 2.2 * k, 5.2, -.1)
        SG.E.rotation_euler.z = .55
        SG.act(t, .85, .35 + .25 * a, .25 + .25 * abs(math.sin(lt * 5)), (.9, -.4), .35)
        for E, fx, fy, p in PG:
            xx = max(lerp(X0, X1, fx), x_ + .55) + .10 * math.sin(lt * 3 + p)
            E.location = (min(xx, X1 + .5), lerp(Y0, Y1, fy) + .10 * math.cos(lt * 2.4 + p), .62 + .16 + .16 * abs(math.sin(lt * 7 + p)))
            E.rotation_euler = (0, .15 * math.sin(lt * 7 + p), -PI / 2 + .6 * math.sin(lt * 1.3 + p) + (PI if u > .5 else 0))
        g = (lt * .8) % 1
        BA.location = (max(1.4, x_ + .8) + .9 * math.sin(lt * 1.3), 4.4 + .6 * math.cos(lt * 1.1), .72 + .6 * abs(math.sin(lt * 3.2)))
        BA.rotation_euler = (lt * 5, lt * 4, 0)
        cam((lerp(-1.5, .8, ease(u)), lerp(-1.1, -.7, u), lerp(2.3, 2.6, u)), (lerp(.05, .55, u), 4.4, lerp(.85, .80, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def gull_(loc=(0, 0, 0), s=.4):
    """A small standing gull with folded wings."""
    E, WG, H, SE, P = G13.gull(loc, s)
    G13.fold(WG)
    for q in (-1, 1):
        K.tube("gl", [(q * .10, .05, -.24), (q * .10, .02, -.46)], .018, bpy.data.materials["gbo"], E)
    return E, WG, H, SE, P


def s_worry(S, T):
    """And will she vanish like her sisters? Burghi holds the model island in both claws close to the heart; three grey little ghost islands float by behind him with shut eyes."""
    h, tick = ground(123, 1.35, "sea")
    b = I.burghi()
    E, put, _ = isle((0, 0, 0), .30, 120)
    put(.72)
    gm = K.pbr("gho", (.55, .66, .46), .5, alpha=.45, emit=(.40, .55, .32), es=.35)
    GH = [I.Baby((0, 0, 0), .62, None, gm) for _ in range(3)]
    I.key(1.4, (0, 1, 1.2))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.2)
        bu(T, t, lt, b, .02, 1.10, .05 * s, z=h(0, 1.1) + .03, look=(-.1, -.7) if u < .55 else (-.1, .3), wide=.9, brow=1., nod=.16 * (u < .55), tilt=.12 * s, arms=(1.62, 1.62), blink=lt - 1.4)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        E.location, E.rotation_euler = (a + c) / 2 + Vector((0, -.14, .04)), (.35, 0, .3 * lt)
        for i, g in enumerate(GH):
            g.E.location = (lerp(-2.6, 2.4, (u * .7 + i * .33) % 1), 3.4 + .5 * i, 1.55 + .20 * math.sin(lt * 1.6 + i * 2))
            g.act(lt, (0, -.6), .12, .2)
            g.E.rotation_euler = (0, .12 * math.sin(lt * 1.3 + i), 0)
        cam((lerp(-.75, .50, ease(u)), lerp(-1.0, -.78, u), lerp(1.40, 1.25, u)), (.02, 1.3, lerp(1.10, 1.14, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_heart(S, T):
    """Her heart is of strong rock; perhaps she stays hundreds of years. The island cut open: outside dark ash that crumbles in the surf; inside a big golden-brown heart of rock, warm, beating; the waves run against it and break."""
    I.air("sea", 1.6)
    tick, sh = I.sea(.16, w=16, y0=3.25)
    n = 150
    x = np.linspace(-6, 6, n)
    Y0 = 3.2
    CK = M.sheet("ck", n, 24, lambda a, b: (0, 0, 0), R.mat("ash", (.075, .070, .055), .95, bump=1., bscale=16, col2=(.040, .040, .032), cscale=4), None)
    TP = M.sheet("tp", n, 30, lambda a, b: (0, 0, 0), I.GREEN(), None)
    WF = M.sheet("wf", n, 14, lambda a, b: (0, 0, 0), K.pbr("wtr", (.015, .16, .105), .06, coat=1., bump=.2), None)
    v, k_ = [], 90
    HT = K.empty("ht", (0, Y0 - .10, .98))
    for j in range(24):
        for i in range(k_):
            a = 2 * PI * i / k_
            r = math.sin(j / 23 * PI / 2) ** .8 if j else .001
            hx, hz = 16 * math.sin(a) ** 3 / 17, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17
            v.append((hx * r * .80, -.30 * math.sqrt(max(0, 1 - r * r)) + .02 * K.fbm(hx * r * 5, hz * r * 5, 3, 4), hz * r * .80))
    K.mesh("ht", v, [(j * k_ + i, j * k_ + (i + 1) % k_, (j + 1) * k_ + (i + 1) % k_, (j + 1) * k_ + i) for j in range(23) for i in range(k_)], R.mat("hrt", (.62, .27, .05), .45, bump=1.1, bscale=7, col2=(.36, .13, .025), cscale=2., coat=.3), HT)
    l = K.light("POINT", (0, Y0 - .9, 1.2), 14, (1, .52, .14), .3)
    SP = W.Dots(3200, (.76, .82, .60), .25, "sp")
    d = np.random.default_rng(3).random((3200, 6))
    K.terrain("fl", I.LAVA(), (60, 20), 100, lambda a, b: -.02 + .2 * K.fbm(a * .4, b * .4, 4, 4), None).location = (0, 2, -1.75)
    I.key(1.45, (0, 3, 1.4))
    r_ = np.linspace(0, 1, 24)

    def anim(t, lt, u):
        tick(t)
        e = ease(seg(u, .08, .85))
        w_ = lerp(2.75, 1.50, e)
        prof = 1.9 * np.exp(-(np.abs(x) / w_) ** 5) + .12 * np.exp(-((np.abs(x) - .5) / .25) ** 2) - .25 + .05 * np.sin(x * 6) * (np.abs(x) < w_)
        A.put(CK, np.stack([np.tile(x, 24), np.full(n * 24, Y0), (r_[:, None] * prof[None] - 1.7 * (1 - r_[:, None])).ravel()], 1))
        yy = Y0 + 3.2 * np.linspace(0, 1, 30)
        A.put(TP, np.stack([np.tile(x, 30), np.repeat(yy, n), (prof[None, :] - .02 * (yy[:, None] - Y0) ** 2 + .03 * np.sin(x[None, :] * 9 + yy[:, None] * 7)).ravel()], 1))
        W2 = np.array([sh(a, Y0 + .05, t) for a in x]) + .10
        q = np.linspace(0, 1, 14)
        A.put(WF, np.stack([np.tile(x, 14), np.full(n * 14, Y0 + .015), (q[:, None] * W2[None] - 1.7 * (1 - q[:, None])).ravel()], 1))
        b_ = 1 + .05 * max(0, math.sin(lt * 5.2)) ** 3 + .03 * max(0, math.sin(lt * 5.2 - .9)) ** 3
        HT.scale = (b_,) * 3
        l.data.energy = 14 * (1 + 1.4 * (b_ - 1) / .05)
        P, Z = [], []
        for j, s in enumerate((-1, 1)):
            q = d[j * 1600:(j + 1) * 1600]
            g = (q[:, 0] + lt * .75 + .5 * j) % 1
            P.append(np.column_stack([s * (w_ * .98 + .15 + (.1 + .8 * q[:, 2]) * g), Y0 - .15 - .5 * q[:, 1], .1 + (1.5 + 1.8 * q[:, 3]) * g - 2.7 * g * g]))
            Z.append((.004 + .016 * q[:, 4] ** 2) * np.minimum(1, (1 - g) * 4) + 1e-5)
        SP.set(np.concatenate(P), np.concatenate(Z))
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-1.2, -.6, u), lerp(1.35, 1.55, u)), (lerp(-.05, .05, u), 3.2, lerp(.95, 1.02, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_both(S, T):
    """She gets smaller every day, and grows in life! Burghi understands: he holds up a big old scale of sand and leaf; in the left hand a shrinking stone, in the right a sprout that grows; one goes down, one up."""
    h, tick = ground(124, 1.55)
    b = I.burghi()
    ST = M.chunk(None, .17, 5, I.LAVA(), .8, 5)
    E, lv = I.sprout((0, 0, 0), 1.2, None, True)
    PF = I.Puffin((.95, 1.9, h(.95, 1.9)), -.5, 1.2)
    I.key(1.5, (0, 1.2, 1.2))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .10, .90))
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, 0, 1.15, .04 * s, z=h(0, 1.15) + .03, look=(lerp(-.8, .8, seg(u, .42, .55)), .1), wide=lerp(.4, 1.0, k), brow=lerp(.9, .3, k), tilt=lerp(-.12, .12, k), nod=0, arms=(lerp(2.05, 1.35, k), lerp(1.35, 2.15, k)), blink=lt - 1.5)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        ST.location, ST.scale, ST.rotation_euler = a + Vector((-.02, -.05, .10)), (lerp(1, .35, k),) * 3, (0, 0, lt)
        E.location, E.scale, E.rotation_euler = c + Vector((.02, -.05, .03)), (1.2 * lerp(.15, 1.0, k),) * 3, (0, .06 * s, lt * .4)
        PF.act(t, (.8 if u > .5 else -.2, .3), .5 * (u > .8) * abs(math.sin(lt * 9)), .5)
        cam((lerp(.70, -.50, ease(u)), lerp(-1.05, -.82, u), lerp(1.15, 1.28, u)), (.05, 1.3, lerp(1.10, 1.16, u)), 23, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_seals(S, T):
    """The seals came and gave birth here. Quiet morning on the black beach: a mother seal, beside her a round golden pup; it yawns, puts a flipper on her; foam runs up; far behind Ziad walks on tiptoe with a finger on the lips."""
    h = I.lava(look="lemon", k=1.55, seed=125, amp=.05, clear=2.2, stones=30)
    S1 = I.Seal((-.45, 1.75, h(-.45, 1.75)), .75, 1.25)
    S2 = I.Seal((.45, 1.35, h(.45, 1.35)), -.20, .80, True)
    S3_ = [I.Seal((x, y, h(x, y)), r, s) for x, y, r, s in ((1.9, 4.6, -.5, 1.2), (-2.4, 5.2, .9, 1.3), (.8, 6.2, .2, 1.2))]
    z = I.ziad((-1.55, 4.2, h(-1.55, 4.2)), .55)
    tickm = I.Meadow(9000, (0, 11), 7, h, 5, (.10, .28))
    I.key(1.5, (0, 1.8, .8))

    def anim(t, lt, u):
        tickm.set(20, t)
        k = math.sin(PI * seg(u, .30, .60))
        S1.act(t, (.45, -.4 + .2 * math.sin(lt)), .15 + .1 * math.sin(lt * .9), 0)
        S2.act(t + 1, (-.5 * seg(u, .55, .75), .2), .35 * k + .45 * seg(u, .55, .75), 1.0 * k)
        for i, s_ in enumerate(S3_):
            s_.act(t + i * 2, (.3 * math.sin(lt * .7 + i), 0), .3 + .3 * math.sin(lt * .8 + i))
        s = math.sin(lt * 2.6)
        z.location.x = lerp(-1.75, -1.25, u)
        zi(T, t, z, (.05, -.25, 1.52 + .005 * s, -1.3, .1), (-.42, -.20, 1.16 + .04 * s, -1.2, .6), 1., yaw=-.2, pitch=.1, brows=.7, blink=lt - 1.6, tilt=.05 * s)
        cam((lerp(-1.0, .65, ease(u)), lerp(-.95, -.55, u), lerp(.72, .92, u)), (.02, 1.9, lerp(.52, .58, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nests(S, T):
    """Then I will guard her... a ledge full of nests: gulls sit on the eggs, one egg cracks and a fluffy yellow-grey chick looks out right into Burghi's face; he salutes with one claw, very softly."""
    h, tick = ground(126, 1.55, clear=2)
    b = I.burghi()
    N1 = I.nest((-.42, .85, h(-.42, .85) + .06), .30, 2, None, 2)
    RK = M.chunk(None, .50, 4, I.LAVA(), .62, 5)
    RK.location = (-.42, .92, -.14)
    CHK = K.empty("ck", (-.42, .85, h(-.42, .85) + .13))
    m = R.mat("chf", (.55, .44, .18), 1., bump=1., bscale=60, col2=(.24, .20, .10), cscale=12)
    K.prim("uv_sphere", "ck", m, CHK, loc=(0, 0, .08), scale=(.085, .09, .085), segments=36, ring_count=22)
    HC = K.empty("hc", (0, -.01, .18), CHK)
    K.prim("uv_sphere", "ck", m, HC, scale=(.068, .068, .064), segments=34, ring_count=20)
    for q in (-1, 1):
        K.prim("uv_sphere", "ck", A.BLACK(), HC, loc=(q * .032, -.055, .012), scale=(.013, .010, .016), segments=18, ring_count=12)
    BU_ = K.prim("cone", "ck", R.mat("ckb", (.12, .09, .05), .5), HC, loc=(0, -.075, -.008), rot=(PI / 2, 0, 0), radius1=.016, radius2=.003, depth=.045, vertices=12)
    SHL = V.lathe("sh", [(.0, .115), (.05, .10), (.072, .06), (.075, .035)], R.mat("i_eg", (.36, .36, .17), .6), None, n=30)
    GS = [gull_((x, y, h(x, y) + .20), .42) for x, y in ((-1.35, 2.3), (1.25, 2.1), (1.7, 3.2), (-.4, 3.4))]
    for (E, *_), (x, y) in zip(GS, ((-1.35, 2.3), (1.25, 2.1), (1.7, 3.2), (-.4, 3.4))):
        I.nest((x, y, h(x, y) + .04), .27, int(x * 10) + 50, None, 0)
    I.key(1.45, (0, 1.1, 1.0))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.2)
        k = ease(seg(u, .18, .42))
        CHK.scale = (max(.01, lerp(.75, 1.15, k)),) * 3
        CHK.location.z = h(-.42, .85) + lerp(.0, .12, k)
        HC.rotation_euler = (-.25, .10 * math.sin(lt * 4), .55 * seg(u, .5, .6))
        BU_.scale.z = 1 + .5 * abs(math.sin(lt * 13)) * (u > .45)
        SHL.location = (-.42 + .02 * s, .845, h(-.42, .85) + lerp(.16, .435, k))
        SHL.rotation_euler = (0, .25 * k + .05 * s, 0)
        for i, (E, WG, H, SE, P) in enumerate(GS):
            H.rotation_euler.z = .5 * math.sin(lt * 1.1 + i * 2)
            E.rotation_euler.z = .3 * (i - 1.5)
        bu(T, t, lt, b, .26, 1.32, -.62, z=h(.26, 1.3) + .03, look=(-.6, -.7), wide=.9, brow=.6, nod=.24, tilt=.06 * s, arms=(1.2, lerp(1.0, 2.62, ease(seg(u, .62, .78)))), blink=lt - 1.3)
        cam((lerp(-1.05, .25, ease(u)), lerp(-1.25, -1.05, u), lerp(1.05, 1.18, u)), (-.06, 1.1, lerp(.74, .78, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_guard(S, T):
    """To the last stone! Wide, evening gold: the officer small on the highest rock of the green-black island with the short barrier as a lance; the camera draws back over the sea; the wave tips its foam like a hat."""
    I.air("lemon", 1.6)
    tick, sh = I.sea(.16, w=26, y0=-6)
    f = lambda x, y: (1.55 * math.exp(-(x * x + (y - 7) ** 2) / 2.2) + .9 * math.exp(-((x + 1.9) ** 2 + (y - 7.6) ** 2) / 1.6) + .8 * math.exp(-((x - 2.1) ** 2 + (y - 7.4) ** 2) / 1.9) + .55 * math.exp(-((x / 3.4) ** 2 + ((y - 7) / 2.4) ** 2) ** 2) + .22 * K.fbm(x * 1.1, y * 1.1, 4, 5) * math.exp(-((x / 3.4) ** 2 + ((y - 7) / 2.4) ** 2)) - .35)
    K.terrain("is", I.LAVA(), (11, 9), 280, lambda a, b: f(a, b + 7), None).location = (0, 7, 0)
    ME = I.Meadow(14000, (0, 7), 3.4, lambda x, y: f(x, y) if .22 < f(x, y) < 1.05 else -3, 5, (.06, .16))
    b = I.burghi()
    b.scale = (.62,) * 3
    B = I.Barrier((0, 0, 0), .9, post=False, broken=True)
    G = I.Gulls(16, I.circle(16, (0, 7, 3.3), (1.5, 4), .8, .5, 6), .8)
    SG = I.SeaGuy((-3.4, 5.6, -.1), .62, 2.4)
    I.key(1.55, (0, 6, 1.8))
    zt = f(0, 6.95)

    def anim(t, lt, u):
        tick(t)
        ME.set(9, t)
        G.act(lt)
        s = math.sin(lt * 2)
        bu(T, t, lt, b, 0, 6.85, -.10, z=zt + .01, look=(-.3, .1), wide=.3, brow=-.5, tilt=.03 * s, arms=(1.6, 2.62), blink=lt - 1.0)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        B.E.location, B.E.scale = p + Vector((0, -.02, -.92 - .30)), (1, 1, 1)
        B.set(PI / 2 - .04 * s)
        SG.E.rotation_euler.z = .4
        SG.act(t, .75, .25 + .30 * math.sin(PI * seg(u, .4, .9)), .10, (.8, .3), .5)
        cam((lerp(.3, -1.2, ease(u)), lerp(4.3, 1.2, ease(u)), lerp(zt + .55, 1.95, ease(u))), (lerp(0, -.2, u), 7, lerp(zt + .55, 1.35, ease(u))), 22, roll=lerp(.05, -.03, u))
        return {}
    return anim
