"""FILM 15, scene 9: the yellow thief.

Lines: 0 B Ziad, what is this spot? | 1 Z a great danger! another fungus eats their farm! | 2 B there is a thief in the farm! | (feelers drum on the ground; from every tunnel they come running) 3 B what are they doing now? | 4 Z they pull out every ill piece and throw it far away |
5 B like a farmer who cleans his field! | 6 Z and they have a stranger weapon; do you see this white on her breast? | 7 B I thought it was sugar! | 8 Z these are bacteria; they make a medicine that stops this thief | 9 B a pharmacy... on the breast of an ant?! | 10 Z and we ourselves have known a medicine like this only for about a hundred years
"""
import math
import random

try:
    import ants as A
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 6, "PNAS 1999"), (4, 6, "Proc. Royal Society 2001"), (8, 6, "Nature 1999")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_spot)), dict(t0=w(1) - .3, f=live(s_danger)), dict(t0=w(2) - .3, f=live(s_thief)), dict(t0=T.we(2) + .15, f=live(s_drum)), dict(t0=w(3) - .3, f=live(s_what)), dict(t0=w(4) - .3, f=live(s_pluck)),
            dict(t0=w(5) - .3, f=live(s_farmer)), dict(t0=w(6) - .3, f=live(s_white)), dict(t0=w(7) - .3, f=live(s_sugar)), dict(t0=w(8) - .3, f=live(s_drug)), dict(t0=w(9) - .3, f=live(s_shop)), dict(t0=w(10) - .3, f=live(s_dish))]


HEAPS = [(-.2, 1.7, 0, 1.6), (3.4, 2.8, 0, 1.5), (-3.8, 3.0, 0, 1.6), (.6, 5.6, 0, 2.2)]


def s_spot(S, T):
    """Ziad, what is this spot? In the middle of the white a brown furry stain; while he asks it gets one tuft bigger, and he takes the claw back quickly."""
    fh, GD, tick = A.garden(HEAPS, seed=21, n=44)
    b = A.burghi()
    P = A.stick((.9, -4, 1.4), (.62, 1, .92), .42, 60)
    M = A.Mould(P, .13)

    def anim(t, lt, u):
        tick(t)
        M.set(.35 + .55 * ease(seg(u, .2, .9)), t)
        k = ease(seg(u, .1, .4)) * (1 - ease(seg(u, .62, .7)))
        bu(T, t, lt, b, -.45 - .12 * ease(seg(u, .62, .7)), -.35, .75, z=fh(-.4, -.3) + .02, look=(.6, .0), wide=.5 + .5 * seg(u, .62, .66), brow=-.3 - .5 * seg(u, .62, .7), nod=.08, tilt=.06, arms=(1.1 + .6 * k, 1.2 + 1.0 * k), blink=lt - 1.1)
        A.jiggle(t, .8 + 1.5 * seg(u, .62, .66))
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.4, -2.8, u), lerp(1.3, 1.4, u)), (lerp(.0, .25, u), 0, 1.05), 29, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_danger(S, T):
    """A great danger! From near: brown hairs with yellow heads crawl over the white towers, one tower after the other goes under, dust of spores rises; Ziad's lamp-lit face between."""
    fh, GD, tick = A.garden([(0, 1.5, 0, 1.6), (3.0, 3.0, 0, 1.5), (-3.2, 3.2, 0, 1.6), (.6, 5.6, 0, 2.2)], seed=22, n=44, dust=60)
    M = A.Mould(A.stick((.2, -4, 1.6), (.55, 1, 1.0), 1.15, 260, 2), .15, 2)
    z = A.ziad((-1.0, -.75, fh(-1, -.7)), .75)
    n = 90
    D = W.Dots(n, (.75, .42, .05), .8, "spo")
    q = np.random.default_rng(4)
    p0, sp = np.column_stack([q.uniform(-.6, 1.6, n), q.uniform(-.4, .5, n), q.uniform(0, 1, n)]), q.uniform(.15, .35, n)

    def anim(t, lt, u):
        tick(t)
        M.set(.12 + .88 * seg(u, .0, .95), t)
        f = (p0[:, 2] + lt * sp) % 1
        D.set(np.column_stack([p0[:, 0] + .1 * np.sin(lt * 2 + p0[:, 2] * 9), p0[:, 1], .7 + 1.7 * f]), .014 * np.sin(PI * f) * seg(u, .1, .5) + 1e-5)
        zi(T, t, z, (.44, -.34, 1.34, -1.5, .1), (-.34, -.30, 1.05, -1.2, .3), ease(seg(u, .05, .2)), brows=-.2, yaw=-.5 + .4 * math.sin(lt * .9), blink=lt - 1.7)
        cam((lerp(-1.0, .9, ease(u)), lerp(-3.4, -2.6, ease(u)), lerp(1.5, 1.35, u)), (lerp(-.1, .45, u), .3, 1.18), 30, roll=lerp(.06, -.06, u))
        return {}
    return anim


def thief(loc, s=.5):
    """The thief himself: a hairy brown ball with half-shut eyes, a dark mask, and a sack. Returns (empty, eyes)."""
    E = K.empty("thf", loc)
    o = A.tuft(9, 420, True)
    o.parent, o.location, o.scale = E, (0, 0, s), (s,) * 3
    K.tube("thm", [(.74 * s * math.cos(a), .74 * s * math.sin(a), s * 1.18) for a in np.linspace(-PI * .95, -.05 * PI, 20)], .16 * s, R.mat("msk", (.020, .016, .010), .6), E)
    Y = []
    for k in (-1, 1):
        e = K.empty("the", (k * .27 * s, -.74 * s, 1.20 * s), E)
        K.prim("uv_sphere", "thw", R.mat("thw", (.95, .92, .78), .2, coat=.6), e, scale=(.20 * s, .12 * s, .21 * s), segments=30, ring_count=20)
        p = K.prim("uv_sphere", "thp", Q.BLACK(), e, loc=(0, -.10 * s, 0), scale=(.085 * s, .05 * s, .10 * s), segments=24, ring_count=16)
        K.tube("thb", [(-.22 * s, -.08 * s, (.22 + .10 * k) * s), (0, -.12 * s, .22 * s), (.22 * s, -.08 * s, (.22 - .10 * k) * s)], .05 * s, R.mat("msk", (.020, .016, .010), .6), e)
        Y.append(p)
    for k in (-1, 1):
        f = K.empty("thl", (k * .34 * s, 0, .32 * s), E)
        K.tube("thl", [(0, 0, 0), (k * .06 * s, -.05 * s, -.18 * s), (k * .06 * s, -.24 * s, -.30 * s)], .07 * s, A.mouldmat(), f)
        Y.append(f)
    return E, Y


def s_thief(S, T):
    """There is a thief in the farm! Between two white towers a hairy fellow with a black mask tiptoes past with a sack full of pearls; Burghi pops up behind and points with all six arms; the thief freezes."""
    fh, GD, tick = A.garden([(-2.7, 1.9, 0, 1.4), (2.8, 2.2, 0, 1.5), (0, 4.6, 0, 2.1), (-5.2, 4, 0, 1.6), (5.4, 4.4, 0, 1.6)], seed=23)
    E, Y = thief((0, 0, 0), .52)
    m = R.mat("sak", (.44, .29, .10), .95, bump=.7, bscale=40)
    B = K.empty("sck", (.42, .10, .82), E)
    L.blob(B, (0, 0, 0), .30, m, 4, .30, .12, 4)
    K.tube("sck", [(0, 0, .22), (-.06, -.02, .34), (-.30, -.10, .34)], .05, m, B, [1.4, .8, .7])
    for i, (o, p, f) in enumerate(A.bunch((-.02, -.03, .30), .55, 5, 16)):
        o.parent = B
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        k = seg(u, .48, .52)
        x = lerp(-1.5, .25, seg(u, .0, .48))
        w = lt * 7 * (1 - k)
        E.location = (x, -.55, fh(x, -.5) + .07 * abs(math.sin(w)) * (1 - k))
        E.rotation_euler = (0, .16 * math.sin(w) * (1 - k), .35 - .45 * k)
        Y[2].rotation_euler.x, Y[3].rotation_euler.x = .7 * math.sin(w) * (1 - k), -.7 * math.sin(w) * (1 - k)
        for p in Y[:2]:
            p.location.x = .52 * .10 * (lerp(math.sin(lt * 5), .7 * math.sin(lt * 16), k))
            s = 1 - .45 * k
            p.scale = (.044 * s, .026, .052 * s)
        B.rotation_euler.y = .15 * math.sin(w * 1.0 + 1)
        h = ease(seg(u, .36, .5))
        bu(T, t, lt, b, .95, .55, -.55, z=lerp(-1.3, fh(.9, .5) + .02, h), look=(-.6, -.4), wide=1., brow=-.7, nod=.1, arms=(2.0 + .15 * math.sin(lt * 20), 2.0), blink=9)
        A.jiggle(t, 3)
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.5, -2.9, u), lerp(.9, 1.2, u)), (lerp(-.4, .4, ease(u)), 0, lerp(.75, .98, u)), 29, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_drum(S, T):
    """The alarm: one guard drums with her feelers on the ground, rings of dust leap up; and from left, right and out of the hole in the wall they come running, a brown river that closes round the white hill."""
    fh = A.hall((9, 11, 5.4), (0, 2.2, 0), seed=24, k=1.2, roots=10, fill=(.45, 1, .55), hole=(0, 2.2, 1.0))
    H = [(0, 4.6, 0, 1.9), (-4.6, 5.4, 0, 1.7), (4.8, 5.6, 0, 1.7)]
    GD = A.Garden(H, 24, 40, 10)
    LP = A.Lamps([(-1.9, 2.6, 3.3, .24), (2.2, 2.8, 3.5, .26), (-4.4, 3.8, 3.7, .26), (4.6, 4.2, 3.8, .26)], 46)
    M = A.Mould(A.stick((0, -3, 2.2), (.1, 3.6, 1.2), .8, 110, 3), .16, 3)
    M.set(1)
    g = A.Ant(1.05, "guard")
    N = 54
    Hd = A.Horde(N, .55, False, "worker", 3)
    q = random.Random(5)
    S0 = [((-6.5, q.uniform(.6, 3.2)) if i % 2 else (6.5, q.uniform(.6, 3.2))) for i in range(N)]
    E0 = [(1.9 * math.cos(a) * r, 4.0 + 1.9 * math.sin(a) * r) for a, r in ((PI + PI * (i + .5) / N, q.uniform(1.0, 1.45)) for i in range(N))]
    d0 = [q.uniform(0, .55) for _ in range(N)]
    RG = [K.prim("torus", "rng", A.earth(1), None, major_radius=1, minor_radius=.035, major_segments=60, minor_segments=8) for _ in range(5)]

    def anim(t, lt, u):
        GD.set(t)
        LP.set(t)
        b = lt * 9
        g.put(-1.05, -1.0, fh(-1, -1), -.55)
        g.set(t, 0, pitch=.16 + .10 * math.sin(b), feel=2.5, jaw=.3, brow=-.6, wide=.4, blink=9)
        for i, o in enumerate(RG):
            f = (b / (2 * PI) + i / 5 * 3) % 3 / 3
            o.location, o.scale = (-.35, -1.42, fh(-.3, -1.4) + .02), (.05 + 1.5 * f, .05 + 1.5 * f, 1.2 * (1 - f))
        P, An = [], []
        for i in range(N):
            f = seg(u, d0[i], d0[i] + .45)
            (x0, y0), (x1, y1) = S0[i], E0[i]
            e = 1 - (1 - f) ** 1.6
            x, y = lerp(x0, x1, e), lerp(y0, y1, e) + .3 * math.sin(f * 7 + i)
            P.append((x, y, fh(x, y)))
            An.append(math.atan2(y1 - y0, x1 - x0) if f < .97 else math.atan2(4.6 - y1, -x1))
        Hd.set(t, P, An, 2.2)
        j = .02 * math.exp(-3 * ((b / PI) % 2))
        cam((lerp(-1.7, 1.2, ease(u)), lerp(-4.2, -4.6, u), lerp(1.2, 2.6, ease(u)) + j), (lerp(-.4, .1, u), 1.4, lerp(.75, .8, u)), 25, roll=lerp(-.07, .05, u) + j)
        return {}
    return anim


def s_what(S, T):
    """What are they doing now? He ducks with Ziad beside the road; right before their noses an endless row goes by with brown clumps held high."""
    fh, GD, tick = A.garden([(-3.2, 3.4, 0, 1.6), (3.3, 3.4, 0, 1.6), (0, 5.4, 0, 2.2)], seed=25)
    b, z = A.burghi(), A.ziad((.62, .55, fh(.6, .5)), -.15)
    a0 = A.Ant(.62)
    AN = [a0] + [A.clone(a0) for _ in range(4)]
    MM = [A.tuft(i + 1) for i in range(5)]
    for i, o in enumerate(MM):
        o.scale = (.24 + .03 * (i % 3),) * 3

    def anim(t, lt, u):
        tick(t)
        for i, (a, o) in enumerate(zip(AN, MM)):
            x = -3.4 + (lt * 1.15 + i * 1.4) % 7.0
            a.put(x, -.95 + .06 * math.sin(i * 3), fh(x, -.9), .0)
            a.set(t + i * .3, 1.3, pitch=-.2, jaw=.4, blink=(lt + i * .5) % 2.3)
            bpy.context.view_layer.update()
            o.location = a.H.matrix_world @ Vector((.42, 0, .20))
            o.rotation_euler = (.2 * math.sin(lt * 5 + i), .3, i)
        l = math.sin(lt * 1.6)
        bu(T, t, lt, b, -.50, .45, .1 + .3 * l, z=fh(-.5, .4) + .02, look=(.6 * l, -.4), wide=.6, brow=.3, nod=.12, arms=(1.0, 1.5), blink=lt - 1.)
        A.jiggle(t, .8)
        zi(T, t, z, (.20, -.32, 1.02, -1., .3), (-.22, -.32, 1.0, -1., .3), 1., brows=.4, yaw=.35 * l, pitch=.12, blink=lt - 1.5)
        cam((lerp(1.2, -.6, ease(u)), lerp(-3.9, -3.4, u), lerp(1.7, 1.4, u)), (.05, 0, .98), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_pluck(S, T):
    """They pull out every ill piece and throw it far away: two brace their legs and tug at a tuft: plop, it flies in a high arc over our heads, the next one already sits in the jaws; the white below is clean again."""
    fh, GD, tick = A.garden([(.2, 1.5, 0, 1.5), (3.4, 3.2, 0, 1.5), (-3.4, 3.2, 0, 1.6), (0, 5.6, 0, 2.2)], seed=26, n=44)
    P = A.stick((0, -4, 1.2), (.1, .6, .75), .75, 90, 4)
    M = A.Mould(P, .13, 4)
    AN = [A.Ant(.85), A.Ant(.85)]
    FL = [A.tuft(i + 3) for i in range(6)]

    def anim(t, lt, u):
        tick(t)
        M.set(1 - .75 * u, t)
        for i, a in enumerate(AN):
            s = (-1, 1)[i]
            f = (lt * .62 + i * .5) % 1                                                 # 0..0.6 tug, 0.6 plop, flight, back
            pl = ease(seg(f, .0, .55))
            rk = math.exp(-14 * max(0, f - .58)) * (f > .58)
            a.put(s * (1.42 + .10 * pl + .16 * rk), -.62 - .10 * pl, fh(s, -.6) + .10 * rk, (PI - .55) if s > 0 else .55)
            a.set(t, 0, pitch=.10 - .20 * pl - .5 * rk + .04 * math.sin(lt * 26) * pl * (f < .58), jaw=.25 + .5 * rk, brow=-.6 * (1 - rk), wide=.6 * rk, blink=9)
            bpy.context.view_layer.update()
            q = a.H.matrix_world @ Vector((.42, 0, .0))
            for j in range(3):
                o = FL[i * 3 + j]
                if j == 0:
                    o.location, o.scale = q, (.19 * (f < .58) + 1e-3,) * 3
                else:
                    g = seg(f, .58, 1.) if j == 1 else -1
                    o.scale = (.19 * (0 < g < 1) + 1e-3,) * 3
                    o.location = (s * lerp(1.0, 2.6, g), lerp(-.7, -2.8, g), .8 + 5.2 * g * (1 - g) + .9 * g)
                    o.rotation_euler = (g * 8, g * 5, 0)
        cam((lerp(-1.3, 1.1, ease(u)), lerp(-3.9, -3.3, u), lerp(1.0, 1.7, u)), (.05, 0, lerp(.9, .95, u)), 29, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_farmer(S, T):
    """Like a farmer who cleans his field! Burghi in a straw hat with a fork for a pitchfork heaves a brown tuft over his shoulder, wipes his forehead, and the hat slides over his eyes."""
    fh, GD, tick = A.garden([(-2.4, 2.4, 0, 1.4), (2.6, 2.4, 0, 1.4), (0, 4.8, 0, 2.1), (5, 4.6, 0, 1.6), (-5, 4.6, 0, 1.6)], seed=27)
    b = A.burghi()
    st = R.mat("str", (.72, .50, .12), .85, bump=.9, bscale=30, col2=(.50, .31, .06), cscale=9)
    hd = bpy.data.objects["b_head"]
    h = K.empty("hat", (0, 0, .30), hd)
    V.lathe("hat", [(.0, .24), (.14, .235), (.20, .20), (.225, .06), (.24, .03), (.40, .02), (.58, -.03), (.60, -.015), (.40, .045), (.26, .055)], st, h, n=60)
    K.tube("hat", [(.232 * math.cos(a), .232 * math.sin(a), .065) for a in np.linspace(0, 2 * PI, 40)], .020, R.mat("hbd", (.30, .08, .01), .7), h)
    F = K.empty("frk", (.62, -.42, 0))
    me = A.SPOON()
    K.tube("frk", [(0, 0, 0), (0, 0, 1.0)], .025, me, F, [1.1, .7])
    K.tube("frk", [(-.13, 0, 1.18), (-.10, 0, 1.06), (0, 0, 1.0), (.10, 0, 1.06), (.13, 0, 1.18)], .028, me, F)
    for x in (-.13, -.045, .045, .13):
        K.tube("frk", [(x, 0, 1.06), (x, -.01, 1.24), (x, .02, 1.44)], .018, me, F, [1.2, 1., .4])
    o = A.tuft(5)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .30, .48))
        bu(T, t, lt, b, -.05, -.15, .25, z=fh(0, -.1) + .02, look=(.3, .1), wide=.3, brow=.6, nod=.08 + .10 * seg(u, .78, .84), arms=(1.3 + 1.0 * seg(u, .5, .6), 1.5 + .9 * k), blink=lt - .8)
        h.rotation_euler = (.06 + .42 * ease(seg(u, .80, .86)), .05 * math.sin(lt * 3), 0)
        h.location.z = .30 - .10 * ease(seg(u, .80, .86))
        A.jiggle(t, 1.)
        F.location = (.62, -.42, fh(.6, -.4) + .12 + .25 * k)
        F.rotation_euler = (0, lerp(.75, -.45, k), .2)
        bpy.context.view_layer.update()
        q = F.matrix_world @ Vector((0, 0, 1.36))
        g = seg(u, .42, .75)
        o.location = q.lerp(Vector((-2.6, .4, .2)), g) + Vector((0, 0, 3.2 * g * (1 - g)))
        o.scale = (.24 * (1 - seg(g, .9, 1)) + 1e-3,) * 3
        o.rotation_euler = (g * 7, 0, g * 4)
        cam((lerp(1.1, -.6, ease(u)), lerp(-3.5, -3.0, u), lerp(1.1, 1.5, u)), (0, 0, 1.12), 29, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_white(S, T):
    """And they have a stranger weapon. We dive below an ant that rears up: her whole breast is powdered white; Ziad's finger comes near to it."""
    fh, GD, tick = A.garden([(-3.0, 3.0, 0, 1.5), (3.0, 3.2, 0, 1.5), (0, 5.4, 0, 2.2)], seed=28)
    a = A.Ant(2.0, white=True)
    z = A.ziad((-1.15, -.25, fh(-1.1, -.2)), .95)
    K.light("AREA", (-.4, -2.6, .5), 90, (1, .86, .58), .8, (.4, 0, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .15, .5))
        a.put(.95, .25, fh(.9, .2) + .30 * k, -PI * .74)
        a.E.rotation_euler.y = -.50 * k
        a.set(t, 0, pitch=.35 * k, feel=1.2, blink=lt - 2., look=(-.4, -.3))
        zi(T, t, z, (.34, -.42, 1.36, -1.5, .1), (-.24, -.30, 1.02, -1.1, .3), ease(seg(u, .35, .55)), brows=.7, yaw=.12, pitch=-.08, blink=lt - 1.4)
        cam((lerp(-1.6, .1, ease(u)), lerp(-3.8, -3.0, ease(u)), lerp(1.5, .85, ease(u))), (lerp(-.1, .25, u), 0, lerp(1.1, 1.2, u)), 29, roll=lerp(.05, -.07, u))
        return {}
    return anim


def s_sugar(S, T):
    """I thought it was sugar! He holds a cup of tea and a spoon, just about to take some off her; she looks down at the spoon, he puts it behind his back."""
    fh, GD, tick = A.garden([(-2.9, 2.8, 0, 1.5), (2.8, 3.2, 0, 1.6), (0, 5.4, 0, 2.2)], seed=29)
    b = A.burghi()
    a = A.Ant(1.75, white=True)
    cu = R.mat("cup", (.80, .52, .08), .25, coat=1.)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(.0, .0), (.07, .0), (.10, .03), (.125, .16), (.115, .16), (.09, .035), (.0, .02)], cu, CP, n=40)
    K.tube("cup", [(.115, 0, .13), (.18, 0, .12), (.18, 0, .05), (.10, 0, .04)], .014, cu, CP)
    K.prim("cylinder", "tea", R.mat("tea", (.20, .055, .005), .05, coat=1.), CP, loc=(0, 0, .125), radius=.112, depth=.006, vertices=40)
    SP = K.empty("spn", (0, 0, 0))
    K.tube("spn", [(-.24, 0, .02), (0, 0, 0)], .010, A.SPOON(), SP)
    K.prim("uv_sphere", "spn", A.SPOON(), SP, loc=(.05, 0, 0), scale=(.06, .040, .015), segments=30, ring_count=16)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .50, .62))
        bu(T, t, lt, b, -.55, -.35, .75 - .5 * k, z=fh(-.5, -.3) + .02, look=(lerp(.7, -.2, k), .2 * k), wide=.4 + .6 * k, brow=lerp(.6, -.6, k), tilt=.06 * math.sin(lt * 3), arms=(1.5, 1.7 - .8 * k), blink=lt - .7)
        A.jiggle(t, .7)
        a.put(1.35, .15, fh(1.3, .1) + .12, PI + .35)
        a.E.rotation_euler.y = -.22
        a.set(t, 0, pitch=.10 + .22 * k, yaw=-.15, blink=lt - 1.8, brow=-.2 * k, look=(0, -.5 * k), wide=.3 * k)
        CP.location, CP.rotation_euler = (-.88, -.78, fh(-.9, -.8) + .72 + .02 * math.sin(lt * 4)), (.08 * math.sin(lt * 3), 0, 2.6)
        SP.location = Vector((.10, -.62, 1.02)).lerp(Vector((-.62, -.05, .80)), k) + Vector((.12 * ease(seg(u, .1, .4)) * (1 - k), 0, 0))
        SP.rotation_euler = (0, .15, .15 + 2.5 * k)
        cam((lerp(-1.0, .6, ease(u)), lerp(-3.4, -2.9, u), lerp(1.2, 1.35, u)), (.08, 0, 1.1), 30, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_drug(S, T):
    """These are bacteria. We are smaller than dust: on the plate of the breast stands a forest of white threads; from their tips golden drops loosen and rain down on the brown thief; where a drop lands, he shrinks into a knot."""
    K.world((.030, .022, .008), 1)
    K.light("AREA", (-4, -4, 6), 700, (1, .84, .50), 2, (0, 1, .5)).visible_glossy = False
    K.light("AREA", (5, 2, 4), 420, (.45, 1, .55), 2, (0, 1, .5)).visible_glossy = False
    f0 = lambda x, y: .22 * K.fbm(x * .5, y * .5, 3, 4)
    n, m = 110, 80
    v = [(lerp(-8, 8, i / (n - 1)), lerp(-4, 9, j / (m - 1))) for j in range(m) for i in range(n)]
    K.mesh("pla", [(x, y, f0(x, y)) for x, y in v], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], R.mat("pla", (.38, .10, .016), .35, coat=.6, bump=.5, bscale=9))
    wm = R.mat("bac", (.93, .88, .68), .5, sss=.4, coat=.3, emit=(1, .84, .5), es=.07)
    gm = K.pbr("drg", (1, .58, .06), .08, coat=1., emit=(1, .42, .02), es=.18)
    q = random.Random(3)
    TP = []
    for i in range(46):                                                                # threads like corals, on the left half and behind
        x, y = q.uniform(-5.5, -.4) if i < 26 else q.uniform(-5.5, 6), q.uniform(-.6, 3) if i < 26 else q.uniform(4, 7.5)
        h = q.uniform(1.0, 2.1)
        P = [(x + .22 * math.sin(3 * f + i) * f, y + .1 * math.sin(4 * f + i * 2), f0(x, y) + h * f) for f in np.linspace(0, 1, 7)]
        K.tube("bac", P, .085, wm, None, [1.4, 1.1, 1, 1, 1, 1, 1.2])
        for k in range(3):
            a = q.uniform(0, 6.3)
            p = P[2 + k]
            e = (p[0] + .42 * math.cos(a), p[1] + .3 * math.sin(a), p[2] + .38)
            K.tube("bac", [p, (lerp(p[0], e[0], .6), lerp(p[1], e[1], .6), p[2] + .12), e], .06, wm, None, [1.1, 1, 1.1])
            if i < 26:
                TP.append(e)
        if i < 26:
            TP.append(P[-1])
    MT = []
    T0 = [A.tuft(i + 1, 90) for i in range(3)]
    for i in range(24):
        o = T0[i % 3].copy()
        bpy.context.scene.collection.objects.link(o)
        x, y = q.uniform(.6, 5), q.uniform(-.8, 3.2)
        MT.append((o, x, y, q.uniform(.34, .62), .12 + .62 * (x - .6) / 4.4 + .1 * q.random()))
        o.rotation_euler = (0, 0, q.uniform(0, 6))
    q.shuffle(TP)
    d0 = K.prim("uv_sphere", "drg", gm, None, loc=(0, 0, -50), radius=1, segments=26, ring_count=18)
    DR = []
    for i in range(48):
        o = d0.copy()
        bpy.context.scene.collection.objects.link(o)
        _, x, y, r, w = MT[i % 24]
        DR.append((o, Vector(TP[i % len(TP)]), Vector((x + q.uniform(-.2, .2), y + q.uniform(-.2, .2), f0(x, y) + .3)), w + .16 * (i // 24)))

    def anim(t, lt, u):
        for o, x, y, r, w in MT:
            k = ease(seg(u, w, w + .22))
            o.location = (x, y, f0(x, y) + .1)
            o.scale = (r * (1 - .72 * k) * (1 + .04 * math.sin(lt * 5 + x)), r * (1 - .72 * k), r * (1 - .80 * k))
            o.rotation_euler.z += 0
        for o, a, b, w in DR:
            f = seg(u, w - .16, w + .02)
            g = seg(u, w - .34, w - .16)
            o.location = a.lerp(b, f) + Vector((0, 0, 1.5 * f * (1 - f) + .05))
            o.scale = (max(1e-4, .115 * g * (1 - seg(u, w + .02, w + .05))),) * 3
        cam((lerp(-2.2, 1.9, ease(u)), lerp(-4.6, -3.8, u), lerp(1.5, 2.3, u)), (lerp(-.6, 1.3, ease(u)), 1, .75), 26, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_shop(S, T):
    """A pharmacy... on the breast of an ant?! In his head it is already open: the ant stands like a house, an awning on her breast, shelves with little bottles, a bell; he puts a coin on the counter."""
    fh, GD, tick = A.garden([(-3.2, 3.2, 0, 1.5), (3.3, 3.4, 0, 1.6), (0, 5.6, 0, 2.2)], seed=31)
    a = A.Ant(2.0, white=True)
    b = A.burghi()
    wd = R.mat("wod", (.42, .19, .035), .6, coat=.4, bump=.4, bscale=12)
    S_ = K.empty("shp", (0, 0, 0))
    K.prim("cube", "shp", wd, S_, loc=(0, 0, .62), scale=(.62, .20, .04), size=2, bevel=.01)
    K.prim("cube", "shp", wd, S_, loc=(0, .10, .30), scale=(.58, .10, .30), size=2, bevel=.01)
    for z_ in (1.0, 1.32):
        K.prim("cube", "shp", wd, S_, loc=(0, .16, z_), scale=(.55, .08, .02), size=2, bevel=.006)
    for s in (-1, 1):
        K.prim("cube", "shp", wd, S_, loc=(s * .58, .10, .98), scale=(.03, .10, .66), size=2, bevel=.008)
    A1, A2 = R.mat("aw1", (.08, .34, .10), .8, bump=.3, bscale=40), R.mat("aw2", (.90, .72, .28), .8, bump=.3, bscale=40)
    for i in range(9):
        x = -.62 + 1.24 * (i + .5) / 9
        K.mesh("awn", [(x - .069, .10, 1.72), (x + .069, .10, 1.72), (x + .069, -.38, 1.48), (x - .069, -.38, 1.48), (x + .05, -.39, 1.39), (x, -.39, 1.36), (x - .05, -.39, 1.39)], [(0, 1, 2, 3), (3, 2, 4, 5, 6)], (A1, A2)[i % 2], S_).modifiers.new("t", "SOLIDIFY").thickness = .012
    q = random.Random(2)
    CO = [(.62, .30, .02), (.10, .42, .12), (.75, .55, .06), (.45, .14, .02)]
    for z_ in (1.02, 1.34):
        for i in range(8):
            c = q.randrange(4)
            m = K.pbr("bt%d" % c, CO[c], .08, coat=1., emit=CO[c], es=.12)
            h = q.uniform(.10, .18)
            V.lathe("btl", [(.0, .0), (.042, .0), (.046, .02), (.046, h * .65), (.018, h * .85), (.018, h), (.0, h)], m, S_, n=26).location = (-.46 + .13 * i, .12, z_)
    K.prim("uv_sphere", "bel", K.pbr("gol", (.95, .62, .12), .2, 1.), S_, loc=(.42, -.05, .67), scale=(.07, .07, .05), segments=30, ring_count=16)
    co = K.prim("cylinder", "coi", K.pbr("gol", (.95, .62, .12), .2, 1.), None, loc=(0, 0, 0), radius=.055, depth=.014, vertices=40)

    def anim(t, lt, u):
        tick(t)
        p = 1 + .25 * math.exp(-6 * seg(u, 0, .4)) * math.sin(seg(u, 0, .4) * 22)
        a.put(.95, 1.15, fh(.9, 1.1) + .42, -PI * .60)
        a.E.rotation_euler.y = -.42
        a.set(t, 0, pitch=.35, feel=1.1, look=(-.3, -.4), wide=.2, blink=lt - 1.6)
        S_.location, S_.rotation_euler, S_.scale = (.78, -.15, fh(.8, -.1)), (0, 0, -.12), (1, 1, ease(seg(u, .0, .10)) * p + 1e-3)
        k = ease(seg(u, .45, .6))
        bu(T, t, lt, b, -.65, -.45, .85, z=fh(-.6, -.4) + .02, look=(.6, .3), wide=1., brow=.7, tilt=.08 * math.sin(lt * 4), arms=(1.6 + .5 * math.sin(lt * 5), 1.4 + .5 * k), blink=lt - 1.3)
        A.jiggle(t, 1.)
        co.location = Vector((-.12, -.75, 1.0)).lerp(Vector((.45, -.42, .69)), k) + Vector((0, 0, .35 * math.sin(PI * k)))
        co.rotation_euler = (1.2 * (1 - k) + 6.28 * k * 1, 0, .4)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.9, -3.3, u), lerp(1.2, 1.5, u)), (.2, 0, 1.2), 29, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_dish(S, T):
    """We ourselves only for about a hundred years: the ants' tunnel opens on a table in London, 1928: a glass dish as big as a lake, blue-green mould in it, and round it a clear ring where nothing grows; Ziad and Burghi stand at its edge under an old lamp."""
    K.world((.030, .020, .008), 1)
    tb = R.mat("tbl", (.26, .10, .022), .35, coat=.6, bump=.4, bscale=5, col2=(.14, .05, .012), cscale=2)
    K.prim("plane", "tbl", tb, None, loc=(0, 6, -.25), size=60)
    gl = K.pbr("gla", (.88, .95, .80), .03, coat=1., alpha=.22)
    V.lathe("dsh", [(5.2, -.22), (5.35, -.18), (5.35, .55), (5.22, .55), (5.22, -.08), (0, -.10)], gl, None, n=160).location = (0, 5.2, 0)
    ag = R.mat("aga", (.66, .43, .07), .12, coat=1., sss=.4, bump=.12, bscale=6)
    K.prim("cylinder", "aga", ag, None, loc=(0, 5.2, -.02), radius=5.20, depth=.16, vertices=160)
    L.blob(None, (.7, 4.9, .08), 1.05, R.mat("pnc", (.05, .30, .17), .95, bump=1., bscale=22, col2=(.20, .46, .24), cscale=4), 3, .22, .25, 5).scale.z = .30
    wr = L.blob(None, (.7, 4.9, .055), 1.32, R.mat("pnw", (.86, .84, .66), .95, bump=1., bscale=22), 4, .10, .12, 5)
    wr.scale.z = .15
    sm = R.mat("stp", (.90, .74, .30), .3, coat=.7, sss=.3)
    s0 = K.prim("uv_sphere", "stp", sm, None, loc=(0, 0, -40), radius=1, segments=20, ring_count=12)
    q = random.Random(8)
    ST = []
    for _ in range(900):
        a, r = q.uniform(0, 6.3), 5.0 * math.sqrt(q.random())
        x, y = r * math.cos(a), 5.2 + r * math.sin(a)
        d = math.hypot(x - .7, y - 4.9)
        if d < 1.55:
            continue
        o = s0.copy()
        bpy.context.scene.collection.objects.link(o)
        w = q.uniform(.06, .13) * (.45 if d < 2.5 else 1)
        o.location, o.scale = (x, y, .06), (w, w, w * .45)
        ST.append((o, d, w))
    lb = K.light("POINT", (-2.6, 4.6, 5.2), 900, (1, .70, .32), .5)
    lb.visible_glossy = False
    K.light("AREA", (4, -3, 4), 260, (.55, 1, .60), 2, (0, 3, 0)).visible_glossy = False
    K.light("AREA", (-3, -4, 4), 260, (1, .80, .46), 2, (0, 0, 1)).visible_glossy = False
    b, z = A.burghi(), A.ziad((-.95, -1.05, -.25), .55)
    V.lathe("btl", [(0, 0), (1.0, 0), (1.1, .1), (1.1, 2.6), (.45, 3.4), (.45, 4.4), (0, 4.4)], K.pbr("bgl", (.38, .15, .012), .05, coat=1., alpha=.75), None, n=80).location = (-6.4, 11.5, -.25)
    V.lathe("btl", [(0, 0), (.8, 0), (.9, .1), (.9, 2.0), (.4, 2.7), (.4, 3.6), (0, 3.6)], K.pbr("bg2", (.10, .30, .05), .05, coat=1., alpha=.75), None, n=80).location = (6.8, 12, -.25)

    def anim(t, lt, u):
        k = ease(seg(u, .25, .8))
        for o, d, w in ST:                                                              # the ring clears: nothing lives near the mould
            s = 1 - seg(1.55 + 1.35 * k - d, 0, .35)
            o.scale = (max(1e-4, w * s), max(1e-4, w * s), w * .45 * s + 1e-4)
        zi(T, t, z, (.40, -.34, 1.34, -1.5, .1), (-.30, -.30, 1.02, -1.1, .3), ease(seg(u, .1, .3)), brows=.6, yaw=-.35 + .3 * math.sin(lt * .8), blink=lt - 1.9)
        bu(T, t, lt, b, .98, -.95, .2, z=-.25, look=(-.4, .1), wide=.6, brow=.4, tilt=.05 * math.sin(lt * 3), arms=(1.3, 1.6), blink=lt - 1.3)
        A.jiggle(t, .6)
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-4.6, -4.2, u), lerp(2.0, 3.0, ease(u))), (.1, 1.4, .55), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim
