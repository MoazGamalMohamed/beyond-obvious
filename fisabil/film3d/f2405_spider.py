"""FILM 24, scene 5: the first resident. A curtain of glass threads, a white spider without eyes, and fifty neighbours."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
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
SOURCES = [(3, 3, "Science World"), (5, 5, "BBC Wildlife"), (7, 7, "BBC Wildlife")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .50
    m3 = w(3) + (e(3) - w(3)) * .55
    m5 = w(5) + (e(5) - w(5)) * .36
    m7 = w(7) + (e(7) - w(7)) * .52
    m8 = w(8) + (e(8) - w(8)) * .50
    return [dict(t0=0, f=live(s_steps)), dict(t0=w(0) - .3, f=live(s_curtain)), dict(t0=m0, f=live(s_silk)), dict(t0=w(1) - .3, f=live(s_dont)), dict(t0=e(1) + .1, f=live(s_twang)), dict(t0=w(2) - .3, f=live(s_touch)),
            dict(t0=w(3) - .3, f=live(s_white)), dict(t0=m3, f=live(s_glasses)), dict(t0=w(4) - .3, f=live(s_haunted)), dict(t0=w(5) - .3, f=live(s_notalone)), dict(t0=m5, f=live(s_fifty)), dict(t0=w(6) - .3, f=live(s_rent)),
            dict(t0=w(7) - .3, f=live(s_domes)), dict(t0=m7, f=live(s_only)), dict(t0=w(8) - .3, f=live(s_owners)), dict(t0=m8, f=live(s_thief))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def onweb(s, c, a, l, y=-.06, turn=None):
    """The spider hangs on a web in the xz plane: at the angle a, l from the centre c, head outwards."""
    s.E.location = (c[0] + l * math.cos(a), c[1] + y, c[2] + l * math.sin(a))
    s.E.rotation_euler = (Matrix.Rotation(-(a if turn is None else turn) + PI / 2, 4, "Y") @ Matrix.Rotation(PI / 2, 4, "X") @ Matrix.Rotation(PI, 4, "Z")).to_euler()


def s_steps(S, T):
    """Tiny steps. A single thread runs through the picture, hung with drops like glass beads; pale, thin legs set themselves on it one after the other; at each step the beads jump and the thread rings."""
    U.hall((4.4, 4.6, 2.8), (0, 1.4), seed=61, kind=2, k=1.1, doors=((-1.2, 1.2, .9), (1.6, 1.0, .7)))
    m = K.pbr("u_web", (.82, .80, .60), .15, coat=1., emit=(.9, .84, .52), es=.12)
    TH = K.tube("thr", [(0, 0, 0)] * 9, .0032, m)
    n = 34
    D_ = [K.prim("uv_sphere", "drp", K.pbr("u_dew", (.80, .92, .66), .02, coat=1., alpha=.45), None, radius=.010 + .008 * ((i * 7) % 5) / 5, segments=22, ring_count=14) for i in range(n)]
    X.thin(*D_)
    SP = U.Spider(s=1.0)
    K.light("AREA", (-.7, -1.2, 1.9), 26, (1, .80, .50), .35, (0, 0, 1.2)).visible_glossy = False
    K.light("AREA", (.8, 1.0, 1.7), 46, (.55, 1, .70), .4, (0, 0, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        ph = 7.5 * lt
        x = lerp(-.95, .40, u)
        f = lambda q: 1.12 + .10 * q * q - .10 * math.exp(-((q - x) / .35) ** 2) + .010 * math.sin(38 * lt + 9 * q) * abs(math.sin(ph)) ** 6
        A.pts(TH, [(-1.6 + .4 * i, 0, f(-1.6 + .4 * i)) for i in range(9)])
        for i, o in enumerate(D_):
            q = -1.3 + 2.6 * i / (n - 1)
            o.location = (q, 0, f(q) - .008 + .035 * max(0, math.sin(ph + 6 * q)) ** 8 * math.exp(-((q - x) / .7) ** 2))
        SP.E.location = (x, 0, f(x) + .01)
        SP.E.rotation_euler = (0, 0, PI / 2)
        SP.set(t, walk=ph, feel=.9)
        cam((lerp(-.45, .45, ease(u)), lerp(-.78, -.92, u), lerp(1.10, 1.32, u)), (lerp(-.30, .25, ease(u)), 0, 1.18), 26, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_curtain(S, T):
    """A beautiful curtain! Burghi stands before a passage closed by an enormous web, with the hands of a salesman, and draws the edge aside."""
    h = U.hall((4.8, 4.6, 3.), (0, 1.2), seed=62, kind=2, k=1.15, doors=((.35, 1.25, 1.35),))
    b = U.burghi(lamp=True)
    EW, P = U.web((.42, 1.25, 1.45), 1.25, 15, 10, seed=6)
    U.key(.6, (0, .5, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .35, .75))
        EW.scale = (1 - .10 * k, 1, 1 + .02 * math.sin(3 * lt))
        EW.rotation_euler = (0, .02 * math.sin(4 * lt), -.35 * k)
        bu(T, t, lt, b, -.42, .55, .10 + .2 * k, z=h(-.4, .5), look=(lerp(-.1, .5, k), .1), wide=.8, brow=1, tilt=.07 * math.sin(3 * lt), arms=(1.4, lerp(2.4, 1.8, k)), blink=lt - 1.1)
        cam((lerp(-.75, .30, ease(u)), lerp(-2.0, -1.75, u), lerp(1.2, 1.3, u)), (lerp(-.05, .05, u), .8, lerp(1.15, 1.22, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_silk(S, T):
    """Real silk! Very near: his two rubber fingers rub a thread; drops run along it; out of focus of his attention, right behind it, something white opens and closes."""
    h = U.hall((4.4, 3.8, 2.8), (0, 1.2), seed=63, kind=2, k=1., doors=((1.0, 1.2, .9),))
    b = U.burghi(lamp=True)
    EW, P = U.web((.18, -.10, 1.22), .75, 13, 9, seed=7)
    SP = U.Spider(s=.62)
    U.key(.6, (0, .2, 1.2))

    def anim(t, lt, u):
        bu(T, t, lt, b, .02, .45, .0, z=h(0, .45), look=(.15, .1), wide=lerp(.5, .7, u), brow=.7, tilt=.06 * math.sin(3 * lt), arms=(1.3, 2.05 + .08 * math.sin(14 * lt)), blink=lt - .9)
        EW.location.z = 1.22 + .010 * math.sin(28 * lt)
        a = lerp(2.4, 2.0, u)
        onweb(SP, (.18, -.10, 1.22), a, lerp(.75, .30, ease(u)), -.05, turn=a + PI)
        SP.set(t, walk=9 * lt, feel=.8, chew=1)
        cam((lerp(-.30, .25, ease(u)), lerp(-1.25, -1.05, u), lerp(1.25, 1.18, u)), (.04, .2, 1.20), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_dont(S, T):
    """Burghi... do not touch the curtain. Ziad does not move his lips; only his eyes follow what is coming down on a thread behind the robot's hat."""
    h = U.hall((4.8, 4.4, 3.), (0, 1.2), seed=64, kind=2, k=1.05, doors=((-1.7, 1.2, .8),))
    z, b = U.ziad(mask=False), U.burghi(lamp=True)
    SP = U.Spider(s=.80)
    TH = U.Rope(.004)
    U.key(.6, (0, .3, 1.2))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.55, .55, h(-.5, .5)), (0, 0, .50)
        zi(T, t, z, (.12, -.42, 1.12, -.6, .2), None, 1, yaw=.40, pitch=lerp(-.22, -.02, u), brows=1., lids=-.3, blink=9)
        bu(T, t, lt, b, .42, .40, -.10, z=h(.4, .4), look=(-.1, .0), wide=.5, brow=.6, tilt=.05 * math.sin(2 * lt), arms=(1.4, 1.4), blink=lt - .8)
        p = Vector((.48, .72, lerp(2.55, 1.72, ease(u)) + .02 * math.sin(3 * lt)))
        SP.E.location, SP.E.rotation_euler = p, (PI / 2 + .35, 0, .35 * math.sin(1.4 * lt))
        SP.set(t, feel=1., crouch=-.2)
        TH.set((.48, .72, 3.2), p + Vector((0, 0, .15)))
        cam((lerp(.15, -.10, ease(u)), lerp(-1.95, -1.55, u), 1.42), (lerp(-.05, .05, u), .4, lerp(1.32, 1.42, u)), 22, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_twang(S, T):
    """Twang. All small feet stop at once: on a net as big as the hall six white spiders freeze in the middle of a step; one drop falls."""
    U.hall((4.8, 4.0, 3.2), (0, 1.6), seed=65, kind=2, k=.9, doors=((-1.4, 1.3, 1.), (1.5, 1.2, .9)))
    c = (0, .5, 1.45)
    EW, P = U.web(c, 1.7, 17, 12, seed=8, drops=160)
    Q_ = [(.4, 1.15, .62), (1.5, .80, .80), (2.6, 1.25, .55), (3.6, .85, .72), (4.7, 1.0, .60), (5.6, .95, .85)]
    SP = [U.Spider(s=s) for _, _, s in Q_]
    K.light("AREA", (-1.4, -2.0, 2.4), 60, (1, .80, .50), .6, (0, .5, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        fr = min(u, .36)
        lt_ = lt * (fr / max(u, 1e-3))
        for s, (a, l, k) in zip(SP, Q_):
            onweb(s, c, a, l - .5 * fr, -.05, turn=a + PI)
            s.set(t if u < .36 else t - lt + lt_, walk=11 * lt_, feel=.6)
        q = max(0, u - .36)
        EW.rotation_euler = (.035 * math.exp(-6 * q) * math.sin(70 * q) * (q > 0), 0, 0)
        cam((lerp(-1.0, .5, ease(u)), lerp(-1.2, -2.0, ease(u)), lerp(1.1, 1.5, u)), (0, .5, 1.42), 20, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_touch(S, T):
    """It is touching me! Two thin white legs come over the brim of the hat and feel his face, politely, like a barber."""
    h = U.hall((4.4, 3.8, 2.8), (0, 1.2), seed=66, kind=2, k=1.1, doors=((1.5, 1.2, .8),))
    b = U.burghi(lamp=True)
    HD = bpy.data.objects["b_head"]
    m = U.PALE()
    LG = []
    for i, x in enumerate((-.17, -.06, .07, .18)):
        o = K.tube("lg", [(0, 0, 0)] * 5, .0125, m, None, [1, .9, .8, .6, .25])
        LG.append((o, x))
    SP = U.Spider(s=.95)
    WB = K.tube("wbl", [(0, 0, 0)] * 6, .003, K.pbr("u_web", (.82, .80, .60), .15, coat=1., emit=(.9, .84, .52), es=.12))
    U.key(.66, (0, .2, 1.3))

    def anim(t, lt, u):
        bu(T, t, lt, b, .0, .40, .0, z=h(0, .4), look=(.5 * math.sin(9 * lt), .75), wide=1.2, brow=1, tilt=.03 * math.sin(26 * lt), arms=(2.7, 2.7), blink=9)
        bpy.context.view_layer.update()
        M4 = HD.matrix_world
        k = ease(seg(u, .0, .25))
        SP.E.location = M4 @ Vector((0, .03, .56))
        SP.E.rotation_euler = (.35, 0, 0)
        SP.set(t, feel=.2, wag=1.)
        for i, (o, x) in enumerate(LG):
            s = math.sin(5 * lt + 1.5 * i)
            A.pts(o, [tuple(M4 @ Vector(p)) for p in ((x * .4, -.05, .60), (x * .8, -.27, .68), (x, lerp(-.30, -.40, k), .56), (x * 1.05, -.40, lerp(.50, .38, k)), (x * 1.1 + .02 * s, -.335, lerp(.48, .20 + .06 * s, k)))])
        A.pts(WB, [tuple(M4 @ Vector((-.35 + .14 * i, -.33 - .03 * math.sin(i), .10 + .12 * math.sin(1.3 * i)))) for i in range(6)])
        cam((lerp(.35, -.20, ease(u)), lerp(-1.10, -.92, u), lerp(1.35, 1.48, u)), (0, .2, 1.42), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_white(S, T):
    """This is a spider. White. The portrait of the first resident: porcelain on a dark stone, light through the thin legs; she turns slowly like a lady before a mirror."""
    U.hall((4.4, 4.0, 2.8), (0, 1.4), seed=67, kind=2, k=.55, doors=((-1.3, 1.1, .8),), stones=4)
    K.prim("uv_sphere", "stn", U.HONEY(0), None, loc=(0, .10, .45), scale=(1.1, .8, .38), segments=70, ring_count=40)
    SP = U.Spider((0, .05, .80), 0, 1.35)
    K.light("AREA", (-.9, -1.0, 2.0), 34, (1, .84, .58), .4, (0, 0, 1.0)).visible_glossy = False
    K.light("AREA", (.9, 1.2, 1.7), 60, (.60, 1, .72), .4, (0, 0, 1.0)).visible_glossy = False

    def anim(t, lt, u):
        SP.E.rotation_euler.z = lerp(-.9, .55, ease(u))
        SP.E.location.z = .81 + .02 * math.sin(2 * lt)
        SP.set(t, walk=3.4 * lt, feel=.9, crouch=.1)
        cam((lerp(-.60, .35, ease(u)), lerp(-1.35, -.85, ease(u)), lerp(1.45, 1.18, u)), (0, 0, lerp(1.02, 1.06, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_glasses(S, T):
    """...and without eyes. At the optician's: a brown garden spider with eight eyes and four pairs of glasses, very proud; beside it the white one: the glasses slide off its smooth face, there is nothing to hang them on."""
    U.hall((4.4, 3.8, 2.8), (0, 1.3), seed=68, kind=2, k=.8, doors=((1.5, 1.1, .7),), stones=4)
    K.prim("uv_sphere", "stn", U.HONEY(1), None, loc=(0, .15, .38), scale=(1.5, .75, .38), segments=70, ring_count=40)
    S1, S2 = U.Spider((-.46, .0, .74), .15, 1.05), U.Spider((.46, .0, .74), -.15, 1.05)
    br, br2 = mat("u_gsp", (.13, .050, .014), .7, bump=.8, bscale=40, col2=(.30, .14, .035), cscale=9), K.pbr("u_gs2", (.52, .30, .08), .7)
    for o in S1.E.children_recursive:
        if o.type in ("MESH", "CURVE"):
            o.data = o.data.copy()
            i = 0 if o.data.materials and o.data.materials[0] == U.PALE() else 1
            o.data.materials.clear()
            o.data.materials.append(br if i == 0 else br2)

    def specs(par, loc, r):
        e = K.empty("spc", loc, par)
        for q in (-1, 1):
            K.prim("torus", "sp", U.BRASS(), e, loc=(q * r * 1.15, 0, 0), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=r * .13, major_segments=34)
            X.thin(K.prim("uv_sphere", "sp", K.pbr("u_len", (.85, .95, .75), .02, coat=1., alpha=.14), e, loc=(q * r * 1.15, 0, 0), scale=(r, r * .2, r), segments=22, ring_count=12))
        return e
    ey = K.pbr("u_eye", (.012, .008, .004), .04, coat=1.)
    for x, z_, r in ((.022, .012, .017), (.055, .016, .013), (.030, .050, .012), (.062, .050, .010)):
        for q in (-1, 1):
            K.prim("uv_sphere", "ey", ey, S1.B, loc=(q * x, -.108 + .35 * abs(x) - .5 * max(0, z_ - .02), z_), radius=r, segments=20, ring_count=14)
    specs(S1.B, (0, -.155, .014), .024)
    specs(S1.B, (0, -.125, .056), .018)
    G2 = specs(None, (0, 0, 0), .030)
    U.key(.8, (0, .0, 1.0))

    def anim(t, lt, u):
        S1.set(t, feel=.2, crouch=.1 * math.sin(3 * lt))
        S2.set(t, feel=.9, crouch=.1)
        bpy.context.view_layer.update()
        f = (u * 2.2) % 1
        a = S2.B.matrix_world @ Vector((0, -.155, .045))
        G2.location = a + Vector((.02 * math.sin(9 * f), -.02 - .05 * f, -.42 * max(0, f - .35) ** 1.6))
        G2.rotation_euler = (-1.1 * max(0, f - .3), .35 * math.sin(6 * f), -.25)
        cam((lerp(-.50, .42, ease(u)), lerp(-1.25, -1.10, u), lerp(1.16, 1.08, u)), (lerp(-.22, .26, ease(u)), 0, .92), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_haunted(S, T):
    """The house is haunted! Burghi runs in a circle with his lamp; round him the shadow of a spider wheels over the walls as big as a house."""
    h = U.hall((4.6, 4.2, 3.2), (0, 1.0), seed=69, kind=2, k=.10, doors=(), stones=6, amp=.10)
    z, b = U.ziad(), U.burghi(lamp=True)
    SP = U.Spider((0, .85, .10), 0, .60)
    LL = K.light("SPOT", (0, .25, .12), 900, (1, .74, .36), .015, (0, 3, 1.5), None, 105, .4)
    LL.visible_glossy = False
    U.key(.26, (0, .3, 1.2))

    def anim(t, lt, u):
        a = 3.4 * lt - .8
        x, y = .95 * math.sin(a), .85 - .55 * math.cos(a)
        SP.E.location = (.05 + .12 * math.sin(a), .95, .22)
        SP.E.rotation_euler.z = -a
        SP.set(t, walk=8 * lt, feel=1.)
        z.location, z.rotation_euler = (-.95, 1.65, h(-.95, 1.65)), (0, 0, .35)
        zi(T, t, z, None, (-.10, -.22, 1.52, .4, 1.4), 1, yaw=.5 * math.sin(a), pitch=.1, brows=.3, lids=.3, blink=lt - .7)
        bu(T, t, lt, b, x, y, a + PI / 2 if False else .9 * math.cos(a), z=h(x, y) + .04 * abs(math.sin(9 * lt)), look=(.4 * math.cos(a), .4), wide=1.2, brow=1, tilt=.14 * math.sin(a), arms=(2.6 + .2 * math.sin(20 * lt), 2.6 - .2 * math.sin(20 * lt)), blink=9)
        cam((lerp(-.6, .5, ease(u)), lerp(-2.5, -2.2, u), 1.35), (0, .8, 1.25), 19, roll=.06 * math.sin(a))
        return {}
    return anim


def s_notalone(S, T):
    """And she is not alone. Ziad's lamp wanders up a wall of round holes; in one after the other something moves back into the dark."""
    niches(S, T, 0)
    return S.anim_


CRE = None


def niches(S, T, show):
    """A wall like an old post office made by acid: forty round windows, in each a pale tenant."""
    K.world((.020, .017, .009), .9)
    n, m = 290, 130
    C_ = []
    q = random.Random(12)
    for r in range(5):
        for i in range(-1, 10):
            C_.append((-2.72 + .68 * i + .34 * (r % 2) + q.uniform(-.04, .04), .34 + .58 * r + q.uniform(-.03, .03), q.uniform(.215, .255)))
    v, col = [], []
    for j in range(m):
        z = lerp(-.3, 3.2, j / (m - 1))
        for i in range(n):
            x = lerp(-4.4, 4.4, i / (n - 1))
            f = K.fbm(x * .9, z * .9, 5, 4)
            y = 1.0 + .16 * f + .10 * x * x * .12
            sh = 1.
            for a, b, r in C_:
                if abs(x - a) < r * 1.4 and abs(z - b) < r * 1.4:
                    d = math.hypot(x - a, z - b) / r + .10 * K.fbm(x * 5, z * 5, 2, 3)
                    k = 1 - ease(seg(d, .82, 1.06))
                    y += .55 * k * math.sqrt(max(0, 1 - .55 * d * d))
                    sh = min(sh, 1 - .25 * k)
            v.append((x, y, z))
            t = .5 + .5 * math.sin(2.6 * z + 3 * f)
            col.append(U.mix(np.array((.30, .165, .05)), np.array((.62, .44, .18)), t) * sh)
    o = K.mesh("nic", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_nic", .55, 1.2, 9, .4), None)
    U.paint(o, np.clip(np.array(col), .004, 1))
    AN_ = []
    for i, (x, z, r) in enumerate(C_):
        k = (i * 5 + i // 9) % 8
        E = K.empty("ten", (x, 1.22, z - r * .72))
        y0 = 1.22
        if k in (0, 5):
            s = U.Spider((0, 0, 0), 0, .46, E)
            f = lambda t, i=i, s=s: s.set(t, feel=1., wag=.6)
        elif k in (1, 6):
            e_, st = U.snail(.42, E)
            f = lambda t, i=i, st=st: st(t)
        elif k == 2:
            wm = U.Worm(.026, None, E)
            f = lambda t, i=i, wm=wm: wm.set([(-.10 + .05 * math.sin(1.4 * j + 2.2 * t + i) * (j / 6), -.02, .055 * j) for j in range(7)])
        elif k == 3:
            s = U.Shrimp((-.04, 0, .02), -.8, .36, E)
            f = lambda t, i=i, s=s: s.set(t)
        elif k == 4:
            le = U.Leech(.045, 1., 22, E)
            f = lambda t, i=i, le=le: le.set([(.09 * math.sin(.9 * j + 1.9 * t + i) * (j / 5) - .02, -.04 - .04 * math.sin(.6 * j), .30 - .06 * j) for j in range(6)], .3)
        else:
            s = U.Nepa((0, 0, .06), 0, .30, E)
            f = lambda t, i=i, s=s: s.set(t, swim=2 * t, grab=.5 + .5 * math.sin(2 * t + i))
        AN_.append((E, f, i, x, z))
    LS = K.light("SPOT", (0, -2.4, 1.5), 520, (1, .82, .52), .08, (0, 1, 1.4), None, 34 if show == 0 else 100, .5)
    LS.visible_glossy = False
    if show:
        K.light("AREA", (2.4, -1.6, 2.6), 90, (.60, .95, .72), 1., (0, 1, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        for E, f, i, x, z in AN_:
            if show:
                a = seg(u, .04 + .012 * i, .16 + .012 * i)
                E.location.y = lerp(1.62, 1.18, ease(a) + .12 * math.sin(PI * a))
            else:
                p = LS.location + Vector((1.5 * math.sin(2 * u * PI - 1), 3.4, .6 * math.cos(2.3 * u * PI)))
                E.location.y = lerp(1.60, 1.16, ease(seg(math.hypot(x - p.x, z - p.z), .5, .95)))
            f(t + .7 * i)
        if show:
            cam((lerp(-.6, .4, ease(u)), lerp(-.7, -2.3, ease(u)), lerp(1.2, 1.55, u)), (lerp(-.4, 0, u), 1, lerp(1.35, 1.48, u)), 21, roll=lerp(.06, -.05, u))
        else:
            p = Vector((1.5 * math.sin(2 * u * PI - 1), 1., 1.5 + .6 * math.cos(2.3 * u * PI)))
            LS.rotation_euler = (p - LS.location).to_track_quat("-Z", "Y").to_euler()
            cam((lerp(-.5, .3, u), -1.35, 1.35), (.6 * p.x, 1, lerp(1.4, p.z, .6)), 21, roll=lerp(-.05, .05, u))
        return {}
    S.anim_ = anim
    return anim


def s_fifty(S, T):
    """Here live more than fifty kinds! All windows at once: spiders, snails, worms, leeches, shrimps, water scorpions lean out like neighbours at a street party."""
    niches(S, T, 1)
    return S.anim_


def s_rent(S, T):
    """Fifty tenants?! And nobody pays the rent? Burghi with a paper roll as long as a scarf, which rolls out over the floor; a snail eats its end."""
    h = U.hall((5., 4.6, 3.), (0, 1.2), seed=70, kind=2, k=1.15, doors=((-1.8, 1.2, .9),))
    b = U.burghi(lamp=True)
    n = 60
    PR = K.mesh("bil", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("u_pap", (.74, .64, .40), .85, bump=.2, bscale=20, sss=.15), None)
    ML = K.mesh("bil", [(0, 0, 0)] * (4 * 40), [tuple(4 * i + j for j in range(4)) for i in range(40)], U.INK(), None, smooth=False)
    ML.visible_shadow = False
    SE, ss = U.snail(.62)
    U.key(.66, (0, .3, 1.0))

    def path(q, c, zf):
        """The paper: from the hand down to the floor, then towards the lens in waves."""
        L1 = c.z - zf
        l = q * 2.3
        if l < L1:
            return Vector((c.x, c.y - .10 * math.sin(PI * l / L1 * .5), c.z - l))
        g = l - L1
        return Vector((c.x - .30 * g, c.y - .10 - .85 * g, zf + .012 + .035 * abs(math.sin(5 * g)) * math.exp(-1.2 * g)))

    def anim(t, lt, u):
        bu(T, t, lt, b, .30, .55, -.12, z=h(.3, .5), look=(-.3, lerp(-.6, .2, seg(u, .45, .6))), wide=1., brow=1, tilt=.06 * math.sin(5 * lt), arms=(1.9, 2.3 + .15 * math.sin(8 * lt)), blink=lt - 1.6)
        bpy.context.view_layer.update()
        c = claw(-1) + Vector((-.02, -.05, .02))
        zf = h(c.x, c.y - .4) + .01
        k = ease(seg(u, .0, .45))
        w_, P, M_ = .085, [], []
        for i in range(n):
            p = path(k * i / (n - 1), c, zf)
            P += [p + Vector((-w_, 0, 0)), p + Vector((w_, 0, 0))]
        PR.data.vertices.foreach_set("co", np.array(P, np.float32).ravel())
        PR.data.update()
        for i in range(40):
            q = (i + 1) / 41 * k
            p, p2 = path(q, c, zf), path(min(1, q + .006), c, zf)
            d = (p2 - p)
            nr = Vector((0, -d.z, d.y)).normalized()
            if nr.y > 0 or (abs(nr.y) < .3 and nr.z < 0):
                nr = -nr
            o = nr * .003
            a, b_ = -.065, lerp(-.02, .065, ((i * 7) % 5) / 4)
            M_ += [p + o + Vector((a, 0, 0)), p + o + Vector((b_, 0, 0)), p2 + o + Vector((b_, 0, 0)), p2 + o + Vector((a, 0, 0))]
        ML.data.vertices.foreach_set("co", np.array(M_, np.float32).ravel())
        ML.data.update()
        e = path(1., c, zf)
        SE.location, SE.rotation_euler = (e.x - .12, e.y - .10 + .0 * u, zf), (0, 0, PI - .6)
        ss(t, 1.)
        cam((lerp(-.95, -.15, ease(u)), lerp(-2.0, -1.85, u), lerp(.75, 1.15, u)), (lerp(-.10, .05, u), .1, lerp(.62, .90, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def dome(x, k):
    """A glass dome with a piece of the world: 0 dune, 1 ice, 2 wood, 3 sea, 4 cave."""
    E = K.empty("dom", (x, 0, 0))
    K.prim("cylinder", "dm", U.WALN(), E, loc=(0, 0, .04), radius=.40, depth=.08, vertices=70, bevel=.02)
    c = ((.70, .44, .13), (.62, .74, .66), (.10, .26, .06), (.03, .26, .24), (.44, .28, .10))[k]
    g = mat("u_dm%d" % k, c, .15 if k in (1, 3) else .85, bump=.6, bscale=12, col2=tuple(.65 * q for q in c), cscale=4, coat=1. if k in (1, 3) else 0)
    n = 44
    f = (lambda a, b: .055 * math.sin(9 * a + 3 * b) + .04) if k == 0 else (lambda a, b: .03 * abs(math.sin(11 * a) * math.cos(9 * b))) if k == 1 else (lambda a, b: .02 * math.sin(20 * a + 6 * b)) if k == 3 else (lambda a, b: .03 * K.fbm(a * 5, b * 5, k, 3))
    v = [(.36 * r / 14 * math.cos(2 * PI * i / n), .36 * r / 14 * math.sin(2 * PI * i / n), .10 + f(.36 * r / 14 * math.cos(2 * PI * i / n), .36 * r / 14 * math.sin(2 * PI * i / n))) for r in range(15) for i in range(n)]
    K.mesh("dm", v, [(r * n + i, r * n + (i + 1) % n, (r + 1) * n + (i + 1) % n, (r + 1) * n + i) for r in range(14) for i in range(n)], g, E)
    q = random.Random(k)
    if k == 0:
        K.tube("dm", [(-.14, .08, .10), (-.14, .08, .42)], .035, mat("u_cac", (.10, .26, .06), .7), E)
        K.tube("dm", [(-.14, .08, .24), (-.04, .08, .26), (-.03, .08, .36)], .026, mat("u_cac", (.10, .26, .06), .7), E)
    elif k == 1:
        for i in range(6):
            K.prim("cone", "dm", g, E, loc=(q.uniform(-.22, .22), q.uniform(-.02, .2), .16), rot=(q.uniform(-.2, .2), q.uniform(-.2, .2), 0), radius1=.07, radius2=.0, depth=q.uniform(.16, .36), vertices=6)
    elif k == 2:
        for i in range(8):
            a, r = q.uniform(0, 6.3), q.uniform(.14, .28)
            for j in range(3):
                K.prim("cone", "dm", mat("u_fir", (.06, .20, .06), .9, bump=.8, bscale=20), E, loc=(r * math.cos(a), r * math.sin(a), .20 + .075 * j), radius1=.075 - .018 * j, radius2=.0, depth=.12, vertices=18)
    elif k == 3:
        K.prim("uv_sphere", "dm", U.CREAM(), E, loc=(.06, .0, .15), scale=(.09, .045, .03), segments=24, ring_count=12)
        K.mesh("dm", [(.06, 0, .17), (.06, 0, .40), (.17, 0, .19)], [(0, 1, 2)], U.CREAM(), E, smooth=False)
    else:
        for i in range(7):
            a = q.uniform(.3, 2.8)
            V.lathe("dm", [(.05, 0), (.03, -.05), (.012, -.13), (0, -.17)], U.HONEY(0), K.empty("dms", (.22 * math.cos(a), .20 * math.sin(a), .50 - .3 * (.22 * math.cos(a)) ** 2 * 4), E), n=16)
    gl = K.prim("uv_sphere", "dm", K.pbr("u_dgl", (.85, .95, .75), .02, coat=1., alpha=.09), E, loc=(0, 0, .08), scale=(.385, .385, .55), segments=60, ring_count=36)
    X.thin(gl)
    return E


def s_domes(S, T):
    """And most of them do not live... Four worlds under glass: a dune, a piece of ice, a wood, a sea; Burghi's lamp shines into each of them; in the middle of each lies a small empty cushion."""
    return domes(S, T, 0)


def domes(S, T, last):
    U.hall((5.4, 3.8, 3.), (0, 1.8), seed=71, kind=2, k=.75, doors=((-1.9, 1.3, .8),), stones=4)
    tb = K.prim("cube", "tbl", mat("u_plk", (.26, .12, .04), .7, bump=.7, bscale=9, col2=(.16, .07, .02), cscale=3), None, loc=(0, .30, .62), scale=(3.2, .55, .05), size=2, bevel=.02)
    DM = [dome(-1.90 + .95 * i, i) for i in range(5)]
    for e in DM:
        e.location.y, e.location.z = .15, .67
    for i in range(5):
        K.prim("uv_sphere", "cus", X.VELV(), DM[i], loc=(0, -.12, .15), scale=(.13, .10, .035), segments=30, ring_count=16)
    SP = U.Spider((0, -.12, .175), 0, .30, DM[4])
    b = U.burghi(lamp=True)
    LS = K.light("SPOT", (0, -1.4, 2.0), 150, (1, .82, .50), .05, (0, .1, .9), None, 26, .5)
    K.light("AREA", (1.5, -2.2, 2.6), 110, (.70, .95, .75), .9, (0, .2, .9)).visible_glossy = False
    K.light("AREA", (-2.2, -2.0, 2.4), 110, (1, .80, .48), .8, (0, .2, .9)).visible_glossy = False

    def anim(t, lt, u):
        SP.set(t, feel=1., wag=1.)
        x = lerp(-2.0, .95, ease(u)) if not last else lerp(1.35, 1.88, ease(u))
        LS.location = (x - .3, -1.4, 2.0)
        LS.rotation_euler = (Vector((x, .1, .9)) - LS.location).to_track_quat("-Z", "Y").to_euler()
        bu(T, t, lt, b, x + (.40 if not last else -.62), .95, .0, z=.02, look=(-.35 if not last else .5, -.5), wide=.8, brow=.7 if not last else 1, tilt=.06 * math.sin(3 * lt), arms=(1.5, 1.7), blink=lt - 1.2)
        if last:
            cam((lerp(1.2, 1.95, ease(u)), lerp(-1.25, -.80, u), lerp(1.35, 1.12, u)), (lerp(1.55, 1.86, u), .1, lerp(1.02, .93, u)), 24, roll=lerp(.05, -.05, u))
        else:
            cam((x - .25, lerp(-1.65, -1.45, u), 1.30), (x + .05, .15, 1.02), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_only(S, T):
    """...anywhere else on Earth. Under the fifth glass a tiny cave; on its cushion the white spider waves both front legs."""
    return domes(S, T, 1)


def s_owners(S, T):
    """So they are the owners of the house. Burghi takes off his straw hat and bows deeply; the spider on her web nods like a landlady."""
    h = U.hall((4.8, 4.4, 3.), (0, 1.2), seed=72, kind=2, k=1.1, doors=((1.0, 1.35, 1.1),))
    b = U.burghi(lamp=True)
    HT = bpy.data.objects["bhat"]
    c = (.72, .75, 1.45)
    EW, P = U.web(c, .95, 13, 9, seed=9)
    SP = U.Spider(s=.95)
    U.key(.62, (0, .4, 1.2))
    HT.parent = None
    for o in list(bpy.data.objects):
        pass

    def anim(t, lt, u):
        k = ease(seg(u, .15, .45))
        d = ease(seg(u, .35, .60))
        onweb(SP, c, PI / 2, .02 + .03 * d, -.07, turn=PI / 2)
        SP.E.rotation_euler.rotate_axis("X", .25 * math.sin(6 * lt) * d)
        SP.set(t, feel=.8, crouch=.3 * d)
        bu(T, t, lt, b, -.48, .35, .62, z=h(-.5, .35), look=(.5, lerp(.4, -.3, d)), wide=.7, brow=.9, tilt=.12 * d, nod=.30 * d, arms=(1.4, lerp(1.4, 2.5, k) - .7 * d), blink=lt - 1.0)
        bpy.context.view_layer.update()
        a = bpy.data.objects["b_head"].matrix_world @ Vector((0, 0, .43))
        q = claw(1) + Vector((0, -.04, .06))
        HT.location = a.lerp(q, k)
        HT.rotation_euler = (.3 * k, -.5 * k, .6)
        cam((lerp(-.45, .30, ease(u)), lerp(-1.95, -1.65, u), 1.32), (lerp(-.02, .12, u), .4, 1.20), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_thief(S, T):
    """And I... am I the thief? The big ring of keys hangs from his claw and jingles; slowly he hides it behind his back; Ziad looks at him from the side."""
    h = U.hall((4.8, 4.4, 3.), (0, 1.2), seed=73, kind=2, k=1.1, doors=((-1.8, 1.25, .9),))
    z, b = U.ziad(), U.burghi(lamp=True)
    KR = K.empty("krg", (0, 0, 0))
    K.prim("torus", "kr", U.BRASS(), KR, loc=(0, 0, -.08), rot=(PI / 2, 0, 0), major_radius=.085, minor_radius=.009, major_segments=44)
    for i in range(5):
        e = K.empty("krk", (0, 0, -.16), KR)
        m = (U.BRASS, U.COPPER, U.IRON)[i % 3]()
        e.rotation_euler.y = -.5 + .25 * i
        K.prim("torus", "kr", m, e, loc=(0, 0, -.03), rot=(PI / 2, 0, 0), major_radius=.026, minor_radius=.007, major_segments=30)
        K.prim("cylinder", "kr", m, e, loc=(0, 0, -.115), radius=.007, depth=.12, vertices=14)
        K.prim("cube", "kr", m, e, loc=(.018, 0, -.155), scale=(.018, .005, .014), size=2)
    U.key(.64, (0, .3, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .55, .85))
        z.location, z.rotation_euler = (-.62, .70, h(-.6, .7)), (0, 0, .45)
        zi(T, t, z, None, None, 1, yaw=.45, pitch=.08, brows=.6, lids=.15, tilt=-.05, blink=lt - 1.2)
        bu(T, t, lt, b, .18, .35, lerp(-.10, .35, k), z=h(.2, .35), look=(lerp(.35, -.4, seg(u, .4, .6)), lerp(-.35, .15, seg(u, .3, .5))), wide=1.1, brow=1, tilt=-.07, arms=(1.35, lerp(2.2, 1.0, k)), blink=lt - .7)
        bpy.context.view_layer.update()
        KR.location = claw(1) + Vector((0, lerp(-.05, .20, k), .0))
        KR.rotation_euler = (0, .22 * math.sin(13 * lt) * (1 - .6 * k), .2)
        cam((lerp(.50, -.05, ease(u)), lerp(-1.70, -1.30, ease(u)), 1.32), (lerp(.05, .12, u), .3, 1.20), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim
