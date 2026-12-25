"""FILM 21, scene 9: the lesson in three hours.

Lines: 0 B who is this? He has come with his brother! | 1 Z this one has learned nothing, and he is afraid of salt | 2 B and where is MY employee? | 3 Z there. He has trained on salt. And now... he will touch his brother (two bubbles become one) | 4 B they stuck together! They became one employee! |
5 Z and after three hours a vein grows between them. Then we separate them | 6 B and the second, is he still afraid? | 7 Z no! He crosses the salt as if he had trained himself! | 8 B he took the whole lesson, without a book and without a teacher? | 9 Z only by touching | 10 B come, Ziad! Give me your hand, I have an exam in mathematics!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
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
SOURCES = [(1, 1, "CNRS"), (5, 5, "CNRS"), (7, 7, "CNRS")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_two)), dict(t0=w(1) - .3, f=live(s_salt)), dict(t0=w(2) - .3, f=live(s_where)), dict(t0=w(3) - .3, f=live(s_there)), dict(t0=e(3) - .9, f=live(s_touch)), dict(t0=w(4) - .3, f=live(s_stuck)),
            dict(t0=w(5) - .3, f=live(s_vein)), dict(t0=w(6) - .3, f=live(s_afraid)), dict(t0=w(7) - .3, f=live(s_cross)), dict(t0=w(8) - .3, f=live(s_books)), dict(t0=w(9) - .3, f=live(s_only)), dict(t0=w(10) - .3, f=live(s_maths))]


def SALT():
    return K.pbr("y_slt", (.86, .84, .70), .08, coat=1., alpha=.88)


def salt(n, f, seed=1, par=None, s=(.016, .034)):
    """n salt crystals: small cubes that lie on places f(rng) = (x, y, z)."""
    q = random.Random(seed)
    v, fc = [], []
    for _ in range(n):
        x, y, z = f(q)
        a, r, b = q.uniform(0, 6.28), q.uniform(*s), q.uniform(-.5, .5)
        o = len(v)
        for i in (-1, 1):
            for j in (-1, 1):
                for k in (-1, 1):
                    X, Y_, Z = i * r, j * r, k * r * .9
                    Y_, Z = Y_ * math.cos(b) - Z * math.sin(b), Y_ * math.sin(b) + Z * math.cos(b)
                    v.append((x + X * math.cos(a) - Y_ * math.sin(a), y + X * math.sin(a) + Y_ * math.cos(a), z + r + Z))
        fc += [tuple(o + e for e in g) for g in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    o = K.mesh("slt", v, fc, SALT(), par, smooth=False)
    m = o.modifiers.new("b", "BEVEL")
    m.width, m.segments = .003, 1
    return o


def desk(x, y, rot=0., par=None, s=1.):
    """A little old school desk with its bench; the top at z .72."""
    E = K.empty("sd", (x, y, 0), par)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    w_ = Y.WALN()
    Y.boxes("sd", [(0, 0, .70, .52, .30, .025), (0, .26, .74, .52, .03, .02), (0, 0, .56, .47, .25, .09), (0, .80, .42, .50, .16, .022), (0, .98, .66, .50, .018, .15)], mat("y_dk", (.34, .16, .05), .45, bump=.3, bscale=9, col2=(.24, .10, .03), cscale=5), E, 0, 1, .012)
    for s_ in (-1, 1):
        K.tube("sd", [(s_ * .44, .0, .66), (s_ * .44, .02, .30), (s_ * .44, -.10, .03), (s_ * .44, .45, .02), (s_ * .44, .86, .03), (s_ * .44, .86, .40)], .020, Y.GREEN(), E)
    K.prim("cylinder", "sd", Y.INK(), E, loc=(.40, .20, .728), radius=.036, depth=.014, vertices=30)
    return E


def school(k=1., y=3.4, desks=True, board=True, tgt=(0, .6, 1.1)):
    """A tiny classroom at night: ochre wall, green panels, a big blackboard with chalk pictures of the sleeping city, a window with a moon, two lamps with green shades."""
    A.air("plain", .7 * k)
    w_ = Y.WALN()
    n = 48
    Y.boxes("fl", [(-11 + 22 * (i + .5) / n, 1., -.02, 11. / n - .006, 5., .02) for i in range(n)], mat("y_flo", (.26, .125, .045), .38, bump=.3, bscale=7, col2=(.18, .08, .028), cscale=3), None, 0, 1, .006)
    K.prim("cube", "wl", mat("y_ock", (.46, .25, .065), .9, bump=.25, bscale=14, col2=(.38, .19, .045), cscale=2), None, loc=(0, y + .08, 2.6), scale=(11, .08, 2.7), size=2)
    Y.boxes("wp", [(-11 + .5 * i, y - .02, .52, .235, .025, .50) for i in range(45)], Y.GREEN(), None, 0, 1, .015)
    K.prim("cube", "wp", w_, None, loc=(0, y - .03, 1.07), scale=(11, .05, .035), size=2, bevel=.01)
    if board:
        K.prim("cube", "bb", mat("y_bb", (.012, .052, .036), .85, bump=.1, bscale=30), None, loc=(.1, y - .05, 2.05), scale=(1.55, .02, .72), size=2)
        Y.boxes("bb", [(.1, y - .06, 2.80, 1.62, .04, .045), (.1, y - .06, 1.30, 1.62, .06, .045), (-1.49, y - .06, 2.05, .045, .04, .79), (1.69, y - .06, 2.05, .045, .04, .79)], w_, None, 0, 1, .012)
        ch = K.pbr("y_chk", (.86, .80, .62), 1., emit=(1, .86, .60), es=.12)
        q = random.Random(12)

        def line(P, r=.007):
            K.tube("ck", [(a, y - .078, b) for a, b in P], r, ch)
        for cx, cz, h in ((-.85, 1.95, .30), (.95, 1.95, .30)):                         # two drops hand in hand and the cubes of salt
            line([(cx - .26, cz - .26), (cx - .24, cz + .02), (cx - .10, cz + h), (cx + .10, cz + h), (cx + .24, cz + .02), (cx + .26, cz - .26)])
        line([(-.61, 1.98), (-.3, 2.12), (.05, 2.02), (.4, 2.12), (.71, 1.98)])
        for i in range(5):
            x = -.42 + .23 * i + q.uniform(-.03, .03)
            line([(x, 1.52), (x + .10, 1.52), (x + .10, 1.62), (x, 1.62), (x, 1.52)], .005)
        line([(-1.2, 1.44), (-.3, 1.46), (.6, 1.44), (1.5, 1.46)], .005)
    if desks:
        for x, yy in ((-1.9, 2.2), (0, 2.35), (1.9, 2.2)):
            desk(x, yy)
    Y.boxes("wn", [(3.1, y - .02, 2.15, .62, .02, .75)], K.pbr("y_nit", (.008, .045, .05), .1, emit=(.03, .20, .20), es=.35), None, 0, 1, 0)
    Y.boxes("wn", [(3.1, y - .05, 2.15, .02, .03, .75), (3.1, y - .05, 2.3, .62, .03, .02), (2.45, y - .05, 2.15, .04, .05, .82), (3.75, y - .05, 2.15, .04, .05, .82), (3.1, y - .05, 2.95, .70, .05, .04), (3.1, y - .08, 1.36, .74, .10, .035)], w_, None, 0, 1, .01)
    K.prim("cylinder", "wn", Y.AMB(), None, loc=(3.35, y - .035, 2.55), rot=(PI / 2, 0, 0), radius=.13, depth=.01, vertices=60)
    for x in (-1.5, 1.5):
        K.tube("la", [(x, 1.6, 4.4), (x, 1.6, 3.6), (x, 1.6, 2.95)], .010, Y.INK())
        K.prim("cone", "la", Y.GREEN(), None, loc=(x, 1.6, 2.88), radius1=.30, radius2=.05, depth=.18, vertices=70)
        K.prim("uv_sphere", "la", Y.AMB(), None, loc=(x, 1.6, 2.80), radius=.085, segments=26, ring_count=16)
        K.light("POINT", (x, 1.5, 2.66), 95 * k, (1, .74, .40), .12)
    A.key(1.0 * k, tgt)


def bow(B):
    """The brother: a green bow and a paper boat hat."""
    E = K.empty("bow", (0, 0, 0), B.E)
    for s_ in (-1, 1):
        K.mesh("bow", [(0, 0, .015), (s_ * .075, -.01, .045), (s_ * .075, -.01, -.045), (0, 0, -.015)], [(0, 1, 2, 3)], Y.GREEN(), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .028
    K.prim("uv_sphere", "bow", Y.GOLD(), E, loc=(0, -.012, 0), radius=.020, segments=20, ring_count=12)
    return E


def putbow(E, B, r, h):
    """The bow sits on the front of the drop."""
    i, j = int(B.J * .62), 3 * B.N // 4
    c = B.o.data.vertices[i * B.N + j].co
    E.location = (c.x, c.y - .03, c.z)
    E.rotation_euler = (-.5 * min(1, r / max(h, .01)) * .8, 0, 0)


def s_two(S, T):
    """Who is this? He has come with his brother! On one small desk sit two yellow drops, alike as two eggs; Burghi's head goes from one to the other, faster and faster."""
    school(desks=False)
    desk(0, .55)
    B1, B2 = Y.Blob((-.24, .50, .725), None, True, 5, 2), Y.Blob((.26, .50, .725), None, False, 5, 2)
    BW = bow(B2)
    b = Y.burghi()

    def anim(t, lt, u):
        f = 1.6 + 2.2 * u
        s = math.sin(lt * f * 1.6)
        bu(T, t, lt, b, .30 * s, 1.35, .10 * s, z=.36, look=(.9 * s, -.45), wide=.8, brow=.9, tilt=-.16 * s, arms=(1.0 + .3 * s, 1.0 - .3 * s), blink=lt - 1.7)
        g = math.sin(lt * 4)
        for B, p in ((B1, 0), (B2, .4)):
            g = math.sin(lt * 4 - p)
            B.set(t, .19, .30, (.02 * g, 0), ((-.22, -.06, .32 + .06 * g), (.22, -.06, .32 + .06 * g)), .12, pw=3.)
        putbow(BW, B2, .19, .30)
        cam((lerp(-1.1, .8, ease(u)), lerp(-1.5, -1.3, u), lerp(1.05, 1.4, u)), (.02, .85, lerp(1.10, 1.16, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_salt(S, T):
    """This one has learned nothing, and he is afraid of salt. Ziad sprinkles a wall of crystals over the desk; the one with the green bow shrinks into the farthest corner."""
    school(desks=False)
    desk(0, .55, s=1.25)
    B2 = Y.Blob((.38, .60, .905), None, False, 5, 2)
    BW = bow(B2)
    z = Y.ziad((0, 0, 0), 0)
    SL = salt(330, lambda q: (q.gauss(-.10, .035), q.uniform(.24, .86), .905 + .02 * q.random()), 3)
    n = 60
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (.90, .84, .66), .05, "du")

    def anim(t, lt, u):
        k = seg(u, .08, .62)
        SL.scale = (1, max(.001, k), 1)
        SL.location.y = .24 * (1 - k)
        g = math.sin(lt * 9)
        y = lerp(.24, .86, k)
        z.location, z.rotation_euler = (-.62, 1.28, 0), (0, 0, .55)
        i = Matrix.Rotation(-.55, 4, "Z") @ Matrix.Translation((.62, -1.28, 0))
        p = i @ Vector((-.12 + .02 * g, y + .02, 1.24))
        zi(T, t, z, (p.x, p.y, p.z, -.1, .9), (-.30, -.19, .98, 1.05, .35), 1, yaw=.20, pitch=.24, brows=.4, blink=lt - 1.9)
        f = (q[:, 0] + lt * 2.2) % 1
        DU.set(np.column_stack([-.10 + (q[:, 1] - .5) * .05, y + (q[:, 2] - .5) * .05, 1.18 - .26 * f * f]), (.004 + .005 * q[:, 3]) * (0 < k < 1) + 1e-6)
        fr = ease(seg(u, .25, .5))
        tr = math.sin(lt * 34) * .006 * fr
        B2.E.location.x = .30 + .10 * fr + tr
        B2.set(t, lerp(.21, .17, fr), lerp(.32, .36, fr), (.08 * fr + tr, .03 * fr), ((lerp(-.24, -.10, fr), lerp(-.06, -.16, fr), lerp(.30, .40, fr)), (lerp(.24, .16, fr), lerp(-.06, -.14, fr), lerp(.30, .42, fr))), .12, pw=3.)
        putbow(BW, B2, .19, .34)
        cam((lerp(1.0, -.5, ease(u)), lerp(-1.25, -1.1, u), lerp(1.75, 1.5, u)), (lerp(-.12, .02, u), .75, lerp(1.22, 1.18, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_where(S, T):
    """And where is MY employee? Burghi searches: lifts the lid of the globe... no, of the desk; his head comes out of the inkwell row, upside down behind the blackboard's edge."""
    school(desks=False)
    b = Y.burghi()
    D1 = desk(0, 1.0, s=1.15)
    LD = K.empty("ld", (0, 1.32, .86))
    Y.boxes("ld", [(0, -.33, 0, .59, .33, .022)], mat("y_dk", (.34, .16, .05), .45), LD, 0, 1, .010)
    BK = []
    q = random.Random(3)
    for i in range(7):
        o = K.empty("bo", (0, 0, 0))
        K.prim("cube", "bo", (Y.RUST, Y.GREEN, Y.SAFF)[i % 3](), o, scale=(.13, .095, .024), size=2, bevel=.006)
        K.prim("cube", "bo", Y.PAPER(), o, loc=(.006, 0, 0), scale=(.128, .088, .019), size=2)
        BK.append((o, q.uniform(-1.4, 1.4), q.uniform(-.9, -.2), q.uniform(.02, .5), q.uniform(-7, 7)))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .16))
        LD.rotation_euler.x = -1.9 * k + .1 * math.sin(lt * 16) * (u < .6)
        s = math.sin(lt * 9)
        r = ease(seg(u, .62, .78))
        bu(T, t, lt, b, .0, 1.72 - .1 * (1 - r), .25 * s * (1 - r), z=lerp(-.12, .30, r), look=(.4 * s * (1 - r), lerp(-.9, -.05, r)), wide=1, brow=lerp(.8, -.5, r), nod=lerp(.30, .0, r), tilt=.08 * s, arms=(1.1 + .7 * max(0, s) * (1 - r), 1.1 + .7 * max(0, -s) * (1 - r)), blink=lt - 2.)
        for o, vx, vy, t0, w_ in BK:
            f = max(0, u - t0) / .45
            o.hide_render = f <= 0
            o.location = (vx * f * .8, 1.05 + vy * f * 1.3, max(.04, .85 + 1.7 * f - 2.3 * f * f))
            o.rotation_euler = (w_ * min(f, 1.1), w_ * .7 * min(f, 1.1), w_)
        cam((lerp(-1.3, .5, ease(u)), lerp(-1.3, -1.0, u), lerp(1.35, 1.55, u)), (0, 1.35, lerp(1.12, 1.30, u)), 23, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_there(S, T):
    """There. He has trained on salt. The one with the tie squats on a throne of crystals like a bather on a beach; Ziad points; then the brothers turn to each other."""
    school(desks=False)
    desk(0, .55, s=1.25)
    salt(520, lambda q: (-.34 + .26 * q.gauss(0, .5), .52 + .24 * q.gauss(0, .5), .905 + .07 * q.random()), 3)
    B1, B2 = Y.Blob((-.34, .50, .965), None, True, 5, 2), Y.Blob((.42, .52, .905), None, False, 5, 2)
    BW = bow(B2)
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        g = math.sin(lt * 3)
        k = ease(seg(u, .62, .95))
        a = ease(seg(u, .02, .14)) * (1 - .6 * ease(seg(u, .60, .72)))
        z.location, z.rotation_euler = (.10, 1.42, 0), (0, 0, -.06)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.24, -.42, a), lerp(-.26, -.38, a), lerp(1.04, 1.42, a) + .02 * g, .7 * a, .1), 1, yaw=lerp(-.3, .1, seg(u, .5, .7)), pitch=.18, brows=.6, blink=lt - 2.4)
        lay = 1 - ease(seg(u, .40, .56))
        B1.set(t, lerp(.20, .24, lay), lerp(.32, .22, lay), (.05 * k, 0), ((-.26, lerp(-.04, .02, lay), lerp(.30, .34, lay)), (lerp(.24, .30, k), lerp(-.06, -.03, k), lerp(.30, .28, k) + .03 * g)), .14, pw=3.)
        tr = math.sin(lt * 30) * .004
        B2.set(t, .18, .33, (-.02 * k + tr, 0), ((lerp(-.18, -.27, k), lerp(-.12, -.03, k), .32 + tr * 4), (.18, -.12, .36)), .12, pw=3.)
        putbow(BW, B2, .18, .33)
        cam((lerp(-1.4, .15, ease(u)), lerp(-1.1, -.85, u), lerp(1.35, 1.5, u)), (lerp(-.15, .05, u), .75, lerp(1.26, 1.24, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_touch(S, T):
    """He will touch his brother. Very close, before the dark blackboard: two yellow fingertips come together, tremble, hold a hair's breadth, and flow into one with a ring of light."""
    school(.8, desks=False)
    B1, B2 = Y.Blob((-.62, .50, .60), None, True, 5, 2), Y.Blob((.62, .52, .60), None, False, 6, 2)
    BW = bow(B2)
    n = 44
    q = np.random.default_rng(4).random((n, 3))
    DU = W.Dots(n, (1, .60, .14), 2.2, "du")
    F = K.prim("uv_sphere", "fz", Y.SLIME(), None, segments=40, ring_count=24)
    LL = K.light("POINT", (0, .30, 1.02), 0, (1, .66, .24), .06)

    def anim(t, lt, u):
        k = ease(seg(u, 0, .36))
        h = seg(u, .44, .50)
        g = math.sin(lt * 25) * .006 * (1 - h)
        e = lerp(lerp(.30, .053, k), .0, h)
        B1.set(t, .28, .46, (.05, 0), ((-.30, -.06, .30), (.62 - e, -.10, .40 + g)), .14, pw=3.)
        B2.set(t, .28, .46, (-.05, 0), ((-.62 + e, -.12, .40 - g), (.30, -.06, .30)), .14, pw=3.)
        putbow(BW, B2, .28, .46)
        r = .06 + .05 * math.sin(PI * seg(u, .48, .72)) + .012 * h
        F.hide_render = h <= 0
        F.location, F.scale = (0, .40, 1.0), (r * 1.3, r, r)
        f = seg(u, .49, .85)
        a = q[:, 0] * 6.28
        rr = .10 + .45 * (1 - (1 - f) ** 2) * (.5 + q[:, 1])
        DU.set(np.column_stack([rr * np.cos(a), .38 + .1 * (q[:, 2] - .5), 1.0 + rr * np.sin(a)]), (.004 + .008 * q[:, 2]) * (0 < f < 1) * (1 - f) + 1e-6)
        LL.data.energy = 26 * math.sin(PI * seg(u, .47, .80))
        cam((lerp(-.35, .30, ease(u)), lerp(-1.0, -1.35, ease(u)), lerp(.95, 1.10, u)), (0, .45, lerp(1.0, .96, u)), lerp(29, 25, u), roll=lerp(-.08, .06, u))
        return {}
    return anim


def pair(t, B1, B2, M_, x, w_=.26, h=.30, neck=.10, z0=.0):
    """Two drops that have flowed together: M_ is the neck between them."""
    for B, sd, p in ((B1, -1, 0), (B2, 1, 1)):
        g = math.sin(t * 3 + p)
        B.set(t, .20, h, (-sd * .05, 0), [(sd * .25, -.05, .28 + .05 * g)], .10, pw=3.)
        B.E.location.x = x + sd * w_
    M_.scale = (w_ * .95, neck * 1.15, neck)


def s_stuck(S, T):
    """They stuck together! They became one employee! Burghi pushes a ruler between them, it bends and shoots out of his hand; he holds two contracts, folds them into one."""
    school(desks=False)
    desk(0, .55, s=1.25)
    B1, B2 = Y.Blob((-.26, .50, .905), None, True, 5, 1), Y.Blob((.26, .50, .905), None, False, 6, 1)
    BW = bow(B2)
    M_ = K.prim("uv_sphere", "mm", Y.SLIME(), None, loc=(0, .50, 1.0), radius=1, segments=60, ring_count=30)
    b = Y.burghi()
    RU = K.prim("cube", "ru", Y.SAFF(), None, scale=(.012, .035, .24), size=2, bevel=.004)

    def anim(t, lt, u):
        pair(t, B1, B2, M_, 0, .25 + .012 * math.sin(lt * 20) * (u < .5), .32, .125)
        putbow(BW, B2, .20, .32)
        f = max(0, u - .48) / .4
        s = math.sin(lt * 16)
        k = seg(u, .48, .52)
        bu(T, t, lt, b, .02, 1.36, .05 * s * (1 - k), z=.40, look=(0, lerp(-.7, .1, k)), wide=1, brow=lerp(-1, 1, k), nod=lerp(.16, -.04, k), tilt=lerp(.05 * s, .10 * math.sin(lt * 5), k), arms=(lerp(1.0, 2.0, k), lerp(1.25 + .08 * s, 2.0, k)), blink=9)
        if f <= 0:
            RU.location, RU.rotation_euler = (.0, .56 - .03 * s, 1.40 + .03 * s), (.1, .06 * s, 0)
        else:
            RU.location, RU.rotation_euler = (.9 * f, .56 - 1.0 * f, 1.40 + 1.9 * f - 2.4 * f * f), (9 * f, 7 * f, 0)
        cam((lerp(1.0, -.7, ease(u)), lerp(-1.3, -1.2, u), lerp(1.3, 1.6, u)), (.0, .85, lerp(1.30, 1.38, u)), 24, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_vein(S, T):
    """After three hours a vein grows between them. The clock over them runs from one to four; inside the clear neck a thick rust-red vein swells with grains running to and fro; then a silver thread parts them."""
    school(.9, board=False, desks=False)
    m = K.pbr("y_thr", (1, .55, .07), .08, coat=1., alpha=.24, emit=(1, .46, .04), es=.04)
    B1, B2 = Y.Blob((-.3, .8, 1.0), None, False, 5, 1, m), Y.Blob((.3, .8, 1.0), None, False, 6, 1, m)
    Y.boxes("tb", [(0, .85, .97, 1.2, .42, .028)], Y.WALN(), None, 0, 1, .012)
    M_ = K.prim("uv_sphere", "mm", m, None, loc=(0, .80, 1.13), radius=1, segments=60, ring_count=30)
    P = [(-.42, .80, 1.14), (-.22, .78, 1.20), (0, .79, 1.13), (.22, .78, 1.19), (.42, .80, 1.13)]
    VN = K.tube("vn", P, .034, Y.RUST(), None, [.35, 1, 1.15, 1, .35])
    n = 40
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (1, .62, .16), 2.2, "du")
    CL = K.empty("cl", (.0, 3.28, 2.05))
    K.prim("cylinder", "cl", A.CREAM(), CL, rot=(PI / 2, 0, 0), radius=.52, depth=.05, vertices=100)
    K.prim("torus", "cl", Y.GOLD(), CL, loc=(0, -.03, 0), rot=(PI / 2, 0, 0), major_radius=.53, minor_radius=.045, major_segments=100)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "cl", Y.INK(), CL, loc=(.42 * math.sin(a), -.032, .42 * math.cos(a)), rot=(0, a, 0), scale=(.014 if i % 3 else .024, .004, .045), size=2)
    HH, MH = K.empty("hh", (0, -.045, 0), CL), K.empty("mh", (0, -.055, 0), CL)
    K.prim("cube", "cl", Y.INK(), HH, loc=(0, 0, .12), scale=(.020, .005, .15), size=2, bevel=.004)
    K.prim("cube", "cl", Y.RUST(), MH, loc=(0, 0, .17), scale=(.013, .005, .22), size=2, bevel=.004)
    BL = K.light("POINT", (0, 1.15, 1.35), 5, (1, .70, .30), .12)
    CT = K.tube("ct", [(0, .2, 2.0), (0, .8, 1.6), (0, 1.3, 2.0)], .004, Y.STEEL())
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        h = lerp(1, 4, ease(seg(u, .06, .58)))
        HH.rotation_euler.y, MH.rotation_euler.y = h * PI / 6, (h % 1) * 2 * PI
        k = seg(u, .10, .58)
        c = ease(seg(u, .80, .98))
        pair(t, B1, B2, M_, 0, .25 + .16 * c, .32, .115 * (1 - c) + 1e-3)
        M_.scale.x *= 1 - c
        VN.data.bevel_depth = .034 * k * (1 - c)
        VN.hide_render = c > .95
        f = (q[:, 0] + .5 * np.sin(lt * 2.2 + q[:, 3] * .6)) % 1
        x = np.interp(f, np.linspace(0, 1, 5), [p[0] for p in P])
        zz = np.interp(f, np.linspace(0, 1, 5), [p[2] for p in P])
        DU.set(np.column_stack([x, .765 + .02 * (q[:, 1] - .5), zz + .04 * (q[:, 2] - .5)]), .0075 * k * (1 - c) + 1e-6)
        ct = ease(seg(u, .68, .82))
        CT.location.z = lerp(.9, -.60, ct)
        CT.hide_render = u > .86 or u < .66
        z.location, z.rotation_euler = (-1.15, 1.75, 0), (0, 0, .45)
        g = math.sin(lt * 2.5)
        zi(T, t, z, (.36, -.40, 1.28 + .02 * g, -.2, .1), (-.24, -.28, 1.04, .1, .2), 1, yaw=.2, pitch=.12, brows=.6, blink=lt - 2.6)
        cam((lerp(-1.0, .45, ease(u)), lerp(-1.4, -1.05, u), lerp(1.55, 1.40, u)), (lerp(-.12, .0, u), 1.2, lerp(1.50, 1.34, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_afraid(S, T):
    """And the second, is he still afraid? Burghi peeps out from behind an open sack of salt, a colander on his head as armour, and shoves a heap with a wooden spoon."""
    school()
    b = Y.burghi()
    CO = K.empty("co", (0, 0, .04), bpy.data.objects["phat"])
    V.lathe("co", [(.25, .02), (.255, .025), (.23, .14), (.14, .24), (0, .27)], Y.STEEL(), CO, n=60)
    for s_ in (-1, 1):
        K.prim("torus", "co", Y.STEEL(), CO, loc=(s_ * .27, 0, .06), rot=(PI / 2, 0, 0), major_radius=.05, minor_radius=.010, major_segments=30)
    V.lathe("sk", [(0, 0), (.42, .0), (.50, .12), (.50, .55), (.42, .80), (.46, .90), (.40, .90), (.36, .78), (0, .76)], mat("y_sk", (.42, .27, .11), .95, bump=.8, bscale=40, col2=(.34, .20, .08), cscale=6), None, n=80).location = (-.35, .55, 0)
    salt(520, lambda q: (lambda a, r: (-.35 + r * math.cos(a), .55 + r * math.sin(a), .74 + .20 * (1 - (r / .38) ** 2)))(q.uniform(0, 6.28), .38 * q.random() ** .5), 3)
    salt(420, lambda q: (.75 + .28 * q.gauss(0, .6), .0 + .20 * q.gauss(0, .6), .06 * q.random()), 5)

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        k = ease(seg(u, .05, .4))
        bu(T, t, lt, b, lerp(-.30, .02, k), 1.15, .25, z=lerp(.0, .16, k), look=(.55, -.45), wide=.9, brow=lerp(-.7, .9, k), tilt=.13 * k + .03 * s, arms=(.9, 1.35 + .2 * s), shake=.5, blink=lt - 1.5)
        cam((lerp(1.2, -.3, ease(u)), lerp(-1.5, -1.3, u), lerp(.95, 1.35, u)), (-.05, .85, lerp(.90, 1.06, u)), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_cross(S, T):
    """No! He crosses the salt as if he had trained himself! Low over a white crystal desert under the lamp: the one with the green bow ploughs through the salt towards us, arms high; crystals roll away left and right."""
    school(.9, desks=False)
    Y.boxes("tb", [(0, .8, .70, 2.6, .62, .03)], mat("y_dk", (.34, .16, .05), .45, bump=.3, bscale=9), None, 0, 1, .012)
    q = random.Random(4)
    n = 900
    P = np.array([(q.uniform(-1.7, 1.7), .8 + q.uniform(-.55, .55), .73, q.uniform(.018, .042), q.uniform(0, 6.28), q.uniform(-.6, .6)) for _ in range(n)])
    C_ = np.array([(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float)
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    SL = K.mesh("slt", np.zeros((n * 8, 3)), [tuple(8 * i + e for e in g) for i in range(n) for g in F], SALT(), None, smooth=False)
    w_ = SL.modifiers.new("b", "BEVEL")
    w_.width, w_.segments = .004, 1
    B2 = Y.Blob((0, .72, .73), None, False, 5, 2)
    BW = bow(B2)
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        x = lerp(1.75, -1.15, ease(seg(u, .0, .85)) * .7 + .3 * seg(u, 0, .85))
        g = math.sin(lt * 10)
        go = 1 - seg(u, .82, .9)
        B2.E.location.x = x
        B2.set(t, .22, .32 + .03 * g * go, (-.10 * go, 0), ((-.27, -.06, .44 + .06 * g), (.27, -.06, .44 - .06 * g)), .12, pw=3.)
        putbow(BW, B2, .22, .32)
        dx, dy = P[:, 0] - x, P[:, 1] - .72
        past = 1 / (1 + np.exp(-(dx + .12) * 26))                                    # crystals the drop has reached
        push = np.where(np.abs(dy) < .27, np.sign(dy + 1e-9) * (.27 - np.abs(dy)), 0) * past
        fl = np.exp(-((dx - .05) / .12) ** 2) * (np.abs(dy) < .36) * go
        X, Y_ = P[:, 0] + .05 * past * (np.abs(dy) < .27), P[:, 1] + push * 1.15
        Z = P[:, 2] + P[:, 3] + .10 * fl * (.4 + P[:, 5] ** 2 * 2)
        a, b_ = P[:, 4] + push * 9, P[:, 5] + push * 14
        ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b_), np.sin(b_)
        q0 = C_[None] * P[:, 3][:, None, None]
        yy = q0[..., 1] * cb[:, None] - q0[..., 2] * sb[:, None]
        zz = q0[..., 1] * sb[:, None] + q0[..., 2] * cb[:, None]
        A.put(SL, np.stack([X[:, None] + q0[..., 0] * ca[:, None] - yy * sa[:, None], Y_[:, None] + q0[..., 0] * sa[:, None] + yy * ca[:, None], Z[:, None] + zz], -1).reshape(-1, 3))
        z.location, z.rotation_euler = (-.55, 1.85, 0), (0, 0, .15)
        h = ease(seg(u, .45, .60))
        zi(T, t, z, (.34, -.22, lerp(1.06, 1.60, h) + .04 * g * h, -1.2 * h, 0), (-.34, -.22, lerp(1.06, 1.60, h) - .04 * g * h, -1.2 * h, 0), 1, yaw=lerp(.4, 0, u), pitch=.16, brows=.5 + .5 * h, blink=lt - 1.5)
        cam((lerp(-.5, -1.35, ease(u)), lerp(-.75, -.95, u), lerp(1.0, 1.35, u)), (lerp(.75, -.80, ease(u)), .95, lerp(.95, 1.18, u)), 23, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_books(S, T):
    """Without a book and without a teacher? Burghi between two swaying towers of books; he pulls one out at the bottom and the tower comes down on him."""
    school(desks=False)
    b = Y.burghi()
    q = random.Random(5)
    BK = []
    for sd in (-1, 1):
        for i in range(17):
            E = K.empty("bo", (0, 0, 0))
            w_, d, h = q.uniform(.16, .21), q.uniform(.12, .15), q.uniform(.032, .05)
            K.prim("cube", "bo", (Y.RUST, Y.GREEN, Y.SAFF, Y.WALN, Y.TILE)[q.randrange(5)](), E, scale=(w_, d, h), size=2, bevel=.008)
            K.prim("cube", "bo", Y.PAPER(), E, loc=(.0, -.008, 0), scale=(w_ - .008, d, h - .010), size=2)
            BK.append((E, sd, i, h, q.uniform(-.04, .04), q.uniform(-.4, .4), q.uniform(0, .10)))

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        ft = max(0, u - .62)
        top = {-1: 0, 1: 0}
        for E, sd, i, h, dx, a, d in BK:
            zz = top[sd] + h
            top[sd] += 2 * h
            sw = .012 * i * i * .06 * s * sd
            x, y, r = sd * .62 + dx + sw, .95, a
            if sd == 1:
                f = max(0, ft - d * .5 - (.017 * (17 - i) * .1)) / .30
                x = x - .50 * min(1, f) * (i / 16) - .25 * f * (i / 16)
                y -= .55 * min(1.2, f) * (i / 16)
                zz = max(h + .05 * (i % 3), zz - 2.2 * f * f)
                E.rotation_euler = (3.5 * f * (i / 16), -4 * f * (i / 16), r + 2 * f)
            else:
                E.rotation_euler = (0, .02 * s, r)
            E.location = (x, y, zz)
        k = seg(u, .60, .64)
        bu(T, t, lt, b, -.04, 1.12, .20 * s, z=.10 - .06 * seg(u, .72, .8), look=(lerp(.7 * s, .8, k), lerp(-.1, .6, k)), wide=1, brow=lerp(-.5, 1, k), tilt=.10 * s, arms=(1.5 + .3 * s, 1.5 - .3 * s + .6 * k), blink=lt - 1.2)
        cam((lerp(-.9, .7, ease(u)), lerp(-1.6, -1.4, u), lerp(1.45, 1.2, u)), (.0, 1.0, lerp(.95, .88, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_only(S, T):
    """Only by touching. Ziad's forefinger and the yellow fingertip: they meet; small lights run over from one to the other."""
    school(.85, desks=False)
    desk(.20, .85, s=1.25)
    B1 = Y.Blob((.42, .82, .905), None, True, 5, 2)
    z = Y.ziad((0, 0, 0), 0)
    n = 40
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (1, .62, .16), 2.4, "du")
    LL = K.light("POINT", (0, .55, 1.30), 0, (1, .66, .24), .06)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .42))
        g = math.sin(lt * 3)
        z.location, z.rotation_euler = (-.52, 1.45, 0), (0, 0, .45)
        i = Matrix.Rotation(-.45, 4, "Z") @ Matrix.Translation((.52, -1.45, 0))
        c = Vector((.04, .74, 1.28))
        p = i @ c.lerp(Vector((-.18, .85, 1.12)), 1 - k)
        zi(T, t, z, (p.x, p.y, p.z, -.1, .5), (-.26, -.24, 1.03 + .01 * g, .1, .3), 1, yaw=.20, pitch=.20, brows=.6, blink=lt - 1.3)
        tip = c + Vector((.10, -.03, .02)) - B1.E.location
        B1.set(t, .21, .32, (-.05 * k, 0), ((lerp(-.24, tip.x, k), lerp(-.06, tip.y, k), lerp(.28, tip.z, k)), (.24, -.06, .30 + .04 * g)), .14, pw=3.)
        f = (q[:, 0] + lt * .8) % 1
        x = .36 - .66 * f
        DU.set(np.column_stack([x, .70 + .06 * (q[:, 1] - .5), 1.28 - 1.1 * (f - .5) ** 2 + .05 * (q[:, 2] - .5)]), (.003 + .005 * q[:, 3]) * (seg(u, .42, .5)) + 1e-6)
        LL.data.energy = 12 * seg(u, .42, .55)
        cam((lerp(.9, -.25, ease(u)), lerp(-.95, -.65, u), lerp(1.55, 1.42, u)), (lerp(-.10, .0, u), .95, lerp(1.32, 1.34, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_maths(S, T):
    """Give me your hand, I have an exam in mathematics! Burghi has got hold of Ziad's hand and presses it on his own forehead with eyes shut; Ziad pulls the other way with all his might."""
    school()
    b = Y.burghi()
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        k = ease(seg(u, .10, .34))
        p = .05 * s * k
        bu(T, t, lt, b, -.38 + p * .6, .95, .35, z=.12, look=(.5, .1), wide=lerp(.6, -.2, seg(u, .5, .6)), brow=lerp(.9, .3, k), tilt=.10 * k + .03 * s, arms=(1.1 + .2 * s, 2.05), blink=lt - 1.0 if u < .5 else 9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world @ Vector((.10, -.36, .30))
        h2 = bpy.data.objects["b_hand.1"].matrix_world.translation
        z.location, z.rotation_euler = (.55 + p, 1.10, 0), (0, .10 * k, -.35)
        bpy.context.view_layer.update()
        q = z.matrix_basis.inverted() @ h.lerp(h2, .35)
        zi(T, t, z, (.44, -.10, 1.22 + .05 * s, -.6, -.2), (lerp(-.24, q.x, k), lerp(-.30, q.y, k), lerp(1.04, q.z, k), -.6, .3), 1, yaw=lerp(-.35, .15, seg(u, .5, .7)), pitch=.05, brows=.9, blink=lt - 1.9)
        cam((lerp(-.7, .55, ease(u)), lerp(-1.5, -1.3, u), lerp(1.2, 1.5, u)), (.05, 1.0, lerp(1.10, 1.18, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim
