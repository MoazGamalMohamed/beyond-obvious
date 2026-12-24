"""FILM 26, scene 15: good night. Quiet at last... and then a hum. It is a belly. And on the sill stands somebody who flew eleven days, with a suitcase."""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_off)), dict(t0=w(0) - .3, f=live(s_quiet)), dict(t0=e(0) + .2, f=live(s_tremble)), dict(t0=w(1) - .3, f=live(s_back)), dict(t0=w(2) - .3, f=live(s_belly)), dict(t0=g(2, .50), f=live(s_inside)),
            dict(t0=w(3) - .3, f=live(s_phone)), dict(t0=w(4) - .3, f=live(s_you)), dict(t0=w(5) - .3, f=live(s_flight)), dict(t0=w(6) - .3, f=live(s_bath)), dict(t0=e(6) + .2, f=live(s_tap)), dict(t0=w(7) - .3, f=live(s_who)),
            dict(t0=w(8) - .3, f=live(s_sill)), dict(t0=w(9) - .3, f=live(s_breakfast))]


def table_lamp(loc):
    E = K.empty("tlp", loc)
    V.lathe("tl", [(0, 0), (.09, 0), (.10, .02), (.03, .05), (.022, .24), (0, .24)], O.BRASS(), E, n=40)
    sh = V.lathe("tl", [(.17, .20), (.10, .40), (.095, .40), (.162, .20)], K.pbr("n_shd", (.70, .30, .06), .8, sss=.3, emit=(1, .45, .10), es=.0), E, n=60)
    K.tube("tl", [(.10, -.02, .20), (.105, -.02, .10)], .004, G.IVOR(), E)
    l = K.light("POINT", (0, -.05, .28), 30, (1, .60, .24), .07, None, E)
    return E, l, sh


def night_table(x=1.05, y=1.1):
    K.prim("cylinder", "nt", O.WOOD(1), None, loc=(x, y, .59), radius=.30, depth=.05, vertices=50, bevel=.01)
    K.tube("nt", [(x, y, 0), (x, y, .58)], .04, O.WOOD(1), None)


def s_off(S, T):
    """Crickets. Burghi in his brass bed, the blanket up to his chin, reaches for the string of the lamp: click, dark, only the moon in the round window."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, .55, 1, pipe=4, window=(1.75, 1.75), lamps=())
    B, bl = G.bed((-.1, 1.25, 0), 0, 1.0)
    b = G.burghi()
    night_table()
    L_, l, sh = table_lamp((1.02, 1.05, .615))
    M_ = K.light("AREA", (1.7, .9, 2.4), 0, (.70, 1, .72), .7, (-.1, 1.2, .7))

    def anim(t, lt, u):
        f(t, .0)
        on = u < .55
        l.data.energy = 34 if on else 0
        M_.data.energy = 10 if on else 26
        r = ease(seg(u, .28, .52)) * (1 - ease(seg(u, .60, .85)))
        bl(t, 1, .20)
        bu(T, t, lt, b, -.1, 1.70, .10, z=.06, look=(.6 * r, .1), wide=lerp(-.2, .1, r), brow=.3, nod=-.75, arms=(1.0, 1.0 + 1.1 * r), blink=lt - .6 if u < .8 else .09)
        b.rotation_euler.x = -.55
        L_.rotation_euler.y = .06 * math.exp(-max(0, u - .55) * 20) * math.sin(60 * u) * (u > .55)
        cam((lerp(-.65, .25, u), lerp(-1.75, -1.35, u), lerp(1.95, 1.65, u)), (lerp(.25, .35, u), 1.4, lerp(.95, 1.02, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_quiet(S, T):
    """At last... quiet. The face from above on the pillow, blissful, moonlight; the cap goes up and down with the breath."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, .55, 1, pipe=4, window=(1.75, 1.75), lamps=())
    B, bl = G.bed((-.1, 1.25, 0), 0, 1.0)
    b = G.burghi()
    K.light("AREA", (1.5, .3, 2.6), 30, (.70, 1, .72), .7, (-.1, 1.4, .9))
    K.light("AREA", (-1.4, -.4, 1.9), 11, (1, .70, .36), .7, (-.1, 1.4, .9))

    def anim(t, lt, u):
        f(t, .0)
        r = math.sin(2.0 * lt)
        bl(t, 1, .20 + .02 * r)
        bu(T, t, lt, b, -.1, 1.72, .08, z=.06 + .015 * r, look=(0, .1), wide=-.4, brow=.4, nod=-.5 + .03 * r, arms=(.9, .9), blink=lt - .7 if u < .5 else .09)
        b.rotation_euler.x = -.55
        cam((lerp(.55, .05, u), lerp(-.35, -.15, u), lerp(2.05, 1.90, u)), (-.08, 1.50, 1.12), 25, roll=lerp(.12, .0, u))
        return {}
    return anim


def s_tremble(S, T):
    """A hum. In the glass on the night table the water draws rings; behind it, out of focus of nothing, two big eyes open in the dark."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, .55, 1, pipe=4, lamps=())
    night_table(.35, .75)
    g_, L_ = G.glass((.32, .62, .615), 1.35)
    B, bl = G.bed((-.75, 1.45, 0), 0, 1.0)
    bl(0, 1, .2)
    b = G.burghi()
    K.light("AREA", (1.2, -.3, 1.9), 22, (.70, 1, .72), .6, (.1, 1.0, .85))
    K.light("AREA", (-1.3, -.4, 1.6), 11, (1, .70, .36), .7, (-.2, 1.2, .8))

    def anim(t, lt, u):
        f(t, .8)
        g_.location.x = .32 + .0016 * math.sin(47 * t)
        L_.set(t, 0, .045 * (.5 + .5 * math.sin(2.1 * t)) + .012)
        k = ease(seg(u, .55, .66))
        bu(T, t, lt, b, -.42, 1.55, .25, z=lerp(-.22, .02, k), look=(.6, -.3), wide=k, brow=-.6, tilt=.05, arms=(1.0, 1.0), blink=.09 if u < .55 else 9)
        cam((lerp(.62, .36, u), lerp(-.35, -.15, u), lerp(1.02, .92, u)), (lerp(.24, .10, u), .95, lerp(.80, .88, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_back(S, T):
    """Ziad! Our neighbour is back! Burghi stands on the mattress, the blanket as a cape, bounces and rings a little bell."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, .9, 1, pipe=4, window=(1.75, 1.75), lamps=((-1.55, 1.2, 2.55),))
    B, bl = G.bed((-.1, 1.25, 0), 0, 1.0)
    b = G.burghi()
    BL = K.empty("bel", (0, 0, 0))
    V.lathe("be", [(0, .13), (.03, .125), (.045, .07), (.075, .0), (.068, .0), (.04, .065), (0, .115)], O.GOLD(), BL, n=40)
    K.tube("be", [(0, 0, .12), (0, 0, .22)], .014, O.WOOD(1), BL)

    def anim(t, lt, u):
        f(t, 1.)
        j = abs(math.sin(5.2 * lt))
        bl(t, .25, .02)
        bu(T, t, lt, b, .0, 1.15, .12 * math.sin(4 * lt), z=.55 + .20 * j, look=(.5 * math.sin(3 * lt), .1), wide=.8, brow=-.4, tilt=.10 * math.sin(5.2 * lt), arms=(2.5, 2.4 + .4 * math.sin(14 * lt)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        BL.location, BL.rotation_euler = O.claw(1) + Vector((0, -.02, -.16)), (0, .7 * math.sin(14 * lt), 0)
        cam((lerp(.75, -.45, u), lerp(-1.65, -1.40, u), lerp(1.05, 1.35, u)), (.0, 1.2, lerp(1.45, 1.55, u)), 19, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_belly(S, T):
    """This is your belly, Burghi. Ziad kneels... no: stands with a doctor's tube at Burghi's round belly and looks at us; the belly shivers."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, .95, 2, pipe=4, lamps=((-1.55, 1.2, 2.6), (1.4, .9, 2.6)))
    b, z = G.burghi(), G.ziad()
    ST = K.empty("sth", (0, 0, 0))
    K.prim("cylinder", "sh", O.BRASS(), ST, rot=(PI / 2, 0, 0), radius=.055, depth=.03, vertices=40, bevel=.008)
    TB = {}
    nn, mm = 40, 10
    TU = K.mesh("tu", [(0, 0, 0)] * (nn * mm), [(i * mm + j, i * mm + (j + 1) % mm, (i + 1) * mm + (j + 1) % mm, (i + 1) * mm + j) for i in range(nn - 1) for j in range(mm)], G.RUST(), None)

    def tube(P0, P1, P2, P3, r=.013):
        s = np.linspace(0, 1, nn)[:, None]
        P = (1 - s) ** 3 * P0 + 3 * (1 - s) ** 2 * s * P1 + 3 * (1 - s) * s ** 2 * P2 + s ** 3 * P3
        d = np.gradient(P, axis=0)
        d /= np.linalg.norm(d, axis=1)[:, None]
        a = np.cross(d, (0, 1, .01))
        a /= np.linalg.norm(a, axis=1)[:, None] + 1e-9
        c = np.cross(d, a)
        an = 2 * PI * np.arange(mm) / mm
        A.put(TU, (P[:, None] + r * (a[:, None] * np.cos(an)[None, :, None] + c[:, None] * np.sin(an)[None, :, None])).reshape(-1, 3))

    def anim(t, lt, u):
        f(t, .5)
        h = .5 + .5 * math.sin(2.1 * t)
        bu(T, t, lt, b, .42, .85, -.20, z=.05, look=(-.4, lerp(.1, -.9, ease(seg(u, .35, .5)))), wide=.6, brow=-.4, tilt=.03 * math.sin(31 * t) * h, nod=.12 * ease(seg(u, .35, .5)), arms=(1.5, 1.5), blink=lt - .8)
        B = bpy.data.objects["b_body"]
        B.scale = (1 + .025 * math.sin(33 * t) * h, 1 + .02 * math.sin(33 * t) * h, 1 - .02 * math.sin(33 * t) * h)
        bpy.context.view_layer.update()
        p = B.matrix_world.translation + Vector((-.12, -.27, .20))
        z.location, z.rotation_euler = (-.52, .95, 0), (0, 0, .55)
        zi(T, t, z, A.grip(z, p + Vector((-.06, -.02, .02)), -.1, .8), None, 1, yaw=.15, pitch=.16, brows=.7, lids=.15, blink=lt - 1.2)
        ST.location, ST.rotation_euler = p, (0, 0, -.45)
        hd = Vector((-.45, .72, 1.40))
        tube(np.array(p + Vector((0, -.02, 0))), np.array(p + Vector((-.15, -.25, -.30))), np.array(hd + Vector((0, -.25, -.55))), np.array(hd))
        cam((lerp(-.75, .25, u), lerp(-1.65, -1.25, u), lerp(1.45, 1.25, u)), (-.02, .9, 1.12), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_inside(S, T):
    """You have eaten all the soup. Inside the belly: a round copper boiler room, and in it the soup swings from wall to wall, with carrots, and a tiny Burghi wave rider: the parsley surfs."""
    A.air("night26", .9, (0, 1, 1))
    m = G.COP()
    n, k_ = 90, 46
    V_ = [(1.5 * math.sin(PI * j / k_) * math.cos(2 * PI * i / n), 1.2 + 1.5 * math.sin(PI * j / k_) * math.sin(2 * PI * i / n), 1.1 + 1.3 * math.cos(PI * j / k_)) for j in range(k_ + 1) for i in range(n)]
    F_ = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k_) for i in range(n) if not (.62 < (i + .5) / n < .88 and 5 < j < 42)]
    K.mesh("in", V_, F_, m, None)
    for j in (12, 23, 34):
        r = 1.485 * math.sin(PI * j / k_)
        for i in range(44):
            a = 2 * PI * i / 44
            if .62 < i / 44 < .88:
                continue
            K.prim("uv_sphere", "rv", O.BRASS(), None, loc=(r * math.cos(a), 1.2 + r * math.sin(a), 1.1 + 1.285 * math.cos(PI * j / k_)), radius=.032, segments=14, ring_count=8)
    L_ = G.Liquid(1.37, .02, .0, K.pbr("n_sou", (.62, .245, .035), .10, coat=1., bump=.15, bscale=12), E := K.empty("sln", (0, 1.2, .62)))
    SK = V.lathe("sk", [(1.36, -.02), (1.18, -.30), (.95, -.62), (0, -.85)], K.pbr("n_sou", (.62, .245, .035), .10, coat=1., bump=.15, bscale=12), E, n=90)
    C_ = G.Crumbs(L_, E, 26, 3, 3.6)
    G_ = [K.prim("torus", "gr", (O.BRASS(), G.RUST(), O.WOOD(0))[i], None, loc=((-.62, .05, .70)[i], 2.45, (1.75, 1.95, 1.70)[i]), rot=(PI / 2, 0, 0), major_radius=(.20, .27, .18)[i], minor_radius=.045, major_segments=12, minor_segments=6) for i in range(3)]
    DP = W.Dots(160, (.75, .32, .05), .2, "n_dps")
    q = np.random.default_rng(3).random((160, 5))
    K.light("POINT", (0, .6, 2.0), 85, (1, .66, .28), .15)
    K.light("AREA", (0, -1.2, 2.2), 40, (1, .84, .55), 1., (0, 1.2, .8))

    def anim(t, lt, u):
        a = .30 * math.sin(4.2 * t)
        L_.set(t, a)
        C_.set(t, a)
        SK.rotation_euler.y = -math.atan(a / 1.37) * .5
        for i, o in enumerate(G_):
            o.rotation_euler.y = (1, -1, 1)[i] * 1.4 * t
        s = np.sign(a) if a else 1
        g_ = (q[:, 0] + 1.34 * t) % 1
        sd = np.where(q[:, 1] > .5, 1., -1.)
        DP.set(np.column_stack([sd * (1.1 - .7 * g_ * q[:, 2]), 1.2 + .8 * (q[:, 3] - .5), .80 + 1.5 * g_ * (.5 + .5 * q[:, 4]) - 1.7 * g_ ** 2]), .010 + .02 * q[:, 4] ** 2)
        cam((lerp(-.30, .25, u), lerp(-.30, -.10, u), lerp(1.62, 1.45, u)), (0, 1.5, lerp(.92, .88, u)), 17, roll=.07 * math.sin(4.2 * t))
        return {}
    return anim


def s_phone(S, T):
    """My belly shakes the planet?! I must call the penguin! Burghi whirls with the candlestick telephone; behind him in a round picture window of ice the penguin already holds his receiver at a distance."""
    import f2102_norails as f2
    import f513_ice as f5
    f = G.flat((.30, .115, .030), 2, 2.6, 24, 1., 3, pipe=5, lamps=((-1.55, 1.0, 2.7), (1.4, .9, 2.7)))
    b = G.burghi()
    E, H = f2.phone((0, 0, 0), 1.5)
    H.scale = (1.5,) * 3
    # the other end of the line: a round hole in the wall with ice
    x0, z0 = 1.08, 1.42
    K.prim("cylinder", "hl", K.pbr("n_icb", (.045, .22, .18), .6, emit=(.03, .16, .13), es=.5), None, loc=(x0, 2.55, z0), rot=(PI / 2, 0, 0), radius=.60, depth=.03, vertices=80)
    K.prim("torus", "hl", O.BRASS(), None, loc=(x0, 2.50, z0), rot=(PI / 2, 0, 0), major_radius=.62, minor_radius=.05, major_segments=90)
    K.prim("ico_sphere", "hl", G.SNOW(), None, loc=(x0, 2.45, z0 - .56), scale=(.42, .10, .12), subdivisions=4)
    P = f5.Penguin((x0, 2.34, z0 - .50), -.4, .95)
    e2, h2 = f2.phone((9, 9, -5))
    for o in O.under(e2):
        o.hide_render = True

    def anim(t, lt, u):
        f(t, .5)
        k = ease(seg(u, .38, .50))
        bu(T, t, lt, b, -.35, .85, lerp(.0, .35, k), z=.05 + .05 * abs(math.sin(6 * lt)) * (1 - k), look=(lerp(0, .6, k), lerp(-.7, .1, k)), wide=.9, brow=lerp(-.6, .3, k), tilt=.09 * math.sin(6 * lt), arms=(lerp(1.0, 1.7, k), lerp(1.0, 2.5, k)), blink=lt - 1.3)
        bpy.context.view_layer.update()
        E.location = O.claw(-1) + Vector((.0, -.04, -.18))
        H.location, H.rotation_euler = O.claw(1) + Vector((-.02, -.02, .03)), (0, .25, 0)
        for o in O.under(E) + O.under(H):
            o.hide_render = k < .05
        P.pose(t, (-.6, -.1), .7, (1.4, .3), .05 * math.sin(3 * t), .15, 0, .02 * abs(math.sin(5 * t)), lt - 1.7)
        h2.location, h2.rotation_euler = (x0 - .40, 2.10, z0 + .02), (0, -.4, 0)
        cam((lerp(-.75, .25, u), lerp(-1.65, -1.35, u), lerp(1.25, 1.42, u)), (lerp(-.10, .20, u), 1.2, 1.25), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_you(S, T):
    """And you: what was the strangest sound that woke you in the night? Ziad at the open window, night town outside, leans to us, puts a hand to his ear."""
    A.air("night26", .95, (0, 1, 1.2))
    st = O.stars(500, 260, up=True)
    q = random.Random(12)
    for i in range(26):
        x = -7 + .56 * i
        h = q.uniform(1.0, 2.7)
        y = 9 + q.uniform(-1, 2)
        K.prim("cube", "cy", mat("n_cy%d" % (i % 3), ((.10, .075, .035), (.045, .085, .060), (.13, .07, .035))[i % 3], .9), None, loc=(x, y, h / 2), scale=(.30, .4, h / 2), size=2)
        K.prim("cone", "cy", G.RUST(), None, loc=(x, y, h + .22), rot=(0, 0, PI / 4), radius1=.44, radius2=.02, depth=.45, vertices=4)
        for j in range(int(h / .42)):
            for s in (-1, 1):
                if q.random() < .30:
                    K.prim("cube", "cy", O.AMB(2.2), None, loc=(x + s * .13, y - .41, .25 + .42 * j), scale=(.05, .01, .09), size=2)
    K.prim("uv_sphere", "mo", K.pbr("n_mo", (.9, .74, .40), .8, emit=(1, .72, .30), es=1.1, bump=.6, bscale=9), None, loc=(3.4, 16, 5.4), radius=.75, segments=60, ring_count=40)
    c = mat("n_wp.10.12", (.105, .125, .042), .92, bump=.35, bscale=24)
    for x, z, a, h in ((-4.95, 2.7, 4.0, 2.7), (4.95, 2.7, 4.0, 2.7), (0, .36, 1.0, .36), (0, 4.0, 1.0, 1.4)):
        K.prim("cube", "wl", c, None, loc=(x, 1.75, z), scale=(a, .08, h), size=2)
    for x in (-.97, .97):
        K.prim("cube", "wf", O.WOOD(1), None, loc=(x, 1.68, 1.66), scale=(.05, .12, .96), size=2, bevel=.01)
        K.prim("cube", "wf", O.WOOD(1), None, loc=(x * 1.42, 1.32, 1.66), rot=(0, 0, x * .9), scale=(.44, .025, .92), size=2, bevel=.01).hide_render = True
    for z, w in ((.74, .22), (2.60, .13)):
        K.prim("cube", "wf", O.WOOD(1), None, loc=(0, 1.64, z), scale=(1.06, w, .04), size=2, bevel=.01)
    for s in (-1, 1):
        o = O.curtain(*sorted((s * .80, s * 1.45)), 1.50, 2.75, .25, col=(.30, .10, .020), n=50, folds=.16, name="cr%d" % s)
    z = G.ziad()
    O.lamp((-.9, .5, 2.75), 1., 60)
    O.key(1., (0, 1, 1.3))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .48, .62))
        z.location, z.rotation_euler = (-.10, 1.02 - .10 * k, 0), (0, 0, .10)
        zi(T, t, z, (.12, -.40, 1.18, -.2, .8) if u < .5 else None, A.grip(z, Vector((-.27, .86 - .10 * k, 1.47)), .1, .7) if u >= .5 else None, 1, yaw=.05, pitch=.02, brows=.7, lean=.10 * k, tilt=.12 * k, blink=lt - .9)
        cam((lerp(.70, -.05, u), lerp(-1.15, -.70, u), lerp(1.55, 1.48, u)), (lerp(.12, .0, u), 1.1, 1.38), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


class Flyer:
    """The traveller on the wing: long pointed wings that beat, long bill, the legs drawn back, the scarf in the wind, the case under the belly. set(t)."""

    def __init__(self, s=1.):
        E = self.E = K.empty("fly", (0, 0, 0))
        E.scale = (s,) * 3
        m, d = K.pbr("n_wa", (.46, .24, .095), .85, bump=.9, bscale=26, col2=(.22, .115, .045), cscale=14), K.pbr("n_wb", (.17, .095, .045), .85, bump=.9, bscale=30)
        K.prim("ico_sphere", "fy", m, E, scale=(.27, .115, .11), subdivisions=5)            # flies to +x
        K.prim("ico_sphere", "fy", m, E, loc=(.31, 0, .065), scale=(.095, .07, .07), subdivisions=5)
        K.tube("fy", [(.18, 0, .02), (.26, 0, .05), (.31, 0, .06)], .07, m, E, [1.2, .95, .8])
        K.tube("fy", [(.38, 0, .055), (.52, 0, .035), (.66, 0, .045), (.76, 0, .075)], .016, K.pbr("n_wbi", (.62, .25, .06), .4, coat=.5), E, [1.1, .85, .6, .3])
        for y in (-1, 1):
            K.prim("uv_sphere", "fy", G.IVOR(), E, loc=(.335, y * .052, .085), radius=.028, segments=20, ring_count=12)
            K.prim("uv_sphere", "fy", G.INK(), E, loc=(.347, y * .073, .087), radius=.014, segments=14, ring_count=8)
            K.tube("fy", [(-.20, y * .035, -.04), (-.36, y * .035, -.03), (-.50, y * .03, -.045)], .009, G.INK(), E)
        K.mesh("fy", [(-.24, -.05, .01), (-.24, .05, .01), (-.42, .075, .015), (-.42, -.075, .015)], [(0, 1, 2, 3)], d, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
        c = O.case(.62, (.30, .11, .030))
        c.parent, c.location = E, (.0, 0, -.33)
        K.tube("fy", [(-.03, 0, -.10), (0, 0, -.13), (.03, 0, -.10)], .008, G.INK(), E)
        self.n, self.k = 26, 9
        self.W = [(K.mesh("fw", [(0, 0, 0)] * (26 * 9), [(j * 26 + i, j * 26 + i + 1, (j + 1) * 26 + i + 1, (j + 1) * 26 + i) for j in range(8) for i in range(25)], d if s_ > 0 else d, E), s_) for s_ in (-1, 1)]
        for o, _ in self.W:
            o.modifiers.new("s", "SOLIDIFY").thickness = .012
        self.S = K.mesh("fs", [(0, 0, 0)] * 60, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(29)], G.SAFF(), E)
        self.S.modifiers.new("s", "SOLIDIFY").thickness = .008
        K.prim("torus", "fs", G.SAFF(), E, loc=(.215, 0, .035), rot=(0, 1.2, 0), major_radius=.075, minor_radius=.024, major_segments=40)

    def set(self, t, w_=7.):
        u, v = np.meshgrid(np.linspace(0, 1, self.n), np.linspace(0, 1, self.k))
        c = .20 * (1 - u ** 2.2) + .012
        x0 = .13 + .10 * np.sin(PI * np.minimum(1, u * 1.5)) * (u < .67) + 0 - .34 * np.clip(u - .35, 0, 1) ** 1.3
        x = x0 - c * v
        a = .55 * math.sin(w_ * t)
        z = .05 + np.sin(a) * .62 * u + .30 * math.sin(w_ * t - 1.1) * np.clip(u - .4, 0, 1) ** 1.5 + .03 * np.sin(PI * v)
        y = .06 + .80 * u * math.cos(a)
        for o, s in self.W:
            A.put(o, np.stack([x, s * y, z], -1).reshape(-1, 3))
        q = np.linspace(0, 1, 30)
        yy, zz = .05 * np.sin(8 * q - 9 * t) * q, .10 + .06 * np.sin(6 * q - 8 * t) * q
        A.put(self.S, np.stack([np.repeat(.18 - .62 * q, 2), np.repeat(yy, 2) + .02, np.column_stack([zz - .035, zz + .035]).ravel()], -1))


def s_flight(S, T):
    """Tell us, and follow us; for in the next film a traveller flew for eleven days and did not land even once! The bird beats its wings over an endless sea; sun and moon roll over the sky eleven times, the light changes from honey to green night."""
    A.air("fjord26", .55, (0, 2, 1.4))
    n, m = 200, 110
    X_, Y_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m) ** 2.2)
    Y0 = -1 + 60 * Y_
    X0 = X_ * (5 + .9 * (Y0 + 1))
    WT = K.mesh("wt", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], G.WATER(), None)
    B = Flyer(1.5)
    SU = K.prim("uv_sphere", "sun", K.pbr("n_sun", (1, .62, .14), .6, emit=(1, .50, .08), es=1.4), None, radius=1.7, segments=50, ring_count=30)
    MO = K.prim("uv_sphere", "mo", K.pbr("n_mo", (.9, .74, .40), .8, emit=(1, .72, .30), es=1.1, bump=.6, bscale=9), None, radius=1.1, segments=50, ring_count=30)
    L_ = K.light("SUN", (0, 10, 10), 2, (1, .72, .34), .04, (0, 0, 0))
    K.light("AREA", (-1.5, -2.2, 3.0), 120, (1, .84, .55), 1.5, (0, 2, 1.4))

    def anim(t, lt, u):
        x = X0 + 0
        z = .05 * np.sin(1.7 * (X0 + 5.5 * lt) + .8 * Y0) + .035 * np.sin(2.9 * (X0 + 5.5 * lt) - 1.3 * Y0 + 2 * t)
        A.put(WT, np.stack([x, Y0, z], -1).reshape(-1, 3))
        k = seg(u, .30, 1.)
        ph = 2 * PI * 11 * k / 2 + 1.0
        SU.location = (-20 * math.cos(ph), 46, 13 * math.sin(ph) + 1)
        MO.location = (20 * math.cos(ph), 46, -13 * math.sin(ph) + 1)
        d = .5 + .5 * math.tanh(3 * math.sin(ph))
        L_.data.energy, L_.data.color = lerp(.35, 2.4, d), (lerp(.55, 1, d), lerp(1, .74, d), lerp(.72, .36, d))
        B.E.location = (lerp(-.55, .25, u), 2.0, 1.45 + .07 * math.sin(3.5 * t))
        B.E.rotation_euler = (.12 * math.sin(1.3 * t), -.05 + .05 * math.sin(3.5 * t), .12)
        B.set(t, 9.)
        cam((lerp(.95, -.35, u), lerp(-.75, -.45, u), lerp(1.05, 1.75, u)), (lerp(-.15, .10, u), 2.0, lerp(1.50, 1.42, u)), 20, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_bath(S, T):
    """Eleven days without a bathroom?! Burghi, legs... wheel together, a roll of paper and a rubber duck in his arms, horrified in front of a door."""
    f = G.flat((.045, .12, .085), 0, 2.6, 24, 1.05, 4, pipe=5, lamps=((-1.55, 1.0, 2.7), (1.4, .9, 2.7)))
    D = G.Door((.75, 2.45, 0), (.46, .13, .025))
    e = K.empty("sgd", (0, -.02, -.055), D.S)                                     # a little tub on the sign
    K.tube("sg", [(-.13, 0, .04), (-.11, 0, -.02), (-.05, 0, -.05), (.05, 0, -.05), (.11, 0, -.02), (.13, 0, .04)], .009, G.INK(), e)
    K.tube("sg", [(-.15, 0, .045), (.15, 0, .045)], .008, G.INK(), e)
    for x, z in ((-.05, .085), (.0, .11), (.05, .085)):
        K.prim("torus", "sg", G.INK(), e, loc=(x, 0, z), rot=(PI / 2, 0, 0), major_radius=.014, minor_radius=.004, major_segments=20)
    b = G.burghi()
    R_ = K.empty("rol", (0, 0, 0))
    K.prim("cylinder", "rl", G.IVOR(), R_, rot=(0, PI / 2, 0), radius=.10, depth=.18, vertices=50, bevel=.008)
    K.prim("cylinder", "rl", O.WOOD(0), R_, rot=(0, PI / 2, 0), radius=.035, depth=.185, vertices=30)
    K.mesh("rl", [(-.09, -.100, 0), (.09, -.100, 0), (.09, -.115, -.34), (-.09, -.115, -.34)], [(0, 1, 2, 3)], G.IVOR(), R_, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .003
    DK = O.duck(1.0)
    DK = DK[0] if isinstance(DK, tuple) else getattr(DK, "E", DK)

    def anim(t, lt, u):
        f(t, .4)
        bu(T, t, lt, b, -.15, .80, .10, z=.05 + .012 * math.sin(26 * t), look=(.05, .1), wide=1, brow=-1, tilt=.05 * math.sin(13 * t), arms=(1.75, 1.75), blink=9)
        bpy.context.view_layer.update()
        R_.location, R_.rotation_euler = O.claw(1) + Vector((.02, -.06, .13)), (0, .1, .2)
        DK.location = O.claw(-1) + Vector((-.02, -.05, .10))
        cam((lerp(-.65, .10, u), lerp(-1.35, -.95, u), lerp(1.45, 1.22, u)), (lerp(.10, -.05, u), .9, 1.18), 21, roll=lerp(.05, -.06, u))
        return {}
    return anim


def pane(x=0., y=1.9, w=.95, z0=.95, z1=2.35):
    """The window of the last shots, closed: frame, cross, glass, sill, wall round it; night behind."""
    c = mat("n_wp.10.12", (.105, .125, .042), .92, bump=.35, bscale=24)
    for a, b, p, q in ((x - 6, x - w, 0, 5.4), (x + w, x + 6, 0, 5.4), (x - w, x + w, 0, z0), (x - w, x + w, z1, 5.4)):
        K.prim("cube", "wl", c, None, loc=((a + b) / 2, y, (p + q) / 2), scale=((b - a) / 2, .08, (q - p) / 2), size=2)
    F = K.empty("wfr", (x, y - .02, 0))
    for s in (-1, 0, 1):
        K.prim("cube", "wf", O.WOOD(1), F, loc=(s * (w - .03), 0, (z0 + z1) / 2), scale=(.05 if s else .025, .09 if s else .04, (z1 - z0) / 2), size=2, bevel=.01)
    for z, h in ((z0, .05), (z0 + .62 * (z1 - z0), .025), (z1, .05)):
        K.prim("cube", "wf", O.WOOD(1), F, loc=(0, 0, z), scale=(w - .002, .087 if h > .03 else .037, h), size=2, bevel=.01)
    K.prim("cube", "wf", O.WOOD(0), None, loc=(x, y + .22, z0 - .02), scale=(w + .08, .26, .03), size=2, bevel=.01)          # the sill outside
    G_ = X.thin(K.prim("cube", "gl", K.pbr("n_pan", (.90, 1, .92), .02, coat=1., alpha=.08), F, loc=(0, .0, (z0 + z1) / 2), scale=(w, .003, (z1 - z0) / 2), size=2))
    return F


def moon(loc=(1.9, 14, 5.2), r=.8):
    K.prim("uv_sphere", "mo", K.pbr("n_mo", (.9, .74, .40), .8, emit=(1, .72, .30), es=1.1, bump=.6, bscale=9), None, loc=loc, radius=r, segments=60, ring_count=40)


def s_tap(S, T):
    """Tap, tap, tap. The window from inside, close: against the big moon a dark long bill comes in from the side and taps on the glass."""
    A.air("night26", .8, (0, 1, 1.5))
    st = O.stars(500, 260, up=True)
    pane()
    moon((.75, 14, 3.0), 1.7)
    W_ = G.Wader((1.25, 2.22, .97), 1.35, -1.25, False)
    K.light("AREA", (-1.2, -.6, 2.3), 22, (1, .70, .36), .9, (0, 1.9, 1.5)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .02, .28))
        n = 0
        for c in (.42, .57, .72):
            n = max(n, math.exp(-((u - c) / .030) ** 2))
        W_.E.location.x = lerp(1.55, .62, k)
        W_.E.rotation_euler.z = lerp(-1.45, -.95, k)
        W_.set(t, (-.4, 0), .12 + .28 * n, -.15 + .1 * n, 0, (lt - .8) % 2.5)
        s = .006 * n
        cam((lerp(-.45, .05, u) + s * math.sin(60 * t), lerp(.10, .25, u), lerp(1.45, 1.55, u)), (lerp(.05, .22, u), 2.0, 1.60), 24, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_who(S, T):
    """Ziad... who is tapping at the window? The two of them small behind the edge of the bed: first the tip of the cap rises, then the eyes; Ziad next to him; moon stripes on the wall."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, .75, 1, pipe=4, lamps=((-1.55, 1.2, 2.6),))
    B, bl = G.bed((0, .62, 0), PI / 2, 1.05)
    b, z = G.burghi(), G.ziad()
    K.light("SPOT", (.6, -3.2, 2.7), 190, (.72, 1, .74), .05, (0, 1.6, 1.1), angle=34, blend=.2)

    def anim(t, lt, u):
        f(t, .2)
        bl(t, 1, .13)
        k = ease(seg(u, .02, .30))
        bu(T, t, lt, b, -.42, 1.55, .10, z=lerp(-.95, -.38, k), look=(.1, .15), wide=.8, brow=-.8, tilt=.05 * math.sin(3 * lt), arms=(1.5, 1.5), blink=(lt - 1.5))
        q = ease(seg(u, .30, .62))
        z.location, z.rotation_euler = (.42, 1.60, lerp(-1.05, -.52, q)), (0, 0, -.05)
        zi(T, t, z, None, None, 1, yaw=-.15 * (1 - seg(u, .75, .85)), pitch=.05, brows=.8, blink=lt - 2.2)
        cam((lerp(-.45, .25, u), lerp(-1.45, -1.10, u), lerp(1.25, 1.12, u)), (0, 1.4, lerp(.92, 1.0, u)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_sill(S, T):
    """It seems the traveller has arrived. Outside on the sill in the full moonlight: the bird with the long bill, the scarf, the small leather case beside it; it bows."""
    A.air("night26", 1., (0, 2, 1.4))
    st = O.stars(600, 260, up=True)
    pane(0, 1.55, 1.05, .85, 2.45)
    moon((-1.5, 14, 3.4), 1.5)
    q = random.Random(4)
    for i in range(20):
        h = q.uniform(.5, 1.6)
        K.prim("cube", "cy", mat("n_cy%d" % (i % 3), ((.10, .075, .035), (.045, .085, .060), (.13, .07, .035))[i % 3], .9), None, loc=(-6 + .65 * i, 10, h / 2 - .3), scale=(.33, .4, h / 2), size=2)
        if i % 2:
            K.prim("cube", "cy", O.AMB(2.2), None, loc=(-6 + .65 * i, 9.58, h - .6), scale=(.05, .01, .09), size=2)
    W_ = G.Wader((.40, 1.82, .86), 1.35, -.15)
    K.light("AREA", (-.9, .2, 2.2), 26, (1, .74, .40), .8, (0, 1.8, 1.4)).visible_glossy = False
    K.light("AREA", (1.4, 3.4, 2.6), 60, (.70, 1, .74), .9, (0, 1.8, 1.4))

    def anim(t, lt, u):
        st(t)
        n = math.sin(PI * seg(u, .45, .80))
        W_.set(t, (.0, .1), .45 * n, .25 * math.sin(1.4 * lt) * (1 - n), .4 * (u < .2), (lt - .7) % 2.4)
        cam((lerp(-.75, .15, u), lerp(-.55, -.25, u), lerp(1.25, 1.52, u)), (lerp(.30, .34, u), 1.9, 1.48), 23, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_breakfast(S, T):
    """And it has a suitcase! And it asks for breakfast! The bird stands on the table, napkin on, fork in front of it, its case open with a map; Burghi carries in the empty soup bowl and drops his jaw; the crooked house hums."""
    f = G.flat((.30, .115, .030), 2, 2.6, 24, 1.1, 2, pipe=6, lamps=((-1.6, .9, 2.7), (1.6, .9, 2.7)))
    K.prim("cylinder", "tb", O.WOOD(1), None, loc=(.42, .85, .60), radius=.72, depth=.06, vertices=90, bevel=.015)
    K.tube("tb", [(.42, .85, 0), (.42, .85, .58)], .09, O.WOOD(1), None)
    W_ = G.Wader((.40, .98, .63), 1.15, -.25)
    PL = V.lathe("pl", [(0, .012), (.13, .012), (.19, .035), (.195, .030), (.13, .0), (0, .0)], G.IVOR(), None, n=70)
    PL.location = (.34, .52, .632)
    for x, s in ((.08, 1), (.60, 0)):
        K.tube("fk", [(x, .44, .642), (x, .62, .645)], .008, O.BRASS(), None)
        K.prim("cube", "fk", O.BRASS(), None, loc=(x, .66, .645), scale=(.018 if s else .012, .045, .004), size=2, bevel=.003)
    b, z = G.burghi(), G.ziad()
    E, L_ = G.bowl((0, 0, 0), .95)
    for o in O.under(E):
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material.name.startswith("n_sou"):
            o.hide_render = True

    def anim(t, lt, u):
        f(t, .4)
        n = 0
        for c in (.55, .68, .81):
            n = max(n, math.exp(-((u - c) / .035) ** 2))
        W_.set(t, (-.5, .1), .10 + .42 * n, -.35, .5 * (u > .5), (lt - .9) % 2.3)
        PL.location.x = .34 + .012 * n * math.sin(50 * t)
        k = ease(seg(u, .30, .42))
        bu(T, t, lt, b, -.58, .75, .50, z=.05 + .05 * k * abs(math.sin(7 * lt)), look=(.6, .0), wide=lerp(.3, 1, k), brow=-.5, tilt=.07 * math.sin(5 * lt), arms=(1.75, 1.75), blink=lt - 1.1)
        bpy.context.view_layer.update()
        E.location = (O.claw(-1) + O.claw(1)) / 2 + Vector((.02, -.10, -.02))
        E.rotation_euler = (.35 * k, .1 * math.sin(6 * t), 0)
        z.location, z.rotation_euler = (1.42, 1.15, 0), (0, 0, -.50)
        zi(T, t, z, None, None, 1, yaw=-.25, pitch=.05, brows=.6, tilt=-.05, blink=lt - 1.4)
        cam((lerp(.80, .05, u), lerp(-1.85, -1.95, u), lerp(1.35, 1.60, u)), (lerp(.22, .28, u), .9, lerp(1.08, 1.12, u)), lerp(21, 19, u), roll=lerp(-.05, .05, u))
        return {}
    return anim
