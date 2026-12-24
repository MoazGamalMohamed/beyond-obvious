"""FILM 28, scene 8: wanted! One was luck. Where are the others? Fourteen years of fishing.

Lines: 0 B we found one. Where are the rest? | 1 Z that is the question. No fish lives alone for millions of years | 2 B I have an idea: we write: wanted! | 3 Z and that is what they did. A notice in three languages, and a prize: a hundred pounds | 4 B a hundred pounds?! give me the net! | 5 B a boot... an umbrella... my duck! what are you doing here?! | 6 Z a year went by. Then five. Then ten | 7 B my beard has grown long. And I have no beard! | 8 Z fourteen years... then the bell rang"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import grove as GR
    import sea5 as Z5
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
try:
    import f2802_fin as E2
    import f2805_mummy as E5
    import f2806_telegram as E6
except ImportError:
    pass
SOURCES = [(3, 3, "Science News"), (8, 8, "SA Military History")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_paste)), dict(t0=w(0) - .3, f=live(s_one)), dict(t0=w(1) - .3, f=live(s_alone)), dict(t0=w(2) - .3, f=live(s_idea)), dict(t0=w(3) - .3, f=live(s_coast)), dict(t0=g(3, .55), f=live(s_prize)), dict(t0=w(4) - .3, f=live(s_net)), dict(t0=e(4) + .1, f=live(s_reel)),
            dict(t0=w(5) - .3, f=live(s_catch)), dict(t0=w(6) - .3, f=live(s_years)), dict(t0=w(7) - .3, f=live(s_beard)), dict(t0=w(8) - .3, f=live(s_bell))]


def want(par=None, s=1., loc=(0, 0, 0), rot=(0, 0, 0)):
    """The poster: the word, the picture of the fish, three lines in three colours, a round coin."""
    E = K.empty("wnt", loc, par)
    E.rotation_euler, E.scale = rot, (s,) * 3
    K.prim("cube", "wn", K.pbr("c_ppr2", (.86, .74, .50), .85), E, loc=(0, .006, 0), scale=(.36, .005, .48), size=2, bevel=.003)
    K.prim("cube", "wn", K.pbr("c_ppo", (.62, .20, .035), .8), E, loc=(0, .001, .345), scale=(.335, .004, .11), size=2)
    D.picture("wnp", "s28_want.png", .60, .60 * .35, E, 0., (0, -.006, .345))
    D.picture("wnf", "s28_fish.png", .62, .62 * .5, E, 0., (0, -.004, .06))
    for i, m in enumerate((P.RUST(), O.EMER(), G.INK())):
        for j in range(2):
            K.prim("cube", "wn", m, E, loc=(-.09 - .02 * j, -.001, -.17 - .10 * i - .038 * j), scale=(.20 - .03 * j, .002, .009), size=2)
    K.prim("cylinder", "wn", O.GOLD(), E, loc=(.22, -.008, -.31), rot=(PI / 2, 0, 0), radius=.085, depth=.016, vertices=60, bevel=.005)
    K.prim("torus", "wn", O.GOLD(), E, loc=(.22, -.016, -.31), rot=(PI / 2, 0, 0), major_radius=.066, minor_radius=.005, major_segments=50)
    return E


def paper(E, k, amp=1.):
    E.scale = (1, 1, max(.02, k))


def s_paste(S, T):
    """Paste and brush: a wide brush slaps over a wall of planks; a poster, a poster, a poster; the last one is upside down and is turned round quickly."""
    P.air("sout27", .8, (0, 2, 1.2))
    for i in range(24):
        K.prim("cube", "plk", O.WOOD(i % 2), None, loc=(-3.6 + .32 * i, 2.2, 1.6), scale=(.155, .03, 1.8), size=2, bevel=.012)
    W_ = [want(None, 1., (-.95 + .92 * i, 2.14, 1.35 + .05 * (-1) ** i)) for i in range(3)]
    br = K.empty("brs", (0, 0, 0))
    K.prim("cube", "br", O.WOOD(0), br, loc=(0, -.05, .22), scale=(.035, .02, .16), size=2, bevel=.01)
    K.prim("cube", "br", O.BRASS(), br, loc=(0, -.03, .06), scale=(.16, .035, .035), size=2, bevel=.006)
    for i in range(30):
        K.tube("br", [(-.15 + .0103 * i, -.02, .04), (-.15 + .0103 * i, .02, -.07)], .009, G.SAFF() if i % 2 else O.IVOR(), br)
    P.key(.8, (0, 2, 1.3))

    def anim(t, lt, u):
        for i, E in enumerate(W_):
            k = ease(seg(u, .06 + .22 * i, .20 + .22 * i))
            E.location.y = lerp(1.2, 2.14, k)
            E.hide_render = k <= 0
            for o in E.children:
                o.hide_render = k <= 0
            E.rotation_euler = (lerp(-.9, 0, k), (.03 * (-1) ** i) + (PI * (1 - ease(seg(u, .74, .84))) if i == 2 else 0), 0)
        x = lerp(-1.3, 1.5, u)
        br.location, br.rotation_euler = (x, 2.0, 1.45 + .42 * math.sin(16 * lt)), (0, .3 * math.cos(16 * lt), 0)
        cam((lerp(-1.2, .55, u), lerp(-.8, -1.1, u), lerp(1.15, 1.5, u)), (lerp(-.7, .15, u), 2.1, 1.38), 22, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_one(S, T):
    """We found one. Where are the rest? Burghi in the museum in front of the stuffed fish: he looks behind her, under her, into her mouth; calls."""
    E5.room()
    K.prim("cube", "brd", O.WOOD(1), None, loc=(.35, 1.75, .72), scale=(.90, .18, .03), size=2, bevel=.012)
    K.prim("cube", "brd", mat("g_dgr", (.030, .20, .13), .4, coat=.7), None, loc=(.35, 1.75, .34), scale=(.75, .28, .34), size=2, bevel=.02)
    F, act = CO.cola(None, 1.75)
    F.location = (.35, 1.75, 1.10)
    b = CO.burghi()

    def anim(t, lt, u):
        act(.75, .2, .9, .9 * ease(seg(u, .35, .5)) * (1 - seg(u, .9, 1)), (.8, 0), lt - 1.9)
        k = ease(seg(u, .3, .5))
        bu(T, t, lt, b, lerp(-1.35, -.95, k), 1.25, lerp(.2, .95, k), look=(.8, .1), wide=.4, brow=.2, tilt=.06 * math.sin(6 * lt), arms=(1.1, lerp(.8, 1.45, k)), blink=lt - 1.0)
        cam((lerp(.75, -.45, ease(u)), lerp(-1.25, -.95, u), lerp(1.45, 1.25, u)), (lerp(-.05, -.18, u), 1.7, 1.12), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_alone(S, T):
    """No fish lives alone for millions of years. A stone clock face as big as a house under water: one blue fish swims against its long hand; beside her, one after the other, the shadows of mother, grandmother, great-grandmother light up in a line that has no end."""
    D.deep(1.2, "jade", 240)
    D.key(.5, (0, 3, 1.4))
    L_ = []
    for i in range(12):
        F, act = CO.cola(None, 1.45)
        L_.append((F, act))

    def anim(t, lt, u):
        for i, (F, act) in enumerate(L_):
            k = 1 if i == 0 else ease(seg(u, .12 + .055 * i, .22 + .055 * i))
            a = .52 * i
            F.location = (-.95 + .62 * i, 2.5 + .80 * i, 1.05 + .27 * i + .04 * math.sin(2 * t + i))
            F.rotation_euler, F.scale = (0, 0, .30 + .10 * math.sin(t + i)), (1.45 * max(.001, k),) * 3
            act(t + .4 * i, .6, 1, 0, (.4, .1), lt - .9 - .2 * i)
        cam((lerp(-1.6, -.6, ease(u)), lerp(-.9, -1.5, u), lerp(1.15, 2.15, u)), (lerp(-.6, 1.35, u), lerp(2.6, 5.5, u), lerp(1.2, 1.85, u)), lerp(23, 19, u), roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_idea(S, T):
    """I have an idea: we write: wanted! Burghi unrolls the poster from both ends; the snorkel gives a puff; on it her picture, a little too beautiful."""
    E5.room()
    b = CO.burghi()
    W_ = want(None, 1.05)
    lp = P.lampbulb((-.15, 1.60, 1.72), .8)[1]

    def anim(t, lt, u):
        lp(1. * seg(u, .10, .14) * (1 - seg(u, .42, .5)))
        k = ease(seg(u, .44, .66))
        bu(T, t, lt, b, -.15, 1.65, 0, z=.08 * math.exp(-6 * abs(u - .13)), look=(0, lerp(.9, -.1, k)), wide=.6 * (1 - k), brow=.9, tilt=.05, arms=(lerp(.8, 1.35, k), lerp(.8, 1.35, k)), blink=lt - 1.6)
        W_.location, W_.scale = (-.15, 1.02, .78), (1.05, 1.05, 1.05 * max(.03, k))
        W_.rotation_euler = (-.08, .03 * math.sin(3 * t), 0)
        W_.location.z = lerp(1.05, .72, k)
        cam((lerp(-.6, .30, u), lerp(-1.35, -.95, u), lerp(1.35, 1.12, u)), (-.10, 1.5, lerp(1.25, 1.05, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_coast(S, T):
    """A notice in three languages. The globe of the coast: along the African shore posters pop up on little poles from harbour to harbour, up to the north, over to the islands."""
    P.air("nite27", .8, (0, 0, 0))
    E = G.earth((0, 2.2, 1.2), 1.55)
    G.aim(E, 38, -20)
    PL = [(18.4, -33.9), (25.6, -33.9), (28, -33), (31, -29.8), (32.6, -26), (34.9, -19.8), (39.3, -15), (40.5, -10.5), (39.3, -6.2), (39.7, -4), (43.3, -11.9), (47.5, -15.6), (49.3, -12.3), (45.4, -23.4)]
    W_ = []
    for lo, la in PL:
        n = Vector(G.unit(lo, la))
        e = K.empty("pin", n * 1.0, E)
        q = n.to_track_quat("Z", "Y").to_euler()
        e.rotation_euler = q
        K.tube("pn", [(0, 0, 0), (0, 0, .085)], .003, O.BRASS(), e)
        p = K.empty("pnp", (0, 0, .11), e)
        W_.append((e, p))
        want(p, .085)
    s0 = [e.scale.copy() for e, _ in W_]
    K.light("AREA", (-2.6, -2.2, 3.4), 190, (1, .82, .52), 1.2, (0, 2, 1.2))
    K.light("AREA", (2.8, -1.0, .4), 50, (.5, 1, .74), 1.4, (0, 2, 1.2))
    bpy.context.view_layer.update()
    c = bpy.context.scene.camera

    def anim(t, lt, u):
        G.aim(E, lerp(28, 42, ease(u)), lerp(-27, -13, ease(u)))
        for i, (e, p) in enumerate(W_):
            k = seg(u, .06 + .055 * i, .14 + .055 * i)
            e.scale = (max(.001, (1 + .35 * math.sin(PI * k)) * k),) * 3
        cam((lerp(-.35, .30, u), lerp(-1.9, -1.5, u), lerp(.75, 1.05, u)), (lerp(-.10, .05, u), 2.0, lerp(1.1, 1.25, u)), 26, roll=lerp(-.08, .05, u))
        bpy.context.view_layer.update()
        for e, p in W_:
            q = e.matrix_world.to_quaternion().inverted() @ (bpy.context.scene.camera.matrix_world.to_quaternion() @ Quaternion((1, 0, 0), -PI / 2))
            p.rotation_mode = "QUATERNION"
            p.rotation_quaternion = q
        return {}
    return anim


def s_prize(S, T):
    """And a prize: a hundred pounds. Coins rain into a brass diver's helmet on the quay; the fishermen's eyes grow; a gull steals one."""
    f = E2.port(1., (2.8, 12.5))
    F = [CO.folk(k, (x, 3.3, 0), r) for k, x, r in (("clerk2", -.95, .3), ("mason", .0, 0), ("clerk1", .95, -.3))]
    V.lathe("bwl", [(0, .62), (.20, .63), (.33, .74), (.36, .90), (.38, .92), (.37, .95), (.33, .91), (.30, .78), (.18, .67), (0, .66)], O.BRASS(), None, n=70).location = (0, 2.2, 0)
    K.prim("cylinder", "bwl", O.WOOD(1), None, loc=(0, 2.2, .31), radius=.24, depth=.62, vertices=50, bevel=.02)
    q = random.Random(2)
    CN = []
    for i in range(100):
        a, r = q.uniform(0, 6.3), .27 * q.random() ** .5
        c = K.prim("cylinder", "con", O.GOLD(), None, radius=.050, depth=.012, vertices=26, bevel=.003)
        CN.append((c, r * math.cos(a), r * math.sin(a), .74 + .30 * (i / 100) + .06 * (.3 - r), q.uniform(-.5, .5), q.uniform(-.5, .5)))
    P.key(.6, (0, 2.6, 1.))

    def anim(t, lt, u):
        f(t)
        for i, (c, x, y, z_, a, b_) in enumerate(CN):
            k = seg(u, .006 * i + .02, .006 * i + .16)
            c.hide_render = k <= 0
            c.location = (x, 2.2 + y, lerp(2.7, z_, k * k))
            c.rotation_euler = (a + 7 * (1 - k), b_ + 5 * (1 - k), 0)
        for i, F_ in enumerate(F):
            F_.pose(t + i, look=((.5, 0, -.5)[i], -.4), wide=ease(seg(u, .15, .5)), brow=.9, nod=.12 + .04 * math.sin(6 * t + i), a=(.24, -.36, .70 + .1 * abs(math.sin(4 * t + i))), b=(-.24, -.36, .70 + .1 * abs(math.sin(4 * t + i + 1))), blink=lt - .7 - .3 * i)
        cam((lerp(.85, -.35, ease(u)), lerp(-.7, -.25, u), lerp(1.65, 1.40, u)), (lerp(.05, 0, u), 2.8, lerp(1.12, 1.08, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def fishnet(n=26, m=18):
    P_ = K.mesh("net", np.zeros((n * m, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("c_net", (.55, .40, .18), .9), None, smooth=False)
    w = P_.modifiers.new("w", "WIREFRAME")
    w.thickness, w.use_even_offset = .012, False
    return P_


def s_net(S, T):
    """A hundred pounds?! Give me the net! Burghi whirls a net over his head like a cowboy and throws: it lands on Ziad."""
    f = E2.port(1., (-3.2, 12.5))
    b = CO.burghi()
    z = P.ziad((.85, 3.0, 0), -.2)
    n, m = 26, 18
    N_ = fishnet(n, m)
    I_, J_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    P.key(.6, (0, 2.6, 1.))

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .42, .66))
        w = 9 * lt
        # whirling: a cone over his head; flying: a bell; landed: a tent over Ziad
        c0 = np.array([-.65 + .15 * math.cos(w), 2.1 + .15 * math.sin(w), 1.75])
        c1 = np.array([.85, 2.98, 1.98])
        c = c0 * (1 - k) + c1 * k + np.array([0, 0, .55 * math.sin(PI * k)])
        r = J_ * lerp(.62, .52, k) * (1 + .12 * np.sin(5 * I_ + 3 * t))
        dz = lerp(-.10, -1.62, ease(seg(u, .56, .74))) * J_ ** .8 + .05 * np.sin(3 * I_ - 8 * t) * (1 - k)
        A.put(N_, np.stack([c[0] + r * np.cos(I_ + w * (1 - k)), c[1] + r * np.sin(I_ + w * (1 - k)), c[2] + dz], -1).reshape(-1, 3))
        bu(T, t, lt, b, -.65, 2.1, .25, look=(.5, .4), wide=.3, brow=.9, tilt=.1 * math.sin(w), arms=(1.2, 2.5 if u < .5 else 1.4), blink=lt - 1.0)
        zi(T, t, z, (.30, -.16, .90, .1, .6), (-.32, -.14, .92, .1, .6), 1, yaw=-.35, pitch=-.05, brows=lerp(.4, -.8, seg(u, .66, .72)), blink=lt - 1.2)
        cam((lerp(-1.1, .45, ease(u)), lerp(-1.2, -.75, u), lerp(1.05, 1.45, u)), (lerp(-.30, .25, u), 2.7, lerp(1.35, 1.25, u)), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim


def fishing(ship=(3.4, 13)):
    """Burghi sits at the edge of the quay with a rod; returns (f, b, put rod)."""
    f = E2.port(1., ship)
    b = CO.burghi()
    R_ = K.empty("rod", (0, 0, 0))
    rd = K.tube("rd", [(0, 0, 0), (0, .5, .42), (0, 1.0, .72), (0, 1.5, .84)], .016, O.WOOD(1), R_, [1.2, .8, .5, .3])
    K.prim("cylinder", "rd", O.BRASS(), R_, loc=(.03, .10, .04), rot=(0, PI / 2, 0), radius=.05, depth=.04, vertices=30, bevel=.006)
    ln = K.tube("lin", [(0, 0, 0)] * 2, .004, O.IVOR(), None)
    return f, b, R_, ln


def line(ln, a, b):
    for q, p in zip(ln.data.splines[0].bezier_points, (a, b)):
        q.co = p
        q.handle_left = q.handle_right = p


def s_reel(S, T):
    """A reel; a splash. The float bobs in the green swell; the line runs out; something pulls."""
    P.air("sout27", 1., (0, 6, 0))
    sea = P.Sea(-.2, y=(-3, 170))
    e = K.empty("flt", (0, 0, 0))
    V.lathe("fl", [(0, -.16), (.06, -.10), (.09, 0), (.06, .10), (.015, .14), (.012, .30), (0, .31)], P.RUST(), e, n=40)
    V.lathe("fl", [(.075, -.062), (.093, 0), (.075, .062)], O.IVOR(), e, n=40).scale = (1.02, 1.02, .6)
    ln = K.tube("lin", [(0, 0, 0)] * 2, .003, O.IVOR(), None)
    RG = [K.prim("torus", "rng", K.pbr("c_rng", (.70, .92, .72), .1, coat=1.), None, major_radius=1, minor_radius=.010, major_segments=90) for _ in range(4)]
    q = np.random.default_rng(3).random((120, 4))
    SP = W.Dots(120, (.60, .88, .70), .2, "spl")

    def anim(t, lt, u):
        sea.set(t, .15)
        d = ease(seg(u, .55, .68))
        e.location = (.05, 1.6, -.16 + .04 * math.sin(4 * t) - .55 * d)
        e.rotation_euler = (.15 * math.sin(3 * t), .2 * math.sin(2.4 * t), 0)
        line(ln, (.05, 1.6, .12 - .5 * d), (1.6, -2., 3.))
        for i, o in enumerate(RG):
            k = (lt * .6 + i / 4) % 1
            o.location, o.scale = (.05, 1.6, -.17), (.08 + .9 * k, .08 + .9 * k, .7 * (1 - k))
        j = seg(u, .60, .85)
        SP.set(np.column_stack([.05 + .7 * (q[:, 0] - .5) * j, 1.6 + .7 * (q[:, 1] - .5) * j, -.2 + (1.6 * q[:, 2] + .5) * j - 2.4 * j * j]), .022 * q[:, 3] * (0 < j < 1))
        cam((lerp(-.9, .35, u), lerp(-.5, -.2, u), lerp(.35, .75, u)), (.05, 1.7, lerp(.05, -.05, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def boot(par):
    m = P.LEAT()
    K.tube("bt", [(0, .03, .36), (0, .03, .12), (0, .0, .04), (0, -.10, .02), (0, -.24, .02)], .085, m, par, [1.15, 1, 1.05, 1.0, .9])
    K.prim("cube", "bt", G.INK(), par, loc=(0, -.08, -.065), scale=(.09, .22, .018), size=2, bevel=.012)
    K.prim("cube", "bt", G.INK(), par, loc=(0, .06, -.09), scale=(.08, .07, .03), size=2, bevel=.012)


def brolly(par):
    n = 8
    V_, F_ = [(0, 0, .42)], []
    for j, (r, z) in enumerate(((.16, .38), (.30, .28), (.40, .13))):
        V_ += [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z) for i in range(n)]
    ms = [G.SAFF(), O.EMER()]
    for i in range(n):
        q = (i + 1) % n
        K.mesh("brl", [V_[0], V_[1 + i], V_[1 + q], V_[9 + i], V_[9 + q], V_[17 + i], V_[17 + q]], [(0, 1, 2), (1, 3, 4, 2), (3, 5, 6, 4)], ms[i % 2], par, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .01
    K.tube("brl", [(0, 0, .46), (0, 0, -.30), (.05, 0, -.37), (.10, 0, -.32)], .012, O.WOOD(1), par)


def s_catch(S, T):
    """A boot... an umbrella... my duck! What are you doing here?! Burghi pulls up one thing after the other; the duck hangs on the hook with a diving look and squeaks."""
    f, b, R_, ln = fishing()
    TH = [K.empty("th%d" % i, (0, 0, 0)) for i in range(3)]
    boot(TH[0])
    brolly(TH[1])
    dk = O.duck(1.0)
    dk.parent = TH[2]
    dk.location, dk.rotation_euler = (0, 0, -.12), (0, 0, -PI / 2 + .3)
    P.key(.6, (0, 3., 1.))
    dr = W.Dots(60, (.60, .88, .70), .2, "drp")
    q = np.random.default_rng(4).random((60, 3))

    def anim(t, lt, u):
        f(t)
        i = min(2, int(u / .29)) if u < .58 else 2
        v = (u - (0, .29, .58)[i]) / (.29, .29, .42)[i]
        k = ease(seg(v, .0, .45))
        tip = Vector((.75, 2.55, 1.95))
        R_.location, R_.rotation_euler = (-.12, 2.35, 1.0), (.25, 0, -1.15 + .04 * math.sin(9 * t))
        bpy.context.view_layer.update()
        tip = R_.matrix_world @ Vector((0, 1.5, .84))
        p = Vector((tip.x, tip.y, lerp(-.8, 1.22, k)))
        for j, e in enumerate(TH):
            e.location = p if j == i else (0, 0, -30)
            e.rotation_euler = (0, .18 * math.sin(3.5 * lt), .8 * math.sin(1.4 * lt) if j < 2 else .2 * math.sin(3 * lt))
        line(ln, tuple(tip), (p.x, p.y, p.z + (.36, .44, .22)[i]))
        g_ = (q[:, 0] + 1.5 * t) % 1
        dr.set(np.column_stack([p.x + .16 * (q[:, 1] - .5), p.y + .16 * (q[:, 2] - .5), p.z - .1 - 1.2 * g_ * g_]), .010)
        bu(T, t, lt, b, -.62, 2.0, lerp(.5, .75, float(i == 2)), look=(.8, .1), wide=(.1, .2, 1)[i], brow=(-.6, -.8, .8)[i], arms=(1.2, 1.45), blink=(lt - .8) % 1.9)
        cam((lerp(-.85, .55, u), lerp(-1.1, -.85, u), lerp(1.35, 1.25, u)), (lerp(.05, .25, u), 2.4, 1.18), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_years(S, T):
    """A year went by. Then five. Then ten. Same quay, Burghi does not move; summer, storm, mist, night fly over him; seaweed grows, a bird builds a nest on his head; the poster behind him pales and gets torn."""
    f, b, R_, ln = fishing((-3.4, 13))
    W_ = want(None, 1.25, (.95, 3.4, 1.05), (0, .05, -.15))
    K.prim("cube", "pst", O.WOOD(0), None, loc=(.95, 3.46, .85), scale=(.05, .04, .95), size=2, bevel=.01)
    ns = N.nest((0, .02, .30), .20, par=bpy.data.objects["b_head"])
    bd = P.key(.5, (0, 3, 1.))
    lt_ = K.light("AREA", (-2, -1, 4), 120, (1, .8, .5), 1.2, (0, 3, 1))
    q = np.random.default_rng(4).random((500, 3))
    RN = W.Dots(500, (.75, .85, .68), .1, "rnn")
    gr = []
    for i in range(16):
        a = 2 * PI * i / 16
        o = K.tube("wed", [(-.35 + .30 * math.cos(a), 2.4 + .30 * math.sin(a), 0), (-.35 + .34 * math.cos(a), 2.4 + .34 * math.sin(a), .22), (-.35 + .28 * math.cos(a), 2.4 + .28 * math.sin(a), .42 + .1 * (i % 3))], .022, O.EMER(), None, [1, .8, .2])
        gr.append(o)
    Hn = [o for o in bpy.data.objects if o.name.startswith("nst") or o == ns]

    def anim(t, lt, u):
        f(t * 2.5)
        c = 5 * u
        w = math.sin(2 * PI * c)
        lt_.data.energy = 30 + 170 * (.5 + .5 * w)
        lt_.data.color = (1, lerp(.55, .85, .5 + .5 * w), lerp(.25, .6, .5 + .5 * w))
        lt_.location.x = 3 * math.cos(2 * PI * c)
        st = max(0, math.sin(2 * PI * u * 2 - .5))
        z_ = (q[:, 2] - 1.8 * t) % 1
        RN.set(np.column_stack([-3 + 6 * q[:, 0], 1 + 3 * q[:, 1], 3.2 * z_]), np.where(q[:, 0] < 2, .011 * st, 0))
        for i, o in enumerate(gr):
            o.scale = (1, 1, max(.01, ease(seg(u, .15 + .03 * i, .55 + .03 * i))))
        k = seg(u, .45, .55)
        if ns:
            ns.scale = (max(.001, k),) * 3
        W_.rotation_euler = (-.25 * seg(u, .5, .9), .05 + .35 * ease(seg(u, .6, .75)), -.15)
        bu(T, t, lt, b, -.35, 2.4, .25, look=(.5, -.1), brow=lerp(.6, -.9, u), arms=(1.1, 1.3), blink=(lt - .5) % 1.1)
        R_.location, R_.rotation_euler = (.05, 2.35, 1.0), (.1, 0, -.95)
        bpy.context.view_layer.update()
        tip = R_.matrix_world @ Vector((0, 1.5, .84))
        line(ln, tuple(tip), (tip.x, tip.y, -.9))
        cam((lerp(-1.0, .45, u), lerp(-1.0, -.45, u), lerp(1.05, 1.5, u)), (lerp(.05, .18, u), 2.7, 1.15), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_beard(S, T):
    """My beard has grown long. And I have no beard! A white beard to the ground; he lifts it up in surprise: it is a gull who sleeps under his chin."""
    f, b, R_, ln = fishing()
    ln.hide_render = True
    R_.location = (1.1, 3.4, .05)
    H = bpy.data.objects["b_head"]
    q = random.Random(4)
    B = K.empty("brd", (0, -.24, -.19), H)
    m = K.pbr("c_brd", (.80, .74, .58), .9, bump=.5, bscale=40)
    TB = []
    for i in range(46):
        a = -1.25 + 2.5 * i / 45
        l = .95 - .28 * abs(a) + q.uniform(-.06, .06)
        TB.append((K.tube("bd", [(.20 * math.sin(a), .06 - .05 * math.cos(a), .02), (.21 * math.sin(a), -.03 - .05 * math.cos(a), -.18), (.19 * math.sin(a), -.04 - .06 * math.cos(a), -.5 * l), (.10 * math.sin(a), -.05, -l)], .024, m, B, [1, 1.1, .9, .2]), a))
    P.key(.6, (0, 2.6, 1.))
    gu = H_.gull((0, 0, 0), .8)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .50, .72))
        bu(T, t, lt, b, -.05, 2.3, .1 * math.sin(1.4 * lt), z=.12, look=(0, lerp(-.8, -.2, k)), wide=k, brow=lerp(-.5, -.9, k), tilt=.05 * math.sin(3 * lt), arms=(1.3, lerp(1.0, 1.7, k)), blink=lt - 1.2)
        B.rotation_euler = (lerp(.04 * math.sin(3 * t), -1.25, k), .06 * math.sin(2.2 * t), 0)
        H_.gull_walk(gu, t, 0, .4 * math.sin(2 * t))
        gu[0].location = (.50, 1.75, 0)
        cam((lerp(.75, -.30, ease(u)), lerp(-.75, -.45, u), lerp(1.15, 1.35, u)), (.02, 2.2, lerp(1.05, 1.18, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bell(S, T):
    """Fourteen years... then the bell rang. On the wall a brass doorbell; cobwebs from it to the clock; dust; stillness... the hammer trembles once... and beats: drrrring; the web tears, dust jumps, Burghi falls out of his chair."""
    E5.room(.8, shelves=False)
    e = K.empty("bel", (-.35, 2.44, 1.75))
    K.prim("cube", "bl", O.WOOD(0), e, scale=(.10, .05, .17), size=2, bevel=.012)
    for s in (-1, 1):
        V.lathe("bl", [(.14, 0), (.13, .05), (.08, .10), (0, .115), (0, .10), (.12, .04), (.14, 0)], O.BRASS(), e, n=50).location = (s * .17, -.09, -.02)
        for o in e.children[-1:]:
            o.rotation_euler = (PI / 2, 0, 0)
    hm = K.empty("hmm", (0, -.10, -.14), e)
    K.tube("bl", [(0, 0, 0), (0, 0, .13)], .007, O.BRASS(), hm)
    K.prim("uv_sphere", "bl", O.BRASS(), hm, loc=(0, 0, .15), radius=.028, segments=24, ring_count=16)
    try:
        import cellar as U_
        wb = U_.web((.30, 2.42, 2.05), .48, drops=0)
        wb2 = U_.web((-1.0, 2.42, 2.05), .42, seed=3, drops=0)
    except Exception:
        wb = wb2 = None
    b = CO.burghi()
    CH = V.armchair((.75, 1.55, 0), -.35, (.20, .085, .02), .9)
    q = np.random.default_rng(3).random((260, 3))
    DU = W.Dots(260, (.80, .66, .42), .05, "dst")

    def anim(t, lt, u):
        r = seg(u, .60, .62)
        hm.rotation_euler = (0, (.5 * math.sin(75 * lt) * r + .05 * math.sin(30 * lt) * (.50 < u < .54)), 0)
        e.rotation_euler = (0, .03 * math.sin(61 * lt) * r, 0)
        f = seg(u, .60, .95)
        DU.set(np.column_stack([-.35 + .65 * (q[:, 0] - .5) * (1 + 1.6 * f), 2.30 - .6 * f * q[:, 1], 1.94 + .05 * q[:, 2] + .5 * q[:, 2] * f - 1.5 * f * f]), .010 * (1 - .6 * f))
        k = seg(u, .63, .78)
        bu(T, t, lt, b, .75 - .1 * k, 1.35 - .35 * k, lerp(-.1, .3, k), z=.42 + .35 * math.sin(PI * k) - .30 * k, look=(-.5, .7 * k), wide=k, brow=lerp(-.9, .6, k), arms=(lerp(.7, 2.0, k), lerp(.7, 2.0, k)), blink=9 if k else .08)
        cam((lerp(-.85, .05, ease(u)), lerp(-.35, -1.05, ease(seg(u, .4, .8))), lerp(1.75, 1.45, u)), (lerp(-.35, .12, ease(seg(u, .4, .8))), 2.1, lerp(1.75, 1.35, ease(seg(u, .4, .8)))), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim
