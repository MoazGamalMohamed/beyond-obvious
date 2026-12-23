"""FILM 14, scene 7: the breath of the earth.

Lines: 0 B and who blows into it? | 1 Z deep magma under the ground; its gas rises through the cracks and dissolves in the water | 2 B so the volcano did know! | 3 Z I told you; he did not explode, he breathed |
4 B and why does this lake not let its breath out, like the others? | 5 Z in cold countries the surface water cools and sinks, and the whole lake turns over | 6 Z and here the air is warm all year long, so nothing turns over |
7 B so she is asleep under many blankets! | 8 Z yes, and she holds her breath, year after year | 9 B I will try that too! | (he swells like a balloon and shoots round the lake)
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "EARTH Magazine"), (5, 6, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_who)), dict(t0=w(1) - .3, f=live(s_magma)), dict(t0=w(2) - .3, f=live(s_knew)), dict(t0=w(3) - .3, f=live(s_snore)), dict(t0=w(4) - .3, f=live(s_doctor)), dict(t0=w(5) - .3, f=live(s_cold)),
            dict(t0=w(6) - .3, f=live(s_warm)), dict(t0=w(7) - .3, f=live(s_bed)), dict(t0=w(8) - .3, f=live(s_holds)), dict(t0=w(9) - .3, f=live(s_swell)), dict(t0=T.we(9) + .15, f=live(s_rocket))]


def s_who(S, T):
    """And who blows into it? Burghi bent over a crack in the ground: a puff comes out, his visor claps shut; he opens it: puff, shut again."""
    W_ = L.Country("day", c=(0, 12), r=(11, 9), seed=11., grass=900, clear=((-3, 3), (-9, 2.6)))
    h0 = W_.h(-.35, .1)
    b = L.burghi()
    q = random.Random(2)
    gm = K.pbr("crk", (.10, .04, .008), .9, emit=(1, .40, .04), es=.6)
    for k in range(4):
        a = k * PI / 2 + .3
        P = [(.45 + .16 * i * math.cos(a) * 1.5 + q.uniform(-.03, .03), -.75 + .10 * i * math.sin(a) * 1.3 + q.uniform(-.02, .02)) for i in range(6)]
        K.tube("crk", [(x, y, W_.h(x, y) + .001) for x, y in P], .030, gm, None, [1.3, 1.2, .9, .6, .4, .1])
    M = L.Mist(26, (1, .86, .52), .16, .12, 5, 3.)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        p = (lt / 1.25) % 1
        P, R_ = [], []
        for i in range(26):
            k = (p - .012 * i) * 1.6
            on = 0 < k < 1
            P.append((.45 - .30 * k + .10 * k * math.sin(i * 2.4), -.75 + .30 * k + .08 * k * math.cos(i * 1.9), W_.h(.45, -.75) + 1.25 * k ** .7))
            R_.append((.05 + .20 * k) * math.sin(PI * min(1, max(0, k))) * on)
        M.set(P, R_, .9)
        hit = math.exp(-((p - .42) / .10) ** 2)
        bu(T, t, lt, b, -.35, .1, .62, z=h0, look=(.3, -.5), wide=.7 + .3 * hit, brow=.6, nod=.30 - .42 * hit, arms=(1.2, 1.2 + .8 * hit), blink=9)
        L.visor(seg(p, .38, .46) * (1 - seg(p, .80, .98)))
        cam((lerp(1.5, .1, u), lerp(-3.4, -3.1, u), h0 + lerp(.85, 1.25, u)), (.02, 0, h0 + .92), 30, roll=lerp(-.06, .05, u))
        return {}
    return anim


def section(look="warm", W=13.):
    """A cut through a lake and the ground under it. Returns (surface ground h, floor of the lake)."""
    snow = look == "cold"
    if snow:
        st = [(0, (.62, .72, .62)), (.4, (.40, .58, .54)), (1, (.10, .30, .36))]
    elif look == "deep":
        st = [(0, (.95, .58, .20)), (.4, (.30, .46, .32)), (1, (.02, .22, .26))]
    else:
        st = [(0, (.98, .72, .28)), (.4, (.34, .60, .42)), (1, (.02, .30, .34))]
    K.world((.05, .07, .055), 1)
    H_.gradient((0, 40, -8), (150, 44), st, 1.)
    s = K.light("SUN", (-3, -5, 6), 2.3, (.92, 1, .90) if snow else (1, .80, .48), .06, (0, 0, 0))
    s.visible_glossy = False
    K.light("AREA", (3, -10, 3), 420, (.6, 1, .8), 5, (0, 0, 0)).visible_glossy = False
    h = lambda x: .8 + 1.2 * seg(abs(x), 4.4, 7) + .5 * K.fbm(x * .4, 2, 1, 4)
    fl = lambda x: -4.0 + 4.2 * seg(abs(x), 1.6, 4.6) ** 1.7
    n = 170
    X = np.linspace(-W, W, n)
    top = [h(x) if abs(x) > 4.6 else fl(x) for x in X]
    er = K.pbr("ert", (.18, .085, .032), .95, bump=1., bscale=2.2, col2=(.075, .045, .02), cscale=.7)
    gr = K.pbr("grc", (.80, .88, .80) if snow else (.06, .28, .04), .95, bump=.8, bscale=6, col2=(.55, .72, .66) if snow else (.16, .34, .04), cscale=.8)
    dz = 5 if look != "deep" else 16
    K.mesh("ert", [(x, 0, z) for x, z in zip(X, top)] + [(x, 0, -4 - dz) for x in X], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], er)
    K.mesh("grc", [(x, 0, max(z, -.2)) for x, z in zip(X, top)] + [(x, 16, 1.0 + 2.6 * (.5 + K.fbm(x * .15, 3, 2, 4))) for x in X], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], gr)
    return h, fl


def water(fl, cols, a=.86):
    """The water of the cut in sheets; cols = colours from the top down. Returns the objects."""
    out, m = [], 70
    k = len(cols)
    zz = [-4.0 * (i / k) for i in range(k + 1)]
    for i, c in enumerate(cols):
        w0, w1 = [4.6 if j == 0 else 1.6 + 3.0 * (max(0, (zz[j] + 4.0) / 4.2)) ** (1 / 1.7) for j in (i, i + 1)]
        mt = K.pbr("wtc%d" % i, c, .14, coat=.4, alpha=a, emit=c, es=.55)
        xs = np.linspace(-1, 1, m)
        v = [(x * w0, -.02 - .003 * i, zz[i]) for x in xs] + [(x * w1, -.02 - .003 * i, max(zz[i + 1], fl(x * w1))) for x in xs]
        f = [(j, j + 1, m + j + 1, m + j) for j in range(m - 1)]
        if i == 0:
            v += [(x * w0, 7, 0) for x in xs]
            f += [(j, j + 1, 2 * m + j + 1, 2 * m + j) for j in range(m - 1)]
        o = K.mesh("wtc", v, f, mt)
        out.append(o)
    return out


CR = [[(-.6, -13.2), (-1.3, -11.2), (-.8, -9.4), (-1.5, -7.4), (-.9, -5.6), (-.8, -4.0)], [(.7, -13.0), (1.6, -10.8), (1.0, -9.0), (1.9, -7.0), (1.0, -5.4), (.6, -4.0)], [(.0, -13.4), (.3, -11.6), (-.1, -9.8), (.35, -8.0), (.0, -6.0), (.0, -4.0)]]


def s_magma(S, T):
    """Deep magma under the ground; its gas climbs through the cracks and dissolves in the water. We come down past the lake into the dark earth: a golden chamber swells and sinks like a chest, beads of gold climb the cracks."""
    h, fl = section("deep")
    water(fl, [(.03, .42, .34), (.015, .28, .24), (.008, .18, .17), (.004, .11, .11)])
    gl = K.pbr("mgm", (.62, .07, .003), .5, emit=(1, .16, .003), es=.9, bump=1., bscale=1.6, col2=(.80, .22, .008), cscale=1.)
    MG = K.prim("ico_sphere", "mgm", gl, None, loc=(0, .1, -14.6), subdivisions=6)
    v0 = np.array([v.co[:] for v in MG.data.vertices])
    v0 *= (1 + .22 * np.array([K.fbm(*(v * 1.3), 4) for v in v0]))[:, None]
    MG.data.vertices.foreach_set("co", v0.astype(np.float32).ravel())
    cm = K.pbr("crg", (.5, .10, .006), .6, emit=(1, .20, .004), es=.7)
    for c in CR:
        K.tube("crg", [(x, -.03, z) for x, z in c], .10, cm, None, [1.6, 1.1, .9, 1., .8, .6])
    LI = K.light("POINT", (0, -2.6, -13.0), 600, (1, .42, .10), .8)
    LI.visible_glossy = False
    n = 420
    D = W.Dots(n, (1, .72, .22), 3., "gas")
    q = np.random.default_rng(3)
    c, p, e, g = q.integers(0, 3, n), q.uniform(0, 1, n), q.normal(0, .055, (n, 2)), q.uniform(0, 1, n)
    A = np.array(CR)

    def anim(t, lt, u):
        b = .5 + .5 * math.sin(lt * 1.9 - 1.2)
        MG.scale = (4.6 * (1 + .06 * b), 1.0, 1.9 * (1 + .16 * b))
        gl.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .28 + .42 * b
        cm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .3 + .45 * b
        LI.data.energy = 60 + 70 * b
        k = (p + lt * .16) % 1
        s = np.clip(k / .72, 0, .9999) * 5
        i = s.astype(int)
        f = (s - i)[:, None]
        Pp = A[c, i] * (1 - f) + A[c, i + 1] * f
        w = np.clip((k - .72) / .28, 0, 1)
        x = Pp[:, 0] + e[:, 0] + w * (g - .5) * 3.4
        z = Pp[:, 1] + e[:, 1] + w * 1.7 * g
        D.set(np.stack([x, np.full(n, -.16), z], 1), .040 * (1 - .75 * w) * np.minimum(1, k * 12) * np.minimum(1, (1 - k) * 8))
        d = ease(seg(u, .02, .62))
        r = ease(seg(u, .66, 1.))
        zc = lerp(lerp(1.0, -13.0, d), -6.4, r)
        cam((lerp(-1.6, 1.2, u), lerp(-12.5, -11, d) - 3.0 * r, zc + .8), (0, 0, zc), 30, roll=.06 * math.sin(PI * 2 * u))
        return {}
    return anim


def s_knew(S, T):
    """So the volcano DID know! Burghi whirls round to the small volcano, who had just tried to creep away behind a bush on tiptoe; caught, he grins."""
    W_ = L.Country("day", c=(-1, 12), r=(11, 9), seed=11., grass=900, clear=((-3, 3), (-9, 2.6)))
    b = L.burghi()
    VO = L.Volcano((.5, .35, 0), -.5, .92, rope=False)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        x = lerp(.35, 1.02, seg(u, 0, .34))
        st = 1 - seg(u, .34, .38)
        VO.E.location = (x, .30, W_.h(x, .3) + .06 * abs(math.sin(lt * 10)) * st)
        VO.E.rotation_euler.y = .10 * math.sin(lt * 10) * st
        VO.set(t, (lerp(.8, -.7, seg(u, .36, .42)), .1), .3 + .7 * seg(u, .36, .42), .35 * seg(u, .5, .56), seg(u, .4, .6), .15, -.6, yaw=lerp(.7, -.45, ease(seg(u, .34, .48))))
        k = ease(seg(u, .16, .34))
        bu(T, t, lt, b, -.52, -.05, lerp(-.6, .62, k), z=W_.h(-.52, -.05), look=(.5, 0), wide=.7, brow=-.7, nod=-.04, arms=(1., lerp(.9, 2.05 + .06 * math.sin(lt * 12), k)), blink=lt - .3)
        L.visor(0)
        h0 = W_.h(0, 0)
        cam((lerp(-1.1, .5, u), lerp(-3.7, -3.2, u), h0 + lerp(1.3, 1.1, u)), (.18, 0, h0 + .95), 29, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_snore(S, T):
    """I told you. He did not explode, he breathed. The volcano sleeps in the evening light and breathes; with every breath a white feather before his mouth goes out and comes back."""
    W_ = L.Country("dusk", c=(-1, 12), r=(11, 9), seed=11., grass=900, clear=((-3, 3), (-9, 2.6)), k=1.8)
    h0 = W_.h(.35, .1)
    VO = L.Volcano((.35, .1, h0), .05, 1.05, rope=False)
    z = L.ziad((-.72, .10, W_.h(-.72, .1)), .55)
    lm = L.mat("vol", ())
    lids = []
    for e, p in VO.Y:
        p.hide_render = True
        o = K.prim("uv_sphere", "vol", lm, e, radius=.103, segments=30, ring_count=20)
        K.tube("vmo", [(-.075, -.075, .0), (0, -.106, -.03), (.075, -.075, .0)], .008, L.mat("vmo", ()), e)
    FE = K.empty("fea", (0, 0, 0))
    wm = L.mat("fea", (.95, .92, .80), .9)
    K.tube("fe", [(0, 0, -.10), (.012, 0, 0), (0, 0, .12)], .004, wm, FE)
    for i in range(16):
        zz = -.05 + .0115 * i
        for s in (-1, 1):
            K.tube("fe", [(.006, 0, zz), (s * .035 * math.sin(PI * (i + 2) / 19), .004, zz + .03)], .0045, wm, FE, [1, .4])

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        b = math.sin(lt * 2.0 - .6)
        VO.set(3 * int(t / 3) + 1., (0, 0), 0, .20 + .25 * max(0, -b), 0, .10 + .22 * max(0, -b), 0, squash=.05 * b)
        FE.location = (.35 + .10 * math.sin(lt * 1.3), -.62 + .22 * b, h0 + .66 + .06 * math.sin(lt * 2.6))
        FE.rotation_euler = (.6 * b, .5 + .5 * math.sin(lt * 2.0), .4 * b)
        zi(T, t, z, (.36, -.36, 1.02, -.6, .9), None, ease(seg(lt, .1, .5)), brows=.25, yaw=.30, pitch=.10, blink=lt - 1.4)
        cam((lerp(.9, -.5, u), lerp(-3.3, -2.9, u), h0 + lerp(1.0, 1.2, u)), (-.12, 0, h0 + .98), 30, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_doctor(S, T):
    """And why does this lake not let her breath out like the others? He lies on the pier like a doctor, the stethoscope on the water: rings run from the disc; he listens, frowns."""
    W_ = L.Country("day", c=(0, 9), r=(11, 9.4), seed=11., grass=500)
    L.jetty(0, -2.4, .6, w=.85)
    b = L.burghi()
    st = L.mat("ste", (.03, .10, .08), .4, coat=.6)
    DS = K.empty("dsc", (.62, -.05, .0))
    K.prim("cylinder", "ds", L.STEEL(), DS, radius=.10, depth=.05, vertices=50, bevel=.012)
    K.prim("cylinder", "ds", st, DS, loc=(0, 0, .035), radius=.05, depth=.05, vertices=40, bevel=.01)
    tb = K.tube("ste", [(0, 0, 0)] * 7, .016, st)
    HB = K.empty("hb", (0, 0, 0))
    for s in (-1, 1):
        K.tube("ste", [(s * .40, -.05, .05), (s * .43, -.22, -.12), (s * .20, -.36, -.34), (0, -.38, -.42)], .012, L.STEEL(), HB)

    def anim(t, lt, u):
        x0, y0 = 1.12, -.55
        W_.wave(lambda X, Y: .005 * np.sin(X * 2.1 + t) * np.sin(Y * 1.7 - t))
        W_.grass.set(t)
        bt = max(0, math.sin(lt * 4.2)) ** 4
        bu(T, t, lt, b, -.05, -.2, .62, z=.34, look=(.4, -.5), wide=.2, brow=-.4, nod=.16, tilt=.16, arms=(1.1, 1.05 + .1 * bt), blink=lt - 1.5)
        L.visor(0)
        H = bpy.data.objects["b_head"]
        bpy.context.view_layer.update()
        HB.matrix_world = H.matrix_world @ Matrix.Translation((0, 0, .02))
        a = H.matrix_world @ Vector((0, -.38, -.40))
        e = Vector((.62, -.80, .39 + .01 * bt))
        DS.location = e
        for i, p in enumerate(tb.data.splines[0].bezier_points):
            k = i / 6
            p.co = a.lerp(e + Vector((0, 0, .06)), k) + Vector((.06 * math.sin(PI * k), -.12 * math.sin(PI * k), -.16 * math.sin(PI * k)))
        cam((lerp(1.6, .4, u), lerp(-3.0, -3.0, u), lerp(1.15, 1.55, u)), (.10, -.2, lerp(1.10, 1.18, u)), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def turn(n, seed=2):
    """Gold dots of gas in the water of the cut. Returns set(mode k: 0 lie at the bottom, 1 carried round and out), t."""
    D = W.Dots(n, (1, .66, .14), 2.6, "gld")
    q = np.random.default_rng(seed)
    a, r, z = q.uniform(0, 1, n), q.uniform(0, 1, n), q.uniform(0, 1, n)
    x0 = (a - .5) * 3.6
    z0 = -3.85 + 1.3 * z ** 1.6

    def f(k, t):
        ph = 2 * PI * (a + .16 * t)
        s = np.sign(a - .5)
        R_ = .35 + .65 * r
        cx, cz = s * 1.75, -1.9
        x1, z1 = cx + s * 1.45 * R_ * np.cos(ph), cz + 1.75 * R_ * np.sin(ph)
        up = np.clip((z1 + .45) / .3, 0, 1)
        kk = np.clip(k * 1.5 - z * .5, 0, 1)
        x, zz = x0 * (1 - kk) + x1 * kk, z0 * (1 - kk) + z1 * kk
        gone = np.clip((k - .45 - .5 * r) / .12, 0, 1)
        D.set(np.stack([x, np.full(n, -.16), zz + gone * (.6 - zz + .8 * z)], 1), .042 * (1 - gone))
    return f


def s_cold(S, T):
    """In cold countries the surface water cools and sinks, and the whole lake turns over. Snow falls; the top sheet turns white, gets heavy, goes down like a curtain; below comes up and lets its gold go into the air."""
    h, fl = section("cold")
    cols = [(.42, .70, .62), (.05, .42, .38), (.02, .30, .28), (.01, .20, .20)]
    water(fl, cols[1:2] * 2 + cols[2:], .80)
    q = random.Random(4)
    for i in range(20):
        x = (-1 if i % 2 else 1) * q.uniform(5.0, 11)
        E = K.empty("pin", (x, q.uniform(.5, 5), h(x) - .1))
        E.scale = (q.uniform(.7, 1.2),) * 3
        for j in range(4):
            K.prim("cone", "pn", L.mat("pnn", (.02, .13, .07), .9, bump=.8, bscale=14), E, loc=(0, 0, .75 + .42 * j), radius1=.62 - .13 * j, radius2=.05, depth=.72, vertices=26)
            K.prim("cone", "pn", L.mat("pns", (.85, .92, .84), .9), E, loc=(0, 0, .90 + .42 * j), radius1=.42 - .10 * j, radius2=.03, depth=.48, vertices=26)
        K.prim("cylinder", "pn", L.WOOD(), E, loc=(0, 0, .2), radius=.08, depth=.7, vertices=14)
    n = 70
    CM = L.Mist(n, (.72, .95, .85), .10, .35, 6, 3.)
    r = np.random.default_rng(6)
    a, e, p = r.uniform(-1, 1, n), r.uniform(0, 1, n), r.uniform(.45, .9, n)
    G_ = turn(330)
    SN = W.Dots(260, (.95, 1, .92), .6, "snw")
    X = r.uniform((-10, -1.5, 0), (10, 6, 8), (260, 3))

    def anim(t, lt, u):
        P = X.copy()
        P[:, 2] = .2 + (X[:, 2] - lt * 1.3) % 7.5
        P[:, 0] += .3 * np.sin(lt + X[:, 2])
        SN.set(P, np.full(260, .035))
        k = ease(seg(u, .14, .60))
        Pp, R_ = [], []
        for i in range(n):
            c = seg(k * 1.6 - .6 * abs(a[i]) - .0 * e[i], 0, 1)
            x = a[i] * lerp(4.0, .9 + 1.6 * c, min(1, c * 1.3))
            Pp.append((x, -.10, max(fl(x) + .3, lerp(-.28 - .25 * e[i], -3.5 + .5 * e[i], c))))
            R_.append(p[i] * seg(u, 0, .14))
        CM.set(Pp, R_, .55)
        G_(seg(u, .34, 1.), lt)
        cam((lerp(-2.6, 1.8, u), lerp(-13.5, -11.6, u), lerp(2.6, .8, u)), (0, 0, lerp(-.1, -.7, u)), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_warm(S, T):
    """And here the air is warm all year, so nothing turns over. The same cut in green and gold: heat trembles, the sheets lie as if glued; at the bottom the gold lies closer and closer. On the shore Burghi fans himself."""
    h, fl = section("warm")
    SH = water(fl, [(.10, .62, .46), (.04, .44, .36), (.015, .30, .27), (.006, .19, .19), (.003, .11, .12)], .84)
    TR = [L.flattree((x, y, h(x) - .1), s, i) for i, (x, y, s) in enumerate(((-6.2, .9, 1.), (-8.4, 2.4, 1.2), (6.6, 1.0, 1.05), (8.8, 2.8, 1.2), (-10.6, 1.4, 1.), (10.8, 1.2, .95)))]
    SU = K.prim("uv_sphere", "suu", K.pbr("suu", (1, .7, .2), .5, emit=(1, .62, .14), es=4.), None, loc=(3.4, 30, 9.5), radius=1.7, segments=40, ring_count=26)
    n = 620
    D = W.Dots(n, (1, .64, .12), 2.6, "gld")
    q = np.random.default_rng(4)
    a, z, p = q.uniform(-1, 1, n), q.uniform(0, 1, n), q.uniform(0, 1, n)
    b = L.burghi()
    b.scale = (1.05,) * 3
    FN = K.empty("fan", (0, 0, 0))
    v = [(0, 0, 0)] + [(.34 * math.sin(x), .012 * (-1) ** i, .34 * math.cos(x)) for i, x in enumerate(np.linspace(-1.1, 1.1, 17))]
    K.mesh("fan", v, [(0, i, i + 1) for i in range(1, 17)], L.ORNG(), FN, False)

    def anim(t, lt, u):
        zz = -3.9 + (1.0 + .9 * u) * z ** 1.5
        x = a * (1.5 + 1.5 * z)
        D.set(np.stack([x + .02 * np.sin(lt + p * 9), np.full(n, -.16), zz], 1), .040 * np.clip((u * 1.3 + .45 - p) / .1, 0, 1))
        bx = -5.25
        b.location, b.rotation_euler = (bx, -.35 + .5, h(bx) + .02), (0, 0, .35)
        C.act(t, 0, look=(.3, .4), wide=0, brow=.4, tilt=.10 * math.sin(lt * 1.4), arms=(1., 2.2 + .25 * math.sin(lt * 11)), blink=lt - 1.)
        L.visor(0)
        FN.location, FN.rotation_euler, FN.scale = (bx + .55, -.18, h(bx) + 1.05), (0, .5 + .4 * math.sin(lt * 11), .3), (1.2,) * 3
        cam((lerp(2.2, -1.9, u), lerp(-12.0, -13.0, u), lerp(.6, 2.2, u)), (lerp(.4, -.5, u), 0, lerp(-.7, -.2, u)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


class Lady:
    """The lake as a sleeper: a great round drop with closed eyes and a night cap, in a bed whose blankets are sheets of water. set(t, breath 0..1, held 0..1)."""

    def __init__(self, n=7):
        b = L.WOOD()
        for x, hh in ((-1.55, 1.55), (1.75, .95)):
            Q.box((x, .2, hh / 2), (.06, .95, hh / 2), b, bev=.04)
            for y in (-.75, 1.15):
                K.prim("uv_sphere", "bd", L.ORNG(), None, loc=(x, y, hh + .10), radius=.12, segments=30, ring_count=20)
                K.prim("cylinder", "bd", b, None, loc=(x, y, hh / 2), radius=.07, depth=hh, vertices=20)
        Q.box((.1, .2, .30), (1.65, .92, .10), b, bev=.03)
        Q.box((.1, .2, .48), (1.6, .88, .12), L.CREAM(), bev=.08)
        K.prim("uv_sphere", "pil", L.CREAM(), None, loc=(-1.08, .2, .80), scale=(.42, .72, .20), segments=50, ring_count=30)
        m = self.m = K.pbr("ldy", (.03, .42, .34), .10, coat=1., emit=(.03, .46, .34), es=.18, sss=.3)
        H = self.Hd = K.empty("ldh", (-.92, .10, 1.12))
        K.prim("uv_sphere", "ldy", m, H, scale=(.50, .50, .46), segments=70, ring_count=46)
        dk = L.mat("ldk", (.003, .05, .05), .4)
        for s in (-1, 1):
            K.tube("ldk", [(s * .19 - .09, -.450, .06), (s * .19, -.475, .015), (s * .19 + .09, -.450, .06)], .016, dk, H)
            for i in range(3):
                K.tube("ldk", [(s * .19 - .07 + .07 * i, -.465, .022 + .025 * abs(i - 1)), (s * .19 - .09 + .09 * i, -.51, -.02 + .02 * abs(i - 1))], .008, dk, H, [1, .3])
        self.C = [K.prim("uv_sphere", "ldy", m, H, loc=(s * .30, -.33, -.13), radius=.13, segments=36, ring_count=24) for s in (-1, 1)]
        self.M = K.prim("uv_sphere", "ldk", dk, H, loc=(0, -.485, -.17), scale=(.05, .03, .03), segments=24, ring_count=16)
        c = L.mat("ldc", (.86, .40, .03), .8, bump=.4, bscale=26)
        K.tube("ldc", [(0, .02, .30), (-.10, .04, .55), (-.42, .06, .66), (-.62, .04, .36)], .34, c, H, [1., .60, .34, .10])
        K.prim("torus", "ldc", L.CREAM(), H, loc=(.0, .02, .29), rot=(-.12, -.12, 0), major_radius=.385, minor_radius=.075, major_segments=60)
        K.prim("uv_sphere", "ldc", L.CREAM(), H, loc=(-.63, .03, .30), radius=.10, segments=24, ring_count=16)
        self.Bl = []
        q = random.Random(4)
        nx, ny = 44, 26
        self.g = nx, ny
        for i in range(n):
            k = i / max(1, n - 1)
            col = [lerp(a, b_, k) for a, b_ in zip((.004, .10, .11), (.16, .66, .48))]
            mt = K.pbr("bkt%d" % i, col, .75, bump=.5, bscale=9, sss=.1, emit=col, es=.10)
            o = K.mesh("bkt", [(0, 0, 0)] * (nx * ny), [(a + b_ * nx, a + 1 + b_ * nx, a + 1 + (b_ + 1) * nx, a + (b_ + 1) * nx) for b_ in range(ny - 1) for a in range(nx - 1)], mt)
            o.modifiers.new("t", "SOLIDIFY").thickness = .045
            o.modifiers.new("s", "SUBSURF").render_levels = 1
            self.Bl.append((o, q.uniform(0, 6)))
        self.gl = K.light("POINT", (.35, .2, .95), 0, (1, .56, .14), .2)

    def set(self, t, b=0., held=0.):
        nx, ny = self.g
        X, Y = np.meshgrid(np.linspace(-.62, 1.72, nx), np.linspace(-1, 1, ny))
        for i, (o, p) in enumerate(self.Bl):
            up = .60 + .075 * i
            w = .98 + .035 * i
            belly = (.62 + .17 * b + .42 * held) * np.exp(-((X - .25) / .85) ** 2)
            prof = np.sqrt(np.maximum(0, 1 - np.abs(Y) ** 3.2))
            z = up + belly * prof * (1 - .02 * i) + .02 * np.sin(X * 6 + p) * np.sin(Y * 5 + p)
            z = np.where(np.abs(Y) > .86, z - (np.abs(Y) - .86) * (2.6 + .3 * np.sin(X * 7 + p)), z)
            x = X + .035 * i + .02 * np.sin(Y * 6 + p)
            o.data.vertices.foreach_set("co", np.stack([x, .2 + Y * w, z], 2).astype(np.float32).ravel())
            o.data.update()
        self.Hd.rotation_euler = (.0, -.10 + .03 * b, .10 * math.sin(t * .4))
        self.Hd.location.z = 1.12 + .015 * b
        for c in self.C:
            c.scale = (1 + .75 * held + .1 * b,) * 3
        self.M.scale = (.05 - .02 * held, .03, .012 + .03 * max(0, -b) * (1 - held))
        self.gl.data.energy = 30 * held


def s_bed(S, T):
    """So she is asleep under many blankets! In the round green valley stands a bed as big as a house; the lake lies in it with a night cap, under seven blue blankets; Burghi on a ladder puts on the eighth."""
    W_ = L.Country("dusk", None, h=lambda x, y: .05 * K.fbm(x * .5, y * .5, 1., 3) + 1.9 * seg(math.hypot(x / 1.25, y - 3), 4.5, 15) ** 1.2 * (1.2 + K.fbm(x * .2, y * .2, 3., 3)) * (y > -1), clear=((-3.6, 3.6), (-9, 5)), grass=900, trees=34, k=1.8)
    LD = Lady(7)
    b = L.burghi()
    b.scale = (.62,) * 3
    for x in (-.17, .17):
        K.prim("cylinder", "ldr", L.WOOD(), None, loc=(1.10 + x, -1.35, .55), rot=(-.30, 0, 0), radius=.022, depth=1.35, vertices=16)
    for i in range(5):
        K.prim("cylinder", "ldr", L.WOOD(), None, loc=(1.10, -1.52 + .075 * i, .10 + .24 * i), rot=(0, PI / 2, 0), radius=.016, depth=.36, vertices=14)
    o8, p8 = LD.Bl[-1]

    def anim(t, lt, u):
        W_.grass.set(t)
        br = math.sin(lt * 1.9)
        LD.set(t, br)
        k = ease(seg(u, .28, .62))
        o8.location = (.35 * (1 - k), -.25 * (1 - k), 1.15 * (1 - k))
        o8.rotation_euler = (0, -.10 * (1 - k), 0)
        bu(T, t, lt, b, 1.10, -1.36, 2.5 + .5 * math.sin(lt * .9) - 1.9 * seg(u, .68, .84), z=.98, look=(-.3, .2), wide=.4, brow=.5, arms=(lerp(2.6, 1.2, k), lerp(2.6, 1.2, k)), blink=lt - 1.)
        L.visor(0)
        cam((lerp(2.6, -1.3, ease(u)), lerp(-5.6, -5.0, u), lerp(1.6, 2.3, u)), (lerp(.2, -.05, u), 0, lerp(1.12, 1.12, u)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_holds(S, T):
    """Yes. And she holds her breath, year after year. Near: her cheeks grow round and rounder, under the blankets it begins to shine gold; over her stars go by, leaves, snow of blossoms... years."""
    W_ = L.Country("night", None, h=lambda x, y: .05 * K.fbm(x * .5, y * .5, 1., 3) + 1.9 * seg(math.hypot(x / 1.25, y - 3), 4.5, 15) ** 1.2 * (1.2 + K.fbm(x * .2, y * .2, 3., 3)) * (y > -1), clear=((-3.6, 3.6), (-9, 5)), grass=700, trees=34, k=1.5)
    LD = Lady(7)
    n = 260
    D = W.Dots(n, (.95, .52, .06), .5, "lvs")
    q = np.random.default_rng(3)
    X = q.uniform((-4, -1.4, 0), (4, 4, 4), (n, 3))
    n2 = 150
    G_ = W.Dots(n2, (1, .62, .12), 3., "gld")
    a, r, z = q.uniform(0, 6.3, n2), np.sqrt(q.uniform(0, 1, n2)), q.uniform(0, 1, n2)

    def anim(t, lt, u):
        W_.grass.set(t)
        LD.set(t, .25 * math.sin(lt * 2) * (1 - u), ease(seg(u, .05, .95)))
        P = X.copy()
        P[:, 0] = (X[:, 0] + lt * 1.7 + 4) % 8 - 4
        P[:, 2] = (X[:, 2] - lt * .9 + .3 * np.sin(lt * 2 + X[:, 1] * 3)) % 4 + .1
        D.set(P, np.full(n, .022))
        k = np.clip(u * 1.4 - z * .6, 0, 1)
        G_.set(np.stack([.30 + (.85 * r) * np.cos(a), -.86 + .12 * np.sin(a), .75 + .62 * z * (.6 + .6 * u)], 1), .024 * k * (1 + .3 * np.sin(lt * 4 + a)))
        cam((lerp(.8, -.9, u), lerp(-4.0, -3.4, u), lerp(1.9, 1.45, u)), (lerp(-.10, -.30, u), 0, lerp(1.10, 1.18, u)), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_swell(S, T):
    """I will try that too! He takes a breath: the visor claps shut, the rolls of the suit fill one after the other, he grows round like a ball, lifts off the ground, eyes wide."""
    W_ = L.Country("day", c=(0, 12), r=(11, 9), seed=11., grass=900, clear=((-3, 3), (-9, 2.6)))
    h0 = W_.h(0, 0)
    b = L.burghi()
    B = bpy.data.objects["b_body"]
    qu = [(o, tuple(o.scale), o.location.copy()) for o in B.children if o.name.startswith("qu")]

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = seg(u, .50, 1.)
        for i, (o, s, l) in enumerate(qu):
            g = ease(seg(k * 1.5 - .1 * i, 0, 1))
            e = 1 + .52 * g
            o.scale = (s[0] * e, s[1] * e, s[2] * (1 + 1.1 * g))
        up = .20 * ease(seg(u, .72, 1.))
        bu(T, t, lt, b, 0, 0, .15 + .05 * math.sin(lt * 20) * k, z=h0 + up, look=(0, .25), wide=k, brow=.8, arms=(1.2 + .9 * k, 1.2 + .9 * k), shake=.4 * k, blink=lt - .6)
        L.visor(seg(u, .46, .52))
        cam((lerp(-.8, .5, u), lerp(-2.9, -3.4, u), h0 + lerp(1.2, 1.05, u)), (0, 0, h0 + lerp(1.02, 1.12, u)), 30, roll=lerp(.04, -.05, u))
        return {}
    return anim


def way(k):
    """Where the balloon flies: up, round over the lake in loops, into the water."""
    a = 2 * PI * (k * 2.1)
    r = 3.2 * math.sin(PI * min(1, k * 1.02)) + .3
    return Vector((r * math.sin(a) * 1.35, 5.0 + 2.9 * math.cos(a * .8 + 2.6) * min(1, k * 4) - 4.2 * (1 - min(1, k * 4)) - 2.6 * k ** 3, 1.0 + 2.1 * math.sin(PI * k) + .8 * math.sin(a * 1.7) * k))


def s_rocket(S, T):
    """The visor opens: pffffff. He shoots away like a balloon that somebody let go, loops over the red lake, round a tree, and falls into the water with a plop; rings, one bubble, his helmet comes up."""
    W_ = L.Country("day", c=(0, 7), r=(10, 7.6), seed=11., grass=700, clear=((-3, 3), (-9, 1.4)), k=1.05)
    b = L.burghi()
    b.scale = (.9,) * 3
    B = bpy.data.objects["b_body"]
    qu = [(o, tuple(o.scale)) for o in B.children if o.name.startswith("qu")]
    n = 150
    M = L.Mist(n, (.95, 1, .90), .13, .10, 5, 3.)
    P_ = np.zeros((130, 3))
    D = W.Dots(130, (.92, .55, .30), .4, "spl")
    q = np.random.default_rng(5)
    a, v, w = q.uniform(0, 6.3, 130), q.uniform(.3, 1.4, 130), q.uniform(2., 4.6, 130)

    def anim(t, lt, u):
        kf = .80
        k = seg(u, 0, kf)
        ln = way(1.)
        aft = max(0, u - kf) * (lt / max(u, 1e-3))
        W_.wave(lambda X, Y: .006 * np.sin(X * 2.1 + t) * np.sin(Y * 1.7) + (aft > 0) * .10 * np.sin(6 * np.hypot(X - ln.x, Y - ln.y) - aft * 16) * np.exp(-.7 * np.hypot(X - ln.x, Y - ln.y)) * np.exp(-aft * .8))
        W_.grass.set(t)
        p = way(k)
        d = (way(min(1, k + .01)) - way(max(0, k - .01))).normalized()
        g = 1 - ease(k)
        for o, s in qu:
            o.scale = (s[0] * (1 + .5 * g), s[1] * (1 + .5 * g), s[2] * (1 + g))
        if aft <= 0:
            rot = d.to_track_quat("Z", "Y").to_euler()
            bu(T, t, lt, b, look=(.6 * math.sin(lt * 9), .5), wide=1., brow=.9, arms=(2.6 + .3 * math.sin(lt * 20), 2.4 + .3 * math.cos(lt * 18)), blink=9)
            b.location, b.rotation_euler = p, (rot.x, rot.y, rot.z + lt * 7)
        else:
            z = lerp(-1.6, -.95, ease(seg(aft, .25, .60)))
            bu(T, t, lt, b, ln.x, ln.y, 0, z=z, look=(.3, .3), wide=.4, brow=.6, arms=(1., 1.), blink=aft - .55)
        L.visor(0)
        A, R_ = [], []
        for i in range(n):
            kk = k - .0024 * i
            if kk > 0 and k < 1:
                s = way(kk)
                A.append((s.x + .04 * i / 10 * math.sin(i * 2.4), s.y, s.z + .04 * i / 10 * math.cos(i * 2.1)))
                R_.append((.13 + .003 * i) * (1 - i / n))
            else:
                A.append((0, -30, 0))
                R_.append(1e-3)
        M.set(A, R_, 1.)
        zz = w * aft - 4.9 * aft * aft
        on = (aft > 0) & (zz > -.05)
        D.set(np.stack([ln.x + v * aft * np.cos(a), ln.y + v * aft * np.sin(a), np.maximum(-.1, zz)], 1), np.where(on, .035, 1e-5))
        f = p if aft <= 0 else Vector((ln.x, ln.y, .5))
        cam((lerp(-.6, .5, u), lerp(-5.6, -4.8, u), 2.0), (lerp(f.x * .55, f.x, seg(u, .74, .82)), 4.6, lerp(1.25, 1.1, u) + .30 * (f.z - 1.5) * (aft <= 0) - .55 * seg(u, .78, .92)), lerp(26, 40, ease(seg(u, .76, .94))), roll=.05 * math.sin(lt * 2))
        return {}
    return anim
