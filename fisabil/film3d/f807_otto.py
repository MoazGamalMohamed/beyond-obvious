"""FILM 8, scene 7: the file of Otto, the gentleman of the night, who shot the lamp of an aquarium in Germany.

Lines: 0 Z Inky is not the first troublemaker. in Germany there was... Otto | 1 B what did he do? | 2 Z every night the power goes. in the whole place! | 3 B a ghost! | 4 Z nobody knew. so the keepers slept there, to watch | 5 B wait... I hear something | (3.2 s: the shot) |
6 Z Otto! he squirted water at the lamp! | 7 B that is not an octopus, that is a sniper! | 8 Z so they gave him a chess board to play | 9 B and did he win? | 10 Z he played a little, then threw it out of the tank! | 11 B that is how I play too!
The arm of Inky: takes the king of Burghi's chess game.
"""
import math
import random

try:
    import aqua as A
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from wire import Folk
    from f806_hearts import cushion
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_shot", "s_throw")
SOURCES = [(2, 2, "NPR"), (4, 4, "NPR"), (6, 6, "NPR"), (8, 10, "NPR")]
OTTO = dict(col=(.62, .36, .045), dots=(.16, .05, .01), name="ot", cup=(1, .84, .52), eye=(.80, 1, .55), seed=5., amount=.8)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_file)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_dark)), dict(t0=w(3) - .3, f=live(s_ghost)), dict(t0=w(4) - .3, f=live(s_sleep)), dict(t0=w(5) - .3, f=live(s_hear)),
            dict(t0=T.we(5) + .15, f=live(s_shot)), dict(t0=w(6) - .3, f=live(s_caught)), dict(t0=w(7) - .3, f=live(s_sniper)), dict(t0=w(8) - .3, f=live(s_chess)), dict(t0=w(9) - .3, f=live(s_win)),
            dict(t0=w(10) - .3, f=live(s_throw)), dict(t0=w(11) - .3, f=live(s_me))]


def monocle(O):
    """A gentleman of the night: a golden eyeglass on a chain."""
    e = O.E[1][0]
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "mn", go, e, loc=(0, -.098, 0), rot=(PI / 2, 0, 0), major_radius=.092, minor_radius=.011, major_segments=50)
    K.prim("cylinder", "mn", K.pbr("mng", (.8, .95, 1), .02, coat=1., alpha=.16), e, loc=(0, -.098, 0), rot=(PI / 2, 0, 0), radius=.090, depth=.006, vertices=40)
    K.tube("mn", [(.09, -.09, 0), (.15, -.06, -.14), (.17, -.02, -.32)], .005, go, e)


def otto(s=.8, par=None):
    O = Q.Octo(s, par=par, **OTTO)
    monocle(O)
    return O


def room(k=1., y=3.2, seed=1, wall=(.10, .17, .045), col=(1, .80, .50)):
    """The old aquarium: bottle-green tiles, a brass rail, port-holes, a wooden floor."""
    K.world((.010, .016, .010), 1)
    q = random.Random(seed)
    tl = [K.pbr("tl%d%.2f" % (i, wall[0]), tuple(c * f for c in wall), .18, coat=.8) for i, f in enumerate((1., .82, 1.18))]
    K.prim("cube", "rw", K.pbr("grt", (.02, .025, .015), .9), None, loc=(0, y + .1, 2.5), scale=(8, .07, 2.6), size=2)
    for i in range(-15, 16):
        for j in range(9):
            K.prim("cube", "rt", tl[q.choice((0, 0, 1, 2))], None, loc=(i * .50 + .25 * (j % 2), y, .25 + j * .50), scale=(.238, .03, .238), size=2, bevel=.02)
    cp, wd = K.pbr("hcp", (1, .50, .16), .25, 1.), [K.pbr("fw%d" % i, c, .35, bump=.25, bscale=10, coat=.4) for i, c in enumerate(((.24, .095, .03), (.18, .07, .02), (.30, .12, .04)))]
    for i in range(-16, 17):
        K.prim("cube", "rf", wd[q.randrange(3)], None, loc=(i * .30, 0, -.03), scale=(.147, 6, .03), size=2, bevel=.004)
    K.tube("rl", [(-8, y - .10, 1.12), (8, y - .10, 1.12)], .035, cp)
    L = [K.light("AREA", (-2.8, -4.0, 3.6), 330 * k, col, 1.7, (0, 0, 1)), K.light("AREA", (3.2, -2.4, 2.6), 130 * k, (.55, 1, .80), 1.6, (0, 0, 1)), K.light("AREA", (.3, 2.4, 4.4), 300 * k, (1, .72, .36), 1.8, (0, 0, .8))]
    for l in L:
        l.visible_glossy = False
    return L


def basin(x=0., y=.4, w=1.1, d=.55, h=.85, z0=.55, fill=.86, alpha=.05):
    """An open basin of glass on an iron stand. Returns move(t), the height of the rim."""
    st, cp = K.pbr("bsi", (.035, .045, .035), .35, .7), K.pbr("hcp", (1, .50, .16), .25, 1.)
    K.prim("cube", "bs", st, None, loc=(x, y, z0 - .04), scale=(w + .06, d + .06, .04), size=2, bevel=.015)
    for i in (-1, 1):
        for j in (-1, 1):
            K.tube("bs", [(x + i * (w - .05), y + j * (d - .05), 0), (x + i * (w - .05), y + j * (d - .05), z0 - .06)], .040, st)
            K.prim("cube", "bs", cp, None, loc=(x + i * w, y + j * d, z0 + h / 2), scale=(.020, .020, h / 2), size=2, bevel=.006)
    gl = K.pbr("bsg", (.75, .97, 1), .02, coat=.3, alpha=alpha)
    for a, s in (((x, y - d, z0 + h / 2), (w, .008, h / 2)), ((x - w, y, z0 + h / 2), (.008, d, h / 2)), ((x + w, y, z0 + h / 2), (.008, d, h / 2))):
        K.prim("cube", "bs", gl, None, loc=a, scale=s, size=2).visible_shadow = False
    K.prim("cube", "bs", K.pbr("bsb", (.02, .30, .30), .7, emit=(.02, .34, .32), es=.30), None, loc=(x, y + d, z0 + h * fill / 2), scale=(w, .008, h * fill / 2), size=2)
    for j in (-1, 1):
        K.prim("cube", "bs", cp, None, loc=(x, y + j * d, z0 + h), scale=(w + .02, .022, .022), size=2, bevel=.006)
    for i in (-1, 1):
        K.prim("cube", "bs", cp, None, loc=(x + i * w, y, z0 + h), scale=(.022, d + .02, .022), size=2, bevel=.006)
    K.prim("cube", "bs", K.pbr("tsa", (.92, .74, .44), .95, bump=.8, bscale=20), None, loc=(x, y, z0 + .04), scale=(w - .02, d - .02, .04), size=2)
    n = 40
    wa = K.pbr("bwa", (.10, .60, .58), .03, coat=1., alpha=.45, emit=(.05, .5, .45), es=.15)
    WS = K.mesh("ws", [(lerp(x - w, x + w, i / n), y + (-d * .98 if j == 0 else d * .98), 0) for j in (0, 1) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], wa)

    def move(t, a=1.):
        for j in (0, 1):
            for i in range(n + 1):
                WS.data.vertices[j * (n + 1) + i].co.z = z0 + h * fill + a * (.012 * math.sin(i * .45 + t * 3) + .008 * math.sin(i * .9 - t * 4))
        WS.data.update()
    return move, z0 + h


def lampbig(par=None, s=1.):
    """The two-thousand-watt lamp: a brass drum with fins and a face of glass (looks to -z)."""
    E = K.empty("lmp", (0, 0, 0), par)
    E.scale = (s,) * 3
    st, cp = K.pbr("bsi", (.035, .045, .035), .35, .7), K.pbr("hcp", (1, .50, .16), .25, 1.)
    V.lathe("lm", [(.0, .46), (.12, .45), (.20, .36), (.22, .08), (.30, .0), (.29, -.01), (.0, .04)], st, E, n=70)
    for i in range(4):
        K.prim("torus", "lm", cp, E, loc=(0, 0, .13 + .07 * i), major_radius=.222, minor_radius=.014, major_segments=60)
    gm = K.pbr("lmg", (1, .95, .8), .2, emit=(1, .86, .55), es=9.)
    K.prim("uv_sphere", "lm", gm, E, loc=(0, 0, .01), scale=(.255, .255, .05), segments=50, ring_count=20)
    K.tube("lm", [(-.25, 0, .2), (-.34, 0, .40), (0, 0, .62), (.34, 0, .40), (.25, 0, .2)], .022, st, E)
    K.tube("lm", [(0, 0, .62), (0, 0, 2.2)], .03, st, E)
    return E, gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


def dim(L, k):
    for l in L:
        if "e0" not in l:
            l["e0"] = l.data.energy
        l.data.energy = l["e0"] * k


def jet(n=70, name="jt"):
    """A jet of water. f(a, b, k, t): from a to b, k = how far it has come (> 1: it has stopped and falls)."""
    D = W.Dots(n, (.65, .92, 1), .5, name)
    q = random.Random(2)
    s = np.arange(n) / n
    J = np.array([(q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1)) for _ in range(n)])

    def f(a, b, k, t, sag=.18, r=.030):
        if k <= 0 or k >= 2:
            D.set(np.tile((0, 0, -50.), (n, 1)), .001)
            return
        a, b = np.array(a, float), np.array(b, float)
        lo, hi = max(0, k - 1), min(1, k)
        x = lo + (hi - lo) * s
        x = np.clip(x + .01 * np.sin(t * 60 + s * 90), 0, 1)
        P = a + (b - a) * x[:, None] + J * (.006 + .035 * x[:, None] ** 2)
        P[:, 2] += sag * 4 * x * (1 - x)
        D.set(P, r * (1 - .35 * x) * (.8 + .3 * np.sin(s * 40 + t * 30)))
    return f


def splash(n=60, name="sp", col=(.65, .92, 1), r=.026, seed=5):
    """Drops that fly away from a point. f(c, k, d): k = seconds since the bang, d = main direction."""
    D = W.Dots(n, col, .5, name)
    q = random.Random(seed)
    V_ = np.array([(q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1)) for _ in range(n)])
    R = np.array([q.uniform(.4, 1.3) for _ in range(n)])

    def f(c, k, d=(0, 0, 0), v=1.6, floor=.01):
        if k <= 0:
            D.set(np.tile((0, 0, -50.), (n, 1)), .001)
            return
        P = np.array(c, float) + (V_ * .6 + np.array(d, float)) * v * k
        P[:, 2] -= 4.2 * k * k
        P[:, 2] = np.maximum(P[:, 2], floor)
        D.set(P, r * R * math.exp(-k * .9))
    return f


def s_file(S, T):
    """A police photograph: height lines, a flash, front, side. The suspect holds his own name board, and smiles with his eyes only."""
    K.world((.02, .02, .014), 1)
    K.prim("cube", "mw", K.pbr("mug", (.88, .72, .40), .8, bump=.05, bscale=8), None, loc=(0, 1.3, 2), scale=(6, .05, 3), size=2)
    K.prim("cube", "mf", K.pbr("mgf", (.10, .15, .05), .3, coat=.6), None, loc=(0, 0, -.05), scale=(6, 4, .05), size=2)
    dk = K.pbr("mgl", (.14, .07, .02), .7)
    for i in range(1, 9):
        K.prim("cube", "ml", dk, None, loc=(0, 1.24, i * .30), scale=(3.2, .006, .010 if i % 2 else .018), size=2)
        if i % 2 == 0:
            for q in (-1, 1):
                V.digits(str(i * 15), dk, .20, .01, .002, None, (q * 1.75, 1.22, i * .30 + .04))
    O = otto(1.12)
    BD = K.empty("nbd", (0, -.62, .56))
    K.prim("cube", "nb", K.pbr("nbk", (.02, .025, .02), .5), BD, scale=(.40, .015, .17), size=2, bevel=.01)
    V.digits("\uFEEE\uFE97\uFEED\uFE83", K.pbr("nbw", (.98, .94, .80), .6, emit=(1, .95, .8), es=.15), .26, .008, .002, BD, (0, -.022, -.06))
    fl = K.light("AREA", (-.4, -3.4, 2.3), 0, (1, 1, .95), .5, (0, 0, .8))
    K.light("AREA", (-2.4, -3.2, 3.0), 120, (1, .86, .64), 1.4, (0, 0, .8))
    K.light("AREA", (2.6, -1.8, 2.0), 60, (.55, 1, .75), 1.2, (0, 0, .8))
    nw = len(T.lines[0]["words"])
    a = T.w(0, nw - 1) - T.w(0) + .1

    def anim(t, lt, u):
        fb = sum(math.exp(-max(0, lt - x) * 9) * (lt >= x) for x in (.9, 2.1, a + .1))
        fl.data.energy = 900 * fb
        yaw = lerp(lerp(.0, 1.25, ease(seg(lt, 1.1, 1.5))), 0, ease(seg(lt, 2.4, 2.8)))
        O.R.rotation_euler.z = yaw
        O.pose(t, look=(.0, .1), lid=lerp(.45, .15, fb), low=.25, wide=.0, tilt=.30, blink=lt - a - .2,
               arms={7: dict(to=(-.36, -.60, .24), via=(-.52, -.45, .30), hook=.45), 0: dict(to=(.36, -.60, .24), via=(.52, -.45, .30), hook=.45, hside=-1)})
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale)
        BD.location, BD.rotation_euler = M @ Vector((0, -.66, .20)), (-.12, .03 * math.sin(lt * 3), yaw)
        cam((lerp(.6, -.3, ease(u)), lerp(-3.9, -3.1, ease(u)), lerp(1.5, 1.15, u)), (0, 0, lerp(.88, .76, u)), 28, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_what(S, T):
    """Burghi leans over the desk, under a swinging lamp, on top of a very thick file."""
    L = room(.45, seed=2)
    wd = K.pbr("dwd", (.42, .17, .05), .45, bump=.3, bscale=12, coat=.4)
    K.prim("cube", "ds", wd, None, loc=(0, -.35, .62), scale=(1.15, .42, .04), size=2, bevel=.02)
    for q in (-1, 1):
        K.prim("cube", "ds", wd, None, loc=(q * .92, -.30, .30), scale=(.20, .34, .30), size=2, bevel=.02)
    r = random.Random(3)
    for i in range(16):
        K.prim("cube", "pp", K.pbr("ppr%d" % (i % 2), ((.95, .86, .62), (.70, .42, .12))[i % 4 == 0], .8), None, loc=(-.52 + r.uniform(-.02, .02), -.38, .67 + i * .020), rot=(0, 0, r.uniform(-.14, .14)), scale=(.19, .14, .009), size=2)
    P = K.empty("sw", (.05, -.35, 3.0))
    K.tube("sw", [(0, 0, 0), (0, 0, -1.05)], .010, K.pbr("5k", (.01, .01, .02), .04, coat=1.), P)
    V.lathe("sw", [(.04, .16), (.09, .12), (.27, .0), (.26, -.005), (.08, .10)], K.pbr("lsh", (.05, .30, .16), .3, coat=.7), P, n=60).location = (0, 0, -1.2)
    K.prim("uv_sphere", "sw", K.pbr("lbb", (1, .9, .7), .3, emit=(1, .78, .42), es=7.), P, loc=(0, 0, -1.16), radius=.065, segments=24, ring_count=16)
    sp = K.light("SPOT", (0, 0, -1.10), 260, (1, .84, .58), .08, None, P, angle=100, blend=.4)
    b = A.burghi(hat=False)

    def anim(t, lt, u):
        P.rotation_euler = (.05 * math.sin(lt * 2.6), .30 * math.sin(lt * 2.9), 0)
        place(b, .15, .25, .16, 0)
        b.rotation_euler.x = .16
        C.act(t, T.amp(t, "B"), look=(0, .2), wide=.4, brow=1, nod=.05, tilt=.08 * math.sin(lt * 2.9), arms=(1.45, 1.45), blink=lt - .8)
        cam((lerp(-1.1, .6, ease(u)), lerp(-3.2, -2.5, u), lerp(.95, 1.35, u)), (0, 0, lerp(1.22, 1.24, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_dark(S, T):
    """The aquarium from outside, on a rainy square: every window is lit. And then, window by window, floor by floor, nothing."""
    K.world((.006, .016, .040), 1)
    K.Fog(9, 34, (.012, .03, .06), .7)
    K.prim("cube", "gr", K.pbr("cbl", (.025, .035, .05), .12, coat=1., bump=.5, bscale=5), None, loc=(0, 4, -.05), scale=(20, 14, .05), size=2)
    br, tr = K.pbr("hbr", (.20, .055, .025), .8, bump=.5, bscale=9), K.pbr("htr", (.62, .48, .28), .6)
    K.prim("cube", "ho", br, None, loc=(0, 6, 2.1), scale=(4.2, 1.5, 2.1), size=2)
    for z in (.0, 1.45, 2.85, 4.2):
        K.prim("cube", "ho", tr, None, loc=(0, 5.95, z + .03), scale=(4.3, 1.55, .06), size=2, bevel=.02)
    V.lathe("dm", [(1.15, 0), (1.15, .35), (1.05, .65), (.75, 1.05), (.35, 1.25), (0, 1.32)], K.pbr("dmc", (.08, .32, .24), .35, .3, coat=.4), None, n=80).location = (0, 5.9, 4.25)
    K.prim("uv_sphere", "dm", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(0, 5.9, 5.66), radius=.10, segments=24, ring_count=16)
    WN = []
    r = random.Random(2)
    for j in range(3):
        for i in range(8):
            x, z = -3.65 + i * 1.043, .78 + j * 1.40
            c = ((1, .66, .24), (1, .78, .40), (.25, .9, .75))[r.choice((0, 0, 1, 2))]
            m = K.pbr("wn%d_%d" % (i, j), tuple(.25 * a for a in c), .2, emit=c, es=1.5, coat=.6)
            K.prim("cube", "wn", m, None, loc=(x, 4.49, z), scale=(.30, .03, .42), size=2)
            K.prim("cylinder", "wn", m, None, loc=(x, 4.49, z + .42), rot=(PI / 2, 0, 0), radius=.30, depth=.06, vertices=40)
            K.prim("cube", "wn", tr, None, loc=(x, 4.45, z + .1), scale=(.012, .02, .60), size=2)
            K.prim("cube", "wn", tr, None, loc=(x, 4.44, z - .45), scale=(.36, .05, .035), size=2)
            WN.append((m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], (2 - j) * 8 + i, x, z))
    lm = K.pbr("slm", (1, .85, .6), .3, emit=(1, .72, .34), es=4.)
    ls = lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    LP = []
    for x in (-2.6, 2.7):
        V.lathe("sl", [(.12, 0), (.10, .10), (.04, .2), (.035, 2.3), (.10, 2.36)], K.pbr("bsi", (.035, .045, .035), .35, .7), None, n=30).location = (x, 2.4, 0)
        K.prim("uv_sphere", "sl", lm, None, loc=(x, 2.4, 2.52), radius=.16, segments=30, ring_count=20)
        LP.append(K.light("POINT", (x, 2.2, 2.45), 130, (1, .74, .40), .15))
    FL = K.light("AREA", (0, 1.8, 1.6), 260, (1, .74, .40), 3., (0, 6, 2))
    K.light("AREA", (-4, -4, 6), 160, (.35, .60, 1), 3., (0, 4, 1))
    z = A.ziad((-.75, -.35, 0), .22)
    K.light("AREA", (-2.2, -3.2, 2.4), 75, (1, .80, .55), 1.0, (-.7, -.3, 1.1))
    K.light("AREA", (1.8, -2.4, 1.8), 30, (.45, .75, 1), 1.0, (-.7, -.3, 1.1))
    R_ = W.Dots(150, (.6, .8, 1), .25, "rn")
    P0 = np.array([(r.uniform(-4, 4), r.uniform(-1.5, 4), r.random()) for _ in range(150)])
    nw = len(T.lines[2]["words"])
    a = T.w(2, min(2, nw - 1)) - T.w(2) + .3
    d = T.w(3) - T.w(2)

    def anim(t, lt, u):
        k = seg(lt, a, d - .35)
        on = 0
        for e, n, x, zz in WN:
            v = 1 if k * 25 < n + 1 else 0
            if v and k * 25 > n:
                v = .3 + .7 * (math.sin(lt * 70) > 0)
            e.default_value = 1.5 * v
            on += v
        f = on / 24
        FL.data.energy = 30 + 240 * f
        g = 1 if k < .98 else 0
        ls.default_value = 4 * g
        for l in LP:
            l.data.energy = 130 * g
        zz = 4.6 * ((P0[:, 2] - lt * 1.5) % 1)
        R_.set(np.stack([P0[:, 0], P0[:, 1], zz], 1), .010)
        hands(z, HANG, ((.46, -.36, 1.36, .1, .9), HANG[1]), ease(seg(lt, .2, .6)))
        K.face(z, brows=lerp(.2, .9, k), lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.1, .35, k), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.6, .7, ease(u)), lerp(-3.6, -4.4, u), lerp(.7, 1.3, u)), (lerp(.1, .25, u), 1, lerp(1.62, 1.72, u)), 24, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_ghost(S, T):
    """In the dark: two big eyes. Behind them, very slowly, a bed sheet with nobody in it."""
    L = room(.16, seed=3, col=(.45, .70, 1))
    b = A.burghi(hat=False)
    n, m = 60, 26
    V_, F = [], []
    for j in range(m + 1):
        s = j / m
        for i in range(n):
            a = 2 * PI * i / n
            q_ = max(0, (s - .4) / .6)                                                     # a round blue lamp of a ghost: dome, then a wavy skirt
            f_ = min(1, s / .4) * PI / 2
            r = .36 * math.sin(f_) + .07 * q_ * (1 + .6 * math.sin(a * 7))
            V_.append((r * math.cos(a), r * math.sin(a), .99 + .36 * math.cos(f_) - .68 * q_ - .04 * q_ * math.sin(a * 7)))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)[::-1] for j in range(m) for i in range(n)]
    G = K.mesh("gh", V_, F, K.pbr("shm", (.04, .42, .58), .5, sss=.3, emit=(.05, .55, .75), es=.35), None)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for q in (-1, 1):
        K.prim("uv_sphere", "gh", bk, G, loc=(q * .125, -.325, 1.06), scale=(.062, .05, .085), segments=24, ring_count=16)
    ar = Q.loose(None, OTTO["col"], OTTO["dots"], .075, 1.4, "go", OTTO["cup"])
    K.light("AREA", (-.6, -2.4, 1.6), 34, (1, .78, .45), .5, (0, 0, 1.1))

    def anim(t, lt, u):
        x = lerp(1.7, .72, ease(seg(lt, 0, 1.4)))
        G.location, G.rotation_euler = (x, .55, .50 + .06 * math.sin(lt * 3)), (0, .10 * math.sin(lt * 2.2), -.25)
        G.scale = (1 + .04 * math.sin(lt * 5), 1, 1 + .03 * math.sin(lt * 4))
        ar.set(*Q.reach((x + .5, 1.1, .1), (0, 0, 1), (x + .02, .62, 1.70 + .06 * math.sin(lt * 3)), via=(x + .35, .8, 1.5), hook=.15, under=(-1, 0, 0)))
        place(b, -.35 + .012 * math.sin(lt * 60), -.35, 0, .10)
        k = ease(seg(lt, .7, 1.0))
        C.act(t, T.amp(t, "B"), look=(lerp(.0, .95, k), .2), wide=1, brow=-1, yaw=.28 * k, arms=(1.9, 1.9), blink=lt - .5, shake=1)
        cam((lerp(-1.5, .1, ease(u)), lerp(-2.7, -3.1, u), lerp(1.5, 1.15, u)), (lerp(.0, .16, u), 0, lerp(1.08, 1.12, u)), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim


def sleeper(kind, loc, rz, col, seed=0):
    """A keeper in a sleeping bag, on the floor. Returns move(t)."""
    f = Folk(kind, (0, 0, 0))
    for o in f.R.children_recursive:
        if o.name.split(".")[0] in ("f3", "hm", "hml"):
            o.hide_render = True
    E = K.empty("slp", loc)
    E.rotation_euler.z = rz
    f.R.parent, f.R.location, f.R.rotation_euler = E, (0, 0, .26), (-PI / 2, 0, 0)
    bg = K.pbr("bag%.2f" % col[0], col, .75, bump=.35, bscale=9, sss=.1)
    cushion(E, (0, .38, .20), (.36, .50, .23), bg, 3.4)
    K.prim("torus", "bg", K.pbr("bgl", (.98, .85, .55), .8), E, loc=(0, .84, .22), rot=(PI / 2 - .25, 0, 0), scale=(1.15, .8, 1.2), major_radius=.24, minor_radius=.035, major_segments=50)
    for i in range(5):
        K.tube("bg", [(-.33, .05 + i * .16, .22), (0, .05 + i * .16, .445), (.33, .05 + i * .16, .22)], .010, K.pbr("bgl", (.98, .85, .55), .8), E)
    cushion(E, (0, 1.14, .06), (.30, .22, .08), K.pbr("pwm", (.98, .82, .50), .85, sss=.3), 3.)
    B = K.prim("uv_sphere", "sb", K.pbr("bbt", (.85, .98, 1), .03, coat=1., alpha=.5), E, segments=30, ring_count=20)

    def move(t, awake=0., look=(0, 0)):
        s = math.sin(t * 2.0 + seed)
        f.pose(t, look=look, wide=awake, blink=.09 if awake < .5 else 9., talk=.25 + .25 * s, a=(-.15, -.18, .60), b=(.15, -.18, .60))
        E.scale = (1, 1, 1 + .035 * s)
        g = max(.02, .5 + .5 * s)
        B.location, B.scale = (.09, 1.02, .58 + .07 * g), (.085 * g,) * 3
    return move, f


def s_sleep(S, T):
    """Night in the aquarium. The keepers lie in a row like sausages and guard it very loudly. Ziad climbs over them on tiptoe."""
    L = room(.75, seed=4, col=(.62, .80, 1))
    mv, top = basin(1.35, 1.7, .95, .5, .8)
    O = otto(.55)
    O.R.location = (1.35, 1.65, .65)
    SL = [sleeper(k, (x, -.75 + .1 * (i % 2), 0), r, c, i) for i, (k, x, r, c) in enumerate((("mason", -.55, .10, (.80, .20, .03)), ("clerk2", .30, -.06, (.05, .36, .30)), ("miner2", 1.15, .08, (.85, .55, .05))))]
    z = A.ziad((-1.35, .45, 0), .35)
    K.light("SPOT", (1.35, 1.2, 3.2), 260, (1, .90, .62), .2, (1.35, 1.7, .9), angle=40, blend=.5)

    def anim(t, lt, u):
        mv(t)
        O.pose(t, look=(-.5, -.6), lid=.25, wide=.3 * math.sin(lt * 2), tilt=.35, spread=.75, blink=lt - 1.6)
        for m, f in SL:
            m(t)
        z.location.z = .03 * abs(math.sin(lt * 4))
        hands(z, HANG, ((.34, -.40, 1.18, .1, .8), (-.12, -.36, 1.44, -1.2, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.10, jaw=.8 * T.amp(t, "Z"), yaw=lerp(-.05, .30, ease(seg(lt, .8, 1.3))), pitch=.10, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(2.0, -.5, ease(u)), lerp(-3.4, -3.9, u), lerp(2.0, 1.75, u)), (lerp(.2, .08, u), .1, lerp(.72, .82, u)), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_hear(S, T):
    """One sleeping bag has a screw on top. A lid opens. Then the other one."""
    L = room(.5, seed=5, col=(.55, .78, 1))
    b = A.burghi(hat=False, cuffs=False)
    E = K.empty("sb", (0, 0, 0))
    bg = K.pbr("bagb", (.88, .28, .03), .75, bump=.35, bscale=9, sss=.1)
    cushion(E, (0, -.55, .24), (.42, .62, .24), bg, 3.2)
    for i in range(5):
        K.tube("bg", [(-.40, -.98 + i * .20, .22), (0, -.98 + i * .20, .485), (.40, -.98 + i * .20, .22)], .010, K.pbr("bgl", (.98, .85, .55), .8), E)
    cushion(E, (0, .28, .10), (.46, .26, .11), K.pbr("pwm", (.98, .82, .50), .85, sss=.3), 3.)
    H = bpy.data.objects["b_head"]
    for o in b.children_recursive:
        if o.type == "MESH" and H not in list(anc(o)):
            o.hide_render = True
    H.parent = E
    SL = sleeper("clerk1", (1.25, -.35, 0), .12, (.05, .36, .30), 2)
    K.light("AREA", (-.8, -2.2, 2.2), 45, (1, .80, .50), .8, (0, 0, .4))

    def anim(t, lt, u):
        SL[0](t)
        k = ease(seg(lt, .75, .95))
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(max(0, lt - .9) * 3), .3), wide=.6 * k, brow=.2, blink=9)
        H.location = (0, .12, .12 + .10 * k)
        H.rotation_euler = (-.75 + .62 * k, .05, .10 * math.sin(lt * 2))
        O_ = bpy.data.objects
        for s, a in ((-1, .30), (1, .75)):
            g = seg(lt, a, a + .10)
            O_["b_eye.%d" % s].scale.z = max(.05, g) * (1 + .15 * k)
        cam((lerp(1.0, -.4, ease(u)), lerp(-2.5, -2.7, u), lerp(1.7, 1.2, u)), (lerp(.18, .10, u), -.05, lerp(.40, .46, u)), 29, roll=lerp(-.08, .05, u))
        return {}
    return anim


def anc(o):
    while o.parent:
        o = o.parent
        yield o


def s_shot(S, T):
    """He climbs to the rim. He shuts one eye. He measures the wind. A thin, long, beautiful jet of water, a bang, and Germany is dark."""
    L = room(.50, seed=6, col=(.8, .9, 1))
    mv, top = basin(-.55, .4, 1.0, .52, .78, .45)
    O = otto(.72)
    LE, es = lampbig(None, .95)
    LE.location, LE.rotation_euler = (1.35, .35, 2.02), (0, .62, 0)
    sp = K.light("SPOT", (1.30, .30, 1.98), 900, (1, .88, .62), .2, (-.4, .2, .6), angle=62, blend=.4)
    J, X = jet(90), splash(70, "gx", (1, .8, .4), .030)
    G = splash(50, "gw", (.65, .92, 1), .026, 9)
    d = T.w(6) - .3 - T.we(5) - .15

    def anim(t, lt, u):
        k = lt / d
        bang = d * .62
        mv(t, 1 + 2 * ease(seg(k, 0, .2)))
        c = ease(seg(k, .02, .24))
        O.R.location = (lerp(-.7, -.42, c), lerp(.45, .22, c), lerp(.50, 1.18, c))
        O.R.rotation_euler = (0, .10 * c, .55 * c)
        rc = math.exp(-((lt - d * .56) / .07) ** 2)
        aimk = seg(k, .28, .36)
        O.pose(t, look=(.75 * c, .55 * c), lid=.15, low=0, tilt=.25 + .25 * rc, side=-.10 * rc, breath=.06 + .22 * ease(seg(k, .36, .54)) * (1 - seg(k, .55, .60)),
               arms={7: dict(first=-.9, up=-.3, floor=False, curl=-.05, len=.75), 0: dict(first=-.9, up=-.3, floor=False, curl=-.05, len=.75), 1: dict(first=-.8, up=-.2, floor=False, curl=-.05, len=.8), 6: dict(first=-.8, up=-.2, floor=False, curl=-.05, len=.8),
                     2: dict(first=.8, up=.7, floor=False, curl=.02, wave=.2, len=.9)})
        for (e, p, up, lo, q) in O.E:                                                     # one eye shut: he aims
            if q < 0:
                up.rotation_euler.x = lerp(up.rotation_euler.x, .22, aimk * (1 - seg(k, .70, .74)))
                lo.rotation_euler.x = lerp(lo.rotation_euler.x, -.12, aimk * (1 - seg(k, .70, .74)))
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale)
        a, b_ = M @ Vector((.27, -.26, .34)), Vector((1.22, .30, 1.98))
        J(a, b_, 1.0 * seg(lt, d * .555, bang) + 1.0 * seg(lt, bang + .15, bang + .35), t)
        on = lt < bang or (lt < bang + .28 and math.sin(lt * 120) > .3)
        es.default_value = 9 if on else 0.
        sp.data.energy = 900 if on else 0
        dim(L, 1 if lt < bang + .28 else .22)
        X(b_, lt - bang, (-.7, -.5, .3), 1.8)
        G(b_, lt - bang, (-.3, -.5, .1), 1.2)
        LE.rotation_euler.y = .62 + .20 * math.sin((lt - bang) * 9) * math.exp(-(lt - bang) * 1.6) * (lt > bang)
        q = .02 * math.exp(-max(0, lt - bang) * 6) * (lt > bang) * math.sin(lt * 90)
        cam((lerp(-1.5, .4, ease(u)) + q, lerp(-2.7, -3.5, ease(u)), lerp(1.0, 1.2, u) + q), (lerp(-.35, .32, ease(seg(k, .1, .6))), .1, lerp(1.10, 1.36, ease(seg(k, .1, .6)))), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_caught(S, T):
    """A torch finds a wet floor, a dripping lamp, a basin, and in it an octopus who whistles and points at the goldfish."""
    L = room(.30, seed=7, col=(.5, .75, 1))
    mv, top = basin(.55, .5, 1.0, .5, .82, .52)
    O = otto(.72)
    O.R.location = (.45, .35, .60)
    F, fm = A.fish(None, (1, .42, .03), (.98, .85, .5), 1.0, 1)
    z = A.ziad((-1.05, -.40, 0), .60)
    to = K.empty("tch", (0, 0, 0))
    V.lathe("tc", [(0, -.18), (.035, -.18), (.035, .02), (.06, .08), (.058, .085), (0, .06)], K.pbr("tcm", (.90, .30, .03), .3, coat=.6), to, n=36)
    K.prim("uv_sphere", "tc", K.pbr("tcg", (1, .95, .8), .2, emit=(1, .9, .6), es=8.), to, loc=(0, 0, .078), scale=(.05, .05, .015), segments=24, ring_count=12)
    sp = K.light("SPOT", (0, 0, 0), 650, (1, .92, .72), .04, None, None, angle=34, blend=.25)
    DR = W.Dots(5, (.65, .92, 1), .5, "dr")
    LE, es = lampbig(None, .8)
    LE.location, LE.rotation_euler = (1.35, .9, 2.25), (0, .5, 0)
    es.default_value = 0

    def anim(t, lt, u):
        mv(t)
        sg = ease(seg(lt, .15, .55))
        wig = .02 * math.sin(lt * 8)
        O.pose(t, look=(lerp(-.9, .7, ease(seg(lt, 1.0, 1.3))), .4), lid=.30, wide=.6 * (1 - seg(lt, .8, 1.1)), tilt=.32, spread=.7, blink=lt - .9, side=.05 * math.sin(lt * 4),
               arms={1: dict(to=(.72, -.25, .42 + wig), via=(.55, -.35, .62), hook=0, under=(0, 0, -1)), 6: dict(first=.4, up=.5, curl=.5, floor=False, len=.8)})
        F.location, F.rotation_euler.z = (1.22 + .02 * math.sin(lt * 5), .15, .98 + .02 * math.sin(lt * 3)), .3
        fm(t)
        hands(z, HANG, ((.40, -.48, 1.22, .1, 1.1), HANG[1]), ease(seg(lt, .0, .3)))
        K.face(z, brows=.9, lids=.0, jaw=T.amp(t, "Z"), yaw=.12, blink=lt - 1.4)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = z.matrix_world @ z.pose.bones["IK-MSTR-Wrist.L"].matrix.translation
        tg = Vector((1.35, .8, 2.2)).lerp(Vector((.45, .35, 1.0)), sg)
        to.location = h + (tg - h).normalized() * .16
        to.rotation_euler = (tg - h).to_track_quat("Z", "Y").to_euler()
        sp.location = to.location + (tg - h).normalized() * .12
        sp.rotation_euler = (tg - h).to_track_quat("-Z", "Y").to_euler()
        k = (np.arange(5) / 5 + lt * .8) % 1
        DR.set(np.stack([np.full(5, 1.18), np.full(5, .85), 2.15 - 2.1 * k * k], 1), .016)
        cam((lerp(1.6, -.2, ease(u)), lerp(-3.3, -3.8, u), lerp(1.0, 1.5, u)), (lerp(.2, .0, u), 0, lerp(1.22, 1.14, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_sniper(S, T):
    """Burghi on the shooting range: three targets, three wet bull's eyes. The gentleman with the eyeglass blows across his funnel."""
    L = room(.85, seed=8)
    O = otto(.95)
    O.R.location, O.R.rotation_euler = (-.95, -.1, .02), (0, 0, .55)
    TG = []
    cs = [K.pbr("tg%d" % i, c, .6) for i, c in enumerate(((.97, .90, .70), (.88, .08, .03), (.97, .90, .70), (.88, .08, .03)))]
    for i, x in enumerate((.88, 1.58, 2.28)):
        E = K.empty("tgt", (x, 1.7 + .1 * i, 1.35))
        for j, r in enumerate((.32, .24, .16, .08)):
            K.prim("cylinder", "tg", cs[j], E, loc=(0, -.012 * j, 0), rot=(PI / 2, 0, 0), radius=r, depth=.03, vertices=60)
        K.tube("tg", [(0, .02, -.3), (0, .02, -1.35)], .025, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), E)
        TG.append(E)
    b = A.burghi(hat=False)
    J, X = jet(60), splash(50, "gx")
    d = T.w(8) - T.w(7)

    def anim(t, lt, u):
        O_ = [d * .12, d * .34, d * .56]
        i = 0 if lt < O_[1] - .1 else 1 if lt < O_[2] - .1 else 2
        rc = sum(math.exp(-((lt - x) / .06) ** 2) for x in O_)
        O.pose(t, look=(.8, .4), lid=.35, low=.1, tilt=.25 + .15 * rc, breath=.05 - .15 * rc, spread=.85, arms={0: dict(first=.5, up=.4, curl=.5, floor=False, len=.9), 3: dict(first=.6, up=.6, curl=.5, floor=False, len=.9)})
        for (e, p, up, lo, q) in O.E:
            if q < 0:
                up.rotation_euler.x, lo.rotation_euler.x = .22, -.12
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale)
        c = TG[i].location + Vector((0, -.06, 0))
        J(M @ Vector((.27, -.26, .34)), c, (lt - O_[i]) / .16 if lt > O_[i] else 0, t, .10)
        X(c, lt - O_[i] - .14, (-.3, -.8, .3), 1.3)
        for j, E in enumerate(TG):
            h = lt - O_[j] - .15
            E.rotation_euler.x = -.35 * math.sin(h * 14) * math.exp(-h * 3) if h > 0 else 0
        place(b, .02, .95, 0, -.25)
        C.act(t, T.amp(t, "B"), look=(-.6, .2), wide=.8, brow=.2, yaw=lerp(.35, -.35, ease(seg(lt, d * .45, d * .65))), arms=(1.6, 1.2), blink=lt - 1.1)
        cam((lerp(-1.8, .5, ease(u)), lerp(-3.2, -3.9, u), lerp(1.1, 1.45, u)), (lerp(.2, .42, u), .2, lerp(1.0, 1.06, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


PIECES = dict(king=[(0, 0), (.13, 0), (.14, .03), (.08, .10), (.055, .32), (.09, .40), (.05, .42), (.075, .52), (0, .54)], pawn=[(0, 0), (.10, 0), (.11, .025), (.06, .08), (.04, .17), (.07, .20), (.035, .22), (.065, .28), (.045, .335), (0, .35)],
              rook=[(0, 0), (.12, 0), (.125, .03), (.08, .08), (.065, .26), (.10, .30), (.10, .40), (.07, .40), (.07, .36), (0, .36)], queen=[(0, 0), (.125, 0), (.13, .03), (.07, .10), (.05, .30), (.085, .37), (.05, .39), (.10, .48), (.06, .47), (0, .52)])
LIGHT, DARK = (1, .84, .52), (.22, .045, .015)


def piece(kind, col, s=1., par=None):
    E = K.empty("chp", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("ch%.2f" % col[1], col, .22, coat=1.)
    V.lathe("ch", PIECES[kind], m, E, n=44)
    if kind == "king":
        for a, b_ in (((0, 0, .53), (0, 0, .64)), ((-.0, 0, .58), (.0, 0, .59))):
            K.tube("ch", [a, b_], .016, m, E)
        K.prim("uv_sphere", "ch", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, 0, .635), radius=.038, segments=20, ring_count=14)
    return E


def board(loc=(0, 0, 0), s=.30, n=8):
    E = K.empty("brd", loc)
    ms = [K.pbr("bqa", LIGHT, .25, coat=.8), K.pbr("bqb", (.30, .075, .02), .25, coat=.8)]
    K.prim("cube", "bd", K.pbr("dwd", (.42, .17, .05), .45, coat=.4), E, loc=(0, 0, -.05), scale=(n * s / 2 + .08, n * s / 2 + .08, .05), size=2, bevel=.02)
    for i in range(n):
        for j in range(n):
            K.prim("cube", "bd", ms[(i + j) % 2], E, loc=((i - n / 2 + .5) * s, (j - n / 2 + .5) * s, .005), scale=(s / 2, s / 2, .012), size=2)
    return E


def s_chess(S, T):
    """A present sinks into the basin: a chess board. The gentleman takes the dark pieces. Opposite sits a crab, already sweating."""
    K.world((.01, .10, .09), 1)
    K.Fog(5, 16, (.015, .16, .14), .7)
    K.prim("cube", "gd", K.pbr("tsa", (.92, .74, .44), .95, bump=.8, bscale=12), None, loc=(0, 2, -.42), scale=(9, 7, .05), size=2)
    for i in range(11):
        o = K.tube("sw", [(0, 0, 0), (.10, 0, .6), (-.08, 0, 1.3), (.08, 0, 2.0)], .055, K.pbr("swd%d" % (i % 3), ((.10, .55, .25), (.80, .16, .05), (.95, .55, .10))[i % 3], .5, sss=.3), None, [1.2, 1.1, .9, .2])
        o.location = (-3.6 + i * .72, 2.4 + .3 * math.sin(i * 2.2), -.4)
    B = board((.1, -.1, 0), .22)
    O = otto(1.0)
    O.R.location, O.R.rotation_euler = (1.15, .75, -.35), (0, 0, -.55)
    cr, cm = A.crab(None, (1, .14, .05), 1.9)
    cr.location, cr.rotation_euler = (-1.25, .35, -.05), (0, 0, .95)
    K.prim("cylinder", "st", K.pbr("trk", (.40, .22, .10), .9, bump=.8, bscale=8), None, loc=(-1.25, .4, -.22), radius=.36, depth=.36, vertices=40, bevel=.05)
    G = {}
    for i in range(8):
        for j, (c, back) in enumerate(((LIGHT, 0), (DARK, 1))):
            k = ("rook", "pawn", "pawn", "queen", "king", "pawn", "pawn", "rook")[i]
            G[(i, j, 0)] = piece(k if k != "pawn" else "rook", c, .52, B)
            G[(i, j, 0)].location = (((-3.5, 3.5)[j]) * .22, (i - 3.5) * .22, .015)
            G[(i, j, 1)] = piece("pawn", c, .52, B)
            G[(i, j, 1)].location = (((-2.5, 2.5)[j]) * .22, (i - 3.5) * .22, .015)
    bb = A.bubbles(40, ((-3, 3), (-1, 2.5), (-.3, 3)), seed=5)
    SW = W.Dots(5, (.7, .95, 1), .5, "sw")
    K.light("AREA", (-2.4, -3.6, 3.2), 150, (1, .88, .66), 1.6, (0, 0, .4))
    K.light("AREA", (3.0, -2.0, 2.4), 80, (.45, 1, .85), 1.4, (0, 0, .4))
    K.light("AREA", (0, 2.4, 3.6), 170, (.50, 1, .80), 1.8, (0, 0, .4))
    z = A.ziad((-.35, 1.35, -.35), .05)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(lt, .7, 1.4))
        p = G[(3, 1, 1)]
        x = lerp(2.5, .5, k) * .22
        p.location = (x, -.5 * .22, .015 + .22 * math.sin(PI * k))
        w = B.location + p.location + Vector((0, 0, .17))
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
        O.pose(t, look=(-.6, -.6), lid=.35, tilt=.32, blink=lt - 1.7, arms={7: dict(to=tuple(M @ w), via=tuple(M @ (w + Vector((.25, .15, .45)))), hook=.45), 1: dict(first=.5, up=.5, curl=.5, floor=False, len=.8)})
        cm(t, .5 + .5 * math.sin(lt * 9), 1.6)
        q = (np.arange(5) / 5 + lt * .8) % 1
        SW.set(np.stack([-1.28 + .16 * np.sin(np.arange(5) * 2.4), np.full(5, .20), .45 + .35 * q], 1), .016 * np.sin(PI * q) + .001)
        hands(z, HANG, ((.34, -.40, 1.16, .1, .8), (-.34, -.40, 1.18, .1, .8)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.10, jaw=T.amp(t, "Z"), yaw=lerp(-.2, .35, ease(seg(lt, .8, 1.3))), pitch=.10, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.0, -3.4, u), lerp(1.9, 1.25, u)), (lerp(.0, .05, u), .2, lerp(.45, .62, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_win(S, T):
    """Burghi has pressed his whole face against the glass to see the board. From inside, he is mostly eye."""
    K.world((.01, .10, .09), 1)
    K.prim("cube", "gd", K.pbr("tsa", (.92, .74, .44), .95, bump=.8, bscale=12), None, loc=(0, -1.6, -.02), scale=(5, 2.6, .05), size=2)
    K.prim("cube", "bw", K.pbr("wnb", (.10, .17, .045), .6), None, loc=(0, 3.4, 1.4), scale=(7, .05, 3), size=2)
    for i in range(6):
        K.prim("uv_sphere", "ln", K.pbr("ln0", W.AMBER, .4, emit=W.AMBER, es=1.8), None, loc=(-3 + i * 1.2, 3.0, 2.0 + .2 * math.sin(i * 2)), radius=.12, segments=24, ring_count=16)
    st = K.pbr("hcp", (1, .50, .16), .25, 1.)
    for z in (0.02, 2.25):
        K.tube("fr", [(-4, .0, z), (4, .0, z)], .05, st)
    g = K.prim("cube", "gl", K.pbr("bsg", (.75, .97, 1), .02, coat=.3, alpha=.05), None, loc=(0, 0, 1.1), scale=(4, .006, 1.1), size=2)
    g.visible_shadow = False
    b = A.burghi(hat=False)
    PS = [piece(k, c, .95) for k, c in (("king", LIGHT), ("queen", DARK), ("pawn", LIGHT), ("rook", DARK))]
    for p, (x, y) in zip(PS, ((-.95, -.85), (.85, -.70), (.45, -1.15), (-.42, -1.25))):
        p.location = (x, y, .03)
    FG = W.Dots(26, (.8, 1, .95), .15, "fgd")
    q = random.Random(1)
    P0 = np.array([(q.gauss(0, .15), -.012, q.gauss(0, .10)) for _ in range(26)])
    K.light("AREA", (-1.6, -3.2, 2.6), 90, (1, .90, .70), 1.2, (0, 0, .9))
    K.light("AREA", (2.2, -2.0, 1.4), 45, (.45, 1, .8), 1.0, (0, 0, .9))
    K.light("AREA", (0, 2.0, 3.2), 120, (1, .76, .40), 1.4, (0, .3, .9))
    bb = A.bubbles(30, ((-2, 2), (-1.6, -.3), (0, 2.4)), seed=6)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(lt, .0, .3))
        place(b, .06 * math.sin(lt * 2), lerp(.8, .305, k), .10 + .02 * math.sin(lt * 5), 0)
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(lt * 4), -.4), wide=1, brow=.1, tilt=.10 * math.sin(lt * 3), arms=(1.95, 1.95), blink=lt - .7)
        O_ = bpy.data.objects
        for s in (-1, 1):
            e = O_["b_eye.%d" % s]
            e.scale = (e.scale.x * 1.35, .55, e.scale.z * 1.35)
        FG.set(P0 * (1 + .3 * T.amp(t, "B")) + (.06 * math.sin(lt * 2), 0, 1.10), .012)
        cam((lerp(-.9, .4, ease(u)), lerp(-2.3, -1.9, u), lerp(.6, 1.0, u)), (0, 0, lerp(1.0, .98, u)), 25, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_throw(S, T):
    """He plays two moves, thinks, and resigns by air mail: pawns, rooks, the queen, and finally the board, all over the rim."""
    L = room(.9, seed=9)
    mv, top = basin(-.75, .6, 1.0, .52, .82, .50)
    O = otto(.80)
    O.R.location, O.R.rotation_euler = (-.65, .45, .62), (0, 0, .35)
    z = A.ziad((1.15, .35, 0), -.40)
    r = random.Random(6)
    PC = []
    for i in range(12):
        p = piece(("pawn", "rook", "pawn", "queen", "pawn", "king")[i % 6], (LIGHT, DARK)[i % 2], .62)
        PC.append((p, r.uniform(-.2, 1.6), r.uniform(-1.6, -.5), r.uniform(.5, 1.0), r.uniform(-9, 9), r.uniform(-9, 9)))
    B = board((0, 0, 0), .11)
    d = T.w(11) - T.w(10)
    nw = len(T.lines[10]["words"])
    a = T.w(10, min(2, nw - 1)) - T.w(10) + .3
    G = splash(60, "gw", (.65, .92, 1), .024, 9)

    def anim(t, lt, u):
        mv(t, 1 + 3 * seg(lt, a, a + .3))
        n = 12
        for i, (p, x, y, h, r1, r2) in enumerate(PC):
            t0 = a + (d - a) * .55 * i / n
            k = (lt - t0) / .62
            if k < 0:
                p.location = (-.75 + .09 * (i - 6), .45, .60)
                p.rotation_euler = (0, 0, 0)
                continue
            j = min(1, k)
            p.location = (lerp(-.45, x, j), lerp(.25, y, j), lerp(1.45, .06, j * j) + h * math.sin(PI * j) + .10 * abs(math.sin(PI * seg(k, 1, 1.6))) * (k < 1.6))
            p.rotation_euler = (r1 * min(k, 1.2), r2 * min(k, 1.2), 0) if k < 1 else (PI / 2, 0, r1)
        tb = a + (d - a) * .62
        k = min(1.05, max(0, (lt - tb) / .75))
        B.location = (lerp(-.5, .55, k), lerp(.3, -2.2, k), lerp(1.3, .85, k) + .55 * math.sin(PI * k)) if k > 0 else (-.75, .45, .58)
        B.rotation_euler = (lerp(0, 5.0, k), .5 * k, 1.5 * k)
        G((-.5, .15, 1.35), lt - a, (.3, -.4, .9), 1.3)
        w = lt * 11
        O.pose(t, look=(.3, .5), lid=lerp(.45, .15, seg(lt, a - .2, a)), wide=.5 * seg(lt, a, a + .2), tilt=.25, arms={i: dict(first=.8, up=.5 + .5 * max(0, math.sin(w + i * 2)), curl=.05 + .2 * math.sin(w + i * 2), floor=False, len=.95, wave=.4) for i in (0, 1, 2, 5, 6, 7)} if lt > a - .15 else {})
        s = seg(lt, a + .3, a + .6)
        hands(z, ((.40, -.36, 1.20, .1, .8), (-.40, -.36, 1.20, .1, .8)), ((.30, -.34, 1.72, -1.0, .9), (-.30, -.34, 1.72, -1.0, .9)), ease(s))
        K.face(z, brows=.9, lids=.35 * s, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .15, s), pitch=.15 * s, blink=lt - .8)
        S3.wear(z)
        cam((lerp(1.7, -.1, ease(u)), lerp(-3.4, -3.9, u), lerp(.8, 1.4, u)), (lerp(.0, .16, u), 0, lerp(1.10, 1.06, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_me(S, T):
    """His own game: Burghi against Burghi's patience. The table flies. Among the raining pieces, an orange arm picks up the king."""
    L = room(.95, seed=10, wall=(.34, .12, .02))
    b = A.burghi(hat=False, cuffs=False)
    TB = K.empty("tbl", (0, 0, 0))
    wd = K.pbr("dwd", (.42, .17, .05), .45, bump=.3, bscale=12, coat=.4)
    V.lathe("tb", [(0, .0), (.55, 0), (.57, .03), (.55, .06), (0, .06)], wd, TB, n=70)
    V.lathe("tb", [(.05, -.55), (.05, 0)], wd, TB, n=24)
    V.lathe("tb", [(0, -.58), (.26, -.58), (.24, -.54), (.05, -.50)], wd, TB, n=40)
    r = random.Random(7)
    PC = []
    for i in range(16):
        p = piece(("pawn", "rook", "pawn", "queen", "pawn")[i % 5], (LIGHT, DARK)[i % 2], .50)
        PC.append((p, r.uniform(-1.5, 1.6), r.uniform(-1.5, .6), r.uniform(.8, 1.5), r.uniform(-9, 9), r.uniform(-9, 9), r.uniform(-.38, .38), r.uniform(-.3, .3)))
    KG = piece("king", LIGHT, .75)
    AR = Q.loose(None, r=.075, length=1.6)
    d = max(2.2, (T.dur - T.w(11) + .3) if hasattr(T, "dur") else 3.)

    def anim(t, lt, u):
        a = d * .28
        k = min(1.2, max(0, (lt - a) / .9))
        j = min(1, k)
        TB.location = (lerp(0, .75, j), lerp(-.55, .9, j), .60 + 1.0 * math.sin(PI * .5 * j) * (1 - .4 * j))
        TB.rotation_euler = (-2.6 * j, .5 * j, 0)
        for (p, x, y, h, r1, r2, x0, y0) in PC:
            q = min(1, max(0, (lt - a) / (.95 + .1 * h)))
            p.location = (lerp(x0, x, q), lerp(-.55 + y0, y, q), lerp(.66, .05, q * q) + h * math.sin(PI * q)) if q > 0 else (x0, -.55 + y0, .66)
            p.rotation_euler = (r1 * q, r2 * q, 0) if q < 1 else (PI / 2, 0, r1)
        g, o_ = ease(seg(lt, d * .50, d * .66)), ease(seg(lt, d * .74, d * .96))
        base = Vector((1.05, -.85, .02))
        KG.location, KG.rotation_euler = base, (0, 0, 0)
        tip = Vector((2.8, -.6, 1.6)).lerp(base + Vector((.0, .02, .34)), g).lerp(Vector((3.0, -.5, 1.9)), o_)
        if o_ > 0:
            KG.location, KG.rotation_euler = tip + Vector((0, -.02, -.34)), (0, .3 * math.sin(lt * 7), 0)
        AR.set(*Q.reach((3.2, .2, .9), (-1, -.2, .5), tip, via=(tip.x + .5, -.6, tip.z + .55), hook=.6, under=(0, 0, -1)))
        place(b, -.05, .15, .05 * abs(math.sin(lt * 9)) * (k > 0), 0)
        up = ease(seg(lt, a - .05, a + .15))
        C.act(t, T.amp(t, "B"), look=(0, lerp(-.6, .5, up)), wide=lerp(0, .9, up), brow=lerp(1, .5, up), arms=(lerp(1.3, 2.7, up), lerp(1.3, 2.7, up)), tilt=.10 * math.sin(lt * 8) * up, blink=lt - d * .8)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.2, -4.0, u), lerp(.9, 1.4, u)), (lerp(.0, .22, u), 0, lerp(1.05, 1.0, u)), 26, roll=lerp(-.08, .06, u))
        return {}
    return anim
