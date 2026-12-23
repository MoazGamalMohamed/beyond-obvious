"""FILM 8, scene 15: the open sea. Eight arms held out, eight pairs of cuffs in the sand, everything comes back; and in a dry valley a stone goes for a walk.

Lines: 0 B Ziad! it is him! Inky! | 1 Z will you arrest him? | (eight arms, and the cuffs fall) | 2 B the keys are lost | 3 Z well done, Burghi | 4 Z they looked for him in the pipes and found no trace | 5 Z and the director said: he did not even leave us a message! | 6 B wait... your watch! and my hat! and the prize! | 7 B he was with us all the way! | 8 Z his arm appeared in every scene. did you see it? | (he waves, and the sea closes) | 9 B Ziad... this stone walks. is it an octopus? | 10 Z no. this is a stone. a real stone! | 11 Z follow us. we shall find out who moves the stones in Death Valley
The arm of Inky: returns everything.
"""
import math
import random

try:
    import aqua as A
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from f805_arms import watch
    from f806_hearts import trail
    from f807_otto import piece, splash
    from f808_face import cap
    from f810_mimic import trophy
    from f813_dream import glasses
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_loot",)
SOURCES = [(4, 5, "NPR 2016")]
SKIN, DOT = (.86, .16, .055), (.42, .03, .03)


def put(b, x, y, z=0., yaw=0., roll=0.):
    place(b, x, y, z, yaw)
    b.rotation_euler.y = roll


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_him)), dict(t0=w(1) - .3, f=live(s_arrest)), dict(t0=T.we(1) + .2, f=live(s_eight)), dict(t0=w(2) - .3, f=live(s_keys)), dict(t0=w(3) - .3, f=live(s_bravo)), dict(t0=w(4) - .3, f=live(s_pipes)),
            dict(t0=w(5) - .3, f=live(s_letter)), dict(t0=w(6) - .3, f=live(s_loot)), dict(t0=w(7) - .3, f=live(s_withus)), dict(t0=w(8) - .3, f=live(s_every)), dict(t0=T.we(8) + .2, f=live(s_wave)), dict(t0=w(9) - .3, f=live(s_stone)),
            dict(t0=w(10) - .3, f=live(s_real)), dict(t0=w(11) - .3, f=live(s_valley))]


def gradient(loc, size, cols, k=1.):
    """A backdrop from the horizon up: cols = [(height 0..1, colour)]."""
    m = bpy.data.materials.new("grd")
    m.use_nodes = True
    N_, L_ = m.node_tree.nodes, m.node_tree.links.new
    N_.clear()
    tc, sx, cr, em, ou = (N_.new(q) for q in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB", "ShaderNodeEmission", "ShaderNodeOutputMaterial"))
    L_(tc.outputs["Generated"], sx.inputs[0])
    L_(sx.outputs[2], cr.inputs[0])
    L_(cr.outputs[0], em.inputs[0])
    L_(em.outputs[0], ou.inputs[0])
    em.inputs[1].default_value = k
    e = cr.color_ramp
    e.elements[0].position, e.elements[0].color = cols[0][0], (*cols[0][1], 1)
    e.elements[1].position, e.elements[1].color = cols[-1][0], (*cols[-1][1], 1)
    for p, c in cols[1:-1]:
        e.elements.new(p).color = (*c, 1)
    o = K.mesh("grd", [(-size[0], 0, 0), (size[0], 0, 0), (size[0], 0, size[1]), (-size[0], 0, size[1])], [(0, 1, 2, 3)], m, None, smooth=False, loc=loc)
    o.visible_shadow = False
    return o


def dawn(k=1., seed=1, tgt=(0, 0, .8), rocks=True, flat=3.0):
    """Morning, seen from the sea floor: gold low down, green above it, deep teal on top; shafts of sun, dark kelp. Returns (move, h)."""
    K.world((.16, .10, .04), 1)
    gradient((0, 15, -1.5), (24, 14), [(.0, (1, .42, .08)), (.16, (1, .56, .16)), (.30, (.70, .52, .20)), (.48, (.10, .36, .30)), (.95, (.01, .12, .20))], 1.15)
    h = lambda x, y: .55 * min(1, max(0, (math.hypot(x, y) - flat) / 5)) * (.6 * K.fbm(x * .25 + seed, y * .25, 0, 4) + .2) + .018 * math.sin(3 * y + 7 * K.fbm(x * .3, y * .3, seed, 2))
    K.terrain("sd", K.pbr("snd", (.95, .58, .24), .95, bump=.5, bscale=14, col2=(.66, .36, .14), cscale=1.2), (44, 30), 170, lambda x, y: h(x, y + 6)).location = (0, 6, 0)
    K.prim("cylinder", "sun", K.pbr("sunm", (1, .8, .4), .5, emit=(1, .72, .30), es=3.4), None, loc=(1.2, 14.5, 2.0), rot=(PI / 2, 0, 0), radius=1.3, depth=.05, vertices=90)
    q = random.Random(seed)
    dk = [K.pbr("klk%d" % i, c, .6, sss=.2) for i, c in enumerate(((.10, .16, .04), (.16, .20, .03), (.06, .13, .06)))]
    KP = []
    for i in range(15):
        x = q.choice((-1, 1)) * q.uniform(2.3, 7.5)
        y = q.uniform(3, 9)
        E = K.empty("kl", (x, y, h(x, y) - .05))
        H_ = q.uniform(3.2, 6.0)
        K.tube("kl", [(0, 0, 0), (.12, 0, H_ * .35), (-.08, 0, H_ * .7), (.15, 0, H_)], .035, dk[i % 3], E, [1.2, 1, .8, .3])
        for j in range(int(H_ * 3)):
            z = .4 + j / 3
            sd = (-1) ** j
            K.prim("uv_sphere", "kl", dk[(i + j) % 3], E, loc=(sd * .17, 0, z), rot=(0, sd * .95, 0), scale=(.05, .012, .20), segments=14, ring_count=10)
        KP.append((E, i))
    if rocks:
        A.reef(13, h, seed + 4, ((-6, 6), (2.6, 7)), 1.3)
    m = K.pbr("lgr", (1, .9, .5), .5, alpha=.06, emit=(1, .80, .40), es=.35)
    R = [K.prim("cone", "ry", m, None, loc=(x, 6 + (i % 2), 3.2), rot=(0, .40, 0), radius1=.60, radius2=.14, depth=9, vertices=40, end_fill_type="NOTHING") for i, x in enumerate((-4.6, -2.4, .3, 2.9))]
    K.light("AREA", (1.6, 4.4, 3.0), 330 * k, (1, .62, .24), 1.8, tgt)
    K.light("AREA", (-2.8, -3.8, 3.2), 170 * k, (1, .82, .58), 1.7, tgt)
    K.light("AREA", (3.0, -2.2, 2.4), 70 * k, (.25, .85, .85), 1.5, tgt)
    sh = A.shoal(12, (0, 8, 3.2), (6, 1.5, 1.0), .7, seed, 1.3, (((.10, .09, .05), (.4, .2, .05)), ((1, .55, .05), (.02, .10, .20))))
    bb = A.bubbles(20, ((-3.4, 3.4), (.2, 3), (0, 3.8)), seed=seed)

    def move(t):
        bb(t)
        sh(t)
        for E, i in KP:
            E.rotation_euler.y = .06 * math.sin(t * .8 + i)
        for i, o in enumerate(R):
            o.rotation_euler.y = .40 + .04 * math.sin(t * .6 + i)
    return move, h


def pipemouth(loc=(-2.0, .6, 0), rot=-.5):
    """The end of the pipe, in a green wall of old stones."""
    E = K.empty("pm", loc)
    E.rotation_euler.z = rot
    st, ir = K.pbr("rkm", (.30, .19, .14), .85, bump=.9, bscale=7, col2=(.40, .42, .14), cscale=2.6), K.pbr("pmi", (.05, .13, .13), .45, .6, bump=.3, bscale=9, col2=(.40, .16, .05), cscale=3.)
    q = random.Random(5)
    for i in range(16):
        a = 2 * PI * i / 16
        K.prim("ico_sphere", "pm", st, E, loc=(1.12 * math.cos(a), .55 + q.uniform(-.1, .2), 1.05 + 1.12 * math.sin(a)), scale=(.38, .42, .34), subdivisions=4, radius=1)
    K.prim("torus", "pm", ir, E, loc=(0, .02, 1.05), rot=(PI / 2, 0, 0), major_radius=.86, minor_radius=.075, major_segments=70)
    K.prim("cylinder", "pm", K.pbr("ppd", (.008, .006, .012), .9), E, loc=(0, .35, 1.05), rot=(PI / 2, 0, 0), radius=.84, depth=.1, vertices=60)
    return E


# ---------------------------------------------------------------- everything the arm took
def stuff():
    """{name: empty}, the grip is at the origin."""
    go, bk, wd = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    D = {}
    D["watch"] = watch(None, 1.7)
    E = K.empty("i_hat", (0, 0, 0))
    h = A.sou(E, .78)
    h.location = (0, 0, .02)
    D["hat"] = E
    E = K.empty("i_tr", (0, 0, 0))
    trophy(E, .85).location = (0, 0, -.16)
    D["trophy"] = E
    E = K.empty("i_to", (0, 0, 0))                                                       # the torch
    K.prim("cylinder", "it", bk, E, rot=(0, PI / 2, 0), radius=.036, depth=.26, vertices=30, bevel=.006)
    V.lathe("it", [(.036, 0), (.070, .07), (.070, .11), (0, .11)], go, E, n=40).rotation_euler = (0, -PI / 2, 0)
    E.children[-1].location = (-.12, 0, 0)
    K.prim("uv_sphere", "it", K.pbr("lng", (1, .74, .30), .1, emit=(1, .60, .16), es=5.), E, loc=(-.235, 0, 0), scale=(.014, .062, .062), segments=24, ring_count=14)
    D["torch"] = E
    E = K.empty("i_fl", (0, 0, 0))                                                       # the green flask
    V.lathe("if", [(.0, -.14), (.10, -.14), (.115, -.11), (.035, .06), (.035, .15), (.048, .16)], K.pbr("flg", (.8, 1, .9), .03, coat=1., alpha=.25), E, n=40)
    V.lathe("if", [(.0, -.13), (.095, -.13), (.105, -.11), (.062, -.02), (0, -.02)], K.pbr("flq", (.20, .90, .08), .1, emit=(.15, .9, .05), es=.6), E, n=40)
    D["flask"] = E
    E = K.empty("i_st", (0, 0, 0))
    K.tube("is", [(-.24, 0, 0), (0, 0, 0), (.20, 0, 0)], .015, wd, E)
    K.prim("uv_sphere", "is", K.pbr("dst", (1, .85, .55), .5), E, loc=(.22, 0, 0), scale=(.034, .026, .026), segments=20, ring_count=12)
    D["stick"] = E
    E = K.empty("i_ki", (0, 0, 0))
    piece("king", (.96, .80, .52), .62, E).location = (0, 0, -.18)
    D["king"] = E
    E = K.empty("i_ca", (0, 0, 0))
    cap(E, .72)
    D["cap"] = E
    E = K.empty("i_ma", (0, 0, 0))
    A.mask(E).scale = (1.5,) * 3
    D["mask"] = E
    E = K.empty("i_gl", (0, 0, 0))
    glasses(E, .85)
    D["glasses"] = E
    return D


def grab(O, i, p, up=.35, hook=.35):
    """Spec: arm i of O goes to the world point p."""
    M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
    c = O.R.location
    m = (Vector(p) + c) / 2
    v = Vector((m.x + (p[0] - c.x) * .45, m.y - .05, max(p[2], .35) + up * .4))
    return dict(to=tuple(M @ Vector(p)), via=tuple(M @ v), hook=hook)


def s_him(S, T):
    """The pipe ends, and behind it lies the whole sea, gold from one side to the other. On a stone in front of the sun somebody sits and waits for them."""
    mv, h = dawn(1., 2)
    pipemouth((-2.05, 1.1, 0), .5)
    z = A.ziad((-1.55, .15, 0), .75)
    b = A.burghi(hat=False)
    K.prim("ico_sphere", "rk", K.pbr("rkm", (.30, .19, .14), .85, bump=.9, bscale=7, col2=(.62, .44, .20), cscale=2.6), None, loc=(1.35, 1.6, .05), scale=(.85, .65, .50), subdivisions=5, radius=1)
    O = Q.Octo(1.0, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (1.35, 1.45, .50), -.35

    def anim(t, lt, u):
        mv(t)
        j = seg(lt, .5, .85)
        put(b, lerp(-1.1, -.62, ease(seg(lt, 0, .5))), -.45, .22 * math.sin(PI * j) + .04 * abs(math.sin(lt * 9)) * (lt > .9), .75)
        C.act(t, T.amp(t, "B"), look=(.6, .2), wide=.9, brow=.6, yaw=.2, arms=(1.9 + .4 * math.sin(lt * 13), 2.0), blink=lt - 1.9)
        g = .5 + .5 * math.sin(lt * 5)
        O.pose(t, look=(-.5, 0), lid=.25, low=.4, tilt=.25, blink=lt - 1.4, arms={2: dict(first=.8, up=.8, curl=.2 + .25 * g, side=.3 * math.sin(lt * 5), floor=False, len=.9)})
        hands(z, HANG, ((.36, -.40, 1.10, .1, .8), HANG[1]), ease(seg(lt, .6, 1.0)))
        K.face(z, brows=.6, lids=.05, jaw=.1, yaw=.15, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-1.2, .4, ease(u)), lerp(-3.9, -4.7, u), lerp(1.0, 1.4, u)), (lerp(-.25, .0, u), .5, lerp(1.05, 1.12, u)), 24, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_arrest(S, T):
    """Will you arrest him? Very near: a claw with an open pair of cuffs, and behind it, small and orange and without a lawyer, the wanted person."""
    mv, h = dawn(.9, 3)
    b = A.burghi(hat=False)
    z = A.ziad((-1.45, .45, 0), .55)
    O = Q.Octo(.95, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (1.15, .95, 0), -.45
    CF, CF2 = A.cuff(None, .13), A.cuff(None, .13)

    def anim(t, lt, u):
        mv(t)
        put(b, -.45, -.25, 0, .55)
        k = ease(seg(lt, .4, 1.0))
        C.act(t, 0, look=(.7, .0), wide=.2, brow=-.4, yaw=lerp(.0, .25, k), arms=(lerp(.5, 1.45, k), .5), blink=lt - 1.2)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.1"].matrix_world.translation
        w = .3 * math.sin(lt * 3)
        CF.location, CF.rotation_euler = c + Vector((.02, -.05, -.16)), (0, 0, w)
        CF2.location, CF2.rotation_euler = c + Vector((.02 + .15 * math.sin(w), -.05, -.45)), (0, .3 + w, .9)
        O.pose(t, look=(-.6, .1), lid=.15, wide=.3, tilt=.30, blink=lt - 1.6)
        hands(z, HANG, ((.38, -.40, 1.12, .1, .8), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=.05, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - .8)
        S3.wear(z)
        cam((lerp(.9, -.2, ease(u)), lerp(-3.3, -3.7, u), lerp(1.4, 1.1, u)), (lerp(.05, .0, u), .2, lerp(.95, .98, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_eight(S, T):
    """The prisoner holds out his arms. All eight. Burghi looks at the bunch of cuffs, for a very long time. Then he opens the claw. Eight pairs fall into the sand, one after another."""
    mv, h = dawn(1., 4)
    b = A.burghi(hat=False, cuffs=False)
    O = Q.Octo(1.05, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (.98, .25, 0), -.65
    CF = [(A.cuff(None, .062), i) for i in range(8)]
    d = T.w(2) - .3 - T.we(1) - .2
    a = d * .56

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .1, .8))
        ar = {}
        for i in range(8):
            q = i / 7
            ar[i] = grab(O, i, (lerp(1.5, .28, k) + .10 * math.sin(i * 2.2), -.35 + .75 * (i % 4) / 3, .45 + .85 * (i // 4) + .05 * math.sin(lt * 3 + i) + .12 * (i % 4)), .5, 0) if k > .02 else {}
        O.pose(t, look=(-.6, lerp(.1, .4, u)), lid=lerp(.1, .3, u), wide=.3 * k, low=.3 * seg(lt, a, d), tilt=.15, blink=lt - 1.7, arms=ar)
        down = ease(seg(lt, .7, 1.1)) - ease(seg(lt, a + .7, d))
        put(b, -.78, -.15, 0, .50)
        C.act(t, 0, look=(lerp(.7, .5, down), lerp(.2, -.7, down)), wide=.2 + .3 * (lt < .8), brow=lerp(-.3, -1, down) if lt < a else lerp(-1, .5, seg(lt, a, d)), yaw=.10, nod=.12 * down, arms=(1.25, .5), blink=lt - 1.9)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.1"].matrix_world.translation
        for o, i in CF:
            t0 = a + .11 * i
            v = lt - t0
            q = (i - 3.5) * .30
            if v < 0:
                o.location, o.rotation_euler = c + Vector((.13 * math.sin(q), -.05 - .01 * i, -.05 - .13 * math.cos(q))), (0, PI / 2 - q + .1 * math.sin(lt * 5 + i), 0)
            else:
                x, y = c.x + .13 * math.sin(q) + (.05 * (i - 3.5)) * min(v, .7), c.y - .10 - .02 * (i % 3)
                z_ = c.z - .15 - 2.2 * v * v
                fl = h(x, y) + .02 + .015 * (i % 3)
                o.location = (x, y, max(fl, z_))
                o.rotation_euler = (min(1, v * 2) * PI / 2, PI / 2 - q + min(v, .5) * 4, i * .7)
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.8, -3.3, u), lerp(1.5, 1.0, u)), (lerp(.12, -.05, u), .05, lerp(.95, .82, u)), 26, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_keys(S, T):
    """The keys are lost. What a pity. Behind his back one claw buries a small golden key, very badly."""
    mv, h = dawn(1., 5)
    b = A.burghi(hat=False, cuffs=False)
    KY = K.empty("ky", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "ky", go, KY, rot=(PI / 2, 0, 0), major_radius=.055, minor_radius=.014)
    K.tube("ky", [(0, 0, -.05), (0, 0, -.13), (0, 0, -.22)], .013, go, KY)
    for z_ in (-.17, -.215):
        K.prim("cube", "ky", go, KY, loc=(.028, 0, z_), scale=(.024, .008, .012), size=2)
    X = splash(30, "sds", (1, .70, .32), .022, 4)
    F, fm = A.fish(None, (1, .55, .05), (.02, .10, .35), 1.5, 2)

    def anim(t, lt, u):
        mv(t)
        s = math.sin(lt * 10)
        put(b, .0, .0, .0, -.75 + .05 * s)                                                 # half turned, so that we see the claw behind him
        C.act(t, T.amp(t, "B"), look=(.9 * math.sin(lt * 2.0), .8), wide=0, brow=.9, yaw=.75, nod=-.08, arms=(.55 + .22 * s, .6), blink=lt - 1.0)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.1"].matrix_world.translation
        KY.location, KY.rotation_euler = c + Vector((0, -.05, -.02)), (0, .2 * s, .3)
        q = (lt * 1.6) % 1
        X((c.x, c.y, .06), q * .6, (.5, -.1, .7), 1.1, floor=.02)
        F.location, F.rotation_euler = (lerp(1.7, 1.15, ease(seg(lt, .2, .9))), -.1, .75 + .04 * math.sin(lt * 4)), (0, -.35, .2)
        fm(t, .7)
        cam((lerp(-.6, .6, ease(u)), lerp(-2.9, -3.3, u), lerp(.8, 1.05, u)), (lerp(.15, .22, u), .0, lerp(.80, .84, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bravo(S, T):
    """Well done, Burghi. A hand on a shoulder that is a hinge. The robot grows two centimetres; one tear of oil runs down."""
    mv, h = dawn(1., 6)
    b = A.burghi(hat=False, cuffs=False)
    z = A.ziad((-.58, .12, 0), .35)
    TR = K.prim("uv_sphere", "tr", K.pbr("oil", (.10, .05, .01), .05, coat=1.), None, scale=(.018, .014, .026), segments=20, ring_count=14)
    O = Q.Octo(.7, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (2.0, 2.0, 0), -.4

    def anim(t, lt, u):
        mv(t)
        O.pose(t, look=(-.4, .1), lid=.3, low=.45, tilt=.2)
        k = ease(seg(lt, .2, .7))
        put(b, .30, -.12, .04 * k, -.25)
        C.act(t, 0, look=(-.7, .4), wide=.3, brow=lerp(-.5, .8, k), yaw=-.30, tilt=-.06, arms=(.5, .6), blink=lt - 1.0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        q = seg(lt, .9, 2.4)
        TR.location = H @ Vector((-.20 - .03 * q, -.37 + .04 * q, -.02 - .16 * q))
        TR.hide_render = lt < .9
        hands(z, HANG, ((.44, -.30, 1.02 + .02 * math.sin(lt * 5), .1, .8), HANG[1]), k)
        K.face(z, brows=.5, lids=-.05, jaw=T.amp(t, "Z") * .85, yaw=.40, pitch=.12, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(.9, .0, ease(u)), lerp(-2.7, -3.0, u), lerp(1.4, 1.25, u)), (-.08, .0, lerp(1.10, 1.14, u)), 27, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_pipes(S, T):
    """They looked for him in the pipes. A wall of pipe ends; out of each one comes a torch, then a face with a cap, then a question. In one of them a fish has no idea either."""
    K.world((.010, .020, .022), 1)
    K.prim("cube", "wl", K.pbr("wlb", (.07, .16, .16), .7, bump=.5, bscale=4, col2=(.14, .10, .05), cscale=2.), None, loc=(0, 1.5, 2), scale=(7, .4, 4), size=2)
    K.prim("cube", "wl", K.pbr("wfl", (.03, .07, .08), .12, coat=.8), None, loc=(0, 0, -.05), scale=(7, 4, .05), size=2)
    ir, go = K.pbr("pmi", (.05, .13, .13), .45, .6, bump=.3, bscale=9, col2=(.40, .16, .05), cscale=3.), K.pbr("hcp", (1, .50, .16), .25, 1.)
    HO = ((-1.35, 1.95, .44), (.05, 2.15, .40), (1.42, 1.80, .46), (-.72, .85, .42), (.80, .75, .44))
    for i, (x, z_, r) in enumerate(HO):
        K.prim("torus", "ph", (ir, go)[i % 2], None, loc=(x, .98, z_), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.065, major_segments=60)
        V.lathe("ph", [(r, 0), (r + .03, 0), (r + .03, .22), (r, .22)], ir, None, n=60).location = (x, 1.12, z_)
        bpy.context.scene.collection.objects[-1].rotation_euler = (PI / 2, 0, 0)
        K.prim("cylinder", "ph", K.pbr("ppd", (.008, .006, .012), .9), None, loc=(x, 1.08, z_), rot=(PI / 2, 0, 0), radius=r, depth=.03, vertices=60)
        for j in range(6):
            a = PI / 3 * j
            K.prim("cylinder", "ph", go, None, loc=(x + (r + .02) * math.cos(a), .90, z_ + (r + .02) * math.sin(a)), rot=(PI / 2, 0, 0), radius=.028, depth=.03, vertices=6)
    fc = [K.pbr("hd%d" % i, c, .5, sss=.2) for i, c in enumerate(((.72, .42, .24), (.36, .18, .09), (.86, .58, .38)))]
    G = []
    for i, n in enumerate((0, 2, 3)):
        x, z_, r = HO[n]
        E = K.empty("gd", (x, .9, z_))
        K.prim("uv_sphere", "gd", fc[i], E, scale=(.22, .21, .25), segments=40, ring_count=28)
        K.prim("uv_sphere", "gd", fc[i], E, loc=(0, -.22, -.02), radius=.052, segments=20, ring_count=14)
        for s in (-1, 1):
            K.prim("uv_sphere", "gd", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), E, loc=(s * .080, -.178, .065), scale=(.048, .030, .052), segments=20, ring_count=14)
            K.prim("uv_sphere", "ey", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(s * .080, -.206, .065), radius=.020, segments=16, ring_count=10)
        mo = K.pbr("mst%d" % i, ((.10, .05, .02), (.02, .02, .02), (.70, .36, .10))[i], .7, bump=.6, bscale=40)
        K.tube("gd", [(-.12, -.18, -.12 + .02 * i), (0, -.215, -.075), (.12, -.18, -.12 + .02 * i)], .030, mo, E, [.4, 1.2, .4])
        cap(E, .92, (0, 0, .13))
        TO = K.empty("tc", (.22, -.18, -.20), E)
        K.prim("cylinder", "tc", K.pbr("5k", (.01, .01, .02), .04, coat=1.), TO, rot=(PI / 2, 0, 0), radius=.034, depth=.20, vertices=24)
        K.prim("uv_sphere", "tc", K.pbr("lng", (1, .74, .30), .1, emit=(1, .60, .16), es=5.), TO, loc=(0, -.11, 0), scale=(.040, .012, .040), segments=20, ring_count=12)
        l = K.light("SPOT", (0, -.14, 0), 26, (1, .86, .58), .04, None, TO, angle=30, blend=.5)
        l.rotation_euler = (PI / 2, 0, 0)
        G.append((E, TO, x, z_, i))
    F, fm = A.fish(None, (1, .55, .05), (.02, .10, .35), 2.0, 2)
    K.light("AREA", (-2.6, -3.4, 3.4), 170, (1, .80, .52), 1.6, (0, 1, 1.4))
    K.light("AREA", (2.6, -2.6, 1.4), 70, (.25, .85, .85), 1.4, (0, 1, 1.4))
    d = T.w(5) - T.w(4)

    def anim(t, lt, u):
        for E, TO, x, z_, i in G:
            k = ease(seg(lt, .15 + .55 * i, .55 + .55 * i))
            E.location = (x, lerp(1.35, .72, k), z_ - .02)
            E.rotation_euler = (.08, 0, .6 * math.sin(lt * 1.8 + i * 2) * k)
            TO.rotation_euler = (.25 * math.sin(lt * 2.1 + i), 0, .7 * math.sin(lt * 1.5 + i * 2.5))
        k = ease(seg(lt, 1.6, 2.1))
        F.location, F.rotation_euler = (.80, lerp(1.4, .72, k), .75), (0, 0, PI / 2 + .3 * math.sin(lt * 3))
        fm(t, .7)
        cam((lerp(-1.2, .9, ease(u)), lerp(-3.0, -3.3, u), lerp(1.2, 1.6, u)), (lerp(-.12, .06, u), .9, lerp(1.42, 1.45, u)), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_letter(S, T):
    """The empty tank, the lid ajar, a row of wet round prints on the glass; and on it a small letter box with a small flag. The director opens it. One moth, and it is offended."""
    A.hall(.85, 4.2)
    mv, ld, top = A.tank(.35, .9, 1.35, 1.45, .35)
    q = K.pbr("dmp", (.55, .85, .85), .05, coat=1., alpha=.45)
    for i in range(11):
        K.prim("torus", "dm", q, None, loc=(-.55 + .085 * i, .305, 1.34 - .10 * i + .04 * (i % 2)), rot=(PI / 2, 0, 0), major_radius=.040 - .002 * i, minor_radius=.008)
    BX = K.empty("bx", (-1.25, .25, 0))
    wd, rd, go = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("lbx", (.80, .12, .03), .3, coat=.7), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.tube("bx", [(0, 0, 0), (0, 0, .5), (0, 0, .95)], .035, wd, BX)
    pts = [(-.17, -.17), (.17, -.17)] + [(.17 * math.cos(a), .06 + .17 * math.sin(a)) for a in np.linspace(0, PI, 14)]
    n = len(pts)
    K.mesh("bx", [(x, y, 1.15 + z_) for y in (-.26, .26) for x, z_ in pts], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))], rd, BX, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.prim("cube", "bx", K.pbr("ppd", (.008, .006, .012), .9), BX, loc=(0, .20, 1.13), scale=(.15, .01, .16), size=2)
    DR = K.empty("dr", (0, -.265, .98), BX)
    K.mesh("bx", [(x, 0, z_ + .17) for x, z_ in pts], [tuple(range(n))], rd, DR, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .014
    K.prim("uv_sphere", "bx", go, DR, loc=(0, -.02, .26), radius=.020)
    FL = K.empty("fl", (.18, 0, 1.12), BX)
    K.prim("cube", "bx", go, FL, loc=(.012, 0, .13), scale=(.006, .012, .13), size=2)
    K.prim("cube", "bx", go, FL, loc=(.012, -.05, .22), scale=(.006, .06, .04), size=2)
    MT = K.empty("mt", (0, 0, 0))
    K.prim("uv_sphere", "mt", K.pbr("mtb", (.40, .22, .08), .9, bump=.6, bscale=60), MT, scale=(.018, .045, .018), segments=16, ring_count=12)
    WG = []
    for s in (-1, 1):
        W_ = K.empty("wg", (0, 0, .01), MT)
        K.mesh("mt", [(0, -.03, 0), (s * .10, -.06, 0), (s * .13, .02, 0), (s * .07, .08, 0), (0, .03, 0)], [(0, 1, 2, 3, 4)], K.pbr("mtw", (.85, .60, .30), .8), W_, smooth=False)
        WG.append((W_, s))
    z = A.ziad((-1.95, -.1, 0), .65)
    K.light("SPOT", (-1.3, -2.6, 3.4), 260, (1, .84, .56), .2, (-1.2, .1, 1.1), angle=34, blend=.6)
    a = .75

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .45, .8))
        DR.rotation_euler.x = 1.9 * k
        FL.rotation_euler.x = 1.45 * ease(seg(lt, 1.2, 1.35))
        v = max(0, lt - a)
        MT.location = (-1.25 + .30 * math.sin(v * 3.4) * min(1, v), .10 - .55 * min(1, v * 1.2), 1.18 + .38 * v + .06 * math.sin(v * 11))
        MT.rotation_euler = (.5, 0, .8 * math.sin(v * 2))
        MT.hide_render = lt < a
        for W_, s in WG:
            W_.rotation_euler.y = -s * (.2 + 1.0 * math.sin(lt * 38))
        ld.rotation_euler.y += .0
        hands(z, HANG, ((.42, -.46, 1.16, .1, .9), (-.36, -.36, lerp(1.0, 1.30, seg(lt, 1.0, 1.3)), .1, .8)), ease(seg(lt, .05, .4)))
        K.face(z, brows=lerp(.3, 1, k), lids=.10, jaw=T.amp(t, "Z"), yaw=.25, pitch=lerp(.12, -.08, seg(lt, 1.0, 1.6)), blink=lt - 1.7)
        S3.wear(z)
        cam((lerp(.8, -.6, ease(u)), lerp(-3.5, -3.7, u), lerp(1.6, 1.3, u)), (lerp(-.35, -.55, u), .3, lerp(1.02, 1.12, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


ORDER = ("watch", "hat", "trophy", "torch", "flask", "king", "cap", "mask")
LOOTPT = ((.62, -.05, 1.62), (-.10, .0, 2.02), (.95, -.10, .95), (-.95, -.10, .90), (.52, .1, 2.30), (-.66, -.05, 1.62), (-.50, .1, 2.42), (.10, -.55, .62))


def s_loot(S, T):
    """One moment. He turns round, and behind him sits a museum: eight arms, and in every one something that belongs to somebody. The watch! The hat! The prize!"""
    mv, h = dawn(1.05, 7)
    O = Q.Octo(1.12, SKIN, DOT, .6, name="oc")
    O.R.location = (.70, .55, 0)
    I = stuff()
    b = A.burghi(hat=False, cuffs=False)
    z = A.ziad((-1.85, .35, 0), .55)
    for n in ("stick", "glasses"):
        I[n].location = (0, 0, -9)
    ARM = {"watch": 2, "hat": 6, "trophy": 1, "torch": 5, "flask": 3, "king": 7, "cap": 4, "mask": 0}
    nw = len(T.lines[6]["words"])
    w = lambda i: T.w(6, min(i, nw - 1)) - T.w(6) + .3

    def anim(t, lt, u):
        mv(t)
        ar = {}
        for n, p in zip(ORDER, LOOTPT):
            i = ARM[n]
            hi = {"watch": w(1), "hat": w(2), "trophy": w(3)}.get(n)
            e = math.sin(PI * seg(lt, hi - .05, hi + .6)) if hi else 0
            q = Vector((.70 + p[0] * 1.0, .45 + p[1] - .3 * e, p[2] * .92 + .05 * math.sin(lt * 3 + i) + .16 * e))
            ar[i] = grab(O, i, q, .15, .30)
            I[n].location = q + Vector((0, -.07, .05))
            I[n].rotation_euler = (0, .16 * math.sin(lt * 4 + i), .3 * math.sin(lt * 2 + i))
        O.pose(t, look=(-.4, .1), lid=.30, low=.45, tilt=.18, blink=lt - 1.3, arms=ar)
        k = ease(seg(lt, .1, .5))
        put(b, -.85, -.55, .16 * abs(math.sin(lt * 6)) * seg(lt, .5, .7), lerp(-.3, .75, k))
        C.act(t, T.amp(t, "B"), look=(.6, .4), wide=k, brow=lerp(.2, -.5, k), yaw=.2, nod=-.08, arms=(1.6 + .3 * math.sin(lt * 9), 1.4), blink=9, shake=.4 * k)
        hands(z, HANG, ((.34, -.40, 1.16, .1, .8), (-.24, -.40, 1.48, -1.2, .9)), ease(seg(lt, .5, .9)))
        K.face(z, brows=1, lids=.35, jaw=.35 * k, yaw=.30, blink=lt - 2.0)
        S3.wear(z)
        cam((lerp(-1.2, .5, ease(u)), lerp(-4.1, -4.4, u), lerp(.8, 1.35, u)), (lerp(-.05, .0, u), .2, lerp(1.18, 1.22, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_withus(S, T):
    """He was with us the whole way! The hat comes back, gently, from above, a bit crooked. Burghi under it has forgotten that he is angry."""
    mv, h = dawn(1., 8)
    b = A.burghi(hat=False, cuffs=False)
    O = Q.Octo(1.0, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (.98, .35, 0), -.45
    HT = A.sou(None, .98)
    WT = watch(None, 1.5)
    z = A.ziad((-1.75, .2, 0), .65)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .3, 1.0))
        put(b, -.42, -.10, .0, .20)
        C.act(t, T.amp(t, "B"), look=(.6, lerp(.7, .1, seg(lt, .9, 1.3))), wide=.6, brow=lerp(-.2, .8, k), yaw=.12, tilt=.07 * math.sin(lt * 6), arms=(1.5, 1.7 + .2 * math.sin(lt * 9)), blink=lt - 1.05)
        bpy.context.view_layer.update()
        M = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((0, .03, .325)) @ Matrix.Rotation(.10, 4, "Y") @ Matrix.Rotation(-.13, 4, "X")
        HT.matrix_world = Matrix.Translation((.45 * (1 - k), 0, .62 * (1 - k))) @ M
        p = HT.matrix_world.translation + Vector((.10, .02, .18))
        q = p.lerp(Vector((.35, -.1, 1.7)), ease(seg(lt, 1.15, 1.7)))
        pw = Vector((-1.15, -.05, 1.18))
        gw = ease(seg(lt, .5, 1.5))
        pw = Vector((.4, -.3, .9)).lerp(pw, gw)
        O.pose(t, look=(-.7, .3), lid=.3, low=.5, tilt=.28, blink=lt - 1.5, arms={6: grab(O, 6, q, .6, .3), 7: grab(O, 7, pw, .1, .3)})
        WT.location, WT.rotation_euler = pw + Vector((-.03, -.07, .03)), (0, .3 * math.sin(lt * 4), .2)
        hands(z, HANG, ((.52, -.34, 1.08, .1, .5), HANG[1]), ease(seg(lt, .4, 1.0)))
        K.face(z, brows=.8, lids=.1, jaw=.15, yaw=.10, pitch=.05, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(1.0, -.3, ease(u)), lerp(-3.5, -3.9, u), lerp(1.7, 1.25, u)), (lerp(-.10, -.18, u), .1, lerp(1.10, 1.12, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_every(S, T):
    """A wall of portholes, one for every scene of this film. Out of each comes an orange arm with something in it. Ziad stands in front of them, and looks at you."""
    K.world((.010, .024, .030), 1)
    K.prim("cube", "wl", K.pbr("wls", (.03, .16, .19), .8, bump=.12, bscale=20), None, loc=(0, 1.55, 2), scale=(7, .4, 4), size=2)
    K.prim("cube", "wl", K.pbr("wfl", (.03, .07, .08), .12, coat=.8), None, loc=(0, 0, -.05), scale=(7, 4, .05), size=2)
    cp = K.pbr("hcp", (1, .50, .16), .25, 1.)
    I = stuff()
    HO = ((-1.75, 2.20), (-.62, 2.42), (.62, 2.42), (1.75, 2.20), (-1.95, 1.08), (-.98, 1.35), (.98, 1.35), (1.95, 1.08))
    NM = ("king", "hat", "trophy", "cap", "flask", "watch", "mask", "torch")
    CL = ((.90, .42, .06), (.04, .45, .42), (.72, .12, .03), (.30, .50, .06))
    L = []
    for i, ((x, z_), n) in enumerate(zip(HO, NM)):
        c = CL[(i + i // 4) % 4]
        K.prim("cylinder", "ph", K.pbr("php%d" % ((i + i // 4) % 4), tuple(.5 * q for q in c), .3, emit=c, es=.9), None, loc=(x, 1.14, z_), rot=(PI / 2, 0, 0), radius=.34, depth=.03, vertices=60)
        K.prim("torus", "ph", cp, None, loc=(x, 1.12, z_), rot=(PI / 2, 0, 0), major_radius=.36, minor_radius=.045, major_segments=60)
        for j in range(8):
            a = PI / 4 * j
            K.prim("uv_sphere", "ph", cp, None, loc=(x + .36 * math.cos(a), 1.06, z_ + .36 * math.sin(a)), radius=.020, segments=12, ring_count=8)
        L.append((Q.loose(None, r=.060, length=1.0, name="l%d" % i), I[n], x, z_, i))
    for n in ("stick", "glasses"):
        I[n].location = (0, 0, -9)
    z = A.ziad((-.02, -.15, 0), .0)
    K.light("AREA", (-2.4, -3.4, 3.2), 190, (1, .82, .56), 1.6, (0, .6, 1.4))
    K.light("AREA", (2.8, -2.4, 2.0), 90, (.25, .85, .85), 1.4, (0, .6, 1.4))
    d = T.we(8) + .2 - T.w(8) + .3

    def anim(t, lt, u):
        for A_, o, x, z_, i in L:
            k = ease(seg(lt, .15 + .17 * i, .60 + .17 * i))
            tip = Vector((x + .10 * math.sin(lt * 3 + i), lerp(1.6, .55, k), z_ + .16 * k + .05 * math.sin(lt * 4 + i * 2)))
            A_.set(*Q.reach((x, 1.75, z_ - .1), (0, -1, 0), tip, via=(x + .16 * math.sin(lt * 2 + i), .85, z_ + .30 * k), hook=.35))
            o.location, o.rotation_euler = tip + Vector((0, -.08, .04)), (0, .25 * math.sin(lt * 4 + i), .2 * math.sin(lt * 2 + i))
            o.scale = (1.15,) * 3 if i not in (5,) else (1.7,) * 3
        e = ease(seg(lt, d * .55, d * .72))
        hands(z, HANG, ((lerp(.38, .16, e), lerp(-.40, -.58, e), lerp(1.36, 1.30, e), lerp(.1, .0, e), lerp(.7, 1.35, e)), (-.44, -.40, lerp(1.36, 1.0, e), .1, .7)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.8, lids=.08, jaw=T.amp(t, "Z"), yaw=lerp(.35 * math.sin(lt * 1.6), .0, e), pitch=lerp(-.06, .02, e), blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(1.3, .0, ease(u)), lerp(-4.4, -3.6, ease(u)), lerp(1.3, 1.5, u)), (0, .5, lerp(1.46, 1.50, u)), 24, roll=lerp(.06, -.02, u))
        return {}
    return anim


def s_wave(S, T):
    """He waves with everything he has. Then he turns, folds himself into an arrow, and the gold closes over him."""
    mv, h = dawn(1.05, 9)
    O = Q.Octo(1.15, SKIN, DOT, .6, name="oc")
    b = A.burghi(hat=True, cuffs=False)
    z = A.ziad((-1.75, -.35, 0), 2.5)
    d = T.w(9) - .3 - T.we(8) - .2
    a = d * .50
    BB = W.Dots(50, (1, .92, .70), .8, "tb")
    R = np.random.RandomState(3).rand(50, 4)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, a, a + .3))
        v = max(0, lt - a - .15)
        p = Vector((.35, .9, .30 + .25 * seg(lt, 0, a))).lerp(Vector((1.1, 13.0, 3.2)), min(1, .55 * v + .35 * v * v) if v else 0)
        O.R.location = p
        O.R.rotation_euler = (-1.15 * k, .25 * k, -.15 * (1 - k))
        if k < .5:
            O.pose(t, look=(0, 0), lid=.15, low=.5, tilt=.15, arms={i: dict(first=.75, up=.75, curl=.15 + .2 * math.sin(lt * 7 + i * .8), side=.35 * math.sin(lt * 7 + i * .8), floor=False, len=.85) for i in range(8)})
        else:
            O.pose(t, look=(0, .5), lid=.2, tilt=0, arms=trail(lt * 2, .10 + .16 * max(0, math.sin(lt * 9))))
        put(b, -.85, -.65, .03 * abs(math.sin(lt * 7)), PI - .55)
        C.act(t, 0, look=(0, .2), brow=.5, yaw=.1 * math.sin(lt * 3), arms=(.6, 2.6 + .35 * math.sin(lt * 9)), blink=9)
        hands(z, HANG, ((.42, -.30, 1.66, -1.2 + .3 * math.sin(lt * 7), .5), HANG[1]), ease(seg(lt, .2, .6)))
        K.face(z, brows=.4, yaw=0)
        S3.wear(z)
        q = np.clip(v * 1.2 - R[:, 3] * .8, 0, 9)
        BB.set(np.stack([.4 + (R[:, 0] - .5) * .8, .9 + q * 3 * R[:, 1], .5 + q * .8 + R[:, 2] * .5], 1), .03 * R[:, 2] * np.exp(-q) * (q > 0) + .0003)
        cam((lerp(.9, .1, ease(u)), lerp(-4.3, -4.7, u), lerp(.8, 1.35, u)), (lerp(-.10, .0, u), .6, lerp(1.15, 1.45, u)), 25, roll=lerp(.04, -.02, u))
        return {}
    return anim


def playa(k=1., sky=((.0, (1, .50, .16)), (.16, (1, .62, .26)), (.34, (.62, .50, .36)), (.7, (.08, .28, .36)), (.98, (.02, .12, .22))), seed=2):
    """Death Valley: a dry lake as flat as a table, cracked into tiles; dark mountains; a low sun."""
    K.world((.26, .15, .07), 1)
    gradient((0, 34, -2.0), (60, 26), list(sky), 1.1)
    m = bpy.data.materials.new("pla")
    m.use_nodes = True
    nt = m.node_tree
    A_, L = nt.nodes.new, nt.links.new
    I = nt.nodes["Principled BSDF"].inputs
    I["Roughness"].default_value = .95
    tc, v1, v2, mr, mx, no, bp = (A_(q) for q in ("ShaderNodeTexCoord", "ShaderNodeTexVoronoi", "ShaderNodeTexVoronoi", "ShaderNodeMapRange", "ShaderNodeMix", "ShaderNodeTexNoise", "ShaderNodeBump"))
    v1.feature = "DISTANCE_TO_EDGE"
    v1.inputs["Scale"].default_value = 5.5
    no.inputs["Scale"].default_value = .8
    for q in (v1, no):
        L(tc.outputs["Object"], q.inputs["Vector"])
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = .0, .055
    L(v1.outputs["Distance"], mr.inputs[0])
    mx.data_type = "RGBA"
    mx.inputs[6].default_value, mx.inputs[7].default_value = (.24, .12, .055, 1), (.74, .47, .25, 1)
    L(mr.outputs[0], mx.inputs[0])
    L(mx.outputs[2], I["Base Color"])
    bp.inputs["Distance"].default_value = .02
    L(mr.outputs[0], bp.inputs["Height"])
    L(bp.outputs[0], I["Normal"])
    nt.nodes.remove(v2)
    K.mesh("pl", [(-60, -12, 0), (60, -12, 0), (60, 34, 0), (-60, 34, 0)], [(0, 1, 2, 3)], m, None, smooth=False)
    q = random.Random(seed)
    for j, (y, H_, c) in enumerate(((31, 5.2, (.30, .15, .10)), (27, 3.4, (.20, .09, .06)))):
        n = 150
        zz = [max(.1, H_ * (.35 + .65 * abs(K.fbm(i * .055 + j * 9, seed, 0, 5) * 1.6 + .25))) for i in range(n)]
        xs = np.linspace(-42, 42, n)
        K.mesh("mt", [(x, y, -.1) for x in xs] + [(x, y + 2, z_) for x, z_ in zip(xs, zz)], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], K.pbr("mtn%d" % j, c, .95), None, smooth=False)
    K.prim("cylinder", "sun", K.pbr("sunp", (1, .85, .5), .5, emit=(1, .78, .36), es=4), None, loc=(7.5, 32.5, 6.6), rot=(PI / 2, 0, 0), radius=1.5, depth=.05, vertices=90)
    K.light("SUN", (0, 0, 9), 2.4 * k, (1, .70, .40), .03, None).rotation_euler = (-1.0, .45, 0)
    K.light("AREA", (-2.8, -4.0, 3.0), 210 * k, (1, .84, .62), 1.8, (0, 0, .8))
    K.light("AREA", (3.0, -2.6, 2.2), 60 * k, (.45, .85, .95), 1.5, (0, 0, .8))


def dolomite(s=.34, seed=3, name="dl"):
    """A dark grey stone with sharp shoulders."""
    o = K.prim("ico_sphere", name, K.pbr("dlm", (.11, .09, .085), .8, bump=.9, bscale=8, col2=(.24, .18, .14), cscale=3.), None, subdivisions=5, radius=1)
    for v in o.data.vertices:
        c = v.co
        f = 1 + .34 * K.fbm(c.x * 1.2 + seed * 3, c.y * 1.2, c.z * 1.2, 4)
        v.co = Vector((max(-.85, min(.9, c.x * f)) * 1.15, max(-.8, c.y * f), max(-.55, min(.72, c.z * f)) * .95))
    o.scale = (s,) * 3
    return o


def groove(P, w=.17):
    """The track behind a stone: pressed smooth, with a small bank on both sides. P: points (x, y)."""
    P = np.asarray(P, float)
    d = np.gradient(P, axis=0)
    d = d / (np.linalg.norm(d, axis=1)[:, None] + 1e-9)
    N_ = np.stack([-d[:, 1], d[:, 0]], 1)
    n, V_ = len(P), []
    PR = ((-1.35, .003), (-1.05, .030), (-.85, .006), (0, .004), (.85, .006), (1.05, .030), (1.35, .003))
    for p, q in zip(P, N_):
        V_ += [(p[0] + q[0] * w * a, p[1] + q[1] * w * a, z_) for a, z_ in PR]
    m = len(PR)
    return K.mesh("gv", V_, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], K.pbr("gvm", (.46, .26, .13), .9, bump=.2, bscale=20), None)


def s_stone(S, T):
    """A dry lake, no water for miles. Two divers stand in it and drip. A stone goes past them, slowly, all by itself, and leaves a long straight track."""
    playa(1., seed=2)
    b = A.burghi(hat=True, cuffs=False)
    z = A.ziad((-1.55, .45, 0), .40)
    ST = dolomite(.36)
    d = T.w(10) - T.w(9)
    X0, X1 = 1.75, .42
    G = groove([(x, -.70 + .05 * math.sin(x * 1.3)) for x in np.linspace(9, X1 - .1, 80)])
    GM = np.zeros(len(G.data.vertices) * 3, np.float32)
    G.data.vertices.foreach_get("co", GM)
    GM = GM.reshape(-1, 3)
    DR = W.Dots(14, (.6, .9, .95), .3, "dp")

    def anim(t, lt, u):
        x = lerp(X0, X1, seg(lt, .1, d))
        ST.location, ST.rotation_euler = (x, -.70 + .05 * math.sin(x * 1.3), .16 + .003 * math.sin(lt * 40)), (0, 0, .4)
        Y = GM.copy()
        Y[:, 2] = np.where(Y[:, 0] < x, -.05, Y[:, 2])
        G.data.vertices.foreach_set("co", Y.ravel())
        G.data.update()
        put(b, -.42, .05, .0, .35)
        C.act(t, T.amp(t, "B"), look=(lerp(.9, .5, u), -.7), wide=.9, brow=-.6, yaw=lerp(.40, .10, u), nod=.14, arms=(.8 + .5 * seg(lt, .8, 1.1), .6), blink=lt - 1.7)
        hands(z, HANG, HANG, 1)
        K.face(z, brows=.4, lids=.1, jaw=0, yaw=.30, pitch=.10, blink=lt - 1.3)
        S3.wear(z)
        q = (lt * .9 + np.arange(14) / 14) % 1
        px = np.where(np.arange(14) % 2 == 0, -1.5 + .3 * np.sin(np.arange(14) * 2.4), -.42 + .25 * np.sin(np.arange(14) * 1.7))
        DR.set(np.stack([px, np.where(np.arange(14) % 2 == 0, .25, -.15), .95 - .95 * q * q], 1), .010)
        cam((lerp(1.7, .2, ease(u)), lerp(-4.0, -4.5, u), lerp(.45, 1.25, u)), (lerp(.10, -.12, u), .3, lerp(.86, .92, u)), 24, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_real(S, T):
    """Burghi has a stethoscope on it. He knocks. He waits for an eye. No, says Ziad. This is a stone. A real stone! The stone moves on by a hand's breadth."""
    playa(1., seed=5)
    b = A.burghi(hat=True, cuffs=False)
    z = A.ziad((.92, .25, 0), -.35)
    ST = dolomite(.50, 5)
    groove([(x, -.45) for x in np.linspace(-9, -.55, 60)], .24)
    G2 = groove([(x, -.45) for x in np.linspace(-.75, .2, 30)], .24)
    tb = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    TU = K.tube("sth", [(0, 0, 0), (.1, 0, -.1), (.2, 0, -.1), (.3, 0, 0)], .012, tb)
    BE = K.prim("cylinder", "sth", K.pbr("irx", (.72, .74, .70), .18, 1.), None, radius=.045, depth=.02, vertices=36)
    nw = len(T.lines[10]["words"])
    a = T.w(10, nw - 1) - T.w(10) + .2

    def anim(t, lt, u):
        mv = .22 * ease(seg(lt, a, a + .9))
        ST.location, ST.rotation_euler = (-.10 + mv, -.45, .22), (0, 0, .2)
        k = 1 - seg(lt, a, a + .15)
        put(b, -.95 - .10 * (1 - k), -.35, .10 * math.sin(PI * seg(lt, a, a + .3)), .75, .16 * k)
        C.act(t, 0, look=(.6, -.6 + .5 * (1 - k)), wide=lerp(1, .3, k), brow=lerp(-1, .2, k), yaw=.10, nod=.12, tilt=.10, arms=(1.0, 1.5 * (1 - k) + .5), blink=lt - .7)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        e = H @ Vector((.36, -.10, -.02))
        c = Vector((-.62 + mv * .2, -.72, .30))
        BE.location, BE.rotation_euler = c, (0, PI / 2, .5)
        sp = TU.data.splines[0]
        for i, q in enumerate((e, e.lerp(c, .35) + Vector((.02, -.12, -.12)), e.lerp(c, .7) + Vector((0, -.12, -.12)), c)):
            sp.bezier_points[i].co = q
        G2.location.x = -.35 + mv
        hands(z, HANG, ((.32, -.40, 1.16, .1, .8), (-.36, -.46, lerp(1.0, 1.14, u), .2, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=.10, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.12, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.3, .4, ease(u)), lerp(-3.4, -3.8, u), lerp(1.5, 1.0, u)), (lerp(-.05, .02, u), .1, lerp(.86, .90, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_valley(S, T):
    """Follow us. The camera goes up: the whole valley is full of tracks, long, bent, crossing; at the end of every one a stone. Behind Ziad's back they all move."""
    playa(1., seed=8)
    b = A.burghi(hat=True, cuffs=False)
    z = A.ziad((-.62, -.55, 0), .0)
    q = random.Random(4)
    S_ = []
    for i in range(9):
        x, y = (-4.2 + 1.25 * i + q.uniform(-.3, .3), 1.6 + 1.5 * (i % 3) + q.uniform(0, .5))
        s = q.uniform(.30, .52)
        a0, c1 = q.uniform(-.25, .25) + (.1 if i % 2 else -.05), q.uniform(-.06, .06)
        P = [(x - .1, y)]
        a = a0
        for j in range(70):                                                                  # backwards along its own track
            a += c1 * .35 + (.9 if j == 25 and i % 3 == 0 else 0)
            P.append((P[-1][0] + .22 * math.sin(a) * 1.0 + (.10 if i % 2 else -.10), P[-1][1] + .22 * math.cos(a)))
        P = P[::-1]
        groove(P, s * .46)
        d_ = np.array(P[-1]) - np.array(P[-4])
        d_ = d_ / np.linalg.norm(d_)
        o = dolomite(s, i + 2, "d%d" % i)
        g = groove([(P[-1][0] + d_[0] * v, P[-1][1] + d_[1] * v) for v in np.linspace(-.9, .02, 20)], s * .46)
        S_.append((o, g, P[-1], d_, s, i))
    d = max(3.2, (T.dur - T.w(11) + .3) if hasattr(T, "dur") else 5.)

    def anim(t, lt, u):
        for o, g, p, v, s, i in S_:
            m_ = (.75 * ease(seg(lt, .8 + .12 * i, d - .2)))
            o.location, o.rotation_euler = (p[0] + v[0] * m_, p[1] + v[1] * m_, s * .44), (0, 0, i * .8)
            g.location = (v[0] * m_, v[1] * m_, .0006 * (i + 1))
        k = ease(seg(lt, .2, .6))
        e = ease(seg(lt, d * .35, d * .5))
        hands(z, HANG, ((lerp(.16, .50, e), lerp(-.58, -.34, e), 1.28, .05, lerp(1.35, .6, e)), HANG[1]), k)
        K.face(z, brows=.8, lids=.08, jaw=T.amp(t, "Z"), yaw=0, pitch=.02, blink=lt - 1.8)
        S3.wear(z)
        put(b, .48, -.45, .0, lerp(-.1, .25, e))
        C.act(t, 0, look=(.8 * e, .1), wide=.3 + .7 * e, brow=lerp(.4, -1, e), yaw=lerp(-.3, .9, e), arms=(.8 + .5 * e, .8 + .5 * e), blink=lt - 1.2, shake=.6 * e)
        cam((lerp(.5, -.1, ease(u)), lerp(-3.9, -5.0, ease(u)), lerp(1.2, 2.9, ease(u))), (0, lerp(.0, 1.2, ease(u)), lerp(1.12, .90, ease(u))), 24, roll=lerp(-.04, .02, u))
        return {}
    return anim
