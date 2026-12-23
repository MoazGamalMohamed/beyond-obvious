"""FILM 10, scene 14: could it happen again? Breakfast on a map of tablecloth; the last door is fourteen kilometres wide, and Africa grows towards it like a fingernail.

Lines: 0 B last question. Can it happen again? | 1 Z today it is open. Its width is about fourteen kilometres | 2 B nobody touches this door! I shall put a sign on it! | 3 Z and Africa is still moving. But as slowly as nails grow
4 B I'll cut its nails! | 5 Z don't be afraid. You have a long time | 6 B and if it dried once more? | 7 Z the salt will remain as a witness, as it remained under the water today | 8 B under the swimmers... a whole desert! | 9 Z and you swim above it in summer and don't know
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
    from f1008_thirst import GLS, WTR, WOOD, FOA, seabox
    from f1012_flood import drops
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_cut",)
SOURCES = [(1, 1, "NASA Earth Observatory"), (3, 3, "USGS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_last)), dict(t0=w(1) - .3, f=live(s_wide)), dict(t0=w(2) - .3, f=live(s_sign)), dict(t0=w(3) - .3, f=live(s_nail)), dict(t0=w(4) - .3, f=live(s_cut)), dict(t0=w(5) - .3, f=live(s_time)), dict(t0=w(6) - .3, f=live(s_plug)), dict(t0=w(7) - .3, f=live(s_witness)), dict(t0=w(8) - .3, f=live(s_under)), dict(t0=w(9) - .3, f=live(s_summer))]


def cloth(x0=-1.5, x1=1.5, y0=-.8, y1=.8, z=0., n=220, m=120, gap=.045):
    """A blue tablecloth whose folds are Europe and Africa; the gate is at x = -.95, y = 0. Returns (object, height(x, y))."""
    def f(x, y):
        c1 = .14 + .10 * math.sin(x * 3.1) + .07 * math.sin(x * 7.3 + 1)                     # the coast in the north
        c2 = -.17 - .09 * math.sin(x * 2.2 + 1.) - .04 * math.sin(x * 8)
        k = seg(abs(x + .95), .0, .30)
        c1, c2 = lerp(gap / 2, c1, k), lerp(-gap / 2, c2, k)
        if x < -1.05:
            c1, c2 = c1 + .35 * seg(-x, 1.05, 1.4), c2 - .3 * seg(-x, 1.05, 1.4)
        for ix, w_, l_, s_ in ((.18, .07, .30, .5), (.72, .12, .26, .25)):                    # two peninsulas like a boot and a hand
            q = (y - .22) / l_
            if -1 < q < .4:
                c1 = min(c1, .22 - l_ * math.sqrt(max(0, 1 - ((x - ix + s_ * (y - .1)) / w_) ** 2)) if abs((x - ix + s_ * (y - .1)) / w_) < 1 else 9)
        d = max(y - c1, c2 - y)
        return d
    def h(x, y):
        d = f(x, y)
        return z + .055 * seg(d, -.01, .05) + (.045 * abs(K.fbm(x * 5, y * 5, 4, 4)) * seg(d, .03, .15) if d > 0 else .006 * math.sin(x * 26 + 5 * math.sin(y * 7)))
    X, Y = [lerp(x0, x1, i / (n - 1)) for i in range(n)], [lerp(y0, y1, j / (m - 1)) for j in range(m)]
    v = [(x, y, h(x, y)) for y in Y for x in X]
    o = K.mesh("clo", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], TB.painted("clm", .85, .35, 60.), None)

    def col(c, nn):
        d = f(c.x, c.y)
        if d < -.004:
            return (.01, .30, .32)
        if d < .018:
            return (.92, .84, .62)
        return TB.mix((.20, .36, .06), (.74, .44, .14), seg(-c.y + .10 * K.fbm(c.x * 4, c.y * 4, 1, 3), -.25, .02))
    TB.paint(o, col)
    return o, h


def breakfast(sunx=8., floor=True):
    """A terrace in the morning: the sea behind, a table with the cloth. The top is at z = .86."""
    H_.air("day", tgt=(0, 0, 1.1), sunx=sunx, y=70, z=-6)
    WS = N.Sea((.01, .26, .28), 26, 4, 60, 180, 150, .5)
    WS.o.location.z = -.7
    if not floor:
        return WS
    for i in range(10):
        for j in range(6):
            K.prim("cube", "tl", K.pbr("tl%d" % ((i + j) % 2), ((.90, .84, .68), (.70, .30, .08))[(i + j) % 2], .5, coat=.3), None, loc=(-4.05 + .9 * i, -1.6 + .9 * j, -.03), scale=(.44, .44, .03), size=2, bevel=.01)
    for i in range(23):
        K.prim("cylinder", "ra", K.pbr("cre", H_.CREAM, .6), None, loc=(-4.4 + .4 * i, 3.3, .35), radius=.04, depth=.7, vertices=20)
    K.prim("cube", "ra", K.pbr("trq", H_.TURQ, .5), None, loc=(0, 3.3, .73), scale=(4.6, .07, .035), size=2, bevel=.01)
    return WS


def tabletop():
    K.prim("cube", "tb", WOOD(), None, loc=(0, 0, .80), scale=(1.58, .86, .045), size=2, bevel=.02)
    for x in (-1.4, 1.4):
        for y in (-.7, .7):
            K.prim("cylinder", "tb", WOOD(), None, loc=(x, y, .38), radius=.05, depth=.78, vertices=24)
    c, h = cloth(z=.86)
    return c, h


def teapot(par=None):
    """The Atlantic with a handle."""
    E = K.empty("tp", (0, 0, 0), par)
    m = K.pbr("tpm", (.01, .20, .24), .15, coat=1., bump=.15, bscale=6, col2=(.02, .34, .34), cscale=3)
    V.lathe("tp", [(0, 0), (.13, 0), (.20, .07), (.21, .15), (.16, .25), (.08, .28), (.0, .285)], m, E, n=60)
    K.tube("tp", [(.17, 0, .08), (.30, 0, .13), (.34, 0, .25)], .035, m, E, [1.3, 1, .7])
    K.tube("tp", [(-.17, 0, .22), (-.33, 0, .22), (-.33, 0, .08), (-.18, 0, .06)], .022, H_.GOLD(), E)
    K.prim("uv_sphere", "tp", H_.GOLD(), E, loc=(0, 0, .30), radius=.028, segments=24, ring_count=14)
    return E


def s_last(S, T):
    """Last question. The two at breakfast over the map of cloth; he has a napkin round his neck, pours the sea out of the teapot, stops short: can it happen again? The tea stops in the spout as well."""
    WS = breakfast()
    tabletop()
    TP = teapot()
    ST = [K.prim("uv_sphere", "tea", WTR(1.), None, segments=14, ring_count=10, radius=.018) for _ in range(9)]
    for x, y in ((.95, -.45), (-.35, -.62)):
        V.lathe("cu", [(0, 0), (.05, 0), (.085, .05), (.095, .12), (.088, .12), (.075, .05), (0, .02)], K.pbr("cre", H_.CREAM, .6), None, n=50).location = (x, y, .925)
        V.lathe("cu", [(0, 0), (.10, 0), (.15, .02), (.14, .025), (.09, .008), (0, .008)], K.pbr("cre", H_.CREAM, .6), None, n=50).location = (x, y, .915)
    b = H_.burghi()
    K.mesh("np", [(-.19, 0, 0), (.19, 0, 0), (.0, -.05, -.30)], [(0, 1, 2)], K.pbr("nap", (.80, .16, .03), .9), bpy.data.objects["b_body"], loc=(0, -.34, .18), smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    z = H_.ziad((.62, 1.15, 0), -.15)
    G = H_.gull((1.25, .45, .91), .9, -.8)

    def anim(t, lt, u):
        WS.move(t)
        s = T.amp(t, "B")
        stop = ease(seg(lt, .9, 1.15))
        place(b, -.95, 1.02, .30, .30)
        C.act(t, s, look=(.4 * stop, lerp(-.5, .1, stop)), wide=.6 * stop, brow=.8 * stop, yaw=.30 * stop, tilt=.16 * stop, arms=(lerp(1.7, 1.55, stop), lerp(1.0, 2.5, ease(seg(lt, .3, .6)))), blink=lt - 1.6)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        TP.location, TP.rotation_euler = (p.x + .34, p.y - .12, p.z - .08), (0, lerp(.55, .10, stop), 0)
        bpy.context.view_layer.update()
        L = TP.matrix_world @ Vector((.36, 0, .27))
        for i, o in enumerate(ST):
            f = (lt * 2.2 + i / 9) % 1
            on = 1 - stop
            hang = (i == 0) * stop
            o.location = (L.x + .10 * f * on, L.y, L.z - (L.z - .93) * f * f * on - .02 * hang * (1 + .3 * math.sin(lt * 9)))
            o.scale = ((1, 1, 2.2) if on > .02 else (1.3, 1.3, 1.7) if hang else (.001,) * 3)
        hands(z, HANG, ((.26, -.42, 1.12, .3, .3), (-.26, -.42, 1.10, .3, .3)), 1)
        K.face(z, brows=.5 * stop, yaw=-.55, pitch=.10 * (1 - stop), blink=lt - 1.1)
        S3.wear(z)
        H_.gull_walk(G, t, 3., .8 * math.sin(lt * 2.2))
        cam((lerp(1.9, -.4, ease(u)), lerp(-2.7, -3.1, u), lerp(2.2, 2.75, u)), (lerp(.0, -.12, u), .30, lerp(1.10, 1.14, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_wide(S, T):
    """Today it is open: about fourteen kilometres. Right down on the cloth, two headlands of dough-gold land, blue between them; fourteen lumps of sugar hop across the gap one after another and make a bridge, a kilometre each; a little boat waits below."""
    WS = breakfast(-9, False)
    S_ = 9.                                                                                 # the map is a landscape here
    sea, mv = seabox(-7, 7, -7, 9, .0)
    q = random.Random(4)
    for sd in (-1, 1):
        n, m = 100, 90
        v = []
        for j in range(m):
            for i in range(n):
                y, x = lerp(-6, 9, j / (m - 1)), lerp(0, 5, i / (n - 1))
                e = .15 + .55 * (1 - math.exp(-((y - .5) / 1.6) ** 2)) + .16 * K.fbm(y * .9, sd, 0, 3)
                hh = -.4 + 1.25 * seg(x, e, e + .35) + (.9 * abs(K.fbm(x * .8, y * .6, sd + 4, 4)) + .25 * x) * seg(x, e + .2, e + 1.6)
                v.append((sd * (1.22 + x), y, hh))
        o = K.mesh("ld", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i)[::sd] for j in range(m - 1) for i in range(n - 1)], TB.painted("lnd", .9, .5, 9.), None)
        a, b_ = ((.24, .40, .06), (.80, .50, .18)) if sd > 0 else ((.80, .50, .18), (.62, .28, .08))
        TB.paint(o, lambda c, nn: TB.mix((.92, .84, .62), TB.mix(b_, a, seg(nn.z, .72, .95)), seg(c.z, .25, .55)))
    sg = K.pbr("sug", (.96, .94, .88), .55, sss=.4, bump=.8, bscale=60)
    n = 14
    CB = [K.prim("cube", "sg", sg, None, scale=(.086, .15, .10), size=2, bevel=.018) for _ in range(n)]
    BO = H_.rowboat((0, 0, 0), (0, 0, 0), .42, (.62, .14, .03))
    z = H_.ziad((2.35, 1.0, .95), -.95)
    z.scale = tuple(.62 * s for s in z.scale)
    d = T.we(1) - T.w(1) + .3

    def anim(t, lt, u):
        mv(t, 0, .7)
        WS.move(t)
        for i, o in enumerate(CB):
            a = d * (.22 + .60 * i / n)
            f = seg(lt, a, a + .32)
            x = 1.24 - 2.48 * (i + .5) / n
            arch = .86 + .50 * math.sin(PI * (i + .5) / n)
            o.location = (lerp(2.0, x, f), .5 + .5 * (1 - f), lerp(1.5, arch, f) + 1.0 * math.sin(PI * f)) if f > 0 else (0, 0, -30)
            sl = .50 * PI * math.cos(PI * (i + .5) / n) / 2.48
            o.rotation_euler = (3 * (1 - f), 4 * (1 - f) + math.atan(sl), 0)
        BO.location, BO.rotation_euler = (lerp(-.5, .35, u), lerp(-2.2, .2, u), -.04 + .03 * math.sin(lt * 3)), (.05 * math.sin(lt * 2.4), .06 * math.sin(lt * 3), PI / 2 + .1)
        p = .5 + .5 * math.sin(lt * 14)
        k = seg(lt, d * .18, d * .24) * (1 - seg(lt, d * .82, d * .88))
        hands(z, HANG, ((.34, -.38, 1.10 + .20 * p * k, .1, .3), (-.34, -.38, 1.10 + .20 * (1 - p) * k, .1, .3)), 1)
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=-.25, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.9, .6, ease(u)), lerp(-4.3, -4.9, u), lerp(1.1, 2.3, u)), (lerp(.2, .25, u), .4, lerp(1.05, .95, u)), 23, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_sign(S, T):
    """Nobody touches this door! Out on a buoy in the strait he hammers a sign, a red ring with a crossed-out finger; the buoy goes down with each blow, a gull goes up, and the last blow makes them change places."""
    H_.air("day", tgt=(0, 0, 1.3), sunx=11, y=70, z=-6)
    sea, mv = seabox(-9, 9, -6, 12, 0., 160)
    WS = N.Sea((.01, .26, .28), 26, 11, 60, 180, 150, .5)
    WS.o.location.z = -.2
    for sd in (-1, 1):
        n = 90
        v = []
        for j in range(n):
            for i in range(n):
                x, y = lerp(-1, 1, i / (n - 1)), lerp(-1, 1, j / (n - 1))
                r = math.hypot(x, y) * (1 + .35 * K.fbm(x * 2, y * 2, sd + 3, 4))
                v.append((sd * 8.2 + 5 * x, 11 + 3.6 * y, -.5 + (3.6 + .5 * sd) * (seg(1 - r, .0, .22) * .75 + .4 * max(0, 1 - r)) + .3 * K.fbm(x * 4, y * 4, sd, 4) * (r < 1)))
        o = K.mesh("rk", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], TB.painted("rkm", .95, .6, 4.), None)
        TB.paint(o, lambda c, nn: TB.mix(H_.strata(c.z, c.x, c.y, .5), (.24, .38, .06), seg(nn.z, .72, .9)))
    BU = K.empty("bu", (0, 0, 0))
    rd = K.pbr("prt", H_.RED, .55)
    V.lathe("bu", [(0, -.6), (.75, -.5), (.95, .0), (.95, .16), (.80, .24), (0, .24)], K.pbr("bum", (.88, .42, .03), .45, coat=.5), BU, n=90)
    K.prim("torus", "bu", K.pbr("cre", H_.CREAM, .6), BU, loc=(0, 0, .08), major_radius=.955, minor_radius=.05, major_segments=90)
    SG = K.empty("sg", (.42, 0, .24), BU)
    K.prim("cylinder", "sg", WOOD(), SG, loc=(0, 0, .65), radius=.035, depth=1.5, vertices=24)
    K.prim("cylinder", "sg", K.pbr("cre", H_.CREAM, .6), SG, loc=(0, -.05, 1.25), rot=(PI / 2, 0, 0), radius=.40, depth=.035, vertices=80)
    K.prim("torus", "sg", rd, SG, loc=(0, -.075, 1.25), rot=(PI / 2, 0, 0), major_radius=.37, minor_radius=.045, major_segments=80)
    bl = K.pbr("sgb", (.04, .10, .10), .7)
    K.tube("sg", [(.02, -.085, .97), (.02, -.085, 1.18), (.02, -.085, 1.42)], .050, bl, SG)                 # a pointing hand
    K.prim("cube", "sg", bl, SG, loc=(.055, -.075, 1.08), scale=(.115, .015, .085), size=2, bevel=.03)
    K.tube("sg", [(-.262, -.10, 1.512), (0, -.10, 1.25), (.262, -.10, .988)], .038, rd, SG)
    b = H_.burghi()
    HM = K.empty("hm", (0, 0, 0))
    K.tube("hm", [(0, 0, -.10), (0, 0, .15), (0, 0, .42)], .022, WOOD(), HM)
    K.prim("cylinder", "hm", K.pbr("dms", (.78, .74, .62), .18, .95), HM, loc=(0, 0, .44), rot=(0, PI / 2, 0), radius=.075, depth=.24, vertices=30, bevel=.012)
    G = H_.gull((0, 0, 0), 1.25, -.5)
    SP = drops(40, 5, .03)
    d = T.we(2) - T.w(2) + .3
    per = d / 6.

    def anim(t, lt, u):
        WS.move(t)
        mv(t, 0, 1.)
        c = (lt / per) % 1
        i = int(lt / per)
        up = math.sin(PI * min(1, c / .8)) ** .8
        hit = c / .2 if c < .2 else 1.
        sink = -.24 * math.exp(-3.5 * c) * (i > 0)
        BU.location, BU.rotation_euler = (0, 0, .10 + sink + .04 * math.sin(lt * 3)), (.03 * math.sin(lt * 2.4), .05 * math.sin(lt * 2) + .10 * math.exp(-4 * c) * (i > 0), 0)
        SG.location.z = .24 - .035 * min(i, 6)
        bpy.context.view_layer.update()
        s = T.amp(t, "B")
        o = BU.matrix_world @ Vector((-.42, .05, .24))
        place(b, o.x, o.y, o.z, .45)
        C.act(t, s, look=(.5, .3), wide=.5, brow=-1., yaw=.05, nod=.06 * (1 - up), arms=(1.3, 1.7 + 1.1 * up), blink=lt - 1.2, shake=.4 * math.exp(-6 * c) * (i > 0))
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        HM.location, HM.rotation_euler = p, (0, lerp(1.5, .15, up), 0)
        g = BU.matrix_world @ Vector((.42, 0, 1.90 - .035 * min(i, 6)))
        f = (1 - (1 - 2 * min(1, c)) ** 2) * (i > 0)
        G[0].location = (g.x, g.y, g.z + .02 + .42 * f)
        H_.gull_walk(G, t, 3 + 22 * (f > .05), .5 * math.sin(lt * 3))
        G[0].location = (g.x, g.y, g.z + .02 + .42 * f)
        for q, a, x, y, r in SP:
            v = c * per
            an = a * 6.28
            q.location = ((1.0 + 1.6 * v * (1 + .4 * x)) * math.cos(an), (1.0 + 1.6 * v) * math.sin(an), .1 + (1.7 + .7 * y) * v - 4.6 * v * v) if i > 0 else (0, 0, -30)
            q.scale = (r,) * 3
        cam((lerp(2.0, -.6, ease(u)), lerp(-3.6, -4.1, u), lerp(.7, 1.5, u)), (lerp(.1, .05, u), 0, lerp(1.35, 1.40, u)), 22, roll=lerp(-.09, .07, u))
        return {}
    return anim


def finger():
    """Africa's finger: a peninsula of sand and grass that lies in the sea like a finger, with folds at the joints, palms for hairs, and a nail. Points to +x; the tip is at x = 0. Returns the nail's empty (scale x = growth)."""
    n, m = 170, 70
    v = []
    for i in range(n):
        q = i / (n - 1)
        x = lerp(-13, 0, q)
        r = 1.45 * (1 - max(0, (x + 1.5) / 1.5) ** 2.6) ** .5 if x > -1.5 else 1.45 + .14 * math.exp(-((x + 5.2) / 1.1) ** 2) + .16 * math.exp(-((x + 10.2) / 1.2) ** 2)
        for j in range(m):
            a = PI * j / (m - 1) * 1.16 - .08 * PI
            w = -.05 * sum(math.exp(-((x + c + .16 * math.sin(a * 2)) / .07) ** 2) for c in (4.75, 5.2, 5.65, 9.8, 10.2, 10.7)) * (math.sin(a) > .1)
            k = r + w * 1.6 + .05 * K.fbm(x * .9, a * 2, 3, 4)
            v.append((x, -k * math.cos(a), .95 * k * math.sin(a) - .12))
    o = K.mesh("fg", v, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j)[::-1] for i in range(n - 1) for j in range(m - 1)], TB.painted("fgm", .9, .5, 5.), None)
    TB.paint(o, lambda c, nn: TB.mix((.94, .82, .55), TB.mix((.80, .46, .14), (.30, .40, .06), seg(K.fbm(c.x * .5, c.y * .6, 5, 4) + .25 * seg(-c.x, 3, 9), .02, .16) * seg(-c.x, 2.0, 3.2)), seg(c.z, .10, .50)))
    NL = K.empty("nl", (-1.75, 0, 0))
    n, m = 40, 40
    v = []
    for i in range(n):
        q = i / (n - 1)
        x = 2.05 * q
        for j in range(m):
            a = lerp(-1, 1, j / (m - 1))
            e = 1 - .30 * (abs(a) ** 3) * (q > .5) * (q - .5) * 2 - .28 * (1 - a * a) ** .0 * abs(a) ** 2 * (1 - q)
            xx = x * e + .30 * abs(a) ** 2 * (1 - q)
            v.append((xx, .98 * a, 1.36 - .62 * a * a - .30 * q ** 3))
    nl = K.mesh("nl", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], TB.painted("nlm", .25, .05, 5.), NL)
    nl.modifiers.new("t", "SOLIDIFY").thickness = .07
    TB.paint(nl, lambda c, nn: TB.mix((.96, .88, .66), TB.mix((.94, .62, .30), (.96, .92, .78), seg(c.x, 1.55, 1.62)), seg(c.x, .28, .36)))
    return NL


def palms(P):
    out = []
    for x, y, z_, h in P:
        E = K.empty("pa", (x, y, z_))
        K.tube("pa", [(0, 0, -.05), (.03, 0, h * .5), (.10, 0, h)], .035, K.pbr("ptr", (.40, .20, .07), .9, bump=.8, bscale=20), E, [1.2, .9, .7])
        for k in range(8):
            a = k * PI / 4
            K.tube("pa", [(.10, 0, h), (.10 + .22 * math.cos(a), .22 * math.sin(a), h + .08), (.10 + .42 * math.cos(a), .42 * math.sin(a), h - .10)], .030, K.pbr("plf%d" % (k % 2), ((.10, .30, .04), (.20, .40, .05))[k % 2], .7), E, [1.2, 1.4, .3])
        out.append(E)
    return out


def coast(x0=1.5):
    """The other side: a cliff with a white village."""
    n, m = 90, 110
    v = []
    for j in range(m):
        for i in range(n):
            y, q = lerp(-9, 12, j / (m - 1)), i / (n - 1)
            x = x0 + .35 * K.fbm(y * .7, 2, 0, 4) + .06 * y * y * .12 + 7 * q ** 1.6
            v.append((x, y, -.4 + 1.9 * seg(q, 0, .16) + (1.1 * abs(K.fbm(x * .5, y * .5, 7, 4)) + .22 * (x - x0)) * seg(q, .1, .5)))
    o = K.mesh("co", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], TB.painted("com", .95, .6, 4.), None)
    TB.paint(o, lambda c, nn: TB.mix(H_.strata(c.z, c.x, c.y, .5), (.24, .38, .06), seg(nn.z, .72, .9)))
    q = random.Random(2)
    for i in range(9):
        x, y = x0 + 1.5 + .55 * (i % 3) + q.uniform(-.1, .1), -2.2 + .85 * i
        K.prim("cube", "ho", K.pbr("hou", (.95, .90, .78), .8), None, loc=(x, y, 1.95 + .14 * (i % 3)), scale=(.22, .20, .26), size=2, bevel=.01)
        K.prim("cone", "ho", K.pbr("roo", (.72, .20, .05), .8), None, loc=(x, y, 2.31 + .14 * (i % 3)), rot=(0, 0, PI / 4), radius1=.38, radius2=0, depth=.24, vertices=4)
        K.prim("cube", "ho", H_.BLACK(), None, loc=(x - .221, y, 1.98 + .14 * (i % 3)), scale=(.004, .05, .07), size=2)


def s_nail(S, T):
    """And Africa is still moving, but as slowly as nails grow. The camera goes along a green peninsula with palms, it has folds, it has a knuckle... it has a nail! The tip reaches for the village on the other side; a snail overtakes it, looks round, yawns."""
    H_.air("day", tgt=(-3, 0, 2.), sunx=16, y=70, z=-6)
    WS = N.Sea((.01, .26, .28), 34, -9, 60, 200, 160, .5)
    WS.o.location.z = .02
    NL = finger()
    palms([(-3.4, -.5, 1.28, .75), (-4.1, .4, 1.3, .9), (-6.4, -.6, 1.28, .8), (-7.0, .3, 1.35, .95), (-7.9, -.3, 1.32, .7), (-8.7, .5, 1.25, .9), (-9.3, -.6, 1.3, .8), (-11.6, .1, 1.35, .9), (-2.9, .5, 1.22, .6)])
    coast(1.5)
    H_.Hotel((-8.2, .9, 1.05), .16, .3, sign=False)
    SN = H_.Z5.snail()
    SN["root"].scale = (.42,) * 3
    z = H_.ziad((-2.55, -.25, 1.20), .75)
    z.scale = tuple(.42 * s for s in z.scale)
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        WS.move(t)
        NL.scale.x = 1 + .035 * u
        SN["root"].location, SN["root"].rotation_euler = (lerp(-1.7, -.35, u), -.30, 1.33 - .16 * u ** 2), (0, .10 * u, PI / 2)
        H_.Z5.snail_move(SN, t, walk=1., look_=(-.6 * seg(lt, d * .6, d * .7), .1), wide=.2, blink=lt - d * .8, proud=seg(lt, d * .6, d * .7))
        hands(z, HANG, ((.44, -.30, 1.26, .3, .5), (-.36, -.22, 1.02, .1, .7)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=.1, blink=lt - 1.3)
        S3.wear(z)
        k = ease(seg(u, .0, .85))
        cam((lerp(-10.0, -.9, k), lerp(-5.0, -4.0, k), lerp(2.6, 2.7, k)), (lerp(-6.0, -.95, k), .2, lerp(1.4, 1.45, k)), lerp(20, 24, k), roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_cut(S, T):
    """I'll cut its nails! He stands on the finger with garden shears as long as a ladder, bites into the edge of the nail: the shears bend like noodles, spring back, and spin him round with them."""
    H_.air("day", tgt=(-.5, 0, 2.), sunx=-14, y=70, z=-6)
    WS = N.Sea((.01, .26, .28), 34, -9, 60, 200, 160, .5)
    WS.o.location.z = .02
    finger()
    palms([(-3.4, -.5, 1.28, .75), (-4.1, .4, 1.3, .9), (-6.4, -.6, 1.28, .8), (-7.0, .3, 1.35, .95)])
    coast(1.9)
    b = H_.burghi()
    SC = K.empty("sc", (0, 0, 0))
    st = K.pbr("dms", (.78, .74, .62), .18, .95)
    n = 24
    BL = []
    for q in (-1, 1):
        o = K.mesh("sc", [(0, 0, 0)] * (n * 4), [(i * 4 + j, i * 4 + (j + 1) % 4, (i + 1) * 4 + (j + 1) % 4, (i + 1) * 4 + j) for i in range(n - 1) for j in range(4)] + [(0, 1, 2, 3), tuple(range(n * 4 - 4, n * 4))[::-1]], st, SC, smooth=False)
        A = K.empty("sh", (0, 0, 0), SC)
        K.tube("sc", [(0, 0, 0), (-.35, 0, q * .08), (-.70, 0, q * .26)], .035, K.pbr("prt", H_.RED, .55), A)
        BL.append((o, A, q))
    K.prim("cylinder", "sc", H_.GOLD(), SC, rot=(PI / 2, 0, 0), radius=.05, depth=.12, vertices=30)
    SPK = W.Dots(30, (1, .78, .35), 8., "spk")
    AA = [(random.Random(i).uniform(0, 6.28), random.Random(i + 30).uniform(.4, 1.5)) for i in range(30)]
    d = T.we(4) - T.w(4) + .3
    h0 = d * .50

    def anim(t, lt, u):
        WS.move(t)
        v = lt - h0
        op = lerp(.50, .16, ease(seg(lt, h0 - .22, h0))) + .06 * math.sin(lt * 16) * (v < -.25)
        bend = (seg(v, 0, .35) - 1.0 * seg(v, .5, .56)) if v > 0 else 0
        wob = .5 * math.exp(-3 * max(0, v - .56)) * math.sin((v - .56) * 34) * (v > .56)
        spin = 2 * PI * ease(seg(v, .56, 1.15))
        s = T.amp(t, "B")
        place(b, -1.62, -.42, 1.13 + .10 * math.sin(PI * seg(v, .56, 1.15)), .95 + spin)
        C.act(t, s, look=(.5, -.2), wide=.4 + .6 * (v > 0), brow=-1. if v < .4 else .9, yaw=.05, nod=.08, arms=(1.55, 1.55), blink=lt - .9, shake=.8 * bend)
        bpy.context.view_layer.update()
        p, r = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        mid = (p + r) / 2
        an = spin - .10
        SC.location, SC.rotation_euler = (mid.x + .62 * math.cos(an), mid.y + .62 * math.sin(an), mid.z - .20), (0, .56, an)
        for o, A, q in BL:
            A.rotation_euler.y = q * op * .55
            co = []
            for i in range(n):
                x = 1.10 * i / (n - 1)
                a = q * op * .5
                c = (bend * 1.5 + wob) * (x ** 2)
                w_ = .085 * (1 - (i / (n - 1)) ** 2) + .006
                cx, cz = x * math.cos(a), x * math.sin(a) + c * .55 * q
                co += (cx, -.015, cz - w_ * .5, cx, .015, cz - w_ * .5, cx, .015, cz + w_ * .5, cx, -.015, cz + w_ * .5)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        SPK.set([(mid.x + 1.35 + g * math.cos(a) * max(0, v) * 2.2, mid.y - .15, mid.z - .95 + g * math.sin(a) * max(0, v) * 2.2 - 3 * max(0, v) ** 2) for a, g in AA], [.016 * (0 < v < .45) + .0001] * 30)
        cam((lerp(-.2, -1.5, ease(u)), lerp(-3.3, -3.9, u), lerp(1.9, 2.7, u)), (lerp(-.85, -.95, u), -.1, lerp(1.98, 1.95, u)), 22, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_time(S, T):
    """Don't be afraid, you have a long time. An hourglass as high as a house on the beach; instead of sand it lets one grain of salt fall, and another. Ziad has hung a hammock between its pillars and swings; the sun and the shadows go round."""
    H_.air("dusk", tgt=(0, 0, 1.5), sunx=0, y=70, z=-6, disc=False)
    WS = N.Sea((.01, .22, .25), 26, 5, 60, 180, 150, .5)
    WS.o.location.z = -.12
    K.terrain("bch", K.pbr("sfl", (.78, .46, .19), .9, bump=.6, bscale=3., col2=(.98, .86, .58), cscale=.16), (60, 14), 160, lambda x, y: .05 * K.fbm(x * .8, y * .8, 0, 3) - .25 * seg(y, 3.5, 6.5))
    HG = K.empty("hg", (0, .9, .06))
    for z_ in (.06, 4.0):
        K.prim("cylinder", "hg", WOOD(), HG, loc=(0, 0, z_), radius=1.35, depth=.14, vertices=90, bevel=.03)
        K.prim("torus", "hg", H_.GOLD(), HG, loc=(0, 0, z_), major_radius=1.35, minor_radius=.04, major_segments=90)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        V.lathe("hg", [(.05, .1), (.09, .3), (.05, .6), (.045, 1.6), (.10, 2.03), (.045, 2.46), (.05, 3.4), (.09, 3.7), (.05, 3.95)], WOOD(), HG, n=30).location = (1.18 * math.cos(a), 1.18 * math.sin(a), 0)
    prof = [(.70, .14), (.86, .45), (.90, .95), (.74, 1.45), (.30, 1.88), (.055, 2.03), (.30, 2.18), (.74, 2.6), (.90, 3.1), (.86, 3.6), (.70, 3.93)]
    V.lathe("hg", prof, K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.16), HG, n=90)
    V.lathe("hg", [(.052, 2.05), (.28, 2.19), (.71, 2.6), (.86, 3.05), (.86, 3.16), (.3, 3.12), (0, 3.08)], H_.saltmat(3.), HG, n=80)
    V.lathe("hg", [(0, .34), (.25, .22), (.5, .15), (.6, .14)], H_.saltmat(3.), HG, n=80)
    GR = [K.prim("cube", "gr", K.pbr("sug", (.96, .94, .88), .55, sss=.4, bump=.8, bscale=60, emit=(1, .8, .5), es=.4), HG, scale=(.045,) * 3, size=2, bevel=.012) for _ in range(2)]
    SU = K.prim("cylinder", "sun", K.pbr("sunp", (1, .85, .5), .5, emit=(1, .80, .40), es=4), None, rot=(PI / 2, 0, 0), radius=2.6, depth=.05, vertices=90)
    n, m = 30, 12
    HK = K.mesh("hk", [(0, 0, 0)] * (n * m), [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], K.pbr("hkm", (.72, .20, .04), .95, bump=.8, bscale=40, col2=(.90, .58, .12), cscale=6), None)
    HK.modifiers.new("t", "SOLIDIFY").thickness = .015
    z = H_.ziad((0, 0, 0), 0)
    d = T.we(5) - T.w(5) + .3
    KEY = K.light("SPOT", (0, 0, 0), 900, (1, .80, .50), .5, (0, .5, 1.5), angle=60, blend=.6)

    def anim(t, lt, u):
        WS.move(t)
        a = lerp(-1.1, 1.1, u)
        SU.location = (30 * math.sin(a), 68, 2 + 22 * math.cos(a) - 6)
        KEY.location = (8 * math.sin(a), -5, 7)
        KEY.rotation_euler = (Vector((0, .5, 1.2)) - KEY.location).to_track_quat("-Z", "Y").to_euler()
        for i, o in enumerate(GR):
            f = (lt / (d * .5) + i * .5) % 1
            g = seg(f, .3, 1.)
            o.location, o.rotation_euler = (.0, 0, 2.02 - 1.68 * g * g), (3 * g, 5 * g, 0)
        sw = .22 * math.sin(lt * 1.9)
        co = []
        for i in range(n):
            q = i / (n - 1)
            x = lerp(-.98, .98, q)
            sag = .62 * (1 - (2 * q - 1) ** 2) ** .8
            for j in range(m):
                c = lerp(-1, 1, j / (m - 1))
                w_ = .36 * (1 - (2 * q - 1) ** 4) + .02
                y, zz = w_ * c, -sag + .17 * c * c * (w_ / .36)
                co += (x, .02 + y * math.cos(sw) - zz * math.sin(sw), 1.62 + y * math.sin(sw) + zz * math.cos(sw))
        HK.data.vertices.foreach_set("co", co)
        HK.data.update()
        z.location = (.74, .02 - .0 * sw + 1.0 * math.sin(sw) * .55, 1.12 + .05 * abs(sw))
        z.rotation_euler = (-1.42, 0, PI / 2)
        hands(z, HANG, ((.30, .10, 1.62, .9, .5), (-.30, -.25, 1.10, .3, .4)), 1)
        K.face(z, brows=.1, lids=.25, jaw=T.amp(t, "Z"), yaw=-.55, pitch=.25, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-2.0, 1.2, ease(u)), lerp(-4.6, -5.2, u), lerp(1.1, 1.9, u)), (0, .5, lerp(1.7, 1.95, u)), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_plug(S, T):
    """And if it dried once more? He floats in a striped swimming ring, pulls out of curiosity at a chain: a bath plug comes up, as big as a tray. A whirl opens, the sea sinks under him, down, down, he sits on wet salt with the plug in his hand, and hides it behind his back."""
    H_.air("day", tgt=(0, 0, 1.0), sunx=9, y=70, z=-6)
    H_.salt(scale=1.5, z=-.02)
    H_.walls(46, 7, 21, 130)
    sea, mv = seabox(-16, 16, -7, 26, 0., 200)
    A = np.array([v.co[:2] for v in sea.data.vertices])
    b = H_.burghi()
    RG = K.empty("rg", (0, 0, 0))
    for i in range(10):
        a0 = i * PI / 5
        K.tube("rg", [(.62 * math.cos(a0 + q * PI / 20), .62 * math.sin(a0 + q * PI / 20), 0) for q in range(5)], .19, K.pbr("rng%d" % (i % 2), ((.86, .30, .02), H_.CREAM)[i % 2], .35, coat=.6), RG)
    PL = K.empty("pl", (0, 0, 0))
    V.lathe("pl", [(0, -.10), (.20, -.10), (.24, .0), (.27, .02), (.27, .05), (0, .06)], K.pbr("plk", (.04, .10, .10), .6), PL, n=60)
    CH = [K.prim("torus", "ch", H_.GOLD(), None, major_radius=.035, minor_radius=.011, major_segments=20) for _ in range(12)]
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        lv0 = 1.55
        k = seg(lt, d * .32, d * .86) ** 1.3
        lv = lerp(lv0, -.6, k)
        wx, wy = 1.25, -.35
        r = np.hypot(A[:, 0] - wx, A[:, 1] - wy)
        vort = 1.3 * seg(lt, d * .30, d * .45)
        an = np.arctan2(A[:, 1] - wy, A[:, 0] - wx)
        zz = lv + (1 - .6 * k) * (.05 * np.sin(A[:, 0] * 2.2 + t * 2.3) + .04 * np.sin(A[:, 1] * 2.9 - t * 1.9)) - vort * np.exp(-r / .35) + .05 * vort * np.sin(3 * an - r * 7 + t * 12) * np.exp(-r / .9)
        sea.data.vertices.foreach_set("co", np.stack([A[:, 0], A[:, 1], zz], 1).astype(np.float32).ravel())
        sea.data.update()
        gd = max(.19, lv + .05)
        sit = lv < .15
        RG.location, RG.rotation_euler = (-.15, 0, gd), (.05 * math.sin(lt * 3) * (not sit), .06 * math.sin(lt * 2.6) * (not sit), lt * .4 * (1 - k))
        s = T.amp(t, "B")
        hide = ease(seg(lt, d * .88, d * .97))
        place(b, -.15, 0, gd - .19, .35)
        up = ease(seg(lt, d * .12, d * .34))
        C.act(t, s, look=(lerp(.6, -.3, hide), lerp(-.2, .3, hide)), wide=.5 + .5 * k, brow=lerp(.2, 1., k), yaw=lerp(.15, -.25, hide), arms=(1.2, lerp(lerp(1.2, 2.1, up), .7, hide)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        PL.location = (lerp(p.x + .05, p.x - .10, hide), lerp(p.y - .06, p.y + .30, hide), p.z - lerp(1.6, .42, up))
        PL.rotation_euler = (.3 * math.sin(lt * 4) * up, .25 * math.sin(lt * 3.3) * up, 0)
        for i, o in enumerate(CH):
            q = i / 11
            o.location = (lerp(PL.location.x, p.x, q), lerp(PL.location.y, p.y, q), lerp(PL.location.z + .08, p.z, q))
            o.rotation_euler = (PI / 2, 0, (i % 2) * PI / 2)
            o.scale = (1, 1.5, 1)
        cam((lerp(-1.5, .9, ease(u)), lerp(-4.0, -4.4, u), lerp(2.7, 1.1, ease(u))), (lerp(.1, .15, u), 0, lerp(2.10, .95, ease(u))), 22, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_witness(S, T):
    """The salt will remain as a witness. Under the sea floor of today a courtroom in white: a big crystal of salt with two eyes and a judge's calm raises its hand to swear; above it through the ice-clear cut one sees mud, the sea, a fishing boat."""
    H_.air("day", tgt=(0, 0, 1.3), sunx=-6, y=70, z=2, disc=False)
    n, m = 190, 8
    Lz = [-.30, 2.35, 2.75, 2.95]
    front = lambda x: 1.6
    P = lambda x, i: Lz[i] + (.12 * math.sin(x * .8 + i) + .16 * K.fbm(x * .5, i, 2, 4)) * (i > 0)
    for i, (mt, nm) in enumerate((("s", "salt"), ((.42, .28, .14), "mud"), ((.80, .60, .32), "sand"))):
        nx, nz = 200, 26
        v = []
        for j in range(nz):
            for q in range(nx):
                x = lerp(-9, 9, q / (nx - 1))
                hole = 0
                if i == 0:                                                                  # a hall in the salt
                    e = 1 - (x / 3.4) ** 2 - ((lerp(P(x, 0), P(x, 1), j / (nz - 1)) - .55) / 1.55) ** 2
                    hole = 2.6 * max(0, e) ** .5
                v.append((x, front(x) + hole + .05 * K.fbm(x * 2, j * .3, i, 3), lerp(P(x, i), P(x, i + 1), j / (nz - 1))))
        o = K.mesh("cu", v, [(j * nx + q, j * nx + q + 1, (j + 1) * nx + q + 1, (j + 1) * nx + q) for j in range(nz - 1) for q in range(nx - 1)], H_.saltmat(2.2) if i == 0 else TB.painted("mdl%d" % i, .95, .5, 9.), None)
        if i:
            TB.paint(o, lambda c, nn, mt=mt: TB.mix(mt, tuple(.6 * q for q in mt), seg(math.sin(c.z * 60 + c.x), .2, .6)))
    H_.salt((30, 20), 0, 1.5)
    WC = K.mesh("wc", [(-9, 1.62, 2.9), (9, 1.62, 2.9), (9, 1.62, 4.1), (-9, 1.62, 4.1)], [(0, 1, 2, 3)], WTR(1.), None)
    sea, mv = seabox(-9, 9, 1.6, 14, 4.1)
    BO = H_.rowboat((0, 0, 0), (0, 0, 0), .7, (.62, .14, .03))
    FI = H_.A.fish(None, (1, .42, .03), (.95, .90, .75), 1.1, 1)
    CR = K.empty("cr", (.35, .55, 0))
    cm = K.pbr("crm", (.95, .90, .78), .12, coat=1., sss=.5, emit=(1, .74, .40), es=.16)
    for x, y, z_, a, s in ((0, 0, .72, .3, .56), (-.42, .10, .36, .8, .32), (.44, .12, .34, .1, .32), (.12, -.02, 1.36, 1.0, .26)):
        K.prim("cube", "cr", cm, CR, loc=(x, y, z_), rot=(0, 0, a - .3), scale=(s, s, s * 1.05), size=2, bevel=.03)
    EY = H_.Z5.eyes(CR, .20, .24, -.60, .92)
    MO = K.prim("uv_sphere", "cr", K.pbr("sumo", (.26, .03, .005), .5), CR, loc=(0, -.57, .56), scale=(.13, .04, .03), segments=30, ring_count=18)
    AR = []
    for q in (-1, 1):
        A = K.empty("ar", (q * .56, -.20, .74), CR)
        K.tube("cr", [(0, 0, 0), (q * .24, -.06, .02), (q * .42, -.10, .0)], .07, cm, A, [1.1, .9, .8])
        K.prim("cube", "cr", cm, A, loc=(q * .50, -.12, .0), scale=(.10, .08, .10), size=2, bevel=.03)
        AR.append((A, q))
    K.prim("cube", "bn", WOOD(), None, loc=(.35, -.35, .16), scale=(.95, .10, .16), size=2, bevel=.02)
    K.light("AREA", (.4, -.2, 3.0), 60, (1, .80, .5), 1.4, (.3, .5, 1.)).visible_glossy = False
    K.light("POINT", (0, 2.6, 1.2), 70, (1, .66, .28), .4)
    z = H_.ziad((-1.35, .35, 0), .55)

    def anim(t, lt, u):
        mv(t, 0, .8)
        BO.location, BO.rotation_euler = (lerp(-2.0, 1.4, u), 2.0, 4.08 + .04 * math.sin(lt * 3)), (.05 * math.sin(lt * 2), .06 * math.sin(lt * 2.7), 0)
        FI[1](lt)
        FI[0].location = (lerp(2.6, -1.8, u), 1.45, 3.5 + .1 * math.sin(lt * 2))
        k = ease(seg(lt, .5, 1.0))
        CR.rotation_euler.y = .03 * math.sin(lt * 1.7)
        CR.scale.z = 1 + .015 * math.sin(lt * 2.2)
        H_.Z5.look(EY, -.5, .15, .20, lt - 1.5, .1)
        for A, q in AR:
            A.rotation_euler = (0, (-1.25 * k if q > 0 else .35) , (0 if q > 0 else 0))
        hands(z, HANG, ((.46, -.30, 1.16, .5, .6), (-.36, -.22, 1.02, .1, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.10, blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(-1.4, .6, ease(u)), lerp(-4.4, -5.6, u), lerp(1.0, 2.1, u)), (lerp(-.35, -.1, u), .6, lerp(1.15, 1.95, ease(u))), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_under(S, T):
    """Under the swimmers... a whole desert! Back at the breakfast table: on the blue cloth little swimmers with rings; he lifts the edge of the cloth and there it is, a white desert in small with cracks and cliffs, a lamp-lit hotel and the camel, who looks up, offended: close it, there's a draught."""
    WS = breakfast(-10)
    K.prim("cube", "tb", WOOD(), None, loc=(0, 0, .70), scale=(1.58, .86, .045), size=2, bevel=.02)
    n, m = 150, 60
    X, Y = np.meshgrid(np.linspace(-1.5, 1.5, n), np.linspace(-.82, .82, m))
    CL = K.mesh("cl", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("clb", (.01, .30, .32), .6, sss=.2, bump=.3, bscale=70, col2=(.02, .40, .38), cscale=5), None)
    CL.modifiers.new("t", "SOLIDIFY").thickness = .012
    DE = K.empty("de", (0, 0, .75))
    v = []
    a_, b_ = 90, 60
    for j in range(b_):
        for i in range(a_):
            x, y = lerp(-1.45, 1.45, i / (a_ - 1)), lerp(-.8, .8, j / (b_ - 1))
            e = max(abs(x) / 1.45, abs(y) / .8)
            v.append((x, y, .004 + (.10 + .05 * K.fbm(x * 5, y * 5, 2, 3)) * seg(e, .84, .97) * (y > -.55) + .10 * seg(K.fbm(x * 2.6, y * 2.6, 8, 3), .16, .24)))
    o = K.mesh("de", v, [(j * a_ + i, j * a_ + i + 1, (j + 1) * a_ + i + 1, (j + 1) * a_ + i) for j in range(b_ - 1) for i in range(a_ - 1)], TB.painted("dem", .95, .5, 30.), DE)
    TB.paint(o, lambda c, nn: TB.mix((.94, .90, .78), (.72, .38, .13), seg(c.z, .02, .07)))
    HT = H_.Hotel((.55, .20, .755), .075, .1, lit=True)
    CM = H_.Camel((.10, -.30, .755), -.4, .17)
    K.light("POINT", (.25, -.25, 1.02), 1.6, (1, .72, .34), .05)
    SW = []
    q = random.Random(6)
    for i in range(9):
        E = K.empty("sw", (0, 0, 0))
        for k in range(6):
            a0 = k * PI / 3
            K.tube("sw", [(.055 * math.cos(a0 + r * PI / 12), .055 * math.sin(a0 + r * PI / 12), 0) for r in range(5)], .017, K.pbr("swr%d" % ((k % 2) + 2 * (i % 3)), (((.86, .30, .02), H_.CREAM, (.92, .62, .05), H_.CREAM, (.80, .10, .02), H_.CREAM)[(k % 2) + 2 * (i % 3)]), .4), E)
        K.prim("ico_sphere", "sw", K.pbr("swk%d" % (i % 3), ((.36, .17, .07), (.62, .36, .18), (.80, .52, .30))[i % 3], .5, sss=.3), E, loc=(0, 0, .045), radius=.030, subdivisions=3)
        A = [K.prim("ico_sphere", "sw", K.pbr("swk%d" % (i % 3), ((.36, .17, .07), (.62, .36, .18), (.80, .52, .30))[i % 3], .5, sss=.3), E, loc=(s * .06, -.02, .03), scale=(.034, .011, .011), subdivisions=2) for s in (-1, 1)]
        SW.append((E, A, q.uniform(-1.2, 1.2), q.uniform(-.05, .65), q.uniform(0, 6)))
    b = H_.burghi()
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        WS.move(t)
        k = ease(seg(lt, d * .30, d * .55))
        fold = lerp(-.95, -.12, k)                                                          # where the cloth leaves the table
        def surf(x, y):
            w_ = .012 * np.sin(x * 9 + t * 2) + .008 * np.sin(y * 14 - t * 2.4)
            s = np.maximum(0, fold - y)
            R = .16
            a = np.minimum(s / R, 2.35)
            yy = np.where(s > 0, fold - R * np.sin(a) * 1. + np.maximum(0, s - 2.35 * R) * .70, y)
            zz = np.where(s > 0, R * (1 - np.cos(a)) + np.maximum(0, s - 2.35 * R) * .70, 0.)
            return yy, .885 + w_ + zz + .10 * k * seg_(x)
        seg_ = lambda x: np.exp(-(x / .9) ** 2)
        yy, zz = surf(X, Y)
        CL.data.vertices.foreach_set("co", np.stack([X, yy, zz], -1).astype(np.float32).ravel())
        CL.data.update()
        for i, (E, A, x, y, p) in enumerate(SW):
            y2 = max(y, fold + .10 + .02 * i)
            _, z_ = surf(np.array(x), np.array(y2))
            E.location, E.rotation_euler = (x, y2, float(z_) + .02), (.10 * math.sin(lt * 3 + p), .10 * math.cos(lt * 2.6 + p), p + .3 * math.sin(lt))
            for a, s in zip(A, (-1, 1)):
                a.rotation_euler.y = s * .8 * math.sin(lt * 10 + p)
        CM.pose(t, look=(.0, .9 * k), wide=.5 * k, blink=lt - d * .8, nod=-.30 * ease(seg(lt, d * .55, d * .7)))
        s = T.amp(t, "B")
        place(b, -.55, 1.05, .62, .10)
        C.act(t, s, look=(.2, lerp(.1, -.7, k)), wide=.3 + .7 * k, brow=.9 * k, yaw=.12, nod=.14 * k, arms=(1.2 + .4 * k, 1.2 + .4 * k), blink=lt - .8)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.3, -2.35, ease(u)), lerp(2.4, 2.05, u)), (lerp(-.15, .02, u), .2, lerp(1.20, 1.16, u)), lerp(23, 24, u), roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_summer(S, T):
    """And you swim above it in summer, and don't know. From high above: Ziad on a yellow air mattress on glass-clear water, arms out; far below him the white honeycomb of the salt, across it his own small shadow, the shadow of a gull, and the hotel's old door bell."""
    H_.air("day", tgt=(0, 0, 0), sunx=9, y=90, z=-40, disc=False)
    H_.salt((60, 60), -5.2, 1.5, y0=-30)
    n = 170
    X, Y = np.meshgrid(np.linspace(-11, 11, n), np.linspace(-9, 9, n))
    SE = K.mesh("se", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("sew", (.01, .52, .52), .04, coat=1., alpha=.58, emit=(0, .30, .30), es=.12, bump=.5, bscale=2.5), None)
    MT = K.empty("mt", (0, 0, 0))
    for i in range(6):
        K.tube("mt", [(-.42 + .168 * i, -1.05, 0), (-.42 + .168 * i, 0, 0), (-.42 + .168 * i, 1.05, 0)], .095, K.pbr("mat%d" % (i % 2), ((.92, .60, .04), H_.CREAM)[i % 2], .35, coat=.6), MT)
    K.tube("mt", [(-.40, 1.10, .05), (0, 1.12, .06), (.40, 1.10, .05)], .13, K.pbr("mat0", (.92, .60, .04), .35, coat=.6), MT)
    z = H_.ziad((0, 0, 0), 0)
    G = H_.gull((0, 0, 0), 1.2)
    SH = [K.prim("cylinder", "shd", K.pbr("shw", (.30, .42, .36), 1.), None, radius=1, depth=.01, vertices=50) for _ in range(2)]
    F = [H_.A.fish(None, c, c2, 1.5, i) for i, (c, c2) in enumerate((((1, .42, .03), (.95, .90, .75)), ((.95, .66, .06), (.02, .24, .24)), ((.85, .12, .02), (1, .80, .5)), ((1, .42, .03), (.95, .90, .75)), ((.95, .66, .06), (.02, .24, .24))))]
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "AREA":
            o.data.energy *= .15                                                          # they are near the water and make bright boxes
    BE, _ = H_.bell(None, (1.9, -.9, -5.1), 6.)
    BE.rotation_euler = (.35, .3, 0)
    K.light("SUN", (0, 0, 9), 2.4, (1, .90, .70), .03, None).rotation_euler = (.35, .45, 0)

    def anim(t, lt, u):
        Z = .07 * np.sin(X * 1.3 + t * 1.7) + .05 * np.sin(Y * 1.9 - t * 1.5) + .025 * np.sin((X + Y) * 3.7 + t * 3)
        SE.data.vertices.foreach_set("co", np.stack([X, Y, Z], -1).astype(np.float32).ravel())
        SE.data.update()
        a = -.35 + .30 * u
        b_ = .05 * math.sin(lt * 1.7)
        MT.location, MT.rotation_euler = (0, 0, .06 + b_), (.03 * math.sin(lt * 1.5), .04 * math.sin(lt * 1.9), a)
        z.location = (.92 * math.sin(a), -.92 * math.cos(a), .22 + b_)
        z.rotation_euler = (-PI / 2 + .02 * math.sin(lt * 1.5), 0, a)
        z.rotation_euler = (-PI / 2, 0, a)
        w = .05 * math.sin(lt * 1.4)
        hands(z, HANG, ((.62, .02, 1.12 + w, .5, .6), (-.52, -.10, 1.50, .9, .4)), 1)
        K.face(z, brows=.2, lids=.35, jaw=T.amp(t, "Z"), yaw=.15 * math.sin(lt), blink=lt - 1.5)
        S3.wear(z)
        gx, gy = lerp(-4.5, 4.0, u), lerp(2.4, .9, u)
        H_.gull_walk(G, t, 1., 0)
        G[0].location, G[0].rotation_euler = (gx, gy, 1.5), (0, .1 * math.sin(lt * 3), PI / 2 - .2)
        SH[0].location, SH[0].scale, SH[0].rotation_euler.z = (-1.4, 1.0, -5.08), (.55, 1.1, 1), a
        SH[1].location, SH[1].scale = (gx - 1.2, gy + .8, -5.07), (.42, .16, 1)
        for i, (E, mv) in enumerate(F):
            mv(lt)
            g = lt * .5 + i * 1.3
            E.location, E.rotation_euler = (2.4 * math.cos(g) + .5 * i - 1, 1.7 * math.sin(g), -1.6 - .45 * i), (PI / 2 * .0, 0, g - PI / 2)
        an = lerp(-.25, .20, u)
        cam((lerp(1.1, -.5, ease(u)), lerp(-3.0, -2.0, u), lerp(4.6, 7.8, ease(u))), (lerp(.1, .35, u), lerp(.15, .05, u), -.4), 23, roll=lerp(-.12, .14, u))
        return {}
    return anim
