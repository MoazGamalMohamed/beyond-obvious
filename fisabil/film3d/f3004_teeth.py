"""FILM 30, scene 4: the museum, 1902: the stone breaks, and it has teeth.

Lines: 0 Z months went by, and the stone dried in the museum... and broke! | 1 B I did not touch it! | 2 Z and inside appeared... teeth! | 3 B a stone that bites?! | 4 Z the teeth of a gear, Burghi! like the gears of a clock | 5 B I have seven of those in my belly! | 6 Z they said: impossible! no gears like this in that time | 7 B and the tiny scholar inside? who feeds them? | 8 Z nobody; they left it for long years"""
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
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Linda Hall Library"), (4, 4, "Linda Hall Library"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_hush)), dict(t0=w(0) - .3, f=live(s_dry)), dict(t0=g(0, .66), f=live(s_crack)), dict(t0=w(1) - .3, f=live(s_touch)), dict(t0=w(2) - .3, f=live(s_teeth)), dict(t0=w(3) - .3, f=live(s_bite)),
            dict(t0=w(4) - .3, f=live(s_clock)), dict(t0=w(5) - .3, f=live(s_belly)), dict(t0=w(6) - .3, f=live(s_never)), dict(t0=w(7) - .3, f=live(s_feed)), dict(t0=w(8) - .3, f=live(s_years))]


def s_hush(S, T):
    """The quiet museum. The camera glides over the checked floor between marble legs towards a small box in the corner; honey light in stripes."""
    Z.gallery(.95)
    for x, y, k, r in ((-1.5, 2.9, "mason", .3), (1.55, 3.1, "lady", -.3)):
        Z.plinth((x, y, 0), .22, .36)
        f = Z.statue(k, (x, y, .22), r, 1.05)
        f.pose(0, a=(.45, -.35, 1.35), b=(-.5, -.2, .8))
    Z.horse((-.2, 3.7, 0), .3, 1.05)
    Z.plinth((.25, 2.3, 0), .50, .22, Z.WD(1))
    l = Z.Lump(.9)
    l.E.location = (.25, 2.28, .51)

    def anim(t, lt, u):
        l.set(0)
        k = ease(u)
        cam((lerp(-1.7, .05, k), lerp(-1.5, .35, k), lerp(.35, .95, k)), (lerp(-.1, .25, k), 2.4, lerp(1.0, .72, k)), lerp(19, 24, u), roll=lerp(-.08, .02, k))
        return {}
    return anim


def s_dry(S, T):
    """Months went by. The stone alone; leaves of a calendar whirl past, the sun stripes turn round it; the green gets pale, small cracks run."""
    Z.gallery(.75)
    Z.plinth((0, 1.8, 0), .70, .26, Z.WD(1))
    l = Z.Lump(1.25)
    l.E.location = (0, 1.8, .71)
    q = np.random.default_rng(2).random((26, 6))
    L_ = [K.prim("cube", "clp", (Z.CREAM(), O.IVOR())[i % 2], None, scale=(.07, .003, .085), size=2) for i in range(26)]
    B_ = [K.prim("cube", "clp", Z.TERRA(), o, loc=(0, 0, .75), scale=(1., 1.3, .22), size=2) for o in L_]
    k_ = K.light("AREA", (2, 0, 2.4), 100, (1, .76, .42), .5, (0, 1.8, .9))
    k_.visible_glossy = False
    D = W.Dots(60, (.62, .54, .36), 0, "cru")
    r = np.random.default_rng(5).random((60, 4))

    def anim(t, lt, u):
        l.set(.012 * (1 + math.sin(40 * t)) * (u > .75))
        a = 2 * PI * 2.2 * u
        k_.location = (2.2 * math.cos(a), 1.8 - 1.6 - 1.0 * abs(math.sin(a)), 2.0 + .5 * math.sin(a))
        k_.rotation_euler = (Vector((0, 1.8, .9)) - k_.location).to_track_quat("-Z", "Y").to_euler()
        for i, o in enumerate(L_):
            p = (q[i, 0] + .42 * lt) % 1
            o.location = (lerp(-2.6, 2.6, p), .8 + 2.6 * q[i, 1], .6 + 1.5 * q[i, 2] + .25 * math.sin(7 * p + 6 * q[i, 3]))
            o.rotation_euler = (3 * t * q[i, 4] + 6 * q[i, 3], 5 * t * q[i, 5], 2 * t)
        b = (r[:, 0] + .8 * t) % 1
        D.set(np.column_stack([.34 * (2 * r[:, 1] - 1), 1.62 + .1 * r[:, 2], .95 * (1 - b ** 2) + .02]), .007 * (.4 + r[:, 3]) * seg(u, .2, .6))
        cam((lerp(.55, -.45, ease(u)), lerp(-.55, .15, u), lerp(1.45, 1.20, u)), (0, 1.8, .92), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_crack(S, T):
    """...and it broke! A jump of the whole picture; the stone falls into two halves; dust; everything stands still, one splinter rolls off."""
    Z.gallery(.95)
    Z.plinth((0, 1.8, 0), .70, .34, Z.WD(1))
    l = Z.Lump(1.25)
    l.E.location = (0, 1.8, .71)
    D = W.Dots(260, (.62, .54, .36), 0, "dus")
    q = np.random.default_rng(6).random((260, 5))
    s_ = K.prim("ico_sphere", "spl", Z.PAT(0), None, radius=.035, subdivisions=2)

    def anim(t, lt, u):
        b = max(0, lt - .32)
        l.set(1 - math.exp(-7 * b) if b > 0 else .02 * math.sin(60 * t))
        k = 1 - math.exp(-3.2 * b)
        c = 2 * PI * q[:, 0]
        R = (.10 + .75 * q[:, 1]) * k
        D.set(np.column_stack([R * np.cos(c), 1.75 + .6 * R * np.sin(c), .92 + .55 * q[:, 2] * k - .5 * b * b * q[:, 3]]), .020 * (.2 + q[:, 4]) * (b > 0) * math.exp(-1.1 * b))
        x = min(.46, .10 + .30 * b)
        s_.location = (x, 1.42, .74 if x < .38 else max(.03, .74 - 4 * (b - .95) ** 2))
        s_.rotation_euler.y = 9 * b
        sh = .05 * math.exp(-6 * b) * math.sin(55 * b) if b > 0 else 0
        cam((lerp(-.35, .15, u) + sh, lerp(.15, -.10, u), 1.18 + sh), (0, 1.8, .90 + .5 * sh), 24, roll=sh)
        return {}
    return anim


def s_touch(S, T):
    """I did not touch it! Burghi with both claws up; in one of them... a hammer; it quickly disappears behind his back; a cough."""
    Z.gallery(.95)
    Z.plinth((.62, 1.75, 0), .70, .30, Z.WD(1))
    l = Z.Lump(1.0)
    l.E.location = (.62, 1.75, .71)
    b = Z.burghi()
    h = K.empty("ham", (0, 0, 0))
    K.prim("cylinder", "ham", O.WOOD(0), h, loc=(0, 0, .10), radius=.016, depth=.30, vertices=30)
    K.prim("cylinder", "ham", O.BRASS(), h, loc=(0, 0, .26), rot=(0, PI / 2, 0), radius=.040, depth=.15, vertices=40, bevel=.008)

    def anim(t, lt, u):
        l.set(1)
        k = ease(seg(u, .45, .66))
        h.location = (lerp(-.70, -.42, k), lerp(1.36, 1.92, k), lerp(1.18, .62, k))
        h.rotation_euler = (.2, lerp(-.25, 1.2, k), 0)
        bu(T, t, lt, b, -.30, 1.55, .12, look=(lerp(0, -.8, seg(u, .35, .42)) + 1.5 * seg(u, .68, .76), lerp(0, .1, k)), wide=.9, brow=lerp(-.9, .7, k), tilt=.04 * math.sin(20 * lt) * (1 - k), arms=(lerp(2.3, .7, k), 2.3 - .5 * k), blink=lt - 1.)
        cam((lerp(.40, -.20, ease(u)), lerp(-.85, -.65, u), lerp(1.30, 1.18, u)), (.02, 1.6, 1.0), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_teeth(S, T):
    """And inside appeared... teeth! Very close: the brown inside of the stone; a light goes over it and out of the crust grows a wheel with pointed teeth; gold flashes from tip to tip."""
    Z.air("nav30", .7)
    n, k = 160, 110
    a, b = np.meshgrid(np.linspace(-1.5, 1.5, n), np.linspace(-1., 1., k))
    r = np.hypot(a, b)
    K.mesh("crs", np.stack([a, 2.1 + .10 * CO.noise(5 * a, 5 * b, 3) + .05 * CO.noise(14 * a, 14 * b, 5) + .20 * np.exp(-(r / .55) ** 6) - .10 * np.exp(-((r - .74) / .12) ** 2), 1.2 + b], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("z_crs", (.36, .30, .19), .95, bump=1.4, bscale=17, col2=(.07, .22, .19), cscale=4), None)
    g_ = Z.gear(.52, 34, None, (0, 2.12, 1.2), Z.PAT(0), .09, 4)
    m = K.pbr("z_tip", (1, .62, .16), .2, coat=1., emit=(1, .55, .12), es=0)
    tp = [K.prim("uv_sphere", "tip", K.pbr("z_tp%d" % i, (1, .62, .16), .2, coat=1., emit=(1, .60, .16), es=0), g_, loc=(.555 * math.sin(2 * PI * i / 34), -.04, .555 * math.cos(2 * PI * i / 34)), radius=.016, segments=20, ring_count=14) for i in range(34)]
    l = K.light("AREA", (0, .6, 1.4), 26, (1, .80, .50), .3, (0, 2.1, 1.2))

    def anim(t, lt, u):
        g_.location.y = lerp(2.16, 1.93, ease(seg(u, .15, .55)))
        a_ = lerp(-1.2, 1.1, ease(u))
        l.location = (a_, .75, 1.7)
        l.rotation_euler = (Vector((.4 * a_, 2.1, 1.2)) - l.location).to_track_quat("-Z", "Y").to_euler()
        q = seg(u, .50, .95) * 40
        for i, o in enumerate(tp):
            OK.ES(o.data.materials[0], 2.2 * math.exp(-.5 * ((i - q) / 1.6) ** 2))
        cam((lerp(-.60, .35, ease(u)), lerp(.55, .15, u), lerp(1.45, 1.22, u)), (lerp(-.10, .05, u), 2.0, 1.2), 24, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_bite(S, T):
    """A stone that bites?! The halves clap at Burghi's claw like a jaw with bronze teeth; he pulls, the stone holds on, he waves it about."""
    Z.gallery(.95)
    b = Z.burghi()
    m = [Z.PAT(1), K.pbr("z_crs", (.36, .30, .19), .95, bump=1.4, bscale=17, col2=(.07, .22, .19), cscale=4)]
    E = K.empty("jaw", (0, 0, 0))
    J_ = []
    for s in (1, -1):
        h = K.empty("jwh", (0, 0, 0), E)
        n, k = 60, 24
        a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, PI / 2, k))
        r = 1 + .14 * CO.noise(2.4 * np.cos(a) * np.cos(q), 2 * np.sin(a) * np.cos(q) + s, 4)
        K.mesh("jaw", np.stack([.25 * r * np.cos(q) * np.cos(a), .17 * r * np.cos(q) * np.sin(a), s * .16 * r * np.sin(q)], -1).reshape(-1, 3), OK.grid(n, k), m[0], h)
        K.prim("cylinder", "jaw", m[1], h, scale=(.245, .165, 1), radius=1, depth=.012, vertices=60)
        for i in range(9):
            x = -.19 + .0475 * i
            K.prim("cone", "jaw", Z.BRZ(), h, loc=(x, -.165 * math.sqrt(max(0, 1 - (x / .25) ** 2)) + .02, -s * .026), rot=(0 if s < 0 else PI, 0, 0), radius1=.020, radius2=.002, depth=.05, vertices=20)
        J_.append(h)

    def anim(t, lt, u):
        c = seg(u, .22, .30)
        q = abs(math.sin(11 * lt)) * (1 - c) + .16 * c
        J_[0].rotation_euler.y, J_[1].rotation_euler.y = -.42 * q, .42 * q
        wv = c * math.sin(9 * lt)
        E.location = (lerp(.62, .47, c) + .06 * wv, 1.25, .92 + .22 * c * abs(math.sin(4.5 * lt)) + .03 * math.sin(3 * t))
        E.rotation_euler = (0, .35 * wv, .1)
        bu(T, t, lt, b, -.28 - .05 * wv, 1.5, .25, look=(.9, -.1), wide=lerp(.5, 1, c), brow=lerp(.2, -1, c), tilt=-.10 * wv, arms=(lerp(1.1, 2.1, c), 1.75 + .35 * c * abs(math.sin(4.5 * lt))), blink=lt - 1.2)
        cam((lerp(-.45, .30, ease(u)), lerp(-.85, -.65, u), lerp(1.35, 1.18, u)), (.10, 1.45, 1.0), 22, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_clock(S, T):
    """The teeth of a gear, like the gears of a clock! Ziad holds the half stone in one hand and an open pocket watch, large as a plate, in the other: the same teeth, tick, tick."""
    Z.gallery(.9)
    z = Z.ziad((.0, 1.95, 0), 0)
    l = Z.Lump(.85)
    for h, q in l.H[1:]:
        for c in h.children_recursive:
            c.hide_render = True
    E = K.empty("wat", (0, 0, 0))
    K.prim("cylinder", "wat", O.BRASS(), E, rot=(PI / 2, 0, 0), radius=.205, depth=.05, vertices=90, bevel=.012)
    K.prim("cylinder", "wat", Z.NAVY(), E, loc=(0, -.022, 0), rot=(PI / 2, 0, 0), radius=.185, depth=.012, vertices=90)
    K.prim("torus", "wat", O.BRASS(), E, loc=(0, 0, .245), rot=(PI / 2, 0, 0), major_radius=.035, minor_radius=.008, major_segments=40)
    tr = Z.Train([(-.065, .045, .085, 22), (.062, .015, .044, 11), (.045, -.095, .067, 17), (-.075, -.10, .052, 13, 2)], -.045, None, .014, E)

    def anim(t, lt, u):
        l.set(.75)
        q = math.floor(4 * t) + min(1, ((4 * t) % 1) * 5)
        tr.set(q * PI / 22 * 2)
        E.location, E.rotation_euler = (-.36, 1.30, 1.18 + .01 * math.sin(2 * t)), (-.1, 0, .18)
        l.E.location, l.E.rotation_euler = (.44, 1.32, lerp(.92, 1.04, ease(seg(u, .05, .3)))), (0, 0, -.55)
        zi(T, t, z, (.38, -.56, 1.05, -.3, .2), (-.36, -.56, 1.05, -.3, .2), 1, yaw=lerp(.35, -.35, ease(seg(u, .55, .7))), pitch=.12, brows=.6, blink=lt - 1.1)
        cam((lerp(.45, -.30, ease(u)), lerp(-.65, -.35, u), lerp(1.45, 1.35, u)), (.0, 1.6, 1.22), 23, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_belly(S, T):
    """I have seven of those in my belly! Burghi opens a round door in his belly: behind it wheels turn, a spring jumps out, a rubber duck sits inside."""
    Z.gallery(.95)
    b = Z.burghi()
    B = bpy.data.objects["b_body"]
    E = K.empty("bly", (0, -.02, .08), B)
    K.prim("cylinder", "bly", G.INK(), E, loc=(0, -.262, 0), rot=(PI / 2, 0, 0), radius=.165, depth=.02, vertices=70)
    K.prim("torus", "bly", O.BRASS(), E, loc=(0, -.270, 0), rot=(PI / 2, 0, 0), major_radius=.168, minor_radius=.014, major_segments=70)
    tr = Z.Train([(-.062, .055, .062, 14), (.040, .062, .040, 9), (.070, -.030, .058, 13), (-.040, -.072, .058, 13, 2)], -.285, None, .018, E)
    d = K.empty("bld", (-.170, -.285, 0), E)
    K.prim("cylinder", "bly", mat("o_teal", (.012, .30, .30), .25, coat=1.), d, loc=(.170, 0, 0), rot=(PI / 2, 0, 0), radius=.170, depth=.016, vertices=70, bevel=.005)
    K.prim("uv_sphere", "bly", O.BRASS(), d, loc=(.295, -.018, 0), radius=.018, segments=20, ring_count=14)
    sp = K.tube("bly", [(.030 * math.cos(1.1 * i), -.003 * i, .030 * math.sin(1.1 * i)) for i in range(60)], .006, O.BRASS(), E)
    sp.location = (.01, -.29, .0)

    def anim(t, lt, u):
        k = ease(seg(u, .12, .30))
        d.rotation_euler.z = -2.2 * k
        tr.set(2.4 * t)
        j = seg(u, .42, .47)
        sp.hide_render = j <= 0
        sp.scale = (1, max(.05, j * (1.6 + .35 * math.sin(26 * t) * math.exp(-3 * (lt - .42 * 3)))), 1)
        sp.rotation_euler = (.25 * math.sin(7 * t), 0, .15 * math.sin(9 * t))
        bu(T, t, lt, b, .0, 1.5, .06, look=(.0, lerp(-.6, .3, seg(u, .3, .5))), wide=.3 + .5 * j, brow=.95, tilt=.05 * math.sin(6 * lt), arms=(1.5, 1.5), blink=lt - .9)
        cam((lerp(-.40, .28, ease(u)), lerp(-.60, -.30, u), lerp(1.15, .95, u)), (.0, 1.4, lerp(1.02, .88, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_never(S, T):
    """They said: impossible! no gears like this in that time. Three gentlemen behind a long table, exactly alike, wag a finger in time; the half stone in front of them sticks out its gear."""
    Z.gallery(.95)
    K.prim("cube", "tbl", Z.WD(1), None, loc=(0, 2.05, .66), scale=(1.45, .34, .035), size=2, bevel=.01)
    K.prim("cube", "tbl", Z.NAVY(), None, loc=(0, 1.75, .36), scale=(1.42, .03, .33), size=2, bevel=.01)
    F_ = [Z.folk(k, (x, 2.62, .28), 0, 1.) for x, k in ((-.92, "curator"), (0, "expert1"), (.92, "mason"))]
    l = Z.Lump(.72)
    l.E.location, l.E.rotation_euler = (.0, 1.98, .69), (0, 0, -.9)

    def anim(t, lt, u):
        l.set(.9)
        l.G.rotation_euler.y = .6 * math.sin(4 * t)
        w_ = math.sin(2 * PI * 1.5 * lt)
        for i, f in enumerate(F_):
            f.pose(t, look=(-.3 * (i - 1), -.4), yaw=.18 * w_, brow=-.8, talk=.5 + .5 * math.sin(13 * t + i), a=(.40 + .10 * w_, -.42, 1.28), b=(-.42, -.34, .72), blink=lt - .9 - .35 * i)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.05, -.65, u), lerp(1.55, 1.35, u)), (.0, 2.3, 1.02), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_feed(S, T):
    """And the tiny scholar inside? Who feeds them? Burghi pushes a tiny tray with a bowl of soup and a spoon to the crack, whispers into it."""
    Z.gallery(.85)
    Z.plinth((.25, 1.55, 0), .66, .44, Z.WD(1))
    l = Z.Lump(1.15)
    l.E.location = (.36, 1.62, .67)
    b = Z.burghi()
    tr = K.empty("try", (0, 0, 0))
    K.prim("cylinder", "try", O.BRASS(), tr, radius=.095, depth=.010, vertices=60, bevel=.004)
    p = OK.Pot((0, 0, .006), .15, lid=False, soup=(.80, .20, .025), seed=30)
    p.E.parent = tr
    lm = K.light("POINT", (.36, 1.62, .86), 0, Z.AMB, .03)

    def anim(t, lt, u):
        l.set(.45)
        k = ease(seg(u, .10, .55))
        tr.location = (lerp(-.10, .30, k), 1.30, .672)
        p.set(t, .15, .4)
        lm.data.energy = 1.6 * seg(u, .70, .74) * (.8 + .2 * math.sin(31 * t))
        bu(T, t, lt, b, -.36, 1.50, .45, look=(.8, lerp(-.7, -.4, u)), wide=.4, brow=.4, tilt=.20, z=-.06, arms=(1.2, 1.35), blink=lt - .9)
        cam((lerp(.55, .0, ease(u)), lerp(-.55, -.30, u), lerp(1.30, 1.12, u)), (.05, 1.5, .90), 23, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_years(S, T):
    """Nobody. They left it for long years. A glass dome comes down over the stone; behind the windows day and night flicker; dust falls thicker and thicker; one last lamp goes out."""
    Z.gallery(.75)
    Z.plinth((.0, 1.8, 0), .70, .34, Z.WD(1))
    l = Z.Lump(1.05)
    l.E.location = (.0, 1.8, .72)
    d = V.lathe("dom", [(.34, 0), (.34, .28), (.30, .42), (.18, .52), (0, .55)], K.pbr("z_dom", (.60, .80, .86), .04, coat=1., alpha=.16), None, n=90)
    D = W.Dots(500, (.66, .58, .42), 0, "dst")
    q = np.random.default_rng(9).random((500, 5))
    wn = bpy.data.materials.get("z_wn") or [m for m in bpy.data.materials if m.name.startswith("z_wn")][0]
    LL = [o for o in bpy.data.objects if o.type == "LIGHT"]
    e0 = [o.data.energy for o in LL]

    def anim(t, lt, u):
        l.set(.35)
        d.location = (0, 1.8, lerp(2.2, .71, ease(seg(u, .0, .28))))
        c = .5 + .5 * math.cos(2 * PI * 1.6 * max(0, lt - .8))
        f = c * (1 - .85 * seg(u, .78, .98)) + .08
        OK.ES(wn, .9 * f)
        for o, e_ in zip(LL, e0):
            o.data.energy = e_ * (.25 + .85 * f)
        a = np.clip((u - .22 - .65 * q[:, 0]) / .12, 0, 1)
        r, h = .36 * np.sqrt(q[:, 1]), 2 * PI * q[:, 2]
        top = .71 + .55 * np.sqrt(np.maximum(0, 1 - (r / .37) ** 2))
        D.set(np.column_stack([r * np.cos(h), 1.8 + r * np.sin(h), top + .8 * (1 - a)]), .011 * (a > 0) * (.35 + q[:, 3]))
        cam((lerp(.40, -.50, ease(u)), lerp(.10, -1.15, ease(u)), lerp(1.15, 1.45, u)), (0, 1.9, lerp(.95, 1.10, u)), lerp(24, 21, u), roll=lerp(-.04, .04, u))
        return {}
    return anim
