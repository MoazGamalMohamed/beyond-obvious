"""FILM 12, scene 4: how one knows the weather of a world nobody can visit: its air leaves a print on the light.

Lines: 0 B Ziad, it is very small! How did they know its weather? | 1 Z there it passes in front of its star | 2 B like a fly in front of a lamp! | 3 Z and the star's light passes through its air | 4 B and what does the air do with the light? | 5 Z it eats some of its colours. And every gas eats different colours |
6 B then it leaves a print! | 7 Z and in it they found a gas that smells of rotten eggs | 8 B a planet blue, and beautiful... and it smells of eggs?! | 9 Z hold your nose. We have arrived | 10 B and I have no nose!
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
FULL = ()
SOURCES = [(3, 5, "NASA"), (7, 7, "Johns Hopkins University")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_small)), dict(t0=w(1) - .3, f=live(s_transit)), dict(t0=w(2) - .3, f=live(s_flyl)), dict(t0=w(3) - .3, f=live(s_rim)), dict(t0=w(4) - .3, f=live(s_what)), dict(t0=w(5) - .3, f=live(s_eats)), dict(t0=w(5, 3) - .3, f=live(s_gases)),
            dict(t0=w(6) - .3, f=live(s_print)), dict(t0=w(7) - .3, f=live(s_eggs)), dict(t0=w(8) - .3, f=live(s_smells)), dict(t0=w(9) - .3, f=live(s_arrive)), dict(t0=w(10) - .3, f=live(s_nonose))]


def star(loc, r, seed=1, es=1.4):
    """A boiling orange star. Returns move(t)."""
    m = bpy.data.materials.new("star")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    nt.nodes.clear()
    o_, em, tc, ns, cr, lw, mx = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"), N("ShaderNodeTexCoord"), N("ShaderNodeTexNoise"), N("ShaderNodeValToRGB"), N("ShaderNodeLayerWeight"), N("ShaderNodeMixRGB")
    ns.noise_dimensions = "4D"
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value, ns.inputs["Distortion"].default_value = 6, 6, 1.2
    e = cr.color_ramp.elements
    e[0].position, e[0].color, e[1].position, e[1].color = .32, (.75, .10, .008, 1), .70, (1, .62, .16, 1)
    L(tc.outputs["Object"], ns.inputs["Vector"])
    L(ns.outputs[0], cr.inputs[0])
    lw.inputs[0].default_value = .35
    mx.blend_type = "MIX"
    mx.inputs[2].default_value = (.60, .07, .004, 1)
    L(lw.outputs["Facing"], mx.inputs[0])
    L(cr.outputs[0], mx.inputs[1])
    L(mx.outputs[0], em.inputs[0])
    em.inputs[1].default_value = es
    L(em.outputs[0], o_.inputs[0])
    K.prim("uv_sphere", "star", m, None, loc=loc, scale=(r,) * 3, segments=140, ring_count=80).visible_shadow = False

    def mv(t):
        ns.inputs["W"].default_value = t * .12 + seed
    return mv


def s_small(S, T):
    """Ziad, it is very small! How did they know its weather? At the rail with a telescope as long as he is; the planet sits on the tip of his claw like a crumb before a glowing coal of a star."""
    R.space(1., sun=(.4, -.9))
    mv = star((5.5, 34, 6.0), 2.6)
    R.ball((1.55, 9, 2.62), .10, R.cobalt, name="hb", glow=.8)
    H = R.Ship((0, 0, 0))
    b = R.burghi()

    def anim(t, lt, u):
        mv(t)
        H.set(t)
        s = T.amp(t, "B")
        place(b, -.35, -.55, 0, lerp(.75, .25, ease(seg(lt, 1.2, 1.7))))
        C.act(t, s, look=(.6, .3), wide=.6, brow=.4, yaw=.2, tilt=.10 * math.sin(lt * 3), arms=(lerp(1.4, 2.4, ease(seg(lt, 1.3, 1.7))), 2.2), blink=lt - 1.0)
        cam((lerp(-1.6, -.9, ease(u)), lerp(-3.4, -2.8, u), lerp(1.0, 1.25, u)), (.30, 0, lerp(1.42, 1.38, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_transit(S, T):
    """There it passes in front of its star. The star fills the picture, boiling; a small dark disc crosses it, and across its face for a moment runs the shadow of an umbrella: us."""
    R.space(.5)
    mv = star((0, 40, 0), 15, 2, 1.2)
    B = R.ball((0, 14, 0), .95, lambda c: (.004, .012, .030, .0), name="hb", air=(.10, .55, .75), glow=0)
    H = R.Ship((0, 0, 0), .10, lamp=0, bubble=False)

    def anim(t, lt, u):
        mv(t)
        B.location = (lerp(-4.6, 3.4, u), 14, lerp(.5, 1.1, u))
        H.set(t)
        H.E.location, H.E.rotation_euler = (lerp(1.5, -.6, u), 3.2, -.95 + .05 * math.sin(lt * 2)), (0, .12 * math.sin(lt * 1.6), 0)
        cam((lerp(.6, -.2, ease(u)), lerp(-5.0, -3.6, u), .2), (0, 14, .3), 28, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_flyl(S, T):
    """Like a fly in front of a lamp! He swats at a small round fly before the deck's lamp; its shadow crosses his face, as large as a hat."""
    K.world((.006, .02, .024), 1)
    R.space(.45)
    H = R.Ship((0, 0, 0), lamp=0)
    LA = K.light("POINT", (.62, -.95, 1.78), 26, (1, .72, .36), .02)
    lm = K.pbr("lam", (1, .74, .30), .4, emit=(1, .62, .20), es=6)
    K.prim("uv_sphere", "la", lm, None, loc=(.62, -.95, 1.78), scale=(.07, .07, .09), segments=30, ring_count=20).visible_shadow = False
    b = R.burghi()
    F = K.empty("fly", (0, 0, 0))
    K.prim("uv_sphere", "fy", K.pbr("fyb", (.015, .02, .02), .3, coat=1.), F, scale=(.026, .036, .024), segments=24, ring_count=16)
    WI = [K.prim("uv_sphere", "fy", K.pbr("fyw", (.8, .95, .9), .1, alpha=.4), F, loc=(s * .03, .008, .018), scale=(.034, .016, .002), segments=20, ring_count=12) for s in (-1, 1)]

    def anim(t, lt, u):
        H.set(t)
        s = T.amp(t, "B")
        a = lt * 4.2
        p = (.40 + .13 * math.cos(a), -1.0 + .10 * math.sin(a * 1.3), 1.62 + .09 * math.sin(a * 1.7))
        F.location, F.rotation_euler = p, (0, 0, a)
        for w, sd in zip(WI, (-1, 1)):
            w.rotation_euler.y = sd * .7 * math.sin(t * 90)
        place(b, -.18, -.45, 0, .35)
        C.act(t, s, look=(.5 + .5 * math.cos(a), .5 + .4 * math.sin(a * 1.7)), wide=.5, brow=.6, yaw=.15 * math.cos(a), arms=(1.2, 2.2 + .5 * math.sin(lt * 11)), blink=lt - 1.3)
        cam((lerp(-.7, .6, ease(u)), lerp(-2.7, -2.4, u), lerp(1.35, 1.5, u)), (.18, -.3, 1.45), 23, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_rim(S, T):
    """And the star's light passes through its air. Quite close to the black disc: a thin shell of blue air glows on its edge, and golden rays come through it and go on to us."""
    R.space(.4)
    mv = star((3.2, 30, 2.5), 11, 3, 1.0)
    B = R.ball((-1.5, 7, -1.0), 3.0, lambda c: (.004, .014, .034, .0), name="hb", glow=0, seg_=260, air=(.10, .60, .80), thick=1.10)
    q = random.Random(4)
    RY = []
    for i in range(26):
        a = q.uniform(-.35, 1.75)
        r = q.uniform(3.04, 3.32)
        P0 = np.array((-1.5 + r * math.cos(a), 7, -1.0 + r * math.sin(a)))
        A = np.array((3.2, 30, 2.5)) + (P0 - (-1.5, 7, -1)) * 1.5
        Z = P0 + (P0 - A) * .42
        RY.append((A, P0, Z, q.random()))
    D = W.Dots(26 * 12, (1, .82, .42), 4., "ry")
    I = np.repeat(np.arange(26), 12)
    J = np.tile(np.arange(12), 26) / 12
    A, P0, Z, ph = (np.array([r[k] for r in RY]) for k in range(4))

    def anim(t, lt, u):
        mv(t)
        s = (J + ph[I] * .08 + lt * .22) % 1
        P = np.where((s < .6)[:, None], A[I] + (P0[I] - A[I]) * (s / .6)[:, None], P0[I] + (Z[I] - P0[I]) * ((s - .6) / .4)[:, None])
        D.set(P, .012 + .018 * (1 - s))
        cam((lerp(1.9, .9, ease(u)), lerp(-1.4, .4, u), lerp(1.6, 1.2, u)), (lerp(.6, .9, u), 7, lerp(1.0, 1.3, u)), 24, roll=lerp(.25, .05, ease(u)))
        return {}
    return anim


def beam(D, t, a, b, w=.05, n=0):
    """Bright grains that run from a to b."""
    s = (np.arange(D.n) / D.n + t * .5) % 1
    j = np.stack([np.sin(np.arange(D.n) * k) for k in (2.1, 3.3, 5.7)], 1) * w
    D.set(np.array(a) + (np.array(b) - np.array(a)) * s[:, None] + j, .013)


def s_what(S, T):
    """And what does the air do with the light? Burghi holds a prism of glass into a ray from the star; soft colours lie down on the deck and on his apron."""
    R.space(.7)
    H = R.Ship((0, 0, 0))
    b = R.burghi()
    PR = K.empty("pr", (0, 0, 0))
    h = .11
    v = [(h * math.cos(a), y, h * math.sin(a)) for y in (-.12, .12) for a in (PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3)]
    o = K.mesh("pr", v, [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], K.pbr("prg", (.80, .98, .94), .02, coat=1., alpha=.45, emit=(.4, .8, .7), es=.15), PR, smooth=False)
    IN = W.Dots(70, (1, .90, .66), 5., "in")
    fan = [((1, .40, .03), 0), ((1, .68, .20), 1), ((.90, .84, .50), 2), ((.05, .55, .52), 3), ((.03, .22, .50), 4)]
    OUT = [(W.Dots(46, c, 2.6, "ot%d" % i), i) for c, i in fan]

    def anim(t, lt, u):
        H.set(t)
        s = T.amp(t, "B")
        place(b, -.30, -.40, 0, .3)
        C.act(t, s, look=(.7, -.1), wide=.6, brow=.5, yaw=.2, tilt=.08 * math.sin(lt * 3), arms=(1.2, 1.95), blink=lt - 1.3)
        R.hold(b, PR, 1, (.03, -.08, .10), (0, .15 * math.sin(lt * 2), 0))
        p = np.array(PR.location)
        beam(IN, lt, p + (2.6, 2.2, 1.9), p, .004)
        for D, i in OUT:
            beam(D, lt, p, p + (.15 + .28 * i, -.9 + .06 * i, -1.12), .012)
        cam((lerp(.9, -.4, ease(u)), lerp(-3.2, -2.8, u), lerp(1.7, 1.45, u)), (.15, -.2, 1.10), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def bars(y=1.6, w=3.0, h=.62, z=1.35, name="br", cuts=(), mouth=False):
    """A soft band of light from amber to deep teal, standing in the air, made of 90 slats; cuts = [(x 0..1, width)]. Returns (objects, colours)."""
    O = []
    st = [(0, (.95, .30, .02)), (.30, (1, .60, .14)), (.55, (.86, .76, .42)), (.76, (.05, .46, .46)), (1, (.015, .13, .30))]
    n = 90
    for i in range(n):
        u = i / (n - 1)
        for (a, c), (b, d) in zip(st, st[1:]):
            if a <= u <= b:
                k = TB.mix(c, d, (u - a) / (b - a))
        m = K.pbr("sl", k, .6, emit=k, es=1.1)
        o = K.prim("cube", name, m, None, loc=(lerp(-w / 2, w / 2, u), y, z), scale=(w / n / 2 * .98, .02, h / 2), size=2)
        o.visible_shadow = False
        O.append((o, u, m.node_tree.nodes["Principled BSDF"].inputs))
    return O


def s_eats(S, T):
    """It eats some of its colours. The light hangs in space as one long soft band; a small round cloud with a wide mouth floats along it and bites out thin dark slits, chews, and is content."""
    R.space(.6)
    O = bars(1.0, 3.4, .70, 1.35)
    E = K.empty("gas", (0, 0, 0))
    m = K.pbr("gsm", (.46, .72, .66), .9, sss=.4, emit=(.10, .40, .36), es=.25, bump=.3, bscale=6)
    q = random.Random(2)
    for i in range(16):
        a = 2.4 * i
        K.prim("ico_sphere", "gs", m, E, loc=(.20 * math.cos(a) * (i / 16) ** .4, .05 * math.sin(a * 2), .13 * math.sin(a) * (i / 16) ** .4), scale=(q.uniform(.11, .16),) * 3, subdivisions=4)
    ey = Z5.eyes(E, .055, .070, -.185, .07)
    MO = K.prim("uv_sphere", "gs", K.pbr("gmo", (.02, .06, .06), .5), E, loc=(0, -.175, -.06), scale=(.08, .04, .03), segments=36, ring_count=20)
    cu = [.16, .37, .52, .71, .86]
    d = T.w(5, 3) - T.w(5)

    def anim(t, lt, u):
        x = lerp(-.1, 1.05, seg(lt, .05, d + .2))
        c = abs(math.sin(lt * 9))
        for o, v, _ in O:
            bit = any(abs(v - k) < .017 and x > k for k in cu)
            o.hide_render = bit
            o.location.z = 1.35 + .02 * math.sin(v * 9 - lt * 3)
        E.location = (lerp(-1.7, 1.7, x), .62, 1.42 + .05 * math.sin(lt * 6))
        E.rotation_euler = (0, .10 * math.sin(lt * 5), -.1)
        E.scale = (1.25 + .05 * c, 1.25, 1.25 - .05 * c)
        MO.scale = (.08, .04, .015 + .07 * c)
        Z5.look(ey, .8, -.1, .055, lt - .8, .3)
        cam((lerp(-1.3, .9, ease(u)), lerp(-2.6, -2.3, u), lerp(1.15, 1.45, u)), (lerp(-.7, .7, ease(u)), 1, 1.38), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_gases(S, T):
    """And every gas eats different colours. Three bands one above the other, each with its own row of dark slits, like three keys that do not fit one another; Ziad reads them with a fingertip."""
    R.space(.8)
    q = random.Random(8)
    for k, (z0, cu) in enumerate(((1.80, (.12, .30, .33, .66)), (1.38, (.20, .45, .58, .61, .90)), (.96, (.08, .40, .52, .78, .82)))):
        O = bars(1.25, 2.7, .30, z0)
        for o, v, _ in O:
            o.location.x += .75
            if any(abs(v - c) < .014 for c in cu):
                o.hide_render = True
    z = R.ziad((-.78, .25, 0), .45)

    def anim(t, lt, u):
        zz = lerp(1.72, 1.10, ease(seg(lt, .4, 1.9)))
        hands(z, HANG, ((lerp(.40, .52, u), -.36 + .1, zz, .1, .2), (-.36, -.12, 1.0, .2, .5)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(.45, .1, ease(seg(lt, 1.2, 1.7))), blink=lt - .9)
        S3.wear(z)
        cam((lerp(-.8, .55, ease(u)), lerp(-3.0, -2.7, u), lerp(1.2, 1.5, u)), (.18, .6, 1.38), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_print(S, T):
    """Then it leaves a print! Burghi as a detective: a magnifying glass as big as his head; behind it one huge eye and, in the glass, a finger print whose lines are the dark slits of the light."""
    R.space(.8)
    H = R.Ship((0, 0, 0))
    b = R.burghi()
    MG = K.empty("mg", (0, 0, 0))
    K.prim("torus", "mg", R.GOLD(), MG, rot=(PI / 2, 0, 0), major_radius=.26, minor_radius=.022, major_segments=70)
    K.prim("cylinder", "mg", K.pbr("lns", (.85, 1, .95), .02, coat=1., alpha=.10), MG, rot=(PI / 2, 0, 0), radius=.255, depth=.01, vertices=70)
    K.tube("mg", [(.0, 0, -.27), (0, 0, -.60)], .030, R.WOOD(), MG)
    FP = K.empty("fp", (.62, -.55, 1.28))
    ink = K.pbr("fpi", (1, .62, .14), .5, emit=(1, .52, .08), es=1.4)
    for r in range(1, 9):
        pts = [(.040 * r * math.cos(a) * (1 + .04 * math.sin(3 * a + r)), 0, .052 * r * math.sin(a) * (1 + .05 * math.sin(2 * a + r))) for a in np.linspace(.25 * (r % 3), 2 * PI - .35 * ((r + 1) % 3), 30)]
        K.tube("fp", pts, .0075, ink, FP)

    def anim(t, lt, u):
        H.set(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, .1, .5))
        place(b, -.38, -.35, 0, .45)
        C.act(t, s, look=(.7, .0), wide=.9, brow=.9, yaw=.15, tilt=.06 * math.sin(lt * 4), arms=(1.2, 2.0), blink=lt - 1.0)
        MG.location = (lerp(-.1, .50, k) + .10 * math.sin(lt * 2.5), -.95, 1.30 + .06 * math.sin(lt * 3.3))
        MG.rotation_euler = (0, .10 * math.sin(lt * 2), .1)
        FP.scale = (1 + .06 * math.sin(lt * 6),) * 3
        cam((lerp(.9, .2, ease(u)), lerp(-3.0, -2.6, u), lerp(1.25, 1.4, u)), (.16, -.3, 1.30), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_eggs(S, T):
    """And in it they found a gas that smells of rotten eggs. Ziad breaks one more slit open like an egg shell: a green-gold wisp crawls out and creeps over his hand; he turns his head away."""
    R.space(.8)
    H = R.Ship((0, 0, 0))
    z = R.ziad((.0, -.10, 0), .12)
    sh = K.pbr("egs", (.93, .80, .56), .5, coat=.2, bump=.05, bscale=30)
    EG = [K.empty("eg", (0, 0, 0)) for _ in (0, 1)]
    n, m = 40, 14
    for E, s in zip(EG, (1, -1)):
        v = []
        for j in range(m):
            a = PI / 2 * j / (m - 1)
            for i in range(n):
                b_ = 2 * PI * i / n
                e = .018 * (1 if i % 2 else -1) * (j == 0)
                v.append((.115 * math.cos(a) * math.cos(b_), .115 * math.cos(a) * math.sin(b_), s * (.155 if s > 0 else .125) * math.sin(a) + e))
        K.mesh("eg", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], sh, E).modifiers.new("t", "SOLIDIFY").thickness = .005
    GA = W.Dots(260, (.62, .66, .06), .7, "ga")
    q = np.random.default_rng(6)
    ph, sp = q.uniform(0, 1, 260), q.normal(0, 1, (260, 3))
    d = T.we(7) - T.w(7) + .4

    def anim(t, lt, u):
        H.set(t)
        k = ease(seg(lt, d * .38, d * .52))
        hands(z, HANG, ((.36, -.40, 1.12, .9, .8), (lerp(-.36, -.10, k), lerp(-.12, -.34, k), lerp(1.0, 1.50, k), .3, .3)), ease(seg(lt, 0, .35)))
        K.face(z, brows=lerp(.6, -.5, k), jaw=T.amp(t, "Z"), yaw=lerp(.3, -.35, k), pitch=lerp(.1, -.08, k), blink=lt - d * .55)
        S3.wear(z)
        bpy.context.view_layer.update()
        c = np.array(z.matrix_world @ Vector((.36, -.46, 1.36)))
        EG[1].location = tuple(c)
        EG[0].location, EG[0].rotation_euler = tuple(c + (.10 * k, 0, .13 * k)), (0, 1.0 * k, 0)
        s = np.clip((ph + (lt - d * .40) * .45), 0, None)
        s = np.where(lt > d * .40 + ph * 1.2, (lt - d * .40 - ph * 1.2), -1)
        P = c + sp * (.03 + .07 * np.clip(s, 0, 2))[:, None] + np.stack([.12 * np.sin(s * 3 + ph * 2), -.05 * s, .36 * s], 1)
        GA.set(P, np.where(s > 0, .020 * np.exp(-.5 * np.clip(s, 0, 9)), 0))
        cam((lerp(.9, -.3, ease(u)), lerp(-2.7, -2.3, u), lerp(1.3, 1.5, u)), (.14, -.1, 1.42), 23, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_smells(S, T):
    """A planet blue, and beautiful... and it smells of eggs?! He embraces the blue ball like a bride; at the last word he holds it far away from him with two claws."""
    R.space(.9)
    H = R.Ship((0, 0, 0))
    b = R.burghi()
    B = R.ball((0, 0, 0), .24, R.cobalt, name="hb", seg_=160, glow=1., air=(.08, .42, .58))
    d = T.we(8) - T.w(8) + .4
    a = T.w(8, 3) - T.w(8) + .3 if len(T.lines[8]["words"]) > 3 else d * .6

    def anim(t, lt, u):
        H.set(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, a - .1, a + .15))
        place(b, -.10, -.35, 0, .12 + .1 * math.sin(lt * 2) * (1 - k))
        C.act(t, s, look=(.2, lerp(-.5, .1, k)), wide=lerp(.1, 1., k), brow=lerp(.9, -1., k), tilt=lerp(.22, -.12, k), nod=lerp(.10, -.14, k), arms=(lerp(1.6, 1.75, k), lerp(1.6, 1.75, k)), blink=lt - .7)
        B.location = (lerp(.02, .26, k), lerp(-.74, -1.10, k), lerp(.90, .92, k))
        B.rotation_euler.z = lt * .8
        cam((lerp(-.9, .9, ease(u)), lerp(-3.1, -2.9, u), lerp(1.15, 1.45, u)), (.02, -.3, 1.18), 22, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_arrive(S, T):
    """Hold your nose. We have arrived. The blue world comes up over the rail, bigger and bigger, until it is the whole sky, streaked like marble; the umbrella tips and dives."""
    R.space(1., sun=(.5, .9))
    B = R.ball((2.5, 60, -8), 34, R.cobalt, name="hb", seg_=360, glow=.7, air=(.08, .42, .58))
    H = R.Ship((0, 0, 0))
    b, z = R.burghi(), R.ziad((.0, .55, 0), PI - .1)

    def anim(t, lt, u):
        H.set(t)
        k = ease(u)
        B.location = (2.5, lerp(74, 46, k), lerp(-10, -6, k))
        B.rotation_euler.z = lt * .03
        place(b, -.60, .55, 0, PI + .4)
        C.act(t, 0, look=(0, .3), wide=.5, arms=(1.3, 2.2), blink=lt - .8)
        hands(z, ((.22, -.34, 1.10, .3, 1.2), (-.22, -.34, 1.10, .3, 1.2)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(.5, 0, k), blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.6, .4, k), lerp(-6.5, -4.6, k), lerp(1.2, 3.0, k)), (.4, 10, lerp(1.8, 1.0, k)), 21, roll=lerp(-.05, .16, k))
        return {}
    return anim


def s_nonose(S, T):
    """And I have no nose! He feels his face with both claws, up, down, behind the ears; blue light from below climbs over his visor."""
    R.space(.7)
    H = R.Ship((0, 0, 0))
    b = R.burghi()
    BL = K.light("AREA", (.6, -1.9, -.2), 0, (.12, .50, .85), 1.6, (0, -.3, 1.3))
    BL.visible_glossy = False

    def anim(t, lt, u):
        H.set(t)
        s = T.amp(t, "B")
        BL.data.energy = 90 * u
        place(b, 0, -.35, 0, .05)
        c = math.sin(lt * 7)
        C.act(t, s, look=(.3 * c, -.6 + .3 * math.sin(lt * 5)), wide=.7, brow=-.6, tilt=.12 * c, yaw=.15 * math.sin(lt * 4), arms=(2.35 + .15 * c, 2.35 - .15 * c), blink=lt - .9)
        cam((lerp(.6, -.4, ease(u)), lerp(-2.6, -2.0, u), lerp(1.2, 1.35, u)), (0, -.2, 1.32), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim
