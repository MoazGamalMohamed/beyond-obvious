"""FILM 9, scene 12: the night of glass. Rain, snow, a lake of seven centimetres; and in the dark its face freezes, as thin as a window.

Lines: 0 B snow in the frying pan! | 1 Z November 2013: rain, then snow | 2 B the lake has become a lake! | 3 Z only seven centimetres deep | 4 B at last a sea I cannot drown in! | 5 Z and in the night its face froze | 6 B I hear something, as if somebody walks on glass | 7 Z the fourth suspect, thinner than everybody thought | 8 B how thick? | 9 Z three millimetres to six, like window glass! | 10 B this pushes a stone?! I break it with a finger! | 11 Z tomorrow, when the sun rises
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "PLOS ONE 2014"), (3, 3, "Scripps, UC San Diego"), (9, 9, "PLOS ONE 2014")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_snow)), dict(t0=w(1) - .3, f=live(s_rain)), dict(t0=w(2) - .3, f=live(s_lake)), dict(t0=w(3) - .3, f=live(s_seven)), dict(t0=w(4) - .3, f=live(s_sail)), dict(t0=w(5) - .3, f=live(s_freeze)),
            dict(t0=w(6) - .3, f=live(s_hear)), dict(t0=w(7) - .3, f=live(s_fourth)), dict(t0=w(8) - .3, f=live(s_thickq)), dict(t0=w(9) - .3, f=live(s_pane)), dict(t0=w(10) - .3, f=live(s_finger)), dict(t0=w(11) - .3, f=live(s_tomorrow))]


def snow(n=700, seed=1, box=((-3.2, 3.2), (-2.4, 5), 3.2)):
    q = random.Random(seed)
    A = np.array([(q.uniform(*box[0]), q.uniform(*box[1]), q.random(), q.choice((.008, .012, .018, .026)), q.uniform(0, 6), q.uniform(.7, 1.3)) for _ in range(n)])
    D = W.Dots(n, (1, .93, .80), .55, "sn")

    def move(t, k=1., v=.28):
        s = (A[:, 2] + t * v * A[:, 5]) % 1
        near = A[:, 1] < -1.6
        D.set(np.stack([A[:, 0] + .16 * np.sin(t * 1.4 + A[:, 4]), A[:, 1], box[2] * (1 - s)], 1), np.where(near, np.minimum(A[:, 3], .010), A[:, 3]) * k + .0001)
    return move


def sheet(z=.012, col=(.62, .52, .42)):
    """Snow on the clay, with soft waves."""
    m = K.pbr("snw", (1, .90, .74), .85, bump=.35, bscale=6)
    return K.terrain("snw", m, (40, 40), 90, lambda x, y: z + .03 * K.fbm(x * .5, y * .5, 3, 4))


def water(z=.03, alpha=1., rough=.02, col=(.012, .055, .075)):
    """The lake that is really a lake: a black mirror over the whole plain, with small waves when move(t, k) says so."""
    n = 130
    X, Y = np.linspace(-1, 1, n), np.linspace(0, 1, n)
    X, Y = np.sign(X) * np.abs(X) ** 1.7 * 60, -7 + 40 * Y ** 1.8
    gx, gy = np.meshgrid(X, Y)
    o = K.mesh("wat", [(x, y, z) for y in Y for x in X], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("lkw%.2f" % rough, col, rough, coat=1., alpha=alpha), None)
    q = np.exp(-((gx / 7) ** 2 + ((gy - .5) / 6) ** 2))

    def move(t, k=1.):
        zz = z + k * q * (.010 * np.sin(gx * 3.1 + gy * 1.3 + t * 2.2) + .008 * np.sin(gx * 1.7 - gy * 3.4 + t * 1.7) + .005 * np.sin(gx * 6.1 + t * 3.1))
        o.data.vertices.foreach_set("co", np.stack([gx, gy, zz], -1).astype(np.float32).ravel())
        o.data.update()
    return o, move


def crystals(seed=1, n=26, at=(0, 0), R_=1.4, z=.035):
    """Needles of ice that grow over the water from the points where it starts. grow(k 0..1)."""
    q = random.Random(seed)
    m = K.pbr("ndi", (.60, 1, .92), .15, coat=.8, emit=(.30, .90, .80), es=.75)
    T_ = []
    for i in range(n):
        a = 2 * PI * i / n + q.uniform(-.1, .1)
        E = K.empty("nd", (at[0], at[1], z))
        E.rotation_euler.z = a
        L = R_ * q.uniform(.5, 1.)
        v, f = [], []

        def leaf(x0, y0, an, l, w):
            c, s = math.cos(an), math.sin(an)
            b = len(v)
            v.extend([(x0, y0, 0), (x0 + .5 * l * c - w * s, y0 + .5 * l * s + w * c, .003), (x0 + l * c, y0 + l * s, 0), (x0 + .5 * l * c + w * s, y0 + .5 * l * s - w * c, .003)])
            f.append((b, b + 3, b + 2, b + 1))
        leaf(0, 0, 0, L, .012)
        for j in range(1, 9):
            for s in (-1, 1):
                leaf(L * j / 9.5, 0, s * 1.05, .34 * L * (1 - j / 10.5) * q.uniform(.6, 1.1), .008)
        o = K.mesh("nd", v, f, m, E, smooth=False)
        T_.append((E, q.uniform(0, .25)))

    def grow(k):
        for E, d in T_:
            s = max(.0001, ease(seg(k, d, d + .75)))
            E.scale = (s, s, 1)
    return grow


def s_snow(S, T):
    """Snow! Snow in the frying pan! He really stands in a pan, tongue out... no, claws out; a snow man with his cap stands beside him and lifts a stone as a head."""
    R.lake("winter", seed=170)
    sheet()
    mv = snow(800, 3)
    PN = K.empty("pn", (-.35, .0, 0))
    V.lathe("pn", [(0, .02), (.62, .02), (.74, .16), (.77, .16), (.66, 0), (0, 0)], K.pbr("5k", (.012, .012, .02), .3, coat=.6), PN, n=80)
    K.tube("pn", [(-.72, 0, .12), (-1.2, 0, .20), (-1.55, 0, .24)], .06, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), PN)
    K.prim("cylinder", "pn", K.pbr("snw2", (1, .92, .78), .9), PN, loc=(0, 0, .05), radius=.60, depth=.06, vertices=60, bevel=.02)
    sm = K.pbr("snw2", (1, .92, .78), .9, bump=.4, bscale=14)
    SM = K.empty("sm", (1.05, .25, 0))
    K.prim("uv_sphere", "sm", sm, SM, loc=(0, 0, .30), scale=(.42, .40, .36), segments=50, ring_count=30)
    K.prim("uv_sphere", "sm", sm, SM, loc=(0, 0, .82), scale=(.30, .29, .27), segments=44, ring_count=28)
    HD = K.empty("hd", (0, 0, 1.18), SM)
    K.prim("uv_sphere", "sm", sm, HD, scale=(.21, .20, .20), segments=40, ring_count=26)
    K.prim("cone", "sm", K.pbr("crt", (1, .38, .02), .5), HD, loc=(0, -.28, -.01), rot=(PI / 2, 0, 0), radius1=.035, radius2=.004, depth=.20, vertices=20)
    for s in (-1, 1):
        K.prim("uv_sphere", "sm", K.pbr("5k", (.012, .012, .02), .3, coat=.6), HD, loc=(s * .075, -.18, .06), radius=.022, segments=14, ring_count=10)
        K.tube("sm", [(s * .27, 0, .88), (s * .50, -.05, 1.05), (s * .66, -.05, 1.25)], .016, K.pbr("twg", (.22, .09, .03), .8), SM)
    for i in range(3):
        K.prim("uv_sphere", "sm", K.pbr("5k", (.012, .012, .02), .3, coat=.6), SM, loc=(0, -.28, .72 + .10 * i), radius=.022, segments=14, ring_count=10)
    K.prim("torus", "sm", K.pbr("wsc", R.RED, .6), SM, loc=(0, 0, 1.03), scale=(1, 1, .9), major_radius=.17, minor_radius=.045, major_segments=40)
    b = R.burghi()

    def anim(t, lt, u):
        mv(t)
        w = math.sin(lt * 9)
        place(b, -.35, .0, .07 + .12 * abs(math.sin(lt * 6)), .35 * math.sin(lt * 2.6))
        C.act(t, T.amp(t, "B"), look=(.4 * math.sin(lt * 3), .7), wide=1., brow=1., yaw=.3 * math.sin(lt * 2.6), nod=-.16, arms=(2.5 + .2 * w, 2.5 - .2 * w), blink=lt - 1.2)
        HD.rotation_euler = (0, .12 * math.sin(lt * 5), .3 * math.sin(lt * 1.8))
        cam((lerp(1.6, -.2, ease(u)), lerp(-3.0, -3.7, u), lerp(.55, 1.15, u)), (lerp(.2, .1, u), .1, lerp(.85, .92, u)), 25, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_rain(S, T):
    """November 2013: rain, then snow. One picture, two weathers: from the left it pours on Ziad's umbrella, then the drops slow down, turn white and sail; the umbrella gets a hat."""
    R.lake("storm", seed=171)
    q = random.Random(2)
    n = 500
    A0 = np.array([(q.uniform(-3, 3), q.uniform(-1.6, 4), q.random(), q.uniform(.8, 1.2)) for _ in range(n)])
    m = K.pbr("rai", (.70, .92, .86), .1, coat=1., emit=(.5, .8, .74), es=.35)
    RA = K.mesh("ra", [(0, 0, -9)] * (4 * n), [(4 * i, 4 * i + 1, 4 * i + 3, 4 * i + 2) for i in range(n)], m, None, smooth=False)
    mv = snow(700, 5)
    SH = sheet()
    z = R.ziad((-.35, .0, 0), .25)
    U = K.empty("um", (0, 0, 0))
    K.tube("um", [(0, 0, 0), (0, 0, .5), (0, 0, 1.05)], .013, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), U)
    nn = 8
    prof = [(.0, 1.05), (.25, 1.01), (.48, .90), (.64, .74)]
    o = K.mesh("um", [(r * math.cos(PI * i / nn), r * math.sin(PI * i / nn), z_) for r, z_ in prof for i in range(2 * nn)], [(j * 2 * nn + i, j * 2 * nn + (i + 1) % (2 * nn), (j + 1) * 2 * nn + (i + 1) % (2 * nn), (j + 1) * 2 * nn + i) for j in range(3) for i in range(2 * nn)], K.pbr("umr", R.RED, .5, coat=.3), U)
    o.data.materials.append(K.pbr("umy", (1, .62, .10), .5, coat=.3))
    for p in o.data.polygons:
        p.material_index = (p.index % (2 * nn)) // 2 % 2
    o.modifiers.new("t", "SOLIDIFY").thickness = .008
    CP = K.prim("uv_sphere", "cp", K.pbr("snw2", (1, .92, .78), .9, bump=.4, bscale=14), U, loc=(0, 0, .97), scale=(.42, .42, .13), segments=50, ring_count=20)
    d = T.we(1) - T.w(1) + .3
    ch = d * .72

    def anim(t, lt, u):
        k = seg(lt, ch - .2, ch + .25)
        a = A0
        s = (a[:, 2] + lt * 2.4 * a[:, 3]) % 1
        z0 = 3.6 * (1 - s)
        dx = np.hypot(a[:, 0] + .15, a[:, 1] + .2)
        hide = (dx < .66) & (z0 < 1.95)
        L_ = .16 * (1 - k)
        P = np.stack([np.stack([a[:, 0] + e * .005 + g * .02, a[:, 1], z0 + g * L_], 1) for g in (0, 1) for e in (-1, 1)], 1)
        P[hide | (k > .95)] = (0, 0, -9)
        RA.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        RA.data.update()
        mv(t, k)
        c = ease(seg(lt, ch + .1, d + .5))
        SH.location.z = -.06 + .06 * c
        CP.scale = (.42 * c + .001, .42 * c + .001, .13 * c + .001)
        hands(z, HANG, ((.20, -.36, 1.18, .0, 1.), (-.40, -.36, 1.16, .4, .6)), ease(seg(lt, 0, .3)))
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.19, -.40, 1.18))
        U.location, U.rotation_euler = h + Vector((-.02, .02, -.10)), (.03 * math.sin(lt * 3), .10 + .05 * math.sin(lt * 2.4), 0)
        K.face(z, brows=lerp(.1, .9, k), lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(.25, -.1, u), pitch=-.12 * k, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.4, .6, ease(u)), lerp(-3.3, -3.9, u), lerp(.6, 1.3, u)), (lerp(-.1, .0, u), .1, lerp(1.10, 1.18, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_lake(S, T):
    """The lake has become a lake! The whole sky lies on the ground; Lightning stands in it up to her ankles, mirrored; Burghi rolls through and draws a wave as long as the picture."""
    R.lake("winter", seed=172)
    o, mv = water()
    q = random.Random(4)
    ST = R.bolt(.32)
    ST.location, ST.rotation_euler.z = (.85, .15, 0), -.2
    for i in range(9):
        s = R.stone(q.uniform(.18, .34), seed=70 + i % 4, name="m%d" % (i % 4))
        s.location, s.rotation_euler.z = (q.uniform(-5, 6), 2.2 + 1.1 * i, 0), q.uniform(-.5, .5)
    b = R.burghi()
    DR = W.Dots(120, (.70, .95, .88), .5, "dr")
    A0 = np.array([(q.random(), q.uniform(-1, 1), q.uniform(.5, 1.6), q.choice((.010, .016, .024))) for _ in range(120)])

    def anim(t, lt, u):
        mv(t, 1.3)
        x = lerp(-2.4, -.45, ease(seg(lt, 0, 1.5)))
        v = 1 - seg(lt, 1.0, 1.5)
        place(b, x, -.05, .01, lerp(1.1, .30, seg(lt, 1.1, 1.6)))
        C.act(t, T.amp(t, "B"), look=(.4, -.3), wide=1., brow=1., yaw=.2, arms=(2.4 + .2 * math.sin(lt * 9), 2.4), blink=lt - 1.3)
        a = A0
        s = (a[:, 0] + lt * 1.9) % 1
        DR.set(np.stack([x - .15 - .9 * s * a[:, 2], -.05 + .55 * s * a[:, 1], .04 + 1.5 * s * (1 - s) * a[:, 2]], 1), a[:, 3] * v + .0001)
        cam((lerp(-1.3, .6, ease(u)), lerp(-3.2, -3.9, u), lerp(.40, .95, u)), (lerp(-.4, .10, u), .2, lerp(.72, .84, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_seven(S, T):
    """Its depth: seven centimetres. A diver with helmet, flippers and rope climbs down a ladder... and stands there, the water does not reach over his flippers. Beside him a ruler with a seven."""
    R.lake("winter", seed=173)
    o, mv = water(.07)
    b = R.burghi(cap=False)
    B = bpy.data.objects["b_head"]
    cu, gl = K.pbr("cop", (.95, .36, .12), .2, 1.), K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.10)
    K.prim("uv_sphere", "hm", gl, B, loc=(0, 0, .22), scale=(.40, .40, .40), segments=60, ring_count=36)
    K.prim("torus", "hm", cu, B, loc=(0, 0, -.10), major_radius=.24, minor_radius=.05, major_segments=60)
    K.prim("torus", "hm", cu, B, loc=(0, -.36, .24), rot=(PI / 2, 0, 0), major_radius=.23, minor_radius=.030, major_segments=60)
    BO = K.empty("bo", (1.45, .55, 0))                                                   # a small boat with the ladder
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    n = 24
    prof = []
    for j, (w, z_) in enumerate(((.0, .02), (.30, .05), (.46, .22), (.52, .46))):
        prof.append([((.98 + .10 * (j / 3)) * (2 * i / (n - 1) - 1), w * math.sqrt(max(0, 1 - abs(2 * i / (n - 1) - 1) ** 2.6)), z_ + .10 * (2 * i / (n - 1) - 1) ** 2 * (j / 3)) for i in range(n)])
    v = [p for r in prof for p in r] + [(x, -y, z_) for r in prof for x, y, z_ in r]
    f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(3) for i in range(n - 1)]
    f += [tuple(4 * n + q for q in reversed(c)) for c in f]
    K.mesh("bo", v, f, K.pbr("boa", (.02, .30, .22), .35, coat=.8), BO).modifiers.new("t", "SOLIDIFY").thickness = .03
    K.prim("cube", "bo", wd, BO, loc=(0, 0, .34), scale=(.11, .46, .02), size=2, bevel=.01)
    LD = K.empty("ld", (.62, .20, 0))
    for y in (-.12, .12):
        K.tube("ld", [(0, y, 0), (.10, y, .4), (.22, y, .85)], .018, K.pbr("5s", (.75, .78, .80), .15, 1.), LD)
    for i in range(4):
        K.tube("ld", [(.03 + .055 * i, -.12, .12 + .20 * i), (.03 + .055 * i, .12, .12 + .20 * i)], .014, K.pbr("5s", (.75, .78, .80), .15, 1.), LD)
    RL = K.empty("rl", (-.95, -.35, 0))                                                   # the ruler
    K.prim("cube", "rl", K.pbr("rlr", R.YEL, .5, coat=.4), RL, loc=(0, 0, .45), scale=(.11, .014, .45), size=2, bevel=.006)
    for i in range(1, 26):
        w = .05 if i % 5 == 0 else .028
        K.prim("cube", "rl", K.pbr("ink", (.05, .02, .01), .5), RL, loc=(.11 - w, -.016, i * .0345), scale=(w, .003, .0028), size=2)
    AW = K.empty("aw", (-.95, -.40, .07))
    K.prim("cone", "aw", K.pbr("bbn", (.70, .03, .01), .4), AW, loc=(-.20, 0, 0), rot=(0, PI / 2, 0), radius1=.055, radius2=0, depth=.12, vertices=24)
    N = V.digits(R.ar(7), K.pbr("bbn", (.70, .03, .01), .4), .62, .02, .006, None, (0, 0, -9))
    z = R.ziad((-1.75, .30, 0), .70)
    FL = [K.prim("uv_sphere", "fl", K.pbr("flp", (1, .52, .03), .4, coat=.5), None, segments=24, ring_count=12) for _ in range(2)]

    def anim(t, lt, u):
        mv(t, .8)
        BO.rotation_euler = (.03 * math.sin(lt * 1.7), .02 * math.sin(lt * 1.3), .25)
        k = ease(seg(lt, .05, .9))
        x, zz = lerp(.62, .10, k), .42 * (1 - k) + .05 * abs(math.sin(lt * 10)) * (k < 1)
        place(b, x, -.05, zz, .1)
        for s, o_ in zip((-1, 1), FL):
            o_.location, o_.scale, o_.rotation_euler = (x + s * .13, -.20, zz + .075), (.085, .20, .022), (0, 0, s * .25)
        C.act(t, 0, look=(-.1, lerp(.0, -.8, seg(lt, .9, 1.2))), wide=lerp(.4, .9, k), brow=lerp(-.4, .8, seg(lt, 1.0, 1.3)), yaw=0, nod=.16 * seg(lt, .9, 1.2), arms=(.7, .7), blink=lt - 1.6)
        p = ease(seg(lt, .9, 1.15))
        N.location, N.scale, N.rotation_euler = (-.95, -.45, 1.02) if p > 0 else (0, 0, -9), (max(.001, p),) * 3, (PI / 2, 0, .05 * math.sin(lt * 3))
        AW.scale = (max(.001, p),) * 3
        hands(z, HANG, ((.42, -.44, 1.0, .0, 1.1), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.6, lids=.2, jaw=T.amp(t, "Z"), yaw=.40, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(1.5, -.1, ease(u)), lerp(-3.0, -3.6, u), lerp(.35, .95, u)), (lerp(.1, -.05, u), .1, lerp(.72, .78, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_sail(S, T):
    """At last, a sea I cannot drown in! He lies on his back on a rubber tyre, sun glasses, and a duck."""
    R.lake("winter", seed=174)
    o, mv = water(.03)
    b = R.burghi(cap=False)
    PV = K.empty("pv", (0, 0, 0))
    b.parent = PV
    TY = K.empty("ty", (0, 0, 0), PV)
    K.prim("torus", "ty", K.pbr("5k", (.012, .012, .02), .3, coat=.6), TY, major_radius=.46, minor_radius=.16, major_segments=80, minor_segments=30)
    K.prim("torus", "ty", K.pbr("cup", R.RED, .3, coat=.8), TY, loc=(0, 0, .10), major_radius=.46, minor_radius=.09, major_segments=80)
    HD = bpy.data.objects["b_head"]
    for s in (-1, 1):
        K.prim("cylinder", "sg", K.pbr("5k", (.012, .012, .02), .3, coat=.6), HD, loc=(s * .125, -.345, .28), rot=(PI / 2, 0, 0), scale=(1.1, .85, 1), radius=.115, depth=.03, vertices=44, bevel=.01)
    K.tube("sg", [(-.03, -.35, .30), (.03, -.35, .30)], .012, K.pbr("5k", (.012, .012, .02), .3, coat=.6), HD)
    DK = K.empty("dk", (0, 0, 0))
    dy = K.pbr("dky", (1, .62, .03), .3, coat=.8)
    K.prim("uv_sphere", "dk", dy, DK, loc=(0, 0, .10), scale=(.17, .13, .11), segments=36, ring_count=22)
    K.prim("uv_sphere", "dk", dy, DK, loc=(-.11, 0, .27), radius=.095, segments=30, ring_count=20)
    K.prim("cone", "dk", K.pbr("crt", (1, .38, .02), .5), DK, loc=(-.22, 0, .26), rot=(0, -PI / 2, 0), scale=(.6, 1, 1), radius1=.045, radius2=.015, depth=.09, vertices=20)
    for s in (-1, 1):
        K.prim("uv_sphere", "dk", K.pbr("5k", (.012, .012, .02), .3, coat=.6), DK, loc=(-.17, s * .055, .30), radius=.015, segments=12, ring_count=8)

    def anim(t, lt, u):
        mv(t, 1.6)
        w = math.sin(lt * 2.1)
        PV.location = (lerp(-.45, .25, u), .0, .12 + .03 * w)
        PV.rotation_euler = (.05 * w, .06 * math.cos(lt * 1.8), .25 * math.sin(lt * .9))
        b.location, b.rotation_euler = (.02, .16, -.02), (-.80, 0, .0)
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=.2, brow=.6, yaw=.1 * math.sin(lt * 2), nod=.55, arms=(2.2, 2.5 + .1 * w), blink=9)
        DK.location = (lerp(1.35, .85, u), -.35, .03 + .02 * math.sin(lt * 2.6))
        DK.rotation_euler = (.06 * w, .08 * math.sin(lt * 2.6), .3 * math.sin(lt))
        cam((lerp(-1.3, .3, ease(u)), lerp(-2.8, -3.2, u), lerp(.75, 1.45, u)), (lerp(-.2, .15, u), .1, lerp(.52, .50, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_freeze(S, T):
    """And in the night its face froze. Stars above, stars below; from the stone outwards ferns of ice grow over the black water, and where they pass the stars become soft."""
    R.lake("night", seed=175, key=.35)
    o, mv = water(.03, col=(.006, .020, .032))
    G = [crystals(1, 30, (.40, .10), 1.9), crystals(4, 24, (-1.5, 1.3), 1.5), crystals(7, 24, (2.1, 1.9), 1.5), crystals(9, 20, (-.9, -.9), 1.0)]
    ST = R.bolt(.32)
    ST.location, ST.rotation_euler.z = (.40, .10, 0), -.15
    K.light("AREA", (-1.5, 2.5, 3.0), 60, (.45, 1, .90), 2., (.3, 0, 0)).visible_glossy = False
    q = random.Random(3)
    SK = W.Dots(70, (1, .88, .62), 4., "sk")
    A0 = [(q.uniform(-7, 7), q.uniform(-1, 9), q.choice((.006, .009, .013))) for _ in range(70)]
    SK.set([(x, y, .032) for x, y, r in A0], [r for x, y, r in A0])

    def anim(t, lt, u):
        mv(t, .5 * (1 - seg(lt, .3, 1.5)))
        for i, g in enumerate(G):
            g(seg(lt, .15 + .18 * i, (.55 + .1 * i) * T.we(5) - .55 * T.w(5) + .8 - .1 * i * T.w(5)))
        cam((lerp(-1.1, .8, ease(u)), lerp(-3.3, -2.7, u), lerp(1.9, .95, ease(u))), (lerp(-.1, .25, u), .3, lerp(.10, .35, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def pane(R_=1.2, h=.02, seed=1, name="pan", a=.50):
    """A thin plate of ice with a broken edge. Origin in the middle, lies flat."""
    q = random.Random(seed)
    n = 15
    P = [(R_ * q.uniform(.78, 1.12) * math.cos(2 * PI * i / n), R_ * q.uniform(.72, 1.05) * .75 * math.sin(2 * PI * i / n)) for i in range(n)]
    m = K.pbr("ipa%.2f" % a, (.50, .95, .86), .04, coat=1., alpha=a, emit=(.20, .60, .52), es=.10)
    v = [(x, y, z_) for z_ in (0, h) for x, y in P]
    return K.mesh(name, v, [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, None, smooth=False)


def s_hear(S, T):
    """I hear something. As if somebody walks on glass. He lies with his ear horn on the ice; behind him a crack runs through the picture, thin and golden, and nobody is there."""
    R.lake("night", seed=176, key=.6)
    o, mv = water(.03, rough=.18, col=(.05, .16, .17))
    b = R.burghi()
    HN = V.lathe("hn", [(.03, 0), (.03, .10), (.05, .24), (.12, .38), (.13, .385), (.115, .37), (.04, .24), (.02, .10)], K.pbr("gol", (1, .66, .22), .22, 1.), None, n=50)
    q = random.Random(5)
    p, P = Vector((-4.2, 3.4, .036)), []
    while p.x < 4.5:
        P.append(p.copy())
        p = p + Vector((q.uniform(.18, .45), q.uniform(-.34, .24) - .06, 0))
    m = K.pbr("crk", (1, .84, .48), .4, emit=(1, .66, .24), es=2.4)
    SG = []
    for i, (a, c) in enumerate(zip(P, P[1:])):
        SG.append((K.tube("ck", [a, (a + c) / 2, c], .010, m), i / len(P)))
        if i % 3 == 1:
            d = Vector((q.uniform(.1, .4), q.choice((-1, 1)) * q.uniform(.2, .5), 0))
            SG.append((K.tube("ck", [a, a + d * .5, a + d], .006, m), (i + 1.5) / len(P)))
    NT = [K.prim("torus", "nt", K.pbr("rng", (1, .74, .30), .6, alpha=.5, emit=(1, .6, .2), es=.4), None, major_radius=1, minor_radius=.03, major_segments=50) for _ in range(3)]
    d = T.we(6) - T.w(6)

    def anim(t, lt, u):
        mv(t, 0)
        place(b, -.25, -.10, .0, .20)
        b.rotation_euler.y = .42 + .02 * math.sin(lt * 2)
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 1.6), .1), wide=lerp(.3, 1., seg(lt, .8, 1.4)), brow=lerp(.1, .8, seg(lt, .8, 1.4)), yaw=.15, tilt=.34, arms=(.7, 1.0), blink=lt - .6)
        bpy.context.view_layer.update()
        e = bpy.data.objects["b_head"].matrix_world @ Vector((.36, -.04, .20))
        HN.location = Vector((e.x + .06, e.y, .42))
        HN.rotation_euler = (PI, -.18, 0)
        k = seg(lt, d * .45, d + .1)
        for o_, s in SG:
            o_.hide_render = s > k
        for i, r in enumerate(NT):
            f = (lt * .9 + i / 3) % 1
            r.location, r.scale = (HN.location.x + .08, HN.location.y, .05), ((.08 + .55 * f) * 1, .08 + .55 * f, (.2 * (1 - f)))
        cam((lerp(1.3, -.3, ease(u)), lerp(-2.7, -3.2, u), lerp(.40, .95, u)), (lerp(.0, .05, u), .2, lerp(.72, .74, u)), 25, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_fourth(S, T):
    """This is the fourth suspect; and thinner than anybody thought. Ziad lifts it out of the water with two fingers: a pane as big as a door; through it we see his face, and the moon."""
    R.lake("night", seed=177, key=.85)
    o, mv = water(.03, rough=.10, col=(.02, .08, .10))
    PN = pane(.72, .012, 3, "pan", .34)
    PV = K.empty("pv", (0, 0, 0))
    PN.parent = PV
    PN.rotation_euler, PN.location = (PI / 2, 0, 0), (0, 0, .50)
    PN.scale = (.75, 1.0, 1)
    z = R.ziad((-.10, .15, 0), .10)
    K.prim("uv_sphere", "mo", K.pbr("moo", (1, .86, .58), .8, emit=(1, .78, .42), es=1.6), None, loc=(5.5, 30, 12.5), radius=1.5, segments=40, ring_count=26)
    DR = W.Dots(40, (.70, 1, .92), .5, "dr")
    q = random.Random(2)
    A0 = np.array([(q.uniform(-.42, .42), q.random(), q.choice((.006, .009, .012))) for _ in range(40)])
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, .6)
        k = ease(seg(lt, .2, 1.1))
        h = lerp(.42, .92, k)
        hands(z, HANG, ((.36, -.52, h + .22, .2, .6), (-.36, -.52, h + .22, .2, .6)), 1)
        z.rotation_euler.x = .30 * (1 - k)
        PV.location = (-.04, -.47, lerp(-.55, .55, k))
        PV.rotation_euler = (lerp(.9, .06, k), .02 * math.sin(lt * 3), .10 + .10 * math.sin(lt * 1.4))
        a = A0
        s = (a[:, 1] + lt * 1.1) % 1
        DR.set(np.stack([a[:, 0] - .04, np.full(40, -.50), .58 * (1 - s * s) + .02], 1), a[:, 2] * seg(lt, .7, 1.) * (1 - .6 * u) + .0001)
        K.face(z, brows=lerp(.1, .6, k), lids=.15, jaw=T.amp(t, "Z"), yaw=.05, pitch=.05, blink=lt - 1.7)
        S3.wear(z)
        place(b, 1.35, .10, 0, -.65)
        C.act(t, 0, look=(-.7, 0), wide=1., brow=.9, yaw=-.2, nod=.02, arms=(1.4, 1.4), blink=lt - 2.)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.2, -3.0, u), lerp(.6, 1.2, u)), (lerp(.0, .22, u), .0, lerp(1.0, 1.10, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_thickq(S, T):
    """How thick is it? He measures with a gigantic pair of tongs, and it slips through."""
    R.lake("night", seed=178, key=.9)
    o, mv = water(.03, rough=.10, col=(.02, .08, .10))
    PN = pane(.62, .012, 5, "pan", .42)
    PN.rotation_euler = (PI / 2, 0, -.9)
    b = R.burghi()
    CA = K.empty("ca", (0, 0, 0))
    st = K.pbr("5s", (.75, .78, .80), .15, 1.)
    K.prim("cube", "ca", st, CA, loc=(-.15, 0, 0), scale=(.40, .02, .045), size=2, bevel=.008)
    for i in range(16):
        K.prim("cube", "ca", K.pbr("ink", (.05, .02, .01), .5), CA, loc=(-.50 + .045 * i, -.022, .012), scale=(.0025, .003, .026 if i % 4 else .036), size=2)
    K.prim("cone", "ca", st, CA, loc=(.22, 0, -.16), rot=(PI, 0, 0), scale=(1, .5, 1), radius1=.05, radius2=.008, depth=.32, vertices=4)
    SL = K.empty("sl", (0, 0, 0), CA)
    K.prim("cube", "sl", K.pbr("gol", (1, .66, .22), .22, 1.), SL, loc=(0, 0, 0), scale=(.07, .034, .06), size=2, bevel=.008)
    K.prim("cone", "sl", K.pbr("gol", (1, .66, .22), .22, 1.), SL, loc=(.02, 0, -.18), rot=(PI, 0, 0), scale=(1, .5, 1), radius1=.05, radius2=.008, depth=.28, vertices=4)

    def anim(t, lt, u):
        mv(t, .5)
        place(b, -.42, .0, 0, .45)
        C.act(t, T.amp(t, "B"), look=(.6, -.1), wide=.5, brow=lerp(-.7, .6, seg(lt, .7, 1.)), yaw=.25, nod=.06, arms=(1.0, 1.75), blink=lt - .5)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        CA.location = h + Vector((.18, -.05, .06))
        CA.rotation_euler = (0, .05 * math.sin(lt * 9), .15)
        SL.location.x = lerp(-.36, .16, ease(seg(lt, .1, .9)))
        PN.location = (h.x + .42, h.y + .02, .55 + .02 * math.sin(lt * 3))
        cam((lerp(1.2, -.1, ease(u)), lerp(-2.4, -2.5, u), lerp(.7, 1.2, u)), (lerp(.1, .08, u), .0, lerp(.92, .94, u)), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_pane(S, T):
    """Three millimetres to six, like the glass of a window! The pane stands in a window frame in the middle of the lake; a cat... no, a lizard breathes on it and draws a stone with its finger."""
    R.lake("night", seed=179, key=.9)
    o, mv = water(.03, rough=.10, col=(.02, .08, .10))
    F = K.empty("fr", (.65, .25, 0))
    wd = K.pbr("wfr", (.55, .24, .07), .5, coat=.4)
    for x in (-.62, 0, .62):
        K.prim("cube", "fr", wd, F, loc=(x, 0, .92), scale=(.045, .05, .80), size=2, bevel=.012)
    for z_ in (.14, .92, 1.70):
        K.prim("cube", "fr", wd, F, loc=(0, 0, z_), scale=(.665, .05, .045), size=2, bevel=.012)
    K.prim("cube", "fr", wd, F, loc=(0, -.08, .10), scale=(.74, .14, .03), size=2, bevel=.012)
    ic = K.pbr("ipa0.36", (.50, .95, .86), .04, coat=1., alpha=.36, emit=(.20, .60, .52), es=.10)
    PA = []
    for i, (x, z_) in enumerate(((-.31, .53), (.31, .53), (-.31, 1.31), (.31, 1.31))):
        E = K.empty("pa", (x, 0, z_), F)
        K.prim("cube", "pa", ic, E, scale=(.262, .006, .345), size=2)
        PA.append(E)
    fr = K.pbr("frs", (.75, 1, .92), .8, emit=(.5, .9, .8), es=.25)
    q = random.Random(4)
    for i in range(30):                                                                  # frost ferns in the corners
        cx, cz = q.choice((-.56, .56, -.05, .05)), q.choice((.19, .87, .97, 1.65))
        a = q.uniform(0, 2 * PI)
        L_ = q.uniform(.08, .20)
        dx = -1 if cx in (.56, -.05) else 1
        dz = 1 if cz in (.19, .97) else -1
        K.tube("ff", [(cx, -.008, cz), (cx + dx * L_ * .5 * abs(math.cos(a)), -.008, cz + dz * L_ * .5 * abs(math.sin(a))), (cx + dx * L_ * abs(math.cos(a + .2)), -.008, cz + dz * L_ * abs(math.sin(a + .2)))], .004, fr, F, [1, .8, .2])
    z = R.ziad((-1.05, .05, 0), .60)
    b = R.burghi()
    G = [K.empty("gg", (0, 0, 0)) for _ in range(2)]
    for E, n in zip(G, (3, 6)):
        V.digits(R.ar(n), K.pbr("cnt", (1, .52, .02), .3, coat=.6, emit=(1, .35, .01), es=.4), .62, .03, .010, E)
    ts = [w["t0"] - T.w(9) + .3 for w in T.lines[9]["words"]]
    t1, t2 = ts[1] if len(ts) > 1 else .5, ts[min(len(ts) - 1, 4)]

    def anim(t, lt, u):
        mv(t, .5)
        for i, E in enumerate(PA):
            k = ease(seg(lt, .05 + .13 * i, .40 + .13 * i))
            E.location.y = -1.2 * (1 - k)
            E.scale = (max(.001, k),) * 3
        for E, a, x in ((G[0], t1, .34), (G[1], t2, .96)):
            v = lt - a
            s = (1 + .8 * math.exp(-10 * max(0, v))) if v > 0 else .001
            E.location, E.scale = (x, .02, 1.12), (s,) * 3
            E.rotation_euler.z = .10 * math.sin(lt * 3)
        hands(z, HANG, ((.44, -.40, 1.22, .0, 1.), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.6, lids=.12, jaw=T.amp(t, "Z"), yaw=.42, blink=lt - 2.1)
        S3.wear(z)
        place(b, .95, 1.05, 0, -.15)
        C.act(t, 0, look=(-.2, .1), wide=.9, brow=.6, yaw=-.1 + .2 * math.sin(lt * 1.6), arms=(1.2, 1.2), blink=lt - 1.3)
        cam((lerp(1.5, -.1, ease(u)), lerp(-3.1, -3.7, u), lerp(.6, 1.25, u)), (lerp(.2, .08, u), .1, lerp(.95, 1.02, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_finger(S, T):
    """This pushes a stone?! I break it with one finger! He pokes it: it rings, then a star of cracks; it falls apart into ten pieces of glass, and he holds the finger that has stayed in the air."""
    R.lake("night", seed=180, key=.95)
    o, mv = water(.03, rough=.10, col=(.02, .08, .10))
    q = random.Random(7)
    PT = [(0, 0)] + [(.55 * q.uniform(.85, 1.1) * math.cos(2 * PI * i / 11), .60 * q.uniform(.85, 1.1) * math.sin(2 * PI * i / 11)) for i in range(11)]
    ic = K.pbr("ipa0.42", (.50, .95, .86), .04, coat=1., alpha=.42, emit=(.20, .60, .52), es=.10)
    SH = []
    for i in range(11):
        a, c = PT[1 + i], PT[1 + (i + 1) % 11]
        g = ((a[0] + c[0]) / 3, (a[1] + c[1]) / 3)
        E = K.empty("sh", (0, 0, 0))
        v = [(x - g[0], y, z_ - g[1]) for y in (0, .012) for x, z_ in (PT[0], a, c)]
        K.mesh("sh", v, [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], ic, E, smooth=False)
        SH.append((E, g, q.uniform(-3, 3), q.uniform(-3, 3), q.uniform(-.9, .3)))
    m = K.pbr("crk", (1, .84, .48), .4, emit=(1, .66, .24), es=2.4)
    b = R.burghi()
    ts = [w["t0"] - T.w(10) + .3 for w in T.lines[10]["words"]]
    hit = ts[-1] + .10
    BASE = Vector((.55, -.28, .98))

    def anim(t, lt, u):
        mv(t, .6)
        place(b, -.45, .0, .0, .55)
        k = ease(seg(lt, hit - .25, hit))
        C.act(t, T.amp(t, "B"), look=(.6, .0), wide=lerp(.6, 1., k), brow=lerp(-.7, .9, seg(lt, hit, hit + .1)), yaw=.25, arms=(.6, 1.45 + .12 * k + .2 * math.sin(lt * 8) * (lt < hit - .3)), blink=lt - .8)
        v = max(0, lt - hit)
        for E, g, wx, wy, vy in SH:
            f = max(0, v - .12)
            zz = BASE.z + g[1] + 1.2 * f * (g[1] + .2) - 4.6 * f * f
            fl = zz < .05
            E.location = (BASE.x + g[0] * (1 + 1.6 * min(f, .5)), BASE.y + vy * min(f, .5), max(.045, zz))
            E.rotation_euler = (PI / 2, 0, wy) if fl else (wx * f, wy * f, 0)
        cam((lerp(1.3, .0, ease(u)), lerp(-2.6, -3.0, u), lerp(.6, 1.05, u)), (lerp(.1, .05, u), .0, lerp(.92, .84, u)), 25, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_tomorrow(S, T):
    """Tomorrow, when the Sun rises. From very high: the whole lake a pane of glass with the stars under it, all the stones in a row at the start line, two small figures with a lantern, and the first thin gold on the mountains."""
    R.lake("night", seed=181, key=.5)
    o, mv = water(.03, rough=.06, col=(.012, .06, .075))
    q = random.Random(8)
    for i in range(11):
        s = R.bolt(.26) if i == 5 else R.stone(q.uniform(.18, .28), seed=80 + i % 4, name="t%d" % (i % 4))
        s.location, s.rotation_euler.z = (-2.6 + .52 * i, .55 + .10 * math.sin(i * 2.1), 0), q.uniform(-.3, .3)
    crystals(3, 26, (0, 1.6), 2.2)(1)
    crystals(5, 26, (-2.6, 2.4), 2.2)(1)
    crystals(6, 26, (2.8, 2.6), 2.2)(1)
    z = R.ziad((-.45, -.75, 0), 2.75)
    b = R.burghi()
    K.light("POINT", (.02, -.75, .75), 34, (1, .62, .24), .06)
    K.prim("uv_sphere", "la", K.pbr("lnf", (1, .8, .4), .5, emit=(1, .60, .18), es=9.), None, loc=(.02, -.72, .62), scale=(.05, .05, .07), segments=20, ring_count=14)
    K.prim("cylinder", "la", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(.02, -.72, .52), radius=.07, depth=.04, vertices=30, bevel=.01)
    K.tube("la", [(.02, -.72, 0), (.02, -.72, .5)], .014, K.pbr("dwd", (.42, .17, .05), .45, coat=.4))
    SU = K.light("AREA", (2, 25, 4.5), 10, (1, .56, .16), 7., (0, 0, .5))
    SU.visible_glossy = False
    DW = K.prim("uv_sphere", "dw", K.pbr("dwn", (1, .60, .18), .6, emit=(1, .50, .12), es=3.), None, loc=(3.6, 33, .3), scale=(2.3, .1, 2.3), segments=40, ring_count=24)

    def anim(t, lt, u):
        mv(t, 0)
        k = ease(seg(lt, .4, 2.6))
        SU.data.energy = 10 + 5200 * k
        DW.location.z = lerp(1.5, 7.2, k)
        hands(z, HANG, ((.30, -.38, 1.10, .1, .8), (-.42, -.30, 1.05, .0, 1.)), ease(seg(lt, .3, .9)))
        K.face(z, brows=.3, lids=.2, jaw=T.amp(t, "Z"), yaw=lerp(-.5, .0, u), blink=9)
        S3.wear(z)
        place(b, .55, -.75, 0, 2.9)
        C.act(t, 0, look=(0, .1), wide=.6, brow=.2, yaw=.1, arms=(.4, .4), blink=9)
        cam((lerp(-.9, .3, ease(u)), lerp(-3.8, -5.2, u), lerp(1.2, 2.5, ease(u))), (lerp(-.1, .1, u), 1.0, lerp(1.0, .95, u)), 23, roll=lerp(-.05, .03, u))
        return {}
    return anim
