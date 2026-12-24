"""FILM 28, scene 7: the family album: a hall of rock with relatives in gold frames; then the frames are empty.

Lines: 0 Z to understand his fright, let us visit her family | 1 B they are all of stone! hello granny | 2 Z they lived before the dinosaurs, and with the dinosaurs | 3 B and this big one there? | 4 Z five metres! as long as a car | 5 B that will not go into my car | 6 Z and their last stone is sixty six million years old. Then: nothing | 7 B so we wrote: all dead. And stamped the paper | 8 Z until the professor came and put his hand on her. And it was true"""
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
    import f2803_taxi as E3
    import f2805_mummy as E5
    import f2806_telegram as E6
except ImportError:
    pass
SOURCES = [(0, 0, "Natural History Museum"), (2, 2, "CBC"), (4, 4, "Wikipedia"), (6, 6, "Natural History Museum"), (8, 8, "PBS NOVA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_torch)), dict(t0=w(0) - .3, f=live(s_gate)), dict(t0=w(1) - .3, f=live(s_granny)), dict(t0=w(2) - .3, f=live(s_before)), dict(t0=g(2, .50), f=live(s_with)), dict(t0=w(3) - .3, f=live(s_that)),
            dict(t0=w(4) - .3, f=live(s_five)), dict(t0=w(5) - .3, f=live(s_roof)), dict(t0=w(6) - .3, f=live(s_last)), dict(t0=e(6) + .1, f=live(s_empty)), dict(t0=w(7) - .3, f=live(s_stamp)), dict(t0=w(8) - .3, f=live(s_hand)), dict(t0=g(8, .55), f=live(s_real))]


ROCK = lambda: K.pbr("c_rck", (.21, .145, .075), .92, bump=1.1, bscale=5, col2=(.33, .23, .12), cscale=1.4)


def rock(y=2.6, k=1., tgt=(0, 2, 1.2), floor=True):
    """A wall in layers of honey, rust and grey green rock, a floor of slabs."""
    P.air("nite27", 1.1 * k, tgt)
    ms = [K.pbr("c_ly%d" % i, c, .92, bump=1.1, bscale=5, col2=tuple(.65 * v for v in c), cscale=1.4) for i, c in enumerate(((.36, .23, .10), (.25, .10, .04), (.13, .16, .10), (.44, .31, .16), (.19, .13, .08)))]
    q, z, i = random.Random(9), -.1, 0
    n = 200
    while z < 4.6:
        h = q.uniform(.22, .55)
        x = np.linspace(-7, 7, n)
        lo, hi = z + .07 * np.sin(.9 * x + i) - .06, z + h + .07 * np.sin(.9 * x + i + 1) + .06
        d = q.uniform(0, .14)
        K.mesh("lay", np.concatenate([np.column_stack([x, y - d + .03 * np.sin(3 * x + 2 * i), lo]), np.column_stack([x, y - d + .03 * np.sin(3.3 * x + i), hi]), np.column_stack([x, 0 * x + y + .4, hi])]),
               [(j, j + 1, n + j + 1, n + j) for j in range(n - 1)] + [(n + j, n + j + 1, 2 * n + j + 1, 2 * n + j) for j in range(n - 1)], ms[i % 5], None)
        z += h
        i += 1
    if floor:
        K.prim("cube", "flr", ROCK(), None, loc=(0, 0, -.1), scale=(8, 5, .1), size=2)


def pale(F):
    """Stone relatives stand out of their slab in the colour of old bone."""
    m = K.pbr("c_pal", (.66, .50, .27), .8, bump=.9, bscale=16, col2=(.42, .29, .13), cscale=5)
    st = [F]
    while st:
        o = st.pop()
        st += list(o.children)
        if o.type in ("MESH", "CURVE") and o.data.materials:
            for i in range(len(o.data.materials)):
                o.data.materials[i] = m


def gold(x, z, w, h, y=2.42, fish=None, empty=False, tag=True):
    """A gold frame on the rock with a stone relative in it."""
    E = K.empty("frm", (x, y, z))
    for s in (-1, 1):
        K.prim("cube", "gf", O.GOLD(), E, loc=(s * w, 0, 0), scale=(.05, .05, h + .05), size=2, bevel=.018)
        K.prim("cube", "gf", O.GOLD(), E, loc=(0, 0, s * h), scale=(w + .05, .05, .05), size=2, bevel=.018)
        for t_ in (-1, 1):
            K.prim("uv_sphere", "gf", O.GOLD(), E, loc=(s * w, -.03, t_ * h), radius=.075, segments=30, ring_count=18)
    K.prim("cube", "gf", K.pbr("c_mt%d" % (2 if empty else 1), (.022, .11, .075) if empty else (.085, .055, .028), .9, bump=.8, bscale=9), E, loc=(0, .05, 0), scale=(w, .02, h), size=2)
    if tag:
        K.prim("cube", "gf", O.BRASS(), E, loc=(0, -.055, -h), scale=(.13, .01, .035), size=2, bevel=.004)
    if fish:
        s, rot, sx, sz = fish
        F, act = CO.cola(E, s, stone=True)
        pale(F)
        F.location, F.rotation_euler, F.scale = (0, -.01, 0), rot, (s * sx, s * .9, s * sz)
        act(0, .3, .4, 0)
    return E


def lights(k=1., tgt=(0, 2.4, 1.4)):
    K.light("AREA", (-1.9, -1.0, 3.2), 210 * k, (1, .74, .38), .7, tgt).visible_glossy = False
    K.light("AREA", (2.2, -.4, 1.4), 60 * k, (.5, 1, .74), 1., tgt).visible_glossy = False


def s_torch(S, T):
    """A torch clicks on in the dark: its round light runs over layers of rock, over a stone eye, a fan of stone; a drop falls."""
    rock(k=.25)
    gold(-.75, 1.35, .72, .42, fish=(1.25, (0, 0, 0), 1, 1))
    gold(1.25, 1.75, .50, .34, fish=(.85, (0, 0, .0), 1, 1.2))
    sp = K.light("SPOT", (0, -1.2, 1.3), 420, (1, .82, .50), .03, (0, 2.5, 1))
    sp.data.spot_size, sp.data.spot_blend = .55, .25
    d = K.prim("uv_sphere", "drp", K.pbr("c_ptr2", (.5, .8, .6), .02, coat=1.), None, radius=.022, segments=24, ring_count=16)

    def anim(t, lt, u):
        on = 1 if lt > .25 else 0
        sp.data.energy = 420 * on
        x, z = lerp(-1.6, 1.3, ease(u)), 1.4 + .35 * math.sin(4.2 * u + .4)
        sp.rotation_euler = (Vector((x, 2.5, z)) - sp.location).to_track_quat("-Z", "Y").to_euler()
        k = seg(u, .55, .8)
        d.location = (.35, 1.7, 2.6 - 2.6 * k * k)
        cam((lerp(-.9, .5, u), lerp(-.35, -.05, u), lerp(1.25, 1.5, u)), (lerp(-1.0, .7, ease(u)), 2.5, 1.45), 23, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_gate(S, T):
    """To understand his fright, come, let us visit her family. Two heavy slabs roll apart; Ziad holds the lamp; Burghi has flowers and a bow tie on: one visits relatives."""
    rock(3.4, .8, (0, 3, 1.2))
    gold(0, 1.65, .85, .50, y=3.2, fish=(1.5, (0, 0, 0), 1, 1))
    SL = [K.prim("cube", "slb", ROCK(), None, scale=(.85, .16, 1.5), size=2, bevel=.10) for _ in (0, 1)]
    z, b = P.ziad((-.75, 1.0, 0), -.3), CO.burghi()
    fl = K.empty("flw", (0, 0, 0))
    for i in range(7):
        a = 2 * PI * i / 7
        K.tube("fl", [(0, 0, -.12), (.03 * math.cos(a), .03 * math.sin(a), .06), (.09 * math.cos(a), .09 * math.sin(a), .17)], .007, O.EMER(), fl)
        for j in range(6):
            c = 2 * PI * j / 6
            K.prim("uv_sphere", "fl", G.SAFF() if i % 2 else P.RUST(), fl, loc=(.09 * math.cos(a) + .030 * math.cos(c), .09 * math.sin(a) - .015, .18 + .030 * math.sin(c)), radius=.020, segments=14, ring_count=10)
    lp = K.light("POINT", (-.35, .45, 1.45), 26, (1, .70, .32), .06)
    lights(.7, (0, 3., 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        for s, o in zip((-1, 1), SL):
            o.location = (s * lerp(.84, 2.3, k), 2.2, 1.45)
            o.rotation_euler = (0, s * .25 * k, 0)
        zi(T, t, z, (.36, -.36, 1.32, -.8, .4), (-.30, -.10, .92, -.2, .6), 1, yaw=.25, brows=.4, blink=lt - .9)
        lp.location.z = 1.45 + .02 * math.sin(3 * t)
        bu(T, t, lt, b, .75, .85, .35, look=(-.3, .3), brow=.6, tilt=.08, arms=(1.35, .8), blink=lt - 1.3)
        fl.location, fl.rotation_euler = (.38, .52, .92), (.3, .10 * math.sin(4 * t), 0)
        cam((lerp(.55, -.15, u), lerp(-2.3, -1.55, u), lerp(1.05, 1.3, u)), (lerp(0, .05, u), 1.8, 1.22), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_granny(S, T):
    """They are all of stone! Hello, granny. Burghi gives his flowers to a stone fish with a small hat of moss and spectacles of brass; he kisses the fin; dust."""
    rock()
    E = gold(-.45, 1.38, .95, .58, fish=(1.55, (0, 0, 0), 1, 1.05))
    for x in (-.60, -.44):
        K.prim("torus", "gg", O.BRASS(), E, loc=(x, -.20, .07), rot=(PI / 2, 0, 0), major_radius=.075, minor_radius=.007, major_segments=40)
    K.prim("ico_sphere", "gg", K.pbr("c_mos", (.10, .22, .04), .95, bump=1.4, bscale=30), E, loc=(-.42, -.06, .27), scale=(.20, .10, .085), subdivisions=5)
    b = CO.burghi()
    q = np.random.default_rng(2).random((90, 3))
    DU = W.Dots(90, (.70, .54, .30), .05, "dst")
    lights()
    c = K.empty("flw", (0, 0, 0))
    for i in range(5):
        a = -.6 + .3 * i
        K.tube("fl", [(0, 0, -.10), (.10 * math.sin(a), 0, .10)], .007, O.EMER(), c)
        K.prim("ico_sphere", "fl", (G.SAFF(), P.RUST())[i % 2], c, loc=(.10 * math.sin(a), 0, .13), radius=.040, subdivisions=2)

    def anim(t, lt, u):
        k = ease(seg(u, .45, .65))
        bu(T, t, lt, b, .72, 1.25, lerp(-.1, -.65, k), z=.20 * k, look=(-.7, .1), brow=.8, tilt=lerp(0, .18, k), arms=(lerp(1.0, 1.45, k), .7), blink=lt - 1.1)
        c.location = (.36, .92, .86 + .30 * k)
        f = seg(u, .66, 1)
        DU.set(np.column_stack([.15 + .5 * f * (q[:, 0] - .5), 1.9 - .5 * f * q[:, 1], 1.40 + .4 * (q[:, 2] - .5) * f - .4 * f * f]), .010 * (f > 0) * (1 - f))
        cam((lerp(-.75, .20, u), lerp(-1.2, -.85, u), lerp(1.55, 1.35, u)), (.02, 2.0, 1.28), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def swamp(n=90):
    """Warm green water seen half from above, half from below? No: a clear evening shore of long ago with ferns."""
    P.air("sout27", .9, (0, 5, 1))
    sea = P.Sea(.0, y=(-2, 150), col=(.02, .16, .10)) if False else P.Sea(0., y=(-2, 150))
    q = random.Random(4)
    from f611_curtains import palm
    return sea, q


def s_before(S, T):
    """They lived before the dinosaurs. Deep time as a sea: one fish of stone colour turns blue as it swims through a ring of rock: her great-grandmothers pass by, each with another tail and another crest; below them ammonites."""
    D.deep(1., "jade", 260)
    D.key(.5, (0, 3, 1.3))
    L_ = []
    for i, (c, sx, sz, s) in enumerate((((.10, .13, .035), 1, 1.35, 1.9), ((.30, .13, .025), 1.3, .85, 1.6), ((.025, .12, .085), .85, 1.6, 1.5), ((.20, .15, .05), 1.15, 1.05, 2.1))):
        F, act = CO.cola(None, s, m=CO.skin("c_an%d" % i, c, tuple(min(1, 3.2 * v) for v in c), 7 + i, .30))
        F.scale = (s * sx, s, s * sz)
        L_.append((F, act))
    am = []
    for i in range(6):
        e = K.empty("amm", (0, 0, 0))
        K.tube("am", [(.30 * (1 - f / 40) * math.cos(f * .46), 0, .30 * (1 - f / 40) * math.sin(f * .46)) for f in range(38)], .095, K.pbr("c_am%d" % (i % 2), ((.46, .22, .06), (.52, .40, .20))[i % 2], .35, coat=.7, bump=.8, bscale=18), e, [1.1, .8, .55, .35, .15])
        for j in range(7):
            K.tube("am", [(.28, (j - 3) * .025, .0), (.33 + .02 * (j % 2), (j - 3) * .04, -.14), (.30, (j - 3) * .05, -.26)], .014, P.RUST(), e, [1, .8, .3])
        am.append(e)

    def anim(t, lt, u):
        for i, (F, act) in enumerate(L_):
            x = lerp(3.2, -3.4, (u * .75 + .24 * i) % 1.0)
            F.location, F.rotation_euler = (x, 2.8 + .9 * (i % 2), .75 + .52 * i + .06 * math.sin(2 * t + i)), (.10 * math.sin(t + i), .05 * math.sin(1.7 * t + i), .12 * math.sin(.9 * t + i))
            act(t + 2 * i, .8, 1, .2 * (i == 1), (.3, .2), lt - .8 - .4 * i)
        for i, e in enumerate(am):
            e.location = (-2.4 + .9 * i + .15 * math.sin(t + i), 2.2 + .5 * (i % 3), .15 + .22 * (i % 2) + .10 * math.sin(1.6 * t + 2 * i))
            e.rotation_euler = (.2 * math.sin(t + i), .25 * math.sin(1.3 * t + i), .3 * i)
        cam((lerp(.9, -.6, u), lerp(-1.4, -.8, u), lerp(.9, 1.7, u)), (lerp(.2, -.2, u), 3.0, 1.35), 20, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_with(S, T):
    """And they lived with the dinosaurs. A longneck stands in the shallow water and drinks; its huge head comes down into the picture; under the mirror of the water a blue fish looks up at it: hello, neighbour."""
    import os
    P.air("sout27", .9, (0, 5, 1.5))
    sea = P.Sea(.30, y=(1.0, 150))
    d = np.load(os.path.join(os.path.dirname(os.path.abspath(K.__file__)), "assets", "longneck.npz"))
    v = d["v"].astype(float)
    ln = max(np.ptp(v[:, 0]), np.ptp(v[:, 1]))
    v = (v - np.array([(v[:, 0].max() + v[:, 0].min()) / 2, (v[:, 1].max() + v[:, 1].min()) / 2, v[:, 2].min()])) * 7.0 / ln
    m = K.pbr("c_lng", (.10, .17, .06), .75, bump=.7, bscale=12, col2=(.30, .24, .09), cscale=2)
    E = [K.empty("lnk", (0, 0, 0)) for _ in range(3)]
    for e in E:
        K.mesh("ln", v, [tuple(x) for x in d["f"]], m, e)
    F, act = CO.cola(None, 1.7)
    from f611_curtains import palm
    for i, (x, y) in enumerate(((-5.5, 9), (5.8, 10), (-8.5, 14), (8.5, 15), (3.6, 17))):
        palm((x, y, .1), 2.0, i + 1)
    P.key(.6, (0, 3, 1))

    def anim(t, lt, u):
        sea.set(t, .15)
        for i, (e, (x, y, r, s)) in enumerate(zip(E, ((-.6, 9.0, .5, 1.), (4.4, 15, 2.2, .9), (-6., 19, -.5, 1.1)))):
            e.location, e.rotation_euler, e.scale = (x + .5 * u, y, -.25), (0, .015 * math.sin(1.4 * t + i), r + .05 * math.sin(.8 * t + i)), (s,) * 3
        k = ease(seg(u, .15, .5)) - .6 * ease(seg(u, .8, 1))
        F.location, F.rotation_euler = (lerp(.9, .1, u), 2.6, lerp(-.15, .55, k)), (0, .75 * k, .5)
        act(t, .6, 1, .35 * seg(u, .5, .7), (.3, .9), lt - 1.4)
        cam((lerp(-1.1, .4, u), lerp(-2.0, -1.5, u), lerp(.85, 1.15, u)), (lerp(-.2, .1, u), 4.0, lerp(1.35, 1.25, u)), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_that(S, T):
    """And this big one there? Burghi's torch climbs up a frame; and up; and up; a fin as big as he is."""
    rock(k=.5)
    F, act = CO.cola(None, 5.0, stone=True)
    pale(F)
    F.location, F.scale = (1.3, 2.5, 2.3), (5, 1.6, 5)
    act(0, .2, .4)
    b = CO.burghi()
    sp = K.light("SPOT", (-.35, .8, .95), 500, (1, .82, .50), .03, (0, 2.5, 1))
    sp.data.spot_size, sp.data.spot_blend = .75, .3
    lights(.35)

    def anim(t, lt, u):
        k = ease(seg(u, .1, .85))
        sp.rotation_euler = (Vector((lerp(-.6, .5, k), 2.5, lerp(.9, 2.7, k))) - sp.location).to_track_quat("-Z", "Y").to_euler()
        bu(T, t, lt, b, -.65, 1.15, .45, look=(.5, lerp(.2, 1, k)), wide=k, brow=.4 - k, tilt=-.12 * k, arms=(1.0, lerp(.9, 1.7, k)), blink=lt - 1.0)
        cam((lerp(-.9, -.1, u), lerp(-1.3, -1.7, u), lerp(1.05, .85, u)), (lerp(-.5, .25, u), 2.0, lerp(1.05, 1.75, k)), 19, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_five(S, T):
    """Five metres! As long as a car. The giant of the sea swims over the street, over the yellow taxi, nose to nose, tail to tail; its shadow covers the car; the mawsonia looks down."""
    E3.town(seed=9, y=(4.2, 6.0))
    E, wh = E3.taxi((0, 2.0, 0), 1.25)
    F, act = CO.cola(None, 2.75, m=CO.skin("c_maw", (.10, .115, .035), (.42, .30, .10), 6., .30))
    b = CO.burghi()
    P.key(.5, (0, 2, 1.3))
    R1 = [K.prim("cube", "msr", O.GOLD(), None, scale=(.02, .02, .5), size=2, bevel=.005) for _ in (0, 1)]

    def anim(t, lt, u):
        k = ease(seg(u, .0, .42))
        F.location, F.rotation_euler = (lerp(4.2, .02, k), 1.9, 2.25 + .05 * math.sin(2 * t)), (0, .03 * math.sin(1.5 * t), .02)
        act(t, lerp(.8, .3, k), .8, .3 * seg(u, .55, .65), (.4, -.8), lt - 1.5)
        for s, o in zip((-1, 1), R1):
            q = ease(seg(u, .45, .6))
            o.location, o.scale = (s * 1.36, 1.35, 1.35), (.02, .02, .95 * q + .001)
        bu(T, t, lt, b, 1.95 - .1 * u, .75, -.5, look=(-.6, .8), wide=.8, brow=.2, arms=(1.6, .8), blink=lt - 1.1)
        cam((lerp(-1.0, .55, ease(u)), lerp(-2.6, -2.9, u), lerp(.95, 1.25, u)), (lerp(.0, .22, u), 2.0, 1.45), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_roof(S, T):
    """That will not go into my car. Burghi has folded it onto the roof: the car stands on its bumper; he gets out, looks, straightens his cap."""
    E3.town(seed=5, y=(4.2, 6.0))
    E, wh = E3.taxi((0, 2.1, 0), 1.0)
    F, act = CO.cola(None, 2.75, m=CO.skin("c_maw", (.10, .115, .035), (.42, .30, .10), 6., .30))
    b = E3.driver()
    P.key(.5, (0, 2, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .30)) + .06 * math.sin(14 * lt) * math.exp(-4 * max(0, lt - .8)) * (lt > .8)
        a = -.42 * k
        E.rotation_euler = (0, a, 0)
        E.location = (0, 2.1, .32 * k)
        F.location, F.rotation_euler = (.0 + .55 * math.sin(a) * -1, 2.1, 1.52 + .32 * k), (0, a + PI * 0, 0)
        F.location.x = -.55
        act(t, .1, .8, .2, (.6, -.3), lt - 1.0)
        bu(T, t, lt, b, .95, .85, lerp(-.6, .0, seg(u, .55, .7)), look=(lerp(-.8, 0, seg(u, .55, .7)), .2), brow=-.7, wide=.3, arms=(1.0, .9), blink=lt - 1.6)
        cam((lerp(.95, -.25, ease(u)), lerp(-2.0, -1.7, u), lerp(1.3, 1.05, u)), (lerp(.1, .25, u), 1.9, 1.10), 20, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_last(S, T):
    """And their last stone is sixty six million years old. Ziad's hand wipes dust from a small frame at the end of the gallery; the fish in it is the smallest and finest; behind it the wall is dark: then nothing."""
    rock(k=.45)
    gold(-.15, 1.40, .62, .38, fish=(1.0, (0, 0, 0), 1, 1.1))
    z = P.ziad((.95, 1.75, 0), .55)
    q = np.random.default_rng(6).random((1400, 3))
    DU = W.Dots(1400, (.62, .47, .26), .0, "dst")
    lights(.8)

    def anim(t, lt, u):
        k = seg(u, .12, .55)
        x = lerp(.42, -.55, ease(k)) + .06 * math.sin(20 * k)
        px = -.77 + 1.24 * q[:, 0]
        f = np.clip((k * 1.25 - (.47 - px) / 1.24) * 3, 0, 1)
        DU.set(np.column_stack([px - .2 * f, 2.30 - .3 * f, 1.03 + .74 * q[:, 1] - 1.2 * f * f]), .009 * (f < 1))
        zi(T, t, z, None if False else (.26, -.14, .92, .2, .6), (max(-.75, x - .95) * .9, -.42, 1.42, -.4, .4), 1, yaw=-.4, pitch=.06, brows=.2, blink=lt - 1.2)
        cam((lerp(-1.2, .15, ease(u)), lerp(-.75, -.55, u), lerp(1.55, 1.42, u)), (lerp(.05, .25, u), 2.1, 1.40), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_empty(S, T):
    """Empty frames, one after the other, into the dark; a small spider lowers itself through the last one."""
    P.air("nite27", .18, (0, 6, 1.4))
    K.prim("cube", "flr", ROCK(), None, loc=(0, 5, -.1), scale=(8, 9, .1), size=2)
    L_ = []
    for i in range(9):
        E = gold(0, 1.35, .78, .52, y=1.6 + 1.5 * i, tag=False)
        E.children[-1].hide_render = True
        E.location.x = .22 * math.sin(1.1 * i)
        E.location.z += .10 * math.sin(2 * i)
        L_.append(E)
        K.light("AREA", (1.3 * (-1) ** i, 1.2 + 1.5 * i, 2.9), 13 / (1 + .16 * i), (1, .72, .36) if i % 2 else (.5, 1, .74), .4, (0, 1.6 + 1.5 * i, 1.3)).visible_camera = False
    sp = K.empty("spd", (0, 0, 0))
    K.prim("uv_sphere", "sp", G.INK(), sp, radius=.045, segments=24, ring_count=16)
    for s in (-1, 1):
        K.prim("uv_sphere", "sp", O.IVOR(), sp, loc=(s * .018, -.040, .005), radius=.014, segments=14, ring_count=10)
        for j in range(4):
            K.tube("sp", [(0, 0, 0), (s * .08, .03 * (j - 1.5), .05), (s * .11, .045 * (j - 1.5), -.03)], .005, G.INK(), sp)
    K.tube("sp", [(0, 0, 0), (0, 0, 2.2)], .0018, O.IVOR(), sp)

    def anim(t, lt, u):
        for i, E in enumerate(L_):
            E.rotation_euler = (0, .035 * math.sin(1.8 * t + i), 0)
        sp.location = (.12, lerp(3.6, 4.2, u), lerp(2.2, 1.35, ease(u)))
        cam((lerp(.25, -.05, u), lerp(-1.6, 2.6, ease(u)), 1.42), (.05, 9, 1.35), 22, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_stamp(S, T):
    """So we wrote: all dead. And stamped the paper. A stamp as big as a barrel swings down on a chain: boom, the certificate lies in its shadow, dust goes out in a ring; Burghi salutes."""
    rock(k=.8)
    lights(1.1)
    K.prim("cube", "alt", ROCK(), None, loc=(-.25, 1.6, .32), scale=(.95, .5, .32), size=2, bevel=.06)
    c = CO.cert(None, .62, .74, "s28_dead.png")
    c.rotation_euler, c.location = (-1.08, 0, .05), (-.25, 1.45, .90)
    st = K.empty("stm", (0, 0, 0))
    V.lathe("sm", [(0, 0), (.24, 0), (.25, .03), (.25, .10), (.17, .16), (.09, .26), (.09, .46), (.17, .56), (.15, .70), (0, .75)], O.WOOD(1), st, n=70)
    K.prim("cylinder", "sm", P.RUST(), st, loc=(0, 0, -.005), radius=.235, depth=.02, vertices=60)
    for i in range(16):
        K.prim("torus", "sm", O.BRASS(), st, loc=(0, 0, .80 + .085 * i), rot=(PI / 2 if i % 2 else 0, PI / 2, 0), scale=(1, .7, 1), major_radius=.055, minor_radius=.012, major_segments=26)
    b = CO.burghi()
    q = np.random.default_rng(2).random((260, 3))
    DU = W.Dots(260, (.70, .54, .30), .03, "dst")

    def anim(t, lt, u):
        h = .50
        k = seg(u, h - .07, h)
        up = ease(seg(u, h + .12, h + .4))
        st.location = (-.12, 1.42, lerp(1.95, .97, k * k) + .85 * up)
        st.rotation_euler = (-.10 * k, .06 * math.sin(3 * t) * (1 - k + up), 0)
        c.children[-1].hide_render = u < h
        f = max(0, u - h) * 3
        a = 2 * PI * q[:, 0]
        r = .30 + 1.3 * f ** .6 * (.6 + .4 * q[:, 1])
        DU.set(np.column_stack([-.2 + r * np.cos(a), 1.5 + .7 * r * np.sin(a), .72 + .25 * q[:, 2] * f - .2 * f * f]), .014 * (f > 0) * max(0, 1 - f))
        j = .05 * math.exp(-9 * max(0, u - h)) * (u > h)
        bu(T, t, lt, b, .98, 1.25, -.25, z=j, look=(-.6, .1), wide=.8 * (u > h), brow=-.3, arms=(.8, lerp(.9, 2.6, ease(seg(u, .62, .74)))), blink=lt - 1.2)
        cam((lerp(-1.0, .35, ease(u)), lerp(-1.4, -1.0, u), lerp(1.55, 1.35, u)), (.12, 1.7, 1.05 + j), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hand(S, T):
    """Until the professor came and put his hand on her. In the back room of the museum he takes off his hat, slowly; the hand comes near, trembles, rests on the blue scales."""
    E5.room()
    K.prim("cube", "brd", O.WOOD(1), None, loc=(-.2, 1.45, .72), scale=(.95, .20, .03), size=2, bevel=.012)
    K.prim("cube", "brd", mat("g_dgr", (.030, .20, .13), .4, coat=.7), None, loc=(-.2, 1.45, .34), scale=(.80, .28, .34), size=2, bevel=.02)
    F, act = CO.cola(None, 1.75)
    for x in (-.5, .1):
        K.tube("brd", [(x, 1.45, .74), (x, 1.45, .98)], .015, O.BRASS(), None)
    H = E6.prof((.15, 2.10, .34), -.1)
    M_ = CO.folk("lady", (1.18, 2.05, .15), -.4)

    def anim(t, lt, u):
        k = ease(seg(u, .20, .72))
        F.location, F.rotation_euler = (-.2, 1.45, 1.08), (0, 0, .04)
        act(.75, .2, .9, .1, (.35, .7), lt - 2.)
        h = lerp(1.62, 1.33, k) + .008 * math.sin(26 * t) * (1 - seg(u, .72, .74))
        H.pose(t, look=(-.2, -.7), wide=.4, brow=.8, nod=.15, a=(.28, -.30, .60), b=(-.25, -.62, h), blink=lt - 1.3)
        M_.pose(t, look=(-.7, -.1), brow=.4, yaw=-.2, a=(.10, -.36, .86), b=(-.10, -.36, .88), blink=lt - .8)
        cam((lerp(-1.05, .15, ease(u)), lerp(-.95, -.65, u), lerp(1.65, 1.45, u)), (lerp(-.05, .08, u), 1.8, 1.24), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_real(S, T):
    """And the matter was true. Close: his fingers on the scales; where they lie the stone colour runs away like a wave and leaves blue, spot after spot; the eye, for one moment, looks at him."""
    E5.room(.8)
    F, act = CO.cola(None, 3.4)
    F.location, F.rotation_euler = (.75, 1.65, 1.10), (0, 0, .06)
    H = E6.prof((.30, 2.42, .62), .1)
    n = 130
    q = np.random.default_rng(8).random((5000, 3))
    DU = W.Dots(5000, (.40, .30, .17), .0, "dst")
    x = -.44 + .75 * q[:, 0]
    a = -PI * (.02 + .96 * q[:, 1])
    hh, ww, z0 = (np.interp(x, CO.XS, v) for v in (CO.HS, CO.WS, CO.ZS))
    PX = np.column_stack([.75 + 3.4 * x, 1.65 + 3.4 * (ww + .004) * np.sin(a), 1.10 + 3.4 * (z0 + (hh + .004) * np.cos(a))])
    d0 = np.hypot(PX[:, 0] - .30, PX[:, 2] - 1.45)

    def anim(t, lt, u):
        r = 2.4 * seg(u, .16, .8)
        f = np.clip((r - d0) * 2.2, 0, 1)
        DU.set(PX + np.column_stack([.1 * f * (q[:, 2] - .5), -.35 * f, .1 * f - 1.5 * f * f]), .017 * (1 - .5 * f) * (f < 1))
        act(t, .10 * seg(u, .5, .8), .3, 0, (lerp(.6, -.5, ease(seg(u, .72, .80))), .5), lt - .35)
        H.pose(t, look=(-.3, -.6), wide=.5, brow=.9, nod=.12, a=(.42, -.40, .80), b=(-.12, -.62, 1.28), blink=lt - 1.5)
        cam((lerp(.55, -.60, ease(u)), lerp(-1.0, -.65, u), lerp(1.75, 1.45, u)), (lerp(.35, -.12, ease(u)), 1.7, lerp(1.45, 1.32, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim
