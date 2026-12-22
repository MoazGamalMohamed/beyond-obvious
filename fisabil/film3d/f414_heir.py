"""FILM 4, scene 14: the victim has a grandchild. She says cluck.

Lines: 0 B wait! who is this | 1 Z a chicken | 2 B a chicken! and she has a head! | 3 Z Burghi... look at her feet | 4 B toes... and claws... exactly like the judge! | 5 Z because she is family. birds are dinosaurs! |
6 B the chicken is a dinosaur?! | 7 Z and she is closer to T. rex than the crocodile is! | 8 B so they did not all die! | 9 Z the small one, that flies, and eats anything... is the one that lived | 10 B Ziad! today you ate dinosaur eggs! |
11 Z lower your voice! | (the judge coos, the hen answers the same tune) 12 B he coos. and she answers
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from f402_crowd import place
    from f406_line import cliff
    from f409_hit import vapour
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_joy",)
SOURCES = [(5, 5, "Natural History Museum"), (7, 7, "Harvard Gazette (2008)"), (9, 9, "Natural History Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_fern)), dict(t0=w(1) - .3, f=live(s_deadpan)), dict(t0=w(2) - .3, f=live(s_joy)), dict(t0=w(3) - .3, f=live(s_look)), dict(t0=w(4) - .3, f=live(s_feet)),
            dict(t0=w(5) - .3, f=live(s_photo)), dict(t0=w(6) - .3, f=live(s_shadow)), dict(t0=w(7) - .3, f=live(s_croc)), dict(t0=w(8) - .3, f=live(s_notall)), dict(t0=w(9) - .3, f=live(s_small)),
            dict(t0=w(10) - .3, f=live(s_eggs)), dict(t0=w(11) - .3, f=live(s_glare)), dict(t0=T.we(11) + .15, f=live(s_duet)), dict(t0=w(12) - .3, f=live(s_answer))]


def dawn(seed, n=30, r0=6., k=0.):
    """The night turns; k 0 = first blue, 1 = pink and gold."""
    m = lambda a, b: tuple(lerp(p, q, k) for p, q in zip(a, b))
    h, P = Q.jungle(seed, n=n, r0=r0, top=m((.008, .03, .12), (.10, .26, .55)), mid=m((.05, .16, .34), (.85, .40, .46)), low=m((.62, .42, .46), (1., .78, .40)), sun=(-.35, 1, .10) if k > .3 else None, k=lerp(.9, 1., k))
    return h, P


def soft(k=1., tgt=(0, 0, 1.2)):
    return [K.light("AREA", (-4, 4, 4), 520 * k, (1, .56, .36), 2.5, tgt), K.light("AREA", (3.4, -4, 3.4), 330 * k, (1, .84, .68), 2.2, tgt), K.light("AREA", (-3.5, -3, 2.4), 170 * k, (.50, .68, 1), 2.2, tgt)]


def henpose(H, t, walk=0., nod=0., look=(0, 0), tall=0., tilt=0., blink=9.):
    """walk = phase of the steps; nod 0..1 pecks the ground; tall 0..1 stretches."""
    B, R = H["body"], H["root"]
    B.rotation_euler = (1.05 * nod - .25 * tall + .05 * math.sin(walk * 2), .06 * math.sin(walk) + tilt, 0)
    B.location = (0, -.03 * nod, .012 * abs(math.sin(walk)) + .02 * tall - .03 * nod)
    B.scale = (1 - .03 * tall, 1, 1 + .08 * tall)
    for L, s in zip(H["legs"], (-1, 1)):
        L.rotation_euler.x = .55 * math.sin(walk + (PI if s > 0 else 0)) * (walk != 0)
        L.location.z = .16 + .03 * max(0, math.cos(walk + (PI if s > 0 else 0))) * (walk != 0)
    for e, p in H["eyes"]:
        e.scale.z = .12 if 0 <= blink < .12 else 1
        p.location.x, p.location.z = .010 * look[0], .010 * look[1]


def s_fern(S, T):
    """Something moves in the ferns. Every hero hides behind another hero."""
    h, P = dawn(141, 30)
    b = Q.burghi(True)
    z = Q.ziad((1.0, .55, 0), -.45)
    H = Q.hen((-.95, .7, 0), .3, 1.15)
    F = Q.plants([(-1.05, .35, 0, .62, "f"), (-1.55, .7, 0, .55, "f"), (-.62, .55, 0, .45, "f")], 5)
    soft(1., (-.2, .2, .9))
    k1 = T.w(0) + .3

    def anim(t, lt, u):
        Q.sway(P, t)
        Q.sway(F, t * 5, 5 * (1 - seg(lt, k1, k1 + .3)) + 1)
        k = ease(seg(lt, k1 - .2, k1 + .45))
        H["root"].location = (lerp(-1.0, -.72, k), lerp(.75, -.25, k), 0)
        henpose(H, t, walk=14 * k if k < 1 else 0, look=(.8, .2), tall=.6 * seg(lt, k1 + .4, k1 + .6), tilt=.12 * math.sin(lt * 3), blink=lt - k1 - .8)
        place(b, .28, -.05, 0, -.62)
        C.act(t, T.amp(t, "B"), look=(-.6, -.5), wide=.6, brow=1, nod=.12, yaw=-.1, arms=(1.3, .4), blink=lt - .5)
        hands(z, HANG)
        K.face(z, brows=.4, lids=.05, jaw=0, yaw=-.35, pitch=.18, blink=lt - .8)
        cam((lerp(1.3, .1, ease(u)), lerp(-3.0, -2.8, u), lerp(.65, 1.0, u)), (lerp(-.4, -.05, u), .1, lerp(.72, .92, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_deadpan(S, T):
    """The expert has identified the specimen."""
    h, P = dawn(142, 24)
    z = Q.ziad((0, 0, 0), .10)
    H = Q.hen((.42, -.55, 0), -.9, 1.15)
    soft(.95, (0, 0, 1.1))

    def anim(t, lt, u):
        Q.sway(P, t)
        henpose(H, t, walk=lt * 7, tilt=.05)
        H["root"].location = (lerp(.62, .30, u), -.55, 0)
        hands(z, HANG)
        K.face(z, brows=-.05, lids=-.35, jaw=T.amp(t, "Z"), yaw=.10, pitch=.18, blink=lt - .7)
        cam((lerp(-.8, .1, ease(u)), lerp(-3.0, -2.7, u), lerp(.45, .85, u)), (.12, 0, .98), 30, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_joy(S, T):
    """After what happened with the last one, this is wonderful news."""
    h, P = dawn(143, 30)
    b = Q.burghi(True)
    H = Q.hen((0, 0, 0), 0, .95)
    soft(1.05, (0, 0, 1.2))
    r = random.Random(3)
    fe = K.pbr("fea", (.97, .93, .86), .8, sss=.3)
    v, f = Q.leaf("ff", L=.13, W=.035, n=8, bend=.5, fold=.1)
    FE = [(K.mesh("fe", v, f, fe), r.uniform(-.9, .9), r.uniform(-.6, .6), r.uniform(0, 1), r.uniform(-3, 3)) for _ in range(26)]

    def anim(t, lt, u):
        Q.sway(P, t)
        a = lt * 4.2
        q = abs(math.sin(lt * 7))
        place(b, 0, 0, .10 * q, .5 * math.sin(a * .7))
        C.act(t, 1.1 * T.amp(t, "B"), look=(0, .8), wide=.5, brow=1, nod=-.12, tilt=.08 * math.sin(lt * 7), arms=(2.5, 2.5), blink=lt - .9)
        H["root"].location = (.02 * math.sin(lt * 9), -.22, 1.66 + .10 * q)
        H["root"].rotation_euler = (0, .10 * math.sin(lt * 9), .5 * math.sin(a * .7))
        henpose(H, t, walk=lt * 20, tall=.5, look=(0, -.6))
        for o, x, y, p, s in FE:
            k = (lt * .35 + p) % 1
            o.location = (x + .2 * math.sin(lt * 2 + s), y, 2.4 - 2.2 * k)
            o.rotation_euler = (lt * s, lt + s, s)
        cam((lerp(-1.3, .4, ease(u)), lerp(-3.0, -3.3, u), lerp(.8, 1.4, u)), (0, 0, 1.38), 28, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_look(S, T):
    """Ziad does not laugh. He kneels down with his eyes."""
    h, P = dawn(144, 24, k=.15)
    z = Q.ziad((0, 0, 0), .15)
    soft(.95, (0, 0, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .7, 1.1))
        hands(z, HANG, ((.28, -.40, 1.02, .1, .5), HANG[1]), k)
        K.face(z, brows=lerp(.1, .35, k), lids=-.10, jaw=T.amp(t, "Z"), yaw=lerp(-.20, .16, k), pitch=lerp(.02, .24, k), blink=lt - .5)
        cam((lerp(-.6, .15, ease(u)), lerp(-1.75, -1.55, u), lerp(1.50, 1.42, u)), (.05, 0, lerp(1.52, 1.45, u)), 30, roll=lerp(.05, -.03, u))
        return {}
    return anim


def foot(par, loc, s, m, cl, lift=0.):
    """A big three-toed foot, standing."""
    E = K.empty("fot", loc, par)
    E.scale = (s,) * 3
    K.tube("f0", [(0, .06, 1.3), (0, .22, .75), (0, .04, .25), (0, 0, .13)], .17, m, E, taper=(1.6, 1.0, .85, 1.))
    for a, L in ((-.52, .56), (0, .68), (.52, .56), (PI + .3, .24)):
        c, q = math.sin(a), -math.cos(a)
        K.tube("f1", [(0, 0, .16), (.4 * L * c, .4 * L * q, .17), (.75 * L * c, .75 * L * q, .11), (L * c, L * q, .08)], .115, m, E, taper=(1.1, 1., .95, .75))
        K.tube("f2", [(L * c, L * q, .10), ((L + .12) * c, (L + .12) * q, .10), ((L + .24) * c, (L + .24) * q, .015)], .062, cl, E, taper=(1.1, .8, .08))
    return E


def s_feet(S, T):
    """Three toes, three claws. And beside them: three toes, three claws."""
    Q.dusk(top=(.02, .06, .16), mid=(.10, .18, .34), low=(.62, .46, .46), sun=None)
    g, h = Q.ground(145)
    H = Q.hen((-.42, -.35, 0), .12, 1.5)
    sk = K.pbr("fts", (.02, .30, .26), .4, coat=.35, bump=.7, bscale=11, kind="voronoi", col2=(.01, .16, .20), cscale=3, sss=.1)
    cl = K.pbr("ftc", (.92, .84, .62), .2, coat=.8)
    A = foot(None, (.78, .30, 0), 1.25, sk, cl)
    A.rotation_euler.z = -.12
    foot(None, (2.5, 1.7, 0), 1.25, sk, cl)
    P = Q.plants([(-2.6, 2.4, 0, .9, "f"), (3.8, 3.4, 0, 1.1, "t"), (-1.2, 3.8, 0, 1.0, "t"), (.6, 3.2, 0, .7, "f")], 4)
    K.light("AREA", (-2.2, -2.6, 2.2), 130, (1, .82, .62), 1., (0, 0, .2))
    K.light("AREA", (3, -1.6, 1.8), 90, (.55, .72, 1), 1.2, (.4, 0, .3))
    K.light("AREA", (-1, 3.4, 2.4), 170, (1, .52, .38), 1.4, (0, 0, .4))
    k1 = T.w(4, 1) - T.w(4) + .3
    k2 = T.w(4, 2) - T.w(4) + .3

    def anim(t, lt, u):
        Q.sway(P, t)
        tap = max(0, math.sin(lt * 6)) * (lt < k2)
        henpose(H, t, tall=.2, look=(.6, .2))
        H["legs"][1].rotation_euler.x = -.25 * tap
        H["legs"][1].location.z = .16 + .02 * tap
        x = lerp(-.42, .30, ease(seg(lt, k2 - .15, k2 + .75)))
        w = ease(seg(lt, k2 - .15, k2 + .9))
        cam((x + lerp(-.55, .1, u), lerp(-1.75, -3.0, w), lerp(.24, .52, w)), (x + .04, -.25, lerp(.13, .42, w)), 31, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_photo(S, T):
    """The family portrait. Nobody told Grandfather about the flash."""
    h, P = dawn(146, 34, k=.35)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    H = Q.hen((.98, .0, 1.60), -.1, 1.05)
    D, G, e = Q.dove((-1.10, .05, 1.60), .25, 1.5)
    D2, G2, e2 = Q.dove((.12, .75, 3.98), -.1, 1.2)
    soft(1.05, (0, .3, 2.))
    fr = K.empty("frm", (0, -2.0, 1.95))
    gd = K.pbr("frg", (1, .60, .16), .25, 1., bump=.4, bscale=20)
    for x, z, a, c in ((0, 1.23, 2.12, .10), (0, -1.23, 2.12, .10), (-2.05, 0, .10, 1.30), (2.05, 0, .10, 1.30)):
        K.prim("cube", "f0", gd, fr, loc=(x, 0, z), scale=(a, .05, c), bevel=.03, size=2)
    for x in (-2.05, 2.05):
        for z in (-1.23, 1.23):
            K.prim("uv_sphere", "f1", gd, fr, loc=(x, -.04, z), scale=(.17, .08, .17), segments=32, ring_count=20)
    fl = K.light("AREA", (0, -5.5, 3.0), 0, (1, 1, 1), 1.0, (0, .5, 2))
    k1 = T.w(5, 3) - T.w(5) + .25 if len(T.lines[5]["words"]) > 3 else 1.4

    def anim(t, lt, u):
        Q.sway(P, t)
        a = lt - k1
        f = math.exp(-9 * a) if a > 0 else 0
        fl.data.energy = 1900 * f
        J.pose(t, look=(0, 0), lids=1. if 0 < a < .30 else .2, wide=.4 * (a > .3), jaw=.10, pitch=.05, roll=.08, arms=(.8, .8))
        henpose(H, t, tall=.5 + .5 * (a > 0), look=(0, .2), blink=a)
        for (x, p), q in zip(e + e2, range(4)):
            x.scale.z = .1 if 0 < a - .03 * q < .2 else 1
        cam((lerp(-.9, .15, ease(u)), lerp(-6.4, -7.0, u), lerp(1.7, 2.0, u)), (0, 0, 1.95), 30, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_shadow(S, T):
    """A very small hen. Behind her, on the rock, her shadow."""
    Q.dusk(top=(.02, .03, .10), mid=(.10, .10, .22), low=(.50, .30, .34), sun=None, k=.8)
    g, h = Q.ground(147)
    E, bd = cliff(w=11, top=6., line=1.7, seed=4, depth=.18)
    E.location.y = 2.3
    H = Q.hen((.35, -.55, 0), .0, 1.1)
    b = Q.burghi(True)
    lp = K.light("SPOT", (.55, -7.5, .55), 2600, (1, .78, .48), .02, (.45, 2.2, 2.0), angle=52, blend=.35)
    K.light("AREA", (-3, -3.5, 3), 90, (.6, .70, 1), 1.6, (0, 0, 1))
    J = Q.Rex()                                                                       # hidden: only his shadow is in the picture
    J.R.location, J.R.scale, J.R.rotation_euler.z = (1.0, .9, 2.35), (.72,) * 3, -1.25
    for o in J.R.children_recursive:
        o.visible_camera = False
        o.visible_glossy = False

    def anim(t, lt, u):
        henpose(H, t, tall=.6 * ease(seg(lt, .3, .7)), look=(.2, .2), tilt=.10 * math.sin(lt * 3), blink=lt - .6)
        H["root"].rotation_euler.z = -1.15
        J.pose(t, jaw=.35 + .30 * math.sin(lt * 3.2), pitch=-.05, arms=(.9, .9), roll=0)
        place(b, -1.15, -.35, 0, lerp(.5, 2.2, ease(seg(lt, .55, .95))) if lt > .5 else .5)
        C.act(t, T.amp(t, "B"), look=(.5, lerp(-.6, .8, seg(lt, .5, .9))), wide=.8, brow=1, arms=(1.4, 1.4), blink=9)
        cam((lerp(-1.3, .0, ease(u)), lerp(-4.0, -4.7, u), lerp(.8, 1.5, u)), (.05, .6, lerp(1.10, 1.45, u)), 26, roll=lerp(.09, -.05, u))
        return {}
    return anim


def croc(loc, s=1., rot=0.):
    """He was sure that he was the favourite. Returns (root, jaw, eyes)."""
    R = K.empty("crc", loc)
    R.scale, R.rotation_euler.z = (s,) * 3, rot
    m = K.pbr("crs", (.10, .20, .05), .45, coat=.4, bump=1., bscale=16, kind="voronoi", col2=(.05, .11, .04), cscale=3)
    lt = K.pbr("crb", (.62, .58, .30), .5, coat=.3, bump=.4, bscale=20)
    iv = K.pbr("crt", (.97, .94, .82), .2, coat=.8)
    J = K.empty("crj", (0, .10, -.02), R)
    def loft(prof, mat, par, up):
        n, c = len(prof), 28
        v = []
        for y, w, h, z in prof:
            for k in range(c + 1):
                a = PI * k / c
                v.append((w * math.cos(a), y, z + up * h * math.sin(a) ** .8))
        f = [(i * (c + 1) + k, i * (c + 1) + k + 1, (i + 1) * (c + 1) + k + 1, (i + 1) * (c + 1) + k)[::1 if up > 0 else -1] for i in range(n - 1) for k in range(c)]
        o = K.mesh("cl", v, f, mat, par)
        md = o.modifiers.new("s", "SUBSURF")
        md.levels = md.render_levels = 2
        return o
    loft([(-1.32, .02, .02, .0), (-1.28, .15, .09, 0), (-1.10, .19, .13, 0), (-.80, .15, .09, 0), (-.45, .19, .12, 0), (-.12, .29, .20, 0), (.15, .34, .24, 0), (.45, .33, .22, 0), (1.2, .42, .30, -.05), (2.4, .40, .28, -.10), (3.6, .12, .12, -.12)], m, R, 1)
    loft([(-1.36, .02, .02, .0), (-1.22, .14, .07, 0), (-.90, .16, .08, 0), (-.50, .18, .09, 0), (-.10, .28, .12, 0), (.35, .30, .14, 0)], lt, J, -1)
    for q in (-1, 1):
        for k in range(11):
            y = -1.20 + .105 * k
            w = float(np.interp(y, (-1.28, -1.10, -.80, -.45, -.12), (.13, .18, .145, .18, .27)))
            K.prim("cone", "ct", iv, R, loc=(q * w, y, -.035), rot=(PI, 0, 0), radius1=.020, radius2=.002, depth=.09 if k % 3 else .13, vertices=14)
            if k % 2:
                K.prim("cone", "ct", iv, J, loc=(q * (w - .02), y - .05, .035), radius1=.018, radius2=.002, depth=.08, vertices=14)
        K.prim("uv_sphere", "cn", m, R, loc=(q * .055, -1.20, .115), scale=(.045, .05, .035), segments=20, ring_count=14)
        K.prim("uv_sphere", "ce", m, R, loc=(q * .15, .02, .20), scale=(.13, .15, .13), segments=36, ring_count=24)
        for k in range(12):
            K.prim("cone", "cs", m, R, loc=(q * .10, .40 + .20 * k, .24 - .010 * k), rot=(.4, 0, 0), radius1=.055, radius2=.004, depth=.13, vertices=8)
    import sea5 as Z5
    return R, J, Z5.eyes(R, .095, .15, -.06, .27)


def s_croc(S, T):
    """The other relative was listening."""
    h, P = dawn(148, 34, 6., k=.5)
    W = K.terrain("wt", K.pbr("wtr", (.03, .14, .11), .05, coat=1., bump=.5, bscale=3., col2=(.06, .22, .14), cscale=.8), (9, 4.4), 90, lambda x, y: .02 * K.fbm(x, y, 3, 3))
    W.location = (-.4, 3.3, .06)
    E_ = Q.plants([(-3.6, 1.0, 0, .30, "f"), (-2.7, 1.05, 0, .24, "f"), (.55, 1.15, 0, .26, "f"), (1.5, 1.1, 0, .32, "f"), (2.8, 1.1, 0, .30, "f")], 8)
    R, J, e = croc((-1.05, 1.05, .16), 1.30, .55)
    z = Q.ziad((1.35, -.55, 0), -.35)
    H = Q.hen((.55, -.75, 0), -.25, 1.15)
    tr = K.prim("uv_sphere", "tear", K.pbr("ter", (.7, .9, 1), .02, coat=1., emit=(.4, .65, .9), es=.4), R, scale=(.035, .03, .05), segments=24, ring_count=16)
    lp = K.pbr("lly", (.10, .42, .12), .4, coat=.5)
    for x, y, s in ((-2.6, 2.4, .34), (1.2, 2.6, .40), (-2.2, 3.5, .30), (.75, 1.8, .24)):
        o = K.prim("cylinder", "ll", lp, None, loc=(x, y, .085), scale=(s, s, 1), radius=1., depth=.02, vertices=40)
        K.prim("cone", "lf", K.pbr("llf", (.98, .40, .60), .4, sss=.3), None, loc=(x + .1 * s, y, .16), radius1=.02, radius2=.10 * (1 + s), depth=.13, vertices=9)
    soft(1.05, (0, .3, .9))
    k1 = T.we(7) - T.w(7) + .15

    def anim(t, lt, u):
        Q.sway(P, t)
        q = ease(seg(lt, k1 - .5, k1))
        R.location.z = .16 + .012 * math.sin(lt * 1.8)
        R.rotation_euler = (.02 * math.sin(lt * 1.3), 0, .55 - .15 * ease(seg(lt, .5, 1.1)))
        J.rotation_euler.x = lerp(.05, .42, q)
        import sea5 as Z5
        Z5.look(e, lerp(-.3, .7, ease(seg(lt, .5, .8))), .1, .095, lt - .9, .5 * q)
        p = seg(lt, k1 - .3, k1 + .6)
        tr.location = (.17, -.16 - .06 * p, .24 - .18 * p)
        s = min(1, 5 * p)
        tr.scale = (.035 * s + 1e-3, .03 * s + 1e-3, .05 * s + 1e-3)
        henpose(H, t, tall=.5, look=(-.6, 0), tilt=.06 * math.sin(lt * 2.4), blink=lt - 1.2)
        hands(z, HANG, ((.38, -.30, 1.15, .3, .4), (-.44, -.36, .96, .2, .4)), ease(seg(lt, .2, .5)))
        K.face(z, brows=.3, lids=-.05, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.08, blink=lt - .8)
        cam((lerp(1.6, -.1, ease(u)), lerp(-4.4, -4.0, u), lerp(1.0, 1.35, u)), (.10, 0, .88), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_notall(S, T):
    """The judge lifts his head."""
    h, P = dawn(149, 34, k=.65)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    b = Q.burghi(True)
    H = Q.hen((.75, -1.0, 0), .2, 1.15)
    soft(1.1, (0, .2, 1.7))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .55, 1.15))
        J.pose(t, look=(lerp(0, .3, k), lerp(-.8, -.3, k)), lids=lerp(.55, .05, k), wide=.4 * k, pitch=lerp(.42, .06, k), jaw=.10 * k, arms=(.3 + .8 * k, .3 + .8 * k), blink=lt - 1.3)
        w = abs(math.sin(lt * 7.5))
        place(b, -.40, -1.25, .13 * w, .15 * math.sin(lt * 4))
        C.act(t, 1.1 * T.amp(t, "B"), look=(.2, .2), wide=.5, brow=1, tilt=.08 * math.sin(lt * 7.5), arms=(2.5, 2.5), blink=lt - .7)
        henpose(H, t, tall=.4, look=(0, .4), nod=0, blink=lt - .4)
        cam((lerp(1.4, .1, ease(u)), lerp(-4.3, -5.0, u), lerp(.9, 1.6, u)), (.05, 0, 1.72), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_small(S, T):
    """The grey land. Under a burnt branch: one seed, one small bird. Then the first sunbeam."""
    Q.dusk(top=(.05, .06, .10), mid=(.20, .19, .24), low=(.58, .50, .46), sun=None, k=.9)
    K.terrain("gr", K.pbr("grm", (.28, .25, .25), .95, bump=.9, bscale=9, col2=(.17, .15, .16), cscale=1.4), (40, 30), 150, lambda x, y: .10 * K.fbm(x * .5, y * .5, 3, 4))
    r = random.Random(8)
    tk = K.pbr("trk", (.05, .04, .04), .95, bump=1., bscale=12)
    for i in range(12):
        x, y, h_ = r.uniform(-7, 7), r.uniform(3.5, 9), r.uniform(1.4, 3.6)
        K.tube("tr", [(x, y, 0), (x + r.uniform(-.2, .2), y, h_ * .5), (x + r.uniform(-.6, .6), y, h_)], r.uniform(.08, .15), tk, taper=(1.2, .8, .3))
    K.tube("br", [(-1.6, .6, .0), (-.6, .3, .42), (.5, .25, .55), (1.5, .4, .30)], .075, tk, taper=(1.6, 1.1, .8, .4))
    D, G, e = Q.dove((0, -.35, .03), .55, 1.9)
    wm = K.pbr("wng", (.62, .60, .66), .7, sss=.1, col2=(.40, .40, .50), cscale=6)
    WG = []
    for q in (-1, 1):
        W = K.empty("wg", (q * .075, .02, .27), D)
        for k in range(6):
            v, f = Q.leaf("wf", L=.34 - .02 * k, W=.050, n=8, bend=.2, fold=.05)
            o = K.mesh("wf", v, f, wm, W)
            o.rotation_euler = (0, 0, -q * (PI / 2 - .10) - q * (.18 * k - .15))
        WG.append((W, q))
    sd = K.pbr("sed", (.85, .55, .15), .4, coat=.4)
    SD = [K.prim("uv_sphere", "sd", sd, None, loc=(x, y, .06), scale=(.022, .034, .018), segments=16, ring_count=10) for x, y in ((.34, -.86), (.46, -.78), (.40, -.98))]
    sp = K.pbr("spr", (.18, .62, .12), .4, sss=.3)
    LF = []
    for x, y, s in ((-.55, -.55, .9), (.85, -.2, .7), (-1.1, .1, .6)):                # the first green things
        A = K.empty("sr", (x, y, .03))
        for q in (-1, 1):
            v, f = Q.leaf("sl", L=.20 * s, W=.06 * s, n=8, bend=.6, fold=.15)
            o = K.mesh("sl", v, f, sp, A, loc=(0, 0, .10 * s))
            o.rotation_euler = (.5, 0, q * PI / 2)
        K.tube("ss", [(0, 0, 0), (.01, 0, .05), (0, 0, .11 * s)], .009, sp, A)
        LF.append(A)
    K.light("AREA", (-3, -4, 3), 170, (.75, .82, 1), 2., (0, 0, .4))
    SB = K.light("SPOT", (-2.4, 2.4, 6.0), 0, (1, .80, .46), .05, (0, -.3, .2), angle=22, blend=.6)
    SU = K.light("AREA", (-3, 3, 4), 0, (1, .70, .40), 1.5, (0, 0, .5))
    n = len(T.lines[9]["words"])
    k1 = T.w(9, 2) - T.w(9) + .2
    k2 = T.w(9, max(3, n - 5)) - T.w(9) + .2
    k3 = T.w(9, n - 2) - T.w(9) + .1

    def anim(t, lt, u):
        s = ease(seg(lt, k3 - .4, k3 + .5))
        SB.data.energy, SU.data.energy = 1500 * s, 330 * s
        fl = ease(seg(lt, k1 - .1, k1 + .15)) * (1 - ease(seg(lt, k1 + .75, k1 + 1.)))   # one short flight over the branch
        q = seg(lt, k1 - .1, k1 + 1.)
        D.location = (lerp(-.75, .10, ease(q)), lerp(.10, -.45, ease(q)), .03 + .55 * math.sin(PI * q))
        pk = max(0, math.sin((lt - k2) * 11)) * (k2 < lt < k2 + 1.1)
        D.rotation_euler = (.75 * pk - .30 * s, 0, lerp(.9, .65, q))
        for W, sd_ in WG:
            W.rotation_euler = (0, sd_ * lerp(1.45, .10 + .75 * math.sin(lt * 34), fl), sd_ * lerp(-1.25, 0, fl))
            W.scale = (max(1e-4, seg(fl, 0, .25)),) * 3
        for i, o in enumerate(SD):
            o.scale = (.022, .034, .018) if lt < k2 + .15 + .4 * i else (1e-4,) * 3
        for i, A in enumerate(LF):
            g = ease(seg(lt, k3 - .2 + .15 * i, k3 + .7 + .15 * i))
            A.scale = (g + 1e-3,) * 3
        for x, p in e:
            x.scale.z = .1 if 1.0 < lt < 1.1 else 1
        cam((lerp(-1.2, .5, ease(u)), lerp(-2.7, -2.1, u), lerp(.40, .60, u)), (lerp(-.30, .10, u), -.2, .46), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def plate(par=None):
    E = K.empty("plt", (0, 0, 0), par)
    wh = K.pbr("plw", (.95, .95, .92), .15, coat=1.)
    n, prof = 60, ((0, 0), (.12, .0), (.17, .012), (.22, .035), (.225, .040), (.215, .040), (.16, .020), (.0, .012))
    v = [(r_ * math.cos(2 * PI * k / n), r_ * math.sin(2 * PI * k / n), z) for r_, z in prof for k in range(n)]
    K.mesh("p0", v, [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(len(prof) - 1) for k in range(n)], wh, E)
    eg = K.pbr("plg", (.98, .97, .93), .25, coat=.6, sss=.3)
    for x, y, s in ((-.055, .02, 1.), (.07, -.03, .9)):
        o = K.prim("ico_sphere", "p1", eg, E, loc=(x, y, .022), scale=(.105 * s, .095 * s, .014), subdivisions=5)
        for w in o.data.vertices:
            w.co.xy *= 1 + .30 * K.fbm(w.co.x * 2 + x * 20, w.co.y * 2, 1, 3)
        K.prim("uv_sphere", "p2", K.pbr("ply", (1, .52, .01), .12, coat=1., sss=.3), E, loc=(x, y, .034), scale=(.038 * s, .038 * s, .024 * s), segments=32, ring_count=20)
    return E


def s_eggs(S, T):
    """Exhibit number two: breakfast."""
    h, P = dawn(151, 28, k=.8)
    z, b = Q.ziad((.45, .1, 0), -.10), Q.burghi(True)
    A = plate()
    H = Q.hen((.02, -.95, 0), .0, 1.1)
    soft(1.05, (0, 0, 1.2))
    k1 = T.we(10) - T.w(10)

    def anim(t, lt, u):
        Q.sway(P, t)
        hands(z, ((.18, -.42, 1.10, .1, .2), (-.16, -.42, 1.10, .1, .2)))
        A.location, A.rotation_euler = (.42, -.44, 1.13), (.28, 0, lt * .1)
        f = ease(seg(lt, .5, .7))
        K.face(z, brows=lerp(.1, .9, f), lids=lerp(-.1, .20, f), jaw=.10 * f, yaw=lerp(.05, -.30, f), pitch=lerp(.20, .02, f), blink=lt - .3)
        place(b, -.55, -.10, 0, lerp(.2, .75, f))
        C.act(t, 1.1 * T.amp(t, "B"), look=(.6, -.1), wide=.6, brow=1, yaw=.1, tilt=.06 * math.sin(lt * 8), arms=(.4, 1.75), blink=lt - 1.)
        H["root"].rotation_euler.z = lerp(0, 2.6, ease(seg(lt, k1 - .6, k1 - .1)))
        henpose(H, t, walk=lt * 9 if k1 - .6 < lt < k1 - .1 else 0, tall=.4, blink=lt - .7)
        cam((lerp(-1.2, .3, ease(u)), lerp(-3.0, -2.8, u), lerp(1.4, 1.6, u)), (.02, 0, 1.18), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_glare(S, T):
    """She heard."""
    h, P = dawn(152, 24, k=.8)
    H = Q.hen((-.02, -.55, 0), .05, 1.35)
    z = Q.ziad((.42, .75, 0), -.12)
    A = plate()
    soft(1., (0, 0, .9))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .05, .35))
        hands(z, ((.18, -.42, 1.10, .1, .2), (-.16, -.42, 1.10, .1, .2)), ((.40, .05, .95, .1, .2), (-.05, -.38, 1.44, .1, 1.0)), k)
        A.location = (.42 + .45 * k, .31 + .65 * k, 1.13 - .16 * k)
        A.rotation_euler = (.28, .5 * k, 0)
        K.face(z, brows=.7, lids=.10, jaw=.5 * T.amp(t, "Z"), yaw=-.05, pitch=.20, blink=lt - .8)
        henpose(H, t, tall=.3 + .3 * u, look=(0, 0), tilt=.14 * ease(seg(lt, .5, .7)), blink=9)
        cam((lerp(-.35, -.05, ease(u)), lerp(-2.4, -1.9, u), lerp(.50, .66, u)), (.12, 0, lerp(.88, .86, u)), 27, roll=lerp(.06, -.02, u))
        return {}
    return anim


def s_duet(S, T):
    """The biggest head and the smallest. The same three notes."""
    h, P = dawn(153, 30, k=.9)
    J = Q.Rex()
    J.R.location, J.R.rotation_euler.z = (-1.15, .35, 1.02), .95
    J.neck.rotation_euler.x = 0
    K.prim("ico_sphere", "rk", K.pbr("stm", (.38, .30, .28), .85, bump=.9, bscale=7, col2=(.55, .46, .40), cscale=2), None, loc=(.98, -.42, .22), scale=(.55, .5, .42), subdivisions=5)
    H = Q.hen((.92, -.42, .60), -1.10, 1.25)
    soft(1.05, (0, 0, 1.2))
    K.light("AREA", (.5, 3, 1.6), 140, (1, .60, .34), 1.4, (0, 0, 1.2))

    def anim(t, lt, u):
        Q.sway(P, t, .6)
        a = math.sin(PI * seg(lt, .10, .75))
        c = math.sin(PI * seg(lt, .82, 1.40))
        J.pose(t, coo=.8 * a, look=(.6, -.1), lids=lerp(.25, .55, a), pitch=-.04 * a, blink=9)
        henpose(H, t, tall=.2 + .8 * c, look=(-.4, .2), nod=0, tilt=.05, blink=lt - .4)
        H["body"].rotation_euler.x -= .18 * c
        cam((lerp(.75, .20, ease(u)), lerp(-3.3, -3.0, u), lerp(1.0, 1.15, u)), (.10, 0, 1.14), 29, roll=lerp(-.03, .02, u))
        return {}
    return anim


def s_answer(S, T):
    """The two lawyers have no more questions."""
    h, P = dawn(154, 36, k=1.)
    z, b = Q.ziad((-.62, -1.0, 0), .35), Q.burghi(True)
    J = Q.Rex()
    J.R.location, J.R.rotation_euler.z = (1.75, 1.9, 3.35), -.75
    H = Q.hen((.75, .15, .0), 2.5, 1.2)
    V = Q.Volcano(.85, chains=False)
    V.R.location, V.R.rotation_euler.z = (-2.5, 1.6, 0), .4
    soft(1.15, (0, .3, 1.5))

    def anim(t, lt, u):
        Q.sway(P, t, .6)
        J.pose(t, look=(-.3, -.8), lids=.35, pitch=.34, coo=.35 * max(0, math.sin(lt * 3)), arms=(.4, .4), blink=lt - 1.)
        henpose(H, t, tall=.7, look=(0, .8), blink=lt - .6)
        V.pose(t, smile=.7, brow=.2, look=(.7, 0), cry=.25, blink=lt - .8)
        place(b, -1.25, -.95, 0, .45)
        C.act(t, .8 * T.amp(t, "B"), look=(.6, .3), wide=.2, brow=.7, tilt=.10, arms=(.3, .3), blink=lt - .7)
        hands(z, HANG)
        K.face(z, brows=.35, lids=-.1, jaw=0, yaw=.25, pitch=0, blink=lt - .9)
        cam((lerp(-1.2, .1, ease(u)), lerp(-4.6, -5.4, u), lerp(1.2, 1.8, u)), (.0, .3, lerp(1.45, 1.75, u)), 26, roll=lerp(.05, -.03, u))
        return {}
    return anim
