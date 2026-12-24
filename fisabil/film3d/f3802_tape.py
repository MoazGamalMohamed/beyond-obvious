"""FILM 38, scene 2: the last tape.

Lines: 0 B I've found the tape of his last fight! | 1 Z watch well | 2 B where is the punch? I saw nothing | 3 Z you missed it! it began and ended before you could blink | 4 B again! nothing! the tape is broken! | 5 Z no! the camera is the slow one | 6 B then slowly! slower! slower still! | 7 Z only an extraordinary camera did it, brought by an animal programme | 8 B I saw it! like a shell! | 9 Z eighty kilometres an hour, under water"""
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
SOURCES = [(3, 3, "National Geographic"), (5, 5, "National Geographic"), (7, 7, "National Geographic"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_wreck)), dict(t0=w(1) - .3, f=live(s_sit)), dict(t0=w(2) - .3, f=live(s_nothing)), dict(t0=w(3) - .3, f=live(s_blink)),
            dict(t0=w(4) - .3, f=live(s_again)), dict(t0=w(5) - .3, f=live(s_camera)), dict(t0=w(6) - .3, f=live(s_slower)), dict(t0=w(7) - .3, f=live(s_super)),
            dict(t0=w(8) - .3, f=live(s_shell)), dict(t0=w(9) - .3, f=live(s_eighty))]


class Cinema:
    """A cinema in a sunken ship: ribs and planks, barrels for seats, a brass projector turned by a crab, and a big frame in which the film is played by the real ones."""

    def __init__(self, seed=1, k=1., seats=True):
        self.bb = water("amb38", 1.2, start=8, far=30, seed=seed, rays=False)
        w0, w1 = O.WOOD(0), O.WOOD(1)
        box(w1, None, (0, 3, -.03), (9, 9, .06))
        for i in range(-9, 10):
            box(mat("p_gap", (.018, .010, .005), .9), None, (.42 * i, 3, .002), (.014, 9, .004), bevel=0)
        for i in range(6):                                                                       # the ribs of the ship
            y = .2 + 1.15 * i
            K.tube("rib", [(-3.5, y, 0), (-3.7, y, 1.2), (-3.0, y, 2.6), (0, y, 3.35), (3.0, y, 2.6), (3.7, y, 1.2), (3.5, y, 0)], .11, w0, None)
        for a in np.linspace(.15, PI - .15, 15):
            box(w1, None, (3.82 * math.cos(a), 3.2, .1 + 3.4 * math.sin(a)), (.50, 7.4, .05), (0, PI / 2 - a, 0), bevel=.01)
        box(w1, None, (0, 6.3, 1.6), (8, .1, 3.6))
        g = GOLD_()
        for x in (-1.42, 1.42):
            box(g, None, (x, 4.55, 1.45), (.12, .12, 1.86), bevel=.03)
        for z in (.55, 2.36):
            box(g, None, (0, 4.55, z), (2.96, .12, .12), bevel=.03)
        cu = mat("p_cur", (.46, .045, .012), .8, bump=.4, bscale=30)
        for s in (-1, 1):
            for i in range(7):
                K.tube("cur", [(s * (1.56 + .13 * i), 4.62, 2.75), (s * (1.58 + .14 * i), 4.58 + .04 * (i % 2), 1.5), (s * (1.62 + .15 * i), 4.62, .1)], .085, cu, None)
        # the little world inside the frame
        box(mat("p_sbk", (.085, .19, .075), .9, emit=(.35, .52, .16), es=.16), None, (0, 5.9, 1.45), (3.4, .05, 2.2))
        box(mat("p_snd", (.44, .34, .165), .95), None, (0, 5.3, .60), (3.4, 1.3, .06), bevel=0)
        K.light("AREA", (0, 4.75, 2.6), 46 * k, (1, .86, .52), .9, (0, 5.3, 1.1)).visible_glossy = False
        self.c = Champ("champ", .86)
        self.sn = R.snail(.50, 0, (.62, 5.30, .62))
        self.fl = R.flash()
        self.L = K.light("SPOT", (.0, 5.0, 1.8), 1, (1, .85, .5), .3, (0, 2, .7), angle=80)
        K.light("AREA", (0, 4.3, 1.4), 26 * k, (1, .86, .52), 1.8, (0, 2.0, .7)).visible_glossy = False
        K.light("AREA", (-2.4, -1.2, 2.6), 120 * k, (1, .74, .42), 1.2, (0, 2.4, .7)).visible_glossy = False
        K.light("AREA", (2.6, .4, 2.4), 34 * k, (.65, 1, .60), 1.2, (0, 2.4, .7)).visible_glossy = False
        J = self.J = [R.jelly((s * 2.5, 3.6, 2.2), .26, 12, seed=i, n=7) for i, s in enumerate((-1, 1))]
        assert J
        if seats:
            for i in range(4):
                U.barrel((-1.55 + 1.03 * i, 3.55, 0), .52)

    def __call__(self, t, ph=0., x=-.52, hit=None, wide=.7):
        """ph 0..1: how far the fist is out; hit 0..1 the flash."""
        self.bb(t)
        for j in self.J:
            j(t)
        self.c.pose(t, (x, 5.30, .62), PI / 2, rear=.5, curl=.1, wide=wide, look=(0, .1), fists=jab(ph, 1, .42), blink=t % 3.1)
        self.sn.rotation_euler = (0, .10 * ph + (.05 * math.sin(30 * t) if hit and 0 < hit < 1 else 0), 0)
        self.fl((.40, 5.15, 1.02), hit or 0, .5)


def GOLD_():
    return mat("p_gol", (.90, .55, .15), .28, .9)


def crabop(loc, s=1.):
    """The projector: a brass box with two wheels of film, a lens with a warm eye; a crab turns the handle. Returns set(t, speed, light)."""
    E = K.empty("prj", loc)
    E.scale = (s,) * 3
    U.barrel((loc[0], loc[1], 0), .62)
    box(IRON(), E, (0, 0, .16), (.26, .46, .30), bevel=.02)
    WH = []
    for y, z in ((-.13, .47), (.17, .50)):
        w = K.empty("whl", (0, y, z), E)
        ring(R.GOLD(), w, (0, 0, 0), .165, .016, (0, PI / 2, 0))
        cyl(mat("p_flm", (.030, .020, .012), .3, coat=.8), w, (0, 0, 0), .12, .04, (0, PI / 2, 0))
        for a in range(5):
            box(R.GOLD(), w, (0, .085 * math.cos(1.257 * a), .085 * math.sin(1.257 * a)), (.05, .16, .016), (1.257 * a, 0, 0), bevel=.003)
        WH.append(w)
    cyl(R.GOLD(), E, (0, .30, .18), .075, .20, (PI / 2, 0, 0))
    ln = glow("p_lens", (1, .74, .30), 1.0)
    ball(ln, E, (0, .405, .18), (.060, .02, .060))
    cb, mv = AQ.crab(E, (.80, .20, .035), 1.05)
    cb.location, cb.rotation_euler = (-.30, -.05, .02), (0, 0, 0)

    def f(t, sp=6., es=1.):
        for w in WH:
            w.rotation_euler.x = -sp * t
        mv(t, .4 + .3 * math.sin(sp * t), sp / 6)
        cb.location.z = .02 + .02 * abs(math.sin(sp * t))
        OK.ES(ln, es)
    return f


def s_wreck(S, T):
    """I've found his last tape! Through a hole in the hull into an old ship: gold frame, red curtains; Burghi swings a tin of film over his head, the crab waits beside the projector."""
    C_ = Cinema(1)
    pr = crabop((1.15, 1.75, .62))
    b = R.burghi()
    tn = K.empty("tin", (0, 0, 0))
    cyl(STL(), tn, (0, 0, 0), .15, .045, (PI / 2, 0, 0), bevel=.01)
    ring(R.GOLD(), tn, (0, -.024, 0), .09, .008, (PI / 2, 0, 0))
    q = [Vector((3.0 * math.cos(a) * 1.2, -.62, 1.35 + 1.9 * math.sin(a))) for a in np.linspace(0, 2 * PI, 15)]
    K.tube("hol", q, .55, O.WOOD(0), None)

    def anim(t, lt, u):
        C_(t)
        pr(t, 1.2, .2)
        a = 1.6 + .25 * math.sin(5 * t)
        bu(T, t, lt, b, lerp(-1.1, -.25, ease(seg(u, .05, .5))), 2.45, .15, z=.02, look=(.2, .4), wide=1.2, brow=.9, tilt=.08 * math.sin(4 * t), arms=(1.1, 2.4), blink=lt - 2.)
        tn.location = Vector((b.location.x + .46, 2.12, 1.10 + .05 * math.sin(a * 3)))
        tn.rotation_euler = (0, 2 * t, .2)
        dolly(ease(u), (-.75, -3.0, 1.75), (.25, -.95, 1.25), (0, 3.2, 1.2), (.12, 3.0, 1.12), 20, (.08, -.04))
        return {}
    return anim


def STL():
    return mat("p_stl", (.52, .50, .42), .3, .9)


def s_sit(S, T):
    """Watch well: Ziad in the front row, a finger towards the screen; the lamp of the projector comes on, dust dances in the ray; in the frame the champion bows."""
    C_ = Cinema(2)
    z = R.ziad((-1.05, 3.0, 0), PI - .75)
    bm = R.beam((0, 4.5, 1.45), (.9, .3, 1.35), .75, (1, .82, .44), .05)
    b = R.burghi()

    def anim(t, lt, u):
        C_(t)
        bm.hide_render = u < .15 or .19 < u < .23
        zi(T, t, z, (.50, -.36, 1.30, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .3)), yaw=-.30, pitch=.0, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, .55, 2.75, PI - .15, z=.02, look=(0, .2), arms=(.7, .7), blink=9)
        dolly(u, (.65, .15, 1.45), (.15, .75, 1.35), (0, 4.6, 1.35), (0, 4.7, 1.38), 23, (-.04, .04))
        return {}
    return anim


def s_nothing(S, T):
    """Where is the punch? In the frame: the shell whole; a flicker; the shell has a hole; Burghi leans forward, looks behind the frame."""
    C_ = Cinema(3, seats=False)
    b = R.burghi()
    hl = ball(O.INK(), C_.sn, (-.28, -.32, .62), (.0, .0, .0))

    def anim(t, lt, u):
        h = .30
        C_(t, 1 if h < u < h + .012 else 0, hit=seg(u, h, h + .05))
        hl.scale = (.12, .06, .14) if u > h else (.001,) * 3
        k = ease(seg(u, .45, .75))
        bu(T, t, lt, b, lerp(-.75, -1.75, k), lerp(3.55, 4.0, k), lerp(-2.6, -2.1, k), z=.02, look=(.2, .2), wide=1.3, tilt=.18 * math.sin(2.2 * t), brow=.8, arms=(1.0, 1.3), blink=9)
        dolly(u, (.55, 1.15, 1.25), (.20, 1.55, 1.35), (.05, 5.0, 1.30), (-.10, 5.0, 1.32), 24, (.04, -.04))
        return {}
    return anim


def s_blink(S, T):
    """It ended before you could blink: Burghi's two eyes as big as the picture; the lids go down... on the way a shell flies past; lids up: only pieces."""
    bb = water("amb38", 1.2, seed=4, rays=False)
    b = R.burghi()
    key(.9, (0, 1.9, 1.2))
    K.light("AREA", (0, .4, .6), 16, (1, .85, .45), .6, (0, 2, 1.2)).visible_glossy = False
    z = R.ziad((-1.02, 2.75, 0), .35)
    sn = R.snail(.22, 1, (0, 0, 0))
    q = random.Random(3)
    PC = [(ball(mat("p_sn1", (.42, .24, .075), .5), None, (0, 0, -9), (.03 + .03 * q.random(), .015, .03), (q.random() * 3,) * 3), Vector((q.uniform(-1, 1), q.uniform(-.3, .3), q.uniform(-.5, .8)))) for _ in range(26)]

    def anim(t, lt, u):
        bb(t)
        h = .50
        bu(T, t, lt, b, .18, 2.0, -.05, z=.02, look=(-.2, -.1), wide=1.5, brow=.9 - 1.2 * (u > h + .15), arms=(.8, .8), blink=(u - h) * (T.dur / 10 if False else 6) if u > h else 9)
        sn.location = (-.05, 1.15, .78) if u < h + .01 else (0, 0, -9)
        sn.rotation_euler.z = t
        g = max(0, u - h)
        for o, v in PC:
            o.location = Vector((-.05, 1.15, .95)) + v * .75 * (1 - math.exp(-6 * g)) if g > 0 else (0, 0, -9)
        zi(T, t, z, (.44, -.30, 1.35, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .0, .2)), yaw=.35, brows=.8, blink=lt - 2.1)
        dolly(u, (-.35, -.05, 1.12), (.05, .10, 1.10), (-.12, 2.1, 1.08), (-.02, 2.1, 1.08), 24, (-.03, .03))
        return {}
    return anim


def s_again(S, T):
    """Again! Nothing either! Burghi at the projector, head to head with the crab, both pull at the handle; loops of film pour over him."""
    C_ = Cinema(5)
    pr = crabop((.42, 1.95, .62), 1.15)
    b = R.burghi()
    fm = mat("p_flm", (.030, .020, .012), .3, coat=.8)
    LP = [K.tube("flm", [(0, 0, 0)] * 9, .012, fm, None) for _ in range(7)]
    for o in LP:
        o.data.extrude = .016

    def anim(t, lt, u):
        C_(t, 1 if .25 < u < .262 or .62 < u < .632 else 0)
        pr(t, 14 if u < .7 else 1, 1)
        k = ease(seg(u, .0, .75))
        for i, o in enumerate(LP):
            g = seg(k, i / 9, i / 9 + .35)
            A.pts(o, [(lerp(.42, -.30 - .10 * (i % 3), j / 8) + .10 * math.sin(2.1 * j + i + t), 1.62 + .05 * i - .20 * math.sin(PI * j / 8), lerp(1.25, lerp(1.2, .12 + .10 * i, g), j / 8) + .16 * math.sin(1.7 * j + 2 * i) * g) for j in range(9)])
        bu(T, t, lt, b, -.42, 2.0, -.85, z=.02, look=(.8, -.1), wide=1.2 + .2 * (u > .6), brow=-.7, tilt=.09 * math.sin(6 * t), nod=.1, arms=(1.2, 1.5 + .2 * math.sin(14 * t)), blink=lt - 1.2)
        dolly(u, (-.65, -.35, 1.25), (.05, -.55, 1.15), (.0, 2.0, .92), (.0, 2.0, .85), 22, (.05, -.06))
        return {}
    return anim


def filmcam(loc, s=1., c=0):
    """A film camera in a brass and iron water box with a round window. Returns (empty, window material)."""
    E = K.empty("fcm", loc)
    E.scale = (s,) * 3
    box((IRON(), GOLD_())[c], E, (0, 0, 0), (.46, .52, .38), bevel=.05)
    ring(R.GOLD(), E, (0, -.29, 0), .165, .030, (PI / 2, 0, 0))
    g = K.pbr("p_win%d" % c, (.06, .10, .05), .05, coat=1., emit=(.80, .72, .25), es=.05)
    ball(g, E, (0, -.27, 0), (.155, .04, .155))
    for x in (-.29, .29):
        K.tube("fch", [(x * .8, .05, -.15), (x * 1.25, -.02, -.10), (x * 1.25, -.02, .12), (x * .8, .05, .16)], .020, mat("p_hdl", (.80, .24, .035), .5), E)
    ball(glow("p_red", (1, .16, .02), 1.2), E, (.15, -.27, .15), (.020,) * 3)
    return E, g


def s_camera(S, T):
    """No: the camera is the slow one. An old camera with a sleepy window lid and a snail on top; in front the champion hits and hits: the camera yawns."""
    bb = water("day38", 1., seed=6)
    R.floor(seed=6)
    R.reef(40, ((-7, 7), (4.6, 9), 0), 6, (.9, 1.9))
    key(.95, (0, 2.4, .7))
    E, g = filmcam((.25, 2.75, .92), 1.35, 0)
    for a in range(3):
        cyl(O.WOOD(1), None, (.25 + .22 * math.cos(2.1 * a + .5), 2.8 + .22 * math.sin(2.1 * a + .5), .36), .028, .80, (.22 * math.sin(2.1 * a + .5), -.22 * math.cos(2.1 * a + .5), 0))
    ld = [K.prim("uv_sphere", "lid", IRON(), E, loc=(0, -.265, 0), scale=(.165, .062, .165), segments=48, ring_count=30) for _ in range(2)]
    K.keep(ld[0], lambda v: v.z > 0)
    K.keep(ld[1], lambda v: v.z < -.55)
    sn = R.snail(.22, 1, (.25, 2.75, 1.18))
    c = Champ("champ", .72)
    z = R.ziad((-1.05, 2.5, 0), .4)

    def anim(t, lt, u):
        bb(t)
        q = .5 + .5 * math.sin(1.6 * t)
        ld[0].rotation_euler.x = -.9 + .85 * q
        E.rotation_euler = (.05 * math.sin(1.6 * t), .04 * math.sin(.8 * t), -.12)
        sn.location = (.25 - .10 * u, 2.75, 1.18)
        p = 1 if (t * 1.6) % 1 < .06 else 0
        c.pose(t, (1.05, 2.0, .0), -.5, rear=.6, curl=.1, wide=.7, look=(-.3, .1), fists=jab(p, 1 if int(t * 1.6) % 2 else -1, .3), brow=.5, blink=lt - 1.1)
        zi(T, t, z, (.56, -.28, 1.20, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.35, tilt=.06, brows=.6, blink=lt - 1.4)
        dolly(u, (.45, -.75, 1.1), (.0, -.55, 1.05), (.05, 2.5, .90), (.10, 2.5, .88), 23, (-.04, .05))
        return {}
    return anim


def s_slower(S, T):
    """Slowly! slower! slower still! Burghi hangs with his whole weight on the wheel of time: a great clock hand; each cry brakes it; all the bubbles stand still."""
    bb = water("amb38", 1.2, seed=7, rays=False, bub=60)
    key(1., (0, 2.6, .9))
    R.floor((.30, .19, .080), .2, seed=7)
    R.reef(40, ((-7, 7), (4.6, 9), 0), 7, (.9, 2.))
    ck = K.empty("clk", (.25, 3.1, 1.15))
    cyl(mat("p_dia", (.80, .66, .38), .5, bump=.1, bscale=10), ck, (0, .06, 0), 1.02, .06, (PI / 2, 0, 0), n=100)
    ring(R.GOLD(), ck, (0, 0, 0), 1.04, .07, (PI / 2, 0, 0))
    for i in range(12):
        a = PI * i / 6
        box(O.INK(), ck, (.86 * math.sin(a), .02, .86 * math.cos(a)), (.045, .02, .14), (0, a, 0), bevel=.004)
    hd = K.empty("hnd", (0, -.03, 0), ck)
    K.tube("hnd", [(0, 0, -.18), (0, 0, .35), (0, 0, .92)], .035, mat("p_hdl", (.80, .24, .035), .5), hd, [1.5, 1.2, .7])
    ball(R.GOLD(), hd, (0, -.02, 0), (.09,) * 3)
    b = R.burghi()

    def anim(t, lt, u):
        tk = [T.w(6), T.w(6, 3), T.w(6, 4)] if len(T.lines[6]["words"]) > 4 else [T.w(6)] * 3
        k = sum(ease(seg(t, x, x + .5)) for x in tk) / 3
        g = lt * (1 - .55 * k)
        bb(t * .15 + .3 * g)
        a = 1.55 + 3.4 * (1 - math.exp(-1.2 * lt)) * (1 - .3 * k) + .10 * g
        a = min(a, 4.1)
        hd.rotation_euler.y = a
        p = Vector((.25 + .72 * math.sin(a), 2.72, 1.15 + .72 * math.cos(a)))
        bu(T, t, lt, b, p.x + .02, 2.62, .0, z=max(.02, p.z - .98), look=(.3 * math.sin(5 * t), .3), wide=1.3, brow=-.8, tilt=.12 * math.sin(7 * t) * (1 - k), arms=(2.5, 2.5), blink=lt - 1.9)
        dolly(u, (.65, -.95, 1.0), (-.10, -.85, 1.10), (.15, 2.9, 1.05), (.05, 2.9, 1.0), 21, (.06, -.06))
        return {}
    return anim


def s_super(S, T):
    """Only an extraordinary camera: from above, on a chain and with lamps like a crown, a golden camera is let down by a diver crew's rope; all fish make room; Ziad guides it."""
    bb = water("lag38", 1., seed=8)
    R.floor(seed=8)
    R.reef(36, ((-7, 7), (5.4, 10), 0), 8, (.9, 1.9))
    key(.8, (0, 2.6, .9))
    E, g = filmcam((0, 0, 0), 1.7, 1)
    for i in range(7):
        a = PI * i / 6
        ball(glow("p_lmp", (1, .80, .40), 1.2), E, (.36 * math.cos(a), -.16, .06 + .36 * math.sin(a)), (.045, .035, .045))
    K.tube("rop", [(0, 0, .19), (.02, .02, 2.), (0, 0, 4.5)], .016, mat("p_rop", (.66, .30, .055), .8, bump=.8, bscale=60), E)
    L = K.light("SPOT", (.4, 2.0, 1.4), 260, (1, .84, .5), .2, (.3, -.2, .2), angle=70)
    z = R.ziad((-.85, 2.6, 0), .35)
    cr = R.crowd(lambda i, r: ((r.uniform(-3.4, 3.4), r.uniform(4.0, 5.2), .10), -.1 * r.uniform(-1, 1)), 20, (.34, .5), 3)

    def anim(t, lt, u):
        bb(t)
        cr(t, .7)
        k = ease(seg(u, .0, .55))
        E.location, E.rotation_euler = (.62, 2.55, lerp(3.2, 1.15, k)), (.03 * math.sin(2 * t), .05 * math.sin(1.4 * t), -.18)
        OK.ES(g, .05 + .55 * seg(u, .55, .62))
        L.location = E.location + Vector((0, -.6, 0))
        zi(T, t, z, (.50, -.22, 1.05 + .55 * (1 - k), .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .0, .15)), yaw=.40, pitch=-.12 * (1 - k), brows=.8, blink=lt - 2.3)
        dolly(u, (-.35, -1.15, .75), (.20, -1.05, 1.05), (.0, 2.9, 1.35), (.05, 2.9, 1.08), 21, (.05, -.05))
        return {}
    return anim


