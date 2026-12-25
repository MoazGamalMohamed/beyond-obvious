"""FILM 41, scene 1: a rope in the well.

Lines: 0 B I am thirsty! I'll pull the rope out of this well! | 1 Z Burghi... that is no rope! | 2 B a rope with two eyes?! | 3 Z this is a fish! it lives in the well for more than a hundred years! | 4 B a whole century in a well?! who put her here?! | 5 Z the village people... to eat the insects and keep the water clean! | 6 B she cleans for them a whole century... without pay?! | 7 Z and her friend in the well lived longer! a hundred and fifty five years, they say! | 8 B look, Ziad! she writes with her body!"""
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
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_thirst)), dict(t0=w(1) - .3, f=live(s_rope)), dict(t0=w(2) - .3, f=live(s_eyes)), dict(t0=w(3) - .3, f=live(s_meet)),
            dict(t0=w(4) - .3, f=live(s_shaft)), dict(t0=w(5) - .3, f=live(s_village)), dict(t0=w(6) - .3, f=live(s_clean)), dict(t0=w(7) - .3, f=live(s_friend)),
            dict(t0=w(8) - .3, f=live(s_writes))]


def _night(k=1., tgt=(0, 3, 1.), houses=((-4.6, 9., .5, 0), (4.4, 10., -.45, 1), (-7.8, 14, .4, 2), (1.2, 16., .05, 0), (8., 15., -.5, 2)), blades=2600):
    S0.green(k, blades=blades, tgt=tgt)
    for x, y, r, c in houses:
        S0.cottage((x, y, 0), 1.25, r, c)
    S0.moon((-9, 42, 13), 2.4)
    keylight(.95 * k, tgt)


def s_thirst(S, T):
    """A village asleep, a honey moon; Burghi, tongue out, turns the windlass of the old well with all his might; the bucket comes up over the rim, and something in it is coiled up like a wet rope."""
    _night(1.05)
    wl = S0.Well((.25, 3.1, 0))
    b = S0.burghi()
    e = Eel(hat=False)
    fl = GR.fireflies(26, 3, ((-4, 4), (3.4, 9), (.3, 2.2)), (1, .78, .30))

    def anim(t, lt, u):
        fl(t) if callable(fl) else None
        tr = 9.5 * (lt - .25 * math.sin(4.6 * lt))
        zz = lerp(-.25, .86, ease(seg(u, .05, .80)))
        wl.set(-tr, zz, .5 * math.sin(3 * t) * (1 - .6 * u))
        a = tr % (2 * PI)
        bu(T, t, lt, b, 1.72, 2.86, -.35, z=.0, look=(-.5, .10 - .5 * u), wide=.4 + .6 * seg(u, .8, .95), brow=.3 - .6 * math.sin(a), tilt=.10 * math.sin(a), nod=.08 + .10 * math.cos(a), arms=(1.10 + .45 * math.sin(a), .85 + .35 * math.sin(a)), blink=lt - 1.2)
        c = Vector((.25 + .06 * math.sin(3 * t) * (1 - .6 * u), 3.01, zz + .27))
        i = np.linspace(0, 1, 90)
        q = np.stack([c.x + (.10 - .03 * i) * np.cos(17 * i), c.y + (.10 - .03 * i) * np.sin(17 * i), c.z + .09 - .10 * i + .02 * np.sin(5 * t + 9 * i)], 1)
        e.put(q, t, blink=.09, look=(0, 0))
        dolly(u, (-1.7, -1.1, 1.0), (-.5, -.35, 1.55), (.6, 3.2, 1.15), (.55, 3.0, 1.12), 22, (-.05, .04))
        return {}
    return anim


def s_rope(S, T):
    """He pulls it out hand over hand, a metre, two, it does not end, it lies round his wheel in loops; Ziad behind the well has stopped with his mouth open."""
    _night(1.0, blades=1500)
    wl = S0.Well((.45, 3.3, 0))
    b, z = S0.burghi(), S0.ziad()
    e = Eel(hat=False, r=.07, n=130)

    def anim(t, lt, u):
        wl.set(.4, .84, .1 * math.sin(3 * t))
        p = .5 + .5 * math.sin(7 * t)
        bu(T, t, lt, b, -.55, 2.60, .55, z=.0, look=(.45, -.10 - .3 * p), wide=.3, brow=.5, tilt=-.06 + .08 * p, nod=.05, arms=(.75 + .5 * p, 1.45 - .5 * p), blink=lt - .8)
        n = 130
        s = np.linspace(0, 1, n)
        k = .25 + .60 * u
        A_ = S0.even([(-.98 + .5 * math.sin(1.3), 2.0, .07), (-1.25, 2.35, .07), (-1.05, 2.80, .07), (-.60, 2.95, .10), (-.12, 2.55, .11), (-.42, 2.10, .12), (-.95, 2.15, .15), (-1.02, 2.55, .19), (-.70, 2.36, .55), (-.50, 2.22, 1.02), (-.12, 2.42, 1.20 + .05 * p), (.20, 2.95, 1.10), (.42, 3.18, 1.0), (.44, 3.2, .92)], n)
        A_[:, 2] += .02 * np.sin(9 * s - 6 * t) * (s > .5)
        A_[:, 0] += .03 * (1 - s) * math.sin(2 * t) * k
        e.put(A_[::-1] if False else A_, t, blink=.09)
        z.location = (1.45, 3.45, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.32, -.42, 1.32, -.3, .3), ease(seg(u, .1, .4)), yaw=-.35, pitch=.12, tilt=.06, brows=.8, blink=lt - 1.0)
        dolly(u, (-1.0, -.65, 1.05), (.10, -.95, 1.35), (.10, 2.9, .95), (.25, 2.9, 1.08), 24, (.05, -.05))
        return {}
    return anim


def s_eyes(S, T):
    """Nose to nose: the end of the rope in his claw slowly opens two round eyes. They stare. He screams; a wet tail slaps the cap off his head."""
    _night(1.0, tgt=(0, 2.4, 1.4), blades=300)
    b = S0.burghi(hat=False)
    CP = S0.cap(None, (0, 0, 0), 1., (.34, .17, .050))
    e = Eel(hat=False, r=.085)

    def anim(t, lt, u):
        op, sc, sl = seg(u, .12, .24), seg(u, .34, .42), seg(u, .74, .80)
        j = .03 * math.sin(40 * t) * sc * (1 - sl)
        bu(T, t, lt, b, -.42 + j - .10 * sc, 2.65, .45, z=.42, look=(.55, .12), wide=.3 + 1.2 * sc, brow=.2 + .8 * sc, tilt=-.05 - .22 * sl, arms=(.6 + 1.0 * sc, 1.15), blink=lt - .25)
        hd = Vector((.42 - .05 * sc, 2.35, 1.42 + .02 * math.sin(5 * t)))
        tl = Vector(l3((.95, 2.4, .7), (-.30, 2.30, 1.86), ease(sl))) if u < .84 else Vector(l3((-.30, 2.30, 1.86), (.75, 2.4, .8), ease(seg(u, .84, .97))))
        q = S0.even([tuple(hd), (hd.x + .14, hd.y + .03, hd.z - .20), (.50, 2.5, .80), (.80, 2.6, .35), (1.15, 2.55, .75), (.98 - .5 * sl, 2.5, 1.25 + .3 * sl), tuple(tl)])
        e.put(q, t, look=(-.75, .05), wide=.9, lids=1 - op, yaw=-.62, tilt=.06 * math.sin(3 * t), brow=-.4 * sl, smile=-.2 + .8 * sl, blink=lt - 2.0)
        c = CP[0] if isinstance(CP, (tuple, list)) else CP
        f = max(0, u - .77) / .23
        c.location = (-.42 + j - .10 * sc - 1.3 * f, 2.66, 2.20 + 1.6 * f - 2.2 * f * f)
        c.rotation_euler = (0, -7 * f, 0)
        dolly(u, (.10, .35, 1.40), (-.05, .05, 1.52), (.02, 2.5, 1.42), (-.05, 2.5, 1.55), 27, (.03, -.06))
        return {}
    return anim


def s_meet(S, T):
    """Ziad kneels by the bucket; out of the water rises the old lady with her straw bonnet, polite, a little deaf; she bows. Brass numbers hang over her: 100."""
    _night(1.05, blades=1500)
    S0.Well((1.5, 4.3, 0)).set(.3, .86)
    z = S0.ziad()
    bk = S0.bucket(None, (.42, 2.35, 0), 1.5)
    e = Eel(r=.075)
    N_ = S0.number("+100", .30, None, (.42, 2.7, 1.72))
    Bf = AQ.bubbles if False else None                                 # noqa: F841

    def anim(t, lt, u):
        z.location = (-.42, 2.75, -.42)
        zi(T, t, z, (.46, -.46, 1.02 + .04 * math.sin(3 * t), .3, .3), (-.26, -.34, .92, -.2, .2), 1, yaw=.45, pitch=.22, lean=.12, tilt=.08, brows=.5, blink=lt - 1.4)
        r_ = ease(seg(u, .02, .22))
        bw = math.sin(PI * seg(u, .30, .50))
        hd = (.42 + .06 * math.sin(1.4 * t), 2.30 - .10 * bw, lerp(.35, 1.10, r_) - .16 * bw)
        q = S0.even([hd, (hd[0] + .02, 2.36, hd[2] - .22), (.40, 2.36, .55), (.33, 2.38, .30), (.42, 2.46, .22), (.50, 2.36, .20), (.42, 2.28, .20), (.34, 2.36, .20), (.42, 2.44, .19)])
        e.put(q, t, look=(-.5 + .5 * seg(u, .5, .6), .1), wide=.4, yaw=-.35 + .35 * seg(u, .5, .6), nod=.45 * bw, tilt=.10 * math.sin(1.6 * t), blink=lt - 1.0 if u < .6 else lt - 2.9, brow=.3)
        k = ease(seg(u, .55, .72))
        N_.scale = (max(.001, k),) * 3
        N_.location.z = 1.62 + .10 * k + .02 * math.sin(3 * t)
        N_.rotation_euler.z = .10 * math.sin(2 * t)
        dolly(u, (.75, -.15, .72), (.05, .05, 1.12), (.12, 2.5, .85), (.10, 2.5, 1.10), 25, (-.05, .04))
        return {}
    return anim


def s_shaft(S, T):
    """From the bottom of the well: a small round sky above; sun and moon run over it like balls, winter falls in, summer falls in; she lies in the ring of the water and looks up. A century."""
    P.air("nit41", .18)
    R_ = K.empty("sft", (0, 0, 0))
    q = random.Random(3)
    for j in range(-3, 17):
        for i in range(18):
            a = 2 * PI * (i + .5 * (j % 2)) / 18
            hb(S0.STONE(q.randrange(3)), R_, (1.30 * math.cos(a), 1.6 + .55 * j, 1.30 * math.sin(a)), (.21, .26, .09), (0, PI / 2 - a, 0), .05)
    sk = ball(glow("e_skh", (.18, .30, .14), 1.0), None, (0, 12.6, 0), (1.6, .05, 1.6))
    SN = [ball(glow("e_sn%d" % i, c, e_), None, (0, 12.0, 0), .42) for i, (c, e_) in enumerate((((1, .62, .16), 2.2), ((1, .88, .56), 1.0)))]
    L_ = K.light("AREA", (0, 11.4, 0), 900, (1, .82, .5), 1.6, (0, 0, 0))
    L_.visible_glossy = False
    K.light("AREA", (-.5, -.9, .9), 34, (.9, 1, .6), .9, (0, 2.2, 0)).visible_glossy = False
    e = Eel(r=.085)
    D = W.Dots(60, (.86, .84, .66), .30, "e_snw")
    LF = [ball(U.SAFF(), None, (0, 0, 0), (.055, .008, .032)) for _ in range(9)]
    r = np.random.default_rng(5).random((60, 4))

    def anim(t, lt, u):
        day = 2.6 * lt + .9 * lt * lt
        for i, s_ in enumerate(SN):
            a = day + PI * i
            s_.location = (-1.6 * math.cos(a), 12.0, 1.5 * math.sin(a) - .35)
        dl = max(0, math.sin(day))
        L_.data.energy = 180 + 1100 * dl
        g = sk.material_slots[0].material if sk.material_slots else None
        if g:
            OK.ES(g, .15 + .95 * dl)
        a = np.linspace(0, 1, 90)
        th = .55 + 5.4 * a + .35 * t
        P_ = np.stack([(.62 - .10 * a) * np.sin(th), 2.35 + .10 * np.cos(9 * a), -.05 + (.62 - .10 * a) * np.cos(th)], 1)
        P_[:9] += np.array((0, -.35, 0)) * (1 - np.arange(9) / 9)[:, None]
        e.put(P_, t, look=(.3 * math.cos(day), .7), wide=.5, yaw=.1, tilt=.2 * math.sin(t), blink=lt - .9)
        f = (r[:, 0] + .30 * t) % 1
        w_ = .5 + .5 * math.sin(.8 * day)
        D.set(np.stack([.9 * (r[:, 1] - .5) * 2 + .1 * np.sin(5 * f + 9 * r[:, 2]), 11 - 9.6 * f, .9 * (r[:, 2] - .5) * 2], 1), .016 * w_ * r[:, 3] + .0005)
        for i, l_ in enumerate(LF):
            f = (i / 9 + .28 * t) % 1
            l_.location = (.8 * math.sin(2.4 * i + 3 * f), 10.5 - 9 * f, .8 * math.cos(1.7 * i + 2 * f))
            l_.rotation_euler = (5 * f + i, 7 * f, i)
        dolly(u, (.25, -.9, -.35), (-.10, -.25, .05), (0, 6, 0), (0, 6, .1), 24, (.25, -.35))
        return {}
    return anim


def s_village(S, T):
    """Long ago, a golden morning: the whole village at the well; a boy lets a bucket down with great care; in it, a very small eel with very large eyes waves her tail."""
    P.air("mud41", .8)
    S0.K.mesh("trf", [(-30, -4, 0), (30, -4, 0), (30, 50, 0), (-30, 50, 0)], [(0, 1, 2, 3)], K.pbr("e_trm", (.22, .24, .060), .95, bump=.8, bscale=16, col2=(.40, .34, .10), cscale=.7), None)
    S0.grass(1500, ((-7, 7), (1, 14)), .20, 2, (.34, .34, .080))
    for x, y, r, c in ((-4.4, 9., .5, 2), (4.6, 9.4, -.45, 0), (0.4, 14, .0, 1)):
        S0.cottage((x, y, 0), 1.25, r, c, False)
    keylight(.7, (0, 3, 1.))
    wl = S0.Well((0, 3.2, 0))
    F_ = [Z.folk("lady", (-1.25, 3.25, 0), .55, 1.05), Z.folk("mason", (1.35, 3.55, 0), -.5, 1.1), Z.folk("sailor", (.95, 2.45, 0), -.75, .74), Z.folk("clerk2", (-2.0, 4.3, 0), .3, 1.05)]
    e = Eel(r=.040, hat=False)

    def anim(t, lt, u):
        zz = lerp(1.0, .62, ease(seg(u, .15, .9)))
        wl.set(2.5 * u, zz, .25 * math.sin(2.4 * t))
        for i, f in enumerate(F_):
            wv = .10 * math.sin(6 * t + i)
            f.pose(t + i, look=((.4, -.4, -.5, .3)[i], -.4), wide=.4, brow=.4, blink=lt - .6 - .5 * i, bob=.012,
                   a=((.38, -.30, 1.22 + wv), (.30, -.36, .80), (.30, -.42, 1.0 - .1 * u), (.40, -.2, 1.35 + wv))[i], b=((-.30, -.36, .80), (-.42, -.25, 1.25 - wv), (-.30, -.42, 1.0 + .1 * u), (-.35, -.2, .8))[i])
        sw = .03 * math.sin(2.4 * t)
        c = (sw, 3.05, zz + .25)
        q = S0.even([(c[0] - .02, c[1] - .05, c[2] + .30), (c[0], c[1], c[2] + .14), (c[0] + .02, c[1], c[2]), (c[0] + .10, c[1], c[2] - .02), (c[0] + .15, c[1], c[2] + .12), (c[0] + .20 + .05 * math.sin(9 * t), c[1], c[2] + .30)])
        e.put(q, t, look=(.5 * math.sin(t), .3), wide=1.1, yaw=.2 * math.sin(1.5 * t), blink=lt - 1.7)
        dolly(u, (.9, -.5, 1.75), (-.35, .0, 1.35), (0, 3.2, .95), (0, 3.1, .98), 23, (.05, -.04))
        return {}
    return anim


def s_clean(S, T):
    """Inside the well: she sweeps the stones with a brush in her tail, snaps a gnat out of the air, bows; Burghi hangs in the bucket upside down and holds her wage slip: a very round zero."""
    P.air("nit41", .35, (0, 3, 1.2))
    q = random.Random(8)
    for j in range(13):
        for i in range(19):
            a = PI * (i + .5 * (j % 2)) / 18
            hb(S0.STONE(q.randrange(3)), None, (2.3 * math.cos(a), 2.4 + 2.1 * math.sin(a), -.4 + .30 * j), (.09, .19, .14), (0, 0, a), .04)
    K.light("AREA", (.3, 2.6, 4.4), 260, (1, .84, .5), 1.4, (0, 3, .8)).visible_glossy = False
    K.light("AREA", (-1.4, -.4, 1.8), 70, (.8, 1, .62), 1.4, (0, 3, 1.)).visible_glossy = False
    K.light("AREA", (1.8, .2, 1.4), 50, (1, .74, .4), 1.2, (0, 3, 1.)).visible_glossy = False
    g_ = np.linspace(-1, 1, 70)
    a_, b_ = np.meshgrid(2.4 * g_, 2.6 + 2.3 * g_)
    WT = K.mesh("wtr", np.zeros((4900, 3)), OK.grid(70, 70), mat("e_wtr", (.030, .12, .085), .05, coat=1.), None)
    e = Eel(r=.085)
    b = S0.burghi()
    RP = K.tube("rop", [(0, 0, 0)] * 2, .020, mat("e_rop", (.46, .32, .13), .95, bump=.8, bscale=50), None)
    SH = K.empty("slp", (0, 0, 0))
    hb(S0.PAPER(0), SH, (0, 0, 0), (.20, .005, .15), bevel=.002)
    S0.number("0", .20, SH, (0, -.012, -.02), TOM())
    BR = K.empty("brs", (0, 0, 0))
    cyl(S0.WALN(0), BR, (0, 0, .16), .018, .36)
    for i in range(24):
        K.tube("brs", [(-.10 + .20 * (i % 8) / 7, -.03 + .03 * (i // 8), .0), (-.13 + .26 * (i % 8) / 7, -.04 + .04 * (i // 8), -.12)], .007, U.SAFF(), BR)
    GN = [ball(S0.INK(), None, (0, 0, 0), .016) for _ in range(5)]

    def anim(t, lt, u):
        A.put(WT, np.stack([a_, b_, .02 * np.sin(3 * a_ + 2 * t) * np.cos(2.5 * b_ - 1.5 * t)], -1).reshape(-1, 3))
        sn = math.sin(PI * seg(u, .40, .56))
        hd = (-.62 + .15 * sn, 2.30 - .1 * sn, .72 + .22 * sn + .03 * math.sin(2 * t))
        br = (.10 + .20 * math.sin(6 * t), 3.0, 1.16 + .05 * math.cos(6 * t))
        P_ = S0.even([hd, (-.64, 2.42, .42), (-.70, 2.6, .0), (-.45, 2.8, -.16), (-.10, 2.85, .10), (.02, 2.9, .60), (br[0], br[1] - .05, br[2] - .1), (br[0], br[1] - .05, br[2] + .16)])
        e.put(P_, t, look=(.6, .5 - .3 * u), wide=.4 + .5 * sn, open_=1.6 * sn, yaw=.45, tilt=.12 * math.sin(2 * t), blink=lt - 1.1, brow=.2)
        BR.location, BR.rotation_euler = br, (.2, .25 * math.sin(6 * t), 0)
        for i, o in enumerate(GN):
            a = 3.4 * t + 1.3 * i
            o.location = (-.30 + .32 * math.cos(a) * (1 + .3 * i / 5), 2.15 + .2 * math.sin(1.7 * a), 1.15 + .16 * math.sin(2.1 * a) + .05 * i)
            o.hide_render = i == 0 and u > .47
        dw = lerp(1.15, .30, ease(seg(u, 0, .28)))
        bu(T, t, lt, b, .78 + .04 * math.sin(2 * t), 2.55, -.30 + .10 * math.sin(2.1 * t), z=.10 + dw, look=(-.5, -.1), wide=.7, brow=.7, tilt=.10 * math.sin(2 * t), arms=(1.35 + .1 * math.sin(9 * t), .35), blink=lt - .7)
        A.pts(RP, [(.80, 2.75, 1.0 + dw), (.70, 2.9, 5.5)])
        SH.location, SH.rotation_euler = (.30, 2.12, .98 + dw - .30 + .02 * math.sin(9 * t)), (0, -.10 + .05 * math.sin(9 * t), .1)
        dolly(u, (.6, -.55, .55), (-.25, -.35, 1.05), (.05, 2.7, .80), (.08, 2.7, .92), 23, (.06, -.05))
        return {}
    return anim


def s_friend(S, T):
    """A birthday party at the bottom of the well: her old friend with a white moustache and a nightcap, a cake as wide as a table and so many candles that they light the shaft: 155. He blows; one goes out."""
    P.air("nit41", .25, (0, 3, 1.2))
    q = random.Random(9)
    for j in range(13):
        for i in range(19):
            a = PI * (i + .5 * (j % 2)) / 18
            hb(S0.STONE(q.randrange(3)), None, (2.6 * math.cos(a), 2.2 + 2.2 * math.sin(a), -.4 + .30 * j), (.09, .21, .14), (0, 0, a), .04)
    V.lathe("cke", [(0, .0), (.80, 0), (.82, .04), (.80, .26), (.62, .27), (.60, .50), (.40, .51), (.38, .72), (0, .73)], mat("e_cke", (.62, .36, .12), .8, bump=.5, bscale=20), None, n=90).location = (0, 2.75, .10)
    for r_, z_ in ((.80, .35), (.60, .59), (.38, .81)):
        for i in range(int(40 * r_)):
            a = 2 * PI * i / int(40 * r_)
            ball(S0.CREAM(), None, (r_ * math.cos(a), 2.75 + r_ * math.sin(a), z_), (.070, .070, .045))
    FL = []
    fm = [glow("e_cf%d" % i, (1, .52, .12), 5.) for i in range(3)]
    for r_, z_, n in ((.71, .385, 62), (.50, .625, 48), (.30, .85, 30), (.13, .85, 15)):
        for i in range(n):
            a = 2 * PI * i / n
            x, y = r_ * math.cos(a), 2.75 + r_ * math.sin(a)
            cyl((TOM(), S0.CREAM(), U.SAFF())[i % 3], None, (x, y, z_ + .055), .009, .11, n=10, bevel=0)
            FL.append(ball(fm[i % 3], None, (x, y, z_ + .135), (.010, .010, .022)))
    lg = K.light("POINT", (0, 2.45, 1.35), 60, (1, .60, .22), .25)
    lg.visible_glossy = False
    K.light("AREA", (0, -.9, 2.2), 45, (1, .84, .5), 1.4, (0, 2.8, .9)).visible_glossy = False
    e, f = Eel(r=.075, name="lul"), Eel(r=.085, hat=False, name="ole")
    for s in (-1, 1):
        K.tube("mou", [(0, -.150, -.022), (s * .06, -.150, -.034), (s * .13, -.125, -.020), (s * .17, -.10, .012)], .017, S0.CREAM(), f.H, [1.2, 1.2, .8, .2])
    V.lathe("ncp", [(.092, 0), (.096, .02), (.075, .08), (.045, .16), (0, .20)], U.SAFF(), f.H, n=40).location = (0, .01, .065)
    ball(S0.CREAM(), f.H, (0, .01, .275), .030)
    N_ = S0.number("155", .34, None, (0, 3.2, 1.95))

    def anim(t, lt, u):
        for i, o in enumerate(FL):
            o.scale = (.010, .010, .022 * (1 + .30 * math.sin(17 * t + 2.3 * i)))
            o.hide_render = i in (31, 32) and u > .80
        lg.data.energy = 60 * (1 + .10 * math.sin(19 * t) + .06 * math.sin(31 * t))
        bl = seg(u, .66, .80) * (1 - seg(u, .84, .90))
        h1, h2 = (-.98, 2.05, 1.02 + .02 * math.sin(2 * t)), (.92 - .10 * bl, 2.05, 1.12 + .03 * math.sin(1.7 * t))
        e.put(S0.even([h1, (-1.02, 2.12, .80), (-1.10, 2.2, .40), (-.85, 2.15, .10), (-.55, 1.95, .08), (-.35 + .06 * math.sin(4 * t), 1.80, .22)]), t, look=(.7, .1), wide=.5, yaw=.45, tilt=.10 * math.sin(2 * t), blink=lt - 1.3)
        f.put(S0.even([h2, (.98, 2.12, .88), (1.12, 2.2, .45), (.90, 2.15, .10), (.60, 1.95, .08), (.38 - .05 * math.sin(4 * t), 1.80, .20)]), t, look=(-.7, -.1), wide=.3 + .4 * bl, lids=.30, open_=1.3 * bl, yaw=-.5, tilt=-.08, blink=lt - 2.0, brow=.5)
        k = ease(seg(u, .38, .55))
        N_.scale, N_.rotation_euler.z = (max(.001, k),) * 3, .12 * math.sin(2 * t)
        dolly(u, (-.75, -.40, 1.05), (.35, -.60, 1.45), (0, 2.6, .85), (0, 2.6, 1.12), 23, (-.05, .05))
        return {}
    return anim


def s_writes(S, T):
    """On the wet grass before the well: she pushes herself up, sways, bends, and stands there as a clean, large question mark; a pebble is its dot. Burghi hops round her and points."""
    _night(1.1, blades=2200)
    S0.Well((1.9, 5.2, 0)).set(.3, .86)
    e = Eel(r=.080)
    b = S0.burghi()
    PB = ball(S0.CREAM(), None, (.55, 2.75, .09), (.085, .080, .075))
    P0 = S0.even([(-.4, 2.6, .55), (-.32, 2.7, .30), (-.1, 2.85, .08), (.35, 2.9, .07), (.75, 2.75, .07), (1.05, 2.95, .07), (1.35, 2.8, .07)])

    def anim(t, lt, u):
        k = ease(seg(u, .10, .52))
        q = S0.mix(P0, S0.sign("ask", (.55, 2.75, .10), 1.18, wob=.006, t=t), k)
        q[:, 2] = np.maximum(q[:, 2], .07)
        e.put(q, t, look=(-.2, .1), wide=.5 + .3 * k, yaw=-.1 * k, tilt=.12 * math.sin(2 * t), blink=lt - 1.9, brow=.4)
        PB.location.z = .085
        hp = abs(math.sin(5.4 * t)) * .10 * seg(u, .3, .4)
        bu(T, t, lt, b, lerp(-1.05, -.75, k), 2.70, .30, z=hp, look=(.6, .15), wide=.8, brow=.6, tilt=-.08, arms=(.55, 1.65 + .12 * math.sin(9 * t)), blink=lt - .9)
        dolly(u, (-.95, -.75, .80), (.35, -.45, 1.10), (-.10, 2.8, .85), (.0, 2.8, 1.02), 23, (-.06, .04))
        return {}
    return anim
