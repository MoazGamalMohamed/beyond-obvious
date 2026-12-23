"""FILM 17, scene 4: the red dancer.

Lines: (a gramophone; a curtain; a very small red dancer bows) 0 B you! where were you on the night of the bleeding? | 1 Z she does not speak, doctor | 2 B her silence is a confession! | 3 Z listen: some algae really do paint the snow red | 4 B you see? we have caught her! |
5 Z but the water here comes out clear, without a colour! | 6 B clear? and where does it become red? | 7 Z it turns red when it touches the air | 8 B blood that waits until it is out... and then turns red?! | 9 Z exactly; now what turns red in the air? think of something near you | (squeak; a red crumb falls) 10 B Ziad... why do you look at my elbow?
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Scientific American"), (5, 5, "Johns Hopkins 2023"), (7, 7, "CBS 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_stage)), dict(t0=w(0) - .3, f=live(s_you)), dict(t0=w(1) - .3, f=live(s_wink)), dict(t0=w(2) - .3, f=live(s_cuffs)), dict(t0=w(3) - .3, f=live(s_snow)), dict(t0=w(4) - .3, f=live(s_net)), dict(t0=w(5) - .3, f=live(s_clear)),
            dict(t0=w(6) - .3, f=live(s_where)), dict(t0=w(7) - .3, f=live(s_air)), dict(t0=w(8) - .3, f=live(s_waits)), dict(t0=w(9) - .3, f=live(s_think)), dict(t0=e(9) + .1, f=live(s_crumb)), dict(t0=w(10) - .3, f=live(s_elbow))]


class Dancer:
    """A red alga as a prima ballerina: a glossy red ball, two long whips as arms, a skirt of thin red leaves, a feather, huge lashes. About 1.1 tall. pose(t, k) dances."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("dn", loc)
        E.scale = (s,) * 3
        m = R.mat("dnr", (.52, .020, .006), .16, coat=1., bump=.12, bscale=9, sss=.1)
        B = self.B = K.empty("dnb", (0, 0, .78), E)
        K.prim("uv_sphere", "dn", m, B, radius=.24, segments=70, ring_count=40)
        K.prim("uv_sphere", "dn", R.mat("dng", (.05, .30, .08), .3, coat=1.), B, loc=(.10, -.19, -.10), radius=.05, segments=24, ring_count=14)
        n, k = 120, 10
        v = []
        for j in range(k):
            q = j / (k - 1)
            for i in range(n):
                a = 2 * PI * i / n
                r = .17 + .42 * q
                v.append((r * math.cos(a), r * math.sin(a), -.16 - .04 * q + .07 * q * math.sin(11 * a)))
        K.mesh("tu", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], R.mat("dnt", (.66, .10, .012), .5, sss=.2), B).modifiers.new("t", "SOLIDIFY").thickness = .008
        self.L = []
        for s_ in (-1, 1):
            e = K.empty("dne", (s_ * .085, -.205, .06), B)
            K.prim("uv_sphere", "dn", M.CREAM(), e, scale=(.060, .035, .075), segments=36, ring_count=22)
            p = K.prim("uv_sphere", "dn", M.BLACK(), e, loc=(0, -.028, 0), scale=(.030, .014, .038), segments=26, ring_count=16)
            for i in range(4):
                K.tube("ls", [(s_ * (-.02 + .025 * i), -.02, .062), (s_ * (-.03 + .042 * i), -.045, .105)], .006, M.BLACK(), e)
            self.L.append((e, p))
        K.prim("uv_sphere", "dn", M.BLACK(), B, loc=(0, -.232, -.055), scale=(.028, .010, .012), segments=20, ring_count=12)
        K.tube("fe", [(.02, 0, .22), (.10, .02, .38), (.02, .03, .52), (-.12, .03, .56)], .020, M.YEL(), B, [.6, 1.3, 1.1, .2])
        self.W = [K.tube("wh", [(0, 0, 0)] * 6, .022, m, E, [1.3, 1.1, 1, .8, .6, .3]) for _ in range(2)]
        self.G = [K.tube("lg", [(0, 0, 0)] * 4, .026, m, E, [1.2, 1, .8, .7]) for _ in range(2)]

    def pose(self, t, k=1., spin=0., look=(0, 0), lid=1., bow=0.):
        s = math.sin(t * 3)
        z = .78 + .05 * k * abs(math.sin(t * 6)) - .16 * bow
        self.B.location, self.B.rotation_euler = (0, -.10 * bow, z), (.75 * bow, .10 * s * k, spin)
        for i, (c, sd) in enumerate(zip(self.W, (-1, 1))):
            for j, p in enumerate(c.data.splines[0].bezier_points):
                q = j / 5
                up = .55 * k * math.sin(t * 3 + sd) + .25 - .75 * bow
                x, y = sd * (.20 + .52 * q), -.04 - .10 * q
                p.co = (x * math.cos(spin) - y * math.sin(spin), x * math.sin(spin) + y * math.cos(spin), z + .02 + up * q ** 1.4 + .06 * math.sin(q * 6 - t * 7) * q)
        for i, (c, sd) in enumerate(zip(self.G, (-1, 1))):
            f = .5 * k * max(0, math.sin(t * 3 + (sd > 0) * PI))
            for p, v in zip(c.data.splines[0].bezier_points, ((sd * .07, 0, z - .18), (sd * (.09 + .15 * f), -.05 * f, z * .55), (sd * (.07 + .35 * f), -.10 * f, .22 + .25 * f), (sd * (.06 + .52 * f), -.14 * f, .02 + .40 * f))):
                p.co = v
        for e, p in self.L:
            e.scale.z = lid
            p.location = (look[0] * .022, -.028, look[1] * .026)


def theatre(k=1.):
    """A stage inside a drop of water: a round golden arch, green velvet, foot lamps like bubbles; all round it the wall of the drop. Returns (tick, curtain(q))."""
    K.world((.020, .032, .018), 1)
    K.prim("cylinder", "sg", M.WOOD(), None, loc=(0, .8, -.06), radius=2.6, depth=.12, vertices=100, bevel=.02)
    H_.gradient((0, 7, -3), (26, 12), [(0, (.01, .05, .025)), (.45, (.05, .20, .09)), (.62, (.24, .22, .05)), (1, (.02, .09, .05))], .9)
    K.prim("torus", "ar", M.BRASS(), None, loc=(0, .1, .95), rot=(PI / 2, 0, 0), major_radius=2.15, minor_radius=.09, major_segments=120)
    for i in range(26):
        a = 2 * PI * i / 26
        K.prim("uv_sphere", "ar", M.AMBER(3.), None, loc=(2.15 * math.cos(a), 0, .95 + 2.15 * math.sin(a)), radius=.045, segments=16, ring_count=10)
    for i in range(9):
        x = -1.3 + .325 * i
        K.prim("uv_sphere", "ft", M.AMBER(3.5), None, loc=(x, -1.25 - .0 * x, .05), radius=.06, segments=20, ring_count=12)
    K.light("AREA", (0, -1.7, .30), 60 * k, (1, .70, .30), 1.4, (0, .4, 1.1)).visible_glossy = False
    sp = K.light("SPOT", (-1.8, -3.4, 3.8), 700 * k, (1, .82, .50), .05, (0, .3, .7), None, 24, .3)
    K.light("AREA", (2.5, -1.8, 2.6), 70 * k, (.40, 1, .62), 1.4, (0, .5, 1.)).visible_glossy = False
    n, m = 80, 10
    CU = [K.mesh("cu", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], R.mat("vlv", (.035, .20, .085), .8, bump=.3, bscale=70, sss=.05), None) for _ in range(2)]

    def curtain(q, t=0.):
        for o, s in zip(CU, (-1, 1)):
            v = []
            for j in range(n):
                a = j / (n - 1)
                x = s * lerp(lerp(.0, 1.45, q), 2.3, a)
                y = .62 + .085 * math.sin(a * 60 * 1.0) + .02 * math.sin(t * 2 + a * 9)
                for i in range(m):
                    h = i / (m - 1)
                    v.append((x + s * .45 * q * math.sin(PI * h) * (1 - a) * .8, y, lerp(.0, 3.2, h)))
            o.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
            o.data.update()
    bb = Q.bubbles(40, ((-2.6, 2.6), (.9, 4.0), (-.2, 3.4)), 3, .3)
    return bb, curtain, sp


def s_stage(S, T):
    """The camera falls into a drop of water on a glass: in it is a round theatre with gold lamps; a horn plays; the green curtain flies open; a small red ball in a skirt bows down to the boards."""
    tk, cu, sp = theatre()
    d = Dancer((0, .1, 0), 1.15)

    def anim(t, lt, u):
        tk(t)
        cu(ease(seg(u, .22, .55)), lt)
        b = math.sin(PI * seg(u, .55, .95))
        d.pose(lt, 1 - ease(seg(u, .45, .55)), 0, (0, -.2), 1, b)
        k = ease(seg(u, .0, .5))
        cam((lerp(.8, -.35, k), lerp(-7.5, -3.6, k), lerp(3.4, 1.1, k)), (0, .1, lerp(1.0, .85, k)), lerp(34, 27, k), roll=lerp(.35, -.03, k))
        return {}
    return anim


def s_you(S, T):
    """You! Where were you on the night of the bleeding? Burghi, as an inspector, shines a lamp as big as a pot into her face; she screws up her lashes."""
    tk, cu, sp = theatre(.6)
    d = Dancer((.62, .15, 0), 1.1)
    b = M.burghi()
    LP = K.empty("lp", (0, 0, 0))
    V.lathe("lp", [(.03, .20), (.05, .18), (.16, 0), (.165, -.01), (.14, .0), (.04, .15)], M.YEL(), LP, n=50)
    K.prim("uv_sphere", "lp", M.AMBER(7.), LP, loc=(0, 0, .05), radius=.055, segments=20, ring_count=12)
    l = K.light("SPOT", (0, 0, .03), 130, (1, .80, .44), .04, (0, 0, -3), LP, 60, .6)

    def anim(t, lt, u):
        tk(t)
        cu(1., lt)
        s = math.sin(lt * 5)
        k = ease(seg(u, .0, .2))
        bu(T, t, lt, b, lerp(-1.5, -.55, k), .0, .85, look=(.4, -.1), wide=.3, brow=-.9, nod=.08, tilt=.06 * s, arms=(.8, 1.75 + .1 * s), blink=lt - 1.5)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        LP.location = h + Vector((.10, 0, .10))
        LP.rotation_euler = (0, 1.25 + PI, 0)
        LP.rotation_euler = (Vector((.62, .15, .95)) - LP.location).to_track_quat("-Z", "Y").to_euler()
        d.pose(lt, .12, -.5, (-.6, .1), .35 + .25 * math.sin(lt * 6), 0)
        cam((lerp(-.9, .9, ease(u)), lerp(-2.8, -2.4, u), lerp(1.0, 1.35, u)), (.02, .1, 1.02), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_wink(S, T):
    """She does not speak, doctor. Close: the dancer turns once round on one toe, winks, blows a bubble; it bursts on Ziad's nose, who bends down to her, big as a tower."""
    tk, cu, sp = theatre()
    d = Dancer((0, -.2, 0), .55)
    z = M.ziad((.15, .75, 0), 0)
    BB = K.prim("uv_sphere", "bb", K.pbr("bub", (.80, 1, .74), .02, coat=1., alpha=.25), None, radius=1, segments=40, ring_count=24)

    def anim(t, lt, u):
        tk(t)
        cu(1., lt)
        d.pose(lt, .5, 2 * PI * ease(seg(u, .05, .42)), (.2, .5), 1 - .9 * math.exp(-((u - .55) / .04) ** 2), 0)
        zi(T, t, z, (.28, -.40, .78, -1.0, .5), (-.28, -.40, .78, -1.0, .5), 1., brows=.4, lean=.42, pitch=.10, blink=min(lt - 1.0, 9) if u < .85 else lt - (lt - .05))
        g = seg(u, .58, .86)
        BB.location = Vector((.02, -.36, .47)).lerp(Vector((.12, -.12, 1.28)), g)
        BB.scale = (.075 * ease(seg(g, 0, .25)) * (g < 1) + 1e-4,) * 3
        cam((lerp(.7, -.4, ease(u)), lerp(-2.2, -1.8, u), lerp(.6, .85, u)), (.05, .0, .92), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_cuffs(S, T):
    """Her silence is a confession! Burghi hangs a pair of handcuffs, made for bears, on her two thin whips; they fall straight through to the boards with a clang; he picks them up and tries his own arm: click."""
    tk, cu, sp = theatre()
    d = Dancer((.60, .1, 0), 1.)
    b = M.burghi()
    HC = K.empty("hc", (0, 0, 0))
    for s in (-1, 1):
        K.prim("torus", "hc", M.STEEL(), HC, loc=(s * .17, 0, 0), major_radius=.12, minor_radius=.022, major_segments=50)
    for i in range(3):
        K.prim("torus", "hc", M.STEEL(), HC, loc=(-.035 + .035 * i, 0, 0), rot=(PI / 2 * (i % 2), 0, 0), major_radius=.024, minor_radius=.007, major_segments=20)

    def anim(t, lt, u):
        tk(t)
        cu(1., lt)
        f = seg(u, .28, .44)
        k = ease(seg(u, .56, .72))
        bu(T, t, lt, b, lerp(-.25, -.45, k), .05, lerp(.7, .1, k), look=(lerp(.5, -.2, k), lerp(-.1, -.9, seg(u, .3, .45)) * (1 - k) - .5 * k), wide=.4 + .7 * k, brow=lerp(.9, -.9, k), arms=(lerp(1., 1.55, k), 1.6), nod=.1, blink=lt - 1.9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        h2 = (h + bpy.data.objects["b_hand.-1"].matrix_world.translation) / 2
        p0 = Vector((.55, -.10, .92))
        p = p0.lerp(Vector((.52, -.22, .03)), f ** 2) + Vector((0, 0, .10 * math.sin(PI * seg(u, .44, .52))))
        HC.location = p.lerp(h2 + Vector((0, -.05, 0)), k)
        HC.rotation_euler = (lerp(.9 * (1 - f), 1.2, k), .3 * f * (1 - k), .3 * (1 - k))
        d.pose(lt, .35, -.3, (-.5, -.3 * f), 1, 0)
        cam((lerp(1.1, -.5, ease(u)), lerp(-2.7, -2.3, u), lerp(1.2, 1.0, u)), (.05, .1, .92), 28, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_snow(S, T):
    """Listen: some algae really do paint the snow red. A mountain slope in summer light: the snow is red like water melon, in long bands; a goat with a red mouth eats it; skis leave pale stripes in it."""
    M.air("eve", .9)

    def h(x, y):
        return .11 * max(0, y - 1) ** 1.35 + 1.1 * K.fbm(x * .16, y * .16, 5, 5) * min(1, max(.0, (math.hypot(x, y - 3) - 1.5) / 3)) + .05 * K.fbm(x * 1.4, y * 1.4, 2, 3)
    K.terrain("sl", R.mat("wm", (.56, .60, .44), .7, bump=.5, bscale=9, col2=(.50, .045, .012), cscale=.32), (46, 40), 220, lambda x, y: h(x, y + 16), None).location = (0, 16, 0)
    Gt = None
    try:
        Gt = H_.Goat()
        Gt.E.location, Gt.E.rotation_euler = (1.5, 4.2, h(1.5, 4.2)), (0, 0, -.7)
    except Exception:                                                          # the goat is a guest: the hill also works alone
        Gt = None
    z = M.ziad((-.72, 2.3, h(-.72, 2.3)), .20)
    d = Dancer((-.05, 2.0, h(-.05, 2.0)), .42)
    for i in range(70):
        q = random.Random(i)
        x, y = q.uniform(-7, 7), q.uniform(7, 24)
        M.chunk(None, q.uniform(.2, .8), i, R.mat("rk", (.10, .085, .05), .9, bump=.6, bscale=5), .8, 2).location = (x, y, h(x, y))
    M.key(.8, (-.4, 2.2, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .25))
        zi(T, t, z, (.30, lerp(-.35, -.50, k), lerp(1.0, 1.20, k), -1.4, .3), None, 1., brows=.4, yaw=.1, blink=lt - 2.0)
        d.pose(lt, .8, .3 * math.sin(lt * 2), (.2, .2), 1, 0)
        cam((lerp(-2.0, .8, ease(u)), lerp(-1.3, -.6, u), lerp(1.2, 2.2, u)), (.15, 5, lerp(1.4, 1.5, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_net(S, T):
    """You see? We have caught her! Burghi throws a butterfly net: it lands over his own head; the dancer curtsies next to it and hands him a flower."""
    tk, cu, sp = theatre()
    d = Dancer((.75, .1, 0), .95)
    b = M.burghi()
    NT = K.empty("nt", (0, 0, 0))
    K.prim("torus", "nt", M.BRASS(), NT, major_radius=.40, minor_radius=.014, major_segments=70)
    nm = R.mat("ntm", (.72, .62, .36), .8)
    for i in range(18):
        a = 2 * PI * i / 18
        K.tube("nn", [(.40 * math.cos(a), .40 * math.sin(a), 0), (.38 * math.cos(a + .1), .38 * math.sin(a + .1), .28), (.24 * math.cos(a + .2), .24 * math.sin(a + .2), .56), (.02 * math.cos(a), .02 * math.sin(a), .74)], .0045, nm, NT)
    for z_, r in ((.10, .398), (.20, .39), (.30, .37), (.40, .335), (.50, .28), (.60, .20)):
        K.prim("torus", "nn", nm, NT, loc=(0, 0, z_), major_radius=r, minor_radius=.0045, major_segments=50, minor_segments=6)
    K.tube("nt", [(-.40, 0, 0), (-1.2, .0, .06)], .018, M.WOOD(), NT)
    FL = K.empty("fl", (0, 0, 0))
    K.tube("fl", [(0, 0, 0), (.01, 0, .18)], .007, R.mat("fgn", (.05, .30, .08), .6), FL)
    for i in range(7):
        a = 2 * PI * i / 7
        K.prim("uv_sphere", "fl", M.YEL(), FL, loc=(.01 + .038 * math.cos(a), 0, .19 + .038 * math.sin(a)), scale=(.024, .010, .024), segments=16, ring_count=10)

    def anim(t, lt, u):
        tk(t)
        cu(1., lt)
        g = seg(u, .08, .34)
        k = float(g >= 1)
        s = math.sin(lt * 12) * math.exp(-max(0, u - .34) * 9) * k
        bu(T, t, lt, b, -.25, .1, .25, look=(.6, .1 - .2 * k), wide=.5 + .8 * k, brow=lerp(.9, -.6, k), tilt=.14 * s, arms=(2.2 - 1.1 * k, 2.4 - 1.3 * k), blink=lt - 2.2)
        p0, p1 = Vector((-1.2, -.5, 1.4)), Vector((-.25, .1, 1.12))
        NT.location = p0.lerp(p1, g) + Vector((0, 0, 1.15 * math.sin(PI * g)))
        NT.rotation_euler = ((1 - g) * 4.5, .10 * s, .3)
        b2 = ease(seg(u, .55, .75))
        d.pose(lt, .5 * (1 - b2), -.5, (-.6, .2), 1, .5 * math.sin(PI * seg(u, .5, .95)))
        FL.location, FL.rotation_euler = d.E.matrix_basis @ Vector((-.70, -.16, .92 - .25 * math.sin(PI * seg(u, .5, .95)))), (0, -.3, 0)
        FL.scale = (1.5 * b2 + 1e-3,) * 3
        cam((lerp(-1.2, .7, ease(u)), lerp(-3.0, -2.5, u), lerp(1.0, 1.3, u)), (.15, .1, 1.05), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def spring(clear=True):
    """The mouth of the glacier from near: the water comes out clear as glass and reddens on the way down. Returns (tick(t), y)."""
    M.air("day")
    G = M.Glacier(red=False)
    m = bpy.data.materials.new("cw")
    m.use_nodes = True
    N, L_ = m.node_tree.nodes, m.node_tree.links.new
    bs = N["Principled BSDF"]
    at, cr, mr = N.new("ShaderNodeAttribute"), N.new("ShaderNodeValToRGB"), N.new("ShaderNodeMapRange")
    at.attribute_name = "q"
    e = cr.color_ramp.elements
    e[0].position, e[0].color = .22, (.70, .95, .74, 1)
    e[1].position, e[1].color = .80, (.42, .014, .004, 1)
    x = e.new(.45)
    x.color = (.86, .46, .10, 1)
    L_(at.outputs["Fac"], cr.inputs[0])
    L_(cr.outputs[0], bs.inputs["Base Color"])
    L_(at.outputs["Fac"], mr.inputs[0])
    mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = .15, .55, .32, 1.
    L_(mr.outputs[0], bs.inputs["Alpha"])
    bs.inputs["Roughness"].default_value = .05
    n, k = 120, 30
    o = K.mesh("cw", [(0, 0, 0)] * (n * k), [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(n - 1) for i in range(k - 1)], m, None)
    a = o.data.attributes.new("q", "FLOAT", "POINT")
    a.data.foreach_set("value", np.repeat(np.linspace(0, 1, n), k).astype(np.float32))
    q = np.linspace(0, 1, n)
    z = np.where(q < .62, 4.4 - 4.35 * (q / .62) ** 1.1, .06)
    y0 = np.array([min(G.wall(xx, zz) for xx in (-.6, 0, .6)) for zz in z]) - .22
    y = y0 - np.where(q < .62, .10 + .2 * q, .2 + 7. * (q - .62))
    w = .16 + .75 * q ** 1.5
    K.prim("uv_sphere", "mo", K.pbr("hol", (.002, .001, .001), 1.), None, loc=(0, float(y[0]) + .30, 4.5), scale=(.42, .30, .26), segments=40, ring_count=20)

    def tick(t):
        P = []
        for i in range(k):
            c = -1 + 2 * i / (k - 1)
            rp = .045 * np.sin(q * 60 - t * 12 + c * 4) + .03 * np.sin(q * 33 - t * 8 - c * 7)
            d = q < .62
            P.append(np.column_stack([c * w * (1 + .12 * np.sin(q * 13 + (c > 0) * 2)), y - (.16 * (1 - c * c) + rp) * d, z + np.where(d, 0, .05 * (1 - c * c) + .5 * rp)]))
        o.data.vertices.foreach_set("co", np.stack(P, 1).astype(np.float32).ravel())
        o.data.update()
    return G, tick, y


def s_clear(S, T):
    """But the water here comes out clear, without a colour! High at the mouth: Ziad on a ladder holds a glass into the jet: it fills with clear water; the sun makes a gold star in it; far below the same water arrives red."""
    G, tk, y = spring()
    yb = float(y[8]) - .95
    z = M.ziad((-.95, yb, 2.95), .75)
    for x in (-1.25, -.65):
        K.tube("ld", [(x, yb + .30, -.2), (x, yb + .30, 4.4)], .03, M.WOOD())
    for i in range(14):
        K.tube("ld", [(-1.25, yb + .30, .1 + .32 * i), (-.65, yb + .30, .1 + .32 * i)], .020, M.WOOD())
    GL = K.empty("gl", (0, 0, 0))
    V.lathe("gl", [(0, 0), (.06, 0), (.08, .20), (.076, .20), (.056, .012), (0, .01)], K.pbr("gls", (.86, 1, .80), .02, coat=1., alpha=.25), GL, n=50)
    WA = V.lathe("gw", [(0, .014), (.056, .014), (.072, .16), (0, .162)], K.pbr("glw", (.80, 1, .82), .02, coat=1., alpha=.42), GL, n=50)
    M.key(1.2, (-.6, yb, 4.2))

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .10, .28)) * (1 - ease(seg(u, .5, .66)))
        zi(T, t, z, (.26, lerp(-.36, -.62, k), 1.42, -1.6, .4), (-.24, .22, 1.10, -.6, .4), 1., brows=.6, yaw=.15, blink=lt - 2.0)
        GL.location = z.matrix_world @ Vector((.25, lerp(-.44, -.70, k), 1.40))
        WA.scale.z = max(.02, seg(u, .18, .42))
        cam((lerp(1.4, .15, ease(u)), yb - lerp(2.6, 2.0, u), lerp(5.4, 4.5, u)), (-.35, yb + .5, lerp(4.0, 4.25, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """Clear? And where does it become red? The camera slides down beside the falling water with Burghi, who hangs on a rope and holds a colour card against it: green glass, straw, amber, rust, red."""
    G, tk, y = spring()
    b = M.burghi()
    RP = K.tube("rp", [(0, 0, 0), (0, 0, 9)], .018, M.LEATH())
    CD = K.empty("cd", (0, 0, 0))
    for i, c in enumerate(((.60, .82, .56), (.80, .56, .16), (.66, .22, .02), (.44, .06, .010), (.30, .010, .003))):
        K.prim("cube", "cd", R.mat("cd%d" % i, c, .6), CD, loc=(0, 0, .32 - .16 * i), scale=(.10, .008, .075), size=2, bevel=.006)
    K.prim("cube", "cd", M.CREAM(), CD, loc=(0, .008, 0), scale=(.125, .006, .43), size=2, bevel=.01)
    ys = min(float(v) for v in y[:74]) - .75
    M.key(1.2, (.9, ys, 2.4))

    def anim(t, lt, u):
        tk(t)
        zz = lerp(3.2, .25, ease(seg(u, .10, .95)))
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, .95 + .10 * s, ys, -.35 + .12 * s, z=zz, look=(-.7, -.2), wide=.6, brow=.2, tilt=.10 * s, arms=(1.75, 2.75), blink=lt - 1.3)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        RP.location = h
        CD.location, CD.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((-.10, -.03, .02)), (0, .08 * s, 0)
        cam((lerp(-.8, .5, u), ys - 2.7, zz + lerp(1.4, 1.1, u)), (.30, ys + .5, zz + .95), 27, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_air(S, T):
    """It turns red when it touches the air. In the heart of it: big clear drops fall; small gold balls of air, in pairs, fly to them and stick; where they touch, red spreads over the drop like ink; all of them red at the bottom."""
    K.world((.05, .06, .03), 1)
    H_.gradient((0, 9, -5), (34, 15), [(0, (.16, .020, .008)), (.35, (.30, .10, .02)), (.62, (.30, .34, .16)), (1, (.05, .24, .14))], .9)
    K.light("AREA", (-3, -4, 4), 420, (1, .82, .50), 2, (0, 0, 1)).visible_glossy = False
    K.light("AREA", (4, -2, 1), 200, (.45, 1, .66), 2, (0, 0, 1)).visible_glossy = False
    K.light("AREA", (0, 5, 5), 420, (1, .76, .40), 3, (0, 0, 1)).visible_glossy = False
    q = random.Random(5)
    DP = []
    for i in range(13):
        m = K.pbr("dm%d" % i, (.72, .96, .76), .03, coat=1., alpha=.8, sss=.2)
        o = K.prim("uv_sphere", "dr", m, None, radius=1, segments=60, ring_count=36)
        DP.append((o, m.node_tree.nodes["Principled BSDF"].inputs, q.uniform(-2.2, 2.2), q.uniform(-.2, 2.6), q.uniform(0, 1), q.uniform(.20, .42)))
    gm = K.pbr("ox", (.95, .55, .08), .25, .3, emit=(1, .5, .05), es=.6)
    OX = []
    for i in range(46):
        e = K.empty("ox", (0, 0, 0))
        for s in (-1, 1):
            K.prim("uv_sphere", "ox", gm, e, loc=(s * .034, 0, 0), radius=.045, segments=20, ring_count=12)
        OX.append((e, i % 13, q.uniform(0, 2 * PI), q.uniform(-1, 1), q.uniform(0, .25)))

    def anim(t, lt, u):
        C_ = []
        for o, I, x, y, p, r in DP:
            f = (lt * .16 + p) % 1
            zz = lerp(3.3, -1.5, f)
            w = .05 * math.sin(lt * 6 + p * 20)
            o.location, o.scale = (x, y, zz), (r * (1 + w), r * (1 + w), r * (1.12 - w))
            k = ease(seg(f, .30, .72))
            c = [lerp(a, b_, k) for a, b_ in zip((.66, .94, .70), (.42, .014, .004))] if k > .5 else [lerp(a, b_, k * 2) for a, b_ in zip((.66, .94, .70), (.80, .34, .06))]
            if k > .5:
                c = [lerp(a, b_, k * 2 - 1) for a, b_ in zip((.80, .34, .06), (.42, .014, .004))]
            I["Base Color"].default_value, I["Alpha"].default_value = (*c, 1), lerp(.45, 1, k)
            C_.append((x, y, zz, r, f))
        for e, j, a, h, p in OX:
            x, y, zz, r, f = C_[j]
            d = lerp(2.4, r * 1.02, ease(seg(f, .06 + p, .34 + p)))
            c = math.sqrt(max(0, 1 - h * h))
            e.location = (x + d * c * math.cos(a), y - abs(d * c * math.sin(a)), zz + d * h * .9)
            e.rotation_euler = (lt * 2 + a, lt * 3 + p * 9, a)
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-4.4, -3.7, u), lerp(1.7, .7, u)), (0, .6, lerp(1.1, .8, u)), 27, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_waits(S, T):
    """Blood that waits until it is out... and then turns red?! A little door in the ice with a bell: clear water people in raincoats queue inside; each steps out, sneezes, and is red from top to toe; Burghi as the doorman counts them."""
    M.air("day")
    G = M.Glacier(red=False)
    y0 = G.wall(0, .9) - .75
    K.prim("cube", "dr", M.WOOD(), None, loc=(-.78, y0 + .1, .85), rot=(0, 0, -.9), scale=(.04, .42, .82), size=2, bevel=.02)
    for x in (-.55, .55):
        K.prim("cube", "dr", M.BRASS(), None, loc=(x, y0 + .20, .88), scale=(.06, .10, .90), size=2, bevel=.02)
    K.prim("cube", "dr", M.BRASS(), None, loc=(0, y0 + .20, 1.82), scale=(.62, .10, .06), size=2, bevel=.02)
    K.prim("cube", "dr", K.pbr("dk", (.004, .012, .008), 1.), None, loc=(0, y0 + .24, .9), scale=(.5, .04, .88), size=2)
    PP = []
    for i in range(6):
        m = K.pbr("wp%d" % i, (.62, .92, .66), .05, coat=1., alpha=.85)
        E = K.empty("wp", (0, 0, 0))
        V.lathe("wp", [(0, 0), (.17, .01), (.19, .16), (.14, .36), (.07, .56), (.02, .74), (0, .80)], m, E, n=50)
        for s in (-1, 1):
            K.prim("uv_sphere", "wp", M.CREAM(), E, loc=(s * .055, -.125, .36), scale=(.042, .026, .050), segments=26, ring_count=16)
            K.prim("uv_sphere", "wp", M.BLACK(), E, loc=(s * .055, -.148, .36), scale=(.019, .010, .023), segments=20, ring_count=12)
        PP.append((E, m.node_tree.nodes["Principled BSDF"].inputs["Base Color"], i))
    b = M.burghi()
    M.key(1.2, (.2, y0 - 1, .9))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        bu(T, t, lt, b, 1.05, y0 - .25, -.75, look=(-.5, -.3), wide=.9, brow=-.4, nod=.10 + .05 * s, arms=(1.65 + .15 * s, .9), blink=lt - 1.7)
        for E, c, i in PP:
            q = (lt * .55 + 1.6 - i * 1.0)
            y = y0 + .3 - max(0, q) * .62
            k = ease(seg(q, 1.0, 1.35))
            sn = math.sin(PI * seg(q, .80, 1.35))
            E.location = (.10 * math.sin(i * 2.1) - .42 * max(0, q - 1.2) * (1 if i % 2 else .4), y, .03 * abs(math.sin(lt * 8 + i)))
            E.scale = ((1 + .16 * sn) * (q > -.1) + 1e-4, (1 + .16 * sn) * (q > -.1) + 1e-4, (1 - .22 * sn) * (q > -.1) + 1e-4)
            E.rotation_euler = (0, .06 * math.sin(lt * 5 + i), .2 * math.sin(i))
            c.default_value = (lerp(.62, .44, k), lerp(.92, .014, k), lerp(.66, .004, k), 1)
        cam((lerp(-1.6, .5, ease(u)), y0 - lerp(4.0, 3.5, u), lerp(1.0, 1.5, u)), (.12, y0 - .3, .85), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_think(S, T):
    """Exactly. Now what turns red in the air? Think of something near you. Ziad counts on his fingers, strolls round Burghi once and looks him up and down with a big lens: his eye behind it is as big as a plate."""
    tk = M.tent()
    b = M.burghi()
    z = M.ziad((0, 0, 0), 0)
    LN = K.empty("ln", (0, 0, 0))
    K.prim("torus", "ln", M.BRASS(), LN, rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.013, major_segments=70)
    K.prim("cylinder", "ln", K.pbr("lnz", (.85, 1, .78), .02, coat=1., alpha=.16), LN, rot=(PI / 2, 0, 0), radius=.118, depth=.012, vertices=70)
    K.tube("ln", [(0, 0, -.13), (0, 0, -.32)], .015, M.WOOD(), LN)

    def anim(t, lt, u):
        tk(t)
        a = lerp(-2.4, -.35, ease(seg(u, .0, .8)))
        x, y = .95 * math.cos(a) + .05, .35 + .75 * math.sin(a)
        z.location = (x, y, 0)
        z.rotation_euler.z = math.atan2(-(.02 - x), -(.30 - y) * -1) if False else math.atan2(.02 - x, y - .30)
        zi(T, t, z, (.16, -.44, 1.40, -1.7, .3), None, 1., brows=.5, lean=.10, pitch=.10, blink=lt - 2.2)
        LN.location, LN.rotation_euler = z.matrix_world @ Vector((.10, -.46, 1.56)), (0, 0, z.rotation_euler.z)
        bu(T, t, lt, b, .02, .30, 0, look=(.9 * math.cos(a), .3), wide=.5, brow=-.4, yaw=.5 * math.cos(a), arms=(1.0, 1.0), blink=lt - 1.2)
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.0, -2.6, u), lerp(1.3, 1.5, u)), (.15, .1, 1.2), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_crumb(S, T):
    """(no words) Very near: the ball joint of Burghi's elbow turns: squeak; on the steel a brown red spot; a crumb of rust lets go, falls slowly past the camera, lands on the boards and rolls."""
    tk = M.tent(.8)
    st = K.pbr("stz", (.42, .44, .38), .22, .85, bump=.05, bscale=30)
    A1 = K.empty("a1", (0, 0, 1.0))
    K.prim("uv_sphere", "el", st, A1, radius=.17, segments=70, ring_count=40)
    K.tube("el", [(-.10, 0, .05), (-.55, .05, .42), (-1.1, .1, .75)], .095, st, A1)
    K.prim("cylinder", "el", M.BRASS(), A1, loc=(0, -.17, 0), rot=(PI / 2, 0, 0), radius=.075, depth=.04, vertices=40, bevel=.01)
    K.prim("cube", "el", M.BLACK(), A1, loc=(0, -.193, 0), rot=(0, .5, 0), scale=(.055, .004, .010), size=2)
    A2 = K.empty("a2", (0, 0, 1.0))
    K.tube("el", [(.10, 0, .02), (.6, -.05, .10), (1.2, -.1, .10)], .085, st, A2)
    ru = R.mat("rus", (.34, .075, .012), 1., bump=1., bscale=26, col2=(.50, .16, .02), cscale=6)
    for i in range(26):
        q = random.Random(i)
        a, h = q.uniform(-2.4, -.7), q.uniform(-.75, .5)
        c = math.sqrt(1 - h * h)
        M.chunk(None, q.uniform(.012, .042), i, ru, .5, 2).location = (.172 * c * math.cos(a), .172 * c * math.sin(a), 1 + .172 * h)
    CB = M.chunk(None, .034, 7, ru, .9, 3)

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 9) * math.exp(-max(0, u - .4) * 7) * (u > .05)
        A2.rotation_euler = (0, .10 * s - .15, 0)
        g = max(0, lt - .62 * lt / max(u, .01) * .62)
        zc = max(.03, .85 - 1.7 * g * g)
        CB.location = (.03 + .28 * max(0, u - .80), -.20 - .15 * g, zc if u > .38 else .85)
        CB.rotation_euler = (g * 5, g * 7, 0)
        cam((lerp(.35, -.20, u), lerp(-1.15, -1.0, u), lerp(1.12, .75, ease(seg(u, .4, 1)))), (.02, 0, lerp(.98, .45, ease(seg(u, .45, .95)))), 30, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_elbow(S, T):
    """Ziad... why do you look at my elbow? Burghi slowly turns his head to his own arm, then to us; Ziad's lens stands over the joint and shows it huge; on the floor a small red crumb."""
    tk = M.tent()
    b = M.burghi()
    z = M.ziad((.80, .30, 0), -1.05)
    LN = K.empty("ln", (0, 0, 0))
    K.prim("torus", "ln", M.BRASS(), LN, rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.014, major_segments=70)
    K.prim("uv_sphere", "ln", K.pbr("stz", (.42, .44, .38), .25, .8), LN, loc=(0, .02, 0), scale=(.142, .02, .142), segments=50, ring_count=24)
    ru = R.mat("rus", (.34, .075, .012), 1., bump=1., bscale=26, col2=(.50, .16, .02), cscale=6)
    for i in range(16):
        q = random.Random(i)
        a, r = q.uniform(0, 6.3), q.uniform(0, .10)
        M.chunk(LN, q.uniform(.012, .034), i, ru, .5, 2).location = (r * math.cos(a), -.004, r * math.sin(a))
    K.tube("ln", [(0, 0, -.16), (.10, 0, -.36)], .015, M.WOOD(), LN)
    M.chunk(None, .03, 3, ru, .8, 2).location = (.35, -.55, .02)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .15, .38)) - ease(seg(u, .66, .80))
        bu(T, t, lt, b, -.18, -.10, 0, look=(.9 * k, -.6 * k), wide=.4 + .7 * seg(u, .4, .5), brow=-.8, yaw=.6 * k, nod=.12 * k, arms=(1.0, 1.55), blink=lt - (.60 * lt / max(.01, u)))
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_arm.1"].matrix_world @ Vector((.12, -.03, -.13))
        LN.location, LN.rotation_euler = h + Vector((.05, -.16, .02)), (0, 0, -.05)
        q = z.matrix_world.inverted() @ (LN.location + Vector((.12, 0, -.36)))
        zi(T, t, z, None, (min(-.05, q.x), q.y, q.z, -1.4, .4), 1., brows=.6, lean=.12, pitch=.18, blink=lt - .9)
        cam((lerp(.7, -.35, ease(u)), lerp(-2.4, -2.0, u), lerp(1.35, 1.2, u)), (.14, 0, 1.05), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim
