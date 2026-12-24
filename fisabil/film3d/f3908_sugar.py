"""FILM 39, scene 8: sugar in tea.

Lines: 0 B a hole like a plate... drinks a whole lake?! | 1 Z put a sugar cube in the tea... and watch! | 2 B it melts! where did it go? | 3 Z so is salt! every drop makes the hole wider! | 4 B the more it drinks... the bigger its mouth! like me at the feast! | 5 Z then the pillars melted... and the ceiling fell! | 6 B and what was above the ceiling? | 7 Z everything! | 8 B everything?! and I am standing on everything!"""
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
SOURCES = [(3, 3, "Damn Interesting"), (5, 5, "Damn Interesting")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_plate)), dict(t0=w(1) - .3, f=live(s_sugar)), dict(t0=w(2) - .3, f=live(s_melt)), dict(t0=w(3) - .3, f=live(s_hole)),
            dict(t0=w(4) - .3, f=live(s_mouth)), dict(t0=w(5) - .3, f=live(s_pillars)), dict(t0=w(6) - .3, f=live(s_above)), dict(t0=w(7) - .3, f=live(s_every)),
            dict(t0=w(8) - .3, f=live(s_stand))]


def tabletop(look="hol39", k=.9, y=3.0):
    """We are as small as spoons: a wooden table top to the horizon, a window glow behind."""
    P.air(look, k)
    key(1.1, (0, 2.8, .9))
    for i in range(9):
        box(O.WOOD(i % 2), None, (0, y - 3.4 + 1.0 * i, -.06), (26, .985, .12), bevel=.012)


def s_plate(S, T):
    """Burghi puts a dinner plate on the water of the lake, beside it lies the lake; he looks from one to the other, measures the plate with his arms, then the horizon, and shakes his head."""
    Q.shore("hol39", 1.1, y=17.)
    L.key(1.1, (0, 2.6, .8))
    lk = whirl((0, 9, 0), 2.)
    b = Q.burghi()
    c = L.canoe(1.15, 1, False)
    p = K.empty("plt", (0, 0, 0))
    V.lathe("plt", [(0, 0), (.14, 0), (.24, .030), (.25, .034), (.24, .040), (.14, .012), (0, .012)], mat("g_cre", (.86, .78, .58), .3, coat=.9), p, n=90)
    cyl(mat("g_blk", (.004, .005, .004), .9), p, (0, 0, .013), .075, .004, n=50)

    def anim(t, lt, u):
        lk(t, .5)
        k = ease(seg(lt, 1.3, 1.9))
        s = lk.h(0, 3.1, t)
        c.location, c.rotation_euler = (0, 3.1, .02 + s), (.04 * math.sin(1.5 * t), .03 * math.sin(1.2 * t), 0)
        bu(T, t, lt, b, 0, 3.1, 0, z=.09 + s, wide=.6 + .4 * k, look=(lerp(.2, -.1, k) + .3 * math.sin(7 * t) * k, lerp(-.8, .1, k)), brow=-.5, nod=.12 * (1 - k), yaw=.20 * math.sin(7 * t) * k, arms=(1.45, 1.45 + .55 * k), blink=lt - 1.25)
        h = (Q.hand(b, 1) + Q.hand(b, -1)) / 2 if k < .3 else Q.hand(b, -1)
        p.location, p.rotation_euler = (lerp(0, -.30, k), 2.62, .78 + s), (lerp(.75, 1.25, k), .1 * math.sin(3 * t), 0)
        dolly(u, (.55, -.25, 1.15), (-.2, .15, 1.02), (0, 2.9, .85), (0, 2.9, .88), 24, (-.04, .04))
        return {}
    return anim


def s_sugar(S, T):
    """A tea glass as high as a house; on its rim balances Ziad's wooden crane with a sugar cube on a rope; he lets it down slowly, plop, a ring runs over the amber tea."""
    tabletop()
    g, z0 = Q.glass((.55, 4.6, 0), 2.6)
    su = Q.sugar(None, (0, 0, 0), .46)
    z = Q.ziad((-1.55, 3.2, 0), .35)
    rp = K.tube("rop", [(0, 0, 0)] * 8, .014, mat("g_rop", (.52, .36, .16), .95), None)
    K.tube("crn", [(-1.2, 4.4, 0), (-1.15, 4.4, 3.3), (-.4, 4.5, 3.75), (.60, 4.6, 3.70)], .045, O.WOOD(1), None)
    cyl(O.BRASS(), None, (.60, 4.6, 3.66), .09, .06, (PI / 2, 0, 0), 40)
    sp = U.spray(110, 3, (.52, .22, .04))
    rg = [K.tube("trg", [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2 * PI, 60)], .010, mat("g_trg", (.72, .36, .08), .2, coat=1.), None) for _ in range(3)]

    def anim(t, lt, u):
        k = ease(seg(lt, .25, 1.55))
        zz = lerp(3.25, 1.98, k)
        su.location, su.rotation_euler = (.60 + .05 * math.sin(2.2 * t) * (1 - k), 4.55, zz), (.1 * math.sin(2 * t), .12 * math.sin(1.7 * t), .4 * t)
        A.pts(rp, [(.60 + .05 * math.sin(2.2 * t) * (1 - k) * (1 - i / 7), 4.55 + .05 * i / 7, lerp(zz + .22, 3.72, i / 7)) for i in range(8)])
        sp(lt - 1.25, (.60, 4.5, 2.10), 2.0, .8, r=.026)
        for i, o in enumerate(rg):
            q = max(0, lt - 1.25 - .18 * i)
            r = min(.70, .20 + .6 * q)
            o.location, o.scale = (.58, 4.6, z0 + .012 if 0 < q < .95 else -9), (r, r, 1)
        zi(T, t, z, (.40, -.34, 1.40 - .20 * k + .05 * math.sin(8 * t), .8, .2), (.12, -.36, 1.12 + .20 * k - .05 * math.sin(8 * t), .8, .3), ease(seg(lt, .1, .4)), yaw=.40 - .5 * seg(u, .7, .85), pitch=-.12, brows=.7, blink=lt - 1.9)
        dolly(u, (-1.1, -1.4, .75), (-.35, -1.2, 1.30), (-.10, 4.0, 1.55), (.0, 4.0, 1.65), 20, (-.05, .04))
        return {}
    return anim


def s_melt(S, T):
    """Inside the tea: the cube stands on the bottom, corners go round, grains stream away like sparks; it gets small, smaller... gone; Burghi's giant face looks through the glass and searches it."""
    P.air("amb38", 1.4)
    K.light("AREA", (-1.6, -.5, 2.6), 120, (1, .74, .36), 1.4, (0, 2.6, .5)).visible_glossy = False
    K.light("AREA", (1.6, 3.6, 2.0), 90, (1, .58, .20), 1.4, (0, 2.6, .6)).visible_glossy = False
    K.light("AREA", (0, 3.0, 2.6), 50, (1, .86, .60), 1., (0, 4.2, 1.)).visible_glossy = False
    V.lathe("dsh", [(0, 0), (2.4, 0), (3.2, .5), (3.6, 1.6)], mat("g_dsh", (.30, .110, .020), .3, coat=.8), None, n=100).location = (0, 2.8, 0)
    su = Q.sugar(None, (0, 2.5, .35), .7)
    b = Q.burghi()
    b.scale = (2.1,) * 3
    n = 260
    D = W.Dots(n, (1, .82, .50), .8, "g_gr")
    q = np.random.default_rng(5).random((n, 6))
    bb = R.bubbles(26, ((-1.8, 1.8), (1.4, 3.6), (0, 2.4)), 4)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .0, .72))
        s = .7 * (1 - k)
        su.location = (0, 2.5, s / 2 + .005)
        su.scale = (max(.001, s * (1 + .12 * k)), max(.001, s * (1 + .12 * k)), max(.001, s))
        su.rotation_euler.z = .4 + .5 * k
        v = (q[:, 0] + .55 * t) % 1
        a = 2 * PI * q[:, 1] + 1.6 * v
        r = s * .55 + .9 * v * (.4 + q[:, 2])
        D.set(np.column_stack([r * np.cos(a), 2.5 + r * np.sin(a), s * q[:, 3] * (1 - v) + .02 + .75 * v * (1 - v) * q[:, 4] * 2]), .016 * (.3 + q[:, 5]) * (1 - v) * (s > .02) * (.35 + 2 * s))
        bu(T, t, lt, b, .1 * math.sin(1.4 * t), 4.55, 0, z=-.75, wide=.9, look=(.6 * math.sin(4.5 * t) * seg(u, .55, .7), -.9), brow=-.2, nod=.16, tilt=.10 * math.sin(2 * t), arms=(1.2, 1.2), blink=lt - 1.3)
        dolly(u, (-.75, -.10, .62), (.35, .30, .75), (0, 2.8, .72), (0, 2.8, .80), 23, (-.05, .05))
        return {}
    return anim


def s_hole(S, T):
    """Close on the wound in the salt roof: water shoots through a round hole no wider than a plate; with every wave the edge goes back a hand's breadth, honey salt runs off like sugar; at last it's a gate."""
    Q.city(.9, h=5.2, lamps=False, xs=(-4.8, 4.8), road=False)
    K.light("AREA", (-1.6, .6, 1.4), 90, (1, .80, .48), 1.2, (0, 4.0, 3.2)).visible_glossy = False
    K.light("AREA", (1.8, 2.0, 1.2), 50, (.70, 1, .55), 1.2, (0, 4.0, 3.2)).visible_glossy = False
    n, m = 90, 40
    lip = K.mesh("lip", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], Q.SALT(1), None)
    wn, wm = 60, 50
    wt = K.mesh("jet", [(0, 0, 0)] * (wn * wm), [(j * wn + i, j * wn + (i + 1) % wn, (j + 1) * wn + (i + 1) % wn, (j + 1) * wn + i) for j in range(wm - 1) for i in range(wn)], mat("g_jet", (.13, .34, .16), .10, coat=1., col2=(.42, .52, .26), cscale=5, bump=.5, bscale=9), None)
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    aw = np.linspace(0, 2 * PI, wn, endpoint=False)
    N1 = np.array([[K.fbm(math.cos(x) * 1.6, math.sin(x) * 1.6, j * .16, 4) for x in a] for j in range(m)])
    D = W.Dots(200, (.80, .84, .55), .4, "g_js")
    q = np.random.default_rng(6).random((200, 5))
    pl = K.empty("plt", (0, 0, 0))
    V.lathe("plt", [(0, 0), (.14, 0), (.24, .030), (.25, .034), (.24, .040), (.14, .012), (0, .012)], mat("g_cre", (.86, .78, .58), .3, coat=.9), pl, n=90)

    def anim(t, lt, u):
        r = lerp(.20, 1.45, ease(seg(u, .08, .95)) ** 1.2)
        v = []
        for j in range(m):
            f = j / (m - 1)
            rr = (r + .05 * math.sin(4 * t) * (1 - f)) * (1 + .55 * N1[j] * (.4 + r)) + 2.6 * f ** 2.2
            zz = 4.55 + .55 * f ** .5 + .5 * f
            v.append(np.column_stack([rr * np.cos(a), 4.2 + rr * np.sin(a), 0 * a + zz + .12 * N1[j]]))
        A.put(lip, np.concatenate(v))
        w = []
        for j in range(wm):
            f = j / (wm - 1)
            rr = r * (.86 + .10 * np.sin(5 * aw + 9 * t - 7 * f) + .07 * np.sin(9 * aw - 14 * t + 11 * f)) * (1 - .22 * f + .55 * f ** 3)
            w.append(np.column_stack([rr * np.cos(aw), 4.2 + rr * np.sin(aw), 0 * aw + 5.4 - 5.6 * f]))
        A.put(wt, np.concatenate(w))
        x = (q[:, 0] + 1.3 * t) % 1
        an = 2 * PI * q[:, 1]
        d = r * (1.0 + 1.0 * x * q[:, 2])
        D.set(np.column_stack([d * np.cos(an), 4.2 + d * np.sin(an), 4.6 - 4.6 * x * x]), .035 * (.2 + q[:, 3]))
        z = 1.25 + .06 * math.sin(3 * t)
        pl.location, pl.rotation_euler = (-1.35, 2.3 - 1.5 * 0, lerp(3.3, 2.7, u)), (PI / 2 - .5, .2 * t, .5)
        dolly(u, (-.6, -.5, 1.6), (.7, -.9, 1.35), (-.15, 4.0, 4.05), (0, 4.0, 3.5), 19, (-.10, .10))
        return {}
    return anim


def s_mouth(S, T):
    """Burghi at a feast table, napkin in the collar: he drinks a glass and his mouth grows; he drinks the jug and it's wider still; with the third gulp the whole table cloth starts to slide into it."""
    M.room(1.15)
    key(.8, (0, 2.5, .9))
    b = Q.burghi(False, "none")
    M.table((0, 2.2, 0), 2.1, .95, .60)
    IT = []
    cr = mat("g_cre", (.86, .78, .58), .5, coat=.5)
    for i in range(9):
        e = K.empty("fod", (0, 0, 0))
        k = i % 3
        if k == 0:
            V.lathe("fod", [(0, 0), (.06, 0), (.08, .10), (.055, .20), (.065, .26), (.055, .26), (.045, .20), (0, .19)], mat("g_jug", (.050, .19, .095), .3, coat=.9), e, n=50)
        elif k == 1:
            V.lathe("fod", [(0, 0), (.08, 0), (.15, .03), (.14, .035), (0, .02)], cr, e, n=60)
            ball(mat("g_brd", (.52, .27, .080), .85, bump=.5, bscale=30), e, (0, 0, .07), (.10, .07, .055))
        else:
            V.lathe("fod", [(0, 0), (.08, 0), (.15, .03), (.14, .035), (0, .02)], cr, e, n=60)
            for j in range(7):
                ball(mat("g_dte", (.34, .11, .025), .35, coat=.6), e, (.055 * math.cos(j), .055 * math.sin(j), .05 + .02 * (j % 3)), (.036, .022, .022))
        IT.append(e)
    na = K.mesh("nap", [(-.16, -.285, .47), (.16, -.285, .47), (.13, -.33, .24), (0, -.34, .16), (-.13, -.33, .24)], [(0, 1, 2, 3, 4)], cr, bpy.data.objects["b_body"], smooth=False)
    na.modifiers.new("s", "SOLIDIFY").thickness = .008

    def anim(t, lt, u):
        L_ = T.lines[4]
        for i, e in enumerate(IT):
            x0, y0 = -.88 + .22 * i, 2.02 + .26 * (i % 2)
            f = seg(lt, .35 + .20 * ((i * 4) % 9), .75 + .20 * ((i * 4) % 9))
            k = ease(f)
            p = Vector((x0, y0, .625)).lerp(Vector((0, 2.42, .82)), k) + Vector((0, 0, .45 * math.sin(PI * f)))
            e.location, e.rotation_euler = p, (1.2 * f, 3 * f * (1 if x0 < 0 else -1), 2 * f)
            e.scale = (max(.001, 1 - seg(f, .75, 1.)),) * 3
        g = lt * 5
        bu(T, t, lt, b, 0, 2.85, 0, z=.05, wide=.5 + .5 * u, look=(.2 * math.sin(g), -.5), brow=.9, tilt=.06 * math.sin(g), arms=(1.4 + .4 * math.sin(g), 1.4 - .4 * math.sin(g)), blink=lt - 1.4)
        m = bpy.data.objects["b_mouth"]
        w = lerp(.8, 2.2, u)
        m.scale = (.07 * w, .006, (.020 + .040 * abs(math.sin(g))) * w)
        dolly(u, (.45, -.25, 1.25), (-.10, .35, 1.02), (0, 2.5, .82), (0, 2.6, .84), 24, (-.04, .04))
        return {}
    return anim


def s_pillars(S, T):
    """The street of salt stands in green water; the pillars, thick as towers a moment ago, get waists, get thin as pencils, one breaks, two; the ceiling bends, cracks run over it, and it comes down with the light behind it."""
    PL, m, LS = Q.city(1.15, h=5.6, xs=(-2.6, 2.6), ys=(4, 7.5, 11, 14.5, 18), w=1.9, road=False)
    mf = Q.Mudflow(8, (-3, 30), (90, 120), mat("g_brw", (.060, .13, .055), .06, coat=1.))
    q = np.random.default_rng(2).random((46, 5))
    BK = [box(Q.SALT(i % 3), None, (0, 0, -9), (.10 + .34 * q[i, 0], .10 + .28 * q[i, 1], .08 + .22 * q[i, 2]), bevel=.03) for i in range(46)]
    sp = [U.spray(120, 70 + i) for i in range(4)]
    bs = [next(o for o in e.children if o.type == "MESH") for e in PL]
    V0 = []
    for o in bs:
        v = np.zeros(len(o.data.vertices) * 3, np.float32)
        o.data.vertices.foreach_get("co", v)
        V0.append(v.reshape(-1, 3))

    def anim(t, lt, u):
        mf.set(1.3 * t, .55 + .5 * u)
        for i, (o, v) in enumerate(zip(bs, V0)):
            k = ease(seg(u, .02 + .03 * (i % 5), .62 + .03 * (i % 5)))
            f = 1 - .93 * k * np.exp(-((v[:, 2] - 2.6) / 2.0) ** 2) - .25 * k
            f = np.maximum(f, .055)
            w = v.copy()
            w[:, 0] *= f
            w[:, 1] *= f
            A.put(o, w)
            for c in (q_ for q_ in PL[i].children if q_ is not o):
                c.hide_render = k > .12
            br = seg(u, .62 + .05 * (i % 4), .80 + .05 * (i % 4))
            PL[i].location.z = -5 * br * br
            PL[i].rotation_euler = (0, .5 * br * (1 if i % 2 else -1), 0)
        for i, o in enumerate(BK):
            a = max(0, lt / max(.01, lt / max(u, .001)) - .60 - .35 * q[i, 3]) if u > 0 else 0
            a = a * 3.4
            x, y = -4 + 8 * q[i, 0], 3.2 + 9 * q[i, 1]
            zz = 5.7 - 4.9 * a * a
            o.location = (x, y, zz if a > 0 and zz > -1 else -9)
            o.rotation_euler = (3 * a, 2 * a * q[i, 2], i)
        for i, f in enumerate(sp):
            f((u - .80 - .04 * i) * 3.4, (-2 + 1.4 * i, 4.5 + i, .9), 4.5, 2.2, r=.06)
        for l_ in LS:
            l_.data.energy = 105 * (1 - .75 * seg(u, .6, .9) * (math.sin(31 * t) > -.2))
        j = .05 * math.sin(41 * t) * seg(u, .55, .8)
        dolly(u, (-.5, -1.6 + j, 1.9), (.4, -1.0 + j, 1.7), (0, 6, 2.5), (0, 6, 2.6), 19, (-.07, .07 + j * .3))
        return {}
    return anim


def s_above(S, T):
    """Burghi, cup of tea in hand, very calm, quite near; he asks; a small lamp swings; a crumb of salt falls into his cup; he looks at the crumb, then slowly up."""
    P.air("hol39", 1.)
    Q.shore("hol39", 1.05, y=16.)
    L.key(1.1, (0, 2.4, .9))
    K.terrain("yrd", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (40, 15), 100, lambda x, y: .05 * K.fbm(x, y, 1, 3)).location = (0, 7, 0)
    b = Q.burghi()
    c = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.050, 0), (.068, .03), (.078, .12), (.071, .12), (.060, .03), (0, .017)], mat("g_cre", (.86, .78, .58), .7), c, n=50)
    V.lathe("cup", [(0, .101), (.070, .10)], mat("g_tea", (.34, .085, .010), .10, coat=1.), c, n=40)
    tr = Q.tree((-1.9, 5.2, 0), 2.8, 5)

    def anim(t, lt, u):
        k = ease(seg(lt, .9, 1.3))
        j = .012 * math.sin(38 * t) * seg(lt, .8, 1.0)
        bu(T, t, lt, b, .0, 2.5, -.10, z=.02 + j, wide=.3 + .7 * k, look=(.35 * (1 - k), lerp(.1, -.9, k)), brow=.4 - 1.2 * k, nod=.16 * k, tilt=.07, arms=(.3, 1.6), blink=lt - .8)
        h = Q.hand(b, 1, (0, -.04, -.12))
        c.location, c.rotation_euler = (h[0], h[1] - .05, h[2] + .02 + 2 * j), (.1 * math.sin(20 * t) * k, 0, 0)
        dolly(u, (-.45, .05, .95), (.0, .35, .85), (0, 2.4, .80), (0, 2.4, .72), 24, (.03, -.03))
        return {}
    return anim


def s_every(S, T):
    """Everything! From the side the whole land in section: the bank with house, oaks, lorries, boats, garden and tower hill stands on a roof as thin as a biscuit over a black empty hall; a biscuit crack runs through it."""
    P.air("hol39", 1.05)
    K.light("AREA", (-4, -2, 4), 420, (1, .84, .56), 2.5, (0, 6, 1)).visible_glossy = False
    n = 120
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(4.6, 11, 30))
    cr = K.mesh("crs", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n, 30), mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), None)
    un = K.mesh("cru", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n, 30), mat("g_mud2", (.26, .15, .060), .9, bump=.9, bscale=9), None)
    fr = K.mesh("crf", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n - 1)], mat("g_ly1", (.42, .28, .11), .95, bump=.8, bscale=6, col2=(.29, .19, .075), cscale=1.2), None)
    box(mat("g_hal", (.022, .015, .008), .95), None, (0, 9.5, -3.0), (40, .1, 5.6), bevel=0)
    K.terrain("hfl", Q.SALT(0), (40, 9), 60, lambda x, y: .3 * K.fbm(x, y, 1, 4)).location = (0, 7, -4.4)
    ob = []
    ob.append((Q.villa((0, 0, 0), .85)[0], -2.6, 7.2))
    for i, (x, y) in enumerate(((-5.2, 7.4), (-4.2, 8.6), (2.6, 8.4), (4.8, 7.6), (6.2, 8.8))):
        ob.append((Q.tree((0, 0, 0), 2.2 + .3 * (i % 3), i), x, y))
    for i in range(2):
        e, _ = Q.lorry(.55, True, i)
        ob.append((e, .4 + 1.5 * i, 6.3))
    bg_ = Q.Barge(0, .55)
    ob.append((bg_.E, 4.4, 5.9))
    tw = Q.Tower((0, 0, 0), .5)
    ob.append((tw.E, -.6, 9.0))
    ck = K.tube("crk", [(0, 0, 0)] * 24, .030, mat("g_blk", (.004, .005, .004), .9), None)
    D = W.Dots(80, (.42, .27, .11), .05, "g_db")
    q = np.random.default_rng(3).random((80, 4))

    def anim(t, lt, u):
        d = .55 * ease(u)
        H = lambda x: .06 * np.sin(1.3 * x) - d * np.exp(-((x - .6) / 3.2) ** 2) + .015 * np.sin(30 * t + 3 * x) * u                                # noqa: E731
        A.put(cr, np.stack([X, Y, .34 + H(X)], -1).reshape(-1, 3))
        A.put(un, np.stack([X, Y, .0 + H(X) + .06 * np.sin(4 * X)], -1).reshape(-1, 3))
        v = []
        for x in np.linspace(-9, 9, n):
            v += [(x, 4.6, .34 + float(H(x))), (x, 4.6, float(H(x)) + .06 * math.sin(4 * x))]
        A.put(fr, np.array(v))
        for e, x, y in ob:
            e.location = (x, y, .33 + float(H(x)))
            e.rotation_euler.y = .10 * math.sin(4 * t + x) * u + (.18 * d * (x - .6) / 3 if abs(x) < 5 else 0)
        k = ease(seg(u, .1, .7))
        A.pts(ck, [(.6 + .13 * math.sin(2.3 * i) - .02 * i * (i % 3 - 1), 4.57, .36 + float(H(.6)) - .36 * min(k, i / 23) * 1.0) for i in range(24)])
        w = (q[:, 0] + 1.1 * t) % 1
        D.set(np.column_stack([-2 + 5.2 * q[:, 1], 4.7 + 2 * q[:, 2], -.1 - d - 4 * w * w]), .035 * (.3 + q[:, 3]))
        dolly(u, (-2.8, -5.5, 2.0), (1.4, -4.4, .9), (-.4, 6, .55), (.5, 6, .05), 24, (-.04, .05))
        return {}
    return anim


def s_stand(S, T):
    """Burghi stands on tiptoe... on the rim of his wheel, on a small round piece of ground that is left; all round it cracks run; he does not dare to breathe out; the piece nods."""
    Q.shore("hol39", 1.05, y=18.)
    L.key(1.2, (0, 2.8, .9))
    K.light("AREA", (0, 2.2, -1.2), 60, (1, .62, .26), 1.2, (0, 3, .5)).visible_glossy = False
    b = Q.burghi()
    PC = []
    q = random.Random(4)
    for r_, n in ((.0, 1), (1.05, 7), (1.95, 12)):
        for i in range(n):
            a = 2 * PI * i / n + .3 * r_
            m = 9
            R_ = .50 if r_ == 0 else .47
            pts = [(R_ * (1 + .22 * q.uniform(-1, 1)) * math.cos(2 * PI * j / m), R_ * (1 + .22 * q.uniform(-1, 1)) * math.sin(2 * PI * j / m)) for j in range(m)]
            o = K.mesh("pce", [(x, y, 0) for x, y in pts] + [(x * .8, y * .8, -.42) for x, y in pts], [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))] + [(j, (j + 1) % m + 0, (j + 1) % m + m, j + m) for j in range(m)],
                       mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), None, smooth=False)
            o.data.materials.append(mat("g_mud2", (.26, .15, .060), .9, bump=.9, bscale=9))
            for p in o.data.polygons:
                p.material_index = 0 if p.index == 0 else 1
            o.modifiers.new("b", "BEVEL").width = .02
            PC.append((o, r_, a, q.random()))
    lk = whirl((0, 15, -.35), 1.)

    def anim(t, lt, u):
        lk(t, 0)
        nd = .10 * math.sin(3.2 * t)
        for o, r_, a, s in PC:
            f = max(0, lt - .25 - .9 * s - .25 * (2 - r_)) if r_ else 0
            o.location = (r_ * math.cos(a), 2.85 + r_ * math.sin(a), .02 * math.sin(9 * t + a) - 4 * f * f)
            o.rotation_euler = (nd if not r_ else 1.4 * f, .08 * math.cos(2.7 * t) if not r_ else f, 0)
        bu(T, t, lt, b, .0, 2.85, .0, z=.02, wide=1., look=(.7 * math.sin(5 * t), -.8), brow=-1., nod=.10, tilt=-.20 * math.sin(3.2 * t), arms=(1.9 + .5 * math.sin(6 * t), 1.9 - .5 * math.sin(6 * t)), shake=.6, blink=lt - 1.6)
        dolly(u, (-1.0, -.65, 1.85), (.4, -.75, 1.45), (0, 2.8, .50), (0, 2.8, .52), 23, (-.06, .06))
        return {}
    return anim
