"""FILM 41, scene 5: four hundred fish.

Lines: 0 B who is this young man? he smells of fish! | 1 Z a student of nineteen... his name is Freud! | 2 B Freud?! the doctor of dreams?! | 3 Z before the dreams... he was looking for a male fish! | 4 B and how many fish did he open? five? six? | 5 Z four hundred! and he was not sure of a single male! | 6 B four hundred?! that is why he left the fish and went to the people! | 7 Z lie down, Lady Lawlab... and tell us about your childhood! | 8 B she says: I remember nothing! it was all water!"""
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
SOURCES = [(1, 1, "Weird Science History"), (3, 3, "University of Texas"), (5, 5, "BBC Wildlife")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_smell)), dict(t0=w(1) - .3, f=live(s_coat)), dict(t0=w(2) - .3, f=live(s_dream)), dict(t0=w(3) - .3, f=live(s_ladies)),
            dict(t0=w(4) - .3, f=live(s_count)), dict(t0=w(5) - .3, f=live(s_heap)), dict(t0=w(6) - .3, f=live(s_leave)), dict(t0=w(7) - .3, f=live(s_sofa)),
            dict(t0=w(8) - .3, f=live(s_water))]


def _lab(k=1., tgt=(0, 3, 1.1), wall=4.9, shelf=True):
    """A marine station by the harbour, 1876: olive walls, tall windows with masts, a stone floor, jars."""
    P.air("tri41", .95 * k, tgt)
    for j in range(9):
        for i in range(14):
            hb(mat("e_lf%d" % ((i + j) % 2), ((.52, .46, .28), (.20, .23, .13))[(i + j) % 2], .4, coat=.4), None, (-4.2 + .65 * i, -1.3 + .65 * j, -.03), (.32, .32, .03), bevel=.004)
    hb(mat("e_lw", (.24, .30, .13), .9, bump=.2, bscale=9), None, (0, wall + .1, 2.2), (6, .1, 2.2))
    hb(S0.WALN(1), None, (0, wall - .01, .50), (6, .03, .50))
    for x in (-2.6, 2.6):
        hb(glow("e_wnl", (.95, .74, .36), 1.1), None, (x, wall - .02, 2.15), (.62, .02, 1.0))
        for a in ((.64, .05, .04, 0, 1.17), (.64, .05, .04, 0, 3.15), (.04, .05, 1.0, -.62, 2.15), (.04, .05, 1.0, .62, 2.15), (.018, .04, 1.0, 0, 2.15), (.62, .04, .018, 0, 2.55)):
            hb(S0.CREAM(), None, (x + a[3], wall - .05, a[4]), a[:3], bevel=.004)
        for q in (-.35, .10, .42):                                    # masts of the harbour
            K.tube("mas", [(x + q, wall - .045, 1.2), (x + q, wall - .045, 2.0 + .6 * q)], .012, S0.INK(), None)
            K.tube("mas", [(x + q - .14, wall - .045, 1.75), (x + q + .14, wall - .045, 1.75)], .008, S0.INK(), None)
    if shelf:
        for j in range(3):
            hb(S0.WALN(0), None, (0, wall - .16, 1.35 + .52 * j), (1.6, .15, .02))
            for i in range(9):
                if (i * 5 + j) % 4:
                    S0.jar(None, (-1.4 + .35 * i, wall - .17, 1.37 + .52 * j), .10, .28 + .05 * ((i + j) % 3), label=i % 2)
                    S0.eelstick(None, (-1.4 + .35 * i, wall - .17, 1.42 + .52 * j), .14, PI / 2, .9, i)
    keylight(.85 * k, tgt)


def _student(loc=(0, 0, 0), rot=0., s=1.1):
    """Nineteen, dark hair, a thin first beard, a work coat, a bow of string."""
    f = Z.folk("sailor", loc, rot, s)
    S0.coat(f, (.70, .62, .42))
    r = random.Random(3)
    h = mat("e_shr", (.055, .032, .016), .8, bump=.6, bscale=30)
    for i in range(24):
        a = lerp(-1.25, 1.25, (i % 12) / 11)
        ball(h, f.H, (.205 * math.sin(a), -.195 * math.cos(a) - .004, .075 - .03 * (i // 12) - .055 * math.cos(a)), r.uniform(.024, .034))
    for i in range(20):
        a = 2 * PI * i / 20
        ball(h, f.H, (.16 * math.sin(a), .06 - .13 * math.cos(a), .43 + .02 * (i % 3)), r.uniform(.06, .085))
    f.mouth.location = (0, -.222, .095)
    for s_ in (-1, 1):
        ball(S0.TOM(), f.B, (s_ * .045, -.215, .845), (.045, .018, .028), (0, s_ * .3, 0))
    return f


def s_smell(S, T):
    """A lamp, a long table; a student sleeps with his cheek on a fish; Burghi's nose... he has none, so he lowers his whole head, sniffs; three cats stand at the window with their hands on the glass."""
    _lab(1.)
    hb(S0.WALN(0), None, (.1, 3.0, .80), (1.7, .46, .045), bevel=.015)
    for x in (-1.45, 1.65):
        hb(S0.WALN(1), None, (x, 3.0, .38), (.07, .34, .38))
    for i in range(12):
        S0.eelstick(None, (-1.05 + .19 * i, 2.98, .85), .70, PI / 2 + .1 * (-1) ** i, 1., i)
    f = _student((.42, 3.62, .0), 0, 1.12)
    GR.lampdesk(None, (1.45, 3.12, .845), .9)
    b, z = S0.burghi(), S0.ziad()
    CT = []
    for i, x in enumerate((2.25, 2.62, 2.98)):
        E = K.empty("cat", (x, 4.80, 1.22))
        c = mat("e_cat%d" % i, ((.62, .30, .070), (.16, .13, .085), (.58, .48, .30))[i], .95, bump=.6, bscale=40)
        ball(c, E, (0, 0, .10), (.12, .08, .16))
        ball(c, E, (0, -.02, .31), (.11, .09, .095))
        for s in (-1, 1):
            K.prim("cone", "cea", c, E, loc=(s * .065, -.02, .41), rot=(0, s * .2, 0), radius1=.035, radius2=.004, depth=.08, vertices=16)
            ball(glow("e_cye", (1, .78, .20), 1.6), E, (s * .045, -.105, .32), (.022, .010, .026))
            ball(S0.INK(), E, (s * .045, -.114, .32), (.006, .006, .020))
            ball(c, E, (s * .08, -.09, .20), (.028, .02, .035))
        CT.append(E)

    def anim(t, lt, u):
        br = .02 * math.sin(2.2 * t)
        f.pose(t, look=(0, 0), lean=.52 + br, brow=.4, blink=.09, a=(.44, -.46, .74), b=(-.42, -.46, .72), tilt=.55, nod=.10)
        wk = seg(u, .80, .86)
        f.H.rotation_euler = (.10 * (1 - wk) - .2 * wk, .55 * (1 - wk), 0)
        if wk > .5:
            f.pose(t, look=(-.7, .2), lean=.52, wide=1., brow=.9, a=(.44, -.46, .74), b=(-.42, -.46, .72), nod=-.4)
        sn = seg(u, .20, .60)
        q = math.sin(14 * t) * (0 < sn < 1)
        bu(T, t, lt, b, lerp(-1.65, -1.20, ease(sn)), 2.42, .75, z=.02, look=(.6, -.5), wide=.5, brow=.4 + .4 * q, tilt=.10 + .02 * q, nod=.18 * ease(sn) + .03 * q, arms=(.6, 1.0), blink=lt - 1.3)
        z.location = (-2.15, 3.2, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (.02, -.36, 1.46, .1, .5), ease(seg(u, .3, .5)), yaw=.6, brows=.4, blink=lt - .6)
        for i, E in enumerate(CT):
            E.location.z = 1.22 + .03 * abs(math.sin(5 * t + i))
            E.rotation_euler.y = .08 * math.sin(4 * t + 2 * i)
        dolly(u, (-.95, -.75, 1.55), (.40, -.60, 1.70), (.05, 3.1, 1.12), (.15, 3.1, 1.15), 22, (-.04, .05))
        return {}
    return anim


def s_coat(S, T):
    """The student has jumped up and bows; a fish slides out of his sleeve, one out of his collar, one out of his pocket; he puts them back as if they were handkerchiefs."""
    _lab(1.)
    f = _student((.25, 3.0, 0), 0, 1.2)
    E3 = [Eel(r=.030, hat=False, n=30, name="sl%d" % i) for i in range(3)]
    e, z = Eel(r=.07), S0.ziad()
    S0.bucket(None, (-1.55, 2.6, 0), 1.2)

    def anim(t, lt, u):
        bw = math.sin(PI * seg(u, .08, .32))
        k = [ease(seg(u, .25 + .13 * i, .40 + .13 * i)) * (1 - .75 * ease(seg(u, .84, .95))) for i in range(3)]
        f.pose(t, look=(-.4, .1 - .8 * (k[0] > .1) * (u < .7)), lean=.42 * bw, brow=.8 * (k[0] > .1), wide=.4 + .6 * (k[0] > .1), a=(.44, -.38, 1.05), b=(-.30 + .15 * seg(u, .7, .8), -.44, .70 + .42 * seg(u, .7, .8)), blink=lt - .7)
        w_ = [.03 * math.sin(7 * t + i) for i in range(3)]
        c = Vector((.25, 3.0, 0))
        ST_ = [(.53 * 1.2, -.46, 1.27), (.10, -.36, 1.12), (-.24, -.40, .66)]
        DR = [(.10, -.05, -.32), (.16, -.12, .12), (-.16, -.12, .16)]
        for i, o in enumerate(E3):
            p, d = c + Vector(ST_[i]), Vector(DR[i])
            q = S0.even([tuple(p + d * k[i] + Vector((w_[i], 0, 0))), tuple(p + d * .6 * k[i] + Vector((-w_[i], 0, .02))), tuple(p + d * .2 * k[i]), tuple(p + Vector((0, .08, 0)))], 30)
            o.put(q, t, look=(.3 * math.sin(3 * t), .2), wide=1., yaw=.3 * (-1) ** i, blink=(lt - .5 * i) % 2)
            o.show(k[i] > .04)
        e.put(S0.even([(-1.55, 2.52, 1.12 + .02 * math.sin(3 * t)), (-1.55, 2.6, .85), (-1.6, 2.65, .5), (-1.5, 2.65, .28), (-1.45, 2.55, .26), (-1.6, 2.52, .26)]), t, look=(.7, .1), wide=.9, yaw=.65, blink=lt - 1.4, brow=.9)
        z.location = (1.60, 2.9, 0)
        zi(T, t, z, (.40, -.30, 1.10, .3, .3), (-.52, -.40, 1.20, -.4, .3), ease(seg(u, .05, .2)), yaw=-.45, brows=.6, blink=lt - 1.0)
        dolly(u, (.75, -.70, 1.25), (-.40, -.65, 1.40), (.0, 2.9, 1.05), (.10, 2.9, 1.15), 23, (.05, -.05))
        return {}
    return anim


def s_dream(S, T):
    """Inside a dream: a bed with sails flies over a sea of pillows under a clock without hands; on it Burghi in a nightcap, amazed; past him float a door, a ladder that ends in the air, a teapot with wings and an eel in a dressing gown."""
    P.air("sea41", .85, (0, 4, 1.4))
    O.stars(500, 7, 60., 1.4)
    r = random.Random(8)
    pm = [mat("e_plw%d" % i, c, .9, bump=.3, bscale=12, sss=.1) for i, c in enumerate(((.80, .70, .46), (.62, .56, .30), (.70, .50, .20)))]
    PL = []
    for i in range(110):
        o = ball(pm[i % 3], None, (r.uniform(-9, 9), 1.5 + 14 * r.random() ** 1.4, -.3), (r.uniform(.5, .9), r.uniform(.4, .7), r.uniform(.20, .34)), (r.uniform(-.2, .2), r.uniform(-.3, .3), r.uniform(0, 3)))
        PL.append((o, r.uniform(0, 6)))
    BD = K.empty("bdd", (0, 0, 0))
    hb(S0.WALN(1), BD, (0, 0, .22), (.98, .52, .07), bevel=.02)
    hb(S0.CREAM(), BD, (0, 0, .36), (.92, .48, .10), bevel=.06)
    hb(mat("e_blk", (.10, .22, .10), .95, bump=.6, bscale=30), BD, (.32, 0, .42), (.60, .51, .08), bevel=.05)
    ball(S0.CREAM(), BD, (-.72, 0, .54), (.20, .34, .10))
    for x, h in ((-1.0, .62), (1.0, .40)):
        hb(S0.WALN(1), BD, (x, 0, h * .7), (.04, .54, h * .7), bevel=.02)
        for y in (-.5, .5):
            ball(GOLD(), BD, (x, y, h * 1.4 + .05), .06)
    cyl(S0.WALN(0), BD, (.20, .0, 1.45), .030, 2.2)
    SL = K.mesh("sal", [(0, 0, 0)] * 256, OK.grid(16, 16), S0.CREAM(), BD)
    b, e = S0.burghi(hat=False), Eel(r=.075)
    H_ = bpy.data.objects["b_head"]
    V.lathe("ncp", [(.27, 0), (.285, .03), (.23, .15), (.13, .30), (.03, .44), (0, .46)], TOM(), H_, n=50).location = (0, .03, .25)
    ball(S0.CREAM(), H_, (0, .03, .73), .060)
    CK = K.empty("clk", (1.9, 7.5, 3.3))
    cyl(S0.CREAM(), CK, (0, 0, 0), .95, .10, (PI / 2, 0, 0), 80)
    ring(GOLD(), CK, (0, -.05, 0), .95, .07, (PI / 2, 0, 0))
    for i in range(12):
        a = 2 * PI * i / 12
        ball(S0.INK(), CK, (.76 * math.sin(a), -.07, .76 * math.cos(a)), .045 if i % 3 else .075)
    DO = K.empty("ddo", (-2.6, 6.2, 1.7))
    hb(TOM(), DO, (0, 0, 0), (.42, .04, .80), bevel=.02)
    ball(GOLD(), DO, (.30, -.08, 0), .05)
    LD = K.empty("ldd", (-.8, 8.5, 1.0))
    for s in (-1, 1):
        cyl(S0.WALN(0), LD, (s * .22, 0, 1.3), .03, 3.4)
    for i in range(10):
        cyl(S0.WALN(0), LD, (0, 0, -.2 + .33 * i), .022, .44, (0, PI / 2, 0))
    keylight(1., (0, 3.2, 1.3))

    def anim(t, lt, u):
        for o, ph in PL:
            o.location.z = -.32 + .12 * math.sin(1.4 * t + ph)
        sw = .12 * math.sin(1.5 * t)
        BD.location, BD.rotation_euler = (lerp(-.55, .25, u), 3.4, .55 + .10 * math.sin(2.1 * t)), (.05 * math.sin(1.3 * t), .5 * sw, .12)
        a, c = np.meshgrid(np.linspace(-1, 1, 16), np.linspace(0, 1, 16))
        A.put(SL, np.stack([.22 + (.36 * np.sin(PI * c) * (1 - .5 * a * a) + .02 * np.sin(6 * t + 5 * a)), a * .62 * (1 - .35 * c), .95 + 1.45 * c], -1).reshape(-1, 3))
        bpy.context.view_layer.update()
        p = BD.matrix_world @ Vector((-.42, -.12, .50))
        bu(T, t, lt, b, p.x, p.y, .15, z=p.z - .10, look=(.5 * math.sin(1.7 * t), .4), wide=1.1, brow=.9, tilt=.10 * math.sin(1.9 * t) + .4 * sw, arms=(1.0 + .2 * math.sin(3 * t), 1.3 + .2 * math.sin(3 * t + 1)), blink=lt - .8)
        e.put(S0.swim(t, (1.65 - .5 * u, 3.0, 2.02 + .10 * math.sin(2 * t)), 1.5, 90, .12, PI, 0, 4.), t, look=(-.6, -.2), wide=.2, lids=.4, yaw=-.7, tilt=.1 * math.sin(2 * t), blink=9, smile=1.3)
        CK.rotation_euler = (.1 * math.sin(t), .25 * math.sin(.9 * t), -.25)
        DO.location.z, DO.rotation_euler = 1.8 + .2 * math.sin(1.1 * t), (.1 * math.sin(t), .3 * math.sin(.8 * t), .5 + .3 * math.sin(.6 * t))
        LD.rotation_euler = (0, .16 * math.sin(.9 * t), .2)
        dolly(u, (.75, -.90, 1.15), (-.45, -.75, 1.65), (.10, 3.6, 1.45), (.0, 3.6, 1.55), 22, (.07, -.06))
        return {}
    return anim


def s_ladies(S, T):
    """A marriage office for fish: Freud with a ledger behind a small counter; the queue before him goes out of the door, one long fish behind the other, all with bonnets, all ladies; he peers over his glasses, sighs, and stamps."""
    _lab(1., wall=5.4)
    hb(S0.WALN(1), None, (1.45, 3.3, .46), (.55, .32, .46), bevel=.02)
    hb(S0.WALN(0), None, (1.45, 3.28, .94), (.62, .38, .03), bevel=.01)
    f = _student((1.50, 3.9, .05), -.45, 1.15)
    S0.specs(f)
    hb(S0.CREAM(), None, (1.36, 3.14, .99), (.24, .16, .02), (.12, 0, .1), .005)
    QQ = [Eel(r=.052 - .003 * i, n=40, name="qu%d" % i) for i in range(6)]
    hc = (TOM(), U.SAFF(), mat("e_hg", (.10, .22, .08), .8), S0.CREAM(), TOM(), U.SAFF())
    for i, q in enumerate(QQ):
        ring(hc[i], q.S, (0, 0, .018), .073, .012)
        ball(hc[(i + 2) % 6], q.S, (.0, -.075, .035), (.028, .016, .028))
    ST = K.empty("stm", (0, 0, 0))
    V.lathe("stm", [(0, 0), (.055, 0), (.055, .025), (.022, .04), (.018, .10), (.034, .13), (0, .155)], S0.WALN(0), ST, n=40)
    b, z = S0.burghi(), S0.ziad()

    def anim(t, lt, u):
        st = (lt / 1.05) % 1
        dn = math.sin(PI * min(1, st / .4)) if st < .4 else 0
        ST.location = (1.22, 3.02, 1.20 - .17 * dn)
        f.pose(t, look=(-.6, -.2), yaw=-.10, brow=-.3 + .6 * math.sin(2 * t), wide=.1, a=(.24, -.42, .92), b=(-.10, -.52, 1.02 - .14 * dn), blink=lt - .9, lean=.06)
        stp = lt / 1.05
        for i, q in enumerate(QQ):
            x = .62 - .46 * i - .05 * math.sin(2 * PI * stp)
            y = 2.75 + .16 * i
            h = .98 - .04 * i + .02 * math.sin(4 * t + i)
            q.put(S0.even([(x, y - .02, h), (x - .02, y + .02, h - .25), (x - .06, y + .06, .40), (x - .20, y + .12, .09), (x - .02, y + .30, .07), (x + .20, y + .22, .07)], 40), t, look=(.6, .1 * math.sin(3 * t + i)), wide=.4, yaw=.5 + .3 * math.sin(1.7 * t + 2 * i), tilt=.10 * math.sin(2 * t + i), blink=(lt - .3 * i) % 2.5, brow=.3 * (-1) ** i)
        z.location = (2.55, 2.9, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.40, 1.22 + .05 * math.sin(4 * t), -.3, .3), ease(seg(u, .05, .25)), yaw=-.6, brows=.6, tilt=.08, blink=lt - .7)
        bu(T, t, lt, b, -2.35, 2.55, .6, z=.0, look=(.6, .0), wide=.8, brow=.6, tilt=-.08, arms=(.8, .9), blink=lt - 1.2)
        dolly(u, (-.85, -.80, 1.30), (.55, -.65, 1.50), (-.15, 3.1, 1.0), (.20, 3.1, 1.05), 21, (-.05, .05))
        return {}
    return anim


def s_count(S, T):
    """Burghi counts on an abacus as wide as a door: five beads, six beads, he turns to us; behind him Freud pushes in one wheelbarrow of fish after the other."""
    _lab(1.)
    AB = K.empty("aba", (0, 3.0, 0))
    for x in (-1.05, 1.05):
        hb(S0.WALN(1), AB, (x, 0, 1.0), (.05, .06, 1.0), bevel=.012)
    for z_ in (.10, 1.95):
        hb(S0.WALN(1), AB, (0, 0, z_), (1.10, .06, .05), bevel=.012)
    BB = []
    cs = [TOM(), U.SAFF(), mat("e_abg", (.075, .23, .11), .4, coat=.6), S0.CREAM()]
    for j in range(5):
        z_ = .42 + .33 * j
        cyl(O.BRASS(), AB, (0, 0, z_), .012, 2.1, (0, PI / 2, 0))
        for i in range(10):
            BB.append((ball(cs[j % 4], AB, (0, 0, z_), (.052, .115, .115)), i, j))
    f = _student((0, 0, 0), 0, 1.05)
    WB = K.empty("wbr", (0, 0, 0))
    V.lathe("wbr", [(0, .30), (.30, .32), (.44, .62), (.45, .64), (.41, .62), (0, .40)], mat("e_wbr", (.075, .20, .10), .5, coat=.5), WB, n=50, sx=1.2, sy=.75)
    ring(Q.RUBBER(), WB, (.42, 0, .20), .17, .035, (PI / 2, 0, 0))
    for y in (-.22, .22):
        K.tube("wbh", [(.42, y * .4, .22), (.0, y, .42), (-.85, y, .66)], .022, S0.WALN(0), WB)
    for i in range(16):
        S0.eelstick(WB, (-.05 + .02 * (i % 5), -.16 + .08 * (i % 5), .56 + .055 * (i // 5)), .95, .35 * (-1) ** i, 1., i)
    b = S0.burghi()

    def anim(t, lt, u):
        n = 5 * (u > .42) + (u > .66)
        for o, i, j in BB:
            mv = ease(seg(u, .40, .46)) if (j == 3 and i < 5) else ease(seg(u, .64, .70)) if (j == 3 and i == 5) else 0
            o.location.x = lerp(.95 - .108 * (9 - i) - .0, -.95 + .108 * i, mv) if True else 0
            o.rotation_euler.x = 4 * mv
        bu(T, t, lt, b, .15 if False else -.10, 2.35, .25 + 2.6 * 0 + .15 * math.sin(2 * t), z=.10, look=(-.2 + .4 * (n > 5), .3), wide=.5 + .4 * (n > 5), brow=.6, tilt=.10 * math.sin(2 * t), arms=(1.45 + .1 * math.sin(9 * t) * (u < .72), .8), blink=lt - .9)
        p = (.52 * lt) % 1
        x = lerp(-3.4, 3.6, p)
        WB.location, WB.rotation_euler = (x, 3.95, .02 * abs(math.sin(9 * t))), (0, .03 * math.sin(9 * t), 0)
        f.R.location, f.R.rotation_euler = (x - 1.10, 3.95, .04 * abs(math.sin(8 * t))), (0, .16, PI / 2 - .35)
        f.pose(t, look=(.3, -.1), brow=.7, a=(.20, -.42, .74), b=(-.20, -.42, .74), blink=lt - 1.0)
        dolly(u, (.70, -.80, 1.15), (-.45, -.70, 1.45), (.0, 3.0, 1.08), (-.05, 3.0, 1.12), 22, (.05, -.05))
        return {}
    return anim


def s_heap(S, T):
    """The whole room is a mountain of long fish up to the lamps; on its top stands Freud, hair on end, with a magnifier, holds up number 400 and shakes his head; the mountain gives way and he slides down to our feet."""
    _lab(1., wall=5.6, shelf=False)
    r = random.Random(11)
    PR = [S0.eelstick(None, (0, 0, -9), 1.0, 0, 1., i) for i in range(6)]
    for i in range(400):
        q, a = r.random() ** .55, r.uniform(0, 2 * PI)
        x, y = 2.3 * q * math.cos(a), 3.9 + 1.2 * q * math.sin(a)
        z_ = 1.55 * (1 - q) ** .85 + .02 + r.uniform(-.03, .05)
        o = M.dup(PR[i % 6]) if False else None
        E = K.empty("hp", (x, y, z_))
        E.rotation_euler = (r.uniform(-.25, .25), r.uniform(-.3, .3), r.uniform(0, 6.28))
        E.scale = (r.uniform(.9, 1.15),) * 3
        for c in PR[i % 6].children:
            d = c.copy()
            bpy.context.scene.collection.objects.link(d)
            d.parent = E
        del o
    f = _student((0, 0, 0), 0, 1.1)
    MG = K.empty("mgn", (0, 0, 0))
    ring(GOLD(), MG, (0, 0, .24), .11, .014, (PI / 2, 0, 0))
    cyl(K.pbr("e_len", (.8, .9, .66), .03, coat=1., alpha=.2), MG, (0, 0, .24), .105, .01, (PI / 2, 0, 0))
    cyl(S0.WALN(0), MG, (0, 0, .05), .017, .18)
    LF = S0.eelstick(None, (0, 0, 0), .85, 0, 1., 1)
    N_ = S0.number("400", .52, None, (0, 5.2, 2.55))
    z, b = S0.ziad(), S0.burghi()

    def anim(t, lt, u):
        sl = ease(seg(u, .72, .96))
        p = Vector((0, 3.6, 1.42)).lerp(Vector((.15, 2.45, .02)), sl)
        p.z += .10 * math.sin(16 * u) * sl * (1 - sl)
        f.R.location, f.R.rotation_euler = p, (-.55 * math.sin(PI * min(1, sl * 1.2)) if sl < .8 else 0, 0, 0)
        sh = .45 * math.sin(6 * t) * (seg(u, .40, .46) - seg(u, .68, .72))
        f.pose(t, look=(.4 * (sl == 0), .3), yaw=sh, brow=.9, wide=.8, a=(.42, -.34, 1.38 + .1 * sl), b=(-.36, -.44, 1.12 + .3 * sl), blink=lt - .7)
        w_ = f.R.matrix_world
        bpy.context.view_layer.update()
        LF.location, LF.rotation_euler = f.R.matrix_world @ Vector((.44, -.42, 1.42)), (0, .35 + .15 * math.sin(4 * t), .1)
        MG.location, MG.rotation_euler = f.R.matrix_world @ Vector((-.36, -.48, 1.10)), (0, -.25, 0)
        k = ease(seg(u, .04, .20))
        N_.scale = (k + .001,) * 3
        N_.rotation_euler.z = .07 * math.sin(2 * t)
        z.location = (-1.95, 2.5, 0)
        zi(T, t, z, (.44, -.36, 1.30, .3, .3), (-.42, -.34, 1.20 + .05 * math.sin(4 * t), -.3, .3), ease(seg(u, .02, .15)), yaw=.45, pitch=-.08, brows=.9, blink=lt - .6)
        bu(T, t, lt, b, 2.0, 2.45, -.55, z=.0, look=(-.5, .5 - .6 * sl), wide=1.2, brow=.9, tilt=.08, arms=(1.3, 1.1), blink=lt - 1.0)
        del w_
        dolly(u, (-.8, -1.25, .85), (.45, -1.05, 1.35), (0, 3.6, 1.30), (.05, 3.3, 1.15), 21, (-.05, .05))
        return {}
    return anim


def s_leave(S, T):
    """The door of the station, evening: Freud hangs up his apron, throws his last fish to the cats, takes a signpost's other arm, the one with a small head on it, and walks into the city with a sofa on his back."""
    P.air("daw40" if "daw40" in A.SKY else "mud41", .8, (0, 3, 1.1))
    for j in range(14):
        for i in range(24):
            hb(S0.STONE((i * 3 + j) % 3), None, (-6 + .5 * i + (.25 if j % 2 else 0), -1 + .42 * j, -.05), (.235, .195, .05), bevel=.03)
    hb(mat("e_lwo", (.56, .36, .15), .9, bump=.4, bscale=8), None, (-2.5, 4.2, 1.8), (1.5, .2, 1.8))
    hb(glow("e_dol", (1, .66, .24), 1.1), None, (-1.9, 3.98, .95), (.42, .02, .93))
    for a in ((.05, .06, .98, -.45, .95), (.05, .06, .98, .45, .95), (.50, .06, .05, 0, 1.92)):
        hb(S0.WALN(1), None, (-1.9 + a[3], 3.95, a[4]), a[:3], bevel=.01)
    r = random.Random(3)
    for i in range(9):
        x = .2 + 1.05 * i
        h = r.uniform(1.6, 3.0)
        S0.cottage((x, 10 + 1.2 * (i % 3), 0), h * .62, 0, i, True)
    PT = K.empty("sgn", (.05, 4.15, 0))
    cyl(S0.WALN(1), PT, (0, 0, 1.1), .045, 2.2)
    for s, z_, c in ((-1, 1.95, S0.CREAM()), (1, 1.62, U.SAFF())):
        hb(c, PT, (s * .42, -.02, z_), (.40, .025, .13), bevel=.01)
        K.prim("cone", "sga", c, PT, loc=(s * .87, -.02, z_), rot=(0, s * PI / 2, 0), scale=(1, .14, 1), radius1=.19, radius2=.0, depth=.18, vertices=4)
    S0.eelstick(PT, (-.42, -.045, 1.92), .50, 0, .9, 1).rotation_euler = (PI / 2, 0, 0)
    ball(S0.WALN(1), PT, (.42, -.055, 1.66), (.075, .012, .085))
    ball(S0.WALN(1), PT, (.42, -.055, 1.54), (.115, .012, .040))
    f = _student((0, 0, 0), 0, 1.12)
    SF = S0.bed_((0, 0, 0), .82)
    b = S0.burghi()
    keylight(.8, (0, 3, 1.1))

    def anim(t, lt, u):
        k = seg(u, .10, 1.0)
        x = lerp(-1.55, 1.75, k)
        hp = .04 * abs(math.sin(7 * t))
        f.R.location, f.R.rotation_euler = (x, 3.25, hp), (.0, .22, PI / 2 - .55)
        f.pose(t, look=(.4, .1), brow=.6, wide=.2, lean=.30, nod=-.2, a=(.38, .05, 1.30), b=(-.38, .05, 1.30), blink=lt - .8)
        SF.location, SF.rotation_euler = (x - .12, 3.42, 1.42 + hp + .02 * math.sin(7 * t + 1)), (0, .06 * math.sin(7 * t), .10)
        bu(T, t, lt, b, -.75, 2.30, .55, z=.0, look=(.5 * k, .3), wide=.9, brow=.7, tilt=.09 * math.sin(3 * t), arms=(.8, 1.35 + .15 * math.sin(7 * t)), blink=lt - 1.0)
        dolly(u, (-1.05, -.95, 1.15), (.55, -.80, 1.40), (-.45, 3.4, 1.25), (.35, 3.4, 1.30), 22, (-.05, .05))
        return {}
    return anim


def s_sofa(S, T):
    """The famous sofa: the lady lies on it in full length, her bonnet on her chest, eyes to the ceiling; at her head sits Ziad, legs crossed, a notebook, glasses on his nose, nods wisely."""
    P.air("rom41", .55, (0, 3, .9))
    U.planks(-2, 6, 5., 0)
    hb(mat("e_std", (.12, .19, .075), .9, bump=.2, bscale=9), None, (0, 4.6, 1.8), (5, .08, 1.8))
    for i in range(11):
        hb(mat("e_ste", (.17, .25, .10), .9), None, (-3.4 + .68 * i, 4.51, 1.8), (.10, .02, 1.8), bevel=.002)
    S0.bed_((-.25, 3.0, 0), 1.25)
    NR = [((-1.9, 4.46, 2.0), "ask"), ((.0, 4.46, 2.15), "spiral"), ((1.7, 4.46, 2.0), "ring")]
    for (x, y, z_), n_ in NR:
        hb(GOLD(), None, (x, y, z_), (.33, .03, .40), bevel=.02)
        hb(S0.CREAM(), None, (x, y - .025, z_), (.28, .02, .35), bevel=.004)
        q = S0.even(S0.SIGN[n_], 40) * .36
        K.tube("pct", [(x + a, y - .05, z_ - .24 + c) for a, c in q], .012, S0.WALN(1), None)
    K.light("POINT", (1.95, 3.4, 1.75), 34, (1, .66, .28), .12).visible_glossy = False
    V.lathe("flp", [(0, 0), (.16, .01), (.03, .04), (.02, 1.45), (0, 1.46)], O.BRASS(), None, n=40).location = (1.95, 3.7, 0)
    V.lathe("shd", [(.12, 1.78), (.27, 1.44)], glow("e_shd", (1, .66, .26), 1.5), None, n=60).location = (1.95, 3.7, 0)
    keylight(.85, (0, 3, .8))
    e, z = Eel(r=.085), S0.ziad()
    S0.specs
    head = z
    NB = K.empty("nbk", (0, 0, 0))
    hb(TOM(), NB, (0, 0, 0), (.13, .012, .17), bevel=.006)
    hb(S0.CREAM(), NB, (0, -.012, 0), (.12, .006, .16), bevel=.002)
    for i in range(6):
        hb(S0.INK(), NB, (-.01, -.020, .11 - .042 * i), (.085, .001, .003), bevel=0)
    PN = cyl(U.SAFF(), None, (0, 0, 0), .011, .20)
    b = S0.burghi()
    del head

    def anim(t, lt, u):
        br = .012 * math.sin(2 * t)
        q = S0.even([(-1.20, 2.72, 1.10 + br), (-1.02, 2.78, .92 + br), (-.70, 2.82, .72), (-.30, 2.82, .68 + br), (.15, 2.80, .68), (.60, 2.82, .67), (.95, 2.80, .66), (1.18, 2.75, .52 + .05 * math.sin(3 * t))])
        e.put(q, t, look=(.2 + .5 * seg(u, .55, .65), .7 - .5 * seg(u, .55, .65)), wide=.3, lids=.25 * (1 - seg(u, .55, .6)), yaw=.25, tilt=-.35, blink=lt - 1.2, brow=.8, smile=-.3)
        z.location = (1.62, 2.95, -.38)
        wr = .02 * math.sin(16 * t) * (u > .45)
        zi(T, t, z, (.26, -.42, 1.24, .2, .2), (-.06 + wr, -.48, 1.30 + .5 * wr, -.1, .4), ease(seg(u, .0, .15)), yaw=-.50, pitch=.10, tilt=-.10 + .04 * math.sin(3 * t), brows=.7, blink=lt - .8)
        NB.location, NB.rotation_euler = (1.70, 2.40, .98), (-.55, .1, -.25)
        PN.location, PN.rotation_euler = (1.55 + wr, 2.36, 1.04 + .5 * wr), (.6, .5, 0)
        bu(T, t, lt, b, -2.0, 3.55, .5, z=.0, look=(.6, -.1), wide=.6, brow=.8, tilt=.07 * math.sin(2 * t), arms=(.7, .7), blink=lt - 1.3)
        dolly(u, (-.75, -.65, 1.45), (.45, -.55, 1.15), (-.05, 3.0, .92), (.15, 3.0, .92), 23, (-.04, .05))
        return {}
    return anim


def s_water(S, T):
    """She closes her eyes, and the room fills with green water to the ceiling; notebook, lamp, slippers, Burghi with a snorkel, all float; she smiles; bubbles write a question mark."""
    S0.under(1., tgt=(0, 3.2, 1.2))
    S0.bed_((-.1, 3.2, 0), 1.25)
    K.mesh("snd", [(-22, -4, 0), (22, -4, 0), (22, 16, 0), (-22, 16, 0)], [(0, 1, 2, 3)], K.pbr("e_sea", (.34, .30, .13), .95, bump=.8, bscale=9), None)
    for (x, z_), n_ in (((-1.9, 2.0), "ask"), ((1.8, 2.2), "ring")):
        E = K.empty("pcf", (x, 4.4, z_))
        hb(GOLD(), E, (0, 0, 0), (.33, .03, .40), bevel=.02)
        hb(S0.CREAM(), E, (0, -.025, 0), (.28, .02, .35), bevel=.004)
        K.tube("pct", [(a, -.05, -.24 + c) for a, c in S0.even(S0.SIGN[n_], 40) * .36], .012, S0.WALN(1), E)
    e, b, z = Eel(r=.085), S0.burghi(hat=False), S0.ziad()
    H_ = bpy.data.objects["b_head"]
    ring(TOM(), H_, (0, -.250, .09), .235, .024, (PI / 2, 0, 0)).scale = (1.05, .62, 1)
    K.tube("snk", [(.12, -.27, -.10), (.28, -.22, -.06), (.33, -.12, .15), (.33, -.08, .55)], .026, U.SAFF(), H_)
    FL = []
    for i, (x, y, z_, m_) in enumerate(((1.4, 2.6, 1.7, TOM()), (-1.0, 2.4, 2.0, U.SAFF()), (.55, 3.9, 2.2, S0.CREAM()))):
        E = K.empty("flo", (x, y, z_))
        hb(m_, E, (0, 0, 0), (.14, .02, .18), bevel=.01) if i != 1 else V.lathe("cup", [(0, 0), (.07, 0), (.09, .11), (.08, .11), (.06, .02), (0, .02)], m_, E, n=40)
        FL.append((E, E.location.copy()))
    MT = S0.Motes(120)
    qs = S0.even(S0.SIGN["ask"], 26)
    BQ = [ball(K.pbr("e_bbq", (.85, .95, .70), .03, coat=1., alpha=.45, emit=(.7, 1, .6), es=.10), None, (0, 0, 0), .050) for _ in range(27)]

    def anim(t, lt, u):
        MT.set(t, .16)
        k = ease(seg(u, .10, .35))
        q = S0.even([(-1.0, 2.85, 1.05 + .25 * k + .03 * math.sin(2 * t)), (-.85, 2.9, .85 + .25 * k), (-.45, 3.0, .75 + .30 * k + .05 * math.sin(3 * t)), (0, 3.0, .75 + .42 * k + .06 * math.sin(3 * t + 1)), (.5, 3.0, .72 + .40 * k + .07 * math.sin(3 * t + 2)), (1.0, 2.95, .70 + .5 * k + .08 * math.sin(3 * t + 3)), (1.35, 2.9, .66 + .75 * k + .10 * math.sin(3 * t + 4))])
        e.put(q, t, look=(.1, .2), wide=0, lids=.85, yaw=.12, tilt=.10 * math.sin(1.6 * t), blink=9, brow=.9, smile=1.7)
        bu(T, t, lt, b, .75 + .10 * math.sin(1.1 * t), 2.45, -.25 + .2 * math.sin(.9 * t), z=.75 + .18 * math.sin(1.4 * t), look=(-.4, .0), wide=.9, brow=.5, tilt=.20 * math.sin(1.2 * t), arms=(1.1 + .5 * math.sin(4 * t), 1.1 - .5 * math.sin(4 * t)), blink=lt - .9)
        z.location = (1.85, 3.4, .30 + .10 * math.sin(1.3 * t))
        zi(T, t, z, (.46, -.26, 1.25 + .1 * math.sin(2 * t), .3, .3), (-.44, -.30, 1.15 - .1 * math.sin(2 * t), -.3, .3), 1, yaw=-.4, brows=.6, tilt=.12 * math.sin(1.1 * t), blink=lt - 1.4)
        for i, (E, p) in enumerate(FL):
            E.location = p + Vector((.08 * math.sin(.9 * t + i), 0, .12 * math.sin(1.2 * t + 2 * i)))
            E.rotation_euler = (.6 * math.sin(.8 * t + i), .7 * math.sin(.6 * t + 2 * i), .4 * t)
        for i, o in enumerate(BQ):
            f = ease(seg(u, .40 + .010 * i, .60 + .010 * i))
            a, c = (qs[i] if i < 26 else (0, .02))
            o.location = (-1.05 + .70 * a * f + .1 * (1 - f) * math.sin(9 * i), 2.75, 1.45 + f * (.05 + .62 * c) + .01 * math.sin(4 * t + i))
            o.scale = (max(.001, f) * (.034 + .006 * math.sin(3 * t + i)),) * 3
        dolly(u, (.65, -.65, 1.05), (-.45, -.55, 1.40), (.10, 3.0, 1.20), (.05, 3.0, 1.30), 22, (.06, -.06))
        return {}
    return anim
