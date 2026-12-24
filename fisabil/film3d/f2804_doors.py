"""FILM 28, scene 4: three doors, three times no.

Lines: 0 Z the head of the museum said: an ordinary fish, and went on holiday | 1 B ordinary?! has an ordinary fish legs? | 2 Z we need a cold place, quickly | 3 B I know a cold and quiet place: the fridge of the dead! | 4 Z they asked there, and were told no | 5 B refused? but she is officially dead! | 6 Z and they asked the cold food store | 7 B and what did they say? | 8 Z they said no, then no, then no | 9 B no place for her with the living, nor with the dead"""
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
SOURCES = [(0, 0, "Smithsonian"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_knock)), dict(t0=w(0) - .3, f=live(s_boss)), dict(t0=g(0, .62), f=live(s_leave)), dict(t0=w(1) - .3, f=live(s_plain)), dict(t0=w(2) - .3, f=live(s_hot)), dict(t0=w(3) - .3, f=live(s_quiet)),
            dict(t0=w(4) - .3, f=live(s_drawer)), dict(t0=w(5) - .3, f=live(s_paper)), dict(t0=w(6) - .3, f=live(s_store)), dict(t0=w(7) - .3, f=live(s_ear)), dict(t0=w(8) - .3, f=live(s_slam)), dict(t0=w(9) - .3, f=live(s_bench))]


CL = [(.62, .27, .08), (.030, .17, .125), (.55, .36, .12)]


def door(x=0., y=2.6, i=0, w=.95, h=2.05):
    """A door in its frame, hinged on the left: returns the hinge (rotation z > 0 opens it towards us)."""
    m = mat("c_dr%d" % i, CL[i % 3], .35, coat=.6, bump=.25, bscale=14)
    for s in (-1, 1):
        K.prim("cube", "dfr", O.WOOD(1), None, loc=(x + s * (w / 2 + .06), y - .03, h / 2 + .03), scale=(.06, .10, h / 2 + .06), size=2, bevel=.015)
    K.prim("cube", "dfr", O.WOOD(1), None, loc=(x, y - .03, h + .07), scale=(w / 2 + .12, .11, .07), size=2, bevel=.015)
    K.prim("cube", "dfr", K.pbr("c_dk", (.012, .020, .016), .9), None, loc=(x, y + .02, h / 2), scale=(w / 2, .02, h / 2), size=2)
    H = K.empty("hng", (x - w / 2, y - .06, 0))
    K.prim("cube", "dor", m, H, loc=(w / 2, 0, h / 2), scale=(w / 2 - .01, .03, h / 2 - .01), size=2, bevel=.01)
    for z0, hh in ((1.42, .42), (.62, .32)):
        for s in (-1, 1):
            K.prim("cube", "dor", m, H, loc=(w / 2 + s * w * .22, -.035, z0), scale=(w * .16, .014, hh), size=2, bevel=.012)
    K.prim("uv_sphere", "dor", O.BRASS(), H, loc=(w - .10, -.085, 1.02), radius=.040, segments=30, ring_count=20)
    K.prim("torus", "dor", O.BRASS(), H, loc=(w / 2, -.075, 1.48), rot=(PI / 2 - .2, 0, 0), major_radius=.060, minor_radius=.012, major_segments=40)
    return H


def wall(col=(.50, .37, .17), y=2.7, k=1., look="mud27", tile=False, tgt=(0, 1.6, 1.)):
    P.air(look, .5 * k, tgt)
    O.parquet(-4, y + .2, 9)
    K.prim("cube", "wal", mat("c_wl%.2f" % col[0], col, .85, bump=.3, bscale=12), None, loc=(0, y + .12, 2.4), scale=(9, .05, 2.4), size=2)
    K.prim("cube", "wal", mat("g_dgr", (.030, .20, .13), .4, coat=.7), None, loc=(0, y + .03, .45), scale=(9, .04, .45), size=2)
    K.prim("cube", "wal", O.WOOD(1), None, loc=(0, y + .0, .93), scale=(9, .06, .035), size=2, bevel=.01)
    K.light("AREA", (-2.0, -1.8, 3.4), 110 * k, (1, .80, .50), 1.4, tgt).visible_glossy = False
    K.light("AREA", (2.4, -1.2, 2.2), 40 * k, (.62, 1, .78), 1.4, tgt).visible_glossy = False


def tray(s=1.7):
    """The fish on a stretcher; put(t, x, y, z, a)."""
    E = K.empty("try", (0, 0, 0))
    K.prim("cube", "ty", K.pbr("c_lin", (.74, .64, .42), .9, bump=.5, bscale=60), E, loc=(0, 0, 0), scale=(.95, .24, .015), size=2, bevel=.01)
    for y in (-.25, .25):
        K.tube("ty", [(-1.35, y, 0), (1.35, y, 0)], .026, O.WOOD(1), E)
    F, act = CO.cola(E, s)
    F.location, F.rotation_euler = (0, .02, .17), (-.35, 0, 0)

    def put(t, x, y, z, a=0., **k):
        E.location, E.rotation_euler = (x, y, z), (.03 * math.sin(5 * t), 0, a)
        act(.7 + .1 * t, .05, .15, k.get("mouth", 0), k.get("look", (.2, .5)), brow=k.get("brow", 0))
    return put


def s_knock(S, T):
    """A long corridor with three coloured doors; Burghi in front and Ziad behind run with the stretcher from door to door: a knock; a door; a knock; a door."""
    wall()
    H = [door(-2.1 + 2.1 * i, 2.6, i) for i in range(3)]
    put = tray()
    z, b = P.ziad((0, 0, 0), -PI / 2 + .3), CO.burghi()

    def anim(t, lt, u):
        x = lerp(-3.4, 1.9, u)
        put(t, x, 1.3, .78 + .03 * abs(math.sin(9 * t)))
        z.location = (x - 1.30, 1.40, .03 * abs(math.sin(9 * t)))
        z.rotation_euler.z = .95
        zi(T, t, z, (.22, -.42, .86, -.4, .5), (-.22, -.42, .86, -.4, .5), 1, yaw=.1, brows=.6, blink=lt - .9)
        bu(T, t, lt, b, x + 1.45, 1.15, .55, look=(.6, .1), brow=-.3, arms=(1.0, 1.0), blink=lt - 1.3)
        for i, h in enumerate(H):
            k = seg(u, .12 + .28 * i, .20 + .28 * i) - seg(u, .30 + .28 * i, .34 + .28 * i)
            h.rotation_euler.z = -.55 * k
        cam((lerp(-3.0, 1.1, u), lerp(-2.0, -1.7, u), lerp(1.55, 1.2, u)), (lerp(-2.3, 1.7, u), 1.8, 1.0), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def office(k=1.):
    wall((.42, .26, .09), k=k)
    H = door(1.75, 2.6, 1)
    K.prim("cube", "dsk", O.WOOD(1), None, loc=(-.55, 1.75, .68), scale=(.85, .36, .04), size=2, bevel=.012)
    for x in (-1.25, .15):
        K.prim("cube", "dsk", O.WOOD(1), None, loc=(x, 1.75, .33), scale=(.14, .32, .33), size=2, bevel=.012)
    for i, c in enumerate(((.42, .09, .03), (.03, .20, .13), (.62, .42, .10))):
        K.prim("cube", "bk", mat("c_bk%d" % i, c, .6), None, loc=(-1.10, 1.78, .745 + .05 * i), rot=(0, 0, .2 * i - .2), scale=(.15, .11, .023), size=2, bevel=.005)
    for i, x in enumerate((-2.0, -.55)):
        K.prim("cube", "pic", O.GOLD(), None, loc=(x, 2.74, 1.75), scale=(.33, .02, .27), size=2, bevel=.01)
        K.prim("cube", "pic", K.pbr("c_pc%d" % i, ((.05, .22, .16), (.45, .25, .07))[i], .5), None, loc=(x, 2.725, 1.75), scale=(.28, .02, .22), size=2)
    return H


def s_boss(S, T):
    """The head of the museum looks at her through his glass for exactly one second: an ordinary fish. He has a straw hat on already and a rubber ring round his belly."""
    office()
    M_ = CO.folk("mason", (-.55, 2.18, .12), 0)
    K.tube("rng", [(.36 * math.sin(a), -.31 * math.cos(a), .62) for a in np.linspace(0, 2 * PI, 25)], .085, G.SAFF(), M_.B)
    put = tray(1.5)
    L = N.magnifier(None, .8)
    P.key(.4, (-.4, 1.4, 1.1))

    def anim(t, lt, u):
        put(t, -.40, 1.36, .82, .06, look=(.1, 1))
        k = ease(seg(u, .10, .25)) - ease(seg(u, .55, .68))
        M_.pose(t, look=(.1, -.7 * k), wide=.5 * k, brow=lerp(-.2, .5, k), nod=.28 * k, talk=.8 * abs(math.sin(9 * lt)) * (u > .3), a=(.22, -.42, lerp(.70, 1.02, k)), b=(-.36, -.20, .72 + .16 * abs(math.sin(5 * lt)) * (u > .6)), blink=lt - 1.2)
        L.location = (-.33, 1.72, lerp(.98, 1.32, k))
        L.rotation_euler = (.35, .5, 0)
        cam((lerp(.75, -.35, u), lerp(-.75, -.55, u), lerp(1.65, 1.35, u)), (-.48, 1.8, lerp(1.08, 1.12, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_leave(S, T):
    """...and went on holiday! Through the door, a deck chair under one arm, a parasol under the other, a bucket on the head; the door falls shut; behind it the sound of a wave."""
    H = office()
    M_ = CO.folk("mason", (0, 0, 0), 0)
    pr = K.empty("prs", (.36, .05, .80), M_.B)
    pr.rotation_euler = (1.15, 0, .3)
    V.lathe("pr", [(0, .62), (.03, .58), (.07, .20), (.09, -.10), (.02, -.14)], P.RUST(), pr, n=30, wave=.1, k=8)
    K.tube("pr", [(0, 0, .60), (0, 0, -.55)], .014, O.WOOD(1), pr)
    d = K.empty("dck", (-.40, .0, .66), M_.B)
    d.rotation_euler = (.2, 0, .1)
    for x in (-.03, .03):
        K.prim("cube", "dk", O.WOOD(1), d, loc=(x, 0, 0), scale=(.012, .40, .22), size=2, bevel=.01)
    K.prim("cube", "dk", G.SAFF(), d, scale=(.018, .36, .18), size=2, bevel=.01)
    V.lathe("bkt", [(.21, -.02), (.24, .0), (.17, .30), (0, .30)], mat("g_dgr", (.030, .20, .13), .4, coat=.7), M_.H, n=50).location = (0, .02, .36)
    z, b = P.ziad((-1.0, 1.35, 0), .7), CO.burghi()
    P.key(.4, (.4, 1.4, 1.1))

    def anim(t, lt, u):
        k = seg(u, 0, .62)
        M_.R.location = (lerp(.15, 1.75, k), lerp(1.55, 2.85, k), .04 * abs(math.sin(8 * lt)))
        M_.R.rotation_euler.z = lerp(1.0, PI - .5, k)
        M_.pose(t, brow=.6, a=(.40, -.05, .80), b=(-.42, -.05, .76))
        H.rotation_euler.z = -1.35 * (ease(seg(u, 0, .22)) - ease(seg(u, .66, .74)))
        M_.R.scale = (1, 1, 1) if u < .72 else (.01, .01, .01)
        zi(T, t, z, (.42, -.38, 1.02, -.6, .5), (-.34, -.30, .98, -.4, .5), 1, yaw=.35, brows=-.5, blink=lt - .8)
        bu(T, t, lt, b, -.10, 1.05, .6, look=(.7, .1), wide=.6, brow=-.8, arms=(.6, .9), blink=lt - 1.1)
        cam((lerp(-1.0, .25, u), lerp(-1.4, -1.15, u), lerp(1.2, 1.4, u)), (lerp(.3, .75, u), 2.0, 1.02), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_plain(S, T):
    """Ordinary?! Has an ordinary fish legs? On the desk Burghi puts a small ordinary fish beside her: it stands up on its belly and falls over; she walks two steps on her fins, tock, tock."""
    office()
    import aqua as AQ
    f0, mv = AQ.fish(None, (.70, .42, .08), (.34, .13, .03), 1.6)
    F, act = CO.cola(None, 1.35)
    b = CO.burghi()
    P.key(.45, (-.4, 1.4, 1.1))

    def anim(t, lt, u):
        k = seg(u, .22, .34)
        f0.location, f0.rotation_euler = (-1.02, 1.55, lerp(.90, .83, k)), (1.45 * k * k, 0, .2)
        mv(t, .5 * (1 - k))
        F.location = (lerp(.15, -.28, ease(seg(u, .40, .85))), 1.62, .955 + .015 * abs(math.sin(9 * lt)))
        F.rotation_euler = (0, .02 * math.sin(9 * lt), .15)
        act(lt * 3 * (.4 < u < .85), .1, 1.2, 0, (.3, .1), brow=.3)
        bu(T, t, lt, b, .55, 1.12, -.45, look=(-.7, -.2), wide=.6 * (u > .4), brow=.8, tilt=-.1, arms=(1.1 + .3 * math.sin(5 * lt), .9), blink=lt - 1.2)
        cam((lerp(-1.15, .10, u), lerp(-.75, -.55, u), lerp(1.45, 1.20, u)), (lerp(-.42, -.15, u), 1.6, 1.0), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hot(S, T):
    """We need a cold place. Quickly! A brass thermometer as tall as a man: the red oil climbs and climbs, the glass top sings; beside it Ziad fans her with the certificate."""
    P.air("sout27", 1., (0, 2, 1))
    K.prim("plane", "std", mat("c_str", (.40, .285, .15), .85, bump=.6, bscale=26, col2=(.31, .21, .10), cscale=2), None, size=120)
    put = tray(1.6)
    z = P.ziad((-.45, 2.05, 0), 0)
    c = CO.cert(w=.30, h=.40)
    e = K.empty("thm", (1.0, 1.7, 0))
    K.prim("cube", "tm", O.WOOD(1), e, loc=(0, .06, 1.05), scale=(.20, .035, 1.02), size=2, bevel=.05)
    K.prim("uv_sphere", "tm", mat("c_red", (.55, .075, .015), .15, coat=1.), e, loc=(0, -.02, .26), radius=.125, segments=40, ring_count=26)
    K.tube("tm", [(0, -.02, .3), (0, -.02, 1.90)], .046, K.pbr("c_glt", (.85, .90, .72), .03, coat=1., alpha=.16), e)
    r = K.prim("cylinder", "tm", mat("c_red", (.55, .075, .015), .15, coat=1.), e, loc=(0, -.02, .8), radius=.030, depth=1., vertices=30)
    for i in range(16):
        K.prim("cube", "tm", G.INK(), e, loc=(.10 + .02 * (i % 5 == 0), .02, .45 + .09 * i), scale=(.030 + .02 * (i % 5 == 0), .004, .005), size=2)
    P.key(.3, (0, 1.6, 1.))

    def anim(t, lt, u):
        h = lerp(.35, 1.58, ease(u))
        r.scale.z, r.location.z = h, .28 + h / 2
        e.rotation_euler = (0, .02 * math.sin(45 * t) * seg(u, .6, 1), -.25)
        put(t, -.30, 1.35, .62, .05, mouth=.2)
        s = .5 * math.sin(12 * lt)
        c.location, c.rotation_euler = (-.80, 1.42, 1.02), (.5 + s, .4, .3)
        zi(T, t, z, (.40, -.40, 1.08, -.6, .5), (-.36, -.55, 1.02 - .06 * s, -.3, .5), 1, yaw=.12, pitch=.12, brows=.8, blink=lt - .7)
        cam((lerp(-1.1, .55, u), lerp(-1.6, -1.35, u), lerp(.95, 1.35, u)), (lerp(.0, .30, u), 1.7, lerp(.90, 1.05, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_quiet(S, T):
    """I know a place, cold and quiet... the fridge of the dead! Burghi whispers with a lantern under his chin; frost grows behind him over a grey green iron door."""
    P.air("nite27", .7, (0, 1.6, 1))
    O.parquet(-4, 3, 7)
    K.prim("cube", "wal", mat("c_irw", (.045, .075, .060), .5, bump=.4, bscale=7, coat=.3), None, loc=(0, 2.7, 2.), scale=(7, .05, 2.2), size=2)
    K.prim("cube", "ird", mat("c_ird", (.085, .13, .105), .35, bump=.2, bscale=9, coat=.5), None, loc=(.5, 2.6, 1.15), scale=(.75, .06, 1.12), size=2, bevel=.04)
    for z_ in (.4, 1.15, 1.9):
        K.prim("cube", "ird", O.BRASS(), None, loc=(.05, 2.52, z_), scale=(.34, .02, .035), size=2, bevel=.01)
    K.prim("torus", "ird", O.BRASS(), None, loc=(.98, 2.48, 1.15), rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.02, major_segments=50)
    fr = K.pbr("c_fro", (.70, .86, .76), .3, coat=.8, sss=.3)
    q = random.Random(2)
    FR = []
    for i in range(150):
        a, r = q.uniform(0, 2 * PI), .1 + 1.2 * q.random() ** .7
        p = K.empty("fr", (.5 + r * math.cos(a), 2.53, 1.15 + r * math.sin(a)))
        p.rotation_euler.y = q.uniform(0, 6)
        for j in range(3):
            K.tube("fr", [(-.05 * math.cos(j * PI / 3), 0, -.05 * math.sin(j * PI / 3)), (.05 * math.cos(j * PI / 3), 0, .05 * math.sin(j * PI / 3))], .005, fr, p)
        FR.append((p, r))
    b = CO.burghi()
    ln = K.empty("lan", (0, 0, 0))
    V.lathe("la", [(.05, 0), (.06, .02), (.05, .05), (.055, .14), (.02, .18), (0, .19)], K.pbr("c_lam", (1, .66, .2), .2, emit=(1, .56, .12), es=1.6), ln, n=40)
    K.tube("la", [(-.05, 0, .16), (0, 0, .26), (.05, 0, .16)], .008, O.BRASS(), ln)
    lm = K.light("POINT", (0, 0, 0), 9, (1, .60, .20), .05)
    K.light("AREA", (2.2, .4, 2.6), 26, (.55, 1, .78), .9, (.4, 2.4, 1.2))

    def anim(t, lt, u):
        for p, r in FR:
            k = ease(seg(u, .25 + .5 * r / 1.3, .35 + .5 * r / 1.3))
            p.scale = (max(k, .001),) * 3
        bu(T, t, lt, b, -.42, 1.25, .12, look=(.25 * math.sin(3 * lt), .1), wide=.8, brow=.7, tilt=.06 * math.sin(2 * lt), arms=(1.3, 1.2), blink=lt - 1.6)
        ln.location = (-.30, .72, .86 + .01 * math.sin(4 * t))
        lm.location = (-.30, .66, .98)
        lm.data.energy = 9 * (1 + .12 * math.sin(17 * t))
        cam((lerp(.75, -.10, ease(u)), lerp(-1.3, -.75, u), lerp(1.0, 1.25, u)), (lerp(.05, -.10, u), 1.7, 1.10), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_drawer(S, T):
    """They asked there. And they said: no. A cold hall full of drawers; one glides out, empty, a paper pillow in it; the porter looks at her, at the pillow, at her: shakes his head; the drawer glides shut."""
    P.air("nite27", .8, (0, 1.6, 1))
    O.parquet(-4, 3, 7)
    m = mat("c_ird", (.085, .13, .105), .35, bump=.2, bscale=9, coat=.5)
    for i in range(-4, 5):
        for j in range(4):
            if (i, j) != (0, 1):
                K.prim("cube", "drw", m, None, loc=(i * .82, 2.8, .36 + .64 * j), scale=(.39, .30, .29), size=2, bevel=.03)
                K.tube("drw", [(i * .82 - .09, 2.49, .36 + .64 * j), (i * .82 - .09, 2.45, .36 + .64 * j), (i * .82 + .09, 2.45, .36 + .64 * j), (i * .82 + .09, 2.49, .36 + .64 * j)], .012, O.BRASS(), None)
    D_ = K.empty("dr0", (0, 2.5, 1.0))
    K.prim("cube", "dr", m, D_, loc=(0, 0, 0), scale=(.39, .02, .29), size=2, bevel=.012)
    K.tube("dr", [(-.09, -.02, 0), (-.09, -.06, 0), (.09, -.06, 0), (.09, -.02, 0)], .012, O.BRASS(), D_)
    K.prim("cube", "dr", m, D_, loc=(0, .62, -.20), scale=(.34, .60, .02), size=2)
    K.prim("cube", "dr", K.pbr("c_lin", (.74, .64, .42), .9, bump=.5, bscale=60), D_, loc=(0, .30, -.13), scale=(.24, .15, .06), size=2, bevel=.05)
    M_ = CO.folk("clerk1", (-.85, 1.75, 0), .5)
    put = tray(1.4)
    b = CO.burghi()
    K.light("AREA", (0, .6, 3.6), 90, (.80, 1, .80), 1.4, (0, 1.8, 1.))
    K.light("AREA", (-2.6, -1.0, 2.0), 40, (1, .74, .40), .8, (0, 1.8, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .25)) - ease(seg(u, .72, .88))
        D_.location.y = 2.5 - .95 * k
        put(t, .25, .95, .66, .04, look=(.2, .7))
        h = seg(u, .45, .72)
        M_.pose(t, look=(.6 * (1 if int(lt / .5) % 2 else -.1), -.4), brow=-.4, yaw=.45 * math.sin(11 * lt) * (0 < h < 1), a=(.35, -.35, .92), b=None, blink=lt - .9)
        bu(T, t, lt, b, 1.05, 1.55, -.55, look=(-.6, .1), brow=-.7, wide=.5 * h, arms=(.9, .9), blink=lt - 1.3)
        cam((lerp(1.0, -.35, u), lerp(-1.5, -1.15, u), lerp(1.75, 1.35, u)), (lerp(.05, .10, u), 1.8, 1.0), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_paper(S, T):
    """They refused her? But she is officially dead! Burghi waves the certificate at a closed door, pushes it under the door; it comes out again."""
    wall((.30, .33, .20))
    H = door(.35, 2.6, 1)
    b = CO.burghi()
    c = CO.cert(w=.40, h=.52)
    F, act = CO.cola(None, 1.6)
    P.key(.45, (0, 1.6, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .55, .66))
        r = ease(seg(u, .78, .90))
        bu(T, t, lt, b, -.45, 1.55, lerp(-.15, .7, k), look=(lerp(.2, .6, k), lerp(.1, -.5, k)), wide=.7, brow=-.9, tilt=.10 * math.sin(7 * lt) * (1 - k), arms=(1.0, lerp(1.7, .5, k)), blink=lt - 1.0)
        c.location = (lerp(.02, .30, k), lerp(1.12, lerp(2.35, 1.75, r), k), lerp(1.12 + .04 * math.sin(9 * t), .015, k))
        c.rotation_euler = (lerp(.05, -PI / 2, k), .12 * math.sin(9 * t) * (1 - k), .3 * r)
        F.location, F.rotation_euler = (1.15, 1.75, .85), (0, 1.15, PI / 2 + .5)
        act(t, .05, .2, 0, (.5, -.3), brow=.8, tail=.5)
        cam((lerp(-1.0, .15, u), lerp(-1.35, -1.1, u), lerp(1.40, 1.05, u)), (lerp(.0, .25, u), 1.8, lerp(1.05, .80, k)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_store(S, T):
    """And they asked the cold store for food. Mountains of ice blocks with sunlight in them, crates of oranges and butter; the keeper in a thick scarf lifts his nose, sniffs... and his moustache curls up."""
    P.air("noon27", .5, (0, 2, 1))
    O.parquet(-4, 4, 7)
    m = K.pbr("c_iceb", (.36, .70, .56), .06, coat=1., sss=.4, emit=(.10, .40, .28), es=.18, bump=.15, bscale=3)
    q = random.Random(5)
    for j in range(5):
        for i in range(9 - j):
            K.prim("cube", "icb", m, None, loc=(-2.9 + .72 * i + .36 * j + q.uniform(-.03, .03), 3.1, .25 + .5 * j), rot=(0, 0, q.uniform(-.05, .05)), scale=(.33, .30, .235), size=2, bevel=.035)
    for x, c in ((-1.7, (.95, .42, .02)), (1.75, (.92, .66, .16))):
        K.prim("cube", "crt", O.WOOD(1), None, loc=(x, 2.2, .22), scale=(.42, .30, .22), size=2, bevel=.015)
        for i in range(16):
            K.prim("uv_sphere", "ora", K.pbr("c_or%.2f" % c[1], c, .45, coat=.3, bump=.3, bscale=60), None, loc=(x + q.uniform(-.3, .3), 2.2 + q.uniform(-.2, .2), .47 + q.uniform(0, .10)), radius=.085, segments=26, ring_count=18)
    M_ = CO.folk("miner2", (.10, 2.0, 0), 0)
    K.tube("scf", [(.23 * math.sin(a), -.21 * math.cos(a), .96 + .02 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 25)], .070, G.SAFF(), M_.B)
    put = tray(1.5)
    q2 = np.random.default_rng(5).random((200, 4))
    FG = W.Dots(200, (.70, .92, .80), .25, "fog")
    K.light("AREA", (-2.2, -1.2, 3.2), 120, (1, .84, .56), 1.4, (0, 2, 1.))
    K.light("AREA", (1.6, 4.4, 2.6), 160, (.55, 1, .78), 1.6, (0, 2.6, 1.)).visible_camera = False

    def anim(t, lt, u):
        put(t, lerp(-1.3, -.10, ease(seg(u, 0, .35))), 1.10, .64, .05, look=(.2, .8))
        s = seg(u, .38, .60)
        n = seg(u, .62, .72)
        M_.pose(t, look=(-.1, lerp(-.6, .8, n)), wide=n, brow=lerp(.1, -1, n), nod=.35 * math.sin(PI * s) - .15 * n, lean=.10 * math.sin(PI * s) - .12 * n, a=(.25, -.36, lerp(.70, 1.18, n)), b=(-.25, -.36, lerp(.70, 1.02, n)), blink=lt - .7)
        if hasattr(M_, "mo"):
            M_.mo.rotation_euler.x = -.8 * n
        FG.set(np.column_stack([-2.6 + 5.2 * ((q2[:, 0] + .03 * t) % 1), 1.6 + 1.6 * q2[:, 1], .05 + .5 * q2[:, 2] ** 2]), .010 + .016 * q2[:, 3])
        cam((lerp(-1.0, .55, u), lerp(-1.35, -1.0, u), lerp(1.0, 1.45, u)), (lerp(-.2, .05, u), 2.0, 1.02), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ear(S, T):
    """And what did they say? Burghi with the ear on the door; the fish, also with her head on it."""
    wall((.36, .22, .07))
    door(0, 2.6, 0)
    b = CO.burghi()
    F, act = CO.cola(None, 1.6)
    P.key(.45, (0, 1.8, 1.))

    def anim(t, lt, u):
        bu(T, t, lt, b, -.36, 1.98, .50, z=.12, look=(.6, .2), brow=.5, tilt=.28, arms=(.7, 1.6), blink=lt - .5)
        F.location, F.rotation_euler = (.50, 2.05, 1.12), (0, 1.25, PI / 2 - .5)
        act(t, .05, .2, 0, (.4, -.2), brow=.3, tail=.4)
        cam((lerp(.8, .35, u), lerp(-.35, -.10, u), lerp(1.55, 1.35, u)), (.04, 2.1, 1.15), 22, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_slam(S, T):
    """They said no; then no; then no. Three doors in a row, each opens a hand's width, a head shakes in it, and slams: one, two, three, dust from the ceiling."""
    wall((.50, .37, .17))
    H = [door(-1.25 + 1.25 * i, 2.6, i) for i in range(3)]
    HD = [CO.folk(k, (-1.18 + 1.25 * i, 2.50, 0), 0, .98) for i, k in enumerate(("mason", "clerk1", "miner2"))]
    q = np.random.default_rng(7).random((150, 4))
    DU = W.Dots(150, (.66, .52, .30), 0., "dus")
    P.key(.45, (0, 1.8, 1.))
    X = [T.w(8, i) for i in (1, 3, 5)] if len(T.lines[8]["words"]) > 5 else [T.w(8) + .4 * i for i in range(3)]

    def anim(t, lt, u):
        sz = np.zeros(150)
        P_ = np.zeros((150, 3))
        for i, (h, F) in enumerate(zip(H, HD)):
            a = t - X[i]
            k = seg(a, -.35, -.10) - seg(a, .32, .40)
            h.rotation_euler.z = -1.15 * k
            F.R.scale = (.98,) * 3 if k > .02 else (.001,) * 3
            F.R.location.y = lerp(2.75, 2.45, k)
            F.pose(t, brow=-.8, yaw=.4 * math.sin(20 * a), nod=.05)
            d = max(0, a - .38)
            j = np.arange(150) % 3 == i
            P_[j] = np.column_stack([-1.7 + 1.25 * i + .95 * q[j, 0], 2.2 + .3 * q[j, 1], 2.25 - 1.5 * d * d * (.3 + q[j, 2]) - .1 * q[j, 3]])
            sz[j] = (.004 + .009 * q[j, 3]) * (0 < d < 1.3)
        DU.set(P_, sz)
        sh = sum(math.exp(-9 * (t - x - .40)) * math.sin(60 * t) for x in X if t > x + .40)
        cam((lerp(-.9, .75, u), lerp(-1.75, -1.35, u) + .02 * sh, 1.25 + .02 * sh), (lerp(-.55, .45, u), 2.5, 1.12), 20, roll=lerp(-.04, .04, u) + .012 * sh)
        return {}
    return anim


def s_bench(S, T):
    """No place for her with the living, and none with the dead. Evening, one lamp: a bench; Ziad left, Burghi right, she upright between them with a small umbrella of news paper; all three look straight ahead."""
    P.air("dusk27", .9, (0, 2, 1))
    K.prim("plane", "std", mat("c_str", (.40, .285, .15), .85, bump=.6, bscale=26, col2=(.31, .21, .10), cscale=2), None, size=120)
    for i in range(3):
        K.prim("cube", "ben", O.WOOD(1), None, loc=(0, 1.72 + .14 * i, .46), scale=(1.25, .055, .022), size=2, bevel=.01)
        K.prim("cube", "ben", O.WOOD(1), None, loc=(0, 2.12, .66 + .16 * i), scale=(1.25, .022, .055), size=2, bevel=.01)
    for x in (-1.1, 1.1):
        K.tube("ben", [(x, 1.68, 0), (x, 1.70, .44), (x, 2.05, .44), (x, 2.16, 1.08)], .03, G.INK(), None)
    K.tube("lmp", [(1.75, 2.3, 0), (1.75, 2.3, 2.5), (1.45, 2.2, 2.72), (1.25, 2.15, 2.55)], .035, G.INK(), None)
    K.prim("uv_sphere", "lmp", K.pbr("c_lam", (1, .66, .2), .2, emit=(1, .56, .12), es=1.6), None, loc=(1.25, 2.15, 2.45), radius=.11, segments=30, ring_count=20)
    K.light("SPOT", (1.25, 2.10, 2.4), 260, (1, .68, .30), .10, (.0, 1.6, .5)).data.spot_size = 1.7
    z = P.ziad((-.78, 1.42, 0), .1)
    F, act = CO.cola(None, 1.65)
    b = CO.burghi()
    P.key(.35, (0, 1.6, 1.))
    q = np.random.default_rng(5).random((26, 4))
    FL = W.Dots(26, (.04, .09, .03), 0., "fly")

    def anim(t, lt, u):
        zi(T, t, z, (.20, -.26, .84, -.3, .5), (-.20, -.26, .84, -.3, .5), 1, yaw=.12 * seg(u, .7, .8), pitch=.12, brows=-.7, blink=lt - 1.2)
        F.location, F.rotation_euler = (.0, 1.72, 1.10), (0, 1.25 + .02 * math.sin(2 * t), PI / 2)
        act(t, .03, .12, 0, (.7, -.2), tail=.35, brow=.4)
        bu(T, t, lt, b, .78, 1.55, -.10, z=.10, look=(-.25, lerp(.1, -.4, u)), brow=-.9, tilt=.10, arms=(.35, .35), blink=lt - 2.0)
        a = 2 * PI * q[:, 0] + (2 + 3 * q[:, 1]) * lt
        FL.set(np.column_stack([.35 * np.cos(a), 1.55 + .3 * np.sin(a), 1.75 + .25 * q[:, 2] + .05 * np.sin(6 * t + 9 * q[:, 3])]), .010)
        cam((lerp(.35, -.10, u), lerp(-1.1, -2.3, ease(u)), lerp(1.30, 1.15, u)), (.05, 1.7, lerp(1.10, 1.12, u)), 22, roll=lerp(-.03, .03, u))
        return {}
    return anim
