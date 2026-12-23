"""FILM 8, scene 13: does he dream? Midnight in a hollow of the sea floor; a sleeper with a film on his skin, a clock of starfish, a piano of colours, and a guard more handsome than in life.

Lines: 0 B Ziad! he changes his colours, and nobody is here! | 1 Z hush. he is asleep | 2 B asleep?! | 3 Z about once an hour, for one minute, this happens | 4 Z his colours appear, as if he were awake | 5 B he is dreaming! a complete film, on his skin! | 6 Z perhaps. and perhaps he practises his colours. we do not know yet | 7 B I know the story! here he eats a crab... | 8 B and here he flees... from a handsome guard! | 9 Z a handsome guard? where? | 10 B do not wake him. this is the best part
The arm of Inky: takes the cinema glasses.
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
    from f807_otto import splash
    from f812_contact import deep, nebula
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "OIST 2023"), (4, 4, "Pophale et al. 2023, Nature"), (6, 6, "OIST 2023")]
PALE = (.60, .40, .20)
FILM = ((.90, .20, .005), (.01, .13, .10), (.90, .42, .02), (.26, .015, .004), (.02, .26, .06))


def put(b, x, y, z=0., yaw=0., roll=0.):
    place(b, x, y, z, yaw)
    b.rotation_euler.y = roll


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_look)), dict(t0=w(1) - .3, f=live(s_hush)), dict(t0=w(2) - .3, f=live(s_asleep)), dict(t0=w(3) - .3, f=live(s_hour)), dict(t0=w(4) - .3, f=live(s_twins)), dict(t0=w(5) - .3, f=live(s_cinema)),
            dict(t0=w(6) - .3, f=live(s_piano)), dict(t0=w(7) - .3, f=live(s_crab)), dict(t0=w(8) - .3, f=live(s_guard)), dict(t0=w(9) - .3, f=live(s_handsome)), dict(t0=w(10) - .3, f=live(s_best))]


def dreamskin(name, cols=FILM, base=PALE, scale=(1.6, 1.6, 2.6), glow=.55):
    """A pale skin over which pictures run. set(t, k, zoom): k = 0 asleep and pale, 1 = the film runs."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    A_, L = nt.nodes.new, nt.links.new
    I = nt.nodes["Principled BSDF"].inputs
    I["Roughness"].default_value, I["Coat Weight"].default_value, I["Coat Roughness"].default_value = .36, .5, .15
    I["Subsurface Weight"].default_value, I["Subsurface Radius"].default_value = .2, (.12, .07, .05)
    at, mp, no, rp, mx, vo, vr, m2 = (A_(q) for q in ("ShaderNodeAttribute", "ShaderNodeMapping", "ShaderNodeTexNoise", "ShaderNodeValToRGB", "ShaderNodeMix", "ShaderNodeTexVoronoi", "ShaderNodeMapRange", "ShaderNodeMix"))
    at.attribute_name = "rest"
    mp.inputs["Scale"].default_value = scale
    no.inputs["Scale"].default_value, no.inputs["Detail"].default_value, no.inputs["Distortion"].default_value = 1.3, 2., 1.2
    vo.inputs["Scale"].default_value = 24
    L(at.outputs["Vector"], mp.inputs[0])
    L(mp.outputs[0], no.inputs["Vector"])
    L(at.outputs["Vector"], vo.inputs["Vector"])
    e = rp.color_ramp
    e.interpolation = "EASE"
    e.elements[0].position, e.elements[1].position = .30, .70
    e.elements[0].color, e.elements[1].color = (*cols[0], 1), (*cols[-1], 1)
    for i, c in enumerate(cols[1:-1]):
        e.elements.new(.30 + .40 * (i + 1) / (len(cols) - 1)).color = (*c, 1)
    L(no.outputs[0], rp.inputs[0])
    vr.inputs["From Min"].default_value, vr.inputs["From Max"].default_value, vr.inputs["To Min"].default_value, vr.inputs["To Max"].default_value = .15, .42, .55, 0
    L(vo.outputs["Distance"], vr.inputs[0])
    m2.data_type = mx.data_type = "RGBA"
    m2.inputs[6].default_value, m2.inputs[7].default_value = (*base, 1), (base[0] * .55, base[1] * .42, base[2] * .34, 1)
    L(vr.outputs[0], m2.inputs[0])
    L(m2.outputs[2], mx.inputs[6])
    L(rp.outputs[0], mx.inputs[7])
    L(mx.outputs[2], I["Base Color"])
    L(mx.outputs[2], I["Emission Color"])

    def put_(t, k, v=1.):
        mp.inputs["Location"].default_value = (.35 * t * v, .22 * math.sin(t * .6), -.55 * t * v)
        mx.inputs[0].default_value = k
        I["Emission Strength"].default_value = .02 + .30 * glow * k * (.8 + .2 * math.sin(t * 3))
    return m, put_


def sleeper(s=1.15, loc=(0, 0, 0), rot=0., name="dm", **k):
    """An octopus who sleeps on his own arms. Returns (O, nap(t, k, **kw))."""
    O = Q.Octo(s, PALE, (.5, .3, .2), .4, (1, .88, .66), name)
    m, f = dreamskin(name + "x", **k)
    for a in O.arms:
        a.o.data.materials[0] = m
    O.body.data.materials[0] = m
    for e, p, up, lo, q in O.E:
        for o in (up, lo):
            if getattr(o, "data", None) is not None and o.data.materials:
                o.data.materials[0] = m
    O.R.location, O.R.rotation_euler.z = loc, rot

    def nap(t, kk, v=1., **kw):
        f(t, kk, v)
        q = .10 * math.sin(t * 1.3)
        d = dict(look=(0, -.3), lid=1.15, low=.75, tilt=.62, squash=.16, breath=q, side=.03 * math.sin(t * .7), spread=.72, wave=.35)
        d.update(kw)
        O.pose(t, **d)
    return O, nap


def den(k=1., seed=11., amb=True, tgt=(0, 0, .7)):
    """A quiet hollow at night: stones, sea grass, sleeping fish, the clouds of light outside."""
    mv = deep(.55 * k, seed, tgt=tgt, n=80)
    q = random.Random(int(seed))
    st = K.pbr("rkd", (.10, .16, .20), .85, bump=.9, bscale=7, col2=(.30, .24, .14), cscale=2.6)
    for i in range(13):
        x = -3.6 + .6 * i
        if abs(x) < .3:
            continue
        o = K.prim("ico_sphere", "rk", st, None, loc=(x, 2.3 + .5 * math.cos(i * 2.), .10), scale=(q.uniform(.45, .75), .5, q.uniform(.4, .95)), subdivisions=5, radius=1)
        for v in o.data.vertices:
            v.co *= 1 + .22 * K.fbm(v.co.x * 1.4 + i, v.co.y * 1.4, v.co.z * 1.4, 4)
    for i in range(7):
        A.coral(("fan", "tubes", "branch", "plume")[i % 4], (-3.0 + i * 1.0, 1.75 + .3 * (i % 2), -.02), .75 + .2 * (i % 3), A.CORALS[(i * 2 + int(seed)) % 7], i)
    return mv


def dreamlight(loc=(0, -.9, .9), k=1.):
    """The light of the film: it changes its colour with the picture. Returns set(t, k)."""
    l = K.light("POINT", loc, 1, (1, 1, 1), .4)
    d = l.data if hasattr(l, "data") else l

    def f(t, kk):
        a, i = (t * .55) % len(FILM), int(t * .55) % len(FILM)
        c = lerp3(FILM[i], FILM[(i + 1) % len(FILM)], ease(a - int(a)))
        n = max(c)
        d.color = tuple(.25 + .75 * x / n for x in c)
        d.energy = 9 * k * kk * (.85 + .15 * math.sin(t * 9)) + .01
    return f


def lerp3(a, b, k):
    return tuple(lerp(x, y, k) for x, y in zip(a, b))


def s_look(S, T):
    """Midnight on the sea floor. Somebody sleeps in a hollow, and he turns from cream to red, to gold, to green. Burghi pulls Ziad by the sleeve."""
    mv = den(1.1)
    O, nap = sleeper(1.15, (.75, .35, 0), -.25)
    dl = dreamlight((.55, -.8, .95))
    b = A.burghi(hat=False)
    z = A.ziad((-1.60, .35, 0), .45)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .2, 1.0))
        nap(t, k)
        dl(t, k)
        put(b, -.62, -.05, .05 * abs(math.sin(lt * 8)), .25 * math.sin(lt * 2.4))
        C.act(t, T.amp(t, "B"), look=(.9 * math.sin(lt * 2.4), .1), wide=.9, brow=-.3, yaw=.5 * math.sin(lt * 2.4), arms=(1.3 + .2 * math.sin(lt * 11), .8), blink=lt - 1.7)
        hands(z, HANG, ((.36, -.40, 1.12, .1, .8), HANG[1]), ease(seg(lt, 1.0, 1.4)))
        K.face(z, brows=.5, lids=.1, jaw=0, yaw=.35, pitch=.08, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.4, .4, ease(u)), lerp(-3.7, -4.0, u), lerp(1.7, 1.15, u)), (lerp(.0, -.10, u), .2, lerp(.92, .98, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hush(S, T):
    """A finger on the lips. Ziad tiptoes round the sleeper with a small lantern. He is asleep."""
    mv = den(1., 12.)
    O, nap = sleeper(1.05, (-.55, .55, 0), .20)
    dl = dreamlight((-.4, -.5, .9), .7)
    z = A.ziad((.85, -.1, 0), -.25)
    LN = K.empty("lan", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("ln", [(0, 0), (.055, 0), (.06, .02), (.045, .03)], go, LN, n=40)
    K.prim("uv_sphere", "ln", K.pbr("lng", (1, .74, .30), .1, emit=(1, .60, .16), es=5.), LN, loc=(0, 0, .085), scale=(.045, .045, .060), segments=24, ring_count=16)
    V.lathe("ln", [(.045, .14), (.055, .15), (0, .19)], go, LN, n=40)
    K.prim("torus", "ln", go, LN, loc=(0, 0, .215), rot=(PI / 2, 0, 0), major_radius=.030, minor_radius=.005)
    LI = K.light("POINT", (0, -.05, .09), 14, (1, .66, .30), .06, None, LN)

    def anim(t, lt, u):
        mv(t)
        nap(t, .35 + .3 * math.sin(lt * 1.5))
        dl(t, .5)
        z.location.x = lerp(1.05, .80, ease(u))
        hands(z, HANG, ((.34, -.38, 1.24, .1, .6), (-.055, -.36, 1.50, -1.25, 1.1)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.7, lids=.10, jaw=.08 * (lt < .8) + T.amp(t, "Z") * .7 * (lt > .8), yaw=-.10, pitch=.02, blink=lt - 1.2)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = (z.matrix_world @ z.pose.bones["IK-MSTR-Wrist.L"].matrix).translation
        LN.location, LN.rotation_euler = h + Vector((.03, -.07, -.27)), (.10 * math.sin(lt * 3), .12 * math.sin(lt * 2.6), 0)
        cam((lerp(1.3, .2, ease(u)), lerp(-2.9, -3.2, u), lerp(1.1, 1.35, u)), (lerp(.25, .15, u), .1, lerp(1.12, 1.14, u)), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_asleep(S, T):
    """Asleep?! Burghi comes down to him, upside down, nose to eyelid. A bubble grows out of the sleeper with every breath, and bursts on Burghi's face."""
    mv = den(.9, 13.)
    O, nap = sleeper(1.7, (.55, .75, 0), -.25)
    dl = dreamlight((.3, -.6, 1.1), .9)
    b = A.burghi(hat=False, cuffs=False)
    BB = K.prim("uv_sphere", "bb", K.pbr("bbg", (.75, 1, .95), .02, coat=1., alpha=.16), None, radius=1, segments=50, ring_count=30)
    X = splash(20, "pb", (.8, 1, .95), .018, 4)
    d = T.w(3) - T.w(2)
    a = max(.9, d * .62)

    def anim(t, lt, u):
        mv(t)
        nap(t, .25 + .2 * math.sin(lt * 2))
        dl(t, .4)
        w = math.sin(PI * seg(lt, a, a + .35))
        put(b, -.60 - .10 * w, -.15, .42 - .12 * seg(lt, 0, .5) + .10 * w, .55, .16 + .10 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.8, lerp(-.2, .1, u)), wide=lerp(.5, 1, seg(lt, a, a + .1)), brow=-.4, yaw=.25, tilt=.12, arms=(.9, .9), blink=lt - a)
        r = .06 + .20 * ease(seg(lt, .1, a))
        c = (.10 - .10 * r, -.50, .66 + .06 * math.sin(lt * 3))
        BB.location, BB.scale = c, (r if lt < a else .0001,) * 3
        X(c, lt - a, (-.3, -.2, .5), 1.0)
        cam((lerp(-1.0, .3, ease(u)), lerp(-3.1, -3.4, u), lerp(.6, 1.0, u)), (lerp(.0, .05, u), .2, lerp(.86, .92, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hour(S, T):
    """A clock of starfish on the sand, the size of a dance floor; a sea urchin's spine is the hand. It goes round, and every time it passes the top the sleeper lights up."""
    mv = den(.8, 14.)
    O, nap = sleeper(.92, (0, .55, .02), 0)
    dl = dreamlight((0, -.5, .9), 1.)
    N_ = []
    for i in range(12):
        a = PI / 2 - 2 * PI * i / 12
        c = ((1, .45, .05), (.92, .14, .04), (1, .78, .20))[i % 3]
        r = .15 if i % 3 == 0 else .10
        P = [(0, 0, .02)] + [((r if k % 2 == 0 else r * .45) * math.sin(PI * k / 5), (r if k % 2 == 0 else r * .45) * math.cos(PI * k / 5), 0) for k in range(10)]
        o = K.mesh("sf", P, [(0, k + 1, (k + 1) % 10 + 1) for k in range(10)], K.pbr("sfd%d" % (i % 3), c, .6, bump=.5, bscale=30, emit=c, es=.25), None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .035
        N_.append((o, i, a))
    HD = K.empty("hd", (0, .55, .06))
    K.tube("hd", [(0, 0, 0), (0, .75, 0), (0, 1.52, 0)], .028, K.pbr("hdm", (1, .86, .50), .3, emit=(1, .70, .25), es=1.6), HD, [1.6, 1, .3])
    z = A.ziad((-2.35, .9, 0), .55)
    d = T.w(4) - T.w(3)
    K.light("AREA", (-1.6, -3.0, 4.2), 190, (1, .80, .52), 1.6, (0, .4, 0))

    def anim(t, lt, u):
        mv(t)
        h = .62 + lt / d * 2.05                                                              # how many hours have gone by
        f = h % 1
        k = max(ease(seg(f, .90, .98)), 1 - ease(seg(f, .06, .16))) if (f > .9 or f < .16) else 0
        nap(t, k, 2.)
        dl(t, k)
        HD.rotation_euler.z = -2 * PI * h
        for o, i, a in N_:
            q = math.exp(-((f * 12 - i + 6) % 12 - 6) ** 2 * 2.0)
            o.location = (1.62 * math.cos(a), .55 + 1.62 * math.sin(a), .03 + .10 * q)
            o.rotation_euler = (.0, 0, .4 * q)
            o.scale = (1 + .4 * q,) * 3
        hands(z, HANG, ((.46, -.40, 1.24, .1, .8), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.08, jaw=T.amp(t, "Z"), yaw=.35, pitch=.10, blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(1.6, -.6, ease(u)), lerp(-3.1, -3.4, u), lerp(2.7, 2.1, u)), (lerp(-.1, -.30, u), .45, lerp(.45, .60, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_twins(S, T):
    """Two of him in one picture. Below he sleeps. Above him, wide awake, he hunts, frightens, hides. The same colours run over both at the same moment."""
    mv = den(.8, 15.)
    O, nap = sleeper(1.0, (-.85, .25, 0), .15)
    O2 = Q.Octo(1.0, PALE, (.5, .3, .2), .4, (1, .88, .66), "aw")
    m = O.body.data.materials[0]
    for a in O2.arms:
        a.o.data.materials[0] = m
    O2.body.data.materials[0] = m
    O2.R.location, O2.R.rotation_euler.z = (.95, .35, 0), -.20
    cr, cm = A.crab(None, (1, .20, .05), 1.2)
    dl = dreamlight((.1, -.9, 1.0), 1.2)
    # a wavy glass between the two
    K.tube("dv", [(.05, .1, 0), (.10, .1, .7), (.0, .1, 1.4), (.08, .1, 2.3), (.02, .1, 3.2)], .012, K.pbr("dvm", (1, .85, .50), .3, emit=(1, .75, .35), es=3.), None)

    def anim(t, lt, u):
        mv(t)
        k = .85 + .15 * math.sin(lt * 2)
        nap(t, k, 1.6)
        dl(t, .8)
        j = abs(math.sin(lt * 3.2))
        O2.pose(t, look=(.5 * math.sin(lt * 4), -.3), lid=0, wide=.5, tilt=.15, height=.05 + .12 * j, side=.10 * math.sin(lt * 3.2), blink=lt - 1.9,
                arms={1: dict(first=.7, up=.7, curl=.3, floor=False, len=.8, side=.2 * math.sin(lt * 6)), 6: dict(first=.7, up=.7, curl=.3, floor=False, len=.8, side=-.2 * math.sin(lt * 6))})
        cr.location, cr.rotation_euler = (1.35 + .35 * math.sin(lt * 3.2), -.65, .06 + .05 * abs(math.sin(lt * 14))), (0, 0, .5 * math.cos(lt * 3.2))
        cm(t, 1., 2.)
        cam((lerp(-1.3, .6, ease(u)), lerp(-3.6, -3.9, u), lerp(.8, 1.3, u)), (.06, .2, lerp(.72, .78, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def glasses(par=None, s=1.):
    """Cinema glasses: one amber lens, one green."""
    E = K.empty("gls", (0, 0, 0), par)
    E.scale = (s,) * 3
    fr = K.pbr("glf", (.95, .30, .03), .4, coat=.6)
    for q, c in ((-1, (1, .50, .05)), (1, (.05, .75, .35))):
        K.prim("torus", "gl", fr, E, loc=(q * .105, 0, 0), rot=(PI / 2, 0, 0), scale=(1.12, .9, 1), major_radius=.088, minor_radius=.014, major_segments=44)
        K.prim("uv_sphere", "gl", K.pbr("gll%d" % q, c, .05, coat=1., alpha=.42), E, loc=(q * .105, 0, 0), scale=(.095, .010, .078), segments=36, ring_count=18)
        K.tube("gl", [(q * .20, .0, .02), (q * .27, .10, .03), (q * .28, .26, .0)], .010, fr, E)
    K.tube("gl", [(-.02, 0, .01), (0, -.01, .025), (.02, 0, .01)], .012, fr, E)
    return E


def onface(G, b, k=1., dz=0.):
    """The glasses on Burghi's nose."""
    H = bpy.data.objects["b_head"]
    bpy.context.view_layer.update()
    G.matrix_world = H.matrix_world @ Matrix.Translation((0, -.42, .17 + dz)) @ Matrix.Scale(1.42, 4)


def s_cinema(S, T):
    """A complete film, on his skin! From behind the front row: the sleeper fills the picture like a screen, and the first row wears cinema glasses."""
    mv = den(.6, 16.)
    O, nap = sleeper(2.1, (.25, 1.5, 0), -.05, scale=(1.1, 1.1, 1.7), glow=.9)
    dl = dreamlight((.2, -.1, 1.2), 1.7)
    b = A.burghi(hat=False)
    G = glasses()
    K.light("AREA", (-1.8, -2.8, 2.0), 40, (1, .84, .60), 1.0, (-1.0, -.6, .9))
    F = []
    for i in range(6):
        E, m = A.fish(None, ((1, .55, .05), (.05, .55, .45), (.90, .14, .05))[i % 3], ((.02, .10, .35), (1, .85, .3), (1, .90, .7))[i % 3], 1.3, i)
        E.location, E.rotation_euler.z = (.10 + .42 * i, -1.15 + .10 * (i % 2), .30), -PI / 2 + .2 * (i - 2.5) * .3
        F.append((E, m, i))

    def anim(t, lt, u):
        mv(t)
        nap(t, 1, 2.2)
        dl(t, 1)
        for E, m, i in F:
            E.location.z = .30 + .03 * math.sin(lt * 3 + i) + .10 * max(0, math.sin(lt * 5 + i * 2)) * seg(lt, .8, 1.2)
            m(t, .8)
        put(b, -1.0, -.75, .06 * abs(math.sin(lt * 7)), .45)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.6, brow=.6, yaw=lerp(-.35, .25, ease(seg(lt, .7, 1.2))), nod=-.06, arms=(1.8 + .3 * math.sin(lt * 10), 1.7), blink=9)
        onface(G, b)
        cam((lerp(.9, -.3, ease(u)), lerp(-3.8, -4.2, u), lerp(.8, 1.35, u)), (lerp(.0, -.05, u), .2, lerp(.98, 1.0, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_piano(S, T):
    """Maybe he dreams. Or maybe he practises: a piano with colours instead of notes, eight arms on it. He plays amber, green, red, and looks at his own belly, whether it is right."""
    K.world((.006, .018, .040), 1)
    nebula(seed=17., k=.8)
    K.prim("cylinder", "fl", K.pbr("mfl", (.02, .10, .16), .08, coat=1.), None, loc=(0, 0, -.03), radius=9, depth=.06, vertices=90)
    O = Q.Octo(1.15, PALE, (.5, .3, .2), .4, (1, .88, .66), "pn")
    O.R.location = (.35, .75, .32)
    bk = K.pbr("pnb", (.03, .10, .14), .15, coat=1.)
    PN = K.empty("pno", (.35, -.10, 0))
    K.prim("cube", "pn", bk, PN, loc=(0, .05, .42), scale=(1.05, .20, .05), size=2, bevel=.02)
    for q in (-1, 1):
        K.prim("cube", "pn", bk, PN, loc=(q * .98, .05, .20), scale=(.05, .18, .20), size=2, bevel=.02)
    KC = (FILM[0], (.05, .62, .30), FILM[2], (.75, .07, .02), (.03, .42, .44), (.95, .66, .06))
    KY = []
    for i in range(12):
        c = KC[i % 6]
        KY.append(K.prim("cube", "ky", K.pbr("kym%d" % (i % 6), c, .3, coat=.8, emit=c, es=.35), PN, loc=(-.88 + .16 * i, -.06, .50), scale=(.072, .16, .035), size=2, bevel=.012))
    z = A.ziad((-1.50, .15, 0), .40)
    N_ = [(W.Dots(8, KC[i], 4., "nt%d" % i), i) for i in range(6)]
    K.light("SPOT", (1.4, -2.4, 4.4), 380, (1, .84, .56), .2, (.35, .4, .5), angle=38, blend=.5)
    K.light("AREA", (-2.6, -3.4, 2.8), 110, (1, .82, .58), 1.4, (-.4, 0, .9))
    K.light("AREA", (2.6, 2.0, 3.0), 110, (.2, .8, .9), 1.4, (0, .4, .8))

    def anim(t, lt, u):
        b = lt * 3.2
        n = int(b)
        c0, c1 = KC[(n * 5) % 6], KC[(n * 5 + 5) % 6]
        c = lerp3(c0, c1, ease(seg(b - n, .75, 1)))
        O.skin(col=c, dots=tuple(x * .45 for x in c), glow=.12)
        ar = {}
        hit = [(n * 5) % 6 + 6 * ((n * 7) % 2), (n * 3 + 2) % 12]
        for j, i in enumerate((2, 5, 1, 6)):
            k = (hit[0] if j % 2 == 0 else hit[1])
            k = (k + j * 2) % 12
            x = -.88 + .16 * k
            dn = abs(math.sin(PI * (b + j * .25)))
            wp = Vector((.35 + x, -.16, .62 + .16 * dn))
            M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
            ar[i] = dict(to=tuple(M @ wp), via=tuple(M @ (wp + Vector(((x + .1) * .25, .25, .42)))), hook=0)
        for i, o in enumerate(KY):
            o.location.z = .50 - .03 * max((max(0, 1 - 6 * abs(b - n - .12)) if i == h else 0) for h in hit)
        O.pose(t, look=(.3 * math.sin(b * .5), -.7), lid=.35, low=.25, tilt=.18, side=.06 * math.sin(b * PI / 2), blink=lt - 1.6, arms=ar)
        for d, i in N_:
            q = (lt * .45 + np.arange(8) / 8 + i * .07) % 1
            d.set(np.stack([.35 + (i - 2.5) * .35 + .22 * np.sin(q * 7 + i), .0 + 0 * q, .8 + 1.9 * q], 1), .030 * np.sin(PI * q))
        hands(z, HANG, ((.34, -.42, 1.24, .1, .8), (-.34, -.42, 1.24, .1, .8)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=.05, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.8, -4.1, u), lerp(1.8, 1.25, u)), (lerp(-.15, -.05, u), .2, lerp(1.0, 1.06, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def dreamstage(seed=20., cols=((.10, .02, .05), (.30, .06, .03), (.75, .28, .04), (1, .72, .24)), sand=(.95, .52, .14)):
    """The inside of the dream: everything too bright, the ground like honey, clouds in cream."""
    K.world((.12, .03, .02), 1)
    nebula((0, 7, 2.5), (14, 8), seed, cols, 1.1)
    K.terrain("dsd", K.pbr("dsn", sand, .35, coat=.6, bump=.2, bscale=6), (24, 18), 120, lambda x, y: .14 * math.sin(x * 1.3) * math.cos(y * 1.1) * min(1, max(0, (abs(y) - .3))))
    cl = K.pbr("dcl", (1, .84, .54), .9, sss=.5, emit=(1, .70, .34), es=.18)
    q = random.Random(int(seed))
    C_ = []
    for i in range(6):
        E = K.empty("cl", (q.uniform(-4, 4), 3.5 + q.uniform(0, 1.5), q.uniform(1.9, 3.4)))
        for j in range(5):
            K.prim("uv_sphere", "cl", cl, E, loc=((j - 2) * .26, q.uniform(-.1, .1), .12 * math.sin(j * 2.1)), radius=q.uniform(.20, .34), segments=36, ring_count=24)
        C_.append((E, E.location.x, i))
    K.light("AREA", (-2.6, -3.8, 3.4), 150, (1, .86, .62), 1.6, (0, 0, .8))
    K.light("AREA", (3.0, -1.8, 2.6), 70, (.55, 1, .75), 1.4, (0, 0, .8))
    K.light("AREA", (.4, 2.6, 3.6), 170, (1, .55, .18), 1.6, (0, 0, .8))

    def move(t):
        for E, x, i in C_:
            E.location.x = x + .25 * math.sin(t * .5 + i)
    return move


def s_crab(S, T):
    """The film itself, with Burghi's voice: a golden hero, a crab as big as a table on its last legs, a napkin, a jump. The crab runs with a small suitcase."""
    mv = dreamstage(21.)
    O = Q.Octo(.95, (1, .52, .06), (.72, .14, .02), .7, (1, .88, .55), "dr")
    cr, cm = A.crab(None, (.95, .10, .03), 2.6)
    SC = K.empty("sc", (0, 0, 0))
    K.prim("cube", "sc", K.pbr("scm", (.02, .26, .24), .5, bump=.3, bscale=20), SC, scale=(.17, .07, .12), size=2, bevel=.03)
    K.tube("sc", [(-.06, 0, .12), (0, 0, .18), (.06, 0, .12)], .014, K.pbr("gol", (1, .66, .22), .22, 1.), SC)
    HT = K.empty("fk", (0, 0, 0))
    d = T.w(8) - T.w(7)

    def anim(t, lt, u):
        mv(t)
        x = lerp(-.55, 1.0, seg(lt, 0, d))
        cr.location, cr.rotation_euler = (x + .35, -.35, .06 + .10 * abs(math.sin(lt * 11))), (0, .10 * math.sin(lt * 11), .25)
        cm(t, .9, 3.)
        SC.location, SC.rotation_euler = (x + 1.15, -.5, .36 + .10 * abs(math.sin(lt * 11 + .5))), (0, .3 * math.sin(lt * 11), 0)
        j = (lt * 1.25) % 1
        O.R.location = (x - 1.35 + .30 * j, .1, .85 * math.sin(PI * j))
        O.R.rotation_euler = (0, lerp(-.25, .35, j), -.45)
        up = math.sin(PI * j)
        O.pose(t, look=(.9, -.3), lid=.1, wide=.4, tilt=.05, arms={i: dict(len=.85, first=lerp(-.4, .5, up), up=.6 * up, curl=.2 + .4 * up, floor=up < .15, side=.1) for i in range(8)})
        cam((lerp(-1.0, .9, ease(u)), lerp(-3.7, -4.1, u), lerp(.7, 1.2, u)), (lerp(-.35, .30, u), .0, lerp(.80, .84, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def quiff(par, s=1.):
    """A film star's hair."""
    E = K.empty("qf", (0, -.02, .30), par)
    E.scale = (s,) * 3
    m = K.pbr("qfm", (.02, .012, .008), .22, coat=1.)
    for i in range(9):
        x = (i - 4) * .055
        K.tube("qf", [(x, .16, .02), (x * 1.05, -.02, .15), (x * 1.1 + .05, -.24, .17), (x + .14, -.30, .05 + .04 * math.sin(i))], .080, m, E, [.7, 1.2, 1.1, .3])
    return E


def s_guard(S, T):
    """...and here he flees from a guard. The guard in the film has hair like a wave, a cape, a chin, and one tooth that goes ping. He runs in slow motion."""
    mv = dreamstage(22., ((.02, .05, .10), (.03, .16, .20), (.80, .34, .05), (1, .80, .36)), (.80, .36, .10))
    b = A.burghi(hat=False)
    quiff(bpy.data.objects["b_head"], 1.1)
    n, m_ = 14, 16
    CP = K.mesh("cp", [(0, 0, 0)] * (n * m_), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m_ - 1) for i in range(n - 1)], K.pbr("cpm", (.70, .05, .02), .5, sss=.1), None)
    O = Q.Octo(.62, (1, .52, .06), (.72, .14, .02), .7, (1, .88, .55), "dr")
    PG = W.Dots(24, (1, .95, .75), 8., "pg")
    d = T.w(9) - T.w(8)
    R = np.random.RandomState(3).rand(40, 4)
    PT = W.Dots(40, (1, .30, .08), 1.2, "pt")

    def anim(t, lt, u):
        mv(t)
        g = lt * 4
        x = lerp(-.75, .05, u)
        put(b, x, -.15, .16 * abs(math.sin(g)), .42 + .1 * math.sin(lt), .10)
        C.act(t, T.amp(t, "B") * .8, look=(.2, .1), wide=0, brow=1, yaw=lerp(.3, -.45, ease(seg(lt, d * .45, d * .7))), nod=-.05, tilt=-.08, arms=(1.4 + .7 * math.sin(g), 1.4 - .7 * math.sin(g)), blink=lt - d * .8)
        z0 = b.location.z
        P = []
        for j in range(m_):
            v = j / (m_ - 1)
            for i in range(n):
                h = i / (n - 1) - .5
                P.append((x - .18 - 1.35 * v + .04 * math.sin(6 * h), -.05 + .30 * h * (1 + .6 * v) + .10 * v * math.sin(lt * 5 - v * 6), z0 + .92 - .25 * v + (.34 + .35 * v) * h + .16 * v * math.sin(lt * 4 - v * 7 + h * 2)))
        CP.data.vertices.foreach_set("co", np.array(P, np.float32).ravel())
        CP.data.update()
        j = (lt * 1.0) % 1
        O.R.location, O.R.rotation_euler = (x + 1.45 + .15 * j, .1, .45 * math.sin(PI * j)), (0, .25, -.6)
        O.pose(t, look=(-.9, .2), lid=0, wide=.6, tilt=-.1, arms={i: dict(len=.8, first=.2, up=.5 * math.sin(PI * j), curl=.3, floor=j < .1, side=.2) for i in range(8)})
        k = seg(lt, d * .62, d * .62 + .5)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_head"].matrix_world @ Vector((.10, -.44, -.08))
        s = np.linspace(-1, 1, 12)
        e = .26 * math.sin(PI * k)
        PG.set(np.concatenate([np.stack([c.x + s * e, 0 * s + c.y, c.z + 0 * s], 1), np.stack([c.x + 0 * s, 0 * s + c.y, c.z + s * e], 1)]), .020 * (1 - np.abs(np.tile(s, 2))) * math.sin(PI * k) + .0003)
        q = (R[:, 3] + lt * .16) % 1
        PT.set(np.stack([R[:, 0] * 6 - 3 - .8 * q, R[:, 1] * 2 - .9, 3 - 3 * q], 1), .018 + .012 * R[:, 2])
        cam((lerp(1.2, -.2, ease(u)), lerp(-3.4, -3.8, u), lerp(.5, 1.0, u)), (lerp(-.05, .20, u), .0, lerp(1.0, 1.02, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_handsome(S, T):
    """A handsome guard? Where? Ziad holds the lantern left, right, under a stone. Burghi folds his arms. He is standing right here."""
    mv = den(1., 18.)
    O, nap = sleeper(.85, (1.55, 1.0, 0), -.4)
    dl = dreamlight((1.3, .2, .8), .7)
    b = A.burghi(hat=False)
    G = glasses()
    z = A.ziad((-.62, .0, 0), .15)
    LI = K.light("POINT", (0, 0, 0), 16, (1, .66, .30), .06)
    LB = K.prim("uv_sphere", "ln", K.pbr("lng", (1, .74, .30), .1, emit=(1, .60, .16), es=5.), None, scale=(.050, .050, .065), segments=24, ring_count=16)
    RG = K.prim("torus", "ln", K.pbr("gol", (1, .66, .22), .22, 1.), None, rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.007)
    K.light("AREA", (.8, -3.0, 2.2), 46, (1, .84, .60), 1.0, (.4, 0, 1.))

    def anim(t, lt, u):
        mv(t)
        nap(t, .8)
        dl(t, .7)
        s = math.sin(lt * 3.4)
        hands(z, HANG, ((.44 + .10 * s, -.40, 1.42 + .05 * s, .1, .7), (-.24, -.40, 1.56, -1.0, 1.3)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.9, lids=.10, jaw=T.amp(t, "Z"), yaw=.65 * s, pitch=.04, blink=lt - 1.3)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = (z.matrix_world @ z.pose.bones["IK-MSTR-Wrist.L"].matrix).translation
        LB.location = LI.location = h + Vector((.02, -.07, -.19))
        RG.location = h + Vector((.02, -.07, -.09))
        put(b, .68, -.10, 0, -.20)
        C.act(t, 0, look=(-.7, .1), wide=0, brow=-1, yaw=-.30, tilt=-.10, arms=(1.0, 1.0 + .15 * abs(math.sin(lt * 8))), blink=lt - .8)
        onface(G, b, dz=.20)
        cam((lerp(1.1, .0, ease(u)), lerp(-3.0, -3.4, u), lerp(1.0, 1.35, u)), (lerp(.12, .10, u), .1, lerp(1.14, 1.12, u)), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_best(S, T):
    """Do not wake him. The light of the dream runs over their faces. An orange arm borrows the cinema glasses, puts them on a sleeping fish, and thinks again."""
    mv = den(.8, 19.)
    O, nap = sleeper(1.35, (.70, .75, 0), -.20, glow=.8)
    dl = dreamlight((.2, -.5, 1.0), 1.5)
    b = A.burghi(hat=False)
    G = glasses()
    z = A.ziad((-1.75, .1, 0), .45)
    L = Q.loose(None, r=.075, length=1.8)
    d = max(2.4, (T.dur - T.w(10) + .3) if hasattr(T, "dur") else 3.4)
    a = d * .45

    def anim(t, lt, u):
        mv(t)
        nap(t, 1, 1.4)
        dl(t, 1)
        put(b, -.72, -.05, 0, .30, .02 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B") * .7, look=(.6, .0), wide=.3, brow=.4, yaw=lerp(-.4, .3, ease(seg(lt, .5, 1.0))), tilt=.10, arms=(.6, 2.0), blink=lt - a - .5)
        H = bpy.data.objects["b_head"]
        bpy.context.view_layer.update()
        on = H.matrix_world @ Matrix.Translation((0, -.42, .17)) @ Matrix.Scale(1.42, 4)
        k = ease(seg(lt, a, a + 1.0))
        c = on.translation
        far = Vector((-2.4, .5, 2.6))
        if lt < a:
            G.matrix_world = on
        else:
            G.matrix_world = Matrix.Translation(c.lerp(far, k)) @ Matrix.Rotation(-.8 * k, 4, "Y") @ on.to_3x3().to_4x4()
        g = ease(seg(lt, a - .8, a - .05))
        tip = Vector((-2.6, .7, 2.9)).lerp(c + Vector((-.24, .02, .0)), g) if lt < a else c.lerp(far, k) + Vector((-.24, .02, .0))
        L.set(*Q.reach((-3.2, 1.0, 3.1), (.5, -.2, .1), tip, via=(tip.x - .35, .4, tip.z + .45), hook=.35))
        hands(z, HANG, ((.30, -.36, 1.10, .1, .8), HANG[1]), 1)
        K.face(z, brows=.5, lids=0, jaw=0, yaw=.35, pitch=.03, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.0, .3, ease(u)), lerp(-3.4, -4.3, u), lerp(1.0, 1.35, u)), (lerp(-.15, -.20, u), .2, lerp(1.05, 1.10, u)), 25, roll=lerp(-.05, .03, u))
        return {}
    return anim
