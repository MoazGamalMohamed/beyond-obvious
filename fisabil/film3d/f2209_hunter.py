"""FILM 22, scene 9: the hunter.

Lines: (rings tremble in a pan of water) 0 Z do not move! Here lives a hunter, as long as a bus | 1 B and has it teeth? | 2 Z like knives! | 3 B I wish I had not asked (sniff... growl) | 4 Z therefore armour alone is not enough! The cleverest is the one that is not seen at all | 5 B it... smells my pot! |
6 Z what did you cook in it? | 7 B chicken with onions... | 8 Z run! (chase; roar; splash) | 9 B it ate my armour! | 10 Z but it did not see the dragon. The trick worked! | 11 B and I? How do I hide? | 12 Z you? You shine like spoons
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
SOURCES = [(4, 4, "Current Biology 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_rings)), dict(t0=w(0) - .3, f=live(s_bus)), dict(t0=w(1) - .3, f=live(s_teeth)), dict(t0=w(2) - .3, f=live(s_knives)), dict(t0=w(3) - .3, f=live(s_asked)), dict(t0=e(3) + .1, f=live(s_sniff)), dict(t0=w(4) - .3, f=live(s_hidden)),
            dict(t0=w(5) - .3, f=live(s_pot)), dict(t0=w(6) - .3, f=live(s_cook)), dict(t0=w(8) - .3, f=live(s_run)), dict(t0=e(8) + .1, f=live(s_chase)), dict(t0=(w(9) + 2 * e(8)) / 3 + .2, f=live(s_splash)), dict(t0=w(9) - .3, f=live(s_ate)), dict(t0=w(10) - .3, f=live(s_safe)),
            dict(t0=w(11) - .3, f=live(s_mud)), dict(t0=w(12) - .3, f=live(s_shine))]


def dusk(seed, ferns=70, k=1., **kw):
    return Y.land("eve", k, ferns=ferns, trees=kw.pop("trees", 12), seed=seed, **kw)


def pool(loc, r, col=(.10, .20, .10)):
    """A round of still water with rings: returns set(t, amp, phase)."""
    n, m = 90, 40
    B0 = np.array([(r * f * math.cos(a), r * f * math.sin(a), 0) for f in np.linspace(0, 1, m) for a in np.linspace(0, 2 * PI, n + 1)[:-1]])
    o = K.mesh("po", B0, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)], K.pbr("po%.2f" % col[1], col, .02, coat=1.), None, loc=loc)
    R_ = np.hypot(B0[:, 0], B0[:, 1])

    def f(p, a, fr=22 * .25):
        P = B0.copy()
        P[:, 2] = a * np.sin(R_ / r * fr * 6 - p * 22) * (1 - .6 * R_ / r)
        o.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        o.data.update()
    return f


def s_rings(S, T):
    """Step... step... In a pan full of rain water the last sky mirrors itself; rings shake it; behind it the two sit pressed against each other under a leaf."""
    h, F = dusk(41)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False)
    PN = K.empty("pn", (.05, -.85, .02))
    V.lathe("pn", [(0, 0), (.24, 0), (.27, .02), (.285, .13), (.272, .13), (.26, .03), (.22, .012), (0, .012)], Y.COPPER(), PN, n=90)
    K.tube("pn", [(-.27, 0, .10), (-.45, 0, .13), (-.62, 0, .13)], .018, Y.BRASS(), PN)
    WA = pool((.05, -.85, .125), .268)
    A.key(1.0, (0, .3, 1.))

    def anim(t, lt, u):
        p = lt % 1.05
        a = math.exp(-2.6 * p)
        WA(p, .010 * a)
        F.set(t, 1 + 2 * a)
        j = .02 * a * math.sin(p * 42)
        z.location, z.rotation_euler = (-.36, .45, j), (.05, 0, .15)
        zi(T, t, z, (.22, -.30, 1.12, .1, .3), (-.22, -.30, 1.12, .1, .3), 1, yaw=.45 * math.sin(lt * 1.3), pitch=.0, brows=1., blink=lt - 1.2)
        bu(T, t, lt, b, .36, .42, -.15, z=j, look=(.7 * math.sin(lt * 1.3), 0), wide=1, brow=1, tilt=-.08, arms=(1.9, 1.9), blink=9)
        cam((lerp(-.6, .3, ease(u)), lerp(-3.0, -2.6, u), lerp(.42, .95, u)), (.02, lerp(-.3, .1, u), lerp(.62, .92, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bus(S, T):
    """Do not move! Here lives a hunter, as long as a bus. Only a drawing in the mud, made with a stick: a bus with windows, over it a long animal with the same length; a foot with three toes stands beside: the drawing is inside a footprint."""
    A.air("eve", 1.0)
    md = mat("md_g", (.13, .080, .038), .55, coat=.5, bump=.5, bscale=10, col2=(.085, .052, .025), cscale=2)
    n = 220
    q = np.linspace(-3.2, 3.2, n)

    def foot(x, y):
        d = 9.
        for a, l in ((-.52, 1.05), (0, 1.35), (.52, 1.05)):
            px, py = math.sin(a) * l, math.cos(a) * l
            t_ = min(1, max(0, (x * px + (y + .35) * py) / (l * l)))
            d = min(d, math.hypot(x - px * t_, y + .35 - py * t_) - .30 * (1 - .55 * t_))
        d = min(d, math.hypot(x, (y + .55) * 1.2) - .52)
        return d
    v = []
    for x in q:
        for y in q:
            d = foot(x, y - .2)
            v.append((x, y + 1.0, -.16 * (1 - seg(d, -.10, .06)) + .06 * math.exp(-((d - .12) / .09) ** 2) + .02 * K.fbm(x * 2, y * 2, 3, 4)))
    K.mesh("md", v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], md, None)
    ln = mat("md_l", (.44, .30, .14), .9)
    LN = []

    def draw(P, s=.52, o=(0, 1.0), w=.011):
        LN.append(K.tube("ln", [(o[0] + s * x, o[1] + s * y, -.135 + .004 * math.sin(9 * x)) for x, y in P], w, ln))
    draw([(-1, .10), (-1, .48), (-.92, .54), (.92, .54), (1, .48), (1, .10), (-1, .10)], o=(0, .62))
    for i in range(5):
        x = -.82 + .36 * i
        draw([(x, .28), (x, .46), (x + .24, .46), (x + .24, .28), (x, .28)], o=(0, .62), w=.008)
    for x in (-.6, .6):
        draw([(x + .11 * math.cos(a), .08 + .11 * math.sin(a)) for a in np.linspace(0, 6.3, 20)], o=(0, .62), w=.009)
    draw([(-1, .52), (-.80, .62), (-.70, .50), (-.52, .46), (-.35, .56), (0, .52), (.5, .46), (1, .56), (.5, .34), (.18, .26), (.22, -.06), (.10, -.06), (.02, .20), (-.35, .30), (-.55, .34), (-.78, .42), (-.98, .43), (-1, .52)], o=(0, 1.12))
    F = Y.Ferns([(x, y, 0, s, "f") for x, y, s in ((-2.3, 1.2, .9), (2.4, 1.6, 1.), (-1.8, 3.0, 1.), (.4, 3.8, 1.1), (1.9, 3.2, 1.), (-3, 3.8, 1.2), (3.2, 4, 1.2), (-2.2, -.2, .6))], 3)
    z = Y.ziad((0, 0, 0), 0)
    ST = K.tube("st", [(0, 0, 0), (.01, 0, .4), (0, 0, .8)], .014, Y.WALN(), None, [.4, 1, 1])
    A.key(1.0, (0, .8, .3))

    def anim(t, lt, u):
        F.set(t)
        for i, o in enumerate(LN):
            o.data.bevel_factor_end = max(.001, seg(u, .02 + .055 * i, .10 + .065 * i))
        g = math.sin(lt * 5)
        z.location, z.rotation_euler = (-1.05, .95, -.52), (.05, 0, PI / 2 + .1)
        h_ = Vector((.10 + .16 * math.sin(lt * 2.2), -.66, .74 + .02 * g))
        zi(T, t, z, (h_.x, h_.y, h_.z, -.1, .5), (-.24, -.34, 1.02, .3, .3), 1, yaw=.12, pitch=.40, brows=.9, blink=lt - 2.)
        w_ = z.matrix_basis @ h_
        ST.location, ST.rotation_euler = (w_.x + .10, w_.y + .02, -.12), (.0, -.12, 0)
        cam((lerp(.9, -.05, ease(u)), lerp(-1.05, -1.0, u), lerp(1.5, 2.5, ease(u))), (lerp(-.35, -.05, u), .95, lerp(.15, .0, u)), lerp(24, 23, u), roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_teeth(S, T):
    """And has it teeth? Burghi whispers and lifts one eyelid of the pot; behind him in the dusk two long rows of pale points hang between the trunks: he takes them for a creeper."""
    h, F = dusk(42, k=.9)
    b = Y.burghi()
    H = Y.Hunter((1.05, 6.2, -1.45), -.32, .82)
    A.key(1.1, (-.1, .2, 1.1))

    def anim(t, lt, u):
        F.set(t)
        H.set(t, walk=.4, look=(.25, .10), jaw=lerp(.12, .5, ease(seg(u, .3, .9))), dip=.20)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.32, .15, .08 * s, look=(.3 * s, .1), wide=.7, brow=.9, tilt=.05 * s, arms=(1.0, 2.0), blink=lt - .9)
        cam((lerp(-.8, .15, ease(u)), lerp(-1.85, -1.7, u), lerp(.95, 1.1, u)), (lerp(-.05, .10, u), .4, lerp(1.10, 1.14, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_knives(S, T):
    """Like knives! Close: the row of teeth passes by us; drops of spit; in one long tooth stands small and bent the mirror of Burghi."""
    A.air("eve", .55)
    H = Y.Hunter((0, 0, 0), 0, 1.)
    K.light("AREA", (1.6, -5.4, 4.4), 90, (1, .70, .34), .7, (.1, -3.7, 3.2)).visible_glossy = True
    K.light("AREA", (-1.8, -3.4, 2.6), 40, (.45, 1, .72), .7, (0, -3.6, 3.2)).visible_glossy = False
    n = 26
    D_ = W.Dots(n, (.80, .80, .60), .05, "sp")
    r_ = np.random.default_rng(3).random((n, 3))

    def anim(t, lt, u):
        H.set(t, walk=0, look=(.05 * math.sin(lt), .02), jaw=lerp(.22, .62, ease(u)))
        f = (r_[:, 2] + lt * .7) % 1
        D_.set(np.column_stack([.24 - .1 * r_[:, 0], -3.45 - .75 * r_[:, 1], 3.05 - .9 * f * f]), .008 * (.5 + r_[:, 0]))
        cam((lerp(1.10, .85, ease(u)), lerp(-3.1, -4.45, ease(u)), lerp(2.95, 3.12, u)), (.10, lerp(-3.5, -3.85, u), lerp(3.12, 3.10, u)), 30, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_asked(S, T):
    """I wish I had not asked. Burghi shuts both eyes with his claws; a warm breath from the right lets his chilli and the ferns flutter; warm mist."""
    h, F = dusk(43)
    b = Y.burghi()
    n = 700
    D_ = Y.dust(500, (.7, .1, 1.1), (.9, .5, .3), 5, (.62, .56, .38))
    A.key(1.0, (0, .2, 1.1))

    def anim(t, lt, u):
        br = max(0, math.sin(lt * 2.6))
        F.set(t, 1 + 4 * br)
        D_(.4 + (lt * .5) % 1.2, .5 * br)
        s = math.sin(lt * 22) * .010
        bu(T, t, lt, b, s - .05 * br, .2, .05, look=(-.2, -.1), wide=.0, brow=1., tilt=-.10 * br + s, arms=(2.05, 2.05), blink=.09, shake=.4)
        cam((lerp(.45, -.4, ease(u)), lerp(-1.75, -1.5, u), lerp(1.05, 1.18, u)), (.05, .2, lerp(1.06, 1.10, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sniff(S, T):
    """Sniff... growl... From above, over the shoulder of the hunter: its enormous head sinks between the ferns; below, tiny, two heads and a pot that shines."""
    h, F = dusk(44, ferns=90, k=1.1)
    H = Y.Hunter((1.6, 5.9, 0), .28, .95)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    A.key(1.0, (0, .8, .8))

    def anim(t, lt, u):
        F.set(t, 1.4)
        sn = .04 * math.sin(lt * 15) * (math.sin(lt * 2.2) > 0)
        H.set(t, walk=.2 + .3 * u, look=(-.05 + .12 * math.sin(lt * 1.2), .30 + sn), jaw=.10 + .06 * abs(math.sin(lt * 2.2)), dip=lerp(.10, .42, ease(u)))
        z.location, z.rotation_euler = (-.75, .35, -.45), (0, 0, .4)
        zi(T, t, z, (.24, -.24, 1.05, .1, .3), (-.24, -.24, 1.05, .1, .3), 1, yaw=.4, pitch=-.3, brows=1., blink=9)
        bu(T, t, lt, b, -.05, .25, .3, look=(.4, .6), wide=1, brow=1, tilt=.03 * math.sin(lt * 20), arms=(1.9, 1.9), blink=9)
        cam((lerp(-2.6, -1.8, ease(u)), lerp(-2.5, -2.2, u), lerp(1.3, .75, u)), (lerp(.2, .3, u), 1.6, lerp(1.5, 1.45, u)), 21, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_hidden(S, T):
    """Therefore armour alone is not enough! The cleverest is the one that is not seen at all. Ziad whispers behind a leaf; behind him the hunter strides past the ferns; in the ferns, one arm's length from it, stands the copper back, quite still; only the eye turns."""
    h, F = dusk(45, ferns=60, k=1.05, clear=1.2, y=(4.5, 15))
    H = Y.Hunter((0, 8.4, 0), PI / 2, .85)
    N = Y.Nodo((1.55, 3.5, -.10), -PI / 2 + .55)
    F2 = Y.Ferns([(x, y, 0, s, "f") for x, y, s in ((.6, 2.3, 1.05), (1.3, 2.1, 1.1), (2.1, 2.2, 1.15), (2.9, 2.6, 1.2), (.1, 2.9, 1.1), (3.4, 3.4, 1.3), (1.7, 2.6, 1.2), (-1.7, .3, .9))], 9)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.0, (-.4, .3, 1.2))

    def anim(t, lt, u):
        F.set(t, 1.2), F2.set(t, .8)
        x = lerp(-4.2, 5.2, u)
        H.E.location.x = x
        H.set(t, walk=x, look=(.25 * math.sin(lt * 1.2), .10), jaw=.15, dip=.10)
        N.set(t, look=(.0, .0), lid=.30, breathe=.4, eye=(lerp(-1., 1., seg(u, .25, .9)), .3))
        g = math.sin(lt * 1.8)
        z.location, z.rotation_euler = (-.62, .45, -.18), (0, 0, .28)
        k = ease(seg(u, .10, .22))
        zi(T, t, z, (lerp(.26, .46, k), lerp(-.26, -.38, k), lerp(1.06, 1.20 + .02 * g, k), -.6, .2), (-.12, -.33, lerp(1.10, 1.40, seg(u, .02, .1) * (1 - seg(u, .2, .3))), .2, .6), 1, yaw=lerp(.0, .4, seg(u, .5, .6)), pitch=.02, brows=.9, blink=lt - 2.)
        cam((lerp(-1.3, .35, ease(u)), lerp(-2.0, -1.7, u), lerp(1.0, 1.15, u)), (lerp(-.1, .25, u), 1.2, lerp(1.10, 1.12, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pot(S, T):
    """It... smells my pot! From inside the leaf: a nostril as big as a plate comes close to the pot and draws in air; the lid of steam curls into it; Burghi's eyes go up."""
    h, F = dusk(46, k=1.)
    b = Y.burghi()
    H = Y.Hunter((1.95, 3.35, -.62), .50, .80)
    n = 40
    D_ = W.Dots(n, (.80, .70, .44), .10, "sm")
    r_ = np.random.default_rng(3).random((n, 3))
    A.key(1.2, (-.2, .1, 1.1))

    def anim(t, lt, u):
        F.set(t, 1.5)
        sn = max(0, math.sin(lt * 5))
        H.set(t, walk=.3, look=(-.05, .02 + .02 * sn), jaw=.05 + .02 * sn, dip=.10)
        bu(T, t, lt, b, -.42, .10, .10, look=(.5, .7), wide=1, brow=1, tilt=.012 * math.sin(lt * 30), arms=(1.0, 1.0), blink=9)
        f = (r_[:, 2] + lt * .6) % 1
        D_.set(np.column_stack([lerp(-.42, .28, 1) * f - .42 * (1 - f) + .05 * np.sin(9 * f + 6 * r_[:, 0]), .1 + .05 * r_[:, 1] + .1 * f, 1.42 + .30 * np.sin(PI * f) + .10 * f]), .014 * np.sin(PI * f))
        cam((lerp(-1.1, -.2, ease(u)), lerp(-1.9, -1.8, u), lerp(1.3, 1.25, u)), (lerp(-.15, .10, u), .4, lerp(1.22, 1.28, u)), 24, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_cook(S, T):
    """What did you cook in it? - Chicken with onions... Two heads close together, whispering; an onion ring slides out of the pot over Burghi's eye; the hunter's shadow covers both."""
    h, F = dusk(47, k=1.05)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    ON = K.prim("torus", "on", K.pbr("on_m", (.80, .72, .44), .15, coat=1., sss=.3), None, major_radius=.075, minor_radius=.013, major_segments=50)
    BN = K.empty("bn", (0, 0, 0))
    K.tube("bn", [(0, 0, -.06), (0, 0, .10)], .014, Y.CREAM(), BN)
    for q in (-1, 1):
        K.prim("uv_sphere", "bn", Y.CREAM(), BN, loc=(q * .014, 0, .11), radius=.020, segments=16, ring_count=10)
    K.prim("uv_sphere", "bn", mat("bn_m", (.46, .20, .05), .4, coat=.6), BN, loc=(0, 0, -.12), scale=(.055, .050, .085), segments=30, ring_count=20)
    kl = A.key(1.3, (0, .3, 1.2))
    LS = [o for o in bpy.data.objects if o.type == "LIGHT"]
    E0 = [o.data.energy for o in LS]

    def anim(t, lt, u):
        F.set(t)
        w7 = T.w(7) - (T.w(6) - .3)
        k = seg(lt, w7 - .1, w7 + .2)
        d = lerp(1, .5, seg(u, .75, 1.))
        for o, e in zip(LS, E0):
            o.data.energy = e * d
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-.40, .40, -.22), (0, 0, .85)
        zi(T, t, z, (.26, -.32, 1.16 + .02 * g, -.2, .5), (-.24, -.24, 1.05, .2, .3), 1, yaw=lerp(.05, .1, k), pitch=.10, brows=lerp(.2, 1, k), blink=lt - .8)
        bu(T, t, lt, b, .32, .28, -.65, look=(lerp(-.6, .2, seg(u, .8, .9)), lerp(.1, .3, seg(u, .8, .9))), wide=.6, brow=lerp(.2, .9, k), tilt=-.05, arms=(1.55, .8), blink=lt - 1.7)
        bpy.context.view_layer.update()
        ON.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((-.10, -.335 - .01 * k, lerp(.26, .06, ease(seg(lt, w7, w7 + .8))))) @ Matrix.Rotation(1.35, 4, "X")
        BN.location, BN.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.04, .02)), (.2, .4 + .1 * g, 0)
        cam((lerp(.45, -.35, ease(u)), lerp(-1.65, -1.4, u), lerp(1.2, 1.3, u)), (0, .3, lerp(1.12, 1.16, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_run(S, T):
    """Run! Both burst out of the ferns towards us; behind them the whole hunter stands up, mouth wide open."""
    h, F = dusk(48, ferns=80, k=1.15, clear=1.3)
    H = Y.Hunter((.3, 9.4, 0), .0, 1.)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    LB = Y.Burst((0, 2.2, .6), 60, 6, (2., 3.6), (.02, .06), m=mat("pl_l", (.05, .24, .05), .7), way=(0, -1, .6))
    A.key(1.2, (0, .8, 1.2))

    def anim(t, lt, u):
        F.set(t, 2.5)
        LB.set(lt)
        H.E.location.y = lerp(9.6, 6.6, u)
        H.set(t, walk=lt * 4.5, look=(.06 * math.sin(lt * 5), .02), jaw=lerp(.2, .75, ease(seg(u, .1, .6))), dip=.18)
        a = math.sin(lt * 13)
        y = lerp(2.4, .35, u)
        z.location, z.rotation_euler = (-.48, y, .05 * abs(a)), (.18, 0, .06 * a)
        zi(T, t, z, (.42, -.30 - .18 * a, 1.36 + .06 * a, -.4, .4), (-.42, -.30 + .18 * a, 1.36 - .06 * a, .4, .4), 1, yaw=.15 * a, pitch=-.05, brows=1., blink=9)
        bu(T, t, lt, b, .48, y - .1, .10 * a, z=.05 * abs(a), look=(.1, .2), wide=1, brow=1, tilt=.12 * a, nod=.12, arms=(2.6 + .3 * a, 2.6 - .3 * a), blink=9)
        q = .012 * math.sin(lt * 38)
        cam((lerp(-.8, .3, ease(u)), lerp(-1.4, -2.3, u), lerp(.6, .8, u) + q), (.05, 2, lerp(1.45, 1.35, u) + q), 20, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_chase(S, T):
    """The chase from the side, running with them: left the jaws, snap, snap; in the middle Burghi, pans flying off one after the other; right Ziad; a fallen trunk: one jumps over, one rolls under, one breaks it."""
    A.air("eve", 1.15)
    A.ground((140, 60), 14, .10, 4, mat("ch_g", (.060, .085, .028), .95, bump=.8, bscale=5, col2=(.10, .070, .030), cscale=.7), 160)
    q = random.Random(5)
    F = Y.Ferns([(x + q.uniform(-.3, .3), q.choice((q.uniform(3.4, 6), q.uniform(3.4, 9), -1.15)), 0, q.uniform(.6, 1.2), "f") for x in np.arange(-10, 46, .75)] + [(x, q.uniform(5, 9), 0, q.uniform(.8, 1.2), "t") for x in np.arange(-8, 46, 3.2)], 4)
    A.Wood(70, seed=5, box=(-30, 70, 12, 26), kind="green", h=(5, 8), slim=.8)
    H = Y.Hunter((0, 0, 0), PI / 2, .80)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    PT, CO = bpy.data.objects["kpot"], bpy.data.objects["kcol"]
    LO = K.tube("lo", [(0, -.6, .42), (0, 1.4, .46), (0, 4, .50)], .20, mat("ls_l", (.24, .13, .055), .95, bump=1.2, bscale=9, col2=(.10, .15, .04), cscale=3))
    CH = Y.Burst((9.2, 1.2, .5), 50, 8, (2, 4), (.04, .16), m=mat("ls_l", (.24, .13, .055), .95, bump=1.2, bscale=9, col2=(.10, .15, .04), cscale=3), way=(1, 0, .5))
    ky = [A.key(1.2, (0, 1, 1.2))]
    LS = [o for o in bpy.data.objects if o.type == "LIGHT"]
    L0 = [o.location.x for o in LS]

    def anim(t, lt, u):
        X = lt * 6.2
        for o, x in zip(LS, L0):
            o.location.x = x + X
        F.set(t, 2)
        xl = 9.2
        a = math.sin(lt * 13)
        jz = .9 * math.sin(PI * seg(X + 1.9, xl - 1.2, xl + 1.4))
        z.location, z.rotation_euler = (X + 1.9, 1.0, .06 * abs(a) + jz), (.0, .0, PI / 2)
        zi(T, t, z, (.36, -.36 - .20 * a, 1.24 + .08 * a, -.4, .4), (-.36, -.36 + .20 * a, 1.24 - .08 * a, .4, .4), 1, yaw=-.35, pitch=-.02, brows=1., blink=9)
        dk = seg(X + .55, xl - 1.4, xl - .2) * (1 - seg(X + .55, xl + .2, xl + 1.2))
        bu(T, t, lt, b, X + .55, .95, PI / 2 - .55, z=.05 * abs(a) - .42 * dk, look=(-.3, .1), wide=1, brow=1, tilt=.10 * a, nod=.15 + .5 * dk, arms=(2.5 + .3 * a, 2.5 - .3 * a), blink=9)
        Y.arm(b, LI, SP, tip=.4 * a)
        for o, t0, v in ((LI, .35, 1.), (SP, .75, 1.3), (CO, 1.15, .8), (PT, 1.55, 1.2)):
            f = max(0, lt - t0)
            if o in (LI, SP):
                if f > 0:
                    o.location = (t0 * 6.2 + .55 + 2.6 * f, .8, .7 + 2.6 * v * f - 4.5 * f * f)
                    o.rotation_euler = (7 * f, 9 * f, 0)
            elif f > 0:
                o.delta_location = ((0, 2.9 * f, 2.4 * v * f - 3.6 * f * f))
                o.delta_rotation_euler = (8 * f, 3 * f, 0)
        hx = X - 2.0
        H.E.location = (hx - 1.6, 1.55, 0)
        sn = max(0, math.sin(lt * 8.5))
        H.set(t, walk=X * .95, look=(-.10, .05 + .06 * sn), jaw=.10 + .62 * sn, dip=.30)
        br = X - 1.0 - xl
        LO.hide_render = br > 0
        CH.set(br / 6.2)
        cam((X + lerp(-.4, 1.1, u), lerp(-3.4, -3.0, u), lerp(1.0, 1.25, u) + .02 * math.sin(lt * 26)), (X + lerp(-.45, .3, u), 1.3, lerp(1.35, 1.25, u)), 21, roll=lerp(-.05, .06, u) + .02 * a)
        return {}
    return anim


def s_splash(S, T):
    """Splash! Both fly in a bow into a swamp pool; a crown of brown water; the hunter's jaws clap shut on the pot, and it goes away with it, contented."""
    h, F = dusk(50, ferns=70, k=1.15, clear=2.6, y=(3.8, 15))
    WA = pool((0, 1.2, .06), 2.6, (.085, .10, .045))
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    H = Y.Hunter((4.2, 6.2, 0), -.6, .85)
    n = 700
    D_ = W.Dots(n, (.24, .20, .09), .05, "sw")
    r_ = np.random.default_rng(3)
    a = r_.uniform(0, 6.28, n)
    v = r_.uniform(1.2, 2.3, n)
    w_ = r_.uniform(2.2, 4.8, n)
    A.key(1.2, (0, 1, .8))

    def anim(t, lt, u):
        F.set(t, 1.5)
        k = seg(lt, 0, .32)
        s = max(0, lt - .32)
        hh = math.sin(PI * k) * .6
        z.location, z.rotation_euler = (lerp(-2.6, -.55, k), 1.4, lerp(.9, -.80, k * k) + hh), (.2, .9 * (1 - k), .3)
        zi(T, t, z, (.50, -.25, 1.52, 0, 0), (-.50, -.25, 1.52, 0, 0), 1, yaw=.1, pitch=-.1, brows=1., blink=9)
        bu(T, t, lt, b, lerp(-1.5, .55, k), 1.05, .0, z=lerp(1.0, -.42, k * k) + hh + .05 * math.sin(lt * 5) * (k >= 1), look=(.3, .1), wide=1, brow=1, tilt=2.2 * (1 - k), arms=(2.6, 2.6), blink=9)
        WA(s, .05 * math.exp(-1.6 * s) * (s > 0))
        Z = .08 + w_ * s - 4.9 * s * s
        D_.set(np.column_stack([v * s * np.cos(a) + .5 * np.cos(a), 1.2 + v * s * np.sin(a) + .4 * np.sin(a), Z]), .032 * (s > 0) * (Z > 0) * (.4 + r_.random(1)[0] * 0 + .6 * (w_ - 2.2) / 2.6) + 1e-5)
        H.set(t, walk=.2 + lt, look=(.1, .0), jaw=.15 + .1 * math.sin(lt * 9), dip=.05)
        cam((lerp(-1.3, .4, ease(u)), lerp(-2.7, -2.2, u), lerp(.55, .85, u)), (0, 1.4, lerp(.95, .85, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_ate(S, T):
    """It ate my armour! Out of the brown water comes first a reed, then Burghi, covered in mud, a water lily on his head; far away clinks and crunches something."""
    h, F = dusk(51, ferns=70, k=1.1, clear=2.4, y=(3.6, 15))
    WA = pool((0, 1.0, .06), 2.4, (.085, .10, .045))
    b = Y.burghi(False, False)
    LF = K.empty("lf", (0, 0, 0))
    P = [(.24 * math.cos(a), .24 * math.sin(a), .015 * math.sin(3 * a)) for a in np.linspace(.25, 2 * PI - .25, 40)] + [(0, 0, 0)]
    K.mesh("lf", P, [tuple(range(41))], mat("lf_g", (.06, .24, .05), .3, coat=.8), LF, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    for i in range(11):
        a = i * 2 * PI / 11
        K.tube("lf", [(0, 0, .02), (.05 * math.cos(a), .05 * math.sin(a), .07), (.085 * math.cos(a), .085 * math.sin(a), .13)], .020, mat("lf_f", (.86, .62, .20), .5, sss=.3) if i % 2 else mat("lf_f2", (.82, .42, .08), .5), LF, [.6, 1.1, .1])
    md = mat("mu", (.12, .072, .032), .35, coat=.9)
    q = random.Random(3)
    BL = []
    for i in range(26):
        e = K.empty("mb", (0, 0, 0))
        r = q.uniform(.02, .06)
        K.prim("uv_sphere", "mb", md, e, scale=(r, r * .5, r * 1.3), segments=16, ring_count=10)
        a, th = q.uniform(-1.3, 1.3), q.uniform(-.5, .9)
        BL.append((e, (.345 * math.sin(a) * math.cos(th), -.300 * math.cos(a) * math.cos(th), .245 * math.sin(th) + .05), a))
    A.key(1.2, (0, .6, .9))

    def anim(t, lt, u):
        F.set(t)
        WA(lt, .012)
        k = ease(seg(u, .0, .28))
        s = math.sin(lt * 4)
        bu(T, t, lt, b, 0, .7, .05 * s, z=lerp(-1.25, -.35, k), look=(.5, lerp(.4, .1, u)), wide=.6, brow=lerp(.3, -.7, seg(u, .4, .5)), tilt=.05 * s, arms=(1.8 + .4 * s * k, 1.8 - .4 * s * k), blink=lt - 1.1)
        bpy.context.view_layer.update()
        M_ = bpy.data.objects["b_head"].matrix_world
        LF.matrix_world = M_ @ Matrix.Translation((.05, 0, .29)) @ Matrix.Rotation(.2, 4, "Y")
        for e, p, a in BL:
            e.matrix_world = M_ @ Matrix.Translation(p) @ Matrix.Rotation(a, 4, "Z")
        cam((lerp(-.8, .45, ease(u)), lerp(-1.7, -1.4, u), lerp(.6, .9, u)), (0, .7, lerp(.68, .80, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_safe(S, T):
    """But it did not see the dragon. The trick worked! Ziad, wet, scarf dripping, points; there, between two ferns, is something: two leaves move, a mouth chews."""
    h, F = dusk(52, ferns=60, k=1.2, clear=1.4, y=(3.8, 15))
    N = Y.Nodo((1.35, 2.9, -.05), -.70)
    F2 = Y.Ferns([(x, y, 0, s, "f") for x, y, s in ((.55, 2.0, .95), (2.3, 1.7, 1.1), (1.9, 1.35, .8), (2.8, 2.6, 1.2), (.2, 3.2, 1.2), (.9, 1.6, .55))], 8)
    z = Y.ziad((0, 0, 0), 0)
    n = 30
    D_ = W.Dots(n, (.70, .80, .60), .10, "dr")
    r_ = np.random.default_rng(3).random((n, 3))
    A.key(1.2, (-.2, .4, 1.2))

    def anim(t, lt, u):
        F.set(t), F2.set(t, 1.4)
        N.set(t, look=(-.10, .10), jaw=Y.chew(t), lid=lerp(.9, .15, ease(seg(u, .4, .55))), eye=(-.4, 0))
        g = math.sin(lt * 2.2)
        k = ease(seg(u, .08, .25))
        z.location, z.rotation_euler = (-.55, .40, 0), (0, 0, .5)
        zi(T, t, z, (lerp(.26, .50, k), lerp(-.26, -.36, k), lerp(1.05, 1.32 + .02 * g, k), -.6, .1), (-.26, -.26, 1.05, .3, .3), 1, yaw=lerp(0, .4, seg(u, .1, .2)), pitch=.03, brows=.9, blink=lt - 1.8)
        f = (r_[:, 2] + lt * 1.1) % 1
        D_.set(np.column_stack([-.55 + .5 * (r_[:, 0] - .5), .35 + .2 * (r_[:, 1] - .5), 1.3 * (1 - f * f)]), .0065)
        cam((lerp(-1.2, .35, ease(u)), lerp(-2.0, -1.8, u), lerp(1.3, 1.25, u)), (lerp(.05, .30, u), .8, lerp(1.08, 1.05, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_mud(S, T):
    """And I? How do I hide? Burghi has painted himself: brown above, cream below, with fern leaves stuck to his ears; he stands before a green bush as stiff as a lamp."""
    h, F = dusk(53, ferns=80, k=1.15)
    b = Y.burghi(False, False)
    v, f = Y.J.leaf("f", L=1., W=.30, bend=.8, teeth=22)
    LV = [K.mesh("lv", v, f, Y.greens()[i % 3]) for i in range(6)]
    for o in LV:
        o.scale = (.55,) * 3
    A.key(1.3, (0, .3, 1.1))

    def anim(t, lt, u):
        F.set(t)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, 0, .2, .0, look=(.9 * math.sin(lt * 2.4), .0), wide=.6, brow=.5, tilt=.02 * s, arms=(2.5, 2.5), blink=lt - 1.1)
        bpy.context.view_layer.update()
        M_ = bpy.data.objects["b_head"].matrix_world
        for i, o in enumerate(LV[:4]):
            q = -1 if i % 2 else 1
            o.matrix_world = M_ @ Matrix.Translation((q * .30, .0, .10 + .06 * (i // 2))) @ Matrix.Rotation(q * -(1.4 - .5 * (i // 2)) + .05 * s, 4, "Z") @ Matrix.Rotation(-.7, 4, "X") @ Matrix.Scale(.55, 4)
        for q, o in zip((-1, 1), LV[4:]):
            o.location, o.rotation_euler = bpy.data.objects["b_hand.%d" % q].matrix_world.translation, (1.2, q * .3, PI)
        cam((lerp(.65, -.4, ease(u)), lerp(-1.9, -1.65, u), lerp(1.05, 1.2, u)), (0, .2, lerp(1.08, 1.12, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_shine(S, T):
    """You? You shine like spoons. Ziad wipes one finger over Burghi's belly: a star of light flashes; night moths come from everywhere and sit on him."""
    h, F = dusk(54, ferns=70, k=.95)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    GL = K.light("POINT", (.30, -.45, .75), 0, (1, .84, .50), .05)
    ST = K.empty("st", (.30, -.16, .72))
    em = K.pbr("st_e", (1, .80, .36), .3, emit=(1, .74, .30), es=3.)
    for i in range(4):
        K.prim("cone", "st", em, ST, rot=(0, i * PI / 2, 0), loc=(.10 * math.sin(i * PI / 2), 0, .10 * math.cos(i * PI / 2)), radius1=.022, radius2=.0005, depth=.20, vertices=10)
    MT = []
    wm = mat("mo_w", (.66, .50, .26), .85, bump=.4, bscale=30, col2=(.34, .20, .08), cscale=14)
    for i in range(12):
        e = K.empty("mo", (0, 0, 0))
        K.tube("mo", [(0, .035, 0), (0, -.03, 0)], .009, wm, e)
        W2 = []
        for q in (-1, 1):
            g = K.empty("mw", (0, 0, 0), e)
            K.mesh("mo", [(0, -.03, 0), (q * .075, -.045, 0), (q * .085, .01, 0), (q * .05, .045, 0), (0, .02, 0)], [(0, 1, 2, 3, 4)], wm, g, smooth=False)
            W2.append((g, q))
        MT.append((e, W2))
    A.key(1.2, (0, .3, 1.1))

    def anim(t, lt, u):
        F.set(t)
        g = math.sin(lt * 2.4)
        k = ease(seg(u, .12, .32))
        z.location, z.rotation_euler = (-.52, .30, 0), (0, 0, .75)
        x = lerp(-.05, .10, ease(seg(u, .32, .45)))
        q = seg(u, .55, .65)
        zi(T, t, z, (lerp(.26, .42 + x, k * (1 - q)), lerp(-.26, -.58, k * (1 - q)), lerp(1.05, .92, k), -.3, .6), (-.26, -.28, 1.06 + .02 * g, .3, .3), 1, yaw=.15, pitch=lerp(.24, .08, q), brows=.6, blink=lt - 1.8)
        bu(T, t, lt, b, .32, .15, -.25, look=(lerp(-.2, .5 * g, q), lerp(-.5, .1, q)), wide=.6, brow=.8, tilt=.03 * g, arms=(1.3, 1.3), blink=lt - 1.2)
        f = seg(u, .42, .50) * (1 - .55 * seg(u, .55, .7))
        GL.data.energy = 60 * f
        ST.scale = (1.3 * f + 1e-3,) * 3
        ST.rotation_euler.y = lt * .8
        for i, (e, W2) in enumerate(MT):
            a = i * 2.4 + lt * 2
            p = seg(u, .50 + .02 * i, .80 + .015 * i)
            R0 = lerp(2.2, .0, ease(p))
            th = i * 1.05
            c = Vector((.32 + .30 * math.sin(th), .15 - .24 - .02, .55 + .14 * math.cos(th) + .5 * (i % 3 == 0)))
            e.location = c + Vector((R0 * math.cos(a), -.35 * R0 * .6, R0 * .55 * math.sin(a * 1.3) + .4 * R0))
            e.rotation_euler = (PI / 2, 0, 0)
            e.scale = (1.1,) * 3
            for w, s in W2:
                w.rotation_euler.y = s * (.9 * math.sin(lt * 34 + i) if p < 1 else .35 + .15 * math.sin(lt * 3 + i))
        cam((lerp(-.75, .5, ease(u)), lerp(-1.95, -1.65, u), lerp(1.25, 1.2, u)), (.03, .2, lerp(1.05, 1.03, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim
