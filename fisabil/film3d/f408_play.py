"""FILM 4, scene 8: the crime, acted again. A toy theatre in space; Burghi gets the part of the rock.

Lines: 0 Z your honour, we shall act the crime again | 1 B and what is my part | 2 Z you are the rock | 3 B a rock? I wanted to be the hero! | 4 Z a rock the size of Mount Everest! | 5 B I like the part |
6 Z you came from far away, from behind Jupiter | 7 B what a beautiful blue planet! I shall visit it! | 8 Z your speed is 12 kilometres every second! | 9 B and where are the brakes | 10 Z no brakes | 11 B Ziad! I do not want this part!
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
    from f402_crowd import place
    from f404_charge import globe
    from mathutils import Euler, Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_fast",)
SOURCES = [(4, 4, "Discover Magazine"), (6, 6, "Scientific American (2024)"), (8, 8, "University of Michigan (2022)")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_curtain)), dict(t0=w(1) - .3, f=live(s_part)), dict(t0=w(2) - .3, f=live(s_drop)), dict(t0=w(3) - .3, f=live(s_hero)), dict(t0=w(4) - .3, f=live(s_everest)),
            dict(t0=w(5) - .3, f=live(s_like)), dict(t0=w(6) - .3, f=live(s_jupiter)), dict(t0=w(7) - .3, f=live(s_visit)), dict(t0=w(8) - .3, f=live(s_fast)), dict(t0=w(9) - .3, f=live(s_brakes)),
            dict(t0=w(10) - .3, f=live(s_none)), dict(t0=w(11) - .3, f=live(s_quit))]


def wood(name="twd", c=(.52, .26, .10), c2=(.34, .15, .05)):
    return K.pbr(name, c, .45, coat=.4, bump=.4, bscale=7, col2=c2, cscale=2.5)


def star5(r1, r2, th=.03):
    v = []
    for y in (-th, th):
        v += [((r1 if k % 2 == 0 else r2) * math.sin(PI * k / 5), y, (r1 if k % 2 == 0 else r2) * math.cos(PI * k / 5)) for k in range(10)]
    v += [(0, -th * 2.4, 0), (0, th * 2.4, 0)]
    f = [(k, (k + 1) % 10, 10 + (k + 1) % 10, 10 + k) for k in range(10)] + [(20, (k + 1) % 10, k) for k in range(10)] + [(21, 10 + k, 10 + (k + 1) % 10) for k in range(10)]
    return v, f


class Theatre:
    """A wooden toy stage: footlights, red curtains, painted night, gold stars on threads."""

    def __init__(self, seed=1, open_=1., back=((.02, .03, .16), (.10, .05, .30))):
        wd = wood()
        K.world((.05, .03, .10), .5)
        K.prim("cube", "fl", wood("tfl", (.40, .19, .07), (.26, .11, .04)), None, loc=(0, 1.0, -.08), scale=(4.4, 2.6, .08), bevel=.03, size=2)
        for i in range(-10, 11):
            K.prim("cube", "gp", K.pbr("tgp", (.10, .04, .015), .9), None, loc=(i * .42, 1.0, .001), scale=(.006, 2.6, .0015), size=2)
        bk = K.pbr("tbk", back[0], .9, col2=back[1], cscale=.7)
        n = 60
        v = []
        for i in range(n + 1):
            a = PI * i / n
            v += [(-4.6 * math.cos(a), .9 + 2.9 * math.sin(a), 0), (-4.6 * math.cos(a), .9 + 2.9 * math.sin(a), 5.6)]
        K.mesh("bk", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], bk)
        r = random.Random(seed)
        gd, th = K.pbr("tgd", (1, .62, .14), .22, 1., emit=(1, .50, .10), es=.35), K.pbr("tth", (.75, .72, .65), .7)
        self.ST = []
        pr = [star5(.12, .05), star5(.075, .032)]
        for i in range(34):
            x, y, z = r.uniform(-3.4, 3.4), r.uniform(1.6, 3.2), r.uniform(1.0, 3.6)
            A = K.empty("sa", (x, y, 5.4))
            K.mesh("ss", *pr[i % 2], gd, A, smooth=False, loc=(0, 0, z - 5.4))
            K.tube("sh", [(0, 0, 0), (0, 0, z - 5.3)], .004, th, A)
            self.ST.append((A, r.uniform(0, 6)))
        cu = K.pbr("tcu", (.55, .01, .04), .75, sss=.1, bump=.2, bscale=60)
        self.CU = []
        for q in (-1, 1):
            E = K.empty("cu", (q * 3.2, -.75, 0))
            m = 90
            v = []
            for j in range(13):
                z = 4.6 * j / 12
                for i in range(m + 1):
                    x = -1.65 + 3.3 * i / m
                    v.append((x, .16 * math.sin(i * .72) * (1 - .25 * j / 12) + .03 * math.sin(i * 1.9 + j), z))
            K.mesh("cm", v, [(j * (m + 1) + i, j * (m + 1) + i + 1, (j + 1) * (m + 1) + i + 1, (j + 1) * (m + 1) + i) for j in range(12) for i in range(m)], cu, E)
            self.CU.append((E, q))
        lb = K.pbr("tlb", (1, .85, .55), .3, emit=(1, .60, .20), es=5.)
        for i in range(-6, 7):
            K.prim("uv_sphere", "fb", lb, None, loc=(i * .52, -1.42, .06), scale=(.055,) * 3, segments=20, ring_count=14)
            o = K.prim("uv_sphere", "fs", K.pbr("tfs", (.95, .60, .14), .25, 1.), None, loc=(i * .52, -1.50, .05), scale=(.12, .05, .11), segments=28, ring_count=18)
        self.key = K.light("SPOT", (-1.8, -5.2, 5.4), 900, (1, .90, .72), .5, (0, 0, 1.0), angle=42)
        K.light("AREA", (0, -2.0, .15), 90, (1, .62, .28), 2.2, (0, .6, 1.4))
        K.light("AREA", (2.8, 1.0, 4.4), 260, (.45, .40, 1), 1.6, (0, .4, 1.0))
        K.light("AREA", (-3, 2.4, 3.6), 160, (1, .35, .6), 1.4, (0, .4, 1.0))

    def move(self, t, k=1.):
        """k = curtain, 0 closed, 1 open."""
        for A, p in self.ST:
            A.rotation_euler = (0, .035 * math.sin(t * 1.2 + p), t * .5 + p)
        for E, q in self.CU:
            E.location.x = q * lerp(1.55, 3.75, k)
            E.scale.x = lerp(1., .55, k)


def costume(b, foam=(.44, .33, .30), s=1.):
    """A foam rock with a hole for the face. Straps included."""
    m = K.pbr("cst", foam, .95, bump=1., bscale=9, col2=tuple(x * .55 for x in foam), cscale=2.4)
    R = K.empty("cos", (0, .20, 1.02), b)
    o = K.prim("ico_sphere", "c0", m, R, subdivisions=6, radius=1.)
    for w in o.data.vertices:
        d = w.co.normalized()
        n = K.fbm(d.x * 1.5 + 4, d.y * 1.5, d.z * 1.5, 5)
        c = K.fbm(d.x * 3, d.y * 3, d.z * 3, 2)
        w.co = Vector((d.x * .84, d.y * .74, d.z * .82)) * (1 + .22 * n + .06 * c)
    K.keep(o, lambda c: not (c.y < .1 and (c.x / .40) ** 2 + ((c.z - .30) / .36) ** 2 < 1) and c.z > -.70)
    rim = [(.41 * math.cos(a), -.62 + .10 * abs(math.sin(a)) + .10 * abs(math.cos(a)) ** 2, .30 + .37 * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)]
    K.tube("c1", rim, .045, K.pbr("csr", tuple(x * 1.25 for x in foam), .95, bump=1., bscale=14), R)
    r = random.Random(5)
    dk = K.pbr("csk", tuple(x * .40 for x in foam), .95)
    for i in range(16):                                                               # craters: rings of felt
        a, z = r.uniform(.6, 2 * PI - .6) - PI / 2, r.uniform(-.55, .85)
        q = math.sqrt(max(0, 1 - z * z))
        d = Vector((q * math.cos(a), q * math.sin(a), z))
        if d.y < -.3 and abs(d.x) < .6:
            continue
        T_ = K.prim("torus", "c2", dk, R, major_radius=r.uniform(.07, .15), minor_radius=.022, major_segments=30)
        T_.location = Vector((d.x * .86, d.y * .76, d.z * .84))
        T_.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    return R


def rope(a, b, name="rp", r=.012):
    return K.tube(name, [a, tuple((Vector(a) + Vector(b)) / 2), b], r, K.pbr("rpm", (.80, .62, .36), .9))


def s_curtain(S, T):
    """Three knocks and the curtains go."""
    H = Theatre(1)
    z = Q.ziad((0, -.95, 0), 0)
    E = K.empty("ea", (.95, 1.6, 1.75))
    G = globe(E, .55)
    J = K.prim("uv_sphere", "ju", K.pbr("tju", (.90, .52, .24), .5, coat=.4, col2=(.95, .80, .58), cscale=1.4, bump=.1, bscale=8), None, loc=(-1.7, 2.0, 2.3), scale=(.70,) * 3, segments=60, ring_count=40)
    M = K.empty("mp")
    pn = K.pbr("bwt", (.03, .03, .04), .4, coat=.6)
    K.prim("cube", "cl0", pn, M, loc=(0, 0, 0), scale=(.20, .012, .13), bevel=.008, size=2)
    A = K.empty("cl", (-.20, 0, .14), M)
    for i in range(6):
        K.prim("cube", "cl1", K.pbr("cw", (.95, .94, .9), .5) if i % 2 else pn, A, loc=(.033 + .067 * i, 0, .022), scale=(.0335, .013, .022), size=2)
    c = T.we(0) + .02

    def anim(t, lt, u):
        H.move(t, ease(seg(lt, .7, 1.7)))
        G.rotation_euler.z = lt * .5
        J.rotation_euler.z = lt * .3
        hands(z, ((.14, -.36, 1.05, .0, .7), (-.42, -.28, 1.30, .3, .5)), ((.14, -.36, 1.05, .0, .7), (-.60, -.18, 1.50, .6, .2)), ease(seg(lt, .7, 1.2)))
        M.location, M.rotation_euler = (.09, -1.44, 1.06), (0, .06, .06)
        A.rotation_euler.y = -.45 * (1 - ease(seg(lt, c - .10, c)))
        K.face(z, brows=.4, lids=0, jaw=T.amp(t, "Z"), yaw=.05 * math.sin(lt), pitch=0, blink=lt - .6)
        cam((lerp(1.0, -.2, ease(u)), lerp(-5.4, -4.6, ease(u)), lerp(1.2, 1.6, u)), (0, 0, lerp(1.5, 1.45, u)), 27, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_part(S, T):
    """The audition. He already bows."""
    H = Theatre(2)
    b = Q.burghi(False)
    L = K.light("SPOT", (.3, -3, 5), 700, (1, .92, .8), .1, (0, 0, .8), angle=20)

    def anim(t, lt, u):
        H.move(t)
        place(b, -.1, 0, .10 * abs(math.sin(lt * 6)), .25 * math.sin(lt * 2.4))
        C.act(t, T.amp(t, "B"), look=(.1, .1), wide=.4, brow=1, tilt=.08 * math.sin(lt * 5), arms=(.9 + .4 * math.sin(lt * 6), .9 - .4 * math.sin(lt * 6)), blink=lt - .7)
        cam((lerp(-1.3, .4, ease(u)), lerp(-2.6, -2.9, u), lerp(.8, 1.3, u)), (0, 0, 1.08), 28, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_drop(S, T):
    """It comes from above, on a rope. Whump."""
    H = Theatre(3)
    b = Q.burghi(False)
    R = costume(b)
    R.parent = None
    z = Q.ziad((1.25, .15, 0), -.35)
    rp = rope((0, 0, 0), (0, 0, 5))
    k1 = T.w(2, 1) - T.w(2) + .30
    du = K.pbr("dst", (.62, .50, .42), .95)
    r = random.Random(2)
    D = [(K.prim("ico_sphere", "du", du, None, subdivisions=3, radius=1.), r.uniform(0, 6.28), r.uniform(.6, 1.3)) for _ in range(26)]

    def anim(t, lt, u):
        H.move(t)
        a = max(0, lt - k1)
        k = min(1, lt / k1)
        h = lerp(3.4, 0, k ** 2.2)
        sq = -.18 * math.exp(-7 * a) * math.cos(20 * a) * (a > 0)
        R.location = (-.15, .20, 1.02 + h)
        R.scale = (1 - .5 * sq, 1 - .5 * sq, 1 + sq)
        rp.location = (-.15, .2, 1.8 + h)
        place(b, -.15, 0, .3 * sq, 0)
        C.act(t, 0, look=(.1, lerp(.9, .1, seg(a, 0, .1))), wide=.8, brow=lerp(.8, 1, k) if a == 0 else -.2, arms=(.5, .5), blink=a - .1 if a > 0 else 9)
        hands(z, HANG, ((.30, -.34, 1.10, .2, .5), (-.44, -.30, 1.25, .5, .3)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.2, lids=-.2, jaw=T.amp(t, "Z"), yaw=-.35, pitch=0, blink=lt - .8)
        for o, q, s in D:
            e = 1 - math.exp(-4 * a)
            o.location = (-.15 + 1.2 * s * e * math.cos(q), .1 + 1.0 * s * e * math.sin(q), .08 + .16 * s * e)
            o.scale = (.13 * s * e * (1 - seg(a, .3, .9)) + 1e-4,) * 3
        cam((lerp(-.8, .5, ease(u)), lerp(-3.6, -3.2, u), lerp(1.0, 1.3, u)), (.40, 0, lerp(1.45, 1.20, k) + .2 * sq), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_hero(S, T):
    """The hero, in a hole, in a rock."""
    H = Theatre(4)
    b = Q.burghi(False)
    R = costume(b)
    cp = K.pbr("cap", (.85, .04, .06), .5, sss=.1)

    def anim(t, lt, u):
        H.move(t)
        w = math.sin(lt * 7)
        place(b, 0, 0, .04 * abs(w), .10 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=.3, brow=-.8, yaw=.12 * math.sin(lt * 4), arms=(.4, .4), blink=lt - .8)
        R.rotation_euler = (.0, .05 * w, 0)
        cam((lerp(.9, -.2, ease(u)), lerp(-2.3, -2.0, u), lerp(1.1, 1.35, u)), (0, 0, 1.20), 30, roll=lerp(-.10, .06, u))
        return {}
    return anim


def mountain(s=1., seed=3):
    """Mount Everest: rock below, snow on top."""
    E = K.empty("mtn")
    n = 150
    v, c = [], []
    for j in range(n + 1):
        for i in range(n + 1):
            x, y = -1.6 + 3.2 * i / n, -1.3 + 2.6 * j / n
            d = math.hypot(x * .82, y)
            h = 2.05 * max(0, 1 - d / 1.35) ** 1.15
            h *= .72 + .60 * K.ridge(x * .9 + seed, y * .9, 1, 5)
            v.append((x, y, h))
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
    f = [q for q in f if max(v[k][2] for k in q) > .01]
    o = K.mesh("ev", v, f, K.pbr("evr", (.16, .15, .22), .85, bump=.8, bscale=16, col2=(.30, .24, .26), cscale=3), E, smooth=False)
    o.data.materials.append(K.pbr("evs", (.93, .96, 1.), .5, bump=.3, bscale=20, sss=.2))
    top = max(p[2] for p in v)
    for p in o.data.polygons:
        z = sum(v[k][2] for k in p.vertices) / 4
        p.material_index = 1 if z > .62 + .45 * K.fbm(p.center.x * 2, p.center.y * 2, 3, 4) and p.normal.z > .30 else 0
    E.scale = (s,) * 3
    return E, top * s


def s_everest(S, T):
    """The rock and the mountain are weighed, side by side."""
    H = Theatre(5)
    E, top = mountain(.95)
    E.location = (-1.25, 1.1, 0)
    b = Q.burghi(False)
    R = costume(b)
    b.scale = (1.12,) * 3
    fl = K.empty("flg")
    K.prim("cylinder", "f0", K.pbr("fgp", (.9, .9, .92), .2, 1.), fl, loc=(0, 0, .12), radius=.008, depth=.26, vertices=12)
    K.mesh("f1", [(0, 0, .24), (.16, 0, .20), (0, 0, .14)], [(0, 1, 2)], K.pbr("fgr", (.95, .10, .08), .6), fl, smooth=False)
    v = [w.co for o in E.children for w in o.data.vertices]
    p = max(v, key=lambda q: q.z)
    fl.location = E.location + p * .95 - Vector((0, 0, .02))
    ln = K.pbr("hln", (1, .75, .2), .4, emit=(1, .50, .08), es=3.)
    LN = K.prim("cylinder", "ln", ln, None, loc=(-.2, .75, top + .0), rot=(0, PI / 2, 0), radius=.010, depth=1, vertices=10)

    def anim(t, lt, u):
        H.move(t)
        k = ease(seg(lt, .1, .9))
        hh = (1.02 + .84) * 1.12                                                      # top of the costume
        place(b, 1.05, .55, lerp(-.0, top - hh, 0) + .03 * math.sin(lt * 3), -.12)
        C.act(t, 0, look=(-.8, .4), wide=.5 * k, brow=lerp(-.3, 1, k), yaw=.10, blink=lt - 1.0)
        q = ease(seg(lt, .9, 1.4))
        LN.scale.z = 3.6 * q + 1e-3
        LN.location = (lerp(-1.6, .05, q), .35, top + .01)
        fl.rotation_euler.z = .3 * math.sin(lt * 4)
        cam((lerp(-1.2, .5, ease(u)), lerp(-4.4, -4.0, u), lerp(.8, 1.5, u)), (-.05, .3, 1.15), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_like(S, T):
    """A rock with an ego."""
    H = Theatre(6)
    b = Q.burghi(False)
    R = costume(b)
    L = [K.light("SPOT", (q * 2.6, -3, 4.6), 460, c, .1, (0, 0, 1.1), angle=18) for q, c in ((-1, (1, .4, .6)), (1, (.4, .7, 1)))]
    r = random.Random(4)
    pt = [K.pbr("rs%d" % i, c, .6, sss=.2) for i, c in enumerate(((.90, .05, .15), (1, .45, .55)))]
    v, f = Q.leaf("rp", L=.10, W=.05, n=6, bend=.5, fold=.1)
    PT = [(K.mesh("rp", v, f, pt[i % 2]), r.uniform(-1.6, 1.6), r.uniform(-1.0, .9), r.uniform(0, 1), r.uniform(-3, 3)) for i in range(46)]

    def anim(t, lt, u):
        H.move(t)
        place(b, 0, 0, 0, lerp(-.55, .15, ease(seg(lt, 0, .8))))
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=-.05, brow=.6, yaw=-.1, tilt=.12, nod=.05, blink=lt - .9)
        for o, x, y, a, s in PT:
            p = (lt * .45 + a) % 1
            o.location = (x + .2 * math.sin(lt * 2 + s), y, 3.0 - 3.0 * p + .02)
            o.rotation_euler = (lt * s, lt * 2 + s, s)
        cam((lerp(-1.0, .15, ease(u)), lerp(-2.9, -2.4, u), lerp(.55, 1.05, u)), (0, 0, 1.12), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


def night(k=1.):
    """From here on the theatre is forgotten: real space."""
    K.world((.004, .005, .018), 1.)
    r = random.Random(3)
    ms = [K.pbr("nt%d" % i, c, .5, emit=c, es=e) for i, (c, e) in enumerate((((1, .95, .85), 6.), ((.7, .8, 1), 5.), ((1, .75, .5), 4.)))]
    pr = [K.prim("ico_sphere", "n%d" % i, m, None, subdivisions=1, radius=1.) for i, m in enumerate(ms)]
    for o in pr:
        o.hide_render = True
    for i in range(900):
        d = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized()
        o = bpy.data.objects.new("ns", pr[i % 3].data)
        bpy.context.scene.collection.objects.link(o)
        o.location = d * 150
        o.scale = (r.uniform(.05, .22) ** 1.0,) * 3


def flying(foam=(.40, .30, .27)):
    """Burghi inside the rock, laid down as a flyer: moves towards -y, face first."""
    b = Q.burghi(False)
    R = costume(b, foam)
    return b, R


def jupiter(r=4.):
    m = bpy.data.materials.new("jup")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    tc, sp, ns, ad, rp = N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeTexNoise"), N("ShaderNodeMath"), N("ShaderNodeValToRGB")
    mp = N("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.4, 1.4, 5.)
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value, ns.inputs["Distortion"].default_value = 1.3, 9., 1.2
    ad.operation, ad.inputs[1].default_value = "MULTIPLY_ADD", .24
    e = rp.color_ramp.elements
    cols = [(.0, (.42, .28, .20)), (.14, (.70, .52, .38)), (.24, (.38, .16, .08)), (.33, (.88, .76, .60)), (.43, (.50, .20, .09)), (.52, (.94, .86, .72)), (.62, (.62, .28, .12)), (.70, (.86, .70, .52)), (.82, (.46, .24, .14)), (1., (.52, .38, .30))]
    e[0].position, e[0].color = cols[0][0], (*cols[0][1], 1)
    e[1].position, e[1].color = 1., (*cols[-1][1], 1)
    for p, c in cols[1:-1]:
        e.new(p).color = (*c, 1)
    L(tc.outputs["Object"], mp.inputs[0])
    L(mp.outputs[0], ns.inputs["Vector"])
    L(tc.outputs["Object"], sp.inputs[0])
    hf = N("ShaderNodeMath")
    hf.operation, hf.inputs[1].default_value, hf.inputs[2].default_value = "MULTIPLY_ADD", .5, .40
    L(sp.outputs[2], hf.inputs[0])
    L(ns.outputs[0], ad.inputs[0])
    L(hf.outputs[0], ad.inputs[2])
    L(ad.outputs[0], rp.inputs[0])
    b = nt.nodes["Principled BSDF"].inputs
    L(rp.outputs[0], b["Base Color"])
    b["Roughness"].default_value = .75
    o = K.prim("uv_sphere", "jup", m, None, scale=(r,) * 3, segments=120, ring_count=80)
    sm = K.pbr("jsp", (.62, .13, .05), .7, col2=(.82, .32, .16), cscale=3)
    s = K.prim("uv_sphere", "gsp", sm, o, scale=(.24, .05, .11), segments=50, ring_count=30)   # the great red spot
    a = -1.25
    d = Vector((math.cos(a) * .93, math.sin(a) * .93, -.34)).normalized()
    s.location = d * .965
    s.rotation_euler = (-.33, 0, a + PI / 2)
    return o


def s_jupiter(S, T):
    """Out of the dark behind the giant comes one small traveller."""
    night()
    J = jupiter(4.2)
    J.location = (-2.6, 9.0, 1.2)
    b, R = flying()
    MO = [K.prim("ico_sphere", "mo", K.pbr("mo%d" % i, c, .8, bump=.6, bscale=6), None, subdivisions=5, radius=s) for i, (c, s) in enumerate((((.85, .66, .20), .26), ((.75, .72, .66), .20)))]
    K.light("SUN", (0, 0, 0), 4.2, (1, .92, .80), .01, (-.75, .55, -.20))
    K.light("AREA", (2, -3, 2), 70, (.5, .55, 1), 2., (0, 1, 1))
    K.light("AREA", (-3, 3, 1), 110, (1, .60, .30), 2., (0, 1, 1))

    def anim(t, lt, u):
        J.rotation_euler = (.05, .05, -.2 + lt * .10)
        k = 1 - (1 - u) ** 1.8
        b.location = (lerp(3.0, .25, k), lerp(10.5, .2, k), lerp(1.3, .25, k) + .05 * math.sin(lt * 2))
        b.rotation_euler = (.12, .20 * math.sin(lt * 1.1), lerp(-1.3, .10, ease(u)))
        C.act(t, 0, look=(lerp(.7, 0, u), .2), wide=.3, brow=.7, blink=lt - 1.4)
        for i, o in enumerate(MO):
            a = lt * .25 + 2.2 * i
            o.location = J.location + Vector((5.4 * math.cos(a) + 1, -5.0, 1.5 * math.sin(a) + .5))
        cam((lerp(-1.5, .3, ease(u)), lerp(-3.4, -2.9, u), lerp(.6, 1.3, u)), (lerp(-.6, .1, u), 2, lerp(1.6, 1.25, u)), 24, roll=lerp(-.14, .06, u))
        return {}
    return anim


def earth(r=1.):
    """A living blue Earth: old lands, cloud swirls, a thin shine of air."""
    G = globe(None, r)
    cm = bpy.data.materials.new("cld")
    cm.use_nodes = True
    nt = cm.node_tree
    N, L = nt.nodes.new, nt.links.new
    tc, ns, rp, mp = N("ShaderNodeTexCoord"), N("ShaderNodeTexNoise"), N("ShaderNodeValToRGB"), N("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.5, 1.5, 2.6)
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value, ns.inputs["Distortion"].default_value = 1.4, 10., 1.6
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = .50, .68
    L(tc.outputs["Object"], mp.inputs[0])
    L(mp.outputs[0], ns.inputs["Vector"])
    L(ns.outputs[0], rp.inputs[0])
    p = nt.nodes["Principled BSDF"].inputs
    p["Base Color"].default_value, p["Roughness"].default_value = (.95, .97, 1, 1), .9
    L(rp.outputs[0], p["Alpha"])
    K.prim("uv_sphere", "cl", cm, G, scale=(r * 1.085,) * 3, segments=110, ring_count=70)
    am = bpy.data.materials.new("atm")
    am.use_nodes = True
    nt = am.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    out, mx, tr, em, lw, pw = N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission"), N("ShaderNodeLayerWeight"), N("ShaderNodeMath")
    em.inputs[0].default_value, em.inputs[1].default_value = (.12, .45, 1, 1), 1.3
    lw.inputs[0].default_value = .35
    pw.operation, pw.inputs[1].default_value = "POWER", 2.4
    iv = N("ShaderNodeMath")
    iv.operation, iv.inputs[1].default_value = "MULTIPLY", .75
    L(lw.outputs[1], pw.inputs[0])
    L(pw.outputs[0], iv.inputs[0])
    L(iv.outputs[0], mx.inputs[0])
    L(tr.outputs[0], mx.inputs[1])
    L(em.outputs[0], mx.inputs[2])
    L(mx.outputs[0], out.inputs[0])
    o = K.prim("uv_sphere", "at", am, G, scale=(r * 1.12,) * 3, segments=90, ring_count=60)
    o.visible_shadow = False
    return G


def s_visit(S, T):
    """Love at first sight."""
    night()
    G = earth(2.0)
    G.location = (1.9, 6.5, 1.7)
    b, R = flying()
    K.light("SUN", (0, 0, 0), 4.0, (1, .94, .84), .01, (.55, .60, -.35))
    K.light("AREA", (2.2, 1.6, 1.8), 150, (.35, .6, 1), 1.6, (0, 0, 1.2))

    def anim(t, lt, u):
        G.rotation_euler = (.35, 0, lt * .12)
        k = ease(seg(lt, .15, .75))
        b.location = (lerp(-1.0, -.55, u), lerp(0, .35, u), .10 * math.sin(lt * 2.4))
        b.rotation_euler = (0, .10 * math.sin(lt * 1.7), lerp(-.35, .50, k) - .35 * seg(u, .7, .9))
        C.act(t, T.amp(t, "B"), look=(lerp(0, .6, k), .2), wide=.4, brow=1, tilt=.06 * math.sin(lt * 3), blink=lt - 1.0)
        G.scale = (lerp(.85, 1.12, u),) * 3
        cam((lerp(-2.0, -.6, ease(u)), lerp(-3.0, -3.6, u), lerp(.9, 1.5, u)), (.25, 1, 1.28), 26, roll=lerp(.13, -.07, u))
        return {}
    return anim


def s_fast(S, T):
    """Twelve kilometres, every tick of the clock."""
    night()
    b, R = flying()
    r = random.Random(7)
    sm = [K.pbr("sk%d" % i, c, .5, emit=c, es=e) for i, (c, e) in enumerate((((.55, .75, 1), 2.5), ((1, .92, .8), 3.), ((1, .5, .2), 2.2)))]
    SK = [(K.prim("cylinder", "sk", sm[i % 3], None, radius=r.uniform(.006, .016), depth=r.uniform(1.6, 4.), vertices=8), r.uniform(0, 6.28), r.uniform(1.25, 3.4), r.uniform(0, 1), r.uniform(.8, 1.4)) for i in range(110)]
    fm = [K.pbr("fm%d" % i, (1, .4, .1), .5, emit=c, es=e) for i, (c, e) in enumerate((((1, .06, .01), .9), ((1, .22, .02), 1.5)))]
    K.light("AREA", (-2.4, -2.6, 2.4), 200, (1, .85, .65), 1.2, (0, 0, 1.2))
    K.light("AREA", (2.6, .4, 1.6), 200, (.35, .55, 1), 1.4, (0, 0, 1.2))
    H = bpy.data.objects["b_head"]
    ant = [o for o in H.children]
    sc = [K.prim("ico_sphere", "sp", fm[1], None, subdivisions=1, radius=.018) for _ in range(30)]

    def anim(t, lt, u):
        sh = lambda k: .018 * math.sin(lt * 61 * k + k)
        b.location = (sh(1.), 0, sh(1.3))
        b.rotation_euler = (.10 + sh(.9), .10 * math.sin(lt * 2.2), .15 * math.sin(lt * 1.3))
        C.act(t, 0, look=(.05 * math.sin(lt * 40), 0), wide=1., brow=1., blink=9)
        R.scale = (1 + sh(1.1), 1.0, 1 - sh(1.2))
        for o, a, d, p, v in SK:
            y = 14 - 24 * ((lt * 2.1 * v + p) % 1)
            o.location, o.rotation_euler = (d * math.cos(a) * 1.4, -y, 1.1 + d * math.sin(a)), (PI / 2, 0, 0)
        for i, o in enumerate(sc):
            q = (lt * 2.6 + i / 30) % 1
            a = i * 2.4
            o.location = (.9 * math.cos(a) * (1 + .25 * q), .1 + 2.8 * q, 1.02 + .85 * math.sin(a) * (1 + .25 * q))
            o.scale = (1.2 * (1 - q) + 1e-3,) * 3
        cam((lerp(-1.25, .75, ease(u)) + sh(.7), lerp(-2.8, -2.3, u), lerp(.7, 1.35, u) + sh(.8)), (0, 0, 1.12), 23, roll=lerp(-.26, .16, ease(u)))
        return {}
    return anim


def s_brakes(S, T):
    """He looks for a pedal. Inside a rock there are no pedals."""
    night()
    b, R = flying()
    G = earth(6.)
    G.location = (2.5, 14, -3.5)
    K.light("SUN", (0, 0, 0), 3.6, (1, .92, .80), .01, (.45, .75, -.35))
    K.light("AREA", (-1.6, -2.2, 1.4), 70, (.6, .75, 1), 1., (0, 0, 1.1))
    r = random.Random(7)
    st = K.pbr("sk0", (.7, .85, 1), .5, emit=(.6, .8, 1), es=2.2)
    SK = [(K.prim("cylinder", "sk", st, None, radius=.007, depth=r.uniform(.8, 2.), vertices=8), r.uniform(-4, 4), r.uniform(-1.5, 4), r.uniform(0, 1)) for i in range(40)]

    def anim(t, lt, u):
        s = .012 * math.sin(lt * 55)
        b.location, b.rotation_euler = (s, 0, -s), (.05, .14 * math.sin(lt * 3), .1)
        q = math.sin(lt * 5.5)
        C.act(t, T.amp(t, "B"), look=(.9 * (1 if q > 0 else -1) * min(1, abs(q) * 3), -.6), wide=.5, brow=.8, nod=.16, yaw=.25 * q, blink=9)
        G.rotation_euler.z = lt * .05
        for o, x, z, p in SK:
            o.location, o.rotation_euler = (x, 6 - 14 * ((lt * 1.7 + p) % 1) * -1 - 6, z), (PI / 2, 0, 0)
        cam((lerp(.7, -.4, ease(u)), lerp(-1.75, -2.0, u), lerp(1.7, 1.35, u)), (0, 0, 1.22), 29, roll=lerp(.16, -.10, u))
        return {}
    return anim


def s_none(S, T):
    """The director's chair. The judge has a front seat, and paper glasses."""
    H = Theatre(8)
    z = Q.ziad((.30, -.1, .30), .10)
    cl = K.pbr("dcl", (.02, .05, .20), .8, bump=.3, bscale=50)
    D = K.empty("dch", (.30, .02, 0))
    wd = wood("dcw", (.62, .34, .14), (.42, .20, .08))
    for q in (-1, 1):
        K.tube("d0", [(q * .36, -.25, 0), (-q * .36, -.25, .62)], .022, wd, D)
        K.tube("d1", [(q * .36, .25, 0), (-q * .36, .25, .62)], .022, wd, D)
        K.tube("d2", [(q * .38, .27, .60), (q * .38, .32, 1.35)], .022, wd, D)
        K.prim("cube", "d3", wd, D, loc=(q * .38, 0, .92), scale=(.035, .30, .016), bevel=.01, size=2)
    K.prim("cube", "d4", cl, D, loc=(0, .32, 1.15), scale=(.38, .012, .16), bevel=.01, size=2)
    J = Q.Rex()
    J.R.location, J.R.scale = (-1.55, 1.5, 2.15), (.70,) * 3
    J.R.rotation_euler.z = .25
    bx = K.pbr("pbx", (.92, .10, .08), .6)

    def anim(t, lt, u):
        H.move(t)
        hands(z, HANG, ((.44, -.30, 1.22, .5, .1), (-.44, -.30, 1.22, .5, .1)), ease(seg(lt, .1, .35)))
        K.face(z, brows=.2, lids=-.25, jaw=T.amp(t, "Z"), yaw=.16 * math.sin(lt * 7) * (lt < 1.2), pitch=.02, blink=lt - .9)
        J.pose(t, look=(.5, 0), lids=.05, wide=.3, jaw=.15, yaw=.05, arms=(.6, .6), blink=lt - .7)
        cam((lerp(1.2, .3, ease(u)), lerp(-2.7, -3.0, u), lerp(1.4, 1.8, u)), (-.25, .2, 1.78), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_quit(S, T):
    """The blue planet is no longer small."""
    night()
    G = earth(9.)
    b, R = flying()
    K.light("SUN", (0, 0, 0), 3.8, (1, .93, .82), .01, (.60, .35, -.55))
    K.light("AREA", (-2, -3, 3), 150, (1, .7, .45), 1.2, (0, 0, 1))
    fr = [K.pbr("fr%d" % i, (1, .4, .1), .5, emit=c, es=e, alpha=1.) for i, (c, e) in enumerate((((1, .035, .002), .8), ((1, .12, .008), 1.3)))]
    r = random.Random(3)
    FL = [(K.prim("ico_sphere", "fl", fr[i % 2], None, subdivisions=3, radius=1.), r.uniform(0, 6.28), r.uniform(.5, .95), r.uniform(0, 1), r.uniform(.7, 1.3)) for i in range(60)]

    def anim(t, lt, u):
        k = u ** 1.6
        G.location = (.6, lerp(19, 11.6, k), lerp(-5.5, -1.5, k))
        G.rotation_euler = (.3, 0, lt * .04)
        b.location = (lerp(-.8, .35, u), lerp(.0, 1.6, k), .06 * math.sin(lt * 9))
        b.rotation_euler = (-.15, .45 * math.sin(lt * 2.6), .25)
        C.act(t, 1.1 * T.amp(t, "B"), look=(-.2, .1), wide=1., brow=1., arms=(2.4, 2.4), blink=9)
        for o, a, d, p, s in FL:
            q = (lt * 2.2 + p) % 1
            h = seg(u, .10, .6)
            c = b.location + Vector((0, 0, 1.0))
            o.location = c + Vector((d * math.cos(a) * (1 - .35 * q), .75 - 2.6 * q, d * math.sin(a) * (1 - .35 * q)))
            o.scale = (.15 * s * (1 - q) * h + 1e-4, .30 * s * (1 - q) * h + 1e-4, .15 * s * (1 - q) * h + 1e-4)
        cam((lerp(-1.7, .2, ease(u)), lerp(-3.2, -3.8, u), lerp(1.8, 2.2, u)), (0, 2, lerp(1.0, 1.0, u)), 24, roll=lerp(.22, -.14, u))
        return {}
    return anim
