"""FILM 32, scene 1: who knocks from below?

Lines: 0 B the ground is knocking on us from below! | 1 Z do not open before we know who is there! | 2 B I have opened it! nobody here... a very deep hole | 3 Z and who is this little one behind the curtain? | 4 B this... this is the Moon! in our cafe! | 5 Z and why is it crying? | 6 B it says: this is my mother! my mother is knocking! | 7 Z the mother of the Moon... under the ground?! | 8 B come on, let us go down! perhaps she has some food!"""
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
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_shake)), dict(t0=w(0) - .3, f=live(s_jump)), dict(t0=w(1) - .3, f=live(s_wait)), dict(t0=w(2) - .3, f=live(s_open)),
            dict(t0=g(2, .50), f=live(s_deep)), dict(t0=w(3) - .3, f=live(s_curtain)), dict(t0=w(4) - .3, f=live(s_moon)), dict(t0=w(5) - .3, f=live(s_cry)),
            dict(t0=w(6) - .3, f=live(s_says)), dict(t0=w(7) - .3, f=live(s_below)), dict(t0=w(8) - .3, f=live(s_down))]


def knocks(lt, ts, w=8.):
    """How hard the floor jumps now."""
    s = 0
    for a in ts:
        if lt > a:
            s += math.exp(-w * (lt - a)) * abs(math.sin(16 * (lt - a) + .6))
    return s


def s_shake(S, T):
    """No word: the floor of the dark cafe from very low; knock: cups hop on the planks towards us; knock: honey light shoots up through the gaps; knock: a lantern falls and rolls."""
    c = U.Cafe("stage", .55)
    pk = [box(O.WOOD(i % 3), None, (-1.05 + .235 * i, 1.35, .03), (.222, 1.9, .055), bevel=.006) for i in range(10)]
    gl = [box(glow("t_gap", (1, .50, .09), 3.), None, (-.935 + .235 * i, 1.35, .006), (.05, 1.7, .006), bevel=0) for i in range(9)]
    cu = [P.cup((-.7 + .42 * i, .75 + .3 * (i % 2), .06), 1.2) for i in range(4)]
    l = K.light("AREA", (0, 1.35, .02), 0, (1, .54, .14), 1.2, (0, 1.4, 3))
    l.visible_glossy = False
    D3 = W.Dots(260, (.85, .60, .30), .3, "dst")
    q = np.random.default_rng(1).random((260, 4))

    def anim(t, lt, u):
        c.set(t)
        ts = (.18, .80, 1.42)
        s = knocks(lt, ts, 6)
        for i, p in enumerate(pk):
            w = math.exp(-((i - 4.5) / 2.4) ** 2)
            p.location.z, p.rotation_euler.y = .03 + .22 * s * w, .10 * s * math.sin(3 * i)
        for i, e in enumerate(cu):
            e.location = (-.7 + .42 * i, .75 + .3 * (i % 2) - .16 * sum(lt > a for a in ts) * min(1, 1), .06 + .30 * s * (.6 + .4 * math.sin(2 * i)))
            e.rotation_euler = (.5 * s * math.sin(i), .5 * s * math.cos(2 * i), i)
        l.data.energy = 14 + 190 * s
        last = min([lt - a for a in ts if lt > a] or [9])
        r = 1.1 * q[:, 1]
        D3.set(np.column_stack([r * np.cos(6.28 * q[:, 0]), 1.35 + .8 * r * np.sin(6.28 * q[:, 0]), .08 + 1.3 * q[:, 2] * min(1, 3 * last) * math.exp(-1.0 * last)]), .012 * (.4 + q[:, 3]) * (last < 9) * math.exp(-1.2 * last))
        cam((lerp(-.55, .25, ease(u)) + .03 * s, lerp(-1.15, -.75, u), .34 + .04 * s), (.05, 1.6, .42), 19, roll=lerp(-.10, .06, u) + .06 * s)
        return {}
    return anim


def s_jump(S, T):
    """The ground is knocking on us! Burghi hangs up on a lantern rope, legs in the air; below him the planks still hop."""
    c = U.Cafe("stage", .9)
    b = H.burghi()
    pk = [box(O.WOOD(i % 3), None, (-.95 + .235 * i, 1.35, .03), (.222, 1.5, .055), bevel=.006) for i in range(9)]
    gl = [box(glow("t_gap", (1, .50, .09), 3.), None, (-.835 + .235 * i, 1.35, .006), (.05, 1.4, .006), bevel=0) for i in range(8)]
    K.tube("hrp", [(-.20, 1.7, 3.6), (-.16, 1.68, 2.05)], .018, U.SAFF())
    l = K.light("AREA", (0, 1.35, .02), 50, (1, .54, .14), 1.2, (0, 1.5, 2))
    l.visible_glossy = False

    def anim(t, lt, u):
        c.set(t, wind=.05)
        s = knocks(lt, (.55, 1.25, 1.95, 2.6), 7)
        for i, p in enumerate(pk):
            p.location.z = .03 + .16 * s * math.exp(-((i - 4) / 2.2) ** 2)
        l.data.energy = 35 + 110 * s
        w = .10 * math.sin(2.4 * t)
        bu(T, t, lt, b, .02 + 1.1 * w, 1.62, .15 + w, z=.78 + .03 * math.sin(3 * t), look=(-.1, -.9), wide=1.2, brow=1, tilt=.18 + w, arms=(3.0, 1.9 + .4 * math.sin(7 * t)), blink=lt - 1.5, shake=.6)
        dolly(u, (.95, -1.35, .75), (.45, -1.55, 1.0), (.0, 1.6, 1.25), (0, 1.6, 1.35), 20, (.08, -.05))
        return {}
    return anim


def s_wait(S, T):
    """Do not open! Ziad holds a ladle like a sword over the planks, step by step nearer; the light flickers on his face from below."""
    c = U.Cafe("window", .7)
    z = H.ziad((-.35, 1.75, 0), .25)
    e = P.spoon((0, 0, 0), (0, 0, 0), None, 3.4)
    l = K.light("AREA", (.45, 1.1, .04), 40, (1, .54, .14), .8, (0, 1.6, 1.3))
    l.visible_glossy = False
    gl = [box(glow("t_gap", (1, .50, .09), 3.), None, (.15 + .235 * i, 1.0, .004), (.035, 1.0, .005), bevel=0) for i in range(4)]

    def anim(t, lt, u):
        c.set(t)
        k = ease(u)
        l.data.energy = 40 * (1 + .35 * math.sin(11 * t) * math.sin(3.1 * t))
        z.location = (lerp(-.62, -.35, k), 1.75, .012 * abs(math.sin(5 * t)))
        zi(T, t, z, (.30, -.42, 1.16, -.3, .8), (.02, -.46, 1.06, -.3, .8), 1, yaw=.35, pitch=.22, brows=.9, blink=lt - 1.1)
        e.location = (z.location.x + .22, 1.24, 1.22 + .02 * math.sin(3 * t))
        e.rotation_euler = (.95, .2, .95)
        dolly(u, (1.05, -.75, .85), (.55, -.85, 1.25), (-.2, 1.7, 1.15), (-.1, 1.7, 1.25), 21, (-.09, .04))
        return {}
    return anim


def s_open(S, T):
    """I have opened it! Burghi, a plank over his shoulder, looks into the hole: honey light on his belly; he drops a spoon... listens... nothing."""
    c = U.Cafe("stage", .75)
    l, m = H.hole((.0, 1.05, 0), 1.0, .85, 1.2)
    b = H.burghi()
    pl = box(O.WOOD(0), None, (0, 0, 0), (1.5, .20, .045))

    def anim(t, lt, u):
        c.set(t)
        l.data.energy = 78 * (1 + .12 * math.sin(4 * t))
        k = seg(u, .0, .18)
        bu(T, t, lt, b, .05, 1.80, -.05, z=0, look=(0, -.9), wide=.7, brow=.4, tilt=.10 * math.sin(1.7 * t), nod=.16, arms=(2.3, lerp(2.4, 1.0, k)), blink=lt - .7)
        pl.location, pl.rotation_euler = (-.38, 1.86, 1.02 + .02 * math.sin(3 * t)), (.12, -.55, .35)
        dolly(u, (-.75, -1.15, 1.75), (-.15, -1.05, 1.95), (.02, 1.5, .70), (0, 1.45, .55), 20, (.05, -.05))
        return {}
    return anim


def s_deep(S, T):
    """A very deep hole: from above straight down: planks, then rock walls gold with light, and very far below a tiny shining point; the spoon falls and gets small."""
    H.under((.03, .016, .006))
    H.tube(1.25, 9., K.pbr("t_wl", (.30, .125, .035), .9, bump=1.6, bscale=4, col2=(.16, .065, .022), cscale=1.4), 3, .16, c=(0, 0), top=0.)
    for i in range(4):
        K.light("POINT", (.3 * (-1) ** i, .2, -1.2 - 2.8 * i), 34 + 20 * i, (1, .60, .22), .15)
    ball(glow("t_far", (1, .62, .20), 5.), None, (0, 0, -12.5), (.9, .9, .3))
    for i in range(14):
        a = 2 * PI * i / 14
        box(O.WOOD(i % 3), None, (1.62 * math.cos(a), 1.62 * math.sin(a), .03), (.95, .70, .06), (0, 0, a), bevel=.01)
    e = P.spoon((0, 0, 0), (0, 0, 0), None, 2.6)

    def anim(t, lt, u):
        k = u ** 2
        e.location = (.10 * math.cos(3 * u), .08 * math.sin(3 * u), lerp(.9, -11, k))
        e.rotation_euler = (5 * u, 3 * u, 7 * u)
        cam((.16 * math.cos(1.5 * u), .16 * math.sin(1.5 * u) - .05, lerp(2.5, 1.7, u)), (0, 0, -4), 17, roll=.7 * u)
        return {}
    return anim


def s_curtain(S, T):
    """And who is this little one? Ziad turns round: the curtain has a round bulge at the bottom that trembles and shines faintly through the cloth."""
    c = U.Cafe("stage", .8)
    m = H.Moon(.27)
    z = H.ziad((-.95, 1.45, 0), .9)
    cl = O.curtain(.32, 1.34, 1.72, 1.35, 0, (.72, .56, .34), 60, .22, "cvr")
    K.tube("crd", [(.22, 1.70, 1.36), (1.44, 1.70, 1.36)], .018, U.IRON())
    for x in (.25, 1.41):
        K.tube("crd", [(x, 1.70, 0), (x, 1.70, 1.42)], .022, O.WOOD(1))

    def anim(t, lt, u):
        c.set(t)
        cl[1](.12 + .02 * math.sin(9 * t), t * 1.6)
        k = ease(seg(u, .45, .75))
        m.set(t, (lerp(.72, .16, k), 1.52 + .22 * (1 - k), .27 + .012 * abs(math.sin(9 * t))), (-.8, .5), .9, lt - 2.0, .8, .55 + .1 * math.sin(6 * t), roll=-1.4 * (1 - k) * 0 + .10 * math.sin(8 * t), yaw=-.35)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), RR, 1, yaw=.75, pitch=.22, brows=.7 * seg(u, .4, .6), blink=lt - .5)
        dolly(u, (-.35, -1.65, .75), (.15, -1.35, .65), (-.10, 1.6, .92), (.0, 1.6, .70), 21, (.05, -.05))
        return {}
    return anim


def s_moon(S, T):
    """This is the Moon! Close: the little Moon lifts its eyes; Burghi's face comes in from the side, much too close; the Moon rolls back a bit."""
    c = U.Cafe("stage", .8)
    m = H.Moon(.34)
    b = H.burghi()

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .15, .40))
        b_ = seg(u, .45, .55) * (1 - seg(u, .7, .8))
        m.set(t, (.42 + .12 * k, 1.30, .74 + .02 * math.sin(2 * t)), (-.9 * k, .2), .8 + .4 * k, lt - .5, .6, .35 + .25 * k, roll=.10 * k)
        bu(T, t, lt, b, lerp(-1.25, -.40, k), 1.42, .55, look=(1., -.1), wide=1.2, brow=1, tilt=.10 * k, arms=(1.5, 1.4 + 1.1 * seg(u, .5, .7)), blink=lt - 1.9)
        dolly(u, (.25, -1.15, .85), (.05, -1.0, 1.0), (.18, 1.4, .82), (.05, 1.4, .92), 24, (-.04, .06))
        return {}
    return anim


def s_cry(S, T):
    """And why is it crying? Very close: the face of the Moon; a tear rolls down over a crater; Ziad's hand with a napkin comes in."""
    c = U.Cafe("window", .8)
    m = H.Moon(.46)
    z = H.ziad((-1.12, 1.95, 0), .75)

    def anim(t, lt, u):
        c.set(t)
        m.set(t, (.35, 1.35, .95 + .015 * math.sin(5 * t)), (-.3 - .3 * seg(u, .5, .7), -.5 + .8 * seg(u, .5, .7)), .75, lt - 1.0, 1., .30, tear=(1.2 * u) % 1, nod=.10 * (1 - seg(u, .5, .7)))
        zi(T, t, z, (.42, -.34, 1.10, .2, .3), RR, 1, yaw=.75, pitch=.10, brows=1., blink=lt - .4)
        dolly(u, (.10, -.55, 1.10), (.45, -.70, 1.0), (.05, 1.6, 1.10), (.02, 1.6, 1.12), 22, (.05, -.04))
        return {}
    return anim


def s_says(S, T):
    """It says: my mother is knocking! The Moon hops on the edge of the hole and flashes; Burghi translates with both arms, hand on his heart."""
    c = U.Cafe("stage", .65)
    l, _ = H.hole((.35, 1.15, 0), 1.0, .85, 1.1)
    m = H.Moon(.30)
    b = H.burghi()

    def anim(t, lt, u):
        c.set(t)
        h = abs(math.sin(5.2 * lt))
        l.data.energy = 60 + 60 * knocks(lt, (.9, 1.5, 2.1), 6)
        m.set(t, (.62, 1.72, .32 + .24 * h), (-.4, -.6), 1.15, lt - 1.4, .2, .25 + .75 * H.codes(lt, 6), roll=.12 * math.sin(5.2 * lt), sq=.10 * (h < .15))
        bu(T, t, lt, b, -.62, 1.62, .32, look=(.8, -.2), wide=.8, brow=1, tilt=.10 * math.sin(3 * t), arms=(1.6 + .8 * abs(math.sin(2.6 * t)), 2.4), blink=lt - .9)
        dolly(u, (.45, -1.65, 1.35), (-.15, -1.75, 1.05), (.0, 1.6, .82), (.05, 1.6, .86), 21, (.06, -.06))
        return {}
    return anim


def s_below(S, T):
    """Under the ground?! From inside the hole up: a frame of planks, Ziad and the Moon look down over the edge; the Moon shines like a lamp."""
    H.under((.05, .03, .014))
    for i in range(9):
        for x, w in ((-2.1, 2.7), (2.1, 2.7)) if 1 <= i <= 4 else ((0, 7),):
            box(O.WOOD(i % 3), None, (x, .15 + .30 * i, 3.02), (w, .285, .07), bevel=.008)
    H.tube(1.9, 9., K.pbr("t_wl", (.30, .125, .035), .9, bump=1.6, bscale=4, col2=(.16, .065, .022), cscale=1.4), 3, .10, c=(0, .9), top=2.96)
    for i in range(12):
        O.curtain(-4.8 + .8 * i, -3.98 + .8 * i, 3.6, 7.5, 3, ((.44, .105, .022), (.72, .56, .34))[i % 2], 40, .27, "sal")
    ly = U.Lantern((.75, 2.6, 6.6), 1.4, 50, None, .5)
    z = H.ziad((-.30, 1.85, 3.06), .12)
    m = H.Moon(.26)
    K.light("AREA", (0, .4, .6), 150, (1, .58, .18), 1.0, (0, 1.7, 4.2)).visible_glossy = False

    def anim(t, lt, u):
        ly.E.rotation_euler.y = .12 * math.sin(2 * t)
        zi(T, t, z, (.36, -.40, .92, .1, .8), (-.34, -.40, .92, .1, .8), 1, yaw=.05, pitch=.42, brows=1., blink=lt - 1.2)
        m.set(t, (.40, 1.62 + .02 * math.sin(3 * t), 3.36), (-.2, -.9), 1.1, lt - .8, .3, .7, nod=.75)
        dolly(u, (.20, -.15, 1.15), (-.15, .05, 1.45), (.0, 1.55, 3.85), (.02, 1.55, 3.95), 19, (-.18, .14))
        return {}
    return anim


def s_down(S, T):
    """Let us go down! Burghi ties a napkin round his neck, takes a spoon in one claw and a fork in the other and sticks a leg into the hole; the Moon is already half in."""
    c = U.Cafe("stage", .85)
    l, _ = H.hole((.12, 1.10, 0), 1.0, .85, 1.1)
    b = H.burghi()
    m = H.Moon(.27)
    sp = P.spoon((0, 0, 0), (0, 0, 0), None, 3.0)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .55, .9))
        l.data.energy = 70
        m.set(t, (.88 - .30 * k, 1.35 - .12 * k, .29 + .20 * math.sin(PI * k) - .10 * k), (-.8, .2), 1.1, lt - 1., 0, .45, smile=1, roll=-.2 * k)
        y = 1.72 - .10 * k
        bu(T, t, lt, b, -.05, y, .10, z=.04 * abs(math.sin(8 * t)) * (1 - k), look=(.2 + .4 * k, -.5 * k), wide=.7, brow=.5, tilt=-.10 * math.sin(2 * t), arms=(2.5 + .2 * math.sin(6 * t), 2.3 - .2 * math.sin(6 * t)), blink=lt - .9)
        sp.location, sp.rotation_euler = (-.52, y - .30, 1.05 + .03 * math.sin(6 * t)), (1.5, .3, .1)
        dolly(u, (.55, -1.75, .95), (.15, -1.55, 1.25), (.02, 1.6, .85), (.05, 1.5, .78), 21, (-.05, .06))
        return {}
    return anim
