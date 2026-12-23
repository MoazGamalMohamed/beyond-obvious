"""FILM 6, scene 3: the sheriff wants names. The ghost, the thief and the pigeon go up on the wall.

Lines: 0 B sheriff, we have a ghost! | 1 Z the sheriff wants names. whom do you accuse? | 2 B first: the ghost | 3 Z ghosts don't know the language of telegrams | 4 B second: the wire thief | 5 Z a thief steals the wire, he does not write with it |
6 B third: this pigeon. look at its eyes! | 7 Z the pigeon is lost too | 8 B then only you and I are left! | 9 Z no, one more is left. nobody has looked at him   (everybody looks at everybody; the sky turns from red to green)
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f515_summer import key, tap
    from f601_key import desk, sparks
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(7, 7, "Science History Institute")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sheriff)), dict(t0=w(1) - .3, f=live(s_names)), dict(t0=w(2) - .3, f=live(s_first)), dict(t0=w(3) - .3, f=live(s_through)), dict(t0=w(4) - .3, f=live(s_thief)), dict(t0=w(5) - .3, f=live(s_knit)),
            dict(t0=w(6) - .3, f=live(s_eyes)), dict(t0=w(7) - .3, f=live(s_lost)), dict(t0=w(8) - .3, f=live(s_two)), dict(t0=w(9) - .3, f=live(s_empty)), dict(t0=T.we(9) + .45, f=live(s_all))]


def s_sheriff(S, T):
    """Two swing doors open: first the moustache comes out, then the hat, then the law."""
    A = W.night(1., W.RED, (0, 0, 1.2), seed=21.)
    W.desert(21, flat=14)
    K.prim("cube", "in", K.pbr("inn", (.10, .035, .015), .8, emit=(1, .32, .08), es=.10), None, loc=(0, 1.9, 1.5), scale=(3, .05, 1.8), size=2)
    wl, tr = K.pbr("swl", (.28, .10, .045), .8, bump=.5, bscale=7, col2=(.16, .055, .03), cscale=2), K.pbr("hst", (.62, .50, .34), .8, bump=.3, bscale=9)
    for i in range(14):
        x = -2.6 + .4 * i
        if abs(x) > .75:
            K.prim("cube", "w", wl, None, loc=(x, .75, 1.5), scale=(.192, .05, 1.5), bevel=.01, size=2)
    K.prim("cube", "w", wl, None, loc=(0, .75, 2.65), scale=(.8, .05, .38), bevel=.01, size=2)
    for x in (-.78, .78):
        K.prim("cube", "w", tr, None, loc=(x, .70, 1.15), scale=(.06, .09, 1.18), bevel=.012, size=2)
    K.prim("cube", "w", tr, None, loc=(0, .70, 2.32), scale=(.90, .10, .06), bevel=.012, size=2)
    DR = []
    for q in (-1, 1):
        D = K.empty("dr", (q * .72, .68, 0))
        for k in range(6):
            K.prim("cube", "d", tr, D, loc=(-q * .34, 0, .62 + .13 * k), rot=(.5, 0, 0), scale=(.29, .012, .062), size=2)
        for x in (.04, .66):
            K.prim("cube", "d", wl, D, loc=(-q * x, 0, .95), scale=(.04, .025, .45), bevel=.01, size=2)
        DR.append((q, D))
    L = K.light("AREA", (0, 1.6, 1.8), 90, (1, .55, .20), 1., (0, -1, 1))
    F = W.Folk("sheriff", (0, 1.4, 0), 0, 1.12)
    b = W.burghi()

    def anim(t, lt, u):
        A.move(t)
        k = ease(seg(lt, .0, .8))
        F.R.location = (.12, lerp(1.5, -.05, k), .03 * abs(math.sin(lt * 9)) * (k < 1))
        s = math.exp(-2.2 * max(0, lt - .3))
        for q, D in DR:
            D.rotation_euler.z = q * 1.5 * (ease(seg(lt, .12, .35)) * s * math.cos(max(0, lt - .4) * 6))
        F.mo.scale = (lerp(.25, 1, ease(seg(lt, .75, 1.0))), 1, 1 + .1 * math.sin(lt * 9))
        F.pose(t, look=(-.7 * ease(seg(lt, .9, 1.1)), -.1), wide=.1, brow=-.5, yaw=-.35 * ease(seg(lt, .9, 1.2)), blink=lt - 1.3)
        place(b, -.92, -.55, 0, .80)
        C.act(t, T.amp(t, "B"), look=(.7, .1), wide=.7, brow=-.7, tilt=.05 * math.sin(lt * 9), arms=(.5, 2.55), blink=lt - .7)
        cam((lerp(1.3, .1, ease(u)), lerp(-2.6, -3.6, u), lerp(.9, 1.2, u)), (lerp(.1, -.18, u), .2, lerp(1.0, 1.15, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_names(S, T):
    """The notebook is small, the pencil is small, the moustache reads along."""
    A = W.night(1., W.RED, (0, 0, 1.2), seed=22.)
    W.desert(22, flat=14)
    W.street(3, 4)
    F = W.Folk("sheriff", (-.62, .10, 0), .35, 1.12)
    z = W.ziad((.55, .15, 0), -.35)
    NB = K.empty("nb", (0, 0, 0), F.B)
    K.prim("cube", "n0", K.pbr("nbk", (.55, .05, .04), .6, coat=.3), NB, scale=(.095, .012, .125), bevel=.006, size=2)
    K.prim("cube", "n1", K.pbr("oph", (.90, .82, .62), .85, sss=.2), NB, loc=(0, .014, 0), scale=(.085, .006, .115), size=2)
    PC = K.empty("pc", (0, 0, 0), F.B)
    K.prim("cylinder", "p0", K.pbr("pcl", (1, .55, .03), .35, coat=.5), PC, loc=(0, 0, .07), radius=.012, depth=.14, vertices=6)
    K.prim("cone", "p1", K.pbr("pcw", (.80, .60, .38), .7), PC, loc=(0, 0, -.015), rot=(PI, 0, 0), radius1=.012, radius2=.001, depth=.03, vertices=12)

    def anim(t, lt, u):
        A.move(t)
        s = math.sin(lt * 13)
        F.pose(t, look=(.5, -.6) if (lt % 1.6) < 1.1 else (.8, .2), wide=.1, brow=-.3, yaw=.10, nod=.08, a=(.30 + .02 * s, -.44, .92 + .015 * s), b=(-.12, -.46, .84), blink=lt - 1.0)
        F.mo.rotation_euler = (0, .10 * math.sin(lt * 5), 0)
        NB.location, NB.rotation_euler = (-.05, -.50, .92), (-.5, .1, .3)
        PC.location, PC.rotation_euler = (.24 + .02 * s, -.50, .92 + .015 * s), (.2, -.8, 0)
        hands(z, HANG, ((.34, -.40, 1.22 + .04 * math.sin(lt * 6), -.4, .8), (-.36, -.40, 1.22, .4, .8)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.0, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.0, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.6, .7, ease(u)), lerp(-2.6, -3.1, u), lerp(1.35, 1.2, u)), (lerp(-.2, .0, u), .1, 1.18), 26, roll=lerp(-.09, .06, u))
        return {}
    return anim


def poster(par=None, w=.62, h=.84):
    """Yellowed paper with a drawn frame and three coins of reward. Things are pinned on it in relief."""
    E = K.empty("pst", (0, 0, 0), par)
    pp, ink, go = K.pbr("psp", (.80, .62, .36), .9, sss=.15, bump=.5, bscale=9, col2=(.66, .46, .24), cscale=4), K.pbr("gzi", (.05, .03, .02), .8), K.pbr("gol", (1, .66, .22), .22, 1.)
    r = random.Random(2)
    n = 40
    P = []
    for i in range(n):                                                                  # torn edge
        q = i / n * 4
        s, f = int(q), q % 1
        x, y = ((f, 0), (1, f), (1 - f, 1), (0, 1 - f))[s]
        P.append(((x - .5) * w + r.uniform(-.008, .008), 0, (y - .5) * h + r.uniform(-.008, .008)))
    o = K.mesh("p0", P, [tuple(range(n))], pp, E, smooth=False)
    o.modifiers.new("t", "SOLIDIFY").thickness = .006
    for x, z, a, c in ((0, .40, .44, .004), (0, -.22, .44, .004), (-.44, .09, .004, .31), (.44, .09, .004, .31), (0, .425, .44, .002)):
        K.prim("cube", "p1", ink, E, loc=(x * w, -.008, z * h), scale=(a * w, .002, c * h * 1.0), size=2)
    for k in (-1, 0, 1):
        K.prim("cylinder", "p2", go, E, loc=(k * .16 * w / .62, -.012, -.34 * h), rot=(PI / 2, 0, 0), radius=.050, depth=.014, vertices=40, bevel=.004)
    return E


def ghosthead(E, s=1., y=-.03):
    G = K.empty("gp", (0, y, .09), E)
    G.scale = (s,) * 3
    v, n = [(0, 0, .24)], 30
    prof = [(.24 * math.cos(a) if a < PI / 2 else 0) for a in ()]
    m = K.pbr("gsm3", (.62, .74, .95), .7, sss=.3)
    o = K.prim("uv_sphere", "g0", m, G, loc=(0, 0, .04), scale=(.155, .045, .18), segments=48, ring_count=30)
    for k in range(5):
        K.prim("uv_sphere", "g1", m, G, loc=(-.125 + .0625 * k, 0, -.13 - .03 * (k % 2)), scale=(.036, .04, .07), segments=24, ring_count=16)
    K.prim("cube", "g2", m, G, loc=(0, 0, -.05), scale=(.153, .040, .09), bevel=.03, size=2)
    e = Z5.eyes(G, .038, .055, -.045, .06)
    K.prim("uv_sphere", "g3", K.pbr("gmm", (.05, .03, .12), .5), G, loc=(0, -.048, -.03), scale=(.026, .01, .036), segments=24, ring_count=16)
    return G, e


def wall(k=1., tint=None):
    K.world((.02, .012, .03), 1)
    m = K.pbr("bwl", (.24, .10, .05), .8, bump=.6, bscale=6, col2=(.14, .06, .035), cscale=1.6)
    for i in range(14):
        K.prim("cube", "b", m, None, loc=(-2.6 + .4 * i, .12, 1.3), scale=(.193, .05, 2.2), bevel=.012, size=2)
    K.light("AREA", (-1.6, -2.4, 2.8), 85 * k, (1, .80, .58), .9, (0, 0, 1.3))
    K.light("AREA", (2.4, -1.4, 2.2), 60 * k, tint or W.RED, 1.2, (0, 0, 1.3))
    K.light("AREA", (-2.6, -1.0, .8), 26 * k, (.1, 1, .5), 1.2, (0, 0, 1.3))


def s_first(S, T):
    """BANG BANG: a nail, a poster, a portrait. The portrait is offended."""
    wall()
    P = poster()
    P.location = (.32, .045, 1.42)
    G, e = ghosthead(P)
    NL = K.prim("cylinder", "nl", K.pbr("rls", (.55, .56, .60), .25, 1.), None, loc=(.32, .02, 1.80), rot=(PI / 2, 0, 0), radius=.018, depth=.05, vertices=20)
    b = W.burghi()
    HM = K.empty("hm")
    K.prim("cylinder", "h0", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), HM, loc=(0, 0, .02), radius=.022, depth=.40, vertices=20)
    K.prim("cylinder", "h1", K.pbr("trb", (.05, .055, .07), .25, .8, coat=.6), HM, loc=(0, 0, .22), rot=(PI / 2, 0, 0), radius=.052, depth=.20, vertices=30, bevel=.012)

    def anim(t, lt, u):
        h = max(0, math.sin(lt * 9)) ** .6 * (lt < 1.2)
        bang = math.exp(-14 * ((lt - .35) % .698)) * (.35 < lt < 1.4)
        place(b, -.52, -.42, .18, 1.05)
        C.act(t, T.amp(t, "B"), look=(.7, .5), wide=.4, brow=.8, nod=-.05, arms=(.5, 1.5 + 1.0 * h), blink=lt - 1.5)
        bpy.context.view_layer.update()
        q = bpy.data.objects["b_hand.-1"].matrix_world.translation if "b_hand.-1" in bpy.data.objects else Vector((-.3, -.5, 1.4))
        q1 = bpy.data.objects["b_hand.1"].matrix_world.translation
        p = q if q.z > q1.z else q1
        HM.location, HM.rotation_euler = p + Vector((0, 0, .06)), (.2, .5 - .9 * h, .8)
        P.rotation_euler = (0, .03 * bang * math.sin(lt * 90), 0)
        P.location.z = 1.42 + .012 * bang
        Z5.look(e, lerp(0, -.9, ease(seg(lt, .7, .9))), .3, .038, lt - .5 if lt < .8 else lt - 1.7, bang + .3)
        cam((lerp(1.0, -.35, ease(u)) + .015 * bang, lerp(-1.7, -2.5, u), lerp(1.5, 1.32, u) + .015 * bang), (lerp(.3, .02, u), 0, lerp(1.45, 1.36, u)), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_through(S, T):
    """The ghost tries the lever. His hand goes through it. He tries again with a finger, then with his nose."""
    K.world((.012, .008, .035), 1)
    K.Fog(5, 16, (.03, .015, .13), .8)
    D = desk((0, 0, .80), .8, .36)
    E, KA = key(D)
    E.scale = (1.4,) * 3
    G = K.empty("gh", (0, .62, .70))
    n, m = 90, 40
    mt = K.pbr("gsm2", (.50, .62, .90), .7, sss=.4, emit=(.20, .35, 1), es=.10, alpha=.80)
    sh = K.mesh("gs", [(0, 0, 0)] * (n * (m + 1)), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], mt, G)
    e = Z5.eyes(G, .085, .115, -.36, .86)
    mo = K.tube("gm", [(-.06, 0, -.02), (0, -.01, .012), (.06, 0, -.02)], .010, K.pbr("gmm", (.05, .03, .12), .5), G)
    mo.location = (0, -.385, .62)
    AR = K.mesh("ga", [(0, 0, 0)] * (10 * 16), [(j * 16 + q, j * 16 + (q + 1) % 16, (j + 1) * 16 + (q + 1) % 16, (j + 1) * 16 + q) for j in range(9) for q in range(16)], mt)
    K.light("AREA", (-2, -3, 3), 42, (.7, .74, 1), 1.4, (0, .3, 1.3))
    K.light("AREA", (1.8, 2.6, 2.2), 110, (.45, .20, 1), 1.4, (0, .4, 1.3))
    K.light("AREA", (.8, -1.2, 1.5), 9, (1, .7, .4), .5, (0, -.1, .9))

    def anim(t, lt, u):
        co = []
        for j in range(m + 1):
            q = j / m
            r = .36 * math.sin(min(1, q * 2.3) * PI / 2) ** .8 * (1 + .30 * max(0, q - .4))
            z = 1.18 - 1.25 * q ** 1.25
            for i in range(n):
                a = 2 * PI * i / n
                k = 1 + .16 * max(0, q - .35) * math.sin(6 * a + 2 * t) + .06 * q * math.sin(3 * a - 3 * t)
                co += (r * k * math.cos(a), r * k * math.sin(a), z)
        sh.data.vertices.foreach_set("co", co)
        sh.data.update()
        h = .5 + .5 * math.sin(lt * 6.5)
        G.rotation_euler = (.16 + .05 * h, .05 * math.sin(t * 1.7), 0)
        Z5.look(e, 0, -.95, .085, lt - 1.2, .5)
        tip = Vector((.0, -.24, lerp(.76, 1.02, h)))
        S0, M0 = Vector((.24, .42, 1.18)), Vector((.36, .0, 1.30))
        co = []
        for j in range(10):
            f = j / 9
            p = S0 * (1 - f) ** 2 + M0 * 2 * f * (1 - f) + tip * f * f
            r = lerp(.075, .040, f) * (1 if j < 9 else .3)
            g = ((M0 - S0) * (1 - f) + (tip - M0) * f).normalized()
            a_ = g.cross(Vector((0, 0, 1.01))).normalized()
            b_ = g.cross(a_)
            for q in range(16):
                c = 2 * PI * q / 16
                co += tuple(p + (a_ * math.cos(c) + b_ * math.sin(c)) * r)
        AR.data.vertices.foreach_set("co", co)
        AR.data.update()
        cam((lerp(-1.1, .45, ease(u)), lerp(-1.7, -2.2, u), lerp(1.05, 1.42, u)), (0, .1, lerp(1.08, 1.24, u)), 27, roll=lerp(-.13, .08, u))
        return {}
    return anim


def coil(par=None, r=.62, n=16):
    """A coil of wire as big as a wheel."""
    E = K.empty("co", (0, 0, 0), par)
    cu = K.pbr("cwr3", (.95, .38, .12), .25, 1.)
    rr = random.Random(5)
    for i in range(n):
        K.prim("torus", "c", cu, E, loc=(rr.uniform(-.075, .075), 0, 0), rot=(rr.uniform(-.05, .05), PI / 2 + rr.uniform(-.05, .05), 0), major_radius=r + rr.uniform(-.07, .05), minor_radius=.014, major_segments=80, minor_segments=10)
    for a in (0, 2.1, 4.2):
        K.prim("torus", "c", K.pbr("rop", (.55, .38, .18), .9, bump=.8, bscale=40), E, loc=(0, r * math.cos(a), r * math.sin(a)), rot=(a, 0, 0), scale=(1.1, 1, .5), major_radius=.11, minor_radius=.020)
    return E


def bandit(loc=(0, 0, 0), rot=0., s=1.):
    """The wire thief: eye mask, striped shirt."""
    F = W.Folk("clerk1", loc, rot, s)
    for o in F.H.children:
        if o.name.startswith("vs") or o.name.startswith("ms"):
            o.hide_render = True
    bk = K.pbr("bnk", (.012, .010, .014), .6, coat=.2)
    for q in (-1, 1):
        K.prim("uv_sphere", "mk", bk, F.H, loc=(q * .085, -.165, .262), rot=(0, 0, q * .35), scale=(.105, .050, .080), segments=36, ring_count=24)
        K.tube("mk", [(q * .16, -.13, .27), (q * .235, .0, .28), (q * .14, .20, .28), (0, .235, .28)], .028, bk, F.H, (1.2, .8, .7, .6))
    K.prim("ico_sphere", "bn", bk, F.H, loc=(0, .02, .33), scale=(.245, .215, .165), subdivisions=5)
    nt = F.cl.node_tree
    N, L = nt.nodes.new, nt.links.new
    tc, wv, rp = N("ShaderNodeTexCoord"), N("ShaderNodeTexWave"), N("ShaderNodeValToRGB")
    wv.bands_direction, wv.inputs["Scale"].default_value = "Z", 3.4
    e = rp.color_ramp.elements
    rp.color_ramp.interpolation = "CONSTANT"
    e[0].position, e[0].color, e[1].position, e[1].color = 0, (.02, .02, .03, 1), .5, (.82, .80, .74, 1)
    L(tc.outputs["Object"], wv.inputs["Vector"])
    L(wv.outputs[0], rp.inputs[0])
    L(rp.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return F


def s_thief(S, T):
    """He rolls the coil down the street on tiptoe. A spotlight finds him. He pretends to be a wheel."""
    A = W.night(.8, W.VIOLET, (0, 0, 1), seed=23.)
    W.desert(24, flat=14)
    W.street(3, 1)
    F = bandit((0, 0, 0), -PI / 2 + .3)
    CO = coil()
    SP = K.light("SPOT", (-2.6, -4.6, 5.5), 0, (1, .95, .80), .05, (0, 0, .7), angle=22)
    hit = 1.15

    def anim(t, lt, u):
        A.move(t)
        on = lt > hit
        x = lerp(-1.8, .1, min(1, lt / hit)) if not on else .1
        st = math.sin(lt * 12) * (not on)
        F.R.location = (x - .35, 0, .06 * abs(st))
        F.R.rotation_euler.z = lerp(PI / 2 - .35, .05, ease(seg(lt, hit, hit + .15)))
        F.pose(t, look=(0, 0) if on else (.6 * math.sin(lt * 9), 0), wide=1 if on else .2, brow=-.9 if on else .2, lean=0 if on else .22, a=(.30, -.40, .85) if not on else (.50, -.10, 1.18), b=(-.30, -.40, .85) if not on else (-.50, -.10, 1.18), blink=9)
        CO.location = (x + .45, .02, .66)
        CO.rotation_euler = (0, 0, PI / 2)
        CO.rotation_euler = (x / .62, 0, PI / 2)
        SP.data.energy = 2300 * on * (1 if lt > hit + .07 else .3)
        cam((lerp(-.8, .4, ease(u)), lerp(-4.0, -3.2, u), lerp(.6, 1.05, u)), (lerp(-.5, .05, u), 0, lerp(.7, .85, u)), 27, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_knit(S, T):
    """What a thief does with wire: he knits. A pullover for the winter, quite good."""
    wall(.9, W.VIOLET)
    F = bandit((0, -.35, .18), 0)
    CO = coil(None, .34, 12)
    CO.location, CO.rotation_euler = (-.75, -.45, .16), (0, PI / 2 - .15, 0)
    fl = K.pbr("flw", (.20, .08, .04), .7, bump=.5, bscale=6)
    K.prim("cube", "fl", fl, None, loc=(0, -.8, -.03), scale=(4, 1.2, .03), size=2)
    K.prim("cube", "bx", K.pbr("bxw", (.45, .24, .10), .7, bump=.5, bscale=7), None, loc=(0, -.20, .24), scale=(.34, .26, .24), bevel=.015, size=2)
    cu = K.pbr("cwr3", (.95, .38, .12), .25, 1.)
    nr, nc = 9, 15
    KN = K.empty("kn")
    RW = []
    for j in range(nr):                                                                 # loops of a real knit
        P = []
        for i in range(nc * 4 + 1):
            a = i / 4 * 2 * PI
            P.append((-.21 + .42 * i / (nc * 4) + .010 * math.sin(2 * a), .008 * math.cos(a), .030 * math.sin(a) - .046 * j))
        RW.append(K.tube("kr", P, .0055, cu, KN))
    st = K.pbr("rls", (.55, .56, .60), .25, 1.)
    ND = [K.prim("cylinder", "nd", st, None, radius=.008, depth=.52, vertices=14) for _ in range(2)]
    for o in ND:
        K.prim("uv_sphere", "ne", K.pbr("ndk", (.85, .05, .05), .3, coat=1.), o, loc=(0, 0, .26), scale=(.022,) * 3)

    def anim(t, lt, u):
        s = math.sin(lt * 14)
        F.pose(t, look=(0, -.8), wide=0, brow=.3, nod=.12, tilt=.06 * math.sin(lt * 2), a=(.24, -.36 - .02 * s, .74 + .015 * s), b=(-.24, -.36 + .02 * s, .74 - .015 * s), blink=lt - 1.1)
        KN.location, KN.rotation_euler = (0, -.86, .88), (-.25, 0, .02 * s)
        for j, o in enumerate(RW):
            o.hide_render = j > 4 + 4 * u
        ND[0].location, ND[0].rotation_euler = (.13, -.84, .98 + .01 * s), (.15, .85 + .10 * s, 0)
        ND[1].location, ND[1].rotation_euler = (-.13, -.82, .98 - .01 * s), (.15, -.85 + .10 * s, 0)
        CO.rotation_euler.x = lt * .8
        cam((lerp(1.1, -.3, ease(u)), lerp(-2.5, -3.0, u), lerp(1.4, 1.1, u)), (0, -.3, lerp(.88, .86, u)), 27, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_eyes(S, T):
    """The third suspect under a lamp. It blinks one eye, then the other."""
    K.world((.008, .008, .016), 1)
    K.prim("cube", "tb", K.pbr("dkw", (.22, .08, .035), .35, coat=.5, bump=.4, bscale=5), None, loc=(0, 0, -.03), scale=(2, 1, .03), size=2)
    R, P, e = Q.dove((.10, 0, 0), .15, 2.2)
    b = W.burghi()
    MG = K.empty("mg")
    K.prim("torus", "m0", K.pbr("gol", (1, .66, .22), .22, 1.), MG, rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.018, major_segments=70)
    K.prim("cylinder", "m1", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), MG, loc=(0, 0, -.34), radius=.022, depth=.28, vertices=20)
    K.prim("cylinder", "m2", K.pbr("mgl", (.8, .95, 1), .02, coat=1., alpha=.10), MG, rot=(PI / 2, 0, 0), radius=.19, depth=.01, vertices=60)
    SP = K.light("SPOT", (-.3, -.6, 2.8), 260, (1, .88, .62), .06, (.1, 0, .4), angle=34)
    K.light("AREA", (2., 1.4, 1.4), 40, W.RED, .8, (0, 0, .6))
    K.light("AREA", (-2., 1.0, 1.0), 30, (.1, .9, .7), .8, (0, 0, .6))
    p = T.w(6, 1) - T.w(6) + .3

    def anim(t, lt, u):
        SP.location.x = -.3 + .25 * math.sin(lt * 2.4)
        R.rotation_euler = (0, .05 * math.sin(lt * 3), .15 + .25 * math.sin(lt * 1.7))
        P.scale = (.012 + .02 * abs(math.sin(lt * 4)),) * 3
        Z5.look(e, .5 * math.sin(lt * 1.7), .1, .019, 9, .4)
        for i, (x, _) in enumerate(e):                                                  # one eye at a time
            x.scale.z *= .08 if (1.1 < lt < 1.25 and i == 0) or (1.4 < lt < 1.55 and i == 1) else 1
        k = ease(seg(lt, p - .3, p + .1))
        place(b, -.92, .10, -.42, .95)
        C.act(t, T.amp(t, "B"), look=(.9, -.3), wide=.9, brow=-.3, nod=.12, tilt=.10, arms=(.5, 1.8), blink=lt - 1.7)
        MG.location, MG.rotation_euler = (lerp(-.75, -.40, k), lerp(-.35, -.30, k), .62), (0, .25, .25)
        cam((lerp(.9, .15, ease(u)), lerp(-1.6, -1.9, u), lerp(.45, .78, u)), (lerp(.05, -.20, u), 0, lerp(.55, .62, u)), 27, roll=lerp(.12, -.07, u))
        return {}
    return anim


def compass(par=None, r=.24):
    """Brass compass with a needle that has lost its mind. Returns (E, needle)."""
    E = K.empty("cmp", (0, 0, 0), par)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("c0", [(0, 0), (r, 0), (r * 1.10, .02), (r * 1.12, .07), (r * 1.02, .075), (r, .045), (0, .045)], go, E, n=70)
    K.prim("cylinder", "c1", K.pbr("ckf2", (.90, .82, .62), .6, coat=.4), E, loc=(0, 0, .045), radius=r * .99, depth=.004, vertices=70)
    ink = K.pbr("gzi", (.05, .03, .02), .8)
    for i in range(24):
        a = 2 * PI * i / 24
        l = .16 if i % 6 == 0 else .08
        K.prim("cube", "c2", ink, E, loc=(r * (.94 - l / 2) * math.sin(a), r * (.94 - l / 2) * math.cos(a), .049), rot=(0, 0, -a), scale=(.004 if i % 6 else .007, r * l / 2, .001), size=2)
    N = K.empty("cn", (0, 0, .062), E)
    for q, c in ((1, (.90, .03, .03)), (-1, (.05, .10, .45))):
        K.mesh("c3", [(-r * .11, 0, 0), (r * .11, 0, 0), (0, q * r * .80, 0), (0, 0, .012)], [(0, 1, 2), (0, 3, 2), (1, 3, 2)], K.pbr("ndl%d" % q, c, .3, coat=.8, emit=c, es=.3), N, smooth=False)
    K.prim("uv_sphere", "c4", go, N, loc=(0, 0, .008), scale=(.018,) * 3)
    return E, N


def s_lost(S, T):
    """On a map as big as a floor the pigeon walks in circles, a compass under its wing. North is everywhere."""
    K.world((.02, .015, .04), 1)
    mp = K.terrain("mp", K.pbr("mpp", (.78, .60, .36), .9, bump=.35, bscale=5, col2=(.62, .44, .24), cscale=1.4), (7, 5), 90, lambda x, y: .02 * K.fbm(x * 1.5, y * 1.5, 0, 3))
    sea = K.pbr("mps", (.10, .38, .45), .9)
    lnd = K.pbr("mpl", (.30, .40, .16), .9)
    r = random.Random(8)
    for (x, y, s, m) in ((-1.6, .9, .9, lnd), (1.7, 1.1, 1.0, sea), (-1.9, -.9, .7, sea), (1.5, -.7, .75, lnd), (0, 1.9, .8, lnd)):
        n = 40
        P = [(x + s * (1 + .30 * K.fbm(math.cos(2 * PI * i / n) + x * 5, math.sin(2 * PI * i / n) + y * 3, 0, 3)) * math.cos(2 * PI * i / n), y + .75 * s * (1 + .30 * K.fbm(math.cos(2 * PI * i / n) + x * 5, math.sin(2 * PI * i / n) + y * 3, 0, 3)) * math.sin(2 * PI * i / n), .03) for i in range(n)]
        K.mesh("mc", P, [tuple(range(n))], m, smooth=False)
    rd = K.pbr("mpr", (.85, .05, .04), .7)
    dots = []
    for i in range(46):                                                                # the red dotted way he has come
        a = -i * .30
        dots.append(K.prim("cube", "md", rd, None, loc=((.95 - .008 * i) * math.cos(a), (.75 - .006 * i) * math.sin(a), .04), rot=(0, 0, a + PI / 2), scale=(.075, .020, .003), size=2))
    R, P, e = Q.dove((0, 0, .03), 0, 1.9)
    CE, N = compass(None, .30)
    CE.location, CE.rotation_euler = (0, 0, .04), (0, 0, .4)
    K.light("AREA", (-2.4, -3, 3.4), 150, (1, .84, .62), 1.2, (0, 0, .3))
    K.light("AREA", (2.6, 1.6, 2.0), 90, W.RED, 1.2, (0, 0, .3))
    K.light("AREA", (-2.6, 2.0, 1.6), 60, (.1, 1, .55), 1.2, (0, 0, .3))
    qs = K.pbr("qsn", (1, .72, .18), .4, emit=(1, .5, .08), es=1.)

    def anim(t, lt, u):
        a = lt * 1.5 + .6
        N.rotation_euler.z = 9 * lt + 2.5 * math.sin(lt * 5)
        CE.scale = (1 + .02 * math.sin(lt * 30),) * 3
        R.location = (.95 * math.cos(a), .75 * math.sin(a), .03 + .03 * abs(math.sin(lt * 13)))
        R.rotation_euler = (.10 * math.sin(lt * 13), .06 * math.sin(lt * 6.5), a + PI)
        P.scale = (.01,) * 3
        Z5.look(e, math.sin(lt * 9), .2, .019, lt - .9, .6)
        for i, o in enumerate(dots):
            b_ = a - .35 - .13 * i
            o.location = ((.95) * math.cos(b_), .75 * math.sin(b_), .04)
            o.rotation_euler.z = math.atan2(.75 * math.cos(b_), -.95 * math.sin(b_))
        cam((lerp(-1.4, 1.1, ease(u)), lerp(-2.0, -2.9, u), lerp(2.1, 1.35, ease(u))), (0, .05, lerp(.1, .25, u)), 27, roll=lerp(-.14, .09, u))
        return {}
    return anim


def s_two(S, T):
    """Back to back they turn. Each looks at the other with one eyebrow."""
    A = W.night(1., W.RED, (0, 0, 1.2), seed=25.)
    W.desert(25, flat=14)
    W.street(3, 2)
    z, b = W.ziad((.42, 0, 0), .35), W.burghi()

    def anim(t, lt, u):
        A.move(t)
        k = ease(seg(lt, .75, 1.1))
        p = seg(lt, .25, .5)
        place(b, -.42, -.05, 0, lerp(-.25, .75, k))
        C.act(t, T.amp(t, "B"), look=(lerp(0, .95, k), .15), wide=lerp(.3, .9, k), brow=lerp(.2, -.9, k), arms=(.5, lerp(1.35, 1.9, k)), tilt=-.05, blink=lt - .6)
        hands(z, HANG, ((.30, -.30, 1.02, .3, .8), (-.30, -.30, 1.02, -.3, .8)), 1)
        K.face(z, brows=lerp(.2, .9, k), lids=lerp(0, .3, k), jaw=.12 * k, yaw=lerp(.1, -.55, k), pitch=.03, lean=.06 * k, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(1.5, -.5, ease(u)), lerp(-2.2, -2.9, u), lerp(1.2, 1.32, u)), (0, 0, lerp(1.25, 1.22, u)), 27, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_empty(S, T):
    """The last poster is a frame with nothing in it. Through the hole you see the sky."""
    A = W.night(1., W.RED, (0, 0, 1.4), seed=26.)
    W.desert(26, flat=14)
    m = K.pbr("bwl", (.24, .10, .05), .8, bump=.6, bscale=6, col2=(.14, .06, .035), cscale=1.6)
    pp = K.pbr("psp", (.80, .62, .36), .9, sss=.15, bump=.5, bscale=9, col2=(.66, .46, .24), cscale=4)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for i in range(15):
        x = -2.8 + .4 * i
        if abs(x - .45) < .45:
            K.prim("cube", "b", m, None, loc=(x, .12, .10), scale=(.193, .05, 1.06), bevel=.012, size=2)
            K.prim("cube", "b", m, None, loc=(x, .12, 2.85), scale=(.193, .05, .85), bevel=.012, size=2)
        else:
            K.prim("cube", "b", m, None, loc=(x, .12, 1.3), scale=(.193, .05, 2.4), bevel=.012, size=2)
    for x, z, a, c in ((.45 - .40, 1.55, .055, .52), (.45 + .40, 1.55, .055, .52), (.45, 2.05, .45, .055), (.45, 1.05, .45, .12)):
        K.prim("cube", "pf", pp, None, loc=(x, .03, z), scale=(a, .006, c), size=2)
    for k in (-1, 0, 1):
        K.prim("cylinder", "p2", go, None, loc=(.45 + k * .20, .015, 1.05), rot=(PI / 2, 0, 0), radius=.055, depth=.014, vertices=40, bevel=.004)
    z = W.ziad((-.50, -.30, 0), .45)
    L = K.light("AREA", (.45, .9, 1.7), 60, W.RED, .6, (.2, -1, 1.4))
    p = T.w(9, 1) - T.w(9) + .3

    def anim(t, lt, u):
        A.move(t, 1.4)
        k = ease(seg(lt, p - .3, p + .1))
        hands(z, HANG, ((lerp(.34, .55, k), -.36, lerp(1.1, 1.46, k), -.2, .1), (-.34, -.36, 1.12, .1, .4)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .40, k), pitch=-.05, lean=-.04, blink=lt - .8)
        S3.wear(z)
        L.data.energy = 45 + 25 * math.sin(lt * 2)
        q = ease(u)
        cam((lerp(-1.5, .30, q), lerp(-2.7, -1.9, q), lerp(1.2, 1.55, q)), (lerp(-.1, .28, q), .1, lerp(1.35, 1.52, q)), 27, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_all(S, T):
    """A ring of neighbours. Everybody looks at everybody. Over them the red goes out and the green comes on."""
    A = W.night(1., W.RED, (0, 1, 1), seed=27., bands=((W.RED, W.VIOLET, 24, 3.0, 11, .95), (W.RED, W.VIOLET, 32, 5., 12, .8)))
    G = W.Aurora(((W.GREEN, (.05, .9, .75), 23, 2.6, 11, .95), (W.GREEN, W.VIOLET, 31, 5., 12, .8)), seed=4.)
    GL = K.light("AREA", (0, 9, 8), 0, W.GREEN, 5, (0, 1, 1))
    RL = next(o for o in bpy.data.objects if o.type == "LIGHT" and o.data.energy > 900)
    W.desert(27, flat=14)
    W.street(3, 1)
    F = []
    for i, k in enumerate(("sheriff", "miner", "lady", "mason", "miner2", "clerk2", "clerk1")):
        a = -PI / 2 + 2 * PI * (i + .5) / 7
        F.append((W.Folk(k, (1.75 * math.cos(a), 1.1 + 1.35 * math.sin(a), 0), a - PI / 2 + PI), i))
    b = W.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .35, .8))
        A.move(t, 1 - k)
        G.move(t, k)
        RL.data.energy, GL.data.energy = 1100 * (1 - k), 1000 * k
        st = int(lt / .34)
        for f, i in F:
            s = 1 if (i + st) % 2 else -1
            if k > .6:
                f.pose(t, look=(0, .9), wide=1, brow=-.6, nod=-.32, blink=9)
            else:
                f.pose(t, look=(.95 * s, 0), wide=.3, brow=-.5, yaw=.45 * s, blink=(lt % .34) - .02 if i % 3 == 0 else 9)
        place(b, 0, 1.0, 0, lerp(st * 2.1, 0, k) if k < .1 else 0)
        C.act(t, 0, look=(0, lerp(0, .8, k)), wide=.9, brow=-.6, nod=-.15 * k, arms=(.6, .6), blink=9)
        cam((lerp(-1.4, 1.0, ease(u)), lerp(-3.4, -4.6, u), lerp(2.6, 1.3, ease(u))), (0, 1.2, lerp(.8, 1.75, ease(u))), 24, roll=lerp(.10, -.05, u))
        return {}
    return anim
