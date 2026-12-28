"""FILM 6, scene 2: breakfast after midnight. The sky is so bright that the whole town gets up.

Lines: 0 B the sun is up! good morning! | 1 Z it is one o'clock... after midnight! | 2 B and why do they cook eggs? | 3 Z the miners thought it was morning, so they made breakfast | 4 B and the birds? | 5 Z they woke up and sang |
6 B and this man is building a wall! | 7 Z the masons went out to work, then they looked at the clock and went back to bed | 8 B the worst working day in history! | 9 Z and this lady reads the newspaper, with no lamp | 10 B and what does it say? | 11 Z tomorrow's news: nobody slept
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f601_key import desk
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 3, "NOAA"), (5, 5, "History.com"), (7, 7, "History.com"), (9, 9, "Science History Institute")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_morning)), dict(t0=w(1) - .3, f=live(s_clock)), dict(t0=w(2) - .3, f=live(s_egg)), dict(t0=w(3) - .3, f=live(s_miners)), dict(t0=w(4) - .3, f=live(s_birds)),
            dict(t0=w(6) - .3, f=live(s_wall)), dict(t0=w(7) - .3, f=live(s_masons)), dict(t0=w(8) - .3, f=live(s_worst)), dict(t0=w(9) - .3, f=live(s_lady)), dict(t0=w(10) - .3, f=live(s_nose)), dict(t0=w(11) - .3, f=live(s_news))]


def s_morning(S, T):
    """The van door of the day: he stretches in the middle of the street, sunglasses on."""
    A = W.night(1.3, W.RED, (0, 1, 1.2), seed=3.)
    W.desert(9, flat=16)
    W.street(4, 1)
    b = W.burghi()
    bk = K.pbr("sgl", (.005, .005, .008), .04, coat=1.)
    G = K.empty("sg", (0, -.30, .10), bpy.data.objects["b_head"])
    for q in (-1, 1):
        K.prim("uv_sphere", "s0", bk, G, loc=(q * .115, 0, 0), scale=(.118, .055, .095), segments=40, ring_count=24)
    K.prim("cube", "s1", bk, G, loc=(0, -.02, .05), scale=(.20, .012, .016), bevel=.006, size=2)
    d = T.w(0, 1) - T.w(0) + .9

    def anim(t, lt, u):
        A.move(t, 1.1)
        k = ease(seg(lt, .1, .8))
        q = ease(seg(lt, d + .3, d + .6))
        place(b, 0, 0, .05 * abs(math.sin(lt * 6)), lerp(.7, 0, k))
        C.act(t, T.amp(t, "B"), look=(0, .5), wide=.3, brow=.9, nod=-.12, tilt=.09 * math.sin(lt * 3), arms=(2.5 * k, 2.5 * k), blink=9)
        G.location.z, G.rotation_euler.x = .10 + .20 * q, -.5 * q
        cam((lerp(.9, -.5, ease(u)), lerp(-1.9, -4.2, ease(u)), lerp(.7, 1.25, u)), (0, .5, lerp(1.25, 1.55, u)), lerp(28, 24, u), roll=lerp(-.10, .05, u))
        return {}
    return anim


def clock(par=None, r=.62, hh=1., mm=0.):
    """The station clock. Returns (E, hour hand, minute hand)."""
    E = K.empty("clk", (0, 0, 0), par)
    go, fc, bk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("ckf", (.95, .88, .70), .4, coat=.6, emit=(1, .75, .40), es=.25), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.prim("cylinder", "c0", fc, E, rot=(PI / 2, 0, 0), radius=r, depth=.10, vertices=90)
    K.prim("torus", "c1", go, E, loc=(0, -.04, 0), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.055, major_segments=90)
    for i in range(12):
        a = PI * i / 6
        V.digits(str(i or 12), bk, .20 * r / .62, .004, .002, E, (.79 * r * math.sin(a), -.056, .79 * r * math.cos(a) - .066 * r / .62))
    O = []
    for l, w in ((.46, .030), (.70, .020)):
        P = K.empty("ch", (0, -.075 - .01 * len(O), 0), E)
        K.prim("cube", "c2", bk, P, loc=(0, 0, l * r * .42), scale=(w, .006, l * r * .58), bevel=.005, size=2)
        O.append(P)
    K.prim("uv_sphere", "c3", go, E, loc=(0, -.09, 0), scale=(.045,) * 3)
    return E, O[0], O[1]


def s_clock(S, T):
    """The big clock of the station swings under the porch: one. Ziad points up at it, in pyjamas of the mind."""
    A = W.night(1.1, W.RED, (0, 0, 1.6), seed=1.)
    W.desert(4, flat=16)
    W.house((-2.3, 1.9, 0), 3.2, 2.6, (.45, .14, .08), .15, seed=1)
    W.cactus((4.6, 8.5, .1), 1.2, 3, (.5, .1, .05))
    E, hh, mm = clock(None, .62)
    E.location = (.62, .25, 2.05)
    wd = K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9)
    K.prim("cylinder", "cp", wd, None, loc=(.62, .36, .7), radius=.07, depth=1.5, vertices=24)
    z = W.ziad((-.52, .0, 0), .15)
    p = T.w(1, 1) - T.w(1) + .3

    def anim(t, lt, u):
        A.move(t)
        E.rotation_euler = (0, .035 * math.sin(lt * 4), 0)
        hh.rotation_euler.y = 2 * PI / 12 + .02
        mm.rotation_euler.y = .02 + .05 * math.exp(-4 * (lt % 1)) * math.sin(lt * 40)
        k = ease(seg(lt, p - .3, p))
        hands(z, HANG, ((lerp(.34, .52, k), -.40, lerp(1.1, 1.82, k), -.2, .1), (-.34, -.36, 1.12, .1, .4)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.8, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .35, k), pitch=-.12, lean=-.04, blink=lt - .6)
        S3.wear(z)
        cam((lerp(.75, -.4, ease(u)), lerp(-1.9, -3.7, ease(u)), lerp(2.0, 1.45, u)), (lerp(.55, .12, ease(u)), .1, lerp(2.0, 1.72, u)), 27, roll=lerp(.13, -.05, u))
        return {}
    return anim


def pan(par=None):
    E = K.empty("pan", (0, 0, 0), par)
    ir = K.pbr("irn", (.02, .02, .025), .4, .7, bump=.3, bscale=30)
    V.lathe("p0", [(0, .0), (.20, .0), (.245, .05), (.255, .05), (.21, -.012), (0, -.012)], ir, E, n=60)
    K.tube("p1", [(0, .235, .03), (0, .40, .06), (0, .60, .07)], .020, ir, E, taper=(1, .8, 1.2))
    return E


def egg(par, loc=(0, 0, 0), s=1., seed=0):
    E = K.empty("eg", loc, par)
    E.scale = (s,) * 3
    n = 60
    v = [(0, 0, .012)]
    for j in range(1, 7):
        for i in range(n):
            a = 2 * PI * i / n
            r = .085 * j / 6 * (1 + .16 * math.sin(3 * a + seed) + .09 * math.sin(5 * a + 2 * seed))
            v.append((r * math.cos(a), r * math.sin(a), .012 * (1 - (j / 6) ** 4)))
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + (j - 1) * n + i, 1 + (j - 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n, 1 + j * n + i) for j in range(1, 6) for i in range(n)]
    K.mesh("ew", v, f, K.pbr("egw", (.96, .94, .90), .3, coat=.5, sss=.3), E)
    K.prim("uv_sphere", "ey", K.pbr("egy", (1, .42, .01), .2, coat=1., sss=.3), E, loc=(.005, 0, .012), scale=(.035, .035, .024), segments=36, ring_count=20)
    return E


def s_egg(S, T):
    """The pan from above: two fried eggs look back at him. He looks at them."""
    K.world((.03, .015, .04), 1)
    W.desert(12, size=(20, 20), flat=4, n=90, mesas=False)
    P = pan()
    P.location, P.scale, P.rotation_euler.z = (0, -.10, .42), (1.7,) * 3, .5
    eg = [egg(P, (q * .095, .0, .004), 1., q) for q in (-1, 1)]
    tm, ts = K.pbr("tmt", (.75, .05, .02), .3, coat=.6, sss=.2), K.pbr("tms", (.90, .30, .10), .5, coat=.4)
    for i, (x, y) in enumerate(((-.10, -.115), (.0, -.150), (.105, -.110))):                # slices of tomato
        K.prim("cylinder", "tm", tm, P, loc=(x, y, .012), bevel=.004, radius=.042, depth=.014, vertices=40)
        for j in range(3):
            K.prim("uv_sphere", "tm", ts, P, loc=(x + .021 * math.cos(2.1 * j + i), y + .021 * math.sin(2.1 * j + i), .019), scale=(.012, .012, .003))
    lg = K.pbr("lgg", (.12, .05, .025), .9, bump=1., bscale=8)
    for a in (0, 1.05, 2.1):
        K.prim("cylinder", "lg", lg, None, loc=(0, -.10, .13), rot=(PI / 2, 0, a), radius=.075, depth=1.15, vertices=24)
    from f601_key import flame
    FL = [flame(None) for _ in range(9)]
    L = K.light("POINT", (0, -.1, .30), 40, (1, .42, .10), .15)
    b = W.burghi()
    K.light("AREA", (-1.6, -1.6, 2.6), 60, (1, .75, .5), 1., (0, 0, .7))
    K.light("AREA", (1.5, 2.6, 2.6), 170, W.RED, 1.4, (0, 0, .8))
    K.light("AREA", (-2.4, 1.6, 2.2), 70, (.1, 1, .5), 1.4, (0, 0, .8))

    def anim(t, lt, u):
        for i, F in enumerate(FL):
            a = i * 2.4
            F.location = (.34 * math.cos(a), -.10 + .30 * math.sin(a), .16)
            F.scale = (1.3 + .3 * math.sin(t * 13 + i * 2),) * 2 + (1.0 + .4 * math.sin(t * 17 + i),)
        L.data.energy = 30 + 9 * math.sin(t * 19)
        j = math.exp(-5 * (lt % .8)) * math.sin(lt * 50)
        for i, e in enumerate(eg):
            e.location.z, e.rotation_euler = .004 + .006 * abs(j), (.05 * j, 0, .1 * math.sin(t + i))
        place(b, .05, .62, 0, .05 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(0, -.9), wide=.8, brow=-.5, nod=.32, tilt=.08 * math.sin(lt * 2.5), arms=(.7, .7), blink=lt - .8)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.25, -1.75, u), lerp(1.75, 1.25, ease(u))), (0, .15, lerp(.60, .98, ease(u))), 24, roll=lerp(-.16, .08, u))
        return {}
    return anim


def s_miners(S, T):
    """Four miners round a fire at one in the morning, helmets on, forks ready. One salutes the 'sunrise' with his mug."""
    A = W.night(1.15, W.RED, (0, .8, 1), seed=5.)
    h = W.desert(13, flat=7)
    W.cactus((-4.4, 6.0, h(-4.4, 6)), 1.1, 4)
    W.cactus((5.0, 8.5, h(5, 8.5)), 1.3, 6, (.1, .2, .4))
    F1, F2 = W.Folk("miner", (-1.05, .85, 0), .55), W.Folk("miner2", (1.12, .95, 0), -.60)
    F3 = W.Folk("miner", (.12, 1.85, 0), .0, .96)
    F3.cl.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.08, .16, .34, 1)
    lg = K.pbr("lgg", (.12, .05, .025), .9, bump=1., bscale=8)
    for a in (0, 1.05, 2.1):
        K.prim("cylinder", "lg", lg, None, loc=(0, .3, .08), rot=(PI / 2, 0, a), radius=.07, depth=.9, vertices=24)
    from f601_key import flame
    FL = [flame(None) for _ in range(7)]
    L = K.light("POINT", (0, .1, .55), 70, (1, .42, .10), .15)
    P = pan(F1.B)
    P.rotation_euler.z = PI + .2
    P.scale = (.95,) * 3
    EG = egg(None, (0, 0, 0), .95, 2)
    mg = V.lathe("mg", [(0, 0), (.055, 0), (.06, .13), (.052, .13), (.05, .01)], K.pbr("tin", (.55, .75, .85), .25, .6, coat=.5), F2.B, n=36)

    def anim(t, lt, u):
        A.move(t)
        for i, F in enumerate(FL):
            a = i * 2.4
            F.location = (.16 * math.cos(a), .3 + .16 * math.sin(a), .12)
            F.scale = (1.3 + .3 * math.sin(t * 13 + i * 2),) * 2 + (1.7 + .6 * math.sin(t * 17 + i),)
        L.data.energy = 55 + 14 * math.sin(t * 19)
        q = (lt * .95) % 1                                                                 # the egg flies and lands
        up = math.sin(PI * min(1, q * 1.25)) if q < .8 else 0
        ph = (.34, -.40, .78 + .08 * math.sin(2 * PI * q))
        F1.pose(t, look=(.4, .9 * up - .3), wide=.4, brow=.4, nod=.02 - .15 * up, a=ph, blink=lt - 1.1, bob=.02 * math.sin(2 * PI * q))
        P.location = (ph[0] - .06, ph[1] - .52, ph[2] + .02)
        bpy.context.view_layer.update()
        EG.location = P.matrix_world @ Vector((0, 0, .02)) + Vector((0, 0, .72 * up))
        EG.rotation_euler = (2 * PI * min(1, q * 1.25), 0, .5)
        c = ease(seg(lt, .5, 1.0))
        hm = (.38, -.34, lerp(.75, 1.32, c))
        F2.pose(t, look=(-.3, .7), wide=.2, brow=-.2, yaw=.25, nod=-.12, a=hm, b=(-.36, -.10, .60), blink=lt - .9)
        mg.location = (hm[0], hm[1] - .06, hm[2] - .02)
        F3.pose(t, look=(0, -.5), wide=0, brow=.1, tilt=.12 * math.sin(lt * 1.3), nod=.10, a=(.22, -.36, .85), b=(-.22, -.36, .85 + .05 * math.sin(lt * 9)), blink=.05 if lt % 2.2 < 1.1 else 9)
        cam((lerp(-1.9, 1.5, ease(u)), lerp(-3.2, -3.9, u), lerp(.8, 1.35, u)), (0, .8, lerp(.85, 1.15, u)), 26, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_birds(S, T):
    """A choir on the telegraph wire, chest out, one conductor. It is one in the morning."""
    A = W.night(1.2, W.GREEN, (0, 0, 2.4), seed=7.)
    W.desert(6, flat=16)
    L = W.Line((-7, .2, 0), (7, .2, 0), 3, 2.7, None, .20)
    cs = ((.95, .50, .06), (.20, .60, .85), (.90, .20, .30), (.55, .75, .15), (.75, .40, .85), (.95, .75, .30))
    BB = []
    for i, x in enumerate((-1.30, -.78, -.28, .24, .74, 1.24)):
        z = 2.67 - .8 * .25 * (1 - (x / 7) ** 2) * 1.0
        BB.append((*W.bird((x, -.18, z - .015), 1.35, cs[i], i), i, x))
    CO = W.bird((0, -1.15, 2.42), 1.25, (.10, .10, .14), 9)
    st = K.prim("cylinder", "bt", K.pbr("whs", (.95, .92, .85), .4), CO[0], loc=(.13, -.05, .22), radius=.006, depth=.20, vertices=10)
    nt = W.notes(12)
    p5 = T.w(5) - T.w(4)

    def anim(t, lt, u):
        A.move(t)
        s = ease(seg(lt, .55, .9))
        for E, f, i, x in BB:
            on = s if i % 2 == 0 else ease(seg(lt, .9, 1.2))
            f(lt + .13 * i, on * (.6 + .4 * (math.sin(lt * 4 + i) > -.4)), on, (0, .4), lt - .3 - .1 * i)
            E.rotation_euler = (0, .10 * math.sin(lt * 5 + i), .15 * math.sin(lt * 2.5 + i))
        CO[1](lt, 0, 1, (0, .3))
        CO[0].rotation_euler = (0, .12 * math.sin(lt * 9), PI)
        st.rotation_euler = (.3, .9 * math.sin(lt * 9), 0)
        nt(lt, [(x, -.2, 2.75) for *_, x in BB], s)
        cam((lerp(-2.1, 1.2, ease(u)), lerp(-3.2, -4.3, u), lerp(2.1, 2.75, u)), (lerp(-.25, .1, u), 0, lerp(2.72, 2.88, u)), 26, roll=lerp(-.12, .08, u))
        return {}
    return anim


def bricks(par, n=7, rows=4, seed=1):
    """A wall, brick by brick: list of (object, row, column)."""
    r = random.Random(seed)
    ms = [K.pbr("brk%d" % i, c, .85, bump=.6, bscale=12) for i, c in enumerate(((.55, .13, .06), (.46, .10, .05), (.62, .20, .09)))]
    O = []
    for j in range(rows):
        for i in range(n):
            x = (i - (n - 1) / 2 + (.5 if j % 2 else 0)) * .27
            O.append((K.prim("cube", "bk", r.choice(ms), par, loc=(x, 0, .065 + .135 * j), rot=(0, 0, r.uniform(-.03, .03)), scale=(.127, .062, .060), bevel=.008, size=2), j, i))
    return O


def s_wall(S, T):
    """A mason lays bricks at speed and whistles. Burghi, one eye closed, checks if it is straight."""
    A = W.night(1.1, W.RED, (0, .3, 1), seed=8.)
    W.desert(15, flat=14)
    W.street(3, 3)
    M = W.Folk("mason", (.62, .45, 0), .35)
    WL = K.empty("wl", (.30, -.35, 0))
    O = bricks(WL, 6, 5)
    B1 = K.prim("cube", "bk", bpy.data.materials["brk0"], None, scale=(.127, .062, .060), bevel=.008, size=2)
    TW = K.prim("cone", "tw", K.pbr("tws", (.6, .63, .67), .2, 1.), M.B, scale=(1, 1, .06), radius1=.10, radius2=.0, depth=.2, vertices=3)
    b = W.burghi()
    nt = W.notes(6, (.4, .9, 1))

    def anim(t, lt, u):
        A.move(t)
        q = (lt * 1.5) % 1
        n = 21 + int(lt * 1.5)
        for k, (o, j, i) in enumerate(O):
            o.hide_render = k > n
        j, i = O[min(n + 1, 29)][1:]
        tg = Vector((.30 + (i - 2.5 + (.5 if j % 2 else 0)) * .27, -.35, .065 + .135 * j))
        s = Vector((.95, .30, .55))
        p = s.lerp(tg, ease(min(1, q * 1.2))) + Vector((0, 0, .35 * math.sin(PI * min(1, q * 1.2))))
        B1.location = p
        l = M.R.matrix_world.inverted() @ (p + Vector((0, .05, .10)))
        M.pose(t, look=(-.5, -.7), wide=.2, brow=.2, yaw=-.15, nod=.12, a=(.34, -.32, .78 + .1 * math.sin(lt * 9)), b=l if l.length < 1.35 else l.normalized() * 1.3, talk=.25, blink=lt - .9, lean=.10)
        TW.location, TW.rotation_euler = (.34, -.44, .83 + .1 * math.sin(lt * 9)), (.3, 0, lt * 2)
        nt(lt, [(.55, .1, 1.35)], 1, .8)
        place(b, -1.05, -.45, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.7, -.3), wide=.5, brow=.8, tilt=.16, nod=.05, arms=(.4, 2.0), blink=lt - 1.1)
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.0, -3.5, u), lerp(.65, 1.15, u)), (lerp(-.25, -.1, u), 0, lerp(.75, .98, u)), 26, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_masons(S, T):
    """Two masons under the clock look up, look at each other, and walk away backwards, on tiptoe, to bed."""
    A = W.night(1.1, W.RED, (0, .3, 1), seed=9.)
    W.desert(16, flat=14)
    W.house((-2.9, 2.7, 0), 3.0, 2.4, (.22, .10, .26), .25, seed=1)
    W.house((3.2, 3.0, 0), 3.0, 2.2, (.50, .30, .07), -.25, seed=2)
    CK, hh, mm = clock(None, .42)
    CK.location = (0, 1.4, 2.25)
    wd = K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9)
    K.prim("cylinder", "cp", wd, None, loc=(0, 1.5, .95), radius=.06, depth=1.9, vertices=24)
    hh.rotation_euler.y, mm.rotation_euler.y = 2 * PI / 12 + .06, .75
    M1, M2 = W.Folk("mason", (-.55, .2, 0), .2), W.Folk("miner2", (.55, .2, 0), -.2)
    M2.cl.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.55, .42, .20, 1)
    BK = [K.prim("cube", "bk", K.pbr("brk0", (.55, .13, .06), .85, bump=.6, bscale=12), None, scale=(.127, .062, .060), bevel=.008, size=2) for _ in range(2)]
    c1 = T.w(7, min(5, len(T.lines[7]["words"]) - 1)) - T.w(7) + .3
    c2 = max(c1 + .8, T.we(7) - T.w(7) - .9)

    def anim(t, lt, u):
        A.move(t)
        mm.rotation_euler.y = .75 + .05 * math.exp(-5 * (lt % 1)) * math.sin(lt * 40)
        wk = seg(lt, 0, c1 - .5)
        a = ease(seg(lt, c1 - .3, c1))
        g = ease(seg(lt, c2, c2 + 1.6))
        st = math.sin(lt * 11) * (wk < 1) + .8 * math.sin(lt * 14) * (g > 0)
        for M, q, B in ((M1, -1, BK[0]), (M2, 1, BK[1])):
            y = lerp(-1.9, .1, wk) if wk < 1 else lerp(.1, 1.2, g)
            x = q * (.55 + 1.5 * g)
            M.R.location = (x, y, .05 * abs(st))
            M.R.rotation_euler.z = lerp(PI - q * .25, lerp(PI - q * .5, -q * .9, g), a)
            M.R.rotation_euler.y = .05 * st
            hd = lerp(1, 0, a)
            M.pose(t, look=(-q * .8 * a, .5 * a * (1 - g)), wide=a, brow=-.7 * a, yaw=q * .6 * a * (1 - g), nod=-.35 * a * (1 - g), a=(.20, -.38, .85), b=(-.20, -.38, .85), blink=lt - c1 - .25)
            fall = seg(lt, c1 + .15, c1 + .45)
            B.location = Vector((x, y, 0)) + Vector((0, .42 if hd > .5 else .3, .90 - .84 * fall ** 2))
            if fall > 0:
                B.location = (q * .55, .50, .90 - .84 * fall ** 2)
                B.rotation_euler = (fall * 2.2 * (fall < 1), 0, .3 * q)
        cam((lerp(1.6, -.9, ease(u)), lerp(-3.4, -4.6, u), lerp(1.7, 1.05, ease(u))), (0, .4, lerp(1.0, 1.30, u)), 26, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_worst(S, T):
    """A time card that is punched: in at one, out at two minutes past one."""
    A = W.night(1., W.VIOLET, (0, .2, 1.2), seed=10.)
    W.desert(17, flat=14)
    W.street(3, 5)
    b = W.burghi()
    pl = K.empty("pl")
    n, v = 25, []                                                                        # a pillow under his arm, a nightcap over his cap
    for q in (-1, 1):
        for j in range(n):
            for i in range(n):
                x, y = 2 * i / (n - 1) - 1, 2 * j / (n - 1) - 1
                k = 1 - .13 * (1 - max(abs(x), abs(y)) ** 2) - .10 * (1 - min(abs(x), abs(y)) ** 2) * (max(abs(x), abs(y)) > .5)
                v.append((.33 * x * k, q * .13 * math.sqrt(max(0, (1 - x ** 4) * (1 - y ** 4))), .24 * y * k))
    K.mesh("pw", v, [(m * n * n + j * n + i, m * n * n + j * n + i + 1, m * n * n + (j + 1) * n + i + 1, m * n * n + (j + 1) * n + i) for m in range(2) for j in range(n - 1) for i in range(n - 1)], K.pbr("pwl2", (.70, .72, .92), .8, sss=.2, bump=.3, bscale=9), pl)
    for y in (-.12, 0, .12):
        K.prim("cube", "ps", K.pbr("pws", (.85, .12, .20), .8), pl, loc=(0, -.128, y), scale=(.20, .004, .012), bevel=.003, size=2)
    NC = K.empty("nc", (0, .02, .46), bpy.data.objects["b_head"])
    K.tube("n0", [(0, 0, -.03), (.02, .02, .12), (.12, .04, .22), (.26, .04, .14)], .185, K.pbr("ncp", (.20, .35, .85), .8, bump=.4, bscale=40, sss=.1), NC, taper=(1, .7, .35, .06))
    K.prim("ico_sphere", "n1", K.pbr("npm", (.95, .95, .98), .9, bump=1., bscale=30), NC, loc=(.27, .04, .11), subdivisions=4, radius=.055)

    def anim(t, lt, u):
        A.move(t)
        k = abs(math.sin(lt * 5))
        place(b, lerp(.7, -.1, ease(seg(lt, 0, 1.4))), lerp(.6, 0, ease(seg(lt, 0, 1.4))), .03 * k, lerp(-.6, .1, ease(seg(lt, .6, 1.4))))
        C.act(t, T.amp(t, "B"), look=(.1, .1), wide=.5, brow=-.8, tilt=.12 * math.sin(lt * 3.3), arms=(.9, 2.0), blink=lt - .9)
        pl.location, pl.rotation_euler = (b.location.x + .40, b.location.y - .22, .86 + .02 * k), (.2, .5, .2)
        cam((lerp(-1.3, .6, ease(u)), lerp(-2.4, -2.9, u), lerp(1.45, 1.10, u)), (0, .1, lerp(1.05, 1.20, u)), 26, roll=lerp(-.09, .08, u))
        return {}
    return anim


def gazette(par=None, w=.42, h=.56):
    """A newspaper: columns of grey, one big picture of a curtain in the sky. Returns (E, halves)."""
    E = K.empty("gz", (0, 0, 0), par)
    pp, ink, gr = K.pbr("gzp", (.86, .78, .60), .85, sss=.25), K.pbr("gzi", (.03, .025, .03), .7), K.pbr("gzg", (.36, .31, .26), .8)
    O = []
    for q in (-1, 1):
        A = K.empty("gza", (0, 0, 0), E)
        K.prim("cube", "g0", pp, A, loc=(q * w / 2, 0, 0), scale=(w / 2, .003, h / 2), size=2)
        for s in (-1, 1):
            K.prim("cube", "g1", ink, A, loc=(q * w / 2, s * .0045, h * .41), scale=(w * .42, .0012, .020), size=2)
            for c in (-1, 1):
                for r in range(15):
                    if c * q > 0 and r < 7:
                        continue
                    K.prim("cube", "g2", gr, A, loc=(q * w / 2 + c * w * .22, s * .0045, h * .33 - .031 * r), scale=(w * .19 * (1 if r % 5 != 4 else .6), .0010, .0055), size=2)
            K.prim("cube", "g3", ink, A, loc=(q * w / 2 + q * w * .22, s * .0045, h * .17), scale=(w * .19, .0012, .095), size=2)
        O.append((q, A))
    return E, O


def s_lady(S, T):
    """The rocking chair on the porch. No lamp. The curtains of the sky do it for nothing, in three colours."""
    A = W.night(1.3, W.RED, (0, 0, 1), seed=11.)
    W.desert(18, flat=14)
    W.house((-.2, 1.3, 0), 3.6, 2.5, (.14, .24, .30), 0, seed=1)
    W.cactus((4.0, 6.5, .1), 1.1, 5, (.45, .1, .2))
    RK = K.empty("rk", (0, -.05, .12))
    wd = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    for q in (-1, 1):
        K.tube("r0", [(q * .33, -.50, .06), (q * .33, -.15, .0), (q * .33, .20, .0), (q * .33, .58, .08)], .025, wd, RK)
        K.tube("r1", [(q * .33, -.22, .0), (q * .33, -.20, .62)], .024, wd, RK)
        K.tube("r1", [(q * .33, .24, .0), (q * .33, .30, .60), (q * .33, .42, 1.30)], .024, wd, RK)
        K.tube("r2", [(q * .34, -.28, .63), (q * .34, .32, .66)], .030, wd, RK)
    K.prim("cube", "r3", wd, RK, loc=(0, .03, .36), scale=(.33, .28, .025), bevel=.01, size=2)
    for i in range(5):
        K.prim("cube", "r4", wd, RK, loc=(-.22 + .11 * i, .37, .88), rot=(-.16, 0, 0), scale=(.028, .012, .42), bevel=.008, size=2)
    F = W.Folk("lady", (0, .02, .26), 0, .98)
    F.R.parent = RK
    GZ, O = gazette(F.B)
    CL = [K.light("AREA", (x, -2.6, 2.4), 60, c, 1.2, (0, -.3, 1)) for x, c in ((-1.4, W.RED), (0, W.GREEN), (1.4, (.55, .25, 1)))]

    def anim(t, lt, u):
        A.move(t, 1.1)
        a = .10 * math.sin(lt * 2.6)
        RK.rotation_euler.x = a
        for i, l in enumerate(CL):
            l.data.energy = 26 + 24 * math.sin(lt * 1.6 + 2.1 * i)
        F.pose(t, look=(.5 * math.sin(lt * 4), -.55), wide=.1, brow=.2, nod=.10, a=(.40, -.42, .74), b=(-.40, -.42, .74), blink=lt - 1.1)
        GZ.location, GZ.rotation_euler = (0, -.46, .82), (-.45, 0, 0)
        for q, o in O:
            o.rotation_euler.z = -q * (.28 + .04 * math.sin(lt * 3))
        cam((lerp(1.9, .45, ease(u)), lerp(-1.4, -2.7, ease(u)), lerp(1.75, 1.45, u)), (lerp(.05, 0, u), -.1, lerp(.98, 1.05, u)), 26, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_nose(S, T):
    """The paper from behind: a robot comes up over its edge, upside down."""
    A = W.night(1.2, W.RED, (0, 0, 1.2), seed=12.)
    W.desert(19, flat=14)
    W.street(3, 2)
    GZ, O = gazette(None, .52, .66)
    F = W.Folk("lady", (.62, .52, .08), -.45, 1.)
    b = W.burghi()

    def anim(t, lt, u):
        A.move(t)
        GZ.location, GZ.rotation_euler = (.12, -.30, .98), (-.10, .03 * math.sin(lt * 2), .10)
        for q, o in O:
            o.rotation_euler.z = -q * (.16 + .03 * math.sin(lt * 3))
        k = ease(seg(lt, .05, .5))
        place(b, -.28, .12, lerp(-.5, .14, k), .05)
        C.act(t, T.amp(t, "B"), look=(.45, -.8), wide=.7, brow=.2, nod=.22, tilt=.20 * math.sin(lt * 2.2), arms=(1.3, 1.3), blink=lt - .7)
        F.pose(t, look=(-.8, .0), wide=.7, brow=-.6, yaw=-.3, a=(.34, -.40, .84), b=(-.46, -.55, .88), blink=lt - .9)
        cam((lerp(-.9, .5, ease(u)), lerp(-2.1, -1.8, u), lerp(1.55, 1.28, u)), (.04, 0, lerp(1.12, 1.20, u)), 27, roll=lerp(-.12, .09, u))
        return {}
    return anim


def s_news(S, T):
    """From the air: every window is lit, every chimney smokes, the whole town is in the street in its nightshirt."""
    A = W.night(1.35, W.RED, (0, 4, 1), seed=13.)
    W.desert(20, flat=18)
    W.street(4, 1)
    L = W.Line((-2.3, -2, 0), (-2.3, 26, 0), 8, 3.0, None)
    ks = ("miner", "lady", "mason", "sheriff", "miner2", "clerk1", "clerk2")
    r = random.Random(4)
    F = []
    for i, k in enumerate(ks):
        f = W.Folk(k, (-1.5 + .62 * (i % 5) + r.uniform(-.1, .1), 1.6 + 1.25 * (i // 3) + r.uniform(-.2, .2), 0), PI + r.uniform(-.6, .6))
        F.append((f, i))
    z, b = W.ziad((.62, -.6, 0), PI - .3), W.burghi()
    s1 = T.we(11) - T.w(11)

    def anim(t, lt, u):
        A.move(t, 1.1)
        L.pulse(t)
        for f, i in F:
            f.R.location.z = .05 * abs(math.sin(lt * 5 + i))
            f.R.rotation_euler.z += .004 * math.sin(lt * 2 + i)
            w = math.sin(lt * 6 + i)
            f.pose(t, look=(0, .8), wide=.7, brow=-.4, nod=-.2, a=(.42, -.25, 1.15 + .12 * w) if i % 2 else None, b=(-.42, -.25, 1.15 - .12 * w) if i % 3 == 0 else None, blink=9)
        hands(z, HANG, ((.34, -.36, 1.12, .2, .4), (-.34, -.36, 1.12, .2, .4)), .8)
        K.face(z, brows=.4, lids=.2, jaw=T.amp(t, "Z"), yaw=.4, pitch=-.1, blink=9)
        S3.wear(z)
        place(b, -.45, -.7, 0, PI + .3)
        C.act(t, 0, look=(0, .3), wide=.5, brow=-.3, nod=-.1, arms=(.6, .6), blink=9)
        q = ease(u)
        cam((lerp(-.2, 1.2, q), lerp(-2.6, -5.4, q), lerp(1.4, 4.2, q)), (0, 3.2, lerp(1.5, 1.7, q)), lerp(27, 23, q), roll=lerp(.06, -.05, u))
        return {}
    return anim
