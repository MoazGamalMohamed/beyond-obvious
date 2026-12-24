"""FILM 24, scene 3: twenty metres down in a copper tub; every door closes behind them."""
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
SOURCES = [(1, 1, "BBC Wildlife"), (3, 3, "Science World"), (7, 7, "Science World")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .60
    m1 = w(1) + (e(1) - w(1)) * .48
    m7 = w(7) + (e(7) - w(7)) * .55
    return [dict(t0=0, f=live(s_lid)), dict(t0=w(0) - .3, f=live(s_lift)), dict(t0=m0, f=live(s_chimney)), dict(t0=w(1) - .3, f=live(s_layers)), dict(t0=m1, f=live(s_rain)), dict(t0=e(1) + .1, f=live(s_clang)),
            dict(t0=w(2) - .3, f=live(s_why)), dict(t0=w(3) - .3, f=live(s_noin)), dict(t0=w(4) - .3, f=live(s_noout)), dict(t0=w(5) - .3, f=live(s_said)), dict(t0=w(6) - .3, f=live(s_face)), dict(t0=w(7) - .3, f=live(s_hundred)),
            dict(t0=m7, f=live(s_line)), dict(t0=w(8) - .3, f=live(s_new)), dict(t0=e(8) + .3, f=live(s_dark)), dict(t0=e(8) + 1.7, f=live(s_drop))]


def two(T, t, lt, b, z, LF, k=0., zy=0., by=0., **kw):
    """The two of them in the tub: Ziad on the left of the picture, Burghi on the right."""
    p, q = LF.at(-.33, .08), LF.at(.34, .10)
    z.location, z.rotation_euler = p, (0, LF.E.rotation_euler.y, .32 + zy)
    zi(T, t, z, kw.pop("L", (.16, -.44, .86, .2, .6)), kw.pop("R", (-.16, -.46, .86, .2, .6)), 1, yaw=kw.pop("yaw", .25), pitch=kw.pop("pitch", 0), brows=kw.pop("zb", .6), tilt=kw.pop("zt", 0), blink=lt - 1.2)
    bu(T, t, lt, b, q.x, q.y, -.25 + by, z=q.z, **kw)


def s_lid(S, T):
    """A rope runs over a wheel. From far below: a round piece of evening sky; the tub comes down through it like the moon before the sun; the iron lid falls and the sky is gone."""
    LT = U.shaft(1.15, -9, .1, 2, 1.0, 3)
    sk = K.prim("cylinder", "sky", K.pbr("u_skd", (.60, .36, .12), 1., emit=(1, .60, .20), es=1.3), None, loc=(0, 0, 1.4), radius=2.2, depth=.02, vertices=60)
    TR = U.Trap(.0)
    LF = U.Lift()
    z, b = U.ziad(), U.burghi(lamp=True)
    SL = K.light("AREA", (0, 0, .9), 240, (1, .66, .32), 1.6, (0, 0, -8))

    def anim(t, lt, u):
        k = ease(seg(u, .55, .72))
        TR.set(1 - k + .06 * math.exp(-9 * max(0, u - .72)) * abs(math.sin(50 * u)) * (u > .72))
        sk.hide_render = k > .98
        SL.data.energy = 240 * (1 - k)
        LF.set(lerp(-.6, -4.0, ease(u)), .5 * lt, .03 * math.sin(2 * lt))
        two(T, t, lt, b, z, LF, look=(-.2, -.9), wide=1., brow=.8, arms=(1.6, 1.6), pitch=.4, blink=9)
        cam((.45 * math.sin(.5 * lt), -.35, -8.2), (0, 0, lerp(-1.4, -2.6, u)), 21, roll=lerp(-.5, .2, u))
        return {}
    return anim


def s_lift(S, T):
    """A splendid entrance! Burghi spreads his arms; there is no room: his hands scrape both walls; the tub turns."""
    U.shaft(1.05, -9, 3, 3, 1.6, 6, half=True)
    LF = U.Lift()
    z, b = U.ziad(), U.burghi(lamp=True)
    U.key(.40, (0, 0, -2.6))

    def anim(t, lt, u):
        LF.set(lerp(-3.4, -4.4, u), .06 * math.sin(1.3 * lt), .02 * math.sin(2.1 * lt))
        g = ease(seg(u, .10, .35))
        two(T, t, lt, b, z, LF, look=(lerp(-.2, .1, u), .5 * g), wide=1., brow=1, tilt=.08 * math.sin(3 * lt), arms=(1.5 + .9 * g, 1.5 + .9 * g), blink=lt - 1.4, yaw=.45)
        q = LF.E.location.z
        cam((lerp(-.5, .35, ease(u)), lerp(-2.6, -2.2, u), q + lerp(1.75, 1.45, u)), (0, 0, q + lerp(1.05, 1.18, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_chimney(S, T):
    """A little narrow... like a chimney. The earth cut open: on the field a real chimney pot with a stork on it, below it the long throat of clay, and in it the small tub, sinking."""
    n, m = 150, 130
    v, c = [], []
    for j in range(m):
        z = lerp(0, -9., j / (m - 1))
        for i in range(n):
            x = lerp(-6, 6, i / (n - 1))
            f = K.fbm(x * .6, z * .8, 7, 4)
            q = abs(x) + .05 * K.fbm(x, z * 2.5, 5, 3)
            k = ease(seg(q, .60, .74))
            v.append((x, .14 * f * k + (1 - k) * .9 * math.sqrt(max(0, 1 - (min(q, .74) / .76) ** 2)), z))
            c.append(U.strata(max(0, -z * 2.2 + 1.2 * f)) * (1 + .3 * f) * lerp(.55, 1, k))
    o = K.mesh("cut", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .8, 1.3, 7), None)
    U.paint(o, np.clip(np.array(c), .004, 1))
    K.world((.05, .05, .03), 1)
    H_.gradient((0, 40, -24), (130, 60), [(0, (.92, .56, .20)), (.46, (.92, .56, .20)), (.60, (.62, .60, .34)), (1, (.05, .30, .30))], 1.)
    K.mesh("cug", [(-7, 0, .01), (7, 0, .01), (30, 34, .2), (-30, 34, .2)], [(0, 1, 2, 3)], mat("u_gr", (.40, .26, .075), .95, bump=1.4, bscale=10, col2=(.25, .16, .05), cscale=1.4), None, smooth=False)
    q_ = random.Random(3)
    for i in range(240):
        x, y = q_.uniform(-6, 6), q_.uniform(.05, 3)
        if abs(x) > .7:
            K.prim("cone", "stb", K.pbr("u_st0", (.66, .43, .11), .8), None, loc=(x, y, .09), radius1=.014, radius2=.004, depth=.20, vertices=6)
    br = mat("u_brk", (.44, .15, .055), .85, bump=1., bscale=9, col2=(.30, .095, .035), cscale=6)
    for k in range(6):
        for i in range(14):
            a = 2 * PI * (i + .5 * (k % 2)) / 14
            K.prim("cube", "brk", br, None, loc=(.70 * math.cos(a), .35 + .70 * math.sin(a), .08 + .15 * k), rot=(0, 0, a + PI / 2), scale=(.145, .075, .066), size=2, bevel=.012)
    K.prim("torus", "brk", br, None, loc=(0, .35, .96), major_radius=.74, minor_radius=.075, major_segments=60)
    PF = [K.prim("uv_sphere", "puf", X.PUFF(.4, (.86, .84, .66)), None, segments=26, ring_count=16) for _ in range(9)]
    X.thin(*PF)
    LF = U.Lift(r=.74, lamp=False)
    LF.E.scale = (.62,) * 3
    z, b = U.ziad(), U.burghi(lamp=True)
    K.light("AREA", (-3.5, -7, 2.5), 900, (1, .74, .42), 2.2, (0, 0, -3)).visible_glossy = False
    K.light("AREA", (4, -5, -3), 200, (.45, 1, .70), 2., (0, 0, -4)).visible_glossy = False
    LP = K.light("POINT", (0, -.4, 0), 22, (1, .74, .38), .1)

    def anim(t, lt, u):
        q = lerp(-1.9, -3.6, u)
        LF.set(q, .4 * lt, .03 * math.sin(2 * lt), top=q * -1 + .9)
        LF.E.location.y = .18
        bpy.context.view_layer.update()
        LP.location = (0, -.55, q + 1.2)
        for o_, x in ((z, -.33), (b, .34)):
            o_.scale = (o_.scale[0] / abs(o_.scale[0]) * .62,) * 3 if False else o_.scale
        two(T, t, lt, b, z, LF, look=(0, .4), wide=.8, brow=.6, arms=(1.4, 1.4), blink=9)
        for i, p in enumerate(PF):
            f = (lt * .28 + i / 9) % 1
            p.location = (.25 * math.sin(3 * f + i) + .5 * f, .35, 1.0 + 1.7 * f)
            p.scale = (.10 + .26 * f,) * 3
        cam((lerp(-1.7, .8, ease(u)), lerp(-6.4, -5.4, u), lerp(.2, -1.7, ease(u))), (0, 0, lerp(-.5, -2.1, ease(u))), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_layers(S, T):
    """Twenty metres, clay and rock. They sink past the layers as past floors in a department store; an old root, a buried jug, a snail stone; Burghi greets each of them."""
    U.shaft(1.25, -16, 4, 4, 1.7, 9, half=True)
    LF = U.Lift()
    z, b = U.ziad(), U.burghi(lamp=True)
    for i, (a, zz) in enumerate(((.5, -2.2), (2.5, -3.2), (1.3, -5.0), (.4, -6.3), (2.7, -7.2), (1.8, -8.6))):
        x, y = 1.22 * math.cos(a), 1.22 * math.sin(a)
        if i % 3 == 0:
            for j in range(4):
                K.tube("rot", [(x * 1.1, y * 1.1, zz + .1 * j), (x * .92 + .05 * j, y * .9, zz - .15), (x * .80, y * .84, zz - .5 - .1 * j)], .022, mat("u_rot", (.26, .13, .045), .9, bump=1., bscale=20), None, [1, .7, .2])
        elif i % 3 == 1:
            e = K.empty("jug", (x * .93, y * .93, zz))
            e.rotation_euler = (.5, .6, 0)
            V.lathe("jg", [(0, -.24), (.09, -.23), (.17, -.08), (.16, .06), (.07, .16), (.075, .23), (.055, .23), (.05, .15)], mat("u_jug", (.52, .22, .08), .7, bump=.4, bscale=12), e, n=50)
        else:
            e = K.empty("amm", (x * .95, y * .95, zz))
            e.rotation_euler = (PI / 2, 0, a - PI / 2)
            K.tube("am", [(.030 * 1.16 ** j * math.cos(.7 * j) , .030 * 1.16 ** j * math.sin(.7 * j), 0) for j in range(15)], .062, mat("u_amm", (.62, .47, .22), .5, bump=.8, bscale=18), e, [.15 + .06 * j for j in range(15)])
    KL = K.light("AREA", (-1.2, -2.6, 0), 70, (1, .76, .42), .9, (0, .6, 0))
    KL.visible_glossy = False

    def anim(t, lt, u):
        q = lerp(-1.2, -7.6, u)
        LF.set(q, .10 * math.sin(1.1 * lt), .025 * math.sin(2.1 * lt))
        KL.location.z = q + 2.2
        two(T, t, lt, b, z, LF, look=(.6 * math.sin(1.8 * lt), .3 * math.cos(1.8 * lt)), wide=.7, brow=.6, tilt=.05, arms=(1.4, 1.6 + .5 * abs(math.sin(2 * lt))), blink=lt - 2., R=(-.24, -.36, 1.12 + .03 * math.sin(3 * lt), -.4, .3), yaw=.30 + .2 * math.sin(lt))
        cam((lerp(.75, -.55, ease(u)), -2.75, q + lerp(2.1, 1.0, u)), (0, .1, q + lerp(1.05, 1.15, u)), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_rain(S, T):
    """That is why no rain reaches it. The cut earth in a downpour: every drop has a small face and a small umbrella hat; they drum on the clay, slide aside and run off; below, dry as a drum, the dark room."""
    n, m = 150, 100
    v, c = [], []
    top = lambda x: -.9 - .10 * x + .10 * math.sin(1.6 * x)
    for j in range(m):
        z = lerp(0, -5.6, j / (m - 1))
        for i in range(n):
            x = lerp(-5, 5, i / (n - 1))
            f = K.fbm(x * .8, z * .9, 12, 4)
            d = math.hypot(x / 2.1, (z + 3.9) / .8) + .15 * f
            k = ease(seg(d, .8, 1.05))
            cl = seg(top(x) - z, 0, .06)
            v.append((x, .10 * f - .07 * cl + 1.8 * (1 - k), z))
            c.append(U.mix(np.array((.36, .22, .08)), U.mix(np.array((.40, .15, .055)), np.array((.56, .43, .20)), seg(top(x) - z, .7, .8)), cl) * (1 + .3 * f) * lerp(.45, 1, k))
    o = K.mesh("cut", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .7, 1.0, 7), None)
    U.paint(o, np.clip(np.array(c), .004, 1))
    K.world((.045, .055, .045), 1)
    H_.gradient((0, 40, -24), (130, 60), [(0, (.34, .40, .28)), (.46, (.40, .46, .30)), (.62, (.10, .28, .25)), (1, (.02, .10, .11))], .9)
    K.mesh("cug", [(-7, 0, .01), (7, 0, .01), (30, 34, .2), (-30, 34, .2)], [(0, 1, 2, 3)], mat("u_gr", (.40, .26, .075), .95, bump=1.4, bscale=10, col2=(.25, .16, .05), cscale=1.4), None, smooth=False)
    K.light("AREA", (-3, -6, 2.5), 620, (1, .82, .52), 2., (0, 0, -2)).visible_glossy = False
    K.light("AREA", (4, -4, -1), 160, (.40, 1, .75), 1.6, (0, 0, -2)).visible_glossy = False
    wm = K.pbr("u_drw", (.06, .42, .36), .06, coat=1., sss=.2)
    DR = []
    for i in range(13):
        e = K.empty("drw", (0, 0, 0))
        V.lathe("dw", [(0, -.115), (.07, -.09), (.105, -.02), (.085, .06), (.035, .14), (0, .21)], wm, e, n=36)
        for q in (-1, 1):
            K.prim("uv_sphere", "dw", U.CREAM(), e, loc=(q * .038, -.088, .01), radius=.026, segments=18, ring_count=12)
            K.prim("uv_sphere", "dw", U.INK(), e, loc=(q * .036, -.111, .008), radius=.012, segments=14, ring_count=8)
        K.prim("uv_sphere", "dw", U.INK(), e, loc=(0, -.100, -.045), scale=(.014, .006, .010), segments=14, ring_count=8)
        DR.append(e)
    n2 = 220
    RN = W.Dots(n2, (.50, .78, .62), .3, "u_rai")
    r_ = np.random.default_rng(5).random((n2, 4))

    def anim(t, lt, u):
        s = (lt * 1.6 + r_[:, 0]) % 1
        RN.set(np.column_stack([-5 + 10 * r_[:, 1], -.3 + 3 * r_[:, 2], 4 * (1 - s)]), .012 + .012 * r_[:, 3])
        for i, e in enumerate(DR):
            x0 = -2.6 + 5.2 * ((i * 7) % 13) / 12
            f = (lt * .42 + i / 13 + .3) % 1.
            if f < .3:
                z_, x, sq = lerp(1.6, top(x0) + .13, (f / .3) ** 1.6), x0, 1.12
            else:
                g = (f - .3) / .7
                x = x0 + 1.9 * g ** 1.4
                z_, sq = top(x) + .12 + .16 * abs(math.sin(9 * g)) * (1 - g), lerp(.72, 1, abs(math.sin(9 * g)))
            e.location, e.rotation_euler = (x, -.20, z_), (0, .25 * math.sin(5 * lt + i), 0)
            e.scale = (1.25 / math.sqrt(sq), 1.25 / math.sqrt(sq), 1.25 * sq)
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.1, -3.9, u), lerp(-.3, -1.5, ease(u))), (lerp(-.4, .2, u), 0, lerp(-.65, -1.9, ease(u))), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_clang(S, T):
    """Clang: the second trapdoor shuts above their heads; Burghi's straw hat jumps."""
    U.shaft(1.15, -7, 3, 6, 1.3, 4)
    TR, T2 = U.Trap(.2), U.Trap(2.2)
    T2.set(0)
    LF = U.Lift()
    z, b = U.ziad(), U.burghi(lamp=True)
    HT = bpy.data.objects["bhat"]
    h0 = HT.location.z
    SL = K.light("AREA", (0, 0, 1.9), 90, (1, .70, .36), 1.2, (0, 0, -8))

    def anim(t, lt, u):
        k = seg(u, .10, .34) ** 2
        TR.set(1 - k)
        SL.data.energy = 90 * (1 - k)
        q = max(0, lt - .34 * S.dur) if hasattr(S, "dur") else max(0, u - .34) * 1.6
        HT.location.z = h0 + max(0, 1.6 * q - 3.2 * q * q)
        LF.set(lerp(-3.0, -3.5, u) + .05 * math.exp(-6 * q) * math.sin(30 * q), .2, .04 * math.sin(3 * lt))
        two(T, t, lt, b, z, LF, look=(0, .9), wide=1.2, brow=1, arms=(2.2, 2.2), pitch=-.35, zb=1., blink=9)
        cam((lerp(-.30, .22, u), -.66, LF.E.location.z + .95), (0, .05, lerp(-.75, -.35, u)), 17, roll=lerp(-.25, .05, u))
        return {}
    return anim


def s_why(S, T):
    """And why do we close every door behind us? Burghi with his ring of keys, one key for each door; he counts them on his fingers and looks up."""
    U.shaft(1.15, -9, 3, 7, 1.6, 6, half=True)
    TR = U.Trap(-1.5)
    TR.set(0)
    LF = U.Lift()
    z, b = U.ziad(), U.burghi(lamp=True)
    KR = K.empty("krg", (0, 0, 0))
    K.prim("torus", "kr", U.BRASS(), KR, rot=(PI / 2, 0, 0), major_radius=.075, minor_radius=.008, major_segments=44)
    KS_ = []
    for i in range(4):
        e = K.empty("krk", (0, 0, 0), KR)
        K.prim("torus", "kr", (U.BRASS, U.COPPER, U.IRON)[i % 3](), e, loc=(0, 0, -.115), rot=(PI / 2, 0, 0), major_radius=.028, minor_radius=.008, major_segments=30)
        K.prim("cylinder", "kr", (U.BRASS, U.COPPER, U.IRON)[i % 3](), e, loc=(0, 0, -.205), radius=.008, depth=.13, vertices=14)
        K.prim("cube", "kr", (U.BRASS, U.COPPER, U.IRON)[i % 3](), e, loc=(.020, 0, -.25), scale=(.020, .005, .016), size=2)
        KS_.append(e)
    U.key(.42, (0, 0, -2.6))

    def anim(t, lt, u):
        LF.set(lerp(-4.0, -4.6, u), -.06, .02 * math.sin(2 * lt))
        two(T, t, lt, b, z, LF, look=(-.1, lerp(.8, -.1, ease(seg(u, .35, .55)))), wide=.8, brow=1, tilt=.09 * math.sin(2 * lt), arms=(1.35, 2.35), blink=lt - 1.2, yaw=.55)
        bpy.context.view_layer.update()
        KR.location = claw(1) + Vector((.0, -.05, .02))
        KR.rotation_euler = (0, .20 * math.sin(4 * lt), .3 * math.sin(2 * lt))
        for i, e in enumerate(KS_):
            e.rotation_euler = (0, -.55 + .36 * i + .14 * math.sin(6 * lt + i), 0)
        q = LF.E.location.z
        cam((lerp(.55, .05, ease(u)), lerp(-2.0, -1.55, u), q + lerp(1.2, 1.35, u)), (lerp(.15, .22, u), 0, q + lerp(1.25, 1.20, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def s_noin(S, T):
    """So that nothing comes in with us. On top of the closed iron door: three beetles with travelling bags have come for the holidays; one knocks, one reads the timetable, one sits down on its bag."""
    LT = U.shaft(1.15, -1, 4, 8, 1.4, 2)
    TR = U.Trap(.0)
    BG = [U.Bug((-.38, .12, .055), .4, 1.35), U.Bug((.10, -.12, .055), -.2, 1.55, col=(.46, .15, .03)), U.Bug((.52, .22, .055), -.7, 1.25, col=(.50, .34, .05))]
    K.light("AREA", (-.5, -.6, 2.6), 46, (1, .72, .38), .5, (0, 0, 0)).visible_glossy = False
    sd = [K.prim("uv_sphere", "sed", U.CREAM(), None, loc=(-.7 + .23 * i, .5 - .1 * (i % 3), .07), scale=(.035, .02, .02), rot=(0, 0, i), segments=20, ring_count=12) for i in range(7)]

    def anim(t, lt, u):
        TR.set(0)
        for i, g in enumerate(BG):
            a = seg(u, 0, .28 + .08 * i)
            y = (.12, -.12, .22)[i] + lerp(.6, 0, a)
            g.E.location.y = y
            g.E.location.z = .055 + (.07 * abs(math.sin(9 * lt)) if i == 1 and u > .45 else 0)
            g.set(t, 14 * lt if a < 1 else None)
            g.E.rotation_euler.z = (.4, -.2, -.7)[i] + .15 * math.sin(3 * lt + 2 * i)
        cam((lerp(-.75, .50, ease(u)), lerp(-.98, -.85, u), lerp(.95, .42, ease(u))), (lerp(-.05, .12, u), .1, .16), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_noout(S, T):
    """And so that nothing gets out?! The same iron door from below: it is open one hand wide; long pale legs feel through the gap, one, three, five; they stop; they draw back, very politely."""
    U.shaft(1.15, -5, 1.2, 9, 1.0, 3)
    TR = U.Trap(.0)
    pm = U.PALE()
    LG = []
    for i in range(7):
        e = K.empty("leg", (-.72 + .24 * i, .0, .16))
        K.tube("lg", [(0, 0, .55), (.03, -.03, .20), (.0, -.10, -.10), (.02 * (i - 3), -.18, -.42), (.04 * (i - 3), -.10, -.70)], .030, pm, e, [1, .95, .8, .5, .15])
        for z_ in (.20, -.10, -.42):
            K.prim("uv_sphere", "lg", U.PALE2(), e, loc=(.015 if z_ > 0 else (.0 if z_ > -.2 else .02 * (i - 3)), -.03 if z_ > 0 else (-.10 if z_ > -.2 else -.18), z_), radius=.030, segments=18, ring_count=12)
        LG.append(e)
    UL = K.light("AREA", (0, 0, 1.0), 70, (.75, 1, .36), 1., (0, 0, -3))
    K.light("AREA", (-.6, -.6, -2.2), 24, (1, .74, .42), .5, (0, 0, 0)).visible_glossy = False
    b = U.burghi(lamp=False)

    def anim(t, lt, u):
        g = ease(seg(u, .0, .15)) * (1 - ease(seg(u, .88, .97)))
        TR.set(.16 * g)
        for i, e in enumerate(LG):
            k = ease(seg(u, .08 + .05 * i, .24 + .05 * i)) * (1 - ease(seg(u, .78 + .01 * i, .90)))
            e.location.z = lerp(.95, .14, k)
            e.rotation_euler = (.18 * math.sin(4 * lt + 1.3 * i) * k, .14 * math.sin(5 * lt + 2 * i) * k, 0)
        bu(T, t, lt, b, .42, -.05, -.15, z=-2.75, look=(-.15, .95), wide=1.2, brow=1, tilt=-.08, arms=(2.3, 2.3), blink=9)
        cam((lerp(-.52, -.28, ease(u)), -.88, lerp(-1.75, -1.95, u)), (.06, .0, lerp(-.50, -.42, u)), 19, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_said(S, T):
    """I did not say that. Ziad looks at the wall, at the rope, at anything but Burghi."""
    U.shaft(1.15, -9, 3, 10, 1.7, 6, half=True)
    LF = U.Lift()
    z, b = U.ziad(), U.burghi(lamp=True)
    U.key(.42, (0, 0, -2.6))

    def anim(t, lt, u):
        LF.set(lerp(-3.6, -4.1, u), .10, .02 * math.sin(2 * lt))
        two(T, t, lt, b, z, LF, look=(-.8, .1), wide=.6, brow=.8, arms=(1.3, 1.3), blink=lt - .3, yaw=lerp(-.35, -.60, ease(seg(u, .3, .6))), pitch=-.12, zb=.7, zt=-.08, by=-.45)
        q = LF.E.location.z
        cam((lerp(-.65, -.30, ease(u)), lerp(-1.45, -1.25, u), q + 1.60), (-.12, 0, q + 1.42), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_face(S, T):
    """Your face said it! Burghi pulls a hand mirror out and holds it before Ziad: in the brass frame two huge eyes."""
    U.shaft(1.15, -9, 3, 11, 1.7, 6, half=True)
    LF = U.Lift()
    z, b = U.ziad(), U.burghi(lamp=True)
    MR = K.empty("mir", (0, 0, 0))
    K.prim("torus", "mi", U.BRASS(), MR, rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.016, major_segments=60)
    K.prim("cylinder", "mi", K.pbr("u_mir", (.80, .80, .66), .04, 1.), MR, rot=(PI / 2, 0, 0), radius=.128, depth=.010, vertices=60)
    K.prim("cylinder", "mi", U.WALN(), MR, loc=(0, 0, -.21), radius=.018, depth=.16, vertices=20)
    U.key(.42, (0, 0, -2.6))

    def anim(t, lt, u):
        LF.set(lerp(-4.0, -4.4, u), .06, .03 * math.sin(2 * lt))
        k = ease(seg(u, .05, .35))
        two(T, t, lt, b, z, LF, look=(-.7, .1), wide=.9, brow=1, tilt=-.08, arms=(lerp(1.2, 2.5, k), 1.4), blink=lt - 1.5, yaw=lerp(-.2, .45, k), zb=1., zt=.06, by=-.35)
        bpy.context.view_layer.update()
        MR.location = LF.at(lerp(.25, .02, k), -.52, lerp(1.05, 1.34, k))
        MR.rotation_euler = (0, .08 * math.sin(4 * lt), -.75)
        q = LF.E.location.z
        cam((lerp(.35, -.10, ease(u)), lerp(-1.75, -1.40, u), q + 1.50), (0, 0, q + lerp(1.28, 1.34, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_hundred(S, T):
    """Fewer than a hundred people have been in here. A theatre with rows and rows of empty chairs: in the first two rows sit all the visitors of the house, very small and proud, with helmets."""
    K.world((.020, .017, .009), 1)
    q = random.Random(2)
    ch, sm = X.VELV(), [K.pbr("u_vs%d" % i, c, .7) for i, c in enumerate(((.55, .28, .05), (.06, .24, .12), (.50, .38, .16)))]
    sk = [K.pbr("u_vk%d" % i, c, .6, sss=.1) for i, c in enumerate(((.60, .36, .22), (.42, .24, .14), (.26, .14, .08)))]
    HD = []
    cb, hd, hl = [bpy.data.meshes.new("x") for _ in range(3)] if False else (None, None, None)

    def inst(src, loc, rot=0.):
        o = src.copy()
        o.location, o.rotation_euler, o.hide_render = loc, (0, 0, rot), False
        bpy.context.scene.collection.objects.link(o)
        return o
    s0 = K.prim("cube", "seat", ch, None, loc=(0, 0, -50), scale=(.17, .16, .05), size=2, bevel=.035)
    s1 = K.prim("cube", "seat", ch, None, loc=(0, 0, -50), scale=(.18, .045, .24), size=2, bevel=.04)
    P1 = [[K.prim("uv_sphere", "vis", m, None, loc=(0, 0, -50), scale=(.115, .10, .155), segments=26, ring_count=18) for m in sm], [K.prim("uv_sphere", "vis", m, None, loc=(0, 0, -50), radius=.090, segments=26, ring_count=18) for m in sk]]
    hm = K.prim("uv_sphere", "vis", K.pbr("u_vh", (.72, .48, .05), .35, coat=.8), None, loc=(0, 0, -50), scale=(.100, .100, .066), segments=26, ring_count=16)
    cnt = 0
    for r in range(13):
        for i in range(-11, 12):
            x, y = i * .44, .2 + r * .70
            y += .035 * abs(i) ** 1.6 * .3
            zz = .34 * r
            inst(s0, (x, y, zz + .30))
            inst(s1, (x, y + .18, zz + .52))
            if r < 4 and abs(i) < 12 and cnt < 90:
                cnt += 1
                k = q.randrange(3)
                HD.append((inst(P1[0][k], (x, y, zz + .50)), inst(P1[1][q.randrange(3)], (x, y - .01, zz + .72)), inst(hm, (x, y - .005, zz + .775)), q.uniform(0, 6)))
        K.prim("cube", "stp", U.WALN(), None, loc=(0, .5 + r * .70, .34 * r - .02), scale=(6, .36, .18), size=2)
    K.light("AREA", (-3, -4, 6), 900, (1, .74, .40), 1.6, (0, 1.6, .8)).visible_glossy = False
    K.light("AREA", (4, 1, 8), 520, (.60, .95, .72), 2., (0, 5, 2)).visible_glossy = False

    def anim(t, lt, u):
        for a, h, m, p in HD:
            d = .035 * max(0, math.sin(5 * t + p))
            for o, z0 in ((a, 0), (h, 1), (m, 1)):
                o.delta_location.z = d
            h.rotation_euler.z = .4 * math.sin(2 * t + p)
        k = ease(u)
        cam((lerp(-1.6, .4, k), lerp(-1.7, -4.4, k), lerp(1.2, 3.4, k)), (lerp(-.6, 0, k), lerp(1.2, 3.2, k), lerp(.7, 1.3, k)), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_line(S, T):
    """...have entered this place. On the field at dusk a short line of small people with lamps waits before the lid; the last one turns the sign to 'closed'... there is no more line."""
    h = U.field("harvest", .8, 41)
    LD = U.Lid((0, .6, h(0, .6)))
    LD.set(1.)
    MM = []
    for i in range(7):
        a = i * .5
        x, y = .75 + .62 * i, .9 + .42 * i + .15 * math.sin(2 * i)
        m = A.Man((x, y, h(x, y)), .0, ((.55, .30, .05), (.06, .22, .12), (.42, .16, .04))[i % 3], hat="cap", beard=((.16, .08, .03), None)[i % 2], skin=((.60, .36, .22), (.42, .24, .14), (.26, .14, .08))[i % 3], pants=(.10, .12, .08))
        V.lathe("wh", [(.255, .10), (.26, .115), (.205, .125), (.19, .20), (.12, .29), (0, .325)], K.pbr("u_whl%d" % (i % 2), ((.70, .46, .05), (.70, .62, .40))[i % 2], .35, coat=.8), m.H, n=50, sy=1.05)
        m.E.scale = (.85,) * 3
        CL, LL, fl = X.candlelamp((0, 0, 0), watt=14)
        MM.append((m, CL, x, y))
    L_ = K.light("POINT", (0, .6, h(0, .6) + .1), 50, (.55, 1, .42), .25)

    def anim(t, lt, u):
        for i, (m, CL, x, y) in enumerate(MM):
            d = max(0, u * 1.7 - .10 * i)
            q = min(d * 1.3, 1.) if i == 0 else 0
            xx, yy = x - .32 * min(1, u * 1.2) - .5 * q, y - .22 * min(1, u * 1.2) - .1 * q
            zz = h(xx, yy) - 1.3 * ease(seg(u, .40, .95)) * (i == 0)
            m.E.location = (xx, yy, zz)
            m.E.rotation_euler.z = -1.05
            m.walk(9 * t + i, .7)
            if i == 0:
                m.E.location.z = zz
            m.arm(1, (.26, -.30, .95))
            m.look(.3 * math.sin(2 * t + i), 0)
            CL.location = m.E.location + Matrix.Rotation(-1.05, 3, "Z") @ Vector((.23, -.29, .50))
        cam((lerp(-1.3, -.3, ease(u)), lerp(-2.0, -2.4, u), lerp(1.0, 1.5, u)), (lerp(.5, 1.2, u), 1.1, lerp(.65, .6, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_new(S, T):
    """So... a house almost new! He has tied a big ribbon round the last trapdoor and polishes the iron with his tie."""
    U.shaft(1.25, -7, 3, 12, 1.7, 5, half=True)
    TR = U.Trap(-3.2, 1.25)
    TR.set(0)
    b, z = U.burghi(lamp=True), U.ziad()
    rb = K.pbr("u_rib", (.62, .35, .04), .35, coat=.6, sss=.1)
    for a in (0, PI / 2):
        o = K.prim("cube", "rib", rb, None, loc=(0, 0, -3.125), rot=(0, 0, a + .3), scale=(1.18, .055, .006), size=2)
    BW = K.empty("bow", (.0, -.10, -3.10))
    for q in (-1, 1):
        K.tube("bw", [(0, 0, .02), (q * .16, -.02, .17), (q * .32, 0, .13), (q * .26, .02, .02), (0, 0, .02)], .050, rb, BW, [.5, 1, 1.2, 1, .5])
        K.tube("bw", [(0, 0, .02), (q * .10, -.14, .03), (q * .15, -.32, .03)], .034, rb, BW)
    K.prim("uv_sphere", "bw", rb, BW, loc=(0, 0, .05), radius=.055, segments=26, ring_count=16)
    U.key(.46, (0, 0, -2.4))

    def anim(t, lt, u):
        s = math.sin(9 * lt)
        BW.scale = (1 + .05 * s, 1, 1 + .05 * s)
        z.location, z.rotation_euler = (-.55, .45, -3.13), (0, 0, .5)
        zi(T, t, z, None, None, 1, yaw=.2, pitch=.15, tilt=.08, brows=.5, lids=.1, blink=lt - .9)
        bu(T, t, lt, b, .36, .30, -.15, z=-3.13, look=(-.2, -.35 + .5 * seg(u, .5, .7)), wide=.8, brow=1, tilt=.07 * s, nod=.06, arms=(1.4, 1.25 + .15 * s), blink=lt - 1.)
        cam((lerp(-.45, .40, ease(u)), lerp(-1.95, -1.65, u), lerp(-1.55, -2.05, ease(u))), (0, .1, lerp(-2.35, -2.30, u)), 21, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_dark(S, T):
    """The last trapdoor. The light above them gets thinner, a sickle, a hair, gone; two lamps are all that is left, on two faces."""
    U.shaft(1.15, -6, 2, 13, .45, 2)
    TR = U.Trap(.3)
    z, b = U.ziad(), U.burghi(lamp=True)
    LF = U.Lift(lamp=False)
    SL = K.light("AREA", (.0, -.1, 1.5), 160, (1, .70, .36), 1.1, (0, 0, -8))
    F1 = K.light("SPOT", (-.1, -.9, -.4), 26, (1, .80, .48), .06, (0, 0, -1.6), None, 80, .8)
    F1.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .05, .65))
        TR.set(1 - k)
        SL.data.energy = 160 * (1 - k)
        LF.set(-3.0, .0, .02 * math.sin(2 * lt))
        two(T, t, lt, b, z, LF, look=(0, .8), wide=1.1, brow=1, arms=(1.8, 1.8), pitch=-.3, zb=.9, blink=lt - 1.0)
        F1.data.energy = 9 + 20 * k
        cam((lerp(-.25, .20, u), -.90, lerp(-1.35, -1.55, u)), (0, 0, lerp(-1.35, -1.5, u)), 19, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_drop(S, T):
    """A drop, far down. The lens falls beside a single drop of water, past the lamps, into honey-coloured light; it hits a small green mirror; rings."""
    U.shaft(1.0, -20, 1, 14, 1.2, 7)
    DP = K.empty("dpp", (0, 0, 0))
    V.lathe("dw", [(0, -.115), (.07, -.09), (.105, -.02), (.085, .06), (.035, .14), (0, .21)], K.pbr("u_drq", (.10, .46, .30), .03, coat=1., emit=(.20, .55, .20), es=.15), DP, n=44)
    wt = K.prim("cylinder", "wtr", K.pbr("u_wtr", (.020, .150, .085), .03, coat=1., bump=.05, bscale=4), None, loc=(0, 0, -19.0), radius=1.4, depth=.02, vertices=90)
    RG = [K.prim("torus", "rng", K.pbr("u_rng", (.24, .50, .24), .05, coat=1.), None, loc=(0, 0, -18.985), major_radius=1, minor_radius=.02, major_segments=90) for _ in range(4)]
    K.light("AREA", (.5, -.4, -16.5), 60, (1, .76, .36), .5, (0, 0, -19)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, 0, .62)
        z = lerp(-1.0, -18.9, k ** 1.7)
        DP.location = (0, 0, z)
        DP.scale = (.8, .8, .8 + .5 * k)
        DP.hide_render = k >= 1
        for o in DP.children:
            o.hide_render = k >= 1
        for i, r in enumerate(RG):
            g = seg(u, .62 + .06 * i, 1.05 + .06 * i)
            r.scale = (max(.001, 1.0 * g), max(.001, 1.0 * g), max(.001, 1 - g))
            r.hide_render = g <= 0
        c = max(z + .9, -17.6)
        cam((.30 * math.cos(2.4 * u), -.62 + .1 * math.sin(3 * u), c), (0, 0, z - lerp(.5, .1, k)), 21, roll=.7 * u)
        return {}
    return anim
