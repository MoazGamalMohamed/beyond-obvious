"""FILM 15, scene 15: Burghi's farm.

Lines: 0 Z come, let us go back to our size | (they grow; the towers are grass again) 1 B I am very hungry! where is my sandwich? | (the lunch box creaks open; a green glow) 2 B Ziad! it is green! and it has hair on it! | 3 Z this is a fungus, Burghi; you forgot it for days | 4 B this is not a sandwich... this is my farm! | 5 Z Burghi! do not ever eat it! |
6 B I shall not eat it; I shall sing to it! | 7 Z and you, what did you forget in your fridge until it became a farm? | 8 B tell us in the comments! and follow us, for my farm is growing! | 9 Z and in the next film... a sound in the ocean, calling for more than thirty years | 10 B and who answers it? | 11 Z we know of nobody who has answered it... until now
"""
import math
import random

try:
    import ants as A
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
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
SOURCES = [(9, 7, "Woods Hole")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bye)), dict(t0=T.we(0) + .15, f=live(s_grow)), dict(t0=w(1) - .3, f=live(s_hungry)), dict(t0=T.we(1) + .15, f=live(s_creak)), dict(t0=w(2) - .3, f=live(s_green)), dict(t0=w(3) - .3, f=live(s_fungus)), dict(t0=w(4) - .3, f=live(s_mine)), dict(t0=w(5) - .3, f=live(s_never)),
            dict(t0=w(6) - .3, f=live(s_sing)), dict(t0=w(7) - .3, f=live(s_fridge)), dict(t0=w(8) - .3, f=live(s_tell)), dict(t0=w(9) - .3, f=live(s_ocean)), dict(t0=w(10) - .3, f=live(s_listen)), dict(t0=w(11) - .3, f=live(s_nobody))]


def land(k=1., trees=24, grass=1000, **a):
    """The same wood by day, at normal size."""
    return L.Country("day", None, **dict(dict(h=lambda x, y: .10 * K.fbm(x * .7, y * .7, 2., 3) + .05 * max(0, abs(x) - 4) ** 1.4 + .04 * max(0, y - 5) ** 1.3, trees=trees, clear=((-3, 3), (-9, 4)), grass=grass, k=k, bush=26), **a))


def warm(h=0., x=1.5, k=1.):
    K.light("AREA", (x, -2.5, h + 2.2), 70 * k, (1, .84, .52), .8, (0, 0, h + 1)).visible_glossy = False


def box(loc=(0, 0, 0)):
    """Burghi's lunch box, open in front of us; returns (empty, lid)."""
    E = K.empty("lbx", loc)
    gr, ye, inn = R.mat("lbg", (.72, .16, .015), .35, coat=.7), R.mat("lby", (.90, .55, .04), .4, coat=.6), R.mat("lbi", (.62, .40, .12), .6)
    for x, y, sx, sy in ((0, -.20, .30, .015), (0, .20, .30, .015), (-.29, 0, .015, .20), (.29, 0, .015, .20)):
        K.prim("cube", "lbx", gr, E, loc=(x, y, .13), scale=(sx, sy, .13), size=2, bevel=.01)
    K.prim("cube", "lbx", inn, E, loc=(0, 0, .02), scale=(.28, .19, .015), size=2)
    K.prim("cube", "lbx", ye, E, loc=(0, -.222, .20), scale=(.045, .010, .035), size=2, bevel=.006)
    D = K.empty("lid", (0, .20, .26), E)
    K.prim("cube", "lbx", gr, D, loc=(0, -.20, .035), scale=(.305, .215, .035), size=2, bevel=.02)
    K.tube("lbx", [(-.10, -.20, .07), (-.08, -.20, .14), (.08, -.20, .14), (.10, -.20, .07)], .016, ye, D)
    return E, D


def stump(x, y, h0, r=.34, h=.52):
    K.prim("cylinder", "stp", L.WOOD(), None, loc=(x, y, h0 + h / 2 - .02), radius=r, depth=h, vertices=60, bevel=.03)
    K.prim("cylinder", "stp", R.mat("rng", (.62, .40, .16), .7, bump=.3, bscale=8), None, loc=(x, y, h0 + h - .01), radius=r * .90, depth=.02, vertices=60)
    return h0 + h


def s_bye(S, T):
    """Come, back to our size. Before the gate in the morning light the ants stand in a guard of honour with leaf sails raised; Ziad lifts the big magnifier; Burghi waves with four arms."""
    M = A.Meadow("morn", 1.15, clear=4.4, seed=130, back=(5, 34), n=85)
    A.gate(3.4, .8, 1.2)
    K.light("AREA", (-4, -5, 4), 560, (1, .82, .48), 2.2, (0, 1, 1.)).visible_glossy = False
    AN = [A.Ant(.72) for _ in range(6)]
    for i, a in enumerate(AN):
        A.hold(a, A.piece(None, .62, i + 1, i % 3), .1, .4)
    b, z = A.burghi(), A.ziad((-.42, -.75, M.h(-.4, -.7)), .1)
    X = Q.lens(None, 1.5)

    def anim(t, lt, u):
        M.set(t)
        for i, a in enumerate(AN):
            s = -1 if i % 2 else 1
            x, y = s * (1.55 + .10 * (i // 2)), .1 + .95 * (i // 2)
            a.put(x, y, M.h(x, y), -PI / 2 - s * .55)
            a.set(t + i * .2, 0, pitch=-.12 + .06 * math.sin(lt * 4 + i), brow=.5, wide=.3, blink=(lt + i * .5) % 2.5)
        zi(T, t, z, (.26, -.42, 1.40, -1.5, .3), (-.30, -.28, 1.04, -1.1, .3), ease(seg(u, .15, .35)), brows=.7, yaw=.25, blink=lt - 1.4)
        X.location, X.rotation_euler = z.matrix_world @ Vector((.26, -.52, 1.58)), (0, 0, lerp(-1.2, .4, ease(seg(u, .3, .8))))
        w = math.sin(lt * 9)
        bu(T, t, lt, b, .55, -.70, -.15 + 2.2 * math.sin(PI * seg(u, .2, .75)), z=M.h(.5, -.7) + .02, look=(.2, .2), wide=.5, brow=.8, arms=(2.5 + .3 * w, 2.5 - .3 * w), blink=lt - 1.)
        A.jiggle(t, 2.)
        cam((lerp(-1.4, .8, ease(u)), lerp(-4.6, -4.2, u), lerp(1.1, 1.6, u)), (0, 0, 1.18), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_grow(S, T):
    """They grow. The two stand still, the world rushes down round them: blades like towers sink to their hips, to their ankles; trees come walking out of the haze; suddenly birds are small."""
    W_ = land(1.05, 26, 1500)
    h0 = W_.h(0, 0)
    b, z = A.burghi(), A.ziad((-.45, -.05, h0), .15)
    warm(h0)
    skip = {W_.o, W_.grass.o}
    TR = [(o, o.location.copy(), o.scale.copy()) for o in W_.trees]

    def anim(t, lt, u):
        W_.grass.set(t)
        k = ease(seg(u, .06, .86)) ** .8
        s = 30 ** (1 - k)
        W_.grass.o.scale = (s, s, s)
        W_.grass.o.location = (0, 0, h0 * (1 - s))
        for o, p, c in TR:
            q = min(s, 6)
            o.location, o.scale = (p.x * q, p.y * q, p.z - 2.5 * (q - 1)), c * q
        sh = .012 * math.sin(lt * 50) * math.sin(PI * seg(u, .06, .86))
        zi(T, t, z, (.50, -.20, 1.10, -1.2, .4), (-.50, -.20, 1.10, -1.2, .4), 1., brows=1., yaw=.3 * math.sin(lt * 2), pitch=.18 * math.sin(lt * 2.4), blink=lt - 2.1)
        bu(T, t, lt, b, .42 + sh, -.05, -.1, z=h0 + .02, look=(.6 * math.sin(lt * 5), -.4), wide=1., brow=-.3, tilt=.08 * math.sin(lt * 8), arms=(1.9 + .3 * math.sin(lt * 9), 1.9 - .3 * math.sin(lt * 9)), blink=9)
        A.jiggle(t, 2.)
        cam((lerp(-1.6, 1.0, ease(u)), lerp(-4.2, -3.8, u), h0 + lerp(.7, 1.9, ease(u))), (0, 0, h0 + lerp(1.3, 1.05, u)), 25, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_hungry(S, T):
    """I am very hungry! Where is my sandwich? He holds his cardboard belly, it hollows; dives behind the stump, only the back wheel sticks out, spoons, tape and a sock fly; he comes up with the orange lunch box."""
    W_ = land()
    h0 = W_.h(0, 0)
    ht = stump(.55, -.15, h0, .42, .55)
    b = A.burghi()
    E, D = box()
    warm(h0)
    IT = [K.prim("uv_sphere", "itm", A.SPOON(), None, scale=(.05, .035, .012), segments=24, ring_count=12), K.prim("torus", "itm", A.TAPE(), None, major_radius=.075, minor_radius=.028, major_segments=40, minor_segments=14), L.blob(None, (0, 0, 0), .09, R.mat("sck", (.16, .42, .10), .9), 3, .5, .2, 3)]

    def anim(t, lt, u):
        W_.grass.set(t)
        d = ease(seg(u, .30, .40))
        up = ease(seg(u, .74, .86))
        q = d * (1 - up)
        sh = math.sin(lt * 26) * .03 * q
        bu(T, t, lt, b, lerp(-.45, .55, d) - .95 * up, lerp(-.35, .55, d) - .85 * up, lerp(.15, 1.2, q) * 1. + .1, z=h0 + .02 - .30 * q + sh, look=(.3, -.4 + .6 * up), wide=.7, brow=lerp(-.7, .8, up), nod=.30 * q, arms=(lerp(1.35, 1.9, up) + .15 * math.sin(lt * 8), lerp(1.35, 2.2, up)), blink=lt - .8)
        b.rotation_euler.x = .5 * q
        A.jiggle(t, 1.5 + 2 * q)
        for i, o in enumerate(IT):
            f = seg(u, .44 + .09 * i, .66 + .09 * i)
            o.location = (.55 + (-1.2, 1.1, .3)[i] * f, .45 - .7 * f, h0 + .7 + 3.6 * f * (1 - f) - .6 * f)
            o.rotation_euler = (f * 9, f * 7, 0)
            o.scale = ((1, 1, 1) if i else (.05, .035, .012)) if 0 < f < 1 else (1e-3,) * 3
        p = Vector((.55, .5, h0 + .1)).lerp(Vector((-.12, -.75, h0 + 1.05)), up)
        E.location, E.rotation_euler, E.hide_render = p, (0, .10 * math.sin(lt * 6), .15), False
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.6, -3.2, u), h0 + lerp(1.0, 1.5, u)), (.05, 0, h0 + 1.0), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_creak(S, T):
    """The lid lifts, a finger wide; green light runs along the rim; it opens further by itself; hairs with little heads look over the edge, spores rise like fireflies."""
    W_ = land(.55)
    h0 = W_.h(0, 0)
    ht = stump(0, 0, h0, .55, .62)
    E, D = box((0, 0, ht))
    E.rotation_euler.z = .22
    X = A.Sandwich(E, 1.25, True, (0, 0, .16))
    g = K.light("POINT", (0, -.02, ht + .22), 0, (.40, 1, .16), .08)
    g.visible_glossy = False
    SP = A.spores(120, ((-.5, .5), (-.4, .4), (ht + .2, ht + 1.3)), 6, (.55, 1, .22), 2.4, .006)
    warm(h0, -1.2, .7)

    def anim(t, lt, u):
        W_.grass.set(t)
        SP(t)
        k = .12 * ease(seg(u, .05, .20)) + .88 * ease(seg(u, .38, .80))
        D.rotation_euler.x = -1.75 * k + .02 * math.sin(lt * 30) * (0 < seg(u, .05, .8) < 1)
        g.data.energy = 7 * (ease(seg(u, .05, .3)) * .5 + .5 * k) * (1 + .15 * math.sin(lt * 6))
        X.set(t, lerp(.6, 1.25, k))
        cam((lerp(-.8, .45, ease(u)), lerp(-1.75, -1.35, ease(u)), ht + lerp(.28, .75, ease(u))), (0, 0, ht + lerp(.18, .20, u)), 32, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_green(S, T):
    """It is green, and it has hair! We look out of the box: past waving green hairs, his face hangs over us like a moon, lit green, eyes as wide as plates; he disappears, comes back, disappears."""
    W_ = land(.9)
    h0 = W_.h(0, 0)
    E, D = box((0, -.62, h0 + .62))
    stump(0, -.62, h0, .45, .62)
    X = A.Sandwich(E, 1.25, True, (0, 0, .16))
    D.rotation_euler.x = -2.0
    b = A.burghi()
    g = K.light("POINT", (0, -.55, h0 + 1.02), 8, (.40, 1, .16), .10)
    g.visible_glossy = False
    warm(h0, 1.6)
    E.rotation_euler.z = PI                                                             # the lid towards us would hide him: turn the box

    def anim(t, lt, u):
        W_.grass.set(t)
        X.set(t, 1.2)
        d = math.sin(PI * seg(u, .38, .60))
        bu(T, t, lt, b, .0, .05 + .5 * d, .10 * math.sin(lt * 3), z=h0 + .02 - .45 * d, look=(.2 * math.sin(lt * 4), -.7), wide=1., brow=-.8 + .3 * d, nod=.22, tilt=.08 * math.sin(lt * 7), arms=(2.3 + .4 * math.sin(lt * 11), 2.3 - .4 * math.sin(lt * 11)), blink=9)
        A.jiggle(t, 2.)
        cam((lerp(-.7, .5, ease(u)), lerp(-2.1, -1.9, u), h0 + lerp(1.15, 1.45, u)), (0, 0, h0 + lerp(1.12, 1.16, u)), 29, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_fungus(S, T):
    """This is a fungus, Burghi. Through Ziad's magnifier: the bread is a landscape: a wood of green stalks with round heads sways, one lets its dust go; behind the glass Ziad's big friendly eye."""
    W_ = land(.9)
    h0 = W_.h(0, 0)
    ht = stump(0, -.35, h0, .50, .66)
    X = A.Sandwich(None, 1.9, True, (0, -.35, ht + .10))
    z = A.ziad((.10, .55, h0), 0)
    LN = K.empty("lns", (0, 0, 0))
    K.prim("torus", "lns", Q.GOLD(), LN, rot=(PI / 2, 0, 0), major_radius=.30, minor_radius=.026, major_segments=80, minor_segments=14)
    K.prim("uv_sphere", "lns", K.pbr("gls", (.75, 1, .85), .02, coat=1., alpha=.06), LN, scale=(.29, .02, .29), segments=50, ring_count=30).visible_shadow = False
    K.tube("lns", [(.21, 0, -.21), (.42, 0, -.42)], .026, L.WOOD(), LN)
    BG = K.empty("big", (0, 0, 0), LN)                                                    # what the glass shows: the fur, eight times as big
    q = random.Random(3)
    fm = [R.mat("s_f%d" % k, c, .9, sss=.3, bump=.6, bscale=30, emit=c, es=.35) for k, c in enumerate(((.20, .50, .08), (.10, .36, .10), (.55, .62, .22)))]
    ST = []
    for i in range(34):
        r, a = .25 * math.sqrt(q.random()), q.uniform(0, 6.3)
        x, z0 = r * math.cos(a), -.05 + r * math.sin(a) * .85
        hh = min(q.uniform(.07, .15), math.sqrt(max(.001, .27 ** 2 - x * x)) - z0 - .02)
        if hh < .03 or math.hypot(x, z0) > .26:
            continue
        e = K.empty("bst", (x, .035 + .03 * q.random(), z0), BG)
        m = fm[i % 3]
        K.tube("bst", [(0, 0, 0), (.004, 0, hh * .5), (0, 0, hh)], .006, m, e)
        K.prim("uv_sphere", "bst", m, e, loc=(0, 0, hh), radius=.020, segments=24, ring_count=16)
        for k in range(12):
            h = 1 - 2 * (k + .5) / 12
            c = k * 2.4
            s = math.sqrt(1 - h * h) * .022
            K.prim("uv_sphere", "bst", m, e, loc=(s * math.cos(c), s * math.sin(c), hh + .022 * h), radius=.006, segments=10, ring_count=6)
        ST.append((e, q.uniform(0, 6)))
    b = A.burghi()
    warm(h0, -1.5)

    def anim(t, lt, u):
        W_.grass.set(t)
        X.set(t, 1.1)
        k = ease(seg(u, .05, .28))
        c = Vector((lerp(.75, -.02, k), -.78, ht + lerp(.05, .40, k) + .01 * math.sin(lt * 2)))
        LN.location, LN.rotation_euler = c, (.0, .03 * math.sin(lt * 1.7), 0)
        for e, p in ST:
            e.rotation_euler = (0, .16 * math.sin(lt * 2.2 + p), 0)
        p = z.matrix_world.inverted() @ (c + Vector((.42, .10, -.42)))
        zi(T, t, z, (min(.42, p.x), max(-.62, p.y), p.z, -1.4, .3), (-.30, -.30, 1.02, -1.1, .3), 1., brows=.4, lean=.12, yaw=-.10, pitch=.18, blink=lt - 1.5)
        bu(T, t, lt, b, -.95, .15, .75, z=h0 + .02, look=(.6, -.3), wide=.9, brow=-.5, nod=.08, arms=(1.9, 1.9), blink=lt - 1.)
        A.jiggle(t, .8)
        cam((lerp(-.8, .4, ease(u)), lerp(-2.7, -2.1, ease(u)), h0 + lerp(1.3, 1.28, u)), (0, 0, h0 + lerp(1.05, 1.12, u)), 33, roll=lerp(.05, -.05, u))
        return {}
    return anim


def plot(E):
    """A tiny farm round the sandwich: a fence, a straw hat, a scarecrow of spoons, a gate."""
    wd = R.mat("wod", (.42, .19, .035), .6, coat=.4, bump=.4, bscale=12)
    X = [(-.30 + .60 * i / 7, -.27) for i in range(8)] + [(.30, -.27 + .54 * i / 6) for i in range(1, 7)] + [(-.30, -.27 + .54 * i / 6) for i in range(1, 7)]
    for i, (x, y) in enumerate(X):
        if i in (3, 4):
            continue
        K.prim("cube", "fen", wd, E, loc=(x, y, .07), rot=(0, 0, .1 * math.sin(i)), scale=(.013, .008, .07 + .008 * (i % 3)), size=2, bevel=.003)
    for z in (.045, .095):
        for P in (((-.30, -.27), (-.06, -.27)), ((.05, -.27), (.30, -.27)), ((.30, -.27), (.30, .27)), ((-.30, -.27), (-.30, .27))):
            K.tube("fen", [(P[0][0], P[0][1], z), (P[1][0], P[1][1], z)], .007, wd, E)
    S_ = K.empty("scw", (.21, -.15, 0), E)
    K.tube("scw", [(0, 0, 0), (0, 0, .30)], .008, wd, S_)
    K.tube("scw", [(-.09, 0, .21), (.09, 0, .21)], .007, wd, S_)
    K.prim("uv_sphere", "scw", R.mat("skc", (.72, .52, .22), .9, bump=.5, bscale=40), S_, loc=(0, 0, .31), radius=.042, segments=24, ring_count=16)
    st = R.mat("str", (.72, .50, .12), .85, bump=.9, bscale=30, col2=(.50, .31, .06), cscale=9)
    V.lathe("scw", [(0, .06), (.03, .058), (.036, .01), (.075, 0), (.036, .004)], st, S_, n=40).location = (0, 0, .335)
    for s in (-1, 1):
        K.prim("uv_sphere", "scw", Q.BLACK(), S_, loc=(s * .015, -.038, .318), radius=.006, segments=10, ring_count=8)
    return S_


def s_mine(S, T):
    """This is not a sandwich, this is my farm! On the stump a farm in little: fence, scarecrow with a straw hat, in the middle the green hill; he stands behind it like a landowner, a claw on the fence."""
    W_ = land(1.)
    h0 = W_.h(0, 0)
    ht = stump(.30, -.35, h0, .52, .66)
    E = K.empty("frm", (.30, -.35, ht))
    E.scale = (1.15,) * 3
    X = A.Sandwich(E, 1.1, True, (0, .02, .08))
    S_ = plot(E)
    b = A.burghi()
    warm(h0)

    def anim(t, lt, u):
        W_.grass.set(t)
        X.set(t, 1.2)
        S_.rotation_euler = (0, .10 * math.sin(lt * 3), .3)
        k = ease(seg(u, .35, .5))
        bu(T, t, lt, b, -.42, .10, lerp(.6, .15, k), z=h0 + .02 + .05 * k * abs(math.sin(lt * 6)), look=(.5 * (1 - k), -.4 * (1 - k)), wide=.5, brow=lerp(-.3, 1., k), nod=.08 * (1 - k), arms=(1.2 + .5 * k, 1.6 + 1.0 * k), blink=lt - 1.2)
        A.jiggle(t, 1.2)
        cam((lerp(1.0, -.6, ease(u)), lerp(-2.9, -2.5, u), h0 + lerp(1.2, 1.4, u)), (.02, 0, h0 + lerp(1.0, 1.08, u)), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_never(S, T):
    """Do not ever eat it! His beak is wide open over the green hill, the fur bends in his breath; in slow motion Ziad's hand pushes in between like a goalkeeper's."""
    W_ = land(1.)
    h0 = W_.h(0, 0)
    ht = stump(.20, -.40, h0, .45, .70)
    X = A.Sandwich(None, 1.35, True, (.20, -.42, ht + .10))
    b = A.burghi()
    z = A.ziad((1.35, -.10, h0), -.95)
    warm(h0, -1.3)

    def anim(t, lt, u):
        W_.grass.set(t)
        X.set(t, 1.2)
        k = ease(seg(u, .05, .40)) * (1 - ease(seg(u, .62, .72)))
        bu(T, t, lt, b, -.42 + .14 * k, -.30, .85, z=h0 + .02, look=(.5, -.3 + .8 * seg(u, .6, .66)), wide=.5 + .5 * seg(u, .6, .66), brow=lerp(.7, -.9, seg(u, .6, .66)), nod=.20 * k, arms=(1.6, 1.8), blink=9)
        b.rotation_euler.y = .16 * k
        A.jiggle(t, 1.)
        x = lerp(1.95, 1.02, ease(seg(u, .12, .55)))
        z.location = (x, -.15, h0 + .10 * math.sin(PI * seg(u, .12, .55)))
        zi(T, t, z, (-.08, -.62, 1.13, -1.4, .1), (-.34, -.60, 1.05, -1.4, .1), ease(seg(u, .1, .35)), brows=1., lean=.20 * ease(seg(u, .15, .5)), yaw=.05, blink=9)
        cam((lerp(-1.0, .6, ease(u)), lerp(-3.1, -2.7, u), h0 + lerp(1.35, 1.25, u)), (.20, 0, h0 + 1.05), 29, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_sing(S, T):
    """I shall sing to it! One foot on the stump, a leaf for a guitar with spider strings, golden notes float up; the fur sways in time, and in the grass a row of ants sways with it, feelers together."""
    W_ = land(1.05)
    h0 = W_.h(0, 0)
    ht = stump(.62, -.30, h0, .42, .55)
    X = A.Sandwich(None, 1.4, True, (.62, -.30, ht + .10))
    b = A.burghi()
    GU = K.empty("gui", (0, 0, 0))
    wd = R.mat("wod", (.42, .19, .035), .6, coat=.4, bump=.4, bscale=12)
    V.lathe("gui", [(0, -.03), (.15, -.03), (.165, -.02), (.165, .02), (.15, .03), (0, .03)], R.mat("guo", (.70, .32, .04), .35, coat=.8), GU, n=60, sy=.86).rotation_euler = (PI / 2, 0, 0)
    V.lathe("gui", [(0, -.03), (.11, -.03), (.125, -.02), (.125, .02), (.11, .03), (0, .03)], R.mat("guo", (.70, .32, .04), .35, coat=.8), GU, n=60).rotation_euler = (PI / 2, 0, 0)
    GU.children[-1].location = (.16, 0, .06)
    K.prim("cylinder", "gui", Q.BLACK(), GU, loc=(.07, -.032, .03), rot=(PI / 2, 0, 0), radius=.045, depth=.006, vertices=36)
    K.prim("cube", "gui", wd, GU, loc=(.42, -.02, .16), rot=(0, -.35, 0), scale=(.24, .012, .022), size=2, bevel=.004)
    for i in range(4):
        d = -.012 + .008 * i
        K.tube("gui", [(-.06, -.04, -.02 + d), (.64, -.038, .24 + d)], .0016, K.pbr("gol", (.95, .62, .12), .2, 1.), GU)
    a0 = A.Ant(.20)
    AN = [a0] + [A.clone(a0) for _ in range(6)]
    nm = K.pbr("nte", (.95, .55, .05), .3, coat=.8, emit=(1, .55, .05), es=.6)
    NT = []
    for i in range(6):
        e = K.empty("nte", (0, 0, 0))
        K.prim("uv_sphere", "nte", nm, e, rot=(0, .4, 0), scale=(.045, .02, .032), segments=20, ring_count=12)
        K.tube("nte", [(.04, 0, .01), (.04, 0, .16)], .007, nm, e)
        if i % 2:
            K.prim("uv_sphere", "nte", nm, e, loc=(.13, 0, .02), rot=(0, .4, 0), scale=(.045, .02, .032), segments=20, ring_count=12)
            K.tube("nte", [(.17, 0, .03), (.17, 0, .18)], .007, nm, e)
            K.tube("nte", [(.04, 0, .16), (.17, 0, .18)], .014, nm, e)
        else:
            K.tube("nte", [(.04, 0, .16), (.09, 0, .12), (.08, 0, .07)], .008, nm, e, [1.3, 1, .4])
        NT.append(e)
    warm(h0)

    def anim(t, lt, u):
        W_.grass.set(t)
        s = math.sin(lt * 5.2)
        X.set(t, 1.25)
        X.E.rotation_euler = (0, .10 * s, 0)
        bu(T, t, lt, b, -.42 + .03 * s, -.15, .25 + .08 * s, z=h0 + .02 + .03 * abs(s), look=(.4, .3), wide=.2, brow=.8, tilt=.12 * s, nod=-.12, arms=(1.55 + .15 * math.sin(lt * 10.4), 1.55), blink=lt % 1.7)
        A.jiggle(t, 1.3)
        GU.location, GU.rotation_euler = (-.52 + .03 * s, -.60, h0 + .56 + .03 * abs(s)), (.10, .05 * s, .10)
        for i, a in enumerate(AN):
            x, y = -1.25 + .42 * i, -1.05 - .05 * math.sin(i * 2)
            a.put(x, y, W_.h(x, y) + .02 + .02 * abs(s), PI / 2 + .25 * s)
            a.set(t, 0, roll=.18 * s, pitch=-.25, feel=1.3, blink=(lt + i * .3) % 2.4)
        for i, e in enumerate(NT):
            f = (lt * .38 + i / 6) % 1
            e.location = (-.10 + .9 * f + .10 * math.sin(f * 9 + i), -.45, h0 + 1.0 + 1.1 * f)
            e.rotation_euler = (0, .25 * math.sin(lt * 4 + i), 0)
            e.scale = (min(1, f * 6, (1 - f) * 6 + .01) * 1.2,) * 3
        cam((lerp(-1.1, .8, ease(u)), lerp(-3.2, -2.8, u), h0 + lerp(1.0, 1.3, u)), (.08, 0, h0 + 1.02), 29, roll=.05 * s)
        return {}
    return anim


def s_fridge(S, T):
    """And you, what did you forget in your fridge? In the middle of the wood stands a fridge; Ziad opens it: light, frost, and inside a jungle: green hills on plates, a bearded cheese, a jar with two eyes that blink; he closes it again very quietly."""
    W_ = land(.95)
    h0 = W_.h(0, 0)
    F = K.empty("frg", (.55, .35, h0))
    F.rotation_euler.z = -.12
    en, inn = K.pbr("frg", (.78, .66, .34), .18, coat=1.), R.mat("fri", (.80, .82, .62), .4, emit=(.95, 1, .70), es=.30)
    for x, y, z_, sx, sy, sz in ((-.53, 0, .95, .03, .36, .93), (.53, 0, .95, .03, .36, .93), (0, .34, .95, .55, .03, .93), (0, 0, 1.87, .56, .37, .03), (0, 0, .05, .56, .37, .05)):
        K.prim("cube", "frg", en, F, loc=(x, y, z_), scale=(sx, sy, sz), size=2, bevel=.02)
    K.prim("cube", "frg", inn, F, loc=(0, .305, .95), scale=(.50, .005, .87), size=2)
    gl = K.pbr("shf", (.80, 1, .85), .05, coat=1., alpha=.35)
    for z_ in (.48, .92, 1.36):
        K.prim("cube", "frg", gl, F, loc=(0, .02, z_), scale=(.50, .28, .010), size=2)
    fm = [R.mat("s_f%d" % k, c, .9, sss=.3, bump=.6, bscale=30, emit=c, es=.25) for k, c in enumerate(((.20, .50, .08), (.10, .36, .10), (.55, .62, .22)))]
    q = random.Random(6)
    t0 = [A.tuft(i + 1, 90).data.copy() for i in range(2)]

    def fur(x, y, z_, r, m, k=0):
        o = bpy.data.objects.new("fur", t0[k % 2].copy())
        o.data.materials.clear()
        o.data.materials.append(m)
        bpy.context.scene.collection.objects.link(o)
        o.parent, o.location, o.scale, o.rotation_euler = F, (x, y, z_), (r, r, r * .8), (0, 0, k)
        return o
    pl = K.pbr("plt", (.82, .56, .16), .2, coat=1.)
    for i, (x, z_) in enumerate(((-.24, .10), (.22, .10), (-.27, .49), (.10, .93), (-.28, 1.37), (.24, 1.37))):
        K.prim("cylinder", "plt", pl, F, loc=(x, -.02, z_ + .015), radius=.17, depth=.02, vertices=44, bevel=.006)
        fur(x, -.02, z_ + .05, .13 + .03 * (i % 3), fm[i % 3], i)
        if i % 2:
            fur(x + .10, -.10, z_ + .04, .08, fm[(i + 1) % 3], i + 7)
    ck = K.prim("cylinder", "chs", R.mat("s_ch", (.95, .56, .04), .35, coat=.4, sss=.2), F, loc=(.26, 0, .57), radius=.15, depth=.15, vertices=50, bevel=.01)
    for i in range(16):                                                               # the cheese with a beard
        a = -PI / 2 + (i - 7.5) * .12
        K.tube("brd", [(.26 + .15 * math.cos(a), .15 * math.sin(a), .55), (.26 + .19 * math.cos(a), .19 * math.sin(a), .47), (.26 + .17 * math.cos(a), .18 * math.sin(a), .36 + .02 * (i % 3))], .008, fm[2], F, [1, 1, .4])
    J = K.empty("jar", (-.26, -.04, .935), F)
    V.lathe("jar", [(0, 0), (.11, 0), (.12, .02), (.12, .20), (.09, .25), (.09, .29)], gl, J, n=44)
    L.blob(J, (0, 0, .10), .10, fm[1], 3, .5, .2, 3)
    EY = []
    for s in (-1, 1):
        o = K.prim("uv_sphere", "jey", R.mat("few", (.95, .90, .72), .2, coat=.8), J, loc=(s * .036, -.095, .14), radius=.030, segments=22, ring_count=14)
        p = K.prim("uv_sphere", "jep", Q.BLACK(), J, loc=(s * .036, -.122, .14), radius=.014, segments=16, ring_count=10)
        EY.append((o, p, s))
    D = K.empty("fdr", (.56, -.37, 0), F)
    K.prim("cube", "frg", en, D, loc=(-.56, -.045, .95), scale=(.56, .045, .93), size=2, bevel=.025)
    K.prim("cube", "frg", K.pbr("crm", (.7, .6, .4), .2, 1.), D, loc=(-1.02, -.12, 1.05), scale=(.018, .025, .20), size=2, bevel=.01)
    li = K.light("POINT", tuple(F.matrix_world @ Vector((0, 0, 0)) + Vector((.5, .1, 1.55))), 0, (.85, 1, .55), .1)
    li.visible_glossy = False
    z = A.ziad((-.72, -.25, h0), .55)
    warm(h0, -1.6)

    def anim(t, lt, u):
        W_.grass.set(t)
        k = ease(seg(u, .10, .28)) * (1 - ease(seg(u, .80, .97)))
        D.rotation_euler.z = 2.0 * k
        li.data.energy = 26 * min(1, k * 2)
        for o, p, s in EY:
            c = 1 - .92 * math.exp(-(((lt % 1.3) - .5) / .07) ** 2)
            o.scale, p.scale = (1, 1, c), (1, 1, c)
            p.location.x = s * .036 + .010 * math.sin(lt * 3)
        zi(T, t, z, (.48, -.34, 1.10, -1.3, .3), (-.28, -.30, 1.04, -1.1, .3), 1. - .3 * ease(seg(u, .35, .5)) * (1 - ease(seg(u, .75, .85))), brows=lerp(.3, 1., seg(u, .28, .35)), lean=-.10 * ease(seg(u, .30, .42)), yaw=-.15 - .75 * ease(seg(u, .45, .6)), blink=lt - 1.5)
        cam((lerp(-1.3, .1, ease(u)), lerp(-3.7, -2.9, ease(u)), h0 + lerp(1.3, 1.35, u)), (lerp(.0, .22, u), 0, h0 + 1.02), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_tell(S, T):
    """Tell us in the comments, and follow us, for my farm is growing! He speaks right into the lens; behind him, unseen by him, the green sandwich swells up with every word: as a dog, as a horse, as a house."""
    W_ = land(1.05)
    h0 = W_.h(0, 0)
    X = A.Sandwich(None, 1., True, (0, 0, 0))
    b = A.burghi()
    warm(h0)

    def anim(t, lt, u):
        W_.grass.set(t)
        g = lt * 2.2
        st = (math.floor(g) + ease(seg(g % 1, .0, .35))) / max(1e-6, 2.2 * lt / max(u, 1e-3))
        s = lerp(1.6, 15, st ** 1.6)
        w = math.exp(-5 * (g % 1)) * math.sin((g % 1) * 22)
        X.E.scale = (s * (1 + .04 * w), s * (1 + .04 * w), s * (1 - .05 * w))
        X.E.location = (.55, lerp(1.1, 4.0, st), h0 + .075 * s)
        X.E.rotation_euler = (0, 0, .3)
        X.set(t, 1.2)
        bu(T, t, lt, b, -.40, -.75, .10 * math.sin(lt * 2), z=h0 + .02, look=(0, .05), wide=.6, brow=.9, tilt=.07 * math.sin(lt * 4), arms=(1.6 + .5 * math.sin(lt * 5), 2.1 + .4 * math.sin(lt * 5 + 1)), blink=lt - 1.3)
        A.jiggle(t, 1.2)
        cam((lerp(.6, -.7, ease(u)), lerp(-3.2, -3.5, u), h0 + lerp(1.1, 1.0, u)), (.05, 0, h0 + lerp(1.10, 1.30, u)), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def deepsea(k=1.):
    """The dark ocean: green-teal, light from far above, drifting snow. Returns tick(t)."""
    K.world((.004, .030, .032), 1)
    H_.gradient((0, 60, -14), (260, 110), [(0, (.000, .010, .012)), (.30, (.002, .035, .038)), (.60, (.006, .11, .10)), (1, (.03, .30, .22))], 1. * k)
    K.light("AREA", (0, 6, 26), 5200 * k, (.45, 1, .74), 9, (0, 12, 0)).visible_glossy = False
    n = 420
    D = W.Dots(n, (.62, 1, .78), 1.1, "sno")
    q = np.random.default_rng(3)
    P = np.column_stack([q.uniform(-14, 14, n), q.uniform(-2, 26, n), q.uniform(-7, 9, n)])

    def tick(t):
        D.set(P + np.column_stack([.3 * np.sin(t * .4 + P[:, 1]), 0 * P[:, 0], -.12 * t + .1 * np.sin(t + P[:, 0])]), .012 + .016 * (P[:, 1] / 26))
    return tick


def shadow(s=1.):
    """Only the shape of a big whale: long body, small fins, flukes that beat. Returns (empty, bend(ph))."""
    E = K.empty("shw", (0, 0, 0))
    m = R.mat("shw", (.006, .040, .044), .6, coat=.3, bump=.3, bscale=1.2)
    n, k = 40, 80
    X = np.linspace(0, 1, k)
    rr = 1.05 * np.sin(np.pi * np.clip(X * .93 + .05, 0, 1)) ** .75 * (1 - .52 * X)
    v0 = np.array([(12 * x - 6, .92 * r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n)) for x, r in zip(X, rr) for i in range(n)])
    f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(k - 1) for i in range(n)]
    b0 = len(v0)
    fk = []                                                                           # flukes, then fins
    for sd in (-1, 1):
        for j in range(12):
            q = j / 11
            for i in range(10):
                a = 2 * PI * i / 10
                w = max(.02, .55 * (1 - q ** 3))
                fk.append((5.7 + .75 * q ** 1.4 + w * math.cos(a) * .8, sd * 1.9 * q, .07 * (1 - q) * math.sin(a)))
        for j in range(12):
            q = j / 11
            for i in range(10):
                a = 2 * PI * i / 10
                fk.append((-2.6 + .9 * q + .32 * (1 - q ** 3 * .9) * math.cos(a), sd * (.75 + 1.3 * q), -.45 - .35 * q + .06 * math.sin(a)))
    for g in range(4):
        o_ = b0 + g * 120
        f += [(o_ + j * 10 + i, o_ + (j + 1) * 10 + i, o_ + (j + 1) * 10 + (i + 1) % 10, o_ + j * 10 + (i + 1) % 10) for j in range(11) for i in range(10)]
    V0 = np.vstack([v0, np.array(fk)])
    o = K.mesh("shw", V0.tolist(), f, m, E)
    E.scale = (s,) * 3
    fin = (np.abs(V0[:, 1]) > .75) & (V0[:, 0] < 0) & (np.arange(len(V0)) >= b0)

    def bend(ph, amp=.55):
        w = V0.copy()
        q = np.clip((w[:, 0] + 1) / 7, 0, 1) ** 2
        w[:, 2] += amp * q * 1.9 * np.sin(ph - w[:, 0] * .3)
        w[fin, 2] += .25 * np.sin(ph * .5) * (np.abs(w[fin, 1]) - .75)
        o.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
        o.data.update()
    return E, bend


def rings(n=7, r=.045, es=2.6):
    m = K.pbr("rgs", (.95, .60, .10), .4, emit=(1, .62, .10), es=es)
    return [K.prim("torus", "rgs", m, None, major_radius=1, minor_radius=r * (1 - .06 * i), major_segments=110, minor_segments=10) for i in range(n)]


def s_ocean(S, T):
    """In the next film: a sound in the ocean. Dark green water, light far above; golden rings, one after another, swim through the dark towards us; far behind them a shape as long as a ship passes and is gone."""
    tk = deepsea()
    E, bend = shadow(1.15)
    RG = rings(8)

    def anim(t, lt, u):
        tk(t)
        E.location, E.rotation_euler = (lerp(9, -7, u), 24, 1.6 + .4 * math.sin(lt * .8)), (0, .05 * math.sin(lt * .8), .12)
        bend(lt * 2.1)
        for i, o in enumerate(RG):
            f = (lt * .16 + i / 8) % 1
            c = Vector((lerp(5, -3, max(0, u - .3 * f)), 23, 1.6))
            o.location = c.lerp(Vector((.3, 1.5, .2)), f)
            o.rotation_euler = (PI / 2 - .15, 0, .25 * (1 - f))
            r = .35 + 4.6 * f
            o.scale = (r, r, 1 - .75 * f)
            o.hide_render = f > .96
        cam((lerp(-1.8, 1.4, ease(u)), lerp(-5.5, -4.4, u), lerp(-.8, .5, u)), (0, 8, .8), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_listen(S, T):
    """And who answers it? On a rock high over the night sea Burghi, both spoons turned to the water like dishes; the rings come out of the waves, go through him, and on; he listens, holds his breath."""
    L.sky("night", 60, 1.5, (6, 16))
    H = lambda x, y: -1.9 + .16 * math.sin(x * .8 + y * .5) + .10 * math.sin(1.7 * x - y * 1.1)
    n, m = 170, 130
    v0 = [(lerp(-24, 24, i / (n - 1)), lerp(-4, 52, (j / (m - 1)) ** 1.5)) for j in range(m) for i in range(n)]
    sea = K.mesh("sea", [(x, y, H(x, y)) for x, y in v0], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("seam", (.006, .085, .080), .10, coat=1., bump=.25, bscale=3))
    XY = np.array(v0)
    rk = K.pbr("rck", (.13, .115, .07), .9, bump=1.1, bscale=3, col2=(.07, .10, .06), cscale=1.)
    L.blob(None, (-.35, .1, -1.35), 1.45, rk, 4, .55, .25, 5)
    L.blob(None, (-1.7, .5, -1.6), 1.1, rk, 7, .55, .25, 5)
    b = A.burghi()
    SF = {s: bpy.data.objects["sfeel.%d" % s] for s in (-1, 1)}
    RG = rings(6, .030, 2.)
    top = max(p[0].z for p in A.stick((-.45, -.25, 6), (-.45, -.25, 0), .05, 6))
    K.light("AREA", (1.6, -3.0, top + 2.2), 80, (1, .82, .48), .8, (-.4, 0, top + 1)).visible_glossy = False

    def anim(t, lt, u):
        w = np.column_stack([XY, -1.9 + .16 * np.sin(XY[:, 0] * .8 + XY[:, 1] * .5 + lt * 1.2) + .10 * np.sin(1.7 * XY[:, 0] - XY[:, 1] * 1.1 + lt * 1.7) + .05 * np.sin(4 * XY[:, 0] + 3 * XY[:, 1] - lt * 2.4)])
        sea.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
        sea.data.update()
        for i, o in enumerate(RG):
            f = (lt * .22 + i / 6) % 1
            o.location = Vector((5.5, 20, -1.2)).lerp(Vector((-.6, -1.0, top + 1.1)), f)
            o.rotation_euler = (PI / 2 - .10, 0, -.28)
            r = .3 + 2.6 * f
            o.scale = (r, r, 1 - .6 * f)
            o.hide_render = f > .94
        k = ease(seg(u, .55, .7))
        bu(T, t, lt, b, -.45, -.25, .75 - .55 * k, z=top + .01, look=(.6 * (1 - k), .2), wide=.8, brow=-.3, tilt=.12 * math.sin(lt * 1.6), arms=(1.1, 2.55 - 1.0 * k), blink=lt - .9)
        A.jiggle(t, .3)
        for s, e in SF.items():
            e.rotation_euler = (.5, s * .25 + .12 * math.sin(lt * 2), .4 * math.sin(lt * 1.3))
        cam((lerp(-1.7, .4, ease(u)), lerp(-3.4, -2.9, u), top + lerp(1.0, 1.35, u)), (lerp(-.1, -.2, u), 0, top + 1.06), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nobody(S, T):
    """We know of nobody who has answered it, until now. Deep below: the big shape alone from above in the wide dark, one golden ring leaves it, grows, grows and fades; no second one comes; then, at the very edge of the picture, a small green ring lights up."""
    tk = deepsea(.9)
    E, bend = shadow(.62)
    E.scale = (.62,) * 3
    RG = rings(4, .035, 2.4)
    gm = K.pbr("grg", (.30, 1, .20), .4, emit=(.30, 1, .16), es=3.2)
    G_ = K.prim("torus", "grg", gm, None, major_radius=1, minor_radius=.05, major_segments=90, minor_segments=10)
    K.light("AREA", (-3, 2, 8), 900, (.5, 1, .74), 4, (0, 9, 0)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        E.location, E.rotation_euler = (lerp(1.6, -.6, u), 11, lerp(-.4, .3, u)), (.25, .06 * math.sin(lt), .20)
        bend(lt * 1.6)
        for i, o in enumerate(RG):
            f = seg(lt, .3 + .75 * i, 4.6 + .75 * i)
            o.location, o.rotation_euler = (lerp(1.6, -.6, u) - 2.4, 10.4, .1), (PI / 2, 0, 0)
            r = .2 + 9.0 * f
            o.scale = (r, r, max(.05, 1 - f))
            o.hide_render = not 0 < f < 1
        g = seg(u, .80, 1.0)
        G_.location, G_.rotation_euler = (5.6, 16, 3.9), (PI / 2, 0, 0)
        G_.scale = (.1 + 1.1 * g, .1 + 1.1 * g, 1)
        G_.hide_render = g <= 0
        e = ease(u)
        cam((lerp(-1.2, .8, e), lerp(-1.5, -5.0, e), lerp(.6, 1.2, e)), (.3, 10, .7), 27, roll=lerp(.05, -.03, u))
        return {}
    return anim
