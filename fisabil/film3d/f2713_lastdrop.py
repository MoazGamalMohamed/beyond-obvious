"""FILM 27, scene 13: the last drop. Day eleven; butter like a button; a trembling lamp; a cloud that is land; two feet on the sand of Tasmania."""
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
from f2707_engine import Engine
PI = math.pi
SOURCES = [(0, 0, "NPR"), (8, 8, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_stutter)), dict(t0=w(0) - .3, f=live(s_eleven)), dict(t0=g(0, .52), f=live(s_halfw)), dict(t0=w(1) - .3, f=live(s_button)), dict(t0=w(2) - .3, f=live(s_lamp)), dict(t0=w(3) - .3, f=live(s_dont)),
            dict(t0=w(4) - .3, f=live(s_look)), dict(t0=w(5) - .3, f=live(s_cloud)), dict(t0=w(6) - .3, f=live(s_land)), dict(t0=w(7) - .3, f=live(s_shout)), dict(t0=e(7) + .15, f=live(s_down)), dict(t0=w(8) - .3, f=live(s_touch)),
            dict(t0=g(8, .50), f=live(s_shore)), dict(t0=w(9) - .3, f=live(s_arrived))]


def coast(z=-3.3, y=40, seed=3, w=60, snow=False):
    """A long coast with green hills and a white beach. Returns the empty."""
    E = K.empty("cst", (0, y, z))
    n, m = 260, 60
    X_, Y_ = np.meshgrid(np.linspace(-1, 1, n) * w / 2, np.linspace(0, 16, m))
    q = np.random.default_rng(seed)
    Z_ = 0 * X_
    for f, a in ((.13, 2.2), (.31, 1.1), (.8, .45), (1.9, .16), (4.1, .07)):
        p = q.uniform(0, 6.28, 3)
        Z_ += a * np.sin(f * X_ + p[0] + .8 * np.sin(.6 * f * Y_ + p[1])) * np.cos(.5 * f * Y_ + p[2])
    up = np.clip((Y_ - 2.0) / 7, 0, 1) ** 1.2
    H = .22 * np.clip(Y_ / 1.2, 0, 1) - .05 + up * (2.3 + Z_ * .8)
    o = K.mesh("cs", np.stack([X_, Y_ + 1.2 * np.sin(.2 * X_), H], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], P.SAND(), E)
    o.data.materials.append(K.pbr("g_hil", (.075, .20, .045), .9, bump=.9, bscale=3, col2=(.17, .28, .055), cscale=1.2))
    for p in o.data.polygons:
        p.material_index = p.center.y - 1.2 * math.sin(.2 * p.center.x) > 2.3
    return E


def s_stutter(S, T):
    """The engine stutters. In the ribs it is almost dark; the pistons go up, stop, tremble, go down; the stove coughs a spark; the hills of butter are gone."""
    E = Engine(.45, seed=9)
    q = np.random.default_rng(1).random((40, 4))
    D_ = W.Dots(40, (1, .42, .04), 1.2, "spk")

    def anim(t, lt, u):
        c = .5 + .5 * math.sin(2.4 * lt + 1.6 * math.sin(3.1 * lt))
        E.set(lt * .9 + .10 * math.sin(6 * lt), 4.2, .10 + .30 * c * (math.sin(23 * lt) > -.3), .03, .62)
        k = (1.1 * lt) % 1
        D_.set(np.column_stack([.5 * (q[:, 0] - .5) * (1 + 2 * k), 1.8 - 1.0 * k * q[:, 1], .62 + .9 * k * q[:, 2] - .7 * k * k]), .012 * q[:, 3] * (1 - k))
        cam((lerp(1.3, -.5, u), lerp(-2.2, -.9, ease(u)), lerp(.55, 1.05, u)), (0, 1.8, lerp(1.15, .85, u)), 18, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_eleven(S, T):
    """This is his eleventh day. The bird against a huge pale sun; slowly, slowly beat the wings; eleven thin gold strokes stand over the horizon, scratched like on a wall; the last one is drawn now."""
    P.air("sout27", 1.1, (0, 8, 1))
    P.sun((0, 70, 9), 11.)
    sea = P.Sea(-2.6)
    B = P.Bird(3.2, "fly", loc=(0, 8, .9))
    m = K.pbr("g_num", (1, .46, .05), .35, .0, emit=(1, .40, .03), es=.45, coat=.5)
    TK = []
    for i in range(11):
        x = -3.1 + .56 * i + (.35 if i > 4 else 0) + (.35 if i > 9 else 0)
        if i % 5 == 4:
            o = K.prim("cube", "tk", m, None, loc=(x - 1.35, 11.9, 5.0), rot=(0, 1.02, 0), scale=(.045, .03, 1.35), size=2, bevel=.012)
        else:
            o = K.prim("cube", "tk", m, None, loc=(x, 12, 5.0), rot=(0, .05 * math.sin(3 * i), 0), scale=(.045, .03, .75), size=2, bevel=.012)
        TK.append((o, o.scale.copy()))
    K.light("AREA", (-3, 3, 5), 420, (1, .84, .55), 2., (0, 8, 1)).visible_glossy = False

    def anim(t, lt, u):
        sea.set(t, 1.)
        B.set(t, 3.6, 1.0, look=(0, -.4), brow=-.7, blink=(lt - .6) % 1.5, nod=.18, fat=.8, wide=-.2)
        B.E.location = (lerp(1.2, -.8, u), 8, .9 + .10 * math.sin(3.6 * t))
        B.E.rotation_euler = (0, .04 * math.sin(1.7 * t), -PI / 2 + .3)
        k = seg(u, .45, .80)
        for i, (o, s) in enumerate(TK):
            o.scale = (s.x, s.y, s.z * (1 if i < 10 else max(.001, k)))
        cam((lerp(-1.8, 1.1, u), lerp(-.6, .4, u), lerp(-.8, 1.3, u)), (0, 9, lerp(2.6, 2.5, u)), 18, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_halfw(S, T):
    """And half his weight is gone. On the platform scale from Alaska stands the bird: round as a ball... and with every beat of the needle he shrinks; at the half the needle stops; the scarf hangs loose."""
    P.hall(.85, seed=41)
    E, f = P.scale_dial((0, 1.7, 0), 1.0)
    B = P.Bird(1.15, "stand", (0, 1.58, .126), .55, tag=False, seed=1)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .75))
        st = .5 + .5 * math.sin(26 * lt) * (1 - seg(u, .7, .8)) * .06
        f(lerp(.92, .46, k) + (st - .5) * .3, t, 0)
        B.set(t, look=(.4, lerp(.4, -.5, k)), nod=lerp(0, .12, k), fat=lerp(1.75, .80, k), brow=lerp(.3, -.9, k), wide=.3, blink=lt - .7, wind=.2)
        cam((lerp(-1.25, .55, u), lerp(-.9, -.65, u), lerp(.65, 1.05, u)), (0, 1.75, lerp(.95, .98, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_button(S, T):
    """Our engine is empty. One piece of butter is left, as big as a button. Burghi holds it out to us between two claws, very careful; behind him only bare ribs."""
    E = Engine(1.15, seed=9)
    b = P.burghi()
    o = K.prim("cylinder", "btn", P.BUTT(), None, radius=.080, depth=.034, vertices=50, bevel=.008)
    for i in range(4):
        K.prim("cylinder", "btn", mat("g_bth", (.45, .27, .04), .6), o, loc=(.025 * math.cos(PI / 4 + i * PI / 2), .025 * math.sin(PI / 4 + i * PI / 2), .017), radius=.009, depth=.003, vertices=16)

    def anim(t, lt, u):
        E.set(t, 3.2, .35 + .1 * math.sin(9 * t), .0, .6)
        bu(T, t, lt, b, .0, .85, .05, z=.03, look=(.5, -.3), wide=.8, brow=-.9, tilt=.05 * math.sin(3 * lt), nod=.06, arms=(1.2, 1.95 + .04 * math.sin(9 * lt)), blink=lt - 1.)
        bpy.context.view_layer.update()
        o.location, o.rotation_euler = O.claw(1) + Vector((.0, -.09, .09)), (PI / 2 + .15, 0, .1 * math.sin(3 * lt))
        cam((lerp(-.9, .30, u), lerp(-1.2, -.55, u), lerp(1.25, 1.10, u)), (lerp(.0, .16, u), .85, 1.02), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_lamp(S, T):
    """And the lamp trembles. The bulb on its cord: light, dark, light; the wire in it glows like a hair; ribs come out of the night and go again."""
    E = Engine(1., seed=9, dark=True)
    L_, f = P.lampbulb((0, 1.0, 1.62), 1.5)

    def anim(t, lt, u):
        E.set(t, 3., .08, .0, .6)
        fl = max(.03, .42 + .40 * math.sin(11 * lt) * math.sin(4.3 * lt) + .18 * math.sin(37 * lt)) * lerp(1, .55, u)
        f(fl)
        a = .08 * math.sin(2.1 * lt)
        L_.location, L_.rotation_euler = (1.7 * math.sin(a) + .006 * math.sin(50 * t), 1.0, 3.35 - 1.75 * math.cos(a)), (PI, -a, 0)
        cam((lerp(-1.0, .25, u), lerp(-1.1, -.15, ease(u)), lerp(.95, 1.30, u)), (0, 1.0, lerp(1.25, 1.36, u)), 21, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_dont(S, T):
    """Do not go out! Do not go out! Burghi holds both claws round the bulb like round a candle, blows... warms it, begs; its light flickers on his face."""
    E = Engine(1., seed=9, dark=True)
    L_, f = P.lampbulb((0, .62, 1.05), .95)
    b = P.burghi()

    def anim(t, lt, u):
        E.set(t, 3., .06, .0, .6)
        fl = max(.08, .50 + .35 * math.sin(13 * lt) * math.sin(4.1 * lt) + .15 * math.sin(41 * lt))
        f(fl)
        L_.location, L_.rotation_euler = (.0, .48, 1.02 + .01 * math.sin(3 * lt)), (PI, .04 * math.sin(3 * lt), 0)
        bu(T, t, lt, b, .0, 1.02, .0, z=.10, look=(0, .15), wide=1, brow=-1, tilt=.08 * math.sin(7 * lt), nod=.05, arms=(1.5, 1.5), blink=9)
        cam((lerp(.85, -.35, u), lerp(-.65, -.45, u), lerp(.95, 1.25, u)), (.0, .9, 1.12), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_look(S, T):
    """Burghi... look ahead of you. Ziad in the hatch, quiet, one arm stretched forward over the head of the bird, light on his face."""
    P.air("sout27", 1.1, (0, 2.6, 2.9))
    sea, cl = P.Sea(-3.2), P.Clouds(8, 91)
    A_ = P.Ride(b=False, seat=False)
    P.key(1.)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        k = ease(seg(u, .25, .5))
        A_.set(T, t, lt, 3.8, .8, .02, bird=dict(fat=.85), zk=dict(yaw=.05, brows=.7, pitch=-.02), zh=((lerp(.35, .16, k), lerp(-.25, -.66, k), lerp(1.0, 1.36, k), -.9, .3), None))
        cam((lerp(-1.15, -.55, u), lerp(.75, .95, u), lerp(3.45, 3.30, u)), (.0, 2.8, 3.24), 21, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_cloud(S, T):
    """Is this a cloud? Burghi wipes his goggles... pulls the goggles down over his eyes, leans forward; far behind... in his glasses a grey line."""
    P.air("sout27", 1.1, (0, 2, 2.9))
    sea, cl = P.Sea(-3.2), P.Clouds(8, 93)
    A_ = P.Ride(z=False)
    P.key(1.)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        k = ease(u)
        A_.set(T, t, lt, 3.8, .8, .02, bk=dict(y=-.34 - .10 * k, look=(0, .15), wide=lerp(-.4, 1, seg(u, .45, .6)), brow=lerp(-.6, .6, seg(u, .45, .6)), nod=.10, tilt=.07 * math.sin(2 * lt), arms=(2.0, .9), blink=(lt - .3) if u < .5 else 9))
        cam((lerp(.75, -.10, u), lerp(-.25, .35, k), lerp(3.5, 3.34, u)), (.0, 2.0, 3.32), 21, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_land(S, T):
    """No, Burghi. This is land! Over the head of the bird, between the wings: out of the haze come green hills, a white line of surf; the morning opens."""
    P.air("sout27", 1.15, (0, 10, 1))
    P.sun((-16, 150, 20), 8.)
    sea = P.Sea(-3.2)
    E = coast(-3.3, 60, 3, 90)
    A_ = P.Ride(loc=(0, 5.5, .4))
    P.key(1., (0, 6, 1.4))
    K.light("SUN", (-20, 5, 20), 1.4, (1, .88, .62), .02, (0, 60, 0))

    def anim(t, lt, u):
        sea.set(t, -5.)
        E.location.y = lerp(62, 24, ease(u))
        A_.set(T, t, lt, 4.2, .9, .04 * math.sin(t), yaw=PI, bird=dict(fat=.85), bk=dict(look=(0, .1), arms=(1.4, 1.4), nod=-.05))
        cam((lerp(-1.8, .5, u), lerp(1.0, .2, u), lerp(1.4, 3.0, u)), (0, 14, lerp(1.1, .3, u)), 19, roll=lerp(.09, -.03, u))
        return {}
    return anim


def s_shout(S, T):
    """Land! Land! Land! He stands on the seat, tears the cushion from his neck and whirls it over his head; behind him Ziad laughs and raises both arms."""
    P.air("sout27", 1.15, (0, 2.2, 3))
    P.sun((9, 150, 22), 7.)
    sea, cl = P.Sea(-3.2), P.Clouds(8, 95)
    A_ = P.Ride()
    P.key(1.)
    pl = K.prim("torus", "plw", P.SAFF(), None, major_radius=.15, minor_radius=.055, major_segments=40)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        j = abs(math.sin(6 * lt))
        A_.set(T, t, lt, 7., 1., .10 * math.sin(3 * lt), hop=.14 + .16 * j, bird=dict(fat=.85, brow=.6), bk=dict(look=(.2, .2), wide=1, brow=.9, tilt=.12 * math.sin(6 * lt), arms=(2.7, 2.6 + .3 * math.sin(12 * lt)), blink=9),
               zk=dict(yaw=.0, brows=1., pitch=-.05), zh=((.42, -.22, 1.66 + .05 * math.sin(6 * lt), .3, .4), (-.42, -.22, 1.66 - .05 * math.sin(6 * lt), .3, .4)))
        bpy.context.view_layer.update()
        a = 12 * lt
        pl.location, pl.rotation_euler = O.claw(1) + Vector((.16 * math.cos(a), .16 * math.sin(a), .12)), (.3, .2, a)
        cam((lerp(-1.25, .45, u), lerp(-.85, -.70, u), lerp(2.85, 3.45, u)), (0, 2.3, 3.42), 18, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_down(S, T):
    """Wings, slower, slower. From the wet beach: he comes in over the surf, straight at us, legs stretched, tail spread, long shadow first; the sand comes up."""
    P.air("sout27", 1.15, (0, 6, 1))
    P.sun((3, 150, 26), 8.)
    P.mudflat("sout27", 1., seed=42, snow=False)
    E = coast(-.05, 26, 5, 70)
    B = P.Bird(1.9, "fly", loc=(0, 9, 3))

    def anim(t, lt, u):
        k = ease(u)
        B.E.location = (lerp(.8, 0, k), lerp(10.5, 2.4, k), lerp(3.0, .78, k))
        B.E.rotation_euler = (lerp(-.05, -.62, seg(u, .3, .9)), .08 * math.sin(3 * lt) * (1 - u), 0)
        B.set(t, lerp(6, 9, u), lerp(.8, 1.25, u), look=(0, -.4), nod=lerp(0, .6, seg(u, .3, .9)), brow=-.4, wide=.5, fat=.85, blink=9)
        for e, _, q in B.L:
            e.rotation_euler.x = lerp(0, -1.2, ease(seg(u, .3, .7)))
        cam((lerp(-1.0, .55, u), lerp(-1.3, -1.0, u), lerp(.35, .62, u)), (0, lerp(6, 2.2, u), lerp(1.7, .85, u)), 20, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_touch(S, T):
    """On the twenty-fourth of October his feet touched the sand. Close: two black feet over ribbed wet sand; toe, toe, sole; water springs up; two foot prints fill and shine."""
    P.air("sout27", 1.1, (0, 1.3, .2))
    P.sun((7, 150, 24), 8.)
    sea = P.Sea(-.12, y=(4.6, 170))
    n, m = 220, 170
    X_, Y_ = np.meshgrid(np.linspace(-3.4, 3.4, n), np.linspace(-1.2, 6.2, m))
    Zr = .012 * np.sin(24 * Y_ + 2.2 * np.sin(1.3 * X_) + 1.1 * np.sin(3.7 * X_ + 2 * Y_)) - .10 * np.clip((Y_ - 3.4) / 2.4, 0, 1)
    for x0 in (-.11, .11):
        d = np.minimum(np.hypot(X_ - x0, Y_ - 1.20), np.minimum(np.hypot(X_ - x0 - .05, Y_ - 1.10), np.hypot(X_ - x0 + .05, Y_ - 1.10)))
        Zr = Zr - .012 * np.exp(-(d / .06) ** 2)
    K.mesh("snd", np.stack([X_, Y_, Zr], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("g_wsn", (.42, .28, .13), .22, coat=.9, bump=.35, bscale=120), None)
    E = coast(-.3, 30, 7, 70)
    B = P.Bird(1.9, "stand", (0, 1.3, 1.), 0)
    q = np.random.default_rng(5).random((110, 4))
    D_ = W.Dots(110, (.80, .74, .50), .2, "spl")
    K.light("AREA", (-1.8, -.6, 1.8), 70, (1, .84, .55), 1., (0, 1.2, .1)).visible_glossy = False
    P.key(.5, (0, 1.2, .3))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .50))
        B.E.location.z = lerp(.75, .012, k)
        B.set(t, look=(0, -.8), nod=.3, crouch=.45 * math.exp(-((u - .55) / .06) ** 2), fat=.80, brow=-.4, blink=9, wind=.3)
        j = max(0, u - .47) * 3.
        a = 2 * PI * q[:, 0]
        x0 = np.where(np.arange(110) % 2, .11, -.11)
        D_.set(np.column_stack([x0 + .30 * j * np.cos(a) * q[:, 1], 1.16 + .30 * j * np.sin(a) * q[:, 1], .02 + .75 * j * q[:, 2] - 1.4 * j * j]), .009 * q[:, 3] * (0 < j < .7))
        cam((lerp(-.75, .30, u), lerp(-.35, -.15, u), lerp(.42, .26, u)), (0, 1.25, lerp(.36, .20, u)), 30, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_shore(S, T):
    """...the sand of Tasmania. Wide: a long white bay, green hills, the small bird quite alone at the edge of the water, his wings half open, too tired to fold them; the camera goes slowly round him."""
    P.air("sout27", 1.15, (0, 3, .6))
    P.sun((-15, 150, 22), 8.)
    P.mudflat("sout27", 1., seed=43, snow=False)
    E = coast(-.05, 13, 11, 60)
    B = P.Bird(1.5, "stand", (0, 2.2, 0), .5)
    dk = mat("g_prt", (.045, .026, .014), .2, coat=.6)

    def anim(t, lt, u):
        B.set(t, look=(.3, -.2), nod=.15 + .05 * math.sin(2 * lt), crouch=.12 + .04 * math.sin(2 * lt), fat=.80, brow=-.5, wide=-.2, walk=1.2 * u, blink=(lt - .5) % 1.7, wind=.7)
        B.E.location = (lerp(-.15, .15, u), 2.2 - .15 * u, 0)
        a = lerp(-.55, .50, u)
        cam((3.3 * math.sin(a), 2.2 - 3.3 * math.cos(a), lerp(.55, 1.25, u)), (0, 2.4, lerp(.72, .62, u)), 20, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_arrived(S, T):
    """Have we... arrived? He lies flat on his back in the sand, arms wide, the cap over one eye, a small wave runs round his head; upside down he looks at us."""
    P.air("sout27", 1.1, (0, 1.4, .3))
    P.sun((8, 150, 24), 8.)
    P.mudflat("sout27", 1., seed=44, snow=False)
    b = P.burghi()
    import aqua as AQ
    c, mv = AQ.crab(None, (.62, .20, .05), .62)
    P.key(.6, (0, 1.4, .3))

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, 0, 0, look=(.2 * math.sin(lt), .3), wide=lerp(-.3, .6, seg(u, .4, .6)), brow=lerp(-.4, .8, seg(u, .4, .6)), tilt=.05 * math.sin(2 * lt), arms=(1.5, 1.5), blink=(lt - .5) if u < .4 else lt - 2.)
        b.location, b.rotation_euler = (-.95, 1.55, .34), (.55, PI / 2 - .12, 0)
        mv(t, .5 + .5 * math.sin(5 * lt), 1.)
        c.location, c.rotation_euler = (lerp(1.3, .75, u), 1.05, .0), (0, 0, -.6)
        cam((lerp(.9, -.05, u), lerp(-.35, -.10, u), lerp(1.15, .72, u)), (lerp(-.05, .02, u), 1.4, .38), 21, roll=lerp(-.09, .05, u))
        return {}
    return anim
