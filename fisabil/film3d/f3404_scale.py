"""FILM 34, scene 4: the second party: a ram with a parrot's beak; the plank decides who is heavy.

Lines: 0 Z and this is the second party: Protoceratops | 1 B a ram with the beak of a parrot! who put that together? | 2 Z some scholars call him the sheep of that time: they found hundreds of him! | 3 B hello Proto! please, onto the scale! | 4 Z Proto here... and Velo there | 5 B Velo flew! you told me he does not fly! | 6 Z Proto is four times as heavy as he! | 7 B Velo! why do you attack something heavier than you?! | 8 Z good question; the scholars do not know either | 9 B I am with Proto! he is the innocent one here! | 10 Z but a peacemaker does not take sides, Burghi"""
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
    import gobi as Y
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Mental Floss"), (6, 6, "Wikipedia"), (8, 8, "Natural History Museum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_back)), dict(t0=g(0, .60), f=live(s_face)), dict(t0=w(1) - .3, f=live(s_beak)), dict(t0=w(2) - .3, f=live(s_flock)),
            dict(t0=w(3) - .3, f=live(s_scale)), dict(t0=w(4) - .3, f=live(s_both)), dict(t0=e(4) - .1, f=live(s_fling)), dict(t0=w(5) - .3, f=live(s_flew)),
            dict(t0=w(6) - .3, f=live(s_heavy)), dict(t0=w(7) - .3, f=live(s_why)), dict(t0=w(8) - .3, f=live(s_dont)), dict(t0=w(9) - .3, f=live(s_with)),
            dict(t0=w(10) - .3, f=live(s_sides))]


def field(look="eve34", seed=4, tent=True, k=1.2, tgt=(0, 2.2, .8)):
    """In front of the tent at sunset."""
    h = Y.dunes(look, 1., seed)
    if tent:
        Y.tent((-2.6, 8.4, 0), 1., .30)
    Y.key(k, tgt)
    return h


def s_back(S, T):
    """The orange door flies open and... a round sandy bottom with a tail comes in, backwards, tick tack on short legs; a tea bowl falls; it does not fit; it pushes; plop."""
    Y.dunes("eve34", 1., 4)
    Y.tent((0, 3.4, 0), 1.0, 0)
    Y.key(1.1, (0, 1.2, .8))
    hg = bpy.data.objects["ghg"]
    Q = Y.Proto((0, .6, 0), 0, 1.)
    b = Y.burghi()

    def anim(t, lt, u):
        hg.rotation_euler.z = -1.9
        k = ease(seg(u, .05, .55))
        w = math.sin(9 * t) * (.35 < u < .85)
        y = lerp(-.95, .28, k) + .03 * w * (u > .55)
        Q.E.location, Q.E.rotation_euler = (.0, y, .0), (0, 0, .06 * math.sin(6 * t) * (1 - k) + .05 * w)
        Q.set(t, walk=-1.6 * k if k < 1 else None, look=(.25 * math.sin(2 * t), .05), lid=.35, eye=(.3, 0), chew=1)
        bu(T, t, lt, b, -1.25, .55, .55, look=(.5, -.3), wide=1.15, brow=.6, tilt=-.12, arms=(1.3, 2.2 - .4 * abs(w)), blink=lt - 1.)
        dolly(u, (1.7, -3.3, 1.05), (.85, -3.15, .95), (-.1, .6, .75), (-.10, .4, .65), 20, (.05, -.03))
        return {}
    return anim


def s_face(S, T):
    """The second party: Proto turns his head to us: the green frill opens like a fan, two amber rings shine in the last sun; he chews, calm as a cow."""
    field()
    Q = Y.Proto((.35, 2.1, 0), 1.15, 1.)
    gr = Y.grains(180, 2)

    def anim(t, lt, u):
        gr(t, .8, 1.3)
        k = ease(seg(u, .15, .65))
        Q.set(t, look=(lerp(.35, -1.05, k), lerp(.30, -.10, k)), lid=lerp(.5, .2, k), eye=(-.2 * k, 0), chew=1)
        dolly(u, (1.35, -.75, .75), (1.05, -.05, .90), (.6, 1.9, .72), (.80, 1.75, .85), 26, (.05, -.04))
        return {}
    return anim


def s_beak(S, T):
    """A ram with the beak of a parrot! Who put that together? Burghi looks for a seam: goes round the head, taps the beak, lifts a corner of the frill; the beak goes snap an inch before his claw."""
    field()
    Q, b = Y.Proto((-.35, 2.2, 0), 1.0, 1.05), Y.burghi()

    def anim(t, lt, u):
        s = seg(u, .66, .70)
        k = ease(seg(u, .0, .5))
        Q.set(t, look=(.30 + .1 * math.sin(2 * t) + .25 * s, .10), jaw=.34 * (seg(u, .52, .66) - s), lid=.35 * (u < .6), eye=(.5, .1), breathe=1)
        bu(T, t, lt, b, lerp(1.55, 1.30, k), lerp(2.3, 1.75, k) + .10 * s, -.85, look=(-.7, -.3), wide=1.1 + .35 * s, brow=lerp(-.3, .9, s), tilt=.18 * math.sin(2.4 * t), nod=.12 * (1 - s), arms=(lerp(1.7, 1.55, k) + .9 * s, 1.2), blink=lt - 1.)
        dolly(u, (.15, -1.0, 1.15), (.75, -.95, .95), (.45, 1.9, .80), (.65, 1.8, .82), 23, (-.05, .05))
        return {}
    return anim


def s_flock(S, T):
    """The sheep of that time: from the top of a dune: a herd without end pulls through the valley, dozens of green frills like sails, small ones between the big ones, a dust of gold in the low sun."""
    h = Y.dunes("dwn34", 1., 12, flat=8, amp=2.4, c=(0, 7))
    q = random.Random(5)
    Q0 = [Y.Proto((0, 0, -9), 0, 1.) for _ in range(3)]
    M = []
    for i in range(34):                                                      # copies share the meshes
        k = i % 3
        x, y = q.uniform(-8.5, 8.5), 4.4 + 9.5 * q.random()
        s = q.choice((1., .95, 1.05, .9, .45, .5))
        M.append((clone(Q0[k].E, s), k, x, y, s, q.random()))
    Y.key(1.1, (0, 4, .8))
    gr = Y.grains(500, 4)

    def anim(t, lt, u):
        gr(t, 1.2, 1.2, ((-8, 8), (3.4, 13), (.05, 1.6)))
        for i, Q in enumerate(Q0):
            Q.set(t + i, walk=.42 * t + .25 * i, look=(.12 * math.sin(t + i), .15 * math.sin(.7 * t + 2 * i)), chew=.5)
        for e, k, x, y, s, r in M:
            xx = ((x + .42 * t * s ** .5 + 9) % 18) - 9
            e.location = (xx, y, h(xx, y))
            e.rotation_euler = (0, 0, PI / 2 + .25 * math.sin(3 * r + .3 * t))
        dolly(u, (-2.6, -1.2, 1.9), (.4, -1.5, 2.9), (-.5, 7, .9), (.3, 8, .8), 21, (-.05, .05))
        return {}
    return anim


def clone(E, s=1.):
    """A linked copy of an animal: same meshes, and it follows the pose of the original."""
    R = K.empty("cln", (0, 0, 0))
    R.scale = (s,) * 3

    def go(o, par):
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        c.parent, c.matrix_parent_inverse = par, o.matrix_parent_inverse.copy()
        for k in ("location", "rotation_euler", "scale"):
            t_ = c.constraints.new({"location": "COPY_LOCATION", "rotation_euler": "COPY_ROTATION", "scale": "COPY_SCALE"}[k])
            t_.target, t_.owner_space, t_.target_space = o, "LOCAL", "LOCAL"
        for q in o.children:
            go(q, c)
    for q in E.children:
        go(q, R)
    return R


def s_scale(S, T):
    """Onto the scale, please! Burghi bows and shows the way with his hat: a long plank on a copper drum; Proto smells at it, puts one foot on it, looks at Burghi; Burghi pushes him from behind with his whole body."""
    field()
    p = Y.Plank((.35, 2.4, 0))
    Q, b = Y.Proto((-2.2, 2.4, 0), PI / 2, .95), Y.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .42, .95))
        a = -.262
        x = lerp(-2.15, -1.15, k)
        p.set(a)
        up = seg(k, .35, .8)
        Q.E.location = (x, 2.4, .17 * up)
        Q.set(t, walk=1.3 * k if 0 < k < 1 else None, look=(lerp(.0, -.4, seg(u, .2, .3)) * (1 - seg(u, .4, .5)), lerp(.45, .05, seg(u, .15, .4))), lid=.3, chew=.6, pitch=-.12 * up)
        q = seg(u, .34, .46)
        bu(T, t, lt, b, lerp(.1, x - 1.05, 0) if u < .34 else lerp(.1, -3.25 + (x + 2.15), q), lerp(1.55, 2.4, q), lerp(-.35, PI / 2 - .35, q), look=(-.4 * (1 - q), -.2), wide=1.1, brow=.3 - .9 * q, tilt=lerp(.1, .0, q), nod=.20 * math.sin(PI * seg(u, .02, .24)) + .10 * q, arms=(1.6 + .9 * (u < .3), lerp(2.2, 1.6, q)), blink=lt - 1.)
        dolly(u, (.9, -1.7, 1.05), (-.55, -1.75, 1.15), (-.5, 2.3, .65), (-1.3, 2.4, .70), 23, (.04, -.05))
        return {}
    return anim


def s_both(S, T):
    """Proto here... and Velo there: Ziad between them like a referee points at the left end, where Proto sits as heavy as a sack; Velo walks up the slope to the high end with small quick steps."""
    field()
    p = Y.Plank((.0, 2.4, 0))
    Q, R = Y.Proto((-1.15, 2.4, 0), PI / 2, .9), Y.Raptor((1.2, 2.4, 0), -PI / 2, .85)
    z = Y.ziad((.0, 3.15, 0), 0)

    def anim(t, lt, u):
        p.set(-.262)
        Q.E.location.z, Q.E.rotation_euler = .15, (0, 0, PI / 2)
        Q.set(t, crouch=.16, look=(-.5, 0), lid=.4, chew=1)
        k = seg(u, .42, .92)
        x = lerp(2.75, 1.25, ease(k))
        zz = p.top(x) if x < 1.6 else .0
        R.E.location = (x, 2.4, lerp(0, .83, seg(x, 1.9, 1.5) if x > 1.5 else 1) if x > 1.5 else zz)
        R.set(t, walk=2.4 * k if k < 1 else None, look=(.4 * (k >= 1), 0), jaw=.05, lid=.15)
        q = ease(seg(u, .40, .52))
        zi(T, t, z, (lerp(.30, .62, q), -.25, lerp(.95, 1.30, q), .1, .9), (lerp(-.62, -.30, q), -.25, lerp(1.30, .95, q), .1, .9), 1, yaw=lerp(-.45, .45, q), pitch=.08, brows=.35, blink=lt - .9)
        dolly(u, (-.9, -2.0, 1.25), (.65, -2.0, 1.15), (-.35, 2.5, .95), (.30, 2.5, .95), 23, (-.04, .04))
        return {}
    return anim


def s_fling(S, T):
    """Proto sits down properly, plonk: the other end shoots up: Velo leaves this world, straight as a rocket, feathers flat, claws spread, smaller and smaller into the teal sky; a feather stays behind."""
    field(tent=False)
    p = Y.Plank((.0, 2.4, 0))
    Q, R = Y.Proto((-1.15, 2.4, 0), PI / 2, .9), Y.Raptor((1.25, 2.4, 0), -PI / 2, .85)
    fe, _ = P.feather(.26, .035, "mid")
    b = Y.burghi()

    def anim(t, lt, u):
        k = seg(u, .10, .20)
        p.set(lerp(.10, -.262, k ** 2))
        Q.E.location.z, Q.E.rotation_euler = lerp(.36, .15, k), (0, 0, PI / 2)
        Q.set(t, crouch=.16 * k, look=(-.3, -.25 * seg(u, .3, .6)), lid=.4, chew=1)
        v = seg(u, .17, 1.)
        R.E.location = (1.25 + .5 * v, 2.4 + 2.5 * v, lerp(.30, .84, k) if v == 0 else .84 + 13 * v ** .9)
        R.E.rotation_euler = (-.7 * min(1, 5 * v), 4 * v, -PI / 2 + 7 * v)
        R.set(t, look=(0, .3), jaw=.5 * (v > 0), lid=0, arms=((-1.2, -.6, 1.0),) * 2 if v > 0 else ((0, 0, 0),) * 2, legs=((.6, .3), (-.4, .6)) if v > 0 else None, breathe=2)
        fe.location, fe.rotation_euler = (1.2 + .35 * math.sin(3.4 * t), 2.2, lerp(2.4, 1.1, seg(u, .3, 1.)) if u > .3 else -3), (.3 + .4 * math.sin(3.4 * t), .5 * math.cos(3.4 * t), .4)
        bu(T, t, lt, b, .15, 3.4, 0, look=(.35, lerp(-.1, 1., seg(u, .2, .4))), wide=1.35, brow=1., nod=-.25 * seg(u, .2, .4), arms=(1.6, 1.6), blink=9)
        dolly(u, (.55, -1.5, .8), (.35, -2.2, .45), (.35, 2.4, .9), (.45, 2.9, 2.0), 20, (.03, -.08))
        return {}
    return anim


def s_flew(S, T):
    """Velo flew! You told me he does not fly! Burghi pulls at Ziad's sleeve and points straight up; both look up; a small shadow gets bigger on the sand between them; both take a step back: paf."""
    field()
    b, z = Y.burghi(), Y.ziad((-.75, 2.4, 0), .35)
    R = Y.Raptor(s=.85)
    sh = cyl(mat("w_shd", (.16, .085, .03), 1.), None, (.12, 1.55, .035), .3, .002, n=60)
    D = W.Dots(300, (.84, .58, .26), .2, "paf")
    r = np.random.default_rng(9).random((300, 4))

    def anim(t, lt, u):
        k = seg(u, .55, .84)
        v = seg(u, .84, 1.)
        sh.scale = (max(.001, k * 1.1), max(.001, .6 * k), 1)
        R.E.location, R.E.rotation_euler = (.12, 1.55, lerp(7, -.38, seg(u, .74, .84))), (0, 0, .8)
        R.set(t, look=(0, -.2), jaw=.4 * (v < .4), lid=0 if v < .5 else .6, legs=((-1.2, 1.2), (-.9, 1.0)), arms=((.2, .2, 1.),) * 2)
        D.set(np.stack([.12 + 2.4 * (r[:, 0] - .5) * v ** .5, 1.55 + 1.8 * (r[:, 1] - .5) * v ** .5, .05 + 1.1 * r[:, 2] * v * (1.3 - v)], -1), .022 * r[:, 3] * (0 < v < 1) * (1 - v))
        q = ease(seg(u, .60, .74))
        bu(T, t, lt, b, .55 + .30 * q, 2.35, -.5, look=(-.6 + .5 * q, .5 - .9 * q), wide=1.2, brow=lerp(-.8, .9, q), tilt=.10 * math.sin(6 * t) * (1 - q), arms=(1.6 + .3 * abs(math.sin(7 * t)), 2.7), blink=lt - 1.2)
        z.location.x = -.75 - .30 * q
        zi(T, t, z, RL, RR, 1, yaw=lerp(.35, .55, q), pitch=lerp(-.32, .25, q), brows=.7, blink=lt - .8)
        dolly(u, (.25, -1.9, 1.05), (-.05, -1.7, 1.15), (-.1, 2.3, 1.15), (-.05, 2.2, .85), 21, (.05, -.04))
        return {}
    return anim


def s_heavy(S, T):
    """Four times as heavy: on a big brass balance: Proto on one pan; on the other Velo... the beam does not move; a second, a third, a fourth Velo climb on: now it is level; all four look proud."""
    P.air("eve34", 1.)
    K.terrain("gd", Y.SANDM(0), (60, 60), 60, lambda x, y: .10 * K.fbm(x * .3, y * .3, 2, 3) - .02).location = (0, 14, 0)
    Y.key(1.3, (0, 3.4, 1.2))
    E = K.empty("bal", (0, 3.6, 0))
    V.lathe("bal", [(.55, 0), (.55, .06), (.20, .12), (.07, .25), (.06, 2.2), (.10, 2.3), (0, 2.36)], U.GOLD(), E, n=70)
    bm = K.empty("bbm", (0, 0, 2.24), E)
    K.tube("bbm", [(-1.75, 0, 0), (-.9, 0, .05), (0, 0, .10), (.9, 0, .05), (1.75, 0, 0)], .045, U.GOLD(), bm, [.7, 1, 1.3, 1, .7])
    PN = []
    for q in (-1, 1):
        e = K.empty("bpn", (q * 1.75, 0, 0), bm)
        for a in (.5, 2.6, 4.7):
            K.tube("bch", [(0, 0, 0), (.80 * math.cos(a), .52 * math.sin(a), -1.55)], .009, U.GOLD(), e)
        V.lathe("bpn", [(0, -1.60), (.70, -1.58), (.92, -1.52), (.94, -1.50), (.70, -1.55), (0, -1.57)], H.COPPER(), e, n=80, sy=.66)
        PN.append(e)
    Q = Y.Proto((-.05, .05, -1.55), 1.35, .72, par=PN[0])
    RS = [Y.Raptor((x, y, -1.55), r, .62, par=PN[1], coat=1300) for x, y, r in ((.28, -.12, -1.2), (-.05, .16, -1.35), (-.38, -.14, -.9), (.45, .18, -1.6))]

    def anim(t, lt, u):
        n = [seg(u, .08 + .17 * i, .17 + .17 * i) for i in range(4)]
        w = sum(1 for x in n if x >= 1) + sum(x for x in n if 0 < x < 1) * .3
        a = -.20 * (1 - ease(min(1, max(0, u - .60) / .16)) * .97) if w >= 3.2 else -.20 + .012 * w
        a += .012 * math.sin(7 * t) * math.exp(-3 * abs(u - .78))
        bm.rotation_euler.y = a
        for e in PN:
            e.rotation_euler.y = -a
        Q.set(t, crouch=.10, look=(-.35 + .1 * math.sin(t), 0), lid=.35, chew=1)
        for R, k, i in zip(RS, n, range(4)):
            h = (1 - k) ** 2 * 1.5
            R.E.location.z = -1.55 + h
            R.E.scale = ((.62 if k > 0 else .0001),) * 3
            R.set(t + i, crouch=.10 * math.sin(PI * k) if k < 1 else 0, look=(.5 + .15 * math.sin(2 * t + i) - .3 * i * .3, -.1), lid=.15, jaw=.10 * abs(math.sin(4 * t + i)) * (u > .8))
        dolly(u, (.9, -1.4, 1.2), (-.1, -1.9, 1.55), (.2, 3.6, 1.2), (0, 3.6, 1.25), 22, (.05, -.04))
        return {}
    return anim


def s_why(S, T):
    """Why do you attack something heavier than you?! Burghi stands before Velo, claws on his hips like a mother; Velo looks at his own feet, scratches a line in the sand, looks at the sky."""
    field()
    R, b = Y.Raptor((-.35, 2.1, 0), .95), Y.burghi()

    def anim(t, lt, u):
        q = seg(u, .55, .66)
        R.set(t, look=(.15 - .55 * q, lerp(.55, -.50, ease(q))), lid=.35 - .2 * q, eye=(.5 * q, .5 * q), legs=((0, 0), (-.25 + .20 * math.sin(5 * t) * (u < .55), .30)), jaw=.02, crouch=.02, tail=(0, 0))
        bu(T, t, lt, b, 1.05, 1.85, -.95, look=(-.55, -.35), wide=.9, brow=-.95, tilt=.05 * math.sin(9 * t), nod=.10 + .05 * math.sin(9 * t), arms=(1.35, 1.35 + .35 * abs(math.sin(5 * t))), blink=lt - 1.)
        dolly(u, (.05, -1.15, .75), (.45, -1.05, .95), (.35, 2.0, .72), (.30, 2.0, .80), 22, (.04, -.05))
        return {}
    return anim


def s_dont(S, T):
    """Good question! The scholars do not know either: five of them stand in a row on the crest, each with another drawing: hungry, frightened, a mistake, a quarrel; one after the other they shrug; Ziad too."""
    h = Y.dunes("eve34", 1., 4)
    Y.key(1.2, (0, 2.8, 1.))
    z = Y.ziad((-1.15, 1.95, 0), .45)
    FO = [folk(k, (0, 0, 0), 0, .95) for k in ("expert1", "clerk1", "mason", "clerk2")]
    X = [(-.25, 3.5), (.55, 3.35), (1.35, 3.5), (2.15, 3.7)]

    def anim(t, lt, u):
        for i, (F, (x, y)) in enumerate(zip(FO, X)):
            k = math.sin(PI * seg(u, .30 + .13 * i, .52 + .13 * i))
            F.R.location, F.R.rotation_euler = (x, y, h(x, y) + .02), (0, 0, -.12 - .10 * i)
            F.pose(t, look=(.2 * math.sin(t + i), .3 * k), wide=.5 * k, brow=.8 * k, tilt=.12 * k, a=(.52, -.10 - .1 * k, .62 + .25 * k), b=(-.52, -.10 - .1 * k, .62 + .25 * k), blink=lt - 1 - .3 * i)
        s = math.sin(PI * seg(u, .72, .98))
        zi(T, t, z, (.42 + .1 * s, -.28, .98 + .28 * s, .1 + .5 * s, .9), (-.42 - .1 * s, -.28, .98 + .28 * s, .1 + .5 * s, .9), 1, yaw=.25, tilt=.10 * s, brows=.7 * s, blink=lt - .9)
        dolly(u, (-.5, -1.7, 1.35), (.15, -1.35, 1.25), (-.1, 2.8, 1.0), (.20, 2.9, 1.0), 24, (-.04, .04))
        return {}
    return anim


def s_with(S, T):
    """I am with Proto! He is the innocent one! Burghi throws both arms round the thick neck, cheek on the frill; Proto goes on chewing: he chews on Burghi's sash."""
    field()
    Q, b = Y.Proto((-.15, 2.35, 0), .55, 1.05), Y.burghi(sash=True)
    ss = K.tube("sst", [(0, 0, 0), (0, 0, -.1), (0, 0, -.2), (0, 0, -.3)], .022, K.pbr("w_ssh", (.020, .20, .095), .6, bump=.3, bscale=60, coat=.1))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25))
        w = .06 * math.sin(5 * t)
        Q.set(t, look=(.10 + w, .05), lid=.45, eye=(.4, .2), chew=1)
        bu(T, t, lt, b, lerp(1.5, .93, k), 1.90, -1.05, z=.0, look=(-.4, .1), wide=1.0, brow=.75, tilt=-.20 * k + w, arms=(1.75, 2.0), blink=(lt - 1.5) if u < .7 else lt - .7 * 3)
        g_ = Vector((.42, 1.42, .52))
        A.pts(ss, [(.80, 1.62, .46), (.70, 1.52, .36), (.56, 1.45, .40), (g_.x, g_.y, g_.z + .01 * math.sin(8 * t))])
        dolly(u, (.55, -.95, .85), (.70, -.55, .90), (.35, 2.0, .75), (.45, 1.9, .74), 23, (-.05, .05))
        return {}
    return anim


def s_sides(S, T):
    """But a peacemaker does not take sides: Ziad pulls Burghi back by his wheel to the exact middle: a line in the sand, left Proto, right Velo, both look at him; Burghi balances on the line and nearly tips over to Proto."""
    field()
    Q, R = Y.Proto((-1.35, 2.7, 0), .75, .95), Y.Raptor((1.25, 2.5, 0), -.75, .95)
    b, z = Y.burghi(), Y.ziad((.62, 3.35, 0), -.15)
    K.tube("lin", [(.02 * math.sin(3 * i), .2 + .45 * i, .022) for i in range(9)], .022, mat("w_lin", (.93, .78, .46), .9))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .35))
        a = .17 * math.sin(2.6 * t) * seg(u, .4, .5) - .22 * ease(seg(u, .78, .98))
        x = lerp(-.62, .0, k)
        bu(T, t, lt, b, x, 2.15, 0, look=(-.7 * seg(u, .75, .85), -.1), wide=1.15, brow=.5, tilt=-.8 * a, arms=(2.1 - 1.2 * a, 2.1 + 1.2 * a), blink=lt - 1.1)
        b.rotation_euler = (0, a, 0)
        Q.set(t, look=(.10, 0), lid=.35, chew=1)
        R.set(t, look=(-.10, .05), jaw=.05, lid=.2)
        zi(T, t, z, RL, (lerp(-.42, -.46, k), -.42, lerp(1.10, 1.15, k), .1, .4), 1, yaw=-.2, pitch=.15, brows=-.3, blink=lt - .9)
        dolly(u, (.5, -1.9, 1.35), (.0, -2.1, 1.05), (0, 2.6, .85), (0, 2.6, .85), 23, (.04, -.03))
        return {}
    return anim