def s_shell(S, T):
    """I saw it! Slow as honey: the red fist leaves the body, draws a tail of tiny bubbles, the water stands like glass; it touches the shell, cracks run; Burghi's face behind it, mouth open."""
    bb = water("lag38", 1., seed=9, bub=0)
    R.floor(seed=9)
    R.reef(26, ((-6, 6), (5, 9), 0), 9, (.9, 1.8))
    key(1., (0, 2.0, .7))
    c = Champ("champ", 1.9)
    sn = R.snail(.80, 0, (1.12, 2.05, .02))
    b = R.burghi()
    D = R.W.Dots(130, (.95, .90, .62), .5, "tr")
    q = np.random.default_rng(3)
    N = q.normal(size=(130, 3))
    fl = R.flash()

    def anim(t, lt, u):
        k = ease(seg(u, .08, .62)) * (1 - .10 * seg(u, .7, 1))
        c.pose(t * .2, (-1.10, 2.05, .02), PI / 2, rear=.52, curl=.1, wide=.8, look=(0, .1), brow=.9, fists=jab(k, 1, .52), blink=9)
        x1 = c.ar[1][2].location
        h = Vector((-1.10, 2.05, .02)) + Vector((-x1.y, x1.x, x1.z)) * 1.9
        a = np.linspace(0, 1, 130)
        P_ = np.stack([h.x - .10 - .85 * k * a, h.y + .06 * N[:, 1] * (1 + a), h.z + .07 * N[:, 2] * (1 + a) - .10 * a], -1)
        D.set(P_, (.006 + .012 * np.abs(N[:, 0])) * (1 - a) * min(1, 3 * k))
        fl((h.x + .15, h.y - .05, h.z), seg(u, .62, .95), .7)
        sn.rotation_euler = (0, .10 * seg(u, .62, .8), .3)
        bu(T, t, lt, b, .10, 3.35, -.02, z=.02, look=(.2, -.2), wide=1.5, brow=1., tilt=.05, arms=(1.8, 1.8), blink=9)
        dolly(u, (-.65, -.35, .85), (.35, -.20, .95), (-.20, 2.3, .85), (.22, 2.3, .90), 23, (-.05, .05))
        return {}
    return anim


def s_eighty(S, T):
    """Eighty kilometres an hour under water: a road on the sea floor with a speed lamp; a fist whistles past, sand flies; the lamp shows 80; cars... no: turtles look after it."""
    bb = water("nit38", 1.4, seed=10)
    R.floor(seed=10, amp=.25)
    R.reef(30, ((-7, 7), (5.4, 9), 0), 10, (.9, 1.9))
    key(.8, (0, 2.6, .8))
    cyl(IRON(), None, (.75, 3.0, .75), .045, 1.5)
    box(IRON(), None, (.75, 3.0, 1.62), (.98, .16, .66), bevel=.05)
    n = U.number("80", .56, glow("n_num", (1, .52, .08), 1.25), None, (.75, 2.90, 1.62))
    c = Champ("champ", .85)
    z = R.ziad((-.95, 2.75, 0), .30)
    pf = R.puff(60)
    D = R.W.Dots(120, (.95, .90, .62), .5, "tr")
    q = np.random.default_rng(4).normal(size=(120, 3))

    def anim(t, lt, u):
        bb(t)
        h = seg(u, .16, .30)
        x = lerp(-4.2, 4.6, h)
        c.pose(t, (x, 2.15, .16), PI / 2, rear=.05, wide=1., fists=((.02, -.55, .05), (.06, -.62, .02)), swim=1., pitch=0)
        a = np.linspace(0, 1, 120)
        D.set(np.stack([x - .3 - 1.8 * a, 2.15 + .10 * q[:, 1] * (1 + a), .36 + .10 * q[:, 2] * (1 + a)], -1), (.008 + .014 * np.abs(q[:, 0])) * (1 - a) * (0 < h < 1))
        pf((lerp(-1, 1, seg(u, .16, .5)), 2.2, .02), seg(u, .20, .75), 1.1)
        k = seg(u, .24, .34)
        n.scale = (.001 if k <= 0 else (1 + .3 * (1 - k)),) * 3
        zi(T, t, z, (.56, -.24, 1.42, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .30, .45)), yaw=.35, brows=.9, blink=lt - 2.)
        dolly(u, (-.25, -1.15, .75), (.15, -.95, .95), (-.05, 2.8, 1.05), (.10, 2.8, 1.18), 22, (.06, -.05))
        return {}
    return anim
