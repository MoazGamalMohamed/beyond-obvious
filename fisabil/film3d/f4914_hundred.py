"""FILM 49, scene 14: a hundred walnuts and one.

Lines: 0 B you crows! this is your walnut... and with it a hundred! | 1 Z nobody moves... | 2 B is this good... or bad? | 3 Z come every day... with the same face! | 4 B a day, two days, ten! and they still look! | 5 Z Burghi, that little one is coming near you! | 6 B it took a nut from my hand! I shall not breathe! | 7 Z you are a robot, Burghi! you do not breathe! | 8 B thanks! I almost forgot!"""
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
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import roost as N0
    import milky as Y0
    from milky import Milk, Boat, insp, room, BRAS, IVOR, LUM, OLIV, STEEL
    from roost import Car, Crow, Flock, Half, Leaves, HTAN, RUBB, STONE9, SHELL, BARK, COPP, FEAT, BEAK, aim, chimney, disguise, fug, litter, mask, masked, noscrew, nut, ridge, roofs, screw, tree, wanted, ziad
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_offer)), dict(t0=w(1) - .3, f=live(s_still)), dict(t0=w(2) - .3, f=live(s_scales)), dict(t0=w(3) - .3, f=live(s_sameface)),
            dict(t0=w(4) - .3, f=live(s_days)), dict(t0=w(5) - .3, f=live(s_little)), dict(t0=w(6) - .3, f=live(s_hand)), dict(t0=w(7) - .3, f=live(s_chest)),
            dict(t0=w(8) - .3, f=live(s_breath))]


def pile(n, seed, x, y, z0, R_, h):
    """A heap of n walnuts as a cone at (x, y); returns the nuts."""
    r = random.Random(seed)
    L_ = []
    for i in range(n):
        q = r.random() ** .7
        a, R1 = r.uniform(0, 2 * PI), R_ * (1 - q) * math.sqrt(r.random())
        L_.append(nut(None, (x + R1 * math.cos(a), y + R1 * math.sin(a), z0 + .06 + h * q), 1.))
    return L_


def s_offer(S, T):
    """Burghi, without any disguise, at the foot of the great old tree; he bows, lays the one walnut on a red cushion, then tips the cart: a hundred walnuts roll over the grass; above him on every bough the whole council."""
    P.air("gold49", 1.15)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=131)
    litter(90, 132)
    _, Q = tree((.9, 7.0, 0), 1.75, 301, 1.1, 1)
    for i in range(4):
        tree((-7 + 4.4 * i, 12, 0), 1.7, 302 + i, 1.1, i)
    F_ = [Crow(i, hat=(None, "specs", None, "cap", None, "tie", None, "bow", None, None)[i % 10]) for i in range(len(Q))]
    b = fug(False)
    noscrew()
    CU = ball(S0.TOM(), None, (-.05, 4.30, .07), (.20, .15, .075))
    N0 = nut(None, (0, 0, 0), 1.2)
    CT = K.empty("crt", (-1.75, 4.75, 0))
    BX = K.empty("cbx", (0, 0, .22), CT)
    for q in (-1, 1):
        hb(O.WOOD(0), BX, (0, q * .30, .16), (.42, .025, .16), bevel=.01)
        hb(O.WOOD(0), BX, (q * .42, 0, .16), (.025, .30, .16), bevel=.01)
        W = ring(O.WOOD(1), CT, (0, q * .36, .19), .17, .026, (PI / 2, 0, 0))
        for j in range(4):
            hb(O.WOOD(1), CT, (0, q * .36, .19), (.16, .012, .013), (0, PI * j / 4, 0), bevel=0)
    hb(O.WOOD(0), BX, (0, 0, .02), (.42, .30, .02), bevel=.01)
    r = random.Random(3)
    ND = []
    for i in range(100):
        ND.append((nut(None, (0, 0, -9), .95), r.uniform(-.34, .34), r.uniform(-.24, .24), r.random(), r.uniform(-1.15, .55), r.uniform(3.7, 5.1), r.random()))
    keylight(1.15, (0, 2.8, 1.8))
    assert CU and W

    def anim(t, lt, u):
        bw = math.sin(PI * seg(u, .16, .36))
        hp = ease(seg(u, .22, .32))
        N0.location = Vector((-.05, 4.42, .80)).lerp(Vector((-.05, 4.30, .19)), hp)
        tp = ease(seg(u, .50, .66))
        BX.rotation_euler = (0, .75 * tp, 0)
        for o, x, y, h, x1, y1, q in ND:
            e = ease(seg(u, .54 + .16 * q, .74 + .16 * q))
            a = .75 * tp
            lx, lz = x, .09 + .22 * h
            p0 = Vector((-1.75 + lx * math.cos(a) + lz * math.sin(a), 4.75 + y, .22 - lx * math.sin(a) + lz * math.cos(a)))
            p1 = Vector((x1 + .2, y1, .06))
            o.location = p0.lerp(p1, e) + Vector((0, 0, .10 * abs(math.sin(3 * PI * e)) * (1 - e)))
            o.rotation_euler = (0, 9 * e, 5 * h)
        bu(T, t, lt, b, -.55 - .15 * tp, 4.75, .35 - .6 * tp, z=0, look=(.3, .8 - 1.4 * bw), wide=1.2, brow=1.3, tilt=.18 * bw, nod=.35 * bw, arms=(1.6 + .8 * tp, 2.2 - .7 * bw), blink=lt - 1.0)
        for i, (c, p) in enumerate(zip(F_, Q)):
            c.put(t * .4, (p[0], p[1] - .06, p[2]), 0, 1.05, (max(-.8, min(.8, -.30 * (p[0] + .5))), -.75), -.5, 0, 0, .15, .04 * math.sin(.8 * t + i), 0, .7)
        dolly(ease(u), (-.15, .55, .75), (-.45, -.35, 1.65), (.10, 5.5, 1.75), (.0, 5.5, 1.62), lerp(22, 23, u), (.04, -.03))
        return {}
    return anim


def s_still(S, T):
    """Dead calm: a leaf hangs in the air, one nut still rolls... past seven pairs of eyes that follow it from left to right; it bumps against a claw; nobody moves; Ziad behind the tree, only his eyes and tuft."""
    P.air("dusk49", 1.05)
    ground((.20, .18, .060), (.25, .155, .050), amp=.02, seed=135)
    litter(70, 136)
    F_ = [Crow(i, hat=("specs", None, "tie", None, "cap", None, "bow")[i]) for i in range(7)]
    N_ = nut(None, (0, 0, 0), 1.35)
    cyl(BARK(), None, (2.95, 6.9, 2.4), .42, 5.6)
    for i in range(6):
        cyl(BARK(), None, (-6 + 1.9 * i, 9.5 + (i % 3) * .6, 2.4), .24, 5.6)
    z = ziad((2.25, 7.2, 0))
    LF_ = Leaves(1, 137)
    TW = K.empty("tmb", (0, 0, 0))
    for k in range(9):
        ring(COPP(1), TW, (.05 * math.cos(k), 0, .05 * math.sin(k)), .16 + .02 * (k % 4), .010, (PI / 2 + .3 * math.sin(k), .3 * k, 0))
    keylight(1.1, (0, 2.8, 1.5))
    assert LF_

    def anim(t, lt, u):
        e = seg(u, .0, .80)
        x = lerp(-3.2, 1.62, 1 - (1 - e) ** 1.7)
        N_.location, N_.rotation_euler = (x, 4.25, .085), (0, x / .08, 0)
        for i, c in enumerate(F_):
            cx = -2.1 + .68 * i
            g = max(-1, min(1, 1.1 * (x - cx)))
            bump = math.exp(-9 * max(0, u - .80) * 6) * (u > .80) * (i == 5)
            c.put(t * .3, (cx, 5.1 + .14 * abs(i - 3), .02), .25 * g, 1.12, (g, -.75), -.7 + .3 * bump, 0, .05 * bump, .16, 0, .35 * g, .75)
        bl = seg(u, .3, .62)
        TW.location, TW.rotation_euler = (lerp(3.8, -4.0, bl), 6.6, .22 + .10 * abs(math.sin(9 * bl))), (0, -22 * bl, 0)
        zi(T, t, z, (.30, -.28, 1.25, 0, .2), (-.30, -.28, 1.25, 0, .2), 1, yaw=-.35, pitch=.10, lean=.10, brows=1.3, blink=lt - 1.0)
        dolly(u, (-1.05, 1.35, .75), (.75, 1.15, .85), (-.55, 5.2, .55), (.45, 5.3, .66), 25, (-.05, .03))
        return {}
    return anim


def s_scales(S, T):
    """A court of weather: a barometer as tall as a house, its scale is only two crow faces: beaming and grim; the hand trembles exactly between them; Burghi hangs on the hand, pulls it towards beaming, it springs back."""
    P.air("head49", 1.15)
    hb(K.pbr("n_flr", (.12, .155, .085), .5, coat=.3), None, (0, 6, -.06), (9, 6, .05), bevel=0)
    cx, cz = .25, 1.95
    cyl(O.WOOD(1), None, (cx, 6.2, cz), 1.78, .25, (PI / 2, 0, 0), n=100)
    ring(BRAS(), None, (cx, 6.06, cz), 1.66, .085, (PI / 2, 0, 0))
    cyl(K.pbr("n_dia", (.70, .56, .32), .7, bump=.2), None, (cx, 6.10, cz), 1.62, .12, (PI / 2, 0, 0), n=100)
    n = 24
    for i in range(41):
        a = PI * (1.05 - 1.10 * i / 40)
        k = 1 if i % 5 else 2
        hb((INK(), S0.TOM())[i > 26], None, (cx + 1.42 * math.cos(a), 6.03, cz + 1.42 * math.sin(a)), (.035 * k, .006, .011 * k), (0, -a, 0), bevel=0)
    C1, C2 = Crow(1, hat="bow"), Crow(0, hat="cap")
    for q, m in ((-1, OLIV()), (1, COPP(0))):
        cyl(m, None, (cx + q * .86, 6.02, cz + .20), .47, .03, (PI / 2, 0, 0), n=60)
        ring(BRAS(), None, (cx + q * .86, 5.99, cz + .20), .47, .028, (PI / 2, 0, 0))
    HD = K.empty("hnd", (cx, 5.80, cz - .55))
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, 3))
    o = K.mesh("hnd", np.stack([f * .055 * (1 - .85 * a), 0 * a, -.35 + 1.95 * a], -1).reshape(-1, 3), OK.grid(n, 3), INK(), HD)
    o.modifiers.new("s", "SOLIDIFY").thickness = .03
    ball(BRAS(), HD, (0, -.02, 0), (.12, .06, .12))
    ring(INK(), HD, (0, 0, -.42), .09, .022, (PI / 2, 0, 0))
    b = fug(False)
    noscrew()
    z = ziad((2.45, 5.1, 0))
    LD = K.empty("ldd", (-1.15, 5.5, 0))
    for q in (-1, 1):
        cyl(O.WOOD(0), LD, (q * .20, 0, .75), .025, 1.5)
    for j in range(5):
        cyl(O.WOOD(0), LD, (0, 0, .2 + .28 * j), .018, .40, (0, PI / 2, 0))
    keylight(1.15, (0, 2.8, 1.8))

    def anim(t, lt, u):
        pl = ease(seg(u, .28, .60))
        sp = seg(u, .66, 1.0)
        th = -.62 * pl * (1 - (u > .66)) + (u > .66) * (-.62 * math.exp(-5 * sp) * math.cos(22 * sp)) + .035 * math.sin(17 * t) * (u < .28)
        HD.rotation_euler = (0, th, 0)
        tip = Vector((cx + 1.05 * math.sin(th), 5.62, cz - .55 + 1.05 * math.cos(th)))
        if u < .66:
            bx, bz, ro = tip.x - .02, tip.z - .74, .25
        else:
            f_ = seg(u, .66, .80)
            bx, bz, ro = lerp(tip.x if f_ < .02 else -.37, -.95, f_), lerp(.55 + .9, .0, f_ ** 2) if f_ < 1 else 0, .25 + 2 * PI * f_
        bu(T, t, lt, b, bx, 5.25, ro, z=max(0, bz), look=(.1 + .5 * (u > .8), .7), wide=1.4, brow=1.3, tilt=-.20 * pl * (u < .66) + .1 * math.sin(9 * t) * math.exp(-4 * sp) * (u > .8), arms=(2.95, 2.95) if u < .66 else (1.9, 1.9), blink=lt - 9)
        C1.put(t, (cx - .86, 5.92, cz - .20), .10, .92, (.3, -.1), 1., .22, 0, 0, .08 * math.sin(2 * t), 0, .8)
        C2.put(t, (cx + .86, 5.92, cz - .20), -.10, .92, (-.3, -.1), -1., 0, 0, .10, 0, 0, .55)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.24, -.30, 1.36 + .02 * math.sin(3 * t), -.1, .2), 1, yaw=-.55, pitch=-.12, tilt=.10 * math.sin(1.4 * t), brows=.9, blink=lt - 1.4)
        dolly(u, (.55, -.35, 1.45), (-.15, .15, 1.65), (.45, 5.8, 1.72), (.35, 5.8, 1.70), 22.5, (.03, -.03))
        return {}
    return anim


def s_sameface(S, T):
    """Ziad before a wall of all the disguises on hooks; he takes them off one by one and throws them into a chest; in the end a plain mirror is left, he turns it to Burghi: the same face; Burghi waves at himself, the mirror waves back a little late: a crow stands behind it."""
    P.air("room49", 1.15)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(K.pbr("n_wl2", (.44, .25, .075), .85, bump=.3), None, (0, 6.9, 2.2), (8, .08, 2.6), bevel=0)
    for i in range(20):
        hb(MUST(), None, (-4.75 + .5 * i, 6.81, 2.2), (.035, .005, 2.6), bevel=0)
    hb(O.WOOD(1), None, (-.3, 6.78, 2.42), (2.1, .04, .07), bevel=.02)
    HT = []
    for i in range(4):
        x = -1.85 + .95 * i
        K.tube("hok", [(x, 6.74, 2.40), (x, 6.62, 2.36), (x, 6.60, 2.44)], .014, BRAS(), None)
        E = K.empty("hat", (x, 6.55, 2.30))
        if i == 0:
            cyl(INK(), E, (0, 0, .0), .24, .02)
            cyl(INK(), E, (0, 0, .15), .15, .28)
            cyl(S0.TOM(), E, (0, 0, .05), .155, .05)
        elif i == 1:
            for j in range(26):
                a = 2 * PI * j / 26
                ball(MUST(), E, (.13 * math.cos(a), .10 * math.sin(a), .12 - .02 * j % .3), (.085, .085, .08))
        elif i == 2:
            V.lathe("shd", [(.24, -.05), (.14, .22), (.13, .22), (.23, -.05)], S0.TOM(), E, n=50)
            for j in range(16):
                a = PI * j / 8
                ball(MUST(), E, (.24 * math.cos(a), .24 * math.sin(a), -.08), (.014, .014, .03))
        else:
            for j in range(12):
                ring((COPP(1), LEATHER())[j % 2], E, (.02 * math.sin(3 * j), .02 * math.cos(2 * j), .03 * (j % 5)), .17 + .015 * (j % 3), .014, (.2 * math.sin(j), .2 * math.cos(j), 0))
            for q in (-1, 0, 1):
                ball(CREAM() if "CREAM" in globals() else IVOR(), E, (.06 * q, 0, .12), (.04, .04, .055))
        HT.append((E, x))
    CH = K.empty("cht", (-1.55, 4.95, 0))
    hb(O.WOOD(1), CH, (0, 0, .24), (.46, .30, .24), bevel=.03)
    LI = K.empty("lid", (0, .30, .48), CH)
    hb(O.WOOD(1), LI, (0, -.30, .05), (.47, .31, .05), bevel=.03)
    for q in (-1, 1):
        hb(BRAS(), CH, (q * .30, -.305, .24), (.03, .008, .24), bevel=.003)
    z = ziad((-.30, 5.35, 0))
    b = fug(False)
    noscrew()
    MR = K.empty("mir", (1.95, 5.15, 0))
    ring(BRAS(), MR, (0, 0, 1.02), .52, .045, (PI / 2, 0, 0)).scale = (1, 1.35, 1)
    for q in (-1, 1):
        K.tube("mir", [(q * .50, 0, .98), (q * .56, 0, .5), (q * .42, -.12, .03)], .03, BRAS(), MR)
    C_ = Crow(3)
    M2 = K.empty("mrb", (0, .02, .72), MR)
    ball(K.pbr("n_tq", (.02, .32, .34), .35, coat=.6), M2, (0, 0, 0), (.24, .02, .20))
    ball(K.pbr("n_tq", (.02, .32, .34), .35, coat=.6), M2, (0, -.01, .42), (.29, .02, .20))
    for q in (-1, 1):
        ball(IVOR(), M2, (q * .10, -.035, .44), (.095, .012, .10))
        ball(INK(), M2, (q * .09, -.050, .44), (.040, .006, .045))
        ball(COPP(1), M2, (q * .30, 0, .42), (.035, .02, .06))
    AR = K.empty("mra", (-.24, -.02, .06), M2)
    hb(IVOR(), AR, (-.10, 0, 0), (.11, .008, .022), bevel=.01)
    ball(COPP(1), AR, (-.22, 0, 0), (.04, .015, .04))
    cyl(K.pbr("n_mrr", (.62, .56, .36), .35, coat=.6), MR, (0, .06, 1.02), .52, .02, (PI / 2, 0, 0), n=60).scale = (1, 1.35, 1)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for i, (E, x) in enumerate(HT):
            e = seg(u, .06 + .11 * i, .20 + .11 * i)
            k = ease(e)
            p0, p1 = Vector((x, 6.55, 2.30)), Vector((-1.55, 4.95, .30))
            E.location = p0.lerp(p1, k) + Vector((0, 0, .55 * math.sin(PI * k)))
            E.rotation_euler = (0, 6 * k, 3 * k)
            E.scale = (lerp(1, .8, k) * (1 if e < .99 else .01),) * 3
        LI.rotation_euler = (lerp(-1.5, 0, seg(u, .56, .60)), 0, 0)
        sw = math.sin(2 * PI * seg(u, .06, .50) * 4)
        pt = ease(seg(u, .58, .68))
        zi(T, t, z, (lerp(.35 + .15 * sw, .60, pt), -.24, lerp(1.35 + .25 * sw, 1.22, pt), .1, .3), (-.40 - .1 * sw, -.24, lerp(1.35 - .25 * sw, 1.0, pt), -.1, .3), 1, yaw=lerp(-.6 + .2 * sw, .75, pt), pitch=-.04, brows=.8 + .3 * pt, blink=lt - 1.6)
        tu = ease(seg(u, .56, .68))
        MR.rotation_euler = (0, 0, lerp(PI * .5, -.42, tu))
        wv = seg(u, .74, .78)
        bu(T, t, lt, b, .72, 4.55, .95, z=0, look=(.8, .1), wide=1.15, brow=1., tilt=.05 * math.sin(3 * t), arms=(1.5, lerp(1.5, 2.6 + .35 * math.sin(10 * t), wv)), blink=lt - 1.2)
        w2 = seg(u, .82, .86)
        AR.rotation_euler = (0, lerp(-.5, .8 + .35 * math.sin(10 * t - 2), w2), 0)
        C_.put(t, (2.45, 5.75, .02), -.5, 1.1, (-.6, -.1), .5, 0, 0, .10, .2 * (u > .8), .3, .8) if u > .5 else C_.put(t, (2.9, 6.1, .02), -.5, 1.1, (-.6, -.1), .5)
        dolly(u, (-.65, .15, 1.65), (.55, .35, 1.45), (-.30, 5.6, 1.35), (.55, 5.4, 1.12), 24, (-.03, .03))
        return {}
    return anim


def s_days(S, T):
    """Ten days in one turn round the tree: sun, rain, fog, wind, moon; Burghi sits on the same spot with one nut on his palm, grows a heap of leaves on his head; scratches made with chalk on the trunk; the crows only change their hats."""
    P.air("gold49", 1.05)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=141)
    litter(100, 142)
    _, Q = tree((.95, 6.3, 0), 1.45, 311, 1.1, 2)
    for i in range(4):
        tree((-7 + 4.4 * i, 11.5, 0), 1.7, 312 + i, 1.1, i)
    for i in range(10):
        S_ = hb(IVOR(), None, (.66 + .05 * (i % 5) + .02, 5.98 + .004 * i, .95 + .22 * (i // 5)), (.008, .012, .075), (0, .08 * (-1) ** i, 0), bevel=0)
        S_.name = f"n_day{i}"
    DY = [bpy.data.objects[f"n_day{i}"] for i in range(10)]
    Q = sorted(Q, key=lambda p: abs(p[0] - .6))[:8]
    F_ = [(Crow(i), Crow(i, hat=("cap", "specs", "bow", "tie")[i % 4])) for i in range(8)]
    b = fug(False)
    noscrew()
    bh = bpy.data.objects["b_head"]
    r = random.Random(8)
    LP = [ball((MUST(), S0.TOM(), COPP(1), OLIV())[i % 4], bh, (r.uniform(-.16, .16), r.uniform(-.12, .12), .43 + .010 * i), (.075, .045, .008), (r.uniform(-.4, .4), r.uniform(-.4, .4), r.uniform(0, 3))) for i in range(20)]
    N_ = nut(None, (0, 0, 0), 1.1)
    SN = ball(glow("n_sun", (1, .72, .30), 1.8), None, (0, 0, -9), .42)
    MN = ball(glow("n_moo", (1, .92, .66), 1.2), None, (0, 0, -9), .34)
    RN = [(hb(K.pbr("n_rai", (.60, .62, .45), .2, alpha=.45), None, (0, 0, -9), (.004, .004, .085), bevel=0), r.uniform(-3, 3), r.uniform(3.4, 6.2), r.random()) for _ in range(80)]
    LV = Leaves(36, 143)
    KL = keylight(1.0, (0, 2.8, 1.6))
    assert KL is None or KL

    def anim(t, lt, u):
        d = 10 * min(.999, u / .92)
        k, fr = int(d), d % 1
        for i, o in enumerate(DY):
            o.scale = (.008, .012, .075 * max(.01, min(1, (d - i) * 3)))
        LV.put(t * 2, 1.4 if k in (3, 7) else .5, 3 if k in (3, 7) else 1)
        a = PI * fr
        SN.location = (-3.6 * math.cos(a), 13, .3 + 4.6 * math.sin(a)) if k % 2 == 0 else (0, 0, -9)
        MN.location = (-3.6 * math.cos(a), 13, .3 + 4.6 * math.sin(a)) if k % 2 == 1 else (0, 0, -9)
        rn = k in (2, 5, 8)
        for o, x, y, h in RN:
            o.location = (x, y, 3.6 - 3.6 * ((h + 2.4 * t) % 1)) if rn else (0, 0, -9)
        for i, o in enumerate(LP):
            g = seg(d, .45 * i, .45 * i + .3)
            o.scale = (.075 * g + .0001, .045 * g + .0001, .008 * g + .0001)
        bu(T, t, lt, b, -.45, 4.70, .40, z=0, look=(.45, .75), wide=1.1, brow=lerp(.9, 1.3, u), tilt=.03 * math.sin(5 * t), nod=-.05 + .10 * (fr > .8), arms=(1.3, 1.85), blink=(fr - .5) * 2)
        N_.location = (.10, 4.38, .36)
        for i, (c, p) in enumerate(zip(F_, Q)):
            v = (k + i) % 2
            c[v].put(t * .5, (p[0], p[1] - .06, p[2]), 0, 1.0, (max(-.7, min(.7, -.35 * (p[0] + .5))), -.7), -.5, 0, 0, .12, .10 * (-1) ** (k + i), 0, .7)
            c[1 - v].E.location = (0, 0, -9)
        cam((lerp(-.75, .75, ease(u)), .10 + .25 * math.sin(PI * u), 1.25 + .3 * u), (.15, 5.4, 1.32), 24, roll=.03 * math.sin(2 * PI * u))
        return {}
    return anim


def s_little(S, T):
    """From the row of the great ones a tiny crow slips down along a leaf as a slide, trips, hides behind a mushroom, comes one hop nearer, and another; Ziad lies flat in the grass, only points with a finger."""
    P.air("gold49", 1.2)
    ground((.20, .20, .060), (.25, .165, .050), amp=.025, seed=145)
    litter(110, 146)
    r = random.Random(5)
    for i in range(60):
        x, y = r.uniform(-3.4, 3.4), r.uniform(5.6, 7.4)
        K.tube("grs", [(x, y, 0), (x + .03, y, .18), (x + .12 * (-1) ** i, y, .32)], .014, OLIV(), None, [1, .8, .15])
    for i in range(6):
        cyl(BARK(), None, (-6 + 2.3 * i, 9.5 + (i % 3) * .6, 2.4), .26, 5.6)
    MS = []
    for x, y, s_ in ((-.10, 4.85, 1.), (.18, 5.05, .7), (-1.75, 5.35, 1.1)):
        E = K.empty("msh", (x, y, 0))
        E.scale = (s_,) * 3
        cyl(IVOR(), E, (0, 0, .13), .055, .26)
        V.lathe("msh", [(0, .20), (.10, .18), (.20, .06), (.22, 0), (.18, .0), (0, .04)], S0.TOM(), E, n=40).location = (0, 0, .24)
        for j in range(6):
            ball(IVOR(), E, (.13 * math.cos(1.05 * j), .13 * math.sin(1.05 * j), .385), (.022, .022, .012))
        MS.append(E)
    b = fug(False)
    noscrew()
    N_ = nut(None, (0, 0, 0), 1.1)
    C_ = Crow(2)
    GF = [Crow(i, hat=("specs", "cap", "tie", None)[i]) for i in range(4)]
    z = ziad((2.35, 5.6, -.42))
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        PTH = ((1.55, 5.0), (1.05, 4.85), (.55, 4.75), (.24, 4.95), (-.02, 4.45), (-.35, 4.35))
        k = seg(u, .10, .88) * 5
        i = min(4, int(k))
        f_ = ease(min(1, (k - i) * 2.2))
        p, q = Vector((*PTH[i], .02)), Vector((*PTH[i + 1], .02))
        hd = (i == 3) * (f_ < .1)
        pk = math.sin(PI * f_)
        C_.put(t * 1.6, p.lerp(q, f_) + Vector((0, 0, .16 * pk)), -.95, .62, (-.7, .35), 1., .25 * pk, 0, -.05, .10 * math.sin(6 * t), 0, 1., .35 * pk, 20 * t)
        for j, c in enumerate(GF):
            c.put(t * .4, (.95 + .62 * j, 6.55, .02), -.25, 1.25, (-.5, -.55), -.3, 0, 0, .15, 0, 0, .7)
        g = .45 + .55 * (k > 4.2)
        bu(T, t, lt, b, -1.05, 4.75, .85, z=-.0, look=(.75, -.6), wide=1.1 + .4 * (k > 3), brow=1.2, tilt=.012 * math.sin(30 * t) * (k > 3), nod=.10, arms=(1.4, 1.75), blink=lt - 9)
        N_.location = (-.52, 4.38, .32)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.52, -.30, 1.18 + .03 * math.sin(4 * t), -.2, .1), 1, yaw=-.75, pitch=.14, lean=.10, brows=1.1, blink=lt - 1.5)
        dolly(ease(u), (.35, 1.65, .55), (-.55, 1.85, .72), (.20, 5.1, .55), (-.25, 5.1, .56), 25, (.05, -.04))
        assert g
        return {}
    return anim


def s_hand(S, T):
    """The claw, huge; the nut on it, the beak coming near, the eye of the little one with Burghi's tiny face in it; tock: it takes the nut; Burghi's face behind goes from fear to bliss, his cheeks puff up, his pointer runs to the end."""
    P.air("gold49", 1.2)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=149)
    r = random.Random(4)
    for i in range(46):
        ball((COPP(1), MUST(), S0.TOM(), OLIV())[i % 4], None, (r.uniform(-5, 5), r.uniform(9, 11), r.uniform(.3, 4)), r.uniform(.25, .6))
    b = fug(False)
    noscrew()
    b.scale = (1, 1, 1)
    HN = K.empty("bhd", (0, 0, 0))
    tq = K.pbr("n_tq", (.02, .32, .34), .35, coat=.6)
    cyl(tq, HN, (-.33, .05, -.33), .075, .95, (0, PI / 2 - .5, 0))
    ring(IVOR(), HN, (-.04, .05, -.171), .095, .030, (0, PI / 2 - .5, 0))
    V.lathe("cup", [(0, -.14), (.12, -.13), (.27, -.03), (.33, .07), (.30, .08), (.24, .0), (0, -.06)], tq, HN, n=60).location = (.18, 0, .03)
    ring(BRAS(), HN, (.18, 0, .105), .315, .022)
    for k in range(3):
        a = .2 + 2.1 * k
        ball(IVOR(), HN, (.18 + .33 * math.cos(a), .33 * math.sin(a), .12), (.055, .055, .075))
    N_ = nut(None, (0, 0, 0), 2.3)
    C_ = Crow(2)
    PF = [(ball(glow("n_spk", (1, .85, .5), 2.5), None, (0, 0, -9), .012), i) for i in range(9)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        ap = ease(seg(u, .06, .30))
        tk = ease(seg(u, .34, .42))
        aw = ease(seg(u, .44, .58))
        sh = .010 * math.sin(34 * t) * (1 - aw)
        HN.location = (.10, 3.55, .80 + sh)
        x = lerp(1.75, .88, ap) + .30 * aw - .08 * math.sin(PI * seg(u, .30, .40))
        C_.put(t, (x, 3.75, .50), -1.05, 1.35, (-.5, -.25), .9, .30 * (.24 < u < .36), 0, .28 * ap * (1 - aw) + .30 * math.sin(PI * seg(u, .30, .40)), .15 * math.sin(3 * t) * aw, 0, 1.)
        bpy.context.view_layer.update()
        h = C_.H.matrix_world @ Vector((0, -.32, -.03))
        N_.location = Vector((.30, 3.52, .94 + sh)).lerp(h, tk)
        N_.rotation_euler = (0, .5 * tk, .3)
        for o, i in PF:
            e = seg(u, .36, .62)
            a = 2 * PI * i / 9
            o.location = Vector((.32, 3.45, .95)) + Vector((.45 * e * math.cos(a), 0, .45 * e * math.sin(a))) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.014 * math.sin(PI * e),) * 3
        bl = ease(seg(u, .56, .72))
        bu(T, t, lt, b, -.62, 4.85, .55, z=.25, look=(.8, -.3 + .2 * bl), wide=lerp(1.5, 1.15, bl), brow=lerp(1.4, .9, bl), tilt=.05 * bl * math.sin(2 * t), nod=-.05, arms=(1.4, 1.2), blink=lt - 9)
        dolly(ease(u), (.25, 1.05, 1.05), (-.05, .55, 1.20), (.28, 4.0, .98), (.05, 4.0, 1.02), lerp(29, 26, u), (-.04, .03))
        return {}
    return anim


def s_chest(S, T):
    """Ziad opens a small door in Burghi's belly like a doctor and shows: a clock work, a music box, a sandwich, a mouse on a wheel, no lung anywhere; he taps with a hammer: ding; Burghi, cheeks full, looks in himself."""
    P.air("park49", 1.2)
    ground((.20, .20, .060), (.25, .165, .050), amp=.03, seed=153)
    litter(80, 154)
    for i in range(5):
        tree((-6 + 3 * i, 11, 0), 1.7, 321 + i, 1.1, i)
    b = fug(False)
    noscrew()
    b.scale = (2.3,) * 3
    CB = K.empty("cab", (-.35, 4.44, .33))
    CB.scale = (.78,) * 3
    tq = K.pbr("n_tq", (.02, .32, .34), .35, coat=.6)
    cyl(IVOR(), CB, (0, 0, 1.0), .64, .60, (PI / 2, 0, 0), n=70)
    cyl(LEATHER(), CB, (0, -.30, 1.0), .57, .06, (PI / 2, 0, 0), n=70)
    ring(BRAS(), CB, (0, -.33, 1.0), .60, .045, (PI / 2, 0, 0))
    DR = K.empty("dor", (-.60, -.36, 1.0), CB)
    cyl(tq, DR, (.60, 0, 0), .58, .04, (PI / 2, 0, 0), n=70)
    ring(BRAS(), DR, (.60, 0, 0), .50, .02, (PI / 2, 0, 0))
    ball(BRAS(), DR, (1.08, -.04, 0), .045)
    GR = []
    for x, z_, R_, n in ((-.28, 1.24, .20, 12), (.02, 1.32, .13, 8), (-.10, 1.05, .11, 8)):
        G_ = K.empty("ger", (x, -.36, z_), CB)
        cyl(BRAS(), G_, (0, 0, 0), R_ * .82, .035, (PI / 2, 0, 0))
        for j in range(n):
            a = 2 * PI * j / n
            hb(BRAS(), G_, (R_ * .88 * math.cos(a), 0, R_ * .88 * math.sin(a)), (R_ * .14, .016, R_ * .13), (0, -a, 0), bevel=.003)
        cyl(INK(), G_, (0, -.02, 0), .02, .03, (PI / 2, 0, 0))
        GR.append((G_, R_))
    WH = K.empty("mwh", (.30, -.37, 1.04), CB)
    ring(COPP(0), WH, (0, 0, 0), .165, .013, (PI / 2, 0, 0))
    for j in range(8):
        hb(COPP(0), WH, (.155 * math.cos(PI * j / 4), .0, .155 * math.sin(PI * j / 4)), (.012, .035, .006), (0, -PI * j / 4, 0), bevel=0)
    MO = K.empty("mou", (.30, -.38, .945), CB)
    ball(K.pbr("n_mou", (.42, .28, .15), .9), MO, (0, 0, 0), (.062, .036, .038))
    ball(K.pbr("n_mou", (.42, .28, .15), .9), MO, (.055, -.005, .018), (.032, .028, .026))
    for q in (-1, 1):
        ball(COPP(2), MO, (.045, q * .02, .045), (.016, .008, .018))
    ball(INK(), MO, (.068, -.028, .024), .006)
    K.tube("mou", [(-.055, 0, 0), (-.10, 0, .02), (-.13, 0, -.01)], .005, COPP(2), MO)
    SD = K.empty("snd", (-.18, -.38, .70), CB)
    for j, (m, h) in enumerate(((MUST(), .028), (OLIV(), .010), (S0.TOM(), .012), (MUST(), .028))):
        hb(m, SD, (0, 0, (0, .038, .058, .092)[j]), (.14, .05, h), bevel=.008)
    ball(IVOR(), CB, (.18, -.36, .72), (.075, .03, .075))
    hb(INK(), CB, (.18, -.39, .75), (.006, .004, .03), bevel=0)
    hb(INK(), CB, (.20, -.39, .72), (.022, .004, .005), bevel=0)
    z = ziad((1.35, 4.65, 0))
    HM = K.empty("ham", (0, 0, 0))
    cyl(O.WOOD(0), HM, (0, 0, 0), .014, .34)
    cyl(BRAS(), HM, (0, 0, .17), .035, .12, (0, PI / 2, 0))
    C_ = Crow(2)
    NO = [(K.tube("not", [(0, 0, 0), (0, 0, .12), (.05, 0, .09)], .008, INK(), None), ball(INK(), None, (0, 0, -9), (.03, .012, .022)), i / 3) for i in range(3)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        op = ease(seg(u, .08, .30))
        DR.rotation_euler = (0, 0, -2.25 * op + .06 * math.sin(6 * t) * math.exp(-6 * max(0, u - .3) * 4) * (u > .3))
        bu(T, t, lt, b, -.35, 4.9, .0, z=.0, look=(.15 * math.sin(2 * t), -.75), wide=1.3, brow=1.2, tilt=.0, nod=.12, arms=(1.35, 1.35), blink=lt - 2.)
        for i, (G_, R_) in enumerate(GR):
            G_.rotation_euler = (0, .24 / R_ * t * (-1) ** i, 0)
        WH.rotation_euler = (0, 7 * t, 0)
        MO.rotation_euler, MO.location.z = (0, .15 * math.sin(26 * t), 0), .945 + .008 * abs(math.sin(26 * t))
        kn = seg(u, .52, .92) * 3
        st = math.sin(PI * min(1, (kn % 1) * 2)) if 0 < kn < 3 else 0
        hx = lerp(.55, .84, st)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-hx + .12, -.20, 1.24 - .04 * st, -.1, .2), 1, yaw=-.70, pitch=-.02, brows=.8 + .5 * st, blink=lt - 1.3)
        HM.location, HM.rotation_euler = (1.35 - hx + .02, 4.44, 1.32), (0, -.35 - .85 * st, 0)
        for o, q, p in NO:
            e = (p + 1.1 * t) % 1
            on = u > .56
            a = (1.0 + .25 * math.sin(3 * t + 6 * p), 4.45, 1.65 + .8 * e) if on else (0, 0, -9)
            o.location, q.location = a, Vector(a) + Vector((-.02, 0, 0))
            o.scale = q.scale = (1, 1, 1) if False else o.scale
        C_.put(t, (-.35, 5.0, 2.62), .10, .85, (.3 * math.sin(2 * t), -.8), 1., 0, 0, .55, .1 * math.sin(2 * t), 0, 1.)
        dolly(u, (-.75, -.75, 1.55), (.55, -.55, 1.65), (.15, 5, 1.52), (.30, 5, 1.54), lerp(23, 24, u), (.03, -.04))
        return {}
    return anim


def s_breath(S, T):
    """Burghi lets go all the air he never needed: a gale; leaves, hats and the whole row of crows lean back, slide on the bough, one spectacles fly; then all silent; one crow claps, he beams."""
    P.air("gold49", 1.2)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=157)
    litter(90, 158)
    for i in range(6):
        tree((-7 + 2.9 * i, 11, 0), 1.7, 331 + i, 1.1, i)
    K.tube("bgh", [(-.2 + .5 * i, 5.6 + .04 * math.sin(i), .95 + .03 * math.sin(2 * i)) for i in range(10)], .09, BARK(), None)
    cyl(BARK(), None, (3.6, 5.75, 1.6), .42, 4.4)
    b = fug(False)
    noscrew()
    F_ = [Crow(i, hat=("specs", None, "bow", None)[i]) for i in range(4)]
    SM = Crow(2)
    HB = [K.empty("hbo", (0, 0, 0)) for _ in range(3)]
    for i, H_ in enumerate(HB):
        m = (LEATHER(), S0.TOM(), INK())[i]
        cyl(m, H_, (0, 0, 0), .15, .014)
        cyl(m, H_, (0, 0, .07), .09, .14)
        cyl(MUST(), H_, (0, 0, .025), .093, .03)
    WD = [K.tube("wnd", [(0, 0, 0)] * 14, .010, K.pbr("n_wnd", (.85, .78, .55), .6, alpha=.5), None, [.1] + [1] * 12 + [.1]) for _ in range(5)]
    LV = Leaves(70, 159, ((-1, 4), (3.6, 6.6), (.1, 2.6)))
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        g = ease(seg(u, .14, .24)) * (1 - ease(seg(u, .60, .70)))
        LV.put(t * (1 + 1.5 * g), .8 + .6 * g, 1 + 5 * g)
        pf = 1 - seg(u, .14, .24)
        bu(T, t, lt, b, -1.25 - .10 * g, 4.70, .85, z=.0, look=(.7, .15), wide=1.2, brow=1.1, tilt=-.16 * g + .05 * math.sin(3 * t) * (u > .7), nod=-.10 * pf, arms=(lerp(1.5, 2.3, u > .72), lerp(1.5, 2.3, u > .72)), blink=lt - 9 if u < .7 else lt - 2.6)
        for i, c in enumerate(F_):
            x = .45 + .66 * i + .22 * g * (1 + .3 * math.sin(20 * t + i))
            c.put(t, (x, 5.52, 1.04), -.55, 1.08, (-.6, -.1), .2 + .5 * (u > .74), .4 * g * abs(math.sin(9 * t + i)), 0, -.32 * g, .10 * math.sin(16 * t + i) * g, 0, 1., .25 * g + (.55 * abs(math.sin(9 * t)) if u > .76 and i == 1 else 0), 12 * t)
        for i, H_ in enumerate(HB):
            x0 = 1.10 + .66 * i
            e = seg(u, .20 + .06 * i, .62 + .06 * i)
            H_.location = (x0 + 3.4 * e ** 1.4 + .22 * g * (e == 0), 5.46, 1.63 + .9 * math.sin(PI * e) + .10 * (e > 0))
            H_.rotation_euler = (.3 * math.sin(6 * e), 7 * e, 0)
        SM.put(t, (-.55 + .35 * g, 4.35, .02), -.6, .62, (-.5, .5), 1., 0, .5 * (u > .74), -.25 * g, .15 * math.sin(5 * t) * (u > .7), 0, 1., .30 * g, 14 * t)
        for k, o in enumerate(WD):
            e = (1.6 * t + k / 5) % 1
            x0 = -.95 + 3.6 * e
            z_ = .75 + .18 * k
            A.pts(o, [(x0 + .07 * j, 4.5 + .1 * k, z_ + .05 * math.sin(.9 * j + 6 * t) + .02 * j * (k - 2) * e) for j in range(14)] if .12 < g else [(0, 0, -9)] * 14)
        dolly(u, (-.45, .75, 1.05), (.35, .45, 1.25), (.10, 5.2, 1.02), (.25, 5.2, 1.10), 24, (-.05, .04))
        return {}
    return anim
