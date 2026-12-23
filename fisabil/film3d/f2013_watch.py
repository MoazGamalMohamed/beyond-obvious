"""FILM 20, scene 13: Rankin's watch.

Lines: 0 B I see trees! And they grow so fast! | 1 Z Rankin saw nothing. But he felt the warmth | (branches, crack, crack, crack, thud) | 2 B did he land like the heroes? | 3 Z he landed in a tree, head first! | 4 B thank you, helmet! | 5 Z then he looked at his watch. He had jumped at six exactly |
6 B and when did he arrive? | 7 Z after forty minutes! | 8 B forty minutes in one lift! | 9 Z and he lived! And his wounds were small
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
SOURCES = [(1, 1, "Time 1959"), (3, 3, "Time 1959"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia"), (9, 9, "Time 1959")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_trees)), dict(t0=w(1) - .3, f=live(s_warm)), dict(t0=e(1) + .15, f=live(s_crack)), dict(t0=w(2) - .3, f=live(s_hero)), dict(t0=w(3) - .3, f=live(s_head)), dict(t0=w(4) - .3, f=live(s_helmet)),
            dict(t0=w(5) - .3, f=live(s_watch)), dict(t0=w(6) - .3, f=live(s_when)), dict(t0=w(7) - .3, f=live(s_forty)), dict(t0=w(8) - .3, f=live(s_one)), dict(t0=w(9) - .3, f=live(s_lived))]


def forest(seed=1, k=1.5, n=170, clear=2.4, near=()):
    """A pine wood in the evening after the storm: wet moss, dark trunks, a low warm band of light under the last cloud."""
    A.air("pine", k)
    gm = mat("t_mo", (.035, .080, .022), .85, bump=1., bscale=9, col2=(.10, .11, .030), cscale=1.2, coat=.25)
    h = A.ground((90, 80), 30, .20, 160 + seed, gm, 190)
    A.Wood(n, seed, box=(-20, 20, 3.4, 40), h=(4.6, 8.), z=h, avoid=lambda x, y: math.hypot(x, y - 1) < clear + 1.2)
    if near:
        A.Wood(list(near), seed + 5, h=(6., 7.5), z=h)
    K.light("AREA", (-7, 16, 5.0), 900, (1, .56, .20), 5., (0, 1, 1)).visible_glossy = False
    return h


def rainfall(seed=1, n=420, box=((-3.4, 3.4), (-1.2, 4), (0, 4)), k=(.45, .74, .56)):
    f = I.snowdots(n, box, seed, (.004, .010), k, .25, "rn")
    return lambda t, w=1.: f(t, -4.2, .15, w)


def big_tree(loc, H=7., seed=1):
    """One pine near the camera with real boughs we can break."""
    E = K.empty("bt", loc)
    K.tube("bt", [(0, 0, 0), (.03, 0, H * .5), (0, 0, H)], .15, A.BARK(), E, [1.3, .9, .15])
    q = random.Random(seed)
    B = []
    for i in range(60):
        a, zz = i * 2.4, 1.3 + (H - 1.6) * i / 60
        L_ = 1.25 * (1 - .8 * i / 60) * q.uniform(.85, 1.15)
        X = K.empty("bo", (0, 0, zz), E)
        X.rotation_euler = (0, .28, a)
        K.tube("bo", [(0, 0, 0), (L_ * .5, 0, .03), (L_, 0, -.04)], .030, A.BARK(), X, [1, .7, .2])
        v, f = [], []
        for j in range(13):
            u = .18 + .82 * j / 12
            wd = .40 * (1 - u) + .12
            for s in (-1, 1):
                n = len(v)
                v += [(u * L_, 0, .03 * math.sin(PI * u)), ((u + .10) * L_, s * wd * L_, -.09), ((u - .02) * L_, s * wd * .45 * L_, -.02), ((u + .06) * L_, 0, .01)]
                f += [(n, n + 1, n + 3), (n, n + 2, n + 1)]
        K.mesh("bo", v, f, A.LEAF(), X, smooth=False)
        B.append((X, zz, a))
    return E, B


def s_trees(S, T):
    """I see trees! And they grow so fast! Straight down: a dark carpet of green stars swells out of the mist and becomes tops of pines that reach for us; Burghi in the front of the picture falls with us, claws over his eyes, peeps."""
    A.air("pine", 3.6)
    h = A.ground((90, 80), 30, .2, 161, mat("t_mo", (.035, .080, .022), .85, bump=1., bscale=9, col2=(.10, .11, .030), cscale=1.2), 120)
    A.Wood(300, 3, box=(-15, 15, -8, 26), h=(4.6, 8.), z=h, avoid=lambda x, y: abs(x) < 1.0 and abs(y - 1.5) < 1.)
    b = I.burghi()
    RN = W.Dots(420, (.45, .74, .56), .25, "rn")
    q = np.random.default_rng(3).random((420, 4))
    KL = K.light("AREA", (0, 0, 0), 60, (1, .74, .42), 1.2, None)
    KL.visible_glossy = False

    def anim(t, lt, u):
        zc = lerp(34, 11.5, u ** 1.5)
        s = math.sin(lt * 7)
        pe = seg(u, .45, .55)
        b.location = (.0, .25, zc - 2.9)
        b.rotation_euler = (-1.15 + .08 * s, .10 * math.sin(lt * 4), .25 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.2 * s, .2), wide=1.2, brow=-.9, arms=(lerp(2.75, 1.9, pe) + .1 * s, lerp(2.75, 2.2, pe) - .1 * s), blink=lt - .8)
        KL.location = (-1.6, -.6, zc - .6)
        KL.rotation_euler = (b.location - KL.location).to_track_quat("-Z", "Y").to_euler()
        g = (q[:, 0] - lt * .9) % 1
        RN.set(np.column_stack([-2.4 + 4.8 * q[:, 1], -1. + 5 * q[:, 2], zc - 6 + 6 * g]), .004 + .010 * q[:, 3])
        cam((.35 * math.sin(lt * 1.3), -.35, zc), (0, 1.3, zc - 3.2), 22, roll=lerp(-.3, .4, u))
        return {}
    return anim


def s_warm(S, T):
    """Rankin saw nothing, but he felt the warmth. The pilot comes out of the lower edge of the cloud into soft rain; round him the first warm beads; he spreads his fingers, the ice on his gloves drips off, he smiles; the wood far below."""
    A.air("pine", 1.7)
    I.bank([(1.9 * math.cos(i * 2.4) * math.sqrt(i / 8) * 1.4, 3.2 + 1.8 * math.sin(i * 2.4), 4.6 + .25 * (i % 3), 1.5) for i in range(20)], "storm", 3)
    h = A.ground((120, 100), 40, .2, 162, mat("t_mo", (.035, .080, .022), .85, bump=1., bscale=9, col2=(.10, .11, .030), cscale=1.2), 100)
    for o in bpy.data.objects:
        if o.name.startswith("gd"):
            o.location.z = -9
    A.Wood(260, 3, box=(-26, 26, 8, 60), h=(3.6, 6.), z=lambda x, y: -9 + h(x, y))
    p, ch = I.Pilot((0, 0, 0)), I.Chute(None, 1.6, 2.1)
    z = I.ziad((-1.0, .60, 0), .35)
    I.puff((-1.0, .65, -.58), (.85, .8, .56), "storm", None, 2)
    WM = I.warm(700, ((-1.4, 2.2), (-.4, 2.2), (-1, 3)), 5)
    RN = rainfall(4, 300)
    K.light("AREA", (4, 9, 1.0), 500, (1, .56, .20), 3., (0, 1, 1.5)).visible_glossy = False
    I.key(1.15, (0, .4, 1.4))

    def anim(t, lt, u):
        RN(lt)
        WM(lt, .9, .2, seg(u, .25, .6))
        a = .12 * math.sin(lt * 1.8)
        k = ease(seg(u, .35, .55))
        zz = lerp(1.2, .02, ease(seg(u, 0, .4)))
        p.E.location, p.E.rotation_euler = (.55, .75, zz), (0, a, -.15)
        w = .03 * math.sin(lt * 6) * k
        p.pose(t, ((lerp(-.26, -.56, k), lerp(0, -.20, k), lerp(1.80, 1.30 + w, k)), (.26, 0, 1.80)), .4, 4)
        p.look(-.5 * k, -.1, lerp(1, .12, seg(u, .5, .58)), .2)
        p.M.scale = (.030 + .014 * k, .012, .008)
        ch.E.location, ch.E.rotation_euler = (.55, .8, zz + 1.42), (0, a, 0)
        ch.set(1, lt, .8)
        s = math.sin(lt * 2.0)
        zi(T, t, z, (.44, -.22, 1.20 + .03 * s, -1.4, .2), (-.34, -.22, 1.05, -.9, .4), ease(seg(u, .02, .16)), .4 * k, yaw=.45 - .40 * seg(u, .1, .2) * (1 - seg(u, .4, .5)), pitch=.0, brows=.4, blink=lt - 1.4)
        cam((lerp(-.7, .4, ease(u)), lerp(-2.3, -1.9, u), lerp(1.75, 1.45, u)), (.0, .6, lerp(1.45, 1.38, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_crack(S, T):
    """Branches: crack, crack, crack; thud. Straight at a great pine: he shoots in from above on the left, bough after bough bends and springs, needles fly, the silk tears over the top like a tent; he hangs upside down, swings, his helmet knocks at the trunk."""
    h = forest(3, 1.7, 120, 2.6)
    E, B = big_tree((.35, 1.4, h(.35, 1.4)), 7.4, 3)
    p, ch = I.Pilot((0, 0, 0)), I.Chute(None, 1.7, 1.9)
    RN = rainfall(5, 360, ((-3.4, 3.4), (-1.2, 4), (0, 6)))
    n = 460
    q = np.random.default_rng(3).random((n, 4))
    ND = W.Dots(n, (.12, .30, .06), .15, "nd")
    q_ = seg
    I.key(1.3, (0, .8, 2.4))

    def path(u):
        k = q_(u, .06, .50)
        return Vector((lerp(-2.6, -.35, k ** .8), lerp(.4, .85, k), lerp(7.2, 2.35, k ** 1.25)))

    def anim(t, lt, u):
        RN(lt)
        c = path(u)
        hit = q_(u, .50, .52)
        dc = math.exp(-max(0, u - .50) * 6)
        sw = .55 * math.sin(max(0, u - .50) * 26) * dc * hit
        fl = ease(q_(u, .12, .34))
        p.E.location = c + Vector((.10 * sw, 0, 0))
        p.E.rotation_euler = (0, PI * fl + sw, .25)
        p.E.location += Vector((1.2 * math.sin(PI * fl + sw) * -.35, 0, 1.15 * fl))
        p.pose(t, ((lerp(-.26, -.42, hit), -.1, lerp(1.8, 1.72, hit)), (lerp(.26, .42, hit), -.1, lerp(1.8, 1.72, hit))), 1.0 * (1 - .8 * hit), 12)
        p.look(0, 0, .12 if .5 < u < .56 else 1, .7)
        cz = c.z + lerp(1.4, 2.35, ease(q_(u, .30, .52)))
        ch.E.location, ch.E.rotation_euler = (lerp(c.x, .35, q_(u, .3, .5)), 1.35, cz), (.0, .35 * q_(u, .4, .55) + .3 * sw, 0)
        ch.set(lerp(1, .82, hit), lt, 1.6 - hit, flat=.45 * hit)
        for i, (X, zz, a) in enumerate(B):
            left = math.cos(a) < .15
            t1 = .06 + .44 * max(0, min(1, (7.4 - zz) / 5.0))
            g = max(0, u - t1)
            X.rotation_euler.y = .28 + (.95 if left else .15) * q_(u, t1, t1 + .02) * math.exp(-g * 7) * math.cos(g * 60) + .012 * math.sin(lt * 9 + i)
        f0 = .10 + .42 * q[:, 0]
        g = np.clip((u - f0) / .42, 0, 1)
        P0 = np.array([path(x) for x in f0])
        a = q[:, 1] * 6.283
        ND.set(np.column_stack([P0[:, 0] + (.3 + .9 * q[:, 2]) * np.sqrt(g) * np.cos(a), P0[:, 1] - .2 + .5 * np.sqrt(g) * np.sin(a), P0[:, 2] + 1.0 + .6 * g - 3.6 * g * g + .05 * np.sin(g * 20 + a)]), .017 * (.4 + q[:, 3]) * ((g > 0) & (g < 1)) + 1e-5)
        sh = .05 * math.sin(lt * 60) * dc * hit
        cam((lerp(-.9, .2, ease(u)), lerp(-4.4, -3.2, ease(u)), lerp(3.6, 2.2, ease(u)) + sh), (lerp(-.5, 0, u), 1.0, lerp(4.6, 3.05, ease(seg(u, 0, .55))) + sh), 21, roll=lerp(.12, -.06, u))
        return {}
    return anim


def upside(p, ch, c, t, lt, sw=.06, k=.15):
    """The pilot hangs head down on his lines; c = where his feet are held."""
    a = PI + sw * math.sin(lt * 1.7)
    p.E.location, p.E.rotation_euler = c, (0, a, .0)
    p.pose(t, ((-.34, -.10, 1.90 + .03 * math.sin(lt * 1.7)), (.34, -.10, 1.90 - .03 * math.sin(lt * 1.7))), k, 2)
    ch.E.location, ch.E.rotation_euler = (c[0] + .3, c[1] + .5, c[2] - .1), (0, .4, 0)
    ch.set(.85, lt, .25, flat=.45)


def s_hero(S, T):
    """Did he land like the heroes? Burghi in the wet moss shows how: he strikes a pose, one claw on the ground, one up, his chest out, as on a film poster; a fir cone drops on his hat."""
    h = forest(4, 1.7, 150, 2.6, [(-2.6, 3.2), (2.5, 3.4)])
    b = I.burghi()
    RN = rainfall(6, 300)
    CO = K.empty("co", (0, 0, 0))
    for i in range(7):
        r = .050 * math.sin(PI * (i + 1.2) / 8.6)
        K.prim("cone", "co", mat("t_co", (.20, .095, .035), .8), CO, loc=(0, 0, .024 * i), radius1=r * 1.15, radius2=r * .7, depth=.030, vertices=11)
    I.key(1.35, (0, .6, 1.1))

    def anim(t, lt, u):
        RN(lt)
        k = ease(seg(u, .10, .30))
        hit = seg(u, .70, .72)
        d = math.exp(-max(0, u - .72) * 9) * hit
        s = math.sin(lt * 4)
        z0 = h(0, .6)
        bu(T, t, lt, b, 0, .60, lerp(.0, -.45, k), z=z0 + .03 + .35 * math.sin(PI * seg(u, .10, .30)), look=(lerp(0, .5, k), lerp(.2, .5, k) + .4 * hit), wide=.5 + .6 * hit, brow=lerp(.4, -.8, k) + 1.4 * hit, nod=.12 * k + .16 * d, tilt=.12 * k, arms=(lerp(1.2, .45, k), lerp(1.2, 2.95, k)), blink=lt - 1.0)
        f = seg(u, .56, .71)
        bpy.context.view_layer.update()
        p = bpy.data.objects["phat"].matrix_world @ Vector((0, 0, .20))
        j = seg(u, .71, .95)
        CO.location = (p.x, p.y, lerp(3.6, p.z, f * f)) if u < .71 else (p.x + .7 * j, p.y - .3 * j, p.z + .6 * j - 2.4 * j * j)
        CO.rotation_euler = (3 * f + 8 * j, 4 * j, 0)
        cam((lerp(1.2, -.35, ease(u)), lerp(-1.9, -1.55, u), lerp(.65, .85, u)), (0, .6, lerp(1.12, 1.20, u) + z0), 22, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_head(S, T):
    """He landed in a tree, head first! Ziad bends sideways until his face is as crooked as the pilot's, who hangs head down from the lines between two pines and waves; the silk is a tent above."""
    h = forest(5, 1.7, 150, 2.4, [(-1.9, 2.4), (1.7, 2.6)])
    z = I.ziad((-.62, .85, h(-.62, .85)), .30)
    p, ch = I.Pilot((0, 0, 0)), I.Chute(None, 1.35, 1.5)
    RN = rainfall(7, 300)
    I.key(1.35, (0, .8, 1.4))

    def anim(t, lt, u):
        RN(lt)
        upside(p, ch, (.52, .95, 2.75), t, lt, .09, .25)
        w = seg(u, .55, .62)
        p.arm(1, (.40, -.24, 1.62 + .10 * math.sin(lt * 9) * w))
        p.look(.5, 0, .1 if .4 < u < .43 else 1, .15)
        s = math.sin(lt * 2.0)
        k = ease(seg(u, .10, .30)) * (1 - ease(seg(u, .72, .84)))
        zi(T, t, z, (.44, -.22, 1.24 + .03 * s, -1.3, .2), (-.36, -.24, 1.06 - .02 * s, -1., .3), ease(seg(u, .02, .14)), yaw=.42 - .4 * seg(u, .72, .84), pitch=.0, brows=.7, tilt=.45 * k, blink=lt - 1.3, lean=.0)
        cam((lerp(.8, -.35, ease(u)), lerp(-1.9, -1.55, u), lerp(1.10, 1.42, u)), (.02, .85, lerp(1.28, 1.36, u)), 22, roll=lerp(-.04, .10, u))
        return {}
    return anim


def s_helmet(S, T):
    """Thank you, helmet! Burghi hugs the helmet, kisses it, knocks on it: tock; there is a fir cone stuck in it, a dent, a small bird that looks out from under the visor."""
    h = forest(6, 1.8, 150, 2.4, [(-2.4, 3.2), (2.2, 3.0)])
    b = I.burghi()
    HM = K.empty("hm", (0, 0, 0))
    I.helm(HM)
    BD = K.empty("bd", (0, -.02, .10), HM)
    fb = mat("t_bi", (.62, .27, .05), .9, bump=.6, bscale=40)
    K.prim("uv_sphere", "bd", fb, BD, scale=(.085, .080, .085), segments=30, ring_count=20)
    K.prim("uv_sphere", "bd", A.CREAM(), BD, loc=(0, -.040, -.035), scale=(.058, .050, .050), segments=24, ring_count=16)
    K.prim("cone", "bd", I.GOLD(), BD, loc=(0, -.095, .005), rot=(PI / 2, 0, 0), radius1=.016, depth=.045, vertices=14)
    EY = Q.eyes(BD, .020, .034, -.066, .030)
    RN = rainfall(8, 260)
    I.key(1.4, (0, .5, 1.2))

    def anim(t, lt, u):
        RN(lt)
        s = math.sin(lt * 5)
        z0 = h(0, .6)
        hg = ease(seg(u, .10, .28)) * (1 - ease(seg(u, .55, .68)))
        bu(T, t, lt, b, 0, .60, .10 * s, z=z0 + .03, look=(.0, -.5), wide=.6 + .5 * seg(u, .62, .7), brow=.7, nod=.18 * hg, tilt=.16 * hg * s, arms=(1.5 + .25 * hg, 1.5 + .25 * hg), blink=lt - lerp(1., 1., u))
        HM.location = (0, lerp(.06, .16, hg), z0 + lerp(.86, .92, hg))
        HM.rotation_euler = (.0, .10 * s * hg, .15 * math.sin(lt * 1.7))
        k = ease(seg(u, .58, .72))
        BD.location = (0, lerp(.05, -.17, k), .10 + .02 * abs(math.sin(lt * 8)) * k)
        BD.rotation_euler = (0, 0, .4 * math.sin(lt * 4) * k)
        for e_, p in EY:
            e_.scale.z = .1 if .82 < u < .86 else 1
        cam((lerp(-.8, .3, ease(u)), lerp(-1.6, -1.2, u), lerp(1.35, 1.20, u) + z0), (0, .4, lerp(1.10, 1.06, u) + z0), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_watch(S, T):
    """Then he looked at his watch. He had jumped at six exactly. The pilot sits against the tree in the moss, pushes up his wet sleeve; the watch glows green in the dusk; Ziad kneels beside him, the hands stand at six in his telling: over the wrist a big pale dial of light with the hands at six."""
    h = forest(7, 1.55, 150, 2.4, [(1.05, 1.75), (-2.6, 3.0)])
    p = I.Pilot((.55, 1.0, h(.55, 1.0) - .36), -.25)
    z = I.ziad((-.58, .95, h(-.58, .95)), .35)
    WE, WF = dial()
    RN = rainfall(9, 220)
    l = K.light("POINT", (0, 0, 0), 5, (.40, 1, .62), .08)
    I.key(1.2, (0, .8, 1.3))

    def anim(t, lt, u):
        RN(lt)
        s = math.sin(lt * 2.0)
        p.sit(.30)
        k = ease(seg(u, .10, .28))
        p.arm(-1, (-.34, lerp(-.2, -.40, k), lerp(.95, 1.18, k)))
        p.arm(1, (lerp(.34, .02, k), -.36, lerp(.95, 1.14, k)))
        p.look(-.5 * k, -.6 * k, .1 if .5 < u < .53 else 1, .15)
        p.H.rotation_euler = (.18 * k, 0, .20 * k)
        g = ease(seg(u, .30, .46))
        c = p.E.matrix_basis @ Vector((-.34, -.44, 1.24))
        WE.location = c.lerp(Vector((-.03, .50, 1.55)), g)
        WE.scale = (.12 + .88 * g,) * 3
        WF(6 * 60)
        l.location, l.data.energy = WE.location + Vector((0, -.12, 0)), 4 + 5 * g
        zi(T, t, z, (.42, -.30, lerp(1.10, 1.30, g) + .02 * s, -1.2, .3), (-.34, -.22, 1.02, -.9, .4), ease(seg(u, .02, .16)), yaw=.42 - .25 * seg(u, .6, .72), pitch=.12 * (1 - g), brows=.4, blink=lt - 1.5)
        cam((lerp(-.7, .35, ease(u)), lerp(-2.0, -1.45, ease(u)), lerp(1.45, 1.40, u)), (.02, .8, lerp(1.15, 1.30, u)), 23, roll=lerp(-.04, .05, u))
        return {}
    return anim


def dial(r=.30, par=None):
    """A dial of green light: ring, twelve marks, two hands. f(minutes since midnight)."""
    E = K.empty("dl", (0, 0, 0), par)
    m = K.pbr("t_dl", (.30, .95, .55), .4, emit=(.10, .85, .36), es=1.0)
    m2 = K.pbr("t_dh", (1, .40, .05), .4, emit=(1, .30, .02), es=1.1)
    bk = K.pbr("t_db", (.010, .045, .032), .3, coat=.6, alpha=.88)
    K.prim("cylinder", "dl", bk, E, loc=(0, .02, 0), rot=(PI / 2, 0, 0), radius=r, depth=.012, vertices=90)
    K.prim("torus", "dl", m, E, rot=(PI / 2, 0, 0), major_radius=r, minor_radius=r * .035, major_segments=100)
    for i in range(12):
        a = i * PI / 6
        k = .70 if i % 3 == 0 else .78
        K.tube("dl", [(r * k * math.cos(a), 0, r * k * math.sin(a)), (r * .88 * math.cos(a), 0, r * .88 * math.sin(a))], r * (.030 if i % 3 == 0 else .016), m, E)
    HH, MH = K.empty("hh", (0, -.012, 0), E), K.empty("hh", (0, -.022, 0), E)
    K.tube("dl", [(0, 0, -r * .10), (0, 0, r * .46)], r * .040, m2, HH, [1.2, .7])
    K.tube("dl", [(0, 0, -r * .12), (0, 0, r * .72)], r * .028, m2, MH, [1.2, .5])
    K.prim("uv_sphere", "dl", m2, E, loc=(0, -.022, 0), radius=r * .055, segments=20, ring_count=12)

    def f(mn):
        HH.rotation_euler.y = mn / 720 * 2 * PI
        MH.rotation_euler.y = mn / 60 * 2 * PI
    return E, f


def s_when(S, T):
    """And when did he arrive? Burghi hops from one side of the watch to the other; he is as small as a sparrow and sits astride the wrist of the pilot, whose arm lies in the picture like a tree trunk; he taps on the glass."""
    A.air("pine", 1.7)
    I.bank([(-3, 5, 1, 1.6), (3.2, 5.4, 1, 1.7)], "dark", 3)
    A.Wood(120, 9, box=(-16, 16, 6, 30), h=(6, 9.), z=lambda x, y: -1.8)
    sl = mat("t_slv", (.105, .115, .045), .92, bump=.7, bscale=26, col2=(.075, .080, .030), cscale=4)
    sk = mat("t_skw", (.62, .34, .18), .55, sss=.12)
    K.tube("ar", [(-3.6, 1.0, .10), (-2., .9, .22), (-1.05, .85, .30)], .52, sl, None, [1.3, 1.12, 1.05])
    K.tube("ar", [(-1.10, .85, .30), (0, .82, .32), (1.3, .80, .30)], .40, sk, None, [1., .98, 1.02])
    K.prim("uv_sphere", "ar", sk, None, loc=(1.95, .80, .26), scale=(.85, .60, .42), segments=50, ring_count=30)
    for s in (-1, 1):
        K.tube("ar", [(.02 + .30 * s, .40, .22), (.02 + .30 * s, .62, .66), (.02 + .30 * s, .95, .73), (.02 + .30 * s, 1.2, .35)], .055, A.LEATH(), None)
    E = K.empty("wc", (.02, .52, .70))
    E.rotation_euler = (-.75, 0, 0)
    K.prim("cylinder", "wc", A.STEEL(), E, loc=(0, .06, 0), rot=(PI / 2, 0, 0), radius=.44, depth=.12, vertices=90, bevel=.02)
    WE, WF = dial(.38, E)
    WE.location = (0, -.03, 0)
    b = I.burghi()
    b.scale = (.62,) * 3
    RN = rainfall(9, 260)
    I.key(1.4, (0, .6, .9))

    def anim(t, lt, u):
        RN(lt)
        WF(360 + 14 * seg(u, .1, .9))
        k = ease(seg(u, .30, .55))
        x = lerp(-.78, .84, k)
        zz = .78 + .34 * math.sin(PI * seg(u, .30, .55))
        s = math.sin(lt * 5)
        b.location = (x, .86, zz - .02)
        b.rotation_euler = (0, 0, lerp(.75, -.75, k))
        C.act(t, T.amp(t, "B"), look=(lerp(.7, -.7, k), -.6), wide=.8, brow=.5, tilt=.08 * s, nod=.10, arms=(1.3 + .2 * s, 1.5 - .2 * s), blink=lt - .8)
        cam((lerp(-.9, .5, ease(u)), lerp(-2.1, -1.8, u), lerp(1.75, 1.55, u)), (.02, .7, lerp(.98, 1.02, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_forty(S, T):
    """After forty minutes! The great dial of light over Ziad's hands: the long hand runs from the top, a slice of amber grows behind it; at forty it stops with a click; thunder far off."""
    h = forest(8, 1.5, 170, 2.4)
    z = I.ziad((0, 1.15, h(0, 1.15)), .0)
    WE, WF = dial(.36)
    m = K.pbr("t_am", (1, .34, .03), .5, emit=(1, .28, .02), es=.45, alpha=.80)
    SEC = K.mesh("ws", [(0, .0, 0)] * 62, [(0, i + 1, i + 2) for i in range(60)], m, WE, smooth=False)
    l = K.light("POINT", (0, .4, 1.4), 9, (.7, 1, .5), .2)
    fl = K.light("AREA", (-5, 12, 9), 0, (.55, .95, 1), 6., (0, 1, 1))
    RN = rainfall(3, 220)
    I.key(1.2, (0, 1., 1.3))

    def anim(t, lt, u):
        RN(lt)
        k = ease(seg(u, .12, .62))
        mn = 40 * k
        WF(360 + mn)
        r = .36 * .68
        A.put(SEC, [(0, .004, 0)] + [(r * math.sin(mn / 60 * 2 * PI * i / 60), .004, r * math.cos(mn / 60 * 2 * PI * i / 60)) for i in range(61)])
        cl = seg(u, .62, .64) * math.exp(-max(0, u - .64) * 8)
        s = math.sin(lt * 2.0)
        WE.location = (.0, .48, .92 + .01 * s)
        WE.scale = (1 + .06 * cl,) * 3
        WE.rotation_euler = (-.12, 0, .10 * math.sin(lt * .9))
        fl.data.energy = 5000 * V.zap(lt, [2.1])
        zi(T, t, z, (.44, -.52, .92 + .02 * s, -1.4, .2), (-.44, -.52, .92 - .02 * s, -1.4, .2), ease(seg(u, .0, .12)), yaw=.0, pitch=lerp(.16, .02, seg(u, .62, .70)), brows=lerp(.3, .9, seg(u, .60, .66)), blink=lt - 1.4)
        cam((lerp(1.0, -.25, ease(u)), lerp(-1.7, -1.35, u), lerp(1.35, 1.30, u)), (0, .75, lerp(1.18, 1.22, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_one(S, T):
    """Forty minutes, in one lift! Burghi sits on the roof of his cage, which stands crooked in the moss between ferns, steam rising from it; he shakes water out of his hat: a litre, two, a small fish of silver paper."""
    h = forest(9, 1.7, 160, 3.0)
    L_ = I.Lift(loc=(.75, 2.1, h(.75, 2.1) - .10), lamp=16)
    L_.E.rotation_euler = (.05, -.17, .2)
    L_.dial(.03)
    b = I.burghi(hat=False)
    HT = I.pillbox(None, 1.)
    for i in range(16):                                                                  # ferns
        a, r = i * 2.4, 1.0 + .13 * i
        x, y = .3 + r * math.cos(a), 1.7 + .7 * r * math.sin(a)
        if y < .9 and abs(x) < .9:
            continue
        for j in range(7):
            b_ = j * .9 + i
            K.tube("fe", [(x, y, h(x, y)), (x + .14 * math.cos(b_), y + .14 * math.sin(b_), h(x, y) + .26), (x + .32 * math.cos(b_), y + .32 * math.sin(b_), h(x, y) + .20)], .020, A.LEAF(), None, [.5, 1.2, .2])
    WT = W.Dots(300, (.30, .80, .60), .3, "wt")
    q = np.random.default_rng(3).random((300, 4))
    ST = W.Dots(420, (.45, .56, .42), .10, "stm")
    qs = np.random.default_rng(4).random((420, 4))
    FI = K.empty("fi", (0, 0, 0))
    K.prim("uv_sphere", "fi", A.STEEL(), FI, scale=(.085, .022, .042), segments=26, ring_count=16)
    K.mesh("fi", [(-.07, 0, 0), (-.15, 0, .05), (-.15, 0, -.05)], [(0, 1, 2)], A.STEEL(), FI, smooth=False)
    I.key(1.35, (0, .6, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        z0 = h(-.35, .5)
        k = ease(seg(u, .20, .34))
        bu(T, t, lt, b, -.35, .50, .30, z=z0 + .03, look=(.4 * (1 - k), -.4 * k), wide=.8, brow=lerp(-.6, .6, seg(u, .6, .7)), tilt=.08 * s, arms=(1.1, lerp(1.4, 1.9, k) + .12 * s * k), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.12, -.10, .02))
        HT.location, HT.rotation_euler = p, (0, PI * k + .25 * s * k, 0)
        g = (q[:, 0] + lt * 1.3) % 1
        on = seg(u, .28, .36) * (1 - seg(u, .80, .9))
        WT.set(np.column_stack([p.x + (q[:, 1] - .5) * (.18 + .12 * g), p.y + (q[:, 2] - .5) * (.18 + .12 * g), p.z - .02 - 1.0 * g * g]), .014 * (.4 + q[:, 3]) * (q[:, 3] < on) + 1e-5)
        f = seg(u, .55, .72)
        FI.location = (p.x + .22 * f, p.y - .12 * f, p.z + .45 * f - 1.35 * f * f)
        FI.rotation_euler = (0, 2 + 6 * f, .3)
        FI.scale = (1 if 0 < f else 1e-4,) * 3
        gs = (qs[:, 0] + lt * .25) % 1
        ST.set(np.column_stack([.75 + (qs[:, 1] - .5) * 2.2, 2.0 + (qs[:, 2] - .5) * 1.6, .2 + 3.4 * gs]), .030 * gs * (1 - gs) * (.4 + qs[:, 3]))
        cam((lerp(-1.1, .35, ease(u)), lerp(-2.2, -1.75, u), lerp(1.0, 1.25, u)), (.05, .7, lerp(1.08, 1.15, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_lived(S, T):
    """And he lived! And his wounds were small. The cloud opens over the wood; warm light falls between the trunks; the pilot gets up, stretches, stamps the water from his boots; Ziad gives him his helmet; they look up at the tower that moves off, lit from the side."""
    A.air("edge", 1.25)
    gm = mat("t_mo", (.035, .080, .022), .85, bump=1., bscale=9, col2=(.10, .11, .030), cscale=1.2, coat=.25)
    h = A.ground((120, 90), 34, .20, 170, gm, 190)
    A.Wood(110, 5, box=(-24, 24, 7, 40), h=(3.6, 6.4), z=h, avoid=lambda x, y: abs(x - .30 * y) < 2.4)
    I.tower((13, 62, 3.0), 1.25, "lemon", seed=5)
    p = I.Pilot((.55, 1.05, h(.55, 1.05)), -.35, helmet=False)
    K.prim("uv_sphere", "hr", mat("t_hr", (.10, .050, .020), .9, bump=1., bscale=40), p.H, loc=(0, .035, .20), scale=(.155, .145, .13), segments=40, ring_count=24)
    HM = K.empty("hm", (0, 0, 0))
    I.helm(HM)
    HM.scale = (.9,) * 3
    z = I.ziad((-.52, .95, h(-.52, .95)), .35)
    n = 260
    q = np.random.default_rng(3).random((n, 4))
    DR = W.Dots(n, (1, .66, .26), .9, "sp")
    I.key(1.2, (0, .9, 1.3))

    def anim(t, lt, u):
        g = (q[:, 0] - lt * .10) % 1
        DR.set(np.column_stack([-3.4 + 6.8 * q[:, 1], .2 + 4 * q[:, 2], .1 + 3.4 * g]), .003 + .006 * q[:, 3])
        s = math.sin(lt * 2.0)
        up = ease(seg(u, .08, .30))
        p.z0 = h(.55, 1.05)
        p.walk(lt * 8 * (u < .30), .25 * (u < .30))
        st = math.sin(PI * seg(u, .10, .45))
        gv = ease(seg(u, .50, .64))
        c = Vector((lerp(-.22, .24, gv), .52, 1.06))
        HM.location = c + Vector((0, 0, h(0, .5)))
        HM.rotation_euler = (.1, 0, .3 * s)
        M4 = p.E.matrix_basis.inverted()
        ha = M4 @ (HM.location + Vector((.10, .02, .04)))
        a0 = Vector((-.50, -.10, 1.55 + .25 * st))
        p.arm(-1, a0.lerp(Vector((ha.x, ha.y, ha.z)), seg(u, .46, .56)))
        p.arm(1, (.48, -.08, lerp(1.0, 1.85, st)))
        p.look(lerp(-.6, .4, seg(u, .72, .82)), lerp(0, .5, seg(u, .72, .82)), .12 if st > .8 else 1, .2)
        p.M.scale = (.046, .012, .009)
        zi(T, t, z, A.grip(z, HM.location + Vector((-.12, .06, .02)), -1., .9), (-.34, -.22, 1.05 + .02 * s, -1., .3), ease(seg(u, .02, .14)), .5 * gv, yaw=lerp(.42, .15, seg(u, .76, .86)), pitch=lerp(.0, -.10, seg(u, .76, .86)), brows=.7, blink=lt - 1.5)
        cam((lerp(-.9, .30, ease(u)), lerp(-2.0, -2.3, u), lerp(1.45, 1.15, u)), (.05, 1.0, lerp(1.22, 1.42, u)), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim
