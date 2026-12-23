"""FILM 10, scene 10: walk-in guests. African animals cross the sea floor on foot; islands have become mountains; a small goat climbs one of them and stays for five million years.

Lines: 0 B Ziad! new guests! without a booking! | 1 Z animals from Africa, walking to Europe | 2 B walking?! on the sea?! | 3 Z on its floor. And the islands became mountains | 4 B and this little one who climbs? where to? | 5 Z this is a strange goat, its name is Myotragus. It went up to an island | 6 B and when does it come back?
7 Z it will not. The sea will return, and its grandchildren stay there for five million years! | 8 B five million?! the longest booking in history! | 9 Z and it became smaller and smaller. The adults are lower than a table! | 10 B because the rooms are narrow! | 11 Z as for the people of the sea... they were not happy
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1008_thirst import WTR, WOOD, seabox
    from f1009_rivers import trees
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "Live Science"), (5, 5, "Bover et al. 2008"), (7, 7, "Bover et al. 2008"), (9, 9, "Köhler & Moyà-Solà 2009")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bell)), dict(t0=w(1) - .3, f=live(s_caravan)), dict(t0=w(2) - .3, f=live(s_under)), dict(t0=w(3) - .3, f=live(s_tower)), dict(t0=w(4) - .3, f=live(s_climb)), dict(t0=w(5) - .3, f=live(s_goat)), dict(t0=w(6) - .3, f=live(s_when)),
            dict(t0=w(7) - .3, f=live(s_stay)), dict(t0=w(8) - .3, f=live(s_book)), dict(t0=w(9) - .3, f=live(s_small)), dict(t0=w(10) - .3, f=live(s_narrow)), dict(t0=w(11) - .3, f=live(s_sad))]


def trot(CM, g, t, a=.5, **kw):
    CM.pose(t, legs=[(a * math.sin(g + p), a * .8 * max(0, math.cos(g + p))) for p in (0, PI, PI, 0)], **kw)


def s_bell(S, T):
    """New guests! Without a booking! On the desk stands the bell; from above comes a trunk and presses it, very gently, one, two, three; he shoots up from behind the desk and looks up, and up."""
    H_.air("copper", tgt=(0, 0, 1.4), sunx=-12, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 51, 130)
    H_.desk((-.45, .0, 0))
    BE = H_.bell(None, (-.10, -.10, .90), 1.7)
    b = H_.burghi()
    E = H_.Elephant((1.75, 1.15, 0), -.95, 1.15)
    BK = K.prim("cube", "bk", K.pbr("bkc", (.70, .12, .03), .6), None, loc=(-.95, -.05, .915), rot=(0, 0, .2), scale=(.20, .14, .025), size=2, bevel=.01)
    per = .55

    def anim(t, lt, u):
        c = (lt / per) % 1
        ds = math.exp(-((c - .3) / .13) ** 2) * (lt < 3 * per)
        bpy.context.view_layer.update()
        p = E.H.matrix_world.inverted() @ Vector((-.10, -.10, 1.20 - .12 * ds))
        E.pose(t, look=(-.5, -.5), wide=.2, blink=lt - 1.2, trunk=((0, -.36, -.08), (0, -.85, -.10), (p.x, p.y - .10, p.z + .55), p), nod=.08, flap=.5)
        k = 1 - math.exp(-7 * max(0, lt - .25)) * math.cos(9 * max(0, lt - .25)) if lt > .25 else 0
        s = T.amp(t, "B")
        place(b, -.70, .62, lerp(-1.4, .10, k), .35)
        C.act(t, s, look=(.7, lerp(0, .9, seg(lt, .9, 1.3))), wide=.9, brow=.9, yaw=.10, nod=-.20 * seg(lt, .9, 1.3), arms=(2.3 + .3 * math.sin(lt * 9), 1.3), blink=lt - 1.7)
        cam((lerp(-1.6, .1, ease(u)), lerp(-3.4, -5.0, u), lerp(1.0, 1.25, u)), (lerp(-.35, .40, u), .2, lerp(1.10, 1.45, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_caravan(S, T):
    """Animals from Africa walk to Europe: a long file against the evening, elephants with red blankets, a camel, small goats that run to keep up, a tortoise of a suitcase on wheels; their shadows are longer than they are."""
    H_.air("dusk", tgt=(0, 0, 1.4), sunx=-3, y=70, z=-4)
    H_.salt(scale=1.5)
    H_.walls(60, 5, 53, 150)
    EL = [H_.Elephant((0, 0, 0), -PI / 2, s, c, tw) for s, c, tw in ((1.15, (.42, .31, .24), True), (.95, (.50, .36, .26), False), (.42, (.46, .30, .20), False))]
    CM = H_.Camel((0, 0, 0), -PI / 2, 1.05)
    GT = [H_.Goat((0, 0, 0), -PI / 2, 1.0, c) for c in ((.52, .27, .10), (.40, .18, .06), (.62, .38, .16))]
    K.light("SUN", (0, 30, 9), 2.0, (1, .60, .26), .03, None).rotation_euler = (-1.2, 0, PI - .2)

    def anim(t, lt, u):
        v = lt * .85
        g = lt * 5.2
        for i, (E, x, y) in enumerate(zip(EL, (1.9, -2.6, -4.6), (.6, 1.0, .2))):
            E.E.location = (x + v, y, 0)
            q = 1 if i < 2 else 1.9
            E.pose(t + i, walk=g * q + i, look=(.1, 0), blink=lt - .8 - .3 * i, flap=.4, nod=.04 * math.sin(g * q), trunk=None if i else ((0, -.36, -.08), (0, -.95, -.3), (0, -1.15, .25), (.0, -.95, .65)))
        CM.E.location = (-.55 + v, .5, .05 * abs(math.sin(g)))
        trot(CM, g, t, .5, look=(.2, 0), mouth=.5, nod=.06 * math.sin(g), yaw=.3 * math.sin(lt))
        for i, G in enumerate(GT):
            G.E.location = (3.6 - .75 * i + v + .2 * math.sin(lt * 1.3 + i), -.75 - .15 * (i % 2), 0)
            G.pose(t + i, walk=g * 2.4 + i, look=(.1, .1), wide=.3, blink=lt - 1. - .2 * i, hop=.05 * abs(math.sin(g * 2.4 + i)), yaw=.5 * math.sin(lt * 1.4 + i))
        cam((v + lerp(3.2, -.6, ease(u)), lerp(-5.2, -7.4, u), lerp(.45, 1.7, u)), (v + lerp(1.5, .0, u), .4, lerp(1.15, 1.25, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_under(S, T):
    """Walking?! On the sea?! He sits on the ground with his guest book; the elephant simply walks over him, four columns to the left and right, a belly like a cloud; his cap turns in the wind of the tail."""
    H_.air("copper", tgt=(0, 0, 1.), sunx=11, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 55, 130)
    E = H_.Elephant((0, 0, 0), 0, 1.85, (.42, .31, .24), True)
    b = H_.burghi()
    CP = bpy.data.objects["cap"]
    b.scale = (.74,) * 3
    import race as R
    DU = R.Dust(26, (1, .92, .76), 4, .22)
    d = T.we(2) - T.w(2) + .3

    def anim(t, lt, u):
        y = lerp(4.6, -2.4, u)
        g = lt * 5.0
        E.E.location = (0, y, 0)
        E.pose(t, walk=g, look=(0, -.8), wide=.4, blink=lt - .7, flap=.6, nod=.05, trunk=((0, -.36, -.08), (0, -.80, .0), (.25, -1.1, .1), (.30, -1.1, .55)))
        near = math.exp(-((y - .3) / 1.6) ** 2)
        place(b, 0, .0, .04 * abs(math.sin(g)), .15 * math.sin(lt * 6))
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 4), .9), wide=1., brow=-.6, nod=-.22, arms=(.7 + .3 * near, .7 + .3 * near), blink=lt - 1.1, shake=.5 * near)
        CP.rotation_euler.z = 9 * seg(lt, d * .5, d)
        DU.move(t, (0, y - .5), (1, 0), .7, 1.4)
        cam((lerp(1.6, -.5, ease(u)), lerp(-4.0, -4.6, u), lerp(.40, .75, u)), (0, .2, lerp(1.25, 1.02, u)), 22, roll=lerp(.08, -.07, u))
        return {}
    return anim


def island(seed=3, H=4.6, R=1.7, z0=0., n=200, size=9.):
    """An island without a sea: a tower of rock, rings of old shores, a green cap."""
    def h(x, y):
        r = math.hypot(x, y) + .28 * K.fbm(x * .9, y * .9, seed, 5)
        z = H * (1 - seg(r, R * .62, R * 1.55) ** .75) if r > R * .62 else H + .12 * K.fbm(x * 1.5, y * 1.5, seed, 4)
        s = .42
        f = z / s - math.floor(z / s)
        if z < H - .15:
            z = z + s * (seg(f, .5, .95) - f) * .75
        return z - .04
    G = K.terrain("isl", TB.painted("ism", .95, .8, 5.), (size, size), n, h)
    TB.paint(G, lambda c, nn: H_.SALT if c.z < .02 else TB.mix(TB.mix((.96, .88, .70), H_.strata(c.z, c.x, c.y, .5), seg(c.z, .2, 1.4)), (.16, .38, .05), seg(c.z, H - .55, H - .20) * seg(nn.z, .5, .8)))
    G.location.z = z0
    return G, h


def s_tower(S, T):
    """The islands became mountains. From the old jetty high up in the air a boat hangs on its rope; palms wave on the top; Ziad below with his head back, the camera climbs from his hat to the green."""
    H_.air("day", tgt=(0, 0, 2), sunx=-13, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(50, 5, 57, 130)
    G, h = island(3, 5.2, 1.7)
    G.location = (.75, 2.6, 0)
    far = [island(s, H, R, n=90) for s, H, R in ((5, 5.0, 1.5), (7, 4.0, 2.0))]
    far[0][0].location, far[1][0].location = (-8.5, 17, 0), (9.5, 20, 0)
    for i, (x, y, s) in enumerate(((.2, .1, .75), (-.55, .35, .9), (.55, .5, .8))):
        TB.palm((.75 + x, 2.6 + y, 5.1), s, None, (.25, -.2, .15)[i], i)
    HU = K.empty("hu", (.15, 2.25, 5.12))
    K.prim("cube", "hu", K.pbr("vhw", (.95, .90, .78), .8), HU, loc=(0, 0, .22), scale=(.26, .22, .22), size=2, bevel=.01)
    K.prim("uv_sphere", "hu", K.pbr("vht1", H_.TURQ, .5), HU, loc=(0, 0, .44), scale=(.22, .20, .14), segments=30, ring_count=16)
    JT = K.empty("jt", (-.95, 1.75, 4.45))                                                  # the jetty
    for i in range(7):
        K.prim("cube", "jt", WOOD(), JT, loc=(-.16 * i + .4, 0, 0), scale=(.07, .22, .02), size=2)
    for x in (-.5, .1):
        K.tube("jt", [(x, -.18, .0), (x + .15, -.12, -.3), (x + .45, .0, -.65)], .025, WOOD(), JT)
    RP = K.tube("jt", [(-.55, 0, 0), (-.60, 0, -.6), (-.62, 0, -1.25)], .012, K.pbr("rpm", (.66, .46, .22), .9), JT)
    BT = K.empty("bt", (-1.55, 1.75, 4.45))
    H_.rowboat((0, 0, -1.30), (1.15, 0, .3), .62, (.80, .16, .03)).parent = BT
    z = H_.ziad((-.95, -.35, 0), -.25)
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        hands(z, HANG, ((.46, -.34, 1.28, .5, .5), (-.44, -.34, 1.22, .5, .5)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.6, lids=0, jaw=T.amp(t, "Z"), yaw=-.15, pitch=-.30 * seg(lt, .2, .8), blink=lt - 1.)
        S3.wear(z)
        BT.rotation_euler = (.10 * math.sin(lt * 1.6), .16 * math.sin(lt * 1.9), 0)
        k = ease(seg(lt, d * .28, d))
        cam((lerp(-2.5, .3, k), lerp(-4.0, -7.6, k), lerp(.6, 4.2, k)), (lerp(-.6, .25, k), 1.2, lerp(1.5, 3.55, k)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def cliff(seed=2, lean=.12):
    """A wall of rock with a zigzag of small ledges; returns (steps)."""
    n, m = 190, 150
    ST = [(-1.2 + .62 * (i % 4 if (i // 4) % 2 == 0 else 3 - i % 4) + .1 * math.sin(i * 3), .35 + .42 * i) for i in range(11)]
    v = []
    for j in range(m):
        z_ = lerp(-.1, 6.0, j / (m - 1))
        for i in range(n):
            x = lerp(-5, 5, i / (n - 1))
            y = 1.1 + .30 * K.fbm(x * .7, z_ * .7, seed, 5) + lean * z_ + .05 * math.sin(z_ * 8 + x)
            for sx, sz in ST:
                g = math.exp(-((x - sx) / .30) ** 4)
                y -= .34 * g * seg(z_, sz - .30, sz - .02) * (z_ < sz)
            v.append((x, y, z_))
    o = K.mesh("clf", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], TB.painted("clm%d" % seed, .95, .9, 5.), None)
    TB.paint(o, lambda c, nn: TB.mix(H_.strata(c.z, c.x, c.y, .42), (.24, .42, .07), seg(nn.z, .45, .75)))
    return [(sx, 1.1 + .30 * K.fbm(sx * .7, sz * .7, seed, 5) + lean * sz - .14, sz) for sx, sz in ST]


def s_climb(S, T):
    """And this little one who climbs? A small goat hops up a sheer wall from ledge to ledge; pebbles fall on the cap below."""
    H_.air("day", tgt=(0, 0, 1.6), sunx=12, y=60, z=-6)
    H_.salt(scale=1.5)
    P = cliff(2)
    G = H_.Goat((0, 0, 0), 0, 1.05)
    b = H_.burghi()
    PB = [(K.prim("ico_sphere", "pb", K.pbr("pbm", (.62, .30, .10), .9, bump=.6, bscale=12), None, subdivisions=2, radius=.035), random.Random(i).uniform(-.25, .25), random.Random(i + 7).random()) for i in range(12)]
    d = T.we(4) - T.w(4) + .3
    per = d / 6.2

    def anim(t, lt, u):
        k = lt / per + .3
        i = min(int(k), len(P) - 2)
        f = seg(k - i, .35, 1.)
        a, c = Vector(P[i]), Vector(P[i + 1])
        p = a.lerp(c, ease(f))
        p.z += .30 * math.sin(PI * f)
        p.y -= .22 * math.sin(PI * f)
        G.E.location = p
        dx = c.x - a.x
        G.E.rotation_euler = (0, 0, (.9 if dx > 0 else -.9) if abs(dx) > .1 else 0)
        G.pose(t, walk=0, look=(0, .5), wide=.4, blink=lt - .9, nod=-.25 * math.sin(PI * f), hop=-.05 * (f < .05))
        for A, q in zip(G.legs, (-1, -1, 1, 1)):
            A.rotation_euler.x = q * .8 * math.sin(PI * f)
        for o, x, s in PB:
            g = ((k - i) - .05) * per + .2 * s
            o.location = (a.x + x, a.y - .30 - .3 * g, max(.03, a.z - 4.9 * g * g)) if g > 0 else (0, 0, -9)
        s = T.amp(t, "B")
        place(b, .95, -.25, .03 * abs(math.sin(lt * 8)), -.75)
        b.rotation_euler.x = -.12
        C.act(t, s, look=(-.4, .9), wide=.7, brow=.6, yaw=-.35, nod=-.28, arms=(1.2, 2.5 + .1 * math.sin(lt * 8)), blink=lt - 1.4)
        cam((lerp(2.6, -.4, ease(u)), lerp(-3.8, -5.0, u), lerp(.45, 1.7, u)), (lerp(.35, .15, u), .5, lerp(1.35, 1.95, u)), 23, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_goat(S, T):
    """Myotragus. Close, on top of the rock with the white world far below: it chews a yellow flower, turns its head to us, and we see that both its eyes look straight forward, as in a person. Ziad's hat comes up over the edge behind it."""
    H_.air("day", tgt=(0, 0, .6), sunx=-11, y=70, z=-14)
    H_.salt((130, 60), -7., 1.5, y0=-8)
    H_.walls(55, 7, 61, 130, z=-7)
    TP = K.terrain("tp", TB.painted("tpm", .95, .8, 6.), (7, 5), 150, lambda x, y: (.03 * K.fbm(x * 2, y * 2, 1, 4)) - 6 * seg(math.hypot(x * .6, y) + .25 * K.fbm(x, y, 3, 4), 1.35, 1.75) ** .6)
    TB.paint(TP, lambda c, nn: TB.mix(H_.strata(c.z, c.x, c.y, .5), (.20, .42, .06), seg(c.z, -.5, -.08)))
    q = random.Random(4)
    for i in range(22):
        x, y = q.uniform(-1.5, 1.6), q.uniform(-.8, .8)
        K.tube("st", [(x, y, 0), (x + .02, y, .08), (x, y, .16)], .008, K.pbr("grs2", (.16, .36, .05), .9), None)
        for k in range(6):
            a = k * PI / 3
            K.prim("ico_sphere", "fl", K.pbr("flw%d" % (i % 2), ((1, .66, .04), (.95, .26, .02))[i % 2], .6, sss=.2), None, loc=(x + .035 * math.cos(a), y + .035 * math.sin(a), .165), scale=(.024, .024, .010), subdivisions=2)
    G = H_.Goat((.30, -.10, 0), .35, 1.75)
    F = K.empty("ff", (0, -.20, -.045), G.H)
    K.tube("ff", [(0, 0, 0), (.05, -.02, .0), (.11, -.02, .02)], .007, K.pbr("grs2", (.16, .36, .05), .9), F)
    FH = K.empty("fh", (.12, -.02, .025), F)
    for k in range(7):
        a = k * 2 * PI / 7
        K.prim("ico_sphere", "fl", K.pbr("flw0", (1, .66, .04), .6, sss=.2), FH, loc=(.026 * math.cos(a), 0, .026 * math.sin(a)), scale=(.018, .008, .018), subdivisions=2)
    z = H_.ziad((-1.0, .95, -1.6), .5)
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .22, d * .36))
        ch = math.sin(lt * 9)
        G.pose(t, look=(.0, .05), wide=.25, blink=lt - d * .45, yaw=lerp(-1.1, -.25, k), nod=.05 + .03 * ch, mouth=.4 + .4 * ch, tilt=.12 * math.sin(lt * 1.7) * k)
        F.rotation_euler = (0, .3 * ch, .15 * ch)
        F.scale = (1 - .5 * u,) * 3
        c = ease(seg(lt, .3, 1.2))
        z.location.z = lerp(-1.75, -.72, c) + .02 * math.sin(lt * 4)
        hands(z, HANG, ((.30, -.42, .92, .1, .1), (-.28, -.42, .92, .1, .1)), 1)
        K.face(z, brows=.7, lids=0, jaw=T.amp(t, "Z"), yaw=.25, pitch=.0, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.5, .75, ease(u)), lerp(-3.4, -2.7, u), lerp(.95, .70, u)), (lerp(-.10, .02, u), 0, lerp(.62, .66, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_when(S, T):
    """And when does it come back? He stands on the last ledge with a room key on a big wooden tag and holds it out; the goat eats the tag."""
    H_.air("copper", tgt=(0, 0, .9), sunx=13, y=70, z=-14)
    H_.salt((130, 60), -7., 1.5, y0=-8)
    H_.walls(55, 7, 63, 130, z=-7)
    TP = K.terrain("tp", TB.painted("tpm", .95, .8, 6.), (8, 6), 150, lambda x, y: (.03 * K.fbm(x * 2, y * 2, 1, 4)) - 6 * seg(math.hypot(x * .55, y) + .25 * K.fbm(x, y, 5, 4), 1.55, 1.95) ** .6)
    TB.paint(TP, lambda c, nn: TB.mix(H_.strata(c.z, c.x, c.y, .5), (.20, .42, .06), seg(c.z, -.5, -.08)))
    trees([(-1.4, .9, 0, .9), (1.7, .7, 0, .7)])
    b = H_.burghi()
    G = H_.Goat((.75, -.10, 0), -1.15, 1.45)
    KY = K.empty("ky", (0, 0, 0))
    TG = K.prim("cylinder", "kt", K.pbr("ktg", (.80, .42, .10), .5, coat=.4, bump=.4, bscale=10), KY, loc=(.15, 0, -.02), rot=(PI / 2, 0, 0), scale=(1, 1.35, 1), radius=.085, depth=.025, vertices=50, bevel=.006)
    K.tube("ky", [(0, 0, .06), (-.02, 0, .0), (0, 0, -.16)], .012, H_.GOLD(), KY)
    K.prim("torus", "ky", H_.GOLD(), KY, loc=(0, 0, .08), rot=(PI / 2, 0, 0), major_radius=.035, minor_radius=.010, major_segments=30)
    CH = [(K.prim("cube", "ch", K.pbr("ktg", (.80, .42, .10), .5, coat=.4, bump=.4, bscale=10), None, size=2, scale=(.012, .006, .010)), random.Random(i).uniform(-1, 1), random.Random(i + 9).random()) for i in range(14)]
    d = T.we(6) - T.w(6) + .5

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, -.62, .10, 0, .65)
        k = seg(lt, d * .42, d * .55)
        C.act(t, s, look=(.7, -.4), wide=.4 + .6 * k, brow=lerp(.6, -.9, k), yaw=.05, nod=.14, arms=(1.0, 1.55), blink=lt - .7)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        KY.location, KY.rotation_euler = (p.x + .03, p.y - .04, p.z - .06), (0, .18 * math.sin(lt * 6), .15)
        ch = math.sin(lt * 15)
        TG.scale = tuple(q * lerp(1, .001, seg(lt, d * .48, d * .95)) for q in (1, 1.35, 1))
        G.pose(t, look=(0, .2), wide=.3, blink=lt - 1.3, nod=lerp(.0, -.16, k) + .05 * ch * k, yaw=-.0, mouth=.2 + .6 * k * (ch > 0))
        G.E.location.x = lerp(.95, .58, ease(k))
        for o, x, a in CH:
            f = (lt * 2 + a) % 1
            o.location = (p.x + .16 + .12 * x * f, p.y - .06, p.z - .06 - .5 * f * f) if k > .5 else (0, 0, -30)
        cam((lerp(1.6, -.3, ease(u)), lerp(-2.9, -3.3, u), lerp(.65, 1.15, u)), (lerp(.05, -.05, u), 0, lerp(.88, .95, u)), 25, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_stay(S, T):
    """It will not come back. In one breath the water climbs round the rock, blue, until only the green cap looks out: an island again; and on it one goat becomes two, five, a dozen; generations jump past under a turning sky."""
    H_.air("day", tgt=(0, 0, 3), sunx=-12, y=70, z=-6, disc=False)
    H_.salt((130, 60), 0, 1.5, y0=-8)
    G, h = island(3, 4.0, 2.3, n=220, size=12)
    o, mv = seabox(-26, 26, -9, 45, 0, 150)
    TB.palm((.7, .7, 3.95), .9, None, .2, 1)
    TB.palm((-1.1, .5, 3.95), .75, None, -.2, 2)
    q = random.Random(8)
    GT = []
    for i in range(13):
        a, r = i * 2.4, .35 + 1.05 * math.sqrt(i / 13)
        x, y = r * math.cos(a), r * math.sin(a) * .75 - .15
        GT.append((H_.Goat((x, y, 3.95 + .03), q.uniform(-1, 1), lerp(1.15, .75, i / 12), ((.52, .27, .10), (.40, .18, .06), (.62, .38, .16))[i % 3]), x, y, h(x, y)))
    SU = K.empty("su", (0, 40, 2))
    K.prim("uv_sphere", "su", K.pbr("snd", (1, .92, .7), .5, emit=(1, .86, .5), es=3.), SU, loc=(-22, 0, 0), radius=2.0, segments=40, ring_count=24)
    K.prim("uv_sphere", "su", K.pbr("mnd", (.95, .95, .85), .8, emit=(.9, .92, .8), es=.8), SU, loc=(22, 0, 0), radius=1.5, segments=40, ring_count=24)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .10, d * .50))
        mv(t, lerp(-.3, 3.30, k), 1.0)
        SU.rotation_euler.y = -lerp(.3, 1, seg(lt, 0, d * .4)) - 7.5 * seg(lt, d * .40, d) ** 1.2
        for i, (g, x, y, z_) in enumerate(GT):
            a = d * (.45 + .038 * i) if i else -1
            v = lt - a
            s = max(.001, 1 - math.exp(-7 * v) * math.cos(12 * v)) if v > 0 else .001
            g.E.scale = (lerp(1.15, .75, i / 12) * s,) * 3
            g.E.location = (x, y, z_)
            g.pose(t + i, look=(.3 * math.sin(lt * 2 + i), .1), wide=.2, blink=(lt * 1.3 + i * .37) % 2.4, hop=.12 * abs(math.sin(lt * 7 + i)) * (v > 0) * (i % 3 == 0), yaw=.5 * math.sin(lt * 1.5 + i), nod=.2 * (i % 4 == 1))
        kk = ease(u)
        cam((lerp(-3.6, .8, kk), lerp(-9.8, -6.4, kk), lerp(1.8, 5.3, kk)), (0, 0, lerp(2.2, 4.0, kk)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_book(S, T):
    """The longest booking in history! His guest book: he turns pages, faster, the book grows under him like a tower, he rides up on it, the pen in his hand smokes."""
    H_.air("copper", tgt=(0, 0, 1.4), sunx=-12, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 65, 130)
    b = H_.burghi()
    PG = [K.prim("cube", "pg", K.pbr("pgs%d" % (i % 2), ((.95, .90, .76), (.88, .80, .62))[i % 2], .9), None, size=2, scale=(.62 + .012 * math.sin(i * 5), .44 + .012 * math.cos(i * 7), .024)) for i in range(34)]
    for i, o in enumerate(PG):
        o.rotation_euler.z = .035 * math.sin(i * 2.3)
    BC = [K.prim("cube", "pc", K.pbr("bkc", (.70, .12, .03), .6), None, size=2, scale=(.68, .50, .02), bevel=.01) for _ in range(2)]
    n = 14
    FP = [K.mesh("fp", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("pgf", (.96, .92, .80), .9), None) for _ in range(9)]
    PN = K.empty("pn", (0, 0, 0))
    K.tube("pn", [(0, 0, 0), (.02, 0, .12), (.06, 0, .30)], .014, H_.GOLD(), PN)
    K.mesh("pn", [(.02, 0, .10), (.12, .0, .22), (.13, 0, .42), (.05, 0, .28)], [(0, 1, 2, 3)], K.pbr("fth", (.80, .30, .04), .9), PN, smooth=False)
    SM = [(K.prim("uv_sphere", "sm", K.pbr("smk", (.62, .56, .46), 1., alpha=.24), None, segments=18, ring_count=12), i / 7) for i in range(7)]
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        k = lerp(3, 34, ease(seg(lt, .1, d * .95)))
        for i, o in enumerate(PG):
            o.location = (0, .1, .04 + .048 * i + .024) if i < k else (0, 0, -9)
        top = .04 + .048 * k
        BC[0].location, BC[1].location = (0, .1, .02), (-1.32, .1, .02)
        for i, o in enumerate(FP):                                                         # turning pages
            f = (lt * 2.2 + i / 9) % 1
            a0 = PI * f
            co = []
            for j in range(n):
                q = j / (n - 1)
                a = a0 + .7 * math.sin(PI * f) * q
                x, z_ = -.62 + 1.15 * q * math.cos(a), top + .02 + 1.15 * q * max(0, math.sin(a)) * .8
                co += (x, -.30, z_, x, .50, z_)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        s = T.amp(t, "B")
        w = math.sin(lt * 23)
        place(b, .22, .15, top + .02 + .02 * abs(w), .10 * math.sin(lt * 5))
        C.act(t, s, look=(-.3, -.4 + .8 * seg(lt, d * .6, d * .7)), wide=.9, brow=.9, yaw=.15 * math.sin(lt * 4), nod=.06, arms=(1.4 + .25 * w, 2.0 + .3 * math.sin(lt * 6)), blink=lt - 1.3)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        PN.location, PN.rotation_euler = (p.x, p.y - .03, p.z - .04), (.1, .3 + .3 * w, 0)
        for o, a in SM:
            f = (lt * .9 + a) % 1
            o.location, o.scale = (p.x + .06 * math.sin(f * 7 + a * 5), p.y - .05, p.z + .1 + .5 * f), (.02 + .07 * f,) * 3
        cam((lerp(-2.0, .4, ease(u)), lerp(-3.9, -4.8, u), lerp(.7, 1.5, u)), (lerp(-.1, .05, u), .1, lerp(1.15, 2.05, ease(u))), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def table(loc=(0, 0, 0), h=.75, w=.72, d=.45):
    E = K.empty("tbl", loc)
    K.prim("cube", "tb", WOOD(), E, loc=(0, 0, h - .03), scale=(w, d, .03), size=2, bevel=.012)
    for x in (-1, 1):
        for y in (-1, 1):
            K.prim("cube", "tb", WOOD(), E, loc=(x * (w - .07), y * (d - .07), (h - .06) / 2), scale=(.035, .035, (h - .06) / 2), size=2)
    return E


def s_small(S, T):
    """Smaller and smaller. Grandmother, mother, daughter: a file of goats like organ pipes walks past a kitchen table; the first has to bow, the next touches it with the horns, the last walks under it with her head up."""
    H_.air("day", tgt=(0, 0, .8), sunx=12, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 67, 130)
    table((.75, .10, 0))
    LM = K.empty("lm", (.95, .05, .75))
    V.lathe("lm", [(0, 0), (.09, .0), (.11, .06), (.07, .14), (.03, .17), (0, .17)], K.pbr("vse", H_.TURQ, .25, coat=1.), LM, n=40)
    for i in range(5):
        K.tube("lm", [(0, 0, .15), (.05 * (i - 2), .0, .28), (.08 * (i - 2), 0, .38)], .006, K.pbr("grs2", (.16, .36, .05), .9), LM)
        K.prim("ico_sphere", "lm", K.pbr("flw0", (1, .66, .04), .6, sss=.2), LM, loc=(.08 * (i - 2), 0, .40), scale=(.035, .035, .03), subdivisions=3)
    z = H_.ziad((-1.35, .85, 0), .55)
    SC = (1.75, 1.42, 1.18, 1.0)
    GT = [H_.Goat((0, 0, 0), -PI / 2, s, c) for s, c in zip(SC, ((.40, .18, .06), (.52, .27, .10), (.46, .22, .08), (.62, .38, .16)))]

    def anim(t, lt, u):
        for i, G in enumerate(GT):
            x = lerp(1.0, 3.2, u) - .95 * i + .05 * i * i
            g = lt * 8.5 / SC[i]
            un = seg(x, -.35, .0) * (1 - seg(x, 1.4, 1.7))
            G.E.location = (x, .05, -.0)
            G.pose(t + i, walk=g + i, look=(.0, .1), wide=.3, blink=lt - .6 - .4 * i, nod=(.75, .55, .25, -.05)[i] * un, yaw=lerp(-.5, 0, un), hop=-(.36, .22, .06, 0)[i] * un * 0 + .015 * abs(math.sin(g)))
            if i < 2:
                G.E.scale = (SC[i], SC[i], SC[i] * lerp(1, (.60, .74)[i], un))
        p = ease(seg(lt, .2, .7))
        hands(z, HANG, ((.44, -.36, lerp(1.0, .92, p), .1, .3), (-.34, -.24, 1.03, .1, .7)), 1)
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.25, pitch=.22, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.6, -4.2, u), lerp(.55, 1.0, u)), (lerp(-.2, .15, u), .1, lerp(.85, .88, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_narrow(S, T):
    """Because the rooms are narrow! He lifts the roof off a tiny hotel; inside, wedged between bed, lamp and bath, lies the goat with a hoof out of the window, and is content."""
    H_.air("dusk", tgt=(0, 0, .8), sunx=-10, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 69, 130)
    HO = K.empty("ho", (.30, .10, 0))
    wl, ed = K.pbr("nwl", (.90, .60, .20), .85, bump=.2, bscale=20), K.pbr("cre", H_.CREAM, .6)
    for x, y, a, b_ in ((-.622, 0, .03, .39), (.622, 0, .03, .39), (0, .42, .652, .031)):
        K.prim("cube", "nr", wl, HO, loc=(x, y, .42), scale=(a, b_, .42), size=2)
    for x, w_ in ((-.50, .12), (.0, .10), (.50, .12)):                                       # the front with two windows
        K.prim("cube", "nr", wl, HO, loc=(x, -.42, .42), scale=(w_, .03, .42), size=2)
    for z_, h in ((.10, .10), (.74, .10)):
        K.prim("cube", "nr", wl, HO, loc=(0, -.423, z_), scale=(.655, .037, h), size=2)
    for x in (-.24, .24):
        for dx in (-.15, .15):
            K.prim("cube", "nr", ed, HO, loc=(x + dx, -.455, .42), scale=(.014, .012, .235), size=2)
        for dz in (-.23, .23):
            K.prim("cube", "nr", ed, HO, loc=(x, -.455, .42 + dz), scale=(.16, .012, .014), size=2)
    K.prim("cube", "nr", K.pbr("nrf", (.45, .16, .05), .7), HO, loc=(0, 0, .01), scale=(.62, .42, .01), size=2)
    RF = K.empty("rf", (.30, .10, .86))
    K.mesh("rf", [(-.74, -.55, 0), (.74, -.55, 0), (.74, .55, 0), (-.74, .55, 0), (-.74, 0, .42), (.74, 0, .42)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)], K.pbr("hsr0", (.55, .14, .04), .8, bump=.6, bscale=16), RF, smooth=False)
    K.prim("cube", "rf", ed, RF, loc=(.42, .1, .36), scale=(.07, .07, .16), size=2, bevel=.01)
    G = H_.Goat((.30, .12, .12), 0, 1.5)
    PW = K.prim("cube", "pw", K.pbr("plw", (.95, .90, .78), .9, bump=.4, bscale=30), None, loc=(-.05, .25, .50), size=2, bevel=.09, scale=(.16, .12, .07))
    K.light("POINT", (.30, -.05, .75), 7, (1, .74, .36), .1)
    b = H_.burghi()

    def anim(t, lt, u):
        k = 1 - math.exp(-5 * max(0, lt - .25)) * math.cos(6 * max(0, lt - .25)) if lt > .25 else 0
        RF.location, RF.rotation_euler = (.30 + .35 * k, .10 + .10 * k, .86 + .75 * k), (0, .55 * k, 0)
        w = math.sin(lt * 2.4)
        G.pose(t, look=(-.2, .5), wide=.1, blink=lt - .9, yaw=-.2 + .15 * w, nod=-.15, tilt=.25 + .1 * w, mouth=.3 + .3 * math.sin(lt * 9))
        G.legs[0].rotation_euler.x = -1.5 + .25 * math.sin(lt * 5)
        G.legs[1].rotation_euler.x = -.3
        s = T.amp(t, "B")
        place(b, -.88, .15, .05 * abs(math.sin(lt * 5)), .55)
        C.act(t, s, look=(.5 * (1 - seg(lt, .9, 1.2)), -.3 * (1 - seg(lt, .9, 1.2))), wide=.4, brow=.9, yaw=.05, nod=.05, arms=(1.1, 2.55), blink=lt - 1.2)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.0, -3.4, u), lerp(1.7, 1.25, u)), (lerp(-.10, .02, u), 0, lerp(.85, .95, u)), 24, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_sad(S, T):
    """As for the people of the sea, they were not happy. The guests' laughter fades; far out, in the last pool, small as a plate under a big red evening, one fin turns in circles."""
    H_.air("dusk", tgt=(0, 0, .5), sunx=5, y=70, z=-6)
    H_.salt(scale=1.5)
    H_.walls(60, 5, 71, 150)
    H_.pool((.2, 1.3, .012), 2.0, (.04, .30, .30), 41)
    F = H_.Fish((0, 0, 0), 0, 1.15, cart=False, case=False)
    F.W.location.z = -20
    for o in F.BW.children:
        if o.name.startswith("fw") or "gls" in " ".join(m.name for m in getattr(o.data, "materials", []) if m):
            o.location.z = -20
    z = H_.ziad((-1.35, -.10, 0), .85)
    RG = [K.prim("torus", "rg", K.pbr("rgw", (.35, .75, .55), .05, coat=1., alpha=.55), None, major_radius=1, minor_radius=.010, major_segments=80) for _ in range(4)]
    d = T.we(11) - T.w(11) + .3

    def anim(t, lt, u):
        a = lt * .75 - 1.2
        x, y = .2 + .75 * math.cos(a), 1.2 + .45 * math.sin(a)
        F.R.location, F.R.rotation_euler.z = (x, y, -.30 + .03 * math.sin(lt * 3)), a + PI
        F.pose(t, look=(0, .3), sad=1., blink=lt - 1.5, up=0)
        for i, o in enumerate(RG):
            f = (lt * .45 + i / 4) % 1
            o.location, o.scale = (x, y, .018), (.25 + .9 * f, (.25 + .9 * f) * .7, 1 - f + .01)
        hands(z, HANG, ((.36, -.16, .98, .1, .8), (-.35, -.18, 1.0, .1, .7)), 1)
        K.face(z, brows=-.5, lids=.25, jaw=T.amp(t, "Z"), yaw=.25, pitch=.22, blink=lt - 1.1)
        S3.wear(z)
        k = ease(u)
        cam((lerp(-1.9, .8, k), lerp(-3.0, -5.0, k), lerp(1.0, 2.0, k)), (lerp(-.5, -.2, k), .6, lerp(1.05, .85, k)), 24, roll=lerp(-.05, .03, u))
        return {}
    return anim
