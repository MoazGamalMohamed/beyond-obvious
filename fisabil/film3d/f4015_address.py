"""FILM 40, scene 15: no address.

Lines: 0 B one question is left! for whom is this parcel? | 1 Z there is no address on it! it is for whoever finds it! | 2 B no address?! and when will anyone find it?! | 3 Z after forty thousand years... he passes near another star! | 4 B forty thousand years?! all right... I will wait! | 5 Z one day he will fall silent for ever... and go on walking. and our greeting with him. | 6 B goodbye, postman! | 7 Z follow us. in the next film a fish like a rope... scientists searched for its cradle for two thousand years! | 8 B two thousand years?! did they look under the bed?!"""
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
    import post as S0
    from post import TOM, Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "NASA"), (3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_stamp)), dict(t0=w(1) - .3, f=live(s_label)), dict(t0=w(2) - .3, f=live(s_days)), dict(t0=w(3) - .3, f=live(s_star)),
            dict(t0=w(4) - .3, f=live(s_wait)), dict(t0=w(5) - .3, f=live(s_walk)), dict(t0=w(6) - .3, f=live(s_shutter)), dict(t0=w(7) - .3, f=live(s_eel)),
            dict(t0=w(8) - .3, f=live(s_bed))]


def s_stamp(S, T):
    """Burghi with a hand stamp as large as his head stamps the parcel, the counter, the bell, a letter that flies past, his own forehead... and stops: the stamp has nowhere to say where to."""
    st, LS = S0.office(1.15, seed=161)
    keylight(1.1, (0, 2.3, 1.2))
    C_, bl = S0.counter((0, 2.0, 0), 2.4)
    pr = S0.parcel(None, (.10, 1.92, .87), 1.2)
    b = S0.burghi()
    SP = K.empty("stp", (0, 0, 0))
    V.lathe("stp", [(0, 0), (.115, 0), (.115, .05), (.05, .09), (.040, .18), (.065, .24), (.06, .30), (0, .32)], S0.WALN(1), SP, n=50)
    cyl(S0.TOM(), SP, (0, 0, -.008), .112, .018)
    MK_ = []
    for i, (p, ro) in enumerate((((.10, 1.72, 1.232), (0, 0, 0)), ((-.62, 1.84, .874), (0, 0, 0)), ((.72, 1.86, .874), (0, 0, 0)))):
        e = K.empty("mrk", p)
        e.rotation_euler = ro
        for r_ in (.088, .066):
            ring(S0.TOM(), e, (0, 0, .002), r_, .005)
        for k_ in range(3):
            hb(S0.TOM(), e, (0, -.025 + .025 * k_, .002), (.040 - .01 * abs(k_ - 1), .004, .001), bevel=0)
        MK_.append(e)
    HM = K.empty("hmk", (0, 0, 0))
    for r_ in (.075, .056):
        ring(S0.TOM(), HM, (0, 0, 0), r_, .006, (PI / 2, 0, 0))
    HT = [.10, .25, .40, .58]
    PS = [Vector((-.62, 1.84, .885)), Vector((.10, 1.76, 1.245)), Vector((.72, 1.86, .885)), Vector((-.02, 2.10, 1.62))]

    def anim(t, lt, u):
        st(t)
        i = sum(u > h for h in HT)
        j = min(i, 3)
        a = PS[max(0, j - 1)] if j else Vector((-.45, 2.0, 1.45))
        c = PS[j]
        f = seg(u, HT[j - 1] if j else 0, HT[j])
        p = a.lerp(c, ease(f)) + Vector((0, 0, .45 * math.sin(PI * f)))
        if u > HT[3]:
            f = ease(seg(u, .62, .74))
            p = PS[3].lerp(Vector((.52, 1.95, 1.30)), f)
        SP.location = p
        SP.rotation_euler = (1.35 * (ease(seg(u, .48, .56)) - ease(seg(u, .63, .74))), .25 * math.sin(PI * seg(u, 0, 1) * 6) * .4, 0)
        ht = sum(math.exp(-((u - h) / .012) ** 2) for h in HT[:3])
        bl_ = math.exp(-((u - HT[3] - .01) / .02) ** 2)
        sd = p.x
        bu(T, t, lt, b, -.05 + .12 * sd * (u < .6), 2.52 + .05 * bl_, .25 * sd * (u < .5), z=.30 - .04 * ht, look=(sd * .9, -.6) if u < .5 else (.0, .9) if u < .74 else (.1, -.6), wide=.7 + .5 * (u > .58), brow=.6 + .3 * (u > .58), tilt=.12 * sd * (u < .5) + .10 * (u > .74), nod=.06 * ht - .10 * bl_, arms=(1.35, 1.7 - .4 * ht), blink=9)
        for k_, (e, h) in enumerate(zip(MK_, (HT[1], HT[0], HT[2]))):
            for o in O.under(e):
                o.hide_render = u < h
        HM.location = (-.05, 2.52 - .268, 1.60 + .0)
        HM.rotation_euler = (-.30, .15, 0)
        for o in O.under(HM):
            o.hide_render = u < HT[3]
        dolly(u, (.70, -.55, 1.45), (-.40, -.65, 1.50), (.02, 2.2, 1.12), (.02, 2.2, 1.22), 24, (.06, -.05))
        return {}
    return anim


def s_label(S, T):
    """The parcel turns in the light of a lamp; where the address should be there is a small window: in it stars, deeper and deeper; the camera goes in through it."""
    st = S0.night(1700, 162)
    keylight(1.5, (0, 3.0, 1.2))
    E = K.empty("pbx", (0, 3.0, 1.2))
    wm = S0.PAPER(1)
    w, h, d = .62, .44, .40
    a, c = .30, .17
    for p, q in (((0, -d, (h + c) / 2), (w, .012, (h - c) / 2)), ((0, -d, -(h + c) / 2), (w, .012, (h - c) / 2)), (((w + a) / 2, -d, 0), ((w - a) / 2, .012, c)), ((-(w + a) / 2, -d, 0), ((w - a) / 2, .012, c)), ((w, 0, 0), (.012, d, h)), ((-w, 0, 0), (.012, d, h)), ((0, 0, h), (w, d, .012)), ((0, 0, -h), (w, d, .012))):
        hb(wm, E, p, q, bevel=.004)
    for p, q in (((0, -d - .014, c), (a + .012, .006, .012)), ((0, -d - .014, -c), (a + .012, .006, .012)), ((a, -d - .014, 0), (.012, .006, c)), ((-a, -d - .014, 0), (.012, .006, c))):
        hb(S0.TOM(), E, p, q, bevel=.003)
    ST_ = mat("s_str", (.62, .46, .20), .9)
    K.tube("prs", [(-.45, -d - .02, -h - .02), (-.45, -d - .02, h + .02), (-.45, d + .02, h + .02)], .014, ST_, E)
    K.tube("prs", [(-w - .02, -d - .02, .31), (w + .02, -d - .02, .31), (w + .02, d + .02, .31)], .014, ST_, E)
    cyl(S0.TOM(), E, (-.45, -d - .03, .31), .062, .022, (PI / 2, 0, 0), 40, .006)
    g = np.random.default_rng(6)
    IN = W.Dots(500, (1, .84, .56), 2.2, "s_ins")
    q = g.random((500, 4))
    K.mesh("bck", [(-w, d - .02, -h), (w, d - .02, -h), (w, d - .02, h), (-w, d - .02, h)], [(0, 1, 2, 3)], mat("s_ibk", (.004, .018, .016), .9), E)
    GX = K.tube("gal", [((.02 + .030 * k_) * math.cos(.42 * k_) * .55, .22, (.02 + .030 * k_) * math.sin(.42 * k_) * .30) for k_ in range(18)], .012, glow("s_gal", (1, .60, .22), 1.6), E, list(np.linspace(1.8, .3, 18)))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .0, .45))
        E.rotation_euler = (.04 * math.sin(2 * t) * (1 - k), .05 * math.sin(1.7 * t) * (1 - k), lerp(-1.1, 0, k))
        P_ = np.stack([-.58 + 1.16 * q[:, 0], -.30 + .62 * ((q[:, 1] - .05 * t) % 1), -.41 + .82 * q[:, 2]], 1)
        m = np.array(E.matrix_basis)
        IN.set((m[:3, :3] @ P_.T).T + m[:3, 3], .0035 * (.4 + q[:, 3]) * (.6 + .4 * np.sin(4 * t + 30 * q[:, 0])))
        GX.rotation_euler.y = .3 * t
        z_ = ease(seg(u, .42, 1.))
        dolly(u, (lerp(-.75, 0, z_), lerp(-.6, 1.75, z_), 1.45 - .25 * z_), (lerp(-.75, 0, z_), lerp(-.6, 1.75, z_), 1.45 - .25 * z_), (0, 3, 1.2), (0, 3, 1.2), 27, (-.05, .05))
        return {}
    return anim


def s_days(S, T):
    """A wall calendar loses its days: first one, then ten, then a storm of leaves; Burghi tries to catch them, paste them on again, is blown away with them at last."""
    st, LS = S0.office(1.15, seed=163)
    keylight(1.1, (0, 2.5, 1.2))
    CL = K.empty("cal", (.72, 3.02, 1.62))
    hb(S0.TOM(), CL, (0, 0, .50), (.46, .05, .11), bevel=.015)
    hb(S0.CREAM(), CL, (0, 0, 0), (.43, .035, .42), bevel=.005)
    for s in (-1, 1):
        ring(O.BRASS(), CL, (s * .25, -.03, .58), .05, .012, (0, PI / 2, 0))
    for i in range(3):
        for j in range(4):
            ball(S0.INK() if (i + j) % 4 else S0.TOM(), CL, (-.27 + .18 * j, -.040, .18 - .18 * i), (.040, .006, .040))
    n = 130
    LV = [hb(S0.PAPER(i % 3), None, (0, 0, -9), (.15, .003, .15), bevel=0) for i in range(n)]
    for i, o in enumerate(LV):
        ball(S0.INK() if i % 5 else S0.TOM(), o, (0, -.005, .0), (.05, .004, .05))
    g = np.random.default_rng(7).random((n, 5))
    b = S0.burghi()

    def anim(t, lt, u):
        st(t)
        D = lt / max(u, 1e-4) if u > 0 else 3.
        for i, o in enumerate(LV):
            t0 = D * (.04 + .80 * (i / n) ** .42)
            f = lt - t0
            if f <= 0 or f > 1.9:
                o.location = (0, 0, -9)
                continue
            w_ = .8 + 1.1 * g[i, 0]
            o.location = (.72 - 1.9 * f * w_ + .35 * math.sin(4 * f + i), 2.95 - 1.25 * f * g[i, 1] * 1.6, 1.62 + .9 * (g[i, 2] - .4) * f + .25 * math.sin(5 * f + 2 * i) - .10 * f * f)
            o.rotation_euler = (3 * f * g[i, 3] * 2, 2 * f, 5 * f * (g[i, 4] - .3))
        bw = ease(seg(u, .72, 1.))
        x = -.40 - 1.5 * bw
        rn = math.sin(9 * t)
        bu(T, t, lt, b, x + .08 * rn * (1 - bw), 2.35, .35 * rn * (1 - bw) + 3 * bw, z=.14 + .10 * abs(rn) * (1 - bw) + .9 * bw, look=(.7, .5), wide=1.1, brow=.95, tilt=.12 * rn - .6 * bw, arms=(2.1 + .6 * rn, 2.1 - .6 * rn), blink=lt - 1.0)
        dolly(u, (-.75, -1.05, 1.15), (.35, -1.35, 1.50), (.08, 2.6, 1.28), (-.10, 2.6, 1.32), 22, (-.07, .06))
        return {}
    return anim


def s_star(S, T):
    """Very far, very late: a small red sun with a green moon-like world; the old postman, bicycle rusty, dish patched, cobweb between his arms, eyes shut, rolls past; from the little world a light answers: blink, blink."""
    st = S0.night(1700, 164, look="drk40")
    SN = ball(glow("s_rsn", (1, .16, .012), 1.3), None, (3.0, 15, 3.0), 1.25)
    ha = [K.prim("uv_sphere", "hlo", glow("s_hr%d" % i, (1, .26, .03), .4), None, loc=(3.0, 15, 3.0), segments=80, ring_count=40, radius=(1.4, 1.65)[i]) for i in range(0)]
    K.light("SUN", (0, 0, 0), 3.0, (1, .56, .24), .02, (-.30, -.62 + .2, -.30))
    K.light("AREA", (3.2, 7.5, 3.4), 260, (1, .50, .18), 1.6, (-.3, 3.4, 1.0))
    keylight(.85, (0, 3.4, 1.2))
    PW = K.empty("plw", (-1.9, 9.5, .35))
    ball(mat("s_plw", (.10, .30, .13), .7, bump=.5, bscale=5, col2=(.050, .20, .19), cscale=1.6), PW, (0, 0, 0), .62)
    bk = ball(glow("s_bkn", (1, .84, .46), 6.), PW, (.28, -.54, .16), .030)
    bl = K.light("POINT", (-1.62, 8.8, .5), 1, (1, .84, .46), .05)
    v = Postman(True, old=1.)
    WB = mat("s_web", (.55, .52, .42), .8)
    for i in range(5):
        a = .15 + .28 * i
        K.tube("web", [(.30, -.02, 1.20), (.30 + .62 * math.cos(a) * .9, .0, 1.20 + .40 * math.sin(a) - .1)], .003, WB, v.E)
    for j in range(4):
        K.tube("web", [(.30 + (.14 + .13 * j) * math.cos(.15 + .28 * i) * .95, -.005, 1.20 + (.14 + .13 * j) * .70 * math.sin(.15 + .28 * i) - .1 * (.14 + .13 * j) / .55) for i in range(5)], .0025, WB, v.E)

    def anim(t, lt, u):
        st(t)
        PW.rotation_euler.z = .06 * t
        x = lerp(-1.15, .85, u)
        v.E.location, v.E.rotation_euler = (x, 3.5, .10 + .05 * math.sin(1.1 * t)), (.02 * math.sin(.9 * t), .08 * math.sin(.8 * t), .10)
        v.pose(t, go=1.6 * x, look=(0, 0), wide=0, lids=1., brow=0, blink=9, smile=.8, dish=(.06, .10), k=.02)
        on = u > .55 and (math.sin(2 * PI * 1.6 * lt) > .1)
        OK.ES(bk.data.materials[0], 7. * on)
        bl.data.energy = 26 * on
        dolly(u, (-.65, -1.6, .85), (.55, -1.35, 1.40), (.05, 4.5, 1.45), (.05, 4.5, 1.40), 30, (-.05, .05))
        return {}
    return anim


def s_wait(S, T):
    """Burghi on a chair; an hourglass taller than he beside him; time runs: a beard grows out of his chin down over the floor, a plant grows round him, a bird... a letter builds a nest on his cap; he does not blink."""
    st, LS = S0.office(1.15, seed=165, window=(-1.2, 1.4))
    keylight(1.2, (0, 2.4, 1.1))
    b = S0.burghi()
    for x in (-.30, .30):
        for y in (2.35, 2.85):
            cyl(S0.WALN(1), None, (x - .25, y, .19), .024, .38)
    hb(S0.WALN(1), None, (-.25, 2.6, .39), (.36, .30, .025), bevel=.01)
    HG = K.empty("hgl", (.88, 2.7, 0))
    for z_ in (.05, 1.55):
        cyl(S0.WALN(1), HG, (0, 0, z_), .36, .09, bevel=.015)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        cyl(S0.WALN(2), HG, (.30 * math.cos(a), .30 * math.sin(a), .80), .020, 1.45)
    gl_ = mat("s_hgg", (.80, .88, .70), .04, coat=1.)
    G_ = V.lathe("hgg", [(.02, .10), (.24, .14), (.27, .34), (.20, .58), (.03, .79), (.03, .81), (.20, 1.02), (.27, 1.26), (.24, 1.46), (.02, 1.50)], gl_, HG, n=80)
    frost.thin(G_)
    sd = mat("s_snd", (.80, .50, .10), .8, bump=.5, bscale=40)
    TP_ = K.mesh("sdt", [(0, 0, 0)] * (40 * 8), OK.grid(40, 8), sd, HG)
    BT_ = K.mesh("sdb", [(0, 0, 0)] * (40 * 8), OK.grid(40, 8), sd, HG)
    JT = cyl(sd, HG, (0, 0, .50), .006, .60)
    BRD = [K.tube("brd", [(0, 0, 0)] * 26, .017, mat("s_bun", (.62, .58, .46), .8, bump=.8, bscale=20), None, [.9] + [1] * 23 + [.6, .2]) for _ in range(26)]
    r = np.random.default_rng(3).random((26, 4))
    VI = K.tube("vin", [(0, 0, 0)] * 60, .014, mat("s_vin", (.10, .24, .05), .7), None)
    LF_ = [K.mesh("vlf", [(0, 0, 0), (.05, -.01, .05), (.12, 0, 0), (.05, -.01, -.05)], [(0, 1, 2, 3)], mat("s_leaf", (.10, .30, .06), .7), None) for _ in range(22)]
    NS = ring(S0.WALN(2), None, (0, 0, 0), .15, .035)
    N2 = ring(S0.LEATHER(), None, (0, 0, 0), .14, .030)
    L_ = Letters(1, 3, .75)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .08, .92))
        bu(T, t, lt, b, -.25, 2.58, .10, z=.40, look=(.05, 0), wide=.7, brow=.4, tilt=.015 * math.sin(2 * t), arms=(.9, .9), blink=9)
        for TPz, base, lv, up in ((TP_, .81, 1 - k, True), (BT_, .11, k, False)):
            P_ = []
            for j in range(8):
                q = j / 7
                for i in range(40):
                    a = 2 * PI * i / 39
                    if up:
                        h_ = base + .50 * lv
                        z_ = lerp(h_ - .10 * (1 - q), h_, q) if q < 1 else h_
                        r_ = min(.255, .03 + .235 * ((z_ - base) / .45) ** .7 if z_ > base else .03) * q
                        z_ = h_ - .09 * (1 - q) * min(1, lv * 3)
                    else:
                        r_ = .235 * q * min(1, .25 + lv)
                        z_ = base + (.05 + .36 * lv) * (1 - .75 * q)
                    P_.append((r_ * math.cos(a), r_ * math.sin(a), z_))
            A.put(TPz, P_)
        JT.hide_render = k > .97
        for i, o in enumerate(BRD):
            L__ = (.06 + 2.3 * k) * (.75 + .35 * r[i, 0])
            x0 = -.25 + (r[i, 1] - .5) * .30
            P_ = []
            for j in range(26):
                s = L__ * j / 25
                dr = 1.02                                       # from the chin down to the floor, then forward
                if s < dr:
                    P_.append((x0 + (x0 + .25) * .5 * s + .02 * math.sin(6 * s + i), 2.33 - .12 * math.sin(PI * min(1, s / dr)) - .06 * r[i, 2], 1.16 - s))
                else:
                    f = s - dr
                    P_.append((x0 + (x0 + .25) * .5 * dr + .9 * (r[i, 3] - .5) * f + .05 * math.sin(7 * f + i), 2.27 - .75 * f, .05 + .05 * r[i, 2] + .02 * math.sin(9 * f + i)))
            A.pts(o, P_)
        q0 = ease(seg(u, .20, .95))
        VP = []
        for j in range(60):
            f = q0 * j / 59
            a = 1.4 + 11 * f
            r_ = .40 - .06 * f
            VP.append(Vector((-.25 + r_ * math.cos(a), 2.60 + r_ * .95 * math.sin(a), .02 + 1.02 * f)))
        A.pts(VI, VP)
        for i, o in enumerate(LF_):
            j = int(3 + 56 * i / 22)
            o.location = VP[j]
            o.rotation_euler = (.4 * math.sin(i), .8 * math.sin(2.1 * i), 1.4 + 11 * q0 * j / 59)
            s = min(1, max(0, (q0 * 22 - i) / 3 + .3)) if q0 > .02 else 0
            o.scale = (max(.001, s),) * 3
        n_ = u > .45
        for o, z_ in ((NS, 1.93), (N2, 1.96)):
            o.location = (-.25, 2.58, z_)
            o.scale = (.15 * 0 + 1,) * 3
            o.hide_render = u < .40
        fl = ease(seg(u, .36, .52))
        L_.set(t if fl < 1 else .35 + .02 * math.sin(3 * t), lambda i, tt: Vector((1.9, 2.4, 2.9)).lerp(Vector((-.25, 2.52, 2.03)), ease(seg(u + (tt - t) * .2, .30, .52))), 1.)
        dolly(u, (.75, -1.0, 1.15), (-.45, -1.25, 1.35), (.12, 2.5, 1.02), (.15, 2.4, 1.0), 22, (.06, -.05))
        return {}
    return anim


def s_walk(S, T):
    """The quiet picture of the film: his lamp gets weak, flickers, goes out; the eyes close; for a breath nothing... then the wheels still turn; in the bag the gold disc glows softly, and its light travels with him into the dark."""
    st = S0.night(2000, 166, look="drk40")
    K.light("SUN", (0, 0, 0), 1.5, (1, .80, .52), .01, (.55, .62, -.30))
    KL = K.light("AREA", (-1.4, .9, 2.6), 60, (1, .82, .54), 1.2, (0, 3.6, 1.1))
    v = Postman(True)
    lp = K.light("POINT", (0, 0, 0), 5, (1, .72, .34), .03)
    D_ = S0.disc(v.E, (-.36, -.345, .90), .125, (PI / 2 - .10, 0, 0))
    gd = K.light("POINT", (0, 0, 0), 1, (1, .70, .26), .05)
    RG = [ring(glow("s_gdr%d" % i, (1, .66, .22), .5), None, (0, 0, 0), 1, .005, (PI / 2, 0, 0)) for i in range(4)]

    def anim(t, lt, u):
        st(t)
        fk = 1 - ease(seg(u, .10, .40)) if u < .40 else 0
        fk *= 1 if u < .15 else (.45 + .55 * (math.sin(31 * t) > -.2))
        c = ease(seg(u, .28, .42))
        gw = ease(seg(u, .46, .66))
        go = seg(u, .0, 1.)
        x, y = lerp(-.35, 1.35, go ** 1.5), lerp(3.2, 8.2, go ** 2.2)
        v.E.location, v.E.rotation_euler = (x, y, .05 + .03 * math.sin(1.4 * t) + .35 * go ** 2), (0, .02 * math.sin(1.4 * t), .30 * go)
        v.pose(t, go=6 * go ** 1.5 + .6 * t, look=(.4 * (1 - c), .1), wide=.4 * (1 - c), lids=c, brow=.2, blink=9, smile=1., k=.03 + fk)
        m = v.E.matrix_basis
        lp.location, lp.data.energy = m @ Vector((1.18, -.14, 1.28)), 5 * fk
        KL.data.energy = lerp(60, 26, c)
        D_.rotation_euler.y = 0
        p = m @ Vector((-.36, -.48, .92))
        gd.location, gd.data.energy = p, 7 * gw * (1 + .12 * math.sin(2 * t))
        for i, o in enumerate(RG):
            f = (i / 4 + .22 * t) % 1
            o.location = m @ Vector((-.36, -.36, .90))
            o.scale = (.13 + .75 * f,) * 3
            o.hide_render = gw < .3
            OK.ES(o.data.materials[0], .55 * gw * (1 - f) ** 1.6)
        dolly(u, (-.55, -.35, 1.05), (.25, -1.15, 1.35), (.0, 3.4, 1.10), (.35, 5.0, 1.22), 36, (-.04, .03))
        return {}
    return anim


def s_shutter(S, T):
    """The post office from outside: lamps go out one after the other, the wooden shutter rolls down; Burghi waves a letter from under it, lower, lower, lies on the counter, and a claw still waves through the gap."""
    st = S0.night(1500, 167)
    S0.sunlight((-.5, .66, -.42), 1.6)
    keylight(1.05, (0, 2.4, 1.3))
    U.planks(1.2, 4.6, 3., 0)
    WD = mat("s_kwd", (.055, .19, .090), .5, coat=.4)
    for s in (-1, 1):
        hb(WD, None, (s * 1.45, 2.75, 1.25), (.25, .50, 1.25), bevel=.02)
        hb(GOLD(), None, (s * 1.45, 2.24, 1.25), (.05, .01, .9), bevel=.004)
    hb(WD, None, (0, 2.75, .44), (1.25, .50, .44), bevel=.01)
    hb(S0.WALN(1), None, (0, 2.45, .91), (1.32, .36, .035), bevel=.012)
    hb(WD, None, (0, 2.75, 2.62), (1.80, .56, .20), bevel=.03)
    V.lathe("rof", [(2.15, 0), (2.2, .05), (1.5, .30), (.45, .48), (0, .52)], S0.TOM(), None, n=90, sy=.42).location = (0, 2.75, 2.80)
    LT_ = S0.letter(None, (0, 2.17, 2.62), 1.3, 1)
    g_ = S0.pigeonholes(2.4, 1.6, .30, seed=5)
    g_.location = (0, 3.20, .92)
    LP = [K.light("POINT", (x, 2.75, 2.15), 26, (1, .74, .40), .08) for x in (-.7, .7)]
    BLB = [ball(glow("s_kb%d" % i, (1, .78, .42), 5.), None, (x, 2.8, 2.26), .045) for i, x in enumerate((-.7, .7))]
    SL = [hb(S0.WALN(2 if i % 2 else 1), None, (0, 2.36, 0), (1.21, .018, .052), bevel=.008) for i in range(15)]
    b = S0.burghi()
    HD = S0.letter(None, (0, 0, 0), .6, 0)

    def anim(t, lt, u):
        st(t)
        k = seg(u, .06, .84)
        z0 = lerp(2.42, 1.14, k)                                 # lower edge
        for i, o in enumerate(SL):
            z_ = z0 + .055 + .108 * i
            o.location.z = z_ if z_ < 2.50 else -9
        for i, (l_, o) in enumerate(zip(LP, BLB)):
            on = u < .35 + .22 * i
            l_.data.energy = 26 * on
            OK.ES(o.data.materials[0], 5. * on + .02)
        dn = ease(seg(u, .30, .78))
        wv = math.sin(9 * t)
        bu(T, t, lt, b, -.05 - .1 * dn, 2.82, .10, z=lerp(.86, .16, dn), look=(.1, .3 * dn), wide=.8, brow=.8, tilt=.08 * math.sin(4.5 * t) + .20 * dn, arms=(2.4 + .25 * wv, 1.2), blink=lt - 1.3)
        HD.location = (-.44 + .10 * wv, 2.16, lerp(1.78, 1.06, dn))
        HD.rotation_euler = (0, .35 * wv, 0)
        dolly(u, (.70, -1.15, 1.35), (-.45, -1.75, 1.75), (0, 2.6, 1.55), (0, 2.6, 1.62), 21, (.05, -.04))
        return {}
    return anim


def s_eel(S, T):
    """Next film: a sea of gold weed over green depth; out of it glides a fish like a rope, long, longer, it ties itself into a knot, opens it, looks at us; far below hangs an empty cradle and swings."""
    P.air("arc40", .15)
    import sea5 as Z5
    K.mesh("bck", [(-16, 14, -9), (16, 14, -9), (16, 14, 12), (-16, 14, 12)], [(0, 1, 2, 3)], glow("s_deep", (.030, .20, .13), .55), None)
    K.light("AREA", (0, 3, 6), 620, (1, .84, .46), 4., (0, 4.5, 0)).visible_glossy = False
    K.light("AREA", (-3, .4, .6), 110, (.60, 1, .70), 2., (0, 4., 1.2)).visible_glossy = False
    keylight(.8, (.2, 3.4, 1.2))
    g = np.random.default_rng(19)
    WD = [mat("s_sg%d" % i, c, .6, coat=.4, sss=.1) for i, c in enumerate(((.66, .42, .050), (.50, .34, .040), (.78, .54, .09)))]
    TF = []
    for i in range(34):
        x, y, l_ = g.uniform(-4.2, 4.2), g.uniform(3.6, 8.), g.uniform(.5, 1.5)
        o = K.tube("sgw", [(0, 0, 0)] * 9, .022, WD[i % 3], None, [1, 1, .9, .9, .8, .7, .6, .5, .3])
        BB = []
        for j in range(9):
            q = ball(WD[(i + j) % 3], None, (0, 0, 0), (.040, .040, .050) if j % 2 else (.14, .012, .045))
            BB.append((q, (j + 1) / 10, g.uniform(-.10, .10)))
        TF.append((o, BB, x, y, l_, g.uniform(0, 6)))
    n = 90
    BD = K.tube("eel", [(0, 0, 0)] * n, .105, mat("s_eel", (.17, .20, .050), .25, coat=1., bump=.15, bscale=16, col2=(.36, .30, .07), cscale=3), None, [.62, .86, .98] + [1] * 40 + list(np.linspace(1, .10, n - 43)))
    FN = K.mesh("eef", [(0, 0, 0)] * (2 * n), OK.grid(2, n), mat("s_eef", (.62, .44, .08), .5, sss=.2), None)
    HD = K.empty("eeh", (0, 0, 0))
    ey = Z5.eyes(HD, .050, .062, -.105, .035)
    MO = K.tube("eem", [(-.050, -.150, -.035), (0, -.165, -.045), (.050, -.150, -.035)], .007, S0.INK(), HD)
    CR = K.empty("crd", (1.6, 7.0, -.35))
    wn = S0.WALN(1)
    V.lathe("crd", [(0, 0), (.30, .03), (.42, .22), (.44, .24), (.40, .22), (.28, .06), (0, .04)], wn, CR, n=60, sy=.62)
    for s in (-1, 1):
        K.tube("crr", [(s * .30, .30 * math.sin(a), .10 - .22 * math.cos(a) + .06) for a in np.linspace(-.9, .9, 12)], .022, wn, CR)
        K.tube("crp", [(s * .40, 0, .20), (s * .30, 0, 1.5), (s * .1, 0, 4.0)], .008, S0.CREAM(), CR)
    ball(S0.CREAM(), CR, (-.10, 0, .20), (.15, .14, .05))
    BL = W.Dots(120, (.62, .90, .66), .45, "s_ebb")
    q_ = g.random((120, 4))

    def sp(s, t, kn):
        """s = distance behind the head."""
        a = Vector((1.05 - .95 * s + .0, 3.45 + .9 * s * .5, 1.15 + .26 * math.sin(2.3 * s - 3.1 * t) + .10 * s))
        w_ = math.exp(-((s - 1.35) / .52) ** 2) * kn
        th = 2 * PI * (s - .75) / 1.2
        c = Vector((-.15 + .40 * math.sin(th), 3.95 + .20 * math.cos(1.5 * th), 1.35 + .40 * math.cos(th)))
        return a.lerp(c, min(1, 1.15 * w_))

    def anim(t, lt, u):
        for o, BB, x, y, l_, ph in TF:
            sw = .12 * math.sin(1.3 * t + ph)
            P_ = [Vector((x + sw * (j / 8) ** 1.5 + .05 * math.sin(4 * j / 8 + ph), y, 2.75 - l_ * j / 8)) for j in range(9)]
            A.pts(o, P_)
            for q, f, dx in BB:
                p = P_[min(8, int(f * 8))]
                q.location = p + Vector((dx, -.03, 0))
                q.rotation_euler = (0, .5 * math.sin(9 * f + ph) + sw, 0)
        k = ease(seg(u, .0, .22))
        kn = ease(seg(u, .28, .44)) * (1 - ease(seg(u, .60, .74)))
        off = Vector((lerp(-5.2, 0, k), 0, 0))
        P_ = [sp(4.6 * i / (n - 1), t, kn) + off for i in range(n)]
        A.pts(BD, P_)
        F_ = []
        for i, p in enumerate(P_):
            d = (P_[max(0, i - 1)] - P_[min(n - 1, i + 1)]).normalized()
            up = Vector((0, 0, 1)) - d * d.z
            up.normalize()
            h_ = .0 if i < 16 else .10 * min(1, (i - 16) / 12) * (1 + .15 * math.sin(.9 * i - 9 * t))
            F_ += [tuple(p + up * .05), tuple(p + up * (.09 * (1 - .75 * i / n) + h_))]
        A.put(FN, F_)
        lk = ease(seg(u, .76, .86))
        HD.location = P_[0] + Vector((.04, -.01, .01))
        HD.rotation_euler = (0, 0, lerp(1.0, .12, lk))
        Z5.look(ey, .0, .0, .050, lt - (4.9 if u < .9 else 99), .5 + .4 * lk)
        CR.rotation_euler = (.35 * math.sin(1.6 * t), 0, .35)
        f = (q_[:, 0] + .13 * t) % 1
        BL.set(np.stack([-4 + 8 * q_[:, 1] + .08 * np.sin(5 * t + 9 * q_[:, 2]), 3 + 5 * q_[:, 2], -1.4 + 4.4 * f], 1), .010 + .016 * q_[:, 3])
        dolly(u, (-1.0, -1.05, .85), (.60, -.95, 1.35), (-.10, 4, 1.15), (.35, 4, 1.25), 21, (-.08, .06))
        return {}
    return anim


def s_bed(S, T):
    """Under the bed: Burghi's lamp shines on slippers, a ball, dust mice; he finds nothing, calls it; above him, on the pillow, the rope fish lies wound up with a night light, looks down at him and lays a fin on its mouth."""
    P.air("ktc40", .35)
    U.planks(-2, 6, 5., 0)
    hb(mat("s_gwl", (.34, .23, .09), .9, bump=.2, bscale=5), None, (0, 4.6, 1.8), (5, .05, 1.9), bevel=0)
    for i in range(-6, 7):
        hb(mat("s_gws", (.42, .29, .11), .9), None, (.72 * i, 4.54, 1.8), (.16, .01, 1.9), bevel=0)
    import sea5 as Z5
    keylight(.95, (0, 2.7, 1.2))
    BDZ = 1.02
    hb(S0.WALN(1), None, (0, 3.3, BDZ), (1.5, .80, .06), bevel=.02)
    for s in (-1, 1):
        hb(S0.WALN(1), None, (s * 1.52, 3.3, .90), (.06, .84, .90 if s < 0 else .62), bevel=.03)
        ball(GOLD(), None, (s * 1.52, 2.52, 1.86 if s < 0 else 1.58), .075)
    hb(S0.CREAM(), None, (0, 3.3, BDZ + .14), (1.42, .76, .10), bevel=.06)
    n = 40
    BK = K.mesh("blk", [(0, 0, 0)] * (n * n), OK.grid(n, n), mat("s_pwx", (.62, .16, .040), .95, bump=.7, bscale=30), None)
    PC = [mat("s_pw%d" % i, c, .95, bump=.7, bscale=30) for i, c in enumerate(((.62, .16, .040), (.74, .46, .08), (.10, .28, .11), (.70, .58, .34), (.055, .25, .22), (.40, .22, .08)))]
    BK.data.materials.clear()
    for m in PC:
        BK.data.materials.append(m)
    for i, p in enumerate(BK.data.polygons):
        p.material_index = ((i % (n - 1)) * 6 // (n - 1) * 2 + (i // (n - 1)) * 5 // (n - 1) * 3) % 6
    A.put(BK, [(-.35 + 1.80 * i / (n - 1), lerp(4.05, 2.46, min(1, j / 27)) - .02 * math.sin(6 * i / (n - 1) * 3) * (j > 27), (BDZ + .27 + .02 * math.sin(.7 * i) * math.sin(.6 * j)) if j < 27 else BDZ + .24 - .30 * (j - 27) / 12) for j in range(n) for i in range(n)])
    ball(S0.CREAM(), None, (-1.0, 3.25, BDZ + .32), (.34, .42, .13))
    em = mat("s_eel", (.17, .20, .050), .25, coat=1., bump=.15, bscale=16, col2=(.36, .30, .07), cscale=3)
    N = 120
    EE = K.tube("eel", [(0, 0, 0)] * N, .085, em, None, [.65, .88, 1] + [1] * 77 + list(np.linspace(1, .12, 40)))
    HD = K.empty("eeh", (0, 0, 0))
    ey = Z5.eyes(HD, .044, .055, -.090, .030)
    K.tube("eem", [(-.040, -.125, -.030), (0, -.135, -.040), (.040, -.125, -.030)], .006, S0.INK(), HD)
    FN = K.mesh("fin", [(0, 0, 0), (.10, -.01, .06), (.17, 0, .0), (.09, -.01, -.05)], [(0, 1, 2, 3)], mat("s_eef", (.62, .44, .08), .5, sss=.2), None)
    b = S0.burghi()
    TC = K.empty("trc", (0, 0, 0))
    V.lathe("trc", [(0, -.16), (.035, -.16), (.035, .06), (.060, .12), (.060, .16), (0, .15)], O.BRASS(), TC, n=40)
    ball(glow("s_tcl", (1, .84, .52), 5.), TC, (0, 0, .15), (.05, .05, .015))
    sl = K.light("SPOT", (0, 0, 0), 160, (1, .80, .46), .04, (0, 3.5, .2))
    sl.data.spot_size = .9
    for s in (0, 1):
        ball(S0.TOM(), None, (-.95 + .24 * s, 2.72, .06), (.085, .17, .055))
        ball(S0.CREAM(), None, (-.95 + .24 * s, 2.64, .10), (.05, .06, .04))
    ball(U.SAFF(), None, (.95, 3.1, .15), .15)
    ring(S0.TOM(), None, (.95, 3.1, .15), .150, .012, (.4, .5, 0))
    DM = []
    for i, x in enumerate((.35, .62)):
        e = K.empty("dmo", (x, 3.0 + .2 * i, .09))
        ball(mat("s_dms", (.42, .36, .24), 1., bump=1., bscale=30), e, (0, 0, 0), (.12, .10, .09))
        for s in (-1, 1):
            ball(S0.CREAM(), e, (s * .035, -.095, .03), .022)
            ball(S0.INK(), e, (s * .035, -.115, .03), .010)
        DM.append(e)

    def anim(t, lt, u):
        dn = 1 - ease(seg(u, .55, .72))
        # he lies in front of the bed and looks under it; then his head comes up over its edge
        bu(T, t, lt, b, lerp(.10, .25, dn), 2.12, lerp(.0, .35, dn), z=.10 - .02 * dn, look=(.7 * math.sin(3.4 * t) * dn, -.7 * dn + .1), wide=.9, brow=.8, tilt=-.55 * dn, nod=.18 * dn, arms=(1.3, 1.9), blink=lt - 1.2)
        TC.location = (-.38, 1.95, .55)
        q = Vector((-.2 + .9 * math.sin(1.7 * t), 3.2, .05)) - Vector(TC.location)
        TC.rotation_mode = "QUATERNION"
        TC.rotation_quaternion = q.to_track_quat("Z", "Y")
        sl.location = Vector(TC.location) + q.normalized() * .2
        sl.rotation_mode = "QUATERNION"
        sl.rotation_quaternion = q.to_track_quat("-Z", "Y")
        P_ = []
        br = .012 * math.sin(2 * t)
        for i in range(N):
            f = i / (N - 1)
            if f < .22:
                g_ = f / .22
                hx = Vector((-.62, 2.72, BDZ + .70 + br))
                cx = Vector((-.62 + .02, 2.92, BDZ + .62))
                e0 = Vector((-1.0 + .30 * math.cos(.0), 3.22, BDZ + .52 + br))
                P_.append(S0._bez(hx, cx + Vector((.15, .1, .12)), e0, g_))
            else:
                g_ = (f - .22) / .78
                a = 2 * PI * 2.6 * g_
                r_ = .30 - .05 * g_
                P_.append((-1.0 + r_ * math.cos(a), 3.22 + r_ * 1.0 * math.sin(a), BDZ + .52 - .045 * 2.6 * g_ + br * (1 - g_)))
        A.pts(EE, P_)
        HD.location = Vector(P_[0]) + Vector((0, -.01, .01))
        HD.rotation_euler = (.35 - .30 * seg(u, .78, .86), 0, .35 - .35 * seg(u, .78, .86))
        Z5.look(ey, .3 * (u < .78), -.6 * (u < .78), .044, lt - (1.7 if u < .8 else 99), .5)
        k = ease(seg(u, .80, .88))
        FN.location = Vector(P_[0]) + Vector((lerp(.12, -.04, k), -.10, lerp(-.10, -.035, k)))
        FN.rotation_euler = (0, lerp(.6, -1.45, k), 0)
        for i, e in enumerate(DM):
            e.location.x = (.35, .62)[i] + .06 * math.sin(6 * t + i) * (u < .5)
            e.location.z = .09 + .03 * abs(math.sin(9 * t + i))
        dolly(u, (.65, -.95, .85), (-.40, -.70, 1.35), (0, 2.8, .80), (-.18, 2.8, 1.22), 23, (.06, -.05))
        return {}
    return anim
