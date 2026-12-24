"""FILM 28, scene 12: two hundred metres down: the first look at her at home.

Lines: 0 Z one question was left: where does she hide? so they went down in a small submarine | 1 B a hundred metres... two hundred metres... who switched off the sea? | 2 Z here are caves that a volcano made. And by day in them sleeps... look! | 3 B they are many! all of them in one cave! | 4 Z fourteen may sleep together in a cave. And they do not quarrel | 5 B Ziad and I are two... and we quarrel over the pillow | 6 Z and each one has white spots like no other. Like a finger print | 7 B and at night? | 8 Z she goes out... and lets the current carry her. Without any effort"""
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
SOURCES = [(0, 0, "Nature"), (2, 2, "Fricke et al. 1991"), (4, 4, "FishBase"), (6, 6, "Frontiers in Marine Science"), (8, 8, "Nature")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_hatch)), dict(t0=w(0) - .3, f=live(s_dive)), dict(t0=w(1) - .3, f=live(s_dark)), dict(t0=w(2) - .3, f=live(s_lava)), dict(t0=g(2, .55), f=live(s_eyes)), dict(t0=w(3) - .3, f=live(s_many)),
            dict(t0=w(4) - .3, f=live(s_sleep)), dict(t0=w(5) - .3, f=live(s_pillow)), dict(t0=w(6) - .3, f=live(s_spots)), dict(t0=w(7) - .3, f=live(s_night)), dict(t0=w(8) - .3, f=live(s_drift))]


class Egg:
    """The small submarine: a saffron egg with a glass top, two lamps, two screws; Ziad and Burghi look out. set(t, lt, T, loc, ...)."""

    def __init__(self, crew=True, lamps=1.):
        E = self.E = K.empty("egg", (0, 0, 0))
        hu = K.pbr("c_egg", (.72, .36, .025), .25, coat=.9)
        V.lathe("eg", [(0, -1.42), (.55, -1.36), (.90, -1.10), (1.06, -.70), (1.08, -.30), (1.05, -.18), (1.0, -.18), (1.02, -.30), (1.0, -.70), (.85, -1.05), (.5, -1.28), (0, -1.34)], hu, E, n=90, sy=.86)
        K.prim("torus", "eg", O.BRASS(), E, loc=(0, 0, -.18), scale=(1, .86, 1), major_radius=1.04, minor_radius=.050, major_segments=90)
        V.lathe("eg", [(1.02, -.18), (1.03, .05), (.93, .42), (.68, .74), (.34, .93), (0, .99)], K.pbr("c_dom", (.55, .90, .72), .02, coat=1., alpha=.10), E, n=90, sy=.86)
        V.lathe("eg", [(.20, .95), (.24, .99), (.24, 1.05), (.10, 1.09), (0, 1.10)], O.BRASS(), E, n=50)
        for i in range(8):
            a = 2 * PI * i / 8
            K.prim("uv_sphere", "eg", O.BRASS(), E, loc=(1.05 * math.cos(a), .90 * math.sin(a), -.50), radius=.035, segments=20, ring_count=14)
        for s in (-1, 1):
            K.tube("eg", [(s * .62, -.95, -1.52), (s * .66, .0, -1.56), (s * .62, .95, -1.52)], .045, G.INK(), E)
            for y in (-.45, .45):
                K.tube("eg", [(s * .62, y, -1.52), (s * .52, y, -1.20)], .030, G.INK(), E)
            K.tube("eg", [(s * .98, -.20, -.62), (s * 1.30, -.42, -.52)], .035, O.BRASS(), E)
            V.lathe("eg", [(0, .12), (.10, .10), (.14, -.02), (.15, -.10), (.13, -.10), (0, .02)], hu, K.empty("lh", (s * 1.30, -.50, -.50), E), n=40)
            bpy.data.objects[E.children[-1].name].rotation_euler = (-PI / 2, 0, 0)
        self.bul = K.pbr("c_blb", (1, .86, .56), .2, emit=(1, .74, .36), es=5. * lamps)
        self.L = []
        for s in (-1, 1):
            K.prim("uv_sphere", "eg", self.bul, E, loc=(s * 1.30, -.57, -.50), scale=(.10, .04, .10), segments=26, ring_count=16)
            l = K.light("SPOT", (s * 1.30, -.66, -.50), 900 * lamps, (1, .84, .52), .06, (s * .7, -6, -.7), E)
            l.data.spot_size, l.data.spot_blend = .8, .5
            self.L.append(l)
        self.P = []
        for s in (-1, 1):
            p = K.empty("scr", (s * 1.12, .35, -.75), E)
            for a in range(3):
                b = K.empty("bl", (0, 0, 0), p)
                b.rotation_euler.y = a * 2 * PI / 3
                K.prim("cube", "eg", O.BRASS(), b, loc=(0, 0, .11), rot=(0, 0, .6), scale=(.05, .010, .10), size=2, bevel=.008)
            self.P.append(p)
        il = K.light("POINT", (0, -.55, .45), 7, (1, .78, .44), .2, None, E)
        il.visible_glossy = False
        self.z, self.b = (P.ziad((0, 0, 0), 0), CO.burghi(snorkel=False)) if crew else (None, None)

    def set(self, T, t, lt, p, rz=0., look=(0, 0), wide=0., brow=.4, yaw=0., zh=None, arms=(1., 1.), bl=1.2, tilt=0., rx=0.):
        self.E.location, self.E.rotation_euler = p, (rx, 0, rz)
        for q in self.P:
            q.rotation_euler.y = 9 * t
        if self.z:
            c, s = math.cos(rz), math.sin(rz)
            self.z.location = (p[0] - .42 * c - .12 * s, p[1] - .42 * s + .12 * c, p[2] - 1.10)
            self.z.rotation_euler.z = rz + .12
            zi(T, t, self.z, *(zh or ((.20, -.40, 1.10, -.4, .4), (-.20, -.40, 1.10, -.4, .4))), 1, yaw=yaw, brows=brow, blink=lt - bl)
            bu(T, t, lt, self.b, p[0] + .44 * c + .05 * s, p[1] + .44 * s - .05 * c, rz, z=p[2] - 1.02, look=look, wide=wide, brow=brow, tilt=tilt, arms=arms, blink=lt - bl - .4)


def cave(seed=3, y0=1.0, depth=7., w=4.6, h=3.6, z0=-.2, k=1., mat_=None):
    """A lava cave, open towards the camera: dark basalt with rust; returns nothing."""
    m = mat_ or K.pbr("c_bas", (.050, .046, .034), .85, bump=1.2, bscale=6, col2=(.17, .075, .025), cscale=1.6)
    n, q = 130, 110
    a, y = np.meshgrid(np.linspace(-.45, PI + .45, n), np.linspace(0, 1, q))
    c = np.sqrt(np.clip(1 - np.clip((y - .55) / .45, 0, 1) ** 2, 0, 1))
    r = 1 + .16 * CO.noise(3 * np.cos(a) + 5, 3 * np.sin(a) + 6 * y, seed, 4) + .06 * np.sin(9 * a + 5 * y)
    X_, Z_ = w * r * c * np.cos(a), z0 + h * r * c * np.sin(a)
    Z_ = np.where(Z_ < z0, z0 + .10 * CO.noise(X_ * .8, y * 8, seed + 1, 3), Z_)
    K.mesh("cav", np.stack([X_, y0 + depth * y, Z_], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(q - 1) for i in range(n - 1)], m, None)
    u, v = np.meshgrid(np.linspace(-9, 9, 170), np.linspace(-4, 11, 130))
    K.mesh("cav", np.stack([u, v, z0 + .14 * CO.noise(u * .7, v * .7, seed + 2, 4) - .02], -1).reshape(-1, 3), [(j * 170 + i, j * 170 + i + 1, (j + 1) * 170 + i + 1, (j + 1) * 170 + i) for j in range(129) for i in range(169)], m, None)
    R_ = random.Random(seed)
    for i in range(26):
        s = R_.choice((-1, 1))
        K.prim("ico_sphere", "bld", m, None, loc=(s * R_.uniform(1.9, 4.4), R_.uniform(1.5, 7), z0), scale=(R_.uniform(.2, .7), R_.uniform(.2, .6), R_.uniform(.15, .6)), subdivisions=4)
    # sponges and small corals: the only garden down here
    for i in range(22):
        s, x, yy = R_.choice((-1, 1)), R_.uniform(1.6, 3.9), R_.uniform(1.4, 5.)
        V.lathe("spg", [(.05, 0), (.10, .10), (.14, .24), (.12, .30), (.08, .26), (.05, .10), (0, .08)], K.pbr("c_sp%d" % (i % 3), ((.62, .24, .04), (.60, .46, .18), (.16, .34, .16))[i % 3], .7, bump=.7, bscale=26, sss=.2), None, n=30).location = (s * x, yy, z0 + .05)
        bpy.context.scene.objects[-1] if False else None


def s_hatch(S, T):
    """A brass hatch turns shut; a ping; the round window sinks under the swell; the sky becomes a trembling coin and goes out."""
    P.air("sout27", 1., (0, 5, 0))
    sea = P.Sea(0., y=(-3, 160))
    G_ = Egg(lamps=.4)
    P.key(.7, (0, 2.4, .5))
    q = np.random.default_rng(3).random((260, 4))
    BB = W.Dots(260, (.80, .95, .82), .4, "bub")

    def anim(t, lt, u):
        sea.set(t, .2)
        k = ease(seg(u, .35, 1))
        p = (0, 2.6, lerp(.55, -1.15, k) + .06 * math.sin(2 * t))
        G_.set(T, t, lt, p, .10 * math.sin(t), look=(0, .5), brow=.6, zh=((.20, -.40, 1.10, -.4, .4), (-.36, -.30, 1.50 + .06 * math.sin(9 * lt), -.4, .3)), arms=(1., 2.1 + .2 * math.sin(9 * lt)))
        a = (q[:, 0] + 1.2 * t) % 1
        an = 2 * PI * q[:, 1]
        BB.set(np.column_stack([1.15 * np.cos(an) * (1 + .3 * a), 2.6 + 1.0 * np.sin(an) * (1 + .3 * a), .02 + .14 * a * (1 - a)]), .035 * q[:, 3] * (1 - a) * seg(u, .3, .4))
        cam((lerp(-1.3, .2, u), lerp(-1.9, -1.4, u), lerp(1.35, .75, u)), (0, 2.6, lerp(.45, .10, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_dive(S, T):
    """So they went down in a small submarine. The egg sinks along a wall of black lava with sponges, its lamps cut two cones through the green; a jelly bell, a slow shark shadow above."""
    D.deep(.9, "jade", 420)
    m = K.pbr("c_bas", (.050, .046, .034), .85, bump=1.2, bscale=6, col2=(.17, .075, .025), cscale=1.6)
    n = 200
    y, z = np.meshgrid(np.linspace(-3, 15, n), np.linspace(-9, 9, n))
    x = 2.6 + 1.3 * CO.noise(y * .4, z * .35, 4, 5) + .35 * np.sin(1.2 * z)
    K.mesh("wll", np.stack([x + .12 * y, y, z], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], m, None)
    G_ = Egg()
    for l in G_.L:
        l.data.energy = 1500
    bb = CO.Bub(60, 2.4, .035, .8, 4)
    import aqua as AQ
    sh = [AQ.fish(None, (.60, .30, .05), (.30, .12, .02), .8, i) for i in range(18)]
    q = random.Random(4)
    H0 = [(q.uniform(-2.8, 1.2), q.uniform(3.5, 7.5), q.uniform(-1.5, 3.4)) for _ in sh]

    def anim(t, lt, u):
        p = (-.25 + .1 * math.sin(t), 3.2, lerp(2.7, .55, ease(u)))
        G_.set(T, t, lt, p, .45, look=(.5, -.4), brow=.7, wide=.3, yaw=.1)
        bb.set(t, (p[0], p[1] + .3, p[2] + .9))
        for i, ((F, mv), (a, b, c)) in enumerate(zip(sh, H0)):
            F.location = (a + .8 * lt - 1, b, c + .1 * math.sin(2 * t + i))
            F.rotation_euler = (0, 0, PI / 2)
            mv(t + i) if callable(mv) else None
        cam((lerp(-1.7, -.6, u), lerp(-1.9, -1.4, u), lerp(1.4, .35, u)), (lerp(.0, .15, u), 3.4, lerp(1.9, .72, ease(u))), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_dark(S, T):
    """A hundred metres... two hundred... who switched off the sea? From inside the glass: outside the green turns bottle, then ink; Burghi taps a brass depth dial, then a light switch: click, click."""
    D.deep(1., "jade", 360)
    G_ = Egg(lamps=.0)
    f = P.scale_dial((0, 0, 0), .0001) if False else None
    dl = K.empty("dal", (0, 0, 0))
    K.prim("cylinder", "dl", O.IVOR(), dl, rot=(PI / 2, 0, 0), radius=.20, depth=.03, vertices=70)
    K.prim("torus", "dl", O.BRASS(), dl, loc=(0, -.01, 0), rot=(PI / 2, 0, 0), major_radius=.205, minor_radius=.024, major_segments=70)
    for i in range(11):
        a = -2.2 + 4.4 * i / 10
        K.prim("cube", "dl", G.INK(), dl, loc=(.155 * math.sin(a), -.018, .155 * math.cos(a)), rot=(0, a, 0), scale=(.005, .003, .020), size=2)
    nd = K.empty("ndl", (0, -.024, 0), dl)
    K.prim("cube", "dl", P.RUST(), nd, loc=(0, 0, .065), scale=(.008, .003, .085), size=2, bevel=.002)
    big = [l for l in bpy.data.objects if l.type == "LIGHT" and l.data.energy > 2000]
    E0 = [l.data.energy for l in big]
    gm = [m for m in bpy.data.materials if m.name.lower().startswith("grad")]

    def anim(t, lt, u):
        k = ease(seg(u, .05, .70))
        for l, e in zip(big, E0):
            l.data.energy = e * (1 - .97 * k)
        p = (0, 2.7, .75 + .05 * math.sin(1.5 * t))
        G_.set(T, t, lt, p, -.05, look=(lerp(-.5, .1, seg(u, .7, .75)), lerp(-.5, .5, seg(u, .7, .75))), brow=lerp(.4, -.7, k), wide=.7 * k, arms=(1.2, 1.4 + .15 * math.sin(16 * lt) * (u > .7)), tilt=.06)
        dl.location, dl.rotation_euler = (.0, 1.72, .30), (-.15, 0, 0)
        nd.rotation_euler.y = lerp(-2.1, 1.0, ease(seg(u, .05, .65))) + .03 * math.sin(20 * t)
        cam((lerp(.95, -.20, ease(u)), lerp(-.35, .05, u), lerp(1.05, 1.15, u)), (.05, 2.4, lerp(.88, .92, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_lava(S, T):
    """Here are caves that a volcano made. The memory of the rock: a glowing river of lava runs into the sea and freezes into tubes; it cools, darkens, and the egg floats in front of the black mouth."""
    D.deep(.55, "green", 300)
    m = N.flow("c_flw", 2.0, 1.1, .5) if False else K.pbr("c_lvg", (.10, .045, .02), .7, bump=1.2, bscale=6, col2=(.5, .10, .01), cscale=1.6, emit=(1, .22, .02), es=1.2)
    cave(5, 2.2, 7., 3.4, 2.7, -.1, mat_=m)
    n = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    G_ = Egg()
    st = CO.Bub(140, 3.2, .05, 5., 8)
    L_ = K.light("AREA", (0, 3.5, 3.4), 160, (1, .36, .08), 2., (0, 4, 0))
    D.key(.35, (0, 2.6, .8))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        n.default_value = 1.2 * (1 - k) * (.85 + .15 * math.sin(6 * t))
        L_.data.energy = 200 * (1 - k)
        st.set(1.6 * t, (0, 3.2, .0), 1 - k)
        G_.set(T, t, lt, (lerp(3.6, 1.15, ease(seg(u, .3, .95))), 1.9, 1.35 + .05 * math.sin(2 * t)), lerp(-1.0, 2.5 - PI, 0) * .0 - .55 + PI * .0, look=(-.6, 0), brow=.5, wide=.5)
        G_.E.scale = (.62,) * 3
        G_.z.scale = (.62,) * 3 if False else G_.z.scale
        cam((lerp(-1.4, .1, u), lerp(-2.4, -1.7, u), lerp(1.0, 1.35, u)), (lerp(-.1, .25, u), 3.0, 1.15), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_eyes(S, T):
    """And by day in them sleeps... look! Black. Two golden discs. Four. Eight. Sixteen; they float, they blink one after the other."""
    D.deep(.10, "green", 160)
    cave(5, 1.6, 7., 3.4, 2.7, -.1)
    m = K.pbr("c_gey", (.80, .60, .10), .10, coat=1., emit=(.90, .60, .10), es=1.4)
    q = random.Random(8)
    EY, PS = [], [(0, 2.8, 1.25), (-1.05, 3.4, .75), (1.1, 3.3, 1.65), (-.6, 3.9, 1.9), (.75, 3.7, .60), (-1.7, 4.2, 1.45), (1.9, 4.3, 1.05), (.1, 4.8, 1.55), (-1.1, 5., .85), (1.2, 5.2, 1.95), (-2.0, 5.3, 2.05), (2.3, 5.2, 1.8)]
    for i, p in enumerate(PS):
        for s in (-1, 1):
            e = K.empty("gey", (p[0] + s * .15, p[1], p[2]))
            K.prim("uv_sphere", "ge", m, e, scale=(.085, .03, .085), segments=40, ring_count=24)
            K.prim("uv_sphere", "ge", G.INK(), e, loc=(0, -.022, 0), scale=(.040, .014, .050), segments=30, ring_count=18)
            EY.append((e, i))

    def anim(t, lt, u):
        on = 0 if u < .06 else 1 if u < .28 else 2 if u < .42 else 4 if u < .54 else 8 if u < .66 else 12
        for e, i in EY:
            o = seg(u, (.06, .28, .42, .42, .54, .54, .54, .54, .66, .66, .66, .66)[i] + .01 * i, (.06, .28, .42, .42, .54, .54, .54, .54, .66, .66, .66, .66)[i] + .01 * i + .05)
            bl = 1 - .95 * max(0, math.sin(PI * min(1, ((lt + .53 * i) % 2.3) / .16))) if ((lt + .53 * i) % 2.3) < .16 else 1
            e.scale = (1, 1, max(.001, o * bl))
            e.hide_render = i >= on
            for c in e.children:
                c.hide_render = i >= on
            e.location.z = PS[i][2] + .03 * math.sin(1.4 * t + i)
        cam((lerp(-.35, .25, u), lerp(-.2, -1.3, ease(u)), 1.25), (0, 3.4, 1.28), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


ROOM = [(-1.55, 2.9, .75, .30), (.05, 3.1, .55, -.2), (1.65, 3.0, .85, .45), (-.80, 3.8, 1.45, -.35), (.95, 3.9, 1.55, .15), (-2.1, 4.2, 1.75, .5), (2.3, 4.3, 1.75, -.3), (.05, 4.6, 1.15, .1), (-1.25, 5.1, 2.25, -.1), (1.4, 5.2, 2.35, .3), (.0, 5.4, 2.0, -.4), (-2.3, 5.4, .95, .2), (2.4, 5.5, 1.1, .1), (.3, 2.5, 2.35, .6)]


def many(n=14, s=1.25):
    L_ = []
    for i in range(n):
        F, act = CO.cola(None, s * (.92 + .16 * ((i * 7) % 5) / 4), m=CO.skin("c_i%02d" % (i % 7), (.010 + .004 * (i % 3), .070 + .010 * (i % 4), .110 + .010 * (i % 3)), (.80, .66, .40), 7. + 1.1 * (i % 7), .28 + .012 * (i % 5)))
        L_.append((F, act))

    def f(t, lt, nap=1., sw=.08):
        for i, (F, act) in enumerate(L_):
            x, y, z, r = ROOM[i]
            F.location = (x + .05 * math.sin(.7 * t + i), y, z + .05 * math.sin(.9 * t + 2 * i))
            F.rotation_euler = (.04 * math.sin(.8 * t + i), .05 * math.sin(.6 * t + i), r + (PI if i % 3 == 1 else 0))
            act(t + i, sw, .35, .06 + .05 * math.sin(1.2 * t + i), (.3, .1), lt - .5 - .21 * i, brow=nap, f=.7)
    return f, L_


def s_many(S, T):
    """They are many! All of them in one cave! The lamps go on: fourteen blue giants hang in the black hall like coats in a wardrobe; the egg in front, very small, Burghi counts with his claw."""
    D.deep(.6, "green", 200)
    cave(5, 1.6, 7., 4.0, 3.3, -.1)
    f, L_ = many()
    G_ = Egg(lamps=0)
    K.light("AREA", (-1.8, -1.6, 2.4), 210, (1, .82, .50), .8, (0, 3.6, 1.2)).visible_glossy = False
    K.light("AREA", (2.2, -1.2, 1.6), 90, (.5, 1, .74), 1., (0, 3.6, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        f(t, lt, .35)
        G_.set(T, t, lt, (lerp(-1.75, -1.55, u), .55, .55 + .04 * math.sin(2 * t)), 2.75 - PI, look=(.7, .5), brow=.8, wide=1, arms=(1.0, 1.7 + .3 * math.sin(7 * lt)), yaw=-.2)
        cam((lerp(.9, .0, u), lerp(-3.6, -2.7, u), lerp(1.0, 1.5, u)), (lerp(-.4, -.1, u), 3.0, 1.15), 19, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_sleep(S, T):
    """Fourteen may sleep together. And they do not quarrel. Slow flight between the sleepers: a fin gives way, one drifts against another; both say sorry with an eyelid; from one mouth a chain of small bubbles: snore."""
    D.deep(.6, "green", 200)
    cave(5, 1.2, 7.5, 4.2, 3.4, -.1)
    f, L_ = many()
    bb = [CO.Bub(16, 1.0, .022, .05, 20 + i) for i in range(4)]
    K.light("AREA", (-1.8, -.8, 3.0), 200, (1, .80, .48), .8, (0, 3.4, 1.2)).visible_glossy = False
    K.light("AREA", (2.2, -.4, 1.0), 80, (.5, 1, .74), 1., (0, 3.6, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        f(t, lt, .85)
        k = math.sin(PI * seg(u, .35, .75))
        L_[1][0].location.x -= .55 * k
        L_[0][0].location.x -= .20 * max(0, k - .4)
        for i, b in enumerate(bb):
            x, y, z, r = ROOM[i]
            a = L_[i][0].rotation_euler.z
            b.set(t, (L_[i][0].location.x - .62 * math.cos(a), y - .62 * math.sin(a), z), .5 + .5 * math.sin(1.6 * t + i))
        cam((lerp(-2.2, 1.6, ease(u)), lerp(-.4, .1, u), lerp(1.3, 1.0, u)), (lerp(-.6, .4, u), 3.6, lerp(1.0, 1.35, u)), 20, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_pillow(S, T):
    """Ziad and I are two... and we quarrel over the pillow. In the egg: one long pillow, one at each end, they pull; feathers fill the glass like a snow globe."""
    D.deep(.7, "green", 200)
    G_ = Egg(lamps=.3)
    D.key(.55, (0, 2.6, .9))
    pl = K.prim("cube", "plw", K.pbr("c_plw", (.80, .66, .40), .9, bump=.4, bscale=30, sss=.2), None, size=2, bevel=.4)
    q = np.random.default_rng(3).random((130, 4))
    FT = W.Dots(130, (.88, .80, .60), .15, "fth")

    def anim(t, lt, u):
        s_ = math.sin(5 * lt)
        p = (.03 * s_, 2.6, .75 + .03 * math.sin(3 * t))
        G_.set(T, t, lt, p, 0, look=(-.7, .1), brow=-.9, wide=.2, yaw=-.35, zh=((.30 + .06 * s_, -.42, 1.12, -.4, .3), (.05 + .06 * s_, -.44, 1.05, -.4, .3)), arms=(1.55, 1.3), tilt=.08 * s_)
        G_.E.rotation_euler.y = .05 * s_
        pl.location, pl.rotation_euler, pl.scale = (.06 + .08 * s_, 1.98, .72), (0, .10 * s_, 0), (.34 + .05 * abs(s_), .09, .15 - .02 * abs(s_))
        k = seg(u, .45, .6)
        a, r = 2 * PI * q[:, 0] + 1.2 * t, .75 * np.sqrt(q[:, 1])
        FT.set(np.column_stack([r * np.cos(a), 2.6 + .8 * r * np.sin(a) - .1, .80 + .62 * ((q[:, 2] + .2 * t) % 1) * (1 - .5 * r)]), .016 * q[:, 3] * (q[:, 0] < k))
        cam((lerp(-.8, .25, u), lerp(-.75, -.35, u), lerp(1.15, 1.0, u)), (.02, 2.5, .95), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_spots(S, T):
    """And each one has white spots like no other. Three flanks side by side pass a brass reading glass; under the glass the spots light up one by one and join to lines, each a different star sign."""
    D.deep(.7, "green", 160)
    D.key(.6, (0, 2.8, 1.2))
    L_ = [CO.cola(None, 2.3, m=CO.skin("c_i%02d" % i, (.010, .075, .115), (.80, .66, .40), 6.5 + 1.7 * i, .31)) for i in range(3)]
    q = random.Random(12)
    SG = []
    for i in range(3):
        pts = [(-.24 + .085 * j + q.uniform(-.02, .02), q.uniform(-.075, .085)) for j in range(6)]
        E = L_[i][0]
        g_ = []
        for j, (x, z) in enumerate(pts):
            h, w, z0 = (float(np.interp(x, CO.XS, v)) for v in (CO.HS, CO.WS, CO.ZS))
            y = -w * math.sqrt(max(0, 1 - ((z - z0) / h) ** 2)) * -1
            pts[j] = (x, y + .012, z)
            g_.append((K.prim("uv_sphere", "sgn", K.pbr("c_sgn", (1, .74, .28), .3, emit=(1, .62, .16), es=1.8), E, loc=pts[j], radius=.013, segments=20, ring_count=14), j / 6))
        for j in range(5):
            g_.append((K.tube("sgn", [Vector(pts[j]), Vector(pts[j + 1])], .0035, K.pbr("c_sgn", (1, .74, .28), .3), E), (j + .7) / 6))
        SG.append(g_)
    Rg = K.empty("lup", (0, 0, 0))
    K.prim("torus", "lp", O.BRASS(), Rg, rot=(PI / 2, 0, 0), major_radius=.46, minor_radius=.035, major_segments=90)
    K.tube("lp", [(.35, 0, -.35), (.85, 0, -.85)], .04, O.WOOD(1), Rg)

    def anim(t, lt, u):
        for i, (F, act) in enumerate(L_):
            z = 1.95 - .78 * i
            F.location, F.rotation_euler = ((.15 * (-1) ** i) + .05 * math.sin(t + i), 2.7 + .10 * i, z + .02 * math.sin(1.4 * t + i)), (0, 0, PI)
            act(t + i, .18, .5, 0, (.3, 0), lt - .8 - .5 * i)
            k = seg(u, .05 + .30 * i, .33 + .30 * i)
            for o, f in SG[i]:
                o.hide_render = f > k - .001
        v = min(2, u / .31)
        Rg.location = (lerp(.45, -.35, (v % 1) if v < 2 else min(1, (u - .62) / .3)), 2.1, lerp(1.95, .39, ease(seg(u, .28, .36)) * .5 + ease(seg(u, .58, .66)) * .5))
        cam((lerp(-.9, .35, u), lerp(-1.4, -1.0, u), lerp(1.55, .95, u)), (0, 2.6, lerp(1.45, .95, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_night(S, T):
    """And at night? Burghi presses his beak flat against the glass; outside, above, the last green goes; a moon like a wet coin."""
    D.deep(.35, "dusk", 260)
    G_ = Egg(lamps=.3)
    D.key(.45, (0, 2.6, .9))
    K.prim("uv_sphere", "moo", K.pbr("c_moo", (.80, .84, .62), .6, emit=(.70, .84, .56), es=1.1, bump=.6, bscale=5), None, loc=(-4.5, 26, 9.5), radius=1.6, segments=50, ring_count=30)

    def anim(t, lt, u):
        G_.set(T, t, lt, (0, 2.6, .8 + .04 * math.sin(1.5 * t)), .10, look=(.2, lerp(-.1, .8, u)), brow=.3, wide=.8, yaw=.15, arms=(1.7, 1.7))
        cam((lerp(.95, .35, u), lerp(-.45, .10, u), lerp(.65, .85, u)), (lerp(.1, .28, u), 2.5, lerp(1.0, 1.06, u)), 22, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_drift(S, T):
    """She goes out... and lets the current carry her. Without any effort. She floats over dark dunes, fins spread like sails, belly up for a moment, then sideways; long threads of light show the stream; a lantern fish looks after her."""
    D.deep(.65, "green", 520, floor=None)
    F, act = CO.cola(None, 2.4)
    n = 170
    X_, Y_ = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-3, 26, n))
    K.mesh("dun", np.stack([X_, Y_, -.55 + .35 * np.sin(.7 * X_ + .8 * np.sin(.35 * Y_)) + .05 * np.sin(6 * X_ + 2 * np.sin(Y_))], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("c_dun", (.16, .13, .07), .9, bump=.6, bscale=20), None)
    q = np.random.default_rng(5).random((900, 4))
    ST = W.Dots(900, (.55, .95, .68), 1.0, "str")
    K.light("AREA", (-1.6, -.6, 4.0), 170, (.62, 1, .76), 1.2, (0, 3, 1.1)).visible_glossy = False
    K.light("AREA", (2.2, .2, 1.4), 60, (1, .76, .42), .9, (0, 3, 1.1)).visible_glossy = False
    ln = []
    for i in range(7):
        e = K.empty("lnf", (0, 0, 0))
        K.prim("uv_sphere", "lf", K.pbr("c_lnf", (.05, .10, .08), .3, coat=.8), e, scale=(.13, .035, .055), segments=24, ring_count=16)
        for j in range(5):
            K.prim("uv_sphere", "lf", K.pbr("c_lfg", (.6, 1, .5), .3, emit=(.5, 1, .35), es=4.), e, loc=(-.08 + .04 * j, -.032, -.025), radius=.007, segments=12, ring_count=8)
        ln.append(e)

    def anim(t, lt, u):
        F.location = (lerp(.9, -.55, u), 3.0, 1.15 + .15 * math.sin(.9 * t))
        F.rotation_euler = (lerp(.15, -1.0, math.sin(PI * seg(u, .2, .9)) * .8), .18 * math.sin(.8 * t), lerp(-.35, .35, u))
        act(t, .10, .35, .05, (.3, .4), lt - 1.4, f=.6, brow=.3)
        a = (q[:, 0] - .16 * t) % 1
        row = np.floor(q[:, 1] * 26) / 26
        ST.set(np.column_stack([-7 + 14 * a, 1.2 + 6.5 * row, .1 + 3.0 * ((row * 7.3) % 1) + .28 * np.sin(5 * a + 9 * row + .5 * t)]), .008 * (.4 + q[:, 3]))
        for i, e in enumerate(ln):
            e.location = (2.3 - .45 * i - .3 * u * 3 + .1 * math.sin(2 * t + i), 2.1 + .35 * (i % 3), .30 + .30 * (i % 4) + .05 * math.sin(3 * t + i))
            e.rotation_euler = (0, 0, .15 * math.sin(4 * t + i))
        cam((lerp(1.3, -.8, u), lerp(-1.2, -.6, u), lerp(.65, 1.55, u)), (lerp(.35, -.25, u), 3.0, 1.12), 20, roll=lerp(.10, -.10, u))
        return {}
    return anim
