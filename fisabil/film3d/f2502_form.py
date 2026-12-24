"""FILM 25, scene 2: form number one. Colour, weight, handle; the office scale meets thirteen suns."""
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
SOURCES = [(1, 1, "Scientific American"), (4, 4, "Columbia University"), (6, 6, "Columbia University")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_stairs)), dict(t0=w(0) - .3, f=live(s_form)), dict(t0=w(1) - .3, f=live(s_yellow)), dict(t0=w(2) - .3, f=live(s_seventy)), dict(t0=w(3) - .3, f=live(s_weight)), dict(t0=w(4) - .3, f=live(s_thirteen)), dict(t0=e(4) + .1, f=live(s_break)),
            dict(t0=w(5) - .3, f=live(s_heavy)), dict(t0=w(6) - .3, f=live(s_wind)), dict(t0=w(7) - .3, f=live(s_diet)), dict(t0=w(8) - .3, f=live(s_giants)), dict(t0=w(9) - .3, f=live(s_handle)), dict(t0=w(10) - .3, f=live(s_nobag)), dict(t0=w(11) - .3, f=live(s_wall))]


def s_stairs(S, T):
    """The form unrolls: a paper band jumps down a stair of open drawers, step by step, past our nose, and on, and on."""
    O.back(3.0, seed=2, w=12)
    D_ = []
    for i in range(8):
        d = O.Drawer((-2.1 + .60 * i, 2.75 - .30 * i, 2.35 - .30 * i), .58, .30, .5, None, i % 2)
        d.set(1.0)
        D_.append(d)
    F = O.Form(.36, 120)
    R_ = K.prim("cylinder", "rol", O.PAPER(), None, rot=(0, PI / 2, 0), radius=.07, depth=.36, vertices=40)

    def way(s):
        """down the steps: s in 0..8 steps."""
        i = int(min(7.999, s))
        f = s - i
        p = Vector((-2.1 + .60 * i, 2.22 - .30 * i, 2.52 - .30 * i))
        h = .14 * math.sin(PI * min(1, f * 1.15))
        return p + Vector((.60 * f, -.30 * f, -.30 * f * f + h))

    def anim(t, lt, u):
        s = 8 * u ** .8
        F.set(lambda x: way(max(0, s * x)), up=1)
        R_.location = way(s)
        R_.rotation_euler.x = 9 * lt
        p = way(max(0, s - .4))
        cam((p.x + .9, p.y - 1.75, p.z + .35), (p.x + .05, p.y, p.z - .02), 24, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_form(S, T):
    """We fill in the form first. Its colour? Burghi with the pencil on the paper band that hangs from the counter to the floor and out of the picture."""
    O.office(seed=3)
    O.counter((0, .30, 0), 1.7, bell=False)
    F = O.Form(.44, 70)
    b = O.burghi()
    PN = bpy.data.objects["bpen"]
    PN.parent = None

    def anim(t, lt, u):
        def P(x):
            if x < .30:
                return (.10, lerp(.52, .02, x / .30), .832)
            if x < .34:
                a = (x - .30) / .04 * PI / 2
                return (.10, .02 - .05 * math.sin(a), .832 - .05 * (1 - math.cos(a)))
            if x < .80:
                return (.10, -.03 - .05 * math.sin((x - .34) * 9), lerp(.782, .03, (x - .34) / .46))
            return (.10, lerp(-.05, -1.4, (x - .80) / .20), .02 + .06 * abs(math.sin((x - .8) * 40)))
        F.set(P, up=1)
        bu(T, t, lt, b, .02, .84, .10, z=.16, look=(-.1, -.4) if u < .6 else (-.5, .3), wide=.4, brow=.6, tilt=.08 * math.sin(3 * lt), nod=.12, arms=(1.1, 1.45 + .1 * math.sin(16 * lt)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        PN.location = O.claw(1) + Vector((-.02, -.05, .04))
        PN.rotation_euler = (2.6, .3 + .15 * math.sin(16 * lt), 0)
        cam((lerp(-.75, -.35, ease(u)), lerp(-1.75, -1.45, u), lerp(1.45, 1.35, u)), (.05, .4, lerp(.95, 1.05, u)), 22, roll=lerp(.06, -.03, u))
        return {}
    return anim


def s_yellow(S, T):
    """Yellow, and warm. The star's portrait in close-up: gold cells, a calm face, it blinks slowly; it is a picture in the air over Ziad's hand."""
    O.back(3.2, seed=6, k=.7)
    SR = O.Star((.52, .35, 1.42), .33, es=1.2)
    K.light("POINT", (.45, -.05, 1.45), 14, (1, .6, .2), .2)
    z = O.ziad()

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.28, .55, 0), (0, 0, .25)
        SR.E.location.z = 1.40 + .03 * math.sin(2 * t)
        SR.set(t, (-.4, .1), 0, .25, lt - .7, 1, 1, yaw=-.25)
        zi(T, t, z, (.44, -.42, 1.03, -.6, 1.3), None, ease(seg(lt, 0, .3)), yaw=.35, brows=.3, blink=lt - 1.0)
        cam((lerp(.35, .05, u), lerp(-1.30, -1.50, u), 1.40), (.12, .4, 1.36), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_seventy(S, T):
    """We have seventy yellow things! Is it a banana? One wide drawer opens: bananas, a duck, a boot, a lemon, a bell, all yellow; he holds the banana to his ear like a telephone."""
    O.back(2.6, seed=9)
    d = O.Drawer((.15, 1.55, .78), 1.9, .5, 1.0, None, 1)
    ye = mat("o_y1", (.88, .58, .035), .45, coat=.5, sss=.1)
    y2 = mat("o_y2", (.80, .42, .03), .6, bump=.4, bscale=14)
    q = random.Random(4)
    B = d.B
    for i in range(16):
        p = (q.uniform(-.85, .85), q.uniform(.15, .85), q.uniform(.16, .26))
        k = i % 4
        if k == 0:
            K.prim("uv_sphere", "ye", ye, B, loc=p, scale=(.11, .085, .085), segments=30, ring_count=20)
        elif k == 1:
            K.prim("uv_sphere", "ye", y2, B, loc=p, radius=.12, segments=36, ring_count=22)
        elif k == 2:
            a = q.uniform(0, 3)
            K.tube("ye", [(p[0] + .16 * math.cos(a) * s, p[1] + .16 * math.sin(a) * s, p[2] + .10 * (1 - abs(s))) for s in (-1, -.5, 0, .5, 1)], .034, ye, B, [.4, 1, 1.1, 1, .35])
        else:
            K.prim("cylinder", "ye", ye, B, loc=p, rot=(q.uniform(-.6, .6), .3, 0), radius=.06, depth=.22, vertices=30, bevel=.02)
    E = K.empty("duk", (-.45, .32, .30), B)
    K.prim("uv_sphere", "du", ye, E, scale=(.12, .16, .10), segments=36, ring_count=22)
    K.prim("uv_sphere", "du", ye, E, loc=(0, -.09, .15), radius=.085, segments=34, ring_count=20)
    K.prim("uv_sphere", "du", mat("o_or", (.85, .22, .02), .4), E, loc=(0, -.185, .14), scale=(.04, .05, .015), segments=24, ring_count=14)
    for s in (-1, 1):
        K.prim("uv_sphere", "du", O.INK(), E, loc=(s * .045, -.155, .18), radius=.013, segments=14, ring_count=10)
    b = O.burghi()
    BA = K.empty("ban", (0, 0, 0))
    K.tube("ye", [(0, -.03, -.17), (0, .02, -.09), (0, .04, 0), (0, .02, .09), (0, -.03, .17)], .036, ye, BA, [.35, 1, 1.15, 1, .35])

    def anim(t, lt, u):
        d.set(ease(seg(lt, 0, .3)) - .02 * math.sin(18 * lt) * math.exp(-4 * lt))
        E.location.z = .30 + .10 * abs(math.sin(5 * lt)) * math.exp(-1.5 * lt)
        bu(T, t, lt, b, .70, 1.0, -.35, z=.24, look=(-.4, -.1), wide=.7, brow=1, tilt=.12 * math.sin(4 * lt), arms=(1.2, 2.55), blink=lt - 1.1)
        bpy.context.view_layer.update()
        BA.location, BA.rotation_euler = O.claw(1) + Vector((-.03, -.05, .06)), (.1, .25, .4)
        cam((lerp(-.55, -.15, ease(u)), lerp(-1.55, -1.35, u), lerp(1.75, 1.50, u)), (.12, .8, .98), 20, roll=lerp(.05, -.06, u))
        return {}
    return anim


def bigscale(loc=(0, 0, 0)):
    """The office scale: an iron foot, a pillar, a dial with a hand, a wide brass pan on top. Returns (E, pan empty, hand empty)."""
    E = K.empty("sca", loc)
    ir = mat("o_ir", (.020, .085, .050), .35, coat=.8)
    V.lathe("sc", [(.52, 0), (.54, .03), (.50, .10), (.20, .16), (.13, .24), (.12, .62), (.16, .70), (0, .70)], ir, E, n=80)
    K.prim("cylinder", "sc", O.BRASS(), E, loc=(0, -.10, .98), rot=(PI / 2, 0, 0), radius=.335, depth=.14, vertices=90, bevel=.02)
    K.prim("cylinder", "sc", O.IVOR(), E, loc=(0, -.175, .98), rot=(PI / 2, 0, 0), radius=.295, depth=.01, vertices=90)
    for i in range(21):
        a = -2.3 + 4.6 * i / 20
        K.prim("cube", "sc", O.INK(), E, loc=(.25 * math.sin(a), -.183, .98 + .25 * math.cos(a)), rot=(0, a, 0), scale=(.004 + .003 * (i % 5 == 0), .003, .016 + .012 * (i % 5 == 0)), size=2)
    H = K.empty("sch", (0, -.19, .98), E)
    K.prim("cube", "sc", mat("o_rd", (.55, .06, .01), .4), H, loc=(0, 0, .09), scale=(.007, .004, .13), size=2, bevel=.002)
    K.prim("cylinder", "sc", O.BRASS(), H, rot=(PI / 2, 0, 0), radius=.024, depth=.02, vertices=30, bevel=.004)
    P = K.empty("scp", (0, 0, 1.42), E)
    V.lathe("sc", [(0, 0), (.58, .015), (.78, .07), (.80, .08), (.76, .055), (.56, 0), (0, -.018)], O.GOLD(), P, n=90)
    K.prim("cylinder", "sc", O.BRASS(), P, loc=(0, 0, -.10), radius=.05, depth=.20, vertices=30)
    return E, P, H


def s_weight(S, T):
    """And how much did it weigh? He pulls the cloth off the big scale and polishes the pan with his elbow."""
    O.office(seed=7, wide=3.0)
    E, P, H = bigscale((.35, .7, 0))
    b = O.burghi()
    cl = K.mesh("clo", [(0, 0, 0)] * 900, [(j * 30 + i, j * 30 + i + 1, (j + 1) * 30 + i + 1, (j + 1) * 30 + i) for j in range(29) for i in range(29)], mat("o_cl", (.03, .19, .11), .9, bump=.4, bscale=60, sss=.05), None)
    g = np.linspace(-1, 1, 30)
    X_, Y_ = np.meshgrid(g, g)

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .75))
        r = np.sqrt(X_ ** 2 + Y_ ** 2)
        z0 = 1.56 - .9 * np.clip(r - .62, 0, 1) + .03 * np.sin(9 * X_ + 7 * Y_)
        x = .35 + X_ * .95 * (1 - .4 * k) - 2.6 * k
        z_ = z0 * (1 - k) + k * (1.2 + .35 * np.sin(4 * X_ + 9 * lt) + .3 * Y_) + .5 * math.sin(PI * k)
        A.put(cl, np.stack([x, .7 + Y_ * .85 * (1 - .4 * k), z_], -1).reshape(-1, 3))
        cl.hide_render = k > .97
        H.rotation_euler.y = -2.3 + .25 * math.sin(9 * lt) * math.exp(-2 * lt)
        bu(T, t, lt, b, -.72, .55, .35, z=.03 * abs(math.sin(7 * lt)), look=(.7, .3), wide=.6, brow=.8, tilt=.07, arms=(1.4, 2.2 + .3 * math.sin(8 * lt)), blink=lt - .9)
        cam((lerp(-.25, .1, u), lerp(-2.0, -1.75, u), lerp(1.1, 1.35, u)), (-.12, .6, 1.12), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_thirteen(S, T):
    """It was born as heavy as thirteen suns. Sun after sun drops into the pan, thirteen small round faces, a pyramid; the red hand runs round the dial; the spring sings."""
    O.office(seed=7, wide=3.0, k=.8)
    E, P, H = bigscale((0, .7, 0))
    pos = [(.36 * math.cos(2 * PI * i / 8), .36 * math.sin(2 * PI * i / 8), .19) for i in range(8)] + [(.18 * math.cos(PI / 4 + PI / 2 * i), .18 * math.sin(PI / 4 + PI / 2 * i), .42) for i in range(4)] + [(0, 0, .64)]
    SS = [O.Star(p, .135, flames=10, es=1.0, par=P) for p in pos]
    l = K.light("POINT", (0, -.1, 2.3), 60, (1, .6, .2), .4)

    def anim(t, lt, u):
        n = 0
        dip = 0
        for i, s in enumerate(SS):
            q = .04 + .78 * i / 12
            f = u - q
            on = f > -.10
            for o in s.E.children_recursive:
                o.hide_render = not on
            k = seg(f, -.10, 0)
            s.E.location.z = pos[i][2] + 1.7 * (1 - k * k) + .05 * abs(math.sin(16 * f)) * math.exp(-14 * max(0, f)) * (f > 0)
            s.set(t + i, (0, -.6) if k < 1 else (.5 * math.sin(t + i), 0), .9 * (k < 1), .7 * (k < 1) + .15, 9, 1, 1, yaw=.4 * math.sin(i))
            n += k >= 1
            dip += .010 * (f > 0) + .03 * max(0, 1 - abs(f - .02) / .04) * (f > 0)
        P.location.z = 1.42 - dip
        P.rotation_euler = (.02 * math.sin(31 * lt), .03 * math.sin(27 * lt) * n / 13, 0)
        H.rotation_euler.y = -2.3 + 4.6 * n / 13 + .05 * math.sin(40 * lt)
        cam((lerp(-.7, .55, ease(u)), lerp(-1.9, -2.15, u), lerp(1.55, 1.75, u)), (0, .6, lerp(1.35, 1.52, u)), 20, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_break(S, T):
    """The scale has had enough: the hand flies off, the pan tips, the pillar folds; thirteen suns roll towards us over the floor."""
    O.office(seed=7, wide=3.0, k=.8)
    E, P, H = bigscale((0, 1.6, 0))
    q = np.random.default_rng(6).uniform(-1, 1, (13, 4))
    SS = [O.Star((0, 0, 0), .15, flames=10, es=1.0) for _ in range(13)]
    b = O.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .12, .5))
        E.rotation_euler = (.55 * k, .10 * k, 0)
        P.rotation_euler = (.9 * k, 0, 0)
        H.location = (0, -.19 - 2.6 * max(0, lt - .15), .98 + 1.8 * max(0, lt - .15) - 2.5 * max(0, lt - .15) ** 2)
        H.rotation_euler.y = 2.3 + 20 * lt
        for i, s in enumerate(SS):
            x, y, v, r = q[i]
            a = max(0, lt - .12 - .02 * i)
            zz = 1.6 + .25 * v + 1.2 * a - 4.6 * a * a
            zz = max(.16, zz) if zz < .16 or a < .75 else .16
            zz = max(.16, zz) + .20 * abs(math.sin(6 * a)) * math.exp(-1.6 * a) * (a > .75)
            s.E.location = (.35 * x + 1.4 * x * a, 1.3 + .3 * y - (1.5 + .6 * r) * a, zz)
            s.set(t, (0, .3), 1, .9, 9, 1, 1, nod=(2 + r) * a * .8, tilt=.8 * x * a)
        bu(T, t, lt, b, -1.1, 1.5, .5, z=.12 * abs(math.sin(9 * lt)), look=(.6, -.3), wide=1.4, brow=-.8, tilt=.12 * math.sin(12 * lt), arms=(2.9, 2.9))
        cam((lerp(.2, -.1, u), lerp(-2.1, -1.8, u), lerp(.75, .55, u)), (0, 1., lerp(1.05, .75, u)), 19, roll=lerp(-.08, .08, u) + .02 * math.sin(40 * lt) * math.exp(-4 * lt))
        return {}
    return anim


def s_heavy(S, T):
    """I shall write: heavy. Deadpan among the wreck: the bent dial round his neck, a small sun on his head; he writes."""
    O.back(2.8, seed=13)
    b = O.burghi()
    N_ = K.empty("dn", (0, -.06, .42), bpy.data.objects["b_body"])
    K.prim("torus", "dn", O.BRASS(), N_, rot=(.35, .1, 0), major_radius=.33, minor_radius=.030, major_segments=70)
    sp = [(.10 * math.cos(1.0 * i), .10 * math.sin(1.0 * i), .035 * i) for i in range(20)]
    K.tube("dn", sp, .010, O.BRASS(), N_).location = (.32, 0, .02)
    SR = O.Star((0, 0, 0), .16, flames=12, es=1.1)
    SH = O.sheet((0, 0, 0), .34, .44)
    PN = bpy.data.objects["bpen"]
    PN.parent = None

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, .45, 0, z=0, look=(.25, -.75) if u < .7 else (0, .1), wide=.1, brow=-.1, tilt=.03 * math.sin(2 * lt), nod=.10, arms=(1.35, 1.5 + .08 * math.sin(18 * lt)), blink=lt - .8)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        SR.E.location = H @ Vector((.02, 0, .56 + .02 * math.sin(3 * lt)))
        SR.set(t, (.3 * math.sin(2 * t), -.4), .2, .1, lt - 1.3, 1, 1, tilt=.1 * math.sin(2.4 * t))
        SH.location = O.claw(-1) + Vector((.13, -.03, .06))
        SH.rotation_euler = (.9, 0, .1)
        PN.location, PN.rotation_euler = O.claw(1) + Vector((-.06, -.05, .06)), (2.4, .4 + .12 * math.sin(18 * lt), 0)
        cam((lerp(.12, -.08, u), lerp(-1.45, -1.20, u), 1.18), (.0, .4, 1.13), 25, roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_wind(S, T):
    """Then it blew most of it away into the wind, and five suns of it were left. In the dark: the old star blows out its cheeks; veils of gold leave it in rings; it gets smaller and smaller."""
    A.air("space25", 1., (0, 0, 0))
    st = O.stars(800, 11)
    SR = O.Star((0, 3, 0), 1.35, es=1.05)
    n = 2600
    q = np.random.default_rng(3)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    p, v = q.random(n), .8 + .5 * q.random(n)
    G = W.Dots(n, (1, .46, .09), 1.6, "o_wi")
    O.key(.5, (0, 3, 0))

    def anim(t, lt, u):
        st(t)
        s = lerp(1.35, .78, ease(seg(u, .10, .80)))
        SR.E.scale = (s * (1 + .02 * math.sin(9 * lt)),) * 3
        SR.set(t, (.0, .1), .2, .55 + .3 * math.sin(9 * lt), 9, 1, 1, brow=.5)
        a = (p + .42 * lt) % 1
        r = s * .95 + 3.6 * a * v
        sw = 1 + .22 * np.sin(14 * a + 3 * d[:, 2])
        P = d * (r * sw)[:, None]
        G.set(P + np.array((0, 3, 0)), .026 * (1 - a) ** .7 * seg(u, .02, .2))
        cam((lerp(-1.3, .9, u), lerp(-2.4, -3.0, u), lerp(-.5, .7, u)), (0, 3, 0), 25, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_diet(S, T):
    """A star... on a diet? Burghi at a small table: on one plate one crumb of light, beside it the slim star with a napkin and a sad look."""
    O.back(2.8, seed=17, lamps=((-.9, 1.5, 2.7), (1.2, 1.8, 2.9)))
    Q.table((0, .55, 0), .62, .70)
    SR = O.Star((-.62, .80, 1.08), .27, es=1.0)
    K.light("POINT", (-.5, .4, 1.3), 10, (1, .6, .2), .2)
    V.lathe("pl", [(0, .0), (.10, .0), (.16, .015), (.155, .021), (.10, .008), (0, .008)], O.IVOR(), K.empty("pla", (-.30, .38, .72)), n=60)
    CR = K.prim("uv_sphere", "cr", O.AMB(6.), None, loc=(-.30, .38, .745), radius=.016, segments=16, ring_count=10)
    b = O.burghi()

    def anim(t, lt, u):
        SR.set(t, (.5, -.8) if u < .55 else (.9, .2), .1, .05, lt - 1.4, .9, .8, brow=-.8, yaw=.25)
        CR.scale = (1 + .2 * math.sin(6 * t),) * 3
        bu(T, t, lt, b, .62, .72, -.45, z=.05, look=(-.8, -.1), wide=.8, brow=.5, tilt=-.14, arms=(1.2, 1.9), blink=lt - .7)
        cam((lerp(-.30, .22, ease(u)), lerp(-1.35, -1.20, u), lerp(1.30, 1.15, u)), (0, .6, 1.0), 23, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_giants(S, T):
    """Most of the big ones lose weight before the end. A row of old giant stars in the dark, each with a veil of its own; Ziad passes in front of them like in a gallery."""
    A.air("space25", 1., (0, 0, 1))
    st = O.stars(700, 13)
    SS = [O.Star((-3.6 + 2.4 * i, 4.6 + .7 * (i % 2), 1.5 + .35 * (i % 3)), .95 - .08 * (i % 3), es=.95, flames=16) for i in range(4)]
    H_n = []
    q = np.random.default_rng(5)
    for i, s in enumerate(SS):
        d = q.normal(size=(500, 3))
        d /= np.linalg.norm(d, axis=1)[:, None]
        H_n.append((W.Dots(500, ((1, .46, .09), (.95, .62, .22), (1, .34, .05), (.55, .85, .45))[i], 1.4, "o_v%d" % i), d, q.random(500)))
    z = O.ziad()
    O.key(.9, (0, .5, 1.2))
    for i in range(24):
        K.prim("cube", "wk", O.WOOD(i % 2), None, loc=(-4.6 + .4 * i, .55, -.03), scale=(.19, .55, .03), size=2, bevel=.01)

    def anim(t, lt, u):
        st(t)
        for i, (s, (D_, d, p)) in enumerate(zip(SS, H_n)):
            s.set(t + i, (.3 * math.sin(t + i), -.2), 0, .1, lt - .5 - .4 * i, 1, 1, brow=-.3)
            a = (p + .22 * t) % 1
            D_.set(np.array(s.E.location) + d * (s.E.scale.x * (1 + 1.1 * a))[:, None], .020 * (1 - a))
        x = lerp(-.75, .55, u)
        z.location, z.rotation_euler = (x, .55, 0), (0, 0, .45)
        zi(T, t, z, (.36, -.36, 1.20, -.5, .5), None, .8, yaw=-.3, pitch=.02, brows=.2, blink=lt - .9)
        cam((x + lerp(.55, -.10, u), -1.75, lerp(1.35, 1.55, u)), (x * .8, 1.2, 1.42), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_handle(S, T):
    """One last question: has it got a handle? He has screwed a brass drawer handle on the star and lifts it like a shopping bag; the star is offended."""
    O.back(2.8, seed=19)
    b = O.burghi()
    SR = O.Star((0, 0, 0), .30, es=1.0)
    K.light("POINT", (.35, .0, 1.0), 10, (1, .6, .2), .2)
    K.tube("hd", [(-.45, 0, .82), (-.40, 0, 1.22), (0, 0, 1.36), (.40, 0, 1.22), (.45, 0, .82)], .07, O.BRASS(), SR.E)
    for s in (-1, 1):
        K.prim("uv_sphere", "hd", O.GOLD(), SR.E, loc=(s * .45, 0, .84), scale=(.13, .13, .08), segments=26, ring_count=16)

    def anim(t, lt, u):
        bu(T, t, lt, b, -.22, .45, .20, z=.0, look=(.0, .1) if u > .5 else (.7, -.2), wide=.7, brow=1, tilt=.10, arms=(1.0, 1.75 + .10 * math.sin(6 * lt)), blink=lt - 1.)
        bpy.context.view_layer.update()
        SR.E.location = O.claw(1) + Vector((.02, -.04, -.40))
        SR.set(t, (-.9, .5), .1, .02, lt - 1.4, 1, .8, brow=-1, tilt=.12 * math.sin(6 * lt + .8))
        cam((lerp(.45, .15, u), lerp(-1.65, -1.40, u), lerp(1.05, 1.15, u)), (.08, .4, 1.0), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_nobag(S, T):
    """Burghi! This is a star and not a bag. Ziad takes the bridge of his nose between two fingers; behind him the aisle; over his shoulder a small sun shakes its head as well."""
    O.office(seed=33, wide=2.2)
    z = O.ziad()
    SR = O.Star((.62, .95, 1.75), .17, es=1.1, flames=12)

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.05, .4, 0), (0, 0, -.12)
        zi(T, t, z, (.30, -.38, 1.22, -.3, .8), (-.34, -.34, 1.16, -.3, .8), ease(seg(lt, 0, .25)), yaw=.10 * math.sin(6 * lt), pitch=.05, brows=-.4, lids=-.1, tilt=-.05, blink=lt - .9)
        SR.set(t, (-.6, -.2), 0, .05, 9, 1, 1, brow=-.6, yaw=.45 * math.sin(6 * lt + .5))
        cam((lerp(.35, .10, u), lerp(-1.20, -1.05, u), 1.52), (.08, .4, 1.50), 25, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_wall(S, T):
    """I am only asking! Some people lose the handle alone. He pulls a cord: a whole wall of handles, a hundred of them, with nothing on them; all swing."""
    O.back(2.5, seed=23, lamps=((-1.9, 1.3, 2.9), (1.9, 1.3, 2.9)), m=2)
    b = O.burghi()
    HH = []
    q = random.Random(3)
    MS = [O.BRASS, O.GOLD, lambda: O.WOOD(1), O.EMER, O.IVOR]
    for i in range(11):
        for j in range(5):
            if abs(i - 5) < 2 and j < 3:
                continue
            e = K.empty("hnd", (-2.5 + .5 * i, 2.30, .62 + .46 * j))
            m = MS[q.randrange(5)]()
            k = q.randrange(3)
            if k == 0:
                K.tube("hw", [(-.13, 0, -.17), (-.12, 0, -.04), (0, 0, .0), (.12, 0, -.04), (.13, 0, -.17)], .020, m, e)
            elif k == 1:
                K.tube("hw", [(0, 0, 0), (0, 0, -.08), (.0, 0, -.22), (.05, 0, -.27), (.10, 0, -.22)], .020, m, e)
            else:
                K.prim("torus", "hw", m, e, loc=(0, 0, -.11), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.018, major_segments=40)
            K.prim("uv_sphere", "hw", O.BRASS(), e, loc=(0, .05, .0), radius=.022, segments=14, ring_count=10)
            HH.append((e, q.uniform(0, 6)))

    def anim(t, lt, u):
        for e, p in HH:
            e.rotation_euler.y = .45 * math.sin(6 * lt + p) * math.exp(-.5 * lt)
        bu(T, t, lt, b, 0, .95, .15 * math.sin(3 * lt), z=0, look=(.1, .2), wide=.5, brow=.7, tilt=.08 * math.sin(5 * lt), arms=(2.0, 2.0), blink=lt - 1.1)
        cam((lerp(-.30, .30, ease(u)), lerp(-1.1, -1.95, ease(u)), lerp(1.15, 1.35, u)), (0, 1.0, lerp(1.10, 1.28, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim
