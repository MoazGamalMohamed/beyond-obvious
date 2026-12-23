"""FILM 12, scene 11: a detective's hour by lamp light. The sand in the envelope.

Lines: 0 Z give me the letter. What is there in the envelope? | 1 B nothing. Only grains of sand | 2 Z and who writes a letter with a hand in the sand? | 3 B someone who lives in the desert! | 4 Z and who wants to collect the rain, and does not flee from it? |
5 B someone who sees it only rarely! | 6 Z and how far is his house from your shop? | 7 B from my shop?! I travelled to the end of the sky! | 8 Z and your customer sleeps under the door
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_give)), dict(t0=w(0, 3) - .3, f=live(s_what)), dict(t0=w(1) - .3, f=live(s_sand)), dict(t0=w(2) - .3, f=live(s_print)), dict(t0=w(3) - .3, f=live(s_desert)), dict(t0=w(4) - .3, f=live(s_collect)),
            dict(t0=w(5) - .3, f=live(s_rare)), dict(t0=w(6) - .3, f=live(s_far)), dict(t0=w(7) - .3, f=live(s_travelled)), dict(t0=w(8) - .3, f=live(s_under))]


def night(k=1., key=(-1.9, -2.6, 2.3)):
    """The ship at night: a warm lamp close by, cool stars outside."""
    K.world((.006, .020, .024), 1)
    G.H_.gradient((0, 62, -45), (330, 130), [(0, (.002, .012, .016)), (.5, (.008, .05, .06)), (1, (.002, .012, .018))], 1.)
    R.stars(320, 7)
    K.light("AREA", key, 78 * k, (1, .66, .32), .9, (0, -.2, 1.1)).visible_glossy = False
    K.light("AREA", (2.6, 1.8, 2.5), 90 * k, (.22, .85, .80), 1.4, (0, 0, 1.1)).visible_glossy = False


def s_give(S, T):
    """Give me the letter. The ship hangs like a lantern among the stars; the canopy glows from inside; we glide in to the two at the round table."""
    night()
    H = R.Ship((0, 0, 0), lamp=150)
    b, z = R.burghi(), R.ziad((-.72, -.40, 0), .75)
    E = R.envelope(None, 1.)
    R.Mini((.05, -.55, .86), .30, False)

    def anim(t, lt, u):
        H.set(t)
        k = ease(seg(lt, .4, .9))
        hands(z, HANG, ((.48, -.36, 1.18, 1.2, .3), (-.38, -.12, 1.0, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.3, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - .9)
        S3.wear(z)
        place(b, .80, -.45, 0, -.65)
        C.act(t, 0, look=(-.6, .1), wide=.3, brow=.3, arms=(lerp(1.2, 2.0, k), 1.2), blink=lt - 1.1)
        R.hold(b, E, -1, (-.05, -.05, .08), (0, .1, -.5))
        c = ease(u)
        cam((lerp(-4.6, -.6, c), lerp(-11.5, -4.0, c), lerp(4.2, 1.7, c)), (0, 0, lerp(2.6, 1.15, c)), 21, roll=lerp(-.08, .03, u))
        return {}
    return anim


def s_what(S, T):
    """What is there in the envelope? He holds it before the lamp: the paper lights up, and inside it a small dark heap slides from corner to corner."""
    night(1.1)
    z = R.ziad((-.15, .25, 0), .1)
    E = K.empty("en2", (0, 0, 0))
    m = K.pbr("lepg", (.92, .60, .22), .9, bump=.3, bscale=40, emit=(1, .52, .14), es=.8)
    K.prim("cube", "en", m, E, scale=(.20, .008, .13), size=2, bevel=.006)
    K.mesh("en", [(-.20, 0, .13), (.20, 0, .13), (.03, .02, .25), (-.03, .02, .25)], [(0, 1, 2, 3)], m, E, smooth=False)
    HP = W.Dots(260, (.24, .10, .02), .0, "hpd")
    q = np.random.default_rng(1)
    a, c = q.uniform(0, 1, 260), q.uniform(0, 1, 260)

    def anim(t, lt, u):
        w = math.sin(lt * 2.6)
        hands(z, HANG, ((.48, -.32, 1.36, .2, .3), (-.36, -.12, 1.02, .2, .5)), 1.)
        K.face(z, brows=.8, lids=.15, jaw=T.amp(t, "Z"), yaw=.18, pitch=.02, blink=lt - 1.3)
        S3.wear(z)
        bpy.context.view_layer.update()
        E.location, E.rotation_euler = z.matrix_world @ Vector((.47, -.50, 1.46)), (0, .32 * w, .15)
        x = -.18 + .36 * a
        h = np.clip(.055 + .30 * w * -x / .18 * .3, .004, .2) * c ** .7
        X = np.stack([x, np.full(260, -.0105), -.118 + h], 1)
        M = np.array(E.rotation_euler.to_matrix())
        HP.set(X @ M.T + np.array(E.location), .0065)
        cam((lerp(.9, .0, ease(u)), lerp(-2.7, -2.1, u), lerp(1.35, 1.5, u)), (.14, 0, 1.47), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_sand(S, T):
    """Nothing. Only grains of sand. He turns the envelope over and shakes it: a golden thread of sand runs down onto the table and grows a cone."""
    night(1.1)
    b = R.burghi()
    E = R.envelope(None, 1.15)
    M = R.Mini((.42, -.62, .74), .42, False)
    M.o.hide_render = True
    K.prim("cylinder", "tb", R.mat("gwt", (.55, .28, .10), .45, coat=.4, bump=.3, bscale=6), M.E, loc=(0, 0, -.01), radius=.44, depth=.05, vertices=90)
    m = K.pbr("sndm", (.80, .46, .13), .95, bump=.6, bscale=120, col2=(.88, .56, .20), cscale=6)
    CO = K.empty("co", (.42, -.62, .755))
    V.lathe("co", [(1.05, 0), (.8, .10), (.5, .27), (.2, .46), (.05, .53), (0, .54)], m, CO, n=70)
    GR = W.Dots(420, (.90, .55, .17), .25, "gr")
    q = np.random.default_rng(3)
    P, N = q.uniform(0, 1, 420), q.normal(0, 1, (420, 2))

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, -.22, .05, 0, .35)
        g = max(0, lt - .35)
        C.act(t, s, look=(.6, -.6), wide=.1, brow=-.3, nod=.10, tilt=.08, arms=(1.1, 2.0), blink=lt - 1.0)
        E.location = (.42, -.62, 1.42)
        E.rotation_euler = (0, PI * ease(seg(lt, .0, .35)) + .10 * math.sin(lt * 22), 0)
        k = (min(1, g / 1.5)) ** .45
        CO.scale = (.001 + .21 * k,) * 3
        top = .755 + .113 * k
        ph = (P + lt * 1.7) % 1
        zz = 1.15 - (1.15 - top) * ph ** 1.6
        GR.set(np.stack([.42 + N[:, 0] * (.006 + .004 * ph), -.62 + N[:, 1] * (.006 + .004 * ph), zz], 1), np.where((g > 0) & (1.7 * lt - ph * 1. > .55), .0055, 0))
        cam((lerp(-.7, .5, ease(u)), lerp(-2.7, -2.2, u), lerp(1.05, 1.25, u)), (.12, -.2, 1.08), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_print(S, T):
    """And who writes a letter with a hand in the sand? Under the magnifying glass: the print of a small round-fingered hand, grains of sand still stuck in it, big as boulders."""
    night(.9, (-1.4, -1.8, 1.6))
    K.prim("cube", "tb", R.mat("gwt", (.55, .28, .10), .45, coat=.4, bump=.3, bscale=6), None, loc=(0, .5, -.06), scale=(3, 2.2, .05), size=2)
    P = K.empty("pp", (0, 0, 0))
    P.rotation_euler = (-PI / 2, 0, .12)
    E = R.envelope(P, 2.6)
    q = np.random.default_rng(4)
    GR = W.Dots(150, (.90, .55, .17), .05, "gr")
    a, r = q.uniform(0, 6.28, 150), np.abs(q.normal(0, .20, 150))
    GR.set(np.stack([r * np.cos(a) * 1.4, r * np.sin(a), np.full(150, .048)], 1), q.uniform(.004, .012, 150))
    LZ = K.empty("lz", (0, 0, 0))
    K.prim("torus", "lz", R.GOLD(), LZ, major_radius=.34, minor_radius=.026, major_segments=100, minor_segments=20)
    g = K.pbr("gls", (.9, 1, .95), .02, coat=1., alpha=.10)
    K.prim("uv_sphere", "lz", g, LZ, scale=(.33, .33, .035), segments=60, ring_count=24).visible_shadow = False
    K.tube("lz", [(.30, -.20, 0), (.62, -.42, .02), (.95, -.62, .05)], .040, R.mat("gwd", (.42, .20, .07), .5, coat=.4), LZ, [.8, 1.2, 1.1])
    HP = [o for o in bpy.data.objects if o.name.split(".")[0] == "hp"]
    HE = [o for o in HP if o.type == "EMPTY"][0]

    def anim(t, lt, u):
        k = ease(seg(u, .05, .6))
        LZ.location = (lerp(.9, .0, k), lerp(-.5, 0, k), .30 + .01 * math.sin(lt * 3))
        n = max(0, 1 - math.hypot(LZ.location.x, LZ.location.y) / .4)
        HE.scale = (.8 * (1 + .75 * n),) * 3
        cam((lerp(.7, -.3, ease(u)), lerp(-1.9, -1.35, u), lerp(1.6, 1.45, u)), (.05, .02, 0), 26, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_desert(S, T):
    """Someone who lives in the desert! The heap of sand on the table spreads, throws up dunes, and out of them pop a stall no bigger than a match box and three cactuses; he presses his visor close to it like a giant."""
    night(1.1)
    b = R.burghi()
    M = R.Mini((.05, -.60, .80), .56)
    CC = [R.cactus((x, y, 0), .07, i)[0] for i, (x, y) in enumerate(((-.32, -.05), (.34, .12), (.24, -.26)))]
    for c in CC:
        c.parent = M.E

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, -.02, .12, 0, .02)
        C.act(t, s, look=(.05, lerp(-.8, -.3, ease(seg(lt, .8, 1.2)))), wide=.8, brow=.9, nod=.12, tilt=.10 * math.sin(lt * 3), arms=(2.0 + .2 * math.sin(lt * 9), 2.0), blink=lt - 1.2)
        k = ease(seg(lt, .0, .5))
        M.o.scale = (lerp(.3, 1, k), lerp(.3, 1, k), lerp(1.8, 1, k))
        g = seg(lt, .45, .75)
        M.S.E.scale = (max(.0001, .105 * (g + .35 * math.sin(PI * g))),) * 3
        for i, c in enumerate(CC):
            g = seg(lt, .65 + .14 * i, .9 + .14 * i)
            x, y, _ = c.location
            c.location.z = M.h(x, y) - .004
            c.scale = (max(.0001, .07 * (g + .4 * math.sin(PI * g))),) * 3
        cam((lerp(.8, -.35, ease(u)), lerp(-2.7, -2.2, u), lerp(1.55, 1.32, u)), (.02, -.3, 1.10), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_collect(S, T):
    """And who wants to collect the rain, and does not flee from it? A cocktail umbrella, turned over with two fingers, set down on the little dunes; one drop falls from the kettle into it and stays: a tiny round lake with the lamp in it."""
    night(1.15, (-1.2, -1.9, 1.9))
    M = R.Mini((0, 0, .80), .56)
    M.S.E.location.x += .22
    M.S.E.location.y += .10
    U = R.Um(1, .20, .22, name="mi")
    PD = R.Pond((-.16, -.16, .80 + M.h(-.16, -.16)), 1, .30, 0., .35)
    z = R.ziad((-.55, .60, 0), .35)
    D = K.prim("uv_sphere", "dr", K.pbr("wtr", (.30, .85, .78), .02, coat=1., alpha=.7, emit=(.1, .5, .45), es=.4), None, segments=40, ring_count=30)
    RG = G.Rings(3, (.6, 1, .9), .8)

    def anim(t, lt, u):
        f = ease(seg(lt, .35, .9))
        hands(z, HANG, ((.44, -.44, 1.24, .4, .2), (-.38, -.12, 1.0, .2, .5)), ease(seg(lt, 0, .35)))
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=.12, pitch=.18, blink=lt - 1.6)
        S3.wear(z)
        U.E.location = (-.16, -.16, lerp(1.42, 1.04, f))
        U.E.rotation_euler = (PI * f, 0, lt * 1.2)
        U.E.scale = (1,) * 3
        U.o.hide_render = lt > 1.05
        for c in U.E.children:
            c.hide_render = lt > 1.05
        PD.E.scale = ((.30 if lt > 1.05 else .0001),) * 3
        h = seg(lt, 1.35, 1.75)
        zt = PD.E.location.z + .03
        D.location = (-.16, -.16, lerp(1.65, zt, h * h))
        D.scale = (.016, .016, .020 + .008 * h) if 0 < h < 1 else (.0001,) * 3
        g = lt - 1.75
        RG.set([((-.16, -.16, zt + .004), .02 + .13 * ((g * 1.1 - .22 * i) % 1), .0025 * max(0, 1 - g * .5), 0) if g > .22 * i else ((0, 0, -9), .001, 0, 0) for i in range(3)])
        cam((lerp(.6, -.35, ease(u)), lerp(-1.9, -1.45, u), lerp(1.7, 1.50, u)), (-.05, 0, lerp(1.06, 1.0, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_rare(S, T):
    """Someone who sees it only rarely! A cloud as small as a cotton ball comes over the little desert, everybody down there holds his breath; it lets go exactly three drops, shrugs, and flies away."""
    night(1.1)
    b = R.burghi()
    M = R.Mini((.02, -.62, .78), .56)
    CL = K.empty("cl", (0, 0, 0))
    m = K.pbr("clw", (.90, .84, .66), .95, sss=.5, emit=(.8, .7, .5), es=.10)
    q = random.Random(2)
    for i in range(16):
        a = i * 2.4
        s = q.uniform(.035, .06)
        K.prim("uv_sphere", "cl", m, CL, loc=(.13 * math.cos(a) * (i / 16) ** .5, .06 * math.sin(a) * (i / 16) ** .5, q.uniform(-.015, .035)), scale=(s, s, s * .85), segments=30, ring_count=20)
    HE = K.empty("he", (0, 0, 0), CL)
    ey = Z5.eyes(HE, .018, .022, -.085, .005)
    DR = [K.prim("uv_sphere", "dr", K.pbr("wtr", (.30, .85, .78), .02, coat=1., alpha=.7, emit=(.1, .5, .45), es=.4), None, segments=24, ring_count=18) for _ in range(3)]
    d = T.we(5) - T.w(5) + .4

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, .0, .12, 0, .02)
        x = lerp(-.62, -.02, ease(seg(lt, 0, d * .34))) + .9 * ease(seg(lt, d * .72, d * 1.05))
        CL.location = (x, -.66, 1.17 + .012 * math.sin(lt * 5) + .14 * ease(seg(lt, d * .72, d)))
        sq = math.sin(PI * seg(lt, d * .62, d * .72))
        CL.scale = (1 + .1 * sq, 1, 1 - .2 * sq)
        Z5.look(ey, .2, -.8 if d * .34 < lt < d * .62 else .2, .018, lt - d * .66, .3)
        for i, o in enumerate(DR):
            g = lt - d * (.38 + .08 * i)
            zz = 1.13 - 1.1 * g * g if g > 0 else 9
            o.location = (-.08 + .06 * i, -.66, zz)
            o.scale = (.010, .010, .014) if .84 < zz < 1.14 else (.0001,) * 3
        C.act(t, s, look=(max(-.8, min(.8, x * 1.6)), -.35), wide=.7, brow=.8, tilt=.12 * x, arms=(2.2, 2.2), blink=lt - .8)
        cam((lerp(-.6, .45, ease(u)), lerp(-2.4, -2.1, u), lerp(1.25, 1.35, u)), (0, -.3, 1.14), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_far(S, T):
    """And how far is his house from your shop? Ziad lays a ruler of string from the tiny shop outwards; the string has no length at all: he pulls it shorter and shorter, two fingers, one, none, and looks at us."""
    night(1.05)
    H = R.Ship((0, .8, 0), lamp=40)
    M = R.Mini((.10, -.55, .80), .52)
    z = R.ziad((-.12, .10, 0), .08)
    PN = [K.empty("pn", (0, 0, 0)) for _ in range(2)]
    for p in PN:
        K.prim("cylinder", "pn", R.GOLD(), p, loc=(0, 0, .05), radius=.004, depth=.10, vertices=14)
        K.prim("uv_sphere", "pn", K.pbr("prt", R.VERM, .4, coat=.6), p, loc=(0, 0, .10), scale=(.017,) * 3, segments=24, ring_count=16)
    ST = K.prim("cylinder", "sg", K.pbr("prt", R.VERM, .4, coat=.6), None, radius=.004, depth=1., vertices=14)
    d = T.we(6) - T.w(6) + .4

    def anim(t, lt, u):
        H.set(t)
        k = ease(seg(lt, .4, d * .8))
        hands(z, HANG, ((.30, -.44, 1.16, .6, .3), (-.30, -.44, 1.16, .6, .3)), ease(seg(lt, 0, .35)))
        K.face(z, brows=lerp(.2, 1., k), lids=.1, jaw=T.amp(t, "Z"), yaw=-.05, pitch=lerp(.18, .0, ease(seg(lt, d * .5, d * .75))), blink=lt - d * .6)
        S3.wear(z)
        a = Vector((.16, -.70, 0))
        c = Vector((lerp(-.30, .145, k), -.72, 0))
        for p, v in zip(PN, (a, c)):
            v.z = .80 + M.h(v.x - .10, v.y + .55) - .01
            p.location = v
        a, c = a + Vector((0, 0, .085)), c + Vector((0, 0, .085))
        ST.location, ST.scale = (a + c) / 2, (1, 1, (a - c).length)
        ST.rotation_euler = (a - c).to_track_quat("Z", "Y").to_euler()
        cam((lerp(-.7, .2, ease(u)), lerp(-2.6, -2.1, u), lerp(1.55, 1.48, u)), (0, -.2, lerp(1.18, 1.30, u)), 23, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_travelled(S, T):
    """From my shop?! I travelled to the end of the sky! All the worlds of the journey circle round his head like a merry-go-round, faster than his eyes can follow."""
    night(1.15)
    b = R.burghi()
    P = [R.ball((0, 0, 0), .15, R.cobalt, name="a1", seg_=70, glow=.5), R.ball((0, 0, 0), .16, R.lavaball, name="a3", seg_=70, glow=.6),
         R.ball((0, 0, 0), .14, lambda c: (*TB.mix((.80, .62, .30), (.95, .84, .55), seg(K.fbm(c.x * 2, c.y * 2, c.z * 5, 3), -.5, .5)), .3), name="a4", seg_=70),
         R.ball((0, 0, 0), .12, lambda c: (.92, .48, .10, .3), name="a5", seg_=60, glow=.5), R.ball((0, 0, 0), .16, lambda c: (*TB.mix((.01, .20, .26), (.04, .50, .52), seg(math.sin(c.z * 9), -1, 1)), .3), name="a6", seg_=70),
         R.ball((0, 0, 0), .15, R.twoface, name="a2", seg_=70, glow=.5)]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, 0, .05 * abs(math.sin(lt * 8)), .08 * math.sin(lt * 5))
        a0 = lt * 2.6 + .5 * lt * lt
        C.act(t, s, look=(.8 * math.sin(a0), .3), wide=.9, brow=-.5, tilt=.12 * math.sin(a0), arms=(2.5 + .3 * math.sin(lt * 9), 2.5 - .3 * math.sin(lt * 9)), blink=lt - 1.3)
        for i, o in enumerate(P):
            a = a0 + i * PI / 3
            o.location = (.86 * math.cos(a), .72 * math.sin(a), 1.62 + .10 * math.sin(a * 2 + i))
            o.rotation_euler.z = t * 2
        cam((lerp(-.7, .4, ease(u)), lerp(-3.7, -3.2, u), lerp(1.1, 1.4, u)), (0, 0, 1.38), 22, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_under(S, T):
    """And your customer sleeps under the door. At home in the desert, night: the shut shop. We sink through its door step, through sand and stones and roots; there is a small round room, and in it something breathes, two shut lids, no more."""
    K.world((.012, .030, .030), 1)
    G.H_.gradient((0, 50, -14), (240, 80), [(0, (.10, .16, .12)), (.18, (.05, .20, .19)), (.5, (.015, .08, .09)), (1, (.004, .025, .03))], 1.)
    R.stars(260, 5)
    R.sand("night", 1, (110, 60), 29.4, n=160)
    R.Stall((0, .55, 0), 0, 18, back=False)
    B = R.Burrow((0, -1.45), (.50, .37))
    TD = R.Toad((0, B.y - .12, B.floor), .92)
    K.light("AREA", (-2.6, -3.4, 2.4), 60, (.45, .95, .85), 1.8, (0, 0, .6)).visible_glossy = False
    K.light("AREA", (-1.0, -3.2, -.7), 15, (1, .66, .30), .9, (0, -.6, -1.45)).visible_glossy = False
    LN = K.light("POINT", (0, -.4, 1.9), 26, (1, .70, .36), .1)
    LN.visible_glossy = False
    d = T.we(8) - T.w(8) + .5

    def anim(t, lt, u):
        TD.pose(t * .45, lids=1., squash=.10 + .05 * math.sin(lt * 2.2))
        k = ease(seg(u, .12, .80))
        cam((lerp(-1.3, .10, ease(u)), lerp(-6.2, -3.3, k), lerp(1.7, -1.25, k)), (0, 0, lerp(1.25, -1.45, k)), lerp(22, 24, k), roll=lerp(-.04, .02, u))
        return {}
    return anim
