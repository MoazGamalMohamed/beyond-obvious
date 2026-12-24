"""FILM 32, scene 12: a meat ball in the soup.

Lines: 0 B what are you saying, Ziad?! | 1 Z some scientists say: everything mixes with time | 2 B like sugar in tea? | 3 Z yes. and perhaps these are remains of the Earth itself, from when it was small | 4 B I object! the meat ball does not dissolve in my soup! | 5 Z this is what the computer saw! heavy pieces of Theia sank to the bottom | 6 B and they did not dissolve? | 7 Z they did not! because the lower half of the Earth was colder | 8 B so I won! with a meat ball!"""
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
SOURCES = [(1, 1, "National Geographic"), (3, 3, "National Geographic"), (5, 5, "Caltech"), (7, 7, "Caltech")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_what)), dict(t0=w(1) - .3, f=live(s_mix)), dict(t0=w(2) - .3, f=live(s_sugar)), dict(t0=w(3) - .3, f=live(s_young)),
            dict(t0=w(4) - .3, f=live(s_object)), dict(t0=w(5) - .3, f=live(s_model)), dict(t0=g(5, .55), f=live(s_sink)), dict(t0=w(6) - .3, f=live(s_ball)),
            dict(t0=w(7) - .3, f=live(s_cold)), dict(t0=w(8) - .3, f=live(s_won))]


def key(tgt=(0, 2, 1), k=1.):
    K.light("AREA", (-2.3, -1.7, 2.8), 75 * k, (1, .84, .58), 1.2, tgt).visible_glossy = False


def cup(r=1., h=1.6, loc=(0, 3, 0), g=True):
    """A big tea glass: a glass wall with a gold rim."""
    E = K.empty("glz", loc)
    V.lathe("glz", [(0, 0), (.72 * r, 0), (.78 * r, .06), (.70 * r, .42 * h), (.86 * r, .75 * h), (1.0 * r, h), (.97 * r, h), (.83 * r, .75 * h), (.67 * r, .42 * h), (.72 * r, .08), (0, .06)], K.pbr("t_gls", (.60, .80, .74), .02, alpha=.14, coat=1.), E, n=90)
    ring(U.GOLD(), E, (0, 0, h), .985 * r, .018)
    return E


def s_what(S, T):
    """What are you saying: Burghi bends into the picture from the side, very near; the Moon hides behind him; the lantern swings; Ziad lifts both hands."""
    g = H.Giant(9.0, 1.)
    g.light(.5)
    z = H.ziad((.62, 2.5, .02), -.45)
    b = H.burghi()
    m = H.Moon(.22)
    key((0, 2, 1), 1.3)

    def anim(t, lt, u):
        g.set(t, .7)
        k = ease(seg(u, 0, .18))
        bu(T, t, lt, b, lerp(-1.4, -.45, k), 1.75, .75, z=.02 + .05 * abs(math.sin(9 * t)) * (1 - seg(u, .6, .8)), look=(.8, .1), wide=1.2, brow=-1, tilt=.12 * math.sin(6 * t), nod=.05, arms=(1.9 + .3 * math.sin(8 * t), 2.2), blink=lt - .9)
        m.set(t, (-1.02, 2.2, .24), (.7, .3), 1.1, lt - 1.2, .9, .12)
        zi(T, t, z, (.44, -.34, 1.18, .1, .9), (-.44, -.34, 1.18, .1, .9), 1, yaw=-.35, pitch=.06, brows=.9, blink=lt - .7)
        dolly(u, (.25, -1.45, 1.2), (-.12, -1.25, 1.1), (.05, 2.1, .92), (.05, 2.1, .95), 21, (-.05, .05))
        return {}
    return anim


def s_mix(S, T):
    """Everything mixes with time: a big round jar seen from above: rust brown and honey paint, a giant wooden spoon turns: bands get thinner and thinner until all is one colour; Ziad's hands... Ziad at the rim."""
    P.air("gld32", 1.)
    U.planks(-4, 12, 8)
    n = 210
    a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(.0, 1, 120))
    X, Y = 1.45 * r * np.cos(a), 1.45 * r * np.sin(a)
    o = K.mesh("pnt", np.stack([X, 3.0 + Y, 0 * X + .62 - .10 * np.exp(-(r / .3) ** 2)], -1).reshape(-1, 3), OK.grid(n, 120), H.CE.vcol("t_pnt", .18, .15, 3, 1.), None)
    V.lathe("jar", [(0, 0), (1.35, 0), (1.55, .15), (1.60, .60), (1.60, .74), (1.50, .74), (1.50, .15), (0, .1)], H.COPPER(), None, n=120).location = (0, 3.0, 0)
    sp = P.spoon((0, 0, 0), (0, 0, 0), None, 2.2)
    z = H.ziad((-2.1, 3.5, 0), 1.2)
    K.light("AREA", (-2.2, -.6, 4.2), 210, (1, .84, .58), 1.4, (0, 3, .6)).visible_glossy = False
    c1, c2 = np.array((.115, .028, .012)), np.array((.86, .40, .045))

    def anim(t, lt, u):
        w = 26 * u ** 1.3
        ph = a - w / (.35 + 1.6 * r)
        f = np.tanh(2.6 * np.sin(2 * ph + 1.2 * np.sin(3 * r * 2)))
        mx = seg(u, .45, .95)
        f = f * (1 - mx)
        k = (.5 + .5 * f)[..., None]
        H.CE.paint(o, np.clip(c1 * (1 - k) + c2 * k, .003, 1).reshape(-1, 3))
        g = w * .30
        sp.location = (.75 * math.cos(g), 3 + .75 * math.sin(g), 1.45)
        sp.rotation_euler = (-.35 * math.sin(g), .35 * math.cos(g), g)
        zi(T, t, z, (.44, -.42, 1.12, .1, .7), RR, 1, yaw=.55, pitch=.25, brows=.3, blink=lt - 1.)
        dolly(u, (.6, -.9, 4.3), (-.3, -.6, 3.7), (0, 2.9, .5), (0, 2.9, .5), 22, (.08, -.08))
        return {}
    return anim


def s_sugar(S, T):
    """Like sugar in tea? a glass of honey tea as big as a barrel, a sugar cube falls in, sinks, threads run from it, it crumbles, gone; Burghi's nose at the glass on the other side, enlarged."""
    c = U.Cafe("window", .9)
    cup(.62, 1.15, (.32, 1.9, .10))
    box(O.WOOD(1), None, (.2, 1.95, .05), (2.6, 1.0, .1))
    V.lathe("tea", [(0, .02), (.44, .02), (.42, .47), (.50, .84), (.545, .95), (0, .95)], K.pbr("t_tea", (.40, .10, .004), .04, alpha=.60, coat=1.), None, n=80).location = (.32, 1.9, .16)
    cb = box(mat("t_sug", (.90, .84, .70), .8, bump=.8, bscale=60), None, (0, 0, 0), (.17, .17, .17), bevel=.015)
    D = W.Dots(260, (1, .92, .72), .9, "sug")
    q = np.random.default_rng(2).random((260, 4))
    b = H.burghi()
    key((.2, 1.9, .8), 1.3)

    def anim(t, lt, u):
        c.set(t)
        f = seg(u, .02, .16)
        s = seg(u, .16, .34)
        z = lerp(2.4, 1.10, f * f) if s <= 0 else lerp(1.10, .32, s)
        d = seg(u, .30, .85)
        cb.location, cb.rotation_euler = (.32, 1.86, z), (.6 + 2 * s, 1.2 * s + .5, .3)
        cb.scale = tuple(.085 * max(.001, 1 - d) ** .6 for _ in range(3))
        a = seg(u, .20, .30) * np.clip(1.7 * u - .25 - .5 * q[:, 0], 0, 1)
        g = 6.28 * q[:, 1] + 2.4 * t * (.4 + q[:, 2])
        r = .36 * np.sqrt(q[:, 2]) * a
        D.set(np.stack([.32 + r * np.cos(g), 1.88 + r * np.sin(g), .30 + .70 * q[:, 3] * a], -1), .012 * np.sin(PI * np.clip(a, 0, 1)) * (a > 0))
        bu(T, t, lt, b, -.52, 2.05, .55, look=(.8, -.1), wide=1.1, brow=.4, tilt=.08, nod=.06, arms=(1.2, 1.9 - .5 * f), blink=lt - 1.)
        dolly(u, (.55, -1.1, 1.05), (.10, -.95, .95), (.05, 1.9, .85), (.08, 1.9, .82), 22, (-.05, .05))
        return {}
    return anim


def s_young(S, T):
    """Remains of the Earth itself, from when it was small: a baby Earth in glowing swaddling, with a pacifier of rock, on a rocking stone; it burps out two dark crumbs that sink to its feet."""
    P.air("spc32", .9)
    O.stars(500, big=2.4)(0)
    e = H.Planet(.95, "earth", face=1.15)
    V.lathe("crd", [(0, -.25), (.8, -.20), (1.15, .05), (1.25, .42), (1.18, .42), (1.05, .10), (.7, -.08), (0, -.12)], O.WOOD(1), None, n=90).location = (0, 0, -50)
    C = bpy.data.objects[-1] if False else [o for o in bpy.data.objects if o.name.startswith("crd")][0]
    rk = [K.tube("rck", [(1.0 * math.sin(a), y, .95 - 1.25 * math.cos(a)) for a in np.linspace(-.75, .75, 13)], .05, O.WOOD(1)) for y in (-.45, .45)]
    pc = K.empty("pcf", (0, 0, 0))
    ball(U.SAFF(), pc, s=(.17, .05, .12))
    ring(U.TERRA(), pc, (0, -.06, -.08), .085, .018, (PI / 2, 0, 0))
    B = H.Bits(26, K.pbr("t_thm", (.12, .040, .018), .85, bump=1.2, bscale=4, col2=(.20, .065, .025), cscale=1.5), "rock", seed=6)
    q = np.random.default_rng(4).random((26, 4))
    z = H.ziad((-1.75, 3.4, -.30), .75)
    ball(K.pbr("t_ast", (.25, .17, .10), .9, bump=1.2, bscale=6, col2=(.12, .085, .055), cscale=2.4), None, (-1.75, 3.4, -.75), (.7, .6, .47))
    K.light("AREA", (-2.4, -1.4, 3.4), 170, (1, .84, .60), 1.4, (0, 4, 1)).visible_glossy = False

    def anim(t, lt, u):
        a = .16 * math.sin(2.2 * t)
        P0 = np.array((.55, 4.2, .15))
        C.location, C.rotation_euler = tuple(P0 + (a * .8, 0, .25)), (0, a, 0)
        for o in rk:
            o.location, o.rotation_euler = tuple(P0 + (a * .8, 0, -.25)), (0, a, 0)
        bp = math.exp(-((u - .55) / .04) ** 2)
        e.set(t, tuple(P0 + (a * 1.1, 0, 1.0)), 0, (.2 * math.sin(2 * t), -.1), 1.15 + .2 * bp, lt - 1.2, tilt=a, sq=-.08 * bp)
        pc.location = tuple(P0 + (a * 1.1, -.98 - .5 * bp, .72 + .25 * bp))
        pc.rotation_euler = (0, a, 0)
        k = np.clip((u - .55) * 5 - .3 * q[:, 0], 0, 1)
        sd = np.where(np.arange(26) % 2, 1, -1)
        B.set(P0 + np.stack([a + sd * (.25 + .75 * k) * (.8 + .3 * q[:, 1]), -1.15 - .25 * q[:, 2], .72 + .5 * k - 1.15 * k ** 2 + .1 * q[:, 3]], -1), .085 * (.5 + q[:, 3]) * (k > 0), 4 * k)
        zi(T, t, z, (.46, -.34, 1.18, .1, .8), RR, 1, yaw=.65, pitch=.02, brows=.8, blink=lt - .9)
        dolly(u, (.75, -1.8, 1.7), (-.15, -1.55, 1.25), (-.10, 4, 1.0), (-.05, 4, 1.0), 21, (.06, -.05))
        return {}
    return anim


def s_object(S, T):
    """I object! Burghi as a lawyer behind a high desk, a white... cream curly wig of noodles on his helmet, bangs with a soup ladle on the desk; before him a plate with one meat ball under a lamp."""
    c = U.Cafe("stage", .8)
    b = H.burghi()
    box(O.WOOD(1), None, (0, 1.85, .38), (1.7, .55, .76), bevel=.02)
    box(O.WOOD(2), None, (0, 1.80, .78), (1.9, .70, .06), bevel=.015)
    OK.plate(None, (.42, 1.72, .81), .9)
    ball(K.pbr("t_mbl", (.26, .095, .030), .7, bump=1.4, bscale=14, col2=(.13, .045, .018), cscale=4, coat=.4), None, (.42, 1.72, .93), .12)
    W_ = K.empty("wig", (0, 0, 0))
    nm = mat("t_noo", (.88, .70, .36), .55, coat=.4)
    for s in (-1, 1):
        for j in range(5):
            ring(nm, W_, (s * (.30 + .02 * (j % 2)), 0, -.02 - .115 * j), .055, .028, (PI / 2, 0, 0))
            ring(nm, W_, (s * (.30 + .02 * (j % 2)), .06, -.02 - .115 * j), .055, .028, (PI / 2, 0, 0))
    for j in range(7):
        ring(nm, W_, (-.27 + .09 * j, -.02, .10 + .05 * math.cos(1.2 * (j - 3) / 3)), .05, .026, (PI / 2, 0, 0))
    ld = K.empty("ldl", (0, 0, 0))
    K.tube("ldl", [(0, 0, 0), (-.02, 0, .24), (-.04, .0, .46)], .018, O.WOOD(1), ld)
    ball(H.COPPER(), ld, (0, 0, -.02), (.085, .085, .06))
    l = K.light("SPOT", (.42, 1.2, 2.5), 120, (1, .80, .48), .1, (.42, 1.72, .9), None, 26)
    l.visible_glossy = False
    m = H.Moon(.20)

    def anim(t, lt, u):
        c.set(t)
        w = 1 - abs(math.sin(6.2 * t)) ** .7
        hit = math.exp(-8 * ((6.2 * t / PI) % 1))
        bu(T, t, lt, b, -.28, 2.35, .15, z=.30, look=(.35, -.2), wide=1.1, brow=-1, tilt=.05 * math.sin(6 * t), nod=.10 * hit, arms=(1.4, 1.5 + .8 * (1 - w)), blink=lt - .8)
        W_.location, W_.rotation_euler = (-.28, 2.18, 1.50 - .02 * hit), (.05 * hit, .05 * math.sin(6 * t), .15)
        ld.location, ld.rotation_euler = (.12, 1.95, .90 + .34 * (1 - w)), (.5 - .5 * (1 - w), .3, 0)
        m.set(t, (.98, 1.75, .22), (-.6, .8), 1.15, lt - 1., .1, .25)
        dolly(u, (.60, -1.45, 1.35), (.05, -1.20, 1.45), (.05, 2.0, 1.12), (.02, 2.0, 1.16), 21, (.05, -.05))
        return {}
    return anim


def s_model(S, T):
    """What the computer saw: a wall of warm brass tubes as a computer; in its round glass a small Earth is hit: orange and dark grains swirl and settle; Ziad turns a crank."""
    P.air("gld32", .8)
    U.planks(-3, 9, 7)
    fr = K.pbr("t_cmp", (.10, .055, .025), .5, coat=.4)
    box(fr, None, (.35, 3.6, 1.3), (3.7, .6, 2.6), bevel=.04)
    ring(U.GOLD(), None, (.35, 3.26, 1.42), .98, .055, (PI / 2, 0, 0))
    cyl(K.pbr("t_scr", (.030, .040, .022), .4), None, (.35, 3.28, 1.42), .97, .04, (PI / 2, 0, 0))
    q0 = random.Random(3)
    TB = []
    for i in range(24):
        x, zz = (-1.32 + .19 * (i % 3), 2.40 - .30 * (i // 3)) if i < 12 else (1.66 + .19 * (i % 3), 2.40 - .30 * ((i - 12) // 3))
        g = glow("t_tb%d" % (i % 4), (1, .48, .06), .7)
        TB.append((ball(g, None, (x, 3.22, zz), (.045, .045, .08)), q0.uniform(0, 6)))
        cyl(U.GOLD(), None, (x, 3.24, zz - .10), .045, .06)
    n = 1500
    q = np.random.default_rng(1)
    a, r = 6.28 * q.random(n), np.sqrt(q.random(n))
    th = np.arange(n) < 300
    DA = W.Dots(n, (1, .48, .04), .55, "ma")
    DB = W.Dots(300, (.50, .06, .004), .30, "mb")
    z = H.ziad((-1.75, 2.2, 0), .8)
    CK = K.empty("crk", (-1.15, 3.15, .85))
    cyl(U.GOLD(), CK, (0, 0, 0), .07, .12, (PI / 2, 0, 0))
    K.tube("crk", [(0, -.06, 0), (.22, -.06, 0), (.22, -.22, 0)], .022, U.IRON(), CK)
    K.light("AREA", (-2.2, -1.5, 3.0), 120, (1, .84, .58), 1.3, (0, 2.9, 1.2)).visible_glossy = False
    s2, p2 = q.random((n, 2)), q.random(n)

    def anim(t, lt, u):
        CK.rotation_euler.y = 3.2 * t
        for o, w in TB:
            o.scale = (.045, .045, .08 * (.85 + .15 * math.sin(9 * t + w)))
        k = ease(seg(u, .08, .30))
        m_ = ease(seg(u, .30, .75))
        sw = a + 3.2 * m_ * (1.25 - r)
        R = .56 * r * (1 + .25 * math.exp(-((u - .32) / .05) ** 2) * np.sin(3 * a))
        X, Z_ = R * np.cos(sw), R * np.sin(sw)
        i = ~th
        Pm = np.stack([.35 + X, 3.22 - .02 * p2, 1.42 + Z_], -1)
        S_ = np.where(i, .013, .0)
        DA.set(Pm, S_)
        rb = .20 * r[th]
        x0, z0 = lerp(-.75, -.35, k) + rb * np.cos(a[th]), lerp(.60, .30, k) + rb * np.sin(a[th])
        sd = np.where(p2[th] > .42, 1, -1)
        a1 = np.where(sd > 0, 0, PI) + (s2[th, 0] - .5) * 1.15
        r1 = .25 + .15 * s2[th, 1]
        g = np.clip(1.5 * m_ - .5 * s2[th, 0], 0, 1)
        x1, z1 = r1 * np.cos(a1), r1 * np.sin(a1)
        wv = .20 * np.sin(PI * g) * np.sin(9 * s2[th, 1] + 4 * g)
        DB.set(np.stack([.35 + x0 * (1 - g) + x1 * g + wv, 3.19 - .02 * p2[th], 1.42 + z0 * (1 - g) + z1 * g + wv], -1), .017)
        zi(T, t, z, (.62, -.40, .92 + .10 * math.sin(3.2 * t), .1, .2), RR, 1, yaw=.75, pitch=.02, brows=.7, blink=lt - 1.)
        dolly(u, (-.65, -1.6, 1.25), (.10, -1.05, 1.40), (-.15, 3, 1.25), (.05, 3, 1.35), 22, (-.05, .05))
        return {}
    return anim


def s_sink(S, T):
    """Heavy pieces of Theia sank to the bottom: we are inside the honey mantle: dark lumps big as houses come down slowly like in syrup, leave strings behind, land softly on the golden floor and close up; the pot dodges them."""
    oc = H.goldsea((-3, 40), -.9, .7)
    n, k = 160, 80
    x, z_ = np.meshgrid(np.linspace(-11, 11, n), np.linspace(-1.5, 15, k))
    K.mesh("bck", np.stack([x, 15 + .8 * CO.noise(.5 * x, .5 * z_, 3) - .06 * x ** 2, z_], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("t_hon", (.42, .15, .020), .6, coat=.4, bump=.6, bscale=2, col2=(.60, .27, .040), cscale=.7), None)
    tm = K.pbr("t_thm", (.12, .040, .018), .85, bump=1.2, bscale=4, col2=(.20, .065, .025), cscale=1.5)
    q = random.Random(5)
    L = []
    for i in range(9):
        e = K.empty("lmp", (0, 0, 0))
        s = q.uniform(.45, 1.05)
        o = K.prim("ico_sphere", "lmp", tm, e, subdivisions=5, radius=s)
        for v in o.data.vertices:
            f = 1 + .10 * math.sin(4 * v.co.x / s + i) + .08 * math.sin(5 * v.co.z / s + 3 * v.co.y / s + i)
            v.co = v.co * f
        tl = [K.tube("tl", [(.3 * s * a, 0, .7 * s), (.24 * s * a, 0, 1.6 * s), (.05 * s * a, 0, 3.0 * s)], .16 * s, tm, e, [1.2, .5, .05]) for a in (-1, .3, 1.2)]
        L.append((e, tl, (-4.6 + 1.15 * i) * .95, q.uniform(6.2, 11), q.uniform(-.1, .5), s))
    p = H.Pod(.42)
    K.light("AREA", (-3.4, 1., 5.6), 420, (1, .84, .58), 2., (0, 8, 1)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(.4 * t, .3)
        for e, tl, x, y, d, s in L:
            k = seg(u, d * .5, d * .5 + .72)
            zz = lerp(6.6, -.75 + .45 * s, 1 - (1 - k) ** 1.5)
            ld = seg(k, .82, 1)
            e.location = (x + .12 * math.sin(t + x), y, zz)
            e.scale = (1 + .55 * ld, 1 + .3 * ld, 1 - .42 * ld)
            for o in tl:
                o.scale = (1, 1, max(.02, 1 - 1.0 * ld))
        p.set(t, (lerp(-1.2, 1.1, ease(u)) + .3 * math.sin(3 * t), 5.0, lerp(2.7, 1.3, u)), 8, (0, .22 * math.cos(3 * t)), .6)
        dolly(u, (-1.0, -1.8, 1.4), (.7, -1.4, 2.0), (0, 7, 2.1), (0, 7, 1.6), 21, (-.06, .06))
        return {}
    return anim


def s_ball(S, T):
    """They did not dissolve? Burghi fishes with a ladle in his steaming pot, lifts the meat ball out, whole, shining; holds it right next to the camera."""
    c = U.Cafe("stage", .9)
    b = H.burghi()
    V.lathe("cpt", [(0, 0), (.44, .0), (.52, .08), (.54, .46), (.57, .47), (.57, .49), (.52, .49), (.50, .10), (0, .06)], H.COPPER(), None, n=90).location = (.35, 1.95, .55)
    box(O.WOOD(1), None, (.35, 1.95, .27), (1.1, .8, .54), bevel=.02)
    sm = K.pbr("t_sup", (.62, .20, .020), .1, coat=1., bump=.3, bscale=6, col2=(.80, .36, .05), cscale=2)
    cyl(sm, None, (.35, 1.95, .95), .50, .02)
    ld = K.empty("ldl", (0, 0, 0))
    K.tube("ldl", [(-.10, 0, .02), (-.16, .1, .3), (-.42, .25, .52)], .02, O.WOOD(1), ld)
    V.lathe("ldb", [(0, -.09), (.08, -.07), (.135, .0), (.14, .02), (.12, .01), (.07, -.055), (0, -.07)], H.COPPER(), ld, n=60)
    mb = ball(K.pbr("t_mbl", (.26, .095, .030), .7, bump=1.4, bscale=14, col2=(.13, .045, .018), cscale=4, coat=.4), ld, (0, 0, .045), .105)
    ST = W.Dots(70, (.92, .78, .54), .35, "stm")
    q = np.random.default_rng(7).random((70, 3))
    D = W.Dots(40, (.90, .36, .04), .5, "drp")
    q2 = np.random.default_rng(8).random((40, 3))
    key((.1, 1.9, 1), 1.1)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .15, .5))
        P_ = np.array((lerp(.35, .18, k), lerp(1.85, .75, k), lerp(.88, 1.20, k)))
        ld.location, ld.rotation_euler = tuple(P_), (0, .04 * math.sin(4 * t), .25)
        a = (q[:, 0] + .5 * t) % 1
        ST.set(np.stack([.35 + .7 * (q[:, 1] - .5) * (1 + .4 * a), 1.95 + .5 * (q[:, 2] - .5), 1.0 + .9 * a], -1), .020 * a * (1 - a) * 3)
        a = (q2[:, 0] + 1.2 * t) % 1
        D.set(np.stack([P_[0] + .13 * (q2[:, 1] - .5), P_[1] + .1 * (q2[:, 2] - .5), P_[2] - .10 - .7 * a * a], -1), .010 * seg(u, .15, .25) * (1 - .8 * seg(u, .6, .9)))
        bu(T, t, lt, b, -.42, 2.1, .3, look=(.4 + .2 * k, -.4 + .5 * k), wide=1.1, brow=.9, tilt=-.08 * k, arms=(1.3, 1.6 + .2 * k), blink=lt - 1.)
        dolly(u, (.45, -1.25, 1.35), (.05, -1.0, 1.25), (.0, 1.9, 1.05), (.02, 1.9, 1.12), 22, (-.05, .04))
        return {}
    return anim


def s_cold(S, T):
    """The lower half was colder: the Earth as a two-storey house cut open: upstairs a glowing melted room where butter mountains flow, downstairs a cool stone cellar where the dark lump sleeps unharmed with a scarf; Ziad on the ladder between them."""
    H.under((.026, .016, .008))
    K.light("AREA", (-2.4, -1.9, 2.4), 90, (1, .84, .58), 1.3, (0, 3, 1.2)).visible_glossy = False
    st = H.GREENROCK()
    for z0, m_ in ((0, st), (1.62, K.pbr("t_hotw", (.40, .105, .012), .7, bump=1., bscale=3, col2=(.66, .24, .028), cscale=1., emit=(1, .24, .012), es=.12))):
        box(m_, None, (0, 4.4, z0 + .80), (5.0, .2, 1.6), bevel=.03)
        for s in (-1, 1):
            box(m_, None, (s * 2.5, 3.4, z0 + .80), (.2, 2.2, 1.6), bevel=.03)
    box(O.WOOD(1), None, (0, 3.4, -.05), (5.2, 2.2, .1))
    for a, b in ((-2.5, -1.35), (-.55, 2.5)):
        box(H.GARNET(), None, ((a + b) / 2, 3.4, 1.62), (b - a, 2.2, .14), bevel=.02)
    K.mesh("rof", [(-2.8, 2.2, 3.2), (2.8, 2.2, 3.2), (0, 2.2, 4.2), (-2.8, 4.6, 3.2), (2.8, 4.6, 3.2), (0, 4.6, 4.2)], [(0, 1, 4, 3), (0, 3, 5, 2), (1, 2, 5, 4)], U.TERRA(), None, smooth=False)
    for s in (-1, 1):
        K.tube("ldr", [(-.95 + .20 * s, 3.0, 0), (-.95 + .20 * s, 3.3, 2.5)], .03, O.WOOD(0))
    for i in range(9):
        K.tube("ldr", [(-1.15, 3.03 + .033 * i, .24 + .27 * i), (-.75, 3.03 + .033 * i, .24 + .27 * i)], .022, O.WOOD(0))
    hm = K.pbr("t_mol", (.46, .075, .006), .14, coat=1., bump=.22, bscale=1.5, col2=(.95, .42, .035), cscale=.55, emit=(1, .24, .012), es=.14)
    BT = [ball(hm, None, (.4 + .75 * i, 3.4 + .2 * (i % 2), 1.72), (.4, .4, .45)) for i in range(3)]
    DR = [ball(hm, None, (0, 0, -5), (.05, .05, .10)) for _ in range(5)]
    sl = K.empty("slp", (1.0, 3.3, .0))
    tm = K.pbr("t_thm", (.12, .040, .018), .85, bump=1.2, bscale=4, col2=(.20, .065, .025), cscale=1.5)
    ball(tm, sl, (0, 0, .42), (.78, .5, .50))
    for s in (-1, 1):
        K.tube("sle", [(s * .24 - .11, -.44, .55), (s * .24, -.485, .50), (s * .24 + .11, -.44, .55)], .022, O.INK(), sl, [.4, 1, .4])
    ring(U.SAFF(), sl, (0, 0, .18), .68, .09).scale.y = .68
    for s, x in ((-1, 1.0), (1, 1.5)):
        pass
    l1 = K.light("AREA", (.4, 2.0, 2.9), 42, (1, .52, .12), 1.2, (.6, 3.6, 2.0))
    l2 = K.light("AREA", (.8, 2.0, 1.4), 60, (.55, .95, .74), 1., (1.0, 3.4, .4))
    l1.visible_glossy = l2.visible_glossy = False
    z = H.ziad((-.95, 2.85, 0), .5)

    def anim(t, lt, u):
        for i, o in enumerate(BT):
            k = ease(seg(u, .05 + .08 * i, .7 + .08 * i))
            o.scale = (.40 + .30 * k, .40 + .15 * k, .55 - .38 * k + .02 * math.sin(4 * t + i))
        for i, o in enumerate(DR):
            a = (.7 * t + i / 5) % 1
            o.location = (.0 + .5 * i, 2.35, 1.60 - .9 * a * a if a < .7 else -5)
        sl.scale = (1 + .02 * math.sin(2 * t), 1, 1 + .03 * math.sin(2 * t))
        z.location.z = lerp(.0, .55, ease(seg(u, .1, .7)))
        zi(T, t, z, (.50, -.26, 1.05, .1, .7), RR, 1, yaw=.60, pitch=.10, brows=.6, blink=lt - 1.)
        dolly(u, (.9, -2.9, 2.7), (.1, -2.5, 1.5), (0, 3.3, 1.8), (.05, 3.3, 1.45), 21, (.05, -.05))
        return {}
    return anim


def s_won(S, T):
    """I won! With a meat ball! a winners' stand; the meat ball on place one with a medal; Burghi on his shoulders... beside it jumps with a paper trumpet, honey confetti; the Moon applauds with light."""
    c = U.Cafe("stage", .95)
    b = H.burghi()
    m = H.Moon(.22)
    for i, (x, h) in enumerate(((.35, .62), (-.35, .40), (1.05, .28))):
        box((U.TERRA(), U.TEAL(), U.SAFF())[i], None, (x, 2.2, h / 2), (.68, .6, h), bevel=.015)
    mb = K.empty("mbl", (.35, 2.15, .62))
    ball(K.pbr("t_mbl", (.26, .095, .030), .7, bump=1.4, bscale=14, col2=(.13, .045, .018), cscale=4, coat=.4), mb, (0, 0, .30), .30)
    K.tube("mdl", [(-.16, -.24, .44), (-.02, -.31, .24), (.13, -.25, .46)], .016, U.TERRA(), mb)
    cyl(U.GOLD(), mb, (-.01, -.325, .19), .085, .02, (PI / 2, 0, 0))
    tp = K.empty("trp", (0, 0, 0))
    V.lathe("trp", [(.018, 0), (.022, .30), (.05, .42), (.13, .50), (.12, .50), (.04, .42), (.012, .30)], U.SAFF(), tp, n=50)
    CF = H.Bits(180, U.SAFF(), "chip", seed=2)
    CF2 = H.Bits(120, U.TEAL(), "chip", seed=3)
    q = np.random.default_rng(3).random((180, 5))
    key((.1, 2.1, .9), 1.2)

    def anim(t, lt, u):
        c.set(t)
        h = abs(math.sin(7 * t))
        for B, i, s in ((CF, slice(0, 180), .036), (CF2, slice(0, 120), .034)):
            r = q[i] if s > .035 else q[i][:, ::-1]
            a = (r[:, 0] + .28 * t) % 1
            B.set(np.stack([-1.9 + 3.8 * r[:, 1] + .15 * np.sin(3 * t + 9 * r[:, 2]), 1.6 + 1.4 * r[:, 2], 2.7 - 2.7 * a], -1), s * (.6 + .6 * r[:, 3]), 5 * t * (r[:, 4] - .5) + 6 * r[:, 1])
        mb.scale = (1 + .06 * h, 1 + .06 * h, 1 - .06 * h)
        bu(T, t, lt, b, -.42, 1.75, .25, z=.22 * h, look=(.3 * math.sin(5 * t), .3), wide=.9, brow=1, tilt=.12 * math.sin(7 * t), arms=(2.5 + .3 * math.sin(14 * t), 2.3), blink=lt - .8)
        tp.location, tp.rotation_euler = (-.06, 1.50, 1.20 + .22 * h), (.9, .7, 0)
        m.set(t, (1.05, 2.1, .52 + .12 * h), (-.6, .1), 1.1, lt - 1., 0, .3 + .4 * h, smile=1)
        dolly(u, (.45, -1.65, .95), (-.10, -1.55, 1.25), (.05, 2, .95), (.05, 2, .98), 21, (.06, -.06))
        return {}
    return anim
