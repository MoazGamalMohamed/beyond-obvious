"""FILM 4, scene 11: where the killer is now. In the sea, in the ground, and in Burghi.

Lines: 0 B and where is the pit now | 1 Z some of it under the sea, some under people's feet | 2 B who found it? the police? | 3 Z scientists who were looking for oil! | 4 B they looked for oil and found the killer! |
5 Z they found only his place. the rock turned to vapour | 6 B vapour? that is cheating! | 7 Z and it became dust, and came down on the whole world | 8 B wait. which dust | 9 Z the line you tasted | (pause) 10 B I ate the killer!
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
    from f404_charge import slab
    from f409_hit import vapour
    from f406_line import ROCK, PALE, cliff, houses, tower, warm
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_ate",)
SOURCES = [(1, 1, "Physics World"), (3, 3, "Discover Magazine"), (5, 7, "University of Texas (2021)")]
DAY = dict(top=(.01, .20, .52), mid=(.06, .50, .72), low=(.80, .86, .74), sun=(.5, 1, .34))
SKY = dict(top=(.03, .04, .20), mid=(.36, .12, .40), low=(1., .52, .28), sun=(-.35, 1, .12))


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dig)), dict(t0=w(1) - .3, f=live(s_cut)), dict(t0=w(2) - .3, f=live(s_police)), dict(t0=w(3) - .3, f=live(s_rig)), dict(t0=w(4) - .3, f=live(s_drill)),
            dict(t0=w(5) - .3, f=live(s_chalk)), dict(t0=w(6) - .3, f=live(s_cheat)), dict(t0=w(7) - .3, f=live(s_settle)), dict(t0=w(8) - .3, f=live(s_which)), dict(t0=w(9) - .3, f=live(s_spoon)),
            dict(t0=w(10) - .3, f=live(s_ate))]


def helmet(par, loc, s=1., col=(1, .70, .03), rot=(0, 0, 0)):
    E = K.empty("hel", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    m = K.pbr("hlm", col, .25, coat=1.)
    o = K.prim("uv_sphere", "h0", m, E, scale=(.30, .33, .25), segments=60, ring_count=40)
    K.keep(o, lambda c: c.z > -.02)
    K.prim("cylinder", "h1", m, E, loc=(0, -.05, .0), scale=(1, 1.12, 1), radius=.335, depth=.022, vertices=60, bevel=.008)
    K.tube("h2", [(0, -.32, .03), (0, -.18, .21), (0, 0, .262), (0, .18, .21), (0, .32, .03)], .028, m, E)
    K.prim("cylinder", "h3", K.pbr("hll", (1, .95, .8), .1, emit=(1, .85, .5), es=5.), E, loc=(0, -.33, .10), rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=32)
    return E


def beach(seed=3):
    Q.dusk(**DAY)
    K.terrain("sd", K.pbr("sdm", (.96, .78, .50), .9, bump=.4, bscale=14, col2=(.90, .66, .38), cscale=2), (40, 14), 120, lambda x, y: .06 * K.fbm(x * .7, y * .7, seed, 4) - .05 * max(0, y - 2.6)).location.y = .5
    W = K.terrain("se", K.pbr("sem", (.0, .36, .46), .05, coat=1., bump=.6, bscale=2.2, col2=(.0, .60, .58), cscale=.6), (80, 50), 140, lambda x, y: .05 * math.sin(y * 1.5 + x * .2))
    W.location = (0, 28.4, -.14)
    P = Q.plants([(-3.3, 2.0, 0, 1.05, "t"), (3.6, 2.4, 0, 1.15, "t"), (-4.8, 3.0, 0, 1.0, "t")], 6)
    K.light("SUN", (0, 0, 0), 3.0, (1, .92, .76), .04, (.45, .6, -.75))
    K.light("AREA", (-3, -4, 4), 260, (1, .92, .82), 2., (0, 0, 1))
    return P


def s_dig(S, T):
    """An explorer's hat and a very small bucket."""
    P = beach()
    b = C.robot()
    H = bpy.data.objects["b_head"]
    hm = K.pbr("sfh", (.80, .66, .40), .8, bump=.4, bscale=60)
    o = K.prim("uv_sphere", "s0", hm, H, loc=(0, .03, .22), scale=(.31, .34, .25), segments=60, ring_count=40)
    K.keep(o, lambda c: c.z > -.02)
    K.prim("cylinder", "s1", hm, H, loc=(0, .0, .22), radius=.46, depth=.022, vertices=60, bevel=.008)
    K.prim("torus", "s2", K.pbr("sfb", (.30, .10, .04), .5), H, loc=(0, .03, .25), scale=(1, 1.1, 1), major_radius=.312, minor_radius=.020, major_segments=60)
    U = K.empty("shv")
    K.prim("cylinder", "u0", K.pbr("shw", (.98, .72, .08), .4, coat=.6), U, loc=(0, 0, .02), radius=.022, depth=.42, vertices=20)
    K.prim("cube", "u1", K.pbr("shr", (.92, .08, .06), .25, coat=.8), U, loc=(0, 0, -.27), scale=(.085, .014, .11), bevel=.012, size=2)
    B = K.prim("cone", "bk", K.pbr("bkt", (.95, .15, .30), .3, coat=.8), None, loc=(.95, -.25, .17), rot=(PI, 0, 0), radius1=.20, radius2=.15, depth=.32, vertices=48)
    sm = K.pbr("sdp", (.90, .68, .40), .95, bump=.6, bscale=20)
    K.prim("ico_sphere", "pl", sm, None, loc=(.42, -.42, .02), scale=(.32, .26, .16), subdivisions=4)
    r = random.Random(2)
    G = [(K.prim("ico_sphere", "sg", sm, None, subdivisions=1, radius=r.uniform(.012, .03)), r.uniform(0, .25), r.uniform(-.5, .5), r.uniform(.8, 1.3)) for _ in range(40)]

    def anim(t, lt, u):
        Q.sway(P, t)
        q = math.sin(lt * 6.5)
        place(b, -.18, 0, 0, .22)
        C.act(t, T.amp(t, "B"), look=(.2, -.3), wide=.2, brow=.6, nod=.12 + .06 * q, arms=(1.0 + .25 * q, 1.4 + .35 * q), blink=lt - .8)
        U.location, U.rotation_euler = (.12, -.52, .52 + .08 * q), (.5 + .30 * q, .1, 0)
        for o_, a, x, s in G:
            p = ((lt * 6.5 / (2 * PI) + a) % 1)
            o_.location = (.05 + .45 * p * s + .1 * x, -.55 + .5 * x * p, .10 + 2.0 * p * s - 2.4 * p * p)
        cam((lerp(1.5, -.2, ease(u)), lerp(-3.0, -2.8, u), lerp(1.0, 1.35, u)), (.12, 0, .98), 28, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_cut(S, T):
    """A slice of today's coast on a turntable: boats above, houses above, and one ring below them all."""
    Q.dusk(top=(.01, .04, .12), mid=(.02, .16, .26), low=(.10, .34, .40), sun=None, k=.9)
    A = K.empty("tt")
    N = 150
    rock = K.pbr("ctr", (.62, .46, .30), .85, bump=.6, bscale=9, col2=(.46, .32, .22), cscale=2)
    def disc(r0, z0, z1, m, a0=0., a1=2 * PI, name="ds"):
        v, f = [], []
        n = 90
        for i in range(n + 1):
            a = lerp(a0, a1, i / n)
            c, s = math.cos(a), math.sin(a)
            v += [(r0 * c, r0 * s, z0), (r0 * c, r0 * s, z1)]
        v += [(0, 0, z0), (0, 0, z1)]
        for i in range(n):
            f += [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1), (2 * i + 1, 2 * i + 3, 2 * n + 3), (2 * i + 2, 2 * i, 2 * n + 2)]
        if a1 - a0 < 6.2:
            f += [(2 * n + 2, 0, 1, 2 * n + 3), (2 * n, 2 * n + 2, 2 * n + 3, 2 * n + 1)]
        return K.mesh(name, v, f, m, A, smooth=False)
    # the lower block with the front quarter cut away
    a0, a1 = -PI / 2 + .75, 3 * PI / 2 - .75
    for i, (z0, z1) in enumerate(((-1.5, -1.16), (-1.16, -.84), (-.84, -.55), (-.55, -.28), (-.28, 0))):
        c, d = (ROCK + PALE)[(0, 2, 1, 4, 3)[i]]
        disc(1.75, z0, z1, K.pbr("cb%d" % i, c, .85, bump=.7, bscale=10, col2=d, cscale=2.5), a0, a1)
    disc(1.77, 0, .10, K.pbr("grs", (.25, .52, .10), .9, bump=.8, bscale=18, col2=(.80, .68, .38), cscale=2), PI / 2, a1, "land")
    disc(1.76, 0, .07, K.pbr("sea", (.0, .30, .46), .04, coat=1., bump=.6, bscale=5, col2=(.0, .46, .52), cscale=1.5), a0, PI / 2, "seaa")
    # the ring, buried: a bowl and a torus that glow in the cut
    hot = K.pbr("rgh", (.25, .012, .0), .5, emit=(1, .10, .005), es=1.3)
    for R_, z, m_ in ((1.18, -.62, .075), (.60, -.80, .055)):
        o = K.prim("torus", "rg", hot, A, loc=(0, 0, z), major_radius=R_, minor_radius=m_, major_segments=120, minor_segments=18)
    houses((-.95, .18, .10), .42)
    houses((-.75, .85, .10), .36)
    P = [(-1.30, -.55, .13), (-.45, .55, .15), (-.55, 1.3, .13), (-1.35, .55, .14)]
    PL = Q.plants([(x, y, .10, s, "t") for x, y, s in P], 4)
    for o in bpy.context.scene.objects:
        if o.parent is None and o.type == "EMPTY" and o is not A:
            o.parent = A
    bt = K.empty("bt", (.85, .15, .09), A)
    K.prim("uv_sphere", "b0", K.pbr("bth", (.95, .95, .92), .3, coat=.6), bt, scale=(.20, .08, .07), segments=40, ring_count=20)
    K.mesh("b1", [(0, 0, .06), (0, 0, .46), (.20, 0, .10), (-.02, 0, .10), (-.02, 0, .40), (-.16, 0, .10)], [(0, 1, 2), (3, 4, 5)], K.pbr("bts", (.98, .35, .12), .7), bt, smooth=False)
    fish = [K.prim("uv_sphere", "fs", K.pbr("fsh", (1, .55, .1), .3), A, scale=(.05, .02, .025), segments=16, ring_count=10) for _ in range(3)]
    K.light("AREA", (-3.5, -4, 4), 560, (1, .86, .66), 2., (0, 0, -.2))
    K.light("AREA", (3.5, -3, 1), 240, (.45, .75, 1), 2., (0, 0, -.4))
    K.light("AREA", (0, 4, 3), 320, (1, .55, .5), 2., (0, 0, 0))

    def anim(t, lt, u):
        Q.sway(PL, t)
        A.rotation_euler.z = lerp(.42, -.42, ease(u))
        bt.location.z = .11 + .02 * math.sin(lt * 3)
        bt.rotation_euler = (.10 * math.sin(lt * 2.4), 0, .4 + .1 * math.sin(lt))
        for i, o in enumerate(fish):
            q = (lt * .8 + i * .33) % 1
            o.location = (.6 + .5 * q, -.45 + .2 * i, .05 + .22 * math.sin(PI * q))
            o.rotation_euler = (0, lerp(-.9, .9, q), 0)
        cam((lerp(-1.4, .8, ease(u)), lerp(-5.0, -5.3, u), lerp(1.9, .9, u)), (0, 0, lerp(-.30, -.38, u)), 30, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_police(S, T):
    """He borrowed the siren too."""
    h, P = Q.jungle(121, n=30, r0=6., **SKY)
    b = C.robot()
    H = bpy.data.objects["b_head"]
    nv, bk, gd = K.pbr("pcn", (.015, .03, .14), .6), K.pbr("pcb", (.01, .01, .015), .15, coat=1.), K.pbr("pcg", (1, .68, .18), .2, 1.)
    E = K.empty("cap", (0, .02, .30), H)
    E.rotation_euler = (.10, .08, 0)
    K.prim("cylinder", "c0", nv, E, radius=.29, depth=.11, vertices=60, bevel=.01)
    K.prim("uv_sphere", "c1", nv, E, loc=(0, .02, .10), scale=(.37, .37, .085), segments=60, ring_count=30)
    o = K.prim("uv_sphere", "c2", bk, E, loc=(0, -.20, -.045), scale=(.25, .22, .035), segments=48, ring_count=20)
    K.keep(o, lambda c: c.y < .1)
    K.prim("cylinder", "c3", gd, E, loc=(0, -.29, .055), rot=(PI / 2 - .2, 0, 0), radius=.055, depth=.02, vertices=6)
    sr = [K.pbr("srn%d" % i, c, .2, emit=c, es=3.) for i, c in enumerate(((1, .02, .02), (.03, .10, 1)))]
    SR = K.empty("srn", (-.95, .35, .62))
    K.prim("cylinder", "s0", K.pbr("srs", (.30, .14, .07), .8, bump=1., bscale=9), SR, loc=(0, 0, -.32), radius=.26, depth=.62, vertices=48)
    for q in (0, 1):
        K.prim("uv_sphere", "s1", sr[q], SR, loc=(-.11 + .22 * q, 0, .05), scale=(.095, .095, .13), segments=32, ring_count=22)
    LG = [K.light("SPOT", (-.95, .30, .75), 500, c, .06, (0, 0, 1), angle=60) for c in ((1, .05, .05), (.08, .2, 1))]
    warm(.75, (0, 0, 1.3))

    def anim(t, lt, u):
        Q.sway(P, t)
        a = lt * 7
        for i, l in enumerate(LG):
            v = Vector((math.cos(a + PI * i), math.sin(a + PI * i), .10))
            l.rotation_euler = v.to_track_quat("-Z", "Y").to_euler()
        place(b, .15, 0, 0, .05)
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 3), .1), wide=.2, brow=-.5, yaw=.10 * math.sin(lt * 3), tilt=.05, arms=(.4, 2.35), blink=lt - .7)
        cam((lerp(-1.1, .4, ease(u)), lerp(-2.6, -2.4, u), lerp(1.0, 1.35, u)), (-.05, 0, 1.22), 29, roll=lerp(-.09, .06, u))
        return {}
    return anim


def derrick(par=None, H=3.4, w=.62):
    E = K.empty("drk", (0, 0, 0), par)
    m, y = K.pbr("dkm", (.80, .12, .05), .4, .3, coat=.4), K.pbr("dky", (.98, .95, .90), .4, coat=.4)
    pt = lambda q, k: Vector(((1 if k in (0, 3) else -1) * lerp(w, .13, q), (1 if k < 2 else -1) * lerp(w, .13, q), H * q))
    for k in range(4):
        K.tube("d0", [pt(0, k), pt(.5, k), pt(1, k)], .030, m, E)
        n = 7
        for i in range(n):
            a, b = 1 - (1 - i / n) ** 1.0, (i + 1) / n
            c = y if i % 2 else m
            K.tube("d1", [pt(a, k), pt((a + b) / 2, k).lerp(pt((a + b) / 2, (k + 1) % 4), .5), pt(b, (k + 1) % 4)], .015, c, E)
            K.tube("d1", [pt(a, (k + 1) % 4), pt((a + b) / 2, k).lerp(pt((a + b) / 2, (k + 1) % 4), .5), pt(b, k)], .015, c, E)
            K.tube("d2", [pt(b, k), pt(b, k).lerp(pt(b, (k + 1) % 4), .5), pt(b, (k + 1) % 4)], .016, c, E)
    K.prim("cube", "d3", y, E, loc=(0, 0, H + .05), scale=(.20, .20, .06), bevel=.02, size=2)
    return E


def s_rig(S, T):
    """The people of the sea platform. Yellow hats, high hopes."""
    Q.dusk(**DAY)
    W = K.terrain("se", K.pbr("sem", (.0, .20, .34), .05, coat=1., bump=.7, bscale=2.2, col2=(.0, .40, .46), cscale=.6), (90, 70), 170, lambda x, y: .14 * math.sin(y * .9 + x * .3) + .10 * K.fbm(x * .6, y * .6, 1, 4))
    W.location = (0, 22, -1.9)
    st, gy = K.pbr("pfs", (.95, .62, .06), .4, coat=.5), K.pbr("pfg", (.30, .33, .38), .5, .5, bump=.3, bscale=30)
    K.prim("cube", "pf", gy, None, loc=(0, .8, -.08), scale=(2.6, 1.9, .08), bevel=.02, size=2)
    for x in (-2.3, 2.3):
        for y in (-.8, 2.4):
            K.prim("cylinder", "lg", st, None, loc=(x, y, -1.2), radius=.13, depth=2.4, vertices=28)
    for x in np.arange(-2.5, 2.6, .5):
        K.prim("cylinder", "rl", st, None, loc=(x, 2.55, .35), radius=.018, depth=.72, vertices=10)
    for z in (.38, .70):
        K.prim("cylinder", "rl", st, None, loc=(0, 2.55, z), rot=(0, PI / 2, 0), radius=.018, depth=5.1, vertices=10)
    D = derrick()
    D.location = (-.95, 1.35, 0)
    pp = K.pbr("ppe", (.75, .77, .80), .2, 1., bump=.3, bscale=30, col2=(.40, .42, .46), cscale=8)
    PI_ = K.prim("cylinder", "pi", pp, None, loc=(-.95, 1.35, 1.0), radius=.055, depth=4.4, vertices=20)
    for k in range(5):
        K.prim("cylinder", "pj", pp, PI_, loc=(0, 0, -1.6 + .8 * k), radius=.085, depth=.12, vertices=20)
    K.prim("cylinder", "tb", st, None, loc=(-.95, 1.35, .10), radius=.30, depth=.18, vertices=12, bevel=.02)
    z = Q.ziad((.80, -.25, 0), -.10)
    hb = z.pose.bones["FK-Head"]
    HT = helmet(None, (0, 0, 0), .62)
    HT.parent, HT.parent_type, HT.parent_bone = None, "OBJECT", ""
    K.light("SUN", (0, 0, 0), 3.0, (1, .92, .78), .04, (.45, .6, -.75))
    K.light("AREA", (-2, -4, 4), 260, (1, .9, .8), 2., (0, 0, 1.3))

    def anim(t, lt, u):
        PI_.rotation_euler.z = lt * 9
        PI_.location.z = 1.15 - .22 * (lt % 1.6)
        W.location.y = 22 - .3 * lt
        hands(z, HANG, ((.52, -.20, 1.45, .6, .3), (-.24, -.34, 1.12, .1, .6)), ease(seg(lt, .15, .45)))
        K.face(z, brows=.35, lids=0, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.0, blink=lt - .7)
        bpy.context.view_layer.update()
        m = z.matrix_world @ hb.matrix
        HT.location = m @ Vector((0, .245, .015))
        HT.rotation_euler = (z.matrix_world.to_3x3() @ hb.matrix.to_3x3() @ Matrix.Rotation(-PI / 2, 3, "X")).to_euler()
        cam((lerp(1.9, .4, ease(u)), lerp(-3.4, -3.9, u), lerp(.8, 1.4, u)), (.05, .2, lerp(1.55, 1.62, u)), 26, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_drill(S, T):
    """Down, down, down. Clonk."""
    K.world((.10, .06, .05), .5)
    A = K.empty("sec")
    r = random.Random(4)
    z = 3.0
    i = 0
    L = []
    while z > -9:                                                                     # beds seen from the side, with a shaft down the middle
        h = r.uniform(.5, 1.1)
        c, d = (PALE + ROCK)[i % 8]
        m = K.pbr("bd%d" % (i % 8), c, .85, bump=.9, bscale=9, col2=d, cscale=2.5)
        for q in (-1, 1):
            n, k = 60, 8
            v = []
            for a in range(k + 1):
                for b in range(n + 1):
                    x = q * (.17 + 5.0 * b / n)
                    v.append((x, .35 * K.fbm(x * .8, (z - h * a / k) * .9, i, 5) + .10 * math.sin(i * 2.), z - h * a / k + .10 * math.sin(x * .9 + 1)))
            K.mesh("b", v, [(a * (n + 1) + b, a * (n + 1) + b + 1, (a + 1) * (n + 1) + b + 1, (a + 1) * (n + 1) + b)[::-q] for a in range(k) for b in range(n)], m, A, smooth=False)
        z -= h
        i += 1
    K.prim("cube", "bk", K.pbr("shf", (.05, .03, .025), .95), None, loc=(0, .8, -3), scale=(1.2, .05, 7), size=2)
    pp = K.pbr("ppe", (.75, .77, .80), .2, 1., bump=.3, bscale=30, col2=(.40, .42, .46), cscale=8)
    D = K.empty("dr")
    K.prim("cylinder", "p0", pp, D, loc=(0, .10, 6.0), radius=.075, depth=12., vertices=28)
    for k in range(12):
        K.prim("cylinder", "p1", pp, D, loc=(0, .10, .8 + k), radius=.105, depth=.16, vertices=28)
    gd = K.pbr("bit", (1, .66, .16), .2, 1.)
    B = K.empty("bi", (0, .10, 0), D)
    for k in range(3):                                                                # the three toothed cones of an oil drill
        E = K.empty("bc", (0, 0, -.10), B)
        E.rotation_euler = (0, 0, 2 * PI * k / 3)
        F = K.empty("bf", (.055, 0, 0), E)
        F.rotation_euler = (0, 2.5, 0)
        K.prim("cone", "b0", gd, F, radius1=.085, radius2=.025, depth=.14, vertices=30, bevel=.006)
        for j in range(3):
            for g in range(9):
                a = 2 * PI * g / 9 + j * .3
                rr = .080 - .022 * j
                K.prim("cone", "b1", gd, F, loc=(rr * math.cos(a), rr * math.sin(a), -.05 + .045 * j), rot=(0, PI / 2, a), radius1=.012, radius2=.002, depth=.03, vertices=8)
    hot = K.pbr("rgh", (.25, .012, .0), .5, emit=(1, .10, .005), es=1.3, bump=1., bscale=4, col2=(.05, .01, .01), cscale=1.4)
    RG = K.prim("torus", "rg", hot, None, loc=(0, 1.0, -5.55), scale=(1, .9, 1), major_radius=2.3, minor_radius=.42, major_segments=130, minor_segments=26)
    for w in RG.data.vertices:
        w.co *= 1 + .10 * K.fbm(w.co.x * 1.5, w.co.y * 1.5, w.co.z * 2, 4)
    Lg = K.light("POINT", (0, -1.2, -5.0), 0, (1, .32, .06), .5)
    Lc = K.light("AREA", (-1.6, -3, 1), 170, (1, .86, .66), 1., (0, 0, 0))
    b = C.robot()
    HT = helmet(bpy.data.objects["b_head"], (0, .02, .235), 1.10)
    sp = K.pbr("spk", (1, .6, .1), .4, emit=(1, .50, .08), es=6.)
    SP = [(K.prim("ico_sphere", "sp", sp, None, subdivisions=1, radius=.016), r.uniform(0, 6.28), r.uniform(.5, 1.2), r.uniform(0, 1)) for _ in range(26)]
    k1 = T.w(4, len(T.lines[4]["words"]) - 2) - T.w(4) + .2

    def anim(t, lt, u):
        k = ease(seg(lt, .0, k1))
        zz = lerp(1.4, -4.85, k)
        a = max(0, lt - k1)
        D.location.z = zz + .10 * math.exp(-5 * a) * abs(math.sin(18 * a)) * (a > 0)
        B.rotation_euler.z = 14 * min(lt, k1)
        for o, q, s, p in SP:
            h = (lt * 2.6 + p) % 1
            o.location = (.30 * s * h * math.cos(q), .02 - .22 * h, zz - .10 + .35 * h * s - .5 * h * h)
            o.scale = ((1 - h) * (1 if a < .15 else 0) + 1e-3,) * 3
        place(b, .52, -.62, zz + .10 + .03 * math.sin(lt * 5), -.35)
        C.act(t, T.amp(t, "B"), look=(-.4, lerp(-.2, -.6, seg(a, 0, .3))), wide=.3 + .5 * seg(a, 0, .2), brow=.9, tilt=.06 * math.sin(lt * 6), nod=.10, arms=(1.9, .5), blink=lt - .9)
        Lg.data.energy = 210 * k ** 4
        Lc.location.z = zz + 1.6
        g = ease(seg(a, .05, .7))
        cam((lerp(-1.0, .2, ease(u)), lerp(-3.1, -4.9, g), zz + lerp(.9, .8, g)), (.12, 0, zz + lerp(.55, .10, g)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_chalk(S, T):
    """The white line the police draw round a body. The body of a rock."""
    Q.dusk(top=(.02, .03, .10), mid=(.06, .10, .20), low=(.20, .24, .32), sun=None, k=.8)
    K.terrain("gr", K.pbr("asp", (.07, .075, .095), .85, bump=.6, bscale=40, col2=(.11, .115, .14), cscale=2), (30, 30), 100, lambda x, y: .015 * K.fbm(x * 2, y * 2, 3, 4))
    ch = K.pbr("chk", (.97, .97, .92), .95, bump=1., bscale=40, emit=(1, 1, .92), es=.22)
    pts = []
    for i in range(60):
        a = 2 * PI * i / 60
        q = 1.05 * (1 + .20 * K.fbm(math.cos(a) * 1.4 + 2, math.sin(a) * 1.4, 1, 3) + .05 * math.sin(7 * a))
        pts.append((q * math.cos(a), .82 * q * math.sin(a) + .2, .025))
    K.tube("c0", pts + [pts[0]], .026, ch)
    for x, y, r_ in ((-.35, .35, .17), (.38, .05, .12), (.10, .62, .10)):
        K.tube("c1", [(x + r_ * math.cos(a), y + r_ * math.sin(a), .025) for a in np.linspace(0, 2 * PI, 22)], .016, ch)
    r = random.Random(3)
    sm = vapour("vap")
    V_ = [(K.prim("ico_sphere", "vp", sm, None, subdivisions=3, radius=1.), r.uniform(-.7, .7), r.uniform(-.4, .8), r.uniform(0, 1), r.uniform(.7, 1.3)) for _ in range(60)]
    # striped cones, a tape
    og, wh = K.pbr("cno", (1, .28, .02), .4, coat=.4), K.pbr("cnw", (.97, .97, .95), .4)
    for x, y in ((-1.75, -.35), (1.75, -.15), (-1.5, 1.6), (1.5, 1.6)):
        K.prim("cone", "k0", og, None, loc=(x, y, .24), radius1=.15, radius2=.03, depth=.46, vertices=40)
        K.prim("cone", "k1", wh, None, loc=(x, y, .27), radius1=.108, radius2=.074, depth=.12, vertices=40)
        K.prim("cube", "k2", og, None, loc=(x, y, .015), scale=(.19, .19, .015), bevel=.01, size=2)
    z = Q.ziad((.55, 1.5, 0), .10)
    V = Q.Volcano(.7)
    V.R.location, V.R.rotation_euler.z = (-1.5, 2.6, 0), .3
    K.light("SPOT", (-.4, -1.2, 5.2), 900, (1, .92, .78), .15, (0, .3, 0), angle=44)
    K.light("AREA", (3, -3, 3), 160, (.5, .65, 1), 2., (0, .5, .8))
    K.light("AREA", (-3, -3, 2.4), 130, (1, .75, .5), 1.5, (0, 1, 1.))

    def anim(t, lt, u):
        for o, x, y, a, s in V_:
            q = (lt * .28 + a) % 1
            o.location = (x * (1 + .3 * q) + .1 * math.sin(lt + a * 9), y, .1 + 1.9 * q)
            o.scale = (.24 * s * (.4 + q) * min(1, 5 * (1 - q)) + 1e-3,) * 3
        hands(z, HANG, ((.40, -.30, 1.02, .4, .2), (-.40, -.30, 1.02, .4, .2)), ease(seg(lt, .3, .6)))
        K.face(z, brows=.1, lids=-.1, jaw=T.amp(t, "Z"), yaw=-.05, pitch=.10, blink=lt - .8)
        V.pose(t, look=(.4, -.5), smile=-.1, brow=.2, blink=lt - .4)
        cam((lerp(-1.6, .5, ease(u)), lerp(-2.6, -3.5, u), lerp(3.1, 2.1, ease(u))), (.05, .7, lerp(.25, .62, u)), 26, roll=lerp(.13, -.06, u))
        return {}
    return anim


def s_cheat(S, T):
    """There are rules about running away."""
    h, P = Q.jungle(126, n=30, r0=6., **SKY)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    b = Q.burghi(True)
    warm(1., (0, 0, 1.6))

    def anim(t, lt, u):
        Q.sway(P, t)
        w = math.sin(lt * 11)
        place(b, .15, -1.35, .10 * abs(w), .25 * math.sin(lt * 5.5))
        C.act(t, 1.1 * T.amp(t, "B"), look=(0, .3), wide=.3, brow=-1, tilt=.06 * w, arms=(2.2 + .5 * w, 2.2 - .5 * w), blink=lt - 1.)
        J.pose(t, look=(0, -.7), lids=.25, frown=.0, pitch=.20, yaw=.05 * math.sin(lt * 2), arms=(.4, .4), blink=lt - .5)
        cam((lerp(1.4, -.2, ease(u)), lerp(-4.4, -4.0, u), lerp(1.0, 1.5, u)), (.05, 0, 1.70), 27, roll=lerp(-.11, .07, u))
        return {}
    return anim


def s_settle(S, T):
    """The dust comes down on the forest, on the hill, on the sea floor; it becomes a thin dark line; new earth covers it."""
    Q.dusk(top=(.04, .03, .08), mid=(.16, .11, .18), low=(.58, .36, .28), sun=(.5, 1, .22), k=.9)
    A = K.empty("sc")
    E, bd = cliff(w=5.2, top=1.0, line=.70, seed=12, parent=A, depth=.16, back=2.4, th=.03)
    beds = sorted([o for o in E.children], key=lambda o: min(v.co.z for v in o.data.vertices))
    dark = [o for o in beds if "kpg" in o.data.materials[0].name][0]
    ab = beds[beds.index(dark) + 1:]
    gm = K.pbr("tpg", (.20, .24, .12), .9, bump=1., bscale=18, col2=(.30, .30, .16), cscale=2)
    PL = Q.plants([(-1.7, 1.1, .72, .42, "t"), (1.5, 1.3, .72, .46, "t"), (.2, 1.6, .72, .38, "t"), (-.6, .9, .72, .30, "f"), (.95, .8, .72, .28, "f")], 5)
    r = random.Random(6)
    dm = K.pbr("dus", (.10, .085, .10), .95)
    gl = K.pbr("dug", (.80, .85, 1), .15, 1., emit=(.6, .7, 1), es=.6)
    pr = [K.prim("ico_sphere", "q%d" % i, m, None, subdivisions=1, radius=1.) for i, m in enumerate((dm, gl))]
    for o in pr:
        o.hide_render = True
    DU = []
    for i in range(900):
        o = bpy.data.objects.new("du", pr[i % 9 == 0].data)
        bpy.context.scene.collection.objects.link(o)
        s = r.uniform(.006, .014)
        o.scale = (s,) * 3
        DU.append((o, r.uniform(-2.8, 2.8), r.uniform(-.6, 2.6), r.uniform(0, 1), r.uniform(.8, 1.25)))
    warm(1., (0, 0, .9))
    z1 = max(v.co.z for v in dark.data.vertices)

    def anim(t, lt, u):
        Q.sway(PL, t, .5)
        k = seg(u, .12, .62)                                                          # the line grows
        for x in PL if isinstance(PL, list) else []:
            pass
        dark.scale.z = 1
        dark.location.z = -.035 * (1 - k)
        for i, o in enumerate(ab):                                                    # new beds arrive on top at the end
            q = ease(seg(u, .66 + .10 * i, .80 + .10 * i))
            o.location.z = 0
            o.scale = (1, 1, 1) if q > 0 else (1, 1, 1)
            o.location.z = -(.30 + .3 * i) * (1 - q)
            o.location.y = .05 * (1 - q)
        for o, x, y, p, s in DU:
            q = (lt * .42 * s + p) % 1
            o.location = (x + .06 * math.sin(lt * 3 + p * 20), y, 3.2 - 2.5 * q)
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.6, -2.5, ease(u)), lerp(1.5, 1.0, u)), (lerp(.1, .15, u), .1, lerp(1.35, .80, ease(u))), 27, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_which(S, T):
    """A slow turn of the head. A slow turn of the stomach."""
    h, P = Q.jungle(128, n=28, r0=6., **SKY)
    b = Q.burghi(True)
    warm(.95, (0, 0, 1.3))

    def anim(t, lt, u):
        Q.sway(P, t, .5)
        k = ease(seg(lt, .1, 1.0))
        place(b, 0, 0, 0, lerp(-1.3, .10, k))
        C.act(t, T.amp(t, "B"), look=(lerp(-.8, .1, k), 0), wide=.3 * k, brow=lerp(.2, -.3, k), yaw=lerp(-.4, 0, k), tilt=.05, arms=(.3, lerp(.3, 1.4, k)), blink=lt - .5)
        cam((lerp(.6, -.05, ease(u)), lerp(-2.4, -1.65, ease(u)), lerp(1.2, 1.32, u)), (.0, 0, 1.24), 31, roll=lerp(.05, -.02, u))
        return {}
    return anim


def s_spoon(S, T):
    """Exhibit number one: a spoon."""
    h, P = Q.jungle(129, n=26, r0=6., **SKY)
    z = Q.ziad((0, 0, 0), .05)
    sv = K.pbr("spn", (.86, .88, .92), .12, 1.)
    U = K.empty("spo")
    K.tube("u0", [(0, 0, -.30), (0, .01, -.12), (0, 0, 0)], .013, sv, U)
    K.prim("uv_sphere", "u1", sv, U, loc=(0, 0, .06), scale=(.052, .018, .072), segments=32, ring_count=20)
    K.prim("ico_sphere", "u2", K.pbr("pwd", (.012, .010, .014), .9, bump=1., bscale=40), U, loc=(0, -.012, .045), scale=(.034, .024, .034), subdivisions=4)
    b = Q.burghi(True)
    warm(.95, (0, 0, 1.5))
    e = T.we(9) - T.w(9) + .4

    def anim(t, lt, u):
        Q.sway(P, t, .5)
        k = ease(seg(lt, .15, .5))
        hands(z, HANG, ((.24, -.40, 1.40, .1, .8), HANG[1]), k)
        U.location, U.rotation_euler = (.235, -.55, lerp(.9, 1.60, k)), (0, .12 + .02 * math.sin(lt * 2), 0)
        K.face(z, brows=-.1, lids=-.40, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.02, blink=lt - e - .4)
        g = ease(seg(lt, e + .15, e + .9))
        place(b, -.75, .55, 0, .3)
        C.act(t, 0, look=(lerp(.8, .5, g), lerp(.1, -.7, g)), wide=lerp(.2, 1., g), brow=lerp(-.2, 1, g), nod=.16 * g, blink=lt - e - .9)
        cam((lerp(.8, -.10, ease(u)), lerp(-2.2, -1.85, u), lerp(1.35, 1.50, u)), (-.08, 0, 1.45), 29, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_ate(S, T):
    """Round and round and round."""
    h, P = Q.jungle(130, n=36, r0=6., **SKY)
    b = Q.burghi(True)
    z = Q.ziad((0, .35, 0), 0)
    V = Q.Volcano(.8)
    V.R.location, V.R.rotation_euler.z = (2.1, 1.7, 0), -.3
    B = [Q.baby((x, 1.9, 0), 0, 1.) for x in (-2.1, -1.5)]
    du = K.pbr("dkp", (.05, .045, .06), .95)
    r = random.Random(2)
    D = [(K.prim("ico_sphere", "du", du, None, subdivisions=2, radius=1.), i / 26, r.uniform(.6, 1.3), r.uniform(-.1, .1)) for i in range(26)]
    warm(1.05, (0, 0, 1.2))
    W = 5.2
    pos = lambda q: (1.12 * math.sin(q * W), .30 - .95 * math.cos(q * W))

    def anim(t, lt, u):
        Q.sway(P, t)
        x, y = pos(lt)
        place(b, x, y, .06 * abs(math.sin(lt * 14)), lt * W + PI / 2)
        bpy.data.objects["wheel"].rotation_euler.x = lt * 30
        C.act(t, 1.2 * T.amp(t, "B"), look=(0, .3), wide=1., brow=1, tilt=-.14, nod=-.05, arms=(2.6 + .4 * math.sin(lt * 22), 2.6 - .4 * math.sin(lt * 22)), blink=9)
        hands(z, HANG, ((.28, -.12, 1.74, .4, .8), HANG[1]), ease(seg(lt, .4, .7)))
        K.face(z, brows=-.1, lids=-.5, jaw=0, yaw=.45 * math.sin(lt * W - .5), pitch=.05, blink=lt - .3)
        V.pose(t, look=(-.8 + .3 * math.sin(lt * W), 0), wide=.7, brow=.8, smile=.3, blink=lt - .7)
        for o, a, s, j in D:                                                          # black puffs from his mouth
            q = (lt * 1.1 + a) % 1
            px, py = pos(max(0, lt - q / 1.1))
            o.location = (px + j, py - .05, 1.35 + .7 * q)
            o.scale = (.075 * s * (.4 + q) * min(1, 4 * (1 - q)) * (1 if lt > q / 1.1 else 0) + 1e-4,) * 3
        cam((lerp(-1.1, .5, ease(u)), lerp(-4.2, -3.7, u), lerp(1.2, 1.9, u)), (.05, .2, 1.18), 26, roll=lerp(.13, -.09, u))
        return {}
    return anim
