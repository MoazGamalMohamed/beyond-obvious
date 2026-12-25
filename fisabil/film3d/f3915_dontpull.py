"""FILM 39, scene 15: do not pull.

Lines: 0 Z a whole lake... lost through a hole narrower than a window. | 1 B I learned the lesson! I do not pull a chain I do not know! | 2 Z and do not drill... before you look at the map twice! | 3 B Ziad... my line is heavy once again! | 4 Z do not pull! | 5 B I am not pulling! it is pulling me! | 6 Z follow us. in the next film, a postman who left about fifty years ago... and has not arrived yet! | 7 B fifty years?! where is my parcel?!"""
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
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_window)), dict(t0=w(1) - .3, f=live(s_lesson)), dict(t0=w(2) - .3, f=live(s_twice)), dict(t0=w(3) - .3, f=live(s_heavy)),
            dict(t0=w(4) - .3, f=live(s_dont)), dict(t0=w(5) - .3, f=live(s_pull)), dict(t0=w(6) - .3, f=live(s_post)), dict(t0=w(7) - .3, f=live(s_parcel))]


def pond(w=30, y=(0, 26), n=(150, 150), m=None, warp=1.5):
    X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, n[0]), y[0] + (y[1] - y[0]) * np.linspace(0, 1, n[1]) ** warp)
    o = K.mesh("pnd", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n[0], n[1]), m or Q.LAKE(), None)

    def hgt(x, y_, t):
        return .030 * np.sin(1.7 * x + 1.1 * t) + .026 * np.sin(2.3 * y_ - 1.4 * t + .8 * np.sin(x)) + .012 * np.sin(5 * x + 3 * y_ + 2 * t)

    def f(t, z=0.):
        A.put(o, np.stack([X, Y, z + hgt(X, Y, t)], -1).reshape(-1, 3))
    f.h = hgt
    return f


def s_window(S, T):
    """A little window frame hangs in the evening air, a pot with a flower on its sill; through it, in one thin stream, runs a whole lake with boats, trees and a duck, from a floating bowl of land into the dark below."""
    P.air("gol38", 1.15)
    L.key(1.15, (0, 3.2, 1.2))
    E = K.empty("isl", (.35, 4.2, 2.30))
    so = mat("g_pit", (.32, .185, .075), .92, bump=1., bscale=3.5, col2=(.19, .115, .048), cscale=.9)
    g = mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2)
    V.lathe("isl", [(.16, -.95), (.55, -.62), (1.1, -.34), (1.62, -.05), (1.66, .02)], so, E, n=130, wave=.05)
    V.lathe("isl", [(1.66, .02), (1.50, .10), (1.26, .06), (1.18, -.06), (.9, -.20), (.3, -.36), (.14, -.60)], g, E, n=130, wave=.02)
    n = 90
    R0 = np.linspace(.10, 1, 40)
    AA = 2 * PI * np.arange(n) / n
    wt = K.mesh("ilk", [(0, 0, 0)] * (n * 40), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(39) for i in range(n)], Q.LAKE(), E)
    fo = mat("g_foa", (.86, .82, .62), .7)
    SP = [K.tube("spi", [(0, 0, 0)] * 24, .012, fo, E, [.2, 1, 1, .6]) for _ in range(9)]
    for i in range(12):
        a = 2 * PI * i / 12 + .15
        if math.sin(a) > -.45:
            Q.tree((1.42 * math.cos(a), 1.42 * math.sin(a), .08), .42 + .07 * (i % 3), i, E, False)
    Q.villa((-1.05, .92, .08), .26, E)
    BT = [K.empty("ibt", (0, 0, 0), E) for _ in range(3)]
    for i, e in enumerate(BT):
        c = L.canoe(.20, i % 3, False)
        c.parent = e
    n2, m2 = 40, 60
    jt = K.mesh("ijt", [(0, 0, 0)] * (n2 * m2), [(j * n2 + i, j * n2 + (i + 1) % n2, (j + 1) * n2 + (i + 1) % n2, (j + 1) * n2 + i) for j in range(m2 - 1) for i in range(n2)], mat("g_jet2", (.10, .30, .16), .10, coat=1., col2=(.50, .56, .34), cscale=5, bump=.5, bscale=9), None)
    a2, w2 = np.meshgrid(2 * PI * np.arange(n2) / n2, np.linspace(0, 1, m2))
    WN = K.empty("wnd", (.35, 4.2, .92))
    wd = O.WOOD(1)
    for s in (-1, 1):
        box(wd, WN, (s * .36, 0, 0), (.09, .14, .82), bevel=.012)
        box(wd, WN, (0, 0, s * .38), (.82, .14, .09), bevel=.012)
        sh = box(mat("g_shu", (.12, .26, .070), .7), WN, (s * .62, -.16, 0), (.42, .035, .76), (0, 0, s * -.9), .008)
    pt = K.empty("fpt", (-.24, -.14, -.33), WN)
    V.lathe("fpt", [(0, 0), (.055, 0), (.075, .11), (.068, .115)], mat("g_pt", (.52, .20, .060), .8), pt, n=40)
    for i in range(3):
        a = 2.1 * i
        K.tube("fst", [(0, 0, .10), (.03 * math.cos(a), .03 * math.sin(a), .20), (.07 * math.cos(a), .05 * math.sin(a), .27)], .007, mat("g_stm", (.12, .24, .040), .8), pt)
        ball(mat("g_ptl", (.86, .52, .030), .7), pt, (.07 * math.cos(a), .05 * math.sin(a), .285), .032)
    z = Q.ziad((-1.45, 3.4, 0), .35)
    K.terrain("yrd", g, (30, 14), 90, lambda x, y: .05 * K.fbm(x, y, 1, 3) - 1.2 * math.exp(-((x - .35) ** 2 + (y + 1.8) ** 2) / .16)).location = (0, 6, 0)
    dr = W.Dots(120, (.80, .84, .58), .3, "g_dr")
    q = np.random.default_rng(4).random((120, 5))

    def anim(t, lt, u):
        lv = lerp(.0, -.17, ease(u))
        R1 = lerp(1.24, 1.0, ease(u))
        r, a = np.meshgrid(R0 * R1, AA, indexing="ij")
        zz = lv - .30 * np.exp(-((r - .10) / .16)) + .010 * np.sin(5 * a + 9 * r - 5 * t)
        A.put(wt, np.stack([r * np.cos(a), r * np.sin(a), zz], -1).reshape(-1, 3))
        for i, o in enumerate(SP):
            A.pts(o, [((.12 + (R1 - .16) * k) * math.cos(2.1 * k + 2 * PI * i / 9 + 1.6 * t), (.12 + (R1 - .16) * k) * math.sin(2.1 * k + 2 * PI * i / 9 + 1.6 * t), lv + .014 - .30 * math.exp(-(.02 + (R1 - .16) * k) / .16)) for k in np.linspace(0, 1, 24)])
        for i, e in enumerate(BT):
            f = (.30 * lt + i / 3) % 1
            rr = lerp(R1 * .85, .16, f)
            an = 2.1 * i + 2.2 * t * (1 + f)
            e.location, e.rotation_euler = (rr * math.cos(an), rr * math.sin(an), lv + .01 - .30 * math.exp(-(rr - .10) / .16)), (0, .5 * f, an + PI / 2)
        zt, zb = 1.42, -.9
        zc = zt + (zb - zt) * w2
        rr = (.13 + .02 * np.sin(3 * a2 + 5 * zc + 9 * t) + .012 * np.sin(5 * a2 - 9 * zc - 14 * t)) * (1 + .15 * w2)
        A.put(jt, np.stack([.35 + rr * np.cos(a2), 4.2 + rr * np.sin(a2), zc], -1).reshape(-1, 3))
        v = (q[:, 0] + 1.1 * t) % 1
        dr.set(np.column_stack([.35 + .5 * (q[:, 1] - .5) * (.4 + v), 4.05 - .2 * q[:, 2], 1.4 - 1.5 * v * v]), .020 * (.3 + q[:, 3]))
        E.rotation_euler = (.10 + .02 * math.sin(t), .02 * math.sin(1.3 * t), .12 * t)
        E.location.z = 2.30 + .03 * math.sin(1.4 * t)
        zi(T, t, z, (.50, -.36, 1.18 + .05 * math.sin(3 * t), .8, .2), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .5)), yaw=.45, pitch=-.12 * math.sin(1.5 * lt), brows=.5, blink=lt - 2.1)
        dolly(u, (-1.1, -1.7, 2.6), (.8, -1.35, 1.45), (-.05, 4.0, 1.65), (-.05, 4.0, 1.42), 28, (-.05, .05))
        return {}
    return anim


def s_lesson(S, T):
    """A school board at the lake: Burghi has drawn a chain and crossed it out in thick chalk strokes, solemnly lifts the claw to an oath; behind his back a chain with a ring comes slowly down from above, he slaps his own claw."""
    Q.lawn("hol39", 1.1)
    key(1.15, (0, 2.8, .9))
    b = Q.burghi()
    E = K.empty("brd", (.78, 3.75, 1.18))
    E.rotation_euler = (-.10, 0, -.12)
    box(O.WOOD(1), E, (0, .03, 0), (1.75, .06, 1.25), bevel=.015)
    box(mat("g_blb", (.045, .10, .055), .8, bump=.2, bscale=30), E, (0, -.005, 0), (1.62, .02, 1.12), bevel=0)
    for s in (-1, 1):
        K.tube("bst", [(s * .70, .10, .3), (s * .82, .15, -1.18)], .035, O.WOOD(0), E)
    ck = mat("g_chk", (.86, .82, .66), .95)
    for i in range(6):
        K.tube("chk", [(-.36 + .145 * i + .085 * math.cos(a), -.024, .16 - .055 * i + (.050 if i % 2 else .062) * math.sin(a)) for a in np.linspace(0, 2 * PI, 26)], .010, ck, E)
    K.tube("chk", [(.52 + .13 * math.cos(a), -.024, -.24 + .13 * math.sin(a)) for a in np.linspace(0, 2 * PI, 30)], .012, ck, E)
    X_ = [K.tube("chx", [(0, 0, 0)] * 12, .030, mat("g_chr2", (.84, .34, .050), .9), E) for _ in range(2)]
    p = Plug(1.)
    rg = K.empty("crg", (0, 0, 0))
    ring(O.BRASS(), rg, (0, 0, 0), .10, .018, (PI / 2, 0, 0))

    def anim(t, lt, u):
        for i, o in enumerate(X_):
            k = seg(u, .06 + .09 * i, .14 + .09 * i)
            s = 1 if i else -1
            A.pts(o, [(-s * .62 + s * 1.24 * k * j / 11, -.034, .42 - .84 * k * j / 11 + .01 * math.sin(3 * j)) for j in range(12)])
        dn = ease(seg(u, .36, .62))
        gr = ease(seg(u, .62, .70))
        sl = seg(u, .76, .80)
        bu(T, t, lt, b, -.62, 3.0, .15 - .25 * gr, z=.02, wide=.4 + .5 * gr, look=(lerp(.1, -.8, seg(u, .56, .64)) * (1 - sl), .3 * gr - .4 * sl), brow=lerp(-.7, .4, gr) - 1.2 * sl, nod=.08, tilt=.05, arms=(lerp(1.0, 2.35, gr) - 1.3 * sl, lerp(1.6, 2.75, seg(u, .24, .34)) - 1.5 * sl), blink=(lt - 1.0) % 1.9)
        c = Vector((-1.32, 2.86, lerp(2.9, 1.34, dn) - .03 * math.sin(3 * t)))
        rg.location, rg.rotation_euler = c, (0, .2 * math.sin(2.5 * t), 0)
        p.E.location = (0, 0, -9)
        p.hang((c.x, c.y, c.z + .10), (c.x + .05, c.y, c.z + 2.2), -.01)
        dolly(u, (-.9, -1.3, 1.2), (.55, -1.0, 1.4), (-.05, 3.2, 1.0), (-.12, 3.2, 1.05), 25, (.05, -.05))
        return {}
    return anim


def s_twice(S, T):
    """Ziad with the drill of a dentist's size in one hand, the map in the other: turns the map once, looks, turns it upside down, looks again; at his feet a mole with a helmet of its own peeps out and shakes its head."""
    Q.lawn("gol38", 1.15)
    key(1.2, (0, 2.8, 1.0))
    z = Q.ziad((-.25, 3.0, 0), .05)
    mp = Q.map_(None, (0, 0, 0), .92, .60)
    au = K.empty("aug", (0, 0, 0))
    K.tube("aug", [(.07 * math.cos(a), .07 * math.sin(a), .62 * a / 22 - .62) for a in np.linspace(0, 22, 90)], .018, IRON(), au)
    cyl(IRON(), au, (0, 0, -.18), .018, .95, n=20)
    cyl(O.WOOD(1), au, (0, 0, .30), .030, .46, (0, PI / 2, 0), 30, .006)
    import sea5 as Z5
    M_ = K.empty("mol", (.95, 2.45, 0))
    R.rock((.95, 2.45, -.05), (.34, .28, .17), 4, (.28, .165, .070), (.19, .115, .048))
    fu = mat("g_mol", (.13, .080, .040), .9, bump=.7, bscale=60)
    ball(fu, M_, (0, 0, .16), (.17, .16, .24))
    ball(fu, M_, (0, -.10, .26), (.10, .14, .085))
    ball(mat("g_mns", (.74, .34, .12), .4, coat=.6), M_, (0, -.245, .27), .032)
    ey = Z5.eyes(M_, .036, .055, -.115, .345)
    for s in (-1, 1):
        ball(mat("g_mns", (.74, .34, .12), .4, coat=.6), M_, (s * .15, -.12, .13), (.055, .06, .035))
    Q.lid(M_, (0, .0, .375), .62)

    def anim(t, lt, u):
        k = ease(seg(u, .42, .56))
        zi(T, t, z, (.20, -.42, .94, .7, .2), (-.46, -.30, .92, .3, .3), 1, yaw=.10, pitch=.18 - .10 * k, tilt=.28 * math.sin(PI * seg(u, .30, .60)) if u < .6 else 0, brows=-.4 + 1.1 * seg(u, .7, .8), blink=lt - 1.7)
        c = Vector((.14, 2.44, 1.00))
        mp.location = c
        mp.rotation_euler = (PI / 2 - .30, 0, PI * k + .04 * math.sin(3 * t))
        au.location, au.rotation_euler = (-.72, 2.68, .88), (0, .10 * math.sin(2 * t), 0)
        up = ease(seg(u, .30, .40))
        M_.location.z = lerp(-.55, .04, up)
        M_.rotation_euler.z = -.25 + .45 * math.sin(11 * t) * (u > .62)
        Z5.look(ey, -.6, .3, .036, (lt - 1.2) % 1.7, .4)
        dolly(u, (1.05, -1.1, 1.05), (-.45, -.75, 1.35), (.18, 2.8, .92), (.15, 2.8, .90), 25, (-.05, .05))
        return {}
    return anim


def boat(k=1., house=True, y=17.):
    Q.shore("hol39", 1.1 * k, y=y, house=house)
    L.key(1.15, (0, 2.9, .9))
    pd = pond()
    return pd, L.canoe(1.1, 1, False), Q.burghi()


def s_heavy(S, T):
    """Like the first minute of the film: Burghi in the canoe with the rod; but now the rod bends to a full circle, the canoe leans, the float is gone and rings of water run from the line; his voice is very small."""
    pd, c, b = boat()
    rd = Q.Rod()
    RG = [K.tube("rgl", [(math.cos(2 * PI * i / 60), math.sin(2 * PI * i / 60), 0) for i in range(61)], .018, mat("g_foa", (.86, .82, .62), .7), None) for _ in range(4)]

    def anim(t, lt, u):
        pd(t, 0)
        k = ease(seg(u, .10, .60))
        r = .02 * math.sin(1.7 * t)
        c.location, c.rotation_euler = (-.35, 3.0, .03 + r), (.02 * math.sin(2 * t), .11 * k + .015 * math.sin(9 * t) * k, .05)
        bu(T, t, lt, b, -.45, 3.0, .35, z=.13 + r, wide=.4 + .6 * k, look=(lerp(.6, -.4, seg(u, .62, .7)), -.4 + .4 * seg(u, .62, .7)), brow=-.9 * k, nod=.12, tilt=.10 * k, arms=(1.35, 1.50), shake=.5 * k, blink=(lt - 1.2) % 1.7)
        a = (Q.hand(b, 1, (0, -.04, .0)) + Q.hand(b, -1, (0, -.04, .0))) / 2
        rd.set(a, a + Vector((.85, -.10, .95)), .35 + .75 * k + .03 * math.sin(23 * t) * k, (1.25, 2.7, -.05), 0, (1.25, 2.7, lerp(.06, -.4, k)))
        for i, o in enumerate(RG):
            f = (.7 * lt + i / 4) % 1
            s = .08 + .9 * f
            o.location, o.scale = (1.25, 2.7, .055), (s, s, max(.02, (1 - f)) * k)
        dolly(u, (.85, -1.4, 1.3), (-.45, -1.05, 1.15), (.10, 3.0, .85), (.20, 3.0, .80), 25, (.04, -.06))
        return {}
    return anim


def s_dont(S, T):
    """Ziad comes over the jetty in a flying leap, hat behind him, arms wide, in slow motion, mouth open; ducks duck; the plank under him still bends."""
    Q.shore("hol39", 1.15, y=17.)
    L.key(1.2, (0, 2.9, 1.2))
    pd = pond()
    Q.pier((-2.6, 4.2, 0), 9, 1.3, .42)
    z = Q.ziad((0, 3.4, .6), .6, False)
    ht = K.empty("sht", (0, 0, 0))
    st = mat("g_stw2", (.74, .52, .17), .9, bump=1., bscale=45)
    V.lathe("sht", [(0, .19), (.10, .185), (.15, .15), (.165, .03), (.19, .01), (.40, -.02), (.40, -.035), (.16, 0), (.14, .14), (0, .175)], st, ht, n=80)
    V.lathe("sht", [(.169, .03), (.158, .085)], mat("g_bnd", (.46, .13, .030), .7), ht, n=60)
    DK = [O.duck(1.1) for _ in range(3)]
    q = U.spray(80, 5)

    def anim(t, lt, u):
        pd(t, 0)
        k = u ** .8
        x, zz = lerp(-2.1, .85, k), .45 + 1.0 * 4 * k * (1 - k) * .62
        z.location = (x, 3.3, zz)
        z.rotation_euler = (.0, .42, .55)
        zi(T, t, z, (.62, -.40, 1.55 + .05 * math.sin(14 * t), 1.0, .1), (-.60, -.38, 1.50 - .05 * math.sin(14 * t), 1.0, .1), 1, yaw=.15, pitch=-.12, lean=.10, brows=1., blink=9)
        ht.location = (x - .55 - .35 * k, 3.45, zz + 2.0 + .10 * math.sin(6 * t))
        ht.rotation_euler = (.3, -.6 - 1.2 * k, 2 * t)
        for i, o in enumerate(DK):
            d = seg(k, .25 + .18 * i, .40 + .18 * i) * (1 - seg(k, .60 + .18 * i, .80 + .18 * i))
            o.location, o.rotation_euler = (-.75 + .8 * i, 2.75, .05 - .20 * d + .02 * math.sin(3 * t + i)), (0, .9 * d, .3 * math.sin(t + i))
        dolly(u, (-1.0, -1.5, .75), (.9, -1.3, .95), (-.95, 3.3, 1.35), (.55, 3.3, 1.30), 28, (.07, -.05))
        return {}
    return anim


def s_pull(S, T):
    """Like a water-ski: the canoe races over the lake behind the line, bow up, two white wings of spray, Burghi flat in the air behind the rod like a flag; the shore flies past; Ziad runs on the bank, far behind."""
    P.air("hol39", 1.15)
    L.key(1.2, (0, 3.0, .9))
    pd = pond(34, (-3, 28), (150, 170), None, 1.3)
    SC = K.empty("scr", (0, 0, 0))
    g = mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2)
    o = K.terrain("bnk", g, (70, 7), 150, lambda a, b: .32 - .5 * math.exp(-max(0, b + 3.2) / .5) + .10 * K.fbm(a * .5, b * .5, 2, 3), SC)
    o.location = (0, 17.0, 0)
    for i in range(17):
        Q.tree((-30 + 3.7 * i, 15.4 + (i % 3) * .8, .28), 2.4 + .5 * (i % 3), i, SC)
    for i in range(3):
        Q.villa((-19 + 17 * i, 15.8, .30), 1., SC)
    c = L.canoe(1.1, 1, False)
    b = Q.burghi()
    rd = Q.Rod()
    WG = [W.Dots(260, (.84, .86, .62), .3, "g_wk%d" % i) for i in range(2)]
    q = np.random.default_rng(7).random((260, 5))
    fo = mat("g_foa", (.86, .82, .62), .7)
    ST = [K.tube("wst", [(0, 0, 0)] * 6, .022, fo, None, [.2, 1, 1, .2]) for _ in range(26)]

    def anim(t, lt, u):
        pd(6 * t, 0)
        SC.location.x = 9 - 6.5 * lt
        h = .07 * abs(math.sin(8 * t))
        c.location, c.rotation_euler = (.10, 3.0, .16 + h), (.05 * math.sin(7 * t), -.24 + .05 * math.sin(8 * t), .10)
        bu(T, t, lt, b, -.42, 3.0, .75, z=.40 + h, wide=1., look=(.6, .1), brow=-1., nod=-.12, tilt=-.62 + .06 * math.sin(11 * t), arms=(1.55, 1.7), shake=.8, blink=9)
        a = (Q.hand(b, 1, (0, -.04, .0)) + Q.hand(b, -1, (0, -.04, .0))) / 2
        rd.set(a, a + Vector((1.0, -.10, .50)), .28 + .03 * math.sin(30 * t), (3.2, 2.7, .0), 0, (3.0, 2.7, .05))
        for i, D in enumerate(WG):
            s = 2 * i - 1
            v = (q[:, 0] + 1.9 * t) % 1
            D.set(np.column_stack([.85 - 3.0 * v, 3.0 + s * (.30 + .9 * v * q[:, 1]), .05 + (1.7 * v - 1.9 * v * v) * (.4 + .9 * q[:, 2])]), .050 * (.25 + q[:, 3]) * (1 - .6 * v))
        for i, o_ in enumerate(ST):
            x = 5 - ((i * 1.31 + 8.5 * t) % 11)
            y = 1.0 + 7 * ((i * .618) % 1)
            A.pts(o_, [(x + .16 * j, y + .03 * math.sin(3 * j + i), .055) for j in range(6)])
        dolly(u, (-.9, -1.9, .95), (.7, -1.6, 1.15), (.25, 3.2, .92), (.30, 3.2, .92), 28, (-.09, .08))
        return {}
    return anim


def s_post(S, T):
    """Night above the lake: out of the stars, small and golden, comes a postman's bicycle... no, a probe with a white dish as a cap, a letter bag, a bell; it rings, looks at a map of the sky, scratches its dish, and pedals on past the Sun, the size of a lamp."""
    P.air("daw39", .30)
    st = O.stars(900, 5, 60., 1.)
    K.light("AREA", (-2.6, .4, 3.2), 330, (1, .82, .50), 2.2, (0, 3.2, 1.2)).visible_glossy = False
    K.light("AREA", (2.8, 2.0, 2.0), 150, (.62, 1, .70), 2.0, (0, 3.2, 1.0)).visible_glossy = False
    K.light("AREA", (1.2, 5.6, 2.6), 170, (1, .72, .36), 1.5, (0, 3.2, 1.2)).visible_glossy = False
    E = K.empty("vyg", (0, 0, 0))
    cr, br, bk = mat("g_cre", (.86, .78, .58), .5, coat=.4), O.BRASS(), RB()
    cyl(mat("g_vbd", (.80, .55, .12), .35, coat=.7, bump=.5, bscale=22), E, (0, 0, 1.12), .30, .22, n=10, bevel=.012)
    D = K.empty("vds", (0, -.02, 1.52), E)
    V.lathe("vds", [(0, -.10), (.20, -.075), (.40, .0), (.54, .10), (.545, .115), (.40, .02), (.20, -.055), (0, -.08)], cr, D, n=110)
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        K.tube("vds", [(.42 * math.cos(a), .42 * math.sin(a), .03), (.05 * math.cos(a), .05 * math.sin(a), .34)], .011, br, D)
    ball(br, D, (0, 0, .35), (.07, .07, .045))
    import sea5 as Z5
    ey = Z5.eyes(E, .092, .115, -.30, 1.16)
    K.tube("vmt", [(-.12, -.325, 1.035), (0, -.345, 1.005), (.12, -.325, 1.035)], .012, mat("g_ink", (.012, .040, .026), .5), E, [.4, 1, .4])
    K.tube("vbm", [(.30, 0, 1.12), (.66, .02, 1.16), (1.15, .02, 1.26)], .016, br, E)
    box(IRON(), E, (1.18, .02, 1.28), (.14, .12, .18), bevel=.015)
    K.tube("vb2", [(-.30, 0, 1.12), (-.62, .02, 1.02)], .018, br, E)
    for i in range(3):
        cyl(IRON(), E, (-.66 - .13 * i, .02, 1.0 - .03 * i), .075, .11, (0, PI / 2 + .2, 0), 40, .01)
    K.tube("vaf", [(.05, .2, 1.05), (.55, .75, .62), (1.15, 1.45, .10)], .006, br, E)
    BK = K.empty("bik", (0, 0, 0), E)
    WH = []
    for x in (-.52, .52):
        e = K.empty("bwh", (x, .02, .30), BK)
        ring(bk, e, (0, 0, 0), .285, .028, (PI / 2, 0, 0))
        ring(br, e, (0, 0, 0), .255, .010, (PI / 2, 0, 0))
        for i in range(10):
            a = PI * i / 10
            K.tube("spk", [(-.25 * math.cos(a), 0, -.25 * math.sin(a)), (.25 * math.cos(a), 0, .25 * math.sin(a))], .0045, br, e)
        WH.append(e)
    rd = mat("g_drm", (.72, .20, .035), .5, coat=.5)
    for P2 in ([(-.52, .02, .30), (-.12, .02, .34), (.36, .02, .78), (-.18, .02, .74), (-.52, .02, .30)], [(-.12, .02, .34), (-.20, .02, .92)], [(.52, .02, .30), (.36, .02, .78), (.32, .02, .95)], [(.32, -.16, .97), (.32, .20, .97)]):
        K.tube("bfr", P2, .022, rd, BK)
    CK = K.empty("bck", (-.12, .02, .34), BK)
    ring(br, CK, (0, -.03, 0), .085, .010, (PI / 2, 0, 0))
    LG = [K.tube("vlg", [(0, 0, 0)] * 8, .026, cr, E) for _ in range(2)]
    FT = [ball(bk, E, (0, 0, 0), (.075, .045, .035)) for _ in range(2)]
    AR = [K.tube("var", [(0, 0, 0)] * 8, .022, cr, E) for _ in range(2)]
    HN = [ball(U.SAFF(), E, (0, 0, 0), .048) for _ in range(2)]
    bg = K.empty("bag", (-.36, -.24, .86), E)
    lt_ = mat("g_lbg", (.40, .17, .045), .7, bump=.4, bscale=40)
    box(lt_, bg, (0, 0, 0), (.36, .13, .28), bevel=.03)
    box(lt_, bg, (0, -.05, .07), (.38, .06, .18), bevel=.03)
    box(br, bg, (0, -.085, .0), (.05, .02, .05), bevel=.006)
    for i in range(4):
        box(cr, bg, (-.10 + .07 * i, .02, .17), (.13, .008, .11), (0, .3 * (i - 1.5), 0), 0)
    LT = [box(cr, None, (0, 0, -9), (.17, .006, .11), bevel=0) for _ in range(9)]
    mp = K.empty("smp", (0, 0, 0), E)
    box(mat("g_map", (.80, .68, .44), .85, bump=.3, bscale=20, col2=(.70, .56, .33), cscale=1.5), mp, (0, 0, 0), (.44, .008, .32), bevel=0)
    for i in range(4):
        ring(mat("g_mln", (.045, .11, .060), .8), mp, (-.12, -.008, 0), .04 + .045 * i, .003, (PI / 2, 0, 0))
    ball(mat("g_ptl", (.86, .52, .030), .7), mp, (-.12, -.010, 0), (.022, .006, .022))
    sn = ball(glow("g_sun", (1, .68, .24), 1.3), None, (-4.6, 17, 3.4), .42)

    def anim(t, lt, u):
        st(t)
        x = lerp(-2.3, .25, ease(seg(u, .08, .42))) + 2.4 * ease(seg(u, .84, 1.0)) ** 2
        go = 1 - .85 * seg(u, .40, .46) * (1 - seg(u, .80, .86))
        w_ = -(x + 3) / .285
        E.location, E.rotation_euler = (x, 3.3, .22 + .05 * math.sin(2 * t)), (.02 * math.sin(3 * t), .05 * math.sin(2.1 * t) - .06 * (go > .9), -.18)
        for e in WH:
            e.rotation_euler.y = -w_
        CK.rotation_euler.y = -w_ * .6
        for i in range(2):
            a = -w_ * .6 + PI * i
            f = Vector((-.12 + .115 * math.cos(a), (-.09, .13)[i], .34 - .115 * math.sin(a)))
            h = Vector(((-.12, -.10)[i], (-.08, .10)[i], 1.02))
            kn = (f + h) / 2 + Vector((.20, 0, .02))
            A.pts(LG[i], [tuple(h * (1 - s) ** 2 + kn * 2 * s * (1 - s) * 1.0 + f * s * s) for s in np.linspace(0, 1, 8)])
            FT[i].location = f + Vector((.03, 0, -.01))
        k = ease(seg(u, .44, .52)) * (1 - ease(seg(u, .78, .84)))
        sc = math.sin(13 * t) * k
        H1 = Vector((.32, -.17, .99)).lerp(Vector((.30, -.55, 1.02)), k)
        H2 = Vector((.32, .20, .99)).lerp(Vector((-.36 + .03 * sc, -.36, 1.50 + .03 * sc)), k * (u > .56) if u < .6 else k)
        for o, hn, s0, h in zip(AR, HN, (Vector((.24, -.18, 1.08)), Vector((-.24, -.18, 1.12))), (H1, H2)):
            md = (s0 + h) / 2 + Vector((0, -.10, -.12))
            A.pts(o, [tuple(s0 * (1 - s) ** 2 + md * 2 * s * (1 - s) + h * s * s) for s in np.linspace(0, 1, 8)])
            hn.location = h
        s = k + 1e-4
        mp.scale, mp.location, mp.rotation_euler = (s, s, s), (.42, -.58, 1.08), (.15, .05 * math.sin(3 * t), .25)
        D.rotation_euler = (.10, .16 * math.sin(1.6 * t) + .10 * sc, 0)
        Z5.look(ey, lerp(.6, .5, k), lerp(.1, -.5, k), .092, (lt - 1.1) % 2.1, .5)
        for i, o in enumerate(LT):
            f = (.42 * lt + i / 9) % 1
            o.location = (x - .5 - 1.9 * f, 3.35 + .3 * math.sin(2 * i), .95 + .5 * math.sin(3 * i) * f + .1 * math.sin(4 * t + i)) if go > .9 and lt > .5 else (0, 0, -9)
            o.rotation_euler = (3 * t + i, 2 * t, i)
        dolly(u, (.9, -1.2, .75), (-.55, -.95, 1.30), (-.15, 3.3, 1.02), (.10, 3.3, 1.0), 28, (.08, -.06))
        return {}
    return anim


def RB():
    return Q.RUBBER()


def s_parcel(S, T):
    """The two on the shore under the stars: Burghi with a long beard, cobwebs on the swim ring, before a letter box as old as he is; he looks into it, turns it upside down: a moth flies out; last he crawls in with the head and looks out at us through the slot."""
    Q.lawn("daw39", .62, y=17.)
    st = O.stars(700, 5, 60., 1., True)
    K.light("AREA", (-2.2, .2, 2.8), 260, (1, .80, .46), 1.8, (0, 3.0, .9)).visible_glossy = False
    K.light("AREA", (2.4, 1.2, 2.0), 110, (.66, 1, .66), 1.8, (0, 3.0, .9)).visible_glossy = False
    E = K.empty("mbx", (.85, 2.95, 0))
    pt = mat("g_mbx", (.66, .17, .030), .55, coat=.4, bump=.5, bscale=14, col2=(.34, .15, .045), cscale=3)
    cyl(O.WOOD(1), E, (0, 0, .42), .055, .84, n=24)
    BX = K.empty("mbb", (0, 0, 1.06), E)
    n, m = 40, 2
    v = []
    for y in (-.30, .30):
        for i in range(n):
            a = PI * i / (n - 1)
            v.append((.24 * math.cos(a), y, .08 + .22 * math.sin(a)))
    K.mesh("mbx", v, OK.grid(n, 2), pt, BX).modifiers.new("s", "SOLIDIFY").thickness = .02
    for s in (-1, 1):
        box(pt, BX, (s * .24, 0, -.04), (.02, .60, .26), bevel=.004)
    box(pt, BX, (0, 0, -.17), (.50, .60, .02), bevel=.004)
    box(mat("g_hol", (.030, .018, .010), .95), BX, (0, .28, .05), (.44, .02, .40), bevel=0)
    DR = K.empty("mdr", (0, -.31, -.17), BX)
    cyl(pt, DR, (0, 0, .25), .235, .02, (PI / 2, 0, 0), 60, .004)
    box(pt, DR, (0, 0, .13), (.47, .02, .26), bevel=.004)
    fg = K.empty("mfg", (.27, -.10, -.02), BX)
    box(U.SAFF(), fg, (0, 0, .14), (.015, .04, .30), bevel=.003)
    box(U.SAFF(), fg, (0, -.06, .25), (.015, .14, .09), bevel=.003)
    b = Q.burghi()
    HD = bpy.data.objects["b_head"]
    be = mat("g_wbd", (.62, .56, .30), .8)
    for i in range(9):
        x = -.16 + .04 * i
        l = .34 + .20 * math.cos(1.6 * (i - 4) / 4)
        K.tube("brd", [(x, -.235, -.17), (1.15 * x, -.30, -.17 - .45 * l), (.95 * x + .02 * math.sin(3 * i), -.27, -.17 - l)], .030, be, HD, [.7, 1.1, .15])
    cw = mat("g_cob", (.78, .74, .54), .9)
    for i in range(5):
        K.tube("cob", [(.62 * math.cos(1.0 + .26 * i), -.36 * math.sin(1.0 + .26 * i) + 0, .16), (.40 * math.cos(1.0 + .26 * i), -.36, -.04 - .02 * i)], .003, cw, bpy.data.objects["b_body"])
    mt = K.empty("mth", (0, 0, 0))
    WM = []
    for s in (-1, 1):
        e = K.empty("mwg", (0, 0, 0), mt)
        K.mesh("mth", [(0, 0, 0), (s * .13, -.06, .02), (s * .15, .05, 0), (s * .05, .10, 0)], [(0, 1, 2, 3)], mat("g_mth", (.72, .56, .26), .8), e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .004
        WM.append((e, s))
    ball(be, mt, (0, 0, 0), (.018, .055, .018))

    def anim(t, lt, u):
        st(t)
        op = ease(seg(u, .16, .24))
        DR.rotation_euler.x = 1.75 * op
        fl = ease(seg(u, .40, .48)) * (1 - ease(seg(u, .60, .66)))
        BX.rotation_euler = (.55 * fl, 0, .05 * math.sin(25 * t) * fl)
        fg.rotation_euler.x = 1.4 * seg(u, .16, .2)
        inn = ease(seg(u, .68, .80))
        bu(T, t, lt, b, lerp(-.10, .20, max(op * .5, inn)), lerp(2.75, 2.50, inn), .75, z=.02, wide=.5 + .5 * seg(u, .4, .5), look=(.7, .1 - .4 * inn), brow=-.6, nod=.05 + .10 * inn, tilt=.12 * inn, arms=(1.0 + .8 * inn, 1.45 + .55 * fl + .3 * op), blink=(lt - .7) % 1.6)
        f = seg(u, .46, .92)
        mt.location = (.85 - .9 * f + .10 * math.sin(9 * t), 2.45 - .3 * f, 1.0 + .75 * f + .07 * math.sin(13 * t)) if f > 0 else (0, 0, -9)
        for e, s in WM:
            e.rotation_euler.y = -s * (.7 * math.sin(38 * t) + .3)
        dolly(u, (-.95, -.95, 1.15), (.50, -.75, 1.25), (.25, 2.8, .95), (.30, 2.8, .98), 24, (.05, -.05))
        return {}
    return anim
