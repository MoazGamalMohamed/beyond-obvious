"""FILM 13, scene 3: a guest who is longer than the club.

Lines: 0 B Ziad, who put this wall here? | 1 Z this is no wall. This is a whale | 2 B your card, please! | 3 Z his card is in his neck. Here, under the skin | (metal glints) 4 B what is this? A piece of iron? |
5 Z the head of an old spear. It was made more than a hundred years ago | 6 B so the hunter died... and the whale stayed! | 7 Z he carried the spear in his neck for more than a century | 8 B and I cry about a little thorn! |
9 Z and this whale may live for more than two hundred years | 10 B come in, sir! But... only with your eye! The rest of you does not fit in!
"""
import math

try:
    import bpy
    import cast as C
    import club as Q
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import villa as V
    from club import bu, zi
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(5, 7, "Mongabay, 2007"), (9, 9, "Ocean Conservancy")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_wall)), dict(t0=w(1) - .3, f=live(s_whale)), dict(t0=w(2) - .3, f=live(s_card)), dict(t0=w(3) - .3, f=live(s_neck)), dict(t0=T.we(3) + .3, f=live(s_iron)), dict(t0=w(5) - .3, f=live(s_old)),
            dict(t0=w(6) - .3, f=live(s_stayed)), dict(t0=w(7) - .3, f=live(s_century)), dict(t0=w(8) - .3, f=live(s_thorn)), dict(t0=w(9) - .3, f=live(s_years)), dict(t0=w(10) - .3, f=live(s_come)), dict(t0=w(10, 3) - .3, f=live(s_eye))]


def deep(k=1., seed=6., rocks=6):
    return Q.seabed(k, seed, rocks=rocks, col=(.28, .27, .17))


def s_wall(S, T):
    """Who put this wall here? Burghi rolls backwards along the carpet, giving orders, and bumps with his hat into something dark; he knocks on it: it is warm. The wall goes on to the left, to the right, up, out of the picture."""
    bb = deep()
    W_ = Q.WhaleFace((-3.2, 2.7, 0), 1.15)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        W_.set(open_=0)
        k = ease(seg(u, .0, .28))
        q = math.sin(PI * seg(u, .26, .40))
        bu(T, t, lt, b, .4, lerp(-1.6, .55, k) - .18 * q, lerp(.1, 2.5, ease(seg(u, .36, .55))), look=(.2, .9 * seg(u, .4, .6)), wide=.3 + .7 * q, brow=-.5, nod=.2 * q, arms=(.5, lerp(.6, 1.9 + .25 * math.sin(lt * 16) * seg(u, .55, .6), seg(u, .45, .6))), blink=lt - .4)
        cam((lerp(1.7, 2.6, u), lerp(-3.4, -5.6, ease(u)), lerp(1.0, 1.7, u)), (lerp(.3, -.2, u), .6, lerp(1.1, 1.8, u)), 25, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_whale(S, T):
    """This is no wall. This is a whale. In the dark skin a fold as long as a boat opens: a wet brown eye as big as Ziad's chest; it looks down at him."""
    bb = deep(.95, 8.)
    W_ = Q.WhaleFace((0, 2.5, 0))
    z = Q.ziad((-1.05, .1, 0), .8)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .25, .75))
        W_.set((-.7 * k, -.35 * k), k)
        zi(T, t, z, (.44, -.28, 1.30, -.5, .3), None, ease(seg(lt, .1, .5)), brows=.8, yaw=.3, pitch=-.08, blink=lt - 1.)
        cam((lerp(-.9, .5, u), lerp(-4.6, -3.4, ease(u)), lerp(1.2, 1.45, u)), (lerp(-.5, -.25, u), 1.2, 1.5), 26, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_card(S, T):
    """Your card, please! Seen from inside the eye, so to say: the doorman tiny, upside down in the big dark pupil, his claw held out."""
    bb = deep(1.05, 3.)
    W_ = Q.WhaleFace((0, 2.2, 0), 1.7)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        W_.set((-.55 + .1 * math.sin(lt), -.8), .9 - .85 * (0 < lt - 1.1 < .16))
        bu(T, t, lt, b, -.95, -.35, 2.3, look=(.4, .9), brow=-.8, wide=.2, arms=(.4, 1.55 + .2 * math.sin(lt * 9)), nod=-.15, blink=lt - .4)
        cam((lerp(-2.5, -1.9, u), lerp(-2.9, -2.6, u), lerp(.8, 1.0, u)), (lerp(-.55, -.45, u), 1.0, lerp(1.55, 1.7, u)), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_neck(S, T):
    """His card is in his neck. Here, under the skin. Ziad swims with a lantern along the endless side, past folds and scars, to a round scar with iron in it."""
    bb = deep(.55, 5.)
    W_ = Q.WhaleFace((0, 2.4, 0), 1.2, (2.6, 1.35))
    z = Q.ziad((0, .1, .35), .4)
    LN = K.empty("ltn", (0, 0, 0))
    V.lathe("ltn", [(.05, -.10), (.075, -.08), (.075, .08), (.05, .10), (.02, .13)], Q.LAMP(3.), LN, n=30)
    K.prim("torus", "ltn", Q.GOLD(), LN, loc=(0, 0, .18), rot=(PI / 2, 0, 0), major_radius=.05, minor_radius=.007, major_segments=30)
    for q in (-.09, .10):
        K.prim("cylinder", "ltn", Q.GOLD(), LN, loc=(0, 0, q), radius=.082, depth=.025, vertices=30)
    L = K.light("POINT", (0, 0, 0), 55, (1, .70, .36), .1, None, LN)
    L.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        W_.set((.8, 0), .6)
        k = ease(u)
        x = lerp(.1, 2.2, k)
        z.location = (x, .1, .35 + .06 * math.sin(lt * 2.4))
        z.rotation_euler.z = .55
        zi(T, t, z, (.52, -.30, 1.52, -1.0, .6), (-.30, -.19, .98, 1.05, .35), 1., brows=.4, yaw=.3, blink=lt - .8)
        LN.location = (x + .62, .05, 1.88 + .06 * math.sin(lt * 2.4))
        cam((x + lerp(-1.6, .1, k), lerp(-3.6, -3.0, u), lerp(1.4, 1.75, u)), (x + lerp(.1, .55, k), .8, 1.62), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_iron(S, T):
    """The lens glides over the scar: rust, a broken point, a maker's mark; it glints. What is this? A piece of iron? His nose is nearly on it."""
    bb = deep(1., 4.)
    W_ = Q.WhaleFace((0, 2.0, 0), 2.6, (.55, .55))
    W_.H.scale = (.75,) * 3
    b = Q.burghi()
    L = Q.lens(None, 2.4)
    SP = K.light("SPOT", (.6, -3.0, 2.8), 420, (1, .82, .55), .1, (1.45, -1.2, 1.45), None, 30)
    SP.visible_glossy = True

    def anim(t, lt, u):
        bb(t)
        W_.set((1, 0), .7)
        k = ease(seg(u, .05, .4))
        L.location, L.rotation_euler = (lerp(3.2, 1.62, k), -2.55, 1.50 + .02 * math.sin(lt * 3)), (0, -.35, 0)
        bu(T, t, lt, b, lerp(-.2, .55, ease(seg(u, .3, .6))), -2.55, 1.6, look=(.6, .2), wide=1., brow=-.3, nod=.12, arms=(.5, 1.5), blink=lt - 2.3)
        cam((lerp(.9, .9, u), lerp(-6.4, -5.6, u), lerp(1.6, 1.4, u)), (lerp(1.5, 1.12, ease(seg(u, .3, .7))), -2., 1.38), 28, roll=lerp(-.06, .03, u))
        return {}
    return anim


def boat(par=None):
    """A small dark whaling boat with a lamp."""
    E = K.empty("bt", (0, 0, 0), par)
    n, m = 40, 14
    v = []
    for j in range(m):
        q = j / (m - 1) * PI - PI / 2
        for i in range(n):
            s = -1 + 2 * i / (n - 1)
            w = .42 * (1 - abs(s) ** 2.6)
            v.append((1.9 * s, w * math.sin(q), -.36 * (1 - .5 * s * s) * math.cos(q) + .20 * s ** 4))
    o = K.mesh("bt", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("btw", (.12, .05, .02), .7, bump=.5, bscale=12, col2=(.20, .09, .035), cscale=3), E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .04
    return E


def s_old(S, T):
    """The head of an old spear, made more than a hundred years ago. From below we see the surface of an old sea: the bottom of a rowing boat, a lamp; a point of iron comes down through the light, slower and slower, and leaves a string of pearls."""
    K.world((.02, .10, .085), 1)
    H_.gradient((0, 30, -24), (190, 80), [(0, (.004, .05, .045)), (.4, (.02, .20, .16)), (.7, (.20, .60, .42)), (1, (.85, .80, .42))], 1.)
    sf = K.terrain("srf", K.pbr("srf", (.10, .55, .42), .08, coat=1., bump=.5, bscale=2.5, emit=(.35, .85, .55), es=.35), (60, 60), 90, lambda x, y: .10 * math.sin(x * 1.3 + y * .6) + .12 * K.fbm(x * .4, y * .4, 0, 3))
    sf.location = (0, 10, 4.2)
    B = boat()
    B.location, B.scale = (-.5, 2.0, 4.2), (1.2,) * 3
    K.light("POINT", (.9, 2.0, 4.0), 120, (1, .7, .3), .2).visible_glossy = False
    K.light("AREA", (0, 1, 6), 700, (.7, 1, .75), 5, (0, 1, 0)).visible_glossy = False
    K.light("AREA", (-3, -4, 1), 120, (1, .8, .5), 2, (0, 0, 1.6)).visible_glossy = False
    H = K.empty("sp", (0, 0, 0))
    ir = K.pbr("ir2", (.36, .32, .26), .3, .9, bump=.3, bscale=30)
    K.prim("cone", "sp", ir, H, loc=(0, 0, -.30), rot=(PI, 0, 0), radius1=.07, radius2=.002, depth=.34, vertices=30)
    for s in (-1, 1):
        K.tube("sp", [(s * .05, 0, -.18), (s * .12, 0, -.10), (s * .17, 0, .02)], .022, ir, H, [1.2, .9, .1])
    K.prim("cylinder", "sp", ir, H, loc=(0, 0, .15), radius=.035, depth=.6, vertices=24)
    K.prim("cylinder", "sp", R.WOOD(), H, loc=(0, 0, 1.1), radius=.045, depth=1.4, vertices=24)
    D = W.Dots(140, (.75, 1, .85), .5, "pb")
    q = np.random.default_rng(2)
    P, r = q.normal(0, 1, (140, 3)), q.uniform(.01, .035, 140)
    n = V.digits("1890", Q.NUM(), .42, .05, .008, None, (0, 0, 0))

    def anim(t, lt, u):
        k = 1 - (1 - u) ** 2.2
        z_ = lerp(3.6, 1.05, k)
        H.location, H.rotation_euler = (lerp(-.4, .35, k), 0, z_), (0, -.28 + .05 * math.sin(lt * 2), lt * .5)
        a = np.linspace(0, 1, 140)
        D.set(np.stack([lerp(-.4, .35, k) - a * .7 + .06 * P[:, 0], .06 * P[:, 1], z_ + .3 + a * 3.2 + .1 * np.sin(lt * 3 + a * 20)], 1), r)
        g = ease(seg(u, .45, .7))
        n.location, n.scale = (1.0, -.1, 1.55), (max(1e-3, g),) * 3
        cam((lerp(-1.6, .9, u), lerp(-4.0, -3.4, u), lerp(1.6, .7, u)), (lerp(-.2, .5, u), 0, lerp(3.0, 1.55, k)), 24, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_stayed(S, T):
    """So the hunter died... and the whale stayed! A row of old photographs in brass frames: a moustached hunter in each, paler and paler, the last frame is empty; in the window behind them, unchanged, the eye goes by."""
    bb = Q.hall(.95, 3.0, xs=(-3.6, 3.6))
    b = Q.burghi()
    P = []
    for i in range(4):
        E = K.empty("ph", (-1.35 + .62 * i, .55, 1.65 - .02 * (i % 2)))
        Q.box((0, .02, 0), (.27, .02, .36), Q.GOLD(), E, bev=.012)
        Q.box((0, -.004, 0), (.225, .004, .315), Q.mat("sep%d" % i, tuple(lerp(a, c, i / 3) for a, c in zip((.40, .23, .09), (.74, .62, .40))), .8), E, bev=0)
        if i < 3:
            g = Q.mat("mn%d" % i, tuple(lerp(a, c, i / 2.6) for a, c in zip((.06, .03, .012), (.70, .58, .37))), .8)
            for kind, loc, sc in (("uv_sphere", (0, -.012, .07), (.085, .010, .105)), ("uv_sphere", (0, -.012, -.21), (.17, .010, .16)), ("cylinder", (0, -.012, .165), None)):
                if sc:
                    K.prim(kind, "mn", g, E, loc=loc, scale=sc, segments=30, ring_count=20)
                else:
                    Q.box((0, -.012, .17), (.10, .008, .035), g, E, bev=.01)
                    Q.box((0, -.014, .135), (.145, .008, .010), g, E, bev=.004)
            K.tube("mn", [(-.07, -.026, .02), (-.03, -.030, .045), (0, -.030, .035), (.03, -.030, .045), (.07, -.026, .02)], .012, Q.BLACK() if i == 0 else g, E, [.3, 1, .8, 1, .3])
        P.append(E)
    EY = Q.eyeball(None, (1.55, 1.2, 1.65), .42, (.20, .10, .03))
    sk = K.pbr("whl", (.030, .042, .042), .4, coat=.4, bump=.6, bscale=9)
    K.prim("torus", "ws", sk, None, loc=(1.55, 1.15, 1.65), rot=(PI / 2, 0, 0), scale=(1.15, .95, 1), major_radius=.56, minor_radius=.20, major_segments=80, minor_segments=30)

    def anim(t, lt, u):
        bb(t)
        for i, E in enumerate(P):
            E.rotation_euler.y = .05 * math.sin(lt * 2 + i)
        EY.rotation_euler = (.25, 0, lerp(-.7, .1, u))
        bu(T, t, lt, b, lerp(-1.5, .55, ease(u)), -.35, .2, look=(lerp(-.6, .9, u), .7), wide=.7, brow=lerp(-.8, .7, seg(u, .5, .7)), arms=(.6, lerp(.6, 2.2, seg(u, .5, .7))), blink=lt - .9)
        cam((lerp(-1.1, .55, ease(u)), lerp(-3.0, -3.5, u), 1.45), (lerp(-.95, .35, ease(u)), 0, 1.45), 26, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_century(S, T):
    """He carried the spear in his neck for more than a century. The whale, whole at last, far and huge over a dark plain, glides through a hundred turning calendar leaves; a small glint in his neck."""
    bb = Q.seabed(.7, 9., rocks=8, far=60)
    E = K.empty("wb", (0, 9, 3.2))
    n, m = 90, 40
    s = np.linspace(0, 1, n)
    wd = np.interp(s, [0, .03, .1, .22, .38, .55, .75, .90, 1], [.05, .45, .95, 1.35, 1.5, 1.35, .75, .26, .10])
    zc = np.interp(s, [0, .1, .25, .5, 1], [-.35, .15, .25, .0, .1])
    v = []
    for i in range(n):
        for j in range(m):
            a = 2 * PI * j / m
            v.append((-5.2 + 10.4 * s[i], wd[i] * .9 * math.cos(a), zc[i] + wd[i] * math.sin(a) * (1 if math.sin(a) > 0 else .9)))
    mt = TB.painted("wbs", .5, 0, 9, 0)
    o = K.mesh("wbd", v, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)], mt, E)
    TB.paint(o, lambda c, nn: (*TB.mix((.030, .045, .046), (.62, .58, .44), seg(-c.z - .15 - .06 * (c.x + 4), 0, .15) * seg(-c.x, 2.2, 3.0)), .5))
    dk = K.pbr("wbf", (.028, .040, .042), .5)
    F = []
    for s_ in (-1, 1):
        f = K.empty("wf", (-2.2, s_ * 1.15, -.7), E)
        K.prim("uv_sphere", "wf", dk, f, loc=(.35, s_ * .55, -.15), rot=(0, 0, s_ * .9), scale=(.85, .30, .07), segments=40, ring_count=20)
        F.append((f, s_))
    TL = K.empty("wt", (5.1, 0, .1), E)
    for s_ in (-1, 1):
        K.prim("uv_sphere", "wt", dk, TL, loc=(.45, s_ * .85, 0), rot=(0, 0, -s_ * .55), scale=(.42, 1.05, .06), segments=40, ring_count=20)
    K.prim("uv_sphere", "we", Q.mat("c_shn2", (1, .8, .5), .3, emit=(1, .7, .3), es=1.2), E, loc=(-3.55, -1.02, .05), radius=.05, segments=20, ring_count=12)
    GL = K.prim("uv_sphere", "wg", Q.mat("c_gln", (1, .9, .6), .3, emit=(1, .85, .5), es=8.), E, loc=(-2.1, -1.28, .75), radius=.05, segments=20, ring_count=12)
    K.light("AREA", (0, 5, 10), 1500, (.55, 1, .78), 6, (0, 9, 3)).visible_glossy = False
    K.light("AREA", (-6, 1, 4), 650, (1, .75, .42), 3, (-2, 9, 3)).visible_glossy = False
    q = np.random.default_rng(7)
    L = []
    pm = Q.mat("clp", (.92, .82, .56), .8)
    for i in range(46):
        c = Q.box((0, 0, 0), (.17, .004, .22), pm, None, bev=0)
        h = Q.box((0, -.006, .17), (.17, .003, .045), Q.VELV(), c, bev=0)
        L.append((c, q.uniform(-7, 7), q.uniform(3.5, 7.5), q.uniform(.3, 5.4), q.uniform(0, 6)))

    def anim(t, lt, u):
        bb(t)
        E.location.x = lerp(2.4, -1.6, u)
        E.rotation_euler = (.04 * math.sin(lt), .05 * math.sin(lt * .9), .06)
        TL.rotation_euler.y = .35 * math.sin(lt * 1.6)
        for f, s_ in F:
            f.rotation_euler.x = s_ * .2 * math.sin(lt * 1.4)
        GL.scale = (.6 + 1.4 * max(0, math.sin(lt * 3.2)) ** 8,) * 3
        for o_, x, y, z, p in L:
            o_.location = ((x + lt * 1.5 + 7) % 14 - 7, y, z + .2 * math.sin(lt * 1.3 + p))
            o_.rotation_euler = (lt * 1.6 + p, .4 * math.sin(lt + p), lt * 1.1 + p)
        cam((lerp(1.0, -1.2, u), lerp(-2.6, -1.8, u), lerp(.9, 1.7, u)), (lerp(.4, -1.4, u), 9, 3.0), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_thorn(S, T):
    """And I cry about a little thorn! Burghi with a huge white bandage round one claw tip; he shows it to the giant eye; the eye rolls."""
    bb = deep(1., 2.)
    W_ = Q.WhaleFace((.9, 2.2, 0), 1.1)
    b = Q.burghi()
    a = bpy.data.objects["b_arm.1"]
    bd = K.prim("uv_sphere", "bd", Q.mat("bnd", (.92, .86, .70), .9, bump=.8, bscale=25), None, radius=.17, segments=40, ring_count=26)
    for i in range(4):
        K.prim("torus", "bd", Q.mat("bnd", (.92, .86, .70), .9), bd, loc=(0, 0, -.09 + .06 * i), rot=(.2 * (-1) ** i, .1, 0), major_radius=math.sqrt(.170 ** 2 - (-.09 + .06 * i) ** 2), minor_radius=.012, major_segments=50)
    TR = W.Dots(24, (.45, .95, .9), .5, "tr")

    def anim(t, lt, u):
        bb(t)
        r = 2 * PI * seg(u, .55, .95)
        W_.set((-.6 * math.cos(r) if u > .55 else -.6, -.4 + .9 * math.sin(r)), .85)
        bu(T, t, lt, b, -.55, -.25, .55, look=(.5, .6), wide=.8, brow=-1., arms=(.4, 2.1 + .06 * math.sin(lt * 20)), tilt=.08 * math.sin(lt * 9), blink=lt - .5)
        bpy.context.view_layer.update()
        p = a.matrix_world.translation
        bd.location = (p.x + .10, p.y - .34, p.z + .22)
        k = (lt * 1.4 + np.arange(24) / 24) % 1
        sg = np.where(np.arange(24) % 2, 1, -1)
        TR.set(np.stack([-.55 + sg * (.18 + .42 * k), np.full(24, -.55), 1.42 + .25 * k - .9 * k ** 2], 1), .024 * (1 - k * .5) * (lt > .5))
        cam((lerp(-.9, -.2, u), lerp(-3.2, -3.0, u), 1.3), (.10, 0, 1.30), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_years(S, T):
    """And this whale may live for more than two hundred years. Ziad lays his palm on the dark skin; under the hand it lights up in slow rings, one after the other, like the rings of a tree."""
    bb = deep(.75, 7.)
    W_ = Q.WhaleFace((-1.7, 2.1, 0), 1.0)
    z = Q.ziad((-.55, .15, 0), 1.3)
    y0 = 2.1 + W_.y(1.95, 1.55)
    RG = [K.prim("torus", "rg", K.pbr("rg%d" % i, (1, .7, .3), .5, emit=(1, .55, .16), es=1.), None, loc=(.28, y0 - .03, 1.5), rot=(PI / 2, 0, 0), major_radius=1., minor_radius=.010, major_segments=110) for i in range(7)]

    def anim(t, lt, u):
        bb(t)
        W_.set((.9, 0), .55)
        zi(T, t, z, (.30, -.58, 1.46, -1.4, .1), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .0, .6)), brows=.4, yaw=.1, blink=lt - 1.1)
        for i, o in enumerate(RG):
            k = (lt * .30 + i / 7) % 1
            o.scale = (.08 + 1.9 * k, .08 + 1.9 * k, 1.)
            o.active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.6 * math.sin(PI * k) * seg(lt, .4, .9)
            o.location.y = 2.1 + W_.y(1.95, 1.55) - .06 - .05 * k
        cam((lerp(-1.7, -.6, u), lerp(-3.4, -2.9, u), 1.5), (-.05, .4, 1.42), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_come(S, T):
    """Come in, sir! He bows, unhooks the rope, both halves of the brass scallop swing open, warm light pours over the sand; the whale comes nearer, and nearer: the opening is as big as his eyelid."""
    bb, D = Q.seabed(.9, 2., rocks=4), Q.Door()
    Q.carpet(-7, 2.)
    r = Q.Rope((-.95, -.6, 0), (.95, -.6, 0))
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        k = seg(u, .25, .8)
        D.set(k)
        r.set(ease(seg(u, .05, .3)), t)
        bu(T, t, lt, b, -1.55, -.9, .7, look=(.6, .3), brow=.6, wide=.3, nod=.45 * ease(seg(u, .3, .5)), arms=(.4, lerp(.5, 1.7, ease(seg(u, .2, .4)))), blink=lt - .5)
        cam((lerp(1.8, .6, u), lerp(-6.2, -5.4, u), lerp(1.0, 1.7, u)), (0, 1, lerp(1.7, 1.9, u)), 25, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_eye(S, T):
    """But only with your eye! The rest of you does not fit in! Inside the hall: the whole doorway is filled by the eye; it looks round, blinks; the lamps tinkle; Burghi pushes against it with both arms."""
    bb = Q.hall(1., 4.6, xs=(-4.2, 4.2), window=False)
    fr = K.empty("fr", (0, 1.9, 1.62))
    K.prim("torus", "fr", Q.GOLD(), fr, rot=(PI / 2, 0, 0), major_radius=1.55, minor_radius=.13, major_segments=100, minor_segments=24)
    n = 100
    v = [(1.6 * math.cos(2 * PI * i / n), 0, 1.6 * math.sin(2 * PI * i / n)) for i in range(n)] + [(6 * max(-1, min(1, 1.5 * math.cos(2 * PI * i / n))), 0, max(-1.7, 5 * max(-1, min(1, 1.5 * math.sin(2 * PI * i / n))))) for i in range(n)]
    K.mesh("fr", v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], Q.MARB(), fr, False)
    W_ = Q.WhaleFace((0, 5.55, -1.65), 2.15)
    b = Q.burghi()
    for x in (-2.35, 2.35):
        Q.sconce(x, 1.75, 1.9, 1.2, 26)
    K.light("AREA", (.6, -1.6, 3.2), 160, (1, .8, .5), 1.2, (0, 2.0, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        W_.set((.7 * math.sin(lt * 1.5), -.5), 1. - .95 * (1.3 < lt < 1.48))
        W_.E.location.y = 5.55 - .06 * math.sin(lt * 5)
        p = .05 * math.sin(lt * 9)
        bu(T, t, lt, b, -.75, .52 + p, 2.75, z=0, look=(.3, .3), brow=-.9, wide=.4, arms=(1.75, 1.75), nod=.2, blink=lt - .6)
        cam((lerp(1.6, .7, u), lerp(-3.0, -4.0, u), lerp(1.2, 1.6, u)), (0, 1.4, lerp(1.35, 1.5, u)), 25, roll=lerp(-.06, .04, u))
        return {}
    return anim
