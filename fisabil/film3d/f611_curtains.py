"""FILM 6, scene 11: a hammock between two telegraph posts, and the biggest picture in the world above it.

Lines: 0 B and these colours, Ziad? who paints them? | 1 Z particles too small to be seen strike the air. and it lights up | 2 B the green? | 3 Z oxygen | 4 B and the red? | 5 Z oxygen too. but... higher | 6 B I am breathing colours! | 7 Z you don't breathe |
8 B don't spoil my moment | 9 Z on that night people saw it in Cuba. over their heads! | 10 B and were they afraid? | 11 Z many thought that the cities were burning | 12 B and I think it is the most beautiful letter I have seen in my life
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f608_race import lights
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "NASA Space Place"), (3, 5, "NASA"), (9, 9, "Geophysical Institute, Alaska"), (11, 11, "History.com")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_hammock)), dict(t0=w(1) - .3, f=live(s_hits)), dict(t0=w(2) - .3, f=live(s_palette)), dict(t0=w(3) - .3, f=live(s_oxygen)), dict(t0=w(4) - .3, f=live(s_lift)), dict(t0=w(5) - .3, f=live(s_floors)),
            dict(t0=w(6) - .3, f=live(s_breathe)), dict(t0=w(7) - .3, f=live(s_flat)), dict(t0=w(8) - .3, f=live(s_moment)), dict(t0=w(9) - .3, f=live(s_cuba)), dict(t0=w(10) - .3, f=live(s_afraid)), dict(t0=w(11) - .3, f=live(s_buckets)), dict(t0=w(12) - .3, f=live(s_letter))]


BIG = ((W.GREEN, W.RED, 15, 2.4, 13, 1.0), (W.GREEN, W.VIOLET, 21, 3.2, 14, .85), (W.RED, W.VIOLET, 28, 5.0, 18, .9)) if "W" in globals() else ()


def hammock(par=None, l=1.5):
    """A striped cloth between two ends, 2 l long, hanging in x. Returns (E, sag(t))."""
    E = K.empty("hm", (0, 0, 0), par)
    n, m = 60, 16
    o = K.mesh("h", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("hm0", (.88, .80, .62), .9, sss=.2, bump=.4, bscale=50), E)
    for k, c in enumerate(((.86, .26, .05), (.86, .26, .05), (.86, .26, .05))):
        o.data.materials.append(K.pbr("hm%d" % (k + 1), c, .9, sss=.2, bump=.4, bscale=50))
    o.data.polygons.foreach_set("material_index", [(0, 1, 0, 2, 0, 3)[(i // 2) % 6] for j in range(m) for i in range(n)])
    o.modifiers.new("t", "SOLIDIFY").thickness = .012
    co = []
    for j in range(m + 1):
        v = j / m * 2 - 1
        for i in range(n + 1):
            u = i / n * 2 - 1
            w = .46 * (1 - abs(u) ** 5 * .9)
            co += (u * l, v * w, -.62 * (1 - u * u) + .20 * v * v * (1 - u ** 4))
    o.data.vertices.foreach_set("co", co)
    rp = K.pbr("rop", (.55, .38, .18), .9, bump=.8, bscale=40)
    for q in (-1, 1):
        for k in (-1, -.33, .33, 1):
            K.tube("r", [(q * l, k * .10, .0 + .02 * k * k), (q * (l + .22), k * .03, .07), (q * (l + .42), 0, .14)], .009, rp, E)
    return E


def lie(z, x, y, h, rot=0.):
    """Ziad on his back, head at -x."""
    z.matrix_world = Matrix.Translation((x, y, h)) @ Matrix.Rotation(rot, 4, "X") @ Matrix.Rotation(PI / 2 + 0, 4, "Z") @ Matrix.Rotation(-PI / 2 + .10, 4, "X")
    bpy.context.view_layer.update()


def s_hammock(S, T):
    """Seen from their feet and then from the side: the whole sky is on, and two pairs of eyes are in it."""
    A = W.night(1.5, W.RED, (0, 0, 1.2), bands=BIG, seed=111.)
    h = W.desert(111, flat=6)
    L = W.Line((-2.35, .30, 0), (22, .9, 0), 6, 2.7, h)
    W.cactus((-4.2, 5.0, h(-4.2, 5)), 1.1, 3, (.55, .10, .06))
    K.prim("cylinder", "p0", bpy.data.materials["pst"], None, loc=(2.15, .3, 1.2), radius=.065, depth=2.6, vertices=20)
    HE = K.empty("he", (0, .25, 1.12))
    hammock(HE, 1.62)
    z = W.ziad((0, 0, 0), 0)
    b = W.burghi()

    def anim(t, lt, u):
        A.move(t, 1.2)
        L.pulse(t, .6, .15)
        s = .10 * math.sin(lt * 1.6)
        HE.rotation_euler.x = s
        lie(z, .95, .30 + .55 * s, .60, s)
        hands(z, HANG, ((.30, .28, 1.62, -.2, .3), (-.30, .28, 1.62, -.2, .3)), .0)
        K.face(z, brows=.5, lids=.05, jaw=0, yaw=.0, pitch=-.05, blink=lt - 1.0)
        S3.wear(z)
        place(b, .86, -.38, .10 + .02 * math.sin(lt * 2), .15)
        C.act(t, T.amp(t, "B"), look=(-.1, .95), wide=.6, brow=.6, nod=-.30, tilt=.08, arms=(.8, 1.9 + .2 * math.sin(lt * 3)), blink=lt - 1.3)
        cam((lerp(1.6, -.2, ease(u)), lerp(-3.4, -4.6, u), lerp(1.7, .85, ease(u))), (0, .3, lerp(1.0, 1.75, ease(u))), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def gasball(par, r, c, i, es=.0):
    """An air particle with a face. Returns (E, eyes, material)."""
    E = K.empty("gb", (0, 0, 0), par)
    m = K.pbr("gas%d" % i, c, .35, coat=.7, sss=.3, emit=c, es=es)
    K.prim("ico_sphere", "g", m, E, subdivisions=5, radius=r)
    e = Z5.eyes(E, .24 * r, .28 * r, -.88 * r, .14 * r)
    mo = K.prim("uv_sphere", "gm", K.pbr("gmo", (.22, .01, .015), .4), E, loc=(0, -.93 * r, -.30 * r), scale=(.16 * r, .06 * r, .05 * r), segments=20, ring_count=12)
    return E, e, m, mo


def s_hits(S, T):
    """Smaller than small: hot little bullets from the Sun, sleepy balls of air. Tock: one wakes up and lights."""
    K.world((.008, .008, .035), 1)
    K.Fog(5, 22, (.02, .03, .12), .8)
    r = random.Random(6)
    B = []
    for i in range(15):
        x, y, z = -2.6 + 1.3 * (i % 5) + r.uniform(-.2, .2), .3 + 1.3 * (i // 5), .35 + .95 * ((i * 2) % 3) + r.uniform(-.2, .2)
        E, e, m, mo = gasball(None, .34, (.10, .16, .34), 20 + i)
        B.append((E, e, m, mo, Vector((x, y, z)), .7 + .23 * ((i * 7) % 15)))
    pm = K.pbr("prt", (1, .8, .4), .4, emit=(1, .58, .14), es=5.)
    PT = [K.prim("ico_sphere", "pt", pm, None, subdivisions=3, radius=.05) for _ in B]
    TL = [[K.prim("ico_sphere", "tl", pm, None, subdivisions=2, radius=.05 * (1 - .15 * k)) for k in range(1, 5)] for _ in B]
    RG = [K.prim("torus", "rg", K.pbr("rgo", (.2, 1, .5), .4, emit=(.10, 1, .35), es=2.5), None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.02, major_segments=60, minor_segments=8) for _ in B]
    lights((0, 1, 1.2), .8, (.6, .7, 1))
    GL = K.light("POINT", (0, -.6, 1.3), 0, (.15, 1, .4), 1.)
    cg, cr = Vector((.05, 1, .28)), Vector((1, .08, .10))

    def anim(t, lt, u):
        n = 0
        for i, ((E, e, m, mo, p, a), o, tr, g) in enumerate(zip(B, PT, TL, RG)):
            q = lt - a
            hit = q > 0
            k = min(1, max(0, q) * 9) if hit else 0
            n += k
            sh = .16 * math.exp(-4 * max(0, q)) * hit
            E.location = p + Vector((.05 * math.sin(t * 1.3 + i) - sh, 0, .06 * math.sin(t * 1.7 + i * 2)))
            E.scale = (1 - sh, 1, 1 + sh)
            c = cr if i % 4 == 3 else cg
            bs = m.node_tree.nodes["Principled BSDF"]
            bs.inputs["Base Color"].default_value = (*(Vector((.10, .16, .34)).lerp(c, k)), 1)
            em = bs.inputs["Emission Color"] if "Emission Color" in bs.inputs else bs.inputs["Emission"]
            em.default_value = (*c, 1)
            bs.inputs["Emission Strength"].default_value = k * (.55 + .8 * math.exp(-3 * max(0, q)))
            Z5.look(e, 0, .1, .24 * .34, 9 if hit else .06, 1 if hit and q < .8 else .1)
            mo.scale = (.05, .02, .012 + .045 * k * math.exp(-1.2 * max(0, q)))
            d0 = Vector((3.4, -.9, 2.2))
            f = q / .55
            for j, w in enumerate([o] + tr):
                ff = f - .05 * j
                w.location = p + d0 * max(0, -ff) + Vector((.20, -.22, .14))
                w.hide_render = hit or ff < -1.4
            g.location, g.scale = p + Vector((0, -.2, 0)), (.35 + 1.1 * max(0, q),) * 3
            g.hide_render = not hit or q > .6
        GL.data.energy = 5 * n
        cam((lerp(1.5, -.7, ease(u)), lerp(-2.6, -3.9, u), lerp(1.8, 1.2, u)), (lerp(.2, 0, u), .8, 1.25), 27, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_palette(S, T):
    """A beret, a palette, a brush of a metre: he paints green on the air and it stays."""
    A = W.night(1.2, W.GREEN, (0, 0, 1.3), bands=((W.GREEN, (.05, .9, .75), 20, 2.6, 12, 1.1), (W.GREEN, W.VIOLET, 28, 4., 14, .7)), seed=113.)
    W.desert(113, flat=14)
    b = W.burghi()
    HD = bpy.data.objects["b_head"]
    for o in list(HD.children_recursive):
        if o.name.split(".")[0] in ("c0", "c1", "c2", "c3") and o.type == "MESH":
            o.hide_render = True
    bk = K.pbr("ber", (.55, .02, .05), .9, bump=.3, bscale=40, sss=.1)
    o = K.prim("ico_sphere", "be", bk, HD, loc=(.07, .02, .53), rot=(0, .25, 0), scale=(.36, .33, .10), subdivisions=5)
    K.tube("be", [(.09, .02, .60), (.10, .02, .68)], .016, bk, HD)
    PL = K.empty("pl")
    K.prim("cylinder", "p", K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8), PL, scale=(1.25, .9, 1), radius=.20, depth=.022, vertices=50, bevel=.006)
    for i, c in enumerate((W.GREEN, W.RED, W.VIOLET, (1, .7, .1), (.05, .45, 1))):
        a = .6 + i * .95
        K.prim("ico_sphere", "p", K.pbr("pc%d" % i, c, .2, coat=1., emit=c, es=.6), PL, loc=(.17 * math.cos(a), .12 * math.sin(a), .022), scale=(1, 1, .5), subdivisions=4, radius=.045)
    BR = K.empty("br")
    K.prim("cylinder", "b", K.pbr("pcl", (1, .55, .03), .35, coat=.5), BR, loc=(0, 0, .20), radius=.014, depth=.62, vertices=14)
    V.lathe("b", [(.0, 0), (.035, .01), (.05, .06), (.03, .13), (0, .17)], K.pbr("brg", W.GREEN, .4, emit=W.GREEN, es=1.2), BR, n=24).location = (0, 0, .50)
    n = 90
    ST = K.mesh("st", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("stg", W.GREEN, .6, emit=W.GREEN, es=1.1, alpha=.8))

    def P(q):
        return Vector((-1.15 + 2.3 * q, .10 + .25 * math.sin(q * 5), 2.05 + .26 * math.sin(q * 9 + .5)))

    def anim(t, lt, u):
        A.move(t, 1.1)
        g = min(1, max(0, lt - .1) / 1.3)
        co = []
        for i in range(n):
            q = min(i / (n - 1), g)
            p = P(q)
            w = .10 + .22 * q
            co += (p.x, p.y, p.z - .06, p.x, p.y + .05, p.z + w + .05 * math.sin(q * 22 + lt * 5))
        ST.data.vertices.foreach_set("co", co)
        ST.data.update()
        place(b, lerp(-.35, .20, ease(g)), .0, 0, lerp(-.3, .3, g))
        C.act(t, T.amp(t, "B"), look=(lerp(-.4, .6, g), .8), wide=.5, brow=.8, nod=-.15, tilt=.10 * math.sin(lt * 3), arms=(1.2, 2.5), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = sorted((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda v: v.z)
        PL.location, PL.rotation_euler = h[0] + Vector((0, -.08, .04)), (.55, 0, .3)
        d = P(g) - h[1]
        BR.location, BR.rotation_euler = h[1], d.to_track_quat("Z", "Y").to_euler()
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.5, -3.1, u), lerp(.9, 1.25, u)), (.05, 0, lerp(1.42, 1.48, u)), 28, roll=lerp(-.10, .08, u))
        return {}
    return anim


def pair(c, es, i, loc, s=1.):
    """Oxygen: two balls that never let go of each other."""
    J = K.empty("ox", loc)
    J.scale = (s,) * 3
    O = []
    for q in (-1, 1):
        E, e, m, mo = gasball(J, .34, c, i + (q > 0), es)
        E.location = (q * .27, 0, 0)
        O.append((q, E, e, mo))
    return J, O


def s_oxygen(S, T):
    """The star of the evening takes a bow: two green balls, hand in hand, on a stage of night."""
    K.world((.004, .012, .02), 1)
    K.Fog(5, 18, (.01, .10, .07), .8)
    J, O = pair((.03, .8, .2), .22, 40, (0, 0, 1.15), 1.15)
    r = random.Random(4)
    BK = [(pair((.04, .8, .25), .15, 50 + 2 * i, (r.uniform(-3, 3), r.uniform(2.2, 5.5), r.uniform(.2, 2.6)), r.uniform(.5, .8)), r.random()) for i in range(12)]
    K.light("AREA", (-2, -2.6, 3), 70, (.8, 1, .85), 1.1, (0, 0, 1.1))
    K.light("AREA", (2.2, .8, 2.4), 90, (.10, .6, 1), 1.2, (0, 0, 1.1))
    K.light("POINT", (0, -.7, 1.2), 5, (.1, 1, .35), .4)
    sp = [K.light("SPOT", (x, -1, 5), 300, (.4, 1, .6), .1, (0, 0, 1.1), angle=20) for x in (-2.2, 2.2)]

    def anim(t, lt, u):
        bw = .55 * math.sin(PI * min(1, max(0, lt - .5) / .9))
        J.rotation_euler = (bw, .22 * math.sin(lt * 4), .35 * math.sin(lt * 2.4))
        J.location.z = 1.15 + .10 * abs(math.sin(lt * 5))
        for q, E, e, mo in O:
            E.location.x = q * (.27 + .025 * math.sin(lt * 14))
            Z5.look(e, -q * .2, .1, .24 * .34, lt - 1.0 - .1 * q, .3)
            mo.scale = (.075, .02, .03 + .012 * math.sin(lt * 11))
        for ((B, OO), p) in BK:
            B.rotation_euler = (0, lt * (1 + p) + p * 6, .5 * math.sin(lt * 2 + p * 6))
            for q, E, e, mo in OO:
                Z5.look(e, 0, 0, .24 * .34, 9, .1)
        cam((lerp(-1.0, .6, ease(u)), lerp(-2.2, -3.0, u), lerp(.9, 1.3, u)), (0, 0, 1.18), 27, roll=lerp(-.12, .09, u))
        return {}
    return anim


def s_lift(S, T):
    """A lift made of one telegraph post cage: he shoots up out of the green, into the red."""
    A = W.night(.9, W.GREEN, (0, 0, 1), bands=((W.GREEN, (.05, .9, .75), 13, -2.0, 9, 1.0), (W.GREEN, W.RED, 19, 2., 13, .9), (W.RED, W.VIOLET, 25, 11, 17, 1.1)), seed=115.)
    b = W.burghi()
    go, wd = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    CG = K.empty("cg")
    for z in (-.04, 2.05):
        K.prim("cube", "c", wd, CG, loc=(0, 0, z), scale=(.72, .55, .04), bevel=.015, size=2)
    for x in (-.68, .68):
        for y in (-.50, .50):
            K.prim("cylinder", "c", go, CG, loc=(x, y, 1.0), radius=.022, depth=2.1, vertices=16)
    for i in range(7):
        K.prim("cylinder", "c", go, CG, loc=(-.68 + .227 * i, .50, 1.0), radius=.010, depth=2.1, vertices=10)
    K.prim("cylinder", "c", go, CG, loc=(0, 0, 6), radius=.016, depth=8, vertices=10)
    L_ = [(o, o.location.z) for o in bpy.data.objects if o.type == "LIGHT"]
    K.light("POINT", (0, -.3, 1.9), 7, (1, .7, .4), .1).parent = CG

    def anim(t, lt, u):
        A.move(t, 1.1)
        k = ease(seg(lt, .15, max(1.2, lt / max(u, 1e-3) - .1)))
        z = 9.5 * k
        CG.location.z = z
        for o, z0 in L_:
            o.location.z = z0 + z
            o.data.color = tuple(lerp(a, c, k) for a, c in zip((.3, 1, .55), (1, .22, .18)))
        place(b, 0, 0, z + .03 * math.sin(lt * 30) * (1 - k), .15)
        C.act(t, T.amp(t, "B"), look=(.2, .9), wide=.9, brow=.4, nod=-.20, tilt=.06 * math.sin(lt * 9), arms=(1.5, 2.2), blink=lt - .9)
        cam((lerp(1.5, -.6, ease(u)), lerp(-3.8, -4.6, u), z + lerp(1.9, .7, u)), (0, 0, z + lerp(1.0, 1.35, u)), 27, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_floors(S, T):
    """A block of flats in the sky: green oxygen dances on the lower floor, red oxygen sunbathes on the roof. A ladder joins them."""
    A = W.night(1., W.RED, (0, 0, 2.0), seed=116.)
    gl = K.pbr("flg", (.05, .10, .16), .12, coat=1., alpha=.55)
    rm = (K.pbr("fg1", W.GREEN, .4, emit=W.GREEN, es=1.4), K.pbr("fg2", W.RED, .4, emit=W.RED, es=1.4))
    fl = []
    for z, m in ((.0, rm[0]), (1.95, rm[1])):
        K.prim("cube", "fl", gl, None, loc=(.75, .3, z - .05), scale=(1.75, .85, .05), size=2)
        for y, a in ((-.55, 1.75),):
            K.prim("cube", "fl", m, None, loc=(.75, y, z - .05), scale=(a, .025, .06), size=2)
    wd = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    for x in (2.05, 2.35):
        K.prim("cylinder", "ld", wd, None, loc=(x, -.40, 1.25), radius=.022, depth=2.6, vertices=14)
    for i in range(9):
        K.prim("cylinder", "ld", wd, None, loc=(2.2, -.40, .15 + .28 * i), rot=(0, PI / 2, 0), radius=.015, depth=.30, vertices=10)
    LO = [pair((.03, .8, .2), .25, 60 + 2 * i, (.05 + 1.05 * i, .1 + .25 * (i % 2), .50), .78) for i in range(2)]
    HI = [pair((.9, .05, .07), .3, 70 + 2 * i, (.05 + 1.05 * i, .1 + .25 * (i % 2), 2.35), .78) for i in range(2)]
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for J, O in HI:
        for q, E, e, mo in O:
            for s in (-1, 1):
                K.prim("uv_sphere", "sg", bk, E, loc=(s * .24 * .36, -.98 * .34, .15 * .34), scale=(.095, .03, .070), segments=30, ring_count=18)
            K.prim("cube", "sg", bk, E, loc=(0, -1.02 * .34, .20 * .34), scale=(.10, .008, .010), size=2)
    z = W.ziad((-1.45, -.15, 0), .45)
    K.prim("cylinder", "ped", gl, None, loc=(-1.45, -.10, -.06), radius=.55, depth=.10, vertices=60)
    K.light("AREA", (.7, -1.5, 1.0), 14, (.3, 1, .5), .8, (.7, .3, .5))
    K.light("AREA", (.7, -1.5, 3.0), 18, (1, .3, .25), .8, (.7, .3, 2.3))
    p = T.w(5, 3) - T.w(5) + .3 if len(T.lines[5]["words"]) > 3 else 1.6

    def anim(t, lt, u):
        A.move(t)
        for i, (J, O) in enumerate(LO):
            J.location.z = .42 + .16 * abs(math.sin(lt * 6 + i))
            J.rotation_euler = (0, .35 * math.sin(lt * 6 + i), .3 * math.sin(lt * 3 + i))
            for q, E, e, mo in O:
                Z5.look(e, 0, .2, .24 * .34, lt - 1 - .3 * i, .3)
                mo.scale = (.06, .02, .03)
        for i, (J, O) in enumerate(HI):
            J.rotation_euler = (0, .06 * math.sin(lt * 1.5 + i), 0)
            for q, E, e, mo in O:
                Z5.look(e, 0, 0, .24 * .34, 9, 0)
                mo.scale = (.07, .02, .012)
        k = ease(seg(lt, p - .3, p + .1))
        hands(z, HANG, ((.50, -.30, lerp(1.12, 1.92, k), .0, .3), (-.34, -.36, 1.10, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=.35, pitch=lerp(.08, -.22, k), blink=lt - .9)
        S3.wear(z)
        q = ease(seg(lt, p - .5, p + .5))
        cam((lerp(-1.7, .3, ease(u)), lerp(-4.4, -5.2, u), lerp(.8, 1.9, q)), (lerp(.1, .25, u), .1, lerp(1.05, 1.62, q)), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_breathe(S, T):
    """He inhales. Ribbons of green and red run into him; his belly lights up like a lantern."""
    A = W.night(1.2, W.RED, (0, 0, 1.3), seed=117.)
    W.desert(117, flat=14)
    b = W.burghi()
    n = 60
    cs = (W.GREEN, W.RED, W.VIOLET)
    RB = [K.mesh("rb", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("rib%d" % (i % 3), cs[i % 3], .6, emit=cs[i % 3], es=1.5, alpha=.8)) for i in range(9)]
    r = random.Random(3)
    AN = [(2 * PI * i / 9 + r.uniform(-.2, .2), r.uniform(1.8, 2.8), r.uniform(0, 6)) for i in range(9)]
    L = K.light("POINT", (0, -.55, 1.0), 0, (.3, 1, .5), .2)
    HL = K.prim("uv_sphere", "gl", K.pbr("glb", (.3, 1, .6), 1., emit=(.15, 1, .45), es=.7, alpha=.20), None, segments=40, ring_count=26)

    def anim(t, lt, u):
        k = ease(seg(lt, .05, 1.2))
        A.move(t, 1.3 - .5 * k)
        mo = Vector((0, -.38, 1.42))
        for o, (a, R, p) in zip(RB, AN):
            co = []
            for i in range(n):
                q = i / (n - 1)
                rr = R * q ** .8
                aa = a + 1.5 * (1 - q) ** 1.5 + .25 * math.sin(q * 6 - lt * 6 + p)
                c = mo + Vector((rr * math.cos(aa) * 1.25, .9 * q, rr * math.sin(aa) * .75))
                w = (.012 + .13 * q * (1 - q * .5)) * k * (.6 + .4 * math.sin(q * 14 - lt * 12 + p))
                co += (c.x - w * math.sin(aa), c.y, c.z + w * math.cos(aa), c.x + w * math.sin(aa), c.y, c.z - w * math.cos(aa))
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        L.data.energy = 14 * k * (.8 + .2 * math.sin(lt * 8))
        HL.location, HL.scale = (0, 0, .92), (.40 * k + .001,) * 3
        place(b, 0, 0, .10 * k, .05 * math.sin(lt * 2))
        C.act(t, max(T.amp(t, "B"), .5 * (lt < .3)), look=(0, .4), wide=.1, brow=.9, nod=-.22 * k, tilt=.06 * math.sin(lt * 3), arms=(1.2 + .9 * k, 1.2 + .9 * k), blink=.06 if .3 < lt < 1.1 else 9)
        cam((lerp(1.0, -.4, ease(u)), lerp(-2.3, -3.1, u), lerp(1.1, 1.25, u)), (0, 0, lerp(1.35, 1.30, u)), 28, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_flat(S, T):
    """Ziad in the hammock turns only his eyes."""
    A = W.night(1.3, W.VIOLET, (0, 0, 1.2), seed=118.)
    W.desert(118, flat=14)
    HE = K.empty("he", (.15, .25, 1.12))
    hammock(HE, 1.62)
    for x in (-2.0, 2.25):
        K.prim("cylinder", "p0", K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9), None, loc=(x, .3, 1.2), radius=.065, depth=2.6, vertices=20)
    z = W.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        A.move(t)
        s = .06 * math.sin(lt * 1.6)
        HE.rotation_euler.x = s
        lie(z, 1.10, .30 + .5 * s, .60, s)
        hands(z, HANG, ((.30, .28, 1.62, -.2, .3), (-.30, .28, 1.62, -.2, .3)), 0)
        K.face(z, brows=-.2, lids=.35, jaw=T.amp(t, "Z"), yaw=.55 * ease(seg(lt, .15, .5)), pitch=0, blink=lt - .7)
        S3.wear(z)
        cam((lerp(-1.6, -.6, ease(u)), lerp(-1.9, -2.3, u), lerp(1.75, 1.35, u)), (lerp(-.55, -.40, u), .25, .85), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_moment(S, T):
    """So close that there are only two eyes, and in each a small aurora."""
    A = W.night(1.6, W.RED, (0, 0, 1.4), seed=119.)
    W.desert(119, flat=14)
    b = W.burghi()
    HD = bpy.data.objects["b_head"]
    CL = [K.light("AREA", (x, -2.0, 2.2), 0, c, .7, (0, 0, 1.45)) for x, c in ((-1.3, W.GREEN), (0, W.RED), (1.3, W.VIOLET))]
    tr = K.prim("ico_sphere", "tr", K.pbr("oil", (.02, .012, .008), .05, coat=1.), None, subdivisions=4, radius=.028)

    def anim(t, lt, u):
        A.move(t, 1.2)
        for i, l in enumerate(CL):
            l.data.energy = 26 + 24 * math.sin(lt * 1.7 + 2.1 * i)
        place(b, 0, 0, 0, .18)
        C.act(t, T.amp(t, "B"), look=(.15, .8), wide=.35, brow=.75, nod=-.12, tilt=.07 * math.sin(lt * 1.5), arms=(.6, 1.3), blink=lt - .8)
        k = seg(lt, .6, 1.9)
        bpy.context.view_layer.update()
        tr.location = HD.matrix_world @ Vector((.20, -.34 - .02 * k, .10 - .28 * k))
        tr.scale = (1, .8, 1.2 + .5 * k)
        cam((lerp(.55, -.15, ease(u)), lerp(-1.25, -1.65, u), lerp(1.32, 1.42, u)), (.02, 0, lerp(1.50, 1.46, u)), 30, roll=lerp(.09, -.07, u))
        return {}
    return anim


def palm(loc, s=1., seed=1, lean=.4):
    """A coconut palm with a bent trunk. Returns [fronds]."""
    E = K.empty("pa", loc)
    E.scale, r = (s,) * 3, random.Random(seed)
    P = [(lean * (k / 6) ** 2 * 1.6, 0, 3.0 * k / 6) for k in range(7)]
    tr = K.pbr("ptr", (.26, .15, .08), .9, bump=.8, bscale=6)
    K.tube("t", P, .13, tr, E, taper=(1.5, 1, .8))
    for k in range(1, 14):
        q = k / 14
        K.prim("torus", "t", tr, E, loc=(lean * q * q * 1.6, 0, 3.0 * q), rot=(0, .9 * lean * q, 0), major_radius=.125 + .05 * (1 - q), minor_radius=.018, major_segments=30, minor_segments=8)
    J0 = Vector(P[-1])
    gm = K.pbr("plf", (.04, .30, .08), .6, coat=.3, sss=.1)
    F = []
    for i in range(11):
        J = K.empty("fr", J0, E)
        J.rotation_euler.z = 2 * PI * i / 11 + r.uniform(-.2, .2)
        v, f = [], []
        n = 16
        for k in range(n + 1):
            q = k / n
            x, z = 1.65 * q, .45 * math.sin(PI * q * .75) - .95 * q * q
            w = .30 * math.sin(PI * min(1, q * 1.02 + .06)) * (1 if k % 2 else .55)
            v += [(x, -w, z - .30 * w), (x, 0, z), (x, w, z - .30 * w)]
        for k in range(n):
            f += [(3 * k, 3 * k + 1, 3 * k + 4, 3 * k + 3), (3 * k + 1, 3 * k + 2, 3 * k + 5, 3 * k + 4)]
        K.mesh("lf", v, f, gm, J)
        F.append((J, i))
    for i in range(9):                                                                   # a full bunch, never a pair
        a, d = 2.4 * i, i % 3
        K.prim("ico_sphere", "cn", K.pbr("ccn%d" % d, ((.24, .30, .05), (.34, .20, .05), (.20, .24, .05))[d], .7, bump=.4, bscale=14), E, loc=J0 + Vector(((.15 + .03 * d) * math.cos(a), (.15 + .03 * d) * math.sin(a), -.08 - .09 * d)), subdivisions=4, radius=.085)
    return F


def beach():
    """Warm sand, a dark sea that mirrors the sky. Returns move(t)."""
    sd = K.pbr("snd", (.62, .42, .24), .9, bump=.4, bscale=14, col2=(.50, .32, .18), cscale=2)
    K.terrain("bs", sd, (26, 9), 120, lambda x, y: .03 * math.sin(x * 2 + y) - .22 * max(0, y - 1.2 + .25 * math.sin(x * .6)))
    m = K.pbr("bse", (.006, .035, .06), .07, coat=1.)
    n = 150
    o = K.mesh("se", [(0, 0, 0)] * ((n + 1) * 91), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(90) for i in range(n)], m)
    fo = K.mesh("fo", [(0, 0, 0)] * (2 * (n + 1)), [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], K.pbr("foa", (.85, .92, .95), .7, sss=.3))

    def f(t):
        co = []
        for j in range(91):
            y = 1.0 + 34 * (j / 90) ** 1.7
            for i in range(n + 1):
                x = lerp(-24, 24, i / n)
                co += (x, y, -.10 + .05 * math.sin(x * .9 + t * 1.6 + y * .7) + .035 * math.sin(x * 2.1 - t * 2 + y * 1.6))
        o.data.vertices.foreach_set("co", co)
        o.data.update()
        co = []
        for q in (0, .16):
            for i in range(n + 1):
                x = lerp(-13, 13, i / n)
                y = 1.25 - .28 * math.sin(t * 1.1) + .20 * math.sin(x * .9 + t * .4) + .08 * math.sin(x * 2.7) + q * (1 + .5 * math.sin(x * 3.1 + t))
                co += (x, y, .04 - .10 * max(0, y - 1.0))
        fo.data.vertices.foreach_set("co", co)
        fo.data.update()
    return f


def s_cuba(S, T):
    """Palms, a small harbour, a guitar in a rocking boat, and right overhead, where it never comes, the red sky."""
    A = W.night(1.5, W.RED, (0, 0, 1.2), bands=((W.RED, W.VIOLET, 14, 5.0, 14, 1.1), (W.RED, (1, .35, .1), 21, 3.5, 17, .9), (W.VIOLET, W.RED, 28, 4.0, 20, .8)), seed=120.)
    A.x = 52                                                                             # the curtains run far past both edges of the picture
    f = beach()
    F = palm((-2.2, .5, 0), 1.0, 1, .55) + palm((2.9, 1.0, 0), .85, 2, -.5) + palm((-3.6, 1.6, 0), .8, 3, .3)
    BT = K.empty("bt", (.9, 4.4, 0))
    wd, wh = K.pbr("btw", (.05, .30, .42), .5, coat=.4), K.pbr("whs", (.95, .92, .85), .4)
    n = 24
    v = []
    for k in range(n + 1):
        q = k / n * 2 - 1
        w = .42 * (1 - q * q) ** .6
        v += [(q * 1.15, -w, .30 + .16 * q * q), (q * 1.05, -.5 * w, .04), (q * 1.05, .5 * w, .04), (q * 1.15, w, .30 + .16 * q * q)]
    o = K.mesh("b", v, [(4 * k + i, 4 * k + 4 + i, 4 * k + 5 + i, 4 * k + 1 + i) for k in range(n) for i in range(3)], wd, BT)
    o.modifiers.new("t", "SOLIDIFY").thickness = .05
    K.prim("cylinder", "b", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), BT, loc=(.1, 0, 1.2), radius=.03, depth=2.2, vertices=16)
    K.mesh("b", [(.14, 0, .55), (.14, 0, 2.2), (.95, .10, .62)], [(0, 1, 2)], wh, BT, smooth=False)
    M = W.Folk("miner2", (-.45, 0, .05), .3, .62)
    M.R.parent = BT
    z = W.ziad((-.55, -.45, 0), .10)
    P1 = W.Folk("clerk2", (.75, -.25, 0), .1, .95)
    p = T.w(9, 5) - T.w(9) + .3 if len(T.lines[9]["words"]) > 6 else 2.0

    def anim(t, lt, u):
        A.move(t, 1.3)
        f(t)
        for J, i in F:
            J.rotation_euler.y = .06 * math.sin(lt * 1.6 + i)
        BT.location.z, BT.rotation_euler = .02 + .05 * math.sin(lt * 1.7), (.05 * math.sin(lt * 1.3), .05 * math.sin(lt * 1.7), .2)
        M.pose(t, look=(0, .9), wide=.8, nod=-.3, a=(.42, -.20, 1.2), blink=lt - 1)
        P1.pose(t, look=(0, .9), wide=.9, brow=.3, nod=-.3, a=(.18, -.34, 1.15), b=None, talk=.6, blink=lt - 1.3)
        k = ease(seg(lt, p - .3, p + .2))
        hands(z, HANG, ((lerp(.44, .30, k), -.32, lerp(1.2, 2.0, k), .0, .5), (-.36, -.36, 1.14, .2, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=0, jaw=T.amp(t, "Z"), yaw=.10, pitch=lerp(0, -.26, k), blink=lt - 1.0)
        S3.wear(z)
        q = ease(u)
        cam((lerp(-1.9, .7, q), lerp(-4.0, -5.0, u), lerp(1.7, .75, q)), (0, .4, lerp(1.15, 2.05, q)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_afraid(S, T):
    """Burghi behind a palm, on his head half a coconut. Something falls: the other half."""
    A = W.night(1.4, W.RED, (0, 0, 1.2), bands=((W.RED, W.VIOLET, 14, 4.0, 14, 1.0), (W.VIOLET, W.RED, 26, 4.0, 20, .8)), seed=121.)
    f = beach()
    F = palm((-.55, -.15, 0), 1.1, 4, .35)
    b = W.burghi()
    HD = bpy.data.objects["b_head"]
    for o in list(HD.children_recursive):
        if o.name.split(".")[0] in ("c0", "c1", "c2", "c3") and o.type == "MESH":
            o.hide_render = True
    br, wh = K.pbr("ccn", (.22, .11, .045), .8, bump=.5, bscale=14), K.pbr("ccw", (.95, .94, .90), .5, sss=.3)

    def half(par):
        E = K.empty("hf", (0, 0, 0), par)
        V.lathe("h", [(0, .30), (.16, .27), (.27, .16), (.30, 0)], br, E, n=50)
        V.lathe("h", [(.30, 0), (.255, .0), (.23, .13), (.13, .225), (0, .25)], wh, E, n=50)
        return E
    H1, H2 = half(HD), half(None)
    H1.location = (0, .0, .38)
    H1.scale = (1.02,) * 3
    CR = K.empty("cr", (.9, -.65, .05))                                                   # a crab looks up, too
    rd = K.pbr("crb", (.85, .10, .03), .35, coat=.7)
    K.prim("ico_sphere", "c", rd, CR, loc=(0, 0, .07), scale=(.13, .09, .06), subdivisions=5)
    for q in (-1, 1):
        for k in range(3):
            K.tube("c", [(q * .10, .03 * (k - 1), .06), (q * .18, .05 * (k - 1), .09), (q * .23, .06 * (k - 1), -.04)], .012, rd, CR)
        K.tube("c", [(q * .09, -.05, .08), (q * .16, -.12, .13)], .016, rd, CR)
        K.prim("ico_sphere", "c", rd, CR, loc=(q * .17, -.14, .17), scale=(.045, .025, .06), subdivisions=4)
        K.tube("c", [(q * .035, -.04, .11), (q * .04, -.05, .17)], .008, rd, CR)
    e = Z5.eyes(CR, .022, .028, -.06, .185)

    def anim(t, lt, u):
        A.move(t, 1.2)
        f(t)
        for J, i in F:
            J.rotation_euler.y = .08 * math.sin(lt * 2 + i)
        k = ease(seg(lt, .1, .4))
        sh = .02 * math.sin(lt * 38)
        place(b, lerp(-.35, .10, k) + sh, .35, 0, .10)
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(lt * 5), .7), wide=1, brow=-.9, tilt=.16 * k, nod=-.08, arms=(1.1, 1.4), shake=.4, blink=lt - .7)
        q = seg(lt, .6, 1.0)
        H2.location, H2.rotation_euler = (.70, -.30, 3.0 - 2.95 * q * q + .25 * math.sin(PI * seg(lt, 1.0, 1.3))), (PI * q, 0, .3)
        CR.location.z = .02 + .12 * math.sin(PI * seg(lt, 1.0, 1.25))
        Z5.look(e, 0, .8, .022, lt - 1.4, .6)
        cam((lerp(1.4, -.1, ease(u)), lerp(-2.4, -3.1, u), lerp(.6, 1.15, u)), (.12, 0, lerp(1.0, 1.12, u)), 28, roll=lerp(.11, -.07, u))
        return {}
    return anim


def s_buckets(S, T):
    """Half the town runs with buckets and one ladder towards a fire that is a thousand kilometres away."""
    A = W.night(1.2, W.RED, (0, 0, 1.2), bands=((W.RED, (1, .30, .05), 26, -1.2, 8, 1.6), (W.RED, W.VIOLET, 32, 2.0, 14, .9)), seed=122.)
    h = W.desert(122, flat=16, size=(80, 60))
    for i in range(16):                                                                  # a town in silhouette at the horizon
        r = random.Random(i)
        x = -13 + 1.7 * i
        K.prim("cube", "tw", K.pbr("5h", (.004, .003, .006), .9), None, loc=(x, 22, 1.0), scale=(r.uniform(.5, .9), .4, r.uniform(.5, 1.1)), size=2)
    ks = ("miner", "lady", "mason", "sheriff", "miner2")
    st, wt = K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("wtr", (.05, .30, .6), .05, coat=1.)
    F = []
    for i, k in enumerate(ks):
        f = W.Folk(k, (0, 0, 0), 0, 1.)
        BK = K.empty("bk", (0, 0, 0), None)
        V.lathe("b", [(0, 0), (.09, 0), (.13, .20), (.12, .20), (.085, .02)], st, BK, n=36)
        K.prim("cylinder", "b", wt, BK, loc=(0, 0, .17), radius=.118, depth=.005, vertices=30)
        K.tube("b", [(-.125, 0, .20), (0, 0, .33), (.125, 0, .20)], .007, st, BK)
        D = [K.prim("ico_sphere", "d", wt, None, subdivisions=2, radius=.022) for _ in range(5)]
        F.append((f, BK, D, i))
    z = W.ziad((-1.9, -.9, 0), .55)

    def anim(t, lt, u):
        A.move(t, 1.25)
        for f, BK, D, i in F:
            q = lt * 1.55 - 2.6 + .85 * i
            x, y = .2 + .55 * (i % 2) + .25 * q, -1.7 + 1.0 * q + 1.0
            s = math.sin(lt * 15 + i * 1.7)
            f.R.location, f.R.rotation_euler = (x - .4 + .5 * (i % 3), y, .09 * abs(s)), (0, .07 * s, PI - .2)
            f.pose(t, look=(0, .3), wide=1, brow=-.9, lean=.22, a=(.42, -.10, .62 + .05 * s), b=(-.40, -.30 + .2 * s, 1.0), talk=.7, blink=9)
            bpy.context.view_layer.update()
            p = f.B.matrix_world @ Vector((.42, -.10, .56 + .05 * s))
            BK.location, BK.rotation_euler = p + Vector((0, 0, -.33)), (.25 * s, .20 * s, 0)
            for k, o in enumerate(D):
                g = (lt * 2.3 + k / 5 + i * .3) % 1
                o.location = p + Vector((.12 * math.sin(k * 3 + i), -.35 * g, -.10 + .30 * g - .75 * g * g))
        hands(z, HANG, ((.46, -.36, 1.28, .0, .8), (-.34, -.36, 1.10, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.8, lids=0, jaw=T.amp(t, "Z"), yaw=.10, pitch=0, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-2.6, .4, ease(u)), lerp(-4.0, -5.4, u), lerp(1.0, 1.9, u)), (lerp(-.7, -.2, u), .6, lerp(1.15, 1.35, u)), 27, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_letter(S, T):
    """The camera leaves them on their hill, small, side by side, and there is only sky, folded once like a letter."""
    A = W.night(1.4, W.RED, (0, 0, 1.2), bands=((W.GREEN, W.RED, 17, 2.2, 14, 1.15), (W.GREEN, W.VIOLET, 23, 3.4, 16, .9), (W.RED, W.VIOLET, 30, 6.0, 20, 1.0)), seed=123.)
    for q in A.O:
        q[0].scale.x = 1.5
    h = W.desert(123, flat=5)
    L = W.Line((3.0, 1.5, 0), (-12, 26, 0), 8, 2.8, h)
    W.cactus((-3.4, 3.8, h(-3.4, 3.8)), 1.1, 3, (.55, .10, .06))
    z, b = W.ziad((-.42, 0, 0), PI - .12), W.burghi()
    BB = [W.bird((1.05 + .28 * i, -.25 + .1 * i, 0), 1., c, 40 + i) for i, c in enumerate(((.95, .55, .08), (.2, .6, .85)))]

    def anim(t, lt, u):
        A.move(t, 1.25)
        L.pulse(t, .7, .12)
        hands(z, HANG, ((.40, -.10, 1.25, .2, .8), (-.30, .10, 1.00, .1, .3)), .5)
        K.face(z, brows=.5, lids=.1, jaw=0, yaw=.10, pitch=-.25, blink=9)
        S3.wear(z)
        k = ease(seg(lt, 0, .9))
        place(b, .32, -.10, 0, lerp(.6, PI + .15, ease(seg(lt, 1.2, 2.0))))
        C.act(t, T.amp(t, "B"), look=(.2, .8), wide=.4, brow=.8, nod=-.22, tilt=.10 * math.sin(lt * 1.4), arms=(.8, .8), blink=lt - .9)
        for i, (B, g) in enumerate(BB):
            B.rotation_euler.z = PI + .3 * (1 if i else -1)
            g(lt + i, .0, 0, (0, .5))
        q = ease(u)
        cam((lerp(.8, 0, q), lerp(-2.6, -8.5, q), lerp(1.2, 1.0, q)), (lerp(.1, 0, q), lerp(0, 4, q), lerp(1.35, 4.3, q)), lerp(27, 21, q), roll=lerp(.06, -.03, u))
        return {}
    return anim
