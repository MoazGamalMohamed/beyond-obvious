"""FILM 19, scene 6: a river of fire.

Lines: 0 B where do we find a shield for an island? This size does not exist! | 1 Z in spring she grew until she kept the water from reaching the fire | 2 B so the explosions stopped! | 3 Z yes; and a red river began to flow quietly | 4 B quietly?! It is eating the barrier! | 5 Z this is the shield! The river cools and becomes strong rock above the ash | (a wave breaks) 6 B haha! The teeth of the sea are broken! |
7 Z and the race went on for more than three years | 8 B and who won? Say it quickly! | 9 Z this time... the fire won.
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
SOURCES = [(1, 1, "Environment Agency of Iceland"), (3, 3, "Environment Agency of Iceland"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_tailor)), dict(t0=w(1) - .3, f=live(s_plug)), dict(t0=w(2) - .3, f=live(s_hush)), dict(t0=w(3) - .3, f=live(s_river)), dict(t0=w(4) - .3, f=live(s_eat)), dict(t0=w(5) - .3, f=live(s_armour)),
            dict(t0=e(5) + .25, f=live(s_teeth)), dict(t0=w(6) - .3, f=live(s_dance)), dict(t0=w(7) - .3, f=live(s_rope)), dict(t0=w(8) - .3, f=live(s_mike)), dict(t0=w(9) - .3, f=live(s_medal))]


def ribbon(name, m, path, w, n=90, k=16, seed=2):
    """A river lying on a path [(x, y, z)]: returns set(part 0..1, t) = how far it has come."""
    P = np.array(path, float)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    o = M.sheet(name, k, n, lambda a, b: (0, 0, 0), m, None)
    q = np.linspace(-1, 1, k)

    def put(part, t):
        d = np.linspace(0, s[-1] * max(.01, part), n)
        X = np.stack([np.interp(d, s, P[:, i]) for i in range(3)], 1)
        G = np.gradient(X, axis=0)
        G /= np.linalg.norm(G[:, :2], axis=1)[:, None] + 1e-6
        W_ = w * (1 + .30 * np.sin(d * 1.7 + seed) + .16 * np.sin(d * 4.1)) * np.sqrt(np.clip((d[-1] - d) / (w * 1.5), 0, 1) + 1e-4)
        V_ = np.zeros((n, k, 3))
        for j in range(k):
            V_[:, j, 0] = X[:, 0] - G[:, 1] * q[j] * W_
            V_[:, j, 1] = X[:, 1] + G[:, 0] * q[j] * W_
            V_[:, j, 2] = X[:, 2] + .30 * w * (1 - q[j] ** 4) * np.sqrt(np.clip((d[-1] - d) / w, 0, 1)) - .05 + .02 * np.sin(d * 5 - t * 1.2 + j)
        A.put(o, V_.reshape(-1, 3))
        return X[-1]
    return put


def s_tailor(S, T):
    """Where do we find a shield for an island? Burghi as a tailor: he lays the tape round the island and holds a knight's shield on her: it covers one eye. She squints at it."""
    tick, h = I.sea(.16, look="storm", k=2.1, w=14)
    BY = I.Baby((.80, 3.3, -.15), 1.9)
    M.chunk(None, 1.3, 3, I.LAVA(), .30, 5).location = (-.85, 2.3, -.25)
    b = I.burghi()
    SH = K.empty("shd", (0, 0, 0))
    v, n = [], 24
    for j in range(n):
        f = j / (n - 1)
        r = .25 * (1 if f < .45 else math.cos((f - .45) / .55 * PI / 2) ** .8) + .002
        for i in range(13):
            q = i / 6 - 1
            v.append((q * r, -.07 * (1 - q * q) - .02, .30 - .66 * f))
    K.mesh("shd", v, [(j * 13 + i, j * 13 + i + 1, (j + 1) * 13 + i + 1, (j + 1) * 13 + i) for j in range(n - 1) for i in range(12)], A.STEEL(), SH).modifiers.new("t", "SOLIDIFY").thickness = .02
    for i in range(3):
        K.tube("shd", [(-.20 + .02 * i, -.045, .20 - .15 * i), (0, -.105, .10 - .15 * i), (.20 - .02 * i, -.045, .20 - .15 * i)], .020, (I.VERM, I.OFFI, I.VERM)[i](), SH)
    K.prim("uv_sphere", "shd", I.GOLD(), SH, loc=(0, -.10, .22), scale=(.045, .03, .045), segments=30, ring_count=16)
    tp = [(.8 + 1.02 * math.cos(a) * 1.0, 3.3 + 1.02 * math.sin(a), .56 + .04 * math.sin(3 * a)) for a in [PI * (.95 + 1.1 * i / 40) for i in range(41)]]
    TP = K.tube("tp", tp, .020, I.YEL(), None)
    I.key(1.45, (0, 2.5, 1.1))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .12, .32))
        BY.act(lt, (lerp(-.9, -.35, k), lerp(.2, -.2, k)), lerp(1., .75, k), .15)
        bu(T, t, lt, b, -.62, 2.25, .80, z=.10, look=(.6, .1) if u < .6 else (-.5, .05), wide=.35, brow=.6, nod=.03, tilt=.06 * math.sin(lt * 2.5), arms=(1.1 + .7 * seg(u, .6, .7), lerp(1.3, 1.62, k)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        SH.location, SH.rotation_euler = p + Vector((.10, -.05, .02 + .03 * math.sin(lt * 3))), (.1, .12 * math.sin(lt * 2.2), .15)
        cam((lerp(-1.0, .75, ease(u)), lerp(-.95, -.65, u), lerp(1.1, 1.3, u)), (.06, 2.6, lerp(1.0, 1.08, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_plug(S, T):
    """In spring she grew until she kept the water from reaching the fire. The island cut open like a cake: the red pipe, the green sea on both sides; it runs in over the rim and hisses; the rim grows up; the sea pushes in vain."""
    I.air("sea", 1.6)
    n = 150
    x = np.linspace(-4.2, 4.2, n)
    CK = M.sheet("ck", n, 24, lambda a, b: (0, 0, 0), I.TUFF(), None)
    TOPS = M.sheet("ct", n, 30, lambda a, b: (0, 0, 0), I.LAVA(), None)
    m, run = I.flow("fpl", 3.0, 1.2)
    PI_ = M.sheet("pp", 20, 60, lambda a, b: (0, 0, 0), m, None)
    WT = [M.sheet("wt", 40, 24, lambda a, b: (0, 0, 0), K.pbr("wtr", (.015, .16, .105), .06, coat=1., alpha=.88, bump=.2), None) for _ in range(2)]
    WP = [M.sheet("wp", 40, 40, lambda a, b: (0, 0, 0), K.pbr("wtr2", (.015, .16, .105), .06, coat=1., bump=.3), None) for _ in range(2)]
    ST = W.Dots(5000, (.62, .60, .42), .2, "stp")
    d = np.random.default_rng(3).random((5000, 6))
    K.terrain("fl", I.LAVA(), (60, 40), 120, lambda a, b: -.02 + .22 * K.fbm(a * .4, b * .4, 4, 4), None).location = (0, 12, -.45)
    K.light("POINT", (0, 2.0, 1.7), 90, (1, .34, .06), .3)
    I.key(1.45, (0, 3, 1.4))
    Y0 = 3.2

    def anim(t, lt, u):
        run((0, 0, -lt * .5), .25)
        g = ease(seg(u, .10, .66))
        H = lerp(1.05, 2.05, g)
        prof = lambda q: np.maximum(0, H * np.exp(-(q / 1.75) ** 2) - (.55 + .3 * g) * np.exp(-(q / .42) ** 2)) + .10
        wl = 1.15
        r = np.linspace(0, 1, 24)
        Z = prof(x)
        A.put(CK, np.stack([np.tile(x, 24), np.full(n * 24, Y0), (r[:, None] * Z[None, :] - .4 * (1 - r[:, None])).ravel()], 1))
        dp = np.linspace(0, 1, 30)
        yy = Y0 + 2.6 * dp[:, None] ** 1.1
        zz = np.stack([np.maximum(.02, prof(np.sqrt(x * x + ((yy[j] - Y0) * 1.0) ** 2) * np.sign(x + 1e-6))) for j in range(30)])
        zz += .05 * np.sin(x * 7 + 3)[None, :] * np.sin(yy * 5)
        A.put(TOPS, np.stack([np.tile(x, 30), np.repeat(yy[:, 0], n), zz.ravel() + .01], 1))
        q = np.linspace(-1, 1, 20)
        zz = np.linspace(-.4, float(prof(np.array([0.]))[0]) + .12 + .04 * math.sin(lt * 5), 60)
        wd = .17 + .05 * np.sin(zz * 5 - lt * 2) + .24 * np.clip((zz - zz[-1] + .30) / .3, 0, 1)
        A.put(PI_, np.stack([(q[None, :] * wd[:, None]).ravel(), np.full(1200, Y0 - .012), np.repeat(zz, 20)], 1))
        push = .10 * max(0, math.sin(lt * 3.2)) * g
        for i, s in enumerate((-1, 1)):
            a = np.linspace(.42, 4.2, 40)
            surf = wl + .035 * np.sin(a * 5 + lt * 4 * s) + push * np.exp(-((a - 2.0) / .5) ** 2)
            lo = np.minimum(prof(a), surf)
            lo = np.where((a < .75) & (prof(a) < surf) & (H > 1.6), surf, lo)          # no water inside the ring once she is tall
            A.put(WT[i], np.stack([np.tile(a * s, 24), np.full(960, Y0 - .004), (lo[None, :] + (surf - lo)[None, :] * r[:, None]).ravel()], 1))
            yy2 = Y0 + 9 * np.linspace(0, 1, 40) ** 1.4
            A.put(WP[i], np.stack([np.tile((a + (a - .42) * 1.6 * (a > 2.4) * 0) * s, 40), np.repeat(yy2, 40), np.tile(surf, 40) + .03 * np.sin(np.repeat(yy2, 40) * 3 + lt * 2) - .002], 1))
        k = 1 - ease(seg(u, .34, .60))
        gg = (d[:, 0] + lt * .55) % 1
        an = 6.283 * d[:, 1]
        ST.set(np.column_stack([(.25 + 1.1 * gg) * np.cos(an) * d[:, 2], Y0 + .1 + (.2 + .9 * gg) * np.sin(an) * d[:, 2], H * .75 + 2.6 * gg]), k * (.010 + .055 * gg) * (1 - gg) * (.3 + d[:, 3]) + 1e-5)
        cam((lerp(-1.7, 1.3, ease(u)), lerp(-1.7, -1.3, u), lerp(1.7, 2.2, u)), (lerp(-.1, .1, u), 3.4, lerp(1.10, 1.30, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hush(S, T):
    """So the explosions stopped! Burghi crouches with both hands on his ears; silence; he opens one eye; behind him the island lets out one last smoke ring, politely."""
    h = I.lava(look="lemon", k=1.35, seed=61, clear=2)
    BY = I.Baby((.95, 4.2, h(.95, 4.2) - .1), 1.75)
    b = I.burghi()
    RG = W.Dots(3000, (.30, .26, .17), .05, "rg")
    d = np.random.default_rng(3).random((3000, 4))
    I.key(1.4, (0, 2, 1.2))

    def anim(t, lt, u):
        k = seg(u, .30, .48)
        BY.act(lt, (-.4, .3 - .6 * k), 1., .8 * math.exp(-((u - .42) / .08) ** 2), 0)
        bu(T, t, lt, b, -.42, 1.45, .10 + .5 * seg(u, .62, .75), z=h(-.4, 1.45) - .02, look=(-.8 + 1.5 * k, .2), wide=1.1 - .8 * k, brow=.9 * (1 - k), tilt=.05 * math.sin(lt * 22) * (1 - k), nod=.08 * (1 - k), arms=(lerp(2.75, 1.9, seg(u, .52, .66)), lerp(2.75, 1.9, seg(u, .52, .66))), blink=lt - .6)
        g = seg(u, .38, 1.0) * 1.2
        a = 6.283 * d[:, 0]
        R_ = .26 + .75 * g
        c = 6.283 * d[:, 1] + lt * 3
        r = (.05 + .10 * g) * np.sqrt(d[:, 2])
        RG.set(np.column_stack([.95 + (R_ + r * np.cos(c)) * np.cos(a), 4.2 + (R_ + r * np.cos(c)) * np.sin(a), 1.55 + 1.35 * g + r * np.sin(c)]), (.008 + .014 * d[:, 3]) * (g > 0) * min(1, (1.25 - g) * 3) + 1e-5)
        cam((lerp(-1.1, .55, ease(u)), lerp(-1.35, -1.05, u), lerp(.95, 1.25, u)), (.12, 2.6, lerp(1.10, 1.38, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_river(S, T):
    """A red river began to flow quietly. Night; the lake of lava in the crater overflows; the river winds down black slopes in calm bends; where it meets the sea a white cloud stands. Two small figures on a rock."""
    I.air("fire", 1.7)
    f = lambda x, y: 4.2 * math.exp(-((x + 2.5) ** 2 + (y - 15) ** 2) / 22) - 1.9 * math.exp(-((x + 2.5) ** 2 + (y - 14.6) ** 2) / 1.8) + .30 * K.fbm(x * .5, y * .5, 5, 5) - .03 * max(0, x - 1) ** 2 * .6
    K.terrain("lv", I.LAVA(), (46, 40), 260, lambda a, b: f(a, b + 14), None).location = (0, 14, 0)
    m, run = I.flow("frv", 1.5, 1.35)
    P = []
    for i in range(60):
        q = i / 59
        x, y = -2.3 + 5.2 * q + .95 * math.sin(q * 11), 13.2 - 10.0 * q
        P.append((x, y, f(x, y) + .06))
    put = ribbon("rv", m, P, .52, 160)
    LK = K.prim("cylinder", "lk", m, None, loc=(-2.5, 14.5, f(-2.5, 14.5) + 1.25), radius=1.35, depth=.02, vertices=60)
    tick, _ = I.sea(.10, w=9, y0=-6, col=(.010, .060, .045))
    for q in range(6):
        i = 5 + 10 * q
        K.light("AREA", (P[i][0], P[i][1], P[i][2] + .9), 60, (1, .32, .05), 1.2, P[i]).visible_glossy = False
    SM = W.Dots(5200, (.50, .36, .20), .14, "sm")
    d = np.random.default_rng(3).random((5200, 5))
    zz = I.ziad((-2.05, 3.7, f(-2.05, 3.7)), PI - .6)
    b = I.burghi()
    K.light("AREA", (-3, -1, 5), 300, (.5, 1, .74), 2, (-2, 4, 1)).visible_glossy = False
    ST = R.stars(300, 11, (60, 90), True)

    def anim(t, lt, u):
        tick(t)
        run((-.05 * lt, .22 * lt, 0), .42)
        e = put(lerp(.45, 1., ease(seg(u, 0, .75))), t)
        k = seg(u, .55, .85)
        g = (d[:, 0] + lt * .22) % 1
        a = 6.283 * d[:, 1]
        SM.set(np.column_stack([P[-1][0] + (.3 + 1.0 * g) * np.cos(a) * d[:, 2] + .6 * g, P[-1][1] + .1 + (.2 + .6 * g) * np.sin(a) * d[:, 2], P[-1][2] + 2.6 * g]), k * (.010 + .045 * g) * (1 - g) * (.3 + d[:, 3]) + 1e-5)
        zi(T, t, zz, None, (-.40, -.26, 1.16, -1.2, .3), 1., yaw=.2, blink=9)
        bu(T, t, lt, b, -1.35, 3.6, PI - .5, z=f(-1.35, 3.6) + .02, look=(.2, .3), wide=.6, arms=(1.1, 1.1), blink=9)
        cam((lerp(-1.9, 1.0, ease(u)), lerp(-3.0, -1.8, u), lerp(3.2, 2.5, u)), (lerp(-.4, .2, u), 9, lerp(1.55, 1.35, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_eat(S, T):
    """Quietly?! It is eating the barrier! The front of the lava, black plates and red seams, has the pole in its mouth and pulls; Burghi pulls the other end; flames; the pole gets shorter."""
    h = I.lava(look="fire", k=2.1, seed=62, clear=2.5)
    m, run = I.flow("fet", 2.6, 1.35)
    F = K.terrain("ft", m, (5.0, 4.4), 170, lambda x, y: 1.02 * max(0, 1 - (abs(x) / 2.45) ** 3) ** .5 * max(0, 1 - (abs(y) / 2.15) ** 3) ** .5 + .16 * K.fbm(x * 1.3, y * 1.3, 4, 4) - .12, None)
    b = I.burghi()
    B = I.Barrier((0, 0, 0), 1.9, post=False)
    FL = W.Dots(5000, (1, .13, .004), 1.25, "fl")
    d = np.random.default_rng(3).random((5000, 5))
    K.light("POINT", (1.0, 1.0, 1.5), 60, (1, .34, .06), .3)
    K.light("AREA", (-2, -1.5, 3), 190, (.70, 1, .80), 1.5, (-.6, 1.2, 1)).visible_glossy = False

    def anim(t, lt, u):
        run((.25 * lt, 0, 0), .32)
        s = math.sin(lt * 7)
        F.location = (lerp(3.45, 2.75, u) + .03 * s, 1.9, h(1.4, 1.6))
        x = lerp(-.62, -.42, u) + .05 * s
        bu(T, t, lt, b, x, 1.30, .75, z=h(x, 1.3) + .02, look=(.8, -.1), wide=1.2, brow=-.8, tilt=-.20 + .06 * s, arms=(1.45, 1.75), blink=lt - 1.4)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        L_ = Vector((F.location.x - 2.02, 1.35, .72)) - p
        B.E.location = p - L_.normalized() * .22 - Vector((0, 0, .92))
        B.E.rotation_euler.z = math.atan2(L_.y, L_.x)
        B.set(math.atan2(L_.z, math.hypot(L_.x, L_.y)))
        e = p + L_ * .93
        g = (d[:, 0] + lt * 1.5) % 1
        a = 6.283 * d[:, 1]
        FL.set(np.column_stack([e.x + .16 * np.cos(a) * d[:, 2] * (1 - g) - .10 * (d[:, 3] - .3), e.y + .10 * np.sin(a) * (1 - g), e.z + .75 * g * d[:, 3] + .02]), (.004 + .010 * d[:, 4]) * (1 - g) + 1e-5)
        cam((lerp(-.9, .35, ease(u)), lerp(-1.45, -1.2, u), lerp(1.25, 1.1, u)), (.18, 1.4, lerp(.92, .95, u)), 24, roll=lerp(-.07, .08, u))
        return {}
    return anim


def s_armour(S, T):
    """This is the shield! The river cools and becomes strong rock above the ash. The red coat runs down over the little island and goes black; it is a knight's helmet with rivets and a crest; she tries a fierce look. Ziad presents her."""
    tick, sh = I.sea(.16, look="storm", k=2.0, w=14)
    BY = I.Baby((.75, 3.3, -.15), 1.75, m=I.TUFF())
    m, run = I.flow("fhl", 3.2, 1.3)
    HL = I.helmet(BY.E, m)
    CT = K.terrain("ct", m, (3.5, 3.1), 170, lambda x, y: 1.12 * math.exp(-(math.hypot(x, y) / .62) ** 2) - .42 * math.exp(-(math.hypot(x, y) / .19) ** 2) + .16 * K.fbm(x * 2.4, y * 2.4, 3, 5) * min(1, math.hypot(x, y) / .5) - .05 + (.035 if not (abs(x) < .40 and y < -.18 and y > -.75) else -.06), BY.E)
    M.chunk(None, 1.4, 3, I.LAVA(), .30, 5).location = (-.75, 2.1, -.10)
    z = I.ziad((-.72, 2.0, .28), .35)
    W_ = W.Dots(2200, (.55, .52, .36), .15, "stt")
    d = np.random.default_rng(3).random((2200, 5))
    I.key(1.45, (0, 2.5, 1.2))
    K.light("POINT", (.75, 2.3, 1.9), 22, (1, .34, .06), .3)

    def anim(t, lt, u):
        tick(t)
        c = ease(seg(u, .22, .72))
        run((0, .12 * lt * (1 - c), 0), c)
        HL.location.z = lerp(1.5, 0, ease(seg(u, .02, .22)))
        CT.location.z = lerp(-.4, 0, ease(seg(u, .0, .15)))
        BY.act(lt, (-.7, .2) if u < .72 else (0, -.05), 1.0 if u < .74 else .62, .3 * (u < .5))
        s = math.sin(lt * 2.3)
        g = z.matrix_basis.inverted() @ Vector((.02, 2.35, 1.45))
        zi(T, t, z, (g.x, g.y, g.z + .04 * s, -1.4, .6), (-.40, -.28, 1.12 + .03 * s, -1., .3), ease(seg(u, .0, .15)), yaw=.35 - .5 * seg(u, .5, .62), brows=.4, blink=lt - 1.1)
        gg = (d[:, 0] + lt * .5) % 1
        a = 6.283 * d[:, 1]
        W_.set(np.column_stack([.75 + (.5 + .7 * d[:, 2]) * np.cos(a), 3.3 + (.5 + .7 * d[:, 2]) * np.sin(a), .4 + 1.0 * (1 - d[:, 2]) + 1.3 * gg]), math.sin(PI * c) * (.006 + .026 * gg) * (1 - gg) + 1e-5)
        cam((lerp(1.2, -.45, ease(u)), lerp(-1.1, -.7, u), lerp(1.15, 1.40, u)), (.10, 2.7, lerp(1.12, 1.20, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_teeth(S, T):
    """The sea bites the black rock: clack! Its foam teeth crack off one by one and drop; its eyes go wide."""
    I.air("storm", 2.1)
    tick, sh = I.sea(.20, w=14)
    RK = M.chunk(None, 1.25, 5, I.LAVA(), .55, 6)
    RK.location = (.15, 2.7, .10)
    SG = I.SeaGuy((0, 4.6, -.1), 1.0, 3.2)
    SP = W.Dots(1500, (.74, .80, .58), .25, "sp")
    d = np.random.default_rng(3).random((1500, 6))
    I.key(1.45, (0, 3, 1.4))
    r0 = [(o, o.location.copy()) for o in SG.T]

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .0, .30))
        SG.E.location.y = lerp(5.4, 4.0, k) + .25 * ease(seg(u, .5, .8))
        SG.act(t, .92, .45 + .25 * k, .9 - .55 * seg(u, .26, .31) + .4 * seg(u, .5, .6), (0, lerp(-.9, -.2, seg(u, .4, .5))), lerp(.45, -.15, seg(u, .33, .4)))
        for i, o in enumerate(SG.T):
            g = max(0, u - .33 - .045 * ((i * 4) % 9)) * 2.2
            if g > 0:
                o.location += Vector(((i - 4) * .22 * g, -.9 * g, 1.1 * g - 3.6 * g * g))
                o.rotation_euler = (PI + 6 * g, 4 * g * (-1) ** i, 0)
            else:
                o.rotation_euler = (PI, 0, 0)
        g = np.clip((u - .28) * 4.2 - .3 * d[:, 0], 0, 1.4)
        a = 6.283 * d[:, 1]
        v = .5 + 2.2 * d[:, 2]
        SP.set(np.column_stack([v * g * np.cos(a), 2.6 + v * g * np.sin(a) * .8, .9 + (1.6 + 2.2 * d[:, 3]) * g - 3.2 * g * g]), (.005 + .024 * d[:, 4] ** 3) * (g > 0) + 1e-5)
        sh_ = .05 * math.exp(-max(0, u - .28) * 9) * (u > .28)
        cam((lerp(-1.2, .5, ease(u)) + sh_ * math.sin(lt * 60), lerp(-1.3, -1.0, u), lerp(1.2, 1.4, u) + sh_ * math.sin(lt * 47)), (0, 3.4, lerp(1.35, 1.45, u)), 22, roll=lerp(-.07, .06, u) + sh_)
        return {}
    return anim


def s_dance(S, T):
    """Haha! The teeth of the sea are broken! Burghi on the black rock holds a foam tooth between two fingers like a pearl, does a little victory dance; the sea behind him shuts its mouth, ashamed."""
    I.air("sea", 1.7)
    tick, sh = I.sea(.14, w=14)
    RK = M.chunk(None, 1.6, 5, I.LAVA(), .30, 6)
    RK.location = (0, 1.5, -.22)
    SG = I.SeaGuy((1.0, 5.6, -.1), .95, 2.8)
    for c in SG.T:
        c.hide_render = True
    b = I.burghi()
    TT = K.prim("cone", "tt", A.CREAM(), None, radius1=.075, radius2=.01, depth=.22, vertices=24)
    I.key(1.4, (0, 1.4, 1.2))

    def anim(t, lt, u):
        tick(t)
        SG.act(t, .80, .25, .05, (-.7, -.6 if u < .6 else .1), .55)
        s, c = math.sin(lt * 7), math.sin(lt * 3.5)
        bu(T, t, lt, b, -.30 + .10 * c, 1.35, .25 * c, z=.20 + .06 * abs(s), look=(-.6, .5) if u < .45 else (.7, .1), wide=.5, brow=-.2, tilt=.16 * c, nod=.04, arms=(2.35, 1.8 + .5 * s), blink=lt - 1.6)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        TT.location, TT.rotation_euler = p + Vector((0, -.05, .14)), (.3, .3 * s, 0)
        cam((lerp(.8, -.65, ease(u)), lerp(-1.35, -1.05, u), lerp(.95, 1.2, u)), (.08, 2.0, lerp(1.10, 1.16, u)), 24, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_rope(S, T):
    """The race went on for more than three years. Tug of war: left the green sea, right the island with her helmet, a rope with the officer in the middle; days and nights rush over them; three big suns are crossed off."""
    tick, sh = I.sea(.20, look="lemon", k=1.45, w=16)
    SG = I.SeaGuy((-2.75, 5.0, -.1), .95, 2.4)
    SG.E.rotation_euler.z = .55
    BY = I.Baby((2.5, 4.9, -.2), 2.0)
    I.helmet(BY.E, I.LAVA())
    M.chunk(None, 1.0, 3, I.LAVA(), .30, 5).location = (0, 3.4, -.32)
    b = I.burghi()
    RP = K.tube("rp", [(-1.6, 4, 1.), (0, 3.6, .9), (1.6, 4, 1.)], .055, mat19("rpe", (.52, .34, .12)), None)
    FG = K.mesh("fg", [(0, 0, 0), (.0, 0, -.42), (.30, 0, -.21)], [(0, 1, 2)], I.VERM(), None, smooth=False)
    FG.modifiers.new("t", "SOLIDIFY").thickness = .015
    SU = K.prim("uv_sphere", "su", K.pbr("sun_", (1, .66, .16), .5, emit=(1, .52, .07), es=2.2), None, radius=1.3, segments=50, ring_count=30)
    KL = I.key(1.45, (0, 3.6, 1.3))
    sun = next(o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN")
    e0 = sun.data.energy

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 3.6)
        x = .30 * s
        a = (u * 6.0) % 1
        SU.location = (lerp(-13, 13, a), 34, 9.5 * math.sin(PI * a) - 2.0)
        sun.data.energy = e0 * (.30 + 1.0 * math.sin(PI * a))
        SG.act(t, .78, .25 - .2 * s, .25 + .2 * s, (.9, -.1), .35)
        SG.E.location.x = -2.75 + .3 * x
        BY.act(lt, (-.9, 0), .8, .2 - .2 * s, .2 * s)
        BY.E.location.x = 2.5 + .3 * x
        BY.E.rotation_euler.y = .08 + .05 * s
        P = [Vector((-1.75 + .3 * x, 4.25, 1.02)), Vector((x, 3.75, .92)), Vector((1.62 + .3 * x, 4.2, .98))]
        A.pts(RP, P)
        FG.location, FG.rotation_euler = P[1] + Vector((0, -.06, 0)), (0, .2 * s, .1)
        bu(T, t, lt, b, .0, 3.05, .0, z=.02, look=(.9 * math.sin(lt * 3.6 - .4), .1), wide=.7, brow=.3, tilt=.05 * s, arms=(1.5 + .5 * max(0, s), 1.5 + .5 * max(0, -s)), blink=lt - 2.2)
        cam((lerp(-1.4, 1.2, ease(u)), lerp(-1.9, -1.5, u), lerp(1.25, 1.55, u)), (lerp(-.1, .1, u), 4, lerp(1.18, 1.25, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def mat19(n, c):
    return R.mat(n, c, .85, bump=.6, bscale=30)


def s_mike(S, T):
    """And who won? Say it quickly! Burghi as a sports reporter: a big microphone with a foam ball right into our face, notes flying."""
    h = I.lava(look="lemon", k=1.4, seed=64)
    b = I.burghi()
    MK = K.empty("mk", (0, 0, 0))
    K.prim("uv_sphere", "mk", mat19("mkf", (.70, .075, .012)), MK, loc=(0, -.12, .0), radius=.105, segments=40, ring_count=24)
    K.prim("cylinder", "mk", A.STEEL(), MK, loc=(0, .06, 0), rot=(PI / 2, 0, 0), radius=.036, depth=.26, vertices=30)
    PG = [K.prim("cube", "pg", A.PAPER(), None, scale=(.075, .002, .10), size=2) for _ in range(9)]
    I.key(1.4, (0, .8, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        k = ease(seg(u, .3, .5))
        bu(T, t, lt, b, .05, 1.05 - .15 * k, -.08 + .05 * s, z=h(0, 1.0) + .03, look=(-.1, .0), wide=.9, brow=.6, nod=.08, tilt=.07 * s, arms=(1.50, 1.1), blink=lt - 1.0)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        MK.location, MK.rotation_euler = p + Vector((.04, -.10, .04)), (-.12, 0, .25)
        for i, o in enumerate(PG):
            g = (i / 9 + lt * .4) % 1
            o.location, o.rotation_euler = (.45 + .5 * g + .2 * math.sin(i), 1.3 + .5 * math.sin(i * 2), .8 + 1.2 * g + .1 * math.sin(lt * 5 + i)), (lt * 2 + i, lt * 3, i)
        cam((lerp(.55, -.40, ease(u)), lerp(-1.25, -.85, u), lerp(1.25, 1.12, u)), (.02, .95, lerp(1.05, 1.10, u)), 26, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_medal(S, T):
    """This time... the fire won. The island with her helmet on the top step, a gold medal round her; the sea on the step below, arms... no arms: it looks away, offended. Ziad lays the medal on."""
    tick, sh = I.sea(.12, look="lemon", k=1.45, w=14)
    BY = I.Baby((.95, 3.6, .22), 1.35)
    I.helmet(BY.E, I.LAVA())
    for x, z_, w, c in ((.95, .0, 1.05, I.VERM), (-1.5, -.32, .95, I.OFFI)):
        K.prim("cube", "pd", c(), None, loc=(x, 3.6, z_ - .1), scale=(w, .95, .38), size=2, bevel=.03)
        K.prim("cube", "pd", A.CREAM(), None, loc=(x, 2.63, z_ - .02), scale=(w * .82, .015, .16), size=2, bevel=.01)
    SG = I.SeaGuy((-1.75, 5.2, -.1), .62, 2.4)
    M.chunk(None, 1.0, 3, I.LAVA(), .26, 5).location = (-.25, 2.0, -.24)
    z = I.ziad((-.22, 2.0, .05), -.30)
    MD = K.empty("md", (0, 0, 0))
    K.prim("cylinder", "md", I.GOLD(), MD, rot=(PI / 2, 0, 0), radius=.15, depth=.035, vertices=60, bevel=.01)
    K.prim("torus", "md", A.BRASS(), MD, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), major_radius=.115, minor_radius=.010, major_segments=50)
    RB = K.tube("rb", [(.5, 2.9, 1.2), (.95, 2.7, .8), (1.4, 2.9, 1.2)], .022, I.VERM(), None)
    CF = W.Dots(700, (.95, .62, .10), .5, "cf")
    d = np.random.default_rng(3).random((700, 5))
    I.key(1.45, (0, 2.6, 1.3))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.6)
        k = ease(seg(u, .05, .35))
        BY.act(lt, (-.3, .1), .8 - .1 * k, .35 * k + .1, .12 * s * k)
        SG.act(t, .85, .30, .04, (-.9, .3 + .1 * s), .62)
        q = Vector((.95, 2.83, lerp(1.55, .80, k)))
        MD.location, MD.rotation_euler = q, (0, .10 * math.sin(lt * 4) * (1 - .6 * u), 0)
        A.pts(RB, [Vector((.52, 2.98, q.z + .50)), q + Vector((-.10, 0, .16)), q + Vector((0, .01, .14)), q + Vector((.10, 0, .16)), Vector((1.38, 2.98, q.z + .50))])
        g = z.matrix_basis.inverted() @ (q + Vector((-.36, -.06, .34)))
        zi(T, t, z, (g.x, g.y, g.z, -1.3, .4), (-.36, -.28, 1.12 + .03 * s, -1., .3), 1., yaw=-.35 + .65 * seg(u, .45, .6), brows=.3, blink=lt - 1.5)
        gg = (d[:, 0] + lt * .30) % 1
        CF.set(np.column_stack([-1.6 + 4.8 * d[:, 1] + .1 * np.sin(lt * 4 + 9 * d[:, 2]), 2.2 + 2.4 * d[:, 2], 3.2 - 3.4 * gg]), (.008 + .010 * d[:, 3]) * (u > .3) + 1e-5)
        cam((lerp(1.0, -.65, ease(u)), lerp(-1.3, -.9, u), lerp(1.05, 1.35, u)), (.02, 3.0, lerp(1.12, 1.20, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim
