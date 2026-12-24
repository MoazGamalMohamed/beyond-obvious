"""FILM 32, scene 4: lost!

Lines: 0 Z where do we look for a lost planet? | 1 B I hang a poster everywhere: lost! | 2 Z they looked among all the rocks that go round the Sun. no trace! | 3 B I asked all the stones. they said: we do not know her | 4 Z a whole planet... and she did not leave one stone behind! | 5 B perhaps she travelled far away | 6 Z or perhaps... she never left | 7 B you mean... she is still here? | 8 Z yes. under our feet"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Caltech"), (4, 4, "Caltech")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_belt)), dict(t0=w(1) - .3, f=live(s_poster)), dict(t0=g(1, .55), f=live(s_many)), dict(t0=w(2) - .3, f=live(s_search)),
            dict(t0=w(3) - .3, f=live(s_stones)), dict(t0=w(4) - .3, f=live(s_none)), dict(t0=w(5) - .3, f=live(s_far)), dict(t0=w(6) - .3, f=live(s_never)),
            dict(t0=w(7) - .3, f=live(s_here)), dict(t0=w(8) - .3, f=live(s_feet))]


def rock():
    return K.pbr("t_ast", (.25, .17, .10), .9, bump=1.2, bscale=6, col2=(.12, .085, .055), cscale=2.4)


def stone(loc, s=(1, .8, .6), seed=1, eyes=0., par=None):
    """One big rock, with eyes if you like. Returns (empty, Eyes)."""
    E = K.empty("sto", loc, par)
    o = K.prim("ico_sphere", "sto", rock(), E, subdivisions=5, radius=1.)
    q = random.Random(seed)
    k = [(q.uniform(1, 4), q.uniform(1, 4), q.uniform(1, 4), q.uniform(0, 6)) for _ in range(6)]
    for v in o.data.vertices:
        x, y, z = v.co
        f = 1 + .07 * sum(math.sin(a * x + b * y + c * z + d) for a, b, c, d in k)
        v.co = (x * f * s[0], y * f * s[1], z * f * s[2])
    e = None
    if eyes:
        y = K.empty("stf", (0, 0, 0), E)
        y.scale = s
        e = H.Eyes(E, s[1] * 1.0, eyes, .30, .14, mat("t_brk", (.07, .045, .03), .9))
    return E, e


def sky(k=1., n=600):
    P.air("spc32", k)
    O.stars(n, big=2.3)(0)


def s_belt(S, T):
    """Where do we look? A river of rocks in the sunlight; Ziad stands on one of them like on a raft, a lantern in his hand, turns round: rocks to the end of the world."""
    sky(1.)
    b = H.belt(170, 2, ((-12, 12), (5, 30), (-5, 7)), (.10, 1.1))
    e, _ = stone((-.35, 3.6, -.35), (1.15, .85, .34), 3)
    z = H.ziad((-.35, 3.6, 0), .2)
    ln = U.Lantern((0, 0, 0), .85, 26, None, .06)
    K.light("AREA", (-2.2, -.2, 2.8), 130, (1, .84, .60), 1.4, (-.3, 3.6, 1)).visible_glossy = False

    def anim(t, lt, u):
        b(t, .35)
        s = .05 * math.sin(1.4 * t)
        e.location, e.rotation_euler = (-.35, 3.6, -.36 + s), (.02 * math.sin(t), .03 * math.sin(1.3 * t), .1 * t)
        z.location = (-.35, 3.6, s - .02)
        zi(T, t, z, (.44, -.36, 1.34, .2, .7), RR, 1, yaw=.7 * math.sin(1.3 * lt), pitch=-.05, brows=.8, blink=lt - 1.)
        ln.E.location, ln.E.rotation_euler = (.12, 3.24, 1.30 + s), (0, .12 * math.sin(2 * t), 0)
        dolly(u, (2.0, -2.2, 2.2), (.5, -1.5, 1.2), (-.1, 4, 1.0), (-.1, 4, 1.05), 23, (.10, -.05))
        return {}
    return anim


def s_poster(S, T):
    """I hang a poster: Burghi slaps the poster on a rock with a wide paste brush; the painted Theia smiles; paste runs over his hat."""
    sky(1.)
    b_ = H.belt(60, 4, ((-9, 9), (9, 22), (-4, 6)), (.1, .6))
    st, _ = stone((.75, 3.2, .85), (1.25, .75, 1.35), 5)
    p = OK.sign("s32_lost.png", .84, 1.12, None, (.62, 2.28, 1.02), rock())
    b = H.burghi()
    stone((-.75, 2.4, -.42), (.9, .7, .40), 7)
    br = K.empty("brs", (0, 0, 0))
    box(O.WOOD(0), br, (0, 0, .18), (.04, .04, .36))
    box(U.CREAM(), br, (0, 0, -.04), (.24, .07, .12), bevel=.02)
    K.light("AREA", (-1.4, -1.2, 2.6), 100, (1, .84, .60), 1.2, (0, 2.4, 1)).visible_glossy = False

    def anim(t, lt, u):
        b_(t)
        k = ease(seg(u, .06, .20))
        p.location = (lerp(-.1, .62, k), lerp(1.7, 2.28, k), lerp(1.35, 1.02, k))
        p.rotation_euler = (0, lerp(.6, .045, k), 0)
        s = math.sin(6 * t) * seg(u, .25, .35)
        bu(T, t, lt, b, -.62, 2.1, .55, look=(.8, .1), wide=.7, brow=.4, tilt=.08 * s, arms=(1.3, 2.0 + .45 * s), blink=lt - 1.1)
        br.location, br.rotation_euler = (.02 + .16 * s, 1.80, 1.10 + .30 * s), (.5, .5 * s, 0)
        dolly(u, (-.35, -1.35, 1.35), (.25, -1.05, 1.15), (.10, 2.4, 1.0), (.20, 2.4, 1.0), 22, (-.05, .05))
        return {}
    return anim


def s_many(S, T):
    """Everywhere: the camera races through the belt: posters on every rock, big ones, tiny ones, one upside down."""
    sky(1.)
    q = random.Random(8)
    L = []
    for i in range(26):
        s = q.uniform(.45, 1.3)
        a = q.uniform(0, 6.28)
        d = q.uniform(1.5, 4.4)
        x, y, z = d * math.cos(a), 3 + 1.25 * i, 1 + .7 * d * math.sin(a)
        e, _ = stone((x, y, z), (s, .7 * s, .95 * s), i)
        OK.sign("s32_lost.png", .72 * s, .96 * s, e, (0, -.80 * s, 0), rock(), (0, PI if i == 7 else q.uniform(-.3, .3), 0))
        L.append((e, q.uniform(-.25, .25), z))
    H.belt(110, 6, ((-14, 14), (6, 44), (-8, 10)), (.05, .4))(0)
    K.light("AREA", (-2, -2, 4), 260, (1, .84, .60), 2., (0, 8, 1)).visible_glossy = False

    def anim(t, lt, u):
        for e, w, z in L:
            e.rotation_euler.z = .5 * math.sin(w * 4 * t + 9 * w)
            e.location.z = z + .06 * math.sin(1.7 * t + 20 * w)
        k = u ** 1.2
        cam((.5 * math.sin(3 * u), -2 + 15 * k, 1 + .3 * math.sin(4 * u)), (.4 * math.sin(3 * u + .6), 6 + 15 * k, 1), 19, roll=.16 * math.sin(3 * u))
        return {}
    return anim


def s_search(S, T):
    """They looked among all the rocks: Ziad on his knees... on a rock with a sieve as wide as a table: small stones fall through, big ones stay; he holds one to the lamp: no."""
    sky(1.)
    bk = H.belt(90, 9, ((-10, 10), (8, 24), (-4, 6)), (.1, .7))
    z = H.ziad((-.45, 2.1, 0), .25)
    stone((-.2, 2.4, -.36), (1.7, 1.1, .38), 11)
    E = K.empty("siv", (0, 0, 0))
    ring(O.WOOD(1), E, (0, 0, 0), .46, .045)
    for i in range(13):
        x = -.42 + .07 * i
        w = math.sqrt(max(0, .45 ** 2 - x * x))
        K.tube("siv", [(x, -w, -.02), (x, w, -.02)], .004, U.IRON(), E)
        K.tube("siv", [(-w, x, -.02), (w, x, -.02)], .004, U.IRON(), E)
    B = H.Bits(90, rock(), "rock", seed=5)
    q = np.random.default_rng(2).random((90, 4))
    K.light("AREA", (1.6, -1.2, 2.6), 110, (1, .84, .60), 1.2, (0, 2, 1)).visible_glossy = False

    def anim(t, lt, u):
        bk(t)
        s = .07 * math.sin(9 * t)
        E.location, E.rotation_euler = (.12 + s, 1.55, .96), (.04 * math.sin(7 * t), .06 * math.sin(9 * t), 0)
        big = q[:, 3] > .72
        a = (q[:, 2] + .8 * t) % 1
        r, th = .36 * np.sqrt(q[:, 0]), 6.28 * q[:, 1]
        zz = np.where(big, .02 + .05 * np.abs(np.sin(9 * t + 9 * q[:, 1])), -.05 - .95 * a ** 1.6)
        B.set(np.stack([.12 + s + r * np.cos(th), 1.55 + r * np.sin(th), .98 + zz], -1), np.where(big, .062, .022), 3 * t * q[:, 0])
        zi(T, t, z, (.52 + s, -.44, .92, 0, .6), (.02 + s, -.46, .92, 0, .6), 1, yaw=.25, pitch=.24, brows=.5, blink=lt - 1.8)
        dolly(u, (.95, -1.25, 1.65), (.20, -1.45, 1.35), (-.05, 1.9, .98), (-.08, 1.9, 1.02), 21, (.05, -.06))
        return {}
    return anim


def s_stones(S, T):
    """I asked all the stones: five rocks with sleepy eyes in a row; Burghi with a notebook goes from one to the next; all shake their heads at the same time."""
    sky(1.)
    bk = H.belt(60, 12, ((-10, 10), (9, 22), (-3, 6)), (.1, .6))
    L = [stone((-1.55 + .78 * i, 2.9 + .25 * (i % 2), .65 + .16 * ((i * 2) % 3)), (.36 + .05 * (i % 2), .33, .34 + .07 * (i % 3)), 20 + i, .42) for i in range(5)]
    b = H.burghi()
    nb = box(U.CREAM(), None, (0, 0, 0), (.20, .02, .26))
    K.light("AREA", (-1.4, -1.4, 2.4), 105, (1, .84, .60), 1.2, (0, 2.6, .8)).visible_glossy = False

    def anim(t, lt, u):
        bk(t)
        x = lerp(-1.25, .75, ease(seg(u, .0, .62)))
        k = seg(u, .55, .62)
        for i, (e, y) in enumerate(L):
            near = math.exp(-((x + .3 - (-1.55 + .78 * i)) / .5) ** 2)
            e.rotation_euler.z = .5 * math.sin(9 * lt) * k
            e.location.z = .65 + .16 * ((i * 2) % 3) + .03 * math.sin(2 * t + i)
            y.set((.9 * (x - (-1.55 + .78 * i)), -.4), .45 + .5 * near + .2 * k, (lt + .5 * i) % 2.4, .2)
        bu(T, t, lt, b, x, 1.75, .3 * math.sin(2 * t), z=.03 * abs(math.sin(8 * t)), look=(.3, .3), wide=.6, brow=.5, tilt=.08 * math.sin(3 * t), arms=(1.9, 1.5 + .3 * abs(math.sin(6 * t))), blink=lt - 1.)
        nb.location, nb.rotation_euler = (x + .30, 1.38, .66), (-.5, 0, -.2)
        dolly(u, (-1.0, -1.65, 1.15), (.35, -1.75, 1.25), (-.45, 2.4, .85), (.0, 2.4, .85), 22, (.05, -.05))
        return {}
    return anim


def s_none(S, T):
    """She did not leave one stone behind: an empty glass case in the middle of the stars, a velvet cushion, a card without a name; Ziad's face in the glass."""
    sky(.8)
    z = H.ziad((-.85, 2.3, 0), .55)
    stone((-.3, 2.4, -.38), (2.0, 1.2, .40), 31)
    box(O.WOOD(1), None, (.45, 2.0, .40), (.62, .50, .80), bevel=.02)
    box(K.pbr("t_gls", (.60, .80, .74), .02, alpha=.14, coat=1.), None, (.45, 2.0, 1.12), (.56, .44, .62), bevel=0)
    for x in (-1, 1):
        for y in (-1, 1):
            box(U.GOLD(), None, (.45 + .28 * x, 2.0 + .22 * y, 1.12), (.018, .018, .64), bevel=0)
    for z_ in (.81, 1.43):
        for s in (-1, 1):
            box(U.GOLD(), None, (.45, 2.0 + .22 * s, z_), (.58, .02, .02), bevel=0)
            box(U.GOLD(), None, (.45 + .28 * s, 2.0, z_), (.02, .46, .02), bevel=0)
    ball(mat("t_cus", (.40, .060, .020), .9), None, (.45, 2.0, .88), (.20, .17, .06))
    box(U.CREAM(), None, (.45, 1.735, .70), (.24, .012, .10))
    l = K.light("SPOT", (.45, 1.3, 2.6), 190, (1, .80, .48), .1, (.45, 2.0, .9), None, 34)
    l.visible_glossy = False
    K.light("AREA", (-1.8, -1.0, 2.2), 70, (1, .84, .60), 1.2, (-.4, 2.2, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        zi(T, t, z, (.46, -.32, 1.18, .1, .3), RR, 1, yaw=.70, pitch=.12, brows=.9, blink=lt - 1.3)
        dolly(u, (.95, -1.2, 1.35), (.25, -.95, 1.20), (.0, 2.1, 1.12), (.05, 2.1, 1.12), 22, (-.05, .05))
        return {}
    return anim


def s_far(S, T):
    """Perhaps she travelled: Burghi paints it with his claws: Theia with a straw hat and a suitcase, floats away on a comet; Burghi waves with a napkin."""
    sky(.9)
    p = H.Planet(.62, "theia")
    V.lathe("hat", [(.62, 0), (.62, .02), (.34, .05), (.33, .22), (.28, .27), (0, .28)], mat("t_strw", (.80, .54, .18), .8, bump=.6, bscale=40), p.E, n=90).location = (.05, .02, .50)
    ring(U.TERRA(), p.E, (.05, .02, .57), .335, .022)
    sc = K.empty("sut", (.72, -.15, -.42), p.E)
    box(U.TERRA(), sc, (0, 0, 0), (.44, .14, .32), bevel=.03)
    for x in (-.12, .12):
        box(U.GOLD(), sc, (x, -.074, .02), (.035, .012, .33), bevel=0)
    K.tube("sut", [(-.08, 0, .16), (-.07, 0, .23), (.07, 0, .23), (.08, 0, .16)], .016, U.GOLD(), sc)
    D = W.Dots(420, (.95, .70, .32), 1.4, "cmt")
    q = np.random.default_rng(1).random((420, 4))
    b = H.burghi()
    stone((-.85, 2.2, -.40), (1.0, .75, .40), 44)
    K.light("AREA", (-1.8, -1.2, 2.4), 90, (1, .84, .60), 1.2, (-.6, 2.2, .9)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(u)
        P0 = np.array((lerp(.55, 2.6, k), lerp(5.0, 9.5, k), lerp(1.05, 2.5, k)))
        p.set(t, tuple(P0), 0, (.8, .2), .9, lt - 1.1, tilt=.12 + .05 * math.sin(3 * t))
        d = 3.4 * q[:, 0] ** 1.5
        D.set(P0 + np.stack([-d * .75 + .30 * (q[:, 1] - .5), .3 - .5 * d, -.45 - .42 * d + .35 * (q[:, 2] - .5) * (1 + d)], -1), .028 * (1 - q[:, 0]) * (.4 + q[:, 3]))
        bu(T, t, lt, b, -.85, 2.1, .45, look=(.7, .5), wide=.8, brow=.8, tilt=.10 * math.sin(2 * t), arms=(1.3, 2.7 + .35 * math.sin(7 * t)), blink=lt - .7)
        dolly(u, (-.55, -1.75, 1.0), (-.15, -1.75, 1.15), (.10, 3, 1.05), (.15, 3, 1.15), 22, (-.05, .06))
        return {}
    return anim


def s_never(S, T):
    """Or perhaps she never left: Ziad's face close, he has an idea; the poster in his hand turns and rolls; behind him the blue green Earth rises over the rock."""
    sky(.9)
    z = H.ziad((-.30, 2.0, 0), .12)
    e = G.earth((2.4, 9, .3), 2.0)
    p = OK.sign("s32_lost.png", .34, .45, None, (0, 0, 0), rock())
    stone((-.2, 2.3, -.38), (1.5, 1.0, .40), 51)
    K.light("AREA", (-1.5, -1.0, 2.4), 90, (1, .84, .60), 1.2, (-.2, 2., 1.2)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .30, .75))
        e.location = (2.1, 9, lerp(-2.4, 1.0, ease(u)))
        G.aim(e, 25 + 6 * t, 18)
        zi(T, t, z, (.34, -.40, 1.10, .2, .7), RR, 1, yaw=lerp(-.05, .42, k), pitch=lerp(.18, .06, k), brows=lerp(-.2, 1., seg(u, .35, .5)), blink=lt - .8)
        p.location, p.rotation_euler = (.10, 1.46, 1.18), (-.15, .06 * math.sin(2 * t), .15 + .3 * k)
        dolly(u, (.25, -.55, 1.35), (-.05, -.35, 1.40), (-.12, 2.0, 1.34), (.05, 2.0, 1.36), 24, (.04, -.05))
        return {}
    return anim


def s_here(S, T):
    """You mean she is still here? Burghi stands on the small round Earth like on a ball, lifts one leg... looks under himself; the Moon goes round him and looks as well."""
    sky(1.)
    e = G.earth((0, 3.2, -.35), 1.05)
    b = H.burghi()
    m = H.Moon(.20)
    K.light("AREA", (-1.7, -1.4, 2.8), 110, (1, .84, .60), 1.2, (0, 3, .9)).visible_glossy = False

    def anim(t, lt, u):
        G.aim(e, 30 + 26 * t, 20)
        w = 2.2 * t
        m.set(t, (1.05 * math.cos(w), 3.0 + .8 * math.sin(w), .95 + .2 * math.sin(w)), (-.8 * math.cos(w), -.8), 1.1, lt - 1.2, .2, .35)
        bu(T, t, lt, b, .02, 3.1, .15, z=.70 + .03 * abs(math.sin(7 * t)), look=(.2, -1), wide=1.1, brow=1, tilt=.12 * math.sin(5 * t), nod=.12, arms=(2.0 + .3 * math.sin(6 * t), 2.0 - .3 * math.sin(6 * t)), blink=lt - .9)
        dolly(u, (-.5, -1.55, 1.65), (.35, -1.65, 1.25), (0, 3.1, .85), (0, 3.1, .85), 21, (.06, -.06))
        return {}
    return anim


def s_feet(S, T):
    """Under our feet: close: Ziad's shoes, Burghi's wheel and the Moon on the green ground; the camera sinks through the grass, the earth gets dark... two huge closed eyes glimmer for a moment."""
    P.air("har31", 1.)
    gr = K.pbr("t_grs", (.055, .125, .030), .9, bump=1.5, bscale=20, col2=(.10, .17, .045), cscale=5)
    x, y = np.meshgrid(np.linspace(-6, 6, 120), np.linspace(1.15, 14, 90))
    K.mesh("grs", np.stack([x, y, .06 * CO.noise(x, y, 3)], -1).reshape(-1, 3), OK.grid(120, 90), gr, None)
    n, k = 160, 70
    x, v = np.meshgrid(np.linspace(-6, 6, n), np.linspace(0, 1, k))
    f = CO.noise(1.4 * x, 9 * v, 4)
    o = K.mesh("soi", np.stack([x, 1.15 + .10 * f, .06 * CO.noise(x, 0 * x + 1.15, 3) - 9 * v], -1).reshape(-1, 3), OK.grid(n, k), H.CE.vcol("t_soi", .9, 1.4, 5), None)
    c = np.array((.10, .055, .025)) * (1 - v)[..., None] + np.array((.045, .016, .008)) * v[..., None]
    H.CE.paint(o, np.clip(c * (1 + .45 * np.sin(24 * v + 2 * f))[..., None], .003, 1).reshape(-1, 3))
    q = random.Random(4)
    for i in range(40):
        zz = -q.uniform(.15, 6)
        stone((q.uniform(-2.6, 2.6), 1.12, zz), tuple(q.uniform(.05, .20) for _ in range(3)), i)
    z = H.ziad((-.45, 1.75, .02), .1)
    b = H.burghi()
    m = H.Moon(.22)
    K.light("AREA", (-1.2, -1.6, 2.4), 90, (1, .76, .44), 1.2, (0, 1.6, .4)).visible_glossy = False
    K.light("AREA", (0, -1.4, -5.6), 120, (1, .52, .18), 2., (0, 1.2, -6)).visible_glossy = False
    E = []
    for s in (-1, 1):
        p = K.tube("eye", [(s * .95 + .62 * a, 1.0, -6.35 - .22 * math.cos(1.5 * a)) for a in np.linspace(-1, 1, 11)], .075, glow("t_eyl", (1, .42, .06), .0), None, [.3, 1, 1.2, 1, .3])
        E.append(p)

    def anim(t, lt, u):
        zi(T, t, z, RL, RR, 1, yaw=.1, pitch=.3, blink=9)
        bu(T, t, lt, b, .28, 1.7, 0, z=.02, look=(0, -1), wide=.9, arms=(1, 1), blink=9)
        m.set(t, (.85, 1.55, .25), (-.2, -.9), 1.1, lt - .5, .3, .35)
        k = ease(seg(u, .22, .85))
        for p in E:
            H.power(p.data.materials[0], 1.6 * math.sin(PI * seg(u, .78, 1.)))
        cam((lerp(.2, 0, k), -2.3, lerp(.55, -6.2, k)), (0, 1.5, lerp(.35, -6.2, k)), 24, roll=.04 - .08 * u)
        return {}
    return anim
