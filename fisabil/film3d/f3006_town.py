"""FILM 30, scene 6: inside the box: a town of wheels, and one handle that turns everything.

Lines: 0 B hello! is anybody here? | 1 Z do not touch anything! | 2 B and what is this handle? | 3 Z it turns everything: you turn it, and the days go by! | 4 B do I get to the weekend with it? | 5 Z and this big gear goes round once in a whole year | 6 B a whole year?! I go round in a second! | 7 Z and a tooth here is about one and a half millimetres long! | 8 B clean teeth; so the tenant is tidy!"""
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
    import oklo as OK
    import bronze as Z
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
R1, R2 = (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6)      # hands at rest
SOURCES = [(3, 3, "Scientific American"), (5, 5, "Scientific American"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_door)), dict(t0=w(0) - .3, f=live(s_hello)), dict(t0=w(1) - .3, f=live(s_touch)), dict(t0=w(2) - .3, f=live(s_handle)), dict(t0=w(3) - .3, f=live(s_turn)), dict(t0=g(3, .56), f=live(s_days)),
            dict(t0=w(4) - .3, f=live(s_weekend)), dict(t0=w(5) - .3, f=live(s_year)), dict(t0=w(6) - .3, f=live(s_second)), dict(t0=w(7) - .3, f=live(s_tooth)), dict(t0=g(7, .55), f=live(s_ruler)), dict(t0=w(8) - .3, f=live(s_clean))]


def crank(loc=(0, 0, 0), s=1.):
    """The handle as high as a man: a brass arm on a hub in the wall, faces -y. Turn it with rotation_euler.y. Returns (E, tip)."""
    E = K.empty("crk", loc)
    E.scale = (s,) * 3
    K.prim("cylinder", "crk", O.BRASS(), E, loc=(0, .10, 0), rot=(PI / 2, 0, 0), radius=.13, depth=.30, vertices=60, bevel=.02)
    K.prim("cube", "crk", Z.BRZ(), E, loc=(0, -.08, .30), scale=(.055, .030, .34), size=2, bevel=.02)
    K.prim("cylinder", "crk", Z.WD(2), E, loc=(0, -.26, .60), rot=(PI / 2, 0, 0), radius=.060, depth=.34, vertices=50, bevel=.02)
    K.prim("uv_sphere", "crk", O.GOLD(), E, loc=(0, -.44, .60), radius=.066, segments=36, ring_count=24)
    return E


def tip(E, s=1.):
    a = E.rotation_euler.y
    return E.location.x + .60 * s * math.sin(a), E.location.z + .60 * s * math.cos(a)


def s_door(S, T):
    """Dark. A crack of light: a high door opens; in the honey stripe the dust dances; one after the other the lamps go on, and behind the dust wheels as high as towers breathe."""
    st = Z.town(1.)
    LL = [o for o in bpy.data.objects if o.type == "LIGHT"]
    e0 = [o.data.energy for o in LL]
    D = W.Dots(260, (1, .78, .42), .7, "dst")
    q = np.random.default_rng(2).random((260, 4))

    def anim(t, lt, u):
        st(.35 * t)
        for i, (l, e_) in enumerate(zip(LL, e0)):
            l.data.energy = e_ * ease(seg(u, .08 + .55 * i / len(LL), .25 + .55 * i / len(LL)))
        D.set(np.column_stack([5 * (q[:, 0] - .5) + .1 * np.sin(t + 9 * q[:, 1]), .6 + 2.2 * q[:, 1], (3 * q[:, 2] + .05 * t) % 3]), .0055 * (.4 + q[:, 3]))
        cam((lerp(-1.5, .3, ease(u)), lerp(-.2, -1.7, ease(u)), lerp(.45, 1.55, u)), (lerp(-1.2, .2, ease(u)), 3.2, lerp(1.0, 1.8, u)), lerp(23, 19, u), roll=lerp(-.12, .02, ease(u)))
        return {}
    return anim


def s_hello(S, T):
    """Hello! Is anybody here? Burghi, very small between the wheels, a colander for a helmet, lamp in his claw; his echo comes back from the wheels; one small gear waves with a tooth."""
    st = Z.town(.85)
    b = Z.burghi()
    E, li = Z.torch()

    def anim(t, lt, u):
        st(.35 * t)
        a = .9 * math.sin(1.7 * lt)
        bu(T, t, lt, b, .0, 1.35, .25 * a, look=(.8 * a, .4), wide=.5, brow=.7, tilt=.05 * math.sin(3 * lt), arms=(1.3, 2.0), blink=lt - 1.2)
        E.location, E.rotation_euler = (.42, 1.10, 1.02), (-.15, 0, 2.6 + .8 * a)
        cam((lerp(.85, -.35, ease(u)), lerp(-1.6, -.85, ease(u)), lerp(1.9, 1.25, u)), (.0, 1.7, lerp(1.45, 1.10, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_touch(S, T):
    """Do not touch anything! Ziad's finger up; behind him Burghi has a claw a hand's breadth from a wheel; pulls it back."""
    st = Z.town(.95)
    z, b = Z.ziad((-.42, 1.65, 0), .12), Z.burghi()

    def anim(t, lt, u):
        st(.35 * t)
        k = ease(seg(u, .55, .72))
        zi(T, t, z, (.40, -.44, 1.42, -.9, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.30, pitch=.04, brows=-.4, blink=lt - .8)
        bu(T, t, lt, b, .62, 1.95, lerp(2.4, .1, k), look=(0, .2), wide=.4 + .5 * k, brow=.8 - 1.4 * k, tilt=.1 * (1 - k), arms=(1.9 - .7 * k, 1.9 - .7 * k), blink=lt - 1.4)
        cam((lerp(.45, -.25, u), lerp(-.95, -.70, u), lerp(1.55, 1.35, u)), (.08, 1.75, 1.18), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_handle(S, T):
    """And what is this handle? It sticks out of the wall, higher than he is, with a gold knob; Burghi goes round it, sniffs; his claw is already on it."""
    st = Z.town(.9)
    c = crank((.55, 2.25, 1.02))
    b = Z.burghi()

    def anim(t, lt, u):
        st(.35 * t)
        c.rotation_euler.y = -.35 + .04 * math.sin(5 * lt) * seg(u, .5, .6)
        k = ease(seg(u, .1, .55))
        bu(T, t, lt, b, lerp(-.75, -.12, k), 1.75, lerp(.6, .25, k), look=(.8, .6), wide=.6, brow=.8, tilt=.12 * math.sin(3 * lt), arms=(1.2, lerp(1.4, 2.45, k)), blink=lt - 1.)
        cam((lerp(-.80, .30, ease(u)), lerp(-1.0, -.75, u), lerp(1.05, 1.45, u)), (.12, 1.95, 1.22), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_turn(S, T):
    """It turns everything! Ziad with both hands on the handle: at once the whole town starts: wheel after wheel, the light runs from tooth to tooth."""
    st = Z.town(1.05)
    c = crank((.40, 2.15, 1.05), .85)
    z = Z.ziad((-.18, 1.72, 0), .35)

    def anim(t, lt, u):
        k = seg(u, .18, 1.)
        a = -.5 + .75 * math.sin(2.0 * lt * k)
        c.rotation_euler.y = a
        st(3.2 * k * k * lt * .5 + .1 * t)
        x, z_ = tip(c, .85)
        zi(T, t, z, (x + .28 + .10, 1.72 * 0 - .02, z_, -.5, .3), (x + .10, -.12, z_ - .04, -.5, .3), 1, yaw=.40, pitch=.02, brows=.5, blink=lt - 1.)
        cam((lerp(-.65, .55, ease(u)), lerp(-.95, -1.25, u), lerp(1.25, 1.55, u)), (.05, 2.1, lerp(1.25, 1.45, u)), lerp(22, 20, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_days(S, T):
    """...and the days go by! Before the wheels a small sun and a small moon run over the hall on a brass bow, day, night, day, night; the light changes with them; Ziad's scarf blows."""
    st = Z.town(.55)
    s = K.prim("uv_sphere", "sn", K.pbr("z_sn", (1, .7, .2), .4, emit=(1, .62, .18), es=2.2), None, radius=.15, segments=50, ring_count=34)
    R_ = [K.prim("cone", "sn", O.GOLD(), s, loc=(.21 * math.sin(a), 0, .21 * math.cos(a)), rot=(0, a, 0), radius1=.028, radius2=.002, depth=.09, vertices=16) for a in np.linspace(0, 2 * PI, 13)[:12]]
    m = Z.moonball(None, (0, 0, 0), .13)
    K.tube("bow", [(1.75 * math.cos(a), 2.1, .35 + 1.75 * math.sin(a)) for a in np.linspace(0, PI, 50)], .014, O.BRASS(), None)
    l, l2 = K.light("POINT", (0, 1.8, 2), 0, (1, .74, .36), .3), K.light("POINT", (0, 1.8, 2), 0, (.50, .74, 1), .3)
    b = Z.burghi()

    def anim(t, lt, u):
        st(2.4 * lt)
        a = PI * (.15 + 1.25 * lt * (1 + .35 * lt)) % (2 * PI)
        for o, q, li, p in ((s, a, l, 60), (m, (a + PI) % (2 * PI), l2, 34)):
            on = q < PI
            o.location = (-1.75 * math.cos(q), 2.1, .35 + 1.75 * math.sin(q)) if on else (0, 40, -20)
            li.location = (o.location.x, 1.7, o.location.z)
            li.data.energy = p * max(0, math.sin(q)) * on
        s.rotation_euler.y = 2 * t
        q = -1.4 * math.cos(a if a < PI else a - PI)
        bu(T, t, lt, b, .0, 1.70, .15 * q, look=(.7 * q, .8), wide=.9, brow=.8, tilt=-.10 * q, arms=(1.4, 1.4), blink=lt - 1.3)
        cam((lerp(.45, -.35, u), lerp(-1.75, -1.45, u), lerp(1.15, 1.40, u)), (0, 2.0, 1.25), 19, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_weekend(S, T):
    """Do I get to the weekend with it? Burghi hangs on the handle and pedals; on his head a sun hat, round his body a rubber ring; the wheels race."""
    st = Z.town(1.)
    c = crank((.0, 2.25, 1.10), 1.)
    b = Z.burghi("swim")
    rg = K.prim("torus", "rng", Z.TERRA(), None, major_radius=.27, minor_radius=.075, major_segments=70)

    def anim(t, lt, u):
        a = 7.5 * lt * seg(u, .05, .3)
        c.rotation_euler.y = a
        st(1.3 * a)
        x, z_ = tip(c)
        y = 1.62
        bu(T, t, lt, b, x * .9, y, .10 * math.sin(a), z=z_ - 1.06, look=(.3 * math.sin(a), .5), wide=.8, brow=1, tilt=.12 * math.sin(a), arms=(2.5, 2.5), blink=lt - 1.)
        rg.location, rg.rotation_euler = (x * .9, y, z_ - .76), (.2, .2 * math.sin(a), 0)
        cam((lerp(-.65, .45, ease(u)), lerp(-1.35, -1.05, u), lerp(1.25, 1.45, u)), (.0, 1.9, 1.35), 19, roll=.05 * math.sin(a))
        return {}
    return anim


def s_year(S, T):
    """And this big gear turns once in a whole year. A wheel like a windmill, four spokes; on its rim small seasons ride: a blossom, a sun, a brown leaf, a snowflake; Ziad on a small ladder points up."""
    Z.air("nav30", .8)
    Z.lamps(1.05, (0, 2.2, 1.4))
    O.parquet(-4, 6, 9)
    g_ = Z.gear(1.25, 112, None, (.25, 2.9, 1.62), Z.BRZ(), .12, 4)
    for i in range(4):
        a = i * PI / 2 + PI / 4
        e_ = K.empty("ssn", (.93 * math.sin(a), -.10, .93 * math.cos(a)), g_)
        e_.rotation_euler.y = a
        if i == 0:
            for j in range(6):
                K.prim("uv_sphere", "ssn", O.IVOR(), e_, loc=(.065 * math.cos(j * PI / 3), 0, .065 * math.sin(j * PI / 3)), scale=(.048, .018, .048), segments=24, ring_count=16)
            K.prim("uv_sphere", "ssn", O.GOLD(), e_, loc=(0, -.015, 0), radius=.036, segments=24, ring_count=16)
        elif i == 1:
            K.prim("uv_sphere", "ssn", K.pbr("z_sn", (1, .7, .2), .4, emit=(1, .62, .18), es=1.4), e_, radius=.085, segments=40, ring_count=26)
        elif i == 2:
            K.prim("uv_sphere", "ssn", Z.TERRA(), e_, scale=(.055, .012, .11), segments=30, ring_count=20)
            K.tube("ssn", [(0, -.012, -.16), (0, -.014, .08)], .007, O.GOLD(), e_)
        else:
            for j in range(3):
                K.prim("cube", "ssn", K.pbr("z_ice", (.62, .84, .95), .15, coat=1.), e_, rot=(0, j * PI / 3, 0), scale=(.012, .010, .11), size=2, bevel=.003)
    g2 = Z.gear(.30, 27, None, (-1.32, 2.9, 1.10), O.GOLD(), .10, 4)
    z, b = Z.ziad((-.95, 1.75, 0), .45), Z.burghi()

    def anim(t, lt, u):
        a = -.35 + .30 * u
        g_.rotation_euler.y = a
        g2.rotation_euler.y = -a * 112 / 27 + .06
        zi(T, t, z, (.55, -.34, 1.52, -.8, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.12, brows=.6, blink=lt - 1.)
        bu(T, t, lt, b, .95, 1.75, -.35, look=(-.5, .9), wide=.7, brow=.4, tilt=-.10, arms=(1.2, 1.3), blink=lt - 1.6)
        cam((lerp(-.75, .55, ease(u)), lerp(-1.65, -1.30, u), lerp(.95, 1.35, u)), (.02, 2.4, 1.38), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_second(S, T):
    """A whole year?! I go round in a second! Burghi spins on his wheel like a top, sparks at the wheel, stops, staggers; his colander goes on turning."""
    st = Z.town(.95)
    b = Z.burghi()
    H = bpy.data.objects["b_head"]
    c = [o for o in H.children if o.name.startswith("cld")][0]
    D = W.Dots(120, (1, .62, .16), 2.4, "spk")
    q = np.random.default_rng(3).random((120, 4))

    def anim(t, lt, u):
        st(.35 * t)
        k = seg(u, .30, .34) * (1 - seg(u, .74, .80))
        dz = seg(u, .80, .86)
        a = 2 * PI * 5 * ease(seg(u, .30, .78))
        c.rotation_euler.z = 2 * PI * 7 * (1 - (1 - seg(u, .30, 1.)) ** 2)
        bu(T, t, lt, b, .06 * math.sin(6 * lt) * dz, 1.5, a, look=(.9 * math.sin(9 * lt) * dz, .6 * math.cos(9 * lt) * dz), wide=.6 + .4 * dz, brow=.9 - .8 * dz, tilt=.16 * math.sin(5 * lt) * dz, arms=(1.2 + 1.0 * k, 1.2 + 1.0 * k), blink=lt - .7)
        h = (q[:, 0] + 3 * t) % 1
        f = 2 * PI * q[:, 1]
        D.set(np.column_stack([.9 * h * np.cos(f), 1.5 + .9 * h * np.sin(f), .03 + .7 * h * q[:, 2] - .4 * h ** 2]), .011 * k * (.3 + q[:, 3]))
        cam((lerp(.55, -.30, ease(u)), lerp(-1.10, -.80, u), lerp(1.0, 1.25, u)), (.0, 1.5, .98), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_tooth(S, T):
    """And a tooth here... The camera flies along the rim, tooth after tooth like a mountain ridge in gold light; on one top stands Burghi, no larger than an ant, and looks down."""
    Z.air("nav30", .8)
    K.light("AREA", (-1.6, .1, 2.6), 60, (1, .76, .42), .7, (0, 1.6, .9)).visible_glossy = False
    K.light("AREA", (2., 1.2, 1.6), 46, Z.SKYL, .8, (0, 1.6, .9)).visible_glossy = False
    R, n = 3.2, 64
    t_ = .30
    a = np.arange(2 * n) * PI / n
    ro = np.where(np.arange(2 * n) % 2 == 0, R + t_ / 2, R - t_ / 2)
    v, f = [], []
    for y in (-.22, .22):
        for r in (ro, np.full(2 * n, R - .75)):
            v += [(r[i] * math.sin(a[i]), y, r[i] * math.cos(a[i])) for i in range(2 * n)]
    N = 2 * n
    for i in range(N):
        j = (i + 1) % N
        f += [(i, j, N + j, N + i), (2 * N + j, 2 * N + i, 3 * N + i, 3 * N + j), (j, i, 2 * N + i, 2 * N + j)]
    E = K.empty("rim", (0, 1.7, -2.35))
    o = K.mesh("rim", v, f, Z.BRZ(), E, smooth=False)
    m = o.modifiers.new("b", "BEVEL")
    m.width, m.segments = .014, 3
    b = Z.burghi()
    b0 = b.scale.copy()

    def anim(t, lt, u):
        g_ = lerp(-.22, .0, ease(u))
        E.rotation_euler.y = g_
        x, z_ = (R + t_ / 2) * math.sin(g_ + .098 * 0), -2.35 + (R + t_ / 2) * math.cos(g_)
        b.scale = b0 * .24
        bu(T, t, lt, b, x, 1.7, .3, z=z_ - .01, look=(.3, -.8), wide=.9, brow=-.6, tilt=g_ + .06 * math.sin(3 * lt), arms=(1.8, 1.8), blink=lt - .8)
        cam((lerp(-1.05, .30, ease(u)), lerp(.55, .75, u), lerp(1.02, 1.12, u)), (lerp(-.35, .03, ease(u)), 1.7, lerp(.92, 1.02, u)), lerp(23, 27, u), roll=lerp(-.16, .05, u))
        return {}
    return anim


def s_ruler(S, T):
    """...about one and a half millimetres! Ziad's giant thumb and finger with a grain of rice next to the tooth: the same size."""
    Z.air("nav30", .8)
    Z.lamps(1., (0, 1.6, 1.2))
    g_ = Z.gear(1.55, 120, None, (.55, 2.0, -.32), Z.BRZ(), .14, 4)
    rc = K.prim("uv_sphere", "ric", O.IVOR(), None, scale=(.038, .034, .115), segments=40, ring_count=28)
    z = Z.ziad((-.62, 2.05, 0), .45)
    b = Z.burghi()

    def anim(t, lt, u):
        g_.rotation_euler.y = .02 * math.floor(2 * t)
        k = ease(seg(u, .05, .45))
        rc.location, rc.rotation_euler = (lerp(-.06, .30, k), 1.56, lerp(1.55, 1.36, k)), (0, lerp(.8, .05, k), 0)
        zi(T, t, z, (lerp(.52, .85, k), -.36, lerp(1.45, 1.30, k), -.6, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.10, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, 1.35, 1.6, -.55, look=(-.8, .2), wide=.5, brow=-.3, tilt=-.14, arms=(1.2, 1.9), blink=lt - 1.1)
        cam((lerp(-.45, .35, ease(u)), lerp(-1.05, -.45, ease(u)), lerp(1.60, 1.48, u)), (.18, 1.8, 1.24), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_clean(S, T):
    """Clean teeth. So the tenant is tidy! Burghi with a huge toothbrush scrubs the teeth of a wheel, foam flies; the wheel shines."""
    st = Z.town(.9)
    g_ = Z.gear(.62, 26, None, (.62, 1.75, .95), O.GOLD(), .12, 5)
    b = Z.burghi()
    br = K.empty("brs", (0, 0, 0))
    K.tube("brs", [(0, 0, -.42), (0, 0, .06), (.02, 0, .20)], .022, Z.TERRA(), br)
    K.prim("cube", "brs", O.IVOR(), br, loc=(.045, 0, .14), scale=(.035, .030, .085), size=2, bevel=.008)
    B_ = CO.Bub(60, .45, .030, .35, 9)

    def anim(t, lt, u):
        st(.35 * t)
        g_.rotation_euler.y = .7 * t
        k = math.sin(13 * lt)
        br.location, br.rotation_euler = (-.05 + .015 * k, 1.42, 1.08 + .10 * k), (0, .35, 0)
        B_.set(t, (.06, 1.45, 1.05), 1.)
        bu(T, t, lt, b, -.46, 1.52, .45, look=(.8, .1 + .2 * k), wide=.3, brow=.95, tilt=.06 * k, arms=(1.4, 1.95 + .18 * k), blink=lt - .8)
        cam((lerp(.60, -.25, ease(u)), lerp(-.95, -.65, u), lerp(1.45, 1.20, u)), (.06, 1.55, 1.02), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim
