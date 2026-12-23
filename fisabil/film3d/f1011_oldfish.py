"""FILM 10, scene 11: quiet. The old fish in the last pool; nine empty places at the table of ten; he gives her the best room he has, without a bill. And then the ground shakes.

Lines: 0 Z most of the species that lived only here... disappeared | 1 B how many are left? | 2 Z about one in every ten | 3 B madam fish... forgive me. I told you that it was the cleaning | 4 Z what are you doing? | 5 B I give her the biggest room I have. The bathtub!
6 Z that is kind of you, Burghi | 7 B and without a bill. But don't tell anyone | 8 Z listen... do you hear? | 9 B I hear the sound of water. Very faint... and why does the ground tremble?
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1008_thirst import WTR, WOOD
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 0, "Agiadi et al. 2024"), (2, 2, "Agiadi et al. 2024")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_gone)), dict(t0=w(1) - .3, f=live(s_lamps)), dict(t0=w(2) - .3, f=live(s_one)), dict(t0=w(3) - .3, f=live(s_sorry)), dict(t0=w(4) - .3, f=live(s_what)), dict(t0=w(5) - .3, f=live(s_tub)),
            dict(t0=w(6) - .3, f=live(s_kind)), dict(t0=w(7) - .3, f=live(s_secret)), dict(t0=w(8) - .3, f=live(s_listen)), dict(t0=w(9) - .3, f=live(s_tremble))]


def evening(seed=1, sunx=8., k=1., pool=None, stars=False):
    H_.air("dusk", k, tgt=(0, 0, .8), sunx=sunx, y=66, z=-6, stars=stars)
    H_.salt(scale=1.5)
    H_.walls(56, 6, 70 + seed, 150)
    return H_.pool(*pool) if pool else None


def fishonly(loc, rot=0., s=1.):
    """The old lady without her bowl: glass and its water are put away."""
    F = H_.Fish(loc, rot, s, cart=False, case=False)
    for o in F.BW.children_recursive:
        if o.type == "MESH" and any(m and ("gls" in m.name or "fwt" in m.name) for m in o.data.materials):
            o.hide_render = True
    F.W.hide_render = True
    return F


KIN = (((1, .42, .03), (.95, .90, .75)), ((.95, .66, .06), (.02, .24, .24)), ((.85, .12, .02), (1, .80, .5)), ((.10, .46, .42), (.95, .80, .4)), ((.98, .52, .10), (.30, .08, .02)))


def s_gone(S, T):
    """They disappeared. Pressed into the white ground lie fish of stone, a star, a sea horse, hundreds; as the light passes over them each one shines for a moment in the colour it had."""
    K.world((.05, .04, .03), 1)
    H_.salt((60, 40), 0, 1.2, y0=-10)
    q = random.Random(4)
    FS = []
    P = []
    while len(P) < 34:
        x, y = q.uniform(-4.6, 4.6), q.uniform(-1.8, 7.5)
        if all(math.hypot(x - a, y - b) > .72 for a, b in P):
            P.append((x, y))
    for i, (x, y) in enumerate(P):
        E = K.empty("fo", (x, y, .02))
        E.rotation_euler.z = q.uniform(0, 6.28)
        c = KIN[i % 5][0]
        m = K.pbr("fos%d" % i, (.46, .30, .16), .8, bump=.6, bscale=20, emit=c, es=0.)
        s = q.uniform(.7, 1.15)
        if i % 6 == 5:                                                                     # a star
            n = 60
            v = [(0, 0, .03)] + [(s * .26 * (.42 + .58 * (.5 + .5 * math.cos(5 * 2 * PI * k / n)) ** 1.4) * math.cos(2 * PI * k / n), s * .26 * (.42 + .58 * (.5 + .5 * math.cos(5 * 2 * PI * k / n)) ** 1.4) * math.sin(2 * PI * k / n), 0) for k in range(n)]
            K.mesh("fo", v, [(0, 1 + k, 1 + (k + 1) % n) for k in range(n)], m, E)
        else:                                                                              # a fish: spine, ribs, skull, tail
            K.tube("fo", [(-.30 * s, 0, .0), (0, .02 * s, .01), (.24 * s, 0, .0)], .016 * s, m, E)
            for k in range(9):
                a = (-.22 + .05 * k) * s
                L = s * .15 * math.sin(PI * (k + 1.5) / 11)
                K.tube("fo", [(a - .05 * s, -L, -.005), (a, 0, .015), (a - .05 * s, L, -.005)], .009 * s, m, E)
            K.prim("uv_sphere", "fo", m, E, loc=(.29 * s, 0, 0), scale=(.09 * s, .075 * s, .025), segments=24, ring_count=14)
            K.prim("uv_sphere", "fo", K.pbr("drk", (.004, .004, .004), .9), E, loc=(.31 * s, .02 * s, .022), scale=(.02 * s, .02 * s, .01), segments=12, ring_count=8)
            for k in (-1, 0, 1):
                K.tube("fo", [(-.29 * s, 0, 0), (-.36 * s, .05 * k * s, 0), (-.44 * s, .11 * k * s, 0)], .010 * s, m, E)
        FS.append((m.node_tree.nodes.get("Principled BSDF"), x, y))
    LS = K.light("SPOT", (0, -1, 4), 900, (1, .78, .44), .25, (0, 0, 0), angle=40, blend=.8)
    K.light("AREA", (4, 5, 5), 160, (.35, .85, .85), 4, (0, 2, 0)).visible_glossy = False

    def anim(t, lt, u):
        cx, cy = lerp(-3.4, 3.2, ease(u)), 1.0 + 1.6 * math.sin(u * 5)
        LS.location = (cx, cy - 1.6, 4.2)
        d = Vector((cx, cy, 0)) - LS.location
        LS.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        for b, x, y in FS:
            g = math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / 1.1)
            b.inputs["Emission Strength"].default_value = 1.5 * g
        cam((lerp(-1.6, 1.4, u), lerp(-3.9, -3.3, u), lerp(1.7, 2.7, u)), (lerp(-.9, .7, u), 1.4, 0), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_lamps(S, T):
    """How many are left? He sits at the edge of the last pool with his feet, no, with his wheel in the water, cap in hand; ten small boats of salt with candles float before him."""
    evening(1, 9, 1., ((.55, .85, .012), 2.4, (.03, .26, .28), 51))
    b = H_.burghi(cap=False)
    CP = K.empty("cph", (0, 0, 0))
    V.lathe("cp", [(.23, 0), (.24, .02), (.225, .13), (.0, .14)], K.pbr("prt", H_.RED, .55), CP, n=50)
    K.prim("torus", "cp", H_.GOLD(), CP, loc=(0, 0, .03), major_radius=.235, minor_radius=.018, major_segments=50)
    LP = []
    for i in range(10):
        a = i / 10 * 2 * PI
        E = K.empty("lb", (.75 + 1.25 * math.cos(a), .95 + .75 * math.sin(a), .02))
        V.lathe("lb", [(0, .0), (.09, .0), (.14, .06), (.125, .06), (.08, .015), (0, .015)], K.pbr("slc", (.95, .93, .86), .15, coat=1., sss=.3), E, n=30)
        K.prim("cylinder", "lb", K.pbr("cnd", (.95, .80, .5), .6, sss=.3), E, loc=(0, 0, .07), radius=.028, depth=.11, vertices=20)
        f = K.prim("uv_sphere", "lb", K.pbr("flm", (1, .62, .18), .5, emit=(1, .56, .12), es=9.), E, loc=(0, 0, .16), scale=(.018, .018, .038), segments=14, ring_count=10)
        LP.append((E, f, a))
    K.light("POINT", (.7, .9, .5), 34, (1, .64, .28), .4)

    def anim(t, lt, u):
        for E, f, a in LP:
            a2 = a + lt * .10
            E.location = (.75 + 1.25 * math.cos(a2), .95 + .75 * math.sin(a2), .02 + .012 * math.sin(lt * 2 + a * 3))
            f.scale = (.018, .018, .036 + .006 * math.sin(lt * 13 + a * 7))
        place(b, -1.05, .05, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.6, -.5), wide=.1, brow=-.9, nod=.16, tilt=.06, arms=(.9, .95), blink=lt - .7)
        bpy.context.view_layer.update()
        p, q = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        CP.location, CP.rotation_euler = (p + q) / 2 + Vector((0, -.05, -.02)), (.5, 0, .7)
        cam((lerp(-2.4, -.7, ease(u)), lerp(-3.0, -3.6, u), lerp(.8, 1.15, u)), (lerp(-.5, -.15, u), .3, lerp(.88, .80, u)), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_one(S, T):
    """One in every ten. A row of ten fish of light over the black mirror; one after another they go out; the last one, she, remains."""
    K.world((.016, .020, .022), 1)
    MR = K.mesh("mr", [(-30, -8, 0), (30, -8, 0), (30, 40, 0), (-30, 40, 0)], [(0, 1, 2, 3)], K.pbr("mir", (.012, .030, .034), .10, coat=1., bump=.05, bscale=2.), None, smooth=False)
    H_.gradient((0, 24, -1), (80, 16), [(0, (.10, .05, .02)), (.3, (.03, .035, .035)), (1, (.004, .010, .014))], 1.)
    FS = []
    for i in range(9):
        x = -2.70 + .60 * i
        E, mv = H_.A.fish(None, *KIN[i % 5], 1.5, i)
        L = K.light("POINT", (x, -.5, 1.1), 0, (1, .70, .34), .2)
        for o in E.children_recursive:
            pass
        FS.append((E, mv, x, L))
    F = fishonly((2.72, .0, .62), -.15, 1.05)
    LF = K.light("SPOT", (2.2, -2.6, 3.2), 330, (1, .82, .52), .2, (2.72, 0, 1.0), angle=26, blend=.8)
    q = random.Random(5)
    SP = W.Dots(90, (1, .74, .34), 5., "ash")
    A = [(q.randrange(9), q.uniform(-.16, .16), q.uniform(-.1, .1), q.uniform(.2, .8)) for _ in range(90)]
    d = T.we(2) - T.w(2) + .3

    def anim(t, lt, u):
        P, R_ = [], []
        for i, (E, mv, x, L) in enumerate(FS):
            a = d * (.12 + .075 * i)
            v = max(0, lt - a)
            k = 1 - ease(min(1, v / .28))
            mv(lt)
            E.location = (x, 0, 1.0 + .06 * math.sin(lt * 2.2 + i * .8) + .15 * v)
            E.rotation_euler.z = -.35
            E.scale = (1.5 * k + .0005,) * 3
            L.data.energy = 9 * k
        for i, dx, dz, h in A:
            v = max(0, lt - d * (.12 + .075 * i))
            P.append((FS[i][2] + dx * (1 + 1.2 * v), -.05, 1.0 + dz + h * v * .7))
            R_.append(.011 * (0 < v < 1.3) * (1 - v / 1.3) + .0001 if v < 1.3 else .0001)
        SP.set(P, R_)
        F.pose(t, look=(-.8 + .8 * seg(lt, d * .85, d * .95), .1), sad=1., yaw=-.35 + .35 * seg(lt, d * .85, d), blink=lt - d * .92)
        F.R.location.z = .62 + .03 * math.sin(lt * 2)
        k = ease(u)
        cam((lerp(-2.6, 2.2, k), lerp(-3.0, -2.7, k), lerp(1.0, 1.25, k)), (lerp(-1.4, 2.35, k), .0, lerp(.95, 1.0, k)), 24, roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_sorry(S, T):
    """Forgive me. He lies on his belly at the edge of the pool, nose to nose with the old fish; the light of the water moves over his face."""
    evening(3, -7, 1., ((.95, .30, .012), 1.45, (.03, .30, .30), 53))
    b = H_.burghi()
    F = fishonly((.72, -.10, -.18), -.95, 1.15)
    WL = K.light("POINT", (.7, -.5, .25), 7, (.30, 1, .85), .1)
    TR = K.prim("uv_sphere", "tr", WTR(), None, segments=16, ring_count=10, radius=1)
    HD = bpy.data.objects["b_head"]
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        b.location, b.rotation_euler = (-1.00, .0, .20), (0, .98, .0)
        C.act(t, T.amp(t, "B"), look=(.45, -.55), wide=.0, brow=-1., yaw=.75, tilt=-.55, nod=-.10 + .04 * math.sin(lt * 2), arms=(1.3, 1.1), blink=lt - 1.2)
        F.R.location.z = -.18 + .02 * math.sin(lt * 2)
        F.pose(t, look=(-.6, .35), sad=lerp(1., .5, seg(lt, d * .7, d)), blink=lt - 2.0, yaw=.08 * math.sin(lt * 1.5))
        WL.data.energy = 7 + 3 * math.sin(lt * 5)
        bpy.context.view_layer.update()
        v = max(0, lt - d * .45)
        p = HD.matrix_world @ Vector((.20, -.36, .08))
        TR.location, TR.scale = (p.x + .02, p.y - .01, p.z - min(.18, .10 * v) - 2 * max(0, v - 1.6) ** 2), (.020 * (v > 0) + .0005, .02, .028)
        cam((lerp(.9, -.3, ease(u)), lerp(-2.7, -2.3, u), lerp(.95, .55, u)), (lerp(.05, .10, u), 0, lerp(.52, .50, u)), 25, roll=lerp(.06, -.03, u))
        return {}
    return anim


def cart(par=None):
    """The hotel's luggage cart: gold frame, red floor. Wheels returned."""
    E = K.empty("lgc", (0, 0, 0), par)
    g = H_.GOLD()
    K.prim("cube", "lg", K.pbr("prt", H_.RED, .55), E, loc=(0, 0, .24), scale=(.95, .45, .03), size=2, bevel=.02)
    for y in (-.45, .45):
        K.tube("lg", [(-.95, y, .24), (0, y, .24), (.95, y, .24)], .03, g, E)
    for x in (-.95, .95):
        K.tube("lg", [(x, -.42, .24), (x, -.40, 1.1), (x * .92, -.2, 1.68), (x * .92, .2, 1.68), (x, .40, 1.1), (x, .42, .24)], .026, g, E)
    K.tube("lg", [(-.88, 0, 1.72), (0, 0, 1.76), (.88, 0, 1.72)], .022, g, E)
    WH = []
    for x in (-.72, .72):
        for y in (-.32, .32):
            WH.append(K.prim("cylinder", "lg", K.pbr("bst", (.03, .03, .03), .8), E, loc=(x, y, .11), rot=(PI / 2, 0, 0), radius=.11, depth=.05, vertices=30, bevel=.01))
    return E, WH


def bath(par=None, loc=(0, 0, 0), s=1.):
    E = K.empty("bth", loc, par)
    E.scale = (s,) * 3
    V.lathe("tu", [(0, .22), (.70, .24), (.92, .50), (1.0, .92), (1.07, .95), (1.07, .90), (1.0, .88), (.95, .46), (.72, .18), (0, .16)], K.pbr("tub", (.94, .90, .78), .18, coat=1.), E, n=90, sx=1.18, sy=.72)
    for x in (-.8, .8):
        for y in (-.40, .40):
            K.tube("tu", [(x, y, .30), (x * 1.12, y * 1.12, .16), (x * 1.05, y * 1.05, .02)], .06, H_.GOLD(), E, [1.2, .8, 1.3])
    WT = K.prim("cylinder", "wt", WTR(), E, loc=(0, 0, .82), radius=1, depth=.02, vertices=80)
    WT.scale = (1.12, .68, 1)
    return E, WT


def s_what(S, T):
    """What are you doing? Ziad looks up: over the salt comes the golden luggage cart, on it a whole bathtub; the cart squeaks, he pushes with his whole body."""
    evening(4, 10, 1.)
    z = H_.ziad((1.35, .15, 0), -.75)
    L, WH = cart()
    B, WT = bath(L, (0, 0, .24), .74)
    b = H_.burghi()
    DR = [(K.prim("uv_sphere", "dr", WTR(), None, segments=12, ring_count=8, radius=1), random.Random(i).random(), random.Random(i + 9).uniform(-.6, .6)) for i in range(14)]

    def anim(t, lt, u):
        x = lerp(-2.4, -.35, 1 - (1 - u) ** 1.5)
        L.location = (x, .35, .01 * abs(math.sin(lt * 13)))
        for o in WH:
            o.rotation_euler.y = x / .11
        WT.rotation_euler = (0, .05 * math.sin(lt * 7), 0)
        for o, a, y in DR:
            f = (lt * 1.6 + a) % 1
            o.location, o.scale = (x + .82 + .3 * f, .35 + y * .6, .90 + .3 * f - 1.2 * f * f), (.022 * (1 - u) + .001,) * 3
        place(b, x - 1.32, .35, .03 * abs(math.sin(lt * 10)), 1.25)
        b.rotation_euler.y = .20
        C.act(t, 0, look=(.8, .1), wide=.2, brow=.3, yaw=-.35, arms=(1.55, 1.55), blink=lt - .8)
        hands(z, HANG, ((.38, -.30, 1.06, .5, .5), (-.38, -.30, 1.06, .5, .5)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.7, lids=0, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.05, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(2.0, -.2, ease(u)), lerp(-4.0, -4.4, u), lerp(.9, 1.35, u)), (lerp(.2, -.15, u), .2, lerp(1.05, 1.08, u)), 22, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_tub(S, T):
    """The biggest room I have: the bathtub! She leaps from the pool in a high arc, over his head, through the last sun, and lands in the tub; he presents it with a towel over the arm."""
    evening(5, 3, 1., ((-1.75, .55, .012), 1.25, (.03, .30, .30), 55))
    B, WT = bath(None, (.95, .45, 0), .86)
    CT = [K.tube("ct", [(x, .85, 0), (x, .85, 1.1), (x, .85, 2.2)], .025, H_.GOLD()) for x in (.0, 1.9)]
    K.tube("ct", [(0, .85, 2.2), (.95, .85, 2.24), (1.9, .85, 2.2)], .025, H_.GOLD())
    n, m = 60, 20
    CU = K.mesh("cu", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("cur", (.02, .34, .32), .8, bump=.3, bscale=30, col2=(.02, .26, .25), cscale=2), None)
    F = fishonly((0, 0, 0), 0, 1.0)
    b = H_.burghi()
    TW = K.prim("cube", "tw", K.pbr("prt", H_.RED, .55), None, size=2, scale=(.045, .13, .17), bevel=.02)
    SP = [(K.prim("uv_sphere", "sp", WTR(), None, segments=14, ring_count=10, radius=1), random.Random(i).uniform(0, 6.28), random.Random(i + 40).uniform(.4, 1.), random.Random(i + 80).uniform(1.4, 2.8)) for i in range(40)]
    d = T.we(5) - T.w(5) + .3
    h0, h1 = d * .30, d * .30 + .95

    def anim(t, lt, u):
        f = seg(lt, h0, h1)
        x, z_ = lerp(-1.75, .85, f), lerp(-.35, .52, f) + 7.2 * f * (1 - f)
        F.R.location = (x, .40, z_ - .20 + (.02 * math.sin(lt * 3) if f in (0, 1) else 0))
        F.R.rotation_euler = (0, lerp(-1.0, 1.0, f) * (0 < f < 1), .1)
        F.pose(t, look=(.3, .3), wide=.6 * (0 < f < 1), sad=1 - seg(lt, h1, h1 + .3), blink=lt - h1 - .5, yaw=.2 * math.sin(lt * 2))
        for o, a, r, v in SP:                                                              # splash out, splash in
            g, cx, cz = (lt - h1, .95, .72) if lt > h1 - .1 else (lt - h0, -1.75, 0)
            ok = 0 < g < .9
            o.location = (cx + r * g * math.cos(a) * 1.2, .40 + r * g * math.sin(a), cz + v * g - 4.9 * g * g) if ok else (0, 0, -9)
            o.scale = (.045 * max(.01, 1 - g),) * 3 if ok else (.0005,) * 3
        co = []
        for j in range(m):
            for i in range(n):
                q = i / (n - 1)
                co += (.05 + 1.0 * q * .55 + .02, .88 + .055 * math.sin(q * 34 + .3 * math.sin(lt * 2 + j * .2)), lerp(2.18, .25, j / (m - 1)))
        CU.data.vertices.foreach_set("co", co)
        CU.data.update()
        s = T.amp(t, "B")
        place(b, -.42, .20, .10 * math.sin(PI * seg(lt, h1, h1 + .3)), lerp(-.3, .5, f))
        C.act(t, s, look=(lerp(-.7, .8, f), .2 + .8 * math.sin(PI * f)), wide=.4, brow=.6, yaw=lerp(-.2, .15, f), nod=-.12 * math.sin(PI * f), arms=(1.55, lerp(1.2, 2.2, seg(lt, h1, h1 + .3))), blink=lt - .4)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        TW.location = (p.x + .07, p.y + .03, p.z - .14)
        cam((lerp(-2.0, .5, ease(u)), lerp(-4.2, -4.6, u), lerp(.8, 1.5, u)), (lerp(-.5, .20, ease(u)), .2, lerp(1.05, 1.18, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_kind(S, T):
    """That is kind of you. Ziad bows to the tub, over the rim the fish blows a bubble that has the evening in it; it rises past his smile."""
    evening(6, -10, 1.)
    B, WT = bath(None, (.75, .10, 0), .86)
    F = fishonly((.62, -.02, .33), -.35, 1.05)
    z = H_.ziad((-.62, .30, 0), .75)
    BB = K.prim("uv_sphere", "bb", K.pbr("bbl2", (.95, .92, .70), .02, coat=1., alpha=.28, emit=(1, .7, .3), es=.12), None, segments=50, ring_count=30, radius=1)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .7))
        z.rotation_euler.x = .16 * k
        hands(z, HANG, ((.26, -.42, .99, .1, .2), (-.30, -.20, 1.02, .1, .7)), k)
        K.face(z, brows=.5, lids=.15, jaw=T.amp(t, "Z"), yaw=-.10 + .15 * math.sin(lt * 1.4), pitch=.08, blink=lt - .9)
        S3.wear(z)
        F.R.location.z = .33 + .02 * math.sin(lt * 2.2)
        F.pose(t, look=(-.4, .6), sad=0, wide=.2, yaw=-.15, blink=lt - 1.3, talk=.4 * (lt < .8))
        r = .015 + .115 * ease(seg(lt, .2, .9))
        v = max(0, lt - .9)
        BB.location, BB.scale = (.55 - .16 * v, -.28, 1.0 + .22 * v + .02 * math.sin(lt * 4)), (r, r, r * (1 + .06 * math.sin(lt * 9)))
        cam((lerp(1.5, .0, ease(u)), lerp(-2.8, -2.5, u), lerp(1.0, 1.35, u)), (lerp(.10, .0, u), 0, lerp(1.18, 1.25, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_secret(S, T):
    """And without a bill. He folds the long bill into a paper boat, looks left, looks right, sets it on her water. But don't tell anyone: a finger before his mouth, to us."""
    evening(7, 11, 1.)
    B, WT = bath(None, (.70, .25, 0), .86)
    F = fishonly((1.05, .25, .33), -.45, .95)
    b = H_.burghi()
    BT = K.empty("pb", (0, 0, 0))
    pp = K.pbr("bpp", (.96, .90, .74), .8, bump=.2, bscale=40)
    o = K.mesh("pb", [(-.22, 0, .10), (-.12, -.07, .0), (.12, -.07, .0), (.22, 0, .10), (.12, .07, .0), (-.12, .07, .0), (-.02, -.085, .10), (-.02, .085, .10), (.02, 0, .20), (-.10, 0, .04), (.10, 0, .04)], [(0, 1, 6), (1, 2, 6), (2, 3, 6), (0, 7, 5), (5, 7, 4), (4, 7, 3), (1, 5, 4, 2), (9, 10, 8)], pp, BT, smooth=False)
    o.modifiers.new("t", "SOLIDIFY").thickness = .006
    for i in range(3):
        K.prim("cube", "pb", K.pbr("bpl", (.25, .12, .05), .8), BT, loc=(-.03 + .012 * i, -.083 + .004 * i, .035 + .022 * i), scale=(.05 - .012 * i, .002, .003), size=2)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .55))
        lk = -.8 * seg(lt, d * .34, d * .40) + 1.6 * seg(lt, d * .46, d * .52) - .8 * seg(lt, d * .58, d * .64)
        fg = ease(seg(lt, d * .60, d * .70))
        place(b, -.72, -.05, 0, lerp(.55, .05, fg))
        C.act(t, T.amp(t, "B"), look=(lerp(.5, lk, seg(lt, d * .3, d * .34)) if fg < 1 else 0, -.3 * (1 - fg)), wide=.3 * abs(lk), brow=.4, yaw=.5 * lk * (1 - fg), nod=.10, arms=(lerp(1.1, 2.55, fg), lerp(1.3, 1.65, k) * (1 - .4 * fg)), blink=lt - d * .9)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        a = Vector((p.x + .06, p.y - .05, p.z + .02))
        BT.location = a.lerp(Vector((.40 + .12 * max(0, lt - .9), .10, .72 + .008 * math.sin(lt * 4))), ease(seg(lt, .55, .9)))
        BT.rotation_euler = (.06 * math.sin(lt * 3), .05 * math.sin(lt * 2.4), .3 + .1 * lt)
        F.pose(t, look=(-.7, .1), sad=0, wide=.1, yaw=-.35, blink=lt - .6)
        F.R.location.z = .33 + .02 * math.sin(lt * 2.2)
        cam((lerp(.9, -.35, ease(u)), lerp(-3.0, -2.6, u), lerp(1.15, 1.25, u)), (lerp(.05, -.25, u), 0, lerp(1.0, 1.12, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_listen(S, T):
    """Listen. Night comes; Ziad lifts one hand and stands still, his ear to the west; the hat's ribbon does not move, the candles do; far away on the line a tiny silver thread."""
    H_.air("night", tgt=(0, 0, 1.2), y=66, z=-6, stars=True)
    H_.salt(scale=1.5)
    H_.walls(56, 6, 78, 150)
    z = H_.ziad((.20, .10, 0), -.30)
    b = H_.burghi()
    FA = K.prim("cube", "fa", K.pbr("slv", (.85, 1, .95), .3, emit=(.6, 1, .9), es=2.4), None, loc=(-13.5, 52, 1.6), scale=(.10, .1, 2.6), size=2)
    K.light("AREA", (-3.5, -3.5, 3), 170, (1, .74, .42), 1.6, (0, 0, 1.2)).visible_glossy = False
    SM = [K.prim("uv_sphere", "mi", K.pbr("mis", (.8, 1, .95), 1., alpha=.10, emit=(.6, .95, .9), es=.25), None, loc=(-13.5 + 1.1 * math.sin(i * 2), 51, -.4 + .35 * (i % 3)), scale=(1.4, .3, .8), segments=20, ring_count=12) for i in range(6)]
    d = T.we(8) - T.w(8) + .5

    def anim(t, lt, u):
        k = ease(seg(lt, .10, .45))
        hands(z, HANG, ((.30, -.26, 1.02, .1, .7), (-.30, -.34, lerp(1.0, 1.60, k), .1, .1)), 1)
        K.face(z, brows=.5, lids=lerp(.1, .45, seg(lt, .5, .8) - seg(lt, d * .75, d * .8)), jaw=T.amp(t, "Z"), yaw=lerp(.3, -.45, k), pitch=-.05, blink=9)
        S3.wear(z)
        FA.scale.x = .10 * (1 + .4 * math.sin(lt * 9))
        for i, o in enumerate(SM):
            o.scale = (1.4 + .3 * math.sin(lt * 2 + i), .3, .8 + .2 * math.sin(lt * 2.4 + i))
        place(b, 1.05, .35, 0, -.6)
        C.act(t, 0, look=(-.8, 0), wide=.7, brow=.3, yaw=-.2, tilt=.12, arms=(.8, .8), blink=lt - 1.4)
        cam((lerp(1.4, .1, ease(u)), lerp(-3.4, -3.0, u), lerp(1.1, 1.3, u)), (lerp(.2, .05, u), 0, lerp(1.32, 1.38, u)), 24, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_tremble(S, T):
    """Very faint... and why does the ground tremble? A glass of water on the white ground: rings in it, one, one, one; salt grains hop like fleas; behind it his wheel, his face comes down to it, big in the glass; then a crack runs under everything."""
    H_.air("night", tgt=(0, 0, .4), y=66, z=-6, stars=True)
    H_.salt(scale=1.5)
    H_.walls(56, 6, 80, 150)
    from f1008_thirst import glass
    G, gf = glass(None, (.18, -.95, 0), .46, fill=.70)
    RG = [K.prim("torus", "rg", K.pbr("rgw2", (.8, 1, .95), .05, coat=1., emit=(.4, .9, .8), es=.5), None, major_radius=1, minor_radius=.03, major_segments=60) for _ in range(3)]
    GR, A = W.Dots(150, (1, .97, .88), .7, "grn"), [(random.Random(i).uniform(-1.5, 1.5), random.Random(i + 200).uniform(-1.6, .7), random.Random(i + 400).random(), random.Random(i + 600).uniform(.5, 1.)) for i in range(150)]
    b = H_.burghi()
    q = random.Random(3)
    CK = []
    p = Vector((-3.2, .9, .012))
    for i in range(22):
        nx = p + Vector((.30, q.uniform(-.16, .12), 0))
        CK.append((K.tube("ck", [p, (p + nx) / 2 + Vector((0, q.uniform(-.05, .05), 0)), nx], .035, K.pbr("ckb", (.02, .015, .01), .95), None), i))
        p = nx
    K.light("AREA", (-3, -3.5, 2.6), 150, (1, .74, .42), 1.4, (0, -.4, .5)).visible_glossy = False
    d = T.we(9) - T.w(9) + .6
    per = .62

    def anim(t, lt, u):
        k = seg(lt, d * .35, d)
        c = (lt / per) % 1
        sh = (.004 + .022 * k) * math.exp(-5 * c) * math.sin(c * 60)
        G.location.z = abs(sh)
        G.rotation_euler = (0, sh * 1.2, 0)
        for i, o in enumerate(RG):
            f = (c + i / 3) % 1
            r = .135 * f
            o.location, o.scale = (.18, -.95, .03 + .46 * .665), (r, r, .10 * (1 - f) + .001)
        P = []
        for x, y, a, v in A:
            g = ((lt / per + a * .25) % 1) * per
            P.append((x, y, max(.010, .010 + (.35 + 1.2 * k) * v * g - 4.9 * g * g)))
        GR.set(P, [.010] * 150)
        dn = ease(seg(lt, .2, 1.0)) * (1 - ease(seg(lt, d * .62, d * .74)))
        place(b, -.42, .10, abs(sh) * 2, .35)
        b.rotation_euler.x = .55 * dn
        s = T.amp(t, "B")
        C.act(t, s, look=(.4 * dn, -.7 * dn), wide=.3 + .7 * k, brow=lerp(.2, -.9, k), yaw=.05, nod=.30 * dn, tilt=.15 * dn, arms=(1.0 + .6 * k, 1.0 + .6 * k), blink=lt - 1.5, shake=k)
        for o, i in CK:
            v = lt - d * .80 - .018 * i
            o.scale = (1, max(.02, min(1, v * 9)) if v > 0 else .001, 1)
            o.location.z = 0 if v > 0 else -.2
        cam((lerp(-1.0, .55, ease(u)), lerp(-2.7, -3.3, u), lerp(.42, .95, u) + sh), (lerp(.05, -.10, u), -.2, lerp(.55, .85, ease(u)) + sh), 25, roll=lerp(-.06, .06, u) + sh * .5)
        return {}
    return anim
