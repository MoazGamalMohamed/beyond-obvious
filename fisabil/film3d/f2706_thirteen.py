"""FILM 27, scene 6: thirteen thousand and five hundred. The ocean opens; a star of five grams on his back; the line on the globe."""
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
SOURCES = [(3, 3, "NPR"), (5, 5, "USGS"), (6, 7, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_open)), dict(t0=w(0) - .3, f=live(s_are)), dict(t0=w(1) - .3, f=live(s_hour)), dict(t0=w(2) - .3, f=live(s_ahead)), dict(t0=w(3) - .3, f=live(s_globe)), dict(t0=w(4) - .3, f=live(s_third)),
            dict(t0=w(5) - .3, f=live(s_how)), dict(t0=g(5, .45), f=live(s_tag)), dict(t0=w(6) - .3, f=live(s_solar)), dict(t0=w(7) - .3, f=live(s_japan)), dict(t0=g(7, .52), f=live(s_south)),
            dict(t0=w(8) - .3, f=live(s_what)), dict(t0=w(9) - .3, f=live(s_big))]


def s_open(S, T):
    """The ocean opens: we dive under a wing and come out in front of a bird as big as an aeroplane, two passengers on its back."""
    P.air("mud27", .95, (0, 2.4, 2.2))
    P.sun((9, 80, 7), 4.)
    sea, cl = P.Sea(-3.2), P.Clouds(11, 2)
    A_ = P.Ride()
    P.key(1.)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 6.0, .9, .10 * math.sin(.8 * t), bk=dict(look=(.2, .2), wide=.9, brow=.5, arms=(2.6, 2.6), tilt=.05 * math.sin(4 * t)), zk=dict(yaw=-.2, brows=.6))
        k = ease(u)
        cam((lerp(-6.2, 1.9, k), lerp(-.2, -4.6, k), lerp(.2, 3.0, k)), (lerp(-1.0, .0, k), 2.0, lerp(1.7, 2.35, k)), 19, roll=lerp(-.18, .06, k))
        return {}
    return anim


