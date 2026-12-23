"""FILM 14, scene 5: the lid that flew.

Lines: 0 B did this ever happen before? | 1 Z yes; in a lake near here, two years before | 2 Z a volcano scientist went there and took a bottle of water from its bottom | (the bottle comes up, trembles, the lid shoots away) 3 B my God! Its lid flew away! |
4 Z nobody touched it; there was gas in the water that wanted out | 5 B water with gas in it? This reminds me of something... | 6 Z take out your bottle, Burghi | 7 B my bottle?! What has it done?
"""
import math
import random

try:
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
SOURCES = [(1, 1, "EARTH Magazine"), (2, 4, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_ask)), dict(t0=w(1) - .3, f=live(s_fly)), dict(t0=w(2) - .3, f=live(s_boat)), dict(t0=T.we(2) + .15, f=live(s_up)), dict(t0=w(3) - 1.0, f=live(s_pop)), dict(t0=w(4) - .3, f=live(s_crowd)),
            dict(t0=w(5) - .3, f=live(s_think)), dict(t0=w(6) - .3, f=live(s_take)), dict(t0=w(7) - .3, f=live(s_hug))]


def s_ask(S, T):
    """Did this ever happen before? The two row over the red water, Burghi with one oar that is much too long, so the boat turns in a circle."""
    W_ = L.Country("day", c=(0, 8), r=(13, 11), seed=7., grass=300, clear=((-3, 3), (-9, 1)), k=1.05)
    BO = L.rowboat((0, 3, 0), 0, 1.15)
    b, z = L.burghi(), L.ziad((0, 0, 0), 0)
    OR = K.empty("oar", (0, 0, 0))
    K.prim("cylinder", "or", L.WOOD(), OR, loc=(0, 0, -.35), radius=.020, depth=2.0, vertices=18)
    K.prim("uv_sphere", "or", L.WOOD(), OR, loc=(0, 0, -1.42), scale=(.10, .020, .24), segments=30, ring_count=18)

    def anim(t, lt, u):
        r = .35 + .22 * lt
        hv = .025 * math.sin(lt * 1.9)
        BO.location, BO.rotation_euler = (0, 3, hv), (.05 * math.sin(lt * 2.4), .03 * math.sin(lt * 1.7), r)
        W_.wave(lambda X, Y: .010 * np.sin(X * 2.1 + t) * np.sin(Y * 1.7 - t) + .022 * np.sin(9 * np.hypot(X, Y - 3) - lt * 6) * np.exp(-.55 * np.hypot(X, Y - 3)))
        W_.grass.set(t)
        R_ = Matrix.Rotation(r, 3, "Z")
        p = R_ @ Vector((.52, -.02, 0)) + Vector((0, 3, 0))
        q = R_ @ Vector((-.55, 0, 0)) + Vector((0, 3, 0))
        st = math.sin(lt * 3.0)
        bu(T, t, lt, b, p.x, p.y, -.15, z=.12 + hv, look=(-.5, .1), wide=.5, brow=.5, arms=(1.2 + .3 * st, 1.6 - .3 * st), blink=lt - 1.3)
        L.visor(0)
        zi(T, t, z, (.32, -.30, .95, -.7, .3), (-.34, -.28, .95, -.7, .3), 1, brows=.2, yaw=.45, blink=lt - .8)
        z.location, z.rotation_euler = (q.x, q.y, -.02 + hv), (0, 0, .35)
        S3.wear(z)
        a = R_ @ Vector((.72, -.50, 0)) + Vector((0, 3, 0))
        OR.location, OR.rotation_euler = (a.x, a.y, .86 + hv + .06 * st), (-.75 + .18 * math.cos(lt * 3), .22 * st, r)
        cam((lerp(-1.9, 1.3, u), lerp(-1.6, -1.1, u), lerp(1.25, 1.55, u)), (0, 3, lerp(.88, .95, u)), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def two(x, y, c1=(-5.5, 9), c2=(8.5, 18), r1=(4.6, 3.8), r2=(4.4, 3.8)):
    """Green hills with two round lakes."""
    z = 1.2 + 1.8 * K.fbm(x * .10, y * .10, 7., 4)
    z += .25 * K.fbm(x * .5, y * .5, 3., 3)
    for c, r in ((c1, r1), (c2, r2)):
        d = math.hypot((x - c[0]) / r[0], (y - c[1]) / r[1])
        z = lerp(-1.0, z + 1.1 * math.exp(-((d - 1.25) / .22) ** 2), ease(seg(d, .92, 1.2)))
    return z


def s_fly(S, T):
    """Yes. In a lake near here, two years before. We fly over the hills from the red lake to its small sister, blue and quiet; the shadow of a cloud flies with us."""
    W_ = L.Country("day", L.RED, c=(-5.5, 9), r=(4.6, 3.8), h=two, clear=((0, 0), (0, 0)), trees=70, bush=60, grass=0, k=1.05)
    m = 90
    X, Y = np.meshgrid(np.linspace(3.6, 13.4, m), np.linspace(13.8, 22.2, m))
    wm = K.pbr("lw2", (.004, .22, .20), .18, coat=.4, emit=(.004, .24, .20), es=.16)
    w2 = K.mesh("lw2", np.stack([X, Y, 0 * X], 2).reshape(-1, 3), [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(m - 1) for i in range(m - 1)], wm)
    BO = L.rowboat((8.2, 16.6, 0), .5, .55)
    q = random.Random(8)
    BD = []
    for i in range(5):
        E = K.empty("brd", (0, 0, 0))
        wg = [K.mesh("bw", [(0, -.05, 0), (s * .26, 0, .02), (s * .10, .07, 0), (0, .06, 0)], [(0, 1, 2, 3)], L.CREAM(), E, False) for s in (-1, 1)]
        K.prim("uv_sphere", "bb", L.CREAM(), E, scale=(.035, .11, .035), segments=16, ring_count=10)
        BD.append((E, wg, i * .5 - (i == 0) * .1, abs(i - 2) * .35))

    def anim(t, lt, u):
        W_.wave(t=t)
        w2.data.vertices.foreach_set("co", np.stack([X, Y, .012 * np.sin(X * 2 + t) * np.sin(Y * 1.8 - t)], 2).ravel().astype(np.float32))
        w2.data.update()
        k = ease(u)
        c = Vector((lerp(-6.5, 5.2, k), lerp(-3.2, 5.6, k), 6.8 + 2.4 * math.sin(PI * k) + .6 * k))
        g = Vector((lerp(-5.2, 8.6, ease(seg(u, .08, .92))), lerp(8.6, 17.6, k), .2))
        d = (g - c).normalized()
        for i, (E, wg, a, b_) in enumerate(BD):
            E.location = c + d * 4.4 + Vector((a * .95 - 1.0, -b_, .55 - .15 * i % 2 + .06 * math.sin(lt * 3 + i)))
            E.rotation_euler = (0, 0, math.atan2(d.y, d.x) + PI / 2)
            for o, s in zip(wg, (-1, 1)):
                o.rotation_euler.y = -s * (.15 + .55 * math.sin(lt * 9 + i))
        cam(tuple(c), tuple(g), 29, roll=.10 * math.sin(PI * k))
        return {}
    return anim


def sampler(S, look="day", **a):
    """The blue lake of 1984 with the scientist in his boat."""
    W_ = L.Country(look, (.004, .20, .19), c=(0, 9), r=(14, 11), seed=8., grass=0, clear=((-3, 3), (-9, 1)), **a)
    BO = L.rowboat((0, 2.2, 0), 0, 1.25, (.10, .34, .26))
    F = L.scientist((-.35, 2.2, .06), 0, 1.0)
    return W_, BO, F


def s_boat(S, T):
    """A volcano scientist went there and took a bottle of water from its bottom. A straw hat in a green boat; hand over hand he lets the line down, and the sample bottle goes under."""
    W_, BO, F = sampler(S)
    FL = L.Flask((0, 0, 0), 1.1)
    ln = K.tube("lin", [(0, 0, 0)] * 2, .008, L.ROPE())

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .008 * np.sin(X * 2.1 + t) * np.sin(Y * 1.7 - t) + .018 * np.sin(13 * np.hypot(X - .15, Y - 1.35) - lt * 8) * np.exp(-1.3 * np.hypot(X - .15, Y - 1.35)))
        hv = .02 * math.sin(lt * 1.8)
        BO.location.z, BO.rotation_euler = hv, (.05 + .03 * math.sin(lt * 2.1), .02 * math.sin(lt * 1.5), .05 * math.sin(lt * .8))
        s = math.sin(lt * 5)
        F.R.location.z = .06 + hv
        F.pose(t, look=(.25, -.7), brow=-.2, yaw=.15, nod=.22, lean=.10, blink=lt - 1.2, a=(.42, -.42, .62 + .09 * s), b=(.10, -.48, .62 - .09 * s))
        z = lerp(.55, -1.0, ease(seg(u, .05, .62)))
        FL.E.location, FL.E.rotation_euler = (.15, 1.35, z), (0, .10 * math.sin(lt * 3), 0)
        FL.set(t, .02)
        a, b_ = ln.data.splines[0].bezier_points
        a.co, b_.co = (.15, 1.35, z + .45), (.02, 1.70, .75 + hv)
        cam((lerp(2.0, .7, u), lerp(-1.5, -1.0, u), lerp(1.55, 1.15, u)), (lerp(.05, -.1, u), 2, lerp(.72, .78, u)), 31, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_up(S, T):
    """The bottle comes up. With it from the black into the green light; at first the water in it sleeps; then one bubble, then ten, then hundreds; the bottle begins to tremble on the line."""
    K.world((.008, .030, .022), 1)
    m = K.pbr("bck", (0, 0, 0), 1., emit=(.01, .05, .035), es=1.)
    K.prim("plane", "bck", m, None, loc=(0, 9, 0), rot=(PI / 2, 0, 0), size=60)
    KY = K.light("AREA", (-1.0, -1.4, 2.4), 24, (.75, 1, .72), 1.2, (0, 0, .2))
    K.light("AREA", (1.6, -.9, .1), 9, (1, .70, .35), .9, (0, 0, .2))
    FL = L.Flask((0, 0, 0), 1.5)
    K.tube("lin", [(0, 0, .60), (.01, 0, 2), (0, 0, 8)], .010, L.ROPE())
    D = W.Dots(300, (.80, .95, .65), .5, "sno")
    q = np.random.default_rng(3)
    X = q.uniform((-3, -.4, 0), (3, 5, 7), (300, 3))
    R_ = K.beam_mat("ray", (.55, 1, .65), .0, 2.)
    ry = []
    for i in range(5):
        o = K.prim("cone", "ray", R_, None, loc=(-2.4 + 1.2 * i, 4, 3.2), rot=(0, .25 - .06 * i, 0), radius1=.9, radius2=.25, depth=9, vertices=40)
        o.visible_shadow = False
        ry.append(o)

    def anim(t, lt, u):
        s = 15 * ease(seg(u, -.15, 1.1))
        P = X.copy()
        P[:, 2] = (X[:, 2] - s) % 7 - 3
        D.set(P, np.full(300, .008))
        c = [lerp(a, b_, ease(u)) for a, b_ in zip((.002, .014, .012), (.05, .36, .22))]
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*c, 1)
        KY.data.energy = lerp(16, 60, u)
        K.beam_power(R_, .55 * seg(u, .35, 1.))
        f = seg(u, .28, .95)
        FL.set(t, f ** 1.6, 1 + .5 * f)
        j = .016 * seg(u, .55, 1.) ** 1.5
        FL.E.location = (j * math.sin(lt * 47), j * math.sin(lt * 39 + 1), .02 * math.sin(lt * 3))
        FL.E.rotation_euler = (.05 * math.sin(lt * 2.2), .10 * math.sin(lt * 2.7) + 2 * j * math.sin(lt * 43), .5 * math.sin(lt))
        cam((lerp(.8, -.55, u), lerp(-1.75, -1.35, ease(u)), lerp(-.15, .55, u)), (0, 0, lerp(.34, .30, u)), 31, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_pop(S, T):
    """He holds it up to the sun. It trembles... POP: the lid is gone through his straw hat, foam stands up in a white pillar, he holds it far from him with both hands."""
    W_, BO, F = sampler(S)
    FL = L.Flask((0, 0, 0), 1.25)
    fo = L.foam(None, 34, .060)
    n = 160
    D = W.Dots(n, (.92, 1, .82), .5, "spr")
    q = np.random.default_rng(5)
    a, v, w = q.uniform(0, 6.3, n), q.uniform(.4, 1.5, n), q.uniform(1.4, 3.8, n)
    CP = FL.cap

    def anim(t, lt, u):
        W_.wave(t=t)
        t0 = .72
        k = max(0, lt - t0)
        on = lt > t0
        hv = .02 * math.sin(lt * 1.8)
        BO.location.z, BO.rotation_euler = hv, (.04 * math.sin(lt * 2.1) - .06 * math.exp(-k * 2) * on * math.cos(k * 7), .02 * math.sin(lt * 1.5), 0)
        j = .012 * seg(lt, 0, t0) * (not on)
        P = Vector((.18 + j * math.sin(lt * 71), 1.62 - .06 * math.exp(-k * 5) * on, 1.02 + hv + j * math.sin(lt * 63)))
        F.R.location.z = .06 + hv
        F.pose(t, look=(.35, .1 + .9 * (on and k > .12)), wide=1. * on + .2, brow=.8 * on - .3 * (not on), yaw=.22, nod=-.02 - .16 * on, lean=-.10 * on, talk=.9 * on * math.exp(-k * .6), blink=9, a=(.58, -.46, .92), b=(.42, -.50, .92))
        FL.E.location, FL.E.rotation_euler = P, (0, .08 * math.sin(lt * 50) * (not on), 0)
        FL.set(t, 1., 1.5)
        CP.location = (.25 * k, 0, .365 + 6.2 * k - 2.2 * k * k)
        CP.rotation_euler = (k * 17, k * 9, 0)
        top = P + Vector((0, 0, .45))
        fo(seg(k, 0, .35) if on else 0, t, top + Vector((0, 0, .02)))
        z = w * k * 1.2 - 2.1 * k * k
        c = (k * 1.2 - q.uniform(0, 0, n)) if on else 0 * a
        D.set(np.stack([top.x + v * k * .55 * np.cos(a), top.y + v * k * .55 * np.sin(a), top.z + z], 1), np.where(on and k < 1.7, .013, 1e-5) * np.ones(n))
        cam((lerp(-.9, .75, u), lerp(-.7, -1.2, u), lerp(1.0, 1.25, u)), (.02, 2, lerp(1.10, 1.35, ease(seg(lt, .7, 1.4)))), 30, roll=lerp(-.05, .06, u) + .03 * math.exp(-k * 5) * on * math.sin(k * 40))
        return {}
    return anim


def s_crowd(S, T):
    """Nobody touched it. In the water was gas that wanted out. Inside the neck: a crowd of bubbles with small round eyes pushes and squeezes up against the stopper; it lifts a hair, falls, lifts."""
    K.world((.02, .06, .035), 1)
    H_.gradient((0, 7, 0), (30, 18), [(0, (.01, .08, .04)), (.5, (.10, .34, .12)), (1, (.45, .66, .22))], 1.)
    K.light("AREA", (-2, -2.6, 2.4), 95, (1, .82, .50), 1.6, (0, 0, .2))
    K.light("AREA", (2.2, -1.6, .2), 50, (.40, 1, .70), 1.4, (0, 0, .1))
    gl = L.mat("nkg", (.80, .95, .75), .02, coat=1., alpha=.10)
    V.lathe("nk", [(1.9, -1.9), (1.62, -1.1), (1.05, -.55), (.74, -.15), (.66, .5), (.66, 1.05), (.78, 1.10), (.78, 1.25)], gl, None, n=90).visible_shadow = False
    ST = K.empty("stp", (0, 0, 1.18))
    V.lathe("sp", [(0, -.30), (.56, -.30), (.64, -.02), (.90, .0), (.92, .34), (.75, .44), (0, .46)], L.mat("fst2", (.045, .050, .036), .55, bump=.3, bscale=6), ST, n=70)
    bm = K.pbr("bbm", (.62, 1, .66), .06, coat=1., alpha=.34, emit=(.5, 1, .55), es=.14)
    q = random.Random(9)
    BB = []
    for i in range(30):
        r = q.uniform(.15, .27)
        E = K.empty("bb", (0, 0, 0))
        o = K.prim("uv_sphere", "bb", bm, E, radius=1, segments=44, ring_count=28)
        o.visible_shadow = False
        Y = Q.eyes(E, .30, .33, -.72, .16)
        BB.append((E, Y, r, i * 2.4 + q.uniform(-.3, .3), q.uniform(.3, 1), i / 30))

    def anim(t, lt, u):
        pu = max(0, math.sin(lt * 3.4)) ** 3
        ST.location.z, ST.rotation_euler.y = 1.18 + .10 * pu * (1 + u), .05 * math.sin(lt * 21) * pu
        for i, (E, Y, r, a, d, p) in enumerate(BB):
            z = lerp(-1.75, .80, p ** .8) + .05 * pu * p + .03 * math.sin(lt * 5 + a)
            w = float(np.interp(z, [-1.9, -1.1, -.55, -.15, .5], [1.75, 1.45, .92, .60, .54])) - r
            x, y = w * d ** .6 * math.cos(a + .25 * math.sin(lt + a)), min(.25, w * d ** .6 * math.sin(a)) * .8
            E.location = (x + .015 * math.sin(lt * 31 + i), y, z)
            sq = .12 * pu * p + .05 * math.sin(lt * 7 + a)
            E.scale = (r * (1 + sq), r * (1 + sq), r * (1 - sq))
            E.rotation_euler = (0, .2 * math.sin(lt * 3 + a), 0)
            for k_, (e, pp) in enumerate(Y):
                e.scale = (1, 1, .08 if (t * .9 + a) % 3 < .09 else 1)
                e.rotation_euler = (-.55, 0, -.45 * x)
        cam((lerp(-1.3, 1.0, u), lerp(-4.4, -3.7, u), lerp(-.6, .55, u)), (0, 0, lerp(-.15, .35, u)), 32, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_think(S, T):
    """Water with gas in it? This reminds me of something... He thinks so hard that he does not see how behind his back his own bag shines green and hops."""
    W_ = L.Country("day", c=(0, 12), r=(11, 9), seed=6., grass=900, clear=((-3, 3), (-9, 2.4)))
    h0 = W_.h(-.35, 0)
    b = L.burghi()
    BG, B = bag((.72, .25, W_.h(.72, .25)))

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        B.set(t, .75)
        hp = seg(u, .30, .40)
        h = abs(math.sin(lt * 6.5)) * hp
        BG.location.z = W_.h(.72, .25) + .10 * h
        BG.rotation_euler = (.05 * math.sin(lt * 13) * hp, .10 * math.sin(lt * 6.5) * hp, .2)
        bu(T, t, lt, b, -.35, 0, .10, z=h0, look=(.5 * math.sin(lt * 1.3), .8), wide=.2, brow=.5, tilt=.14 * math.sin(lt * 1.1), arms=(1.0, 2.45 + .06 * math.sin(lt * 6)), blink=lt - 1.7)
        L.visor(0)
        cam((lerp(-1.0, .5, u), lerp(-3.4, -3.0, u), h0 + lerp(1.35, 1.05, u)), (lerp(-.15, .12, u), 0, h0 + lerp(1.05, .92, u)), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def bag(loc):
    """The leather tool bag with the fizzy bottle in it."""
    BG = K.empty("bag", loc)
    lt_ = Q.mat("lth", (.24, .10, .03), .6, bump=.4, bscale=24)
    V.lathe("bg", [(0, .0), (.30, .0), (.34, .03), (.35, .20), (.33, .34), (.315, .35), (.32, .20), (.30, .05), (0, .04)], lt_, BG, n=60, sy=.62)
    for s in (-1, 1):
        K.tube("bg", [(-.16, s * .20, .33), (-.12, s * .26, .50), (.12, s * .26, .50), (.16, s * .20, .33)], .016, lt_, BG)
    B = L.Bottle(BG, 1.25)
    B.E.location, B.E.rotation_euler = (.03, 0, .10), (0, .16, 0)
    K.light("POINT", (.03, -.32, .62), 7, (.25, 1, .60), .1, None, BG).visible_glossy = False
    return BG, B


def s_take(S, T):
    """Take out your bottle, Burghi. Ziad's look over the shoulder, his open hand; far behind it, very small, the robot who hides the bag behind his back."""
    W_ = L.Country("day", c=(0, 13), r=(12, 9), seed=6., grass=900, clear=((-3, 3), (-9, 3.2)))
    z = L.ziad((-.40, -.25, W_.h(-.4, -.25)), .55)
    b = L.burghi()
    BG, B = bag((2.1, 2.35, W_.h(2.1, 2.35)))
    h0 = W_.h(-.4, -.25)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        B.set(t, .75)
        k = seg(u, .45, .7)
        bx = 1.62
        BG.location = (bx + .52, 2.30, W_.h(1.7, 2.3) + .06 * abs(math.sin(lt * 7)))
        bu(T, t, lt, b, bx, 2.0, -.35, z=W_.h(bx, 2.), look=(lerp(-.6, .6, k), .1), wide=.8, brow=.8, arms=(1.0, .5), tilt=.05 * math.sin(lt * 4), blink=lt - .7)
        L.visor(0)
        zi(T, t, z, (.52, -.46, 1.10 + .02 * math.sin(lt * 5), -.3, 1.2), None, ease(seg(lt, .05, .45)), brows=-.2, yaw=lerp(.35, .10, k), blink=lt - 1.)
        cam((lerp(-1.1, -.3, u), lerp(-2.9, -2.5, u), h0 + lerp(1.55, 1.40, u)), (lerp(.10, .22, u), 0, h0 + 1.24), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_hug(S, T):
    """My bottle?! What has it done? He holds it to his chest with both claws and turns away from us with it, only his eyes stay; the bottle bubbles like mad."""
    W_ = L.Country("day", c=(1, 12), r=(11, 9), seed=6., grass=900, clear=((-3, 3), (-9, 2.4)), k=1.05)
    h0 = W_.h(0, 0)
    b = L.burghi()
    B = L.Bottle(None, 1.25)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        B.set(t, .9)
        a = lerp(.05, -.55, ease(seg(u, .35, .75))) + .05 * math.sin(lt * 8)
        bu(T, t, lt, b, 0, 0, a, z=h0, look=(.7 * seg(u, .4, .7), .15), wide=1., brow=.9, arms=(1.32, 1.32), tilt=-.08 * seg(u, .4, .7), shake=.25, blink=lt - .9)
        L.visor(0)
        c, s = math.cos(a), math.sin(a)
        x, y = .02, -.42
        B.E.location = (x * c - y * s, x * s + y * c, h0 + .50 + .01 * math.sin(lt * 22))
        B.E.rotation_euler = (0, .12 + .05 * math.sin(lt * 9), a)
        cam((lerp(.8, -.45, u), lerp(-2.9, -2.45, u), h0 + lerp(1.15, 1.3, u)), (0, 0, h0 + 1.02), 31, roll=lerp(.05, -.05, u))
        return {}
    return anim
