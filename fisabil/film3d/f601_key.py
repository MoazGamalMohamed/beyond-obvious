"""FILM 6, scene 1: the telegraph writes by itself. Its wire is cut and its battery is out.

Lines: 0 B Ziad, the machine writes by itself! | 1 Z and the wire is cut! | 2 B perhaps it is a ghost that likes to write | 3 Z take out its battery! | 4 B I did. and it writes faster! | 5 Z this really happened, in 1859 | 6 B and what does it say? |
(sparks, the paper catches fire)  7 B it says... fire! | 8 Z the paper really did burn | 9 B this message is hot! | 10 Z who sent it? we must find out. tonight
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f515_summer import key, tap
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_fire",)
SOURCES = [(5, 5, "NOAA"), (8, 8, "NOAA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_alone)), dict(t0=w(1) - .3, f=live(s_cut)), dict(t0=w(2) - .3, f=live(s_ghost)), dict(t0=w(3) - .3, f=live(s_battery)), dict(t0=w(4) - .3, f=live(s_faster)), dict(t0=w(5) - .3, f=live(s_train)),
            dict(t0=w(6) - .3, f=live(s_read)), dict(t0=T.we(6) + .55, f=live(s_fire)), dict(t0=w(8) - .3, f=live(s_ash)), dict(t0=w(9) - .3, f=live(s_hot)), dict(t0=w(10) - .3, f=live(s_who))]


def office(warm=1., red=1., tgt=(0, 0, 1.1)):
    """The telegraph office: planks, a window full of red sky, a lamp, pigeon holes full of old news."""
    K.world((.012, .010, .028), 1)
    wl = K.pbr("owl", (.17, .075, .035), .75, bump=.5, bscale=6, col2=(.10, .04, .022), cscale=1.6)
    E = K.empty("of", (0, 1.7, 0))
    for i in range(22):
        x = -3.3 + .3 * i
        if .55 < x < 1.95:
            K.prim("cube", "o0", wl, E, loc=(x, 0, .55), scale=(.144, .04, .55), bevel=.006, size=2)
            K.prim("cube", "o0", wl, E, loc=(x, 0, 2.95), scale=(.144, .04, .65), bevel=.006, size=2)
        else:
            K.prim("cube", "o0", wl, E, loc=(x, 0, 1.8), scale=(.144, .04, 1.8), bevel=.006, size=2)
    fr = K.pbr("ofr", (.55, .40, .22), .6, bump=.3, bscale=10)
    for x, z, a, c in ((.52, 1.7, .05, .66), (1.94, 1.7, .05, .66), (1.23, 1.08, .76, .05), (1.23, 2.34, .76, .05), (1.23, 1.7, .02, .62), (1.23, 1.7, .70, .02)):
        K.prim("cube", "o1", fr, E, loc=(x, -.04, z), scale=(a, .06, c), bevel=.01, size=2)
    A = W.Aurora(((W.RED, W.VIOLET, 14, 1.2, 6, .8), (W.GREEN, W.RED, 18, .6, 5, .8)), 90, 14)
    pp = K.pbr("oph", (.90, .82, .62), .85, sss=.2)
    r = random.Random(6)
    for j in range(5):                                                                 # pigeon holes
        K.prim("cube", "o2", fr, E, loc=(-1.35, -.20, 1.0 + .34 * j), scale=(.98, .17, .018), size=2)
    for i in range(6):
        K.prim("cube", "o2", fr, E, loc=(-2.32 + .388 * i, -.20, 1.68), scale=(.018, .17, .69), size=2)
    for i in range(5):
        for j in range(4):
            for q in range(r.randint(1, 3)):
                K.prim("cylinder", "o3", pp, E, loc=(-2.13 + .388 * i + r.uniform(-.09, .09), -.24, 1.06 + .34 * j + .05 * q), rot=(PI / 2, 0, r.uniform(-.2, .2)), radius=.028, depth=.26, vertices=16)
    K.light("AREA", (-1.6, -2.0, 2.6), 95 * warm, (1, .70, .40), 1.0, tgt)
    K.light("AREA", (1.23, 1.45, 1.8), 130 * red, (1, .10, .10), 1.0, tgt)
    K.light("AREA", (2.6, -1.8, 1.7), 45, (.35, .55, 1), 1.2, tgt)
    return A


def desk(loc=(0, 0, .82), w=1.3, d=.42):
    wd = K.pbr("dkw", (.22, .08, .035), .35, coat=.5, bump=.4, bscale=5, col2=(.13, .045, .02), cscale=2)
    E = K.empty("dk", loc)
    K.prim("cube", "d0", wd, E, loc=(0, 0, -.03), scale=(w, d, .03), bevel=.012, size=2)
    K.prim("cube", "d1", wd, E, loc=(0, .04, -.14), scale=(w - .1, d - .08, .08), size=2)
    for x in (-w + .1, w - .1):
        for y in (-d + .08, d - .08):
            K.prim("cylinder", "d2", wd, E, loc=(x, y, -loc[2] / 2), radius=.04, depth=loc[2], vertices=20)
    return E


def reel(par, loc):
    """The wheel that feeds the paper."""
    E = K.empty("rl", loc, par)
    go, pp = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("ppr2", (.96, .90, .74), .8, sss=.2)
    K.prim("cylinder", "r0", pp, E, rot=(0, PI / 2, 0), radius=.11, depth=.055, vertices=60)
    for q in (-1, 1):
        K.prim("torus", "r1", go, E, loc=(q * .036, 0, 0), rot=(0, PI / 2, 0), major_radius=.13, minor_radius=.008, major_segments=60)
        for k in range(5):
            a = 2 * PI * k / 5
            K.prim("cylinder", "r2", go, E, loc=(q * .036, .065 * math.cos(a), .065 * math.sin(a)), rot=(PI / 2 - a, 0, 0), radius=.006, depth=.13, vertices=10)
    return E


def sparks(n=22, r=.006, col=(1, .30, .08)):
    m = K.pbr("spk6", (1, .6, .3), .4, emit=col, es=6.)
    O = [(K.prim("ico_sphere", "sp", m, None, subdivisions=2, radius=r), i) for i in range(n)]

    def f(t, at, on=True, s=.22):
        for o, i in O:
            q = (t * 4 + i / n) % 1
            a = i * 2.4
            o.location = Vector(at) + Vector((s * q * math.cos(a), .6 * s * q * math.sin(a), s * q * (1.5 - 2.2 * q) * (.6 + .7 * ((i * 7) % 5) / 5))) if on else (0, 0, -30)
            o.scale = (1.1 - q,) * 3
    return f


def s_alone(S, T):
    """Nobody is at the desk. The brass lever hammers, the paper runs. Two big eyes come up behind it."""
    A = office()
    D = desk()
    E, KA = key(D)
    E.scale, E.rotation_euler.z = (1.15,) * 3, .35
    b = W.burghi()
    rl = reel(D, (-.42, .10, .16))
    o, lay = W.paper(170)
    f = sparks(16)
    HL = K.light("POINT", (0, 0, 0), 0, (1, .4, .15), .02)

    def anim(t, lt, u):
        A.move(t)
        d = tap(lt)
        KA.rotation_euler.x = .085 * d
        rl.rotation_euler.x = -lt * 3
        ln = .5 + 1.3 * lt / 3
        lay(lambda q: (-.42 + .10 * math.sin(q * 9) * q, lerp(.0, -.42, min(1, q * 1.6)) - .06 * math.sin(q * 14) * q, .93 + .03 * math.sin(q * 11 + lt * 4) * q - .10 * q - (max(0, q - .625) * ln * .9)), lambda q: (1, .15 * math.sin(q * 9), 0))
        at = E.matrix_world @ Vector((0, -.17, .10))
        f(lt, at, bool(d), .16)
        HL.location, HL.data.energy = at + Vector((0, -.03, .02)), .8 * d
        k = ease(seg(lt, .35, .85))
        place(b, .34, .62, lerp(-.45, .06, k), -.15)
        C.act(t, T.amp(t, "B"), look=(-.55, -.7), wide=.8, brow=-.7, nod=.05 + .03 * d, arms=(.4, .4), blink=lt - 1.3)
        cam((lerp(-1.1, .25, ease(u)), lerp(-1.35, -1.9, u), lerp(1.02, 1.42, ease(u))), (lerp(-.1, .12, u), .1, lerp(.95, 1.12, ease(u))), 30, roll=lerp(-.14, .05, u))
        return {}
    return anim


def s_cut(S, T):
    """Outside: the last post, a wire that ends in the air, and it is alive."""
    A = W.night(1., W.RED, (0, 0, 1.4))
    h = W.desert(3)
    L = W.Line((1.2, .3, 0), (-13, 17, 0), 7, 3.0, h)
    W.house((4.6, 6.4, 0), 3.0, 2.3, (.42, .13, .08), -.35, seed=1)
    W.cactus((-3.2, 4.5, h(-3.2, 4.5)), 1., 2, (.42, .16, .05))
    W.cactus((3.0, 13, .1), 1.3, 5)
    z = W.ziad((-.55, .25, 0), .1)
    n = 46
    cu = K.pbr("cwr2", (.95, .38, .12), .25, 1., emit=(1, .22, .04), es=.7)
    WR = K.mesh("wr", [(0, 0, 0)] * (n * 8), [(j * 8 + q, j * 8 + (q + 1) % 8, (j + 1) * 8 + (q + 1) % 8, (j + 1) * 8 + q) for j in range(n - 1) for q in range(8)], cu)
    f = sparks(26, .012)
    HL = K.light("POINT", (0, 0, 0), 0, (1, .4, .15), .04)
    top = L.T[0][0] + L.T[0][1] * -1

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t)
        s = math.sin(lt * 5.2) + .4 * math.sin(lt * 11)
        end = Vector((.42 + .22 * s, -.35 + .16 * math.cos(lt * 4.1), 1.55 + .10 * math.sin(lt * 7)))
        mid = (top + end) / 2 + Vector((.35 * math.sin(lt * 5.2 - 1), -.2, -.55))
        for j in range(n):
            q = j / (n - 1)
            p = top * (1 - q) ** 2 + mid * 2 * q * (1 - q) + end * q * q
            for i in range(8):
                a = 2 * PI * i / 8
                WR.data.vertices[j * 8 + i].co = p + Vector((math.cos(a), math.sin(a), .3 * math.cos(a))) * .015
        WR.data.update()
        f(lt, end, True, .34)
        HL.location, HL.data.energy = end + Vector((0, -.1, 0)), 14 * (.6 + .4 * math.sin(lt * 40))
        hands(z, HANG, ((.30, -.45, 1.42 + .05 * s, -.2, .3), (-.34, -.36, 1.25, .1, .3)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.9, lids=.4, jaw=T.amp(t, "Z"), yaw=.35, pitch=-.03, lean=-.10, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-2.2, .5, ease(u)), lerp(-3.0, -4.4, u), lerp(.7, 1.1, u)), (lerp(.1, .0, u), .5, lerp(1.45, 1.95, ease(u))), 25, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_ghost(S, T):
    """What Burghi imagines: a sheet with reading glasses, deep in a novel."""
    K.world((.02, .012, .06), 1)
    K.Fog(5, 16, (.05, .02, .17), .8)
    D = desk((0, 0, .80), .9, .38)
    E, KA = key(D)
    cn = V.candle((-.62, -.05, .80), .14, power=9)
    G = K.empty("gh", (0, .55, .72))
    n, m = 90, 40
    sh = K.mesh("gs", [(0, 0, 0)] * (n * (m + 1)), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], K.pbr("gsm2", (.55, .66, .90), .7, sss=.4, emit=(.25, .40, 1), es=.10, alpha=.94), G)
    e = Z5.eyes(G, .085, .115, -.36, .86)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for q in (-1, 1):
        K.prim("torus", "gg", go, G, loc=(q * .115, -.43, .80), rot=(PI / 2, 0, 0), major_radius=.085, minor_radius=.008, major_segments=44)
    K.tube("gg", [(-.035, -.435, .81), (0, -.45, .83), (.035, -.435, .81)], .007, go, G)
    mo = K.prim("uv_sphere", "gm", K.pbr("gmm", (.05, .03, .12), .5), G, loc=(0, -.375, .63), scale=(.05, .02, .03), segments=30, ring_count=20)
    H = [K.prim("uv_sphere", "ga", sh.data.materials[0], None, segments=40, ring_count=28) for _ in range(2)]
    pp = K.pbr("oph", (.90, .82, .62), .85, sss=.2)
    P = [K.prim("cube", "pg", pp, None, scale=(.13, .002, .17), size=2) for _ in range(9)]
    K.light("AREA", (-2, -3, 3), 38, (.65, .70, 1), 1.4, (0, .3, 1.3))
    K.light("AREA", (1.8, 2.6, 2.2), 90, (.45, .20, 1), 1.4, (0, .4, 1.3))

    def anim(t, lt, u):
        V.flick(cn, t, 1, .2)
        co = []
        for j in range(m + 1):
            q = j / m
            r = .36 * math.sin(min(1, q * 2.3) * PI / 2) ** .8 * (1 + .30 * max(0, q - .4))
            z = 1.18 - 1.25 * q ** 1.25
            for i in range(n):
                a = 2 * PI * i / n
                k = 1 + .16 * max(0, q - .35) * math.sin(6 * a + 2 * t) + .06 * q * math.sin(3 * a - 3 * t)
                co += (r * k * math.cos(a) + .10 * q * q * math.sin(t * 2.1), r * k * math.sin(a), z + .06 * max(0, q - .8) * math.sin(6 * a + 4 * t))
        sh.data.vertices.foreach_set("co", co)
        sh.data.update()
        d = tap(lt)
        KA.rotation_euler.x = .085 * d
        G.location.z, G.rotation_euler = .74 + .05 * math.sin(t * 2.4), (.10, .07 * math.sin(t * 1.7), .06 * math.sin(t))
        Z5.look(e, .3 * math.sin(lt * 5), -.7, .085, lt - .9, .1)
        mo.scale = (.03 + .025 * abs(math.sin(lt * 6)), .02, .018 + .03 * abs(math.sin(lt * 6)))
        H[0].location, H[0].scale = (.03, -.22, .98 - .05 * d), (.07, .10, .055)
        H[1].location, H[1].scale = (-.36, .05, 1.10 + .05 * math.sin(lt * 4)), (.07, .08, .07)
        for i, o in enumerate(P):                                                       # finished pages float away
            q = (lt * .28 + i / 9) % 1
            a = i * 2.2 + q * 3
            o.location = (.45 + .75 * q * math.cos(a) + .3 * q, .6 + .5 * q * math.sin(a), .95 + 1.7 * q)
            o.rotation_euler = (q * 5 + i, q * 3, a)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.2, -2.7, u), lerp(1.1, 1.45, u)), (.05, .2, lerp(1.20, 1.38, u)), 27, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_battery(S, T):
    """Blue jars, copper and zinc: the machine's supper. Ziad points: out with it."""
    A = office(1.1, .8)
    D = desk((.35, .15, .82))
    J = W.jars(D, 5)
    J.location = (-.15, -.08, 0)
    z = W.ziad((-.85, .55, 0), .35)
    E, KA = key(D)
    E.location, E.rotation_euler.z = (.85, -.05, 0), -.5
    BL = K.light("POINT", (.2, -.35, 1.05), 9, (.15, .45, 1), .15)
    p = T.w(3, 1) - T.w(3) + .2

    def anim(t, lt, u):
        A.move(t)
        KA.rotation_euler.x = .085 * tap(lt)
        BL.data.energy = 7 + 4 * math.sin(t * 11)
        k = ease(seg(lt, p - .35, p))
        hands(z, HANG, ((lerp(.30, .46, k), lerp(-.35, -.62, k), lerp(1.15, 1.30, k), -.3, .2), (-.34, -.34, 1.10, .2, .4)), ease(seg(lt, .1, .45)))
        K.face(z, brows=.5, lids=.2, jaw=T.amp(t, "Z"), yaw=lerp(.1, .5, k), pitch=.10, lean=-.06, blink=lt - .5)
        S3.wear(z)
        cam((lerp(1.5, .1, ease(u)), lerp(-1.9, -2.5, u), lerp(1.0, 1.35, u)), (lerp(.2, -.1, u), .2, lerp(1.05, 1.25, u)), 26, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_faster(S, T):
    """He hugs the whole battery. Behind his back the lever is a blur and the paper climbs like a fountain."""
    A = office(1., 1.3)
    D = desk((.75, .25, .82), .8)
    E, KA = key(D)
    E.scale = (1.2,) * 3
    b = W.burghi()
    J = W.jars(None, 4)
    o, lay = W.paper(260, .06)
    f = sparks(26, .008)
    HL = K.light("POINT", (.75, -.05, 1.15), 0, (1, .4, .15), .03)
    BL = K.light("POINT", (-.5, -.7, 1.2), 5, (.15, .45, 1), .12)

    def anim(t, lt, u):
        A.move(t)
        d = math.sin(lt * 75) > 0
        KA.rotation_euler.x = .085 * d
        f(lt * 1.6, (.75, .02, .96), True, .34)
        HL.data.energy = 3 + 2 * d
        s = math.sin(lt * 23)
        place(b, -.42 + .012 * s, -.05, 0, lerp(.0, .55, ease(seg(lt, 1.0, 1.4))))
        C.act(t, T.amp(t, "B"), look=(lerp(0, .9, ease(seg(lt, .9, 1.1))), .1), wide=.9, brow=-.9, shake=.4, tilt=.05 * s, arms=(1.15, 1.15), blink=lt - .6)
        J.location, J.rotation_euler = (-.40 + .012 * s, -.52, .78 + .01 * s), (0, .06 * s, .05)
        g = ease(seg(lt, 0, .8))
        lay(lambda q: (.75 + .34 * q * math.sin(q * 17 - lt * 7), .10 + .20 * q * math.cos(q * 15 - lt * 7) - .3 * q, .96 + g * (2.9 * q - 2.1 * q * q)), lambda q: (math.cos(q * 6 + lt * 3), .4 * math.sin(q * 6 + lt * 3), .15))
        cam((lerp(-1.1, .7, ease(u)), lerp(-2.0, -2.7, u), lerp(1.25, 1.15, u)), (lerp(-.2, .18, ease(u)), 0, lerp(1.15, 1.35, u)), 26, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_train(S, T):
    """1859 comes round the bend with its lamps on."""
    A = W.night(1., W.RED, (0, 2, 1.4))
    h = W.desert(5, flat=9)
    W.railway(-24, 24, 1.2)
    for x, y, s, q in ((-5.6, 6.5, 1.2, 3), (6.2, 5.2, 1.0, 4), (2.6, 9.5, 1.4, 6)):
        W.cactus((x, y, h(x, y)), s, q, (.55, .10, .06) if q == 4 else None)
    TR = K.empty("tr", (0, 1.2, .16))
    bk, rd, go = K.pbr("trb", (.02, .025, .035), .25, .6, coat=.6), K.pbr("trr", (.70, .03, .03), .35, coat=.6), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "t0", bk, TR, loc=(.4, 0, 1.0), rot=(0, PI / 2, 0), radius=.46, depth=2.5, vertices=60, bevel=.03)
    for x in (-.7, .1, .9, 1.62):
        K.prim("torus", "t1", go, TR, loc=(x, 0, 1.0), rot=(0, PI / 2, 0), major_radius=.465, minor_radius=.022, major_segments=60)
    V.lathe("t2", [(.13, 0), (.14, .35), (.30, .75), (.33, .85), (.24, .92), (0, .92)], bk, TR, n=40).location = (1.15, 0, 1.38)
    V.lathe("t3", [(.17, 0), (.19, .10), (.13, .24), (0, .28)], go, TR, n=40).location = (.35, 0, 1.42)
    K.prim("cube", "t4", rd, TR, loc=(-1.35, 0, 1.30), scale=(.55, .55, .72), bevel=.03, size=2)
    K.prim("cube", "t5", bk, TR, loc=(-1.35, 0, 2.08), scale=(.68, .66, .05), bevel=.03, size=2)
    K.prim("cube", "t6", K.pbr("wgl9", (1, .6, .25), .3, emit=(1, .52, .18), es=2.), TR, loc=(-1.35, -.555, 1.55), scale=(.30, .012, .26), size=2)
    K.prim("cube", "t7", rd, TR, loc=(.2, 0, .50), scale=(2.1, .42, .09), bevel=.02, size=2)
    v = []
    for i in range(9):                                                                 # cow catcher
        y = -.44 + .11 * i
        K.tube("t8", [(1.75, y, .55), (2.45 - abs(y) * .9, y * .75, .06)], .022, rd, TR)
    WH = []
    for x, r in ((-1.45, .42), (-.55, .42), (.75, .26), (1.35, .26)):
        w = K.empty("wh", (x, -.47, r + .02), TR)
        K.prim("torus", "t9", rd, w, rot=(PI / 2, 0, 0), major_radius=r - .03, minor_radius=.035, major_segments=60)
        K.prim("cylinder", "t9", go, w, rot=(PI / 2, 0, 0), radius=.06, depth=.10, vertices=24)
        for k in range(8):
            a = PI * k / 4
            K.prim("cylinder", "t9", rd, w, loc=(.5 * r * math.sin(a), 0, .5 * r * math.cos(a)), rot=(0, a, 0), radius=.014, depth=r, vertices=10)
        WH.append((w, r))
    rod = K.prim("cube", "t10", go, TR, loc=(-1.0, -.56, .44), scale=(.52, .018, .035), bevel=.01, size=2)
    K.prim("cylinder", "t11", go, TR, loc=(1.72, 0, 1.62), rot=(0, PI / 2, 0), radius=.16, depth=.20, vertices=40, bevel=.02)
    K.prim("cylinder", "t12", K.pbr("lmp", (1, .9, .7), .3, emit=(1, .80, .50), es=7.), TR, loc=(1.83, 0, 1.62), rot=(0, PI / 2, 0), radius=.13, depth=.02, vertices=40)
    K.light("SPOT", (1.9, 0, 1.62), 2600, (1, .82, .55), .1, (9, 0, .3), TR, 46)
    NB = V.digits("1859", K.pbr("nbr", (1, .72, .28), .4, emit=(1, .36, .04), es=1.1), 1.45, .05, .02, TR, (-.05, -.62, .62))
    NB.data.align_x = "CENTER"
    TC = K.empty("tc", (-4.0, 0, 0), TR)                                                # one coach
    K.prim("cube", "u0", K.pbr("trg", (.04, .20, .12), .4, coat=.5), TC, loc=(0, 0, 1.25), scale=(1.75, .58, .72), bevel=.04, size=2)
    K.prim("cube", "u1", bk, TC, loc=(0, 0, 2.02), scale=(1.85, .68, .06), bevel=.04, size=2)
    for i in range(5):
        K.prim("cube", "u2", bpy.data.materials["wgl9"], TC, loc=(-1.3 + .65 * i, -.585, 1.42), scale=(.21, .012, .27), size=2)
    for x in (-1.1, 1.1):
        w = K.empty("wh", (x, -.47, .30), TC)
        K.prim("torus", "t9", rd, w, rot=(PI / 2, 0, 0), major_radius=.25, minor_radius=.035, major_segments=50)
        WH.append((w, .28))
    sm = K.pbr("stm", (.75, .70, .82), 1., sss=.3, emit=(.6, .12, .16), es=.12)
    PF = [(K.prim("ico_sphere", "pf", sm, None, subdivisions=4), i) for i in range(26)]
    for o, i in PF:
        for w in o.data.vertices:
            w.co *= 1 + .22 * K.fbm(w.co.x * 2 + i, w.co.y * 2, w.co.z * 2, 3)

    def anim(t, lt, u):
        A.move(t)
        D = max(.1, lt / max(u, 1e-3))
        x = lerp(-11, .6, 1 - (1 - min(1, u * 1.05)) ** 2.2)
        TR.location.x, TR.location.z = x, .16 + .012 * math.sin(lt * 31)
        for w, r in WH:
            w.rotation_euler.y = x / r
        a = x / .42
        rod.location = (-1.0 + .22 * math.sin(a), -.56, .44 + .22 * math.cos(a))
        for o, i in PF:
            q = (lt * .55 + i / 26) % 1
            t1 = lt - q / .55
            u1 = max(0, t1 / D)
            x1 = lerp(-11, .6, 1 - (1 - min(1, u1 * 1.05)) ** 2.2) if t1 > 0 else -11
            o.location = (x1 + 1.15 - .5 * q + .15 * math.sin(i * 3), 1.2 + .3 * q * math.sin(i * 5), 2.55 + 2.4 * q)
            o.scale = (.12 + .55 * q ** .7,) * 3
        cam((lerp(3.8, 1.2, ease(u)), lerp(-4.4, -6.4, ease(u)), lerp(.5, 1.5, u)), (lerp(-1.6, .2, ease(u)), 1.2, lerp(1.2, 1.55, u)), lerp(24, 27, u), roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_read(S, T):
    """He reads the strip through his own fingers, nose to the ink. It is as long as a snake and has no spaces."""
    A = office(1.2, 1.)
    b = W.burghi()
    o, lay = W.paper(240, .10)
    place(b, 0, .35, 0, 0)

    def anim(t, lt, u):
        A.move(t)
        x = .5 * math.sin(lt * 7)
        C.act(t, T.amp(t, "B"), look=(x, -.55), wide=.6, brow=.3, nod=.06, tilt=.05 * math.sin(lt * 3), arms=(1.25, 1.25), blink=lt - .7)
        lay(lambda q: (lerp(-1.9, 1.9, q), -.30 - .18 * math.cos((q - .5) * 5) + .03 * math.sin(q * 20 - lt * 6), 1.02 + .55 * (2 * q - 1) ** 2 * (1 if q < .5 else -.9) + .02 * math.sin(q * 17 + lt * 5)), lambda q: (.35 * (2 * q - 1), -.2, 1), 0, 1)
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.9, -1.6, u), lerp(1.2, 1.38, u)), (0, 0, lerp(1.10, 1.18, u)), 28, roll=lerp(-.08, .10, u))
        return {}
    return anim


def flame(par, s=1.):
    E = K.empty("fl", (0, 0, 0), par)
    for k, (c, e, q) in enumerate((((1, .16, .01), 2.2, 1.), ((1, .55, .10), 3.6, .62))):
        o = V.lathe("f", [(0, 0), (.055, .03), (.07, .08), (.045, .16), (.018, .23), (0, .27)], K.pbr("flm%d" % k, c, .6, emit=c, es=e, alpha=.85 if k == 0 else 1), E, n=24)
        o.scale = (q, q, q)
        o.location.y = -.03 * k
    E.scale = (s,) * 3
    return E


def s_fire(S, T):
    """A spark jumps, and a flame runs along the strip like a train on its track, straight at his nose."""
    A = office(.8, 1.4)
    b = W.burghi()
    o, lay = W.paper(260, .09)
    FL = [flame(None, 1.) for _ in range(5)]
    f = sparks(30, .010)
    L = K.light("POINT", (0, 0, 0), 60, (1, .42, .10), .06)
    w7 = T.w(7) - T.we(6) - .55
    say = T.w(7, 1) - T.we(6) - .55 if len(T.lines[7]["words"]) > 1 else w7 + .4

    def P(q, t):
        a = lerp(2.7, 0, q)
        return Vector((-.10 + (.15 + 1.45 * (1 - q)) * math.sin(a * 2.0), -.42 + .55 * (1 - q) * math.cos(a * 2.0) - .1 * q, 1.03 - .55 * (1 - q) + .28 * math.sin(a * 2 + 1) * (1 - q) + .015 * math.sin(q * 30 + t * 6)))

    def anim(t, lt, u):
        A.move(t)
        k = ease(seg(lt, .15, say))
        lay(lambda q: P(q, t), lambda q: (.4 * (1 - q), .1, 1), min(.97, k * .97), 1)
        p = P(min(.97, k * .97), t)
        for i, F in enumerate(FL):
            F.location = P(min(1, k * .97 + .012 * i), t) + Vector((0, 0, .02))
            F.scale = (.9 + .25 * math.sin(lt * 31 + i * 2),) * 2 + ((1.1 + .35 * math.sin(lt * 37 + i * 3)) * (1 - .12 * i),)
        f(lt, p, True, .30)
        L.location, L.data.energy = p + Vector((0, -.15, .15)), 26 * (.8 + .2 * math.sin(lt * 43))
        s = seg(lt, say - .15, say)
        place(b, 0, .35 + .10 * s, .10 * s * abs(math.sin(lt * 20)), 0)
        C.act(t, T.amp(t, "B"), look=(max(-1, min(1, p.x * 1.3)), max(-1, (p.z - 1.3) * 1.5)), wide=.5 + .5 * s, brow=-.4 - .6 * s, nod=.05 - .15 * s, arms=(1.2 + 1.2 * s, 1.2 + 1.2 * s), shake=s, blink=9)
        cam((lerp(1.3, -.3, ease(u)), lerp(-2.7, -1.9, u), lerp(.8, 1.25, u)), (0, 0, lerp(.95, 1.18, u)), 26, roll=lerp(.12, -.10, u))
        return {}
    return anim


def ash(n=60, seed=3):
    r = random.Random(seed)
    m, g = K.pbr("ash6", (.02, .018, .02), .9), K.pbr("ash7", (.2, .03, .01), .9, emit=(1, .20, .02), es=2.4)
    O = [(K.prim("cube", "as", g if i % 4 == 0 else m, None, scale=(r.uniform(.008, .02), .0015, r.uniform(.006, .02)), size=2), r.uniform(-1.3, 1.3), r.uniform(-.8, .9), r.random(), r.uniform(.6, 1.5)) for i in range(n)]

    def f(t):
        for o, x, y, p, v in O:
            q = (t * .22 * v + p) % 1
            o.location = (x + .15 * math.sin(t * 2 + p * 20), y, 2.4 - 2.2 * q)
            o.rotation_euler = (t * 3 * v + p * 9, t * 2 * v, p * 7)
    return f


def s_ash(S, T):
    """Ziad beats the flames out with his cap and coughs a small cloud."""
    A = office(1., 1.1)
    D = desk((.35, -.05, .74), .75, .36)
    z = W.ziad((0, .62, 0), -.05)
    FL = [flame(D, 1.) for _ in range(4)]
    for i, F in enumerate(FL):
        F.location = (-.25 + .16 * i, -.05 + .05 * (i % 2), 0)
    c2 = W.cap(None, (.35, .03, .03))
    c2.scale = (.62,) * 3
    f = ash()
    L = K.light("POINT", (.35, -.1, 1.0), 20, (1, .42, .10), .06)

    def anim(t, lt, u):
        A.move(t)
        f(t)
        hit = abs(math.sin(lt * 7.5))
        k = 1 - ease(seg(lt, .3, 1.5))
        for i, F in enumerate(FL):
            F.scale = (max(.001, k) * (1 + .2 * math.sin(lt * 31 + i)),) * 2 + (max(.001, k * (.6 + .6 * hit)),)
        L.data.energy = 14 * k + .5
        e = 1 - ease(seg(lt, 1.5, 1.9))
        p = Vector((.30, -.48, lerp(1.10, .92 + .42 * hit, e)))
        hands(z, HANG, ((p.x, p.y, p.z, -.2, .2), (-.32, -.36, 1.08, .2, .4)), 1)
        c2.location, c2.rotation_euler = p + Vector((.05, .44, -.06)), (.5 + .5 * hit * e, .1, .2)
        K.face(z, brows=.6, lids=0, jaw=T.amp(t, "Z"), yaw=.05, pitch=lerp(.18, .02, 1 - e), lean=-.05, blink=lt - 1.7)
        for o in S3.HATS[z.name][0].children_recursive:
            o.hide_render = True
        cam((lerp(-1.4, .2, ease(u)), lerp(-2.3, -2.6, u), lerp(1.55, 1.30, u)), (.10, .2, lerp(1.10, 1.25, u)), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_hot(S, T):
    """What is left of the message: a black face, a white grin and a cap that smokes."""
    A = office(1.2, .9)
    b = W.burghi()
    place(b, 0, .30, 0, 0)
    bk = K.pbr("sot", (.02, .30, .32), .7, bump=.4, bscale=30, col2=(.10, .13, .14), cscale=5)      # grey dust on teal
    H = bpy.data.objects["b_head"]
    for o in H.children:                                                                 # soot on the head, never on the eyes
        if o.type == "MESH" and o.data.materials and o.dimensions.x > .4:
            o.data.materials[0] = bk
    f = ash(50, 8)
    sm = K.pbr("smk6", (.35, .33, .38), 1., sss=.3, alpha=.85)
    PF = [(K.prim("ico_sphere", "pf", sm, None, subdivisions=4), i) for i in range(12)]
    for o, i in PF:
        for w in o.data.vertices:
            w.co *= 1 + .25 * K.fbm(w.co.x * 2 + i, w.co.y * 2, w.co.z * 2, 3)

    def anim(t, lt, u):
        A.move(t)
        f(t)
        C.act(t, T.amp(t, "B"), look=(0, lerp(.6, 0, ease(seg(lt, .4, .7)))), wide=.5, brow=.5, tilt=lerp(.14, -.04, u), arms=(.5, .5), blink=.08 if lt < .22 else lt - .9)
        for o, i in PF:
            q = (lt * .5 + i / 12) % 1
            o.location = (.10 * math.sin(i * 3 + q * 6), .32 + .08 * math.cos(i * 4), 1.62 + 1.0 * q)
            o.scale = (.03 + .13 * q * (1.3 - q),) * 3
        cam((lerp(-.75, .35, ease(u)), lerp(-1.7, -1.35, u), lerp(1.45, 1.30, u)), (0, .2, 1.28), 29, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_who(S, T):
    """They open the door. The whole sky is the answer, but they are looking at the wire."""
    A = W.night(1.25, W.RED, (0, 1, 1.2), seed=2.)
    h = W.desert(7)
    L = W.Line((2.6, 2.0, 0), (-6, 30, 0), 9, 3.0, h)
    W.house((-3.4, 3.2, 0), 2.8, 2.4, (.45, .14, .08), .45, seed=1)
    W.house((-6.6, 6.6, 0), 2.6, 2.1, (.10, .22, .26), .55, seed=2)
    W.cactus((4.4, 7.5, h(4.4, 7.5)), 1.2, 3, (.50, .12, .05))
    W.cactus((1.0, 12.5, h(1, 12.5)), 1.1, 8)
    z, b = W.ziad((.48, -.2, 0), PI - .35), W.burghi()
    K.light("AREA", (.2, -3.2, 2.2), 70, (1, .62, .32), 1., (0, 0, 1.1))
    a2 = T.w(10, 3) - T.w(10) + .3 if len(T.lines[10]["words"]) > 3 else 1.4

    def anim(t, lt, u):
        A.move(t, lerp(.7, 1.15, ease(u)))
        L.pulse(t)
        hands(z, HANG, ((.34, -.36, 1.12, .2, .4), (-.34, -.36, 1.12, .2, .4)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.5, lids=.2, jaw=.1 * T.amp(t, "Z"), yaw=lerp(-.1, .35, ease(seg(lt, .8, 1.4))), pitch=-.18, blink=9)
        S3.wear(z)
        place(b, -.45, -.15, 0, lerp(PI - .2, PI + .5, ease(seg(lt, a2, a2 + .4))))
        C.act(t, 0, look=(0, .6), wide=.7, brow=-.4, nod=-.14, arms=(.6, 1.6), blink=9)
        q = ease(u)
        cam((lerp(-.3, .5, q), lerp(-1.9, -5.2, q), lerp(1.0, 2.7, q)), (0, 4, lerp(1.7, 2.75, q)), lerp(26, 22, q), roll=lerp(-.07, .03, u))
        return {}
    return anim


def sfx(T):
    return []
