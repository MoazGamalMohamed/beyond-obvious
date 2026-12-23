"""FILM 8, scene 4: the squeeze laboratory. A hole as small as a coin, a body without a skull, one hard hook; and a robot who thinks that he can do it too.

Lines: 0 Z this is a real experiment. a small hole, and a big octopus | 1 B and who wins? | 2 Z watch. first: an arm, it feels the way | 3 B then a second arm! then a third! | 4 Z then all the arms. and at last... the head | 5 B his head became like putty! | 6 Z he has no skull. the hardest thing in him... a beak! |
7 B a beak?! is he a parrot?! | 8 Z if the beak goes through, the rest goes through | 9 B easy! my turn! | (3 s: he tries) | 10 B I did it... almost | 11 Z your head is here. and you are there
The arm of Inky: takes a flask of green liquid while the pieces fly.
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
FULL = ("s_try",)
SOURCES = [(0, 0, "Science News"), (2, 4, "Science News"), (6, 6, "JSTOR Daily"), (8, 8, "JSTOR Daily")]
OCH = dict(col=(.80, .30, .04), dots=(.30, .05, .02), name="vu", cup=(1, .80, .50), eye=(.95, .92, .70), seed=8.)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_lab)), dict(t0=w(1) - .3, f=live(s_bet)), dict(t0=w(2) - .3, f=live(s_one)), dict(t0=w(3) - .3, f=live(s_three)), dict(t0=w(4) - .3, f=live(s_head)), dict(t0=w(5) - .3, f=live(s_putty)),
            dict(t0=w(6) - .3, f=live(s_xray)), dict(t0=w(7) - .3, f=live(s_parrot)), dict(t0=w(8) - .3, f=live(s_rule)), dict(t0=w(9) - .3, f=live(s_easy)), dict(t0=T.we(9) + .15, f=live(s_try)),
            dict(t0=w(10) - .3, f=live(s_done)), dict(t0=w(11) - .3, f=live(s_apart))]


def lab(k=1., seed=1, y=3.0):
    """The squeeze laboratory: custard walls, mint machines, brass gauges that all tremble. Returns move(t)."""
    K.world((.10, .07, .025), 1)
    wl = K.pbr("lwl", (.92, .50, .09), .65, bump=.05, bscale=14)
    K.prim("cube", "lw", wl, None, loc=(0, y + .1, 3), scale=(10, .1, 3), size=2)
    K.prim("cube", "lw", K.pbr("lwt", (.05, .36, .33), .30, coat=.6), None, loc=(0, y - .02, .55), scale=(10, .05, .55), size=2)
    K.prim("cube", "lw", K.pbr("lwc", (.95, .82, .55), .4, coat=.4), None, loc=(0, y - .04, 1.12), scale=(10, .06, .035), size=2)
    fl = [K.pbr("lf%d" % i, c, .16, coat=.7) for i, c in enumerate(((.93, .78, .48), (.06, .33, .32)))]
    for i in range(-9, 10):
        for j in range(-6, 5):
            K.prim("cube", "lf", fl[(i + j) % 2], None, loc=(i * .72, j * .72 + .3, -.02), scale=(.357, .357, .02), size=2, bevel=.004)
    q = random.Random(seed)
    cp, mt = K.pbr("hcp", (1, .50, .16), .25, 1.), K.pbr("lmt", (.16, .62, .50), .32, coat=.6)
    N_ = []
    for i in range(7):                                                                    # gauges
        x, z, r = -5.2 + 1.72 * i + q.uniform(-.2, .2), q.uniform(1.75, 2.7), q.uniform(.22, .38)
        K.prim("cylinder", "lg", K.pbr("lgw", (.97, .94, .84), .4), None, loc=(x, y - .03, z), rot=(PI / 2, 0, 0), radius=r, depth=.08, vertices=50)
        K.prim("torus", "lg", cp, None, loc=(x, y - .08, z), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.032, major_segments=50)
        for j in range(9):
            a = -PI * .75 + j * PI * 1.5 / 8
            K.prim("cube", "lg", K.pbr("5k", (.01, .01, .02), .04, coat=1.), None, loc=(x + .8 * r * math.sin(a), y - .085, z + .8 * r * math.cos(a)), rot=(0, a, 0), scale=(.007, .003, .026), size=2)
        E = K.empty("nd", (x, y - .10, z))
        K.prim("cube", "lg", K.pbr("ndl", (.85, .07, .03), .4), E, loc=(0, 0, r * .34), scale=(.012, .006, r * .42), size=2)
        N_.append((E, i))
        K.tube("lp", [(x, y - .05, z - r), (x, y - .05, 1.5), (x + .4, y - .05, 1.35), (x + 1.72, y - .05, 1.35)], .038, cp)
    for x in (-4.4, 4.3):                                                                 # two tall boilers
        V.lathe("lb", [(.0, 0), (.52, 0), (.55, .06), (.55, 1.5), (.48, 1.75), (.25, 1.92), (0, 1.96)], mt, None, n=60).location = (x, y - .9, 0)
        for z in (.35, 1.35):
            K.prim("torus", "lb", cp, None, loc=(x, y - .9, z), major_radius=.555, minor_radius=.022, major_segments=60)
        K.prim("uv_sphere", "lb", K.pbr("lbg", (.4, 1, .8), .1, emit=(.15, .85, .55), es=1.2), None, loc=(x, y - 1.44, .85), scale=(.16, .05, .16))
        K.prim("torus", "lb", cp, None, loc=(x, y - 1.45, .85), rot=(PI / 2, 0, 0), major_radius=.17, minor_radius=.026, major_segments=40)
    K.light("AREA", (-2.8, -4.2, 3.6), 210 * k, (1, .90, .76), 1.8, (0, 0, .9))
    K.light("AREA", (3.2, -2.4, 2.8), 95 * k, (.55, .95, 1), 1.6, (0, 0, .9))
    K.light("AREA", (0, 2.0, 4.2), 190 * k, (1, .86, .60), 2.2, (0, .2, .5))

    def move(t):
        for E, i in N_:
            E.rotation_euler.y = .9 * math.sin(t * (.7 + .13 * i) + i) + .05 * math.sin(t * 31 + i)
    return move


def box(x=0., y=.6, w=2.1, d=.62, h=1.15, r=.10, hx=0., hz=.62, z0=.62, water=True):
    """The glass box on its table, with a wall in the middle and a round hole in the wall (centre: hx, y, z0 + hz)."""
    st, cp = K.pbr("bst", (.05, .30, .30), .3, coat=.6), K.pbr("hcp", (1, .50, .16), .25, 1.)
    K.prim("cube", "bx", st, None, loc=(x, y, z0 - .05), scale=(w + .1, d + .1, .05), size=2, bevel=.02)
    for i in (-1, 1):
        for j in (-1, 1):
            K.tube("bl", [(x + i * (w - .1), y + j * (d - .1), 0), (x + i * (w - .1), y + j * (d - .1), z0 - .06)], .045, cp)
    gl = K.pbr("bxg", (.75, .97, 1), .02, coat=.3, alpha=.03)
    for a, s in (((x, y - d, z0 + h / 2), (w, .010, h / 2)), ((x, y + d, z0 + h / 2), (w, .010, h / 2)), ((x - w, y, z0 + h / 2), (.010, d, h / 2)), ((x + w, y, z0 + h / 2), (.010, d, h / 2))):
        K.prim("cube", "bx", gl, None, loc=a, scale=s, size=2).visible_shadow = False
    for i in (-1, 1):
        for j in (-1, 1):
            K.prim("cube", "bx", st, None, loc=(x + i * w, y + j * d, z0 + h / 2), scale=(.022, .022, h / 2), size=2, bevel=.006)
        K.prim("cube", "bx", st, None, loc=(x, y + i * d, z0 + h), scale=(w + .02, .022, .022), size=2, bevel=.006)
    if water:
        K.prim("cube", "bw", K.pbr("bxw", (.35, .85, .95), .02, coat=.2, alpha=.05), None, loc=(x, y, z0 + h * .46), scale=(w - .02, d - .02, h * .46), size=2).visible_shadow = False
    wall(hx, y, z0, d - .012, h - .06, r, hz)
    return z0


def wall(x, y, z0, d, h, r, hz, col=(.90, .20, .05), t=.035, par=None):
    """A plate in the y-z plane with a round hole; a brass ring marks it."""
    n, V_, F = 64, [], []
    for s in (-1, 1):
        for i in range(n):
            a = 2 * PI * i / n
            c, q = math.cos(a), math.sin(a)
            V_.append((s * t / 2, r * c, r * q))
        for i in range(n):
            a = 2 * PI * i / n
            c, q = math.cos(a), math.sin(a)
            k = min(d / max(1e-6, abs(c)), (h - hz if q > 0 else hz) / max(1e-6, abs(q)))
            V_.append((s * t / 2, k * c, k * q))
    for i in range(n):
        j = (i + 1) % n
        F += [(i, j, n + j, n + i), (2 * n + j, 2 * n + i, 3 * n + i, 3 * n + j), (j, i, 2 * n + i, 2 * n + j), (n + i, n + j, 3 * n + j, 3 * n + i)]
    o = K.mesh("wal", V_, F, K.pbr("wlc", col, .4, coat=.5), par, smooth=False, loc=(x, y, z0 + hz))
    K.prim("torus", "wal", K.pbr("gol", (1, .66, .22), .22, 1.), par, loc=(x, y, z0 + hz), rot=(0, PI / 2, 0), major_radius=r * 1.12, minor_radius=r * .16, major_segments=50)
    return o


def through(O, k, hole, r=.10, s=.62, y=.6, t=0., look=(0, 0), lid=.2, **kw):
    """The octopus goes through a hole in a wall (in +x). k = 0: all of him on the left; 1: all of him on the right."""
    hx, hz = hole
    O.R.scale = (s,) * 3
    O.R.rotation_euler = (0, -PI / 2, 0)                                                  # local +z (his bag) points to -x, the arms go first
    X = lerp(-1.05, 1.25, k)                                                              # where the root (mouth) is, seen from the hole
    O.R.location = (hx + X, y, hz)

    def warp(P):
        x = X - P[:, 2] * s                                                               # local z -> world -x
        g = np.exp(-(x / .20) ** 2)
        rad = np.hypot(P[:, 0], P[:, 1]) + 1e-6
        lim = r * .88 / s
        f = 1 - g * np.clip(1 - lim / np.maximum(rad, lim), 0, 1)
        side = 1 + .16 * np.exp(-((x + .42) / .28) ** 2) * (k > .1)                       # what does not fit yet swells behind the wall
        Q_ = P.copy()
        Q_[:, 0] *= f * side
        Q_[:, 1] *= f * side
        return Q_
    ar = {}
    for i in range(8):
        n_ = [0, 7, 3, 4, 1, 6, 2, 5].index(i)
        g = ease(seg(k, .02 + .035 * n_, .20 + .045 * n_))                                # one after the other
        a = O.AZ[i]
        L = O.L * s * (.25 + .75 * g)
        x0 = X
        u = np.linspace(0, 1, Q.N)
        xs = x0 + L * u
        fan = np.clip((xs - .02) / .5, 0, 1) ** 1.2 * (.16 + .10 * math.sin(i * 1.7))      # beyond the hole they open like a flower
        near = np.exp(-(xs / .12) ** 2)
        base = .135 * s * (1 - np.clip(u * 3, 0, 1)) * (1 - near) * (X < 0) + .135 * s * (X >= 0) * (1 - np.clip(u * 2, 0, 1))
        back = np.clip(-(xs) / .5, 0, 1) * (1 - g) * .22
        rr = base + fan + back + .012
        wv = .045 * np.sin(t * 3 + i * 1.3 - u * 6) * u * (1 - near)
        wx, wy, wz = xs, rr * math.cos(a) + wv, rr * math.sin(a) + .6 * wv - .25 * np.clip(xs, 0, 1) ** 2 * .6
        # world -> local of the root (x_l = z_w, y_l = y_w, z_l = -x_w)
        Pl = np.stack([(wz) / s, (wy) / s, -(wx - X) / s], 1)
        U = np.stack([np.full(Q.N, -math.sin(a)), np.full(Q.N, -math.cos(a)), np.zeros(Q.N)], 1)
        ar[i] = dict(P=Pl, U=-U)
    O.pose(t, look=look, lid=lid, tilt=0., arms=ar, warp=warp, **kw)


def s_lab(S, T):
    """They stand up in a yellow laboratory, dripping. In the glass box: a wall, a small hole, and somebody large who has all day."""
    mv = lab()
    box()
    O = Q.Octo(.62, **OCH)
    z, b = A.ziad((-1.85, -.55, 0), .55), A.burghi(hat=False)

    def anim(t, lt, u):
        mv(t)
        through(O, .02 + .015 * math.sin(lt * 2), (0, 1.24), t=t, look=(-.2, .3), lid=.35)
        hands(z, HANG, ((.50, -.40, 1.34, .1, .8), (-.36, -.34, 1.08, .1, .6)), ease(seg(lt, .3, .7)))
        K.face(z, brows=.5, lids=.02, jaw=T.amp(t, "Z"), yaw=lerp(.45, -.10, ease(seg(lt, .8, 1.3))), blink=lt - 1.2)
        S3.wear(z)
        place(b, 1.55, -.60, .02 * abs(math.sin(lt * 9)), -.35)
        C.act(t, 0, look=(-.4, .3), wide=.6, brow=.2, tilt=.25 * math.sin(lt * 16) * math.exp(-lt * 1.4), arms=(1.3, 1.3), blink=lt - .8)
        cam((lerp(-2.3, .5, ease(u)), lerp(-3.8, -4.5, u), lerp(1.0, 1.6, u)), (lerp(-.4, -.05, u), .2, lerp(1.10, 1.16, u)), 26, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_bet(S, T):
    """In the left corner: a hole. In the right corner: an octopus. Burghi looks from one to the other with a referee's bell."""
    mv = lab(seed=2)
    box(0, .75)
    O = Q.Octo(.62, **OCH)
    b = A.burghi(hat=False)
    BL = K.empty("bel", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("be", [(.0, .13), (.05, .125), (.085, .07), (.10, .01), (.12, -.01), (.105, -.005)], go, BL, n=40)
    K.tube("be", [(0, 0, .12), (0, 0, .24)], .018, K.pbr("mgh", (.35, .06, .03), .35, coat=.6), BL)

    def anim(t, lt, u):
        mv(t)
        through(O, .03 + .01 * math.sin(lt * 3), (0, 1.24), y=.75, t=t, look=(.6, .2), lid=.3)
        place(b, .30, -.42, 0, lerp(-.35, .35, ease(seg(lt, .4, .7))))
        C.act(t, T.amp(t, "B"), look=(lerp(-.8, .8, ease(seg(lt, .3, .6))), .1), wide=.4, brow=.9, tilt=.10 * math.sin(lt * 6), arms=(1.4, 2.3 + .25 * math.sin(lt * 22)), blink=lt - .9)
        O_ = bpy.data.objects
        bpy.context.view_layer.update()
        h = max((O_["b_hand.%d" % s].matrix_world.translation.copy() for s in (1, -1)), key=lambda v: v.z)
        BL.location, BL.rotation_euler = h + Vector((0, -.04, -.16)), (0, .5 * math.sin(lt * 22), 0)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.0, -3.5, u), lerp(1.0, 1.4, u)), (.05, 0, lerp(1.10, 1.14, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_one(S, T):
    """The hole from the free side. A tip comes out, tastes the air, tastes the ring, and waves the rest forward."""
    mv = lab(seed=3)
    box(0, .6, r=.11)
    L = Q.loose(None, OCH["col"], OCH["dots"], .075, 1.05, "o1", OCH["cup"])
    O = Q.Octo(.62, **OCH)
    z = A.ziad((1.55, -.62, 0), -.55)
    nw = len(T.lines[2]["words"])
    a = T.w(2, min(2, nw - 1)) - T.w(2) + .3

    def anim(t, lt, u):
        mv(t)
        through(O, .015, (0, 1.24), t=t, look=(.4, .1), lid=.3)
        k = ease(seg(lt, a - .5, a + .7))
        g = ease(seg(lt, a + .8, a + 1.6))
        tip = Vector((lerp(-.1, .85, k), .6 - .20 * k + .10 * math.sin(lt * 2.4), 1.24 + .22 * k * math.sin(lt * 1.9) + .12 * k))
        L.set(*Q.reach((-.35, .6, 1.22), (1, 0, 0), tip, via=(lerp(.0, .45, k), .6, 1.30 + .18 * k), hook=lerp(.15, .65, g), under=(0, -.5, -1)))
        L.show(k > 0)
        hands(z, HANG, ((.30, -.34, 1.10, .1, .8), (-.48, -.40, 1.36, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.1, -.5, seg(lt, .4, .8)), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(2.3, .9, ease(u)), lerp(-2.0, -3.1, u), lerp(1.7, 1.45, u)), (lerp(.35, .55, u), .4, lerp(1.26, 1.24, u)), 27, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_three(S, T):
    """The hole is suddenly a bouquet. Burghi has to shake hands with every flower."""
    mv = lab(seed=4)
    box(0, .6)
    O = Q.Octo(.62, **OCH)
    b = A.burghi(hat=False)
    d = T.w(4) - T.w(3)

    def anim(t, lt, u):
        mv(t)
        through(O, lerp(.10, .34, ease(seg(lt, 0, d))), (0, 1.24), t=t * 1.6, look=(.5, 0), lid=.25)
        place(b, 1.02, -.42, .04 * abs(math.sin(lt * 9)), .85)
        C.act(t, T.amp(t, "B"), look=(-.8, .1), wide=.8, brow=.4, yaw=.2, nod=.06 * math.sin(lt * 12), tilt=.08 * math.sin(lt * 8), arms=(1.5, 1.75 + .25 * math.sin(lt * 14)), blink=lt - .7)
        cam((lerp(-.6, 1.5, ease(u)), lerp(-3.2, -3.0, u), lerp(1.6, 1.25, u)), (.45, .3, lerp(1.20, 1.18, u)), 28, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_head(S, T):
    """All arms are over. Then the big round problem: it leans on the hole, becomes a sausage, becomes a head again."""
    mv = lab(seed=5)
    box(0, .6, r=.115)
    O = Q.Octo(.70, **OCH)
    z = A.ziad((-1.75, -.50, 0), .50)
    d = T.w(5) - T.w(4)
    nw = len(T.lines[4]["words"])
    a = T.w(4, nw - 1) - T.w(4) + .3

    def anim(t, lt, u):
        mv(t)
        k = lerp(.32, .44, ease(seg(lt, 0, a))) + .46 * ease(seg(lt, a - .1, d))
        through(O, k, (0, 1.24), r=.115, s=.70, t=t, look=(.6, .1), lid=.1, wide=.7 * (k > .5))
        hands(z, HANG, ((.52, -.40, 1.36, .1, .7), (-.36, -.34, 1.10, .1, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=lerp(.3, 1, seg(lt, a - .3, a)), lids=.02, jaw=T.amp(t, "Z"), yaw=.30, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-1.1, .75, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.5, u)), (lerp(-.35, .15, ease(u)), .4, lerp(1.20, 1.24, u)), 27, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_putty(S, T):
    """The head is out, and wobbles. Burghi presses it with one claw. It comes back. He presses it again."""
    mv = lab(seed=6)
    O = Q.Octo(.95, **OCH)
    b = A.burghi(hat=False)
    K.prim("cylinder", "td", K.pbr("lmt", (.16, .62, .50), .32, coat=.6), None, loc=(-.55, .1, .22), radius=.62, depth=.44, vertices=70, bevel=.03)
    K.prim("torus", "td", K.pbr("hcp", (1, .50, .16), .25, 1.), None, loc=(-.55, .1, .40), major_radius=.625, minor_radius=.02, major_segments=70)

    def anim(t, lt, u):
        mv(t)
        p = max(0, math.sin(lt * 5.5)) ** 2 * (lt > .3)
        w_ = math.sin(lt * 26) * math.exp(-((lt * 5.5 / PI) % 1 if lt * 5.5 % (2 * PI) > PI else 9) * 4)

        def warp(P):
            Q_ = P.copy()
            c = np.array((.42, -.10, .78))
            r = np.linalg.norm((P - c) * (1, 1, 1), axis=1)
            Q_[:, 0] -= .34 * p * np.exp(-(r / .24) ** 2)
            up = np.clip(P[:, 2] - .5, 0, 9)
            Q_[:, 0] += (.10 * math.sin(lt * 4) - .08 * p + .05 * w_) * up
            Q_[:, 2] += .05 * w_ * up
            return Q_
        O.R.location, O.R.rotation_euler = (-.55, .1, .44), (0, 0, .25)
        O.pose(t, look=(.7, .3), lid=.45 + .2 * p, low=.2, tilt=.30, warp=warp, spread=.62, blink=lt - 1.4)
        place(b, .55, -.10, .16, .95)
        C.act(t, T.amp(t, "B"), look=(-.7, .1), wide=.8, brow=.5, yaw=.25, arms=(1.35, 1.72 + .12 * p), blink=lt - .8)
        cam((lerp(1.4, -.3, ease(u)), lerp(-3.0, -3.3, u), lerp(1.2, 1.5, u)), (-.02, 0, lerp(1.06, 1.12, u)), 27.5, roll=lerp(.08, -.05, u))
        return {}
    return anim


def beak(par=None, s=1., col=(1, .60, .10), es=1.4):
    """The only hard thing: two hooked halves."""
    E = K.empty("bk", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("bkm%.1f" % es, col, .22, coat=.9, emit=col, es=es)
    J = []
    for q, L in ((1, 1.), (-1, .85)):
        H = K.empty("bkh", (0, 0, 0), E)
        P = [(0, .10, .09 * q), (0, -.05, .13 * q), (0, -.18, .10 * q), (0, -.25 * L, .0), (0, -.24 * L, -.05 * q)]
        o = K.tube("bk", P, .075, m, H, [1.0, 1.25, .95, .45, .06])
        o.scale = (1.25, 1, 1)
        J.append((H, q))
    return E, J


def s_xray(S, T):
    """Behind the X-ray screen he is only a glow: no skull, no ribs, nothing. And one golden hook, that opens and shuts."""
    mv = lab(.55, seed=7)
    K.prim("cube", "xr", K.pbr("xrf", (.05, .30, .30), .3, coat=.6), None, loc=(.35, .38, 1.12), scale=(1.42, .05, 1.0), size=2, bevel=.05)
    K.prim("cube", "xr", K.pbr("xrs", (.0, .03, .05), .1, emit=(.0, .10, .16), es=.8, coat=1.), None, loc=(.35, .325, 1.12), scale=(1.30, .01, .88), size=2)
    for x in (-.6, 1.3):
        K.tube("xl", [(x, .4, 0), (x, .4, .2)], .06, K.pbr("hcp", (1, .50, .16), .25, 1.))
    O = Q.Octo(.90, (.05, .55, .75), (.02, .30, .50), .4, (.30, .85, .95), "xo", eye=(.4, .9, 1))
    O.R.location = (.35, .12, .36)
    O.R.scale = (.88, .12, .88)
    for nt in [O.m.node_tree, O.cupm.node_tree]:
        nt.nodes["Principled BSDF"].inputs["Alpha"].default_value = .30
    O.skin(glow=1.1)
    O.cupm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (.2, .7, .9, 1)
    O.cupm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .5
    E, J = beak(None, .95)
    E.location, E.rotation_euler = (.35, -.02, .56), (0, 0, 0)
    z = A.ziad((-1.45, -.45, 0), .45)
    nw = len(T.lines[6]["words"])
    a = T.w(6, nw - 1) - T.w(6) + .3

    def anim(t, lt, u):
        mv(t)
        O.pose(t, look=(0, .1), lid=.0, tilt=0, arms={i: dict(az=[-.15, .15, .5, 1.0, PI - 1.0, PI - .5, PI - .15, PI + .15][i], up=.3 + .1 * math.sin(lt * 2 + i), curl=.12, first=-.3, wave=.5, floor=False, len=.95) for i in range(8)})
        k = ease(seg(lt, a - .15, a + .15))
        E.scale = (lerp(.45, 1.05, k) * (1 + .05 * math.sin(lt * 8)),) * 3
        E.rotation_euler.z = -.9 + .5 * math.sin(lt * 1.6)
        for H, q in J:
            H.rotation_euler.x = -q * .30 * max(0, math.sin(lt * 7)) * k
        hands(z, HANG, ((.54, -.36, 1.14, .1, .7), (-.36, -.34, 1.08, .1, .6)), ease(seg(lt, .2, .6)))
        K.face(z, brows=lerp(.2, .8, k), lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.40, .10, seg(lt, .5, .9)), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.8, .4, ease(u)), lerp(-3.0, -3.7, u), lerp(1.3, 1.25, u)), (lerp(.0, -.02, u), 0, lerp(1.06, 1.10, u)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_parrot(S, T):
    """Burghi's idea of it: a very colourful bird, on a perch, with eight arms, who repeats everything."""
    K.world((.03, .24, .20), 1)
    K.Fog(9, 28, (.05, .34, .28), .5)
    K.light("AREA", (-2.6, -4.0, 3.8), 150, (1, .90, .70), 1.8, (0, 0, 1.1))
    K.light("AREA", (3.0, -2.6, 2.2), 60, (.75, 1, .80), 1.6, (0, 0, 1.1))
    K.light("AREA", (.4, 2.2, 3.8), 120, (1, .80, .40), 1.6, (.3, .1, 1.1))
    q = random.Random(3)
    for i in range(26):
        x = -5 + 10 * i / 25
        lf = K.pbr("plf%d" % (i % 3), ((.02, .32, .12), (.06, .45, .14), (.01, .22, .14))[i % 3], .5, sss=.2)
        o = K.prim("uv_sphere", "pl", lf, None, loc=(x + q.uniform(-.3, .3), 2.6 + q.uniform(-.5, 1), q.uniform(-.2, 3.0)), rot=(q.uniform(-.4, .4), q.uniform(-1.2, 1.2), 0), scale=(.22, .05, .85), segments=30, ring_count=20)
    O = Q.Octo(1., (.86, .05, .02), (1, .55, .02), .8, (1, .80, .25), "pa", eye=(1, .95, .85), seed=3.)
    O.skin(scale=14, bump=.7)
    O.R.location = (.35, .1, .62)
    K.tube("pr", [(-1.0, .1, .55), (.35, .12, .58), (1.7, .1, .55)], .06, K.pbr("prw", (.45, .22, .08), .8, bump=.6, bscale=10))
    E, J = beak(O.B, 1.25, (.98, .62, .10), 0.)
    E.location = (0, -.24, .42)
    PL = []
    for i in range(7):                                                                    # a crest and two small wings
        c = ((.02, .35, .85), (1, .62, .02), (.05, .60, .20))[i % 3]
        o = K.tube("cr", [(0, 0, 0), (0, .10, .18), (0, .28, .30)], .05, K.pbr("crs%d" % (i % 3), c, .6, sss=.2), O.B, [.5, 1.1, .15])
        o.location, o.rotation_euler = ((i - 3) * .055, .30, 1.10 - .01 * (i - 3) ** 2), (0, (i - 3) * .28, 0)
        PL.append((o, i))
    b = A.burghi(hat=False)

    def anim(t, lt, u):
        sq = max(0, math.sin(lt * 9)) * (T.amp(t, "B") > .1)
        O.pose(t, look=(-.4, -.1), lid=.25, wide=.3, tilt=.32, side=.10 * math.sin(lt * 5),
               arms={i: dict(first=-1.0 if i in (2, 3, 4, 5) else .3, up=.5 if i in (0, 1, 6, 7) else -.2, curl=.25 + .15 * math.sin(lt * 6 + i), wave=.6, floor=False, len=.78) for i in range(8)})
        for H, q_ in J:
            H.rotation_euler.x = -q_ * .42 * sq
        for o, i in PL:
            o.rotation_euler.x = -.35 * sq + .06 * math.sin(lt * 7 + i)
        O.R.rotation_euler = (0, .06 * math.sin(lt * 5), -.15)
        place(b, -1.15, -.35, .0, .55)
        C.act(t, T.amp(t, "B"), look=(.7, .35), wide=.8, brow=.3, tilt=-.12, arms=(1.5, 1.9), blink=lt - .9)
        cam((lerp(1.6, -.4, ease(u)), lerp(-3.4, -3.8, u), lerp(1.7, 1.3, u)), (-.10, 0, lerp(1.26, 1.18, u)), 27, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_rule(S, T):
    """Ziad holds up a golden ring. The beak clicks through it, and three litres of octopus follow like a silk scarf."""
    mv = lab(seed=9)
    O = Q.Octo(.62, **OCH)
    RG = K.empty("rgz", (.10, -.30, 1.04))
    RG.rotation_euler.z = -.30
    K.prim("torus", "rz", K.pbr("gol", (1, .66, .22), .22, 1.), RG, rot=(0, PI / 2, 0), major_radius=.135, minor_radius=.022, major_segments=60)
    K.tube("rz", [(0, 0, -.14), (0, 0, -.40)], .018, K.pbr("mgh", (.35, .06, .03), .35, coat=.6), RG)
    E, J = beak(None, .50, (1, .60, .10), .7)
    z = A.ziad((-.35, .25, 0), .10)
    d = T.w(9) - T.w(8)
    nw = len(T.lines[8]["words"])
    a = T.w(8, max(0, nw - 2)) - T.w(8) + .2

    def anim(t, lt, u):
        mv(t)
        g = ease(seg(lt, .35, a - .05))
        E.location = (lerp(-1.1, .85, g), -.30, 1.04 + .25 * math.sin(PI * g) * (1 - g) + .0)
        E.location.z = 1.04 + .22 * abs(math.sin(PI * 2 * g)) * (abs(E.location.x - .10) > .25)
        E.rotation_euler = (0, 0, PI / 2 + .3 * math.sin(lt * 9))
        for H, q in J:
            H.rotation_euler.x = -q * .25 * max(0, math.sin(lt * 16))
        k = lerp(.02, .98, ease(seg(lt, a, d + .1)))
        through(O, k, (.10, 1.04), r=.118, y=-.30, t=t * 1.5, look=(.5, .1), lid=.2)
        hands(z, HANG, ((.42, -.50, .70, .1, .1), (-.36, -.34, 1.10, .1, .6)), 1)
        K.face(z, brows=.7, lids=.02, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .45, ease(seg(lt, .4, a + .8))), blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-1.2, 1.0, ease(u)), lerp(-3.6, -3.3, u), lerp(1.2, 1.5, u)), (lerp(-.05, .15, u), -.2, lerp(1.16, 1.18, u)), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_easy(S, T):
    """He rolls back, spits in both claws, and looks at the hole as if it owed him money."""
    mv = lab(seed=10)
    wall(.95, .0, .0, 1.2, 2.1, .13, 1.05, t=.08)
    b = A.burghi(hat=False)

    def anim(t, lt, u):
        mv(t)
        x = lerp(-.25, -.75, ease(seg(lt, .3, .9)))
        place(b, x, -.25, .02 * abs(math.sin(lt * 24)), lerp(.35, 1.15, ease(seg(lt, .2, .5))))
        r = .5 + .5 * math.sin(lt * 14)
        C.act(t, T.amp(t, "B"), look=(.6, .0), wide=.1, brow=1, nod=.10, tilt=.08 * math.sin(lt * 7), arms=(1.55 + .25 * r, 1.55 + .25 * (1 - r)), blink=lt - .8)
        cam((lerp(1.9, .5, ease(u)), lerp(-3.4, -3.7, u), lerp(.6, 1.3, u)), (.12, 0, lerp(1.04, 1.06, u)), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_try(S, T):
    """Seen from the free side: silence. Then a screw comes out of the hole. Then a wheel. Then everything, one after another, clang, clang, clang."""
    mv = lab(seed=11)
    wall(-.75, .1, .0, 1.4, 2.4, .16, 1.10, t=.08)
    b = A.burghi(hat=False)
    b.location = (0, 0, -20)
    bpy.context.view_layer.update()
    names = ("needle", "slot", "screw", "dial", "ear", "claw", "ear", "spr", "wheel", "spr", "belt", "arm", "brow", "arm", "claw", "ew", "ew", "vring", "belly", "head")
    pool = {}
    for o in list(b.children_recursive):
        if o.type != "EMPTY":
            pool.setdefault(o.name.split(".")[0], []).append(o)
    PC = []
    q = random.Random(4)
    for i, n in enumerate(names):
        if not pool.get(n):
            continue
        o = pool[n].pop()
        E = K.empty("pc", (0, 0, 0))
        mw = o.matrix_world.copy()
        bb = [mw @ Vector(c) for c in o.bound_box]
        c = sum(bb, Vector()) / 8
        o.parent = E
        o.matrix_parent_inverse = Matrix.Identity(4)
        mw.translation -= c
        o.matrix_world = mw
        o.matrix_basis = mw
        rad = max((v - c).length for v in bb)
        PC.append((E, i, rad, q.uniform(.35, 1.95), q.uniform(-.75, .55), q.uniform(-3, 3), q.uniform(-3, 3)))
    for L in pool.values():
        for o in L:
            o.hide_render = True
    L = Q.loose(None, r=.085, length=1.8)
    n = len(PC)
    d = T.w(10) - .3 - T.we(9) - .15
    BK = K.empty("bkr", (1.75, .75, .62))                                                  # a flask on a small table
    K.prim("cylinder", "tb", K.pbr("lmt", (.16, .62, .50), .32, coat=.6), None, loc=(1.80, .75, .30), radius=.32, depth=.60, vertices=50, bevel=.02)
    V.lathe("fl", [(.0, .0), (.14, .0), (.155, .03), (.05, .24), (.05, .33), (.065, .34)], K.pbr("flg", (.75, .97, 1), .02, coat=1., alpha=.25), BK, n=40)
    V.lathe("fl", [(.0, .01), (.13, .01), (.142, .035), (.10, .12), (0, .121)], K.pbr("flq", (.20, .90, .35), .05, coat=1., emit=(.05, .5, .12), es=.4), BK, n=40)

    def anim(t, lt, u):
        mv(t)
        for E, i, rad, x1, y1, r1, r2 in PC:
            t0 = d * (.18 + .55 * (i / n) ** .85)
            k = min(1.35, max(0, (lt - t0) / .42))
            E.scale = (1,) * 3
            if k <= 0:
                E.location = (0, 0, -30)
                continue
            z1 = min(rad, .24)
            j = min(1, k)
            s = lerp(min(1, .15 / rad), 1, ease(seg(j, .10, .45)))
            E.scale = (s,) * 3
            hop = .16 * math.sin(PI * seg(k, 1, 1.35))
            E.location = (lerp(-.75, x1 * .9, j), lerp(.1, y1, j), lerp(1.10, z1 + .10 * (i / n) * 3, j * j) + .30 * math.sin(PI * j) + hop)
            E.rotation_euler = (r1 * j * 2, r2 * j * 2, r1 * j)
        g = ease(seg(lt, d * .55, d * .68))
        o_ = ease(seg(lt, d * .76, d * .93))
        tgt, far = Vector((1.72, .62, .92)), Vector((3.1, 1.1, 1.8))
        tip = far.lerp(tgt, g).lerp(far, o_)
        L.set(*Q.reach((3.6, 1.6, 1.0), (-1, -.3, .5), tip, via=(tip.x + .6, 1.0, tip.z + .4), hook=.7, under=(0, 0, -1)))
        L.show(0 < g and o_ < 1)
        BK.location = Vector((1.75, .75, .62)) if o_ <= 0 else tip + Vector((0, .05, -.28))
        cam((lerp(1.6, .3, ease(u)), lerp(-3.5, -4.0, u), lerp(1.4, 1.35, u)), (lerp(.0, .55, ease(u)), 0, lerp(1.0, .72, ease(u))), 26, roll=lerp(.06, -.05, u) + .02 * math.sin(lt * 45) * (d * .2 < lt < d * .75))
        return {}
    return anim


def s_done(S, T):
    """He has put himself together again. The wheel is on top, the head is underneath, and he is very proud."""
    mv = lab(seed=12)
    b = A.burghi(hat=False, cuffs=False)
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    TP = K.empty("tpx", (0, 0, 0))
    b.parent = TP
    O_ = bpy.data.objects
    for s in (-1, 1):                                                                     # eyes of two sizes, one ear on the belly
        O_["b_eye.%d" % s].scale = (1, 1, 1)
    ear = [o for o in b.children_recursive if o.name.startswith("ear")]
    ear[0].parent, ear[0].location, ear[0].rotation_euler = B, (.05, -.27, .10), (PI / 2, 0, 0)
    SC = [o for o in b.children_recursive if o.name.split(".")[0] in ("screw", "shaft", "slot")]

    def anim(t, lt, u):
        mv(t)
        wob = .10 * math.sin(lt * 7)
        TP.location, TP.rotation_euler = (0, -.2, 1.56 + .02 * math.sin(lt * 14)), (PI, wob, lerp(PI - .5, PI + .3, u))
        C.act(t, T.amp(t, "B"), look=(.15 * math.sin(lt * 5), -.2), wide=.7, brow=.6, arms=(1.0 + .4 * math.sin(lt * 9), 2.3), blink=lt - 1.0)
        H.rotation_euler = (PI, wob * .5, PI + .12 * math.sin(lt * 4))
        H.location.z = 1.02
        O_["b_eye.1"].scale = tuple(1.35 * c for c in O_["b_eye.1"].scale)
        O_["b_eye.-1"].location.z = .20
        [setattr(o, "rotation_euler", (0, PI / 2, 0)) for o in O_ if o.name.startswith("wheel")]
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.3, -3.0, u), lerp(1.5, 1.05, u)), (0, -.1, lerp(.94, .90, u)), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_apart(S, T):
    """Ziad explains the anatomy: this is your head, on the table; that is you, over there, bumping into the boiler."""
    mv = lab(seed=13)
    b = A.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    HE = K.empty("hel", (0, 0, 0))
    H.parent = HE
    tb = K.pbr("lmt", (.16, .62, .50), .32, coat=.6)
    K.prim("cylinder", "tb", tb, None, loc=(-.75, -.35, .42), radius=.36, depth=.84, vertices=60, bevel=.02)
    K.prim("torus", "tb", K.pbr("hcp", (1, .50, .16), .25, 1.), None, loc=(-.75, -.35, .80), major_radius=.365, minor_radius=.018, major_segments=60)
    z = A.ziad((.10, .20, 0), -.05)
    nw = len(T.lines[11]["words"])
    a = T.w(11, max(0, nw - 2)) - T.w(11) + .2

    def anim(t, lt, u):
        mv(t)
        g = lt - a - .55
        x = 1.35 + .28 * math.sin(max(0, lt) * 2.2)
        place(b, x, -.10, 0, 1.4 + .7 * math.sin(lt * 2.2))
        C.act(t, 0, look=(.8, .1), wide=.6, brow=-.8, tilt=0, arms=(1.75 + .35 * math.sin(lt * 9), 1.75 - .35 * math.sin(lt * 9)), blink=lt - 1.1)
        H.location = (0, 0, 0)
        H.rotation_euler = (0, .06 * math.sin(lt * 5), 0)
        HE.location, HE.rotation_euler = (-.75, -.38, .83), (0, 0, lerp(.15, .75, ease(seg(lt, a - .2, a + .3))))
        k = ease(seg(lt, a - .3, a + .1))
        hands(z, ((.34, -.34, 1.08, .1, .8), (-.50, -.42, 1.40, .4, 1.0)), ((.54, -.36, 1.30, .1, .8), (-.40, -.36, 1.16, .2, .8)), k)
        K.face(z, brows=.2, lids=.20, jaw=T.amp(t, "Z"), yaw=lerp(-.45, .50, k), blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.7, -4.3, u), lerp(1.1, 1.5, u)), (lerp(-.15, .20, u), 0, lerp(1.10, 1.14, u)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim
