"""FILM 39, scene 7: the slow lift.

Lines: 0 B this is the slowest lift in the world! | 1 Z it carries eight each time... and the water rises! | 2 B and who did not see the signal?! | 3 Z one man got into his car... and went to look for them! | 4 B inside?! with the water behind him?! | 5 Z to the farthest tunnel... and came back with four! | 6 B and how many survived? | 7 Z all of them! without a single wound! | 8 B all?! come here, all of you... I want to hug you!"""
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
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Damn Interesting"), (3, 3, "Damn Interesting"), (5, 5, "MSHA"), (7, 7, "MSHA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_slow)), dict(t0=w(1) - .3, f=live(s_eight)), dict(t0=w(2) - .3, f=live(s_who)), dict(t0=w(3) - .3, f=live(s_car)),
            dict(t0=w(4) - .3, f=live(s_inside)), dict(t0=w(5) - .3, f=live(s_back)), dict(t0=w(6) - .3, f=live(s_count)), dict(t0=w(7) - .3, f=live(s_all)),
            dict(t0=w(8) - .3, f=live(s_hug))]


HD = dict(hat=False, helmet=True)
M2 = .74


def shaft(k=1., h=16., w=3.0, water=True):
    """The lift shaft: four walls of salt and timber, guides, lamps up to a small square of daylight."""
    P.air("sal39", 1.)
    K.Fog(9, 40, (.085, .052, .022), .8)
    n = 60
    for sd, rot, loc in ((-1, (0, PI / 2, 0), (-w / 2, 3.6, 0)), (1, (0, -PI / 2, 0), (w / 2, 3.6, 0)), (0, (PI / 2, 0, 0), (0, 5.0, 0))):
        o = K.terrain("shw", Q.SALT(0), (2 * h, 4.6) if sd else (w + 1, 2 * h), n, lambda a, b: .16 * K.fbm(a * .9 + sd * 5, b * .9, 2, 4))
        o.rotation_euler, o.location = rot, (loc[0], loc[1], h - 2)
    for i in range(int(h / 1.6)):
        z = -.6 + 1.6 * i
        box(O.WOOD(i % 2), None, (0, 4.86, z), (w, .14, .20), bevel=.02)
        for sd in (-1, 1):
            box(O.WOOD(i % 2), None, (sd * (w / 2 - .10), 3.7, z), (.14, 2.4, .20), bevel=.02)
        if i % 2:
            ball(glow("g_clp", (1, .74, .34), 3.6), None, (-w / 2 + .22, 4.65, z + .5), .06)
            K.light("POINT", (-w / 2 + .45, 4.3, z + .5), 26 * k, (1, .74, .40), .2)
    for sd in (-1, 1):
        box(IRON(), None, (sd * 1.24, 4.62, h - 2), (.07, .07, 2 * h), bevel=0)
    box(glow("g_day", (.90, .86, .60), 1.6), None, (0, 3.7, 2 * h - 4), (w, 2.6, .05), bevel=0)
    K.light("AREA", (-.9, -.5, 2.4), 60 * k, (1, .82, .52), 1., (0, 3.4, 1.1)).visible_glossy = False
    if not water:
        return None
    return Q.Mudflow(w / 2 - .02, (1.8, 4.9), (50, 50), mat("g_brw", (.095, .075, .030), .08, coat=1.))


def s_slow(S, T):
    """The cage creeps upwards at the speed of a snail; a real snail on the wall overtakes it; Burghi stands in it with folded... with drumming fingers and looks at the snail."""
    shaft(water=False)
    c = Q.Cage((0, 3.7, 0), 1.)
    b = Q.burghi(False, "lid")
    z = Q.ziad((0, 0, 0), 0, **HD)
    f = Q.miner(0, (0, 0, 0), 0)
    sn = K.empty("snl", (0, 0, 0))
    ball(mat("g_sn1", (.55, .42, .17), .5, coat=.5), sn, (0, 0, .03), (.12, .035, .032))
    n = 60
    K.tube("snl", [((.075 * (1 - i / n)) * math.cos(5 * PI * i / n), .012 * math.sin(i), .115 + (.075 * (1 - i / n)) * math.sin(5 * PI * i / n)) for i in range(n)], .026, mat("g_sn2", (.42, .13, .035), .35, coat=.8), sn, [1.3, 1, .4])
    for s in (-1, 1):
        K.tube("snl", [(.10, s * .01, .05), (.135, s * .02, .12)], .006, mat("g_sn1", (.55, .42, .17), .5), sn)
        ball(mat("g_ink", (.012, .040, .026), .5), sn, (.135, s * .02, .125), .012)

    def anim(t, lt, u):
        zz = .10 * lt
        c.E.location.z = zz
        c.E.rotation_euler.y = .008 * math.sin(4 * t)
        q = .5 + .5 * math.sin(9 * t)
        bu(T, t, lt, b, .30, 3.25, .15, z=zz, wide=.4, look=(.9, lerp(-.5, .6, u)), brow=-.1, yaw=.25, tilt=.05, arms=(.8 + .15 * q, .8 + .15 * (1 - q)), blink=lt - 1.3)
        z.location = (-.42, 3.55, zz)
        zi(T, t, z, (.26, -.26, 1.05, .2, .5), (-.30, -.2, .98, .1, .5), 1, yaw=.2, pitch=-.12, brows=.4, blink=lt - 1.8)
        f.R.location = (.72, 3.85, zz)
        f.pose(t, look=(.3, .5), wide=.4, brow=.6, nod=-.1, blink=lt - .8, a=(.3, -.2, .6), b=(-.3, -.2, .6))
        sn.location, sn.rotation_euler = (1.02, 2.72, .42 + .36 * lt), (0, -PI / 2, 0)
        sn.scale = (1.5 * (1 + .10 * math.sin(6 * t)), 1.5, 1.5)
        dolly(u, (-.35, .35, 1.15), (.20, .55, 1.20), (.15, 3.4, 1.05), (.25, 3.4, 1.15), 22, (-.03, .03))
        return {}
    return anim


def s_eight(S, T):
    """From above, along the rope: in the cage eight helmets with lamps, packed like eggs, all look up; below the cage the brown water climbs the timbers, one beam after the other."""
    mf = shaft()
    c = Q.Cage((0, 3.6, 0), 1.)
    for o in list(c.E.children):
        if o.type == "MESH" and abs(o.location.z - 2.25) < .02:
            o.scale = (.06, 1, 1)
    FF = [Q.miner(i, (0, 0, 0), 0, .84) for i in range(8)]

    def anim(t, lt, u):
        zz = .4 + .22 * lt
        c.E.location.z = zz
        mf.set(1.2 * t, -1.9 + .75 * lt)
        for i, f in enumerate(FF):
            f.R.location = (-.81 + .54 * (i % 4), 3.32 + .52 * (i // 4), zz)
            f.pose(t, look=(0, .8), wide=.6, brow=.8, nod=-.62, tilt=.05 * math.sin(2 * t + i), yaw=.12 * math.sin(1.4 * t + 2 * i), blink=(lt - .4 - .3 * i) % 2.6, a=(.22, -.16, .72), b=(-.22, -.16, .72))
        dolly(u, (.35, 1.55, 4.9), (-.25, 1.75, 5.5), (0, 3.55, 1.0), (0, 3.55, 1.2), 21, (-.14, .14))
        return {}
    return anim


def s_who(S, T):
    """Burghi at the edge of the cage holds a finger up, counts the helmets with the other hand, stops: and who did not see the light? Behind him the long dark street with one single blink at its end."""
    PL, m, LS = Q.city(.55, h=4.6, lamps=False)
    b = Q.burghi(False, "lid")
    K.light("AREA", (-1.4, .6, 1.8), 46, (1, .82, .52), 1., (0, 2.7, .9)).visible_glossy = False
    FF = [Q.miner(i, (-1.25 + .62 * i + (.65 if i > 1 else 0), 3.35, 0), .2 - .15 * i, .9) for i in range(4)]
    far = glow("g_far", (1, .72, .30), 3.)
    ball(far, None, (.35, 24, 1.6), .16)

    def anim(t, lt, u):
        OK.ES(far, 3.2 * (math.sin(5 * t) > 0) + .05)
        k = ease(seg(lt, .7, 1.0))
        bu(T, t, lt, b, 0, 2.6, lerp(0, -.0, k), wide=.5 + .5 * k, look=(lerp(.8 * math.sin(6 * lt), 0, k), .1), brow=-.7 * k, yaw=.3 * math.sin(6 * lt) * (1 - k), tilt=.05, arms=(2.2, lerp(1.2 + .3 * math.sin(12 * lt), .6, k)), blink=lt - 1.05)
        for i, f in enumerate(FF):
            f.pose(t, look=((.5 if i < 2 else -.5) * k, 0), wide=.3 + .5 * k, brow=.7 * k, yaw=(.45 if i < 2 else -.45) * k, blink=lt - .6 - .2 * i, a=(.3, -.2, .6), b=(-.3, -.2, .6))
        dolly(u, (.55, -.20, 1.0), (.10, .20, .95), (0, 3.0, .90), (0, 3.0, .95), 22, (.05, -.05))
        return {}
    return anim


def jeep(s=1., par=None):
    """A small open car of the mine, faces -x: ochre, one bent mudguard, two lamps, a wheel. Returns (E, wheels, steering wheel)."""
    E = K.empty("jep", (0, 0, 0), par)
    E.scale = (s,) * 3
    c = mat("g_jep", (.64, .34, .035), .35, bump=.15, bscale=14, coat=.7)
    box(c, E, (-.72, 0, .62), (.72, .86, .34), bevel=.06)
    box(c, E, (.20, 0, .48), (1.25, .92, .16), bevel=.03)
    for sd in (-1, 1):
        box(c, E, (.25, sd * .47, .64), (1.15, .05, .30), bevel=.02)
        ball(glow("g_hl", (1, .80, .40), 4.), E, (-1.10, sd * .28, .66), .085)
        box(mat("g_dor", (.36, .10, .028), .6), E, (.10, sd * .22, .66), (.34, .34, .10), bevel=.04)
        box(mat("g_dor", (.36, .10, .028), .6), E, (.27, sd * .22, .86), (.08, .34, .36), bevel=.03)
    box(c, E, (.84, 0, .66), (.06, .92, .34), bevel=.02)
    for i in range(5):
        box(IRON(), E, (-1.09, -.12 + .06 * i, .62), (.02, .025, .20), bevel=0)
    st = K.empty("stw2", (-.26, -.22, .92), E)
    st.rotation_euler = (0, -.9, 0)
    ring(RUB(), st, (0, 0, 0), .15, .016)
    WH = []
    for x in (-.72, .62):
        for sd in (-1, 1):
            w_ = K.empty("jwh", (x, sd * .52, .28), E)
            cyl(RUB(), w_, (0, 0, 0), .28, .18, (PI / 2, 0, 0), 60, .05)
            cyl(O.BRASS(), w_, (0, sd * .09, 0), .12, .03, (PI / 2, 0, 0), 30)
            for j in range(4):
                ball(IRON(), w_, (.08 * math.cos(1.57 * j), sd * .105, .08 * math.sin(1.57 * j)), .016)
            WH.append(w_)
    return E, WH, st


def RUB():
    return Q.RUBBER()


def s_car(S, T):
    """A man with a rust helmet runs against the stream of people, swings into a small open car, turns the key: two lamps go on; he looks once over his shoulder and drives into the dark."""
    PL, m, LS = Q.city(1., h=4.8)
    E, WH, st = jeep(1.1)
    f = Q.miner(4, (0, 0, 0), 0, .92)
    f.R.parent = E
    FF = [Q.miner(i, (0, 0, 0), 0, .92) for i in (0, 2, 5)]
    hl = [K.light("SPOT", (-1.2, sd * .28, .66), 60, (1, .84, .55), .1, angle=48) for sd in (-1, 1)]
    for o in hl:
        o.parent = E
        o.rotation_euler = (0, PI / 2 - .12, 0)
        o.rotation_euler = (PI / 2 - .12, 0, PI / 2)
    hm = bpy.data.materials["g_hl"] if "g_hl" in bpy.data.materials else None
    pf = R.puff(40, 6, (.62, .44, .22))

    def anim(t, lt, u):
        go = max(0, lt - 1.55)
        d = 1.4 * go * go
        E.location, E.rotation_euler = (.55 - .3 * min(1, go), 3.3 + d, .02 * math.sin(30 * t) * (lt > 1.1)), (0, -.03 * min(1, go), -PI / 2 + .25 * math.exp(-go))
        for w_ in WH:
            w_.rotation_euler.y = -d / .3
        for o in hl:
            o.data.energy = 60 * (lt > 1.1)
        if hm:
            OK.ES(hm, 4. * (lt > 1.1) + .05)
        k = seg(lt, .15, .8)
        j = ease(k)
        f.R.location = (lerp(-.4, .12, j), lerp(-1.6, -.22, j), .30 * j + .55 * math.sin(PI * k))
        f.R.rotation_euler.z = lerp(PI / 2 + .3, -PI / 2, j)
        lk = seg(lt, 1.15, 1.35) * (1 - seg(lt, 1.7, 1.9))
        f.pose(t, look=(.4 * lk, 0), wide=.5, brow=-.6, yaw=1.0 * lk, blink=lt - 1.0, a=(.18, -.40, .80), b=(-.18, -.40, .80))
        for i, q in enumerate(FF):
            p = 10 * t + 2 * i
            q.R.location = (-1.45 - .35 * (i % 2), 7.5 + 1.1 * i - 2.3 * lt, .07 * abs(math.sin(p)))
            q.pose(t, wide=.8, brow=.8, lean=.18, blink=lt - .7, a=(.3, -.3 * math.sin(p), .8), b=(-.3, .3 * math.sin(p), .8))
        pf((E.location.x, E.location.y - .9, .05), seg(lt, 1.6, 2.6), .9)
        dolly(u, (-1.9, .2, .85), (-.5, -.45, 1.25), (.15, 3.5, .95), (.35, 5.6, 1.0), 22, (-.05, .05))
        return {}
    return anim


def s_inside(S, T):
    """From the bonnet of the car: the driver bends over the wheel, eyes like plates; behind him in the lamp light a brown wall of water fills the street to half its height and comes along."""
    PL, m, LS = Q.city(.9, h=4.4, road=False)
    E, WH, st = jeep(1.1)
    f = Q.miner(4, (0, 0, 0), 0, .92)
    f.R.parent = E
    mf = Q.Mudflow(6.5, (4, 24), (90, 110))
    sp = [U.spray(90, 60 + i, (.24, .15, .06)) for i in range(3)]
    K.light("AREA", (0, .6, 2.0), 44, (1, .82, .52), .8, (0, 3.2, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        j = .02 * math.sin(33 * t) + .015 * math.sin(21 * t)
        E.location, E.rotation_euler = (.12 * math.sin(1.6 * t), 3.2, max(0, j)), (.02 * math.sin(17 * t), 0, PI / 2 + .06 * math.sin(1.6 * t))
        f.R.location, f.R.rotation_euler.z = (.12, .22, .30), -PI / 2
        f.pose(t, look=(.2 * math.sin(3 * t), .0), wide=1., brow=.9, lean=.14, yaw=.16 * math.sin(1.6 * t), blink=lt - 1.3, a=(.17, -.40, .80), b=(-.17, -.40, .80))
        for w_ in WH:
            w_.rotation_euler.y = -30 * t
        fr = lerp(9.5, 7.0, u)
        zz = 1.25 * np.tanh(np.maximum(0, mf.Y - fr) * 1.1) - .3 * (mf.Y < fr)
        A.put(mf.o, np.stack([mf.X, mf.Y + .15 * np.sin(2 * mf.X + 4 * t), zz + 1.4 * mf.f(mf.X, mf.Y, 1.5 * t) * (mf.Y > fr)], -1).reshape(-1, 3))
        for i, q in enumerate(sp):
            q((lt * 1.3 + i / 3) % 1, (-2 + 2 * i, fr + .4, .5), 2.6, 1.2, r=.045)
        for l_, y in zip(LS, range(9)):
            l_.location.y = (3.9 * y + 5.5 * lt) % 19.5
        dolly(u, (-.55, .35, 1.25), (.45, .30, 1.45), (0, 3.6, 1.25), (0, 3.6, 1.30), 20, (-.08, .08))
        return {}
    return anim


def s_back(S, T):
    """The far end of a tunnel: two lamps come round the corner, the little car sits on its springs: the driver, and behind him, on his knees, on the bonnet, four men who hold their helmets; it jumps over a bump."""
    PL, m, LS = Q.city(1.05, h=4.8, w=2.3)
    E, WH, st = jeep(1.1)
    FF = [Q.miner(i, (0, 0, 0), 0, .90) for i in (4, 0, 2, 5, 1)]
    PO = ((.12, -.22, .30), (.12, .24, .30), (.74, -.20, .42), (.74, .24, .42), (-.62, .0, .74))
    for f in FF:
        f.R.parent = E
    hl = [K.light("SPOT", (-1.25, sd * .28, .66), 46, (1, .84, .55), .1, angle=48) for sd in (-1, 1)]
    for o in hl:
        o.parent, o.rotation_euler = E, (PI / 2 - .10, 0, PI / 2)
    pf = R.puff(40, 6, (.62, .44, .22))

    def anim(t, lt, u):
        k = ease(seg(u, 0, .9))
        y = lerp(17.0, 3.9, k)
        x = lerp(2.4, .25, ease(seg(k, 0, .6)))
        v = seg(k, .72, .92)
        zz = .55 * math.sin(PI * v)
        E.location = (x, y, zz + .02 * math.sin(28 * t))
        E.rotation_euler = (.04 * math.sin(6 * t), .22 * math.cos(PI * v) * (0 < v < 1), PI / 2 + lerp(.35, -.10, k))
        for w_ in WH:
            w_.rotation_euler.y = y / .3
        for i, (f, p) in enumerate(zip(FF, PO)):
            f.R.location = (p[0], p[1], p[2] + .10 * math.sin(PI * v) * (i > 0))
            f.R.rotation_euler.z = -PI / 2
            up = 1. if i else 0.
            f.pose(t, look=(0, .1), wide=.8, brow=.8, tilt=.08 * math.sin(5 * t + i), lean=.05, blink=(lt - .5 - .3 * i) % 2.4,
                   a=(.17, -.40, .80) if not i else (.22, -.12, 1.42), b=(-.17, -.40, .80) if not i else (-.40, -.2, .80))
        pf((x, y + 1.2, .05), (lt * 1.3) % 1, .8)
        dolly(u, (-1.6, -.6, .65), (-.95, -.3, .95), (.6, 6.5, 1.0), (.15, 4.2, 1.15), 21, (.05, -.05))
        return {}
    return anim


def s_count(S, T):
    """At the top, in the daylight: a board with fifty hooks for the lamps; Burghi goes along it with his finger and does not dare to look; most hooks are full, the last one is empty."""
    Q.lawn("hol39", .95)
    L.key(1.1, (0, 2.8, 1.))
    b = Q.burghi(False, "lid")
    bd = K.empty("hbd", (.45, 3.35, 1.05))
    box(O.WOOD(1), bd, (0, 0, 0), (2.3, .07, 1.5), bevel=.02)
    lm = glow("g_ml", (1, .78, .36), 2.2)
    HK = []
    for i in range(50):
        x, zz = -1.0 + .222 * (i % 10), .56 - .27 * (i // 10)
        ball(O.BRASS(), bd, (x, -.05, zz + .05), .014)
        e = K.empty("hlm", (x, -.06, zz + .04), bd)
        cyl(O.BRASS(), e, (0, -.01, -.075), .036, .05, (PI / 2, 0, 0), 26, .006)
        ring(O.BRASS(), e, (0, 0, -.02), .024, .005, (PI / 2, 0, 0))
        ball(lm, e, (0, -.038, -.075), (.027, .010, .027))
        HK.append(e)
    for x in (-1., 1.):
        box(O.WOOD(0), bd, (x, .04, -.6), (.09, .09, 1.4))

    def anim(t, lt, u):
        for i, e in enumerate(HK):
            e.rotation_euler.y = .10 * math.sin(3 * t + i) * (i > 40)
            e.hide_render = i == 49
            for c in e.children:
                c.hide_render = i == 49
        k = ease(seg(u, .05, .85))
        bu(T, t, lt, b, lerp(-.35, .55, k), 2.62, -.35, wide=.75, look=(.6, lerp(.6, -.1, k)), brow=-.9, yaw=-.15, tilt=.06 * math.sin(3 * t), arms=(1.0, lerp(2.1, 1.75, k)), shake=.5, blink=(lt - .6) % 1.2)
        dolly(u, (-.75, -.10, 1.05), (.75, .15, 1.0), (.0, 3.1, .98), (.65, 3.1, .95), 23, (.04, -.04))
        return {}
    return anim


def s_all(S, T):
    """The cage comes up into the sun, the gate opens, and they pour out: one, five, twenty, helmets fly into the golden sky; the last lamp clicks on its hook; Ziad throws his arms up."""
    Q.shore("hol39", 1.15, y=17.)
    L.key(1.2, (0, 3.6, 1.1))
    K.terrain("yrd", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (30, 13), 90, lambda x, y: .05 * K.fbm(x, y, 1, 3)).location = (0, 6, 0)
    c = Q.Cage((1.3, 6.6, 0), 1., 2.)
    for x in (-1.4, 1.4):
        K.tube("hfr", [(1.3 + x, 6.6, 0), (1.3 + .25 * x, 6.6, 5.2)], .09, mat("g_twr", (.62, .20, .035), .5), None)
    cyl(O.BRASS(), None, (1.3, 6.6, 5.2), .5, .12, (PI / 2, 0, 0), 60)
    z = Q.ziad((-1.25, 3.2, 0), .20, **HD)
    FF = [Q.miner(i, (0, 0, 0), 0, .92) for i in range(9)]
    HT = [Q.lid(None, (0, 0, -9), 1., ((.80, .42, .030), (.62, .16, .030), (.16, .26, .060))[i % 3]) for i in range(9)]
    for f in FF[:0]:
        pass
    q = np.random.default_rng(4).random((9, 4))
    TG = [(-.35, 3.9), (.45, 3.5), (1.25, 3.8), (-.7, 5.0), (.15, 4.8), (1.0, 4.9), (2.0, 4.5), (-1.5, 5.4), (2.5, 5.6)]

    def anim(t, lt, u):
        for i, f in enumerate(FF):
            k = ease(seg(lt, .05 + .07 * i, .75 + .10 * i))
            f.R.location = (lerp(1.3, TG[i][0], k), lerp(6.4, TG[i][1], k), .16 * abs(math.sin(7 * t + i)))
            up = ease(seg(lt, .7 + .05 * i, .95 + .05 * i))
            f.hat.scale = (.001 if up > .5 else 1.,) * 3
            f.pose(t, look=(0, .5 * up), wide=.5, brow=.8, nod=-.12 * up, tilt=.10 * math.sin(6 * t + 2 * i), blink=(lt - .4 - .2 * i) % 2.3, talk=.6 + .4 * math.sin(9 * t + i), a=(.42, -.10, lerp(.8, 1.52, up)), b=(-.42, -.10, lerp(.8, 1.52, up)))
            v = max(0, lt - .83 - .05 * i)
            zz = 1.35 + (4.2 + q[i, 0]) * v - 4.9 * v * v * .75
            HT[i].location = (TG[i][0] + (q[i, 1] - .5) * v, TG[i][1] - .3 * v, zz if v > 0 and zz > .1 else (-9 if v <= 0 else .06))
            HT[i].rotation_euler = (4 * v * (q[i, 2] - .3) * (zz > .1), 5 * v * (q[i, 3] - .5) * (zz > .1), 3 * v)
        zi(T, t, z, (.50, -.10, 1.85 + .05 * math.sin(6 * t), 1.5, 0), (-.50, -.10, 1.85 - .05 * math.sin(6 * t), 1.5, 0), ease(seg(lt, .1, .45)), yaw=.15, pitch=-.10, brows=1., blink=lt - 1.3)
        dolly(u, (.9, -1.5, 1.0), (-.3, -1.2, 1.35), (.1, 4.2, 1.35), (.05, 4.2, 1.75), 20, (.05, -.04))
        return {}
    return anim


def s_hug(S, T):
    """Burghi tries to hug them all at once: his arms are too short for nine; they close round him until only his hat with the lamp looks out of the heap, and his little wheel turns in the air."""
    Q.shore("hol39", 1.1, y=16.)
    L.key(1.2, (0, 2.9, .9))
    K.terrain("yrd", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (30, 13), 90, lambda x, y: .05 * K.fbm(x, y, 1, 3)).location = (0, 6, 0)
    b = Q.burghi(False, "lid")
    n = 7
    FF = [Q.miner(i, (0, 0, 0), 0, .92) for i in range(n)]
    z = Q.ziad((1.75, 3.6, 0), -.45, **HD)

    def anim(t, lt, u):
        k = ease(seg(lt, .9, 1.7))
        lf = ease(seg(lt, 1.7, 2.3))
        bu(T, t, lt, b, 0, 2.85, 0, z=.34 * lf, wide=.8, look=(.5 * math.sin(3 * t) * (1 - k), .1 + .4 * k), brow=.5, tilt=.14 * math.sin(4 * t) * (1 - .5 * k), arms=(1.6 + .3 * math.sin(5 * t), 1.6 + .3 * math.sin(5 * t)), blink=lt - 1.5)
        for i, f in enumerate(FF):
            a = -.35 + (PI + .7) * i / (n - 1)
            r = lerp(2.0, .60, k)
            x, y = r * math.cos(a) * 1.05, 2.98 + r * math.sin(a) * .8
            f.R.location = (x, y, .05 * abs(math.sin(6 * t + i)))
            f.R.rotation_euler.z = lerp(0, math.atan2(-(0 - x), -(-(2.9 - y))) if 0 else -math.copysign(.9, x) * abs(math.cos(a)), k)
            f.pose(t, look=(-.4 * math.cos(a), -.2), wide=.3, brow=.6, lean=.14 * k, tilt=.10 * math.sin(3 * t + i), blink=(lt - .5 - .25 * i) % 1.9, talk=.5 + .5 * math.sin(8 * t + 2 * i), a=(.22, -.40, .86), b=(-.22, -.40, .86))
        zi(T, t, z, (.30, -.30, 1.25, .8, .3), (-.14, -.32, 1.25, .8, -.3), ease(seg(lt, .3, .7)), yaw=.30, brows=.9, blink=lt - 2.)
        dolly(u, (-1.2, -.7, 1.05), (.35, -.45, 1.10), (.10, 2.9, .92), (.15, 2.9, 1.05), 23, (-.04, .04))
        return {}
    return anim
