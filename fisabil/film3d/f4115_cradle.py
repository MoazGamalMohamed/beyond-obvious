"""FILM 41, scene 15: back to the well.

Lines: 0 Z and after a while... leaves of glass came out of the curtain! | 1 B her little ones! how small they are! and where do they go? | 2 Z the current carries them for a year or two... to the very same rivers! | 3 B and do all of them come back? | 4 Z few of them! they are now critically endangered... and we must open the rivers! | 5 B Ziad! come! in the bucket there is a small rope... with two eyes! | 6 Z and it draws a question mark! we start again! | 7 B this time I know the address! | 8 Z follow us. in the next film, a dinosaur they called the egg thief... and the eggs were its children!"""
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
    import marac as L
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
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "SLU"), (4, 4, "BBC Wildlife")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_leaves)), dict(t0=w(1) - .3, f=live(s_little)), dict(t0=w(2) - .3, f=live(s_current)), dict(t0=w(3) - .3, f=live(s_empty)),
            dict(t0=w(4) - .3, f=live(s_gate)), dict(t0=w(5) - .3, f=live(s_bucket)), dict(t0=w(6) - .3, f=live(s_mark)), dict(t0=w(7) - .3, f=live(s_address)),
            dict(t0=w(8) - .3, f=live(s_thief))]


def _gold(i):
    return mat("e_wd%d" % (i % 3), ((.66, .42, .050), (.50, .34, .040), (.78, .54, .09))[i % 3], .6, coat=.4, sss=.1)


def _curtain(y=5.0, n=98, w=6.1, top=4.4, bot=-1.9, seed=2):
    g = np.random.default_rng(seed)
    S_ = []
    for i in range(n):
        x = -w + 2 * w * i / (n - 1)
        o = K.tube("drp", [(0, 0, 0)] * 10, .040, _gold(i), None, [1] * 9 + [.4])
        LV = [(ball(_gold(i + j), None, (0, 0, 0), (.055, .055, .06) if j % 4 == 0 else (.13, .014, .050)), (j + g.uniform(.1, .9)) / 12, g.uniform(-.08, .08)) for j in range(12)]
        S_.append((o, LV, x, g.uniform(0, 6), g.uniform(-.12, .12)))

    def f(t, amp=1.):
        for o, LV, x, ph, dy in S_:
            P_ = [Vector((x + .06 * amp * math.sin(1.2 * t + ph + j / 3), y + dy + .05 * math.sin(t + ph), lerp(top, bot, j / 9))) for j in range(10)]
            A.pts(o, P_)
            for q, k_, dx in LV:
                k = k_ * 9
                i = min(8, int(k))
                q.location = P_[i].lerp(P_[i + 1], k - i) + Vector((dx, -.05, 0))
                q.rotation_euler = (0, .6 * math.sin(7 * k_ + ph) + .15 * math.sin(1.4 * t + ph), 0)
    return f


def s_leaves(S, T):
    """The curtain trembles; between its strands small clear leaves slip out, one, ten, a hundred, like sparks from a fire, turn towards the light and look about them."""
    S0.under(1.1, tgt=(0, 3.4, 1.2))
    keylight(1., (0, 3.2, 1.2))
    K.light("AREA", (0, 7.5, 1.6), 240, (1, .62, .20), 2.6, (0, 4, 1.3)).visible_glossy = False
    ball(K.beam_mat("e_gbh", (1, .62, .20), .55), None, (0, 6.6, 1.6), (2.6, .3, 2.3))
    DP = _curtain()
    MT = S0.Motes(100)
    LV = [S0.Leaf(1., name="sm%d" % i) for i in range(20)]
    g = np.random.default_rng(6).random((20, 6))
    FAR = W.Dots(260, (.86, .92, .60), .5, "e_far")
    h = np.random.default_rng(5).random((260, 5))

    def anim(t, lt, u):
        MT.set(t, .08)
        DP(t, 1.6)
        q = np.maximum(0, lt - .15 - 3.0 * h[:, 0])
        X_ = np.stack([-2.6 + 5.2 * h[:, 1] + .5 * (h[:, 2] - .5) * q + .1 * np.sin(2 * t + 9 * h[:, 3]), 4.75 - .55 * q, .2 + 2.2 * h[:, 3] + .22 * q], 1)
        FAR.set(np.where((q > 0)[:, None], X_, -50.), .010 + .016 * h[:, 4])
        for i, l_ in enumerate(LV):
            a = g[i]
            q = max(0, lt - .20 - 2.0 * a[0] * (i > 0))
            k = min(1, q / .7)
            y = 4.8 - (1.05 if i else 1.0) * q ** .85 * (.6 + .5 * a[1])
            x = -2.4 + 4.8 * a[2] + .6 * (a[3] - .5) * q if i else .15 + .10 * math.sin(1.4 * t)
            z_ = .4 + 1.8 * a[4] + .16 * q if i else 1.25 + .05 * q
            l_.set((x + .08 * math.sin(2 * t + i), max(1.4 if i else 1.55, y), z_ + .06 * math.sin(1.7 * t + 2 * i)), t + i, 0, (.4 * math.sin(t + i), .5 * math.sin(.8 * t + 2 * i), (.5 * math.sin(.6 * t + i) if i else .2)), (.10 + .13 * a[5]) * k + .001 if i else .30 * k + .001, look=(-.2 + .5 * math.sin(1.1 * t + i), .1), wide=.9, blink=(lt - .3 * i) % 2.4)
        dolly(u, (-.40, -.75, 1.15), (.30, -.35, 1.42), (.0, 3.4, 1.25), (.05, 3.2, 1.36), 24, (-.05, .05))
        return {}
    return anim


def s_little(S, T):
    """Close: on Burghi's open claws, on his nose, on the button of his cap, sit glass children no longer than a fingernail; he does not dare to breathe; one looks him in the eye."""
    S0.under(1.1, tgt=(0, 3.0, 1.2))
    keylight(1.05, (0, 2.8, 1.2))
    DP = _curtain(5.6)
    MT = S0.Motes(100)
    b, z = S0.burghi(), S0.ziad()
    b.scale = (1.15,) * 3
    LV = [S0.Leaf(1., name="lt%d" % i) for i in range(9)]
    H_ = bpy.data.objects["b_head"]

    def anim(t, lt, u):
        MT.set(t, .08)
        DP(t)
        fl = .03 * math.sin(1.5 * t)
        bu(T, t, lt, b, -.42, 2.60, .28, z=-.10 + fl, look=(.35 + .3 * math.sin(1.3 * t), -.1), wide=1., brow=1.2, tilt=.07 * math.sin(1.6 * t), arms=(1.35, 1.40), blink=lt - 1.6)
        bpy.context.view_layer.update()
        M_ = H_.matrix_world
        for i, l_ in enumerate(LV):
            if i == 0:
                p, s, r = M_ @ Vector((.26, -.52, .10)), .26, (0, 0, PI + .3)
            elif i == 1:
                p, s, r = M_ @ Vector((.02, -.18, .47)), .15, (0, -.2, .2)
            elif i == 2:
                p, s, r = M_ @ Vector((-.42, -.36, .22)), .14, (0, .3, -.2)
            else:
                a = 1.1 * t + 2 * PI * i / 6
                p, s, r = Vector((-.15 + 1.10 * math.cos(a), 2.35 - .35 * math.sin(a), 1.20 + .45 * math.sin(1.3 * a + i))), .15 + .02 * (i % 3), (0, .3 * math.sin(a), a + PI / 2 if False else (PI if math.sin(a) > 0 else 0))
            l_.set(tuple(p + Vector((.012 * math.sin(3 * t + i), 0, .015 * math.sin(2.3 * t + i)))), t + i, 0, r, s, look=(-.4 if i == 0 else .2, .1), wide=1., blink=(lt - .35 * i) % 2.5)
        z.location = (1.15, 3.0, -.02 - fl)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.34, -.46, 1.24 + .04 * math.sin(2 * t), -.2, .3), ease(seg(u, .3, .5)), yaw=-.45, pitch=.05, brows=.7, tilt=.08, blink=lt - .9)
        dolly(u, (.30, -.05, 1.25), (-.20, .25, 1.40), (.05, 2.8, 1.22), (.0, 2.8, 1.30), 26, (.03, -.03))
        return {}
    return anim


def s_current(S, T):
    """A river inside the sea: a broad glowing band sweeps from the right front to the left horizon; on it thousands of leaves ride like passengers on a moving stairway; over it sun and moon wheel past, twice round; at its end stand tiny mountains and a river mouth."""
    P.air("nit41", .95, (0, 6, 1))
    O.stars(400, 6, 62., 1.4)
    a, c = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(0, 1, 160))
    yy = 1.2 + 50 * c ** 1.7
    cx = 3.0 * np.sin(2.6 * c + .5) * (1 - c) - 6.5 * c ** 1.4 + .4
    w = 1.35 + 2.2 * c
    BD = K.mesh("bnd", np.zeros((160 * 24, 3)), OK.grid(24, 160), K.pbr("e_bnd", (.10, .34, .20), .12, coat=1., emit=(.20, .62, .34), es=.30), None)
    oc = U.Ocean(U.GLASSW(1), foam=0, z=-.10)
    N = 1500
    q = np.random.default_rng(4).random((N, 4))
    PS_ = W.Dots(N, (.88, .92, .60), .9, "e_pas")
    LV = [S0.Leaf(1., name="cu%d" % i) for i in range(14)]
    SU = ball(glow("e_sny", (1, .56, .13), 1.25), None, (0, 52, 0), (2.7, .2, 2.7))
    MO = ball(glow("e_mon", (1, .60, .20), .95), None, (0, 52, 0), (1.9, .2, 1.9))
    r = random.Random(3)
    for i in range(16):
        x = -13 + 1.05 * i
        K.prim("cone", "mtn", mat("e_mt%d" % (i % 2), ((.075, .11, .050), (.10, .13, .055))[i % 2], .95, bump=1., bscale=3), None, loc=(x, 50 + r.uniform(-1, 1), r.uniform(.2, .8)), radius1=r.uniform(1.3, 2.2), radius2=.05, depth=r.uniform(2.0, 4.6), vertices=9)
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.72,) * 3
    keylight(1., (0, 3.6, 1.0))
    BT = K.empty("lbt", (0, 0, 0))
    v = []
    for i in range(28):
        p = i / 27
        w_ = .50 * (1 - abs(2 * p - 1) ** 3) ** .8 + .02
        for j in range(11):
            g_ = PI * j / 10
            v.append((-1.0 + 2.0 * p, w_ * math.cos(g_), .36 + .16 * (2 * p - 1) ** 2 - .42 * math.sin(g_) ** .7))
    K.mesh("bth", v, OK.grid(11, 28), TOM(), BT).modifiers.new("s", "SOLIDIFY").thickness = .05

    def at(f, s):
        """A point on the band: f along 0..1, s across -1..1."""
        y = 1.2 + 50 * f ** 1.7
        x = 3.0 * np.sin(2.6 * f + .5) * (1 - f) - 6.5 * f ** 1.4 + .4
        return x + s * (1.35 + 2.2 * f), y

    def anim(t, lt, u):
        oc.set(.9 * t, .10)
        zz = .10 + .05 * np.sin(24 * c - 3.2 * t) + .03 * np.sin(6 * a + 2 * t) - .10 * a ** 4
        A.put(BD, np.stack([cx + a * w, yy, zz], -1).reshape(-1, 3))
        f = (q[:, 0] + .085 * t * (.7 + .5 * q[:, 1])) % 1
        x, y = at(f, (2 * q[:, 1] - 1) * .92)
        PS_.set(np.stack([x, y, .17 + .05 * np.sin(24 * f - 3.2 * t) + .03 * q[:, 2]], 1), .010 + .018 * q[:, 3] + .030 * f)
        for i, l_ in enumerate(LV):
            fi = (i / 14 * .42 + .040 * lt) % .42
            s = -.85 + 1.7 * ((i * 5) % 14) / 13
            x0, y0 = at(fi, s)
            x1, y1 = at(fi + .01, s)
            l_.set((float(x0), float(y0), .30 + .05 * math.sin(24 * fi - 3.2 * t)), t + i, 0, (.0, .05 * math.sin(2 * t + i), math.atan2(float(y1 - y0), float(x1 - x0))), .26 + .5 * fi, look=(.3, .2), blink=(lt - .3 * i) % 2.4, wide=.7)
        an = 2 * PI * (2 * u) + .5
        for o, p in ((SU, 0), (MO, PI)):
            o.location = (2 - 17 * math.cos(an + p), 53, -3.5 + 15.5 * math.sin(an + p))
        bx, by = at(.115, .55)
        BT.location, BT.rotation_euler = (float(bx) + .1, float(by), .05 + .04 * math.sin(2 * t)), (.05 * math.sin(1.7 * t), .05 * math.sin(2.1 * t), .35)
        z.location = (float(bx) + .42, float(by) + .10, .06)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.50, -.06, 1.34, -.5, .5), ease(seg(u, .1, .3)), yaw=.05, brows=.6, blink=lt - .8)
        bu(T, t, lt, b, float(bx) - .30, float(by) - .10, .15, z=.14 + .04 * math.sin(2 * t), look=(-.4, .3), wide=.8, brow=.9, tilt=.05, arms=(1.45, .9), blink=lt - 1.2)
        dolly(u, (-.85, -1.55, 1.75), (.25, -1.35, 2.15), (.20, 5, .95), (-.10, 5, 1.05), 21, (-.05, .05))
        return {}
    return anim


def s_empty(S, T):
    """The bank of a river at dusk, thirty chairs, thirty towels, thirty small name flags; only three glass children have come out of the water and stand at the rail; Burghi with the list looks up."""
    P.air("mud41", .85, (0, 4, .8))
    oc = U.Ocean(U.GLASSW(2), y=(4.0, 60), z=-.25, foam=0)
    K.mesh("bnk", [(-9, -2, 0), (9, -2, 0), (9, 4.2, 0), (-9, 4.2, 0), (9, 4.6, -.8), (-9, 4.6, -.8)], [(0, 1, 2, 3), (3, 2, 4, 5)], K.pbr("e_bnk", (.30, .22, .085), .95, bump=.8, bscale=9), None, smooth=False)
    r = random.Random(4)
    for i in range(10):
        for j in range(3):
            x, y = -2.7 + .60 * i, 2.0 + .75 * j
            E = K.empty("cot", (x, y, 0))
            hb(S0.WALN(0), E, (0, 0, .10), (.21, .13, .015), bevel=.006)
            ball(S0.CREAM(), E, (-.11, 0, .14), (.07, .09, .035))
            hb((TOM(), U.SAFF(), mat("e_bl3", (.10, .24, .085), .9))[(i + j) % 3], E, (.06, 0, .135), (.13, .115, .018), bevel=.012)
            for a in (-.18, .18):
                cyl(S0.WALN(1), E, (a, 0, .05), .012, .10)
            cyl(O.BRASS(), E, (-.21, .10, .20), .006, .30)
            K.mesh("flg", [(-.21, .10, .35), (-.21, .10, .27), (-.10, .10, .31)], [(0, 1, 2)], TOM() if (i * 3 + j) % 2 else U.SAFF(), E, smooth=False)
    LV = [Eel(r=.062, hat=False, n=40, name="ge%d" % i) for i in range(3)]
    for e in LV:
        for nd in e.m.node_tree.nodes:
            if nd.type == "VALTORGB":
                nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (.62, .74, .40, 1), (.82, .86, .56, 1)
        e.m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .7
    b, z = S0.burghi(), S0.ziad()
    LI = K.empty("lst", (0, 0, 0))
    hb(S0.WALN(1), LI, (0, 0, 0), (.15, .012, .21), bevel=.008)
    hb(S0.CREAM(), LI, (0, -.014, -.01), (.13, .003, .18), bevel=.001)
    for i in range(8):
        hb(S0.INK(), LI, (.015, -.019, .13 - .038 * i), (.085, .001, .004), bevel=0)
        if i < 3:
            ball(TOM(), LI, (-.095, -.020, .13 - .038 * i), (.010, .003, .010))
    keylight(1., (0, 3.2, .8))

    def anim(t, lt, u):
        oc.set(t, .10)
        for i, e in enumerate(LV):
            x = -.62 + .46 * i
            k = ease(seg(u, .05 + .10 * i, .25 + .10 * i))
            y = lerp(4.6, 4.02, k)
            h = lerp(-.3, .66 + .06 * i, k) + .015 * math.sin(3 * t + i)
            e.put(S0.even([(x, y - .10, h), (x + .02, y, h - .12), (x + .05 * math.sin(3 * t + i), y + .10, h - .30), (x, y + .35, h - .48), (x + .1, y + .6, h - .55)], 40), t, look=(.4 * math.sin(1.5 * t + i), -.1), wide=1., yaw=.2 * math.sin(1.2 * t + i), blink=(lt - .4 * i) % 2.2, brow=.9)
        bu(T, t, lt, b, 1.30, 2.35, -.40, z=0, look=(-.4, -.3 + .5 * seg(u, .55, .65)), wide=.7, brow=1.2, tilt=.07, arms=(1.25, .8), blink=lt - .8)
        LI.location, LI.rotation_euler = (.87, 1.92, 1.02), (-.35, 0, -.35)
        z.location = (-1.65, 2.85, 0)
        zi(T, t, z, (.22, -.34, 1.0, .1, .1), (-.22, -.34, 1.0, -.1, .1), 1, yaw=.45, pitch=.10, brows=.3, tilt=.05, blink=lt - .7)
        dolly(u, (-.55, -.95, 1.65), (.35, -.80, 1.45), (.0, 3.3, .72), (.0, 3.3, .75), 23, (-.04, .04))
        return {}
    return anim


def s_gate(S, T):
    """A dark weir across a river; before it a crowd of glass children and nowhere to go; Ziad turns a great red wheel, the gate goes up, light and water burst through, they shoot past us; on the banks lamps go on."""
    P.air("rai41", 1.15, (0, 5, 1))
    wd = mat("e_wei", (.15, .13, .085), .8, bump=.7, bscale=5)
    for s in (-1, 1):
        hb(wd, None, (s * 4.0, 5.2, .9), (2.55, .45, 1.9), bevel=.05)
        for j in range(5):
            hb(mat("e_we2", (.10, .088, .060), .8), None, (s * 4.0, 4.74, -.7 + .72 * j), (2.55, .02, .012), bevel=0)
        hb(wd, None, (s * 1.36, 5.0, 1.75), (.17, .62, 2.6), bevel=.04)
    hb(wd, None, (0, 5.0, 3.55), (1.6, .55, .24), bevel=.04)
    GT = K.empty("gat", (0, 4.95, 0))
    hb(mat("e_gt", (.23, .105, .045), .55, metal=.5, bump=.8, bscale=14), GT, (0, 0, .95), (1.22, .08, 1.55), bevel=.02)
    for j in range(4):
        hb(mat("e_gt2", (.11, .075, .040), .5, metal=.6), GT, (0, -.10, -.20 + .75 * j), (1.22, .05, .06), bevel=.01)
    GL = glow("e_gld", (1, .70, .30), .9)
    hb(GL, None, (0, 8.0, 1.2), (2.4, .02, 2.6), bevel=0)
    LG = K.light("AREA", (0, 7.0, 1.4), 0, (1, .72, .32), 2., (0, 2.0, .8))
    LG.visible_glossy = False
    WH = K.empty("whl", (2.05, 3.35, 1.18))
    ring(TOM(), WH, (0, 0, 0), .40, .038, (PI / 2, 0, 0))
    cyl(O.BRASS(), WH, (0, 0, 0), .07, .10, (PI / 2, 0, 0))
    for i in range(3):
        cyl(TOM(), WH, (0, 0, 0), .022, .78, (0, PI / 2 - PI * i / 3, 0))
    cyl(wd, None, (2.05, 3.50, .45), .10, 1.4)
    n = 90
    a, c = np.meshgrid(np.linspace(-1.2, 1.2, 40), np.linspace(0, 1, n))
    WT = K.mesh("wtr", np.zeros((n * 40, 3)), OK.grid(40, n), K.pbr("e_wt5", (.05, .22, .14), .10, coat=1., bump=.4, bscale=9), None)
    K.mesh("wt2", [(-9, -2, -.16), (9, -2, -.16), (9, 4.8, -.16), (-9, 4.8, -.16)], [(0, 1, 2, 3)], K.pbr("e_wt5", (.05, .22, .14), .10, coat=1.), None)
    hb(wd, None, (2.15, 3.2, -.12), (.85, .75, .10), bevel=.03)
    hb(wd, None, (-2.15, 3.2, -.12), (.85, .75, .10), bevel=.03)
    LE = [Eel(r=.034, hat=False, n=36, name="gg%d" % i) for i in range(11)]
    for e in LE:
        for nd in e.m.node_tree.nodes:
            if nd.type == "VALTORGB":
                nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (.62, .74, .40, 1), (.82, .86, .56, 1)
        e.m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .75
    g = np.random.default_rng(3).random((11, 4))
    FO = W.Dots(420, (.84, .88, .70), .3, "e_fom")
    q = np.random.default_rng(8).random((420, 5))
    b, z = S0.burghi(), S0.ziad()
    keylight(.95, (0, 3.2, 1.0))
    LP = []
    for i in range(6):
        x = (-3.4, -2.6, 2.9, 3.6, -4.2, 4.4)[i]
        E = K.empty("lmp", (x, 4.55, 2.80))
        cyl(O.BRASS(), E, (0, 0, .15), .02, .3)
        LP.append(ball(glow("e_lm%d" % i, (1, .62, .22), 2.6), E, (0, 0, .36), .085))

    def anim(t, lt, u):
        op = ease(seg(u, .34, .66))
        GT.location.z = 2.35 * op + .012 * math.sin(40 * t) * (0 < seg(u, .34, .66) < 1)
        LG.data.energy = 420 * op
        fl = seg(u, .40, .60)
        z_ = -.12 + .06 * np.sin(5 * c * 7 - 9 * t + 2 * a) * op + .28 * op * np.exp(-((c - .93) / .06) ** 2) * (1 - .4 * np.abs(a))
        A.put(WT, np.stack([a * (1 + .5 * (1 - c) * op), -1.5 + 6.6 * c, z_ + .02], -1).reshape(-1, 3))
        f = (q[:, 0] + .9 * t) % 1
        on = op > .05
        X_ = np.stack([-1.1 + 2.2 * q[:, 1] + (q[:, 1] - .5) * 1.4 * f, 4.7 - 3.6 * f, .05 + .9 * op * (q[:, 2] * np.sin(PI * f)) * (1 - f)], 1)
        FO.set(X_ if on else X_ - 50, (.007 + .016 * q[:, 3]) * op + 1e-5)
        for i, e in enumerate(LE):
            d = g[i]
            x0, y0, z0 = -1.0 + 2.0 * (i / 10), 2.6 + 1.2 * d[1], .38 + .20 * d[2]
            k = ease(seg(u, .46 + .20 * d[0], .66 + .24 * d[0]))
            s = np.linspace(0, .75, 36)
            up = np.stack([x0 + .05 * np.sin(8 * s - 5 * t + i), y0 + .25 * s, z0 - s * .75 + .02 * math.sin(3 * t + i)], 1)
            yy = y0 + (6.6 - y0) * k
            hop = .55 * math.sin(PI * min(1, k * 1.15)) * (.6 + .6 * d[3])
            go = np.stack([x0 * (1 - .4 * k) + .07 * np.sin(9 * s - 9 * t + i), yy - .75 * s / .75 * .9, .15 + hop - .45 * hop * s + .10 * np.sin(6 * s - 6 * t)], 1)
            w = min(1, 5 * k)
            e.put(up * (1 - w) + go * w, t, look=(.2, .6), wide=1., yaw=2.8 + .3 * math.sin(i) if (i % 3 or k > 0) else .3, blink=(lt - .3 * i) % 2.3)
        for i, o in enumerate(LP):
            o.scale = (.085 * ease(seg(u, .66 + .05 * i, .70 + .05 * i)) + .001,) * 3
        rt = 6.5 * ease(seg(u, .28, .68))
        WH.rotation_euler.y = rt
        z.location = (1.92, 3.75, 0)
        a1 = math.sin(rt * 1.0)
        zi(T, t, z, (.36, -.42, 1.20 + .22 * a1, .3, .3), (-.20, -.42, 1.20 - .22 * a1, -.3, .3), 1, yaw=-.15, pitch=.05, lean=.10 * a1, brows=-.1 + .8 * op, blink=lt - .9)
        bu(T, t, lt, b, -1.95, 2.95, .55 + .25 * math.sin(3 * t) * op, z=.0 + .12 * abs(math.sin(8 * t)) * (op > .5), look=(.5, .2), wide=1., brow=1.1, tilt=.08 * math.sin(4 * t), arms=(1.55, 1.55) if u > .5 else (.9, 1.1), blink=lt - 1.2)
        dolly(u, (-.55, -1.25, 1.35), (.25, -.90, 1.75), (.0, 4.2, 1.18), (.0, 4.2, 1.25), 21, (-.05, .05))
        return {}
    return anim


def _dawn(k=1., tgt=(0, 3, 1.)):
    """The village of the first scene, years later, at sunrise."""
    S0.green(1.05 * k, "mud41", (.085, .130, .038), blades=2600, tgt=tgt)
    for x, y, r, c in ((-4.6, 9., .5, 0), (4.4, 10., -.45, 1), (-7.8, 14, .4, 2), (1.2, 16., .05, 0), (8., 15., -.5, 2)):
        S0.cottage((x, y, 0), 1.25, r, c, lit=False)
    ball(glow("e_ssn", (1, .52, .13), 1.25), None, (-7.5, 46, 4.4), (3.0, .2, 3.0))
    keylight(1.05 * k, tgt)


def s_bucket(S, T):
    """Sunrise over the same village; the old well; Burghi, thirsty as ever, winds the bucket up, looks in, looks again, screams and calls; Ziad comes running over the meadow with toast in his mouth."""
    _dawn()
    wl = S0.Well((.25, 3.1, 0))
    b, z = S0.burghi(), S0.ziad()
    e = Eel(r=.022, hat=False, n=40, name="gls")
    for nd in e.m.node_tree.nodes:
        if nd.type == "VALTORGB":
            nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (.62, .74, .40, 1), (.82, .86, .56, 1)
    fl = GR.fireflies(20, 3, ((-4, 4), (3.4, 9), (.3, 2.2)), (1, .78, .30))
    SP = S0.Splash(50, (.70, .74, .50), .1, 3, .018)

    def anim(t, lt, u):
        fl(t) if callable(fl) else None
        k = ease(seg(u, .0, .24))
        wl.set(-8 * k, lerp(.45, .92, k), .3 * math.sin(3 * t) * (1 - .7 * u))
        bk = Vector((.25 + .036 * math.sin(3 * t) * (1 - .7 * u), 3.01, lerp(.45, .92, k)))
        pk = ease(seg(u, .34, .44))
        h = bk.z + .20 + .24 * pk + .01 * math.sin(4 * t)
        e.put(S0.even([(bk.x, bk.y - .03, h), (bk.x + .01, bk.y, h - .07), (bk.x + .03 * math.sin(4 * t), bk.y + .01, h - .15), (bk.x - .03, bk.y + .02, bk.z + .12)], 40), t, look=(.8, .4), wide=1.2, yaw=.5 * math.sin(1.1 * t), blink=lt - 1.8, brow=.9)
        e.show(k > .9)
        SP.set(lt, .36 * lt / max(u, 1e-6), (bk.x, bk.y, bk.z + .24), .28) if u > .3 else SP.set(0, 1, (0, 0, -9), .1)
        sc = seg(u, .48, .54)
        bu(T, t, lt, b, 1.38 + .12 * ease(sc), 2.78, -.55 + .75 * ease(seg(u, .56, .64)), z=.14 * abs(math.sin(9 * t)) * (sc > 0) * (u < .9), look=(-.5 * (1 - sc) + .1, -.5 * (1 - sc) + .1), wide=.7 + .7 * sc, brow=1.2, tilt=.10 * math.sin(3 * t), nod=.16 * (1 - sc), arms=(1.2 + .4 * sc, 1.0 + .6 * sc), blink=lt - .9)
        r_ = ease(seg(u, .55, .98))
        x, y = lerp(-3.6, -1.15, r_), lerp(7.5, 3.3, r_)
        z.location = (x, y, .06 * abs(math.sin(10 * t)) * (r_ < 1))
        sw = math.sin(10 * t) * (0 < r_ < 1)
        zi(T, t, z, (.30, -.20 - .22 * sw, 1.10, .1, .2), (-.30, -.20 + .22 * sw, 1.10, -.1, .2), 1, yaw=.45, lean=.14 * (r_ < 1), brows=.7, blink=lt - .8)
        dolly(u, (-.55, -.55, 1.15), (.30, .10, 1.50), (.25, 3.2, 1.08), (.22, 3.2, 1.14), 23, (-.05, .05))
        return {}
    return anim


def s_mark(S, T):
    """Straight down into the bucket: round water with the sky in it, and in it a clear thread that bends itself, very carefully, into a question mark; two faces come over the rim, one from each side."""
    _dawn(1.0, (0, 2.6, 1.0))
    BK = S0.bucket(None, (0, 2.6, .30), 2.4, water=False)                                 # noqa: F841
    cyl(K.pbr("e_bwt", (.10, .26, .16), .05, coat=1., bump=.12, bscale=12), None, (0, 2.6, .30 + .20 * 2.4), .36, .02, (0, 0, 0), 80)
    hb(S0.STONE(1), None, (0, 2.6, .16), (.75, .75, .14), bevel=.05)
    e = Eel(r=.026, hat=False, n=70, name="gls")
    for nd in e.m.node_tree.nodes:
        if nd.type == "VALTORGB":
            nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (.66, .76, .42, 1), (.86, .88, .58, 1)
    b, z = S0.burghi(), S0.ziad()
    RG = [ring(K.pbr("e_rpl", (.50, .62, .36), .1, coat=1., alpha=.6), None, (0, 2.6, 0), 1., .02) for _ in range(3)]
    DT = ball(K.pbr("e_bbq", (.95, .98, .75), .03, coat=1., alpha=.7, emit=(1, .9, .5), es=.3), None, (0, 0, 0), .026)
    K.light("AREA", (.2, 1.6, 2.6), 40, (1, .84, .55), .6, (0, 2.6, .8)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .06, .50))
        q = S0.even(S0.SIGN["ask"], 70)
        zt = .30 + .215 * 2.4 + .012
        s = np.linspace(0, 1, 70)
        fig = np.stack([.0 + .42 * q[:, 0], 2.60 + .42 * (q[:, 1] - .72), np.full(70, zt)], 1)
        cir = np.stack([.24 * np.cos(4.4 * s - 2.2 * t), 2.6 + .24 * np.sin(4.4 * s - 2.2 * t), np.full(70, zt)], 1)
        P_ = cir * (1 - k) + fig * k
        P_[:, 0] += .008 * np.sin(12 * s - 5 * t)
        P_[:, 2] += .010 * np.sin(PI * s)
        e.put(P_, t, look=(0, -.4), wide=1.2, yaw=.2, nod=-.75, blink=lt - 1.9, brow=.9)
        d = ease(seg(u, .50, .58))
        DT.location, DT.scale = (.0, 2.60 + .42 * (-.02 - .72 + .02) - .0, zt + .01), (.028 * d + .0003,) * 3
        for i, o in enumerate(RG):
            f = (.5 * t + i / 3) % 1
            o.location = (0, 2.6, zt - .012)
            o.scale = (.04 + .30 * f, .04 + .30 * f, .12 * (1 - f) + .01)
        k2 = ease(seg(u, .10, .34))
        bu(T, t, lt, b, lerp(1.35, .80, k2), 3.15, -.45, z=-.42, look=(-.4, -.6), wide=1.1, brow=1.1, nod=-.10, tilt=.10, arms=(1.2, 1.2), blink=lt - 1.0)
        b.rotation_euler.x = -.08 * k2
        z.location = (lerp(-1.4, -.80, k2), 3.25, -.42)
        zi(T, t, z, (.34, -.46, 1.30, .2, .1), (-.28, -.42, 1.24, -.2, .1), 1, yaw=.35, pitch=.05, lean=.06 * k2, brows=.9, blink=lt - .8)
        dolly(u, (.18, .95, 2.35), (-.10, 1.10, 2.10), (.0, 2.72, .92), (.0, 2.74, .92), 27, (.05, -.05))
        return {}
    return anim


def s_address(S, T):
    """Burghi, ready in two seconds: bonnet, trunk, parasol, compass, and an unrolled sea chart with one golden spot; he strides off over the meadow in the wrong direction; Ziad turns him round by his cap."""
    _dawn(1.05)
    wl = S0.Well((1.9, 4.3, 0))
    b, z = S0.burghi(hat=True), S0.ziad()
    H_ = bpy.data.objects["b_head"]
    HT = K.empty("hat", (0, .02, .43), H_)
    HT.scale = (2.0,) * 3
    V.lathe("e_ht", [(0, .075), (.045, .070), (.068, .045), (.072, .006), (.130, -.004), (.132, .002), (.076, .014)], mat("e_st", (.72, .48, .13), .85, bump=.7, bscale=60), HT, n=60)
    ring(TOM(), HT, (0, 0, .016), .072, .008)
    TK, LI = S0.trunk(b, (.0, .46, .52), .62)
    TK.rotation_euler = (0, 0, PI)
    MP = K.mesh("map", [(0, 0, 0)] * 100, OK.grid(10, 10), S0.PAPER(0), None)
    SP_ = [ball(U.SAFF(), None, (0, 0, 0), .05), ball(TOM(), None, (0, 0, 0), .03)]
    RT = K.tube("rte", [(0, 0, 0)] * 12, .008, S0.INK(), None)
    CS = [K.tube("cst", [(0, 0, 0)] * 10, .009, S0.WALN(0), None) for _ in range(2)]
    fl = GR.fireflies(16, 3, ((-4, 4), (3.4, 9), (.3, 2.2)), (1, .78, .30))

    def anim(t, lt, u):
        fl(t) if callable(fl) else None
        wl.set(0, .92, .2 * math.sin(2 * t))
        tr = ease(seg(u, .56, .74))
        x = lerp(-.35, -1.05, seg(u, .25, .52)) + 1.0 * ease(seg(u, .74, 1.0))
        rt = lerp(-.30, .85, tr)
        hp = .07 * abs(math.sin(9 * t)) * (u > .25)
        bu(T, t, lt, b, x, 2.65, rt, z=hp, look=(lerp(-.6, .6, tr), .1), wide=.8, brow=.3 + .6 * tr, tilt=.08 * math.sin(4.5 * t), arms=(1.25, 1.35), blink=lt - .8)
        c = Vector((x + .10 + .30 * math.sin(rt), 2.18, 1.02 + hp))
        M_ = Matrix.Rotation(rt * .5, 4, "Z") @ Matrix.Rotation(-.25, 4, "X")

        def w(a, h, d=0.):
            return tuple(c + M_ @ Vector((a, d + .03 * math.sin(7 * a + 5 * t), h)))
        A.put(MP, np.array([w(-.36 + .72 * i / 9, -.24 + .48 * j / 9) for j in range(10) for i in range(10)]))
        SP_[0].location, SP_[1].location = w(-.20, -.08, -.012), w(.22, .12, -.012)
        SP_[0].scale, SP_[1].scale = (.055, .012, .045), (.026, .010, .026)
        A.pts(RT, [w(.22 - .42 * j / 11, .12 - .20 * j / 11 + .06 * math.sin(PI * j / 11), -.010) for j in range(12)])
        A.pts(CS[0], [w(.30 + .03 * math.sin(2.1 * j), -.22 + .049 * j, -.008) for j in range(10)])
        A.pts(CS[1], [w(-.31 + .025 * math.sin(1.7 * j + 1), -.22 + .049 * j, -.008) for j in range(10)])
        z.location = (lerp(1.35, .28 + (x + .9) * .8, ease(seg(u, .42, .58))), 3.12, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.44, -.34, 1.46, -.4, .5), ease(seg(u, .44, .58)), yaw=-.45, brows=.7, tilt=.10, blink=lt - .8)
        dolly(u, (.55, -.80, 1.10), (-.35, -.65, 1.40), (.10, 3.0, 1.05), (-.05, 3.0, 1.10), 22, (.05, -.05))
        return {}
    return anim


def s_thief(S, T):
    """The next film: red sand by night, a ring of long eggs; a feathered creature with a crest crouches over it, and Burghi's lantern catches it: a thief! it lifts its wings: under them, warm, lie the eggs; one cracks and a tiny beak says hello."""
    P.air("nit41", 1.1, (0, 4, .8))
    O.stars(500, 6, 62., 1.5)
    S0.moon((9, 42, 12), 2.6)
    a, c = np.meshgrid(np.linspace(-16, 16, 110), np.linspace(-3, 40, 110))
    K.mesh("dun", np.stack([a, c, .22 * np.sin(.7 * a + .3 * c) * np.clip((c - 4.5) / 4, 0, 1) + 1.1 * np.clip((c - 9) / 10, 0, 1) * (1 + np.sin(.45 * a)) + .010 * np.sin(14 * c + 2 * np.sin(1.4 * a))], -1).reshape(-1, 3), OK.grid(110, 110), K.pbr("e_dun", (.42, .17, .055), .95, bump=.5, bscale=16, col2=(.52, .24, .075), cscale=.8), None)
    NS = K.empty("nst", (.10, 3.5, 0))
    q = random.Random(4)
    V.lathe("nsr", [(0, .03), (.55, .04), (.82, .16), (1.0, .10), (1.15, 0)], K.pbr("e_nsr", (.36, .15, .050), .95, bump=1., bscale=12), NS, n=70)
    EG = []
    em = K.pbr("e_egg", (.62, .56, .34), .55, bump=.35, bscale=30, col2=(.46, .42, .24), cscale=3.)
    for i in range(14):
        g = 2 * PI * i / 14
        o = ball(em, NS, (.60 * math.cos(g), .60 * math.sin(g), .17), (.105, .105, .20), (1.05 * math.sin(g) * -1 * -1, 1.05 * math.cos(g), 0))
        EG.append(o)
    BD = K.empty("ovi", (.10, 3.5, .18))
    fm = K.pbr("e_ofe", (.50, .24, .060), .9, bump=1.2, bscale=18, col2=(.18, .11, .045), cscale=2.6)
    sk = K.pbr("e_osk", (.56, .40, .16), .5, coat=.4, bump=.4, bscale=30)
    ball(fm, BD, (0, .10, .32), (.44, .56, .34))
    NK = K.tube("onk", [(0, 0, 0)] * 8, .12, fm, None, [1.5, 1.35, 1.15, 1.0, .9, .85, .85, .9])
    HD = K.empty("ohd", (0, 0, 0))
    ball(sk, HD, (0, 0, 0), (.15, .20, .15))
    ball(sk, HD, (0, -.17, -.02), (.085, .12, .095))
    K.prim("cone", "obk", S0.INK(), HD, loc=(0, -.27, -.05), rot=(PI / 2 + .75, 0, 0), radius1=.075, radius2=.006, depth=.17, vertices=30)
    V.lathe("ocr", [(0, .26), (.05, .24), (.10, .12), (.13, 0)], TOM(), HD, n=40, sx=.42, sy=1.45).location = (0, .01, .10)
    EY = []
    for s in (-1, 1):
        ball(S0.CREAM(), HD, (s * .115, -.10, .05), (.050, .060, .065))
        p = ball(S0.INK(), HD, (s * .135, -.145, .05), (.024, .024, .034))
        br = hb(S0.INK(), HD, (s * .115, -.15, .135), (.045, .010, .010), bevel=.004)
        EY.append((s, p, br))
    WG = []
    for s in (-1, 1):
        E = K.empty("owg", (s * .30, .02, .44), BD)
        for i in range(13):
            f = i / 12
            ball(mat("e_of%d" % (i % 3), ((.50, .24, .060), (.62, .42, .12), (.20, .12, .050))[i % 3], .9, bump=.6, bscale=30), E, (s * (.06 + .56 * f), -.05 - .12 * math.sin(PI * f) - .012 * (i % 2), -.12 - .05 * f),
                 (.075, .020, .24 + .12 * math.sin(PI * (.2 + .7 * f))), (.25, -s * (.10 + .45 * f), 0))
        K.tube("owa", [(0, 0, 0), (s * .28, -.06, .06), (s * .60, -.10, .0)], .060, fm, E, [1.2, 1, .7])
        WG.append((E, s))
    TL = K.tube("otl", [(0, 0, 0)] * 7, .12, fm, None, [1.4, 1.2, 1, .8, .6, .5, .4])
    TF = K.empty("otf", (0, 0, 0))
    for i in range(7):
        hb(mat("e_of%d" % (i % 3), ((.50, .24, .060), (.62, .42, .12), (.20, .12, .050))[i % 3], .9), TF, (.20 * math.sin(-.9 + .3 * i), .0, .22 * math.cos(-.9 + .3 * i)), (.045, .010, .16), (0, -.9 + .3 * i, 0), .03)
    CHK = K.empty("chk", (0, 0, 0))
    ball(fm, CHK, (0, 0, 0), (.075, .075, .07))
    ball(sk, CHK, (0, -.03, .075), (.055, .06, .055))
    K.prim("cone", "chb", S0.INK(), CHK, loc=(0, -.10, .07), rot=(PI / 2 + .3, 0, 0), radius1=.022, radius2=.002, depth=.06, vertices=16)
    for s in (-1, 1):
        ball(S0.CREAM(), CHK, (s * .034, -.070, .095), .021)
        ball(S0.INK(), CHK, (s * .034, -.088, .095), .010)
    SHL = V.lathe("shl", [(0, .11), (.06, .09), (.095, .03), (.09, .0), (.075, .02)], em, None, n=30)
    b, z = S0.burghi(), S0.ziad()
    LN = K.empty("lnt", (0, 0, 0))
    cyl(O.BRASS(), LN, (0, 0, -.10), .075, .04)
    cyl(glow("e_lnf", (1, .60, .20), 4.), LN, (0, 0, 0), .050, .15)
    cyl(O.BRASS(), LN, (0, 0, .10), .07, .04)
    LT = K.light("POINT", (-.8, 2.3, 1.3), 0, (1, .64, .26), .08)
    LT.visible_glossy = False
    keylight(.85, (0, 3.4, .8))

    def anim(t, lt, u):
        on = ease(seg(u, .20, .28))
        up = ease(seg(u, .50, .66))
        LT.data.energy = 75 * on
        BD.location.z = .18 + .10 * up + .012 * math.sin(2 * t)
        BD.scale = (1, 1, 1 + .03 * math.sin(2.2 * t))
        sc = seg(u, .22, .28) - seg(u, .44, .52)
        hd = Vector((.10 + .10 * math.sin(1.4 * t) * (1 - sc) - .10 * sc, 2.98 - .10 * up, 1.12 + .18 * sc - .28 * up + .02 * math.sin(2 * t)))
        nb = Vector((.10, 3.30, .72 + .10 * up))
        A.pts(NK, [tuple(nb.lerp(hd, j / 7) + Vector((0, .20 * math.sin(PI * j / 7), .05 * math.sin(PI * j / 7)))) for j in range(8)])
        HD.location, HD.rotation_euler = hd, (.45 * up, .10 * math.sin(1.7 * t), -.45 * sc + .10 * math.sin(t))
        for s, p, br in EY:
            p.location = (s * .135 - .012 * sc, -.150, .05 - .015 * up)
            p.scale = (.024 * (1 - .3 * sc), .024, .034 * (1 - .3 * sc) * (.08 if (t % 2.7) < .10 else 1))
            br.location.z, br.rotation_euler.y = .135 + .025 * sc, s * (.35 * up + .2 * sc) * 1.
        for E, s in WG:
            E.rotation_euler = (0, s * (.55 - 1.05 * up) * 1. + .03 * math.sin(3 * t), -s * .25)
        for i in range(1):
            A.pts(TL, [(.10 + .06 * j * math.sin(1.2 * t), 3.95 + .14 * j, .62 + .02 * j * j) for j in range(7)])
        TF.location = (.10 + .36 * math.sin(1.2 * t), 4.80, 1.30)
        ck = ease(seg(u, .72, .80))
        e0 = Vector((.10 + .60 * math.cos(-PI / 2 - .22), 3.5 + .60 * math.sin(-PI / 2 - .22) - .05, .30))
        CHK.location, CHK.scale = e0 + Vector((0, -.03, .02 + .15 * ck)), (max(.001, ck) * 1.25,) * 3
        CHK.rotation_euler.z = .4 * math.sin(3 * t)
        SHL.location, SHL.rotation_euler = e0 + Vector((.015, -.03, .20 * ck + .13 * ck)), (.2, .15 * math.sin(3 * t), 0)
        SHL.scale = (max(.001, ck) * 1.0,) * 3
        bu(T, t, lt, b, -1.45, 2.60, .68, z=.0, look=(.6, -.1 - .3 * up), wide=.7 + .5 * up, brow=lerp(-.4, 1.2, up), tilt=.06, arms=(1.0, 1.45), blink=lt - 1.6)
        LN.location, LN.rotation_euler = (-.88, 2.20, .98), (0, .10 * math.sin(2.4 * t), 0)
        LN.scale = (.25 + .75 * on,) * 3
        z.location = (1.72, 3.0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.14, -.46, 1.38, .0, .5), ease(seg(u, .46, .60)), yaw=-.45, brows=.5, tilt=.06, blink=lt - .8)
        dolly(u, (.65, -.95, 1.35), (-.15, -.30, 1.20), (.0, 3.4, .88), (.02, 3.3, .72), 22, (.05, -.04))
        return {}
    return anim
