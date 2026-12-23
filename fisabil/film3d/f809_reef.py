"""FILM 8, scene 9: hide and seek. A reef in every colour, four rocks that are five, a country of elastic bags, and a painter who cannot see his own paint.

Lines: 0 Z he is here, in front of you | 1 B I see only rocks | 2 Z count them | 3 B one, two, three, four... five?! there were four! | (1.6 s: one eye) | 4 Z in his skin thousands of bags of colour: they open and they shut | 5 Z so he changes his colour faster than the blink of an eye |
6 B and his skin became rough, like rock! | 7 Z and now the surprise: most of these animals do not see colours | 8 B a painter who does not see his colours?! | 9 B and how does he know the right colour? | 10 Z we do not know yet. an open riddle | 11 B from today I will not sit on a rock!
The arm of Inky: takes Burghi's colour chart.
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
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_blink",)
SOURCES = [(4, 5, "Live Science"), (6, 6, "Live Science"), (7, 7, "Live Science"), (10, 10, "Live Science")]
STONE, MOSS = (.30, .19, .14), (.62, .44, .20)
HIDE, SPOT = (.42, .29, .17), (.60, .46, .24)
WATER = (.01, .32, .42)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_here)), dict(t0=w(1) - .3, f=live(s_rocks)), dict(t0=w(2) - .3, f=live(s_count)), dict(t0=w(3) - .3, f=live(s_five)), dict(t0=T.we(3) + .15, f=live(s_eye)), dict(t0=w(4) - .3, f=live(s_sacs)),
            dict(t0=w(5) - .3, f=live(s_blink)), dict(t0=w(6) - .3, f=live(s_rough)), dict(t0=w(7) - .3, f=live(s_grey)), dict(t0=w(8) - .3, f=live(s_painter)), dict(t0=w(9) - .3, f=live(s_how)), dict(t0=w(10) - .3, f=live(s_open)),
            dict(t0=w(11) - .3, f=live(s_sit))]


def garden(k=1., seed=3, n=26, sand=(.88, .66, .36), box=((-6, 6), (1.8, 8)), gap=1.0, tgt=(0, 0, .7), col=WATER, fishes=True):
    """The reef in every colour. Returns (move, height)."""
    h = A.sea(col, .62 * k, sand=sand, seed=seed + 1., tgt=tgt, flat=2.6)
    A.reef(n, h, seed, box, gap)
    sh = A.shoal(14, (0, 4.6, 2.3), (4.4, 1.2, .7), .6, seed, 1.25, (((1, .60, .05), (.02, .10, .35)), ((.05, .60, .45), (1, .85, .3)), ((.95, .16, .05), (1, .90, .7)))) if fishes else None
    bb = A.bubbles(30, ((-4, 4), (-.5, 3), (0, 3.6)), seed=seed)

    def move(t):
        if sh:
            sh(t)
        bb(t)
    return move, h


def clone(E, name=None):
    """A copy of a small tree of objects that shares its meshes. Returns (root, {old name stem: new object})."""
    D = {}

    def go(o, par):
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        c.parent = par
        D[o.name.split(".")[0]] = c
        for k in o.children:
            go(k, c)
        return c
    return go(E, None), D


def rock(loc, s=.36, seed=1, rot=0.):
    """A rock with moss, some coral crust, and no eyes at all."""
    o = K.prim("ico_sphere", "rk", K.pbr("rkm", STONE, .85, bump=.9, bscale=7, col2=MOSS, cscale=2.6), None, loc=loc, rot=(0, 0, rot), subdivisions=5, radius=1)
    for v in o.data.vertices:
        c = v.co
        f = 1 + .30 * K.fbm(c.x * 1.1 + seed * 3, c.y * 1.1, c.z * 1.1, 5) * 1.3
        v.co = Vector((c.x * f * 1.12, c.y * f, max(-.25, c.z * f * .92)))
    o.scale = (s,) * 3
    return o


def lump(O):
    """The octopus becomes a rock: k = 0 .. 1. Returns be(k) and warp."""
    P = O._body(0, 0, 0, 0)
    r = np.array([K.fbm(p[0] * 5.0, p[1] * 5.0, p[2] * 5.0, 4) for p in P])
    sp = np.array([K.fbm(p[0] * 16, p[1] * 16, p[2] * 16 + 7, 2) for p in P])
    st = {"k": 0., "s": 0.}

    def warp(Q_):
        if len(Q_) != len(P):
            return Q_
        d = Q_.copy()
        c = np.array((0, Q_[:, 1].mean(), Q_[:, 2].mean() * .8))
        n = d - c
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
        d = d + n * (.17 * st["k"] * r + .20 * st["s"] * np.maximum(0, sp) ** 1.0)[:, None]
        return d

    def be(k, s=0.):
        st["k"], st["s"] = k, s
        mix = lambda a, b: tuple(lerp(x, y, k) for x, y in zip(a, b))
        O.skin(col=mix(Q.CORAL, HIDE), dots=mix((.42, .03, .03), SPOT), amount=lerp(.55, .85, k), bump=lerp(.35, 1.2, k), scale=lerp(26, 9, k), rough=lerp(.34, .85, k))
        O.m.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = lerp(.55, .06, k)
        O.cupm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*mix(Q.CREAM, (.42, .30, .20)), 1)
    return be, warp


TUCK = {i: dict(len=.42, first=-.6, up=-.1, curl=.35, wave=.1, side=.35) for i in range(8)}


def s_here(S, T):
    """The garden wakes up under the lamp: every colour that there is, and in the middle of it Ziad, who opens his arms: he is here."""
    mv, h = garden(seed=3, n=34)
    z = A.ziad((-.10, -.1, 0), 0)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .15, .6))
        hands(z, HANG, ((.50, -.34, 1.24, .1, .5), (-.50, -.34, 1.24, .1, .5)), k)
        K.face(z, brows=.5, lids=.08, jaw=T.amp(t, "Z"), yaw=.4 * math.sin(lt * 1.8), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.3, .7, ease(u)), lerp(-3.0, -4.6, ease(u)), lerp(1.7, 1.4, u)), (0, .4, lerp(1.20, .98, u)), 26, roll=lerp(-.07, .04, u))
        return {}
    return anim


def goggles(par=None):
    """Binoculars that are far too big."""
    E = K.empty("bno", (0, 0, 0), par)
    bk, go = K.pbr("bnk", (.75, .12, .03), .35, coat=.7), K.pbr("gol", (1, .66, .22), .22, 1.)
    for q in (-1, 1):
        V.lathe("bn", [(.055, 0), (.06, .10), (.105, .24), (.115, .36), (.10, .365), (.09, .34)], bk, E, n=44).rotation_euler.x = PI / 2
        o = E.children[-1]
        o.location = (q * .125, 0, 0)
        K.prim("torus", "bn", go, E, loc=(q * .125, -.355, 0), rot=(PI / 2, 0, 0), major_radius=.108, minor_radius=.014, major_segments=44)
        K.prim("uv_sphere", "bn", K.pbr("bng", (.05, .22, .30), .02, coat=1.), E, loc=(q * .125, -.335, 0), scale=(.095, .02, .095), segments=36, ring_count=20)
    K.prim("cube", "bn", bk, E, loc=(0, -.10, 0), scale=(.07, .07, .035), size=2, bevel=.015)
    return E


def s_rocks(S, T):
    """Burghi searches the garden with binoculars. He is standing on the one that he is looking for."""
    mv, h = garden(seed=5, gap=1.4)
    for i, (x, y, s) in enumerate(((-1.25, .3, .32), (1.15, .5, .40), (1.75, -.2, .24))):
        rock((x, y, h(x, y) + .08), s, i + 2, i)
    O = Q.Octo(.80)
    be, wp = lump(O)
    O.R.location = (0, .1, 0)
    b = A.burghi(hat=False)
    G = goggles()

    def anim(t, lt, u):
        mv(t)
        be(1)
        O.pose(t, lid=1, low=1, squash=1, tilt=.1, breath=.02 * math.sin(lt * 2), arms=TUCK, warp=wp)
        y = .75 * math.sin(lt * 2.0 - .6)
        place(b, 0, .08, .50 + .010 * math.sin(lt * 2), y)
        C.act(t, T.amp(t, "B"), look=(0, 0), brow=.4, tilt=.05 * math.sin(lt * 5), arms=(2.0, 2.0), blink=9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        G.location, G.rotation_euler = H @ Vector((0, -.25, .26)), (0, 0, y)
        cam((lerp(1.3, -.5, ease(u)), lerp(-3.2, -4.0, u), lerp(1.9, 1.45, u)), (0, 0, lerp(1.22, 1.08, u)), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


XS = (-1.44, -.72, 0, .72, 1.44)


def line_up(h, oct_=True):
    R_ = []
    for i, x in enumerate(XS):
        if i == 3 and oct_:
            R_.append(None)
            continue
        R_.append(rock((x, .35, h(x, .35) + .07), (.34, .30, .36, 0, .31)[i], i * 2 + 3, i * 1.3))
    return R_


def s_count(S, T):
    """Four rocks in a row on the sand, like sweets on a plate. Ziad presents them, politely, one after another. One place is still empty."""
    mv, h = garden(seed=8, gap=2.0)
    line_up(h)
    z = A.ziad((-.35, 1.15, 0), .0)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .2, .6))
        x = lerp(-.42, .44, ease(seg(lt, .2, 1.4)))
        hands(z, HANG, ((x * .5 + .22, -.48, 1.10, .1, .9), (-.34, -.34, 1.10, .1, .6)), k)
        K.face(z, brows=.5, lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(-.4, .4, ease(seg(lt, .2, 1.4))), pitch=.10, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-2.0, .2, ease(u)), lerp(-2.8, -3.4, u), lerp(.7, 1.3, u)), (lerp(-.25, .0, u), .4, lerp(.72, .82, u)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_five(S, T):
    """One! Two! Three! Four... five?! He counts them by knocking. The fourth one is new, warm, and a little ticklish."""
    mv, h = garden(seed=8, gap=2.0)
    line_up(h)
    O = Q.Octo(.66)
    be, wp = lump(O)
    O.R.location = (.72, .35, .02)
    b = A.burghi(hat=False)
    nw = len(T.lines[3]["words"])
    tm = [T.w(3, min(i, nw - 1)) - T.w(3) + .3 for i in range(5)]
    ng = K.pbr("nmg", (1, .80, .20), .3, .2, coat=.8, emit=(1, .6, .08), es=.35)
    DG = [V.digits(str(i + 1), ng, .42, .05, .012, K.empty("dg", (x, .30, .78)), (0, 0, 0)).parent for i, x in enumerate(XS)]

    def anim(t, lt, u):
        mv(t)
        be(1)
        O.pose(t, lid=1, low=1, squash=1, tilt=.1, breath=.03 * math.sin(lt * 2), arms=TUCK, warp=wp)
        i = sum(lt > a for a in tm) - 1
        i = max(0, i)
        a, b_ = tm[i], (tm[i + 1] if i < 4 else tm[i] + .5)
        x = lerp(XS[max(0, i - 1)] if i else -2.0, XS[i], ease(seg(lt, a - .12, a + .12)))
        hop = .20 * math.sin(PI * seg(lt, a - .15, a + .15))
        place(b, x - .10, -.32, hop, .15 if i < 4 else .15 - .5 * math.sin(lt * 9) * seg(lt, a + .2, a + .4))
        w = seg(lt, tm[4], tm[4] + .3)
        C.act(t, T.amp(t, "B"), look=(.2, lerp(-.5, .2, w)), wide=w, brow=lerp(.4, -1, w), nod=.12 * (1 - w), arms=(1.3, 1.75 - .4 * hop * 4), blink=lt - 1.5)
        for j, E in enumerate(DG):
            k = seg(lt, tm[j], tm[j] + .18)
            E.scale = (max(.001, k * (1 + .5 * math.sin(PI * k)) * (1.35 if j == 4 else 1)),) * 3
            E.location.z = .80 + .03 * math.sin(lt * 4 + j)
            E.rotation_euler.z = .25 * math.sin(lt * 3 + j)
        cam((lerp(-1.5, .9, ease(u)), lerp(-3.5, -3.9, u), lerp(1.0, 1.5, u)), (lerp(-.35, .20, ease(u)), .2, lerp(.86, .80, u)), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_eye(S, T):
    """Very close to rock number four. Nothing. Then one eye. It looks left, right, at us. And shuts."""
    mv, h = garden(seed=9, gap=1.2, n=16)
    O = Q.Octo(1.0)
    be, wp = lump(O)
    O.R.location, O.R.rotation_euler = (0, .1, 0), (0, 0, .30)
    rock((-1.0, .5, .10), .42, 5, 1)
    rock((1.15, .8, .10), .50, 7, 2)
    d = T.w(4) - .3 - T.we(3) - .15

    def anim(t, lt, u):
        mv(t)
        be(1)
        k = lt / d
        op = ease(seg(k, .14, .26)) * (1 - ease(seg(k, .78, .90)))
        O.pose(t, look=(lerp(-.9, .9, ease(seg(k, .34, .50))) * (1 - ease(seg(k, .60, .68))), .1), lid=1, low=1, squash=1, tilt=.1, breath=.02 * math.sin(lt * 2), arms=TUCK, warp=wp)
        for (e, p, up, lo, q) in O.E:
            if q < 0:
                up.rotation_euler.x, lo.rotation_euler.x = lerp(.20, -1.05, op), lerp(-.10, 1.0, op)
        cam((lerp(.55, -.35, ease(u)), lerp(-1.75, -1.35, u), lerp(.75, .55, u)), (lerp(.0, -.06, u), 0, lerp(.40, .37, u)), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_sacs(S, T):
    """Ziad walks on the skin itself, a country of little elastic bags full of brown, orange and yellow. Muscles pull, a bag opens like an umbrella. They let go: a dot."""
    K.world((.25, .12, .03), 1)
    K.Fog(4, 15, (.55, .30, .10), .8)
    sk = K.pbr("prl", (.74, .50, .30), .55, sss=.2, coat=.15, bump=.25, bscale=5)
    H = lambda x, y: .22 * math.sin(x * .7 + .5) * math.cos(y * .6)
    K.terrain("skn", sk, (18, 16), 90, H).location = (0, 4.5, -.02)
    cs = [K.pbr("sac%d" % i, c, .12, coat=1., sss=.1) for i, c in enumerate(((.24, .06, .015), (.95, .32, .02), (1, .70, .05), (.60, .07, .02)))]
    mu = K.pbr("msc", (.98, .62, .42), .4, sss=.3)
    q = random.Random(6)
    SC, star = [], None
    for i in range(-7, 8):
        for j in range(-2, 9):
            x, y = i * .92 + .46 * (j % 2) + q.uniform(-.10, .10), j * .82 + q.uniform(-.10, .10) - .2
            if math.hypot(x + .35, y - .1) < .55:
                continue
            E = K.empty("sc", (x, y - .0, H(x, y - 4.5 + 4.5) if False else .22 * math.sin(x * .7 + .5) * math.cos((y - 4.5) * .6) + .02))
            K.prim("uv_sphere", "sc", cs[q.choice((0, 1, 1, 2, 2, 3))], E, scale=(1, 1, .26), radius=.36, segments=36, ring_count=20)
            if star is None:
                star = K.empty("me", E.location)
                for a in range(8):
                    g = 2 * PI * a / 8
                    K.tube("ms", [(.0, 0, 0), (.44 * math.cos(g), .44 * math.sin(g), .0)], .020, mu, star, [.6, 1.5])
            else:
                clone(star)[0].location = E.location
            SC.append((E, x, y))
    z = A.ziad((-.35, .1, .12), .1)
    K.light("AREA", (-2.8, -3.6, 3.6), 130, (1, .92, .76), 1.7, (0, .4, .6))
    K.light("AREA", (3.2, -2.0, 2.4), 80, (.7, .95, 1), 1.5, (0, .4, .6))
    K.light("AREA", (0, 5, 5), 220, (1, .72, .36), 3., (0, 1, 0))
    nw = len(T.lines[4]["words"])
    a1 = T.w(4, max(0, nw - 2)) - T.w(4) + .2
    a2 = T.w(4, nw - 1) - T.w(4) + .2

    def anim(t, lt, u):
        for E, x, y in SC:
            r = math.hypot(x, y)
            w = .5 + .5 * math.sin(lt * 3.2 - r * 1.1)
            o = lerp(w, 1, ease(seg(lt - r * .04, a1 - .1, a1 + .2))) * (1 - ease(seg(lt - r * .04, a2 - .05, a2 + .25)))
            s = lerp(.16, 1.12, o)
            E.scale = (s, s, lerp(.8, 1, o))
        op = ease(seg(lt, a1 - .1, a1 + .2)) * (1 - ease(seg(lt, a2 - .05, a2 + .2)))
        hands(z, ((.24, -.42, 1.24, .1, 1.0), (-.24, -.42, 1.24, .1, 1.0)), ((.60, -.26, 1.34, .1, .5), (-.60, -.26, 1.34, .1, .5)), max(op, .35 * (.5 + .5 * math.sin(lt * 3.2))))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=.25 * math.sin(lt * 1.5), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(1.6, -.7, ease(u)), lerp(-3.6, -3.9, u), lerp(2.8, 1.9, u)), (lerp(-.1, -.15, u), .7, lerp(.55, .78, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


LOOKS = [((.86, .16, .055), (.42, .03, .03), 26, .55), ((.94, .80, .52), (.60, .40, .18), 30, .6), ((.02, .30, .55), (1, .75, .10), 8, .95), ((.10, .035, .02), (.95, .85, .62), 7, .9), ((.12, .45, .12), (.75, .80, .15), 14, .8), ((.95, .52, .04), (.12, .03, .01), 10, .9), ((.45, .05, .02), (1, .55, .20), 18, .8)]


def s_blink(S, T):
    """Between two blinks he has changed his mind five times. Ziad holds the stopwatch and has given up."""
    mv, h = garden(seed=12, gap=1.5)
    O = Q.Octo(1.05)
    O.R.location = (.45, .2, 0)
    z = A.ziad((-1.05, -.15, 0), .45)
    SW = K.empty("stw", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "sw", go, SW, rot=(PI / 2, 0, 0), radius=.10, depth=.04, vertices=50, bevel=.008)
    K.prim("cylinder", "sw", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), SW, loc=(0, -.022, 0), rot=(PI / 2, 0, 0), radius=.085, depth=.004, vertices=50)
    K.prim("cylinder", "sw", go, SW, loc=(0, 0, .12), radius=.018, depth=.05, vertices=20)
    ND = K.empty("sn", (0, -.027, 0), SW)
    K.prim("cube", "sw", K.pbr("ndl", (.85, .07, .03), .4), ND, loc=(0, 0, .032), scale=(.005, .002, .038), size=2)

    def anim(t, lt, u):
        mv(t)
        q = lt * 2.6
        i, f = int(q), min(1, (q % 1) / .22)
        a, b_ = LOOKS[(i - 1) % 7 if i else 0], LOOKS[i % 7]
        mix = lambda x, y: tuple(lerp(p, r, f) for p, r in zip(x, y))
        O.skin(col=mix(a[0], b_[0]), dots=mix(a[1], b_[1]), scale=b_[2], amount=lerp(a[3], b_[3], f))
        O.pose(t, look=(-.5, .2), lid=.22, low=.25, tilt=.35, side=.05 * math.sin(lt * 5), blink=(lt % 1.9) - 1.2, arms={0: dict(first=.4, up=.5, curl=.4, floor=False, len=.9), 1: dict(first=.4, up=.6, curl=.3, floor=False, len=.9)})
        hands(z, HANG, ((.28, -.44, 1.34, .1, 1.1), (-.34, -.34, 1.10, .1, .6)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.9, lids=.0, jaw=T.amp(t, "Z"), yaw=.20 + .15 * math.sin(lt * 8), blink=(lt % 1.9) - 1.2)
        S3.wear(z)
        bpy.context.view_layer.update()
        SW.location = z.matrix_world @ (z.pose.bones["IK-MSTR-Wrist.L"].matrix.translation + Vector((.0, -.13, .08)))
        SW.rotation_euler = (-.1, 0, .2)
        ND.rotation_euler.y = lt * 9
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.3, -3.7, u), lerp(1.0, 1.45, u)), (lerp(-.10, -.12, u), 0, lerp(1.02, .98, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_rough(S, T):
    """Burghi strokes him. Smooth as a plum. He strokes him again. Now it is like stroking a hedge."""
    mv, h = garden(seed=14, gap=1.4)
    O = Q.Octo(1.15)
    be, wp = lump(O)
    O.R.location, O.R.rotation_euler = (.50, .25, 0), (0, 0, -.25)
    rock((1.75, .9, .1), .55, 4, 1)
    b = A.burghi(hat=False)
    nw = len(T.lines[6]["words"])
    a = T.w(6, min(2, nw - 1)) - T.w(6) + .2

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, a - .5, a))
        be(k, k)
        O.pose(t, look=(-.7, .3), lid=lerp(.45, .15, k), low=.3 * (1 - k), tilt=.30, blink=lt - 1.9, warp=wp, arms={i: dict(up=.0, len=lerp(1, .8, k)) for i in range(8)})
        st = math.sin(lt * 6) * (1 - k)
        j = math.exp(-max(0, lt - a) * 5) * (lt > a)
        place(b, -.55 - .10 * k, -.15, .20 * (1 - .4 * k) + .14 * j, .95)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=lerp(.2, 1, k), brow=lerp(.4, -.7, k), nod=-.05, arms=(1.4, lerp(2.05 + .14 * st, 2.5, j)), blink=lt - .8, shake=j * 2)
        cam((lerp(-1.4, .3, ease(u)), lerp(-2.9, -3.2, u), lerp(1.7, 1.3, u)), (lerp(.0, .06, u), 0, lerp(1.02, .98, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_grey(S, T):
    """The surprise: somebody turns the colours off. The reef, the fish, Ziad: only light and dark. This is his garden, as he sees it."""
    mv, h = garden(seed=16, gap=1.5, n=32)
    O = Q.Octo(.95)
    O.R.location, O.R.rotation_euler = (.95, .3, 0), (0, 0, -.35)
    z = A.ziad((-.55, -.1, 0), .15)
    nw = len(T.lines[7]["words"])
    a = T.w(7, max(0, nw - 3)) - T.w(7) + .3
    SK = []
    for m in bpy.data.materials:
        if not m.node_tree:
            continue
        for n in m.node_tree.nodes:
            for i in n.inputs:
                if i.type == "RGBA" and not i.is_linked:
                    SK.append((i, tuple(i.default_value)))
            if n.type == "VALTORGB":
                for e in n.color_ramp.elements:
                    SK.append((e, tuple(e.color)))
    LT = [(l, tuple(l.color)) for l in bpy.data.lights]
    TX = [n for m in bpy.data.materials if m.node_tree for n in m.node_tree.nodes if n.type == "TEX_IMAGE"]
    HS = []
    for n in TX:                                                                          # painted textures get a colour knob
        nt = n.id_data
        for l in list(nt.links):
            if l.from_node == n and l.from_socket.name == "Color":
                hs = nt.nodes.new("ShaderNodeHueSaturation")
                to = l.to_socket
                nt.links.remove(l)
                nt.links.new(n.outputs["Color"], hs.inputs["Color"])
                nt.links.new(hs.outputs[0], to)
                HS.append(hs)
    wb = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == "BACKGROUND"][0].inputs[0]
    w0 = tuple(wb.default_value)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, a - .15, a + .45))
        g = lambda c: tuple(lerp(x, .30 * c[0] + .59 * c[1] + .11 * c[2], k) for x in c[:3])
        O.skin()
        for s, c in SK:
            if hasattr(s, "default_value"):
                s.default_value = (*g(c), c[3])
            else:
                s.color = (*g(c), c[3])
        for l, c in LT:
            l.color = g(c)
        for hs in HS:
            hs.inputs["Saturation"].default_value = 1 - k
        wb.default_value = (*g(w0), 1)
        O.pose(t, look=(-.6, .3), lid=.2, low=.2, tilt=.35, blink=lt - 1.5)
        hands(z, HANG, ((.48, -.40, 1.34, .1, .8), (-.46, -.38, 1.30, .1, .7)), ease(seg(lt, a - .4, a)))
        K.face(z, brows=.7, lids=.05, jaw=T.amp(t, "Z"), yaw=.12, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(1.4, -.3, ease(u)), lerp(-3.4, -4.2, u), lerp(1.1, 1.5, u)), (lerp(.2, .10, u), .2, lerp(1.04, 1.0, u)), 26, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_painter(S, T):
    """The painter: a beret, dark glasses, eight brushes, and a picture of the reef in which every single colour is right."""
    mv, h = garden(seed=18, gap=2.2)
    O = Q.Octo(1.0)
    O.R.location, O.R.rotation_euler = (.45, .1, 0), (0, 0, .55)
    BE = K.prim("uv_sphere", "ber", K.pbr("brt", (.02, .06, .22), .8, bump=.3, bscale=30), K.empty("bere", (0, 0, 0), O.B), scale=(.33, .31, .10), segments=50, ring_count=30)
    K.tube("ber", [(0, 0, .08), (0, .01, .16)], .018, K.pbr("brt", (.02, .06, .22), .8, bump=.3, bscale=30), BE.parent)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for e in O.E:
        K.prim("cylinder", "dgl", bk, e[0], loc=(0, -.108, 0), rot=(PI / 2, 0, 0), radius=.115, depth=.014, vertices=40)
    K.tube("dgl", [(-.08, -.275, .57), (0, -.285, .59), (.08, -.275, .57)], .012, bk, O.B)
    CV = K.empty("cnv", (1.45, .15, 1.02))
    CV.rotation_euler.z = -.42
    wd = K.pbr("dwd", (.42, .17, .05), .45, bump=.3, bscale=12, coat=.4)
    K.prim("cube", "cv", K.pbr("cvp", (.97, .93, .80), .8), CV, scale=(.52, .02, .42), size=2)
    for q in (-1, 1):
        K.tube("cv", [(q * .30, .05, .60), (q * .45, .05, -1.0)], .025, wd, CV)
    K.prim("cube", "cv", wd, CV, loc=(0, -.03, -.45), scale=(.56, .05, .025), size=2)
    r = random.Random(3)
    PT = []
    K.prim("cube", "cv", K.pbr("cvb", (.02, .42, .50), .7), CV, loc=(0, -.023, .06), scale=(.47, .003, .30), size=2)
    K.prim("cube", "cv", K.pbr("cvs", (.94, .78, .50), .7), CV, loc=(0, -.024, -.30), scale=(.47, .003, .08), size=2)
    for i in range(16):
        c = A.CORALS[i % 7]
        x, z_ = -.42 + .84 * (i % 8) / 7 + r.uniform(-.03, .03), -.20 + .17 * (i // 8) + r.uniform(-.03, .05)
        o = K.prim("uv_sphere", "cv", K.pbr("cvc%d" % (i % 7), c, .6), CV, loc=(x, -.030 - .003 * (i // 8), z_), scale=(r.uniform(.045, .08), .008, r.uniform(.06, .12)), segments=26, ring_count=16)
        PT.append((o, tuple(o.scale), i))
    PL = V.lathe("pal", [(0, 0), (.20, 0), (.20, .014), (0, .014)], wd, K.empty("pale", (0, 0, 0)), n=50).parent
    for i in range(7):
        a = 2 * PI * i / 8
        K.prim("uv_sphere", "pal", K.pbr("cvc%d" % i, A.CORALS[i], .6), PL, loc=(.13 * math.cos(a), .13 * math.sin(a), .02), scale=(.036, .036, .014), segments=20, ring_count=12)
    BR = [K.tube("br", [(0, 0, -.12), (0, 0, .12)], .011, wd, K.empty("bre", (0, 0, 0))).parent for _ in range(3)]
    for i, e in enumerate(BR):
        K.prim("uv_sphere", "br", K.pbr("cvc%d" % (i * 2), A.CORALS[i * 2], .6), e, loc=(0, 0, .145), scale=(.018, .018, .036), segments=16, ring_count=12)
    b = A.burghi(hat=False)

    def anim(t, lt, u):
        mv(t)
        BE.parent.location, BE.parent.rotation_euler = (.05, .40, 1.21), (-.40, .22, 0)
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
        ar = {}
        for j, (i, ph) in enumerate(((0, 0.), (1, 2.), (2, 4.))):
            p = CV.matrix_world @ Vector((-.22 + .26 * j + .10 * math.sin(lt * 6 + ph), -.17, .02 + .16 * math.cos(lt * 7 + ph)))
            BR[j].location = p
            BR[j].rotation_euler = (Vector((.35, .75, .1))).to_track_quat("Z", "Y").to_euler()
            ar[i] = dict(to=tuple(M @ (p + Vector((-.03, -.08, 0)))), via=tuple(M @ (p + Vector((-.40, -.25, .30 + .15 * j)))), hook=.35)
        pl = Vector((-.05, -.62, .72 + .02 * math.sin(lt * 3)))
        ar[7] = dict(to=tuple(M @ (pl + Vector((0, .05, -.03)))), via=tuple(M @ Vector((.0, -.55, .40))), hook=0)
        PL.location, PL.rotation_euler = pl, (.55, 0, lt * .4)
        for o, s, i in PT:
            k = ease(seg(lt, .06 * i, .06 * i + .2))
            o.scale = tuple(max(1e-4, c * k) for c in s)
        O.pose(t, look=(0, 0), lid=.0, tilt=.30, side=.05 * math.sin(lt * 4), arms=ar)
        place(b, -1.10, -.15, 0, .65)
        C.act(t, T.amp(t, "B"), look=(.8, .1), wide=.9, brow=-.3, yaw=.1, arms=(1.9, 1.9), blink=lt - .9)
        cam((lerp(-1.2, .7, ease(u)), lerp(-3.6, -3.9, u), lerp(1.7, 1.35, u)), (lerp(.2, .22, u), .1, lerp(1.0, .98, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_how(S, T):
    """Burghi compares a rock with a colour chart: number 412, or 413? An arm helps itself to the chart."""
    mv, h = garden(seed=20, gap=1.6)
    rock((.72, .2, .16), .52, 6, 1.5)
    b = A.burghi(hat=False)
    FN = K.empty("fan", (0, 0, 0))
    LV = []
    pal = [(.94, .78, .50), (.85, .52, .20), (.62, .44, .20), (.42, .28, .16), (.30, .19, .14), (.22, .30, .16), (.05, .36, .34), (.03, .20, .32)]
    for i, c in enumerate(pal):
        E = K.empty("fl", (0, -.004 * i, 0), FN)
        K.prim("cube", "fn", K.pbr("fnw", (.98, .95, .85), .6), E, loc=(0, 0, .20), scale=(.045, .0015, .20), size=2)
        for j in range(3):
            K.prim("cube", "fn", K.pbr("fn%d%d" % (i, j), tuple(x * (1.15 - .25 * j) for x in c), .5), E, loc=(0, -.0022, .10 + .115 * j), scale=(.038, .001, .050), size=2)
        LV.append((E, i))
    K.prim("uv_sphere", "fn", K.pbr("gol", (1, .66, .22), .22, 1.), FN, loc=(0, -.036, .02), radius=.016, segments=16, ring_count=10)
    L = Q.loose(None, r=.080, length=1.7)
    d = T.w(10) - T.w(9)

    def anim(t, lt, u):
        mv(t)
        place(b, -.32, -.15, 0, .70)
        g, o_ = ease(seg(lt, d * .30, d * .55)), ease(seg(lt, d * .62, d * .92))
        s = seg(lt, d * .62, d * .70)
        C.act(t, T.amp(t, "B"), look=(.8, lerp(-.3, .5, s)), wide=.3 + .6 * s, brow=lerp(.6, -.6, s), nod=.08 * (1 - s), tilt=.12 * math.sin(lt * 3), arms=(1.2, 1.72), blink=lt - .8)
        bpy.context.view_layer.update()
        h_ = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.02, -.06, .02))
        tip = Vector((2.5, -.3, 1.9)).lerp(h_ + Vector((.10, .0, .28)), g).lerp(Vector((2.7, -.2, 2.1)), o_)
        L.set(*Q.reach((3.0, .5, .4), (-.5, -.2, 1), tip, via=(tip.x + .5, -.2, tip.z + .45), hook=.5, under=(0, -.2, -1)))
        FN.location = h_ if o_ <= 0 else tip + Vector((-.10, 0, -.28))
        FN.rotation_euler = (-.10, .25 + .6 * o_, .30)
        w = .16 + .03 * math.sin(lt * 4)
        for E, i in LV:
            E.rotation_euler.y = (i - 3.5) * w
        cam((lerp(1.5, -.2, ease(u)), lerp(-2.8, -3.2, u), lerp(1.5, 1.2, u)), (lerp(.18, .16, u), 0, lerp(.92, .94, u)), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def qmark(n=70):
    """Points along an Arabic question mark, 2 units tall."""
    P = []
    for i in range(n - 8):
        k = i / (n - 9)
        if k < .72:
            a = lerp(.95 * PI + .15, -.62 * PI, k / .72)
            P.append((-.0 + .55 * math.cos(a), .95 + .52 * math.sin(a)))
        else:
            g = (k - .72) / .28
            P.append((lerp(-.20, 0, min(1, g * 2)), lerp(.47, -.18, g)))
    for i in range(8):
        a = 2 * PI * i / 8
        P.append((.09 * math.cos(a), -.55 + .09 * math.sin(a)))
    return [(-x, z) for x, z in P]


def s_open(S, T):
    """We do not know. The fish, who have heard the question, come together over Ziad's head and write it down."""
    mv, h = garden(seed=22, gap=1.6, fishes=False)
    z = A.ziad((-.85, -.1, 0), .20)
    q = random.Random(5)
    P = qmark(64)
    cols = (((1, .60, .05), (.02, .10, .35)), ((1, .30, .05), (1, .90, .7)), ((1, .78, .12), (.30, .08, .02)))
    FS, PR = [], []

    def wag(ch, i):
        tail = [c for c in ch if c.name.split(".")[0] == "ft"][0]
        return lambda t, sp=1.: setattr(tail, "rotation_euler", (0, 0, .55 * math.sin(t * 9 * sp + i)))
    for i, (x, zz) in enumerate(P):
        if i < 3:
            E = A.fish(None, *cols[i], .52, i)[0]
            PR.append(E)
            m = wag(E.children, i)
        else:
            E = clone(PR[i % 3])[0]
            m = wag(E.children, i)
        FS.append((E, m, Vector((.75 + .80 * x, 1.0, 1.42 + .80 * zz)), Vector((q.uniform(-5, 5), q.uniform(1.5, 5), q.uniform(.6, 3.6))), q.uniform(0, .5)))
    nw = len(T.lines[10]["words"])
    a = T.w(10, max(0, nw - 2)) - T.w(10) + .2

    def anim(t, lt, u):
        mv(t)
        for i, (E, m, p, s, dl) in enumerate(FS):
            k = ease(seg(lt, .1 + dl, a + .25 + .5 * dl))
            E.location = s.lerp(p, k) + Vector((.02 * math.sin(t * 3 + i), 0, .02 * math.sin(t * 2.3 + i * 2)))
            E.rotation_euler = (0, 0, lerp(PI if s.x < p.x else 0, .0, ease(seg(k, .7, 1))))
            m(t, 1.4)
        g = ease(seg(lt, .2, .6))
        hands(z, HANG, ((.42, -.38, 1.12, -.5, .7), (-.42, -.38, 1.12, -.5, .7)), g * (1 - ease(seg(lt, a - .3, a))) + 0)
        K.face(z, brows=.8, lids=.08, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .35, ease(seg(lt, a - .3, a))), pitch=-.12 * ease(seg(lt, a - .3, a)), blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-1.4, .4, ease(u)), lerp(-3.4, -4.4, u), lerp(1.0, 1.4, u)), (lerp(-.2, .05, u), .3, lerp(1.18, 1.26, u)), 26, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_sit(S, T):
    """From today, he says, he will never sit on a rock again. And he sits down. The rock gets up."""
    mv, h = garden(seed=24, gap=1.5)
    O = Q.Octo(.85)
    be, wp = lump(O)
    b = A.burghi(hat=False)
    rock((-1.7, .8, .1), .48, 4, 1)
    d = max(2.4, (T.dur - T.w(11) + .3) if hasattr(T, "dur") else 3.4)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, d * .52, d * .70))
        be(1 - .9 * k)
        w = max(0, lt - d * .64)
        x = .25 + .62 * w
        O.R.location = (x, .2, .02 + .05 * abs(math.sin(w * 8)))
        O.R.rotation_euler.z = lerp(0, .75, k)
        O.pose(t, look=(.4, .7), lid=lerp(1, .15, k), low=lerp(1, .35, k), squash=1 - .35 * k, tilt=.08, breath=.02, arms=TUCK if k < .05 else {i: dict(len=lerp(.42, .85, k), first=-.6, up=.15 * k, side=.25 * math.sin(w * 8 + i * 2.4)) for i in range(8)}, warp=wp)
        s = ease(seg(lt, d * .22, d * .40))
        top = lerp(.60, .60 * 1.02 + .10, k)
        place(b, lerp(-.45, x, s) if s < 1 else x, lerp(-.25, .16, s), top * .86 * s + .25 * math.sin(PI * s) + (O.R.location.z - .02), lerp(.25, .15, s) + .05 * math.sin(w * 8))
        f = seg(lt, d * .60, d * .72)
        C.act(t, T.amp(t, "B"), look=(.0, lerp(.1, -.9, f)), wide=f, brow=lerp(.7, -1, f), tilt=.10 * math.sin(w * 8), arms=(lerp(.4, 2.2, f), lerp(.4, 2.2, f)), blink=lt - d * .45)
        cam((lerp(-1.3, .9, ease(u)), lerp(-3.4, -4.1, u), lerp(.9, 1.5, u)), (lerp(.0, .55, ease(seg(u, .5, 1))), 0, lerp(.92, 1.0, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim
