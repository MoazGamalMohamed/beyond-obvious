"""FILM 10, scene 8: the thirsty lady. The Sun on a bar stool: three glasses out, one glass back, the rest came through the door that is shut.

Lines: 0 B what do you drink, madam? | 1 Z she drinks the sea. She takes three glasses... | 2 Z and the rivers and the rain give one glass back | 3 B and the rest? | 4 Z it came from the ocean. From the closed door | 5 B so: a small tap, and a thirsty guest!
6 Z and if the door were closed today, all of it would dry in about a thousand years | 7 B a thousand years? that is long | 8 Z in the life of the Earth? this is one sip! | 9 B madam! the bill please! | (the Sun burps, very politely)
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import norse as N
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1004_salt import chair
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "Live Science"), (6, 6, "Hsü, Ryan & Cita 1973")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bar)), dict(t0=w(1) - .3, f=live(s_three)), dict(t0=w(2) - .3, f=live(s_one)), dict(t0=w(3) - .3, f=live(s_scale)), dict(t0=w(4) - .3, f=live(s_tap)), dict(t0=w(5) - .3, f=live(s_tub)),
            dict(t0=w(6) - .3, f=live(s_thousand)), dict(t0=w(7) - .3, f=live(s_long)), dict(t0=w(8) - .3, f=live(s_sip)), dict(t0=w(9) - .3, f=live(s_bill)), dict(t0=T.we(9) + .2, f=live(s_burp))]


GLS = lambda: K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.16)
WTR = lambda a=.88: K.pbr("wtg%.2f" % a, (.01, .42, .44), .05, coat=1., alpha=a, emit=(0, .32, .34), es=.4)
FOA = lambda: K.pbr("foa", (.92, .98, .94), .8, bump=.6, bscale=14)
WOOD = lambda: K.pbr("dkw2", (.36, .13, .04), .4, coat=.5, bump=.4, bscale=6)


def glass(par=None, loc=(0, 0, 0), s=1., stem=False, fill=.8, mat=None):
    """A drinking glass 1 high (times s). Returns (E, set_fill)."""
    E = K.empty("gls", loc, par)
    E.scale = (s,) * 3
    z0 = .34 if stem else .03
    V.lathe("gs", ([(0, .02), (.24, .02), (.24, 0), (.03, .03), (.025, .28), (.16, .38), (.30, .62), (.33, 1.0), (.345, 1.0), (.315, .60)] if stem else [(0, .02), (.24, .02), (.33, 1.), (.345, 1.), (.26, 0), (0, 0)]), GLS(), E, n=70)
    L = V.lathe("gw", [(0, 0), (.16 if stem else .235, 0), (.27 if stem else .27, .4), (.305 if stem else .31, 1.0), (0, 1.0)], mat or WTR(), E, n=60)
    L.location.z = z0

    def setf(k):
        k = max(.004, k)
        L.scale = (lerp(.85, 1, k), lerp(.85, 1, k), (.94 - z0) * k)
    setf(fill)
    return E, setf


def seabox(x0, x1, y0, y1, z=0., n=120, deep=1.2):
    """A piece of sea with moving waves and glass-blue cut sides. move(t, level)."""
    m = 70
    P = [(lerp(x0, x1, i / n), lerp(y0, y1, j / m)) for j in range(m + 1) for i in range(n + 1)]
    o = K.mesh("sbx", [(x, y, z) for x, y in P], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("sbm", (.01, .34, .38), .08, coat=1., emit=(0, .22, .24), es=.4), None)
    A = np.array(P)

    def move(t, lv=0., amp=1.):
        zz = z + lv + amp * (.05 * np.sin(A[:, 0] * 2.2 + t * 2.3) + .04 * np.sin(A[:, 1] * 2.9 - t * 1.9) + .025 * np.sin((A[:, 0] + A[:, 1]) * 5 + t * 3.6))
        o.data.vertices.foreach_set("co", np.stack([A[:, 0], A[:, 1], zz], 1).astype(np.float32).ravel())
        o.data.update()
    move(0)
    return o, move


def s_bar(S, T):
    """The terrace bar over the white hole, evening lamps on a string. The Sun sits on a bar stool that bends under her; he polishes a glass that melts a little in his hand."""
    H_.air("dusk", tgt=(0, 0, 1.2), sunx=-12, y=60, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(46, 7, 33, 130)
    K.prim("cube", "ba", WOOD(), None, loc=(-.35, .15, .50), scale=(1.35, .26, .50), size=2, bevel=.03)
    K.prim("cube", "ba", H_.GOLD(), None, loc=(-.35, .10, 1.02), scale=(1.45, .36, .025), size=2, bevel=.012)
    for i in range(6):
        K.prim("cube", "ba", K.pbr("bap%d" % (i % 2), (H_.TURQ, (.80, .30, .04))[i % 2], .5, coat=.4), None, loc=(-1.48 + .45 * i, -.118, .52), scale=(.18, .015, .38), size=2, bevel=.01)
    K.prim("cube", "ba", WOOD(), None, loc=(-.35, 1.65, 1.15), scale=(1.5, .16, 1.15), size=2, bevel=.03)
    q = random.Random(3)
    for r in range(3):
        for i in range(9):
            c = ((.90, .42, .03), (.02, .40, .34), (.70, .10, .02), (.90, .70, .16))[q.randrange(4)]
            h = q.uniform(.30, .46)
            V.lathe("bo", [(0, 0), (.075, 0), (.08, h * .5), (.03, h * .72), (.028, h), (0, h)], K.pbr("bot%.2f" % c[0], c, .08, coat=1., alpha=.85, emit=c, es=.35), None, n=30).location = (-1.6 + .31 * i, 1.42, .72 + .55 * r)
        K.prim("cube", "ba", H_.GOLD(), None, loc=(-.35, 1.42, .705 + .55 * r), scale=(1.45, .10, .012), size=2)
    LB = []
    for i in range(15):
        f = i / 14
        LB.append(K.prim("uv_sphere", "lb", K.pbr("lbm", (1, .80, .4), .4, emit=(1, .66, .24), es=6.), None, loc=(lerp(-3.4, 3.4, f), .9, 3.05 - .5 * math.sin(PI * ((f * 2) % 1))), radius=.05, segments=16, ring_count=10))
    K.tube("ls", [(lerp(-3.4, 3.4, i / 40), .9, 3.10 - .5 * math.sin(PI * ((i / 20) % 1))) for i in range(41)], .010, K.pbr("blk", (.02, .02, .02), .8))
    SU = H_.Sun((1.45, -.15, 1.72), .62)
    K.light("POINT", (1.2, -1.3, 2.0), 40, (1, .62, .26), .5)
    ST = K.tube("st", [(1.45, -.15, 1.05), (1.52, -.15, .55), (1.45, -.15, .02)], .05, H_.GOLD())
    K.prim("cylinder", "st", K.pbr("prt", H_.RED, .55), None, loc=(1.45, -.15, 1.07), radius=.30, depth=.09, vertices=50, bevel=.02)
    K.prim("cylinder", "st", H_.GOLD(), None, loc=(1.45, -.15, .02), radius=.28, depth=.04, vertices=50, bevel=.01)
    b = H_.burghi()
    G, gf = glass(None, (0, 0, 0), .30, fill=.004)
    CL = K.prim("ico_sphere", "cl", K.pbr("cre", H_.CREAM, .6), None, subdivisions=4, scale=(.10, .07, .09))

    def anim(t, lt, u):
        SU.set(t, look=(-.7, -.05), wide=.15, mouth=.25 + .15 * math.sin(lt * 3), blink=lt - 1.4, tilt=.08 * math.sin(lt * 1.7), yaw=-.35)
        SU.R.location.z = 1.74 + .03 * math.sin(lt * 3)
        w = math.sin(lt * 9)
        place(b, -.35, .72, .25, .35 + .06 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.8, .1), wide=.3, brow=.8, yaw=.15, nod=.06, arms=(1.75, 1.75 + .10 * w), blink=lt - 1.1)
        bpy.context.view_layer.update()
        p, q_ = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        G.location, G.rotation_euler = (p.x + .02, p.y - .05, p.z - .05), (.2, .25, lt)
        CL.location = (p.x + .06 + .04 * w, p.y - .10, p.z + .12 + .03 * math.cos(lt * 9))
        for i, o in enumerate(LB):
            o.scale = (1 + .25 * math.sin(lt * 6 + i * 2),) * 3
        cam((lerp(-2.5, .6, ease(u)), lerp(-3.4, -4.4, u), lerp(1.0, 1.6, u)), (lerp(.1, .3, u), .3, lerp(1.45, 1.52, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_three(S, T):
    """She drinks the sea. Three glasses as high as towers rise out of the waves, one, two, three, streaming; she bends down over the horizon with sparkling eyes."""
    H_.air("day", tgt=(0, 0, 1.4), sunx=0, y=70, z=-6, disc=False)
    o, mv = seabox(-26, 26, -6, 44, 0, 150)
    SU = H_.Sun((2.6, 14, 5.0), 3.7)
    K.light("AREA", (2, 6, 7), 700, (1, .72, .34), 3, (0, 2, 1)).visible_glossy = False
    GL = [glass(None, (x, y, -3), 2.3, fill=1.) for x, y in ((-2.3, 3.2), (-.35, 2.6), (1.55, 3.2))]
    DR = [[(K.prim("uv_sphere", "dr", WTR(), None, segments=14, ring_count=10, radius=1), random.Random(i * 31 + k).uniform(0, 6.28), random.Random(i * 7 + k).random()) for i in range(14)] for k in range(3)]
    BT = H_.rowboat((-3.6, .8, 0), (0, 0, .5), .9)
    d = T.we(1) - T.w(1) + .3
    TT = [d * f for f in (.30, .50, .68)]

    def anim(t, lt, u):
        mv(t, 0, 1.4)
        SU.set(t, look=(-.5, -.9), wide=.3 + .4 * seg(lt, TT[0], TT[2]), mouth=.2 + .6 * seg(lt, TT[2], TT[2] + .3), blink=lt - .5, nod=.30, tilt=.08 * math.sin(lt * 2))
        for k, (E, f) in enumerate(GL):
            v = max(0, lt - TT[k])
            g = 1 - math.exp(-5 * v) * math.cos(7 * v) if v else 0
            E.location.z = lerp(-3.2, .55, g) + .06 * math.sin(lt * 2 + k)
            E.rotation_euler = (0, .10 * math.exp(-2 * v) * math.sin(9 * v), 0)
            for o_, a, p in DR[k]:
                q = (lt * 1.5 + p) % 1
                x, y, z_ = E.location
                o_.location = (x + .62 * math.cos(a), y + .62 * math.sin(a), z_ - 1.2 * q * q)
                o_.scale = (.06 * (v > 0) * math.exp(-.8 * v) + .0005,) * 3
        BT.location.z, BT.rotation_euler = .02 + .07 * math.sin(lt * 2), (.10 * math.sin(lt * 2.3), .08 * math.sin(lt * 1.8), .5)
        cam((lerp(-2.0, .6, ease(u)), lerp(-3.6, -5.2, u), lerp(.8, 1.9, u)), (lerp(-.3, .2, u), 3, lerp(1.5, 2.3, u)), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_one(S, T):
    """Rivers and rain give one glass back. A small sweating cloud and a green hill with a river, both pour into the same glass; it takes them all their strength, the cloud becomes thin."""
    H_.air("day", tgt=(0, 0, 1.2), sunx=-14, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 35, 130)
    G, gf = glass(None, (.25, -.10, .0), 1.35, fill=.01)
    HL = K.terrain("hl", TB.painted("hlm2", .95, .5, 6.), (5, 4), 130, lambda x, y: 2.1 * math.exp(-((x + .3) / 1.25) ** 2 - (y / 1.0) ** 2) * (1 + .3 * K.fbm(x * 1.5, y * 1.5, 1, 4)) - .06)
    HL.location = (-2.35, .9, 0)
    TB.paint(HL, lambda c, n: TB.mix((.78, .48, .18), (.16, .36, .05), seg(c.z + .3 * K.fbm(c.x * 3, c.y * 3, 0, 3), .15, .5)))
    for i in range(16):
        q = random.Random(i)
        x, y = q.uniform(-1.1, .6), q.uniform(-.7, .2)
        z_ = 2.1 * math.exp(-((x + .3) / 1.25) ** 2 - (y / 1.0) ** 2) * (1 + .3 * K.fbm(x * 1.5, y * 1.5, 1, 4)) - .06
        K.prim("cone", "tr", K.pbr("trg", (.05, .24, .04), .9, bump=.8, bscale=12), None, loc=(-2.35 + x, .9 + y, z_ + .13), radius1=.09, radius2=0, depth=.34, vertices=16)
    rv = [(-2.45, .55, 2.0), (-2.05, .05, 1.65), (-1.7, .0, 1.42), (-1.0, -.10, 1.60), (-.35, -.10, 1.66), (.05, -.10, 1.50), (.14, -.10, 1.0)]
    RV = K.tube("rv", rv, .085, WTR(), None, [.6, 1., 1.1, 1.05, 1., .9, .7])
    PP = K.tube("pp", [(-1.55, -.05, 1.33), (-.9, -.10, 1.47), (-.32, -.10, 1.53)], .10, WOOD(), None)
    K.tube("pp", [(-.8, -.10, 0), (-.8, -.10, .7), (-.8, -.10, 1.42)], .05, WOOD(), None)
    CD = K.empty("cd", (.85, -.05, 2.55))
    CB = [K.prim("ico_sphere", "cd", K.pbr("cdm", (.95, .95, .90), .95, emit=(.9, .95, .9), es=.12, bump=.4, bscale=8), CD, loc=p, subdivisions=4, scale=(r, r * .8, r * .85)) for p, r in (((0, 0, 0), .42), ((-.42, .02, -.08), .30), ((.42, .02, -.06), .32), ((.18, .08, .24), .30), ((-.20, .08, .20), .27), ((.70, .04, -.14), .19))]
    EY = H_.Z5.eyes(CD, .075, .12, -.33, .08)
    MO = K.prim("torus", "cd", K.pbr("sumo", (.26, .03, .005), .5), CD, loc=(0, -.355, -.10), rot=(PI / 2, 0, 0), major_radius=.05, minor_radius=.016, major_segments=30)
    RN = [(K.prim("uv_sphere", "rn", WTR(), None, segments=12, ring_count=8, radius=1), random.Random(i).uniform(-.30, .10), random.Random(i + 40).uniform(-.15, .15), random.Random(i + 80).random()) for i in range(36)]
    z = H_.ziad((1.95, .55, 0), -.6)
    d = T.we(2) - T.w(2) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .2, d))
        gf(.02 + .92 * k)
        sq = .05 * math.sin(lt * 14)
        CD.location = (.60 + .03 * math.sin(lt * 9), -.05, 2.55)
        CD.scale = (lerp(1.15, .72, k) * (1 - sq), lerp(1.1, .75, k), lerp(1.15, .70, k) * (1 + sq))
        H_.Z5.look(EY, -.2, -.8, .075, 0 if int(lt * 1.2) % 2 else lt - .6, -.3)
        MO.scale = (1 - .4 * k, 1, 1)
        for o, x, y, a in RN:
            f = (lt * 1.7 + a) % 1
            o.location, o.scale = (.42 + x, -.10 + y, lerp(2.25, .1 + 1.2 * k, f)), (.018, .018, .05)
        RV.scale.x = 1
        for i in range(1):
            RV.location = (.0, .0, .010 * math.sin(lt * 17))
        hands(z, HANG, ((.34, -.24, 1.03, .1, .7), (-.42, -.42, lerp(1.0, 1.28, seg(lt, .2, .6)), .2, .2)), 1)
        K.face(z, brows=.3, lids=.1, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.05, blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(1.6, -.3, ease(u)), lerp(-4.2, -4.6, u), lerp(.8, 1.7, u)), (lerp(-.1, -.15, u), .2, lerp(1.35, 1.42, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_scale(S, T):
    """And the rest? A balance as high as a house: on the left pan three glasses, on the right one; the left sinks with a bang, the single glass flies up, and Burghi, who was sitting next to it, too."""
    H_.air("copper", tgt=(0, 0, 1.4), sunx=11, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 37, 130)
    g = H_.GOLD()
    V.lathe("sc", [(0, 0), (.60, 0), (.60, .07), (.30, .14), (.09, .26), (.07, 1.5), (.10, 2.4), (.05, 2.62), (0, 2.66)], g, None, n=60).location = (0, .4, 0)
    BM = K.empty("bm", (0, .4, 2.45))
    K.tube("sc", [(-1.55, 0, 0), (-.8, 0, .10), (0, 0, .02), (.8, 0, .10), (1.55, 0, 0)], .055, g, BM, [.7, 1, 1.3, 1, .7])
    PN = []
    for q in (-1, 1):
        E = K.empty("pn", (0, 0, 0))
        V.lathe("sc", [(0, .0), (.45, .03), (.66, .12), (.68, .12), (.46, .0), (0, -.03)], g, E, n=60)
        for k in range(3):
            a = k * 2 * PI / 3 + .5
            K.tube("sc", [(.64 * math.cos(a), .64 * math.sin(a), .12), (.32 * math.cos(a), .32 * math.sin(a), .72), (0, 0, 1.34)], .010, g, E)
        PN.append((E, q))
    GL = [glass(PN[0][0], (x, y, .02), .62, fill=.92)[0] for x, y in ((-.27, .05), (.27, .05), (0, -.24))] + [glass(PN[1][0], (-.28, -.10, .02), .62, fill=.92)[0]]
    b = H_.burghi()
    import race as R
    DU = R.Dust(20, (1, .94, .80), 5, .22)
    d = T.we(3) - T.w(3) + .5
    h0 = .55

    def anim(t, lt, u):
        v = max(0, lt - h0)
        a = -.36 * (1 - math.exp(-6 * v) * math.cos(11 * v)) if v else .03 * math.sin(lt * 8)
        BM.rotation_euler.y = a
        for E, q in PN:
            E.location = (q * 1.55 * math.cos(a), .4, 2.45 - q * 1.55 * math.sin(a) - 1.36)
            E.rotation_euler = (.03 * math.sin(lt * 7), .05 * math.sin(lt * 6 + q) + .15 * math.exp(-4 * v) * math.sin(12 * v) * (v > 0), 0)
        p = PN[1][0].location
        hop = 1.3 * v - 3.6 * v * v if 0 < v < .36 else 0
        place(b, p.x + .22, .38, p.z + .10 + max(0, hop), -.5)
        C.act(t, T.amp(t, "B"), look=(-.8, -.5), wide=1. * (v > 0), brow=-.7, yaw=-.1, nod=.05, arms=(1.2 + 1.3 * (v > 0) * math.exp(-1.5 * v), 1.2 + 1.3 * (v > 0) * math.exp(-1.5 * v)), blink=lt - 1.7)
        DU.move(max(0, v - .12), (-1.45, .1), (-1, -.4), 1. * (v > .12) * math.exp(-2 * v), .4)
        cam((lerp(-1.3, .5, ease(u)), lerp(-4.6, -5.0, u), lerp(.7, 1.6, u)), (0, .3, lerp(1.45, 1.6, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_tap(S, T):
    """It came from the ocean, from the closed door. In the cliff sits a brass tap as big as a lorry; Ziad hangs on the wheel with both hands, it does not turn; one single drop falls."""
    H_.air("copper", tgt=(0, 0, 1.4), sunx=-13, y=60, z=-6)
    H_.salt(scale=1.5)
    n = 170
    v = [(lerp(-6, 6, i / (n - 1)), 1.7 + .35 * K.fbm(lerp(-6, 6, i / (n - 1)) * .6, j * .04, 7, 5) + .04 * math.sin(j * .55), lerp(-.1, 6, j / 109)) for j in range(110) for i in range(n)]
    o = K.mesh("rk", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(109) for i in range(n - 1)], TB.painted("rkm", .95, .9, 5.), None)
    TB.paint(o, lambda c, nn: H_.strata(c.z, c.x, c.y, .40))
    g = K.pbr("brs", (.95, .56, .14), .24, .85, bump=.1, bscale=30)
    K.prim("cylinder", "tp", g, None, loc=(.45, 1.45, 2.25), rot=(PI / 2, 0, 0), radius=.62, depth=.20, vertices=60, bevel=.03)
    K.tube("tp", [(.45, 1.6, 2.25), (.45, .9, 2.28), (.45, .35, 2.25), (.45, .0, 2.02), (.45, -.08, 1.62)], .27, g, None, [1, 1, 1.15, 1.05, 1.])
    K.prim("torus", "tp", g, None, loc=(.45, -.09, 1.60), major_radius=.27, minor_radius=.06, major_segments=50)
    K.prim("cylinder", "tp", g, None, loc=(.45, .62, 2.62), radius=.12, depth=.50, vertices=40)
    WH = K.empty("wh", (.45, .62, 2.92))
    rd = K.pbr("prt", H_.RED, .55)
    K.prim("torus", "tp", rd, WH, major_radius=.46, minor_radius=.055, major_segments=70)
    for k in range(4):
        a = k * PI / 2 + .4
        K.tube("tp", [(0, 0, .02), (.23 * math.cos(a), .23 * math.sin(a), .02), (.45 * math.cos(a), .45 * math.sin(a), 0)], .035, rd, WH)
    z = H_.ziad((-.12, .15, 1.0), .35)
    K.light("SPOT", (2.2, -4, 4.2), 900, (1, .84, .58), .3, (.4, .5, 2.1), angle=36, blend=.6)
    DR = K.prim("uv_sphere", "dr", WTR(), None, segments=30, ring_count=20, radius=1)
    SP = [(K.prim("uv_sphere", "dr", WTR(), None, segments=12, ring_count=8, radius=.03), i * 2 * PI / 9) for i in range(9)]
    b = H_.burghi()
    d = T.we(4) - T.w(4) + .3
    h0 = d * .62

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        hands(z, HANG, ((.30, -.10, 1.90, .1, .1), (.0, -.14, 1.90, .1, .1)), 1)
        z.location = (-.16 + .05 * s, .62, .98)
        z.rotation_euler = (.10 * s, .10 * s, .25)
        K.face(z, brows=-.3, lids=.2, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.05, blink=lt - 1.3)
        S3.wear(z)
        WH.rotation_euler.z = .06 * s
        v = max(0, lt - h0)
        r = .10 * seg(lt, h0 - 1.0, h0)
        zz = max(.02, 1.50 - 4.9 * v * v)
        DR.location, DR.scale = (.45, -.09, zz), ((r, r, r * 1.35) if zz > .03 else (.0005,) * 3)
        v2 = v - .55
        for o_, a in SP:
            o_.location = (.45 + .7 * v2 * math.cos(a), -.09 + .7 * v2 * math.sin(a), max(-.1, 1.4 * v2 - 4.9 * v2 * v2)) if v2 > 0 else (0, 0, -9)
        place(b, 1.25, -.05, 0, -.55)
        C.act(t, 0, look=(-.7, lerp(.6, -.7, seg(lt, h0, h0 + .5))), wide=.8, brow=.2, nod=lerp(-.12, .18, seg(lt, h0, h0 + .5)), arms=(1.5, 1.5), blink=lt - 2.)
        cam((lerp(2.5, .9, ease(u)), lerp(-3.7, -4.6, u), lerp(.6, 1.5, u)), (lerp(.3, .35, u), .4, lerp(1.75, 1.55, u)), 22, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_tub(S, T):
    """So: a small tap, and a thirsty guest! A bathtub with lion feet stands in the desert; over it a tiny tap drips; in it sits the Sun, shower cap instead of the hat, and pulls at her straw; the tub steams, he reads the level."""
    H_.air("day", tgt=(0, 0, 1.0), sunx=14, y=60, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 39, 130)
    TU = K.empty("tu", (.45, .55, 0))
    V.lathe("tu", [(0, .22), (.70, .24), (.92, .50), (1.0, .92), (1.07, .95), (1.07, .90), (1.0, .88), (.95, .46), (.72, .18), (0, .16)], K.pbr("tub", (.94, .90, .78), .18, coat=1.), TU, n=90, sx=1.18, sy=.72)
    for x in (-.8, .8):
        for y in (-.40, .40):
            K.tube("tu", [(x, y, .30), (x * 1.12, y * 1.12, .16), (x * 1.05, y * 1.05, .02)], .06, H_.GOLD(), TU, [1.2, .8, 1.3])
    WT = K.prim("cylinder", "wt", WTR(), TU, radius=1, depth=.02, vertices=80)
    SU = H_.Sun((.55, .55, 1.15), .58, hat=False)
    CAP = K.prim("uv_sphere", "cp", K.pbr("shc", H_.TURQ, .3, coat=.8, bump=.6, bscale=12), SU.H, loc=(-.10, .0, -.02), scale=(.80, .78, .50), segments=60, ring_count=30)
    K.prim("torus", "cp", K.pbr("cre", H_.CREAM, .6), SU.H, loc=(-.10, 0, -.12), major_radius=.76, minor_radius=.06, major_segments=70)
    ST = H_.straw([(.55, -.04, 1.0), (.78, -.26, 1.10), (1.08, -.12, 1.12), (1.14, .15, .60)], .030)
    TP = K.empty("tp", (-.78, .75, 1.35))
    K.tube("tp", [(0, 0, -1.3), (0, 0, -.2), (0, 0, .10), (.12, -.05, .22), (.26, -.10, .14), (.27, -.10, .02)], .035, H_.GOLD(), TP)
    K.prim("torus", "tp", K.pbr("prt", H_.RED, .55), TP, loc=(.10, -.04, .33), major_radius=.075, minor_radius=.018, major_segments=30)
    DR = K.prim("uv_sphere", "dr", WTR(), None, segments=20, ring_count=14, radius=1)
    b = H_.burghi()
    RL = K.empty("rl", (0, 0, 0))
    K.prim("cube", "rl", K.pbr("rlr", (.95, .60, .06), .5), RL, loc=(0, 0, -.35), scale=(.035, .008, .55), size=2)
    for i in range(14):
        K.prim("cube", "rl", K.pbr("blk", (.02, .02, .02), .8), RL, loc=(-.018, -.010, -.85 + .075 * i), scale=(.016 if i % 2 else .028, .002, .004), size=2)
    SM = [(K.prim("uv_sphere", "sm", K.pbr("stm", (1, .98, .92), 1., alpha=.14), None, segments=18, ring_count=12), i / 14, random.Random(i).uniform(-.9, .9)) for i in range(14)]
    K.light("POINT", (.5, -.9, 1.9), 40, (1, .62, .26), .5)
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        k = seg(lt, 0, d)
        lv = lerp(.80, .42, k)
        r = lerp(.98, .90, k)
        WT.location, WT.scale = (0, 0, lv), (r * 1.16, r * .70, 1)
        SU.R.location.z = 1.17 + .02 * math.sin(lt * 4)
        SU.set(t, look=(-.3, -.7), wide=.2, mouth=.12, blink=lt - .9, tilt=.06 * math.sin(lt * 2.5), spin=.4)
        f = (lt / .8) % 1
        DR.location, DR.scale = (-.51, .65, 1.34 - .75 * f * f), (.035, .035, .05)
        for o, a, x in SM:
            q = (lt * .5 + a) % 1
            o.location, o.scale = (.45 + x + .08 * math.sin(q * 8 + a * 9), .5, lv + .1 + 1.5 * q), ((.05 + .14 * q) * math.sin(PI * q) + .0005,) * 3
        w = math.sin(lt * 7)
        place(b, -1.25, .0, .02 * abs(w), .55)
        C.act(t, T.amp(t, "B"), look=(.7, -.1 + .3 * w), wide=.5, brow=-.4, yaw=.12, nod=.05, arms=(1.3 + .2 * w, 1.75), blink=lt - 1.6)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        RL.location, RL.rotation_euler = (p.x + .02, p.y - .04, p.z + .1), (0, -.10 + .04 * w, .2)
        cam((lerp(1.9, -.4, ease(u)), lerp(-3.5, -3.9, u), lerp(1.6, 1.2, u)), (lerp(.05, -.15, u), .3, lerp(1.08, 1.12, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_thousand(S, T):
    """If the door were closed today: a harbour of our time with a lighthouse and a white ferry; the number of years runs, the water sinks step by step, ring by ring; the ferry leans on dry ground at a thousand."""
    H_.air("day", tgt=(0, 0, 0), sunx=-14, y=70, z=-10)
    def h(x, y):
        e = 1.7 + .5 * K.fbm(y * .5, 1, 0, 4)
        a = (-x - e)
        q = seg(x + e, 0, 5.0)
        z = lerp(.55, -4.0, q ** .8) + .30 * K.fbm(x * .6, y * .6, 2, 5) * seg(q, .05, .5)
        s = .42
        f = z / s - math.floor(z / s)
        return z + s * (seg(f, .55, .95) - f) * .85 * seg(q, .02, .1) * (1 - seg(q, .92, 1))
    G = K.terrain("gd", TB.painted("gdm2", .95, .7, 4.), (46, 30), 300, h)
    G.location = (8, 6, 0)
    for v in G.data.vertices:
        v.co.z = h(v.co.x + 8, v.co.y + 2)
    TB.paint(G, lambda c, n: H_.SALT if c.z < -3.3 else TB.mix((.95, .88, .70), (.86, .60, .28), seg(math.sin(c.z * 15), -.2, .6)) if c.z < .12 else TB.mix((.82, .60, .30), (.22, .38, .08), seg(c.z, .30, .45)))
    H_.salt((150, 90), -4.1, 1.2, y0=8)
    o, mv = seabox(-3.2, 26, -8, 40, .0, 150)
    LH = K.empty("lh", (-2.75, 3.2, .45))
    for i in range(6):
        V.lathe("lh", [(.34 - .025 * i, .36 * i), (.34 - .025 * (i + 1), .36 * (i + 1))], K.pbr("lh%d" % (i % 2), ((.80, .13, .02), H_.CREAM)[i % 2], .5, coat=.4), LH, n=50)
    K.prim("cylinder", "lh", K.pbr("lhg", (1, .85, .5), .2, emit=(1, .72, .30), es=3.), LH, loc=(0, 0, 2.32), radius=.16, depth=.28, vertices=40)
    K.prim("cone", "lh", K.pbr("prt", H_.RED, .55), LH, loc=(0, 0, 2.60), radius1=.25, radius2=.02, depth=.28, vertices=40)
    K.prim("cylinder", "lh", H_.GOLD(), LH, loc=(0, 0, 2.17), radius=.28, depth=.04, vertices=40)
    q = random.Random(4)
    for i in range(8):                                                                     # a white village
        x, y = -3.4 - .55 * (i % 3), .2 + .75 * (i // 2) - 1.2 * (i % 2)
        s = q.uniform(.22, .34)
        E = K.empty("vh", (x, y, .5))
        K.prim("cube", "vh", K.pbr("vhw", (.95, .90, .78), .8), E, loc=(0, 0, s), scale=(s, s, s), size=2, bevel=.01)
        K.prim("cube", "vh", K.pbr("vhd%d" % (i % 2), (H_.TURQ, (.80, .30, .04))[i % 2], .6), E, loc=(s * .2, -s - .004, s * .55), scale=(s * .22, .01, s * .5), size=2)
        K.prim("uv_sphere", "vh", K.pbr("vht%d" % (i % 2), ((.80, .30, .04), H_.TURQ)[i % 2], .5), E, loc=(0, 0, 2 * s), scale=(s * .8, s * .8, s * .5), segments=30, ring_count=16)
    FY = K.empty("fy", (.9, 3.0, 0))
    wh = K.pbr("dsw", (.90, .86, .74), .5, coat=.3)
    K.prim("cube", "fy", K.pbr("fyh", (.02, .26, .28), .4, coat=.6), FY, loc=(0, 0, .02), scale=(.95, .30, .20), size=2, bevel=.12)
    for z_, a in ((.32, .74), (.52, .56), (.70, .32)):
        K.prim("cube", "fy", wh, FY, loc=(-.05, 0, z_), scale=(a, .24, .10), size=2, bevel=.02)
        for k in range(int(a * 12)):
            K.prim("cube", "fy", K.pbr("fyw", (.05, .20, .20), .1, coat=1.), FY, loc=(-.05 - a + .10 + .155 * k, -.243, z_ + .01), scale=(.045, .004, .035), size=2)
    K.prim("cylinder", "fy", K.pbr("sho", (.85, .24, .03), .5, coat=.3), FY, loc=(-.15, 0, .95), radius=.10, depth=.34, vertices=30)
    DG = []
    dm = K.pbr("dgm", (.75, .10, .02), .4, coat=.6)
    CR = K.empty("cn", (2.2, .3, 1.55))
    CR.scale = (1.35,) * 3
    WL = []
    for k in range(4):                                                                     # a counter of four wheels
        A = K.empty("cw", (-.66 + .44 * k, 0, 0), CR)
        K.prim("cube", "cn", K.pbr("cre", H_.CREAM, .6), A, loc=(0, .03, 0), scale=(.20, .04, .29), size=2, bevel=.03)
        L = []
        for c in "٠١٢٣٤٥٦٧٨٩":
            E = K.empty("cd", (0, -.02, -.22), A)
            V.digits(c, dm, 1.15, .02, .006, E, (0, 0, 0))
            L.append(E)
        WL.append(L)
    K.prim("cube", "cn", WOOD(), CR, loc=(0, .08, 0), scale=(.95, .04, .37), size=2, bevel=.04)
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        k = seg(lt, d * .30, d * .92)
        kk = k * k * (3 - 2 * k)
        mv(t, -4.7 * kk, 1.1 * (1 - .6 * kk))
        gz = h(.9, 3.0 - 4) + .25
        fz = max(-4.7 * kk + .05, gz)
        gr = ease(seg(gz + 4.7 * kk, 0, .7))
        FY.location.z = fz + .03 * math.sin(lt * 2) * (1 - gr)
        FY.rotation_euler = (.30 * gr, .04 * math.sin(lt * 1.7) * (1 - gr) + .14 * gr, -.25)
        yr = int(round(1000 * k / 10) * 10) if k < 1 else 1000
        st = "%04d" % yr
        for L, c in zip(WL, st):
            for i, E in enumerate(L):
                E.scale = (1, 1, 1) if i == int(c) else (.0005,) * 3
        cam((lerp(-1.6, 1.2, ease(u)), lerp(-6.4, -7.4, u), lerp(1.6, 2.4, u)), (lerp(-.4, .35, u), 2.5, lerp(.6, -.15, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_long(S, T):
    """A thousand years? That is long. He waits in a rocking chair: the beard grows down to the floor, cobwebs hang from his cap, a cactus shoots up beside him and gets a flower; the crab knits."""
    H_.air("copper", tgt=(0, 0, 1.), sunx=-10, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 41, 130)
    RK = K.empty("rk", (0, 0, 0))
    wd = WOOD()
    for x in (-.42, .42):
        K.tube("rk", [(x, -.75, .16), (x, -.3, .03), (x, .15, .0), (x, .6, .05), (x, .95, .20)], .035, wd, RK)
        for y in (-.35, .40):
            K.tube("rk", [(x, y, .03), (x, y, .3), (x, y, .52)], .03, wd, RK)
        K.tube("rk", [(x, .40, .5), (x, .52, 1.0), (x, .62, 1.55)], .035, wd, RK)
        K.tube("rk", [(x, -.38, .5), (x, -.38, .82), (x, .1, .86), (x, .50, .88)], .03, wd, RK)
    K.prim("cube", "rk", K.pbr("prt", H_.RED, .55), RK, loc=(0, .02, .53), scale=(.42, .42, .05), size=2, bevel=.03)
    for i in range(5):
        K.tube("rk", [(-.32 + .16 * i, .42, .6), (-.32 + .16 * i, .53, 1.05), (-.32 + .16 * i, .62, 1.5)], .02, wd, RK)
    K.prim("cube", "rk", wd, RK, loc=(0, .63, 1.56), scale=(.46, .03, .09), size=2, bevel=.02)
    b = H_.burghi()
    HD = bpy.data.objects["b_head"]
    BD = K.empty("bd", (0, -.30, -.02), HD)
    q = random.Random(4)
    HR = [K.tube("bd", [(x, .02 - .03 * abs(x) * 3, 0), (x * 1.25, -.05 - .02 * q.random(), -.35), (x * .95 + q.uniform(-.02, .02), -.03, -.75), (x * .35, -.02 + q.uniform(-.02, .02), -1.12 - .1 * q.random())], .026, K.pbr("brd", (.92, .90, .82), .9, bump=.6, bscale=30), BD, [1.2, 1.2, .9, .15]) for x in np.linspace(-.24, .24, 19)]
    CW = []
    for q_ in (-1, 1):
        E = K.empty("cw", (q_ * .20, -.05, .56), HD)
        for k in range(5):
            K.tube("cw", [(0, 0, 0), (q_ * .16, 0, .02 - .06 * k), (q_ * .30, 0, .06 - .14 * k)], .004, K.pbr("cre", H_.CREAM, .6), E)
        for r in (.33, .66, 1.):
            K.tube("cw", [(q_ * .30 * r, 0, (.06 - .14 * k) * r) for k in range(5)], .003, K.pbr("cre", H_.CREAM, .6), E)
        CW.append(E)
    CA = K.empty("ca", (1.05, .35, 0))
    cg = K.pbr("cac", (.10, .36, .10), .7, bump=.9, bscale=14)
    K.prim("uv_sphere", "ca", cg, CA, loc=(0, 0, .55), scale=(.19, .19, .60), segments=40, ring_count=30)
    for q_, z_ in ((-1, .55), (1, .72)):
        K.tube("ca", [(0, 0, z_), (q_ * .26, 0, z_ + .02), (q_ * .32, 0, z_ + .14), (q_ * .33, 0, z_ + .40)], .085, cg, CA)
    FL = K.empty("fl", (0, -.02, 1.14), CA)
    for k in range(9):
        a = k * 2 * PI / 9
        K.prim("ico_sphere", "fl", K.pbr("flw", (1, .52, .04), .6, sss=.2), FL, loc=(.10 * math.cos(a), .10 * math.sin(a), .04), rot=(0, -.6, a), scale=(.085, .035, .015), subdivisions=3)
    K.prim("uv_sphere", "fl", K.pbr("flc", (.55, .14, .02), .8), FL, loc=(0, 0, .05), radius=.045, segments=20, ring_count=12)
    CR, mv = H_.A.crab(None, (.90, .14, .02), 1.4)
    CR.location, CR.rotation_euler.z = (-1.05, -.25, 0), .5
    KN = K.prim("cube", "kn", K.pbr("knt", (.02, .32, .30), .95, bump=1., bscale=60), None, size=2, loc=(-1.05, -.52, .10), scale=(.10, .03, .16), bevel=.02)
    BL = K.prim("uv_sphere", "kn", K.pbr("knt", (.02, .32, .30), .95, bump=1., bscale=60), None, loc=(-1.45, -.45, .11), radius=.11, segments=30, ring_count=18)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .1, d))
        a = .10 * math.sin(lt * 3.2)
        RK.rotation_euler.x = a
        place(b, 0, .02 + .6 * a, .36 + .02 * a, 0)
        b.rotation_euler.x = a - .10
        C.act(t, T.amp(t, "B"), look=(.2, .1), wide=-.2, brow=-.2, tilt=.05 * math.sin(lt * 2), nod=.05, arms=(1.2, 1.2), blink=lt - .6)
        BD.scale = (1, 1, lerp(.03, 1.05, k))
        for i, h in enumerate(HR):
            h.rotation_euler.x = .04 * math.sin(lt * 4 + i)
        for i, E in enumerate(CW):
            E.scale = (max(.001, seg(lt, d * .35 + .15 * i, d * .8)),) * 3
        g = seg(lt, d * .15, d * .75)
        CA.scale = (.25 + .75 * g, .25 + .75 * g, .05 + .95 * g)
        FL.scale = (max(.001, 1 - math.exp(-6 * max(0, lt - d * .75)) * math.cos(12 * max(0, lt - d * .75))) if lt > d * .75 else .001,) * 3
        mv(lt * 2.5, .8)
        KN.scale.z, KN.location.z = .06 + .30 * k, .10 + .02 * math.sin(lt * 14)
        BL.rotation_euler.x = -lt * 5
        BL.scale = (1.3 - .6 * k,) * 3
        cam((lerp(-1.5, .7, ease(u)), lerp(-3.3, -3.9, u), lerp(1.4, .95, u)), (lerp(-.1, .05, u), 0, lerp(1.08, 1.0, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_sip(S, T):
    """In the life of the Earth? This is one sip! The Earth herself at the bar of the night, an old lady with glasses and a tiny cup between two fingers of cloud; she takes one sip, and puts it down."""
    K.world((.012, .014, .018), 1)
    q = random.Random(2)
    D = W.Dots(260, (1, .90, .70), 5., "stz")
    P = [(q.uniform(-22, 22), 20, q.uniform(-9, 13)) for _ in range(260)]
    D.set(P, [q.uniform(.02, .055) for _ in P])
    E = K.empty("ea", (.55, 1.2, 1.35))
    n, m = 150, 90
    v = []
    for j in range(m + 1):
        la = -PI / 2 + PI * j / m
        for i in range(n):
            lo = 2 * PI * i / n
            p = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
            f = K.fbm(p.x * 1.5 + 3, p.y * 1.5, p.z * 1.5, 5)
            v.append(p * (1 + .035 * max(0, seg(f, .06, .20))))
    o = K.mesh("ea", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], TB.painted("eam", .5, .3, 6., emit=.18), E)
    TB.paint(o, lambda c, nn: (.92, .94, .90) if abs(c.z) > .90 + .05 * K.fbm(c.x * 4, c.y * 4, 0, 3) else TB.mix((.01, .24, .30), TB.mix((.16, .38, .07), (.72, .46, .16), seg(K.fbm(c.x * 2, c.y * 2, c.z * 2 + 7, 3), -.05, .2)), seg(K.fbm(c.x * 1.5 / max(.9, c.length) + 3 / 1, c.y * 1.5, c.z * 1.5, 5), .05, .09)))
    E.scale = (1.25,) * 3
    EY = H_.Z5.eyes(E, .17, .27, -.93, .20)
    GS = K.empty("gs", (0, -1.13, .20), E)
    for q_ in (-1, 1):
        K.prim("torus", "gs", H_.GOLD(), GS, loc=(q_ * .27, 0, 0), rot=(PI / 2, 0, 0), major_radius=.215, minor_radius=.018, major_segments=60)
    K.tube("gs", [(-.06, 0, .03), (0, -.02, .06), (.06, 0, .03)], .014, H_.GOLD(), GS)
    MO = K.prim("uv_sphere", "mo", K.pbr("sumo", (.26, .03, .005), .5), E, loc=(0, -1.0, -.22), scale=(.09, .04, .03), segments=30, ring_count=18)
    BN = K.empty("bn", (0, .1, 1.02), E)                                                    # a bun of cloud
    cm = K.pbr("cdm", (.95, .95, .90), .95, emit=(.9, .95, .9), es=.12, bump=.4, bscale=8)
    for p, r in (((0, 0, .10), .26), ((-.25, 0, -.02), .17), ((.25, 0, -.02), .17), ((0, -.10, -.02), .19)):
        K.prim("ico_sphere", "bn", cm, BN, loc=p, subdivisions=4, scale=(r, r, r * .8))
    HN = K.empty("hn", (0, 0, 0))
    for p, r in (((0, 0, 0), .20), ((-.15, -.05, .02), .10), ((-.13, -.06, .13), .07), ((.18, .02, -.06), .16), ((.38, .10, -.14), .13)):
        K.prim("ico_sphere", "hn", cm, HN, loc=p, subdivisions=4, scale=(r, r * .9, r * .85))
    CU = K.empty("cu", (-.24, -.08, .08), HN)
    V.lathe("cu", [(0, 0), (.05, 0), (.10, .06), (.12, .16), (.13, .16), (.115, .05), (.055, -.01), (0, -.01)], K.pbr("cpm", H_.CREAM, .2, coat=1.), CU, n=50)
    K.prim("torus", "cu", K.pbr("cpm", H_.CREAM, .2, coat=1.), CU, loc=(.15, 0, .08), rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.012, major_segments=30)
    K.prim("cylinder", "cu", WTR(), CU, loc=(0, 0, .13), radius=.112, depth=.01, vertices=40)
    K.prim("cube", "ba", WOOD(), None, loc=(0, .10, -.35), scale=(6, .9, .35), size=2, bevel=.04)
    K.prim("cube", "ba", H_.GOLD(), None, loc=(0, -.82, -.03), scale=(6, .02, .035), size=2)
    z = H_.ziad((-1.0, -.15, 0), .45)
    z.scale = tuple(.62 * s for s in z.scale)
    K.light("AREA", (-3, -4, 4), 420, (1, .82, .55), 2, (.4, 1, 1.2)).visible_glossy = False
    K.light("AREA", (3.6, -1, 3), 260, (.30, .95, .85), 2, (.6, 1, 1.4)).visible_glossy = False
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        o.rotation_euler.z = lt * .10
        k = ease(seg(lt, d * .30, d * .50)) - ease(seg(lt, d * .74, d * .90))
        HN.location = (lerp(1.75, .98, k), lerp(-.35, -.50, k), lerp(.40, .98, k))
        CU.rotation_euler = (0, -.75 * seg(k, .7, 1.), 0)
        E.rotation_euler = (.05 - .10 * seg(k, .7, 1), .05 * math.sin(lt * 1.6), -.10)
        H_.Z5.look(EY, -.5, -.4 + .3 * k, .17, 0 if False else lt - d * .52, -.25)
        MO.scale = (.05 + .04 * (1 - k), .04, .035 + .02 * k)
        BN.rotation_euler.y = .06 * math.sin(lt * 3)
        p = ease(seg(lt, .05, .45))
        hands(z, HANG, ((.44, -.36, lerp(1.0, 1.42, p), .3, .3), (-.34, -.22, 1.03, .1, .7)), 1)
        K.face(z, brows=.6, lids=.0, jaw=T.amp(t, "Z"), yaw=.25 - .5 * seg(lt, d * .5, d * .6), pitch=-.05, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.7, .3, ease(u)), lerp(-4.0, -4.5, u), lerp(.8, 1.5, u)), (lerp(.05, .25, u), .3, lerp(1.2, 1.28, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bill(S, T):
    """Madam! The bill please! She floats away over the horizon with her handbag; he races after her, the bill waves behind him like a scarf of thirty metres."""
    H_.air("dusk", tgt=(0, 0, 1.2), sunx=0, y=70, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(60, 5, 43, 150)
    SU = H_.Sun((1.6, 6, 2.2), 1.1)
    HB = K.empty("hb", (1.05, -.35, -.55), SU.R)
    K.prim("cube", "hb", K.pbr("hbm", H_.TURQ, .35, coat=.8), HB, scale=(.30, .10, .20), size=2, bevel=.05)
    K.prim("torus", "hb", H_.GOLD(), HB, loc=(0, 0, .22), rot=(PI / 2, 0, 0), major_radius=.17, minor_radius=.022, major_segments=40)
    b = H_.burghi()
    n = 120
    PA = K.mesh("pa", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("bpp", (.96, .90, .74), .8, bump=.2, bscale=40), None)
    PA.modifiers.new("t", "SOLIDIFY").thickness = .006
    LN = K.mesh("pl", [(0, 0, 0)] * (4 * 60), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(60)], K.pbr("bpl", (.25, .12, .05), .8), None, smooth=False)
    import race as R
    DU = R.Dust(30, (1, .90, .74), 5, .2)
    d = T.we(9) - T.w(9) + .4

    def anim(t, lt, u):
        x = lerp(-1.4, 1.0, u)
        SU.R.location = (x + 1.75 + .5 * u, 2.2 + 2.5 * u, 2.0 + .15 * math.sin(lt * 3))
        SU.set(t, look=(-.9, -.5), wide=.5, mouth=.5, blink=lt - .8, yaw=-.4, tilt=.15, spin=.8)
        HB.rotation_euler.y = .3 * math.sin(lt * 5)
        place(b, x, .1, .08 * abs(math.sin(lt * 10)), 1.0)
        b.rotation_euler.y = .22
        w = math.sin(lt * 12)
        C.act(t, T.amp(t, "B"), look=(.8, .5), wide=.7, brow=-.8, yaw=-.15, arms=(1.4, 2.5 + .15 * w), nod=-.08, blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        def at(s):
            g = min(1, s * 1.4)
            return (p.x - s + .02, p.y + .10 * math.sin(s * 3 - lt * 9) * g + .12 * s, p.z + .10 - .10 * s + .16 * g * math.sin(s * 4.2 - lt * 12))
        co, cl = [], []
        for i in range(n):
            q = at(4.6 * i / (n - 1))
            co += (q[0], q[1], q[2] + .16, q[0], q[1] + .02, q[2] - .16)
        for i in range(60):
            s = .10 + .075 * i
            a, c = at(s), at(s + .03)
            w_ = .12 - .05 * (i * 7 % 5) / 4
            cl += (a[0], a[1] - .012, a[2] + w_, a[0], a[1] - .002, a[2] - .12, c[0], c[1] - .002, c[2] - .12, c[0], c[1] - .012, c[2] + w_)
        PA.data.vertices.foreach_set("co", co)
        PA.data.update()
        LN.data.vertices.foreach_set("co", cl)
        LN.data.update()
        DU.move(t, (x - .2, .1), (-1, 0), 1., .9)
        cam((x + lerp(-.9, .5, ease(u)), lerp(-3.4, -4.4, u), lerp(.6, 1.3, u)), (x + lerp(.2, .55, u), .5, lerp(1.25, 1.45, u)), 23, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_burp(S, T):
    """Close: a hand of flame before her mouth, and she burps, very politely: one round little cloud, which rains one drop."""
    H_.air("dusk", tgt=(0, 0, 1.2), sunx=0, y=70, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(60, 7, 45, 150)
    SU = H_.Sun((0, 1.4, 1.3), 1.05)
    CD = K.empty("cd", (0, 0, 0))
    cm = K.pbr("cdm", (.95, .95, .90), .95, emit=(.9, .95, .9), es=.12, bump=.4, bscale=8)
    for p, r in (((0, 0, 0), .20), ((-.18, 0, -.04), .14), ((.18, 0, -.03), .15), ((.06, .03, .11), .14)):
        K.prim("ico_sphere", "cd", cm, CD, loc=p, subdivisions=4, scale=(r, r * .9, r * .85))
    DR = K.prim("uv_sphere", "dr", WTR(), None, segments=20, ring_count=14, radius=1)
    HN = K.empty("hn", (0, 0, 0))
    fm = K.pbr("suf", (1, .26, .02), .6, emit=(1, .18, .005), es=.85)
    for k in range(4):
        K.tube("hn", [(.05 * k, 0, 0), (.05 * k + .02, -.02, .12), (.05 * k - .01, -.01, .24 - .03 * abs(k - 1.5))], .042, fm, HN, [1.2, 1, .15])
    K.prim("ico_sphere", "hn", fm, HN, loc=(.075, .01, -.02), scale=(.13, .06, .09), subdivisions=4)

    def anim(t, lt, u):
        v = max(0, lt - .55)
        bp = math.exp(-5 * v) * (v > 0)
        sw = seg(lt, .1, .5)
        SU.R.scale = (1.05 * (1 + .07 * sw * (v == 0) - .05 * bp),) * 3
        SU.set(t, look=(lerp(0, .9, seg(v, .25, .4)), .25), wide=-.2 + 1.0 * bp, mouth=.12 + .7 * bp, blink=v - .7, tilt=-.10 * bp, fire=1 + bp)
        HN.location, HN.rotation_euler = (lerp(.62, .12, ease(seg(v, .10, .32))), .22, lerp(.55, .86, ease(seg(v, .10, .32)))), (0, -.5, 0)
        s = 1 - math.exp(-6 * v)
        CD.location, CD.scale = (.02 - .55 * s, .20 - .75 * s, 1.0 + .40 * s + .05 * math.sin(lt * 5)), (max(.001, 1.0 * s),) * 3
        f = max(0, v - .75)
        DR.location, DR.scale = (CD.location.x, CD.location.y, CD.location.z - .22 - 2.6 * f * f), (.030 * (f > 0) + .0005, .030, .045)
        cam((lerp(-.7, .5, u), lerp(-2.7, -2.3, u), lerp(1.1, 1.45, u)), (lerp(-.05, .03, u), .6, lerp(1.30, 1.36, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim
