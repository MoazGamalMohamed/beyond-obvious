"""FILM 33, scene 9: a pot without a lid.

Lines: 0 Z come. the answer begins in the day | 1 B this is a lake? this is a hot bath! | 2 Z the Sun heats the water all day and it goes up as vapour | 3 B like a pot without a lid! | 4 Z and the sea wind comes in too, loaded with vapour | 5 B welcome, come in! have you got water? | (they have) | 6 Z and here is the surprise: this place has one door! | 7 B one door? this is a trap! | 8 Z yes. a trap of mountains"""
import math
import random
from mathutils import Vector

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
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Mental Floss"), (4, 4, "IRI Columbia"), (8, 8, "IRI Columbia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_day)), dict(t0=w(1) - .3, f=live(s_bath)), dict(t0=w(2) - .3, f=live(s_vapour)), dict(t0=g(2, .55), f=live(s_up)),
            dict(t0=w(3) - .3, f=live(s_pot)), dict(t0=w(4) - .3, f=live(s_wind)), dict(t0=g(4, .5), f=live(s_loaded)), dict(t0=w(5) - .3, f=live(s_welcome)),
            dict(t0=w(6) - .3, f=live(s_door)), dict(t0=w(7) - .3, f=live(s_trap)), dict(t0=w(8) - .3, f=live(s_mount))]


def sun(e=3.2, rot=(.75, -.5, 0)):
    K.light("SUN", (0, 0, 20), e, (1, .86, .60), .02, None).rotation_euler = rot


def steam(n=70, box_=((-4, 4), (3, 9)), h=2.6, r=.10, name="stm", seed=3, es=.12):
    """Vapour: puffs of soft drops that leave the water, grow and go up. set(t, k)."""
    q = np.random.default_rng(seed).random((n, 6))
    D = W.Dots(n * 7, (.92, .84, .60), es, name)
    D.o.data.materials[0] = K.pbr("l_stm", (.93, .85, .62), 1., sss=.3)
    D.o.visible_shadow = False
    off = np.random.default_rng(seed + 1).normal(size=(n, 7, 3)) * .62

    def set_(t, k=1.):
        v = (q[:, 0] + (.10 + .07 * q[:, 1]) * t) % 1
        s = 1.35 * r * (.4 + 1.5 * v) * (.6 + .8 * q[:, 5])
        c = np.stack([lerp(*box_[0], q[:, 2]) + .25 * np.sin(1.1 * t + 9 * q[:, 4]) * v, lerp(*box_[1], q[:, 3]), .05 + h * v], -1)
        X = c[:, None] + off * s[:, None, None]
        R = (s * np.sin(PI * v) ** .6 * k)[:, None] * (.55 + .45 * np.random.default_rng(5).random((n, 7)))
        D.set(X.reshape(-1, 3), R.reshape(-1))
    return set_


def tub(loc=(0, 0, 0), s=1., wat=True):
    """The great copper pot with two handles, wide enough for Burghi."""
    E = K.empty("tub", loc)
    E.scale = (s,) * 3
    cu = K.pbr("l_cop", (.72, .27, .075), .22, metal=1., bump=.15, bscale=14)
    V.lathe("tub", [(0, .02), (.62, .02), (.78, .14), (.84, .40), (.84, .78), (.90, .84), (.90, .88), (.84, .88), (.79, .80), (.79, .30), (.70, .12), (0, .10)], cu, E, n=100)
    for q in (-1, 1):
        K.tube("tub", [(q * .84, -.16, .66), (q * 1.06, -.14, .72), (q * 1.06, .14, .72), (q * .84, .16, .66)], .035, cu, E)
        for y in (-.16, .16):
            ball(U.GOLD(), E, (q * .85, y, .66), .045)
    w = None
    if wat:
        x = np.linspace(-.80, .80, 60)
        X, Y = np.meshgrid(x, x)
        w = K.mesh("tbw", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(60, 60), K.pbr("l_tbw", (.02, .22, .16), .05, coat=1.), E)
        w["b"] = 0
    return E, w


def simmer(w, t, k=1., z=.70):
    x = np.linspace(-.80, .80, 60)
    X, Y = np.meshgrid(x, x)
    r = np.hypot(X, Y)
    Z = z + k * .018 * (np.sin(17 * X + 7 * t) * np.sin(15 * Y - 6 * t) + np.sin(26 * r - 9 * t) * .5)
    f = np.minimum(1, .795 / np.maximum(r, 1e-6))
    w.data.vertices.foreach_set("co", np.stack([X * f, Y * f, Z], -1).reshape(-1).astype("f"))
    w.data.update()


def s_day(S, T):
    """Come, the answer begins in the day: Ziad pulls a night-blue cloth off the picture like a sheet: behind it: blazing noon, the lake turquoise, the village bright."""
    oc = L.lake(1.1, "day33")
    sun(3.4)
    L.village(1., False)
    U.planks(1.8, 3.8, 3.6, z=.0)
    z = L.ziad((-.35, 2.8, 0), .1)
    L.key(.9, (0, 2.8, 1.4))
    c = K.mesh("sht", [(0, 0, 0)] * (50 * 34), OK.grid(50, 34), K.pbr("l_sht", (.006, .050, .046), .7), None)
    a, b = np.meshgrid(np.linspace(0, 1, 50), np.linspace(0, 1, 34))
    st = O.stars

    def anim(t, lt, u):
        oc.set(t, .04)
        k = ease(seg(lt, .25, 1.15))
        # the sheet: its left edge runs to the right, folds become narrow
        x0 = lerp(-2.2, 2.9, k)
        X = x0 + (3.4 - x0) * a
        Y = 1.55 + .16 * k * np.sin(26 * a + 5 * t) + .10 * np.sin(6 * a + 3 * t) * (1 - a)
        Z = -.3 + 3.6 * b - .9 * k * (1 - a) * b
        c.data.vertices.foreach_set("co", np.stack([X, Y, Z], -1).reshape(-1).astype("f"))
        c.data.update()
        h = max(0, 1 - seg(lt, 1.0, 1.5))
        zi(T, t, z, (lerp(.50, .58, h), -.30, lerp(1.10, 1.5, h), .1, .8), RR, 1, yaw=lerp(.05, .5, h), brows=.8, blink=lt - 1.6)
        dolly(u, (.3, -1.5, 1.35), (.0, -.75, 1.50), (.05, 3, 1.35), (.05, 3, 1.35), 21, (-.04, .04))
        return {}
    return anim


def s_bath(S, T):
    """This is a lake? This is a hot bath! Burghi lies in the shallow lake like in a tub: a towel on the head, a yellow duck, soap foam; steam all round him."""
    oc = L.lake(1.1, "day33")
    sun(3.0)
    st = steam(26, ((-1.8, 1.8), (3.3, 5.5)), 1.5, .07)
    b = P.burghi(cap=False, pillow=False)
    H_ = bpy.data.objects["b_head"]
    tw = K.empty("twl", (0, .02, .27), H_)
    m = K.pbr("l_twl", (.80, .42, .10), .95, bump=.8, bscale=40)
    for i in range(6):
        ring(m, tw, (.012 * math.sin(i * 2), .01 * math.cos(i * 2), .035 * i), .235 - .030 * i, .050, (.10 * math.sin(i * 1.7), .08 * math.cos(i), 0))
    d = K.empty("dck", (0, 0, 0))
    y = K.pbr("l_dck", (.95, .60, .03), .2, coat=1.)
    ball(y, d, (0, 0, .07), (.13, .10, .085))
    ball(y, d, (-.08, 0, .19), .070)
    ball(y, d, (.12, 0, .12), (.05, .05, .03), (0, -.6, 0))
    ball(mat("l_dbk", (.80, .20, .02), .3), d, (-.155, 0, .18), (.035, .03, .014))
    for q in (-1, 1):
        ball(O.INK(), d, (-.115, q * .050, .205), .012)
    q = random.Random(4)
    fo = [ball(U.CREAM(), None, (q.uniform(-.65, .65), 2.45 + q.uniform(-.35, .2), .02), q.uniform(.03, .085)) for _ in range(46)]
    L.key(.9, (0, 2.6, .8))

    def anim(t, lt, u):
        oc.set(t, .03)
        st(t)
        bu(T, t, lt, b, 0, 2.7, .1, z=-.42 + .02 * math.sin(2 * t), look=(.4, -.2), wide=1.1, brow=.8, tilt=.10 * math.sin(1.7 * t), arms=(2.0 + .15 * math.sin(3 * t), 1.6), blink=lt - 1.)
        d.location, d.rotation_euler = (.62 + .05 * math.sin(t), 2.2, .0 + .02 * math.sin(2.3 * t)), (0, .08 * math.sin(2.3 * t), .3 + .4 * math.sin(.8 * t))
        for i, o in enumerate(fo):
            o.location.z = .02 + .015 * math.sin(2 * t + i)
        dolly(u, (.45, .25, .95), (.10, .75, .95), (.05, 2.6, .55), (.08, 2.6, .60), 21, (.05, -.04))
        return {}
    return anim


def s_vapour(S, T):
    """The Sun heats the water all day: close over the water: the Sun's rays come down as gold threads; where they touch, the water simmers and lets go of soft vapour."""
    oc = L.lake(1.15, "day33")
    sun(3.0)
    st = steam(80, ((-3.2, 3.2), (3, 9)), 2.4, .085)
    su = ball(glow("l_su9", (1, .66, .14), 5.), None, (-3.4, 24, 10.2), 2.3)
    ra = L.Wind(lambda v, j: (lerp(-3.0, -2.6 + .235 * j, v), lerp(22, 3.4 + 2.8 * ((j * 7) % 5) / 5, v), lerp(9.6, .03, v)), n=24, m=60, col=(1, .72, .18), es=2.2, r=.022, sp=.35, name="ray")

    def anim(t, lt, u):
        oc.set(t, .035)
        st(t, 1.2)
        ra.set(t, 1.)
        su.scale = (2.3 * (1 + .03 * math.sin(3 * t)),) * 3
        dolly(u, (.9, -.6, .55), (-.2, .2, .95), (-.5, 8, 2.2), (-.6, 8, 2.6), 22, (-.05, .05))
        return {}
    return anim


def s_up(S, T):
    """It goes up as vapour: Ziad on the jetty follows one puff with the finger from the water to over his head; it turns into a small cloud on his fingertip."""
    oc = L.lake(1.1, "day33")
    sun(3.2)
    U.planks(1.8, 3.8, 3.2, z=.0)
    z = L.ziad((-.30, 2.8, 0), .2)
    st = steam(30, ((-3, 3), (4, 8)), 2.2, .07)
    L.key(.9, (0, 2.8, 1.4))
    e = K.empty("puf", (0, 0, 0))
    q = random.Random(2)
    m = K.pbr("l_puf", (.90, .84, .66), .95, sss=.3)
    for i in range(15):
        ball(m, e, (q.uniform(-.16, .16), q.uniform(-.08, .08), q.uniform(-.04, .08)), q.uniform(.05, .10))

    def anim(t, lt, u):
        oc.set(t, .035)
        st(t)
        k = ease(seg(u, .05, .75))
        h = l3((.52, -.42, .80), (.40, -.36, 1.62), k)
        zi(T, t, z, (*h, .2, .9), RR, 1, yaw=.30, pitch=lerp(.25, -.22, k), brows=.7, blink=lt - .9)
        a = .2
        e.location = (-.30 + h[0] * math.cos(a) - h[1] * math.sin(a), 2.8 + h[0] * math.sin(a) + h[1] * math.cos(a), h[2] + .13 + .02 * math.sin(3 * t))
        e.scale = (lerp(.25, 1., k),) * 3
        e.rotation_euler.z = .5 * t
        dolly(u, (.75, -.05, 1.15), (.30, .05, 1.50), (.02, 2.8, 1.10), (.02, 2.8, 1.55), 21, (.05, -.04))
        return {}
    return anim


def s_pot(S, T):
    """Like a pot without a lid! The lake as a great copper pot, stilt houses at its rim; Burghi as cook with a man-high wooden spoon stirs, and the lid floats away like a hat."""
    P.air("day33", 1.05)
    sun(3.0)
    box(O.WOOD(0), None, (0, 3.6, -.06), (9, 5, .12))
    E, w = tub((0, 3.3, 0), 1.0)
    for a in (.7, 1.25, 1.85, 2.4):
        h = L.house((.93 * math.cos(a), 3.3 + .93 * math.sin(a), .80), .26, 0, int(a * 3) % 3, lit=False, porch=False)
    st = steam(40, ((-.6, .6), (2.8, 3.9)), 1.7, .060)
    b = L.burghi()
    sp = K.empty("spo", (0, 0, 0))
    K.tube("spo", [(0, 0, -.55), (0, 0, 1.05)], .030, O.WOOD(1), sp)
    ball(O.WOOD(1), sp, (0, 0, -.68), (.13, .05, .18))
    li = K.empty("lid", (0, 0, 0))
    V.lathe("lid", [(.88, 0), (.86, .05), (.50, .16), (0, .20)], bpy.data.materials["l_cop"], li, n=80)
    ball(U.TERRA(), li, (0, 0, .25), .07)
    L.key(1.0, (0, 2.8, 1.1))

    def anim(t, lt, u):
        st(t, 1.2)
        simmer(w, t, 1.5)
        a = 2.6 * t
        bu(T, t, lt, b, -1.22, 2.75, .75, z=.18, look=(.7, .1), wide=1.1, brow=.6, tilt=.10 * math.sin(a), arms=(1.5, 2.0 + .10 * math.sin(a)), blink=lt - .9)
        c = np.array((.28 * math.cos(a), 3.2 + .28 * math.sin(a), .85))
        top = np.array((-.74, 2.50, 1.46))
        d = top - c
        sp.location = tuple(c + .35 * d / np.linalg.norm(d))
        sp.rotation_euler = Vector(tuple(d)).to_track_quat("Z", "Y").to_euler()
        k = ease(seg(u, .0, .9))
        li.location, li.rotation_euler = (lerp(.1, 1.7, k), 3.6, 1.05 + 1.5 * k + .05 * math.sin(4 * t)), (.3 * math.sin(3 * t) * k, .6 * k, 0)
        dolly(u, (.9, -.55, 1.75), (.15, -.35, 1.85), (-.15, 3.1, 1.0), (-.05, 3.1, 1.08), 21, (-.05, .05))
        return {}
    return anim


def windguy(s=1., n=60):
    """The sea wind as a guest: a big soft body of warm curls with a hat, a moustache and two buckets of vapour. set(t, x, y, k)."""
    E = K.empty("wng", (0, 0, 0))
    E.scale = (s,) * 3
    m = K.pbr("l_wng", (.86, .47, .10), .8, sss=.4, bump=.2, bscale=5, emit=(1, .42, .06), es=.10)
    for i in range(9):
        z = .20 + .155 * i
        r = .11 + .34 * (i / 8) ** .8
        K.tube("wng", [(r * math.cos(a) * 1.05, .75 * r * math.sin(a), z + .055 * a / PI) for a in np.linspace(0, 2 * PI * .97, 26)], .085, m, E, [.3] + [1] * 8 + [.3])
    he = K.empty("wnh", (0, 0, 1.62), E)
    ball(m, he, (0, 0, .10), (.40, .32, .33))
    e = H.Eyes(he, .13, .62, gap=.33, z=.0, brow=mat("l_wnb", (.16, .06, .015), .7))
    for y, *_ in e.e:
        y.location.z += .16
        y.location.y -= .30
    for q in (-1, 1):
        K.tube("wnm", [(0, -.33, .02), (q * .12, -.36, -.01), (q * .24, -.32, .03), (q * .30, -.27, .11)], .034, mat("l_wnb", (.16, .06, .015), .7), he, [1.2, 1.2, .9, .2])
    ho = K.empty("wno", (.03, .02, .36), he)
    ho.rotation_euler.y = .10
    st_ = K.pbr("l_str", (.72, .47, .13), .8, bump=1., bscale=40)
    V.lathe("wno", [(.50, .0), (.49, .02), (.24, .035), (.22, .19), (.15, .22), (0, .22)], st_, ho, n=80)
    ring(U.TEAL(), ho, (0, 0, .06), .232, .022)
    AR, BK = [], []
    for q in (-1, 1):
        AR.append(K.tube("wna", [(0, 0, 0)] * 6, .070, m, E, [1.1, 1, .9, .8, .8, .5]))
        k = K.empty("wbk", (0, 0, 0), E)
        V.lathe("wbk", [(0, 0), (.13, 0), (.18, .28), (.195, .29), (.17, .28), (.13, .03), (0, .03)], O.WOOD(1), k, n=50)
        ring(U.GOLD(), k, (0, 0, .20), .170, .012)
        K.tube("wbh", [(-.18, 0, .28), (-.10, 0, .44), (.10, 0, .44), (.18, 0, .28)], .010, U.IRON(), k)
        for i in range(8):
            ball(K.pbr("l_puf", (.90, .84, .66), .95, sss=.3), k, (.10 * math.cos(i * 2.4) * (i > 0), .10 * math.sin(i * 2.4) * (i > 0), .29 + .05 * (i % 3)), .075)
        BK.append((k, q))

    def set_(t, x, y, rot=0., walk=1., look=(0, 0), bow=0., up=0.):
        E.location = (x, y, .06 + .05 * abs(math.sin(4 * t)) * walk)
        E.rotation_euler = (bow, .07 * math.sin(4 * t) * walk, rot)
        he.rotation_euler = (.3 * bow, .06 * math.sin(2 * t), .1 * math.sin(1.3 * t))
        e.set(look, .85, t % 2.7 - 1.2, .5)
        for a, (k, q) in zip(AR, BK):
            sw = .10 * math.sin(4 * t + q) * walk
            h = np.array((q * (.62 + .05 * up), -.18 + sw, .62 + .55 * up * (q < 0)))
            s0 = np.array((q * .36, 0, 1.22))
            A.pts(a, [tuple(s0 + (h - s0) * i / 5 + np.array((q * .14, 0, 0)) * math.sin(PI * i / 5)) for i in range(6)])
            k.location, k.rotation_euler = tuple(h - np.array((0, 0, .44))), (0, .15 * math.sin(4 * t + q), 0)
    return set_


def s_wind(S, T):
    """And the sea wind comes in: along the water from the open sea: warm streams run low over the waves between the houses towards us; curtains and nets blow in."""
    oc = L.lake(1.1, "day33")
    sun(3.2)
    L.village(1., False)
    wi = L.Wind(lambda v, j: (lerp(-9 + 1.2 * (j % 7), -3 + .30 * j, v) + .5 * math.sin(9 * v + j), lerp(44, 1.0, v), .35 + .12 * (j % 9) + .22 * math.sin(7 * v + 1.7 * j)), n=30, m=60, col=(1, .74, .28), es=.9, r=.055, sp=.42, name="sea")

    def anim(t, lt, u):
        oc.set(1.5 * t, .07)
        wi.set(t, 1.)
        dolly(u, (1.1, -1.6, 1.0), (-.6, -1.2, 1.9), (.2, 9, 1.0), (-.2, 9, 1.2), 21, (.06, -.05))
        return {}
    return anim


def s_loaded(S, T):
    """Loaded with vapour: the wind as a guest: a big curly body with a straw hat and moustache walks over the water with two buckets full of clouds."""
    oc = L.lake(1.1, "day33")
    sun(3.2)
    L.house((2.7, 7.5, 0), .9, -.3, 1, lit=False)
    wg = windguy(.95)
    wi = L.Wind(lambda v, j: (lerp(-7, 4, v), 4.2 + .25 * j, .3 + .11 * j + .15 * math.sin(8 * v + j)), n=14, m=50, col=(1, .74, .28), es=.7, r=.035, sp=.35, name="sea")
    L.key(.9, (0, 3.2, 1.3))

    def anim(t, lt, u):
        oc.set(1.4 * t, .05)
        wi.set(t)
        wg(t, lerp(-1.7, .15, u), 3.4, .35, 1., (.4, 0))
        dolly(u, (-.7, -1.2, 1.15), (.25, -.6, 1.30), (-.8, 3.4, 1.15), (.12, 3.4, 1.22), 21, (-.05, .04))
        return {}
    return anim


def s_welcome(S, T):
    """Welcome, come in! have you got water? Burghi at a garden door on the jetty bows like a hotel porter; the wind wipes its feet on the mat and lifts the bucket: splash of cloud on Burghi."""
    oc = L.lake(1.1, "day33")
    sun(3.2)
    U.planks(1.6, 4.4, 4.6, z=.0)
    wg = windguy(.86)
    b = L.burghi()
    mt = box(K.pbr("l_mat", (.30, .14, .035), .95, bump=1.4, bscale=50), None, (.72, 2.9, .025), (.95, .60, .03))
    for x in (-.02, 1.46):
        cyl(O.WOOD(1), None, (x, 3.5, 1.15), .05, 2.3)
    K.tube("arc", [(-.02, 3.5, 2.3), (.30, 3.5, 2.62), (.72, 3.5, 2.74), (1.14, 3.5, 2.62), (1.46, 3.5, 2.3)], .045, O.WOOD(1))
    q = random.Random(4)
    for i in range(44):
        a = q.uniform(0, PI)
        ball(mat("l_gar%d" % (i % 3), ((.05, .20, .04), (.10, .26, .04), (.80, .42, .04))[i % 3], .6), None, (.72 + .76 * math.cos(a) + q.uniform(-.05, .05), 3.46 + q.uniform(-.06, .06), 2.30 + .44 * math.sin(a) + q.uniform(-.05, .05)), (.065, .03, .05), (q.uniform(-1, 1), q.uniform(-1, 1), 0))
    L.key(1., (.2, 3, 1.3))

    def anim(t, lt, u):
        oc.set(1.4 * t, .05)
        k = seg(u, .55, .72)
        wg(t, lerp(1.15, .74, ease(seg(u, 0, .25))), 2.95, -.45, 1. if u < .5 else .25, (-.7, -.2), .05, ease(k))
        bw = math.sin(PI * seg(u, .08, .38))
        bu(T, t, lt, b, -.78, 2.65, .55, z=.02, look=(.7, .4 - .6 * bw), wide=1.1, brow=.8, nod=.50 * bw, tilt=.06, arms=(lerp(1.2, 2.2, bw), 1.4 + .3 * math.sin(3 * t)), blink=lt - 1.2)
        dolly(u, (-.35, -1.15, 1.35), (.12, -.75, 1.35), (.0, 3, 1.22), (.02, 3, 1.25), 21, (.05, -.04))
        return {}
    return anim


def doorway(par=None):
    """A single red-brown door in its frame, free on the water, half open. Returns (E, leaf)."""
    E = K.empty("dor", (0, 0, 0), par)
    for x in (-.56, .56):
        box(O.WOOD(0), E, (x, 0, 1.10), (.12, .16, 2.3), bevel=.015)
    box(O.WOOD(0), E, (0, 0, 2.28), (1.34, .18, .14), bevel=.015)
    f = K.empty("lef", (-.50, 0, 0), E)
    m = K.pbr("l_dor", (.26, .055, .016), .5, coat=.4, bump=.4, bscale=12)
    box(m, f, (.50, 0, 1.10), (.98, .06, 2.18), bevel=.01)
    for z in (.62, 1.58):
        for x in (.28, .72):
            box(mat("l_dor2", (.36, .090, .028), .5), f, (x, -.034, z), (.34, .02, .78), bevel=.012)
    ball(U.GOLD(), f, (.88, -.075, 1.06), .045)
    return E, f


def s_door(S, T):
    """The surprise: this place has only one door: from above: the lake in a ring of mountains, and in its only gap stands one small door; the wind goes in through it."""
    oc = L.ridgeland("day33", 1.05, .55, (0, 13), n=(200, 170))
    sun(3.4, (.6, -.7, 0))
    E, f = doorway()
    E.location, E.scale = (0, 9.0, .05), (1.25,) * 3
    wi = L.Wind(lambda v, j: (lerp(.10 * (j - 9), .055 * (j - 9), min(1, v / .45)) * (1 if v < .5 else 1 + 9 * (v - .5)), lerp(1.5, 15.0, v), .35 + .13 * (j % 8) + (.15 * math.sin(8 * v + j))), n=18, m=60, col=(1, .74, .26), es=1.2, r=.035, sp=.34, name="sea")

    def anim(t, lt, u):
        oc.set(t, .02)
        wi.set(t)
        f.rotation_euler.z = -1.45 * ease(seg(lt, .1, .9)) + .06 * math.sin(4 * t)
        dolly(u, (.2, -1.6, 6.8), (-.6, .8, 3.4), (0, 11, .4), (0, 11, 1.2), 23, (-.04, .03))
        return {}
    return anim


def s_trap(S, T):
    """One door? This is a trap! Burghi inside on the threshold: the door falls shut behind him by itself: bang; he turns round; mountain teeth all round."""
    oc = L.ridgeland("day33", .8, .42, (0, 9.5), n=(200, 170))
    sun(2.4, (.6, -.7, 0))
    U.planks(1.7, 4.0, 3.0, z=.0)
    E, f = doorway()
    E.location, E.scale = (.38, 3.1, .02), (.95,) * 3
    b = L.burghi()
    L.key(1., (0, 2.8, 1.2))

    def anim(t, lt, u):
        oc.set(t, .02)
        k = seg(lt, .45, .70) ** 2
        f.rotation_euler.z = -1.35 * (1 - k) + .04 * math.exp(-6 * max(0, lt - .7)) * math.sin(40 * lt) * (k >= 1)
        j = math.exp(-4 * max(0, lt - .70)) * abs(math.sin(9 * (lt - .7))) if lt > .7 else 0
        bu(T, t, lt, b, -.48, 2.55, lerp(1.5, -.05, ease(seg(lt, .75, 1.1))), z=.02 + .20 * j, look=(.6 * math.sin(4 * t), .4), wide=lerp(.9, 1.4, k), brow=.9 * k, tilt=.05, arms=(lerp(.8, 2.4, k), lerp(.8, 2.3, k)), blink=9)
        dolly(u, (-.55, -.4, 1.05), (.05, -.1, 1.15), (-.05, 2.9, 1.15), (.0, 2.9, 1.25), 20, (-.06, .05))
        return {}
    return anim


def s_mount(S, T):
    """Yes, a trap of mountains: the afternoon turns gold; the camera climbs from the lake to the snowy wall and along it; Ziad as a small figure in a canoe under it."""
    oc = L.ridgeland("dsk33", 1.1, .8, (0, 17), n=(240, 210))
    sun(2.6, (1.0, -.9, 0))
    c = L.canoe(.42, 1, False)
    z = L.ziad((0, 0, 0), 0)
    z.scale = (.42,) * 3

    def anim(t, lt, u):
        oc.set(t, .02)
        x = lerp(-.7, .1, u)
        c.location, c.rotation_euler = (x, 6.0, .03), (.03 * math.sin(1.3 * t), .03 * math.sin(t), .1)
        z.location = (x - .1, 6.0, .06)
        zi(T, t, z, RL, RR, 1, yaw=-.5, pitch=-.15, blink=lt - 1.)
        dolly(u, (.3, 2.6, .85), (-.4, 2.0, 1.5), (0, 9, 1.4), (0, 15, 3.6), 22, (-.05, .03))
        return {}
    return anim
