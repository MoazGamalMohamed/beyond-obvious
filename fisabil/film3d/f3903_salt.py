"""FILM 39, scene 3: the city of salt.

Lines: 0 B streets! and lorries! under the fish?! | 1 Z this is a salt mine. they have been working in it for sixty years! | 2 B its ceiling is higher than my house! | 3 Z in one hall stands a house of seven floors! | 4 B and what carries all this ceiling? | 5 Z pillars... of salt! | 6 B of salt?! and the water above them?! | 7 Z yes! a sleeping lake... above a city that melts! | 8 B who designed this? me?!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "MSHA"), (5, 5, "MSHA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_streets)), dict(t0=w(1) - .3, f=live(s_sixty)), dict(t0=w(2) - .3, f=live(s_high)), dict(t0=w(3) - .3, f=live(s_house)),
            dict(t0=w(4) - .3, f=live(s_roof)), dict(t0=w(5) - .3, f=live(s_pillar)), dict(t0=w(6) - .3, f=live(s_drop)), dict(t0=w(7) - .3, f=live(s_layers)),
            dict(t0=w(8) - .3, f=live(s_who))]


HD = dict(hat=False, helmet=True)


def s_streets(S, T):
    """A street under the ground: walls of honey salt, lamps to the horizon; a loaded lorry comes straight at us and swings past, its lamps sweep over the pillars and over two small figures at the kerb."""
    Q.city(1.15)
    z, b = Q.ziad((-1.55, 3.4, 0), .30, **HD), Q.burghi(False, "lid")
    e, wh = Q.lorry(1.15)
    e2, wh2 = Q.lorry(1.15, True, 1)
    hl = [K.light("SPOT", (0, 0, 0), 60, (1, .84, .55), .1, angle=50) for _ in range(2)]
    for i, o in enumerate(hl):
        o.parent, o.location, o.rotation_euler = e, (-1.7, -.36 + .72 * i, .72), (0, PI / 2 - .10, 0)
        o.rotation_euler = (PI / 2 - .10, 0, PI / 2)

    def anim(t, lt, u):
        y = lerp(15.0, 1.2, u ** .9)
        e.location, e.rotation_euler = (1.25 + .9 * seg(u, .6, 1.) ** 2, y, 0), (0, 0, PI / 2 + .20 * seg(u, .6, 1.))
        e2.location, e2.rotation_euler = (-1.4, 13 + 5 * u, 0), (0, 0, -PI / 2)
        for w_ in wh:
            w_.rotation_euler.y = -(15 - y) / .39
        for w_ in wh2:
            w_.rotation_euler.y = -5 * u / .39
        bu(T, t, lt, b, -.80, 3.0, .15, wide=1., look=(.6 * math.sin(2.4 * t), .2), brow=-.3, tilt=.1 * math.sin(3 * t), arms=(.7, 1.5 + .2 * math.sin(6 * t)), blink=lt - 1.2)
        zi(T, t, z, (.34, -.24, 1.02, .3, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35 - .3 * u, brows=.6, blink=lt - 1.7)
        dolly(u, (-.35, -1.9, .75), (-.65, -.9, 1.05), (.35, 6.0, 1.45), (.15, 5.0, 1.25), 21, (-.05, .05))
        return {}
    return anim


def s_sixty(S, T):
    """A wall with sixty notches: Ziad's lamp runs along them and one after the other they begin to glitter; an old man of salt dust and pride leans on his pick beside it."""
    Q.city(.8, lamps=False)
    w_ = K.terrain("wll", Q.SALT(1), (7, 4), 150, lambda x, y: .16 * K.fbm(x * .9, y * .9, 5, 5))
    w_.rotation_euler, w_.location = (PI / 2, 0, 0), (0, 4.0, 1.8)
    N = []
    for i in range(60):
        g = i // 5
        x, zz = -1.62 + .27 * (g % 6) + .042 * (i % 5), 1.98 - .44 * (g // 6)
        if i % 5 == 4:
            o = box(glow("g_nt%d" % i, (1, .70, .26), .1), None, (x - .105, 3.80, zz), (.022, .03, .33), (0, .95, 0), .004)
        else:
            o = box(glow("g_nt%d" % i, (1, .70, .26), .1), None, (x, 3.80, zz), (.018, .03, .28), (0, .05 * math.sin(7 * i), 0), .004)
        N.append(o)
    z = Q.ziad((-2.15, 3.0, 0), .75, **HD)
    f = Q.miner(4, (1.05, 3.1, 0), -.35)
    p = K.empty("pck", (.62, 2.72, 0))
    K.tube("pck", [(0, 0, 0), (0, 0, 1.05)], .020, O.WOOD(1), p)
    K.tube("pck", [(-.28, 0, .95), (0, 0, 1.06), (.28, 0, .95)], .024, IRON(), p, [.3, 1.2, .3])
    l_ = K.light("SPOT", (-2, 2.2, 2.0), 60, (1, .82, .52), .1, angle=38)
    K.light("AREA", (.5, .2, 2.6), 60, (1, .82, .55), 1.2, (0, 3.4, 1.4)).visible_glossy = False
    ms = [o.active_material for o in N]

    def anim(t, lt, u):
        k = ease(seg(u, .10, .85)) * 61
        for i, m in enumerate(ms):
            OK.ES(m, .10 + 1.1 * (i < k) + 1.6 * max(0, 1 - abs(i - k) / 3))
        x = -1.6 + 1.5 * ((k % 30) / 30)
        l_.rotation_euler = (Vector((x, 3.8, 1.75)) - Vector((-2, 2.2, 2.0))).to_track_quat("-Z", "Y").to_euler()
        zi(T, t, z, (.44, -.42, 1.28 + .02 * math.sin(2 * t), .8, .1), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .5)), yaw=.10 - .3 * seg(u, .5, .7), pitch=-.04, brows=.5, blink=lt - 1.6)
        f.pose(t, look=(-.4, .2), wide=.2, brow=.4, yaw=.25, tilt=.04 * math.sin(2 * t), blink=lt - 1.1, a=(.24, -.24, .74), b=(-.36, -.34, .92))
        dolly(u, (-1.3, -.4, 1.35), (.05, -.2, 1.50), (-1.0, 3.6, 1.50), (-.25, 3.6, 1.55), 24, (-.03, .03))
        return {}
    return anim


def s_high(S, T):
    """Burghi leans back to see the ceiling, farther, farther, until his helmet falls off behind him; the camera falls with him and looks up: lamps, pillars, a roof of honey."""
    Q.city(1.1)
    b = Q.burghi(False, "none")
    h = Q.lid(None, (0, 0, 0), 1.18)
    h.name = "lidf"

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        bu(T, t, lt, b, .0, 3.0, 0, wide=.9, look=(0, .9 * k), brow=.8, nod=-.60 * k, tilt=.03 * math.sin(3 * t), arms=(.4 + .5 * k, .4 + .5 * k), blink=lt - 1.9)
        q = seg(lt, 1.15, 1.6)
        a = .60 * k
        x = Vector((0, 3.0 + .30 * math.sin(a) + .02, .62 + .27 * math.cos(a) + .02))
        h.location = x + Vector((0, 1.0 * q, .30 * math.sin(PI * q) - .62 * q * q))
        h.rotation_euler = (-.12 - a - 2.6 * q, .06, 0)
        dolly(u, (.55, .45, .50), (.35, .95, .30), (0, 3.0, .85), (0, 3.7, 2.35), 21, (.03, -.08), 17)
        return {}
    return anim


def s_house(S, T):
    """To measure the hall, a house grows in it: seven floors, one hops on top of the other, lamps on, the last one with a small flag just fits below the roof."""
    Q.city(1., xs=(-5.0, 5.0), h=7.6, w=2.2)
    z = Q.ziad((-1.75, 3.2, 0), .35, **HD)
    FL = []
    wl = [mat("g_hs%d" % i, c, .75, bump=.2, bscale=30) for i, c in enumerate(((.62, .24, .060), (.74, .52, .22), (.16, .27, .10)))]
    w = glow("g_win", (1, .64, .22), 1.3)
    H0 = .92
    for i in range(7):
        e = K.empty("flo", (1.0, 8.2, 0))
        box(wl[i % 3], e, (0, 0, H0 / 2), (3.0, 1.8, H0 - .06), bevel=.02)
        box(mat("g_cre", (.86, .78, .58), .7), e, (0, 0, H0 - .03), (3.14, 1.94, .07))
        for j in range(4):
            box(mat("g_cre", (.86, .78, .58), .7), e, (-1.08 + .72 * j, -.90, .46), (.42, .05, .54))
            box(w, e, (-1.08 + .72 * j, -.925, .46), (.32, .04, .44), bevel=0)
        FL.append(e)
    fg = K.empty("flg", (0, 0, H0), FL[-1])
    cyl(O.BRASS(), fg, (0, 0, .24), .02, .48)
    K.mesh("flg", [(.02, 0, .46), (.42, 0, .36), (.02, 0, .26)], [(0, 1, 2)], U.SAFF(), fg)
    pf = R.puff(40, 3, (.80, .62, .36))

    def anim(t, lt, u):
        zi(T, t, z, (.50, -.36, 1.30 + .35 * u, .9, .1), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .5)), yaw=.12 + .25 * seg(u, .3, .6), pitch=-.10 * u, brows=.6, blink=lt - 1.2)
        for i, e in enumerate(FL):
            k = seg(lt, .25 + .24 * i, .55 + .24 * i)
            e.location.z = i * H0 + 1.2 * (1 - ease(k)) * (k > 0) + 0.05 * math.sin(PI * seg(lt, .55 + .24 * i, .75 + .24 * i))
            e.scale = (max(.001, ease(min(1, 1.6 * k))),) * 3
        fg.children[1].rotation_euler.z = .2 * math.sin(6 * t)
        pf((1.0, 7.2, .1), seg(lt, .4, 1.4), 1.0)
        dolly(u, (-1.0, -2.0, .85), (-1.7, -2.6, 1.10), (.25, 6.0, 1.7), (.05, 6.0, 2.75), 20, (-.04, .02), 17)
        return {}
    return anim


def s_roof(S, T):
    """Burghi stands on a box and holds the ceiling up with both hands, to be on the safe side; salt dust trickles on his helmet and makes him blink."""
    Q.city(.9, h=1.72, lamps=False, xs=(-3.4, 3.4))
    K.light("AREA", (1.4, .6, 1.0), 60, (1, .80, .50), .8, (0, 2.6, 1.0)).visible_glossy = False
    K.light("POINT", (.0, 6.5, 1.2), 90, (1, .74, .40), .3)
    b = Q.burghi(False, "lid")
    box(O.WOOD(1), None, (0, 2.8, .20), (.8, .7, .40), bevel=.02)
    D = W.Dots(120, (.86, .72, .48), .1, "g_du")
    q = np.random.default_rng(2).random((120, 4))

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, 2.8, 0, z=.40, wide=.6 + .3 * math.sin(3 * t), look=(.3 * math.sin(1.7 * t), .8), brow=-.5, nod=-.10, tilt=.05 * math.sin(4 * t), arms=(2.75, 2.75), shake=.8, blink=(lt - .7) % .9)
        v = (q[:, 0] + .8 * t) % 1
        D.set(np.column_stack([-.5 + q[:, 1], 2.3 + .7 * q[:, 2], 1.65 - 1.6 * v * v]), .008 * (.4 + q[:, 3]))
        dolly(u, (-.75, .20, .62), (.35, .35, .85), (0, 2.7, 1.12), (0, 2.7, 1.16), 23, (.08, -.06))
        return {}
    return anim


def s_pillar(S, T):
    """Ziad lays his palm on a pillar as thick as a room; the camera goes round it and the bands of salt light up in the lamp like slices of honey cake."""
    Q.city(.9, xs=(-5.6, 5.2))
    E = Q.pillar((.75, 4.6, 0), 2.2, 6., 11)
    z = Q.ziad((-.72, 3.15, 0), .30, **HD)
    l_ = K.light("SPOT", (-.6, 1.4, 1.5), 80, (1, .80, .46), .15, angle=42)
    gl = W.Dots(70, (1, .84, .50), 2., "g_gl")
    q = np.random.default_rng(6).random((70, 3))

    def anim(t, lt, u):
        zi(T, t, z, (.46, -.44, 1.32, 1.0, .1), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .5)), yaw=.35 - .55 * seg(u, .45, .7), brows=.7, blink=lt - 1.)
        l_.rotation_euler = (Vector((.6, 3.6, lerp(.8, 3.2, u))) - l_.location).to_track_quat("-Z", "Y").to_euler()
        P_ = np.column_stack([-.35 + 2.2 * q[:, 0], 3.40 + 0 * q[:, 0], .3 + 4 * q[:, 1]])
        gl.set(P_, .010 * np.maximum(0, np.sin(3 * t + 40 * q[:, 2])) ** 6)
        dolly(u, (-1.9, .0, 1.0), (.55, -.35, 1.35), (.05, 3.8, 1.35), (.25, 3.8, 1.65), 22, (-.05, .05))
        return {}
    return anim


def s_drop(S, T):
    """One drop grows on the ceiling, big as a pear in the picture, with the lamps upside down in it; it lets go, falls and falls... and hits Burghi on the nose."""
    Q.city(1.)
    b = Q.burghi(False, "lid")
    dr = K.prim("uv_sphere", "drp", K.pbr("g_wat", (.62, .78, .50), .03, coat=1., alpha=.55), None, loc=(0, 0, -9), radius=1., segments=60, ring_count=40)
    st = [K.tube("stl", [(x, y, 6.2), (x + .01, y, 5.7), (x, y, 5.7 - h)], .09, Q.SALT(1), None, [1.6, .8, .15]) for x, y, h in ((0, 2.7, .3), (.55, 3.3, .2), (-.6, 3.1, .12), (.2, 3.9, .3))]
    st[0].data.bevel_depth *= 1.1
    sp = U.spray(70, 8)

    def anim(t, lt, u):
        g = ease(seg(lt, 0, .7))
        a = max(0, lt - .75)
        z = max(.92, 5.36 - 4.9 * a * a * 1.1)
        hit = a > .905
        dr.location = (0, 2.66, z if not hit else -9)
        s = .055 * (.3 + .7 * g)
        dr.scale = (s, s, s * (1.35 if a <= 0 else 1.1))
        sp(a - .905, (0, 2.62, .95), 1.4, .8, r=.02)
        k = 1 if hit else 0
        bu(T, t, lt, b, 0, 3.0, 0, wide=1. - .3 * k, look=(0, .9 * (1 - k)), brow=-.8, nod=-.30 * (1 - k) + .05, tilt=.12 * math.sin(20 * t) * k * math.exp(-3 * max(0, a - .9)), arms=(.4 + 1. * k, .4 + 1. * k), blink=9 if not hit else a - .905)
        v = ease(seg(a, 0, .9))
        cam((lerp(.10, .55, v), lerp(1.75, .55, v), z + .02), (0, lerp(2.7, 2.9, v), z + .10 * (1 - v)), lerp(32, 24, v), roll=.06 * (1 - v))
        return {}
    return anim


def s_layers(S, T):
    """A model of the whole thing on a turntable: on top the green lake sleeps and breathes, under it a thin crust, under that the lit city on its small pillars; the crust sags a little with every breath."""
    P.air("daw39", .55)
    key(.9, (0, 3.2, 1.))
    E = K.empty("mdl", (0, 3.6, 0))
    w = 1.35
    box(Q.SALT(0), E, (0, 0, .08), (2 * w, 1.9, .16), bevel=.02)
    for i in range(5):
        for j in range(3):
            o = box(Q.SALT(1), E, (-1.1 + .55 * i, -.62 + .62 * j, .42), (.17, .17, .52), bevel=.012)
            o.name = "mpl"
    LP = glow("g_mlp", (1, .72, .30), 3.0)
    for i in range(4):
        for j in range(3):
            ball(LP, E, (-.82 + .55 * i, -.78 + .62 * j, .60), .022)
    for i in range(2):
        K.light("POINT", (-.6 + 1.2 * i, 3.2, .45), 10, (1, .72, .34), .1)
    lo, wh = Q.lorry(.10)
    lo.parent = E
    n = 60
    X, Y = np.meshgrid(np.linspace(-w, w, n), np.linspace(-.95, .95, 40))
    cr = K.mesh("crs", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n, 40), Q.SALT(2), E)
    cr.modifiers.new("s", "SOLIDIFY").thickness = .16
    wt = K.mesh("wtr", np.stack([X * .97, Y * .97, 0 * X], -1).reshape(-1, 3), OK.grid(n, 40), Q.LAKE(), E)
    wt.modifiers.new("s", "SOLIDIFY").thickness = .24
    for i in range(6):
        Q.tree((-1.2 + .48 * i, .86, 1.10), .42, i, E, False)
    ld = [K.tube("lid", [(x + .16 * a, -.55 - .06 * (1 - a * a), 1.22) for a in np.linspace(-1, 1, 12)], .014, mat("g_ink", (.012, .040, .026), .5), E) for x in (-.32, .32)]
    bt = L.canoe(.12, 1, False)
    bt.parent = E

    def anim(t, lt, u):
        br = .5 + .5 * math.sin(1.9 * t)
        d = np.exp(-(X / .9) ** 2 - (Y / .7) ** 2)
        A.put(cr, np.stack([X, Y, .84 - .035 * br * d], -1).reshape(-1, 3))
        A.put(wt, np.stack([X * .97, Y * .97, 1.09 + .045 * br * d + .006 * np.sin(9 * X + 3 * t)], -1).reshape(-1, 3))
        for o in ld:
            o.location.z = .045 * br - .08
        lo.location = (.8 - .45 * lt % 1.6, -.32, .16)
        bt.location = (.55, -.05, 1.12 + .045 * br)
        E.rotation_euler.z = lerp(-.28, .30, u)
        dolly(u, (-.9, .10, 2.75), (.5, .0, 1.15), (0, 3.4, .75), (0, 3.4, .62), 24, (.04, -.04))
        return {}
    return anim


def s_who(S, T):
    """Burghi with a drawing board and a pencil: his plan of the house is a lake on toothpicks; the plan holds one second, then the toothpicks fold. He looks at us."""
    Q.city(.9)
    b = Q.burghi(False, "lid")
    E = K.empty("tmd", (.0, 2.15, .50))
    cyl(O.WOOD(1), E, (0, 0, -.27), .36, .5, n=60, bevel=.02)
    T_ = []
    for i in range(7):
        a = 2 * PI * i / 7
        T_.append(cyl(mat("g_tpk", (.80, .60, .30), .8), E, (.18 * math.cos(a), .14 * math.sin(a), .12), .007, .24, n=12))
    pl = K.empty("bwl", (0, 0, .24), E)
    V.lathe("bwl", [(0, 0), (.13, .0), (.24, .05), (.27, .11), (.255, .11), (.225, .06), (0, .02)], mat("g_cre", (.86, .78, .58), .7), pl, n=80)
    V.lathe("bwl", [(0, .085), (.246, .085)], Q.LAKE(), pl, n=60)
    dk = O.duck(.35)
    dk.parent, dk.location = pl, (.05, 0, .09)
    sp = U.spray(120, 9)

    def anim(t, lt, u):
        f = ease(seg(lt, 1.05, 1.35))
        for i, o in enumerate(T_):
            o.rotation_euler = (0, 1.4 * f, .9 * i)
            o.location.z = .12 - .10 * f
        pl.location, pl.rotation_euler = (.03 * f, 0, .24 - .225 * f), (.0, .12 * f + .02 * math.sin(9 * t) * (1 - f), .3 * f)
        sp(lt - 1.3, (0, 2.10, .60), 1.3, .7, r=.02)
        bu(T, t, lt, b, 0, 2.95, 0, wide=.5 + .5 * f, look=(0, -.6 + .7 * ease(seg(lt, 1.5, 1.7))), brow=.7 - 1.5 * f, nod=.12 * (1 - f), tilt=.12 * f, arms=(1.0 + .9 * f, 1.0 + .9 * f), blink=lt - 1.75)
        dolly(u, (-.55, .05, 1.10), (.15, .40, .95), (0, 2.5, .72), (0, 2.6, .82), 24, (-.04, .03))
        return {}
    return anim
