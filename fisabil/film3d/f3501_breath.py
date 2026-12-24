"""FILM 35, scene 1: the field breathes.

Lines: 0 B Ziad! the field is snoring! | 1 Z fields do not snore | 2 B this one does! and it opened its mouth too! | 3 Z this is a crack... it walks under the farmer's foot | 4 B uncle! there is a crack under you! do you hear me?! | 5 Z he looked at it and said to himself: this is something new and strange | 6 B then he fled! | 7 Z then he went back to work! | 8 B I am the scarecrow, and I am the one who got scared! | 9 Z in a few minutes this farmer will be the first human who sees a volcano being born in his field"""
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
    import milpa as M
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Scientific American"), (5, 5, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_snore)), dict(t0=w(1) - .3, f=live(s_calm)), dict(t0=w(2) - .3, f=live(s_mouth)), dict(t0=w(3) - .3, f=live(s_foot)),
            dict(t0=w(4) - .3, f=live(s_shout)), dict(t0=w(5) - .3, f=live(s_strange)), dict(t0=w(6) - .3, f=live(s_fled)), dict(t0=w(7) - .3, f=live(s_back)),
            dict(t0=w(8) - .3, f=live(s_scared)), dict(t0=w(9) - .3, f=live(s_first))]


CR = [(-.75, 1.35), (-.25, 1.75), (.10, 2.30), (.02, 3.1), (.25, 4.0), (.10, 5.2)]


def pole(b, x, y, z=.62):
    """Burghi as a scarecrow: a post behind the back, a cross bar through the sleeves."""
    cyl(O.WOOD(0), None, (x, y + .28, .8), .032, 1.7)
    cyl(O.WOOD(0), None, (x, y + .27, z + .47), .022, 1.35, (0, PI / 2, 0))


def sway(PL, t, br, a=.10):
    for e, p in PL:
        e.rotation_euler.x = .03 * math.sin(1.7 * t + 9 * p)
        e.rotation_euler.y = a * br * (1 if e.location.x < 0 else -1)


def snore(t):
    """in ... out: -1..1"""
    return math.sin(2 * PI * t / 1.7)


def lights():
    K.light("AREA", (2.8, 6.5, 3.4), 330, (1, .62, .22), 1.4, (0, 2.4, .6)).visible_glossy = False
    K.light("AREA", (-1.8, -1.6, 2.4), 70, (1, .82, .52), .8, (0, 2.2, .8)).visible_glossy = False


def s_snore(S, T):
    """Four in the afternoon. Tall maize leans in... and out... in... and out: something below it breathes. Out of a thin line in the path dust comes with every breath; over it hangs a scarecrow with round eyes: Burghi."""
    PL = M.field(.95, "aft35", 5, 1.15)
    lights()
    b = M.burghi()
    pole(b, .55, 2.9)
    C = M.Crack(CR, .07, es=.05)
    D = W.Dots(150, (.80, .56, .30), .15, "bre")
    r = np.random.default_rng(2).random((150, 4))

    def anim(t, lt, u):
        s = snore(t)
        sway(PL, t, s)
        C.set(1, .55 + .45 * s, g=.0)
        q = (t / 1.7 + .25) % 1
        i = (r[:, 0] * 5).astype(int)
        p = np.array(CR)[i]
        D.set(np.stack([p[:, 0] + .4 * (r[:, 1] - .5) * (1 + q), p[:, 1] + .3 * (r[:, 2] - .5), .05 + (.25 + .7 * r[:, 3]) * q], -1), .013 * r[:, 1] * (1 - q))
        bu(T, t, lt, b, .55, 2.9, -.12 + .05 * s, z=.62 + .02 * s, look=(-.25, -.75 + .15 * s), wide=1.35, brow=.9, tilt=.06 * s, arms=(2.0, 2.0), blink=lt - 1.9)
        dolly(u, (-.95, -1.5, .42), (-.05, -.95, .80), (.10, 3, 1.00), (.30, 3, .98), 21, (-.06, .05))
        return {}
    return anim


def s_calm(S, T):
    """Fields do not snore: Ziad between the plants, breaks off an ear of maize, very calm; every leaf round him leans to him and back; the ear in his hand hums."""
    PL = M.field(.95, "aft35", 5, .85)
    lights()
    z = M.ziad((-.10, 2.35, 0), .1)
    er = K.empty("ear", (0, 0, 0))
    ball(U.SAFF(), er, (0, 0, .02), (.042, .042, .13))
    for i in range(4):
        ball(mat("w_mz1", (.12, .27, .045), .6), er, (.035 * math.cos(1.57 * i), .035 * math.sin(1.57 * i), -.06), (.022, .022, .10), (.2 * math.sin(1.57 * i), -.2 * math.cos(1.57 * i), 0))

    def anim(t, lt, u):
        s = snore(t)
        sway(PL, t, s, .13)
        zi(T, t, z, (.20, -.40, 1.18, 1.2, .9), RR, 1, yaw=lerp(-.1, .30, ease(seg(u, .4, .7))), pitch=.08, brows=.2, blink=lt - .8)
        er.location, er.rotation_euler = (.10, 1.93, 1.24 + .004 * math.sin(60 * t)), (.25, .15 + .03 * math.sin(47 * t), 0)
        dolly(u, (.75, -.35, 1.25), (.35, -.10, 1.38), (-.05, 2.4, 1.18), (.0, 2.4, 1.25), 21, (.05, -.04))
        return {}
    return anim


def s_mouth(S, T):
    """And it opened its mouth: from the ground: the line in the earth opens and shuts like lips, warm dark inside; over the edge Burghi's face, hanging head down from the post, closer, closer; a puff: hat off."""
    M.ground("aft35", .95, furrow=.05, hills=True)
    lights()
    for i in range(16):
        M.maize((-2.4 + .34 * i + .1 * math.sin(5 * i), 4.2 + .3 * math.sin(3 * i), 0), 1.6 + .2 * math.sin(i), i)
    b = M.burghi()
    C = M.Crack([(-.9, 1.55), (-.4, 1.42), (.1, 1.55), (.6, 1.45), (1.0, 1.6)], .15, 5, es=.7)
    hat = bpy.data.objects["stw"]
    SM = M.smoke(16, 5, (.56, .46, .32))
    h0 = hat.location.copy()

    def anim(t, lt, u):
        s = snore(t)
        k = seg(u, .60, .66)
        C.set(1, .45 + .40 * max(0, s) + .5 * k)
        bu(T, t, lt, b, .10, lerp(2.35, 2.05, ease(u)), 0, z=.05, look=(-.05, -.95 + .4 * k), wide=lerp(1.0, 1.5, k), brow=lerp(.2, .95, k), nod=.36 - .35 * k, arms=(2.2 + .5 * k, 2.2 + .5 * k), blink=lt - .6)
        hat.location = h0 + Vector((0, .1 * k, .55 * math.sin(PI * min(1, k * .7)) + .20 * k))
        SM(t, (.10, 1.5, .02), k * (1 - seg(u, .85, 1.)) + .001, .9, .35, .9, .20)
        dolly(u, (-.55, -.30, .62), (-.10, -.25, .74), (.10, 2.0, .42), (.10, 2.0, .55), 22, (-.10, .06))
        return {}
    return anim


def s_foot(S, T):
    """A crack that walks: down between the furrows: two boots, a hoe; the black line comes from behind, bends round the hoe, runs between the boots, and on, right past the camera."""
    M.ground("aft35", .95, furrow=.05)
    lights()
    for i in range(14):
        M.maize((-2.6 + .40 * i + (.5 if i > 6 else -.5), 4.6 + .4 * math.sin(3 * i), 0), 1.7, i)
    f = M.farmer((.0, 2.3, 0), 0)
    h = M.hoe()
    C = M.Crack([(.3, 6.0), (-.2, 4.6), (.35, 3.4), (.02, 2.4), (-.15, 1.6), (.18, .9), (-.05, .1), (.1, -.6)], .055, 3, es=.5)
    D = W.Dots(90, (.35, .18, .08), .1, "crd")
    r = np.random.default_rng(2).random((90, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .85))
        C.set(k)
        i = min(C.n - 1, int(k * (C.n - 1)))
        p = C.P[i]
        q = (r[:, 0] + 2.5 * t) % 1
        D.set(np.stack([p[0] + .25 * (r[:, 1] - .5) * (1 + q), p[1] + .25 * (r[:, 2] - .5), .05 + .5 * r[:, 3] * q * (1 - q) * 2], -1), .012 * r[:, 1] * (1 - q) * (0 < k < 1))
        f.pose(t, look=(0, -.3 - .5 * seg(u, .5, .6)), nod=.10 + .12 * seg(u, .5, .6), wide=.6 * seg(u, .5, .6), a=(.42, -.24, 1.05), b=(-.40, -.16, .80), blink=lt - 1.)
        h.location = (.42, 2.06, .02)
        dolly(u, (-.75, .20, .42), (.55, .0, .55), (.0, 2.4, .22), (-.02, 2.1, .30), 22, (-.08, .08))
        return {}
    return anim


def s_shout(S, T):
    """Uncle! under you! Burghi on his post waves with both arms so that the bar turns like a windmill; in front the back of the farmer, who feeds a small fire and hears nothing."""
    PL = M.field(.95, "aft35", 5, 1.35)
    lights()
    b = M.burghi()
    pole(b, .70, 4.2)
    f = M.farmer((-.45, 2.2, 0), PI - .5)
    fr = M.fire((-.95, 2.75, 0), .8)
    SM = M.smoke(20, 6, (.30, .24, .16))
    C = M.Crack(CR, .055, es=.5)

    def anim(t, lt, u):
        sway(PL, t, 0)
        C.set(1)
        fr(t, .9)
        SM(t, (-.95, 2.75, .5), .6, 2.4, .4, .3, .26)
        w = math.sin(9 * t)
        bu(T, t, lt, b, .70 + .05 * w, 4.2, -.25, z=.70, look=(-.45, -.35), wide=1.4, brow=.95, tilt=.12 * w, arms=(2.35 + .55 * w, 2.35 - .55 * w), blink=9)
        f.pose(t, look=(0, -.3), nod=.16, a=(.36, -.34, .85 + .08 * math.sin(3 * t)), b=(-.36, -.34, .85), blink=9)
        dolly(u, (-1.15, -.75, 1.35), (.05, -.55, 1.20), (.05, 3.4, .95), (.30, 3.6, 1.05), 23, (.05, -.06))
        return {}
    return anim


def s_strange(S, T):
    """Something new and strange: from below, out of the crack: the farmer bends over it, hat against the sky, scratches the chin with one finger, tilts the head left, right."""
    M.ground("aft35", .95, furrow=.05)
    lights()
    f = M.farmer((.05, 2.0, 0), -.05)
    C = M.Crack([(-1.6, 1.50), (-.8, 1.30), (0, 1.42), (.8, 1.25), (1.7, 1.45)], .10, 6, es=.8)
    for i in range(15):
        M.maize((-3.4 + .46 * i, 4.0 + .4 * math.sin(3 * i), 0), 1.8, i)
    K.light("AREA", (0, 1.2, .1), 14, (1, .45, .12), .3, (0, 2.0, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        C.set(1, .8 + .2 * snore(t))
        k = ease(seg(u, .0, .25))
        q = math.sin(2.4 * t)
        f.pose(t, look=(.15 * q, -.75), nod=.30 * k, tilt=.14 * q, lean=.14 * k, wide=.35, brow=.45, a=(.38, -.20, .78), b=(-.07, -.40, .84 + .015 * math.sin(8 * t)), blink=lt - 1.3)
        f.hat.rotation_euler = (-.12 * k, 0, .1 * q)
        dolly(u, (-.35, .35, .24), (.35, .30, .32), (.0, 2.0, .98), (.05, 2.0, .98), 23, (-.08, .08))
        return {}
    return anim


def s_fled(S, T):
    """Then he fled! as Burghi sees it: the farmer runs down the path with flying knees, dust behind him, hat in the air after him, the hoe after the hat."""
    PL = M.field(.95, "aft35", 5, 1.35)
    lights()
    f = M.farmer((0, 2.0, 0), PI)
    f.hat.parent = None
    h = M.hoe()
    D = W.Dots(220, (.62, .40, .20), .2, "run")
    r = np.random.default_rng(5).random((220, 4))

    def anim(t, lt, u):
        sway(PL, t, .3 * math.sin(5 * t))
        y = lerp(1.7, 8.2, u ** 1.15)
        s = math.sin(19 * t)
        f.R.location = (.12 * math.sin(6 * t), y, .10 * abs(s))
        f.pose(t, look=(0, .2), lean=.22, tilt=.09 * s, a=(.52, -.1 - .3 * s, 1.35 + .25 * s), b=(-.52, -.1 + .3 * s, 1.35 - .25 * s), blink=9)
        f.hat.location, f.hat.rotation_euler = (.25 * math.sin(3 * t), y - .9, 1.55 + .22 * math.sin(5 * t)), (.5 * math.sin(4 * t), .4, 9 * t)
        h.location, h.rotation_euler = (-.35, y - 1.7, .75 + .25 * math.sin(6 * t)), (7 * t, .4, 0)
        q = (r[:, 0] + 1.6 * t) % 1
        D.set(np.stack([.7 * (r[:, 1] - .5) * (1 + 2 * q), y - .2 - 2.2 * q, .05 + (.6 * r[:, 2]) * q], -1), .05 * r[:, 3] * (1 - q))
        dolly(u, (.55, -.9, .55), (-.35, -.2, 1.35), (0, 3, .8), (0, 7, .9), 22, (.10, -.06))
        return {}
    return anim


def s_back(S, T):
    """Then he went back to work: the farmer throws one more branch into the fire and claps the dust off; right behind him the crack lets out a ring of smoke; he does not turn."""
    PL = M.field(.95, "aft35", 5, 1.35)
    lights()
    f = M.farmer((-.35, 2.3, 0), .35)
    fr = M.fire((.35, 1.75, 0), .85)
    C = M.Crack(CR, .06, es=.8)
    RG = [ring(K.pbr("w_rsm", (.36, .31, .24), .95), None, (0, 0, -9), .2, .065) for _ in range(4)]
    br = K.tube("brn", [(-.35, 0, .02), (-.1, 0, 0), (.2, 0, .05), (.4, 0, .16)], .022, O.WOOD(0), None, [1.2, 1, .8, .4])

    def anim(t, lt, u):
        sway(PL, t, 0)
        C.set(1, .8 + .3 * snore(t))
        k = seg(u, .16, .32)
        fr(t, .75 + .55 * math.exp(-5 * max(0, u - .32)) * (u > .32))
        kn = abs(math.sin(9 * t)) * (.50 < u < .75)
        f.pose(t, look=(.25, -.35), nod=.12, a=(lerp(.42, .30, seg(u, .42, .5)), -.34 - .10 * k * (u < .45), 1.05 - .05 * kn), b=(-.30 + .12 * kn, -.34, 1.02), blink=lt - 1.6)
        br.location, br.rotation_euler = (lerp(.08, .35, k), lerp(1.95, 1.75, k), 1.05 + .45 * math.sin(PI * k * .8) - .80 * k), (0, 5 * k, .4)
        for i, o in enumerate(RG):
            q = (u * 1.6 - .25 * i)
            o.location = (.05, 3.0, .1 + 1.9 * q) if 0 < q < 1 else (0, 0, -9)
            o.scale = (.4 + 1.5 * q, .4 + 1.5 * q, 1.4 * (1.02 - q)) if 0 < q < 1 else (1, 1, 1)
        dolly(u, (.95, -1.0, 1.05), (.15, -.85, 1.20), (.0, 2.5, .75), (-.02, 2.6, .85), 22, (.05, -.05))
        return {}
    return anim


def s_scared(S, T):
    """I am the scarecrow, and I got scared: Burghi shakes on his bar so that it rattles; on both arms and on the hat sit crows, who look at him, then at each other."""
    PL = M.field(.95, "aft35", 5, 1.35)
    lights()
    b = M.burghi()
    pole(b, 0, 2.3)
    CW = [M.crow(None, (x, 2.55, 1.10), a, 1.) for x, a in ((-.56, .5), (.52, -.5))]
    H_ = bpy.data.objects["b_head"]
    c3, h3 = M.crow(H_, (.02, .05, .53), .1, .95)

    def anim(t, lt, u):
        sway(PL, t, 0)
        s = math.sin(44 * t) * (1 - seg(u, .72, .8))
        bu(T, t, lt, b, .012 * s, 2.3, 0, z=.62, look=(.35 * math.sin(3 * t), .05), wide=1.4, brow=1., tilt=.03 * s, arms=(2.0 + .04 * s, 2.0 - .04 * s), blink=9)
        k = ease(seg(u, .45, .55))
        for i, (e, h) in enumerate(CW):
            e.location.z = 1.11 + .006 * s
            h.rotation_euler = (0, .25 * math.sin(5 * t + i) * (1 - k), (1 if i else -1) * lerp(.9, -.1, k))
        h3.rotation_euler = (.5 * (1 - k), .3 * math.sin(4 * t), 0)
        dolly(u, (-.45, -.60, 1.18), (.30, -.25, 1.28), (.0, 2.4, 1.10), (.0, 2.4, 1.17), 22, (.05, -.05))
        return {}
    return anim


def s_first(S, T):
    """The first human who sees it: the camera goes up out of the maize: the small farmer with his small fire in a big field; the line under him is long, much longer than he knows, and it begins to glow."""
    PL = M.field(.95, "aft35", 6, 1.35)
    lights()
    f = M.farmer((-.40, 3.4, 0), .5)
    fr = M.fire((-.05, 2.9, 0), .7)
    SM = M.smoke(26, 6, (.30, .24, .16))
    C = M.Crack([(.7, .4), (.3, 1.5), (-.25, 2.6), (.3, 3.7), (-.2, 5.0), (.35, 6.4), (.0, 7.8), (.4, 9.4)], .11, 8, es=1.1)

    def anim(t, lt, u):
        k = ease(seg(u, .25, .8))
        sway(PL, t, math.sin(2 * PI * t / 1.3) * k, .14)
        C.set(1, .5 + .6 * k, g=.2 + .9 * k)
        fr(t, .9)
        SM(t, (-.05, 2.9, .45), .7, 3.2, .5, .25, .28)
        f.pose(t, look=(.2, -.3), nod=.10, a=(.38, -.32, 1.0), b=(-.34, -.32, .95), blink=lt - 2.)
        dolly(ease(u), (.35, -.9, 1.15), (.0, -2.2, 4.3), (-.1, 3.3, .9), (.05, 5.0, .10), 23, (-.04, .06))
        return {}
    return anim
