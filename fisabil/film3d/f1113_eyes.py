"""FILM 11, scene 13: the night of a thousand eyes. A stakeout, a shrub with a cap, and a culprit who is far too sweet.

Lines: 0 B do not talk to me. I am a shrub now | 1 Z a shrub with a cap? | 2 B I told you not to talk to me! | 3 B there! Two eyes! No... a hundred eyes! | (silence) 4 Z this is the accused | 5 B this one?! But he is... so sweet! | 6 Z a hungry deer. And a bud is candy to him |
7 B you sweet thing! You are eating the children of Mister Pando! | 8 Z he does not know that. And near people he perhaps feels safe | 9 B their old ones die, and their little ones are eaten. So what is left? | 10 Z that is what frightens the scientists | 11 B no! Not in my form!
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f1112_kids import lantern
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(4, 6, "Utah State University"), (8, 8, "Rogers & McAvoy 2018, PLOS ONE")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bush)), dict(t0=w(1) - .3, f=live(s_cap)), dict(t0=w(2) - .3, f=live(s_hush)), dict(t0=w(3) - .3, f=live(s_eyes)), dict(t0=T.we(3) + .3, f=live(s_accused)), dict(t0=w(5) - .3, f=live(s_sweet)),
            dict(t0=w(6) - .3, f=live(s_candy)), dict(t0=w(7) - .3, f=live(s_scold)), dict(t0=w(8) - .3, f=live(s_safe)), dict(t0=w(9) - .3, f=live(s_left)), dict(t0=w(10) - .3, f=live(s_fear)), dict(t0=w(11) - .3, f=live(s_no))]


def night(seed=1, xs=(-3.4, -2.4, -1.3, 1.3, 2.4, 3.4), y=1.8, sunx=1, far=130, fill=110):
    G.light("night", sunx)
    G.ground("dusk")
    G.rows(seed, xs, y, far)
    G.tint((.12, .28, .06), (.26, .42, .10), .05)
    if fill:
        K.light("AREA", (1.4 * sunx, -3.6, 3.2), fill, (.62, 1., .88), 1.8, (0, .3, .9)).visible_glossy = False


def bush(b, n=330, r=.075):
    """Burghi dressed as a shrub: leaves all round the body and on the cap, twigs like horns. Returns f(t)."""
    B, H = bpy.data.objects["b_body"], bpy.data.objects["b_head"]
    q = random.Random(4)
    P = []
    while len(P) < n:
        a, z = q.uniform(0, 2 * PI), q.uniform(-.42, .46)
        R = .47 + .10 * math.sin(a * 3 + z * 5) - .30 * max(0, z - .1)
        P.append((R * math.cos(a), R * math.sin(a), z))
    F1 = G.Flutter(P, r, 3, (.13, .30, .05), (.28, .46, .08), .05)
    F1.o.parent = B
    P = []
    while len(P) < 90:
        a, z = q.uniform(0, 2 * PI), q.uniform(.44, .74)
        R = .40 - .62 * (z - .44)
        P.append((R * math.cos(a), R * math.sin(a), z))
    F2 = G.Flutter(P, r * .9, 5, (.13, .30, .05), (.28, .46, .08), .05)
    F2.o.parent = H
    tw = K.pbr("twg", (.42, .36, .27), .9)
    for s in (-1, 1):
        K.tube("tw", [(s * .20, 0, .42), (s * .36, 0, .66), (s * .34, -.03, .88)], .018, tw, H, [1.3, 1, .4])
        K.tube("tw", [(s * .34, 0, .62), (s * .50, .02, .74)], .012, tw, H, [1.2, .4])
    return lambda t, amp=.18: (F1.set(t, amp), F2.set(t, amp))


def s_bush(S, T):
    """Do not talk to me. I am a shrub now. A row of shrubs in moonlight, all alike; the third from the left opens two eyes and creeps a hand's breadth forward on one wheel."""
    night(3)
    q = random.Random(6)
    for k, (x, y) in enumerate(((-1.75, .35), (-.95, .5), (.95, .35), (1.8, .55), (-2.6, .7))):
        P = []
        for _ in range(330):
            a, e = q.uniform(0, 2 * PI), q.random()
            R = .50 * math.sin(PI * (.18 + .75 * e)) ** .6 * (1 + .12 * math.sin(3 * a + k))
            P.append((x + R * math.cos(a), y + R * math.sin(a), .14 + 1.35 * e))
        G.Flutter(P, .075, k + 9, (.13, .30, .05), (.28, .46, .08), .05).set(k, .1)
        K.tube("tw", [(x, y, 0), (x + .02, y, .8)], .05, K.pbr("twg", (.42, .36, .27), .9), None)
    b = G.burghi()
    f = bush(b)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        f(t, .10 + .3 * s)
        place(b, .02 * math.sin(lt * 9), lerp(.40, -.25, u), 0, .1 * math.sin(lt * 2))
        C.act(t, s, look=(.8 * math.sin(lt * 2.2), .0), wide=.5, brow=-.4, nod=.03, arms=(.7, .7), blink=0 if lt < .35 else lt - 1.9)
        cam((lerp(1.2, -.6, ease(u)), lerp(-3.6, -2.8, u), lerp(1.7, 1.3, u)), (0, 0, lerp(1.0, 1.16, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_cap(S, T):
    """A shrub with a cap? Ziad under a checked blanket, steaming cup in hand, lifts one brow and points up at the visor that sits on the shrub."""
    night(9, (-3.4, -2.4, 2.5, 3.5), 1.8, -1)
    b = G.burghi()
    f = bush(b, 300)
    z = G.ziad((-.52, .12, 0), .40)
    K.tube("bla", [(-.52 + .24 * math.cos(a), .12 + .20 * math.sin(a), 1.10 - .04 * abs(math.cos(a))) for a in np.linspace(.2, PI - .2, 20)], .09, K.pbr("bla", (.80, .24, .04), .95, bump=1.2, bscale=40, col2=(.94, .62, .14), cscale=12), None)
    CU = K.empty("cu", (0, 0, 0))
    V.lathe("cu", [(0, 0), (.04, 0), (.052, .09), (.045, .09), (.035, .012), (0, .012)], K.pbr("cre", G.CREAM, .4), CU, n=36)
    LN = lantern(20)
    LN.location = (-.95, -.35, .32)

    def anim(t, lt, u):
        f(t)
        place(b, .38, -.05, 0, -.35)
        C.act(t, 0, look=(-.7, .1), wide=.2, brow=-.6, arms=(.7, .7), blink=lt - .9)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((.52, -.14, 1.50, .3, .1), (-.10, -.32, 1.16, .3, .1)), k)
        CU.location = (-.64, -.24, 1.16)
        K.face(z, brows=lerp(0, .9, k), lids=.12, jaw=T.amp(t, "Z"), yaw=.45, pitch=-.02, blink=lt - .7)
        S3.wear(z)
        cam((lerp(-.8, .3, ease(u)), lerp(-2.6, -2.2, u), lerp(1.35, 1.5, u)), (0, 0, lerp(1.32, 1.42, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_hush(S, T):
    """I told you not to talk to me! The shrub spins round to us, shakes; all its leaves stand on end; a snail on the cap pulls in its horns."""
    night(15, (-3.4, -2.4, -1.4, 1.4, 2.4, 3.4), 1.8)
    b = G.burghi()
    f = bush(b, 300)
    H = bpy.data.objects["b_head"]
    SN = K.empty("sna", (.08, -.14, .665), H)
    sk = K.pbr("snk", (.80, .56, .26), .4, coat=.5)
    K.tube("sn", [(-.10, 0, .0), (0, 0, .012), (.10, 0, .02), (.125, 0, .07)], .024, sk, SN, [.5, 1.1, 1., .9])
    K.tube("sn", [(.052 * (1 - i / 46) * math.cos(i * .42) - .015, -.012 - .0004 * i, .065 + .052 * (1 - i / 46) * math.sin(i * .42)) for i in range(40)], .019, K.pbr("snh", (.66, .20, .03), .35, coat=.6), SN)
    HR = K.empty("snr", (.125, 0, .08), SN)
    for s in (-1, 1):
        K.tube("sn", [(0, s * .010, 0), (.015, s * .022, .055)], .006, sk, HR)
        K.prim("ico_sphere", "sn", G.BLACK(), HR, loc=(.015, s * .022, .060), radius=.010, subdivisions=3)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        f(t, .3 + 1.2 * s)
        k = ease(seg(lt, .0, .3))
        place(b, 0, -.05, .04 * abs(math.sin(lt * 14)) * s, lerp(-1.6, 0, k))
        C.act(t, s, look=(0, 0), wide=.9, brow=-1., tilt=.05 * math.sin(lt * 19), arms=(1.5 + .5 * s, 1.5 + .5 * s), blink=lt - 1.5, shake=.8)
        HR.scale = (1, 1, lerp(1, .15, seg(lt, .35, .45)))
        cam((lerp(-.6, .2, ease(u)), lerp(-2.6, -1.9, u), lerp(1.3, 1.5, u)), (0, 0, lerp(1.36, 1.46, u)), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def glow(E, s=.075, r=(.042, .02, .036)):
    m = K.pbr("gey", (.8, 1., .35), .4, emit=(.75, 1., .22), es=4.)
    for k in (-1, 1):
        K.prim("ico_sphere", "ge", m, E, loc=(k * s, 0, 0), scale=r, subdivisions=3)


def s_eyes(S, T):
    """There! Two eyes! No... a hundred eyes! Over his shoulder into the black: one pair of green lights opens between the trunks; then the whole wood is full of them; they blink at different times."""
    night(21, (-3.4, -2.2, -1.1, 1.0, 2.3, 3.5), 2.4, 1, 130, 60)
    b = G.burghi()
    f = bush(b, 300)
    q = random.Random(9)
    E = [K.empty("ge", (.42, 3.0, 1.32))]
    while len(E) < 52:
        x, y, z = q.uniform(-5.5, 5.5), q.uniform(2.9, 11), q.uniform(.85, 1.55)
        if all((x - o.location.x) ** 2 + (z - o.location.z) ** 2 > .09 + .01 * y for o in E):
            E.append(K.empty("ge", (x, y, z)))
    for o in E:
        glow(o)
    PH = [q.uniform(0, 5) for _ in E]
    d = T.we(3) - T.w(3) + .6
    t2 = d * .56

    def anim(t, lt, u):
        s = T.amp(t, "B")
        f(t, .2 + .5 * s)
        j = seg(lt, t2, t2 + .2)
        place(b, -.75, .15, .10 * math.sin(PI * j), PI - .75 + .35 * j)
        C.act(t, s, look=(.4, .1), wide=1., brow=.6, yaw=.35, arms=(2.4, 1.2), blink=lt - 1.2, shake=.6 * j)
        for i, o in enumerate(E):
            a = seg(lt, .35, .5) if i == 0 else seg(lt, t2 + .012 * i, t2 + .012 * i + .10)
            o.scale = (1, 1, max(.001, a * (0 if (lt * .7 + PH[i]) % 1.9 > 1.82 else 1)))
        cam((lerp(-.2, .35, ease(u)), lerp(-2.2, -3.1, ease(u)), lerp(1.5, 1.75, u)), (lerp(.05, .1, u), 2, lerp(1.35, 1.30, u)), lerp(24, 20, ease(u)), roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_accused(S, T):
    """(silence) The lantern goes up. Ziad: this is the accused. In the light stands a deer with spoon ears and huge eyes, a sprig in its mouth, chews, stops chewing, looks into the camera; behind it five more, the same look."""
    night(27, (-3.6, -2.7, 2.8, 3.7), 2.6, -1, 130, 70)
    D = G.Deer((.35, .10, 0), .15, 1.0, True)
    B_ = [G.Deer((x, y, 0), a, .92, i % 2 == 0) for i, (x, y, a) in enumerate(((-.62, 1.5, .1), (1.35, 1.3, -.3), (-1.7, 1.9, .3), (2.2, 2.0, -.4)))]
    for x, y, h in ((.0, -.55, .10), (.25, -.62, .07), (.55, -.50, .12), (.75, -.6, .08), (-.2, -.45, .09)):
        K.prim("cylinder", "st", K.pbr("shs", (.42, .50, .10), .6, sss=.2), None, loc=(x, y, h / 2), radius=.014, depth=h, vertices=14)
    z = G.ziad((-.95, -.10, 0), .75)
    LN = lantern(10)
    BL = K.light("AREA", (-.4, -2.6, 2.2), 0, (1, .76, .44), 1., (.4, 0, 1.0))
    BL.visible_glossy = False
    tl = .55

    def anim(t, lt, u):
        k = ease(seg(lt, tl - .15, tl + .10))
        BL.data.energy = 130 * k
        hands(z, HANG, ((.38, -.30, lerp(1.0, 1.62, k), .3, .1), (-.32, -.12, 1.0, .1, .6)), 1)
        LN.location = (z.location.x + .38, -.42, lerp(.98, 1.60, k))
        LN.rotation_euler.y = .3 * math.sin(lt * 8) * math.exp(-lt * 1.2)
        [L for L in LN.children if L.type == "LIGHT"][0].data.energy = lerp(3, 24, k)
        st = lt > tl + .45
        D.pose(t, look=(-.1, 0) if st else (.5, -.4), wide=.7 if st else .1, chew=0 if st else 1, ears=1. if st else .2, sprig=True, nod=.05, blink=lt - tl - 1.1)
        for i, o in enumerate(B_):
            o.pose(t + i, look=(0, 0), wide=.6 * k, ears=k, blink=lt - tl - .8 - .3 * i)
        K.face(z, brows=.2, lids=.10, jaw=T.amp(t, "Z"), yaw=lerp(.45, .0, ease(seg(lt, tl + .7, tl + 1.1))), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(1.1, -.35, ease(u)), lerp(-3.2, -2.7, u), lerp(1.0, 1.4, u)), (lerp(.10, -.12, u), 0, lerp(1.15, 1.22, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_sweet(S, T):
    """This one?! But he is... so sweet! Face to face: the deer pushes its wet nose at Burghi's face; he melts, both claws on his cheeks."""
    night(33, (-3.4, -2.4, 2.4, 3.4), 2.0, 1, 130, 60)
    b = G.burghi()
    f = bush(b, 300)
    D = G.Deer((.95, -.05, 0), -1.25, 1.02, True)
    K.light("AREA", (-.4, -2.8, 2.0), 80, (1, .78, .46), 1., (.1, 0, 1.2)).visible_glossy = False
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        f(t)
        k = ease(seg(lt, d * .30, d * .55))
        place(b, -.42 - .03 * k, -.05, 0, lerp(.9, .75, k))
        C.act(t, s, look=(.5, .1), wide=lerp(1., .3, k), brow=lerp(-.7, 1., k), tilt=.20 * k, arms=(lerp(2.4, 2.75, k), lerp(1.3, 2.75, k)), blink=lt - .9)
        D.pose(t, look=(0, 0), wide=.7, neck=.10 + .10 * k, nod=.05 - .15 * k, yaw=.25 * math.sin(lt * 1.6), ears=.7 + .3 * math.sin(lt * 5), blink=lt - 1.0)
        D.E.location.x = lerp(1.15, .90, k)
        cam((lerp(-.7, .5, ease(u)), lerp(-2.7, -2.2, u), lerp(1.6, 1.4, u)), (lerp(.05, .12, u), 0, lerp(1.32, 1.36, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_candy(S, T):
    """A hungry deer. And a bud is candy to him. Before its nose the shoots stand like a sweet shop: on each tip a wrapped striped sweet; its eyes grow; snip, snip, snip, one stalk after the other loses its head."""
    night(39, (-3.4, -2.4, 2.5, 3.5), 2.1, -1, 130, 60)
    D = G.Deer((.75, .45, 0), -.35, 1.05, True)
    z = G.ziad((-1.05, .10, 0), .65)
    K.light("AREA", (-.2, -2.8, 2.0), 95, (1, .80, .48), 1., (.2, 0, .8)).visible_glossy = False
    st = K.pbr("shs", (.42, .50, .10), .6, sss=.2)
    CA = []
    cs = ((.92, .46, .03), (.72, .10, .02), (.04, .42, .26))
    for i, x in enumerate(np.linspace(-.35, 1.05, 8)):
        y, h = -.48 - .10 * math.sin(i * 1.9), .42 + .07 * math.sin(i * 2.7)
        K.prim("cylinder", "st", st, None, loc=(x, y, h / 2), radius=.013, depth=h, vertices=14)
        G.shoot((x, y, 0), h * .8, i)
        E = K.empty("ca", (x, y, h + .05))
        c = cs[i % 3]
        K.prim("ico_sphere", "ca", K.pbr("cy%d" % (i % 3), c, .25, coat=.8), E, scale=(.062, .052, .052), subdivisions=4)
        for k in range(3):
            K.prim("torus", "ca", K.pbr("cre", G.CREAM, .3), E, loc=((k - 1) * .034, 0, 0), rot=(0, PI / 2, 0), major_radius=(.045, .052, .045)[k], minor_radius=.0075, major_segments=30)
        for s in (-1, 1):
            K.prim("cone", "ca", K.pbr("cy%d" % (i % 3), c, .25, coat=.8), E, loc=(s * .092, 0, 0), rot=(0, -s * PI / 2, 0), radius1=.042, radius2=.008, depth=.055, vertices=10)
        CA.append(E)
    d = T.we(6) - T.w(6) + .3
    t0 = d * .55

    def anim(t, lt, u):
        n = (lt - t0) / .11
        for i, E in enumerate(CA):
            k = 7 - i
            E.scale = (1, 1, 1) if n < k else (.0001,) * 3
            E.rotation_euler = (0, .15 * math.sin(lt * 5 + i), .3 * math.sin(lt * 3 + i))
        g = seg(lt, t0, t0 + .88)
        a = ease(seg(lt, t0 - .5, t0))
        D.E.location.x = lerp(.75, .25, g) + .15 * a
        D.pose(t, look=(-.2, -.7), wide=1., neck=.62 * a + .10, nod=.1, chew=float(lt > t0 - .1), mouth=.6 * (lt < t0), ears=.6, blink=lt - .8)
        hands(z, HANG, ((.52, -.26, 1.05, .6, .3), (-.32, -.12, 1.0, .1, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=.40, pitch=.14, blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-1.1, .75, ease(u)), lerp(-3.0, -2.6, u), lerp(1.35, .95, u)), (lerp(-.05, .15, u), 0, lerp(.98, .82, u)), 21, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_scold(S, T):
    """You sweet thing! You are eating the children of Mister Pando! He shakes a claw at it, very stern, voice breaks; the deer listens politely and meanwhile eats the leaves off his costume."""
    night(45, (-3.4, -2.4, 2.4, 3.4), 2.0, 1, 130, 60)
    b = G.burghi()
    f = bush(b, 280)
    D = G.Deer((1.08, .02, 0), -1.20, 1.02, True)
    K.light("AREA", (-.2, -2.8, 2.0), 90, (1, .78, .46), 1., (.1, 0, 1.1)).visible_glossy = False
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        f(t, .2 + .3 * s)
        k = ease(seg(lt, d * .30, d * .42))
        n = ease(seg(lt, d * .45, d * .60))
        place(b, -.35, -.05, .03 * abs(math.sin(lt * 9)) * k, lerp(.7, .55, k))
        C.act(t, s, look=(.5, lerp(.1, -.1, n)), wide=lerp(.4, .8, k), brow=lerp(.8, -.9, k), tilt=lerp(.15, -.05, k), arms=(lerp(2.6, 2.2 + .45 * math.sin(lt * 13), k), lerp(2.6, 1.2, k)), blink=lt - 1.3)
        D.pose(t, look=(0, .2), wide=.6, neck=.12 + .36 * n, nod=-.05, yaw=-.1 * n, chew=float(n > .8), ears=.5 + .5 * math.sin(lt * 4), sprig=n > .9, blink=lt - 1.1)
        cam((lerp(.8, -.7, ease(u)), lerp(-2.9, -2.5, u), lerp(1.35, 1.55, u)), (lerp(.18, .10, u), 0, lerp(1.22, 1.24, u)), 21, roll=lerp(.07, -.06, u))
        return {}
    return anim


def cabin(loc=(0, 0, 0), s=1., rot=0., seed=1):
    """A log cabin with warm windows and a smoking chimney."""
    E = K.empty("cab", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    lg = K.pbr("log", (.36, .17, .055), .8, bump=.6, bscale=9, col2=(.24, .10, .03), cscale=5)
    for i in range(7):
        for y in (-.62, .62):
            K.prim("cylinder", "cb", lg, E, loc=(0, y, .09 + .16 * i), rot=(0, PI / 2, 0), radius=.085, depth=2.1, vertices=20)
        for x in (-.92, .92):
            K.prim("cylinder", "cb", lg, E, loc=(x, 0, .17 + .16 * i), rot=(PI / 2, 0, 0), radius=.085, depth=1.5, vertices=20)
    rf = K.pbr("rof", (.06, .26, .19), .8, bump=.6, bscale=12)
    K.mesh("cb", [(-1.25, -.95, 1.10), (1.25, -.95, 1.10), (1.25, 0, 1.92), (-1.25, 0, 1.92), (1.25, .95, 1.10), (-1.25, .95, 1.10)], [(0, 1, 2, 3), (3, 2, 4, 5)], rf, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .07
    for x in (-.92, .92):
        K.mesh("cb", [(x, -.7, 1.14), (x, .7, 1.14), (x, 0, 1.86)], [(0, 1, 2)], lg, E, smooth=False)
    wm = K.pbr("wwm", (1, .74, .32), .5, emit=(1, .62, .18), es=2.6)
    for x in (-.52, .52):
        K.prim("cube", "cb", wm, E, loc=(x, -.70, .72), scale=(.20, .02, .19), size=2)
        for a, b_ in (((.21, .012, .018), (0, 0)), ((.018, .012, .20), (0, 0))):
            K.prim("cube", "cb", G.WOOD(), E, loc=(x, -.725, .72), scale=a, size=2)
    K.prim("cube", "cb", K.pbr("dor", (.62, .14, .03), .6), E, loc=(0, -.70, .48), scale=(.19, .03, .46), size=2, bevel=.02)
    K.prim("cube", "cb", K.pbr("stc", (.50, .44, .34), .95, bump=1., bscale=8), E, loc=(.62, .25, 1.85), scale=(.13, .13, .42), size=2, bevel=.02)
    L = K.light("POINT", (0, 0, 0), 60 * s, (1, .70, .34), .3)
    L.parent, L.location = E, (0, -1.4, .9)
    return E


def s_safe(S, T):
    """He does not know that. And near people he perhaps feels safe. A log cabin with warm windows; deer lie round it as at home, one uses the bench, one has laundry on its antlers; Ziad strokes one between the ears."""
    night(51, (-4.2, -3.4, 3.2, 4.2), 2.6, -1, 130, 70)
    cabin((.85, 2.2, 0), 1.0, -.18)
    SM = S3.puff(40, 3, .16)
    D = G.Deer((.32, -.05, 0), -.75, .98, True)
    R = [G.Deer((x, y, -.52), a, .92, i % 2 == 0) for i, (x, y, a) in enumerate(((1.45, .35, .5), (-1.55, .95, -.4), (2.4, .7, -.3)))]
    for o in R:
        for A in o.legs:
            A.scale = (.001,) * 3
    SO = K.empty("so", (.27, .02, .56), D.H)
    K.tube("so", [(0, 0, 0), (0, -.01, -.16), (0, -.07, -.21), (0, -.13, -.21)], .040, K.pbr("sok", (.86, .30, .05), .95, bump=1., bscale=40, col2=(.94, .74, .30), cscale=9), SO, [1, 1, 1.1, .8])
    z = G.ziad((-.42, .05, 0), .55)
    K.light("AREA", (-.8, -2.9, 2.2), 75, (1, .80, .50), 1., (0, 0, 1.1)).visible_glossy = False
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        SM((1.5, 2.45, 2.35), (lt * .35) % 1, .7)
        k = ease(seg(lt, .1, .5))
        D.pose(t, look=(-.4, .3), wide=.1, neck=.15, nod=.08 + .06 * math.sin(lt * 5), yaw=-.2, ears=.2, blink=0 if lt % 2.2 < .9 else 9)
        for i, o in enumerate(R):
            o.pose(t + i, look=(.2, 0), wide=-.1, neck=.12, ears=.3 * math.sin(lt * 2 + i), chew=1, blink=lt - 1.2 - .5 * i)
        bpy.context.view_layer.update()
        p = D.H.matrix_world @ Vector((0, -.02, .16)) - z.location
        hands(z, HANG, ((p.x - .02, p.y, p.z + .03 + .025 * math.sin(lt * 5), .5, .2), (-.32, -.12, 1.0, .1, .6)), k)
        SO.rotation_euler.y = .3 * math.sin(lt * 4)
        q = ease(seg(lt, d * .40, d * .55))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(.40, .05, q), pitch=lerp(.12, .0, q), blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(-1.2, .8, ease(u)), lerp(-2.7, -3.7, u), lerp(1.45, 1.6, u)), (lerp(-.1, .25, u), 0, lerp(1.20, 1.18, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_left(S, T):
    """Their old ones die, and their little ones are eaten. So what is left? In a clearing trunk after trunk leans, falls, sinks away in dust; the shoots between them go out one by one; at the end nothing stands but him, and the moonlit empty ground."""
    G.light("night", -1)
    G.ground("dusk")
    K.light("AREA", (-1.4, -3.6, 3.4), 170, (.70, 1., .88), 1.8, (0, .3, .8)).visible_glossy = False
    b = G.burghi()
    TR = []
    for i, (x, y, h) in enumerate(((-2.3, 1.0, 6), (-1.35, 1.6, 6.5), (1.3, 1.5, 6.4), (2.2, .9, 6), (-.45, 2.2, 7), (.55, 2.4, 6.6), (-3.2, 2.2, 6.5), (3.2, 2.2, 6.3))):
        old = set(bpy.data.objects)
        G.aspens([(0, 0, 0, h)], True, i + 3, .9)
        E = K.empty("fa", (x, y, 0))
        for o in set(bpy.data.objects) - old - {E}:
            o.parent = E
        TR.append((E, i))
    G.tint((.12, .28, .06), (.26, .42, .10), .05)
    q = random.Random(5)
    SH = [G.shoot((q.choice((-1, 1)) * q.uniform(.5, 2.3), q.uniform(-.7, .6), 0), q.uniform(.3, .5), i)[0] for i in range(14)]
    PF = [S3.puff(26, 5 + i, .12) for i in range(4)]
    d = T.we(9) - T.w(9) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        for E, i in TR:
            t0 = .25 + d * .085 * i
            g = seg(lt, t0, t0 + .75) ** 2.2
            sd = -1 if E.location.x < 0 else 1
            E.rotation_euler = (-.55 * g, sd * 1.35 * g, 0)
            E.location.z = -1.6 * ease(seg(lt, t0 + .75, t0 + 1.5))
            if i < 4:
                PF[i]((E.location.x + sd * 1.6, E.location.y + .5, .1), seg(lt, t0 + .68, t0 + 1.7), .9)
        for i, E in enumerate(SH):
            E.scale = (max(.0001, 1 - seg(lt, d * (.42 + .025 * i), d * (.42 + .025 * i) + .12)),) * 3
        k = ease(seg(lt, d * .70, d * .82))
        place(b, 0, -.05, 0, lerp(.8 * math.sin(lt * 1.9), 0, k))
        C.act(t, s, look=(lerp(.7 * math.sin(lt * 1.9), 0, k), .1), wide=.9, brow=-1., tilt=.10 * k, nod=.04, arms=(lerp(1.5, 2.0, k), lerp(1.5, 2.0, k)), blink=lt - 1.8)
        cam((lerp(-.7, .4, ease(u)), lerp(-3.0, -4.6, ease(u)), lerp(1.3, 2.0, u)), (0, .2, lerp(1.25, .95, u)), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_fear(S, T):
    """That is what frightens the scientists. Ziad stands with the lantern before the old trunk, quite near; the eyes in the bark behind him look down, worried, at the last bitten stump."""
    night(57, (-3.4, -2.4, 2.4, 3.4), 2.2, 1, 130, 60)
    G.aspens([(.52, .70, 0, 11.5)], False, 3, 1.2)
    ey = Z5.eyes(K.empty("te", (.52, .37, 1.78)), .095, .105, 0, 0)
    li = K.pbr("asb2", (.70, .64, .48), .85, bump=.6, bscale=16)
    for s in (-1, 1):
        K.tube("br", [(.52 + s * .04, .32, 1.955), (.52 + s * .12, .31, 1.93), (.52 + s * .21, .33, 1.87)], .020, li, None, [1, 1.1, .5])
    z = G.ziad((-.22, -.05, 0), .1)
    LN = lantern(15)
    K.light("AREA", (-1.4, -2.6, 1.6), 38, (1, .74, .42), .8, (0, 0, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        hands(z, HANG, ((.30, -.36, 1.16, .3, .1), (-.32, -.10, .98, .1, .6)), 1)
        LN.location = (z.location.x + .30, -.46, 1.12)
        LN.rotation_euler.y = .08 * math.sin(lt * 2.4)
        K.face(z, brows=-.25, lids=.08, jaw=T.amp(t, "Z"), yaw=.05, pitch=.05, blink=lt - .9)
        S3.wear(z)
        Z5.look(ey, -.35, -.75, .095, lt - .5, .1)
        cam((lerp(-.5, .25, ease(u)), lerp(-2.4, -1.9, u), lerp(1.4, 1.5, u)), (lerp(.02, .08, u), 0, lerp(1.46, 1.52, u)), 23, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_no(S, T):
    """No! Not in my form! He tears off the costume, leaves fly; stands wide before the very last little shoot, the stamp like a hammer over his head; behind him the first light."""
    G.light("dusk", 1)
    G.ground("dusk")
    G.rows(63, (-3.4, -2.4, -1.4, 1.4, 2.4, 3.4), 1.9, 130)
    G.tint()
    b = G.burghi()
    E, L = G.shoot((.42, -.30, 0), .55, 4)
    ST = K.empty("st", (0, 0, 0))
    V.lathe("st", [(0, 0), (.13, 0), (.13, .05), (.045, .09), (.035, .22), (.065, .27), (.045, .33), (0, .34)], G.WOOD(), ST, n=40)
    K.prim("cylinder", "st", K.pbr("prt", G.RED, .5), ST, loc=(0, 0, -.012), radius=.128, depth=.024, vertices=40)
    q = random.Random(5)
    J = [(q.uniform(0, 2 * PI), q.uniform(.8, 2.4), q.uniform(.6, 2.6), q.uniform(-.4, .4)) for _ in range(130)]
    F = G.Flutter([(0, 0, 0)] * 130, .075, 5, (.13, .30, .05), (.28, .46, .08), .08)
    t0 = .28

    def anim(t, lt, u):
        s = T.amp(t, "B")
        g = max(0, lt - t0)
        F.P = np.array([((.40 + v * g / (1 + .8 * g)) * math.cos(a), (.40 + v * g / (1 + .8 * g)) * math.sin(a) - .05, max(.10, 1.05 + z0 + (w * g - 1.9 * g * g) * .8)) for a, v, w, z0 in J])
        F.set(t, .3 + 1.2 * math.exp(-g))
        k = ease(seg(lt, t0 - .1, t0 + .15))
        place(b, -.02, -.02, .10 * math.sin(PI * seg(lt, t0 - .1, t0 + .3)), 0)
        C.act(t, s, look=(0, .05), wide=.8, brow=-1., nod=-.05, tilt=.04 * math.sin(lt * 17), arms=(lerp(.6, 2.85, k), lerp(.6, 2.2, k)), blink=lt - 1.1)
        G.hold(b, ST, 1, (0, -.02, .04), (0, .5 + .12 * math.sin(lt * 9), 0))
        G.shiver([(E, L)], t, .8)
        cam((lerp(.8, -.35, ease(u)), lerp(-2.4, -3.2, ease(seg(lt, .1, .9))), lerp(.95, .85, u)), (.04, 0, lerp(1.15, 1.06, u)), 21, roll=lerp(-.09, .06, u))
        return {}
    return anim
