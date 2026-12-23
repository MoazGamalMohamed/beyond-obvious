"""FILM 18, scene 9: the butterfly.

Lines: 0 B this wing is larger than a town! | 1 Z the butterfly is seventy kilometres wide | 2 B and what does the butterfly tell us? | 3 Z it says that it came slanting, and burst while it was in the air | 4 B in the air?! it did not touch the ground? | 5 Z yes; and now answer your own question: why did the middle stay standing? |
6 B because the blow came from above... exactly! | 7 Z well done! a blow from above breaks the branches and does not fell the trunk | 8 B and to the far one the wind came from the side, so it fell! | 9 Z you have solved half of the case, Burghi | 10 B half of it?! I want my whole salary!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_glide)), dict(t0=w(1) - .3, f=live(s_ruler)), dict(t0=w(2) - .3, f=live(s_ask)), dict(t0=w(3) - .3, f=live(s_slant)), dict(t0=w(4) - .3, f=live(s_gap)), dict(t0=w(5) - .3, f=live(s_think)),
            dict(t0=w(6) - .3, f=live(s_above)), dict(t0=w(7) - .3, f=live(s_strip)), dict(t0=w(8) - .3, f=live(s_side)), dict(t0=w(9) - .3, f=live(s_half)), dict(t0=w(10) - .3, f=live(s_salary))]


def land(look="dawn", k=1., n=1500, c=(0., 26.), R=30., seed=3):
    """The butterfly from above: fallen inside the wings, green outside."""
    A.air(look, k)
    A.ground((260, 260), 20, .4, 6)
    q = random.Random(seed)
    P = [(c[0] + q.uniform(-40, 40), c[1] + q.uniform(-32, 36)) for _ in range(n)]
    wg = [A.wing(p[0] - c[0], p[1] - c[1], R) for p in P]
    WF = A.Wood([p for p, v in zip(P, wg) if v < 1], 4, kind="bare", h=(2.8, 4.2), slim=2.0)
    WO = A.Wood([p for p, v in zip(P, wg) if v >= 1.02], 5, h=(2.6, 4.2))
    WF.fall(A.butterfly(c, R, 99, 4., .08), 0)
    return WF, WO


def s_glide(S, T):
    """This wing is larger than a town! Burghi hangs under a kite glider made of his own form, sweeps low over the wing; trunks rush past below him; his shadow runs along."""
    land("dawn", 1.4)
    b = A.burghi()
    GL = K.empty("gl", (0, 0, 0))
    pm = A.PAPER()
    for s in (-1, 1):
        K.mesh("gw", [(0, -.55, .10), (s * 1.55, .30, .02), (s * .8, .42, -.04), (0, .30, .06)], [(0, 1, 2, 3)], pm, GL, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
        K.tube("gw", [(0, -.55, .11), (s * 1.55, .30, .03)], .016, A.WOOD(), GL)
        for i in range(4):
            K.mesh("gi", [(s * (.22 + .22 * i), -.26 + .13 * i, .088 - .012 * i), (s * (.36 + .22 * i), -.18 + .13 * i, .080 - .012 * i), (s * (.36 + .22 * i), -.11 + .13 * i, .074 - .012 * i), (s * (.22 + .22 * i), -.19 + .13 * i, .082 - .012 * i)], [(0, 1, 2, 3)], A.INK(), GL, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .010
        K.tube("gw", [(s * .26, -.05, .06), (s * .22, -.02, -.60)], .010, A.STEEL(), GL)
    K.tube("gw", [(0, -.55, .10), (0, .34, .07)], .018, A.WOOD(), GL)
    K.tube("gw", [(-.30, -.02, -.60), (.30, -.02, -.60)], .014, A.BRASS(), GL)
    l = K.light("AREA", (0, 0, 0), 330, (1, .78, .44), 1.4)
    l.visible_glossy = False

    def anim(t, lt, u):
        x, y, z_ = lerp(-6, 4, u), lerp(42, 22, u), lerp(8.5, 6.2, ease(u)) + .3 * math.sin(lt * 1.8)
        bk = .28 * math.sin(lt * 1.3)
        s = math.sin(lt * 3)
        hd = .46
        bu(T, t, lt, b, x, y, hd, z=z_, look=(.3 * s, -.7), wide=1.1, brow=-.5, tilt=bk, arms=(2.6, 2.6), blink=lt - 1.3)
        GL.location, GL.rotation_euler = (x, y, z_ + 1.80), (-.42, bk, hd)
        d = Vector((math.sin(hd), -math.cos(hd), 0))
        side = Vector((d.y, -d.x, 0))
        c = Vector((x, y, z_)) + d * lerp(3.6, 3.0, u) + side * lerp(1.7, -1.4, ease(u)) + Vector((0, 0, lerp(1.5, .35, u)))
        l.location = c + Vector((0, 0, 1))
        l.rotation_euler = (Vector((x, y, z_ + 1)) - l.location).to_track_quat("-Z", "Y").to_euler()
        cam(tuple(c), (x, y, z_ + lerp(1.05, 1.25, u)), 19, roll=lerp(.16, -.14, u))
        return {}
    return anim


def s_ruler(S, T):
    """The butterfly is seventy kilometres wide. A tape of light runs from wing tip to wing tip; for comparison Ziad puts a toy town on it: once, twice, three times it fits in."""
    land("dawn", 1.6, 1300)
    K.tube("rl", [(-24.5, 32.5, 3.5), (0, 32.5, 3.8), (24.5, 32.5, 3.5)], .16, K.pbr("rlm", (1, .6, .1), .5, emit=(1, .56, .10), es=1.8), None)
    RL = bpy.data.objects["rl"]
    RK = [K.tube("rk", [(-24.5 + 7 * i, 32.5, 3.0), (-24.5 + 7 * i, 32.5, 4.3)], .11, K.pbr("rlm", (1, .6, .1), .5, emit=(1, .56, .10), es=1.8), None) for i in range(8)]
    q = random.Random(4)
    TW = []
    mats = [R.mat("tn%d" % i, c, .8) for i, c in enumerate(((.60, .46, .24), (.44, .17, .05), (.24, .30, .12)))]
    for k in range(3):
        e = K.empty("twn", (-15.5 + 15.5 * k, 27.5, 0))
        for i in range(46):
            a, r = q.uniform(0, 6.283), 5.2 * math.sqrt(q.random())
            h = q.uniform(.8, 1.6) + 3.0 * math.exp(-(r / 1.8) ** 2) * q.random()
            K.prim("cube", "bl", mats[i % 3], e, loc=(r * math.cos(a), r * math.sin(a), h / 2), rot=(0, 0, .3 * (i % 4)), scale=(q.uniform(.28, .5), q.uniform(.28, .5), h / 2), size=2, bevel=.05)
        TW.append(e)

    def anim(t, lt, u):
        RL.data.bevel_factor_end = ease(seg(u, .05, .40))
        for i, o in enumerate(RK):
            o.hide_render = ease(seg(u, .05, .40)) < i / 7 - .01
        for i, e in enumerate(TW):
            f = seg(u, .42 + .13 * i, .54 + .13 * i)
            e.location.z = 9 * (1 - f) ** 2 + .2 + .45 * math.sin(PI * seg(u, .54 + .13 * i, .62 + .13 * i))
            e.scale = (max(1e-3, min(1, f * 5)),) * 3
        k = ease(u)
        cam((lerp(-9, 6, k), lerp(-9, -13, k), lerp(20, 29, k)), (lerp(-3, 0, k), 25.5, 0), 21, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_ask(S, T):
    """And what does the butterfly tell us? A real one, amber and moss green, sits on Burghi's nose; he squints; it whispers at his ear, he nods though he understands nothing."""
    h = A.fallen(51, 260, "dawn", 3.2, 44, 1., (0, 90))
    b = A.burghi()
    E = K.empty("bf", (0, 0, 0))
    m1, m2 = R.mat("bf1", (.70, .28, .02), .6, coat=.3), R.mat("bf2", (.09, .17, .04), .7)
    WG = []
    for s in (-1, 1):
        g = K.empty("bg", (0, 0, 0), E)
        for pt, m, z_ in (([(0, .02), (.05, .12), (.15, .17), (.20, .12), (.17, .03), (.08, -.01)], m1, 0), ([(0, .0), (.09, -.01), (.15, -.05), (.13, -.12), (.06, -.13), (.01, -.05)], m1, .001), ([(.10, .10), (.155, .15), (.185, .115), (.155, .06)], m2, .004), ([(.06, -.05), (.12, -.05), (.11, -.10), (.07, -.105)], m2, .004)):
            K.mesh("bw", [(s * x, y, z_) for x, y in pt], [tuple(range(len(pt)))], m, g, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .003
        WG.append((g, s))
    K.tube("bf", [(0, -.09, .0), (0, 0, .008), (0, .08, .004)], .012, A.BARK(), E, [.6, 1, .9])
    for s in (-1, 1):
        K.tube("bf", [(0, .08, .0), (s * .03, .13, .01), (s * .05, .15, .015)], .0025, A.BARK(), E)
    A.key(1.2, (0, 1.1, 1.25))

    def anim(t, lt, u):
        s = math.sin(lt * 2)
        k = ease(seg(u, .48, .66))
        nd = math.sin(lt * 9) * .10 * (u > .74)
        bu(T, t, lt, b, -.02, 1.3, .10 - .15 * k, z=.05, look=(lerp(0, .7, k), lerp(-.7, .1, k)), wide=.8, brow=-.2, nod=nd, tilt=.05 * s + .14 * k, arms=(1.2, 1.2 + .3 * k), blink=lt - 2.3)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        p0, p1 = H @ Vector((0, -.42, .22)), H @ Vector((.47, -.12, .26))
        inn = Vector((-.9, .4, 1.9)).lerp(p0, ease(seg(u, .0, .16)))
        E.location = inn.lerp(p1, k) + Vector((0, 0, .22 * math.sin(PI * k)))
        E.rotation_euler = (1.0, .1 * s, -1.0 * k)
        fl = 1.25 * abs(math.sin(lt * (13 if (u < .16 or .48 < u < .66) else 3.2)))
        for g, q in WG:
            g.rotation_euler.y = -q * fl
        cam((lerp(-.55, .55, ease(u)), lerp(-.55, -.40, u), lerp(1.45, 1.35, u)), (.06, 1.1, 1.30), 28, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_slant(S, T):
    """It says that it came slanting, and burst while it was in the air. Seen from the side as in a cut: sky, wood, ground; the stone glides down in a slant, glows, bursts high over the tips; arrows of wind run from it down and to both sides."""
    A.air("dusk", .9)
    A.ground((200, 200), 60, .10, 5)
    WD = A.Wood([(x + .3 * math.sin(i * 5), y) for i, x in enumerate(np.linspace(-9, 9, 46)) for y in (6.2 + .5 * math.sin(i * 3), 7.4 + .4 * math.cos(i * 2), 9.0)], 5, h=(1.3, 2.0))
    BP = Vector((.4, 6.6, 6.0))
    RK = A.Rock((0, 0, 0), .42, 3, face=True)
    HL = W.Dots(700, (1, .46, .07), 1.8, "hl")
    q = np.random.default_rng(3).random((700, 4))
    FB = K.prim("ico_sphere", "fb", K.pbr("fbm", (1, .7, .3), .5, emit=(1, .62, .18), es=4.), None, radius=1, subdivisions=4)
    SH = [K.prim("torus", "sw", K.pbr("swm", (1, .8, .5), .4, emit=(1, .66, .26), es=1., alpha=.55), None, loc=BP, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.02, major_segments=90) for _ in range(3)]
    l = K.light("POINT", BP, 0, (1, .70, .30), .5)
    ln = K.tube("tr", [tuple(BP + Vector((9, 0, 5.4))), tuple(BP)], .018, K.pbr("trm", (1, .7, .3), .5, emit=(1, .6, .2), es=1.), None)

    def anim(t, lt, u):
        k = seg(u, .06, .48)
        a = BP + Vector((9, 0, 5.4))
        p = a.lerp(BP, k)
        on = u < .48
        RK.E.location = p if on else (0, -80, 0)
        RK.act(lt, (-.4, -.6), .4 + .5 * k, .1)
        RK.E.rotation_euler = (0, -.2, .35)
        ln.data.bevel_factor_end = k
        d = (a - BP).normalized()
        f = q[:, 0]
        HL.set(np.column_stack([p.x + d.x * 3.4 * f + (q[:, 1] - .5) * .7 * (1 + f), p.y + (q[:, 2] - .5) * .7, p.z + d.z * 3.4 * f + (q[:, 3] - .5) * .7 * (1 + f)]), (.02 + .05 * q[:, 1]) * (1 - f) * on * k + 1e-5)
        g = seg(u, .48, .72)
        FB.location, FB.scale = BP, (max(1e-3, 1.5 * g ** .4 * (1 - g) ** .7),) * 3
        l.data.energy = 22000 * math.exp(-((u - .49) / .04) ** 2) * (u > .46)
        for i, o in enumerate(SH):
            r = 11 * seg(u, .49 + .05 * i, .92 + .05 * i)
            o.scale = (r + 1e-3, r + 1e-3, 1)
            o.hide_render = not 0 < r < 10.8
        r = 11 * seg(u, .49, .92)

        def fn(x, y):
            D_ = math.hypot(x - BP.x, BP.z - 1)
            kk = min(1, max(0, (r - D_) / 1.2))
            return x - BP.x, .15, kk * (abs(x - BP.x) > 1.6)
        WD.fall(fn, lt)
        sh = .05 * math.sin(lt * 60) * math.exp(-max(0, u - .49) * 10) * (u > .49)
        cam((lerp(1.6, -.6, ease(u)) + sh, lerp(-6.5, -5.4, u), lerp(3.6, 3.2, u) + sh), (lerp(.9, .3, u), 6.6, lerp(3.9, 3.3, u)), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_gap(S, T):
    """In the air?! It did not touch the ground? Burghi holds a ruler between a floating stone and the moss, on tiptoe, on a trunk, on his own case; the ruler is too short, he adds his form."""
    h = A.fallen(53, 260, "dawn", 3.4, 44, 1., (0, 90))
    b = A.burghi()
    RK = A.Rock((.75, 1.6, 2.6), .42, 3, hat=True)
    F = A.Form(.17, 60, 14)
    CS = K.prim("cube", "cs", A.LEATH(), None, loc=(-.10, 1.45, .17), scale=(.36, .24, .17), size=2, bevel=.04)
    A.key(1.2, (.1, 1.4, 1.6))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        up = ease(seg(u, .10, .28))
        RK.E.location = (.75, 1.6, 2.35 + .06 * math.sin(lt * 2) + .22 * ease(seg(u, .55, .75)))
        RK.act(lt, (-.7, -.8), .1, .3)
        bu(T, t, lt, b, -.10 + .02 * s, 1.45, .35, z=.34 * up + .05 * abs(s) * (u > .55), look=(.5, .9 - 1.6 * (.36 < u < .50)), wide=.9, brow=-.5, nod=-.12, tilt=.07 * s, arms=(1.3, 2.9), blink=lt - 1.7)
        L_ = lerp(.3, 1.0, ease(seg(u, .15, .55)))
        tp = RK.E.location.z - .40
        F.set(lambda q: (Vector((.75 + .03 * math.sin(q * 9 + lt * 3), 1.42, .05 + (tp - .05) * q * L_)), Vector((1, 0, 0))), Vector((0, -.005, 0)))
        cam((lerp(-1.0, .85, ease(u)), lerp(-1.7, -1.55, u), lerp(.75, 1.35, u)), (.26, 1.5, lerp(1.45, 1.52, u)), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim


def poles(look="dawn", k=1., seed=55, n=110, clear=3.6):
    A.air(look, k)
    A.ground((160, 160), 45, .08, seed)
    A.Wood(n, seed, (-15, 15, clear, 34), "bare", (4.6, 7.2), slim=1.1)


def s_think(S, T):
    """And now answer your own question: why did the middle stay standing? Ziad points at the thread round Burghi's claw; in his head cogs: his forehead lid opens, small wheels turn, a cuckoo looks out."""
    poles("dawn", 1., 55)
    b = A.burghi()
    z = A.ziad((.70, 1.45, 0), -.55)
    H = bpy.data.objects["b_head"]
    HA = bpy.data.objects["bow"]
    z0 = HA.location.copy()
    CG = []
    for i, (x, r, m) in enumerate(((-.10, .10, A.BRASS()), (.07, .075, A.RUST()), (.0, .055, A.STEEL()))):
        e = K.empty("cg", (x, -.02 + .02 * i, .50 + .09 * (i == 2) + .02), H)
        K.prim("cylinder", "cg", m, e, rot=(PI / 2, 0, 0), radius=r, depth=.03, vertices=40)
        for j in range(12):
            a = j * PI / 6
            K.prim("cube", "cg", m, e, loc=(r * math.cos(a), 0, r * math.sin(a)), rot=(0, -a, 0), scale=(.018, .014, .012), size=2)
        CG.append((e, (1, -1.33, 1.8)[i]))
    from f1801_claim import bird
    BE, bact = bird((0, 0, 0), .62, 0)
    TH = K.tube("th", [(0, 0, 0)] * 4, .008, A.REDB(), None)
    KN = K.prim("torus", "kn", A.REDB(), None, major_radius=.045, minor_radius=.012, major_segments=30)
    A.key(1.2, (.1, 1.3, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        op = ease(seg(u, .40, .52))
        bu(T, t, lt, b, -.42, 1.35, .35, z=.05, look=(.35 * math.sin(lt * 3), .8 * op), wide=.7, brow=.5 * s, tilt=.06 * s, arms=(1.2, 2.1), blink=lt - 1.6)
        HA.location = z0 + Vector((.02, .20, .16)) * op
        HA.rotation_euler = (-.05 - 1.1 * op, .09, 0)
        for e, v in CG:
            e.scale = (max(1e-3, op),) * 3
            e.rotation_euler.y = lt * 2.2 * v
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation.copy()
        KN.location, KN.rotation_euler = h, (.5, .4, 0)
        A.pts(TH, [h, h + Vector((.05, -.02, -.12)), h + Vector((.02 + .02 * s, -.02, -.24)), h + Vector((.07, 0, -.34))])
        ck = ease(seg(u, .66, .74)) * (1 - ease(seg(u, .90, .96)))
        BE.location = H.matrix_world @ Vector((.0, -.10 - .10 * ck, .46 + .12 * ck)) if ck > .02 else (0, -50, 0)
        bact(lt, abs(math.sin(lt * 9)), 0, 0)
        zi(T, t, z, None, A.grip(z, h + Vector((.16, -.02, .02)), -1.6, .25), ease(seg(u, .04, .18)), brows=.45, yaw=-.12, pitch=.12, blink=lt - 2.1)
        cam((lerp(.75, -.50, ease(u)), lerp(-1.0, -1.15, u), lerp(1.25, 1.65, u)), (lerp(.10, .02, u), 1.4, 1.34), 23, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_above(S, T):
    """Because the blow came from above... exactly! Burghi shoots up like a spring between the poles: the camera looks straight up the trunks: all tips point at one bright place in the sky."""
    A.air("dawn", 1.)
    A.ground((160, 160), 45, .08, 57)
    q = random.Random(5)
    for i in range(34):
        a = i * 2.4
        r = 1.5 + 5.5 * math.sqrt((i + .5) / 34)
        x, y = r * math.cos(a), 1.5 + r * math.sin(a)
        K.tube("bg", [(x, y, -.1), (x * .99, y, 5), (x * .98, y, 11 + q.uniform(-1.5, 2))], .15 + .05 * q.random(), A.BARE(), None, [1.3, 1, .4])
        for j in range(9):
            b_ = j * 2.4 + i
            z_ = 2 + j * 1.0
            K.tube("bb", [(x, y, z_), (x + .30 * math.cos(b_), y + .30 * math.sin(b_), z_ + .06)], .028, A.BARE(), None, [1.3, .6])
    SK = K.prim("cylinder", "sky", K.pbr("skm", (.10, .22, .15), .9, emit=(.16, .30, .19), es=.9), None, loc=(0, 1.5, 60), radius=118, depth=.1, vertices=60)
    SN = K.prim("uv_sphere", "sn", K.pbr("snm", (1, .8, .4), .5, emit=(1, .72, .30), es=5.), None, loc=(0, 1.7, 42), radius=1.0, segments=50, ring_count=30)
    RY = W.Dots(500, (1, .72, .30), 1.0, "ry")
    d = np.random.default_rng(3).random((500, 4))
    b = A.burghi()
    K.light("AREA", (0, 1.4, 6), 700, (1, .80, .44), 1.2, (0, 1.4, 0))
    K.light("AREA", (.8, .2, .2), 90, (.6, 1, .75), 1., (0, 1.4, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        j = ease(seg(u, .40, .58))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, .10, 1.75, .0, z=.25 + 1.5 * j + .06 * s, look=(0, .7 - 1.4 * j), wide=1. + .2 * j, brow=-.6, nod=.55 * j, tilt=.08 * s, arms=(lerp(1.5, 2.8, j), lerp(1.5, 2.8, j)), blink=lt - 1.6)
        SN.scale = (1 + 1.6 * j,) * 3
        f = (lt * .7 + d[:, 0]) % 1
        a = 6.283 * d[:, 1]
        r = .3 + 4.5 * d[:, 2]
        RY.set(np.column_stack([r * np.cos(a), 1.7 + r * np.sin(a), 11 - 10 * f]), (.010 + .02 * d[:, 3]) * j + 1e-5)
        cam((lerp(-.55, .30, ease(u)), lerp(.55, .72, u), lerp(.25, .32, u)), (.05, 1.75, lerp(2.2, 5.6, u)), 17, roll=lerp(-.30, .22, ease(u)))
        return {}
    return anim


def s_strip(S, T):
    """A blow from above breaks the branches and does not fell the trunk. One larch in the middle of the picture; from above a ring of pressed air drops round it like a barber's cape: all branches fall off at once; the bare trunk shivers and stands."""
    poles("dawn", 1., 59, 90, 6.)
    A.key(1.2, (0, 2.0, 2.0))
    x0, y0 = 0., 2.6
    TK = K.tube("tk", [(0, 0, 0), (0, 0, 2.2), (0, 0, 4.4)], .13, A.BARE(), None, [1.3, 1, .4])
    TK.location = (x0, y0, 0)
    BR = []
    q = random.Random(4)
    for i in range(64):
        z_ = .85 + 3.4 * i / 63
        L_ = lerp(1.0, .18, (i / 63) ** .9)
        e = K.empty("br", (x0, y0, z_))
        a = i * 2.4
        e.rotation_euler = (0, .28, a)
        K.tube("br", [(.05, 0, 0), (L_ * .55, 0, .03), (L_, 0, -.06)], .020, A.BARK(), e, [1.2, .8, .3])
        for j in range(4):
            x = L_ * (.3 + .2 * j)
            for s in (-1, 1):
                K.tube("br", [(x, 0, 0), (x + .10, s * .16 * (1.2 - .15 * j) * (.5 + .5 * L_), -.03)], .034 * (.5 + .5 * L_), A.LEAF(), e, [1.1, .15])
        BR.append((e, z_, a, q.random()))
    RG = [K.prim("torus", "rg", K.pbr("swm", (1, .8, .5), .4, emit=(1, .70, .34), es=1.1, alpha=.6), None, major_radius=1, minor_radius=.022, major_segments=80) for _ in range(4)]
    DU = W.Dots(420, (.60, .44, .20), .2, "du")
    d = np.random.default_rng(3).random((420, 4))

    def anim(t, lt, u):
        zf = 5.6 - 6.2 * seg(u, .20, .46)
        for i, o in enumerate(RG):
            z_ = 5.6 - 6.2 * seg(u, .16 + .02 * i, .46 + .02 * i)
            o.location = (x0, y0, max(.05, z_))
            r = .75 + .5 * (z_ < .1) + 2.6 * seg(u, .46 + .02 * i, .75 + .02 * i)
            o.scale = (r, r, 1)
            o.hide_render = not (.16 + .02 * i < u < .74 + .02 * i)
        for e, z_, a, p in BR:
            t0 = .20 + .26 * (5.6 - z_) / 6.2
            g = max(0, (u - t0) * D_)
            zz = z_ - .5 * g - 3.6 * g * g
            fl = .06 + .16 * p
            r = min(.55, .6 * g) * (.5 + p)
            lie = zz < fl
            e.location = (x0 + r * math.cos(a), y0 + r * math.sin(a), max(fl, zz))
            e.rotation_euler = (0, lerp(.28, .02 if lie else .28 + 1.2 * min(1, g * 2), min(1, g * 3)), a + .6 * min(1, g))
        sh = .05 * math.exp(-max(0, u - .42) * 9) * (u > .42) + .02 * (.2 < u < .46)
        TK.rotation_euler = (sh * math.sin(lt * 38), sh * math.sin(lt * 33), 0)
        g = seg(u, .44, .85)
        an = 6.283 * d[:, 0]
        rr = .3 + 2.6 * g * (.4 + .6 * d[:, 1])
        DU.set(np.column_stack([x0 + rr * np.cos(an), y0 + rr * np.sin(an), .05 + .5 * g * d[:, 2]]), (.01 + .03 * d[:, 3]) * (0 < g) * (1 - g) + 1e-5)
        cam((lerp(-1.5, .9, ease(u)), lerp(-2.6, -2.1, u), lerp(.7, 1.6, u)), (0, 2.6, lerp(2.15, 1.95, u)), 20, roll=lerp(.07, -.05, u))
        return {}
    D_ = T.w(8) - T.w(7)
    return anim


def s_side(S, T):
    """And to the far one the wind came from the side, so it fell! Burghi plays the tree himself: branches in the claws; Ziad blows with a bellows from above: he stands; from the side: he goes over like a skittle, behind him the whole wood in a row."""
    A.air("dawn", 1.)
    A.ground((160, 160), 45, .08, 61)
    WD = A.Wood([(-1.2 + 1.15 * i, 4.2 + .35 * (i % 2)) for i in range(9)], 5, h=(3.0, 3.8))
    A.Wood(110, 7, (-20, 20, 9, 34), h=(3, 5))
    b = A.burghi()
    z = A.ziad((-1.45, 1.55, 0), .75)
    TW = []
    for k in range(2):
        e = K.empty("tw", (0, 0, 0))
        K.tube("tw", [(0, 0, -.05), (0, 0, .5)], .014, A.BARK(), e, [1.2, .5])
        for i in range(8):
            a = i * 2.4
            K.tube("tw", [(0, 0, .08 + .05 * i), (.12 * math.cos(a), .12 * math.sin(a), .16 + .05 * i)], .026, A.LEAF(), e, [1.1, .2])
        TW.append(e)
    BL = K.empty("bl", (0, 0, 0))
    lp = [K.prim("cube", "bl", A.WOOD(), BL, scale=(.16, .11, .012), size=2, bevel=.01) for _ in (0, 1)]
    K.prim("cube", "bl", A.LEATH(), BL, scale=(.13, .095, .05), size=2, bevel=.03)
    K.tube("bl", [(.15, 0, 0), (.32, 0, 0)], .026, A.BRASS(), BL, [1.2, .7])
    WI = W.Dots(420, (.70, .62, .36), .35, "wi")
    d = np.random.default_rng(3).random((420, 4))
    A.key(1.2, (0, 1.4, 1.2))

    def anim(t, lt, u):
        blo = seg(u, .46, .56)
        f = seg(u, .52, .72)
        s = math.sin(lt * 3)
        fa = f * f * 1.45
        bu(T, t, lt, b, .15, 1.45, -.1, z=.02, look=(-.5, .1), wide=.8 + .3 * (f > 0), brow=-.4, tilt=.05 * s * (f <= 0), arms=(2.5 + .1 * s, 2.5 - .1 * s), blink=lt - 1.3)
        b.rotation_euler.y = fa
        bpy.context.view_layer.update()
        for e, n in zip(TW, ("b_hand.1", "b_hand.-1")):
            o = bpy.data.objects.get(n) or bpy.data.objects["b_hand.1"]
            e.location = o.matrix_world.translation
            e.rotation_euler = (0, fa + (.25 if n == "b_hand.1" else -.25), 0)
        g = Vector((-.92, 1.28, 1.18))
        op = .5 + .5 * math.sin(lt * 9) * (u < .6)
        BL.location, BL.rotation_euler = g, (0, 0, .10)
        for o, q in zip(lp, (-1, 1)):
            o.location, o.rotation_euler = (0, 0, q * (.03 + .05 * op)), (0, q * -.35 * op, 0)
        zi(T, t, z, A.grip(z, g + Vector((-.16, .04, -.08)), -1.2, .8), A.grip(z, g + Vector((-.16, .0, .12 + .05 * op)), -1.2, .8), 1., brows=.5, yaw=-.2, pitch=.12, blink=lt - 1.9)
        a = (lt * 1.5 + d[:, 0]) % 1
        on = (u > .40) * 1.
        WI.set(np.column_stack([-.6 + 6.5 * a, 1.3 + 3.2 * a * d[:, 1] + .2 * (d[:, 2] - .5), 1.18 + (d[:, 2] - .5) * (.1 + 1.6 * a) + .05 * np.sin(a * 14)]), (.006 + .012 * d[:, 3]) * on * np.sin(PI * a) + 1e-5)
        WD.fall(lambda x, y: (1, .1, min(1, max(0, (seg(u, .56, .96) * 11 - (x + 1.4)) / 1.8))), lt)
        cam((lerp(-.9, .85, ease(u)), lerp(-2.0, -2.3, u), lerp(1.0, 1.55, u)), (lerp(-.35, .35, ease(u)), 1.8, lerp(1.25, 1.15, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_half(S, T):
    """You have solved half of the case, Burghi. Ziad tears a medal of tin... in the middle, and pins one half on him; the other half stays in his own pocket."""
    poles("dawn", 1., 63)
    b = A.burghi()
    z = A.ziad((.62, 1.25, 0), -.80)
    MD = []
    for s in (-1, 1):
        e = K.empty("md", (0, 0, 0))
        n = 24
        v = [(0, 0, 0)] + [(s * .10 * math.sin(PI * i / n), 0, .10 * math.cos(PI * i / n)) for i in range(n + 1)]
        K.mesh("md", v, [(0, i, i + 1) for i in range(1, n + 1)], A.BRASS(), e, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .018
        K.mesh("md", [(0, -.012, .10), (s * .045, -.012, .10), (s * .045, -.012, .22), (0, -.012, .22)], [(0, 1, 2, 3)], A.RUST(), e, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
        MD.append((e, s))
    A.key(1.2, (.1, 1.2, 1.25))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        br = ease(seg(u, .26, .36))
        pn = ease(seg(u, .46, .64))
        pr = ease(seg(u, .66, .80))
        bu(T, t, lt, b, -.40, 1.25, .40 - .3 * pr, z=.05 + .05 * pr, look=(.6 * (1 - pr), -.3 * (1 - pr) + .3 * pr), wide=.7 + .3 * pr, brow=-.3, nod=-.10 * pr, tilt=.05 * s, arms=(1.2, 1.2 + .6 * pr), blink=lt - 1.8)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_body"].matrix_world @ Vector((-.09, -.305, .30))
        m = Vector((.16, .86, 1.28))
        a = m + Vector((-.10 * br, 0, .02 * br))
        q = m + Vector((.12 * br, 0, .02 * br))
        MD[0][0].location = a.lerp(c, pn)
        MD[0][0].rotation_euler = (0, -.25 * br * (1 - pn), .35 * pn)
        MD[1][0].location = q
        MD[1][0].rotation_euler = (0, .25 * br, 0)
        zi(T, t, z, A.grip(z, q + Vector((.08, .06, .05)), -1.5, .9), A.grip(z, MD[0][0].location + Vector((.02, .06, .12)) if u < .68 else Vector((.25, .85, 1.0)), -1.5, .9), 1., brows=.4, yaw=-.15, pitch=.10, lean=.05 * pn, blink=lt - 1.4)
        cam((lerp(-.75, .55, ease(u)), lerp(-1.05, -.95, u), lerp(1.35, 1.5, u)), (.05, 1.2, 1.28), 25, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_salary(S, T):
    """Half of it?! I want my whole salary! He turns out his tummy drawer: one screw falls out; he sits down on the ground in strike, puts up a tent of paper forms, and drums with two matches on his bowler."""
    poles("dawn", 1., 65)
    b = A.burghi()
    F = A.Form(.55, 60, 14)
    M1, M2 = A.match(None, (0, 0, 0), .40), A.match(None, (0, 0, 0), .40, True)
    HA = bpy.data.objects["bow"]
    HA.parent = None
    SC = K.empty("sc", (0, 0, 0))
    K.prim("cylinder", "sc", A.STEEL(), SC, radius=.020, depth=.09, vertices=20)
    K.prim("cylinder", "sc", A.STEEL(), SC, loc=(0, 0, .05), radius=.042, depth=.025, vertices=6)
    A.key(1.2, (0, 1.1, 1.0))

    def anim(t, lt, u):
        s = math.sin(lt * 16)
        dn = ease(seg(u, .22, .36))
        bu(T, t, lt, b, 0, 1.35, .05 * math.sin(lt * 3), z=.10 - .36 * dn, look=(0, .1), wide=.8, brow=1.1, tilt=.07 * math.sin(lt * 5), arms=(1.35 + .35 * max(0, s) * dn, 1.35 + .35 * max(0, -s) * dn), blink=lt - 1.7)
        bpy.context.view_layer.update()
        HA.location, HA.rotation_euler = (0, .84, lerp(1.45, .30, dn) + .012 * abs(s) * dn), (0, 0, 0)
        for o, n, q in ((M1, "b_hand.1", 1), (M2, "b_hand.-1", -1)):
            h = bpy.data.objects.get(n)
            p = (h.matrix_world.translation if h else Vector((q * .4, 1.0, .7)))
            tg = Vector((q * .10, .86, .58 + .22 * max(0, q * s)))
            o.location, o.rotation_mode = p, "QUATERNION"
            o.rotation_quaternion = (tg - p).to_track_quat("Z", "Y")
            o.scale = (max(1e-3, dn),) * 3
        g = (u - .06) * 3.4
        SC.location = (.10 * g, 1.0 - .25 * g, max(.03, .55 + .5 * g - 2.8 * g * g)) if g > 0 else (0, -50, 0)
        SC.rotation_euler = (1.4, g * 4 if g < .7 else 2.8, 0)
        k = ease(seg(u, .40, .66))
        F.set(lambda q: (Vector((lerp(-.95, .95, q), 1.62, .04 + k * 1.95 * (1 - abs(2 * q - 1)) ** .85)), Vector((.5, .86, 0))), Vector((0, -.004, .006)))
        cam((lerp(.95, -.45, ease(u)), lerp(-1.25, -1.5, u), lerp(1.25, .95, u)), (0, 1.25, lerp(1.0, .92, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim
