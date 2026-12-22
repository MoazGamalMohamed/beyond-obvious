"""FILM 4, scene 4: the prosecution. Ziad is very good. The volcano is very sorry.

Lines: 0 Z my lord! this volcano covered with lava the area of France | 1 B maybe he was cold | 2 Z layers over layers, until they became mountains | 3 B we all get angry sometimes | 4 Z he filled the air with gas, so the world grew warmer |
5 B how many degrees | 6 Z two | 7 B only? the bathroom at home is more dangerous | 8 Z and in the end three quarters of the kinds of living things died | (gasp, the neck swells) 9 B the judge is angry | 10 Z how do you know | 11 B his neck has blown up
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from f402_crowd import bench_set, place
    from f403_accused import SKY, Smoke, court, stand
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 0, "Princeton"), (2, 2, "Princeton"), (4, 6, "Yale (2020)"), (8, 8, "Royal Observatory of Belgium")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_lord)), dict(t0=w(0, 2) - .2, f=live(s_france)), dict(t0=w(1) - .3, f=live(s_cold)), dict(t0=w(2) - .3, f=live(s_cakes)), dict(t0=w(3) - .3, f=live(s_angry)),
            dict(t0=w(4) - .3, f=live(s_gas)), dict(t0=w(5) - .3, f=live(s_howmuch)), dict(t0=w(6) - .3, f=live(s_two)), dict(t0=w(7) - .3, f=live(s_bath)), dict(t0=w(8) - .3, f=live(s_lanterns)),
            dict(t0=T.we(8) + .15, f=live(s_gasp)), dict(t0=T.we(8) + 1.35, f=live(s_swell)), dict(t0=w(9) - .3, f=live(s_balloon)), dict(t0=w(11) - .3, f=live(s_squeezed))]


def lava(name="lv", es=1.15):
    return K.pbr(name, (.30, .012, .0), .5, emit=(1, .085, .0), es=es, bump=.8, bscale=5)


def crust():
    return K.pbr("cru", (.07, .025, .035), .9, bump=1., bscale=6, col2=(.20, .05, .03), cscale=3)


def s_lord(S, T):
    """A bow so deep that the judge looks behind himself."""
    h, P, V, J = bench_set(41, 36)
    stand((-1.35, -1.6, 0))
    z = Q.ziad((-.62, -1.75, 0), 2.75)
    b = Q.burghi(True)
    place(b, 1.35, -1.55, 0, -2.7)

    def anim(t, lt, u):
        Q.sway(P, t)
        k = math.sin(PI * seg(lt, .15, 1.35))
        hands(z, HANG, ((.52, -.20, 1.18, .3, .3), (-.06, -.36, 1.12, .2, 1.1)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=0, jaw=T.amp(t, "Z"), yaw=0, pitch=.35 * k, lean=.30 * k, blink=lt - .8)
        C.act(t, 0, look=(-.8, .1), wide=.2, brow=.2, yaw=.4, arms=(.3, .3), blink=lt - .5)
        J.pose(t, look=(-.5, -.7), lids=.25, pitch=.22, yaw=-.12, frown=.2, blink=lt - .6, arms=(.5, .5))
        cam((lerp(-2.9, -2.2, ease(u)), lerp(-4.2, -4.6, u), lerp(1.0, 1.5, u)), (-.15, 0, 1.75), 27, roll=lerp(-.09, .04, u))
        return {}
    return anim


FRANCE = [(2.5, 51), (4.2, 50), (6.2, 49.4), (8.2, 48.9), (7.5, 47.6), (6.0, 46.3), (7.0, 45.9), (7.0, 45.2), (7.5, 43.8), (6.2, 43.1), (4.8, 43.4), (3.1, 43.1), (3.1, 42.4), (.7, 42.8), (-1.7, 43.4),
          (-1.2, 44.7), (-1.1, 46.0), (-2.2, 47.2), (-4.6, 47.9), (-4.6, 48.5), (-3.0, 48.8), (-1.6, 48.6), (-1.8, 49.7), (-1.2, 49.4), (.2, 49.4), (.3, 49.7), (1.6, 50.2), (1.7, 50.9)]


def slab(name, pts, z0, z1, mat, parent=None, n=5, wob=.0, seed=1):
    """A flat piece with soft edges cut to an outline."""
    r = random.Random(seed)
    P = []
    m = len(pts)
    for i in range(m):
        a, b = Vector(pts[i]), Vector(pts[(i + 1) % m])
        for k in range(n):
            q = k / n
            P.append(a.lerp(b, q) + Vector((r.uniform(-wob, wob), r.uniform(-wob, wob))))
    m = len(P)
    c = sum(P, Vector((0, 0))) / m
    v, f = [], []
    for g, z in ((1.0, z0), (1.0, lerp(z0, z1, .6)), (.965, z1)):
        v += [(*(c + (p - c) * g), z) for p in P]
    f = [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(2) for i in range(m)]
    f.append(tuple(range(2 * m, 3 * m)))
    if sum(P[i].x * P[(i + 1) % m].y - P[(i + 1) % m].x * P[i].y for i in range(m)) < 0:
        f = [x[::-1] for x in f]
    return K.mesh(name, v, f, mat, parent, smooth=False)


def eiffel(loc, s=1.):
    E = K.empty("eif", loc)
    E.scale = (s,) * 3
    m = K.pbr("eim", (.95, .55, .16), .25, 1.)
    for a in (-1, 1):
        for b in (-1, 1):
            K.tube("e0", [(a * .22, b * .22, 0), (a * .12, b * .12, .28), (a * .055, b * .055, .60), (0, 0, 1.15)], .022, m, E, taper=(1.6, 1.2, .9, .4))
    for z, w in ((.28, .135), (.60, .07), (1.0, .03)):
        K.prim("cube", "e1", m, E, loc=(0, 0, z), scale=(w, w, .016), bevel=.006, size=2)
    for a in range(4):
        q = a * PI / 2
        K.tube("e2", [(.20 * math.cos(q) - .16 * math.sin(q), .20 * math.sin(q) + .16 * math.cos(q), .03), (.17 * math.cos(q), .17 * math.sin(q), .22), (.20 * math.cos(q) + .16 * math.sin(q), .20 * math.sin(q) - .16 * math.cos(q), .03)], .012, m, E)
    return E


def s_france(S, T):
    """A country you know, on the judge's table. Then the small mountain sneezes on it."""
    Q.dusk(**SKY)
    wd = K.pbr("tbw", (.36, .15, .05), .5, coat=.3, bump=.5, bscale=5, col2=(.55, .27, .09), cscale=2)
    K.prim("cube", "tb", wd, None, loc=(0, 0, -.10), scale=(4, 3, .10), bevel=.05, size=2)
    k = .26
    pt = [((x - 1.9) * .68 * k, (y - 46.8) * k) for x, y in FRANCE]
    slab("fr0", [(x * 1.05, y * 1.05) for x, y in pt], 0, .045, K.pbr("fr0", (.03, .20, .42), .5, coat=.4), n=6, wob=.004)
    slab("fr1", pt, .04, .10, K.pbr("fr1", (.50, .62, .20), .75, bump=.4, bscale=18, col2=(.80, .66, .30), cscale=3), n=6, wob=.004)
    c0 = Vector((.62, -.15))
    L = slab("la", [(x - c0.x, y - c0.y) for x, y in pt], .0, .035, lava(), None, 6, .012, 3)
    Cs = [slab("cr", [(.13 * r_ * math.cos(a * PI / 3 + i), .11 * r_ * math.sin(a * PI / 3 + i)) for a, r_ in zip(range(6), (1, .8, 1.1, .9, 1.2, .8))], 0, .018, crust(), None, 3, .01, i) for i in range(26)]
    r = random.Random(3)

    def inside(p):
        x, y = p
        c = False
        for (x1, y1), (x2, y2) in zip(pt, pt[1:] + pt[:1]):
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                c = not c
        return c
    CP = []
    while len(CP) < 26:
        p = (r.uniform(-1, 1), r.uniform(-1, 1))
        if inside(p):
            CP.append((Vector(p), r.uniform(.4, .95), r.uniform(0, 6)))
    ef = eiffel((.02, .55, .10), .62)
    TR = [K.prim("ico_sphere", "tre", K.pbr("trm", (.05, .34, .08), .6, bump=.4, bscale=30), None, loc=(p.x * .9, p.y * .9, .13), scale=(.045, .045, .06), subdivisions=3) for p, _, _ in CP[:18]]
    V = Q.Volcano(.30, False)
    V.R.location, V.R.rotation_euler.z = (c0.x, c0.y, .09), -.35
    K.light("AREA", (-2.2, -2.8, 3.2), 190, (1, .82, .62), 1.4, (0, 0, 0))
    K.light("AREA", (3, 2, 2.4), 90, (.5, .35, 1), 1.5, (0, 0, 0))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .85))
        L.location = (c0.x, c0.y, .075)
        L.scale = (.02 + .98 * k, .02 + .98 * k, .3 + 1.2 * k)
        for (p, s, a), o in zip(CP, Cs):
            q = (p - c0) * (.02 + .98 * k)
            o.location = (c0.x + q.x + .01 * math.sin(lt + a), c0.y + q.y, .075 + .034 * (.3 + 1.2 * k))
            o.scale = (s * k + 1e-3, s * k + 1e-3, 1)
            o.rotation_euler.z = a + .1 * lt
        for (p, s, a), o in zip(CP[:18], TR):
            d = (Vector((p.x * .9, p.y * .9)) - c0).length / 1.5
            o.scale = tuple(v_ * (1 - seg(k, d, d + .1)) + 1e-4 for v_ in (.045, .045, .06))
        ef.rotation_euler = (.16 * seg(k, .55, .9), .22 * seg(k, .6, 1) + .03 * math.sin(lt * 12) * seg(k, .5, .6), 0)
        ef.location.z = .10 - .20 * seg(k, .6, 1)
        V.pose(t, cry=.3, look=(-.6, -.6), smile=-1, wide=.5, sq=.05 * math.sin(lt * 10) * (1 - k), blink=lt - .9, arms=(.3, .3))
        cam((lerp(1.7, -.5, ease(u)), lerp(-2.0, -2.35, u), lerp(1.15, 1.75, u)), (.05, .0, .10), 31, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_cold(S, T):
    """Night. A bed. A mountain who has pulled a warm red blanket up to his chin."""
    K.world((.02, .03, .10), .8)
    wl = K.pbr("wl", (.05, .10, .30), .8, bump=.15, bscale=8)
    K.prim("cube", "wal", wl, None, loc=(0, 1.9, 1.5), scale=(4, .05, 2.4), size=2)
    K.prim("cube", "flo", K.pbr("flo", (.22, .09, .05), .5, coat=.3, bump=.3, bscale=9), None, loc=(0, 0, -.05), scale=(4, 3, .05), size=2)
    st = K.pbr("sta", (1, .8, .3), .4, emit=(1, .7, .2), es=1.6)
    r = random.Random(5)
    for i in range(26):
        x, z = r.uniform(-3, 3), r.uniform(1.5, 3.4)
        for a in (0, PI / 4):
            K.prim("cube", "sr", st, None, loc=(x, 1.83, z), rot=(0, a, 0), scale=(.028, .01, .028), size=2)
    wd = K.pbr("bdw", (.60, .30, .10), .4, coat=.5, bump=.3, bscale=7)
    K.prim("cube", "bd0", wd, None, loc=(0, 1.35, .95), scale=(1.55, .08, .95), bevel=.07, size=2)
    K.prim("cube", "bd1", wd, None, loc=(0, 0, .32), scale=(1.55, 1.4, .16), bevel=.06, size=2)
    for q in (-1, 1):
        K.prim("uv_sphere", "bd2", K.pbr("bdg", (1, .6, .15), .25, 1.), None, loc=(q * 1.50, 1.35, 1.95), scale=(.13,) * 3, segments=32, ring_count=20)
    K.prim("cube", "pil", K.pbr("pil", (.85, .88, .95), .8, bump=.2, bscale=5), None, loc=(0, 1.0, .72), scale=(1.1, .32, .20), bevel=.16, size=2)
    V = Q.Volcano(.78, False)
    V.R.location = (0, .55, .46)
    # nightcap
    cp = K.empty("ncp", (0, 0, 2.02), V.B)
    cm, cw = K.pbr("ncm", (.10, .28, .75), .8, bump=.3, bscale=40), K.pbr("ncw", (.95, .95, .98), .9, bump=.6, bscale=30)
    K.tube("nc", [(0, 0, 0), (.02, 0, .35), (.25, -.05, .62), (.62, -.12, .55), (.78, -.14, .22)], .42, cm, cp, taper=(1.02, .72, .42, .2, .06))
    K.prim("torus", "nr", cw, cp, major_radius=.42, minor_radius=.09, major_segments=60)
    K.prim("uv_sphere", "np", cw, cp, loc=(.79, -.14, .12), scale=(.12,) * 3, segments=32, ring_count=20)
    n = 70
    lm = lava("blk", 1.0)
    v = [((i / n * 2 - 1) * 1.72, -1.45 + 2.0 * j / n, 0.) for j in range(n + 1) for i in range(n + 1)]
    bl = K.mesh("blanket", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], lm)
    base = np.array(v, np.float32)
    CR = [K.prim("ico_sphere", "ck", crust(), None, subdivisions=3, radius=1.) for _ in range(20)]
    CP = [(r.uniform(-1.4, 1.4), r.uniform(-1.3, .2), r.uniform(.05, .13)) for _ in CR]
    K.light("AREA", (-2.6, -2.8, 3.2), 150, (.65, .75, 1), 1.6, (0, .3, .9))
    lp = K.light("POINT", (2.0, .4, 1.6), 60, (1, .65, .3), .2)
    SM = Smoke(12, 4, (.35, .35, .5), .09)

    def hz(x, y, t, up):
        e = np.maximum(0, np.abs(x) - 1.45) / .27
        f_ = np.maximum(0, -1.25 - y) / .2
        g = .86 * np.exp(-((x / .95) ** 4) - ((y - .42) / .66) ** 4)
        return .54 + g + .03 * np.sin(x * 5 + t) * np.cos(y * 4 - t * .7) - .45 * np.clip(e, 0, 1) ** 1.4 - .4 * np.clip(f_, 0, 1) ** 1.4

    def anim(t, lt, u):
        sh = .012 * math.sin(lt * 38) * (1 - seg(u, .45, .6))
        up = ease(seg(u, .15, .55))
        w = base.copy()
        w[:, 1] = -1.45 + (w[:, 1] + 1.45) * lerp(.62, .92, up)
        w[:, 2] = hz(w[:, 0], w[:, 1], lt, up)
        bl.data.vertices.foreach_set("co", w.ravel())
        bl.data.update()
        for o, (x, y, s) in zip(CR, CP):
            yy = -1.45 + (y + 1.45) * lerp(.62, .92, up)
            o.location = (x, yy, float(hz(np.float32(x), np.float32(yy), lt, up)))
            o.scale = (s, s * .8, .022)
        V.B.location.x = sh
        V.pose(t, smile=lerp(-.6, .8, up), brow=lerp(-1, .1, up), look=(0, lerp(-.3, .2, up)), arms=(.5, .5), blink=(lt - T.w(1, 2) + T.w(1) - .1), sq=.01 * math.sin(lt * 2), glow=.5)
        V.B.location.x = sh
        cam((lerp(-1.5, .4, ease(u)), lerp(-4.1, -3.7, u), lerp(2.2, 1.7, u)), (0, .3, 1.15), 29, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_cakes(S, T):
    """Layer, layer, layer: a cake for giants, until the clouds are below the top."""
    Q.dusk(top=(.02, .05, .20), mid=(.30, .10, .42), low=(1., .40, .22), sun=(.7, 1, .06))
    K.terrain("gr", K.pbr("grm", (.05, .20, .06), .9, bump=.7, bscale=4, col2=(.16, .20, .04), cscale=1), (60, 60), 120, lambda x, y: .25 * K.fbm(x * .3, y * .3, 3, 4) - .1)
    cols = [((.17, .06, .07), (.34, .13, .10)), ((.30, .12, .09), (.46, .22, .13)), ((.10, .045, .07), (.24, .09, .10))]
    LY = []
    n = 90
    for i in range(20):
        a, b = cols[i % 3]
        m = K.pbr("cy%d" % i, a, .9, bump=.9, bscale=5, col2=b, cscale=2)
        r0 = 2.6 - .085 * i
        v = []
        for g, z in ((1., 0), (1.03, .10), (1., .20), (.86, .225)):
            v += [(g * r0 * (1 + .10 * K.fbm(math.cos(q) * 1.6 + i * .15, math.sin(q) * 1.6, i * .12, 4)) * math.cos(q), g * r0 * (1 + .10 * K.fbm(math.cos(q) * 1.6 + i * .15, math.sin(q) * 1.6, i * .12, 4)) * math.sin(q), z) for q in (2 * PI * k / n for k in range(n))]
        f = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(3) for k in range(n)] + [tuple(range(3 * n, 4 * n))]
        E = K.empty("lyr")
        K.mesh("lym", v, f, m, E)
        g = K.mesh("lyg", [(x * 1.012, y * 1.012, z * .24 + .005) for x, y, z in v[:3 * n]], [x for x in f[:-1] if max(x) < 3 * n], lava("lg%d" % i, 1.), E)
        LY.append((E, .225 * i, g))
    cl = K.pbr("cld", (.95, .72, .80), .9, bump=.3, bscale=3, sss=.3)
    r = random.Random(4)
    CL = []
    for i in range(7):
        E = K.empty("cl", (r.uniform(-4.5, 4.5), r.uniform(-1.8, 3.5) if i % 2 else r.uniform(2.6, 4), r.uniform(2.6, 3.6)))
        for j in range(6):
            K.prim("ico_sphere", "cb", cl, E, loc=(.36 * (j - 2.5), r.uniform(-.1, .1), r.uniform(-.05, .12)), scale=(r.uniform(.24, .42),) * 3, subdivisions=4)
        CL.append((E, r.uniform(-.25, .25)))
    P = Q.plants([(-3.6, -1.0, 0, .55, "t"), (3.7, -.6, 0, .6, "t"), (-4.4, .8, 0, .6, "t"), (4.6, 1.2, 0, .6, "t"), (-3.1, -1.8, 0, .4, "f"), (3.2, -1.7, 0, .4, "p")], 7)
    b = Q.burghi(True)
    b.scale = (.42,) * 3
    K.light("AREA", (-5, -6, 6), 1000, (1, .78, .6), 3, (0, 0, 2))
    K.light("AREA", (6, 2, 5), 700, (.6, .35, 1), 3, (0, 0, 2))
    m2 = T.w(2, len(T.lines[2]["words"]) - 1) - T.w(2) + .3

    def anim(t, lt, u):
        Q.sway(P, t)
        k = 20 * ease(seg(lt, .1, m2 + .35))
        for i, (E, z, g) in enumerate(LY):
            q = seg(k, i, i + 1)
            E.location.z = z + 1.6 * (1 - q) ** 2 if q > 0 else -6
            s = 1 + .10 * math.sin(PI * q)
            E.scale = (s, s, .3 + .7 * q)
            g.scale.z = 1 + .0 * q
            g.hide_render = seg(k, i + 1.2, i + 3) >= 1 and i < 19
        for E, v_ in CL:
            E.scale = (seg(k, 9, 14) + 1e-3,) * 3
            E.rotation_euler.z = v_ * lt
        place(b, 2.1, -2.3, 0, .9)
        C.act(t, 0, look=(-.6, lerp(-.2, 1, u)), wide=.8, brow=-.4, nod=lerp(0, -.35, ease(u)), yaw=-.4, arms=(.6, .6), blink=lt - .6)
        cam((lerp(-.8, 1.6, ease(u)), lerp(-6.2, -8.6, ease(u)), lerp(.6, 3.0, ease(u))), (.15, 0, lerp(.6, 2.35, ease(u))), 27, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_angry(S, T):
    """Burghi, on one elbow, with the wisdom of a whole life of nine months."""
    h, P, V = court(43, n=26)
    b = Q.burghi(True)
    stand((-.55, -.30, 0))
    SM = Smoke(18, 7, (.75, .72, .78), .055)
    S2 = Smoke(18, 8, (.75, .72, .78), .055)
    pk = T.w(3, 1) - T.w(3) + .3

    def anim(t, lt, u):
        Q.sway(P, t)
        V.R.location = (1.05, .75, 0)
        k = ease(seg(lt, pk, pk + .25)) * (1 - ease(seg(lt, pk + .9, pk + 1.2)))
        V.pose(t, cry=.5, look=(-.8, 0), smile=-.6, blink=lt - .9, brow=-.8)
        place(b, -.45, .25, 0, .25)
        C.act(t, T.amp(t, "B"), look=(.6, .1), wide=.15 + .5 * k, brow=lerp(.4, -1, k), yaw=.20, tilt=.12 * (1 - k), arms=(1.35, .3), shake=1.2 * k, blink=lt - .4)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        for s_, M in ((1, SM), (-1, S2)):
            M.move(t, H @ Vector((s_ * .38, 0, .22)), .55, 1.6, k)
        cam((lerp(.75, -.25, ease(u)), lerp(-2.6, -2.3, u), lerp(1.35, 1.25, u)), (.12, .1, 1.20), 29, roll=lerp(-.08, .06, u))
        return {}
    return anim


def globe(par=None, r=1.):
    """A small old world with a face-free smile: blue sea, green lands; not a map of today."""
    E = K.empty("glo", (0, 0, 0), par)
    m = K.pbr("glm", (.0, .16, .42), .25, coat=.8)
    K.prim("uv_sphere", "g0", m, E, scale=(r,) * 3, segments=90, ring_count=60)
    o = K.prim("ico_sphere", "g1", K.pbr("gll", (.10, .38, .08), .8, bump=.6, bscale=7, col2=(.55, .44, .16), cscale=2.4), E, subdivisions=6, radius=r)
    for v in o.data.vertices:
        d = v.co.normalized()
        n = K.fbm(d.x * 1.25 + 3.1, d.y * 1.25, d.z * 1.25 + .6, 5)
        v.co = d * r * (.975 + .07 * min(1, max(0, (n + .02) * 6)) + .02 * max(0, n))
    return E


def s_gas(S, T):
    """The world under a glass lid. The gas comes in, and the world gets a fan and sun glasses."""
    Q.dusk(top=(.04, .02, .16), mid=(.24, .05, .36), low=(.75, .16, .30), sun=None)
    tb = K.pbr("tb2", (.10, .03, .12), .3, coat=.8)
    K.prim("cylinder", "tb", tb, None, loc=(0, 0, -.12), radius=1.75, depth=.16, vertices=96, bevel=.05)
    K.prim("torus", "tr", K.pbr("trg", (1, .6, .16), .2, 1.), None, loc=(0, 0, -.03), major_radius=1.48, minor_radius=.05, major_segments=96)
    G = globe(None, .78)
    G.location.z = .95
    from sea5 import eyes, look
    F = K.empty("gf", (0, 0, .95))
    ey = eyes(F, .15, .20, -.76, .16)
    dk = K.pbr("shd", (.01, .01, .02), .05, coat=1.)
    SG = K.empty("sg", (0, 0, 0), F)
    for q in (-1, 1):
        K.prim("cylinder", "s0", dk, SG, loc=(q * .20, -.90, .16), rot=(PI / 2, 0, 0), radius=.17, depth=.03, vertices=48, bevel=.01).scale = (1, .82, 1)
    K.prim("cube", "s1", dk, SG, loc=(0, -.90, .20), scale=(.07, .012, .02), bevel=.01, size=2)
    mo = K.tube("gm", [(-.13, -.755, -.16), (0, -.775, -.22), (.13, -.755, -.16)], .020, dk, F)
    # glass lid
    d = S3.bowl(1.38)
    d.location.z = 1.02
    for o in d.children:
        if o.name.startswith("bc"):
            o.hide_render = True
    r = random.Random(6)
    gm = [K.pbr("gs%d" % i, c, .95, bump=.3, bscale=3, alpha=.55, sss=.2) for i, c in enumerate(((.90, .62, .12), (.75, .80, .30), (.85, .35, .20)))]
    GS = [(K.prim("ico_sphere", "gp", gm[i % 3], None, subdivisions=4, radius=1.), r.uniform(0, 2 * PI), r.uniform(.98, 1.2), r.uniform(-.9, 1.), r.uniform(.10, .20), r.uniform(0, .5)) for i in range(40)]
    V = Q.Volcano(.42, False)
    V.R.location, V.R.rotation_euler.z = (2.0, -.55, -.78), -.55
    K.tube("pip", [(2.0, -.55, .08), (1.95, -.5, .62), (1.6, -.35, .75), (1.30, -.2, .55)], .075, K.pbr("ppm", (.9, .36, .16), .2, 1.), None)
    sw = K.pbr("swt", (.35, .80, 1), .05, coat=1., emit=(.1, .4, .6), es=.3)
    SW = [(K.prim("uv_sphere", "sw", sw, F, scale=(.03, .02, .045), segments=20, ring_count=14), i) for i in range(4)]
    K.light("AREA", (-3, -4, 4), 330, (1, .84, .7), 1.6, (0, 0, .9))
    K.light("AREA", (3.4, -1, 3), 200, (1, .42, .22), 1.6, (0, 0, .9))
    K.light("AREA", (0, 4, 3), 260, (.6, .3, 1), 2, (0, 0, .9))
    h2 = T.w(4, 3) - T.w(4) + .3

    def anim(t, lt, u):
        k = ease(seg(u, .08, .75))
        G.rotation_euler = (.2, 0, lt * .35)
        F.rotation_euler = (0, .06 * math.sin(lt * 2), .05 * math.sin(lt * 1.3))
        for o, a, rr, z, s, d0 in GS:
            q = ease(seg(u, .05 + d0, .30 + d0))
            b_ = a * q - .2 + .25 * lt
            hr = math.sqrt(max(0, 1 - (z * .82) ** 2))
            o.location = (rr * hr * math.cos(b_), rr * hr * math.sin(b_), 1.0 + z * 1.05 * q - .45 * (1 - q))
            o.scale = (s * q * (.30 if o.location.y < -.62 and abs(o.location.x) < .62 else 1) + 1e-3,) * 3
        g = ease(seg(lt, h2, h2 + .4))
        SG.location = (0, -.6 * (1 - g), .9 * (1 - g))
        SG.scale = (max(1e-3, g),) * 3
        look(ey, .5 * math.sin(lt * 2.2), .3, .15, lt - .8, .3)
        for o, i in SW:
            p = (lt * .8 + i / 4) % 1
            o.location = ((-.42, .44, -.30, .34)[i], -.70 - .05 * p, .38 - .45 * p)
            o.scale = tuple(x * k * min(1, 6 * p) + 1e-4 for x in (.03, .02, .045))
        V.pose(t, cry=0, look=(-.7, .5), smile=-.4, hop=.03 * abs(math.sin(lt * 6)), sq=.04 * math.sin(lt * 12), blink=lt - 1.1)
        cam((lerp(-1.9, .5, ease(u)), lerp(-4.0, -4.6, u), lerp(1.7, 1.35, u)), (.22, 0, .92), 29, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_howmuch(S, T):
    """The lawyer licks a pencil that he does not have a tongue for."""
    h, P, V = court(44, n=26)
    b = Q.burghi(True)
    pd = K.empty("pad", (0, 0, 0))
    K.prim("cube", "p0", K.pbr("pdp", (.93, .85, .62), .8), pd, scale=(.13, .012, .17), bevel=.006, size=2)
    for i in range(5):
        K.tube("p1", [(-.09 + .045 * i, -.012, .19), (-.09 + .045 * i, .0, .21), (-.09 + .045 * i, .014, .19)], .006, K.pbr("pds", (.6, .62, .66), .2, 1.), pd)
    pc = K.empty("pen")
    K.prim("cylinder", "c0", K.pbr("pcy", (1, .55, .02), .35, coat=.6), pc, loc=(0, 0, .12), radius=.016, depth=.22, vertices=6)
    K.prim("cone", "c1", K.pbr("pct", (.9, .68, .42), .6), pc, loc=(0, 0, -.01), rot=(PI, 0, 0), radius1=.016, radius2=.002, depth=.04, vertices=20)

    def anim(t, lt, u):
        Q.sway(P, t)
        V.R.location = (1.5, 1.2, 0)
        V.pose(t, cry=.4, look=(-.8, -.1), blink=lt - .6)
        place(b, -.05, 0, 0, .1)
        k = ease(seg(u, .3, .6))
        C.act(t, T.amp(t, "B"), look=(.3, lerp(-.8, .3, k)), wide=.1, brow=.9, yaw=.1, nod=lerp(.16, 0, k), arms=(1.55, 1.6 + .1 * math.sin(lt * 14) * (1 - k)), blink=lt - .3)
        pd.location, pd.rotation_euler = (-.30, -.52, .92), (-.75, 0, .15)
        pc.location, pc.rotation_euler = (-.24 + .05 * math.sin(lt * 13) * (1 - k), -.56, .96 + .10 * k), (.2, -.75, 0)
        cam((lerp(.6, -.1, ease(u)), lerp(-1.8, -2.1, u), lerp(1.45, 1.25, u)), (0, 0, 1.12), 30, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_two(S, T):
    """A thermometer as tall as a tower. The red goes up: two small steps. Ziad waits for the applause."""
    h, P = Q.jungle(45, n=30, r0=6.5, **SKY)
    E = K.empty("thm", (.75, .9, 0))
    wh, rd = K.pbr("thw", (.96, .93, .86), .3, coat=.8), K.pbr("thr", (.90, .01, .02), .2, coat=1., emit=(1, .02, .02), es=.8)
    K.prim("cube", "t0", wh, E, loc=(0, .10, 2.05), scale=(.42, .06, 2.0), bevel=.20, size=2)
    K.prim("uv_sphere", "t1", rd, E, loc=(0, 0, .55), scale=(.28, .22, .28), segments=48, ring_count=30)
    K.prim("cylinder", "t2", K.pbr("thg", (.75, .82, .88), .05, coat=1.), E, loc=(0, .03, 2.25), radius=.11, depth=3.1, vertices=40)
    col = K.prim("cylinder", "t3", rd, E, loc=(0, -.02, 1.2), radius=.105, depth=1., vertices=40)
    dk = K.pbr("thk", (.05, .03, .05), .6)
    for i in range(15):
        K.prim("cube", "t4", dk, E, loc=(.24 if i % 5 else .21, .035, 1.15 + .19 * i), scale=(.055 if i % 5 else .09, .008, .010 if i % 5 else .016), size=2)
    z = Q.ziad((-.75, .1, 0), .1)
    Q.lamps(1., (0, .3, 1.5))
    K.light("AREA", (-.4, -3.4, 2.6), 90, (1, .9, .8), 1., (.6, .8, 1.8))

    def anim(t, lt, u):
        Q.sway(P, t)
        a = .19 * (ease(seg(lt, .30, .42)) + ease(seg(lt, .62, .74)))
        top = 1.15 + .19 * 5 + a + .015 * math.sin(max(0, lt - .74) * 22) * math.exp(-5 * max(0, lt - .74)) * (lt > .74)
        col.scale.z = top - .6
        col.location.z = .6 + (top - .6) / 2
        k = ease(seg(lt, .1, .35))
        hands(z, HANG, ((.60, -.25, 1.50, -.2, .1), (-.42, -.24, 1.30, -.1, .3)), k)
        K.face(z, brows=.8, lids=.2, jaw=T.amp(t, "Z"), yaw=lerp(.30, .0, seg(u, .5, .7)), pitch=-.06, blink=lt - .9)
        cam((lerp(-.7, .15, ease(u)), lerp(-2.9, -3.8, u), lerp(1.5, 1.7, u)), (.10, .4, 1.72), 27, roll=lerp(-.11, .05, u))
        return {}
    return anim


def s_bath(S, T):
    """The bathroom at home: steam, a duck, and a robot turning the colour of a lobster."""
    K.world((.55, .75, .85), .35)
    tl = [K.pbr("tl%d" % i, c, .12, coat=1.) for i, c in enumerate(((.05, .42, .55), (.85, .92, .94), (.95, .42, .30)))]
    r = random.Random(3)
    me = K.prim("cube", "tile", tl[0], None, loc=(0, 0, -9), scale=(.145, .02, .145), bevel=.015, size=2)
    for i in range(19):
        for j in range(12):
            o = me.copy()
            o.data = me.data.copy()
            o.data.materials[0] = tl[0 if (i + j) % 2 else 1] if j != 7 else tl[2]
            K.link(o)
            o.location = (-2.75 + .305 * i, 1.6, .05 + .305 * j)
    K.prim("cube", "flr", K.pbr("flb", (.88, .80, .68), .2, coat=.8), None, loc=(0, 0, -.05), scale=(4, 3, .05), size=2)
    wh, gd = K.pbr("tbw2", (.97, .96, .94), .1, coat=1.), K.pbr("tbg", (1, .62, .18), .2, 1.)
    n = 80
    v = []
    pr = ((.0, .28), (.72, .26), (.92, .36), (1.02, .62), (1.10, .92), (1.17, .95), (1.17, .90))
    for rr, z in pr:
        v += [(1.18 * rr * math.cos(2 * PI * k / n), .66 * rr * math.sin(2 * PI * k / n), z) for k in range(n)]
    K.mesh("tub", v, [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(len(pr) - 1) for k in range(n)], wh)
    for x in (-.8, .8):
        for y in (-.35, .35):
            K.tube("ft", [(x, y, .30), (x * 1.12, y * 1.15, .16), (x * 1.08, y * 1.1, .02)], .06, gd, None, taper=(1, .8, 1.3))
    wt = K.prim("cylinder", "wat", K.pbr("wtm", (.10, .55, .62), .03, coat=1., bump=.4, bscale=6), None, loc=(0, 0, .80), radius=1., depth=.02, vertices=80)
    wt.scale = (1.24, .69, 1)
    b = C.robot()
    for m_ in ("b_teal",):
        bpy.data.materials[m_].node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, .05, .02, 1)
    red = bpy.data.materials["b_teal"].node_tree.nodes["Principled BSDF"].inputs
    fo = K.pbr("foa", (.98, .98, 1), .6, sss=.3)
    FO = [(K.prim("ico_sphere", "fo", fo, None, subdivisions=3, radius=1.), r.uniform(-.95, .95), r.uniform(-.45, .3), r.uniform(.05, .13)) for _ in range(60)]
    dk = K.empty("duck", (.72, -.18, .86))
    ym = K.pbr("dky", (1, .62, .02), .3, coat=.8)
    K.prim("uv_sphere", "d0", ym, dk, loc=(0, 0, .06), scale=(.13, .10, .09), segments=40, ring_count=24)
    K.prim("uv_sphere", "d1", ym, dk, loc=(-.08, 0, .19), scale=(.075,) * 3, segments=32, ring_count=20)
    K.prim("cone", "d2", K.pbr("dko", (1, .22, .02), .4), dk, loc=(-.17, 0, .18), rot=(0, -PI / 2, 0), radius1=.03, radius2=.008, depth=.07, vertices=20)
    for y in (-.03, .03):
        K.prim("uv_sphere", "d3", K.pbr("dkk", (.01, .01, .01), .1), dk, loc=(-.135, y * 1.6, .215), scale=(.012,) * 3, segments=14, ring_count=10)
    SM = Smoke(30, 5, (.85, .88, .92), .13)
    K.light("AREA", (-2.4, -3, 3.2), 230, (1, .92, .84), 1.6, (0, 0, 1))
    K.light("AREA", (2.6, -1, 2.6), 110, (.6, .85, 1), 1.4, (0, 0, 1))

    def anim(t, lt, u):
        k = ease(seg(u, .15, .8))
        red["Emission Strength"].default_value = .75 * k
        red["Base Color"].default_value = (lerp(0, .6, k), lerp(.36, .05, k), lerp(.40, .04, k), 1)
        b.location = (-.15, .0, .36 + .02 * math.sin(lt * 7))
        b.rotation_euler = (0, 0, .1)
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 3), .1), wide=lerp(.1, .9, k), brow=lerp(.4, -1, k), yaw=.1 * math.sin(lt * 2), arms=(1.9 + .5 * math.sin(lt * 9), 1.9 - .5 * math.sin(lt * 9)), shake=k, blink=lt - .5)
        for i, (o, x, y, s) in enumerate(FO):
            o.location = (x + .01 * math.sin(lt * 2 + i), y, .82 + .03 * math.sin(i * 1.7 + lt * 2))
            o.scale = (s,) * 3
        dk.location.z = .82 + .025 * math.sin(lt * 5)
        dk.rotation_euler = (.12 * math.sin(lt * 4), .10 * math.sin(lt * 5), .3 + .6 * u)
        SM.move(t, (-.1, .30, .9), 1.7, .4)
        cam((lerp(1.3, -.35, ease(u)), lerp(-3.4, -2.9, u), lerp(1.7, 1.5, u)), (.0, 0, 1.18), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def lantern(kind, col, loc):
    """A paper lantern in the shape of an animal's shadow; returns (root, light material, light)."""
    from paper import sheet
    E = K.empty("lan", loc)
    m = K.pbr("lnn", col, .6, emit=col, es=1.6)
    fr = K.pbr("lnf", (.05, .02, .02), .5)
    K.prim("uv_sphere", "l0", m, E, scale=(.33, .12, .36), segments=48, ring_count=32)
    for z, r in ((.35, .10), (-.35, .10)):
        K.prim("cylinder", "l1", fr, E, loc=(0, 0, z), radius=r, depth=.04, vertices=32)
    for x in (-.17, 0, .17):
        K.tube("l3", [(x * .5, -.03, .34), (x * 1.5, -.118 * math.sqrt(max(0, 1 - (x * 1.5 / .33) ** 2)), 0), (x * .5, -.03, -.34)], .006, fr, E)
    K.tube("l2", [(0, 0, .35), (0, 0, 2.6)], .006, fr, E)
    S_ = {
        "fish": [(-.17, 0), (-.08, .08), (.06, .06), (.12, 0), (.20, .07), (.20, -.07), (.12, 0), (.06, -.06), (-.08, -.08)],
        "rex": [(-.16, .10), (-.05, .14), (.02, .10), (.05, .0), (.14, -.02), (.22, .05), (.13, -.08), (.07, -.09), (.08, -.18), (.03, -.18), (.02, -.09), (-.02, -.18), (-.06, -.18), (-.03, -.06), (-.05, .02), (-.08, .0), (-.06, .05), (-.16, .06)],
        "neck": [(-.17, .16), (-.12, .19), (-.08, .15), (-.05, .0), (.06, .02), (.12, -.02), (.22, -.02), (.12, -.07), (.10, -.17), (.06, -.17), (.05, -.08), (-.04, -.08), (-.05, -.17), (-.09, -.17), (-.09, -.03), (-.13, .13)],
        "ptero": [(0, .03), (.12, .10), (.22, .02), (.10, .02), (.04, -.06), (0, -.12), (-.04, -.06), (-.10, .02), (-.22, .02), (-.12, .10)],
        "leaf": [(0, .18), (.09, .08), (.10, -.04), (.02, -.12), (.015, -.19), (-.015, -.19), (-.02, -.12), (-.10, -.04), (-.09, .08)],
        "shell": [(.0, .13), (.10, .10), (.15, 0), (.11, -.10), (.0, -.13), (-.13, -.11), (-.21, -.12), (-.15, -.05), (-.14, .03), (-.10, .10)],
    }[kind]
    o = sheet("shp", [(x * 1.15, z * 1.15) for x, z in S_], (.03, .01, .02), -.135, E, .01)
    l = K.light("POINT", (0, -.35, 0), 9, col, .15, parent=E)
    return E, m, l


def s_lanterns(S, T):
    """Twelve lanterns, one for every kind of life we can think of. A breath. Three are left."""
    K.world((.015, .01, .04), .6)
    K.prim("cube", "bk", K.pbr("bkm", (.05, .015, .08), .9, bump=.3, bscale=3), None, loc=(0, 3.2, 1.5), scale=(8, .05, 5), size=2)
    fl = K.prim("cube", "fl", K.pbr("flm", (.02, .01, .035), .08, coat=1.), None, loc=(0, 0, -.55), scale=(8, 5, .02), size=2)
    cl = ((1, .28, .05), (.10, .75, .55), (1, .62, .10), (.95, .10, .30), (.25, .40, 1.), (.60, .90, .15))
    kd = ("rex", "fish", "neck", "leaf", "ptero", "shell")
    L = []
    for i in range(12):
        x, z = -2.25 + .90 * (i % 6), 1.75 - 1.05 * (i // 6)
        L.append(lantern(kd[(i * 5 + i // 6) % 6], cl[(i * 5 + i // 6 + (i // 6) * 2) % 6], (x + .12 * (i // 6), .0 + .15 * (i % 2), z)))
    keep = (3, 7, 10)
    order = [i for i in (5, 0, 8, 2, 11, 6, 1, 9, 4)]
    z = Q.ziad((-.02, -2.35, -.95), PI)
    K.light("AREA", (0, -4, 4), 26, (.5, .45, 1), 1.5, (0, -2, .6))
    d0 = T.w(8, 2) - T.w(8) + .3
    d1 = T.we(8) - T.w(8) + .2

    def anim(t, lt, u):
        for i, (E, m, l) in enumerate(L):
            q = 1.
            if i in order:
                a = lerp(d0, d1, order.index(i) / 8.6)
                q = 1 - seg(lt, a, a + .16)
                if a - .22 < lt < a:
                    q = .55 + .45 * math.sin(lt * 70)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.6 * q
            m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = tuple(c * (.10 + .9 * q) for c in cl[(i * 5 + i // 6 + (i // 6) * 2) % 6]) + (1,)
            l.data.energy = 9 * q
            E.rotation_euler = (0, .05 * math.sin(lt * 1.6 + i), .12 * math.sin(lt * 1.1 + i * 2))
        hands(z, HANG)
        K.face(z, jaw=T.amp(t, "Z"), yaw=.25 * math.sin(lt * .9))
        cam((lerp(1.0, -.2, ease(u)), lerp(-4.7, -5.6, u), lerp(.75, 1.05, u)), (0, 0, 1.12), 27, roll=lerp(.07, -.03, u))
        return {}
    return anim


def s_gasp(S, T):
    """The whole front row drops what it was eating."""
    h, P = Q.jungle(46, n=40, r0=6.5, **SKY)
    A = [Q.baby((x, y, 0), a, s) for x, y, a, s in ((-1.05, 0, .15, 1.15), (0, -.15, 0, 1.3), (1.05, .05, -.15, 1.1))]
    G = [Q.trike((-2.3, 1.7, 0), .2, .9), Q.trike((2.4, 1.8, 0), -.25, .9)]
    N = Q.longneck((.2, 4.2, -.3), 0, .7)
    Q.lamps(1.1, (0, 0, .9))
    pm = K.pbr("pop", (1, .90, .62), .8, bump=.5, bscale=30, sss=.2)
    r = random.Random(7)
    PC = [(K.prim("ico_sphere", "pc", pm, None, subdivisions=2, radius=r.uniform(.022, .04)), r.choice((-1.05, 0, 1.05)), r.uniform(-.8, .8), r.uniform(1.2, 2.5), r.uniform(-.8, .1)) for _ in range(60)]
    BX = []
    for x in (-1.05, 0, 1.05):
        E = K.empty("bx", (x, -.55, .32))
        for k in range(8):
            a = k * PI / 4 + PI / 8
            K.prim("cube", "bs", K.pbr("bx%d" % (k % 2), ((.85, .04, .05), (.96, .93, .86))[k % 2], .6), E, loc=(.085 * math.cos(a), .085 * math.sin(a), 0), rot=(0, 0, a), scale=(.006, .036, .11), size=2)
        BX.append(E)
    f = .32

    def anim(t, lt, u):
        Q.sway(P, t)
        a = max(0, lt - f)
        k = ease(seg(lt, f - .05, f + .15))
        for i, (R, e) in enumerate(A):
            R.location.z = .16 * math.sin(PI * seg(lt, f, f + .3))
            R.rotation_euler.x = -.14 * k
            for x, p in e:
                x.scale = (1 + .25 * k, 1, 1 + .35 * k)
                p.scale = (1 - .45 * k,) * 3
        for R, e in G + [N]:
            for x, p in e:
                x.scale = (1 + .2 * k, 1, 1 + .3 * k)
                p.scale = (1 - .4 * k,) * 3
        for o, x, vx, vz, vy in PC:
            o.location = (x + vx * a * .8, -.55 + vy * a, max(.03, .42 + vz * a - 3.2 * a * a))
            o.scale = (1e-3 if lt < f else 1,) * 3
        for i, E in enumerate(BX):
            E.location.z = max(.10, .32 + 1.0 * a - 3.2 * a * a) if lt > f else .32
            E.rotation_euler = (2.2 * min(a, .5) * 1.4, .8 * min(a, .5) * (i - 1), 0)
        cam((lerp(-.6, .1, ease(u)), lerp(-3.6, -2.9, ease(seg(u, .2, .6))), lerp(.9, .8, u)), (0, 0, .80), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_swell(S, T):
    """The neck of justice."""
    h, P, V, J = bench_set(47, 36)

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(u, .0, .75))
        J.pose(t, coo=.15 + 1.05 * k, look=(0, -.2), lids=lerp(.15, .45, k), frown=1.2 * k, jaw=.02, pitch=lerp(.10, -.06, k), roll=.015 * math.sin(lt * 40) * k, arms=(lerp(.5, 1.1, k),) * 2, blink=9)
        cam((lerp(.9, .0, ease(u)), lerp(-3.4, -2.6, ease(u)), lerp(2.0, 2.45, u)), (0, 0, lerp(2.62, 2.80, u)), 27, roll=lerp(.09, -.03, u))
        return {}
    return anim


def s_balloon(S, T):
    """Two small people in front of a large red sphere."""
    h, P = Q.jungle(48, n=26, **SKY)
    J = Q.Rex()
    J.R.location, J.R.scale = (.05, 1.75, 2.55), (1.35,) * 3
    z, b = Q.ziad((.62, -.25, 0), -.05), Q.burghi(True)
    Q.lamps(1., (0, .3, 1.5))

    def anim(t, lt, u):
        Q.sway(P, t)
        two = seg(t, T.w(10) - .2, T.w(10) + .1)
        J.pose(t, coo=1.0 + .10 * math.sin(lt * 2.5) + .12 * u, look=(0, -1), lids=.35, frown=1.2, pitch=.10, arms=(.9, .9), blink=lt - 1.2)
        place(b, -.55, -.30, 0, .15)
        C.act(t, T.amp(t, "B"), look=(.7, lerp(.4, .1, two)), wide=.2, brow=lerp(.3, .8, two), yaw=.40, tilt=.05, arms=(.2, lerp(1.0, .5, two)), blink=lt - .5)
        hands(z, HANG, ((.22, -.36, 1.24, .1, .9), HANG[1]), two)
        K.face(z, brows=.6, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(-.15, -.45, two), pitch=0, blink=lt - .9)
        cam((lerp(-.7, .25, ease(u)), lerp(-3.0, -3.6, u), lerp(1.2, 1.4, u)), (.03, .2, lerp(1.55, 1.80, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_squeezed(S, T):
    """The sphere arrives. It is soft and it is not in a hurry."""
    h, P = Q.jungle(49, n=24, **SKY)
    z, b = Q.ziad((.85, -.10, 0), -.25), Q.burghi(True)
    pm = K.pbr("pcm", (.96, .16, .14), .28, coat=.7, sss=.35, bump=.12, bscale=12)
    o = K.prim("uv_sphere", "big", pm, None, segments=96, ring_count=60)
    Q.lamps(1., (0, 0, 1.2))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(u, .05, .85))
        w = 1 + .02 * math.sin(lt * 11)
        r = lerp(.55, 1.02, k)
        o.location = (.12, .62 - .35 * k, 1.55 - .1 * k)
        o.scale = (r * w, r * .8, r / w)
        z.location.x = lerp(.72, 1.04, k)
        z.rotation_euler = (0, .10 * k, -.35)
        hands(z, HANG, ((.40, .05, 1.20, .3, .2), (-.36, -.16, 1.42, -.9, -.4)), k)
        K.face(z, brows=.9, lids=.6, jaw=.15, yaw=-.35, pitch=0, blink=lt - .9)
        b.location, b.rotation_euler = (lerp(-.55, -.88, k), -.25, 0), (0, -.14 * k, .25)
        C.act(t, T.amp(t, "B"), look=(.8, .3), wide=.6, brow=-.5, yaw=.25, tilt=-.12 * k, arms=(.4, lerp(.6, 1.6, k)), blink=lt - .3)
        cam((lerp(.5, -.1, ease(u)), lerp(-2.6, -2.9, u), lerp(1.15, 1.35, u)), (.05, .1, 1.28), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim
