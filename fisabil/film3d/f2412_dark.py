"""FILM 24, scene 12: hide and seek in the dark. For once we see the cave as its people do: by sound."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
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
SOURCES = [(1, 1, "Discover Magazine"), (5, 5, "BBC Wildlife")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_out)), dict(t0=w(0) - .3, f=live(s_eyes)), dict(t0=w(1) - .3, f=live(s_steps)), dict(t0=g(1, .42), f=live(s_ray)), dict(t0=w(2) - .3, f=live(s_smooth)), dict(t0=w(3) - .3, f=live(s_dinner)), dict(t0=g(3, .52), f=live(s_march)),
            dict(t0=w(4) - .3, f=live(s_brown)), dict(t0=w(5) - .3, f=live(s_bucket)), dict(t0=g(5, .42), f=live(s_tailor)), dict(t0=w(6) - .3, f=live(s_idea)), dict(t0=g(6, .45), f=live(s_hide)), dict(t0=e(6) + .1, f=live(s_tap)), dict(t0=e(6) + (w(7) - e(6)) * .62, f=live(s_scream)),
            dict(t0=w(7) - .3, f=live(s_cheat)), dict(t0=w(8) - .3, f=live(s_screws)), dict(t0=w(9) - .3, f=live(s_blind))]


ECHO = [None]


class Echo:
    """The picture that ears make: everything black, sound rings run over the surfaces and light up their lines for a moment. set([(source, radius, strength), ...]): up to three rings of sound; behind each ring the lines of the world glow and fade."""

    def __init__(self, base=.05, step=.085, tail=1.1):
        m = ECHO[0] = bpy.data.materials.new("u_ech")
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        N = nt.nodes.new
        def math_(op, a, b=None, c=None):
            n = N("ShaderNodeMath")
            n.operation = op
            for i, v in enumerate((a, b, c)):
                if v is None:
                    continue
                if isinstance(v, (int, float)):
                    n.inputs[i].default_value = v
                else:
                    nt.links.new(v, n.inputs[i])
            return n.outputs[0]
        P = N("ShaderNodeNewGeometry").outputs["Position"]
        sp = N("ShaderNodeSeparateXYZ")
        nt.links.new(P, sp.inputs[0])
        x, y, z = sp.outputs
        def line(v, st):                                              # thin lines at every st metres
            f = math_("FRACT", math_("DIVIDE", v, st))
            return math_("SMOOTH_MIN", 1, math_("MULTIPLY", math_("MAXIMUM", math_("SUBTRACT", math_("ABSOLUTE", math_("SUBTRACT", f, .5)), .36), 0), 9), .05)
        ln = line(math_("ADD", z, math_("MULTIPLY", y, .22)), step)
        lw = N("ShaderNodeLayerWeight")
        lw.inputs[0].default_value = .35
        rim = math_("POWER", lw.outputs["Facing"], 2.2)
        shape = math_("ADD", math_("MULTIPLY", ln, .55), math_("MULTIPLY", rim, .9))
        glow, ring = base, 0.
        self.W = []
        for i in range(3):
            c = N("ShaderNodeCombineXYZ")
            d = N("ShaderNodeVectorMath")
            d.operation = "DISTANCE"
            nt.links.new(P, d.inputs[0])
            nt.links.new(c.outputs[0], d.inputs[1])
            R_, S_ = N("ShaderNodeValue"), N("ShaderNodeValue")
            b = math_("SUBTRACT", R_.outputs[0], d.outputs["Value"])  # how long ago the ring passed (metres)
            on = math_("GREATER_THAN", b, 0)
            q = math_("MULTIPLY", math_("MULTIPLY", on, math_("EXPONENT", math_("DIVIDE", math_("MULTIPLY", b, -1), tail))), S_.outputs[0])
            r = math_("MULTIPLY", math_("EXPONENT", math_("MULTIPLY", math_("MULTIPLY", b, b), -900)), S_.outputs[0])
            glow, ring = math_("ADD", glow, q), math_("ADD", ring, r)
            self.W.append((c, R_, S_))
        val = math_("ADD", math_("MULTIPLY", shape, glow), math_("MULTIPLY", ring, .8))
        cr = N("ShaderNodeValToRGB")
        el = cr.color_ramp.elements
        el[0].position, el[0].color = 0, (.0, .008, .006, 1)
        el[1].position, el[1].color = 1, (1, .78, .30, 1)
        for p_, c_ in ((.10, (.004, .10, .060, 1)), (.32, (.05, .42, .14, 1)), (.60, (.62, .60, .06, 1))):
            k = el.new(p_)
            k.color = c_
        nt.links.new(val, cr.inputs[0])
        em, out = N("ShaderNodeEmission"), N("ShaderNodeOutputMaterial")
        nt.links.new(cr.outputs[0], em.inputs[0])
        em.inputs[1].default_value = 1.25
        nt.links.new(em.outputs[0], out.inputs[0])
        bpy.context.view_layer.material_override = m                  # from here on the picture is what the ears make of it
        K.world((0, 0, 0), 0)
        for o in bpy.context.scene.objects:
            if o.type == "LIGHT":
                o.hide_render = True

    def set(self, waves):
        for i, (c, R_, S_) in enumerate(self.W):
            p, r, s = waves[i] if i < len(waves) else ((0, 0, 0), -1, 0)
            for j in range(3):
                c.inputs[j].default_value = p[j]
            R_.outputs[0].default_value, S_.outputs[0].default_value = r, s


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def room(seed, k=.6, doors=((-1.9, 1.4, .95), (2.0, 1.3, .85)), kind=1, **kw):
    return U.hall((5.4, 4.8, 3.2), (0, 1.4), seed=seed, kind=kind, k=k, doors=doors, puddles=0, stones=kw.pop("stones", 5), **kw)


def s_out(S, T):
    """Two fingers close on the wick. The flame bows, turns into a red dot; a thread of smoke; the room sinks into black."""
    h = room(201, .9, kind=0)
    z, b = U.ziad(), U.burghi(lamp=False)
    CL, LL, fl = X.candlelamp((.05, -.10, h(0, 0) + .88), watt=26, s=1.15)
    U.key(.45, (0, .3, 1.2))
    LS = [o for o in bpy.context.scene.objects if o.type == "LIGHT" and o != LL]
    E0 = [o.data.energy for o in LS]
    bg = bpy.context.scene.world.node_tree.nodes.get("Background")
    w0 = bg.inputs[1].default_value if bg else 0
    FO = [(o, o.scale.copy()) for o in (fl if isinstance(fl, (list, tuple)) else [fl]) if hasattr(o, "scale")]

    def anim(t, lt, u):
        k = 1 - ease(seg(u, .30, .78))
        z.location, z.rotation_euler = (-.42, .45, h(-.4, .4)), (0, 0, .45)
        zi(T, t, z, A.grip(z, Vector((-.02, -.10, h(0, 0) + 1.34)), -.6, .4), None, 1, yaw=.2, pitch=.18, brows=.3, blink=lt - .6)
        bu(T, t, lt, b, .55, .50, -.55, z=h(.5, .5), look=(-.6, -.2), wide=1.1, brow=.9, tilt=-.04, arms=(1.2, 1.2), blink=lt - 1.1)
        LL.data.energy = 26 * k * (1 + .12 * math.sin(23 * lt))
        for o, e_ in zip(LS, E0):
            o.data.energy = e_ * max(.0, k) ** 1.4
        if bg:
            bg.inputs[1].default_value = w0 * k
        for o, s0 in FO:
            o.scale = s0 * max(.05, k)
        cam((lerp(.40, .05, ease(u)), lerp(-1.45, -1.05, ease(u)), lerp(1.40, 1.30, u)), (.04, .2, lerp(1.30, 1.22, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_eyes(S, T):
    """I cannot see my hand. In the black only two huge eyes; they look left, right, down; beside them, higher up, two calm smaller ones; the big ones jump."""
    b, z = U.burghi(lamp=False), U.ziad(helmet=False)
    K.world((0, 0, 0), 0)
    LB = K.light("SPOT", (0, -1.6, 1.25), 12, (1, .90, .62), .02, (.0, 0, 1.15), None, 13, .35)
    LZ = K.light("SPOT", (-.9, -1.6, 1.75), 0, (1, .90, .62), .02, (-.62, .2, 1.66), None, 6, .4)

    def anim(t, lt, u):
        s = seg(u, .55, .62)
        bu(T, t, lt, b, .28, .25, 0, z=0, look=(.8 * math.sin(3.2 * lt) * (1 - s) - .75 * s, -.4 + .4 * math.sin(2.1 * lt)), wide=.8 + .5 * s, brow=.8, arms=(1.2, 1.6 + .5 * math.sin(9 * lt)), blink=lt - .9)
        z.location, z.rotation_euler = (-.55, .25, -.12), (0, 0, .25)
        zi(T, t, z, None, None, 1, yaw=.15, pitch=.0, brows=.2, blink=lt - lt * .75 / max(u, .01))
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_head"].matrix_world @ Vector((0, -.22, .27))
        LB.location = (p.x, -1.6, p.z)
        LB.rotation_euler = (p - LB.location).to_track_quat("-Z", "Y").to_euler()
        LB.data.energy = 26
        q = Vector((-.50, .02, 1.60))
        LZ.location = (-.50, -1.5, 1.62)
        LZ.rotation_euler = (q - LZ.location).to_track_quat("-Z", "Y").to_euler()
        LZ.data.energy = 30 * ease(seg(u, .48, .56))
        cam((lerp(.18, -.05, ease(u)), lerp(-1.55, -1.30, u), 1.32), (lerp(.12, .0, u), .2, 1.30), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_steps(S, T):
    """So they live. A blind spider walks through the black; every step throws a ring of light over the floor, the stones, the walls: a green and gold map that fades again."""
    h = room(202)
    SP = U.Spider(s=1.35)
    SN, st = U.snail(.7)
    EC = Echo()

    def anim(t, lt, u):
        x = lerp(-1.0, .75, u)
        SP.E.location, SP.E.rotation_euler = (x, .55, h(x, .5) + .02), (0, 0, PI / 2 - .25)
        SP.set(t, walk=9 * lt, feel=.7, wag=.3)
        SN.location, SN.rotation_euler = (1.15, 1.75, h(1.1, 1.7) + .02), (0, 0, PI)
        st(t)
        W_ = []
        for j in range(3):                                            # one ring at every step
            n = math.floor(lt / .62) - j
            if n >= 0:
                a = lt - n * .62
                xs = lerp(-1.0, .75, n * .62 / max(lt / max(u, 1e-3), 1e-3))
                W_.append(((xs + .45 * (-1) ** n, .30, h(xs, .3)), 2.7 * a, 1.0 * math.exp(-.7 * a)))
        EC.set(W_)
        cam((lerp(-.75, .45, ease(u)), lerp(-1.65, -1.40, u), lerp(.95, .75, u)), (lerp(-.25, .30, u), .7, .50), 20, roll=lerp(.06, -.06, u))
        return {}
    return anim


def slab(x0=-3.2, x1=3.2, d=13., hole=(.15, -10.6, 1.35, .9), seed=1):
    """A cut through the ground, its face at y = 0, grass at z 0; the closed cave is a dark bubble in it."""
    n, m = 130, 260
    X_, Z_ = np.meshgrid(np.linspace(x0, x1, n), np.linspace(-d, 0, m))
    v, c = [], []
    for x, z in zip(X_.ravel(), Z_.ravel()):
        f = K.fbm(x * .9, 1.3, z * .9 + seed, 4)
        z2 = z + (.10 * K.fbm(x * 1.4, 7, seed, 3) if z == 0 else 0)
        q = math.hypot((x - hole[0]) / hole[2], (z - hole[1]) / hole[3]) + .10 * K.fbm(x * 2.5, 2., z * 2.5, 3)
        y = -.10 * f + (1.4 * math.sqrt(max(0, 1 - q ** 4)) if q < 1 else 0)
        v.append((x, y, z2))
        c.append(U.strata(max(0, -z * 1.7 + .7 * f + .12 * math.sin(1.4 * x))) * (1 + .3 * f) * (.42 + .58 * (math.sin(4.2 * z + 1.6 * f + .5 * math.sin(1.1 * x)) > -.35)) * (.35 if q < 1 else 1))
    o = K.mesh("slb", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_slb", .85, 1.4, 6), None)
    U.paint(o, np.clip(np.array(c), .004, 1))
    return o


def s_ray(S, T):
    """Not one ray has come in here. A bright yellow ray dives into the earth like a hero, through brown, ochre, cream; gets thinner, slower; and goes out one step before the cave, puff."""
    slab(seed=3)
    A.air("harvest", .55)
    m = K.pbr("u_ray", (1, .70, .15), .4, emit=(1, .62, .10), es=2.2)
    R_ = K.tube("ray", [(0, 0, 0)] * 14, .10, m, None, [.02, .2, .4, .6, .8, .9, 1, 1, 1, 1.05, 1.1, 1.5, 1.2, .1])
    LR = K.light("POINT", (0, -.6, 0), 40, (1, .66, .20), .15)
    LR.visible_glossy = False
    HZ = U.Haze(4, ((-.1, .4), (-.35, -.2), (-9.4, -9.0)), 5, a=.5, r=(.12, .26))
    LC = K.light("AREA", (0, -2.6, 0), 130, (1, .80, .52), 1.6, (0, 0, -4))
    LC.visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .02, .80)
        z = lerp(1.6, -9.25, 1 - (1 - k) ** 1.7)
        th = lerp(1, .30, seg(u, .2, .8)) * (1 - seg(u, .80, .88))
        L_ = lerp(2.6, .55, seg(u, .15, .85))
        A.pts(R_, [(.15 + .10 * (1 - j / 13) * math.sin(9 * lt - 1.1 * j), -.22, z + L_ * (1 - j / 13)) for j in range(14)])
        R_.data.bevel_depth = .10 * max(th, .002)
        LR.location, LR.data.energy = (.15, -.75, z), 60 * th
        HZ.set(t)
        zc = lerp(.3, -8.9, ease(u) * .6 + .4 * (1 - (1 - k) ** 1.7))
        LC.location = (-.8, -2.6, zc + 1.)
        cam((lerp(-.9, .35, ease(u)), lerp(-3.1, -2.7, u), zc + .5), (lerp(-.05, .15, u), 0, zc - lerp(.1, .55, u)), 23, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_smooth(S, T):
    """And where have their eyes gone? A small lamp, a big magnifier: behind it the white face of the spider, as smooth as an egg; Burghi feels for his own eyes to be sure."""
    h = room(203, .45, kind=1)
    SP = U.Spider(s=2.3)
    b = U.burghi(lamp=False)
    MG = K.empty("mag", (0, 0, 0))
    K.prim("torus", "mg", U.BRASS(), MG, rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.020, major_segments=70)
    K.prim("cylinder", "mg", U.WALN(), MG, loc=(0, 0, -.33), radius=.020, depth=.26, vertices=24)
    U.key(.55, (-.2, .3, .9))
    LF = K.light("AREA", (-.9, -1.3, 1.4), 26, (1, .84, .54), .4, (-.45, .4, .75))
    LF.visible_glossy = False

    def anim(t, lt, u):
        SP.E.location, SP.E.rotation_euler = (-.62, .95, h(-.6, .9) + .18), (-.20, 0, .15)
        SP.set(t, feel=.6, chew=.4)
        k = seg(u, .55, .70)
        bu(T, t, lt, b, .55, .45, -.55, z=h(.5, .4), look=(-.8, -.35), wide=1.15, brow=.8, tilt=-.10, nod=.08, arms=(1.62, lerp(1.2, 2.55, ease(k))), blink=lt - 1.5)
        bpy.context.view_layer.update()
        MG.location = claw(-1) + Vector((-.05, -.06, .36))
        MG.rotation_euler = (0, .25 + .04 * math.sin(3 * lt), .15)
        cam((lerp(.10, -.30, ease(u)), lerp(-1.70, -1.35, u), lerp(1.25, 1.10, u)), (lerp(.05, -.12, u), .4, lerp(.95, .92, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


class Eye:
    """An eye as a guest: a white ball with an amber iris, a lid, two arms. set(t, look, lid, L, R)."""

    def __init__(self, r=.36, par=None):
        E = self.E, self.r = K.empty("eyg", (0, 0, 0), par), r
        E = self.E
        B = self.B = K.empty("eyb", (0, 0, 0), E)
        K.prim("uv_sphere", "ey", K.pbr("u_eyw", (.80, .76, .60), .12, coat=1., sss=.2), B, radius=r, segments=64, ring_count=44)
        V.lathe("ey", [(0, r * 1.005), (r * .20, r * 1.0), (r * .42, r * .925), (r * .46, r * .90), (r * .46, r * .86)], K.pbr("u_eyi", (.62, .32, .035), .2, coat=1., bump=.6, bscale=40), B, n=80).rotation_euler.x = PI / 2
        V.lathe("ey", [(0, r * 1.022), (r * .12, r * 1.018), (r * .20, r * 1.0), (r * .2, r * .98)], U.INK(), B, n=60).rotation_euler.x = PI / 2
        K.prim("uv_sphere", "ey", U.CREAM(), B, loc=(-.10 * r, -r * 1.01, .14 * r), radius=.05 * r, segments=16, ring_count=10)
        lm = K.pbr("u_eyl", (.58, .33, .13), .5, sss=.1)
        self.D = K.empty("eyd", (0, 0, 0), E)
        n, q = 40, 16
        P = [(1.05 * r * math.sin(PI * j / q) * math.cos(PI + PI * i / n) * 1., 1.05 * r * math.sin(PI * j / q) * math.sin(PI + PI * i / n), 1.05 * r * math.cos(PI * j / q)) for j in range(q + 1) for i in range(n + 1)]
        self.lid = K.mesh("ey", [(x, y, z) for x, y, z in P], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(q) for i in range(n)], lm, self.D)
        for a in np.linspace(-1.1, 1.1, 7):
            K.tube("ey", [(1.03 * r * math.sin(a), -1.03 * r * math.cos(a), 0), (1.2 * r * math.sin(a), -1.2 * r * math.cos(a), .05 * r), (1.3 * r * math.sin(a), -1.28 * r * math.cos(a), .18 * r)], .014 * r / .36, U.INK(), self.D, [1, .7, .2]).location.z = 0
        self.A = [K.tube("ey", [(0, 0, 0)] * 3, .026, lm, E) for _ in range(2)]

    def set(self, t, look=(0, 0), lid=.3, L=(.5, -.2, -.2), R=(-.5, -.2, -.2)):
        """lid 0 open, 1 shut."""
        self.B.rotation_euler = (-.5 * look[1], 0, .6 * look[0])
        self.D.rotation_euler.x = lerp(-1.75, .25, lid)
        for o, h, q in zip(self.A, (L, R), (1, -1)):
            a, c = Vector((q * self.r * .92, -.05, -.10)), Vector(h)
            A.pts(o, [tuple(a), tuple((a + c) / 2 + Vector((q * .08, 0, -.06))), tuple(c)])


def s_dinner(S, T):
    """Because an eye is expensive. It eats a lot. A fat eye in a restaurant: a napkin, seven empty plates, in goes the eighth; the bill of paper rolls off the table, longer and longer."""
    h = room(204, .95, kind=3)
    EY = Eye(.40)
    cl = mat("u_clg", (.10, .28, .15), .85, bump=.3, bscale=40, col2=(.14, .36, .19), cscale=9)
    K.prim("cylinder", "tt", cl, None, loc=(0, .30, .60), radius=.85, depth=.03, vertices=90, bevel=.01)
    V.lathe("tt", [(.85, .60), (.87, .50), (.865, .35), (.90, .20)], cl, K.empty("tc", (0, .30, 0)), n=120, wave=.05)
    pm = K.pbr("u_plt", (.72, .62, .40), .10, coat=1.)
    PL = []
    for i in range(8):
        e = K.empty("pl", (-.58, .22, .625 + .035 * i))
        V.lathe("pl", [(0, 0), (.11, .0), (.12, .010), (.19, .036), (.192, .042), (.118, .018), (0, .012)], pm, e, n=60)
        PL.append(e)
    CK = K.prim("uv_sphere", "ck", mat("u_cko", (.62, .30, .06), .7, bump=1.2, bscale=20), None, scale=(.075, .075, .055), segments=26, ring_count=18)
    FK = K.empty("fk", (0, 0, 0))
    K.tube("fk", [(0, 0, -.16), (0, 0, .08)], .010, U.BRASS(), FK)
    for x in (-.026, 0, .026):
        K.tube("fk", [(0, 0, .08), (x, 0, .10), (x, 0, .19)], .006, U.BRASS(), FK)
    n = 50
    BL = K.mesh("bil", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("u_ppr", (.80, .74, .54), .8), None)
    INK_ = [K.prim("cube", "bl", U.INK(), None, scale=(.055, .001, .005), size=2) for _ in range(16)]
    U.key(.7, (0, .3, .9))

    def anim(t, lt, u):
        c = (lt * 1.5) % 1
        g = ease(seg(c, .1, .55))
        EY.E.location = (0, .52, 1.02 + .03 * math.sin(9 * lt))
        hnd = Vector((.42 - .32 * g, -.46 + .0 * g, -.28 + .22 * g))
        EY.set(t, (.35 * (1 - g), -.6 + .5 * g), .16 + .26 * (c > .55), hnd, (-.46, -.22, -.24))
        FK.location = EY.E.location + hnd + Vector((0, -.02, .05))
        FK.rotation_euler = (0, -.5 + .2 * g, 0)
        CK.location = FK.location + Vector((-.10 + .02 * g, 0, .20))
        CK.scale = (.075 * max(.001, 1 - 1.02 * seg(c, .50, .60)),) * 3
        m = 3 + int(5 * u + .5)
        for i, e in enumerate(PL):
            e.hide_render = i >= m
            for o in e.children:
                o.hide_render = i >= m
            e.location.x = -.58 + .015 * math.sin(2.1 * i + 5 * lt * (i > 4))
        L_ = lerp(.35, 2.1, u)
        P = []
        for i in range(n):
            s = L_ * i / (n - 1)
            y, z = (.10 - s, .622) if s < .62 else (-.53 - .05 * math.sin(3 * s + 3 * lt), .622 - (s - .62))
            if z < .03:
                y, z = -.55 - (.03 - z) * .8, .03 + .02 * abs(math.sin(20 * s))
            P += [(.36, y, z), (.60, y, z)]
        BL.data.vertices.foreach_set("co", np.array(P, np.float32).ravel())
        BL.data.update()
        for i, o in enumerate(INK_):
            s = L_ - .07 - .085 * i
            o.hide_render = s < .66
            o.location = (.48, -.533 - .05 * math.sin(3 * s + 3 * lt), .622 - (s - .62))
            if .622 - (s - .62) < .05:
                o.hide_render = True
        cam((lerp(.75, -.35, ease(u)), lerp(-1.65, -1.50, u), lerp(1.35, 1.10, u)), (.02, .3, lerp(.84, .88, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def coloured(SP, c, k):
    """Give this spider its own skin: k 0 = colour c, 1 = white."""
    keep = {}
    for o in [SP.E] + list(SP.E.children_recursive):
        for s in list(getattr(o, "material_slots", [])):
            m = s.material
            if m is None:
                continue
            if m.name not in keep:
                q = keep[m.name] = m.copy()
                b = q.node_tree.nodes.get("Principled BSDF")
                i = b.inputs["Base Color"]
                for l in list(i.links):
                    q.node_tree.links.remove(l)
                a = i.default_value
                w = (.78, .70, .50) if max(a[:3]) < .02 or max(a[:3]) > .79 else a
                b.inputs["Base Color"].default_value = tuple(lerp(c[j], w[j], k) for j in range(3)) + (1,)
            q_ = keep[m.name]
            o.data = o.data.copy()                                   # the meshes are shared between all spiders
            o.data.materials[0] = q_


def s_march(S, T):
    """So they vanished, generation after generation. A parade of ancestors: the first brown with eight goggling eyes, the next paler, eyes smaller, legs longer, and the last one white and smooth."""
    h = U.hall((7.5, 4.6, 3.2), (0, 1.4), seed=205, kind=0, k=.95, doors=((-2.6, 1.3, .95), (2.6, 1.3, .95)), puddles=0, stones=3)
    SS = []
    for i in range(5):
        k = i / 4
        s = lerp(.72, 1.0, k)
        SP = U.Spider(s=s)
        coloured(SP, (.30, .12, .02), k ** 1.7)
        for e, q, a, j in SP.L:
            e.scale = (lerp(.62, 1.12, k),) * 3
        r = lerp(.044, .0, min(1, k * 1.25))
        if r > .004:
            for x, z_, f in ((-.036, .046, 1), (.036, .046, 1), (-.088, .030, .7), (.088, .030, .7), (-.02, .0, .6), (.02, .0, .6)):
                K.prim("uv_sphere", "se", U.CREAM(), SP.B, loc=(x, -.108 + .3 * abs(x), z_), radius=r * f, segments=20, ring_count=14)
                K.prim("uv_sphere", "se", U.INK(), SP.B, loc=(x * 1.02, -.108 + .3 * abs(x) - r * f * .72, z_ + .003), radius=r * f * .5, segments=16, ring_count=10)
        SS.append(SP)
    U.key(.65, (0, .6, .7))

    def anim(t, lt, u):
        for i, SP in enumerate(SS):
            x = -1.95 + 1.02 * i + .25 * (u - .5)
            SP.E.location = (x, .75 + .10 * (i % 2), h(x, .7) + .02 + .04 * abs(math.sin(5 * lt + i)))
            SP.E.rotation_euler.z = .30
            SP.set(t + i, walk=7 * lt + i, feel=.3 + .15 * i, wag=.4)
        x = lerp(-1.95, 1.75, ease(u))
        cam((x + .15, lerp(-.75, -.95, u), lerp(.62, .72, u)), (x + .05, .7, .30), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_brown(S, T):
    """And the colour too? He holds a paint chart to the white spider: brown, ochre, green, none of them fits; the spider sneezes, the chart is white."""
    h = room(206, .8, kind=3)
    SP = U.Spider(s=1.5)
    b = U.burghi(lamp=False)
    CH = K.empty("pch", (0, 0, 0))
    K.prim("cube", "pc", K.pbr("u_ppr", (.80, .74, .54), .8), CH, scale=(.30, .008, .17), size=2, bevel=.006)
    CO = ((.30, .12, .02), (.62, .36, .06), (.12, .32, .08), (.55, .17, .03), (.42, .30, .14), (.10, .30, .24))
    SW, MS = [], []
    for i, c in enumerate(CO):
        m = K.pbr("u_sw%d" % i, c, .35, coat=.6)
        MS.append(m.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
        K.prim("cube", "pc", m, CH, loc=(-.19 + .19 * (i % 3), -.010, .072 - .144 * (i // 3)), scale=(.080, .005, .058), size=2, bevel=.004)
    U.key(.65, (0, .4, 1.0))

    def anim(t, lt, u):
        j = math.exp(-6 * max(0, lt - .62 * lt / max(u, 1e-3))) if u > .62 else 0
        SP.E.location, SP.E.rotation_euler = (-.72, .80, h(-.7, .8) + .22), (.35 * j, 0, .55)
        SP.set(t, feel=.6, chew=j, crouch=.15 * j)
        bu(T, t, lt, b, .52, .40, -.55, z=h(.5, .4), look=(-.7, -.2), wide=.9 + .3 * (u > .62), brow=.9, tilt=.08 * math.sin(4 * lt), arms=(1.75, 1.2), blink=lt - .8)
        bpy.context.view_layer.update()
        CH.location = claw(-1) + Vector((-.16, -.12, .10))
        CH.rotation_euler = (.1, .06 * math.sin(4 * lt) + .3 * j, .10)
        k = seg(u, .62, .72)
        for i, c in zip(MS, CO):
            i.default_value = tuple(lerp(a, w, k) for a, w in zip(c, (.78, .70, .50))) + (1,)
        cam((lerp(-.35, .15, ease(u)), lerp(-1.70, -1.50, u), lerp(1.10, 1.15, u)), (lerp(-.10, .0, u), .4, .90), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bucket(S, T):
    """The colour too. A brown ancestor stands under a dripping roof; drop after drop the brown runs off him into a copper bowl; under it he is white; he shakes himself."""
    h = room(207, .85, kind=1)
    z0 = h(0, .6)
    V.lathe("bw", [(0, .0), (.40, .0), (.62, .05), (.78, .16), (.80, .19), (.765, .185), (.60, .08), (0, .035)], U.COPPER(), K.empty("bwl", (0, .60, z0 + .01)), n=110)
    PO = K.prim("cylinder", "bwp", K.pbr("u_pnt", (.30, .12, .02), .08, coat=1.), None, loc=(0, .60, z0 + .06), radius=.58, depth=.02, vertices=80)
    SP = U.Spider(s=1.25)
    coloured(SP, (.30, .12, .02), 0)
    IN = []
    for o in SP.E.children_recursive:
        for s in list(getattr(o, "material_slots", [])):
            i = s.material.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
            if i not in IN:
                IN.append(i)
    n = 70
    D_ = W.Dots(n, (.34, .14, .025), .0, "u_brd2")
    D2 = W.Dots(60, (.80, .84, .66), .1, "u_wtd")
    r_ = np.random.default_rng(3).random((n, 4))
    U.key(.65, (0, .5, .8))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .80))
        for i in IN:
            i.default_value = tuple(lerp(a, w, k) for a, w in zip((.30, .12, .02), (.78, .70, .50))) + (1,)
        SP.E.location = (.02 * math.sin(38 * lt) * (u > .82), .60, z0 + .13)
        SP.E.rotation_euler = (0, 0, .25 * math.sin(.9 * lt) + .12 * math.sin(38 * lt) * (u > .82))
        SP.set(t, feel=.5, wag=.7)
        q = (lt * 1.1 + r_[:, 0]) % 1
        a = 6.283 * r_[:, 1]
        rr = .10 + .38 * r_[:, 2]
        D_.set(np.column_stack([rr * np.cos(a), .60 + rr * np.sin(a) * .8, z0 + .42 - .25 * r_[:, 2] - .30 * q * q]), (.006 + .012 * r_[:, 3]) * (1 - k) ** .5 * (q < .95) + 1e-6)
        q = (lt * 1.3 + r_[:60, 1]) % 1
        D2.set(np.column_stack([.5 * (r_[:60, 0] - .5), .60 + .5 * (r_[:60, 2] - .5), z0 + 2.2 - 1.7 * q * q]), .006 + .008 * r_[:60, 3])
        PO.location.z = z0 + lerp(.05, .12, k)
        PO.scale = (lerp(.9, 1.15, k), lerp(.9, 1.15, k), 1)
        cam((lerp(-.85, .55, ease(u)), lerp(-1.15, -.95, u), lerp(1.05, .85, u)), (0, .6, lerp(.36, .40, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_tailor(S, T):
    """And the legs and feelers grew long. At the tailor's: two cooks pull a leg out like warm caramel, a third measures; the spider tries a step on its new stilts and is suddenly tall."""
    h = room(208, .9, kind=3)
    SP = U.Spider(s=1.15)
    CS = [U.Cook((s * 1.28, .35, h(s * 1.2, .3)), -s * 1.1, .85, i) for i, s in enumerate((-1, 1))]
    FE = [K.tube("fel", [(0, 0, 0)] * 6, .014, U.PALE(), None, [1, .9, .7, .5, .35, .2]) for _ in range(2)]
    TP = U.Tape()
    U.key(.65, (0, .5, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .70)) + .10 * math.exp(-5 * max(0, u - .7)) * math.sin(26 * (u - .7)) * (u > .7)
        H = lerp(.20, .78, k)
        SP.E.location = (.02 * math.sin(2 * lt), .75, h(0, .7) + H - .20)
        SP.set(t, feel=.35)
        for e, q, a, i in SP.L:                                       # longer legs: stretched down and out
            e.scale = (1.0 + .45 * k, 1, 1)
            y = .02 + .78 * k
            e.rotation_euler = (0, y, a if q > 0 else PI - a)
        bpy.context.view_layer.update()
        for o, q in zip(FE, (-1, 1)):
            L_ = lerp(.12, .95, k)
            A.pts(o, [tuple(SP.B.matrix_world @ Vector((q * (.04 + .55 * L_ * f), -.10 - .55 * L_ * f, .05 + .50 * L_ * math.sin(2.2 * f) + .04 * math.sin(4 * lt + 4 * f + q) * f))) for f in [i / 5 for i in range(6)]])
        for i, c in enumerate(CS):
            s = (-1, 1)[i]
            p = .5 + .5 * math.sin(6 * lt)
            c.set(t + i, talk=.6 * p, look=(-s * .8, .4), L=(.18, -.14, .34 + .04 * p), R=(-.18, -.14, .34 + .04 * p), lean=s * .18 * p)
        TP.set((.98, .30, h(1, .3) + .05), (.98, .30, h(1, .3) + .10 + H), up=(1, 0, 0), sag=0)
        cam((lerp(.55, -.45, ease(u)), lerp(-1.75, -1.60, u), lerp(.45, .75, u)), (0, .6, lerp(.40, .82, ease(u))), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_idea(S, T):
    """Let us play hide and seek! He claps, turns on his wheel, ties a scarf round the spider's face, where there are no eyes."""
    h = room(209, .85, kind=0)
    b = U.burghi(lamp=False)
    SP = U.Spider(s=1.6)
    sc = K.pbr("u_scf", (.72, .21, .02), .8, bump=.5, bscale=40)
    BF = K.empty("bfd", (0, 0, 0), SP.B)
    V.lathe("bf", [(.112, -.022), (.118, .0), (.112, .026), (.104, .026), (.104, -.022)], sc, K.empty("bfr", (0, -.024, .008), BF), n=60).scale = (.92, 1.12, 1.25)
    for q in (-1, 1):
        K.tube("bf", [(q * .015, .02, .075), (q * .055, .035, .125), (q * .095, .05, .085)], .014, sc, BF, [.5, 1, 1.4])
    U.key(.68, (0, .4, 1.0))

    def anim(t, lt, u):
        SP.E.location, SP.E.rotation_euler = (.78, .85, h(.7, .8) + .06), (0, 0, -.35)
        SP.set(t, feel=.9, wag=.5)
        c = abs(math.sin(9 * lt)) * (u < .5)
        bu(T, t, lt, b, -.42, .42, .15 + 6.283 * ease(seg(u, .50, .85)), z=h(-.4, .4) + .05 * c, look=(.5, -.05), wide=.7, brow=1, tilt=.07 * math.sin(5 * lt), arms=(2.0 + .4 * c, 2.0 + .4 * c), blink=lt - 1.2)
        cam((lerp(.50, -.25, ease(u)), lerp(-1.80, -1.65, u), lerp(1.15, 1.25, u)), (lerp(.05, .0, u), .4, .92), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hide(S, T):
    """I shall hide, and nobody will find me! Behind a drip stone as thin as a broom stands the round robot, eyes shut, sure that nobody sees him; hat, belly and tie stick out on both sides."""
    h = room(210, .8, kind=1)
    b = U.burghi(lamp=False)
    st = mat("u_dst", (.60, .42, .15), .4, bump=.6, bscale=9, coat=.7)
    V.lathe("stg", [(.30, 0), (.17, .10), (.10, .32), (.085, .8), (.075, 1.3), (.085, 1.7), (.05, 1.95), (0, 2.02)], st, K.empty("stg", (.0, .02, h(0, 0) - .03)), n=50)
    U.key(.62, (0, .3, 1.0))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .28))
        pe = seg(u, .55, .65) * (1 - seg(u, .78, .86))
        bu(T, t, lt, b, lerp(1.6, .02, k), .50, lerp(-1.2, .0, k), z=h(0, .5) + .05 * abs(math.sin(14 * lt)) * (k < 1), look=(-.7 * pe, 0), wide=.3 + .7 * pe, brow=.6, tilt=.05 * math.sin(3 * lt), arms=(.95, .95), blink=9 if k < 1 or pe > 0 else .09)
        cam((lerp(-.85, .35, ease(u)), lerp(-1.75, -1.60, u), lerp(1.05, 1.15, u)), (lerp(.12, .0, u), .4, .95), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_tap(S, T):
    """One second of black. From his trembling screws ring after ring; behind him the lines of a long white leg appear; it rises, waits, taps his shoulder."""
    h = room(210, .8, kind=1)
    b = U.burghi(lamp=False)
    V.lathe("stg", [(.30, 0), (.17, .10), (.10, .32), (.085, .8), (.075, 1.3), (.085, 1.7), (.05, 1.95), (0, 2.02)], U.CREAM(), K.empty("stg", (-.55, .10, h(0, 0) - .03)), n=50)
    SP = U.Spider(s=2.6)
    LG = K.tube("lg", [(0, 0, 0)] * 5, .030, U.PALE(), None, [1.2, 1, .8, .6, .3])
    EC = Echo(.07, .075)

    def anim(t, lt, u):
        SP.E.location, SP.E.rotation_euler = (.95, 1.45, h(.9, 1.4) + .35), (0, 0, -.45)
        SP.set(t, feel=.2)
        j = .008 * math.sin(60 * lt)
        bu(T, t, lt, b, -.05 + j, .45, .1, z=h(0, .4), look=(-.4, .1), wide=.8, brow=.6, tilt=.02 * math.sin(50 * lt), arms=(1.0, 1.0), blink=9)
        k = ease(seg(u, .15, .55))
        tp = abs(math.sin(PI * 2 * seg(u, .60, 1.))) * .10 * (u > .60)
        a, c = Vector((.75, 1.15, .75)), Vector((.26, .42, h(0, .4) + .72 + tp))
        q = a.lerp(c, k)
        A.pts(LG, [tuple(a), (lerp(a.x, .72, k), .95, lerp(.9, 1.45, k)), (lerp(a.x, .55, k), .75, lerp(.8, 1.35, k)), tuple(q.lerp(Vector((q.x + .08, q.y + .1, q.z + .25)), .5)), tuple(q)])
        EC.set([((-.05, .3, .62), 2.6 * ((lt + d) % .75), 1.0 * math.exp(-1.1 * ((lt + d) % .75))) for d in (0, .375)] + ([((.26, .3, .75), 2.6 * max(0, (u - .60)) * 2.2, 1.2)] if u > .60 else []))
        cam((lerp(-.45, .20, ease(u)), lerp(-1.65, -1.40, u), lerp(1.15, 1.10, u)), (lerp(.0, .12, u), .5, .92), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_scream(S, T):
    """AAAH! The lamp is on again: Burghi hangs with both claws from the roof, hat still in the air below him; the spider waves politely."""
    h = room(211, 1.05, kind=0)
    b = U.burghi(lamp=False)
    HT, TI = bpy.data.objects["bhat"], bpy.data.objects["btie"]
    r0 = HT.location.copy()
    SP = U.Spider(s=1.5)
    CL, LL, fl = X.candlelamp((-.95, .35, h(-.9, .3)), watt=30, s=1.0)
    st = mat("u_dst", (.60, .42, .15), .4, bump=.6, bscale=9, coat=.7)
    for i, x in enumerate((-.32, .34)):
        K.prim("cone", "stl", st, None, loc=(x + .1, .50, 2.55), rot=(PI, 0, 0), radius1=.16, radius2=.02, depth=.9, vertices=28)
    U.key(.72, (0, .4, 1.3))

    def anim(t, lt, u):
        k = 1 - (1 - seg(lt, .0, .28)) ** 2
        z_ = lerp(0, .52, k) + .03 * math.sin(14 * lt) * math.exp(-2 * lt)
        bu(T, t, lt, b, .10, .45, .12 * math.sin(5 * lt), z=h(0, .4) + z_, look=(.1, -.6), wide=1.35, brow=1, tilt=.04 * math.sin(45 * lt), arms=(2.95, 2.95), blink=9)
        HT.location = r0 + Vector((0, 0, max(-.02, 1.3 * lt - 2.6 * lt * lt)))
        TI.rotation_euler = (-2.0 * (1 - k) - .1, .2 * math.sin(9 * lt), 0)
        SP.E.location, SP.E.rotation_euler = (.80, .75, h(.8, .7) + .04), (0, 0, -.5)
        SP.set(t, feel=1., wag=1.)
        cam((lerp(-.25, .25, ease(u)), lerp(-1.45, -1.85, ease(u)), lerp(.75, .60, u)), (.10, .4, lerp(1.22, 1.32, u)), 19, roll=lerp(.09, -.05, u) + .012 * math.sin(50 * lt) * math.exp(-3 * lt))
        return {}
    return anim


def s_cheat(S, T):
    """Cheat! How did it find me? Burghi lifts the scarf from the spider's face with one claw: nothing; lets it snap back; looks underneath again."""
    h = room(212, .9, kind=3)
    b = U.burghi(lamp=False)
    z = U.ziad()
    SP = U.Spider(s=1.9)
    sc = K.pbr("u_scf", (.72, .21, .02), .8, bump=.5, bscale=40)
    BF = K.empty("bfd", (0, 0, 0), SP.B)
    V.lathe("bf", [(.112, -.022), (.118, .0), (.112, .026), (.104, .026), (.104, -.022)], sc, K.empty("bfr", (0, -.024, .008), BF), n=60).scale = (.92, 1.12, 1.25)
    U.key(.68, (0, .4, 1.0))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-1.02, 1.05, h(-1., 1.)), (0, 0, .5)
        zi(T, t, z, None, None, 1, yaw=.35, pitch=.10, brows=.5, lids=-.1, blink=lt - .6)
        SP.E.location, SP.E.rotation_euler = (.72, .85, h(.7, .8) + .16), (0, 0, -.40)
        SP.set(t, feel=.4, chew=.5 * abs(math.sin(3 * lt)))
        k = seg(u, .20, .34) * (1 - seg(u, .46, .50)) + seg(u, .70, .82)
        BF.location.z, BF.rotation_euler.x = .075 * k, -.35 * k
        bu(T, t, lt, b, -.18, .40, .62, z=h(-.1, .4), look=(.7, -.2), wide=1., brow=-.6, tilt=.09 * math.sin(4 * lt), nod=.05, arms=(1.2 + .3 * math.sin(7 * lt), 1.55 + .15 * k), blink=lt - 1.3)
        cam((lerp(.45, -.15, ease(u)), lerp(-1.75, -1.60, u), 1.18), (lerp(.08, .02, u), .5, .92), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_screws(S, T):
    """It heard your screws tremble. As the spider hears him: a robot drawn in rings; at the neck, the claws, the wheel every screw jingles and sends its own circle."""
    h = room(213, .6, kind=1)
    b = U.burghi(lamp=False)
    SC = []
    for i, (x, y, z_) in enumerate(((-.27, .16, .60), (.27, .16, .60), (-.16, .10, .42), (.16, .10, .42), (0, .02, .86))):
        e = K.empty("scr", (x, y, h(0, .4) + z_))
        K.prim("cylinder", "sc", U.BRASS(), e, rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=6, bevel=.006)
        K.prim("cube", "sc", U.INK(), e, loc=(0, -.028, 0), scale=(.034, .004, .007), size=2)
        SC.append((e, Vector((x, y, h(0, .4) + z_))))
    EC = Echo(.10, .055, .8)

    def anim(t, lt, u):
        j = .006 * math.sin(70 * lt)
        bu(T, t, lt, b, j, .45, .05, z=h(0, .4), look=(.3 * math.sin(3 * lt), .1), wide=1.1, brow=.9, tilt=.025 * math.sin(55 * lt), arms=(1.3 + .05 * math.sin(60 * lt), 1.3 - .05 * math.sin(60 * lt)), blink=9)
        for i, (e, p) in enumerate(SC):
            e.location = p + Vector((.010 * math.sin(61 * lt + i), 0, .010 * math.sin(73 * lt + 2 * i)))
            e.rotation_euler.y = .5 * math.sin(47 * lt + i)
        W_ = []
        for d in range(3):
            a = (lt + .3 * d) % .9
            n = int((lt + .3 * d) / .9) + 2 * d
            W_.append((tuple(SC[n % 5][1]), 2.0 * a, 1.1 * math.exp(-1.6 * a)))
        EC.set(W_)
        cam((lerp(.65, -.35, ease(u)), lerp(-1.55, -1.25, u), lerp(.80, 1.05, u)), (lerp(.03, .0, u), .4, lerp(.82, .98, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_blind(S, T):
    """In the dark... we are the blind ones. The map of sound: Ziad and Burghi grope with stretched arms and bump into each other; around them, sure and quick, spider, snail and king go their ways."""
    h = U.hall((6.4, 5.4, 3.3), (0, 1.8), seed=214, kind=1, k=.6, doors=((-2.0, 1.4, 1.), (2.1, 1.3, .9)), puddles=0, stones=8)
    z, b = U.ziad(), U.burghi(lamp=False)
    SP = [U.Spider(s=1.1), U.Spider(s=.8)]
    SN, st = U.snail(.55)
    KG = U.King(2.6, .10, crown=True)
    EC = Echo(.075, .09, 1.6)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .60))
        r = .05 * math.exp(-6 * max(0, u - .6)) * (u > .6)
        z.location, z.rotation_euler = (lerp(-1.25, -.46, k) - r, .75, h(-.5, .7)), (0, 0, lerp(1.1, .9, k))
        s = math.sin(2.4 * lt)
        zi(T, t, z, (.24, -.52, 1.25 + .06 * s, -.1, .4), (-.24, -.52, 1.20 - .06 * s, -.1, .4), 1, yaw=.3 * math.sin(1.7 * lt), pitch=-.06, brows=.8, blink=9)
        bu(T, t, lt, b, lerp(1.25, .42, k) + r, .60, lerp(-1.1, -.9, k), z=h(.4, .6), look=(.6 * math.sin(2 * lt), .2), wide=1.1, brow=.9, tilt=.08 * s, arms=(1.6 + .1 * s, 1.6 - .1 * s), blink=9)
        for i, sp in enumerate(SP):
            q = (-1) ** i
            x = q * lerp(1.9, -1.5, u)
            y = (1.9, -.25)[i]
            sp.E.location, sp.E.rotation_euler = (x, y, h(x, y) + .02), (0, 0, -q * PI / 2)
            sp.set(t, walk=13 * lt, feel=.7)
        SN.location, SN.rotation_euler = (lerp(-1.4, -1.0, u), 1.7, h(-1.2, 1.7) + .02), (0, 0, 0)
        st(t)
        f = lerp(.4, 5.0, u)
        KG.lay(lambda s_: (2.0 - .95 * (f - s_), 1.35 + .18 * math.sin(1.6 * (f - s_)), h(0, 1.3) + .10), t, 15 * lt)
        P = ((.42, .4, .1), (-.45, .6, .05), (0, .6, 1.0))
        W_ = []
        for d in range(3):
            a = (lt * .9 + d / 3) % 1
            W_.append((P[d], 3.6 * a, 1.0 * (1 - a)))
        if u > .6:
            W_[2] = ((0, .6, 1.0), 5.5 * (u - .6) / .4, 1.2 * (1 - (u - .6) / .4))
        EC.set(W_)
        cam((lerp(-.35, .40, ease(u)), lerp(-1.75, -2.35, ease(u)), lerp(1.15, 1.75, ease(u))), (0, .8, lerp(.98, .72, u)), 20, roll=lerp(.05, -.06, u))
        return {}
    return anim


def lit(f):
    """Before each shot: the ordinary materials again (Echo switches them off)."""
    def g(S, T):
        bpy.context.view_layer.material_override = None
        return f(S, T)
    g.__name__, g.__doc__ = f.__name__, f.__doc__
    return g


for n_, f_ in list(globals().items()):
    if n_.startswith("s_") and callable(f_):
        globals()[n_] = lit(f_)
