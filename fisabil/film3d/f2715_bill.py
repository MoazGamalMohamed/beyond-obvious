"""FILM 27, scene 15: the bill for the breakfast. The bathroom door closes; eleven days; and in the kitchen sink sits a fish who asks for a lawyer."""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_burp)), dict(t0=w(0) - .3, f=live(s_spoon)), dict(t0=w(1) - .3, f=live(s_forgive)), dict(t0=g(1, .44), f=live(s_coffee)), dict(t0=w(2) - .3, f=live(s_where)), dict(t0=e(2) + .15, f=live(s_door)),
            dict(t0=w(3) - .3, f=live(s_you)), dict(t0=w(4) - .3, f=live(s_knock)), dict(t0=w(5) - .3, f=live(s_next)), dict(t0=g(5, .36), f=live(s_river)), dict(t0=w(6) - .3, f=live(s_ear)), dict(t0=w(7) - .3, f=live(s_rings)),
            dict(t0=e(7) + .15, f=live(s_drip)), dict(t0=w(8) - .3, f=live(s_lawyer))]


def laid(seed=1):
    """The end of a breakfast: crumbs, empty plates, one cup."""
    P.table(0, .95, .63, .80)
    q = random.Random(seed)
    for x, y in ((-.38, .80), (.36, .82), (.0, 1.30), (-.05, .66)):
        P.plate((x, y, .635), .15)
        for i in range(7):
            K.prim("ico_sphere", "crb", mat("g_crb", (.55, .30, .09), .9), None, loc=(x + q.uniform(-.09, .09), y + q.uniform(-.09, .09), .650), scale=(q.uniform(.005, .012),) * 3, subdivisions=1)
    for i in range(16):
        K.prim("ico_sphere", "crb", mat("g_crb", (.55, .30, .09), .9), None, loc=(q.uniform(-.5, .5), .95 + q.uniform(-.5, .5), .640), scale=(q.uniform(.004, .010),) * 3, subdivisions=1)


