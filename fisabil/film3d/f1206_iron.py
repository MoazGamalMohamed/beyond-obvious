"""FILM 12, scene 6: WASP-76 b, a world with two faces, and perhaps a rain of iron.

Lines: 0 B umbrella number two. Glass does not pierce it! | 1 Z this planet has two faces. A face from which the sun never goes | 2 B and a face that never sees it! | 3 Z and on the face of day, iron turns to vapour | 4 B iron turns to vapour?! Like water?! | 5 Z then the wind carries it to the face of night. And it cools |
6 B and what happens when it cools? | (dong) | 7 Z perhaps it falls as a rain of iron | 8 B and did anyone see this rain? | 9 Z they saw iron vapour in the evening. And in the morning they did not find it! | 10 B then it fell in the night! It fell on me! | 11 B my umbrella has become a bell!
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_dong",)
SOURCES = [(1, 1, "ESO"), (3, 7, "ESO"), (9, 9, "ESO")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_two)), dict(t0=w(1) - .3, f=live(s_faces)), dict(t0=w(2) - .3, f=live(s_never)), dict(t0=w(3) - .3, f=live(s_vapour)), dict(t0=w(4) - .3, f=live(s_kettle)), dict(t0=w(5) - .3, f=live(s_carry)), dict(t0=w(6) - .3, f=live(s_ask)), dict(t0=T.we(6) + .1, f=live(s_dong)),
            dict(t0=w(7) - .3, f=live(s_iron)), dict(t0=w(8) - .3, f=live(s_seen)), dict(t0=w(9) - .3, f=live(s_evening)), dict(t0=w(9, 5) - .3, f=live(s_morning)), dict(t0=w(10) - .3, f=live(s_onme)), dict(t0=w(11) - .3, f=live(s_bell))]


def border(k=1., key=(-3.0, -3.8, 2.8), y=40, tilt=0.):
    """The line between the two faces: on the left a white-gold day, on the right a night of green-black; the ground is dark glassy slag."""
    K.world((.05, .035, .025), 1)
    m = bpy.data.materials.new("bdr")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    nt.nodes.clear()
    o_, em, tc, sx, cr, ns, ad = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"), N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeValToRGB"), N("ShaderNodeTexNoise"), N("ShaderNodeMath")
    e = cr.color_ramp.elements
    e[0].position, e[0].color, e[1].position, e[1].color = .30, (1, .74, .34, 1), .66, (.004, .016, .018, 1)
    for p, c in ((.40, (.98, .46, .08, 1)), (.49, (.52, .13, .015, 1)), (.57, (.06, .05, .035, 1))):
        q = e.new(p)
        q.color = c
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 3, 6
    ad.operation, ad.inputs[2].default_value = "MULTIPLY_ADD", 0
    ad.inputs[1].default_value = .16
    L(tc.outputs["Generated"], sx.inputs[0])
    L(tc.outputs["Generated"], ns.inputs["Vector"])
    L(ns.outputs[0], ad.inputs[0])
    L(sx.outputs[0], ad.inputs[2])
    L(ad.outputs[0], cr.inputs[0])
    L(cr.outputs[0], em.inputs[0])
    L(em.outputs[0], o_.inputs[0])
    s = K.mesh("sky", [(-90 * y / 40, y, -20), (90 * y / 40, y, -20), (90 * y / 40, y, 70), (-90 * y / 40, y, 70)], [(0, 1, 2, 3)], m, None, False)
    s.visible_shadow = False
    K.light("SUN", (0, 0, 9), 4.2 * k, (1, .68, .34), .03, None).rotation_euler = (-.25, -1.15, 0)
    K.light("AREA", key, 110 * k, (1, .84, .62), 1.8, (0, 0, 1.2)).visible_glossy = False
    K.light("AREA", (3.6, 1.8, 2.6), 90 * k, (.30, .85, .72), 1.6, (0, 0, 1.2)).visible_glossy = False
    g = K.pbr("slg", (.055, .040, .032), .34, coat=.4, bump=.9, bscale=2.2, col2=(.12, .060, .030), cscale=.5)
    K.terrain("slg", g, (120, 70), 190, lambda x, yy: .9 * ease(seg(math.hypot(x, yy + 24), 3, 14)) * abs(K.fbm(x * .16, yy * .16, 4, 5)) * 1.6 + .02 * K.fbm(x, yy, 1, 3)).location = (0, 24, 0)


def vapour(n=240, seed=1, box=((-5, 6), (.5, 8), (.2, 4.5)), col=(1, .40, .06), es=2.2, r=(.008, .022)):
    """Glowing iron dust that flows from the day to the night, and goes dark on the way. Returns move(t)."""
    q = np.random.default_rng(seed)
    P, R_ = q.uniform(0, 1, (n, 3)), q.uniform(*r, n)
    lo, hi = np.array(box, float).T
    A, B = W.Dots(n, col, es, "va"), W.Dots(n, (.36, .30, .24), .10, "vb")

    def mv(t, v=1.6, k=1., sink=.9):
        x = (P[:, 0] + t * v / (hi[0] - lo[0]) * (.8 + .4 * P[:, 1])) % 1
        X = np.stack([lo[0] + x * (hi[0] - lo[0]), lo[1] + P[:, 1] * (hi[1] - lo[1]), lo[2] + P[:, 2] * (hi[2] - lo[2]) + .12 * np.sin(t * 2 + P[:, 2] * 9) - sink * np.clip(x - .62, 0, 1) * 4], 1)
        A.set(X, R_ * k * np.clip((.62 - x) * 6, 0, 1))
        B.set(X, R_ * k * 1.2 * np.clip((x - .55) * 6, 0, 1))
    return mv


def s_two(S, T):
    """Umbrella number two. Glass does not pierce it! Bang, the canopy opens like a shield, thick as a quilt, with patches; half his face is gold, half is night."""
    border()
    mv = vapour(160, 2)
    b = R.burghi()
    U = R.Um(2, .68, .86)
    K.prim("torus", "um", R.GOLD(), U.o, loc=(0, 0, -.30), major_radius=.50, minor_radius=.012, major_segments=70)
    d = T.we(0) - T.w(0) + .3

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, .15, .32))
        c = abs(math.sin(lt * 13)) * (seg(lt, d * .62, d * .66) - seg(lt, d * .92, d * .96))
        place(b, -.10, 0, .05 * abs(math.sin(lt * 7)), .10 * math.sin(lt * 3))
        C.act(t, s, look=(.35, .4), wide=.3, brow=1., tilt=.07 * math.sin(lt * 4), nod=-.05, arms=(1.3 + 1.2 * c, 1.9), blink=lt - 1.4)
        R.hold(b, U.E, 1, rot=(.10, .10 + .1 * math.sin(lt * 4), lt * 1.2))
        U.set(k)
        cam((lerp(-1.3, .9, ease(u)), lerp(-3.4, -3.1, u), lerp(.8, 1.3, u)), (.08, 0, 1.38), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_faces(S, T):
    """This planet has two faces. A face from which the sun never goes. From space: the ball hangs before its huge star; it goes round it like a dancer who never turns her eyes away; one half white hot, the other black."""
    R.space(.5)
    ST = K.pbr("sta", (1, .80, .42), .5, emit=(1, .66, .26), es=2.2)
    K.prim("uv_sphere", "sta", ST, None, loc=(0, 14, 1), scale=(2.7,) * 3, segments=120, ring_count=70).visible_shadow = False
    P = R.ball((0, 0, 0), 1.05, R.twoface, name="tw", seg_=260, glow=1.2)
    FL = K.empty("fl", (0, 0, 0), P)
    K.tube("fl", [(-.98, 0, .0), (-1.32, 0, .0)], .012, R.GOLD(), FL)
    K.mesh("fl", [(-1.32, 0, .0), (-1.32, 0, .20), (-1.10, 0, .10)], [(0, 1, 2)], R.cloth(R.VERM), FL, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .01
    OR = K.tube("or", [(6.2 * math.cos(a), 14 + 6.2 * math.sin(a), 1 + .8 * math.sin(a)) for a in np.linspace(0, 2 * PI, 60)], .012, K.pbr("orb", (1, .74, .30), .5, emit=(1, .66, .22), es=1.))

    def anim(t, lt, u):
        a = lerp(-2.65, -.75, u)
        c = Vector((6.2 * math.cos(a), 14 + 6.2 * math.sin(a), 1 + .8 * math.sin(a)))
        P.location, P.rotation_euler = c, (0, 0, a)
        cam((lerp(-2.0, 1.4, ease(u)), lerp(1.0, .2, u), lerp(2.0, 2.6, u)), (c.x * .55, 9.5, .9), 23, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_never(S, T):
    """And a face that never sees it! Night side: he walks with a little lamp through black hills, an alarm clock in the other claw; its sun picture never comes up."""
    K.world((.006, .012, .012), 1)
    R.stars(300, 5)
    K.terrain("slg", K.pbr("slg", (.05, .055, .045), .5, bump=.9, bscale=2.2, col2=(.09, .08, .05), cscale=.5), (90, 60), 170, lambda x, yy: 1.6 * ease(seg(math.hypot(x, yy + 20), 3, 12)) * abs(K.fbm(x * .2, yy * .2, 7, 5))).location = (0, 20, 0)
    K.light("AREA", (-2.4, -3.0, 2.8), 55, (.55, .95, .82), 1.6, (0, 0, 1.1)).visible_glossy = False
    b = R.burghi()
    LN = K.empty("ln", (0, 0, 0))
    K.prim("uv_sphere", "ln", K.pbr("lam", (1, .74, .30), .4, emit=(1, .62, .20), es=5), LN, loc=(0, 0, -.18), scale=(.055, .055, .075), segments=24, ring_count=16)
    K.tube("ln", [(0, 0, -.10), (0, 0, .02)], .010, R.GOLD(), LN)
    K.light("POINT", (0, -.10, -.18), 26, (1, .70, .34), .05, None, LN).visible_glossy = False
    CK = K.empty("ck", (0, 0, 0))
    K.prim("cylinder", "ck", K.pbr("prt", R.VERM, .4, coat=.6), CK, rot=(PI / 2, 0, 0), radius=.12, depth=.07, vertices=50, bevel=.015)
    K.prim("cylinder", "ck", K.pbr("cre", R.CREAM, .6), CK, loc=(0, -.032, 0), rot=(PI / 2, 0, 0), radius=.10, depth=.012, vertices=50)
    for s in (-1, 1):
        K.prim("uv_sphere", "ck", R.GOLD(), CK, loc=(s * .075, 0, .125), scale=(.045, .035, .035), segments=20, ring_count=14)
    HD = [K.empty("hd", (0, -.042, 0), CK) for _ in (0, 1)]
    K.tube("ck", [(0, 0, 0), (0, 0, .085)], .006, R.INK(), HD[0])
    K.tube("ck", [(0, 0, 0), (0, 0, .055)], .009, R.INK(), HD[1])

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, lerp(-.5, .15, u), lerp(.6, -.15, u), .03 * abs(math.sin(lt * 6)), .15)
        C.act(t, s, look=(.4 * math.sin(lt * 3), .1), wide=.9, brow=-.7, tilt=.06 * math.sin(lt * 5), yaw=.25 * math.sin(lt * 2), arms=(1.7, 2.1), blink=lt - .9, shake=.3)
        R.hold(b, LN, 1, (0, -.05, -.05), (0, .15 * math.sin(lt * 5), 0))
        R.hold(b, CK, -1, (0, -.08, .06), (0, .08 * math.sin(lt * 30) * seg(lt, .8, .9), 0))
        HD[0].rotation_euler.y, HD[1].rotation_euler.y = lt * 14, lt * 1.2
        cam((lerp(1.2, -.5, ease(u)), lerp(-3.0, -2.9, u), lerp(1.0, 1.3, u)), (.02, 0, 1.18), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_vapour(S, T):
    """And on the face of day, iron turns to vapour. White-hot plain; an anvil, a pan and a row of nails lie there, shine red, sag like chocolate, and smoke away in glowing threads."""
    K.world((.30, .16, .06), 1)
    G.H_.gradient((0, 40, -14), (220, 90), [(0, (.60, .16, .02)), (.16, (1, .56, .16)), (.30, (1, .80, .44)), (1, (1, .60, .20))], .95)
    K.terrain("slg", K.pbr("slh", (.22, .055, .015), .6, bump=.9, bscale=2.2, col2=(.42, .12, .02), cscale=.5, emit=(1, .20, .01), es=.12), (90, 60), 150, lambda x, yy: .8 * ease(seg(math.hypot(x, yy + 20), 3, 12)) * abs(K.fbm(x * .2, yy * .2, 7, 5))).location = (0, 20, 0)
    K.light("AREA", (-2.4, -3.0, 3.2), 130, (1, .80, .46), 2., (0, 0, .5)).visible_glossy = False
    im = K.pbr("irn", (.16, .15, .14), .35, .6, bump=.3, bscale=20, emit=(1, .13, .004), es=0)
    es = im.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    A = K.empty("anv", (0, 0, 0))
    n, m = 44, 14
    pr = [(-.42, .10), (-.42, .0), (.42, .0), (.42, .10), (.17, .22), (.15, .42), (.30, .50), (.78, .60), (.80, .66), (-.46, .66), (-.46, .54), (-.24, .48), (-.15, .40), (-.17, .22)]
    v = [(x, y, z) for y in np.linspace(-.17, .17, 5) for x, z in pr]
    k = len(pr)
    f = [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(4) for i in range(k)] + [tuple(range(k)), tuple(range(5 * k - 1, 4 * k - 1, -1))]
    AN = K.mesh("anv", v, f, im, A, smooth=False)
    bv = AN.modifiers.new("b", "BEVEL")
    bv.width, bv.segments = .02, 3
    NA = []
    for i in range(9):
        E = K.empty("nl", (-1.35 + .16 * i, -.55 + .05 * (i % 2), 0))
        K.prim("cylinder", "nl", im, E, loc=(0, 0, .15), radius=.018, depth=.30, vertices=14)
        K.prim("cylinder", "nl", im, E, loc=(0, 0, .30), radius=.042, depth=.018, vertices=20)
        NA.append(E)
    q = np.random.default_rng(3)
    M = 500
    SM = W.Dots(M, (1, .42, .06), 1.8, "smo")
    src = np.concatenate([np.stack([q.uniform(-.45, .75, 330), q.uniform(-.17, .17, 330), 0 * q.uniform(0, 1, 330) + .62], 1), np.stack([-1.35 + .16 * q.integers(0, 9, 170), -.52 + 0 * q.uniform(0, 1, 170), .28 + 0 * q.uniform(0, 1, 170)], 1)])
    ph, wv = q.uniform(0, 1, M), q.uniform(0, 6.28, M)

    def anim(t, lt, u):
        h = ease(seg(u, .05, .5))
        es.default_value = .55 * h
        g = ease(seg(u, .35, 1.))
        A.scale = (1 + .30 * g, 1 + .3 * g, 1 - .62 * g)
        for i, E in enumerate(NA):
            c = ease(seg(u, .25 + .04 * i, .60 + .04 * i))
            E.scale = (1 + .8 * c, 1 + .8 * c, 1 - .85 * c)
            E.rotation_euler.y = .5 * c * (1 if i % 2 else -1)
        s = (ph + lt * .42) % 1
        P = src + np.stack([.55 * s ** 1.5 + .10 * np.sin(s * 9 + wv), .05 * np.cos(s * 7 + wv), 2.1 * s], 1) * (1, 1, 1)
        P[:, 2] -= .35 * g
        SM.set(P, .013 * (1 - s) * seg(u, .22, .5))
        cam((lerp(-1.6, .8, ease(u)), lerp(-3.4, -3.0, u), lerp(1.3, .95, u)), (lerp(-.4, .05, u), 0, lerp(.45, .75, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_kettle(S, T):
    """Iron turns to vapour?! Like water?! He holds a kettle; out of its spout the kettle itself comes, as a glowing cloud; handle left in his claw."""
    border(1.)
    b = R.burghi()
    E = K.empty("ket", (0, 0, 0))
    im = K.pbr("irk", (.20, .19, .18), .3, .9, emit=(1, .24, .01), es=0)
    es = im.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    BO = K.empty("kb", (0, 0, 0), E)
    V.lathe("ke", [(0, -.17), (.15, -.17), (.185, -.08), (.15, .06), (.06, .10), (.05, .12), (0, .125)], im, BO, n=60)
    K.tube("ke", [(.15, 0, -.08), (.25, 0, -.02), (.30, 0, .09)], .030, im, BO, [1.3, 1., .7])
    K.tube("ke", [(-.12, 0, .06), (-.10, 0, .25), (.10, 0, .25), (.12, 0, .06)], .016, R.WOOD(), E)
    q = np.random.default_rng(5)
    SM = W.Dots(420, (1, .44, .07), 1.8, "smo")
    ph, wv = q.uniform(0, 1, 420), q.uniform(0, 6.28, 420)
    d = T.we(4) - T.w(4) + .4

    def anim(t, lt, u):
        s = T.amp(t, "B")
        g = ease(seg(lt, .3, d * .85))
        es.default_value = 1.6 * seg(lt, .1, .6)
        place(b, -.25, -.05, 0, .35)
        C.act(t, s, look=(.7, lerp(-.3, .5, g)), wide=.5 + .5 * g, brow=lerp(.2, -.9, g), yaw=.15, tilt=-.06, arms=(1.3, 1.9), blink=lt - 1.0)
        R.hold(b, E, 1, (.02, -.06, -.22), (0, .06 * math.sin(lt * 20) * (1 - g), 0))
        BO.scale = (max(.001, 1 - g),) * 3
        p = np.array(E.location) + (.28 * (1 - g), 0, .10)
        s_ = (ph + lt * .6) % 1
        SM.set(p + np.stack([.55 * s_ + (.05 + .22 * s_) * np.cos(wv + lt), (.04 + .16 * s_) * np.sin(wv * 2), .75 * s_ + .06 * np.sin(wv * 3)], 1), (.010 + .016 * s_) * np.sqrt(1 - s_) * seg(lt, .15, .5))
        cam((lerp(-.9, .7, ease(u)), lerp(-3.0, -2.7, u), lerp(1.1, 1.4, u)), (.12, 0, 1.32), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_carry(S, T):
    """Then the wind carries it to the face of night. And it cools. We fly with the river of glowing dust, from gold over red into the dark; there the grains dim, find one another, become drops."""
    border(1., y=60)
    q = np.random.default_rng(7)
    n = 1500
    x0, y0, z0, r0 = q.uniform(0, 1, n), q.normal(0, 1, n), q.normal(0, 1, n), q.uniform(.010, .030, n)
    A, B = W.Dots(n, (1, .50, .08), 2.6, "va"), W.Dots(n, (.95, .15, .01), 1.0, "vb")
    m = K.pbr("fe", (.42, .40, .37), .16, 1., coat=.6)
    D = W.Dots(70, (.4, .4, .4), 0, "fe")
    D.o.data.materials[0] = m
    d0 = q.uniform(0, 1, (70, 3))

    def anim(t, lt, u):
        x = (x0 + lt * .16) % 1
        X = -9 + 20 * x
        P = np.stack([X, 4.5 + 1.1 * y0 * (.6 + .4 * np.sin(X * .5)), 2.4 + .9 * np.sin(X * .45 + lt * .8) + .55 * z0 - .9 * np.clip(x - .6, 0, 1) * 3], 1)
        A.set(P, r0 * np.clip((.50 - x) * 7, 0, 1))
        B.set(P, r0 * np.clip((x - .40) * 7, 0, 1) * np.clip((.74 - x) * 8, 0, 1))
        s = (d0[:, 2] + lt * .55) % 1
        D.set(np.stack([5.2 + 5 * d0[:, 0], 3.2 + 2.6 * d0[:, 1], 2.2 - 3.2 * s ** 1.6 + .3 * d0[:, 0]], 1), (.035 + .055 * d0[:, 1]) * np.clip(s * 6, 0, 1))
        k = ease(u)
        cam((lerp(-6.0, 5.2, k), lerp(-1.4, -.6, k), lerp(2.6, 1.5, k)), (lerp(-3.0, 7.0, k), 5.0, lerp(2.3, 1.2, k)), 21, roll=lerp(.12, -.10, k))
        return {}
    return anim


def night(k=1.):
    """The night side near the border: green-black sky, a red rim on the left."""
    border(k)
    for o in bpy.data.objects:
        if o.name.startswith("sky"):
            o.location.x = -34
    for l in bpy.data.lights:
        if l.type == "SUN":
            l.energy = 1.3 * k


class Iron:
    """Drops of iron that glow as they fall, one bounces off the umbrella. set(t, v)."""

    def __init__(self, n=60, box=((-4, 4.5), (-.8, 7), (0, 5)), r=(.030, .060), seed=1, es=.55):
        self.D = R.Drops(n, box, (1, .24, .025), es, r, 1.5, seed, "fed", 1., .2, .6)

    def set(self, t, v=5., c=None, rad=.72):
        P = self.D.pos(t, v)
        k = 1.
        if c is not None:
            k = np.where(R.under(P, c, rad), 0., 1.)
        self.D.set(t, P=P, k=k)


def s_ask(S, T):
    """And what happens when it cools? A claw held out from under the umbrella, palm up; the wind has stopped."""
    night()
    mv = vapour(170, 5, ((-6, 7), (.5, 7), (.6, 4.5)))
    b = R.burghi()
    U = R.Um(2, .68, .86)

    def anim(t, lt, u):
        mv(t, 1.2 * (1 - .8 * u))
        s = T.amp(t, "B")
        place(b, -.15, 0, 0, .15)
        C.act(t, s, look=(-.4, .8), wide=.4, brow=.2, nod=-.14, tilt=-.05, arms=(1.8, 1.9), blink=lt - 1.1)
        R.hold(b, U.E, 1, rot=(.05, -.05, lt * .4))
        cam((lerp(1.0, .1, ease(u)), lerp(-3.0, -2.7, u), lerp(1.1, 1.3, u)), (.05, 0, 1.42), 22, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_dong(S, T):
    """Dong. One glowing drop as large as a plum falls on the umbrella; the cloth bends, the pole rings, he shakes from the hat down to the wheel; then a second one."""
    night()
    b = R.burghi()
    U = R.Um(2, .68, .86)
    D = W.Dots(2, (1, .44, .10), 1.6, "fe1")
    RG = G.Rings(4, (1, .62, .16), 1.2)
    H = (.42, 1.45)

    def anim(t, lt, u):
        w = 0
        for h in H:
            g = lt - h
            w += math.exp(-2.6 * g) * math.sin(g * 46) if g > 0 else 0
        place(b, -.15 + .02 * w, 0, 0, .10)
        C.act(t, 0, look=(.2 * w, .9), wide=.6 + .4 * abs(w), brow=-.7, nod=-.10, tilt=.12 * w, arms=(1.5 + .3 * w, 1.9), blink=9, shake=abs(w))
        R.hold(b, U.E, 1, rot=(.05 + .05 * w, -.05 + .06 * w, .3))
        U.set(1., .05 * abs(w))
        top = np.array(U.E.location) + (0, 0, .92)
        P, r, L = [], [], []
        for i, h in enumerate(H):
            g = lt - h
            if g < 0:
                p = top + (0, 0, -g * 9)
            else:
                p = top + ((-.9 if i else 1.1) * g * 1.4, -.5 * g, 1.5 * g - 4.6 * g * g)
            P.append(p)
            r.append(.062 if p[2] > -.2 and g > -.6 else 0)
            if 0 < g < .9:
                L += [(tuple(top - (0, 0, .15)), .25 + 1.9 * g, .012 * (1 - g / .9), PI / 2 - .3), (tuple(top - (0, 0, .15)), .10 + 1.3 * g, .010 * (1 - g / .9), PI / 2 - .3)]
        D.set(np.array(P), np.array(r))
        RG.set(L[:4])
        cam((lerp(-.7, .4, ease(u)), lerp(-3.2, -2.8, u), lerp(1.1, 1.4, u)), (.10, 0, 1.62), 21, roll=lerp(.05, -.05, u) + .02 * w)
        return {}
    return anim


def s_iron(S, T):
    """Perhaps it falls as a rain of iron. From inside the bubble: Ziad's hand on the glass, outside glowing drops fall by the hundred, hiss, and lie as grey pearls round the ship."""
    night(.9)
    H = R.Ship((0, 0, 0))
    z = R.ziad((-.30, -.35, 0), .25)
    IR = Iron(150, ((-6, 6), (2.4, 10), (-.2, 6)), (.035, .075), 3)
    q = np.random.default_rng(4)
    PE = W.Dots(300, (.35, .34, .32), 0, "pe")
    PE.o.data.materials[0] = K.pbr("fe", (.42, .40, .37), .16, 1., coat=.6)
    PE.set(np.stack([q.uniform(-6, 6, 300), q.uniform(2.2, 10, 300), 0 * q.uniform(0, 1, 300) + .05], 1), q.uniform(.03, .08, 300))

    def anim(t, lt, u):
        H.set(t)
        IR.set(t, 5.5)
        hands(z, HANG, ((.50, -.34, 1.36, -.6, .2), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, .0, .5)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(.45, .05, ease(seg(lt, .8, 1.3))), pitch=-.05, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.0, -2.7, u), lerp(1.4, 1.2, u)), (.12, 0, 1.40), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_seen(S, T):
    """And did anyone see this rain? Between drops he looks straight at us, a note book in his claw like a man from the newspaper."""
    night()
    b = R.burghi()
    U = R.Um(2, .68, .86)
    IR = Iron(70, seed=5)
    BK = K.empty("bk", (0, 0, 0))
    K.prim("cube", "bk", K.pbr("prt", R.TEAL, .6), BK, scale=(.10, .012, .14), size=2, bevel=.006)
    K.prim("cube", "bk", R.PAPER(), BK, loc=(0, -.012, 0), scale=(.09, .008, .13), size=2)
    for i in range(6):
        K.prim("cube", "bk", R.INK(), BK, loc=(-.01 * (i % 2), -.021, .09 - .035 * i), scale=(.065 - .01 * (i % 2), .002, .004), size=2)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, -.15, -.05, 0, .05)
        C.act(t, s, look=(0, 0), wide=.3, brow=.7, tilt=.14, nod=.03, arms=(1.9, 1.9), blink=lt - .8)
        R.hold(b, U.E, 1, rot=(.05, -.05, lt * .4))
        R.hold(b, BK, -1, (0, -.07, .10), (-.2, 0, .2))
        c = np.array(U.E.location) + (0, 0, .9)
        IR.set(t, 5.5, c, .75)
        cam((lerp(.6, -.35, ease(u)), lerp(-3.1, -2.6, u), lerp(1.2, 1.35, u)), (.02, 0, 1.42), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim




def limb(side=1):
    """The rim of the black planet before its star, quite large: side 1 the evening rim, side -1 the morning rim."""
    K.world((.01, .008, .006), 1)
    ST = K.pbr("sta", (1, .74, .34), .5, emit=(1, .58, .18), es=1.1)
    K.prim("uv_sphere", "sta", ST, None, loc=(side * 9, 40, 4), scale=(17,) * 3, segments=120, ring_count=70).visible_shadow = False
    P = R.ball((-side * 3.1, 8, -.2), 3.6, lambda c: (.006, .010, .010, 0), name="lm", glow=0, seg_=300, air=(.75, .24, .05) if side > 0 else (.10, .34, .30), thick=1.09)
    K.light("AREA", (0, -4, 4), 60, (1, .8, .5), 2, (0, 4, 1)).visible_glossy = False
    return P


def s_evening(S, T):
    """They saw iron vapour in the evening. The evening rim of the black world before its star: along it a thick glowing red-gold veil of iron streams towards the night."""
    limb(1)
    q = np.random.default_rng(3)
    n = 900
    a0, r0 = q.uniform(-.95, 1.05, n), q.uniform(3.62, 4.15, n)
    D = W.Dots(n, (1, .30, .03), 2.6, "va")
    L_ = R.Um(2, name="us", loc=(1.9, 3.2, -1.0))
    L_.E.scale = (.9,) * 3

    def anim(t, lt, u):
        a = -.95 + (a0 + .95 + lt * .22) % 2.0
        r = r0 + .05 * np.sin(a * 9 + lt * 2)
        D.set(np.stack([-3.1 + r * np.cos(a), 8 - .6 + .5 * np.sin(a0 * 40), -.2 + r * np.sin(a)], 1), .026 * np.clip(1.2 - (r0 - 3.6), .3, 1))
        L_.E.location = (1.7 - .2 * lt, 3.2, -.95 + .05 * math.sin(lt * 2))
        L_.E.rotation_euler = (.1, .1 * math.sin(lt * 2), lt)
        cam((lerp(1.4, .4, ease(u)), lerp(-2.6, -1.0, u), lerp(-.3, .5, u)), (lerp(.6, .3, u), 8, lerp(.2, .5, u)), 25, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_morning(S, T):
    """And in the morning they did not find it! The other rim: clean, thin, empty. A magnifying glass slides along it and finds nothing."""
    limb(-1)
    MG = K.empty("mg", (0, 3, 0))
    K.prim("torus", "mg", R.GOLD(), MG, rot=(PI / 2, 0, 0), major_radius=.62, minor_radius=.05, major_segments=80)
    K.prim("cylinder", "mg", K.pbr("lns", (.85, 1, .95), .02, coat=1., alpha=.10), MG, rot=(PI / 2, 0, 0), radius=.61, depth=.01, vertices=80)
    K.tube("mg", [(.44, 0, -.44), (1.05, 0, -1.05)], .075, R.WOOD(), MG)

    def anim(t, lt, u):
        a = PI - lerp(-.55, .75, ease(u)) + .06 * math.sin(lt * 5)
        r = 2.55
        MG.location = (2.05 + r * math.cos(a), 3, .1 + r * math.sin(a))
        MG.rotation_euler = (0, .15 * math.sin(lt * 2), 0)
        cam((lerp(-1.4, -.4, ease(u)), lerp(-2.4, -1.2, u), lerp(.6, .1, u)), (lerp(-.6, -.3, u), 8, .3), 25, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_onme(S, T):
    """Then it fell in the night! It fell on me! He counts the dents in his umbrella, his hat, his belly; pearls of iron roll round his wheel."""
    night()
    b = R.burghi()
    U = R.Um(2, .68, .86)
    IR = Iron(120, seed=9)
    q = np.random.default_rng(4)
    PE = W.Dots(200, (.35, .34, .32), 0, "pe")
    PE.o.data.materials[0] = K.pbr("fe", (.42, .40, .37), .16, 1., coat=.6)
    PP = np.stack([q.uniform(-3, 3, 200), q.uniform(-1.0, 5, 200), 0 * q.uniform(0, 1, 200) + .04], 1)
    PR_ = q.uniform(.025, .06, 200)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        w = math.sin(lt * 22) * .5
        place(b, -.10, 0, .04 * abs(math.sin(lt * 9)), .10 * math.sin(lt * 4))
        C.act(t, s, look=(.5 * math.sin(lt * 5), .5), wide=1., brow=-.9, tilt=.10 * math.sin(lt * 7), arms=(2.0 + .5 * math.sin(lt * 9), 1.9), blink=lt - 1.2, shake=.6)
        R.hold(b, U.E, 1, rot=(.05 + .03 * w, -.05, .5))
        U.set(1., .05 * abs(w))
        PE.set(PP + (0, 0, .02) * np.abs(np.sin(lt * 9 + PP[:, :1] * 7)), PR_)
        IR.set(t, 6, np.array(U.E.location) + (0, 0, .9), .75)
        cam((lerp(-1.1, .8, ease(u)), lerp(-3.3, -2.9, u), lerp(.8, 1.2, u)), (.05, 0, 1.35), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_bell(S, T):
    """My umbrella has become a bell! The cloth hangs down heavy and stiff over his head like a church bell, only the wheel looks out; a drop, dong, and his eyes go round inside."""
    night()
    b = R.burghi()
    BE = K.empty("be", (0, 0, 1.75))
    im = K.pbr("feb", (.30, .22, .16), .28, 1., bump=.35, bscale=7, col2=(.42, .28, .14), cscale=3)
    o = V.lathe("be", [(0, .18), (.10, .17), (.26, .08), (.36, -.12), (.42, -.45), (.55, -.72), (.58, -.76), (.52, -.76), (.38, -.45), (.30, -.10), (0, .10)], im, BE, n=96, wave=.05, k=8)
    for i in range(8):
        a = i * PI / 4
        K.tube("be", [(.10 * math.cos(a), .10 * math.sin(a), .175), (.37 * math.cos(a), .37 * math.sin(a), -.12), (.57 * math.cos(a), .57 * math.sin(a), -.73)], .012, R.GOLD(), BE)
    K.prim("torus", "be", R.GOLD(), BE, loc=(0, 0, .24), rot=(PI / 2, 0, 0), major_radius=.07, minor_radius=.02, major_segments=40)
    IR = Iron(60, seed=12)
    RG = G.Rings(4, (1, .62, .16), 1.2)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        g = lt % .85
        w = math.exp(-3 * g) * math.sin(g * 40)
        k = ease(seg(lt, .1, .35))
        up = ease(seg(u, .45, .60))
        BE.location = (.02 * w, -.02, lerp(2.9, 1.42, k) + .34 * up)
        BE.rotation_euler = (.0, .16 * math.sin(lt * 3.7) + .03 * w, 0)
        place(b, 0, 0, 0, 0)
        C.act(t, s, look=(.8 * math.cos(lt * 9), .8 * math.sin(lt * 9)), wide=.8, brow=-.6, tilt=.10 * w, arms=(1.9, 1.9), blink=9, shake=abs(w))
        IR.set(t, 6, (0, 0, 1.9), .7)
        RG.set([((0, -.1, 1.25), .5 + 1.6 * g, .012 * (1 - g / .85), PI / 2 - .2), ((0, -.1, 1.25), .3 + 1.2 * g, .010 * (1 - g / .85), PI / 2 - .2)])
        cam((lerp(.9, -.5, ease(u)), lerp(-3.5, -3.0, u), lerp(1.3, 1.0, u)), (0, 0, lerp(1.10, 1.18, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim
