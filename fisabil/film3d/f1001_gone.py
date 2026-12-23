"""FILM 10, scene 1: morning at the hotel by the sea. The shutters open, the manager praises his view with his eyes shut, pulls the curtain; and the sea is not there.

Lines: 0 B ladies and gentlemen, welcome to Burghi's hotel | 1 B a comfortable bed, a hot breakfast, the most beautiful sea in the world | 2 B and now I open the curtain | (a valley without a floor; a gull walks) | 3 Z Burghi, where is the sea?
4 B it was here yesterday, I swear | 5 Z not yesterday; we went back more than five million years | 6 B I sold rooms with a view of the sea | 7 Z and now of a hole | 8 B who stole my sea?!
"""
import math
import random

try:
    import bpy
    import hotel as H_
    import kit as K
    import numpy as np
    import space3 as S3
    import villa as V
    import cast as C
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(5, 5, "CNRS 2024")]


def shots(T):
    w = T.w
    r = T.we(2) + .2
    return [dict(t0=0, f=live(s_shutters)), dict(t0=w(1) - .3, f=live(s_bed)), dict(t0=(w(1) + T.we(1)) / 2, f=live(s_boast)), dict(t0=w(2) - .3, f=live(s_curtain)), dict(t0=r, f=live(s_valley)), dict(t0=r + 2.0, f=live(s_gull)),
            dict(t0=w(3) - .3, f=live(s_where)), dict(t0=w(4) - .3, f=live(s_swear)), dict(t0=w(5) - .3, f=live(s_back)), dict(t0=w(6) - .3, f=live(s_sold)), dict(t0=w(7) - .3, f=live(s_hole)), dict(t0=w(8) - .3, f=live(s_who))]


def rail(y=1.55, x0=-6, x1=6, gate=None):
    """The balustrade of the terrace, fat white bottles in a row."""
    cr = K.pbr("rlc", H_.CREAM, .7, bump=.2, bscale=14)
    for z, r in ((.06, .10), (.80, .11)):
        for a, b in (((x0, gate[0]), (gate[1], x1)) if gate else ((x0, x1),)):
            K.prim("cube", "ra", cr, None, loc=((a + b) / 2, y, z), scale=((b - a) / 2, r, .055), size=2, bevel=.015)
    n = int((x1 - x0) / .30)
    for i in range(n):
        x = x0 + .15 + .30 * i
        if gate and gate[0] < x < gate[1]:
            continue
        V.lathe("ra", [(.045, .10), (.05, .16), (.095, .30), (.075, .42), (.040, .56), (.05, .66), (.07, .74)], cr, None, n=16).location = (x, y, 0)


def tiles(y0=-7., y1=1.8, x=9., land=False):
    """Terrace floor: big tiles, cream and terracotta."""
    a, b = K.pbr("tla", (.86, .66, .38), .45, coat=.25, bump=.1, bscale=8), K.pbr("tlb", (.50, .16, .06), .45, coat=.25, bump=.1, bscale=8)
    s = .8
    for m, r in ((a, 0), (b, 1)):
        v, f = [], []
        for i in range(int(2 * x / s)):
            for j in range(int((y1 - y0) / s)):
                if (i + j) % 2 == r:
                    X, Y = -x + i * s, y0 + j * s
                    f.append(tuple(range(len(v), len(v) + 4)))
                    v += [(X + .01, Y + .01, 0), (X + s - .01, Y + .01, 0), (X + s - .01, Y + s - .01, 0), (X + .01, Y + s - .01, 0)]
        K.mesh("til", v, f, m, None, smooth=False)
    K.mesh("til", [(-x, y0, -.012), (x, y0, -.012), (x, y1, -.012), (-x, y1, -.012)], [(0, 1, 2, 3)], K.pbr("tlg", (.24, .15, .08), .9), None, smooth=False)
    if land:
        K.mesh("lnd", [(-90, -30, -.04), (90, -30, -.04), (90, 50, -.04), (-90, 50, -.04)], [(0, 1, 2, 3)], K.pbr("lnm", (.50, .42, .14), .95, bump=.6, bscale=2., col2=(.24, .30, .07), cscale=.4), None, smooth=False)


def pots(L):
    """Lemon trees in pots."""
    for i, (x, y, s) in enumerate(L):
        E = K.empty("pot", (x, y, 0))
        E.scale = (s,) * 3
        V.lathe("po", [(0, 0), (.17, 0), (.23, .30), (.26, .32), (.25, .37), (.20, .36), (0, .33)], K.pbr("poc", H_.TERRA, .8, bump=.3, bscale=12), E, n=40)
        K.tube("po", [(0, 0, .3), (.02, 0, .6), (0, 0, .95)], .030, K.pbr("pow", (.16, .08, .03), .8), E)
        r = random.Random(i + 3)
        for k in range(26):
            a, q, z = r.uniform(0, 6.28), .32 * r.random() ** .5, r.uniform(-.28, .28)
            K.prim("ico_sphere", "po", K.pbr("pol%d" % (k % 2), ((.03, .20, .035), (.06, .28, .04))[k % 2], .7, bump=.8, bscale=20), E, loc=(q * math.cos(a), q * math.sin(a), 1.15 + z * .9), subdivisions=2, radius=r.uniform(.10, .17))
        for k in range(9):
            a = r.uniform(PI, 2 * PI)
            K.prim("uv_sphere", "po", K.pbr("lem", (1, .70, .04), .35, coat=.3), E, loc=(.38 * math.cos(a), .38 * math.sin(a), 1.15 + r.uniform(-.24, .24)), scale=(.045, .045, .060), segments=18, ring_count=12)


def s_shutters(S, T):
    """The front of the hotel in the first light: turquoise shutters fly open one after another; under the red sign, the manager, arms wide, eyes shut."""
    H_.air("day", tgt=(0, -1.5, 1.4), sunx=-7, y=44)
    tiles(-9, 1.6, land=True)
    H = H_.Hotel((0, 1.7, 0), 1., open_=0)
    pots(((-1.15, 1.05, .9), (1.15, 1.05, .9), (-3.0, .9, 1.1), (3.0, .9, 1.1)))
    b = H_.burghi()
    BR = H_.gull((1.9, .2, 3.95), 1.4, .4)
    order = {(0, 0): .15, (2, 0): .45, (0, 1): .75, (2, 1): 1.2, (0, 2): 1.45, (1, 2): 1.65, (2, 2): 1.9}

    def anim(t, lt, u):
        def k(i, j):
            v = lt - order[(i, j)]
            return min(1, max(0, v / .22)) if v < .22 else 1 - .10 * abs(math.sin(9 * (v - .22))) * math.exp(-5 * (v - .22))
        H.open(0, k)
        place(b, 0, -.9, .03 * abs(math.sin(lt * 5)), 0)
        w = T.amp(t, "B")
        C.act(t, w, look=(0, 0), wide=0, brow=.8, yaw=.12 * math.sin(lt * 1.4), nod=-.10, arms=(1.5 + .25 * math.sin(lt * 2.2), 1.5 + .25 * math.sin(lt * 2.2 + 1)), blink=.12)
        H_.gull_walk(BR, lt, 5, .5 * math.sin(lt * 2))
        BR[0].location.x = 1.9 - .25 * lt
        cam((lerp(-3.4, -.5, ease(u)), lerp(-7.6, -5.0, ease(u)), lerp(4.2, 1.35, ease(u))), (lerp(.2, 0, u), 0, lerp(3.1, 1.25, ease(u))), 27, roll=lerp(-.06, .03, u))
        return {}
    return anim


def bed(loc=(0, 0, 0), rot=0.):
    """A bed as thick as a cloud. Returns (E, blanket top)."""
    E = K.empty("bed", loc)
    E.rotation_euler.z = rot
    wd, wh, bl = K.pbr("bdw", (.34, .13, .04), .45, coat=.4, bump=.3, bscale=6), K.pbr("bdl", (.96, .90, .76), .9, bump=.3, bscale=20, sss=.2), K.pbr("bdb", H_.TURQ, .9, bump=.6, bscale=30)
    K.prim("cube", "be", wd, E, loc=(0, 0, .22), scale=(.85, 1.15, .10), size=2, bevel=.03)
    for y, h in ((1.18, .75), (-1.18, .42)):
        K.prim("cube", "be", wd, E, loc=(0, y, h / 2 + .05), scale=(.92, .05, h / 2 + .05), size=2, bevel=.04)
    m = K.prim("cube", "be", wh, E, loc=(0, 0, .47), scale=(.82, 1.10, .17), size=2, bevel=.10)
    B = K.prim("cube", "be", bl, E, loc=(0, -.32, .60), scale=(.87, .82, .09), size=2, bevel=.08)
    for q in (-1, 1):
        K.prim("uv_sphere", "be", wh, E, loc=(q * .40, .82, .74), scale=(.34, .22, .12), rot=(.35, 0, 0), segments=40, ring_count=20)
    return E, B


def s_bed(S, T):
    """A comfortable bed: Burghi dives into it and sinks; feathers. A hot breakfast: a tray lands beside him, the egg jumps."""
    K.world((.16, .14, .10), 1)
    K.mesh("wl", [(-9, 2.2, -1), (9, 2.2, -1), (9, 2.2, 6), (-9, 2.2, 6)], [(0, 1, 2, 3)], K.pbr("rwl", (.88, .66, .30), .9, bump=.1, bscale=30), None, smooth=False)
    tiles(-7, 2.4)
    for x in (-1.9, 1.9):                                                                  # windows full of morning
        K.prim("cube", "wn", K.pbr("wng", (1, .9, .6), .3, emit=(1, .82, .46), es=1.6), None, loc=(x, 2.16, 1.75), scale=(.44, .02, .72), size=2)
        for q in (-1, 1):
            K.prim("cube", "wn", K.pbr("htq", H_.TURQ, .5, coat=.2), None, loc=(x + q * .60, 2.12, 1.75), scale=(.16, .03, .74), size=2, bevel=.01)
    E, B = bed((0, .55, 0))
    b = H_.burghi()
    TR = K.empty("tr", (0, 0, 0))
    K.prim("cylinder", "tr", K.pbr("5s", (.75, .78, .80), .15, 1.), TR, radius=.36, depth=.020, vertices=70, bevel=.008)
    wh = K.pbr("chn", (.95, .92, .84), .15, coat=1.)
    V.lathe("tr", [(0, .01), (.06, .01), (.075, .09), (.082, .10), (.07, .095), (0, .03)], wh, TR, n=40).location = (-.18, .06, 0)
    V.lathe("tr", [(0, .01), (.10, .01), (.16, .035), (.15, .038), (0, .022)], wh, TR, n=50).location = (.08, .02, 0)
    EG = K.empty("eg", (.08, .02, .05), TR)
    K.prim("uv_sphere", "tr", wh, EG, scale=(.095, .080, .014), segments=36, ring_count=14)
    K.prim("uv_sphere", "tr", K.pbr("ylk", (1, .55, .02), .15, coat=1., sss=.3), EG, loc=(.01, 0, .012), scale=(.040, .040, .028), segments=30, ring_count=16)
    ST = [K.prim("uv_sphere", "stm", K.pbr("stm", (1, .98, .92), 1., alpha=.16), None, segments=20, ring_count=12) for _ in range(6)]
    FT = [(K.mesh("fe", [(0, 0, .05), (.014, 0, .0), (0, 0, -.05), (-.014, 0, 0)], [(0, 1, 2, 3)], K.pbr("bdl", (.96, .90, .76), .9), None), random.Random(i).uniform(-1, 1), random.Random(i + 40).uniform(-.6, .6), random.Random(i + 80).random()) for i in range(26)]
    K.light("AREA", (-3, -4, 4), 260, (1, .85, .6), 2., (0, .4, .8))
    K.light("AREA", (3.5, -2, 2.6), 110, (.45, .85, .8), 1.8, (0, .4, .8))
    K.light("AREA", (0, 1.9, 3.8), 160, (1, .85, .6), 1.6, (0, 0, .6))

    def anim(t, lt, u):
        hit = .62
        k = seg(lt, .05, hit)
        v = max(0, lt - hit)
        sq = math.exp(-3.2 * v) * math.cos(9 * v) if lt > hit else 0
        place(b, lerp(-1.4, -.10, k), .10, lerp(.35, .62, k) + 1.0 * math.sin(PI * k) * (lt < hit) - .16 * sq, -.15)
        b.rotation_euler = (lerp(0, -.62, k), 0, -.15)
        C.act(t, T.amp(t, "B"), look=(.1, .3), wide=0 if lt > hit else .8, brow=.9, tilt=.08 * math.sin(lt * 2), nod=.35 * k, arms=(lerp(2.6, 1.7, k), lerp(2.6, 1.7, k)), blink=.12 if lt > hit + .1 else 9)
        B.scale.z, B.location.z = .09 * (1 - .4 * sq), .60 - .05 * sq
        j = ease(seg(lt, 1.35, 1.75))
        TR.location = (.52, -.35, lerp(2.6, .735, j ** 1.5 if j < 1 else 1))
        q = max(0, lt - 1.75)
        EG.location.z = .05 + max(0, .22 * math.sin(6.5 * q)) * (q < .48)
        EG.rotation_euler.x = 2 * PI * seg(q, 0, .46)
        for i, o in enumerate(ST):
            s = (lt * .5 + i / 6) % 1
            o.location, o.scale = (TR.location.x - .18 + .03 * math.sin(s * 9 + i), TR.location.y + .06, TR.location.z + .12 + .34 * s), ((.03 + .05 * s) * (j > .9) + .0001,) * 3
        for o, x, y, p in FT:
            f = v * .55
            o.location = (x * (.4 + .9 * seg(v, 0, .5)), .1 + y, .8 + 1.3 * seg(v, 0, .35) * (.5 + p * .6) - .55 * max(0, v - .35) * (.6 + p * .5)) if lt > hit else (0, 0, -9)
            o.rotation_euler = (lt * 2 + p * 6, lt * 3 * p, p * 6)
        cam((lerp(1.7, .2, ease(u)), lerp(-3.4, -2.9, u), lerp(1.25, 1.65, u)), (lerp(-.1, .1, u), .1, lerp(1.05, .92, u)), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim


def curtain(x0=-2.6, x1=2.6, y=1.0, h=3.0, col=(.62, .06, .025)):
    """Two heavy halves on a golden rail. move(t, k): k = 0 shut .. 1 open."""
    m = K.pbr("crt", col, .8, bump=.3, bscale=40, sss=.1)
    K.tube("cr", [(x0 - .3, y, h), (0, y, h), (x1 + .3, y, h)], .035, H_.GOLD(), None)
    n, r = 90, 10
    P = [K.mesh("cr", [(0, 0, 0)] * (n * r), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(r - 1) for i in range(n - 1)], m, None) for _ in range(2)]

    def move(t, k):
        for q, o in zip((0, 1), P):
            a, c = (x0, (x0 + x1) / 2) if q == 0 else (x1, (x0 + x1) / 2)
            e = lerp(c, a + (c - a) * .12, k)
            co = []
            for j in range(r):
                z = h * (1 - j / (r - 1)) * .995 + .005
                for i in range(n):
                    f = i / (n - 1)
                    x = lerp(a, e, f) + (e - c) * -.10 * math.sin(PI * j / (r - 1)) * f * (0 < k < 1)
                    co += (x, y + (.045 + .06 * k) * math.sin(f * 60 + .4 * math.sin(j * .7)) + .02 * math.sin(t * 2 + f * 9 + j * .4), z)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
    return move


def s_boast(S, T):
    """The most beautiful sea in the world: he paints it in the air with both claws, before a red curtain, in love; the gull behind him looks round the curtain and freezes."""
    H_.air("day", tgt=(0, 0, 1), sunx=8, disc=False)
    tiles(-7, 3., land=True)
    mv = curtain()
    pots(((-2.3, .2, .95), (2.3, .2, .95)))
    b = H_.burghi()
    G = H_.gull((1.55, .72, 0), 1.7, 0)

    def anim(t, lt, u):
        mv(t, 0)
        w = math.sin(lt * 4.2)
        place(b, .10 * math.sin(lt * 2.1), -.45, .04 * abs(w), .10 * math.sin(lt * 2.1))
        C.act(t, T.amp(t, "B"), look=(.2, .5), wide=0, brow=1., tilt=.14 * math.sin(lt * 2.1), nod=-.06, arms=(1.45 + .45 * w, 1.45 - .45 * w), blink=.12)
        k = seg(lt, .5, .9)
        G[0].rotation_euler.z = lerp(.6, 2.9, k)
        G[0].location = (1.55, lerp(.35, .75, k), 0)
        H_.gull_walk(G, lt if k < 1 else 0, 9 * (k < 1), 0)
        G[1].scale = (1, 1, 1 + .25 * seg(lt, .95, 1.05))
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.4, -3.0, u), lerp(.75, 1.15, u)), (lerp(.0, .25, u), 0, lerp(1.10, 1.02, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_curtain(S, T):
    """And now, I open the curtain! Seen from behind him: the rope, a pull with his whole weight, a line of light grows down the middle."""
    H_.air("day", tgt=(0, -.5, 1), sunx=8, disc=False, k=.75)
    tiles(-7, 3., land=True)
    mv = curtain(y=1.0)
    K.mesh("lg", [(-3, 1.6, 0), (3, 1.6, 0), (3, 1.6, 3), (-3, 1.6, 3)], [(0, 1, 2, 3)], K.pbr("lgt", (1, .9, .6), .5, emit=(1, .84, .50), es=3.2), None, smooth=False)
    SP = K.light("AREA", (0, 1.4, 1.6), 0, (1, .84, .55), 1.0, (0, -2, .4))
    pots(((-2.4, .2, .95),))
    b = H_.burghi()
    RP = K.mesh("rp", [(0, 0, 0)] * 2, [], H_.GOLD())
    RO = K.tube("rop", [(1.9, .8, 0), (1.9, .8, 1.5), (1.9, .8, 3)], .022, H_.GOLD())
    TS = K.empty("ts", (1.9, .8, 1.1))
    K.prim("uv_sphere", "ts", H_.GOLD(), TS, radius=.055, segments=24, ring_count=14)
    K.prim("cone", "ts", H_.GOLD(), TS, loc=(0, 0, -.12), radius1=.07, radius2=.03, depth=.20, vertices=30)
    d = T.we(2) - T.w(2) + .4

    def anim(t, lt, u):
        p = ease(seg(lt, d * .55, d * .80))
        mv(t, .16 * seg(lt, d * .72, d + .1))
        SP.data.energy = 500 * seg(lt, d * .72, d + .1)
        TS.location.z = 1.18 - .42 * p
        place(b, 1.32, .30, .10 * math.sin(PI * seg(lt, d * .45, d * .6)) - .0 * p, lerp(.35, -.9, seg(lt, d * .38, d * .5)))
        b.rotation_euler.x = .18 * p
        C.act(t, T.amp(t, "B"), look=(.3, .4), wide=0, brow=1., nod=-.1, yaw=.1, arms=(lerp(.6, 1.9, seg(lt, d * .4, d * .52)) - .9 * p, .8), blink=.12)
        cam((lerp(-.9, .1, ease(u)), lerp(-3.6, -3.2, u), lerp(1.55, 1.0, u)), (lerp(.6, .45, u), .4, lerp(1.25, 1.15, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_valley(S, T):
    """No sea. The terrace ends at a balustrade, and behind it a valley goes down, layer under layer, to a floor as white as paper. A fishing boat hangs in the wall. Wind."""
    H_.air("day", tgt=(0, -1.2, 1), sunx=-14, y=62, z=-12)
    tiles(-7, 1.8)
    rail(1.55, -9, 9)
    h = H_.valley("day", 10., 2.2, seed=3)
    H_.rowboat((4.6, 6.0, h(4.6, 6.0) + .25), (.35, .5, .6), 1.5)
    H_.rowboat((-5.4, 8.5, h(-5.4, 8.5) + .25), (-.2, -.7, 1.4), 1.4, (.62, .20, .03))
    pots(((-3.1, .9, 1.),))
    b = H_.burghi()
    bpy.data.objects["cap"].location.z += 0

    def anim(t, lt, u):
        place(b, .0, .55, 0, PI + .15)
        C.act(t, 0, wide=0, brow=1, arms=(2.3, 2.3), blink=.12)
        cam((lerp(.2, 1.3, ease(u)), lerp(-2.6, .2, ease(u)), lerp(1.25, 4.0, ease(u))), (lerp(.0, .8, u), 9, lerp(.2, -5.0, ease(u))), 22, roll=lerp(.0, .07, u))
        return {}
    return anim


def s_gull(S, T):
    """The gull walks along the balustrade, stops, looks down, drops a small stone: it falls, and falls, and falls."""
    H_.air("day", tgt=(0, 0, 1), sunx=-14, y=62, z=-12)
    tiles(-7, 1.8)
    rail(1.55, -9, 9)
    H_.valley("day", 10., 2.2, seed=3)
    G = H_.gull((0, 1.55, .855), 1.6, 0)
    P = K.prim("ico_sphere", "pb", K.pbr("pbl", (.30, .20, .12), .8), None, subdivisions=3, radius=.045)

    def anim(t, lt, u):
        k = seg(lt, .0, .75)
        x = lerp(-.9, .0, k)
        G[0].location, G[0].rotation_euler.z = (x, 1.50, .855), lerp(PI / 2, 2.4, seg(lt, .7, .85))
        H_.gull_walk(G, lt if k < 1 else 0, 14, 0)
        G[1].rotation_euler.x = .7 * seg(lt, .85, 1.0)
        f = max(0, lt - 1.0)
        P.location = (x + .20, 1.78, 1.10 - 4.9 * f * f) if f else (x + .22 * math.sin(G[0].rotation_euler.z), 1.50 - .30 * math.cos(G[0].rotation_euler.z), 1.36)
        cam((lerp(-1.5, -.2, ease(u)), lerp(-1.0, .1, u), lerp(1.2, 2.5, ease(u))), (lerp(-.5, .15, u), 1.8, lerp(1.05, .60, ease(u))), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_where(S, T):
    """Burghi... where is the sea? Ziad in his straw hat looks from the valley to the manager, who still stands there with open arms and shut eyes."""
    H_.air("day", tgt=(0, 0, 1), sunx=14, y=62, z=-12)
    tiles(-7, 1.8)
    rail(1.55, -9, 9)
    H_.valley("day", 10., 2.2, seed=3)
    b = H_.burghi()
    z = H_.ziad((-.62, .30, 0), .25)

    def anim(t, lt, u):
        k = ease(seg(lt, 1.7, 2.0))
        place(b, .48, .35, 0, -.25)
        C.act(t, 0, look=(lerp(0, -.7, k), 0), wide=0 if lt < 1.75 else .5, brow=lerp(1., .2, k), nod=-.08, arms=(2.0, 2.0), blink=.12 if lt < 1.75 else 9)
        hands(z, HANG, ((.34, -.36, 1.36, .1, .4), (-.36, -.28, 1.05, .1, .6)), ease(seg(lt, .3, .8)))
        K.face(z, brows=.7, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .55, ease(seg(lt, .2, .7))), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(1.4, -.2, ease(u)), lerp(-3.0, -2.6, u), lerp(1.65, 1.35, u)), (lerp(.0, -.05, u), .3, lerp(1.22, 1.28, u)), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_swear(S, T):
    """It was here yesterday! He opens his eyes. He looks under the carpet, into a cup, and swears with one claw up."""
    H_.air("day", tgt=(0, 0, 1), sunx=-14, y=62, z=-12)
    tiles(-7, 1.8)
    rail(1.55, -9, 9)
    H_.valley("day", 10., 2.2, seed=3)
    b = H_.burghi()
    RG = K.mesh("rug", [(0, 0, 0)] * 60, [(j * 10 + i, j * 10 + i + 1, (j + 1) * 10 + i + 1, (j + 1) * 10 + i) for j in range(5) for i in range(9)], K.pbr("rgm", (.03, .24, .20), .95, bump=1., bscale=60, col2=(.70, .40, .06), cscale=3), None)
    RG.modifiers.new("t", "SOLIDIFY").thickness = .022
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        a = seg(lt, .25, .55) * (1 - seg(lt, d * .40, d * .48))
        c = ease(seg(lt, d * .50, d * .60))
        up = ease(a)
        co = []
        for j in range(6):
            for i in range(10):
                x, y = -.95 + .20 * i, -.62 + .17 * j
                l = max(0, (x - .25) / .60) * up
                co += (x - .25 * l, y, .015 + .55 * l + .02 * math.sin(i * 2 + lt * 8) * up)
        RG.data.vertices.foreach_set("co", co)
        RG.data.update()
        place(b, .98, .02, .06 * abs(math.sin(lt * 9)) * c, lerp(-1.0, 0, c))
        b.rotation_euler.x = .22 * up
        C.act(t, T.amp(t, "B"), look=(lerp(-.4, 0, c), lerp(-.8, 0, c)), wide=1., brow=lerp(-.4, -1, c), yaw=.06 * math.sin(lt * 9), nod=.22 * up, arms=(lerp(1.4, .5, c), lerp(.6, 2.9, c)), blink=lt - d * .45, shake=.5 * c)
        cam((lerp(-1.1, .75, ease(u)), lerp(-2.9, -2.5, u), lerp(.55, 1.15, u)), (lerp(.45, .75, u), 0, lerp(.78, 1.12, u)), 26, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_back(S, T):
    """Not yesterday. We went back more than five million years: over the valley the Sun runs from left to right, again and again, stars, day, stars, and in the wall grows layer after layer."""
    K.world((.10, .10, .08), 1)
    H_.gradient((0, 60, -12), (240, 75), H_.SKY["day"]["sky"], .9)
    NG = H_.gradient((0, 58, -12), (240, 75), H_.SKY["night"]["sky"], 1.)
    h = H_.valley("day", 10., 2.2, seed=3)
    SU = K.prim("cylinder", "sun", K.pbr("sunp", (1, .85, .5), .5, emit=(1, .80, .40), es=5), None, rot=(PI / 2, 0, 0), radius=2.6, depth=.05, vertices=90)
    SL = K.light("SUN", (0, 0, 9), 3., (1, .80, .55), .03, None)
    K.light("AREA", (-2.6, -4.2, 3.6), 210, (1, .84, .6), 1.8, (0, -.4, 1))
    K.light("AREA", (3.2, -2.8, 2.6), 90, (.40, .85, .82), 1.6, (0, -.4, 1))
    tiles(-7, 1.8)
    rail(1.55, -9, 9)
    z = H_.ziad((-.15, -.10, 0), .0)
    CK = K.empty("ck", (0, 0, 0))                                                          # a pocket watch, its hands run backwards
    K.prim("cylinder", "ck", H_.GOLD(), CK, rot=(PI / 2, 0, 0), radius=.115, depth=.03, vertices=60, bevel=.008)
    K.prim("cylinder", "ck", K.pbr("ckf", (.95, .86, .62), .4), CK, loc=(0, -.018, 0), rot=(PI / 2, 0, 0), radius=.098, depth=.004, vertices=60)
    HD = [K.empty("ch", (0, -.022, 0), CK) for _ in range(2)]
    for h_, l in zip(HD, (.055, .082)):
        K.prim("cube", "ck", H_.BLACK(), h_, loc=(0, 0, l / 2), scale=(.005, .002, l / 2), size=2)
    K.prim("torus", "ck", H_.GOLD(), CK, loc=(0, 0, .135), rot=(PI / 2, 0, 0), major_radius=.022, minor_radius=.006, major_segments=24)
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        s = 3.2 * ease(seg(lt, d * .25, d * .95))
        a = PI * ((s * 2) % 2)
        up = math.sin(a)
        SU.location = (30 * math.cos(a), 57, -4 + 26 * up)
        SL.rotation_euler = (-.75, .95 * math.cos(a) * -1, 0)
        SL.data.energy = 3.2 * max(0, up)
        NG.location.y = 58 if up < 0 else 64
        hands(z, HANG, ((.20, -.52, 1.42, .0, .3), (-.38, -.24, 1.02, .1, .7)), ease(seg(lt, .1, .6)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.10 * math.sin(lt), pitch=.05, blink=lt - 1.6)
        S3.wear(z)
        p = z.matrix_world @ Vector((.21, -.60, 1.50))
        CK.location, CK.rotation_euler = p, (0, .08 * math.sin(lt * 3), 0)
        HD[0].rotation_euler.y, HD[1].rotation_euler.y = -s * 5, -s * 40
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.1, -3.9, u), lerp(1.2, 1.75, u)), (lerp(.05, .1, u), 1, lerp(1.42, 1.22, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sold(S, T):
    """I sold rooms with a view of the sea! The key board with golden keys; he hits the paper on the wall; the sign over it says so, in big letters; one chain breaks."""
    K.world((.14, .12, .09), 1)
    K.mesh("wl", [(-9, 1.0, -1), (9, 1.0, -1), (9, 1.0, 6), (-9, 1.0, 6)], [(0, 1, 2, 3)], K.pbr("rwl", (.88, .66, .30), .9, bump=.1, bscale=30), None, smooth=False)
    tiles(-7, 1.4)
    wd = K.pbr("bdw", (.30, .11, .035), .45, coat=.4, bump=.3, bscale=6)
    K.prim("cube", "kb", wd, None, loc=(-1.05, .95, 1.42), scale=(.62, .035, .48), size=2, bevel=.02)
    KY = []
    for j in range(3):
        for i in range(4):
            E = K.empty("ky", (-1.05 + (i - 1.5) * .28, .89, 1.72 - .28 * j))
            K.prim("torus", "ky", H_.GOLD(), E, loc=(0, 0, -.03), rot=(PI / 2, 0, 0), major_radius=.030, minor_radius=.008, major_segments=24)
            K.prim("cylinder", "ky", H_.GOLD(), E, loc=(0, 0, -.11), radius=.007, depth=.11, vertices=12)
            K.prim("cube", "ky", H_.GOLD(), E, loc=(.016, 0, -.15), scale=(.014, .004, .016), size=2)
            KY.append(E)
    VS = H_.viewsign(False, 1.15)
    CH = [K.tube("vc", [(x, .92, 2.18), (x, .92, 2.33), (x, .92, 2.48)], .012, H_.GOLD()) for x in (.18, 1.22)]
    for x in (.18, 1.22):
        K.prim("uv_sphere", "vc", H_.GOLD(), None, loc=(x, .94, 2.5), radius=.03, segments=16, ring_count=10)
    b = H_.burghi()
    K.light("AREA", (-3, -4, 4), 260, (1, .85, .6), 2., (0, .4, 1.2))
    K.light("AREA", (3.5, -2, 2.6), 110, (.45, .85, .8), 1.8, (0, .4, 1.2))
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        k = seg(lt, d * .66, d * .66 + .16)
        v = max(0, lt - d * .66)
        sw = .52 * (1 - math.exp(-4 * v) * math.cos(8 * v)) if v else .02 * math.sin(lt * 9)
        VS.rotation_euler.y = sw                                                       # it hangs by the left chain
        c = Vector((-.52, 0, .235))
        r = Vector((c.x * math.cos(sw) + c.z * math.sin(sw), 0, -c.x * math.sin(sw) + c.z * math.cos(sw)))
        VS.location = Vector((.18, .88, 2.19)) - r
        CH[1].scale.z = 1 - .55 * k
        CH[1].location.z = 2.5 * .55 * k
        for i, e in enumerate(KY):
            e.rotation_euler.y = .28 * math.sin(lt * 11 + i) * (.4 + seg(lt, .3, .5))
        place(b, .48, -.10, .05 * abs(math.sin(lt * 9)), .10)
        C.act(t, T.amp(t, "B"), look=(.15, .85), wide=.9, brow=-1., nod=-.10, yaw=.10 * math.sin(lt * 5), arms=(2.6 + .3 * math.sin(lt * 12), 2.6 - .3 * math.sin(lt * 12)), blink=lt - 1.1, shake=.6)
        cam((lerp(-1.6, .4, ease(u)), lerp(-3.3, -3.7, u), lerp(.95, 1.35, u)), (lerp(-.05, .20, u), .4, lerp(1.45, 1.50, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_hole(S, T):
    """And now they have a view of a hole. From below, out in the valley: the lemon hotel sits on the edge of nothing, as small as a toy; the sign comes off the balustrade and falls past us."""
    H_.air("day", tgt=(0, -1, 1), sunx=14, y=62, z=-14, disc=False)
    for o in list(bpy.data.objects):
        if o.name.startswith("grd"):
            o.location.y = 50
    M = K.empty("lnd", (0, 0, 0))

    def fn(x, y):
        e = .8 * K.fbm(x * .25, 3, 0, 4)
        q = min(1, max(0, (y - e * (y < 4) + 5) / 10.2))                                 # the cliff climbs away from us, steeper and steeper
        z = -9 + 9 * q ** 2.0
        return z + .5 * K.fbm(x * .4, y * .4, 2, 5) * seg(q, .02, .3) * (1.05 - q) + .2 * math.sin(z * 7) * seg(q, .02, .1) * (1 - q)
    o = K.terrain("clf", H_.TB.painted("clm", .95, .7, 2.2), (60, 30), 240, fn)
    H_.TB.paint(o, lambda c, n: H_.TB.mix(H_.SALT, H_.TB.mix(H_.strata(c.z, c.x, c.y, .62), (.58, .44, .20), seg(c.z, -.35, -.05)), seg(c.z, -8.6, -7.4)))
    H = H_.Hotel((0, 8.4, -.05), 1.05)
    for x, y, s in ((-4.6, 8.8, 1.9), (4.9, 9.2, 2.2), (-6.4, 9.6, 1.6), (7.0, 9.4, 1.8)):    # cypresses
        K.prim("uv_sphere", "cy", K.pbr("cyp", (.015, .10, .035), .9, bump=1.2, bscale=14), None, loc=(x, y, s * 1.0), scale=(.36 * s * .5, .36 * s * .5, s), segments=30, ring_count=24)
    K.light("AREA", (-4, 1.5, 7), 900, (1, .84, .58), 3., (0, 7.4, 2.6)).visible_glossy = False
    K.light("AREA", (-7, -7, 2), 900, (1, .74, .44), 4., (0, 2, -3)).visible_glossy = False
    VS = H_.viewsign(False, 1.3)
    b, z = H_.burghi(), H_.ziad((.55, 5.75, -.02), 0)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        place(b, -.35, 5.75, -.02, 0)
        C.act(t, 0, look=(0, -.8), wide=1, brow=-1, nod=.3, arms=(.6, .6), blink=9)
        hands(z, HANG, ((.40, -.40, 1.30, .1, .5), (-.34, -.2, 1.0, .1, .7)), 1)
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=-.3, pitch=.25, blink=9)
        S3.wear(z)
        f = max(0, lt - d * .50)
        VS.location = (.9 + .5 * f, lerp(4.6, .5, min(1, f)), .3 - 3.1 * f * f)
        VS.rotation_euler = (4 * f, 1.5 * f, .4 * f)
        cam((lerp(-3.6, .8, ease(u)), lerp(-9.5, -11.5, u), lerp(-3.4, -2.2, u)), (lerp(.0, .2, u), 5, lerp(.6, .2, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_who(S, T):
    """Who stole my sea?! He leans over the balustrade and shouts it into the valley; the camera falls back into the depth, and the last word comes home as an echo."""
    H_.air("day", tgt=(0, 1.2, 1), sunx=14, y=62, z=-14)
    tiles(-7, 1.8)
    rail(1.55, -9, 9)
    H = H_.Hotel((0, -4.6, 0), 1.)
    H.E.rotation_euler.z = PI
    H_.gradient((0, -34, -10), (150, 48), H_.SKY["day"]["sky"], .95)
    K.mesh("lnd", [(-90, -34, -.04), (90, -34, -.04), (90, 1.7, -.04), (-90, 1.7, -.04)], [(0, 1, 2, 3)], K.pbr("lnm", (.50, .42, .14), .95, bump=.6, bscale=2., col2=(.24, .30, .07), cscale=.4), None, smooth=False)
    CL = K.terrain("cl2", H_.TB.painted("clm", .95, .7, 2.2), (50, 9), 150, lambda x, y: -.05 - 1.35 * (y + 4.5) - .4 * K.fbm(x * .4, y * .6, 3, 4))
    CL.location.y = 6.2
    H_.TB.paint(CL, lambda c, n: H_.strata(c.z, c.x, c.y, .8))
    b = H_.burghi()
    RG = [K.prim("torus", "ec", K.pbr("ech", (1, .84, .46), .5, alpha=.30, emit=(1, .70, .30), es=.5), None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.02, major_segments=80) for _ in range(4)]
    d = T.we(8) - T.w(8) + .3
    K.light("AREA", (-2.4, 6.5, 3.), 260, (1, .84, .6), 1.8, (0, 1.2, 1.1))
    K.light("AREA", (2.8, 6.0, 1.), 90, (.40, .86, .84), 1.6, (0, 1.2, 1.1))

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, 1.12, .24, PI)
        b.rotation_euler.x = .26 + .06 * s
        C.act(t, s, look=(0, -.4), wide=1., brow=-1., nod=-.12, tilt=.06 * math.sin(lt * 6), arms=(2.6, 2.6), blink=9 if lt < d + .5 else lt - d - .8, shake=.7 * (lt < d))
        for i, o in enumerate(RG):
            q = lt - .5 - .42 * i
            o.location, o.scale = ((0, 1.7 + 2.6 * q, 1.35 - .5 * q), (.10 + .62 * q,) * 3) if 0 < q < 2.4 else ((0, 0, -30), (1, 1, 1))
        k = ease(u)
        cam((lerp(.9, -.5, k), lerp(3.7, 8.2, k), lerp(1.25, .2, k)), (0, 1.1, lerp(1.22, 1.35, u)), 26, roll=lerp(-.08, .06, u))
        return {}
    return anim
