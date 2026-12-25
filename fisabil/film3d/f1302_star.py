"""FILM 13, scene 2: the star with the false fame.

Lines: 0 B welcome to the great star! They say that you never die! | 1 Z that is a rumour. The lobster dies | 2 B but he grows all his life! I read that myself! | 3 Z yes, he grows. And whenever he grows, he takes off his shell and puts on a bigger one |
(he struggles out of his suit) 4 B I also get tired when I change my shirt! | 5 Z and he gets more tired every time. And he may die of exhaustion | 6 B died while he was dressing?! What an end! | 7 B sorry, star. Our club does not take rumours! | 8 Z but he is invited to dinner | 9 B invited... or on the menu?
"""
import math

try:
    import bpy
    import cast as C
    import club as Q
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import villa as V
    from club import bu, zi
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Smithsonian Magazine"), (5, 5, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_star)), dict(t0=w(0, 3) - .3, f=live(s_never)), dict(t0=w(1) - .3, f=live(s_rumour)), dict(t0=w(2) - .3, f=live(s_grows)), dict(t0=w(3) - .3, f=live(s_bigger)), dict(t0=T.we(3) + .35, f=live(s_suit)),
            dict(t0=w(4) - .3, f=live(s_shirt)), dict(t0=w(5) - .3, f=live(s_tired)), dict(t0=w(6) - .3, f=live(s_end)), dict(t0=w(7) - .3, f=live(s_sorry)), dict(t0=w(8) - .3, f=live(s_menu))]


def s_star(S, T):
    """Welcome to the great star! Flash after flash: on the red carpet, between two ropes, the lobster turns on his tail, sunglasses, claws high; fish with cameras on both sides."""
    bb = Q.seabed(.75, 2., rocks=6)
    Q.carpet(-7, 14, .95)
    L = Q.Lobster((0, .2, 0), 1.35)
    b = Q.burghi()
    R_ = [Q.Rope((s * 1.25, -1.6, 0), (s * 1.25, 1.4, 0)) for s in (-1, 1)]
    F = [K.light("POINT", (s * 2.2, y, 1.3), 0, (1, .94, .80), .15) for s, y in ((-1, -1.2), (1, -.6), (-1, .6), (1, .9))]
    B = [K.prim("uv_sphere", "fl", K.pbr("flb%d" % i, (1, .95, .8), .4, emit=(1, .92, .72), es=6.), None, loc=f.location, radius=.09, segments=20, ring_count=14) for i, f in enumerate(F)]

    def anim(t, lt, u):
        bb(t)
        for r in R_:
            r.set(0, t)
        L.set(t, (.9 + .3 * math.sin(lt * 3), .9 - .3 * math.sin(lt * 3)), (seg(math.sin(lt * 8), 0, 1), seg(-math.sin(lt * 8), 0, 1)), look=.4 * math.sin(lt * 1.8), tail=.4)
        bu(T, t, lt, b, -1.75, .3, 1.0, look=(.9, .2), wide=1., brow=.8, arms=(2.5, 2.5), tilt=.1 * math.sin(lt * 7), blink=lt - .8)
        for i, (f, o) in enumerate(zip(F, B)):
            k = max(0, 1 - ((lt * 1.7 + i * .43) % 1.7) / .16)
            f.data.energy = 260 * k
            o.scale = (.4 + 1.5 * k,) * 3
        cam((lerp(1.5, -.5, ease(u)), lerp(-4.0, -3.3, u), lerp(.6, 1.5, ease(u))), (-.25, 0, lerp(.9, 1.15, u)), 25, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_never(S, T):
    """They say that you never die! Magazine covers whirl out of the dark, on each of them the claw with a crown; one stops in front of us."""
    K.world((.02, .05, .045), 1)
    Q.shaft(20)
    Q.lights(1.)
    P = []
    for i in range(7):
        E = K.empty("mg", (0, 0, 0))
        Q.box((0, .01, 0), (.42, .006, .56), Q.mat("mgp%d" % (i % 3), ((.80, .42, .06), (.03, .30, .24), (.66, .10, .03))[i % 3], .5), E, bev=.004)
        Q.box((0, 0, .44), (.36, .004, .055), Q.IVORY(), E, bev=0)
        for j in range(3):
            Q.box((-.06 * j, 0, -.40 - .05 * j), (.30 - .06 * j, .004, .012), Q.IVORY(), E, bev=0)
        L = Q.Lobster((0, -.10, -.36), .40, .15)
        L.E.parent = E
        L.set(i * .7, (.9, .3))
        for k in range(5):
            K.prim("cone", "cr", Q.GOLD(), E, loc=(-.04 + .02 * k, -.12, .235), radius1=.012, radius2=.001, depth=.05, vertices=10)
        P.append(E)

    def anim(t, lt, u):
        for i, E in enumerate(P):
            q = ease(seg(u, .06 * i, .30 + .06 * i))
            a = 2 * PI * i / 6
            if i == 0:
                E.location, E.rotation_euler = (0, lerp(4, -.4, q), 1.2), (0, .05 * math.sin(lt * 3), lerp(9, 0, q))
            else:
                E.location, E.rotation_euler = (1.45 * math.cos(a) * q, lerp(7, .9, q), 1.2 + .72 * math.sin(a) * q), (0, .25 * math.sin(a * 3 + lt), lerp(7, .3 * math.cos(a), q))
        cam((lerp(.3, -.2, u), lerp(-3.4, -2.8, u), 1.2), (0, 0, 1.18), 28, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_rumour(S, T):
    """That is a rumour. The lobster dies. Ziad lifts the sunglasses from the star's nose: under them two very small, very ordinary black eyes."""
    bb = Q.seabed(.9, 2., rocks=6)
    Q.carpet(-7, 14, .95)
    L = Q.Lobster((.45, .1, 0), 1.35, -.5)
    z = Q.ziad((-.55, .1, 0), .55)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .25, .5))
        L.set(t, (.3 - .3 * k, .3 - .3 * k), look=-.1, bow=.12 * k)
        L.G.location = (0, lerp(-.262, -.33, k), lerp(.535, .76, k))
        L.G.rotation_euler = (lerp(0, -.5, k), 0, 0)
        zi(T, t, z, (.38, -.44, lerp(1.30, 1.62, k), -1.2, .5), None, ease(seg(lt, .1, .5)), brows=.3, yaw=.25, pitch=.03, blink=lt - .7)
        cam((lerp(-.9, .3, u), lerp(-3.0, -2.6, u), lerp(1.5, 1.4, u)), (.05, 0, 1.28), 27, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_grows(S, T):
    """But he grows all his life! I read that myself! Five lobsters in a row like toy dolls, from a thumb to a giant whose claws leave the picture; Burghi runs along the row with a tape."""
    bb = Q.seabed(1., 11., rocks=5)
    b = Q.burghi()
    L = []
    x = -2.5
    for i, s in enumerate((.22, .45, .85, 1.45, 2.4)):
        x += .30 * s + .24
        L.append(Q.Lobster((x, .9 + .35 * i, 0), s, .1, i == 2))
        x += .30 * s + .10

    def anim(t, lt, u):
        bb(t)
        for i, q in enumerate(L):
            q.set(t + i, (.4 + .4 * math.sin(lt * 3 + i), .4 + .4 * math.sin(lt * 3 + i + 1)), tail=.2)
        bu(T, t, lt, b, lerp(-2.0, .5, ease(u)), -.35, .5, .04 * abs(math.sin(lt * 9)), look=(.6, lerp(-.3, .9, u)), wide=.6, brow=.6, arms=(1.0, lerp(1.2, 2.8, u)), blink=lt - 1.)
        cam((lerp(-2.0, .2, ease(u)), lerp(-3.0, -4.6, u), lerp(.8, 1.5, u)), (lerp(-1.6, .3, ease(u)), .3, lerp(.6, 1.5, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bigger(S, T):
    """Yes, he grows. And whenever he grows, he takes off his shell and puts on a bigger one. A tailor's shop: three red suits on hangers, small, bigger, biggest; Ziad pushes them along the brass rail."""
    bb = Q.hall(1., 3.4, xs=(-3.4, 3.4))
    z = Q.ziad((-1.15, -.2, 0), .5)
    K.prim("cylinder", "rl", Q.GOLD(), None, loc=(.5, .1, 2.35), rot=(0, PI / 2, 0), radius=.022, depth=3.4, vertices=20)
    P = []
    for i, s in enumerate((.62, .92, 1.25)):
        E = K.empty("hg", (0, .1, 2.35))
        K.tube("hg", [(0, 0, .03), (.03, 0, .06), (.05, 0, .02), (0, 0, -.05), (0, 0, -.12)], .009, Q.GOLD(), E)
        L = Q.Lobster((0, 0, -.12 - 1.27 * s), s, 0, False, ghost=True)
        L.E.parent = E
        for e in L.eye:
            e.hide_render = True
        P.append((E, L, s))

    def anim(t, lt, u):
        bb(t)
        for i, (E, L, s) in enumerate(P):
            L.set(0, (.0, .0), sway=0)
            q = ease(seg(u, .12 + .16 * i, .36 + .16 * i))
            E.location.x = lerp(2.9, (-.35, .45, 1.45)[i], q)
            E.rotation_euler.y = .12 * math.sin(lt * 3 + i) * (1.3 - q)
        zi(T, t, z, (.46, -.34, 1.40, -.8, .3), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .5)), brows=.5, yaw=.45, blink=lt - .9)
        cam((lerp(-.6, .5, u), lerp(-3.9, -3.5, u), 1.4), (lerp(0, .35, u), 0, 1.32), 26, roll=lerp(.03, -.05, u))
        return {}
    return anim


def s_suit(S, T):
    """Behind the velvet curtain: rip, rumble, a claw flies over the top. He is stuck in his own trousers: backwards he pulls himself out of the old shell, soft and pale, and falls on his tail."""
    bb = Q.hall(1., 2.9, xs=(-3.2, 3.2))
    O = Q.Lobster((-.35, .2, 0), 1.25, .3, False, ghost=True)
    N = Q.Lobster((.1, .3, 0), 1.25, .1, False, (.80, .34, .16), (.90, .50, .28))
    D = W.Dots(60, (.95, .55, .2), .3, "scr")
    X = np.random.default_rng(3).normal(0, 1, (60, 3))

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .25, .62))
        w = 1 - seg(u, .55, .7)
        O.set(0, (.2, .2), sway=0)
        O.E.rotation_euler.y = .10 * math.sin(lt * 17) * w - .5 * ease(seg(u, .72, .95))
        N.E.location = (lerp(-.35, .75, k), .2, lerp(0, .35, math.sin(PI * k)) - .10 * ease(seg(u, .7, .8)))
        N.E.rotation_euler.y = lerp(0, .9, k) * (1 - .6 * seg(u, .8, 1.)) + .08 * math.sin(lt * 17) * w
        N.set(t, (.9 * k + .3, .9 * k + .3), (k, k), bow=-.3 * k, tail=k)
        g = seg(u, .3, .55)
        D.set((-.2, .1, 1.0) + X * (.1 + .8 * g) * (1, .6, .8) + (0, 0, .5 * g), .018 * math.sin(PI * min(1, g + .001)) + 1e-4)
        cam((lerp(-.5, .3, u), lerp(-3.4, -3.0, u), lerp(.8, 1.2, u)), (.15, 0, .92), 26, roll=.05 * math.sin(lt * 5) * w)
        return {}
    return anim


def s_shirt(S, T):
    """I also get tired when I change my shirt! His arms stick out of the neck of a striped sweater, his hat out of a sleeve; he spins on his wheel."""
    bb = Q.hall(1., 3.2, xs=(-2.6, 2.6))
    b = Q.burghi()
    n, m = 60, 22
    A, B_ = Q.mat("sw1", (.90, .50, .05), .9, bump=.6, bscale=60), Q.mat("sw2", (.03, .22, .16), .9, bump=.6, bscale=60)
    v = []
    for j in range(m):
        q = j / (m - 1)
        r = lerp(.36, .33, q) * (1 + .05 * math.sin(q * 9)) * (1 if q < .88 else lerp(1, .62, (q - .88) / .12))
        for i in range(n):
            a = 2 * PI * i / n
            v.append((r * math.cos(a) * (1 + .03 * math.sin(a * 5 + q * 6)), r * math.sin(a), .55 + .80 * q))
    o = K.mesh("swt", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], A, b)
    o.data.materials.append(B_)
    for k, p in enumerate(o.data.polygons):
        p.material_index = (k // n) // 3 % 2
    o.modifiers.new("t", "SOLIDIFY").thickness = .02
    for s, a in ((-1, 2.2), (1, 2.7)):
        K.tube("sl", [(s * .28, 0, 1.12), (s * .48, 0, 1.28), (s * .52, -.05, 1.50)], .105, A, b, [1, .9, .8])

    def anim(t, lt, u):
        bb(t)
        k = lt * 5.5
        bu(T, t, lt, b, .08 * math.sin(k), 0, .7 * math.sin(k * .5), look=(math.sin(k), .3), wide=1., brow=-.8, arms=(2.6 + .4 * math.sin(k), 2.6 - .4 * math.sin(k)), tilt=.16 * math.sin(k * 1.3), blink=lt - .9)
        cam((lerp(.6, -.4, u), lerp(-3.1, -2.6, u), 1.25), (0, 0, 1.14), 26, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_tired(S, T):
    """And he gets more tired every time; he may die of exhaustion. A brass scale of life: with every new suit on the pan the needle climbs; the lobster sits on a stool in a dressing gown of light, a towel round his neck, and sinks into himself."""
    bb = Q.hall(.9, 3.2, xs=(-3., 3.))
    L = Q.Lobster((.65, .1, 0), 1.3, -.25, False)
    z = Q.ziad((-.75, .25, 0), .35)
    D = K.empty("dl", (-.02, 1.2, 2.05))
    K.prim("cylinder", "dl", Q.IVORY(), D, rot=(PI / 2, 0, 0), radius=.52, depth=.05, vertices=70)
    K.prim("torus", "dl", Q.GOLD(), D, loc=(0, -.03, 0), rot=(PI / 2, 0, 0), major_radius=.53, minor_radius=.04, major_segments=80)
    for i in range(9):
        a = lerp(-2.1, 2.1, i / 8)
        Q.box((.42 * math.sin(a), -.035, .42 * math.cos(a)), (.008, .005, .05), Q.mat("dlr", (.72, .05, .02), .5) if i > 5 else Q.BLACK(), D, (0, a, 0), 0)
    N = K.empty("nd", (0, -.05, 0), D)
    K.prim("cone", "nd", Q.mat("dlr", (.72, .05, .02), .5), N, loc=(0, 0, .18), scale=(1, .3, 1), radius1=.028, radius2=.003, depth=.42, vertices=16)

    def anim(t, lt, u):
        bb(t)
        st = [ease(seg(u, a, a + .08)) for a in (.12, .30, .48, .66)]
        N.rotation_euler.y = -2.0 + sum(st) * .98 + .04 * math.sin(lt * 22)
        k = sum(st) / 4
        L.set(t * (1 - .6 * k), (.35 - .6 * k, .35 - .6 * k), look=.1, bow=.45 * k, sway=1 - .7 * k)
        L.E.location.z = -.22 * k
        zi(T, t, z, (.42, -.36, 1.36, -.9, .3), None, ease(seg(lt, .1, .5)), brows=.1, yaw=.25, pitch=.05, blink=lt - 1.1)
        cam((lerp(.7, -.2, u), lerp(-3.7, -3.2, u), 1.45), (.02, 0, 1.38), 27, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_end(S, T):
    """Died while he was dressing?! What an end! Burghi takes off his tall hat, holds it over his heart; an orange fish trumpets; the hat slips, he catches it with his foot."""
    bb = Q.seabed(.8, 12., rocks=5)
    b = Q.burghi()
    H = bpy.data.objects["dhat"]
    M = [V.candle((x, .9, 0), .2, None, 14) for x in (-1.1, 1.1)]
    h2 = K.empty("h2", (0, 0, 0))

    def anim(t, lt, u):
        bb(t)
        for i, c in enumerate(M):
            V.flick(c, t + i)
        k = ease(seg(u, .12, .3))
        bu(T, t, lt, b, 0, 0, .05, look=(0, lerp(0, .8, k)), wide=lerp(1, .4, k), brow=-1., arms=(.4, lerp(.4, 1.9, k)), nod=.12 * k, tilt=.10 * math.sin(lt * 2), blink=lt - .8)
        H.location = (lerp(0, .34, k), lerp(.02, -.40, k), lerp(.425, -.32 + .03 * math.sin(lt * 3), k))
        H.rotation_euler = (lerp(-.07, -.6, k), lerp(.09, .3, k), 0)
        cam((lerp(-.5, .4, u), lerp(-2.7, -2.3, u), lerp(1.0, 1.25, u)), (.02, 0, 1.10), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_sorry(S, T):
    """Sorry, star. Our club does not take rumours! A red stamp as big as a door comes down on the poster: rumour. The lobster's feelers droop."""
    bb, D = Q.seabed(.95, 2., rocks=4), Q.Door()
    Q.carpet(-7, 2.)
    b = Q.burghi()
    L = Q.Lobster((.75, -.4, 0), 1.3, -.5)
    P = K.empty("st", (.05, -1.15, 1.25))
    Q.box((0, .012, 0), (.50, .010, .25), Q.IVORY(), P, bev=.004)
    Q.tag_plane("st", Q.IMG + "/s13_no.png", .48, .23, P)

    def anim(t, lt, u):
        bb(t)
        k = seg(u, .50, .56)
        P.scale = (lerp(3.2, .8, ease(k)),) * 3 if k > 0 else (1e-3,) * 3
        P.rotation_euler = (0, lerp(.9, -.16, ease(k)) + .03 * math.sin(lt * 40) * (1 - seg(u, .56, .7)), 0)
        P.location = (.12, -1.3, 1.02)
        L.set(t, (.5 - .7 * k, .5 - .7 * k), bow=.25 * k, look=-.2)
        bu(T, t, lt, b, -.85, -.45, .5, look=(.7, .1), brow=-.7, wide=.2, arms=(.5, 1.2 + .8 * k), yaw=.1 * math.sin(lt * 6), blink=lt - .6)
        cam((lerp(-.3, .1, u), lerp(-4.0, -3.5, u) + .05 * math.sin(lt * 40) * k * (1 - seg(u, .58, .66)), 1.4), (0, 0, 1.22), 26, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_menu(S, T):
    """But he is invited to dinner. - Invited... or on the menu? A long laid table: silver domes, candles; Burghi lifts the biggest dome: the lobster sits under it with a napkin and a fork, offended."""
    bb = Q.hall(1., 3.2, xs=(-3., 3.))
    z = Q.ziad((-1.05, .9, 0), .35)
    b = Q.burghi()
    cl = Q.mat("tcl", (.88, .74, .46), .85, bump=.2, bscale=60)
    Q.box((.1, 0, .38), (1.7, .42, .38), cl, bev=.03)
    M = [V.candle((x, .12, .76), .18, None, 12) for x in (-.85, 1.15)]
    L = Q.Lobster((.15, .02, .55), .62, 0, False)
    K.prim("cylinder", "pl", Q.GOLD(), None, loc=(.15, 0, .775), radius=.42, depth=.02, vertices=60)
    DM = K.empty("dm", (.15, 0, .78))
    V.lathe("dm", [(.40, 0), (.41, .015), (.395, .03), (.38, .25), (.27, .52), (.10, .64), (.03, .66), (.04, .70), (0, .73)], Q.mat("slv", (.80, .82, .74), .14, 1.), DM, n=70)
    FK = K.empty("fk", (.0, 0, 0))
    K.prim("cylinder", "fk", Q.GOLD(), FK, radius=.008, depth=.26, vertices=12)
    for i in (-1, 0, 1):
        K.prim("cylinder", "fk", Q.GOLD(), FK, loc=(.016 * i, 0, .17), radius=.004, depth=.09, vertices=8)
    Q.box((0, 0, .13), (.02, .004, .006), Q.GOLD(), FK, bev=0)
    t9 = T.w(9) - T.w(8) + .3

    def anim(t, lt, u):
        bb(t)
        for i, c in enumerate(M):
            V.flick(c, t + i)
        k = ease(seg(lt, t9 + .35, t9 + .85))
        DM.location = (.15 + .55 * k, 0, .78 + .70 * k)
        DM.rotation_euler = (0, .7 * k, 0)
        L.set(t, (.5, .1), look=.5 * math.sin(lt * 2.5), tail=-.2)
        L.E.scale = (.62 * max(.02, seg(lt, t9 + .2, t9 + .4)),) * 3
        FK.location, FK.rotation_euler = (.52, -.20, 1.17), (0, .2 + .08 * math.sin(lt * 9), 0)
        FK.scale = (max(1e-3, k),) * 3
        zi(T, t, z, (.42, -.40, 1.20, -.3, .2), (-.42, -.40, 1.20, -.3, .2), ease(seg(lt, .1, .5)) * (1 - ease(seg(lt, t9 - .3, t9))), brows=.7, yaw=.2, pitch=.08, blink=lt - .7)
        bu(T, t, lt, b, 1.15, .75, -.45, look=(-.7, -.5), wide=.9 * k + .1, brow=.6 - 1.2 * k, arms=(lerp(1.1, 2.4, k), .6), blink=lt - t9 - .2)
        cam((lerp(-.6, .4, ease(u)), lerp(-3.9, -2.9, ease(u)), lerp(1.7, 1.45, u)), (.12, 0, lerp(1.15, 1.10, u)), 26, roll=lerp(.04, -.05, u))
        return {}
    return anim
