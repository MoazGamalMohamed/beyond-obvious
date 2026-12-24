"""FILM 35, scene 10: a tower in a black sea.

Lines: 0 Z then the molten stone reached a second, bigger village | 1 B I see no village. I see a black sea | 2 Z this sea is stone. and the village is under it | 3 B and what is this tower that stands alone? | 4 Z it was the tower of an old church. everything vanished under the lava... except it! | 5 B as if it lifts its hand and says: I am here! | 6 Z and it still stands today, and people visit it | 7 B can I say sorry to them in his place? | 8 Z you can, Burghi"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (4, 4, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_reached)), dict(t0=w(1) - .3, f=live(s_sea)), dict(t0=w(2) - .3, f=live(s_under)), dict(t0=w(3) - .3, f=live(s_alone)),
            dict(t0=w(4) - .3, f=live(s_except)), dict(t0=w(5) - .3, f=live(s_hand)), dict(t0=w(6) - .3, f=live(s_today)), dict(t0=w(7) - .3, f=live(s_sorry)),
            dict(t0=w(8) - .3, f=live(s_can))]


def swell(x, y):
    return .22 * math.sin(.9 * x + .4 * y) + .20 * math.sin(.6 * y - .5 * x) + .10 * math.sin(2.1 * x + 1.3 * y)


def sea(n=1500, skip=None, box_=((-11, 11), (1.6, 26)), s=(.12, .46), k=1.):
    """The black sea of stone; returns the height function."""
    f = lambda x, y: k * swell(x, y)                                          # noqa: E731
    x, y = np.meshgrid(np.linspace(-26, 26, 150), np.linspace(-6, 60, 150))
    z = k * (.22 * np.sin(.9 * x + .4 * y) + .20 * np.sin(.6 * y - .5 * x) + .10 * np.sin(2.1 * x + 1.3 * y)) - .12 + .08 * CO.noise(x * 1.5, y * 1.5, 3)
    K.mesh("sea", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(150, 150), K.pbr("w_ses", (.030, .023, .018), .95, bump=1., bscale=6, col2=(.075, .052, .036), cscale=2))
    M.blocks(f, n, 6, s, box_, skip)
    return f


def fills(k=1.):
    K.light("AREA", (-2.6, -1.4, 2.8), 70 * k, (1, .80, .48), 1.1, (0, 2.4, .9)).visible_glossy = False


def s_reached(S, T):
    """A second, bigger village: evening; roofs in rows, the high tower in the middle, lamps; behind them, over the whole width, a dark hem with a red seam that is a little nearer every time one looks."""
    M.ground("aft35", .75)
    fills()
    q_ = random.Random(3)
    for i, (x, y) in enumerate(((-3.4, 4.4), (-1.1, 4.0), (1.5, 4.3), (3.8, 4.7), (-4.8, 7.0), (-2.4, 6.8), (2.5, 7.0), (5.0, 7.2), (-3.6, 9.6), (3.4, 9.8))):
        M.house((x, y, 0), .92, q_.uniform(-.25, .25), i % 4, .4 + .6 * q_.random())
    E, bl = M.tower((.1, 7.4, 0), .95, .12)                                # noqa: F841
    lv = M.Lava(24, 6, 1.5, 5, 900)
    K.light("AREA", (0, 14, 2.0), 400, (1, .34, .07), 3., (0, 5, 1)).visible_glossy = False

    def anim(t, lt, u):
        lv.set(t, lerp(14.5, 11.6, u), 1.)
        bl.rotation_euler.x = .5 * math.sin(3.4 * t)
        dolly(u, (-1.6, -1.6, 1.5), (.9, -1.0, 3.2), (.0, 6, 1.45), (.1, 8, 1.55), 22, (-.06, .05))
        return {}
    return anim


def s_sea(S, T):
    """I see no village, I see a black sea: Burghi in a paddle boat... in a wash tub with a paddle on waves of stone; paddles; nothing moves; looks over the edge; knocks on the wave: tock."""
    P.air("aft35", .95)
    f = sea(1100, lambda x, y: abs(x) < .75 and y < 3.1)
    fills(1.3)
    tb = K.empty("tub", (0, 2.35, .02))
    V.lathe("tub", [(0, 0), (.40, 0), (.44, .02), (.52, .30), (.54, .31), (.50, .32), (.42, .04), (0, .03)], O.WOOD(1), tb, n=60)
    for z, r in ((.08, .465), (.24, .515)):
        ring(H.COPPER(), tb, (0, 0, z), r, .012)
    b = M.burghi()
    pd = K.empty("pdl", (0, 0, 0))
    cyl(O.WOOD(0), pd, (0, 0, -.1), .018, 1.2)
    ball(O.WOOD(0), pd, (0, 0, -.80), (.085, .02, .17))

    def anim(t, lt, u):
        pa = (u < .52)
        w = math.sin(5 * t) * pa
        k = ease(seg(u, .56, .68))
        tb.rotation_euler = (.03 * w, .06 * w + .14 * k, 0)
        bu(T, t, lt, b, .02 + .10 * k, 2.4, -.10 + .35 * k, z=.10, look=(.3 * math.sin(2 * t) + .5 * k, lerp(.15, -.75, k)), wide=lerp(1.1, 1.4, k), brow=.6 + .3 * k, tilt=.06 * w - .14 * k, nod=.12 * k, arms=(1.6 + .3 * w, 1.6 - .2 * w + .25 * abs(math.sin(13 * t)) * (u > .74)), blink=lt - 1.)
        pd.location, pd.rotation_euler = (.52 + .10 * k, 1.95, .85 + .05 * w), (.35 * w, -.45, 0)
        dolly(u, (-.70, -.65, 1.05), (.35, -.85, 1.15), (.02, 2.4, .80), (.05, 2.4, .85), 22, (-.05, .05))
        return {}
    return anim


def s_under(S, T):
    """This sea is stone, the village is under it: the ground opens like a drawer... a section: above the black blocks, below in the dark tiny roofs, doors, a well, a wooden chair; a light walks through a room and goes out."""
    P.air("mrn35", .55)
    n, m = 200, 60
    a, v = np.meshgrid(np.linspace(-7, 7, n), np.linspace(0, 1, m))
    top = .22 + .10 * np.sin(1.3 * a) + .06 * np.sin(3.1 * a)
    nz = CO.noise(a * 1.3, v * 3, 4)
    K.mesh("cut", np.stack([a, 4.15 + .22 * nz, top * (1 - v) - 3.2 * v], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("w_ctl", (.040, .029, .022), .95, bump=1., bscale=5, col2=(.090, .058, .036), cscale=2.5))
    M.blocks(lambda x, y: .20 + .10 * math.sin(1.3 * x), 260, 6, (.10, .30), ((-6, 6), (3.2, 7)))
    M.blocks(lambda x, y: -1.05 + .10 * math.sin(2 * x), 170, 8, (.10, .26), ((-6, 6), (3.9, 4.1)))
    br = K.pbr("w_cut2", (.20, .090, .034), .95, bump=.8, bscale=8, col2=(.12, .055, .022), cscale=3)
    box(br, None, (0, 3.0, -3.95), (14, 2.6, 2.5), bevel=0)
    for i, x in enumerate((-2.05, -.55, 1.55)):
        M.house((x, 3.45, -2.70), .60, .10 * math.sin(2 * i), i, .02)
    K.tube("wel", [(.62, 2.9, -2.70), (.62, 2.9, -2.40)], .16, K.pbr("w_stn", (.40, .235, .125), .92, bump=.9, bscale=7))
    lp = K.light("POINT", (0, 2.6, -1.9), 10, (1, .60, .22), .1)
    lp.visible_glossy = False
    lb = ball(glow("w_lmb", (1, .52, .12), 3.), None, (0, 2.7, -1.9), .035)
    K.light("AREA", (0, .3, -1.0), 60, (.55, 1, .82), 1.6, (0, 3, -2.2)).visible_glossy = False
    b = M.burghi()

    def anim(t, lt, u):
        x = lerp(-2.6, 2.3, u)
        k = 1 - seg(u, .86, .96)
        lb.location = (x, 2.62, -2.05 + .05 * math.sin(5 * t))
        lp.location, lp.data.energy = (x, 2.45, -1.95), 13 * k
        lb.scale = (.035 * k + 1e-4,) * 3
        bu(T, t, lt, b, .9, 2.75, .2, z=.42, look=(-.3, -.85), wide=1.35, brow=.9, nod=.25, arms=(1.5, 1.5), blink=lt - 1.2)
        k2 = ease(seg(u, .08, .55))
        cam((lerp(.35, -.10, u), lerp(-.9, -.75, k2), lerp(1.10, -1.35, k2)), (lerp(.5, .05, k2), 3, lerp(.75, -1.75, k2)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_alone(S, T):
    """The tower stands alone: from between the blocks: far out, dark against a yellow sky, one tower to the hips in stone; wind; a bird flies once round it; Burghi's hat brim comes in from the side."""
    P.air("aft35", 1.)
    f = sea(1300, lambda x, y: (abs(x - .5) < .9 and 7.6 < y < 9.6) or (x > -.4 and y < 5.0))
    fills()
    K.light("AREA", (5, 14, 4.5), 700, (1, .70, .30), 2., (.3, 9, 1.8)).visible_glossy = False
    E, bl = M.tower((.5, 8.6, -.95), 1.0, .22)
    b = M.burghi()
    cr = M.crow(None, (0, 0, 0), 0, 1.)

    def anim(t, lt, u):
        a = 2.4 * u * PI
        cr[0].location, cr[0].rotation_euler = (.3 + 1.7 * math.cos(a), 9.4 + 1.7 * math.sin(a), 2.2 + .15 * math.sin(3 * t)), (.3 * math.sin(22 * t), .7 * math.sin(16 * t), a + PI)
        bl.rotation_euler.x = .10 * math.sin(2 * t)
        k = ease(seg(u, .10, .40))
        bu(T, t, lt, b, lerp(-1.9, -.85, k), 2.4, PI + .55, z=.05, look=(.2, .3), wide=1.2, brow=.7, nod=-.10, arms=(1.2, 1.2), blink=9)
        dolly(u, (.55, .15, .62), (-.05, -.35, 1.05), (.10, 6, 1.10), (.05, 6, 1.15), 23, (.05, -.04))
        return {}
    return anim


def s_except(S, T):
    """Everything vanished... except it: the film runs back and on again: the black flood comes round the tower from behind, lifts to the first cornice, splits like water at a rock, stops; sparks; the bell gives one stroke."""
    M.ground("aft35", .8)
    fills()
    K.light("AREA", (4.5, 8, 3.5), 420, (1, .52, .16), 2., (.0, 6, 1.6)).visible_glossy = False
    E, bl = M.tower((0, 6.2, 0), 1.0, .22)
    lv = M.Lava(9.5, 9, 1.95, 6, 1100)
    H_ = [M.house((x, y, 0), .8, r, c, .4) for x, y, r, c in ((-2.4, 6.0, .2, 0), (2.5, 6.4, -.2, 1))]
    r = np.random.default_rng(4).random((200, 4))
    D = W.Dots(200, (1, .30, .03), 3., "spk")

    def anim(t, lt, u):
        k = ease(seg(u, .04, .66))
        y = lerp(9.5, 3.4, k)
        lv.set(t, y, 1.3 * (1 - seg(u, .62, .72)))
        for o in lv.B:
            x_, y_ = o.location.x, o.location.y
            if abs(x_) < .86 and abs(y_ - 6.2) < .95:
                s = 1 if x_ > 0 else -1
                o.location.x = s * (.86 + .25 * abs(x_))
                o.location.z += .12
        for i, (e, d) in enumerate(H_):
            q = ease(seg(u, .18 + .06 * i, .50 + .06 * i))
            e.rotation_euler.x = .5 * q
            e.location.z = -2.3 * q
        g = (r[:, 0] + .6 * t) % 1
        D.set(np.stack([5 * (r[:, 1] - .5), y + 1 + 3 * r[:, 2], 1.4 + 2.2 * g], -1), .012 * r[:, 3] * (1 - g))
        b_ = seg(u, .74, 1.)
        bl.rotation_euler.x = .75 * math.sin(9 * b_) * math.exp(-1.5 * b_) * (b_ > 0)
        sx, sz = M.shock(t, .006 * (.1 < u < .7))
        dolly(u, (-1.2 + sx, -1.1, 1.25 + sz), (.55 + sx, -1.5, 2.05), (.0, 6, 1.85), (.0, 6, 2.15), 22, (-.05, .05))
        return {}
    return anim


def s_hand(S, T):
    """It lifts its hand and says: I am here! Burghi before the far tower, one claw straight up: the same line, the same height in the picture; he looks to it, corrects his claw a little; both stand like twins."""
    P.air("aft35", 1.)
    f = sea(1200, lambda x, y: (abs(x - 1.15) < .8 and 7.4 < y < 9.0) or (x > -1.1 and y < 3.4) or (abs(x + .55) < .5 and y < 2.9))
    fills(1.3)
    K.light("AREA", (5, 13, 4.5), 600, (1, .70, .30), 2., (.6, 8, 1.8)).visible_glossy = False
    M.tower((1.15, 8.2, -1.1), .95, .22)
    b = M.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .12, .28))
        q = seg(u, .55, .62) - seg(u, .70, .77)
        bu(T, t, lt, b, -.45, 2.35, lerp(.15, .05, k) + .3 * q, z=.05 + .05 * k, look=(.7 * q, .3 - .1 * q), wide=1.15, brow=.6, nod=-.08, tilt=.04 * math.sin(2 * t), arms=(1.0, lerp(1.1, 3.05, k) - .15 * q), blink=lt - 1.2)
        dolly(u, (.45, -.55, .90), (.0, -1.05, .85), (.05, 3, 1.15), (.10, 3, 1.28), 22, (.05, -.05))
        return {}
    return anim


def s_today(S, T):
    """It still stands today and people visit it: morning light, small green plants between the black stones; three visitors climb over the blocks one behind the other, one with a camera, a child in front; the bell tower with a nest."""
    P.air("mrn35", 1.05)
    f = sea(1200, lambda x, y: abs(x + .5) < 1.0 and 6.6 < y < 8.8)
    fills()
    K.light("AREA", (-4.5, 3, 5), 420, (1, .82, .50), 2., (-.5, 7, 1.6)).visible_glossy = False
    M.tower((-.6, 7.7, -1.75), 1.0, .22)
    r = random.Random(4)
    for i in range(46):
        x, y = r.uniform(-4, 4), r.uniform(1.8, 7)
        z = f(x, y) + .22
        for j in range(6):
            a = 1.05 * j + i
            K.tube("grs", [(x, y, z - .15), (x + .06 * math.cos(a), y + .06 * math.sin(a), z + .06), (x + .13 * math.cos(a), y + .13 * math.sin(a), z + .10)], .010, mat("w_gr%d" % (i % 2), ((.06, .24, .05), (.12, .30, .045))[i % 2], .6), None, [1.4, 1, .2])
    F = [M.boy((0, 0, 0), 0, .60), M.paula((0, 0, 0), 0, .86), M.man((0, 0, 0), 0, .90)]

    def anim(t, lt, u):
        for i, g in enumerate(F):
            q = lerp(-.2, .75, u) + .30 - .22 * i
            x, y = lerp(2.4, .25, q), lerp(2.5, 5.6, q)
            st = 5.5 * t + i
            z = f(x, y) + .30 + .10 * abs(math.sin(st))
            g.R.location, g.R.rotation_euler.z = (x, y, z), PI - .55
            s = math.sin(st)
            g.pose(t, look=(0, .3), nod=-.10, lean=.14, tilt=.07 * s, a=(.46 + .1 * s, -.2, 1.0 + .2 * s), b=(-.46 + .1 * s, -.2, 1.0 - .2 * s), blink=9)
        dolly(u, (-.9, -.6, 1.25), (.25, -.35, 1.75), (.10, 5, 1.10), (-.10, 5, 1.35), 22, (-.05, .05))
        return {}
    return anim


def s_sorry(S, T):
    """Can I say sorry in his place? Burghi before the stone sea, a big bunch of field flowers in the claws, the hat off, lays... holds it out; the voice small; one petal falls."""
    P.air("aft35", .85)
    f = sea(1000, lambda x, y: abs(x) < .7 and y < 3.1)
    fills(1.3)
    b = M.burghi(hat=False)
    h = M.straw(None, 1.15, K.pbr("w_bnd", (.020, .20, .10), .7))
    B_ = K.empty("bqt", (0, 0, 0))
    r = random.Random(4)
    for i in range(17):
        a, d = 2.4 * i, .050 * math.sqrt(i)
        x, y, z = d * math.cos(a), d * math.sin(a), .36 - .35 * d + .03 * r.random()
        K.tube("stm", [(x * .12, y * .12, -.16), (x * .3, y * .3, .06), (x, y, z)], .007, mat("w_stg", (.05, .22, .05), .6), B_)
        c = (U.SAFF(), U.TERRA(), M.CREAM())[i % 3]
        for j in range(6):
            q = 1.05 * j + i
            ball(c, B_, (x + .034 * math.cos(q), y + .034 * math.sin(q), z), (.024, .024, .008))
        ball(U.TERRA() if i % 3 == 0 else U.SAFF(), B_, (x, y, z + .008), .016)
    ring(M.Y_G(), B_, (0, 0, -.02), .032, .014)
    pt = ball(U.SAFF(), None, (0, 0, -9), (.024, .018, .005))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .36))
        bu(T, t, lt, b, 0, 2.3, -.05, z=.05, look=(0, lerp(-.5, .2, k)), wide=.95, brow=.98, nod=.08, tilt=.10 * math.sin(1.5 * t), arms=(1.2, lerp(1.2, 1.85, k)), blink=lt - 1.5)
        B_.location, B_.rotation_euler = (.40, lerp(1.95, 1.66, k), lerp(.72, .92, k)), (lerp(.1, .50, k), -.08, .1 * math.sin(2 * t))
        h.location, h.rotation_euler = (-.48, 1.98, .55), (1.4, 0, -.35)
        q = seg(u, .60, .96)
        pt.location, pt.rotation_euler = (.42 + .12 * math.sin(9 * q), 1.42, 1.15 - .95 * q), (4 * q, 3 * q, 0)
        dolly(u, (-.45, -.55, 1.15), (.10, -.30, 1.10), (.05, 2.2, .88), (.08, 2.2, .95), 22, (-.04, .04))
        return {}
    return anim


def s_can(S, T):
    """You can: the bunch lies on the black stone, very large, in warm last light; behind it out of focus... deep and sharp, the tower; Ziad and Burghi walk off side by side; a small wind moves the petals."""
    P.air("aft35", .95)
    f = sea(1300, lambda x, y: (abs(x - 2.6) < .9 and 8.2 < y < 10.2) or (-1.3 < x < 1 and y < 2.4))
    fills(1.2)
    K.light("AREA", (4, 6, 3), 300, (1, .62, .24), 1.4, (0, 2, .4)).visible_glossy = False
    M.tower((2.6, 9.2, -1.2), .95, .22)
    B_ = K.empty("bqt", (-.18, 1.72, .30))
    B_.rotation_euler = (.25, 1.15, .35)
    FL = []
    for i in range(17):
        a, d = 2.4 * i, .050 * math.sqrt(i)
        x, y, z = d * math.cos(a), d * math.sin(a), .36 - .35 * d
        K.tube("stm", [(x * .12, y * .12, -.16), (x * .3, y * .3, .06), (x, y, z)], .007, mat("w_stg", (.05, .22, .05), .6), B_)
        e = K.empty("flw", (x, y, z), B_)
        for j in range(6):
            q = 1.05 * j + i
            ball((U.SAFF(), U.TERRA(), M.CREAM())[i % 3], e, (.034 * math.cos(q), .034 * math.sin(q), 0), (.024, .024, .008))
        ball(U.TERRA() if i % 3 == 0 else U.SAFF(), e, (0, 0, .008), .016)
        FL.append(e)
    z = M.ziad((.4, 3.6, .15), PI)
    b = M.burghi()

    def anim(t, lt, u):
        for i, e in enumerate(FL):
            e.rotation_euler = (.22 * math.sin(4 * t + i), .22 * math.cos(3.4 * t + i), 0)
        y = lerp(3.4, 5.0, u)
        s = math.sin(6 * t)
        z.location = (.40, y, .12 + .03 * abs(s))
        zi(T, t, z, RL, RR, 1, yaw=.25, tilt=.03 * s, blink=9)
        bu(T, t, lt, b, -.52, y + .1, PI - .1, z=.16 + .04 * abs(s), look=(0, 0), wide=.9, brow=.8, tilt=.05 * s, nod=.05, arms=(1., 1.), blink=9)
        dolly(u, (-.95, .10, .70), (-.45, -.15, .62), (.05, 2.4, .62), (.10, 2.6, .78), 24, (-.04, .04))
        return {}
    return anim