def s_are(S, T):
    """Are we there yet? Burghi from the front in his leather seat, neck pillow, wind; he bends forward over the neck of the bird."""
    P.air("mud27", .95, (0, 2.0, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(10, 5)
    A_ = P.Ride(z=False)
    P.key(1.)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 6.0, .8, bk=dict(look=(lerp(-.4, .3, u), .1), wide=.4, brow=.7, nod=.10, tilt=.12 * math.sin(2.2 * lt), arms=(1.3, 1.6), blink=lt - .9))
        cam((lerp(-1.0, -.35, u), lerp(-.55, -.25, u), lerp(3.15, 3.45, u)), (0, 2.0, 3.28), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_hour(S, T):
    """One hour has gone by, Burghi. Ziad in the brass hatch holds a pocket watch; Burghi turns round to him."""
    P.air("mud27", .95, (0, 2.4, 3.2))
    sea, cl = P.Sea(-3.2), P.Clouds(10, 7)
    A_ = P.Ride()
    P.key(1.)
    E = K.empty("wat", (0, 0, 0), A_.P)
    K.prim("cylinder", "wt", O.GOLD(), E, rot=(PI / 2, 0, 0), radius=.085, depth=.022, vertices=60, bevel=.006)
    K.prim("cylinder", "wt", O.IVOR(), E, loc=(0, -.012, 0), rot=(PI / 2, 0, 0), radius=.070, depth=.002, vertices=60)
    K.prim("torus", "wt", O.GOLD(), E, loc=(0, 0, .10), rot=(PI / 2, 0, 0), major_radius=.018, minor_radius=.005)
    H = [K.prim("cube", "wt", G.INK(), E, loc=(x, -.015, z), rot=(0, a, 0), scale=(.003, .001, l), size=2) for x, z, a, l in ((0, .022, 0, .024), (.014, .006, 1.2, .016))]

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        p = (-.26, .22, A_.top - .86 + 1.30)
        A_.set(T, t, lt, 6.0, .8, bk=dict(rot=.9, look=(.6, .4), wide=.2, brow=-.2, arms=(1.2, 1.2)), zk=dict(yaw=-.25, pitch=.10, brows=.5), zh=(None, (-.27, -.42, 1.26, .1, .8)))
        E.location, E.rotation_euler = p, (0, .06 * math.sin(3 * t), 0)
        cam((lerp(-1.75, -1.15, u), lerp(-.35, .05, u), lerp(3.35, 3.65, u)), (-.02, 2.65, 3.45), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_ahead(S, T):
    """And how much is left? From behind the two of them, over the long bill of the bird: nothing, nothing, nothing but green sea."""
    P.air("noon27", 1., (0, 2.4, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 9, x=(7, 26), y=(4, 70))
    A_ = P.Ride(loc=(0, 1.6, 2.))
    P.key(.9)

    def anim(t, lt, u):
        sea.set(t, -5.)
        cl.set(t, -4.)
        A_.set(T, t, lt, 6.0, .8, yaw=PI, bk=dict(rot=-.55, look=(-.5, .2), wide=.5, brow=.6, arms=(1.2, 2.3), blink=lt - .8), zk=dict(yaw=.0))
        cam((lerp(1.35, .75, u), lerp(-1.6, -1.2, u), lerp(4.0, 3.8, u)), (lerp(.0, .1, u), 3.6, 2.75), 19, roll=lerp(-.08, .05, u))
        return {}
    return anim


def globe(k=1., lon=-178, lat=14, r=1.55, loc=(0, 3.2, 1.6)):
    P.air("nite27", 1.2 * k, loc)
    E = G.earth(loc, r, air=None)
    f, at = P.way(E, 1.014, 150, .0085)
    K.light("AREA", (-3.2, -1.5, 4.6), 330 * k, (1, .84, .55), 2., loc).visible_glossy = False
    K.light("AREA", (3.6, 1.0, 1.4), 120 * k, (.55, 1, .75), 1.6, loc).visible_glossy = False
    return E, f, at


def s_globe(S, T):
    """Thirteen thousand five hundred kilometres: the whole globe; from Alaska a glowing line of orange runs over half the Pacific down to Tasmania. The number in brass grows with it."""
    st = O.stars(500, 90)
    E, f, at = globe()
    B = P.Bird(.42, "fly", tag=False)
    B.E.parent = E
    for o in O.under(B.E):
        o.visible_shadow = False
    N = [V.digits(s, K.pbr("g_num", (1, .46, .05), .35, .0, emit=(1, .40, .03), es=.35, coat=.5), .40, .03, .008, None, (.0, 1.35, .36)) for s in ("1 000", "5 000", "9 000", "13 500")]

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .04, .62))
        f(k)
        G.aim(E, lerp(-168, -186, u), lerp(24, 2, u), (0, -1, .05))
        p, q = at(max(0, k - .006)), at(min(1, k + .004))
        n = p.normalized()
        d = (q - p)
        d = (d - n * d.dot(n)).normalized() if d.length > 1e-6 else Vector((0, 0, -1))
        x = d.cross(n) * -1
        B.E.location = n * 1.10
        B.E.rotation_euler = Matrix((x, -d, n)).transposed().to_euler()
        B.set(t, 9., .9)
        i = 0 if k < .10 else 1 if k < .42 else 2 if k < .80 else 3
        for j, o in enumerate(N):
            o.hide_render = j != i
        cam((lerp(-.9, .5, u), lerp(-2.0, -1.7, u), lerp(2.0, 1.35, u)), (0, 3.0, lerp(1.45, 1.36, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_third(S, T):
    """That is a third of the world! Burghi has laid a yellow measuring tape round the globe and stretches with both arms."""
    st = O.stars(400, 90)
    E, f, at = globe(1., r=1.1, loc=(.55, 2.5, 1.45))
    f(1)
    V.lathe("std", [(0, 0), (.55, 0), (.56, .05), (.12, .12), (.05, .20), (.05, .40), (0, .40)], O.BRASS(), None, n=60).location = (.55, 2.5, 0)
    K.prim("cylinder", "fl", O.WOOD(1), None, loc=(0, 2, -.05), radius=2.8, depth=.1, vertices=90, bevel=.02)
    K.prim("torus", "fl", O.BRASS(), None, loc=(0, 2, 0), major_radius=2.8, minor_radius=.05, major_segments=100)
    b = P.burghi()
    o, put = P.ribbon(80, .06)
    C0 = Vector((.55, 2.5, 1.45))
    tk = [K.prim("cube", "tk", G.INK(), None, loc=(0, 0, 0), scale=(.004, .004, .05 if i % 4 == 0 else .028), size=2) for i in range(33)]

    def anim(t, lt, u):
        st(t)
        G.aim(E, -182, 12, (-.35, -1, .10))
        s = ease(seg(u, .05, .55))
        bu(T, t, lt, b, lerp(-.75, -.95, s), 1.15, lerp(-.75, -.45, s), z=.06 + .03 * abs(math.sin(7 * lt)), look=(.7, .4), wide=1, brow=-.7, tilt=.08 * math.sin(6 * lt), arms=(lerp(1.4, 2.3, s), 1.9), blink=lt - .8)
        bpy.context.view_layer.update()
        h = O.claw(1)
        a = np.linspace(-2.45, lerp(-1.6, .35, s), 60)
        Q = np.column_stack([1.125 * np.cos(a), 1.125 * np.sin(a), np.zeros(60)]) + np.array(C0) + np.column_stack([np.zeros(60), np.zeros(60), .10 * np.sin(a * 1.2)])
        l = np.linspace(0, 1, 21)[1:-1][:, None]
        R1 = np.array(h) * (1 - l) + Q[0] * l
        Z_ = np.vstack([np.array(h)[None], R1, Q])
        put(Z_)
        for i, k_ in enumerate(tk):
            j = 20 + int(i * 58 / 32)
            k_.location = Z_[j] + (Z_[j] - np.array(C0)) * .012
            k_.rotation_euler.z = math.atan2(Z_[j][1] - C0.y, Z_[j][0] - C0.x)
        cam((lerp(-1.6, -.5, u), lerp(-1.5, -1.9, u), lerp(1.9, 1.5, u)), (lerp(-.1, .05, u), 2.0, 1.25), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_how(S, T):
    """And how do we know his way? From above the tail: on his back, between the feathers, something small sits, with a whisker."""
    P.air("noon27", 1., (0, 2.4, 2.8))
    sea, cl = P.Sea(-6.5), P.Clouds(9, 3, z=(-5, -2), x=(2, 22))
    A_ = P.Ride(loc=(0, 2.4, 2.))
    P.key(1.)
    K.light("AREA", (2.0, 6.5, 5.5), 260, (1, .84, .56), 1.6, (0, 2.6, 2.8))

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 6.0, .8, bk=dict(rot=2.4, look=(0, -.4), wide=.6, arms=(1.5, 1.5)), zk=dict(rot=2.6, pitch=.35))
        cam((lerp(2.7, 1.35, u), lerp(6.6, 5.4, u), lerp(5.1, 3.75, u)), (lerp(.0, .02, u), 2.9, 2.75), 21, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_tag(S, T):
    """A device of five grams. Close: the feathers in the wind, the small dark box with its solar tile and brass lines, the thin antenna that trembles."""
    P.air("noon27", 1., (0, 1.2, 1.2))
    B = P.Bird(5., "fly", loc=(0, 0, 0), scarf=False, rich=2.)
    sea = P.Sea(-7)
    K.light("AREA", (-1.6, -.4, 2.4), 70, (1, .84, .55), 1., (0, .85, .5)).visible_glossy = False
    K.light("AREA", (1.6, 1.9, 1.4), 40, (.6, 1, .78), .8, (0, .85, .5))

    def anim(t, lt, u):
        sea.set(t, 5.)
        B.set(t, 6.0, .7)
        B.tag.rotation_euler.x = .02 * math.sin(12 * t)
        B.tag.scale = (1.5,) * 3
        z = B.B.location.z * 5
        a = lerp(-2.15, -.75, u)
        cam((.95 * math.cos(a), .85 + .95 * math.sin(a), z + lerp(1.05, .82, u)), (0, .92, z + .55), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_solar(S, T):
    """It eats the sun! It has a solar panel! Burghi lies on his belly over the box with a tiny napkin; a beam falls on the tile, the big eyes shine."""
    P.air("mud27", 1., (0, 1.2, 1.2))
    P.sun((-14, 70, 9), 4.5)
    B = P.Bird(5., "fly", loc=(0, 0, 0), scarf=False, rich=2.)
    sea = P.Sea(-7)
    b = P.burghi()
    K.light("AREA", (-1.8, -1.0, 2.6), 90, (1, .84, .55), 1.2, (0, 1.3, .9)).visible_glossy = False
    K.light("SPOT", (-1.5, 2.6, 3.2), 260, (1, .74, .34), .03, (0, .85, .52), angle=9, blend=.3)

    def anim(t, lt, u):
        sea.set(t, 5.)
        B.set(t, 6.0, .7)
        z = B.B.location.z * 5
        bu(T, t, lt, b, .06, 1.62, .05, z=z - .02, look=(-.1, -.8), wide=1, brow=-.8, nod=.28, tilt=.05 * math.sin(5 * lt), arms=(1.6, 1.6 + .3 * math.sin(6 * lt)), blink=lt - 1.1)
        cam((lerp(-.85, .55, u), lerp(-.45, -.35, u), z + lerp(1.15, 1.35, u)), (.02, 1.25, z + .88), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def track(E, f, at, B, k, t, h=1.05, w_=9.):
    f(k)
    p, q = at(max(0, k - .012)), at(min(1, k + .012))
    n = at(k).normalized()
    d = q - p
    d = (d - n * d.dot(n)).normalized()
    B.E.location = n * h
    B.E.rotation_euler = Matrix((d.cross(n) * -1, -d, n)).transposed().to_euler()
    B.set(t, w_, .9)


def s_japan(S, T):
    """He was heading for Japan. Low over the north of the globe: Alaska behind, the chain of islands before him, the glowing line runs west."""
    st = O.stars(400, 90)
    E, f, at = globe(1., r=3.0, loc=(0, 4.2, .6))
    B = P.Bird(.24, "fly", tag=False)
    B.E.parent = E

    def anim(t, lt, u):
        st(t)
        k = lerp(.0, .235, ease(u))
        track(E, f, at, B, k, t, 1.045)
        G.aim(E, lerp(-172, -178, u), lerp(47, 44, u), (0, -1, .42))
        cam((lerp(-.7, .5, u), lerp(-.35, -.15, u), lerp(2.7, 2.45, u)), (lerp(.05, .0, u), 1.6, 1.75), 24, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_south(S, T):
    """Then he turned, above the islands... to the south. The line bends; the empty ocean opens below it."""
    st = O.stars(400, 90)
    E, f, at = globe(1., r=3.0, loc=(0, 4.2, .6))
    B = P.Bird(.24, "fly", tag=False)
    B.E.parent = E

    def anim(t, lt, u):
        st(t)
        k = lerp(.22, .52, ease(u))
        track(E, f, at, B, k, t, 1.045)
        G.aim(E, -177, lerp(46, 20, ease(u)), (0, -1, .36))
        cam((lerp(.8, -.5, u), lerp(-.7, -1.2, u), lerp(2.5, 2.9, u)), (0, 1.7, lerp(1.75, 1.45, u)), 23, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_what(S, T):
    """Towards what? Burghi with a brass telescope at his eye, the wrong end first, looks right at us."""
    P.air("noon27", 1., (0, 2.0, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(10, 11)
    A_ = P.Ride(z=False)
    P.key(1.)
    E = K.empty("tel", (0, 0, 0))
    V.lathe("te", [(0, 0), (.040, 0), (.045, .02), (.045, .20), (.055, .20), (.055, .38), (.068, .38), (.068, .60), (.080, .61), (.080, .64), (.066, .64), (.060, .60), (0, .60)], O.BRASS(), E, n=50)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 6.0, .8, bk=dict(look=(.1, 0), wide=1, brow=.4, tilt=lerp(-.05, .10, u), arms=(1.2, 2.55), blink=lt - .9))
        bpy.context.view_layer.update()
        m = bpy.data.objects["b_eye.1"].matrix_world
        d = Vector((.55, -1, .02 + .05 * math.sin(3 * t))).normalized()
        E.location = m.translation + d * .10
        E.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        cam((lerp(-1.05, -.45, u), lerp(-.35, -.15, u), lerp(3.05, 3.35, u)), (.06, 2.0, 3.28), 23, roll=lerp(.05, -.07, u))
        return {}
    return anim


def s_big(S, T):
    """Towards the biggest sea on the face of the Earth. We rise and rise until the bird is a spark over a glittering green plain."""
    P.air("dusk27", 1.15, (0, 6, 1))
    P.sun((4, 85, 4.0), 5.)
    sea, cl = P.Sea(-3.2, 130, (-14, 110)), P.Clouds(16, 4, x=(5, 40), y=(4, 90), z=(1, 9), s=(1.2, 3.))
    A_ = P.Ride(loc=(0, 6, 1.2))
    P.key(1., (0, 6, 1.5))

    def anim(t, lt, u):
        sea.set(t, -4.)
        cl.set(t, -3.)
        A_.set(T, t, lt, 6.0, .9, yaw=PI, dz=0, bk=dict(look=(0, 0)))
        k = ease(u)
        A_.S.location.y += 14 * k
        cam((lerp(2.4, -1.0, k), lerp(1.2, -7.0, k), lerp(3.6, 7.8, k)), (0, lerp(6.4, 24, k), lerp(2.0, 1.0, k)), 21, roll=lerp(.10, -.03, u))
        return {}
    return anim
