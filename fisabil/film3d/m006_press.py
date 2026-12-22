"""FS-M001 «من على الباب؟», scene 6: the walls hurt. The sea wants to come in.

Lines: 0 B walls hurt | 1 Z the sea | 2 B asleep | 3 Z pressure, look at my cup | 4 B where | 5 Z outside | 6 B it was big | 7 Z a toy | 8 B why | 9 Z air inside | 10 B and us? | 11 Z air |
12 B my will | 13 Z thick ball | 14 B if it cracks | 15 Z we feel nothing | 16 B not reassuring.
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import m001_knock as A
    import m002_button as B2
    import numpy as np
    import sea
    import sea3 as D
    from mathutils import Matrix, Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    from m005_lights import dark, specks, window_out
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_shrink",)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_walls)), dict(t0=w(1) - .3, f=live(s_hands)), dict(t0=w(2) - .25, f=live(s_sleep)), dict(t0=w(3) - .35, f=live(s_slabs)),
            dict(t0=w(3, 5) - .25, f=live(s_string)), dict(t0=w(6) - .3, f=live(s_big)), dict(t0=w(7) - .4, f=live(s_shrink)), dict(t0=w(8) - .3, f=live(s_toy)),
            dict(t0=w(9) - .2, f=live(s_foam)), dict(t0=w(10) - .3, f=live(s_us)), dict(t0=w(11, 0) - .25, f=live(s_lungs)), dict(t0=w(12) - .35, f=live(s_will)),
            dict(t0=w(13) - .3, f=live(s_ball)), dict(t0=w(14) - .4, f=live(s_egg)), dict(t0=w(15) - .3, f=live(s_calm)), dict(t0=w(16) - .35, f=live(s_armour))]


def scope(chest):
    """A stethoscope from Burghi's ears to a point."""
    red = K.pbr("st_r", (.85, .02, .05), .3, coat=.7)
    st = K.pbr("st_s", (.7, .73, .76), .2, 1.)
    H = bpy.data.objects["b_head"]
    K.prim("torus", "st_b", red, H, loc=(0, -.02, .20), rot=(PI / 2, 0, 0), major_radius=.355, minor_radius=.013, major_segments=64)
    d = K.prim("cylinder", "st_d", st, None, radius=.055, depth=.03, vertices=40, bevel=.008)
    cu = K.tube("st_t", [(0, 0, 0)] * 4, .013, red)

    def pose(end, rot):
        d.location, d.rotation_euler = end, rot
        bpy.context.view_layer.update()
        a = H.matrix_world @ Vector((.02, -.10, -.14))
        e = Vector(end)
        for b, p in zip(cu.data.splines[0].bezier_points, (a, a.lerp(e, .33) + Vector((0, -.06, -.16)), a.lerp(e, .70) + Vector((0, -.05, -.12)), e)):
            b.co = p
    return pose


def grip(d=.12, s=1):
    """The point between Burghi's claws."""
    bpy.context.view_layer.update()
    return bpy.data.objects["b_hand.%d" % s].matrix_world @ Vector((0, 0, -d))


def s_walls(S, T):
    """Burghi listens to a pipe like a doctor. The pipe groans."""
    c = C.cabin()
    dark(c, 45)
    z, b = pair(c, .62, -.12, zy=.30, by=-.62, zr=-.35)
    b.rotation_euler = (0, 0, -.30)
    K.light("AREA", (-.2, -2.0, 2.0), 34, (1, .82, .6), .8, (-.2, -.4, 1.2))
    K.light("AREA", (.9, -1.2, .7), 12, (.3, .7, 1), .6, (-.2, -.4, 1.2))
    pm = K.pbr("pp", (.95, .55, .02), .3, coat=.6)
    n, v = 24, []
    zs = [k * .045 for k in range(62)]
    pipe = K.mesh("pipe", [(0, 0, 0)] * (n * len(zs)), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(zs) - 1) for i in range(n)], pm)
    X, Y = -.62, -.74
    put = scope(None)
    rnd = random.Random(2)
    du = [(K.prim("ico_sphere", "du", K.pbr("du", (.95, .75, .45), .9), None, scale=(rnd.uniform(.003, .008),) * 3, subdivisions=1), rnd.uniform(-1.1, .9), rnd.uniform(-1.3, -.3), rnd.uniform(0, 3), rnd.uniform(.5, 1.1)) for _ in range(90)]

    def anim(t, lt, u):
        C.knock(c, t, [])
        gr = [math.exp(-3 * max(0, lt - q)) * (lt > q) for q in (.12, 1.9)]
        g = max(gr)
        c["key"].data.energy = 45 * (1 - .4 * g)
        co = []
        for zz in zs:
            r = .070 + .050 * math.exp(-((zz - (2.3 - 1.1 * lt)) / .13) ** 2) + .035 * math.exp(-((zz - (3.9 - 1.1 * lt)) / .13) ** 2)
            bx = .05 * math.sin(zz * 2.2 + 1.2) + .012 * g * math.sin(t * 70 + zz * 6)
            co += [(X + bx + r * math.cos(2 * PI * i / n), Y + r * math.sin(2 * PI * i / n), zz) for i in range(n)]
        pipe.data.vertices.foreach_set("co", np.array(co, np.float32).ravel())
        pipe.data.update()
        k = ease(seg(lt, .75, 1.0))
        C.act(t, T.amp(t, "B"), look=(lerp(-.8, .6, k), .05), wide=lerp(.1, .9, k), brow=lerp(-.4, -1, k), yaw=lerp(-.25, .35, k), tilt=lerp(-.22, .05, k), arms=(lerp(1.35, 1.2, k), .4), shake=g, blink=lt - .5)
        put((X + .11 + .05 * math.sin(1.1 * 2.2 + 1.2), Y - .05, 1.02), (PI / 2, 0, PI / 2 - .3))
        hands(z, HANG, GUARD, k)
        K.face(z, brows=.8, lids=.3 * g, yaw=-.35, pitch=-.12 * k, blink=lt - 1.4)
        for o, x, y, ph, v_ in du:
            q = (ph + v_ * lt) % 3
            o.location = (x + .02 * math.sin(t * 2 + ph), y, 2.4 - q * .8)
        s = .02 * g * math.sin(t * 47)
        cam((lerp(.55, .05, ease(u)) + s, lerp(-2.05, -1.90, u), lerp(1.40, 1.26, u)), (-.18 + s, -.4, 1.16), 25, roll=.06 * math.sin(lt * 1.4) + .02 * g)
    return anim


