"""FILM 11, scene 1: a wood with a brass number on every trunk. A census clerk knocks at 47,000 doors and always gets the same answer.

Lines: 0 B you who live in this tree! what is your name? | (the leaves tremble, one short rustle) | 1 B good. And you, neighbour? | (exactly the same rustle) | 2 B the same name?! and the same voice?! | 3 Z Burghi! what are you doing here? | 4 B I am the census clerk. I count the inhabitants of this wood | 5 Z and how many did you find?
6 B forty-seven thousand inhabitants! | 7 Z that is a large number. So where is the problem? | 8 B that all of them... are one person!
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
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_rush",)
SOURCES = [(6, 6, "Utah State University")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_knock)), dict(t0=T.we(0) + .15, f=live(s_answer)), dict(t0=w(1) - .3, f=live(s_next)), dict(t0=T.we(1) + .15, f=live(s_again)), dict(t0=w(2) - .3, f=live(s_same)), dict(t0=w(3) - .3, f=live(s_friend)),
            dict(t0=w(4) - .3, f=live(s_clerk)), dict(t0=w(5) - .3, f=live(s_howmany)), dict(t0=w(6) - .3, f=live(s_rush)), dict(t0=w(7) - .3, f=live(s_problem)), dict(t0=w(8) - .3, f=live(s_one))]


def knocker(par, loc=(0, 0, 0), s=1.):
    """A brass ring on a door plate. Returns the empty that swings."""
    E = K.empty("kn", loc, par)
    E.scale = (s,) * 3
    K.prim("cylinder", "kn", G.GOLD(), E, rot=(PI / 2, 0, 0), radius=.075, depth=.025, vertices=50, bevel=.008)
    A = K.empty("kr", (0, -.03, .035), E)
    K.prim("torus", "kn", G.GOLD(), A, loc=(0, 0, -.075), rot=(PI / 2, 0, 0), major_radius=.068, minor_radius=.014, major_segments=50)
    return A


def burst(n=60, seed=2):
    """Leaves that let go all at once from a point; move(v, p) with v = seconds since."""
    q = random.Random(seed)
    m = K.pbr("asg", (.95, .56, .03), .55, sss=.3, emit=(1, .46, .01), es=.16, col2=(.98, .74, .10), cscale=5)
    L = [(K.mesh("lb", [(.055 * math.cos(b), .045 * math.sin(b), .008 * math.cos(3 * b)) for b in (0, 1.05, 2.1, 3.14, 4.2, 5.24)], [tuple(range(6))], m, None, smooth=False), q.gauss(0, 1), q.gauss(0, 1), q.random(), q.uniform(2, 6)) for _ in range(n)]

    def mv(v, p):
        for o, x, y, a, w in L:
            f = v - .25 * a
            if f < 0:
                o.location = (0, 0, -30)
                continue
            o.location = (p[0] + .30 * x * min(1, f * 2) + .12 * math.sin(f * w + a * 9), p[1] - .25 - .25 * abs(y) * min(1, f * 2), p[2] + .25 * a - .75 * f - .10 * math.sin(f * w))
            o.rotation_euler = (f * w, f * w * .8, a * 9)
    return mv


def s_knock(S, T):
    """A brass knocker as big as the picture; a claw takes it, knocks; the camera flies back: the door is a tree, number one, and the knocker clerk has a whole wood before him."""
    G.light("gold", -1)
    G.ground()
    P = G.rows(3)
    for i, p in enumerate(P):
        G.number("١٢٣٤٥٦٧"[i], (p[0], p[1] - .32, 1.62))
    KN = knocker(None, (P[3][0], P[3][1] - .36, 1.22), 1.3)
    b = G.burghi()
    mv = G.falling(40, 3)

    def anim(t, lt, u):
        mv(t)
        c = math.sin(lt * 15) if lt < 1.15 else 0
        KN.rotation_euler.x = -.55 * max(0, c)
        s = T.amp(t, "B")
        place(b, P[3][0] - .62, P[3][1] - .75, 0, 2.2 - 1.5 * ease(seg(lt, .7, 1.2)))
        C.act(t, s, look=(.5, .15), wide=.3, brow=.4, yaw=.25, nod=.03, arms=(1.3, 1.75 + .12 * c), blink=lt - 1.5)
        k = ease(seg(u, .10, .62))
        x, y, z = P[3][0], P[3][1] - .4, 1.18
        cam((lerp(x + .30, x + .9, k), lerp(y - .75, y - 4.2, k), lerp(z + .02, 1.55, k)), (lerp(x, x - .15, k), y, lerp(z, 1.32, k)), lerp(34, 23, k), roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_answer(S, T):
    """The answer: up in the crown every leaf shivers, once, like a word; a few let go and fall past us on his visor."""
    G.light("gold", -1)
    G.ground()
    P = G.rows(3, leaves=2.2)
    b = G.burghi()
    BL = burst(90, 5)
    d = 1.6

    def anim(t, lt, u):
        BL(lt - .15, (P[3][0], P[3][1] - .3, 3.9))
        place(b, P[3][0] - .5, P[3][1] - .9, 0, .3)
        C.act(t, 0, look=(.2, .95), wide=.7, brow=.3, nod=-.35, tilt=.06, arms=(1.2, 1.35), blink=lt - .9)
        o = bpy.data.objects.get("asl")
        if o:
            o.location = (.025 * math.sin(lt * 43) * math.exp(-1.2 * lt), 0, .02 * math.sin(lt * 51) * math.exp(-1.2 * lt))
        cam((P[3][0] - 1.2, P[3][1] - 2.3, lerp(.55, .75, u)), (P[3][0] - .10, P[3][1] - .2, lerp(2.15, 1.85, u)), 19, roll=lerp(-.12, -.02, u))
        return {}
    return anim


def s_next(S, T):
    """Good. And you, neighbour? He writes, rolls on to the next door, bows, lifts the visor like a hat."""
    G.light("gold", 1)
    G.ground()
    P = G.rows(8)
    for i, p in enumerate(P):
        G.number(("٨", "٩", "١٠", "١١", "١٢", "١٣", "١٤")[i], (p[0], p[1] - .32, 1.62))
        knocker(None, (p[0], p[1] - .36, 1.22), 1.2)
    b = G.burghi()
    SH = G.sheet(.30, .40)
    mv = G.falling(40, 6)
    d = T.we(1) - T.w(1) + .45

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, .10, d * .55))
        bow = ease(seg(lt, d * .6, d * .8))
        place(b, lerp(P[3][0] - .5, P[4][0] - .55, k), P[4][1] - .85, .03 * abs(math.sin(lt * 12)) * (0 < k < 1), lerp(.8, 1.9, bow))
        b.rotation_euler.x = -.02
        C.act(t, s, look=(.3, lerp(-.5, .2, bow)), wide=.2, brow=.7, yaw=-.4 * bow, nod=.16 * bow, tilt=.05, arms=(1.5, lerp(1.2, 2.4, bow)), blink=lt - .7)
        G.hold(b, SH, -1, rot=(-.15, .06, .1))
        cam((lerp(-1.4, .9, ease(u)), lerp(-3.3, -3.0, u), lerp(1.2, 1.5, u)), (lerp(-.1, .75, ease(u)), .3, 1.25), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_again(S, T):
    """The same answer: this time from between the leaves; hundreds of small golden hands on flat stalks shiver at the same instant, stop at the same instant; through the gap, far below, two round eyes."""
    G.light("gold", 1)
    q = random.Random(4)
    m = K.pbr("asg", (.95, .56, .03), .55, sss=.3, emit=(1, .46, .01), es=.16, col2=(.98, .74, .10), cscale=5)
    LV = []
    for i in range(150):
        a, r = q.uniform(0, 2 * PI), q.uniform(.55, 1.9)
        E = K.empty("lv", (r * math.cos(a) * 1.25, q.uniform(-.7, .9), 3.6 + r * math.sin(a) * .8))
        s, n = q.uniform(.10, .19), 20
        E.rotation_euler = (q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(-.6, .6))
        K.tube("lv", [(0, .02, .05 + s * 1.5), (.02, .01, .0 + s * 1.1), (0, 0, s * .8)], .008, K.pbr("shs", (.42, .50, .10), .6, sss=.2), E)
        K.mesh("lv", [(s * math.cos(2 * PI * k / n), .10 * s * math.cos(4 * PI * k / n), s * .92 * math.sin(2 * PI * k / n) * (1 if k != 15 else 1.25)) for k in range(n)], [tuple(range(n))], m, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .006
        LV.append((E, E.rotation_euler.z, q.random()))
    G.ground(y=0)
    b = G.burghi()

    def anim(t, lt, u):
        k = seg(lt, .15, .22) * (1 - seg(lt, .78, .86))
        for E, z0, a in LV:
            E.rotation_euler.z = z0 + .75 * k * math.sin(lt * 46 + a * 1.5) + .05 * math.sin(lt * 2 + a * 6)
        place(b, .05, .9, 0, .05)
        C.act(t, 0, look=(0, .98), wide=1., brow=-.4 * seg(lt, .5, .8), nod=-.75, arms=(1.3, 1.3), blink=lt - 1.05)
        cam((lerp(.25, -.10, u), lerp(-1.0, -.7, u), 6.0), (.05, .85, 1.0), 24, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_same(S, T):
    """The same name?! And the same voice?! He runs from one trunk to the other and back, an ear on each, the two sheets in his claws: letter for letter the same."""
    G.light("gold", -1)
    G.ground()
    P = G.rows(12, xs=(-3.3, -2.2, -.72, .72, 2.1, 3.2))
    b = G.burghi()
    A = [G.sheet(.34, .46) for s in (-1, 1)]
    mv = G.falling(40, 9)

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        c = math.sin(lt * 6.2)
        k = seg(lt, .0, .2) * (1 - seg(u, .62, .72))
        place(b, .22 * c * k, .02, .03 * abs(math.cos(lt * 6.2)) * k, .25 * c * k)
        C.act(t, s, look=(.85 * c * k, .1), wide=.8, brow=-1., tilt=.16 * c * k, yaw=.45 * c * k, arms=(1.75, 1.75), blink=lt - 1.3, shake=.6 * (1 - k))
        for E, sd in zip(A, (-1, 1)):
            G.hold(b, E, sd, (.06 * sd, -.08, .24), (-.1, .10 * sd + .05 * c, 0))
        cam((lerp(.8, -.4, ease(u)), lerp(-3.0, -2.4, u), lerp(1.1, 1.35, u)), (0, .2, lerp(1.20, 1.24, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_friend(S, T):
    """Burghi! What are you doing here? Ziad's head comes round a trunk, then the scarf; behind the next trunk stands a table on wheels with a mountain of paper that he only just catches."""
    G.light("gold", 1)
    G.ground()
    P = G.rows(15, xs=(-3.3, -2.0, -.55, .95, 2.2, 3.4))
    z = G.ziad((0, 0, 0), 0)
    K.prim("cube", "tb", G.WOOD(), None, loc=(1.15, .05, .62), scale=(.48, .32, .025), size=2, bevel=.01)
    for x in (.75, 1.55):
        for y in (-.18, .28):
            K.prim("cylinder", "tb", G.WOOD(), None, loc=(x, y, .36), radius=.022, depth=.5, vertices=16)
            K.prim("cylinder", "tb", G.BLACK(), None, loc=(x, y, .07), rot=(0, PI / 2, 0), radius=.07, depth=.03, vertices=30)
    TW = [G.tower((.92, .05, .645), 26, .30, 1), G.tower((1.32, .10, .645), 17, .30, 2)]
    mv = G.falling(40, 12)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .05, .45))
        z.location, z.rotation_euler = (lerp(-.62, -.02, k), lerp(1.45, .30, k), 0), (0, lerp(-.22, 0, k), .10)
        c = ease(seg(lt, .9, 1.2))
        w = math.exp(-2.4 * max(0, lt - 1.1)) * math.sin(max(0, lt - 1.1) * 13)
        TW[0].rotation_euler.y = -.10 * ease(seg(lt, .4, 1.0)) * (1 - c) + .05 * w
        TW[1].rotation_euler.y = .04 * w
        hands(z, HANG, ((lerp(.30, .66, c), lerp(-.24, -.26, c), lerp(1.0, 1.28, c), .3, .3), (-.36, -.24, 1.04, .3, .5)), k)
        K.face(z, brows=.8, jaw=T.amp(t, "Z"), yaw=.25, tilt=0, blink=lt - .9) if False else K.face(z, brows=.8, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.0, .6, ease(u)), lerp(-2.8, -3.2, u), lerp(1.5, 1.4, u)), (lerp(-.1, .35, u), .3, 1.28), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_clerk(S, T):
    """I am the census clerk. He shows a badge, a card, a second badge, the stamp; the forms unroll out of his other claw down to the ground and away between the trunks."""
    G.light("gold", -1)
    G.ground()
    P = G.rows(18, xs=(-3.4, -2.3, -1.2, 1.3, 2.4, 3.5))
    b = G.burghi()
    BD = K.empty("bd", (0, 0, 0))
    K.prim("cylinder", "bd", G.GOLD(), BD, rot=(PI / 2, 0, 0), radius=.16, depth=.02, vertices=60, bevel=.006)
    for k in range(12):
        a = k * PI / 6
        K.prim("cube", "bd", G.GOLD(), BD, loc=(.165 * math.cos(a), 0, .165 * math.sin(a)), rot=(0, -a, 0), scale=(.022, .009, .022), size=2, bevel=.004)
    K.prim("ico_sphere", "bd", K.pbr("asg", (.95, .56, .03), .55), BD, loc=(0, -.014, .02), scale=(.075, .006, .068), subdivisions=3)
    K.tube("bd", [(0, -.016, -.04), (0, -.016, -.10)], .008, G.INK(), BD)
    n, m = 150, 5
    RL = K.mesh("rl", [(0, 0, 0)] * (n * m), [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], G.PAPER(), None)
    RL.modifiers.new("t", "SOLIDIFY").thickness = .004
    mv = G.falling(30, 14)
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, .15, .45))
        place(b, -.10, 0, .03 * abs(math.sin(lt * 5)), .12 * math.sin(lt * 1.8))
        C.act(t, s, look=(.15, .05), wide=.2, brow=1., yaw=.10 * math.sin(lt * 2), nod=-.06, arms=(1.65, lerp(.9, 2.2, k)), blink=lt - 1.4)
        G.hold(b, BD, 1, (.04, -.10, .16), (0, .25 * math.sin(lt * 5), 0))
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        L = 7.5 * ease(seg(lt, d * .38, d * .95)) + .25
        co = []
        for i in range(n):
            g = L * i / (n - 1)
            dr = p.z - .02
            if g < dr:
                x, y, z = p.x - .03 - .10 * math.sin(g * 5 + lt * 6) * g / dr, p.y - .10 - .05 * g, p.z - g
            else:
                h = g - dr
                x, y, z = p.x - .03 - .55 * h - .3 * math.sin(h * 1.3), p.y - .15 - .30 * math.sin(h * .8), .025 + .035 * abs(math.sin(h * 5 - lt * 5))
            for j in range(m):
                w = lerp(-.13, .13, j / (m - 1))
                co += (x + w * (1 if g < dr else .35), y + w * (0 if g < dr else .94), z)
        RL.data.vertices.foreach_set("co", co)
        RL.data.update()
        cam((lerp(1.5, -.8, ease(u)), lerp(-2.9, -3.5, u), lerp(1.0, 1.55, u)), (lerp(.0, -.35, u), 0, lerp(1.25, 1.10, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_howmany(S, T):
    """And how many did you find? Ziad between the trunks, leans his head to look down the row of numbers that has no end."""
    G.light("gold", 1)
    G.ground()
    q = random.Random(3)
    L = [(-1.25 - .10 * (i % 2), .9 + 1.25 * i, 0, q.uniform(5.6, 6.8)) for i in range(16)] + [(1.45 + .10 * (i % 2), 1.4 + 1.25 * i, 0, q.uniform(5.6, 6.8)) for i in range(16)]
    G.aspens(L, True, 5, 1.0)
    G.wood(77, 120, 17, 4, 34, (5, 8), lambda a, b: abs(a) < 1.9, .7)
    AR = "٠١٢٣٤٥٦٧٨٩"
    for i in range(12):
        n = 412 + 2 * i
        G.number("".join(AR[int(c)] for c in str(n)), (L[i][0] + .30, L[i][1] - .10, 1.6)).rotation_euler.z = .75
        G.number("".join(AR[int(c)] for c in str(n + 1)), (L[16 + i][0] - .30, L[16 + i][1] - .10, 1.6)).rotation_euler.z = -.75
    z = G.ziad((.30, .55, 0), .25)
    mv = G.falling(60, 21, ((-3, 3), (-1, 12), (0, 5)))

    def anim(t, lt, u):
        mv(t)
        hands(z, HANG, ((.36, -.26, 1.08, .4, .6), (-.40, -.10, 1.24, .6, .4)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(-.5, .15, ease(seg(lt, .3, .8))), blink=lt - .8)
        S3.wear(z)
        cam((lerp(-.7, .15, ease(u)), lerp(-2.6, -2.2, u), lerp(1.9, 1.5, u)), (lerp(.0, .12, u), 1.6, lerp(1.45, 1.42, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_rush(S, T):
    """Forty-seven thousand! We race down the street of trunks, number after number whips past; a brass counter runs beside us and slams to a stop: 47,000."""
    G.light("gold", 1, 120)
    G.ground(size=(90, 130), y=55)
    q = random.Random(9)
    n = 44
    L = [(-1.35 - .25 * q.random(), .5 + 1.5 * i, 0, q.uniform(5.6, 6.8)) for i in range(n)] + [(1.35 + .25 * q.random(), 1.2 + 1.5 * i, 0, q.uniform(5.6, 6.8)) for i in range(n)]
    G.aspens(L, True, 5, .9)
    G.wood(78, 260, 14, 1, 80, (5, 8), lambda a, b: abs(a) < 2.0, .5)
    AR = "٠١٢٣٤٥٦٧٨٩"
    for i in range(30):
        v = 1000 + 1571 * i
        G.number("".join(AR[int(c)] for c in str(v)), (L[i][0] + .28, L[i][1] - .10, 1.45)).rotation_euler.z = .75
        G.number("".join(AR[int(c)] for c in str(v + 7)), (L[n + i][0] - .28, L[n + i][1] - .10, 1.45)).rotation_euler.z = -.75
    CT = K.empty("ct", (0, 0, 0))
    K.prim("cube", "ct", G.WOOD(), CT, loc=(0, .06, 0), scale=(.98, .07, .30), size=2, bevel=.04)
    K.prim("cube", "ct", G.GOLD(), CT, loc=(0, .02, 0), scale=(.93, .06, .25), size=2, bevel=.03)
    DG = []
    x0 = (-.68, -.36, .04, .36, .68)
    for x in x0:
        K.prim("cube", "ct", K.pbr("cre", G.CREAM, .6), CT, loc=(x, -.045, 0), scale=(.135, .012, .19), size=2, bevel=.012)
        D = []
        for c in AR:
            E = K.empty("dg", (x, -.066, -.11), CT)
            V.digits(c, G.INK(), .46, .006, .002, E, (0, 0, 0))
            D.append(E)
        DG.append(D)
    b = G.burghi()
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        k = seg(lt, 0, d * .70)
        y = 40 * (1 - (1 - k) ** 2.2)
        v = int(47000 * (1 - (1 - k) ** 2.2)) if k < 1 else 47000
        g = f"{v:05d}"
        for D, c in zip(DG, g):
            for i, E in enumerate(D):
                E.location.z = -.11 if i == int(c) else -40
        hit = max(0, lt - d * .70)
        w = math.exp(-7 * hit) * math.sin(hit * 40) * (hit > 0)
        CT.location, CT.rotation_euler = (.02, y + 2.35, .78 + .04 * w), (0, .05 * w + .02 * math.sin(lt * 9) * (k < 1), 0)
        place(b, 0, y + 2.95, .55 + .04 * abs(math.sin(lt * 14)) * (k < 1), 0)
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=.9, brow=.6, nod=-.03, arms=(2.5, 2.5) if k >= 1 else (2.0 + .3 * math.sin(lt * 16), 2.0 - .3 * math.sin(lt * 16)), blink=lt - .5)
        cam((lerp(-.5, .25, u), y - .55 + .35 * ease(seg(hit, 0, .5)), lerp(1.75, 1.35, u)), (0, y + 2.8, 1.22), lerp(17, 22, ease(seg(lt, d * .45, d * .8))), roll=.10 * math.sin(lt * 2.4) * (1 - k))
        return {}
    return anim


def s_problem(S, T):
    """A large number. So where is the problem? Ziad sits on the table's edge, one leg swings, turns a leaf by its stalk; Burghi beside him has pulled the visor down over his eyes."""
    G.light("gold", -1)
    G.ground()
    G.rows(31, xs=(-3.4, -2.1, -.9, .5, 1.9, 3.3), y=1.5)
    G.stump((.0, .55, 0), .60, .74, 2)
    G.tower((.30, .62, .74), 22, .28, 5)
    z = G.ziad((-.10, -.10, 0), .20)
    b = G.burghi()
    LF = K.empty("lf", (0, 0, 0))
    m = K.pbr("asg", (.95, .56, .03), .55)
    n = 24
    K.mesh("lf", [(.075 * math.cos(2 * PI * k / n), .008 * math.cos(4 * PI * k / n), .10 + .070 * math.sin(2 * PI * k / n)) for k in range(n)], [tuple(range(n))], m, LF, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .004
    K.tube("lf", [(0, 0, -.03), (.005, 0, .01), (0, 0, .04)], .004, m, LF)
    mv = G.falling(40, 25)

    def anim(t, lt, u):
        mv(t)
        hands(z, HANG, ((.22, -.42, 1.30, .2, .2), (-.40, -.16, 1.02, .2, .6)), ease(seg(lt, .0, .35)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(-.05, .40, ease(seg(lt, .9, 1.3))), pitch=.05, blink=lt - 1.0)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.22, -.46, 1.33))
        LF.location, LF.rotation_euler = h, (.1, 0, lt * 5)
        place(b, .98, .05, 0, -.45)
        C.act(t, 0, look=(-.6, .0), wide=-.4, brow=-.9, yaw=-.15 + .10 * math.sin(lt * 7) * seg(lt, 1.0, 1.4), nod=.14, arms=(.9, .9), blink=lt - .4)
        cam((lerp(1.3, -.6, ease(u)), lerp(-2.9, -3.2, u), lerp(1.2, 1.5, u)), (lerp(.35, .30, u), .1, 1.24), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_one(S, T):
    """All of them... are one person! He whispers it, comes quite close, looks left and right; behind him in one instant every knot of every trunk is an eye, and all of them look at us; then they are knots again."""
    G.light("dusk", -1)
    G.ground("dusk")
    P = G.rows(37, xs=(-3.0, -2.0, -1.0, .0, 1.0, 2.0, 3.0), y=1.25, back=120)
    b = G.burghi()
    wh, bk = K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, .9, .6), es=.5), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    q = random.Random(6)
    EY = []
    for p in P:
        for k in range(4):
            E = K.empty("ey", (p[0] + q.uniform(-.03, .03), p[1] - .20, .75 + .62 * k + q.uniform(-.1, .1)))
            K.prim("uv_sphere", "ey", wh, E, scale=(.105, .05, .062), segments=30, ring_count=18)
            U = K.empty("pu", (0, -.045, 0), E)
            K.prim("uv_sphere", "ey", bk, U, scale=(.036, .018, .044), segments=20, ring_count=14)
            EY.append((E, U, q.random()))
    d = T.we(8) - T.w(8) + 1.3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .0, .8))
        place(b, lerp(.35, .0, k), lerp(-.1, -1.05, k), 0, 0)
        c = 1 if lt < .7 else -1
        C.act(t, s, look=(.9 * c * (1 - seg(lt, 1.2, 1.4)), 0), wide=.5 + .5 * seg(lt, d * .5, d * .6), brow=-.7, yaw=.30 * c * (1 - seg(lt, 1.2, 1.4)), nod=.04, arms=(1.2, lerp(1.2, 2.2, k)), blink=lt - 1.3)
        h = d * .62
        for E, U, a in EY:
            v = seg(lt, h + .10 * a, h + .14 + .10 * a) * (1 - seg(lt, d - .30, d - .22))
            E.scale = (1, 1, .001 + v) if v > 0 else (.001,) * 3
            U.location.x = .035 * math.sin(lt * 5 + a)
        cam((lerp(.7, .10, u), lerp(-3.6, -3.05, u), lerp(1.55, 1.25, u)), (0, .3, lerp(1.32, 1.36, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim
