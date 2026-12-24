"""FILM 36, scene 12: goodbye, Mumu.

Lines: 0 Z when we learned of it, we looked with every telescope! | 1 B how long had we? | 2 Z a few weeks. its light was getting weaker every night | 3 B I can still see it! no... that is a fly | 4 Z and at the beginning of January it was gone from our strongest eyes | 5 B where is it now? | 6 Z it has passed Neptune, the last of the planets | 7 B let us catch it! I'll pump up my wheel! | 8 Z scientists did think of that! but it is faster than every ship that left our house | 9 B goodbye, Mumu"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import radar as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from radar import Mumu, Radar, Round, Siren, Ticket, Trail, key, road
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Space.com"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_all)), dict(t0=w(1) - .3, f=live(s_howlong)), dict(t0=w(2) - .3, f=live(s_weeks)), dict(t0=w(3) - .3, f=live(s_fly)),
            dict(t0=w(4) - .3, f=live(s_gone)), dict(t0=w(5) - .3, f=live(s_wherenow)), dict(t0=w(6) - .3, f=live(s_neptune)), dict(t0=w(7) - .3, f=live(s_pump)),
            dict(t0=w(8) - .3, f=live(s_faster)), dict(t0=w(9) - .3, f=live(s_bye))]


def scope(s=1., c=0):
    """A small brass telescope on three legs. Returns (E, tube)."""
    E = K.empty("tsc", (0, 0, 0))
    E.scale = (s,) * 3
    for a in (.5, 2.6, 4.7):
        K.tube("tsc", [(.28 * math.cos(a), .28 * math.sin(a), 0), (0, 0, .78)], .020, O.WOOD(1), E)
    H_ = K.empty("tsh", (0, 0, .82))
    H_.parent = E
    m = [K.pbr("q_ts0", (.03, .24, .18), .3, coat=.8), K.pbr("q_ts1", (.50, .13, .03), .3, coat=.8), R.GOLD()][c % 3]
    cyl(m, H_, (0, 0, .16), .068, .62)
    cyl(R.GOLD(), H_, (0, 0, .49), .082, .07)
    cyl(R.GOLD(), H_, (0, 0, -.18), .040, .14)
    cyl(K.pbr("q_lns", (.10, .40, .30), .04, coat=1.), H_, (0, 0, .528), .070, .006)
    return E, H_


def aim(H_, p, q):
    H_.rotation_euler = (Vector(q) - Vector(p)).to_track_quat("Z", "Y").to_euler()


def bridge(y=3.0):
    """A stone bridge with a rail over the last lane."""
    st = K.pbr("q_brg", (.20, .16, .10), .9, bump=.6, bscale=10)
    box(st, None, (0, y + .5, -.10), (14, 2.6, .20), bevel=.02)
    for i in range(19):
        x = -5.4 + .6 * i
        V.lathe("bls", [(.06, 0), (.045, .10), (.075, .26), (.045, .44), (.06, .54)], st, None, n=20).location = (x, y + 1.55, 0)
    box(st, None, (0, y + 1.55, .58), (14, .20, .09), bevel=.02)


def s_all(S, T):
    """With every telescope: two dozen brass telescopes on a hill bridge turn at once towards one point: a wave of glints; Ziad runs his arm along."""
    ST = O.stars(1000, 71, 70, 1.5, up=True)
    P.air("nit36", 1.1)
    bridge()
    key(1.1)
    TG = Vector((3.4, 26, 13))
    d = ball(glow("q_dt5", (1, .72, .30), 4), None, tuple(TG), (.10,) * 3)
    SC = []
    r = random.Random(2)
    for i in range(15):
        j = i % 2
        E, H_ = scope(.80 + .22 * r.random(), i)
        p = (-2.55 + .37 * i, 3.75 - .62 * j, 0)
        if abs(p[0] + .95) < .35 and j:
            p = (p[0], 3.95, 0)
        E.location = p
        SC.append((H_, Vector(p) + Vector((0, 0, .8)), r.uniform(-1, 1), r.random()))
    z = R.ziad((-.98, 2.55, 0), .55)

    def anim(t, lt, u):
        ST(t)
        for i, (H_, p, a, b_) in enumerate(SC):
            k = ease(seg(u, .10 + .026 * i, .28 + .026 * i))
            q0 = p + Vector((3 * a, 2.0, 1.0 + 2 * b_))
            aim(H_, p, q0.lerp(TG, k * 1.0) if k else q0)
        d.scale = (.10 * (1 + .2 * math.sin(5 * t)),) * 3
        zi(T, t, z, (.50, -.14, 1.55, .3, .1), (-.40, -.22, 1.05, .9, 0), ease(seg(u, .15, .35)), yaw=.42, pitch=-.16, brows=.7, blink=lt - 1.6)
        dolly(u, (.55, -.85, 1.05), (-.35, -.95, 1.50), (.0, 3.4, 1.15), (.10, 3.6, 1.32), 21, (.05, -.05))
        return {}
    return anim


def s_howlong(S, T):
    """How long had we? Burghi turns a sand glass over that is higher than he is; the sand runs fast."""
    ST = O.stars(700, 72, 70, 1.4, up=True)
    road()
    key(1.1)
    b = R.burghi()
    E = K.empty("sgl", (.62, 2.35, .80))
    g = K.pbr("q_jar", (.10, .30, .22), .06, alpha=.28, coat=1.)
    V.lathe("sgl", [(.26, -.62), (.28, -.45), (.20, -.18), (.03, 0), (.20, .18), (.28, .45), (.26, .62)], g, E, n=70)
    for z_ in (-.66, .66):
        cyl(O.WOOD(1), E, (0, 0, z_), .36, .07)
    for a in (.5, 2.6, 4.7):
        cyl(R.GOLD(), E, (.32 * math.cos(a), .32 * math.sin(a), 0), .018, 1.3)
    sd = K.pbr("q_snd", (.66, .38, .10), .9, bump=.4, bscale=90)
    top, bot = V.lathe("sd1", [(0, .02), (.17, .16), (.245, .40), (0, .40)], sd, E, n=50), V.lathe("sd2", [(.25, 0), (.24, .10), (.10, .20), (0, .26)], sd, E, n=50)
    st = cyl(sd, E, (0, 0, -.22), .008, .44)

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .0, .28))
        E.rotation_euler = (0, PI * (1 - k), 0)
        f = seg(u, .26, 1.)
        top.scale = (max(.05, 1 - .75 * f),) * 3
        bot.scale = (1, 1, max(.02, f))
        bot.location = (0, 0, -.62)
        st.location.z = -.22 if f > 0 else 60
        bu(T, t, lt, b, -.35, 2.45, .35, z=.02, look=(.8, .2 - .6 * f), wide=1. + .3 * f, brow=.6 - 1.1 * f, tilt=.08, yaw=.2, arms=(.6, 2.0 - .7 * k), blink=lt - 1.)
        dolly(u, (-.35, -.65, 1.05), (.25, -.60, 1.15), (.08, 2.4, .95), (.12, 2.4, .95), 22, (.05, -.05))
        return {}
    return anim


def s_weeks(S, T):
    """A few weeks; its light weaker every night: a string of little lanterns between two poles, one for each night: the first bright, every next one weaker, the last nearly out; the dot above goes with them."""
    ST = O.stars(800, 73, 70, 1.3, up=True)
    P.air("nit36", 1.)
    bridge()
    key(.8)
    for x in (-2.3, 2.4):
        cyl(R.IRON(), None, (x, 3.6, 1.0), .03, 2.0)
    n = 12
    q = np.linspace(0, 1, n + 2)
    pts = [(float(-2.3 + 4.7 * a), 3.6, float(1.92 - .34 * math.sin(PI * a))) for a in q]
    K.tube("lst", pts, .010, R.IRON(), None)
    LN = []
    for i, p in enumerate(pts[1:-1]):
        f = (1 - i / (n - 1)) ** 1.5
        E = K.empty("lt2", p)
        V.lathe("lt2", [(.02, -.05), (.075, -.09), (.085, -.18), (.06, -.27), (0, -.28)], K.pbr("q_ln2%d" % i, (.62, .30, .07), .4, alpha=.75, emit=(1, .56, .13), es=.03 + 3.0 * f), E, n=30)
        cyl(R.GOLD(), E, (0, 0, -.045), .035, .03)
        l_ = K.light("POINT", (p[0], p[1] - .2, p[2] - .25), 9 * f, (1, .62, .24), .08)
        l_.visible_glossy = False
        LN.append(E)
    z = R.ziad((-1.05, 2.55, 0), .55)
    d = ball(glow("q_dt5", (1, .72, .30), 4), None, (0, 0, 0), (.05,) * 3)

    def anim(t, lt, u):
        ST(t)
        for i, E in enumerate(LN):
            E.rotation_euler = (.10 * math.sin(1.4 * t + .6 * i), .06 * math.sin(1.1 * t + i), 0)
        d.location = (lerp(-1.2, 2.3, u), 9, lerp(3.6, 4.4, u))
        d.scale = (.075 * (1 - .85 * u) * (1 + .15 * math.sin(6 * t)),) * 3
        zi(T, t, z, (.52, -.22, lerp(1.35, 1.15, u), .3, .1), (-.40, -.22, 1.05, .9, 0), 1, yaw=.42 - .1 * u, pitch=-.08, brows=.0, blink=lt - 1.8)
        dolly(u, (-.75, -.75, 1.15), (.65, -.70, 1.25), (-.45, 3.2, 1.28), (.45, 3.2, 1.30), 22, (.04, -.05))
        return {}
    return anim


def s_fly(S, T):
    """I can still see it! no, that is a fly: Burghi at the telescope; a fly walks over the great front lens; he finds out, flaps with his hand; the fly sits on his whistle."""
    ST = O.stars(600, 74, 70, 1.4, up=True)
    P.air("nit36", 1.)
    bridge()
    key(1.1)
    E, H_ = scope(1.25, 0)
    E.location = (.30, 2.55, 0)
    aim(H_, (0, 0, 0), (1.0, -.9, .55))
    b = R.burghi()
    f = K.empty("fly", (0, 0, 0))
    bk = K.pbr("q_fly", (.02, .035, .03), .3, coat=1.)
    ball(bk, f, (0, 0, 0), (.026, .017, .016))
    ball(K.pbr("q_fle", (.45, .08, .02), .2, coat=1.), f, (.026, 0, .003), (.012, .014, .012))
    WG = [ball(K.pbr("q_flw", (.55, .80, .66), .2, alpha=.4), f, (-.016, k * .018, .014), (.024, .012, .002)) for k in (-1, 1)]

    def anim(t, lt, u):
        ST(t)
        ax = Vector((1.0, -.9, .55)).normalized()
        c = Vector((.30, 2.55, 1.025)) + ax * .675
        s1, s2 = ax.cross(Vector((0, 0, 1))).normalized(), ax.cross(ax.cross(Vector((0, 0, 1)))).normalized()
        k = seg(u, .60, .85)
        a = 2.2 * t
        on = c + s1 * .045 * math.cos(a) + s2 * .04 * math.sin(1.3 * a)
        w = Vector((-.14 + .5 * math.sin(PI * k * 2) * (1 - k), 2.02, 1.12 + .35 * math.sin(PI * k)))
        f.location = on if k <= 0 else on.lerp(w, ease(k))
        f.rotation_euler = (0, -.5, a) if k <= 0 else (.4 * math.sin(20 * t), 0, 3 * k)
        for i, o in enumerate(WG):
            o.rotation_euler = ((i * 2 - 1) * (.2 + .9 * abs(math.sin(40 * t)) * (0 < k < 1)), 0, 0)
        bu(T, t, lt, b, -.32, 2.55, .40 if u < .6 else .1, z=.18, look=(.7, .1) if u < .6 else (0, -.5), wide=1.0 + .4 * (u > .6), brow=.9 if u < .55 else -.6, tilt=.12 * (u < .6), yaw=.15, arms=(.6, 1.6 + .5 * math.sin(12 * t) * (.55 < u < .8)), blink=9)
        dolly(u, (.45, -.30, 1.15), (-.15, -.15, 1.25), (.10, 2.4, 1.14), (.02, 2.4, 1.15), 23, (-.05, .05))
        return {}
    return anim


def s_gone(S, T):
    """At the beginning of January it was gone from our strongest eyes: a telescope in space, a long silver... a brass tube with two sails, looks after it; in its round eye the dot goes smaller, out."""
    P.air("blk36", 1.)
    ST = O.stars(1100, 75, 60, 1.4)
    key(1.1, (0, 3, 1.2))
    E = K.empty("hst", (-.35, 3.6, 1.15))
    sk = K.pbr("q_hst", (.55, .46, .30), .28, metal=.7, bump=.15, bscale=18)
    cyl(sk, E, (-.15, 0, 0), .36, 1.45, (0, PI / 2, 0))
    cyl(sk, E, (-1.05, 0, 0), .44, .55, (0, PI / 2, 0))
    for x in (-1.32, -.78, .10, .57):
        ring(R.GOLD(), E, (x, 0, 0), .445 if x < -.5 else .365, .018, (0, PI / 2, 0))
    cyl(K.pbr("q_hol", (.004, .006, .006), 1.), E, (.578, 0, 0), .33, .01, (0, PI / 2, 0))
    ld = K.empty("hld", (.58, 0, .36))
    ld.parent = E
    cyl(sk, ld, (.0, 0, .34), .36, .02, (0, PI / 2, 0))
    ld.rotation_euler = (0, .5, 0)
    pn, gd = K.pbr("q_pnl", (.02, .13, .12), .15, coat=1.), R.GOLD()
    for k in (-1, 1):
        cyl(R.IRON(), E, (-.30, k * .62, 0), .018, .6, (PI / 2, 0, 0))
        for i in range(2):
            box(pn, E, (-.30, k * (1.05 + .52 * i), 0), (.95, .48, .02), bevel=.004)
            box(gd, E, (-.30, k * (1.05 + .52 * i), 0), (1.0, .02, .03), bevel=0)
    d = ball(glow("q_dt5", (1, .72, .30), 4), None, (0, 0, 0), (.03,) * 3)

    def anim(t, lt, u):
        ST(t)
        E.rotation_euler = (.65 + .04 * math.sin(.7 * t), -.30, -.10 + .10 * u)
        d.location = (lerp(1.05, 1.9, u), lerp(3.6, 9, u), lerp(1.55, 2.5, u))
        d.scale = (.045 * (1 - seg(u, .1, .85)) ** 1.2 * (1 + .25 * math.sin(7 * t)) + .00001,) * 3
        dolly(u, (.45, -.55, 1.45), (-.35, -.75, 1.10), (.0, 3.4, 1.18), (.12, 3.4, 1.28), 23, (.05, -.05))
        return {}
    return anim


def s_wherenow(S, T):
    """Where is it now? Burghi unrolls a street map as wide as the bridge; it is not on it; he turns the map upside down."""
    ST = O.stars(700, 76, 70, 1.4, up=True)
    P.air("nit36", 1.)
    bridge()
    key(1.1)
    b = R.burghi()
    E = K.empty("map", (0, 0, 0))
    n = 40
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, 14))
    mp = K.mesh("map", np.stack([.62 * a, .05 * np.sin(5 * a), .36 * c], -1).reshape(-1, 3), OK.grid(n, 14), R.CREAM(), E)
    mp.modifiers.new("t", "SOLIDIFY").thickness = .004
    cs = [(.45, .12, .025), (.55, .36, .08), (.03, .24, .18)]
    for i in range(7):
        r_ = .05 + .043 * i
        K.tube("mpl", [(1.55 * r_ * math.cos(q), .05 * math.sin(5 * 1.55 * r_ * math.cos(q) / .62) - .010, r_ * math.sin(q)) for q in np.linspace(0, 2 * PI, 40)], .005, K.pbr("q_mp%d" % (i % 3), cs[i % 3], .7), E)
    ball(K.pbr("q_mp1", cs[1], .7), E, (0, -.012, 0), (.032, .008, .032))

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .45, .62))
        E.location = (.02, 1.85, .72 + .10 * math.sin(PI * k))
        E.rotation_euler = (-.18, PI * k + .04 * math.sin(3 * t), 0)
        bu(T, t, lt, b, .0, 2.25, .0, z=.06, look=(.7 * math.sin(3.2 * t), -.7), wide=1.0, brow=.9 * math.sin(2 * t), tilt=.12 * math.sin(1.7 * t) + .25 * math.sin(PI * k), nod=.05, arms=(1.35 + .5 * math.sin(PI * k), 1.35 + .5 * math.sin(PI * k)), blink=lt - 1.6)
        dolly(u, (.40, -.55, 1.15), (-.30, -.50, 1.25), (0, 2.2, 1.0), (0, 2.2, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_neptune(S, T):
    """It has passed Neptune, the last of the planets: a deep jade giant with thin cloud lines fills half the view, one small moon; far behind it the stone, tiny, goes on into the dark; behind us the Sun is only a spark."""
    P.air("blk36", .9)
    ST = O.stars(1100, 77, 60, 1.4)
    pl = K.prim("uv_sphere", "npt", K.pbr("q_npt", (.015, .16, .19), .55, col2=(.03, .27, .27), cscale=1.3, coat=.3), None, scale=(1.9,) * 3, segments=128, ring_count=64)
    pl.location = (-1.35, 6.2, .95)
    r = np.random.default_rng(3)
    for i in range(9):
        la, a0, w = r.uniform(-.7, .9), r.uniform(-2.6, -.6), r.uniform(.3, .8)
        q = np.linspace(a0, a0 + w, 24)
        c = K.tube("npc", [(1.35 * 0 + 1.905 * math.cos(la) * math.cos(a), 1.905 * math.cos(la) * math.sin(a), 1.905 * math.sin(la) + .015 * math.sin(9 * a)) for a in q], .016, K.pbr("q_npc", (.55, .72, .62), .8, alpha=.7), None, [.1] + [1] * 22 + [.1])
        c.parent = pl
        c.matrix_parent_inverse.identity()
        c.scale = (1 / 1.9,) * 3
    K.light("AREA", (-5, 1.5, 4), 1000, (1, .84, .60), 1.2, (-1.35, 6.2, .95)).visible_glossy = False
    K.light("AREA", (4, 4, -1), 160, (.40, 1, .76), 1.2, (-1.35, 6.2, .95)).visible_glossy = False
    mo = ball(K.pbr("q_mo2", (.38, .30, .20), .9, bump=.7, bscale=9), None, (0, 0, 0), (.13,) * 3)
    m = Mumu("cigar", .26)
    rim((1, 5, 1.6), 1.2)

    def anim(t, lt, u):
        ST(t)
        pl.rotation_euler = (.35, .2, .07 * lt)
        a = .25 * t + 1.0
        mo.location = (-1.35 + 2.7 * math.cos(a), 6.2 + 1.4 * math.sin(a), 1.35 + .4 * math.sin(a))
        m.E.location = (lerp(.35, 2.0, u), lerp(4.2, 10, u), lerp(1.25, 2.3, u))
        m.E.rotation_euler = (.5 * t, .2 * t, .6)
        dolly(u, (.65, -.55, 1.15), (-.25, -.85, 1.40), (.0, 5, 1.20), (.15, 5, 1.32), 23, (.05, -.06))
        return {}
    return anim


def rim(p, k=1.):
    a = K.light("AREA", (p[0] - 1.8, p[1] - 1.8, p[2] + .9), 45 * k, (1, .80, .50), .6, p)
    a.visible_glossy = False


def s_pump(S, T):
    """Let us catch it! I'll pump up my wheel: he works a hand pump; the wheel swells to a balloon and lifts him; it whistles off sideways."""
    ST = O.stars(700, 78, 70, 1.4, up=True)
    P.air("nit36", 1.)
    bridge()
    key(1.1)
    b = R.burghi()
    PM = K.empty("pmp", (.78, 2.35, 0))
    cyl(R.SAFF(), PM, (0, 0, .28), .065, .52)
    cyl(R.IRON(), PM, (0, 0, .03), .15, .04)
    hd = K.empty("phd", (0, 0, .5))
    hd.parent = PM
    cyl(R.IRON(), hd, (0, 0, .12), .016, .5)
    cyl(O.WOOD(1), hd, (0, 0, .38), .028, .34, (0, PI / 2, 0))
    ho = K.tube("hos", [(.72, 2.35, .08), (.5, 2.15, .04), (.25, 2.2, .06), (.05, 2.35, .16)], .014, R.IRON(), None)
    BL = ball(K.pbr("q_bln", (.030, .045, .042), .35, coat=.8), None, (0, 0, -60), (.1,) * 3)

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .10, .74))
        p = abs(math.sin(5.5 * t)) * (u < .74)
        hd.location.z = .42 + .26 * p
        go = seg(u, .80, 1.)
        r_ = .16 + .24 * k * (1 - .8 * go)
        x = -.10 + (-1.6 * go ** 2 + .12 * math.sin(30 * t) * (go > 0)) * (go > 0)
        zz = r_ + .3 * math.sin(PI * go)
        BL.location, BL.scale = (x, 2.40, zz), (r_, r_ * .92, r_)
        ho.location.z = 0 if go <= 0 else -60
        bu(T, t, lt, b, x, 2.45, .3 + 5 * go, z=zz + r_ - .30, look=(.6, -.3), wide=1.0 + .5 * (u > .7), brow=.9 - 1.6 * (u > .72), tilt=.05 * math.sin(11 * t) + .5 * go, arms=(.8, 1.1 + .7 * p), blink=9)
        dolly(u, (-.45, -.95, 1.0), (.40, -1.05, 1.25), (.10, 2.5, .95), (.05, 2.5, 1.12), 21, (.06, -.06))
        return {}
    return anim


def s_faster(S, T):
    """Faster than every ship that left our house: a race track of light between stars: three small brass ships with sails of flame, and the stone without anything goes past them all."""
    P.air("blk36", 1.)
    ST = O.stars(1100, 79, 60, 1.3)
    key(1.1, (0, 3.4, 1.1))
    SH = []
    for i in range(3):
        E = K.empty("shp", (0, 0, 0))
        c = [(.03, .24, .18), (.55, .36, .08), (.45, .12, .025)][i]
        V.lathe("shp", [(0, .42), (.05, .34), (.10, .12), (.10, -.18), (.07, -.26), (0, -.26)], K.pbr("q_sh3%d" % i, c, .3, coat=.8), E, n=40).rotation_euler = (0, PI / 2, 0)
        cyl(R.CREAM(), E, (.02, -.095, .02), .032, .02, (PI / 2, 0, 0))
        for a in (0, 2.1, 4.2):
            K.mesh("shf", [(-.10, .09 * math.sin(a), .09 * math.cos(a)), (-.30, .24 * math.sin(a), .24 * math.cos(a)), (-.25, .07 * math.sin(a), .07 * math.cos(a))], [(0, 1, 2)], R.GOLD(), E).modifiers.new("t", "SOLIDIFY").thickness = .012
        SH.append((E, R.Trail(170, (1, .56, .16), 2.2, 30 + i, "sf%d" % i)))
    m = Mumu("cigar", .42)

    def anim(t, lt, u):
        ST(t)
        for i, (E, TR) in enumerate(SH):
            p = Vector((-.10 + .32 * (1 - i) + .06 * math.sin(3 * t + 2 * i) - .55 * seg(u, .3, 1.), 3.1 + .55 * i, .62 + .42 * i + .02 * math.sin(4 * t + i)))
            E.location, E.rotation_euler = p, (.1 * math.sin(3 * t + i), .02 * math.sin(20 * t), .04)
            TR.set(p - Vector((.26, 0, 0)), (1, 0, 0), .55 + .1 * math.sin(17 * t + i), .05, .8)
        x = lerp(-3.2, 2.6, seg(u, .12, 1.) ** 1.15)
        m.E.location, m.E.rotation_euler = (x, 2.75, 1.78), (.9 * t, .05, .05)
        dolly(u, (-.35, -.65, 1.05), (.25, -.85, 1.30), (0, 3.2, 1.15), (.05, 3.2, 1.18), 22, (.05, -.06))
        return {}
    return anim


def s_bye(S, T):
    """Goodbye, Mumu: from behind: Burghi alone at the rail of the bridge under the whole sky, waves with one small lantern: left, right; one star answers."""
    ST = O.stars(1600, 80, 80, 1.6, up=True)
    P.air("nit36", 1.15)
    bridge()
    key(.8, (0, 3.4, 1.))
    b = R.burghi()
    lp = M.lamp((0, 0, 0), .75, 60)
    d = ball(glow("q_dt5", (1, .72, .30), 4), None, (1.7, 20, 8.6), (.06,) * 3)
    cp = K.light("AREA", (1.6, 1.2, 2.6), 40, (1, .78, .48), .8, (0, 3.6, 1.0))
    cp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        s = math.sin(2.2 * t)
        E = lp[0] if isinstance(lp, tuple) else lp
        E.location = (.62 + .16 * s, 3.45, 1.22 - .05 * s * s)
        E.rotation_euler = (0, .3 * s, 0)
        d.scale = (.055 * (.5 + .5 * abs(math.sin(2.2 * t))) * (1 - .6 * u),) * 3
        bu(T, t, lt, b, -.02, 3.6, PI - .25, z=.06, look=(0, .6), wide=.6, brow=-.3, tilt=.08 * s, arms=(2.2 + .3 * s, .4), blink=9)
        dolly(u, (-.25, -.25, 1.15), (.15, -1.05, 1.60), (.10, 3.6, 1.15), (.22, 4, 1.55), 21, (.03, -.03))
        return {}
    return anim