def s_burp(S, T):
    """A cup comes down on a saucer: clink. The bird sits behind the empty table like a guest who has paid; his cheeks... his chest swells; a small burp; two crumbs fly."""
    P.kitchen(1.05)
    laid(1)
    B = P.Bird(1.5, "stand", (.0, 1.72, .22), 0)
    c = P.cup((.30, .60, .64), 1.05)
    q = np.random.default_rng(3).random((14, 3))
    D_ = W.Dots(14, (.62, .36, .12), .1, "crm")

    def anim(t, lt, u):
        c.location.z = lerp(.86, .640, ease(seg(u, .0, .20)))
        s = seg(u, .30, .62)
        j = max(0, u - .64) * 3
        B.set(t, look=(0, .1), nod=lerp(.05, -.30, ease(s)) + .5 * (u > .64) * math.exp(-10 * max(0, u - .64)), jaw=1. * (.64 < u < .82), fat=1.35 + .20 * ease(s) * (u < .64), brow=.6, wide=lerp(-.2, .9, u > .64), blink=lt - .4, wind=.2)
        bpy.context.view_layer.update()
        h = B.H.matrix_world @ Vector((0, -.38, .02))
        D_.set(np.array(h) + np.column_stack([(q[:, 0] - .5) * j, -.9 * j * q[:, 1], .5 * j * (q[:, 2] - .2) - .9 * j * j]), .008 * (0 < j < .8))
        cam((lerp(-.95, .40, u), lerp(-.75, -.45, u), lerp(1.45, 1.15, u)), (0, 1.2, lerp(.95, 1.02, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_spoon(S, T):
    """So that is why he ate the spoon. Burghi holds up the bent brass spoon, comes close to it, one eye huge in the bowl... looks from the spoon to the bird; the bird looks out of the window."""
    P.kitchen(1.05)
    laid(2)
    B = P.Bird(1.5, "stand", (.66, 1.78, .20), -.35)
    b = P.burghi()
    s = P.spoon((0, 0, 0), (0, 0, 0), None, 1.35)

    def anim(t, lt, u):
        k = ease(seg(u, .5, .7))
        bu(T, t, lt, b, -.32, 1.62, .15 + .4 * k, z=.16, look=(lerp(.5, .9, k), lerp(-.1, .2, k)), wide=.6, brow=lerp(.3, -.8, k), tilt=.10, nod=.05, arms=(1.0, 2.0), blink=lt - .8)
        B.set(t, look=(.8, .4) if u > .5 else (-.6, 0), yaw=lerp(-.2, .55, k), fat=1.4, brow=.2, wide=.4, wind=.2, blink=lt - 1.1)
        bpy.context.view_layer.update()
        s.location, s.rotation_euler = O.claw(1) + Vector((0, -.03, .10)), (-PI / 2 + .1, .2 * math.sin(2 * lt), .2)
        cam((lerp(.75, -.25, u), lerp(-.40, -.10, u), lerp(1.55, 1.35, u)), (.05, 1.6, 1.26), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_forgive(S, T):
    """Forgive him, Burghi. Ziad puts a hand on the round shoulder; all three behind the table, the window honey gold."""
    P.kitchen(1.05)
    laid(3)
    z = P.ziad((-.42, 1.75, 0), .15)
    b = P.burghi()
    B = P.Bird(1.45, "stand", (.92, 1.72, .22), -.45)

    def anim(t, lt, u):
        bu(T, t, lt, b, .26, 1.62, -.10, z=.16, look=(-.6, .4), wide=.2, brow=-.4, tilt=.08, arms=(.8, .8), blink=lt - .9)
        zi(T, t, z, (.62, -.22, 1.12, -.2, -.6), (-.30, -.22, .98, -.6, .4), 1, yaw=.45, pitch=.10, brows=.5, lean=.05, tilt=.08, blink=lt - .7)
        B.set(t, look=(-.6, .1), yaw=-.35, fat=1.4, brow=-.5, wide=.5, wind=.2, nod=.08, blink=lt - 1.3)
        cam((lerp(-.85, .35, u), lerp(-.60, -.35, u), lerp(1.50, 1.40, u)), (.10, 1.6, 1.22), 19, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_coffee(S, T):
    """...he crossed the ocean to have breakfast with us. In the coffee cup lies a tiny sea with waves; over it flies a tiny godwit, past the rim, over the check cloth, and lands on the last piece of toast."""
    P.kitchen(.95)
    P.table(0, .95, .63, .80)
    P.plate((.42, 1.10, .635), .17)
    P.toast((.42, 1.10, .662), (0, 0, .3))
    P.cup((-.28, .95, .635), 2.6, None, False)
    n = 90
    X_, Y_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    A_ = np.arctan2(Y_, X_)
    Rq = np.maximum(np.abs(X_), np.abs(Y_)) * .157
    SE = K.mesh("cse", np.zeros((n * n, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], G.WATER(), None)
    B = P.Bird(.17, "fly")
    x_, y_ = -.28 + Rq * np.cos(A_), .95 + Rq * np.sin(A_)
    P.key(.18, (0, 1, .8))

    def anim(t, lt, u):
        A.put(SE, np.stack([x_, y_, .872 + .008 * np.sin(50 * x_ + 20 * y_ + 4 * t) + .006 * np.sin(70 * y_ - 30 * x_ - 5 * t)], -1).reshape(-1, 3))
        k = ease(u)
        p0, p1, p2 = Vector((-.60, .86, .99)), Vector((.0, .92, 1.14)), Vector((.42, 1.08, .735))
        p = p0 * (1 - k) ** 2 + p1 * 2 * k * (1 - k) + p2 * k * k
        B.E.location = p
        B.E.rotation_euler = (-.25 * seg(u, .7, 1.), .12 * math.sin(3 * lt), PI / 2 + .15)
        B.set(t, 11., 1. - .5 * seg(u, .85, 1), blink=9, wide=.3, nod=.1)
        cam((lerp(-.75, .30, u), lerp(.22, .28, u), lerp(1.10, .98, u)), (lerp(-.35, .30, u), .98, lerp(.90, .76, u)), 21, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_where(S, T):
    """The last question, B6. Where is... the bathroom? Burghi, very serious, nose to bill; the bird's eyes grow; his feet tread on the spot, faster and faster."""
    P.kitchen(1.05, win=.1)
    B = P.Bird(1.75, "stand", (.42, 1.35, 0), -.75)
    b = P.burghi()

    def anim(t, lt, u):
        k = seg(u, .45, .6)
        bu(T, t, lt, b, -.52, 1.35, .75, z=.03, look=(.8, .1), wide=.3 + .5 * k, brow=-.5, tilt=.08, nod=.04, arms=(.8, 1.6), blink=lt - .8)
        B.set(t, look=(-.4, .0) if u < .5 else (.7 * math.sin(9 * lt), .0), yaw=-.15, fat=1.45, brow=lerp(.2, -1, k), wide=lerp(.2, 1, k), walk=k * 5.5 * (lt), crouch=.15 * k, wind=.2, blink=(lt - .9) if u < .5 else 9)
        cam((lerp(-1.0, .15, u), lerp(-.95, -.60, u), lerp(.65, .95, u)), (-.05, 1.35, .88), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def bath(open_=0.):
    """A corridor wall with the bathroom door, green, with a brass duck on it. Returns (door, light)."""
    P.air("mud27", .4, (0, 1.5, 1))
    O.parquet(-4, 3, 6)
    w_ = K.pbr("g_wll", (.62, .42, .17), .85, bump=.2, bscale=30)
    for x in (-1.95, 1.95):
        K.prim("cube", "wl", w_, None, loc=(x, 2.2, 1.6), scale=(1.45, .06, 1.6), size=2)
        K.prim("cube", "wl", mat("g_gre2", (.022, .165, .105), .35, coat=.8), None, loc=(x, 2.13, .45), scale=(1.45, .02, .45), size=2)
        K.prim("cube", "wl", O.WOOD(1), None, loc=(x, 2.11, .92), scale=(1.45, .035, .025), size=2)
    K.prim("cube", "wl", w_, None, loc=(0, 2.2, 2.75), scale=(.52, .06, .65), size=2)
    for x in (-.52, .52):
        K.prim("cube", "wl", O.WOOD(0), None, loc=(x, 2.10, 1.06), scale=(.05, .06, 1.08), size=2, bevel=.012)
    K.prim("cube", "wl", O.WOOD(0), None, loc=(0, 2.10, 2.16), scale=(.58, .065, .06), size=2, bevel=.012)
    A_, q = [], random.Random(3)
    for i in range(-6, 7):
        for j in range(11):
            A_.append((i * .2, 3.4, .1 + j * .2, .094, .02 + q.uniform(0, .004), .094))
    P.Y.boxes("btl", A_, mat("g_kti", (.72, .60, .38), .18, coat=1.), None, 0, 2, .006)
    D_ = K.empty("dor", (-.46, 2.14, 0))
    m = mat("g_dgr", (.030, .20, .13), .4, coat=.7)
    K.prim("cube", "do", m, D_, loc=(.46, 0, 1.05), scale=(.46, .028, 1.04), size=2, bevel=.012)
    for z, h in ((.58, .40), (1.52, .42)):
        K.prim("cube", "do", mat("g_dg2", (.018, .135, .085), .45, coat=.6), D_, loc=(.46, -.026, z), scale=(.33, .012, h), size=2, bevel=.01)
    K.prim("uv_sphere", "do", O.GOLD(), D_, loc=(.84, -.075, 1.02), radius=.038, segments=30, ring_count=20)
    # a duck in relief
    e = K.empty("ddk", (.46, -.042, 1.56), D_)
    for l, r_ in (((0, 0, 0), (.13, .016, .085)), ((-.085, 0, .115), (.062, .016, .060)), ((.115, 0, .045), (.05, .012, .035))):
        K.prim("uv_sphere", "do", O.GOLD(), e, loc=l, scale=r_, segments=40, ring_count=24)
    K.prim("cube", "do", P.RUST(), e, loc=(-.155, 0, .108), scale=(.030, .010, .011), size=2, bevel=.006)
    l_ = K.light("AREA", (0, 3.0, 2.3), 45, (1, .84, .52), .5, (0, 2.6, .5))
    K.light("AREA", (-1.6, -.8, 2.8), 95, (1, .82, .54), 1.4, (0, 1.6, .9)).visible_glossy = False
    K.light("AREA", (2.0, -.2, 2.2), 42, (.62, 1, .78), 1.2, (0, 1.6, .9)).visible_glossy = False
    return D_, l_


def s_door(S, T):
    """The bird looks at the door with the brass duck. He goes in with dignity, tail last; the door closes. Click."""
    D_, l_ = bath()
    B = P.Bird(1.6, "stand", (.0, 1.2, 0), PI)

    def anim(t, lt, u):
        k = seg(u, .12, .62)
        B.E.location = (.02 * math.sin(20 * k), lerp(1.25, 2.75, k), 0)
        B.set(t, walk=9 * k, look=(0, .2), fat=1.4, wind=.2, nod=.05, yaw=.9 * (1 - seg(u, .02, .12)))
        D_.rotation_euler.z = lerp(1.35, 0, ease(seg(u, .68, .86)))
        l_.data.energy = 45
        cam((lerp(-1.1, .35, u), lerp(-1.0, -.75, u), lerp(.65, 1.25, u)), (0, 2.0, lerp(.90, 1.12, u)), 20, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_you(S, T):
    """And you, what is the longest way you have travelled without a stop? Ziad sits... stands at the table, leans on both hands, asks us; behind him the window."""
    P.kitchen(1.05, win=.75)
    P.table(0, .95, .63, .80)
    P.cup((.30, .72, .635), 1.05)
    P.plate((-.32, .75, .635), .15)
    z = P.ziad((.0, 1.72, 0), 0)

    def anim(t, lt, u):
        a = math.sin(2.2 * lt)
        zi(T, t, z, (.30, -.44, 1.04 + .05 * max(0, a), .3, .8), (-.36, -.40, .98 + .04 * max(0, -a), -.2, .5), 1, yaw=.05 * math.sin(1.3 * lt), pitch=.02, brows=.8, lean=.08, tilt=.05 * a, blink=(lt - .8) % 2.3)
        cam((lerp(-.75, .25, u), lerp(-.25, .20, u), lerp(1.55, 1.44, u)), (.02, 1.6, 1.34), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_knock(S, T):
    """Eleven days in the bathroom! Burghi hammers on the green door with both claws; behind him a queue: the crab with a towel, the rubber duck; out of the gap below comes foam."""
    D_, l_ = bath()
    import aqua as AQ
    b = P.burghi()
    c, mv = AQ.crab(None, (.62, .20, .05), 1.0)
    d = O.duck(.75)
    n = 240
    q = np.random.default_rng(6).random((n, 4))
    F = W.Dots(n, (.88, .84, .66), .1, "foa")

    def anim(t, lt, u):
        h = math.sin(20 * lt)
        D_.rotation_euler.z = .012 * abs(h)
        turn = ease(seg(u, .40, .52)) * (1 - ease(seg(u, .80, .90)))
        bu(T, t, lt, b, -.05, 1.62, lerp(PI - .75, .35, turn), z=.03 + .05 * abs(math.sin(8 * lt)), look=(.3, .1), wide=1, brow=-1, tilt=.07 * math.sin(6 * lt), arms=(2.3 + .4 * h * (1 - turn), 2.3 - .4 * h * (1 - turn)), blink=9)
        mv(t, .4 + .3 * math.sin(3 * lt), .8)
        c.location, c.rotation_euler = (.72, 1.30, 0), (0, 0, .3)
        d.location, d.rotation_euler = (1.18, 1.05, 0), (0, .06 * math.sin(4 * lt), -1.3)
        r = seg(u, .05, 1.)
        y = 2.08 - .75 * r * q[:, 1] ** .7
        F.set(np.column_stack([(q[:, 0] - .5) * (.86 + .5 * r * q[:, 1]), y, .01 + .06 * q[:, 2] * r]), (.012 + .035 * q[:, 3]) * np.minimum(1, 3 * r) * (q[:, 1] < .15 + r))
        cam((lerp(1.5, -.25, u), lerp(-.75, -.55, u), lerp(.75, 1.15, u)), (.20, 1.75, lerp(.85, .92, u)), 19, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_next(S, T):
    """Follow us. For in the next film: Ziad pulls a dark cloth from something on the table: a slab of grey stone; in it, amber and fine, the skeleton of a fish."""
    P.kitchen(.75, win=None)
    P.table(0, .95, .63, .80, cloth=False)
    z = P.ziad((-.10, 1.78, 0), 0)
    E = K.empty("slb", (.04, 1.0, .68))
    E.rotation_euler = (.55, 0, 0)
    slab(E)
    n = 60
    X_, Y_ = np.meshgrid(np.linspace(-.56, .56, n), np.linspace(-.36, .36, n))
    CL = K.mesh("clo", np.zeros((n * n, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], mat("g_clt", (.022, .165, .105), .8, bump=.3, bscale=80, sss=.05), None)
    K.light("AREA", (.8, .1, 1.7), 26, (1, .72, .34), .4, (0, 1, .7))

    def anim(t, lt, u):
        k = ease(seg(u, .25, .70))
        x = X_ + 1.25 * k * (1 + .2 * Y_)
        zz = .80 + .02 * np.sin(9 * X_ + 6 * Y_) + .30 * k * np.sin(PI * np.clip(X_ + .56, 0, 1.1) / 1.1) + .05 * np.sin(12 * X_ - 9 * lt) * k - .55 * np.maximum(0, x - .75)
        A.put(CL, np.stack([x, 1.0 + .86 * Y_ - .1 * k, zz + .48 * Y_], -1).reshape(-1, 3))
        zi(T, t, z, (lerp(.30, .66, k), -.44, lerp(1.0, 1.24, k), -.5, .5), (-.36, -.36, 1.0, -.5, .5), 1, yaw=.12 * math.sin(2 * lt), pitch=.08, brows=.6, lean=.05, blink=lt - .9)
        cam((lerp(-.85, .25, u), lerp(-.35, -.05, u), lerp(1.75, 1.50, u)), (0, 1.35, lerp(1.10, 1.02, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def slab(E):
    """The fossil: a long fish, head to the left, ribs, fins, and tiny glass balls in its gills."""
    K.prim("cube", "sl", K.pbr("g_slb", (.20, .155, .095), .9, bump=1., bscale=7, col2=(.28, .22, .14), cscale=3), E, scale=(.52, .30, .035), size=2, bevel=.02)
    m = mat("g_bon", (.72, .42, .12), .35, coat=.6)
    sp = lambda x: .03 * math.sin(3.2 * x + .5)
    K.tube("sl", [(x, sp(x), .040) for x in np.linspace(-.26, .36, 24)], .010, m, E, [1.4, 1, .5])
    for i in range(24):
        x = -.24 + .024 * i
        h = .105 * math.sin(PI * (i + 3) / 29) ** .7
        for s in (-1, 1):
            K.tube("sl", [(x, sp(x), .040), (x + .02, sp(x) + s * h * .6, .044), (x + .045, sp(x) + s * h, .038)], .0035, m, E, [1.3, 1, .4])
    a = np.linspace(0, 2 * PI, 40)
    K.tube("sl", [(-.34 + .095 * math.cos(b), .0 + .075 * math.sin(b), .040) for b in a], .008, m, E)
    K.tube("sl", [(-.43, -.01, .040), (-.36, -.02, .042), (-.31, -.045, .040)], .006, m, E)
    K.prim("torus", "sl", m, E, loc=(-.365, .022, .042), major_radius=.020, minor_radius=.005, major_segments=30)
    for i in range(9):
        b = lerp(-.75, .75, i / 8)
        K.tube("sl", [(.36, sp(.36), .040), (.36 + .11 * math.cos(b), sp(.36) + .13 * math.sin(b), .038)], .0035, m, E, [1.2, .5])
    q = random.Random(4)
    g_ = K.pbr("g_sph", (1, .46, .05), .1, emit=(1, .36, .02), es=.7, coat=1.)
    for i in range(26):
        K.prim("uv_sphere", "sl", g_, E, loc=(-.285 + q.uniform(-.02, .02), q.uniform(-.06, .06), .043), radius=q.uniform(.003, .006), segments=14, ring_count=10)


def s_river(S, T):
    """...a fish who saw the last day of the dinosaurs! Half under water: below the big fish with wide eyes; above on the bank the dark shape of a three-horned one; beyond, a second sun comes down."""
    P.air("dusk27", 1.0, (0, 4, 1))
    sea = P.Sea(.55, y=(1.15, 170))
    K.prim("cube", "wtr", K.pbr("g_uw", (.010, .13, .085), .9, emit=(.008, .11, .070), es=.5), None, loc=(0, 5.0, -1.96), scale=(9, .05, 2.45), size=2)
    import os
    d = np.load(os.path.join(os.path.dirname(os.path.abspath(K.__file__)), "assets", "trike.npz"))
    E = K.empty("trk", (2.6, 13, .5))
    E.rotation_euler.z, E.scale = -1.15, (1.35,) * 3
    f_ = d["f"]
    K.mesh("tr", d["v"], [tuple(x) for x in f_], K.pbr("g_tri", (.045, .035, .018), .8, bump=.5, bscale=12), E)
    K.prim("ico_sphere", "bnk", P.MUD(), None, loc=(2.8, 13.5, -.1), scale=(6, 2.2, .85), subdivisions=5)
    import aqua as AQ
    F, mv = AQ.fish(None, (.30, .24, .09), (.10, .085, .035), 3.4)
    m = K.pbr("g_met", (1, .62, .12), .4, emit=(1, .50, .05), es=2.2)
    M_ = K.prim("uv_sphere", "met", m, None, radius=1.1, segments=40, ring_count=26)
    n = 200
    q = np.random.default_rng(7).random((n, 4))
    TL = W.Dots(n, (1, .42, .04), 1.0, "mtl")
    BB = W.Dots(50, (.45, .85, .62), .4, "bub")
    lm = K.light("AREA", (-8, 40, 18), 3000, (1, .60, .20), 6., (0, 8, 1))
    K.light("AREA", (-1.4, -.8, 1.6), 38, (.62, 1, .78), 1., (0, 2, .2)).visible_glossy = False
    K.light("AREA", (1.6, .2, 2.4), 45, (1, .70, .30), 1., (0, 2, .2)).visible_glossy = False

    def anim(t, lt, u):
        sea.set(t, .4)
        mv(t, .6)
        F.location, F.rotation_euler = (lerp(.35, .10, u) + .03 * math.sin(2 * t), 1.95, lerp(-.10, .02, u)), (0, .22 + .05 * math.sin(1.5 * t), .30)
        p = Vector((lerp(-24, -11, u), 80, lerp(34, 15, u)))
        M_.location = p
        k = q[:, 0] ** 1.4
        TL.set(np.column_stack([p.x - 14 * k + 1.2 * (q[:, 1] - .5) * (1 + 2 * k), 80 + q[:, 2], p.z + 20 * k + 1.2 * (q[:, 3] - .5) * (1 + 2 * k)]), .75 * (1 - k) ** 1.2 + .03)
        b_ = (q[:50, 0] + .35 * t) % 1
        BB.set(np.column_stack([F.location.x - .55 + .10 * (q[:50, 1] - .5) + .03 * np.sin(9 * b_), 1.85 + .1 * q[:50, 2], -.05 + .60 * b_]), (.008 + .014 * q[:50, 3]) * (b_ < .95))
        cam((lerp(-.75, .25, u), lerp(-.75, -.55, u), lerp(.42, .62, u)), (.0, 2.4, lerp(.50, .66, u)), 19, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_ear(S, T):
    """Did she speak? Burghi puts the side of his head on the stone and listens, one eye on us; knocks; listens again."""
    P.kitchen(.75, win=None)
    P.table(0, .95, .63, .80, cloth=False)
    E = K.empty("slb", (.10, .92, .70))
    E.rotation_euler = (.50, 0, 0)
    slab(E)
    b = P.burghi()
    K.light("AREA", (.8, .1, 1.7), 26, (1, .72, .34), .4, (0, 1, .7))

    def anim(t, lt, u):
        kn = max(0, math.sin(18 * lt)) * (.45 < u < .65)
        bu(T, t, lt, b, -.12, 1.42, .1, z=.02, look=(.3, -.2 + .4 * (u > .65)), wide=.7, brow=.6, nod=.18, tilt=.62 + .03 * math.sin(3 * lt), arms=(1.5 + .3 * kn, 1.1), blink=lt - .8)
        cam((lerp(.85, -.25, u), lerp(-.35, -.10, u), lerp(1.45, 1.22, u)), (.05, 1.2, .98), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_rings(S, T):
    """She wrote down everything... in her bones. A cut through a bone, round, amber, ring in ring like a tree; light runs from ring to ring outwards, year by year; the last ring is only begun."""
    P.air("nite27", .8, (0, 1.5, 1))
    E = K.empty("rng", (0, 1.7, 1.0))
    q = np.random.default_rng(9)
    RG = []
    r = .07
    for i in range(9):
        m = K.pbr("g_rg%d" % i, (.62 - .03 * (i % 3), .34 - .02 * (i % 3), .09), .35, emit=(1, .44, .04), es=0., coat=.7, bump=.3, bscale=30)
        n, w_ = 160, .062 if i < 8 else .028
        a = np.linspace(0, 2 * PI, n)
        f = lambda rr: rr * (1 + .06 * np.sin(2 * a + .5) + .025 * np.sin(5 * a + 1))
        r0, r1 = f(r), f(r + w_)
        V_ = np.concatenate([np.column_stack([r0 * np.cos(a), 0 * a, r0 * np.sin(a)]), np.column_stack([(r0 + r1) / 2 * np.cos(a), 0 * a - .022, (r0 + r1) / 2 * np.sin(a)]), np.column_stack([r1 * np.cos(a), 0 * a, r1 * np.sin(a)])])
        K.mesh("rg", V_, [(j * n + k, j * n + k + 1, (j + 1) * n + k + 1, (j + 1) * n + k) for j in range(2) for k in range(n - 1)], m, E)
        RG.append(m)
        r += w_ + .006
    K.prim("cylinder", "rg", K.pbr("g_rgb", (.16, .075, .02), .8, bump=.6, bscale=20), E, loc=(0, .05, 0), rot=(PI / 2, 0, 0), radius=.72, depth=.08, vertices=100, bevel=.02)
    K.light("AREA", (-1.6, .2, 2.4), 60, (1, .84, .55), .8, (0, 1.7, 1))
    K.light("AREA", (1.8, .4, .6), 34, (.6, 1, .78), .9, (0, 1.7, 1))

    def anim(t, lt, u):
        for i, m in enumerate(RG):
            k = seg(u, .12 + .08 * i, .18 + .08 * i)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .10 * k + .9 * k * math.exp(-7 * max(0, u - .18 - .08 * i)) + (.8 * (.5 + .5 * math.sin(9 * lt)) if i == 8 and u > .82 else 0)
        E.rotation_euler = (0, .15 * lt * .3, .22 * math.sin(.8 * lt))
        cam((lerp(.55, -.15, u), lerp(.95, .10, ease(u)), lerp(.75, 1.05, u)), (0, 1.7, 1.0), 23, roll=lerp(-.15, .08, u))
        return {}
    return anim


def basin(k=1.):
    """The kitchen sink under the wall: ivory enamel, a brass swan neck tap. Water top at z = 1.02. Returns drop."""
    P.kitchen(.85 * k, win=None)
    m = mat("g_tub", (.84, .78, .60), .14, coat=1.)
    K.prim("cube", "ctr", O.WOOD(1), None, loc=(0, 1.75, .42), scale=(2.6, .50, .42), size=2)
    for i in range(6):
        K.prim("cube", "ctr", mat("g_dgr", (.030, .20, .13), .4, coat=.7), None, loc=(-2.1 + .84 * i, 1.235, .42), scale=(.37, .02, .34), size=2, bevel=.01)
        K.prim("uv_sphere", "ctr", O.GOLD(), None, loc=(-1.84 + .84 * i, 1.20, .62), radius=.022, segments=20, ring_count=14)
    for x, y, a, c in ((0, 1.27, .74, .045), (0, 2.18, .74, .045), (-.70, 1.72, .045, .46), (.70, 1.72, .045, .46)):
        K.prim("cube", "snk", m, None, loc=(x, y, .97), scale=(a, c, .13 if a > .1 else .128), size=2, bevel=.035)
    K.tube("snk", [(0, 2.36, 1.05), (0, 2.36, 1.62), (0, 2.28, 1.78), (0, 2.10, 1.82), (0, 1.93, 1.76), (0, 1.89, 1.62)], .032, O.BRASS(), None)
    for s in (-1, 1):
        K.tube("snk", [(s * .20, 2.36, 1.05), (s * .20, 2.36, 1.18)], .026, O.BRASS(), None)
        for a in range(4):
            K.prim("uv_sphere", "snk", O.IVOR() if s < 0 else P.RUST(), None, loc=(s * .20 + .055 * math.cos(a * PI / 2 + .4), 2.36 + .055 * math.sin(a * PI / 2 + .4), 1.20), radius=.024, segments=20, ring_count=14)
        K.tube("snk", [(s * .20, 2.36, 1.10), (0, 2.36, 1.10)], .022, O.BRASS(), None)
    n = 90
    X_, Y_ = np.meshgrid(np.linspace(-.67, .67, n), np.linspace(1.30, 2.15, n))
    o = K.mesh("swt", np.zeros((n * n, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("g_swt", (.02, .20, .14), .04, coat=1.), None)

    def f(t, hits=(), at=(0, 1.89)):
        r = np.hypot(X_ - at[0], Y_ - at[1])
        Z_ = 1.02 + .004 * np.sin(9 * X_ + 3 * t)
        for h in hits:
            q = t - h
            if q > 0:
                Z_ = Z_ + .022 * np.exp(-2.6 * q) * np.sin(38 * (r - .55 * q)) * np.exp(-((r - .55 * q) / .10) ** 2)
        A.put(o, np.stack([X_, Y_, Z_], -1).reshape(-1, 3))
    return f


def s_drip(S, T):
    """The tap in the kitchen drips: plip... plip... then something in the basin splashes: a tail fin; gone."""
    f = basin()
    import aqua as AQ
    F, mv = AQ.fish(None, (.30, .24, .09), (.10, .085, .035), 1.7)
    dr = [K.prim("uv_sphere", "drp", K.pbr("g_drp", (.50, .90, .74), .02, coat=1., alpha=.55, emit=(.06, .35, .24), es=.05), None, radius=.020, segments=24, ring_count=16) for _ in range(2)]
    q = np.random.default_rng(3).random((70, 4))
    SP = W.Dots(70, (.50, .85, .68), .2, "spl")
    H = (.16, .40)

    def anim(t, lt, u):
        L_ = max(lt / max(u, 1e-3), .1)
        a = t - lt
        f(t, [a + (h + .06) * L_ for h in H] + [a + .66 * L_, a + .72 * L_])
        for o, h in zip(dr, H):
            k = seg(u, h - .02, h + .06)
            o.location, o.scale = (0, 1.89, lerp(1.59, 1.02, k * k)), (1, 1, 1.35)
            o.hide_render = not 0 < k < 1
        k = seg(u, .62, .92)
        F.location, F.rotation_euler = (.12, 1.62, .90 + .13 * math.sin(PI * k)), (0, 1.15, .5)
        mv(t, 2.4)
        j = max(0, u - .66) * 3
        b = 2 * PI * q[:, 0]
        SP.set(np.column_stack([.12 + .55 * j * np.cos(b) * q[:, 1], 1.62 + .45 * j * np.sin(b) * q[:, 1], 1.03 + 1.3 * j * q[:, 2] - 1.9 * j * j]), .013 * q[:, 3] * (0 < j < .8))
        cam((lerp(-.75, .30, u), lerp(.30, .45, u), lerp(1.75, 1.52, u)), (0, 1.75, lerp(1.34, 1.14, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_lawyer(S, T):
    """Ziad... there is a fish in the sink. And she is asking for a lawyer! She leans on the rim with her fins, round brass glasses, a wet brief case beside her; Burghi, claws on the rim, looks from her to us."""
    f = basin()
    import aqua as AQ
    F, mv = AQ.fish(None, (.30, .24, .09), (.10, .085, .035), 2.5)
    for q in (-1, 1):
        K.prim("torus", "gls", O.GOLD(), F, loc=(-.112, q * .062, .026), rot=(PI / 2, 0, q * -.35), major_radius=.032, minor_radius=.0035, major_segments=40)
    K.tube("gls", [(-.140, -.052, .030), (-.166, 0, .038), (-.140, .052, .030)], .003, O.GOLD(), F)
    m_ = K.prim("uv_sphere", "mth", G.INK(), F, loc=(-.153, 0, -.028), scale=(.010, .020, .012), segments=24, ring_count=16)
    c = K.empty("cas", (.50, 1.24, 1.10))
    c.rotation_euler = (0, 0, .15)
    K.prim("cube", "cs", P.LEAT(), c, loc=(0, 0, .085), scale=(.135, .035, .085), size=2, bevel=.014)
    K.prim("cube", "cs", O.BRASS(), c, loc=(0, -.037, .095), scale=(.022, .005, .016), size=2, bevel=.003)
    K.tube("cs", [(-.045, 0, .165), (-.04, 0, .205), (.04, 0, .205), (.045, 0, .165)], .009, P.LEAT(), c)
    b = P.burghi()
    P.key(.35, (0, 1.4, 1.2))

    def anim(t, lt, u):
        f(t, [t - lt + i * .55 for i in range(int(lt / .55) + 1)], (.10, 1.72))
        k = ease(seg(u, .42, .58))
        a = T.amp(t, "B")
        F.location = (.16, 1.66, 1.16 + .02 * math.sin(3 * t))
        F.rotation_euler = (0, .42 + .06 * math.sin(4 * t), PI / 2 + lerp(.35, -.10, k))
        mv(t, .7)
        m_.scale = (1, 1, 1 + 2.4 * abs(math.sin(8 * lt)) * (u > .5))
        bu(T, t, lt, b, -.62, 1.05, lerp(.75, .20, seg(u, .30, .42)), z=.36 + .02 * math.sin(3 * lt), look=(lerp(.9, .2, seg(u, .3, .42)), -.1), wide=1, brow=-.9, tilt=-.08, arms=(1.2, 1.7), blink=lt - .7)
        cam((lerp(.95, -.10, u), lerp(-.30, .0, u), lerp(1.75, 1.48, u)), (lerp(-.10, -.12, u), 1.4, 1.28), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim
