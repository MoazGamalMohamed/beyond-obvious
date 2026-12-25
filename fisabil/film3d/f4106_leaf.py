"""FILM 41, scene 6: the glass leaf.

Lines: 0 Z and in the sea there was another fish... clear as a leaf of glass! | 1 B I can see your nose through it, Ziad! | 2 Z they gave it a name of its own... and did not know who it was! | 3 B poor thing! a leaf without a tree! | 4 Z until an Italian scientist put it in a tank... and waited! | 5 B what is happening?! it gets narrow... and round... and long! | 6 Z it became like the rope! the leaf is the child! | 7 B this is you when you were small, Lady Lawlab! how pretty! | 8 Z so her cradle is in the sea... but in which sea?"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "BBC Wildlife"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_leaves)), dict(t0=w(1) - .3, f=live(s_nose)), dict(t0=w(2) - .3, f=live(s_drawer)), dict(t0=w(3) - .3, f=live(s_tree)),
            dict(t0=w(4) - .3, f=live(s_tank)), dict(t0=w(5) - .3, f=live(s_change)), dict(t0=w(6) - .3, f=live(s_meet)), dict(t0=w(7) - .3, f=live(s_album)),
            dict(t0=w(8) - .3, f=live(s_globe))]


def _museum(k=1., tgt=(0, 3, 1.1), wall=4.8, seed=1, gap=()):
    """A museum by lamplight: a wall of small walnut drawers with brass knobs, a long carpet, a whale's rib above."""
    P.air("rom41", .55 * k, tgt)
    U.planks(-2, 6, 6., 0)
    q = random.Random(seed)
    w = [S0.WALN(0), S0.WALN(1)]
    hb(w[1], None, (0, wall + .12, 2.1), (5.4, .08, 2.1))
    for j in range(8):
        for i in range(-2, 20):
            if (i, j) in gap:
                continue
            x, z_ = -4. + .50 * i, .32 + .50 * j
            hb(w[q.random() < .4], None, (x, wall, z_), (.232, .05, .232), bevel=.012)
            ball(O.BRASS(), None, (x, wall - .07, z_ - .06), .026)
            hb(S0.CREAM(), None, (x, wall - .053, z_ + .09), (.10, .004, .035), bevel=.001)
    K.mesh("cpt", [(-3.4, 1.3, .008), (3.4, 1.3, .008), (3.4, 4.3, .008), (-3.4, 4.3, .008)], [(0, 1, 2, 3)], K.pbr("e_rgg", (.42, .11, .035), .95, bump=.7, bscale=30, col2=(.12, .20, .070), cscale=4.), None)
    keylight(.85 * k, tgt)
    for x in (-1.9, 1.9):
        K.light("POINT", (x, 3.5, 2.7), 26 * k, (1, .66, .28), .14).visible_glossy = False


def s_leaves(S, T):
    """The open sea at noon, from below: hundreds of glass leaves drift through the slanting light like autumn that falls upwards; one turns, and the leaf has two eyes and looks at us."""
    S0.under(1.25, tgt=(0, 3.5, 1.4))
    LV = [S0.Leaf(1., name="lv%d" % i, eyes=i < 8) for i in range(22)]
    g = np.random.default_rng(4).random((22, 6))
    MT = S0.Motes(140)
    RY = [ball(K.beam_mat("e_ry%d" % i, (1, .84, .42), .22), None, (-2.6 + 1.7 * i, 7.5, 2.4), (.34, .05, 5.2), (0, .38, 0)) for i in range(4)]
    MD = W.Dots(420, (.86, .92, .60), .35, "e_far")
    h = np.random.default_rng(5).random((420, 4))

    def anim(t, lt, u):
        MT.set(t)
        for i, r_ in enumerate(RY):
            r_.location.x = -2.6 + 1.7 * i + .25 * math.sin(.5 * t + i)
        f = (h[:, 0] + .035 * t) % 1
        MD.set(np.stack([-7 + 14 * h[:, 1] + .3 * np.sin(t + 9 * h[:, 2]), 7 + 7 * h[:, 2], -2.5 + 8 * f], 1), .010 + .022 * h[:, 3])
        for i, l_ in enumerate(LV):
            a = g[i]
            f = (a[0] + .05 * t * (.6 + a[1])) % 1
            if i == 0:
                k = ease(seg(u, .35, .75))
                l_.set((lerp(1.6, .18, k), lerp(3.6, 1.55, k), lerp(.9, 1.32, k) + .03 * math.sin(2 * t)), t, 0, (.15 * math.sin(1.4 * t), .12 * math.sin(1.1 * t), lerp(1.2, .35, k)), 1.05, look=(-.2, .1), blink=lt - 2.6, wide=.8)
                continue
            y = 2.4 + 5.5 * a[2]
            l_.set((-3.6 + 7.2 * a[3] + .25 * math.sin(.8 * t + 6 * a[4]), y, -1.6 + 5.8 * f), t + 6 * a[4], 0, (1.2 * math.sin(.7 * t + 9 * a[4]), .9 * math.sin(.5 * t + 6 * a[5]), 6.28 * a[5] + .3 * t), .55 + .6 * a[1], blink=(t + 5 * a[4]) % 3)
        dolly(u, (-.65, -.85, .85), (.25, -.55, 1.30), (.10, 3.4, 1.75), (.10, 3.0, 1.40), 23, (.10, -.05))
        return {}
    return anim


def s_nose(S, T):
    """Burghi holds a glass leaf up between two claws; right through it we see Ziad, and because the leaf bends the light like a lens, his nose is as large as a pear; he feels for it, startled."""
    _museum(1., tgt=(0, 2.6, 1.4))
    b, z = S0.burghi(), S0.ziad()
    l_ = Leaf(1.)
    l_.B.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .12
    NS = K.empty("nos", (0, 0, 0))
    sk = K.pbr("e_nsk", (.20, .095, .045), .5, sss=.2, coat=.15)
    ball(sk, NS, (0, 0, .055), (.040, .045, .085))
    ball(sk, NS, (0, -.025, -.03), (.052, .055, .048))
    for s in (-1, 1):
        ball(sk, NS, (s * .045, -.008, -.035), (.030, .034, .028))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .30))
        z.location = (.42, 3.0, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.20, -.48, 1.28 + .1 * seg(u, .72, .85), -.1, .4), ease(seg(u, .62, .82)), yaw=-.10, pitch=.02, brows=.9 * seg(u, .5, .6), tilt=.05 * math.sin(2 * t), blink=lt - 1.0)
        bu(T, t, lt, b, -.62, 2.10, .35, z=.12, look=(.6, .35), wide=.8, brow=.7, tilt=-.08, arms=(.6, lerp(.7, 1.62, k)), blink=lt - .7)
        lp = (lerp(-.1, .36, k), 1.98, lerp(1.05, 1.53, k) + .01 * math.sin(4 * t))
        l_.set(lp, .3 * t, 0, (0, .15 * math.sin(1.3 * t), 0), .92, look=(-.3, .1), blink=lt - 1.6, amp=.5)
        on = k > .97
        NS.hide_render = not on
        for o in NS.children:
            o.hide_render = not on
        bpy.context.view_layer.update()
        NS.location = (.40, 2.42, 1.555)
        NS.scale = (1.0 + .10 * math.sin(3 * t),) * 3
        dolly(u, (.25, -.10, 1.35), (-.10, .15, 1.50), (.05, 2.5, 1.38), (.12, 2.5, 1.50), 27, (.03, -.04))
        return {}
    return anim


def s_drawer(S, T):
    """The keeper of the museum opens drawer after drawer; into one with a velvet bed he lays the glass leaf, ties a label to her tail, stamps it: a family of her own; the drawer shuts, only two eyes still shine."""
    _museum(1., gap=((8, 1), (9, 1)))
    f = Z.folk("expert1", (-.85, 3.7, 0), .35, 1.15)
    S0.specs(f)
    DR = K.empty("drw", (0, 0, 0))
    hb(S0.WALN(0), DR, (0, -.33, 0), (.48, .025, .235), bevel=.012)
    hb(S0.WALN(1), DR, (0, 0, -.20), (.46, .33, .015), bevel=.004)
    for s in (-1, 1):
        hb(S0.WALN(1), DR, (s * .455, 0, -.06), (.014, .33, .15), bevel=.004)
    for s in (-1, 1):
        ball(O.BRASS(), DR, (s * .22, -.375, -.05), .030)
    hb(mat("e_vel", (.09, .20, .085), .98, bump=.5, bscale=50), DR, (0, 0, -.15), (.43, .31, .045), bevel=.03)
    LB = K.empty("lbl", (0, 0, 0))
    hb(S0.PAPER(0), LB, (0, 0, 0), (.12, .004, .07), bevel=.001)
    for i in range(3):
        hb(S0.INK(), LB, (-.01, -.006, .03 - .026 * i), (.085 - .02 * i, .001, .004), bevel=0)
    RS = ring(TOM(), LB, (.06, -.008, -.025), .028, .005, (PI / 2, 0, 0))
    SR = K.tube("lbs", [(0, 0, 0)] * 6, .004, S0.CREAM(), None)
    ST = K.empty("stm", (0, 0, 0))
    V.lathe("stm", [(0, 0), (.055, 0), (.055, .025), (.022, .04), (.018, .10), (.034, .13), (0, .155)], S0.WALN(0), ST, n=40)
    l_ = Leaf(1.)
    b, e = S0.burghi(), Eel(r=.07)

    def anim(t, lt, u):
        cl = ease(seg(u, .80, .96))
        DR.location = (.25, lerp(4.05, 4.70, cl), .83)
        p = DR.location
        dn = ease(seg(u, .05, .28))
        lp = Vector((-.35, 3.05, 1.65)).lerp(Vector((p.x, p.y, p.z - .02)), dn)
        l_.set(tuple(lp), t, 0, (lerp(0, -1.15, dn), 0, 0), .78, look=(-.1, .5), wide=.9, blink=lt - 1.4, amp=.4)
        q = ease(seg(u, .30, .42))
        LB.location, LB.rotation_euler = Vector((-.6, 3.0, 1.5)).lerp(Vector((p.x - .36, p.y - .42, p.z + .02)), q), (0, .12 * math.sin(3 * t), 0)
        A.pts(SR, [tuple(Vector((p.x - .28, p.y, p.z)).lerp(LB.location + Vector((0, 0, .07)), j / 5) - Vector((0, 0, .06 * math.sin(PI * j / 5)))) for j in range(6)])
        SR.hide_render = q < 1
        st = seg(u, .50, .60)
        dd = math.sin(PI * st)
        ST.location = (LB.location.x + .06, LB.location.y - .06 - .28 * (1 - dd), LB.location.z - .02 + .15 * (1 - dd))
        ST.rotation_euler = (-PI / 2 * dd, 0, 0)
        ST.scale = (1,) * 3 if .42 < u < .72 else (.001,) * 3
        RS.hide_render = st < .5
        f.pose(t, look=(.6, -.1), yaw=.35, brow=-.2, wide=.2, lean=.08, a=(.56, -.46, .74 + .4 * (1 - dn)), b=(.10, -.60, .80 + .06 * dd), blink=lt - .8)
        bu(T, t, lt, b, 1.65, 2.75, -.60, z=0, look=(-.6, .1), wide=.7, brow=.9, tilt=.08, arms=(1.2, .7), blink=lt - 1.1)
        e.put(S0.even([(-1.85, 2.3, 1.15 + .02 * math.sin(3 * t)), (-1.88, 2.4, .85), (-1.95, 2.5, .40), (-1.7, 2.5, .09), (-1.3, 2.35, .08), (-1.6, 2.15, .08), (-2.0, 2.2, .08)]), t, look=(.8, .2), wide=1.0, yaw=.7, blink=lt - 1.9, brow=.8)
        dolly(u, (.70, -.25, 1.85), (.15, .75, 2.05), (.0, 3.6, 1.05), (.15, 3.8, .95), 23, (.04, -.03))
        return {}
    return anim


def s_tree(S, T):
    """A bare tree in the wind on a hill; Burghi on a ladder ties the glass leaf to a twig with a red thread; it hangs, turns, blinks; the thread slips; he catches it with his cap."""
    P.air("daw40" if "daw40" in A.SKY else "mud41", .85, (0, 3, 1.4))
    a, c = np.meshgrid(np.linspace(-30, 30, 90), np.linspace(-4, 50, 90))
    K.mesh("trf", np.stack([a, c, -.035 * (a * a + (c - 3.2) ** 2) * np.exp(-((a * a + (c - 3.2) ** 2) / 300)) * .8], -1).reshape(-1, 3), OK.grid(90, 90), K.pbr("e_trh", (.30, .23, .070), .95, bump=.8, bscale=14, col2=(.42, .27, .075), cscale=1.), None)
    r = random.Random(6)
    bk = K.pbr("e_brk", (.17, .10, .045), .95, bump=1., bscale=12, col2=(.10, .06, .03), cscale=4)

    def limb(p, d, L_, r_, k):
        q = [p]
        for i in range(6):
            d = (d + Vector((r.uniform(-.25, .25), r.uniform(-.2, .2), r.uniform(-.02, .20)))).normalized()
            q.append(q[-1] + d * L_ / 6)
        K.tube("lmb", [tuple(v) for v in q], r_, bk, None, [1, .92, .82, .72, .62, .5, .4])
        if k:
            for i in range(3):
                s = r.randrange(2, 7)
                limb(q[s], (d + Vector((r.uniform(-1.2, 1.2), r.uniform(-.7, .7), r.uniform(-.1, .5)))).normalized(), L_ * .62, r_ * .5, k - 1)
    limb(Vector((.55, 3.6, -.1)), Vector((-.05, 0, 1)), 2.3, .17, 3)
    limb(Vector((.55, 3.55, 1.1)), Vector((-1, -.25, .42)), 1.6, .08, 1)
    TW = Vector((-.62, 2.95, 2.02))
    K.tube("twg", [(.40, 3.45, 1.55), (-.05, 3.2, 1.88), (-.40, 3.0, 2.02), tuple(TW)], .030, bk, None, [1.6, 1, .7, .4])
    LD = O.ladder((-1.42, 2.75, 0)) if False else None
    for s in (-1, 1):
        cyl(S0.WALN(0), None, (-1.38 + s * .20, 2.95, .55), .026, 1.3, (-.12, 0, 0))
    for i in range(4):
        cyl(S0.WALN(0), None, (-1.38, 2.99 - .034 * i, .16 + .28 * i), .020, .42, (0, PI / 2, 0))
    b, z = S0.burghi(hat=False), S0.ziad()
    CP = S0.cap(None, (0, 0, 0), 1., (.34, .17, .050))
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP
    l_ = Leaf(1.)
    TH = K.tube("thr", [(0, 0, 0)] * 6, .006, TOM(), None)
    LV = [ball(U.SAFF() if i % 2 else mat("e_dlf", (.50, .19, .045), .7), None, (0, 0, 0), (.055, .006, .034)) for i in range(18)]
    g = np.random.default_rng(3).random((18, 4))
    del LD
    keylight(.9, (0, 3, 1.3))

    def anim(t, lt, u):
        for o, q in zip(LV, g):
            f = (q[0] + .28 * t * (.6 + .6 * q[1])) % 1
            o.location = (4 - 8 * f, 2 + 4 * q[2], .3 + 2.4 * q[3] + .35 * math.sin(7 * f + 9 * q[1]))
            o.rotation_euler = (8 * f + 5 * q[1], 6 * f, 3 * t)
        sw = .22 * math.sin(2.4 * t)
        fl = seg(u, .70, .86)
        top = TW + Vector((0, -.02, -.02))
        lp = top + Vector((.40 * math.sin(sw), 0, -.34 * math.cos(sw)))
        cp = Vector((-.62, 2.42, 1.02))
        if fl > 0:
            lp = lp.lerp(cp + Vector((0, 0, .10)), fl) + Vector((.22 * math.sin(9 * fl) * (1 - fl), 0, 0))
        l_.set(tuple(lp), t, 0, (0, PI / 2 + sw + 1.4 * fl, .5 * math.sin(1.7 * t)), .62, look=(.2, -.2), wide=.7 + .5 * (fl > 0), blink=lt - 1.1, amp=.5)
        A.pts(TH, [tuple(top.lerp(lp + Vector((-.26 * math.sin(sw), 0, .26)) if not fl else top + Vector((.05, 0, -.28 - .2 * fl)), j / 5)) for j in range(6)])
        k = seg(u, .66, .76)
        bu(T, t, lt, b, -1.38, 2.62, .60, z=.52, look=(.7, .4 - .7 * k), wide=.7 + .5 * k, brow=.9, tilt=-.06, arms=(.7, lerp(1.70 + .06 * math.sin(9 * t), 1.0, k)), blink=lt - .9)
        q = ease(k)
        CPE.location = tuple(Vector((-1.38, 2.66, 2.0)).lerp(cp + Vector((-.10, .0, -.08)), q))
        CPE.rotation_euler = (0, 2.9 * q, 0)
        z.location = (1.72, 2.9, -.05)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.48, -.40, 1.24 + .3 * k, -.4, .3), ease(seg(u, .1, .3)), yaw=-.55, pitch=-.08, brows=.8, blink=lt - .7)
        dolly(u, (.75, -1.05, 1.05), (-.45, -.75, 1.40), (-.10, 3.0, 1.35), (-.25, 3.0, 1.42), 22, (.05, -.05))
        return {}
    return anim


def _italian(loc, rot=0., s=1.1):
    f = Z.folk("clerk1", loc, rot, s)
    S0.coat(f, (.30, .13, .050))
    S0.specs(f)
    for o in f.H.children:
        if o.name.startswith("vs"):
            o.hide_render = True
    return f


def _tank(loc=(0, 3, .8), w=1.0, h=.72, d=.34):
    E = K.empty("tnk", loc)
    g = K.pbr("e_jar", (.78, .86, .62), .04, coat=1., alpha=.10)
    for y in (-d, d):
        hb(g, E, (0, y, h / 2), (w, .008, h / 2), bevel=0)
    for x in (-w, w):
        hb(g, E, (x, 0, h / 2), (.008, d, h / 2), bevel=0)
    hb(K.pbr("e_twt", (.16, .40, .25), .05, alpha=.16, coat=1.), E, (0, 0, h * .45), (w * .985, d * .97, h * .44), bevel=0)
    for z_ in (0, h):
        for y in (-d, d):
            hb(O.BRASS(), E, (0, y, z_), (w + .03, .022, .022), bevel=.006)
        for x in (-w, w):
            hb(O.BRASS(), E, (x, 0, z_), (.022, d + .02, .022), bevel=.006)
    for x in (-w, w):
        for y in (-d, d):
            hb(O.BRASS(), E, (x, y, h / 2), (.022, .022, h / 2), bevel=.006)
    r = random.Random(2)
    for i in range(130):
        ball(S0.STONE(i % 3), E, (r.uniform(-.95, .95) * w, r.uniform(-.9, .9) * d, .03), (r.uniform(.02, .045),) * 3)
    for i in range(7):
        x, y = r.uniform(-.85, .85) * w, r.uniform(.2, .8) * d
        K.tube("twd", [(x + .03 * math.sin(2 * q + i), y, .03 + .11 * q) for q in range(5)], .010, mat("e_wd0", (.66, .42, .050), .6), E, [1, 1, .8, .6, .3])
    return E


def s_tank(S, T):
    """A room in Sicily by night: a tank on the table lit from within; the scientist sits before it, chin on his hands, does not blink; the window behind him turns from moon to sun to moon, a spider spins a thread from his ear to the lamp."""
    P.air("rom41", .28, (0, 3, 1.1))
    U.planks(-2, 6, 5., 0)
    hb(mat("e_sic", (.46, .27, .10), .9, bump=.4, bscale=7), None, (0, 4.9, 2.), (5, .08, 2.))
    WN = glow("e_wns", (1, .70, .30), .9)
    hb(WN, None, (1.7, 4.80, 1.9), (.60, .02, .75))
    for a in ((.64, .05, .04, 0, 1.15), (.64, .05, .04, 0, 2.65), (.04, .05, .75, -.62, 1.9), (.04, .05, .75, .62, 1.9), (.02, .05, .75, 0, 1.9)):
        hb(S0.WALN(1), None, (1.7 + a[3], 4.77, a[4]), a[:3], bevel=.004)
    OB = [ball(glow("e_ob%d" % i, c, k), None, (0, 4.795, 0), (.13, .012, .13)) for i, (c, k) in enumerate((((1, .52, .12), 3.), ((1, .84, .52), 1.6)))]
    hb(S0.WALN(0), None, (-.25, 3.0, .74), (1.5, .50, .04), bevel=.012)
    for x in (-1.6, 1.1):
        hb(S0.WALN(1), None, (x, 3.0, .35), (.06, .40, .35))
    _tank((-.70, 3.0, .79), .78, .62, .30)
    K.light("AREA", (-.70, 3.0, 2.0), 60, (1, .82, .46), .7, (-.7, 3., 1.)).visible_glossy = False
    K.light("AREA", (.2, .8, 2.0), 40, (1, .76, .44), 1.4, (.2, 3., 1.1)).visible_glossy = False
    l_ = Leaf(1.)
    f = _italian((.72, 3.62, .0), -.30, 1.12)
    WB = K.tube("wbb", [(0, 0, 0)] * 8, .0035, S0.CREAM(), None)
    SPD = K.empty("spd", (0, 0, 0))
    ball(S0.INK(), SPD, (0, 0, 0), (.026, .022, .030))
    for s in (-1, 1):
        for i in range(4):
            K.tube("spl", [(0, 0, 0), (s * .035, -.01, .03 - .012 * i), (s * .055, -.02, -.01 - .016 * i)], .004, S0.INK(), SPD)
    GR.lampdesk(None, (1.05, 3.05, .785), .8)
    MG = S0.jar(None, (.30, 2.72, .785), .06, .13, lid=False, label=False)          # noqa: F841

    def anim(t, lt, u):
        a = 2.4 * lt
        for i, o in enumerate(OB):
            c = a + PI * i
            o.location = (1.7 - .46 * math.cos(c), 4.795, 1.55 + .72 * math.sin(c))
            o.hide_render = math.sin(c) < -.35
        d = .5 + .5 * math.sin(a)
        OK.ES(WN, .10 + .85 * d)
        l_.set((-.70 + .36 * math.cos(.7 * t), 2.98 + .08 * math.sin(.7 * t), 1.10 + .03 * math.sin(1.5 * t)), t, 0, (0, 0, .7 * t if False else .25 * math.sin(.7 * t)), .55, look=(.3, .1), blink=(lt - .8) % 2.4, wide=.5)
        f.pose(t, look=(-.6, -.25), lean=.22, brow=.2, wide=.7, a=(.16, -.44, .88), b=(-.16, -.44, .88), blink=9, nod=.10, tilt=.04 * math.sin(.8 * t))
        k = ease(seg(u, .25, .80))
        p, q = Vector((.98, 3.36, 1.46)), Vector((1.16, 3.05, 1.30))
        e_ = p.lerp(q, k)
        A.pts(WB, [tuple(p.lerp(e_, j / 7) - Vector((0, 0, .09 * k * math.sin(PI * j / 7)))) for j in range(8)])
        SPD.location = e_ + Vector((0, -.02, 0))
        SPD.rotation_euler.z = .3 * math.sin(12 * t)
        dolly(u, (-.85, -.35, 1.55), (.35, -.10, 1.40), (-.10, 3.2, 1.12), (.10, 3.2, 1.18), 24, (-.05, .05))
        return {}
    return anim


def s_change(S, T):
    """Close at the glass: the leaf draws itself together, gets narrow, round, long, a clear thread with a dark eye; behind the tank three faces grow large in the water: Burghi's, Ziad's, the lady's."""
    P.air("rom41", .30, (0, 3, 1.1))
    hb(mat("e_sic", (.46, .27, .10), .9, bump=.4, bscale=7), None, (0, 5.4, 2.), (6, .08, 2.))
    U.planks(-2, 6, 6., 0)
    hb(S0.WALN(0), None, (0, 2.6, .74), (2.4, .60, .04), bevel=.012)
    _tank((0, 2.35, .79), 1.15, .82, .30)
    K.light("AREA", (0, 2.3, 2.5), 80, (1, .84, .50), .9, (0, 2.4, 1.1)).visible_glossy = False
    K.light("AREA", (-1.2, .5, 1.9), 40, (1, .80, .5), 1.2, (0, 2.8, 1.2)).visible_glossy = False
    K.light("AREA", (1.5, 2.2, 2.1), 36, (.75, 1, .6), 1.0, (0, 3.1, 1.3)).visible_glossy = False
    l_ = Leaf(1.25)
    b, z, e = S0.burghi(), S0.ziad(), Eel(r=.085)
    MT = S0.Motes(26, 6, (.80, .95, .62), .35, ((-1.0, 1.0), (2.15, 2.55)), .007)

    def anim(t, lt, u):
        MT.set(t, .25, (.84, 1.50))
        k = ease(seg(u, .16, .82))
        wr = math.sin(PI * seg(u, .16, .82))
        l_.set((.02 + .10 * math.sin(.9 * t), 2.28, 1.20 + .03 * math.sin(2 * t)), t * (1 + .8 * k), k, (.05 * math.sin(7 * t) * wr, .10 * math.sin(1.3 * t), .12 * math.sin(1.1 * t)), 1. + .12 * math.sin(11 * t) * wr * .25, look=(-.2, .1), wide=1., blink=lt - 1.0, amp=.8 + 1.2 * k)
        bu(T, t, lt, b, -.62, 3.12, .18, z=.12, look=(.3, -.4), wide=.9 + .3 * wr, brow=.9, tilt=.05 * math.sin(2 * t), nod=.12, arms=(1.35, 1.35), blink=lt - .7)
        z.location = (.66, 3.05, -.24)
        zi(T, t, z, (.34, -.36, 1.12, .3, .2), (-.30, -.38, 1.10, -.3, .2), 1, yaw=-.18, pitch=.18, brows=.9, blink=lt - 1.5)
        e.put(S0.even([(.02, 2.78, 1.82 + .03 * math.sin(2 * t)), (.03, 3.00, 1.84), (.10, 3.4, 1.4), (.0, 3.5, .7), (-.2, 3.6, .3), (.2, 3.7, .2)]), t, look=(.0, -.7), wide=1., yaw=0, nod=.0, blink=lt - 1.9, brow=.9, open_=.7 * k)
        dolly(u, (-.40, .15, 1.30), (.30, .40, 1.26), (0, 2.6, 1.28), (.04, 2.6, 1.30), 28, (-.04, .04))
        return {}
    return anim


def s_meet(S, T):
    """She lays her head on the edge of the tank; the small clear thread comes up, nose to nose with her: the same mouth, the same question mark; hers large and olive, his small and clear."""
    P.air("rom41", .36, (0, 3, 1.1))
    hb(mat("e_sic", (.46, .27, .10), .9, bump=.4, bscale=7), None, (0, 5.4, 2.), (6, .08, 2.))
    U.planks(-2, 6, 6., 0)
    hb(S0.WALN(0), None, (0, 2.8, .54), (2.4, .70, .04), bevel=.012)
    _tank((.62, 2.85, .59), .85, .95, .34)
    K.light("AREA", (.4, 2.4, 2.9), 90, (1, .84, .50), .9, (.2, 2.8, 1.1)).visible_glossy = False
    K.light("AREA", (-1.6, .5, 1.9), 60, (1, .80, .5), 1.2, (0, 2.8, 1.2)).visible_glossy = False
    e = Eel(r=.080)
    s_ = Eel(r=.032, hat=False, n=50, name="gls")
    g = s_.m.node_tree.nodes["Principled BSDF"]
    for nd in s_.m.node_tree.nodes:
        if nd.type == "VALTORGB":
            nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (.62, .74, .40, 1), (.82, .86, .56, 1)
    g.inputs["Alpha"].default_value = .55
    f, z = _italian((1.95, 3.7, 0), -.5, 1.1), S0.ziad()
    MT = S0.Motes(22, 6, (.80, .95, .62), .35, ((-.1, 1.35), (2.6, 3.1)), .007)

    def anim(t, lt, u):
        MT.set(t, .25, (.64, 1.45))
        k = ease(seg(u, .08, .36))
        q1 = S0.mix(S0.sign("ask", (-.92, 2.62, .57), .9, wob=.005, t=t), S0.sign("ask", (-.88, 2.60, .57), .95, wob=.006, t=t), k)
        lean = np.linspace(1, 0, 90)[:, None] * np.array((.22 * k, 0, .02 * math.sin(3 * t)))
        e.put(q1 + lean, t, look=(.8, -.05), wide=.6, yaw=.85, blink=lt - 1.3, brow=.9, smile=1.4)
        q2 = S0.mix(S0.swim(t, (.45, 2.72, .95), .9, 50, .05, PI), S0.sign("ask", (.36, 2.72, .66), .66, 50, wob=.008, t=1.6 * t) * np.array((-1, 1, 1)) + np.array((.72, 0, 0)), k)
        s_.put(q2, t, look=(-.7, .0), wide=1.2, yaw=-.7, blink=lt - 1.9, brow=.9)
        f.pose(t, look=(-.6, .0), brow=.9, wide=.9, a=(.36, -.34, 1.20 + .05 * math.sin(6 * t)), b=(-.38, -.36, 1.22 + .05 * math.sin(6 * t)), blink=lt - .8)
        z.location = (-2.05, 3.75, 0)
        zi(T, t, z, (.46, -.34, 1.22, .3, .3), (-.30, -.19, .98, 1.05, .35), ease(seg(u, .08, .3)), yaw=.5, brows=.8, tilt=.06, blink=lt - 1.0)
        dolly(u, (.55, -.45, 1.45), (-.25, -.10, 1.25), (-.05, 2.8, 1.12), (-.12, 2.8, 1.16), 24, (.05, -.05))
        return {}
    return anim


def s_album(S, T):
    """The album of Burghi has a new page: a round frame with a glass leaf in a tiny bonnet; the lady turns red round the cheeks, winds herself into a knot, and hides her face behind her own tail."""
    _museum(1., tgt=(0, 2.8, 1.1))
    b, z = S0.burghi(), S0.ziad()
    e = Eel(r=.080)
    BL_ = [ball(mat("e_bls", (.70, .20, .045), .8), e.H, (s * .078, -.086, .000), (.024, .010, .018)) for s in (-1, 1)]
    FR = K.empty("frm", (0, 0, 0))
    ring(GOLD(), FR, (0, 0, 0), .30, .035, (PI / 2, 0, 0))
    for i in range(16):
        a = 2 * PI * i / 16
        ball(GOLD(), FR, (.335 * math.cos(a), 0, .335 * math.sin(a)), .028)
    cyl(mat("e_bkd", (.075, .17, .095), .9), FR, (0, .02, 0), .29, .012, (PI / 2, 0, 0), 60)
    l_ = Leaf(1.)
    BN = K.empty("bnt", (0, 0, 0))
    V.lathe("bnt", [(0, .045), (.022, .040), (.030, .008), (.055, .0), (.055, .004), (.030, .012)], mat("e_st", (.72, .48, .13), .85, bump=.7, bscale=60), BN, n=40)
    ring(TOM(), BN, (0, 0, .012), .031, .005)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25))
        FR.location, FR.rotation_euler = (-.22, 2.22, lerp(.9, 1.30, k) + .015 * math.sin(3 * t)), (.05, .05 * math.sin(2 * t), .12)
        p = FR.location
        l_.set((p.x + .01, p.y - .05, p.z), t, 0, (0, .10, .12), .46, look=(-.2, .1), wide=.8, blink=lt - 1.0, amp=.25)
        BN.location, BN.rotation_euler = (p.x + .225, p.y - .06, p.z - .02 + .045), (0, .25, 0)
        bu(T, t, lt, b, -.95, 2.50, .30, z=.05, look=(.6, .05), wide=.8, brow=1., tilt=.10 * math.sin(2.4 * t), arms=(1.0, 1.25), blink=lt - .7)
        h = ease(seg(u, .40, .66))
        a = S0.even([(.85, 2.45, 1.32), (.88, 2.55, 1.02), (.95, 2.62, .60), (.80, 2.6, .20), (1.10, 2.5, .08), (1.45, 2.6, .08), (1.30, 2.85, .08), (.9, 2.8, .08)])
        c = S0.even([(.85, 2.50, 1.12), (.92, 2.62, .92), (1.05, 2.70, .60), (.78, 2.62, .36), (.66, 2.5, .70), (1.10, 2.45, .82), (1.16, 2.40, 1.02), (.93, 2.30, 1.16 + .02 * math.sin(6 * t))])
        e.put(S0.mix(a, c, h), t, look=(-.7 + .9 * h, .1 - .5 * h), wide=.6 - .4 * h, lids=.35 * h, yaw=-.45 + .4 * h, tilt=.18 * h, blink=lt - 1.2, brow=1., smile=1.6)
        for o in BL_:
            o.scale = (.024 * (.3 + 1.0 * h), .010, .018 * (.3 + 1.0 * h))
        z.location = (2.0, 3.3, 0)
        zi(T, t, z, (.28, -.40, 1.16, .2, .2), (-.22, -.42, 1.18, -.2, .2), ease(seg(u, .2, .4)), yaw=-.45, brows=.8, tilt=.14, blink=lt - 1.5)
        dolly(u, (-.65, -.30, 1.20), (.40, -.35, 1.30), (-.05, 2.6, 1.10), (.15, 2.6, 1.12), 25, (-.04, .05))
        return {}
    return anim


def s_globe(S, T):
    """A globe as high as a man in the dark museum; Ziad gives it a push, all the seas run past; the lady winds round it like its own meridian; Burghi with a net jumps at it and slides off."""
    _museum(.8, tgt=(0, 3.4, 1.4))
    G_ = G.earth((.15, 3.5, 1.45), .92)
    GE = G_[0] if isinstance(G_, (tuple, list)) else G_
    V.lathe("gst", [(0, 0), (.42, 0), (.40, .07), (.12, .12), (.08, .30), (.14, .36), (0, .40)], S0.WALN(1), None, n=60).location = (.15, 3.5, 0)
    ring(O.BRASS(), None, (.15, 3.5, 1.45), 1.04, .022, (PI / 2, 0, .5))
    e, b, z = Eel(r=.062), S0.burghi(), S0.ziad()

    def anim(t, lt, u):
        a0 = 3.2 * lt - 1.2 * lt * lt * .25
        GE.rotation_euler = (.25, 0, a0)
        s = np.linspace(0, 1, 90)
        th = -.55 + .5 * math.sin(.8 * t) - 5.6 * s
        zz = .52 - 1.05 * s + .05 * np.sin(9 * s - 4 * t)
        r_ = np.sqrt(np.maximum(.02, 1.02 ** 2 - zz ** 2))
        X_ = np.stack([.15 + r_ * np.sin(th + .9), 3.5 - r_ * np.cos(th + .9), 1.45 + zz], 1)
        X_[:10] += np.array((-.02, -.16, .10)) * (1 - np.arange(10) / 10)[:, None]
        e.put(X_, t, look=(.1, -.3), wide=.7, yaw=.1, blink=lt - 1.1, brow=.6)
        z.location = (1.85, 2.85, 0)
        ps = seg(u, .05, .18)
        zi(T, t, z, (.36, -.34, 1.06, .3, .2), (-.52 - .10 * math.sin(PI * ps), -.10, 1.30, -.4, .2) if ps < 1 else (-.44, -.40, 1.16 + .04 * math.sin(4 * t), -.3, .3), 1, yaw=-.55, brows=.5, tilt=.05, blink=lt - .8)
        j = (lt / 1.5) % 1
        h = math.sin(PI * min(1, j / .6)) if j < .6 else 0
        bu(T, t, lt, b, -1.55 + .22 * h, 2.75, .75, z=.55 * h, look=(.7, .2), wide=.9, brow=-.3, tilt=-.12 * h, arms=(.9 + .5 * h, 1.2 + .5 * h), blink=lt - 1.4)
        dolly(u, (-.75, -.95, 1.15), (.45, -.70, 1.55), (.0, 3.3, 1.25), (.10, 3.3, 1.35), 22, (-.05, .05))
        return {}
    return anim
