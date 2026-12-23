"""FILM 8, scene 1: an empty tank, a lid that is not quite shut, and a neighbour who saw everything and says nothing.

Lines: 0 B Ziad! the prisoner has escaped! | 1 Z was the tank shut? | 2 B the lid was open. a little | 3 B but the gap is smaller than my head! | 4 Z he needs no door. he has no bones | 5 B and who is he? | 6 Z Inky. an octopus, as big as a basketball |
7 Z this is a true story. New Zealand, 2016 | 8 B and he has a neighbour! you! what did you see? | (1.8 s: all arms up) | 9 Z his neighbour said nothing | 10 B a witness with eight arms... and without words! | 11 B fine. I have eight pairs of cuffs. I will catch him!
The arm of Inky: takes one pair of cuffs from the belt in the last shot.
"""
import math
import random

try:
    import aqua as A
    import bpy
    import cast as C
    import kit as K
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from mathutils.geometry import delaunay_2d_cdt
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_alarm",)
SOURCES = [(2, 2, "NPR"), (4, 4, "National Geographic"), (6, 7, "NPR"), (9, 9, "NPR")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_alarm)), dict(t0=w(1) - .3, f=live(s_shut)), dict(t0=w(2) - .3, f=live(s_lid)), dict(t0=w(3) - .3, f=live(s_gap)), dict(t0=w(4) - .3, f=live(s_bones)), dict(t0=w(5) - .3, f=live(s_who)),
            dict(t0=w(6) - .3, f=live(s_ball)), dict(t0=w(7) - .3, f=live(s_globe)), dict(t0=w(8) - .3, f=live(s_you)), dict(t0=T.we(8) + .15, f=live(s_shrug)), dict(t0=w(9) - .3, f=live(s_silent)), dict(t0=w(10) - .3, f=live(s_words)),
            dict(t0=w(11) - .3, f=live(s_cuffs))]


BLO = dict(col=(.44, .17, .025), dots=(.10, .03, .01), name="bl", cup=(1, .84, .58), eye=(.70, .95, .55), seed=5.)


def s_alarm(S, T):
    """A torch beam finds glass, water, bubbles, and nobody. Then Burghi's whole face arrives."""
    A.hall(.80)
    mv, LD, zt = A.tank(.35, 1.2, 1.35, 1.6, .16)
    b = A.burghi()
    DR = [K.prim("uv_sphere", "dp", K.pbr("wtr", (.85, .97, 1), .03, coat=1.), None, segments=20, ring_count=12, radius=.020) for _ in range(5)]
    K.light("AREA", (-1.6, -3, 1.6), 60, (1, .8, .6), .8, (-.7, -.8, 1.2))
    SP = K.light("SPOT", (-1.0, -2.4, 1.6), 900, (1, .92, .75), .05, (.4, 1.2, 1.1), angle=26, blend=.4)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .0, .55))
        SP.rotation_euler = (Vector((lerp(-1.0, .9, k) + .25 * math.sin(lt * 3), 1.2, 1.2)) - SP.location).to_track_quat("-Z", "Y").to_euler()
        for i, o in enumerate(DR):
            h = (lt * 1.5 + i / 5) % 1
            o.location, o.scale = (1.70 + .012 * i, .62, zt * (1 - h * h) + .03), (.8, .8, 1.5)
        j = ease(seg(lt, .30, .70))
        place(b, lerp(-2.6, -.95, j), -.95, .10 * math.sin(PI * j), lerp(.9, .25, j))
        C.act(t, T.amp(t, "B"), look=(lerp(.8, .1, seg(lt, .7, .9)), .1), wide=1, brow=-1, tilt=.14 * math.sin(lt * 13) * (1 - .6 * u), nod=.05, arms=(2.5 + .3 * math.sin(lt * 19), 2.5 - .3 * math.sin(lt * 19)), blink=lt - 1.3)
        cam((lerp(1.4, -.5, ease(u)), lerp(-3.4, -4.0, u), lerp(1.0, 1.35, u)), (lerp(.4, -.15, ease(u)), .2, lerp(1.25, 1.18, u)), 26, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_shut(S, T):
    """Ziad arrives in his diving suit, one hand on the wet glass."""
    A.hall(1., seed=3)
    mv, LD, zt = A.tank(1.25, 1.0, 1.25, 1.55, .16)
    z = A.ziad((-.35, -.35, 0), .35)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .05, .5))
        hands(z, HANG, ((.52, -.42, lerp(1.0, 1.44, k), .1, .9), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.7, lids=.02, jaw=T.amp(t, "Z"), yaw=lerp(.55, .05, ease(seg(lt, .5, .9))), lean=.06, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-2.2, -.6, ease(u)), lerp(-3.0, -3.5, u), lerp(1.2, 1.5, u)), (.10, 0, lerp(1.36, 1.42, u)), 29, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_lid(S, T):
    """Close on the gap: a hand's width of darkness, drops hanging from it. His claw measures it."""
    A.hall(.9, seed=4)
    mv, LD, zt = A.tank(.0, .7, 1.35, 1.35, .15)
    b = A.burghi()
    dr = K.pbr("wtr", (.85, .97, 1), .03, coat=1.)
    q = random.Random(2)
    D = [(K.prim("uv_sphere", "dp", dr, None, segments=20, ring_count=12, radius=.016), q.uniform(-.2, 1.2), q.random()) for _ in range(14)]

    def anim(t, lt, u):
        mv(t)
        LD.rotation_euler.y = -.15 - .02 * math.sin(lt * 5) * (1 - u)
        for o, x, p in D:
            h = (lt * .9 + p) % 1
            o.location, o.scale = (x, .10, lerp(zt + .02, zt - .8, max(0, h - .35) ** 2 * 2.2)), (.7, .7, 1.4)
        place(b, 1.35, -.62, .55, .55)
        C.act(t, T.amp(t, "B"), look=(-.8, .35), wide=.6, brow=.6, yaw=.25, tilt=-.12, arms=(1.2, 2.15 + .1 * math.sin(lt * 6)), blink=lt - .8)
        cam((lerp(-.9, .7, ease(u)), lerp(-2.5, -3.2, u), lerp(2.35, 1.9, u)), (lerp(.4, .75, u), .3, lerp(1.92, 1.70, u)), 27, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_gap(S, T):
    """He tries it with his own head. The head says no: bonk, bonk."""
    A.hall(1., seed=5)
    mv, LD, zt = A.tank(.0, 1.0, 1.35, 1.0, .20)
    b = A.burghi(hat=False)

    def anim(t, lt, u):
        mv(t)
        q = max(0, math.sin(lt * 8.5)) ** 2 * (lt > .35)
        place(b, lerp(1.02, .80, q), .02, .42, 1.15)
        LD.rotation_euler.y = -.20 - .05 * q
        C.act(t, T.amp(t, "B"), look=(.5, .2), wide=.4 + .6 * q, brow=-.8, nod=.35 * q, tilt=.12 * math.sin(lt * 9), arms=(1.6, 1.6), blink=lt % 1.1 - .7)
        cam((lerp(1.2, -.7, ease(u)), lerp(-3.4, -3.0, u), lerp(1.5, 2.0, u)), (.55, .2, lerp(1.36, 1.42, u)), 27, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_bones(S, T):
    """What happened at midnight: a body that is not in a hurry pours itself through the gap like honey."""
    A.hall(.75, seed=6)
    mv, LD, zt = A.tank(-.45, 1.0, 1.35, 1.25, .15)
    I = Q.Octo(.92)
    dur = max(2.2, T.w(5) - T.w(4))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .0, dur * .9))
        LD.rotation_euler.y = -.15 - .10 * math.sin(PI * min(1, k * 1.15))
        I.R.location = (lerp(.55, 1.32, k), .55, lerp(zt - .60, zt - .72, k))
        sq = math.sin(PI * min(1, max(0, k * 1.1)))
        I.R.scale = (.92 * (1 + .18 * sq), .92, .92 * (1 - .42 * sq))
        ar = {}
        for i in (0, 1, 7, 6):                                                           # over the edge, down the glass, feeling for the floor
            j = (0, 1, 7, 6).index(i)
            g = ease(seg(k, .02 + .06 * j, .5 + .08 * j))
            ar[i] = dict(to=(lerp(.1, .75 + .12 * j, g), -.35 - .16 * j, lerp(.4, -.25 - .28 * (j % 3), g) - .35 * k), via=(.55, -.15, .62), hook=.5, under=(-.3, .6, -.7), out=(.6, -.5, .8))
        for i in (2, 3, 4, 5):
            ar[i] = dict(up=.7 - .5 * k, curl=-.3, floor=False, first=-.3 - .5 * k)
        I.pose(t, look=(.6, -.35), lid=.42, low=.25, tilt=lerp(.9, .5, k), arms=ar, side=-.45 * (1 - k), blink=lt - 1.0)
        cam((lerp(.4, 1.6, ease(u)), lerp(-3.0, -3.5, u), lerp(2.3, 1.7, u)), (lerp(.6, .85, u), .4, lerp(1.72, 1.45, u)), 28, roll=lerp(.05, -.07, u))
        return {}
    return anim


