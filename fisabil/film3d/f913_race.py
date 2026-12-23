"""FILM 9, scene 13: the race. Shortly before noon the ice breaks into plates of amber and turquoise, a light wind comes, and more than sixty stones walk.

Lines: 0 Z December 20, just before noon | (the ice cracks) | 1 Z the ice melted at the edges and broke into big plates | 2 Z a light wind came | 3 B Ziad, Lightning, she, she | 4 B she is moving! | 5 Z Richard to his cousin: this is it! | 6 B four metres a minute, what a speed! | 7 Z more than sixty stones in one day! | 8 B sixty runners, the public has gone mad! | 9 B Lightning from the right, Nancy from the left, a tortoise... no, a stone too! | 10 Z Burghi, did you close your eyes? | 11 B no! I'm crying!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from f911_boring import cousin
    from f912_glass import water
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 0, "PLOS ONE 2014"), (2, 2, "PLOS ONE 2014"), (5, 5, "Scripps, UC San Diego"), (6, 7, "PLOS ONE 2014")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_noon)), dict(t0=T.we(0) + .15, f=live(s_crack)), dict(t0=w(1) - .3, f=live(s_plates)), dict(t0=w(2) - .3, f=live(s_wind)), dict(t0=w(3) - .3, f=live(s_she)), dict(t0=w(4) - .3, f=live(s_moves)), dict(t0=w(5) - .3, f=live(s_this)),
            dict(t0=w(6) - .3, f=live(s_speed)), dict(t0=w(7) - .3, f=live(s_all)), dict(t0=w(8) - .3, f=live(s_mad)), dict(t0=w(9) - .3, f=live(s_tortoise)), dict(t0=w(10) - .3, f=live(s_eyes)), dict(t0=w(11) - .3, f=live(s_cry))]


TINT = ((1, .66, .04), (.30, .88, .78), (.50, .95, .86), (1, .78, .12), (.20, .72, .66))


def sunny(seed=190, z=.04, sunx=6., k=1.):
    """The lake of the great day: orange sky, clear shallow water over the clay."""
    R.lake("noon", seed=seed, sunx=sunx, wet=.6, k=k)
    return water(z, alpha=.62, rough=.05, col=(.02, .30, .28))


class Plates:
    """The ice after the crack: Voronoi plates over a rectangle, amber and turquoise. put(spread 0..1, drift (x, y), t)."""

    def __init__(self, nx=9, ny=7, size=(9., 7.), at=(0, 1.5), z=.045, seed=1, h=.022, hole=None, a=.60):
        q = random.Random(seed)
        dx, dy = size[0] / nx, size[1] / ny
        P = np.array([((i - (nx - 1) / 2 + q.uniform(-.36, .36)) * dx, (j - (ny - 1) / 2 + q.uniform(-.36, .36)) * dy) for j in range(ny) for i in range(nx)])
        self.L, self.at, self.z = [], at, z
        X, Y = size[0] / 2, size[1] / 2
        for k, c in enumerate(P):
            poly = [np.array(p) for p in ((-X, -Y), (X, -Y), (X, Y), (-X, Y))]
            for j, o in enumerate(P):
                if j == k or np.hypot(*(o - c)) > 3 * max(dx, dy):
                    continue
                m, d, out = (c + o) / 2, o - c, []
                for a_, b_ in zip(poly, poly[1:] + poly[:1]):
                    sa, sb = np.dot(a_ - m, d), np.dot(b_ - m, d)
                    if sa <= 0:
                        out.append(a_)
                    if sa * sb < 0:
                        out.append(a_ + (b_ - a_) * sa / (sa - sb))
                poly = out
                if len(poly) < 3:
                    break
            if len(poly) < 3 or (hole and math.hypot(at[0] + c[0] - hole[0], at[1] + c[1] - hole[1]) < hole[2]):
                continue
            n = len(poly)
            T_ = TINT[q.randrange(5)]
            mt = K.pbr("pl%.2f%.2f" % (T_[0], a), T_, .06, coat=1., alpha=a, emit=T_, es=.10)
            E = K.empty("pl", (0, 0, 0))
            v = [((p[0] - c[0]) * s, (p[1] - c[1]) * s, z_) for z_, s in ((0, .985), (h, .985)) for p in poly]
            K.mesh("pl", v, [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mt, E, smooth=False)
            self.L.append((E, c, q.uniform(-1, 1), q.uniform(.6, 1.3), q.uniform(0, 6)))

    def put(self, spread=0., drift=(0, 0), t=0., turn=.25):
        for E, c, r, v, a in self.L:
            s = 1 + .34 * spread
            E.location = (self.at[0] + c[0] * s + drift[0] * v, self.at[1] + c[1] * s + drift[1] * v, self.z + .004 * math.sin(t * 1.8 + a) * spread)
            E.scale = (1 - .16 * spread,) * 2 + (1,)
            E.rotation_euler = (.012 * spread * math.sin(t * 1.5 + a), .012 * spread * math.cos(t * 1.3 + a), r * turn * spread)


def bigpane(seed=3, s=1.6, at=(0, 0)):
    """The one that pushes: a wide amber and turquoise pane whose edge lies on the stone, with splinters piled on its lip."""
    E = K.empty("bp", (*at, .045))
    q = random.Random(seed)
    n = 17
    P = [(-s + s * q.uniform(.90, 1.08) * math.cos(2 * PI * i / n) * (1 if math.cos(2 * PI * i / n) < .8 else .93), 1.25 * s * q.uniform(.88, 1.1) * math.sin(2 * PI * i / n)) for i in range(n)]
    m = K.pbr("bpn", (.34, .90, .80), .05, coat=1., alpha=.62, emit=(.30, .80, .70), es=.12)
    v = [(x, y, z_) for z_ in (0, .024) for x, y in P]
    K.mesh("bp", v, [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, E, smooth=False)
    ma = K.pbr("bpa", (.98, .72, .32), .05, coat=1., alpha=.7, emit=(1, .6, .2), es=.15)
    for i in range(16):
        y = q.uniform(-.55, .55) * s * .55
        o = K.prim("cone", "bs", ma if i % 2 else m, E, loc=(-.05 - .10 * q.random() - .10 * abs(y), y, .05 + .05 * q.random()), rot=(q.uniform(-.7, .7), q.uniform(.5, 1.3), q.uniform(-.6, .6)), scale=(1, .12, 1), radius1=q.uniform(.06, .12), radius2=.02, depth=q.uniform(.12, .26), vertices=5)
        o.data.shade_flat() if hasattr(o.data, "shade_flat") else None
    return E


def s_noon(S, T):
    """The twentieth of December, just before noon. The sun climbs over the ice; the shadow of the stone is the hand of a clock drawn on the lake, and it creeps to the twelve."""
    R.lake("noon", seed=191, sunx=8)
    o, mv = water(.03, rough=.08, col=(.10, .42, .38))
    ST = R.bolt(.36)
    ST.location, ST.rotation_euler.z = (0, .2, 0), -.1
    ink = K.pbr("hrs", (.40, .10, .02), .5)
    for i in range(12):
        a = PI / 2 - i * PI / 6
        r = 1.55
        K.prim("cube", "hr", ink, None, loc=(r * math.cos(a), .2 + r * math.sin(a), .036), rot=(0, 0, a), scale=(.16 if i % 3 == 0 else .09, .028 if i % 3 == 0 else .016, .003), size=2)
    K.prim("torus", "hr", ink, None, loc=(0, .2, .036), scale=(1, 1, .1), major_radius=1.80, minor_radius=.014, major_segments=120)
    HA = K.empty("ha", (0, .2, .040))
    K.mesh("ha", [(.0, -.10, 0), (1.05, -.035, 0), (1.05, -.09, 0), (1.32, 0, 0), (1.05, .09, 0), (1.05, .035, 0), (0, .10, 0)], [(0, 1, 2, 3, 4, 5, 6)], K.pbr("had", (.05, .10, .09), .7), HA, smooth=False)
    SU = K.prim("uv_sphere", "su", K.pbr("sun", (1, .8, .3), .5, emit=(1, .72, .22), es=6.), None, loc=(0, 30, 2), radius=1.6, segments=50, ring_count=30)
    z = R.ziad((-1.55, 1.5, 0), .30)
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, 0)
        k = ease(seg(lt, .1, T.we(0) + .1))
        HA.rotation_euler.z = -PI / 2 + lerp(-1.05, .0, k)
        SU.location = (lerp(-11, -2.4, k), 34, lerp(4.0, 11.2, k))
        hands(z, HANG, ((.40, -.40, 1.12, .1, .9), (-.42, -.30, 1.05, .0, 1.)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.5, lids=.15, jaw=T.amp(t, "Z"), yaw=.1, blink=lt - 1.6)
        S3.wear(z)
        place(b, 1.35, 1.5, 0, -.25)
        C.act(t, 0, look=(-.4, -.6), wide=.8, brow=.7, yaw=-.1, nod=.12, arms=(1.2 + .2 * math.sin(lt * 4), 1.2), blink=lt - 1.)
        cam((lerp(1.0, -.2, ease(u)), lerp(-2.6, -3.9, u), lerp(2.1, 1.7, u)), (0, lerp(.4, .7, u), lerp(.25, .75, ease(u))), 24, roll=lerp(.06, -.03, u))
        return {}
    return anim


def s_crack(S, T):
    """POP. Pop. Pop pop. A golden crack runs through the whole lake to the horizon, throws branches, and every branch throws splinters up like a string of fireworks."""
    R.lake("noon", seed=192, sunx=7)
    o, mv = water(.03, rough=.07, col=(.12, .46, .42))
    q = random.Random(6)
    m = K.pbr("ckw", (.88, 1, .90), .5, emit=(.8, 1, .88), es=.5)
    mg = K.pbr("ckg", (1, .84, .48), .4, emit=(1, .70, .26), es=2.2)
    SG = []

    def run(p, an, n, w, k0, k1, lv):
        for i in range(n):
            an_ = an + q.uniform(-.55, .55)
            L_ = q.uniform(.22, .5) * (1 + p[1] * .12)
            c = (p[0] + L_ * math.cos(an_), p[1] + L_ * math.sin(an_))
            k = lerp(k0, k1, i / n)
            SG.append((K.tube("ck", [(*p, .036), (*c, .036)], w * (1 + max(0, p[1]) * .10), m), K.tube("ck", [(*p, .040), (*c, .040)], w * .45 * (1 + max(0, p[1]) * .10), mg), k, c))
            if lv and q.random() < .62:
                run(c, an + q.choice((-1, 1)) * q.uniform(.6, 1.2), q.randrange(3, 8), w * .7, k, k + .22, lv - 1)
            p = c
    run((.15, -2.4), 1.62, 26, .016, 0, .75, 2)
    PK = SG[::3][:44]
    N_ = 7
    SP = [[K.prim("cone", "sp", K.pbr("spl%d" % (i % 2), TINT[i % 2], .1, coat=1., emit=TINT[i % 2], es=.5), None, loc=(0, 0, -9), scale=(1, .2, 1), radius1=q.uniform(.02, .05), radius2=.004, depth=q.uniform(.08, .16), vertices=4) for i in range(N_)] for _ in PK]
    V_ = [[(q.uniform(-.7, .7), q.uniform(-.5, .5), q.uniform(1.2, 2.6), q.uniform(-9, 9)) for _ in range(N_)] for _ in PK]
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, 0)
        k = seg(lt, .25, 2.9)
        for a, g, s, c in SG:
            a.hide_render = s > k
            g.hide_render = not (s <= k < s + .16)
        for (a, g, s, c), O, Q in zip(PK, SP, V_):
            v = lt - (.25 + s * 2.65)
            for o_, (vx, vy, vz, w) in zip(O, Q):
                z_ = vz * v - 4.4 * v * v
                on = v > 0 and z_ > -.05
                o_.location = (c[0] + vx * v, c[1] + vy * v, z_ + .05) if on else (0, 0, -9)
                o_.rotation_euler = (w * v, w * .7 * v, 0)
        n = int(k * 5.99)
        place(b, .95, .55, .16 * abs(math.sin(k * 5 * PI)), -.35)
        C.act(t, 0, look=(-.5, .4 - .8 * abs(math.sin(k * 5 * PI))), wide=1., brow=1., yaw=(-.5, .3, -.4, .5, -.2, .1)[n], nod=.05, arms=(2.3, 2.3), blink=9)
        sh = .012 * math.sin(lt * 47) * (0 < k < 1)
        cam((lerp(-.9, .4, ease(u)) + sh, lerp(-3.3, -4.3, u), lerp(.75, 2.5, ease(u)) + sh), (lerp(.2, .35, u), lerp(.8, 1.8, u), lerp(.62, .35, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_plates(S, T):
    """The ice has melted at the edges and broken into big plates. From above, like the window of a church... no: like a stained lamp. Plates of amber and turquoise turn slowly past each other, two small figures stand between them."""
    o, mv = sunny(193)
    PL = Plates(12, 10, (17, 14), (0, 2.6), seed=4, hole=(0, .3, 1.0), a=.72)
    z = R.ziad((-.42, .35, 0), .2)
    b = R.burghi()
    q = random.Random(2)
    for i in range(12):
        s = R.stone(q.uniform(.18, .30), seed=90 + i % 4, name="m%d" % (i % 4))
        s.location, s.rotation_euler.z = (q.uniform(-6, 6), q.uniform(-1.5, 8), 0), q.uniform(-.5, .5)
    K.light("AREA", (4, 6, 6), 900, (1, .66, .26), 3., (-.7, .5, 0)).visible_glossy = False

    def anim(t, lt, u):
        mv(t, .8)
        PL.put(ease(seg(lt, 0, 3.2)), (.25 * u, .1 * u), t, .30)
        hands(z, HANG, ((.46, -.28, 1.25, .2, .9), (-.46, -.28, 1.25, .2, .9)), ease(seg(lt, .3, 1.)))
        K.face(z, brows=.8, lids=.1, jaw=T.amp(t, "Z"), yaw=.2, pitch=-.15, blink=lt - 1.9)
        S3.wear(z)
        place(b, .45, .30, 0, -.2 + .5 * math.sin(lt * 1.2))
        C.act(t, 0, look=(.6 * math.sin(lt * 1.6), -.5), wide=1., brow=1., yaw=.4 * math.sin(lt * 1.2), nod=.15, arms=(1.7, 1.7), blink=lt - 1.2)
        cam((lerp(2.6, -.6, ease(u)), lerp(-4.4, -5.6, u), lerp(5.4, 3.4, ease(u))), (0, lerp(1.2, .9, u), lerp(.15, .62, u)), 25, roll=lerp(.12, -.04, u))
        return {}
    return anim


def s_wind(S, T):
    """And a light wind came. The race flag hangs like washing; a feather goes by, the cloth breathes in, the whirligig of the station begins to turn, the plates start to slide."""
    o, mv = sunny(194)
    PL = Plates(8, 7, (12, 9), (0, 3.4), seed=7, a=.66)
    FL = R.Flag((.62, .25, 0), 1.75, 1.35)
    q = random.Random(4)
    PW = []
    for i, x in enumerate((-1.25, -.72, -.22)):                                          # paper windmills on sticks, planted by Burghi
        y = .15 + .25 * (i % 2)
        K.tube("pw", [(x, y, 0), (x, y, .85 + .12 * i)], .014, K.pbr("dwd", (.42, .17, .05), .45, coat=.4))
        E = K.empty("pw", (x, y - .05, .85 + .12 * i))
        for j in range(4):
            g = K.empty("pw", (0, 0, 0), E)
            g.rotation_euler.y = j * PI / 2
            K.mesh("pw", [(0, 0, 0), (.24, -.03, .0), (.22, .03, .17), (.02, .02, .14)], [(0, 1, 2, 3)], K.pbr("pw%d" % (j % 2), (R.RED, R.YEL)[j % 2] if i != 1 else ((.02, .40, .30), (1, .62, .10))[j % 2], .6), g, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .006
        K.prim("uv_sphere", "pw", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, -.04, 0), radius=.028, segments=16, ring_count=10)
        PW.append(E)
    FE = K.empty("fe", (0, 0, 0))
    K.mesh("fe", [(0, 0, 0), (.06, 0, .05), (.20, 0, .07), (.34, 0, .02), (.20, 0, -.05), (.06, 0, -.04)], [(0, 1, 2, 3, 4, 5)], K.pbr("fth", (1, .84, .56), .7), FE, smooth=False)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .35, 1.5))
        mv(t, .5 + .8 * k)
        PL.put(1., (.9 * k * lt * .4, 0), t)
        FL.move(t, lerp(.12, 1.05, k))
        FL.E.scale = (lerp(.35, 1, k), 1, 1)
        for i, E in enumerate(PW):
            v = max(0, lt - .35 - .12 * i)
            E.rotation_euler.y = 5.5 * v * min(1, v) + i
        FE.location = (lerp(-2.4, 2.6, seg(lt, .1, 2.4)), -.35, 1.05 + .22 * math.sin(lt * 3))
        FE.rotation_euler = (.5 * math.sin(lt * 4), .5 * math.sin(lt * 3), .3)
        place(b, 1.45, .05, 0, -.35)
        b.rotation_euler.y = .05 * k * math.sin(lt * 4)
        C.act(t, 0, look=(lerp(-.7, .7, seg(lt, .6, 2.)), .4), wide=.8, brow=.6, yaw=lerp(-.35, .35, seg(lt, .6, 2.)), nod=-.08, arms=(1.0, .7), blink=lt - 1.7)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.2, -3.7, u), lerp(.5, 1.1, u)), (lerp(-.1, .15, u), .2, lerp(.95, 1.0, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_she(S, T):
    """Ziad... Lightning... she... she... In front, big, the stone, with the lip of a pane at its back. Behind it Burghi's jaw falls; he pulls at Ziad's sleeve without taking his eyes off."""
    o, mv = sunny(195)
    PL = Plates(8, 6, (12, 8), (0, 4.4), seed=9, a=.66)
    PL.put(1.)
    ST = R.bolt(.34)
    BP = bigpane(3, 1.1)
    z = R.ziad((.98, .95, 0), -.35)
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, .8)
        x = lerp(-.62, -.50, seg(lt, .5, 3.4)) + .008 * math.sin(lt * 22) * (lt > .5)
        ST.location, ST.rotation_euler = (x, -.75, 0), (0, 0, -.25)
        BP.location = (x - .24, -.75, .045)
        place(b, .30, .55, 0, -.42)
        C.act(t, T.amp(t, "B"), look=(-.55, -.65), wide=1., brow=.9, yaw=-.15, nod=.10, arms=(.5, 1.75 + .25 * math.sin(lt * 14)), blink=lt - 9)
        hands(z, HANG, ((.30, -.28, 1.05, .2, .6), (-.36, -.34, 1.08 + .03 * math.sin(lt * 14), .1, .6)), ease(seg(lt, .2, .5)))
        K.face(z, brows=lerp(.2, 1., seg(lt, .9, 1.4)), lids=.05, jaw=.25 * seg(lt, 1., 1.6), yaw=lerp(-.55, -.35, u), pitch=.12, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.5, -.5, ease(u)), lerp(-3.4, -3.1, u), lerp(.45, .75, u)), (lerp(.05, .15, u), .1, lerp(.74, .80, u)), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_moves(S, T):
    """She's moving! She's moving! Low beside the stone, the camera walks with it: the pane pushes, the splinters pile up, the clay folds into two small walls, behind her the track grows. Burghi runs round her on one wheel."""
    o, mv = sunny(196, sunx=5)
    PL = Plates(8, 6, (12, 8), (0, 4.6), seed=11, a=.66)
    TR = R.Track(lambda u: (-2.2 + 3.6 * u, -.10 + .06 * math.sin(u * 5)), .19, 110)
    ST = R.bolt(.36)
    BP = bigpane(5, 1.2)
    b = R.burghi()
    DR = W.Dots(60, (.62, .95, .86), .5, "dr")
    A0 = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        mv(t, 1.)
        k = lerp(.42, .72, u)
        PL.put(1., (.35 * lt, 0), t)
        TR.cut(k)
        x, y = TR.path(k)
        ST.location, ST.rotation_euler = (x, y, .006 * abs(math.sin(lt * 19))), (0, .015 * math.sin(lt * 17), .10 * math.sin(lt * .8) - .2)
        BP.location = (x - .26, y + .02, .045)
        a = A0
        s = (a[:, 0] + lt * 1.6) % 1
        DR.set(np.stack([x + .24 + .30 * s, y + (a[:, 1] - .5) * .6, .05 + .7 * s * (1 - s) * a[:, 2]], 1), .006 + .010 * a[:, 3])
        an = .4 + lt * 2.0
        place(b, x + .15 + 1.0 * math.cos(an), .65 + .30 * math.sin(an), .10 * abs(math.sin(lt * 8)), .9 * math.sin(an))
        C.act(t, T.amp(t, "B"), look=(-.5 * math.cos(an), -.5), wide=1., brow=1., yaw=-.4 * math.cos(an), nod=.08, arms=(2.6 + .3 * math.sin(lt * 12), 2.6 - .3 * math.sin(lt * 12)), blink=lt - 1.4)
        cam((x + lerp(1.5, .2, ease(u)), lerp(-2.7, -3.3, u), lerp(.28, .95, u)), (x + lerp(.0, .10, u), .1, lerp(.62, .66, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_this(S, T):
    """And Richard told his cousin: this is it! Two men who have eaten sandwiches for two years: one drops his sandwich, the other grips the camera; between them, quite calmly, goes a stone."""
    o, mv = sunny(197, sunx=-5)
    PL = Plates(8, 6, (12, 8), (0, 4.6), seed=13, a=.66)
    a, b_ = cousin((.10, .34, .28), (.74, .50, .22), (.72, .44, .26), True), cousin((.78, .34, .05), (.30, .30, .12), (.66, .38, .22))
    a[0].location, b_[0].location = (-.72, .30, 0), (.80, .40, 0)
    ST = R.stone(.30, seed=45, name="rk")
    BP = bigpane(7, 1.0)
    SW = K.empty("sw", (0, 0, 0))
    for i, c in enumerate(((.92, .62, .26), (.20, .46, .05), (.80, .10, .02), (.92, .62, .26))):
        K.prim("cylinder", "sw", K.pbr("sw%d" % i, c, .7), SW, loc=(0, 0, .030 * i), radius=.095 - .006 * (i % 3 == 0), depth=.030, vertices=3, bevel=.006)
    CA = K.empty("cm", (0, 0, 0))
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.prim("cube", "cm", bk, CA, scale=(.10, .05, .065), size=2, bevel=.014)
    K.prim("cylinder", "cm", bk, CA, loc=(0, -.08, 0), rot=(PI / 2, 0, 0), radius=.05, depth=.09, vertices=36, bevel=.008)
    K.prim("cylinder", "cm", K.pbr("lns", (.02, .30, .26), .05, coat=1.), CA, loc=(0, -.128, 0), rot=(PI / 2, 0, 0), radius=.038, depth=.006, vertices=36)
    RP = [K.prim("torus", "rp", K.pbr("rng", (1, .74, .30), .6, alpha=.5, emit=(1, .6, .2), es=.4), None, major_radius=1, minor_radius=.03, major_segments=50) for _ in range(2)]

    def anim(t, lt, u):
        mv(t, .8)
        PL.put(1., (-.3 * lt, 0), t)
        x = lerp(-.35, .35, u)
        ST.location, ST.rotation_euler.z = (x, -.50, 0), .2 * u
        BP.location = (x - .22, -.48, .045)
        w = seg(lt, .7, 1.0)
        for (G, H, A), s in ((a, 1), (b_, -1)):
            G.rotation_euler.z = s * .32
            G.location.z = .10 * abs(math.sin(lt * 8)) * seg(lt, 1.1, 1.3)
            H.rotation_euler = (.24 * (1 - w) + .10, 0, s * .15)
        a[2][0].rotation_euler = (lerp(-.4, -1.45, ease(w)) + .10 * math.sin(lt * 11) * w, 0, 0)
        a[2][1].rotation_euler = (lerp(-.9, -2.7, ease(w)), 0, 0)
        for A in b_[2]:
            A.rotation_euler.x = -1.35
        bpy.context.view_layer.update()
        hb = b_[0].matrix_world @ Vector((0, -.48, 1.06))
        CA.location, CA.rotation_euler = hb, (.30, 0, -.32)
        ha = a[0].matrix_world @ Vector((.24, -.36, 1.02))
        v = max(0, lt - .85)
        zz = max(.05, 1.0 - 4.6 * v * v)
        SW.location = (ha.x + .10 * min(v, .5), -.18, zz)
        SW.rotation_euler = (4 * min(v, .46), 2 * min(v, .46), .3)
        for i, r in enumerate(RP):
            f = max(0, v - .46 - .22 * i)
            r.location, r.scale = (SW.location.x, -.18, .05 if f > 0 else -9), (.10 + .8 * f, .10 + .8 * f, .2)
        cam((lerp(-1.3, .4, ease(u)), lerp(-3.2, -3.8, u), lerp(.45, 1.15, u)), (lerp(-.05, .05, u), .1, lerp(.86, .92, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_speed(S, T):
    """Four metres a minute, what a speed! Burghi as a traffic policeman with a radar gun; on his board a big 4; the stone goes by; a duckling with a bow overtakes it on foot."""
    o, mv = sunny(198)
    PL = Plates(8, 6, (12, 8), (0, 4.8), seed=15, a=.66)
    ST = R.bolt(.34)
    BP = bigpane(9, 1.0)
    b = R.burghi()
    BD = K.empty("bd", (1.25, .75, 0))                                                    # the speed board
    for x in (-.42, .42):
        K.tube("bd", [(x, 0, 0), (x, 0, 1.0)], .025, K.pbr("5s", (.75, .78, .80), .15, 1.), BD)
    K.prim("cube", "bd", K.pbr("bdb", (.015, .05, .045), .4, coat=.6), BD, loc=(0, 0, 1.32), scale=(.64, .05, .42), size=2, bevel=.04)
    K.prim("cube", "bd", K.pbr("cnt", (1, .52, .02), .3, coat=.6, emit=(1, .35, .01), es=.4), BD, loc=(0, .012, 1.32), scale=(.67, .045, .45), size=2, bevel=.04)
    N4 = V.digits(R.ar(4), K.pbr("led", (1, .60, .08), .4, emit=(1, .42, .03), es=1.6), 1.25, .02, .004, BD, (0, -.07, 1.02))
    LP = [K.prim("uv_sphere", "bl", K.pbr("blp", (1, .30, .01), .3, coat=.8, emit=(1, .25, .0), es=.35), BD, loc=(s * .56, 0, 1.84), radius=.07, segments=24, ring_count=16) for s in (-1, 1)]
    GN = K.empty("gn", (0, 0, 0))
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.prim("cylinder", "gn", K.pbr("5s", (.75, .78, .80), .15, 1.), GN, loc=(.05, 0, 0), rot=(0, PI / 2, 0), radius=.075, depth=.24, vertices=36, bevel=.01)
    K.prim("cylinder", "gn", K.pbr("led", (1, .60, .08), .4, emit=(1, .42, .03), es=1.6), GN, loc=(.175, 0, 0), rot=(0, PI / 2, 0), radius=.058, depth=.01, vertices=36)
    K.prim("cube", "gn", bk, GN, loc=(-.02, 0, -.12), scale=(.03, .025, .09), size=2, bevel=.01)
    WV = [K.prim("torus", "wv", K.pbr("rng", (1, .74, .30), .6, alpha=.5, emit=(1, .6, .2), es=.4), None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.05, major_segments=50) for _ in range(4)]
    DK = K.empty("dk", (0, 0, 0))
    dy = K.pbr("dky", (1, .62, .03), .5)
    K.prim("uv_sphere", "dk", dy, DK, loc=(0, 0, .16), scale=(.12, .10, .10), segments=36, ring_count=22)
    K.prim("uv_sphere", "dk", dy, DK, loc=(.07, 0, .30), radius=.080, segments=30, ring_count=20)
    K.prim("cone", "dk", K.pbr("crt", (1, .38, .02), .5), DK, loc=(.16, 0, .29), rot=(0, PI / 2, 0), scale=(.6, 1, 1), radius1=.035, radius2=.012, depth=.07, vertices=20)
    for s in (-1, 1):
        K.prim("uv_sphere", "dk", bk, DK, loc=(.125, s * .045, .325), radius=.013, segments=12, ring_count=8)
    FT = [K.prim("uv_sphere", "dk", K.pbr("crt", (1, .38, .02), .5), DK, loc=(0, s * .05, .03), scale=(.05, .03, .012), segments=16, ring_count=10) for s in (-1, 1)]

    def anim(t, lt, u):
        mv(t, .8)
        PL.put(1., (.2 * lt, 0), t)
        x = lerp(-.35, -.10, u)
        ST.location, ST.rotation_euler.z = (x, -.55, 0), -.15
        BP.location = (x - .25, -.55, .045)
        place(b, -1.10, .35, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.6, -.4), wide=.7, brow=.5, yaw=.2, nod=.05, arms=(1.2 + .5 * abs(math.sin(lt * 6)), 1.50), blink=lt - 1.1)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        GN.location, GN.rotation_euler = h + Vector((.10, -.03, .08)), (0, .55, -.65)
        d = GN.rotation_euler.to_matrix() @ Vector((1, 0, 0))
        for i, r in enumerate(WV):
            f = (lt * 1.6 + i / 4) % 1
            r.location = GN.location + d * (.2 + .7 * f)
            r.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            r.scale = (.03 + .16 * f, .03 + .16 * f, .3 * (1 - f) + .01)
        s = 1 + .10 * math.exp(-5 * (lt % .8))
        N4.scale = (s, s, s)
        for i, o_ in enumerate(LP):
            o_.scale = (1.25 if int(lt * 4) % 2 == i else .8,) * 3
        xd = lerp(-1.9, 1.7, u)
        DK.location, DK.rotation_euler = (xd, -1.05, .035 * abs(math.sin(lt * 9))), (.14 * math.sin(lt * 9), 0, 0)
        for s_, f in zip((-1, 1), FT):
            f.location.z = .03 + .04 * max(0, s_ * math.sin(lt * 9))
        cam((lerp(1.5, .1, ease(u)), lerp(-3.4, -4.0, u), lerp(.45, 1.15, u)), (lerp(.15, .05, u), .0, lerp(.90, .94, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_all(S, T):
    """She is not alone: more than sixty stones on one day! The camera rises: the whole lake moves, sixty stones in one direction like a flock, each with its line behind it."""
    o, mv = sunny(199, k=1.05)
    PL = Plates(13, 10, (24, 20), (0, 7), seed=17, a=.50)
    q = random.Random(12)
    L = []
    for j in range(8):
        for i in range(8):
            x, y = -7.8 + 2.0 * i + q.uniform(-.6, .6) + .5 * (j % 2), -1.4 + 1.75 * j + q.uniform(-.4, .4)
            s = R.bolt(.34) if (i, j) == (4, 1) else R.stone(q.uniform(.24, .42), seed=100 + (i + j) % 6, name="m%d" % ((i + j) % 6))
            p = q.uniform(0, 6)
            tr = R.Track(lambda u, x=x, y=y, p=p: (x - 1.9 + 2.9 * u, y + .16 * math.sin(u * 4 + p)), .16, 40)
            L.append((s, tr, q.uniform(-.4, .4)))
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, .8)
        PL.put(1., (.5 * lt, 0), t)
        k = lerp(.45, .92, u)
        for s, tr, r in L:
            tr.cut(k)
            x, y = tr.path(k)
            s.location, s.rotation_euler.z = (x, y, 0), r
        place(b, lerp(-.6, .1, u), -.75, .10 * abs(math.sin(lt * 7)), .2)
        C.act(t, 0, look=(.8 * math.sin(lt * 2.4), .1), wide=1., brow=1., yaw=.5 * math.sin(lt * 2.4), arms=(2.2, 2.2), blink=9)
        cam((lerp(-1.2, 1.2, ease(u)), lerp(-3.6, -6.6, ease(u)), lerp(.9, 5.4, ease(u))), (lerp(0, .2, u), lerp(.6, 3.2, ease(u)), lerp(.7, .2, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_mad(S, T):
    """Sixty runners! The public has gone mad: lizards jump, a drum, paper streamers in amber, green and copper; one eats his hat."""
    R.lake("noon", seed=200, sunx=5)
    CW = R.Crowd(9, 4, (0, 1.5, 0), 0, .46, 7, 1.5)
    F = [R.Flag((x, 1.15, 0), 2.4, 1.2, c, i) for i, (x, c) in enumerate(((-2.15, (.80, .30, .02)), (2.05, (.03, .36, .26))))]
    q = random.Random(9)
    cols = ((1, .52, .04), (1, .76, .18), (.04, .42, .30), (.72, .10, .02))
    CF = [W.Dots(90, c, .8, "cf%d" % i) for i, c in enumerate(cols)]
    A0 = [np.array([(q.uniform(-2.6, 2.6), q.uniform(-.6, 3.0), q.random(), q.uniform(.7, 1.3), q.uniform(0, 6)) for _ in range(90)]) for _ in cols]
    b = R.burghi()
    DM = K.empty("dm", (.0, .05, 0))
    K.prim("cylinder", "dm", K.pbr("drm", R.RED, .35, coat=.8), DM, loc=(0, 0, .26), radius=.36, depth=.44, vertices=60, bevel=.015)
    K.prim("cylinder", "dm", K.pbr("skn", (.95, .80, .55), .6), DM, loc=(0, 0, .485), radius=.345, depth=.02, vertices=60)
    for i in range(10):
        a = 2 * PI * i / 10
        K.tube("dm", [(.367 * math.cos(a), .367 * math.sin(a), .06), (.367 * math.cos(a + .314), .367 * math.sin(a + .314), .46)], .010, K.pbr("gol", (1, .66, .22), .22, 1.), DM)
    ST = [K.empty("sk", (0, 0, 0)) for _ in range(2)]
    for E in ST:
        K.tube("sk", [(0, 0, 0), (0, -.17, -.05), (0, -.34, -.10)], .013, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), E)
        K.prim("uv_sphere", "sk", K.pbr("skn", (.95, .80, .55), .6), E, loc=(0, -.36, -.105), radius=.035, segments=20, ring_count=14)

    def anim(t, lt, u):
        CW.move(t, 1., .2 * math.sin(lt * 1.4))
        for f in F:
            f.move(t, 1.6)
        for D, a in zip(CF, A0):
            s = (a[:, 2] + lt * .34 * a[:, 3]) % 1
            D.set(np.stack([a[:, 0] + .22 * np.sin(lt * 3 + a[:, 4]), a[:, 1], 3.0 * (1 - s)], 1), .010 + .010 * np.abs(np.sin(lt * 6 + a[:, 4])))
        place(b, .0, .52, .10 * abs(math.sin(lt * 12)), 0)
        w = [math.sin(lt * 14 + i * PI) for i in range(2)]
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 3), 0), wide=1., brow=1., yaw=.3 * math.sin(lt * 3), nod=.1 * math.sin(lt * 14), arms=(1.35 + .3 * w[0], 1.35 + .3 * w[1]), blink=lt - 1.2)
        bpy.context.view_layer.update()
        for s, E in zip((-1, 1), ST):
            c = bpy.data.objects["b_hand.%d" % s].matrix_world.translation
            E.location, E.rotation_euler = c, (.5 + .35 * w[(s + 1) // 2], 0, -s * .55)
        DM.scale = (1, 1, 1 - .04 * abs(w[0]))
        cam((lerp(1.6, -.5, ease(u)), lerp(-3.4, -4.2, u), lerp(.6, 1.5, u)), (lerp(.1, .0, u), .7, lerp(.95, 1.10, u)), 26, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_tortoise(S, T):
    """The finish straight from the front: Lightning on the right, Nancy on the left, and between them a tortoise... no, that is a stone too! It has a shell of clay, four pebbles as feet and even a tail."""
    o, mv = sunny(201, sunx=4)
    PL = Plates(9, 7, (13, 11), (0, 5.4), seed=19, a=.66)
    A, B_ = R.bolt(.36), R.stone(.32, seed=52, num=2, band=(.03, .36, .26), name="nan")
    TO = K.empty("to", (0, 0, 0))
    ms = K.pbr("tos", (.30, .16, .08), .9, bump=.7, bscale=9, col2=(.16, .08, .04), cscale=5)
    K.prim("uv_sphere", "to", ms, TO, loc=(0, 0, .16), scale=(.30, .36, .22), segments=9, ring_count=7)
    K.prim("uv_sphere", "to", ms, TO, loc=(0, -.44, .17), scale=(.10, .13, .10), segments=8, ring_count=6)
    for x in (-1, 1):
        for y in (-.22, .22):
            K.prim("uv_sphere", "to", ms, TO, loc=(x * .27, y, .05), scale=(.10, .08, .07), segments=7, ring_count=5)
    K.prim("cone", "to", ms, TO, loc=(0, .40, .07), rot=(-1.4, 0, 0), radius1=.05, radius2=.01, depth=.14, vertices=6)
    TR = [R.Track(lambda u, x=x, p=p: (x + .10 * math.sin(u * 5 + p), 6.5 - 7.3 * u), .17, 90) for x, p in ((.98, 0.), (-.98, 2.), (0, 4.))]
    CK = R.checker((0, -1.15, .046), (4.2, .42), (28, 3))
    b = R.burghi()
    ts = [w["t0"] - T.w(9) + .3 for w in T.lines[9]["words"]]
    turn = T.we(9) - T.w(9) - 1.6

    def anim(t, lt, u):
        mv(t, .8)
        PL.put(1., (0, -.25 * lt), t)
        for S_, tr, k, r in ((A, TR[0], .72 + .19 * u, -.1), (B_, TR[1], .70 + .19 * u, .1), (TO, TR[2], .66 + .19 * u, .0)):
            tr.cut(k)
            x, y = tr.path(k)
            S_.location, S_.rotation_euler.z = (x, y, .005 * abs(math.sin(lt * 18 + r * 9))), r
        a = seg(lt, .4, .8) * (1 - seg(lt, turn * .45, turn * .5))
        c = seg(lt, turn * .55, turn * .6)
        yy = lerp(1.9, 1.35, u)
        place(b, lerp(-.05, .52, c), yy + .2, .10 * abs(math.sin(lt * 9)), 0)
        look = lerp(.8, -.8, seg(lt, turn * .42, turn * .5)) if lt < turn * .56 else -.45
        C.act(t, T.amp(t, "B"), look=(look, -.4), wide=1., brow=lerp(.9, -.4, seg(lt, turn, turn + .15)), yaw=.4 * look, nod=.10 + .10 * c, arms=(1.0 + 1.1 * (look < 0), 1.0 + 1.1 * (look > 0)), blink=lt - turn)
        cam((lerp(-1.3, .5, ease(u)), lerp(-4.0, -3.6, u), lerp(.42, .95, u)), (lerp(0, .05, u), .6, lerp(.66, .60, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_eyes(S, T):
    """Burghi. Did you close your eyes? Between two drifting plates that light up from below, Ziad bends down to the robot, who covers his eyes with both claws."""
    o, mv = sunny(202, sunx=-6)
    PL = Plates(8, 7, (12, 10), (0, 3.8), seed=21, a=.66)
    z = R.ziad((-.62, .10, 0), .62)
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, .7)
        PL.put(1., (.25 * lt, 0), t)
        z.rotation_euler.x = .10
        hands(z, HANG, ((.26, -.42, 1.12, .2, .8), (-.30, -.20, .98, .1, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=.22, jaw=T.amp(t, "Z"), yaw=.35, pitch=.18, blink=lt - 1.1)
        S3.wear(z)
        place(b, .52, .0, .0, -.30 + .02 * math.sin(lt * 17))
        C.act(t, 0, look=(-.2, -.5), wide=.0, brow=-.5, yaw=-.1, nod=.26 + .02 * math.sin(lt * 15), arms=(2.75, 2.75), blink=.07)
        cam((lerp(.9, -.3, ease(u)), lerp(-2.5, -2.7, u), lerp(.85, 1.15, u)), (lerp(.0, -.03, u), .0, lerp(1.0, 1.04, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_cry(S, T):
    """No! I'm crying! Two fountains out of his eyes, in arcs, splash; the lake gets one centimetre deeper, a little duck of paper sails off on it."""
    o, mv = sunny(203, sunx=6)
    PL = Plates(8, 7, (12, 10), (0, 3.8), seed=23, a=.66)
    b = R.burghi()
    N_ = 260
    DR = W.Dots(N_, (.62, .96, .88), .7, "te")
    A0 = np.random.default_rng(5).random((N_, 4))
    ST = R.bolt(.34)
    BP = bigpane(11, 1.0)
    BT = K.empty("bt", (0, 0, 0))                                                         # a paper boat
    pp = K.pbr("ppb", (1, .84, .56), .8)
    K.mesh("bt", [(-.22, 0, .10), (.22, 0, .10), (-.11, 0, 0), (.11, 0, 0), (0, -.08, .07), (0, .08, .07), (0, 0, .22)], [(0, 2, 3, 1, 4), (0, 5, 1, 3, 2), (2, 3, 6)], pp, BT, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .005
    RP = [K.prim("torus", "rp", K.pbr("rng", (1, .74, .30), .6, alpha=.5, emit=(1, .6, .2), es=.4), None, major_radius=1, minor_radius=.02, major_segments=60) for _ in range(6)]

    def anim(t, lt, u):
        mv(t, 1.4)
        PL.put(1., (.25 * lt, 0), t)
        w = math.sin(lt * 10)
        place(b, -.10, .05, .03 * abs(w), .12 * math.sin(lt * 2.3))
        C.act(t, T.amp(t, "B"), look=(0, .5), wide=.6, brow=-1., yaw=.12 * math.sin(lt * 2.3), nod=-.14 + .05 * w, arms=(1.8 + .2 * w, 1.8 - .2 * w), blink=9)
        bpy.context.view_layer.update()
        M = bpy.data.objects["b_head"].matrix_world
        a = A0
        s = (a[:, 0] + lt * 1.35) % 1
        sd = np.where(np.arange(N_) % 2 == 0, -1., 1.)
        E = [M @ Vector((q * .13, -.36, .30)) for q in (-1, 1)]
        e = np.array([tuple(E[int(q > 0)]) for q in sd])
        g = seg(lt, .05, .35)
        tt = s * .92
        P = np.stack([e[:, 0] + sd * (.75 + .16 * a[:, 1]) * tt, e[:, 1] - .30 * tt + .06 * (a[:, 2] - .5) * tt, e[:, 2] + (1.15 + .15 * a[:, 3]) * tt - 2.65 * tt * tt], 1)
        P[P[:, 2] < .05] = (0, 0, -9)
        DR.set(P, (.013 + .014 * a[:, 3]) * g + .0001)
        for i, r in enumerate(RP):
            f = (lt * 1.5 + (i // 2) / 3) % 1
            q_ = -1 if i % 2 else 1
            r.location, r.scale = (-.10 + q_ * .92, -.55, .052), (.06 + .5 * f, .06 + .5 * f, .3 * (1 - f) + .01)
        x = lerp(.95, 1.20, u)
        ST.location, ST.rotation_euler.z = (x, .75, 0), -.2
        BP.location = (x - .25, .75, .045)
        BT.location, BT.rotation_euler = (lerp(-.95, -1.35, u), -.75, .05 + .015 * math.sin(lt * 5)), (.12 * math.sin(lt * 4), .10 * math.sin(lt * 3.3), .3 + .4 * u)
        cam((lerp(-.9, .3, ease(u)), lerp(-2.6, -3.7, ease(u)), lerp(.75, 1.10, u)), (lerp(-.1, .0, u), .1, lerp(.95, .80, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim
