"""FILM 3, scene 7: the sleeping giant.

Lines: 0 B one moment, who named it Enceladus? | 1 Z that is a giant in the myths of Greece | 2 Z they buried him under a volcano, and said: whenever he breathes, the volcano erupts | 3 B and did they know the moon sprays? |
4 Z never! they named it more than a hundred years before that | 5 B so they gave the moon the name of someone who blows... and the moon was blowing | 6 Z coincidence | 7 B I do not like coincidences. walk softly, he may be asleep | 8 Z that is our car
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import space3 as S3
    import vents as V
    from f303_powder import field, pair
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 2, "Virgil, Aeneid III"), (4, 4, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_ride)), dict(t0=w(1) - .3, f=live(s_vase)), dict(t0=w(2) - .3, f=live(s_bury)), dict(t0=w(2, 3) - .2, f=live(s_breath)), dict(t0=w(2, 6) - .2, f=live(s_erupt)),
            dict(t0=w(3) - .3, f=live(s_know)), dict(t0=w(4) - .3, f=live(s_scope)), dict(t0=w(5) - .3, f=live(s_think)), dict(t0=w(5, 6) - .3, f=live(s_blow)), dict(t0=w(6) - .3, f=live(s_shrug)),
            dict(t0=w(7) - .3, f=live(s_toes)), dict(t0=w(7, 5) - .3, f=live(s_lump)), dict(t0=w(8) - .4, f=live(s_car))]


def s_ride(S, T):
    """He got off the moon-bus and still has the question."""
    g, h, F = field(31., sat=(-15, 50, 14))
    z, b = pair(h, .55, -.42, -.35, .45)
    S3.lights(1., (0, 0, 1.1))
    P = S3.puff(240, 3, .05)

    def anim(t, lt, u):
        F.move(t)
        k = seg(lt, 0, .55)
        b.location.z = h(-.42, 0) + 1.6 * (1 - k) ** 1.6
        P((-.42, 0, h(-.42, 0)), seg(lt, .5, 1.6), 1.6)
        C.act(t, T.amp(t, "B"), look=(.6, .5), wide=.2, brow=.8, tilt=.18, arms=(.3, 2.2), blink=lt - 1.2)
        hands(z, HANG)
        K.face(z, brows=.2, yaw=.35, pitch=.05, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.6, -2.9, u), lerp(1.0, 1.5, u)), (0, 0, 1.12), 29, roll=lerp(-.09, .07, u))
        return {}
    return anim


BLK, TER = (.012, .008, .008), (.78, .24, .055)


def clay(n=0):
    return K.pbr("clay", TER, .42, coat=.35, bump=.05, bscale=30), K.pbr("slip", BLK, .55, coat=.12)


def man(x=0., z=0., s=1., arm=0., club=True, m=None, y=0.):
    """A black-figure giant in profile: flat shapes with scratched lines. Returns (root, arm, head)."""
    b = clay()[1]
    R = K.empty("gi", (x, y, z))
    sc = K.pbr("scr", TER, .5)

    def flat(name, pts, par, mm=b, yy=0., th=.05):
        n = len(pts)
        o = K.mesh(name, [(p[0], yy, p[1]) for p in pts], [tuple(range(n))], mm, par, smooth=False)
        o.modifiers.new("s", "SOLIDIFY").thickness = th
        return o

    def blob(name, c, rx, rz, par, a=0., mm=b, yy=0.):
        p = [(c[0] + rx * math.cos(t) * math.cos(a) - rz * math.sin(t) * math.sin(a), c[1] + rx * math.cos(t) * math.sin(a) + rz * math.sin(t) * math.cos(a)) for t in np.linspace(0, 2 * PI, 40, endpoint=False)]
        return flat(name, p, par, mm, yy)
    blob("t", (0, 1.35), .36, .52, R)
    blob("h", (.02, .92), .30, .26, R)
    for q, (a, c, d) in enumerate((((-.10, .90), (-.42, .55), (-.50, .06)), ((.12, .90), (.46, .62), (.42, .06)))):
        K.tube("lg", [(a[0], 0, a[1]), (c[0], 0, c[1]), (d[0], 0, d[1])], .13, b, R, (1.35, 1., .55)).scale = (1, .35, 1)
        blob("ft", (d[0] + .12, .05), .20, .07, R)
    H = K.empty("hd", (.06, 0, 1.92), R)
    blob("hh", (.02, .12), .20, .24, H)
    flat("ns", [(.18, .16), (.33, .06), (.17, .02)], H)
    flat("bd", [(.20, .02), (.36, -.24), (.10, -.30), (-.12, -.06)], H)
    for i in range(7):
        blob("cu", (-.16 + .055 * i, .30 + .05 * math.sin(i * 1.4)), .07, .07, H)
    blob("e0", (.10, .13), .065, .038, H, 0, K.pbr("bn", (.95, .86, .66), .5), -.035)
    blob("e1", (.115, .13), .026, .030, H, 0, b, -.060)
    for i in range(3):
        K.tube("sl", [(-.22 + .02 * i, -.035, 1.62 - .20 * i), (0, -.035, 1.55 - .20 * i), (.22 - .02 * i, -.035, 1.62 - .20 * i)], .009, sc, R)
    A = K.empty("ar", (.06, -.03, 1.66), R)
    K.tube("a0", [(0, 0, 0), (.40, 0, -.10), (.62, 0, .28)], .10, b, A, (1.3, 1., .7)).scale = (1, .35, 1)
    if club:
        K.tube("cb", [(.56, 0, .10), (.68, 0, .50), (.86, 0, 1.05)], .10, b, A, (.5, .9, 1.7)).scale = (1, .4, 1)
    R.scale = (s,) * 3
    return R, A, H


def key(z, x0, x1, m, y=0., s=.16):
    """A Greek key band."""
    x = x0
    while x < x1 - s:
        p = [(0, 0), (0, 1), (1, 1), (1, .3), (.5, .3), (.5, .62)]
        K.tube("gk", [(x + a * s * .8, y, z + b * s) for a, b in p] + [], .014, m)
        x += s * 1.12


def s_vase(S, T):
    """A clay vase the size of a house turns in golden light, and on it a painted giant swings his club."""
    K.world((.10, .025, .015), 1)
    V.glow("wv", (1, .42, .08), .55, (0, 5, 1.6), (6, 1, 4))
    cl, sl = clay()
    pr = [(0, 0), (.42, 0), (.46, .06), (.34, .16), (.62, .60), (1.02, 1.25), (1.12, 1.75), (.96, 2.25), (.55, 2.60), (.40, 2.75), (.38, 3.10), (.56, 3.22), (.58, 3.30), (.46, 3.32)]
    P = [Vector((a, 0, b)) for a, b in pr]
    pts = []
    for i in range(len(P) - 1):
        for k in range(8):
            u = k / 8
            a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
            pts.append(.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    n = 160
    R = K.empty("vase")
    v = [(max(0, p.x) * math.cos(2 * PI * i / n), max(0, p.x) * math.sin(2 * PI * i / n), p.z) for p in pts for i in range(n)]
    o = K.mesh("vs", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pts) - 1) for i in range(n)], cl, R)
    o.data.materials.append(sl)
    mi = [0] * len(o.data.polygons)
    for f in o.data.polygons:
        z = f.center.z
        mi[f.index] = 1 if z < .62 or z > 2.62 or .98 < z < 1.02 or 2.24 < z < 2.29 else 0
    o.data.polygons.foreach_set("material_index", mi)
    for s in (-1, 1):
        K.tube("hn", [(s * .42, 0, 3.05), (s * .95, 0, 3.05), (s * 1.12, 0, 2.55), (s * .92, 0, 2.20)], .07, sl, R)
    rad = lambda z: float(np.interp(z, [p.z for p in pts], [p.x for p in pts]))
    G, A, H = man(0, 0, .43)
    # the painted man is bent round the belly of the vase: every vertex goes onto the surface
    bpy.context.view_layer.update()
    ob = [q for q in G.children_recursive if q.type == "MESH" or q.type == "CURVE"]
    BD = []
    dg = bpy.context.evaluated_depsgraph_get()
    for q in ob:
        me = bpy.data.meshes.new_from_object(q.evaluated_get(dg))
        BD.append((q, me, np.array([tuple(w.co) for w in me.vertices], np.float64)))
    NEW = []
    for q, me, co in BD:
        w = bpy.data.objects.new("b" + q.name, me)
        bpy.context.scene.collection.objects.link(w)
        w.parent = R
        NEW.append((w, q, co))
        q.hide_render = True
    for z in (.70, 2.32):
        s = .13
        k = 0
        r_ = rad(z + .06) + .004
        m = int(2 * PI * r_ / (s * 1.12))
        for k in range(m):
            a0 = 2 * PI * k / m
            K.tube("gk", [(rad(z + b * s) * 1.004 * math.cos(a0 + a * s * .8 / r_), rad(z + b * s) * 1.004 * math.sin(a0 + a * s * .8 / r_), z + b * s) for a, b in ((0, 0), (0, 1), (1, 1), (1, .3), (.5, .3), (.5, .62))], .011, sl, R)
    K.prim("cylinder", "fl", K.pbr("fl", (.16, .035, .02), .25, coat=.8), None, loc=(0, 0, -.05), radius=6, depth=.1, vertices=90)
    K.light("AREA", (-3, -4, 4.5), 420, (1, .82, .55), 2, (0, 0, 1.7))
    K.light("AREA", (3.5, -2, 1.5), 180, (1, .35, .12), 2, (0, 0, 1.7))
    K.light("AREA", (0, 3.5, 4), 260, (1, .65, .3), 2, (0, 0, 2))

    def anim(t, lt, u):
        A.rotation_euler = (0, -.35 - .55 * math.sin(lt * 4.5), 0)
        H.rotation_euler = (0, .12 * math.sin(lt * 4.5 + 1), 0)
        G.location = (-.05, 0, 1.04 + .02 * abs(math.sin(lt * 4.5)))
        bpy.context.view_layer.update()
        for w, q, co in NEW:
            M = np.array(q.matrix_world)
            p = co @ M[:3, :3].T + M[:3, 3]
            r_ = np.interp(p[:, 2], [e.z for e in pts], [e.x for e in pts]) + .030 - p[:, 1] * .25
            a = -PI / 2 + p[:, 0] / 1.05
            w.data.vertices.foreach_set("co", np.stack([r_ * np.cos(a), r_ * np.sin(a), p[:, 2]], 1).astype(np.float32).ravel())
            w.data.update()
        R.rotation_euler = (0, 0, lerp(-1.0, .35, ease(u)))
        cam((lerp(1.4, -.7, ease(u)), lerp(-5.4, -4.0, u), lerp(.8, 1.9, u)), (0, 0, lerp(1.55, 1.68, u)), 30, roll=lerp(.10, -.06, u))
        return {}
    return anim


def friese(hot=0.):
    """The inside of the painting: everything is a flat black shape on burnt orange."""
    K.world((.62, .17, .03), 1)
    cl, sl = K.pbr("clr", TER, .8, bump=.08, bscale=14), K.pbr("slr", (.020, .010, .008), .75, bump=.08, bscale=18)
    K.prim("cube", "bk", K.pbr("bkc", (.80, .25, .055), .7, bump=.12, bscale=14), None, loc=(0, 2.2, 3), scale=(14, .05, 7), size=2)
    return cl, sl


def plate(name, pts, m, y=0., th=.10, par=None):
    n = len(pts)
    o = K.mesh(name, [(p[0], y, p[1]) for p in pts], [tuple(range(n))], m, par, smooth=False)
    q = o.modifiers.new("s", "SOLIDIFY")
    q.thickness, q.offset = th, 0
    return o


def etna(sl, y=0., s=1.):
    r = random.Random(4)
    L = [(-4.2, 0), (-3.0, .7), (-2.1, 1.7), (-1.3, 2.9), (-.62, 3.75), (-.35, 3.62), (0, 3.70), (.35, 3.60), (.62, 3.78), (1.2, 2.95), (2.0, 1.75), (3.1, .75), (4.3, 0)]
    return plate("etna", [(x * s, z * s) for x, z in L], sl, y, .16)


def s_bury(S, T):
    """Gods from above drop a whole mountain on him. Bang."""
    cl, sl = friese()
    G, A, H = man(0, 0, 1.0)
    E = etna(sl, -.25)
    bn = K.pbr("bn", (.95, .86, .66), .5)
    for i in range(5):
        K.tube("sn", [(-1.9 + .1 * i, -.36, 1.3 + .42 * i), (-.9 + .1 * i, -.36, 1.55 + .42 * i), (.2, -.36, 1.35 + .45 * i), (1.2 - .1 * i, -.36, 1.55 + .42 * i), (1.9 - .1 * i, -.36, 1.3 + .42 * i)], .018, bn, E, (.2, 1, 1, 1, .2))
    fl = plate("fl", [(-12, -3), (12, -3), (12, 0), (-12, 0)], sl, -.1, .3)
    P = [K.prim("cylinder", "du", sl, None, rot=(PI / 2, 0, 0), radius=1, depth=.06, vertices=40) for _ in range(16)]
    K.light("AREA", (-4, -7, 6), 900, (1, .85, .65), 3, (0, 0, 2))
    K.light("AREA", (5, -5, 2), 300, (1, .4, .15), 3, (0, 0, 2))
    d = max(.7, T.w(2, 1) - T.w(2) + .35)

    def anim(t, lt, u):
        k = seg(lt, d - .45, d)
        E.location = (0, 0, 6.5 * (1 - k * k))
        sh = .08 * math.exp(-6 * max(0, lt - d)) * math.sin(lt * 70) * (lt > d)
        A.rotation_euler = (0, -.9 - .5 * math.sin(lt * 16) * (lt < d), 0)
        H.rotation_euler = (0, -.55 * seg(lt, d - .55, d - .2), 0)
        G.location = (0, 0, 0)
        for i, o in enumerate(P):
            q = seg(lt, d, d + 1.1)
            s = -1 if i % 2 else 1
            o.location = (s * (4.0 + (.25 * i) * q ** .5), -.4 - .02 * i, .12 + .8 * (i * 7 % 5) * .3 * q)
            o.scale = ((.10 + .09 * (i % 3)) * math.sin(PI * q) + 1e-4,) * 2 + (1,)
        cam((lerp(-1.6, 1.2, ease(u)), lerp(-9.6, -8.6, u), lerp(1.4, 2.2, u) + sh), (0, 0, 2.05 + sh), 27, roll=lerp(-.09, .08, u) + sh * .3)
        return {}
    return anim


def s_breath(S, T):
    """Inside the mountain, cut open: he lies on his back in the dark, and his chest goes up, and down."""
    cl, sl = friese()
    r = random.Random(2)
    K.prim("cube", "blk", sl, None, loc=(0, 1.0, 2), scale=(9, .05, 6), size=2)
    n = 60
    cav = [(3.3 * math.cos(a) * (1 + .05 * math.sin(a * 7)), 1.25 + 1.55 * math.sin(a) * (1 + .05 * math.sin(a * 5))) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
    plate("cav", cav, cl, .8, .05)
    ch = [(-.22, 2.6), (.22, 2.6), (.30, 5.5), (-.30, 5.5)]
    plate("chm", ch, cl, .82, .05)
    G, A, H = man(0, 0, 1.25, club=False)
    G.rotation_euler = (0, -PI / 2, 0)
    G.location = (1.6, .2, .72)
    B = K.prim("cylinder", "ch", sl, None, loc=(-.10, .16, .95), rot=(PI / 2, 0, 0), radius=.62, depth=.05, vertices=60)
    gl = K.pbr("hot", (1, .5, .1), .4, emit=(1, .32, .04), es=2.6)
    W = [K.tube("br", [(0, 0, 0), (.10, 0, .25), (-.06, 0, .5), (.08, 0, .75)], .045, gl, None, (.2, 1, 1, .1)) for _ in range(9)]
    Z_ = [K.prim("cylinder", "bb", gl, None, rot=(PI / 2, 0, 0), radius=.05, depth=.03, vertices=24) for _ in range(12)]
    K.light("AREA", (-3, -7, 5), 700, (1, .85, .65), 3, (0, 0, 1.5))
    K.light("AREA", (5, -5, 1), 300, (1, .4, .15), 3, (0, 0, 1.5))

    def anim(t, lt, u):
        q = .5 - .5 * math.cos(lt * 2 * PI / 1.5)
        B.scale = (1 + .10 * q, .75 + .55 * q, 1)
        A.rotation_euler = (0, 1.9 + .1 * q, 0)
        H.rotation_euler = (0, -.10 * q, 0)
        for i, o in enumerate(W):
            p = (i / 9 + lt * .55) % 1
            x = lerp(-1.35, 0, min(1, p * 2.2))
            o.location = (x + .06 * math.sin(p * 20 + i), .1, 1.35 + 3.6 * p)
            o.scale = (math.sin(PI * p) + 1e-3,) * 3
        for i, o in enumerate(Z_):
            p = (i / 12 + lt * .8) % 1
            o.location = (lerp(-1.3, 0, min(1, p * 2.2)) + .15 * math.sin(i * 7), .05, 1.4 + 3.8 * p)
        cam((lerp(1.8, -1.2, ease(u)), lerp(-8.0, -6.6, u), lerp(1.2, 1.9, u)), (lerp(.2, -.2, u), 0, 1.65), 28, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_erupt(S, T):
    """And the painted mountain sneezes."""
    cl, sl = friese()
    E = etna(sl, -.1, .8)
    fl = plate("fl", [(-12, -3), (12, -3), (12, 0), (-12, 0)], sl, -.1, .3)
    bn = K.pbr("bn", (.95, .86, .66), .5)
    ho = K.pbr("hot", (1, .5, .1), .4, emit=(1, .20, .02), es=2.2)
    wv = plate("sea", [(-12, -1.2)] + [(x, .10 + .10 * math.sin(x * 5)) for x in np.linspace(-12, 12, 220)] + [(12, -1.2)], bn, -.5, .04)
    r = random.Random(6)
    CU = []
    for i in range(16):
        n = 34
        sp = [((.02 + .28 * k / n) * math.cos(k * .36), 0, (.02 + .28 * k / n) * math.sin(k * .36)) for k in range(n)]
        CU.append((K.tube("cu", sp, .045, sl if i % 3 else ho), r.uniform(-1, 1), r.random(), r.uniform(.8, 1.7), (-1) ** i))
    LV = [(K.prim("cylinder", "lv", ho, None, rot=(PI / 2, 0, 0), radius=.09, depth=.05, vertices=30), r.uniform(-1, 1), r.random(), r.uniform(.8, 1.3)) for _ in range(26)]
    bt = K.empty("boat")
    plate("bo", [(-.7, .22), (-.5, 0), (.45, 0), (.75, .34), (.50, .16), (-.45, .16)], sl, -.6, .05, bt)
    plate("sl", [(-.28, .30), (.36, .30), (.30, .85), (-.34, .80)], sl, -.6, .04, bt)
    K.tube("ma", [(0, -.6, .1), (0, -.6, 1.0)], .02, sl, bt)
    K.light("AREA", (-3, -7, 5), 800, (1, .85, .65), 3, (0, 0, 2))
    K.light("POINT", (0, -.8, 3.4), 240, (1, .35, .08), .3)

    def anim(t, lt, u):
        k = seg(lt, .12, .35)
        for o, a, ph, sz, s in CU:
            p = (ph + lt * .42) % 1
            o.location = (a * (.25 + 2.6 * p), -.02 - .1 * ph, 2.95 + 3.4 * p ** .8 * k)
            o.rotation_euler = (0, s * lt * 2.2, 0)
            o.scale = (s * sz * (.3 + 1.7 * p) * k + 1e-3, 1, sz * (.3 + 1.7 * p) * k + 1e-3)
        for o, a, ph, v in LV:
            p = (ph + lt * .75) % 1
            o.location = (a * 2.6 * p, -.25, 2.95 + (5.2 * v * p - 5.6 * p * p))
            o.scale = (k * (1.2 - .6 * p) + 1e-3,) * 3
        bt.location = (lerp(3.2, 4.6, u), 0, .10 + .06 * math.sin(lt * 5))
        bt.rotation_euler = (0, .18 * math.sin(lt * 4), 0)
        wv.location.x = .4 * math.sin(lt * 1.5)
        cam((lerp(-1.4, 1.6, ease(u)), lerp(-7.4, -9.8, u), lerp(1.6, 2.4, u)), (lerp(0, .6, u), 0, lerp(2.4, 2.75, u)), 26, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_know(S, T):
    """Burghi's head pushes itself close to the bowl. His breath would fog it, had he any."""
    g, h, F = field(33., sat=(16, 50, 13))
    z, b = pair(h, .42, -.42, -.7, .75)
    S3.lights(1., (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG)
        K.face(z, brows=.7, lids=.3, yaw=.45, pitch=0, lean=-.05, blink=lt - .9)
        S3.wear(z)
        b.location.x = lerp(-.62, -.48, ease(u))
        C.act(t, T.amp(t, "B"), look=(.7, .4), wide=.4, brow=.9, tilt=-.15, yaw=.15, nod=-.10, arms=(.5, .9), blink=lt - .5)
        cam((lerp(.8, -.8, ease(u)), lerp(-2.9, -2.4, u), lerp(1.55, 1.25, u)), (0, 0, 1.30), 31, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_scope(S, T):
    """An old brass telescope in a window full of night; candle, ink, a quill that writes by itself; in the eyepiece a dot."""
    K.world((.012, .010, .030), 1)
    M14.stars()
    V.glow("w2", (.10, .22, .75), .30, (3, 22, 6), (16, 2, 12))
    wd, br, wl = K.pbr("wd", (.22, .085, .03), .4, coat=.5, bump=.2, bscale=20), K.pbr("br", (.95, .58, .16), .2, 1.), K.pbr("wl", (.34, .16, .10), .85, bump=.2, bscale=8)
    for x, w_ in ((-3.2, 1.5), (3.2, 1.5)):
        K.prim("cube", "w0", wl, None, loc=(x, 1.7, 1.6), scale=(w_, .12, 2.6), size=2)
    for z in (-.35, 3.9):
        K.prim("cube", "w1", wl, None, loc=(0, 1.7, z), scale=(4.6, .12, .85), size=2)
    for x in (-1.7, 0, 1.7):
        K.prim("cube", "w2", wd, None, loc=(x, 1.62, 1.8), scale=(.05, .06, 1.4), bevel=.02, size=2)
    K.prim("cube", "w3", wd, None, loc=(0, 1.62, 1.8), scale=(1.7, .05, .04), bevel=.02, size=2)
    K.prim("cube", "tb", wd, None, loc=(0, .1, .42), scale=(2.4, .95, .05), bevel=.02, size=2)
    X = K.empty("tel", (.15, .35, 1.25))
    for i, (r_, y, l_) in enumerate(((.17, .55, 1.1), (.13, -.20, .55), (.09, -.60, .35))):
        K.prim("cylinder", "t%d" % i, br if i % 2 == 0 else K.pbr("lt", (.30, .04, .03), .4, coat=.6), X, loc=(0, y, 0), rot=(PI / 2, 0, 0), radius=r_, depth=l_, vertices=72, bevel=.012)
        K.prim("torus", "tt", br, X, loc=(0, y - l_ / 2, 0), rot=(PI / 2, 0, 0), major_radius=r_, minor_radius=.018, major_segments=72)
    for a in (-1.0, 1.0, 3.14):
        K.tube("lg", [(.15, .35, 1.10), (.15 + .45 * math.sin(a), .35 + .35 * math.cos(a), .47)], .028, wd)
    # candle, book, quill
    wx = K.pbr("wx", (.95, .85, .62), .4, sss=.4)
    K.prim("cylinder", "ca", wx, None, loc=(-1.15, -.10, .72), radius=.075, depth=.5, vertices=40, bevel=.02)
    K.prim("cylinder", "cp", br, None, loc=(-1.15, -.10, .49), radius=.20, depth=.03, vertices=50)
    fl = K.prim("uv_sphere", "fl", K.pbr("fl", (1, .6, .15), .4, emit=(1, .48, .10), es=14), None, scale=(.035, .035, .09), segments=30, ring_count=20)
    L = K.light("POINT", (-1.15, -.18, 1.12), 70, (1, .58, .22), .08)
    pg = K.pbr("pg", (.92, .84, .64), .8)
    for s in (-1, 1):
        K.terrain("bk", pg, (.62, .74), 20, lambda x, y, s=s: .06 * math.sin(PI * (.5 + s * x / .62)), None).location = (.95 + s * .31, -.32, .50)
    Q = K.empty("ql")
    fe = K.pbr("fe", (.93, .95, 1), .6, sss=.2)
    v = []
    for i in range(24):
        q = i / 23
        w_ = .085 * math.sin(PI * min(1, q * 1.05)) ** .7 if q > .25 else .004
        v += [(-w_, 0, q * .85), (w_ * .6, .02, q * .85)]
    K.mesh("fe", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(23)], fe, Q).modifiers.new("s", "SOLIDIFY").thickness = .004
    ink = K.pbr("ink", (.02, .02, .05), .5)
    pts = [(.72 + .012 * k, -.18 - .06 * (k // 24) + .012 * math.sin(k * 1.9), .565) for k in range(24)]
    W = K.tube("wr", pts, .004, ink)
    M = K.empty("mn", (1.02, 9, 5.2))
    M14.moon(M, .16)
    K.light("AREA", (-2, -4, 3.4), 90, (1, .75, .45), 2, (0, 0, 1))
    K.light("AREA", (1.6, 2.6, 3.2), 120, (.35, .5, 1), 1.5, (.2, .3, 1))

    def anim(t, lt, u):
        X.rotation_euler = (.42, 0, -.10 + .06 * math.sin(lt * .9))
        k = 1 + .12 * math.sin(t * 17) + .08 * math.sin(t * 29)
        fl.location, fl.scale = (-1.15 + .006 * math.sin(t * 13), -.10, 1.05), (.034, .034, .085 * k)
        L.data.energy = 70 * k
        i = min(23, int(u * 26))
        p = pts[i]
        W.data.bevel_factor_end = max(.01, min(1, u * 1.1))
        Q.location, Q.rotation_euler = (p[0], p[1], .565), (.35 + .06 * math.sin(lt * 30), .55 + .05 * math.sin(lt * 23), .2)
        cam((lerp(-1.9, 1.2, ease(u)), lerp(-3.7, -3.0, u), lerp(1.5, 1.9, u)), (lerp(-.15, .35, u), .3, lerp(1.0, 1.1, u)), 26, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_think(S, T):
    """He counts it off on his claws."""
    g, h, F = field(35., sat=(-15, 50, 12))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    S3.lights(1., (0, 0, 1.))

    def anim(t, lt, u):
        F.move(t)
        q = math.sin(lt * 4.5)
        C.act(t, T.amp(t, "B"), look=(.45 * q, -.2 + .6 * u), wide=.2, brow=.4 + .4 * q, tilt=.14 * q, arms=(1.5, 1.2 + .5 * q), blink=lt - .8)
        cam((lerp(1.5, -.9, ease(u)), lerp(-2.7, -2.1, u), lerp(.8, 1.2, u)), (0, 0, 1.12), 30, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_blow(S, T):
    """The little moon puffs its cheeks, and blows, and Saturn's hat of cloud goes askew."""
    K.world((.010, .008, .034), 1)
    M14.stars()
    V.glow("w1", (.40, .08, .70), .35, (-6, 20, 5), (16, 2, 12))
    V.glow("w2", (.02, .35, .60), .30, (8, 22, -2), (14, 2, 12))
    M = K.empty("mn")
    m = M14.moon(M, 1.0, face=True)
    ck = K.pbr("ck", (1, .50, .55), .5, sss=.3)
    CK = [K.prim("uv_sphere", "ck", ck, M, loc=(s * .52, -.78, -.08), scale=(.2, .1, .2), segments=50, ring_count=34) for s in (-1, 1)]
    mo = K.prim("torus", "mo", K.pbr("mm", (.10, .30, .45), .4), M, loc=(0, -1.0, -.16), rot=(PI / 2, 0, 0), major_radius=.09, minor_radius=.035, major_segments=48)
    J = S3.Jets(4200, [(0, 0, 0)], h=5.5, size=.030, r0=.04, r1=1.3, glow_=0)
    J.o.rotation_euler = (PI / 2 + .25, 0, .55)
    K.light("SUN", (0, 0, 0), 3.2, (1, .95, .86), .02, (.5, .75, -.4))
    M14.matte()
    d = max(.7, T.w(5, 9) - T.w(5, 6))

    def anim(t, lt, u):
        k = ease(seg(lt, .0, d)) * (1 - ease(seg(lt, d, d + .3)))
        bl = seg(lt, d, d + .2)
        M.scale = (1 + .10 * k, 1 + .06 * k, 1 + .05 * k)
        M.location = (0, .3 * bl, 0)
        for o in CK:
            o.scale = (.16 + .16 * k, .06 + .16 * k, .16 + .14 * k)
        mo.scale = (.5 + .9 * bl, .5 + .9 * bl, 1)
        J.o.location = (0, -1.05, -.16)
        J.move(t, max(.02, bl), 1.1)
        J.o.hide_render = bl <= 0
        cam((lerp(-2.6, 1.4, ease(u)), lerp(-6.2, -5.4, u), lerp(.9, .2, u)), (lerp(.1, .5, bl), -.6, -.05), 28, roll=lerp(-.15, .12, u))
        return {}
    return anim


def s_shrug(S, T):
    """One word and two shoulders."""
    g, h, F = field(36., sat=(16, 50, 12))
    z = S3.ziad((0, 0, h(0, 0)), .05)
    S3.lights(1., (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .1, .35)) * (1 - .6 * ease(seg(lt, .8, 1.1)))
        hands(z, HANG, ((.62, -.22, 1.34, -1.2, .4), (-.62, -.22, 1.34, -1.2, .4)), k)
        K.face(z, brows=.8 * k, lids=-.2, jaw=T.amp(t, "Z"), pitch=-.03, yaw=.12, blink=lt - .5)
        S3.wear(z)
        cam((lerp(-.9, .4, ease(u)), lerp(-2.5, -2.1, u), lerp(1.25, 1.5, u)), (0, 0, 1.45), 30, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_toes(S, T):
    """On tiptoe over the powder, wrench held like a candle. A wheel cannot tiptoe, but he tries."""
    g, h, F = field(37., sat=(-17, 50, 13), blocks=18)
    z, b = pair(h, .7, -.6, 0, 0)
    W = S3.wrench(None, (0, 0, 0), (0, 0, 0), .55)
    P = S3.puff(80, 5, .035)
    S3.lights(.9, (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        s = lt * 1.6
        x = lerp(-1.1, .9, u)
        hop = abs(math.sin(s * PI))
        b.location = (x, -.3, h(x, -.3) + .16 * hop)
        b.rotation_euler = (0, .10 * math.sin(s * PI), .95)
        b.scale = (1 - .06 * hop, 1 - .06 * hop, 1 + .13 * hop)
        C.act(t, T.amp(t, "B") * .8, look=(.4 * math.sin(lt * 3), -.3), wide=.8, brow=-.7, arms=(1.5, 1.5), blink=lt - 1.1)
        W.location, W.rotation_euler = (x + .30, -.62, h(x, -.3) + .98 + .16 * hop), (0, .1, .4)
        P((x, -.3, h(x, -.3)), (s % 1) * .8, .7)
        zx = x - 1.55
        z.location = (zx, .25, h(zx, .25) + .06 * abs(math.sin(s * PI + 1)))
        z.rotation_euler = (0, .05 * math.sin(s * PI), .75)
        hands(z, ((.34, -.42, 1.28 + .05 * math.sin(s * PI), .3, .6), (-.34, -.42, 1.28 - .05 * math.sin(s * PI), .3, .6)))
        K.face(z, brows=.2, lids=-.3, yaw=-.1, pitch=.05, blink=lt - .7)
        S3.wear(z)
        cam((lerp(-.6, 1.2, ease(u)), lerp(-5.0, -4.3, u), lerp(.6, 1.0, u)), (lerp(-1.0, .3, u), 0, 1.0), 27, roll=lerp(.09, -.08, u))
        return {}
    return anim


def lump(h, W=None):
    """Something big under the snow, and it breathes: a white hill with two dark hollows."""
    n = 150
    sn = K.pbr("sn", S3.SNOW, .55, bump=.2, bscale=20, sss=.15)
    o = K.mesh("lump", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], sn, None)
    X, Y = np.meshgrid(np.linspace(-2.8, 2.8, n), np.linspace(-1.9, 1.9, n))
    base = np.array([[h(x, y) for x in np.linspace(-2.8, 2.8, n)] for y in np.linspace(-1.9, 1.9, n)])
    nz = np.array([[K.fbm(x * 1.4, y * 1.4, 7, 4) for x in np.linspace(-2.8, 2.8, n)] for y in np.linspace(-1.9, 1.9, n)])

    def move(k, y0=2.4):
        q = np.clip(1 - (np.abs(X) / 2.35) ** 3.2, 0, 1) ** .6 * np.clip(1 - (np.abs(Y) / 1.45) ** 3, 0, 1) ** .6
        z = base + q * (1.55 + .22 * k + .10 * nz + .22 * np.exp(-((X + .7) / .8) ** 2)) - .06 * (q < .01)
        o.data.vertices.foreach_set("co", np.stack([X, Y + y0, z], 2).astype(np.float32).ravel())
        o.data.update()
    return o, move


def s_lump(S, T):
    """There. A hill that was not a hill. It hums."""
    g, h, F = field(38., sat=(17, 60, 17), blocks=8)
    o, mv = lump(h)
    b = S3.burghi()
    b.location, b.rotation_euler = (-.75, -1.2, h(-.75, -1.2)), (0, 0, PI - .35)
    S3.lights(.9, (0, 1.5, .9), (-6, -1.5, 3))
    zz = [K.tube("zz", [(-.5, 0, .5), (.5, 0, .5), (-.5, 0, -.5), (.5, 0, -.5)], .10, K.pbr("zm", (.35, .85, 1), .4, emit=(.15, .6, 1), es=1.4)) for _ in range(3)]
    P = S3.puff(120, 6, .04)

    def anim(t, lt, u):
        F.move(t)
        k = .5 - .5 * math.cos(lt * 4.2)
        mv(k)
        for i, q in enumerate(zz):
            p = (i / 3 + lt * .45) % 1
            q.location = (1.2 + .8 * p + .15 * math.sin(p * 9), 1.4, 2.0 + 1.9 * p)
            q.scale = (.13 + .32 * p,) * 3 if p < .9 else (.45 * (1 - p) * 10 * .99 + 1e-3,) * 3
            q.rotation_euler = (0, .25 * math.sin(p * 8), 0)
        C.act(t, T.amp(t, "B"), look=(0, .4), arms=(1.6, 1.6), shake=.8, wide=1.)
        cam((lerp(-2.8, -.2, ease(u)), lerp(-5.4, -4.8, u), lerp(1.0, 1.7, u)), (.1, .6, 1.10), 26, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_car(S, T):
    """Ziad wipes the snow with one sleeve: a yellow door, a red lamp, and the giant says beep."""
    g, h, F = field(38., sat=(-17, 60, 16), blocks=8)
    W = S3.van()
    W["root"].location, W["root"].rotation_euler = (.7, 1.3, h(.7, 1.3) - .05), (0, 0, -.55)
    z = S3.ziad((-1.25, -.35, h(-1.25, -.35)), -.45)
    b = S3.burghi()
    b.location, b.rotation_euler = (-2.35, -.2, h(-2.35, -.2)), (0, 0, .5)
    r = random.Random(8)
    sn = K.pbr("sn", S3.SNOW, .55, bump=.2, bscale=20, sss=.15)
    CL = []
    for i in range(16):
        o = K.prim("ico_sphere", "cl", sn, None, scale=(.2,) * 3, subdivisions=3)
        CL.append((o, r.uniform(-1.4, 1.6), r.uniform(.2, 2.0), r.uniform(1.6, 2.2), r.uniform(.14, .34), r.uniform(-1.2, 1.2), r.uniform(-1.4, -.3)))
    cp = K.prim("uv_sphere", "cp", sn, W["root"], loc=(0, .2, 1.92), scale=(.80, 1.35, .20), segments=60, ring_count=30)
    P = S3.puff(360, 6, .07)
    S3.lights(1.6, (0, .5, .9), (-4, -5, 4))

    def anim(t, lt, u):
        F.move(t)
        S3.van_move(W, t, thrust=0.)
        q = .05 * math.exp(-3 * max(0, lt - .5)) * math.sin(lt * 34) * (lt > .5)
        W["root"].rotation_euler = (q, q, -.55)
        for o, x, y, zz_, s, vx, vy in CL:
            k = seg(lt, .05, 1.5)
            o.location = (x + vx * k * 1.6, y + vy * k * 1.8, zz_ + 1.0 * k - 2.2 * k * k)
            o.scale = (s, s, s * .8)
        P((.5, .7, 1.2), seg(lt, .05, 1.8), 3.2)
        hands(z, HANG, ((.30, -.55, 1.36, 0, .4), HANG[1]))
        K.face(z, brows=-.1, lids=-.35, jaw=T.amp(t, "Z"), yaw=-.40, pitch=.02, blink=lt - .7)
        S3.wear(z)
        C.act(t, 0, look=(.5, .2), wide=lerp(1., .1, seg(lt, .6, 1.0)), brow=lerp(-.8, .5, seg(lt, .6, 1.)), arms=(lerp(1.6, .1, seg(lt, .6, 1.)),) * 2, blink=lt - 1.)
        cam((lerp(-2.8, -.4, ease(u)), lerp(-6.4, -5.8, u), lerp(1.2, 1.7, u)), (-.6, .3, 1.05), 26, roll=lerp(.08, -.06, u))
        return {}
    return anim
