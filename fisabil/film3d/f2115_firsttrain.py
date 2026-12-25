"""FILM 21, scene 15: the first train.

Lines: (a whistle far away) 0 B Ziad! The first train has arrived! And on time! | 1 Z and the rails are ready. Congratulations, my dear manager! | 2 B pay time. One oat flake... no, two! (blob, happy) | 3 Z you put two far-apart flakes for him? | 4 B yes. One in the office, and one in my kitchen | 5 Z Burghi! He will build a railway between them! (a creeping under the door; a small train whistle in the kitchen) |
6 B THAT is why a train is coming out of my oven! | 7 Z and you, which city would you give him to draw? | 8 B write to us! And follow us, before he eats the button! | 9 Z and in the next film... a worker digs in a mine and finds a sleeping dragon! | 10 B a dragon?! Do not wake it! | 11 Z it will not wake up. It has been asleep for a hundred and ten million years!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_far)), dict(t0=w(0) - .3, f=live(s_train)), dict(t0=w(1) - .3, f=live(s_ready)), dict(t0=w(2) - .3, f=live(s_pay)), dict(t0=e(2) + .1, f=live(s_happy)), dict(t0=w(3) - .3, f=live(s_two)), dict(t0=w(4) - .3, f=live(s_kitchen)), dict(t0=w(5) - .3, f=live(s_he)),
            dict(t0=e(5) + .15, f=live(s_creep)), dict(t0=w(6) - .3, f=live(s_oven)), dict(t0=w(7) - .3, f=live(s_you)), dict(t0=w(8) - .3, f=live(s_button)), dict(t0=w(9) - .3, f=live(s_mine)), dict(t0=w(10) - .3, f=live(s_wake)), dict(t0=w(11) - .3, f=live(s_sleep))]


def morning(k=.9):
    """Morning over rolling land: green hills, thin gold mist."""
    A.air("dawn21", k)
    n = 110
    v = []
    for i in range(n):
        for j in range(n):
            x, y = -40 + 80 * i / (n - 1), -6 + 72 * j / (n - 1)
            v.append((x, y, land(x, y)))
    K.mesh("ld", v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], mat("y_mld", (.060, .15, .045), .95, bump=.6, bscale=7, col2=(.12, .17, .040), cscale=1.6), None)


def land(x, y):
    d = seg(abs(x - way(y)), 1.6, 6.)
    return -.02 + d * (1.6 * K.fbm(x * .10, y * .10, 3, 3) + .9 * seg(y, 8, 40) + .4)


def way(y):
    """The bend of the line."""
    return 2.4 * math.sin(y * .10) * seg(y, 3, 20)


def track(y0=-6, y1=52):
    P = [(way(y), y, 0) for y in np.linspace(y0, y1, 24)]
    return Y.rails(P, g=.36, step=.55, m=Y.GOLD())


def place(TR, S_, u, L_=58.):
    """The train stands with its nose at u (0 = near end); every waggon follows the bend."""
    for i, U in enumerate(TR.C):
        k = u + i * 2.62 * TR.E.scale.x / L_
        p, d = S_(k), S_(k, 1)
        U.matrix_basis = Matrix.Translation(Vector((p[0], p[1], .10)) / TR.E.scale.x) @ Matrix.Rotation(math.atan2(-d[0], d[1]), 4, "Z")


def platform(x=1.35):
    Y.boxes("pf", [(x + 1.3, 4., .22, 1.55, 11, .24)], mat("y_pf", (.34, .22, .12), .85, bump=.5, bscale=10), None, 0, 1, .03)
    Y.boxes("pf", [(x - .16, 4., .475, .05, 11, .008)], Y.SAFF(), None, 0, 1, 0)
    for y in (.2, 4.6, 9.0):
        K.prim("cylinder", "pf", Y.GREEN(), None, loc=(x + 1.7, y + 1.4, 1.75), radius=.055, depth=2.6, vertices=24)
        K.prim("cone", "pf", Y.GREEN(), None, loc=(x + 1.7, y + 1.4, 3.0), radius1=.26, radius2=.05, depth=.16, vertices=60)
        K.prim("uv_sphere", "pf", Y.AMB(), None, loc=(x + 1.7, y + 1.4, 2.92), radius=.09, segments=26, ring_count=16)


def steam(n=5):
    m = K.pbr("y_stm2", (1, .90, .70), 1., alpha=.16, emit=(1, .82, .52), es=.12)
    return [K.prim("ico_sphere", "sm", m, None, subdivisions=4, radius=1) for _ in range(n)]


def s_far(S, T):
    """A whistle far away. Dawn; two golden rails wind out of the hills towards us; at their end a warm spark, then three lights, steam against the red sun."""
    morning()
    S_ = track()
    TR = Y.Train((0, 0, 0), 1., 3, None, 90)
    SM = steam(9)
    K.prim("uv_sphere", "sun", K.pbr("y_sun", (1, .62, .18), 1., emit=(1, .46, .08), es=2.4), None, loc=(7, 62, 9.5), radius=3.2, segments=60, ring_count=30)

    def anim(t, lt, u):
        k = lerp(.86, .52, u)
        TR.shake(t)
        place(TR, S_, k)
        p = S_(k)
        for i, o in enumerate(SM):
            f = (lt * .5 + i / 9) % 1
            o.location = (p[0] + .3 * math.sin(i * 2) * f, p[1] + 1 + 6 * f, 1.9 + 1.9 * f)
            o.scale = (.25 + .9 * f,) * 3
        cam((lerp(-1.6, -.5, ease(u)), lerp(-4.2, -3.0, u), lerp(.35, 1.5, ease(u))), (lerp(.6, .9, u), 14, lerp(1.0, 1.4, u)), lerp(24, 21, u), roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_train(S, T):
    """The first train has arrived! And on time! The rust-red train rolls in with bright lamps past the platform; Burghi rides on the platform beside it, swings his lantern, his cap flies on its elastic."""
    morning()
    S_ = track()
    platform()
    TR = Y.Train((0, 0, 0), 1., 3, None, 90)
    SM = steam(6)
    b = Y.burghi()
    LT = K.empty("lt", (0, 0, 0))
    K.prim("uv_sphere", "lt", Y.AMB(), LT, loc=(0, 0, -.16), scale=(.06, .06, .085), segments=26, ring_count=16)
    K.prim("cylinder", "lt", Y.GOLD(), LT, loc=(0, 0, -.06), radius=.07, depth=.03, vertices=40)
    K.tube("lt", [(-.06, 0, -.05), (0, 0, .02), (.06, 0, -.05)], .007, Y.GOLD(), LT)
    A.key(1.3, (1.6, 1.2, 1.4))

    def anim(t, lt, u):
        k = lerp(.40, .125, 1 - (1 - u) ** 2)
        TR.shake(t, 1 - u)
        place(TR, S_, k)
        p = S_(k)
        for i, o in enumerate(SM):
            f = (lt * .8 + i / 6) % 1
            o.location = (p[0] + (-1) ** i * (.5 + .7 * f), p[1] + .4 + .5 * i % 3, .3 + .5 * f)
            o.scale = (.10 + .34 * f * (1 - f) * 3,) * 3
        s = math.sin(lt * 6)
        bu(T, t, lt, b, 2.05, lerp(2.4, 1.0, ease(u)), lerp(.0, .15, u) + .08 * s, z=.47 + .05 * abs(s), look=(lerp(-.7, .0, seg(u, .4, .6)), .0), wide=1, brow=1, tilt=.10 * s, arms=(1.0, 2.2 + .2 * s), blink=lt - 1.5)
        bpy.context.view_layer.update()
        LT.location, LT.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation, (0, .5 * s, 0)
        cam((lerp(2.9, 1.1, ease(u)), lerp(-3.0, -2.6, u), lerp(1.2, 1.5, u)), (lerp(1.1, 1.45, u), 2.0, lerp(1.30, 1.38, u)), 22, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_ready(S, T):
    """And the rails are ready. Congratulations! Ziad bows with a bunch of flowers before Burghi on the platform; behind them the golden net of rails runs over the whole land to thirty six towns in the morning light."""
    A.air("dawn21", .8)
    D_ = Y.Tokyo((0, 9.5, -1.8), 8.)
    LP = Y.Lamps(D_, r=.004)
    Y.boxes("pf", [(0, .6, -.10, 3.2, 1.3, .10)], mat("y_pf", (.34, .22, .12), .85, bump=.5, bscale=10), None, 0, 1, .03)
    for x in (-2.2, 0, 2.2):
        K.prim("cylinder", "rl", Y.GOLD(), None, loc=(x, 1.75, .42), radius=.03, depth=.84, vertices=24)
    K.tube("rl", [(-3.1, 1.75, .84), (0, 1.75, .84), (3.1, 1.75, .84)], .03, Y.GOLD())
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    FL = K.empty("fl", (0, 0, 0))
    q = random.Random(3)
    for i in range(11):
        a, r = q.uniform(0, 6.28), q.uniform(.02, .13)
        c = (r * math.cos(a), r * math.sin(a), .22 + q.uniform(-.03, .05))
        K.tube("fl", [(0, 0, -.12), (c[0] * .4, c[1] * .4, .08), c], .006, Y.GREEN(), FL)
        m = (Y.SAFF, Y.RUST, A.CREAM)[i % 3]()
        for j in range(6):
            g = j * PI / 3
            K.prim("uv_sphere", "fl", m, FL, loc=(c[0] + .028 * math.cos(g), c[1] + .028 * math.sin(g), c[2] + .01), scale=(.022, .022, .012), segments=16, ring_count=10)
        K.prim("uv_sphere", "fl", Y.GOLD(), FL, loc=(c[0], c[1], c[2] + .018), radius=.015, segments=14, ring_count=10)
    A.key(1.3, (0, .6, 1.2))

    def anim(t, lt, u):
        D_.set(26., t)
        LP.on(26, t)
        k = ease(seg(u, .08, .35))
        bw = math.sin(PI * seg(u, .30, .62))
        z.location, z.rotation_euler = (lerp(-.85, -.50, k), .70, .012 * abs(math.sin(lt * 9)) * (1 - k)), (.16 * bw, 0, .65)
        g = math.sin(lt * 3)
        h = Vector((.10, -.46, lerp(1.02, 1.12, k)))
        zi(T, t, z, (h.x, h.y, h.z, -.2, 1.), (-.26, -.10, lerp(1.04, .98, bw), .2, .3), 1, yaw=.08, pitch=.05 + .25 * bw, brows=.9, blink=lt - 1.9)
        FL.location, FL.rotation_euler = z.matrix_basis @ (h + Vector((0, -.05, .06))), (.25, .1 * g, .3)
        bu(T, t, lt, b, .62, .70, -.40, z=.02 + .03 * abs(g), look=(-.5, -.1), wide=.6, brow=1, tilt=-.08 + .05 * g, arms=(1.35, 1.2), blink=lt - 1.2)
        cam((lerp(-1.3, .6, ease(u)), lerp(-3.0, -2.6, u), lerp(1.9, 1.6, u)), (.05, 1.1, lerp(1.05, 1.15, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_pay(S, T):
    """Pay time. One oat flake... no, two! Burghi at the counter with a green shade; before him stands the drop in its own small kepi; he pushes one flake over with a rake like in a casino, scratches his head, a second one."""
    Y.office(1.1, map_=False, window=True, clock=None, night=False, tgt=(0, .4, 1.1))
    b = Y.burghi()
    B = Y.Blob((.62, .28, .805), None, True, 5, 2)
    KP = Y.kepi()
    O1, O2 = Y.oat(None, (0, 0, .82), .085, 2), Y.oat(None, (0, 0, .82), .085, 3)
    RK = K.empty("rk", (0, 0, .83))
    K.prim("cylinder", "rk", Y.WALN(), RK, loc=(-.30, .10, .10), rot=(0, PI / 2 + .30, -.3), radius=.010, depth=.70, vertices=20)
    K.prim("cube", "rk", Y.WALN(), RK, scale=(.012, .085, .022), size=2, bevel=.005)

    def anim(t, lt, u):
        a, c = ease(seg(u, .20, .42)), ease(seg(u, .66, .84))
        x1, x2 = lerp(-.42, .30, a), lerp(-.42, .28, c)
        O1.location, O2.location = (x1, .20, .82), (x2, .36, .82)
        O2.hide_render = u < .60
        r = a if u < .52 else c
        RK.location = (lerp(-.42, .22, r) - .06, .20 if u < .54 else .36, .84)
        g = math.sin(lt * 7)
        bu(T, t, lt, b, -.50, .98, .30, z=.24, look=(.6, -.6), wide=lerp(-.1, .6, seg(u, .5, .6)), brow=lerp(-.3, .9, seg(u, .5, .6)), tilt=.07 * g * .5, arms=(1.0 + 1.1 * math.sin(PI * seg(u, .44, .62)), 1.2), blink=lt - 1.8)
        j = abs(g) * seg(u, .40, .46) * .05 + abs(g) * .05 * (u > .8)
        B.E.location.z = .805 + j
        B.set(t, .22, .34, (-.03, 0), ((-.27, -.08, .30 + .08 * abs(g)), (.24, -.08, .30 + .08 * abs(g))), .11, pw=3.)
        bpy.context.view_layer.update()
        KP.location, KP.scale = B.at() + Vector((0, .0, -.03)), (.48,) * 3
        cam((lerp(1.3, -.3, ease(u)), lerp(-1.4, -1.1, u), lerp(1.45, 1.55, u)), (.05, .6, lerp(1.10, 1.14, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_happy(S, T):
    """Blob, happy: close: he holds both flakes to his sides like two teddy bears; three round bubbles rise and pop."""
    Y.office(1.1, map_=False, window=True, clock=None, night=False, tgt=(0, .4, 1.1))
    B = Y.Blob((.0, .28, .805), None, True, 5, 2)
    KP = Y.kepi()
    O = [Y.oat(None, (0, 0, 0), .11, 2, (0, 0, 0)), Y.oat(None, (0, 0, 0), .11, 3, (0, 0, 0))]
    FZ = Y.Fizz(6, 3)

    def anim(t, lt, u):
        g = math.sin(lt * 5)
        B.set(t, .24, .38 + .02 * g, (.05 * g, 0), ((-.25, -.16, .24), (.25, -.16, .24)), .11, pw=3.)
        bpy.context.view_layer.update()
        KP.location, KP.scale, KP.rotation_euler = B.at() + Vector((0, 0, -.03)), (.50,) * 3, (0, .12 * g, 0)
        for o, s in zip(O, (-1, 1)):
            o.location = (s * .22 + .02 * g, .06, 1.02)
            o.rotation_euler = (1.1, s * .5, s * .4)
        FZ.set(t, t - lt + .15, (.02, .10, 1.24), .085)
        cam((lerp(-.6, .35, ease(u)), lerp(-1.0, -.8, u), lerp(1.15, 1.3, u)), (0, .3, lerp(1.06, 1.10, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_two(S, T):
    """You put two far-apart flakes for him? Low over the long corridor of the station office: at one end, big before the lens, a flake on a little plate; far behind, in the light of an open door, another; Ziad in between looks from one to the other."""
    A.air("plain", .8)
    n = 30
    Y.boxes("fl", [(-3 + 6 * (i + .5) / n, 4.5, -.02, 3. / n - .005, 7.5, .02) for i in range(n)], mat("y_flo", (.26, .125, .045), .30, bump=.3, bscale=7, col2=(.18, .08, .028), cscale=3), None, 0, 1, .005)
    for s in (-1, 1):
        K.prim("cube", "wl", mat("y_ock", (.46, .25, .065), .9, bump=.25, bscale=14, col2=(.38, .19, .045), cscale=2), None, loc=(s * 1.75, 4.5, 1.6), scale=(.05, 7.5, 1.7), size=2)
        Y.boxes("wp", [(s * 1.69, -2.5 + .5 * i, .52, .025, .235, .50) for i in range(29)], Y.GREEN(), None, 0, 1, .015)
        for i in range(4):
            y = 1.0 + 3 * i
            K.prim("uv_sphere", "la", Y.AMB(), None, loc=(s * 1.55, y, 2.1), radius=.09, segments=26, ring_count=16)
            if i < 3:
                K.light("POINT", (s * 1.35, y, 2.1), 34, (1, .72, .36), .1)
    K.prim("cube", "wl", mat("y_cei", (.40, .27, .12), .95), None, loc=(0, 4.5, 3.05), scale=(1.8, 7.5, .05), size=2)
    Y.boxes("wl", [(0, -2 + 2 * i, 2.93, 1.75, .07, .07) for i in range(8)], Y.WALN(), None, 0, 1, .01)
    K.prim("cube", "wl", mat("y_ock", (.46, .25, .065), .9), None, loc=(0, 12., 2.6), scale=(1.8, .05, .75), size=2)
    for s in (-1, 1):
        K.prim("cube", "wl", mat("y_ock", (.46, .25, .065), .9), None, loc=(s * 1.25, 12., 1.6), scale=(.60, .05, 1.7), size=2)
    K.prim("cube", "in", K.pbr("y_in", (1, .60, .22), .6, emit=(1, .52, .16), es=1.2), None, loc=(0, 13.0, 1.4), scale=(1.5, .02, 1.6), size=2)
    K.light("SPOT", (0, 12.6, 1.8), 300, (1, .68, .30), .3, (0, 4, 0))
    for y, s in ((-.55, .19), (11.2, .30)):
        V.lathe("pl", [(0, 0), (.6, 0), (1.0, .10), (1.02, .13), (.6, .04), (0, .04)], A.CREAM(), None, n=80, sy=1.).location = (.32 if y < 0 else 0, y, .01)
        Y.oat(None, (.32 if y < 0 else 0, y, .08), s * 1.1, 3)
    for o in [o for o in bpy.data.objects if o.name.startswith("pl") and o.type == "MESH"]:
        o.scale = (.26,) * 3 if o.location.y < 0 else (.40,) * 3
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.0, (0, 2.0, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .48)) * (1 - ease(seg(u, .66, .80)))
        g = math.sin(lt * 3)
        z.location, z.rotation_euler = (-.35, 1.75, 0), (0, 0, lerp(.15, 1.0, k))
        p = ease(seg(u, .08, .22))
        zi(T, t, z, (lerp(.28, .50, k), lerp(-.28, -.24, k), lerp(1.04, 1.24, k) + .02 * g, .2, .0), (lerp(-.28, -.14, p), lerp(-.26, -.52, p), lerp(1.04, .98, p), .3, .3), 1, yaw=lerp(.0, .75, k), pitch=lerp(.22, .02, k), brows=.9, blink=lt - 1.4)
        cam((lerp(.75, .10, ease(u)), lerp(-1.9, -1.7, u), lerp(.38, .70, u)), (lerp(.02, -.02, u), 1.8, lerp(.70, .72, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def kitchen(k=1.):
    """Burghi's little kitchen: green and cream tiles, an old iron stove with a big oven, copper pans, a round window with morning light. Returns the oven door."""
    A.air("dawn21", .35 * k)
    q = random.Random(2)
    y = 2.6
    Y.boxes("kf", [(-3.2 + .4 * i, -1.4 + .4 * j, -.02, .195, .195, .02) for i in range(17) for j in range(11) if (i + j) % 2], A.CREAM(), None, 0, 1, .006)
    Y.boxes("kf", [(-3.2 + .4 * i, -1.4 + .4 * j, -.02, .195, .195, .02) for i in range(17) for j in range(11) if (i + j) % 2 == 0], Y.GREEN(), None, 0, 1, .006)
    Y.boxes("kw", [(-4.4 + .26 * i + (j % 2) * .13, y + .04, .10 + .20 * j, .125, .04, .095) for i in range(36) for j in range(8)], Y.TILE(), None, .01, 1, .010)
    K.prim("cube", "kw", mat("y_ock", (.46, .25, .065), .9, bump=.25, bscale=14, col2=(.38, .19, .045), cscale=2), None, loc=(0, y + .06, 2.9), scale=(5, .05, 1.3), size=2)
    K.prim("cube", "kw", Y.WALN(), None, loc=(0, y - .02, 1.66), scale=(5, .06, .03), size=2, bevel=.01)
    ink = K.pbr("y_irn", (.030, .032, .024), .38, metal=.7)
    g = K.pbr("y_cop", (.55, .20, .06), .22, metal=1.)
    Y.boxes("st", [(.35, 2.15, .98, .82, .44, .05), (-.40, 2.15, .52, .07, .42, .42), (1.10, 2.15, .52, .07, .42, .42), (.35, 2.15, .10, .82, .42, .08), (.35, 2.55, .52, .80, .03, .42), (.35, 1.76, .86, .72, .03, .08)], ink, None, 0, 1, .02)
    K.prim("cube", "st", K.pbr("y_fir", (1, .34, .05), .7, emit=(1, .30, .03), es=.8), None, loc=(.35, 2.48, .48), scale=(.66, .02, .28), size=2)
    K.light("POINT", (.35, 2.05, .52), 34, (1, .46, .12), .15)
    K.prim("cylinder", "st", ink, None, loc=(.92, 2.35, 2.2), radius=.12, depth=2.4, vertices=40)
    DR = K.empty("od", (.35, 1.70, .20))
    K.prim("cube", "st", ink, DR, loc=(0, 0, .29), scale=(.64, .03, .28), size=2, bevel=.02)
    K.prim("cylinder", "st", Y.GOLD(), DR, loc=(0, -.07, .50), rot=(0, PI / 2, 0), radius=.018, depth=.9, vertices=24)
    for i, (x, r) in enumerate(((-2.2, .20), (-1.65, .16), (-1.2, .13), (1.75, .18), (2.25, .15))):
        K.prim("cylinder", "pn", g, None, loc=(x, y - .10, 2.02), rot=(PI / 2, 0, 0), radius=r, depth=.08, vertices=60, bevel=.015)
        K.prim("cylinder", "pn", ink, None, loc=(x, y - .08, 2.02 + r + .16), radius=.014, depth=.34, vertices=16)
    V.lathe("kt", [(0, 0), (.15, 0), (.19, .08), (.16, .20), (.07, .25), (0, .26)], g, None, n=60).location = (.05, 2.10, 1.03)
    for x in (-1.5, 1.6):
        K.light("POINT", (x, .8, 2.6), 90 * k, (1, .76, .42), .15)
    A.key(1.15 * k, (0, 1., 1.))
    return DR


def s_kitchen(S, T):
    """One in the office, and one in my kitchen. Burghi in an apron stirs a pot and shows the flake on the windowsill of the stove like a chef; a pancake sticks to the ceiling... falls on his cap."""
    kitchen()
    b = Y.burghi()
    Y.oat(None, (.72, 1.95, 1.055), .10, 2)
    PC = K.prim("cylinder", "pc", mat("y_pan", (.55, .28, .06), .8, bump=.5, bscale=20, col2=(.36, .15, .03), cscale=6), None, radius=.17, depth=.022, vertices=60, bevel=.008)

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.42, 1.10, .10 * s, z=.05, look=(lerp(-.3, .7, seg(u, .4, .5)), lerp(.1, -.1, seg(u, .4, .5))), wide=.4, brow=.8, tilt=.08 * s, arms=(1.1, lerp(1.0, 1.95, seg(u, .42, .55))), blink=lt - 1.4)
        bpy.context.view_layer.update()
        M_ = bpy.data.objects["phat"].matrix_world
        f = seg(u, .68, .80)
        top = M_ @ Vector((0, 0, .22))
        PC.location = (top.x, top.y, lerp(2.9, top.z, f * f))
        PC.rotation_euler = (6.28 * f, .10 * s, 0) if f < 1 else (.06, .10 * s, 0)
        cam((lerp(-1.3, .55, ease(u)), lerp(-1.5, -1.2, u), lerp(1.35, 1.5, u)), (lerp(-.15, .08, u), 1.3, lerp(1.22, 1.25, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_he(S, T):
    """Burghi! He will build a railway between them! Ziad on the corridor floor lifts the carpet edge: under it already runs a finger-thick golden vein; his eyes follow it to the kitchen door."""
    Y.office(1.05, map_=True, window=False, clock=None, desk=False, night=False, tgt=(0, .6, 1.1))
    P = [(-2.6, .5), (-1.6, .9), (-.7, .55), (.2, .85), (1.1, .60), (2.0, 1.1), (3.0, 1.6)]
    VN = K.tube("vn", [(x, y, .05) for x, y in P], .070, Y.SLIME(), None, [1.2, 1, 1.1, .9, 1, .95, 1.1])
    q = random.Random(4)
    for i in range(22):
        k = q.uniform(0, 1) * 5.99
        a, c = P[int(k)], P[int(k) + 1]
        x, y = lerp(a[0], c[0], k % 1), lerp(a[1], c[1], k % 1)
        d = q.choice((-1, 1)) * q.uniform(.15, .35)
        K.tube("vn", [(x, y, .04), (x + .10, y + d * .6, .03), (x + .22, y + d, .015)], .022, Y.SLIME(), None, [1.4, .9, .3])
    n = 60
    r_ = np.random.default_rng(3).random((n, 2))
    DU = W.Dots(n, (1, .62, .16), 2.0, "du")
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        f = (r_[:, 0] + .22 * lt) % 1
        p = W.line(np.array([(x, y, .115) for x, y in P]), f)
        DU.set(p, .012)
        VN.data.bevel_depth = .070 * (1 + .10 * math.sin(lt * 5))
        g = math.sin(lt * 9)
        k = seg(u, .12, .22)
        z.location, z.rotation_euler = (-.10, 1.45, 0), (0, 0, lerp(.1, -.15, seg(u, .5, .6)))
        zi(T, t, z, (lerp(.28, .40, k), lerp(-.26, -.34, k), lerp(1.04, 1.36, k) + .04 * g * k, -.7 * k, .0), (lerp(-.28, -.40, k), lerp(-.26, -.34, k), lerp(1.04, 1.36, k) - .04 * g * k, -.7 * k, .0), 1, yaw=lerp(-.3, .5, ease(seg(u, .45, .7))), pitch=lerp(.30, .10, seg(u, .4, .6)), brows=1., blink=lt - .9)
        cam((lerp(-1.2, .8, ease(u)), lerp(-1.8, -1.5, u), lerp(.40, 1.05, u)), (lerp(-.15, .15, u), 1.0, lerp(.75, .92, u)), 23, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_creep(S, T):
    """A creeping under the door: low over chequered tiles: yellow fingers feel out from under the kitchen door, join, run to the stove; two thin shining rails lie on their backs; from the oven a small whistle and steam."""
    DR = kitchen()
    S_ = Y.Path([(-2.6, .9, 0), (-1.7, .5, 0), (-.8, .75, 0), (-.1, 1.15, 0), (.35, 1.75, .12)])
    VN = K.tube("vn", [tuple(S_(k)) for k in np.linspace(0, 1, 13)], .085, Y.SLIME())
    q = random.Random(4)
    BR = []
    for i in range(18):
        k = q.uniform(.05, .95)
        p, d = S_(k), S_(k, 1)
        s = q.choice((-1, 1))
        nn = np.array([-d[1], d[0], 0]) / np.linalg.norm(d[:2]) * s * q.uniform(.15, .38)
        BR.append((K.tube("vn", [tuple(p), tuple(p + nn * .5 + (.04, 0, .0)), tuple(p + nn + (.10, 0, 0))], .026, Y.SLIME(), None, [1.5, .9, .3]), k))
    HD = K.prim("uv_sphere", "vn", Y.SLIME(), None, segments=36, ring_count=20)
    SM = steam(6)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .80))
        VN.data.bevel_factor_end = max(.001, k)
        VN.data.bevel_factor_mapping_end = "SPLINE"
        p = S_(k)
        HD.location, HD.scale = (p[0], p[1], p[2] + .05), (.17 + .02 * math.sin(lt * 7), .15, .10)
        for o, kk in BR:
            o.data.bevel_factor_end = max(.001, seg(k, kk, kk + .10))
        op = seg(u, .74, .80) * (1 + .3 * math.sin(lt * 30) * (u < .95))
        DR.rotation_euler.x = .35 * op
        for i, o in enumerate(SM):
            f = (lt * .9 + i / 6) % 1
            o.hide_render = u < .74
            o.location = (.35 + .5 * math.sin(i * 2.2), 1.62 - .5 * f, .75 + .7 * f)
            o.scale = (.06 + .22 * f * (1 - f) * 3,) * 3
        cam((lerp(-1.5, .1, ease(u)), lerp(-1.0, -.9, u), lerp(.32, .75, u)), (lerp(-1.3, .25, ease(u)), 1.2, lerp(.15, .52, u)), 23, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_oven(S, T):
    """THAT is why a train is coming out of my oven! The oven door bangs down; on golden slime rails a small red train puffs out between Burghi's... he stands on tiptoe on a stool with his pan as a shield; the train toots round him."""
    DR = kitchen()
    TR = Y.Train((0, 0, 0), .27, 3, None, 6)
    b = Y.burghi()
    P = [(.35, 2.5, .22), (.35, 2.0, .20), (.35, 1.45, .10), (.15, .75, .03), (-.55, .35, .03), (-1.25, .65, .03), (-1.30, 1.35, .03), (-.75, 1.75, .03)]
    S_ = Y.Path(P)
    K.tube("vn", [(p[0], p[1], p[2] - .03) for p in (S_(k) for k in np.linspace(0, 1, 22))], .10, Y.SLIME()).scale.z = .55
    Y.rails([tuple(S_(k)) for k in np.linspace(0, 1, 16)], g=.095, step=.10, m=Y.GOLD(), wood=False, r=.010)
    L_ = 5.4
    PN = K.empty("pn", (0, 0, 0))
    K.prim("cylinder", "pn", K.pbr("y_cop", (.55, .20, .06), .22, metal=1.), PN, rot=(PI / 2, 0, 0), radius=.20, depth=.06, vertices=60, bevel=.012)
    K.prim("cylinder", "pn", Y.INK(), PN, loc=(-.32, 0, 0), rot=(0, PI / 2, 0), radius=.016, depth=.30, vertices=16)
    K.prim("cylinder", "so", Y.WALN(), None, loc=(-.55, 1.12, .22), radius=.20, depth=.05, vertices=50, bevel=.01)
    for a in range(3):
        K.prim("cylinder", "so", Y.WALN(), None, loc=(-.55 + .13 * math.cos(a * 2.1), 1.12 + .13 * math.sin(a * 2.1), .10), radius=.018, depth=.20, vertices=16)
    SM = steam(6)

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, .04, .12)) ** 2
        DR.rotation_euler.x = 1.48 * k + .12 * math.sin(lt * 24) * math.exp(-9 * max(0, u - .10) * 3) * (u > .1)
        n = lerp(.10, .86, seg(u, .06, 1.) ** .85)
        for i, U in enumerate(TR.C):
            kk = max(.0, n - i * 2.62 * .27 / L_)
            p, d = Vector(S_(kk)), Vector(S_(kk, 1))
            U.matrix_basis = Matrix.Translation(p / .27) @ Matrix.Rotation(math.atan2(d.x, -d.y), 4, "Z")
        TR.shake(t)
        p = Vector(S_(n))
        for i, o in enumerate(SM):
            f = (lt * .9 + i / 6) % 1
            o.location = p + Vector((.05 * math.sin(i * 2), .10 + .20 * f, .42 + .55 * f))
            o.scale = (.03 + .10 * f,) * 3
        s = math.sin(lt * 10)
        bu(T, t, lt, b, -.55, 1.12, lerp(.45, -.25, seg(u, .3, .8)) + .05 * s, z=.25 + .02 * abs(s), look=(lerp(.7, -.6, seg(u, .3, .9)), -.8), wide=1, brow=1, nod=.16, tilt=.08 * s, arms=(2.0, 1.55), shake=.5, blink=lt - 1.6)
        bpy.context.view_layer.update()
        PN.location, PN.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.22, -.06, .04)), (.2, .1 * s, .1)
        cam((lerp(1.1, -.8, ease(u)), lerp(-1.6, -1.8, u), lerp(.75, 1.15, u)), (lerp(.1, -.35, ease(u)), 1.2, lerp(.72, .82, u)), 24, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_you(S, T):
    """And you, which city would you give him to draw? Ziad comes close to the lens with a small black dish on both hands, empty and shining, holds it out to us; behind his shoulder the yellow one stands ready with a pencil."""
    Y.office(1.05, map_=True, window=True, clock=None, night=False, tgt=(0, .4, 1.3))
    z = Y.ziad((0, 0, 0), 0)
    B = Y.Blob((.78, .45, .805), None, True, 5, 2)
    DS = K.empty("ds", (0, 0, 0))
    V.lathe("ds", [(0, 0), (.24, 0), (.26, .02), (.275, .06), (.265, .06), (.245, .03), (0, .015)], K.pbr("y_dg", (.10, .20, .15), .04, coat=1., alpha=.55), DS, n=90)
    K.prim("cylinder", "ds", K.pbr("y_blk", (.012, .030, .022), .12, coat=1.), DS, loc=(0, 0, .022), radius=.235, depth=.014, vertices=90)
    PC = K.empty("pc", (0, 0, 0))
    K.prim("cylinder", "pc", Y.SAFF(), PC, radius=.014, depth=.26, vertices=6)
    K.prim("cone", "pc", Y.OAT(), PC, loc=(0, 0, -.15), rot=(PI, 0, 0), radius1=.014, radius2=.002, depth=.045, vertices=24)
    K.light("POINT", (.4, -1.4, 2.0), 40, (1, .80, .50), .2)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .38))
        g = math.sin(lt * 2.2)
        z.location, z.rotation_euler = (-.12, lerp(-.10, -.34, k), 0), (0, 0, .06)
        c = Vector((.02, lerp(-.32, -.46, k), lerp(1.10, 1.24, k) + .012 * g))
        zi(T, t, z, (c.x + .255, c.y - .02, c.z + .05, .5, .5), (c.x - .255, c.y - .02, c.z + .05, .5, .5), 1, yaw=.06 * g, pitch=.04, brows=.9, blink=lt - 1.7)
        DS.location, DS.rotation_euler = z.matrix_basis @ (c + Vector((0, 0, .0))), (.30 * k, .03 * g, 0)
        w_ = math.sin(lt * 5)
        a = (-.26, -.10, .52 + .05 * w_)
        B.set(t, .23, .36, (.03 * g, 0), (a, (.26, -.08, .30 + .04 * w_)), .11, pw=3.)
        PC.location, PC.rotation_euler = B.E.location + Vector(a) + Vector((0, -.03, .10)), (.1, .35 + .15 * w_, 0)
        cam((lerp(.6, -.12, ease(u)), lerp(-2.4, -2.15, u), lerp(1.45, 1.62, u)), (lerp(.12, .04, u), -.1, lerp(1.32, 1.42, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_button(S, T):
    """Write to us! And follow us, before he eats the button! A big round red button on a brass foot; the drop already has both arms round it and draws itself over it like a cap; Burghi pulls at the tie."""
    Y.office(1.05, map_=False, window=True, clock=None, night=False, tgt=(0, .4, 1.1))
    b = Y.burghi()
    BT = K.empty("bt", (.30, .22, .805))
    K.prim("cylinder", "bt", Y.GOLD(), BT, loc=(0, 0, .05), radius=.27, depth=.10, vertices=90, bevel=.02)
    DM = K.prim("uv_sphere", "bt", K.pbr("y_tk", (.42, .045, .012), .25, coat=.8), BT, loc=(0, 0, .10), scale=(.225, .225, .13), segments=70, ring_count=36)
    B = Y.Blob((.72, .30, .805), None, True, 5, 2)

    def anim(t, lt, u):
        s = math.sin(lt * 11)
        k = ease(seg(u, .10, .60))
        pl = ease(seg(u, .55, .70))
        x = lerp(.78, .56, k) - .10 * pl
        B.E.location = (x + .010 * s * pl, .30, .805)
        B.set(t, lerp(.24, .27, k), lerp(.36, .30, k), (lerp(-.04, -.20, k), 0), ((lerp(-.26, -.40, k), lerp(-.10, -.20, k), lerp(.30, .16, k)), (lerp(.24, -.10, k), lerp(-.08, -.34, k), lerp(.30, .16, k))), .14, pw=3.)
        DM.scale.z = .13 * (1 - .22 * abs(math.sin(lt * 5)) * k)
        bu(T, t, lt, b, lerp(-.52, -.42, pl), 1.02, lerp(.05, .45, pl) + .05 * s * pl, z=.24, look=(lerp(0, .7, pl), lerp(-.05, -.6, pl)), wide=lerp(.5, 1, pl), brow=lerp(.9, -.7, pl), tilt=.08 * math.sin(lt * 4) * (1 - pl) + .10 * pl, arms=(lerp(1.9, 1.2, pl), lerp(1.5, 1.25, pl)), shake=.5 * pl, blink=lt - 1.3)
        cam((lerp(-1.0, .6, ease(u)), lerp(-1.5, -1.25, u), lerp(1.55, 1.45, u)), (.02, .55, lerp(1.18, 1.10, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


# ---------------------------------------------------------------- the next film: the dragon in the mine
def ROCK():
    return mat("y_roc", (.085, .060, .036), .95, bump=1., bscale=6, col2=(.045, .034, .022), cscale=3)


def SCUTE():
    return mat("y_scu", (.26, .115, .040), .60, bump=.8, bscale=22, col2=(.15, .062, .022), cscale=9)


def dragon(loc=(0, 0, 0), s=1.):
    """The sleeper: an armoured dinosaur as big as a car, half in the stone: rows of plates, neck rings, two long shoulder spikes, a closed eye. Head at −x."""
    E = K.empty("dg", loc)
    E.scale = (s,) * 3
    sk, sc = mat("y_dsk", (.15, .075, .032), .75, bump=1., bscale=26, col2=(.09, .045, .020), cscale=10), SCUTE()

    def prof(x):
        """half width, height at x (−1.7 nose .. 2.6 tail)"""
        P = [(-1.75, .10, .16), (-1.6, .24, .30), (-1.3, .33, .42), (-1.05, .34, .44), (-.8, .42, .55), (-.4, .72, .78), (.2, .95, .92), (.9, .92, .88), (1.5, .66, .66), (2.1, .36, .38), (2.7, .14, .16)]
        a = np.array(P)
        return float(np.interp(x, a[:, 0], a[:, 1])), float(np.interp(x, a[:, 0], a[:, 2]))
    nx, na = 90, 34
    v = []
    for i in range(nx):
        x = -1.75 + 4.45 * i / (nx - 1)
        w_, h = prof(x)
        for j in range(na):
            a = PI * j / (na - 1)
            k = 1 + .05 * K.fbm(x * 3, a * 3, 2, 2)
            v.append((x, -w_ * math.cos(a) * k, h * math.sin(a) ** .85 * k - .02))
    K.mesh("dg", v, [(i * na + j, (i + 1) * na + j, (i + 1) * na + j + 1, i * na + j + 1) for i in range(nx - 1) for j in range(na - 1)], sk, E)
    q = random.Random(3)
    for r, x in enumerate(np.arange(-.95, 2.5, .185)):                                  # rows of plates across the back
        w_, h = prof(x)
        n = max(3, int(9 * w_ / .95))
        n += 1 - n % 2
        for j in range(n):
            a = PI * (j + .5) / n
            c = Vector((x, -w_ * math.cos(a) * 1.0, h * math.sin(a) ** .85))
            nr = Vector((0, -math.cos(a) / max(w_, .1), math.sin(a) / max(h, .1))).normalized()
            sz = (.075 + .03 * (j in (0, n - 1))) * min(1, w_ / .5 + .35) * q.uniform(.9, 1.12)
            o = K.prim("ico_sphere", "dgs", sc, E, loc=c, scale=(sz * 1.15, sz, sz * (.62 if 0 < j < n - 1 else 1.3)), subdivisions=3, radius=1)
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = nr.to_track_quat("Z", "Y")
    for s_ in (-1, 1):
        K.tube("dgp", [(-.42, s_ * .60, .55), (-.50, s_ * .86, .62), (-.38, s_ * 1.08, .60), (-.18, s_ * 1.22, .52)], .10, sc, E, [1.25, 1., .6, .08])
        K.prim("uv_sphere", "dge", mat("y_lid", (.34, .17, .060), .5, bump=.4, bscale=40), E, loc=(-1.40, s_ * .285, .27), scale=(.10, .055, .075), segments=30, ring_count=18)
        K.tube("dge", [(-1.485, s_ * .325, .265), (-1.44, s_ * .342, .245), (-1.40, s_ * .345, .240), (-1.36, s_ * .342, .245), (-1.315, s_ * .325, .265)], .010, Y.INK(), E)
        K.prim("uv_sphere", "dge", Y.INK(), E, loc=(-1.69, s_ * .10, .20), scale=(.022, .018, .018), segments=16, ring_count=10)
        K.tube("dgm", [(-1.72, s_ * .06, .10), (-1.52, s_ * .26, .11), (-1.25, s_ * .335, .13)], .009, Y.INK(), E)
    return E, prof


def mine(k=1., sleeper=True):
    """A gallery in a mine: dark rock, timber frames, lamps with warm light, fallen stones; along the back wall the dragon lies in the stone."""
    A.air("plain", .62 * k)
    for x, w_ in ((-2.4, 70), (.4, 95), (2.6, 60)):
        K.light("AREA", (x, -.2, 2.6), w_ * k, (1, .74, .42), 1.1, (x, 2.2, .5)).visible_glossy = False
    n, m_ = 120, 46
    v = []
    for i in range(n):
        x = -6 + 12 * i / (n - 1)
        for j in range(m_):
            a = lerp(-.12, 1., j / (m_ - 1))
            y, z = (3.0 + .35 * K.fbm(x * .8, a * 3, 1, 3), 3.4 * a) if a < .8 else (3.0 - (a - .8) * 22, 2.72 + .5 * math.sin((a - .8) * 7))
            r = .22 * K.fbm(x * 1.3, a * 6, 7, 4)
            v.append((x + r * .5, y + r, max(-.05, z + r * .6) if a > 0 else -.05))
    K.mesh("rk", v, [(i * m_ + j, (i + 1) * m_ + j, (i + 1) * m_ + j + 1, i * m_ + j + 1) for i in range(n - 1) for j in range(m_ - 1)], ROCK(), None)
    A.ground((14, 9), 1.5, .07, 5, ROCK())
    q = random.Random(9)
    for i in range(46):
        r = q.uniform(.04, .20)
        x, y = q.uniform(-4, 4), q.uniform(-1.0, 2.6)
        o = K.prim("ico_sphere", "st", ROCK(), None, loc=(x, y, r * .4), scale=(r, r * q.uniform(.7, 1.1), r * .75), rot=(0, 0, q.uniform(0, 6)), subdivisions=3, radius=1)
        for c in o.data.vertices:
            c.co *= 1 + .25 * K.fbm(c.co.x * 2 + i, c.co.y * 2, c.co.z * 2, 2)
    for x in (-3.2, 3.0):
        Y.boxes("tm", [(x, 2.55, 1.35, .11, .11, 1.35), (x, -.9, 1.35, .11, .11, 1.35), (x, .8, 2.72, .13, 2.0, .11)], Y.WALN(), None, 0, 1, .02)
    if sleeper:
        return dragon((.35, 2.30, .045), 1.05)


def miner(loc, rot=0.):
    m = A.Man(loc, rot, (.46, .22, .05), (.40, .20, .10), None, (.10, .05, .02), pants=(.05, .06, .045))
    V.lathe("mh", [(.21, .215), (.215, .222), (.168, .225), (.165, .29), (.12, .345), (0, .365)], Y.SAFF(), m.H, n=60)
    K.prim("cylinder", "mh", Y.STEEL(), m.H, loc=(0, -.165, .275), rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=36)
    K.prim("uv_sphere", "mh", K.pbr("y_hl", (1, .84, .50), .2, emit=(1, .72, .30), es=5.), m.H, loc=(0, -.188, .275), scale=(.036, .012, .036), segments=26, ring_count=14)
    l = K.light("SPOT", (0, -.21, .275), 260, (1, .80, .46), .04)
    l.parent = m.H
    l.rotation_euler = (PI / 2 - .12, 0, 0)
    l.data.spot_size, l.data.spot_blend = 1.1, .5
    return m


def s_mine(S, T):
    """And in the next film: a worker digs in a mine and finds a sleeping dragon! In the black a single lamp and the strokes of a pick; a slab of rock slides down; the beam runs over a plate, a second, a row, a spike, up to a closed eye."""
    mine(sleeper=True)
    m = miner((-2.55, .75, 0), 2.3)
    PK = K.empty("pk", (0, 0, 0))
    K.prim("cylinder", "pk", Y.WALN(), PK, loc=(0, 0, .28), radius=.018, depth=.85, vertices=20)
    K.tube("pk", [(-.26, 0, .60), (-.12, 0, .68), (0, 0, .70), (.12, 0, .68), (.26, 0, .60)], .024, Y.STEEL(), PK, [.2, .9, 1.1, .9, .2])
    q = random.Random(3)
    SB = []
    for i in range(16):
        o = K.prim("ico_sphere", "sb", ROCK(), None, scale=(q.uniform(.16, .34), q.uniform(.08, .16), q.uniform(.16, .34)), subdivisions=3, radius=1)
        for c in o.data.vertices:
            c.co *= 1 + .3 * K.fbm(c.co.x * 2 + i, c.co.y * 2, c.co.z * 2, 2)
        SB.append((o, -1.9 + 3.6 * i / 15 + q.uniform(-.1, .1), 1.15 + q.uniform(-.1, .15), q.uniform(.25, .95), q.uniform(0, .16), q.uniform(-3, 3)))
    KL = K.light("SPOT", (-1.9, -.4, 2.3), 0, (1, .74, .40), .12)
    KL.data.spot_size, KL.data.spot_blend = .55, .7
    A.key(.9, (-1.6, 1., 1.))
    K.light("POINT", (-2.9, -.6, 1.9), 60, (1, .66, .30), .1)

    def anim(t, lt, u):
        dig = u < .42
        w_ = math.sin(lt * 7)
        up = max(0, w_) if dig else 0
        h = Vector((.10, -.36, lerp(.92, 1.45, up)))
        m.arm(1, tuple(h)), m.arm(-1, (h.x - .22, h.y + .04, h.z - .12))
        PK.location = m.E.matrix_basis @ h
        PK.rotation_euler = (lerp(1.25, -.35, up), 0, m.E.rotation_euler.z)
        m.look(.1, lerp(-.2, .3, u), 1.25 if u > .5 else 1, .8 * (u > .5))
        m.E.location.y = lerp(.75, .45, ease(seg(u, .46, .60)))
        for o, x, y, zz, d, a in SB:
            f = seg(u, .36 + d, .52 + d)
            o.location = (x + .15 * a * f * .3, y - .55 * f, lerp(zz, .06, f * f))
            o.rotation_euler = (a * f, a * .5 * f, a)
        k = ease(seg(u, .55, 1.))
        KL.data.energy = 1500 * seg(u, .52, .62)
        tgt = Vector((lerp(1.5, -1.05, k), 1.7, .55))
        KL.rotation_euler = (tgt - KL.location).to_track_quat("-Z", "Y").to_euler()
        cam((lerp(-3.4, -.3, ease(u)), lerp(-2.3, -2.0, u), lerp(1.0, 1.35, u)), (lerp(-2.0, -.15, ease(u)), 1.6, lerp(.95, .72, u)), 23, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_wake(S, T):
    """A dragon?! Do not wake it! Burghi creeps past the huge head on tiptoe... on a squeaking wheel; he oils it, puts a claw to his mouth, covers the nostril with his bow tie; all his lights flicker."""
    mine()
    b = Y.burghi()
    BL = K.empty("bk", (0, 0, 0))
    v = [(-.55 + 1.1 * i / 16, -.45 + .9 * j / 12, .03 * math.sin(i * .9) * math.cos(j * .8)) for i in range(17) for j in range(13)]
    o = K.mesh("bk", v, [(i * 13 + j, (i + 1) * 13 + j, (i + 1) * 13 + j + 1, i * 13 + j + 1) for i in range(16) for j in range(12)], mat("y_bkt", (.30, .07, .025), .95, bump=1., bscale=60), BL)
    o.modifiers.new("s", "SOLIDIFY").thickness = .015
    K.light("POINT", (-1.9, -.2, 1.9), 70, (1, .72, .38), .12)
    K.light("POINT", (1.0, .3, 2.1), 45, (1, .66, .30), .15)
    A.key(.9, (-.9, 1.2, .9))

    def anim(t, lt, u):
        s = math.sin(lt * 14) * .012
        k = ease(seg(u, .30, .85))
        x = lerp(-2.6, -1.75, k)
        bu(T, t, lt, b, x + s, .95, lerp(.9, .30, k), z=.03, look=(lerp(.7, .1, seg(u, .35, .5)), lerp(-.1, -.3, k)), wide=1, brow=1, tilt=-.12 + s * 3, nod=.06, arms=(lerp(1.0, 2.05, seg(u, .35, .5)), 1.4), shake=1., blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        BL.location, BL.rotation_euler = h + Vector((.10, .02, -.30)), (PI / 2 - .3, .1 + .06 * math.sin(lt * 5), .3)
        BL.scale = (.55, .6, .55)
        cam((lerp(-.9, -1.9, ease(u)), lerp(-1.9, -1.5, u), lerp(1.0, 1.15, u)), (lerp(-1.4, -1.35, u), 1.4, lerp(.80, .85, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_sleep(S, T):
    """It will not wake up. It has been asleep for a hundred and ten million years! Ziad with a lantern walks along the sleeper from tail to head, small beside it; his light slides over plate after plate, over the great spike, to the closed eye; there the camera stays; the light goes slowly out."""
    mine()
    z = Y.ziad((0, 0, 0), 0)
    LT = K.empty("lt", (0, 0, 0))
    K.prim("cylinder", "lt", Y.GREEN(), LT, loc=(0, 0, .02), radius=.085, depth=.04, vertices=40)
    K.prim("uv_sphere", "lt", Y.AMB(), LT, loc=(0, 0, .13), scale=(.060, .060, .085), segments=26, ring_count=16)
    K.prim("cylinder", "lt", Y.GREEN(), LT, loc=(0, 0, .235), radius=.07, depth=.03, vertices=40)
    K.tube("lt", [(-.07, 0, .24), (-.05, 0, .36), (0, 0, .40), (.05, 0, .36), (.07, 0, .24)], .007, Y.GOLD(), LT)
    LL = K.light("POINT", (0, 0, 0), 90, (1, .68, .30), .10)
    A.key(.8, (-.8, 1.2, .9))
    FI = K.light("AREA", (0, -1.6, 3.0), 26, (.60, 1, .80), 3., (0, 1.6, .4))
    FI.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, 0, .72))
        x = lerp(2.0, -2.35, k)
        go = math.sin(PI * seg(u, 0, .72))
        g = math.sin(lt * 7)
        z.location, z.rotation_euler = (x, .95, .014 * abs(g) * go), (0, 0, lerp(-1.15, .55, seg(u, .62, .78)))
        h = (lerp(-.40, .16, seg(u, .62, .78)), lerp(-.26, -.46, seg(u, .62, .78)), 1.12 + .012 * g)
        zi(T, t, z, (.26, -.18, 1.02 + .03 * g * go, .1, .2) if u < .7 else (h[0], h[1], h[2], .1, .8), (h[0], h[1], h[2], .1, .8) if u < .7 else (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(-.35, .1, seg(u, .7, .8)), pitch=.14, brows=.6, blink=lt - 2.2)
        q = z.matrix_basis @ Vector((h[0], h[1] - .03, h[2] - .42))
        LT.location, LT.rotation_euler = q, (.10 * g, 0, .3)
        out = 1 - .80 * seg(u, .90, 1.)
        LL.location, LL.data.energy = q + Vector((-.06, .10, .22)), 90 * out * (1 + .05 * math.sin(lt * 19))
        e = ease(seg(u, .60, 1.))
        cam((lerp(lerp(2.6, -.9, k), -1.30, e), lerp(lerp(-2.4, -2.1, k), .62, e), lerp(1.25, .66, e)), (lerp(lerp(1.5, -.8, k), -1.02, e), lerp(1.6, 2.05, e), lerp(.75, .36, e)), lerp(23, 24, u), roll=lerp(.06, -.04, u))
        return {}
    return anim