def s_hands(S, T):
    """The sea is a giant with two hands of water, and we are the ball."""
    K.world((.02, .10, .20), 1)
    K.Fog(10, 46, (.015, .11, .22), .55)
    L, R = D.water_hand("HandL", 1), D.water_hand("HandR", -1)
    sub = K.submarine()
    sub.scale = (.98,) * 3
    K.head_beams(sub, 900, .35, 7)
    st = specks(150, ((-13, 13), (-3, 20), (-7, 8)), 6, ((.4, .9, 1), (.8, 1, .95)), (.008, .03), 2)
    K.light("AREA", (0, 9, 7), 2600, (.15, .85, 1), 8, (0, 0, 0))
    K.light("AREA", (-7, -8, 6), 1500, (.6, .85, 1), 5, (0, 0, 0))
    K.light("AREA", (7, -5, -5), 900, (.35, .2, 1), 5, (0, 0, 0))
    q0 = T.w(1, 2) - T.w(1) + .3

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.2 * math.sin(t * v + ph), 0, .4 * lt))
        k = ease(seg(lt, .0, 1.3))
        sq = ease(seg(lt, q0, q0 + .35)) * (1 + .12 * math.sin(max(0, lt - q0) * 9))
        x = lerp(6.8, 2.25, k) - .42 * sq
        for o, s in ((L, -1), (R, 1)):
            o.location = (s * x, .1, -.15 + .10 * math.sin(t * 1.3 + s))
            o.rotation_euler = (.06 * math.sin(t * 1.1 + s), s * (.20 * (1 - k) + .05), s * .10 * math.sin(t * .9))
            o.scale = (1 + .05 * math.sin(t * 2.2), 1, 1 + .03 * math.sin(t * 1.9))
        sub.location = (.05 * sq * math.sin(t * 50), 0, .1 * math.sin(t * 1.6) + .18 * sq)
        sub.rotation_euler = (.05 * math.sin(t * 1.2), .10 * math.sin(t * 1.5) + .08 * sq * math.sin(t * 11), .35 * math.sin(t * .6))
        a = lerp(-.42, .30, ease(u))
        cam((11.6 * math.sin(a), -11.6 * math.cos(a), lerp(-1.6, 1.4, u)), (0, 0, .35), 28, roll=.05 * math.sin(lt))
        return {"depth": 5600}
    return anim


def s_sleep(S, T):
    """Pretend we are asleep and maybe it goes away."""
    c = C.cabin()
    dark(c, 9)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (0, -.30, .10), (-.16, 0, 0), (1.,) * 3
    H = bpy.data.objects["b_head"]
    st1, st2 = K.pbr("nc1", (.92, .90, .84), .9), K.pbr("nc2", (.80, .05, .16), .9)
    cap = K.empty("cap", (0, .02, .40), H)
    P = [Vector((0, 0, 0)), Vector((.02, .02, .16)), Vector((.10, .02, .30)), Vector((.25, 0, .33)), Vector((.36, -.03, .20))]
    rr = []
    for j in range(41):
        q = j / 40 * 4
        i = min(3, int(q))
        f = q - i
        p = P[i].lerp(P[i + 1], f)
        d = (P[i + 1] - P[i]).normalized()
        x = d.cross(Vector((0, 1, 0))).normalized()
        r = .235 * (1 - j / 40) ** .8 + .018
        rr.append([p + x * r * math.cos(2 * PI * k / 32) + Vector((0, 1, 0)) * r * math.sin(2 * PI * k / 32) for k in range(32)])
    for j in range(40):
        sea.loft("cp", rr[j:j + 2], (st1, st2)[j // 5 % 2], cap, cap=False)
    K.prim("torus", "cr", st1, cap, loc=(0, 0, .0), major_radius=.235, minor_radius=.036, major_segments=48)
    pom = K.prim("ico_sphere", "pom", K.pbr("pom", (1, .85, .15), .95, bump=.9, bscale=30), cap, loc=(.38, -.03, .17), scale=(.062,) * 3, subdivisions=4)
    cols = [(.95, .16, .10), (.05, .45, .55), (1, .65, .05), (.55, .12, .50), (.10, .50, .18), (.95, .88, .72)]
    qm = [K.pbr("q%d" % i, x, .9, bump=.3, bscale=25) for i, x in enumerate(cols)]
    nx, ny = 56, 40

    def qp(i, j):
        x, y = lerp(-1.05, 1.05, i / nx), j / ny
        bod = .30 * math.exp(-(x / .36) ** 2)
        return (x, -.38 - bod * .9 - .25 * y, lerp(.86 + .06 * math.cos(x * 5), .0, y) + .02 * noise.noise(Vector((x * 4, y * 5, 0))))
    v = [qp(i, j) for j in range(ny + 1) for i in range(nx + 1)]
    f = [(j * (nx + 1) + i, (j + 1) * (nx + 1) + i, (j + 1) * (nx + 1) + i + 1, j * (nx + 1) + i + 1) for j in range(ny) for i in range(nx)]
    qu = K.mesh("quilt", v, f, qm[0])
    for m in qm[1:]:
        qu.data.materials.append(m)
    qu.data.polygons.foreach_set("material_index", [((i // 7) * 2 + (j // 8) * 3) % 6 for j in range(ny) for i in range(nx)])
    qb = np.array(v, np.float32)
    pil = K.prim("uv_sphere", "pil", K.pbr("pil", (.92, .94, 1), .9), None, loc=(0, .12, 1.18), scale=(.62, .16, .40), segments=48, ring_count=32)
    wax = K.pbr("wax", (.95, .9, .75), .5, sss=.4)
    K.prim("cylinder", "cd", wax, None, loc=(.62, -.75, .98), radius=.028, depth=.16, vertices=24)
    K.prim("cylinder", "cs", K.pbr("cs", (.95, .6, .18), .2, 1.), None, loc=(.62, -.75, .89), radius=.09, depth=.02, vertices=40, bevel=.005)
    K.prim("cylinder", "cq", K.pbr("cq", (.22, .10, .03), .6), None, loc=(.66, -.72, .44), radius=.17, depth=.88, vertices=40, bevel=.02)
    fl = K.prim("uv_sphere", "fl", K.pbr("fl", (1, .6, .1), .3, emit=(1, .45, .06), es=11), None, loc=(.62, -.75, 1.10), scale=(.013, .013, .032), segments=16, ring_count=12)
    fire = K.light("POINT", (.55, -.88, 1.14), 9, (1, .55, .18), .05)
    K.light("AREA", (-1.2, -1.6, 1.9), 11, (.35, .55, 1), .9, (0, -.4, 1.1))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 5
        o = ease(seg(lt, .05, .25))
        cl = ease(seg(lt, T.we(2) - T.w(2) + .35, T.we(2) - T.w(2) + .5))          # then he shuts his eyes and pretends
        C.act(t, T.amp(t, "B"), look=(.2, .75 - .6 * o), wide=.25 * (1 - cl), brow=lerp(-.7, .3, cl), yaw=.16 * math.sin(t * 2.2), tilt=.18 * cl, arms=(.2, .2), blink=lt - .7 if lt < 1.5 else 9)
        for s in (-1, 1):
            e = bpy.data.objects["b_eye.%d" % s]
            e.scale = (e.scale[0], e.scale[1], e.scale[2] * lerp(1, .07, cl))
        w = qb.copy()
        w[:, 2] += .025 * np.sin(t * 2.2 + qb[:, 0] * 2) * np.clip(1 - np.abs(qb[:, 0]), 0, 1) + .03 * np.exp(-((qb[:, 0]) / .5) ** 2) * math.sin(t * 13) * (1 - cl)
        qu.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
        qu.data.update()
        pom.location.x = .38 + .02 * math.sin(t * 8)
        q = .8 + .2 * math.sin(t * 17) * math.sin(t * 23)
        fl.scale = (.013, .013, .032 * q)
        fire.data.energy = 9 * q
        cam((lerp(-.75, .28, ease(u)), lerp(-2.0, -1.85, u), lerp(1.75, 1.35, u)), (.06, -.3, 1.10), lerp(25, 28, u), roll=-.09 + .12 * u)
    return anim


def s_slabs(S, T):
    """Every stretch of water we pass lands on our backs."""
    K.world((.02, .05, .16), 1)
    K.Fog(14, 60, (.02, .05, .18), .5)
    sub = K.submarine()
    sub.scale = (.8,) * 3
    st = specks(160, ((-14, 14), (1, 24), (-16, 12)), 14, ((.4, .8, 1), (.7, 1, .9)), (.01, .03), 2)
    cols = [(.30, .95, .85), (.10, .75, .95), (.05, .50, .95), (.10, .30, .90), (.25, .18, .80), (.42, .10, .65), (.60, .06, .45)]
    sl = []
    for i, q in enumerate(cols):
        m = K.pbr("sl%d" % i, q, .08, alpha=.66, coat=1., emit=q, es=.10, bump=.12, bscale=1.1)
        sl.append(K.prim("cube", "sl", m, None, scale=(1.75 + .16 * i, 1.35, .30), bevel=.12, size=2))
    K.light("AREA", (-7, -8, 9), 2600, (.9, .95, 1), 5, (0, 0, 1))
    K.light("AREA", (7, 4, 3), 1500, (.3, .6, 1), 6, (0, 0, 1))
    K.light("AREA", (4, -7, -4), 500, (1, .35, .6), 5, (0, 0, 0))
    top = 1.42
    t1 = [.12 + .40 * i for i in range(7)]

    def anim(t, lt, u):
        for o, p, ph, v in st:
            z = (p.z + 1.6 * lt + 16) % 28 - 16
            o.location = (p.x, p.y, z)
        hit = sum(math.exp(-9 * max(0, lt - q)) * (lt >= q) for q in t1)
        n = sum(ease(seg(lt, q, q + .1)) for q in t1)
        sz = 1 - .045 * hit
        sub.scale = (.8 * (1 + .03 * hit), .8 * (1 + .03 * hit), .8 * sz)
        zz = -.42 * n + .05 * math.sin(t * 2)
        sub.location = (.03 * hit * math.sin(t * 60), 0, zz)
        sub.rotation_euler = (0, .05 * math.sin(t * 3) + .015 * n * math.sin(t * 7), .55 - .12 * lt)
        for i, (o, q) in enumerate(zip(sl, t1)):
            k = seg(lt, q - .22, q)
            o.hide_render = k <= 0
            o.location = (.10 * math.sin(i * 2.4), 0, zz + top * .8 + .30 + .62 * i * (1 - .02 * hit) + 7 * (1 - k) ** 2)
            o.rotation_euler = (0, .02 * math.sin(t * 6 + i) * min(2, n) * .5, .16 * math.sin(i * 1.7) + .05)
        e = ease(u)
        cam((lerp(-3.0, 3.2, e), lerp(-7.5, -13.5, e), lerp(-1.2, 1.6, e)), (0, 0, lerp(.6, .5, e)), 30, roll=.05 - .09 * u)
        return {"depth": int(5700 + 60 * lt)}
    return anim


def s_string(S, T):
    """Where is the cup? Outside: a string goes down in front of the window. From the sea we watch their eyes follow it."""
    c, b = window_out(-.42)
    b.scale = (.98,) * 3
    z = C.ziad((.44, -1.18, 0), .12)
    K.world((.003, .010, .035), 1)
    c["sea"].data.energy = 0
    K.light("AREA", (-2.2, -4.6, 3.4), 62, (1, .9, .8), 1.4, (0, -2.4, 1.6))
    K.light("AREA", (2.5, -3.9, .8), 34, (.25, .75, 1), 1.4, (0, -2.4, 1.6))
    K.light("AREA", (.1, -1.9, 2.5), 9, (1, .8, .6), .5, (.1, -1.2, 1.5))
    rp = K.pbr("rp", (.95, .85, .55), .8)
    cu = K.tube("str", [(0, 0, 0)] * 7, .012, rp)
    st = specks(70, ((-3, 3), (-3.6, -2.7), (.2, 3.2)), 3, ((.7, .9, 1),), (.02, .05), 1.2)
    b0 = T.w(4) - T.w(3, 5) + .25
    z0 = T.w(5) - T.w(3, 5) + .25

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = (p.x, p.y, .2 + (p.z + .5 * lt * v) % 3.2)
        c["key"].data.energy = 30
        for i, q in enumerate(cu.data.splines[0].bezier_points):
            q.co = (.02 + .05 * math.sin(t * 1.6 + i * .9), -2.95, 3.3 - .62 * i)
        k = ease(seg(lt, b0 - .3, b0))
        d = ease(seg(lt, z0 + .7, z0 + 1.1))
        C.act(t, T.amp(t, "B"), look=(lerp(.5, .1, d) + .5 * math.sin(t * 6) * k * (1 - d), lerp(.2, -1, d)), wide=.35 + .3 * d, brow=-.5, yaw=lerp(.45 * (1 - k), .15, d), tilt=.10 * math.sin(t * 2), nod=.22 * d, arms=(.4, .5 + 1.0 * k * (1 - d)), blink=lt - 1.2 if lt < 2 else lt - 2.9)
        hands(z, HANG, ((.16, -.34, 1.52, -1.2, .2), (-.24, -.36, 1.22, .4, 1.6)), ease(seg(lt, .0, .35)))
        K.face(z, brows=.55, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(-.5, -.1, ease(seg(lt, z0, z0 + .3))), pitch=.24 * d, blink=lt - .8 if lt < 2 else lt - 3.1)
        e = ease(u)
        cam((lerp(.75, -.2, e), lerp(-5.0, -4.65, e), lerp(2.0, 1.55, e)), (.02, -2.0, 1.60), 31, roll=-.05 + .07 * u)
        return {"depth": 6000}
    return anim


def s_big(S, T):
    """How it was this morning: as big as Burghi, in the sun."""
    K.world((.10, .38, .95), .55)
    K.Fog(30, 120, (.20, .52, .95), .5)
    wt = K.pbr("sw", (.0, .16, .30), .05, coat=1., bump=.7, bscale=.9, col2=(.0, .30, .42), cscale=.5)
    wv = K.terrain("sw", wt, (160, 160), 260, lambda x, y: .16 * K.fbm(x * .35, y * .5, 2.) - .5)
    dk = K.pbr("dk", (.50, .20, .05), .55, bump=.25, bscale=7)
    for i in range(9):
        K.prim("cube", "pl", dk, None, loc=(0, -1.6 + i * .42, -.05), scale=(3.4, .20, .05), bevel=.015, size=2)
    rl = K.pbr("rl", (.95, .95, .92), .3, coat=.6)
    for x in range(-3, 4):
        K.prim("cylinder", "rp", rl, None, loc=(x * 1.1, 2.05, .5), radius=.03, depth=1.0, vertices=20)
    for z in (.55, 1.0):
        K.prim("cylinder", "rr", rl, None, loc=(0, 2.05, z), rot=(0, PI / 2, 0), radius=.028, depth=7, vertices=20)
    R, fu = D.foam_cup("cup", 1.28)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.88, .10, 0), (0, 0, -.35), (.92,) * 3
    K.light("SUN", (-4, -6, 7), 2.7, (1, .84, .60), .02, (0, 0, .5))
    K.light("AREA", (4, -5, 2), 120, (.5, .8, 1), 3, (0, 0, .7))
    cl = K.pbr("cld", (1, 1, 1), 1., emit=(1, 1, 1), es=.25)
    rnd = random.Random(2)
    for i in range(6):
        for k in range(6):
            K.prim("uv_sphere", "cl", cl, None, loc=(-34 + i * 14 + rnd.uniform(-4, 4), 62, 15 + (i * 5) % 9 + rnd.uniform(-1, 1)), scale=(rnd.uniform(2.5, 5), 2, rnd.uniform(1.2, 2.4)), segments=24, ring_count=16)
    base = bpy.data.objects[wv.name]

    def anim(t, lt, u):
        base.location = (.6 * math.sin(t * .7), .5 * t, .06 * math.sin(t * 1.4))
        q = abs(math.sin(lt * 5.5)) * math.exp(-.9 * lt)
        R.location, R.rotation_euler = (-.42, 0, .0 + .10 * q), (0, .05 * math.sin(lt * 5.5), .18 + .25 * math.sin(lt * 1.3))
        b.location.z = .05 * abs(math.sin(t * 7))
        C.act(t, T.amp(t, "B"), look=(-.7, .1), wide=.3, brow=.0, yaw=-.45, tilt=-.10, arms=(2.0 + .25 * math.sin(t * 9), 2.0 - .25 * math.sin(t * 9)), blink=lt - .6)
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.7, -4.1, u), lerp(.55, 1.25, u)), (.12, 0, .82), 28, roll=.05 - .08 * u)
    return anim


def s_shrink(S, T):
    """The same cup on its way down. The sea squeezes, the drawing keeps smiling."""
    K.world((.02, .30, .42), 1)
    w = bpy.context.scene.world
    R, fu = D.foam_cup("cup", 1.0)
    rp = K.tube("str", [(0, 0, 1.0), (.03, 0, 4), (0, 0, 8)], .012, K.pbr("rp", (.95, .85, .55), .8))
    st = specks(130, ((-9, 9), (-2, 14), (-7, 7)), 8, ((.7, .95, 1), (.9, 1, .9)), (.01, .035), 1.6)
    bub = K.pbr("bub", (.8, .95, 1), .03, coat=1., alpha=.30, emit=(.7, .95, 1), es=.15)
    rnd = random.Random(6)
    B = [(K.prim("uv_sphere", "bb", bub, None, segments=20, ring_count=14), rnd.uniform(0, 1.8), rnd.uniform(0, 6.3), rnd.uniform(.02, .07)) for _ in range(46)]
    key = K.light("AREA", (-3, -4, 5), 420, (1, .97, .88), 2.5, (0, 0, .4))
    K.light("AREA", (4, 3, -1), 240, (.2, .5, 1), 3, (0, 0, .4))
    bg = [n for n in w.node_tree.nodes if n.type == "BACKGROUND"]

    def anim(t, lt, u):
        k = ease(seg(lt, .30, 1.75))
        j = k * 5
        st_ = (int(j) + ease(j - int(j)) ** 2) / 5 if k < 1 else 1        # it gives way in five jerks
        s = lerp(1.0, .27, st_)
        jk = math.sin(PI * (j - int(j))) * (0 < k < 1)
        R.scale = (s * (1 + .06 * jk), s * (1 + .06 * jk), s * (1 - .05 * jk))
        D.cup_squeeze(fu, st_)
        R.location = (0, 0, lerp(-.5, -.15, st_) + .03 * math.sin(t * 3))
        R.rotation_euler = (.05 * jk * math.sin(t * 50), .10 * math.sin(t * 2.4), .10 + .15 * math.sin(t * 1.7))
        top = R.location.z + s
        for p, q in zip(rp.data.splines[0].bezier_points, ((0, 0, top), (.05 * math.sin(t * 2), 0, top + 2.5), (0, 0, 8))):
            p.co = q
        col = [lerp(a, b_, k) for a, b_ in zip((.02, .30, .42), (.012, .012, .09))]
        for n in bg:
            n.inputs[0].default_value = (*col, 1)
        key.data.energy = lerp(420, 210, k)
        for o, p, ph, v in st:
            o.location = (p.x, p.y, -7 + (p.z + 7 + 7 * lt) % 14)
        for o, t1, a, r in B:
            q = lt - t1 - .15
            o.hide_render = q <= 0 or q > 1.3
            q = max(0, q)
            o.location = (.42 * s * math.cos(a) * (1 + q), .42 * s * math.sin(a) * (1 + q), .35 + 3.2 * q + .4 * q * q)
            o.scale = (r * (.5 + q), r * (.5 + q), r * (.4 + .7 * q))
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.6, -3.1, u), lerp(.6, .15, u)), (0, 0, lerp(.10, .08, u)), 30, roll=.05 * math.sin(lt * 2))
        return {"depth": int(lerp(200, 6100, k))}
    return anim


def s_toy(S, T):
    """A thumb-sized cup in the foreground. A very large eye behind the glass."""
    c, b = window_out(-.02)
    b.scale = (1.5,) * 3
    b.location = (-.02, -1.52, .20)
    K.world((.004, .010, .045), 1)
    R, fu = D.foam_cup("cup", .20)
    D.cup_squeeze(fu, 1)
    rp = K.tube("str", [(0, 0, 0), (0, 0, 1), (0, 0, 2)], .005, K.pbr("rp", (.95, .85, .55), .8))
    K.light("AREA", (-1.2, -3.9, 2.6), 22, (1, .93, .85), .7, (.1, -2.6, 1.6))
    K.light("AREA", (1.6, -3.4, 1.0), 10, (.2, .7, 1), .7, (.1, -2.6, 1.6))

    def anim(t, lt, u):
        c["key"].data.energy = 34
        R.location = (.26 + .02 * math.sin(t * 1.9), -3.02, 1.50 + .01 * math.sin(t * 2.6))
        R.rotation_euler = (0, .16 * math.sin(t * 1.9), .3 + .8 * math.sin(t * .9))
        for p, z in zip(rp.data.splines[0].bezier_points, (.19, .9, 2.2)):
            p.co = (R.location.x * (1 - z / 3), -3.02, 1.50 + z)
        C.act(t, T.amp(t, "B"), look=(.5, -.25), wide=.8, brow=-.7, yaw=.20, tilt=.12 * math.sin(t * 1.7), arms=(.3, .3), blink=lt - .8)
        cam((lerp(.75, .10, ease(u)), lerp(-3.95, -3.80, u), lerp(1.42, 1.66, u)), (.10, -2.4, 1.62), 29, roll=.05 - .09 * u)
        return {"depth": 6100}
    return anim


def s_foam(S, T):
    """Inside the foam: thousands of little rooms, and in every room some air. Then the walls of water come."""
    K.world((.10, .30, .55), .55)
    rnd = random.Random(5)
    sh = K.pbr("fs", (.97, .97, 1.), .25, alpha=.13, coat=.8, sss=.0)
    air = K.pbr("fa", (1, .42, .01), .3, coat=.8, emit=(1, .35, .01), es=.12)
    wh, bk, mo = K.pbr("fw", (1, 1, 1), .1, coat=1.), K.pbr("fb", (.01, .01, .02), .05, coat=1.), K.pbr("fm", (.45, .03, .02), .4)
    cells = []
    for l in range(3):                                        # packed layers, the front one closest to us
        for i in range(-5, 6):
            for j in range(-3, 4):
                p = Vector((i * .92 + .46 * ((j + l) % 2), l * .80, j * .80))
                E = K.empty("ce", p)
                r = rnd.uniform(.43, .50)
                a = K.prim("uv_sphere", "cs", sh, E, scale=(r,) * 3, segments=40, ring_count=24)
                q = K.prim("uv_sphere", "ca", air, E, scale=(r * .72,) * 3, segments=40, ring_count=24)
                ey = None
                if l == 0 and abs(i) <= 3 and abs(j) <= 2:
                    ey = K.empty("ey", (0, 0, 0), E)
                    for s in (-1, 1):
                        K.prim("uv_sphere", "fe", wh, ey, loc=(s * .115, -.29, .07), scale=(.085, .05, .10), segments=24, ring_count=16)
                        K.prim("uv_sphere", "fp", bk, ey, loc=(s * .115, -.335, .06), scale=(.035, .02, .045), segments=16, ring_count=12)
                    m = K.prim("uv_sphere", "fo", mo, ey, loc=(0, -.335, -.11), scale=(.05, .02, .035), segments=20, ring_count=12)
                cells.append((E, p, q, r, ey, rnd.uniform(0, 6)))
    wm = K.pbr("wtr", (.005, .14, .50), .05, coat=1., alpha=.90, bump=.5, bscale=1.2, emit=(.01, .25, .8), es=.15)
    W = [K.terrain("wt%d" % s, wm, (9, 9), 90, lambda x, y: .28 * K.fbm(x * .7, y * .7, 3. + s)) for s in (0, 1)]
    K.light("AREA", (-4, -6, 5), 420, (1, .95, .85), 3, (0, 0, 0))
    K.light("AREA", (5, -4, -3), 300, (.4, .7, 1), 3, (0, 0, 0))
    h0 = T.w(9, 3) - T.w(9) + .2

    def anim(t, lt, u):
        k = ease(seg(lt, h0, h0 + 1.0))
        q = k * (1 + .04 * math.sin(t * 24) * (1 - k))
        c = lerp(1, .52, q)
        for E, p, a, r, ey, ph in cells:
            E.location = Vector((p.x * c, p.y * lerp(1, .7, q), p.z * lerp(1, .86, q))) + Vector((0, 0, .03 * math.sin(t * 3 + ph)))
            E.scale = (lerp(1, .60, q), lerp(1, .8, q), lerp(1, .92, q))
            g = r * .72 * lerp(1 + .05 * math.sin(t * 4 + ph), .42, q)
            a.scale = (g * lerp(1, 1.3, q), g, g)
            if ey:
                s = lerp(1, .72, q)
                ey.scale = (s * 1.25, .90, s * (1 + .25 * q) * (.1 if (t * .7 + ph) % 3 < .09 else 1))
        x = lerp(7.4, 2.95, q)
        W[0].location, W[0].rotation_euler = (-x, 0, 0), (0, PI / 2, 0)
        W[1].location, W[1].rotation_euler = (x, 0, 0), (0, -PI / 2, 0)
        cam((lerp(-1.4, .9, ease(u)), lerp(-4.6, -6.6, ease(u)), lerp(-.5, .5, u)), (lerp(-.4, 0, u), 0, 0), 30, roll=.06 - .11 * u)
    return anim


def s_us(S, T):
    """Dr Burghi examines the patient."""
    c = C.cabin()
    dark(c, 60)
    z, b = pair(c, .34, -.42, zy=-.30, by=-.42, zr=-.55, br=.75)
    K.light("AREA", (-.3, -2.0, 2.1), 32, (1, .88, .7), .8, (0, -.4, 1.2))
    K.light("AREA", (1.2, -1.3, 1.0), 12, (.3, .7, 1), .6, (0, -.4, 1.2))
    put = scope(None)

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 60
        k = ease(seg(lt, .7, 1.1))
        C.act(t, T.amp(t, "B"), look=(.6, .35), wide=.3 + .3 * k, brow=-.55, yaw=.10, tilt=-.14 * k, arms=(.4, 1.35), blink=lt - .9)
        put((.20 + .01 * math.sin(t * 6), -.50, 1.22), (PI / 2, 0, -.5))
        hands(z, HANG, ((.34, -.12, 1.02, .8, .4), (-.30, -.10, .98, .9, .6)), 1)
        K.face(z, brows=.7, lids=.15, yaw=-.15, pitch=.24, blink=lt - .5)
        cam((lerp(-.75, .0, ease(u)), lerp(-1.95, -1.80, u), lerp(1.28, 1.36, u)), (-.02, -.35, 1.22), 27, roll=-.04 + .06 * u)
    return anim


def s_lungs(S, T):
    """He breathes in, and we see the two balloons."""
    c = C.cabin()
    dark(c, 14)
    z = C.ziad((0, -.25, 0), 0)
    K.light("AREA", (-1.1, -1.8, 2.0), 20, (.55, .75, 1), .8, (0, -.3, 1.4))
    K.light("AREA", (1.3, -1.1, 1.6), 14, (1, .4, .5), .6, (0, -.3, 1.4))
    lm = K.pbr("lu", (.95, .08, .22), .18, coat=1., alpha=.72, emit=(1, .06, .22), es=.3)
    kn = K.pbr("lk", (.9, .85, .7), .4, emit=(1, .8, .5), es=.4)
    G = K.empty("lg", (0, -.52, 1.17))
    Ls = []
    for s in (-1, 1):
        rr = []
        for j in range(41):
            q = j / 40
            r = math.sin(PI * min(1, .02 + .96 * q ** .8)) ** .6
            rr.append([(s * (.082 + .012 * q) + .070 * r * math.cos(2 * PI * i / 32), .034 * r * math.sin(2 * PI * i / 32), .135 - .285 * q) for i in range(32)])
        Ls.append(sea.loft("lu", rr, lm, G))
        K.tube("br", [(0, 0, .16), (s * .035, 0, .115), (s * .070, 0, .06)], .009, kn, G, (1, .9, .5))
    K.tube("tr", [(0, 0, .16), (0, 0, .24)], .013, kn, G)
    gl = K.light("POINT", (0, -.75, 1.17), 3, (1, .25, .4), .15)
    a0 = T.w(11, 0) - T.w(11, 0) + .25

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 14
        br = ease(seg(lt, .0, .22)) - .55 * ease(seg(lt, a0 + .1, a0 + .9))
        G.scale = (.90 + .20 * br, 1, .88 + .12 * br)
        G.location.z = 1.17 + .012 * br
        lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .15 + .25 * br
        gl.data.energy = 2 + 3 * br
        hands(z, HANG, ((.30, -.14, 1.02, .9, .6), (-.30, -.14, 1.02, .9, .6)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.35 + .4 * br, lids=.05, jaw=T.amp(t, "Z"), yaw=.05 * math.sin(t * 2), pitch=.03, blink=lt - 1.3)
        cam((lerp(.30, -.16, ease(u)), lerp(-2.05, -1.55, ease(u)), lerp(1.32, 1.40, u)), (0, -.3, lerp(1.32, 1.40, u)), 33, roll=.03 - .05 * u)
    return anim


def s_will(S, T):
    """The will of a robot. It is long."""
    c = C.cabin()
    dark(c, 55)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-.10, -.25, .06), (0, 0, .12), (1.,) * 3
    K.light("AREA", (-1.0, -1.8, 2.1), 30, (1, .80, .55), .8, (0, -.5, 1.0))
    K.light("AREA", (1.2, -1.5, 1.1), 11, (.35, .65, 1), .6, (0, -.5, 1.0))
    pp = K.pbr("pap", (.93, .82, .58), .85, bump=.10, bscale=12, col2=(.86, .70, .44), cscale=2.)
    ink = K.pbr("ik", (.02, .02, .06), .5)
    rd = K.pbr("wx", (.75, .02, .03), .25, coat=.8)
    n = 90

    def path(q):                                              # down from his hands, over the edge, rolling at us
        if q < .30:
            return Vector((0, -.62 - .20 * q, 1.02 - 2.6 * q))
        p = (q - .30) / .70
        return Vector((.10 * math.sin(p * 5), -.68 - 1.35 * p, .24 - .20 * p + .05 * math.sin(p * 9) * (1 - p)))
    W_ = .20
    v = []
    for j in range(n + 1):
        p = path(j / n)
        v += [(p.x + W_ * s, p.y + .02 * math.cos(s * 1.5), p.z) for s in (-1, -.5, 0, .5, 1)]
    f = [(j * 5 + i, j * 5 + i + 1, (j + 1) * 5 + i + 1, (j + 1) * 5 + i) for j in range(n) for i in range(4)]
    pa = K.mesh("paper", v, f, pp)
    m = pa.modifiers.new("s", "SOLIDIFY")
    m.thickness = .004
    rnd = random.Random(3)
    lines = []
    for k in range(19):                                       # squiggles, not letters
        q = .03 + k * .048
        x1 = rnd.uniform(.05, .15)
        ps = []
        for i in range(12):
            a = path(min(1, q + .006 * math.sin(i * 2.1)))
            ps.append(a + Vector((lerp(.155, -x1, i / 11), -.007, .007)))
        lines.append((K.tube("sq", ps, .0042, ink), q))
    a = path(.92)
    seal = K.prim("cylinder", "seal", rd, None, loc=a + Vector((-.10, -.0, .012)), radius=.036, depth=.014, vertices=32, bevel=.004)
    roll = K.prim("cylinder", "roll", pp, None, rot=(0, PI / 2, 0), radius=.05, depth=.42, vertices=40)
    Qr = K.empty("quill", (0, 0, 0))
    fe = K.pbr("qf", (.95, .97, 1), .7)
    K.tube("q1", [(0, 0, 0), (.03, 0, .16), (.09, 0, .34)], .005, K.pbr("q1", (.85, .75, .5), .4), Qr)
    K.mesh("q2", [p for i in range(13) for p in (lambda s: ((.012 + .085 * s * s - .055 * math.sin(PI * min(1, s * 1.02)) ** .6, 0, .10 + .30 * s), (.016 + .085 * s * s + .055 * math.sin(PI * min(1, s * 1.02)) ** .6, 0, .10 + .30 * s)))(i / 12)],
           [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(12)], fe, Qr)

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 55
        k = ease(seg(lt, .15, 1.6))
        end = lerp(.12, 1.0, k)
        w = []
        for j in range(n + 1):
            p = path(min(end, j / n))
            w += [(p.x + W_ * s, p.y + .02 * math.cos(s * 1.5), p.z) for s in (-1, -.5, 0, .5, 1)]
        pa.data.vertices.foreach_set("co", np.array(w, np.float32).ravel())
        pa.data.update()
        e = path(end)
        rr = lerp(.055, .028, k)
        roll.location, roll.scale = e + Vector((0, -.01, rr)), (rr / .05, rr / .05, 1)
        roll.rotation_euler = (0, PI / 2, 0)
        for o, q in lines:
            o.hide_render = q > end - .03
        seal.hide_render = end < .96
        C.act(t, T.amp(t, "B"), look=(.1 * math.sin(t * 9), -.8 if lt < 1.9 else .1), wide=.05, brow=-1, nod=.16 if lt < 1.9 else .02, yaw=.05 * math.sin(t * 3), arms=(1.0, 1.85 + .12 * math.sin(t * 9)), blink=lt - 1.85)
        Qr.location, Qr.rotation_euler = grip(.13), (.1, .25 + .15 * math.sin(t * 9), -.2)
        cam((lerp(.75, .28, ease(u)), lerp(-1.95, -2.05, u), lerp(1.55, 1.02, ease(u))), (-.0, -.62, lerp(.86, .70, u)), 23, roll=.07 - .10 * u)
    return anim


def s_ball(S, T):
    """The proof: a wall as thick as this, and the whole sea bounces off."""
    K.world((.008, .03, .11), 1)
    K.Fog(10, 44, (.01, .03, .13), .5)
    G = D.thick_ball(2.0, 1.66, 2.0)
    fl = K.pbr("bf", (.20, .10, .06), .6)
    K.prim("cylinder", "bfl", fl, G, loc=(0, 0, -.98), radius=1.33, depth=.08, vertices=64)
    z = C.ziad((.42, 0, -.94), -.15)
    b = C.robot()
    b.location, b.scale = (-.42, -.10, -.94), (1.,) * 3
    K.light("POINT", (0, -.4, 1.25), 60, (1, .74, .42), .2)
    K.light("AREA", (-6, -8, 7), 1500, (.75, .9, 1), 4, (0, 0, 0))
    K.light("AREA", (6, 5, 4), 1200, (.15, .5, 1), 5, (0, 0, 0))
    st = specks(140, ((-14, 14), (3, 24), (-9, 9)), 17, ((.4, .8, 1), (.7, 1, .9)), (.01, .03), 2)
    am = K.pbr("arr", (.01, .35, 1), .12, coat=1., emit=(.01, .35, 1), es=.75)
    Ar = []
    for i in range(24):                                       # evenly around, except in front of the slice
        q = (i + .5) / 24
        th, ph = math.acos(1 - 2 * q), i * 2.39996
        d = Vector((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)))
        if d.y < -.62 and abs(d.z) < .8:
            continue
        E = K.empty("ar")
        K.prim("cone", "ah", am, E, loc=(0, 0, .30), rot=(PI, 0, 0), radius1=.24, radius2=.01, depth=.42, vertices=32, bevel=.01)
        K.prim("cylinder", "as", am, E, loc=(0, 0, .82), radius=.095, depth=.66, vertices=32, bevel=.02)
        E.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        Ar.append((E, d, i * .11))
    hot = [m for m in bpy.data.materials if m.name.startswith("tb_o")][0]
    I = hot.node_tree.nodes["Principled BSDF"].inputs
    I["Emission Color"].default_value = (1, .45, .05, 1)
    k0 = T.w(13, 2) - T.w(13) + .25
    p0 = .95

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.2 * math.sin(t * v + ph), 0, .35 * lt))
        hit = 0
        for E, d, ph in Ar:
            x = (lt / p0 + ph * .28) % 1
            r = 2.02 + (1.9 * (1 - x / .45) ** 1.0 if x < .45 else .75 * math.sin(PI * (x - .45) / .55))
            r = max(2.02, r) if x < .45 else 2.02 + 1.9 * ease((x - .45) / .55)
            q = max(0, 1 - abs(x - .45) / .06)
            hit += q
            E.location = d * r
            E.scale = (1 + .35 * q, 1 + .35 * q, 1 - .28 * q)
        I["Emission Strength"].default_value = min(.35, .035 * hit)
        G.location = (0, 0, 0)
        yy = lerp(-.45, .45, ease(u))
        kk = ease(seg(lt, k0, k0 + .3))
        hands(z, HANG, ((.52, -.10, 1.50, -.9, .8), (-.30, -.16, 1.0, .5, .8)), kk)
        K.face(z, brows=.25, lids=.0, jaw=T.amp(t, "Z"), yaw=lerp(-.5, .1, kk), blink=lt - 1.1 if lt < 3 else lt - 4.3)
        C.act(t, 0, look=(.7 * math.sin(t * 1.7), .2), wide=.35, brow=-.8, yaw=.4 * math.sin(t * 1.7), arms=(.3, .3), blink=lt - 2.2)
        r = lerp(10.5, 6.6, ease(seg(lt, .3, 3.6)))
        cam((r * math.sin(yy), -r * math.cos(yy), lerp(1.8, .3, u)), (0, 0, .02), 30, roll=.05 * math.sin(lt * .9))
        return {"depth": 6300}
    return anim


def s_egg(S, T):
    """And if it cracks? He should not have brought an egg."""
    c = C.cabin()
    dark(c, 50)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.06, -.30, .04), (0, 0, -.10), (1.,) * 3
    K.light("AREA", (1.0, -1.8, 2.1), 30, (1, .86, .66), .8, (0, -.5, 1.2))
    K.light("AREA", (-1.2, -1.4, 1.0), 14, (.35, .65, 1), .6, (0, -.5, 1.2))
    sm = K.pbr("eg", (.92, .66, .44), .55, sss=.2, bump=.04, bscale=70)
    yk, wt = K.pbr("yk", (1, .55, .01), .12, coat=1.), K.pbr("ew", (.95, .97, .95), .06, coat=1., alpha=.55)
    E = K.empty("egg")
    H = []
    n, m = 60, 20
    for up in (1, -1):
        v = [(.095 * math.sin(a) * math.cos(2 * PI * i / n), .095 * math.sin(a) * math.sin(2 * PI * i / n), up * (.135 if up > 0 else .11) * math.cos(a) + (.016 * ((i % 6) / 3 - 1 if i % 6 < 3 else 1 - (i % 6) / 3 + 0) if j == m else 0))
             for j in range(m + 1) for i in range(n) for a in (PI / 2 * j / m,)]
        o = K.mesh("eh", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], sm, E)
        q = o.modifiers.new("s", "SOLIDIFY")
        q.thickness = .006
        H.append(o)
    Y = K.prim("uv_sphere", "yo", yk, None, scale=(.052, .052, .046), segments=40, ring_count=24)
    dr = K.prim("uv_sphere", "wh", wt, None, scale=(.07, .07, .06), segments=40, ring_count=24)
    k0 = T.w(14, 1) - T.w(14) + .45

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 50
        k = ease(seg(lt, k0, k0 + .10))
        q = max(0, lt - k0 - .05)
        C.act(t, T.amp(t, "B"), look=(.45, lerp(-.1, -.9, ease(seg(q, .05, .35)))), wide=.25 + .6 * k, brow=-.9, yaw=.14, nod=.14 * ease(seg(q, .05, .35)), arms=(.4, 2.35), blink=lt - .35)
        E.location = grip(.17)
        E.rotation_euler = (.05, .08 * math.sin(t * 2), .3)
        H[0].location, H[0].rotation_euler = (.035 * k, 0, .035 * k), (0, .75 * k, 0)
        H[1].location, H[1].rotation_euler = (-.015 * k, 0, -.010 * k), (0, -.18 * k, 0)
        zf = max(.40, E.location.z - .05 - .9 * q - 2.6 * q * q)
        for o, s in ((Y, 1), (dr, 1.35)):
            o.hide_render = k <= 0
            st = 1 + min(.8, 1.2 * q)
            o.location = (E.location.x - .02, E.location.y - .02, zf + (.02 if s == 1 else -.02))
            o.scale = (.052 * s / st ** .5, .052 * s / st ** .5, .046 * s * st)
        cam((lerp(-.35, .30, ease(u)), lerp(-1.95, -1.70, u), lerp(1.28, 1.16, u)), (.12, -.5, 1.12), 28, roll=.05 - .09 * u)
    return anim


def s_calm(S, T):
    """Ziad drinks his tea. Nothing in his face moves."""
    c = C.cabin()
    dark(c, 60)
    z = C.ziad((.05, -.35, 0), 0)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-.52, -.22, -.40), (0, 0, .5), (.9,) * 3
    K.light("AREA", (-.9, -1.9, 2.2), 32, (1, .88, .70), .8, (0, -.4, 1.4))
    K.light("AREA", (1.3, -1.2, 1.4), 12, (.3, .7, 1), .6, (0, -.4, 1.4))
    ce = K.pbr("cp", (.10, .45, .60), .2, coat=.9)
    G = K.empty("cup")
    K.prim("cylinder", "c1", ce, G, loc=(0, 0, .0), radius=.046, depth=.085, vertices=48, bevel=.010)
    K.prim("torus", "c3", ce, G, loc=(.055, 0, 0), rot=(PI / 2, 0, 0), major_radius=.024, minor_radius=.007, major_segments=32)
    s0 = T.w(15, 1) - T.w(15) + 1.05

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 60
        k = ease(seg(lt, s0, s0 + .30)) * (1 - ease(seg(lt, s0 + 1.0, s0 + 1.3)))      # a sip in the middle of the sentence
        G.location = (.05 - lerp(.17, .035, k), -.35 - lerp(.36, .225, k), lerp(1.22, 1.475, k))
        G.rotation_euler = (.55 * k, 0, PI)
        hands(z, HANG, ((.30, -.16, .98, 1.3, 0.), (-lerp(.24, .115, k), -lerp(.33, .23, k), lerp(1.17, 1.44, k), -.55, 1.5)), 1)
        K.face(z, brows=-.15, lids=-.75, jaw=T.amp(t, "Z") * .8, yaw=.03 * math.sin(t), pitch=-.02 - .06 * k, blink=lt - 1.0 if lt < 2 else lt - 3.4)
        r = ease(seg(lt, .9, 1.8))
        b.location.z = lerp(-.60, -.02, r)
        C.act(t, 0, look=(.75, .35), wide=.7 * r, brow=-1, yaw=.25, tilt=.05 * math.sin(t * 3), shake=.5 * r, arms=(.3, .3), blink=lt - 2.6)
        cam((lerp(.35, -.10, ease(u)), lerp(-2.0, -1.62, ease(u)), 1.42), (lerp(.03, -.12, ease(u)), -.35, lerp(1.42, 1.38, u)), 29, roll=.02 * math.sin(lt))
    return anim


def s_armour(S, T):
    """Pot, pillows, life ring. Ready."""
    c = C.cabin()
    dark(c, 70)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (0, -.35, .02), (0, 0, 0), (.95,) * 3
    K.light("AREA", (-.9, -1.9, 2.2), 34, (1, .88, .70), .8, (0, -.4, 1.1))
    K.light("AREA", (1.3, -1.2, 1.0), 14, (.3, .7, 1), .6, (0, -.4, 1.1))
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    stl = K.pbr("pot", (.80, .82, .85), .18, 1., bump=.03, bscale=20)
    P = K.empty("pot", (0, 0, .345), H)
    P.rotation_euler = (.10, .12, 0)
    K.prim("cylinder", "p1", stl, P, loc=(0, 0, .13), radius=.315, depth=.28, vertices=72, bevel=.05)
    K.prim("torus", "p2", stl, P, loc=(0, 0, 0), major_radius=.32, minor_radius=.02, major_segments=72)
    K.prim("cylinder", "p3", K.pbr("ph", (.03, .03, .035), .4), P, loc=(.52, 0, .16), rot=(0, PI / 2, 0), radius=.032, depth=.36, vertices=28, bevel=.01)
    ring, wt = K.pbr("lr", (1, .16, .02), .4, coat=.4), K.pbr("lw", (.96, .95, .92), .5)
    L = K.empty("lr", (0, 0, .13), B)
    for k in range(8):
        a0 = k * PI / 4
        ps = [(.36 * math.cos(a0 + q * PI / 16), .33 * math.sin(a0 + q * PI / 16), 0) for q in range(5)]
        rr = []
        for q in range(9):
            a = a0 + q * PI / 32
            rr.append([((.37 + .075 * math.cos(w)) * math.cos(a), (.35 + .075 * math.cos(w)) * math.sin(a), .085 * math.sin(w)) for w in [2 * PI * i / 24 for i in range(24)]])
        sea.loft("lr", rr, (ring, wt)[k % 2], L, cap=False)
    pc = [K.pbr("pw%d" % i, x, .9) for i, x in enumerate(((.20, .55, .85), (.95, .78, .20), (.80, .20, .45)))]
    for i, (x, y, z, r) in enumerate(((-.24, -.16, .40, .5), (.24, -.16, .40, -.5), (0, .27, .35, 0))):
        K.prim("uv_sphere", "pw", pc[i], B, loc=(x, y, z), rot=(.2, r * .4, r), scale=(.19, .10, .15), segments=40, ring_count=24)

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 70
        j = abs(math.sin(lt * 7.5)) * (.06 + .02 * T.amp(t, "B"))
        b.location.z = .02 + j
        b.rotation_euler = (0, .06 * math.sin(lt * 7.5), .10 * math.sin(lt * 3))
        P.location.z = .345 + .9 * j + .5 * (1 - ease(seg(lt, .0, .16)))
        C.act(t, T.amp(t, "B"), look=(0, -.1), wide=.5, brow=-1, yaw=.10 * math.sin(lt * 5), arms=(2.2 + .4 * math.sin(lt * 15), 2.2 - .4 * math.sin(lt * 15)), blink=lt - 1.5)
        k = ease(u)
        cam((lerp(-.45, .35, k), lerp(-1.75, -2.1, k), lerp(.95, 1.25, k)), (0, -.35, 1.10), 24, roll=.07 - .14 * k)
        return {"fade": ease(seg(t, T.dur - .12, T.dur))}
    return anim


TITLE = None
SOURCES = [(7, 7, "NOAA Ocean Exploration")]


# ---------- sound ----------
def music_moves(T):
    return [("cut", 0, T.w(0) + .2), ("lift", T.w(1), T.we(1)), ("cut", T.w(2) - .2, T.we(2) + .2), ("lift", T.w(6) - .2, T.we(7)), ("cut", T.w(10) - .2, T.we(11) + .5), ("lift", T.w(13), T.we(13)), ("cut", T.w(14) - .2, T.we(15) + .3)]


def sfx(T):
    out = [("clang", .15, -6), ("boom", .15, -4), ("clang", 1.9, -10), ("riser", T.w(1), -8), ("boom", T.w(1, 2), 0)]
    out += [("thud", T.w(3) - .35 + .12 + .40 * i, 2) for i in range(7)]
    out += [("ding", T.w(6), -9), ("bubble", T.w(7) - .1, 2), ("bubble", T.w(7) + .7, 2), ("boing", T.we(7), -7), ("bubble", T.w(9, 3), 1), ("ding", T.w(11), -8), ("clang", T.w(14, 1) + .1, -12), ("clang", T.w(16) - .3, -6)]
    return out
