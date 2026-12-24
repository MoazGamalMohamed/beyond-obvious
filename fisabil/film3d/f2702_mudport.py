"""FILM 27, scene 2: an airport of mud. Alaska: a thousand bills hammer in the ground; the scales love fat people."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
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
PI = math.pi
SOURCES = [(0, 0, "USGS"), (2, 2, "Audubon"), (4, 4, "USGS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_field)), dict(t0=w(0) - .3, f=live(s_tower)), dict(t0=w(1) - .3, f=live(s_heads)), dict(t0=w(2) - .3, f=live(s_under)), dict(t0=g(2, .58), f=live(s_night)), dict(t0=w(3) - .3, f=live(s_class)),
            dict(t0=w(4) - .3, f=live(s_fuel)), dict(t0=g(4, .42), f=live(s_half)), dict(t0=e(4) + .15, f=live(s_dial)), dict(t0=w(5) - .3, f=live(s_melon)), dict(t0=w(6) - .3, f=live(s_thin)), dict(t0=g(6, .50), f=live(s_empty)),
            dict(t0=w(7) - .3, f=live(s_worms))]


def flock(n, box, seed=1, h=None, clear=None, s=(.85, 1.1)):
    """n birds that eat: four real ones move, the others are copies of them. Returns set(t)."""
    q = random.Random(seed)
    M_ = [P.Bird(1., "stand", tag=False, scarf=False, flag=False, seed=i, rich=.7) for i in range(4)]
    for o in M_:
        for x in O.under(o.E):
            x.hide_render = False
    out = []
    k = 0
    while len(out) < n and k < n * 20:
        k += 1
        x, y = q.uniform(*box[0]), q.uniform(*box[1])
        if clear and clear(x, y) or any((x - a) ** 2 + (y - b) ** 2 < .30 for a, b, _ in out):
            continue
        out.append((x, y, q.uniform(-PI, PI)))
    kids = [o.E for o in M_]
    C_ = []
    for i, (x, y, r) in enumerate(out):
        z = h(x, y) if h else 0
        if i < 4:
            M_[i].E.location, M_[i].E.rotation_euler.z = (x, y, z), r
        else:
            c = P.clone(kids[i % 4], (x, y, z), r, q.uniform(*s))
            hd = next(o for o in O.under(c) if o.name.startswith("brh"))
            bd = next(o for o in O.under(c) if o.name.startswith("brb"))
            C_.append((hd, bd, q.uniform(0, 6), q.uniform(4, 7)))

    def f(t):
        for i, o in enumerate(M_):
            n_ = max(0, math.sin(5.2 * t + i * 1.7))
            o.set(t, nod=.35 + .55 * n_, look=(0, -.4), wind=0, crouch=.30 + .3 * n_, blink=(t + i) % 2.3)
        for hd, bd, p, v in C_:
            n_ = max(0, math.sin(v * t + p))
            hd.rotation_euler.x, bd.location.z = .35 + .55 * n_, .40 - .03 - .03 * n_
    return f


def sock(loc, s=1.):
    """A wind sock on a drift-wood pole. set(t)."""
    E = K.empty("sck", loc)
    E.scale = (s,) * 3
    K.tube("sk", [(0, 0, 0), (.02, 0, 1.2), (0, 0, 2.4)], .035, O.WOOD(0), E, [1.2, 1, .8])
    n, m = 24, 16
    o = K.mesh("sk", np.zeros((n * m, 3)), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)], P.SAFF(), E)
    o.data.materials.append(P.RUST())
    for p in o.data.polygons:
        p.material_index = (p.index // m // 5) % 2
    o.modifiers.new("s", "SOLIDIFY").thickness = .008

    def f(t):
        q = np.linspace(0, 1, n)[:, None]
        r = .16 * (1 - .5 * q)
        a = 2 * PI * np.arange(m)[None] / m
        x = .05 + 1.15 * q + 0 * a
        A.put(o, np.stack([x, .10 * np.sin(6 * q - 6 * t) * q + r * np.cos(a), 2.32 - .16 * q ** 2 + .06 * np.sin(7 * q - 7 * t) * q + r * np.sin(a)], -1).reshape(-1, 3))
    return f


def runway(h, y0=1., y1=40, x=1.0, step=1.5):
    """Two lines of little amber lamps in the mud."""
    for i in range(int((y1 - y0) / step)):
        for s in (-1, 1):
            y = y0 + step * i
            K.prim("uv_sphere", "rwy", O.AMB(2.4), None, loc=(s * x, y, h(x, y) + .05), radius=.045, segments=18, ring_count=12)
            K.prim("cylinder", "rwy", O.BRASS(), None, loc=(s * x, y, h(x, y) + .01), radius=.055, depth=.05, vertices=24)


def s_field(S, T):
    """We race a hand above wet mud under a honey sky, between two lines of small lamps, through hundreds of birds that hammer their bills in the ground."""
    h = P.mudflat()
    P.sun((6, 90, 8), 4.5)
    runway(h, .5)
    f = flock(70, ((-7, 7), (1.2, 26)), 3, h, lambda x, y: abs(x) < 1.15 and y < 30)
    k_ = sock((2.6, 9, 0), 1.3)

    def anim(t, lt, u):
        f(t)
        k_(t)
        k = ease(u)
        cam((lerp(-.6, .35, k), lerp(-2.2, 6.0, k), lerp(.34, .75, k)), (lerp(.4, .0, k), lerp(3, 16, k), lerp(.45, .75, k)), 20, roll=lerp(-.12, .04, k))
        return {}
    return anim


def s_tower(S, T):
    """This is Alaska, and this is the airport of mud. Ziad on a tower of drift wood, a pair of red-brown paddles in his hands; below, birds land and take off."""
    h = P.mudflat(seed=2)
    P.sun((-9, 90, 9), 4.5)
    runway(h, 3., 40)
    f = flock(26, ((-7, 7), (4, 22)), 5, h, lambda x, y: abs(x) < 1.2)
    k_ = sock((1.75, 1.6, .5), 1.)
    q = random.Random(2)
    for x in (-.75, .75):
        for y in (.6, 1.9):
            K.tube("twr", [(x * 1.15, y, -.1), (x, y, .75), (x * .98, y, 1.55)], .06, O.WOOD(0), None, [1.2, 1, .9])
    for i in range(9):
        K.prim("cube", "twr", O.WOOD(i % 2), None, loc=(-.80 + .20 * i, 1.25, .60), rot=(0, 0, q.uniform(-.03, .03)), scale=(.093, .80, .025), size=2, bevel=.008)
    K.tube("twr", [(-.9, .55, 1.40), (0, .53, 1.43), (.9, .55, 1.38)], .035, O.WOOD(0), None)
    z = P.ziad((.0, 1.15, .62), 0)
    FL = [P.Bird(.8, "fly", scarf=False, flag=False, tag=False, seed=i, rich=.7) for i in range(2)]
    PD = []
    for s in (-1, 1):
        e = K.empty("pdl", (0, 0, 0))
        K.tube("pd", [(0, 0, -.05), (0, 0, .16)], .012, O.WOOD(2), e)
        K.prim("cylinder", "pd", (P.RUST(), P.SAFF())[s > 0], e, loc=(0, 0, .26), rot=(PI / 2, 0, 0), radius=.105, depth=.015, vertices=50, bevel=.005)
        PD.append(e)

    def anim(t, lt, u):
        f(t)
        k_(t)
        a = .5 + .5 * math.sin(3.2 * lt)
        L_, R_ = Vector((.42, .85, lerp(1.75, 2.05, a))), Vector((-.42, .85, lerp(2.05, 1.75, a)))
        zi(T, t, z, A.grip(z, L_, .0, .9), A.grip(z, R_, .0, .9), 1, yaw=.2 * math.sin(1.1 * lt), pitch=.02, brows=.7, blink=lt - .8)
        for e, p, s in zip(PD, (L_, R_), (1, -1)):
            e.location, e.rotation_euler = p + Vector((0, -.05, .03)), (0, s * .35, 0)
        for i, b in enumerate(FL):
            b.E.location = (lerp(3.2, -3.4, u) * (1 - 2 * i), 4.0 + 2 * i, 2.4 + .3 * i + .5 * u)
            b.E.rotation_euler = (0, 0, (-PI / 2) * (1 - 2 * i))
            b.set(t + i, 11, 1.)
        cam((lerp(-1.6, .6, u), lerp(-2.0, -1.6, u), lerp(1.0, 1.9, u)), (.05, 1.6, lerp(1.75, 1.70, u)), 20, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_heads(S, T):
    """All the passengers eat the ground! A row of round behinds, all bills down in the mud at the same beat; Burghi bends down between them, looks, comes up."""
    h = P.mudflat(seed=3)
    P.sun((9, 90, 8), 4.5)
    BB = [P.Bird(1.25, "stand", (-2.1 + .84 * i + (.42 if i > 1 else -.1), 1.7 + .1 * (i % 2), 0), .12 * (-1) ** i, tag=False, scarf=False, flag=False, seed=i) for i in range(6)]
    f = flock(20, ((-7, 7), (5, 18)), 7, h)
    b = P.burghi()

    def anim(t, lt, u):
        f(t)
        for i, o in enumerate(BB):
            n = max(0, math.sin(6.3 * lt + .25 * i))
            o.set(t, nod=.45 + .50 * n, crouch=.35 + .45 * n, look=(0, -.3), wind=0, blink=(lt + .3 * i) % 2.1)
        k = math.sin(PI * seg(u, .15, .55))
        bu(T, t, lt, b, -.28, .92, .10, z=.02, look=(.3 * math.sin(3 * lt), lerp(.1, -.9, k)), wide=1, brow=-.5, nod=.25 * k, tilt=.10 * math.sin(2.4 * lt), arms=(1.7, 1.7), blink=lt - .9)
        cam((lerp(1.3, -.4, u), lerp(-1.7, -1.5, u), lerp(.65, 1.15, u)), (lerp(-.05, -.15, u), 1.4, .78), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_under(S, T):
    """They eat worms and clams: the ground cut open like a cake: above, the bird; below, brown layers, fat worms in their tunnels, clams in their beds; the bill comes down and pinches one."""
    h = P.mudflat(seed=5, front=.74)
    P.sun((8, 90, 8), 4.5)
    for i, (z0, z1, c) in enumerate(((-.02, -.22, (.26, .155, .070)), (-.22, -.52, (.19, .115, .055)), (-.52, -.85, (.115, .10, .055)), (-.85, -1.6, (.075, .060, .035)))):
        n = 90
        V_ = [(-4 + 8 * k / (n - 1), .70, z0 + (.02 * math.sin(3 * k * .3 + i) if i else .012)) for k in range(n)] + [(-4 + 8 * k / (n - 1), .70, z1 + .02 * math.sin(3 * k * .3 + i + 1)) for k in range(n)]
        K.mesh("lay", V_, [(k, k + 1, n + k + 1, n + k) for k in range(n - 1)], K.pbr("g_ly%d" % i, c, .7, bump=1.2, bscale=11, coat=.2, col2=tuple(q * 1.7 for q in c), cscale=4), None)
    K.prim("cube", "lay", P.MUD(), None, loc=(0, .78, -.02), scale=(4, .09, .02), size=2)
    W_ = [P.Worm(.030, .46) for _ in range(5)]
    WP = [(.02, .66, -.33), (-.62, .66, -.42), (.66, .66, -.30), (-.25, .66, -.66), (.48, .66, -.62)]
    for i, (x, z, r) in enumerate(((-.36, -.20, .4), (.36, -.46, -.5), (-.95, -.18, .2), (.95, -.55, 1.1), (-.72, -.70, -.4))):
        e = P.clam(None, (x, .64, z), 1.35, 0, .25, ((.62, .40, .17), (.40, .20, .07))[i % 2])
        e.rotation_euler = (1.2, r, 0)
    B = P.Bird(1.15, "stand", (.02, 1.02, -.02), .0, tag=False, scarf=False, flag=False)
    K.light("AREA", (-.8, -1.4, .3), 34, (1, .82, .52), .9, (0, .7, -.4)).visible_glossy = False

    def anim(t, lt, u):
        n = ease(seg(u, .15, .42)) - .6 * ease(seg(u, .70, .95))
        B.set(t, nod=.55 + .78 * n, crouch=.4 + .6 * n, look=(0, -.6), jaw=.5 * (u < .42), wind=0, wide=.4, blink=lt - .7)
        for i, (o, p) in enumerate(zip(W_, WP)):
            z = .30 * ease(seg(u, .70, .95)) if i == 0 else 0
            o.set(t, Vector(p) + Vector((0, -.03, z)), (1, 0, .2 * (-1) ** i), (0, 0, 1), 1. + (i == 0) * .8 * (u > .42), 9, i)
        cam((lerp(-.65, .25, u), lerp(-1.35, -.95, u), lerp(.30, -.10, u)), (.02, .85, lerp(.05, -.12, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_night(S, T):
    """Night and day: the same mud under a great moon and stars; dark birds with silver-green edges still hammer; lamp light swings over them."""
    h = P.mudflat("nite27", 1.3, seed=6)
    st = O.stars(600, 260, up=True)
    K.prim("uv_sphere", "mo", K.pbr("n_mo", (.9, .74, .40), .8, emit=(1, .72, .30), es=.8, bump=.6, bscale=9), None, loc=(-8, 80, 17), radius=6, segments=60, ring_count=40)
    runway(h, .5, 30)
    f = flock(46, ((-5, 5), (1.0, 16)), 9, h, lambda x, y: abs(x) < 1.1)
    K.light("AREA", (-5, 14, 7), 900, (.72, 1, .74), 2.5, (0, 4, 0)).visible_glossy = False
    K.light("SPOT", (1.4, -1.2, 2.2), 220, (1, .70, .32), .06, (.6, 3., .2), angle=52)

    def anim(t, lt, u):
        st(t)
        f(t)
        cam((lerp(1.5, -.5, u), lerp(-1.6, -.4, u), lerp(.55, .95, u)), (lerp(.2, -.1, u), 4, lerp(.75, .85, u)), 20, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_class(S, T):
    """And is this first-class food? A white cloth on the mud, a candle, a silver dome; Burghi with a napkin lifts it: a worm looks at him."""
    h = P.mudflat(seed=7)
    P.sun((-9, 90, 8), 4.5)
    f = flock(16, ((-6, 6), (4.5, 14)), 4, h)
    P.table(.12, .62, .55, .62)
    P.plate((.12, .42, .552), .20)
    DM = K.empty("dom", (0, 0, 0))
    V.lathe("dm", [(.185, 0), (.180, .02), (.16, .09), (.10, .15), (0, .175)], O.BRASS(), DM, n=70)
    K.prim("uv_sphere", "dm", O.GOLD(), DM, loc=(0, 0, .195), radius=.022)
    W_ = P.Worm(.026, .26)
    import sea5 as Z5
    ee = K.empty("wey", (.23, .38, .66))
    ey = Z5.eyes(ee, .024, .024, 0, 0)
    b = P.burghi(pillow=False)
    K.prim("cube", "nap", O.IVOR(), bpy.data.objects["b_body"], loc=(0, -.262, .36), rot=(-.22, PI / 4, 0), scale=(.115, .006, .115), size=2, bevel=.01)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .10, .32))
        bu(T, t, lt, b, .02, 1.22, .0, z=.02, look=(.2, lerp(.0, -.8, k)), wide=lerp(.2, 1, k), brow=lerp(.8, -.7, k), nod=.12 * k, tilt=.05, arms=(1.2, lerp(1.3, 2.4, k)), blink=lt - .5)
        bpy.context.view_layer.update()
        DM.location = Vector((.12, .42, .565)).lerp(O.claw(1) + Vector((.0, -.03, -.20)), k)
        a = .06 + .03 * math.sin(4 * t)
        W_.set(t, (.13, .42, .605), (1, 0, .35), (0, 0, 1), .9, 7)
        ee.location = (.245, .385, .665 + .012 * math.sin(5 * t))
        Z5.look(ey, -.1, .6, .024, (lt - 1.2) % 1.4, .3)
        cam((lerp(-.75, .35, u), lerp(-1.05, -.75, u), lerp(1.25, 1.08, u)), (.08, .85, .88), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_fuel(S, T):
    """This is the fuel: a brass petrol pump stands in the mud, its hose ends in a clam; the bird on the platform grows and grows with every stroke."""
    h = P.mudflat(seed=8)
    P.sun((9, 90, 8), 4.5)
    E = K.empty("pmp", (-.85, 1.25, 0))
    K.prim("cube", "pm", mat("g_gre", (.030, .20, .13), .35, coat=.8), E, loc=(0, 0, .60), scale=(.25, .18, .60), size=2, bevel=.05)
    K.prim("cylinder", "pm", O.IVOR(), E, loc=(0, -.185, .88), rot=(PI / 2, 0, 0), radius=.15, depth=.02, vertices=60)
    K.prim("torus", "pm", O.BRASS(), E, loc=(0, -.19, .88), rot=(PI / 2, 0, 0), major_radius=.155, minor_radius=.014, major_segments=60)
    nd = K.prim("cube", "pm", P.RUST(), E, loc=(0, -.20, .88), scale=(.006, .004, .12), size=2)
    gl = V.lathe("pm", [(.13, 1.22), (.15, 1.26), (.17, 1.42), (.14, 1.56), (.06, 1.60), (0, 1.60)], K.pbr("g_pgl", (.95, .58, .10), .08, coat=1., emit=(1, .48, .06), es=.25), E, n=60)
    K.prim("cylinder", "pm", O.BRASS(), E, loc=(0, 0, 1.21), radius=.16, depth=.04, vertices=50, bevel=.01)
    B = P.Bird(1.35, "stand", (.50, 1.15, .0), .55)
    HO = K.tube("hos", [(-.60, 1.15, .70), (-.35, .80, .35), (.0, .62, .42), (.22, .72, .78)], .022, G.INK(), None)
    c = P.clam(None, (.24, .70, .80), 1.1, 0, .7)
    c.rotation_euler = (.3, .4, 2.6)

    def anim(t, lt, u):
        n = .5 + .5 * math.sin(7 * lt)
        B.set(t, look=(-.4, -.2), nod=-.05 + .08 * n, jaw=.9, wide=.8, brow=.8, fat=lerp(.92, 1.62, ease(u)) + .03 * n, blink=lt - .9, wind=.5)
        nd.rotation_euler.y = 9 * lt
        gl.scale = (1 + .02 * n, 1 + .02 * n, 1)
        cam((lerp(-1.0, .35, u), lerp(-1.6, -1.25, u), lerp(.75, 1.05, u)), (.0, 1.1, .78), 20, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_half(S, T):
    """More than half of his weight becomes fat! A great balance: in one pan a mountain of butter, in the other all the rest of the bird; the butter wins."""
    h = P.mudflat(seed=9)
    P.sun((-8, 90, 8), 4.5)
    C_ = I.Scale((0, 2.0, 0), 2.35, 1.05, .62)
    for i, (x, y, z, s) in enumerate(((-.18, -.05, .08, .17), (.17, .04, .08, .17), (.0, -.02, .25, .16), (-.03, .22, .08, .13), (.02, -.28, .06, .11), (0, 0, .41, .10))):
        K.prim("cube", "bu", P.BUTT(), C_.P[0][0], loc=(x, y, z), rot=(0, 0, .4 * i), scale=(s, s * .75, .078), size=2, bevel=.022)
    B = P.Bird(.95, "stand", (0, 0, .0), .35, scarf=True)
    B.E.parent = C_.P[1][0]

    def anim(t, lt, u):
        k = ease(seg(u, .12, .55))
        C_.set(-.62 * k + .06 * math.exp(-4 * max(0, u - .55)) * math.sin(14 * lt) * (u > .5))
        B.set(t, look=(-.8, -.2 - .4 * k), nod=.05, wide=.9, brow=-.5, fat=.72, blink=lt - .8, wind=.4)
        cam((lerp(1.3, -.4, u), lerp(-1.7, -1.35, u), lerp(1.0, 1.45, u)), (0, 2.0, lerp(1.25, 1.20, u)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_dial(S, T):
    """A platform scale groans; B6, round as a ball, stands on it; the needle flies round, the bell on top rings for joy."""
    h = P.mudflat(seed=10)
    P.sun((7, 90, 8), 4.5)
    E, f = P.scale_dial((.0, 1.0, 0), 1.0)
    B = P.Bird(1.15, "stand", (.02, .95, .12), .4)

    def anim(t, lt, u):
        k = seg(u, .10, .55)
        s = 1 - math.exp(-6 * k) * math.cos(14 * k)
        f(.92 * s if u > .1 else 0, t, ease(seg(u, .5, .6)))
        E.scale.z = 1 - .03 * math.exp(-5 * k) * (u > .1)
        B.set(t, look=(.0, .8 * seg(u, .3, .5)), nod=-.25 * seg(u, .3, .5), wide=.6, brow=.8, fat=1.66, blink=lt - 1.0, wind=.4, crouch=.4 * math.exp(-8 * k) * (u > .1))
        cam((lerp(-1.15, -.10, u), lerp(-1.25, -.95, u), lerp(.65, 1.45, u)), (.0, 1.05, lerp(.85, 1.12, u)), 20, roll=lerp(.09, -.06, u))
        return {}
    return anim


def melon(loc=(0, 0, 0), r=.2, par=None):
    """A water melon, dark and pale green stripes."""
    n, k = 72, 36
    V_ = [(r * math.sin(PI * j / k) * math.cos(2 * PI * i / n), r * math.sin(PI * j / k) * math.sin(2 * PI * i / n), r * .95 * math.cos(PI * j / k)) for j in range(k + 1) for i in range(n)]
    o = K.mesh("mel", V_, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k) for i in range(n)], mat("g_me1", (.030, .135, .035), .28, coat=.7), par, loc=loc)
    o.data.materials.append(mat("g_me2", (.30, .46, .12), .28, coat=.7))
    for p in o.data.polygons:
        j, i = divmod(p.index, n)
        p.material_index = int(((i + 2.2 * math.sin(j * .9)) % 9) > 5.2)
    return o


def s_melon(S, T):
    """A question for the scale: is this a bird, or a water melon? Burghi holds a melon next to the round belly, looks from one to the other, knocks on both."""
    h = P.mudflat(seed=11)
    P.sun((-7, 90, 8), 4.5)
    E, f = P.scale_dial((.55, 1.25, 0), 1.0)
    f(.9)
    B = P.Bird(1.2, "stand", (.52, 1.15, .12), .55)
    b = P.burghi()
    m = melon((0, 0, 0), .20)

    def anim(t, lt, u):
        k = .5 + .5 * math.sin(4.2 * lt)
        bu(T, t, lt, b, -.42, .95, -.15, z=.03, look=(lerp(-.8, .9, ease(k)), -.2), wide=.5, brow=.6 * math.sin(4.2 * lt), tilt=.10 * math.sin(4.2 * lt), arms=(1.75, 1.35), blink=lt - 1.2)
        bpy.context.view_layer.update()
        m.location, m.rotation_euler = O.claw(-1) + Vector((-.02, -.04, .20)), (.2, .5 * math.sin(2 * lt), .4)
        B.set(t, look=(-.9, .0), nod=.05, yaw=.2, wide=.5, brow=-.8 * seg(u, .6, .7), fat=1.68, blink=lt - .7, wind=.4)
        cam((lerp(.75, -.35, u), lerp(-1.55, -1.25, u), lerp(1.1, 1.3, u)), (.02, 1.0, .93), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_thin(S, T):
    """Here the thin one loses: a skinny bird on the scale, the needle does not move; the round ones in the queue look at it with pity; a red-brown bar comes down."""
    h = P.mudflat(seed=12)
    P.sun((8, 90, 8), 4.5)
    E, f = P.scale_dial((-.35, 1.2, 0), 1.0)
    B = P.Bird(1.1, "stand", (-.35, 1.1, .12), .15, tag=False, scarf=False, flag=False)
    F = [P.Bird(1.1, "stand", (.55 + .62 * i, 1.35 + .2 * i, 0), -.6, tag=False, scarf=False, flag=False, seed=3 + i) for i in range(3)]
    BR = K.empty("bar", (-1.45, .72, .42))
    K.prim("cylinder", "br", O.WOOD(1), None, loc=(-1.45, .72, .22), radius=.05, depth=.5, vertices=30)
    for i in range(9):
        K.prim("cube", "br", (P.RUST(), O.IVOR())[i % 2], BR, loc=(.10 + .22 * i, 0, 0), scale=(.11, .022, .035), size=2, bevel=.006)

    def anim(t, lt, u):
        f(.05 + .02 * math.sin(9 * t))
        B.set(t, look=(0, .3 - .9 * seg(u, .4, .6)), nod=.25 * seg(u, .4, .6), wide=.5, brow=-1, fat=.62, blink=lt - .8, wind=0)
        for i, o in enumerate(F):
            o.set(t, look=(-.9, .1), nod=.05 * math.sin(2 * t + i), wide=.2, brow=-.5, fat=1.6, blink=(lt - .4 * i) % 2., wind=0)
        BR.rotation_euler.y = lerp(-1.25, .0, ease(seg(u, .35, .52))) + .05 * math.exp(-9 * max(0, u - .52)) * math.sin(40 * u) * (u > .52)
        cam((lerp(-1.0, .55, u), lerp(-1.55, -1.40, u), lerp(1.15, .85, u)), (lerp(-.15, .12, u), 1.1, .84), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_empty(S, T):
    """He will find no restaurant on the way: a laid table for one floats all alone on an endless green sea; a wave takes the bell."""
    P.air("noon27", 1., (0, 2, .8))
    sea, cl = P.Sea(-.10), P.Clouds(10, 21, x=(5, 30), y=(18, 80), z=(2, 9), s=(1.2, 2.6))
    cl.set(0, 0)
    E = K.empty("tfl", (0, 0, 0))
    old = set(bpy.data.objects)
    P.table(0, 0, .60, .55)
    P.plate((0, -.12, .602), .17)
    P.spoon((.26, -.12, .608))
    c = Q.chair((-.05, .75, 0), .2, 1.)
    for o in set(bpy.data.objects) - old:
        if o.parent is None:
            o.parent = E
    P.key(.7, (0, 2, .6))

    def anim(t, lt, u):
        sea.set(t, .8, .25)
        z = float(sea.h(np.array(0.), np.array(2.2), t, .8, .25))
        E.location, E.rotation_euler = (0, 2.2, z - .10), (.10 * math.sin(1.7 * t), .12 * math.sin(1.3 * t + 1), .3 * math.sin(.5 * t))
        cam((lerp(-1.2, .8, u), lerp(-.6, -2.6, ease(u)), lerp(.75, 1.7, u)), (0, 2.6, lerp(.55, .75, u)), 21, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_worms(S, T):
    """Then I take a worm along... no, five worms! Burghi stuffs them in his case; they wriggle out again on every side; B6 opens his bill."""
    h = P.mudflat(seed=13)
    P.sun((-8, 90, 8), 4.5)
    b = P.burghi()
    c = O.case(1.9, (.46, .115, .022))
    c.location = (.12, .62, .0)
    B = P.Bird(1.15, "stand", (.95, 1.25, 0), -.5)
    W_ = [P.Worm(.026, .34, col=((.62, .20, .07), (.72, .30, .10))[i % 2]) for i in range(5)]

    def anim(t, lt, u):
        k = seg(u, .45, .55)
        bu(T, t, lt, b, -.05, 1.08, .0, z=.05 + .02 * abs(math.sin(8 * lt)), look=(.1, -.6 + .7 * k), wide=.7, brow=.7, nod=.12 * (1 - k), tilt=.08 * math.sin(5 * lt), arms=(1.6 + .5 * k, 1.6 + .9 * k), blink=lt - 1.1)
        bpy.context.view_layer.update()
        c.scale = (1.9 * (1 + .02 * math.sin(17 * t)), 1.9, 1.9 * (1 + .03 * math.sin(13 * t)))
        for i, o in enumerate(W_):
            if i == 0 and k > .5:
                o.set(t, O.claw(1) + Vector((0, -.02, -.10)), (.2, 0, 1), (1, 0, 0), 1.6, 8)
            else:
                x = -.22 + .15 * i
                o.set(t, (.10 + x, .56 - .05 * (i % 2), .53 + .02 * math.sin(6 * t + i)), (.5 * (i - 2) * .5, -.2, 1), (1, 0, 0), 1.4, 7, i)
        B.set(t, look=(-.8, -.3), nod=.15 * math.sin(3 * t), yaw=.15, jaw=.7 * k, wide=.7, brow=.6, fat=1.6, blink=lt - .8, wind=.5)
        cam((lerp(-1.0, .35, u), lerp(-1.45, -1.10, u), lerp(1.35, 1.10, u)), (.15, .9, .85), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim
