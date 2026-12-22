"""FILM 4, scene 10: the weapon. It weighs nothing.

Lines: 0 B where is the weapon? the bag is empty! | 1 Z come closer | 2 B this is... a speck of dust! | 3 Z the dust rose and covered the whole Earth | 4 B the dust killed the king?! | 5 Z it hid the Sun. so the plants went hungry for almost two years |
6 Z and the Earth grew colder. fifteen degrees! | 7 B wait. no sun, no plants | 8 Z and no plants, no food for the big ones | 9 B and without those big ones... | 10 B Ziad. the judge is looking at us | 11 Z do not finish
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
    from f403_accused import stand
    from f404_charge import globe
    from f406_line import warm
    from f408_play import night
    from f409_hit import vapour
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_dom1",)
SOURCES = [(3, 6, "Nature Geoscience (2023)")]
SKY = dict(top=(.03, .035, .07), mid=(.14, .15, .22), low=(.62, .46, .36), sun=(.4, 1, .20), k=.9)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bag)), dict(t0=w(1) - .3, f=live(s_closer)), dict(t0=w(2) - .3, f=live(s_world)), dict(t0=w(3) - .3, f=live(s_shroud)), dict(t0=w(4) - .3, f=live(s_duster)),
            dict(t0=w(5) - .3, f=live(s_hungry)), dict(t0=w(6) - .3, f=live(s_cold)), dict(t0=w(7) - .3, f=live(s_dom1)), dict(t0=w(8) - .3, f=live(s_dom2)), dict(t0=w(9) - .3, f=live(s_dom3)),
            dict(t0=w(10) - .3, f=live(s_behind)), dict(t0=w(11) - .3, f=live(s_hush))]


def greyplace(seed, n=30, r0=6.):
    return Q.jungle(seed, n=n, r0=r0, **SKY)


def grain(r=1., seed=1, sub=6):
    """A grain of dust, close: a grey broken world with glitter in it."""
    m = K.pbr("grn", (.40, .36, .36), .9, bump=1., bscale=7, col2=(.20, .18, .20), cscale=3)
    o = K.prim("ico_sphere", "gr", m, None, subdivisions=sub, radius=r)
    for w in o.data.vertices:
        d = w.co.normalized()
        n = K.fbm(d.x * 1.3 + seed, d.y * 1.3, d.z * 1.3, 6)
        c = K.ridge(d.x * 1.7 + seed, d.y * 1.7, d.z * 1.7, 4)
        w.co = d * r * (1 + .32 * n + .16 * c - .08)
    return o


def bag(par=None):
    """A clear evidence bag with a zip and a red band."""
    E = K.empty("bag", (0, 0, 0), par)
    m = K.pbr("bgm", (.75, .92, 1), .05, coat=1., alpha=.20, bump=.25, bscale=6)
    n, k = 40, 30
    for q in (-1, 1):
        v = []
        for j in range(k + 1):
            z = -.26 + .52 * j / k
            for i in range(n + 1):
                x = -.20 + .40 * i / n
                b = (1 - (x / .20) ** 4) * (1 - ((z + .02) / .27) ** 4)
                v.append((x, q * (.050 * max(0, b) + .008 * K.fbm(x * 14, z * 14, q, 3)), z))
        K.mesh("b0", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(k) for i in range(n)], m, E)
    K.prim("cube", "b1", K.pbr("bgr", (.90, .05, .05), .4, coat=.6), E, loc=(0, 0, .255), scale=(.205, .012, .022), bevel=.006, size=2)
    K.prim("cube", "b2", K.pbr("bgw", (.97, .96, .92), .6), E, loc=(0, -.052, -.16), scale=(.12, .002, .055), size=2)
    return E


def s_bag(S, T):
    """One big eye behind a lot of nothing."""
    h, P = greyplace(101, 28)
    b = Q.burghi(True)
    B = bag()
    V = Q.Volcano(.8)
    V.R.location, V.R.rotation_euler.z = (1.35, 1.5, 0), -.2
    warm(1., (0, 0, 1.3))

    def anim(t, lt, u):
        Q.sway(P, t)
        place(b, -.12, 0, 0, .06)
        q = math.sin(lt * 7) * (lt > 1.2)
        C.act(t, T.amp(t, "B"), look=(.3, .1), wide=.5, brow=.7, yaw=-.05, tilt=.08 * math.sin(lt * 3), arms=(1.6, 1.95), blink=lt - .8)
        B.location = (lerp(.05, .24, ease(seg(lt, .7, 1.2))), -.56, 1.36 + .03 * q)
        B.rotation_euler = (.10 * q, .10 * math.sin(lt * 5), .10 * math.sin(lt * 2))
        V.pose(t, look=(-.8, 0), smile=0, brow=.2, blink=lt - 1.1)
        cam((lerp(-.9, .3, ease(u)), lerp(-2.2, -1.9, u), lerp(1.1, 1.4, u)), (.10, 0, 1.28), 30, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_closer(S, T):
    """Ziad's finger. The lens. And down we go."""
    h, P = greyplace(102, 24)
    z = Q.ziad((-.32, .25, 0), .25)
    B = bag()
    B.location, B.scale = (.22, -.30, 1.40), (1.25,) * 3
    br = K.pbr("mgb", (.95, .58, .16), .2, 1.)
    L = K.empty("lens", (.20, -.46, 1.36))
    K.prim("torus", "l0", br, L, rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.014, major_segments=80)
    K.prim("cylinder", "l1", K.pbr("mgh", (.35, .03, .04), .35, coat=.8), L, loc=(.13, 0, -.24), rot=(0, -.5, 0), radius=.020, depth=.26, vertices=32, bevel=.008)
    g = grain(.012, 3, 4)
    g.location = (.20, -.42, 1.36)
    gl = K.light("POINT", (.05, -.60, 1.55), 1.6, (1, .85, .6), .03)
    warm(.9, (0, 0, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        hands(z, ((.44, -.26, 1.14, .2, .5), (-.18, -.32, 1.10, .1, .5)))
        K.face(z, brows=.15, lids=-.25, jaw=T.amp(t, "Z"), yaw=.25, pitch=.08, blink=lt - .6)
        k = ease(seg(lt, .25, max(.6, u and lt / max(u, 1e-3))))
        g.rotation_euler = (lt, lt * .7, 0)
        c = Vector((lerp(.75, .22, k), lerp(-1.9, -.53, k), lerp(1.55, 1.365, k)))
        cam(tuple(c), (lerp(.0, .20, k), 0 if k < .01 else lerp(0, -.42, k), lerp(1.45, 1.36, k)), 32, roll=lerp(-.05, .25, k))
        return {}
    return anim


def s_world(S, T):
    """It is a whole country. He stands on it."""
    K.world((.20, .17, .20), .6)
    o = grain(2.6, 1, 7)
    o.location = (0, 0, -2.75)
    b = Q.burghi(True)
    r = random.Random(3)
    OT = []
    for i in range(14):
        g = grain(r.uniform(.25, .9), i + 2, 5)
        p = Vector((r.uniform(-8, 8), r.uniform(4, 13), r.uniform(-2.5, 5)))
        OT.append((g, p, r.uniform(-1, 1)))
    gm = K.pbr("gli", (.95, .85, .70), .08, 1., emit=(1, .7, .4), es=.3)
    dg = bpy.context.evaluated_depsgraph_get()
    zt = max(v.co.z for v in o.data.vertices if math.hypot(v.co.x, v.co.y) < .25) - 2.75
    for i in range(60):
        v = o.data.vertices[r.randrange(len(o.data.vertices))]
        if v.co.z > .8:
            K.prim("ico_sphere", "gl", gm, o, loc=v.co * .995, subdivisions=1, radius=r.uniform(.02, .05))
    K.light("AREA", (-4, -2, 5), 900, (1, .82, .62), 1.6, (0, 0, .4))
    K.light("AREA", (4, 5, 3), 700, (.55, .6, 1), 2.5, (0, 0, .5))

    def anim(t, lt, u):
        place(b, 0, 0, zt - .02, lerp(-.8, .3, ease(seg(lt, .1, .9))))
        bpy.data.objects["wheel"].rotation_euler.x = lt * 2
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 2.5), .1), wide=.6, brow=1, tilt=.08 * math.sin(lt * 3), arms=(1.1, 1.1), blink=lt - 1.)
        for g, p, s in OT:
            g.location = p + Vector((.25 * math.sin(lt * .8 + s * 9), 0, .25 * math.cos(lt * .7 + s * 7)))
            g.rotation_euler = (lt * s * .5, lt * .3, s)
        d = ease(u)
        cam((lerp(.6, -1.6, d), lerp(-1.9, -6.2, d), zt + lerp(1.25, 1.9, d)), (0, 0, zt + lerp(1.05, .35, d)), 27, roll=lerp(-.14, .07, u))
        return {}
    return anim


def s_shroud(S, T):
    """The blue goes out, from one side to the other."""
    night()
    G = globe(None, 1.55)
    d0 = Vector((-.55, -.70, .45)).normalized()

    def veil(r, seed, c0, c1, soft):
        """A shell of dust whose edge travels away from the place of the hit."""
        m = bpy.data.materials.new("veil")
        m.use_nodes = True
        nt = m.node_tree
        N, L = nt.nodes.new, nt.links.new
        tc, dt, ns, n2, rp = N("ShaderNodeTexCoord"), N("ShaderNodeVectorMath"), N("ShaderNodeTexNoise"), N("ShaderNodeTexNoise"), N("ShaderNodeValToRGB")
        dt.operation, dt.inputs[1].default_value = "DOT_PRODUCT", tuple(d0)
        mp = N("ShaderNodeMapping")
        mp.inputs["Location"].default_value, mp.inputs["Scale"].default_value = (seed, 0, 0), (1.2, 1.2, 2.4)
        ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value, ns.inputs["Distortion"].default_value = 1.6, 12., 1.8
        n2.inputs["Scale"].default_value, n2.inputs["Detail"].default_value, n2.inputs["Distortion"].default_value = 2.6, 12., 2.4
        L(tc.outputs["Object"], dt.inputs[0])
        L(tc.outputs["Object"], mp.inputs[0])
        L(mp.outputs[0], ns.inputs["Vector"])
        L(mp.outputs[0], n2.inputs["Vector"])
        a, f = N("ShaderNodeMath"), N("ShaderNodeMath")                               # f + dot + noise, times soft
        a.operation, a.inputs[1].default_value = "MULTIPLY_ADD", 1.5
        L(ns.outputs[0], a.inputs[0])
        L(dt.outputs["Value"], a.inputs[2])
        f.operation, f.inputs[1].default_value = "ADD", -3.
        L(a.outputs[0], f.inputs[0])
        g = N("ShaderNodeMath")
        g.operation, g.use_clamp, g.inputs[1].default_value = "MULTIPLY", True, soft
        L(f.outputs[0], g.inputs[0])
        e = rp.color_ramp.elements
        e[0].position, e[0].color, e[1].position, e[1].color = .30, (*c0, 1), .72, (*c1, 1)
        L(n2.outputs[0], rp.inputs[0])
        p = nt.nodes["Principled BSDF"].inputs
        L(rp.outputs[0], p["Base Color"])
        L(g.outputs[0], p["Alpha"])
        p["Roughness"].default_value = .95
        bp = N("ShaderNodeBump")
        bp.inputs["Strength"].default_value = .7
        L(n2.outputs[0], bp.inputs["Height"])
        L(bp.outputs[0], p["Normal"])
        return K.prim("uv_sphere", "vl", m, None, scale=(r,) * 3, segments=110, ring_count=70), f.inputs[1]
    VL = [veil(1.70, 2., (.035, .022, .018), (.30, .20, .15), 3.0), veil(1.78, 7., (.05, .035, .03), (.42, .30, .23), 1.6)]
    K.light("AREA", (-4.5, -5, 4), 800, (1, .84, .66), 2.2, (0, 0, 0))
    K.light("AREA", (5, -1, 1), 420, (.30, .55, 1), 2.5, (0, 0, 0))
    K.light("AREA", (0, 5, 4), 380, (1, .45, .3), 2.5, (0, 0, 0))

    def anim(t, lt, u):
        G.rotation_euler.z = lt * .15
        q = ease(seg(u, .02, .95))
        for i, (o, v) in enumerate(VL):
            v.default_value = lerp(-2.0, .55 - .25 * i, q)
            o.rotation_euler.z = lt * (.10 + .06 * i)
        cam((lerp(-2.4, .9, ease(u)), lerp(-4.9, -5.1, u), lerp(1.6, .5, u)), (0, 0, .05), 30, roll=lerp(-.15, .09, u))
        return {}
    return anim


def s_duster(S, T):
    """He has one of those at home. He puts it down slowly."""
    h, P = greyplace(104, 28)
    b = Q.burghi(True)
    D = K.empty("dst")
    K.prim("cylinder", "d0", K.pbr("dsh", (.98, .72, .10), .35, coat=.6), D, loc=(0, 0, -.20), radius=.018, depth=.34, vertices=24, bevel=.004)
    r = random.Random(3)
    fm = [K.pbr("dsf%d" % i, c, .8, sss=.2) for i, c in enumerate(((.95, .15, .45), (1, .45, .65), (.70, .10, .60)))]
    for i in range(150):
        a, z = r.uniform(0, 2 * PI), r.uniform(-.02, .34)
        v, f = Q.leaf("ff", L=r.uniform(.13, .19), W=.035, n=8, bend=.8, fold=.1)
        o = K.mesh("fe", v, f, fm[i % 3], D, loc=(.01 * math.cos(a), .01 * math.sin(a), z))
        o.rotation_euler = (r.uniform(.2, .7), 0, a)
    dm = K.pbr("dds", (.62, .54, .50), .95)
    G = [(K.prim("ico_sphere", "dd", dm, None, subdivisions=1, radius=r.uniform(.006, .014)), r.uniform(-.5, .5), r.uniform(-.4, .4), r.uniform(0, 1)) for _ in range(90)]
    J = Q.Rex()
    J.R.location, J.R.scale = (1.35, 2.6, 2.75), (.8,) * 3
    warm(1., (0, 0, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        w = math.sin(lt * 15) * (1 - ease(seg(lt, .5, .7)))
        k = ease(seg(lt, .6, .9))
        place(b, -.25, 0, 0, .15)
        C.act(t, T.amp(t, "B"), look=(lerp(.4, 0, k), lerp(.5, .1, k)), wide=lerp(.1, .9, k), brow=1, yaw=lerp(.15, -.1, k), arms=(.4, lerp(2.2, 1.7, k)), blink=lt - .4)
        D.location, D.rotation_euler = (.18, -.45, lerp(1.62, 1.42, k)), (.15, .35 + .35 * w, 0)
        J.pose(t, look=(-.4, -.3), lids=.30, coo=.0, yaw=-.15, pitch=.15, blink=lt - .8)
        for o, x, y, a in G:
            q = (lt * .35 + a) % 1
            o.location = (.25 + x * (1 + q), -.35 + y, 1.75 - 1.2 * q)
        cam((lerp(.9, -.3, ease(u)), lerp(-2.5, -2.9, u), lerp(1.0, 1.4, u)), (.22, 0, 1.55), 28, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_hungry(S, T):
    """Two years, in four seconds. The fern looks for the sun, and does not find it."""
    sm = K.pbr("sun", (1, .7, .3), .5, emit=(1, .55, .15), es=3.)
    K.world((.16, .16, .20), .8)
    dm = bpy.data.materials.new("vl")
    K.prim("uv_sphere", "bk", K.pbr("bks", (.30, .30, .36), 1., emit=(.22, .18, .18), es=.6, col2=(.16, .16, .22), cscale=.12), None, scale=(40,) * 3, segments=40, ring_count=24)
    SU = K.prim("uv_sphere", "su", sm, None, loc=(6.5, 30, 14), scale=(2.6,) * 3, segments=50, ring_count=30)
    K.terrain("gr", K.pbr("grd", (.16, .09, .05), .95, bump=1., bscale=14, col2=(.26, .16, .10), cscale=3), (30, 30), 130, lambda x, y: .10 * K.fbm(x * .6, y * .6, 2, 4))
    r = random.Random(3)
    gr = bpy.data.materials.new("fern")
    gr.use_nodes = True
    bs = gr.node_tree.nodes["Principled BSDF"].inputs
    bs["Roughness"].default_value = .55
    FR = []
    for i in range(11):                                                               # one big fern: fronds of jointed pieces that can bend
        a = 2 * PI * i / 11 + r.uniform(-.15, .15)
        A = K.empty("fr", (0, 0, .02))
        A.rotation_euler.z = a
        J, par = [], A
        L_ = r.uniform(.20, .24)
        for k in range(8):
            E = K.empty("fj", (0, L_ if k else 0, 0), par)
            K.prim("cylinder", "fs", gr, E, loc=(0, L_ / 2, 0), rot=(PI / 2, 0, 0), radius=.016 * (1 - k / 10), depth=L_ * 1.05, vertices=12)
            for s in (-1, 1):
                for g in range(2):
                    v, f = Q.leaf("fl", L=.40 * math.sin(PI * (k + 1.4 + g * .5) / 10.5), W=.055, n=8, bend=.35, fold=.15)
                    o = K.mesh("fl", v, f, gr, E, loc=(0, L_ * (.25 + .5 * g), .005))
                    o.rotation_euler = (0, 0, -s * 1.15)
            J.append(E)
            par = E
        FR.append((A, J, r.uniform(.85, 1.15), r.uniform(0, 6)))
    CL = [(K.prim("ico_sphere", "cl", K.pbr("cld", (.13, .11, .12), .98, bump=.7, bscale=3, col2=(.22, .19, .19), cscale=2), None, subdivisions=4, radius=1.), r.uniform(-14, 24), r.uniform(9, 17), r.uniform(20, 27), r.uniform(2.0, 4.2)) for i in range(34)]
    key = K.light("SUN", (0, 0, 0), 4.5, (1, .80, .50), .02, (-.35, -.35, -.62))
    fill = K.light("AREA", (-3, -4, 3), 220, (.7, .8, 1), 2.5, (0, 0, .8))
    k0 = T.w(5, 2) - T.w(5)

    def anim(t, lt, u):
        c = ease(seg(u, .02, .38))                                                    # the veil closes
        d = seg(u, .32, .95)                                                          # the plant fades
        for i, (o, x, z, y, s) in enumerate(CL):
            o.location = (x - 26 * (1 - c) + lt * .5, y, z)
            o.scale = (s * 1.5, s, s * .8)
        key.data.energy = lerp(4.8, .35, c)
        fill.data.energy = lerp(220, 150, c)
        bs["Base Color"].default_value = (lerp(.03, .24, d), lerp(.40, .15, d), lerp(.05, .05, d), 1)
        for A, J, s, p in FR:
            for k, E in enumerate(J):
                up = .95 if k == 0 else -.16
                dn = .62 if k == 0 else -.42
                E.rotation_euler.x = lerp(up, dn, ease(d) * s) + .025 * math.sin(lt * 2 + p + k * .5) * (1 - .6 * d)
        cam((lerp(-1.6, .7, ease(u)), lerp(-3.4, -3.7, u), lerp(.55, 1.0, u)), (.2, 0, lerp(1.15, .85, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_cold(S, T):
    """Fifteen degrees less. She was built for summer."""
    Q.dusk(top=(.02, .04, .10), mid=(.10, .17, .28), low=(.38, .42, .50), sun=None, k=.9)
    K.terrain("gr", K.pbr("grs", (.62, .70, .80), .7, bump=.7, bscale=16, col2=(.34, .36, .40), cscale=1.3), (50, 40), 150, lambda x, y: .10 * K.fbm(x * .5, y * .5, 3, 4))
    P = Q.plants([(-3.4, 3.4, 0, 1.1, "t"), (3.8, 3.8, 0, 1.2, "t"), (2.6, 2.6, 0, 1.0, "f")], 3)
    R, e = Q.trike((.55, .7, 0), -.30, 1.0)
    sc = K.pbr("scf", (.90, .08, .12), .9, bump=1., bscale=30, col2=(.98, .92, .85), cscale=6)
    K.tube("s0", [(.42 * math.cos(a), -.10 + .30 * math.sin(a) * .8, .98 + .10 * math.sin(a)) for a in np.linspace(0, 2 * PI, 14)], .085, sc, R)
    K.tube("s1", [(.30, -.40, .95), (.40, -.58, .70), (.36, -.60, .42)], .070, sc, R, taper=(1, 1, 1.1))
    # a thermometer, as tall as she is
    E = K.empty("thm", (-1.05, -.1, 0))
    gl, rd = K.pbr("thg", (.85, .95, 1), .05, coat=1., alpha=.30), K.pbr("thr", (.95, .04, .03), .2, coat=.8, emit=(1, .03, .02), es=.4)
    K.prim("cube", "t0", K.pbr("thw", (.96, .94, .88), .5, coat=.3), E, loc=(0, .06, 1.05), scale=(.20, .025, .98), bevel=.03, size=2)
    K.prim("uv_sphere", "t1", rd, E, loc=(0, -.02, .28), scale=(.115,) * 3, segments=40, ring_count=28)
    K.prim("cylinder", "t2", gl, E, loc=(0, -.02, 1.10), radius=.050, depth=1.60, vertices=32)
    col = K.prim("cylinder", "t3", rd, E, loc=(0, -.02, .30), radius=.034, depth=1., vertices=28)
    bk = K.pbr("thk", (.05, .05, .07), .6)
    for i in range(16):
        K.prim("cube", "t4", bk, E, loc=(.125 - (.015 if i % 5 == 0 else 0), .03, .45 + .095 * i), scale=(.045 if i % 5 == 0 else .025, .006, .006), size=2)
    r = random.Random(5)
    ic = K.pbr("ice", (.80, .93, 1), .08, coat=1., sss=.3)
    IC = [(K.prim("cone", "ic", ic, R, loc=(x, y, z), rot=(PI, 0, 0), radius1=.022, radius2=.002, depth=.16, vertices=12), z) for x, y, z in ((-.24, -.93, .74), (-.10, -1.02, .70), (.10, -1.02, .70), (.24, -.93, .74))]
    sn = K.pbr("snw", (.95, .97, 1), .8, sss=.3)
    SN = [(K.prim("ico_sphere", "sn", sn, None, subdivisions=1, radius=r.uniform(.008, .020)), r.uniform(-4, 4), r.uniform(-2, 4), r.uniform(0, 1), r.uniform(.7, 1.3)) for _ in range(180)]
    bm = vapour("brt", k=.45)
    br = [(K.prim("ico_sphere", "br", bm, None, subdivisions=3, radius=1.), i / 7) for i in range(7)]
    K.light("AREA", (-3, -4, 4), 420, (.72, .85, 1), 2., (0, 0, 1))
    K.light("AREA", (3.5, -2, 2.5), 200, (1, .62, .42), 1.6, (0, 0, 1))
    k1 = T.w(6, 3) - T.w(6) + .3 if len(T.lines[6]["words"]) > 3 else 1.3

    def anim(t, lt, u):
        Q.sway(P, t)
        q = ease(seg(lt, .3, k1 + .9))
        h_ = lerp(1.55, .42, q)
        col.scale.z, col.location.z = h_, .30 + h_ / 2
        s = .012 * math.sin(lt * 46) * seg(lt, .8, 1.2)
        R.location.x = .55 + s
        R.rotation_euler = (.03, s * 2, -.30 + .04 * math.sin(lt))
        for x, p in e:
            x.scale.z = lerp(1, .55, q)
            p.location.x = -.03
        for o, z in IC:
            k = seg(lt, k1 - .2, k1 + 1.)
            o.scale = (k + 1e-3, k + 1e-3, k + 1e-3)
        for o, x, y, a, v in SN:
            p = (lt * .22 * v + a) % 1
            o.location = (x + .9 * p + .1 * math.sin(lt * 2 + a * 9), y, 3.4 - 3.4 * p)
        for o, a in br:
            p = (lt * .55 + a) % 1
            o.location = (.25 - .35 * p, -.45 - .5 * p, .86 + .22 * p)
            o.scale = ((.03 + .13 * p) * (1 if p < .9 else (1 - p) * 10),) * 3
        cam((lerp(-1.5, .3, ease(u)), lerp(-4.0, -3.7, u), lerp(.95, 1.25, u)), (-.10, 0, 1.05), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def tile(loc, pic, col, s=1.):
    """A tall domino with a carved picture. Pivot = its lower front edge."""
    E = K.empty("tl", loc)
    m = K.pbr("tl" + pic, col, .35, coat=.6, bump=.15, bscale=20)
    K.prim("cube", "t0", m, E, loc=(-.055, 0, .55), scale=(.055, .30, .55), bevel=.028, size=2)
    A = K.empty("tp", (-.112, 0, .60), E)
    A.rotation_euler = (0, 0, -PI / 2)                                                # the picture faces -x (towards the pusher)
    B = K.empty("tq", (.004, 0, .60), E)
    B.rotation_euler = (0, 0, PI / 2)
    for F in (A, B):
        F.scale = (s,) * 3
        gd = K.pbr("tgo", (1, .62, .12), .25, 1.)
        if pic == "sun":
            K.prim("cylinder", "p0", gd, F, rot=(PI / 2, 0, 0), radius=.12, depth=.03, vertices=48, bevel=.008)
            for k in range(10):
                a = 2 * PI * k / 10
                K.prim("cone", "p1", gd, F, loc=(.175 * math.sin(a), 0, .175 * math.cos(a)), rot=(0, a, 0), radius1=.028, radius2=.003, depth=.075, vertices=12)
        elif pic == "leaf":
            gm = K.pbr("tge", (.03, .50, .12), .3, coat=.8)
            v, f = Q.leaf("pl", L=.42, W=.13, n=14, bend=.05, fold=.12)
            o = K.mesh("p0", v, f, gm, F, loc=(0, -.012, -.22))
            o.rotation_euler = (PI / 2, 0, 0)
            for q in (-1, 1):
                o = K.mesh("p1", v, f, gm, F, loc=(0, -.014, -.20))
                o.rotation_euler, o.scale = (PI / 2, q * .75, 0), (.6,) * 3
        elif pic == "trike":
            o = K.empty("ps", (0, -.02, -.02), F)
            R, e = Q.trike((0, 0, 0), 0, .24)
            R.parent = o
            R.location = (0, .0, -.22)
            o.scale = (1, .16, 1)
        elif pic == "crown":
            v, f = [], []
            for y in (-.022, .012):
                v += [(-.17, y, -.12), (.17, y, -.12), (.20, y, .10), (.095, y, .0), (0, y, .16), (-.095, y, .0), (-.20, y, .10)]
            f = [tuple(range(7)), tuple(range(13, 6, -1))] + [(k, 7 + k, 7 + (k + 1) % 7, (k + 1) % 7) for k in range(7)]
            K.mesh("p0", v, f, gd, F, smooth=False)
            for x, z in ((-.20, .115), (0, .18), (.20, .115)):
                K.prim("uv_sphere", "p1", K.pbr("trb", (.85, .02, .06), .1, coat=1.), F, loc=(x, -.005, z), scale=(.028,) * 3, segments=24, ring_count=16)
    return E


COLS = dict(sun=(.10, .22, .50), leaf=(.93, .86, .70), trike=(.42, .16, .40), crown=(.10, .08, .12))
X0 = (0., .62, 1.24, 1.98)


def table(tbl=(.20, .06, .05)):
    Q.dusk(top=(.02, .02, .05), mid=(.09, .06, .12), low=(.30, .16, .14), sun=None, k=.8)
    K.prim("cylinder", "tb", K.pbr("tbf", tbl, .85, bump=.3, bscale=60, sss=.05), None, loc=(1, 0, -.05), radius=3.6, depth=.10, vertices=120, bevel=.03)
    K.light("AREA", (-1.5, -2.6, 3.4), 210, (1, .82, .58), 1., (1, 0, .4))
    K.light("AREA", (4, 2.2, 2.4), 170, (.5, .5, 1), 1.4, (1, 0, .5))
    K.light("AREA", (0, 3, 2), 90, (1, .4, .3), 1.4, (1, 0, .5))
    return [tile((x, 0, 0), p, COLS[p]) for x, p in zip(X0, ("sun", "leaf", "trike", "crown"))]


def topple(E, a):
    E.rotation_euler.y = a


FALL = 1.02                                                                           # lying on the next one


def s_dom1(S, T):
    """The first tile is the Sun."""
    D = table()
    b = Q.burghi(True)
    k1 = T.w(7, 1) - T.w(7) + .35
    k2 = T.w(7, len(T.lines[7]["words"]) - 1) - T.w(7) + .3

    def anim(t, lt, u):
        a = FALL * seg(lt, k1, k1 + .42) ** 2
        topple(D[0], a)
        topple(D[1], FALL * seg(lt, max(k1 + .24, k2 - .1), max(k1 + .24, k2 - .1) + .42) ** 2)
        if a > .55:
            topple(D[0], min(a, .55 + .5 * seg(lt, k2 - .1, k2 + .3)))
        place(b, -.62, .75, -.55, .9 * 0 + .75)
        C.act(t, T.amp(t, "B"), look=(.3, -.5), wide=.4, brow=lerp(.2, 1, seg(lt, k1, k1 + .2)), nod=.12, yaw=-.1, arms=(.4, 1.5 - .5 * seg(lt, k1 - .2, k1)), blink=lt - .6)
        cam((lerp(-1.5, -.55, ease(u)), lerp(-1.8, -2.1, u), lerp(.65, 1.0, u)), (lerp(.0, .45, ease(u)), .1, .52), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_dom2(S, T):
    """The big eaters go next."""
    D = table()
    z = Q.ziad((1.45, 1.15, -.62), -.10)
    k1 = T.w(8, len(T.lines[8]["words"]) - 1) - T.w(8) + .1

    def anim(t, lt, u):
        topple(D[0], FALL)
        topple(D[1], lerp(.52, FALL, seg(lt, k1 + .05, k1 + .4)))
        topple(D[2], (FALL - .10) * seg(lt, k1, k1 + .5) ** 2)
        hands(z, HANG, ((.30, -.42, 1.05, .1, .6), (-.36, -.36, 1.12, .2, .4)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.0, lids=-.2, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.14, blink=lt - .7)
        cam((lerp(-.7, .1, ease(u)), lerp(-1.9, -2.3, u), lerp(.65, 1.05, u)), (lerp(1.10, 1.30, u), .2, .62), 28, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_dom3(S, T):
    """The last tile wears a crown. It leans. A big shadow comes over the table."""
    D = table()
    sun = K.light("SUN", (0, 0, 0), 1.6, (1, .85, .62), .02, (.10, .62, -.60))
    J = Q.Rex(body=False)
    J.R.location, J.R.rotation_euler.z = (1.9, -5.4, 3.9), 0
    J.R.scale = (1.0,) * 3
    for o in J.R.children_recursive:
        o.visible_camera = False
    r_ = T.we(9) - T.w(9)

    def anim(t, lt, u):
        topple(D[0], FALL)
        topple(D[1], FALL)
        w = .075 * math.sin(lt * 7.5) * math.exp(-.35 * lt)
        topple(D[2], FALL - .16 + .02 * math.sin(lt * 7.5))
        topple(D[3], .10 + w)
        k = ease(seg(u, .25, .75))
        J.R.location = (lerp(6.5, 2.2, k), -5.0, 5.4)
        J.pose(t, jaw=.12, look=(0, -.3))
        cam((lerp(3.7, 3.1, ease(u)), lerp(-1.3, -1.7, u), lerp(.35, .72, u)), (lerp(1.85, 1.75, u), 0, .58), 30, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_behind(S, T):
    """Two very small people. One very large breath."""
    h, P = greyplace(110, 34, 7.)
    J = Q.Rex()
    J.R.location, J.R.scale = (.10, 1.35, 2.42), (1.05,) * 3
    z, b = Q.ziad((.62, -.55, 0), -.05), Q.burghi(True)
    warm(1., (0, 0, 1.6))
    r = random.Random(3)

    def anim(t, lt, u):
        Q.sway(P, t)
        q = .5 + .5 * math.sin(lt * 2.2)
        J.pose(t, look=(0, -.8), lids=.22, pitch=lerp(.10, .34, ease(u)), jaw=.10 + .08 * q, yaw=0, blink=lt - 1.1, arms=(.4, .4))
        J.R.location.z = lerp(2.62, 2.34, ease(u))
        hands(z, HANG)
        K.face(z, brows=.5, lids=.2, jaw=.0, yaw=-.12, pitch=0, blink=lt - .7)
        place(b, -.42, -.60, 0, .10)
        C.act(t, .6 * T.amp(t, "B"), look=(lerp(.7, .2, u), .4), wide=.6, brow=.9, yaw=.15, tilt=.02 * math.sin(lt * 20), arms=(.3, .3), blink=lt - .5)
        cam((lerp(.8, .05, ease(u)), lerp(-3.7, -3.1, ease(u)), lerp(1.0, 1.35, u)), (.08, 0, lerp(1.75, 1.72, u)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_hush(S, T):
    """A hand over a loudspeaker."""
    h, P = greyplace(111, 26)
    z, b = Q.ziad((.36, .10, 0), -.35), Q.burghi(True)
    J = Q.Rex(body=False)
    J.R.location, J.R.scale = (.1, 2.6, 2.35), (1.1,) * 3
    warm(.95, (0, 0, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .0, .22))
        place(b, -.22, .0, 0, .10)
        C.act(t, 0, look=(.5, .2), wide=.7, brow=.8, yaw=.1, tilt=.12 * k, arms=(.3, .3), blink=lt - .8)
        hands(z, HANG, ((.30, -.34, 1.02, .1, .5), (-.38, -.59, 1.20, .1, 1.0)), k)
        K.face(z, brows=.35, lids=.05, jaw=.45 * T.amp(t, "Z"), yaw=.18, pitch=.02, blink=lt - .5)
        J.pose(t, look=(0, -.6), lids=.18, pitch=.22, jaw=.06, blink=lt - .3)
        cam((lerp(-.8, .1, ease(u)), lerp(-2.0, -1.75, u), lerp(1.2, 1.4, u)), (-.05, 0, 1.45), 28, roll=lerp(.08, -.04, u))
        return {}
    return anim
