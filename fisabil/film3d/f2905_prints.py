"""FILM 29, scene 5: two fingerprints of ash; nobody stole anything; the Earth built a reactor; and there is a recipe.

Lines: 0 B maybe somebody threw it here | 1 Z we will compare the fingerprints; this one is from a modern reactor | 2 B and this is from the heart of the rock | 3 Z they are one and the same fingerprint! | 4 B you mean... nobody stole anything? | 5 Z nobody. Here is a reactor that the Earth made, and it lit itself! | 6 B without an engineer?! And I need a book to boil an egg! | 7 Z and there is a scholar who wrote the recipe before they found it; his name is Kuroda | 8 B a recipe? give it here! I will open a restaurant! | 9 Z first step: we go back. Very far back"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as U
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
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
try:
    from f2903_suspects import dark, desk
    from f2904_mine import cutrock
except ImportError:
    pass
SOURCES = [(1, 1, "George Cowan, 1976"), (3, 3, "George Cowan, 1976"), (5, 5, "IAEA"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_threw)), dict(t0=w(1) - .3, f=live(s_modern)), dict(t0=w(2) - .3, f=live(s_rock)), dict(t0=w(3) - .3, f=live(s_same)), dict(t0=w(4) - .3, f=live(s_nobody)), dict(t0=w(5) - .3, f=live(s_earth)),
            dict(t0=w(6) - .3, f=live(s_egg)), dict(t0=w(7) - .3, f=live(s_kuroda)), dict(t0=w(8) - .3, f=live(s_chef)), dict(t0=w(9) - .3, f=live(s_back))]


def whorl(par, col=(.95, .80, .50), es=.0, s=1., seed=0):
    """A fingerprint in lines on a sheet of glass, r = .30."""
    m = K.pbr("o_wh%d" % seed, col, .5, emit=col, es=es)
    for i in range(9):
        r = .035 + .031 * i
        n = 70
        a0, a1 = (.35 * (i % 3), 2 * PI - .25 * (i % 2)) if i < 6 else (.3 + .1 * i, 2.75 * PI / 2 + .1 * i)
        P_ = []
        for j in range(n):
            a = a0 + (a1 - a0) * j / (n - 1)
            rr = r * (1 + .10 * math.sin(2 * a + .5) + .05 * math.sin(3 * a + i * .4))
            P_.append((s * .86 * rr * math.cos(a), 0, s * 1.18 * rr * math.sin(a)))
        K.tube("whl", P_, .0062 * s, m, par, [.4] + [1] * 5 + [.4])
    return m


def pane(par=None):
    """A sheet of glass in a brass frame."""
    E = K.empty("pne", (0, 0, 0), par)
    K.prim("cube", "pne", K.pbr("o_pne", (.10, .30, .20), .08, coat=1., alpha=.40), E, loc=(0, .012, 0), scale=(.36, .004, .46), size=2)
    for s in (-1, 1):
        K.prim("cube", "pne", O.BRASS(), E, loc=(s * .37, .01, 0), scale=(.014, .014, .48), size=2, bevel=.004)
        K.prim("cube", "pne", O.BRASS(), E, loc=(0, .01, s * .47), scale=(.38, .014, .014), size=2, bevel=.004)
    return E


def s_threw(S, T):
    """Maybe somebody threw it here. The inspector acts it out: a dustpan, a look to the left, a look to the right, and hop, over his shoulder; it rains ash on his own hat."""
    cutrock(.95)
    b = U.burghi()
    q = np.random.default_rng(2).random((200, 4))
    A_ = W.Dots(200, (.62, .56, .40), .25, "ash")

    def anim(t, lt, u):
        k = seg(u, .42, .52)
        f = seg(u, .50, .92)
        x0, y0, z0 = .42, 1.15, 1.05
        X_ = np.column_stack([x0 - .55 * f + .5 * f * (q[:, 0] - .5) + .10 * (q[:, 1] - .5), y0 + .35 * f + .10 * (q[:, 2] - .5), z0 + 2.6 * f * (1 + .1 * q[:, 1]) - 2.75 * f * f + .04 * q[:, 3]])
        A_.set(X_, .020 * (.4 + q[:, 3]))
        bu(T, t, lt, b, -.02, 1.55, lerp(.2, -.1, u), look=(.9 * math.sin(7 * lt) * (1 - k), .2 * k), brow=lerp(.8, -.6, seg(u, .8, .9)), wide=.2 + .8 * (u > .85), tilt=.05, arms=(1.0, 1.5 + 1.1 * k), blink=lt - 1.9)
        cam((lerp(-.55, .20, u), lerp(-.85, -.65, u), 1.25), (.05, 1.6, 1.22), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_modern(S, T):
    """We will compare the fingerprints. This one is from a modern reactor. Ziad holds up a glass sheet with a golden whorl against the light, jade glow of a deep water pool behind him."""
    P.air("nite27", .7, (0, 3, 1.2))
    K.prim("cube", "flr", mat("o_flg", (.05, .16, .11), .25, coat=.8), None, loc=(0, 3, -.05), scale=(8, 8, .05), size=2)
    K.prim("cube", "pol", K.pbr("o_pol", (.06, .55, .34), .05, coat=1., emit=(.08, .85, .48), es=.55), None, loc=(0, 5.2, .02), scale=(3.2, 1.8, .03), size=2)
    for i in range(9):
        for j in range(5):
            K.prim("cylinder", "rod", K.pbr("o_rod", (.3, 1, .6), .3, emit=(.3, 1, .6), es=1.6), None, loc=(-1.6 + .4 * i, 4.5 + .34 * j, .10), radius=.06, depth=.10, vertices=30)
    for s in (-1, 1):
        K.tube("ral", [(s * 3.0 if s < 0 else 3.0, 3.3, 0), (s * 3.0, 3.3, .85)], .03, O.BRASS(), None)
    for h in (.5, .85):
        K.tube("ral", [(-3.0, 3.3, h), (3.0, 3.3, h)], .022, O.BRASS(), None)
    K.light("AREA", (0, 5.2, .3), 90, (.30, 1, .62), 3., (0, 4.5, 4)).visible_glossy = False
    U.lamplight(.8, (0, 1.6, 1.3))
    z = P.ziad((-.45, 1.75, 0), .20)
    p = pane()
    m = whorl(p, (1, .72, .28), 1.2)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .35))
        p.location, p.rotation_euler = (.24, 1.32, lerp(1.0, 1.42, k)), (.0, .04 * math.sin(1.7 * lt), .12 - .1 * u)
        zi(T, t, z, (.36, -.42, lerp(.9, 1.18, k), -.9, .3), (-.26, -.30, 1.02, -.3, .4), 1, yaw=.25, pitch=.03, brows=.4, blink=lt - 1.0)
        cam((lerp(-.65, .20, ease(u)), lerp(-.75, -.30, u), 1.45), (lerp(-.05, .06, u), 1.8, 1.38), 22, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_rock(S, T):
    """And this one is from the heart of the rock. Burghi presses a glass sheet on the black ore, pulls it off with a smack: an old, dusty whorl."""
    cutrock(.85)
    R_ = U.Ore((.45, 2.72, 1.30), 1.1, .42, 3, 40)
    b = U.burghi()
    p = pane()
    m = whorl(p, (.95, .80, .50), .7, 1., 1)
    wh = [o for o in p.children if o.name.startswith("whl")]

    def anim(t, lt, u):
        R_.set(t, .12, .3, 0)
        k = ease(seg(u, .08, .25)) * (1 - ease(seg(u, .42, .58)))
        p.location, p.rotation_euler = (lerp(.30, .45, k), lerp(1.45, 2.40, k), 1.30), (-.05, 0, .10 * (1 - k))
        for o in wh:
            o.scale = (1,) * 3 if u > .42 else (.0001,) * 3
        bu(T, t, lt, b, -.45, 1.75, lerp(.5, .9, k), look=(.8, .0), brow=lerp(-.4, .7, seg(u, .5, .7)), wide=.3, tilt=.05, arms=(1.0, 1.75), blink=lt - .8)
        cam((lerp(.45, -.10, u), lerp(-.55, -.25, u), 1.32), (.05, 1.9, 1.25), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_same(S, T):
    """They are one and the same fingerprint! Two sheets slide over each other in the lamp's cone: gold on gold, all lines meet: click, a flash runs along the lines."""
    dark(.8, (0, 1.0, 2.7))
    A_, B_ = pane(), pane()
    a, b_ = whorl(A_, (1, .72, .28), 1.2, 1., 2), whorl(B_, (.95, .80, .50), .7, 1., 3)
    z = P.ziad((-1.05, 2.15, 0), .45)
    b = U.burghi()
    bl = K.light("POINT", (0, .7, 1.4), 0, (1, .70, .28), .2)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .45))
        f = math.exp(-((u - .50) / .06) ** 2) if u < .5 else math.exp(-(u - .5) * 4)
        A_.location, A_.rotation_euler = (lerp(-.55, 0, k), 1.30, 1.42), (0, .0, .10 * (1 - k))
        B_.location, B_.rotation_euler = (lerp(.55, 0, k), 1.27, 1.42), (0, .0, -.10 * (1 - k))
        U.ES(a, 1.2 + 3 * f * (u > .44)), U.ES(b_, .7 + 3 * f * (u > .44))
        bl.data.energy = 16 * f * (u > .44)
        zi(T, t, z, (.38, -.30, 1.22, -.6, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.4, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, 1.05, 2.05, -.5, look=(-.8, .15), wide=1., brow=.2, arms=(1.6, 1.2), blink=lt - 1.1)
        cam((lerp(.35, .0, u), lerp(-.55, -.05, ease(u)), 1.42), (0, 1.6, lerp(1.35, 1.42, u)), 21, roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_nobody(S, T):
    """You mean... nobody stole anything? The inspector's hat sinks over his eyes; the notebook falls; the drawing of the thief crosses itself out."""
    dark(1., (0, 1.2, 2.4))
    b = U.burghi()
    hs = [o for o in bpy.data.objects if o.name.startswith("oht")]
    base = [o.location.copy() for o in hs]
    nb = K.empty("ntb", (0, 0, 0))
    K.prim("cube", "ntb", O.IVOR(), nb, scale=(.11, .006, .15), size=2)
    K.prim("cube", "ntb", G.SAFF(), nb, loc=(0, .010, 0), scale=(.12, .006, .16), size=2)

    def anim(t, lt, u):
        k = ease(seg(u, .25, .55))
        for o, p in zip(hs, base):
            o.location = p + Vector((0, -.03 * k, -.085 * k))
        f = seg(u, .45, .65)
        nb.location, nb.rotation_euler = (.55, 1.0, max(.03, 1.05 - 1.25 * f * f)), (1.4 * f, .3 * f, -.2)
        bu(T, t, lt, b, .0, 1.60, .0, look=(0, -.25 * k), brow=-.9, wide=.2, tilt=-.10 * k, arms=(lerp(1.4, .8, k), lerp(1.5, .8, k)), blink=lt - .7)
        cam((lerp(-.35, .10, u), lerp(-.55, -.35, u), 1.25), (.03, 1.5, 1.22), 23, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_earth(S, T):
    """Nobody. Here is a reactor that the Earth made, and it lit itself! The ground is cut open like a cake: forest, red earth, layers, and deep below an amber heart that goes on by itself; Ziad on the edge, small."""
    P.air("dusk27", .75, (0, 4, .6))
    q = random.Random(11)
    n = 160
    ms = [K.pbr("o_cu%d" % i, c, .92, bump=1.1, bscale=5, col2=tuple(.65 * v for v in c), cscale=1.4) for i, c in enumerate(((.10, .24, .05), (.44, .165, .05), (.36, .23, .10), (.25, .10, .04), (.13, .16, .10), (.30, .19, .09), (.19, .13, .08)))]
    zz = 1.55
    x = np.linspace(-9, 9, n)
    for i, h in enumerate((.10, .50, .55, .45, .60, .60, .7, .8)):
        hi = zz + (.06 if i else .03) * np.sin(.8 * x + i)
        lo = zz - h + .06 * np.sin(.8 * x + i + 1) - .08
        K.mesh("lay", np.concatenate([np.column_stack([x, 0 * x + 3.0 - .03 * i + .03 * np.sin(3 * x + i), lo]), np.column_stack([x, 0 * x + 3.0 - .03 * i + .03 * np.sin(3.2 * x + i), hi]), np.column_stack([x, 0 * x + (14 if i == 0 else 3.4), hi])]), U.grid(n, 3), ms[i % 7], None)
        zz -= h
    lf = [K.pbr("o_lf%d" % i, c, .7, bump=1.2, bscale=7, sss=.1, col2=tuple(.55 * v for v in c), cscale=5) for i, c in enumerate(((.045, .20, .060), (.030, .15, .075), (.10, .25, .045)))]
    for i in range(34):
        x_, y_ = q.uniform(-7, 7), q.uniform(4.2, 10)
        h = q.uniform(.5, 1.3)
        K.tube("tre", [(x_, y_, 1.5), (x_, y_, 1.5 + h)], .05, O.WOOD(2), None)
        for c in range(3):
            K.prim("ico_sphere", "tre", lf[(i + c) % 3], None, loc=(x_ + q.uniform(-.3, .3), y_, 1.5 + h + q.uniform(-.15, .25)), scale=(q.uniform(.3, .55), .35, q.uniform(.22, .36)), subdivisions=3)
    R_ = U.Ore((.45, 2.92, -.95), 1.25, .40, 5, 80, top=1.4)
    z = P.ziad((-.75, 3.5, 1.52), .10)
    z.scale = tuple(.62 * s for s in z.scale)
    K.light("AREA", (-3, -1.5, 3.2), 260, (1, .80, .50), 1.6, (0, 3, .3)).visible_glossy = False

    def anim(t, lt, u):
        p = seg(u, .45, .60) * (.75 + .25 * math.sin(5 * t))
        R_.set(t, p, .6, .8 * p)
        zi(T, t, z, (.44, -.26, lerp(1.0, 1.28, seg(u, .3, .5)), -.6, .3), (-.40, -.24, lerp(1.0, 1.24, seg(u, .3, .5)), -.6, .3), 1, yaw=.12, pitch=.12, brows=.7, blink=lt - 1.2)
        cam((lerp(-.9, .30, ease(u)), lerp(-.4, -2.6, ease(u)), lerp(2.35, .45, ease(u))), (lerp(-.6, .15, u), 3.0, lerp(2.15, .45, ease(u))), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_egg(S, T):
    """Without an engineer?! And I need a book to boil an egg! A pan, one egg with a worried look, a tower of cook books that sways; he turns pages very fast."""
    P.kitchen(.85, win=1.55)
    P.table(.35, 1.45, .63, .72)
    b = U.burghi()
    eg = P.egg((.12, 1.20, .74))
    BKs = []
    q = random.Random(2)
    cs = [(.42, .12, .03), (.03, .22, .14), (.60, .36, .07), (.12, .28, .16), (.30, .18, .08)]
    for i in range(13):
        e_ = K.empty("bk", (.72, 1.62, .69 + .075 * i))
        K.prim("cube", "bk", mat("o_bb%d" % (i % 5), cs[i % 5], .5, coat=.4), e_, scale=(q.uniform(.17, .24), .15, .034), size=2, bevel=.008)
        K.prim("cube", "bk", O.IVOR(), e_, loc=(.012, -.012, 0), scale=(.16, .147, .024), size=2)
        BKs.append(e_)
    E, L_ = U.book((-.02, 1.02, .90), .42, (("s29_recipe.png", .42, .16),))
    E.rotation_euler.x = -.35

    def anim(t, lt, u):
        s = .10 * math.sin(2.6 * lt) * (.4 + u)
        for i, e_ in enumerate(BKs):
            e_.location.x = .72 + s * (i / 12) ** 1.6 * 1.2
            e_.rotation_euler = (0, s * i / 12, .3 * math.sin(3 * i))
        L_.rotation_euler.z = -PI * ((3.2 * lt) % 1)
        bu(T, t, lt, b, -.42, 1.75, .25, look=(.4, lerp(-.5, .1, seg(u, .5, .7))), brow=-.8, wide=.6, tilt=.05 * math.sin(9 * lt), arms=(1.3, 1.5 + .2 * math.sin(20 * lt)), blink=lt - .9)
        cam((lerp(-.60, .20, u), lerp(-1.05, -.85, u), lerp(1.45, 1.35, u)), (.12, 1.4, 1.12), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_kuroda(S, T):
    """And there is a scholar who wrote the recipe before they found it; his name is Kuroda. By a lamp at night a man with spectacles writes; from his page amber sparks go up, and out of the window a dark hill in the distance answers with one light."""
    dark(.55, (-.9, 1.4, 2.5))
    desk(1.55, 1.05)
    k_ = CO.folk("clerk1", (.0, 2.15, 0), 0, 1.02)
    for q in (-1, 1):
        K.prim("torus", "spc", G.INK(), k_.H, loc=(q * .10, -.235, .135), rot=(PI / 2, 0, 0), major_radius=.080, minor_radius=.011, major_segments=50)
    O.lamp((.72, 1.62, .795), 1., 34)
    sh = K.prim("cube", "ppr", O.IVOR(), None, loc=(-.12, 1.42, .798), rot=(0, 0, .1), scale=(.24, .17, .003), size=2)
    pn = K.empty("pen", (0, 0, 0))
    K.tube("pen", [(0, 0, 0), (.05, .03, .20)], .010, G.INK(), pn)
    Q_ = np.random.default_rng(4).random((60, 4))
    D_ = W.Dots(60, U.AMB, 3., "sgk")

    def anim(t, lt, u):
        pn.location = (-.22 + .28 * ((lt * .5) % 1), 1.40 + .012 * math.sin(26 * lt), .803)
        a = (Q_[:, 0] + .35 * t) % 1
        D_.set(np.column_stack([-.12 + .40 * (Q_[:, 1] - .5) + .10 * np.sin(5 * a + 7 * Q_[:, 2]), 1.42 + .1 * Q_[:, 2], .81 + 1.1 * a]), .009 * np.sin(PI * a) * (u > .25))
        k_.pose(t, look=(-.2, -.6 + .7 * seg(u, .6, .75)), nod=.18 * (1 - seg(u, .6, .75)), wide=.1, brow=.4, lean=.10, a=U.hd(1, 1.35), b=U.hd(-1, 1.35), blink=lt - 1.5)
        cam((lerp(.85, .05, ease(u)), lerp(-.55, -.10, ease(u)), lerp(1.75, 1.40, u)), (lerp(.10, .0, u), 1.9, lerp(1.0, 1.15, u)), 22, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_chef(S, T):
    """A recipe? Give it here! I will open a restaurant! The hat of the inspector flies off, a tall chef's hat falls out of the sky on his head."""
    P.kitchen(.95, win=None)
    b = U.burghi("chef")
    hs = [o for o in bpy.data.objects if o.name.startswith("och")]
    base = [o.location.copy() for o in hs]
    f_ = K.pbr("o_flt", (.34, .20, .075), .9, bump=.35, bscale=60)
    oh = V.lathe("ohx", [(.0, .24), (.10, .255), (.20, .235), (.245, .10), (.262, .0), (.40, -.035), (.43, -.02), (.43, -.008), (.40, -.02), (.25, .018), (.22, .06), (0, .08)], f_, None, n=80)
    sg = U.sign("s29_rest.png", .95, .30, None, (.0, 2.45, 2.02), O.BRASS())

    def anim(t, lt, u):
        k = seg(u, .22, .48)
        for o, p in zip(hs, base):
            o.location = p + Vector((0, 0, 1.6 * (1 - k * k)))
        g = seg(u, .10, .42)
        oh.location, oh.rotation_euler = (.15 + 1.9 * g, 1.6, 1.62 + 1.1 * g - 1.6 * g * g), (3 * g, 5 * g, 0)
        oh.scale = (1 if g < 1 else .001,) * 3
        sg.location.z = lerp(3.1, 2.02, ease(seg(u, .55, .75))) + .03 * math.sin(6 * lt)
        j = abs(math.sin(5.5 * lt)) * (u > .5)
        bu(T, t, lt, b, .0, 1.55, .3 * math.sin(2.2 * lt), z=.06 * j, look=(.2 * math.sin(2 * lt), .1), brow=.9, wide=.5, tilt=.05 * math.sin(5.5 * lt), arms=(1.6 + .8 * j, 1.6 + .8 * j), blink=lt - .8)
        cam((lerp(.45, -.20, u), lerp(-1.15, -.95, u), lerp(1.10, 1.30, u)), (.0, 1.6, 1.38), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_back(S, T):
    """First step: we go back. Very far back. The two hold on to the hand of a giant brass clock; it runs backwards, faster, faster; the stars draw rings."""
    P.air("nite27", .9, (0, 3, 1.4))
    O.stars(700, 8, 45.)
    C_ = K.empty("clk", (0, 3.0, 1.55))
    K.prim("cylinder", "clk", O.IVOR(), C_, loc=(0, .10, 0), rot=(PI / 2, 0, 0), radius=1.55, depth=.08, vertices=120, bevel=.02)
    K.prim("torus", "clk", O.BRASS(), C_, loc=(0, .05, 0), rot=(PI / 2, 0, 0), major_radius=1.58, minor_radius=.085, major_segments=140, minor_segments=20)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cube", "clk", G.INK(), C_, loc=(1.32 * math.sin(a), .05, 1.32 * math.cos(a)), rot=(0, a, 0), scale=(.025, .01, .10 if i % 3 else .15), size=2)
    H1, H2 = K.empty("hd1", (0, 0, 0), C_), K.empty("hd2", (0, -.02, 0), C_)
    K.tube("clk", [(0, 0, -.25), (0, 0, 1.25)], .035, mat("o_hd", (.02, .16, .10), .3, coat=.8), H1, [1.5, 1, .5])
    K.tube("clk", [(0, 0, -.2), (0, 0, .80)], .045, mat("o_hd", (.02, .16, .10), .3, coat=.8), H2, [1.5, 1, .6])
    K.prim("uv_sphere", "clk", O.BRASS(), C_, loc=(0, -.03, 0), radius=.10, segments=40, ring_count=26)
    b = U.burghi("chef")
    z = P.ziad((-.62, 1.75, .0), .2)
    U.lamplight(1.1, (0, 2.2, 1.4))
    K.prim("cube", "pdm", O.WOOD(1), None, loc=(0, 1.8, -.06), scale=(1.5, .7, .06), size=2, bevel=.02)

    def anim(t, lt, u):
        a = -(1.2 * lt + 2.2 * lt * lt)
        H1.rotation_euler.y, H2.rotation_euler.y = a, a / 12 - 1.
        w = min(1, u * 1.5)
        zi(T, t, z, (.40, -.24, lerp(1.0, 1.42, w), -.9, .2), (-.36, -.26, lerp(1.0, 1.30, w), -.6, .3), 1, yaw=.10, pitch=-.04, lean=-.05 * w, brows=.8, blink=lt - .9)
        bu(T, t, lt, b, .62, 1.70, -.25, look=(-.4, .5 * w), brow=-.4, wide=.6 * w, tilt=-.08 * w, arms=(1.9, 2.1), blink=lt - 1.1)
        cam((lerp(-.4, .15, u), lerp(-1.2, -.75, u), 1.35), (0, 2.4, lerp(1.35, 1.45, u)), 20, roll=lerp(.0, -.35, u ** 2))
        return {}
    return anim
