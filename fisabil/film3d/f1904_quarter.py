"""FILM 19, scene 4: a quarter of an hour.

Lines: 0 Z they called her Surtsey, after the giant of fire in the old tales | 1 B new land! I shall put here a barrier, a desk and a chair! | 2 Z Burghi, she is still exploding! | 3 B and who are these three? Where are the passports?! | 4 Z journalists from France; they landed after only three weeks! | 5 B and they have a flag! They want to take her! |
6 Z it was a joke; but the volcano does not like jokes | (she sneezes; three men run, the barrier flies) 7 B the volcano has thrown them out! How many minutes did they stay? | 8 Z about a quarter of an hour! | 9 B this volcano is my best employee! | 10 Z a week later came her neighbours with a sign with another name on it | 11 B and did it like the name? | 12 Z it rained stones on them, and they fled!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia"), (10, 10, "Surtsey Research 2022"), (12, 12, "Surtsey Research 2022")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_giant)), dict(t0=w(1) - .3, f=live(s_office)), dict(t0=w(2) - .3, f=live(s_still)), dict(t0=w(3) - .3, f=live(s_three)), dict(t0=w(4) - .3, f=live(s_press)), dict(t0=w(5) - .3, f=live(s_flag)), dict(t0=w(6) - .3, f=live(s_joke)),
            dict(t0=e(6) + .3, f=live(s_sneeze)), dict(t0=w(7) - .3, f=live(s_run)), dict(t0=w(8) - .3, f=live(s_watch)), dict(t0=w(9) - .3, f=live(s_medal)), dict(t0=w(10) - .3, f=live(s_sign)), dict(t0=w(11) - .3, f=live(s_taste)), dict(t0=w(12) - .3, f=live(s_rain))]


def beach(look="lemon", k=1.05, seed=22, sea=True):
    """The black beach of the first weeks: sand to the front, the sea on the left, the smoking cone behind. Returns (h, tick)."""
    A.air(look, k)
    up = lambda x, y: I.cones(x - 3, y - 2, .8) - .55 * ease(seg(-x, 3.2, 7.0)) * 2.2
    h = I.lava(amp=.09, seed=seed, up=up, clear=2.2)
    tick = lambda t: None
    if sea:
        S_ = M.sheet("bs", 70, 60, lambda a, b: (0, 0, 0), K.pbr("bsm", (.012, .085, .062), .10, coat=1., bump=.3, bscale=2.5), None)
        X, Y = np.meshgrid(np.linspace(-60, -2.0, 70), np.linspace(-4, 70, 60))

        def tick(t):
            A.put(S_, np.column_stack([X.ravel(), Y.ravel(), (-.42 + .06 * np.sin(X * 1.3 + t * 1.5) + .05 * np.sin(Y * 1.1 + X * .4 - t)).ravel()]))
    return h, tick


def press(i, loc=(0, 0, 0), rot=0.):
    """One of the three reporters: trench coat, camera on the belly, a note pad."""
    c = ((.52, .36, .14), (.10, .24, .15), (.48, .12, .03))[i]
    m = A.Man(loc, rot, c, hat=("bowler", "cap", None)[i], beard=(None, (.10, .05, .02), (.42, .20, .05))[i], glasses=i == 2, s=(.95, .88, 1.0)[i], skin=((.46, .22, .11), (.30, .14, .065), (.50, .26, .14))[i])
    e = K.empty("cm", (0, -.27, 1.02), m.E)
    K.prim("cube", "cm", A.BLACK(), e, scale=(.085, .040, .058), size=2, bevel=.012)
    K.prim("cylinder", "cm", A.BRASS(), e, loc=(0, -.055, 0), rot=(PI / 2, 0, 0), radius=.042, depth=.05, vertices=30, bevel=.006)
    K.prim("cylinder", "cm", A.STEEL(), e, loc=(.115, -.02, .07), rot=(PI / 2, 0, 0), radius=.055, depth=.02, vertices=30, bevel=.006)
    K.tube("cm", [(-.085, 0, .04), (-.13, .06, .28), (0, .16, .36), (.13, .06, .28), (.085, 0, .04)], .009, A.LEATH(), e)
    return m, e


class Giant:
    """The giant of fire from the old tales: a mountain of black rock, fire in every crack, a beard of flame. head(look), arm(side, target)."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        import bmesh
        E = self.E = K.empty("gnt", loc)
        E.scale = (s,) * 3
        self.X = []

        def lump(P, c, sc, seed, cut=.15):
            for m_, k, op in ((I.HOT(), .97, 0), (I.LAVA(), 1., 1)):
                o = K.prim("ico_sphere", "gn", m_, P, loc=c, subdivisions=6 if op else 4)
                for v in o.data.vertices:
                    d = v.co.normalized()
                    v.co = Vector((d.x * sc[0], d.y * sc[1], d.z * sc[2])) * k * (1 + .16 * K.fbm(d.x * 1.8 + seed, d.y * 1.8, d.z * 1.8, 4))
                if op:
                    bm = bmesh.new()
                    bm.from_mesh(o.data)
                    bmesh.ops.delete(bm, geom=[f for f in bm.faces if abs(K.fbm(f.calc_center_median().x * 1.7 / sc[0] + seed, f.calc_center_median().y * 1.7 / sc[1], f.calc_center_median().z * 1.7 / sc[2], 3)) < cut * .22], context="FACES")
                    bm.to_mesh(o.data)
                    bm.free()
        lump(E, (0, 0, 1.6), (2.0, 1.3, 1.9), 1)
        for q in (-1, 1):
            lump(E, (q * 1.95, -.05, 2.75), (.85, .75, .75), 3 + q)
        H = self.H = K.empty("gnh", (0, -.55, 3.75), E)
        lump(H, (0, 0, .35), (.85, .80, .95), 7)
        for q in (-1, 1):
            K.prim("uv_sphere", "gn", K.pbr("gey", (1, .62, .14), .4, emit=(1, .55, .10), es=3.2), H, loc=(q * .30, -.74, .50), scale=(.15, .08, .10), segments=30, ring_count=18)
            K.tube("gn", [(q * .10, -.84, .64), (q * .30, -.86, .76), (q * .55, -.70, .72)], .075, I.LAVA(), H, [.6, 1, .6])
        self.F = W.Dots(700, (1, .30, .03), 2.2, "gf", H)
        self.d = np.random.default_rng(4).random((700, 4))
        self.AR = []
        for q in (-1, 1):
            c = K.tube("gna", [(q * 2.2, -.1, 2.7), (q * 2.8, -.8, 1.9), (q * 2.2, -1.9, 1.5)], .42, I.LAVA(), E, [1.1, 1, .85])
            hd = K.empty("gnd", (q * 2.2, -1.9, 1.5), E)
            lump(hd, (0, -.15, 0), (.48, .52, .40), 11 + q, .22)
            self.AR.append((c, hd, q))

    def arm(self, s, p):
        c, h, q = self.AR[s > 0]
        a, b = Vector((q * 2.2, -.1, 2.7)), Vector(p)
        A.pts(c, [a, (a + b) / 2 + Vector((q * .55, .1, -.25)), b])
        h.location = b

    def flame(self, lt):
        d = self.d
        g = (d[:, 0] + lt * .8) % 1
        a = (d[:, 1] - .5) * 2.2
        self.F.set(np.column_stack([.72 * np.sin(a) * (1 - .5 * g), -.78 * np.cos(a) + .04, -.05 - 1.0 * g * (1 - .3 * np.abs(a)) + .05 * np.sin(lt * 9 + 9 * d[:, 2])]), (.03 + .055 * d[:, 3]) * (1 - g) + 1e-5)


def s_giant(S, T):
    """They called her Surtsey, after the giant of fire. Night of an old tale: behind the horizon a giant of black rock and fire stands up, bends over the tiny new island, very gently, and touches her with one finger; she looks up at him."""
    tick, sh = I.sea(.16, look="fire", k=1.8, w=16)
    G = Giant((0, 11.5, -2.2), 1.25)
    BY = I.Baby((.2, 5.4, -.20), .95)
    l = K.light("POINT", (0, 8.2, 3.4), 900, (1, .36, .07), .6)
    K.light("AREA", (-4, -1, 5), 420, (.50, 1, .74), 2.5, (0, 8, 2.5)).visible_glossy = False
    K.light("AREA", (1.6, 2.6, 2.4), 70, (1, .66, .30), .8, (.2, 5.4, .4)).visible_glossy = False
    ST = R.stars(300, 11, (60, 90), True)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .02, .45))
        G.E.location = (0, 11.5, lerp(-7.0, -2.5, k))
        G.H.rotation_euler = (.42 * ease(seg(u, .35, .6)), .05 * math.sin(lt * 1.4), .04 * math.sin(lt))
        G.flame(lt)
        r = ease(seg(u, .46, .74))
        G.arm(1, (lerp(2.5, .55, r), lerp(-1.7, -3.75, r), lerp(1.6, 3.02, r) + .05 * math.sin(lt * 2)))
        G.arm(-1, (-2.4, -1.9, 1.9 + .06 * math.sin(lt * 1.6)))
        l.data.energy = 900 * (.3 + .7 * k) * (1 + .2 * math.sin(lt * 8) * math.sin(lt * 5))
        BY.act(lt, (.1, 1. * seg(u, .3, .4)), 1., .6 * seg(u, .72, .78))
        cam((lerp(-2.2, 1.3, ease(u)), lerp(-.6, .3, u), lerp(1.0, 1.35, u)), (lerp(0, .15, u), 8, lerp(1.7, 1.75, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_office(S, T):
    """New land! I shall put here a barrier, a desk and a chair! Bang, bang, bang: on every word one of them falls from the sky to its place, dust; Burghi directs like a conductor and at the end falls into his chair."""
    h, tick = beach()
    b = I.burghi()
    B = I.Barrier((1.05, 2.3, 0), 2.2, h=.95)
    D_ = I.post((-.35, 1.9, 0))
    CH = I.stool((-.35, 2.62, 0))
    DU = W.Dots(1200, (.12, .105, .08), .0, "du")
    d = np.random.default_rng(3).random((1200, 5))
    I.key(1.35, (0, 1.6, 1.1))
    i1 = 4 if len(T.lines[1]["words"]) > 4 else 2
    tt = [T.w(1, min(j, len(T.lines[1]["words"]) - 1)) for j in (4, 5, 6)]
    P = [(1.05, 2.3), (-.35, 1.9), (-.35, 2.62)]

    def anim(t, lt, u):
        tick(t)
        for o, (x, y), q in zip((B.E, D_, CH), P, tt):
            k = seg(t, q - .28, q + .02)
            bo = .10 * math.exp(-max(0, t - q - .02) * 9) * abs(math.sin((t - q) * 24)) if t > q else 0
            o.location = (x, y, h(x, y) - .02 + 6.5 * (1 - k * k) + bo)
        B.set(1.3 - .9 * seg(t, tt[0] + .1, tt[0] + .4))
        s = math.sin(lt * 6)
        sit = ease(seg(t, tt[2] + .25, tt[2] + .55))
        bu(T, t, lt, b, lerp(-1.15, -.35, sit), lerp(1.15, 2.42, sit), .15 * (1 - sit), z=h(-1, 1.2) + .02 + .16 * sit + .5 * math.sin(PI * sit), look=(.5 - .5 * sit, .5 * (1 - sit)), wide=.6, brow=-.4, tilt=.08 * s * (1 - sit), nod=-.05, arms=(2.0 + .6 * s, 2.0 - .6 * s) if sit < 1 else (1.4, 1.4), blink=lt - 1.1)
        X, R_ = [], []
        for j, ((x, y), q) in enumerate(zip(P, tt)):
            e = d[j * 400:(j + 1) * 400]
            g = seg(t, q, q + .8)
            a = 6.283 * e[:, 0]
            r = (.3 + 1.0 * g ** .5) * (.6 + .5 * e[:, 1])
            X.append(np.column_stack([x + r * np.cos(a), y + r * np.sin(a), .05 + .5 * g * e[:, 2]]))
            R_.append((.012 + .035 * e[:, 3]) * (1 - g) * (0 < g < 1) + 1e-5)
        DU.set(np.concatenate(X), np.concatenate(R_))
        cam((lerp(1.3, -.55, ease(u)), lerp(-2.1, -1.7, u), lerp(1.0, 1.35, u)), (.12, 1.9, lerp(1.05, .98, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_still(S, T):
    """Burghi, she is still exploding! Ziad under a steel wash bowl for a helmet, bends down, stones as big as fists patter round him; the cone behind him spits black."""
    h, tick = beach("lemon", 1.0, 23)
    z = I.ziad((-.35, 1.25, h(-.35, 1.25)), .1)
    VO = I.Volcano((4.5, 26, 3.2), 1.3, 12600, 0, 700, cone=False, lit=900)
    HL = K.empty("hl", (0, 0, 0))
    V.lathe("hl", [(.21, .02), (.215, .03), (.19, .10), (.12, .17), (0, .19)], A.STEEL(), HL, n=60)
    q = random.Random(4)
    RK = [(M.chunk(None, q.uniform(.05, .13), i, I.LAVA(), .8, 3), q.uniform(-2.2, 2.4), q.uniform(.9, 5), q.random()) for i in range(26)]
    I.key(1.35, (0, 1.4, 1.2))

    def anim(t, lt, u):
        tick(t)
        VO.act(lt + 6, 1, .9, 1)
        s = math.sin(lt * 3)
        j = .025 * abs(math.sin(lt * 8)) * (u > .3)
        z.location.z = h(-.35, 1.25) - .05 * seg(u, .3, .4)
        zi(T, t, z, (.20, -.10, 1.66, -1.4, .9), (-.44, -.30, 1.32 + .04 * s, -1.3, .1), ease(seg(u, .02, .2)), yaw=.35 - .6 * seg(u, .4, .55), pitch=.05 + .1 * seg(u, .3, .4), lean=.10, brows=.9, blink=lt - 1.0)
        bpy.context.view_layer.update()
        HL.matrix_world = z.matrix_world @ z.pose.bones["FK-Head"].matrix @ z.pose.bones["FK-Head"].bone.matrix_local.inverted() @ Matrix.Translation((0, .01, 1.70 + j))
        for o, x, y, p in RK:
            g = (lt * .8 + p) % 1.0
            gz = h(x, y) + .04
            f = g * 1.6
            o.location = (x, y, gz + max(0, 5.0 * (1 - f)) if f < 1 else gz + .35 * math.sin(PI * (f - 1) / .6) * (1 - (f - 1)))
            o.rotation_euler = (g * 9 + p, g * 7, 0)
        cam((lerp(1.1, -.55, ease(u)), lerp(-1.75, -1.35, u), lerp(1.2, 1.45, u)), (.02, 1.6, lerp(1.32, 1.42, u)), 24, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_three(S, T):
    """And who are these three? Where are the passports? Burghi behind his desk stretches as high as his spring neck will go; over his shoulder: three men in a line come out of the steam, each with a camera."""
    h, tick = beach("mist", 1.15, 24)
    I.post((0, 1.05, h(0, 1.05)), PI)
    b = I.burghi()
    P = [press(i) for i in range(3)]
    ST = I.steam(2200, ((-2.4, 8), (1.2, 9), (3.4, 8.4), (-.6, 10)), h=2.8, w=.8)
    I.key(1.3, (0, 1.6, 1.3))
    N = [o for o in bpy.data.objects if o.name.startswith("spr")]
    H0 = bpy.data.objects["b_head"].location.z

    def anim(t, lt, u):
        tick(t)
        ST(lt)
        s = math.sin(lt * 3)
        up = .20 * ease(seg(u, .25, .45))
        bu(T, t, lt, b, -.55, .52, PI + .85 - .35 * u, z=h(-.5, .5) + .04, look=(.35, .1), wide=.8, brow=-1., tilt=.05 * s, arms=(1.4 + .7 * seg(u, .5, .6), 1.2), blink=lt - 1.4)
        bpy.data.objects["b_head"].location.z = H0 + up
        for i, o in enumerate(N):
            o.location.z = .485 + i * (.032 + up / 4)
        for i, (m, c) in enumerate(P):
            y = lerp(8.5, 3.6, u) + .5 * i
            x = -.2 + 1.0 * i - .25
            m.E.location.x, m.E.location.y = x, y
            m.z0 = h(x, y)
            m.walk(lt * 6, 1)
            for q in (-1, 1):
                m.arm(q, (q * .30, -.20 * q * math.sin(lt * 6), .84))
            m.look(-.3, .1, 1)
        cam((lerp(-1.35, -.05, ease(u)), lerp(-1.25, -1.05, u), lerp(1.65, 1.85, u)), (lerp(.0, .25, u), 3, lerp(1.10, 1.15, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_press(S, T):
    """Journalists from France, they landed after only three weeks! A rubber dinghy slides up the black sand; they jump out, one after the other, flash lights; the third keeps one foot in the water."""
    h, tick = beach("lemon", 1.05, 25)
    BT = L.rowboat((0, 0, 0), 0, 1.15, (.62, .24, .02))
    P = [press(i) for i in range(3)]
    l = K.light("POINT", (0, 0, 0), 0, (1, .90, .62), .08)
    FL = K.prim("uv_sphere", "fl", K.pbr("flm", (1, .95, .7), .4, emit=(1, .88, .55), es=8), None, radius=.07, segments=20, ring_count=12)
    I.key(1.45, (0, 3, 1.2))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, 0, .28))
        bx = lerp(-6.0, -3.0, k)
        BT.location, BT.rotation_euler = (bx, 4.0, lerp(-.42, h(-3.0, 4) - .02, k)), (.05 * math.sin(lt * 2) * (1 - k), -.08 * k, .12)
        fl = 0
        for i, (m, c) in enumerate(P):
            g = seg(u, .26 + .10 * i, .42 + .10 * i)
            x0, y0 = bx + .55 - .55 * i, 4.0
            x1, y1 = (.55, -.55, -1.75)[i], (2.6, 3.3, 3.5)[i]
            x, y = lerp(x0, x1, g), lerp(y0, y1, g)
            m.E.location.x, m.E.location.y = x, y
            m.z0 = lerp(BT.location.z + .12, h(x1, y1), g) + .75 * math.sin(PI * g)
            m.E.rotation_euler.z = lerp(PI / 2, (-.2, .15, .35)[i], g)
            m.walk(lt * 5 + i, .4 if 0 < g < 1 else 0)
            hu = ease(seg(u, .46 + .10 * i, .54 + .10 * i))
            c.location = (0, lerp(-.27, -.30, hu), lerp(1.02, 1.55, hu))
            for q in (-1, 1):
                m.arm(q, (q * lerp(.30, .13, hu), lerp(-.12, -.32, hu), lerp(.85, 1.50, hu)))
            m.look(0, 0, 1)
            f = math.exp(-((u - .62 - .11 * i) / .012) ** 2)
            if f > .03:
                fl = f
                bpy.context.view_layer.update()
                p = c.matrix_world @ Vector((.115, -.08, .07))
                l.location, FL.location = p + Vector((0, -.15, 0)), p
        l.data.energy = 240 * fl
        FL.scale = (max(1e-4, fl),) * 3
        cam((lerp(-2.2, 1.2, ease(u)), lerp(-1.6, -1.0, u), lerp(1.05, 1.35, u)), (lerp(-1.7, -.4, u), 3.3, lerp(.85, 1.02, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_flag(S, T):
    """And they have a flag! They want to take her! A mustard cloth with a camera on it flutters at a stick; Burghi pulls at one end, a reporter at the other; the cloth stretches; whistle."""
    h, tick = beach("lemon", 1.1, 26)
    b = I.burghi()
    m, c = press(0)
    PL = K.empty("pl", (0, 0, 0))
    K.tube("pl", [(0, 0, -.62), (0, 0, 1.3)], .022, A.WOOD(), PL)
    K.prim("uv_sphere", "pl", I.GOLD(), PL, loc=(0, 0, 1.32), radius=.042, segments=20, ring_count=12)
    CL = M.sheet("cl", 34, 20, lambda a, q: (0, 0, 0), I.YEL(), PL)
    IC = [M.sheet("ci%d" % i, 20, 16, lambda a, q: (0, 0, 0), m_(), PL) for i, m_ in enumerate((A.INK, A.CREAM))]
    F = lambda a, q, t: (.02 + .92 * a, .10 * np.sin(a * 7 - t * 8 + q) * a, .72 + .54 * q - .04 * a * np.sin(t * 5))
    G2 = (press(1), press(2))
    I.key(1.35, (0, 1.6, 1.2))
    X, Z = np.meshgrid(np.linspace(0, 1, 34), np.linspace(0, 1, 20))
    x2, z2 = np.meshgrid(np.linspace(0, 1, 20), np.linspace(0, 1, 16))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 5.5)
        x0 = .05 + .16 * s
        PL.location, PL.rotation_euler = (x0, 1.55, h(0, 1.5) + .62), (0, .16 * s, 0)
        A.put(CL, np.column_stack([np.ravel(v) for v in F(X, Z, t)]))
        for o, (cx, w_, hh, dy) in zip(IC, ((.50, .40, .44, -.012), (.50, .20, .26, -.020))):
            v = F(cx + w_ * (x2 - .5) * (1 if dy > -.015 else np.sqrt(np.maximum(0, 1 - (2 * z2 - 1) ** 2))), .5 + hh * (z2 - .5), t)
            A.put(o, np.column_stack([np.ravel(v[0]), np.ravel(v[1]) + dy, np.ravel(v[2])]))
        bu(T, t, lt, b, x0 - .62, 1.45, .75, z=h(-.5, 1.4) + .03, look=(.8, .2), wide=.8, brow=-1., nod=-.05, tilt=.10 * s, arms=(1.65, 1.35), blink=lt - .9)
        m.E.location.x, m.E.location.y, m.z0 = x0 + .66, 1.62, h(.7, 1.6)
        m.E.rotation_euler = (0, .10 * s, -.65)
        m.walk(lt * 5, .4)
        bpy.context.view_layer.update()
        for q, zz in ((-1, .10), (1, .34)):
            p = m.E.matrix_world.inverted() @ (PL.matrix_world @ Vector((0, 0, zz)))
            m.arm(q, p)
        m.look(-.5, .1, 1.1, .5 * abs(math.sin(lt * 8)))
        for i, (g, cc) in enumerate(G2):
            xx = 1.75 + .75 * i
            g.E.location.x, g.E.location.y, g.z0 = xx, 3.1 + .3 * i, h(xx, 3.1)
            g.E.rotation_euler.z = -.45
            cc.location = (0, -.30, 1.50)
            for q in (-1, 1):
                g.arm(q, (q * .13, -.32, 1.45))
            g.walk(0, 0)
        cam((lerp(-1.2, .75, ease(u)), lerp(-1.7, -1.4, u), lerp(1.05, 1.35, u)), (.18, 1.7, lerp(1.10, 1.16, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_joke(S, T):
    """It was a joke; but the volcano does not like jokes. Ziad with a finger on his lips in front; behind him the island opens one eye, then the other; her brows of rock come down; the ground begins to tremble."""
    h, tick = beach("lemon", 1.0, 27)
    z = I.ziad((-.62, 1.25, h(-.62, 1.25)), .20)
    BY = I.Baby((1.75, 7.0, -.15), 2.7)
    BR = []
    for q in (-1, 1):
        o = K.tube("br", [(q * .04, -.62, .74), (q * .19, -.66, .80), (q * .36, -.56, .78)], .045, I.LAVA(), BY.E, [.7, 1, .6])
        BR.append((o, q))
    SM = W.Dots(1500, (.14, .115, .085), .0, "sm")
    d = np.random.default_rng(3).random((1500, 4))
    I.key(1.35, (0, 1.4, 1.4))
    K.light("AREA", (-1.4, 2.2, 5.0), 420, (1, .84, .54), 1.8, (1.7, 7, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        an = ease(seg(u, .45, .75))
        tr = .02 * an * math.sin(lt * 43)
        BY.act(lt, (-.7, -.4), ease(seg(u, .18, .28)) * (1 - .45 * an), .15, .25 * an * abs(math.sin(lt * 12)))
        for o, q in BR:
            o.location, o.rotation_euler = (0, 0, -.10 * an), (0, q * .30 * an, 0)
        s = math.sin(lt * 2.2)
        zi(T, t, z, (.05, -.29, 1.50, -2.0, .5) if u > .72 else (.36, -.25, 1.24 + .03 * s, -1.4, .2), (-.34, -.18, 1.02, -.8, .4), ease(seg(u, .05, .25)) if u < .66 else ease(seg(u, .72, .80)) * .999, yaw=.10 + .40 * seg(u, .5, .62), brows=.3 + .5 * an, blink=lt - 1.2)
        g = (d[:, 0] + lt * .45) % 1
        r = (.12 + .5 * g) * np.sqrt(d[:, 1])
        a = 6.283 * d[:, 2]
        SM.set(np.column_stack([1.75 + r * np.cos(a) + .5 * g, 7 + r * np.sin(a), 1.95 + 2.2 * g]), (.02 + .07 * g) * (1 - g) * (.3 + an) + 1e-5)
        cam((lerp(-1.1, .15, ease(u)) + tr, lerp(-1.5, -1.25, u), lerp(1.45, 1.55, u) + tr), (.18, 2.2, lerp(1.32, 1.36, u)), 24, roll=lerp(-.05, .05, u) + tr)
        return {}
    return anim


def s_sneeze(S, T):
    """The island sneezes. Everything flies towards us: desk, chair, passports like birds, the barrier like a spear, three reporters with their legs still running, one cap."""
    h, tick = beach("lemon", 1.0, 28)
    BY = I.Baby((0, 9.0, -.2), 3.4)
    AS = W.Dots(8000, (.075, .060, .044), .0, "as")
    BM = W.Dots(500, (1, .26, .02), 2.2, "bm")
    d = np.random.default_rng(3).random((8000, 6))
    B = I.Barrier((0, 0, 0), 2.2, post=False)
    D_ = I.post((0, 0, 0), lamp=False)
    P = [press(i) for i in range(3)]
    PS = [I.passport(None, 1.6) for _ in range(9)]
    q = random.Random(7)
    PV = [(q.uniform(-2.4, 2.4), q.uniform(.6, 2.8), q.uniform(0, 6), q.uniform(.8, 1.2)) for _ in PS]
    l = K.light("POINT", (0, 7.6, 4), 0, (1, .50, .14), .5)
    I.key(1.3, (0, 2.6, 1.3))

    def anim(t, lt, u):
        tick(t)
        k0 = .20
        inh = ease(seg(u, 0, k0))
        g = seg(u, k0, 1)
        BY.act(lt, (0, 0), 1 - .97 * (u > k0 * .5) * (u < .8), 1. * (u > k0), 1.6 * inh * (1 - seg(u, k0, k0 + .05)))
        l.data.energy = 3000 * math.exp(-((u - k0 - .03) / .10) ** 2)
        f = np.clip(g * 1.9 - .9 * d[:, 0], 0, 1.4)
        a = 6.283 * d[:, 1]
        r = (.2 + 3.6 * f) * np.sqrt(d[:, 2])
        AS.set(np.column_stack([r * np.cos(a), 9 - 6.5 * f * (.3 + d[:, 3]), 2.6 + 3.8 * f ** .7 + r * np.sin(a) * .6]), (.03 + .13 * f * d[:, 4]) * (f > 0) + 1e-5)
        f = np.clip(g * 1.7 - .5 * d[:500, 0], 0, 1.3)
        BM.set(np.column_stack([(d[:500, 1] - .5) * 9 * f, 8.4 - 8 * f * d[:500, 2], 2.6 + 5.5 * f * (.4 + d[:500, 3]) - 4.4 * f * f]), (.02 + .06 * d[:500, 4] ** 2) * (f > 0) + 1e-5)
        v = g * 1.0
        B.E.location, B.E.rotation_euler = (lerp(1.9, -1.0, v), lerp(5.2, .2, v), h(0, 3) + .3 + 3.4 * v * (1.25 - v)), (0, 7 * v, 1.1 + 3 * v)
        D_.location, D_.rotation_euler = (lerp(-1.1, -1.9, v), lerp(5.0, 1.0, v), 2.9 * v * (1.15 - v) * 1.6), (2.6 * v, 1.4 * v, .5 * v)
        for i, (m, c) in enumerate(P):
            x1 = (-.35, .75, 1.75)[i]
            y = lerp(4.4 + .3 * i, 1.3 + .5 * i, v)
            m.E.location.x, m.E.location.y = lerp(-.8 + .9 * i, x1, v), y
            m.z0 = h(0, y) + (1.8 + .5 * i) * v * (1.1 - v) * 2.2
            m.E.rotation_euler = (-.5 * v, .4 * (i - 1) * v, .2 * (1 - i))
            m.walk(lt * 14 + i, 1. if v > 0 else 0)
            for s in (-1, 1):
                m.arm(s, (s * .46, -.10, lerp(.9, 1.62, min(1, v * 4)) + .06 * math.sin(lt * 20 + s)))
            m.look(0, 0, 1.35, 1. * (v > 0))
        for o, (x, z_, p, k) in zip(PS, PV):
            o.location = (x * (.3 + v), lerp(4.8, .4, v * k), h(0, 3) + .75 + z_ * v * (1.4 - v) * 1.7 * (v > 0))
            o.rotation_euler = (p + 6 * v, 5 * v, p)
        sh = .06 * math.exp(-max(0, u - k0) * 5) * (u > k0)
        cam((lerp(-.7, .5, u) + sh * math.sin(lt * 61), lerp(-1.6, -2.2, u), lerp(1.0, 1.25, u) + sh * math.sin(lt * 47)), (.05, 4, lerp(1.55, 1.75, u)), 21, roll=lerp(-.05, .08, u) + sh)
        return {}
    return anim


def s_run(S, T):
    """The volcano has thrown them out! How many minutes did they stay? Three run along the water in a row, coats over the heads, stones behind them; Burghi rolls beside them with a waving hand and a stop sign... to say good bye."""
    h, tick = beach("lemon", 1.05, 29)
    P = [press(i) for i in range(3)]
    b = I.burghi()
    q = random.Random(4)
    RK = [(M.chunk(None, q.uniform(.05, .14), i, I.LAVA(), .8, 3), q.uniform(-1.8, 3.5), q.uniform(2.2, 6), q.random()) for i in range(28)]
    VO = I.Volcano((9, 28, 3.0), 1.4, 10800, 0, 500, cone=False, lit=900)
    I.key(1.4, (0, 2.4, 1.2))

    def anim(t, lt, u):
        tick(t)
        VO.act(lt + 3, 1, .9, 1)
        for i, (m, c) in enumerate(P):
            x = lerp(2.6, -3.4, u) + 1.0 * i
            y = 3.6 + .15 * i
            m.E.location.x, m.E.location.y = x, y
            m.z0 = h(x, y)
            m.E.rotation_euler = (.14, 0, -PI / 2 + .25)
            m.walk(lt * 13 + 1.6 * i, 1.25)
            for s in (-1, 1):
                m.arm(s, (s * .20, -.12, 1.98 + .04 * math.sin(lt * 13 + i)) if i == 1 else (s * .30, -.32 * s * math.sin(lt * 13 + 1.6 * i), 1.05))
            m.look(.2, 0, 1.2, .8)
        bx = lerp(1.2, -.55, ease(u))
        s = math.sin(lt * 7)
        bu(T, t, lt, b, bx, 1.75, -.30 + .4 * u, z=h(bx, 1.75) + .03, look=(-.2, .1), wide=.7, brow=.5, tilt=-.08 + .05 * s, arms=(1.0, 2.5 + .3 * s), blink=lt - 1.6)
        for o, x, y, p in RK:
            g = (lt * .9 + p) % 1.0
            gz = h(x, y) + .04
            o.location = (x, y, gz + max(0, 4.5 * (1 - 1.5 * g)))
            o.rotation_euler = (g * 9 + p, g * 7, 0)
        cam((lerp(1.1, -.75, ease(u)), lerp(-1.6, -1.35, u), lerp(1.1, 1.3, u)), (lerp(.55, -.65, ease(u)), 2.6, lerp(1.0, 1.05, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_watch(S, T):
    """About a quarter of an hour! Ziad beside a stop watch as large as a cart wheel; the hand sweeps a quarter, which lights up amber; ping: the button on top jumps."""
    h, tick = beach("lemon", 1.1, 30)
    z = I.ziad((-.78, 1.35, h(-.78, 1.35)), .28)
    E = K.empty("wt", (.52, 1.75, 1.12))
    V.lathe("wt", [(0, .06), (.70, .06), (.78, .02), (.80, -.06), (.76, -.10), (.70, -.07), (0, -.07)], I.GOLD(), E, n=100).rotation_euler.x = PI / 2
    K.prim("cylinder", "wf", A.CREAM(), E, loc=(0, -.075, 0), rot=(PI / 2, 0, 0), radius=.70, depth=.01, vertices=100)
    for i in range(60):
        a = i * PI / 30
        L_ = .10 if i % 5 == 0 else .045
        K.prim("cube", "wk", A.INK(), E, loc=((.66 - L_ / 2) * math.sin(a), -.085, (.66 - L_ / 2) * math.cos(a)), rot=(0, a, 0), scale=(.011 if i % 5 == 0 else .005, .003, L_ / 2), size=2)
    n = 40
    SC = K.mesh("sc", [(0, 0, 0)] * (n + 1), [(0, i + 1, i) for i in range(1, n)], K.pbr("scm", (.95, .42, .03), .5, emit=(1, .36, .02), es=.7), E, smooth=False)
    HN = K.empty("hn", (0, -.105, 0), E)
    K.prim("cube", "hn", I.VERM(), HN, loc=(0, 0, .26), scale=(.018, .004, .33), size=2, bevel=.003)
    K.prim("cylinder", "hn", I.VERM(), HN, rot=(PI / 2, 0, 0), radius=.05, depth=.02, vertices=30)
    BT = K.prim("cylinder", "bt", I.GOLD(), E, loc=(0, 0, .90), radius=.085, depth=.16, vertices=40, bevel=.015)
    K.prim("torus", "bt", I.GOLD(), E, loc=(0, 0, 1.02), rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.025, major_segments=50)
    for x in (-.4, .4):
        K.tube("ft", [(x, .05, -.62), (x * 1.3, .10, -1.05)], .035, A.WOOD(), E)
    I.key(1.35, (0, 1.6, 1.2))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .12, .62))
        a = PI / 2 * k
        A.put(SC, np.array([(0, -.090, 0)] + [(.55 * math.sin(a * i / (n - 1)), -.090, .55 * math.cos(a * i / (n - 1))) for i in range(n)]))
        HN.rotation_euler.y = a
        pg = math.exp(-((u - .66) / .03) ** 2)
        BT.location.z = .90 + .05 * pg
        E.location.z = 1.12 + .04 * pg
        E.rotation_euler = (0, .05 * pg * math.sin(lt * 40), -.12)
        s = math.sin(lt * 2.4)
        g = z.matrix_basis.inverted() @ Vector((.02, 1.45, 1.45 - .1 * k))
        zi(T, t, z, (g.x, g.y, g.z, -1.3, .2), (-.32, -.18, 1.08 + .03 * s, -.8, .4), ease(seg(u, .05, .25)), yaw=.40 - .55 * seg(u, .6, .74), brows=.5, blink=lt - .8)
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.9, -1.55, u), lerp(1.2, 1.4, u)), (.0, 1.5, lerp(1.12, 1.18, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_medal(S, T):
    """This volcano is my best employee! Burghi on tiptoe pins a gold star with a red ribbon to the black slope; the island is so proud that she grows a little; a small happy spark."""
    h, tick = beach("lemon", 1.15, 31)
    BY = I.Baby((.72, 2.3, -.08), 1.75)
    b = I.burghi()
    ST = K.empty("st", (0, 0, 0))
    P = [(.11 * (1 if i % 2 == 0 else .45) * math.sin(i * PI / 5), 0, .11 * (1 if i % 2 == 0 else .45) * math.cos(i * PI / 5)) for i in range(10)]
    K.mesh("st", P, [tuple(range(10))], I.GOLD(), ST, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .025
    K.prim("cube", "st", I.VERM(), ST, loc=(0, .012, .15), scale=(.045, .008, .08), size=2, bevel=.004)
    SP = W.Dots(120, (1, .55, .08), 2.4, "sp")
    d = np.random.default_rng(3).random((120, 4))
    I.key(1.4, (0, 1.6, 1.1))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .15, .42))
        pr = ease(seg(u, .50, .70))
        BY.act(lt, (-.8, lerp(.2, .8, pr)), 1. - .25 * pr, .7 * pr, .9 * pr)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, lerp(-1.0, -.62, k), 1.25, .75, z=h(-.6, 1.25) + .03 + .10 * k, look=(.7, .1), wide=.5, brow=.4, nod=-.08, tilt=.06 * s, arms=(lerp(1.2, 1.85, k), 1.0 + 1.6 * seg(u, .55, .65)), blink=lt - 1.1)
        bpy.context.view_layer.update()
        p0 = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.03, -.02, .05))
        p1 = BY.E.matrix_world @ Vector((-.42, -.52, .36))
        ST.location = p0 if u < .44 else p1
        ST.rotation_euler = (-.35, .10 * math.sin(lt * 5), -.35)
        g = np.clip(seg(u, .66, 1.) * 1.5 - .4 * d[:, 0], 0, 1)
        a = 6.283 * d[:, 1]
        SP.set(np.column_stack([.72 + .5 * g * np.cos(a) * d[:, 2], 2.3 + .4 * g * np.sin(a), 1.45 + 1.2 * g - .9 * g * g]), .018 * (g > 0) * (1 - g) + 1e-5)
        cam((lerp(-1.1, .75, ease(u)), lerp(-1.75, -1.45, u), lerp(1.0, 1.25, u)), (.10, 1.7, lerp(.98, 1.05, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_sign(S, T):
    """After a week came her neighbours with a sign with another name. Seven fishermen in oilskins carry a long plank over their heads up the beach, step in step like a centipede; the last one is too short and hangs on it."""
    h, tick = beach("mist", 1.2, 32)
    SG = K.empty("sg", (0, 0, 0))
    K.prim("cube", "sg", A.WOOD(), SG, loc=(0, 0, 0), scale=(2.35, .025, .26), size=2, bevel=.015)
    K.prim("cube", "sg", A.CREAM(), SG, loc=(0, -.028, 0), scale=(2.22, .006, .19), size=2, bevel=.004)
    q = random.Random(5)
    x = -1.95
    while x < 1.8:                                                                # brush strokes, no word: nobody reads it aloud
        w_ = q.uniform(.16, .42)
        K.tube("sk", [(x, -.040, q.uniform(-.06, .02)), (x + w_ * .5, -.040, q.uniform(-.02, .09)), (x + w_, -.040, q.uniform(-.06, .03))], .024, A.INK(), SG, [.6, 1, .5])
        x += w_ + .10
    P = []
    for i in range(7):
        c = ((.62, .34, .03), (.05, .22, .12), (.50, .12, .02))[i % 3]
        P.append(A.Man((0, 0, 0), 0, c, hat=("cap", "scarf", "ear", None)[i % 4], beard=((.12, .06, .02), None, (.5, .34, .16), (.40, .16, .04))[i % 4], s=.95 if i < 6 else .72))
    I.key(1.4, (0, 3, 1.2))
    K.light("AREA", (-3, .5, 4), 260, (1, .84, .54), 1.8, (0, 4, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        cx = lerp(-2.6, .9, u)
        ph = lt * 6.2
        SG.location, SG.rotation_euler = (cx, 3.85, h(cx, 4) + 1.98 + .03 * abs(math.sin(ph))), (0, .015 * math.sin(ph), 0)
        for i, m in enumerate(P):
            x = cx + 2.0 - .66 * i
            hang = i == 6
            m.E.location.x, m.E.location.y = x, 4.0
            m.z0 = h(x, 4.0) + (.42 if hang else 0)
            m.E.rotation_euler.z = PI / 2 - .55
            m.walk(ph + (0 if i % 2 else PI) * 0 + .5 * i, 1. if not hang else 1.3)
            for s in (-1, 1):
                m.arm(s, (s * .20, .02, 1.88 / 1 if not hang else 1.95))
            m.look(.3, .1, 1)
        cam((lerp(-2.4, 1.5, ease(u)), lerp(-1.4, -.7, u), lerp(1.05, 1.45, u)), (lerp(-1.3, .6, u), 4, lerp(1.10, 1.22, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_taste(S, T):
    """And did it like the name? Burghi leans on the slope like on a bar counter and asks; the island reads the back of the sign which stands before her, reads it again; one eye narrows."""
    h, tick = beach("lemon", 1.1, 33)
    BY = I.Baby((.55, 2.6, -.08), 1.95)
    b = I.burghi()
    SG = K.empty("sg", (1.95, 1.15, .82))
    SG.rotation_euler = (0, -.06, -.95 + PI)
    K.prim("cube", "sg", A.WOOD(), SG, scale=(.62, .025, .22), size=2, bevel=.015)
    for x in (-.4, .4):
        K.prim("cube", "sg", A.WOOD(), SG, loc=(x, .03, -.40), scale=(.035, .025, .52), size=2, bevel=.006)
    I.key(1.4, (0, 1.6, 1.1))

    def anim(t, lt, u):
        tick(t)
        sc = math.sin(lt * 2.6)
        BY.act(lt, (.9, -.1 + .1 * sc) if u < .72 else (-.6, .2), 1. - .55 * ease(seg(u, .5, .62)), .12, .15 * seg(u, .6, .7) * abs(math.sin(lt * 15)))
        s = math.sin(lt * 3.4)
        bu(T, t, lt, b, -.78, 1.75, .55, z=h(-.8, 1.7) + .03, look=(.8, .2), wide=.5, brow=.7, tilt=.16 + .04 * s, arms=(1.75, .7 + .3 * s), blink=lt - 1.0)
        cam((lerp(.85, -.35, ease(u)), lerp(-1.75, -1.45, u), lerp(1.25, 1.10, u)), (.30, 1.9, lerp(.98, 1.0, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_rain(S, T):
    """It rained stones on them and they fled! From above: the sign with fourteen legs races down to the water, the plank as a roof, stones bounce off it: tock, tock, tock; Ziad and Burghi share one barrel to look out of."""
    h, tick = beach("lemon", 1.1, 34)
    SG = K.empty("sg", (0, 0, 0))
    K.prim("cube", "sg", A.WOOD(), SG, scale=(2.35, .30, .030), size=2, bevel=.015)
    P = [A.Man((0, 0, 0), 0, ((.62, .34, .03), (.05, .22, .12), (.50, .12, .02))[i % 3], hat=("cap", "scarf", "ear", None)[i % 4], beard=((.12, .06, .02), None, (.5, .34, .16), (.40, .16, .04))[i % 4], s=.95 if i < 6 else .75) for i in range(7)]
    q = random.Random(4)
    RK = [(M.chunk(None, q.uniform(.05, .15), i, I.LAVA(), .8, 3), q.uniform(-2.3, 2.3), q.uniform(-.28, .28), q.random(), q.uniform(-1, 1)) for i in range(34)]
    RB = [(M.chunk(None, q.uniform(.05, .15), i + 50, I.LAVA(), .8, 3), q.uniform(-4, 4), q.uniform(2.2, 8), q.random()) for i in range(30)]
    AS = W.Dots(3000, (.10, .085, .062), .0, "as")
    d = np.random.default_rng(3).random((3000, 4))
    I.key(1.5, (0, 3, 1.2))

    def anim(t, lt, u):
        tick(t)
        cx, cy = lerp(2.6, -3.6, u), 4.0 + .2 * math.sin(lt * 5)
        yw = .10 * math.sin(lt * 4)
        ph = lt * 13
        zz = h(cx, 4) + 1.92
        SG.location, SG.rotation_euler = (cx, cy, zz + .03 * abs(math.sin(ph))), (0, .03 * math.sin(ph * .5), yw)
        for i, m in enumerate(P):
            o = 2.0 - .66 * i
            x, y = cx + o * math.cos(yw), cy + o * math.sin(yw)
            m.E.location.x, m.E.location.y = x, y
            m.z0 = h(x, y)
            m.E.rotation_euler = (.10, 0, -PI / 2 + .3 + yw)
            m.walk(ph + .9 * i, 1.2)
            for s in (-1, 1):
                m.arm(s, (s * .22, .0, 1.84))
            m.look(.2, .2, 1.3, .8)
        for o, x, y, p, v in RK:
            g = (lt * 1.0 + p) % 1.0
            if g < .5:
                o.location = (cx + x, cy + y, zz + .05 + 8 * (.5 - g))
            else:
                f = (g - .5) * 2
                o.location = (cx + x + v * .9 * f, cy + y - .8 * f, zz + .05 + 1.1 * f - 2.9 * f * f)
            o.rotation_euler = (g * 9 + p, g * 7, 0)
        for o, x, y, p in RB:
            g = (lt * .9 + p) % 1.0
            o.location = (x, y, h(x, y) + .04 + max(0, 5 * (1 - 1.5 * g)))
        g = (d[:, 0] + lt * .5) % 1
        AS.set(np.column_stack([-7 + 14 * d[:, 1], .5 + 9 * d[:, 2], 6 * (1 - g)]), .006 + .012 * d[:, 3])
        cam((lerp(1.6, -1.9, ease(u)), lerp(-1.6, -1.1, u), lerp(2.5, 1.7, u)), (lerp(1.2, -1.8, ease(u)), 4, lerp(.95, 1.1, u)), 23, roll=lerp(.08, -.08, u))
        return {}
    return anim
