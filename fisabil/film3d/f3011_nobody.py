"""FILM 30, scene 11: nobody is at home. Who made it?

Lines: 0 B I searched all the rooms: nobody! | 1 Z because the scholar was not in the box; he stood in front of it! | 2 B and who is he? | 3 Z we do not know; and we found no signature | 4 B he made all this... and forgot to write who he is?! | 5 Z but he wrote on the lid: how the box works! | 6 B a user's guide! and nobody has read it! | 7 Z his words stayed under the rust until the rays read them | 8 B the slowest post in history!"""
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
SOURCES = [(5, 5, "Scientific American"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_doors)), dict(t0=w(0) - .3, f=live(s_nobody)), dict(t0=w(1) - .3, f=live(s_because)), dict(t0=g(1, .55), f=live(s_before)), dict(t0=w(2) - .3, f=live(s_who)), dict(t0=w(3) - .3, f=live(s_unknown)),
            dict(t0=w(4) - .3, f=live(s_forgot)), dict(t0=w(5) - .3, f=live(s_lid)), dict(t0=w(6) - .3, f=live(s_guide)), dict(t0=w(7) - .3, f=live(s_rust)), dict(t0=w(8) - .3, f=live(s_post))]


LET = "ΗΛΙΟΣΕΛΗΝΩΡΑΚΤΥΣ"


def letters(rows, cols, w=1.3, h=.9, m=None, par=None, size=.07, seed=3, y=0.):
    """A field of small old letters on a plate facing -y; returns the objects row by row."""
    q = random.Random(seed)
    L_ = []
    for j in range(rows):
        for i in range(cols):
            if q.random() < .13:
                continue
            c = bpy.data.curves.new("grk", "FONT")
            c.body, c.size, c.align_x, c.align_y, c.extrude = LET[q.randrange(len(LET))], size, "CENTER", "CENTER", .003
            o = bpy.data.objects.new("grk", c)
            bpy.context.collection.objects.link(o)
            o.parent = par
            o.location, o.rotation_euler = (-w / 2 + w * i / (cols - 1), y, h / 2 - h * j / (rows - 1)), (PI / 2, 0, 0)
            c.materials.append(m)
            L_.append((o, i, j))
    return L_


def house(k=1., n=5, m=3, y=3.0):
    """The box as a doll's house: a wall of small rooms with round doors of bronze, each on its hinge; warm light inside. Returns the doors [(E, i, j)]."""
    Z.air("nav30", .8 * k)
    Z.lamps(1.05 * k, (0, 2.2, 1.3))
    O.parquet(-4, 6, 9)
    W_ = Z.WD(0)
    D_ = []
    for i in range(n):
        for j in range(m):
            x, z = (i - (n - 1) / 2) * .66, .45 + .72 * j
            K.prim("cube", "hse", Z.WD((i + j) % 3), None, loc=(x, y + .40, z), scale=(.32, .02, .345), size=2, bevel=.006)
            for s in (-1, 1):
                K.prim("cube", "hse", W_, None, loc=(x + s * .325, y + .15, z), scale=(.012, .27, .36), size=2, bevel=.004)
                K.prim("cube", "hse", W_, None, loc=(x, y + .15, z + s * .355), scale=(.33, .27, .012), size=2, bevel=.004)
            K.light("POINT", (x, y + .12, z + .22), 1.1, Z.AMB, .05)
            q = (3 * i + 5 * j) % 6
            if q == 0:
                Z.gear(.20, 24, None, (x, y + .30, z), None, .04, 4)
            elif q == 1:                                                 # a small bed, made
                K.prim("cube", "hse", O.WOOD(1), None, loc=(x, y + .20, z - .27), scale=(.22, .12, .03), size=2, bevel=.01)
                K.prim("cube", "hse", Z.CREAM(), None, loc=(x + .04, y + .20, z - .225), scale=(.18, .11, .025), size=2, bevel=.02)
            elif q == 2:                                                 # an oil lamp and a stool
                K.prim("cylinder", "hse", O.WOOD(1), None, loc=(x, y + .18, z - .24), radius=.08, depth=.20, vertices=40, bevel=.01)
                K.prim("uv_sphere", "hse", K.pbr("z_olm", (1, .7, .3), .4, emit=(1, .60, .20), es=2.), None, loc=(x, y + .18, z - .09), scale=(.02, .02, .036), segments=20, ring_count=14)
            elif q == 3:                                                 # a shelf with scrolls
                for a in range(6):
                    K.prim("cylinder", "hse", Z.CREAM(), None, loc=(x - .15 + .06 * a, y + .22, z - .29 + .05 * (a % 2)), rot=(PI / 2, 0, 0), radius=.028, depth=.20, vertices=24)
            elif q == 4:
                K.prim("torus", "hse", O.GOLD(), None, loc=(x, y + .34, z + .02), rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.014, major_segments=60)
            else:
                Z.amphora((x, y + .20, z - .33), .36)
            e_ = K.empty("dor", (x - .29, y - .13, z))
            K.prim("cylinder", "hse", (Z.BRZ(), Z.NAVY(), Z.TERRA())[(i + 2 * j) % 3], e_, loc=(.29, 0, 0), rot=(PI / 2, 0, 0), radius=.29, depth=.03, vertices=70, bevel=.008)
            K.prim("torus", "hse", O.GOLD(), e_, loc=(.29, -.012, 0), rot=(PI / 2, 0, 0), major_radius=.27, minor_radius=.012, major_segments=70)
            K.prim("uv_sphere", "hse", O.GOLD(), e_, loc=(.50, -.03, 0), radius=.025, segments=20, ring_count=14)
            D_.append((e_, i, j))
    return D_


def s_doors(S, T):
    """The box as a house of fifteen little rooms; round doors clap open and shut like in an old farce; in no room is there anybody."""
    D_ = house()

    def anim(t, lt, u):
        for e_, i, j in D_:
            a = .5 + .5 * math.sin(2.6 * t + 2.1 * i + 1.3 * j)
            e_.rotation_euler.z = -2.0 * ease(seg(a, .35, .75))
        cam((lerp(-1.1, .75, ease(u)), lerp(-.60, .55, ease(u)), lerp(1.75, 1.05, u)), (lerp(-.15, .25, u), 3.1, lerp(1.15, 1.10, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_nobody(S, T):
    """I searched all the rooms: nobody! Burghi with a lamp on his colander opens a round door: a made bed, tiny; shuts it, disappointed."""
    D_ = house(.95)
    b = Z.burghi()
    tr, li = Z.torch()

    def anim(t, lt, u):
        for e_, i, j in D_:
            a = 1. if (i, j) in ((3, 1), (1, 2), (4, 0)) else 0
            if (i, j) == (2, 1):
                a = ease(seg(u, .02, .2)) * (1 - ease(seg(u, .62, .78)))
            e_.rotation_euler.z = -2.0 * a
        bu(T, t, lt, b, -.52, 2.25, lerp(1.9, .35, seg(u, .45, .65)), look=(lerp(.6, .0, seg(u, .45, .6)), .1), wide=.5, brow=-.8, tilt=.12 * seg(u, .5, .7), arms=(1.4 + .6 * seg(u, .6, .8), 1.6 + .5 * seg(u, .6, .8)), blink=lt - 1.1)
        tr.location, tr.rotation_euler = (-.22, 1.98, 1.02), (0, 0, -.2)
        cam((lerp(.55, -.25, ease(u)), lerp(.05, .20, u), lerp(1.45, 1.25, u)), (-.15, 2.6, 1.12), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_because(S, T):
    """Because the scholar was not in the box... Ziad gently shuts the last little door, one finger; looks up; the light on the wall goes to gold."""
    D_ = house(.9)
    z = Z.ziad((-.42, 2.05, 0), .35)

    def anim(t, lt, u):
        for e_, i, j in D_:
            e_.rotation_euler.z = -1.9 * (1 - ease(seg(u, .15, .55))) if (i, j) == (2, 1) else 0
        k = ease(seg(u, .10, .50))
        zi(T, t, z, (lerp(.66, .50, k), lerp(-.50, -.35, k), 1.18, -.6, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.45, .05, seg(u, .55, .75)), brows=.6, blink=lt - .8)
        cam((lerp(-.65, .20, ease(u)), lerp(.25, .45, u), lerp(1.45, 1.38, u)), (-.10, 2.4, 1.28), 23, roll=lerp(-.04, .04, u))
        return {}
    return anim


def shade(k=1.):
    """An old workshop at evening: a bench, the box on it, a window of gold light; before it a figure as a dark shape only: beard, cloak, a file in its hand. Returns (figure E, arm E, box)."""
    Z.air("nav30", .45 * k, (0, 2.6, 1.2))
    K.world((.010, .008, .010), 1.)
    O.parquet(-4, 7, 9)
    K.prim("cube", "wsp", K.pbr("z_wal", (.30, .19, .09), .95, bump=.5, bscale=6), None, loc=(0, 4.6, 1.6), scale=(4, .06, 1.8), size=2)
    for x in (-.62, .0, .62):
        for z in (1.45, 2.05):
            K.prim("cube", "wsp", K.pbr("z_win", (1, .75, .4), .5, emit=(1, .60, .22), es=1.6), None, loc=(x, 4.52, z), scale=(.28, .02, .27), size=2)
    K.light("AREA", (0, 4.3, 1.8), 170 * k, (1, .66, .30), 1.6, (0, 1.5, .9)).visible_glossy = False
    K.light("AREA", (-2.4, .2, 2.4), 26 * k, Z.SKYL, 1.2, (0, 2.4, 1.1)).visible_glossy = False
    P.table(0, 2.55, .74, 1.05)
    x = Z.Box(.72)
    x.E.location = (.30, 2.50, .74)
    for i in range(7):
        Z.gear(.05 + .02 * (i % 3), 14 + 3 * (i % 3), None, (-.62 + .13 * i, 2.22 + .04 * (i % 2), .765), None, .02, 4, rot=(-PI / 2, 0, 0))
    f = Z.statue("expert1", (-.28, 2.95, .10), .15, 1.12)                   # only a dark shape: nobody knows the face
    m = K.pbr("z_shd", (.012, .012, .020), .9)

    def walk(o):
        for c in o.children:
            yield c
            yield from walk(c)
    for o in walk(f.R):
        for q in getattr(o, "material_slots", ()):
            q.material = m
    tl = K.empty("tol", (0, 0, 0))
    K.tube("tol", [(0, 0, 0), (.22, .02, .03)], .010, O.BRASS(), tl)
    return f, tl, x


def s_before(S, T):
    """...he stood in front of it! Two thousand years ago, a workshop in gold light: a dark shape files at a small wheel; sparks of dust in the light; his face we do not see."""
    f, tl, x = shade()
    D = W.Dots(160, (1, .74, .36), 1.6, "dus")
    q = np.random.default_rng(2).random((160, 4))

    def anim(t, lt, u):
        x.set(.4 + .1 * t, 1.5 + t, t)
        q_ = .035 * math.sin(9 * t)
        f.pose(t, look=(.4, -.3), lean=.10, nod=.18, a=(.46 + q_, -.42, .92), b=(-.32, -.44, .86), blink=9)
        tl.location = (.10 + q_, 2.42, 1.10)
        D.set(np.column_stack([3 * (q[:, 0] - .5) + .1 * np.sin(t + 9 * q[:, 3]), 1.4 + 2.4 * q[:, 1], .6 + (1.9 * q[:, 2] - .10 * t) % 1.9]), .006 * (.4 + q[:, 3]))
        cam((lerp(-1.1, .55, ease(u)), lerp(-.10, .35, u), lerp(1.45, 1.20, u)), (.0, 2.8, 1.18), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_who(S, T):
    """And who is he? Burghi holds up his lamp to the dark shape's face; it turns away, politely."""
    f, tl, x = shade(1.1)
    f.R.location = (.42, 2.15, .10)
    tl.location = (0, 50, 0)
    b = Z.burghi()
    tr, li = Z.torch()

    def anim(t, lt, u):
        x.set(.4, 1.5 + t, t)
        f.R.rotation_euler.z = lerp(-.9, -3.0, ease(seg(u, .35, .75)))
        f.pose(t, a=(.42, -.12, .72), b=(-.42, -.12, .72), blink=9)
        bu(T, t, lt, b, -.38, 1.7, .55, look=(.8, .5), wide=.8, brow=.4, tilt=.20 * ease(seg(u, .4, .8)), arms=(1.2, 2.0), blink=lt - .6)
        tr.location, tr.rotation_euler = (.0, 1.42, 1.30), (0, 0, -.5)
        cam((lerp(-.55, .05, u), lerp(-.60, -.40, u), lerp(1.20, 1.35, u)), (.05, 1.9, 1.20), 22, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_unknown(S, T):
    """We do not know. And we found no signature. An empty golden frame on a wall; in it stands only a question; Ziad runs his light over the lower edge: nothing."""
    Z.gallery(.75)
    e_ = K.empty("frm", (.40, 2.9, 1.52))
    for s in (-1, 1):
        K.prim("cube", "frm", O.GOLD(), e_, loc=(s * .52, 0, 0), scale=(.05, .04, .70), size=2, bevel=.02)
        K.prim("cube", "frm", O.GOLD(), e_, loc=(0, 0, s * .66), scale=(.56, .04, .05), size=2, bevel=.02)
    K.prim("cube", "frm", Z.NAVY(), e_, loc=(0, .02, 0), scale=(.50, .01, .64), size=2)
    m = K.pbr("z_shd", (.012, .012, .020), .9)
    K.prim("uv_sphere", "frm", m, e_, loc=(0, .0, .16), scale=(.17, .02, .22), segments=50, ring_count=30)
    K.prim("uv_sphere", "frm", m, e_, loc=(0, .0, -.02), scale=(.12, .02, .17), segments=50, ring_count=30)
    K.prim("uv_sphere", "frm", m, e_, loc=(0, .0, -.52), scale=(.40, .02, .34), segments=50, ring_count=30)
    z = Z.ziad((-.40, 1.95, 0), .5)
    tr, li = Z.torch()

    def anim(t, lt, u):
        k = lerp(-.32, .32, .5 - .5 * math.cos(PI * 1.6 * seg(u, .35, 1.)))
        tr.location, tr.rotation_euler = (.12, 1.55, 1.12), (0, 0, -.25 - .5 * k)
        zi(T, t, z, (.50, -.42, 1.10, -.4, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.05, .5, seg(u, .3, .45)), pitch=.03, brows=-.2, tilt=.05, blink=lt - .8)
        cam((lerp(-.50, .30, ease(u)), lerp(-.60, -.25, u), lerp(1.50, 1.40, u)), (.10, 2.4, 1.40), 21, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_forgot(S, T):
    """He made all this... and forgot to write who he is?! Burghi writes his own name on everything at once: with a brush on the box, the wall, his belly: B, B, B."""
    Z.gallery(.95)
    x = Z.Box(.75)
    Z.plinth((.55, 1.75, 0), .55, .36)
    x.E.location = (.55, 1.75, .56)
    b = Z.burghi()
    br = K.empty("bru", (0, 0, 0))
    K.tube("bru", [(0, 0, 0), (.10, -.02, .22)], .012, O.WOOD(1), br)
    K.prim("cone", "bru", Z.TERRA(), br, loc=(-.012, 0, -.03), rot=(PI, 0, 0), radius1=.022, radius2=.003, depth=.07, vertices=24)
    T_ = []
    for i, (X, Y_, Z_, s, r) in enumerate(((.42, 1.385, .95, .30, .15), (-.75, 3.2, 1.9, .55, -.2), (.05, 3.2, 2.15, .45, .2), (1.25, 3.2, 1.85, .60, -.1))):
        o = K.empty("nam", (X, Y_, Z_))                                  # the letter ب, painted
        o.rotation_euler = (0, r, 0)
        K.tube("nam", [(s * .30, 0, s * .16), (s * .29, 0, 0), (s * .16, 0, -s * .10), (0, 0, -s * .12), (-s * .16, 0, -s * .10), (-s * .29, 0, 0), (-s * .30, 0, s * .12)], s * .045, Z.TERRA(), o)
        K.prim("uv_sphere", "nam", Z.TERRA(), o, loc=(0, 0, -s * .27), radius=s * .055, segments=20, ring_count=14)
        T_.append(o)

    def anim(t, lt, u):
        x.set(.3, 2 + t, t)
        for i, o in enumerate(T_):
            o.scale = (max(.001, ease(seg(u, .38 + .12 * i, .46 + .12 * i))),) * 3
        s = math.sin(16 * lt)
        br.location = (.28 + .03 * s, 1.28, 1.02 + .03 * math.cos(16 * lt))
        bu(T, t, lt, b, -.22, 1.55, .35, look=(.7, .0), wide=.8, brow=-.8 + 1.5 * seg(u, .4, .5), tilt=.06 * s, arms=(1.5, 1.85 + .1 * s), blink=lt - .9)
        cam((lerp(-.50, .25, ease(u)), lerp(-.75, -.95, u), lerp(1.20, 1.35, u)), (.10, 1.9, lerp(1.10, 1.32, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_lid(S, T):
    """But he wrote on the lid: how the box works! The door of the box swings towards us; its inner side is full of tiny letters in rows; gold light runs over them."""
    Z.air("nav30", .8)
    Z.lamps(1., (0, 2.2, 1.3))
    P.table(0, 2.4, .55, .9)
    x = Z.Box(1.3, doors=False)
    x.E.location = (.30, 2.4, .55)
    d = K.empty("lid", (-.18, 2.10, 1.18))
    K.prim("cube", "lid", Z.PAT(1), d, loc=(-.42, 0, 0), scale=(.42, .016, .60), size=2, bevel=.008)
    e_ = K.empty("lid", (-.42, -.020, 0), d)
    ms = [K.pbr("z_lt%d" % j, (.95, .66, .24), .3, coat=.6, emit=(1, .64, .20), es=0) for j in range(12)]
    for o, i, j in letters(12, 11, .70, 1.02, ms[0], e_, .072):
        o.data.materials[0] = ms[j]

    def anim(t, lt, u):
        x.set(.4 + .2 * t, 2 + t, t)
        d.rotation_euler.z = lerp(PI * .98, .28, ease(seg(u, .0, .42)))
        for j, m in enumerate(ms):
            OK.ES(m, .15 + 1.7 * math.exp(-((u - .42 - .045 * j) / .05) ** 2))
        k = ease(u)
        cam((lerp(.35, -.35, k), lerp(-.35, .75, k), lerp(1.55, 1.25, u)), (lerp(.0, -.48, k), 2.15, lerp(1.15, 1.17, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_guide(S, T):
    """A user's guide! And nobody has read it! Burghi pulls a folded paper strip out of a drawer, longer and longer, throws it over his shoulder like always."""
    Z.gallery(1.)
    b = Z.burghi()
    n = 90
    a = np.linspace(0, 1, n)
    pp = K.mesh("pap", np.zeros((n * 2, 3)), OK.grid(n, 2), Z.CREAM(), None, smooth=False)
    pp.modifiers.new("t", "SOLIDIFY").thickness = .003
    ln = K.mesh("pal", np.zeros((n * 2, 3)), [f for i, f in enumerate(OK.grid(n, 2)) if i % 3 == 0], G.INK(), None, smooth=False)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .62))
        L_ = lerp(.35, 2.2, k)
        s = a * L_
        x = .42 + .16 * np.sin(5.5 * s) * np.minimum(1, s)
        z_ = np.maximum(.03 + .02 * np.sin(20 * s), 1.42 - s * .78)
        y = 1.18 + .10 * np.cos(5.5 * s) - .10 * s
        fl = seg(u, .68, .95)
        z_ = z_ + 1.6 * fl * (1 - fl) * 1.5 + fl * .2
        x, y = x - 1.5 * fl, y + 1.5 * fl
        A.put(pp, np.concatenate([np.stack([x - .11, y, z_], -1), np.stack([x + .11, y, z_], -1)]))
        A.put(ln, np.concatenate([np.stack([x - .08, y - .004, z_ + .001], -1), np.stack([x + .08, y - .004, z_ + .001], -1)]))
        bu(T, t, lt, b, -.05, 1.62, .1, look=(lerp(.8, .0, seg(u, .6, .7)), lerp(-.5, .2, seg(u, .6, .7))), wide=.7 * (1 - seg(u, .6, .7)), brow=.6, tilt=-.10 * math.sin(3 * lt), arms=(1.3, 2.3 if u < .68 else lerp(2.3, 1.2, seg(u, .68, .8))), blink=lt - .7)
        cam((lerp(.45, -.15, ease(u)), lerp(-.95, -.75, u), lerp(1.00, 1.22, u)), (.08, 1.6, .98), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_rust(S, T):
    """His words stayed under the rust until the rays read them. Close: a green crusted plate; a bar of light travels over it; under it letters light up in blue-gold, one row after the other."""
    Z.air("nav30", .55)
    Z.lamps(.6, (0, 2.2, 1.3))
    n, m = 150, 90
    a, b = np.meshgrid(np.linspace(-1.05, 1.05, n), np.linspace(-.62, .62, m))
    y = -.05 * CO.noise(5 * a, 5 * b, 7) - .02 * CO.noise(16 * a, 16 * b, 8)
    o = K.mesh("cru", np.stack([a, 2.3 + y, 1.3 + b], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("z_crx", (.10, .26, .20), .85, bump=.8, bscale=16, col2=(.30, .20, .08), cscale=3), None)
    e_ = K.empty("ltr", (0, 2.17, 1.3))
    ms = [K.pbr("z_xr%d" % j, (.7, .9, .9), .4, emit=(1, .82, .46), es=0) for j in range(16)]
    L_ = letters(8, 16, 1.85, 1.0, ms[0], e_, .105, 7)
    for q, i, j in L_:
        q.data.materials[0] = ms[i]
    bar = K.prim("cube", "bar", K.pbr("z_bar", (.6, .9, 1), .4, emit=(.55, .85, 1), es=2.4), None, scale=(.008, .008, .70), size=2)
    l = K.light("AREA", (0, 1.7, 1.3), 26, (.7, .90, 1), .5, (0, 2.3, 1.3))
    l.visible_glossy = False

    def anim(t, lt, u):
        x = lerp(-1.05, 1.05, seg(u, .08, .92))
        bar.location = (x, 2.08, 1.3)
        l.location.x = x
        for q, i, j in L_:
            q.hide_render = q.location.x > x
        for i, m_ in enumerate(ms):
            X = -.925 + 1.85 * i / 15
            OK.ES(m_, .55 + 2.2 * math.exp(-4 * max(0, x - X) * 3) if x > X else 0)
        cam((lerp(-.75, .55, ease(u)), lerp(.95, .55, u), lerp(1.55, 1.30, u)), (lerp(-.35, .20, u), 2.3, 1.3), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_post(S, T):
    """The slowest post in history! A bronze letter box; Burghi as postman, cobwebs on his arm, delivers an envelope of green metal; on it a snail as a stamp, and it is alive."""
    Z.street(1.)
    b = Z.burghi()
    en = K.empty("env", (0, 0, 0))
    K.prim("cube", "env", Z.PAT(0), en, scale=(.22, .012, .15), size=2, bevel=.006)
    K.tube("env", [(-.21, -.016, .14), (0, -.016, .0), (.21, -.016, .14)], .006, O.GOLD(), en)
    sn = K.empty("snl", (0, 0, 0))
    K.tube("snl", [((.045 - .0035 * a) * math.cos(a), 0, .055 + (.045 - .0035 * a) * math.sin(a)) for a in np.linspace(0, 11, 90)], .013, Z.TERRA(), sn)
    K.tube("snl", [(-.07, 0, .0), (0, 0, .004), (.06, 0, .004), (.085, 0, .03)], .014, Z.CREAM(), sn)
    for s in (-1, 1):
        K.tube("snl", [(.085, s * .006, .035), (.10, s * .012, .07)], .003, Z.CREAM(), sn)
        K.prim("uv_sphere", "snl", G.INK(), sn, loc=(.101, s * .012, .073), radius=.006, segments=14, ring_count=10)
    cp = K.empty("cap", (0, 0, 0))
    V.lathe("cap", [(.20, 0), (.205, .03), (.215, .09), (.17, .12), (0, .13)], Z.NAVY(), cp, n=60)
    K.prim("cylinder", "cap", G.INK(), cp, loc=(0, -.15, .008), radius=.13, depth=.012, vertices=50)
    K.prim("cylinder", "cap", O.GOLD(), cp, loc=(0, -.212, .055), rot=(PI / 2, 0, 0), radius=.03, depth=.01, vertices=40)

    def anim(t, lt, u):
        en.location, en.rotation_euler = (.30, 1.14, 1.05 + .015 * math.sin(3 * t)), (0, -.08, -.1)
        sn.location, sn.rotation_euler = (lerp(.16, .32, u), 1.10, 1.19 + .013 * math.sin(3 * t)), (0, .08, -.1)
        cp.location, cp.rotation_euler = (-.10, 1.53, 1.475), (.10, .06, 0)
        bu(T, t, lt, b, -.10, 1.55, .12, look=(lerp(.0, .7, seg(u, .45, .6)), lerp(.1, -.2, seg(u, .45, .6))), wide=.4, brow=.8, tilt=.05, arms=(2.25 - .9 * seg(u, .3, .5), 1.85), blink=lt - .6)
        cam((lerp(-.40, .20, ease(u)), lerp(-.80, -.45, ease(u)), lerp(1.18, 1.26, u)), (.08, 1.5, lerp(1.06, 1.14, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim
