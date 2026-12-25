"""FILM 33, scene 5: I am the lightning.

Lines: 0 Z here houses stand on the water; their people are used to the light of the sky | 1 B they are all looking at me! | 2 Z what will you do? | 3 B do not worry! I shall be the lightning! | 4 Z with a lamp... and a pan? | 5 B light! then thunder! light! then thunder! | (he works) | 6 Z the boat followed your light, and went into the hen house! | 7 B sorry! very sorry! | 8 Z this is not enough. we must find out who lit it | 9 B an investigation! where is my magnifier?"""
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
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Jakarta Post")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_street)), dict(t0=w(1) - .3, f=live(s_all)), dict(t0=w(2) - .3, f=live(s_what)), dict(t0=w(3) - .3, f=live(s_iam)),
            dict(t0=w(4) - .3, f=live(s_with)), dict(t0=w(5) - .3, f=live(s_light)), dict(t0=e(5) + .1, f=live(s_boat)), dict(t0=w(6) - .3, f=live(s_hens)),
            dict(t0=w(7) - .3, f=live(s_sorry)), dict(t0=w(8) - .3, f=live(s_enough)), dict(t0=w(9) - .3, f=live(s_lens))]


def people(n=6, spots=None, s=.62):
    KD = ("sailor", "mason", "clerk2", "captain", "expert1", "diver", "clerk1")
    out = []
    for i, p in enumerate(spots[:n]):
        out.append(folk(KD[i % 7], p[:3], p[3] if len(p) > 3 else 0, s))
    return out


def hands_up(F, t, i, k=0.):
    try:
        F.pose(OK.hd(1, .3 + k), OK.hd(-1, .3 + k * .8), nod=.05 * math.sin(2 * t + i))
    except Exception:                                                                       # a figure without that joint stays as it is
        pass


def s_street(S, T):
    """Houses on the water: we float along the water street between porches; washing on lines, hammocks, a boat at every ladder; people on the porches look up at the black sky."""
    oc = L.lake(.75)
    L.village(1.2, sp=((-2.3, 5.2, .55, 0, 1.), (2.6, 6.6, -.5, 1, 1.), (-2.9, 9.4, .45, 2, 1.), (3.0, 11.2, -.4, 3, 1.), (-2.4, 14, .3, 1, 1.), (2.6, 16.5, -.25, 0, 1.)))
    pp = people(5, ((-1.75, 4.55, .85, .5), (2.05, 5.9, .85, -.4), (-2.45, 8.7, .85, .4), (2.7, 10.4, .85, -.3), (-2.9, 4.9, .85, .5)))
    for (a, b, c) in (((-1.8, 6.3, 2.0), (1.9, 7.4, 2.0), 3), ((-2.3, 10.4, 2.1), (2.3, 12.2, 2.1), 5)):
        K.tube("wsh", [a, tuple((np.array(a) + b) / 2 - np.array((0, 0, .18))), b], .007, U.CREAM())
        for i in range(6):
            v = (i + .8) / 6.8
            p = np.array(a) * (1 - v) + np.array(b) * v - np.array((0, 0, .18 * 4 * v * (1 - v)))
            o = box((U.TERRA(), U.SAFF(), U.TEAL(), U.CREAM())[(i + c) % 4], None, (p[0], p[1], p[2] - .18), (.26, .02, .34), (.06, 0, .2), bevel=.004)
    c = L.canoe(.8, 0, False)
    K.light("AREA", (0, -.5, 4), 150, (.60, 1, .78), 2., (0, 7, 1)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .03)
        for i, F in enumerate(pp):
            hands_up(F, t, i)
        c.location, c.rotation_euler = (1.35, 5.0, .02 + .02 * math.sin(1.7 * t)), (.03 * math.sin(1.3 * t), 0, 1.2)
        dolly(u, (.3, -1.2, 1.1), (-.1, 1.0, 1.55), (-.2, 7, 1.35), (.15, 9, 1.40), 20, (-.05, .04))
        return {}
    return anim


def s_all(S, T):
    """They all look at me: Burghi on the roof ridge, seen between the heads of the people: lamp light from below, his eyes jump from one to the next; the cap tries to hide him."""
    oc = L.lake(.75)
    E, _ = L.house((0, 5.0, 0), 1.15, .0, 2)
    b = L.burghi()
    pp = people(5, ((-1.25, 2.4, -.30, PI), (-.45, 2.0, -.42, PI), (.42, 2.05, -.36, PI), (1.2, 2.45, -.30, PI), (.0, 3.0, -.3, PI)), .72)
    L.canoe(1.6, 1, False).location = (0, 2.4, -.35)
    K.light("AREA", (-1.6, 1.2, 1.0), 130, (1, .78, .44), 1., (0, 5, 2.6)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .03)
        for i, F in enumerate(pp):
            hands_up(F, t, i)
        bu(T, t, lt, b, .05, 4.95, 0, z=2.36, look=((-.7, .1, .7, -.4, .5)[int(2.2 * t) % 5], -.6), wide=1.3, brow=1, tilt=.05 * math.sin(3 * t), arms=(1.9, 1.9), blink=lt - .9)
        dolly(u, (.45, -.9, 1.35), (.05, -.2, 1.50), (0, 5, 2.35), (0, 5, 2.75), 23, (.05, -.04))
        return {}
    return anim


def s_what(S, T):
    """What will you do? Ziad in the canoe below looks up to the roof, his hands open; hens step over the boat."""
    oc = L.lake(.8)
    L.village(1., sp=((-2.6, 8, .4, 0, 1.), (2.9, 9.5, -.4, 3, 1.)))
    c, z = L.canoe(), L.ziad()
    L.key(1.15, (-.1, 3.1, 1.3))
    hn = [L.hen((.42, 3.2, .16), .5, .5), L.hen((.82, 3.3, .17), -.6, .46)]

    def anim(t, lt, u):
        oc.set(t, .035)
        s = .02 * math.sin(1.6 * t)
        c.location = (0, 3.3, .02 + s)
        z.location = (-.35, 3.2, .07 + s)
        zi(T, t, z, (.50, -.24, 1.24, .1, .9), (-.46, -.22, 1.18, .1, .9), 1, yaw=.20, pitch=-.16, brows=.8, tilt=.05, blink=lt - .6)
        dolly(u, (.55, .1, 1.05), (.15, .3, 1.15), (-.1, 3.2, 1.30), (-.15, 3.2, 1.40), 21, (-.05, .05))
        return {}
    return anim


def s_iam(S, T):
    """I shall be the lightning! Burghi on the ridge pulls lamp and pan from behind his back like swords; pose of a hero, scarf... neckerchief flies."""
    oc = L.lake(.75)
    O.stars(300, big=1.6)(0)
    L.house((0, 5.0, 0), 1.15, .0, 2)
    b = L.burghi()
    pn, lp = pan(), lantern()
    K.light("AREA", (-1.7, 1.6, 1.4), 150, (1, .78, .44), 1., (0, 5, 3.)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .03)
        k = ease(seg(u, .22, .42))
        bu(T, t, lt, b, .05, 4.95, .25 - .25 * k, z=2.36 + .10 * math.sin(PI * seg(u, .22, .45)), look=(.1, lerp(-.3, .3, k)), wide=1.1, brow=-.6 * k, tilt=.08 * (1 - k), arms=(1.0 + 1.6 * k, 1.0 + 1.6 * k), blink=lt - 1.3)
        pn.location, pn.rotation_euler = (lerp(-.20, -.62, k), lerp(5.2, 4.78, k), lerp(2.7, 3.72, k)), (PI / 2, .3, .4)
        lp.location, lp.rotation_euler = (lerp(.30, .68, k), lerp(5.2, 4.75, k), lerp(2.7, 3.66, k)), (0, .2 * math.sin(6 * t), 0)
        dolly(u, (-.7, 1.7, 2.05), (.25, 1.45, 2.35), (0, 5, 3.15), (.02, 5, 3.25), 21, (-.09, .06))
        return {}
    return anim


def pan(s=1.):
    E = K.empty("pan", (0, 0, 0))
    E.scale = (s,) * 3
    V.lathe("pan", [(0, 0), (.20, 0), (.25, .055), (.262, .06), (.255, .045), (.205, -.012), (0, -.012)], U.IRON(), E, n=70)
    K.tube("pan", [(.25, 0, .04), (.42, 0, .06), (.62, 0, .07)], .022, O.WOOD(1), E)
    return E


def lantern(watt=0):
    """A signal lamp with a shutter (empty "shu" turns): glass in front."""
    E = K.empty("lnt", (0, 0, 0))
    cyl(U.GOLD(), E, (0, 0, 0), .13, .24, (PI / 2, 0, 0))
    ring(U.GOLD(), E, (0, -.12, 0), .13, .018, (PI / 2, 0, 0))
    ball(glow("l_sgl", (1, .80, .36), 1.), E, (0, -.10, 0), (.115, .05, .115))
    K.tube("lnt", [(-.12, .02, .06), (-.10, .02, .22), (.10, .02, .22), (.12, .02, .06)], .012, U.IRON(), E)
    if watt:
        l = K.light("SPOT", (0, -.18, 0), watt, (1, .82, .42), .05, None, E)
        l.data.spot_size, l.rotation_euler, l.name = .8, (PI / 2, 0, 0), "lnl"
        l.visible_glossy = False
    return E


def s_with(S, T):
    """With a lamp and a pan? Ziad lifts one eyebrow very slowly; next to him an old fisherman does exactly the same."""
    oc = L.lake(.8)
    L.village(1., sp=((3.2, 9, -.4, 1, 1.), (-3.4, 11, .4, 3, 1.)))
    z = L.ziad((-.42, 3.0, .05), .15)
    F = folk("captain", (.55, 3.1, .05), -.15, .92)
    L.key(1.25, (0, 3, 1.4))
    L.raft((0, 3.3, .05), 3., 1.8)

    def anim(t, lt, u):
        oc.set(t, .03)
        zi(T, t, z, RL, (-.30, -.19, .98, 1.05, .35), 1, yaw=.12, pitch=-.12, tilt=.10 * ease(seg(u, .3, .6)), brows=lerp(-.2, 1.2, ease(seg(u, .2, .7))), blink=lt - .7)
        hands_up(F, t, 0)
        F.H.rotation_euler.y = .16 * ease(seg(u, .4, .75))
        dolly(u, (.30, .2, 1.45), (.05, .55, 1.50), (.05, 3, 1.42), (.05, 3, 1.44), 21, (.04, -.04))
        return {}
    return anim


def s_light(S, T):
    """Light! then thunder! Burghi works like a machine: shutter open, a small beam jumps over the water; pan; again; he counts the beat with his wheel."""
    oc = L.lake(.75)
    L.house((0, 4.6, 0), 1.15, .0, 2)
    b = L.burghi()
    pn, lp = pan(), lantern(900)
    ln = bpy.data.objects["lnl"]
    ld = P.spoon((0, 0, 0), (0, 0, 0), None, 2.2)
    m = bpy.data.materials["l_sgl"]
    K.light("AREA", (-1.7, 1.2, 1.4), 110, (1, .78, .44), 1., (0, 4.6, 3.)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .03)
        c = (lt * 1.25) % 1
        on = c < .30
        hit = math.exp(-((c - .62) / .06) ** 2)
        H.power(m, 9. if on else .25)
        ln.data.energy = 1100 if on else 0
        bu(T, t, lt, b, .05, 4.55, .18 * math.sin(2 * PI * c), z=2.36 + .05 * abs(math.sin(2 * PI * c)), look=(.6 if on else -.6, .1), wide=1.3, brow=.6 - 1.2 * hit, tilt=.14 * (1 if on else -1), arms=(1.7 + .7 * (1 - hit), 1.8 + .5 * on), blink=lt - 2.)
        pn.location, pn.rotation_euler = (-.62, 4.25, 3.32), (PI / 2, 0, .5 + .3 * hit)
        ld.location, ld.rotation_euler = (-.28 - .16 * hit, 4.10, 3.50), (1.1, -.6 - .5 * hit, 0)
        lp.location, lp.rotation_euler = (.70, 4.25, 3.42), (.15, 0, .15)
        dolly(u, (.75, .9, 2.15), (-.35, .7, 2.5), (.05, 4.6, 3.05), (.05, 4.6, 3.10), 21, (.08, -.08))
        return {}
    return anim


def s_boat(S, T):
    """The signal goes wrong: from the roof the beam sweeps; a fishing boat out on the water turns its bow towards it, confident, follows the spot faster and faster: straight to the house on the left: crash of planks, feathers."""
    oc = L.lake(.8)
    L.house((-1.7, 6.0, 0), 1.1, .35, 0)
    L.village(1., sp=((3.4, 9, -.4, 1, 1.),))
    c = L.canoe(1.15, 2)
    F = folk("sailor", (0, 0, 0), 0, .72)
    sp = K.light("SPOT", (3.5, 1.0, 5.5), 2600, (1, .82, .42), .06, (0, 5, 0))
    sp.data.spot_size = .20
    sp.visible_glossy = False
    FE = W.Dots(46, (.86, .78, .58), .3, "fth")
    q = np.random.default_rng(4).normal(size=(46, 3))
    PL = [box(O.WOOD(i % 3), None, (0, 0, -5), (.5, .12, .03)) for i in range(7)]

    def anim(t, lt, u):
        oc.set(t, .045)
        k = seg(u, .0, .66) ** 1.7
        x, y = lerp(3.0, -1.05, k), lerp(3.8, 5.25, k)
        hit = seg(u, .66, 1.)
        c.location, c.rotation_euler = (x - .10 * math.sin(20 * hit) * (1 - hit), y, .03 + .02 * math.sin(2 * t)), (.0, .10 * math.sin(PI * min(1, hit * 2)), PI - .35)
        F.E.location, F.E.rotation_euler = (x + .25, y - .08, .12), (0, -.25 * math.sin(PI * min(1, hit * 1.6)), -.9)
        hands_up(F, t, 0, .9 * (hit > 0))
        tx, ty = lerp(1.6, -1.5, min(1, k * 1.15)), lerp(4.3, 5.7, min(1, k * 1.15))
        d = Vector((tx, ty, .0)) - Vector(sp.location)
        sp.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        g = hit * 1.3
        FE.set(np.array((-1.35, 5.2, 1.0)) + g * np.stack([.8 * q[:, 0], .5 * q[:, 1] - .3, .9 * np.abs(q[:, 2])], -1) - np.array((0, 0, .45 * g * g)), np.where(np.arange(46) % 2, .022, .034) * (hit > 0))
        for i, o in enumerate(PL):
            o.location = (-1.3 + (.4 * q[i, 0]) * g, 5.1 - .5 * g, .9 + (1.0 + .4 * q[i, 2]) * g - 1.5 * g * g) if hit > 0 else (0, 0, -5)
            o.rotation_euler = (5 * g + i, 3 * g, i)
        sh = .04 * math.exp(-6 * hit) * (hit > 0) * math.sin(60 * t)
        dolly(u, (1.2, -1.2 + sh, 2.1 + sh), (-.3, -.9, 1.7), (1.4, 5, .7), (-.9, 5.4, .9), 20, (-.05, .05))
        return {}
    return anim


def Vector(v):
    from mathutils import Vector as V_
    return V_(v)


def s_hens(S, T):
    """The boat followed your light and went into the hen house: the bow stands in a room full of nests; hens sit on the fisherman's hat, on the bow lamp, on Ziad's shoulder."""
    P.air("nit33", .7)
    U.planks(0, 5, 6)
    for i in range(16):
        box(O.WOOD(i % 3), None, (-3 + .4 * i, 4.6, 1.4), (.385, .06, 2.8))
    for j in range(2):
        box(O.WOOD(1), None, (0, 4.3, .75 + .85 * j), (5.6, .5, .06))
    q = random.Random(3)
    HN = []
    for i in range(8):
        x = -2.4 + .72 * i
        zz = .78 + .85 * (i % 2)
        cyl(U.SAFF(), None, (x, 4.25, zz + .05), .24, .10, bevel=.03)
        HN.append(L.hen((x, 4.25, zz + .10), q.uniform(-.6, .6), .55))
    c = L.canoe(1.1, 2)
    c.location, c.rotation_euler = (1.05, 3.2, .35), (0, -.24, PI - .5)
    z = L.ziad((-.85, 2.8, 0), .3)
    HN.append(L.hen((.35, 3.42, .78), -.4, .5))
    hs = L.hen((0, 0, 0), .3, .42)
    L.key(1.5, (0, 3, 1.2))
    K.light("POINT", (0, 3.2, 2.5), 45, (1, .66, .26), .1).visible_glossy = False
    FE = W.Dots(40, (.86, .78, .58), .3, "fth")
    p = np.random.default_rng(4).random((40, 4))

    def anim(t, lt, u):
        zi(T, t, z, (.50, -.24, 1.20, .1, .9), RR, 1, yaw=lerp(.4, .05, seg(u, .55, .7)), pitch=-.03, brows=-.2, blink=lt - 1.1)
        hs.location = (-1.06, 2.78, 1.50 + .01 * math.sin(6 * t))
        hs.rotation_euler.z = .3 + .5 * math.sin(2 * t)
        for i, h in enumerate(HN):
            h.location.z += 0
            h.rotation_euler.x = .10 * max(0, math.sin(5 * t + 2 * i))
        v = (p[:, 2] - .14 * t) % 1
        FE.set(np.stack([-2 + 4 * p[:, 0] + .2 * np.sin(3 * t + 9 * p[:, 3]), 1.6 + 2.6 * p[:, 1], 2.6 * v], -1), .016)
        dolly(u, (.9, -.8, 1.5), (.0, -.35, 1.45), (.1, 3.2, 1.1), (-.15, 3.2, 1.2), 21, (.05, -.05))
        return {}
    return anim


def s_sorry(S, T):
    """Sorry! Burghi with feathers all over, a hen as a hat on the keeper's cap; he bows to left and right; the hen stays level."""
    oc = L.lake(.75)
    E, _ = L.house((0, 5.4, 0), 1.15, .0, 2)
    b = L.burghi()
    L.raft((0, 3.0, .10), 2.6, 1.6)
    L.key(1.3, (0, 2.8, 1.2))
    hn = L.hen((0, 0, 0), 0, .62)
    q = random.Random(8)
    for i in range(26):
        a, h = q.uniform(-1.3, 1.3), q.uniform(-.1, .28)
        ball(U.CREAM(), bpy.data.objects["b_body"], (.27 * math.sin(a), -.27 * math.cos(a), .20 + h * .7), (.012, .010, .045), (q.uniform(-.6, .6), q.uniform(-.8, .8), 0))

    def anim(t, lt, u):
        oc.set(t, .03)
        s = 1 if int(lt * 1.1) % 2 == 0 else -1
        n = math.sin(PI * ((lt * 1.1) % 1))
        bu(T, t, lt, b, 0, 2.8, .45 * s * n ** .5, z=.12, look=(.2 * s, -.4), wide=1.0, brow=1.1, nod=.30 * n, tilt=0, arms=(1.45, 1.45), blink=lt - 1.)
        hn.location = (.10 * s * n * -.3, 2.80 - .10 * n, 1.83 - .05 * n)
        hn.rotation_euler = (0, 0, .4 * math.sin(2 * t))
        dolly(u, (.35, -.2, 1.35), (-.05, .15, 1.45), (0, 2.8, 1.20), (0, 2.8, 1.32), 21, (-.05, .05))
        return {}
    return anim


def s_enough(S, T):
    """This is not enough: Ziad picks a feather from the lamp and looks through the empty lantern at the sky; the dark cloud place; serious."""
    oc = L.lake(.8)
    O.stars(300, big=1.6)(0)
    z = L.ziad((-.2, 3.0, .05), .2)
    L.raft((0, 3.2, .05), 2.8, 1.8)
    L.key(1.2, (-.2, 3, 1.4))
    fe = K.empty("fea", (0, 0, 0))
    ball(U.CREAM(), fe, (0, 0, 0), (.022, .006, .10))

    def anim(t, lt, u):
        oc.set(t, .03)
        k = seg(u, .45, .55)
        zi(T, t, z, (.26, -.46, 1.34, .3, .4), RR, 1, yaw=lerp(.2, .55, ease(seg(u, .5, .75))), pitch=lerp(.10, -.10, seg(u, .5, .75)), brows=lerp(.1, -.4, k), blink=lt - 1.1)
        v = max(0, u - .45) * 3
        fe.location = (.10 + .5 * v + .10 * math.sin(7 * v), 2.52, 1.50 + .22 * math.sin(2 * v) - .10 * v)
        fe.rotation_euler = (.3, .4 + 1.6 * math.sin(4 * v), 0)
        dolly(u, (.55, .3, 1.55), (.10, .65, 1.60), (-.05, 3, 1.45), (-.12, 3, 1.50), 21, (.05, -.04))
        return {}
    return anim


def s_lens(S, T):
    """An investigation! The magnifier comes up: behind it one huge eye; the cap turns round: peak to the back: now he is a detective."""
    oc = L.lake(.8)
    b = L.burghi()
    g = OK.glass_(None, 1.35)
    L.key(1.3, (0, 2.6, 1.3))

    def anim(t, lt, u):
        oc.set(t, .03)
        k = ease(seg(u, .30, .55))
        bu(T, t, lt, b, 0, 2.6, .1, z=0, look=(.5 * math.sin(3 * t), 0), wide=1.0 + .4 * k, brow=lerp(.8, -.5, k), tilt=.08 * math.sin(2 * t), arms=(1.3, 1.4 + 1.0 * k), blink=lt - 1.)
        bpy.data.objects["kcp"].rotation_euler.z = PI * ease(seg(u, .05, .28))
        g.location, g.rotation_euler = (lerp(.7, .17, k), 1.95, lerp(.5, 1.30, k)), (0, .1, 0)
        dolly(u, (-.5, .0, 1.25), (.10, .45, 1.35), (.05, 2.6, 1.2), (.05, 2.6, 1.28), 22, (-.06, .05))
        return {}
    return anim
