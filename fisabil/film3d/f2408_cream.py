"""FILM 24, scene 8: the air bell under the roof, and a cream that is alive."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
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
SOURCES = [(1, 1, "Movile Cave, Wikipedia"), (3, 3, "Discover Magazine")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .62
    m3 = w(3) + (e(3) - w(3)) * .48
    m7 = w(7) + (e(7) - w(7)) * .50
    return [dict(t0=0, f=live(s_flop)), dict(t0=w(0) - .3, f=live(s_cap)), dict(t0=w(1) - .3, f=live(s_bell)), dict(t0=m1, f=live(s_alive)), dict(t0=w(2) - .3, f=live(s_spoon)), dict(t0=w(3) - .3, f=live(s_millions)), dict(t0=m3, f=live(s_rug)),
            dict(t0=w(4) - .3, f=live(s_seller)), dict(t0=w(5) - .3, f=live(s_glass)), dict(t0=w(6) - .3, f=live(s_mucus)), dict(t0=w(7) - .3, f=live(s_dust)), dict(t0=m7, f=live(s_shrink)), dict(t0=e(7) + .15, f=live(s_fall))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


CRM = lambda: K.pbr("u_crm", (.74, .62, .32), .25, coat=1., sss=.4, bump=.15, bscale=9)


def bell(seed=1, k=1., holes=((0, .6, .75),), size=(5.4, 5.0, 2.7)):
    """The bell of air: a dome of cream-coloured stone hung with drips, close over the water; on the water the living skin with open places."""
    U.hall(size, (0, 1.4), seed=seed, kind=2, k=k, doors=(), puddles=0, stones=0, amp=.13)
    K.prim("cylinder", "wtr", K.pbr("u_wtr", (.020, .150, .085), .03, coat=1., bump=.05, bscale=4), None, loc=(0, 1.5, .06), radius=7, depth=.02, vertices=120)
    q = random.Random(seed)
    U.drips([(q.uniform(-2.4, 2.4), q.uniform(1.4, 4.2), 2.35 - .10 * abs(q.uniform(-2, 2))) for _ in range(9)], seed=seed)
    o, h, st = U.mats((8., 6.4), (0, 1.6), .13, seed, .10, holes, 210)
    K.light("AREA", (0, 1.2, .02), 20 * k, (.45, 1, .55), 1.4, (0, 1.2, 3)).visible_glossy = False
    return h, st


def heads(T, t, lt, z, b, zx=-.42, bx=.42, y=.6, zr=.4, br=-.35, dz=0., **kw):
    """The two of them up to the chest in the pool: Ziad left, Burghi right."""
    z.location, z.rotation_euler = (zx, y + .05, -.98 + .02 * math.sin(2.1 * t) + dz), (0, 0, zr)
    b.location = (bx, y, 0)
    bz = kw.pop("bz", -.55)
    za = {q: kw.pop(q) for q in ("yaw", "pitch", "brows", "lids", "tilt_z") if q in kw}
    if "tilt_z" in za:
        za["tilt"] = za.pop("tilt_z")
    zi(T, t, z, kw.pop("L", None), kw.pop("R", None), 1, blink=lt - .9, **za)
    bu(T, t, lt, b, bx, y, br, z=bz + .02 * math.sin(2.1 * t + 1) + dz, **kw)


def topping(par, seed=1, s=1.):
    """A dollop of cream on a head, running over the brim."""
    e = K.empty("tpg", (0, 0, 0), par)
    e.scale = (s,) * 3
    V.lathe("tp", [(.30, .0), (.33, .03), (.29, .08), (.21, .11), (.20, .15), (.14, .19), (.10, .23), (.05, .28), (.0, .32)], CRM(), e, n=70, wave=.07)
    q = random.Random(seed)
    for i in range(9):
        a, l = 2 * PI * i / 9 + q.uniform(-.2, .2), q.uniform(.06, .20)
        K.tube("tp", [(.31 * math.cos(a), .31 * math.sin(a), .04), (.345 * math.cos(a), .345 * math.sin(a), .0), (.345 * math.cos(a), .345 * math.sin(a), -l)], .036, CRM(), e, [1.3, 1, .9])
        K.prim("uv_sphere", "tp", CRM(), e, loc=(.345 * math.cos(a), .345 * math.sin(a), -l), radius=.036, segments=18, ring_count=12)
    return e


def s_flop(S, T):
    """They break through something soft: the cream-coloured skin bulges like a pudding, higher, higher; flop! two heads come out, each with a hat of cream; drops rain back."""
    h, st = bell(121, 1.15, ((-.42, .65, .50), (.42, .60, .52)))
    z, b = U.ziad(), U.burghi(lamp=False)
    bpy.data.objects["bhat"].scale = (.001,) * 3
    topping(bpy.data.objects["b_head"], 1, .85).location = (0, .02, .33)
    TZ = topping(None, 2, .55)
    BG = [K.prim("uv_sphere", "blg", CRM(), None, segments=60, ring_count=34) for _ in range(2)]
    n = 40
    DR = [K.prim("uv_sphere", "drp", CRM(), None, radius=1, segments=14, ring_count=10) for _ in range(n)]
    q = np.random.default_rng(2).random((n, 4))
    U.key(.55, (0, .6, .8))

    def anim(t, lt, u):
        st(t)
        a, p = ease(seg(u, .0, .34)), ease(seg(u, .34, .50))
        heads(T, t, lt, z, b, dz=lerp(-1.3, 0, p) + .10 * math.sin(PI * seg(u, .46, .62)), look=(.5 * math.sin(7 * lt), .3), wide=1.1, brow=1, arms=(2.0, 2.0), bz=-.50, yaw=.2, pitch=-.1, brows=1.)
        bpy.context.view_layer.update()
        TZ.location = z.matrix_world @ Vector((0, .0, 1.82))
        for o, x, y in zip(BG, (-.42, .42), (.65, .60)):
            k = a * (1 - seg(u, .34, .40))
            o.location = (x, y, .08)
            o.scale = (.52, .50, .04 + .62 * k)
            o.hide_render = u > .40
        g = max(0, lt * (1 - .36 / max(u, 1e-3))) if u > .36 else 0
        for i, o in enumerate(DR):
            an, v = 2 * PI * q[i, 0], .5 + 1.1 * q[i, 1]
            zz = .4 + (1.6 + 1.6 * q[i, 2]) * g - 4.9 * g * g
            o.location = ((-.42, .42)[i % 2] + v * g * math.cos(an), .6 + v * g * math.sin(an), zz)
            r = .012 + .028 * q[i, 3]
            o.scale = (r, r, r * 1.3)
            o.hide_render = g <= 0 or zz < .1
        cam((lerp(-.9, .35, ease(u)), lerp(-1.35, -1.55, u), lerp(.55, .85, u)), (0, .6, lerp(.45, .72, ease(u))), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_cap(S, T):
    """What is that on my head? Cream? Burghi squints upwards; a drip slides slowly down past his eye."""
    h, st = bell(122, 1.15)
    b = U.burghi(lamp=False)
    bpy.data.objects["bhat"].scale = (.001,) * 3
    HD = bpy.data.objects["b_head"]
    topping(HD, 1, .90).location = (0, .02, .33)
    DR = K.tube("drp", [(0, 0, 0)] * 4, .030, CRM(), HD, [1, .9, .9, 1.2])
    DE = K.prim("uv_sphere", "drp", CRM(), HD, radius=.036, segments=20, ring_count=14)
    U.key(.62, (0, .5, .8))

    def anim(t, lt, u):
        st(t)
        l = lerp(.0, .26, ease(u))
        A.pts(DR, [(.02, -.24, .42), (.03, -.31, .40 - l * .3), (.03, -.325, .40 - l * .7), (.03, -.325, .40 - l)])
        DE.location = (.03, -.327, .40 - l)
        bu(T, t, lt, b, 0, .55, .05, z=-.42 + .02 * math.sin(2 * t), look=(.1, lerp(.95, .4, u)), wide=.9, brow=1, tilt=.08 * math.sin(2 * lt), arms=(1.3, lerp(1.3, 2.7, ease(seg(u, .3, .6)))), blink=lt - .7)
        cam((lerp(-.40, .22, ease(u)), lerp(-1.15, -.90, u), lerp(.78, .95, u)), (0, .4, lerp(.80, .88, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_bell(S, T):
    """We are in a pocket of air under the roof. The rock cut open like a cake: a stone bell, inside it gold light and two tiny heads; the water carries the air like a hand; all round, only water and stone."""
    n, m = 210, 120
    v, c = [], []
    for j in range(m):
        z = lerp(2.5, -3.0, j / (m - 1))
        for i in range(n):
            x = lerp(-5.5, 5.5, i / (n - 1))
            f = K.fbm(x * .7, z * .8, 23, 4)
            d = math.hypot(x / 2.0, (z - .15) / 1.55) + .10 * f if z > .15 else abs(x) / (2.0 - .5 * z * -.55) + .08 * f
            k = 1 - ease(seg(d, .86, 1.03))
            v.append((x, .14 * f + 2.4 * k * math.sqrt(max(0, 1 - .6 * min(d, 1) ** 2)), z))
            c.append(U.strata(max(0, 16 - z * 1.6 + 1.2 * f)) * (1 + .3 * f) * lerp(1, .85, k))
    o = K.mesh("cut", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .7, 1.2, 7), None)
    U.paint(o, np.clip(np.array(c), .004, 1))
    K.world((.035, .034, .018), 1)
    wt = K.prim("cube", "wtb", K.pbr("u_wtc", (.06, .34, .18), .04, coat=1., alpha=.42), None, loc=(0, 1.75, -1.52), scale=(2.9, 1.45, 1.50), size=2)
    wt.visible_shadow = False
    mo, h, st = U.mats((4.2, 2.3), (0, 1.22), .02, 5, .07, ((-.30, .55, .28), (.30, .55, .28)), 120)
    z, b = U.ziad(), U.burghi(lamp=False)
    for r_ in (z, b):
        r_.scale = (r_.scale[0] * .62, r_.scale[1] * .62, r_.scale[2] * .62)
    bs = b.scale.copy()
    bpy.data.objects["bhat"].scale = (.001,) * 3
    U.drips([(-.7, 1.2, 1.35), (.5, 1.4, 1.45), (.05, 1.7, 1.55), (1.0, 1.2, 1.2)], seed=9, l=(.2, .4))
    K.light("AREA", (-3, -6, 3), 520, (1, .82, .52), 2., (0, 0, 0)).visible_glossy = False
    GL = K.light("POINT", (.1, .8, 1.05), 60, (1, .76, .36), .2)
    K.light("POINT", (0, .8, -1.8), 60, (.4, 1, .55), .5).visible_glossy = False
    BB = U.Bubbles(26, 7, (.010, .035), 2.4)

    def anim(t, lt, u):
        st(t)
        z.location, z.rotation_euler = (-.30, .60, -.58 + .015 * math.sin(2 * t)), (0, 0, .4)
        zi(T, t, z, (.42, -.2, 1.45, -.4, .2), (-.42, -.2, 1.45, -.4, .2), 1, yaw=.3, pitch=-.1, brows=.7, blink=lt - 1.)
        bu(T, t, lt, b, .30, .55, -.4, z=-.32 + .015 * math.sin(2 * t + 1), look=(-.4, .5), wide=.9, brow=.9, arms=(2.2, 2.2), blink=lt - 1.7)
        BB.set(t, [(-1.0, .8, -2.7), (.9, .9, -2.7)], 1., .3, .1)
        cam((lerp(-1.3, .8, ease(u)), lerp(-3.7, -4.3, u), lerp(-.5, .55, u)), (0, .4, lerp(-.35, -.15, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_alive(S, T):
    """And this cream... is alive. Very near over the skin: folds as soft as whipped milk; it lifts and sinks, as if somebody slept underneath; a bubble grows, opens, closes like a mouth."""
    K.world((.05, .045, .025), 1)
    o, h, st = U.mats((5.4, 5.), (0, 1.3), .0, 31, .20, ((0, 0, 0),), 240, None, 4.5)
    MB = [K.prim("uv_sphere", "mbb", K.pbr("u_mbb", (.80, .70, .40), .12, coat=1., alpha=.55, sss=.3), None, segments=40, ring_count=24) for _ in range(7)]
    P_ = [(.05, .55, .16), (-.55, .9, .09), (.62, .85, .10), (-.25, 1.4, .13), (.4, 1.6, .10), (-.8, .35, .07), (.3, .20, .06)]
    K.light("AREA", (-1.8, .4, 1.1), 60, (1, .80, .46), .4, (0, .8, 0)).visible_glossy = False
    K.light("AREA", (1.6, 2.6, 1.3), 90, (.62, 1, .60), .6, (0, .8, 0)).visible_glossy = False
    U.hall((4.6, 4., 2.8), (0, 2.4), seed=123, kind=2, k=.6, doors=(), puddles=0, stones=0)

    def anim(t, lt, u):
        st(t * 1.5, 1.)
        for i, (b, (x, y, r)) in enumerate(zip(MB, P_)):
            f = (lt * .55 + i * .37) % 1
            s = r * math.sin(PI * min(1, f / .92)) ** .7 if f < .92 else .001
            b.location = (x, y, h(x, y) - .2 * r)
            b.scale = (max(.001, s), max(.001, s), max(.001, s * .8))
        cam((lerp(-.75, .45, ease(u)), lerp(-.85, -.60, u), lerp(.62, .46, u)), (lerp(-.1, .08, u), .85, .06), 23, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_spoon(S, T):
    """Alive?! I have eaten a spoonful! The big spoon stands still in front of his mouth; the rest on it has a small face and waves; he goes stiff."""
    h, st = bell(124, 1.15)
    b = U.burghi(lamp=False)
    SP = K.empty("spn", (0, 0, 0))
    K.tube("sp", [(0, .0, 0), (0, -.02, -.14), (0, .0, -.34)], .014, U.BRASS(), SP, [.9, .8, 1.2])
    V.lathe("sp", [(0, .0), (.05, .008), (.085, .035), (.092, .050), (.086, .046), (.05, .018), (0, .012)], U.BRASS(), SP, n=50)
    CK = U.Cook((0, 0, .035), 0, .42, 3, hat=False, par=SP)
    for i in range(5):
        a = 1.25 * i
        K.prim("uv_sphere", "sp", CRM(), SP, loc=(.045 * math.cos(a), .045 * math.sin(a), .038), scale=(.034, .034, .020), segments=20, ring_count=12)
    U.key(.62, (0, .4, .8))

    def anim(t, lt, u):
        st(t)
        k = seg(u, .16, .22)
        bu(T, t, lt, b, .06, .55, -.05, z=-.42 + .02 * math.sin(2 * t), look=(-.35, -.35), wide=1.25 * k, brow=k, tilt=.02 * math.sin(38 * lt) * k, arms=(2.35, 1.3), blink=lt - .3)
        SP.location = (-.27, -.02, .72 + .01 * math.sin(3 * lt))
        SP.rotation_euler = (0, .02 * math.sin(38 * lt) * k, .35)
        CK.set(t, talk=.6 * abs(math.sin(9 * lt)), look=(.8, .6), R=(-.20, -.05, .34 + .06 * math.sin(16 * lt)), hop=.5 * abs(math.sin(7 * lt)))
        cam((lerp(.25, -.22, ease(u)), lerp(-1.05, -.82, u), lerp(.90, .86, u)), (lerp(-.04, -.10, u), .3, .80), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_millions(S, T):
    """Millions of bacteria. The lens dives into a fold of the cream, and the cream is a thicket: threads like glass and beads of gold, as close as a crowd in a stadium; everything trembles and divides."""
    K.world((.05, .040, .014), 1)
    K.Fog(1.6, 5.0, (.42, .28, .07), .75)
    q = random.Random(4)
    ths = [K.pbr("u_th%d" % i, c, .15, coat=1., sss=.4) for i, c in enumerate(((.74, .62, .32), (.66, .46, .12), (.50, .54, .16)))]
    TH = []
    for i in range(120):
        x, y = q.uniform(-2.4, 2.4), q.uniform(-.2, 4.4)
        if abs(x) < .22 and y < 1.4:
            x += .4 if x > 0 else -.4
        z0, p = q.uniform(-.2, .1), q.uniform(0, 6)
        o = K.tube("thd", [(x + .16 * math.sin(1.3 * j + p), y + .12 * math.cos(1.1 * j + p), z0 + .32 * j) for j in range(8)], q.uniform(.016, .040), ths[i % 3], None)
        TH.append((o, x, y, z0, p))
    n = 560
    r_ = np.random.default_rng(8).random((n, 5))
    D1, D2 = W.Dots(n // 2, (.90, .62, .16), .25, "u_bc1"), W.Dots(n // 2, (.86, .78, .48), .15, "u_bc2")
    ROD = [K.prim("uv_sphere", "rod", ths[i % 3], None, scale=(.034, .034, .075), segments=20, ring_count=14) for i in range(70)]
    RP = [(q.uniform(-1.3, 1.3), q.uniform(.1, 2.6), q.uniform(.1, 1.9), q.uniform(0, 6)) for _ in range(70)]
    K.light("AREA", (-1.5, -1.0, 2.6), 90, (1, .82, .50), .6, (0, 1.4, .9)).visible_glossy = False
    K.light("AREA", (1.6, 2.8, 2.2), 160, (.72, 1, .48), .8, (0, 1.2, .9)).visible_glossy = False

    def anim(t, lt, u):
        for i, (o, x, y, z0, p) in enumerate(TH):
            if i % 3 == 0:
                A.pts(o, [(x + .16 * math.sin(1.3 * j + p + .5 * t), y + .12 * math.cos(1.1 * j + p + .4 * t), z0 + .32 * j) for j in range(8)])
        P = np.column_stack([-2 + 4 * r_[:, 0] + .05 * np.sin(1.4 * t + 9 * r_[:, 3]), .1 + 3.6 * r_[:, 1], 2.1 * r_[:, 2] + .05 * np.sin(1.1 * t + 9 * r_[:, 4])])
        s = .016 + .026 * r_[:, 3]
        D1.set(P[::2], s[::2])
        D2.set(P[1::2], s[1::2])
        for i, (o, (x, y, z, p)) in enumerate(zip(ROD, RP)):
            o.location = (x + .05 * math.sin(.9 * t + p), y, z + .06 * math.sin(.7 * t + p))
            o.rotation_euler = (p + .4 * t, .5 * math.sin(t + p), p)
            g = 1 + .5 * max(0, math.sin(1.2 * t + p))
            o.scale = (.034, .034, .060 * g)
        k = ease(u)
        cam((lerp(-.25, .20, k), lerp(-1.25, .10, k), lerp(1.45, .85, k)), (lerp(.1, 0, k), 2.0, lerp(.75, 1.0, k)), 21, roll=lerp(-.20, .14, u))
        return {}
    return anim


def rug(L=2.0, w=1.25, n=70, m=44, fr=26):
    """The living skin as a carpet with fringes. Returns (E, set(t, wave, roll 0..1, lift))."""
    E = K.empty("rug", (0, 0, 0))
    v, col, uv = [], [], []
    for j in range(m):
        for i in range(n):
            x, y = lerp(-L / 2, L / 2, i / (n - 1)), lerp(-w / 2, w / 2, j / (m - 1))
            uv.append((x, y))
            v.append((x, y, 0))
            d = min(L / 2 - abs(x), w / 2 - abs(y))
            a = abs(math.sin(7 * x)) * abs(math.sin(7 * y))
            b_ = 1. if .06 < d < .11 or .17 < d < .19 else 0
            col.append(U.mix(U.mix(np.array((.70, .57, .27)), np.array((.48, .34, .09)), seg(a, .45, .6)), np.array((.34, .20, .035)), b_))
    o = K.mesh("rg", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_rug", .45, .5, 26, .5), E)
    U.paint(o, col)
    o.modifiers.new("s", "SOLIDIFY").thickness = .035
    F_ = [(q, lerp(-w / 2 + .02, w / 2 - .02, i / (fr - 1)), K.tube("rg", [(0, 0, 0)] * 3, .012, CRM(), E, [1, .9, .6])) for q in (-1, 1) for i in range(fr)]

    def f(t, wave=.03, bend=None):
        z = bend or (lambda x, y: wave * (math.sin(3.2 * x - 2.2 * t) + .6 * math.sin(4 * y + 1.7 * t)))
        o.data.vertices.foreach_set("co", np.array([(x, y, z(x, y)) for x, y in uv], np.float32).ravel())
        o.data.update()
        for q, y, c in F_:
            x = q * L / 2
            zz = z(x, y)
            A.pts(c, [(x, y, zz - .01), (x + q * .06, y + .010 * math.sin(3 * t + 9 * y), zz - .02), (x + q * .13, y + .03 * math.sin(3 * t + 9 * y), zz - .035)])
    return E, f


def s_rug(S, T):
    """...float on the water like a carpet. A cream-coloured rug with fringes and a pattern of folds drifts through the green hall; a white spider rides on it like in a fairy tale."""
    h = U.hall((5., 4.6, 3.), (0, 1.6), seed=125, kind=2, k=1.05, doors=((1.2, 1.3, .9),), puddles=0, stones=0)
    K.prim("cylinder", "wtr", K.pbr("u_wtr", (.020, .150, .085), .03, coat=1., bump=.05, bscale=4), None, loc=(0, 1.5, .06), radius=7, depth=.02, vertices=120)
    E, f = rug()
    SP = U.Spider(s=.72)
    U.key(.62, (0, .6, .5))

    def anim(t, lt, u):
        f(t)
        E.location, E.rotation_euler = (lerp(-.45, .35, u), .95, .16 + .015 * math.sin(1.7 * lt)), (.02 * math.sin(1.9 * lt), .03 * math.sin(1.5 * lt), lerp(.35, -.10, u))
        bpy.context.view_layer.update()
        SP.E.location = E.matrix_world @ Vector((0, 0, .02 + .03 * math.sin(-2.2 * t)))
        SP.E.rotation_euler = (.03 * math.sin(1.9 * lt), 0, .3 + .1 * math.sin(lt))
        SP.set(t, feel=1., crouch=.1)
        cam((lerp(-1.1, .5, ease(u)), lerp(-1.6, -1.35, u), lerp(1.35, 1.05, u)), (lerp(-.3, .22, u), .85, .30), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_seller(S, T):
    """A living carpet. This is the first time that I sell a carpet that breathes. In the market of his dreams he has hung it over a pole, beats it; it coughs, breathes in, breathes out; the price tag dangles."""
    h = U.hall((4.8, 4.2, 3.), (0, 1.2), seed=126, kind=2, k=1.15, doors=((-1.8, 1.3, .8),))
    b = U.burghi(lamp=True)
    E, f = rug(1.5, 1.15, 60, 40, 22)
    for q in (-1, 1):
        K.prim("cylinder", "pol", U.WALN(), None, loc=(-.55 + q * .82, .95, .92), radius=.025, depth=1.85, vertices=24)
    K.prim("cylinder", "pol", U.WALN(), None, loc=(-.55, .95, 1.80), rot=(0, PI / 2, 0), radius=.028, depth=1.80, vertices=24)
    TG = U.Tag(None, (0, 0, 0), .9)
    BT = K.empty("btr", (0, 0, 0))
    K.tube("bt", [(0, 0, 0), (0, 0, .34)], .012, U.WALN(), BT)
    for a in (-.10, .0, .10):
        K.tube("bt", [(0, 0, .33), (a - .05, 0, .46), (a, 0, .58), (a + .05, 0, .46), (0, 0, .33)], .008, U.WALN(), BT)
    PF = [K.prim("uv_sphere", "pf", X.PUFF(.35, (.84, .76, .50)), None, segments=24, ring_count=14) for _ in range(9)]
    X.thin(*PF)
    U.key(.64, (0, .5, 1.1))

    def anim(t, lt, u):
        br = .10 * math.sin(2.6 * lt)
        hit = max(0, math.sin(5.2 * lt)) ** 3
        f(t, 0, lambda x, y: (br + .06 * hit * math.exp(-((x) ** 2 + y * y) / .12)) * math.cos(1.4 * x) * math.cos(1.8 * y) + .012 * math.sin(9 * x + 2 * t))
        E.location, E.rotation_euler = (-.55, .93, 1.02), (PI / 2, PI / 2, 0)
        E.rotation_euler = (PI / 2, 0, 0)
        E.location = (-.55, .93, 1.20)
        bu(T, t, lt, b, .55, .50, .10 + .35 * hit, z=h(.5, .5), look=(-.6 + .5 * seg(u, .4, .5), .1), wide=.7, brow=1, tilt=.06 * math.sin(3 * lt), arms=(1.4 + 1.0 * hit, 1.7), blink=lt - 1.2)
        bpy.context.view_layer.update()
        BT.location = claw(-1)
        BT.rotation_euler = (.2, -.9 - .5 * hit, 0)
        TG.E.location, TG.E.rotation_euler = (-.05, .82, .75), (0, .15 * math.sin(4 * lt), 0)
        TG.set(1)
        for i, o in enumerate(PF):
            g = (lt * 1.2 + i / 9) % 1
            o.location = (-.55 + .5 * math.cos(2.4 * i) * (.3 + g), .72 - .25 * g, 1.2 + .45 * math.sin(2.4 * i) * (.3 + g))
            o.scale = (.02 + .08 * g * (1 - g ** 3),) * 3
        cam((lerp(-.80, .35, ease(u)), lerp(-2.0, -1.75, u), lerp(1.15, 1.28, u)), (lerp(-.12, .02, u), .6, 1.08), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def magnifier():
    e = K.empty("mag", (0, 0, 0))
    K.prim("torus", "mg", U.BRASS(), e, major_radius=.30, minor_radius=.024, major_segments=90)
    X.thin(K.prim("uv_sphere", "mg", K.pbr("u_len", (.85, .95, .75), .02, coat=1., alpha=.14), e, scale=(.295, .295, .035), segments=60, ring_count=24))
    K.tube("mg", [(0, -.31, 0), (0, -.40, 0), (0, -.68, 0)], .032, U.WALN(), e, [.7, 1, 1])
    return e


def s_glass(S, T):
    """Come closer. These are the cooks! Under Ziad's brass magnifying glass, in a fold of the cream: small round people with cooks' hats; one looks up and is dazzled."""
    K.world((.05, .045, .025), 1)
    o, h, st = U.mats((5., 4.6), (0, 1.0), .0, 33, .12, ((0, 0, 0),), 220, None, 2.)
    U.hall((4.6, 4., 2.8), (0, 2.4), seed=127, kind=2, k=.6, doors=(), puddles=0, stones=0)
    MG = magnifier()
    q = random.Random(6)
    CK = []
    for i in range(9):
        a, r = 2.4 * i, .085 * math.sqrt(i)
        x, y = .02 + r * math.cos(a), .42 + r * math.sin(a)
        CK.append((U.Cook((x, y, h(x, y) - .01), q.uniform(-.5, .5), .24, i), q.uniform(0, 6)))
    LS = K.light("SPOT", (-.5, -.4, 1.7), 60, (1, .84, .52), .06, (0, .42, .05), None, 34, .4)
    K.light("AREA", (1.4, 1.9, 1.2), 50, (.62, 1, .60), .5, (0, .5, 0)).visible_glossy = False

    def anim(t, lt, u):
        st(t, .3)
        k = ease(seg(u, .0, .35))
        MG.location = (lerp(-.75, .02, k), lerp(.10, .36, k), lerp(.70, .42, k) + .01 * math.sin(2 * lt))
        MG.rotation_euler = (.62, .06 * math.sin(1.6 * lt), .25)
        for i, (c, p) in enumerate(CK):
            c.set(t + p, talk=.5 + .5 * math.sin(8 * t + p), look=(.6 * math.sin(2 * t + p), .3 + .6 * (i == 0)), L=(.20, -.05, .22 + .12 * math.sin(7 * t + p)), R=(-.20, -.05, .22 - .12 * math.sin(7 * t + p)), hop=abs(math.sin(5 * t + p)))
        cam((lerp(-.30, .12, ease(u)), lerp(-.80, -.42, ease(u)), lerp(.95, .72, u)), (lerp(-.05, .02, u), .38, .10), 26, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_mucus(S, T):
    """I see no cooks. I see slime. A long string hangs between his two claws; he pulls, it stretches, it snaps back into his face."""
    h, st = bell(128, 1.15)
    b = U.burghi(lamp=False)
    ST = [K.tube("str", [(0, 0, 0)] * 7, .022, CRM(), None, [2.2, 1.1, .7, .55, .7, 1.1, 2.2]) for _ in range(3)]
    U.key(.62, (0, .4, .8))

    def anim(t, lt, u):
        st(t)
        p = ease(seg(u, .05, .70))
        bu(T, t, lt, b, .0, .55, .0, z=-.40 + .02 * math.sin(2 * t), look=(.1, -.35), wide=lerp(.3, .9, seg(u, .7, .8)), brow=lerp(.3, 1, seg(u, .7, .8)), tilt=-.06, arms=(1.6 + .55 * p, 1.6 + .55 * p), blink=lt - .5)
        bpy.context.view_layer.update()
        a, c = claw(-1), claw(1)
        s = seg(u, .74, .80)
        for i, o in enumerate(ST):
            P = []
            for j in range(7):
                f = j / 6
                q = a.lerp(c, f) + Vector((0, -.05, .02 * (i - 1)))
                q.z -= (.10 + .16 * (1 - p) + .05 * i) * math.sin(PI * f) + .012 * math.sin(6 * lt + 2 * j + i)
                P.append(tuple(q.lerp(Vector((a.x + .02 * j, a.y - .05, a.z - .02 * j)), s)))
            A.pts(o, P)
        cam((lerp(.35, -.20, ease(u)), lerp(-1.25, -1.0, u), lerp(.82, .92, u)), (0, .4, lerp(.70, .74, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_dust(S, T):
    """Because they are smaller than a grain of dust. A boulder as big as a house, furry with fibres: that is the grain of dust; at its foot, no higher than a pebble, stand three cooks and look up."""
    K.world((.06, .055, .03), 1)
    H_.gradient((0, 26, -18), (90, 44), [(0, (.50, .36, .12)), (.5, (.66, .52, .24)), (1, (.20, .30, .16))], 1.)
    o, h, st = U.mats((16, 13), (0, 5), .0, 35, .22, ((0, 0, 0),), 200, None, 0)
    n, m = 110, 70
    v = []
    for j in range(m):
        e = PI * j / (m - 1) - PI / 2
        for i in range(n):
            a = 2 * PI * i / n
            d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
            r = 1 + .30 * K.fbm(d.x * 1.5, d.y * 1.5, d.z * 1.5 + 4, 4) + .10 * abs(K.fbm(d.x * 5, d.y * 5, d.z * 5, 3))
            v.append((1.1 + 2.7 * d.x * r, 4.9 + 2.0 * d.y * r, 2.1 + 2.2 * d.z * r))
    K.mesh("dst", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mat("u_dst", (.34, .27, .17), .95, bump=2., bscale=4, col2=(.17, .125, .075), cscale=1.4), None)
    q = random.Random(3)
    fm = [K.pbr("u_fb%d" % i, c, .8) for i, c in enumerate(((.44, .34, .19), (.20, .30, .18), (.50, .26, .09)))]
    for i in range(70):
        a, e = q.uniform(0, 2 * PI), q.uniform(-.2, 1.4)
        d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        p = Vector((1.1 + 2.7 * d.x, 4.9 + 2.0 * d.y, 2.1 + 2.2 * d.z))
        g = Vector((q.uniform(-1, 1), q.uniform(-1, .4), q.uniform(-.3, .8)))
        K.tube("fib", [tuple(p), tuple(p + d * .5 + g * .3), tuple(p + d * .9 + g * .9), tuple(p + d * .8 + g * 1.5)], q.uniform(.020, .045), fm[i % 3], None, [1, 1, .8, .2])
    CK = [U.Cook((x, y, h(x, y) - .01), r, s, k) for x, y, r, s, k in ((-.42, .55, 2.5, .62, 0), (-.05, .75, 2.9, .62, 1), (.34, .60, -2.6, .62, 2))]
    K.light("SUN", (4, -3, 6), 2.6, (1, .82, .54), .05, (0, 3, 0))
    U.key(.5, (0, .6, .4))

    def anim(t, lt, u):
        for i, c in enumerate(CK):
            c.set(t + i, look=(0, .9), L=(.20, -.05, .20 + .16 * (i == 1) + .04 * math.sin(6 * t)), hop=.4 * abs(math.sin(4 * t + i)) * (i == 2))
        cam((lerp(-.75, .30, ease(u)), lerp(-.80, -1.7, ease(u)), lerp(.42, .85, u)), (lerp(-.05, .35, u), 2.0, lerp(.55, 1.35, ease(u))), 18, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_shrink(S, T):
    """Come, let us shrink like them... Ziad and Burghi hold hands and spin; with each turn they become smaller; the cream round them grows to hills; their voices rise."""
    K.world((.05, .045, .025), 1)
    o, h, st = U.mats((7., 6.), (0, 1.8), .0, 36, .16, ((0, 0, 0),), 220, None, 1.)
    U.hall((5., 4.2, 3.2), (0, 2.6), seed=129, kind=2, k=.8, doors=((-1.4, 1.5, .9),), puddles=0, stones=0)
    z, b = U.ziad(), U.burghi(lamp=True)
    zs, bs = z.scale.copy(), b.scale.copy()
    U.key(.62, (0, .6, .7))
    SW = [K.tube("swl", [(0, 0, 0)] * 9, .010, K.pbr("u_swl", (.90, .72, .30), .4, emit=(1, .74, .26), es=.7), None, [.1, .6, 1, 1, 1, 1, 1, .6, .1]) for _ in range(3)]

    def anim(t, lt, u):
        st(t)
        k = lerp(1., .16, ease(seg(u, .10, .92)))
        a = 9 * lt * (.3 + u)
        r = .34 * k
        for o_, s0, ph in ((z, zs, 0), (b, bs, PI)):
            o_.scale = (s0[0] * k, s0[1] * k, s0[2] * k)
        z.location, z.rotation_euler = (-r * math.cos(a), .7 - r * math.sin(a), h(0, .7) + .02), (0, .10, .5 + a)
        zi(T, t, z, (.42, -.25, 1.30, -.4, .2), (-.30, -.30, 1.35, -.4, .2), 1, yaw=.2, pitch=-.05, brows=1., blink=lt - .8)
        bu(T, t, lt, b, r * math.cos(a), .7 + r * math.sin(a), -.5 + a, z=h(0, .7) + .02, look=(-.4, .2), wide=1.1, brow=1, tilt=-.10, arms=(2.1, 2.1), blink=9)
        for i, o_ in enumerate(SW):
            A.pts(o_, [((.55 + .10 * i) * k * math.cos(a + 2.09 * i - .22 * j), .7 + (.55 + .10 * i) * k * math.sin(a + 2.09 * i - .22 * j), h(0, .7) + (.3 + .45 * i + .02 * j) * k) for j in range(9)])
        cam((lerp(-.5, .25, ease(u)), lerp(-1.9, -.35, ease(u)), lerp(1.30, .42, ease(u))), (0, .7, lerp(.85, .16, ease(u))), 21, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_fall(S, T):
    """...and into the kitchen! A slide of cream, round and gold inside; the two shoot down it, hats flying; at the end warm light, the hiss of a pan, a bell."""
    K.world((.05, .036, .012), 1)
    n, m = 60, 150
    cx = lambda s: (.55 * math.sin(2.2 * s), 6.5 * s, -2.6 * s * s - .3 * s + .20 * math.sin(3 * s))
    v = []
    for j in range(m):
        s = j / (m - 1) * 1.25 - .12
        c = cx(s)
        for i in range(n):
            a = 2 * PI * i / n
            r = .95 * (1 + .12 * K.fbm(1.5 * math.cos(a), 1.5 * math.sin(a), 6 * s, 3) + .05 * math.sin(40 * s))
            v.append((c[0] + r * math.cos(a), c[1], c[2] + r * math.sin(a)))
    K.mesh("sld", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], CRM(), None)
    e = cx(1.12)
    K.light("POINT", (e[0], e[1], e[2]), 420, (1, .62, .18), .4)
    for s in (.1, .45, .8):
        c = cx(s)
        K.light("POINT", (c[0], c[1], c[2] + .6), 26, (1, .80, .42), .15).visible_glossy = False
    z, b = U.ziad(), U.burghi(lamp=True)
    for o in (z, b):
        o.scale = tuple(.62 * q for q in o.scale)

    def anim(t, lt, u):
        s = lerp(.22, .80, u ** 1.3)
        for o, d, x in ((z, .0, -.22), (b, .06, .28)):
            c = cx(s + d)
            if o is z:
                z.location, z.rotation_euler = (c[0] + x, c[1], c[2] - .72), (.75, .10 * math.sin(6 * lt), .25)
                zi(T, t, z, (.36, -.10, 1.85, .8, .2), (-.36, -.10, 1.85, .8, .2), 1, yaw=.1, pitch=-.3, brows=1., blink=9)
            else:
                bu(T, t, lt, b, c[0] + x, c[1], -.2, z=c[2] - .66, look=(.3 * math.sin(8 * lt), .3), wide=1.2, brow=1, tilt=.12 * math.sin(7 * lt), arms=(2.9, 2.9), blink=9)
                b.rotation_euler.x = .45
        c = cx(s - .235)
        g = cx(s + .10)
        cam((c[0] + .1, c[1], c[2] + .22), (g[0], g[1], g[2] + .1), 17, roll=.22 * math.sin(3.2 * lt))
        return {}
    return anim
