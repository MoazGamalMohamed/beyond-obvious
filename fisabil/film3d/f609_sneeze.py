"""FILM 6, scene 9: the Sun has ropes on its face. They twist, they twist, they snap. The Sun sneezes, and we stand in front of its nose.

Lines: 0 B and why does the Sun throw things at us? what did we do to it?! | 1 Z nothing. the Sun hates nobody | 2 Z on its face there are ropes. ropes, of magnetism | 3 B like my hair before I comb it! | 4 Z you have no hair. they twist... and twist... and snap!   (snap) |
5 B the Sun sneezed! | 6 Z a sneeze, with the energy of billions of bombs! | 7 B bless you, Sun! | 8 Z and we were... in front of its nose | 9 B a tissue! we need the biggest tissue in the universe!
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
    from f601_key import sparks
    from f606_chase import globe
    from f608_race import lights, space, sun
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_snap",)
SOURCES = [(2, 2, "NASA"), (4, 4, "NASA"), (6, 6, "History.com")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_why)), dict(t0=w(1) - .3, f=live(s_kind)), dict(t0=w(2) - .3, f=live(s_ropes)), dict(t0=w(3) - .3, f=live(s_hair)), dict(t0=w(4) - .3, f=live(s_twist)), dict(t0=T.we(4) - .25, f=live(s_snap)),
            dict(t0=w(5) - .3, f=live(s_sneezed)), dict(t0=w(6) - .3, f=live(s_bombs)), dict(t0=w(7) - .3, f=live(s_bless)), dict(t0=w(8) - .3, f=live(s_nose)), dict(t0=w(9) - .3, f=live(s_tissue))]


class Rope:
    """Bundle of k strands twisted round each other along a path. f(P, turns, r): P(q) -> point."""

    def __init__(self, k=3, n=90, col=(1, .30, .04), es=1.8, rad=.05, par=None, seed=0):
        self.k, self.n, self.rad = k, n, rad
        g = max(.36, col[1])
        cs = ((1, g, .015), (1, min(.72, g * 1.9), .06), (.95, g * .72, .004))                       # gold, amber, ember: never pink
        es *= .45
        self.O = [K.mesh("ro", [(0, 0, 0)] * (n * 8), [(j * 8 + q, j * 8 + (q + 1) % 8, (j + 1) * 8 + (q + 1) % 8, (j + 1) * 8 + q) for j in range(n - 1) for q in range(8)], K.pbr("rop%d%d" % (seed, i % 3), cs[i % 3], .5, coat=.3, emit=cs[i % 3], es=es * (.6 + .3 * (i % 3))), par) for i in range(k)]

    def lay(self, P, turns=2., r=.06, q0=0., q1=1.):
        n = self.n
        pts = [Vector(P(lerp(q0, q1, j / (n - 1)))) for j in range(n)]
        fr = []
        e1 = Vector((0, 1, 0))
        for j in range(n):
            d = (pts[min(n - 1, j + 1)] - pts[max(0, j - 1)]).normalized()
            a = (e1 - d * e1.dot(d)).normalized()
            fr.append((a, d.cross(a)))
        for i, o in enumerate(self.O):
            co = []
            for j in range(n):
                q = lerp(q0, q1, j / (n - 1))
                b = 2 * PI * (turns * q + i / self.k)
                a_, b_ = fr[j]
                c = pts[j] + (a_ * math.cos(b) + b_ * math.sin(b)) * r
                for s in range(8):
                    g = PI / 4 * s
                    co += tuple(c + (a_ * math.cos(g) + b_ * math.sin(g)) * self.rad)
            o.data.vertices.foreach_set("co", co)
            o.data.update()


def s_why(S, T):
    """A robot with a sauce pan on his head and a shield, shaking his claw at the Sun."""
    A = W.night(1.2, W.RED, (0, 0, 1.3), seed=91.)
    W.desert(91, flat=14)
    W.cactus((2.6, 4.0, 0), 1.1, 2, (.55, .10, .06))
    b = W.burghi()
    from f602_breakfast import pan
    P = pan(bpy.data.objects["b_head"])
    P.location, P.rotation_euler, P.scale = (0, 0, .60), (PI, 0, .7), (1.5,) * 3
    SH = K.empty("sh")
    wd, st = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8), K.pbr("rls", (.55, .56, .60), .25, 1.)
    V.lathe("s", [(0, 0), (.30, .02), (.36, .06), (.37, .05), (.30, 0), (0, -.02)], st, SH, n=60).rotation_euler.x = PI / 2
    K.prim("uv_sphere", "s", K.pbr("gol", (1, .66, .22), .22, 1.), SH, loc=(0, -.05, 0), scale=(.07, .05, .07))
    r = random.Random(4)
    HT = [(K.prim("ico_sphere", "ht", K.pbr("htm", (1, .3, .05), .6, emit=(1, .25, .03), es=2.5), None, subdivisions=3, radius=.045), r.uniform(-1.6, 1.6), r.random()) for _ in range(12)]

    def anim(t, lt, u):
        A.move(t)
        s = math.sin(lt * 11)
        place(b, .02 * s, 0, .03 * abs(s), .12)
        C.act(t, T.amp(t, "B"), look=(.1, 1), wide=.8, brow=-1, nod=-.22, tilt=.05 * s, arms=(1.25, 2.4 + .3 * s), shake=.2, blink=lt - 1.6)
        bpy.context.view_layer.update()
        h = min((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda v: v.z)
        SH.location, SH.rotation_euler = h + Vector((0, -.12, .05)), (-.25, 0, .1)
        for o, x, p in HT:                                                              # hot crumbs bounce off the pan
            q = (lt * .9 + p) % 1
            o.location = (x * (1 if abs(x) > .5 else (q > .5) * 2 + .2), -.1, 3.4 - 3.4 * q if abs(x) > .5 else (3.2 - 2.6 * q if q < .5 else 1.9 + .8 * math.sin(PI * (q - .5) * 2)))
        cam((lerp(-1.4, .4, ease(u)), lerp(-2.6, -3.3, u), lerp(.55, 1.0, u)), (0, 0, lerp(1.35, 1.38, u)), 27, roll=lerp(-.12, .07, u))
        return {}
    return anim


def smile(E, r, w=.24, z=-.20, y=-.93, bend=.06):
    o = K.tube("mo", [(-w * r, .02 * r, bend * r), (-w * .5 * r, -.02 * r, -bend * .5 * r), (0, -.035 * r, -bend * r), (w * .5 * r, -.02 * r, -bend * .5 * r), (w * r, .02 * r, bend * r)], .022 * r, K.pbr("smo2", (.30, .02, .005), .5), E)
    o.location = (0, y * r, z * r)
    return o


def s_kind(S, T):
    """The accused: round, warm, a bit shy. It waters a daisy with light."""
    space(12)
    E, f = sun((.55, 6.0, 1.5), 2.3, eyes=True)
    smile(E, 2.3)
    ck = K.pbr("chk", (1, .16, .08), .9, emit=(1, .10, .04), es=.8, alpha=.7)
    for q in (-1, 1):
        K.prim("uv_sphere", "ck", ck, E, loc=(q * .40 * 2.3, -.875 * 2.3, -.10 * 2.3), rot=(0, 0, q * .42), scale=(.24, .05, .17), segments=36, ring_count=24)
    z = W.ziad((-1.25, .2, 0), .40)
    gr = K.pbr("gra", (.13, .34, .05), .9, bump=.7, bscale=10, col2=(.26, .44, .08), cscale=.5, sss=.05)
    o = K.prim("ico_sphere", "is", gr, None, loc=(-.2, .2, -.55), scale=(2.4, 1.1, .56), subdivisions=6)
    FL = K.empty("fl", (.35, -.15, 0))
    K.tube("d", [(0, 0, -.05), (.03, 0, .25), (0, 0, .52)], .022, K.pbr("stk", (.10, .30, .05), .8), FL)
    HD = K.empty("fh", (0, -.02, .54), FL)
    for i in range(14):
        a = 2 * PI * i / 14
        K.prim("ico_sphere", "d", K.pbr("dsy", (.95, .95, .92), .6), HD, loc=(.13 * math.cos(a), 0, .13 * math.sin(a)), rot=(0, -a, 0), scale=(.075, .014, .030), subdivisions=3)
    K.prim("ico_sphere", "d", K.pbr("bcp", (1, .72, .02), .5, coat=.4), HD, scale=(.072, .035, .072), subdivisions=4)
    lights((0, 0, 1.2), 1.9)
    K.light("AREA", (.5, 3.4, 1.8), 130, (1, .5, .15), 2., (0, 0, .8))

    def anim(t, lt, u):
        f(t, look=(-.3 + .4 * math.sin(lt * 1.5), -.6), wide=-.05, blink=lt - .9)
        E.rotation_euler = (0, .10 * math.sin(lt * 2), 0)
        g = ease(seg(lt, .3, 1.8))
        FL.scale = (lerp(.5, 1.1, g),) * 3
        FL.rotation_euler = (0, .12 * math.sin(lt * 3), 0)
        HD.scale = (lerp(.4, 1, g),) * 3
        hands(z, HANG, ((.44, -.34, 1.14, .2, 1.2), (-.34, -.36, 1.10, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.10, pitch=0, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(1.5, -.2, ease(u)), lerp(-3.0, -4.0, u), lerp(.9, 1.35, u)), (lerp(.0, -.1, u), .5, lerp(1.10, 1.22, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_ropes(S, T):
    """Close to its cheek: arches of rope come out of the fire and go back into it, hundreds of kilometres of light on each."""
    space(13)
    E, f = sun((0, 10, -10.0), 10.6)
    R = [Rope(3, 80, c, .7, .05, None, i) for i, c in enumerate(((1, .30, .04), (1, .24, .02), (.95, .38, .02), (1, .45, .08)))]
    AR = [(-1.9, 4.4, 1.0, 1.5), (-.2, 3.4, 1.25, 1.9), (1.7, 4.8, 1.05, 1.55), (.6, 6.0, 1.6, 2.6)]
    DR = [(K.prim("ico_sphere", "dr", K.pbr("dro", (1, .8, .4), .4, emit=(1, .62, .2), es=4.), None, subdivisions=2, radius=.055), i) for i in range(28)]
    lights((0, 3, .8), 1.5)

    def base(x, y):
        return -10.0 + math.sqrt(max(0, 10.6 ** 2 - x * x - (y - 10) ** 2))

    def arc(i, t):
        x, y, w, h = AR[i]

        def P(q):
            a = PI * q
            X = x - w * math.cos(a)
            return (X + .10 * math.sin(t * 1.4 + i + q * 4), y + .22 * math.sin(a * 2 + i + t * .7), base(X, y) - .12 + h * math.sin(a) * (1 + .06 * math.sin(t * 1.8 + i)))
        return P

    def anim(t, lt, u):
        f(t)
        for i, r in enumerate(R):
            r.lay(arc(i, t), 3 + .5 * i + .3 * lt, .085)
        for o, i in DR:
            q = (lt * (.22 + .03 * (i % 5)) + i / 28) % 1
            p = Vector(arc(i % 4, t)(q))
            o.location = p + Vector((0, -.16, 0))
        cam((lerp(-3.4, 1.0, ease(u)), lerp(-3.2, -2.2, u), lerp(1.0, 2.0, ease(u))), (lerp(-.6, .2, u), 4, lerp(.95, .75, u)), 27, roll=lerp(-.16, .10, u))
        return {}
    return anim


def s_hair(S, T):
    """Morning mirror: he lifts his cap; under it a wig of copper wire that stands in all directions. The comb gets stuck."""
    K.world((.05, .09, .12), 1)
    ti = K.pbr("til", (.20, .48, .50), .15, coat=1.)
    for i in range(11):
        for j in range(7):
            K.prim("cube", "ti", ti, None, loc=(-2.0 + .4 * i, 1.4, .1 + .4 * j), scale=(.19, .02, .19), bevel=.012, size=2)
    b = W.burghi()
    for o in list(bpy.data.objects["b_head"].children_recursive):
        if o.name.split(".")[0] in ("c0", "c1", "c2", "c3") and o.type == "MESH":
            o.hide_render = True
    cu = K.pbr("cwr3", (.95, .38, .12), .25, 1.)
    HR = K.empty("hr", (0, .02, .22), bpy.data.objects["b_head"])
    r = random.Random(7)
    for i in range(64):
        a, e = i * 2.4, .15 + 1.35 * (i / 64)
        d = Vector((math.cos(a) * math.cos(e), .8 * math.sin(a) * math.cos(e), math.sin(e)))
        s = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * .13
        P = [d * .25, d * .37 + s, d * .48 - s, d * .57 + s * 1.5, d * .52 + s * 2.2]
        K.tube("w", [tuple(p) for p in P], .013, cu, HR)
    fr = K.pbr("gol", (1, .66, .22), .22, 1.)
    CM = K.empty("cm")
    pk = K.pbr("cmb", (1, .16, .38), .25, coat=1.)
    K.prim("cube", "c", pk, CM, loc=(0, 0, .07), scale=(.20, .015, .028), bevel=.01, size=2)
    for i in range(15):
        K.prim("cube", "c", pk, CM, loc=(-.18 + .0257 * i, 0, .0), scale=(.005, .010, .055), size=2)
    K.light("AREA", (-1.8, -2.2, 2.6), 110, (1, .85, .68), 1., (0, 0, 1.4))
    K.light("AREA", (2.2, .6, 2.2), 90, (.4, .8, 1), 1., (0, 0, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 8)
        place(b, 0, .1, 0, .05 * s)
        C.act(t, T.amp(t, "B"), look=(.3 * s, .8), wide=.5, brow=-.4 + .5 * s, tilt=.12 * s, arms=(.6, 2.5 + .15 * s), blink=lt - .9)
        HR.rotation_euler = (0, .10 * math.sin(lt * 8 - .6), 0)
        CM.location, CM.rotation_euler = (.30 + .05 * s, -.32, 1.92 + .05 * math.cos(lt * 8)), (.2, .5 + .25 * s, .3)
        cam((lerp(.9, -.4, ease(u)), lerp(-1.9, -2.6, u), lerp(1.9, 1.45, u)), (0, 0, lerp(1.62, 1.52, u)), 28, roll=lerp(.11, -.08, u))
        return {}
    return anim


def s_twist(S, T):
    """Two hands of fire wind one single rope: tighter, thinner, it gets knots, it glows white. The face of the Sun behind it squints."""
    space(14)
    E, f = sun((0, 7.0, 1.2), 3.4, eyes=True)
    R = Rope(4, 150, (1, .28, .04), .8, .075, None, 5)
    f1, f2 = sparks(26, .016), sparks(26, .016)
    lights((0, 0, 1.2), 1.4)
    HL = K.light("POINT", (0, -.8, 1.2), 0, (1, .7, .4), .3)
    end = T.we(4) - T.w(4) - .25

    def anim(t, lt, u):
        k = min(1, max(0, lt - .9) / max(.5, end - .9))
        f(t, look=(0, -.4), wide=.4 - .9 * k, blink=9)
        j = .035 * k * k
        E.location = (j * math.sin(lt * 51), 7.0, 1.2 + j * math.sin(lt * 43))

        def P(q):
            x = lerp(-2.5, 2.5, q)
            w = k * k * .16 * math.sin(q * 26 + lt * 9) * math.sin(PI * q)
            return (x + .3 * w, .1 + w * .8, 1.15 + .22 * math.sin(PI * q) * (1 - k) + w + .015 * k * math.sin(lt * 60 + q * 30))
        R.lay(P, 1.0 + 13 * k ** 1.3 + 1.2 * lt, lerp(.15, .085, k))
        for o in R.O:
            o.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .6 + 2.4 * k
        f1(lt, P(.5 + .05 * math.sin(lt * 20)), k > .45, .6 * k)
        f2(lt * 1.1, P(.3), k > .7, .5)
        HL.data.energy = 60 * k * k
        cam((lerp(-1.5, .25, ease(u)), lerp(-4.6, -3.0, ease(u)), lerp(1.9, 1.25, u)), (0, 0, lerp(1.25, 1.18, u)), 27, roll=lerp(-.12, .14, u) + .02 * k * math.sin(lt * 47))
        return {}
    return anim


def s_snap(S, T):
    """SNAP. The ends whip back; out of the gap a ring of white light, as wide as a hundred worlds, and behind it the fire."""
    space(15)
    E, f = sun((0, 9.0, 1.2), 3.4, eyes=True)
    mo = K.prim("uv_sphere", "om", K.pbr("omo", (.16, .008, .002), .6), E, loc=(0, -.90 * 3.4, -.30 * 3.4), scale=(.5, .22, .6), segments=40, ring_count=26)
    R = [Rope(4, 70, (1, .28, .04), 3.2, .075, None, 6 + i) for i in range(2)]
    wv = [K.prim("torus", "wv", K.pbr("wvm%d" % i, c, .5, emit=c, es=e, alpha=a), None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=m, major_segments=140, minor_segments=14) for i, (c, e, a, m) in enumerate((((1, .97, .9), 6., 1, .020), ((1, .6, .2), 2.6, .8, .045), ((1, .2, .1), 1.6, .5, .08)))]
    cs = ((1, .22, .03), (.95, .06, .12), (1, .45, .08))
    ms = [K.pbr("snz%d" % i, c, .85, sss=.2, emit=c, es=(.45, .30, .5)[i]) for i, c in enumerate(cs)]
    r = random.Random(3)
    PF = []
    for i in range(70):
        rad = r.uniform(.22, .55)
        o = K.prim("ico_sphere", "pf", ms[i % 3], None, subdivisions=4, radius=rad)
        for v in o.data.vertices:
            v.co *= 1 + .25 * K.fbm(v.co.x / rad * 1.4 + i, v.co.y / rad * 1.4, v.co.z / rad * 1.4, 3)
        PF.append((o, r.uniform(0, 2 * PI), r.uniform(.1, 1), r.uniform(.5, 1.1), i))
    FL = K.light("POINT", (0, 4.5, 1.2), 0, (1, .9, .8), .6)
    lights((0, 2, 1.2), 1.4)
    a = .28

    def anim(t, lt, u):
        q = max(0, lt - a)
        on = lt > a
        f(t, look=(0, 0), wide=-1.0 if lt < a + .6 else .4 * seg(lt, a + .6, a + 1.0), blink=.06 if lt < a + .55 else 9)
        mo.scale = (.45 + .25 * math.exp(-1.5 * q), .22, max(.02, 1.0 * min(1, q * 9) * math.exp(-.7 * q)) + .02)
        for i, rr in enumerate(R):
            s = -1 if i == 0 else 1
            g = min(1, q * 3.2)

            def P(p):
                x = s * lerp(2.7, .0, p)
                w = g * p * (1 - .3 * q)
                return (x + s * 1.5 * g * p * p, 3.6 + .6 * g * p * math.sin(p * 6 - lt * 25), 1.15 + 1.25 * w * math.sin(p * 5.5 + i * 2 - lt * 17) * p)
            rr.lay(P, 14, .085)
        for i, w in enumerate(wv):
            R_ = .2 + max(0, q - .05 * i) * (6.5 - 1.2 * i)
            w.location, w.scale = (0, 4.6 - 2.4 * q, 1.2), (R_,) * 3
            w.hide_render = not on or R_ > 9
        for o, an, e, v, i in PF:
            d = max(0, q - .05) * 2.7 * v
            o.location = (math.cos(an) * e * d * .95, 5.4 - 3.6 * d, .25 + math.sin(an) * e * d * .85 + .3 * d)
            o.scale = (.2 + .55 * min(1.6, d),) * 3
            o.rotation_euler = (t * 2 + i, t, 0)
            o.hide_render = not on or o.location.y < -3.6
        FL.data.energy = 900 * math.exp(-5 * q) * on
        k = math.exp(-3 * q) * on
        cam((lerp(.6, -.4, u) + .06 * k * math.sin(lt * 61), lerp(-4.0, -5.4, ease(seg(lt, a, a + .9))), 1.3 + .06 * k * math.sin(lt * 53)), (0, 2, 1.2), 27, roll=lerp(.06, -.06, u) + .05 * k * math.sin(lt * 47))
        return {}
    return anim


def s_sneezed(S, T):
    """He stands with soot in his face and his cap back to front, blown against a cactus."""
    A = W.night(1.3, W.RED, (0, 0, 1.2), seed=95.)
    W.desert(95, flat=14)
    W.cactus((-.15, .62, -.05), 1.2, 4)
    W.street(3, 4)
    b = W.burghi()
    HD = bpy.data.objects["b_head"]
    bk = K.pbr("sot", (.015, .013, .014), .9, bump=.4, bscale=30)
    r = random.Random(4)
    for i in range(9):
        a, e = r.uniform(-1.1, 1.1), r.uniform(-.4, .9)
        K.prim("ico_sphere", "so", bk, HD, loc=(.33 * math.sin(a) * math.cos(e), -.30 * math.cos(a) * math.cos(e), .12 + .30 * math.sin(e)), scale=(1, .3, .8), subdivisions=3, radius=r.uniform(.03, .06))
    CK = [(W.cowhat(None, (0, 0, 0), .8, (.55, .12, .08)), 0.), (W.cap(None, (.35, .03, .03)), .5)]
    WD = [(K.prim("cube", "wd", K.pbr("oph", (.90, .82, .62), .85, sss=.2), None, scale=(.08, .002, .11), size=2), r.uniform(.2, 2.2), r.random()) for _ in range(22)]

    def anim(t, lt, u):
        A.move(t)
        w = math.exp(-1.3 * lt)
        place(b, -.02, .12, .06 + .05 * w * abs(math.sin(lt * 23)), .06 * math.sin(lt * 17) * w)
        b.rotation_euler.x = -.20 * w
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(lt * 5), 0), wide=1, brow=-.9, nod=-.14 * w, tilt=.12 * math.sin(lt * 4), arms=(1.6 + .5 * w, 1.6 + .5 * w), blink=lt - .6)
        for o, z, p in WD:
            q = (lt * 1.1 + p) % 1
            o.location, o.rotation_euler = (-2.6 + 5.2 * q, -.3 + 1.0 * p, z + .2 * math.sin(q * 9 + p * 5)), (q * 11, q * 7 + p, p * 5)
        for o, p in CK:
            q = (lt * .8 + p) % 1
            o.location, o.rotation_euler = (-2.6 + 5.2 * q, .5, 1.9 + .3 * math.sin(q * 6)), (q * 8, q * 5, 0)
        cam((lerp(-1.1, .5, ease(u)), lerp(-1.9, -2.8, ease(u)), lerp(1.0, 1.25, u)), (0, 0, lerp(1.32, 1.22, u)), 28, roll=lerp(-.14, .09, u))
        return {}
    return anim


def s_bombs(S, T):
    """A table top war: rows and rows of round cartoon bombs to the horizon, all fuses burning; on them sits a very small Ziad."""
    K.world((.02, .008, .02), 1)
    K.Fog(9, 34, (.22, .035, .03), .95)
    bk, go, wk = K.pbr("bom", (.012, .014, .022), .16, coat=1.), K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("wik", (.75, .62, .42), .9)
    h = K.pbr("bfl2", (.22, .04, .03), .8, bump=.5, bscale=3)
    K.prim("cube", "fl", h, None, loc=(0, 14, -.05), scale=(26, 20, .05), size=2)
    me = [K.prim("uv_sphere", "b", bk, None, segments=48, ring_count=30, radius=.42), K.prim("cylinder", "b", go, None, radius=.13, depth=.12, vertices=30), K.tube("b", [(0, 0, 0), (.02, 0, .12), (.10, 0, .20)], .022, wk)]
    fx = K.prim("ico_sphere", "bf", K.pbr("spk7", (1, .7, .3), .4, emit=(1, .40, .06), es=2.6), None, subdivisions=2, radius=.06)
    B = []
    r = random.Random(3)
    for j in range(16):
        for i in range(-7 - j // 2, 8 + j // 2):
            x, y = i * 1.0 + (.5 if j % 2 else 0), 1.1 + 1.0 * j
            if j == 0 and abs(x) < .4:
                continue
            for o, z in zip(me, (.42, .87, .92)):
                c = o.copy()
                c.location = (x, y, z)
                bpy.context.collection.objects.link(c)
            c = fx.copy()
            c.location = (x + .10, y, 1.14)
            bpy.context.collection.objects.link(c)
            B.append((c, r.random()))
    for o in me + [fx]:
        o.hide_render = True
    z = W.ziad((0, .15, 0), .0)
    K.light("AREA", (-3, -3, 4), 190, (1, .72, .45), 1.6, (0, 1, 1))
    K.light("AREA", (3.4, 0, 3), 130, (.4, .35, 1), 1.6, (0, 1, 1))
    K.light("AREA", (0, 9, 6), 600, (1, .25, .08), 4., (0, 4, 0))

    def anim(t, lt, u):
        for c, p in B:
            c.scale = (.7 + .5 * math.sin(lt * 27 + p * 40),) * 3
        s = math.sin(lt * 6)
        hands(z, HANG, ((.46, -.32, 1.32 + .04 * s, .1, 1.1), (-.46, -.32, 1.32 - .04 * s, .1, 1.1)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.9, lids=-.05, jaw=T.amp(t, "Z"), yaw=.12 * math.sin(lt * 2), pitch=0, blink=lt - 1.1)
        S3.wear(z)
        q = ease(u)
        cam((lerp(-.7, 1.4, q), lerp(-1.8, -4.8, q), lerp(1.45, 3.1, q)), (0, lerp(.2, 3.2, q), lerp(1.45, .9, q)), lerp(28, 26, u), roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_bless(S, T):
    """Burghi, polite, lifts his cap to the Sun. The Sun wipes its nose with a small comet and is ashamed."""
    space(16)
    E, f = sun((1.15, 5.2, 1.5), 1.9, eyes=True)
    smile(E, 1.9, .16, -.30, -.90, -.05)
    ck = K.pbr("chk", (1, .16, .08), .9, emit=(1, .10, .04), es=1., alpha=.8)
    for q in (-1, 1):
        K.prim("uv_sphere", "ck", ck, E, loc=(q * .42 * 1.9, -.865 * 1.9, -.10 * 1.9), rot=(0, 0, q * .42), scale=(.24, .05, .18), segments=36, ring_count=24)
    NS = K.prim("ico_sphere", "ns", K.pbr("nsr", (1, .10, .03), .4, coat=.6, emit=(1, .06, .01), es=.7), E, loc=(0, -.98 * 1.9, -.06 * 1.9), subdivisions=5, radius=.21)
    lights((0, 0, 1.2), 1.)
    b = W.burghi()
    HD = bpy.data.objects["b_head"]
    for o in list(HD.children_recursive):
        if o.name.split(".")[0] in ("c0", "c1", "c2", "c3") and o.type == "MESH":
            o.hide_render = True
    CP = W.cap(None)
    CP.scale = (.95,) * 3
    dk = K.pbr("trk7", (.05, .035, .11), .22, coat=.8)
    K.prim("cylinder", "pl", dk, None, loc=(-.75, 0, -.06), radius=.75, depth=.12, vertices=80, bevel=.03)
    K.prim("torus", "pl", K.pbr("te1", (1, .45, .08), .4, emit=(1, .36, .04), es=1.6), None, loc=(-.75, 0, 0), major_radius=.75, minor_radius=.025, major_segments=90)

    def anim(t, lt, u):
        f(t, look=(-.6, -.2 - .5 * ease(seg(lt, .9, 1.4))), wide=-.1, blink=lt - .7)
        NS.scale = (1 + .10 * math.sin(lt * 9),) * 3
        E.rotation_euler = (0, -.10 - .04 * math.sin(lt * 3), 0)
        place(b, -.75, 0, 0, .55)
        bw = ease(seg(lt, .4, .9))
        b.rotation_euler.x = .22 * bw * math.cos(.55)
        C.act(t, T.amp(t, "B"), look=(.6, .4), wide=.2, brow=.9, nod=.15 * bw, arms=(.6, lerp(2.4, 1.6, bw)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda v: v.z)
        CP.location, CP.rotation_euler = h + Vector((0, -.05, -.02)), (.4 * bw, .3, .4)
        cam((lerp(-1.7, .2, ease(u)), lerp(-2.9, -3.7, u), lerp(1.5, 1.3, u)), (lerp(-.35, .05, u), .3, lerp(1.2, 1.25, u)), 27, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_nose(S, T):
    """The enormous red nose, and right in front of it, on an invisible string, a small blue ball that has just understood."""
    space(17)
    E, f = sun((-3.0, 4.4, 1.0), 3.6, eyes=True)
    NS = K.prim("ico_sphere", "ns", K.pbr("nsr", (1, .10, .03), .4, coat=.6, emit=(1, .06, .01), es=.5), E, loc=(.55, -.92 * 3.6, -.03 * 3.6), scale=(1, 1.1, .9), subdivisions=6, radius=.58)
    G = globe((1.0, 0, 1.0), .42)
    lights((.6, 0, 1), .9)
    RL = K.light("AREA", (-1.6, -1.5, 1.2), 26, (1, .35, .10), .8, (1, 0, 1))

    def anim(t, lt, u):
        k = ease(seg(lt, .8, 1.3))
        f(t, look=(.9, -.25), wide=.1, blink=lt - .6)
        s = 1 + .08 * math.sin(lt * 5) + .25 * seg(lt, T.we(8) - T.w(8) - .1, T.we(8) - T.w(8) + .4)
        NS.scale = (s, 1.1 * s, .9 * s)
        G.location = (1.0 + .02 * k * math.sin(lt * 50), 0, 1.0 + .03 * math.sin(lt * 3))
        G.rotation_euler = (.3, 0, .6 * lt)
        cam((lerp(2.2, .9, ease(u)), lerp(-3.4, -3.9, u), lerp(.5, 1.2, u)), (lerp(.6, .05, ease(u)), 0, 1.0), 27, roll=lerp(.12, -.07, u))
        return {}
    return anim


def s_tissue(S, T):
    """He pulls from a box: one tissue, two, a hundred metres of tissue; he disappears behind it."""
    A = W.night(1.2, W.RED, (0, 0, 1.2), seed=98.)
    W.desert(98, flat=14)
    b = W.burghi()
    BX = K.empty("bx", (.62, -.30, 0))
    K.prim("cube", "b", K.pbr("tbx", (.06, .42, .75), .5, coat=.4), BX, loc=(0, 0, .22), scale=(.30, .20, .22), bevel=.02, size=2)
    for i in range(5):
        K.prim("ico_sphere", "b", K.pbr("dsy", (.95, .95, .92), .6), BX, loc=(-.2 + .1 * i, -.205, .14 + .12 * (i % 2)), scale=(1, .2, 1), subdivisions=3, radius=.034)
    K.prim("cylinder", "b", K.pbr("5h", (.004, .003, .006), .9), BX, loc=(0, 0, .441), scale=(1, .5, 1), radius=.20, depth=.004, vertices=50)
    n, m = 130, 14
    TS = K.mesh("ts", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("tis", (.93, .93, .97), .9, sss=.5), None)
    r = random.Random(3)
    HP = [(r.uniform(-1.4, .4), r.uniform(-.75, .5), r.uniform(.12, .30), r.random()) for _ in range(12)]
    cl = [K.prim("ico_sphere", "hp", bpy.data.materials["tis"], None, subdivisions=5, radius=q[2]) for q in HP]
    for o, q in zip(cl, HP):
        for v in o.data.vertices:
            v.co *= 1 + .5 * K.fbm(v.co.x * 9 + q[3] * 9, v.co.y * 9, v.co.z * 9, 4)

    def anim(t, lt, u):
        A.move(t)
        s = math.sin(lt * 9)
        place(b, -.25, .05, .02 * abs(s), .35)
        C.act(t, T.amp(t, "B"), look=(.6, -.3 + .4 * s), wide=.9, brow=-.8, tilt=.10 * s, arms=(1.8 + .6 * s, 1.8 - .6 * s), blink=lt - 1.0)
        co = []
        for j in range(m + 1):
            w = (j / m - .5)
            for i in range(n + 1):
                q = i / n
                a = q * 9 - lt * 8
                rr = lerp(.05, .55, min(1, q * 2))
                # out of the box, over his claws, in big loops up into the sky
                x = .62 - 1.0 * min(1, q * 2.4) + .75 * max(0, q - .35) * math.sin(q * 15 - lt * 3) * 1.6
                z = .42 + 1.25 * min(1, q * 2.4) + 2.4 * max(0, q - .42) + .16 * math.sin(a) * rr * 2
                y = -.32 + .10 * math.sin(a * 1.3) - .15 * min(1, q * 3) + .8 * max(0, q - .35) * math.cos(q * 15 - lt * 3)
                co += (x + w * .10 * math.sin(a), y + .06 * math.sin(a + j * .3) + w * .34 * (.5 + .5 * math.sin(q * 11)), z + w * .40)
        TS.data.vertices.foreach_set("co", co)
        TS.data.update()
        for o, q in zip(cl, HP):
            k = ease(seg(lt, .4 + 1.6 * q[3], .7 + 1.6 * q[3]))
            o.location = (q[0], q[1], lerp(2.6, q[2] * .6, k))
            o.hide_render = k <= 0
        cam((lerp(-1.4, .5, ease(u)), lerp(-2.7, -3.7, u), lerp(.8, 1.5, u)), (.05, 0, lerp(1.05, 1.35, u)), 27, roll=lerp(-.11, .08, u))
        return {}
    return anim