def s_who(S, T):
    """The name plate of the tank is empty: only four holes and a wet print."""
    A.hall(1., seed=8)
    mv, LD, zt = A.tank(-1.35, 1.2, 1.2, 1.5, .15)
    b = A.burghi()
    P = K.empty("plq", (.62, -.35, 0))
    cp = K.pbr("hcp", (1, .50, .16), .25, 1.)
    K.tube("pq", [(0, 0, 0), (0, 0, .95)], .022, cp, P)
    K.prim("cylinder", "pq", cp, P, loc=(0, 0, .02), radius=.17, depth=.04, vertices=50, bevel=.01)
    H = K.empty("pqh", (0, 0, 1.05), P)
    H.rotation_euler = (-.35, 0, 0)
    K.prim("cube", "pq", K.pbr("pqb", (.02, .10, .16), .4, coat=.5), H, scale=(.34, .02, .20), size=2, bevel=.02)
    K.prim("cube", "pq", cp, H, loc=(0, .006, 0), scale=(.365, .018, .225), size=2, bevel=.02)
    for i in range(5):
        a = PI * i / 4
        K.prim("torus", "pq", K.pbr("wtr", (.85, .97, 1), .03, coat=1.), H, loc=(.16 * math.cos(a) * (1 - .1 * i), -.024, -.05 + .11 * math.sin(a)), rot=(PI / 2, 0, 0), major_radius=.034 - .003 * i, minor_radius=.007, major_segments=30)

    def anim(t, lt, u):
        mv(t)
        place(b, lerp(-.25, -.10, u), -.55, 0, .45)
        C.act(t, T.amp(t, "B"), look=(.7, -.15), wide=.5, brow=lerp(.9, -.3, u), tilt=.16, nod=.10, arms=(1.2, 2.0 + .15 * math.sin(lt * 7)), blink=lt - .6)
        cam((lerp(2.0, .7, ease(u)), lerp(-2.6, -3.2, u), lerp(1.0, 1.5, u)), (.20, -.2, lerp(1.08, 1.16, u)), 28, roll=lerp(-.08, .04, u))
        return {}
    return anim


def ball(par=None, r=.24):
    E = K.empty("bsk", (0, 0, 0), par)
    K.prim("ico_sphere", "bk", K.pbr("bkb", (.95, .30, .05), .7, bump=.7, bscale=70, coat=.1), E, subdivisions=6, radius=r)
    dk = K.pbr("bkl", (.02, .015, .02), .6)
    for rot in ((PI / 2, 0, 0), (0, PI / 2, 0), (0, 0, 0)):
        K.prim("torus", "bk", dk, E, rot=rot, major_radius=r * 1.0, minor_radius=r * .022, major_segments=80)
    for s in (-1, 1):
        o = K.prim("torus", "bk", dk, E, loc=(s * r * .92, 0, 0), rot=(0, PI / 2, 0), major_radius=r * .62, minor_radius=r * .022, major_segments=60)
        o.scale = (1, 1, 1)
        for v in o.data.vertices:
            v.co = v.co.normalized() * r * .0 + v.co
    return E


def s_ball(S, T):
    """Ziad spins a basketball on one finger. It opens its eyes, and grows arms."""
    A.hall(.95, seed=9)
    z = A.ziad((-.62, -.15, 0), .25)
    B = ball(None, .25)
    I = Q.Octo(.74)
    nw = len(T.lines[6]["words"])
    a = T.w(6, min(1, nw - 1)) - T.w(6) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, a - .15, a + .25))
        hands(z, HANG, ((.50, -.42, 1.40, .1, .3), (-.36, -.34, 1.06, .1, .6)), ease(seg(lt, 0, .35)))
        K.face(z, brows=.6 + .3 * k, lids=.02, jaw=T.amp(t, "Z"), yaw=.30, pitch=-.02, blink=lt - 1.3)
        S3.wear(z)
        c = Vector((-.02, -.56, 1.72))
        B.location, B.rotation_euler = c + Vector((0, 0, .02 * math.sin(lt * 9))), (.2, .1, lt * 9)
        B.scale = (max(.001, 1 - k),) * 3
        I.R.location = (lerp(-.02, .75, ease(seg(lt, a, a + .5))), -.45, lerp(1.42, .85, ease(seg(lt, a, a + .5))) + .10 * math.sin(lt * 3))
        I.R.scale = (.74 * k + .001,) * 3
        I.pose(t, look=(-.3, .1), wide=.4 * (1 - u), lid=.25, low=.3 * u, tilt=.4, blink=lt - a - .7,
               arms={i: dict(up=.35 * math.sin(lt * 4 + i * .8), curl=.35 * math.sin(lt * 3 + i), first=-.7, floor=False, wave=.8) for i in range(8)})
        cam((lerp(-1.7, .9, ease(u)), lerp(-3.6, -3.9, u), lerp(1.2, 1.6, u)), (.12, 0, lerp(1.52, 1.42, u)), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim


def globe(par=None, r=1.):
    """The Earth of an aquarium: enamel sea, green clay land (New Zealand is where it should be)."""
    E = K.empty("glb", (0, 0, 0), par)
    sea_ = K.pbr("gsea", (.02, .20, .42), .15, coat=1.)
    K.prim("ico_sphere", "g", sea_, E, subdivisions=6, radius=r)
    ld = K.pbr("gld", (.16, .52, .20), .75, bump=.6, bscale=12, col2=(.75, .55, .20), cscale=2.5)

    def patch(lon, lat, P, h=.03):
        """P: outline in degrees round (lon, lat). lon 0 faces -y, east is +x."""
        st = 1.2
        G = [(x * st, y * st) for x in range(-30, 31) for y in range(-30, 31)]
        co, _, fa, *_ = delaunay_2d_cdt([Vector(q) for q in list(P) + G], [], [tuple(range(len(P)))], 1, 1e-5)
        v = []
        for c in co:
            a, b = math.radians(lon + c.x), math.radians(lat + c.y)
            v.append((r * 1.002 * math.cos(b) * math.sin(a), -r * 1.002 * math.cos(b) * math.cos(a), r * 1.002 * math.sin(b)))
        o = K.mesh("gl", v, [tuple(f)[::-1] for f in fa], ld, E, smooth=True)
        md = o.modifiers.new("t", "SOLIDIFY")
        md.thickness, md.offset = h * r, 1
        for f in o.data.polygons:
            if f.normal.dot(f.center) < 0:
                f.flip()
        return o
    return E, patch


def s_globe(S, T):
    """A globe rises out of the water. New Zealand lights up, a tiny aquarium on its east coast, and the year swims past in fish."""
    K.world((.01, .10, .17), 1)
    K.Fog(9, 30, (.01, .16, .26), .9)
    E, patch = globe(None, 1.55)
    E.location = (0, 2.2, .35)
    k2 = 2.5                                                                             # New Zealand, larger than life
    patch(6, 8, [(x * k2, y * k2) for x, y in ((0, 9), (1.2, 7), (1.6, 4), (3.2, 2.5), (6.0, 2), (4.5, -1), (3.4, -3.6), (1.8, -4), (.6, -2.6), (-.6, -1.2), (.8, .6), (1.0, 3.6))])
    patch(-4, -14, [(x * k2, y * k2) for x, y in ((3.4, 3.2), (4.2, 1.6), (2.0, -1.2), (-.4, -4.8), (-4.0, -7.8), (-7.0, -7.0), (-5.6, -4.4), (-2.0, -1.4), (1.2, 2.0))])
    patch(-58, 16, [(0, 14), (5, 16), (8, 8), (13, 2), (15, -6), (11, -16), (4, -14), (-4, -10), (-16, -12), (-22, -8), (-20, 4), (-10, 10), (-6, 14)])           # Australia
    AQ = K.empty("aq", (.40, .72, .72))
    gl = K.pbr("aqg", (.4, .95, 1), .1, emit=(.2, .85, 1), es=3.)
    K.prim("cube", "aq", gl, AQ, loc=(0, 0, .05), scale=(.07, .05, .05), size=2, bevel=.01)
    K.prim("torus", "aq", K.pbr("aqr", (1, .45, .1), .3, emit=(1, .32, .04), es=2.5), AQ, rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.012, major_segments=50)
    am = K.pbr("yrm", (1, .62, .10), .3, .3, emit=(1, .42, .05), es=.35, coat=.6)
    YR = K.empty("yr", (0, .3, 1.95))
    for i, d in enumerate("2016"):
        V.digits(d, am, .52, .06, .012, YR, ((i - 1.5) * .40, 0, 0))
    bb = A.bubbles(70, ((-3.4, 3.4), (-.8, 3.6), (-1.6, 3.4)), 3, (.015, .07), .5)
    sh = A.shoal(10, (0, 4.4, 1.7), (4, .8, 1.1), .7, 5, 1.7)
    z, b = A.ziad((-1.75, -.10, -.35), .5), A.burghi()
    b.scale = (.85,) * 3
    K.light("AREA", (-3, -4, 4), 260, (1, .86, .68), 1.8, (0, .6, .8))
    K.light("AREA", (3.4, -1, 3), 170, (.25, .85, 1), 1.6, (0, 1, .6))
    K.light("AREA", (0, 4, 4), 220, (.4, .9, 1), 1.6, (0, 1, 1))
    nw = len(T.lines[7]["words"])
    a = T.w(7, min(3, nw - 1)) - T.w(7) + .3

    def anim(t, lt, u):
        bb(t)
        sh(t)
        E.rotation_euler = (.10, 0, lerp(-1.1, 0, ease(seg(lt, 0, a * .9))))
        k = ease(seg(lt, a - .2, a + .2))
        AQ.scale = (k * (1 + .12 * math.sin(lt * 7)) + .001,) * 3
        y = ease(seg(lt, a + .2, a + .7))
        YR.location.z, YR.scale = lerp(3.4, 1.78, y), (1, 1, 1)
        hands(z, HANG, ((.50, -.36, 1.40, .1, .6), (-.36, -.34, 1.10, .1, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.02, jaw=T.amp(t, "Z"), yaw=.42, blink=lt - 1.1)
        S3.wear(z)
        place(b, 1.72, .1, -.32 + .05 * math.sin(lt * 2.2), -.6)
        C.act(t, 0, look=(-.8, .3), wide=.8, brow=.4, arms=(1.4, 1.4), blink=lt - .8)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.9, -4.7, u), lerp(.6, 1.2, u)), (0, .6, lerp(.80, 1.02, u)), 26, roll=lerp(.09, -.03, u))
        return {}
    return anim


def neighbours(seed=11, lid=.02):
    A.hall(.95, seed=seed)
    mv, LD, zt = A.tank(.55, 1.1, 1.3, 1.6, lid, .70)
    O = Q.Octo(.80, **BLO)
    O.R.location = (.75, .92, .60)
    return mv, O


def s_you(S, T):
    """The next tank. Somebody brown is reading the ceiling. Burghi's torch goes on, his voice becomes an inspector."""
    mv, O = neighbours()
    b = A.burghi()
    SP = K.light("SPOT", (-1.5, -1.6, 1.2), 0, (1, .94, .80), .05, (.75, .92, 1.0), angle=34, blend=.35)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .85, 1.1))
        SP.data.energy = 700 * k
        j = ease(seg(lt, .3, .75))
        place(b, lerp(-1.75, -1.02, j), -.72, 0, lerp(.1, .85, j))
        C.act(t, T.amp(t, "B"), look=(.6, .0), wide=.3, brow=.95, nod=.10 * j, tilt=-.06, arms=(1.2, lerp(1.2, 1.9, j)), blink=lt - .5)
        O.pose(t, look=(lerp(.7, -.6, ease(seg(lt, .8, 1.0))), lerp(.9, -.1, k)), lid=lerp(.62, .05, k), wide=.6 * k, tilt=.45, blink=lt - 1.6, floor=.02, spread=.8)
        cam((lerp(-2.4, -.6, ease(u)), lerp(-3.0, -3.8, u), lerp(1.1, 1.45, u)), (lerp(-.1, .05, u), .2, lerp(1.10, 1.14, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_shrug(S, T):
    """Eight arms go up at once. Nothing. Never saw anybody. What neighbour?"""
    mv, O = neighbours(11)
    O.R.location = (.55, .80, .66)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .15, .55))
        h = .03 * math.sin(lt * 14) * k
        O.pose(t, look=(lerp(0, .9 * math.sin(lt * 3.2), k), .5 * k), lid=.05, wide=.7, tilt=lerp(.45, .15, k), blink=lt - 1.2, floor=.0,
               arms={i: dict(az=O.AZ[i] * 1., up=1.05 * k, first=lerp(-.45, .25, k) + h, curl=-.10 * k, wave=.3, len=.74, floor=k < .1, side=0) for i in range(8)})
        cam((lerp(-.6, .6, ease(u)), lerp(-3.6, -2.7, ease(u)), lerp(1.2, 1.35, u)), (.55, .6, lerp(1.22, 1.28, u)), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_silent(S, T):
    """Ziad writes it down: nothing. Behind the glass, one eye closes for a moment: a wink."""
    mv, O = neighbours(12)
    O.R.location = (.95, .75, .62)
    z = A.ziad((-.85, -.55, 0), .15)
    nb = K.empty("nb", (0, 0, 0))
    K.prim("cube", "nb", K.pbr("nbp", (.95, .92, .82), .8), nb, scale=(.10, .14, .008), size=2, bevel=.004)
    K.prim("cube", "nb", K.pbr("nbc", A.PINK, .5), nb, loc=(0, 0, -.012), scale=(.108, .148, .008), size=2, bevel=.006)

    def anim(t, lt, u):
        mv(t)
        hands(z, HANG, ((.22, -.42, 1.30, .3, .8), (-.12, -.42, 1.24, .4, .9)), 1)
        K.face(z, brows=-.1, lids=.18, jaw=T.amp(t, "Z"), yaw=lerp(.35, .05, ease(seg(lt, .3, .7))), pitch=lerp(.0, .12, seg(lt, .2, .5)), blink=lt - 1.0)
        S3.wear(z)
        nb.location, nb.rotation_euler = (-.87, -1.02, 1.28), (.75, .0, .2)
        w_ = ease(seg(lt, 1.0, 1.15)) * (1 - ease(seg(lt, 1.5, 1.65)))
        O.pose(t, look=(-.5, .1), lid=.30, low=.2, tilt=.45, spread=.8, floor=.02)
        e, p, up, lo, q = O.E[0]
        up.rotation_euler.x = lerp(up.rotation_euler.x, .22, w_)
        cam((lerp(-1.5, .2, ease(u)), lerp(-3.2, -3.7, u), lerp(1.5, 1.35, u)), (lerp(-.3, .1, u), .1, lerp(1.36, 1.28, u)), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_words(S, T):
    """Nose to glass: an inspector and eight elbows. The witness writes one bubble."""
    mv, O = neighbours(13)
    O.R.location = (.62, .78, .60)
    b = A.burghi()
    BB = K.prim("ico_sphere", "bg", K.pbr("bbt", (.85, .98, 1), .03, coat=1., alpha=.5), None, subdivisions=5, radius=.13)
    nw = len(T.lines[10]["words"])
    a = T.w(10, max(0, nw - 2)) - T.w(10) + .1

    def anim(t, lt, u):
        mv(t)
        place(b, -.55, -.30, .16, .75)
        C.act(t, T.amp(t, "B"), look=(.7, lerp(.0, .7, seg(lt, a, a + 1))), wide=.6, brow=lerp(.7, -.8, seg(lt, a, a + .3)), nod=.10, yaw=.2, arms=(1.3, 1.9), blink=lt - .8)
        k = seg(lt, a - .3, a + .1)
        O.pose(t, look=(-.8, .0), lid=.35, low=.15, tilt=.40, spread=.8, floor=.02, side=-.2, arms={7: dict(to=(-.50, -.42, .75), hook=.6, via=(-.5, -.5, .4)), 0: dict(up=.9, curl=.5, first=.1, floor=False, len=.7)})
        BB.scale = (max(.001, k) * (1 + .06 * math.sin(lt * 9)),) * 3
        BB.location = (.60, .42, 1.10 + .75 * max(0, lt - a) ** 1.3)
        cam((lerp(.4, -.9, ease(u)), lerp(-3.4, -3.0, u), lerp(1.0, 1.4, u)), (.05, .2, lerp(1.14, 1.26, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_cuffs(S, T):
    """Eight pairs of cuffs on one ring, held up like a trophy. Behind him, something orange counts them too, and takes one."""
    A.hall(1., seed=15)
    mv, LD, zt = A.tank(1.7, 1.7, 1.2, 1.5, .16)
    b = A.burghi(cuffs=False)
    RG = K.empty("rg", (0, 0, 0))
    K.prim("torus", "rg", K.pbr("gol", (1, .66, .22), .22, 1.), RG, rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.014, major_segments=50)
    CU = []
    for i in range(8):
        c = A.cuff(None, .062)
        CU.append(c)
    L = Q.loose(None, r=.10, length=2.0)
    dur = T.dur - T.w(11) + .3

    def anim(t, lt, u):
        mv(t)
        place(b, -.10, -.35, 0, lerp(.35, -.10, ease(seg(lt, .1, .5))))
        sh = math.sin(lt * 11) * (1 - seg(lt, .5, dur * .7))
        C.act(t, T.amp(t, "B"), look=(-.2, .2), wide=.2, brow=1, tilt=.10 * math.sin(lt * 4), arms=(1.3, 2.5 + .08 * sh), blink=lt - 1.4)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects["b_hand.%d" % s].matrix_world.translation.copy() for s in (1, -1)), key=lambda v: v.z)
        RG.location = h + Vector((0, -.03, .02))
        g = ease(seg(lt, dur * .42, dur * .66))
        o_ = ease(seg(lt, dur * .72, dur * .98))
        i0 = 7
        for i, c in enumerate(CU):
            a = (i - 3.5) * .40 + .10 * math.sin(lt * 6 + i) * (1 - .5 * u)
            c.location = RG.location + Vector((.13 * math.sin(a), 0, -.13 * math.cos(a))) + Vector((math.sin(a) * .11, -.01 * i, -.11 * math.cos(a)))
            c.rotation_euler = (0, PI / 2 - a, 0)
        tip = CU[i0].location.copy()
        far = Vector((2.6, .5, 2.7))
        to = far.lerp(tip + Vector((.06, 0, 0)), g).lerp(far, o_)
        if o_ > 0:
            CU[i0].location = to + Vector((-.04, 0, -.05))
            CU[i0].rotation_euler = (0, PI / 2 + o_, 0)
        L.set(*Q.reach((2.9, .9, 1.7), (-.4, -.3, .9), to, via=(to.x + .8, .2, to.z + .45), hook=.8, under=(0, 0, -1)))
        L.show(g > 0 and o_ < 1)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.2, -3.9, u), lerp(1.0, 1.5, u)), (lerp(.0, .30, u), 0, lerp(1.20, 1.36, u)), 28, roll=lerp(-.08, .04, u))
        return {}
    return anim
