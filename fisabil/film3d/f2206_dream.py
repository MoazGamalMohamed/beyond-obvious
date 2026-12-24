"""FILM 22, scene 6: inside the dream.

Lines: (they fall through layers, land in ferns) 0 B where are we? And why is it so hot? | 1 Z in its dream! Canada, before a hundred and ten million years | 2 B Canada?! And where is the snow? | 3 Z no snow. Warm forests and ferns, near the sea (heavy steps) |
4 B Ziad! The trees are moving! | 5 Z these are not trees... it is a leg! | 6 B it is him! The dragon! Awake! | 7 Z five and a half metres long, more than a tonne in weight | 8 B and what does it eat? Knights? | 9 Z vegetables! | 10 B halt, beast! (chewing; it walks past) | 11 Z I think... it did not see you at all
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(3, 3, "National Geographic"), (7, 7, "Current Biology 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_layers)), dict(t0=w(0) - 1.3, f=live(s_plop)), dict(t0=w(1) - .3, f=live(s_canada)), dict(t0=w(2) - .3, f=live(s_snow)), dict(t0=w(3) - .3, f=live(s_warm)), dict(t0=e(3) + .1, f=live(s_steps)), dict(t0=w(4) - .3, f=live(s_moving)),
            dict(t0=w(5) - .3, f=live(s_leg)), dict(t0=w(6) - .3, f=live(s_him)), dict(t0=w(7) - .3, f=live(s_size)), dict(t0=w(8) - .3, f=live(s_menu)), dict(t0=w(9) - .3, f=live(s_salad)), dict(t0=w(10) - .3, f=live(s_halt)), dict(t0=e(10) + .1, f=live(s_past)),
            dict(t0=w(11) - .3, f=live(s_unseen))]


def s_layers(S, T):
    """Out of the clouds: below them a green land without end, a river like a gold thread, the sea at the edge; they plunge head first."""
    A.air("honey", 1.)
    g = mat("ly_g", (.045, .16, .035), .95, bump=.8, bscale=3, col2=(.10, .20, .045), cscale=.25)
    riv = lambda y: 5 * math.sin(y * .10) + 2.2 * math.sin(y * .23 + 1)
    h = lambda x, y: 2.6 * K.fbm(x * .06, y * .06, 3, 5) * seg(abs(x - riv(y)), 1.5, 9) - .3 + 5 * seg(abs(x), 30, 60) * (.4 + K.fbm(x * .05, y * .05, 6, 4))
    o = K.terrain("ly", g, (150, 130), 230, h, None)
    o.location = (0, 40, -26)
    Yv = np.linspace(-24, 105, 160)
    K.mesh("ly", [(riv(y - 40) + s * (1.0 + .02 * y), y, -26.05 + .25) for y in Yv for s in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(159)], K.pbr("ly_r", (.60, .40, .12), .08, .2, coat=1.), None)
    W_ = A.Wood(420, seed=5, box=(-45, 45, -20, 90), kind="green", h=(1.6, 3.2), slim=.9, z=lambda x, y: h(x, y - 40) - 26, avoid=lambda x, y: abs(x - riv(y - 40)) < 2.6)
    CL = [K.prim("uv_sphere", "cl", K.pbr("ly_c", (.95, .84, .58), 1., alpha=.55, sss=.4), None, loc=(q.uniform(-5, 5), q.uniform(-1, 7), q.uniform(-14, 6)), scale=(q.uniform(.7, 1.3), q.uniform(.5, .9), q.uniform(.35, .6)), segments=40, ring_count=26) for q in [random.Random(i + 3) for i in range(16)]]
    for o_ in CL:
        for v_ in o_.data.vertices:
            c_ = v_.co
            v_.co = c_ * (1 + .55 * K.fbm(c_.x * 1.9 + o_.location.x, c_.y * 1.9, c_.z * 1.9, 4))
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    PC = [Y.lid(None, .8), Y.spoon(None, .8)]
    A.key(1.4, (0, .5, .5))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        for i, o_ in enumerate(CL):
            o_.location.z = (i * 1.3 + lt * 6) % 21 - 14
        z.location, z.rotation_euler = (-.65, .4, .45 + .08 * s), (1.85, .15 * s, .30)
        zi(T, t, z, (.52, -.30, 1.58 + .05 * s, 0, 0), (-.52, -.30, 1.58 - .05 * s, 0, 0), 1, yaw=.2 * s, pitch=-.45, brows=1., blink=9)
        bu(T, t, lt, b, .75, .55, .2 * s, z=.15 - .1 * s, look=(-.2, -.3), wide=1, brow=1, tilt=2.7 + .15 * s, nod=.1, arms=(2.6 + .3 * math.sin(lt * 11), 2.6 - .3 * math.sin(lt * 11)), blink=9)
        for i, e in enumerate(PC):
            e.location, e.rotation_euler = (1.4 - 2.7 * i, .8, .6 + .3 * s), (2 * lt, lt + i, i)
        cam((lerp(-1.4, .7, ease(u)), lerp(-3.4, -2.9, u), lerp(3.2, 2.6, u)), (0, 1.2, lerp(-.6, -.2, u)), 19, roll=lerp(-.22, .15, u))
        return {}
    return anim


def s_plop(S, T):
    """Plop: into a crown of ferns; the pot comes last and falls exactly on the head; steam from Burghi's ears. Where are we? And why is it so hot?"""
    h, F = Y.land(ferns=70)
    b = Y.burghi()
    PT, LI, SP = bpy.data.objects["kpot"], Y.lid(), Y.spoon()
    F2 = Y.Ferns([(-.55, .35, 0, .8, "f"), (.55, .40, 0, .8, "f"), (0, -.38, -.05, .5, "f"), (.1, .85, 0, .95, "f")], 5)
    n = 60
    D_ = W.Dots(n, (.95, .88, .68), .25, "st")
    r_ = np.random.default_rng(3).random((n, 3))
    LV = Y.Burst((0, .2, .5), 26, 6, (1.6, 2.8), (.02, .05), m=mat("pl_l", (.05, .24, .05), .7))
    A.key(1.3, (0, .3, 1.))

    def anim(t, lt, u):
        F.set(t)
        d = min(lt / .30, 1)
        land_ = lt > .30
        q = math.exp(-5 * max(0, lt - .30)) * land_
        F2.set(t, 1 + 9 * q)
        LV.set(lt - .30)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 0, .15, .05 * s, z=lerp(3.2, .0, d * d) - .10 * q * abs(math.sin(lt * 16)), look=(.7 * math.sin(lt * 2.2), .1), wide=.6, brow=.8, tilt=.04 * s + .15 * q, arms=(lerp(2.4, 1.1 + .3 * s, seg(lt, .5, .9)), lerp(2.4, 1.1 - .3 * s, seg(lt, .5, .9))), blink=lt - 1.)
        k = seg(lt, .75, 1.10)
        PT.location.z += 0
        PT.delta_location.z = 2.2 * (1 - k * k) if k < 1 else .05 * math.exp(-6 * (lt - 1.1)) * abs(math.sin(lt * 20))
        LI.location, LI.rotation_euler = (.75, .0, .22), (1.1, .2, .6)
        SP.location, SP.rotation_euler = (-.72, -.05, .35), (.3, .7, 0)
        f = (r_[:, 2] + lt * .8) % 1
        q_ = np.where(r_[:, 0] < .5, -1, 1)
        D_.set(np.column_stack([q_ * (.34 + .28 * f), .15 + .1 * (r_[:, 1] - .5), 1.12 + .35 * f ** 1.5]), .022 * f * (1 - f) * 4 * seg(lt, 1.2, 1.8) + 1e-5)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.4, -2.0, u), lerp(.7, 1.15, u)), (0, .2, lerp(1.0, .98, u)), 24, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_canada(S, T):
    """In its dream! Canada, a hundred and ten million years ago. Ziad rises out of a sea of ferns and opens his arms; behind him the honey land goes on and on; dragonflies as big as hands."""
    h, F = Y.land(ferns=85, trees=12)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.2, (0, .3, 1.2))
    DF = []
    for i in range(3):
        e = K.empty("df", (0, 0, 0))
        K.tube("df", [(0, .16, 0), (0, 0, .01), (0, -.05, .01)], .010, mat("df%d" % i, ((.55, .20, .02), (.05, .32, .20), (.50, .36, .04))[i], .25, coat=1.), e, [.5, .9, 1.6])
        WG = []
        for q in (-1, 1):
            for y in (-.02, .03):
                g = K.empty("dw", (0, y, .012), e)
                P = [(q * .19 * f, .022 * math.sin(PI * f) * s, 0) for s in (1, -1) for f in np.linspace(0, 1, 10)[::s]]
                K.mesh("dw", P, [tuple(range(20))], K.pbr("df_w", (.86, .92, .70), .05, coat=1., alpha=.45), g, smooth=False)
                WG.append((g, q))
        DF.append((e, WG))

    def anim(t, lt, u):
        F.set(t, 1.2)
        g = math.sin(lt * 1.8)
        k = ease(seg(u, .05, .35))
        z.location, z.rotation_euler = (-.10, .55, lerp(-.75, 0, k)), (0, 0, .06 * g)
        zi(T, t, z, (lerp(.25, .60, k), -.24, lerp(1.0, 1.34, k) + .03 * g, -1.2, -.1), (lerp(-.25, -.60, k), -.24, lerp(1.0, 1.30, k) - .03 * g, 1.2, -.1), 1, yaw=.25 * math.sin(lt * 1.2), pitch=-.05, brows=.9, blink=lt - 2.2)
        for i, (e, WG) in enumerate(DF):
            a = lt * (.9 + .2 * i) + 2.1 * i
            e.location = (1.15 * math.cos(a), .2 + .7 * math.sin(a), 1.25 + .3 * i * .6 + .1 * math.sin(lt * 4 + i))
            e.rotation_euler = (0, 0, a + PI)
            for g_, q in WG:
                g_.rotation_euler.y = q * .7 * math.sin(lt * 60 + i)
        cam((lerp(-.9, .65, ease(u)), lerp(-2.5, -2.2, u), lerp(.8, 1.45, u)), (lerp(-.05, .05, u), .6, lerp(1.10, 1.22, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_snow(S, T):
    """Canada?! And where is the snow? Burghi has a woollen hat and one ski out of his colander; the ski sticks in moss; a frog sits on it."""
    h, F = Y.land(ferns=70, seed=5)
    b = Y.burghi(False)
    HT = K.empty("ht", (0, 0, 0))
    wl = mat("ht_w", (.50, .16, .02), .95, bump=1.2, bscale=60, col2=(.62, .44, .16), cscale=7)
    V.lathe("ht", [(.335, 0), (.335, .06), (.30, .16), (.20, .25), (.06, .295), (0, .30)], wl, HT, n=70)
    K.prim("torus", "ht", Y.CREAM(), HT, major_radius=.325, minor_radius=.045, major_segments=70)
    K.prim("uv_sphere", "ht", Y.CREAM(), HT, loc=(0, 0, .32), radius=.075, segments=26, ring_count=18)
    SK = K.empty("ski", (.72, .05, 0))
    SK.rotation_euler = (.10, .16, 0)
    K.mesh("sk", [(x, .10 * seg(z, 1.45, 1.75) ** 2 * -1.6 + y, z) for z in np.linspace(-.1, 1.75, 30) for y in (-.012, .012) for x in (-.05, .05)], [(4 * i + a, 4 * i + b_, 4 * i + 4 + b_, 4 * i + 4 + a) for i in range(29) for a, b_ in ((0, 1), (1, 3), (3, 2), (2, 0))], mat("ski_m", (.10, .26, .15), .2, coat=1.), SK)
    FR = K.empty("fr", (.985, -.16, 1.80))
    gm = mat("fr_g", (.20, .34, .04), .35, coat=.8)
    K.prim("uv_sphere", "fg", gm, FR, scale=(.075, .095, .055), segments=36, ring_count=24)
    for q in (-1, 1):
        K.prim("uv_sphere", "fg", gm, FR, loc=(q * .040, -.055, .050), radius=.028, segments=22, ring_count=16)
        K.prim("uv_sphere", "fg", Y.INK(), FR, loc=(q * .044, -.078, .054), radius=.014, segments=16, ring_count=10)
        K.tube("fg", [(q * .05, .05, .0), (q * .12, .02, .03), (q * .10, -.02, -.045)], .018, gm, FR)
    TH = K.prim("uv_sphere", "fg", Y.CREAM(), FR, loc=(0, -.065, -.010), scale=(.050, .040, .034), segments=24, ring_count=16)
    A.key(1.3, (0, .2, 1.1))

    def anim(t, lt, u):
        F.set(t)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, -.05, .15, .15, look=(.6 * s, lerp(-.4, .2, u)), wide=.6, brow=.9, tilt=.05 * s, arms=(1.7 + .15 * s, 1.7 - .15 * s), blink=lt - 1.1)
        bpy.context.view_layer.update()
        HT.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((0, .02, .265)) @ Matrix.Rotation(-.16, 4, "X") @ Matrix.Diagonal((.97, .92, .9, 1))
        TH.scale = (.050, .040, .034 * (1 + .5 * max(0, math.sin(lt * 7))))
        cam((lerp(-.8, .65, ease(u)), lerp(-2.35, -2.0, u), lerp(1.0, 1.35, u)), (.22, .2, lerp(1.08, 1.14, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_warm(S, T):
    """No snow. Warm forests and ferns, near the sea: the camera flies low over fern crowns and tree ferns up over the edge: there the sea in gold."""
    A.air("honey", 1.1)
    g = mat("wm_g", (.055, .12, .028), .95, bump=.8, bscale=6, col2=(.12, .095, .035), cscale=.8)
    h = lambda x, y: .6 * K.fbm(x * .15, y * .15, 3, 4) + .9 * seg(y, 5, 13) - 5.5 * ease(seg(y, 15, 22))
    K.terrain("wm", g, (70, 60), 200, lambda x, y: h(x, y + 12), None).location = (0, 12, 0)
    q = random.Random(6)
    P = []
    for i in range(150):
        x, y = q.uniform(-13, 13), q.uniform(-4, 17)
        if abs(x) < .8 and y < 4:
            continue
        P.append((x, y, h(x, y) - .03, q.uniform(.5, 1.1), "f"))
    for i in range(20):
        x, y = q.choice((-1, 1)) * q.uniform(2.2, 13), q.uniform(3, 17)
        P.append((x, y, h(x, y), q.uniform(.8, 1.3), "t"))
    F = Y.Ferns(P, 6)
    import island
    tick, _ = island.sea(.10, (.16, .36, .22))[:2]
    for o in bpy.data.objects:
        if o.name.split(".")[0] == "se":
            o.location.z = -1.0
            o.location.y += 40
    n = 70
    PT = K.empty("bd", (0, 0, 0))
    BD = []
    for i in range(6):
        e = K.empty("pt", (0, 0, 0))
        for q_ in (-1, 1):
            w_ = K.empty("pw", (0, 0, 0), e)
            K.mesh("pw", [(0, -.10, 0), (q_ * .55, -.14, .02), (q_ * 1.05, .06, 0), (q_ * .5, .10, 0), (0, .16, 0)], [(0, 1, 2, 3, 4)], mat("pt_m", (.20, .10, .035), .7), w_, smooth=False)
            BD.append((w_, q_, i))
        K.tube("pt", [(0, -.42, .04), (0, -.15, .03), (0, .2, 0)], .05, mat("pt_m", (.20, .10, .035), .7), e, [.1, 1, .5])
        PT_ = e
        e["i"] = i
    EP = [o for o in bpy.data.objects if o.name.startswith("pt") and o.type == "EMPTY"]

    def anim(t, lt, u):
        F.set(t, 1.3)
        if callable(tick):
            tick(t)
        for e in EP:
            i = e["i"]
            e.location = (-5 + 2.1 * i + .9 * lt, 17 + 1.5 * (i % 3), 4.4 + .8 * math.sin(i * 2.) + .15 * math.sin(lt * 1.5 + i))
            e.rotation_euler = (0, .12 * math.sin(lt + i), PI / 2 + .2)
        for w_, q_, i in BD:
            w_.rotation_euler.y = -q_ * (.15 + .45 * math.sin(lt * 5 + i))
        cam((lerp(-1.2, .8, ease(u)), lerp(.5, 9.5, u), lerp(2.4, 4.4, ease(u))), (lerp(.0, .5, u), lerp(16, 30, u), lerp(1.2, -.4, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_steps(S, T):
    """Boom... boom... Heavy steps: in the bowl of a leaf a drop of water shakes in rings; ferns lean; the two small faces behind it turn slowly."""
    h, F = Y.land(ferns=60, seed=8)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    n = 60
    LF = [(.34 * r * math.cos(a) * 1.35, .34 * r * math.sin(a), .10 * r * r) for r in np.linspace(0, 1, 10) for a in np.linspace(0, 2 * PI, n + 1)[:-1]]
    E = K.empty("lf", (0, -.95, .88))
    K.mesh("lf", LF, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(9) for j in range(n)], mat("lf_m", (.05, .22, .05), .35, coat=.7, bump=.4, bscale=20), E).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.tube("lf", [(.35, .1, .02), (.55, .25, -.35), (.60, .3, -1.)], .022, mat("lf_m", (.05, .22, .05), .35, coat=.7, bump=.4, bscale=20), E)
    m = 26
    WV = [(.23 * r * math.cos(a) * 1.35, .23 * r * math.sin(a), 0) for r in np.linspace(0, 1, m) for a in np.linspace(0, 2 * PI, n + 1)[:-1]]
    WO = K.mesh("wt", WV, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)], K.pbr("wt", (.10, .42, .30), .02, coat=1., alpha=.75), E, loc=(0, 0, .050))
    B0 = np.array(WV)
    R_ = np.hypot(B0[:, 0] / 1.35, B0[:, 1])
    A.key(1.2, (0, .3, 1.2))

    def anim(t, lt, u):
        p = (lt % .95)
        a = math.exp(-3.2 * p)
        P = B0.copy()
        P[:, 2] = .012 * a * np.sin(R_ * 95 - p * 26) * (1 - .5 * R_ / .23)
        WO.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        WO.data.update()
        F.set(t, 1 + 3 * a)
        j = .02 * a * math.sin(p * 40)
        k = ease(seg(u, .3, .7))
        z.location, z.rotation_euler = (-.50, .55, j), (0, 0, .1)
        zi(T, t, z, (.26, -.26, 1.06, .1, .3), (-.26, -.26, 1.06, .1, .3), 1, yaw=lerp(0, .75, k), pitch=.0, brows=1., blink=lt - 1.1)
        bu(T, t, lt, b, .42, .50, lerp(-.1, .4, k), z=j, look=(lerp(0, .8, k), 0), wide=1, brow=1, tilt=.03, arms=(1.1, 1.1), blink=9)
        cam((lerp(-.35, .2, ease(u)), lerp(-1.75, -1.6, u), lerp(1.35, 1.22, u) + .5 * j), (0, 0, lerp(1.02, 1.12, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_moving(S, T):
    """Ziad! The trees are moving! Low, from behind Burghi: tree ferns bend one after another, coming closer; behind them something copper."""
    h, F = Y.land(ferns=55, trees=14, seed=9, clear=1.0)
    N = Y.Nodo((3.4, 8, 0), .3)
    b = Y.burghi()
    A.key(1.1, (0, 1, 1.2))

    def anim(t, lt, u):
        y = lerp(9.5, 5.2, u)
        N.E.location = (lerp(3.8, 2.0, u), y, h(2.5, y))
        N.set(t, walk=lt * 1.5, look=(.1, 0), jaw=Y.chew(t))
        F.set(t, 1.2, (N.E.location.x, y - .6, 1.7))
        s = math.sin(lt * 9)
        bu(T, t, lt, b, -.65, .55, PI - .45 + .05 * s, look=(.2, .3), wide=1, brow=1, tilt=.05 * s, arms=(1.2, 2.3 + .15 * s), blink=9)
        cam((lerp(-1.7, -.8, ease(u)), lerp(-1.9, -1.5, u), lerp(.7, 1.0, u)), (lerp(.6, .9, u), 3, lerp(1.4, 1.35, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_leg(S, T):
    """These are not trees... it is a leg! Ziad leans against a scaly pillar, feels it, looks up; the pillar lifts, and beside him a foot as big as a cartwheel comes down."""
    h, F = Y.land(ferns=60, seed=11)
    N = Y.Nodo((.95, 1.9, 0), -.35, 1.25)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.1, (-.2, .4, 1.2))

    def anim(t, lt, u):
        F.set(t)
        N.set(t, walk=lerp(.30, 1.15, ease(seg(u, .45, .95))), look=(-.25, -.05), jaw=Y.chew(t, .5), lid=.25)
        N.E.location = (lerp(.95, .85, u), lerp(1.95, 1.55, u), 0)
        g = math.sin(lt * 2.4)
        k = ease(seg(u, .35, .55))
        z.location, z.rotation_euler = (-.52, .35, 0), (0, 0, .75)
        zi(T, t, z, (lerp(.40, .32, k), lerp(-.40, -.26, k), lerp(1.12, 1.42, k), -.6, .2), (-.26, -.26, 1.06 + .02 * g, .3, .3), 1, yaw=lerp(.2, .4, k), pitch=lerp(.1, -.32, k), brows=1., blink=lt - 1.)
        cam((lerp(-1.6, -.3, ease(u)), lerp(-2.1, -2.3, u), lerp(.65, .95, u)), (lerp(-.1, .2, u), .8, lerp(.95, 1.10, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_him(S, T):
    """It is him! The dragon! Awake! The first full view: it steps out of the green into the honey sun: copper red, plate on plate, two great spikes; it chews; mist round its feet."""
    way = Y.trail([(3.2, 9.5), (1.8, 6.2), (.2, 3.4), (-1.2, .4)])
    h, F = Y.land(ferns=80, trees=11, seed=4, path=lambda y: float(np.interp(y, (0, 3.4, 6.2, 9.5), (-1., .2, 1.8, 3.2))))
    N = Y.Nodo((0, 0, 0), 0)
    DU = Y.dust(700, (0, 2.6, .1), (3.4, 3, .15), 6, (.62, .48, .24))
    K.light("AREA", (3.4, 6.5, 3.4), 520, (1, .80, .42), 1.6, (0, 3, 1)).visible_glossy = False
    A.key(1.2, (0, 2.5, .9))

    def anim(t, lt, u):
        x, y, a = way(lerp(1.4, 5.0, u))
        N.E.location, N.E.rotation_euler.z = (x, y, h(x, y)), a
        N.set(t, walk=lerp(1.4, 5.0, u), look=(.25 * math.sin(lt * .8), .02), jaw=Y.chew(t), lid=.16, eye=(.4, 0))
        F.set(t, 1., (x, y - .5, 1.6))
        DU(.8 + .1 * lt, .35)
        cam((lerp(-2.7, -1.9, ease(u)), lerp(-1.4, -2.2, u), lerp(.40, .95, u)), (lerp(1.2, .1, u), lerp(4.6, 2.6, u), lerp(.95, .92, u)), 29, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_size(S, T):
    """Five and a half metres long, more than a tonne: a balance made of a trunk: on one side the dragon stands and chews, on the other side Ziad, Burghi and all rocks hang high in the air."""
    h, F = Y.land(ferns=60, seed=12, y=(3.6, 15), trees=10)
    wd = mat("sz_w", (.26, .14, .055), .9, bump=1., bscale=12, col2=(.15, .075, .028), cscale=4)
    K.prim("cone", "sz", Y.ROCK(), None, loc=(.55, 1.9, .30), radius1=.62, radius2=.16, depth=.75, vertices=9)
    BM = K.empty("bm", (.55, 1.9, .66))
    K.tube("sz", [(-3.3, 0, 0), (0, 0, .03), (2.9, 0, 0)], .11, wd, BM)
    for y in (-.32, .32):
        K.tube("sz", [(-3.4, y, .02), (0, y * .6, .02), (3.0, y, .02)], .07, wd, BM)
    N = Y.Nodo((0, 0, 0), .0, .62, par=None)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    ST = [Y.stone((0, 0, 0), .20 + .05 * (i % 3), i) for i in range(5)]
    A.key(1.2, (0, 1, 1.4))

    def anim(t, lt, u):
        F.set(t)
        d = seg(u, .12, .30)
        a = lerp(-.02, .30, ease(d)) + .05 * math.exp(-5 * max(0, u - .30) * 4) * math.sin(lt * 9) * (u > .3)
        BM.rotation_euler.y = -a
        M_ = lambda x, zz=.08: BM.matrix_basis @ Vector((x, 0, zz))
        bpy.context.view_layer.update()
        c = M_(-2.3)
        N.E.location, N.E.rotation_euler = c, (0, -a, PI / 2 * -1 + 0)
        N.set(t, look=(-.55, .05), jaw=Y.chew(t), lid=.25)
        s = math.sin(lt * 3)
        p = M_(1.75)
        z.location, z.rotation_euler = p, (0, 0, -.35)
        zi(T, t, z, (.50, -.22, 1.40 + .05 * s, -1., 0), (-.40, -.36, 1.36 - .03 * s, .4, .3), 1, yaw=-.35, pitch=.08, brows=.9, blink=lt - 2.2)
        p = M_(2.55)
        bu(T, t, lt, b, p.x, p.y, -.45, z=p.z, look=(-.5, -.5), wide=.9, brow=1, tilt=.08 * s, arms=(1.8, 1.8), blink=lt - 1.3)
        for i, o in enumerate(ST):
            o.location = M_(1.05 + .22 * (i % 3), .25 + .22 * (i // 3)) + Vector((0, .22 * (-1) ** i, 0))
        cam((lerp(-1.4, 1.2, ease(u)), lerp(-3.9, -3.5, u), lerp(.8, 1.5, u)), (lerp(.0, .55, u), 1.8, lerp(1.0, 1.45, u)), 20, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_menu(S, T):
    """And what does it eat? Knights? Burghi peeps out from under his shield like a tortoise."""
    h, F = Y.land(ferns=70, seed=13)
    b = Y.burghi()
    LI = Y.lid(None, 1.25)
    N = Y.Nodo((2.1, 5.4, 0), -.4)
    A.key(1.2, (0, .2, .9))

    def anim(t, lt, u):
        F.set(t)
        N.set(t, look=(.2, .15), jaw=Y.chew(t))
        s = math.sin(lt * 20) * .008
        k = ease(seg(u, .15, .45))
        bu(T, t, lt, b, 0, .2, .05, z=-.30 + .22 * k + s, look=(.6 * math.sin(lt * 2), .1), wide=1, brow=1, tilt=.06, arms=(1.0, 1.0), blink=lt - 1.3)
        LI.location = (.02, -.10, lerp(.62, .36, k) + s)
        LI.rotation_euler = (lerp(-.9, -.25, k), .10, .1 * math.sin(lt * 2))
        cam((lerp(.55, -.55, ease(u)), lerp(-2.0, -1.7, u), lerp(.55, .85, u)), (.12, .2, lerp(.72, .82, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_salad(S, T):
    """Vegetables! Close: the wide beak takes a whole fern in one bite, slurps the frond in like a noodle; green juice; an eyebrow of plates goes up."""
    h, F = Y.land(ferns=60, seed=14, clear=1.6)
    N = Y.Nodo((.22, 2.45, 0), -.20)
    J_ = Y.Ferns([(-.52, .32, .0, .42, "f")], 3)
    FR = K.empty("fr", (0, 0, 0))
    v, f = Y.J.leaf("f", L=1., W=.24, bend=1.0, teeth=24)
    LV = K.mesh("lv", v, f, Y.greens()[0], FR)
    LV.scale = (.8,) * 3
    A.key(1.3, (0, .6, .9))

    def anim(t, lt, u):
        F.set(t), J_.set(t, 1.4)
        c = Y.chew(t)
        N.set(t, look=(-.12 + .06 * math.sin(lt * 2), .16 + .03 * math.sin(lt * 7.5)), jaw=c, lid=.18, eye=(-.3, .1))
        bpy.context.view_layer.update()
        m = N.J.matrix_world @ Vector((0, -.42, .03))
        pull = ease(seg(u, .15, .75))
        FR.location = m + Vector((.02, .80 * pull - .02, .02))
        FR.rotation_euler = (-.25 + .1 * math.sin(lt * 7.5), 0, .10 + .15 * math.sin(lt * 5))
        cam((lerp(-1.05, -.75, ease(u)), lerp(-1.15, -.8, u), lerp(.65, .95, u)), (lerp(-.22, -.18, u), .5, lerp(.72, .76, u)), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_halt(S, T):
    """Halt, beast! The knight, tiny, sword up, in the middle of the path; the enormous head comes from the side into the picture above him."""
    h, F = Y.land(ferns=70, seed=15, path=lambda y: .3)
    N = Y.Nodo((1.45, 4.6, 0), -.22, 1.15)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(1.2, (0, .5, 1.))

    def anim(t, lt, u):
        y = lerp(5.0, 3.35, u)
        F.set(t, 1.2)
        N.E.location = (1.45, y, 0)
        N.set(t, walk=lt * 1.2, look=(-.08, .02), jaw=Y.chew(t), lid=.3)
        s = math.sin(lt * 6)
        bu(T, t, lt, b, -.25, .20, .25 + PI * .0, look=(.5, .4), wide=.5, brow=-.7, tilt=.05 * s, arms=(1.35, 2.7 + .1 * s), blink=lt - 1.)
        Y.arm(b, LI, SP, tip=.1)
        cam((lerp(-1.5, -.55, ease(u)), lerp(-2.2, -2.0, u), lerp(.45, .7, u)), (lerp(.1, .15, u), 1.2, lerp(1.05, 1.10, u)), 22, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_past(S, T):
    """Munch, munch. It walks past, belly like a ship over the small knight; he turns with it like a weather vane; the last spine flips his pot round."""
    h, F = Y.land(ferns=70, seed=16, clear=2.2)
    N = Y.Nodo((0, 0, 0), PI / 2)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    PT = bpy.data.objects["kpot"]
    A.key(1.2, (0, .5, 1.))

    def anim(t, lt, u):
        x = lerp(-2.6, 3.4, u)
        N.E.location = (x, 1.75, 0)
        N.set(t, walk=x + 4, look=(.0, .02), jaw=Y.chew(t), lid=.35)
        F.set(t, 1., (x, 1.75, 1.6))
        a = math.atan2(x + 1.6, 1.4)
        bu(T, t, lt, b, .1, .35, PI + -a * .9, look=(0, .15), wide=.8, brow=.6, tilt=.05, arms=(1.2, lerp(2.6, 1.0, seg(u, .3, .8))), blink=9)
        Y.arm(b, LI, SP, tip=lerp(.1, -.7, seg(u, .3, .8)))
        PT.rotation_euler.z = 0
        PT.rotation_euler = (-.08, .07, 7 * ease(seg(u, .72, 1.)))
        cam((lerp(-.9, .9, ease(u)), lerp(-3.0, -2.8, u), lerp(.85, 1.2, u)), (lerp(-.35, .35, u), 1.2, lerp(.95, 1.0, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_unseen(S, T):
    """I think... it did not see you at all. Ziad picks a fern leaf off the crushed spoon; far behind the copper back sinks into the green; Burghi stands frozen, still in fighting pose."""
    h, F = Y.land(ferns=70, seed=17, path=lambda y: 1.6)
    N = Y.Nodo((1.9, 5.6, 0), PI - .25)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(1.2, (0, .3, 1.1))

    def anim(t, lt, u):
        F.set(t)
        N.E.location.y = lerp(5.4, 7.6, u)
        N.set(t, walk=lt * 1.1)
        g = math.sin(lt * 2.2)
        k = ease(seg(u, .3, .5))
        z.location, z.rotation_euler = (-.62, .35, 0), (0, 0, .65)
        zi(T, t, z, (lerp(.28, .46, k), lerp(-.28, -.36, k), lerp(1.06, 1.18 + .02 * g, k), -.4, .4), (-.26, -.26, 1.06, .3, .3), 1, yaw=.3, pitch=.12, brows=.7, blink=lt - 1.7)
        s = .01 * math.sin(lt * 26)
        bu(T, t, lt, b, .45, .15, -.10 + s, look=(lerp(0, -.8, k), .1), wide=.8, brow=lerp(-.7, .9, k), tilt=.03 + s, arms=(1.3, 2.4), blink=9)
        Y.arm(b, LI, SP, tip=lerp(.1, 1.0, seg(u, .55, .7)))
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.3, -2.0, u), lerp(1.4, 1.2, u)), (lerp(.0, .1, u), .5, lerp(1.08, 1.12, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim
