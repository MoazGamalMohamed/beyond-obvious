"""FILM 15, scene 12: the department everybody is afraid of.

Lines: 0 B what is this smell?! I want to go back! | 1 Z here they throw every ill thing | 2 B and who works here? | 3 Z workers of a great age | 4 B and why these ones exactly? | 5 Z because it is dangerous work; the waste raises the danger of death | 6 B and so the young ones stay safe | 7 Z yes; and the city stays clean |
8 B I shall not complain about my work after today! | 9 Z there is a passage downwards; I think it reaches the heart of the city | 10 B we shall find the boss there!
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
SOURCES = [(3, 6, "Brown, Bot and Hart 2006"), (5, 7, "Brown, Bot and Hart 2006")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_smell)), dict(t0=w(1) - .3, f=live(s_dump)), dict(t0=w(2) - .3, f=live(s_who)), dict(t0=w(3) - .3, f=live(s_old)), dict(t0=w(4) - .3, f=live(s_why)), dict(t0=w(5) - .3, f=live(s_candles)),
            dict(t0=w(6) - .3, f=live(s_safe)), dict(t0=w(7) - .3, f=live(s_clean)), dict(t0=w(8) - .3, f=live(s_medal)), dict(t0=w(9) - .3, f=live(s_hole)), dict(t0=w(10) - .3, f=live(s_glide))]


def waste(seed=1, k=1., rain=7, fog=22):
    """The hall of waste: dunes of grey clumps, green fog, one shaft of honey light from the chute, clumps falling in it. Returns (floor, tick(t))."""
    A.hall((9, 11, 5.4), (0, 2.2, 0), seed=seed + 80, k=1.25 * k, roots=6, key=(.85, .95, .34), fill=(.28, .95, .40), kind=1)
    dn = R.mat("dun", (.25, .24, .15), .95, bump=1.1, bscale=9, col2=(.13, .16, .08), cscale=2.5)
    fh = lambda x, y: .95 * seg(y, .6, 4.5) * (.45 + 1.1 * abs(K.fbm(x * .42, y * .5, seed, 4)) * 1.6) + .10 * K.fbm(x * 1.4, y * 1.4, seed, 4) + .10
    n, m = 170, 120
    v = [(lerp(-9, 9, i / (n - 1)), lerp(-5, 11, j / (m - 1))) for j in range(m) for i in range(n)]
    K.mesh("dun", [(x, y, fh(x, y)) for x, y in v], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], dn)
    q = random.Random(seed)
    cm = [R.mat("cl%d" % i, c, .95, bump=.9, bscale=14) for i, c in enumerate(((.33, .31, .20), (.20, .21, .11), (.42, .36, .17), (.16, .12, .06)))]
    B0 = [L.blob(None, (0, 0, -60), 1., cm[i % 4], seed * 9 + i, .8, .30, 3) for i in range(8)]
    for _ in range(330):
        o = B0[q.randrange(8)].copy()
        bpy.context.scene.collection.objects.link(o)
        x, y = q.uniform(-8, 8), q.uniform(-.2, 9.5) ** 1.0
        r = q.uniform(.06, .30) * (.55 if y < 1 else 1)
        o.location, o.scale, o.rotation_euler = (x, y, fh(x, y) + r * .2), (r,) * 3, (q.uniform(0, 6), q.uniform(0, 6), 0)
    CX, CY = 1.9, 4.2
    sp = K.light("SPOT", (CX, CY, 6.5), 5200 * k, (1, .70, .28), .3, (CX, CY, 0))
    sp.data.spot_size, sp.data.spot_blend = .62, .6
    sp.visible_glossy = False
    MS = L.Mist(fog, (.36, .62, .20), .20, .045, seed)
    P = [(q.uniform(-7, 7), q.uniform(-.6, 6.5), q.uniform(.1, .7), q.uniform(.5, 1.2), q.uniform(0, 6)) for _ in range(fog)]
    FL = []
    for i in range(rain):
        o = B0[i % 8].copy()
        bpy.context.scene.collection.objects.link(o)
        FL.append((o, q.random(), CX + q.uniform(-.5, .5), CY + q.uniform(-.5, .5), q.uniform(.12, .26)))
    SP = A.spores(110, ((-6, 6), (-2, 7), (.1, 4.2)), seed, (.70, 1, .30), 1.0)

    def tick(t):
        MS.set([(x + .5 * math.sin(t * .2 + p), y, fh(x, y) + z + .08 * math.sin(t * .5 + p)) for x, y, z, r, p in P], [r for *_, r, p in P], .5)
        for o, f0, x, y, r in FL:
            f = (t * .42 + f0) % 1
            o.location = (x, y, lerp(6.2, fh(x, y), f * f))
            o.scale = (r * (1 if f < .97 else 1e-3),) * 3
            o.rotation_euler = (f * 5, f * 4, f0 * 6)
        SP(t)
    return fh, tick


def s_smell(S, T):
    """What is this smell? He has a clothes peg on his beak, turns on the spot and wants out; the wheel spins, but Ziad holds him by the big cardboard belly."""
    fh, tick = waste(1)
    b, z = A.burghi(), A.ziad((-.95, .15, fh(-.9, .1)), .9)
    H = bpy.data.objects["b_head"]
    wd = R.mat("peg", (.80, .50, .14), .6, coat=.3)
    for s in (-1, 1):
        K.prim("cube", "peg", wd, H, loc=(s * .045, -.44, .02), rot=(.25, 0, s * .16), scale=(.022, .13, .030), size=2, bevel=.008)
    K.tube("peg", [(-.05, -.40, .05), (0, -.40, .065), (.05, -.40, .05)], .012, A.SPOON(), H)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .30, .45))
        s = math.sin(lt * 17)
        bu(T, t, lt, b, .20 + .22 * k + .03 * s * k, -.45, .1 + .95 * k, z=fh(.2, -.4) + .02, look=(.3, .2), wide=.9, brow=-.9, tilt=.06 * s, nod=.10 * k, arms=(1.8 + .6 * s, 1.8 - .6 * s), blink=lt - .8)
        b.rotation_euler.y = .16 * k
        A.jiggle(t, 2., k)
        zi(T, t, z, (.16, -.52, 1.02, -1.5, .5), (-.12, -.54, 1.00, -1.5, .5), 1., brows=.2, lean=-.10 * k, yaw=.1, blink=lt - 1.4)
        cam((lerp(1.3, -.5, ease(u)), lerp(-3.7, -3.1, u), lerp(1.5, 1.4, u)), (.05, 0, 1.12), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_dump(S, T):
    """Here they throw every ill thing. Over the dunes: in the one shaft of light the clumps fall from the chute far above, thud, thud, and roll down to our feet."""
    fh, tick = waste(2, 1.2, 16)
    z = A.ziad((-1.25, .1, fh(-1.2, .1)), .75)
    q = random.Random(4)
    RL = [(L.blob(None, (0, 0, 0), .20 + .05 * (i % 3), bpy.data.materials["cl%d" % (i % 4)], 50 + i, .7, .25, 3), q.random(), q.uniform(-.6, 1.6)) for i in range(5)]

    def anim(t, lt, u):
        tick(t)
        for o, f0, x1 in RL:
            f = (lt * .28 + f0) % 1
            x, y = lerp(1.9, x1, f), lerp(3.6, -1.6, f)
            o.location = (x, y, fh(x, y) + .16 + .20 * abs(math.sin(f * 14)) * (1 - f))
            o.rotation_euler = (f * 16, 0, f0 * 6)
        zi(T, t, z, (.50, -.30, 1.42, -1.6, .2), (-.28, -.30, 1.06, -1.2, .3), ease(seg(u, .08, .25)), brows=-.2, yaw=.2 + .2 * math.sin(lt), pitch=-.05, blink=lt - 1.6)
        cam((lerp(-1.9, .6, ease(u)), lerp(-4.0, -3.5, u), lerp(1.0, 2.0, ease(u))), (lerp(-.2, .55, u), 1, lerp(1.5, 1.25, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_who(S, T):
    """And who works here? In the fog two dark shapes; he lifts the lamp a little: eyes open in them, tired and friendly."""
    fh, tick = waste(3, .9, 7, 30)
    b = A.burghi()
    LP = A.Lamps([(0, 0, 0, .10)], 0, stalk=False)
    ll = K.light("POINT", (0, 0, 0), 60, (1, .70, .30), .10)
    ll.visible_glossy = False
    AN = [A.Ant(1.15, "old"), A.Ant(1.05, "old")]

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .25, .5))
        bu(T, t, lt, b, -.72, -.55, .95, z=fh(-.7, -.5) + .02, look=(.6, .1), wide=.8, brow=-.5, arms=(1.1, 1.3 + .9 * k), blink=lt - .9)
        A.jiggle(t, .6)
        p = Vector((-.12, -.72, fh(-.1, -.7) + lerp(.78, 1.12, k) + .02 * math.sin(lt * 4)))
        ll.location, ll.data.energy = p + Vector((.1, -.1, 0)), 30 + 90 * k
        for g in LP.G if hasattr(LP, "G") else []:
            g.location = p
        for i, a in enumerate(AN):
            x, y = (.95, 2.05)[i], lerp(2.1, 1.0, ease(u)) + .5 * i
            a.put(x, y, fh(x, y), -PI / 2 - .5)
            a.set(t, .7, lid=.35, brow=.2, blink=(lt + i) % 2.8, wide=0)
        cam((lerp(-1.6, .1, ease(u)), lerp(-3.6, -3.1, u), lerp(1.2, 1.5, u)), (.32, 0, 1.08), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_old(S, T):
    """Workers of a great age. Two old ones push a big grey ball up a dune, slowly, one step, a rest, one step: a feeler is bent, a knee creaks; at the top it stands against the light."""
    fh, tick = waste(4, 1.1)
    AN = [A.Ant(1.05, "old"), A.Ant(1.0, "old")]
    B = L.blob(None, (0, 0, 0), .62, bpy.data.materials["cl0"], 9, .35, .14, 4)

    def anim(t, lt, u):
        tick(t)
        g = lt * .9
        st = (math.floor(g) + ease(seg(g % 1, 0, .6))) / max(1e-6, .9 * lt / max(u, 1e-3))      # step, rest, step
        x, y = lerp(-.9, 1.25, st), lerp(.2, 1.5, st)
        B.location = (x + .72, y + .30, fh(x + .7, y + .3) + .55)
        B.rotation_euler = (-1.0 * st * 3.2, 1.7 * st * 2.2, 0)
        for i, a in enumerate(AN):
            px, py = x - .45 - .1 * i, y - .55 + .85 * i
            a.put(px, py, fh(px, py), .55 - .5 * i)
            mv = 1 if g % 1 < .6 else 0
            a.set(t * .6, 1.0 * mv + .02, pitch=.10 - .06 * mv, lid=.45, brow=.15, blink=(lt * .8 + i * .7) % 2.4)
        cam((lerp(1.4, -1.3, ease(u)), lerp(-3.6, -3.3, u), lerp(1.0, 1.4, u)), (lerp(-.3, .8, u), 0, lerp(.95, 1.15, u)), 28, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_why(S, T):
    """And why these ones exactly? Burghi nose to nose with an old one; she looks at him a long time, chews, and wipes a crumb from his cheek with her crooked feeler."""
    fh, tick = waste(5, 1.3)
    b = A.burghi()
    a = A.Ant(1.6, "old")
    K.light("AREA", (.3, -3.2, 2.4), 110, (1, .80, .46), 1., (.3, 0, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .45, .65))
        bu(T, t, lt, b, -.62, -.35, .85, z=fh(-.6, -.3) + .02, look=(.6, .15), wide=.4, brow=.5 - .3 * k, tilt=.06 + .08 * k, nod=.04, arms=(1.2, 1.5), blink=lt - 1.)
        A.jiggle(t, .5)
        a.put(1.18, .15, fh(1.1, .1) + .05, PI + .38)
        a.set(t * .7, 0, lid=.40, brow=.25, jaw=.10 + .10 * math.sin(lt * 5), feel=1 + .5 * k, pitch=.10 + .05 * k * math.sin(lt * 6), blink=lt - 1.4)
        cam((lerp(-.9, .7, ease(u)), lerp(-3.1, -2.7, u), lerp(1.2, 1.35, u)), (.15, 0, 1.14), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_candles(S, T):
    """Because it is dangerous work. A shelf of candles in the dark, one for every worker: those by the clean wall burn high and calm; the nearer to the grey waste, the faster they burn down; the last one is already only smoke. Ziad's hand shelters one."""
    fh, tick = waste(6, .35, 0, 16)
    wd = R.mat("wod", (.30, .13, .025), .6, coat=.4, bump=.4, bscale=12)
    K.prim("cube", "shl", wd, None, loc=(.1, .35, .78), scale=(2.6, .24, .05), size=2, bevel=.02)
    for x in (-2.2, 2.4):
        K.prim("cube", "shl", wd, None, loc=(x, .35, .40), scale=(.08, .16, .40), size=2, bevel=.02)
    wx = R.mat("wax", (.92, .76, .40), .4, sss=.6, coat=.3, emit=(1, .62, .2), es=.10)
    fm = K.pbr("flm", (1, .62, .08), .5, emit=(1, .42, .03), es=2.4)
    N = 7
    CN = []
    q = random.Random(3)
    for i in range(N):
        x = -2.05 + .72 * i
        c = K.prim("cylinder", "wax", wx, None, loc=(x, .35, .83), radius=.105, depth=1, vertices=40, bevel=.02)
        w = K.prim("cylinder", "wck", Q.BLACK(), None, loc=(x, .35, .83), radius=.010, depth=.09, vertices=10)
        f = V.lathe("flm", [(0, -.05), (.026, -.045), (.042, -.02), (.036, .02), (.018, .065), (0, .11)], fm, None, n=24)
        l = K.light("POINT", (x, .10, 1.9), 0, (1, .62, .22), .06)
        l.visible_glossy = False
        pd = K.prim("cylinder", "wax", wx, None, loc=(x, .35, .835), radius=.17, depth=.02, vertices=40)
        CN.append((x, c, w, f, l, pd))
    z = A.ziad((-1.30, -.50, fh(-1.3, -.5)), .55)
    n = 60
    D = W.Dots(n, (.75, .75, .62), .5, "smk")
    g_ = np.random.default_rng(2)
    j0 = np.column_stack([g_.uniform(0, 1, n), g_.uniform(-1, 1, n)])

    def anim(t, lt, u):
        tick(t)
        for i, (x, c, w, f, l, pd) in enumerate(CN):
            r = (i / (N - 1)) ** 1.6
            h = max(.05, 1.0 - .07 * i - (.06 + 1.05 * r) * seg(u, .1, .85))
            on = 1 if h > .07 else 0
            c.location.z, c.scale = .83 + h / 2, (1, 1, h)
            w.location.z = .83 + h + .04
            fl = 1 + .13 * math.sin(lt * 13 + i * 2) + .30 * r * math.sin(lt * 23 + i)
            f.location, f.scale = (x + .01 * math.sin(lt * 9 + i), .35, .83 + h + .11), (1.25 * on + 1e-3, 1.25 * on + 1e-3, 1.5 * fl * on + 1e-3)
            l.location.z, l.data.energy = .83 + h + .16, 16 * fl * on
            pd.scale = (1 + .5 * r * u, 1 + .5 * r * u, 1)
        e = [i for i in range(N) if CN[i][1].scale.z <= .07]
        X = CN[e[0]][0] if e else 9
        ff = (j0[:, 0] + lt * .4) % 1
        D.set(np.column_stack([X + .10 * j0[:, 1] * ff + .06 * np.sin(6 * ff + lt), np.full(n, .3), .95 + 1.1 * ff]), .014 * np.sin(PI * ff) * (1 if e else 0) + 1e-5)
        zi(T, t, z, (.42, -.42, 1.36, -1.6, .5), (-.24, -.30, 1.02, -1.1, .3), ease(seg(u, .1, .3)), brows=-.5, yaw=.25, blink=lt - 1.8)
        cam((lerp(-1.8, 1.3, ease(u)), lerp(-3.6, -3.2, u), lerp(1.5, 1.6, u)), (lerp(-.6, .8, ease(u)), 0, 1.28), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_safe(S, T):
    """And so the young ones stay safe. The city cut open: above, in warm rooms, tiny ones ride on pearls; far below, at the end of one long passage, the green room with two old ones."""
    RM = [(-2.3, 4.6, .92), (.1, 4.9, .80), (2.4, 4.5, .95), (-1.1, 3.25, .72), (1.3, 3.15, .74), (.1, 2.1, .50), (.6, .15, 1.05)]
    WY = [(0, 1), (1, 2), (0, 3), (2, 4), (3, 5), (4, 5), (3, 4), (5, 6)]
    K.world((.030, .020, .008), 1)
    CU = A.Cut(RM, WY, (-5.2, 5.2), (-1.4, 6.2), 260, 5, 7, True, 0., True, 1.05, 26)
    CU.L[[i for i, _, _ in CU.L].index(6)][1].data.color = (.40, 1, .22)
    K.light("AREA", (-3, -7, 7), 420, (1, .84, .56), 2.5, (0, 0, 3)).visible_glossy = False
    m0 = A.Ant(.30, "minim")
    MN = [m0] + [A.clone(m0) for _ in range(6)]
    O_ = [A.Ant(.36, "old") for _ in range(2)]
    pm = bpy.data.materials["prl"]
    PL = [K.prim("uv_sphere", "prl", pm, None, radius=.10, segments=26, ring_count=16) for _ in range(3)]

    def anim(t, lt, u):
        CU.set(t)
        for i, a in enumerate(MN):
            x0, z0, r = RM[i % 5]
            s = math.sin(lt * 1.6 + i * 1.7)
            x = x0 + r * .42 * s
            z_ = z0 - r * .52 + .10
            up = 0
            if i < 3:
                PL[i].location, PL[i].rotation_euler = (x, .12, z_ + .02), (0, x * 9, 0)
                up = .13 + .02 * abs(math.sin(lt * 8 + i))
            a.put(x, .12, z_ + up - .06, 0 if math.cos(lt * 1.6 + i * 1.7) > 0 else PI)
            a.set(t + i * .2, 1.2, brow=.4, wide=.2, blink=(lt + i * .5) % 2.2)
        for i, a in enumerate(O_):
            a.put(.25 + .75 * i, .2, .15 - 1.05 * .52 + .03, .2 + PI * i)
            a.set(t * .6 + i, .5, lid=.4, pitch=.1, blink=(lt + i) % 2.8)
        e = ease(seg(u, .15, .95))
        cam((lerp(-1.6, .9, e), lerp(-6.4, -5.0, e), lerp(4.6, .9, e)), (lerp(-.4, .5, e), 0, lerp(4.2, .45, e)), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_clean(S, T):
    """Yes, and the city stays clean. A passage so clean that it shines: a tiny one sweeps with a feather bigger than she is, others wash their feelers, all in step."""
    CV = lambda s: (.7 * math.sin(s * .28), s, 0)
    fl = A.tunnel(CV, -5, 22, 1.9, 1.5, 2.6, 7)
    K.prim("plane", "pol", R.mat("pol", (.30, .14, .035), .06, coat=1., alpha=.55) if False else K.pbr("pol", (.34, .16, .04), .07, coat=1.), None, loc=(0, 8, -.72 * 1.9 + .07), scale=(2.6, 14, 1), size=2)
    m0 = A.Ant(.62, "minim")
    MN = [m0] + [A.clone(m0) for _ in range(3)]
    q = random.Random(3)
    fe = K.empty("fea", (0, 0, 0))
    K.tube("fea", [(0, 0, 0), (.05, 0, .7), (.0, 0, 1.35)], .018, R.mat("qul", (.88, .76, .50), .5), fe, [1.3, 1, .4])
    f1, f2 = R.mat("fe1", (.82, .52, .10), .8, sss=.3), R.mat("fe2", (.10, .30, .12), .8, sss=.3)
    for i in range(44):
        h = .30 + 1.0 * i / 43
        for s in (-1, 1):
            w = .30 * math.sin(PI * (i + 3) / 48) ** .7
            K.tube("fea", [(.04, 0, h), (.04 + s * w * .6, 0, h + .10), (.04 + s * w, .02 * (-1) ** i, h + .11)], .012, f1 if i % 9 < 6 else f2, fe, [1., .9, .3])
    G0 = A.Ant(.85)
    sp = K.pbr("spk", (1, .95, .75), .1, emit=(1, .92, .65), es=9.)
    SP = [(K.prim("ico_sphere", "spk", sp, None, radius=.022, subdivisions=2), q.uniform(-1.4, 1.4), q.uniform(-1.0, 6), q.uniform(-1.2, .9), q.uniform(0, 6)) for _ in range(22)]

    def anim(t, lt, u):
        s = math.sin(lt * 4.4)
        a = MN[0]
        x = .15 + .25 * math.sin(lt * .9)
        a.put(x, .15, -1.29, -PI / 2 + .45 * s)
        a.set(t, .8, pitch=.05, brow=.4, blink=lt - 1.2)
        fe.location = (x + .15 * s, -.38, -1.26)
        fe.rotation_euler = (-.30, .75 * s, .2)
        for i, b_ in enumerate(MN[1:]):
            p = fl(2.0 + 1.5 * i, (-1.05, 1.0, -.95)[i])
            b_.put(p.x, p.y, -1.29, -PI / 2 + (.7, -.7, .5)[i])
            b_.set(t, 0, pitch=.12 * math.sin(lt * 4.4 + i), feel=1.2 + .7 * math.sin(lt * 4.4 + i), brow=.3, blink=(lt + i * .6) % 2.3)
        p = fl(6.5 - 2.6 * u, .45)
        G0.put(p.x, p.y, -1.29, -PI / 2)
        G0.set(t, 1.1, blink=lt - 1.8)
        for o, x_, y_, z_, f in SP:
            k = max(0, math.sin(lt * 3 + f * 3)) ** 8
            o.location, o.scale = (x_, y_, z_), (k + 1e-3,) * 3
        cam((lerp(-.9, .8, ease(u)), lerp(-3.4, -2.7, u), lerp(-.55, .05, u)), (.08, 0, -.48), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_medal(S, T):
    """I shall not complain about my work after today! Stiff as a soldier he salutes the two old ones and hangs a medal of a golden pearl round a neck; she looks at it cross-eyed."""
    fh, tick = waste(8, 1.3)
    b = A.burghi()
    AN = [A.Ant(1.25, "old"), A.Ant(1.15, "old")]
    ME = K.empty("med", (0, 0, 0))
    K.tube("med", [(-.17, .10, .26), (-.09, -.02, .10), (0, -.04, 0), (.09, -.02, .10), (.17, .10, .26)], .016, R.mat("rib", (.10, .42, .10), .7), ME)
    go = K.pbr("gol", (.95, .62, .12), .2, 1.)
    V.lathe("med", [(0, -.02), (.10, -.02), (.115, 0), (.10, .02), (0, .02)], go, ME, n=50).rotation_euler = (PI / 2, 0, 0)
    ME.children[-1].location = (0, -.05, -.10)
    K.prim("uv_sphere", "med", bpy.data.materials["prl"] if "prl" in bpy.data.materials else go, ME, loc=(0, -.08, -.10), radius=.055, segments=30, ring_count=18)
    K.light("AREA", (.3, -3.2, 2.4), 110, (1, .80, .46), 1., (.3, 0, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .18, .42))
        sa = ease(seg(u, .55, .62))
        bu(T, t, lt, b, -.72, -.42, .80 - .35 * sa, z=fh(-.7, -.4) + .02, look=(.5, .2), wide=.4, brow=.5, nod=-.08 * sa, arms=(1.1, lerp(1.8, 2.75, sa)), blink=lt - .9)
        A.jiggle(t, .4)
        for i, a in enumerate(AN):
            x, y = (.85, 1.95)[i], (.0, .75)[i]
            a.put(x, y, fh(x, y) + .04, PI + (.75, .55)[i])
            a.set(t * .7, 0, lid=.35 - .25 * (k if i == 0 else 0), brow=.4, pitch=.12 * k * (i == 0), look=(-.2, -.9 * k * (i == 0)), blink=(lt + i * 1.1) % 2.9)
        bpy.context.view_layer.update()
        nk = AN[0].H.matrix_world @ Vector((.10, 0, -.30))
        ME.location = Vector((-.25, -.80, fh(-.2, -.8) + 1.0)).lerp(nk + Vector((-.08, -.12, .02)), k) + Vector((0, 0, .5 * math.sin(PI * k)))
        ME.rotation_euler = (0, .12 * math.sin(lt * 5) * (1 - seg(u, .5, .9)), -.6)
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.4, -3.0, u), lerp(1.3, 1.45, u)), (.12, 0, 1.10), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hole(S, T):
    """There is a passage downwards. From below, up through a round hole: golden light on two faces that look in from left and right, crumbs of earth fall past us; it breathes warm."""
    K.world((.030, .024, .010), 1)
    n, m = 120, 40
    v = []
    for j in range(m):
        f = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = (1.02 if f < .72 else lerp(1.02, 6, (f - .72) / .28)) * (1 + .10 * K.fbm(1.8 * math.cos(a), 1.8 * math.sin(a), f * 5, 5))
            z_ = lerp(-4.5, 0, min(1, f / .72)) + (.10 * K.fbm(r * math.cos(a), r * math.sin(a), 3, 4) if f > .72 else 0)
            v.append((r * math.cos(a), r * math.sin(a), z_))
    K.mesh("hol", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], A.earth(0))
    K.prim("plane", "cei", A.earth(1), None, loc=(0, 0, 5.5), rot=(PI, 0, 0), size=24)
    K.light("AREA", (0, -.2, -3.0), 330, (1, .62, .16), .8, (0, .6, 1.2)).visible_glossy = False
    K.light("AREA", (-3, 2, 4.4), 160, (.45, 1, .40), 1.5, (0, 0, .6)).visible_glossy = False
    b, z = A.burghi(), A.ziad((-.95, 1.02, .0), .55)
    q = random.Random(4)
    CR = [(L.blob(None, (0, 0, 0), q.uniform(.02, .06), A.earth(0), i, .6, .3, 2), q.random(), q.uniform(-.7, .7), q.uniform(-.7, .7)) for i in range(14)]
    SP = A.spores(60, ((-.9, .9), (-.9, .9), (-3, 1.5)), 4)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .3))
        zi(T, t, z, (.42, -.40, 1.02, -1.0, .4), (-.32, -.40, 1.00, -1.0, .4), k, brows=.7, lean=.42 * k, yaw=-.1 + .15 * math.sin(lt * 1.2), pitch=.30 * k, blink=lt - 1.7)
        bu(T, t, lt, b, .85, 1.0, -.45, z=.02, look=(-.3, -.7), wide=.7, brow=.4, nod=.34 * k, tilt=.06 * math.sin(lt * 3), arms=(1.3, 1.3), blink=lt - 1.2)
        b.rotation_euler.x = .25 * k
        A.jiggle(t, .8)
        for o, f0, x, y in CR:
            f = (lt * .45 + f0) % 1
            o.location, o.rotation_euler = (x, y, lerp(.3, -4, f * f)), (f * 9, f * 7, 0)
        SP(t)
        an = lerp(-.5, .35, ease(u))
        cam((.55 * math.sin(an), -.62, lerp(-3.1, -2.3, u)), (0, .50, .72), 31, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_glide(S, T):
    """We shall find the boss there! They sail down on a leaf like on a carpet, round and round past lamp-lit galleries where ants look out; below them it grows ever more golden."""
    wy, LP = A.shaft(3.0, -20, 2, 3.6, 13, 1.5)
    b, z = A.burghi(), A.ziad()
    LF = K.empty("crp", (0, 0, 0))
    o = A.piece(LF, 1.25, 4, 1)
    o.rotation_euler, o.location = (-PI / 2, 0, 0), (0, -.55, 0)
    a0 = A.Ant(.62)
    AN = [a0] + [A.clone(a0) for _ in range(5)]
    SP = A.spores(160, ((-2.4, 2.4), (-2.4, 2.4), (-16, 2)), 5)

    def anim(t, lt, u):
        LP.set(t, 1.)
        SP(t)
        h = lerp(-1.6, -9.5, u)
        an = 2.4 + 3.6 * u
        c = Vector((.85 * math.cos(an), .85 * math.sin(an), h + .10 * math.sin(lt * 3)))
        hd = an + PI / 2
        bk = .16 * math.sin(lt * 2.2)
        LF.location, LF.rotation_euler = c, (.08 * math.sin(lt * 2.7), bk, hd + PI / 2)
        R_ = Matrix.Rotation(hd + PI / 2, 3, "Z")
        p, q = c + R_ @ Vector((-.36, -.12, .06 + .3 * bk)), c + R_ @ Vector((.36, .10, .05 - .3 * bk))
        bu(T, t, lt, b, p.x, p.y, hd + PI / 2 + .3, z=p.z, look=(.3, -.3), wide=.7, brow=.9, tilt=-bk, arms=(2.4 + .2 * math.sin(lt * 5), 2.4 - .2 * math.sin(lt * 5)), blink=lt - 1.)
        A.jiggle(t, 2.)
        z.location, z.rotation_euler = q, (0, -bk, hd + PI / 2 - .3)
        zi(T, t, z, (.55, -.14, 1.24, -1.6, .3), (-.55, -.14, 1.24, -1.6, .3), 1., brows=.8, yaw=.2, pitch=.1, blink=lt - 1.5)
        for i, a in enumerate(AN):
            x, y, z_ = wy(.14 + .105 * i)
            a.put(x, y, z_ - .28, math.atan2(-y, -x))
            a.set(t + i, 0, pitch=.1, wide=.6, brow=.4, yaw=.3 * math.sin(lt * 2 + i), blink=(lt + i * .5) % 2.4)
        ca = an - .9
        cam((1.15 * math.cos(ca + PI), 1.15 * math.sin(ca + PI), h + lerp(3.4, 2.6, u)), (c.x * .8, c.y * .8, h + .55), 21, roll=lerp(-.12, .12, u))
        return {}
    return anim
