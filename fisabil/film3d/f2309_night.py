"""FILM 23, scene 9: two hundred and eighteen days.

Lines: (a scratch, another scratch) 0 B why does the sun not rise? | 1 Z we are in Alaska. The winter night is long here | 2 B and how cold is it? | 3 Z eighteen... below zero | 4 B the cake has frozen! And the bolt in my knee has frozen! | 5 Z do not touch the lantern with your tongue! |
6 B the advice came late... | 7 Z and he under the leaves does not complain | 8 B how many days does he stay like this? | 9 Z the scientists watched frogs here, and some stayed frozen two hundred days... and eighteen! | 10 B and how many of them survived? | 11 Z all of them survived! |
12 B all?! Then I shall not lose hope. I shall light a lantern, and wait with him. (a match; a small lantern; the green sky sings)
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "University of Alaska"), (9, 9, "University of Alaska"), (11, 11, "University of Alaska")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .50
    m4 = w(4) + (e(4) - w(4)) * .42
    m9 = w(9) + (e(9) - w(9)) * .55
    m12 = w(12) + (e(12) - w(12)) * .48
    return [dict(t0=0, f=live(s_scratch)), dict(t0=w(0) - .3, f=live(s_sun)), dict(t0=w(1) - .3, f=live(s_alaska)), dict(t0=m1, f=live(s_rim)), dict(t0=w(2) - .3, f=live(s_cold)), dict(t0=w(3) - .3, f=live(s_minus)), dict(t0=w(4) - .3, f=live(s_cake)), dict(t0=m4, f=live(s_knee)),
            dict(t0=w(5) - .3, f=live(s_dont)), dict(t0=w(6) - .3, f=live(s_late)), dict(t0=w(7) - .3, f=live(s_calm)), dict(t0=w(8) - .3, f=live(s_days)), dict(t0=w(9) - .3, f=live(s_watch)), dict(t0=m9, f=live(s_count)), dict(t0=w(10) - .3, f=live(s_all)), dict(t0=w(12) - .3, f=live(s_hope)), dict(t0=m12, f=live(s_match)), dict(t0=e(12) + .1, f=live(s_sky))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def polar(seed=1, k=.8, aur=1., near=4.5, clear=2.2, trees=11, stars=True):
    """The wood in the polar night under green curtains. Returns (h, move(t))."""
    h = X.wood("snow", "wnight", .75 * k, seed, trees=trees, clear=clear, near=near)
    AU = X.Aurora(seed=seed) if aur else None
    if stars:
        q = np.random.default_rng(seed)
        W.Dots(260, (.86, .92, .74), .9, "sta").set(np.column_stack([q.uniform(-40, 40, 260), np.full(260, 44.), q.uniform(4, 34, 260)]), .03 + .06 * q.random(260) ** 3)
    SN = X.Fall(90, ((-4, 4), (-1.2, 6), 4.), seed=seed)

    def mv(t, a=aur):
        SN(t, .6, .2)
        if AU:
            AU.set(t, a)
    return h, mv


def heap(c, h, seed=4, n=60, snow=True):
    """The heap of leaves over the groom, snowed in."""
    q = random.Random(seed)
    for i in range(n):
        a, r = q.uniform(0, 6.28), q.random() ** .6
        x, y = c[0] + .46 * r * math.cos(a), c[1] + .36 * r * math.sin(a)
        X.leaf(None, (x, y, h(x, y) + .03 + .24 * (1 - r * r)), q.uniform(.09, .13), (0, 1, 3, 4)[i % 4], rot=(-.6 * r * math.sin(a), .6 * r * math.cos(a), a), seed=i)
    if snow:
        for i in range(7):
            a = i * .9
            K.prim("uv_sphere", "hs", X.SNOWM(), None, loc=(c[0] + .16 * math.cos(a), c[1] + .12 * math.sin(a), h(*c) + .27), scale=(.12, .09, .035), segments=26, ring_count=16)


def tally(par, n, w=.030, h=.10, m=None, cols=4, gap=.045, row=.16):
    """Bundles of five scratches; returns the strokes in order (each a curve that can be drawn)."""
    m = m or mat("tl", (.055, .035, .018), .9)
    O = []
    for i in range(n):
        g, j = i // 5, i % 5
        x0, z0 = (g % cols) * (5 * w + gap), -(g // cols) * row
        P = [(x0 + j * w, 0, z0), (x0 + j * w + .004, 0, z0 - h)] if j < 4 else [(x0 - .012, -.002, z0 - .8 * h), (x0 + 3 * w + .014, -.002, z0 - .2 * h)]
        O.append(K.tube("tl", P, .0055, m, par, [.7, 1.1]))
    return O


def bark(loc=(0, 1.2, 0), r=1.25, h=4.4, seed=1):
    """A very thick birch trunk with white bark, near; returns a function (angle, z) -> point on it and its outward direction."""
    m = K.pbr("bk", (.70, .66, .50), .8, bump=.5, bscale=5, col2=(.58, .54, .40), cscale=1.2)
    n, k = 120, 60
    v = []
    f_ = lambda a, z: r * (1 + .035 * math.sin(3 * a + z) + .03 * K.fbm(2 * math.cos(a), 2 * math.sin(a), z * .8 + seed, 4))
    for i in range(n):
        for j in range(k):
            a, z = 2 * PI * i / n, h * j / (k - 1) - .1
            v.append((loc[0] + f_(a, z) * math.cos(a), loc[1] + f_(a, z) * math.sin(a), loc[2] + z))
    K.mesh("bk", v, [(i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + j + 1, i * k + j + 1) for i in range(n) for j in range(k - 1)], m, None)
    q = random.Random(seed)
    dk = mat("bk_d", (.05, .035, .022), .9)
    for i in range(46):
        a, z, l = q.uniform(PI, 2 * PI), q.uniform(.1, h - .2), q.uniform(.03, .16)
        P = [(loc[0] + (f_(a + l * t_, z) + .004) * math.cos(a + l * t_), loc[1] + (f_(a + l * t_, z) + .004) * math.sin(a + l * t_), loc[2] + z) for t_ in np.linspace(-1, 1, 7)]
        K.tube("bk", P, .012, dk, None, [.2, .8, 1, 1, 1, .8, .2])


def s_scratch(S, T):
    """Dark, wind. A steel claw comes into the light of a lantern and scratches a stroke into white bark; another; the fifth across; behind the trunk the sky turns green."""
    h, mv = polar(1, .8, .9)
    bark((.35, 1.3, h(0, 1.3)), 1.15)
    TL = K.empty("tl", (-.30, .15, h(0, 0) + 1.42))
    O = tally(TL, 15, .040, .14, cols=1, row=.20)
    b = X.burghi(wool=True)
    CL, LL, fl = X.candlelamp((-.85, -.20, h(-.8, -.2)), watt=46)
    A.key(.55, (0, .1, 1.2), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        n = 11 + min(3.999, 4 * u * 1.05)
        for i, o in enumerate(O):
            o.data.bevel_factor_end = max(.001, min(1, (n - i) * 1.5)) if i < n else .001
        i, p = int(n), min(1, (n % 1) * 1.5)
        g, j = i // 5, i % 5
        P = Vector((-.30 + j * .04, .13, h(0, 0) + 1.42 - g * .20 - .14 * p)) if j < 4 else Vector((-.31 + .14 * p, .13, h(0, 0) + 1.42 - g * .20 - .11 + .08 * p))
        bu(T, t, lt, b, -.78, .05, 1.05, z=h(-.7, 0), look=(.4, -.1), wide=.3, brow=.3, tilt=.04, arms=(1.0, 2.05 - .25 * p), blink=lt - 1.)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.15, -.95, u), lerp(1.10, 1.25, u)), (lerp(-.35, -.15, u), .15, lerp(1.22, 1.20, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_sun(S, T):
    """Why does the sun not rise? Burghi, wrapped in a blanket, a long brass telescope at one eye, looks for the sun: up, left, right, under his own arm."""
    h, mv = polar(2, .9, 1.)
    b = X.burghi(wool=True)
    TE = K.empty("te", (0, 0, 0))
    for i, (r, l) in enumerate(((.050, .22), (.062, .20), (.076, .18))):
        K.prim("cylinder", "te", X.BRASS() if i % 2 == 0 else X.WALN(), TE, loc=(0, -.10 - .19 * i, 0), rot=(PI / 2, 0, 0), radius=r, depth=l, vertices=44, bevel=.006)
    K.prim("cylinder", "te", K.pbr("teg", (.20, .5, .34), .02, coat=1.), TE, loc=(0, -.575, 0), rot=(PI / 2, 0, 0), radius=.066, depth=.006, vertices=40)
    A.key(.85, (0, .3, 1.3), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        a = .55 * math.sin(lt * 2.6)
        e_ = .25 + .25 * math.sin(lt * 1.9 + 1)
        bu(T, t, lt, b, .05, .45, .10 + a * .7, z=h(0, .4), look=(0, .2), wide=lerp(.6, 1, .5 + .5 * math.sin(lt * 3)), brow=.7, tilt=.06 * math.sin(lt * 4), arms=(2.25, 1.35), blink=9)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world
        TE.location = hd @ Vector((-.13, -.36, .05))
        TE.rotation_euler = (e_, 0, .10 + a * .7)
        cam((lerp(.85, -.35, ease(u)), lerp(-1.95, -1.7, u), lerp(.95, 1.15, u)), (0, .4, lerp(1.35, 1.42, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_alaska(S, T):
    """We are in Alaska. Wide: a white valley, sharp mountains, spruces like a comb, over everything three green curtains; in the middle, small as a match, one lantern and two figures."""
    h = X.wood("snow", "wnight", .7, 23, trees=5, clear=5., near=9., spr=60)
    X.peaks(2, 24, 9.)
    AU = X.Aurora(seed=3, z=9., h=11., w=90)
    SN = X.Fall(260, ((-6, 6), (-2, 9), 6.), seed=3)
    CL, LL, fl = X.candlelamp((.0, 6.0, h(0, 6.)), watt=160, s=1.)
    b = X.burghi(wool=True)
    z = X.ziad((0, 0, 0), 0, cap=True)

    def anim(t, lt, u):
        SN(t, .7, .3)
        AU.set(t, 1.15)
        g = math.sin(lt * 1.5)
        z.location, z.rotation_euler = (-.50, 6.3, h(-.5, 6.3)), (0, 0, .5)
        zi(T, t, z, (.42, -.20, 1.45, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.1, pitch=-.1, brows=.6, blink=9)
        bu(T, t, lt, b, .48, 6.3, -.4, z=h(.5, 6.3), look=(0, .4), wide=.6, brow=.8, tilt=.05 * g, arms=(1., 1.), blink=9)
        cam((lerp(-1.6, .6, ease(u)), lerp(.2, -1.4, u), lerp(1.2, 3.0, ease(u))), (0, 7., lerp(2.2, 3.4, u)), 20, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_rim(S, T):
    """The winter night is long here. Along the edge of the world wanders a small orange glow behind the mountains, from left to right; it lifts one brow of light over the ridge... and sinks again; stars turn above it."""
    h = X.wood("snow", "wnight", .55, 24, trees=4, clear=6., near=10., spr=70)
    X.peaks(5, 22, 6.)
    q = np.random.default_rng(3)
    n = 500
    a0, r0 = q.uniform(0, 6.28, n), 4 + 44 * q.random(n) ** .6
    ST = W.Dots(n, (.86, .92, .74), .9, "sta")
    sz = .03 + .08 * q.random(n) ** 3
    gl = K.pbr("sng", (.9, .4, .05), .5, emit=(1, .42, .05), es=1.6)
    SU = K.prim("uv_sphere", "su", gl, None, radius=1.5, segments=50, ring_count=30)
    SU.visible_shadow = False
    LS = K.light("POINT", (0, 40, 2), 0, (1, .50, .16), 2.)
    m = bpy.data.materials.new("hal")
    m.use_nodes = True
    N_, L_ = m.node_tree.nodes, m.node_tree.links.new
    N_.clear()
    tc, gr, cr, em, tr, mx, ou = (N_.new(k) for k in ("ShaderNodeTexCoord", "ShaderNodeTexGradient", "ShaderNodeValToRGB", "ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial"))
    gr.gradient_type = "SPHERICAL"
    L_(tc.outputs["Object"], gr.inputs[0])
    L_(gr.outputs[0], cr.inputs[0])
    cr.color_ramp.elements[0].color, cr.color_ramp.elements[1].color = (0, 0, 0, 1), (.8, .8, .8, 1)
    em.inputs[0].default_value, em.inputs[1].default_value = (1, .42, .08, 1), .9
    L_(cr.outputs[0], mx.inputs[0])
    L_(tr.outputs[0], mx.inputs[1])
    L_(em.outputs[0], mx.inputs[2])
    L_(mx.outputs[0], ou.inputs[0])
    HA = K.mesh("hal", [(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], [(0, 1, 2, 3)], m, None, smooth=False)
    HA.scale = (17, 1, 8)
    HA.visible_shadow = False

    def anim(t, lt, u):
        a = a0 + .55 * u
        ST.set(np.column_stack([r0 * np.cos(a), np.full(n, 46.), 9 + r0 * np.sin(a)]), sz)
        x = lerp(-15, 15, u)
        z_ = lerp(-1.4, 3.9, math.sin(PI * u) ** 1.4)
        SU.location = (x, 41, z_)
        HA.location = (x, 41.5, z_)
        LS.location, LS.data.energy = (x, 30, 10), 9000 * math.sin(PI * u)
        cam((lerp(.8, -.8, u), -1.2, lerp(1.0, 1.4, u)), (lerp(-2.6, 2.6, u), 20, lerp(4.6, 5.0, u)), 24, roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_cold(S, T):
    """And how cold is it? Burghi's face: icicles on the brass ring of his cap, on his brows; his question comes out as a small cloud that falls to the ground as snow and tinkles."""
    h, mv = polar(4, .9, .9)
    b = X.burghi(wool=True)
    HD = bpy.data.objects["b_head"]
    ic = X.ICE()
    q = random.Random(3)
    for i in range(16):
        a = -2.7 + 2.3 * i / 15
        l = q.uniform(.03, .09)
        K.prim("cone", "ic", ic, HD, loc=(.31 * math.cos(a), .27 * math.sin(a) - .04, .405 - l * .5), rot=(PI, 0, 0), radius1=.016, radius2=.001, depth=l, vertices=8)
    n = 200
    D_ = W.Dots(n, (.86, .94, .78), .35, "br")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(1., (0, .3, 1.4), cool=(.4, 1, .75))
    w2 = T.w(2)

    def anim(t, lt, u):
        mv(t)
        s = math.sin(lt * 27) * .012
        bu(T, t, lt, b, s, .45, .05, z=h(0, .4), look=(.0, lerp(.1, -.35, seg(u, .5, .7))), wide=.8, brow=1, tilt=s * 3, arms=(1.55 + 2 * s, 1.55 - 2 * s), blink=lt - 1.1)
        f = np.clip((t - w2 - .5 * r_[:, 0]) / 1.0, 0, 1)
        bpy.context.view_layer.update()
        mo = HD.matrix_world @ Vector((0, -.34, .10))
        x, y = mo.x + .5 * (r_[:, 1] - .5) * (.2 + f), mo.y - .45 * f
        D_.set(np.column_stack([x, y, mo.z + .10 * (r_[:, 2] - .5) * (.3 + f) + .06 * f - 1.1 * f ** 3]), (.004 + .010 * r_[:, 3]) * (f > 0) + 1e-6)
        cam((lerp(-.55, .25, ease(u)), lerp(-1.30, -1.05, u), lerp(1.45, 1.38, u)), (0, .3, lerp(1.40, 1.30, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_minus(S, T):
    """Eighteen... below zero. A thermometer as high as a tree stands in the snow; its amber column falls, falls, past a lantern on the scale, and stops; Ziad stands beside it; the digits 18 with a minus freeze out of the ice."""
    h, mv = polar(5, .85, 1.1, near=5.5)
    z = X.ziad((0, 0, 0), 0, cap=True)
    TH = K.empty("th", (.55, 1.05, h(.5, 1.)))
    K.prim("cube", "th", X.WALN(), TH, loc=(0, .06, 1.45), scale=(.30, .05, 1.42), size=2, bevel=.05)
    gl = K.pbr("thg", (.8, .92, .74), .03, coat=1., alpha=.16)
    K.prim("cylinder", "th", gl, TH, loc=(0, -.05, 1.60), radius=.060, depth=2.25, vertices=40)
    am = K.pbr("tha", (.74, .22, .012), .12, coat=1., emit=(1, .24, .01), es=.35)
    K.prim("uv_sphere", "th", am, TH, loc=(0, -.05, .42), radius=.135, segments=44, ring_count=28)
    CO = K.prim("cylinder", "th", am, TH, loc=(0, -.05, .5), radius=.046, depth=1., vertices=36)
    for i in range(23):
        K.prim("cube", "th", X.CREAM(), TH, loc=(.135, .0, .62 + .09 * i), scale=(.055 if i % 5 == 0 else .030, .006, .005), size=2)
    DG = K.empty("dg", (0, 0, 0))
    ic = K.pbr("dgi", (.56, .82, .62), .08, coat=1., bump=.3, bscale=5, emit=(.3, .8, .45), es=.16)
    V.digits("18", ic, .95, .09, .03, DG, (.0, 0, 0))
    K.prim("cube", "dg", ic, DG, loc=(-.62, 0, .32), scale=(.16, .10, .05), size=2, bevel=.02)
    A.key(.95, (0, .5, 1.4), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(u, .0, .55))
        l = lerp(2.0, .38, k) + .03 * math.sin(20 * u) * math.exp(-9 * max(0, u - .55)) * (u > .55)
        CO.scale.z = l
        CO.location.z = .5 + l / 2
        q = ease(seg(u, .48, .70))
        DG.location, DG.scale = (-.58, 1.5, h(-.5, 1.5) + lerp(-.8, 1.72, q)), (1, 1, 1)
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (-.42, .35, h(-.4, .3)), (0, 0, .35)
        zi(T, t, z, (lerp(.30, .42, k), -.22, lerp(1.60, 1.12, k), .1, .3), (-.24, -.30, 1.10 + .01 * g, .1, .5), 1, yaw=.30, pitch=lerp(-.10, .05, k), brows=.5, blink=lt - 1.)
        cam((lerp(-.9, .35, ease(u)), lerp(-2.7, -2.4, u), lerp(1.0, 1.3, u)), (lerp(.05, .0, u), .8, lerp(1.45, 1.40, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_cake(S, T):
    """The cake has frozen! On the tree stump the three tiers in armour of ice; Burghi's spoon bends into a corkscrew on it; the whole cake slides over the stump like a curling stone."""
    h, mv = polar(6, .95, .9)
    b = X.burghi(wool=True)
    K.prim("cylinder", "st", X.WALN(), None, loc=(.45, .15, h(.4, .1) + .33), radius=.42, depth=.70, vertices=70, bevel=.02)
    CK = X.cake((0, 0, 0), 1.0, frost=1)
    ic = X.ICE()
    for i in range(18):
        a = i * .349
        K.prim("cone", "ic", ic, CK, loc=(.268 * math.cos(a), .268 * math.sin(a), -.03), rot=(PI, 0, 0), radius1=.016, radius2=.001, depth=.05 + .07 * ((i * 7) % 5) / 5, vertices=8)
    SP = K.tube("sp", [(0, 0, 0)] * 9, .012, X.STEEL(), None)
    SB = K.prim("uv_sphere", "sp", X.STEEL(), None, scale=(.045, .015, .06), segments=26, ring_count=16)
    A.key(1.05, (0, .2, 1.1), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(u, .25, .55))
        s = math.sin(lt * 26) * .015 * seg(u, .2, .3) * (1 - seg(u, .55, .6))
        CK.location = (.45 + .10 * k + s, .15, h(.4, .1) + .685)
        bu(T, t, lt, b, -.38, .42, .35, z=h(-.3, .4), look=(.55, -.15), wide=lerp(.5, 1.05, k), brow=lerp(.3, 1, k), tilt=.04 + 2 * s, arms=(1.2, 1.55 + .1 * k), blink=9)
        bpy.context.view_layer.update()
        p0 = claw(1) + Vector((.02, -.05, .03))
        p1 = Vector((CK.location.x - .20, .02, CK.location.z + .22))
        d = p1 - p0
        P = [p0 + d * f + Vector((0, .07 * k * math.sin(4 * PI * f) * math.sin(PI * f), .07 * k * math.cos(4 * PI * f) * math.sin(PI * f))) for f in np.linspace(0, 1, 9)]
        A.pts(SP, [tuple(p) for p in P])
        SB.location, SB.rotation_euler = P[-1], (0, 1.1, 0)
        cam((lerp(-.7, .45, ease(u)), lerp(-1.75, -1.5, u), lerp(1.20, 1.15, u)), (lerp(-.05, .20, u), .3, lerp(1.05, 1.0, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_knee(S, T):
    """And the bolt in my knee has frozen! Below: his one wheel in a block of ice; he pulls: crack, crack; the whole Burghi tips stiff as a board to the side, and stands there at an angle."""
    h, mv = polar(7, .95, .9)
    b = X.burghi(wool=True)
    ic = K.pbr("blk", (.50, .78, .62), .06, coat=1., bump=.4, bscale=5, alpha=.45, emit=(.2, .5, .35), es=.05)
    BL = K.prim("cube", "blk", ic, None, scale=(.24, .24, .17), size=2, bevel=.04)
    A.key(1., (0, .3, .9), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        k = seg(u, .45, .60)
        a = .42 * (1 - math.cos(PI * k)) / 2 * (1 + .12 * math.sin(26 * (u - .6)) * math.exp(-10 * max(0, u - .6)) * (u > .6))
        s = math.sin(lt * 24) * .03 * (u < .45)
        bu(T, t, lt, b, .05, .35, -.1, z=h(0, .3) + .02, look=(lerp(.1, .5, k), lerp(-.5, .1, k)), wide=lerp(.7, 1.1, k), brow=lerp(-.5, 1, k), tilt=s, arms=(1.6 - .5 * k, 1.6 + .4 * k), blink=9)
        b.rotation_euler.y = a + s
        BL.location, BL.rotation_euler = (.05, .35, h(0, .3) + .17), (0, (a + s) * .9, 0)
        cam((lerp(.65, -.25, ease(u)), lerp(-1.8, -2.1, u), lerp(.40, .95, ease(u))), (lerp(.0, .15, u), .3, lerp(.42, .88, ease(seg(u, .1, .7)))), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def tongue(b):
    """An orange tongue: a curve from the mouth to a point."""
    return K.tube("tg", [(0, 0, 0)] * 5, .040, K.pbr("tng", (.66, .17, .03), .35, coat=.8, sss=.1), None, [1.1, 1.1, 1.05, 1.15, 1.2])


def s_dont(S, T):
    """Do not touch the lantern with your tongue! Ziad turns, one hand out; the camera goes on past him: too late."""
    h, mv = polar(8, .95, .9)
    b = X.burghi(wool=True)
    z = X.ziad((0, 0, 0), 0, cap=True)
    CL, LL, fl = X.candlelamp((.98, .0, h(1., .0) + .98), watt=30, s=1.2)
    K.tube("pt", [(.98, .0, h(1, 0)), (.98, .0, h(1, 0) + .98)], .035, X.WALN(), None)
    K.prim("cylinder", "pt", X.WALN(), None, loc=(.98, .0, h(1, 0) + .97), radius=.12, depth=.03, vertices=40)
    TG = tongue(b)
    A.key(1., (0, .2, 1.3), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(u, .10, .38))
        z.location, z.rotation_euler = (-.52, .25, h(-.5, .2)), (0, 0, lerp(-.3, .55, k))
        zi(T, t, z, (lerp(.28, .50, k), lerp(-.26, -.36, k), lerp(1.05, 1.36, k), .0, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(0, .3, k), pitch=.02, brows=1, blink=lt - .6)
        q = ease(seg(u, .35, .62))
        bu(T, t, lt, b, .40, .35, .75, z=h(.4, .3), look=(.3, -.2), wide=.6 + .4 * seg(u, .62, .7), brow=lerp(.2, 1, q), tilt=.03, arms=(1.0, 1.1), blink=9)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world
        p0 = hd @ Vector((0, -.25, .105))
        p1 = Vector((.92, -.06, h(1, 0) + 1.14))
        p1 = p0.lerp(p1, max(.10, q))
        A.pts(TG, [tuple(p0.lerp(p1, f) + Vector((0, 0, -.05 * math.sin(PI * f)))) for f in np.linspace(0, 1, 5)])
        cam((lerp(-.9, .75, ease(u)), lerp(-1.8, -1.55, u), lerp(1.30, 1.25, u)), (lerp(-.25, .45, ease(u)), .2, lerp(1.28, 1.24, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_late(S, T):
    """The advice came late... Burghi, tongue frozen to the brass of the lantern, speaks sideways, eyes to the camera; he pulls: the tongue gets long as rubber, snaps him back with a clang."""
    h, mv = polar(9, .95, .9)
    b = X.burghi(wool=True)
    CL, LL, fl = X.candlelamp((-.52, -.02, h(-.5, .0) + 1.0), watt=30, s=1.2)
    K.tube("pt", [(-.52, -.02, h(-.5, 0)), (-.52, -.02, h(-.5, 0) + 1.0)], .035, X.WALN(), None)
    TG = tongue(b)
    A.key(1.05, (0, .2, 1.3), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(u, .45, .75)) * (1 - seg(u, .80, .84) ** 2)
        s = math.sin(lt * 30) * .02 * k
        bo = .06 * math.sin(38 * (u - .84)) * math.exp(-16 * max(0, u - .84)) * (u > .84)
        bu(T, t, lt, b, .18 + .42 * k + bo, .38, -.62, z=h(.2, .3), look=(lerp(.55, .1, k), .15), wide=.9, brow=lerp(.9, -.3, k), tilt=lerp(.02, .15, k) + s, arms=(1.1 + .6 * k, 1.1 + .6 * k), blink=lt - 1.2)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world
        p0, p1 = hd @ Vector((0, -.25, .105)), Vector((-.44, -.08, h(-.5, 0) + 1.18))
        A.pts(TG, [tuple(p0.lerp(p1, f) + Vector((0, 0, -.06 * (1 - k) * math.sin(PI * f)))) for f in np.linspace(0, 1, 5)])
        CL.rotation_euler = (0, .10 * k + bo, 0)
        cam((lerp(.6, -.25, ease(u)), lerp(-1.6, -1.45, u), lerp(1.35, 1.25, u)), (lerp(.0, .08, u), .2, lerp(1.25, 1.24, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_calm(S, T):
    """And he under the leaves does not complain. The camera sinks through the snow, through the leaves, into the small hollow below: there he sits, white, the bow tie straight, a smile."""
    h, mv = polar(10, .9, .9)
    c = (0, .35)
    q = random.Random(4)
    for i in range(90):
        a, r = q.uniform(-.15, PI + .15), q.uniform(.40, .74)
        x, z_ = .95 * r * math.cos(a), r * abs(math.sin(a)) * .72
        X.leaf(None, (x, .35 + q.uniform(-.10, .5), h(0, .3) + .02 + z_), q.uniform(.09, .14), (0, 1, 3, 4)[i % 4], rot=(q.uniform(-.4, .4), -.9 * x, a), seed=i)
    P = [(.80 * math.cos(a), .48, h(0, .3) - .04 + .64 * math.sin(a)) for a in np.linspace(-.05, PI + .05, 17)]
    o = K.tube("hs", P, .155, X.SNOWM(), None, [1.5, 1.35, 1.2, 1.1, 1.0, 1.05, .95, 1.05, 1.0, 1.1, .95, 1.0, 1.1, 1.05, 1.2, 1.4, 1.5])
    for i in range(9):
        a = .35 + (PI - .7) * i / 8
        K.prim("uv_sphere", "hs", X.SNOWM(), None, loc=(.72 * math.cos(a), .75, h(0, .3) + .60 * math.sin(a)), scale=(.34, .42, .16), rot=(0, -.8 * math.cos(a), 0), segments=40, ring_count=24)
    F = X.Frog((.02, .20, h(0, .2)), .25, .85)
    K.light("POINT", (-.30, -.10, h(0, 0) + .40), 5, (1, .72, .36), .06)
    A.key(.75, (0, .2, .5), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        F.set(ice=1)
        k = ease(seg(u, .0, .75))
        cam((lerp(-.7, .12, k), lerp(-1.9, -.95, k), lerp(1.15, .34, k)), (0, .25, lerp(.55, .20, k)), 25, roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_days(S, T):
    """How many days does he stay like this? Burghi before the great trunk: the scratches go all round it, up, down, over his own belly; he has to count from the start again."""
    h, mv = polar(11, .95, .9)
    bark((.50, 1.75, h(0, 1.7)), 1.25)
    b = X.burghi(wool=True)
    TL = K.empty("tl", (-.35, .47, h(0, .4) + 1.95))
    tally(TL, 105, .034, .13, cols=5, gap=.05, row=.19)
    TB = K.empty("tb", (-.10, -.235, .10), bpy.data.objects["b_body"])
    tally(TB, 10, .018, .07, cols=2, gap=.02, row=.1)
    CL, LL, fl = X.candlelamp((-.75, .0, h(-.7, 0)), watt=36)
    A.key(.95, (0, .3, 1.2), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(u, .3, .5))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.42, .10, lerp(.75, .05, k), z=h(-.4, .1), look=(lerp(.4, .0, k), lerp(.4, .0, k)), wide=.7, brow=.9, tilt=.06 * s, arms=(1.2, lerp(2.2 + .1 * s, 1.6, k)), blink=lt - 1.3)
        cam((lerp(.75, -.10, ease(u)), lerp(-1.9, -1.65, u), lerp(1.45, 1.25, u)), (lerp(.05, -.05, u), .3, lerp(1.30, 1.25, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_watch(S, T):
    """The scientists watched frogs here. A small station in the snow: a warm window, a woman in a thick jacket reads a thermometer cable that leads into a leaf heap; behind it many small flags in the snow, each over a sleeping frog."""
    h, mv = polar(12, .85, 1.1, near=6.5)
    q = random.Random(3)
    wd = K.pbr("sta", (.36, .16, .045), .75, bump=.7, bscale=6, col2=(.26, .11, .03), cscale=1.5)
    HT = K.empty("ht", (1.55, 2.6, h(1.5, 2.6)))
    HT.rotation_euler.z = -.30
    K.prim("cube", "ht", wd, HT, loc=(0, 0, .85), scale=(1.0, .8, .90), size=2)
    for s in (-1, 1):
        K.prim("cube", "ht", X.SNOWM(), HT, loc=(s * .60, 0, 2.08), rot=(0, s * .62, 0), scale=(.80, .98, .09), size=2, bevel=.05)
    K.mesh("ht", [(-1, -.8, 1.75), (1, -.8, 1.75), (0, -.8, 2.45)], [(0, 1, 2)], wd, HT, smooth=False)
    K.prim("cube", "ht", K.pbr("wng", (.9, .5, .1), .3, emit=(1, .48, .09), es=.9), HT, loc=(-.35, -.81, 1.05), scale=(.27, .012, .25), size=2)
    for v in ((.27, .012), (.012, .25)):
        K.prim("cube", "ht", X.WALN(), HT, loc=(-.35, -.83, 1.05), scale=(v[0], .012, v[1]), size=2)
    K.light("AREA", (1.0, 1.2, h(1, 1.2) + 1.0), 45, (1, .60, .22), .4, (.2, .0, .2))
    WM = A.Man((-.55, .55, h(-.5, .5)), .35, (.60, .24, .03), hat="ear", beard=None, skin=(.52, .29, .17), pants=(.07, .16, .14))
    WM.arm(-1, (-.26, -.30, 1.02))
    WM.arm(1, (.16, -.36, 1.00))
    WM.look(.2, -.4)
    WM.H.rotation_euler = (.22, 0, .1)
    FL = []
    for i in range(18):
        x, y = -2.4 + .52 * (i % 9) + .2 * (i // 9), 1.4 + 1.3 * (i // 9) + .2 * math.sin(i * 2.)
        if x > .5 and y > 1.6:
            continue
        E = K.empty("fg", (x, y, h(x, y)))
        K.tube("fg", [(0, 0, 0), (0, 0, .62)], .011, X.WALN(), E)
        o = K.mesh("fg", [(0, 0, .60), (.22, 0, .53), (0, 0, .46)], [(0, 1, 2)], mat("fgo", (.86, .33, .03), .7), E, smooth=False)
        K.prim("uv_sphere", "fg", X.SNOWM(), E, loc=(.12, -.05, .03), scale=(.22, .18, .10), segments=26, ring_count=16)
        FL.append((E, i))
    heap((.30, .05), h, 5, 46)
    K.tube("cb", [(.30, -.05, h(.3, 0) + .14), (.10, -.25, h(0, -.2) + .02), (-.20, -.10, h(-.2, 0) + .03), (-.32, .22, h(-.3, .2) + .9)], .010, X.INK(), None)
    A.key(.95, (0, .3, 1.), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        for E, i in FL:
            E.rotation_euler = (0, .05 * math.sin(lt * 3 + i), .3 * math.sin(lt * 2 + i))
        cam((lerp(-1.3, .25, ease(u)), lerp(-2.0, -2.3, u), lerp(.80, 1.45, u)), (lerp(-.1, .1, u), .9, lerp(.85, .95, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_count(S, T):
    """Two hundred days... and eighteen! The clearing in quick time: moon after moon runs over it, snow grows and shrinks; the heap of leaves in the middle does not change; from the snow rise the digits: 200, and then 218."""
    h, mv = polar(13, .85, 0, near=6.)
    heap((0, .55), h, 6, 60)
    m = K.pbr("moo", (.80, .84, .66), .8, emit=(.8, .9, .6), es=.75, bump=.6, bscale=3)
    MO = K.prim("uv_sphere", "mo", m, None, radius=1.0, segments=44, ring_count=28)
    LM = K.light("SUN", (0, 0, 9), 0, (.66, 1, .78), .05, (0, 0, 0))
    ic = K.pbr("dgi", (.56, .82, .62), .08, coat=1., bump=.3, bscale=5, emit=(.3, .8, .45), es=.16)
    D1, D2 = V.digits("200", ic, 1.25, .11, .03, None, (0, 1.9, -3)), V.digits("218", ic, 1.25, .11, .03, None, (0, 1.9, -3))
    A.key(.7, (0, .5, .9), cool=(.4, 1, .75))
    X0 = T.w(9) + (T.we(9) - T.w(9)) * .78

    def anim(t, lt, u):
        mv(t * 4)
        p = (lt * 1.5) % 1
        a = PI * p
        MO.location = (-19 * math.cos(a), 30, 3 + 12 * math.sin(a))
        LM.data.energy = 1.5 * math.sin(a)
        LM.rotation_euler = (.7, -1.0 * math.cos(a), 0)
        k = ease(seg(u, .02, .30))
        q = seg(t, X0 - .05, X0 + .18)
        zd = h(0, 1.9) + lerp(-1.2, -.02, k)
        D1.location, D1.rotation_euler = (0, 1.9, zd if q < .5 else -5), (PI / 2, 0, PI * .5 * min(1, q * 2))
        D2.location, D2.rotation_euler = (0, 1.9, zd if q >= .5 else -5), (PI / 2, 0, -PI * .5 * (1 - min(1, max(0, q * 2 - 1))))
        cam((lerp(-.85, .55, ease(u)), lerp(-2.4, -2.1, u), lerp(.75, 1.05, u)), (0, 1.0, lerp(.80, .88, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_all(S, T):
    """And how many of them survived? All of them survived! A row of leaf heaps with flags; the camera runs along; from heap after heap a frog pops up, eyes gold, one after the other, eighteen... and the last one winks."""
    h = X.wood("bare", "spring", 1., 31, trees=10, clear=2.6, near=4.6)
    q = random.Random(3)
    n = 9
    P = [(-2.0 + .5 * i, .30 + .16 * (i % 2)) for i in range(n)]
    F = [X.Frog((x, y, h(x, y)), .2 * math.sin(i * 2.), .58 + .06 * (i % 3), bow=False, simple=True, dark=i) for i, (x, y) in enumerate(P)]
    for i, (x, y) in enumerate(P):
        for j in range(14):
            a, r = q.uniform(0, 6.28), q.uniform(.12, .24)
            X.leaf(None, (x + r * math.cos(a), y + .8 * r * math.sin(a), h(x, y) + .03 + .05 * q.random()), .085, (0, 1, 3, 4)[j % 4], rot=(-.5 * math.sin(a), .5 * math.cos(a), a), seed=j)
        K.tube("fg", [(x + .12, y + .28, h(x, y)), (x + .12, y + .28, h(x, y) + .60)], .010, X.WALN(), None)
        K.mesh("fg", [(x + .12, y + .28, h(x, y) + .58), (x + .32, y + .28, h(x, y) + .51), (x + .12, y + .28, h(x, y) + .44)], [(0, 1, 2)], mat("fgo", (.86, .33, .03), .7), None, smooth=False)
    LP = [X.leaf(None, (0, 0, 0), .15, (1, 0, 3)[i % 3], seed=i) for i in range(n)]
    w11 = T.w(11)
    A.key(.95, (0, .3, .6))

    def anim(t, lt, u):
        for i, f_ in enumerate(F):
            t0 = w11 - .25 + .13 * i
            k = seg(t, t0, t0 + .28)
            f_.E.location.z = h(*P[i]) + lerp(-.16, 0, ease(k)) + .16 * math.sin(PI * seg(t, t0 + .02, t0 + .42))
            f_.set(ice=1 - (k > .3), breathe=lt * 6 + i, look=(.25 * math.sin(lt * 2 + i), .1), lid=1 if i == n - 1 and .90 < u < .95 else 0)
            LP[i].location = (P[i][0] + .05 - .35 * k, P[i][1] + .04 + .1 * k, h(*P[i]) + .11 + .5 * math.sin(PI * k * .9) + .04 * (1 - k))
            LP[i].rotation_euler = (4 * k, 2 * k, i)
        x = lerp(-1.6, 1.3, ease(seg(t, w11 - .5, w11 + 1.5)))
        cam((x - .35, lerp(-1.6, -1.35, u), lerp(.80, .60, u)), (x + .10, .35, .28), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hope(S, T):
    """All?! Then I shall not lose hope. Burghi straightens, creak, ice falls from him; he puts his cap right and rolls the frozen lantern to the leaf heap."""
    h, mv = polar(14, .95, .9)
    heap((.62, .15), h, 7, 50)
    b = X.burghi(wool=True)
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=0)
    fl.hide_render = True
    n = 160
    D_ = W.Dots(n, (.80, .94, .78), .4, "ic")
    r_ = np.random.default_rng(3).random((n, 5))
    A.key(1., (0, .2, 1.2), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(u, .06, .30))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.28, .32, lerp(-.1, .35, seg(u, .4, .6)), z=h(-.2, .3) - .06 * (1 - k), look=(lerp(0, .4, seg(u, .4, .6)), .0), wide=lerp(1.1, .6, k), brow=1, tilt=lerp(.22, 0, k) + .03 * s, arms=(lerp(1.0, 1.4, k), lerp(1.0, 1.65, k)), blink=lt - 1.4)
        bpy.context.view_layer.update()
        CL.location = claw(1) + Vector((.02, -.05, -.36))
        CL.rotation_euler = (0, .12 * s, 0)
        f = np.clip((u - .08 - .10 * r_[:, 0]) / .30, 0, 1)
        a = 6.28 * r_[:, 1]
        D_.set(np.column_stack([-.28 + (.30 + .5 * f * r_[:, 4]) * np.cos(a), .32 + (.25 + .4 * f) * np.sin(a), h(0, .3) + (.3 + 1.5 * r_[:, 2]) * (1 - f * f) + .02]), (.006 + .016 * r_[:, 3]) * (f > 0) + 1e-6)
        cam((lerp(-.8, .3, ease(u)), lerp(-1.8, -1.6, u), lerp(1.25, 1.10, u)), (lerp(-.2, .08, u), .3, lerp(1.12, 1.02, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_match(S, T):
    """I shall light a lantern, and wait with him. Near: a match flares, amber on frost; it goes to the wick; the small flame stands up; the leaf heap, Burghi's face and one white eye under the leaves turn gold."""
    h, mv = polar(15, .75, .9)
    heap((.38, .10), h, 8, 56, snow=False)
    F = X.Frog((.16, -.12, h(.1, -.1) - .02), -.2, .60)
    b = X.burghi(wool=True)
    CL, LL, fl = X.candlelamp((-.30, -.22, h(-.3, -.2)), watt=0, s=1.05)
    MT = K.empty("mt", (0, 0, 0))
    K.tube("mt", [(0, 0, 0), (0, 0, .16)], .006, mat("mt_w", (.50, .33, .13), .8), MT)
    FM = K.prim("uv_sphere", "mt", K.pbr("mt_f", (1, .5, .08), .4, emit=(1, .50, .07), es=4.), MT, loc=(0, 0, .185), scale=(.014, .014, .034), segments=20, ring_count=14)
    LM = K.light("POINT", (0, 0, .20), 0, (1, .60, .22), .02, None, MT)
    A.key(.42, (0, .0, .6), cool=(.4, 1, .75))

    def anim(t, lt, u):
        mv(t)
        F.set(ice=1)
        a = ease(seg(u, .10, .20))
        c = ease(seg(u, .50, .64))
        fk = 1 + .12 * math.sin(lt * 23)
        bu(T, t, lt, b, -.55, .42, .55, z=h(-.5, .4) - .52, look=(.35, -.35), wide=.4, brow=.9, tilt=.05, arms=(1.1, lerp(1.45, 1.15, seg(u, .25, .5))), blink=lt - 1.6)
        bpy.context.view_layer.update()
        p0 = claw(1) + Vector((.02, -.05, .02))
        p1 = Vector((-.26, -.22, h(-.3, -.2) + .02))
        MT.location = p0.lerp(p1, ease(seg(u, .25, .50)) * (1 - ease(seg(u, .66, .8))))
        MT.rotation_euler = (.1, .35, 0)
        off = seg(u, .74, .78)
        FM.scale = (.014 * a * (1 - off) + 1e-4, .014 * a * (1 - off) + 1e-4, .034 * a * fk * (1 - off) + 1e-4)
        LM.data.energy = 14 * a * fk * (1 - off)
        fl.scale = (.011 * max(.01, c), .011 * max(.01, c), .028 * max(.01, c) * fk)
        LL.data.energy = 34 * c * fk
        cam((lerp(.75, .05, ease(u)), lerp(-1.55, -1.30, u), lerp(.60, .52, u)), (lerp(-.10, -.02, u), .05, lerp(.42, .38, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_sky(S, T):
    """The green sky sings. From behind: Burghi beside the leaf heap, Ziad lays a blanket round him and sits down too; one small amber point under an ocean of green light; the camera climbs."""
    h = X.wood("snow", "wnight", .6, 33, trees=6, clear=3.4, near=7., spr=60)
    X.peaks(3, 24, 7.)
    AU = X.Aurora(seed=6, z=7., h=12., w=100)
    heap((0, .85), h, 9, 50)
    b = X.burghi(wool=True)
    z = X.ziad((0, 0, 0), 0, cap=True)
    CL, LL, fl = X.candlelamp((-.05, .45, h(0, .4)), watt=60)
    SN = X.Fall(160, ((-5, 5), (-2, 8), 5.), seed=5)

    def anim(t, lt, u):
        AU.set(t, lerp(.9, 1.4, u))
        SN(t, .6, .2)
        LL.data.energy = 60 * (1 + .08 * math.sin(lt * 19))
        bu(T, t, lt, b, .55, .75, PI + .35, z=h(.5, .7) - .5, look=(0, .5), wide=.4, brow=.7, tilt=.06 * math.sin(lt * 1.2), arms=(.8, .8), blink=9)
        z.location, z.rotation_euler = (-.60, .75, h(-.6, .7) - .42), (0, 0, PI - .35)
        zi(T, t, z, (.24, -.26, 1.04, .2, .3), (-.24, -.26, 1.04, .2, .3), 1, yaw=-.1, pitch=-.22, brows=.6, blink=9)
        cam((lerp(.55, -.1, u), lerp(-1.7, -2.8, ease(u)), lerp(.70, 1.7, ease(u))), (0, 4., lerp(1.3, 3.4, ease(u))), 20, roll=lerp(-.04, .03, u))
        return {}
    return anim
