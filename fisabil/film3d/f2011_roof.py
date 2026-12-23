"""FILM 20, scene 11: the flat roof.

Lines: 0 B this is the last floor! Why did we stop? | 1 Z because there is a lid above us, so the lift climbs no more | (bonk: the cloud bumps its head) | 2 B a lid of air?! | 3 Z yes: so the cloud spreads to every side, like a table | 4 B how lovely this roof is! I shall open a restaurant here! |
5 Z and how many shops like this one are open now? | 6 B three? four? | 7 Z about two thousand, at this moment! | 8 B two thousand lifts! With no stop button?! | 9 Z but they stop by themselves. And that is our hope
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
SOURCES = [(1, 1, "NOAA PSL"), (3, 3, "NOAA PSL"), (7, 7, "NOAA NSSL")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_last)), dict(t0=w(1) - .3, f=live(s_lid)), dict(t0=e(1) + .15, f=live(s_bonk)), dict(t0=w(2) - .3, f=live(s_air)), dict(t0=w(3) - .3, f=live(s_table)), dict(t0=w(4) - .3, f=live(s_food)),
            dict(t0=w(5) - .3, f=live(s_many)), dict(t0=w(6) - .3, f=live(s_three)), dict(t0=w(7) - .3, f=live(s_globe)), dict(t0=w(8) - .3, f=live(s_swarm)), dict(t0=w(9) - .3, f=live(s_hope))]


def roof(seed=1, k=1.25, flat=2.6, far=True):
    """The top of the anvil: a wide white plain under the first stars; other towers far away with light in them."""
    A.air("stars", k)
    h = I.floor("lemon", 130 + seed, flat=flat, size=(90, 70), y=24, amp=.30)
    q = np.random.default_rng(seed).random((90, 3))
    D1 = W.Dots(90, (1, .90, .66), 2.4, "sta")
    D1.set(np.column_stack([-46 + 92 * q[:, 0], 80 + 0 * q[:, 0], 13 + 36 * q[:, 1]]), .05 + .09 * q[:, 2])
    if far:
        I.tower((-19, 58, -5), .75, "lemon", seed=seed + 1)
        I.tower((21, 66, -6), .9, "lemon", seed=seed + 2)
    return h


def ripples(n=4, col=(.30, .95, .70)):
    """Rings on the invisible lid. f(c, g, r): centre, 0..1, size; the rings lie flat."""
    m = K.pbr("t_rp", col, .3, emit=(.16, .80, .52), es=.9)
    O = [K.prim("torus", "rip", m, None, major_radius=1., minor_radius=.016, major_segments=90) for _ in range(n)]

    def f(c, g, r=1.2, rot=(0, 0, 0)):
        for i, o in enumerate(O):
            u = g - .13 * i
            on = 0 < u < 1
            o.location, o.rotation_euler = c, rot
            o.scale = (r * u + 1e-4, r * u + 1e-4, max(.01, 1 - u)) if on else (1e-4,) * 3
    return f


def s_last(S, T):
    """This is the last floor! Why did we stop? The cage shoots up through the white plain, stops dead, snow falls from it; Burghi pulls the lever left, right, shakes it, comes off with it in his claw."""
    roof(1)
    L_ = I.Lift(lamp=80)
    I.bank([(1.75 * math.cos(i * .63), .2 + 1.75 * math.sin(i * .63), -.42, .62) for i in range(10)], "lemon", 3)
    b = I.burghi()
    LV = K.empty("lvv", (0, 0, 0))
    K.tube("lvv", [(0, 0, -.16), (0, 0, .14)], .017, A.STEEL(), LV)
    K.prim("uv_sphere", "lvv", I.RED(), LV, loc=(0, 0, .17), radius=.052, segments=28, ring_count=16)
    n = 260
    q = np.random.default_rng(3).random((n, 4))
    SN = W.Dots(n, (.92, .84, .60), .2, "rs")
    I.key(1.1, (0, -.3, 1.3))

    def anim(t, lt, u):
        k = seg(u, 0, .14)
        zz = lerp(-3.4, 0, 1 - (1 - k) ** 2) + .16 * math.exp(-max(0, u - .14) * 26) * math.sin(max(0, u - .14) * 70) + .09
        L_.E.location.z = zz
        L_.dial(.97 + .02 * math.sin(lt * 31) * (u < .5))
        s = math.sin(lt * 11)
        off = seg(u, .62, .66)
        bu(T, t, lt, b, .02, -.45, .30, z=zz + .02, look=(lerp(.2, .7, off), lerp(.7, .1, off)), wide=.8 + .3 * off, brow=-.6 + .8 * off, nod=-.08 * (1 - off), tilt=.08 * s * (1 - off) + .14 * off, arms=(1.0, lerp(1.6 + .35 * s, 2.0, off)), blink=lt - 1.5)
        bpy.context.view_layer.update()
        LV.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.05, .04))
        LV.rotation_euler = (0, .35 * s * (1 - off) + .3 * off, 0)
        g = seg(u, .10, .5)
        a = q[:, 0] * 6.283
        SN.set(np.column_stack([(1.3 + 1.6 * g * q[:, 1]) * np.cos(a), .1 + (1.3 + 1.6 * g * q[:, 1]) * np.sin(a), 2.2 * q[:, 2] + 2.4 * g - 6. * g * g]), .024 * q[:, 3] * (0 < g < 1) + 1e-5)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.9, -2.9, u), lerp(1.9, 1.35, u)), (0, 0, lerp(1.5, 1.25, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_lid(S, T):
    """Because there is a lid above us. Ziad on top of the cage's roof reaches up; his palms lie flat on nothing, like a mime; from his fingers green rings run over an invisible ceiling; he pushes with all his weight, it gives not a hair."""
    roof(2)
    z = I.ziad((-.10, .95, 0), .10)
    I.puff((-.1, 1.0, -.62), (1.15, .95, .66), "lemon", None, 3)
    F1, F2 = ripples(4), ripples(4)
    I.key(1.15, (0, .9, 1.6))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        zc = 1.90
        k = ease(seg(u, .10, .24))
        sl = .16 * math.sin(lt * 1.3)
        p1, p2 = Vector((.40 + sl, .72, lerp(1.2, zc - .10, k))), Vector((-.56 + sl, .74, lerp(1.1, zc - .10, k)))
        zi(T, t, z, A.grip(z, p1, -1.57, .1), A.grip(z, p2, -1.57, .1), ease(seg(u, .02, .12)), .55 * seg(u, .5, .62), yaw=.25 * s, pitch=lerp(-.05, -.30, k) + .25 * seg(u, .72, .82), brows=.7, blink=lt - 1.5, lean=.03 * math.sin(lt * 9) * seg(u, .5, .6))
        g = max(0, lt - .3)
        F1((p1.x, p1.y, zc), (g * .55) % 1.5 if k > .9 else 0, 1.7)
        F2((p2.x, p2.y, zc), (g * .55 + .7) % 1.5 if k > .9 else 0, 1.7)
        cam((lerp(-1.2, .55, ease(u)), lerp(-1.9, -1.6, u), lerp(1.05, 1.40, u)), (-.05, .85, lerp(1.55, 1.68, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bonk(S, T):
    """Bonk: the cloud bumps its head. A round white head of cloud with sleepy eyes grows out of the plain, up, up, faster; thump against the lid; it goes flat as a pancake, eyes wide, a lump, stars of brass turn round it."""
    roof(3)
    CL = K.empty("cl", (0, 1.6, 0))
    BO = [I.puff(p, r, "lemon", CL, i) for i, (p, r) in enumerate((((0, 0, 0), .72), ((-.55, .1, -.25), .52), ((.55, .1, -.25), .55), ((-.25, .1, .32), .46), ((.30, .12, .30), .42), ((0, .2, -.6), .7)))]
    EY = Q.eyes(CL, .115, .19, -.74, .10)
    LD = [K.prim("uv_sphere", "ld", I.cmat("lemon"), CL, loc=(s * .19, -.755, .17), scale=(.135, .10, .075), segments=30, ring_count=18) for s in (-1, 1)]
    MO = K.prim("uv_sphere", "mo", A.INK(), CL, loc=(0, -.78, -.17), scale=(.06, .03, .05), segments=24, ring_count=14)
    ST = [K.prim("ico_sphere", "bs", I.GOLD(), None, subdivisions=1, radius=.055) for _ in range(6)]
    F = ripples(5)
    I.key(1.2, (0, 1.4, 1.3))
    LG = I.warm(500, ((-1, 1), (.9, 2.4), (-1, 1.6)), 5)

    def anim(t, lt, u):
        LG(lt, 3., .1, 1 - seg(u, .36, .4))
        k = seg(u, .02, .36)
        hit = seg(u, .36, .385)
        h = math.exp(-max(0, u - .385) * 5)
        zc = lerp(-.9, 1.35, k ** 1.8)
        fl = lerp(1, .45, hit) if u < .385 else lerp(.86, .45, h) + .10 * math.sin(max(0, u - .385) * 40) * h
        CL.location.z = zc + (1 - fl) * .55
        CL.scale = (1 / math.sqrt(fl), 1 / math.sqrt(fl), fl)
        CL.rotation_euler = (0, .10 * math.sin(lt * 9) * h * (u > .385), 0)
        for s, o in zip((-1, 1), LD):
            o.location.z = lerp(.13, .30, hit)
        MO.scale = (.06 * (1 + 1.0 * hit * h), .03, .05 * (1 + 1.6 * hit * h))
        for i, o in enumerate(ST):
            a = lt * 3 + i * PI / 3
            o.location = (.95 * math.cos(a), 1.3 + .55 * math.sin(a), 2.05 + .05 * math.sin(lt * 5 + i))
            o.rotation_euler = (lt * 3, lt * 2, 0)
            o.scale = (seg(u, .42, .5) + 1e-4,) * 3
        F((0, 1.5, 2.20), max(0, (u - .37) * 1.9), 3.2)
        sh = .04 * math.sin(lt * 60) * h * (u > .37)
        cam((lerp(-.9, .5, ease(u)), lerp(-2.7, -2.2, u), lerp(.8, 1.3, u) + sh), (0, 1.3, lerp(1.1, 1.42, u) + sh), 22, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_air(S, T):
    """A lid of air?! Burghi knocks on it with one claw like on a door, listens, licks it, squashes his face flat against it from below; the camera looks down on him through it."""
    roof(4)
    b = I.burghi(hat=False)
    HT = I.pillbox(None, 1.)
    I.puff((0, .55, -.30), (.8, .75, .40), "lemon", None, 2)
    F = ripples(5)
    I.key(1.25, (0, .4, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        kn = 1 - seg(u, .40, .46)
        up = ease(seg(u, .46, .56))
        bu(T, t, lt, b, 0, .55, .12, z=.10 + .16 * up, look=(.15 * s, .9), wide=1.1, brow=.6, nod=-.45 - .18 * up, tilt=.10 * math.sin(lt * 3), arms=(lerp(1.1, 2.5, up), lerp(2.5 + .22 * abs(s), 2.5, up)), blink=lt - 1.2)
        zc = 1.72
        HT.location = (.62, .75, .32)
        HT.rotation_euler = (.2, .15, .4)
        F((.22, .32, zc), (lt * .8) % 1.5, 1.1)
        cam((lerp(.9, -.35, ease(u)), lerp(-1.15, -.85, u), lerp(2.1, 2.45, u)), (0, .48, lerp(1.10, 1.22, u)), 23, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_table(S, T):
    """So the cloud spreads to every side like a table. A small storm grows between Ziad's hands: a column shoots up, meets the lid, runs out flat on all sides until it is a round table; he puts a cup on it."""
    roof(5)
    z = I.ziad((0, 1.25, 0), .0)
    q = random.Random(4)
    CO = [(I.puff((0, 0, 0), 1., "storm" if i < 14 else "lemon", None, i), i) for i in range(34)]
    AN = [(I.puff((0, 0, 0), 1., "lemon", None, i + 7), i * 2.4, math.sqrt((i + .5) / 70), q.uniform(.8, 1.2)) for i in range(70)]
    CP = K.empty("cp", (0, 0, 0))
    V.lathe("cp", [(0, 0), (.045, 0), (.062, .06), (.066, .10), (.060, .10), (.040, .01), (0, .012)], A.CREAM(), CP, n=40)
    K.prim("torus", "cp", A.CREAM(), CP, loc=(.075, 0, .055), rot=(PI / 2, 0, 0), major_radius=.028, minor_radius=.008, major_segments=30)
    F = ripples(4)
    I.puff((0, 1.2, -.60), (1.25, 1.1, .62), "lemon", None, 3)
    I.key(1.2, (0, .8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .30))
        sp = ease(seg(u, .28, .72))
        zt = 1.20
        for o, i in CO:
            f = (i + .5) / 34
            a = i * 2.4 + lt * .8
            r = .13 + .05 * math.sin(f * 9)
            o.location = (r * math.cos(a), .45 + r * math.sin(a), .55 + (zt - .60) * f * k)
            o.scale = ((.10 + .05 * f) * min(1, k * 3) + 1e-4,) * 3
        for o, a, d, j in AN:
            r = .72 * d * sp
            o.location = (r * math.cos(a), .45 + .8 * r * math.sin(a), zt - .035 * j * (1 - .4 * d))
            g = min(1, sp * 4)
            o.scale = (.115 * j * g + 1e-4, .115 * j * g + 1e-4, .055 * j * g + 1e-4)
        F((0, .45, zt + .08), seg(u, .27, .60) * 1.3, 1.1)
        c = ease(seg(u, .78, .90))
        s = math.sin(lt * 2.2)
        w = lerp(.24, .62, sp)
        p = Vector((lerp(.55, .30, c), .22, lerp(1.50, zt + .05, c)))
        CP.location = p
        CP.scale = (seg(u, .72, .76) + 1e-4,) * 3
        L1 = A.grip(z, p + Vector((.05, .06, .06)), -1., .7) if u > .72 else (w, -.42, 1.24 + .02 * s, -1.4, .2)
        zi(T, t, z, L1, (-w, -.42, 1.24 - .02 * s, -1.4, .2), ease(seg(u, .0, .12)), .2, yaw=.15 * s, pitch=lerp(.20, .08, u), brows=.6, blink=lt - 1.6)
        cam((lerp(-1.0, .45, ease(u)), lerp(-1.9, -1.6, u), lerp(1.10, 1.62, u)), (0, .7, lerp(1.22, 1.28, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_food(S, T):
    """How lovely is this roof! I shall open a restaurant here! Red cloth over a round table, chandelier hung on nothing at all, chairs of cloud; Burghi, a napkin over his arm, flips a pancake of cloud in a pan; it sticks to the lid."""
    roof(6)
    b = I.burghi()
    TB_ = K.empty("tb", (.62, .62, 0))
    V.lathe("tb", [(0, .78), (.50, .78), (.53, .765), (.545, .60), (.56, .44)], mat("t_cl", (.60, .040, .012), .85, bump=.4, bscale=40), TB_, n=90, wave=.05, k=11)
    V.lathe("tb", [(.0, .783), (.30, .783), (.30, .785), (0, .786)], A.CREAM(), TB_, n=60)
    PL = V.lathe("tb", [(0, .79), (.12, .792), (.165, .82), (.16, .822), (.11, .80), (0, .80)], I.GOLD(), TB_, n=60)
    cn = V.candle((.62, .85, .79), .18, None, 14)
    CH = K.empty("ch", (.62, .75, 2.12))
    K.prim("torus", "ch", I.GOLD(), CH, major_radius=.36, minor_radius=.022, major_segments=70)
    K.tube("ch", [(0, 0, .30), (0, 0, -.04)], .014, I.GOLD(), CH)
    for i in range(6):
        a = i * PI / 3
        K.tube("ch", [(0, 0, .16), (.2 * math.cos(a), .2 * math.sin(a), .14), (.36 * math.cos(a), .36 * math.sin(a), 0)], .010, I.GOLD(), CH)
        K.prim("uv_sphere", "ch", K.pbr("t_cb", (1, .42, .06), .4, emit=(1, .40, .05), es=1.4), CH, loc=(.36 * math.cos(a), .36 * math.sin(a), .06), scale=(.030, .030, .048), segments=20, ring_count=14)
    K.light("POINT", (0, 0, -.1), 26, (1, .70, .34), .25, None, CH)
    PN = K.empty("pn", (0, 0, 0))
    V.lathe("pn", [(0, 0), (.15, 0), (.18, .035), (.172, .035), (.145, .010), (0, .010)], A.BLACK(), PN, n=60)
    K.tube("pn", [(-.17, 0, .025), (-.28, 0, .045), (-.42, 0, .05)], .016, A.WOOD(), PN)
    PK = I.puff((0, 0, 0), .15, "lemon", None, 4)
    F = ripples(4)
    NP = K.prim("cube", "np", A.CREAM(), None, scale=(.02, .09, .13), size=2, bevel=.012)
    I.key(1.2, (0, .5, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        c = seg(u, .22, .62)
        up = c if c < .5 else .5
        bu(T, t, lt, b, -.42, .42, .35, z=.03 + .04 * abs(s), look=(.5, lerp(.1, .9, seg(u, .22, .4))), wide=.7, brow=.9, nod=-.25 * seg(u, .25, .4), tilt=.08 * s, arms=(1.35, 1.7 + .7 * math.exp(-((u - .24) / .05) ** 2)), blink=lt - 1.3)
        bpy.context.view_layer.update()
        h1, h2 = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        PN.location = h2 + Vector((.36, -.06, .02))
        PN.rotation_euler = (0, -.5 * math.exp(-((u - .24) / .04) ** 2), 0)
        zc = 2.20
        k = seg(u, .24, .42)
        z0 = PN.location.z + .06
        PK.location = PN.location + Vector((0, 0, .06)) if k <= 0 else Vector((PN.location.x, PN.location.y, lerp(z0, zc, 1 - (1 - k) ** 2)))
        PK.scale = (.15 + .05 * (k >= 1), .15 + .05 * (k >= 1), .035)
        PK.rotation_euler = (9 * k, 0, 0) if k < 1 else (0, 0, 0)
        F((PN.location.x, PN.location.y, zc + .03), seg(u, .42, .85) * 1.4, .9)
        NP.location = h1 + Vector((-.02, -.02, -.10))
        NP.rotation_euler = (0, .1 * s, 0)
        CH.rotation_euler = (.05 * math.sin(lt * 1.7), .06 * math.sin(lt * 1.3), lt * .2)
        cam((lerp(-1.0, .50, ease(u)), lerp(-2.4, -2.05, u), lerp(1.20, 1.45, u)), (.15, .5, lerp(1.10, 1.36, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


LAND = {"na": [(-165, 65), (-140, 70), (-95, 72), (-80, 63), (-60, 55), (-66, 45), (-76, 35), (-81, 26), (-90, 30), (-97, 24), (-94, 17), (-83, 10), (-92, 14), (-106, 22), (-115, 30), (-124, 42), (-132, 55), (-155, 58)],
        "sa": [(-78, 8), (-62, 10), (-50, 0), (-35, -7), (-40, -22), (-55, -34), (-66, -45), (-69, -54), (-74, -45), (-71, -20), (-81, -5)],
        "af": [(-16, 15), (-8, 34), (10, 37), (32, 31), (43, 12), (51, 11), (40, -5), (35, -23), (22, -34), (16, -28), (12, -8), (8, 4), (-8, 5)],
        "eu": [(-9, 37), (-9, 43), (-1, 47), (8, 54), (12, 56), (6, 60), (18, 69), (40, 67), (70, 72), (105, 77), (140, 72), (178, 68), (160, 60), (140, 54), (131, 43), (122, 38), (121, 28), (108, 20), (106, 10), (100, 8), (95, 17), (88, 22), (80, 14), (77, 8), (73, 19), (66, 25), (58, 25), (55, 17), (44, 13), (35, 29), (36, 36), (27, 38), (15, 40), (4, 43)],
        "au": [(114, -23), (122, -17), (131, -12), (137, -16), (142, -11), (146, -19), (153, -28), (149, -38), (138, -34), (125, -33), (115, -34)],
        "gl": [(-55, 60), (-22, 71), (-20, 82), (-60, 82), (-70, 77)], "bo": [(109, 2), (117, 7), (118, -3), (111, -3)], "su": [(95, 5), (105, -5), (103, -1), (98, 4)], "ng": [(131, -1), (145, -5), (150, -10), (138, -8)], "md": [(43, -16), (50, -15), (47, -25), (44, -23)], "jp": [(130, 32), (140, 36), (142, 43), (138, 38)], "uk": [(-5, 50), (1, 52), (-3, 58), (-6, 56)]}


def onland(lon, lat):
    """True for points inside the rough outlines."""
    lon, lat = np.asarray(lon, float), np.asarray(lat, float)
    r = lat < -70
    for P in LAND.values():
        c = np.zeros(lon.shape, bool)
        for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):
            c ^= ((y1 > lat) != (y2 > lat)) & (lon < (x2 - x1) * (lat - y1) / ((y2 - y1) or 1e-9) + x1)
        r |= c
    return r


def world(par=None, r=.5):
    """The Earth: deep green sea, warm land, soft cloud heads. Turn it with .rotation_euler.z; 0 = Africa towards -y."""
    E = K.empty("wd", (0, 0, 0), par)
    n, m = 361, 181
    lo, la = np.meshgrid(np.linspace(-180, 180, n), np.linspace(90, -90, m))
    q = onland(lo + 2.4 * np.sin(la * .7) + 1.6 * np.sin(la * 1.9), la + 2.0 * np.sin(lo * .6) + 1.2 * np.sin(lo * 1.7))
    for _ in range(1):
        k = q.astype(float)
        k[1:-1, 1:-1] = (k[1:-1, 1:-1] * 2 + k[:-2, 1:-1] + k[2:, 1:-1] + k[1:-1, :-2] + k[1:-1, 2:]) / 6
    R_ = r * (1 + .022 * k)
    a, b = np.radians(lo) - PI / 2 + 0., np.radians(la)
    v = np.column_stack([(R_ * np.cos(b) * np.cos(a)).ravel(), (R_ * np.cos(b) * np.sin(a)).ravel(), (R_ * np.sin(b)).ravel()])
    F = [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)]
    o = K.mesh("wd", v, F, mat("t_se", (.004, .070, .060), .22, coat=.8), E)
    o.data.materials.append(mat("t_la", (.40, .24, .055), .85, bump=.5, bscale=30, col2=(.12, .22, .045), cscale=5))
    kk = k.ravel()
    o.data.polygons.foreach_set("material_index", [1 if kk[f[0]] + kk[f[1]] + kk[f[2]] + kk[f[3]] > 2 else 0 for f in F])
    o.data.update()
    return E


def flashes(E, r=.5, n=2000, seed=3):
    """n storms on the globe: most in the warm belt over land. f(t, k): k = how many are switched on."""
    q = np.random.default_rng(seed)
    P = []
    while len(P) < n:
        lo, la = q.uniform(-180, 180), q.normal() * 17
        if abs(la) < 58 and (onland([lo], [la])[0] or q.random() < .13):
            P.append((lo, la))
    P = np.radians(np.array(P))
    a, b = P[:, 0] - PI / 2, P[:, 1]
    U = np.column_stack([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)])
    D_ = W.Dots(n, (1, .74, .26), 3.2, "fls")
    D_.o.parent = E
    ph, sp = q.random(n), q.uniform(.6, 1.4, n)
    od = q.random(n)

    def f(t, k=1.):
        g = (ph + t * sp) % 1
        D_.set(U * r * 1.03, r * (.0062 + .012 * np.exp(-g * 9)) * (od < k) + 1e-6)
    return f


def stand(loc, r=.5):
    """A brass table globe. Returns the turning part."""
    E = K.empty("sd", loc)
    V.lathe("sd", [(0, 0), (.24, 0), (.25, .03), (.10, .06), (.045, .12), (.035, .20), (0, .20)], I.GOLD(), E, n=60)
    zc = .24 + r
    K.tube("sd", [(1.08 * r * math.cos(a), 0, zc + 1.08 * r * math.sin(a)) for a in np.linspace(-PI / 2 - .1, PI / 2 + .1, 25)], .020, I.GOLD(), E)
    X = K.empty("ax", (0, 0, zc), E)
    X.rotation_euler = (0, .28, 0)
    return E, X, world(X, r)


def s_many(S, T):
    """And how many shops like this one are open now? Ziad as a waiter at the red table with a big brass dome; he lifts it: under it no roast, but the Earth, dark, turning."""
    roof(7)
    z = I.ziad((-.30, 1.15, 0), .10)
    TB_ = K.empty("tb", (.25, .62, 0))
    V.lathe("tb", [(0, .74), (.62, .74), (.65, .725), (.665, .56), (.68, .30)], mat("t_cl", (.60, .040, .012), .85, bump=.4, bscale=40), TB_, n=90, wave=.05, k=11)
    V.lathe("tb", [(0, .75), (.44, .752), (.49, .775), (.48, .78), (.42, .762), (0, .762)], I.GOLD(), TB_, n=70)
    E, X, G = stand((.25, .62, .77), .22)
    E.scale = (.78,) * 3
    DM = K.empty("dm", (0, 0, 0))
    V.lathe("dm", [(.42, 0), (.415, .16), (.37, .36), (.26, .56), (.12, .68), (0, .71), (0, .69), (.12, .66), (.25, .54), (.355, .35), (.40, .16), (.40, 0)], I.GOLD(), DM, n=90)
    K.prim("uv_sphere", "dm", I.RED(), DM, loc=(0, 0, .75), radius=.045, segments=28, ring_count=16)
    DM.scale = (.80,) * 3
    l = K.light("POINT", (.25, .1, 1.5), 0, (1, .78, .40), .2)
    I.key(1.2, (.1, .7, 1.2))

    def anim(t, lt, u):
        G.rotation_euler.z = lt * .5
        k = ease(seg(u, .40, .62))
        DM.location = Vector((.25, .62, .78)).lerp(Vector((.74, .70, 1.38)), k) + Vector((0, -.12 * math.sin(PI * k), 0))
        DM.rotation_euler = (.15 * k, -.60 * k, 0)
        l.data.energy = 14 * k
        s = math.sin(lt * 2.4)
        kn = DM.matrix_basis @ Vector((0, 0, .77))
        zi(T, t, z, A.grip(z, kn + Vector((0, .05, .04)), -1.2, .8), (-.40, -.24, 1.12 + .03 * s, -1.3, .2), ease(seg(u, .02, .14)), .3 * k, yaw=lerp(.05, .45, seg(u, .45, .6)), pitch=lerp(0, .16, seg(u, .45, .6)), brows=.5 + .3 * k, blink=lt - 1.3)
        cam((lerp(1.1, -.15, ease(u)), lerp(-1.9, -1.55, u), lerp(1.35, 1.45, u)), (.12, .75, lerp(1.15, 1.26, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def mini(n, seed=1):
    """n small lift cages (shared meshes). Returns their empties."""
    H0 = K.empty("mh", (0, 0, -80))
    g = I.GOLD()
    P = [K.prim("cylinder", "ml", I.CARP(), None, loc=(0, 0, 0), radius=.11, depth=.03, vertices=30), V.lathe("ml", [(.105, .235), (.12, .24), (.12, .262), (.07, .30), (.012, .325), (0, .326)], g, None, n=30), K.prim("uv_sphere", "ml", K.pbr("t_ml", (1, .42, .06), .4, emit=(1, .40, .05), es=1.8), None, loc=(0, 0, .20), radius=.026, segments=16, ring_count=10)]
    P += [K.tube("ml", [(.108 * math.cos(a), .108 * math.sin(a), 0), (.108 * math.cos(a), .108 * math.sin(a), .24)], .0055, g) for a in np.linspace(-PI / 2 + .5, 1.5 * PI - .5, 9)]
    O = []
    for i in range(n):
        E = K.empty("mi", (0, 0, 0))
        for p in P:
            c = p.copy()
            c.parent = E
            bpy.context.scene.collection.objects.link(c)
        O.append(E)
    for p in P:
        p.hide_render = True
    return O


def s_three(S, T):
    """Three? Four? Burghi peers round the globe; on his tray four small lifts go up and down like organ pipes; he counts them with his claw, begins again."""
    roof(8)
    b = I.burghi()
    E, X, G = stand((.78, .80, .62), .30)
    V.lathe("cs", [(0, 0), (.30, 0), (.26, .10), (.22, .55), (.30, .62), (0, .62)], I.cmat("lemon"), None, n=50).location = (.78, .80, 0)
    TR = V.lathe("tr", [(0, 0), (.38, 0), (.41, .025), (.40, .03), (.37, .010), (0, .010)], I.GOLD(), None, n=70)
    MI = mini(4)
    I.key(1.25, (0, .6, 1.2))

    def anim(t, lt, u):
        G.rotation_euler.z = lt * .4
        n = int(lt * 2.4) % 4
        f = (lt * 2.4) % 1
        s = math.sin(lt * 5)
        TR.location = (-.10, .02, .86)
        for i, m in enumerate(MI):
            m.location = (-.10 - .24 + .16 * i, .02, .885 + .16 * abs(math.sin(lt * 2 + i * .8)))
            m.scale = (.72 + .10 * (i == n) * math.sin(PI * f),) * 3
        bu(T, t, lt, b, -.12, .62, .10, z=.03, look=(-.5 + .33 * n, -.5 + .5 * seg(u, .7, .8)), wide=.7 + .4 * seg(u, .7, .8), brow=.2 - .5 * seg(u, .7, .8), nod=.12 - .14 * seg(u, .7, .8), tilt=.07 * s, arms=(1.15, 1.45 + .12 * math.sin(PI * f)), blink=lt - 1.0)
        cam((lerp(-.9, .35, ease(u)), lerp(-1.75, -1.45, u), lerp(1.55, 1.32, u)), (.10, .55, lerp(1.05, 1.13, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_globe(S, T):
    """About two thousand, at this moment! The globe fills the picture, big as a house; one light, ten, a hundred, two thousand; they twinkle along the warm belt over Africa, South America, the islands; Ziad small beside it, his face in the light."""
    A.air("stars", 1.0)
    I.clouds(-7, 1., 5, 46)
    X = K.empty("ax", (.55, 2.6, 1.55))
    X.rotation_euler = (0, .25, 0)
    G = world(X, 1.45)
    FL = flashes(G, 1.45, 2000)
    z = I.ziad((-1.02, .85, 0), .45)
    I.puff((-1.05, .9, -.60), (.95, .85, .62), "lemon", None, 3)
    K.light("AREA", (2.6, -1.8, 3.6), 150, (1, .80, .48), 2.2, (.4, 2.4, 1.5)).visible_glossy = False
    l = K.light("POINT", (-.35, .9, 1.7), 0, (1, .72, .30), .5)
    I.key(1.0, (-.4, .9, 1.4))

    def anim(t, lt, u):
        G.rotation_euler.z = lerp(-.5, 1.5, u) + .0
        k = seg(u, .06, .60)
        FL(lt, .0005 + k ** 2.4)
        l.data.energy = 26 * k * (1 + .2 * math.sin(lt * 21))
        s = math.sin(lt * 2.2)
        zi(T, t, z, (.48, -.22, lerp(1.15, 1.48, k) + .03 * s, -1.3, .2), (-.36, -.24, 1.10 - .02 * s, -1.1, .3), ease(seg(u, .02, .14)), .7 * seg(u, .4, .6), yaw=lerp(.50, .20, seg(u, .7, .82)), pitch=-.08, brows=.9, blink=lt - 1.7)
        cam((lerp(.6, -.25, ease(u)), lerp(-1.4, -2.7, ease(u)), lerp(1.65, 1.35, u)), (lerp(.35, .10, u), 1.6, lerp(1.6, 1.48, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_swarm(S, T):
    """Two thousand lifts! With no stop button?! Burghi turns on the spot, claws on his head; round him out of the white plain hundreds of little brass cages rise on every side like champagne bubbles."""
    roof(9, 1.3)
    b = I.burghi()
    MI = mini(70)
    q = random.Random(3)
    D_ = []
    for i in range(70):
        a = q.uniform(-.25, PI + .25) if i % 6 else q.uniform(-2.4, -.7)
        r = q.uniform(1.1, 4.2) if i % 6 else q.uniform(.95, 1.1)
        D_.append((r * math.cos(a), .5 + r * math.sin(a), q.random(), q.uniform(.35, .75), q.uniform(.9, 1.7)))
    I.key(1.25, (0, .5, 1.2))

    def anim(t, lt, u):
        for m, (x, y, p, v, sc) in zip(MI, D_):
            m.location = (x, y, ((p + lt * v * .45) % 1) * 4.6 - .7)
            m.scale = (sc,) * 3
            m.rotation_euler.z = lt * v
        s = math.sin(lt * 6)
        bu(T, t, lt, b, 0, .50, .45 * math.sin(lt * 2.6), z=.03, look=(.8 * math.sin(lt * 3.3), .5 + .3 * s), wide=1.15, brow=-.9, tilt=.10 * s, arms=(2.55 + .1 * s, 2.55 - .1 * s), blink=lt - 1.2)
        a = lerp(-.7, .5, ease(u))
        cam((2.0 * math.sin(a), .5 - 2.0 * math.cos(a), lerp(1.0, 1.55, u)), (0, .5, lerp(1.10, 1.22, u)), 22, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_hope(S, T):
    """But they stop by themselves. And that is our hope. Ziad at the edge of the white table; far away a tower with light in it sinks slowly into itself, its lights go out one by one; close by the pilot under his glowing silk drifts past and looks over."""
    A.air("stars", 1.25)
    I.clouds(-8, 1., 7, 46)
    TW = I.tower((-6.4, 34, -11.5), 1.15, "lemon", seed=8)
    LT = [K.light("POINT", (-6.4 + x, 27, zz), 0, (.60, .95, 1), 1.2) for x, zz in ((-2, -5), (2.2, -2), (0, 1.5))]
    z = I.ziad((.42, .85, 0), -.25)
    I.bank([(.5, .9, -.62, .92), (1.3, 1.1, -.60, .85), (-.35, 1.2, -.72, .8), (2.1, 1.4, -.55, .9)], "lemon", 5)
    p, ch = I.Pilot((0, 0, 0), 0, .6), I.Chute(None, .95, 1.2)
    ch.glow(.35)
    l = K.light("POINT", (0, 0, 0), 26, (1, .76, .38), .3)
    I.key(1.05, (.3, .9, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .18, .95))
        TW.scale = (1.15 * lerp(1, 1.10, k), 1.15, 1.15 * lerp(1, .42, k))
        for i, o in enumerate(LT):
            o.data.energy = 9000 * V.zap((lt + .4 * i) % 1.2, [.3]) * (u < .30 + .15 * i)
        x = lerp(-2.6, -.75, u)
        a = .12 * math.sin(lt * 1.7)
        zz = .45 + .10 * math.sin(lt * 1.2)
        p.E.location, p.E.rotation_euler = (x, 2.6, zz), (0, a, .5)
        p.pose(t, ((-.26, 0, 1.80), (.26, 0, 1.80)), .4, 5)
        p.look(.8, .0, 1, .1)
        ch.E.location, ch.E.rotation_euler = (x, 2.65, zz + .85), (0, a, 0)
        ch.set(1, lt, .6)
        l.location = (x, 2.3, zz + 1.8)
        s = math.sin(lt * 1.9)
        q = ease(seg(u, .55, .68))
        zi(T, t, z, (.34, lerp(-.18, -.42, q), lerp(1.02, 1.42, q) + .015 * s, lerp(-.8, .0, q), .7), (-.46, -.22, lerp(1.25, 1.02, q) - .02 * s, -1.2, .3), ease(seg(u, .02, .16)), yaw=lerp(-.50, .12, ease(seg(u, .45, .60))), pitch=.0, brows=.4, blink=lt - 1.5, lids=.05)
        cam((lerp(1.0, .15, ease(u)), lerp(-2.0, -1.7, u), lerp(1.55, 1.40, u)), (lerp(-.2, .10, u), 1.2, lerp(1.42, 1.38, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim
