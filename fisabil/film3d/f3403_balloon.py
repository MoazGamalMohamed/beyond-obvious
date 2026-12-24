"""FILM 34, scene 3: the cinema monster loses its air; behind it stands a bird of prey as big as a turkey.

Lines: 0 B Velociraptor! I saw him in the cinema! all under the table! | 1 Z this is the cinema monster; the real one is a little smaller | 2 B a little?! this is a turkey! | 3 Z yes, he is as big as a turkey | 4 B and he has feathers too! | 5 Z feathers left their trace on the bone of the arm | 6 B so he flies! | 7 Z he does not fly; but he runs as fast as a car in town | 8 B I shall call him Velo! sit down Velo, and do not scratch my office!"""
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
SOURCES = [(3, 3, "Natural History Museum"), (5, 5, "Natural History Museum"), (7, 7, "Natural History Museum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_door)), dict(t0=g(0, .45), f=live(s_under)), dict(t0=w(1) - .3, f=live(s_valve)), dict(t0=e(1) - .1, f=live(s_pss)),
            dict(t0=w(2) - .3, f=live(s_turkey)), dict(t0=w(3) - .3, f=live(s_size)), dict(t0=w(4) - .3, f=live(s_feathers)), dict(t0=w(5) - .3, f=live(s_knobs)),
            dict(t0=w(6) - .3, f=live(s_flies)), dict(t0=w(7) - .3, f=live(s_run)), dict(t0=w(8) - .3, f=live(s_velo))]


def office(k=1., look="nit34", desk=True):
    """The tent with the desk and tea."""
    d = Y.inside(k, look=look)
    if desk:
        e = d["e"] = L.desk(None, (0, 1.75, 0))
        d["f"] = Y.file_(e, (-.05, -.04, .742), .85, .06, "s34_file.png")
        d["b"] = [Y.bowl(e, (.42, -.08, .742), 1.1), Y.bowl(e, (-.44, .02, .742), 1.1)]
    return d


def live_(d, t, q=0.):
    """The fire flickers, the lamp swings; q shakes the tea."""
    d["st"].data.energy = 30 * (1 + .25 * math.sin(9 * t) + .15 * math.sin(23 * t))
    d["lan"].rotation_euler = (.05 * math.sin(1.7 * t) + .12 * q * math.sin(9 * t), .06 * math.sin(1.3 * t), 0)
    for i, b in enumerate(d.get("b", [])):
        b.location.z = .742 + .02 * q * abs(math.sin(17 * t + i))
        b.rotation_euler.x = .10 * q * math.sin(23 * t + 2 * i)


def s_door(S, T):
    """The dunes at sunset; the tent, tiny; a huge head with a hundred teeth bends down over the roof, an eye like a plate looks in through the crown; every step makes the ground jump."""
    Y.dunes("eve34", 1., 4, flat=8)
    Y.tent((-.3, 5.6, 0), .92, .05)
    Y.key(1.2, (0, 4.5, 2))
    F = Y.Film((3.7, 7.6, -.1), -1.15, 3.6)
    gr = Y.grains(220, 7)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .75))
        F.R.E.location.x = lerp(6.2, 3.5, k)
        F.set(t, 1., walk=1.1 * k, look=(-.15, .35 * k), jaw=.18 + .40 * abs(math.sin(2.2 * t)) * (u > .35), lid=.05)
        gr(t, .8, 1.8)
        j = .035 * abs(math.sin(PI * 3 * k * 1.1)) * (k < 1)
        dolly(u, (-3.0, -3.2, .55 + j), (-1.9, -2.2, .75 + j), (.4, 5.4, 1.9), (.7, 5.6, 2.2), 21, (-.08, .05))
        return {}
    return anim


def s_under(S, T):
    """All under the table! The desk from below: Burghi squeezed in between the drawers with a tea bowl for a helmet, his hat in his arms; Ziad bends down and looks at him upside down."""
    d = office()
    b, z = Y.burghi(hat=False), Y.ziad((.98, 1.55, 0), -.95)
    bo = Y.bowl(bpy.data.objects["b_head"], (0, .03, .47), 4.6, False)
    bo.rotation_euler = (PI, .12, 0)
    f = Y.felt(None, .8)

    def anim(t, lt, u):
        q = max(0, math.sin(5.2 * t)) ** 6
        live_(d, t, q)
        k = ease(seg(u, .0, .25))
        bu(T, t, lt, b, .0, lerp(2.4, 1.52, k), 0, z=-.52, look=(.4 * math.sin(6 * t), .3), wide=1.35, brow=1., tilt=.06 * math.sin(26 * t), arms=(2.2, 2.2), blink=lt - 1.3)
        b.scale = (.80,) * 3
        f.location, f.rotation_euler = (.0, 1.20, .16 + .01 * math.sin(20 * t)), (.5, 0, .1)
        zi(T, t, z, RL, RR, 1, yaw=-.45, pitch=.45, tilt=.3, brows=.2, lean=.3, blink=lt - .9)
        dolly(u, (-.75, -1.25, .85), (-.25, -1.20, .75), (.15, 1.6, .82), (.20, 1.6, .85), 20, (.06, -.05))
        return {}
    return anim


def s_valve(S, T):
    """This is the cinema monster: Ziad stands beside the huge glossy flank, knocks on it: rubber; there is a valve with a plug; he takes the plug between two fingers and smiles."""
    Y.dunes("eve34", 1., 4, flat=8)
    Y.key(1.2, (0, 2.2, 1.4))
    F = Y.Film((.95, 2.9, -.35), PI / 2 + .1, 3.0)
    z = Y.ziad((-.62, 1.55, 0), .55)

    def anim(t, lt, u):
        kn = max(0, math.sin(11 * t)) * (.12 < u < .42)
        F.set(t, 1. - .06 * kn, look=(.1, 0), jaw=.2, lid=.1)
        k = ease(seg(u, .45, .7))
        zi(T, t, z, (lerp(.40, .52, k), lerp(-.34, -.10, k) - .04 * kn, lerp(1.28, 1.36, k), .1, .5), RR, 1, yaw=lerp(.55, -.25, ease(seg(u, .60, .8))), pitch=-.05, brows=.35, blink=lt - 1.)
        dolly(u, (-1.65, -1.1, 1.25), (-1.05, -.60, 1.45), (.2, 2.4, 1.55), (-.15, 2.2, 1.48), 21, (-.05, .04))
        return {}
    return anim


def s_pss(S, T):
    """Pssssss: the plug flies out; the monster goes round in circles over the dunes like a balloon that is let go, thinner and thinner, folds of rubber, and drops as a wet green rag."""
    Y.dunes("eve34", 1., 4, flat=9)
    Y.key(1.2, (0, 3, 1.4))
    F = Y.Film((0, 5, 0), 0, 1.7)
    D = W.Dots(160, (.95, .80, .52), .35, "pss")
    r = np.random.default_rng(3).random((160, 4))

    def anim(t, lt, u):
        k = seg(u, .02, .80)
        a = 9.5 * k ** 1.2
        R_ = 2.0 * (1 - .75 * k)
        x, y, zz = R_ * math.sin(a), 4.2 - 1.3 * k + R_ * .8 * math.cos(a), .4 + 2.0 * math.sin(PI * min(1, k * 1.05)) + .5 * math.sin(3 * a) * (1 - k)
        q = seg(u, .80, .88)
        air = lerp(1., .22, k)
        F.R.E.location = (x, y, lerp(max(zz, .1), -.55, q ** 2))
        F.R.E.rotation_euler = (.8 * math.sin(1.7 * a) * (1 - q), .9 * math.sin(1.3 * a) * (1 - q), -a - 1.2)
        F.R.E.scale = (lerp(1.7, 1.15, k),) * 3
        F.set(t, air, look=(.3 * math.sin(9 * t), 0), jaw=.55, lid=.0, legs=((.6 * math.sin(12 * t) * (1 - q), .4), (-.6 * math.sin(12 * t) * (1 - q), .5)))
        F.R.B.scale = (1, 1, lerp(1 - .45 * (1 - air), .16, q))
        c, s = math.cos(-a - 1.2), math.sin(-a - 1.2)
        v = (r[:, 0] + 3 * t) % 1
        P_ = np.array((x, y, zz + 1.0)) + np.stack([(-s * 0 + c * 0) + (r[:, 1] - .5) * v + s * -1.6 * v, c * 1.6 * v + (r[:, 2] - .5) * v, (r[:, 3] - .5) * v], -1)
        D.set(P_, .020 * (1 - v) * (0 < k < 1))
        dolly(u, (-.4, -1.7, 1.5), (.2, -1.3, 1.10), (0, 4.4, 1.8), (.2, 3.2, .60), 20, (-.10, .06))
        return {}
    return anim


def s_turkey(S, T):
    """A little?! Under the green rag something moves; out comes a small bird of prey with a rusty coat, shakes itself, sneezes: Burghi bends down to it with his hat held like a shield: this is a turkey!"""
    Y.dunes("eve34", 1., 4)
    Y.key(1.2, (0, 2, .7))
    F = Y.Film((1.3, 3.4, -.62), 1.3, 1.15)
    F.set(0, .22, jaw=.4)
    F.R.B.scale = (1, 1, .16)
    R, b = Y.Raptor((.2, 2.3, 0), -.5), Y.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .0, .30))
        sh = math.sin(38 * t) * (.30 < u < .42)
        R.E.location = (lerp(1.05, .25, k), lerp(2.9, 2.05, k), 0)
        R.E.rotation_euler.z = lerp(-1.1, -.55, k) + .10 * sh
        R.set(t, walk=1.0 * k if k < 1 else None, look=(-.35 + .25 * sh, .12 - .3 * (u > .6)), jaw=.05 + .35 * (.55 < u < .62), lid=.1 + .3 * (u > .8), arms=((.25 * sh, 0, .3 * abs(sh)),) * 2)
        bu(T, t, lt, b, -.92, 2.05, .42, look=(.55, -.5), wide=1.25, brow=.8, tilt=.12, nod=.16, arms=(1.2, lerp(2.4, 1.7, u)), blink=lt - 1.2)
        dolly(u, (.6, -1.25, .55), (-.15, -1.15, .85), (-.1, 2.1, .62), (-.2, 2.1, .66), 21, (.05, -.04))
        return {}
    return anim


def s_size(S, T):
    """As big as a turkey: Velo stands on a wooden box beside Ziad's knee; a measuring stick of brass beside him: his hip comes to the knee, his head to the belt; he looks at the stick as if it were food."""
    Y.dunes("eve34", 1., 4)
    Y.key(1.2, (0, 2, .8))
    R, z = Y.Raptor((.42, 2.05, 0), -.95), Y.ziad((-.45, 2.25, 0), .2)
    st = K.empty("mst", (1.12, 2.35, 0))
    box(U.GOLD(), st, (0, 0, .95), (.06, .03, 1.9))
    for i in range(1, 19):
        box(O.INK(), st, (-.012 if i % 5 else 0, -.017, .1 * i), (.030 if i % 5 else .058, .004, .010), bevel=0)

    def anim(t, lt, u):
        k = seg(u, .5, .62)
        R.set(t, look=(lerp(-.2, .75, ease(k)), .10 + .06 * math.sin(3 * t)), jaw=.30 * max(0, math.sin(PI * seg(u, .72, .85))), lid=.15, tail=(0, 0), breathe=1.5)
        zi(T, t, z, (.48, -.22, .98, .4, .3), RR, 1, yaw=.25, pitch=.22, brows=.3, blink=lt - .8)
        dolly(u, (-.85, -1.6, 1.15), (.30, -1.45, .85), (.1, 2.1, .85), (.2, 2.1, .72), 21, (-.05, .04))
        return {}
    return anim


def s_feathers(S, T):
    """And he has feathers too! Close: a claw of Burghi strokes the wing: the fan opens, rust with dark bars, a comb of light goes through it; the head turns round at once: do not touch."""
    Y.dunes("eve34", 1., 4)
    Y.key(1.35, (0, 1.9, .6))
    R, b = Y.Raptor((.05, 1.9, 0), 1.25, 1.25), Y.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .15, .45))
        q = ease(seg(u, .66, .76))
        R.set(t, look=(lerp(.05, -1.15, q), .15 * q), jaw=.45 * q, lid=.25 * (1 - q), arms=((-.35 - .75 * k, -.5 * k, .9 * k), (0, 0, 0)))
        bu(T, t, lt, b, -.55 - .25 * q, 2.75, .15, look=(.5, -.55), wide=1.0 + .4 * q, brow=.6, tilt=.12 * (1 - q), arms=(lerp(1.4, 1.75, k) - .8 * q, 1.1), blink=lt - 1.4)
        dolly(u, (.75, -.95, .85), (.30, -.75, .95), (.25, 1.8, .68), (.20, 1.8, .80), 23, (.05, -.05))
        return {}
    return anim


def s_knobs(S, T):
    """The trace on the bone: an arm bone as long as a boat floats in the warm dark: six little knobs in a row; out of every knob grows, one after the other, a feather: tick, tick, tick."""
    P.air("nit34", .5)
    O.stars(160, big=1.2)(0)
    m = Y.BONE()
    E = K.empty("uln", (0, 3.0, 1.25))
    K.tube("uln", [(-1.5, 0, .10), (-1.2, 0, .06), (-.6, 0, -.02), (.2, 0, -.05), (1.0, 0, .0), (1.45, 0, .05)], .13, m, E, [1.7, 1.3, .95, .9, 1.0, 1.35])
    ball(m, E, (-1.55, 0, .12), (.24, .20, .22))
    ball(m, E, (1.5, 0, .05), (.19, .17, .17))
    X = [-.95 + .36 * i for i in range(6)]
    FE = []
    for i, x in enumerate(X):
        ball(m, E, (x, -.06, .095), (.055, .05, .045))
        f, _ = P.feather(1.35, .13, "mid" if i % 2 else "dark", E, (x, -.06, .11), (0, 0, 0))
        FE.append((f, x))
    K.light("AREA", (-2, -.6, 3.2), 130, (1, .82, .54), 1., (0, 3, 1.4)).visible_glossy = False
    K.light("AREA", (2.6, 4.4, 2.6), 150, (.45, 1, .78), 1., (0, 3, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        E.rotation_euler = (.10 * math.sin(.9 * t), .05 * math.sin(.7 * t), .06)
        for i, (f, x) in enumerate(FE):
            k = seg(u, .34 + .075 * i, .46 + .075 * i)
            j = k * (1 + .35 * math.sin(PI * k))
            f.scale = (max(.0001, j),) * 3
            f.rotation_euler = (PI / 2 - .20 + .06 * math.sin(2.4 * t + i), 0, -.30 - .05 * i)
        dolly(u, (-1.5, .1, 1.55), (.3, -1.1, 1.75), (-.7, 3, 1.35), (.0, 3, 1.75), 24, (-.06, .05))
        return {}
    return anim


def s_flies(S, T):
    """So he flies! Burghi throws him up with both claws: Velo rises, hangs, beats his small wings like mad, looks down, looks at us... and falls: paf, a cloud of sand and one feather."""
    Y.dunes("eve34", 1., 4)
    Y.key(1.2, (0, 2, 1.))
    R, b = Y.Raptor(s=.95), Y.burghi()
    D = W.Dots(300, (.84, .58, .26), .2, "paf")
    r = np.random.default_rng(9).random((300, 4))
    fe, _ = P.feather(.24, .03, "mid")

    def anim(t, lt, u):
        k = seg(u, .16, .72)
        z_ = 1.35 + 1.7 * (1 - (2 * min(1, k * 1.15) - 1) ** 2) if k < .87 else 0
        z_ = lerp(.75, 1.35, ease(seg(u, 0, .16))) if u < .16 else 1.35 + 2.2 * math.sin(PI * k) ** .7 - 1.35 * k ** 3 if k < 1 else 0
        f = math.sin(34 * t)
        R.E.location, R.E.rotation_euler = (.32, 2.1, max(0, z_ - .55)), (0, 0, -.9)
        R.set(t, look=(-.4 * (.35 < k < .8), .35 * (.35 < k < .7)), jaw=.35 * (k > .5), lid=0, arms=((-.5 + .7 * f, -.4, .9), (-.5 + .7 * f, -.4, .9)) if 0 < k < 1 else ((.3, 0, .8),) * 2, legs=((.5 + .4 * f, .3), (.4 - .4 * f, .4)) if k < 1 else ((-1.2, 1.2), (-1.0, .9)))
        R.B.location.z = .62 if k < 1 else .22
        q = seg(u, .72, .98)
        D.set(np.stack([.32 + 2.2 * (r[:, 0] - .5) * q ** .5, 2.0 + 1.6 * (r[:, 1] - .5) * q ** .5, .05 + 1.1 * r[:, 2] * q * (1.3 - q)], -1), .022 * r[:, 3] * (0 < q < 1) * (1 - q))
        fe.location, fe.rotation_euler = (.1 + .25 * math.sin(4 * t), 1.8, lerp(2.6, .9, seg(u, .55, 1.))), (.3 + .4 * math.sin(4 * t), .5 * math.cos(4 * t), .5)
        bu(T, t, lt, b, -.45, 2.5, .25, look=(.5, lerp(-.2, .9, math.sin(PI * min(1, k)))), wide=1.2, brow=.7 if k > .5 else .1, nod=-.18 * math.sin(PI * min(1, k)), arms=(2.5, 2.5) if u < .5 else (1.6, 1.6), blink=9)
        dolly(u, (-.35, -2.0, .75), (.10, -1.75, 1.15), (.0, 2.1, 1.0 + .7 * math.sin(PI * min(1, k))), (.1, 2.1, .85), 20, (.04, -.05))
        return {}
    return anim


def s_run(S, T):
    """He runs as fast as a car in town: a road of sand between dunes; a small rusty car with Burghi at the wheel and Velo beside it, neck stretched out, feathers flat; he overtakes, looks back; dust."""
    h = Y.dunes("noon34", 1., 9, flat=7)
    Y.key(1.1, (0, 2.4, .8))
    b = Y.burghi()
    E = K.empty("car", (0, 0, 0))
    m = K.pbr("w_car", (.030, .22, .13), .3, coat=1.)
    K.prim("uv_sphere", "car", m, E, loc=(0, 0, .52), scale=(1.05, .46, .30), segments=60, ring_count=36)
    box(m, E, (-.05, 0, .44), (1.7, .86, .26), bevel=.10)
    box(mat("w_seat", (.36, .16, .05), .8), E, (-.25, 0, .80), (.10, .6, .42), bevel=.04)
    WH = [cyl(mat("w_tyr", (.020, .018, .014), .8), E, (x, y, .24), .24, .14, (PI / 2, 0, 0), bevel=.03) for x in (-.62, .62) for y in (-.45, .45)]
    for o in WH:
        ring(U.GOLD(), o, (0, 0, .075), .13, .018)
        ring(U.GOLD(), o, (0, 0, -.075), .13, .018)
    for y in (-.24, .24):
        ball(U.GOLD(), E, (.98, y, .56), .085)
    ring(O.WOOD(1), E, (.22, 0, .98), .15, .014, (0, .9, 0))
    R = Y.Raptor(rot=PI / 2)
    D = W.Dots(420, (.86, .60, .28), .2, "dus")
    r = np.random.default_rng(2).random((420, 4))
    TU = [ball(mat("w_bsh2", (.10, .17, .045), .9), None, (0, 0, 0), .16) for _ in range(12)]

    def anim(t, lt, u):
        x = lerp(-.9, 1.25, ease(u))
        E.location = (-.35, 2.9, .02 + .02 * math.sin(23 * t))
        E.rotation_euler = (0, .012 * math.sin(17 * t), 0)
        for o in WH:
            o.rotation_euler = (PI / 2, -20 * t, 0)
        bu(T, t, lt, b, -.42, 2.9, PI / 2 - .5, z=.42, look=(.2, -.1), wide=1.2, brow=-.4 + 1.1 * (u > .55), tilt=.03 * math.sin(20 * t), arms=(1.6, 1.6), blink=lt - 1.6)
        R.E.location = (x, 1.75, 0)
        R.set(t, walk=9.5 * t, look=(-.9 * (u > .72), 0), jaw=.10, lid=.1, pitch=.05, arms=((.35, .3, .1),) * 2)
        R.H.location = (0, -.86, .34)
        for (e, bx) in ((R.E, x),):
            pass
        v = (r[:, 0] + 2.2 * t) % 1
        D.set(np.stack([np.where(r[:, 1] < .5, x - .2, -1.1) - 3.2 * v, np.where(r[:, 1] < .5, 1.75, 2.9) + .8 * (r[:, 2] - .5) * v, .04 + .75 * r[:, 3] * v * (1.3 - v)], -1), .022 * r[:, 3] * (1 - v))
        for i, o in enumerate(TU):
            xx = ((i * 2.17 - 7.5 * t) % 26) - 13
            yy = 5.2 + 1.4 * (i % 4) if i % 3 else .55
            o.location, o.scale = (xx, yy, .05 + h(xx, yy) * 0), (.16 + .05 * (i % 3), .16, .12)
        dolly(u, (-.9, -2.0, .75), (.9, -1.8, .95), (-.1, 2.5, .72), (.35, 2.4, .68), 20, (-.04, .06))
        return {}
    return anim


def s_velo(S, T):
    """I shall call him Velo! In the tent: Velo sits in the chair of the first party like a gentleman, a name card round his neck... no: his tail in the tea; his claw goes slowly along the edge of the desk: krrrk; Burghi's twig wilts."""
    d = office()
    b = Y.burghi()
    R = Y.Raptor((-.92, 1.45, .16), 1.15, .95)
    st = K.empty("stl", (-1.0, 1.42, 0))
    cyl(O.WOOD(1), st, (0, 0, .36), .25, .06)
    for i in range(3):
        a = 2.1 * i + .4
        K.tube("stl", [(.12 * math.cos(a), .12 * math.sin(a), .34), (.22 * math.cos(a), .22 * math.sin(a), 0)], .022, O.WOOD(1), st)
    sc = K.tube("scr", [(-.50, 1.45, .745), (-.40, 1.45, .745)], .006, mat("w_scr", (.62, .42, .20), .9))

    def anim(t, lt, u):
        live_(d, t)
        k = ease(seg(u, .55, .95))
        R.set(t, crouch=.12, look=(-.15 + .1 * math.sin(2 * t), .05), jaw=.05, lid=.35, legs=((-1.25, 1.45), (-1.25, 1.45)), arms=((-.2, 0, .1), (-1.35, -.45 + .25 * k, .1)))
        A.pts(sc, [(-.50, 1.48, .745), (-.50 + .34 * k, 1.44, .746)])
        bu(T, t, lt, b, .10, 2.30, -.15, z=.04, look=(-.6, -.4 * (u > .5)), wide=1.0 + .3 * k, brow=lerp(.2, -.8, k), tilt=.05, arms=(1.6 + .5 * (u < .5) * abs(math.sin(4 * t)), 1.5), blink=lt - 1.)
        dolly(u, (.55, -.75, 1.35), (-.15, -.45, 1.15), (-.35, 1.8, .95), (-.35, 1.8, .90), 21, (.05, -.04))
        return {}
    return anim
