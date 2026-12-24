"""FILM 27, scene 1: breakfast for three. The guest from the window eats everything; on his leg stands a number, like a seat."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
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
PI = math.pi
SOURCES = [(1, 3, "NPR"), (5, 5, "NPR")]
X0, Y0, Z0 = .0, .95, .632


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_table)), dict(t0=w(0) - .3, f=live(s_ate)), dict(t0=g(0, .66), f=live(s_spoon)), dict(t0=w(1) - .3, f=live(s_let)), dict(t0=g(1, .42), f=live(s_eleven)), dict(t0=w(2) - .3, f=live(s_coffee)),
            dict(t0=w(3) - .3, f=live(s_drop)), dict(t0=g(3, .46), f=live(s_feet)), dict(t0=w(4) - .3, f=live(s_leg)), dict(t0=g(4, .55), f=live(s_seat)), dict(t0=w(5) - .3, f=live(s_name)), dict(t0=g(5, .42), f=live(s_five)),
            dict(t0=w(6) - .3, f=live(s_screws)), dict(t0=w(7) - .3, f=live(s_want)), dict(t0=w(8) - .3, f=live(s_window))]


def s_table(S, T):
    """Munching. Between towers of toast and fried eggs a long bill hammers up and down; a plate spins; crumbs fly."""
    P.kitchen(1.05)
    P.table()
    q = random.Random(3)
    for i in range(7):
        P.toast((-.30 + .012 * q.uniform(-1, 1), .72, Z0 + .045 + .027 * i), (0, 0, q.uniform(-.5, .5)))
    P.plate((-.30, .72, Z0), .13)
    for i, (x, y) in enumerate(((.34, .70), (.42, 1.05))):
        P.plate((x, y, Z0), .15)
        P.egg((x, y, Z0 + .012), seed=i)
    pl = P.plate((.02, .50, Z0), .16)
    P.cup((-.05, .92, Z0))
    B = P.Bird(1., "stand", (.06, 1.05, Z0), -.05)
    D_ = W.Dots(70, (.80, .48, .14), .0, "crm")
    r = np.random.default_rng(1).random((70, 4))

    def anim(t, lt, u):
        n = abs(math.sin(7.5 * lt)) ** 1.5
        B.set(t, look=(.1 * math.sin(3 * lt), -.5), nod=.15 + .62 * n, yaw=.25 * math.sin(1.9 * lt), jaw=1 - n, wide=.5, brow=-.4, blink=(lt - 1.1), wind=.3, crouch=.35 * n)
        pl.rotation_euler = (.12 * math.sin(16 * lt), .12 * math.cos(16 * lt), 16 * lt)
        g = (r[:, 0] + 1.6 * lt) % 1
        a = 2 * PI * r[:, 1]
        D_.set(np.column_stack([.03 + .34 * g * np.cos(a) * r[:, 2], .56 + .30 * g * np.sin(a) * r[:, 2], Z0 + .03 + 1.1 * g * r[:, 3] - 1.15 * g * g]), .003 + .006 * r[:, 2])
        cam((lerp(-.62, .40, u), lerp(-.45, -.20, u), lerp(.74, 1.06, u)), (.0, .82, lerp(.98, 1.02, u)), 24, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_ate(S, T):
    """He ate my breakfast! And yours! Burghi holds up an empty plate and shakes a fork; behind him the bird swallows on."""
    P.kitchen(1.05)
    P.table(.38, 1.15)
    P.plate((.45, .90, Z0), .15)
    B = P.Bird(1.05, "stand", (.50, 1.25, Z0), -.35)
    b = P.burghi()
    pl = P.plate((0, 0, 0), .17)
    F = P.spoon((0, 0, 0))

    def anim(t, lt, u):
        B.set(t, look=(-.6, .1), nod=.10 + .10 * math.sin(6 * t), yaw=-.4, jaw=.5 + .5 * math.sin(12 * t), wide=.3, brow=.3, blink=lt - 1.6, wind=.3)
        k = seg(u, .45, .55)
        bu(T, t, lt, b, -.42, .72, lerp(.25, .05, u), z=.05 + .03 * abs(math.sin(8 * lt)), look=(lerp(.6, .0, k), .1), wide=.9, brow=-1, tilt=.09 * math.sin(6 * lt), arms=(2.2 + .3 * math.sin(11 * lt), 1.9), blink=lt - 1.3)
        bpy.context.view_layer.update()
        pl.location, pl.rotation_euler = O.claw(-1) + Vector((-.02, -.02, .13)), (PI / 2 - .2, .2 * math.sin(11 * lt), 0)
        F.location, F.rotation_euler = O.claw(1) + Vector((.0, -.03, .04)), (-1.4, .3 * math.sin(9 * lt), 0)
        cam((lerp(-1.25, -.35, u), lerp(-1.25, -1.0, u), lerp(1.45, 1.22, u)), (lerp(-.10, .05, u), .95, 1.13), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_spoon(S, T):
    """And the spoon! In profile, close: head back, the brass handle slides down the long bill, a bump runs down the neck."""
    P.kitchen(1., win=None)
    B = P.Bird(2.2, "stand", (0, 1.0, .0), -PI / 2)                         # looks to the left of the picture
    H = P.spoon((0, 0, 0), s=1.7)
    bp = K.prim("ico_sphere", "bmp", P.FM["buff"](), B.B, scale=(.05, .05, .05), subdivisions=4)
    cy, cz, rr, _, _ = B.cl

    def anim(t, lt, u):
        k = ease(seg(u, .10, .50))
        g = seg(u, .50, .86)
        B.set(t, look=(0, .7), nod=-.72 + .25 * g, jaw=1 - g, wide=1., brow=.5, blink=.09 if .52 < u < .75 else 9, wind=.2)
        bpy.context.view_layer.update()
        m = B.H.matrix_world
        a, d = m @ Vector((0, -.06, .0)), (m.to_3x3() @ Vector((0, -1, .02))).normalized()
        H.location = a + d * lerp(1.15, .02, k)
        H.rotation_euler = (d * -1).to_track_quat("-Y", "Z").to_euler()
        for o in O.under(H):
            o.hide_render = k > .97
        i = int(lerp(58, 40, g))
        bp.location = (0, cy[i] - .018, cz[i])
        bp.scale = (.05 * (0 < g < .98) + .001,) * 3
        cam((lerp(-1.0, -.35, u), lerp(-1.75, -1.25, u), lerp(1.55, 1.75, u)), (lerp(-.62, -.55, u), 1.0, lerp(1.92, 1.78, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_let(S, T):
    """Let him eat. Ziad comes with a pan and lets a new pancake sail through the air; the bird follows it with its eyes."""
    P.kitchen(1.05)
    P.table(-.30, 1.0)
    P.plate((-.25, .72, Z0), .16)
    B = P.Bird(1.05, "stand", (-.42, 1.15, Z0), .45)
    z = P.ziad((.62, 1.15, 0), -.35)
    E = K.empty("pan", (0, 0, 0))
    K.prim("cylinder", "pn", G.INK(), E, radius=.15, depth=.03, vertices=60, bevel=.01)
    K.tube("pn", [(.14, 0, .0), (.22, 0, .02), (.38, 0, .03)], .013, O.WOOD(1), E)
    c = K.prim("cylinder", "pc", K.pbr("g_pc", (.80, .46, .12), .8, bump=.4, bscale=14, col2=(.58, .28, .06), cscale=5), None, radius=.115, depth=.016, vertices=60, bevel=.007)

    def anim(t, lt, u):
        k = seg(u, .22, .70)
        y = 4 * k * (1 - k)
        hp = Vector((.40, .72, 1.06 + .10 * math.exp(-((u - .24) / .05) ** 2)))
        zi(T, t, z, None, A.grip(z, hp, -.3, .9), 1, yaw=-.30, pitch=-.12 * y + .05, brows=.6, blink=lt - .7)
        E.location, E.rotation_euler = hp + Vector((-.36, -.06, .0)), (0, -.15 * math.exp(-((u - .26) / .05) ** 2), .15)
        c.location = Vector((lerp(.04, -.25, k), .68, 1.09 + .72 * y - .43 * k))
        c.rotation_euler = (0, -9.4 * k, 0)
        B.set(t, look=(.5 - .3 * k, 1.3 * y - .5 * k), nod=-.45 * y + .2 * k, yaw=.2, wide=.8, jaw=.5 * y, brow=.6, blink=9, wind=.3)
        cam((lerp(.70, -.30, u), lerp(-1.55, -1.30, u), lerp(1.12, 1.32, u)), (lerp(.12, .02, u), 1.0, lerp(1.22, 1.26, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_eleven(S, T):
    """Eleven days without a bite: a table without an end, eleven bright empty plates; above every plate a little sun goes by. We race along."""
    P.air("mud27", 1., (0, 4, .8))
    K.prim("cube", "lt", O.WOOD(1), None, loc=(0, 7, .59), scale=(.62, 9, .04), size=2, bevel=.02)
    K.prim("cube", "lt", mat("g_run", (.46, .115, .022), .9, bump=.4, bscale=60), None, loc=(0, 7, .633), scale=(.30, 9, .003), size=2)
    P.Sea(-.3).set(0, 0)
    SN = []
    for i in range(11):
        P.plate((0, .9 + 1.05 * i, .636), .30)
        P.spoon((.44, .9 + 1.05 * i, .642), (0, 0, 0), s=1.6)
        s = P.sun((0, .9 + 1.05 * i, 1.2), .085, 1.2)
        SN.append(s)
    V.digits("11", O.GOLD(), .9, .10, .012, None, (0, 13.6, .64))

    def anim(t, lt, u):
        for i, s in enumerate(SN):
            a = 2.2 * t - .55 * i
            s.location = (.55 * math.cos(a), .9 + 1.05 * i, .75 + .55 * abs(math.sin(a)))
        k = ease(seg(u, .0, 1.))
        cam((lerp(.85, -.35, k), lerp(-.9, 6.4, k), lerp(1.55, 1.25, k)), (0, lerp(3.0, 13.4, k), lerp(.66, 1.02, k)), 21, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_coffee(S, T):
    """Not even coffee?! Burghi pours without looking; the cup runs over, the saucer runs over."""
    P.kitchen(1.05)
    P.table(.12, .80)
    P.cup((.16, .45, Z0), 1.35)
    pl = P.plate((.16, .45, Z0 - .004), .14)
    m = mat("g_cof", (.055, .022, .008), .06, coat=1.)
    pd = K.prim("cylinder", "pud", m, None, loc=(.16, .45, Z0 + .012), radius=1., depth=.006, vertices=60)
    b = P.burghi()
    E = K.empty("pot", (0, 0, 0))
    V.lathe("po", [(0, 0), (.085, 0), (.09, .02), (.062, .14), (.058, .17), (.066, .19), (.05, .20), (.02, .215), (.018, .235), (0, .24)], P.COP(), E, n=60)
    K.tube("po", [(-.07, 0, .06), (-.13, 0, .10), (-.16, 0, .175)], .014, P.COP(), E, [1.4, 1, .7])
    K.tube("po", [(.062, 0, .16), (.13, 0, .15), (.125, 0, .07), (.08, 0, .04)], .011, O.WOOD(2), E)
    J = K.prim("cylinder", "jet", m, None, radius=.009, depth=1., vertices=20)

    def anim(t, lt, u):
        bu(T, t, lt, b, .30, 1.02, -.15, z=.10, look=(-.1, .1), wide=1, brow=-.8, tilt=.07 * math.sin(3 * lt), nod=-.05, arms=(1.2, 1.2), blink=lt - .8)
        E.location, E.rotation_euler = (.335, .56, Z0 + .30), (0, -.75 + .03 * math.sin(9 * t), .55)
        bpy.context.view_layer.update()
        s = E.matrix_world @ Vector((-.16, 0, .175))
        q = Vector((.16, .45, Z0 + .12))
        J.location, J.scale = (s + q) / 2, (1 + .2 * math.sin(20 * t), 1, (s - q).length)
        J.rotation_euler = (s - q).to_track_quat("Z", "Y").to_euler()
        r = lerp(.07, .19, ease(u))
        pd.scale = (r, r * .95, 1)
        cam((lerp(-.65, .10, u), lerp(-.85, -.55, u), lerp(1.12, 1.02, u)), (.20, .75, lerp(1.0, .98, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_drop(S, T):
    """Not a drop of water. One big drop hangs on a brass tap, swells, trembles... and creeps back in."""
    P.kitchen(.9, win=None)
    E = K.empty("tap", (0, .8, 1.15))
    K.tube("tp", [(0, 1.7, .10), (0, .5, .12), (0, .16, .15), (0, .0, .10), (0, .0, -.02)], .045, O.BRASS(), E, [1, 1, 1, 1, .95])
    V.lathe("tp", [(.050, -.05), (.058, -.045), (.058, .0), (.045, .01)], O.GOLD(), E, n=50)
    K.tube("tp", [(0, .36, .15), (0, .36, .30)], .018, O.BRASS(), E)
    H = K.empty("hnd", (0, .36, .31), E)
    for a in range(4):
        K.tube("tp", [(0, 0, 0), (.10 * math.cos(a * PI / 2), .10 * math.sin(a * PI / 2), .012)], .014, O.GOLD(), H, [.8, 1.4])
    dm = K.pbr("g_drp", (.50, .90, .74), .02, coat=1., alpha=.55, emit=(.06, .35, .24), es=.05)
    D_ = V.lathe("dr", [(0, -.155), (.030, -.148), (.054, -.120), (.060, -.090), (.050, -.055), (.028, -.020), (.022, 0)], dm, E, n=60)
    D_.location.z = -.045
    K.light("AREA", (.9, .4, .9), 26, (.7, 1, .8), .5, (0, .8, 1.0))
    K.light("AREA", (-.9, -.2, 1.7), 26, (1, .80, .5), .6, (0, .8, 1.05))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55)) * (1 - ease(seg(u, .72, .97)))
        D_.scale = (.45 + .75 * k + .02 * math.sin(17 * t), .45 + .75 * k - .02 * math.sin(17 * t), .15 + 1.15 * k)
        H.rotation_euler.z = 1.6 * ease(seg(u, .66, .85)) - .8 * ease(seg(u, 0, .2))
        cam((lerp(-.48, .28, u), lerp(-.12, .05, u), lerp(1.02, 1.10, u)), (0, .8, lerp(1.10, 1.07, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_feet(S, T):
    """And he did not land once. Two thin legs hang above a sea that races by; a wave licks up at the toes and misses."""
    P.air("dusk27", 1., (0, 2, 1.))
    P.sun((-10, 90, 6), 5.)
    sea = P.Sea(-.95)
    B = P.Bird(3.6, "fly", loc=(0, 1.9, .55), rot=PI)
    P.key(.8, (0, 1.5, .5))

    def anim(t, lt, u):
        sea.set(t, -6., .22)
        B.set(t, 6., .8)
        for e, _, q in B.L:
            e.rotation_euler.x = -.95 + .10 * math.sin(3 * t + q)
        cam((lerp(-1.15, -.45, u), lerp(-.75, -.55, u), lerp(-.42, .02, u)), (0, 1.2, lerp(.10, .22, u)), 22, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_leg(S, T):
    """There is a number on his leg: through a big reading glass a thin black leg with a saffron flag: B6. Behind the glass a huge eye."""
    P.kitchen(1.05)
    P.table()
    B = P.Bird(2.0, "stand", (.10, 1.05, Z0), .0)
    b = P.burghi()
    E = K.empty("len", (0, 0, 0))
    K.prim("torus", "ln", O.BRASS(), E, rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.012, major_segments=80)
    K.tube("ln", [(0, 0, -.14), (0, 0, -.32)], .016, O.WOOD(1), E)
    X.thin(K.prim("cylinder", "ln", K.pbr("g_len", (.8, 1, .9), .02, coat=1., alpha=.10), E, rot=(PI / 2, 0, 0), radius=.125, depth=.006, vertices=70))

    def anim(t, lt, u):
        B.set(t, look=(.3, -.6), nod=.5, yaw=.3, wide=.3, blink=lt - 1.)
        B.fl.scale = (1.35,) * 3
        bu(T, t, lt, b, -.52, .92, .62, z=.02, look=(.55, -.35), wide=1, brow=.2, nod=.15, tilt=.05, arms=(.9, 1.4), blink=lt - 1.3)
        E.location, E.rotation_euler = (lerp(.0, .27, ease(seg(u, .0, .45))), .62, 1.02), (.05, .10, .15)
        cam((lerp(.75, .42, u), lerp(-.28, .02, u), lerp(1.10, 1.02, u)), (lerp(.0, .08, u), .95, lerp(1.06, 1.02, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_seat(S, T):
    """That is a seat number! Burghi has a kitchen chair with a paper B6 on its back and dusts it for the guest like a steward."""
    P.kitchen(1.05)
    b = P.burghi()
    E = Q.chair((.62, 1.15, 0), .15, 1.05)
    C_ = K.empty("tkt", (.60, .84, .80))
    K.prim("cube", "tk", O.IVOR(), C_, scale=(.17, .006, .11), size=2, bevel=.01)
    K.prim("cube", "tk", P.SAFF(), C_, loc=(0, -.007, .085), scale=(.17, .002, .022), size=2)
    V.digits("B6", G.INK(), .20, .004, 0., C_, (0, -.012, -.075))
    B = P.Bird(1.0, "stand", (-1.0, 1.35, 0), .5)

    def anim(t, lt, u):
        C_.location = (.62, .80, 1.05)
        C_.rotation_euler = (0, .05 * math.sin(7 * lt), .15)
        bu(T, t, lt, b, -.05, .95, lerp(.5, -.2, u), z=.05 + .02 * abs(math.sin(9 * lt)), look=(.6, 0), wide=.7, brow=.8, tilt=.08, nod=.12 * abs(math.sin(4 * lt)), arms=(1.0, 2.0 + .3 * math.sin(12 * lt)), blink=lt - .7)
        B.set(t, look=(.8, .4), yaw=.3, wide=.4, brow=.5, walk=1.6 * lt, blink=lt - 1.1, wind=.3)
        B.E.location.x = lerp(-1.25, -.75, u)
        cam((lerp(.75, -.25, u), lerp(-1.65, -1.35, u), lerp(1.05, 1.25, u)), (.02, 1.0, .92), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_name(S, T):
    """It is his name. Portrait of B6: scarf, long bill, he looks proud from one of us to the other; Ziad behind him smiles."""
    P.kitchen(1.05)
    P.table(-.45, 1.0)
    B = P.Bird(1.5, "stand", (-.55, 1.0, Z0 - .15), .45)
    z = P.ziad((.62, 1.15, 0), -.25)

    def anim(t, lt, u):
        B.set(t, look=(lerp(-.5, .7, ease(seg(u, .4, .6))), .1), nod=-.18, yaw=lerp(.15, -.25, ease(seg(u, .4, .6))), wide=.2, brow=.7, blink=lt - .8, wind=.5)
        zi(T, t, z, None, (-.26, -.36, 1.12, -.5, .6), 1, yaw=-.25, pitch=.10, brows=.6, blink=lt - 1.4)
        cam((lerp(-.95, -.40, u), lerp(-.95, -.75, u), lerp(1.35, 1.55, u)), (lerp(-.02, .06, u), 1.1, 1.38), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_five(S, T):
    """He was only five months old: a little cake, five candles; the bill is longer than the cake; he blows, they all go out."""
    P.kitchen(.75)
    P.table()
    V.lathe("ck", [(0, 0), (.17, 0), (.175, .01), (.175, .10), (.165, .115), (0, .118)], K.pbr("g_cak", (.42, .20, .07), .85, bump=.8, bscale=30), None, n=70).location = (.02, .62, Z0 + .01)
    V.lathe("ck", [(0, .001), (.168, .0), (.180, -.012), (.176, -.035), (.170, -.020), (.0, -.01)], mat("g_ice", (.86, .72, .40), .3, coat=.6, sss=.3), None, n=70, wave=.0).location = (.02, .62, Z0 + .132)
    P.plate((.02, .62, Z0), .24)
    Fl = []
    for i in range(5):
        a = 2 * PI * i / 5 + .3
        x, y = .02 + .11 * math.cos(a), .62 + .11 * math.sin(a)
        K.prim("cylinder", "cn", (P.SAFF(), G.OLIV())[i % 2], None, loc=(x, y, Z0 + .17), radius=.008, depth=.09, vertices=20)
        f = V.lathe("fl", [(0, 0), (.009, .010), (.011, .020), (.006, .038), (0, .055)], K.pbr("g_flm", (1, .55, .10), .4, emit=(1, .46, .06), es=2.6), None, n=20)
        f.location = (x, y, Z0 + .222)
        l = K.light("POINT", (x, y, Z0 + .26), 1.6, (1, .56, .18), .02)
        Fl.append((f, l))
    B = P.Bird(.86, "stand", (.06, 1.06, Z0), -.02)

    def anim(t, lt, u):
        k = 1 - seg(u, .62, .70)
        B.set(t, look=(0, -.5), nod=lerp(-.05, .32, ease(seg(u, .35, .62))), jaw=.7 * seg(u, .4, .6) * (u < .8), wide=.7, brow=.6, blink=lt - .7, wind=.3, crouch=.3 * ease(seg(u, .35, .62)))
        for i, (f, l) in enumerate(Fl):
            f.scale = (k, k, k * (1 + .18 * math.sin(15 * t + i)))
            f.rotation_euler.x = -.9 * seg(u, .55, .62)
            l.data.energy = 1.8 * k
        cam((lerp(.50, -.22, u), lerp(-.28, -.05, u), lerp(1.12, 1.02, u)), (.03, .75, lerp(1.0, 1.0, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_screws(S, T):
    """And I, in my fifth month, was a box of screws! Burghi shows a wooden box: screws, springs, and in the middle two big round eyes that blink."""
    P.kitchen(1.05)
    b = P.burghi()
    E = K.empty("bxs", (0, 0, 0))
    for x, y, sx, sy in ((0, -.16, .26, .012), (0, .16, .26, .012), (-.25, 0, .012, .16), (.25, 0, .012, .16)):
        K.prim("cube", "bx", O.WOOD(1), E, loc=(x, y, 0), scale=(sx, sy, .10), size=2, bevel=.005)
    K.prim("cube", "bx", O.WOOD(1), E, loc=(0, 0, -.09), scale=(.25, .16, .01), size=2)
    q = random.Random(5)
    for i in range(110):
        m = (O.BRASS(), P.COP(), O.GOLD())[i % 3]
        e = K.empty("scr", (q.uniform(-.21, .21), q.uniform(-.13, .13), q.uniform(-.01, .085)), E)
        e.rotation_euler, e.scale = (q.uniform(0, 3), q.uniform(0, 3), q.uniform(0, 6)), (q.uniform(.7, 1.2),) * 3
        if i % 4:
            K.prim("cylinder", "sw", m, e, radius=.0065, depth=.055, vertices=12)
            K.prim("cylinder", "sw", m, e, loc=(0, 0, .03), radius=.014, depth=.007, vertices=24, bevel=.002)
        else:
            K.prim("torus", "sw", m, e, major_radius=.018, minor_radius=.006, major_segments=6)
    import sea5 as Z5
    ey = Z5.eyes(E, .060, .075, -.06, .115)
    K.prim("torus", "bb", P.SAFF(), E, loc=(0, -.10, .035), rot=(PI / 2 - .3, 0, 0), major_radius=.030, minor_radius=.010)

    def anim(t, lt, u):
        bu(T, t, lt, b, .05, 1.15, .0, z=.05, look=(-.0, -.45), wide=.3, brow=.9, nod=.16, tilt=.10 * math.sin(2 * lt), arms=(1.25, 1.25), blink=lt - 1.0)
        E.location = (.05, .58, .90 + .01 * math.sin(5 * t))
        E.rotation_euler = (.42, .04 * math.sin(3 * t), 0)
        Z5.look(ey, .5 * math.sin(2.4 * lt), .2, .060, (lt - .9) % 1.7, .2)
        cam((lerp(-.75, .40, u), lerp(-1.05, -.80, u), lerp(1.55, 1.42, u)), (.05, .85, 1.08), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_want(S, T):
    """Do you want to see his journey from the start? Ziad pulls the window shutters open: no street outside, but a wide shining plain of mud under honey light."""
    P.kitchen(1.0, win=.45, wide=.95)
    P.mudflat("mud27", .4, z=.45, seed=4, front=2.9)
    z = P.ziad((-.62, 1.75, 0), .45)
    SH = []
    for s in (-1, 1):
        e = K.empty("shu", (.45 + s * .93, 2.50, 1.64))
        K.prim("cube", "sh", mat("g_shu", (.030, .20, .13), .45, coat=.5), e, loc=(-s * .465, 0, 0), scale=(.46, .02, .60), size=2, bevel=.01)
        for i in range(9):
            K.prim("cube", "sh", mat("g_shu", (.030, .20, .13), .45, coat=.5), e, loc=(-s * .465, -.025, -.50 + .125 * i), rot=(.5, 0, 0), scale=(.38, .006, .045), size=2)
        SH.append((e, s))
    B = [P.Bird(.9, "stand", (.2 + .9 * i, 5.5 + 1.2 * i, .45), .4 + .8 * i, tag=False, scarf=False, flag=False) for i in range(2)]

    def anim(t, lt, u):
        k = ease(seg(u, .30, .62))
        for e, s in SH:
            e.rotation_euler.z = s * 2.0 * k * 1
        for i, q in enumerate(B):
            q.set(t, nod=.5 + .4 * math.sin(4 * t + i), walk=1.2 * t, wind=0)
        zi(T, t, z, A.grip(z, Vector((lerp(.20, -.25, k), 2.28 - .25 * k, 1.42)), .1, .8), None, 1, yaw=.25 - .5 * (1 - k), pitch=.02, brows=.7, blink=lt - .8)
        cam((lerp(-.05, .30, u), lerp(-1.05, -.15, u), lerp(1.35, 1.55, u)), (lerp(.0, .28, u), 2.4, 1.52), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_window(S, T):
    """I want a window seat! Burghi has pulled the chair to the window, straps himself in, waves a scarf at the plain outside; B6 stands next to him on the sill."""
    P.kitchen(.9, win=.15, wide=1.05)
    P.mudflat("mud27", .4, z=.45, seed=4, front=2.9)
    Q.chair((-.25, 1.75, 0), .1, 1.1)
    b = P.burghi()
    B = P.Bird(.95, "stand", (.72, 2.42, 1.09), .5)
    Bt = K.tube("blt", [(-.52, 1.55, .72), (-.30, 1.36, .78), (.02, 1.55, .72)], .022, P.LEAT(), None)

    def anim(t, lt, u):
        bu(T, t, lt, b, -.25, 1.66, lerp(.0, .35, u), z=.42 + .03 * abs(math.sin(7 * lt)), look=(.5, .1), wide=1, brow=.8, tilt=.07 * math.sin(7 * lt), arms=(2.5 + .3 * math.sin(10 * lt), 2.3), blink=lt - .9)
        B.set(t, look=(-.6, -.2), yaw=-.3, nod=.05 + .12 * math.sin(3 * lt), wide=.3, brow=.6, blink=lt - .6, wind=.6)
        cam((lerp(-.95, -.10, u), lerp(-.75, -.25, u), lerp(1.75, 1.55, u)), (lerp(.05, .14, u), 1.9, 1.42), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim
