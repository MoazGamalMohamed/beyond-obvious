"""FILM 44, scene 3: a long queue.

Lines: 0 B wait a moment, Ziad! what is sound, really? | 1 Z imagine a long queue of people... and I push the first one! | 2 B so he pushes his neighbour... and his neighbour pushes his neighbour! | 3 Z that is sound! nobody travels... but the push travels! | 4 B you mean... this passenger is not air? | 5 Z he is a message... carried by the air! | 6 B and how fast is he? for my car is old! | 7 Z three football pitches... in one second! | 8 B three pitches?! come on! fasten the belts!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(7, 7, "Nautilus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ask)), dict(t0=w(1) - .3, f=live(s_queue)), dict(t0=w(2) - .3, f=live(s_hats)), dict(t0=w(3) - .3, f=live(s_stay)),
            dict(t0=w(4) - .3, f=live(s_hand)), dict(t0=w(5) - .3, f=live(s_letter)), dict(t0=w(6) - .3, f=live(s_old)), dict(t0=w(7) - .3, f=live(s_pitch)),
            dict(t0=w(8) - .3, f=live(s_belts))]


KIND = ("mason", "captain", "sailor", "clerk1", "diver", "expert1", "clerk2", "lady", "officer", "curator")


def _stage(n=0):
    """An airy plank of a pier over the clouds of morning."""
    hb(MUST() if n else S0.TOM(), None, (0, 3.6, -.05), (9., .95, .05), bevel=.03)
    for i in range(16):
        cyl(O.WOOD(1), None, (-7.5 + i, 4.42, .28), .025, .56)
    cyl(O.WOOD(1), None, (0, 4.42, .57), .03, 17, (0, PI / 2, 0))


def _wave(x, t, v=3.2, L=11., w=.55):
    """How far the push has moved a body that stands at x: a bump that runs to the right and comes round again."""
    p = (v * t) % L - 4.6
    return math.exp(-((x - p) / w) ** 2)


def s_ask(S, T):
    """The taxi brakes in the air so hard that it stands on its nose; the Sound flops against the front seat; Burghi turns round, takes a school pointer, taps on the belly of the Sound: at each tap rings run over him, and a deep note shakes the hat off."""
    P.air("morn44", 1.2)
    sea, c = Sea(), clouds(9, 11)
    tr = Trip(T)
    ST = K.tube("pnt", [(0, 0, 0)] * 3, .012, O.WOOD(1), None, [1, .8, .4])
    TP = ball(S0.TOM(), None, (0, 0, 0), .03)
    keylight(1.2, (0, 2.9, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        br = seg(u, .04, .12) * math.exp(-4 * max(0, u - .12) * lt / max(u, 1e-6) / 2)
        k = .5 + .5 * math.sin(9 * lt)
        ta = seg(u, .30, .38) * (k > .8)
        tr.put(t, lt, (.1, 3.1 - .3 * br, .32 + .25 * br), .30, .50 * br, 0, .16, km=160, speed=.6, bm=dict(loc=(.05, 1.0 - .25 * br, .5), s=1.1 * (1 + .03 * ta), look=(-.5, -.5), wide=1.1, brow=.9, jaw=.15 + .2 * ta, amp=.6 + 1.6 * ta, tilt=.04 * math.sin(3 * t)),
               bp=(-.35, -.16, 1.1 * ease(seg(u, .16, .30))), b=dict(look=(.7, .2), wide=1., brow=.5, tilt=.10 * math.sin(2.2 * t), arms=(1.5 + .25 * k, .7)), zk=dict(yaw=-.5, brows=.8))
        a = Vector((-.02, 2.55, 1.10))
        b = Vector((.36 - .10 * (1 - k), 3.05, 1.55 + .12 * (1 - k)))
        A.pts(ST, [a, a.lerp(b, .5), b])
        TP.location = b
        if u < .22:
            ST.location, TP.location = (0, 0, -9), (0, 0, -9)
        else:
            ST.location = (0, 0, 0)
        dolly(u, (.75, -1.15, 1.75), (-.35, -.95, 1.55), (.05, 3.1, 1.25), (.08, 3.1, 1.35), 26, (.07, -.05))
        return {}
    return anim


def s_queue(S, T):
    """An endless queue of people with cases over the sea of clouds; Ziad, sleeves up, spits into his hands, pushes the last one in the back; the whole row looks round, annoyed, one after the other."""
    P.air("morn44", 1.25)
    c = clouds(16, 4, box_=((-9, 9), (6, 20), (-1.2, 1.2)), s=(.8, 1.6))
    _stage()
    FK = [(Z.folk(KIND[i % 10], (0, 0, 0), PI / 2, .95), -1.55 + .66 * i) for i in range(11)]
    z = T0.ziad()
    keylight(1.3, (0, 3, 1.4))

    def anim(t, lt, u):
        c(t)
        q = .52
        ps = ease(seg(u, .34, q))
        d = max(0, u - q) * lt / max(u, 1e-6)
        x = -2.95 + .52 * ps
        z.location = (x, 3.45, 0)
        zi(T, t, z, (lerp(.10, .50, ps), -.34, lerp(1.05 + .05 * math.sin(14 * t), 1.12, ps), .5, .2), (lerp(-.02, .34, ps), -.40, lerp(1.05 - .05 * math.sin(14 * t), 1.02, ps), .5, .2), 1, yaw=1.05, pitch=-.05, lean=.18 * ps, brows=.7, blink=lt - .8)
        for i, (f, x0) in enumerate(FK):
            g = d * 5.0 - (x0 + 1.55)
            k = math.exp(-(g / .50) ** 2) if d > 0 else 0
            ang = 1.1 * seg(g, .5, .9) * (1 - seg(g, 2.2, 2.8)) if d > 0 else 0
            f.R.location = (x0 + .20 * k, 3.55, .10 * k)
            f.R.rotation_euler = (0, .16 * k, PI / 2 - ang)
            f.pose(t + i, look=(-.4 * (ang > 0), .1), wide=.85 + .5 * k, brow=.2 + .8 * k - 1.0 * (ang > .3), yaw=-.5 * ang, nod=.03, tilt=.05 * math.sin(2 * t + i), lean=.10 * k, talk=.8 * (ang > .3) * abs(math.sin(9 * t + i)), blink=(t + .37 * i) % 2.9 - 1, a=(.30, -.22 - .2 * k, .72 + .3 * k), b=(-.30, -.22 - .2 * k, .72 + .3 * k), bob=.01)
        dolly(u, (-1.55, -1.6, 1.30), (.55, -1.75, 1.55), (-1.15, 3.5, .98), (.55, 3.5, 1.0), 24, (-.05, .05))
        return {}
    return anim


def s_hats(S, T):
    """From above: only hats in a row; the bump runs through them, hat after hat hops up and lands on the head of the next one; Burghi rolls along beside with a stop watch and tries to keep pace."""
    P.air("wide44", 1.2)
    c = clouds(18, 9, box_=((-7, 7), (0, 12), (-4.5, -2.2)), s=(.8, 1.5))
    _stage(1)
    m = [S0.TOM(), PETR(), MUST(), CREAM(), O.WOOD(1)]
    FK = [(Z.folk(KIND[(3 * i) % 10], (0, 0, 0), PI / 2, .95), -4.2 + .60 * i) for i in range(16)]
    HT = []
    for i in range(16):
        E = K.empty("hat", (0, 0, 0))
        V.lathe("hat", [(0, .17), (.10, .175), (.155, .15), (.16, .02), (.30, .0), (.30, -.015), (.15, -.01)], m[i % 5], E, n=44)
        ring(INK(), E, (0, 0, .035), .160, .014)
        HT.append(E)
    b = T0.burghi()
    keylight(1.4, (0, 2.4, 2.4))

    def anim(t, lt, u):
        c(t)
        p = -4.6 + 1.9 * lt % 9.6
        for i, (f, x0) in enumerate(FK):
            k = math.exp(-((x0 - p) / .42) ** 2)
            f.R.location = (x0 + .18 * k, 3.5, 0)
            f.R.rotation_euler = (0, .15 * k, PI / 2)
            f.pose(t + i, look=(0, .8), wide=.9 + .4 * k, brow=.9 * k, yaw=0, nod=-.15, tilt=0, lean=.08 * k, talk=k, blink=9, a=(.34, -.25, .7 + .5 * k), b=(-.34, -.25, .7 + .5 * k), bob=.01)
            HT[i].location = (x0 + .20 * k, 3.5, 1.56 + .55 * k)
            HT[i].rotation_euler = (.08, .5 * k, .1 * i + 2.5 * k)
        bu(T, t, lt, b, p - .1, 2.55, .75, z=0, look=(.6, .5), wide=1.2, brow=.6, tilt=.12, arms=(2.0 + .3 * math.sin(12 * t), 1.6), blink=lt - 1.)
        dolly(u, (-1.6, .35, 5.3), (1.5, .55, 4.9), (-1.1, 3.35, .8), (1.3, 3.35, .8), 25, (-.10, .10))
        return {}
    return anim


def s_stay(S, T):
    """Close along the row: every shoe stands in its own painted footprints and doesn't leave them; only a paper boat, handed from chest to chest by the push, sails away over the whole row; Ziad walks along with it."""
    P.air("morn44", 1.25)
    c = clouds(14, 21, box_=((-9, 9), (6, 20), (-1.2, 1.6)), s=(.8, 1.6))
    _stage()
    FK = [(Z.folk(KIND[(7 * i + 2) % 10], (0, 0, 0), 0, .95), -4.2 + .74 * i) for i in range(13)]
    for _, x in FK:
        for q in (-1, 1):
            ball(S0.TOM(), None, (x + q * .11, 3.28, .003), (.075, .15, .006))
    BT = K.empty("pbt", (0, 0, 0))
    pp = K.pbr("t_ppr", (.80, .72, .50), .9)
    pp.use_backface_culling = False
    K.mesh("pbt", [(-.34, 0, .16), (-.20, -.10, 0), (.20, -.10, 0), (.34, 0, .16), (.20, .10, 0), (-.20, .10, 0), (0, 0, .36), (-.15, 0, .10), (.15, 0, .10)], [(0, 1, 2, 3), (3, 4, 5, 0), (1, 5, 4, 2), (6, 7, 8)], pp, BT)
    z = T0.ziad()
    keylight(1.3, (0, 2.9, 1.3))

    def anim(t, lt, u):
        c(t)
        p = lerp(-2.6, 2.7, u)
        for i, (f, x0) in enumerate(FK):
            k = math.exp(-((x0 - p) / .50) ** 2)
            f.R.location = (x0 + .10 * k * math.sin(3 * (p - x0)), 3.55, 0)
            f.R.rotation_euler = (0, .22 * k, 0)
            f.pose(t + i, look=(np.clip((p - x0) * .7, -.8, .8), .2), wide=.9 + .3 * k, brow=.3 + .6 * k, yaw=np.clip((p - x0) * .3, -.5, .5), nod=.05, tilt=.05 * math.sin(2 * t + i), lean=0, talk=.6 * k, blink=(t + .41 * i) % 3.1 - 1, a=(lerp(.30, .14, k), -.34, lerp(.70, 1.52, k)), b=(lerp(-.30, -.14, k), -.34, lerp(.70, 1.52, k)), bob=.01)
        BT.location = (p, 3.10, 1.56 + .05 * math.sin(7 * lt))
        BT.scale = (1.4,) * 3
        BT.rotation_euler = (.12 * math.sin(4 * t), .16 * math.sin(6 * lt), .1)
        x = p - .85
        z.location = (x, 2.55, .025 * abs(math.sin(5 * lt)))
        zi(T, t, z, (.36, -.26, 1.18, .3, .2), (-.26, -.24, .98 + .06 * math.sin(5 * lt), -.1, .1), 1, yaw=.55, brows=.8, blink=lt - .8)
        dolly(u, (-2.1, -1.0, 1.15), (1.35, -1.1, 1.45), (-1.75, 3.2, 1.00), (1.5, 3.2, 1.05), 26, (-.05, .05))
        return {}
    return anim


def s_hand(S, T):
    """Burghi puts his claw right into the passenger: it comes out again on the other side and waves; the passenger giggles; Burghi's hat falls through him and lands behind; you can see the horizon through his belly."""
    P.air("morn44", 1.2)
    sea, c = Sea(), clouds(8, 31)
    bm = T0.Boom()
    hb(MUST(), None, (0, 3.2, -.02), (2.4, 1.0, .06), bevel=.04)
    b = T0.burghi()
    G_ = K.empty("clw", (0, 0, 0))
    ball(CREAM(), G_, (0, 0, 0), (.055, .055, .07))
    for q in (-1, 0, 1):
        ball(S0.TOM(), G_, (q * .05, 0, .09), (.022, .022, .055), (0, q * .4, 0))
    AR = K.tube("arx", [(0, 0, 0)] * 20, .026, PETR(), None)
    keylight(1.3, (0, 2.8, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        i_ = ease(seg(u, .16, .46))
        gi = seg(u, .46, .52) * (1 - seg(u, .92, 1))
        bm.put(t, (.45, 3.6, .02), 1.25, -.15, look=(-.6 + .9 * gi, -.3), wide=1.05 - .3 * gi, brow=.9, jaw=.12 + .55 * gi * abs(math.sin(16 * t)), amp=.7 + 1.2 * gi, tilt=.05 * gi * math.sin(18 * t), arms=(.4 + .5 * gi, .4 + .5 * gi), clear=.35 + .4 * i_, blink=lt - 1.2)
        bu(T, t, lt, b, -1.35, 2.75, .75, z=.05, look=(.6, .2), wide=.95 + .4 * gi, brow=.3 + .7 * gi, tilt=.08 * math.sin(2 * t), arms=(1.0, 1.6), blink=lt - 1.)
        a = Vector((-1.10, 2.68, .92))
        e = a.lerp(Vector((1.92, 3.25, 1.22 + .10 * gi * math.sin(9 * t))), i_)
        A.pts(AR, [a.lerp(e, k) + Vector((0, 0, .10 * math.sin(PI * k))) for k in np.linspace(0, 1, 20)])
        G_.location = e
        G_.rotation_euler = (0, lerp(1.4, .3 + .5 * math.sin(9 * t), gi), 0)
        dolly(u, (-.75, -1.2, 1.35), (.45, -1.1, 1.50), (.05, 3.1, 1.02), (.18, 3.1, 1.10), 25, (.05, -.06))
        return {}
    return anim


def s_letter(S, T):
    """The passenger's suitcase springs open: only one envelope as big as a door comes out with a red seal in the shape of a volcano; small clouds with little hands pass it on to each other across the picture; Ziad sees it off with a wave."""
    P.air("wide44", 1.25)
    sea = Sea()
    m = K.pbr("t_cld", (.80, .70, .46), .95, bump=.4, bscale=10)
    CL = []
    r = random.Random(3)
    for i in range(6):
        E = K.empty("cl", (0, 0, 0))
        for k in range(6):
            a = (k - 2.5) / 2.5
            ball(m, E, (.46 * a, r.uniform(-.06, .06), .10 * (1 - a * a)), (.24 - .05 * abs(a), .20, .22 - .07 * abs(a)))
        ey = Eyes(E, (0, -.22, .10), .75)
        HN = [ball(m, E, (0, 0, 0), .075) for _ in range(2)]
        CL.append((E, ey, HN))
    EN = K.empty("env", (0, 0, 0))
    hb(CREAM(), EN, (0, 0, 0), (.62, .015, .40), bevel=.01)
    for q in (-1, 1):
        K.tube("ens", [(q * .60, -.022, .38), (0, -.022, -.02)], .008, O.WOOD(1), EN)
    V.lathe("sel", [(0, .03), (.10, .03), (.125, .012), (.13, 0)], S0.TOM(), EN, n=40, wave=.08, k=9).rotation_euler = (PI / 2, 0, 0)
    K.prim("cone", "sel", MUST(), EN, loc=(0, -.055, .01), rot=(0, 0, 0), radius1=.055, radius2=.018, depth=.075, vertices=24)
    z = T0.ziad()
    hb(MUST(), None, (-1.5, 2.95, -.02), (.75, .55, .06), bevel=.04)
    keylight(1.3, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        p = lerp(-.65, 3.2, u ** 1.2)
        EN.location = (p, 3.2, 1.42 + .10 * math.sin(4.2 * p + .6) + .05 * math.sin(3 * t))
        EN.rotation_euler = (0, .12 * math.cos(4.2 * p + .6), -.1)
        for i, (E, ey, HN) in enumerate(CL):
            x = -.65 + .85 * i
            k = math.exp(-((x - p) / .65) ** 2)
            E.location = (x + .06 * math.sin(1.7 * t + i), 3.55, .62 + .06 * math.sin(2 * t + i))
            ey.put(look=(np.clip((p - x) * .8, -.8, .8), .7), wide=.95 + .3 * k, blink=(t + .5 * i) % 2.8 - 1, brow=.7)
            for q, h in zip((-1, 1), HN):
                h.location = (q * lerp(.42, .26, k), -.30, lerp(.05, .42, k))
        z.location = (-1.55, 2.95, .05)
        zi(T, t, z, (.30, -.24, 1.60 + .05 * math.sin(9 * t), .35 * math.sin(9 * t), 1.), (-.24, -.30, 1.06, -.1, .1), 1, yaw=.7, brows=.9, blink=lt - .8)
        dolly(u, (-.95, -1.25, 1.30), (.85, -1.35, 1.45), (-.25, 3.2, 1.12), (.55, 3.2, 1.18), 25, (-.05, .05))
        return {}
    return anim


def s_old(S, T):
    """Burghi pats the bonnet: the headlamp falls out on its spring, a wheel squeaks away by itself, one wing droops, steam from the seams; he quickly holds everything with four hands: his own two, a foot and his hat."""
    P.air("morn44", 1.2)
    sea, c = Sea(), clouds(8, 41)
    hb(CANV(), None, (0, 3.0, -.04), (3.2, 1.5, .05), bevel=.03)
    tx = Taxi(1.)
    b = T0.burghi()
    SP = K.tube("lsp", [(0, 0, 0)] * 60, .014, O.BRASS(), None)
    LM = K.empty("lsm", (0, 0, -9))
    V.lathe("lsm", [(0, -.10), (.10, -.09), (.15, 0), (.13, .02), (0, .02)], O.BRASS(), LM, n=40)
    ball(glow("t_hdl", (1, .74, .34), 2.2), LM, (0, 0, .02), (.12, .12, .05))
    WH = K.empty("whl", (0, 0, 0))
    ring(INK(), WH, (0, 0, 0), .17, .045, (0, PI / 2, 0))
    for k in range(5):
        cyl(O.BRASS(), WH, (0, .08 * math.cos(k * 1.257), .08 * math.sin(k * 1.257)), .012, .16, (PI / 2 - k * 1.257, 0, 0))
    PF = [Puffs(10, (.74, .66, .44), .7) for _ in range(3)]
    keylight(1.3, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .40
        d = max(0, u - q) * lt / max(u, 1e-6)
        sh = math.exp(-1.6 * d) * (d > 0)
        tx.put(t, (.35, 3.0, .32 - .06 * seg(u, .6, .66)), .55, 0, .05 * sh * math.sin(30 * d) + .14 * ease(seg(u, .6, .66)), .03, km=160, puff=False, speed=0)
        a = Vector((-.42, 1.85, .72))
        e = a + Vector((-.22 * seg(u, q, q + .03), -.55 * seg(u, q, q + .03), .10 - .32 * seg(u, q, q + .05) + .10 * sh * math.sin(14 * d)))
        if d > 0:
            A.pts(SP, [a.lerp(e, k) + Vector((.05 * math.cos(k * 40), 0, .05 * math.sin(k * 40))) for k in np.linspace(0, 1, 60)])
            LM.location = e
        else:
            LM.location = (0, 0, -9)
        SP.location = (0, 0, 0) if d > 0 else (0, 0, -9)
        LM.rotation_euler = (1.7 + .4 * sh * math.sin(14 * d), .2, 0)
        rl = 1.3 * d
        WH.location = (.95 + rl, 1.75 - .15 * rl, .21) if d > 0 else (.95, 1.75, -9)
        WH.rotation_euler = (0, 0, PI / 2 - .1)
        for i, p in enumerate(PF):
            p.put(t, (.1 + .3 * i, 2.6 + .2 * i, .9) if d > 0 else (0, 0, -9), (.1 * (i - 1), -.1, .7), .12)
        k = seg(u, q + .10, q + .2)
        bu(T, t, lt, b, -1.10, 2.10, .85, z=0, look=(.5, -.2 + .3 * k), wide=.95 + .4 * k, brow=.2 + .8 * k, tilt=.20 * k + .05 * math.sin(3 * t), arms=(lerp(1.5 + .35 * abs(math.sin(7 * lt)) * (d == 0), 2.0, k), lerp(.6, 2.2, k)), blink=lt - 1.)
        dolly(u, (-.95, -1.2, 1.15), (.25, -1.25, 1.35), (-.02, 2.6, .90), (.08, 2.6, .95), 25, (-.05, .05))
        return {}
    return anim


def s_pitch(S, T):
    """Three football pitches lie one behind the other over the sea like stepping stones; a referee's whistle: the Sound dashes over all three in one blink, the goal nets blow out behind him, the corner flags bow; Ziad with a stop watch has not even pressed it."""
    P.air("wide44", 1.3)
    sea = Sea(SEA44(1))
    gr = [K.pbr("t_gr%d" % i, cc, .9, bump=.6, bscale=60) for i, cc in enumerate(((.085, .20, .035), (.12, .26, .045)))]
    FL, NT = [], []
    for k in range(3):
        y0 = 5.2 + 4.4 * k
        z0 = .10 + .42 * k
        for j in range(8):
            hb(gr[j % 2], None, (.4, y0 - 1.75 + .5 * j, z0), (1.9, .25, .06), bevel=.0)
        for q in (-1, 1):
            hb(CREAM(), None, (.4 + q * 1.8, y0, z0 + .063), (.02, 1.92, .004), bevel=0)
            hb(CREAM(), None, (.4, y0 + q * 1.92, z0 + .063), (1.82, .02, .004), bevel=0)
            hb(CREAM(), None, (.4, y0 + q * 1.55, z0 + .063), (.72, .015, .004), bevel=0)
        hb(CREAM(), None, (.4, y0, z0 + .063), (1.8, .02, .004), bevel=0)
        ring(CREAM(), None, (.4, y0, z0 + .064), .45, .016).scale = (1, 1, .3)
        for q in (-1, 1):
            for x in (-.42, 1.22):
                cyl(CREAM(), None, (x, y0 + q * 1.92, z0 + .32), .022, .55)
            cyl(CREAM(), None, (.4, y0 + q * 1.92, z0 + .59), .022, 1.66, (0, PI / 2, 0))
            for x in (-1.4, 2.2):
                E = K.empty("flg", (x, y0 + q * 1.92, z0 + .06))
                cyl(O.WOOD(1), E, (0, 0, .22), .012, .44)
                K.mesh("flg", [(0, 0, .44), (.20, 0, .37), (0, 0, .30)], [(0, 1, 2)], S0.TOM(), E)
                FL.append((E, y0 + q * 1.92))
        NT.append(y0)
    bm = T0.Boom()
    PF = Puffs(16, (.74, .66, .44), .7)
    z = T0.ziad()
    WA = K.empty("wat", (0, 0, 0))
    V.lathe("wat", [(0, -.02), (.085, -.02), (.10, 0), (.085, .02), (0, .02)], O.BRASS(), WA, n=40).rotation_euler = (PI / 2, 0, 0)
    cyl(CREAM(), WA, (0, -.022, 0), .078, .006, (PI / 2, 0, 0))
    cyl(O.BRASS(), WA, (0, 0, .12), .018, .05)
    HD = hb(INK(), WA, (0, -.03, .03), (.006, .003, .035), bevel=0)
    hb(MUST(), None, (-1.15, 2.6, -.02), (.75, .55, .06), bevel=.04)
    keylight(1.2, (0, 2.5, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        q = .62
        f = seg(u, q, q + .09)
        y = lerp(4.0, 21., f)
        zz = .18 + .42 * (y - 5.2) / 4.4
        cr = ease(seg(u, .40, q - .01))
        far = seg(u, q + .09, q + .10)
        bm.put(t, (.45, y, max(-.3, zz)), 1.05 * (1 - .10 * cr * (1 - f)), 0 if u < .3 else PI * ease(seg(u, .30, .44)), look=(-.4, .3), wide=1.1, brow=.5, jaw=.3, amp=1.4, tilt=.05 * math.sin(20 * t) * cr, blink=9)
        PF.put(t, (.45, min(y, 15), max(-.2, zz)), (0, -.5, .4), .35 * (f > 0) * (1 - far) + .001)
        for E, yy in FL:
            g = (u - q - .09 * (yy - 4) / 17) * lt / max(u, 1e-6)
            E.rotation_euler = (-1.1 * math.exp(-2.2 * g) * math.cos(9 * g) if g > 0 else 0, .06 * math.sin(3 * t + yy), .3)
        z.location = (-1.15, 2.6, .05)
        up = ease(seg(u, .06, .24))
        h = (.34, -.34, 1.22 + .10 * up)
        zi(T, t, z, h[:3] + (.1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55 - .4 * f, pitch=.12 * (1 - f), brows=.6 + .6 * f, tilt=.10 * f, blink=lt - .8)
        WA.location = (-1.15 + h[0] - .01, 2.6 + h[1] - .09, .05 + h[2] + .08)
        HD.rotation_euler = (0, .3 * seg(u, q + .16, q + .2), 0)
        dolly(u, (-.55, -1.1, 1.75), (.40, -.9, 1.95), (.10, 4.2, .85), (.20, 4.2, .95), 24, (-.05, .05))
        return {}
    return anim


def s_belts(S, T):
    """The belts click: Ziad, Burghi, and a belt as long as a ship's rope around the belly of the passenger, which squeezes him to an hourglass; Burghi pulls a lever; propeller, flames of gold, the clouds become stripes, the picture leans."""
    P.air("morn44", 1.2)
    sea = Sea()
    tr = Trip(T)
    lm = K.pbr("t_blt", (.045, .16, .12), .6)
    BE = ring(lm, None, (0, 0, 0), 1., .045)
    hb(O.BRASS(), BE, (0, -1.02, 0), (.12, .03, .10), bevel=.02)
    m = glow("t_stk", (1, .84, .52), .8)
    r = random.Random(8)
    SK = [(K.tube("stk", [(0, 0, 0), (0, 1, 0)], r.uniform(.006, .016), m, None), r.uniform(-4.5, 4.5), r.uniform(.2, 4.2), r.uniform(0, 9), r.uniform(9, 16)) for _ in range(60)]
    c = clouds(8, 51)
    PF = [Puffs(14, (.86, .56, .20), .85) for _ in range(2)]
    keylight(1.25, (0, 2.9, 1.4))

    def anim(t, lt, u):
        c(t)
        q = .56
        go = ease(seg(u, q, q + .10))
        ck = seg(u, .28, .33)
        sq = 1 - .10 * ck * (1 + .5 * math.sin(20 * t) * math.exp(-9 * max(0, u - .33)))
        sea.put(t * (1 + go))
        y = 3.2 - .5 * go + .25 * seg(u, q - .08, q) * (1 - go)
        tx = (.05 + .05 * go * math.sin(31 * t), y, .32 + .22 * go)
        tr.put(t, lt, tx, .06, -.16 * go + .05 * seg(u, q - .08, q) * (1 - go), .06 * go * math.sin(5 * t), .25 + .35 * go, spin=16 + 30 * go, km=160 + int(340 * max(0, u - q) * lt / max(u, 1e-6)), puff=False, bm=dict(loc=(0, 1.0, .5), s=1.12 * sq, look=(.2 * math.sin(2 * t), .1 - .7 * ck * (1 - go)), wide=1.1 + .3 * go, brow=.8, jaw=.1 + .6 * go, amp=.6 + go),
               b=dict(look=(0, .1), wide=1. + .3 * go, brow=lerp(-.5, .8, go), tilt=.05 * math.sin(3 * t), arms=(2.4 - 1.0 * seg(u, q - .06, q), .5)), zk=dict(yaw=-.5 * (1 - go), brows=.9))
        BE.location = (tx[0], y + 1.02, tx[2] + 1.02 + .10 * go)
        k = lerp(1.45, .90, ck)
        BE.scale = (k, k * .86, 1)
        BE.rotation_euler = (.05, 0, .06)
        for o, x, zz, p, v in SK:
            o.location = (x, 14 - (p + v * lt) % 14, zz) if go > .5 else (0, 0, -9)
            o.scale.y = 1.8
        for s, p in zip((-1, 1), PF):
            p.put(t, (tx[0] + .35 * s, y + 1.2, tx[2]) if go > .2 else (0, 0, -9), (0, 2.6, -.1), .20)
        dolly(u, (-.75, -1.15, 1.35), (.35, -1.2, 1.25), (.0, 3.2, 1.35), (.03, 3.2, 1.42), 26 - 3 * go, (.0, .10))
        return {}
    return anim
