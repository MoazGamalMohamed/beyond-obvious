"""FILM 10, scene 13: two scientists in the hotel. One swears by the flood, the other by quiet mud; nobody knows yet, and that is the most beautiful answer.

Lines: 0 B why are these two quarrelling? they disturb the guests! | 1 Z two scientists. The first says: it was a great flood! | 2 B and what is his proof? | 3 Z near Sicily more than three hundred hills, carved by the water. All in one direction | 4 B well. And the second? | 5 Z he says: we drilled near the door, and found quiet mud. No flood here!
6 B and who is right? | 7 Z we don't know yet. And not all of it dried up either: about seventy per cent went | 8 B we don't know?! is this the answer of a scientist? | 9 Z it is the most beautiful answer. It means that the story is not over | 10 B then they will stay another week. Excellent!
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import norse as N
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1008_thirst import WTR, WOOD, FOA, glass, seabox
    from f1012_flood import drops
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_fence",)
SOURCES = [(3, 3, "Kirkham et al. 2025"), (5, 5, "IODP Exp. 401"), (7, 7, "CNRS 2024")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_fence)), dict(t0=w(1) - .3, f=live(s_jug)), dict(t0=w(2) - .3, f=live(s_proof)), dict(t0=w(3) - .3, f=live(s_hills)), dict(t0=w(4) - .3, f=live(s_second)), dict(t0=w(5) - .3, f=live(s_quiet)),
        dict(t0=w(6) - .3, f=live(s_right)), dict(t0=w(7) - .3, f=live(s_seventy)), dict(t0=w(8) - .3, f=live(s_answer)), dict(t0=w(9) - .3, f=live(s_open)), dict(t0=w(10) - .3, f=live(s_week))]


class Geo:
    """A geologist. kind 0: flood, orange raincoat, red moustache like a wave; kind 1: mud, green coat, round glasses, grey bun. Umbrella in the hand towards the other."""

    def __init__(self, kind, loc=(0, 0, 0), rot=0., s=1.6, umb=True):
        c = ((.78, .21, .01), (.02, .20, .15))[kind]
        F = self.F = TB.Farmer(loc, rot, c, s, False)
        self.E, self.H, self.kind = F.E, F.H, kind
        ct = K.pbr("gct%d" % kind, c, .35, coat=.6)
        V.lathe("co", [(.225, -.01), (.232, .02), (.215, .14), (.196, .32), (.128, .50), (.08, .565)], ct, F.B, n=44, sy=.90)
        for k in range(3):
            K.prim("uv_sphere", "co", H_.GOLD(), F.B, loc=(0, -.200 + .012 * k, .10 + .11 * k), radius=.016, segments=14, ring_count=10)
        if kind == 0:
            ha = K.pbr("gha0", (.62, .16, .02), .7, bump=.8, bscale=40)
            K.tube("co", [(-.13, -.165, .075), (-.06, -.195, .115), (0, -.185, .10), (.06, -.195, .115), (.13, -.165, .075)], .030, ha, F.H, [.3, 1.2, .8, 1.2, .3])
            V.lathe("co", [(.225, 0), (.22, .02), (.165, .03), (.155, .13), (.06, .19), (0, .195)], ct, F.H, n=44).location = (0, .01, .245)      # a sou'wester
        else:
            ha = K.pbr("gha1", (.72, .70, .64), .7, bump=.8, bscale=40)
            K.prim("ico_sphere", "co", ha, F.H, loc=(0, .035, .215), scale=(.176, .160, .148), subdivisions=4)
            K.prim("ico_sphere", "co", ha, F.H, loc=(0, .05, .40), scale=(.075, .075, .070), subdivisions=4)
            for q in (-1, 1):
                K.prim("torus", "co", H_.GOLD(), F.H, loc=(q * .058, -.180, .185), rot=(PI / 2, 0, 0), major_radius=.050, minor_radius=.007, major_segments=40)
        self.um = None
        if umb:
            q, A = F.arms[1 if kind == 0 else 0]
            U = self.um = K.empty("um", (q * .082, -.055, -.285), A)
            K.tube("co", [(0, 0, .16), (.0, 0, .0), (0, 0, -.75)], .013, WOOD(), U)
            V.lathe("co", [(.010, -.80), (.030, -.70), (.062, -.32), (.050, -.10), (.02, -.05)], K.pbr("ucl%d" % kind, ((.80, .10, .02), (.90, .62, .10))[kind], .6, bump=.4, bscale=20), U, n=16, wave=.12, k=8)

    def pose(self, t, **k):
        self.F.pose(t, **k)


def bar(level=.62, sunx=9., back=0):
    """The hotel bar after the flood: counter, shelves, lamps, and the sea up to the hips."""
    H_.air("dusk", tgt=(0, 0, 1.2), sunx=sunx, y=70, z=-6)
    WS = N.Sea((.01, .28, .30), 24, -8, 60, 180, 150, .35)
    WS.o.location.z = level
    for x in (-3.2, -1.1, 1.1, 3.2):
        K.prim("cube", "ba", K.pbr("bpo", (.92, .84, .66), .7), None, loc=(x, 2.4, 1.5), scale=(.10, .10, 1.8), size=2, bevel=.02)
    K.prim("cube", "ba", K.pbr("brf", (.72, .20, .05), .7, bump=.3, bscale=20), None, loc=(0, 2.0, 3.30), scale=(3.7, 1.0, .07), size=2, bevel=.02)
    for i in range(24):
        K.prim("cylinder", "ba", K.pbr("brs%d" % (i % 2), ((.58, .10, .015), H_.CREAM)[i % 2], .8), None, loc=(-3.6 + .313 * i, 1.0, 3.20), rot=(PI / 2, 0, 0), radius=.157, depth=.03, vertices=30)
    if back == 1:                                                                         # the hotel looks over the shoulder, up to its first floor in the sea
        H_.Hotel((-1.5, 9.5, -1.6), 1.25, .25)
    if back == 2:                                                                         # seen from the hotel: the walls of the basin and palms that stand in water
        H_.walls(46, 7, 70, 150)
        H_.Hotel((5.2, 12, -1.9), 1.1, -.45)
    LB = []
    for i in range(7):
        LB.append(K.prim("uv_sphere", "lb", K.pbr("lbm", (1, .80, .4), .4, emit=(1, .66, .24), es=6.), None, loc=(-3 + i, 1.05, 2.92), radius=.06, segments=16, ring_count=10))
        K.tube("ls", [(-3 + i, 1.05, 3.2), (-3 + i, 1.05, 3.05), (-3 + i, 1.05, 2.95)], .008, K.pbr("blk", (.02, .02, .02), .8))
    if back == 1:
        return WS
    K.prim("cube", "ba", WOOD(), None, loc=(0, 2.3, .85), scale=(2.6, .22, .50), size=2, bevel=.03)
    K.prim("cube", "ba", H_.GOLD(), None, loc=(0, 2.22, 1.37), scale=(2.7, .32, .025), size=2, bevel=.01)
    q = random.Random(3)
    for i in range(13):
        c = ((.90, .42, .03), (.02, .40, .34), (.70, .10, .02), (.90, .70, .16))[q.randrange(4)]
        h = q.uniform(.34, .5)
        V.lathe("bo", [(0, 0), (.075, 0), (.08, h * .5), (.03, h * .72), (.028, h), (0, h)], K.pbr("bot%.2f" % c[0], c, .08, coat=1., alpha=.85, emit=c, es=.35), None, n=30).location = (-2.4 + .4 * i, 2.35, 1.395)
    K.light("AREA", (0, -.4, 3.0), 42, (1, .74, .40), 2, (0, .6, 1)).visible_glossy = False
    return WS


def s_fence(S, T):
    """Two scientists fence with closed umbrellas on two bar tables in the flooded bar: clack, clack, the points cross over his cap; he ducks with a tray of glasses."""
    WS = bar()
    A, B = Geo(0, (-.95, .10, .92), .9), Geo(1, (.95, .10, .92), -.9)
    for x in (-.95, .95):
        K.prim("cylinder", "tb", WOOD(), None, loc=(x, .10, .89), radius=.48, depth=.06, vertices=60, bevel=.015)
        K.prim("cylinder", "tb", WOOD(), None, loc=(x, .10, .4), radius=.06, depth=1., vertices=24)
    b = H_.burghi()
    TR = K.empty("tr", (0, 0, 0))
    K.prim("cylinder", "tr", K.pbr("dms", (.78, .74, .62), .18, .95), TR, radius=.26, depth=.018, vertices=60)
    for i in range(4):
        glass(TR, (.13 * math.cos(i * 1.57), .13 * math.sin(i * 1.57), .01), .17, fill=.7, mat=K.pbr("lem", (1, .74, .08), .06, coat=1., alpha=.85, emit=(1, .6, .05), es=.3))
    SK, AA = W.Dots(24, (1, .74, .3), 7., "spk"), [(random.Random(i).uniform(0, 6.28), random.Random(i + 30).uniform(.4, 1.3)) for i in range(24)]
    per = .42
    F = H_.A.fish(None, (1, .42, .03), (.95, .90, .75), 1.4, 1)

    def anim(t, lt, u):
        WS.move(t)
        c = (lt / per) % 1
        i = int(lt / per)
        st = math.sin(PI * min(1, c * 1.6)) ** 2
        up = i % 2
        for G, q in ((A, 1), (B, -1)):
            mine = (up == 0) == (q > 0)
            sw = lerp(1.25, 1.75, st if mine else .5 * st)
            G.pose(t, look=(.6 * q * .5, .1), wide=.3, mouth=.3 + .6 * abs(math.sin(lt * 11 + q)), arms=((.7 + .5 * st, sw) if q > 0 else (sw, .7 + .5 * st)), nod=.05, lean=.10 * st * mine, hop=.10 * st * mine, turn=q * .1, blink=lt - .9 - .3 * q)
            G.E.location.x = -q * .95 + q * .10 * st * mine
            G.F.arms[1 if q > 0 else 0][1].rotation_euler.y = .25 * math.sin(lt * 9 + q)
        v = c * per - .16
        SK.set([(.0 + r * math.cos(a) * v * 2, -.45, 1.72 + r * math.sin(a) * v * 2 - 3 * v * v) for a, r in AA], [.009 * (0 < v < .22) + .0001] * 24)
        s = T.amp(t, "B")
        place(b, .0, .35, .30 + .02 * math.sin(lt * 3), .1 * math.sin(lt * 4))
        C.act(t, s, look=(.7 * (1 if up else -1), .7), wide=.7, brow=-.8, yaw=.12 * (1 if up else -1), nod=.02, arms=(1.2, 1.5), blink=lt - 1.5)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        TR.location, TR.rotation_euler = (p.x + .08, p.y - .10, p.z + .06), (.05 * math.sin(lt * 7), .10 * math.sin(lt * 5), 0)
        F[1](lt)
        F[0].location, F[0].rotation_euler.z = (lerp(2.4, -2.4, u), -1.0, .50 + .10 * math.sin(lt * 4)), 0
        cam((lerp(-2.2, .7, ease(u)), lerp(-4.0, -4.6, u), lerp(1.3, 1.9, u)), (lerp(-.1, .05, u), .3, lerp(1.55, 1.62, u)), 22, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_jug(S, T):
    """The first: it was a great flood! He stands on the counter with a jug as big as himself and tips it over the model of the sea, a cake of salt with sugar mountains; the wave runs along the counter, out over the edge, over the second one's glasses."""
    WS = bar(.35, -10)
    K.prim("cube", "ct", WOOD(), None, loc=(0, .10, .60), scale=(2.1, .55, .28), size=2, bevel=.03)
    K.prim("cube", "ct", H_.GOLD(), None, loc=(0, .05, .895), scale=(2.18, .64, .022), size=2, bevel=.01)
    n, m = 130, 50
    X, Y = np.meshgrid(np.linspace(-1.05, 1.25, n), np.linspace(-.48, .52, m))
    f = np.array([[K.fbm(x * 2.4, y * 2.4, 3, 5) for x in X[0]] for y in Y[:, 0]])
    a = (((X - .1) / .98) ** 2 + (Y / .40) ** 2)
    Z = .92 + .20 * np.clip((a - .72) / .3, 0, 1) * (1 + .7 * f) + .02 * f
    G = K.mesh("md", np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], TB.painted("mdm", .9, .5, 14.), None)
    TB.paint(G, lambda c, nn: TB.mix((.96, .92, .80), (.70, .36, .12), seg(c.z, .95, 1.10)))
    WT = K.mesh("wt", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], WTR(), None)
    A = Geo(0, (-1.62, .15, .915), .9, 1.35, umb=False)
    B = Geo(1, (1.95, -.25, .10), -.8, 1.6, umb=False)
    JG = K.empty("jg", (0, 0, 0))
    V.lathe("jg", [(0, 0), (.17, .0), (.25, .12), (.24, .30), (.15, .44), (.17, .54), (.19, .54), (.165, .44), (.26, .30)], K.pbr("jgm", H_.TURQ, .2, coat=1.), JG, n=60)
    K.tube("jg", [(-.14, 0, .48), (-.36, 0, .42), (-.36, 0, .22), (-.24, 0, .12)], .032, K.pbr("jgm", H_.TURQ, .2, coat=1.), JG)
    ST = K.mesh("st", [(0, 0, 0)] * (24 * 10), [(j * 10 + i, j * 10 + (i + 1) % 10, (j + 1) * 10 + (i + 1) % 10, (j + 1) * 10 + i) for j in range(23) for i in range(10)], WTR(), None)
    SP = drops(40, 23, .04)
    z = H_.ziad((.55, 1.45, .10), -.1)
    d = T.we(1) - T.w(1) + .3
    h0 = d * .52

    def anim(t, lt, u):
        WS.move(t)
        v = max(0, lt - h0)
        k = ease(seg(lt, h0 - .35, h0))
        fr = -1.1 + 3.2 * v
        lv = np.where(X < fr, .92 + .075 + .10 * np.exp(-((X - fr + .15) / .14) ** 2) * (fr < 1.3) + .008 * np.sin(X * 20 + t * 9), .5)
        WT.data.vertices.foreach_set("co", np.stack([X, np.where(X < fr, Y, Y * .8), lv], -1).astype(np.float32).ravel())
        WT.data.update()
        w = math.sin(lt * 9)
        A.pose(t, look=(.4, .2 - .6 * k), wide=.4 + .5 * k, mouth=T.amp(t, "Z") * 1.1 * seg(lt, h0 - .4, h0 - .2), arms=(2.0 - .4 * k, 2.0 - .4 * k), nod=.10 * k, hop=.05 * abs(w) * (1 - k), blink=lt - .8)
        JG.location, JG.rotation_euler = (-1.30 + .14 * k, .02, lerp(1.72, 1.62, k)), (0, 1.95 * k, 0)
        q = seg(v, 0, .18) * (1 - seg(v, 1.4, 1.8))
        co = []
        bpy.context.view_layer.update()
        L = JG.matrix_world @ Vector((.10, 0, .54))
        for j in range(24):
            g = j / 23 * min(1, v / .25 + .001)
            r = .075 * q * (1 + .2 * math.sin(j - t * 20)) + .0005
            cx, cz = L.x + .34 * g, L.z - (L.z - .95) * g * g
            for i in range(10):
                a_ = i * 2 * PI / 10
                co += (cx + r * math.cos(a_) * .7, L.y + r * math.sin(a_) * 1.5, cz + r * math.cos(a_) * .7)
        ST.location.z = 0 if q > 0 else -30
        ST.data.vertices.foreach_set("co", co)
        ST.data.update()
        hit = max(0, v - .75)
        for o, a_, x, y, r in SP:
            g = hit * 1.2 - .5 * a_
            ok = 0 < g < .8
            o.location = (1.30 + 1.1 * g + .2 * x, -.05 + .35 * y, 1.05 + 1.6 * g * (1 + .3 * x) - 4. * g * g) if ok else (0, 0, -30)
            o.scale = (r * 1.3,) * 3
        B.pose(t, look=(-.6, .1), wide=1. * (hit > 0), mouth=.6 * (hit > 0), arms=(1.0 + 1.4 * seg(hit, 0, .2), 1.0 + 1.4 * seg(hit, 0, .2)), lean=-.18 * seg(hit, 0, .2), blink=hit - .05 if hit else lt - .6)
        hands(z, HANG, ((.40, -.30, 1.02, .1, .6), (-.50, -.32, 1.30, .3, .3)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.08, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(1.6, -.1, ease(u)), lerp(-3.9, -4.3, u), lerp(2.2, 1.85, u)), (lerp(.0, .22, u), .2, lerp(1.30, 1.32, u)), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_proof(S, T):
    """And his proof? The hotel detective: a desk lamp full in the first one's face, a hat pulled down, the eyes narrow; the moustache drips."""
    K.world((.02, .02, .018), 1)
    H_.gradient((0, 6, 0), (30, 8), [(0, (.10, .045, .015)), (1, (.01, .02, .022))], .9)
    K.prim("cube", "tb", WOOD(), None, loc=(0, 0, .42), scale=(1.6, .5, .42), size=2, bevel=.03)
    A = Geo(0, (.78, .30, .60), -.55, 1.6, umb=False)
    b = H_.burghi()
    LP = K.empty("lp", (-.05, -.05, .84))
    g = H_.GOLD()
    K.prim("cylinder", "lp", g, LP, loc=(0, 0, .02), radius=.13, depth=.04, vertices=50, bevel=.01)
    K.tube("lp", [(0, 0, 0), (-.16, 0, .30), (.02, 0, .56)], .018, g, LP)
    SH = K.empty("sh", (.04, 0, .58), LP)
    V.lathe("lp", [(.04, .10), (.08, .08), (.17, -.10), (.16, -.10), (.07, .07), (0, .08)], K.pbr("lpm2", (.03, .28, .20), .3, coat=.8), SH, n=50)
    K.prim("uv_sphere", "lp", K.pbr("lpb", (1, .86, .5), .4, emit=(1, .72, .30), es=9.), SH, loc=(0, 0, -.03), radius=.055, segments=24, ring_count=14)
    LS = K.light("SPOT", (0, 0, 0), 160, (1, .82, .50), .05, (.8, .2, 1.4), angle=70, blend=.5)
    K.light("AREA", (-2.4, -2.6, 2.6), 60, (1, .80, .55), 1.4, (-.7, 0, 1.2)).visible_glossy = False
    K.light("AREA", (2.6, 1.6, 2.6), 60, (.30, .95, .80), 1.4, (.7, .3, 1.3)).visible_glossy = False
    DR = [(K.prim("uv_sphere", "dr", WTR(), None, segments=12, ring_count=8, radius=.02), i / 5) for i in range(5)]

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .4))
        SH.rotation_euler = (0, lerp(0, -1.0, k) + .04 * math.sin(lt * 7), 0)
        bpy.context.view_layer.update()
        p = SH.matrix_world.translation
        LS.location = p
        LS.rotation_euler = (Vector((.80, .10, 1.42)) - p).to_track_quat("-Z", "Y").to_euler()
        LS.data.energy = 30 + 150 * k
        A.pose(t, look=(-.5, .0), wide=1. * k, mouth=.15, arms=(.5 + 1.2 * k, .5 + 1.2 * k), lean=-.06 * k, blink=lt - .42)
        for i, (o, a) in enumerate(DR):
            f = (lt * 1.1 + a) % 1
            o.location = (.74 + .07 * (i % 3 - 1), .02, 1.50 - .55 * f * f)
        place(b, -.80, .15, .24, .75)
        b.rotation_euler.x = .14
        C.act(t, T.amp(t, "B"), look=(.6, .05), wide=-.5, brow=-1., yaw=-.05, nod=.0, arms=(1.0, 1.5), blink=lt - 1.1)
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.1, -2.7, u), lerp(1.7, 1.35, u)), (lerp(-.08, .06, u), 0, lerp(1.32, 1.35, u)), 25, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_hills(S, T):
    """More than three hundred hills, all in one direction: a flight over the floor of the sea by night light: long backs of rock like a herd of whales, row behind row, every nose to the north-east; Ziad's little lamp boat between them."""
    K.world((.006, .05, .06), 1)
    H_.gradient((0, 40, -2), (140, 26), [(0, (.02, .22, .22)), (.35, (.01, .11, .13)), (1, (.003, .03, .04))], 1.)
    q = random.Random(8)
    P = []
    k = 0
    while len(P) < 310 and k < 40000:
        k += 1
        x, y = q.uniform(-26, 26), q.uniform(-5, 40)
        L, w_, h_ = q.uniform(1.3, 2.4), q.uniform(.34, .55), q.uniform(.35, .85)
        if all(((x - a) * .8 + (y - b) * .6) ** 2 / 4.6 + ((x - a) * -.6 + (y - b) * .8) ** 2 / .9 > 1 for a, b, *_ in P):
            P.append((x, y, L, w_, h_))
    n, m = 420, 330
    X, Y = np.meshgrid(np.linspace(-26, 26, n), np.linspace(-6, 40, m))
    Z = np.zeros_like(X)
    for x, y, L, w_, h_ in P:
        a, b_ = (X - x) * .8 + (Y - y) * .6, (X - x) * -.6 + (Y - y) * .8
        l = np.where(a > 0, a / (L * .55), a / (L * 1.25))                                 # blunt nose, long tail
        r = l * l + (b_ / (w_ * np.clip(1 + .35 * l, .35, 1.2))) ** 2
        Z = np.maximum(Z, h_ * np.clip(1 - r, 0, 1) ** .6)
    fb = np.array([[K.fbm(x * .5, y * .5, 2, 4) for x in np.linspace(-26, 26, 105)] for y in np.linspace(-6, 40, 83)])
    from numpy import interp
    fx = np.stack([interp(np.linspace(0, 104, n), np.arange(105), r) for r in fb])
    fb = np.stack([interp(np.linspace(0, 82, m), np.arange(83), fx[:, i]) for i in range(n)], 1)
    Z = Z * (1 + .3 * fb) + .14 * fb
    G = K.mesh("gd", np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], TB.painted("hlq", .9, .6, 6.), None)
    TB.paint(G, lambda c, nn: TB.mix((.16, .24, .20), (.80, .50, .20), seg(c.z, .05, .40)))
    K.light("SUN", (0, 0, 9), 1.5, (.55, 1, .86), .05, None).rotation_euler = (.9, .75, 0)
    BO = K.empty("bo", (0, 0, 0))                                                          # a round diving boat with a lamp
    K.prim("uv_sphere", "bo", K.pbr("bom", (.92, .50, .04), .3, coat=.8), BO, scale=(.42, .55, .40), segments=60, ring_count=36)
    K.prim("uv_sphere", "bo", K.pbr("bog", (.6, .95, .85), .03, coat=1., alpha=.22), BO, loc=(0, -.05, .22), scale=(.33, .36, .36), segments=50, ring_count=30)
    K.prim("torus", "bo", K.pbr("prt", H_.RED, .55), BO, loc=(0, 0, .02), scale=(1, 1.3, 1), major_radius=.43, minor_radius=.05, major_segments=60)
    z = H_.ziad((0, .02, -.62), PI, )
    z.scale = tuple(.42 * s for s in z.scale)
    LS = K.light("SPOT", (0, 0, 0), 900, (1, .82, .48), .1, (0, 3, 0), angle=46, blend=.6)
    LP = K.light("POINT", (0, 0, 0), 5, (1, .78, .45), .1)
    PR = K.empty("pr", (0, -.62, 0), BO)
    for k_ in range(3):
        K.prim("cube", "bo", H_.GOLD(), PR, loc=(.10 * math.cos(k_ * 2.09), 0, .10 * math.sin(k_ * 2.09)), rot=(.4, -k_ * 2.09, 0), scale=(.10, .01, .035), size=2)
    mv = H_.A.bubbles(40, ((-3, 3), (0, 9), (.3, 5)), 5)

    def anim(t, lt, u):
        mv(t)
        y = lerp(-1.0, 6.5, u)
        x = lerp(-1.0, .9, u) + .3 * math.sin(lt * 1.2)
        zz = 1.55 + .15 * math.sin(lt * 1.6)
        BO.location, BO.rotation_euler = (x, y, zz), (-.10, .12 * math.cos(lt * 1.2), -.25)
        PR.rotation_euler.y = lt * 22
        z.location, z.rotation_euler = (x, y + .02, zz - .52), (-.05, 0, PI - .25)
        hands(z, HANG, ((.30, -.30, 1.0, .1, .5), (-.30, -.30, 1.0, .1, .5)), 1)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.7 * math.sin(lt * 1.1), blink=lt - 1.2)
        S3.wear(z)
        LS.location = (x, y + .5, zz - .1)
        LS.rotation_euler = (Vector((x + 1.2, y + 5, 0)) - Vector(LS.location)).to_track_quat("-Z", "Y").to_euler()
        LP.location = (x, y - .5, zz + .7)
        k = ease(u)
        cam((x + lerp(1.6, -.8, k), y + lerp(-3.4, -5.4, k), zz + lerp(.5, 2.7, k)), (x + lerp(.0, .6, k), y + 3.2, lerp(1.0, .3, k)), 21, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_second(S, T):
    """Well. And the second? The bar stools turn: he spins round on his wheel, there she sits, arms crossed, umbrella open over her against the drops of the first one, and one eyebrow like a roof."""
    WS = bar(.40, 10, 2)
    B = Geo(1, (.75, .35, .62), -.35, 1.65, umb=False)
    PS = H_.parasol((.98, .45, .85), 1.45, .62, (.90, .62, .10), H_.CREAM, (0, .10))
    K.prim("cylinder", "st", K.pbr("prt", H_.RED, .55), None, loc=(.75, .35, .58), radius=.36, depth=.09, vertices=50, bevel=.02)
    K.prim("cylinder", "st", H_.GOLD(), None, loc=(.75, .35, .2), radius=.05, depth=.8, vertices=24)
    b = H_.burghi()
    RN = drops(40, 29, .022)

    def anim(t, lt, u):
        WS.move(t)
        k = ease(seg(lt, .1, .65))
        place(b, -.72, .15, .12, lerp(-2.6, .55, k) + .3 * math.sin(lt * 9) * math.exp(-4 * max(0, lt - .65)) * (lt > .65))
        C.act(t, T.amp(t, "B"), look=(.6 * k, .1), wide=.3, brow=.8, yaw=.05, tilt=.08, arms=(1.2, lerp(1.1, 1.75, k)), blink=lt - .9)
        B.pose(t, look=(-.6, .1), wide=-.1, mouth=.08, arms=(1.1, 1.1), nod=.06 * math.sin(lt * 4), yaw=-.25, blink=lt - 1.1)
        for o, a, x, y, r in RN:
            f = (lt * 2 + a) % 1
            X_ = .98 + 1.1 * x
            top = 3.0
            bot = 2.20 if abs(x) < .55 else .45
            o.location, o.scale = (X_, .45 + .55 * y, lerp(top, bot, f * f)), (r * .7, r * .7, r * 1.8)
        cam((lerp(-1.4, .4, ease(u)), lerp(-3.6, -3.4, u), lerp(1.2, 1.6, u)), (lerp(-.1, .10, u), .2, lerp(1.35, 1.42, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_quiet(S, T):
    """We drilled near the door and found quiet mud. She rolls in a cradle; under the blanket lies a long core of mud, fine line on fine line, not one disturbed; a snail sleeps on it. She puts a finger to her lips: no flood here."""
    WS = bar(.35, 8, 1)
    K.prim("cube", "fl", WOOD(), None, loc=(0, .1, .42), scale=(2.6, 1.0, .06), size=2, bevel=.02)
    CR = K.empty("cr", (.10, -.10, .95))
    wd = WOOD()
    for x in (-.82, .82):
        n = 20
        K.mesh("cr", [(x, -.42, .28), (x, .42, .28)] + [(x, .42 * math.cos(PI * i / n), .28 - .55 * math.sin(PI * i / n)) for i in range(n + 1)], [tuple(range(1, n + 3))], wd, CR, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
        K.tube("cr", [(x, -.50, -.22), (x, 0, -.36), (x, .50, -.22)], .035, wd, CR)
    for i in range(9):
        a = PI * (.06 + .88 * i / 8)
        K.tube("cr", [(-.82, .40 * math.cos(a), .24 - .50 * math.sin(a)), (0, .40 * math.cos(a), .24 - .50 * math.sin(a)), (.82, .40 * math.cos(a), .24 - .50 * math.sin(a))], .025, wd, CR)
    n, m = 200, 36
    v = []
    for i in range(n + 1):
        x = lerp(-.74, .74, i / n)
        for j in range(m):
            a = 2 * PI * j / m
            v.append((x, .17 * math.cos(a), .10 + .17 * math.sin(a)))
    CO = K.mesh("pl", v, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)] + [tuple(range(m))[::-1], tuple(range(n * m, n * m + m))], TB.painted("cor", .8, .15, 20.), CR)
    TB.paint(CO, lambda c, nn: TB.mix((.62, .46, .26), (.24, .16, .09), seg(math.sin(c.x * 95 + 2 * math.sin(c.x * 7)), -.1, .5)))
    K.prim("ico_sphere", "cr", K.pbr("plw", (.95, .90, .78), .9, bump=.4, bscale=30), CR, loc=(-.62, 0, -.02), scale=(.20, .30, .09), subdivisions=4)
    nn_, mm = 40, 24
    BL = K.mesh("bk", [(0, 0, 0)] * (nn_ * mm), [(j * nn_ + i, j * nn_ + i + 1, (j + 1) * nn_ + i + 1, (j + 1) * nn_ + i) for j in range(mm - 1) for i in range(nn_ - 1)], K.pbr("blk2", (.02, .30, .28), .95, bump=.8, bscale=40, col2=(.02, .22, .21), cscale=3), CR)
    B = Geo(1, (-1.05, .75, .48), .55, 1.6, umb=False)
    ZZ = [K.tube("zz", [(-.06, 0, .06), (.06, 0, .06), (-.06, 0, -.06), (.06, 0, -.06)], .014, K.pbr("zzm", (1, .85, .5), .5, emit=(1, .7, .3), es=.8), None) for _ in range(3)]
    z = H_.ziad((1.55, .85, .40), -.5)
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        WS.move(t)
        rk = .13 * math.sin(lt * 2.4)
        CR.rotation_euler = (rk, 0, 0)
        br = .012 * math.sin(lt * 1.8)
        co = []
        for j in range(mm):
            for i in range(nn_):
                a = PI * i / (nn_ - 1)
                x = lerp(-.10, .76, j / (mm - 1))
                r = .195 + br + .012 * math.sin(x * 22 + i * .4)
                co += (x, r * 1.12 * math.cos(a), .105 + r * math.sin(a) * 1.05)
        BL.data.vertices.foreach_set("co", co)
        BL.data.update()
        k = ease(seg(lt, d * .62, d * .72))
        B.pose(t, look=(lerp(.5, 0, k), lerp(-.5, .1, k)), wide=0, mouth=.1, arms=(lerp(1.1, 2.55, k), 1.25 + .2 * rk), nod=.12 * (1 - k), yaw=lerp(.15, -.5, k), blink=lt - 1.3)
        for i, o in enumerate(ZZ):
            f = (lt * .55 + i / 3) % 1
            s = (.6 + .9 * f) * math.sin(PI * f) + .0005
            o.location, o.scale = (.02 + .25 * f, -.15, 1.32 + .55 * f), (s,) * 3
        hands(z, HANG, ((.34, -.22, 1.0, .1, .7), (-.46, -.42, 1.10, .2, .3)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.3, lids=.2, jaw=T.amp(t, "Z") * .8, yaw=-.20, pitch=.15, blink=lt - 1.8)
        S3.wear(z)
        cam((lerp(1.5, -.3, ease(u)), lerp(-3.4, -3.2, u), lerp(1.8, 1.65, u)), (lerp(.15, .02, u), .1, lerp(1.20, 1.25, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_right(S, T):
    """And who is right? He between the two noses like at tennis: left, right, left, faster and faster, until his head turns all the way round on its spring."""
    WS = bar(.45, -9, 2)
    A, B = Geo(0, (-1.0, .1, .60), 1.0, 1.75, umb=False), Geo(1, (1.0, .1, .60), -1.0, 1.75, umb=False)
    b = H_.burghi()
    HD = bpy.data.objects["b_head"]
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        WS.move(t)
        g = 7 * lt + 4 * lt * lt
        sd = math.sin(g)
        for G, q in ((A, 1), (B, -1)):
            on = max(0, -sd * q)
            G.pose(t, look=(.5, 0), wide=.3 + .5 * on, mouth=on * (.5 + .5 * abs(math.sin(lt * 19))), arms=(1.3 + .7 * on * math.sin(lt * 14), 1.3 - .7 * on * math.sin(lt * 14)), lean=.13 * on, hop=.03 * on, blink=lt - .8 - .5 * (q > 0))
        s = T.amp(t, "B")
        place(b, 0, .25, .25, 0)
        spin = 2 * PI * 2 * ease(seg(lt, d * .55, d * .95))
        C.act(t, s, look=(.7 * sd * (spin < .1), .1), wide=.7, brow=-.5, yaw=.7 * sd * (1 - seg(lt, d * .5, d * .6)) + spin, nod=0, arms=(1.4 + .4 * sd, 1.4 - .4 * sd), blink=lt - 1.0)
        cam((lerp(-.9, .7, ease(u)), lerp(-3.6, -3.1, u), lerp(1.9, 1.45, u)), (0, .1, lerp(1.45, 1.52, u)), 24, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_seventy(S, T):
    """We don't know yet. And not all of it dried up either: in a glass bowl the sea of the Mediterranean, ten marks at the side; it sinks past seven of them and stays; at the bottom three marks of blue, in them the fish take a breath."""
    WS = bar(.30, 9)
    K.prim("cube", "ct", WOOD(), None, loc=(.2, .10, .55), scale=(1.9, .55, .28), size=2, bevel=.03)
    K.prim("cube", "ct", H_.GOLD(), None, loc=(.2, .05, .845), scale=(1.98, .64, .022), size=2, bevel=.01)
    BW = K.empty("bw", (.42, .0, .87))
    H = 1.15
    K.prim("cylinder", "bw", K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.12), BW, loc=(0, 0, H / 2), radius=.62, depth=H, vertices=90)
    for z_ in (0, H):
        K.prim("torus", "bw", H_.GOLD(), BW, loc=(0, 0, z_), major_radius=.625, minor_radius=.022, major_segments=90)
    WT = K.prim("cylinder", "wt", WTR(.72), BW, radius=.60, depth=1, vertices=90)
    TP = K.prim("cylinder", "wt", K.pbr("wtt", (.10, .70, .66), .05, coat=1., emit=(.05, .5, .46), es=.5), BW, radius=.602, depth=.012, vertices=90)
    for i in range(1, 10):
        a = -PI / 2 - .55
        K.tube("mk", [(.628 * math.cos(a + q), .628 * math.sin(a + q), H * i / 10) for q in (0, .12, .24)], .011, K.pbr("prt", H_.RED, .55), BW)
    SN = K.prim("cylinder", "sn", H_.saltmat(3.), BW, loc=(0, 0, .02), radius=.60, depth=.04, vertices=80)
    RG = K.prim("torus", "rg", K.pbr("smn", (.95, .92, .84), .9, bump=1., bscale=30), BW, loc=(0, 0, H * .95), major_radius=.61, minor_radius=.012, major_segments=90)
    FS = [H_.A.fish(None, c, c2, .75, i) for i, (c, c2) in enumerate((((1, .42, .03), (.95, .90, .75)), ((.95, .66, .06), (.02, .24, .24)), ((.85, .12, .02), (1, .80, .5)), ((1, .42, .03), (.95, .90, .75))))]
    z = H_.ziad((-.72, .72, .22), .45)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        WS.move(t)
        k = ease(seg(lt, d * .42, d * .92))
        h = H * lerp(.95, .30, k)
        WT.scale.z, WT.location.z = h, h / 2
        TP.location.z = h
        for i, (E, mv) in enumerate(FS):
            mv(lt)
            a = lt * 1.1 + i * PI / 2
            zz = min(.87 + H * (.22 + .19 * i), .87 + h - .09 - .015 * i)
            E.location, E.rotation_euler.z = (.42 + .36 * math.cos(a), .36 * math.sin(a), zz), a - PI / 2
        p = ease(seg(lt, .3, .8))
        sh = seg(lt, .1, .4) * (1 - seg(lt, d * .30, d * .38))
        hands(z, HANG, ((lerp(.40, .46, p), -.44, lerp(1.0, lerp(1.62, 1.12, k), p) * (1 - .0 * sh), .2, .2), (-.42, -.26, 1.06 + .14 * sh, .5, .6)), 1)
        K.face(z, brows=.7 * sh, jaw=T.amp(t, "Z"), yaw=.25 * (1 - sh), pitch=lerp(0, .18, k), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.3, .7, ease(u)), lerp(-3.6, -3.0, u), lerp(1.4, 1.75, u)), (lerp(-.10, .15, u), .1, lerp(1.45, 1.38, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_answer(S, T):
    """We don't know?! He has put on a doctor's hat, turns over a whole box of answers: slips of paper fly, all of them blank."""
    WS = bar(.35, -11, 1)
    K.prim("cube", "ct", WOOD(), None, loc=(0, -.10, .45), scale=(1.5, .42, .28), size=2, bevel=.03)
    K.prim("cube", "ct", H_.GOLD(), None, loc=(0, -.12, .745), scale=(1.56, .48, .022), size=2, bevel=.01)
    b = H_.burghi(cap=False)
    HD = bpy.data.objects["b_head"]
    HT = K.empty("ht", (0, 0, .47), HD)
    K.prim("cylinder", "ht", K.pbr("mtb", (.02, .10, .10), .7), HT, loc=(0, 0, .02), radius=.20, depth=.10, vertices=50)
    K.prim("cube", "ht", K.pbr("mtb", (.02, .10, .10), .7), HT, loc=(0, 0, .09), rot=(0, 0, .6), scale=(.27, .27, .012), size=2, bevel=.005)
    TS = K.empty("ts", (0, 0, .105), HT)
    K.tube("ht", [(0, 0, 0), (.16, -.12, .01), (.26, -.18, -.04), (.27, -.18, -.24)], .010, H_.GOLD(), TS)
    BX = K.empty("bx", (0, 0, 0))
    wd = K.pbr("bxw2", (.80, .46, .14), .7, bump=.4, bscale=8)
    for x, y, a, b_ in ((-.30, 0, .012, .20), (.30, 0, .012, .20), (0, -.20, .30, .012), (0, .20, .30, .012)):
        K.prim("cube", "bx", wd, BX, loc=(x, y, .15), scale=(a, b_, .15), size=2)
    K.prim("cube", "bx", wd, BX, loc=(0, 0, .01), scale=(.30, .20, .01), size=2)
    q = random.Random(5)
    PP = [(K.mesh("pp", [(-.13, -.045, 0), (0, -.045, .02), (.13, -.045, 0), (.13, .045, 0), (0, .045, .02), (-.13, .045, 0)], [(0, 1, 4, 5), (1, 2, 3, 4)], K.pbr("ppp%d" % (i % 2), ((.96, .92, .80), (.96, .78, .40))[i % 2], .8), None, smooth=False), q.uniform(-1, 1), q.uniform(-1, .6), q.uniform(1.6, 3.4), q.random(), q.uniform(-5, 5)) for i in range(60)]

    def anim(t, lt, u):
        WS.move(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, .15, .45))
        sh = math.sin(lt * 17) * k
        place(b, 0, .42, .28, .10 * math.sin(lt * 4))
        C.act(t, s, look=(.4 * math.sin(lt * 5), lerp(-.4, .5, seg(lt, .8, 1.1))), wide=.9, brow=-.9, yaw=.12 * math.sin(lt * 3), nod=lerp(.10, -.05, k), arms=(1.95 + .12 * sh, 1.95 + .12 * sh), blink=lt - 1.4)
        TS.rotation_euler = (0, 0, .8 * math.sin(lt * 6))
        bpy.context.view_layer.update()
        p, r = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        m = (p + r) / 2
        BX.location, BX.rotation_euler = (m.x, m.y - .16, m.z + .22), (PI * .86 * k + .1 * sh, 0, 0)
        for o, x, y, v, a, w in PP:
            f = lt - .42 - .7 * a
            if f > 0:
                g = min(f, 1.6)
                o.location = (m.x + .25 * x + 1.5 * x * g / (1 + .5 * g) + .10 * math.sin(f * 6 + a * 9), m.y - .35 + y * g * .9, max(.79 + .003 * abs(w), m.z + v * .35 * g - 1.15 * g * g))
                o.rotation_euler = (.8 * math.sin(f * 5 + w), .8 * math.cos(f * 4 + w), w + f * w * .5)
            else:
                o.location = (0, 0, -30)
        cam((lerp(1.5, -.5, ease(u)), lerp(-3.2, -3.5, u), lerp(1.3, 1.65, u)), (lerp(.05, .0, u), 0, lerp(1.42, 1.45, u)), 24, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_open(S, T):
    """The most beautiful answer: the story is not over. A great book lies open in the evening; the left page is full of small pictures in relief, the hotel, the camel, the door; the right one is empty, and out of the empty one rises, thin as breath, a ship of light, a mountain, a whale. Ziad stands at the edge of the page like at a sea."""
    H_.air("dusk", tgt=(0, 0, 1.), sunx=-3, y=70, z=-6)
    WS = N.Sea((.01, .22, .25), 26, -9, 60, 180, 150, .5)
    WS.o.location.z = -.55
    n, m = 60, 40
    for q in (-1, 1):
        v = [(q * 2.6 * i / (n - 1), lerp(-1.1, 1.9, j / (m - 1)), .28 * math.sin(PI * min(1, i / (n - 1) * 1.05)) ** .7 * (1 - .45 * i / (n - 1)) + .02) for j in range(m) for i in range(n)]
        o = K.mesh("bk", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i)[::q] for j in range(m - 1) for i in range(n - 1)], K.pbr("bpg", (.96, .90, .74), .85, bump=.2, bscale=50), None)
        for k in range(5):
            K.prim("cube", "bk", K.pbr("pgs%d" % (k % 2), ((.95, .90, .76), (.88, .80, .62))[k % 2], .9), None, loc=(q * 1.32, .4, -.05 - .06 * k), scale=(1.32 + .01 * k, 1.5, .028), size=2)
    K.prim("cube", "bk", K.pbr("bkc", (.70, .12, .03), .6), None, loc=(0, .4, -.38), scale=(2.75, 1.62, .03), size=2, bevel=.02)
    ln = K.pbr("bpl", (.25, .12, .05), .8)
    for j in range(8):
        K.tube("bk", [(-2.25, -.75 + .13 * j, .20), (-1.6, -.75 + .13 * j, .29), (-.9 - .3 * (j % 3) * .5, -.75 + .13 * j, .305)], .010, ln)
    HT = H_.Hotel((-1.75, 1.05, .26), .17, .2)
    CM = H_.Camel((-1.05, .95, .30), .3, .36)
    gl = lambda i: K.pbr("lgt%d" % i, ((1, .72, .28), (.30, 1, .82), (1, .86, .5))[i], .4, alpha=.55, emit=((1, .60, .16), (.15, .9, .7), (1, .74, .34))[i], es=1.7)
    SH = K.empty("sh", (.70, .75, .3))                                                      # a ship of light
    K.tube("lg", [(-.42, 0, .18), (-.30, 0, .02), (0, 0, -.03), (.30, 0, .02), (.45, 0, .22), (-.42, 0, .18)], .014, gl(0), SH)
    K.tube("lg", [(0, 0, 0), (0, 0, .4), (0, 0, .82)], .012, gl(0), SH)
    K.tube("lg", [(.02, 0, .80), (.34, 0, .45), (.38, 0, .22), (.02, 0, .22)], .012, gl(2), SH)
    K.tube("lg", [(-.02, 0, .72), (-.26, 0, .40), (-.02, 0, .24)], .012, gl(2), SH)
    MT = K.empty("mt", (2.05, 1.25, .25))
    K.tube("lg", [(-.6, 0, 0), (-.25, 0, .55), (-.12, 0, .45), (.10, 0, .95), (.32, 0, .5), (.42, 0, .58), (.75, 0, 0)], .014, gl(1), MT)
    WL = K.empty("wl", (1.6, .1, .3))
    K.tube("lg", [(.55, 0, .30), (.42, 0, .14), (.1, 0, .0), (-.30, 0, .02), (-.46, 0, .16), (-.30, 0, .30), (.0, 0, .30), (.35, 0, .20), (.62, 0, .34), (.72, 0, .24), (.55, 0, .30)], .013, gl(1), WL)
    SP = [K.tube("lg", [(0, 0, 0), (q * .06, 0, .16), (q * .18, 0, .20)], .011, gl(2), WL) for q in (-1, 1)]
    for o in SP:
        o.location = (-.24, 0, .32)
    D = W.Dots(80, (1, .74, .34), 5., "spk")
    A = [(random.Random(i).uniform(.3, 2.4), random.Random(i + 90).uniform(-.8, 1.6), random.Random(i + 180).random(), random.Random(i + 270).uniform(0, 6)) for i in range(80)]
    z = H_.ziad((-.15, -.45, .10), .55)
    z.scale = tuple(.78 * s for s in z.scale)
    d = T.we(9) - T.w(9) + .3

    def anim(t, lt, u):
        WS.move(t)
        for i, (E, a, h) in enumerate(((SH, .18, .55), (MT, .38, .30), (WL, .55, .85))):
            v = max(0, lt - d * a)
            k = 1 - math.exp(-3.5 * v)
            E.scale = (1.1 * k + .001,) * 3
            E.location.z = .25 + h * k * (.6 if i == 1 else 1) + .05 * math.sin(lt * 2 + i)
            E.rotation_euler = (0, .07 * math.sin(lt * 1.7 + i), -.15)
        D.set([(x + .1 * math.sin(lt * 2 + p), y, .30 + 1.8 * ((lt * .35 + a) % 1)) for x, y, a, p in A], [.010 * math.sin(PI * ((lt * .35 + a) % 1)) * seg(lt, d * .15, d * .4) + .0001 for x, y, a, p in A])
        CM.pose(t, look=(.3, .1), blink=lt - .9)
        p = ease(seg(lt, d * .25, d * .45))
        hands(z, HANG, ((.48, -.34, lerp(1.0, 1.42, p), .4, .5), (-.36, -.22, 1.02, .1, .7)), 1)
        K.face(z, brows=.6, lids=0, jaw=T.amp(t, "Z"), yaw=.20, pitch=-.06 * p, blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-2.4, .5, ease(u)), lerp(-4.4, -4.9, u), lerp(2.3, 1.7, u)), (lerp(-.4, .40, ease(u)), .4, lerp(.75, 1.0, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_week(S, T):
    """Then they stay another week. Excellent! At the desk he stamps and stamps; behind him the two sit at one table over one cake, two forks, and quarrel about the cherry."""
    WS = bar(.35, 10)
    K.prim("cube", "ct", WOOD(), None, loc=(-.65, -.25, .45), scale=(.95, .34, .30), size=2, bevel=.03)
    K.prim("cube", "ct", H_.GOLD(), None, loc=(-.65, -.28, .765), scale=(1.0, .40, .022), size=2, bevel=.01)
    BK = K.prim("cube", "bk", K.pbr("cre", H_.CREAM, .6), None, loc=(-.72, -.32, .80), rot=(0, 0, .08), scale=(.32, .22, .02), size=2, bevel=.006)
    MK = [K.prim("cylinder", "mk", K.pbr("prt", H_.RED, .55), None, loc=(-.92 + .13 * (i % 4), -.42 + .15 * (i // 4), .8215), radius=.050, depth=.003, vertices=30) for i in range(8)]
    SM = K.empty("sm", (0, 0, 0))
    V.lathe("sm", [(0, 0), (.055, 0), (.055, .03), (.02, .05), (.018, .12), (.04, .15), (.035, .19), (0, .20)], WOOD(), SM, n=30)
    b = H_.burghi()
    K.prim("cylinder", "tb", WOOD(), None, loc=(1.15, 1.0, .95), radius=.55, depth=.05, vertices=60, bevel=.012)
    K.prim("cylinder", "tb", WOOD(), None, loc=(1.15, 1.0, .5), radius=.06, depth=.9, vertices=24)
    A, B = Geo(0, (.52, 1.05, .55), .95, 1.35, umb=False), Geo(1, (1.80, 1.05, .55), -.95, 1.35, umb=False)
    CK = K.empty("ck", (1.15, .90, .975))
    for i, (r, c) in enumerate(((.24, (.96, .90, .74)), (.235, (.62, .30, .10)), (.23, (.96, .90, .74)))):
        K.prim("cylinder", "ck", K.pbr("cks%d" % (i % 2), c, .7, sss=.2), CK, loc=(0, 0, .035 + .07 * i), radius=r, depth=.07, vertices=60, bevel=.012)
    for k in range(9):
        a = k * 2 * PI / 9
        K.prim("ico_sphere", "ck", FOA(), CK, loc=(.17 * math.cos(a), .17 * math.sin(a), .225), scale=(.045, .045, .035), subdivisions=3)
    CH = K.prim("uv_sphere", "ck", K.pbr("chr", (.80, .03, .01), .12, coat=1.), None, radius=.050, segments=30, ring_count=20)
    FK = [K.empty("fk", (0, 0, 0)) for _ in range(2)]
    for E in FK:
        K.tube("fk", [(0, 0, .02), (0, 0, .14), (0, 0, .34)], .011, K.pbr("dms", (.78, .74, .62), .18, .95), E)
        for k in (-1, 0, 1):
            K.tube("fk", [(k * .018, 0, .02), (k * .020, 0, -.03), (k * .018, 0, -.08)], .006, K.pbr("dms", (.78, .74, .62), .18, .95), E)
    per = .30

    def anim(t, lt, u):
        WS.move(t)
        c = (lt / per) % 1
        i = int(lt / per)
        dn = max(0, math.sin(PI * c)) ** .7
        q = min(7, i)
        for k, o in enumerate(MK):
            o.scale = (1, 1, 1) if k < i + (c > .92) else (.001,) * 3
        s = T.amp(t, "B")
        place(b, -.72, .22, .12 + .03 * dn, .05 * math.sin(lt * 7))
        C.act(t, s, look=(.1, lerp(-.5, .1, seg(lt, .9, 1.1))), wide=.4, brow=1., yaw=.10 * math.sin(lt * 4), nod=.12 * (1 - dn), arms=(1.25 + .5 * dn, 1.2), blink=lt - 1.2)
        SM.location, SM.rotation_euler = (-.92 + .13 * (q % 4), -.42 + .15 * (q // 4), .825 + .26 * dn), (.2 * dn, 0, 0)
        tw = math.sin(lt * 8)
        for G, sg in ((A, 1), (B, -1)):
            G.pose(t, look=(.3 * 1, -.3), wide=.2, mouth=.5 * abs(math.sin(lt * 9 + sg)), arms=(1.35, 1.5) if sg > 0 else (1.5, 1.35), nod=.05, lean=.06 * tw * sg, blink=lt - .7 - .3 * sg)
        CH.location = (1.15 + .10 * tw, .90, 1.30 + .02 * math.sin(lt * 13))
        for E, sg in zip(FK, (-1, 1)):
            E.location, E.rotation_euler = (CH.location.x + sg * .05, .88, 1.30), (0, sg * 1.2, 0)
        cam((lerp(-2.0, .2, ease(u)), lerp(-3.5, -4.0, u), lerp(1.4, 1.75, u)), (lerp(-.35, .12, u), .3, lerp(1.22, 1.28, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim
