"""The thief of film 2: a drop of sea water with a black mask, two wet hands and pockets. Clean and blue on the way in, black and heavy on the way out."""
import math
import random

import bpy
import kit as K
from mathutils import Vector
from sea5 import eyes, look

PI = math.pi


def drop(name="drop", bag=True, mask=True):
    """A masked water drop, about 1.25 tall, faces -y, origin under its belly. Pose with drop_act()."""
    R = K.empty(name)
    m = K.pbr("d_w", (.02, .30, .90), .04, coat=1., alpha=.88, emit=(.02, .35, .95), es=.10)
    n, N = 56, 72
    B = K.empty("d_b", (0, 0, 0), R)
    v = []
    for j in range(n + 1):
        q = j / n
        a = PI * q
        r = .40 * math.sin(a) * (1 - .52 * max(0, q - .42) / .58) ** 1.1
        z = .40 - .40 * math.cos(a) + .42 * max(0, q - .45) ** 1.4 / .55 ** 1.4
        for i in range(N):
            b = 2 * PI * i / N
            v.append((r * math.cos(b) + .10 * max(0, q - .75) ** 1.3, r * math.sin(b), z))
    K.mesh("dbody", v, [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(n) for i in range(N)], m, B)
    K.prim("uv_sphere", "dh", K.pbr("d_h", (1, 1, 1), .05, emit=(1, 1, 1), es=.8, alpha=.6), B, loc=(-.20, -.285, .62), rot=(.5, 0, .5), scale=(.035, .012, .075), segments=24, ring_count=16)
    E = K.empty("d_e", (0, 0, 0), B)
    if mask:
        mk = K.pbr("d_m", (.012, .010, .018), .5, coat=.4)
        for s in (-1, 1):
            K.prim("uv_sphere", "dm", mk, B, loc=(s * .135, -.325, .52), rot=(0, 0, s * .36), scale=(.150, .055, .105), segments=40, ring_count=24)
            K.tube("dt", [(s * .24, -.29, .53), (s * .36, -.10, .55), (s * .28, .22, .56), (s * .06, .37, .55)], .030, mk, B, (1.2, .8, .7, .6))
    ey = eyes(E, .078, .125, -.375, .525)
    mo = K.prim("cube", "do", K.pbr("d_o", (.10, .01, .03), .4), B, loc=(0, -.395, .335), scale=(.07, .02, .012), bevel=.008, size=2)
    H = []
    for s in (-1, 1):
        A = K.empty("d_a", (s * .34, -.05, .40), B)
        K.tube("da", [(0, 0, 0), (s * .14, -.05, -.08), (s * .20, -.12, -.02)], .042, m, A, (.8, .9, 1.1))
        h = K.empty("d_hd", (s * .21, -.13, .0), A)
        K.prim("uv_sphere", "dp", m, h, scale=(.075, .06, .075), segments=28, ring_count=20)
        for i in range(3):
            K.tube("df", [((i - 1) * .042, 0, .04), ((i - 1) * .062, -.015, .12)], .022, m, h, (1, .9))
        H.append(A)
    P = []
    cl = K.pbr("d_c", (.93, .90, .80), .8, bump=.2, bscale=18)
    for s in (-1, 1):                                          # the pockets, turned inside out
        p = K.empty("d_p", (s * .30, -.26, .24), B)
        p.rotation_euler = (0, s * .35, s * .75)
        K.prim("cone", "pk", cl, p, loc=(0, -.045, -.06), rot=(.35, 0, 0), scale=(1, .32, 1), radius1=.075, radius2=.050, depth=.17, vertices=32, bevel=.01)
        P.append(p)
    sk, nug = K.empty("d_s", (.0, .42, .52), B), []
    if bag:
        jt = K.pbr("d_j", (.46, .27, .10), .9, bump=.6, bscale=26)
        K.prim("uv_sphere", "ds", jt, sk, loc=(0, .16, 0), scale=(.33, .28, .34), segments=48, ring_count=32)
        K.prim("cone", "dn", jt, sk, loc=(0, .06, .37), radius1=.08, radius2=.17, depth=.16, vertices=32, end_fill_type="NOTHING")
        K.prim("torus", "dr", K.pbr("d_r", (.75, .05, .02), .6), sk, loc=(0, .07, .31), major_radius=.085, minor_radius=.022, major_segments=32)
        r = random.Random(4)
        mt = [K.pbr("nu%d" % i, c, .22, 1.) for i, c in enumerate(((1, .62, .12), (.85, .30, .12), (.55, .57, .62)))]
        for i in range(14):
            o = K.prim("ico_sphere", "nu", mt[i % 3], sk, loc=(r.uniform(-.14, .14), .06 + r.uniform(-.12, .12), .44 + r.uniform(0, .12)), subdivisions=2)
            o.scale = (r.uniform(.04, .075),) * 3
            o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
            nug.append(o)
    return dict(root=R, body=B, eyes=ey, mouth=mo, hands=H, pockets=P, sack=sk, nug=nug, mat=m.node_tree.nodes["Principled BSDF"].inputs)


def drop_act(D, t, heat=0., full=0., look_=(0, 0), wide=0., blink=9., talk=0., arms=(0., 0.), sneak=0., sq=0.):
    """heat 0 cold blue .. 1 glowing orange; full 0 empty pockets .. 1 bulging sack; sq squash."""
    a, b = Vector((.02, .30, .90)), Vector((1, .20, .02)) if full < .5 else Vector((.030, .012, .016))
    c = a.lerp(b, heat)
    D["mat"]["Base Color"].default_value = (*c, 1)
    e = Vector((.02, .35, .95)).lerp(Vector((1, .20, .02)), heat)
    D["mat"]["Emission Color"].default_value = (*e, 1)
    D["mat"]["Emission Strength"].default_value = .10 + .9 * heat * (1 - .97 * full)
    q = sq + .035 * math.sin(t * 7) + sneak * .05 * math.sin(t * 9)
    D["body"].scale = (1 + .6 * q, 1 + .6 * q, 1 - q)
    D["body"].rotation_euler = (.05 * math.sin(t * 2.2), .10 * sneak * math.sin(t * 4.5), 0)
    for A, s, k in zip(D["hands"], (-1, 1), arms):
        A.rotation_euler = (0, -s * k, .25 * s * math.sin(t * 5 + s))
    for p, s in zip(D["pockets"], (-1, 1)):
        p.scale = (1 + .7 * full, 1 + 2.2 * full, lerp1(1., .8, full))
        p.rotation_euler = (lerp1(0, .1, full), s * .35 + .12 * math.sin(t * 6 + s), s * .75)
    k = lerp1(.34, 1., full)
    D["sack"].scale = (k, k, k)
    for i, o in enumerate(D["nug"]):
        o.hide_render = full * len(D["nug"]) < i + .5
    D["mouth"].scale = (.07 - .02 * talk, .02, .012 + .035 * talk)
    look(D["eyes"], *look_, .078, blink, wide)


def lerp1(a, b, u):
    return a + (b - a) * u


def nuggets(n, seed, gold=.4):
    """Loose bits of metal: gold, copper, iron."""
    r = random.Random(seed)
    mt = [K.pbr("ng%d" % i, c, .22, 1., emit=c, es=.10) for i, c in enumerate(((1, .62, .12), (.85, .30, .12), (.55, .57, .62)))]
    out = []
    for i in range(n):
        o = K.prim("ico_sphere", "ng", mt[0 if r.random() < gold else 1 + i % 2], None, subdivisions=2)
        o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
        o.scale = (r.uniform(.03, .07),) * 3
        out.append((o, Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 1))), r.uniform(0, 7), r.uniform(.6, 1.4)))
    return out
