"""FILM 25, scene 9: the bottom drawer. First idea: a black hole. It eats a sock, a pencil, a chair."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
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
SOURCES = [(0, 0, "Simons Foundation"), (2, 2, "arXiv 2410.14778"), (4, 4, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_open)), dict(t0=w(0) - .3, f=live(s_look)), dict(t0=w(1) - .3, f=live(s_toe)), dict(t0=w(2) - .3, f=live(s_five)), dict(t0=g(2, .50), f=live(s_wide)), dict(t0=e(2) + .15, f=live(s_pull)), dict(t0=w(3) - .3, f=live(s_shout)),
            dict(t0=w(4) - .3, f=live(s_light)), dict(t0=w(5) - .3, f=live(s_dream)), dict(t0=w(6) - .3, f=live(s_shut)), dict(t0=w(7) - .3, f=live(s_where)), dict(t0=w(8) - .3, f=live(s_slide)), dict(t0=w(9) - .3, f=live(s_rival))]


def pit(loc=(0, .9, .32), r=.20, w=1.0, h=.62, d=.9, k=1.):
    """The bottom drawer, pulled out, with the thing floating in it. Returns (drawer, hole)."""
    DR = O.Drawer(loc, w, h, d)
    DR.set(1)
    HO = O.Hole((0, .42, .30), r, .30, DR.B)
    l = K.light("POINT", (loc[0], loc[1] - .45, loc[2] + .75), 14 * k, (1, .60, .22), .12)
    return DR, HO


def s_open(S, T):
    """The office at night. The lowest drawer of the wall slides out all by itself; two lamps lean over on their cables to look into it; paper creeps over the floor."""
    O.back(1.9, seed=111, k=.6, lamps=(), w=10, h=6)
    DR, HO = pit((0, 1.86, .33))
    PV = []
    for x in (-1.15, 1.15):
        P_ = K.empty("pvt", (x, 1.2, 3.4))
        O.lamp((0, 0, -1.35), 1., 45, P_)
        PV.append((P_, x))
    PP = [K.prim("cube", "pp", O.IVOR(), None, scale=(.07, .10, .0015), size=2) for _ in range(12)]
    q = np.random.default_rng(3).random((12, 3))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .65))
        DR.set(k, .5 * math.sin(50 * lt) * (0 < k < 1))
        HO.set(t, k)
        for P_, x in PV:
            P_.rotation_euler = (-.30 * k + .03 * math.sin(3 * lt), (.42 if x < 0 else -.42) * -k, 0)
        for o, p in zip(PP, q):
            a = 6.28 * p[0]
            r = lerp(2.0 + p[1], .75 + .5 * p[1], k)
            o.location = (r * math.cos(a), 1.0 - abs(r * .7 * math.sin(a)), .006 + .03 * abs(math.sin(9 * lt + 6 * p[2])) * k)
            o.rotation_euler = (.15 * math.sin(11 * lt + p[1]) * k, 0, 6 * p[2] + k)
        cam((lerp(-1.5, -.5, ease(u)), lerp(-2.4, -1.35, ease(u)), lerp(1.1, 1.55, u)), (0, 1.5, lerp(1.0, .55, ease(u))), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_look(S, T):
    """This is the first idea. In the place of the heart now: a black hole. From behind the drawer: its front board, the black ball with its ring of fire, and over it the two faces lit from below."""
    O.back(2.6, seed=112, k=.45)
    DR = O.Drawer((0, .10, .42), 1.3, .55, .8)
    HO = O.Hole((0, .52, .95), .27, .24)
    K.light("POINT", (0, .45, .98), 26, (1, .56, .20), .25)
    z, b = O.ziad(), O.burghi()

    def anim(t, lt, u):
        DR.set(0)
        HO.set(t)
        z.location, z.rotation_euler = (-.66, 1.10, 0), (0, 0, .30)
        zi(T, t, z, (.40, -.28, 1.12, -.8, .4), None, .9, yaw=.10, pitch=.26, lean=.05, brows=.3, blink=lt - 1.2)
        bu(T, t, lt, b, .62, 1.15, -.28, z=.02, look=(-.4, -.7), wide=1, brow=-.3, nod=.18, tilt=-.06, arms=(1.4, 1.4), blink=lt - .8)
        cam((lerp(.70, -.25, u), lerp(-1.45, -1.05, u), lerp(1.45, 1.20, u)), (0, .7, lerp(1.10, 1.06, u)), 22, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_toe(S, T):
    """A hole? I have got a sock with a hole in it. He holds the sock up to the light, puts a claw through the toe and wiggles it."""
    O.back(2.8, seed=113)
    b = O.burghi()
    SK = O.Sock(None, .92)

    def anim(t, lt, u):
        bu(T, t, lt, b, .06, .45, .12, z=0, look=(-.6, .0), wide=.4, brow=.8, tilt=-.08 + .04 * math.sin(4 * lt), arms=(2.55, 1.2), blink=lt - .8)
        bpy.context.view_layer.update()
        SK.rest(t, .10)
        SK.E.location, SK.E.rotation_euler = O.claw(-1) + Vector((-.02, -.05, -.02)), (0, .06 * math.sin(3 * lt), PI)
        cam((lerp(-.40, .15, u), lerp(-1.55, -1.30, u), lerp(1.20, 1.10, u)), (-.10, .4, 1.00), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_five(S, T):
    """Five suns are in it. A letter press on the counter: five small suns sit in it like oranges; the screw comes down, they squeal, light squirts out, and there is nothing left but a black pip."""
    O.back(2.8, seed=114, k=.7)
    O.counter((0, .45, 0), 2.0, bell=False)
    K.prim("cube", "ps", O.BRASS(), None, loc=(0, .40, .86), scale=(.60, .26, .035), size=2, bevel=.012)
    for s in (-1, 1):
        K.prim("cylinder", "ps", O.BRASS(), None, loc=(s * .55, .40, 1.30), radius=.035, depth=.90, vertices=30)
    K.prim("cube", "ps", O.BRASS(), None, loc=(0, .40, 1.76), scale=(.62, .10, .06), size=2, bevel=.02)
    PL = K.empty("prs", (0, .40, 1.4))
    K.prim("cube", "ps", O.EMER(), PL, scale=(.50, .24, .045), size=2, bevel=.015)
    K.prim("cylinder", "ps", O.BRASS(), PL, loc=(0, 0, .45), radius=.05, depth=.90, vertices=30)
    WH = K.empty("prw", (0, 0, .92), PL)
    K.tube("ps", [(-.34, 0, 0), (0, 0, 0), (.34, 0, 0)], .022, O.BRASS(), WH)
    for s in (-1, 1):
        K.prim("uv_sphere", "ps", O.WOOD(1), WH, loc=(s * .36, 0, 0), radius=.05, segments=26, ring_count=18)
    SS = [O.Star((-.40 + .20 * i, .36, .99), .085, es=.75, flames=12) for i in range(5)]
    PI_ = K.prim("uv_sphere", "pip", O.DARK(), None, loc=(0, .30, .925), radius=.028, segments=30, ring_count=20)
    RG = K.prim("torus", "pip", O.AMB(4.), None, loc=(0, .30, .925), rot=(PI / 2, 0, 0), major_radius=.036, minor_radius=.0035, major_segments=50)
    D_ = W.Dots(260, (1, .56, .10), 2.4, "o_sp")
    q = np.random.default_rng(2).random((260, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .62))
        op = ease(seg(u, .74, .95))
        zz = lerp(1.30, .945, k) + .45 * op
        PL.location.z = zz
        WH.rotation_euler.z = -16 * k + 14 * op
        h = max(.02, min(1, (zz - .045 - .895) / .17))
        for i, s in enumerate(SS):
            x = lerp(-.40 + .20 * i, 0, ease(seg(k, .55, 1)))
            q_ = (1 - ease(seg(k, .80, 1)))
            s.E.location = (x, .36, .895 + .085 * h)
            s.E.scale = (.085 * (1 + .25 * (1 - h)) * max(.05, q_), .085, .085 * h)
            s.set(t + i, (0, .9), 1, .4 + .5 * (1 - h), 9, 1 + 1.2 * (1 - h), 1, brow=-.8)
            for o in O.under(s.E):
                o.hide_render = k >= .985
        for o in (PI_, RG):
            o.hide_render = k < .985
        a = np.clip((k - .55) * 2.2 - .5 * q[:, 0], 0, 1)
        s_ = np.where(q[:, 1] < .5, -1, 1)
        D_.set(np.column_stack([s_ * (.45 + 1.1 * a), .2 + .5 * (q[:, 2] - .5), .95 + .5 * a * q[:, 3] - .5 * a * a]), .010 * np.sin(PI * a))
        cam((lerp(-.55, .12, u), lerp(-1.25, -.75, ease(u)), lerp(1.45, 1.12, u)), (0, .4, lerp(1.22, 1.04, ease(u))), 22, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_wide(S, T):
    """...and it is only thirty kilometres wide. A paper map on the table with a paper town, roads, two green pins; the black ball rolls over it and fits exactly between the pins, light bending round it."""
    A.air("office", .7, (0, 0, .2))
    K.prim("cube", "mp", O.WOOD(1), None, loc=(0, .3, -.05), scale=(3, 2.2, .04), size=2)
    K.prim("cube", "mp", mat("o_map", (.74, .62, .36), .8, bump=.2, bscale=30), None, loc=(0, .3, 0), rot=(0, 0, .06), scale=(1.5, 1.0, .004), size=2)
    q = random.Random(9)
    P = [(-1.6, -.2), (-.7, .05), (0, .30), (.6, .42), (1.55, .95)]
    K.tube("rv", [(x, y, .004) for x, y in P], .035, mat("o_rv", (.05, .34, .26), .3, coat=.6), None)
    for k in range(9):
        x, y = q.uniform(-1.2, 1.2), q.uniform(-.5, 1.1)
        a = q.uniform(0, 3.1)
        K.tube("rd", [(x - 1.1 * math.cos(a), y - .8 * math.sin(a), .004), (x, y + .05, .004), (x + 1.1 * math.cos(a), y + .8 * math.sin(a), .004)], .007, mat("o_rd", (.66, .24, .03), .7), None)
    cs = [mat("o_hc%d" % i, c, .85, bump=.4, bscale=16) for i, c in enumerate(((.46, .22, .06), (.12, .22, .12), (.52, .36, .14), (.34, .10, .035), (.24, .20, .09)))]
    for i in range(170):
        a, r = q.uniform(0, 6.28), .95 * q.random() ** .8
        h = q.uniform(.015, .05) + .05 * max(0, .5 - r)
        K.prim("cube", "hs", cs[i % 5], None, loc=(r * math.cos(a), .3 + .8 * r * math.sin(a), h / 2 + .004), rot=(0, 0, q.uniform(0, 3)), scale=(q.uniform(.012, .028), .014, h / 2), size=2)
    for s in (-1, 1):
        K.tube("pn", [(s * .52, .28, 0), (s * .54, .27, .42)], .006, O.BRASS(), None)
        K.prim("uv_sphere", "pn", O.EMER(), None, loc=(s * .54, .27, .44), radius=.035, segments=26, ring_count=18)
    HO = O.Hole((0, .28, .52), .46, .2, disc=False)
    l = K.light("POINT", (0, -.15, 1.05), 9, (1, .62, .24), .2)
    K.light("AREA", (-1.2, -.8, 2.0), 40, (1, .80, .50), .9, (0, .3, 0)).visible_glossy = False

    def anim(t, lt, u):
        HO.set(t)
        k = ease(seg(u, 0, .55))
        HO.E.location = (lerp(-2.0, 0, k), .28, .52 + .06 * math.sin(3 * lt))
        cam((lerp(-.8, .35, u), lerp(-1.45, -1.25, u), lerp(1.15, .85, u)), (0, .3, lerp(.30, .40, u)), 21, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_pull(S, T):
    """The sock is drawn towards the hole: longer, thinner, a saffron noodle; it winds once round the ball, and is gone."""
    A.air("office", .5, (0, 0, 1))
    O.back(3.4, seed=115, k=.5)
    HO = O.Hole((.55, 1.1, 1.05), .34, .20)
    K.light("POINT", (.4, .6, 1.5), 16, (1, .60, .22), .15)
    SK = O.Sock(None, 1.)
    b = O.burghi()

    def anim(t, lt, u):
        HO.set(t)
        bu(T, t, lt, b, -.95, 1.0, .85, z=0, look=(.8, -.1), wide=1, brow=-.8, tilt=.10, arms=(1.2, 1.75), blink=9)
        bpy.context.view_layer.update()
        A_ = O.claw(1) + Vector((.03, -.03, .02))
        C_ = np.array((.55, 1.1, 1.05))
        s0, s1 = lerp(0, 1, ease(seg(u, .55, .92))), ease(seg(u, .0, .55))
        P, w_ = [], []
        for j in range(SK.n):
            f = lerp(s0 * .98, max(s0 * .98 + .02, lerp(.22, 1, s1)), j / (SK.n - 1))
            if f < .55:
                g_ = f / .55
                p = np.array(A_) * (1 - g_) + (C_ + np.array((-.30, -.42, .28))) * g_
                p[2] += .06 * math.sin(PI * g_) * math.sin(7 * lt)
                r = lerp(.62, .30, g_)
            else:
                g_ = (f - .55) / .45
                a = lerp(math.atan2(.28, -.30), math.atan2(.28, -.30) - 5.2, g_)
                R = lerp(.41, .22, g_)
                p = C_ + np.array((R * math.cos(a), -.42 * (1 - g_ * .9), R * math.sin(a)))
                r = lerp(.30, .05, g_)
            P.append(p)
            w_.append(r)
        SK.line(P, w_)
        SK.o.hide_render = u > .93
        cam((lerp(-.65, .25, u), lerp(-1.25, -.85, u), lerp(1.40, 1.15, u)), (lerp(-.15, .30, u), 1.0, 1.10), 21, roll=lerp(-.05, .10, u))
        return {}
    return anim


def s_shout(S, T):
    """My sock! Give me back my sock! Seen from the bottom of the drawer past the black ball: he hangs over the edge and shakes both claws."""
    O.space(.5)
    st = O.stars(400, 116, r=40)
    for s in (-1, 1):
        K.prim("cube", "da", O.WOOD(1), None, loc=(s * 1.0, .8, .35), scale=(.04, 1.0, .5), size=2, bevel=.01)
        K.prim("cube", "da", O.WOOD(1), None, loc=(0, .8 + s * 1.0, .35), scale=(1.0, .04, .5), size=2, bevel=.01)
    HO = O.Hole((.50, .62, .62), .15, .4, disc=False)
    K.light("POINT", (.15, .75, .7), 26, (1, .62, .25), .12)
    K.light("AREA", (-1.2, -.8, 2.6), 40, (1, .84, .56), .8, (0, 1.6, 1.4)).visible_glossy = False
    b = O.burghi()

    def anim(t, lt, u):
        st(t)
        HO.set(t)
        bu(T, t, lt, b, -.12, 1.75, 0, z=.18, look=(.2, -.6), wide=.9, brow=-1.0, tilt=.10 * math.sin(7 * lt), nod=.45, arms=(2.0 + .5 * math.sin(13 * lt), 2.0 - .5 * math.sin(13 * lt)), blink=lt - .9)
        cam((lerp(.25, -.20, u), -.05, lerp(.18, .30, u)), (.04, 1.6, 1.28), 17, roll=lerp(-.16, .12, u))
        return {}
    return anim


def s_light(S, T):
    """What goes in does not come out, not even light. Three beams of light fly past the ball: the first bends, the second goes half round, the third turns in and is gone."""
    O.space()
    st = O.stars(1100, 117)
    HO = O.Hole((0, 3.2, 0), .62, .14)
    n = 700
    TR = []
    for b0 in (1.25, 1.02, .84, .66, .50, -.70, -.90, -1.08):
        x, z, vx, vz = -3.6, b0 * 1.6, 1., 0.
        P, r_ = [], 9
        for i in range(n):
            r = math.hypot(x, z)
            if r < .60:
                break
            L2 = (x * vz - z * vx) ** 2
            a = -1.5 * .62 * .92 * L2 / r ** 5
            vx, vz = vx + a * x * .012, vz + a * z * .012
            x, z = x + vx * .012, z + vz * .012
            P.append((x, 3.2 - .25 * (abs(x) < 1.2), z))
            if abs(x) > 4:
                break
        TR.append(np.array(P))
    D_ = [W.Dots(150, (1, .62, .14), 3., "o_ry") for _ in TR]

    def anim(t, lt, u):
        st(t)
        HO.set(t, .7)
        for j, (P, d) in enumerate(zip(TR, D_)):
            f = (np.arange(150) / 150 * .45 + 1.35 * ((.50 * lt + .29 * j) % 1) - .42)
            ok = (f > 0) & (f < len(P) / n)
            i = np.clip((f * n).astype(int), 0, len(P) - 1)
            d.set(np.where(ok[:, None], P[i], 0 * P[i] + 90), .016 * (np.arange(150) / 150) ** .6)
        cam((lerp(-1.0, .5, u), lerp(-1.6, -1.2, u), lerp(.6, .15, u)), (0, 3.2, 0), 20, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_dream(S, T):
    """The dream of every lost property office: one drawer is enough! Hats, boots, a globe, cases, his whole shelf, all circle above the drawer and vanish in it; he dances underneath."""
    O.back(3.0, seed=118, w=11, h=6)
    HO = O.Hole((.55, 1.5, 1.95), .24, .25)
    K.light("POINT", (.4, 1.0, 2.2), 16, (1, .62, .24), .2)
    b = O.burghi()
    TH = O.things(5, 17, ((0, 0.01), (0, .01)), 0, .75)
    for o in TH[::6]:
        o.location.z = -90
    TH = [o for i, o in enumerate(TH) if i % 6 != 0]
    q = np.random.default_rng(5).random((len(TH), 3))

    def anim(t, lt, u):
        HO.set(t)
        for o, p in zip(TH, q):
            f = (p[0] + .22 * lt) % 1
            r = lerp(1.9, .12, f ** 1.2)
            a = 6.28 * p[1] + 2.2 * lt * (1 + 1.2 * f)
            o.location = (.55 + r * math.cos(a), 1.5 + .55 * r * math.sin(a), 1.95 - .10 + .28 * r * math.sin(a + .5))
            s = lerp(.75, .08, f ** 2)
            o.scale = (s, s, s * (1 + 1.5 * f ** 4))
            o.rotation_euler = (2 * lt + 6 * p[2], 1.4 * lt, a)
        bu(T, t, lt, b, -.45, .55, .30 * math.sin(4 * lt), z=.06 * abs(math.sin(7 * lt)), look=(.4, .7), wide=.8, brow=1, tilt=.14 * math.sin(7 * lt), arms=(2.5 + .4 * math.sin(7 * lt), 2.5 - .4 * math.sin(7 * lt)), blink=lt - 1.1)
        cam((lerp(.40, -.35, u), lerp(-1.95, -1.65, u), lerp(1.0, 1.25, u)), (.10, .9, 1.42), 20, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_shut(S, T):
    """Do not touch it, Burghi. Shut the drawer, quick! Ziad leans on the drawer with both hands; it fights back; Burghi's hat of glasses and one arm are already stretched towards the crack."""
    O.back(1.9, seed=119, w=10, h=6, lamps=((-1.6, 1.2, 2.75), (1.7, 1.2, 2.75)))
    DR, HO = pit((.10, 1.86, .62), .20)
    z, b = O.ziad(), O.burghi()
    PP = [K.prim("cube", "pp", O.IVOR(), None, scale=(.07, .10, .0015), size=2) for _ in range(14)]
    q = np.random.default_rng(3).random((14, 3))

    def anim(t, lt, u):
        k = 1 - ease(seg(u, .30, .95)) * (1 - .12 * abs(math.sin(9 * lt)))
        DR.set(lerp(.25, .85, k), math.sin(43 * lt))
        HO.set(t, k)
        y = 1.86 - lerp(.25, .85, k) * .83
        z.location, z.rotation_euler = (.62, y - .30, 0), (0, 0, PI - .95)
        zi(T, t, z, (.16, -.42, .98, -.2, 1.2), (-.18, -.42, .98, -.2, 1.2), 1, yaw=.45, pitch=.10, lean=.18, brows=-.4, lids=.1, blink=lt - .8)
        bu(T, t, lt, b, -.78, .55, .75, z=0, look=(.7, -.2), wide=1, brow=-.6, tilt=.16, arms=(1.2, 1.65 + .04 * math.sin(30 * lt)), blink=9)
        for o, p in zip(PP, q):
            f = (p[0] + .9 * lt) % 1
            o.location = (lerp(-2.4 + 4.8 * p[1], .1, f), lerp(-.4, y + .5, f), lerp(.3 + 1.6 * p[2], .95, f))
            o.rotation_euler = (9 * f, 5 * f, 6 * p[2])
            s = 1 - f ** 4
            o.scale = (.07 * s, .10 * s, .0015)
        cam((lerp(-.55, .10, u), lerp(-2.1, -1.85, u), lerp(1.45, 1.25, u)), (.0, 1.0, 1.02), 20, roll=lerp(-.06, .05, u) + .004 * math.sin(44 * lt))
        return {}
    return anim


def chair():
    E = K.empty("ofc", (0, 0, 0))
    K.prim("cylinder", "oc", mat("o_se", (.32, .045, .012), .9, sss=.05), E, loc=(0, 0, .50), radius=.22, depth=.07, vertices=50, bevel=.02)
    K.prim("cylinder", "oc", O.BRASS(), E, loc=(0, 0, .30), radius=.028, depth=.36, vertices=20)
    for i in range(4):
        a = PI / 2 * i + .4
        K.tube("oc", [(0, 0, .13), (.22 * math.cos(a), .22 * math.sin(a), .07)], .022, O.WOOD(1), E)
        K.prim("uv_sphere", "oc", O.BRASS(), E, loc=(.23 * math.cos(a), .23 * math.sin(a), .035), radius=.035, segments=18, ring_count=12)
    for s in (-1, 1):
        K.tube("oc", [(s * .16, .18, .50), (s * .17, .24, .80), (s * .13, .27, 1.02)], .016, O.WOOD(1), E)
    K.prim("cube", "oc", O.WOOD(0), E, loc=(0, .265, .92), scale=(.18, .02, .11), size=2, bevel=.015)
    return E


def s_where(S, T):
    """Where is the pencil? And where is the chair? He feels behind his ear, looks left; behind him the chair rolls quietly out of the picture to the right; he sits down on nothing."""
    O.back(2.8, seed=120, w=11, h=6)
    b = O.burghi()
    for o in O.under(bpy.data.objects["bpen"]):
        o.hide_render = True
    CH = chair()

    def anim(t, lt, u):
        s = ease(seg(u, .80, .92))
        bu(T, t, lt, b, .05, .40, .15, z=-.30 * s, look=(lerp(-.8, .5, ease(seg(u, .45, .6))), .1), wide=.6 + .4 * s, brow=-.3, tilt=.10 * math.sin(3 * lt), arms=(lerp(2.3, 1.2, seg(u, .40, .55)), 1.2 + 1.0 * s), blink=lt - .9)
        CH.location, CH.rotation_euler = (lerp(-.35, 2.6, ease(seg(u, .25, .95))), 1.15, 0), (0, .05 * math.sin(20 * lt), 2.6 * u)
        cam((lerp(.30, -.20, u), lerp(-1.75, -1.60, u), lerp(1.05, 1.15, u)), (.08, .5, lerp(1.06, .98, s)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_slide(S, T):
    """Whatever comes too near to it is lost. The long office tilts towards the end: lamps, papers, cases, umbrellas, a ladder, everything flies down the aisle into a small black point with a gold rim."""
    O.office(seed=121, wide=2.7, k=.7, lamps=5)
    HO = O.Hole((0, 14, 1.7), 1.15, .22)
    K.light("POINT", (0, 11, 2), 300, (1, .58, .2), .6)
    TH = O.things(8, 23, ((0, .01), (0, .01)), 0, 1.)
    for o in TH[::6]:
        o.location.z = -90
    TH = [o for i, o in enumerate(TH) if i % 6 != 0]
    PP = [K.prim("cube", "pp", O.IVOR(), None, scale=(.10, .14, .002), size=2) for _ in range(40)]
    q = np.random.default_rng(6).random((70, 4))

    def anim(t, lt, u):
        HO.set(t)
        for o, p in zip(TH + PP, q):
            f = (p[0] + .30 * lt * (.7 + .6 * p[3])) % 1
            g_ = f ** 1.7
            a = 6.28 * p[1] + 5 * g_
            r = lerp(1.35, .15, g_)
            o.location = (r * math.cos(a), lerp(-2.6, 13.2, g_), 1.7 + r * .95 * math.sin(a))
            o.rotation_euler = (4 * f + 6 * p[2], 5 * f, 3 * f)
        cam((lerp(.5, -.25, u), lerp(-3.0, -2.0, ease(u)), lerp(1.5, 1.75, u)), (0, 8, 1.7), 17, roll=lerp(-.20, .25, u))
        return {}
    return anim


def s_rival(S, T):
    """So he is not lost at all. He is my rival! Nose to nose: Burghi against the black ball; he puffs himself up; the ball's ring flares; he takes his glasses out of its reach."""
    O.back(3.0, seed=122, w=10, h=6)
    HO = O.Hole((.52, .75, 1.12), .25, .16)
    K.light("POINT", (.40, .25, 1.45), 12, (1, .60, .22), .15)
    b = O.burghi()

    def anim(t, lt, u):
        HO.set(t, 1 + .5 * math.exp(-((u - .75) / .08) ** 2))
        k = ease(seg(u, .3, .6))
        bu(T, t, lt, b, lerp(-.62, -.40, k), lerp(.62, .70, k), .95, z=.04 * k, look=(.45, .0), wide=-.1, brow=-1.2, tilt=.05 * math.sin(3 * lt), nod=.05, arms=(1.0, 1.55), blink=lt - .7)
        cam((lerp(-.10, .20, u), lerp(-1.25, -.95, u), lerp(1.05, 1.15, u)), (.02, .72, 1.12), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim
