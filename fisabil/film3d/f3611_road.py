"""FILM 36, scene 11: the long road.

Lines: 0 B how was the road? | 1 Z dark. no sound in it, no warmth | 2 B how long did it walk alone? | 3 Z nobody knows. maybe hundreds of millions of years | 4 B and it did not find one window with light? | 5 Z then it saw a small light that grows and grows: it was our Sun! | 6 B so it sat near the fire for a little... | 7 Z yes. nearer to it than Mercury! | 8 B and I wrote it a fine..."""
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
SOURCES = [(3, 3, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_road)), dict(t0=w(1) - .3, f=live(s_dark)), dict(t0=w(2) - .3, f=live(s_alone)), dict(t0=w(3) - .3, f=live(s_ages)),
            dict(t0=w(4) - .3, f=live(s_window)), dict(t0=w(5) - .3, f=live(s_grows)), dict(t0=w(6) - .3, f=live(s_fire)), dict(t0=w(7) - .3, f=live(s_near)),
            dict(t0=w(8) - .3, f=live(s_torn))]


def rim(p, k=1.):
    """A thin honey edge and a weak jade fill for a lonely thing in the dark."""
    a = K.light("AREA", (p[0] + 1.6, p[1] + 1.4, p[2] + .9), 45 * k, (1, .72, .38), .5, p)
    b = K.light("AREA", (p[0] - 1.8, p[1] - 1.6, p[2] + .8), 13 * k, (.40, 1, .76), .8, p)
    a.visible_glossy = b.visible_glossy = False


def s_road(S, T):
    """How was the road? Burghi lies on his back on the roof of his glass box, looks into the night; the lamp of the kiosk below him glows."""
    ST = O.stars(1300, 61, 70, 1.6, up=True)
    road()
    key(.7, (0, 3, 1.2))
    R.kiosk((0, 3.3, 0), .15, 1., 60)
    b = R.burghi()

    def anim(t, lt, u):
        ST(t)
        bu(T, t, lt, b, .0, 3.15, .25, z=1.98, look=(.5, .95), wide=.7, brow=.35, tilt=.10 + .03 * math.sin(1.3 * t), nod=-.22, arms=(.5, .5), blink=lt - 1.3)
        dolly(u, (-.75, -.75, 1.30), (.45, -1.15, 1.75), (.0, 3.2, 1.75), (.05, 3.2, 1.95), 21, (.05, -.05))
        return {}
    return anim


def s_dark(S, T):
    """Dark, no sound, no warmth: only the stone, one thin edge of light on it; it turns very slowly and frost grows along its ridge."""
    P.air("blk36", .55)
    ST = O.stars(500, 62, 60, .9)
    m = Mumu("cigar", .85)
    rim((.1, 3.3, 1.2), 1.1)
    n = 1300
    v = np.array([p.co[:] for p in m.o.data.vertices])
    r = np.random.default_rng(4)
    j = r.integers(0, len(v), n)
    D = W.Dots(n, (.55, .90, .74), .5, "fro")
    ph = (v[j, 0] / .9 + 1) / 2 + .15 * r.random(n)
    sz = r.random(n)

    def anim(t, lt, u):
        ST(t)
        m.E.location, m.E.rotation_euler = (.1, 3.3, 1.2), (.16 * t, .10, .22 + .05 * t)
        a, b_, c = m.E.rotation_euler
        ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b_), math.sin(b_), math.cos(c), math.sin(c)
        M_ = np.array([[cb * cc, sa * sb * cc - ca * sc, ca * sb * cc + sa * sc], [cb * sc, sa * sb * sc + ca * cc, ca * sb * sc - sa * cc], [-sb, sa * cb, ca * cb]])
        D.set(v[j] @ M_.T * 1.004 + np.array((.1, 3.3, 1.2)), (.0025 + .0055 * sz) * (ph < 1.2 * u))
        dolly(u, (-.75, -.05, 1.45), (.55, .10, 1.10), (.05, 3.3, 1.2), (.12, 3.3, 1.2), 26, (.06, -.06))
        return {}
    return anim


def s_alone(S, T):
    """How long did it walk alone? Burghi's wheel track and beside it a row of small prints that go on without him into the dark; he holds out a lantern."""
    ST = O.stars(700, 63, 70, 1.3, up=True)
    road()
    key(.55)
    b = R.burghi()
    lp = M.lamp((0, 0, 0), .8, 46)
    st = K.pbr("q_prt", (.30, .22, .12), .95)
    for i in range(34):
        y = 2.0 + .42 * i
        ball(st, None, (.85 + .28 * math.sin(.55 * i) + .07 * (-1) ** i, y, .006), (.048, .075, .006))

    def anim(t, lt, u):
        ST(t)
        E = lp[0] if isinstance(lp, tuple) else lp
        E.location = (.30, 2.10, .84 + .02 * math.sin(2 * t))
        E.rotation_euler = (0, .12 * math.sin(2.1 * t), 0)
        bu(T, t, lt, b, -.18, 2.45, .35, z=.02, look=(.8, .0), wide=.8, brow=-.1, tilt=.08, yaw=.25, arms=(.4, 1.55), blink=lt - 1.2)
        dolly(u, (-.35, -.75, 1.35), (.35, -.65, 1.55), (.12, 2.6, .92), (.30, 3.0, .88), 22, (.04, -.05))
        return {}
    return anim


def s_ages(S, T):
    """Hundreds of millions of years: while the stone goes on, below it a world changes: ferns rise, a long neck lifts its head, ice comes, a mountain wears down; all as small paper shapes on a turning drum."""
    P.air("nit36", .95)
    ST = O.stars(900, 64, 70, 1.4, up=True)
    key(1.1, (0, 3, .8))
    dr = K.empty("dr1", (0, 4.6, -2.1))
    cyl(K.pbr("q_drm", (.10, .13, .05), .95, bump=.6, bscale=14, col2=(.16, .10, .04), cscale=2.), dr, (0, 0, 0), 2.75, 3.4, (PI / 2, 0, 0))
    r = random.Random(33)
    fe, br_, ic, bo = K.pbr("q_fr1", (.05, .24, .07), .8, sss=.1), K.pbr("q_mt1", (.30, .13, .05), .9, bump=.7, bscale=9), K.pbr("q_ic1", (.42, .62, .52), .2, coat=1., bump=.4), K.pbr("q_dn1", (.22, .27, .09), .8, bump=.4, bscale=30)

    def on(an, y):
        p = K.empty("onr", (2.74 * math.sin(an), y, 2.74 * math.cos(an)))
        p.parent = dr
        p.rotation_euler = (0, an, 0)
        return p
    for i in range(46):
        p = on(r.uniform(-.75, .35), r.uniform(-1.4, 1.5))
        s = r.uniform(.5, 1.1)
        for k in range(6):
            a = 2 * PI * k / 6
            K.tube("frn", [(0, 0, 0), (.13 * s * math.cos(a), .13 * s * math.sin(a), .22 * s), (.27 * s * math.cos(a), .27 * s * math.sin(a), .16 * s)], .016, fe, p, [1, .8, .1])
    for an, y, s in ((.02, -.6, 1.), (.32, .5, .75)):
        p = on(an, y)
        ball(bo, p, (0, 0, .34 * s), (.30 * s, .16 * s, .17 * s))
        K.tube("dnk", [(.20 * s, 0, .38 * s), (.42 * s, 0, .62 * s), (.50 * s, 0, .95 * s), (.62 * s, 0, 1.02 * s)], .07 * s, bo, p, [1.2, .7, .5, .6])
        K.tube("dnk", [(-.22 * s, 0, .36 * s), (-.55 * s, 0, .22 * s), (-.85 * s, 0, .10 * s)], .07 * s, bo, p, [1.1, .6, .1])
        for x, q in ((-.16, -.08), (-.16, .08), (.15, -.08), (.15, .08)):
            cyl(bo, p, (x * s, q * s, .13 * s), .045 * s, .28 * s)
    for i in range(9):
        p = on(.75 + .09 * i, r.uniform(-1.0, 1.4))
        h_ = r.uniform(.4, .9)
        V.lathe("mt1", [(.36, 0), (.20, h_ * .5), (.05, h_), (0, h_)], br_, p, n=9)
    for i in range(40):
        p = on(1.55 + r.uniform(0, .7), r.uniform(-1.4, 1.5))
        box(ic, p, (0, 0, .10), (.16, .16, r.uniform(.2, .62)), (r.uniform(-.25, .25), r.uniform(-.25, .25), r.uniform(0, 3)), bevel=.01)
    m = Mumu("cigar", .36)
    rim((0, 3.4, 2.0), .9)

    def anim(t, lt, u):
        ST(t)
        dr.rotation_euler = (0, lerp(.42, -1.95, u), 0)
        m.E.location, m.E.rotation_euler = (.05 + .1 * math.sin(.7 * t), 3.6, 1.92), (.5 * t, .1, .2)
        dolly(u, (-.35, -.65, 1.35), (.35, -.70, 1.50), (0, 4, 1.20), (.0, 4, 1.25), 22, (.05, -.05))
        return {}
    return anim


def s_window(S, T):
    """Not one window with light: a long house front in the dark, all shutters closed; the stone goes past them slowly; one shutter trembles, stays shut."""
    P.air("blk36", .6)
    ST = O.stars(500, 65, 60, 1.0, up=True)
    box(K.pbr("q_hfr", (.050, .075, .065), .9, bump=.4, bscale=22), None, (0, 4.6, 1.5), (13, .2, 3.4))
    sh, fr = K.pbr("q_sht", (.030, .11, .085), .7, bump=.3, bscale=30), K.pbr("q_sfr", (.17, .12, .07), .8)
    HS = []
    for j in range(2):
        for i in range(11):
            x, z = -5 + 1.0 * i, .82 + 1.15 * j
            box(fr, None, (x, 4.47, z), (.66, .06, .86), bevel=.01)
            for s in (-1, 1):
                p = K.empty("sh0", (x + s * .29, 4.42, z))
                box(sh, p, (-s * .145, 0, 0), (.28, .03, .78), bevel=.008)
                for k in range(7):
                    box(fr, p, (-s * .145, -.018, -.30 + .10 * k), (.22, .012, .018), bevel=0)
                HS.append((p, s, i, j))
    K.light("AREA", (-3, 1.0, 3.6), 70, (.45, 1, .80), 1.5, (0, 4.4, 1.2)).visible_glossy = False
    m = Mumu("cigar", .42)
    lp = K.light("POINT", (0, 0, 0), 26, (1, .70, .36), .15)
    lp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        x = lerp(-1.6, 1.7, u)
        m.E.location, m.E.rotation_euler = (x, 3.3, 1.32 + .04 * math.sin(1.5 * t)), (.35 * t, .05, .1)
        lp.location = (x + .15, 2.5, 1.95)
        for p, s, i, j in HS:
            k = seg(u, .45, .52) * (1 - seg(u, .72, .78)) if (i == 5 and j == 0) else 0
            p.rotation_euler = (0, 0, s * .16 * k * abs(math.sin(16 * t)))
        dolly(u, (-1.5, -.45, 1.25), (1.0, -.55, 1.35), (-1.2, 4, 1.32), (1.2, 4, 1.32), 23, (.03, -.03))
        return {}
    return anim


def s_grows(S, T):
    """Then it saw a small light that grows and grows: over the shoulder of the stone: a spark in the dark becomes a lamp, a hearth, our Sun; honey light runs over its frost."""
    P.air("blk36", .8)
    ST = O.stars(900, 66, 60, 1.2)
    m = Mumu("stone", .72)
    rim((-.55, 2.4, 1.0), .5)
    su = ball(R.sunmat(1.7), None, (0, 0, 0), (1, 1, 1))
    lp = K.light("POINT", (0, 0, 0), 0, (1, .62, .24), .5)
    lp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        k = seg(u, .06, .98)
        y = lerp(75, 8.5, k ** .55)
        r = lerp(.35, 1.75, k ** 2.2)
        su.location, su.scale = (lerp(3.0, .95, k), y, lerp(3.6, 1.55, k)), (r,) * 3
        su.rotation_euler = (0, 0, .12 * t)
        lp.location = (lerp(1.2, .8, k), 5.0, 1.7)
        lp.data.energy = 900 * k ** 2.4
        m.E.location, m.E.rotation_euler = (-.55, 2.5, 1.0 + .03 * math.sin(t)), (.12 * t, .1, .10 * t)
        dolly(u, (-.75, -.25, 1.35), (.10, -.55, 1.25), (.05, 3, 1.22), (.0, 3, 1.25), 23, (.05, -.05))
        return {}
    return anim


def s_fire(S, T):
    """So it sat near the fire for a little: a camp fire on the dark road; round it the stone on a log, and beside it one empty log; Burghi puts a blanket over it."""
    ST = O.stars(800, 67, 70, 1.4, up=True)
    road()
    key(.45)
    M.fire((.30, 3.0, 0), 1.0, 9, 130)
    for x, y, a in ((1.12, 3.05, 1.3), (-.55, 3.4, -.7)):
        cyl(O.WOOD(0), None, (x, y, .12), .12, .75, (PI / 2, 0, a))
    m = Mumu("cigar", .50)
    b = R.burghi()
    n, q = 30, 16
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1.6, 1.6, q))
    bl = K.mesh("blk", np.stack([.30 * a, .15 * np.sin(c), .15 * np.cos(c)], -1).reshape(-1, 3), OK.grid(n, q), K.pbr("q_blk", (.50, .13, .035), .95, bump=.5, bscale=70, col2=(.60, .36, .10), cscale=3.), None)
    bl.modifiers.new("t", "SOLIDIFY").thickness = .02

    def anim(t, lt, u):
        ST(t)
        m.E.location, m.E.rotation_euler = (1.10, 3.0, .56 + .01 * math.sin(2 * t)), (.2, -1.0, .2)
        k = ease(seg(u, .20, .55))
        p = Vector((.62, 2.35, 1.05)).lerp(Vector((1.10, 2.98, .62)), k)
        bl.location, bl.rotation_euler = p + Vector((0, 0, .12 * math.sin(PI * k))), (.1, -1.0 * k, .2)
        s = 1 - ease(seg(u, .60, .85))
        bu(T, t, lt, b, lerp(-.35, .18, s * seg(u, 0, .3)), 2.45, .40, z=.02, look=(.8, -.4), wide=.6, brow=-.15, tilt=.10, yaw=.2, arms=(.5, 1.2 + .5 * s), blink=lt - 1.7)
        dolly(u, (-.55, -.70, 1.15), (.10, -.80, 1.30), (.18, 2.8, .82), (.28, 2.8, .82), 22, (.05, -.04))
        return {}
    return anim


def s_near(S, T):
    """Nearer to it than Mercury: close to the great lamp: the first small planet on its lane; inside the lane, between it and the fire, the stone bends its road; sparks."""
    P.air("nit36", .7)
    ST = O.stars(600, 68, 60, 1.2, up=True)
    Q = Round((0, 5.2, .0), 1.45, 330)
    m = Mumu("cigar", .20)
    n = 150
    D = W.Dots(n, (1, .84, .52), 2.4, "arc")
    a = np.linspace(-2.75, 2.75, n)
    rr = .62 * 2.2 / (1 + 1.2 * np.cos(a))
    keep = rr < 7
    PT = np.stack([rr * np.sin(a), 5.2 - rr * np.cos(a), .52 + 0 * a], -1)
    key(.7, (0, 4, .5))

    def anim(t, lt, u):
        ST(t)
        Q.set(.6 * t + 1.2)
        f = lerp(.24, .74, u)
        i = f * (n - 1)
        p = np.array([np.interp(i, np.arange(n), PT[:, k]) for k in range(3)])
        q = np.array([np.interp(i + 1, np.arange(n), PT[:, k]) for k in range(3)])
        D.set(PT, .011 * keep * (np.arange(n) < i))
        m.E.location, m.E.rotation_euler = p, (.8 * t, 0, math.atan2(q[1] - p[1], q[0] - p[0]))
        dolly(u, (-.75, .35, 1.55), (.65, .20, 1.75), (-.05, 5, .55), (.08, 5, .52), 24, (.06, -.06))
        return {}
    return anim


def s_torn(S, T):
    """And I wrote it a fine... Burghi holds the long paper; it hangs through his hands to the ground; a wind takes a corner; he looks at us."""
    ST = O.stars(800, 69, 70, 1.4, up=True)
    road()
    key(.85)
    b = R.burghi()
    tk = R.Ticket()
    M.fire((1.25, 3.6, 0), .55, 7, 60)

    def anim(t, lt, u):
        ST(t)
        tk.set(2.3, (.06, 1.92, .84), None, .03 + .03 * math.sin(1.7 * t), .12)
        k = ease(seg(u, .45, .75))
        bu(T, t, lt, b, .0, 2.25, .10, z=.02, look=(.1 * (1 - k), -.8 * (1 - k) + .05), wide=.4 + .2 * k, brow=-.7, tilt=.10 * k, nod=.12 * (1 - k), arms=(1.2, 1.2), blink=lt - 1.1)
        dolly(u, (-.35, -.75, 1.10), (.20, -.20, 1.15), (.05, 2.3, .95), (.02, 2.3, 1.12), 23, (.03, -.03))
        return {}
    return anim
