"""FILM 23, scene 13: the night of the race.

Lines: (rain; hop, hop, hop, from everywhere) 0 B Ziad... the whole wood is hopping! | 1 Z this is their night. Warm rain... and everybody to the pond! | 2 B and why do they hurry like this? | 3 Z because the pond is small, and will dry out before the end of summer | 4 B and the guests of the hotel? Have they arrived? |
5 Z they are still under the ice! The lake melts after the land | 6 B that means, who slept in the warmth... is late! | 7 Z and who froze... arrived first! | 8 B hurry, groom! There is a road before you! | (a car far off; Burghi's lantern; stop) 9 B stop! A wedding procession is crossing!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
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
SOURCES = [(1, 1, "Forest Society"), (3, 3, "National Park Service"), (5, 5, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .48
    m3 = w(3) + (e(3) - w(3)) * .45
    return [dict(t0=0, f=live(s_rain)), dict(t0=w(0) - .3, f=live(s_all)), dict(t0=w(1) - .3, f=live(s_night)), dict(t0=m1, f=live(s_stream)), dict(t0=w(2) - .3, f=live(s_car)), dict(t0=w(3) - .3, f=live(s_small)), dict(t0=m3, f=live(s_dry)), dict(t0=w(4) - .3, f=live(s_guests)), dict(t0=w(5) - .3, f=live(s_ice)),
            dict(t0=w(6) - .3, f=live(s_late)), dict(t0=w(7) - .3, f=live(s_first)), dict(t0=w(8) - .3, f=live(s_road)), dict(t0=e(8) + .1, f=live(s_lights)), dict(t0=w(9) - .3, f=live(s_stop)), dict(t0=w(9) + 1.05, f=live(s_cross))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def wet(seed=1, k=1., clear=2.0, near=3.6, trees=12, n=520, box=((-4, 4), (-1.6, 7), 4.6)):
    """The wood in warm night rain: green ground that shines, long threads of rain. Returns (h, rain(t))."""
    h = X.wood("green", "rainy", k, seed, trees=trees, clear=clear, near=near)
    for i in range(9):
        q = random.Random(seed * 10 + i)
        x, y = q.uniform(-2.6, 2.6), q.uniform(-.4, 4.)
        K.prim("uv_sphere", "pu", K.pbr("pud", (.05, .08, .05), .02, coat=1.), None, loc=(x, y, h(x, y) - .012), scale=(q.uniform(.25, .6), q.uniform(.15, .35), .035), segments=44, ring_count=14)
    R_ = X.Fall(n, box, kind="rain", seed=seed)
    return h, R_


class Hop:
    """A crowd of frogs that hop from a to b, each on its own path. set(t)."""

    def __init__(self, P, h, s=.5, sp=.75, bow=0, seed=1):
        q = random.Random(seed)
        self.h = h
        self.F = []
        for i, (a, b) in enumerate(P):
            k = q.uniform(.8, 1.15)
            self.F.append((X.Frog((0, 0, 0), 0, s * k, bow=i < bow, simple=True, dark=i), Vector((*a, 0)), Vector((*b, 0)), q.random(), sp * q.uniform(.8, 1.25), k))

    def set(self, t):
        for f, a, b, p, v, k in self.F:
            L_ = (b - a).length
            hp = .55 * k
            n = max(1, round(L_ / hp))
            g = (t * v / L_ + p) % 1
            i = int(g * n)
            r = g * n - i
            j = seg(r, .30, .92)
            c = a.lerp(b, (i + ease(j)) / n)
            f.E.location = (c.x, c.y, self.h(c.x, c.y) + .72 * k * j * (1 - j) * 1.6)
            d = b - a
            f.E.rotation_euler = (lerp(-.35, .30, j) * (0 < j < 1), 0, math.atan2(d.x, -d.y))
            f.set(ice=0, leap=math.sin(PI * j) ** .7, breathe=t * 7 + p * 9)


def s_rain(S, T):
    """Rain. Very low between fern leaves and drops; one frog lands with a plop in a puddle before the lens, looks round, goes; a second; a third; a tenth."""
    h, R_ = wet(1, 1.1)
    HP = Hop([((-2.8, .2), (2.8, .55)), ((-2.6, 1.0), (2.9, .9)), ((2.7, 1.8), (-2.7, 1.3)), ((-2.9, 2.2), (2.6, 1.9)), ((-1.2, 4.), (1.0, -.9)), ((1.5, 4.2), (-1.4, -.7)), ((-2.6, 3.), (2.7, 2.6))], h, .85, 1.5, seed=3)
    A.key(1.0, (0, .3, .4), warm=(1, .72, .36))
    CL, LL, fl = X.candlelamp((1.15, 1.6, h(1.1, 1.6)), watt=60)
    n = 60
    SP = W.Dots(n, (.86, .92, .66), .5, "rsp")
    r_ = np.random.default_rng(3).random((n, 4))

    def anim(t, lt, u):
        R_(t, 1.)
        HP.set(t)
        f = (t * 2.6 + r_[:, 0]) % 1
        x, y = 4.4 * (r_[:, 1] - .5), 3 * r_[:, 2] - .5
        SP.set(np.column_stack([x, y, .03 + .30 * f * (1 - f)]), .004 + .006 * r_[:, 3] * (1 - f))
        cam((lerp(-.75, .55, ease(u)), lerp(-1.15, -1.35, u), lerp(.20, .42, u)), (lerp(-.05, .1, u), .9, lerp(.26, .30, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_all(S, T):
    """The whole wood is hopping! Burghi under an umbrella of a giant leaf; before, behind, over him, through his umbrella: frogs; one lands on his head."""
    h, R_ = wet(2, 1.05)
    b = X.burghi(hat=False)
    HP = Hop([((-2.6, -.1), (2.6, .1)), ((2.7, .95), (-2.6, .9)), ((-2.6, 1.5), (2.7, 1.7)), ((-2.7, 2.6), (2.6, 2.2)), ((2.6, 3.2), (-2.6, 2.9))], h, .85, 1.6, seed=5)
    G = X.Frog((0, 0, 0), .2, .72, simple=True)
    UM = K.empty("um", (0, 0, 0))
    X.leaf(UM, (0, 0, .62), .56, 2, rot=(0, 0, .3), seed=3, curl=-.18)
    K.tube("um", [(0, 0, -.1), (.02, 0, .3), (0, 0, .62)], .014, mat("stk", (.12, .25, .05), .7), UM)
    A.key(1.15, (0, .3, 1.1), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, 1.)
        HP.set(t)
        g = math.sin(lt * 5)
        j = seg(u, .42, .62)
        bu(T, t, lt, b, .0, .45, .35 * math.sin(lt * 2.6), z=h(0, .4), look=(.6 * math.sin(lt * 3.4), lerp(-.3, .6, seg(u, .62, .7))), wide=1.05, brow=1, tilt=.05 * g - .10 * math.sin(PI * seg(u, .60, .74)), arms=(1.5, 2.25), blink=9)
        bpy.context.view_layer.update()
        UM.location, UM.rotation_euler = claw(1) + Vector((.0, -.03, .0)), (.10 * g, -.30 + .06 * g, 0)
        hd = bpy.data.objects["b_head"].matrix_world @ Vector((0, .02, .40))
        a = Vector((-1.9, -.1, h(-1.9, 0)))
        G.E.location = a.lerp(hd, ease(j)) + Vector((0, 0, 1.6 * j * (1 - j)))
        G.E.rotation_euler = (0, 0, lerp(1.4, .1, j))
        G.set(ice=0, leap=math.sin(PI * j) ** .7, breathe=t * 6)
        cam((lerp(.8, -.5, ease(u)), lerp(-2.0, -1.8, u), lerp(.75, 1.15, u)), (0, .4, lerp(.98, 1.10, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_night(S, T):
    """This is their night. Warm rain. Ziad, face up, eyes half closed, both palms open, rain runs over him; on each palm for a moment a frog as on a springboard."""
    h, R_ = wet(3, 1.05)
    z = X.ziad((0, 0, 0), 0, cap=False)
    HP = Hop([((-2.6, 1.3), (2.7, 1.5)), ((2.6, 2.2), (-2.6, 2.0)), ((-2.6, 3.1), (2.6, 3.2))], h, .85, 1.5, seed=7)
    G = [X.Frog((0, 0, 0), 0, .60, simple=True, dark=i) for i in range(2)]
    A.key(1.2, (0, .3, 1.3), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, 1.)
        HP.set(t)
        g = math.sin(lt * 1.7)
        z.location, z.rotation_euler = (0, .35, h(0, .3)), (0, 0, .06 * g)
        p = [seg(u, .10, .40), seg(u, .45, .75)]
        d = [-.06 * math.sin(PI * seg(q, .40, .60)) for q in p]
        zi(T, t, z, (.42, -.24, 1.12 + d[1], .0, .0), (-.42, -.24, 1.12 + d[0], .0, .0), 1, yaw=.10 * g, pitch=-.12 + .10 * seg(u, .1, .3), brows=.8, blink=9 if u > .12 else .3)
        for i, (f, q) in enumerate(zip(G, p)):
            s = 1 if i else -1
            H = Vector((s * .43, .09, h(0, .3) + 1.17))
            a, c = Vector((s * 2.3, -.1, .2)), Vector((-s * 1.9, -.35, .1))
            if q < .5:
                k = q * 2
                P = a.lerp(H, k) + Vector((0, 0, 1.4 * k * (1 - k)))
            else:
                k = q * 2 - 1
                P = H.lerp(c, k) + Vector((0, 0, 2.6 * k * (1 - k)))
            f.E.location, f.E.rotation_euler = P, (0, 0, -s * 1.2)
            f.set(ice=0, leap=math.sin(PI * k) ** .7, breathe=t * 6)
        cam((lerp(-.7, .5, ease(u)), lerp(-1.95, -1.75, u), lerp(1.0, 1.25, u)), (0, .3, lerp(1.18, 1.24, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_stream(S, T):
    """And everybody to the pond! From above the crowns: between the trunks a hundred small backs shine and flow like a brook towards a black mirror; lanterns hang round it."""
    h, R_ = wet(4, 1.15, clear=2.6, near=5., trees=10, n=700, box=((-6, 6), (-2, 10), 7.))
    X.pond((0, 6.6), 2.6, 1.5, z=h(0, 5) + .10, reeds=80)
    LN = X.Lanterns((-3.0, 6.2, 2.3), (3.0, 6.2, 2.3), n=8, sag=.35, r=.16, watt=26)
    q = random.Random(4)
    P = []
    for i in range(34):
        x = q.uniform(-2.4, 2.4)
        P.append(((x * 1.35, -2.4 + q.uniform(-.4, .4)), (x * .55, 5.4)))
    HP = Hop(P, h, .62, 1.7, seed=8)
    K.light("AREA", (-3, -2, 7), 420, (1, .80, .48), 3., (0, 3, 0)).visible_glossy = False

    def anim(t, lt, u):
        R_(t, .8)
        HP.set(t)
        LN.set(t, 1.)
        cam((lerp(-1.4, .8, ease(u)), lerp(-3.2, -1.2, ease(u)), lerp(3.6, 2.5, u)), (lerp(-.1, .1, u), lerp(2.6, 4.4, u), .2), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def snail(s=1.):
    """A big snail as a horse: shell in amber turns, two eyes on stalks, harness. +x is forward."""
    E = K.empty("snl", (0, 0, 0))
    E.scale = (s,) * 3
    bo = K.pbr("snb", (.42, .32, .14), .25, coat=.9, bump=.5, bscale=20, sss=.12)
    K.tube("snl", [(-.50, 0, .03), (-.28, 0, .075), (0, 0, .10), (.24, 0, .11), (.40, 0, .22), (.47, 0, .36)], .095, bo, E, [.25, .9, 1.1, 1.0, .85, .72])
    K.prim("uv_sphere", "snl", bo, E, loc=(.48, 0, .40), scale=(.080, .072, .070), segments=34, ring_count=22)
    sh = K.pbr("sns", (.52, .20, .030), .2, coat=1., bump=.3, bscale=9, col2=(.30, .09, .012), cscale=5)
    K.tube("snl", [(-.08 + (.21 - .0165 * j) * math.cos(j * .62 + 2.6), .02 * math.sin(j), .34 + (.21 - .0165 * j) * math.sin(j * .62 + 2.6)) for j in range(13)], .115, sh, E, [.75, .95, 1.05, 1.1, 1.05, 1., .95, .9, .8, .7, .6, .5, .4])
    ST = []
    for q in (-1, 1):
        o = K.tube("snl", [(.50, q * .03, .45), (.54, q * .06, .56), (.56, q * .08, .66)], .014, bo, E)
        e = K.empty("sne", (.565, q * .08, .68), E)
        K.prim("uv_sphere", "snl", X.CREAM(), e, radius=.036, segments=24, ring_count=16)
        K.prim("uv_sphere", "snl", X.INK(), e, loc=(.028, 0, 0), scale=(.014, .018, .020), segments=16, ring_count=10)
        ST.append(e)
    K.prim("torus", "snl", X.RUST(), E, loc=(.36, 0, .19), rot=(0, 1.1, 0), major_radius=.10, minor_radius=.016, major_segments=40)
    X.tie(E, (.485, -.0, .28), .7, rot=(0, 0, PI / 2))
    return E, ST


def s_car(S, T):
    """And why do they hurry like this? The wedding coach: half a walnut shell on four slices of branch, garlands, two lanterns; in front as horse a snail with a bow tie; Burghi cracks the reins; frogs overtake left and right, the groom in the coach looks at his bare wrist."""
    h, R_ = wet(5, 1.1)
    CO = K.empty("co", (0, 0, 0))
    V.lathe("co", [(0, .16), (.18, .18), (.32, .28), (.38, .44), (.36, .455), (.30, .30), (.16, .215), (0, .20)], K.pbr("wal", (.34, .17, .055), .5, coat=.5, bump=1.2, bscale=7), CO, n=70, sx=1.25, sy=.85)
    for x in (-.30, .30):
        for y in (-.30, .30):
            K.prim("cylinder", "co", X.CREAM(), CO, loc=(x, y, .13), rot=(PI / 2, 0, 0), radius=.13, depth=.05, vertices=50, bevel=.01)
            K.prim("torus", "co", X.WALN(), CO, loc=(x, y, .13), rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.018, major_segments=50)
    for i in range(20):
        a = i * PI / 10
        X.leaf(CO, (.46 * math.cos(a), .31 * math.sin(a), .45), .075, (4, 0, 2)[i % 3], rot=(.6 * math.sin(a), -.6 * math.cos(a), a), seed=i)
    F = X.Frog((0, 0, 0), 0, .62)
    SN, ST = snail(.95)
    b = X.burghi()
    RN = K.tube("rn", [(0, 0, 0)] * 4, .009, X.WALN(), None)
    HP = Hop([((-2.7, -.25), (2.8, -.15)), ((-2.7, 1.25), (2.7, 1.3)), ((-2.8, 1.9), (2.8, 2.)), ((-2.6, 2.7), (2.7, 2.6))], h, .8, 2.0, seed=9)
    A.key(1.15, (0, .3, .9), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, 1.)
        HP.set(t)
        x = lerp(-.05, .10, u)
        CO.location, CO.rotation_euler = (x - .55, .45, h(x - .5, .4)), (0, .02 * math.sin(lt * 5), 0)
        F.E.location = (x - .42, .45, h(x - .5, .4) + .25)
        F.E.rotation_euler.z = 1.0
        F.set(ice=0, look=(.4 * math.sin(lt * 2), 0), breathe=lt * 5)
        SN.location, SN.scale = (x + .62, .42, h(.6, .4)), (.95 * (1 + .05 * math.sin(lt * 3)), .95, .95)
        for i, e in enumerate(ST):
            e.rotation_euler = (0, .2 * math.sin(lt * 1.6 + i), .5 * math.sin(lt * 1.3 + i))
        g = math.sin(lt * 9)
        bu(T, t, lt, b, x - .72, .72, .95, z=h(-.7, .7) + .34, look=(.4, -.1), wide=.8, brow=lerp(.2, -.6, .5 + .5 * math.sin(lt * 3)), tilt=.06 * g, arms=(1.4, 1.7 + .4 * g), blink=lt - 1.1)
        bpy.context.view_layer.update()
        c = claw(1)
        p1 = Vector((x + .92, .34, h(.9, .3) + .24))
        A.pts(RN, [tuple(c.lerp(p1, f) + Vector((0, 0, (-.10 + .10 * g) * math.sin(PI * f)))) for f in np.linspace(0, 1, 4)])
        cam((lerp(.75, -.35, ease(u)), lerp(-2.0, -2.2, u), lerp(.75, 1.05, u)), (lerp(.12, .0, u), .4, lerp(.66, .70, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_small(S, T):
    """Because the pond is small. Ziad at the edge of the pond, a wooden rule in his hands, no longer than his arm; it is a puddle for a bath; frogs jump in from all sides, plop, the water rises and swashes over."""
    h, R_ = wet(6, 1.1, clear=2.4)
    X.pond((.25, .75), 1.05, .62, z=h(.2, .7) + .10, reeds=34, n=30)
    z = X.ziad((-.72, 1.15, h(-.7, 1.1) - .46), .75, cap=False)
    F = [X.Frog((0, 0, 0), 0, .62, bow=False, simple=True, dark=i) for i in range(6)]
    RG = [K.prim("torus", "rg", K.pbr("rgm2", (.4, .5, .3), .05, coat=1.), None, major_radius=1., minor_radius=.018, major_segments=60, minor_segments=8) for _ in range(6)]
    CL, LL, fl = X.candlelamp((-1.25, .35, h(-1.2, .3)), watt=44)
    A.key(1.1, (0, .5, .8), warm=(1, .76, .42))
    zw = h(.2, .7) + .10

    def anim(t, lt, u):
        R_(t, 1.)
        for i, (f, o) in enumerate(zip(F, RG)):
            q = (lt * .55 + i / 6) % 1
            a = i * 1.9 + .4
            P0 = Vector((.25 + 1.9 * math.cos(a), .75 + 1.3 * math.sin(a) * (1 if math.sin(a) > 0 else .75), zw))
            P1 = Vector((.25 + .35 * math.cos(a * 2), .72 + .20 * math.sin(a * 2), zw - .02))
            j = seg(q, .05, .50)
            f.E.location = P0.lerp(P1, j) + Vector((0, 0, 1.9 * j * (1 - j) - (.14 * seg(q, .50, .54))))
            d = P1 - P0
            f.E.rotation_euler = (lerp(-.4, .5, j), 0, math.atan2(d.x, -d.y))
            f.set(ice=0, leap=math.sin(PI * j) ** .7, breathe=t * 6)
            r = seg(q, .50, .95)
            o.location = (P1.x, P1.y, zw + .008)
            o.scale = (.42 * r + .01, .27 * r + .01, .5 * (1 - r) + .01)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.24, -.36, .92, .1, .3), 1, yaw=.15 * math.sin(lt * 1.5), pitch=.22, brows=.7, blink=lt - 1.2)
        cam((lerp(.95, -.25, ease(u)), lerp(-1.65, -1.85, u), lerp(1.05, 1.25, u)), (lerp(.02, .05, u), .7, lerp(.45, .48, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_dry(S, T):
    """And will dry out before the end of summer. In quick time, by day: sun after sun runs over it, the pond shrinks to a plate, to a coin, to cracked clay; the last small frog steps out in time, with a tiny suitcase of leaf."""
    h = X.wood("green", "gold", .85, 77, trees=12, clear=2.4, near=3.8)
    cl = K.pbr("cly", (.33, .23, .11), .8, bump=2.2, bscale=4, col2=(.20, .13, .06), cscale=6)
    zc = h(0, .8) + .02
    K.prim("uv_sphere", "cl", cl, None, loc=(0, .8, zc), scale=(1.55, .95, .035), segments=90, ring_count=24)
    q = random.Random(3)
    CR = []
    for i in range(26):
        a, r = i * 2.4, .25 + 1.1 * ((i * .618) % 1)
        P = [(r * math.cos(a), .8 + .6 * r * math.sin(a), zc + .034 - .012 * r)]
        for j in range(4):
            a += q.uniform(-.5, .5)
            P.append((P[-1][0] + .13 * math.cos(a * 3), P[-1][1] + .10 * math.sin(a * 3), P[-1][2]))
        CR.append((K.tube("cr", P, .010, mat("crk", (.07, .045, .02), .95), None, [.5, 1, 1, .7, .2]), r))
    wt = K.prim("cylinder", "wt", K.pbr("wtr", (.03, .16, .12), .03, coat=1., bump=.06, bscale=5), None, loc=(0, .8, zc + .05), radius=1., depth=.02, vertices=90)
    for i in range(30):
        a = i * .21
        K.prim("uv_sphere", "ms", mat("ms_0", (.13, .19, .035), .95, bump=1.6, bscale=26, col2=(.26, .24, .05), cscale=4), None, loc=(1.58 * math.cos(a), .8 + .98 * math.sin(a), zc), scale=(.22, .16, .08), segments=24, ring_count=14)
    F = X.Frog((0, 0, 0), 0, .50, bow=False)
    SC = K.empty("sc", (0, 0, 0))
    K.prim("cube", "sc", X.RUST(), SC, loc=(0, 0, .05), scale=(.065, .03, .045), size=2, bevel=.012)
    K.tube("sc", [(-.025, 0, .095), (-.02, 0, .12), (.02, 0, .12), (.025, 0, .095)], .005, X.BRASS(), SC)
    SU = K.light("SUN", (0, 0, 10), 3, (1, .80, .48), .03, (0, 0, 0))

    def anim(t, lt, u):
        p = (u * 4.2) % 1
        SU.rotation_euler = (.5, lerp(-1.2, 1.2, p), 0)
        SU.data.energy = 4 * math.sin(PI * p) ** .7
        k = 1 - ease(seg(u, .02, .80))
        wt.scale = (1.5 * k + 1e-3, .92 * k + 1e-3, 1)
        wt.location.z = zc + .030 + .012 * k
        for o, r in CR:
            o.data.bevel_factor_end = max(.002, seg((1 - k) * 1.5 - r + .1, 0, .25))
        j = seg(u, .50, 1.)
        n = 4
        i, r = int(j * n), (j * n) % 1
        x = lerp(-.05, 1.45, (min(n, i) + ease(seg(r, .3, .9)) * (i < n)) / n)
        fl = seg(r, .3, .9) * (i < n)
        y = .62 - .55 * j
        F.E.location = (x, y, zc + .035 + .40 * fl * (1 - fl))
        F.E.rotation_euler.z = 1.2
        F.set(ice=0, leap=math.sin(PI * fl) ** .7, breathe=lt * 6)
        SC.location, SC.rotation_euler = (x - .02, y - .15, F.E.location.z + .02), (0, 0, .3)
        cam((lerp(-.9, .7, ease(u)), lerp(-1.75, -1.35, u), lerp(1.25, .75, u)), (lerp(.0, .35, ease(u)), .7, lerp(.18, .16, u)), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_guests(S, T):
    """And the guests of the hotel? Have they arrived? Burghi on the ice of the big lake, rain on his umbrella leaf; he rubs a round window clean with the elbow and puts one eye to it."""
    X.air("rainy", 1.15)
    X.spruces(50, 6, y=(16, 34), w=30)
    ice = K.pbr("lic", (.28, .42, .32), .10, coat=1., bump=.3, bscale=1.8, col2=(.48, .58, .42), cscale=.5)
    K.mesh("lk", [(-30, -6, 0), (30, -6, 0), (30, 26, 0), (-30, 26, 0)], [(0, 1, 2, 3)], ice, None, smooth=False)
    K.prim("cylinder", "wn", K.pbr("lwn", (.02, .09, .07), .02, coat=1.), None, loc=(.32, -.12, .004), scale=(1.25, .85, 1), radius=.30, depth=.006, vertices=70)
    K.prim("torus", "wn", X.SNOWM(), None, loc=(.32, -.12, .0), scale=(1.25, .85, 1), major_radius=.32, minor_radius=.030, major_segments=70)
    b = X.burghi(hat=False)
    R_ = X.Fall(420, ((-4, 4), (-1.6, 7), 4.6), kind="rain", seed=9)
    UM = K.empty("um", (0, 0, 0))
    X.leaf(UM, (0, 0, .62), .56, 2, rot=(0, 0, .3), seed=3, curl=-.18)
    K.tube("um", [(0, 0, -.1), (.02, 0, .3), (0, 0, .62)], .014, mat("stk", (.12, .25, .05), .7), UM)
    LG = K.light("POINT", (.32, -.12, .15), 5, (1, .66, .28), .1)
    A.key(1.15, (0, .2, .8), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, 1.)
        k = ease(seg(u, .30, .55))
        g = math.sin(lt * 7) * (1 - seg(u, .25, .35))
        bu(T, t, lt, b, .0 + .04 * g, .42, .30, z=-.06 - .10 * k, look=(.15, -.75), wide=lerp(.6, 1.1, k), brow=.8, tilt=.10 * k, arms=(2.0, lerp(1.0 + .1 * g, .9, k)), blink=9)
        b.rotation_euler.x = lerp(.16, .52, k)
        bpy.context.view_layer.update()
        UM.location, UM.rotation_euler = claw(-1) + Vector((.0, -.03, .0)), (-.3 * k, .24, 0)
        cam((lerp(-.75, .75, ease(u)), lerp(-1.75, -1.45, u), lerp(.60, .85, u)), (lerp(.05, .14, u), .15, lerp(.80, .62, ease(u))), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_ice(S, T):
    """They are still under the ice! From below: the grey-green ceiling of ice, the round window with Burghi's huge eye in it; five hotel guests with towels and suitcases press their noses flat against the ice; one looks at the big clock, one knocks."""
    K.world((.02, .06, .05), .9)
    H_.gradient((0, 40, -8), (120, 60), [(0, (.012, .035, .025)), (.35, (.03, .12, .085)), (.6, (.06, .22, .15)), (1, (.10, .30, .20))], .9)
    ice = K.pbr("lic2", (.20, .36, .25), .20, coat=1., bump=.5, bscale=1.6, col2=(.36, .50, .34), cscale=.5, emit=(.3, .7, .45), es=.10)
    K.mesh("lk", [(-14, -5, 1.75), (14, -5, 1.75), (14, 24, 1.75), (-14, 24, 1.75)], [(3, 2, 1, 0)], ice, None, smooth=False)
    K.prim("cylinder", "wn", K.pbr("lwn2", (.55, .66, .40), .05, coat=1., emit=(.9, 1, .6), es=.55), None, loc=(.10, .72, 1.735), radius=.40, depth=.02, vertices=70)
    EY = K.empty("ey", (.10, .72, 1.70))
    K.prim("uv_sphere", "ey", X.CREAM(), EY, scale=(.30, .30, .07), segments=60, ring_count=30)
    PU = K.prim("uv_sphere", "ey", X.INK(), EY, loc=(0, 0, -.055), scale=(.12, .12, .03), segments=40, ring_count=20)
    K.terrain("bot", mat("mud", (.10, .085, .045), .95, bump=.6, bscale=5), (24, 20), 90, lambda x, y: .12 * K.fbm(x * .5, y * .5, 3, 4) - .10, None)
    F = [X.Frog((x, y, 1.55 - .02 * i), a, .78, bow=False, dark=i) for i, (x, y, a) in enumerate(((-.78, .55, .5), (-.42, 1.15, .1), (.62, 1.10, -.3), (.92, .55, -.7), (-.05, .15, .1)))]
    tw = mat("twl", (.70, .48, .12), .95, bump=1., bscale=30)
    for f in F[:3]:
        K.prim("torus", "tw", tw, f.B, loc=(.10, 0, .16), rot=(0, 1.0, 0), major_radius=.11, minor_radius=.026, major_segments=40)
    SC = K.empty("sc", (.50, .30, .62))
    K.prim("cube", "sc", X.RUST(), SC, scale=(.17, .07, .12), size=2, bevel=.03)
    K.tube("sc", [(-.06, 0, .12), (-.05, 0, .19), (.05, 0, .19), (.06, 0, .12)], .012, X.BRASS(), SC)
    BB = W.Dots(90, (.72, .90, .66), .4, "bub")
    r_ = np.random.default_rng(4).random((90, 4))
    K.light("AREA", (.1, .6, 1.6), 26, (.85, 1, .68), .6, (.1, .6, 0)).visible_glossy = False
    A.key(1.0, (0, .6, 1.1), warm=(1, .80, .48))

    def anim(t, lt, u):
        for i, f in enumerate(F):
            s = math.sin(lt * 2 + i * 1.7)
            kn = .05 * abs(math.sin(lt * 9)) if i == 4 else 0
            f.E.location.z = 1.34 + .03 * s - kn
            f.E.rotation_euler = (-.75 + .1 * s, 0, f.E.rotation_euler.z)
            f.set(ice=0, breathe=lt * 2, look=(.4 * s, .2), leap=.25 + .15 * s)
        PU.location = (.09 * math.sin(lt * 1.9), .08 * math.cos(lt * 1.4), -.055)
        SC.location.z = .62 + .05 * math.sin(lt * 1.3)
        SC.rotation_euler = (.1 * math.sin(lt), .15 * math.sin(lt * .8), .3)
        z_ = .05 + 1.68 * ((r_[:, 2] + lt * .25) % 1)
        BB.set(np.column_stack([3.4 * (r_[:, 0] - .5), 2.6 * r_[:, 1], z_]), .006 + .012 * r_[:, 3])
        cam((lerp(-.75, .65, ease(u)), lerp(-1.65, -1.35, u), lerp(.35, .55, u)), (.03, .75, lerp(1.22, 1.30, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_late(S, T):
    """That means, who slept in the warmth... is late! Burghi straightens on the ice, starts to laugh, claps his claws; under his wheel, dim through the ice, five offended faces."""
    X.air("rainy", 1.15)
    X.spruces(50, 6, y=(16, 34), w=30)
    ice = K.pbr("lic", (.28, .42, .32), .10, coat=1., bump=.3, bscale=1.8, col2=(.48, .58, .42), cscale=.5)
    K.mesh("lk", [(-30, -6, 0), (30, -6, 0), (30, 26, 0), (-30, 26, 0)], [(0, 1, 2, 3)], ice, None, smooth=False)
    K.prim("cylinder", "wn", K.pbr("lwn", (.02, .09, .07), .02, coat=1.), None, loc=(.05, -.42, .004), scale=(1.7, .75, 1), radius=.36, depth=.006, vertices=70)
    F = [X.Frog((-.36 + .20 * i, -.42 + .06 * math.sin(i * 2), -.055), .3 - .15 * i, .52, bow=False, simple=True, dark=i) for i in range(5)]
    b = X.burghi()
    R_ = X.Fall(420, ((-4, 4), (-1.6, 7), 4.6), kind="rain", seed=10)
    A.key(1.15, (0, .2, 1.), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, 1.)
        for i, f in enumerate(F):
            f.set(ice=0, look=(0, .3), breathe=lt * 3 + i, lid=.35)
        k = ease(seg(u, .05, .30))
        g = math.sin(lt * 11) * seg(u, .5, .6)
        bu(T, t, lt, b, .0, .38, .08, z=.03 * abs(g), look=(.1, lerp(-.6, .1, k)), wide=.8, brow=1, tilt=.09 * g, arms=(1.5 + .12 * g, 1.5 + .12 * g), blink=.10 if u > .62 and (lt * 1.5) % 1 < .5 else 9)
        b.rotation_euler.x = lerp(.35, -.06, k)
        cam((lerp(.75, -.45, ease(u)), lerp(-1.95, -1.75, u), lerp(1.05, .85, u)), (0, .15, lerp(.82, .86, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_first(S, T):
    """And who froze... arrived first! A finishing ribbon of leaves across the path to the pond, lanterns at both sides; in slow beats the groom flies through it, belly first; the leaves burst; Ziad waves the checkered... no: a big green leaf."""
    h, R_ = wet(8, 1.15, clear=2.4)
    X.pond((0, 3.4), 2.2, 1.1, z=h(0, 3.4) + .10, reeds=60)
    for s in (-1, 1):
        K.tube("ps", [(s * 1.0, .55, h(s, .5)), (s * 1.0, .55, 1.25)], .035, X.CREAM(), None)
    LN = X.Lanterns((-1.0, .55, 1.25), (1.0, .55, 1.25), n=5, sag=.12, r=.10, watt=16)
    z = X.ziad((0, 0, 0), 0, cap=False)
    F = X.Frog((0, 0, 0), 0, 1.0)
    G = [X.Frog((0, 0, 0), 0, .72, simple=True, bow=False, dark=i) for i in range(3)]
    LV = [X.leaf(None, (0, 0, 0), .085, (0, 4, 1)[i % 3], seed=i) for i in range(24)]
    q = np.random.default_rng(5).uniform(-1, 1, (24, 4))
    FG = K.empty("fg", (0, 0, 0))
    X.leaf(FG, (0, -.05, .36), .34, 2, rot=(PI / 2, .2, 0), seed=9)
    K.tube("fg", [(0, 0, -.12), (0, -.02, .12)], .012, mat("stk", (.12, .25, .05), .7), FG)
    A.key(1.15, (0, .3, .8), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, .35)
        LN.set(t, 1.)
        j = seg(u, .05, .85)
        x = lerp(-1.9, 2.1, j)
        x = lerp(-.15, .55, j)
        F.E.location = (x, lerp(2.6, -.55, j), h(0, .5) + .30 + 1.5 * j * (1 - j))
        F.E.rotation_euler = (lerp(-.35, .28, j), .12 * math.sin(4 * j), .20)
        F.set(ice=0, leap=.95, breathe=lt * 3)
        for i, f in enumerate(G):
            r = (lt * .9 + i / 3) % 1
            f.E.location = ((-.55, .35, -.1)[i], lerp(3.2, 2.0, u) + .3 * i - .5 * r, h(0, 2.5) + .10 + 1.1 * r * (1 - r))
            f.set(ice=0, leap=math.sin(PI * r) ** .7)
        hit = seg(u, .50, 1.)
        for i, o in enumerate(LV):
            x0 = -.96 + 1.92 * i / 23
            o.location = (x0 + .55 * q[i, 0] * hit, .55 - (1.3 + .5 * q[i, 1]) * hit * math.exp(-1.2 * abs(x0 - .2)), h(0, .5) + .56 + (.55 + .3 * q[i, 2]) * hit * math.exp(-1.2 * abs(x0 - .2)) - .5 * hit * hit)
            o.rotation_euler = (PI / 2 + 4 * q[i, 3] * hit, .6 * math.sin(i) + 3 * q[i, 1] * hit, q[i, 2] * 3 * hit)
        g = math.sin(lt * 8)
        z.location, z.rotation_euler = (-1.42, .75, h(-1.4, .7)), (0, 0, .75)
        zi(T, t, z, (.36, -.24, 1.40 + .10 * g, .1, .6), (-.30, -.22, 1.1, .1, .3), 1, yaw=.2, pitch=.05, brows=1, blink=lt - 1.3)
        bpy.context.view_layer.update()
        FG.location = z.matrix_basis @ Vector((.37, -.29, 1.44 + .10 * g))
        FG.rotation_euler = (0, .35 * g, .4)
        cam((lerp(.95, -.15, ease(u)), lerp(-1.85, -2.1, u), lerp(.42, .72, u)), (lerp(-.12, -.18, u), .5, lerp(.72, .80, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def street(h):
    """A country road across the picture: wet asphalt, a pale middle line, two banks."""
    K.mesh("rd", [(-30, 1.0, .10), (30, 1.0, .10), (30, 3.6, .10), (-30, 3.6, .10)], [(0, 1, 2, 3)], K.pbr("rda", (.030, .034, .026), .10, coat=1., bump=.4, bscale=7), None, smooth=False)
    for s, y in ((0, 1.0), (1, 3.6)):
        K.mesh("rd", [(-30, y, .10), (30, y, .10), (30, y + (.5 if s else -.5), -.1), (-30, y + (.5 if s else -.5), -.1)], [(0, 1, 2, 3)], mat("rdb", (.10, .085, .045), .95, bump=1., bscale=8), None, smooth=False)
    for i in range(-9, 10):
        K.prim("cube", "rd", K.pbr("rdl", (.62, .52, .26), .5, coat=.5), None, loc=(1.6 * i, 2.3, .101), scale=(.42, .045, .003), size=2)


def s_road(S, T):
    """Hurry, groom! There is a road before you! Behind the last bush the wood ends: a black, shining band; the groom sits at its edge, tiny; Burghi with the lantern skids to a stop behind him, arms wide."""
    h, R_ = wet(9, 1.1, clear=5.2, near=6.5)
    street(h)
    F = X.Frog((.10, .62, .10), PI - .3, .80)
    b = X.burghi()
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=55, s=1.05)
    A.key(1.1, (0, .6, .9), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, 1.)
        F.set(ice=0, breathe=lt * 6, look=(.4 * math.sin(lt * 2), 0))
        k = ease(seg(u, .0, .30))
        g = math.sin(lt * 6)
        bu(T, t, lt, b, lerp(-1.4, -.55, k), .35, lerp(1.2, .75, k), z=.02, look=(.4, -.2), wide=1.1, brow=1, tilt=-.20 * math.sin(PI * seg(u, .1, .45)) + .03 * g, arms=(2.0, 1.9), blink=9)
        bpy.context.view_layer.update()
        CL.location = claw(1) + Vector((.04, -.05, -.38))
        CL.rotation_euler = (0, .3 * g * (1 - .6 * u), 0)
        cam((lerp(-.5, .75, ease(u)), lerp(-1.75, -1.35, u), lerp(1.15, .75, u)), (lerp(-.2, .0, u), .9, lerp(.65, .55, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


class Car:
    """A round old car in saffron: big round lamps, chrome smile. Nose to +x, 2.6 long. set(on, roll)."""

    def __init__(self, s=1.):
        E = self.E = K.empty("car", (0, 0, 0))
        E.scale = (s,) * 3
        bo = K.pbr("cab", (.62, .30, .025), .18, coat=1.)
        gl = K.pbr("cag", (.03, .09, .07), .04, coat=1.)
        K.prim("cube", "ca", bo, E, loc=(0, 0, .52), scale=(1.28, .56, .25), size=2, bevel=.20)
        K.prim("cube", "ca", bo, E, loc=(-.18, 0, .92), scale=(.66, .47, .27), size=2, bevel=.20)
        K.prim("cube", "ca", gl, E, loc=(-.18, 0, .93), scale=(.672, .40, .17), size=2, bevel=.12)
        for y in (-1, 1):
            K.prim("cube", "ca", gl, E, loc=(-.18, y * .03, .93), scale=(.52, .455, .17), size=2, bevel=.10)
        K.prim("cube", "ca", X.STEEL(), E, loc=(1.30, 0, .36), scale=(.05, .52, .055), size=2, bevel=.03)
        self.la = K.pbr("cal", (1, .85, .5), .2, emit=(1, .80, .42), es=6.)
        self.W, self.L = [], []
        for y in (-1, 1):
            K.prim("uv_sphere", "ca", self.la, E, loc=(1.24, y * .36, .60), scale=(.06, .125, .125), segments=36, ring_count=22)
            K.prim("torus", "ca", X.STEEL(), E, loc=(1.26, y * .36, .60), rot=(0, PI / 2, 0), major_radius=.13, minor_radius=.02, major_segments=44)
            l = K.light("SPOT", (1.36, y * .36, .60), 0, (1, .82, .48), .06, None, E, angle=44, blend=.6)
            l.rotation_euler = (0, -PI / 2 + .10, 0)
            self.L.append(l)
            for x in (-.80, .80):
                w = K.empty("cw", (x, y * .50, .24), E)
                K.prim("cylinder", "ca", X.INK(), w, rot=(PI / 2, 0, 0), radius=.24, depth=.16, vertices=60, bevel=.04)
                K.prim("cylinder", "ca", X.STEEL(), w, loc=(0, y * .075, 0), rot=(PI / 2, 0, 0), radius=.13, depth=.03, vertices=40, bevel=.01)
                self.W.append(w)

    def set(self, on=1., roll=0., watt=420):
        for l in self.L:
            l.data.energy = watt * on
        for w in self.W:
            w.rotation_euler.y = roll


def s_lights(S, T):
    """A car, far off. Low on the wet road: two amber lights grow at the end of the world, their reflections run like two rails towards the lens; between them, black, the small outline of a frog in the middle of the lane."""
    X.air("rainy", .8)
    K.mesh("rd", [(-1.9, -8, 0), (1.9, -8, 0), (1.9, 60, 0), (-1.9, 60, 0)], [(0, 1, 2, 3)], K.pbr("rda", (.030, .034, .026), .10, coat=1., bump=.4, bscale=7), None, smooth=False)
    g_ = mat("rdg", (.055, .10, .025), .95, bump=1.2, bscale=14)
    for s in (-1, 1):
        K.mesh("rd", [(s * 1.9, -8, -.01), (s * 30, -8, .4), (s * 30, 60, .4), (s * 1.9, 60, -.01)], [(0, 1, 2, 3)] if s > 0 else [(3, 2, 1, 0)], g_, None, smooth=False)
        for i in range(12):
            X.birch((s * (2.7 + .5 * (i % 3)), 1.5 + 2.6 * i, 0), 5.5, "green", i + (s > 0) * 20)
    for i in range(20):
        K.prim("cube", "rd", K.pbr("rdl", (.62, .52, .26), .5, coat=.5), None, loc=(0, 2.2 * i, .002), scale=(.045, .5, .003), size=2)
    CA = Car(1.)
    CA.E.rotation_euler.z = -PI / 2
    F = X.Frog((.10, .35, .0), .5, .95)
    R_ = X.Fall(520, ((-3, 3), (-1.6, 12), 4.6), kind="rain", seed=12)

    def anim(t, lt, u):
        R_(t, 1.)
        y = lerp(34, 9, u ** 1.3)
        CA.E.location = (0, y, 0)
        CA.set(1., -y / .24, 520)
        F.set(ice=0, breathe=lt * 7, look=(.3, .1))
        F.E.rotation_euler.z = lerp(-.9, .55, ease(seg(u, .25, .5)))
        cam((lerp(-.55, .35, ease(u)), lerp(-1.15, -.95, u), lerp(.16, .24, u)), (lerp(.02, .05, u), 2., lerp(.30, .36, u)), 24, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_stop(S, T):
    """Stop! Burghi, in the middle of the road, one claw out like a traffic policeman, the lantern swung high in the other; light from the headlamps floods over him from the front, brakes, his scarf flies."""
    X.air("rainy", .75)
    K.mesh("rd", [(-1.9, -8, 0), (1.9, -8, 0), (1.9, 60, 0), (-1.9, 60, 0)], [(0, 1, 2, 3)], K.pbr("rda", (.030, .034, .026), .10, coat=1., bump=.4, bscale=7), None, smooth=False)
    g_ = mat("rdg", (.055, .10, .025), .95, bump=1.2, bscale=14)
    for s in (-1, 1):
        K.mesh("rd", [(s * 1.9, -8, -.01), (s * 30, -8, .4), (s * 30, 60, .4), (s * 1.9, 60, -.01)], [(0, 1, 2, 3)] if s > 0 else [(3, 2, 1, 0)], g_, None, smooth=False)
        for i in range(8):
            X.birch((s * (2.7 + .5 * (i % 3)), 1.5 + 2.6 * i, 0), 5.5, "green", i + (s > 0) * 20)
    b = X.burghi()
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=50, s=1.05)
    HP = Hop([((-2.6, 1.3), (2.6, 1.3)), ((-2.7, 2.1), (2.7, 2.0)), ((-2.6, 2.9), (2.6, 3.0))], lambda x, y: 0., .85, 1.5, bow=1, seed=13)
    LS = [K.light("SPOT", (s * .40, -5.0, .60), 0, (1, .84, .50), .06, (s * .2, .4, .8), angle=46, blend=.6) for s in (-1, 1)]
    R_ = X.Fall(520, ((-3, 3), (-2, 8), 4.6), kind="rain", seed=14)
    A.key(.75, (0, .3, 1.), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, 1.)
        HP.set(t)
        g = math.sin(lt * 9)
        for l in LS:
            l.data.energy = 900 * ease(seg(u, .0, .35))
        bu(T, t, lt, b, .0, .38, .0, z=.0, look=(0, -.05), wide=1.1, brow=-.5, tilt=-.05 + .03 * g, arms=(1.75, 2.75), blink=9)
        bpy.context.view_layer.update()
        CL.location = claw(1) + Vector((.04, -.05, -.36))
        CL.rotation_euler = (0, .45 * g, 0)
        cam((lerp(-.55, .25, ease(u)), lerp(-2.3, -1.55, ease(u)), lerp(.55, .85, u)), (0, .35, lerp(1.02, 1.12, u)), 21, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_cross(S, T):
    """A wedding procession is crossing! Through the light of the waiting car: first the snail with the coach and the groom, then frogs two by two; the driver, a small round person, has taken off the hat; Burghi waves them through, bows."""
    h, R_ = wet(15, .95, clear=5.2, near=6.5, n=560)
    street(h)
    CA = Car(.95)
    CA.E.location = (-2.35, 2.0, .10)
    CA.E.rotation_euler.z = -.18
    M_ = A.Man((-1.55, 1.05, .10), .9, (.10, .28, .16), hat=None, beard=(.34, .30, .20), s=.85, pants=(.12, .09, .05))
    BH = K.empty("bh", (0, 0, 0), M_.E)
    V.lathe("bh", [(.245, .0), (.25, .007), (.16, -.01), (.16, .06), (.13, .12), (0, .14)], mat("a_bk", (.06, .035, .018), .8), BH, n=50)
    b = X.burghi()
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=46, s=1.05)
    SN, ST = snail(.80)
    F = X.Frog((0, 0, 0), 0, .60)
    SL = K.empty("slg", (0, 0, 0))
    V.lathe("sl", [(0, .06), (.20, .08), (.32, .20), (.34, .28), (.31, .28), (.18, .12), (0, .10)], K.pbr("wal", (.34, .17, .055), .5, coat=.5, bump=1.2, bscale=7), SL, n=60, sx=1.2, sy=.8)
    G = [X.Frog((0, 0, 0), 0, .60, bow=(i % 2 == 0), simple=True, dark=i) for i in range(10)]
    A.key(1.05, (.2, 1., .8), warm=(1, .76, .42))

    def anim(t, lt, u):
        R_(t, 1.)
        CA.set(1., 0, 380)
        # the procession walks away from the lens, over the road
        y0 = lerp(1.55, 2.55, u)
        SN.location, SN.rotation_euler = (.35, y0, .10), (0, 0, PI / 2)
        SL.location, SL.rotation_euler = (.33, y0 - .72, .10), (0, 0, PI / 2)
        F.E.location, F.E.rotation_euler = (.33, y0 - .72, .20), (0, 0, .25)
        F.set(ice=0, breathe=lt * 4, look=(.3 * math.sin(lt * 2), .1))
        for e in ST:
            e.rotation_euler = (0, 0, .5 * math.sin(lt * 1.6))
        for i, f in enumerate(G):
            r = (lt * 1.9 + .13 * i) % 1
            j = seg(r, .3, .9)
            y = y0 - 1.25 - .42 * (i // 2) + .12 * (ease(j) - r)
            f.E.location = (.33 + (.21 if i % 2 else -.21), y, max(h(.3, y), .10 if y > 1 else -.05) + .55 * j * (1 - j))
            f.E.rotation_euler.z = PI
            f.set(ice=0, leap=math.sin(PI * j) ** .7, breathe=t * 6)
        g = math.sin(lt * 4)
        M_.arm(-1, (-.14, -.30, 1.05))
        M_.arm(1, (.12, -.30, 1.05))
        BH.location, BH.rotation_euler = (0, -.36, 1.02), (.9, 0, 0)
        M_.H.rotation_euler = (.18, 0, .25)
        M_.look(.3, -.2, 1, .1)
        bu(T, t, lt, b, 1.35, 1.3, -.75, z=.10, look=(-.4, -.2), wide=.8, brow=.9, tilt=.05 * g, arms=(1.4 + .5 * g, 2.5), blink=lt - 1.2)
        bpy.context.view_layer.update()
        CL.location = claw(1) + Vector((.04, -.05, -.36))
        cam((lerp(-.65, .75, ease(u)), lerp(-1.9, -2.3, u), lerp(.80, 1.75, ease(u))), (lerp(-.10, .0, u), 1.4, lerp(.55, .50, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim
