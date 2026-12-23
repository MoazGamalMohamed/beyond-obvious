"""FILM 15, scene 7: the kitchen.

Lines: 0 B Ziad, they are chewing the leaf! | 1 Z but they do not eat it | 2 B this is bad manners! | 3 Z they turn it into a green dough | 4 Z then they add a fertiliser that they make themselves | 5 B fertiliser? do you mean that it is... | 6 Z yes; it is what you are thinking of |
7 B I have touched it with my hand! | 8 Z and who makes fertiliser has a farm! | 9 B a farm? under the ground? and without sun?! | 10 Z behind this door; are you ready? | 11 B no! but come on, let us go in!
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
SOURCES = [(0, 5, "Discover Wildlife")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_kitchen)), dict(t0=w(1) - .3, f=live(s_spit)), dict(t0=w(2) - .3, f=live(s_manners)), dict(t0=w(3) - .3, f=live(s_dough)), dict(t0=w(4) - .3, f=live(s_secret)), dict(t0=w(5) - .3, f=live(s_mean)), dict(t0=w(6) - .3, f=live(s_yes)),
            dict(t0=w(7) - .3, f=live(s_hand)), dict(t0=w(8) - .3, f=live(s_farmer)), dict(t0=w(9) - .3, f=live(s_nosun)), dict(t0=w(10) - .3, f=live(s_door)), dict(t0=w(11) - .3, f=live(s_go))]


DGH = lambda: R.mat("dgh", (.20, .42, .05), .6, coat=.35, bump=.6, bscale=14, col2=(.10, .30, .03), cscale=4, sss=.2)


def heap(loc, r, seed=1, k=9, par=None):
    """A heap of green dough balls."""
    q = random.Random(seed)
    O = []
    for i in range(k):
        a, d = i * 2.4, r * .75 * math.sqrt(i / k)
        O.append(L.blob(par, (loc[0] + d * math.cos(a), loc[1] + d * math.sin(a), loc[2] + r * .30 + r * .75 * (1 - i / k) ** 1.2), r * q.uniform(.28, .42), DGH(), seed * 20 + i, .85, .14, 3))
    return O


def kitchen(seed=11, k=1.15, table=True, crew=True):
    """The kitchen of the city: a long stone as a table, pots of seed shell, lamps in a row. Returns (floor, cooks, lamps)."""
    fh = A.hall((6.4, 6.2, 3.7), k=k, seed=seed)
    LP = A.Lamps([(x, 2.3 + .3 * abs(x) * .3, 2.35, .20) for x in (-3.2, -1.1, 1.1, 3.2)], 24)
    st = R.mat("kst", (.38, .27, .13), .7, bump=.6, bscale=5, col2=(.24, .19, .10), cscale=1.3)
    if table:
        for i in range(5):
            L.blob(None, (-3.4 + 1.7 * i, 2.35, .30), .98, st, 30 + i, .46, .10, 4)
        for i, x in enumerate((-3.2, -1.7, .1, 1.7, 3.3)):
            heap((x, 2.15, .68), .34, i + 2, 7)
    sh = R.mat("ksh", (.44, .20, .05), .45, coat=.5, bump=.4, bscale=10)
    for x, y, s in ((-4.2, .9, 1.), (4.1, 1.0, 1.15), (4.9, .1, .8)):
        V.lathe("pot", [(0, 0), (.30, .02), (.46, .22), (.48, .46), (.38, .66), (.42, .72), (.36, .70), (.33, .60), (.40, .44), (0, .42)], sh, None, n=40).location = (x, y, 0)
        heap((x, y, .42), .32, int(9 + x), 6)
    CK = []
    if crew:
        a0 = A.Ant(.95)
        for i, x in enumerate((-3.0, -1.2, .7, 2.6)):
            a = a0 if i == 0 else A.clone(a0)
            a.put(x + .25, 3.0, .62, -PI / 2 + .1 * (-1) ** i)
            hat = K.empty("cht", (.03, 0, .185), a.H)
            hm = R.mat("cht", (.80, .74, .56), .9, bump=.3, bscale=20)
            V.lathe("cht", [(.10, 0), (.105, .07), (.16, .12), (.165, .19), (.10, .235), (0, .24)], hm, hat, n=26, wave=0)
            CK.append((a, A.hold(a, A.piece(None, .34, 50 + i, 1), -.5, 1.4), i))
    return fh, CK, LP


def cook(CK, t, lt):
    for a, E, i in CK:
        a.set(t, 0, pitch=.18 + .06 * math.sin(lt * 9 + i), jaw=.30 + .30 * math.sin(lt * 15 + 2 * i), wide=.1, blink=(lt + i * .7) % 2.6)
        s = .55 + .45 * abs(math.cos(lt * .35 + i))
        E.scale = (s,) * 3


def s_kitchen(S, T):
    """Ziad, they are chewing the leaf! A long stone table under a row of lamps, cooks with tall hats; a hundred jaws go snap-snap-snap; green crumbs jump. Burghi peeps over the edge."""
    fh, CK, LP = kitchen()
    b = A.burghi()

    def anim(t, lt, u):
        LP.set(t)
        cook(CK, t, lt)
        k = ease(seg(u, .08, .3))
        bu(T, t, lt, b, -.35, lerp(-.6, .55, k), 2.5 if u < .45 else lerp(2.5, .25, ease(seg(u, .45, .6))), z=fh(-.3, .5) + .02, look=(.6 * math.sin(lt * 3), .1), wide=.9, brow=.4, arms=(1.4, 1.9), blink=lt - 1.8)
        A.jiggle(t, 1.1)
        cam((lerp(-2.6, .6, ease(u)), lerp(-3.8, -3.3, u), lerp(2.3, 1.55, u)), (lerp(-.6, .1, u), 1.6, 1.10), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_spit(S, T):
    """But they do not eat it. Close by: a cook chews with full cheeks, stops, looks to the left and the right... and out rolls a perfect green ball."""
    fh, CK, LP = kitchen(12, 1.1, True, False)
    a = A.Ant(1.15)
    a.put(-.35, .9, 0, -PI / 2 + .35)
    B_ = L.blob(None, (0, 0, 0), .17, DGH(), 5, .95, .10, 4)
    ch = [K.prim("uv_sphere", "chk", R.mat("an_worker" + str(A.RED), ()), a.H, loc=(.17, s * .115, -.03), radius=.07, segments=26, ring_count=18) for s in (-1, 1)]

    def anim(t, lt, u):
        LP.set(t)
        c = seg(u, .0, .1) * (1 - seg(u, .62, .70))
        for i, o in enumerate(ch):
            o.scale = (1 + .1 * c, .55 + .9 * c * (.8 + .2 * math.sin(lt * 14 + i * PI)), 1)
        lk = math.sin(PI * 2 * seg(u, .36, .60))
        a.set(t, 0, yaw=.30 * lk, pitch=.08 + .16 * seg(u, .60, .66), jaw=.12 + .10 * math.sin(lt * 16) * (u < .36) + .6 * math.sin(PI * seg(u, .60, .74)), look=(.8 * lk, 0), wide=.3, brow=.3, blink=lt - 1.2)
        f = seg(u, .66, .90)
        bpy.context.view_layer.update()
        p = a.H.matrix_world @ Vector((.34, 0, -.08))
        q = Vector((.35, -.55, .17 + fh(.35, -.55)))
        B_.location = p.lerp(q, f) + Vector((0, 0, .30 * abs(math.sin(PI * f * 1.6)) * (1 - f)))
        B_.scale = (max(1e-3, seg(u, .62, .68)),) * 3
        B_.rotation_euler = (5 * f, 0, 2 * f)
        cam((lerp(.9, -.4, ease(u)), lerp(-2.0, -1.8, u), lerp(1.2, .85, u)), (lerp(-.15, .02, u), .3, lerp(.75, .55, u)), 31, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_manners(S, T):
    """This is bad manners! He shakes the claw like a governess; the ants behind him all spit at once."""
    fh, CK, LP = kitchen(13)
    b = A.burghi()
    BL = [L.blob(None, (0, 0, -5), .12, DGH(), 60 + i, .95, .1, 3) for i in range(4)]

    def anim(t, lt, u):
        LP.set(t)
        cook(CK, t, lt)
        bu(T, t, lt, b, 0, -.1, .08 * math.sin(lt * 3), z=fh(0, 0) + .02, look=(0, .1), wide=.3, brow=-.9 + .3 * math.sin(lt * 4), nod=.08, tilt=.06 * math.sin(lt * 5), arms=(1.0, 2.35 + .22 * math.sin(lt * 14)), blink=lt - 1.1)
        A.jiggle(t, 1.2)
        for (a, E, i), o in zip(CK, BL):
            f = seg(u, .55 + .03 * i, .85 + .03 * i)
            x = (-3.0, -1.2, .7, 2.6)[i]
            o.location = (x, 3.0 - .9 * f, .75 + 1.6 * f * (1 - f)) if 0 < f < 1 else (x, 2.1, .90 if f else -5)
        cam((lerp(.8, -.6, ease(u)), lerp(-2.9, -2.6, u), lerp(1.2, 1.4, u)), (0, .2, 1.15), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_dough(S, T):
    """They turn it into a green dough. Hands... feet in the dough: six legs knead a big green loaf on the stone, it folds, swells, folds again; leaf goes in on the left, balls roll out on the right."""
    fh, CK, LP = kitchen(14, 1.15, False, False)
    st = R.mat("kst", (.38, .27, .13), .7, bump=.6, bscale=5, col2=(.24, .19, .10), cscale=1.3)
    L.blob(None, (0, .9, .10), 1.9, st, 77, .28, .08, 4)
    D = L.blob(None, (0, .7, .85), .72, DGH(), 78, .62, .07, 5)
    v0 = np.array([tuple(v.co) for v in D.data.vertices])
    a, c = A.Ant(.95), A.Ant(.95)
    P = A.hold(a, A.piece(None, .6, 81, 1), -.1, 1.2)
    BL = [L.blob(None, (0, 0, -5), .19, DGH(), 90 + i, .95, .08, 3) for i in range(7)]

    def anim(t, lt, u):
        LP.set(t)
        a.put(-1.15, 1.2, .52, -.35)
        c.put(.95, 1.45, .52, PI + .55)
        s = math.sin(lt * 6)
        a.set(t, 0, pitch=.20 + .12 * s, jaw=.3 + .3 * math.sin(lt * 14), blink=lt - 1.3)
        c.set(t, 0, pitch=.20 - .12 * s, jaw=.3 + .3 * math.sin(lt * 13), blink=lt - 1.9)
        for x, off in ((a, 0), (c, PI)):
            for i in (0, 1):
                e = x.leg[i][0]
                e.rotation_euler.x += (-1 if i == 0 else 1) * (.35 + .35 * math.sin(lt * 6 + off + i * PI))
        P.scale = (max(.05, 1 - .9 * seg(u, .1, .8)),) * 3
        r = np.hypot(v0[:, 0] + .35 * s, v0[:, 1])
        w = v0.copy()
        w[:, 2] *= 1 - .45 * np.exp(-(r / .33) ** 2) * (v0[:, 2] > 0)
        w[:, 0] *= 1 + .08 * math.sin(lt * 12)
        w[:, 1] *= 1 - .06 * math.sin(lt * 12)
        D.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
        D.data.update()
        for i, o in enumerate(BL):
            f = seg(u, .12 * i + .02, .12 * i + .34)
            x = .55 + 2.0 * f
            o.location = (x, .05 - .5 * f + .12 * (i % 3 - 1) * f, max(.19 + fh(x, -.3), .78 - 1.5 * max(0, f - .25) ** 1.3)) if f > 0 else (0, .7, .8)
            o.rotation_euler = (0, 9 * f, 0)
        cam((lerp(-1.1, .9, ease(u)), lerp(-2.7, -2.4, u), lerp(1.9, 1.5, u)), (lerp(-.1, .2, u), .8, .85), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_secret(S, T):
    """Then they add a fertiliser that they make themselves. The chef turns round with great dignity, presents us her round back, takes aim at the row of green balls... plop: a honey-yellow drop on each, like icing on a cake."""
    fh, CK, LP = kitchen(15, 1.15, True, False)
    a = A.Ant(1.05)
    hat = K.empty("cht", (.03, 0, .185), a.H)
    V.lathe("cht", [(.12, 0), (.125, .12), (.19, .20), (.20, .30), (.12, .37), (0, .38)], R.mat("cht", (.80, .74, .56), .9, bump=.3, bscale=20), hat, n=30)
    ym = R.mat("ydr", (.85, .50, .03), .05, coat=1., alpha=.85, emit=(1, .52, .03), es=.12)
    BL = [L.blob(None, (-1.5 + .75 * i, -.35, .26 + fh(-1.5 + .75 * i, -.35)), .27, DGH(), 120 + i, .9, .08, 4) for i in range(5)]
    TP = [K.prim("uv_sphere", "ydr", ym, None, scale=(.13, .13, .07), segments=36, ring_count=24) for _ in range(5)]
    DR = K.prim("uv_sphere", "ydr", ym, None, radius=.055, segments=30, ring_count=20)

    def anim(t, lt, u):
        LP.set(t)
        g = ease(seg(u, .02, .18))
        i = min(4, max(0, int((u - .24) / .145)))
        f = ((u - .24) / .145) % 1 if u > .24 else 0
        x = -1.5 + .75 * (i + ease(seg(f, .72, 1.)) * (i < 4) if u > .24 else 0)
        a.put(x + .10, .95, 0, lerp(-1.2, PI / 2, g))
        push = math.sin(PI * seg(f, .15, .42)) * (u > .24)
        a.set(t, .4 * (f > .72), yaw=.9 * g, pitch=-.15, belly=-.10 + .22 * push, brow=.6, lid=.25 + .3 * push, blink=9, bob=.5)
        tip = Vector((x + .10, .95 - 1.08 * 1.05 + .02, .60))
        d = seg(f, .38, .58)
        DR.location, DR.hide_render = tip.lerp(Vector((-1.5 + .75 * i, -.35, .52)), d ** 2), not (0 < d < 1 and u > .24)
        for j, o in enumerate(TP):
            k = 1. if j < i else seg(f, .58, .70) if (j == i and u > .24) else 0.
            o.location = (-1.5 + .75 * j, -.35, .49 + fh(-1.5 + .75 * j, -.35))
            o.scale = (.15 * k * (1 + .2 * math.sin(PI * k)) + 1e-3, .15 * k + 1e-3, .07 * k + 1e-3)
        cam((lerp(-1.7, .9, ease(u)), lerp(-3.0, -2.6, u), lerp(1.5, 1.15, u)), (lerp(-.7, .3, ease(u)), .1, .62), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def pair(seed, k=1.1, zr=-.35, br=.35):
    fh, CK, LP = kitchen(seed, k)
    b, z = A.burghi(), A.ziad((.52, 0, fh(.52, 0)), zr)
    BL = L.blob(None, (0, 0, 0), .15, DGH(), 5, .9, .08, 4)
    TP = K.prim("uv_sphere", "ydr", R.mat("ydr", (.85, .50, .03), .05, coat=1., alpha=.85, emit=(1, .52, .03), es=.12), None, scale=(.085, .085, .05), segments=30, ring_count=20)
    TP.parent, TP.location = BL, (0, 0, .12)
    return fh, CK, LP, b, z, BL


def s_mean(S, T):
    """Fertiliser? Do you mean that it is... The green ball with the yellow drop shakes in his claw; slowly the pupils travel from the ball to Ziad."""
    fh, CK, LP, b, z, BL = pair(16)

    def anim(t, lt, u):
        LP.set(t)
        cook(CK, t, lt)
        k = ease(seg(u, .45, .7))
        bu(T, t, lt, b, -.42, 0, .30, z=fh(-.4, 0) + .02, look=(lerp(.35, .9, k), lerp(-.5, .15, k)), wide=lerp(.3, 1., k), brow=lerp(.4, -1., k), yaw=.25 * k, arms=(1., 2.0), blink=lt - .9)
        A.jiggle(t, .5)
        G.hold(b, BL, 1, (.0, -.05, .06), (0, .02 * math.sin(lt * 37), 0))
        zi(T, t, z, None, (-.28, -.30, 1.0, -.9, .3), .5, brows=.7 * k, yaw=-.35, blink=lt - 1.4)
        cam((lerp(.6, -.35, ease(u)), lerp(-2.4, -2.0, u), lerp(1.3, 1.38, u)), (.0, 0, 1.26), 32, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_yes(S, T):
    """Yes; it is what you are thinking of. Ziad nods, very slowly, very friendly."""
    fh, CK, LP, b, z, BL = pair(17)

    def anim(t, lt, u):
        LP.set(t)
        cook(CK, t, lt)
        bu(T, t, lt, b, -.42, 0, .30, z=fh(-.4, 0) + .02, look=(.9, .2), wide=1., brow=-1., yaw=.3, arms=(1., 2.0), blink=9)
        G.hold(b, BL, 1, (.0, -.05, .06), (0, .02 * math.sin(lt * 37), 0))
        A.jiggle(t, .3)
        zi(T, t, z, (.26, -.34, 1.08, -1.2, .3), None, .8, brows=.3 + .4 * u, yaw=-.30, pitch=.13 * math.sin(lt * 4.2), lids=.3, blink=lt - .8)
        cam((lerp(-.5, .35, ease(u)), lerp(-1.9, -1.55, u), lerp(1.45, 1.5, u)), (lerp(.2, .4, u), 0, lerp(1.38, 1.46, u)), 33, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_hand(S, T):
    """I have touched it with my hand! The ball sticks. He shakes, it flies to the other claw, back again, onto the nose, onto the spoon; and stays there."""
    fh, CK, LP = kitchen(18)
    b = A.burghi()
    BL = L.blob(None, (0, 0, 0), .13, DGH(), 5, .9, .08, 4)

    def anim(t, lt, u):
        LP.set(t)
        cook(CK, t, lt)
        s = math.sin(lt * 13)
        bu(T, t, lt, b, .05 * s, 0, .15 * math.sin(lt * 6), z=fh(0, 0) + .02 + .05 * abs(s), look=((-.8, .8, 0, .3)[min(3, int(u * 4))], (-.4, -.4, -.7, 1.)[min(3, int(u * 4))]), wide=1., brow=-1., tilt=.10 * s, arms=(1.9 + .7 * s, 1.9 - .7 * s), blink=9)
        A.jiggle(t, 2.4)
        bpy.context.view_layer.update()
        O = bpy.data.objects
        h = [O["b_hand.1"].matrix_world.translation + Vector((0, -.04, -.10)), O["b_hand.-1"].matrix_world.translation + Vector((0, -.04, -.10)), O["b_head"].matrix_world @ Vector((0, -.34, .15)), O["sfeel.1"].matrix_world @ Vector((.118, -.085, .34))]
        q = u * 4
        i, f = min(3, int(q)), q % 1
        j = min(3, i + 1)
        k = seg(f, .72, 1.) if i < 3 else 0
        BL.location = h[i].lerp(h[j], k) + Vector((0, 0, .35 * math.sin(PI * k)))
        cam((lerp(-.7, .6, ease(u)), lerp(-2.6, -2.2, u), lerp(1.1, 1.35, u)), (0, 0, lerp(1.12, 1.25, u)), 31, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_farmer(S, T):
    """And who makes fertiliser has a farm! Ziad snaps the fingers; a line of ants carries the iced balls past him, all in one direction, into a tunnel that shines."""
    fh = A.hall((6.4, 6.2, 3.7), k=1., seed=19)
    K.prim("cylinder", "hgl", K.pbr("hgl", (.9, .75, .40), .6, emit=(1, .78, .34), es=.9), None, loc=(1.9, 4.45, 1.15), rot=(PI / 2, 0, 0), radius=1.12, depth=.04, vertices=70)
    K.prim("torus", "hgf", A.earth(0), None, loc=(1.9, 4.42, 1.15), rot=(PI / 2, 0, 0), major_radius=1.25, minor_radius=.30, major_segments=70, minor_segments=26)
    z = A.ziad((-1.05, -.2, fh(-1.05, -.2)), .35)
    LP = A.Lamps([(-2.4, 1.9, 2.3, .2), (.1, 2.6, 2.6, .2)])
    K.light("POINT", (1.9, 3.8, 1.5), 60, (1, .86, .50), .5).visible_glossy = False
    a0 = A.Ant(.85)
    AN = [a0] + [A.clone(a0) for _ in range(5)]
    BL = [L.blob(None, (0, 0, 0), .20, DGH(), 5, .9, .08, 4) for _ in range(6)]

    def anim(t, lt, u):
        LP.set(t)
        for i, (a, o) in enumerate(zip(AN, BL)):
            s = 5.6 - 1.45 * i + .95 * lt - 2.0
            x = lerp(-3.6, 1.9, min(1, max(0, s / 5.2)))
            y = .9 + 4.8 * seg(s, 3.4, 9) + .3 * math.sin(s)
            a.put(x, y, fh(x, min(y, 5)), .15 + 1.25 * seg(s, 3.0, 5.0))
            a.set(t + .2 * i, .9, pitch=-.15, jaw=.3, blink=(lt + i) % 2.5)
            bpy.context.view_layer.update()
            o.location = a.H.matrix_world @ Vector((.40, 0, -.03))
        zi(T, t, z, (.34, -.30, 1.42, -1.7, .2), None, ease(seg(u, .08, .25)), brows=.7, yaw=lerp(-.2, .35, ease(seg(u, .5, .7))), blink=lt - 1.2)
        cam((lerp(-1.7, -.2, ease(u)), lerp(-3.5, -3.1, u), lerp(1.4, 1.55, u)), (lerp(-.5, .5, ease(u)), .6, 1.2), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_nosun(S, T):
    """A farm? Under the ground? And without sun?! With every question his head tilts further, until it lies on his shoulder; he looks for the sun and knocks on a lamp: only resin."""
    fh, CK, LP = kitchen(20, 1.05)
    b = A.burghi()
    lm = A.Lamps([(.78, .10, 1.92, .20)], 20)

    def anim(t, lt, u):
        LP.set(t)
        lm.set(t, 1 + .4 * math.sin(lt * 30) * (.72 < u < .86))
        cook(CK, t, lt)
        k = seg(u, .08, .14) + seg(u, .33, .39) + seg(u, .60, .66)
        bu(T, t, lt, b, 0, 0, .1, z=fh(0, 0) + .02, look=(.6 * seg(u, .6, .7), .5), wide=.8, brow=(-.5, .5, -.5, .8)[int(k)], tilt=.16 * k, nod=-.06 * k, arms=(1.6, lerp(1.6, 2.75 + .15 * math.sin(lt * 22), seg(u, .66, .74))), blink=lt - 1.5)
        A.jiggle(t, .9)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.7, -2.3, u), lerp(1.2, 1.4, u)), (.12, 0, lerp(1.15, 1.35, u)), 30, roll=lerp(-.05, .06, u))
        return {}
    return anim


def doorway(seed, k=.8):
    """The end of the passage: a round door of woven roots; pale light comes through every crack. Returns (floor, door, light)."""
    fh = A.hall((4.6, 5.0, 3.4), k=k, seed=seed, roots=4)
    K.prim("cylinder", "dgl", K.pbr("dgl", (.95, .85, .55), .6, emit=(1, .84, .48), es=1.1), None, loc=(0, 3.35, 1.35), rot=(PI / 2, 0, 0), radius=1.42, depth=.04, vertices=70)
    K.prim("torus", "dgf", A.earth(0), None, loc=(0, 3.3, 1.35), rot=(PI / 2, 0, 0), major_radius=1.55, minor_radius=.34, major_segments=70, minor_segments=26)
    D = K.empty("dor", (-1.42, 3.2, 1.35))
    q = random.Random(5)
    rt = R.mat("a_rt", (.46, .27, .09), .85, bump=.5, bscale=14)
    for i in range(30):
        a, d = q.uniform(0, PI), q.uniform(-1.25, 1.25)
        h = math.sqrt(1.45 ** 2 - d * d)
        c, s = math.cos(a), math.sin(a)
        P = [(1.42 + d * -s + f * h * c, .05 * math.sin(i + 4 * f), d * c + f * h * s) for f in (-1, -.4, .2, 1)]
        K.tube("drt", P, q.uniform(.05, .105), rt, D)
    l = K.light("AREA", (0, 3.0, 1.35), 90, (1, .86, .52), 2.2, (0, 0, .8))
    l.visible_glossy = l.visible_camera = False
    return fh, D, l


def s_door(S, T):
    """Behind this door. Are you ready? The light draws stripes over their faces; Ziad lays a hand on the roots."""
    fh, D, l = doorway(21)
    b, z = A.burghi(), A.ziad((.62, 1.1, fh(.6, 1.1)), 2.3)
    sp = A.spores(90, ((-2, 2), (-1, 3), (.2, 2.6)))

    def anim(t, lt, u):
        sp(t)
        l.data.energy = 90 * (1 + .1 * math.sin(lt * 2))
        zi(T, t, z, (.32, -.46, 1.35, -1.5, .2), None, ease(seg(u, .05, .25)), brows=.5, yaw=-1.0 * ease(seg(u, .35, .5)), blink=lt - 1.2)
        bu(T, t, lt, b, -.55, .5, 2.7, z=fh(-.55, .5) + .02, look=(0, .3), wide=.9, brow=-.5, yaw=-1.0 * seg(u, .5, .6), arms=(1.3, 1.3), blink=lt - 1.9)
        A.jiggle(t, .5)
        cam((lerp(-1.5, .2, ease(u)), lerp(-2.7, -2.1, u), lerp(1.1, 1.5, u)), (0, 2, 1.3), 27, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_go(S, T):
    """No! But come on, let us go in! He covers his eyes with one claw and pushes with the other; the door swings open and the whole picture fills with light."""
    fh, D, l = doorway(22)
    b = A.burghi()
    gm = bpy.data.materials["dgl"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    sp = A.spores(140, ((-2, 2), (-1, 3), (.2, 2.6)))

    def anim(t, lt, u):
        sp(t)
        g = ease(seg(u, .50, .95))
        D.rotation_euler.z = 1.9 * g
        gm.default_value = lerp(1.1, 5., g)
        l.data.energy = lerp(90, 700, g)
        y = lerp(.2, 2.0, seg(u, .30, 1.) ** 1.3)
        turn = ease(seg(u, .26, .42))
        bu(T, t, lt, b, .0, y, lerp(.2, PI, turn), z=fh(0, y) + .02 + .04 * abs(math.sin(lt * 9)) * turn, look=(0, .2), wide=.9, brow=-.8 + 1.6 * turn, tilt=.14 * math.sin(lt * 16) * (u < .24), arms=(lerp(1.4, 2.0, turn), lerp(2.6, 2.1, turn)), blink=lt - 1.4)
        A.jiggle(t, 1.2)
        cam((lerp(-.9, .25, ease(u)), lerp(-2.5, -1.7, u), lerp(1.2, 1.5, u)), (0, 1.8, 1.32), 28, roll=lerp(.05, -.03, u))
        return {}
    return anim
