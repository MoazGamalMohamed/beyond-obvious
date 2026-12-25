"""FILM 41, scene 8: smaller and smaller.

Lines: 0 B seventy-eight... fifty... thirty... the numbers are shrinking! | 1 Z he asked ships to fish with him! and a great war came... so he waited! | 2 B and he did not give up?! I give up over a lost sock! | 3 Z he went back to the sea... and the further west, the smaller! | 4 B ten! seven! I want bigger glasses! | 5 Z until he found the smallest one a human had seen! | 6 B this is a comma... with two eyes! | 7 Z only five millimetres! born days ago! | 8 B hot! very hot! where are we, Ziad?!"""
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
SOURCES = [(1, 1, "Linda Hall Library"), (3, 3, "BBC Wildlife"), (5, 5, "Wikipedia"), (7, 7, "Dana Report")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dolls)), dict(t0=w(1) - .3, f=live(s_fleet)), dict(t0=w(2) - .3, f=live(s_sock)), dict(t0=w(3) - .3, f=live(s_west)),
            dict(t0=w(4) - .3, f=live(s_glasses)), dict(t0=w(5) - .3, f=live(s_crane)), dict(t0=w(6) - .3, f=live(s_comma)), dict(t0=w(7) - .3, f=live(s_five)),
            dict(t0=w(8) - .3, f=live(s_hot))]


def _schmidt(loc=(0, 0, 0), rot=0., s=1.1):
    f = Z.folk("captain", loc, rot, s)
    S0.specs(f)
    return f


def _deck(k=1., tgt=(0, 3, 1.1), look="sea41", z_=-1.1):
    P.air(look, 1. * k, tgt)
    U.planks(-2, 4.9, 6., 0)
    for x in range(-6, 7):
        cyl(S0.WALN(1), None, (.9 * x, 4.85, .42), .035, .84)
    for h in (.45, .84):
        cyl(U.SAFF() if h > .5 else S0.CREAM(), None, (0, 4.85, h), .030 if h > .5 else .018, 12, (0, PI / 2, 0))
    keylight(.9 * k, tgt)
    return U.Ocean(U.GLASSW(1), y=(5.4, 60), z=z_, foam=0)


def s_dolls(S, T):
    """Jars like nesting dolls: Burghi lifts one off the other, and under each waits a smaller one with a smaller leaf: 78, 50, 30 on brass plates; the last leaf waves."""
    P.air("rom41", .85, (0, 3, 1.1))
    keylight(.7, (.3, 3, 1.1))
    U.planks(-2, 6, 5., 0)
    hb(mat("e_cab", (.40, .20, .060), .8, bump=.3, bscale=8), None, (0, 4.7, 2.), (5, .08, 2.))
    for j in range(3):
        hb(S0.WALN(0), None, (0, 4.5, 1.25 + .62 * j), (3.4, .16, .025))
        for i in range(17):
            if (i * 7 + 3 * j) % 5:
                S0.jar(None, (-3.2 + .40 * i, 4.5, 1.28 + .62 * j), .11, .30 + .06 * ((i + 2 * j) % 3), label=(i + j) % 2)
    hb(S0.WALN(0), None, (.35, 2.9, .74), (1.75, .42, .04), bevel=.012)
    for x in (-1.2, 1.9):
        hb(S0.WALN(1), None, (x, 2.9, .35), (.07, .34, .35))
    XS, SC_ = (-.75, .42, 1.32), (1.0, .72, .48)
    LV = [S0.Leaf(1., name="nd%d" % i) for i in range(3)]
    JR, NM = [], []
    for i in range(3):
        E = K.empty("jr", (0, 0, 0))
        S0.jar(E, (0, 0, 0), .30, .86, water=.9, lid=False, label=False)
        ring(O.BRASS(), E, (0, 0, .86), .30, .022)
        ring(O.BRASS(), E, (0, 0, .02), .30, .022)
        ball(O.BRASS(), E, (0, 0, .93), .05)
        V.lathe("dom", [(.30, .86), (.22, .90), (.0, .92)], O.BRASS(), E, n=50)
        JR.append(E)
        P_ = K.empty("plt", (XS[i], 2.50, .82))
        hb(S0.CREAM(), P_, (0, 0, 0), (.20, .012, .11), (-.2, 0, 0), .01)
        NM.append(S0.number(("78", "50", "30")[i], .19, P_, (0, -.03, -.005), S0.INK()))
    b, z = S0.burghi(), S0.ziad()

    def anim(t, lt, u):
        for i, E in enumerate(JR):
            k = ease(seg(u, .02 + .27 * i, .18 + .27 * i)) if i else 1
            E.location = Vector((XS[max(0, i - 1)], 2.95, .78)).lerp(Vector((XS[i], 2.95, .78)), k) + Vector((0, 0, .45 * math.sin(PI * k)))
            E.scale = (SC_[i] * (.75 + .25 * k),) * 3
            E.rotation_euler.z = 3 * k
            on = i == 0 or k > .02
            for o in E.children_recursive:
                o.hide_render = not on
            LV[i].set((E.location.x, 2.93, E.location.z + .44 * SC_[i]), t + i, 0, (0, PI / 2 * .0 + .1 * math.sin(2 * t + i), .35 * math.sin(1.2 * t + i)), .54 * SC_[i] ** 1.25, look=(-.3, .1), blink=(lt - .5 * i) % 2.4, wide=.9, on=on)
            pk = ease(seg(u, .10 + .27 * i, .18 + .27 * i))
            NM[i].parent.scale = (max(.001, pk),) * 3
        bx = lerp(-1.55, -1.50, u)
        bu(T, t, lt, b, bx, 2.60, .55, z=.10, look=(.3 + .5 * u, -.1), wide=.8 + .3 * u, brow=.8, tilt=.07 * math.sin(2.4 * t), arms=(.8, 1.35 + .2 * math.sin(6 * t)), blink=lt - 1.2)
        z.location = (2.25, 3.45, 0)
        zi(T, t, z, (.32, -.34, 1.10, .3, .2), (-.36, -.40, 1.22 + .05 * math.sin(4 * t), -.3, .3), ease(seg(u, .3, .45)), yaw=-.50, brows=.7, blink=lt - .8)
        dolly(u, (-.75, -.45, 1.25), (.75, -.35, 1.40), (-.05, 3.0, 1.12), (.35, 3.0, 1.12), 23, (-.05, .05))
        return {}
    return anim


def s_fleet(S, T):
    """A harbour full of merchant ships that all carry a small net at the stern; then the lamps go out one by one, snow of ash-gold leaves, and Schmidt sits on a bollard, mends his net, and waits; his lantern is the only light left."""
    P.air("nit41", .9, (0, 4, 1.1))
    oc = U.Ocean(U.GLASSW(1), y=(3.9, 60), z=-.75, foam=0)
    for i in range(18):
        for j in range(4):
            hb(S0.STONE((i + 2 * j) % 3), None, (-4.4 + .52 * i + .2 * (j % 2), .9 + .74 * j, -.06), (.25, .355, .06), bevel=.03)
    SH = []
    for i, (x, y, s) in enumerate(((-3.2, 8.2, 1.15), (1.0, 7.2, .95), (4.0, 10.0, 1.3), (-.9, 11.5, 1.2), (-6.4, 12.5, 1.3))):
        E, M_, fn = S0.ship(None, s)
        g = glow("e_shl%d" % i, (1, .62, .22), 3.)
        L_ = [ball(g, E, (a, -.30, h), .055) for a, h in ((-1.6, .95), (-.55, 1.30), (.55, 2.95), (1.5, 1.05))]
        for a in (-.85, -.55, -.25):
            cyl(g, E, (a, -.352, .86), .078, .008, (PI / 2, 0, 0))
        SH.append((E, g, x, y, L_))
    f = _schmidt((.05, 3.0, .34), .15, 1.05)
    V.lathe("bol", [(0, 0), (.19, 0), (.15, .10), (.13, .28), (.21, .34), (.20, .40), (0, .42)], mat("e_bol", (.10, .085, .045), .5, coat=.4), None, n=50).location = (.05, 3.02, 0)
    m = mat("e_net", (.72, .56, .26), .8)
    NT = [K.tube("ntm", [(0, 0, 0)] * 8, .007, m, None) for _ in range(12)]
    U.Lantern
    LN = K.empty("lnt", (.85, 2.75, 0))
    cyl(O.BRASS(), LN, (0, 0, .03), .09, .05)
    cyl(glow("e_lnf", (1, .60, .20), 4.), LN, (0, 0, .15), .055, .17)
    cyl(O.BRASS(), LN, (0, 0, .27), .085, .04)
    K.light("POINT", (.80, 2.55, .45), 26, (1, .64, .26), .08).visible_glossy = False
    z, e = S0.ziad(), Eel(r=.07)
    q = np.random.default_rng(8).random((70, 5))
    LV = [ball(mat("e_flk", (.66, .54, .30), .9), None, (0, 0, 0), (.022, .018, .005)) for _ in range(70)]

    def anim(t, lt, u):
        oc.set(t, .16)
        for i, (E, g, x, y, L_) in enumerate(SH):
            oc.ride(E, x + .25 * math.sin(.4 * t + i), y, -.2 + .35 * (i % 2), .6)
            k = 1 - seg(u, .48 + .07 * i, .50 + .07 * i)
            OK.ES(g, .02 + 2.6 * k)
        w_ = math.sin(5 * t)
        f.pose(t, look=(.1, -.6), nod=.14, brow=.1, wide=.1, lean=.08, a=(.22 + .06 * w_, -.46, .86 + .06 * w_), b=(-.20, -.46, .82), blink=lt - 1.3)
        for i, o in enumerate(NT):
            x0 = -.40 + .075 * i if i < 8 else 0
            if i < 8:
                A.pts(o, [(x0 + .10 * math.sin(3 * j / 7 + i), 2.50 - .07 * j, .92 - .88 * (j / 7) ** .7 + .01 * math.sin(4 * t + j + i)) for j in range(8)])
            else:
                h = (i - 8) / 4
                A.pts(o, [(-.42 + .62 * j / 7, 2.42 - .45 * h, .82 - .72 * h ** .6 - .05 * math.sin(PI * j / 7)) for j in range(8)])
        for i, o in enumerate(LV):
            c = (q[i, 0] + .10 * t * (.7 + .6 * q[i, 1])) % 1
            o.location = (-4 + 8 * q[i, 2] + .4 * math.sin(4 * c + i), 2.4 + 5 * q[i, 3], 3.6 * (1 - c)) if u > .45 + .3 * q[i, 4] else (0, 0, -9)
            o.rotation_euler = (5 * c + i, 3 * c, 0)
        z.location = (-1.35, 3.05, 0)
        zi(T, t, z, (.46, -.32, 1.24, .4, .3) if u < .45 else (.24, -.40, 1.02, .2, .2), (-.24, -.36, 1.02, -.2, .2), 1, yaw=.55 if u > .45 else .25, brows=.3, blink=lt - .8)
        e.put(S0.even([(1.62, 2.70, .72 + .02 * math.sin(2 * t)), (1.64, 2.8, .50), (1.60, 2.95, .20), (1.35, 3.0, .07), (1.1, 3.15, .06), (1.4, 3.35, .06), (1.8, 3.2, .06)]), t, look=(-.6, .1), wide=.3, lids=.2, yaw=-.6, blink=lt - 1.6, brow=.8, smile=-.4)
        dolly(u, (-.95, -.55, 1.55), (.45, -.45, 1.15), (.0, 4.0, 1.05), (.10, 3.6, .85), 23, (-.05, .05))
        return {}
    return anim


def s_sock(S, T):
    """A washing line across the deck: a dozen socks in pairs, one alone; Burghi kneels, holds the widow, sobs oil; far up in the rigging the lady wears the missing one as a nightcap."""
    oc = _deck(1.05)
    LI = K.tube("lin", [(-2.6 + 5.2 * i / 20, 3.6, 2.05 - .22 * math.sin(PI * i / 20)) for i in range(21)], .010, S0.CREAM(), None)      # noqa: F841
    for s in (-1, 1):
        cyl(S0.WALN(1), None, (s * 2.6, 3.6, 1.4), .05, 2.8)
    cs = [TOM(), U.SAFF(), mat("e_sk2", (.10, .24, .09), .9), mat("e_sk3", (.36, .17, .055), .9), S0.CREAM()]

    def sock(par, m, m2, s=1.):
        E = K.empty("sck", (0, 0, 0), par)
        K.tube("skt", [(0, 0, 0), (0, 0, -.14), (0, 0, -.27), (.05, 0, -.34), (.15, 0, -.36), (.20, 0, -.355)], .062, m, E, [1, 1, 1, 1.1, .95, .6])
        ring(m2, E, (0, 0, -.015), .060, .020)
        ring(m2, E, (0, 0, -.10), .064, .008)
        ball(m2, E, (.205, 0, -.357), (.055, .060, .058))
        E.scale = (s,) * 3
        return E
    SK = []
    for i in range(9):
        x = -2.15 + .52 * i
        if i == 5:
            continue
        for d in (0, .20):
            E = sock(None, cs[i % 5], cs[(i + 1) % 5])
            SK.append((E, x + d, 2.05 - .22 * math.sin(PI * (x + d + 2.6) / 5.2)))
            hb(S0.WALN(0), E, (0, -.03, .02), (.012, .02, .045), bevel=.003)
    one = sock(None, cs[0], cs[1], 1.2)
    b, e, z = S0.burghi(), Eel(r=.07, hat=False), S0.ziad()
    cap_ = sock(e.S, cs[0], cs[1], .62)
    cap_.rotation_euler = (PI, 0, .5)
    cap_.location = (0, 0, .055)
    TR = [ball(K.pbr("e_oil", (.34, .20, .040), .08, coat=1.), None, (0, 0, -5), .022) for _ in range(12)]

    def anim(t, lt, u):
        oc.set(t, .4)
        for i, (E, x, z_) in enumerate(SK):
            E.location = (x, 3.58, z_)
            E.rotation_euler = (.25 * math.sin(2.6 * t + .6 * i), .10 * math.sin(2 * t + i), .4)
        sb = abs(math.sin(5 * t))
        bu(T, t, lt, b, -.20, 2.55, .12, z=-.02 - .03 * sb, look=(.1, -.1 + .5 * seg(u, .4, .5)), wide=.6, brow=1.2, tilt=.12 * math.sin(1.7 * t), nod=.06 * sb, arms=(1.1, 1.25), blink=lt - 1.0)
        one.location, one.rotation_euler = (.24, 2.02, 1.12 + .02 * sb), (.1, .15 * math.sin(3 * t), .3)
        for i, o in enumerate(TR):
            c = (1.3 * t + i / 6) % 1
            s = -1 if i % 2 else 1
            o.location = (-.20 + s * (.16 + .30 * c), 2.18 - .15 * c, 1.62 + .30 * c - .9 * c * c)
            o.scale = (.020, .020, .028)
        z.location = (1.60, 3.05, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.52, -.34, 1.18, -.4, .2), ease(seg(u, .45, .65)), yaw=-.5, brows=.6, tilt=.10, blink=lt - .7)
        e.put(S0.even([(-1.72, 3.0, 1.45 + .03 * math.sin(3 * t)), (-1.85, 3.25, 1.18), (-2.25, 3.55, 1.05), (-2.62, 3.45, .9), (-2.75, 3.65, .7), (-2.52, 3.75, .5), (-2.45, 3.5, .3)]), t, look=(.7, .0), wide=.2, lids=.3, yaw=.55, tilt=.08, blink=lt - 1.4, smile=1.6)
        dolly(u, (.65, -.60, 1.25), (-.40, -.40, 1.40), (-.05, 3.0, 1.18), (-.10, 3.0, 1.22), 23, (.05, -.05))
        return {}
    return anim


def s_west(S, T):
    """The ship runs into a huge low sun; in its wake a string of jars like a kite's tail, the largest far back, the smallest at the stern; Schmidt has stood up in the bow, arms wide."""
    P.air("mud41", 1., (0, 6, 1))
    oc = U.Ocean(U.GLASSW(2), foam=0)
    ball(glow("e_ssn", (1, .52, .13), 1.25), None, (12.5, 46, 4.2), (6.2, .3, 6.2))
    E, M_, fn = S0.ship(None, 1.15)
    f = _schmidt((1.35, 0, .56), 0, .56)
    f.R.parent = E
    V.lathe
    SA = K.mesh("sal", [(0, 0, 0)] * 256, OK.grid(16, 16), S0.CREAM(), E)
    JR = []
    for i in range(6):
        J = K.empty("jw", (0, 0, 0))
        s = .30 + .20 * i
        S0.jar(J, (0, 0, -.25), .22, .62, water=.9, lid=True, label=False)
        J.scale = (s,) * 3
        l_ = S0.Leaf(1., name="jl%d" % i)
        JR.append((J, l_, s))
    RP = K.tube("rop", [(0, 0, 0)] * 14, .012, S0.CREAM(), None)
    e = Eel(r=.07)
    keylight(.9, (0, 5, 1))

    def anim(t, lt, u):
        oc.set(1.2 * t, .42)
        x = lerp(.55, 1.65, u)
        oc.ride(E, x, 6.6, .10, .7, .02)
        a, c = np.meshgrid(np.linspace(-1, 1, 16), np.linspace(0, 1, 16))
        A.put(SA, np.stack([.60 + .42 * np.sin(PI * c) * (1 - .5 * a * a) + .02 * np.sin(6 * t + 4 * a), a * .85 * (1 - .3 * c), 1.15 + 1.5 * c], -1).reshape(-1, 3))
        f.R.rotation_euler = (0, 0, PI / 2 - .6)
        f.pose(t, look=(.2, .2), brow=.9, wide=.3, a=(.60, -.18, 1.28 + .05 * math.sin(3 * t)), b=(-.60, -.18, 1.28 + .05 * math.sin(3 * t + 1)), blink=lt - 1.)
        PT_ = [Vector((x - 2.2, 6.4, oc.at(x - 2.2, 6.4) + .55))]
        for i, (J, l_, s) in enumerate(JR):
            jx, jy = x - 2.75 - .62 * i - .05 * i * i, 6.2 - .38 * i
            p = Vector((jx, jy, oc.at(jx, jy) + .10 * s + .05))
            J.location = p
            J.rotation_euler = (.2 * math.sin(2 * t + i), .25 * math.sin(1.7 * t + 2 * i), 0)
            l_.set(tuple(p + Vector((0, -.01, .10 * s))), t + i, 0, (0, .1 * math.sin(2 * t + i), .2), .40 * s, look=(.3, .1), blink=(lt - .4 * i) % 2.4, wide=.7)
            PT_ += [p + Vector((.25, .1, .05)), p + Vector((0, .02, .36 * s))]
        PT_ = PT_[:13]
        A.pts(RP, [tuple(p) for p in PT_] + [tuple(PT_[-1])] * (14 - len(PT_)))
        e.put(S0.swim(t, (.55 + .3 * u, 4.35, oc.at(.6, 4.35) + .20 + .1 * math.sin(2 * t)), 1.7, 90, .12, PI, 0) * np.array((1, 1, 1)), t, look=(.3, .3), wide=.6, yaw=.75, blink=lt - 1.2, smile=1.3)
        dolly(u, (-1.05, -.75, 1.65), (.25, -.45, 1.25), (-.55, 6, 1.20), (.35, 6, 1.35), 23, (-.05, .06))
        return {}
    return anim


def s_glasses(S, T):
    """Burghi puts one pair of glasses in front of the other, and one more; with each his eyes grow, at last they are larger than he is; before him two tiny leaves in a spoon and a thimble; they flee."""
    _deck(1.)
    b = S0.burghi()
    hb(S0.WALN(0), None, (.55, 2.55, .72), (.85, .36, .035), bevel=.012)
    for x in (-.2, 1.3):
        cyl(S0.WALN(1), None, (x, 2.6, .35), .05, .70)
    SP = K.empty("spn", (.30, 2.40, .86))
    V.lathe("spb", [(0, 0), (.10, .012), (.15, .055), (.145, .058), (.095, .022), (0, .012)], O.BRASS(), SP, n=50, sx=1.2)
    K.tube("sph", [(.17, 0, .05), (.35, .05, .02), (.62, .1, -.08)], .015, O.BRASS(), SP)
    TM = V.lathe("thm", [(0, 0), (.085, 0), (.110, .19), (.100, .19), (.078, .02), (0, .02)], O.BRASS(), None, n=50)
    TM.location = (1.02, 2.38, .755)
    LV = [S0.Leaf(1., name="tl%d" % i) for i in range(2)]
    G3 = []
    H_ = bpy.data.objects["b_head"]
    gl = K.pbr("e_gls", (.9, .95, .8), .02, coat=1., alpha=.10)
    for j in range(3):
        E = K.empty("gls", (0, -.36 - .10 * j, .09), H_)
        r_ = .13 + .055 * j
        for s in (-1, 1):
            ring((O.BRASS(), TOM(), U.SAFF())[j], E, (s * (r_ + .02), 0, 0), r_, .017, (PI / 2, 0, 0))
            cyl(gl, E, (s * (r_ + .02), 0, 0), r_ * .97, .006, (PI / 2, 0, 0))
        G3.append(E)
    BE = [K.empty("bge", (0, 0, 0), H_) for _ in range(2)]
    for i, E in enumerate(BE):
        ball(S0.CREAM(), E, (0, 0, 0), (1, .45, 1))
        ball(S0.INK(), E, (0, -.40, 0), (.42, .12, .42))
        ball(glow("e_shn", (1, .95, .82), 1.2), E, (.15, -.50, .18), (.10, .04, .10))
    z, e = S0.ziad(), Eel(r=.07)
    oc = None                                                                            # noqa: F841

    def anim(t, lt, u):
        n = 0
        for j, E in enumerate(G3):
            k = ease(seg(u, .10 + .24 * j, .22 + .24 * j))
            n = max(n, (j + 1) * (k > .9))
            E.location = (0, -.36 - .10 * j - .5 * (1 - k), .09 + .7 * (1 - k))
            E.scale = (max(.001, k),) * 3
        g = (0., .115, .165, .215)[n] * (1 + .05 * math.sin(11 * t) * (n > 0))
        jy = -.33 - .10 * n
        for i, E in enumerate(BE):
            s = -1 if i == 0 else 1
            E.location = (s * (.13 + .055 * max(0, n - 1) + .02), jy + .02, .09)
            E.scale = (max(.001, g * .92),) * 3
            E.rotation_euler = (.10, 0, .12 * math.sin(3 * t))
        bu(T, t, lt, b, -.45, 2.95, .32, z=.12, look=(.5, -.4), wide=.8, brow=.6, tilt=.06 * math.sin(2.3 * t), nod=.10, arms=(1.45, 1.1), blink=9)
        q = ease(seg(u, .74, .95))
        LV[0].set((.30 + 1.6 * q, 2.36, .93 + .55 * math.sin(PI * .7 * q)), t * (1 + 2 * q), 0, (0, -.5 * q, .1), .22, look=(-.6, .2), wide=1.3, blink=lt - .7)
        LV[1].set((1.02 + 1.3 * q, 2.34, 1.00 + .45 * math.sin(PI * .7 * q)), t * (1 + 2 * q) + 1, 0, (0, .15 - .5 * q, .1), .15, look=(-.6, .2), wide=1.3, blink=lt - 1.2)
        z.location = (1.75, 3.55, 0)
        zi(T, t, z, (.24, -.38, 1.00, .2, .2), (-.20, -.42, 1.36, -.1, .4), ease(seg(u, .55, .7)), yaw=-.45, brows=.8, tilt=.12, blink=lt - .9)
        e.put(S0.even([(-1.60, 2.8, 1.05 + .02 * math.sin(3 * t)), (-1.62, 2.95, .75), (-1.70, 3.1, .35), (-1.45, 3.1, .08), (-1.0, 3.3, .07), (-1.4, 3.5, .07), (-1.9, 3.3, .07)]), t, look=(.8, .2), wide=.9, yaw=.7, blink=lt - 1.6, brow=.9)
        dolly(u, (.55, -.35, 1.35), (.10, .10, 1.45), (.10, 2.9, 1.10), (.05, 2.9, 1.20), 24, (.05, -.05))
        return {}
    return anim


def s_crane(S, T):
    """Dead silence on deck: the ship's crane lowers a magnifier as large as a cartwheel over a glass bowl; Schmidt, the sailor, Ziad and the lady hold their breath; in the glass a spark opens two eyes."""
    P.air("nit41", 1., (0, 3, 1.1))
    U.planks(-2, 4.9, 6., 0)
    for x in range(-6, 7):
        cyl(S0.WALN(1), None, (.9 * x, 4.85, .42), .035, .84)
    cyl(U.SAFF(), None, (0, 4.85, .84), .030, 12, (0, PI / 2, 0))
    O.stars(300, 5, 60., 1.4)
    S0.moon((-9, 40, 13), 2.0)
    V.lathe("ped", [(0, 0), (.30, 0), (.26, .06), (.12, .12), (.10, .62), (.28, .70), (.30, .74), (0, .74)], S0.WALN(0), None, n=60).location = (0, 2.8, 0)
    V.lathe("bwl", [(0, .74), (.26, .76), (.34, .86), (.33, .86), (.25, .775), (0, .765)], K.pbr("e_jar", (.78, .86, .62), .04, coat=1., alpha=.16), None, n=60).location = (0, 2.8, 0)
    cyl(K.pbr("e_twt", (.16, .40, .25), .05, alpha=.3, coat=1.), None, (0, 2.8, .81), .29, .05, (0, 0, 0), 60)
    MG = K.empty("mgn", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .52, .045, (PI / 2, 0, 0))
    cyl(K.pbr("e_len", (.8, .9, .66), .03, coat=1., alpha=.16), MG, (0, 0, 0), .50, .03, (PI / 2, 0, 0), 70)
    ring(O.BRASS(), MG, (0, 0, .58), .06, .015, (PI / 2, 0, 0))
    CH = cyl(mat("e_chn", (.12, .10, .055), .4, metal=.6), None, (0, 0, 0), .012, 1.)
    K.tube("jib", [(3.0, 4.2, 0), (2.4, 3.8, 2.2), (.05, 2.62, 3.05)], .055, S0.WALN(1), None, [1.3, 1.1, .8])
    l_ = Leaf(1.)
    K.light("AREA", (0, 2.2, 2.7), 60, (1, .80, .46), .5, (0, 2.8, .9)).visible_glossy = False
    keylight(.75, (0, 3, 1.1))
    f, h_ = _schmidt((-1.02, 3.05, 0), .75, 1.1), Z.folk("sailor", (-1.80, 3.55, 0), .55, 1.05)
    z, e, b = S0.ziad(), Eel(r=.075), S0.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .05, .42))
        zc = lerp(2.75, 1.42, k) + .02 * math.sin(2.2 * t) * (1 - .6 * k)
        MG.location, MG.rotation_euler = (.03 * math.sin(1.6 * t), 2.55, zc), (0, .05 * math.sin(1.6 * t), .0)
        CH.location, CH.scale = (0, 2.58, (zc + .6 + 3.05) / 2), (1, 1, max(.01, 3.05 - zc - .6))
        g = ease(seg(u, .40, .62))
        l_.set((MG.location.x, 2.50, zc), t, 0, (0, .08 * math.sin(2 * t), .15 * math.sin(1.4 * t)), .02 + .60 * g, look=(.1, .1), wide=.9, blink=lt - 3.0, lids=0, on=g > .02) if False else l_.set((MG.location.x, 2.50, zc), t, 0, (0, .08 * math.sin(2 * t), .15 * math.sin(1.4 * t)), .02 + .60 * g, look=(.1, .1), wide=.9, blink=lt - 3.0, on=g > .02)
        w_ = .5 + .7 * g
        f.pose(t, look=(.6, .1), lean=.12, brow=.8, wide=w_, a=(.30, -.46, 1.18), b=(-.10, -.48, 1.16), blink=9 if u > .4 else lt - .8)
        h_.pose(t, look=(.6, .1), brow=.9, wide=w_, a=(.26, -.42, 1.24), b=(-.26, -.42, 1.24), blink=lt - 1.)
        z.location = (1.05, 3.25, 0)
        zi(T, t, z, (.34, -.32, 1.12, .3, .2), (-.24, -.40, 1.20, -.2, .3), 1, yaw=-.55, brows=.8 * g + .2, blink=lt - .6)
        bu(T, t, lt, b, 1.85, 2.75, -.7, z=0, look=(-.6, .2), wide=w_ + .2, brow=.9, tilt=.05, arms=(1.2, 1.2), blink=lt - 1.4)
        e.put(S0.even([(-.48, 2.25, .98 + .01 * math.sin(3 * t)), (-.55, 2.25, .72), (-.75, 2.25, .35), (-.62, 2.2, .08), (-.2, 2.1, .07), (-.5, 1.95, .07), (-1.0, 2.0, .07)]), t, look=(.6, .6), wide=w_, yaw=.5, nod=-.2, blink=lt - 1.9, brow=.9)
        dolly(u, (.50, -.55, 1.25), (-.10, .10, 1.42), (0, 3.0, 1.25), (0, 3.0, 1.32), 23, (.05, -.03))
        return {}
    return anim


def s_comma(S, T):
    """A page of an old book as wide as a meadow, ink lines like furrows; between two of them stands a comma; it blinks; Burghi with a fountain pen as a lance falls on his back."""
    P.air("mud41", .95, (0, 3.5, .6))
    n = 90
    a, c = np.meshgrid(np.linspace(-7, 7, n), np.linspace(-2, 12, n))
    K.mesh("pgm", np.stack([a, c, .10 * np.sin(.5 * a + .4) + .03 * np.sin(1.7 * c)], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("e_pgm", (.80, .69, .45), .9, bump=.25, bscale=30, col2=(.72, .58, .34), cscale=2.), None)
    r = random.Random(12)

    def hz(x, y):
        return .10 * math.sin(.5 * x + .4) + .03 * math.sin(1.7 * y)
    for j in range(9):
        y, x = 3.55 + .85 * j, -6.
        while x < 6:
            w_ = r.uniform(.4, 1.1)
            if not (j == 0 and -1.0 < x + w_ / 2 < 1.2):
                P_ = [(x + w_ * q / 9, y + .07 * math.sin(2.6 * q + x * 5), hz(x + w_ * q / 9, y) + .035) for q in range(10)]
                K.tube("ink", P_, .045, S0.INK(), None)
                if r.random() < .5:
                    ball(S0.INK(), None, (x + w_ / 2, y - .22, hz(x, y) + .03), (.05, .05, .03))
            x += w_ + .28
    l_ = Leaf(1.)
    cm = K.tube("cmm", [(0, 0, 0)] * 10, .12, S0.INK(), None, [1.0, 1.25, 1.2, 1.0, .85, .7, .55, .4, .26, .12])
    EY = []
    for s in (-1, 1):
        w = ball(S0.CREAM(), None, (0, 0, 0), .062)
        p = ball(S0.INK(), None, (0, 0, 0), .028)
        EY.append((s, w, p))
    b, z = S0.burghi(), S0.ziad()
    PN = K.empty("pen", (0, 0, 0))
    cyl(TOM(), PN, (0, 0, .55), .055, .8)
    cyl(O.BRASS(), PN, (0, 0, .14), .057, .05)
    K.prim("cone", "nib", O.BRASS(), PN, loc=(0, 0, .02), rot=(PI, 0, 0), radius1=.050, radius2=.004, depth=.22, vertices=30)
    keylight(1., (0, 3, .8))

    def anim(t, lt, u):
        aw = ease(seg(u, .34, .44))
        l_.show(False) if hasattr(l_, "show") else l_.set((0, 0, -9), t, 0, (0, 0, 0), .1, on=False)
        hop = .22 * abs(math.sin(7 * max(0, lt - 2.2))) * aw * (u > .6)
        th = np.linspace(0, 1, 10)
        wg = .07 * aw * np.sin(5 * t - 4 * th)
        X_ = np.stack([.12 + .20 * np.sin(2.2 * th) + wg * th - .10, np.full(10, 2.95), .92 - .72 * th ** 1.05 + hop + .06], 1)
        X_[:, 0] -= .45 * th ** 2
        A.pts(cm, [tuple(v) for v in X_])
        bl = 0 if (lt % 1.9) < .10 and aw > .99 else 1
        for s, w, p in EY:
            c_ = Vector(X_[1]) + Vector((s * .068, -.115, .03))
            w.location, w.scale = c_, (.062 * aw + .001, .040 * aw + .001, (.070 * aw * (.12 + .88 * bl)) + .001)
            p.location, p.scale = c_ + Vector((-.012, -.036, .004)), (.026 * aw + .001, .012 * aw + .001, .030 * aw * bl + .001)
        k = ease(seg(u, .46, .62))
        bu(T, t, lt, b, -1.05 - .35 * k, 2.65, .65, z=.06, look=(.6, .0), wide=.7 + .7 * k, brow=.8, tilt=-.10 - .22 * k, nod=-.10 * k, arms=(.7 + .6 * k, 1.35), blink=lt - 1.2)
        PN.location, PN.rotation_euler = (-.62 - .3 * k, 2.25, .62 + .25 * k), (.2, -.35 - .5 * k, 0)
        z.location = (1.45, 3.1, .02)
        zi(T, t, z, (.30, -.36, 1.10, .2, .2), (-.46, -.38, 1.14, -.4, .2), ease(seg(u, .5, .65)), yaw=-.55, pitch=.12, brows=.9, blink=lt - .8)
        dolly(u, (-.55, -.35, 1.45), (.30, .05, 1.15), (.0, 3.1, .92), (-.02, 3.0, .92), 24, (-.05, .05))
        return {}
    return anim


def s_five(S, T):
    """Burghi and Ziad, tiny as ants, stand on a ruler as wide as a street; between two marks lies the newborn, not longer than they are tall; the lady looks over the ruler's edge like a dragon, her eye alone as large as a house."""
    P.air("sea41", 1., (0, 3.4, .9))
    hb(mat("e_rul", (.80, .54, .16), .5, coat=.6, bump=.15, bscale=22), None, (0, 3.6, -.10), (14, 1.25, .10), bevel=.03)
    for i in range(-40, 41):
        L_ = .85 if i % 10 == 0 else .62 if i % 5 == 0 else .38
        hb(S0.INK(), None, (.30 * i - .75, 2.36 + L_ / 2 + .02, .004), (.012, L_ / 2, .004), bevel=0)
    K.mesh("dkk", [(-40, -20, -2.2), (40, -20, -2.2), (40, 60, -2.2), (-40, 60, -2.2)], [(0, 1, 2, 3)], mat("e_dsk", (.17, .10, .045), .6, coat=.4, bump=.4, bscale=3), None)
    l_ = Leaf(1.)
    b, z = S0.burghi(), S0.ziad()
    e = Eel(r=.95, hat=True)
    CK = K.empty("cke", (0, 0, 0))
    V.lathe("cke", [(0, 0), (.16, 0), (.17, .03), (.13, .035), (.13, .14), (0, .15)], S0.CREAM(), CK, n=50)
    cyl(TOM(), CK, (0, 0, .20), .012, .12)
    FL = ball(glow("e_fla", (1, .55, .14), 3.5), CK, (0, 0, .285), (.018, .018, .035))
    keylight(1., (0, 3.2, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .16))
        l_.set((-.02, 2.95, .42 + .05 * math.sin(2 * t)), t, 0, (.05 * math.sin(1.7 * t), .06 * math.sin(2.2 * t), .06), 3.1 * .62 * (1 / 1.02) * (.4 + .6 * k) * .82, look=(-.2, .1), wide=1.1, blink=lt - 1.5)
        bu(T, t, lt, b, -1.65, 3.0, .65, z=.0, look=(.6, -.1), wide=.8, brow=1., tilt=.08 * math.sin(2 * t), arms=(1.1, 1.3), blink=lt - 1.0)
        CK.location = (-1.18, 2.48, .98)
        FL.scale = (.018, .018, .035 + .008 * math.sin(17 * t))
        z.location = (1.62, 3.05, 0)
        zi(T, t, z, (.40, -.30, 1.20, .3, .3), (-.44, -.38, 1.10, -.3, .2), ease(seg(u, .05, .2)), yaw=-.5, pitch=.10, brows=.9, blink=lt - .7)
        r_ = ease(seg(u, .22, .55))
        zz = lerp(-1.4, 2.25, r_) + .06 * math.sin(1.5 * t)
        e.put(S0.even([(.4, 8.6, zz), (.55, 9.6, zz - 2.0), (1.2, 10.6, zz - 4.5), (.4, 11.5, zz - 7), (0, 12, zz - 9)]), t, look=(-.05, -.6), wide=.7, yaw=-.05, nod=.18, blink=lt - 2.1, brow=.9, smile=1.4)
        dolly(u, (.75, -.65, 1.05), (-.45, -.80, 1.45), (.0, 3.4, .88), (.02, 3.6, 1.10), 22, (.05, -.05))
        return {}
    return anim


def s_hot(S, T):
    """The mast is a thermometer: the red column climbs, the top flies off like a cork; Burghi steams from the ears and fans himself with his cap; and round the ship, up to the horizon, the sea has turned to gold."""
    oc = _deck(1.1, look="sea41", z_=-.9)
    r = np.random.default_rng(3)
    WP = []
    for i in range(170):
        x, y = r.uniform(-13, 13), 6.2 + 24 * r.random() ** 1.5
        s = r.uniform(.25, .8)
        o = ball(mat("e_wd%d" % (i % 3), ((.66, .42, .050), (.50, .34, .040), (.78, .54, .09))[i % 3], .6, coat=.4, sss=.1), None, (x, y, 0), (s, s * .5, .10), (0, 0, r.uniform(0, 3)))
        WP.append((o, x, y))
    gl = K.pbr("e_jar", (.78, .86, .62), .04, coat=1., alpha=.16)
    ball(TOM(), None, (.10, 3.9, .42), .27)
    cyl(gl, None, (.10, 3.9, 1.62), .135, 2.1)
    hb(S0.WALN(1), None, (.10, 4.06, 1.5), (.26, .04, 1.30), bevel=.03)
    for i in range(12):
        hb(S0.CREAM(), None, (.10 + .20, 4.0, .75 + .15 * i), (.05 if i % 3 else .08, .01, .008), bevel=0)
    CO_ = cyl(mat("e_mrc", (.62, .040, .010), .5), None, (.10, 3.9, .6), .085, 1.)
    TP = K.empty("tp", (0, 0, 0))
    ball(O.BRASS(), TP, (0, 0, 0), (.16, .16, .10))
    b, z, f = S0.burghi(hat=False), S0.ziad(), _schmidt((1.12, 3.75, 0), -.2, 1.05)
    CP = S0.cap(None, (0, 0, 0), 1., (.34, .17, .050))
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP
    ST = [ball(mat("e_stm", (.74, .70, .54), 1.), None, (0, 0, 0), .1) for _ in range(28)]
    DP = [ball(mat("e_mrd", (.62, .040, .010), .5), None, (0, 0, -9), .035) for _ in range(26)]
    g = r.random((60, 4))
    e = Eel(r=.075)

    def anim(t, lt, u):
        oc.set(.8 * t, .16)
        for o, x, y in WP:
            o.location = (x + .15 * math.sin(.6 * t + y), y, oc.at(x, y) + .05)
        k = ease(seg(u, .02, .34))
        H = lerp(.35, 2.02, k)
        CO_.scale, CO_.location = (1, 1, H), (.10, 3.9, .62 + H / 2)
        pp = max(0, lt - .36 * (lt / max(u, 1e-6)))
        TP.location = (.10 + .5 * pp, 3.9 - .4 * pp, 2.72 + 3.2 * pp - 2.4 * pp * pp)
        TP.rotation_euler = (5 * pp, 7 * pp, 0)
        for i, o in enumerate(DP):
            q = pp - .02 * (i % 6)
            o.location = (.10 + 1.6 * (g[i, 0] - .5) * q, 3.9 + 1.2 * (g[i, 1] - .7) * q, 2.7 + (2.2 + 1.6 * g[i, 2]) * q - 3.4 * q * q) if q > 0 else (0, 0, -9)
        bx, by = -.95, 2.65
        fn = math.sin(13 * t)
        bu(T, t, lt, b, bx, by, .25, z=0, look=(.3 * math.sin(2 * t), .3), wide=1.1, brow=.9, tilt=.08 * math.sin(3 * t), arms=(1.0, 1.55 + .12 * fn), blink=lt - 1.0)
        CPE.location, CPE.rotation_euler = (bx + .62, by - .30, 1.52 + .05 * fn), (.9, .4 * fn, .3)
        CPE.scale = (.72,) * 3
        for i, o in enumerate(ST):
            s = -1 if i % 2 else 1
            q = (1.1 * t + i / 28) % 1
            o.location = (bx + s * (.40 + (.35 + .5 * g[i, 0]) * q), by + .05 + .5 * (g[i, 1] - .5) * q, 1.62 + (.15 + .7 * g[i, 2]) * q + .06 * math.sin(9 * q + i))
            o.scale = ((.03 + .11 * q) * (1 - .6 * q),) * 3
        z.location = (1.95, 3.0, 0)
        zi(T, t, z, (.44, -.34, 1.26, .4, .3), (-.30, -.19, .98, 1.05, .35), ease(seg(u, .5, .68)), yaw=-.30 + .7 * seg(u, .55, .7), brows=.9, blink=lt - .7)
        f.pose(t, look=(-.3, .3), brow=1., wide=1., a=(.44, -.28, 1.30 + .05 * math.sin(7 * t)), b=(-.44, -.28, 1.30 + .05 * math.sin(7 * t + 1)), blink=lt - 1.3)
        e.put(S0.even([(-2.05, 3.7, 1.20 + .02 * math.sin(3 * t)), (-2.05, 3.95, .98), (-2.1, 4.4, .92), (-2.3, 4.8, .90), (-2.45, 5.1, .6), (-2.4, 5.3, .1)]), t, look=(.5, .0), wide=.6, yaw=.4, blink=lt - 1.7, brow=.9, smile=1.4)
        dolly(u, (.65, -.65, 1.15), (-.35, -.55, 1.75), (.0, 3.4, 1.25), (.05, 3.8, 1.20), 22, (.05, -.05))
        return {}
    return anim
