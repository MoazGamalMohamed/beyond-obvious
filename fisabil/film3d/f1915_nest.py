"""FILM 19, scene 15: the barrier and the nest.

Lines: 0 Z Burghi, why do you not open the barrier? | 1 B I cannot; there is a nest on it! | 2 Z I think the island does not need an officer | 3 B you are right; she knows whom to let in | 4 Z but... who allowed us to come in? | (they look at each other; the siren) 5 B nobody! Come, let us run! Where is my sandwich? | 6 Z a sandwich? And what is in it? |
7 B cheese... and tomatoes! | 8 Z and you, if an island were born in front of you, what would you call it? | 9 B write it to us in the comments! And follow us, before they inspect us! | 10 Z and in the next film... a man jumped from his plane, and a cloud locked him in! | 11 B a cloud?! And does a cloud have doors? | 12 Z no; but he stayed inside for forty minutes!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
import f1913_gulls as G13

SOURCES = []


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_why)), dict(t0=w(1) - .3, f=live(s_nest)), dict(t0=w(2) - .3, f=live(s_need)), dict(t0=w(3) - .3, f=live(s_cap)), dict(t0=w(4) - .3, f=live(s_us)), dict(t0=e(4) + .25, f=live(s_look)), dict(t0=w(5) - .3, f=live(s_run)),
            dict(t0=w(6) - .3, f=live(s_what)), dict(t0=w(7) - .3, f=live(s_filling)), dict(t0=w(8) - .3, f=live(s_name)), dict(t0=w(9) - .3, f=live(s_bottle)), dict(t0=w(10) - .3, f=live(s_jump)), dict(t0=w(11) - .3, f=live(s_doors)), dict(t0=w(12) - .3, f=live(s_cloud))]


def morning(seed, k=1.6, look="sea", clear=2.2, amp=.06, n=15000):
    h = I.lava(look=look, k=k, seed=seed, amp=amp, clear=clear, stones=26)
    ME = I.Meadow(n, (0, 8), 10, h, 5, (.08, .26))
    return h, lambda t: ME.set(20, t)


def sitting(loc, s=.55, rot=0.):
    """A gull with folded wings, sitting."""
    E, WG, H, SE, P = G13.gull(loc, s)
    E.rotation_euler.z = rot
    G13.fold(WG)
    return E, WG, H, SE, P


def gate(loc, h, s=.55):
    """The stump of the barrier, open a hand's breadth never again: the nest and the gull on the pole. Returns (barrier, gull)."""
    x, y = loc
    B = I.Barrier((x, y, h(x, y)), 1.05, h=1.0, broken=True)
    I.nest((x + .55, y, h(x, y) + 1.0), .24, 3, None, 3)
    return B, sitting((x + .55, y + .02, h(x, y) + 1.22), s)


def caw(P, k):
    U, D_, _ = P
    U.rotation_euler.x, D_.rotation_euler.x = -.22 * k, .42 * k


def s_why(S, T):
    """Burghi, why do you not open the barrier? A clear morning, dew, green all round; Ziad stands before the closed stump of the barrier with his bag, checks his watch, raises both hands."""
    h, tick = morning(131)
    B, (E, WG, H, SE, P) = gate((.30, 2.35), h)
    b = I.burghi()
    z = I.ziad((-.60, 1.70, h(-.60, 1.70) + .01), .40)
    BG = K.empty("bg", (-1.02, 1.55, h(-1, 1.5)))
    K.prim("cube", "bg", A.LEATH(), BG, loc=(0, 0, .22), scale=(.24, .13, .19), size=2, bevel=.05)
    K.tube("bg", [(-.09, 0, .40), (0, 0, .50), (.09, 0, .40)], .016, I.GOLD(), BG)
    I.key(1.5, (0, 1.8, 1.3))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.3)
        H.rotation_euler.z = -.5 + .2 * s
        zi(T, t, z, (.44, -.30, 1.30 + .06 * s, -1.4, .8), (-.42, -.30, 1.26 - .05 * s, -1.4, .8), ease(seg(u, .05, .25)), yaw=.45, brows=.4, blink=lt - 1.1, tilt=.04 * s)
        bu(T, t, lt, b, 1.30, 1.95, -.65, z=h(1.3, 1.95) + .03, look=(-.7, .2), wide=.4, brow=-.3, tilt=.05 * s, arms=(1.2, 1.2), blink=lt - 1.8)
        cam((lerp(-1.1, .55, ease(u)), lerp(-1.20, -.90, u), lerp(1.30, 1.45, u)), (.08, 1.9, lerp(1.10, 1.14, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nest(S, T):
    """I cannot; there is a nest on it! Close: on the red and yellow pole sits a nest, a gull on three eggs, who looks at us sternly; Burghi's head rises behind it, a claw at the mouth: psst."""
    h, tick = morning(132)
    B, (E, WG, H, SE, P) = gate((-.62, 1.15), h, .60)
    b = I.burghi()
    I.key(1.45, (0, 1.4, 1.3))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.3)
        k = ease(seg(u, .05, .30))
        H.rotation_euler = (.05 * s, 0, .7 * math.sin(lt * 1.2))
        E.location.z = h(-.62, 1.15) + 1.22 + .008 * s
        caw(P, abs(math.sin(lt * 10)) * (.70 < u < .88))
        bu(T, t, lt, b, .42, 1.85, -.28, z=lerp(-.5, h(.4, 1.8) + .10, k), look=(-.5, -.2), wide=.9, brow=.5, nod=.06, tilt=.09 * s, arms=(2.05, 1.1), blink=lt - 1.5)
        cam((lerp(-.75, .35, ease(u)), lerp(-.55, -.35, u), lerp(1.35, 1.45, u)), (.12, 1.4, lerp(1.26, 1.28, u)), 25, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_need(S, T):
    """I think the island does not need an officer. Ziad turns with a wide arm: behind him everything runs by itself: puffins in a queue, one lets the other go first; seals; plants; gulls feed; he smiles."""
    h, tick = morning(133, 1.65, "lemon")
    z = I.ziad((-.55, 1.75, h(-.55, 1.75) + .01), .10)
    PF = [I.Puffin((0, 0, 0), -PI / 2 + .3, 1.25) for _ in range(6)]
    SL = I.Seal((1.75, 4.3, h(1.75, 4.3)), -.6, 1.2)
    GS = [sitting((x, y, h(x, y) + .24), .5, r) for x, y, r in ((-2.0, 3.6, .6), (2.6, 3.4, -.5))]
    for (x, y) in ((-2.0, 3.6), (2.6, 3.4)):
        I.nest((x, y, h(x, y) + .04), .28, 5, None, 0)
    G = I.Gulls(14, I.circle(14, (0, 11, 5), (2, 6), 1.2, .5, 6), 1.2)
    I.key(1.55, (0, 2, 1.3))

    def anim(t, lt, u):
        tick(t)
        G.act(lt)
        s = math.sin(lt * 2.1)
        for i, p in enumerate(PF):
            f = (i / 6 + lt * .05) % 1
            x = lerp(-1.8, 2.7, f)
            y = 2.95 + .15 * math.sin(f * 7)
            p.E.location = (x, y, h(x, y) + .04 * abs(math.sin(lt * 9 + i)))
            p.E.rotation_euler.z = PI / 2 - .5
            p.act(t + i, (-.4 * math.sin(lt * .8 + i), .1), 0, 1.)
        SL.act(t, (.3 * s, 0), .3 + .2 * s, 0)
        for i, (E, WG, H, SE, P) in enumerate(GS):
            H.rotation_euler.z = .5 * math.sin(lt * 1.3 + i * 2)
        k = ease(seg(u, .10, .60))
        zi(T, t, z, (lerp(.10, .60, k), lerp(-.44, -.10, k), 1.24 + .12 * k + .04 * s, -1.3, .8), (-.40, -.28, 1.14 - .03 * s, -1.1, .4), 1., yaw=.40 * k - .45 * seg(u, .68, .82), brows=.4, blink=lt - 1.3)
        cam((lerp(-1.1, .85, ease(u)), lerp(-1.15, -.85, u), lerp(1.40, 1.55, u)), (lerp(-.05, .20, u), 2.4, lerp(1.05, 1.08, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_cap(S, T):
    """You are right; she knows whom to let in. Burghi takes off the officer's cap, looks at it, lays it upside down on a rock: a puffin climbs in and turns round three times: a perfect nest."""
    h, tick = morning(134, 1.55, "lemon")
    b = I.burghi(False)
    RK = M.chunk(None, .40, 4, I.LAVA(), .62, 5)
    RK.location = (-.52, .95, .06)
    top = .33
    CP = I.officer(None, 1.0)
    PF = I.Puffin((0, 0, 0), 0, .92)
    I.key(1.45, (0, 1.1, 1.1))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.3)
        a, c = ease(seg(u, .08, .26)), ease(seg(u, .34, .52))
        bu(T, t, lt, b, .30, 1.35, -.45, z=h(.3, 1.3) + .03, look=(-.6, -.6 * a), wide=.5, brow=.7, nod=.10 + .10 * c, tilt=.10 * s, arms=(lerp(2.5, 1.45, a), 1.1), blink=lt - 1.2)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world @ Vector((0, .02, .41))
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((.02, -.10, .06))
        q = Vector((-.52, .93, top + .235))
        CP.location = H.lerp(p, a).lerp(q, c) + Vector((0, 0, .18 * math.sin(PI * c)))
        CP.rotation_euler = (-.08 - .25 * a * (1 - c) + 3.14 * c, .08 * (1 - a), -.45 * (1 - c) + .2 * c)
        g = seg(u, .58, .74)
        PF.E.location = Vector((-1.5, 1.1, h(-1.5, 1.1))).lerp(Vector((-.52, .93, top + .07)), g) + Vector((0, 0, .55 * math.sin(PI * g)))
        PF.E.rotation_euler.z = lerp(PI / 2, .1, g) + 6.28 * ease(seg(u, .76, .92))
        PF.act(t, (0, .2), .5 * (u > .92), .5 * (g > 0), .9 * (0 < g < 1))
        cam((lerp(-1.0, .20, ease(u)), lerp(-.85, -.65, u), lerp(1.15, 1.10, u)), (-.06, 1.1, lerp(.95, .82, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_us(S, T):
    """But... who allowed US to come in? Ziad slowly lifts a finger to his own chest; his smile goes; behind him the gull, the puffin, the seal all turn their heads to us at once."""
    h, tick = morning(135, 1.55, "lemon")
    z = I.ziad((0, 1.45, h(0, 1.45) + .01), .02)
    GS = [sitting((x, y, h(x, y) + .22), .55, 0) for x, y in ((-.95, 2.4), (1.05, 2.7))]
    for x, y in ((-.95, 2.4), (1.05, 2.7)):
        I.nest((x, y, h(x, y) + .04), .28, 5, None, 0)
    PF = I.Puffin((.62, 2.0, h(.62, 2.)), 0, 1.3)
    SL = I.Seal((-1.7, 3.4, h(-1.7, 3.4)), .1, 1.3)
    I.key(1.45, (0, 1.6, 1.4))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .62, .70))
        s = math.sin(lt * 2.0)
        for i, (E, WG, H, SE, P) in enumerate(GS):
            H.rotation_euler.z = lerp(1.2 * (-1) ** i, 0, k)
        PF.act(t, (lerp(-1., 0, k), 0), 0, 0)
        SL.act(t, (lerp(.9, .15, k), 0), .5, 0)
        zi(T, t, z, (.05, -.25, 1.32 + .012 * s, .3, .3), (-.42, -.28, 1.20 + .05 * s, -1.3, .8), ease(seg(u, .05, .3)), yaw=.06 * s, pitch=.05 * k, brows=lerp(.2, .9, k), lids=.4 * k, blink=lt - .9)
        cam((lerp(-.55, .30, ease(u)), lerp(-.70, -.40, u), lerp(1.45, 1.55, u)), (.02, 1.6, lerp(1.28, 1.36, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_look(S, T):
    """They look at each other; the siren of scene one: a red-orange light sweeps over both faces; the barrier behind them, all by itself, falls shut."""
    h, tick = morning(136, 1.45, "lemon")
    z = I.ziad((-.55, 1.45, h(-.55, 1.45) + .01), .75)
    b = I.burghi(False)
    B, (E, WG, H, SE, P) = gate((-.45, 3.0), h)
    PL = K.empty("pl", (1.35, 2.6, h(1.35, 2.6)))
    K.tube("pl", [(0, 0, 0), (0, 0, 1.75)], .035, A.WOOD(), PL)
    LP = K.prim("uv_sphere", "lp", K.pbr("sir", (1, .2, .02), .2, emit=(1, .12, .006), es=2.), PL, loc=(0, 0, 1.86), scale=(.10, .10, .12), segments=30, ring_count=18)
    l = K.light("SPOT", (1.35, 2.5, 1.9), 900, (1, .20, .03), .05, (0, 1.4, 1.2), angle=50, blend=.5)
    I.key(1.3, (0, 1.6, 1.3))
    e0 = bpy.data.materials["sir"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]

    def anim(t, lt, u):
        tick(t)
        a = lt * 5
        l.rotation_euler = (PI / 2 - .25, 0, a)
        e0.default_value = 1.2 + 1.2 * max(0, math.cos(a - 2.6))
        s = math.sin(lt * 2)
        k1, k2 = ease(seg(u, .05, .20)), ease(seg(u, .42, .55))
        zi(T, t, z, (.40, -.28, 1.18, -1.2, .6), (-.40, -.28, 1.16, -1.2, .6), .6, yaw=lerp(-.5, .15, k1) - .85 * k2, brows=.9, lids=.6, blink=lt - .7)
        bu(T, t, lt, b, .52, 1.40, lerp(.3, -.55, k1) + .55 * k2, z=h(.5, 1.4) + .03, look=(lerp(-.9, .0, k2), .2), wide=1.2, brow=.9, tilt=.03 * s, arms=(1.1, 1.1), blink=lt - 1.0)
        H.rotation_euler.z = .3 * s
        cam((lerp(.35, -.30, ease(u)), lerp(-.75, -.95, u), lerp(1.35, 1.30, u)), (.02, 1.5, lerp(1.22, 1.20, u)), 25, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_run(S, T):
    """Nobody! Come, let us run! Where is my sandwich? Burghi dashes left, right, looks under a stone, under the seal; Ziad grabs the bag and runs towards us; grass flies."""
    h, tick = morning(137, 1.5, "lemon")
    b = I.burghi(False)
    z = I.ziad((0, 3, 0), 0)
    SL = I.Seal((1.1, 2.7, h(1.1, 2.7)), -.4, 1.1)
    BG = K.empty("bg", (0, 0, 0))
    K.prim("cube", "bg", A.LEATH(), BG, loc=(0, 0, -.28), scale=(.22, .12, .17), size=2, bevel=.05)
    K.tube("bg", [(-.09, 0, -.12), (0, 0, 0), (.09, 0, -.12)], .016, I.GOLD(), BG)
    GR = W.Dots(700, (.10, .32, .05), .0, "gr")
    d = np.random.default_rng(3).random((700, 5))
    I.key(1.45, (0, 2, 1.2))

    def anim(t, lt, u):
        tick(t)
        ph = lt * 12
        y = lerp(4.6, 1.7, ease(u))
        x = -.75 + .10 * math.sin(lt * 3)
        z.location = (x, y, h(x, y) + .02 + .07 * abs(math.sin(ph)))
        z.rotation_euler.y = .05 * math.sin(ph)
        zi(T, t, z, (.42, -.30 - .22 * math.sin(ph), 1.20 + .10 * math.sin(ph), -1.2, .5), (-.40, -.22 + .14 * math.sin(ph), 1.02, .0, .2), 1., yaw=.45 * seg(u, .3, .4), brows=.9, blink=lt - 1.2)
        BG.location = z.matrix_basis @ Vector((-.41, -.24 + .14 * math.sin(ph), 1.02))
        BG.rotation_euler = (.5 * math.sin(ph), 0, 0)
        W_ = [(0, (.6, 1.4)), (.25, (1.25, 1.7)), (.45, (.05, 1.25)), (.62, (.95, 2.0)), (.8, (.45, 1.2)), (1.01, (.55, 1.1))]
        for (a, p), (c, q) in zip(W_, W_[1:]):
            if a <= u < c:
                f = ease((u - a) / (c - a))
                bx, by = lerp(p[0], q[0], f), lerp(p[1], q[1], f)
                v = q[0] - p[0]
                break
        s = math.sin(lt * 14)
        bu(T, t, lt, b, bx, by, .5 * (1 if v > 0 else -1) * math.sin(PI * f), z=h(bx, by) + .03 + .02 * abs(s), look=(.8 * (1 if v > 0 else -1), -.5), wide=1.1, brow=.9, nod=.14, tilt=.16 * (1 if v > 0 else -1) * math.sin(PI * f), arms=(2.0 + .4 * s, 2.0 - .4 * s), blink=lt - 2.)
        SL.act(t, (.8 * (bx - .7), -.2), .5, .4)
        g = (d[:, 0] + lt * 1.7) % 1
        GR.set(np.column_stack([bx + .7 * (d[:, 1] - .5) * (1 + g), by + .2 + .3 * (d[:, 2] - .5), h(bx, by) + .03 + 1.2 * g * d[:, 3] - 1.1 * g * g * d[:, 3]]), (.005 + .010 * d[:, 4]) * (1 - g) + 1e-5)
        cam((lerp(-.7, .55, ease(u)), lerp(-1.1, -1.3, u), lerp(1.15, 1.35, u)), (.10, 2.0, lerp(1.0, 1.05, u)), 21, roll=lerp(-.07, .07, u) + .012 * math.sin(ph))
        return {}
    return anim


def sandwich(par=None, open_=False):
    """The sandwich: two slices of bread, cheese, tomato slices, leaf. Returns (E, top slice)."""
    E = K.empty("sw", (0, 0, 0), par)
    br, cr = R.mat("brd", (.74, .46, .17), .85, bump=.8, bscale=45, sss=.08), R.mat("brc", (.40, .17, .045), .8, bump=.4, bscale=30)

    def slice_(z_, p):
        e = K.empty("sl", (0, 0, z_), p)
        for m, s, dz in ((cr, 1., 0), (br, .94, .004)):
            P = [(s * .26 * math.cos(a) * (1 + .10 * (math.sin(a) > .2)), s * .22 * math.sin(a) + s * .05 * (math.sin(a) > .2), dz + q) for q in (-.026, .026) for a in [2 * PI * i / 48 for i in range(48)]]
            K.mesh("sl", P, [tuple(range(47, -1, -1)), tuple(range(48, 96))] + [(i, (i + 1) % 48, 48 + (i + 1) % 48, 48 + i) for i in range(48)], m, e, smooth=False)
        return e
    slice_(0, E)
    K.prim("cube", "ch", R.mat("chs", (.88, .52, .06), .5, sss=.2), E, loc=(0, .0, .046), rot=(0, 0, .3), scale=(.21, .20, .014), size=2, bevel=.006)
    for i, (x, y) in enumerate(((-.11, -.05), (.10, -.07), (.0, .10))):
        K.prim("cylinder", "ts", I.TOM(), E, loc=(x, y, .074 + .003 * i), radius=.105, depth=.022, vertices=50, bevel=.006)
        for j in range(5):
            a = j * 1.257
            K.prim("uv_sphere", "tp", R.mat("tsd", (.86, .58, .16), .45, coat=.4, sss=.1), E, loc=(x + .058 * math.cos(a), y + .058 * math.sin(a), .087 + .003 * i), rot=(0, 0, a), scale=(.024, .012, .005), segments=14, ring_count=8)
    for i in range(12):
        a = i * .524
        K.prim("uv_sphere", "lf", I.GREEN(), E, loc=(.23 * math.cos(a), .20 * math.sin(a), .032 + .010 * (i % 2)), rot=(.3 * math.sin(i), .3 * math.cos(i), a), scale=(.075, .055, .010), segments=20, ring_count=10)
    return E, slice_(.125, E)


def s_what(S, T):
    """A sandwich? And what is in it? Ziad stops dead, one foot in the air, turns the head very slowly; behind him Burghi has found it, holds it up like a cup."""
    h, tick = morning(138, 1.5, "lemon")
    z = I.ziad((-.50, 1.35, h(-.5, 1.35) + .01), .30)
    b = I.burghi(False)
    E, top = sandwich()
    I.key(1.45, (0, 1.6, 1.3))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.4)
        k = ease(seg(u, .20, .55))
        zi(T, t, z, (.42, -.32, 1.28 + .03 * s, -1.4, .8), (-.42, -.22, 1.20 - .03 * s, -1.3, .8), 1., yaw=lerp(-.35, .62, k), pitch=.03, brows=lerp(.3, .95, k), lids=.5 * k, blink=lt - .8, tilt=.05 * k)
        bu(T, t, lt, b, .62, 2.15, -.25, z=h(.6, 2.1) + .05 + .05 * abs(math.sin(lt * 6)), look=(.2, .8), wide=.6, brow=.4, nod=-.16, tilt=.08 * math.sin(lt * 6), arms=(2.75, 2.75), blink=lt - 1.4)
        bpy.context.view_layer.update()
        p, q = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        E.location, E.rotation_euler = (p + q) / 2 + Vector((0, -.04, .12)), (.55, .06 * math.sin(lt * 6), 0)
        E.scale = (1.15,) * 3
        cam((lerp(-.80, .40, ease(u)), lerp(-.85, -.60, u), lerp(1.35, 1.50, u)), (.05, 1.6, lerp(1.22, 1.30, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_filling(S, T):
    """Cheese... and tomatoes! From near: Burghi lifts the upper slice: cheese; and red slices full of golden seeds; one seed falls slowly, plip, on the black ground; all three (Ziad, Burghi, the gull) follow it with their eyes."""
    h, tick = morning(139, 1.5, "lemon", 1.4)
    b = I.burghi(False)
    z = I.ziad((-.72, 1.75, h(-.72, 1.75) + .01), .50)
    E, top = sandwich()
    E.scale = (1.35,) * 3
    G_, WG, H, SE, P = sitting((.95, 1.75, h(.95, 1.75) + .62), .6, -.5)
    K.tube("ps", [(.95, 1.78, 0), (.95, 1.78, .52)], .05, A.WOOD(), None)
    SD = K.prim("uv_sphere", "sd", R.mat("tsd", (.86, .58, .16), .45), None, scale=(.022, .014, .030), segments=20, ring_count=12)
    I.key(1.45, (0, 1.2, 1.1))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .18, .40))
        g = seg(u, .55, .80)
        s = math.sin(lt * 2.4)
        E.location, E.rotation_euler = (.0, .72, .98 + .01 * s), (.62, 0, .06 * s)
        top.location, top.rotation_euler = (0, .20 * k, .125 + .10 * k), (.95 * k, 0, 0)
        bu(T, t, lt, b, .12, 1.32, 0, z=h(.1, 1.3) + .06, look=(-.1, -.3 - .6 * g), wide=lerp(.3, 1.2, seg(u, .45, .55)), brow=lerp(.2, .9, seg(u, .45, .55)), nod=.12 + .20 * g, tilt=.05 * s, arms=(1.55, 1.55), blink=lt - 1.0)
        zi(T, t, z, (.36, -.34, 1.10, -1.1, .6), (-.40, -.26, 1.12, -1.1, .5), .7, yaw=.45, pitch=.10 + .22 * g, brows=.9, lids=.4, blink=lt - 1.3)
        H.rotation_euler = (.35 * g, 0, -.3)
        SD.location = (.05, .52, lerp(.92, h(.05, .5) + .02, g ** 1.7) if u > .5 else -3)
        SD.rotation_euler = (9 * g, 5 * g, 0)
        cam((lerp(-.50, .30, ease(u)), lerp(-.55, -.62, u), lerp(1.45, 1.25, u)), (.0, 1.05, lerp(1.02, .84, seg(u, .5, .9))), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_name(S, T):
    """And you, if an island were born in front of you, what would you call it? Ziad right before us; in his open palms a tiny new island smokes in a drop of sea, with two eyes, and looks up at you; an empty name sign beside it."""
    tick, sh = I.sea(.12, look="lemon", k=1.55, w=16)
    M.chunk(None, 1.3, 3, I.LAVA(), .26, 5).location = (0, 1.9, -.24)
    z = I.ziad((0, 1.75, .08), .0)
    D_ = K.empty("dp", (0, 0, 0))
    K.prim("uv_sphere", "dp", K.pbr("sea_m", (.012, .16, .105), .06, coat=1.), D_, scale=(.25, .23, .115), segments=60, ring_count=26)
    BY = I.Baby((0, 0, .070), .125, D_)
    SG = K.empty("sg", (.15, -.05, .085), D_)
    K.tube("sg", [(0, 0, 0), (0, 0, .17)], .006, A.WOOD(), SG)
    K.prim("cube", "sg", A.CREAM(), SG, loc=(0, -.006, .19), scale=(.065, .005, .035), size=2, bevel=.004)
    q_ = K.tube("sg", [(.018, -.014, .200), (.002, -.014, .214), (-.016, -.014, .203), (-.008, -.014, .190), (-.001, -.014, .181)], .0042, I.VERM(), SG)
    K.prim("uv_sphere", "sg", I.VERM(), SG, loc=(-.001, -.014, .170), radius=.0055, segments=12, ring_count=8)
    SM = W.Dots(700, (.10, .085, .06), .0, "sm", D_)
    d = np.random.default_rng(3).random((700, 5))
    I.key(1.5, (0, 1.6, 1.4))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 1.9)
        zi(T, t, z, (.15, -.44, 1.20 + .012 * s, .2, .1), (-.15, -.44, 1.20 + .012 * s, .2, .1), 1., yaw=.10 * s, pitch=lerp(.18, .02, seg(u, .15, .3)), brows=.5, blink=lt - 1.7, tilt=.06 * s)
        D_.location = z.matrix_basis @ Vector((0, -.52, 1.275 + .012 * s))
        BY.act(lt, (.4 * math.sin(lt * 1.3), .35), 1., .3 + .3 * abs(math.sin(lt * 4)))
        g = (d[:, 0] + lt * .6) % 1
        a = 6.283 * d[:, 1]
        SM.set(np.column_stack([(.015 + .06 * g * d[:, 2]) * np.cos(a) - .22 * g, (.015 + .06 * g * d[:, 2]) * np.sin(a) - .10 * g, .18 + .13 * g]), (.002 + .005 * g * d[:, 3]) * np.minimum(1, (1 - g) * 4) + 1e-5)
        cam((lerp(-.42, .32, ease(u)), lerp(-.05, .18, u), lerp(1.62, 1.55, u)), (.02, 1.4, lerp(1.42, 1.44, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bottle(S, T):
    """Write to us in the comments! And follow us, before they inspect us! A bottle post by the sea: Burghi fishes bottles with papers out of the surf, hands full; three scientists with brushes run up behind him; he throws everything in the air and wheels off."""
    tick, sh = I.sea(.14, look="lemon", k=1.55, w=16)
    K.terrain("bh", I.LAVA(), (18, 10), 170, lambda a, b_: .22 + .07 * K.fbm(a, b_, 4, 4) - .7 * max(0, math.tanh((b_ - 1.6 + .3 * math.sin(a)) * .9)), None).location = (0, 1.2, -.12)
    b = I.burghi(False)
    MS = [A.Man((0, 0, 0), 0, c, hat=ht, beard=bd, glasses=g, s=.95) for c, ht, bd, g in (((.10, .24, .15), "cap", (.42, .20, .05), True), ((.55, .30, .04), None, (.12, .06, .02), False), ((.45, .10, .03), "ear", None, True))]
    gm = K.pbr("btg", (.10, .50, .22), .04, alpha=.45, coat=1.)
    BO = []
    q = random.Random(3)
    for i in range(16):
        e = K.empty("bo", (0, 0, 0))
        V.lathe("bo", [(0, 0), (.055, .0), (.058, .17), (.022, .23), (.022, .29), (0, .29)], gm, e, n=30)
        K.prim("cylinder", "bo", A.LEATH(), e, loc=(0, 0, .30), radius=.020, depth=.05, vertices=16)
        K.prim("cylinder", "bo", A.PAPER(), e, loc=(0, 0, .09), rot=(.1, 0, 0), radius=.028, depth=.15, vertices=20)
        BO.append((e, q.uniform(-1, 1), q.uniform(-.4, .6), q.uniform(1.8, 2.9), q.uniform(-7, 7)))
    I.key(1.5, (0, 1.6, 1.2))

    def anim(t, lt, u):
        tick(t)
        th = u > .58
        g = max(0, u - .58) * 3.0
        s = math.sin(lt * 8)
        x = lerp(-.10, -.02, u) + 2.6 * max(0, u - .80) * 2
        bu(T, t, lt, b, x, 1.10, .1 + .2 * math.sin(lt * 2) + 1.3 * seg(u, .78, .84), z=.16 + .02 * abs(s), look=(0, .1) if not th else (.8, .3), wide=.5 + .7 * th, brow=.5, tilt=.06 * s - .15 * seg(u, .78, .86), arms=(2.1 + .15 * s, 2.1 - .15 * s) if not th else (2.9, 2.9), blink=lt - 1.6)
        for i, (e, vx, vy, vz, r) in enumerate(BO):
            if i < 8:
                a = -1.2 + 2.4 * i / 7
                p0 = Vector((x + .42 * math.sin(a), .74, .82 + .26 * math.cos(a) + .012 * math.sin(lt * 9 + i)))
                e.location = p0 + (Vector((vx * g, vy * g, vz * g - 2.0 * g * g)) if th else Vector())
                e.rotation_euler = (.2 + r * g, .7 * a + r * g * .5, 0)
            else:
                xx = -2.2 + .60 * (i - 8)
                yy = 3.0 + .3 * math.sin(i * 2)
                e.location = (xx + .1 * math.sin(lt + i), yy, sh(xx, yy, t) - .06)
                e.rotation_euler = (.5 + .2 * math.sin(lt * 1.6 + i), .3 * math.sin(lt * 1.3 + i), i)
        for j, m_ in enumerate(MS):
            f = ease(seg(u, .48 + .03 * j, .98))
            mx, my = lerp(-4.4, -.95 - .55 * j, f), 1.9 + .32 * j
            m_.E.location, m_.E.rotation_euler.z = (mx, my, .10), PI / 2 - .35
            m_.z0 = .10
            m_.walk(lt * 15 + j, 1.3)
            for qq in (-1, 1):
                m_.arm(qq, (qq * .22, -.36, 1.25 + .14 * math.sin(lt * 13 + j + qq)))
            m_.look(.2, 0, 1.2, .8)
        cam((lerp(-.75, .55, ease(u)), lerp(-1.15, -.95, u), lerp(1.15, 1.35, u)), (.0, 1.6, lerp(1.0, 1.05, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def clouds(n=9000, c=(0, 8, 0), r=(3., 2., 1.2), seed=3, col=(.10, .12, .10), s=(.10, .34), lit=None):
    """A thunder cloud of soft balls: many lumps. Returns the Dots object's set(lt, k)."""
    O = W.Dots(n, col, .0, "cld")
    q = np.random.default_rng(seed)
    L_ = q.normal(0, 1, (46, 3))
    L_ /= np.linalg.norm(L_, axis=1)[:, None]
    L_ *= (q.random(46) ** .33)[:, None]
    i = q.integers(0, 46, n)
    d = q.normal(0, 1, (n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    P = L_[i] * np.array(r) + d * (.42 + .30 * q.random(n) + .10 * np.sin(5 * d[:, 0] + i) * np.sin(6 * d[:, 2]))[:, None] * np.array((1., .9, .75)) * r[2] * .75
    w = q.random((n, 3))

    def f(lt, k=1., c2=None):
        p = P * k + np.array(c2 or c)
        p = p + .06 * np.sin(lt * .9 + 6.28 * w) * r[2]
        O.set(p, (s[0] + (s[1] - s[0]) * w[:, 0] ** 2) * r[2] * .55 * k)
    return f


def pilot(par=None, s=1.):
    """The man of the next film: a green flying suit, white helmet with a dark visor, orange life vest. Limbs: act(t, k)."""
    E = K.empty("plt", (0, 0, 0), par)
    E.scale = (s,) * 3
    m, o_ = R.mat("pls", (.12, .17, .07), .85, bump=.5, bscale=40), R.mat("plo", (.80, .25, .02), .7, bump=.3, bscale=30)
    K.prim("uv_sphere", "pl", m, E, loc=(0, 0, .0), scale=(.20, .15, .30), segments=36, ring_count=24)
    K.prim("uv_sphere", "pl", o_, E, loc=(0, -.015, .06), scale=(.212, .165, .19), segments=36, ring_count=24)
    H = K.empty("plh", (0, -.02, .40), E)
    K.prim("uv_sphere", "pl", A.CREAM(), H, scale=(.155, .165, .165), segments=40, ring_count=26)
    K.prim("uv_sphere", "pl", mat_skin(), H, loc=(0, -.050, -.035), scale=(.120, .130, .115), segments=36, ring_count=22)
    K.prim("uv_sphere", "pl", K.pbr("plv", (.03, .05, .04), .08, coat=1.), H, loc=(0, -.045, .045), scale=(.142, .135, .070), segments=36, ring_count=20)
    MO = K.prim("uv_sphere", "pl", A.BLACK(), H, loc=(0, -.172, -.075), scale=(.035, .014, .03), segments=20, ring_count=12)
    LM = []
    for q in (-1, 1):
        for up in (1, 0):
            LM.append((K.tube("pm", [(0, 0, 0)] * 3, .068 if up else .080, m, E, [1.1, 1, .8]), K.prim("uv_sphere", "pb", A.LEATH(), E, scale=(.062, .062, .07) if up else (.075, .13, .07), segments=22, ring_count=14), q, up))

    def act(t, k=1.):
        for i, (c, h_, q, up) in enumerate(LM):
            a = math.sin(t * 9 + i * 1.7)
            if up:
                p = [Vector((q * .17, 0, .20)), Vector((q * .40, -.05, .34 + .08 * a)), Vector((q * (.52 + .04 * a), -.08, .60 + .12 * a))]
            else:
                p = [Vector((q * .09, 0, -.22)), Vector((q * (.18 + .05 * a), -.14, -.46)), Vector((q * (.20 + .10 * a), .02 + .12 * a, -.74))]
            A.pts(c, p)
            h_.location = p[2]
        MO.scale.z = .02 + .025 * abs(math.sin(t * 5))
    return E, act


def mat_skin():
    return R.mat("ms.46", (.46, .22, .11), .55, sss=.12)


def s_jump(S, T):
    """And in the next film... a man jumped from his plane, and a cloud locked him in! High up, last light: a small jet with a smoking engine goes over the edge of a gigantic dark cloud tower; a tiny pilot falls out of it, turns, limbs spread; the cloud opens like a mouth, snap."""
    I.air("pre", 3.0)
    LW = clouds(36000, (0, 13, -4.2), (9., 5., 2.4), 3, (.12, .16, .13), (.05, .20))
    HI = clouds(16000, (4.6, 17, 1.6), (3.0, 2.5, 3.4), 5, (.10, .14, .12), (.05, .18))
    J = K.empty("jet", (0, 0, 0))
    m = K.pbr("jtm", (.42, .46, .38), .35, .5)
    V.lathe("jt", [(0, -1.6), (.10, -1.35), (.20, -.8), (.25, 0), (.24, .8), (.17, 1.35), (.15, 1.4), (0, 1.38)], m, J, n=50).rotation_euler = (0, PI / 2, 0)
    K.prim("uv_sphere", "jt", K.pbr("jtg", (.9, .6, .2), .05, coat=1.), J, loc=(-.72, 0, .20), scale=(.38, .13, .15), segments=36, ring_count=20)
    for q in (-1, 1):
        K.mesh("jt", [(-.45, q * .2, 0), (.35, q * 1.25, 0), (.65, q * 1.25, 0), (.55, q * .2, 0)], [(0, 1, 2, 3)], m, J, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
        K.mesh("jt", [(.95, q * .12, .1), (1.4, q * .55, .1), (1.6, q * .55, .1), (1.45, q * .12, .1)], [(0, 1, 2, 3)], m, J, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .04
    K.mesh("jt", [(.75, 0, .2), (1.35, 0, .85), (1.65, 0, .85), (1.5, 0, .15)], [(0, 1, 2, 3)], I.VERM(), J, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
    SM = W.Dots(2600, (.045, .042, .034), .0, "sm")
    d = np.random.default_rng(3).random((2600, 5))
    PE, pact = pilot(None, 1.05)
    K.light("AREA", (-3, 0, 3), 260, (.80, 1, .80), 2, (0, 5, .6)).visible_glossy = False
    l = K.light("POINT", (1.5, 13, -2.5), 0, (.80, 1, .74), 1.)

    def anim(t, lt, u):
        LW(lt)
        HI(lt)
        k = ease(u)
        J.location = (lerp(1.5, -4.2, u), 7.2, lerp(2.0, 2.7, u))
        J.rotation_euler = (.25 * math.sin(lt * 1.3), .10, 0)
        g = d[:, 0]
        SM.set(np.column_stack([J.location.x + 1.4 + 5.5 * g + .2 * (d[:, 1] - .5), 7.2 + (.1 + .5 * g) * (d[:, 2] - .5) * 2, J.location.z - .4 * g + (.1 + .5 * g) * (d[:, 3] - .5) * 2 + .1 * np.sin(6 * g - lt * 6)]), (.02 + .10 * g * d[:, 4]) * np.minimum(1, (1 - g) * 4))
        f = seg(u, .12, 1)
        PE.location = (lerp(.55, .10, f), lerp(6.4, 3.9, f), lerp(1.95, .45, f ** 1.3))
        PE.rotation_euler = (.5 + 2.2 * f, .5 * math.sin(lt * 2), 1.2 * f)
        PE.scale = (1.05 * max(.01, seg(u, .10, .14)),) * 3
        pact(lt)
        l.data.energy = 9000 * (math.exp(-((u - .55) / .018) ** 2) + .8 * math.exp(-((u - .62) / .014) ** 2) + math.exp(-((u - .90) / .02) ** 2))
        cam((lerp(-.8, .7, ease(u)), lerp(-1.6, -.6, u), lerp(1.0, 1.35, u)), (lerp(.1, .05, u), 5.5, lerp(1.35, .45, ease(u))), 22, roll=lerp(-.12, .12, u))
        return {}
    return anim


def s_doors(S, T):
    """A cloud?! And does a cloud have doors? Burghi (without cap) stands before a small cloud that hangs at head height; he knocks on it: puff, puff; finds a door handle stuck to nothing, turns it: ding-dong; a flash inside; he jumps back."""
    h, tick = morning(140, 1.5, "lemon")
    CL = clouds(9000, (.62, 1.9, 1.35), (.62, .40, .36), 7, (.52, .56, .44), (.14, .42))
    b = I.burghi(False)
    DK = K.empty("dk", (.42, 1.22, 1.18))
    K.prim("cylinder", "dk", I.GOLD(), DK, rot=(PI / 2, 0, 0), radius=.060, depth=.03, vertices=40, bevel=.008)
    HD = K.empty("hd", (0, -.03, 0), DK)
    K.tube("dk", [(0, 0, 0), (0, -.05, 0), (.06, -.06, 0), (.17, -.055, 0)], .016, I.GOLD(), HD)
    l = K.light("POINT", (.62, 1.75, 1.4), 0, (.85, 1, .70), .2)
    I.key(1.4, (0, 1.3, 1.2))

    def anim(t, lt, u):
        tick(t)
        fl = math.exp(-((u - .72) / .020) ** 2) + .7 * math.exp(-((u - .79) / .016) ** 2)
        CL(lt, 1 + .10 * fl)
        l.data.energy = 260 * fl
        kn = abs(math.sin(lt * 10)) * (u < .34)
        tr = ease(seg(u, .48, .62))
        bk = ease(seg(u, .72, .78))
        s = math.sin(lt * 2.6)
        bu(T, t, lt, b, lerp(-.22, -.45, bk), 1.18, .55, z=h(-.2, 1.2) + .03 + .15 * math.sin(PI * seg(u, .72, .84)), look=(.8, .1), wide=.6 + .8 * bk, brow=.6, tilt=.08 * s - .12 * bk, arms=(1.1 + 1.4 * bk, 1.85 + .3 * kn + .6 * bk), blink=lt - 1.2)
        HD.rotation_euler.y = 1.1 * math.sin(PI * tr) + .2 * math.sin(lt * 20) * fl
        DK.location = (.42 + .01 * s, 1.24, 1.18 + .015 * s)
        cam((lerp(-.85, .45, ease(u)), lerp(-.95, -.70, u), lerp(1.25, 1.35, u)), (.10, 1.3, lerp(1.15, 1.18, u)), 24, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_cloud(S, T):
    """No; but he stayed inside for forty minutes! Inside the cloud: green-black vaults, lightning, hail like marbles; the little pilot under his parachute is thrown up, down, up again like in a lift; the last flash shows the whole tower with a tiny lit window?... the clock on his wrist glows: forty."""
    I.air("storm", 1.2)
    WL = clouds(42000, (0, 14, 1.5), (10., 4., 6.), 9, (.075, .115, .095), (.035, .15))
    W2 = [clouds(14000, (s * 5.2, 7, 1.6), (1.5, 2.5, 3.2), 11 + s, (.060, .095, .080), (.05, .17)) for s in (-1, 1)]
    PE, pact = pilot(None, .92)
    v, n = [], 44
    for j in range(12):
        q = j / 11 * 1.35
        for i in range(n):
            a = 2 * PI * i / n
            r = 1.05 * math.sin(q) * (1 + .04 * math.cos(11 * a) * q)
            v.append((r * math.cos(a), r * math.sin(a), 1.9 + .85 * math.cos(q)))
    CH = K.mesh("ch", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(11) for i in range(n)], A.CREAM(), PE)
    CH.data.materials.append(I.VERM())
    for p in CH.data.polygons:
        p.material_index = (p.index % n) // 4 % 2
    for i in range(11):
        a = i * 2 * PI / 11
        K.tube("st", [(1.02 * math.cos(a), 1.02 * math.sin(a), 2.05), (.14 * (1 if math.cos(a) > 0 else -1), 0, .28)], .008, A.CREAM(), PE)
    HA = W.Dots(1500, (.72, .86, .74), .25, "ha")
    d = np.random.default_rng(3).random((1500, 5))
    q = random.Random(9)
    BL = []
    for b_ in range(4):
        x, z_, P = q.uniform(-3, 3), 7.0, []
        while z_ > -3:
            P.append((x, 9.5, z_))
            x += q.uniform(-.75, .75)
            z_ -= q.uniform(.5, .95)
        BL.append(K.tube("bl", P, .055, K.pbr("blt2", (1, .95, .6), .3, emit=(1, .92, .52), es=7), None))
        for c in BL[-1:]:
            c.data.splines[0].type = "POLY" if False else c.data.splines[0].type
    l = K.light("POINT", (0, 8.5, 3), 0, (.80, 1, .74), 1.)
    l2 = K.light("AREA", (-2.5, .5, 4), 520, (.80, 1, .80), 2, (0, 9, 1.6))
    l2.visible_glossy = False
    TT = (.12, .34, .58, .86)

    def anim(t, lt, u):
        WL(lt)
        for f in W2:
            f(lt)
        z_ = 1.0 + 1.0 * math.sin(lt * 2.1) + .35 * math.sin(lt * 5.3)
        PE.location = (.55 * math.sin(lt * 1.3), 4.4, z_ - .2)
        PE.rotation_euler = (.25 * math.sin(lt * 2.2), .42 * math.sin(lt * 1.7), .8 * math.sin(lt * .9))
        pact(lt)
        g = (d[:, 0] + lt * 1.3) % 1
        HA.set(np.column_stack([-4 + 8 * d[:, 1] + .8 * g, 2 + 6 * d[:, 2], -1.5 + 6 * g]), .006 + .016 * d[:, 3] ** 3)
        f = 0
        for i, (c, t0) in enumerate(zip(BL, TT)):
            k = max(math.exp(-((u - t0) / .010) ** 2), .75 * math.exp(-((u - t0 - .028) / .010) ** 2))
            c.hide_render = k < .12
            f += k
        l.data.energy = 7000 * f
        cam((lerp(-1.0, .9, ease(u)), lerp(-.8, -1.7, ease(u)), lerp(1.2, 1.6, u)), (.10 * math.sin(lt * 1.3), 4.4, lerp(1.55, 1.65, u)), 21, roll=lerp(-.16, .16, u))
        return {}
    return anim
