"""FILM 13, scene 6: trees that never sleep.

Lines: 0 B and who are these? Trees on the sea floor? | 1 Z these are the orchestra | 2 Z this is black coral. And it is an animal, not a tree | 3 B an animal?! I hung my coat on it! | 4 Z it is more than four thousand years old | 5 B four thousand?! Sorry, grandfather! |
(the whole coral closes with a small "hmph") 6 Z it is a city of small animals. One dies, one is born. And the city stays | 7 B so this is a trick! The tenant leaves and the house stays! | 8 Z every guest here has a trick. But none of them goes back
"""
import math

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "Ocean Conservancy")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_trees)), dict(t0=w(1) - .3, f=live(s_band)), dict(t0=w(2) - .3, f=live(s_animal)), dict(t0=w(3) - .3, f=live(s_coat)), dict(t0=w(4) - .3, f=live(s_4000)), dict(t0=w(5) - .3, f=live(s_sorry)),
            dict(t0=T.we(5) + .3, f=live(s_hmph)), dict(t0=w(6) - .3, f=live(s_city)), dict(t0=w(6, 5) - .3, f=live(s_born)), dict(t0=w(7) - .3, f=live(s_house)), dict(t0=w(8) - .3, f=live(s_tricks))]


def s_trees(S, T):
    """Trees on the sea floor? Between black wire trees as high as houses, every twig with a golden light; Burghi rolls through with his head right back."""
    bb = Q.seabed(.75, 3., rocks=4)
    for i, (x, y, h) in enumerate(((-2.3, 1.2, 4.2), (2.2, .9, 3.8), (-.7, 3.4, 5.2), (3.9, 3.2, 5.), (-4.6, 3.6, 5.), (1.5, 5.2, 6.))):
        Q.coral((x, y, 0), h, i + 1, depth=5)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        bu(T, t, lt, b, lerp(-.9, .5, u), lerp(.6, -.4, u), .4 + .4 * math.sin(lt * 1.1), look=(.4 * math.sin(lt * 1.7), .9), wide=1, brow=.4, nod=-.26, arms=(.8, 1.0), blink=lt - 1.2)
        cam((lerp(-1.6, .6, u), lerp(-3.8, -4.6, u), lerp(.6, .9, u)), (lerp(-.4, .2, u), 1, lerp(1.7, 1.9, u)), 32, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_band(S, T):
    """The orchestra: an organ of tube worms whose feather crowns shoot out one after the other, an urchin that drums on three shells with its spines; a coral conducts with its golden twigs."""
    bb = Q.hall(.95, 3.2, xs=(-3.6, 3.6))
    C1, _ = Q.coral((-1.75, .5, 0), 2.5, 3)
    PP = []
    tb = Q.mat("wrm", (.80, .62, .32), .6, bump=.5, bscale=18, col2=(.50, .34, .14), cscale=5)
    fe = K.pbr("wfe", (.85, .10, .015), .6, sss=.2)
    for i in range(9):
        x, h = .05 + .20 * i, .55 + .13 * i
        K.tube("wm", [(x, .75, 0), (x + .02, .73, h * .5), (x, .72, h)], .068, tb, None, [1.05, .95, 1.1])
        P = K.empty("wp", (x, .72, h))
        for k in range(12):
            a = 2 * PI * k / 12
            K.tube("wp", [(0, 0, 0), (.05 * math.cos(a), .05 * math.sin(a), .12), (.13 * math.cos(a), .13 * math.sin(a), .20), (.16 * math.cos(a), .16 * math.sin(a), .17)], .011, fe if k % 2 else Q.mat("wf2", (.95, .55, .10), .6, sss=.2), P, [1, 1.3, 1.1, .4])
        PP.append(P)
    U = K.empty("ur", (-.65, -.25, .36))
    um = Q.mat("urc", (.12, .22, .08), .45, coat=.4)
    K.prim("uv_sphere", "ur", um, U, scale=(.20, .20, .165), segments=40, ring_count=24)
    SPN = []
    q = np.random.default_rng(2)
    for i in range(110):
        z = 1 - 2 * (i + .5) / 110
        a = i * 2.39996
        r = math.sqrt(1 - z * z)
        d = Vector((r * math.cos(a), r * math.sin(a), z * .85))
        o = K.prim("cone", "us", um, U, loc=tuple(d * .27), radius1=.013, radius2=.002, depth=.20, vertices=8)
        o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    for s in (-1, 1):
        q_ = K.empty("ue", (s * .075, -.19, .09), U)
        K.prim("uv_sphere", "ue", Q.mat("c_eyw2", (.95, .92, .80), .2, coat=1.), q_, radius=.058, segments=30, ring_count=20)
        K.prim("uv_sphere", "ue", Q.BLACK(), q_, loc=(0, -.036, 0), radius=.030, segments=24, ring_count=16)
        S_ = K.empty("stk", (s * .22, -.10, .05), U)
        K.tube("stk", [(0, 0, 0), (s * .12, -.10, .10), (s * .20, -.22, .02)], .013, Q.GOLD(), S_)
        K.prim("uv_sphere", "stk", Q.IVORY(), S_, loc=(s * .20, -.22, .02), radius=.030, segments=20, ring_count=14)
        SPN.append(S_)
    for x in (-1.12, -.65, -.18):
        K.prim("cylinder", "dr", Q.VELV(), None, loc=(x, -.55, .10), radius=.17, depth=.20, vertices=50, bevel=.01)
        K.prim("cylinder", "dr", Q.IVORY(), None, loc=(x, -.55, .205), radius=.165, depth=.012, vertices=50)
        K.prim("torus", "dr", Q.GOLD(), None, loc=(x, -.55, .20), major_radius=.17, minor_radius=.014, major_segments=60)

    def anim(t, lt, u):
        bb(t)
        for i, P in enumerate(PP):
            k = max(0, math.sin(lt * 5.2 - i * .75)) ** 2
            P.scale = (.35 + .85 * k, .35 + .85 * k, .15 + 1.05 * k)
        b_ = abs(math.sin(lt * 7.8))
        U.location.z, U.scale = .36 + .05 * b_, (1.05 - .05 * b_, 1.05 - .05 * b_, .95 + .08 * b_)
        for s, S_ in zip((-1, 1), SPN):
            S_.rotation_euler.x = .55 * math.sin(lt * 15.6 + (0 if s > 0 else PI))
        C1.rotation_euler = (0, .10 * math.sin(lt * 3.9), .10 * math.sin(lt * 2))
        cam((lerp(-1.9, .8, ease(u)), lerp(-3.0, -3.5, u), lerp(.8, 1.35, u)), (lerp(-.5, .2, u), 0, lerp(.6, .95, u)), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_animal(S, T):
    """It is an animal, not a tree. So near that one twig is a street: on it golden polyps open their arms, one looks in through Ziad's huge glass; his eye is behind it."""
    bb = Q.seabed(.8, 4., rocks=0)
    m = Q.mat("c_cor", (.030, .022, .016), .45, coat=.4, bump=.5, bscale=30)
    K.tube("twg", [(-3, .1, .55), (-1.3, 0, .78), (0, 0, .80), (1.4, .1, 1.0), (3, .2, 1.45)], .16, m, None, [1.2, 1.1, 1., .9, .8])
    K.tube("twg", [(.55, 0, .86), (.95, .3, 1.5), (1.1, .5, 2.4)], .10, m, None, [1.2, .9, .7])
    PL = []
    for i, x in enumerate((-1.5, -1.0, -.5, .05, 1.25, 1.75)):
        P = Pd.Polyp((x, -.02, .88 + .07 * (x > 1) + .07 * (x > .8)), .95 + .12 * (i % 2))
        PL.append(P)
    z = Q.ziad((.10, 2.1, -1.02), 0)
    z.scale = tuple(1.62 * q for q in z.scale)
    LN = Q.lens(None, 4.2)
    for o in LN.children:
        if o.type == "MESH" and o.active_material.name.startswith("c_gls"):
            o.hide_render = True

    def anim(t, lt, u):
        bb(t)
        for i, P in enumerate(PL):
            P.set(t + i)
            k = ease(seg(u, .04 + .09 * i, .18 + .09 * i))
            P.E.scale = tuple((.35 + .65 * k) * (.95 + .12 * (i % 2)) for _ in range(3))
            P.E.rotation_euler.y = .10 * math.sin(t * 1.4 + i)
        LN.location = (lerp(-.9, .12, ease(seg(u, 0, .45))), .75, 1.66)
        zi(T, t, z, None, None, 0, brows=.6, pitch=.15, blink=lt - 1.1)
        cam((lerp(-1.3, .5, u), lerp(-3.4, -3.0, u), lerp(1.2, 1.55, u)), (lerp(-.3, .1, u), 0, 1.32), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def coat(par=None):
    """A little brass-buttoned coat on its loop."""
    E = K.empty("cot", (0, 0, 0), par)
    n, m = 60, 24
    cl = Q.mat("cot", (.62, .30, .03), .85, bump=.35, bscale=40)
    v = []
    for j in range(m):
        q = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            w = lerp(.13, .24, q ** .7) * (1 + .05 * math.sin(a * 6) * q)
            v.append((w * math.cos(a), .45 * w * math.sin(a), -.03 - .52 * q))
    K.mesh("cot", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], cl, E).modifiers.new("t", "SOLIDIFY").thickness = .012
    for s in (-1, 1):
        K.tube("cot", [(s * .11, 0, -.05), (s * .21, 0, -.14), (s * .25, -.02, -.34)], .055, cl, E, [1.1, 1, .9])
        K.prim("uv_sphere", "cot", cl, E, loc=(s * .06, -.055, -.03), rot=(0, s * .5, 0), scale=(.075, .03, .05), segments=20, ring_count=12)
    for k in range(4):
        K.prim("uv_sphere", "cot", Q.GOLD(), E, loc=(0, -.072 - .011 * k, -.13 - .10 * k), scale=(.018, .010, .018), segments=16, ring_count=10)
    K.prim("torus", "cot", Q.GOLD(), E, loc=(0, 0, .015), rot=(PI / 2, 0, 0), major_radius=.028, minor_radius=.006)
    return E


def s_coat(S, T):
    """I hung my coat on it! On the black branch hangs his yellow coat; the branch bends angrily away from it; Burghi pulls it down and it snaps back."""
    bb = Q.hall(.95, 3.0, xs=(-3.3, 3.3))
    Cr, P = Q.coral((.85, .35, 0), 2.2, 6)
    b = Q.burghi()
    CO = coat()

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .45, .62))
        j = seg(u, .62, 1)
        Cr.rotation_euler = (0, -.10 - .12 * k * (1 - seg(u, .6, .64)) + .18 * math.exp(-5 * j) * math.sin(j * 40) * (j > 0), 0)
        CO.location = (lerp(.42, -.42, seg(u, .60, .70)), -.42, lerp(1.62, 1.02, seg(u, .60, .70)))
        CO.rotation_euler = (0, .20 * math.sin(lt * 4) + .3 * k * (1 - seg(u, .6, .64)), 0)
        bu(T, t, lt, b, -.62, -.10, .55, look=(.8, lerp(.6, -.2, j)), wide=1., brow=-.5, arms=(lerp(2.6, 1.2, j), lerp(1.3, 2.1, seg(u, .3, .5)) - .6 * j), shake=1 - seg(u, .0, .3), blink=lt - 1.3)
        cam((lerp(.9, -.5, u), lerp(-3.4, -2.9, u), lerp(1.7, 1.3, u)), (.12, 0, 1.18), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def pts(txt, n, h=1.5, seed=1):
    """n points spread over the face of a number, centred on (0, 0), in the x-z plane."""
    o = V.digits(txt, Q.GOLD(), h, 0, 0)
    bpy.context.view_layer.update()
    me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    me.calc_loop_triangles()
    q = np.random.default_rng(seed)
    X = np.array([v.co[:] for v in me.vertices])
    F = np.array([t.vertices[:] for t in me.loop_triangles])
    a, b, c = X[F[:, 0]], X[F[:, 1]], X[F[:, 2]]
    A = np.linalg.norm(np.cross(b - a, c - a), axis=1)
    i = q.choice(len(F), n, p=A / A.sum())
    r, s = np.sqrt(q.random(n))[:, None], q.random(n)[:, None]
    P = (1 - r) * a[i] + r * (1 - s) * b[i] + r * s * c[i]
    P -= (P.max(0) + P.min(0)) / 2
    o.hide_render = True
    return np.stack([P[:, 0], P[:, 2], P[:, 1]], 1)


def s_4000(S, T):
    """More than four thousand years. All the golden lights leave the twigs, whirl through the dark and stand still as 4000."""
    bb = Q.seabed(.7, 3., rocks=3)
    Cr, P = Q.coral((0, 1.6, 0), 3.6, 5, tips=False)
    n = 2600
    q = np.random.default_rng(4)
    A = np.array([P[i % len(P)] for i in range(n)]) + q.normal(0, .04, (n, 3)) + (0, 1.6, 0)
    B = pts("4000", n, 1.35) * (1, 0, 1) + (.25, -.9, 1.75) + q.normal(0, .005, (n, 3)) * (0, 3, 0)
    D = W.Dots(n, (1, .50, .06), .55, "gld")
    r0, ph, s0 = q.uniform(.009, .015, n), q.uniform(0, 6.28, n), q.uniform(0, .2, n)
    z = Q.ziad((-2.0, -.2, 0), .5)

    def anim(t, lt, u):
        bb(t)
        k = np.clip((u - .06 - s0) / .28, 0, 1)
        k = (k * k * (3 - 2 * k))[:, None]
        M = A + (B - A) * k
        w = np.sin(PI * k[:, 0])
        M = M + np.stack([.9 * w * np.cos(ph + 6 * k[:, 0]), .7 * w * np.sin(ph + 6 * k[:, 0]), .7 * w * np.sin(ph * 2)], 1)
        D.set(M + .008 * np.sin(lt * 3 + ph)[:, None], r0 * (1 + .2 * np.sin(lt * 5 + ph)))
        zi(T, t, z, (.40, -.30, 1.34, -.7, .5), None, ease(seg(lt, .1, .5)), brows=.5, yaw=.35, pitch=-.12, blink=lt - .9)
        cam((lerp(-1.1, .5, ease(u)), lerp(-4.4, -5.2, u), lerp(1.0, 1.5, u)), (-.15, 0, 1.55), 27, roll=lerp(.06, -.03, u))
        return {}
    return anim


def s_sorry(S, T):
    """Four thousand?! Sorry, grandfather! He bows so low that his hat rolls off, and wipes the twig with a corner of the coat."""
    bb = Q.hall(.95, 3.0, xs=(-3.3, 3.3))
    Cr, P = Q.coral((.75, .45, 0), 2.5, 9)
    b = Q.burghi()
    CO = coat()
    CO.scale = (.7,) * 3
    H = bpy.data.objects["dhat"]

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .36, .5))
        r = seg(u, .5, .8)
        H.location = (.02 + .10 * r, .02 - .75 * r, .425 - .25 * r)
        H.rotation_euler = (-.07 + 2.6 * r, .09, 0)
        bu(T, t, lt, b, -.40, -.15, .75, look=(.6, lerp(.7, -.8, k)), wide=1 - k, brow=lerp(.6, -.8, k), nod=.40 * k, arms=(lerp(2.5, .5, k), lerp(2.3, 1.9 + .18 * math.sin(lt * 16), k)), blink=lt - 1.)
        CO.location, CO.rotation_euler = (.16, -.42, 1.36 + .06 * math.sin(lt * 16) * k), (.2, .5, 0)
        Cr.rotation_euler = (0, .02 * math.sin(lt * 2), 0)
        cam((lerp(-1.2, .5, u), lerp(-2.9, -3.3, u), lerp(1.0, 1.6, u)), (.12, 0, 1.18), 27, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_hmph(S, T):
    """Hmph! All the polyps of the whole coral shut at once, in one wave from left to right; only one stays open a moment longer and peeks."""
    bb = Q.seabed(.85, 6., rocks=0)
    m = Q.mat("c_cor", (.030, .022, .016), .45, coat=.4, bump=.5, bscale=30)
    PL = []
    for j, (y, z0) in enumerate(((0, .35), (.9, 1.05), (1.8, 1.75))):
        K.tube("twg", [(-3.6, y, z0 - .1), (-1.2, y, z0 + .06), (1.2, y, z0 - .04), (3.6, y, z0 + .16)], .13, m)
        for i in range(9):
            x = -2.4 + .6 * i + .3 * (j % 2)
            P = Pd.Polyp((x, y - .03, z0 + .10), .85)
            PL.append((P, x + .4 * j, (i, j) == (5, 0)))

    def anim(t, lt, u):
        bb(t)
        for P, x, late in PL:
            t0 = .10 + (x + 2.4) / 5.4 * .28 + .38 * late
            k = seg(u, t0, t0 + .06)
            P.set(t + x)
            for B in P.A:
                B.rotation_euler.y = lerp(B.rotation_euler.y, -1.75, k)
            P.E.scale = (.85 * (1 - .45 * k), .85 * (1 - .45 * k), .85 * (1 - .30 * k))
        cam((lerp(-.5, .5, u), lerp(-3.6, -3.0, u), lerp(1.3, 1.1, u)), (lerp(-.3, .5, u), 0, 1.05), 29, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_city(S, T):
    """A city of small animals. The coral stands like a town at night: on every branch little houses with a lit window; the camera flies up along the main street."""
    bb = Q.seabed(.45, 3., rocks=0)
    Cr, P = Q.coral((0, .8, 0), 4.2, 12, depth=5, tips=False)
    q = np.random.default_rng(5)
    wl = [Q.mat("hw%d" % i, c, .8, bump=.2, bscale=30) for i, c in enumerate(((.62, .42, .18), (.10, .38, .30), (.55, .12, .04), (.75, .62, .36)))]
    rf = Q.mat("hrf", (.40, .08, .03), .7)
    LG = [K.pbr("hl%d" % i, (1, .8, .4), .5, emit=(1, .60, .18), es=2.4) for i in range(6)]
    for i, p in enumerate(P):
        E = K.empty("hs", (p[0], p[1] + .8, p[2]))
        E.scale = (q.uniform(.9, 1.4),) * 3
        E.rotation_euler.z = q.uniform(-.5, .5)
        Q.box((0, 0, .07), (.065, .06, .075), wl[i % 4], E, bev=.004)
        K.prim("cone", "hs", rf, E, loc=(0, 0, .185), rot=(0, 0, PI / 4), radius1=.115, radius2=.0, depth=.10, vertices=4)
        for x in (-.028, .028):
            Q.box((x, -.061, .09), (.015, .003, .020), LG[(i * 2 + (x > 0)) % 6], E, bev=0)

    def anim(t, lt, u):
        bb(t)
        for i, l in enumerate(LG):
            l.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.6 * (.08 + .92 * (math.sin(lt * 2.1 + i * 1.9) > -.35))
        cam((lerp(-1.6, .9, u), lerp(-4.6, -3.4, u), lerp(1.5, 2.9, ease(u))), (0, .8, lerp(2.3, 2.9, ease(u))), 32, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_born(S, T):
    """One dies, one is born, and the city stays. On the twig one golden polyp bows and goes out like a lamp; beside it a tiny one pushes up, sneezes and waves."""
    bb = Q.seabed(.75, 5., rocks=0)
    m = Q.mat("c_cor", (.030, .022, .016), .45, coat=.4, bump=.5, bscale=30)
    K.tube("twg", [(-2.6, 0, .50), (-.8, 0, .66), (.8, 0, .62), (2.6, .1, .90)], .17, m)
    PL = [Pd.Polyp((x, -.02, z), 1.3) for x, z in ((-1.35, .74), (-.45, .82), (.45, .78), (1.35, .84))]
    KL = K.light("POINT", (.45, -.5, 1.5), 0, (1, .7, .3), .15)
    KL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        for i, P in enumerate(PL):
            P.set(t + i * 1.7)
        a, c = ease(seg(u, .12, .45)), seg(u, .5, .74)
        o, n_ = PL[1], PL[2]
        o.E.rotation_euler = (.2 * a, -1.25 * a, 0)
        o.E.scale = (1.3 * (1 - .55 * a),) * 3
        for B in o.A:
            B.rotation_euler.y = lerp(B.rotation_euler.y, 1.1, a)
        n_.E.scale = (max(1e-3, 1.0 * ease(c) * (1 + .18 * math.sin(c * PI * 3) * (1 - c))),) * 3
        n_.E.rotation_euler = (0, .22 * math.sin(lt * 6) * seg(u, .72, .8), 0)
        KL.data.energy = 14 * seg(u, .5, .75)
        cam((lerp(-.9, .6, ease(u)), lerp(-3.3, -2.8, u), lerp(1.1, 1.45, u)), (lerp(-.25, .25, ease(u)), 0, 1.10), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


class Hermit:
    """A naked little crab that looks for a house. set(t, walk)."""

    def __init__(self, col, s=1.):
        E = self.E = K.empty("hmt", (0, 0, 0))
        E.scale = (s,) * 3
        m = Q.mat("hm%.2f" % col[0], col, .4, coat=.5, bump=.2, bscale=25)
        K.prim("uv_sphere", "hm", m, E, loc=(0, 0, .16), scale=(.15, .17, .11), segments=40, ring_count=24)
        K.tube("hm", [(0, .12, .16), (0, .28, .17), (.05, .38, .22), (.10, .38, .28)], .07, Q.mat("hmt", (.90, .55, .28), .4, sss=.3), E, [1.1, 1, .8, .4])
        self.G = []
        for s_ in (-1, 1):
            for k in range(3):
                L = K.empty("hl", (s_ * .11, -.05 + .08 * k, .14), E)
                K.tube("hm", [(0, 0, 0), (s_ * .12, .0, .07), (s_ * .20, -.02, -.14)], .017, m, L, [1.1, 1, .5])
                self.G.append((L, s_, k))
            A = K.empty("hc", (s_ * .10, -.13, .16), E)
            K.tube("hm", [(0, 0, 0), (s_ * .09, -.07, .02), (s_ * .08, -.16, .05)], .026, m, A)
            for d in (-1, 1):
                o = K.prim("uv_sphere", "hm", m, A, loc=(s_ * .08 + d * .022, -.235, .06), scale=(.028, .080, .038), segments=24, ring_count=16)
                o.rotation_euler.z = d * .15
            K.tube("hm", [(s_ * .05, -.10, .22), (s_ * .06, -.14, .34)], .013, m, E)
            K.prim("uv_sphere", "hm", Q.mat("c_eyw2", (.95, .92, .80), .2, coat=1.), E, loc=(s_ * .06, -.15, .37), radius=.045, segments=30, ring_count=20)
            K.prim("uv_sphere", "hm", Q.BLACK(), E, loc=(s_ * .06, -.18, .37), radius=.024, segments=20, ring_count=14)
            self.G.append((A, s_, 9))

    def set(self, t, walk=1.):
        for L, s, k in self.G:
            if k == 9:
                L.rotation_euler = (.25 * math.sin(t * 3 + s), 0, .2 * math.sin(t * 2.3 + s))
            else:
                L.rotation_euler = (.35 * walk * math.sin(t * 13 + k * 2.1 + s), 0, 0)


def s_house(S, T):
    """The tenant leaves and the house stays! A shell with a small door number: one crab walks out with its tiny suitcase, the next one is already waiting and moves in; Burghi writes it down."""
    bb = Q.seabed(1.05, 7., rocks=5)
    b = Q.burghi()
    SH = K.empty("ssh", (.62, .10, .0))
    n, m = 40, 150
    v = []
    for j in range(m):
        q = j / (m - 1)
        a = q * 5.2 * 2 * PI
        k = 1 - .93 * q
        c = Vector((.26 * k * math.cos(a), .26 * k * math.sin(a), .30 + .78 * (1 - k) ** 1.1 * .9))
        d = Vector((math.cos(a), math.sin(a), 0))
        for i in range(n):
            w = 2 * PI * i / n
            r = .245 * k * (1 + .06 * math.sin(a * 6))
            v.append(tuple(c + d * r * math.cos(w) + Vector((0, 0, 1)) * r * 1.05 * math.sin(w)))
    K.mesh("ssh", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], Q.mat("ssm", (.92, .66, .30), .35, coat=.6, bump=.25, bscale=12, col2=(.62, .22, .05), cscale=3), SH)
    SH.rotation_euler = (0, 0, -PI / 2 + .1)
    K.prim("uv_sphere", "ssh", Q.mat("ssd", (.05, .015, .006), .9), None, loc=(.62, -.27, .26), scale=(.17, .06, .19), segments=40, ring_count=24)
    A, B = Hermit((.80, .16, .03), .95), Hermit((.12, .42, .26), .85)
    BG = K.empty("bg", (0, 0, 0))
    Q.box((0, 0, .06), (.075, .03, .05), Q.mat("bgm", (.38, .16, .05), .6), BG, bev=.01)
    K.prim("torus", "bg", Q.GOLD(), BG, loc=(0, 0, .12), rot=(PI / 2, 0, 0), major_radius=.025, minor_radius=.006)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .05, .55))
        A.E.location = (lerp(.62, 1.9, k), lerp(-.25, -.75, min(1, k * 2)), 0)
        A.E.rotation_euler.z = lerp(0, 1.25, min(1, k * 2.2))
        A.set(t)
        g = ease(seg(u, .35, .85))
        B.E.location = (lerp(-.15, .62, g), lerp(-.95, -.05, max(0, g * 1.6 - .6)), 0)
        B.E.rotation_euler.z = lerp(.7, 0, max(0, g * 2 - 1)) + PI * seg(u, .55, .68)
        B.E.scale = (.85 * (1 - .25 * seg(u, .75, .9)),) * 3
        B.set(t + 1, 1 - seg(u, .88, .92))
        BG.location, BG.rotation_euler = (A.E.location.x + .22, A.E.location.y - .05, .03 + .02 * abs(math.sin(t * 9))), (.0, .1 * math.sin(t * 9), .4)
        bu(T, t, lt, b, -.95, .25, .55, look=(.7, -.7), wide=.5, brow=.4, tilt=.10 * math.sin(lt * 2), arms=(.6, 1.6 + .5 * T.amp(t, "B")), blink=lt - 1.3)
        cam((lerp(1.3, -.3, u), lerp(-3.4, -3.0, u), lerp(1.4, .95, u)), (.10, 0, .74), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_tricks(S, T):
    """Every guest here has a trick. But none of them goes back. Lobster, clam and coral round a clock as big as a gate; its hand runs on and on; Ziad pushes it back with both hands, and it does not move."""
    bb = Q.hall(.9, 3.6, xs=(-3.9, 3.9))
    F = K.empty("ck", (.0, 1.7, 1.75))
    K.prim("cylinder", "ck", Q.IVORY(), F, rot=(PI / 2, 0, 0), radius=1.12, depth=.08, vertices=100)
    K.prim("torus", "ck", Q.GOLD(), F, loc=(0, -.03, 0), rot=(PI / 2, 0, 0), major_radius=1.15, minor_radius=.075, major_segments=110)
    for i in range(12):
        a = i * PI / 6
        o = Q.box((.95 * math.sin(a), -.05, .95 * math.cos(a)), (.018 + .012 * (i % 3 == 0), .010, .075), Q.BLACK(), F, bev=.003)
        o.rotation_euler.y = a
    HD = []
    for l, w in ((.62, .040), (.88, .026)):
        h = K.empty("chd", (0, -.09 - .02 * (l > .7), 0), F)
        Q.box((0, 0, l / 2), (w, .008, l / 2), Q.mat("chm", (.45, .05, .02), .4, coat=.5), h, bev=.003)
        HD.append(h)
    K.prim("uv_sphere", "ck", Q.GOLD(), F, loc=(0, -.12, 0), radius=.075, segments=30, ring_count=20)
    L = Q.Lobster((-1.75, .4, 0), .95, .4)
    Q.table((1.75, .5, 0), .45, .6)
    M = Q.Clam((1.75, .45, .78), .75, -.4)
    z = Q.ziad((.42, .95, .55), -.45)
    K.prim("cylinder", "std", Q.VELV(), None, loc=(.42, 1.0, .275), radius=.42, depth=.55, vertices=50, bevel=.02)

    def anim(t, lt, u):
        bb(t)
        ang = lt * 1.5
        HD[1].rotation_euler.y = ang
        HD[0].rotation_euler.y = ang / 12 + 1
        L.set(t, (.5 + .2 * math.sin(lt * 2), .3), (.4, .1), tail=.3, look=.4)
        M.set(.45 + .1 * math.sin(lt * 2), (-.7, .6))
        zi(T, t, z, (.22, -.38, 1.30, -.7, .5), (-.24, -.40, 1.22, -.6, .5), ease(seg(lt, .1, .5)), .5, brows=.1, yaw=-.1, blink=lt - 1.4)
        cam((lerp(-1.5, 1.1, u), lerp(-4.9, -4.3, u), lerp(1.2, 1.7, u)), (.05, 0, 1.45), 27, roll=lerp(-.05, .04, u))
        return {}
    return anim
