"""FILM 32, scene 11: the giant.

Lines: 0 Z this is her, Moon | 1 B I thought it was a wall! but she... is breathing! | 2 Z she is heavier than everything round her, and there is much iron in her | 3 B and there is iron in the Moon too! like its mother! | 4 Z that is why some scientists said: perhaps this is Theia! | 5 B come on Moon! we knock together! | (long pause, three knocks) 6 Z she does not answer | 7 B perhaps she is asleep... for four billion years | 8 Z or perhaps... this is not its mother"""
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
SOURCES = [(2, 4, "Caltech")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_her)), dict(t0=w(1) - .3, f=live(s_wall)), dict(t0=w(2) - .3, f=live(s_heavy)), dict(t0=w(3) - .3, f=live(s_iron)),
            dict(t0=w(4) - .3, f=live(s_theia)), dict(t0=w(5) - .3, f=live(s_come)), dict(t0=e(5) + .12, f=live(s_knock)), dict(t0=w(6) - .3, f=live(s_silent)),
            dict(t0=w(7) - .3, f=live(s_sleep)), dict(t0=w(8) - .3, f=live(s_doubt))]


def key(tgt=(0, 2, 1), k=1.):
    K.light("AREA", (-2.3, -1.7, 2.8), 75 * k, (1, .84, .58), 1.2, tgt).visible_glossy = False


def s_her(S, T):
    """This is her: a very wide picture: the giant fills the sky; at her foot three little lights: Ziad with a lantern, Burghi's hat, the Moon; the camera goes up along her... a face, asleep."""
    g = H.Giant(14, 1.)
    g.light(1.)
    z = H.ziad((-.9, 5.0, .02), PI - .3)
    b = H.burghi()
    m = H.Moon(.24)
    U.Lantern((-.55, 4.7, 1.15), .8, 40, None, .06)
    D = W.Dots(140, (1, .70, .30), .9, "dst")
    q = np.random.default_rng(2).random((140, 4))

    def anim(t, lt, u):
        g.set(t, 1.)
        zi(T, t, z, (.42, -.34, 1.18, .1, .3), RR, 1, yaw=0, pitch=-.25, blink=9)
        bu(T, t, lt, b, .15, 5.1, PI + .2, look=(0, .8), wide=1.2, nod=-.18, arms=(1, 1), blink=9)
        m.set(t, (.95, 4.7, .26), (0, .8), 1.2, 9, 0, .8, yaw=PI)
        D.set(np.stack([-6 + 12 * q[:, 0] + .3 * np.sin(.5 * t + 9 * q[:, 1]), 3 + 6 * q[:, 1], 6 * ((q[:, 2] + .02 * t) % 1)], -1), .008 + .012 * q[:, 3])
        dolly(u, (.6, -4.5, .9), (-.3, -2.6, 2.0), (.0, 8, 1.8), (0, 12, 4.6), 20, (.04, -.04))
        return {}
    return anim


def s_wall(S, T):
    """I thought it was a wall: Burghi leans with one claw on the rock, wipes the sweat; the rock swells and pushes him slowly forward, sinks, pulls him back; he freezes."""
    g = H.Giant(7.0, 1.)
    g.light(.55)
    b = H.burghi()
    m = H.Moon(.21)
    key((0, 2.4, .9), 1.3)

    def anim(t, lt, u):
        g.set(1.5 * t, 1.9)
        k = .5 - .5 * math.cos(1.05 * 1.5 * t)
        fr = seg(u, .38, .44)
        bu(T, t, lt, b, .10, 2.55 - .45 * k, .25, z=.02, look=(lerp(-.6, .7 * math.sin(5 * t), fr), .1), wide=.6 + .8 * fr, brow=1, tilt=.12 * (1 - fr) + .03 * fr * math.sin(35 * t), arms=(lerp(1.2, 1.9, fr), 1.9), blink=lt - .7 if not fr else 9)
        m.set(t, (-.85, 1.8, .23), (.6, .5), 1.2, lt - 1.2, 0, .4)
        dolly(u, (-.55, -1.6, 1.05), (.15, -1.35, 1.15), (.05, 2.4, .85), (.05, 2.4, .90), 21, (-.05, .05))
        return {}
    return anim


def s_heavy(S, T):
    """Heavier than everything round her: a seesaw of rock: on one end a big light green boulder, on the other end a much smaller dark lump: the small one lies deep down; inside it iron grains glitter, a horseshoe magnet jumps out of Ziad's hand to it."""
    H.under((.024, .013, .007))
    g = H.Giant(15, 1., ground=True)
    g.light(.55)
    z = H.ziad((-1.05, 2.3, .02), .55)
    SW = K.empty("ssw", (.55, 2.6, .42))
    box(O.WOOD(1), SW, (0, 0, .03), (2.5, .42, .07))
    K.prim("cone", "ssw", H.GARNET(), None, loc=(.55, 2.6, .19), radius1=.32, radius2=.05, depth=.42, vertices=4)
    e1 = K.empty("bld", (-.90, 0, .52), SW)
    o = K.prim("ico_sphere", "bld", H.GREENROCK(), e1, subdivisions=5, radius=.46)
    e2 = K.empty("bld", (.95, 0, .30), SW)
    o2 = K.prim("ico_sphere", "bld", H.GARNET(), e2, subdivisions=5, radius=.24)
    for ob in (o, o2):
        for v in ob.data.vertices:
            v.co = v.co * (1 + .06 * math.sin(9 * v.co.x + 1) + .06 * math.sin(11 * v.co.z + 5 * v.co.y))
    q = np.random.default_rng(3).normal(size=(60, 3))
    q /= np.linalg.norm(q, axis=1)[:, None]
    D = W.Dots(60, (1, .78, .38), 1.4, "irn", e2)
    D.set(.25 * q, .012)
    MG = K.empty("mgt", (0, 0, 0))
    K.tube("mgt", [(-.09, 0, .16), (-.09, 0, .02), (-.05, 0, -.07), (0, 0, -.09), (.05, 0, -.07), (.09, 0, .02), (.09, 0, .16)], .030, U.TERRA(), MG)
    for s in (-1, 1):
        K.tube("mgt", [(.09 * s, 0, .12), (.09 * s, 0, .19)], .033, U.IRON(), MG)
    key((0, 2.4, .9), 2.8)

    def anim(t, lt, u):
        g.set(t, 1.)
        k = seg(u, .06, .18)
        a = lerp(-.24, .24, ease(k)) + .06 * math.sin(14 * t) * math.exp(-9 * max(0, u - .18)) * (u > .18)
        SW.rotation_euler.y = a
        f = seg(u, .52, .60) ** 2
        c = (.55 + .95 * math.cos(a) + .30 * math.sin(a), 2.6 - .25, .42 - .95 * math.sin(a) + .30 * math.cos(a) + .18)
        sh = .02 * math.sin(40 * t) * seg(u, .36, .5) * (1 - f)
        h = (-.55 + sh, 1.85, 1.30)
        MG.location = tuple(lerp(p, r, f) for p, r in zip(h, c))
        MG.rotation_euler = (0, lerp(1.5, 2.9, f), 0)
        zi(T, t, z, (.46, -.32, 1.20, .1, lerp(.1, .9, seg(f, 0, .2))), RR, 1, yaw=.65, pitch=.12, brows=.6 + .4 * f, blink=lt - 1.)
        dolly(u, (.85, -1.95, 1.25), (.15, -1.75, 1.05), (.05, 2.5, .85), (.10, 2.5, .85), 21, (.05, -.05))
        return {}
    return anim


def s_iron(S, T):
    """Iron in the Moon too: Burghi holds the magnet to the Moon: klonk! Moon and magnet stick together, the Moon grows proud, stands beside the wall and tries the same sleepy face."""
    g = H.Giant(12, 1.)
    g.light(.7)
    b = H.burghi()
    m = H.Moon(.27)
    MG = K.empty("mgt", (0, 0, 0))
    K.tube("mgt", [(-.09, 0, .16), (-.09, 0, .02), (-.05, 0, -.07), (0, 0, -.09), (.05, 0, -.07), (.09, 0, .02), (.09, 0, .16)], .030, U.TERRA(), MG)
    for s in (-1, 1):
        K.tube("mgt", [(.09 * s, 0, .12), (.09 * s, 0, .19)], .033, U.IRON(), MG)
    key((0, 2.2, .8), 1.3)

    def anim(t, lt, u):
        g.set(t, 1.)
        f = seg(u, .20, .27) ** 2
        w = .06 * math.sin(20 * t) * math.exp(-8 * max(0, u - .27)) * (u > .27)
        X = lerp(.95, .52, f) + w
        m.set(t, (X, 1.95, .62 + .02 * math.sin(2 * t)), (-.4 * (1 - f), .3), lerp(1.25, .45, seg(u, .62, .75)), lt - 1.2, 0, .4 + .2 * f, roll=.2 * w, smile=1)
        MG.location, MG.rotation_euler = (lerp(-.05, .08, f) + w * .5, 1.75, .74), (0, PI / 2, 0)
        bu(T, t, lt, b, -.55, 2.1, .5, look=(.7, -.1), wide=.8 + .3 * f, brow=.8, tilt=-.06 + w, arms=(1.4, 1.45), blink=lt - .8)
        dolly(u, (-.35, -1.55, 1.05), (.25, -1.5, .95), (-.02, 2.2, .82), (.02, 2.2, .84), 21, (-.05, .05))
        return {}
    return anim


def s_theia(S, T):
    """Perhaps this is Theia: the missing poster is held up in front of the giant: the painted face lies exactly over the sleeping one; Ziad lets it sink; behind it the real one breathes."""
    g = H.Giant(15, 1.)
    g.light(1.)
    z = H.ziad((-.95, 2.6, .02), PI - .55)
    p = OK.sign("s32_lost.png", .66, .88, None, (0, 0, 0), O.WOOD(1))
    key((-.4, 2.2, 1.2), 1.1)

    def anim(t, lt, u):
        g.set(t, 1.2)
        k = ease(seg(u, .45, .75))
        p.location = (lerp(-.02, -.16, k), 1.65, lerp(1.32, .55, k) + .01 * math.sin(3 * t))
        p.rotation_euler = (lerp(0, -.35, k), .03 * math.sin(2 * t), .05)
        zi(T, t, z, RL, (-.46, -.42, lerp(1.30, .95, k), .1, .3), 1, yaw=0, pitch=-.15, blink=9)
        dolly(u, (.35, -1.9, 1.15), (-.05, -1.4, 1.35), (-.05, 6, 1.9), (0, 8, 2.7), 23, (.04, -.03))
        return {}
    return anim


def s_come(S, T):
    """Come on, we knock together: Burghi warms up like a boxer, ties the soup spoon as a knocker, the Moon hops up to the wall, both take a run."""
    g = H.Giant(7.6, 1.)
    g.light(.6)
    b = H.burghi()
    m = H.Moon(.24)
    sp = P.spoon((0, 0, 0), (0, 0, 0), None, 1.1)
    key((0, 2.3, .9), 1.3)

    def anim(t, lt, u):
        g.set(t, 1.)
        h = abs(math.sin(8 * t))
        bu(T, t, lt, b, -.42 + .08 * math.sin(4 * t), 2.2, lerp(.3, 1.0, seg(u, .7, .9)), z=.02 + .05 * h, look=(.4, .1), wide=.8, brow=-.4, tilt=.08 * math.sin(8 * t), arms=(1.6 + .5 * math.sin(9 * t), 1.8 - .4 * math.sin(9 * t)), blink=lt - .7)
        sp.location, sp.rotation_euler = (-.02 + .08 * math.sin(4 * t), 1.86, .95 + .05 * h), (.2, .5 + .3 * math.sin(9 * t), 0)
        m.set(t, (.66, 2.05, .26 + .30 * abs(math.sin(6.5 * t))), (-.4, .4), 1.2, lt - .9, 0, .5, sq=.12 * (1 - abs(math.sin(6.5 * t))), smile=1)
        dolly(u, (.45, -1.5, .95), (-.10, -1.35, 1.10), (.05, 2.3, .82), (.08, 2.3, .82), 21, (.05, -.05))
        return {}
    return anim


def s_knock(S, T):
    """Three knocks: the camera low behind them, the wall over them: knock, knock, knock: with every knock a ring of dust runs over the giant's face; then dust sinks, quiet; three little backs wait."""
    g = H.Giant(10, 1.)
    g.light(.95)
    z = H.ziad((-1.25, 3.2, .02), PI - .4)
    b = H.burghi()
    m = H.Moon(.26)
    D = W.Dots(320, (1, .62, .24), .7, "dst")
    q = np.random.default_rng(4).random((320, 4))
    N = [.45, .95, 1.45]

    def anim(t, lt, u):
        kn = sum(math.exp(-((lt - s) / .07) ** 2) for s in N)
        sh = sum(math.exp(-5 * (lt - s)) for s in N if lt >= s)
        g.set(t, .7, knock=.02 * sh * math.sin(38 * t))
        zi(T, t, z, (.40, -.26, 1.22, .1, .4), RR, 1, yaw=0, pitch=-.12, blink=9)
        bu(T, t, lt, b, -.30, 3.9 + .12 * kn, PI - .1, z=.02, look=(0, .5), wide=1., nod=-.10, arms=(1.2, 1.7 + .7 * kn), blink=9)
        m.set(t, (.50, 4.2 + .55 * kn, .30 + .25 * kn), (0, .4), 1, 9, 0, .7, yaw=PI, sq=.12 * kn)
        P_ = np.zeros((320, 3))
        S_ = np.zeros(320)
        for j, s in enumerate(N):
            i = slice(j * 106, j * 106 + 106)
            w = max(0, lt - s)
            a = PI * q[i, 0]
            r = min(5.5, 5.2 * w ** .55) * (.86 + .20 * q[i, 1])
            P_[i] = np.stack([.2 + r * np.cos(a), 5.55 - .25 * q[i, 2] + .05 * r ** 1.2 * 0, .5 + r * np.sin(a) - .45 * w * w * (.3 + q[i, 3])], -1)
            S_[i] = .026 * (.4 + q[i, 3]) * (w > 0) * math.exp(-.9 * w)
        D.set(P_, S_)
        dolly(u, (.4, -1.5, .75), (-.10, -1.0, .95), (.0, 6, 2.0), (.0, 7, 2.6), 20, (.03, -.03))
        return {}
    return anim


def s_silent(S, T):
    """She does not answer: straight ahead: Ziad and the Moon from the front, the wall dark behind them; the Moon's ear... it lies on the rock and listens; its light gets weak."""
    g = H.Giant(8.4, 1.)
    g.light(.5)
    z = H.ziad((-.62, 2.4, .02), .4)
    m = H.Moon(.27)
    key((0, 2.3, .9), 1.1)

    def anim(t, lt, u):
        g.set(t, .6)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), RR, 1, yaw=.50, pitch=.20, brows=-.2, blink=lt - 1.)
        m.set(t, (.46, 2.25, .36), (-.2, .3 - .6 * u), .95, lt - 1.4, lerp(.3, 1., ease(u)), lerp(.55, .10, u), roll=.25 * ease(u))
        dolly(u, (.45, -1.05, 1.0), (.12, -.55, .92), (-.05, 2.4, .95), (.05, 2.4, .85), 21, (.03, -.03))
        return {}
    return anim


def s_sleep(S, T):
    """Perhaps she is asleep: Burghi whispers, a claw at his grille; he pulls a tiny chequered blanket over one toe-rock of the giant and puts a night cap on it... the great face over him breathes."""
    g = H.Giant(9.0, 1.)
    g.light(.75)
    b = H.burghi()
    ball(H.GARNET(), None, (.62, 2.6, .16), (.46, .40, .34))
    n = 40
    x, y = np.meshgrid(np.linspace(-.72, .72, n), np.linspace(-.66, .66, n))
    r = np.sqrt((x / .50) ** 2 + (y / .44) ** 2)
    zc = .16 + .37 * np.sqrt(np.clip(1 - np.minimum(r, .99) ** 2, 0, 1))
    zc = np.maximum(zc, .05 + .03 * np.sin(9 * np.arctan2(y, x)))
    cl = K.mesh("blk", np.zeros((n * n, 3)), OK.grid(n, n), U.CREAM(), None)
    m2 = U.SAFF()
    cl.data.materials.append(m2)
    for f in cl.data.polygons:
        i, j = f.index % (n - 1), f.index // (n - 1)
        f.material_index = ((i // 5) + (j // 5)) % 2
    cp = K.empty("cap", (0, 0, 0))
    K.prim("cone", "cap", U.TEAL(), cp, loc=(0, 0, .15), radius1=.15, radius2=.01, depth=.32, vertices=40)
    ring(U.CREAM(), cp, (0, 0, 0), .15, .035)
    ball(U.CREAM(), cp, (0, 0, .33), .045)
    m = H.Moon(.20)
    key((.1, 2.3, .8), 1.2)

    def anim(t, lt, u):
        g.set(t, 1.2)
        k = ease(seg(u, .05, .40))
        A.put(cl, np.stack([.62 + x - 1.0 * (1 - k), 2.6 + y - .5 * (1 - k), np.where(np.ones_like(x) * k > .98, zc, zc * k + (1 - k) * (.75 + .08 * np.sin(5 * x + 5 * t)))], -1).reshape(-1, 3))
        c = ease(seg(u, .45, .62))
        cp.location, cp.rotation_euler = (lerp(-.1, .66, c), lerp(1.8, 2.55, c), lerp(1.0, .54, c)), (0, .25, 0)
        bu(T, t, lt, b, -.40, 2.25, .45, look=(.6, -.3), wide=.65, brow=.2, tilt=.10, nod=.08, arms=(1.2, 1.7 - .5 * c), blink=lt - .8)
        m.set(t, (.05, 1.75, .21), (.5, .2), .9, lt - 1.1, .8, .15)
        dolly(u, (-.35, -1.35, 1.0), (.30, -1.25, 1.2), (.05, 2.4, .72), (.10, 2.6, .95), 21, (-.04, .04))
        return {}
    return anim


def s_doubt(S, T):
    """Or perhaps this is not its mother: Ziad close, he does not like to say it; the lantern light on one side; behind him, out of focus... clear: the Moon's light goes out: dark."""
    g = H.Giant(9.0, 1.)
    g.light(.45)
    z = H.ziad((.32, 1.9, .02), -.25)
    m = H.Moon(.26)
    ln = U.Lantern((1.02, 1.55, 1.20), .8, 30, None, .06)
    key((.2, 1.9, 1.4), 1.)

    def anim(t, lt, u):
        g.set(t, .5)
        zi(T, t, z, (.46, -.34, 1.22, .1, .2), RR, 1, yaw=lerp(-.15, -.50, ease(seg(u, .55, .8))), pitch=.12 + .06 * u, brows=-.5, blink=lt - 1.)
        k = seg(u, .50, .85)
        m.set(t, (-.72, 2.5, .28), (.6, .5), lerp(1.2, .8, k), lt - 2., lerp(.5, 1, k), .5 * (1 - k), tear=seg(u, .7, 1.) if u > .7 else -1)
        dolly(u, (-.05, -.75, 1.35), (-.25, -.45, 1.25), (.05, 1.9, 1.25), (-.08, 1.9, 1.08), 22, (.03, -.03))
        return {}
    return anim
