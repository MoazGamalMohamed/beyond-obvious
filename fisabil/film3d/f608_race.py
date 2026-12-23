"""FILM 6, scene 8: a race from the Sun to the Earth. In the first lane a hare of light, in the second an elephant of fire.

Lines: 0 Z the Sun sent two things on that day. the first of them: light | 1 B on the starting line... the hare! | 2 Z it arrived in eight minutes | 3 B and the second? | 4 Z a cloud of electric gas. its weight: billions of tons | 5 B the elephant! |
6 Z an elephant that does the whole way in seventeen hours! | 7 B and how long is the way? | 8 Z a hundred and fifty million kilometres | 9 B so the letter was on its way... and everybody was drinking tea! | 10 Z and nobody knew that it was coming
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
    from f601_key import desk
    from f602_breakfast import clock
    from f606_chase import globe
    from f607_carrington import carr, day, meadow, mix3
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_zoom",)
SOURCES = [(0, 0, "National Academies"), (2, 2, "NASA"), (4, 4, "NOAA SWPC"), (6, 6, "NOAA NESDIS"), (8, 8, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sun)), dict(t0=w(1) - .3, f=live(s_hare)), dict(t0=w(2) - .3, f=live(s_zoom)), dict(t0=w(3) - .3, f=live(s_second)), dict(t0=w(4) - .3, f=live(s_cloud)), dict(t0=w(5) - .3, f=live(s_elephant)),
            dict(t0=w(6) - .3, f=live(s_gallop)), dict(t0=w(7) - .3, f=live(s_tape)), dict(t0=w(8) - .3, f=live(s_count)), dict(t0=w(9) - .3, f=live(s_tea)), dict(t0=w(10) - .3, f=live(s_window))]


def space(seed=1, neb=(.05, .02, .12), n=230):
    """Deep violet, stars of three sizes, a few coloured veils."""
    K.world((.006, .005, .022), 1)
    r = random.Random(seed)
    cs = ((1, .95, .85), (.7, .82, 1), (1, .7, .5))
    ms = [K.pbr("st%d" % i, c, .5, emit=c, es=2.6) for i, c in enumerate(cs)]
    for i in range(n):
        d = Vector((r.uniform(-1, 1), r.uniform(.25, 1), r.uniform(-.62, .75))).normalized() * 44
        K.prim("ico_sphere", "st", ms[i % 3], None, loc=d, subdivisions=1, radius=r.uniform(.03, .10))


def sun(loc, r=3., eyes=False):
    """The Sun: boiling grains, a glowing rim, loops of fire. Returns (E, move(t))."""
    E = K.empty("SUN", loc)
    m = bpy.data.materials.new("sunm")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    tc, ns, vo, mx, rp, em, out = N("ShaderNodeTexCoord"), N("ShaderNodeTexNoise"), N("ShaderNodeTexVoronoi"), N("ShaderNodeMath"), N("ShaderNodeValToRGB"), N("ShaderNodeEmission"), N("ShaderNodeOutputMaterial")
    ns.noise_dimensions = "4D"
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 1.1, 6
    vo.inputs["Scale"].default_value = 5.5
    mx.operation = "MULTIPLY_ADD"
    mx.inputs[1].default_value = .32
    L(tc.outputs["Object"], ns.inputs["Vector"])
    L(tc.outputs["Object"], vo.inputs["Vector"])
    L(vo.outputs["Distance"], mx.inputs[0])
    L(ns.outputs[0], mx.inputs[2])
    e = rp.color_ramp.elements
    e[0].position, e[0].color, e[1].position, e[1].color = .36, (.55, .03, .002, 1), .82, (1, .72, .20, 1)
    e.new(.56).color = (1, .22, .01, 1)
    L(mx.outputs[0], rp.inputs[0])
    L(rp.outputs[0], em.inputs[0])
    em.inputs[1].default_value = 1.5
    L(em.outputs[0], out.inputs[0])
    o = K.prim("ico_sphere", "sun", m, E, subdivisions=7, radius=1)
    o.scale = (r,) * 3
    fl = K.pbr("flp", (1, .30, .03), .6, emit=(1, .22, .02), es=2.)
    LP = []
    rr = random.Random(4)
    for i in range(9):                                                                  # loops of fire on the rim
        a = 2 * PI * i / 9 + rr.uniform(-.2, .2)
        s = rr.uniform(.14, .32) * r
        P = [(s * .8 * math.cos(b), 0, s * 1.2 * math.sin(b)) for b in (PI * k / 12 for k in range(13))]
        J = K.empty("lp", (r * .985 * math.sin(a), 0, r * .985 * math.cos(a)), E)
        J.rotation_euler = (0, a, 0)
        for k in range(3):
            K.tube("lp", [tuple(c * (1 - .18 * k) for c in p) for p in P], (.018 - .004 * k) * r / 2, fl, J)
        LP.append((J, i))
    ey = Z5.eyes(E, .15 * r, .16 * r, -.93 * r, .14 * r) if eyes else None

    def f(t, look=(0, 0), wide=.1, blink=9.):
        ns.inputs["W"].default_value = t * .22
        for J, i in LP:
            J.scale = (1, 1, 1 + .22 * math.sin(t * 1.4 + i * 2))
        if ey:
            Z5.look(ey, look[0], look[1], .15 * r, blink, wide)
    return E, f


def track(x0=-30, x1=30, y=0., w=1.5):
    """Two lanes of dark glass with bright edges, floating in space."""
    K.prim("cube", "tk", K.pbr("trk7", (.05, .035, .11), .22, coat=.8), None, loc=((x0 + x1) / 2, y, -.05), scale=((x1 - x0) / 2, w, .05), size=2)
    a, b = K.pbr("te1", (1, .45, .08), .4, emit=(1, .36, .04), es=1.6), K.pbr("te2", (.9, .92, 1), .4, emit=(.8, .85, 1), es=.7)
    for q in (-1, 1):
        K.prim("cube", "te", a, None, loc=((x0 + x1) / 2, y + q * w, .0), scale=((x1 - x0) / 2, .035, .045), size=2)
    for i in range(int((x1 - x0) / .9)):
        K.prim("cube", "td", b, None, loc=(x0 + .9 * i, y, .003), scale=(.26, .03, .004), size=2)


class Hare:
    """A hare of light: a sprinter with headband and running shoes."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        c = (1, .86, .42)
        m, g = K.pbr("hrm", c, .5, sss=.2, emit=(1, .66, .18), es=.55), K.pbr("hri", (1, .55, .35), .5, emit=(1, .30, .12), es=.4)
        self.R = R = K.empty("hr", loc)
        R.rotation_euler.z, R.scale = rot, (s,) * 3
        self.B = B = K.empty("hb", (0, 0, .62), R)
        K.prim("ico_sphere", "h0", m, B, scale=(.20, .19, .27), subdivisions=5)
        K.prim("ico_sphere", "h0", K.pbr("whg", (1, .97, .88), .6, emit=(1, .9, .7), es=.35), B, loc=(0, -.10, -.01), scale=(.135, .11, .20), subdivisions=5)
        K.prim("ico_sphere", "h1", bpy.data.materials["whg"], B, loc=(0, .20, -.16), subdivisions=4, radius=.085)
        self.H = H = K.empty("hh", (0, -.02, .30), B)
        K.prim("ico_sphere", "h2", m, H, loc=(0, 0, .13), scale=(.185, .175, .175), subdivisions=5)
        K.prim("ico_sphere", "h2", bpy.data.materials["whg"], H, loc=(0, -.135, .075), scale=(.095, .075, .065), subdivisions=5)
        K.prim("uv_sphere", "h3", g, H, loc=(0, -.21, .105), scale=(.028, .02, .02), segments=20, ring_count=12)
        for q in (-1, 1):
            K.prim("cube", "h4", K.pbr("ivr", (.95, .95, .9), .2, coat=1.), H, loc=(q * .018, -.195, .035), scale=(.016, .006, .026), bevel=.004, size=2)
        self.e = Z5.eyes(H, .052, .070, -.145, .185)
        self.E = []
        for q in (-1, 1):
            J = K.empty("he", (q * .075, .03, .27), H)
            K.tube("h5", [(0, 0, 0), (q * .02, 0, .20), (q * .01, .02, .44)], .058, m, J, taper=(.75, 1.15, .35))
            K.tube("h5", [(0, -.04, .06), (q * .02, -.045, .20), (q * .01, -.01, .38)], .032, g, J, taper=(.6, 1.1, .3))
            self.E.append((q, J))
        K.prim("torus", "h6", K.pbr("trr", (.70, .03, .03), .35, coat=.6), H, loc=(0, .0, .235), scale=(1, .95, 1.7), major_radius=.150, minor_radius=.018, major_segments=50)
        self.L = []
        rd = K.pbr("trr", (.70, .03, .03), .35, coat=.6)
        for q in (-1, 1):
            J = K.empty("hl", (q * .11, .0, -.16), B)
            K.tube("h7", [(0, 0, 0), (0, -.02, -.18), (0, .0, -.36)], .062, m, J, taper=(1.3, 1, .7))
            K.prim("ico_sphere", "h7", rd, J, loc=(0, -.07, -.40), scale=(.072, .155, .062), subdivisions=4)
            K.prim("cube", "h7", bpy.data.materials["whg"], J, loc=(0, -.07, -.447), scale=(.062, .14, .014), bevel=.01, size=2)
            self.L.append((q, J))
        self.A = []
        for q in (-1, 1):
            J = K.empty("ha", (q * .17, -.02, .13), B)
            K.tube("h8", [(0, 0, 0), (q * .05, -.03, -.14), (q * .02, -.12, -.22)], .046, m, J, taper=(1.1, .9, .9))
            K.prim("ico_sphere", "h8", bpy.data.materials["whg"], J, loc=(q * .02, -.14, -.235), subdivisions=4, radius=.058)
            self.A.append((q, J))

    def pose(self, t, run=0., look=(0, 0), wide=.2, lean=0., ears=0., blink=9., squat=0., arms=(0, 0), tilt=0.):
        """run = running phase in turns (0 = standing)."""
        p = 2 * PI * run
        k = 1 if run else 0
        self.B.location.z = .62 + k * .10 * abs(math.sin(p)) - .16 * squat
        self.B.rotation_euler.x = lean
        self.H.rotation_euler = (-lean * .8, tilt, 0)
        for q, J in self.L:
            J.rotation_euler.x = k * 1.1 * math.sin(p + (0 if q > 0 else PI)) - lean * (1 - k)
            J.scale.z = 1 - .42 * squat
        for q, J in self.A:
            J.rotation_euler.x = k * 1.2 * math.sin(p + (PI if q > 0 else 0)) + (arms[0] if q > 0 else arms[1])
        for q, J in self.E:
            J.rotation_euler = (-1.25 * ears + .06 * math.sin(t * 5 + q), q * .14, 0)
        Z5.look(self.e, look[0], look[1], .052, blink, wide)


class Elephant:
    """An elephant made of glowing gas: puffs that never stand still, two tusks of lightning."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        self.R = R = K.empty("el", loc)
        R.rotation_euler.z, R.scale = rot, (s,) * 3
        self.B = B = K.empty("eb", (0, 0, 0), R)
        r = random.Random(5)
        cs = (((.85, .05, .10), (1, .06, .06), .30), ((.55, .05, .42), (.8, .05, .45), .26), ((1, .24, .05), (1, .20, .03), .45))
        self.m = ms = [K.pbr("elp%d" % i, c, .85, sss=.25, emit=e, es=k) for i, (c, e, k) in enumerate(cs)]
        self.P = []

        def puff(par, x, y, z, rad, i):
            o = K.prim("ico_sphere", "pf", ms[i], par, loc=(x, y, z), subdivisions=4, radius=rad)
            for v in o.data.vertices:
                v.co *= 1 + .20 * K.fbm(v.co.x / rad * 1.3 + x * 5, v.co.y / rad * 1.3 + y * 5, v.co.z / rad * 1.3, 3)
            self.P.append((o, len(self.P), Vector((x, y, z))))
        for i in range(46):                                                              # the body, along y (head at -y)
            a, b = r.uniform(0, 2 * PI), r.uniform(-1, 1)
            q = math.sqrt(1 - b * b)
            puff(B, .62 * q * math.cos(a), .15 + .95 * b, 1.55 + .62 * q * math.sin(a), r.uniform(.30, .42), i % 3)
        self.H = H = K.empty("eh", (0, -1.05, 1.95), B)
        for i in range(16):
            a, b = r.uniform(0, 2 * PI), r.uniform(-1, 1)
            q = math.sqrt(1 - b * b)
            puff(H, .36 * q * math.cos(a), -.12 + .30 * b, .34 * q * math.sin(a), r.uniform(.20, .27), i % 3)
        self.E = []
        for q in (-1, 1):                                                               # ears like sails
            J = K.empty("ee", (q * .38, .05, .12), H)
            for i in range(11):
                a = -1.2 + 2.6 * i / 10
                for k in (.32, .58):
                    puff(J, q * k * math.cos(a), .03, k * 1.05 * math.sin(a) - .05, .17 + .02 * (i % 3), 1 if k > .4 else 0)
            self.E.append((q, J))
        self.TK = [K.prim("ico_sphere", "tk", ms[2] if i % 2 else ms[0], None, subdivisions=4, radius=.21 - .011 * i) for i in range(12)]
        bl = K.pbr("tsk", (.9, .95, 1), .3, emit=(.65, .8, 1), es=2.4)
        for q in (-1, 1):
            K.tube("ts", [(q * .21, -.36, -.18), (q * .30, -.62, -.34), (q * .26, -.88, -.18)], .062, bl, H, taper=(1.1, .9, .15))
        self.e = Z5.eyes(H, .085, .20, -.43, .12)
        self.br = []
        for q in (-1, 1):
            b_ = K.tube("br", [(-.10, 0, -.02), (0, -.01, .015), (.10, 0, .0)], .032, ms[1], K.empty("bq", (q * .20, -.50, .26), H))
            self.br.append((q, b_.parent))
        self.L = []
        for i, (x, y) in enumerate(((-.40, -.55), (.40, -.55), (-.40, .75), (.40, .75))):
            J = K.empty("le", (x, y, 1.25), B)
            for k in range(5):
                puff(J, 0, 0, -.18 - .23 * k, .26 - .008 * k, (k + i) % 3)
            for k in (-1, 0, 1):
                K.prim("uv_sphere", "na", bl, J, loc=(.09 * k, -.23, -1.18), scale=(.045, .03, .05), segments=16, ring_count=10)
            self.L.append((i, J))
        self.s = s

    def pose(self, t, run=0., look=(0, 0), wide=0., brow=-.4, trunk=0., nod=0., yaw=0., blink=9., grow=1.):
        """trunk 0 hangs, 1 is up and trumpets."""
        p = 2 * PI * run
        k = 1 if run else 0
        for o, i, x in self.P:
            o.scale = (grow * (1 + .10 * math.sin(t * 5 + i * 1.7)),) * 3
            o.rotation_euler = (t * .7 + i, t * .5, 0)
        self.B.location.z = .13 * k * abs(math.sin(p))
        self.B.rotation_euler.x = .07 * k * math.sin(p)
        self.H.rotation_euler = (nod + .06 * math.sin(t * 2), 0, yaw)
        for i, J in self.L:
            J.rotation_euler.x = k * .65 * math.sin(p + (0 if i in (0, 3) else PI))
        for q, J in self.E:
            J.rotation_euler.z = q * (.35 + .38 * math.sin(t * 7 if k else t * 3))
        for q, b in self.br:
            b.rotation_euler = (0, q * .5 * brow, 0)
        Z5.look(self.e, look[0], look[1], .085, blink, wide)
        bpy.context.view_layer.update()
        M = self.H.matrix_world
        pts, a, c = [], lerp(-.10, .6, trunk), Vector((0, -.44, -.10))
        for i, o in enumerate(self.TK):
            pts.append(c.copy())
            a += lerp(-.05 + .10 * math.sin(t * 3 + i * .4), .16, trunk)
            c = c + Vector((.04 * math.sin(t * 4 + i * .5), -.115 * math.cos(-1.1 + a * 1.4), .115 * math.sin(-1.1 + a * 1.4)))
            o.location, o.scale = M @ pts[-1], (self.s * grow * (1 + .08 * math.sin(t * 6 + i)),) * 3


def lights(tgt=(0, 0, .8), k=1., warm=(1, .55, .18)):
    K.light("AREA", (-4, -3, 3.2), 210 * k, warm, 1.6, tgt)
    K.light("AREA", (4, -1.5, 3), 130 * k, (.35, .45, 1), 1.8, tgt)
    K.light("AREA", (0, 4.5, 4), 150 * k, (.7, .25, 1), 2., tgt)


def s_sun(S, T):
    """The Sun fills half the sky. In front of it, very small, two starting gates, and Ziad with a hand on the lever."""
    space(1)
    E, f = sun((-3.2, 13, 2.4), 5.4)
    track(-3, 40, 0, 1.4)
    lights((0, 0, 1.2), 1.1)
    go, dk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("trb", (.05, .055, .07), .25, .8, coat=.6)
    G = []
    for q in (-1, 1):                                                                  # gates
        for y in (q * .70 - .55, q * .70 + .55):
            K.prim("cylinder", "g", dk, None, loc=(-1.0, y, .85), radius=.05, depth=1.7, vertices=20)
        K.prim("cube", "g", go, None, loc=(-1.0, q * .70, 1.74), scale=(.07, .62, .09), bevel=.02, size=2)
        for s in (-1, 1):
            J = K.empty("gj", (-1.0, q * .70 + s * .50, 0))
            for k in range(6):
                K.prim("cube", "g", go, J, loc=(0, -s * .25, .35 + .20 * k), scale=(.02, .24, .035), bevel=.008, size=2)
            G.append((s, J, q))
    z = W.ziad((.55, -.95, 0), .35)
    LV = K.empty("lv", (1.02, -1.28, 0))
    K.prim("cylinder", "l", dk, LV, loc=(0, 0, .45), radius=.05, depth=.9, vertices=20)
    HN = K.empty("hn", (0, 0, .90), LV)
    K.prim("cylinder", "l", go, HN, loc=(0, 0, .20), radius=.022, depth=.40, vertices=16)
    K.prim("uv_sphere", "l", K.pbr("trr", (.70, .03, .03), .35, coat=.6), HN, loc=(0, 0, .42), scale=(.065,) * 3)

    def anim(t, lt, u):
        f(t)
        for s, J, q in G:
            J.rotation_euler.z = .05 * math.sin(lt * 15 + q + s)
        HN.rotation_euler.y = -.35 + .05 * math.sin(lt * 5)
        tp = LV.location + Vector((-.15, 0, 1.28))
        M = z.matrix_basis.inverted()
        l = M @ tp
        hands(z, HANG, ((l.x, l.y, l.z, -.3, .3), (-.40, -.38, 1.25 + .04 * math.sin(lt * 6), .2, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=0, jaw=T.amp(t, "Z"), yaw=-.25, pitch=0, blink=lt - .9)
        S3.wear(z)
        cam((lerp(2.3, .7, ease(u)), lerp(-4.2, -5.4, u), lerp(.8, 1.7, u)), (lerp(.35, -.05, u), 0, lerp(1.5, 1.7, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_hare(S, T):
    """Commentator Burghi, big headphones, foam microphone. Next to him the hare stretches a leg and is bored."""
    space(2)
    E, f = sun((-6, 16, 3), 5.)
    track(-6, 40, .5, 1.4)
    lights()
    H = Hare((.62, .35, 0), .1, 1.15)
    b = W.burghi()
    hd = bpy.data.objects["b_head"]
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.tube("hp", [(-.36, 0, .12), (-.30, 0, .44), (0, 0, .62), (.30, 0, .44), (.36, 0, .12)], .032, bk, hd)
    for q in (-1, 1):
        K.prim("cylinder", "hp", K.pbr("trr", (.70, .03, .03), .35, coat=.6), hd, loc=(q * .37, 0, .10), rot=(0, PI / 2, 0), radius=.13, depth=.09, vertices=40, bevel=.03)
    MC = K.empty("mc")
    K.prim("cylinder", "m", bk, MC, loc=(0, 0, .0), radius=.022, depth=.22, vertices=20)
    K.prim("ico_sphere", "m", K.pbr("fom", (1, .45, .03), .95, bump=1., bscale=40), MC, loc=(0, 0, .15), subdivisions=5, radius=.075)
    K.prim("cube", "m", K.pbr("whs", (.95, .92, .85), .4), MC, loc=(0, 0, .055), scale=(.05, .05, .035), bevel=.01, size=2)

    def anim(t, lt, u):
        f(t)
        s = math.sin(lt * 4)
        H.pose(t, 0, look=(-.2, -.1), wide=-.1, squat=.5 + .5 * s, arms=(-.9 + .5 * s, -.9 - .5 * s), tilt=.12 * s, blink=lt - 1.1)
        place(b, -.55, -.05, .02 * abs(math.sin(lt * 8)), .30)
        C.act(t, T.amp(t, "B"), look=(.7, .0), wide=.7, brow=.7, tilt=.08 * math.sin(lt * 6), arms=(1.25, 2.3 + .2 * math.sin(lt * 7)), blink=lt - .8)
        bpy.context.view_layer.update()
        h = min((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda v: v.z)
        MC.location, MC.rotation_euler = h.lerp(Vector((-.45, -.45, 1.12)), .55), (-.35, .15, 0)
        cam((lerp(1.5, -.3, ease(u)), lerp(-2.4, -3.0, u), lerp(.8, 1.25, u)), (.02, 0, lerp(1.05, 1.08, u)), 27, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_zoom(S, T):
    """A crack, a streak of gold, and the hare breaks the ribbon at the Earth. It looks at its watch: eight."""
    space(3)
    track(-60, 9, .2, 1.3)
    lights((1.5, 0, .8), 1.1)
    G = globe((4.4, 3.0, 1.2), 2.1)
    H = Hare((0, 0, 0), PI / 2, 1.2)
    wh, go = K.pbr("whs", (.95, .92, .85), .4), K.pbr("gol", (1, .66, .22), .22, 1.)
    for y in (-1.15, 1.55):
        K.prim("cylinder", "ps", go, None, loc=(1.2, y, .9), radius=.045, depth=1.8, vertices=20)
    K.prim("cube", "ps", K.pbr("trr", (.70, .03, .03), .35, coat=.6), None, loc=(1.2, .2, 1.85), scale=(.06, 1.42, .14), bevel=.03, size=2)
    for i in range(12):
        for j in range(2):
            if (i + j) % 2:
                K.prim("cube", "ck", wh, None, loc=(1.13, -1.05 + .228 * i, 1.79 + .12 * j), scale=(.012, .11, .058), size=2)
    rb = [K.mesh("rb", [(0, 0, 0)] * 26, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(12)], K.pbr("rbn", (.95, .08, .10), .5, sss=.2, emit=(1, .05, .05), es=.3), smooth=True) for _ in range(2)]
    TR = [K.prim("ico_sphere", "tr", K.pbr("strk", (1, .8, .3), .4, emit=(1, .62, .15), es=3.), None, subdivisions=2, radius=.05) for _ in range(40)]
    HL = K.light("POINT", (0, 0, 1), 30, (1, .7, .3), .2)
    CK, hh, mm = clock(None, .34)
    CK.scale = (.001,) * 3
    a = .62

    def anim(t, lt, u):
        G.rotation_euler = (.3, 0, .25 * lt)
        x = lerp(-26, .9, min(1, lt / a)) if lt < a else .9 + .9 * ease(seg(lt, a, a + .5))
        run = lt * 6 if lt < a + .45 else 0
        st = lt > a + .45
        H.R.location = (x, .2, 0)
        H.R.rotation_euler.z = lerp(PI / 2, .15, ease(seg(lt, a + .4, a + .75)))
        H.pose(t, run, look=(-.6 if st else 0, .5 if st else 0), wide=.3, lean=.45 if not st else 0, ears=1. if not st else .0, arms=(0, -1.9) if st else (0, 0), blink=lt - a - 1.1)
        HL.location = (x, -.6, 1.0)
        r = random.Random(1)
        for i, o in enumerate(TR):
            q = i / 40
            s = (1 if lt < a + .3 else max(0, 1 - (lt - a - .3) * 3))
            o.location = (x - .3 - 7 * q, .2 + r.uniform(-.25, .25), r.uniform(.15, 1.4))
            o.scale = (max(1e-4, 9 * s * (1 - q * .7)), .35 * s + 1e-4, .35 * s + 1e-4)
        for k, o in enumerate(rb):                                                      # the ribbon breaks
            q = seg(lt, a, a + .5)
            co = []
            for i in range(13):
                f = i / 12
                y = (-1.15 + 1.35 * f) if k == 0 else (1.55 - 1.35 * f)
                g = f * q
                co += (1.2 + 1.5 * g + .12 * math.sin(f * 9 - lt * 14) * q, y, 1.0 - .55 * g * g + .05 * math.sin(f * 7 + lt * 9) * q - .045, 1.2 + 1.5 * g + .12 * math.sin(f * 9 - lt * 14) * q, y, 1.0 - .55 * g * g + .05 * math.sin(f * 7 + lt * 9) * q + .045)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        k = ease(seg(lt, a + .6, a + .9))
        CK.location, CK.scale = (.75, -.55, 1.35), (max(.001, k),) * 3
        hh.rotation_euler.y, mm.rotation_euler.y = 0, 2 * PI * 8 / 60 * ease(seg(lt, a + .7, a + 1.5))
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-4.0, -4.3, u), lerp(.7, 1.4, u)), (lerp(.6, 1.5, ease(u)), .2, lerp(1.0, 1.12, u)), 27, roll=lerp(-.12, .06, u) + .02 * math.sin(lt * 50) * math.exp(-4 * abs(lt - a)))
        return {}
    return anim


def s_second(S, T):
    """Burghi looks back down the track through opera glasses. The track shakes in his hands."""
    space(4)
    E, f = sun((3.5, 20, 3), 4.2)
    lights((0, 0, 1.1))
    o = K.prim("cube", "tk", K.pbr("trk7", (.05, .035, .11), .22, coat=.8), None, loc=(.4, 8, -.05), scale=(1.4, 9, .05), size=2)
    for q in (-1, 1):
        K.prim("cube", "te", K.pbr("te1", (1, .45, .08), .4, emit=(1, .36, .04), es=1.6), None, loc=(.4 + q * 1.4, 8, 0), scale=(.035, 9, .045), size=2)
    b = W.burghi()
    BN = K.empty("bn", (0, -.34, .25), bpy.data.objects["b_head"])
    go, bk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("trb", (.05, .055, .07), .25, .8, coat=.6)
    for q in (-1, 1):
        K.prim("cylinder", "b", bk, BN, loc=(q * .115, -.10, 0), rot=(PI / 2, 0, 0), radius=.085, depth=.24, vertices=40, bevel=.01)
        K.prim("cylinder", "b", go, BN, loc=(q * .115, -.24, 0), rot=(PI / 2, 0, 0), radius=.105, depth=.06, vertices=40, bevel=.01)
        K.prim("cylinder", "b", K.pbr("lnr", (1, .30, .05), .05, coat=1., emit=(1, .25, .02), es=1.2), BN, loc=(q * .115, -.272, 0), rot=(PI / 2, 0, 0), radius=.088, depth=.004, vertices=40)
    K.prim("cylinder", "b", go, BN, loc=(0, -.10, 0), rot=(0, PI / 2, 0), radius=.03, depth=.12, vertices=20)

    def anim(t, lt, u):
        f(t)
        j = .03 * seg(lt, .5, 1.2) * math.sin(lt * 45)
        place(b, .01 * math.sin(lt * 39), 0, abs(j), .12 * math.sin(lt * 1.7))
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=.6, brow=.4, tilt=.05 * math.sin(lt * 3), arms=(2.35, 2.35), blink=9)
        BN.location.z = .25 + j * .3
        cam((lerp(.9, -.45, ease(u)), lerp(-2.0, -2.5, u), lerp(1.65, 1.28, u) + j * .3), (0, 0, lerp(1.35, 1.30, u)), 28, roll=lerp(.12, -.08, u) + j * .4)
        return {}
    return anim


def s_cloud(S, T):
    """One of the loops on the rim swells, stretches, tears, and a mountain of fire rolls away from the Sun."""
    space(5)
    E, f = sun((-5.0, 6.0, 0), 5.2)
    cs = (((1, .20, .03), (1, .20, .02), .9), ((.95, .06, .10), (1, .05, .08), .7), ((.75, .05, .45), (.9, .06, .5), .55))
    ms = [K.pbr("cm%d" % i, c, .85, sss=.2, emit=e, es=k) for i, (c, e, k) in enumerate(cs)]
    r = random.Random(3)
    PF = []
    for i in range(74):
        rad = r.uniform(.35, .75)
        o = K.prim("ico_sphere", "pf", ms[i % 3], None, subdivisions=4, radius=rad)
        for v in o.data.vertices:
            v.co *= 1 + .25 * K.fbm(v.co.x / rad * 1.4 + i, v.co.y / rad * 1.4, v.co.z / rad * 1.4, 3)
        a = r.uniform(-1.05, 1.05)
        PF.append((o, a, r.uniform(-1, 1), r.uniform(.70, 1.0) if i % 4 else r.uniform(.2, .7), i))
    fl = K.pbr("flp2", (1, .55, .12), .6, emit=(1, .42, .06), es=2.6)
    N = 40
    ST = [K.mesh("st", [(0, 0, 0)] * (N * 6), [(j * 6 + q, j * 6 + (q + 1) % 6, (j + 1) * 6 + (q + 1) % 6, (j + 1) * 6 + q) for j in range(N - 1) for q in range(6)], fl) for _ in range(5)]
    lights((1, 4, 0), 2.2)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(lt, .0, 1.1)) * .35 + .65 * seg(lt, .7, max(2.4, lt / max(u, 1e-3)))
        cx, R_ = lerp(-.3, 3.6, k), lerp(.5, 3.4, k)
        for o, a, y, q, i in PF:
            o.location = (cx - .55 * R_ + R_ * q * math.cos(a) * 1.05, 5.0 + y * R_ * .5, R_ * q * math.sin(a) * 1.15 + .1 * math.sin(t + i))
            o.scale = (lerp(.35, 1.25, k) * (1 + .08 * math.sin(t * 4 + i)),) * 3
            o.rotation_euler = (t * .6 + i, t * .4, 0)
        for m, o in enumerate(ST):                                                      # bright ropes over the cloud
            co = []
            for j in range(N):
                a = lerp(-1.75, 1.75, j / (N - 1))
                rr = R_ * (1.08 - .16 * m) + .05 * math.sin(a * 9 + t * 7 + m)
                c = Vector((cx - .55 * R_ + rr * math.cos(a) * 1.08, 4.4 - .1 * m, rr * math.sin(a) * 1.18))
                for q in range(6):
                    b = PI / 3 * q
                    co += tuple(c + Vector((math.cos(a) * math.cos(b), math.sin(b), math.sin(a) * math.cos(b))) * .030)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        cam((lerp(-1.5, 2.2, ease(u)), lerp(-3.6, -8.2, ease(u)), lerp(1.2, 1.8, u)), (lerp(-.6, 1.4, ease(u)), 5, 0), 27, roll=lerp(-.16, .10, u))
        return {}
    return anim


def s_elephant(S, T):
    """The cloud gets ears. It lifts its trunk and trumpets sparks; Burghi's headphones fly off."""
    space(6)
    E, f = sun((-7, 18, 4), 6.)
    track(-14, 14, .6, 1.9)
    lights((0, 0, 1.4), 1.2)
    EL = Elephant((.75, 1.6, 0), -.35, 1.)
    b = W.burghi()
    from f601_key import sparks
    sp = sparks(50, .018)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(lt, .35, .8))
        EL.pose(t, 0, look=(-.4, -.3 + .5 * k), wide=.2 + .5 * k, brow=-.7, trunk=k, nod=-.12 * k, yaw=-.1, blink=lt - .3, grow=lerp(.55, 1, ease(seg(lt, 0, .5))))
        tip = EL.TK[-1].location
        sp(lt * .8, tip, k > .7, 1.1)
        w = k * .16
        place(b, -1.05, -.45, .03 * abs(math.sin(lt * 21)) * k, .75)
        b.rotation_euler.y = -w
        C.act(t, T.amp(t, "B"), look=(.8, .7), wide=1, brow=-.8, nod=-.15, tilt=-.15 * k, arms=(2.2, 2.2), shake=.6 * k, blink=9)
        cam((lerp(-2.0, .2, ease(u)), lerp(-3.4, -5.6, ease(u)), lerp(.5, 1.5, u)), (lerp(-.3, .0, u), .5, lerp(1.25, 1.65, u)), 26, roll=lerp(-.13, .07, u) + .015 * k * math.sin(lt * 43))
        return {}
    return anim


def s_gallop(S, T):
    """Down the track at full gallop. Two small planets that stood in the way jump aside."""
    space(7)
    track(-40, 70, .6, 1.9)
    lights((0, 0, 1.4), 1.3)
    EL = Elephant((0, .6, 0), PI / 2, 1.)
    from f601_key import sparks
    sp = [sparks(26, .022) for _ in range(2)]
    L_ = [(o, o.location.x) for o in bpy.data.objects if o.type == "LIGHT"]
    ST = [(o, o.location.x) for o in bpy.data.objects if o.name.startswith("st")]
    PL = []
    for i, (c, c2, r) in enumerate((((.42, .36, .32), (.25, .2, .18), .42), ((.95, .62, .22), (.80, .40, .12), .62))):
        E = K.empty("pl")
        K.prim("ico_sphere", "p", K.pbr("plm%d" % i, c, .7, bump=.6, bscale=3, col2=c2, cscale=2), E, subdivisions=6, radius=r)
        PL.append((E, Z5.eyes(E, .24 * r, .28 * r, -.92 * r, .15 * r), r, 5.5 + 7.5 * i))

    def anim(t, lt, u):
        x = 5.2 * lt
        for o, x0 in L_ + ST:
            o.location.x = x0 + x
        run = lt * 1.9
        EL.R.location = (x, .6, 0)
        EL.pose(t, run, look=(.4, .1), wide=.4, brow=-.9, trunk=.45 + .2 * math.sin(lt * 5), nod=.05)
        for i, f in enumerate(sp):
            f(lt * 1.2, (x + (.5 if i else -.9), .0, .08), math.sin(2 * PI * run + PI * i) > 0, .9)
        for E, e, r, x0 in PL:
            q = seg(lt, (x0 - 2.6) / 5.2, (x0 - 2.6) / 5.2 + .7)
            E.location = (x0 + .4 * q, lerp(.4, -2.0 if x0 < 9 else 2.9, ease(q)), r + 1.3 * math.sin(PI * q) + .05 * abs(math.sin(lt * 15)))
            E.rotation_euler = (0, 0, 1.0 * (1 - q))
            Z5.look(e, -.8, .3, .24 * r, 9, 1)
        cam((x + lerp(4.6, .4, ease(u)), lerp(-4.4, -6.6, u), lerp(.7, 1.9, u)), (x + lerp(.9, .3, u), .5, lerp(1.4, 1.5, u)), 26, roll=lerp(.14, -.09, u) + .02 * abs(math.sin(2 * PI * run)))
        return {}
    return anim


def s_tape(S, T):
    """He tries it with a tape measure. The tape comes from very far; the case has run hot."""
    space(8)
    E, f = sun((6.5, 26, 5), 3.2)
    lights((0, 0, 1.1))
    b = W.burghi()
    n = 90
    ye = K.pbr("tpy", (1, .66, .03), .5, coat=.3)
    TP = K.mesh("tp", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], ye)
    TP.modifiers.new("t", "SOLIDIFY").thickness = .004
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    MK = [K.prim("cube", "mk", bk, None, scale=(.05 if i % 5 else .085, .006, .004), size=2) for i in range(70)]
    CS = K.empty("cs")
    K.prim("cylinder", "c", K.pbr("trr", (.70, .03, .03), .35, coat=.6), CS, rot=(PI / 2, 0, 0), radius=.17, depth=.12, vertices=50, bevel=.025)
    K.prim("cylinder", "c", K.pbr("gol", (1, .66, .22), .22, 1.), CS, loc=(0, -.065, 0), rot=(PI / 2, 0, 0), radius=.07, depth=.02, vertices=40)
    smk = K.pbr("smk6", (.35, .33, .38), 1., sss=.3, alpha=.85)
    PF = [(K.prim("ico_sphere", "pf", smk, None, subdivisions=3), i) for i in range(10)]

    def P(q, t):                                                                        # q 0 at the case, 1 at the Sun
        a, c = Vector((.30, -.42, 1.02)), Vector((6.2, 25, 4.6))
        k = q ** 2.6
        return a.lerp(c, k) + Vector((.25 * math.sin(q * 16 - t * 5) * q * (1 - q) * 3, 0, .55 * math.sin(q * 11 - t * 4) * q * (1 - q) * 3))

    def anim(t, lt, u):
        f(t)
        co = []
        for i in range(n):
            p = P(i / (n - 1), t)
            w = .06 * (1 + 2 * i / n)
            co += (p.x - w, p.y, p.z - .3 * w, p.x + w, p.y, p.z + .3 * w)
        TP.data.vertices.foreach_set("co", co)
        TP.data.update()
        for i, o in enumerate(MK):
            q = ((i + 1 - (lt * 6) % 1) / 71) ** .75 * .62
            p, p2 = P(q, t), P(q + .005, t)
            d = p2 - p
            o.location = p + Vector((0, -.006, -.02))
            o.rotation_euler = (d.to_track_quat('Y', 'Z').to_euler())
        j = .012 * math.sin(lt * 55)
        place(b, -.32 + j, -.05, 0, .35)
        C.act(t, T.amp(t, "B"), look=(.8, .3), wide=.9, brow=-.4, tilt=.08 * math.sin(lt * 3), arms=(1.35, 1.35), shake=.35, blink=lt - .9)
        CS.location, CS.rotation_euler = (.20 + j, -.42, .98), (0, 7 * lt, .3)
        for o, i in PF:
            q = (lt * .9 + i / 10) % 1
            o.location, o.scale = (.45 + .3 * q + .08 * math.sin(i * 3) * q, -.40, 1.02 + .45 * q), (.02 + .05 * q * (1.2 - q),) * 3
        cam((lerp(-1.3, .1, ease(u)), lerp(-2.3, -3.0, u), lerp(1.5, 1.15, u)), (.12, 0, lerp(1.12, 1.30, u)), 28, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_count(S, T):
    """A brass counter: nine wheels roll and stop one after the other, from left to right, at 150 000 000."""
    space(9)
    E, f = sun((-9, 17, 3.2), 3.4)
    G = globe((8.2, 13, 3.4), 1.1)
    lights((0, 0, .9), 2.)
    go, bk, wh = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("ctb", (.10, .02, .025), .35, coat=.7), K.pbr("ckf2", (.90, .82, .62), .6, coat=.4)
    K.prim("cube", "bx", bk, None, loc=(0, .30, .95), scale=(1.95, .26, .52), bevel=.05, size=2)
    for z in (.52, 1.38):
        K.prim("cube", "bx", go, None, loc=(0, .08, z), scale=(1.98, .10, .05), bevel=.02, size=2)
    for x in (-1.93, 1.93):
        K.prim("cube", "bx", go, None, loc=(x, .08, .95), scale=(.05, .10, .47), bevel=.02, size=2)
    ink = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    WL = []
    for i in range(9):
        x = (i - 4) * .375 + (-.09 if i < 3 else .09 if i > 5 else 0)
        J = K.empty("wl", (x, .12, .95))
        K.prim("cylinder", "w", wh, J, rot=(0, PI / 2, 0), radius=.34, depth=.33, vertices=80, bevel=.012)
        for d in range(10):
            a = 2 * PI * d / 10
            N_ = K.empty("wn", (0, -.342 * math.cos(a), -.342 * math.sin(a)), J)
            N_.rotation_euler.x = a
            V.digits(str(d), ink, .24, .004, .002, N_, (0, 0, -.085))
        WL.append((J, i))
    z = W.ziad((2.42, -.45, 0), -.55)
    tg = (1, 5, 0, 0, 0, 0, 0, 0, 0)
    end = max(2.2, T.we(8) - T.w(8) + .1)

    def anim(t, lt, u):
        f(t)
        G.rotation_euler.z = .3 * lt
        for J, i in WL:
            st = lerp(.7, end, i / 8)
            q = min(1, lt / st)
            tot = tg[i] + 10 * (2 + i)
            J.rotation_euler.x = -2 * PI / 10 * tot * (1 - (1 - q) ** 1.6) * 1
            J.location.z = .95 + .015 * math.exp(-9 * max(0, lt - st)) * math.sin(max(0, lt - st) * 60) * (lt > st)
        hands(z, HANG, ((.36, -.36, 1.10, -.2, .8), (-.46, -.30, 1.12 + .04 * math.sin(lt * 5), .3, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.05, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.6, -5.2, u), lerp(1.3, 1.25, u)), (lerp(-.35, .42, u), 0, lerp(1.0, 1.15, u)), 26, roll=lerp(-.08, .04, u))
        return {}
    return anim


def table(loc=(0, 0, 0)):
    """A tea table with a cloth, a pot, cake. Returns (E, pot)."""
    E = K.empty("tt", loc)
    cl = K.pbr("clo", (.90, .92, .96), .85, sss=.2)
    V.lathe("t0", [(0, .70), (.62, .70), (.64, .69), (.66, .52), (.70, .34)], cl, E, n=90, wave=.05)
    K.prim("cylinder", "t1", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), E, loc=(0, 0, .33), radius=.06, depth=.66, vertices=20)
    pk = K.pbr("prc", (.95, .96, 1), .08, coat=1.)
    bl = K.pbr("prb", (.03, .12, .60), .15, coat=1.)
    PT = K.empty("pt", (0, .12, .70), E)
    V.lathe("p0", [(.07, 0), (.13, .05), (.145, .12), (.10, .20), (.05, .225), (0, .23)], pk, PT, n=50)
    K.prim("torus", "p1", bl, PT, loc=(0, 0, .11), major_radius=.146, minor_radius=.012, major_segments=60)
    K.prim("uv_sphere", "p1", bl, PT, loc=(0, 0, .25), scale=(.028,) * 3)
    K.tube("p2", [(-.13, 0, .08), (-.21, 0, .12), (-.25, 0, .21)], .026, pk, PT, taper=(1.3, .9, .6))
    K.tube("p2", [(.12, 0, .18), (.22, 0, .17), (.21, 0, .07), (.13, 0, .06)], .016, bl, PT)
    for i in range(3):                                                                  # cake
        K.prim("cylinder", "ck", K.pbr("ck%d" % i, ((.85, .55, .25), (.95, .25, .35), (.98, .93, .85))[i], .7, sss=.2), E, loc=(.34, -.10, .735 + .045 * i), radius=.12 - .012 * i, depth=.045, vertices=40, bevel=.008)
    K.prim("uv_sphere", "ck", K.pbr("chr2", (.8, .01, .03), .1, coat=1.), E, loc=(.34, -.10, .875), scale=(.026,) * 3)
    return E, PT


def cup(par=None):
    E = K.empty("cu", (0, 0, 0), par)
    pk, bl = K.pbr("prc", (.95, .96, 1), .08, coat=1.), K.pbr("prb", (.03, .12, .60), .15, coat=1.)
    V.lathe("c0", [(0, 0), (.035, 0), (.062, .04), (.070, .085), (.063, .085), (.050, .03), (0, .015)], pk, E, n=40)
    K.prim("torus", "c1", bl, E, loc=(0, 0, .07), major_radius=.069, minor_radius=.005, major_segments=40)
    K.prim("cylinder", "c2", K.pbr("tea", (.45, .12, .02), .05, coat=1.), E, loc=(0, 0, .068), radius=.060, depth=.004, vertices=40)
    K.prim("torus", "c3", bl, E, loc=(.080, 0, .045), rot=(PI / 2, 0, 0), major_radius=.024, minor_radius=.007, major_segments=24)
    return E


def s_tea(S, T):
    """The same afternoon, on the lawn: porcelain, little fingers in the air. In the sky a dot that is not a cloud."""
    f = day((0, 0, 1))
    meadow(6., 7.)
    TT, PT = table((0, .10, 0))
    F, L_ = carr("carr", (-1.02, .30, 0), .75, 1., hat=True), W.Folk("lady", (1.02, .32, 0), -.75, 1.)
    b = W.burghi()
    c1, c2, c3 = cup(F.B), cup(L_.B), cup()
    EL = Elephant((0, 0, 0), .5, .55)
    HL = K.prim("uv_sphere", "gl", K.pbr("glo", (1, .35, .12), 1., emit=(1, .25, .06), es=.35, alpha=.25), None, segments=40, ring_count=30)
    stm = K.pbr("stm2", (1, 1, 1), 1., sss=.3, alpha=.35)
    PF = [(K.prim("ico_sphere", "pf", stm, None, subdivisions=3), i) for i in range(9)]

    def anim(t, lt, u):
        f(t)
        s = math.sin(lt * 2.6)
        d1, d2 = max(0, s), max(0, -s)
        h1, h2 = (.22, -.38, .92 + .16 * d1), (-.22, -.38, .92 + .16 * d2)
        F.pose(t, look=(.6, -.1), wide=0, brow=.5, a=h1, b=None, nod=-.14 * d1, blink=lt - .9)
        L_.pose(t, look=(-.6, -.1), wide=0, brow=.4, b=h2, a=None, nod=-.14 * d2, blink=lt - 1.3)
        c1.location, c1.rotation_euler = (h1[0] - .02, h1[1] - .08, h1[2] - .01), (.5 * d1, 0, 0)
        c2.location, c2.rotation_euler = (h2[0] + .02, h2[1] - .08, h2[2] - .01), (.5 * d2, 0, PI)
        place(b, .0, .95, .10, 0)
        C.act(t, T.amp(t, "B"), look=(-.5 + 1.0 * (lt > 1.2), .1), wide=.4, brow=.7, tilt=.08 * math.sin(lt * 3), arms=(1.1, 2.0), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda v: v.z)
        c3.location = h + Vector((0, -.04, .04))
        for o, i in PF:
            q = (lt * .5 + i / 9) % 1
            o.location, o.scale = (-.25 - .05 * q + .04 * math.sin(i + q * 5), .22, .92 + .5 * q), (.02 + .05 * q * (1.2 - q),) * 3
        k = .75 + .7 * u
        EL.R.location, EL.R.scale = (lerp(4.4, 3.5, u), 15, lerp(6.4, 5.7, u)), (.55 * k,) * 3
        EL.s = .55 * k
        EL.pose(t, lt * 1.9, look=(-.3, -.4), wide=.4, brow=-.9, trunk=.6)
        HL.location, HL.scale = EL.R.location + Vector((0, 1.5, .9)), (2.0 * k, .3, 1.7 * k)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.3, -4.0, u), lerp(1.0, 1.2, u)), (lerp(-.1, .15, u), .3, lerp(1.10, 1.36, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_window(S, T):
    """A quiet evening room. He reads; behind him, in the window, an eye as big as the house."""
    K.world((.02, .012, .03), 1)
    wp, wh, go = K.pbr("wp8", (.05, .13, .12), .85, bump=.3, bscale=6), K.pbr("hst", (.62, .50, .34), .8, bump=.3, bscale=9), K.pbr("gol", (1, .66, .22), .22, 1.)
    for x, z, a, c in ((-2.4, 1.6, 1.35, 1.7), (2.55, 1.6, 1.2, 1.7), (.15, .20, 1.25, .66), (.15, 3.0, 1.25, .30)):
        K.prim("cube", "w", wp, None, loc=(x, 1.3, z), scale=(a, .06, c), size=2)
    for x, z, a, c in ((-1.06, 1.78, .06, .98), (1.36, 1.78, .06, .98), (.15, .86, 1.28, .07), (.15, 2.70, 1.28, .07), (.15, 1.78, .025, .92), (.15, 1.78, 1.2, .025)):
        K.prim("cube", "w", wh, None, loc=(x, 1.24, z), scale=(a, .07, c), bevel=.012, size=2)
    for i in range(16):
        K.prim('cube', 'fl', K.pbr('flw', (.20, .08, .04), .5, coat=.3, bump=.5, bscale=6), None, loc=(-3 + .4 * i, -.8, -.03), scale=(.195, 2.1, .03), bevel=.006, size=2)
    n, m = 50, 12
    rd = K.pbr("cur", (.55, .015, .03), .75, sss=.1, bump=.2, bscale=20)
    for q, x0 in ((-1, -1.35), (1, 1.65)):
        v = [(x0 + q * -.10 + (i / n - .5) * .62 * (1 - .25 * math.sin(PI * j / m)), 1.10 + .05 * math.sin(i / n * 2 * PI * 6), 2.95 - 2.9 * j / m) for j in range(m + 1) for i in range(n + 1)]
        K.mesh("cu", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], rd)
    A = W.Aurora(((W.RED, W.VIOLET, 22, 0, 12, .75),), 80, 26)
    EL = Elephant((0, 0, 0), .06, 2.6)
    F = carr("carr", (-.55, .1, .16), .35, 1.05)
    ch = K.pbr("arm", (.30, .07, .04), .6, bump=.3, bscale=12, coat=.2)
    K.prim("cube", "c", ch, None, loc=(-.60, .48, .75), rot=(-.12, 0, .35), scale=(.46, .12, .62), bevel=.10, size=2)
    K.prim("cube", "c", ch, None, loc=(-.52, .08, .28), rot=(0, 0, .35), scale=(.44, .40, .16), bevel=.08, size=2)
    from f602_breakfast import gazette
    GZ, O = gazette(F.B)
    lm = K.light("POINT", (-1.5, -.5, 1.7), 16, (1, .66, .32), .12)
    V.lathe("la", [(.16, 0), (.10, .20), (.09, .20), (.15, 0)], K.pbr("lsh", (1, .75, .4), .8, emit=(1, .5, .18), es=1.3), None, n=40).location = (-1.55, .35, 1.55)
    K.prim("cylinder", "la", go, None, loc=(-1.55, .35, .8), radius=.022, depth=1.6, vertices=16)
    K.light("AREA", (1.6, -2.4, 2.4), 30, (1, .75, .55), 1.2, (0, 0, 1))
    RL = K.light("AREA", (.15, 1.15, 1.8), 0, (1, .15, .08), 1.1, (-.3, -1, .9))

    def anim(t, lt, u):
        A.move(t)
        k = ease(u)
        EL.R.location = (lerp(1.6, .6, k), lerp(17, 7.4, k), lerp(-3.4, -4.4, k))
        EL.pose(t, 0, look=(-.3, -.3), wide=.3 + .4 * k, brow=-.3, trunk=.15, blink=lt - max(1.4, T.we(10) - T.w(10)))
        RL.data.energy = 90 * k
        F.pose(t, look=(.3 * math.sin(lt * 3), -.7), wide=-.1, brow=.4, nod=.12, a=(.40, -.44, .80), b=(-.40, -.44, .80), blink=lt - 1.0)
        GZ.location, GZ.rotation_euler = (0, -.50, .80), (-.55, 0, 0)
        for q, o in O:
            o.rotation_euler.z = -q * (.26 + .04 * math.sin(lt * 3))
        cam((lerp(-1.6, .35, k), lerp(-2.6, -3.3, u), lerp(1.0, 1.45, u)), (lerp(-.45, .05, k), .3, lerp(1.05, 1.42, k)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim
