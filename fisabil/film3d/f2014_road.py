"""FILM 20, scene 14: stop! There is a pilot!

Lines: 0 B and now he takes a car to his house! | 1 Z he got to a road. A car passed... and did not stop | 2 B and the one after it? | 3 Z did not stop either. More than ten cars passed! | 4 B of course! Who stops for a wet man who carries a helmet? | 5 Z a small child! He shouted: stop! There is a pilot on the road! | (brakes) |
6 B well done, little one! You are the cleverest in the car! | 7 Z and in the hospital, what did Rankin say? | 8 B he said: I shall live on the ground floor! | 9 Z no, he said: I shall fly in a month! | 10 B this man needs another doctor!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
SOURCES = [(1, 1, "Time 1959"), (3, 3, "Time 1959"), (5, 5, "Time 1959"), (9, 9, "Time 1959")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_car)), dict(t0=w(1) - .3, f=live(s_road)), dict(t0=w(2) - .3, f=live(s_after)), dict(t0=w(3) - .3, f=live(s_ten)), dict(t0=w(4) - .3, f=live(s_who)), dict(t0=w(5) - .3, f=live(s_boy)), dict(t0=e(5) + .15, f=live(s_brakes)),
            dict(t0=w(6) - .3, f=live(s_clever)), dict(t0=w(7) - .3, f=live(s_ward)), dict(t0=w(8) - .3, f=live(s_ground)), dict(t0=w(9) - .3, f=live(s_month)), dict(t0=w(10) - .3, f=live(s_doctor))]


def road(seed=1, k=1.3, along="y", y0=2.2, n=120):
    """A country road at night after rain. along y: it runs away from us through x = 0; along x: it crosses the picture at y0. Wet asphalt that mirrors the lamps, one cream line, pines, ditch grass."""
    A.air("pine", k)
    gm = mat("t_mo", (.035, .080, .022), .85, bump=1., bscale=9, col2=(.10, .11, .030), cscale=1.2, coat=.25)
    h = A.ground((110, 90), 34, .10, 180 + seed, gm, 170)
    as_ = mat("t_as", (.020, .024, .018), .28, bump=.35, bscale=50, coat=.6)
    cr = mat("t_ln", (.70, .60, .36), .6)
    if along == "y":
        K.prim("cube", "ro", as_, None, loc=(0, 30, .09), scale=(1.75, 45, .02), size=2)
        for i in range(24):
            K.prim("cube", "ro", cr, None, loc=(0, -3 + 2.4 * i, .113), scale=(.055, .65, .002), size=2)
        A.Wood(n, seed, box=(-16, 16, 1, 46), h=(4.2, 7.5), z=h, avoid=lambda x, y: abs(x) < 3.0)
    else:
        K.prim("cube", "ro", as_, None, loc=(0, y0, .09), scale=(45, 1.75, .02), size=2)
        for i in range(30):
            K.prim("cube", "ro", cr, None, loc=(-34 + 2.4 * i, y0, .113), scale=(.65, .055, .002), size=2)
        A.Wood(n, seed, box=(-20, 20, y0 + 2.6, 36), h=(4.2, 7.5), z=h)
    return h


def hair(p, col=(.10, .050, .020)):
    K.prim("uv_sphere", "hr", mat("t_hr%.2f" % col[0], col, .9, bump=1., bscale=40), p.H, loc=(0, .035, .20), scale=(.155, .145, .13), segments=40, ring_count=24)


def carry(p, side=-1):
    """His helmet under one arm."""
    G = K.empty("hm2", (side * .40, -.10, .98), p.E)
    G.rotation_euler = (.2, side * .3, side * .5)
    G.scale = (.85,) * 3
    I.helm(G)
    return G


def silk(par):
    """The torn parachute over the shoulder like a wet cloak."""
    m = I.SILK()
    N = 26
    P = []
    X, Y = np.meshgrid(np.linspace(0, 1, N), np.linspace(0, 1, 14))
    th = PI * (.08 + .84 * X)
    r = .27 + .16 * Y + .03 * np.sin(X * 40) * Y
    o = M.sheet("sk", N, 14, lambda a, c: (0, 0, 0), m, par)
    A.put(o, np.column_stack([(r * np.cos(th)).ravel(), (.02 + .85 * r * np.sin(th)).ravel(), (1.30 - .95 * Y + .03 * np.sin(X * 14)).ravel()]))
    return o


def s_car(S, T):
    """And now he takes a car to his house! Burghi stands at the roadside with a chauffeur's glove, opens a door that is not there with a bow, honks a brass horn."""
    h = road(1, 1.6)
    b = I.burghi()
    HN = K.empty("hn", (0, 0, 0))
    V.lathe("hn", [(.02, 0), (.022, .16), (.035, .24), (.085, .32), (.095, .325), (.03, .24)], I.GOLD(), HN, n=40)
    BU = K.prim("uv_sphere", "hn", A.BLACK(), HN, loc=(0, 0, -.05), scale=(.055, .055, .07), segments=26, ring_count=16)
    CA = I.Car((.95, 7.5, .11), 0)
    CA.lamps(.7)
    RN = I.snowdots(260, ((-3, 3), (-1, 6), (0, 3.4)), 4, (.004, .009), (.45, .74, .56), .25, "rn")
    I.key(1.4, (0, .4, 1.1))

    def anim(t, lt, u):
        RN(lt, -4.2, .15)
        s = math.sin(lt * 5)
        CA.E.location.y = 14 - 5.5 * u
        CA.roll(lt * 2.2)
        bw = math.sin(PI * seg(u, .25, .60))
        ho = abs(math.sin(lt * 9)) * seg(u, .60, .65)
        bu(T, t, lt, b, -.38, .35, .35, z=.12, look=(.6, .1), wide=.7, brow=.9, nod=.30 * bw, tilt=.10 * s, arms=(lerp(1.3, .9, bw), 1.6 + .2 * s), blink=lt - 1.4)
        bpy.context.view_layer.update()
        HN.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.02, -.05, .02))
        HN.rotation_euler = (.3, 1.1, -.4)
        BU.scale = (.055 * (1 - .35 * ho), .055 * (1 - .35 * ho), .07)
        cam((lerp(-1.2, .25, ease(u)), lerp(-2.1, -1.7, u), lerp(.95, 1.25, u)), (.02, .5, lerp(1.12, 1.18, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_road(S, T):
    """He got to a road. A car passed... and did not stop. Wet road into the dark; the small man with the cloak of silk, helmet under his arm, stands in the light of two lamps that come near, lifts his thumb; the car hisses past him and past us; a fan of water; red lamps in his face, dark."""
    h = road(2, 1.35)
    p = I.Pilot((-.62, 1.6, .11), -.15, helmet=False)
    hair(p)
    carry(p)
    silk(p.E)
    CA = I.Car((.72, 30, .11), 0)
    CA.lamps(1)
    n = 420
    q = np.random.default_rng(3).random((n, 4))
    SP = W.Dots(n, (.50, .80, .60), .4, "sp")
    RN = I.snowdots(260, ((-3, 3), (-1, 6), (0, 3.4)), 4, (.004, .009), (.45, .74, .56), .25, "rn")
    z = I.ziad((-1.25, 1.0, .06), .45)
    I.key(1.1, (-.3, 1., 1.3))

    def anim(t, lt, u):
        RN(lt, -4.2, .15)
        k = u / .60
        y = lerp(30, 1.6, k) if k < 1 else 1.6 - 9 * (u - .60) / .22
        CA.E.location.y = y
        CA.roll(lt * 9)
        CA.lamps(1. if y > -1.5 else 0.)
        ps = seg(u, .60, .64)
        g = np.clip((u - .58 - .05 * q[:, 0]) / .22, 0, 1)
        SP.set(np.column_stack([.05 - 1.0 * g * q[:, 1] - .1, 1.4 - 1.4 * q[:, 2] * g + .5 * (q[:, 0] - .5), .15 + 2.6 * g * q[:, 3] - 3.0 * g * g]), .016 * (.3 + q[:, 1]) * ((g > 0) & (g < 1)) + 1e-5)
        p.arm(1, (.46, -.26, 1.42 + .04 * math.sin(lt * 5) - .35 * seg(u, .72, .84)))
        p.arm(-1, (-.40, -.20, 1.00))
        p.look(lerp(.35, -.5, ps), .05, .1 if .60 < u < .67 else 1, .2)
        p.H.rotation_euler = (.14 * seg(u, .74, .86), 0, 0)
        s = math.sin(lt * 2.)
        zi(T, t, z, (.42, -.24, 1.14 + .03 * s, -1.2, .3), (-.34, -.22, 1.04, -.9, .4), ease(seg(u, .02, .14)), yaw=.45, pitch=.0, brows=.4, blink=lt - 1.6)
        cam((lerp(.35, -.15, ease(u)), lerp(-2.0, -1.5, u), lerp(.75, 1.20, u)), (lerp(-.2, -.50, u), 1.5, lerp(1.05, 1.20, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_after(S, T):
    """And the one after it? Burghi looks out of a bush, a fir twig on his hat, watches lamps go from right to left across his glass eyes."""
    h = road(3, 1.5)
    b = I.burghi()
    lf = mat("t_bu", (.055, .14, .035), .95, bump=1., bscale=14)
    for i in range(16):
        a = i * 2.4
        o = I.puff((.62 * math.cos(a), .62 + .38 * math.sin(a), .38 + .05 * (i % 4)), .34, "storm", None, i, name="bsh")
        o.material_slots[0].link = "OBJECT"
        o.material_slots[0].material = lf
    X = K.empty("tw", (.06, 0, .20), bpy.data.objects["phat"])
    for i in range(6):
        K.tube("tw", [(0, 0, 0), (.05 * math.cos(i), .03, .10), (.13 * math.cos(i * 1.1), .02 * i - .05, .20)], .010, A.LEAF(), X, [1, .8, .2])
    l = K.light("SPOT", (0, 0, 0), 0, (1, .80, .46), .2, None, None, angle=40, blend=.8)
    RN = I.snowdots(260, ((-3, 3), (-1, 6), (0, 3.4)), 4, (.004, .009), (.45, .74, .56), .25, "rn")
    I.key(1.15, (0, .5, 1.2))

    def anim(t, lt, u):
        RN(lt, -4.2, .15)
        g = seg(u, .25, .75)
        x = lerp(4.5, -4.5, g)
        l.location = (x, -3.2, 1.0)
        l.rotation_euler = (Vector((.2 * x, .6, 1.2)) - l.location).to_track_quat("-Z", "Y").to_euler()
        l.data.energy = 900 * math.sin(PI * g)
        up = ease(seg(u, .0, .16))
        s = math.sin(lt * 4)
        bu(T, t, lt, b, 0, .62, 0, z=lerp(-.55, .02, up), look=(lerp(.8, -.8, g), .0), wide=.9, brow=lerp(.5, -.6, seg(u, .7, .8)), tilt=lerp(.12, -.12, g), arms=(1.0, 1.0), blink=lt - .9)
        cam((lerp(.8, -.4, ease(u)), lerp(-1.8, -1.35, u), lerp(1.0, 1.25, u)), (0, .5, lerp(1.10, 1.22, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_ten(S, T):
    """It did not stop either. More than ten cars passed! A road across the picture: car after car of every colour flits by like beads on a string; behind them the pilot, arm out, shows up between two cars, each time wetter, lower; Ziad in front counts on his fingers."""
    h = road(4, 1.6, "x", 3.4)
    p = I.Pilot((.35, 5.4, .06), 0, helmet=False)
    hair(p)
    silk(p.E)
    COL = ((.42, .05, .015), (.03, .22, .15), (.60, .36, .03), (.55, .48, .30), (.05, .12, .10), (.30, .10, .03))
    CS = []
    for i in range(6):
        c = I.Car((0, 2.7 if i % 2 else 4.0, .11), PI / 2 if i % 2 else -PI / 2, COL[i])
        c.lamps(.5)
        CS.append(c)
    z = I.ziad((-.45, .85, .0), .12)
    RN = I.snowdots(260, ((-4, 4), (0, 6), (0, 3.4)), 4, (.004, .010), (.45, .74, .56), .25, "rn")
    I.key(1.3, (0, .9, 1.3))

    def anim(t, lt, u):
        RN(lt, -4.2, .15)
        for i, c in enumerate(CS):
            g = ((lt * .62 + i / 6) % 1)
            d = 1 if i % 2 else -1                                                     # rot +90: nose to +x
            c.E.location.x = d * lerp(-15, 15, g)
            c.roll(lt * 20)
        dn = seg(u, .1, .9)
        p.arm(1, (.62, -.10, 1.30 - .35 * dn))
        p.arm(-1, (-.36, -.12, .95))
        p.look(.6 * math.sin(lt * 4), 0, 1, .1)
        p.H.rotation_euler = (.22 * dn, 0, 0)
        s = math.sin(lt * 5)
        zi(T, t, z, (.32, -.42, 1.36 + .03 * s, .0, .1 + .9 * (.5 + .5 * math.sin(lt * 6))), (-.32, -.42, 1.36 - .03 * s, .0, .1 + .9 * (.5 - .5 * math.sin(lt * 6))), ease(seg(u, .02, .12)), yaw=.30 * math.sin(lt * 2.6) * (1 - seg(u, .5, .6)), pitch=.02, brows=lerp(.3, .9, seg(u, .5, .6)), blink=lt - 1.3)
        cam((lerp(.9, -.25, ease(u)), lerp(-2.4, -1.9, u), lerp(1.45, 1.30, u)), (.05, 1.6, lerp(1.15, 1.20, u)), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_who(S, T):
    """Of course! Who stops for a wet man who carries a helmet? Burghi plays him: a wet sheet round his shoulders, a cooking pot under his arm, seaweed on his hat; he makes a monster's face in the lamplight, frightens himself in a puddle."""
    h = road(5, 1.5)
    b = I.burghi()
    N = 26
    X, Y = np.meshgrid(np.linspace(0, 1, N), np.linspace(0, 1, 12))
    th = PI * (.0 + 1.0 * X)
    SH_ = M.sheet("sh", N, 12, lambda a, c: (0, 0, 0), I.SILK(), None)
    PT = K.empty("pt", (0, 0, 0))
    V.lathe("pt", [(0, 0), (.13, 0), (.145, .03), (.15, .17), (.165, .18), (.14, .175), (.13, .03), (0, .02)], A.STEEL(), PT, n=50)
    for s in (-1, 1):
        K.prim("torus", "pt", A.STEEL(), PT, loc=(s * .175, 0, .13), major_radius=.035, minor_radius=.010, major_segments=26)
    R.water((2.2, 1.4), (.1, -.10, .13), (.012, .05, .04), .03, .05, 5)
    l = K.light("SPOT", (1.4, -3.0, .7), 420, (1, .80, .46), .2, (0, .5, 1.1), None, angle=44, blend=.7)
    l.visible_glossy = False
    RN = I.snowdots(260, ((-3, 3), (-1, 6), (0, 3.4)), 4, (.004, .009), (.45, .74, .56), .25, "rn")
    I.key(1.0, (0, .5, 1.2))

    def anim(t, lt, u):
        RN(lt, -4.2, .15)
        s = math.sin(lt * 4)
        mo = ease(seg(u, .35, .50)) * (1 - seg(u, .78, .84))
        fr = seg(u, .80, .85)
        x = .12 * math.sin(lt * 2)
        bu(T, t, lt, b, x, .55, .25 * math.sin(lt * 1.6), z=.12, look=(.2 * s, lerp(.1, -.9, fr)), wide=.7 + .5 * mo + .4 * fr, brow=lerp(.1, -1, mo) + 1.2 * fr, nod=.20 * fr - .08 * mo, tilt=.16 * s * mo, arms=(1.25, lerp(1.0, 2.6, mo)), blink=lt - 1.0)
        r = .32 + .20 * Y + .035 * np.sin(X * 38) * Y
        A.put(SH_, np.column_stack([(x + r * np.cos(th)).ravel(), (.57 + .85 * r * np.sin(th)).ravel(), (.98 - .72 * Y + .02 * np.sin(X * 14 + lt * 3)).ravel()]))
        bpy.context.view_layer.update()
        PT.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((-.02, -.10, -.10))
        PT.rotation_euler = (.3, .15 * s, 0)
        cam((lerp(-1.0, .35, ease(u)), lerp(-1.9, -1.5, u), lerp(.65, 1.05, u)), (0, .5, lerp(1.05, 1.12, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def boycar(loc, rot):
    """The family car with the rear side window down and the boy leaning out of it. Returns (car, boy)."""
    c = I.Car(loc, rot, (.42, .05, .015))
    y = A.Man((.50, .42, .36), 1.0, (.62, .36, .05), (.55, .28, .15), None, None, s=.72)
    y.E.parent = c.E
    y.E.rotation_euler = (0, .50, 1.15)
    for a, b, _ in y.LG:
        a.hide_render = b.hide_render = True
    hair(y, (.16, .070, .022))
    return c, y


def s_boy(S, T):
    """A small child! He shouted: stop! There is a pilot on the road! We ride along beside the car: a boy with wild hair hangs out of the back window to the waist, points forward with his whole arm, shouts; trees fly past; Ziad runs beside, astonished."""
    h = road(6, 1.5, "x", 1.9, 60)
    c, y = boycar((0, 1.9, .11), -PI / 2)
    c.lamps(.7)
    q = random.Random(3)
    TR = []
    for i in range(26):
        E = K.empty("tr", (0, 0, 0))
        TR.append((E, -14 + 28 * i / 26, q.uniform(4.4, 8)))
    A.Wood(40, 7, box=(-18, 18, 9, 30), h=(4.2, 7.5), z=h)
    PO = []
    for i in range(8):                                                                  # posts at the roadside show the speed
        E = K.empty("po", (0, 3.9, 0))
        K.prim("cylinder", "po", A.CREAM(), E, loc=(0, 0, .45), radius=.06, depth=.9, vertices=24)
        K.prim("cylinder", "po", I.RED(), E, loc=(0, 0, .74), radius=.064, depth=.14, vertices=24)
        PO.append(E)
    DS = [K.prim("cube", "da", mat("t_ln", (.70, .60, .36), .6), None, loc=(0, .62, .02), scale=(.4, .05, .004), size=2) for _ in range(8)]
    l = K.light("AREA", (-1.6, -1.6, 2.4), 90, (1, .78, .44), 1., (.3, 1.2, 1.2))
    l.visible_glossy = False
    RN = W.Dots(300, (.45, .74, .56), .25, "rn")
    qq = np.random.default_rng(3).random((300, 4))
    I.key(1.35, (.2, 1.1, 1.2))

    def anim(t, lt, u):
        d = lt * 9
        c.roll(-d)
        c.E.location.z = .11 + .012 * math.sin(lt * 23)
        c.E.rotation_euler.x = .006 * math.sin(lt * 9)
        for i, E in enumerate(PO):
            E.location.x = (i * 3.2 + d) % 25.6 - 12.8
        for i, o in enumerate(DS):
            o.location.x = (i * 3.2 + d) % 25.6 - 12.8
            o.location.y = 1.9 if False else .02
        g = (qq[:, 0] + lt * 1.3) % 1
        RN.set(np.column_stack([-3 + 6 * ((qq[:, 1] + lt * .8) % 1), -.4 + 4 * qq[:, 2], 3.2 * (1 - g)]), .004 + .007 * qq[:, 3])
        a = T.amp(t, "Z")
        k = ease(seg(u, .12, .24))
        y.arm(1, (lerp(.4, .62, k), -.30, lerp(1.0, 1.42, k) + .05 * math.sin(lt * 11)))
        y.arm(-1, (-.34, -.34, 1.02))
        y.look(.5, .0, 1, min(1, .15 + 1.6 * a))
        y.H.rotation_euler = (-.10, 0, .3 + .08 * math.sin(lt * 7))
        cam((lerp(1.2, -.5, ease(u)), lerp(-2.5, -1.5, ease(u)), lerp(1.25, 1.45, u)), (lerp(.0, .38, ease(u)), 1.4, lerp(.95, 1.18, u)), 22, roll=lerp(.05, -.06, u) + .004 * math.sin(lt * 23))
        return {}
    return anim


def s_brakes(S, T):
    """Brakes. The car slides towards us on the wet road, turns a quarter, throws up two fans of water; it stops a hand's breadth before the pilot, whose hair and silk fly up in the wind of it."""
    h = road(7, 1.4)
    c, y = boycar((0, 14, .11), 0)
    p = I.Pilot((-.75, .55, .11), 2.7, helmet=False, s=.95)
    hair(p)
    silk(p.E)
    n = 900
    q = np.random.default_rng(3).random((n, 4))
    SP = W.Dots(n, (.55, .80, .60), .4, "sp")
    I.key(1.15, (0, 1.4, 1.2))

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, 0, .62)) ** 2
        yy = lerp(17, 3.0, k)
        c.E.location = (.25 * math.sin(k * 5) + .25, yy, .11)
        c.E.rotation_euler = (.05 * math.exp(-max(0, u - .62) * 14) * math.cos(max(0, u - .62) * 40), 0, .55 * ease(k) + .10 * math.sin(k * 14) * (1 - k))
        c.roll(-3 * k)
        c.lamps(1)
        g = (q[:, 0] + lt * 2.6) % 1
        sd = np.where(q[:, 1] > .5, 1, -1)
        on = seg(u, .10, .2) * (1 - seg(u, .58, .66))
        SP.set(np.column_stack([c.E.location.x + sd * (.85 + 1.5 * g * q[:, 2]), yy + 1.0 * (q[:, 3] - .5) + .8 * g, .15 + 2.6 * g * q[:, 3] - 2.6 * g * g]), .020 * (.3 + q[:, 2]) * on * (1 - g) + 1e-5)
        f = seg(u, .55, .62) * math.exp(-max(0, u - .62) * 5)
        p.arm(1, (.55, -.20, 1.60 + .2 * f))
        p.arm(-1, (-.55, -.20, 1.60 + .2 * f))
        p.E.rotation_euler = (-.16 * f, 0, 2.7)
        y.arm(1, (.55, -.35, 1.55 + .10 * math.sin(lt * 13)))
        y.look(0, 0, 1, .8)
        cam((lerp(1.7, .9, u), lerp(-2.6, -2.2, u), lerp(.55, 1.15, u)), (lerp(.2, .05, u), 2.0, lerp(.75, 1.02, u)), 21, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_clever(S, T):
    """Well done, little one! You are the cleverest in the car! Burghi at the car window puts his own red hat on the boy's head; it falls over his eyes; he gives him a medal: a biscuit on a ribbon."""
    h = road(8, 1.6, "x", 1.9, 90)
    c, y = boycar((.25, 1.9, .11), -PI / 2)
    c.lamps(.6)
    b = I.burghi(hat=False)
    HT = I.pillbox(None, 1.)
    I.key(1.4, (0, .9, 1.2))
    l = K.light("AREA", (-1.4, -1.6, 2.4), 60, (1, .78, .44), 1., (.3, 1.2, 1.2))
    l.visible_glossy = False

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        k = ease(seg(u, .24, .42))
        bu(T, t, lt, b, -.66, .32, .75, z=.03, look=(.7, .0), wide=.7, brow=.9, tilt=.08 * s, arms=(1.0, lerp(1.6, 2.3, k) - .9 * seg(u, .5, .6)), blink=lt - 1.3)
        y.arm(1, (.40, -.34, 1.10 + .25 * seg(u, .55, .65)))
        y.arm(-1, (-.34, -.34, 1.02))
        y.look(-.5, .1, .1 if .30 < u < .34 else 1, .35 + .2 * abs(s) * seg(u, .5, .6))
        y.H.rotation_euler = (.0, 0, -.35)
        bpy.context.view_layer.update()
        hd = y.H.matrix_world @ Vector((0, .0, lerp(.42, .30, seg(u, .42, .48))))
        ha = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.04, -.02, .06))
        HT.location = ha.lerp(hd, k)
        HT.rotation_euler = (.10, .16 + .05 * s * k, 0)
        HT.scale = (lerp(1, .82, k),) * 3
        cam((lerp(-1.1, .2, ease(u)), lerp(-1.9, -1.35, u), lerp(1.25, 1.38, u)), (.02, .9, lerp(1.10, 1.20, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def ward(seed=1, k=1.2):
    """A hospital room at night: saffron wall, tall window with the wood and the last lightning, a brass bed, a lamp."""
    A.air("pine", k)
    wl, wd = mat("t_wl", (.52, .33, .09), .9, bump=.15, bscale=12), mat("t_wf", (.16, .075, .028), .45, bump=.3, bscale=8, coat=.5)
    K.prim("cube", "wa", wd, None, loc=(0, 1, -.05), scale=(5, 5, .05), size=2)
    for x0, x1, z0, z1 in ((-5, -.62, 0, 5.2), (.62, 5, 0, 5.2), (-.62, .62, 0, .95), (-.62, .62, 2.75, 5.2)):
        K.prim("cube", "wa", wl, None, loc=((x0 + x1) / 2, 2.6, (z0 + z1) / 2), scale=((x1 - x0) / 2, .08, (z1 - z0) / 2), size=2)
    K.prim("cube", "wa", mat("t_wg", (.06, .17, .10), .7), None, loc=(0, 2.51, .45), scale=(5, .02, .45), size=2)
    for x in (-.62, 0, .62):
        K.prim("cube", "wa", A.CREAM(), None, loc=(x, 2.52, 1.85), scale=(.035, .05, .92), size=2, bevel=.01)
    for zz in (.93, 1.85, 2.77):
        K.prim("cube", "wa", A.CREAM(), None, loc=(0, 2.52, zz), scale=(.66, .05, .035), size=2, bevel=.01)
    A.Wood(60, seed, box=(-9, 9, 7, 26), h=(4, 7))
    LP = K.empty("lp", (-1.35, 1.75, 0))
    V.lathe("lp", [(0, 0), (.16, 0), (.16, .02), (.02, .05), (.018, 1.35), (0, 1.35)], I.GOLD(), LP, n=40)
    V.lathe("lp", [(.20, 1.30), (.13, 1.58), (.125, 1.58), (.19, 1.30)], K.pbr("t_ls", (.9, .55, .2), .8, emit=(1, .45, .10), es=.9), LP, n=50)
    K.light("POINT", (-1.35, 1.65, 1.42), 46, (1, .68, .32), .12)
    I.key(1.1, (0, .8, 1.2))


def sick(loc, rot=0.):
    """Rankin sits in bed in a cream shirt, one plaster on his nose."""
    p = A.Man(loc, rot, (.72, .62, .40), (.62, .34, .18), None, None)
    hair(p)
    for a in (-.6, .6):
        K.prim("cube", "pl", mat("t_pl", (.86, .66, .40), .7), p.H, loc=(.012, -.186, .118), rot=(0, a, 0), scale=(.036, .004, .011), size=2, bevel=.004) if a > 0 else None
    return p


def bed(x=.55, y=1.35, rot=-.25):
    E = K.empty("be", (x, y, 0))
    E.rotation_euler.z = rot
    g = I.GOLD()
    K.prim("cube", "be", A.CREAM(), E, loc=(0, 0, .50), scale=(.52, .88, .12), size=2, bevel=.07)
    BK = K.prim("cube", "be", I.RED(), E, loc=(0, -.22, .60), scale=(.56, .62, .09), size=2, bevel=.07)
    K.prim("cube", "be", A.CREAM(), E, loc=(0, .62, .80), rot=(-.5, 0, 0), scale=(.38, .10, .24), size=2, bevel=.08)
    for yy, H in ((-.92, .86), (.92, 1.18)):
        K.tube("be", [(-.54, yy, 0), (-.54, yy, H * .6), (-.54, yy, H - .10), (-.40, yy, H), (0, yy, H + .03), (.40, yy, H), (.54, yy, H - .10), (.54, yy, H * .6), (.54, yy, 0)], .024, g, E)
        for i in range(5):
            K.tube("be", [(-.36 + .18 * i, yy, .34), (-.36 + .18 * i, yy, H)], .011, g, E)
    return E, BK


def abed(E):
    p = sick((0, .30, -.12))
    p.E.parent = E
    p.sit(.10)
    for c, b, s in p.LG:
        c.hide_render = b.hide_render = True
    K.prim("cube", "be", I.RED(), E, loc=(0, -.10, .70), rot=(.12, 0, 0), scale=(.36, .42, .09), size=2, bevel=.08)
    return p


def s_ward(S, T):
    """And in the hospital, what did Rankin say? Ziad with flowers in the door of the picture; the pilot in the brass bed drinks soup; over the bed hangs his wet silk on a line and drips into a basin."""
    ward(1)
    E, BK = bed()
    p = abed(E)
    z = I.ziad((-.68, .85, 0), .40)
    N = 30
    X, Y = np.meshgrid(np.linspace(-1, 1, N), np.linspace(0, 1, 12))
    CL = M.sheet("cl", N, 12, lambda a, c: (0, 0, 0), I.SILK(), None)
    C2 = M.sheet("cl", N, 12, lambda a, c: (0, 0, 0), I.SAFF(), None)
    K.tube("ro", [(-2.4, 2.25, 2.62), (.5, 2.25, 2.50), (3.2, 2.25, 2.66)], .008, A.LEATH())
    BW = K.empty("bw", (0, 0, 0))
    V.lathe("bw", [(0, 0), (.06, 0), (.10, .05), (.105, .07), (.095, .07), (.055, .01), (0, .01)], I.GOLD(), BW, n=40)
    FL = K.empty("fl", (0, 0, 0))
    for i in range(7):
        a = i * 2.4
        x, y = .07 * math.cos(a) * math.sqrt(i / 7) * 1.5, .07 * math.sin(a) * math.sqrt(i / 7) * 1.5
        K.tube("fs", [(0, 0, -.16), (x * .5, y * .5, 0), (x, y, .14)], .006, A.LEAF(), FL)
        for j in range(8):
            b_ = j * PI / 4
            K.prim("uv_sphere", "fs", (I.SAFF(), I.RED())[i % 2], FL, loc=(x + .026 * math.cos(b_), y + .026 * math.sin(b_), .15), scale=(.018, .018, .007), segments=14, ring_count=8)
        K.prim("uv_sphere", "fs", I.GOLD(), FL, loc=(x, y, .156), radius=.013, segments=14, ring_count=8)

    def anim(t, lt, u):
        for o, x0, w in ((CL, 1.15, .55), (C2, .35, .30)):
            zt = 2.52
            A.put(o, np.column_stack([(x0 + w * X).ravel(), (2.24 + .03 * np.sin(X * 9 + lt) * Y).ravel(), (zt - .06 * (1 - X ** 2) - .85 * Y * (1 - .15 * np.sin(X * 5))).ravel()]))
        s = math.sin(lt * 2.0)
        sp = .5 + .5 * math.sin(lt * 2.6)
        p.arm(-1, (-.20, -.40, 1.06))
        p.arm(1, (lerp(.12, .06, sp), lerp(-.40, -.26, sp), lerp(1.10, 1.40, sp)))
        p.look(-.6, .0, .1 if .5 < u < .53 else 1, .5 * sp)
        bpy.context.view_layer.update()
        BW.location = p.E.matrix_world @ Vector((-.05, -.42, 1.03))
        k = ease(seg(u, .05, .25))
        q = Vector((-.36, .34, 1.18 + .02 * s))
        FL.location, FL.rotation_euler = q, (.3, .25, 0)
        zi(T, t, z, A.grip(z, q + Vector((.0, .03, -.06)), -.4, 1.), (-.36, -.24, 1.08 - .02 * s, -1., .3), ease(seg(u, .0, .10)), yaw=.42 - .38 * seg(u, .62, .74), pitch=.05, brows=.5, blink=lt - 1.3)
        cam((lerp(-1.0, .25, ease(u)), lerp(-2.2, -1.75, u), lerp(1.55, 1.40, u)), (.05, 1.0, lerp(1.15, 1.20, u)), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_ground(S, T):
    """He said: I shall live on the ground floor! Burghi lies flat on the floor under the bed with a pillow, pats the boards lovingly: nice and low; from above the pilot looks down over the edge."""
    ward(2)
    E, BK = bed(.10, 1.25, -PI / 2 + .1)
    p = abed(E)
    b = I.burghi()
    PW = K.prim("cube", "pw", A.CREAM(), None, loc=(.62, .20, .10), scale=(.26, .20, .07), size=2, bevel=.06)
    l = K.light("AREA", (-.6, -1.6, 1.4), 24, (1, .78, .44), .8, (.1, .4, .3))
    l.visible_glossy = False

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        b.location, b.rotation_euler = (-.42, .22, .34), (-.30, PI / 2 - .12, 0)
        C.act(t, T.amp(t, "B"), look=(-.4, .3 * s), wide=.6, brow=.8, yaw=-.6, tilt=.08 * s, arms=(1.35 + .35 * s, .9), blink=lt - 1.2)
        p.arm(-1, (-.30, -.36, 1.0))
        p.arm(1, (.30, -.36, 1.0))
        p.look(.4, -.8, .1 if .6 < u < .63 else 1, .1)
        p.H.rotation_euler = (.35, 0, .5)
        cam((lerp(1.1, -.1, ease(u)), lerp(-2.1, -1.8, u), lerp(.40, .85, u)), (.08, .5, lerp(.52, .72, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_month(S, T):
    """No, he said: I shall fly in a month! The pilot stands on his bed, arms spread like wings, blanket as a cloak, tilts left and right; Ziad ducks; feathers of the pillow fly."""
    ward(3)
    E, BK = bed(.42, 1.45, -.15)
    p = sick((.42, 1.35, .66), -.15)
    p.z0 = .66
    z = I.ziad((-.72, .85, 0), .35)
    N = 26
    X, Y = np.meshgrid(np.linspace(-1, 1, N), np.linspace(0, 1, 14))
    CK = M.sheet("ck", N, 14, lambda a, c: (0, 0, 0), I.RED(), None)
    FE = [K.prim("uv_sphere", "fe", A.CREAM(), None, scale=(.045, .016, .005), segments=14, ring_count=8) for _ in range(40)]
    q = random.Random(4)
    Q_ = [(q.random(), q.uniform(-1.8, 1.8), q.uniform(-.2, 2.2), q.uniform(2, 5)) for _ in FE]

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        k = ease(seg(u, .14, .34))
        a = .20 * s * k
        p.walk(0, 0)
        p.E.location = (.42, 1.35, .66 + .10 * abs(math.sin(lt * 5)) * k)
        p.E.rotation_euler = (0, a, -.15)
        p.arm(-1, (lerp(-.34, -.66, k), -.10, lerp(1.0, 1.28, k)))
        p.arm(1, (lerp(.34, .66, k), -.10, lerp(1.0, 1.28, k)))
        p.look(-.2, .2, 1, .7 * k)
        M4 = p.E.matrix_basis
        wv = .10 * np.sin(Y * 5 - lt * 8) * Y
        P = np.column_stack([(X * (.17 + .34 * Y)).ravel(), (.16 + .55 * Y * k + wv).ravel(), (1.32 - .75 * Y * (1 - .35 * k)).ravel(), np.ones(N * 14)])
        A.put(CK, (np.array(M4) @ P.T).T[:, :3])
        for o, (p0, x, y, w) in zip(FE, Q_):
            g = (p0 + lt * .16) % 1
            o.location = (x + .15 * math.sin(lt * w + p0 * 9), y, 2.8 - 2.8 * g)
            o.rotation_euler = (math.sin(lt * w), math.cos(lt * w * .8), p0 * 6)
            o.scale = tuple(v * k + 1e-5 for v in (.045, .016, .005))
        d = ease(seg(u, .40, .52))
        s2 = math.sin(lt * 2.0)
        zi(T, t, z, (.42, -.24, lerp(1.20, 1.52, d) + .03 * s2, -1.3, .2), (-.38, -.24, 1.12 - .02 * s2, -1.1, .3), ease(seg(u, .02, .12)), yaw=lerp(.42, .10, seg(u, .70, .80)), pitch=-.12 * (1 - seg(u, .70, .80)), brows=.9, blink=lt - 1.1, tilt=-.12 * d)
        cam((lerp(.9, -.45, ease(u)), lerp(-2.4, -2.0, u), lerp(1.05, 1.35, u)), (-.02, 1.0, lerp(1.45, 1.50, u)), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_doctor(S, T):
    """This man needs another doctor! Burghi with a head mirror and stethoscope listens at the pilot's head, knocks, hears a jet engine; writes on a slate three question marks; shakes himself."""
    ward(4)
    E, BK = bed(.62, 1.30, -.45)
    p = abed(E)
    b = I.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    K.prim("torus", "mi", A.LEATH(), H, loc=(0, .0, .40), rot=(.10, 0, 0), major_radius=.245, minor_radius=.016, major_segments=60)
    MR = K.prim("cylinder", "mi", A.STEEL(), H, loc=(.06, -.25, .46), rot=(PI / 2 - .3, 0, 0), radius=.085, depth=.012, vertices=50)
    ST = [K.tube("st", [(0, 0, 0)] * 5, .012, A.BLACK()) for _ in range(1)]
    DI = K.prim("cylinder", "st", I.GOLD(), None, radius=.045, depth=.02, vertices=40, bevel=.005)

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        k = ease(seg(u, .10, .26)) * (1 - ease(seg(u, .60, .70)))
        sh = seg(u, .66, .72)
        bu(T, t, lt, b, lerp(-.60, -.48, k), .62, .70 - .65 * sh, z=.03, look=(.6 * (1 - sh), .1), wide=.7 + .5 * sh, brow=lerp(-.2, .9, sh), nod=.05, tilt=.10 * k + .14 * s * sh, arms=(1.1 + .5 * sh, lerp(1.4, 1.95, k)), blink=lt - 1.0)
        p.arm(-1, (-.34, -.36, 1.0))
        p.arm(1, (.34, -.36, 1.0))
        p.look(-.6, .1, .1 if .4 < u < .43 else 1, .15 + .3 * sh)
        p.M.scale = (.044, .012, .009)
        bpy.context.view_layer.update()
        h1 = bpy.data.objects["b_hand.1"].matrix_world.translation
        DI.location = h1 + Vector((.05, -.02, .04))
        DI.rotation_euler = (0, PI / 2, 0)
        hd = H.matrix_world @ Vector((.30, -.05, .16))
        A.pts(ST[0], [hd, hd + Vector((.02, -.16, -.22)), (hd + h1) / 2 + Vector((0, -.16, -.26)), h1 + Vector((-.06, -.08, -.06)), DI.location])
        cam((lerp(-1.1, .30, ease(u)), lerp(-1.9, -1.45, u), lerp(1.40, 1.32, u)), (.02, .85, lerp(1.12, 1.18, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim
