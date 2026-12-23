"""FILM 8, scene 3: the pipe. A slide of neon rings, a smell of fish, a loop, and a bottleneck that is narrower than a robot's head.

Lines: 0 B I don't like pipes! | 1 Z imagine it is a fun fair! | 2 B a dark fair... and it smells of fish! | 3 Z perhaps he did not know what was at the end of the pipe. and he went in! | 4 B he is very brave... or very hungry! | (2 s: bang) | 5 B Ziad... I am stuck! | 6 Z because your head is made of metal |
7 B and he? a basketball, in a water pipe?! how? | 8 Z I will show you. but... first... | 9 B first get me out! | (2 s: pop)
The arm of Inky: carries Burghi's torch round the bend; takes his whistle at the end.
"""
import math
import random

try:
    import aqua as A
    import bpy
    import cast as C
    import kit as K
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_scream", "s_loop", "s_bang", "s_cork")
SOURCES = []
OR, AQ_ = (1, .42, .06), (.04, .70, .85)
CO = ((1, .42, .06), (.04, .70, .85), (1, .72, .08), (.10, .75, .40))


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_scream)), dict(t0=w(1) - .3, f=live(s_park)), dict(t0=w(2) - .3, f=live(s_dark)), dict(t0=w(3) - .3, f=live(s_bend)), dict(t0=w(4) - .3, f=live(s_loop)), dict(t0=T.we(4) + .25, f=live(s_bang)),
            dict(t0=w(5) - .3, f=live(s_stuck)), dict(t0=w(6) - .3, f=live(s_clang)), dict(t0=w(7) - .3, f=live(s_test)), dict(t0=w(8) - .3, f=live(s_water)), dict(t0=w(9) - .3, f=live(s_please)), dict(t0=T.we(9) + .15, f=live(s_cork))]


class Pipe:
    """The slide: a tube along f(s) (s in metres) with rings of light. at(s) gives the frame of a rider."""

    def __init__(self, f, L=40., r=1.0, es=1.1, n=300, m=30, step=1.5, wall=(.02, .12, .17), cols=CO, alpha=1., water=True):
        self.f, self.r = f, r
        S_ = np.linspace(0, L, n)
        P = np.array([f(s) for s in S_])
        TT = np.gradient(P, axis=0)
        TT /= np.linalg.norm(TT, axis=1, keepdims=True)
        up = np.zeros_like(TT)
        u = np.array((0, 0, 1.))
        for i in range(n):                                                               # carry the frame along: loops keep their floor
            u = u - TT[i] * (u @ TT[i])
            u /= np.linalg.norm(u)
            up[i] = u
        si = np.cross(TT, up)
        self.S, self.P, self.T, self.U, self.V = S_, P, TT, up, si
        a = np.arange(m) * 2 * PI / m
        v = (P[:, None] + r * (np.cos(a)[None, :, None] * si[:, None] + np.sin(a)[None, :, None] * up[:, None])).reshape(-1, 3)
        K.mesh("pipe", v, [(i * m + k, i * m + (k + 1) % m, (i + 1) * m + (k + 1) % m, (i + 1) * m + k) for i in range(n - 1) for k in range(m)], K.pbr("pwl", wall, .16, coat=1., bump=.10, bscale=6, alpha=alpha))
        ms = [K.pbr("prg%d" % i, c, .3, emit=c, es=es) for i, c in enumerate(cols)]
        for j in range(int(L / step)):
            p, T_, U, V_ = self.frame(j * step + .4)
            o = K.prim("torus", "ring", ms[j % len(ms)], None, major_radius=r * .985, minor_radius=.030, major_segments=64)
            o.matrix_world = self.mat(p, T_, U, V_) @ Matrix.Rotation(PI / 2, 4, "X")
        if water:                                                                         # a stream along the floor
            wv = []
            for i in range(n):
                for k in range(7):
                    q = -PI / 2 + (k - 3) / 3 * .52
                    wv.append(P[i] + (r * .985 if abs(k - 3) == 3 else r * .90) * (math.cos(q) * si[i] + math.sin(q) * up[i]))
            self.W = K.mesh("stream", wv, [(i * 7 + k, i * 7 + k + 1, (i + 1) * 7 + k + 1, (i + 1) * 7 + k) for i in range(n - 1) for k in range(6)], K.pbr("strm", (.10, .62, .80), .03, coat=1., bump=.6, bscale=7, alpha=.75))

    def frame(self, s):
        g = lambda X: np.array([np.interp(s, self.S, X[:, i]) for i in range(3)])
        return g(self.P), g(self.T), g(self.U), g(self.V)

    @staticmethod
    def mat(p, T_, U, V_):
        """x = side, y = -along (a rider faces where he goes), z = up."""
        m = Matrix.Identity(4)
        for i in range(3):
            m[i][0], m[i][1], m[i][2], m[i][3] = V_[i] * -1, -T_[i], U[i], p[i]
        return m

    def at(self, s, h=0., side=0.):
        p, T_, U, V_ = self.frame(s)
        return self.mat(p + U * (h - self.r) + V_ * side, T_, U, V_)

    def look(self, s, off=(0, 0, 0)):
        """A point in the pipe: s along, off = (side, along, up from the axis)."""
        p, T_, U, V_ = self.frame(s)
        return tuple(p + V_ * off[0] + T_ * off[1] + U * off[2])


def bend(s):
    """Down and round, always turning."""
    return (3.2 * math.sin(s * .13), s * .86, -s * .22 + .8 * math.sin(s * .21))


def rider(o, P, s, h, side=0., rx=0., rz=0., k=1.):
    o.rotation_mode = "XYZ"
    o.matrix_world = P.at(s, h, side) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(rx, 4, "X") @ Matrix.Scale(k, 4)


def spray(n=40, seed=1, r=(.012, .04)):
    q = random.Random(seed)
    m = K.pbr("wtr", (.85, .97, 1), .03, coat=1.)
    L = [(K.prim("ico_sphere", "sp", m, None, subdivisions=2, radius=q.uniform(*r)), q.uniform(-1, 1), q.random(), q.uniform(.5, 1.2)) for _ in range(n)]

    def f(t, P, s, back=1.6, hi=.9):
        for o, a, p, v in L:
            k = (t * 1.9 * v + p) % 1
            o.location = P.look(s - back * k, (a * (.15 + .7 * k), 0, -P.r * .92 + hi * 4 * k * (1 - k) * v * .8))
    return f


def ridelights(col=(1, .82, .62)):
    a, b = K.light("AREA", (0, 0, 0), 46, col, .9), K.light("AREA", (0, 0, 0), 40, (.25, .80, 1), .9)

    def f(P, s, c):
        """c = where the camera is; the warm light sits over its shoulder, the cold one behind the riders."""
        for l, q in ((a, Vector(c) + Vector((.3, 0, .35))), (b, Vector(P.look(s - 1.9, (.2, 0, .6))))):
            l.location = q
            l.rotation_euler = (Vector(P.look(s, (0, 0, -.2))) - q).to_track_quat("-Z", "Y").to_euler()
    return f


def s_scream(S, T):
    """He comes round the bend on his wheel, backwards, forwards, arms in the air."""
    K.world((.003, .02, .035), 1)
    P = Pipe(bend, 44, 1.05)
    b = A.burghi(hat=False)
    sp, L = spray(46), ridelights()

    def anim(t, lt, u):
        s = 9 + 6.2 * lt
        rider(b, P, s, .16 + .06 * math.sin(lt * 9), .35 * math.sin(lt * 3.4), -.25, .5 * math.sin(lt * 2.6))
        C.act(t, max(.35, T.amp(t, "B")), look=(.3 * math.sin(lt * 7), .1), wide=1, brow=-1, tilt=.18 * math.sin(lt * 6), arms=(2.7 + .3 * math.sin(lt * 17), 2.7 - .3 * math.sin(lt * 17)))
        sp(t, P, s)
        d = lerp(3.4, 2.1, ease(u))
        c = P.look(s + d, (.35 * math.cos(lt * 1.3), 0, .28))
        L(P, s, c)
        cam(c, P.look(s, (0, 0, .02)), 23, roll=.30 * math.sin(lt * 1.9))
        return {}
    return anim


def s_park(S, T):
    """Ziad lies on his back with his hands behind his head, as if he had bought a ticket. Burghi passes him, upside down."""
    K.world((.003, .02, .035), 1)
    P = Pipe(bend, 44, 1.05, 1.3)
    z, b = A.ziad(), A.burghi(hat=False)
    sp, L = spray(46, 2), ridelights()

    def anim(t, lt, u):
        s = 8 + 6.0 * lt
        rider(z, P, s + .25, .26, -.34, -1.02, .10 * math.sin(lt * 2))
        hands(z, UP, ((.62, -.25, 1.72 + .1 * math.sin(lt * 5), .1, .2), (-.40, -.30, 1.62, .1, .3)), 1)
        K.face(z, brows=.6, lids=.10, jaw=T.amp(t, "Z"), pitch=.42, yaw=-.12, blink=lt - .9)
        S3.wear(z)
        a = PI * ease(seg(lt, .2, 1.0)) * 1.0
        p, T_, U, V_ = P.frame(s - 1.25)
        m = P.at(s - 1.25, 0, 0)
        b.matrix_world = Matrix.Translation(Vector(p)) @ (m.to_3x3().to_4x4()) @ Matrix.Rotation(a * .75, 4, "Y") @ Matrix.Translation((0, 0, -P.r + .14)) @ Matrix.Rotation(-.2, 4, "X") @ Matrix.Scale(.85, 4)
        C.act(t, 0, look=(-.4, -.2), wide=1, brow=-1, arms=(2.6, 2.6 + .3 * math.sin(lt * 15)))
        sp(t, P, s)
        c = P.look(s + lerp(3.2, 2.5, u), (-.30 * math.cos(lt * 1.2), 0, .22))
        L(P, s, c)
        cam(c, P.look(s - .3, (0, 0, -.02)), 23, roll=-.22 * math.sin(lt * 1.7))
        return {}
    return anim


def bones(par=None, s=1.):
    """What is left of somebody's lunch: a fish skeleton."""
    E = K.empty("bns", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("bnm", (.92, .88, .74), .6, bump=.2, bscale=20)
    K.tube("bn", [(-.22, 0, 0), (.0, 0, .02), (.26, 0, 0)], .012, m, E)
    for i in range(6):
        h = .10 * math.sin(PI * (i + 1) / 7.5) + .02
        K.tube("bn", [(-.13 + .06 * i + .02, 0, h), (-.13 + .06 * i, 0, 0), (-.13 + .06 * i + .02, 0, -h)], .007, m, E)
    K.prim("uv_sphere", "bn", m, E, loc=(-.27, 0, 0), scale=(.085, .035, .065), segments=30, ring_count=20)
    K.prim("uv_sphere", "bn", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(-.285, -.030, .012), segments=20, ring_count=12, radius=.018)
    K.mesh("bn", [(.24, 0, 0), (.35, 0, .09), (.32, 0, 0), (.35, 0, -.09)], [(0, 1, 2), (0, 2, 3)], m, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .01
    return E


def s_dark(S, T):
    """The lamps are out here. One torch, two eyes, a fish skeleton that looks surprised, and a green smell."""
    K.world((.002, .012, .02), 1)
    P = Pipe(bend, 44, 1.05, .10)
    b = A.burghi(hat=False)
    B = bones(None, 1.5)
    TR = K.empty("tr", (0, 0, 0))
    K.tube("t", [(0, 0, -.10), (0, 0, .06), (0, 0, .11)], .035, K.pbr("trr", A.PINK, .35, coat=.6), TR, [1, 1, 1.5])
    K.prim("uv_sphere", "t", K.pbr("trl", (1, .95, .8), .2, emit=(1, .9, .65), es=9.), TR, loc=(0, 0, .12), scale=(.045, .045, .02))
    sm = K.pbr("sml", (.35, .75, .10), .6, emit=(.22, .60, .04), es=.5, alpha=.55)
    SM = [(K.tube("sm", [(0, 0, 0), (.05, 0, .10), (-.05, 0, .20), (.04, 0, .32)], .016, sm, None, [.4, 1, 1, .2]), i) for i in range(7)]
    SP = K.light("SPOT", (0, 0, 0), 420, (1, .93, .75), .03, angle=50, blend=.5)
    F = K.light("AREA", (0, 0, 0), 15, (1, .80, .55), .6)
    F2 = K.light("AREA", (0, 0, 0), 26, (.15, .65, 1), .8)
    nw = len(T.lines[2]["words"])
    a = T.w(2, min(2, nw - 1)) - T.w(2) + .1

    def anim(t, lt, u):
        s = 9 + 3.6 * lt
        rider(b, P, s, .14, .28, -.12, .35 + .1 * math.sin(lt * 4))
        g = ease(seg(lt, a - .3, a + .2))
        C.act(t, T.amp(t, "B"), look=(-.7, .2), wide=lerp(.7, 1, g), brow=lerp(-.5, -1, g), tilt=.08 * math.sin(lt * 9), arms=(1.3, 1.9), blink=lt - .7)
        fs = s + lerp(4.5, .95, ease(seg(lt, a - .7, a + .3)))
        B.matrix_world = P.at(fs, .78 + .05 * math.sin(lt * 5), -.42) @ Matrix.Rotation(PI * .15 + .3 * math.sin(lt * 2), 4, "Z") @ Matrix.Rotation(.3 * math.sin(lt * 3), 4, "Y") @ Matrix.Scale(1.5, 4)
        for o, i in SM:
            q = (lt * .7 + i / 7) % 1
            o.location = Vector(P.look(fs - .1, (.42 - .22 * (i % 3) + .1, 0, -.15 + .55 * q)))
            o.scale = (1, 1, .6 + .6 * q)
            o.rotation_euler = (0, 0, i)
            o.hide_render = g < .4 or q > .9
        bpy.context.view_layer.update()
        h = max((bpy.data.objects["b_hand.%d" % q].matrix_world.translation.copy() for q in (1, -1)), key=lambda v: v.z)
        tg = Vector(P.look(fs + .4, (.3, 0, -.25)))
        TR.location, TR.rotation_euler = h, (tg - h).to_track_quat("Z", "Y").to_euler()
        SP.location, SP.rotation_euler = h, (tg - h).to_track_quat("-Z", "Y").to_euler()
        c = P.look(s + lerp(3.3, 2.7, u), (.28, 0, .10))
        for l, q in ((F, Vector(c) + Vector((0, 0, .3))), (F2, Vector(P.look(s - 1.6, (0, 0, .5))))):
            l.location = q
            l.rotation_euler = (Vector(P.look(s, (0, 0, 0))) - q).to_track_quat("-Z", "Y").to_euler()
        cam(c, P.look(s + .3, (0, 0, -.05)), 23, roll=.18 * math.sin(lt * 1.5))
        return {}
    return anim


def s_bend(S, T):
    """Ahead of them, just before every bend: the end of an orange arm, going round the corner. It has Burghi's torch."""
    K.world((.003, .02, .035), 1)
    P = Pipe(lambda s: (4.2 * math.sin(s * .20), s * .80, -s * .16), 48, 1.05, 1.0)
    z = A.ziad()
    L, sp = ridelights((.95, .85, .75)), spray(40, 5)
    AR = [Q.loose(None, r=.12, length=3.0, name="lb%d" % i) for i in range(3)]
    TR = K.empty("tr", (0, 0, 0))
    K.tube("t", [(0, 0, -.13), (0, 0, .08), (0, 0, .15)], .05, K.pbr("trr", A.PINK, .35, coat=.6), TR, [1, 1, 1.5])
    K.prim("uv_sphere", "t", K.pbr("trl", (1, .95, .8), .2, emit=(1, .9, .65), es=9.), TR, loc=(0, 0, .16), scale=(.06, .06, .03))
    G = K.light("POINT", (0, 0, 0), 60, (1, .8, .5), .2)

    def anim(t, lt, u):
        s = 8 + 5.0 * lt
        rider(z, P, s + .5, .10, -.50, -.75, .20, .92)
        hands(z, HANG, ((.30, -.62, 1.50, .1, .2), (-.42, -.30, 1.15, .1, .4)), 1)
        K.face(z, brows=.4, lids=.05, jaw=T.amp(t, "Z"), pitch=.35, yaw=-.25, blink=lt - 1.1)
        S3.wear(z)
        sp(t, P, s)
        a0 = s + 3.3 + 1.5 * ease(seg(lt, .4, 2.4))
        for i, q in enumerate(AR):                                                        # the arms trail behind him along the wall
            k = np.linspace(0, 1, Q.N)
            pt, un = [], []
            for x in k:
                an = PI * (.92 + .30 * i) + .35 * math.sin(lt * 5 + i * 2 - x * 5) * x
                rr = P.r * (.86 - .22 * x * (1 + math.sin(lt * 4 + i)) / 2)
                p, T_, U, V_ = P.frame(a0 + 1.6 - 3.0 * x)
                n_ = math.cos(an) * V_ + math.sin(an) * U
                pt.append(p + n_ * rr)
                un.append(n_)
            q.set(np.array(pt), np.array(un))
            if i == 1:
                e = Vector(pt[-3])
                d = Vector(pt[-6]) - e
        TR.location, TR.rotation_euler = e, (Vector(P.look(s, (0, 0, 0))) - e + Vector((.6 * math.sin(lt * 6), 0, .4 * math.sin(lt * 5)))).to_track_quat("Z", "Y").to_euler()
        G.location = Vector(P.look(a0 - 1.9, (.2, 0, .2)))
        c = P.look(s - lerp(1.7, 1.2, ease(u)), (.52, 0, .38))
        L(P, s + 1.2, c)
        cam(c, P.look(s + 2.4, (-.02, 0, -.10)), 21, roll=.25 * math.sin(lt * 1.6))
        return {}
    return anim


def s_loop(S, T):
    """A loop, of course. Seen from outside: a glass pipe in the dark, a thread of lights, and two small screams going round."""
    K.world((.01, .02, .06), 1)
    K.Fog(9, 30, (.015, .05, .12), .9)
    R0 = 1.75

    def f(s):
        c = 2 * PI * R0
        if s < 6:
            return (s - 6, 0, 0)
        if s < 6 + c:
            a = (s - 6) / R0
            return (R0 * math.sin(a), .85 * a / (2 * PI), R0 * (1 - math.cos(a)))
        return (s - 6 - c, .85, 0)
    P = Pipe(f, 6 + 2 * PI * R0 + 6, .60, 1.2, 420, 24, .74, (.35, .85, 1), CO, .13, False)
    z, b = A.ziad(), A.burghi(hat=False)
    q = random.Random(3)
    for i in range(60):
        K.prim("ico_sphere", "st", K.pbr("sta", (1, 1, 1), .5, emit=(.6, .85, 1), es=2.), None, loc=(q.uniform(-9, 9), q.uniform(6, 12), q.uniform(-3, 7)), subdivisions=1, radius=q.uniform(.015, .04))
    K.light("AREA", (-3, -5, 4), 330, (1, .86, .68), 1.8, (0, 0, 1.6))
    K.light("AREA", (3.5, 3, 4), 260, (.25, .8, 1), 1.8, (0, 0, 1.6))
    d = T.we(4) + .25 - T.w(4) + .3
    PL = K.light("POINT", (0, 0, 0), 55, (1, .88, .72), .3)

    def anim(t, lt, u):
        s = lerp(3.4, 6 + 2 * PI * R0 + 2.6, lt / d)
        rider(b, P, s, .04, 0, -.10, -.6, .80)
        C.act(t, T.amp(t, "B"), look=(-.3, .1), wide=1, brow=-1, tilt=.1 * math.sin(lt * 14), arms=(2.6, 2.6))
        rider(z, P, s - 1.35, .08, 0, -.45, -.6, .62)
        hands(z, UP, UP, 1)
        K.face(z, brows=.8, lids=0, jaw=.5)
        S3.wear(z)
        p = P.look(s - .6, (0, 0, 0))
        PL.location = (p[0] * .6, -1.5, .6 + p[2] * .7)
        cam((lerp(-2.2, 1.7, ease(u)), lerp(-4.4, -4.0, u), lerp(1.1, 1.9, u)), (p[0] * .75, .3, .3 * 1.6 + p[2] * .68), 25, roll=.10 * math.sin(lt * 1.4))
        return {}
    return anim


def neck(s0=0., r0=1.05, r1=.36, L=9.):
    """The pipe gets narrow: a funnel with rings. The narrow part starts at y = 0."""
    prof = [(r0, -L), (r0, -2.2), (r0 * .92, -1.5), (r0 * .62, -.7), (r1 * 1.15, -.15), (r1, .1), (r1, 5.)]
    E = K.empty("nk", (0, 0, 1.05))
    E.rotation_euler = (-PI / 2, 0, 0)                                                   # local z runs along +y
    V.lathe("nk", prof, K.pbr("pwl", (.02, .12, .17), .22, coat=.8, bump=.10, bscale=6), E, n=70)
    R_ = []
    for i in range(12):
        y = -7.5 + i * .82
        r = np.interp(y, [p[1] for p in prof], [p[0] for p in prof])
        c = CO[i % 4]
        o = K.prim("torus", "nr", K.pbr("prg%d" % (i % 4), c, .3, emit=c, es=1.0), E, loc=(0, 0, y), major_radius=r * .975, minor_radius=.028, major_segments=70)
        R_.append(o)
    return E


def necklights(k=1.):
    K.light("AREA", (-.5, -3.6, 1.7), 40 * k, (1, .84, .62), .8, (0, -.4, 1.05))
    K.light("AREA", (.7, -1.6, .35), 18 * k, (.25, .8, 1), .6, (0, -.3, 1.1))
    K.light("AREA", (0, -2.4, 1.95), 22 * k, (1, .6, .25), .6, (0, -.4, 1.0))


def s_bang(S, T):
    """BANG. The pipe is narrow here, and his head is not."""
    K.world((.003, .02, .035), 1)
    neck()
    necklights(1.1)
    b = A.burghi(hat=False)
    ST = [(K.prim("cone", "sr", K.pbr("srs", (1, .75, .1), .3, emit=(1, .60, .05), es=2.), None, radius1=.05, radius2=0, depth=.14, vertices=4), i) for i in range(10)]

    def anim(t, lt, u):
        y = lerp(-5.2, -.48, min(1, (lt / .38) ** 1.4))
        hit = max(0, lt - .38)
        q = math.exp(-hit * 6) * math.sin(hit * 46) * (hit > 0)
        b.location, b.rotation_euler = (0, y, .60 + .02 * q), (1.45, .0, .3 * q)            # head first, wheel towards us
        b.location = (0, y - .55, 1.05 - .12)
        C.act(t, 0, look=(0, 0), wide=1, brow=-1, arms=(.5 + 1.2 * abs(q), .5 + 1.2 * abs(q)))
        for o, i in ST:
            a = 2 * PI * i / 10
            k = ease(seg(hit, 0, .30))
            o.location = (.95 * k * math.cos(a), -.75 - .25 * k, 1.05 + .85 * k * math.sin(a))
            o.rotation_euler = (0, PI / 2 - a, 0)
            o.hide_render = not 0 < hit < .55
        cam((.25 + .06 * q, lerp(-3.7, -3.2, u), 1.25 + .07 * q), (0, -.4, 1.05), 24, roll=.12 + .15 * q)
        return {}
    return anim


def mouthring(col=(.02, .12, .17), r=.52):
    """From the other side: a wall with a round hole that is a little too small."""
    K.world((.004, .03, .05), 1)
    m = K.pbr("mrw", col, .25, coat=.8, bump=.14, bscale=5)
    V.lathe("mr", [(r, .4), (r * 1.02, .06), (r * 1.12, .0), (2.2, .02), (4.5, .3)], m, None, n=90).rotation_euler = (PI / 2, 0, 0)
    for i, (k, c) in enumerate(((1.12, 0), (1.65, 1), (2.4, 2), (3.4, 3))):
        K.prim("torus", "mr", K.pbr("prg%d" % c, CO[c], .3, emit=CO[c], es=.9), None, loc=(0, -.03, 0), rot=(PI / 2, 0, 0), major_radius=r * k, minor_radius=.030, major_segments=90)


def only_head(b):
    """The wall hides the rest of him."""
    H = bpy.data.objects["b_head"]
    keep = set(H.children_recursive) | {H}
    for o in b.children_recursive:
        if o not in keep:
            o.hide_render = True
    H.scale = (1.14, 1.14, 1.22)


def s_stuck(S, T):
    """The other side of the bottleneck: a round frame, and his face fills it like a picture."""
    mouthring(r=.37)
    b = A.burghi(hat=False)
    only_head(b)
    K.light("AREA", (-.2, -1.7, .5), 16, (1, .90, .76), .5, (0, 0, 0))
    dr = K.pbr("wtr", (.85, .97, 1), .03, coat=1.)
    DP = [(K.prim("uv_sphere", "dp", dr, None, segments=20, ring_count=12, radius=.020), i) for i in range(5)]
    K.light("AREA", (-1.4, -2.4, 1.2), 70, (1, .84, .62), .8, (0, 0, 0))
    K.light("AREA", (1.6, -1.8, -.6), 40, (.25, .8, 1), .8, (0, 0, 0))
    nw = len(T.lines[5]["words"])
    a = T.w(5, nw - 1) - T.w(5) + .3

    def anim(t, lt, u):
        p = max(0, math.sin(lt * 7)) ** 3 * (lt < a)                                       # he pushes; nothing moves
        place(b, 0, -.02 - .05 * p, -1.26 + .02 * math.sin(lt * 7), 0)
        C.act(t, T.amp(t, "B"), look=(lerp(-.6, .1, seg(lt, .4, .7)) if lt < a else 0, lerp(.3, -.1, u)), wide=.4 + .6 * p, brow=-1, tilt=.10 * math.sin(lt * 3.2), arms=(0, 0), blink=lt % 1.5 - 1.1)
        for o, i in DP:
            h = (lt * .8 + i / 5) % 1
            o.location, o.scale = (-.34 + .17 * i, -.14, .43 - 1.3 * h * h), (.8, .8, 1.5)
        cam((lerp(1.0, -.35, ease(u)), lerp(-2.3, -1.9, u), lerp(-.35, .20, u)), (0, 0, .0), 27, roll=lerp(-.20, .07, ease(u)))
        return {}
    return anim


def s_clang(S, T):
    """Ziad knocks on him. It sounds like a kettle."""
    K.world((.003, .02, .035), 1)
    neck()
    necklights(1.2)
    b = A.burghi(hat=False)
    z = A.ziad((-.42, -1.75, .02), -.62)
    rg = K.pbr("snr", (.25, .9, 1), .2, emit=(.10, .75, 1), es=1.4)
    R = [(K.prim("torus", "sr", rg, None, major_radius=.20, minor_radius=.010, major_segments=50), i) for i in range(3)]
    nw = len(T.lines[6]["words"])
    a = T.w(6, nw - 1) - T.w(6) + .25

    def anim(t, lt, u):
        b.location, b.rotation_euler = (.12, -1.02, .93), (1.45, 0, .12 * math.sin(lt * 9))
        C.act(t, 0, arms=(.8 + .5 * math.sin(lt * 10), .8 - .5 * math.sin(lt * 10)))
        kn = sum(math.exp(-((lt - a - .22 * i) / .05) ** 2) for i in (0, 1, 2))
        hands(z, HANG, ((.48, lerp(-.36, -.48, kn), 1.10, .5, 1.6), (-.30, -.34, 1.02, .2, .8)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.1, lids=.22, jaw=T.amp(t, "Z"), yaw=lerp(-.55, .25, seg(lt, .3, .6)), pitch=.12, blink=lt - .9)
        S3.wear(z)
        for o, i in R:
            k = seg(lt, a + .22 * i, a + .22 * i + .45)
            o.location, o.rotation_euler, o.scale = (.12, -1.35, 1.05), (PI / 2, 0, 0), (.6 + 2.2 * k,) * 3
            o.hide_render = not 0 < k < 1
        cam((lerp(.75, .25, ease(u)), lerp(-4.2, -3.9, u), lerp(1.65, 1.35, u)), (-.10, -1.0, lerp(1.10, 1.14, u)), 24, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_test(S, T):
    """His thought: a ball against a hole. It bounces. It bounces. It opens its eyes, turns to jelly, and slips through."""
    import f801_empty as F1
    K.world((.02, .17, .19), 1)
    mouthring((.03, .26, .28), .36)
    B = F1.ball(None, .56)
    I = Q.Octo(.95)
    K.light("AREA", (-1.8, -3.0, 2.0), 170, (1, .86, .66), 1.2, (0, -.2, 0))
    K.light("AREA", (2.0, -1.8, -.8), 80, (.25, .8, 1), .9, (0, 0, 0))
    d = T.w(8) - T.w(7)
    a = d * .52

    def anim(t, lt, u):
        h = abs(math.sin(lt * 5.2))
        hit = max(0, 1 - h * 3)
        k = ease(seg(lt, a - .1, a + .12))
        B.location, B.rotation_euler = (.05 * math.sin(lt * 7), -.58 - 1.0 * h, .02 + .25 * h), (lt * 4, .2, lt * 2)
        B.scale = (max(.001, (1 - k) * (1 + .12 * hit)), max(.001, (1 - k) * (1 - .25 * hit)), max(.001, (1 - k) * (1 + .12 * hit)))
        j = ease(seg(lt, a + .25, d - .1))
        s = 1 - .52 * math.sin(PI * min(1, j * .9))
        I.R.location, I.R.rotation_euler = (0, lerp(-1.05, .55, j), -.42), (lerp(0, -1.2, j), 0, 0)
        I.R.scale = (.95 * k * s + .001, .95 * k * (1 + .5 * (1 - s)) + .001, .95 * k * s + .001)
        I.pose(t, look=(0, .1), wide=.5 * (1 - j), lid=.1 + .3 * j, low=.3, tilt=.35, arms={i: dict(up=.3 + .3 * math.sin(lt * 5 + i), curl=.2 * math.sin(lt * 4 + i), first=-.6 + 1.2 * j, wave=.6, floor=False, len=.8) for i in range(8)})
        cam((lerp(-1.9, .9, ease(u)), lerp(-3.4, -3.7, u), lerp(.9, .3, u)), (0, -.2, .05), 26, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_water(S, T):
    """"I will show you, but first..." He looks over his shoulder. The pipe behind them is no longer empty."""
    K.world((.003, .02, .035), 1)
    P = Pipe(lambda s: (0, s, 1.05), 16, 1.05, 1.0)
    z = A.ziad((.05, 8.5, .02), PI)
    wv = K.pbr("wvw", (.04, .50, .70), .05, coat=1., bump=.5, bscale=6)
    n = 40
    W = K.mesh("wv", [(0, 0, 0)] * (n * 24), [(i * 24 + k, i * 24 + (k + 1) % 24, (i + 1) * 24 + (k + 1) % 24, (i + 1) * 24 + k) for i in range(n - 1) for k in range(24)], wv)
    fo = K.pbr("fom", (.95, .99, 1), .8, sss=.3)
    q = random.Random(2)
    FO = [(K.prim("ico_sphere", "fo", fo, None, subdivisions=3, radius=q.uniform(.06, .17)), q.uniform(0, 2 * PI), math.sqrt(q.random()), q.random()) for _ in range(90)]
    A1, A2 = K.light("AREA", (.4, 11.2, 1.8), 46, (1, .84, .62), .8, (0, 8.4, 1.3)), K.light("AREA", (0, 6.6, 1.8), 34, (.25, .8, 1), .9, (0, 8.5, 1.3))
    nw = len(T.lines[8]["words"])
    a = T.w(8, min(1, nw - 1)) - T.w(8) + .3
    d = T.w(9) - T.w(8)

    def anim(t, lt, u):
        y1 = lerp(-1.5, 6.4, (lt / d) ** 1.3)
        co = []
        for i in range(n):
            y = y1 - 9 * (1 - i / (n - 1))
            r = 1.0 * math.sqrt(max(.0, min(1, (y1 - y) / .55))) + .02
            for k in range(24):
                b_ = 2 * PI * k / 24
                j = r * (1 + .05 * math.sin(3 * b_ + t * 9 + i))
                co += (j * math.cos(b_), y + .12 * math.sin(2 * b_ + t * 11), 1.05 + j * math.sin(b_))
        W.data.vertices.foreach_set("co", co)
        W.data.update()
        for o, b_, r, p in FO:
            w_ = b_ + 1.4 * t * (1 if p > .5 else -1)
            o.location = (.92 * r * math.cos(w_), y1 + .10 + .35 * p * math.sin(t * 9 + b_ * 3) - .4 * r * r, 1.05 + .92 * r * math.sin(w_))
        k = ease(seg(lt, a + .1, a + .45))
        z.rotation_euler.z = PI - .9 * k
        hands(z, HANG, ((.34, -.38, 1.26, .1, .5), (-.36, -.34, 1.12, .1, .6)), 1 - .6 * k)
        K.face(z, brows=lerp(.2, 1, k), lids=0, jaw=T.amp(t, "Z"), yaw=-.85 * k, blink=lt - .6)
        S3.wear(z)
        cam((lerp(-.35, .30, u), lerp(11.3, 11.0, u), lerp(1.35, 1.55, u)), (0, 8.3, 1.22), 24, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_please(S, T):
    """The frame again. The water has arrived: it comes out round his face in eight small fountains."""
    mouthring(r=.37)
    b = A.burghi(hat=False)
    only_head(b)
    K.light("AREA", (-.2, -1.7, .5), 16, (1, .90, .76), .5, (0, 0, 0))
    m = K.pbr("strm", (.25, .75, .92), .03, coat=1., alpha=.8)
    J = [K.tube("jt", [(0, 0, 0)] * 5, .028, m, None, [.8, 1, 1.1, 1, .5]) for _ in range(9)]
    q = random.Random(7)
    DP = [(K.prim("ico_sphere", "dp", K.pbr("wtr", (.85, .97, 1), .03, coat=1.), None, subdivisions=2, radius=q.uniform(.012, .03)), i % 9, q.random()) for i in range(60)]
    K.light("AREA", (-1.4, -2.4, 1.2), 75, (1, .84, .62), .8, (0, 0, 0))
    K.light("AREA", (1.6, -1.8, -.6), 45, (.25, .8, 1), .8, (0, 0, 0))

    def anim(t, lt, u):
        g = ease(seg(lt, .0, .5))
        place(b, .008 * math.sin(lt * 50), -.03 - .05 * u, -1.26, 0)
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(lt * 12), .2), wide=1, brow=-1, tilt=.05 * math.sin(lt * 33), arms=(0, 0))

        def pt(i, k):
            a_ = 2 * PI * (i + .5) / 9 + .06 * math.sin(lt * 12 + i)
            L = (.9 + .3 * math.sin(i * 2.3)) * g
            r = .37 + .55 * L * k
            return Vector((r * math.cos(a_), -.10 - 1.0 * L * k, r * math.sin(a_) - .85 * L * k * k))
        for i, o in enumerate(J):
            for j, p in enumerate(o.data.splines[0].bezier_points):
                p.co = pt(i, j / 4)
        for o, i, p in DP:
            k = (lt * 1.8 + p) % 1
            o.location = pt(i, k * 1.25) + Vector((.04 * math.sin(p * 40), 0, .04 * math.cos(p * 50)))
            o.hide_render = g < .4
        cam((lerp(-.9, .3, ease(u)), lerp(-2.7, -2.2, u), lerp(.4, .05, u)), (0, 0, -.04), 26, roll=lerp(.16, -.10, u))
        return {}
    return anim


def s_cork(S, T):
    """POP. He leaves the pipe like a cork; the water, Ziad, and one orange arm with a whistle follow."""
    K.world((.02, .10, .14), 1)
    K.Fog(10, 34, (.03, .16, .20), .9)
    wl = K.pbr("lbw", (.10, .45, .50), .35, coat=.5)
    for i in range(-6, 7):                                                                # a tiled laboratory wall from outside the pipe
        for j in range(-1, 6):
            if math.hypot(i * .72, j * .72 - 1.45) < .95:
                continue
            K.prim("cube", "lt", wl, None, loc=(i * .72, 2.0, j * .72), scale=(.345, .05, .345), size=2, bevel=.02)
    K.prim("cube", "lt", K.pbr("lbd", (.02, .08, .10), .8), None, loc=(0, 2.12, 1.4), scale=(6, .05, 4), size=2)
    K.prim("cylinder", "lh", K.pbr("blk", (.001, .002, .004), 1.), None, loc=(0, 1.98, 1.45), rot=(PI / 2, 0, 0), radius=.62, depth=.20, vertices=60)
    K.prim("torus", "lh", K.pbr("hcp", (1, .50, .16), .25, 1.), None, loc=(0, 1.86, 1.45), rot=(PI / 2, 0, 0), major_radius=.66, minor_radius=.09, major_segments=70)
    z, b = A.ziad(), A.burghi(hat=False)
    q = random.Random(9)
    m = K.pbr("wtr", (.85, .97, 1), .03, coat=1.)
    m2 = K.pbr("wv2", (.10, .62, .85), .04, coat=1.)
    DP = [(K.prim("ico_sphere", "dp", m if i % 3 else m2, None, subdivisions=3, radius=q.uniform(.02, .11)), q.uniform(0, 2 * PI), q.random(), q.uniform(.5, 1.2), q.random()) for i in range(150)]
    L = Q.loose(None, r=.11, length=2.0)
    WH = K.empty("wh", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "wh", go, WH, rot=(PI / 2, 0, 0), radius=.07, depth=.07, vertices=40, bevel=.01)
    K.prim("cube", "wh", go, WH, loc=(.09, 0, .045), scale=(.07, .03, .022), size=2, bevel=.006)
    K.light("AREA", (-3, -4, 4), 330, (1, .86, .66), 1.6, (0, .5, 1.4))
    K.light("AREA", (3.4, -2, 2), 170, (.25, .8, 1), 1.4, (0, .8, 1.4))
    a = .42

    def anim(t, lt, u):
        g = max(0, lt - a)
        sh = .03 * math.sin(lt * 60) * (lt < a)
        k = min(1, g / .75)
        b.location = (lerp(0, -.75, k) + sh, lerp(1.95, -1.35, k), lerp(.52, 1.05, k) + .75 * math.sin(PI * k * .9) - .55 * k)
        b.rotation_euler = (5.6 * k, .6 * k, .8 * k)
        C.act(t, .9 * (g > 0), look=(0, .2), wide=1, brow=-1, arms=(2.6, 2.6))
        k2 = min(1, max(0, g - .28) / .8)
        z.location = (lerp(0, .85, k2), lerp(2.3, -.55, k2), lerp(.35, .45, k2) + .7 * math.sin(PI * k2 * .9))
        z.rotation_euler = (-1.1 + 1.2 * k2, 0, -.5 * k2)
        hands(z, UP, UP, 1)
        K.face(z, brows=1, lids=0, jaw=.8)
        S3.wear(z)
        for o, an, r, v, p in DP:
            h = g * 1.25 * v - p * .55
            o.hide_render = h <= 0
            o.location = (r * .5 * math.cos(an) + h * 1.5 * math.cos(an) * r, 1.9 - 3.4 * h, 1.45 + r * .5 * math.sin(an) + h * (.4 + 1.3 * math.sin(an) * r) - 2.2 * h * h)
        j = ease(seg(g, .85, 1.25)) * (1 - ease(seg(g, 1.5, 1.95)))
        tip = Vector((.35, lerp(2.2, .45, j), 1.35 + .12 * math.sin(lt * 9)))
        L.set(*Q.reach((0, 3.2, 1.3), (0, -1, .1), tip, via=(.15, lerp(2.4, 1.2, j), 1.75), hook=.6, under=(0, 0, -1)))
        L.show(j > 0)
        WH.hide_render = j <= 0
        for o in WH.children:
            o.hide_render = j <= 0
        WH.location, WH.rotation_euler = tip + Vector((0, 0, -.10)), (0, .3 * math.sin(lt * 9), .3)
        cam((lerp(1.1, -.3, ease(u)), lerp(-4.2, -4.7, u), lerp(1.0, 1.5, u)), (0, .5, lerp(1.45, 1.35, u)), 26, roll=lerp(.10, -.05, u) + .05 * math.sin(lt * 50) * math.exp(-g * 5) * (g > 0))
        return {}
    return anim
