"""FILM 16, scene 9: the telephone of the ocean.

Lines: 0 B Ziad, come on, let us answer him! but he is very far | 1 Z the ocean has an old telephone; come, I will show you! | (the bell sinks; the golden tunnel opens) 2 B wow! a tunnel of gold! | 3 Z above us is warm water, and below us is cold water | 4 Z and the sound bends between the two and does not get out |
5 B like a ball in a long corridor! | 6 Z and for this it may travel thousands of kilometres | 7 B I will try! I am Burghi! do you hear me? | 8 Z and in water sound runs faster than in air, four times | 9 B then my greeting will arrive before breakfast! | 10 Z it will arrive; but... in which language will he understand you?
"""
import math
import random

try:
    import bpy
    import cast as C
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
SOURCES = [(3, 6, "NOAA"), (8, 8, "DOSITS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_shout)), dict(t0=w(1) - .3, f=live(s_bell)), dict(t0=T.we(1) + .15, f=live(s_open)), dict(t0=w(2) - .3, f=live(s_wow)), dict(t0=w(3) - .3, f=live(s_layers)), dict(t0=w(4) - .3, f=live(s_bend)), dict(t0=w(5) - .3, f=live(s_ball)),
            dict(t0=w(6) - .3, f=live(s_far)), dict(t0=w(7) - .3, f=live(s_call)), dict(t0=w(8) - .3, f=live(s_race)), dict(t0=w(9) - .3, f=live(s_table)), dict(t0=w(10) - .3, f=live(s_words))]


def tunnel(k=1., L_=70., r=3.2, seed=2):
    """The sound channel as a place: we are inside a pipe of water; roof warm amber, floor cold green, the walls melt into gold; long lines of light run along it. Axis = +y. Returns tick(t, speed)."""
    K.world((.05, .06, .025), 1)
    n, m = 120, 60
    V_, F_ = [], []
    for j in range(n):
        y = -8 + (L_ + 8) * j / (n - 1)
        for i in range(m):
            a = 2 * PI * i / m
            rr = r * (1 + .06 * math.sin(3 * a + y * .5) + .05 * math.sin(y * .8 + a))
            V_.append((rr * 1.25 * math.cos(a), y, rr * .80 * math.sin(a)))
    F_ = [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)]
    ma = bpy.data.materials.new("tun")
    ma.use_nodes = True
    nt = ma.node_tree
    N = nt.nodes
    N.clear()
    out, em, geo, sx, cr, mr, wv, mix = (N.new(q) for q in ("ShaderNodeOutputMaterial", "ShaderNodeEmission", "ShaderNodeNewGeometry", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB", "ShaderNodeMapRange", "ShaderNodeTexNoise", "ShaderNodeMixRGB"))
    mp = N.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (.9, .10, 1.1)
    nt.links.new(geo.outputs["Position"], sx.inputs[0])
    nt.links.new(geo.outputs["Position"], mp.inputs[0])
    nt.links.new(mp.outputs[0], wv.inputs[0])
    wv.inputs["Scale"].default_value = 1.4
    wv.inputs["Detail"].default_value = 5
    mr.inputs[1].default_value, mr.inputs[2].default_value = -r * .85, r * .85
    nt.links.new(sx.outputs[2], mr.inputs[0])
    nt.links.new(mr.outputs[0], cr.inputs[0])
    e = cr.color_ramp
    for q, c in ((.0, (.008, .15, .11, 1)), (.26, (.030, .36, .20, 1)), (.41, (.56, .44, .06, 1)), (.52, (1., .60, .06, 1)), (.68, (.92, .40, .025, 1)), (1., (.46, .13, .008, 1))):
        if q in (0, 1):
            z = e.elements[-1 if q else 0]
            z.position, z.color = q, c
        else:
            z = e.elements.new(q)
            z.color = c
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = .85
    r2 = N.new("ShaderNodeValToRGB")
    r2.color_ramp.elements[0].position, r2.color_ramp.elements[0].color = .30, (.50, .48, .42, 1)
    r2.color_ramp.elements[1].position, r2.color_ramp.elements[1].color = .68, (1.25, 1.2, 1.1, 1)
    nt.links.new(wv.outputs[0], r2.inputs[0])
    nt.links.new(cr.outputs[0], mix.inputs[1])
    nt.links.new(r2.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], em.inputs[0])
    em.inputs[1].default_value = 1.05 * k
    nt.links.new(em.outputs[0], out.inputs[0])
    K.mesh("tun", V_, F_, ma, None)
    K.prim("cylinder", "ten", K.pbr("ten", (1, .5, .1), .5, emit=(1, .56, .10), es=1.5 * k), None, loc=(0, L_ - 1, 0), rot=(PI / 2, 0, 0), radius=r * 1.4, depth=.1, vertices=60)
    q = np.random.default_rng(seed)
    A = q.random((260, 4))
    D_ = W.Dots(260, (1, .74, .30), 1.1, "mot")
    ln = K.pbr("tln", (1, .6, .1), .4, emit=(1, .54, .10), es=1.3)
    LN = []
    for i in range(14):
        a = q.uniform(0, 2 * PI)
        rr = r * q.uniform(.62, .90)
        LN.append(K.tube("tl", [(rr * 1.2 * math.cos(a) + .1 * math.sin(j), j * .6, rr * .75 * math.sin(a)) for j in range(6)], .006, ln, None, [.1, 1, 1, 1, 1, .1]))
    P = q.random(14)
    S_ = lambda y: K.light("AREA", (-1.6, y - 3.2, 1.6), 95 * k, (1, .70, .30), 1.4, (0, y, 0))
    S_(0).visible_glossy = False
    K.light("AREA", (1.8, -2.4, -1.4), 60 * k, (.40, 1, .70), 1.2, (0, .5, 0)).visible_glossy = False
    K.light("AREA", (0, 4.5, 1.6), 150 * k, (1, .60, .18), 1.6, (0, 0, .2)).visible_glossy = False

    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.visible_camera = False

    def tick(t, sp=3.):
        y = (A[:, 1] * 34 + t * sp) % 34 - 4
        a, rr = 2 * PI * A[:, 0], r * .82 * np.sqrt(A[:, 2])
        D_.set(np.column_stack([1.2 * rr * np.cos(a), y, .75 * rr * np.sin(a)]), .006 + .012 * A[:, 3] ** 3)
        for i, o in enumerate(LN):
            o.location.y = (P[i] * 40 + t * sp * 4) % 40 - 8
    return tick


def pod(loc=(0, 0, 0), s=1.):
    """A diving bell of glass and brass, .95 radius, with a round bench and a lamp on top. Returns (E, inside floor z)."""
    E = K.empty("pod", loc)
    E.scale = (s,) * 3
    g = K.prim("uv_sphere", "po", K.pbr("pog", (.8, 1, .85), .02, coat=1., alpha=.055), E, radius=.98, segments=90, ring_count=50)
    g.visible_shadow = False
    br = D.BRASS()
    K.prim("torus", "po", br, E, loc=(0, 0, -.42), major_radius=.90, minor_radius=.050, major_segments=100)
    K.prim("torus", "po", br, E, loc=(0, 0, .80), major_radius=.57, minor_radius=.030, major_segments=100)
    K.prim("cylinder", "po", D.WOOD(), E, loc=(0, 0, -.46), radius=.86, depth=.06, vertices=80)
    V.lathe("po", [(.86, -.48), (.70, -.74), (.30, -.92), (0, -.95)], R.mat("pob", (.05, .24, .12), .35, .2, coat=.8), E, n=80)
    for i in range(8):
        a = i * PI / 4
        K.prim("uv_sphere", "po", br, E, loc=(.92 * math.cos(a), .92 * math.sin(a), -.42), radius=.040, segments=18, ring_count=12)
    K.prim("cylinder", "po", br, E, loc=(0, 0, .99), radius=.16, depth=.10, vertices=50, bevel=.02)
    K.prim("uv_sphere", "po", D.AMBER(2.4), E, loc=(0, 0, 1.08), scale=(.10, .10, .08), segments=30, ring_count=18)
    return E


def riders(par, z=True):
    """Ziad and Burghi small enough to sit in the bell."""
    b = D.burghi()
    zz = D.ziad((.32, .12, -.43), -.18) if z else None
    if zz:
        zz.parent = par
        zz.scale = tuple(x * .62 for x in zz.scale)
    return b, zz


def ride(T, t, lt, b, E, x=-.30, y=.0, s=.62, rot=.15, **k):
    bu(T, t, lt, b, 0, 0, 0, z=0, **k)
    b.scale = (s,) * 3
    b.location = E.matrix_world @ Vector((x, y, -.43))
    b.rotation_euler = (E.rotation_euler.x, E.rotation_euler.y, rot + E.rotation_euler.z)


def s_shout(S, T):
    """Come on, let us answer him! But he is very far. Burghi on the round balcony shouts through his claws at the sea; the sea is so big that he and the lighthouse are a match on a table."""
    D.nightsky()
    SE = D.Sea(.4, x=80, y1=90)
    E, beam = D.lighthouse()
    b = D.burghi()
    K.light("AREA", (-3.4, -3.0, 3.6), 260, (1, .80, .46), 1.6, (-1.2, .4, 1.3)).visible_glossy = False
    K.light("AREA", (2.6, -2.4, 3.0), 150, (.45, 1, .70), 1.6, (-.6, 1.0, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        E.location = (0, 3.0, .2)
        E.scale = (1.,) * 3
        bpy.context.view_layer.update()
        k = ease(seg(u, .30, .95))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, -1.25, .2, -.50, z=SE.h(-1.25, .2, t) + .52, look=(-.5, .2), wide=.4, brow=.6, tilt=.05 * s, nod=-.06, arms=(2.0 + .1 * s, 2.0 - .1 * s), blink=lt - 1.7)
        cam((lerp(.6, 7.5, k), lerp(-2.9, -13, k), lerp(1.6, 8.0, k)), (lerp(-1.1, -4.5, k), lerp(.2, 14, k), lerp(1.45, 1.0, k)), lerp(29, 24, k), roll=lerp(-.05, .05, u))
        return {}
    K.prim("cylinder", "raf", D.WOOD(), None, loc=(-1.25, .2, .30), radius=.95, depth=.16, vertices=60, bevel=.03)
    return anim


def s_bell(S, T):
    """The ocean has an old telephone; come, I will show you! The two in a diving bell of glass and brass; the water closes over their heads; Ziad pulls a lever; they sink through green rays."""
    tk = D.deep(1.2, "green", 260, ((-6, 6), (-3, 12), (-5, 6)))
    n = 70
    X, Y = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-3, 26, n))
    CE = K.mesh("cei", np.column_stack([X.ravel(), Y.ravel(), 0 * X.ravel()]).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("ceil", (.06, .16, .08), .08, emit=(.55, 1, .60), es=.16, coat=1., bump=.5, bscale=1.8), None)
    E = pod()
    b, z = riders(E)
    D.key(2.6, (0, 0, .2))
    BB = W.Dots(60, (.86, 1, .82), .6, "bub")

    def anim(t, lt, u):
        tk(t)
        h = lerp(.55, 4.2, ease(u))
        w = h + .10 * np.sin(1.2 * X + 1.1 * t) + .08 * np.sin(1.6 * Y - .8 * X + 1.6 * t)
        CE.data.vertices.foreach_set("co", np.column_stack([X.ravel(), Y.ravel(), w.ravel()]).astype(np.float32).ravel())
        CE.data.update()
        E.location, E.rotation_euler = (0, .6, .05 * math.sin(lt * 1.7)), (.04 * math.sin(lt * 1.3), .06 * math.sin(lt * 1.1), .1 * math.sin(lt * .7))
        bpy.context.view_layer.update()
        ride(T, t, lt, b, E, look=(.5, .3), wide=.7, brow=.7, tilt=.05 * math.sin(lt * 3), arms=(1.4, 1.9), blink=lt - 1.1)
        zi(T, t, z, (.45, -.35, 1.45 + .1 * math.sin(lt * 2), -1.4, .4), None, 1., brows=.5, yaw=-.35, blink=lt - .8)
        BB.set([(.9 * math.sin(i * 2.4), .6 + .9 * math.cos(i * 1.7), -1 + 5 * ((lt * .4 + i / 60) % 1)) for i in range(60)], .018)
        cam((lerp(-1.4, 1.0, ease(u)), lerp(-3.7, -3.1, u), lerp(1.0, .35, u)), (0, .5, lerp(.35, .10, u)), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_open(S, T):
    """The bell sinks out of the green; under it the dark tears open and there it lies: a pipe of gold in the middle of the sea, without end; the little bell drops in."""
    tk = tunnel(1.05)
    E = pod((0, 0, 0), .62)
    b, z = riders(E)

    def anim(t, lt, u):
        tk(t, lerp(1, 7, u))
        E.location = (lerp(-.9, .15, ease(u)), lerp(2.4, 5.0, u), lerp(2.6, -.1, ease(min(1, u * 1.25))) + .08 * math.sin(lt * 2.2))
        E.rotation_euler = (.10 * math.sin(lt * 1.5), .16 * math.sin(lt * 1.2), .3 * math.sin(lt * .8))
        bpy.context.view_layer.update()
        ride(T, t, lt, b, E, s=.62 * .62, look=(0, .3), wide=1.2, brow=.9, arms=(2.2, 2.2), blink=9)
        zi(T, t, z, None, None, 1., brows=.6, blink=lt - 1.2)
        cam((lerp(1.6, -.8, ease(u)), lerp(-3.4, -.6, ease(u)), lerp(-1.0, .5, u)), (0, 7, lerp(.6, 0, u)), 21, roll=lerp(-.35, .10, ease(u)))
        return {}
    return anim


def s_wow(S, T):
    """Wow! A tunnel of gold! Inside the bell, near: Burghi with both claws and his beak flat on the glass; gold light runs over his face."""
    tk = tunnel(1.)
    E = pod((0, .2, 0), 1.3)
    b, z = riders(E)
    l = K.light("AREA", (-1.0, -2.2, .8), 30, (1, .62, .18), .5, (-.3, 0, .4))
    l.visible_glossy = False

    def anim(t, lt, u):
        tk(t, 7)
        l.data.energy = 26 + 24 * math.sin(lt * 7)
        l.location.x = -1.0 + 1.4 * ((lt * .9) % 1)
        E.rotation_euler = (0, .05 * math.sin(lt * 1.5), 0)
        bpy.context.view_layer.update()
        s = math.sin(lt * 4)
        ride(T, t, lt, b, E, x=-.28, y=-.22, s=.86, rot=.0, look=(.6 * s, .3 * math.cos(lt * 3)), wide=1.2, brow=1., tilt=.08 * s, arms=(2.1, 2.1), blink=9)
        zi(T, t, z, None, None, 1., brows=.5, yaw=.3, pitch=-.1, blink=lt - .9)
        cam((lerp(.5, -.75, ease(u)), lerp(-2.7, -2.2, u), lerp(.30, .62, u)), (-.12, 0, .48), 29, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_layers(S, T):
    """Above us is warm water, below us is cold. The bell cut out large in the middle; over it a ceiling of amber water in which small red fish sweat with fans; under it a floor of jade cold with ice and snow, where a crab shivers."""
    tk = tunnel(.95)
    E = pod((0, 1.2, -.05), .9)
    b, z = riders(E)
    import aqua
    KR = aqua.crab(None, (.55, .13, .015), .9)
    KR = KR[0] if isinstance(KR, (tuple, list)) else KR
    KR.location = (1.0, .3, -1.62)
    q = random.Random(2)
    FI = []
    for i in range(7):
        e = K.empty("fis", (q.uniform(-2.2, 2.2), q.uniform(.6, 2.6), q.uniform(1.25, 1.75)))
        m = R.mat("ff%d" % (i % 2), ((.60, .16, .015), (.70, .40, .04))[i % 2], .4, coat=.8)
        K.prim("uv_sphere", "fi", m, e, scale=(.16, .055, .10), segments=30, ring_count=18)
        K.mesh("fi", [(.13, 0, 0), (.27, 0, .09), (.23, 0, 0), (.27, 0, -.09)], [(0, 1, 2), (0, 2, 3)], m, e).modifiers.new("t", "SOLIDIFY").thickness = .012
        for s in (-1, 1):
            K.prim("uv_sphere", "fi", R.mat("r_ww", (.86, .80, .62), .15, coat=1.), e, loc=(-.10, s * .044, .025), radius=.024, segments=18, ring_count=12)
            K.prim("uv_sphere", "fi", D.BLACK(), e, loc=(-.112, s * .060, .025), radius=.012, segments=14, ring_count=10)
        FI.append((e, q.random() * 6))
    PG = K.empty("ice", (-1.35, .9, -1.55))
    for i in range(5):
        K.prim("cube", "ic", K.pbr("icc", (.40, .85, .60), .08, coat=1., alpha=.75, emit=(.3, 1, .6), es=.12), PG, loc=(.30 * math.sin(i * 2), .24 * math.cos(i * 2.6), .10 * (i % 2)), rot=(.2 * i, .3, .7 * i), scale=(.12, .12, .12), size=2, bevel=.025)
    SN = W.Dots(60, (.9, 1, .85), .6, "sno")

    def anim(t, lt, u):
        tk(t, 3)
        for i, (e, p) in enumerate(FI):
            e.location.x += 0
            e.rotation_euler = (0, .1 * math.sin(lt * 2 + p), .3 * math.sin(lt * 9 + p) * .3)
            e.location.z = 1.45 + .20 * math.sin(p * 3) + .05 * math.sin(lt * 2 + p)
        SN.set([(2.6 * math.sin(i * 2.4), .6 + 1.6 * math.cos(i * 1.7), -1.95 + .9 * (1 - (lt * .2 + i / 60) % 1)) for i in range(60)], .012)
        KR.location.x = 1.0 + .012 * math.sin(lt * 50)
        E.rotation_euler = (0, .05 * math.sin(lt * 1.3), 0)
        E.location.z = lerp(.35, -.35, ease(seg(u, .35, .75))) + .04 * math.sin(lt * 2)
        bpy.context.view_layer.update()
        k = seg(u, .45, .6)
        ride(T, t, lt, b, E, s=.56, look=(.1, lerp(.8, -.8, k)), wide=.7, brow=lerp(.7, -.2, k), tilt=.05 * math.sin(lt * 3), arms=(1.3, 1.3), blink=lt - 1.)
        zi(T, t, z, (.40, -.35, lerp(1.95, .95, k), -1.5, .4), None, 1., brows=.4, yaw=-.1, pitch=lerp(-.25, .25, k), blink=lt - 2.)
        cam((lerp(-1.3, .9, ease(u)), lerp(-3.9, -3.4, u), lerp(.5, -.4, u)), (0, 1.1, lerp(.35, -.30, ease(seg(u, .3, .8)))), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bend(S, T):
    """And the sound bends between the two and does not get out. Along the pipe, seen from the side, five threads of light: up into the amber they bend down again, down into the green they bend up again; like a braid that never touches the walls."""
    tk = tunnel(.62, 70, 4.6)
    VO = [D.Voice(240, (1, .50, .045), 1.7, "vb%d" % i) for i in range(5)]
    E = pod((0, 0, 0), .42)
    b, z = riders(E)
    a = np.linspace(0, 1, 220)

    def anim(t, lt, u):
        tk(t, 4)
        for i, v in enumerate(VO):
            y = lerp(1.0, 26, a)
            am = (.9, 1.35, 1.8, 1.2, .55)[i]
            P = np.column_stack([-1.0 + .5 * i + .15 * np.sin(y * .3 + i), y, am * np.sin(y * (.62 - .05 * i) + i * 1.3)])
            h = lerp(-.05, 1.25, u)
            v.set(P, t, .03, .035, lambda s: 1 / (1 + math.exp((s - h) / .02)) * (.35 + .65 * math.exp(-max(0, h - s) * 3)), 60, 10)
        E.location = (1.5, 5.0 + 2 * u, -.35 + .5 * math.sin(lt * .9))
        bpy.context.view_layer.update()
        ride(T, t, lt, b, E, s=.62 * .42, look=(-.5, .2), wide=.9, brow=.7, arms=(2.0, 1.5), blink=lt - 1.2)
        zi(T, t, z, (.4, -.35, 1.5, -1.4, .4), None, 1., brows=.4, yaw=-.3, blink=lt - 1.9)
        cam((lerp(3.6, 2.7, ease(u)), lerp(-2.6, -.4, ease(u)), lerp(1.5, -.4, u)), (lerp(-.3, .2, u), 9, 0), 22, roll=lerp(.10, -.10, u))
        return {}
    return anim


def s_ball(S, T):
    """Like a ball in a long corridor! In the round corridor of the lighthouse Burghi has thrown a golden ball: it hops from wall to wall to wall, further and further, and never leaves; he runs after it and is hit on the head from behind."""
    K.world((.05, .045, .022), 1)
    wl = R.mat("cor", (.16, .26, .11), .85, bump=.2, bscale=5)
    K.prim("cube", "co", D.WOOD(), None, loc=(0, 14, -.05), scale=(1.3, 18, .05), size=2)
    K.prim("cube", "co", D.WOOD(), None, loc=(0, 14, 2.75), scale=(1.3, 18, .05), size=2)
    for s in (-1, 1):
        K.prim("cube", "co", wl, None, loc=(s * 1.32, 14, 1.35), scale=(.05, 18, 1.4), size=2)
        K.prim("cube", "co", D.WOOD(), None, loc=(s * 1.26, 14, .42), scale=(.03, 18, .42), size=2)
        for i in range(9):
            K.prim("uv_sphere", "co", D.AMBER(1.6), None, loc=(s * 1.18, 1.5 + 3.4 * i, 1.95), scale=(.07, .07, .11), segments=24, ring_count=14)
            if s < 0:
                K.light("POINT", (0, 1.5 + 3.4 * i, 2.1), 24, (1, .68, .30), .15).visible_glossy = False
    H_.gradient((0, 31, -.7), (4, 4), [(0, (.05, .12, .06)), (.5, (.55, .32, .05)), (1, (.10, .20, .09))], 1.)
    b = D.burghi()
    K.light("AREA", (-.9, -2.0, 2.3), 60, (1, .78, .44), .8, (.1, 1.0, 1.1)).visible_glossy = False
    K.light("AREA", (1.0, -1.6, 1.0), 26, (.45, 1, .70), .7, (.1, 1.0, 1.1)).visible_glossy = False
    BA = K.prim("uv_sphere", "ball", K.pbr("bll", (.95, .50, .06), .22, .6, coat=1., emit=(1, .46, .05), es=.55), None, radius=.17, segments=50, ring_count=30)
    TR = W.Dots(40, (1, .54, .10), 1.6, "tr")

    def ps(q):
        """There (0..1) and back (1..2)."""
        y = lerp(.2, 22, q) if q < 1 else lerp(22, .9, q - 1)
        c = abs(((y * .55) % 2) - 1) * 2 - 1
        return Vector((1.06 * c, y, 1.45 + .35 * math.sin(y * .9)))

    def anim(t, lt, u):
        q = min(1.98, u * 2.3)
        hit = seg(u, .86, .92)
        BA.location = ps(q) if q < 1.98 else ps(1.98) + Vector((.2, -.5, .35)) * seg(u, .86, 1)
        TR.set([tuple(ps(max(0, q - .006 * i))) for i in range(40)], [.055 * (1 - i / 40) for i in range(40)])
        s = math.sin(lt * 10)
        bu(T, t, lt, b, .12, 1.0, .25, z=.02, look=(lerp(.5, 0, hit), .1), wide=.5 + .7 * hit, brow=.8, nod=.30 * hit, tilt=.05 * s, arms=(1.8 + .3 * s, 1.8 - .3 * s), blink=lt - .8)
        cam((lerp(-.75, .55, ease(u)), lerp(-2.4, -1.9, u), lerp(1.05, 1.5, u)), (.05, 3, 1.28), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_far(S, T):
    """And for this it may travel thousands of kilometres. The camera is the sound: it shoots through the pipe, past the small bell, past a sleeping whale, a sunken ship, a mountain; the light at the end does not come nearer."""
    tk = tunnel(1., 110, 4.2, 5)
    E = pod((-1.1, 6, -.2), .8)
    b, z = riders(E)
    H = D.Whale(.40, D.BLUE, 1, (1.9, 24, .5), -PI / 2 + .25)
    import f1603_hunt as F3
    U, P = F3.sub(None, 1.5, True)
    U.location, U.rotation_euler = (-1.7, 40, .3), (0, 0, -PI / 2)
    VO = D.Voice(300)
    a = np.linspace(0, 1, 260)

    def anim(t, lt, u):
        tk(t, 9)
        H.bend(lt * 2, .3)
        H.look(0, 0, 1)
        y = lerp(-1.5, 52, u ** 1.6)
        yy = y + 2.5 + 26 * a
        VO.set(np.column_stack([.5 * np.sin(yy * .25), yy, -.5 + 1.1 * np.sin(yy * .36)]), t, .05, .045, lambda q: 1 - q, 46, 12)
        bpy.context.view_layer.update()
        ride(T, t, lt, b, E, s=.62 * .8, look=(.5, 0), wide=1., brow=.8, arms=(2.3, 1.5), blink=9)
        zi(T, t, z, None, None, 1., brows=.4, blink=9)
        cam((.5 * math.sin(y * .12), y, .35 + .3 * math.sin(y * .17)), (.4 * math.sin((y + 9) * .12), y + 9, .15), 19, roll=.22 * math.sin(y * .11))
        return {}
    return anim


def s_call(S, T):
    """I will try! I am Burghi! Do you hear me? He leans out of the bell with a megaphone of brass bigger than himself; from its mouth a fat gold wave rolls into the pipe; Ziad holds him by his wheel."""
    tk = tunnel(1.)
    E = pod((-.7, .6, -.35), 1.)
    b, z = riders(E)
    MG = K.empty("meg", (0, 0, 0))
    V.lathe("mg", [(.05, 0), (.07, .02), (.10, .30), (.22, .62), (.42, .82), (.44, .82), (.23, .60), (.08, .30), (.04, .02)], D.BRASS(), MG, n=70)
    VO = D.Voice(240)
    a = np.linspace(0, 1, 200)
    RG = [K.prim("torus", "rg", K.pbr("rk%d" % i, (1, .48, .05), .4, emit=(1, .48, .05), es=1.6), None, major_radius=1, minor_radius=.018, major_segments=100) for i in range(5)]

    def anim(t, lt, u):
        tk(t, 5)
        k = ease(seg(u, .0, .16))
        E.rotation_euler = (0, .10 * k + .04 * math.sin(lt * 2), 0)
        bpy.context.view_layer.update()
        am = T.amp(t, "B")
        ride(T, t, lt, b, E, x=-.10 + .30 * k, y=-.12, s=.72, rot=.95, look=(.3, .2), wide=.6, brow=.8, tilt=.05 * math.sin(lt * 5), arms=(1.7, 1.9), blink=lt - 1.)
        zi(T, t, z, None, None, 1., brows=.5, yaw=-.3, blink=lt - .9)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_head"].matrix_world @ Vector((0, -.42, .06))
        d = Vector((.86, .22, .10)).normalized()
        MG.location, MG.rotation_euler = p, d.to_track_quat("Z", "Y").to_euler()
        MG.scale = (1 + .06 * am,) * 3
        q = p + d * .85
        for i, r in enumerate(RG):
            f = (lt * .9 + i / 5) % 1
            c = q + Vector((d.x * 2.6 * f, d.y * 2.6 * f + 3 * f * f, d.z * 1.5 * f))
            r.location, r.rotation_euler = c, d.to_track_quat("Z", "Y").to_euler()
            s = (.34 + .55 * f) * (1 if am > .05 or f > .3 else 0) + 1e-4
            r.scale = (s, s, s)
        VO.set(np.zeros((200, 3)) + (0, 0, -50), t, 0, .001, 0.)
        cam((lerp(-.6, .9, ease(u)), lerp(-3.5, -3.1, u), lerp(.5, .10, u)), (lerp(-.2, .35, u), .4, .12), 26, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_race(S, T):
    """And in water sound runs faster than in air, four times. A race: above the sea a paper bird of sound, below it a golden arrow fish of sound; the flag falls; the one in the water has passed four buoys when the one in the air has passed one."""
    H_.gradient((0, 40, -27.6), (190, 60), [(0, (.02, .06, .04)), (.46, (.20, .20, .08)), (.60, (.62, .36, .06)), (.72, (.16, .28, .13)), (1, (.02, .13, .11))], 1.)
    K.world((.06, .075, .04), 1)
    n = 160
    X = np.linspace(-16, 16, n)
    wt = K.pbr("rwt", (.015, .16, .10), .06, coat=1., alpha=.72, emit=(.05, .5, .28), es=.10)
    v = [(x, .0, 0) for x in X] + [(x, 30, 0) for x in X] + [(x, 0, -6) for x in X]
    WA = K.mesh("rwa", v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(2 * n + i, 2 * n + i + 1, i + 1, i) for i in range(n - 1)], wt, None)
    WA.visible_shadow = False
    B0 = np.array(v)
    bs = []
    for i in range(6):
        e = K.empty("bu", (-3.2 + 1.55 * i, -.25, 0))
        K.prim("uv_sphere", "bu", D.MUST(), e, scale=(.16, .16, .12), segments=30, ring_count=18)
        K.prim("cone", "bu", D.REDB(), e, loc=(0, 0, .22), radius1=.09, radius2=.02, depth=.28, vertices=24)
        K.tube("bu", [(0, 0, 0), (0, 0, -3)], .008, D.BLACK(), e)
        bs.append(e)

    def runner(col, name):
        e = K.empty(name, (0, 0, 0))
        m = K.pbr(name, col, .3, coat=.8, emit=col, es=.55)
        for i in range(5):
            K.prim("torus", name, m, e, loc=(-.13 * i, 0, 0), rot=(0, PI / 2, 0), major_radius=.20 - .028 * i, minor_radius=.020, major_segments=50)
        return e
    A_, W_ = runner((.80, .74, .46), "ra"), runner((1, .46, .04), "rw")
    VA, VW = D.Voice(100, (.80, .72, .42), .7, "va"), D.Voice(200)
    K.light("AREA", (-3, -5, 5), 420, (1, .82, .5), 2, (0, 0, 0)).visible_glossy = False
    K.light("AREA", (3, -4, -3), 240, (.5, 1, .7), 2, (0, 0, -1)).visible_glossy = False
    a = np.linspace(0, 1, 100)

    def anim(t, lt, u):
        B = B0.copy()
        h = .07 * np.sin(X * 1.7 + t * 1.6) + .04 * np.sin(X * 3.1 - t * 2)
        B[:n, 2] = h
        WA.data.vertices.foreach_set("co", B.astype(np.float32).ravel())
        WA.data.update()
        for e in bs:
            e.location.z = float(np.interp(e.location.x, X, h))
        g = seg(u, .16, .92)
        xa, xw = -3.6 + 1.75 * g, -3.6 + 7.0 * g
        A_.location, W_.location = (xa, -.3, .95 + .05 * math.sin(lt * 7)), (xw, -.3, -.95 + .10 * math.sin(lt * 5))
        VA.set(np.column_stack([lerp(-3.7, xa - .5, a), -.3 + 0 * a, .95 + 0 * a]), t, .06, .018, lambda q: q, 5, 8)
        VW.set(np.column_stack([lerp(-3.7, xw - .5, a), -.3 + 0 * a, -.95 + 0 * a]), t, .10, .034, lambda q: q, 18, 14)
        x = lerp(-1.9, .55, ease(u))
        cam((x + lerp(-.9, .5, u), lerp(-6.6, -7.6, u), lerp(.9, .3, u)), (x + .3, 0, -.02), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_table(S, T):
    """Then my greeting will arrive before breakfast! In the bell Burghi has laid a small breakfast table: egg cup, toast, a tin of beans with a candle, a napkin round his neck; he looks at an alarm clock, very content."""
    tk = tunnel(1.)
    E = pod((0, .2, 0), 1.3)
    b, z = riders(E, False)
    TB = K.empty("tb", (.0, -.52, -.12))
    K.prim("cylinder", "tb", D.CREAM(), TB, radius=.42, depth=.02, vertices=70, bevel=.006)
    K.prim("cylinder", "tb", D.BRASS(), TB, loc=(0, 0, -.22), radius=.03, depth=.42, vertices=24)
    K.prim("cylinder", "tb", R.mat("plt", (.10, .36, .18), .2, coat=1.), TB, loc=(-.10, -.08, .02), radius=.14, depth=.015, vertices=50, bevel=.005)
    for i in range(2):
        K.prim("cube", "tb", R.mat("tst", (.52, .26, .05), .9, bump=.7, bscale=30), TB, loc=(-.12 + .05 * i, -.07, .045 + .03 * i), rot=(0, .15 * i, .4 * i), scale=(.07, .065, .013), size=2, bevel=.01)
    V.lathe("tb", [(.035, 0), (.012, .02), (.012, .035), (.040, .06), (.045, .09)], D.BRASS(), TB, n=30).location = (.12, -.16, .01)
    K.prim("uv_sphere", "tb", D.CREAM(), TB, loc=(.12, -.16, .115), scale=(.040, .040, .052), segments=24, ring_count=16)
    BE = D.beans((.0, .10, .01), 1.1, TB, 2)
    K.prim("cylinder", "tb", D.CREAM(), TB, loc=(.0, .10, .19), radius=.010, depth=.08, vertices=16)
    FL = K.prim("uv_sphere", "tb", D.AMBER(3.), TB, loc=(.0, .10, .25), scale=(.010, .010, .022), segments=16, ring_count=10)
    CL = K.empty("clk", (.27, .02, .10), TB)
    K.prim("cylinder", "ck", D.REDB(), CL, rot=(PI / 2, 0, 0), radius=.085, depth=.05, vertices=50, bevel=.01)
    K.prim("cylinder", "ck", D.CREAM(), CL, loc=(0, -.027, 0), rot=(PI / 2, 0, 0), radius=.070, depth=.004, vertices=50)
    for s in (-1, 1):
        K.prim("uv_sphere", "ck", D.BRASS(), CL, loc=(s * .050, 0, .090), scale=(.035, .030, .026), segments=20, ring_count=12)
    HA = K.empty("ha", (0, -.032, 0), CL)
    K.tube("ck", [(0, 0, 0), (0, 0, .055)], .004, D.BLACK(), HA)
    K.tube("ck", [(0, -.032, 0), (.034, -.032, .015)], .005, D.BLACK(), CL)
    NP = K.mesh("nap", [(-.24, -.36, 1.02), (.24, -.36, 1.02), (.18, -.52, .84), (0, -.56, .66), (-.18, -.52, .84)], [(0, 1, 2, 3, 4)], D.CREAM(), b)
    NP.modifiers.new("t", "SOLIDIFY").thickness = .01

    def anim(t, lt, u):
        tk(t, 5)
        E.rotation_euler = (0, .04 * math.sin(lt * 1.5), 0)
        bpy.context.view_layer.update()
        s = math.sin(lt * 5)
        ride(T, t, lt, b, E, x=0, y=.02, s=.86, rot=.05, look=(.5 * math.sin(lt * 1.6), -.4), wide=.3, brow=.7, nod=.06, tilt=.06 * s, arms=(1.4 + .15 * s, 1.4 - .15 * s), blink=lt - .9)
        HA.rotation_euler.y = lt * 5
        FL.scale = (.010, .010, .022 + .004 * math.sin(lt * 19))
        cam((lerp(-.85, .55, ease(u)), lerp(-2.6, -2.2, u), lerp(.75, .45, u)), (.03, -.1, .24), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_words(S, T):
    """It will arrive; but... in which language will he understand you? Ziad and Burghi from behind in the bell; before them in the gold hang all the ways to say something: a hand, a bell, a drum, a flute, a flag, a lamp; and far in front, slow, the wave they do not understand."""
    tk = tunnel(.9)
    E = pod((0, -.2, -.25), 1.)
    b, z = riders(E)
    z.rotation_euler.z = PI + .25
    G_ = []

    def g(x, y, z_):
        e = K.empty("lan", (x, y, z_))
        G_.append((e, x, y, z_))
        return e
    e = g(-1.55, 3.0, .75)
    V.lathe("la", [(.02, .30), (.10, .26), (.13, .05), (.20, -.10), (.19, -.11), (0, -.08)], D.BRASS(), e, n=50)
    K.prim("uv_sphere", "la", D.BRASS(), e, loc=(0, 0, -.13), radius=.045, segments=20, ring_count=12)
    e = g(-.75, 4.2, -.35)
    K.prim("cylinder", "la", D.REDB(), e, radius=.22, depth=.28, vertices=50, bevel=.01)
    K.prim("cylinder", "la", D.CREAM(), e, loc=(0, 0, .145), radius=.215, depth=.02, vertices=50)
    e = g(1.55, 3.4, .55)
    K.tube("la", [(-.38, 0, -.12), (.38, 0, .12)], .035, D.WOOD(), e)
    for i in range(5):
        K.prim("uv_sphere", "la", D.BLACK(), e, loc=(-.10 + .09 * i, -.032, -.03 + .028 * i), scale=(.014, .008, .014), segments=12, ring_count=8)
    e = g(.85, 4.6, -.55)
    K.tube("la", [(0, 0, -.40), (0, 0, .35)], .016, D.WOOD(), e)
    K.mesh("la", [(0, 0, .34), (.40, .03, .24), (0, 0, .10)], [(0, 1, 2)], D.MUST(), e).modifiers.new("t", "SOLIDIFY").thickness = .012
    e = g(.05, 3.8, 1.10)
    V.lathe("la", [(.05, -.14), (.10, -.12), (.10, .10), (.03, .17), (0, .17)], K.pbr("lgl", (1, .7, .3), .1, coat=1., emit=(1, .50, .08), es=1.0), e, n=30)
    K.prim("torus", "la", D.BRASS(), e, loc=(0, 0, .22), rot=(PI / 2, 0, 0), major_radius=.06, minor_radius=.010, major_segments=30)
    VO = D.Voice(300)
    a = np.linspace(-1, 1, 240)

    def anim(t, lt, u):
        tk(t, 2)
        for i, (e, x, y, z_) in enumerate(G_):
            k = ease(seg(u, .20 + .07 * i, .32 + .07 * i))
            e.scale = (max(1e-3, k),) * 3
            e.location = (x, y, z_ + .07 * math.sin(lt * 1.7 + i))
            e.rotation_euler = (0, .25 * math.sin(lt * 2.4 + i * 2), .4 * math.sin(lt + i))
        VO.set(np.column_stack([3.4 * a, 9 + 0 * a, .15 + 0 * a]), t, .42, .06, lambda q: math.exp(-((q - .5) / .24) ** 2), 11, 3.4)
        bpy.context.view_layer.update()
        ride(T, t, lt, b, E, x=-.32, y=0, s=.62, rot=PI - .35, look=(0, .2), wide=.6, brow=.2, tilt=.16 * math.sin(lt * 1.5), arms=(1.2, 1.9), blink=9)
        zi(T, t, z, None, (.30, -.30, 1.30, -1.4, .4), 1., brows=.2, yaw=.55, blink=lt - 1.9)
        cam((lerp(.8, -.5, ease(u)), lerp(-3.4, -2.9, u), lerp(.45, .75, u)), (0, 3, .18), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim
