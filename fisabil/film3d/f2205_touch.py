"""FILM 22, scene 5: the touch.

Lines: (a cloth slides) 0 B but this is not a skeleton! | 1 Z here is the marvel: the skin and the armour in their place, so we do not see the bones | 2 B as if it had slept yesterday | 3 Z and it has a strange secret: a land animal, found on the floor of an ancient sea! | 4 B does it swim in its armour? | 5 Z it would sink like a stone | 6 B so who carried it there? |
7 Z only it knows | 8 B then a small touch... to say hello | 9 Z do not touch it! (light; sucked into the eye) | 10 B we are falling!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(1, 1, "National Geographic"), (3, 3, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_cloth)), dict(t0=w(0) - .3, f=live(s_bones)), dict(t0=w(1) - .3, f=live(s_marvel)), dict(t0=w(2) - .3, f=live(s_yesterday)), dict(t0=w(3) - .3, f=live(s_sea)), dict(t0=w(4) - .3, f=live(s_swim)), dict(t0=w(5) - .3, f=live(s_sink)),
            dict(t0=w(6) - .3, f=live(s_carried)), dict(t0=w(7) - .3, f=live(s_knows)), dict(t0=w(8) - .3, f=live(s_touch)), dict(t0=w(9) - .3, f=live(s_dont)), dict(t0=e(9) + .1, f=live(s_eye)), dict(t0=w(10) - .3, f=live(s_fall))]


def hall(k=1., n=True, y=1.6):
    """The museum hall in the evening: a round room of dark green plaster and brass, a glass dome with the last sun, the sleeper on a round stage. Returns the sleeper."""
    K.world((.10, .13, .09), .4 * k)
    A.air("honey", .10 * k)
    fl = mat("ha_f", (.10, .060, .028), .18, coat=.9, bump=.15, bscale=6, col2=(.17, .11, .055), cscale=1.4)
    K.prim("cylinder", "ha", fl, None, loc=(0, 1, -.05), radius=9, depth=.1, vertices=90)
    for r in (2.9, 5.5):
        K.prim("torus", "ha", Y.BRASS(), None, loc=(0, 1.6, .0), major_radius=r, minor_radius=.02, major_segments=120)
    wl = mat("ha_w", (.050, .115, .075), .7, bump=.2, bscale=14)
    for i in range(-11, 12):
        a = i * .20
        x, yy = 7.2 * math.sin(a), 1 + 6.2 * math.cos(a)
        K.prim("cube", "ha", wl, None, loc=(x, yy, 2.8), rot=(0, 0, -a), scale=(.78, .08, 2.9), size=2)
        if i % 2:
            K.prim("cylinder", "ha", mat("ha_c", (.42, .30, .14), .5, bump=.3, bscale=10), None, loc=(x * .96, 1 + 5.9 * math.cos(a), 2.3), radius=.17, depth=4.6, vertices=40)
            K.prim("cube", "ha", Y.BRASS(), None, loc=(x * .96, 1 + 5.9 * math.cos(a), 4.6), rot=(0, 0, -a), scale=(.26, .24, .10), size=2, bevel=.03)
        else:
            K.prim("cube", "ha", K.pbr("ha_g", (1, .66, .28), .3, emit=(1, .56, .18), es=1.3 * k), None, loc=(x * .985, 1 + 6.09 * math.cos(a), 3.1), rot=(0, 0, -a), scale=(.34, .02, 1.0), size=2, bevel=.02)
            for z in (2.5, 3.1, 3.7):
                K.prim("cube", "ha", Y.WALN(), None, loc=(x * .98, 1 + 6.05 * math.cos(a), z), rot=(0, 0, -a), scale=(.36, .03, .02), size=2)
    K.prim("cylinder", "ha", Y.WALN(), None, loc=(0, y, .10), radius=2.55, depth=.2, vertices=100, bevel=.03)
    K.prim("torus", "ha", Y.BRASS(), None, loc=(0, y, .20), major_radius=2.55, minor_radius=.025, major_segments=120)
    for x, yy, e in ((-2.2, -1.4, 220), (2.4, -.6, 130)):
        s = K.light("SPOT", (x, yy, 4.6), e * k * 2.2, (1, .76, .42), .25, (-.3, y, .6))
        s.data.spot_size, s.data.spot_blend = .95, .6
    if not n:
        return None
    N = Y.Nodo((-.25, y, .20), -PI / 2, 1., kind="stone", front=True)
    N.set(0, lid=1.)
    return N


def s_cloth(S, T):
    """In the dark hall a great cloth slides off the stage like a wave; gold light; under it: row upon row of plates."""
    hall(1.)
    n, m = 110, 60
    vc = mat("cl_v", (.34, .045, .012), .75, bump=.2, bscale=60)
    vc.use_backface_culling = False
    CL = K.mesh("cl", np.zeros((n * m, 3)), [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], vc, None)
    U, V_ = np.meshgrid(np.linspace(-2.7, 2.7, n), np.linspace(-1.5, 1.5, m), indexing="ij")
    hx = np.interp(U, (-2.7, -2.2, -1.5, -.8, .2, 1.0, 1.4, 2.7), (.22, .55, .85, 1.35, 1.52, 1.45, .3, .22))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .92))
        s = 6.4 * k
        X = U + s
        H0 = np.interp(X, (-2.7, -2.2, -1.5, -.8, .2, 1.0, 1.5, 2.6, 2.8, 9), (.24, .60, .90, 1.40, 1.56, 1.50, .9, .24, .02, .02))
        drape = np.clip((np.abs(V_) - .55) / .95, 0, 1)
        Z = H0 * (1 - drape ** 1.4 * .95) + .05 * np.sin(X * 6 + V_ * 5 + lt * 3) * (.3 + drape) + .30 * np.exp(-((U + 2.7 - .6) / .6) ** 2) * math.sin(PI * k)
        Z = np.maximum(Z, .03 + .02 * np.sin(U * 9 + V_ * 7))
        P = np.stack([X, 1.6 + V_ * (1.02 + .04 * np.sin(U * 5)), Z], -1)
        CL.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        CL.data.update()
        cam((lerp(-3.0, -1.3, ease(u)), lerp(-3.2, -2.4, u), lerp(1.0, 1.7, u)), (lerp(.2, -.15, u), 1.6, lerp(.95, .85, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_bones(S, T):
    """But this is not a skeleton! Burghi holds a little plastic skeleton of a dinosaur beside it and compares; the toy falls apart in his claw."""
    hall(1.)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    SK = K.empty("sk", (0, 0, 0))
    bn = Y.CREAM()
    K.tube("sk", [(-.20, 0, .06), (-.10, 0, .10), (.02, 0, .10), (.14, 0, .05), (.24, 0, .0)], .012, bn, SK, [1, 1, 1, .7, .2])
    K.prim("uv_sphere", "sk", bn, SK, loc=(-.235, 0, .07), scale=(.052, .030, .034), segments=26, ring_count=18)
    K.prim("uv_sphere", "sk", Y.INK(), SK, loc=(-.24, -.026, .078), scale=(.011, .008, .011), segments=14, ring_count=10)
    RB = []
    for i in range(6):
        RB.append(K.tube("sk", [(-.09 + .03 * i, -.045 * math.sin(a), .055 + .045 * math.cos(a)) for a in np.linspace(-2.7, 2.7, 18)], .0055, bn, SK))
    for x in (-.07, .06):
        for q in (-1, 1):
            RB.append(K.tube("sk", [(x, q * .03, .07), (x - .02, q * .045, .0), (x + .01, q * .045, -.07), (x - .03, q * .045, -.075)], .008, bn, SK))
    A.key(1.3, (0, .2, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        k = seg(u, .55, .95)
        bu(T, t, lt, b, .35, -.15, -.30 + .05 * s, look=(-.45, .0), wide=lerp(.5, 1, k > 0), brow=.8, tilt=.05 * s, arms=(1.75, .9), blink=lt - .9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        SK.location, SK.rotation_euler = h + Vector((-.06, -.06, .02)), (0, .1 * s, .2)
        for i, o in enumerate(RB):
            f = max(0, k - .04 * i)
            o.location = (.06 * f * math.sin(i * 2.), -.05 * f, -1.5 * f * f * 1.6)
        cam((lerp(-1.1, .4, ease(u)), lerp(-1.9, -1.65, u), lerp(1.3, 1.4, u)), (lerp(.0, .15, u), .3, lerp(1.05, 1.08, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_marvel(S, T):
    """Here is the marvel: the skin and the armour in their place, so we do not see the bones. Ziad runs the beam of an old X-ray lamp over the flank: in its round picture there should be ribs, and there is only skin, scale by scale. The camera travels along the skin."""
    N = hall(.75)
    z = Y.ziad((0, 0, 0), 0)
    LA, L_ = Y.lamp(None, 1., 70)
    A.key(.9, (-1.2, .4, 1.1))

    def anim(t, lt, u):
        g = math.sin(lt * 2)
        k = ease(seg(u, .1, .9))
        z.location, z.rotation_euler = (lerp(-1.9, -.7, k), -.55, .0), (0, 0, PI - .45 + .25 * k)
        h = Vector((-.34, -.42, 1.28 + .02 * g))
        zi(T, t, z, (.30, -.44, 1.05, -.3, .3), (h.x, h.y, h.z, .1, .8), 1, yaw=-.55 + 0 * k, pitch=.12, brows=.8, blink=lt - 2.7)
        LA.location, LA.rotation_euler = z.matrix_basis @ (h + Vector((0, -.03, -.03))), (.04 * g, .05 * g, 0)
        cam((lerp(-2.9, .9, ease(u)), lerp(-1.6, -2.0, u), lerp(1.0, 1.75, u)), (lerp(-1.6, -.45, ease(u)), 1.0, lerp(.95, .98, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_yesterday(S, T):
    """As if it had slept yesterday. Burghi tucks a knitted blanket round the enormous neck and puts a nightcap on the head."""
    N = hall(.9)
    b = Y.burghi()
    BL = K.mesh("bl", *(lambda n, m: ([(-1.55 + .62 * i / (n - 1) + .02 * math.sin(j), 1.6 - .78 * math.cos(PI * j / (m - 1)) * (1.0 + .03 * math.sin(i)), .24 + .92 * math.sin(PI * j / (m - 1)) ** .7 + .03 * math.sin(j * .8 + i * .5)) for i in range(n) for j in range(m)], [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)]))(26, 60), mat("bl_k", (.50, .17, .02), .95, bump=1.4, bscale=70, col2=(.10, .24, .12), cscale=6))
    BL.modifiers.new("s", "SOLIDIFY").thickness = .03
    CP = K.empty("cp", (-2.02, 1.52, .92))
    CP.rotation_euler = (-.1, -.55, .1)
    cm = mat("cp_m", (.58, .32, .04), .9, bump=.8, bscale=50, col2=(.36, .13, .02), cscale=9)
    K.tube("cp", [(0, 0, 0), (0, 0, .13), (-.05, -.02, .26), (-.16, -.08, .30), (-.24, -.16, .18)], .17, cm, CP, [1, .85, .5, .25, .1])
    K.prim("torus", "cp", mat("cp_n", (.30, .11, .02), .95, bump=.8, bscale=50), CP, major_radius=.17, minor_radius=.035, major_segments=50)
    PB = K.prim("uv_sphere", "cp", mat("cp_n", (.30, .11, .02), .95, bump=.8, bscale=50), CP, loc=(-.25, -.17, .15), radius=.05, segments=20, ring_count=14)
    A.key(1.2, (-1.2, .3, 1.0))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        bu(T, t, lt, b, lerp(-.75, -.95, u), .45, -.75, look=(-.4, -.2), wide=.1, brow=.6, tilt=.08 + .03 * s, nod=.10, arms=(1.5 + .1 * s, 1.35), blink=lt - 1.1)
        PB.location.z = .15 + .012 * s
        cam((lerp(-3.0, -1.9, ease(u)), lerp(-1.6, -1.35, u), lerp(1.1, 1.4, u)), (lerp(-1.4, -1.25, u), 1.0, lerp(.92, .95, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sea(S, T):
    """And it has a strange secret: a land animal, found on the floor of an ancient sea! A slice of the earth stands in the hall like a cake: green land with ferns at the left, deep water at the right; the small sleeper lies far out, at the bottom of the sea, between shells. Ziad's finger walks from the land to it."""
    hall(.8, False)
    z = Y.ziad((0, 0, 0), 0)
    BX = K.empty("bx", (.35, .55, .92))
    K.prim("cube", "sb", Y.WALN(), None, loc=(.35, .55, .45), scale=(1.30, .42, .45), size=2, bevel=.03)
    n = 90
    X = np.linspace(-1.25, 1.25, n)
    top = lambda x: .06 + .50 * (1 - seg(x, -.55, .05)) + .03 * K.fbm(x * 3, 1, 2, 4)
    v, f = [], []
    for x in X:
        for y in (-.36, .36):
            v += [(x, y, 0), (x, y, top(x))]
    for i in range(n - 1):
        a, b_ = 4 * i, 4 * i + 4
        f += [(a, b_, b_ + 1, a + 1), (a + 2, a + 3, b_ + 3, b_ + 2), (a + 1, b_ + 1, b_ + 3, a + 3)]
    f += [(0, 1, 3, 2), (4 * n - 4, 4 * n - 2, 4 * n - 1, 4 * n - 3)]
    K.mesh("sb", v, f, mat("sb_e", (.30, .17, .065), .9, bump=.6, bscale=16, col2=(.18, .10, .04), cscale=5), BX, smooth=False)
    xs = [x for x in X if top(x) < .47]
    wa = K.pbr("sb_w", (.03, .30, .26), .04, coat=1., alpha=.20)
    v = [(x, y, zz) for x in xs for y in (-.355, .355) for zz in (top(x) + .001, .47)]
    f = []
    for i in range(len(xs) - 1):
        a, b_ = 4 * i, 4 * i + 4
        f += [(a, b_, b_ + 1, a + 1), (a + 2, a + 3, b_ + 3, b_ + 2), (a + 1, b_ + 1, b_ + 3, a + 3)]
    f += [(4 * len(xs) - 4, 4 * len(xs) - 2, 4 * len(xs) - 1, 4 * len(xs) - 3)]
    K.mesh("sb", v, f, wa, BX, smooth=False)
    q = random.Random(4)
    gr = mat("sb_g", (.12, .26, .04), .9)
    for i in range(70):
        x, y = q.uniform(-1.22, -.52), q.uniform(-.33, .33)
        K.prim("cone", "sb", gr, BX, loc=(x, y, top(x) + .05), radius1=q.uniform(.025, .05), radius2=.002, depth=q.uniform(.07, .16), vertices=9)
    N = Y.Nodo((.72, -.10, .015), -PI / 2 + .2, .135, kind="stone", front=True, par=BX)
    N.set(0, lid=1.)
    N.E.location.z = top(.72) - .01
    for i in range(16):
        x, y = q.uniform(.1, 1.2), q.uniform(-.32, .32)
        K.prim("cone", "sb", (Y.CREAM(), Y.COPPER(), Y.AMB())[i % 3], BX, loc=(x, y, top(x) + .015), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), radius1=.022, radius2=.002, depth=.05, vertices=12)
    AR = [K.prim("uv_sphere", "sb", K.pbr("sb_a", (1, .50, .08), .4, emit=(1, .42, .05), es=1.8), BX, loc=(0, 0, 0), radius=.017, segments=14, ring_count=10) for _ in range(12)]
    A.key(1.2, (.2, .1, 1.3))

    def anim(t, lt, u):
        g = math.sin(lt * 2.2)
        k = ease(seg(u, .30, .75))
        p = Vector((lerp(-.75, .72, k), -.10, lerp(.72, .58, k) + .10 * math.sin(PI * k)))
        z.location, z.rotation_euler = (lerp(-1.25, -.35, k), -.35, 0), (0, 0, PI / 2 - .25)
        h = z.matrix_basis.inverted() @ (BX.location + p + Vector((0, -.12, .10)))
        zi(T, t, z, (h.x, h.y, h.z, -.1, .8), (-.28, -.28, 1.06 + .02 * g, .3, .3), 1, yaw=.15, pitch=.20, brows=.9, blink=lt - 2.6)
        for i, o in enumerate(AR):
            f_ = i / 11
            o.location = (lerp(-.75, .72, f_), -.10, lerp(.62, .22, f_) + .22 * math.sin(PI * f_))
            o.scale = (1e-3 + 1. * (f_ < k),) * 3
        cam((lerp(-1.2, 1.25, ease(u)), lerp(-2.6, -2.1, u), lerp(1.75, 1.65, u)), (lerp(.0, .45, u), .3, lerp(1.18, 1.16, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def _deep(k=1.):
    """The sea of his thoughts: honey-green water."""
    return D.deep(k)


def s_swim(S, T):
    """Does it swim in its armour? His idea: the dragon with a swimming ring of rubber ducks' yellow paddles past, very elegant, with bubbles."""
    _deep(1.1)
    N = Y.Nodo((0, 2.6, .2), -PI / 2 - .25, .8, kind="live")
    RG = K.empty("rg", (0, -.10, .95), N.B)
    K.prim("torus", "rg", mat("rg_y", (.78, .40, .02), .3, coat=1.), RG, rot=(PI / 2, 0, 0), scale=(1.1, .95, 1), major_radius=.98, minor_radius=.20, major_segments=80, minor_segments=26)
    BB = Q.bubbles(70, seed=3) if hasattr(Q, "bubbles") else None
    K.light("AREA", (-2, -1, 4), 420, (1, .88, .60), 2., (0, 2.6, .6)).visible_glossy = False

    def anim(t, lt, u):
        N.E.location = (lerp(1.7, -1.1, u), 2.8, .35 + .12 * math.sin(lt * 2))
        N.E.rotation_euler = (.10 * math.sin(lt * 2 + 1), .06 * math.sin(lt * 1.6), -PI / 2 - .25)
        N.set(t, walk=lt * 1.6, look=(-.35, .05), jaw=.25, lid=.35)
        if callable(BB):
            BB(t)
        cam((lerp(-1.6, .1, ease(u)), lerp(-2.9, -2.4, u), lerp(.6, 1.3, u)), (lerp(.3, -.4, u), 2.6, lerp(.95, 1.05, u)), 22, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_sink(S, T):
    """It would sink like a stone. Ziad drops a tin knight into a glass tank: straight down; the lid of the pot follows."""
    hall(.85)
    z = Y.ziad((0, 0, 0), 0)
    K.prim("cube", "tk", Y.WALN(), None, loc=(.42, -.10, .42), scale=(.42, .30, .42), size=2, bevel=.03)
    gl = K.pbr("tk_g", (.80, .92, .72), .02, coat=1., alpha=.12)
    K.prim("cube", "tk", K.pbr("tk_w", (.05, .36, .30), .03, coat=1., alpha=.34), None, loc=(.42, -.10, 1.12), scale=(.33, .22, .27), size=2)
    K.prim("cube", "tk", gl, None, loc=(.42, -.10, 1.16), scale=(.35, .24, .32), size=2)
    for x in (-1, 1):
        for y in (-1, 1):
            K.prim("cube", "tk", Y.BRASS(), None, loc=(.42 + x * .35, -.10 + y * .24, 1.16), scale=(.012, .012, .33), size=2)
    KN = K.empty("kn", (0, 0, 0))
    tin = K.pbr("tn", (.62, .60, .50), .22, .9, coat=.4)
    K.prim("uv_sphere", "kn", tin, KN, loc=(0, 0, .115), radius=.034, segments=26, ring_count=18)
    K.prim("cube", "kn", Y.INK(), KN, loc=(0, -.031, .118), scale=(.022, .004, .005), size=2)
    K.prim("cone", "kn", tin, KN, loc=(0, 0, .045), radius1=.050, radius2=.026, depth=.10, vertices=26)
    for q in (-1, 1):
        K.prim("cylinder", "kn", tin, KN, loc=(q * .018, 0, -.04), radius=.013, depth=.09, vertices=16)
        K.tube("kn", [(q * .03, 0, .085), (q * .065, -.01, .05), (q * .07, -.03, .03)], .011, tin, KN)
    K.prim("cone", "kn", mat("y_ru", (.52, .085, .012), .35, coat=.7), KN, loc=(0, .01, .16), radius1=.012, radius2=.002, depth=.06, vertices=12)
    LD = Y.lid(None, .42)
    n = 46
    D_ = W.Dots(n, (.86, .92, .74), .4, "bb")
    r_ = np.random.default_rng(3)
    R_ = r_.random((n, 3))
    A.key(1.3, (.1, .0, 1.3))

    def anim(t, lt, u):
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-.38, .12, 0), (0, 0, .60)
        a = seg(u, .22, .40)
        b_ = seg(u, .45, .72)
        h = Vector((.40, -.42, lerp(1.62, 1.50, seg(u, .25, .35))))
        zi(T, t, z, (h.x, h.y, h.z, -.1, .8), (-.25, -.28, 1.05 + .02 * g, .3, .3), 1, yaw=.35, pitch=.16, brows=.8, blink=lt - 1.8)
        w = z.matrix_basis @ (h + Vector((.02, -.06, -.12)))
        KN.location = (lerp(w.x, .36, a), lerp(w.y, -.12, a), lerp(w.z, .93, a * a))
        KN.rotation_euler = (0, .5 * a, lt * 0)
        LD.location = (.55 + .05 * math.sin(9 * b_), -.10, lerp(2.4, .87, b_))
        LD.rotation_euler = (PI / 2 * seg(b_, .8, 1) + .3 * math.sin(8 * b_) * (1 - b_), .4 * math.sin(6 * b_) * (1 - b_), 0)
        f = (R_[:, 2] + lt * 1.1) % 1
        D_.set(np.column_stack([.36 + .16 * (R_[:, 0] - .5), -.12 + .1 * (R_[:, 1] - .5), .95 + .42 * f]), .007 * (.5 + R_[:, 0]) * (a > .5) + 1e-5)
        cam((lerp(-.7, .75, ease(u)), lerp(-1.9, -1.6, u), lerp(1.55, 1.35, u)), (lerp(.05, .2, u), .0, lerp(1.28, 1.20, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_carried(S, T):
    """So who carried it there? Burghi's suspects, cut from tin, hang from strings and turn in his lamp: a whale with a tray, a giant bird, a removal man; their shadows swing over the sleeper."""
    hall(.55)
    b = Y.burghi()
    tn = [mat("su0", (.10, .24, .15), .4, .3, coat=.5), mat("su1", (.55, .26, .03), .4, .3, coat=.5), mat("su2", (.42, .10, .02), .4, .3, coat=.5)]
    SH = [
        [(-.40, 0), (-.30, .14), (-.05, .20), (.18, .12), (.34, .06), (.44, .18), (.47, .04), (.40, -.04), (.20, -.08), (0, -.13), (-.25, -.12)],
        [(0, -.06), (.08, .05), (.24, .20), (.48, .24), (.30, .06), (.12, -.05), (.10, -.20), (0, -.13), (-.10, -.20), (-.12, -.05), (-.30, .06), (-.48, .24), (-.24, .20), (-.08, .05)],
        [(-.10, -.30), (-.02, -.30), (0, -.08), (.03, -.30), (.11, -.30), (.09, .05), (.26, .12), (.26, .20), (.08, .15), (.06, .20), (.08, .29), (0, .34), (-.08, .29), (-.06, .20), (-.12, .14), (-.24, .02), (-.18, -.03), (-.10, .04)]]
    HG = []
    for i, P in enumerate(SH):
        e = K.empty("su", (-.85 + .85 * i, .25, 2.55))
        K.tube("su", [(0, 0, 0), (0, 0, 2.)], .006, Y.STEEL(), e)
        n = len(P)
        o = K.mesh("su", [(x, y, z_ - .22) for y in (-.012, .012) for x, z_ in P], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], tn[i], e, smooth=False)
        HG.append(e)
    LA, L_ = Y.lamp(None, .9, 150)
    A.key(1., (0, -.2, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, .05, -.55, .10 * s, look=(.7 * s, .8), wide=.6, brow=.7, tilt=.08 * s, nod=-.10, arms=(1.2, 1.9), blink=lt - 1.)
        bpy.context.view_layer.update()
        LA.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.04, -.02))
        for i, e in enumerate(HG):
            e.rotation_euler = (.05 * math.sin(lt * 1.7 + i), .13 * math.sin(lt * 2.1 + 1.7 * i), .55 * math.sin(lt * 1.2 + 2 * i))
        cam((lerp(-1.0, .6, ease(u)), lerp(-2.9, -2.6, u), lerp(.9, 1.1, u)), (.02, .1, lerp(1.45, 1.55, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_knows(S, T):
    """Only it knows. Ziad in profile, face to face with the stone face; the sun goes; the light on the closed eye is the last."""
    N = hall(.42)
    z = Y.ziad((0, 0, 0), 0)
    sp = K.light("SPOT", (-2.7, -.4, 2.0), 170, (1, .66, .28), .05, (-1.95, 1.40, .72))
    sp.data.spot_size = .30
    A.key(.6, (-2.4, .4, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (-2.95, .45, -.34), (0, 0, PI - .85)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.20, -.36, 1.02 + .01 * g, .3, .5), 1, yaw=.12, pitch=.10, brows=.5, blink=lt - 1.6)
        sp.data.energy = 170 * lerp(1, .55, u)
        cam((lerp(-1.4, -1.8, ease(u)), lerp(-1.25, -.75, u), lerp(1.25, 1.05, u)), (lerp(-2.35, -2.25, u), 1.1, lerp(.92, .88, u)), 27, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_touch(S, T):
    """Then a small touch... to say hello. One little claw comes, stops, trembles, comes again towards the stone nose; from the plate a grain of gold light rises."""
    N = hall(.55)
    b = Y.burghi()
    gl = K.light("POINT", (-2.62, 1.35, .62), 0, (1, .62, .16), .04)
    n = 90
    D_ = W.Dots(n, (1, .55, .12), 1.8, "go")
    r_ = np.random.default_rng(5).random((n, 4))
    A.key(.8, (-2.6, .6, .9))

    def anim(t, lt, u):
        k = lerp(0, .55, ease(seg(u, .05, .30))) - .15 * seg(u, .35, .42) + .60 * ease(seg(u, .55, .95))
        tr = .008 * math.sin(lt * 34)
        bu(T, t, lt, b, lerp(-3.55, -3.28, k), .85, .85, look=(.45, -.45), wide=.7, brow=1., tilt=.10, nod=.10, arms=(.8, 1.25 + tr * 4), blink=lt - 1.4)
        gl.data.energy = 26 * k * k
        f = (r_[:, 3] + lt * .5) % 1
        a = 6.28 * r_[:, 0] + 2 * lt
        D_.set(np.column_stack([-2.62 + (.10 + .16 * f) * np.cos(a), 1.42 + (.08 + .1 * f) * np.sin(a), .52 + .7 * f]), .0042 * k * np.sin(PI * f) + 1e-5)
        cam((lerp(-2.2, -2.5, ease(u)), lerp(-1.0, -.6, u), lerp(1.2, 1.0, u)), (lerp(-2.85, -2.80, u), 1.1, lerp(.88, .82, u)), 26, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_dont(S, T):
    """Do not touch it! Ziad throws himself forward, arms out; too late: all plates of the sleeper glow at the seams, wind tears at his scarf."""
    N = hall(.5)
    z = Y.ziad((0, 0, 0), 0)
    L1 = K.light("POINT", (-.4, .6, 1.2), 0, (1, .66, .18), .5)
    n = 500
    D_ = W.Dots(n, (1, .55, .12), 2.4, "go")
    r_ = np.random.default_rng(6).random((n, 4))
    A.key(1., (0, -.6, 1.3))

    def anim(t, lt, u):
        k = seg(u, .25, .7)
        s = math.sin(lt * 12)
        z.location, z.rotation_euler = (lerp(.9, .35, ease(u)), lerp(-1.1, -.8, u), 0), (.0, lerp(0, -.12, ease(u)), -.55)
        zi(T, t, z, (.30, lerp(-.40, -.62, ease(u)), 1.42 + .02 * s, -.2, .8), (-.30, lerp(-.40, -.62, ease(u)), 1.36 - .02 * s, .2, .8), 1, yaw=-.1, pitch=.02, brows=1., blink=9)
        L1.data.energy = 520 * k * k
        f = (r_[:, 3] + lt * .9) % 1
        a = 6.28 * r_[:, 0] + 3.5 * lt + 3 * f
        rr = 2.3 * (1 - f) + .1
        D_.set(np.column_stack([-1.9 + rr * np.cos(a), 1.3 + rr * .8 * np.sin(a), .8 + 1.2 * (r_[:, 1] - .3) * (1 - f)]), .009 * k * np.sin(PI * f) + 1e-5)
        q = .015 * k * math.sin(lt * 44)
        cam((lerp(.75, -.35, ease(u)), lerp(-3.2, -2.8, u), lerp(1.2, 1.05, u) + q), (lerp(.2, -.15, u), .1, 1.16 + q), 24, roll=lerp(-.09, .07, u) + q)
        return {}
    return anim


def s_eye(S, T):
    """Light; the lid of stone lifts a finger's width; behind it amber, deep as a well; sucked in, turning, pans fly past; into the pupil."""
    N = hall(.42)
    N.set(0, lid=1.)
    bpy.context.view_layer.update()
    p = N.eye(1)
    p2 = N.eye(-1)
    if p2.y < p.y:
        p = p2
    c = bpy.data.objects.new("x", None)
    n = 600
    D_ = W.Dots(n, (1, .55, .12), 2.6, "go")
    r_ = np.random.default_rng(8).random((n, 4))
    PN = []
    for i in range(5):
        e = Y.lid(None, .16) if i % 2 else Y.spoon(None, .30)
        PN.append(e)
    L1 = K.light("POINT", (p.x - .25, p.y - .5, p.z + .25), 20, (1, .66, .20), .05)

    def anim(t, lt, u):
        k = ease(seg(u, .12, .55))
        N.set(t, lid=1 - .95 * k, breathe=0)
        L1.data.energy = lerp(12, 34, k)
        d = lerp(1.25, .02, seg(u, 0, 1) ** 1.7)
        f = (r_[:, 3] + lt * .9) % 1
        a = 6.28 * r_[:, 0] + 3 * lt + 4 * f
        rr = (.62 * (1 - f) + .01) * (.4 + r_[:, 1])
        D_.set(np.column_stack([p.x + rr * np.cos(a), p.y - 1.3 * (1 - f) * r_[:, 2] - .03, p.z + rr * np.sin(a)]), .0042 * np.sin(PI * f) + 1e-5)
        for i, e in enumerate(PN):
            g = (i / 5 + lt * .62) % 1
            b_ = i * 1.4 + 3 * lt
            e.location = (p.x + .40 * (1 - g) * math.cos(b_), p.y - .95 * (1 - g) - .02, p.z + .40 * (1 - g) * math.sin(b_))
            e.rotation_euler = (3 * lt + i, 2 * lt, i)
            e.scale = ((1 - g) ** 1.2 * (.16 if i % 2 else .30) + 1e-3,) * 3
        cam((p.x + .10 * (1 - u), p.y - d - .05, p.z + .06 * (1 - u)), (p.x, p.y, p.z), lerp(30, 24, u), roll=2.6 * u ** 2.2)
        return {}
    return anim


def s_fall(S, T):
    """We are falling! A shaft of layers of the earth, gold and brown and green; Ziad and Burghi fall in slow somersaults; pans, spoon, lid, a slipper with them; shells and bones shoot past."""
    K.world((.30, .20, .08), .55)
    A.air("honey", .25)
    q = random.Random(5)
    PAL = [(.42, .24, .07), (.24, .13, .045), (.56, .36, .12), (.12, .20, .09), (.34, .11, .03), (.62, .50, .26)]
    RG = []
    for i in range(14):
        a = np.linspace(0, 2 * PI, 61)[:-1]
        v = []
        for zz in (0, .5, 1.):
            for g in a:
                r = 2.7 + .35 * K.fbm(math.cos(g) * 2 + i * 3, math.sin(g) * 2, zz * 2 + i, 4)
                v.append((r * math.cos(g), r * math.sin(g), zz * 1.02))
        o = K.mesh("ly", v, [(j * 60 + k, (j + 1) * 60 + k, (j + 1) * 60 + (k + 1) % 60, j * 60 + (k + 1) % 60) for j in range(2) for k in range(60)], mat("ly%d" % (i % 6), PAL[i % 6], .9, bump=1., bscale=8, col2=tuple(.55 * c for c in PAL[i % 6]), cscale=3), None)
        for j in range(7):
            g = q.uniform(0, 6.28)
            c = (2.55 * math.cos(g), 2.55 * math.sin(g), q.uniform(.1, .9))
            if j % 2:
                K.tube("sh", [(c[0] + .16 * (1 - f) * math.cos(12 * f) * -math.sin(g), c[1] + .16 * (1 - f) * math.cos(12 * f) * math.cos(g), c[2] + .16 * (1 - f) * math.sin(12 * f)) for f in np.linspace(0, .95, 40)], .040, Y.CREAM(), o, [1.2, .8, .2])
            else:
                h = Vector((-math.sin(g), math.cos(g), q.uniform(-.8, .8))).normalized() * .22
                K.tube("sh", [Vector(c) - h, Vector(c) + h], .035, Y.HORN(), o)
                for s in (-1, 1):
                    K.prim("uv_sphere", "sh", Y.HORN(), o, loc=Vector(c) + h * s, radius=.062, segments=16, ring_count=10)
        RG.append(o)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    PC = [Y.lid(None, .9), Y.spoon(None, .9), Y.lid(None, .6), Y.spoon(None, .7)]
    K.light("AREA", (0, -1.2, 6), 420, (1, .80, .42), 2., (0, 0, 0)).visible_glossy = False
    K.light("AREA", (-1.5, -2.2, -.5), 130, (1, .70, .34), 1.5, (0, 0, .5)).visible_glossy = False

    def anim(t, lt, u):
        for i, o in enumerate(RG):
            o.location.z = (i * 1.02 + lt * 5.5) % 14.28 - 9
        s = math.sin(lt * 2.2)
        z.location, z.rotation_euler = (-.78, .35 + .1 * s, -.35 + .10 * s), (-.95 + .2 * s, .35, .5)
        zi(T, t, z, (.52, -.22, 1.62 + .06 * s, 0, 0), (-.52, -.22, 1.62 - .06 * s, 0, 0), 1, yaw=.2, pitch=-.2, brows=1., blink=9)
        bu(T, t, lt, b, .62, .05, .15 * s, z=-.25 - .10 * s, look=(-.2, .2), wide=1., brow=1, tilt=.55 + .25 * s, nod=-.10, arms=(2.5 + .3 * math.sin(lt * 9), 2.5 - .3 * math.sin(lt * 9)), blink=9)
        for i, e in enumerate(PC):
            a = i * 1.7 + lt * .8
            e.location = (1.35 * math.cos(a), .5 + .9 * math.sin(a), .5 + .7 * math.sin(lt * .9 + 2 * i))
            e.rotation_euler = (lt * 2 + i, lt * 1.3, i)
        cam((lerp(-.6, .5, ease(u)), lerp(-2.45, -2.2, u), lerp(1.7, .9, u)), (0, .2, lerp(.45, .60, u)), 19, roll=lerp(-.25, .30, u))
        return {}
    return anim
