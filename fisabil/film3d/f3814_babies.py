"""FILM 38, scene 14: the school of babies.

Lines: 0 B they have hatched! but... I see nobody! | 1 Z because they're smaller than a grain of rice, and see-through! | 2 B and when does the training start? after a year? | 3 Z after nine days! | 4 B ouch! one of them punched me! | 5 Z and because they're see-through, scientists saw the spring at work inside the arm! | 6 B babies with gloves! who changes them?! | 7 Z this is a very old family, about four hundred million years old! | 8 B that means before the dinosaurs! these are the champions!"""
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
SOURCES = [(1, 1, "Duke University"), (3, 3, "Science News"), (5, 5, "Duke University"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hatched)), dict(t0=w(1) - .3, f=live(s_rice)), dict(t0=w(2) - .3, f=live(s_when)), dict(t0=w(3) - .3, f=live(s_nine)),
            dict(t0=w(4) - .3, f=live(s_ouch)), dict(t0=w(5) - .3, f=live(s_through)), dict(t0=w(6) - .3, f=live(s_babies)), dict(t0=w(7) - .3, f=live(s_old)),
            dict(t0=w(8) - .3, f=live(s_before))]


class Brood:
    """A cloud of glass babies (one mesh, copies). set(t, centre fn)."""

    def __init__(self, n=60, s=(.10, .17), seed=1, box_=((-1.6, 1.6), (2.2, 4.2), (.5, 2.0))):
        q = Champ("glass", 1., detail=0)
        q.pose(.3, rear=.45, curl=.2, wide=1., fists=GUARD)
        root = K.empty("brd", (0, 0, 0))
        q.E.parent = root
        o, _ = K.fuse(root)
        o.parent = None
        r = random.Random(seed)
        self.L = []
        for i in range(n):
            c = o if i == 0 else o.copy()
            if i:
                bpy.context.scene.collection.objects.link(c)
            c.scale = (r.uniform(*s),) * 3
            self.L.append((c, Vector([r.uniform(*b) for b in box_]), r.random()))

    def set(self, t, k=1., amp=.10, f=None):
        for i, (o, p, r) in enumerate(self.L):
            q = p if f is None else f(i, p, r)
            o.location = q + Vector((amp * math.sin(1.7 * t + 9 * r), amp * math.cos(1.3 * t + 7 * r), amp * math.sin(2.1 * t + 5 * r)))
            o.rotation_euler = (.3 * math.sin(2 * t + 6 * r), .4 * math.sin(1.5 * t + 8 * r), 6.28 * r + .8 * math.sin(.8 * t + r))
            o.hide_render = r > k


def bright(seed=1, look="day38", k=1.05, n=34, tgt=(0, 2.4, .9)):
    bb = water(look, k, seed=seed)
    R.floor(seed=seed)
    R.reef(n, ((-7, 7), (4.8, 9), 0), seed, (.9, 2.))
    key(.95, tgt)
    return bb


def s_hatched(S, T):
    """They have hatched! Out of the round door a cloud of tiny glints; Burghi in the middle with a lantern, turns, looks through all of them, sees nobody; one sits on his nose."""
    bb = bright(1, "lag38", 1.1)
    d = R.burrow((1.05, 3.7, 0), 1.2, -.2)
    b = R.burghi()
    B_ = Brood(80, (.09, .15), 1, ((-1.6, 1.5), (1.7, 3.6), (.4, 1.9)))

    def anim(t, lt, u):
        bb(t)
        d(1, 9)
        k = ease(seg(u, .0, .6))
        B_.set(t, 1, .10, lambda i, p, r: Vector((1.05, 3.6, .6)).lerp(p, min(1, k * (1 + r)) ** .7))
        bu(T, t, lt, b, -.35, 2.35, .6 * math.sin(1.5 * t), z=.02, look=(.8 * math.sin(3 * t), .2), wide=1.3, brow=-.5, tilt=.10 * math.sin(2 * t), arms=(1.3, 1.3), blink=lt - 2.1)
        dolly(u, (.45, -.65, 1.05), (-.10, -.55, 1.10), (.05, 2.8, .88), (.0, 2.7, .95), 22, (-.05, .05))
        return {}
    return anim


def s_rice(S, T):
    """Smaller than a grain of rice: a wooden ruler, on it a grain of rice like a boulder; beside it a baby of glass, whole, with everything: it lifts its arm, waves."""
    bb = bright(2, "lag38", 1.1, 30)
    z = R.ziad((-.95, 2.9, 0), .35)
    box(mat("p_rul", (.78, .52, .20), .45, bump=.15, bscale=30, coat=.3), None, (-.1, 1.95, .66), (3.6, .62, .09), bevel=.012)
    for i in range(-17, 18):
        h = .30 if i % 5 == 0 else .16
        box(O.INK(), None, (-.1 + .10 * i, 1.64 + h / 2, .707), (.010, h, .004), bevel=0)
    for x in (-1.2, 1.1):
        R.rock((x, 2.0, .22), (.34, .30, .40), 4 + int(x))
    rc = ball(mat("p_rce", (.74, .64, .42), .4, sss=.12, coat=.3, bump=.15, bscale=8), None, (-.12, 1.88, .835), (.40, .135, .13), (0, -.06, .15))
    c = Champ("glass", .62)

    def anim(t, lt, u):
        bb(t)
        c.pose(t, (.62, 1.80, .705), -.35, rear=.55, curl=.2, wide=1., look=(-.2, .2), fists=((-.22, -.10, .16 + .05 * math.sin(10 * t)), (.12, -.17, -.02)) if u > .55 else None, blink=lt - 2.)
        assert rc
        zi(T, t, z, None, None, .3, yaw=.35, pitch=.10, brows=.8, blink=lt - 1.6)
        dolly(u, (.15, -.65, 1.35), (.25, -.15, 1.15), (.0, 2.2, .95), (.18, 2.1, .93), 24, (-.04, .05))
        return {}
    return anim


def s_when(S, T):
    """When does the training start? After a year? Burghi with a wall calendar, leafs through month after month; the leaves float off; babies ride on them."""
    bb = bright(3)
    b = R.burghi()
    E = K.empty("cal", (0, 0, 0))
    box(O.WOOD(0), E, (0, .02, .30), (.62, .03, .07), bevel=.01)
    pp = mat("p_ppr", (.90, .78, .50), .85)
    ik = mat("p_cln", (.42, .16, .04), .8)
    LV = []
    for i in range(9):
        e = K.empty("clf", (0, 0, 0))
        box(pp, e, (0, 0, 0), (.54, .008, .56), bevel=.002)
        box(mat("p_tn%d0" % (i % 2), ((.80, .26, .025), (.09, .28, .10))[i % 2], .85), e, (0, -.006, .22), (.50, .004, .09), bevel=0)
        for a in range(5):
            for c_ in range(6):
                box(ik, e, (-.20 + .08 * c_, -.006, .12 - .075 * a), (.045, .003, .035), bevel=0)
        LV.append(e)
    B_ = Brood(9, (.16, .20), 3)

    def anim(t, lt, u):
        bb(t)
        P_ = Vector((.30, 1.95, 1.05))
        E.location = P_
        for i, e in enumerate(LV):
            s = .10 + .085 * i
            g = seg(u, s, s + .42) if i < 8 else 0
            e.location = P_ + Vector((1.3 * g + .1 * math.sin(6 * g + i), -.01 * (9 - i) - .3 * g, .9 * math.sin(2.2 * g) - .4 * g))
            e.rotation_euler = (1.6 * g + .02 * math.sin(3 * t), .5 * math.sin(5 * g), 1.2 * g)
        B_.set(t, 1, .02, lambda i, p, r: LV[min(8, i)].location + Vector((0, -.05, .30 if i < 8 and seg(u, .10 + .085 * i, .52 + .085 * i) > .02 else -20)))
        bu(T, t, lt, b, -.50, 2.30, -.30, z=.02, look=(.7, .0), wide=1.1, brow=.6, tilt=.08 * math.sin(3 * t), arms=(1.0, 1.55 + .25 * abs(math.sin(5 * t))), blink=lt - 1.5)
        dolly(u, (.35, -.55, 1.10), (.05, -.75, 1.10), (.05, 2.4, .98), (.12, 2.4, 1.0), 23, (.05, -.05))
        return {}
    return anim


def s_nine(S, T):
    """After nine days! A tiny gym on a mussel shell: a skipping rope, a ring of thread, a peppercorn on a string as a punching bag; the little ones hit; the number nine."""
    bb = bright(4, "lag38", 1.1, 26, (0, 2.2, .7))
    R.rock((.15, 2.35, .02), (1.9, 1.15, .42), 6, rough=.05)
    z = R.ziad((-1.70, 3.4, 0), .45)
    G_ = [Champ("glass", s, detail=0) for s in (.52, .50, .46, .48)]
    st = K.empty("ppc", (.72, 2.05, 1.42))
    ball(mat("p_pep", (.10, .050, .020), .8, bump=1., bscale=14, kind="voronoi"), st, (0, 0, -.66), (.125,) * 3)
    K.tube("thr", [(0, 0, 0), (0, 0, -.55)], .006, mat("p_ivr", (.92, .84, .62), .8), st)
    K.tube("gal", [(1.30, 2.1, .30), (1.28, 2.1, 1.44), (.72, 2.05, 1.44)], .022, O.WOOD(1), None)
    rp = K.tube("skp", [(0, 0, 0)] * 9, .010, mat("p_hdl", (.80, .24, .035), .5), None)
    n = U.number("9", .52, glow("n_num", (1, .52, .08), 1.25), None, (-.42, 2.9, 1.42))

    def anim(t, lt, u):
        bb(t)
        q = (t * 2.2) % 1
        p = math.exp(-5 * q)
        G_[0].pose(t, (.28, 2.05, .43), PI / 2, rear=.55, curl=.2, wide=1., fists=jab(p, 1 if int(t * 2.2) % 2 else -1, .34))
        st.rotation_euler = (0, -.45 * math.exp(-2.5 * q) * math.sin(7 * q), 0)
        h = abs(math.sin(5 * t))
        G_[1].pose(t, (-.55, 2.0, .43 + .14 * h), 0, rear=.6, curl=.2, wide=1., fists=((-.26, -.08, -.04), (.26, -.08, -.04)))
        a = 10 * t
        c0 = Vector((-.55, 1.92, .66 + .14 * h))
        A.pts(rp, [c0 + Vector((-.16 + .32 * i / 8, .30 * math.sin(PI * i / 8) * math.sin(a), .30 * math.sin(PI * i / 8) * math.cos(a) - .02)) for i in range(9)])
        G_[2].pose(t, (-1.05, 2.35, .40), .5, rear=.6 + .2 * math.sin(6 * t), curl=.2, wide=1., fists=SPREAD)
        G_[3].pose(t, (1.42, 2.35, .36), -.6, rear=.5, curl=.2, wide=1., look=(-.4, .2), fists=jab(abs(math.sin(7 * t)), 1, .2))
        v = seg(u, .12, .20)
        n.scale = (.001 if v <= 0 else 1 + .3 * (1 - v),) * 3
        zi(T, t, z, (.56, -.24, 1.40, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .0, .15)), yaw=.45, brows=.9, blink=lt - 1.2)
        dolly(u, (-.35, -.55, 1.15), (.25, -.35, 1.0), (.0, 2.4, .85), (.15, 2.4, .80), 23, (-.05, .05))
        return {}
    return anim


def s_ouch(S, T):
    """Ouch! One of them punched me: Burghi bends down smiling, tickles; a tiny spark on his nose; his head flies back, wobbles on its spring; the baby bows."""
    bb = bright(5)
    R.rock((.72, 2.05, .05), (.42, .36, .66), 4)
    b = R.burghi()
    c = Champ("glass", .40)
    fs = R.flash()

    def anim(t, lt, u):
        bb(t)
        h = .30
        g = max(0, u - h)
        k = ease(seg(u, .0, .18)) * (1 - seg(u, h, h + .04))
        w = math.exp(-3.5 * g) * math.sin(38 * g) if g else 0
        bu(T, t, lt, b, -.25, 2.25, -.55, z=.02, look=(.7, -.4) if not g else (.9 * math.sin(20 * g), .5), wide=1.1 + .4 * (g > 0), brow=.9 if not g else -.9, nod=.28 * k - .55 * w - .15 * (g > 0) * math.exp(-3 * g), tilt=.25 * w, arms=(.8, 1.5 - .3 * (g > 0)), blink=9)
        p = math.exp(-9 * g) if g else ease(seg(u, h - .03, h))
        bw = math.sin(PI * seg(u, .62, .85))
        c.pose(t, (.60, 1.92, .66), -PI / 2 + .35, rear=.6 - .5 * bw, curl=.2, wide=1., nod=.5 * bw, fists=jab(p, 1, .42), look=(0, .4))
        fs((.32, 1.86, 1.00), seg(u, h, h + .12), .35)
        dolly(u, (.45, -.25, 1.15), (.10, -.05, 1.08), (.12, 2.2, .98), (.12, 2.2, .98), 25, (.05, -.05))
        return {}
    return anim


def s_through(S, T):
    """They saw the spring at work inside the arm: a brass microscope; in its round picture, huge, a glass arm: within it the saddle bends, the latch falls, opens: the arm shoots."""
    bb = water("blk38", 2.2, seed=6, rays=False, bub=16)
    key(.9, (0, 2.8, 1.))
    R.floor((.30, .22, .11), .1, seed=6)
    R.reef(24, ((-7, 7), (6, 9), 0), 6, (.9, 2.))
    cx, cz = .62, 1.18
    cyl(mat("p_msc", (.62, .74, .34), .8, emit=(.70, .82, .36), es=.16), None, (cx, 3.75, cz), 1.02, .04, (PI / 2, 0, 0), n=100)
    ring(R.GOLD(), None, (cx, 3.40, cz), 1.05, .075, (PI / 2, 0, 0))
    gl = mat("p_agl", (.26, .46, .10), .05, coat=1., alpha=.36)
    up = K.tube("arm", [(cx - .72, 3.35, cz - .42), (cx - .30, 3.35, cz + .18), (cx + .10, 3.35, cz + .36)], .24, gl, None, [1.1, 1.15, .8])
    lo = K.tube("arm", [(0, 0, 0)] * 3, .15, gl, None, [1., 1., .8])
    gv = K.empty("gv", (0, 0, 0))
    ball(mat("p_ggl", (.95, .40, .08), .1, coat=1., alpha=.62), gv, (0, 0, 0), (.20, .19, .20))
    sd = K.tube("sad", [(0, 0, 0)] * 5, .050, mat("p_sad", (.92, .42, .055), .22, coat=1., sss=.25, emit=(1, .36, .03), es=.35), None, [.6, 1.1, 1.4, 1.1, .6])
    lt_ = K.empty("ltc", (cx + .02, 3.32, cz + .22))
    box(R.GOLD(), lt_, (0, 0, .06), (.05, .05, .16), bevel=.01)
    MU = [K.tube("mus", [(0, 0, 0)] * 3, .030, mat("p_mus", (.70, .15, .03), .5, coat=.4), None, [.6, 1.2, .6]) for _ in range(5)]
    z = R.ziad((-1.25, 2.75, 0), .45)
    # the microscope
    E = K.empty("mcs", (-.42, 2.05, 0))
    cyl(IRON(), E, (0, 0, .30), .20, .60, bevel=.02)
    K.tube("mcs", [(.10, .06, .60), (.16, .10, .85), (.05, .04, 1.05)], .035, R.GOLD(), E)
    cyl(R.GOLD(), E, (0, 0, .90), .055, .36, (.35, 0, 0), bevel=.01)
    cyl(IRON(), E, (0, -.075, 1.08), .042, .08, (.35, 0, 0), bevel=.006)
    assert up

    def anim(t, lt, u):
        bb(t)
        q = (lt / 2.6) % 1
        pl = ease(seg(q, .05, .55))
        rl = seg(q, .72, .75)
        a = lerp(1.95, -.25, rl) if q < .92 else lerp(-.25, 1.95, ease(seg(q, .92, 1.)))
        e = Vector((cx + .10, 3.33, cz + .36))
        h = e + Vector((math.cos(-a) * .60 * (1 if a < 1.57 else 1), -.02, math.sin(-a) * .60))
        A.pts(lo, [e, (e + h) / 2 + Vector((.02, 0, .03)), h])
        gv.location = h
        bd = pl * (1 - rl)
        A.pts(sd, [(cx - .42 + .20 * i, 3.30, cz + .02 + .10 * i - (.06 + .10 * bd) * math.sin(PI * i / 4) + .05 * i * .2) for i in range(5)])
        lt_.rotation_euler = (0, 1.1 * (1 - ease(seg(q, .56, .62)) + rl if q < .92 else 1), 0)
        for i, o in enumerate(MU):
            y = 3.34 + .02 * i
            A.pts(o, [(cx - .68 + .05 * i, y, cz - .40 + .06 * i), (cx - .46 + .05 * i, y, cz - .12 + .03 * i), (cx - .20 + .10 * bd * -1 + .05 * i, y, cz + .06 + .02 * i)])
        zi(T, t, z, (.56, -.28, 1.30, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.42, brows=.8, blink=lt - 2.1)
        dolly(u, (-.55, -.85, 1.15), (.25, -.55, 1.15), (.0, 3.0, 1.0), (.22, 3.0, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_babies(S, T):
    """Babies with gloves! Who changes them? Burghi with an apron, a pile of tiny napkins, a line of babies on a rope with pegs; each one knocks a peg away."""
    bb = bright(7)
    b = R.burghi(bow=False)
    B = bpy.data.objects["b_body"]
    o = K.prim("uv_sphere", "apr", mat("p_apr", (.90, .74, .42), .85, bump=.2, bscale=50), B, loc=(0, -.012, .17), scale=(.288, .262, .30), segments=70, ring_count=50)
    K.keep(o, lambda c: c.y < -.35 and abs(c.x) < .72 and c.z < .55)
    for x in (-1.75, 1.95):
        cyl(O.WOOD(1), None, (x, 3.0, .85), .035, 1.7)
    LN = K.tube("lin", [(0, 0, 0)] * 9, .008, mat("p_rop", (.66, .30, .055), .8, bump=.8, bscale=60), None)
    NP = [K.mesh("npk", [(-.09, 0, 0), (.09, 0, 0), (.0, 0, -.16)], [(0, 1, 2)], mat("p_np%d" % (i % 3), ((.92, .82, .56), (.90, .52, .08), (.36, .46, .10))[i % 3], .9), None, smooth=False) for i in range(7)]
    for q in NP:
        q.modifiers.new("t", "SOLIDIFY").thickness = .008
    G_ = [Champ("glass", .42, detail=0) for _ in range(5)]
    PG = [box(O.WOOD(0), None, (0, 0, -9), (.022, .022, .075), bevel=.004) for _ in range(5)]
    y = lambda x: 1.52 - .16 * (1 - ((x - .1) / 1.85) ** 2)

    def anim(t, lt, u):
        bb(t)
        A.pts(LN, [(x, 3.0, y(x)) for x in np.linspace(-1.75, 1.95, 9)])
        for i, q in enumerate(NP):
            x = -1.45 + .52 * i
            q.location, q.rotation_euler = (x, 3.0, y(x)), (.3 * math.sin(2 * t + i), 0, 0)
        for i, (g, p) in enumerate(zip(G_, PG)):
            x = -.62 + .52 * i
            h = .35 + .10 * i
            k = seg(u, h, h + .25)
            f = math.exp(-14 * max(0, u - h)) if u > h else ease(seg(u, h - .03, h))
            g.pose(t + i, (x, 3.02, y(x) + .02 + .02 * math.sin(3 * t + i)), .2 * math.sin(t + i), rear=.6, curl=.2, wide=1., fists=jab(f, 1, .3), blink=(lt + i) % 2.7)
            p.location = (x + .10 + .5 * k, 2.85 - .4 * k, y(x) + .8 * k - 2.4 * k * k)
            p.rotation_euler = (0, 9 * k, 0)
        bu(T, t, lt, b, -.95, 2.25, -.50, z=.02, look=(.7, .4), wide=1.4, brow=-.9, tilt=.10 * math.sin(4 * t), arms=(1.6 + .3 * math.sin(6 * t), 1.6 - .3 * math.sin(6 * t)), blink=lt - 1.9)
        dolly(u, (.05, -.85, 1.10), (.35, -.95, 1.20), (-.10, 2.7, 1.02), (.10, 2.7, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_old(S, T):
    """A very old family: an album of stone: a gallery of rock slabs in the reef, each older: portraits of ancestors pressed in stone, each with fists up; Ziad goes along with a lamp; 400."""
    bb = water("nit38", 1.5, seed=8)
    R.floor(seed=8)
    R.reef(26, ((-7, 7), (6.5, 10), 0), 8, (1., 2.))
    key(.75, (0, 2.8, 1.))
    sm = mat("p_stn", (.34, .27, .16), .95, bump=.9, bscale=14, col2=(.24, .22, .12), cscale=3.)
    fm = mat("p_fos", (.70, .50, .24), .8, bump=.4, bscale=30)
    for i in range(5):
        x = -1.75 + .95 * i
        E = K.empty("slb", (x, 3.6 + .12 * i, .95))
        E.rotation_euler = (-.05, .03 * (-1) ** i, -.10 * (i - 2))
        box(sm, E, (0, 0, 0), (.82, .16, 1.7 - .06 * i), bevel=.05)
        c = Champ("champ", .72 - .05 * i, detail=0)
        c.pose(.3 + i, (0, 0, 0), 0, rear=.7, curl=.1, wide=1., fists=SPREAD if i % 2 else GUARD)
        rt = K.empty("fos", (0, 0, 0))
        c.E.parent = rt
        o, _ = K.fuse(rt)
        o.data.materials.clear()
        o.data.materials.append(fm)
        o.data.polygons.foreach_set("material_index", [0] * len(o.data.polygons))
        o.parent = E
        o.location, o.scale = (0, -.075, -.28), (1, .16, 1)
    n = U.number("400", .40, glow("n_num", (1, .52, .08), 1.25), None, (1.0, 3.1, 1.92))
    z = R.ziad((0, 2.55, 0), .15)
    j = R.jelly((0, 0, 0), .20, 40, seed=2, n=7)

    def anim(t, lt, u):
        bb(t)
        x = lerp(-1.25, .15, ease(u))
        z.location.x = x
        zi(T, t, z, (.46, -.30, 1.42, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .0, .12)), yaw=.30, brows=.7, blink=lt - 2.)
        j(t, (x + .50, 2.12, 1.58))
        v = seg(u, .62, .67)
        n.scale = (.001 if v <= 0 else 1 + .3 * (1 - v),) * 3
        dolly(u, (-.95, -.75, 1.20), (.45, -1.05, 1.25), (-.85, 3.2, 1.05), (.30, 3.2, 1.18), 22, (.04, -.04))
        return {}
    return anim


def s_before(S, T):
    """Before the dinosaurs! A great long neck comes down from above into the water, sees the small one with fists up, thinks again, goes up; Burghi lays a paper crown on the small one."""
    bb = bright(9, "lag38", 1.1)
    b = R.burghi()
    c = Champ("champ", 1.0)
    R.rock((.75, 2.35, .0), (.52, .45, .36), 4)
    m = mat("p_din", (.34, .30, .11), .75, bump=.6, bscale=26, col2=(.22, .27, .09), cscale=4.)
    nk = K.tube("nck", [(0, 0, 0)] * 6, .30, m, None, [1.6, 1.3, 1.05, .9, .78, .70])
    H_ = K.empty("dhd", (0, 0, 0))
    ball(m, H_, (0, 0, 0), (.27, .34, .22))
    ball(m, H_, (0, -.30, -.05), (.20, .25, .14))
    for q in (-1, 1):
        ball(mat("n_gew", (.94, .88, .72), .1, coat=1.), H_, (q * .19, -.14, .12), (.085, .08, .095))
        ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), H_, (q * .215, -.205, .12), (.036, .025, .045))
        ball(O.INK(), H_, (q * .07, -.535, -.01), (.018, .012, .012))
    K.tube("smi", [(-.17, -.40, -.11), (0, -.545, -.09), (.17, -.40, -.11)], .010, O.INK(), H_)
    E = K.empty("crn", (0, 0, 0))
    for i in range(7):
        a = 2 * PI * i / 7
        K.prim("cone", "crw", R.GOLD(), E, loc=(.13 * math.cos(a), .13 * math.sin(a), .07), radius1=.055, radius2=0, depth=.16, vertices=4)
    ring(R.GOLD(), E, (0, 0, 0), .135, .022, (0, 0, 0))

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .05, .32)) * (1 - ease(seg(u, .55, .78)))
        hd = Vector((1.75 - .15 * k, 2.95, lerp(3.4, 1.35, k)))
        H_.location, H_.rotation_euler = hd, (.10, .05 * math.sin(2 * t), -.85)
        A.pts(nk, [Vector((2.7, 4.6, hd.z + 2.6)).lerp(hd + Vector((.12, .22, .02)), i / 5) + Vector((.25 * math.sin(PI * i / 5), 0, .10 * math.sin(2 * PI * i / 5))) for i in range(6)])
        c.pose(t, (.62, 2.30, .33), .35 * k, rear=.65 + .2 * k, curl=.1, wide=.6, brow=.9, look=(.6 * k, .5 * k), fists=SPREAD if k > .6 else GUARD, blink=lt - 2.9)
        g = ease(seg(u, .74, .92))
        E.location, E.rotation_euler = (lerp(-.12, .60, g), lerp(1.95, 2.16, g), lerp(1.05, 1.32, g) + .25 * math.sin(PI * g)), (.05, .10, 0)
        bu(T, t, lt, b, -.55, 2.30, -.40, z=.02, look=(.8, .4 * k), wide=1.2 + .3 * k, brow=.9, tilt=.08 * math.sin(3 * t), arms=(1.0, 1.5 + .4 * g), blink=lt - 1.4)
        dolly(u, (-.35, -.75, 1.05), (.10, -.95, 1.12), (.10, 2.6, .95), (.15, 2.6, 1.0), 22, (-.05, .05))
        return {}
    return anim
