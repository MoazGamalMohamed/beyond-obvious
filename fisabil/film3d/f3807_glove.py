"""FILM 38, scene 7: inside the glove.

Lines: 0 B I punched the wall once, and spent a week in the workshop | 1 Z and he punches hundreds of times, and his hand is sound | 2 B come, let's open the glove! I want to see | 3 Z on top a hard layer that does not break easily | 4 B and below? a staircase that turns! | 5 Z wound fibres! every layer turns a little over its sister | 6 B like a feast cake! | 7 Z a clever cake! the dangerous waves get lost in it before they reach his arm | 8 B I want a helmet of it! and a car! and a door! | 9 Z scientists study it, to make better armour"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from punch import GUARD, SPREAD, Champ, jab, key, water
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "CBC"), (3, 3, "Northwestern"), (5, 5, "Northwestern"), (7, 7, "Northwestern"), (9, 9, "Northwestern")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_workshop)), dict(t0=w(1) - .3, f=live(s_hundreds)), dict(t0=w(2) - .3, f=live(s_open)), dict(t0=w(3) - .3, f=live(s_hard)),
            dict(t0=w(4) - .3, f=live(s_stairs)), dict(t0=w(5) - .3, f=live(s_fibres)), dict(t0=w(6) - .3, f=live(s_cake)), dict(t0=w(7) - .3, f=live(s_maze)),
            dict(t0=w(8) - .3, f=live(s_wish)), dict(t0=w(9) - .3, f=live(s_armour))]


def clinic(seed=1, k=1.):
    """A repair shop in a great empty shell: honey walls, hanging tools, a round window to the reef."""
    bb = water("amb38", 1.2, start=8, far=30, seed=seed, rays=False, bub=18)
    n, h = 80, 50
    v = [((3.7 + .09 * math.sin(18 * PI * i / n)) * math.sin(PI * (i / n - .5) * 1.25), 2.2 + (2.9 + .09 * math.sin(18 * PI * i / n)) * math.cos(PI * (i / n - .5) * 1.25), 5.2 * j / h) for j in range(h) for i in range(n)]
    K.mesh("clw", v, OK.grid(n, h), mat("p_clw", (.52, .30, .10), .45, coat=.4, bump=.3, bscale=10, col2=(.66, .44, .18), cscale=2.4, sss=.1))
    cyl(mat("p_clf", (.24, .14, .055), .6, coat=.4, bump=.3, bscale=14), None, (0, 2.6, -.05), 4.2, .10, n=80)
    ring(R.GOLD(), None, (1.5, 4.78, 1.9), .52, .07, (PI / 2, 0, -.42))
    ball(glow("p_prt", (.24, .62, .26), .8), None, (1.52, 4.82, 1.9), (.50, .02, .50), (0, 0, -.42))
    for i in range(7):                                                                    # tools on a rail
        x = -2.3 + .34 * i
        y = 4.55 - .06 * abs(i - 2) + .02
        K.tube("tl", [(x, y, 1.85), (x, y, 1.45)], .020, O.WOOD(i % 2), None)
        (ring if i % 2 else ball)(IRON(), None, (x, y, 1.38), *((.055, .018, (PI / 2, 0, 0)) if i % 2 else ((.055, .025, .075),)))
    K.tube("rl", [(-2.5, 4.55, 1.88), (-.1, 4.62, 1.88)], .016, R.GOLD(), None)
    j = R.jelly((-.2, 2.8, 2.45), .34, 40, seed=seed, n=8)
    key(.85 * k, (0, 2.5, .9))

    def f(t):
        bb(t)
        j(t)
    return f


FIB = ((.93, .62, .20), (.80, .36, .070), (.62, .20, .030), (.88, .50, .12), (.52, .36, .10), (.74, .56, .24))


class Glove:
    """The great glove on a stand; the front lid lifts like the lid of a cake dish: shell, zigzag layer, turning layers, a soft heart. set(open 0..1)."""

    def __init__(self, loc=(0, 2.6, 0), r=.72):
        E = self.E = K.empty("glo", loc)
        self.r = r
        g = mat("p_ggchamp", (.62, .050, .010), .22, coat=1., sss=.06)
        cr = mat("p_enm", (.94, .84, .60), .16, coat=1.)
        o = K.prim("uv_sphere", "glb", g, E, scale=(r, r, r), segments=120, ring_count=70)
        K.keep(o, lambda c: c.y > -.02)
        self.LD = K.empty("gld", (r, 0, 0), E)
        l = K.prim("uv_sphere", "glb", g, self.LD, loc=(-r, 0, 0), scale=(r, r, r), segments=120, ring_count=70)
        K.keep(l, lambda c: c.y < .02)
        l2 = K.prim("uv_sphere", "glb", cr, self.LD, loc=(-r, 0, 0), scale=(r * .97, r * .97, r * .97), segments=100, ring_count=60)
        K.keep(l2, lambda c: c.y < .02)
        R_ = [1.0, .965, .87, .80, .73, .66, .59, .52, .45, .38, .30]
        for i in range(10):                                                              # the cut face: rings of layers, each a little deeper
            a, b = R_[i] * r, R_[i + 1] * r
            m = cr if i == 0 else mat("p_fb%d" % (i % 6), FIB[i % 6], .5, coat=.3, bump=.5, bscale=30)
            V.lathe("glr", [(b, -.012 * i), (a, -.012 * i), (a, -.012 * i - .02)], m, E, n=110).rotation_euler = (PI / 2, 0, 0)
        zz = []
        for i in range(121):                                                             # the zigzag under the shell
            q = 2 * PI * i / 120
            zz.append(((.895 if i % 2 else .945) * r * math.cos(q), -.026, (.895 if i % 2 else .945) * r * math.sin(q)))
        K.tube("glz", zz, .008, mat("p_fb2", FIB[2], .5), E)
        ball(mat("p_hrt", (.95, .74, .42), .5, sss=.3, coat=.3), E, (0, .11, 0), (.30 * r, .08, .30 * r))
        cyl(O.WOOD(0), None, (loc[0], loc[1], loc[2] - r - .13), .34, .22, bevel=.03)
        cyl(R.GOLD(), None, (loc[0], loc[1], loc[2] - r - .01), .25, .05, bevel=.01)

    def set(self, k):
        self.LD.rotation_euler.z = 2.15 * k


def s_workshop(S, T):
    """A week in the workshop! Burghi on the operating table, an arm in a sling, a plaster on the screw; a crab turns a spanner on his elbow."""
    f = clinic(1)
    b = R.burghi()
    box(O.WOOD(0), None, (.10, 2.55, .52), (1.7, .78, .08), bevel=.02)
    for x in (-.65, .85):
        for y in (2.25, 2.85):
            cyl(O.WOOD(1), None, (x, y, .25), .04, .5)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    pl = mat("p_pls", (.92, .74, .44), .8)
    for a in (-.6, .6):
        box(pl, H_, (.16, -.235, .43), (.17, .02, .045), (.7, a, .3), bevel=.008)
    K.tube("slg", [(-.20, .10, .47), (-.30, -.20, .28), (-.30, -.26, .06), (-.12, -.30, .06), (.05, -.27, .28), (.16, .02, .47)], .030, mat("p_twl", (.86, .70, .40), .9), B)
    cb, mv = AQ.crab(None, (.86, .30, .035), 1.3)
    sp = K.empty("spn", (0, 0, 0))
    K.tube("spn", [(0, 0, -.18), (0, 0, .12)], .018, IRON(), sp)
    ring(IRON(), sp, (0, 0, .15), .045, .016, (PI / 2, 0, 0))

    def anim(t, lt, u):
        f(t)
        q = .5 * math.sin(4 * t)
        bu(T, t, lt, b, .0, 2.55, .05, z=.38, look=(.5 * math.sin(1.4 * t), .1 - .5 * (u > .55)), wide=1.0, brow=-.9, tilt=.10 * math.sin(2 * t), arms=(1.35, .8 + .2 * math.sin(3 * t)), blink=lt - 1.6)
        cb.location = (.68, 2.30, .56)
        mv(t, .8, 1.4)
        sp.location, sp.rotation_euler = (.55, 2.12, .86), (0, q, .2)
        dolly(u, (-.65, -.55, 1.15), (.15, -.65, 1.30), (.05, 2.6, 1.05), (.05, 2.6, 1.12), 23, (-.05, .05))
        return {}
    return anim


def s_hundreds(S, T):
    """Hundreds of times: the champion hits a drum of stone so fast that his fists are only red streaks; Ziad looks at his glove through a glass: not a scratch."""
    bb = water("lag38", 1.05, seed=2)
    R.floor(seed=2)
    R.reef(44, ((-7, 7), (4.8, 9), 0), 2, (.9, 1.9))
    key(1., (0, 2.3, .8))
    st = K.empty("bag", (0, 0, 0))
    R.rock((0, 0, 0), (.32, .30, .46), 3, par=st)
    K.tube("rop", [(0, 0, .42), (0, 0, 3)], .018, mat("p_rop", (.66, .30, .055), .8, bump=.8, bscale=60), st)
    c = Champ("champ", 1.1)
    z = R.ziad((-1.20, 2.5, 0), .45)
    mg = K.empty("mag", (0, 0, 0))
    ring(R.GOLD(), mg, (0, 0, 0), .115, .016, (PI / 2, 0, 0))
    ball(mat("p_lns", (.80, .95, .62), .02, coat=1., alpha=.22), mg, (0, 0, 0), (.112, .012, .112))
    K.tube("mag", [(0, 0, -.12), (0, 0, -.32)], .018, O.WOOD(1), mg)

    def anim(t, lt, u):
        bb(t)
        q = (t * 7) % 1 if u < .62 else .99
        p = math.exp(-3.5 * q) if u < .62 else 0
        c.pose(t, (.10, 2.45, 0), PI / 2, rear=.55, curl=.1, wide=.6, brow=.6, look=(0, .1), fists=jab(p, 1 if int(t * 7) % 2 else -1, .36), blink=lt - 2.6)
        st.location = (1.02, 2.40, .72)
        st.rotation_euler = (0, .12 * p, .1 * math.sin(3 * t))
        k = ease(seg(u, .60, .75))
        zi(T, t, z, (.60, -.30, 1.0, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .04, .2)), yaw=.45, pitch=.10 * k, brows=.8, blink=lt - 1.4)
        mg.location, mg.rotation_euler = (-.50 + .12 * k, 2.02, 1.12 - .10 * k), (.1, .7, .2)
        dolly(u, (-.35, -.75, 1.05), (.20, -.50, .98), (-.15, 2.5, .82), (.0, 2.5, .80), 23, (.05, -.05))
        return {}
    return anim


def s_open(S, T):
    """Let's open the glove! In the shop a glove as tall as Burghi stands on a wooden foot; he comes with a tin opener, then a saw, then he simply rings: the lid turns open by itself."""
    f = clinic(3)
    g = Glove((.35, 2.9, 1.0))
    b = R.burghi()
    sw = K.empty("saw", (0, 0, 0))
    box(IRON(), sw, (.22, 0, 0), (.42, .010, .11), bevel=.002)
    for i in range(14):
        K.prim("cone", "saw", IRON(), sw, loc=(.03 + .029 * i, 0, -.062), rot=(PI, 0, 0), radius1=.014, radius2=0, depth=.026, vertices=4)
    box(O.WOOD(1), sw, (-.05, 0, 0), (.13, .04, .14), bevel=.02)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .62, .95))
        g.set(k)
        q = math.sin(9 * t) * (u < .5)
        bu(T, t, lt, b, -.78 - .10 * k, 2.35, -.70, z=.02, look=(.8, .1), wide=1.0 + .5 * k, brow=.9, tilt=.10 * q, arms=(1.0, 1.55 + .15 * q), blink=lt - 1.)
        sw.location, sw.rotation_euler = (-.36 + .10 * q, 2.02, 1.02 if u < .56 else lerp(1.02, .05, seg(u, .56, .66))), (0, -.1, -.2)
        dolly(u, (.35, -.95, 1.2), (.05, -.75, 1.15), (.0, 2.8, 1.02), (.08, 2.8, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_hard(S, T):
    """On top a hard layer: the camera crawls over the open edge: a thick ivory glaze like a cup's; Ziad knocks on it with a hammer: the hammer breaks."""
    f = clinic(4)
    g = Glove((.55, 2.8, 1.0), .82)
    z = R.ziad((-.72, 2.55, 0), .55)
    hm, hd = K.empty("ham", (0, 0, 0)), K.empty("hmh", (0, 0, 0))
    K.tube("ham", [(0, 0, -.16), (0, 0, .13)], .016, O.WOOD(1), hm)
    cyl(IRON(), hd, (0, 0, 0), .040, .15, (0, PI / 2, 0), bevel=.008)
    fsh = R.flash()

    def anim(t, lt, u):
        f(t)
        g.set(1)
        h = .52
        p = math.exp(-7 * (u - h)) if u > h else ease(seg(u, h - .05, h))
        zi(T, t, z, (.52 + .06 * p, -.36, 1.26, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.40, pitch=.04, brows=.8 - 1.2 * seg(u, h, h + .06), blink=lt - 1.8)
        P_ = Vector((-.13 + .09 * p, 2.10, 1.42))
        hm.location, hm.rotation_euler = P_, (0, .25 + .6 * p, .1)
        g_ = max(0, u - h) * 4
        hd.location = P_ + Vector((.05 + .10 * p, 0, .14)) if u < h else Vector((.0 - .6 * g_, 2.0 - .3 * g_, max(.05, 1.55 + 1.2 * g_ - 3.6 * g_ ** 2)))
        hd.rotation_euler = (0, .25 + 9 * g_, 0)
        fsh((.05, 2.02, 1.55), seg(u, h, h + .10), .5)
        dolly(u, (.55, -.15, 1.60), (.05, -.35, 1.35), (.10, 2.7, 1.25), (.05, 2.7, 1.18), 24, (.06, -.05))
        return {}
    return anim


def helix(n=26, r=1.5, loc=(0, 3.4, 0), dz=.115, da=.20, half=False):
    """A stair of fibre layers, each turned a little over its sister. Returns the list of steps."""
    L = []
    for i in range(n):
        e = K.empty("hst", (loc[0], loc[1], loc[2] + dz * i))
        m = mat("p_fb%d" % (i % 6), FIB[i % 6], .45, coat=.4, bump=.6, bscale=26)
        for j in range(7):
            w = .15
            y = (j - 3) * w * 1.06
            ln = 2 * math.sqrt(max(.05, r * r - y * y))
            cyl(m, e, (0, y, 0), w * .50, ln, (0, PI / 2, 0), bevel=.02, n=20)
        e.rotation_euler.z = da * i
        L.append(e)
    return L


def s_stairs(S, T):
    """And below? A staircase that turns! We are small: a tower of amber beams, each step turned a little; Burghi rolls up round and round, gets dizzy."""
    bb = water("amb38", 1.3, seed=5, rays=False, start=8, far=26)
    cyl(mat("p_fb4", FIB[4], .7, bump=.4, bscale=12), None, (0, 3.4, -.12), 7, .10, n=60)
    helix(30, 1.05, (.25, 3.4, .0), .11, .19)
    for i in range(3):
        helix(26, 1.2, ((-3.0, 3.2, .6)[i], (6.5, 6.8, 9.5)[i], 0), .15, (.17, -.17, .2)[i])
    J = [R.jelly(p, .28, 40, seed=i, n=7) for i, p in enumerate(((-1.35, 2.6, 2.0), (1.95, 2.8, 2.5)))]
    key(.8, (.2, 2.8, 1.2))
    b = R.burghi()

    def anim(t, lt, u):
        bb(t)
        for j in J:
            j(t)
        q = 3 + 15 * ease(u)
        a = lerp(-2.7, -.55, ease(u))
        rr = 1.18
        bu(T, t, lt, b, .25 + rr * math.cos(a), 3.4 + rr * math.sin(a), .4 * math.sin(3 * t), z=.11 * q + .06, look=(.6 * math.sin(4 * t), .5), wide=1.3, brow=.8, tilt=.14 * math.sin(4 * t), arms=(1.6, 1.6), blink=lt - 1.7)
        dolly(ease(u), (-.95, -1.05, .75), (.35, -1.55, 1.95), (.10, 3.2, .95), (.25, 3.3, 1.75), 21, (.10, -.08))
        return {}
    return anim


def s_fibres(S, T):
    """Wound fibres: Ziad fans them like a pack of cards: one layer after another floats down and lays itself, a little turned, on the last."""
    bb = water("amb38", 1.3, seed=6, rays=False, start=8, far=26)
    cyl(mat("p_fb4", FIB[4], .7, bump=.4, bscale=12), None, (0, 3.4, -.12), 7, .10, n=60)
    for i in range(3):
        helix(24, 1.2, ((-3.2, 3.4, .2)[i], (7, 7, 10)[i], 0), .15, (.17, -.17, .2)[i])
    cyl(O.WOOD(0), None, (.55, 2.9, .17), .80, .34, bevel=.03)
    H_ = helix(13, .72, (.55, 2.9, .40), .085, .24)
    z = R.ziad((-.88, 2.55, 0), .45)
    j = R.jelly((-.15, 3.4, 2.35), .32, 44, seed=3)
    key(.9, (.1, 2.7, 1.))

    def anim(t, lt, u):
        bb(t)
        j(t)
        for i, e in enumerate(H_):
            k = ease(seg(u, .04 + .058 * i, .16 + .058 * i))
            e.location.z = .40 + .085 * i + 2.6 * (1 - k)
            e.rotation_euler.z = .24 * i - 1.2 * (1 - k)
            e.scale = (.55,) * 3 if False else (1, 1, 1)
        zi(T, t, z, (.56, -.30, lerp(1.15, 1.45, ease(u)), .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .04, .2)), yaw=.42, pitch=.05, brows=.8, blink=lt - 1.8)
        dolly(u, (-.15, -.95, 1.45), (.45, -.75, 1.55), (.02, 2.7, .95), (.10, 2.7, 1.0), 22, (-.05, .05))
        return {}
    return anim


def s_cake(S, T):
    """Like a feast cake: the tower of layers becomes a cake on a gold plate, glaze runs down it, nuts on top; Burghi with a fork... clang: the fork bends."""
    f = clinic(7)
    cyl(O.WOOD(0), None, (.35, 2.6, .30), .75, .60, bevel=.03)
    V.lathe("plt", [(0, .60), (.52, .61), (.60, .66), (.58, .67), (.50, .635), (0, .625)], R.GOLD(), None, n=70).location = (.35, 2.6, 0)
    for i in range(9):
        cyl(mat("p_fb%d" % (i % 6), FIB[i % 6], .5, coat=.3, bump=.5, bscale=30), None, (.35, 2.6, .66 + .075 * i), .42 - .004 * i, .068, bevel=.012, n=70)
    gz = mat("p_glz", (.93, .74, .42), .12, coat=1., sss=.2)
    cyl(gz, None, (.35, 2.6, 1.32), .41, .05, bevel=.024, n=70)
    q = random.Random(3)
    for i in range(16):
        a = 2 * PI * i / 16
        L = q.uniform(.08, .30)
        K.tube("glz", [(.35 + .40 * math.cos(a), 2.6 + .40 * math.sin(a), 1.32), (.35 + .425 * math.cos(a), 2.6 + .425 * math.sin(a), 1.32 - L * .6), (.35 + .425 * math.cos(a), 2.6 + .425 * math.sin(a), 1.32 - L)], .030, gz, None, [1, .9, 1.3])
    for i in range(18):
        a, r = q.uniform(0, 2 * PI), .33 * q.random() ** .5
        ball(mat("p_nut", (.40, .20, .055), .5, coat=.4), None, (.35 + r * math.cos(a), 2.6 + r * math.sin(a), 1.355), (.030, .022, .020), (0, 0, a))
    b = R.burghi()
    fk = K.tube("frk", [(0, 0, 0)] * 5, .014, IRON(), None)
    TN = [K.tube("frk", [(0, 0, 0)] * 3, .007, IRON(), None) for _ in range(3)]

    def anim(t, lt, u):
        f(t)
        h = .58
        k = ease(seg(u, .25, h - .03)) if u < h else 1
        bd = ease(seg(u, h - .02, h + .03))
        bu(T, t, lt, b, -.68, 2.30, -.55, z=.02, look=(.8, .1), wide=1.0 + .5 * bd, brow=.9 - 1.3 * bd, tilt=.10 * math.sin(4 * t) * (1 - bd), arms=(1.4, 1.5 + .15 * k), blink=lt - .9)
        x0 = Vector((-.42 + .10 * k, 2.02, 1.02))
        d = Vector((.30, .10, .05))
        P_ = [x0 + d * (i / 4) * 1.0 + Vector((0, 0, bd * .30 * max(0, i / 4 - .4) ** 1.2)) for i in range(5)]
        A.pts(fk, P_)
        e = (P_[-1] - P_[-2]).normalized()
        for i, o in enumerate(TN):
            s = Vector((0, .3, 0)) * 0 + Vector((-.02, .06, .0)) * (i - 1) * .6
            A.pts(o, [P_[-1], P_[-1] + e * .04 + s, P_[-1] + e * .11 + s])
        dolly(u, (.25, -.35, 1.35), (-.10, -.25, 1.22), (.0, 2.5, 1.02), (-.02, 2.5, 1.05), 25, (.05, -.05))
        return {}
    return anim


def s_maze(S, T):
    """The waves get lost: a labyrinth in the cut of the glove: from the left golden waves run in, wild and high; at every layer they turn, grow small, sleep; behind it the thin green arm drinks tea... no: lies at ease."""
    bb = water("blk38", 2.2, seed=8, rays=False, start=9, far=30)
    key(1., (0, 2.8, 1.))
    K.light("AREA", (-3, 1.2, 1.4), 70, (1, .76, .34), 1., (0, 3.2, 1.)).visible_glossy = False
    for i in range(12):
        x = -1.15 + .20 * i
        for j in range(5):
            m = mat("p_fb%d" % (i % 6), FIB[i % 6], .45, coat=.4, bump=.6, bscale=26)
            K.tube("fbr", [(x + .07 * math.sin(.55 * i + j), 3.3, -.05 + .46 * j), (x + .05 * math.cos(.55 * i + j), 3.3 + .12 * math.sin(.55 * i), .42 + .46 * j)], .078, m, None)
    box(mat("p_enm", (.94, .84, .60), .16, coat=1.), None, (-1.42, 3.3, 1.05), (.24, .5, 2.5), bevel=.05)
    G_ = [K.tube("wv", [(0, 0, 0)] * 90, .017, glow("p_wv", (1, .68, .20), 1.2), None) for _ in range(4)]
    for o in G_:
        o.data.resolution_u = 2
    z = R.ziad((1.98, 2.85, 0), -.55)
    c = Champ("champ", .75)
    R.rock((1.28, 2.5, .0), (.38, .4, .20), 3)

    def anim(t, lt, u):
        bb(t)
        k = seg(u, .05, .62)
        for i, o in enumerate(G_):
            z0 = .55 + .34 * i
            P_ = []
            for j in range(90):
                q = j / 89
                x = -2.6 + 3.9 * q * min(1, .30 + k)
                d = max(0, (x + 1.35) / 2.4)
                a = .19 * math.exp(-3.4 * d) * (1 - min(1, d) ** 3)
                P_.append((x, 2.98 - .02 * i, z0 + a * math.sin(15 * x - 11 * t + i) + .10 * d * math.sin(3 * x + i)))
            A.pts(o, P_)
        c.pose(t, (1.28, 2.42, .19), .0, rear=.35, wide=.2, look=(0, -.2), fists=((-.17, -.10, -.09), (.17, -.10, -.09)), blink=lt - 2.)
        zi(T, t, z, (.42, -.20, 1.0, .9, .1), (-.56, -.26, 1.28, .4, .1), ease(seg(u, .05, .2)), yaw=-.42, brows=.8, blink=lt - 2.4)
        dolly(ease(u), (-1.15, -.55, 1.15), (.60, -.75, 1.10), (-1.0, 3.1, 1.05), (.45, 3.0, .98), 22, (-.05, .05))
        return {}
    return anim


def s_wish(S, T):
    """A helmet, a car, a door! With every wish another thing of layers appears round Burghi: helmet on the head, a little car under him, a door behind: he bangs into it, is fine."""
    bb = water("day38", 1., seed=9)
    R.floor(seed=9)
    R.reef(44, ((-7, 7), (5.4, 9), 0), 9, (.9, 1.9))
    key(1., (0, 2.5, .8))
    b = R.burghi()
    H_ = bpy.data.objects["b_head"]
    M_ = [mat("p_fb%d" % i, FIB[i], .45, coat=.5, bump=.5, bscale=26) for i in range(6)]
    he = K.empty("hel", (0, 0, .22), H_)
    for i in range(7):
        a0 = .12 + .205 * i
        r = .37 * math.cos(a0)
        ring(M_[i % 6], he, (0, .02, .31 * math.sin(a0) + .04), r * .98, .042)
    ca = K.empty("car", (0, 0, 0))
    for i in range(5):
        box(M_[i], ca, (0, 0, .22 + .075 * i), (1.55 - .06 * i, .78 - .02 * i, .070), bevel=.03)
    WH = []
    for x in (-.50, .50):
        for y in (-.38, .38):
            e = K.empty("cwh", (x, y, .17), ca)
            cyl(mat("p_tyr", (.035, .030, .022), .8), e, (0, 0, 0), .17, .10, (PI / 2, 0, 0), bevel=.02)
            for i in range(5):
                ball(R.GOLD(), e, (.09 * math.cos(1.257 * i), -.05 if y < 0 else .05, .09 * math.sin(1.257 * i)), (.022,) * 3)
            WH.append(e)
    dr = K.empty("dor", (0, 0, 0))
    for i in range(11):
        box(M_[i % 6], dr, (-.44 + .088 * i, 0, .92), (.082, .09, 1.84), bevel=.015)
    ball(R.GOLD(), dr, (.34, -.08, .90), (.045,) * 3)
    fsh = R.flash()

    def anim(t, lt, u):
        bb(t)
        W_ = T.lines[8]["words"]
        L = T.lines[8]
        a, b_, c_ = L["t0"] + .3, W_[min(len(W_) - 1, 3)]["t0"], W_[-1]["t0"]
        k1, k2, k3 = (ease(seg(t, q, q + .35)) for q in (a, b_, c_))
        he.scale = (max(.001, k1),) * 3
        ca.scale = (max(.001, k2),) * 3
        dr.scale = (1, 1, max(.001, k3))
        x = lerp(-.55, .10, k2) + .06 * math.sin(3 * t)
        hit = seg(t, c_ + .35, c_ + .6)
        x += .30 * math.sin(PI * hit) if hit > 0 else 0
        ca.location = (x, 2.45, .0 if k2 > 0 else -9)
        for w in WH:
            w.rotation_euler.y = 6 * x
        dr.location, dr.rotation_euler = (1.32, 2.55, 0 if k3 > 0 else -9), (0, 0, -.35)
        bu(T, t, lt, b, x - .05, 2.42, .0, z=.02 + .42 * k2 + .03 * abs(math.sin(8 * t)), look=(.5, .2), wide=1.2, brow=1., tilt=.12 * math.sin(5 * t), arms=(1.6 + .4 * math.sin(7 * t), 1.6 - .4 * math.sin(7 * t)), blink=lt - 1.1)
        fsh((1.0, 2.1, 1.2), hit, .5)
        dolly(u, (-.35, -1.05, 1.05), (.25, -1.15, 1.25), (.0, 2.6, .92), (.25, 2.6, 1.0), 21, (.05, -.05))
        return {}
    return anim


def s_armour(S, T):
    """Better armour: a table in the shop: Ziad holds up a round shield woven like the glove; a stone falls on it from above and rolls off; behind him helmets and knee pads in a row."""
    f = clinic(10)
    M_ = [mat("p_fb%d" % i, FIB[i], .45, coat=.5, bump=.5, bscale=26) for i in range(6)]
    z = R.ziad((-.15, 2.55, 0), .0)
    sh = K.empty("shl", (0, 0, 0))
    for i in range(8):
        r = .56 - .066 * i
        e = K.empty("shr", (0, 0, .014 * i), sh)
        cyl(M_[i % 6], e, (0, 0, 0), r, .03, bevel=.012, n=70)
        for j in range(5):
            q = (-2 + j) * r * .36
            box(M_[(i + 1) % 6], e, (q, 0, .016), (.018, 1.9 * math.sqrt(max(.01, r * r - q * q)), .006), bevel=0)
        e.rotation_euler.z = .35 * i
    st = R.rock((0, 0, 0), (.20, .18, .17), 5)
    box(O.WOOD(1), None, (.2, 4.1, .92), (3.4, .34, .05), bevel=.01)
    for i in range(4):
        e = K.empty("hl", (-.95 + .78 * i, 4.05, .95))
        for j in range(6):
            a0 = .06 + .24 * j
            ring(M_[(i + j) % 6], e, (0, 0, .24 * math.sin(a0)), .24 * math.cos(a0) + .01, .034)
    b = R.burghi(hat=True)

    def anim(t, lt, u):
        f(t)
        h = .50
        g = max(0, u - h) * 3.2
        p = math.exp(-9 * max(0, u - h)) * (u > h)
        k = ease(seg(u, .05, .3))
        zz = lerp(1.05, 1.80, k) - .05 * p
        zi(T, t, z, (.30, -.20, zz - .10, .1, .1), (-.30, -.20, zz - .10, .1, .1), k, yaw=.05 * math.sin(2 * t), pitch=-.05, brows=.8, blink=lt - 1.7)
        sh.location, sh.rotation_euler = (-.15, 2.35, zz + .02), (.20, .10, 0)
        st.location = (-.15, 2.33, lerp(4.2, zz + .30, seg(u, h - .10, h) ** 2)) if u < h else (-.15 + .95 * g, 2.33 - .3 * g, max(.14, zz + .30 + 1.3 * g - 3.2 * g * g))
        st.rotation_euler = (0, 6 * g, 0)
        bu(T, t, lt, b, .95, 2.65, .35, z=.02, look=(-.5, .5), wide=1.2, brow=.8, arms=(1.4 + .5 * p, 1.4 + .5 * p), blink=lt - 2.2)
        dolly(u, (.45, -.95, 1.15), (.15, -1.05, 1.25), (.12, 2.7, 1.12), (.15, 2.7, 1.18), 21, (-.05, .05))
        return {}
    return anim
