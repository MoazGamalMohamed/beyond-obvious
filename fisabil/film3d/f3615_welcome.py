"""FILM 36, scene 15: welcome.

Lines: 0 Z one last secret. we too have sent a traveller! | 1 B we?! when? | 2 Z many years ago. a craft called Voyager, it went out and will never come back | 3 B where does it go? | 4 Z after forty thousand years it will pass far off in front of another star | 5 B and there a strange policeman will shout: stop! | 6 Z and maybe ask: who is this? where did it come from? | 7 B then I'll tear this fine | 8 Z well done. what will you write in its place? | 9 B I'll write: welcome, Mumu! | 10 Z follow us. in the next film something under the ground counts the years... then screams! | 11 B who counts under my street?!"""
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
SOURCES = [(2, 2, "NASA"), (4, 4, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_secret)), dict(t0=w(1) - .3, f=live(s_we)), dict(t0=w(2) - .3, f=live(s_voyager)), dict(t0=w(3) - .3, f=live(s_where)),
            dict(t0=w(4) - .3, f=live(s_star)), dict(t0=w(5) - .3, f=live(s_alien)), dict(t0=w(6) - .3, f=live(s_ask)), dict(t0=w(7) - .3, f=live(s_tear)),
            dict(t0=w(8) - .3, f=live(s_place)), dict(t0=w(9) - .3, f=live(s_welcome)), dict(t0=w(10) - .3, f=live(s_under)), dict(t0=w(11) - .3, f=live(s_drain))]


def voyager(par=None, s=1.):
    """The old ship: a great cream dish, a ten sided body, long arms, a golden record on its side."""
    E = K.empty("voy", (0, 0, 0), par)
    E.scale = (s,) * 3
    q = np.linspace(0, 1, 12)
    V.lathe("voy", [(.92 * a, .24 * a * a) for a in q] + [(.92 * a, .24 * a * a - .03) for a in q[::-1]], R.CREAM(), E, n=80)
    for a in (.3, 2.4, 4.5):
        K.tube("voy", [(.6 * math.cos(a), .6 * math.sin(a), .10), (0, 0, .52)], .014, R.IRON(), E)
    cyl(R.IRON(), E, (0, 0, .52), .10, .08)
    V.lathe("voy", [(0, -.05), (.44, -.05), (.44, -.30), (0, -.30)], K.pbr("q_vby", (.13, .12, .09), .45, bump=.3, bscale=30), E, n=10)
    G_ = R.GOLD()
    for a in np.linspace(0, 2 * PI, 11)[:-1]:
        box(G_, E, (.43 * math.cos(a + .314), .43 * math.sin(a + .314), -.175), (.012, .16, .16), (0, 0, a + .314), bevel=.004)
    rc = cyl(G_, E, (-.02, -.445, -.175), .13, .025, (PI / 2, 0, 0))
    for r_ in (.045, .075, .105):
        ring(R.IRON(), E, (-.02, -.460, -.175), r_, .003, (PI / 2, 0, 0))
    K.tube("voy", [(.4, 0, -.18), (1.05, .1, -.24)], .022, R.IRON(), E)
    for i in range(3):
        cyl(K.pbr("q_rtg", (.10, .08, .06), .5, emit=(1, .20, .02), es=.25), E, (1.10 + .24 * i, .11 + .02 * i, -.245 - .02 * i), .075, .20, (0, PI / 2 - .1, .08))
    K.tube("voy", [(-.4, 0, -.18), (-2.5, .2, .06)], .012, R.IRON(), E)
    ball(R.CREAM(), E, (-2.5, .2, .06), (.04, .04, .06))
    K.tube("voy", [(-.3, .3, -.2), (-.8, .9, -.35)], .016, R.IRON(), E)
    box(R.IRON(), E, (-.84, .94, -.36), (.16, .16, .22), bevel=.02)
    return E, rc


def s_secret(S, T):
    """One last secret: dawn at the edge of the roundabout; Ziad lifts a dust sheet from something large; under it a golden record that glows in the first light."""
    road("dwn36", 1.)
    key(1.15, (0, 2.8, 1.))
    z = R.ziad((-.85, 2.8, 0), .5)
    V.lathe("stn", [(0, 0), (.24, 0), (.22, .05), (.05, .10), (.05, .62), (.16, .68), (0, .68)], R.IRON(), None, n=50).location = (.52, 3.0, 0)
    rc = K.empty("rcd", (.52, 3.0, 1.06))
    cyl(R.GOLD(), rc, (0, 0, 0), .38, .03, (PI / 2, 0, 0))
    dk = K.pbr("q_grv", (.36, .20, .03), .25, metal=1.)
    for i in range(9):
        ring(dk, rc, (0, -.017, 0), .10 + .031 * i, .0035, (PI / 2, 0, 0))
    ball(R.CREAM(), rc, (0, -.017, 0), (.05, .008, .05))
    ball(R.IRON(), rc, (.22, -.017, .16), (.016, .008, .016))
    n = 34
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, n))
    sh = K.mesh("sht", np.stack([a, 0 * a, c], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("q_shc", (.44, .32, .18), .95, bump=.4, bscale=60, sss=.15), None)
    sh.modifiers.new("t", "SOLIDIFY").thickness = .008

    def anim(t, lt, u):
        k = ease(seg(u, .22, .62))
        x = .52 + .46 * a
        d = np.abs(a)
        zz = 1.50 - 1.05 * c - .30 * d * d * (1 - .5 * c)
        y = 2.92 - .10 * np.sin(PI * c) - .05 * np.sin(6 * a + 2 * c)
        g = Vector((-.40, 2.35, 1.62))                                         # the corner in his hand
        w = np.clip(1.6 * k - .6 * (1 - c) * 0 - .5 * c, 0, 1)
        X_ = x * (1 - w) + (g.x - 1.25 * k * 0 + .18 * a - .30 * c) * w
        Y_ = y * (1 - w) + (g.y + .10 * np.sin(5 * a)) * w
        Z_ = zz * (1 - w) + (g.z - .85 * c - .06 * a * a) * w + .16 * np.sin(PI * w) * (1 - c)
        A.put(sh, np.stack([X_, Y_, Z_], -1).reshape(-1, 3))
        rc.rotation_euler = (0, .6 * lt * seg(u, .6, .8), 0)
        zi(T, t, z, (lerp(.55, .45, k), lerp(-.15, -.45, k), lerp(1.40, 1.55, k), .3, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.40, brows=.7, blink=lt - 1.7)
        dolly(u, (-.45, -.85, 1.10), (.35, -.70, 1.25), (-.05, 2.9, 1.10), (.05, 2.9, 1.12), 22, (.05, -.05))
        return {}
    return anim


def s_we(S, T):
    """We?! when? Burghi turns the leaves of a wall calendar back, a storm of leaves; his cap lifts."""
    road("dwn36", 1.)
    key(1.15)
    b = R.burghi()
    box(O.WOOD(1), None, (.60, 2.5, .55), (.07, .07, 1.1), bevel=.01)
    box(R.TERRA(), None, (.60, 2.44, 1.42), (.60, .05, .10), bevel=.01)
    box(R.CREAM(), None, (.60, 2.46, 1.06), (.56, .03, .66), bevel=.004)
    k_ = K.pbr("q_chr", (.018, .022, .020), .95)
    for i in range(12):
        box(k_, None, (.42 + .12 * (i % 4), 2.440, 1.20 - .14 * (i // 4)), (.06, .004, .06), bevel=0)
    r = np.random.default_rng(15).random((26, 5))
    SH = [box(R.CREAM(), None, (0, 0, -60), (.54, .004, .60), bevel=0) for _ in range(26)]
    s0 = SH[0].scale.copy()

    def anim(t, lt, u):
        for i, o in enumerate(SH):
            q = (lt * 1.0 + r[i, 0] * 2.2) % 2.2 / 1.5
            if q < 1:
                o.location = (.60 + (.6 + 1.6 * r[i, 1]) * q * (1 if i % 3 else -.8), 2.42 - (.9 + r[i, 2]) * q, 1.06 + 1.5 * q - .5 * q * q)
                o.rotation_euler = (2.5 * q + 2 * r[i, 3] * q, 3 * q * (r[i, 4] - .5), 2 * q)
                o.scale = s0 * (1 - .55 * q)
            else:
                o.location = (0, 0, -60)
        bu(T, t, lt, b, -.28, 2.35, .30, z=.02, look=(.8, .1), wide=1.4, brow=.9, tilt=.06 * math.sin(8 * t), yaw=.2, arms=(.9, 1.7 + .5 * math.sin(13 * t)), blink=9)
        dolly(u, (-.45, -.75, 1.05), (.20, -.75, 1.20), (.05, 2.5, 1.08), (.10, 2.5, 1.12), 22, (.06, -.05))
        return {}
    return anim


def s_voyager(S, T):
    """A craft called Voyager went out and will never come back: the old ship glides past us, dish, arms, golden record; behind it the roundabout, tiny, the Sun a spark."""
    P.air("blk36", 1.)
    ST = O.stars(1300, 111, 60, 1.4)
    E, rc = voyager(None, .92)
    K.light("AREA", (-3.4, .2, 3.0), 380, (1, .84, .58), .9, (.1, 3.6, 1.2)).visible_glossy = False
    K.light("AREA", (3.0, 2.0, .2), 110, (.40, 1, .78), .9, (.1, 3.6, 1.2)).visible_glossy = False
    Q = Round((-3.4, 26, -2.2), .55, 600)

    def anim(t, lt, u):
        ST(t)
        Q.set(t)
        E.location = (lerp(-.75, .85, u), lerp(3.1, 4.6, u), 1.25 + .05 * math.sin(.8 * t))
        E.rotation_euler = (.95 + .05 * math.sin(.5 * t), -.25, .15 + .05 * lt)
        dolly(u, (.55, -.55, 1.10), (-.45, -.65, 1.35), (.0, 3.6, 1.18), (.10, 3.8, 1.22), 23, (.06, -.06))
        return {}
    return anim


def s_where(S, T):
    """Where does it go? Burghi holds a wet finger... a weather vane; it turns and stops: straight up."""
    road("dwn36", 1.)
    key(1.15)
    b = R.burghi()
    E = K.empty("van", (.52, 2.5, 0))
    cyl(R.IRON(), E, (0, 0, .75), .018, 1.5)
    H_ = K.empty("vah", (0, 0, 1.5))
    H_.parent = E
    cyl(R.GOLD(), H_, (0, 0, 0), .014, .62, (0, PI / 2, 0))
    K.mesh("vah", [(.30, 0, -.07), (.30, 0, .07), (.44, 0, 0)], [(0, 1, 2)], R.GOLD(), H_).modifiers.new("t", "SOLIDIFY").thickness = .015
    K.mesh("vah", [(-.30, 0, 0), (-.42, 0, .10), (-.22, 0, .10), (-.12, 0, 0), (-.22, 0, -.10), (-.42, 0, -.10)], [(0, 1, 2, 3, 4, 5)], R.TERRA(), H_).modifiers.new("t", "SOLIDIFY").thickness = .012

    def anim(t, lt, u):
        k = ease(seg(u, .40, .62))
        H_.rotation_euler = (0, -PI / 2 * k + .10 * math.sin(16 * t) * math.exp(-8 * max(0, u - .62)) * (u > .62), 11 * lt * (1 - k))
        bu(T, t, lt, b, -.25, 2.35, .25, z=.02, look=(.8 - .3 * k, .4 + .6 * k), wide=1. + .4 * k, brow=.9, tilt=.10, nod=-.06 * k, arms=(.6, 1.9), blink=lt - .7)
        dolly(u, (.35, -.70, .95), (-.20, -.65, 1.05), (.08, 2.4, 1.15), (.10, 2.4, 1.28), 22, (-.04, .05))
        return {}
    return anim


def s_star(S, T):
    """After forty thousand years it passes far off in front of another star: a rust red small sun rises behind the dark dish: the ship is a black cut in it, then gold on all edges."""
    P.air("blk36", .9)
    ST = O.stars(1200, 112, 60, 1.3)
    E, rc = voyager(None, .40)
    m = K.pbr("q_sn2", (.10, .02, .002), 1., emit=(1, .20, .008), es=.95)
    su = ball(m, None, (0, 0, 0), (1.35,) * 3)
    K.light("AREA", (1.2, 9, 1.8), 520, (1, .50, .16), 1.6, (0, 4, 1.2)).visible_glossy = False
    K.light("AREA", (-2.6, .4, 2.0), 30, (.45, 1, .80), .8, (0, 4, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        su.location = (.65, 15, lerp(-.6, 2.6, ease(u)))
        E.location = (lerp(-1.25, .70, u), 4.3, 1.28 + .03 * math.sin(.8 * t))
        E.rotation_euler = (1.15, -.3, .6 + .04 * lt)
        dolly(u, (.35, -.35, 1.15), (-.35, -.55, 1.30), (.0, 4, 1.22), (.12, 4, 1.32), 25, (.05, -.05))
        return {}
    return anim


def s_alien(S, T):
    """There a strange policeman will shout: stop! under a rust sun, on a lane of copper: a round green fellow with three eyes on stalks, four arms, a cap like a lampshade; all four hands say: stop!"""
    P.air("day36", .95)
    ground = box(K.pbr("q_agr", (.24, .075, .025), .9, bump=.6, bscale=5, col2=(.33, .14, .04), cscale=1.2), None, (0, 12, -.05), (50, 40, .1))
    su = ball(K.pbr("q_sn2", (.10, .02, .002), 1., emit=(1, .20, .008), es=.95), None, (-3.5, 22, 5.5), (2.6,) * 3)
    r = random.Random(3)
    for i in range(24):
        x, y = r.uniform(-9, 9), r.uniform(5, 18)
        if abs(x) < 1.2:
            continue
        s = r.uniform(.4, 1.2)
        V.lathe("fgs", [(.06, 0), (.05, .5), (.09, .75), (.34, .72), (.26, .92), (0, 1.0)], K.pbr("q_fg%d" % (i % 2), ((.05, .24, .15), (.48, .30, .06))[i % 2], .6, sss=.1), None, n=40).location = (x, y, 0)
    key(1.2, (0, 2.6, .9))
    E = K.empty("aln", (0, 2.75, 0))
    gr = K.pbr("q_aln", (.20, .34, .05), .45, bump=.15, bscale=14, col2=(.12, .26, .06), cscale=3., sss=.15, coat=.3)
    bd = V.lathe("aln", [(0, .02), (.30, .04), (.42, .22), (.43, .48), (.34, .76), (.17, .92), (0, .95)], gr, E, n=70)
    V.lathe("alb", [(.425, .34), (.445, .36), (.445, .42), (.425, .44)], R.TERRA(), E, n=70)
    R.star(E, .07, R.GOLD(), (0, -.455, .39))
    mth = ball(K.pbr("q_amt", (.10, .02, .01), .6), E, (0, -.355, .60), (.09, .05, .05))
    EY = []
    for i, x in enumerate((-.17, 0, .17)):
        h = K.empty("aey", (x * 1.35, -.02, 1.22 + (.08 if i == 1 else 0)))
        h.parent = E
        K.tube("ask", [(x * .7, 0, .86), (x * 1.1, 0, 1.02), (x * 1.35, -.02, 1.22 + (.08 if i == 1 else 0))], .028, gr, E)
        ball(R.CREAM(), h, (0, 0, 0), (.088,) * 3)
        ball(K.pbr("q_chr", (.018, .022, .020), .95), h, (0, -.072, 0), (.036, .022, .046))
        EY.append(h)
    hc = K.empty("ahc", (0, -.02, 1.38))
    hc.parent = E
    V.lathe("ahc", [(.13, .0), (.15, .0), (.05, .20), (.0, .21)], R.SAFF(), hc, n=50)
    R.star(hc, .05, R.TERRA(), (0, -.115, .08), (.4, 0, 0))
    AR = []
    for s in (-1, 1):
        for j in (0, 1):
            t_ = K.tube("aar", [(0, 0, 0)] * 5, .042, gr, E)
            hd = K.empty("ahd", (0, 0, 0))
            hd.parent = E
            ball(gr, hd, (0, 0, 0), (.075, .030, .085))
            for f in (-1, 0, 1):
                ball(gr, hd, (.05 * f, 0, .10), (.024, .022, .055))
            AR.append((t_, hd, s, j))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .26))
        E.location.z = .16 * abs(math.sin(7 * t)) * (.26 < u)
        E.rotation_euler = (0, .05 * math.sin(7 * t), 0)
        mth.scale = (.09 + .03 * k, .05, .035 + .06 * abs(math.sin(11 * t)) * (.2 < u < .8))
        for i, h in enumerate(EY):
            h.rotation_euler = (.15 * math.sin(3 * t + i), 0, .5 * math.sin(1.7 * t + 2 * i) * (1 - .8 * k))
        for tb, hd, s, j in AR:
            a = Vector((s * .37, -.10, .66 - .26 * j))
            c = Vector((s * (.62 + .05 * j), -.20, .40 - .15 * j)).lerp(Vector((s * (.70 - .06 * j), -.48, 1.12 - .46 * j)), k) + Vector((0, 0, .03 * math.sin(9 * t + j + s)))
            m_ = (a + c) / 2 + Vector((s * .14, 0, -.10))
            q = np.linspace(0, 1, 5)
            A.pts(tb, [(1 - x) ** 2 * a + 2 * x * (1 - x) * m_ + x * x * c for x in q])
            hd.location, hd.rotation_euler = c + Vector((0, -.02, .05)), (0, s * .12, 0)
        dolly(u, (.45, -.55, .75), (-.25, -.25, .95), (.0, 2.8, .86), (.0, 2.8, .88), 22, (-.05, .06))
        return {}
    return anim


def s_ask(S, T):
    """Who is this? where did it come from? the golden record in close: light runs through its grooves, a small picture of two people waving rises out of it like a hologram of dust."""
    P.air("blk36", .9)
    ST = O.stars(700, 113, 60, 1.2)
    rc = K.empty("rc2", (.35, 2.7, 1.05))
    cyl(R.GOLD(), rc, (0, 0, 0), .62, .035)
    dk = K.pbr("q_grv", (.36, .20, .03), .25, metal=1.)
    for i in range(16):
        ring(dk, rc, (0, 0, .019), .16 + .028 * i, .0035)
    ball(R.CREAM(), rc, (0, 0, .019), (.09, .09, .008))
    K.light("AREA", (-2.4, .2, 3.0), 160, (1, .82, .50), .7, (.3, 2.7, 1.)).visible_glossy = True
    K.light("AREA", (2.6, 1.6, 1.8), 70, (.42, 1, .78), .7, (.3, 2.7, 1.)).visible_glossy = True
    z = R.ziad((-.95, 2.9, -.05), .55)
    key(.7, (-.9, 2.9, 1.2))
    pr = ball(glow("q_prb", (1, .70, .28), 6), None, (0, 0, 0), (.018,) * 3)
    rg = np.random.default_rng(5)
    P0 = []

    def seg_(a, b_, w, n):
        q = rg.random(n)[:, None]
        P0.append(np.array(a) * (1 - q) + np.array(b_) * q + rg.normal(size=(n, 2)) * w)
    for x, h, up in ((-.13, 1., 1), (.13, .92, -1)):
        a = rg.uniform(0, 2 * PI, 130)
        P0.append(np.stack([x + .042 * h * np.cos(a), .52 * h + .05 * h * np.sin(a)], -1))
        seg_((x, .45 * h), (x, .22 * h), .018, 170)
        for s in (-1, 1):
            seg_((x + s * .015, .22 * h), (x + s * .04, 0), .006, 90)
        seg_((x - up * .03, .43 * h), (x - up * .10, .24 * h), .005, 70)
        seg_((x + up * .03, .43 * h), (x + up * .11, .50 * h), .005, 50)
        seg_((x + up * .11, .50 * h), (x + up * .09, .64 * h), .005, 60)
    PP = np.concatenate(P0)
    D = W.Dots(len(PP), (.62, 1, .66), 1.9, "ppl")
    ph = rg.random((len(PP), 3))

    def anim(t, lt, u):
        ST(t)
        rc.rotation_euler = (.10, 0, .9 * t)
        a = 5 * lt
        r_ = lerp(.60, .17, (u * 1.4) % 1)
        pr.location = (.35 + r_ * math.cos(a), 2.7 + r_ * math.sin(a), 1.09)
        k = ease(seg(u, .18, .60))
        q = np.clip(k * 1.5 - .5 * ph[:, 0], 0, 1)
        x, y = PP[:, 0], PP[:, 1]
        tilt = .05 * math.sin(6 * t)
        D.set(np.stack([.35 + (x + tilt * np.maximum(0, y - .45) * 2) * q + (ph[:, 1] - .5) * 1.0 * (1 - q), 2.7 + (ph[:, 2] - .5) * (.03 + .9 * (1 - q)), 1.12 + y * q], -1), .0062 * (.4 + .6 * q))
        zi(T, t, z, (.55, -.28, 1.22, .3, .2), (-.38, -.22, 1.05, .9, 0), 1, yaw=.40, brows=.6, blink=lt - 1.8)
        dolly(u, (.45, -.35, 1.85), (-.30, -.45, 1.55), (.0, 2.8, 1.22), (.05, 2.8, 1.28), 23, (.05, -.05))
        return {}
    return anim


def s_tear(S, T):
    """Then I'll tear this fine: he takes the long paper with both claws: rip! a hundred scraps rise with the dawn wind like birds."""
    road("dwn36", 1.05)
    key(1.2)
    b = R.burghi()
    HL = []
    for s in (-1, 1):
        o = box(R.CREAM(), None, (0, 0, 0), (.21, .005, .56), bevel=0)
        p = K.empty("hlf", (0, 0, 0))
        o.parent = p
        for i in range(8):
            box(K.pbr("q_tk0", (.035, .055, .045), .8), p, (0, -.004, .22 - .060 * i), (.15 - .03 * (i % 3), .002, .010), bevel=0)
        HL.append((p, s))
    r = np.random.default_rng(26).random((130, 6))
    SC = [box(R.CREAM(), None, (0, 0, -60), (.05, .003, .06), bevel=0) for _ in range(130)]

    def anim(t, lt, u):
        k = seg(u, .36, .46)
        g = seg(u, .50, .54)
        for p, s in HL:
            p.location = (s * (.107 + .24 * k), 1.90, .92 + .02 * math.sin(20 * t) * (u < .36) * seg(u, .2, .36)) if g < 1 else (0, 0, -60)
            p.rotation_euler = (0, s * .45 * k, 0)
        q = max(0, u - .50) * 2.0
        for i, o in enumerate(SC):
            if q > 0:
                a = r[i]
                o.location = ((a[0] - .5) * .7 + (.5 + 1.4 * a[1]) * q + .15 * math.sin(6 * q + 6 * a[2]), 1.9 + (a[3] - .4) * 1.5 * q, .75 + .4 * a[4] + (.5 + 1.6 * a[5]) * q)
                o.rotation_euler = (9 * q * a[1] + i, 7 * q * a[2], 5 * q)
            else:
                o.location = (0, 0, -60)
        bu(T, t, lt, b, .0, 2.2, .0, z=.04, look=(.5 * seg(u, .6, .8), -.5 + 1.3 * seg(u, .5, .7)), wide=.7 + .5 * k, brow=-.5 + 1.3 * k, tilt=.06 * math.sin(3 * t), arms=(1.35 + 1.0 * g, 1.35 + 1.0 * g), blink=lt - .8)
        dolly(u, (-.35, -.55, 1.05), (.25, -.90, 1.20), (.0, 2.3, 1.02), (.08, 2.4, 1.18), 22, (.04, -.05))
        return {}
    return anim


def s_place(S, T):
    """What will you write in its place? Ziad gives him a brush as long as a broom and a board of cream; the first sun ray falls on it."""
    road("dwn36", 1.05)
    key(1.15)
    z = R.ziad((-.95, 2.75, 0), .55)
    b = R.burghi()
    box(R.CREAM(), None, (.25, 4.0, 1.35), (2.6, .05, 1.35), bevel=.01)
    for x in (-.95, 1.45):
        box(O.WOOD(1), None, (x, 4.05, .9), (.10, .08, 1.8), bevel=.01)
    BR = K.empty("brm", (0, 0, 0))
    cyl(O.WOOD(1), BR, (0, 0, 0), .022, 1.2)
    cyl(R.GOLD(), BR, (0, 0, .62), .045, .12)
    V.lathe("brm", [(.045, .66), (.075, .74), (.05, .86), (0, .94)], K.pbr("q_brt", (.50, .10, .02), .5, coat=.6), BR, n=40)
    lp = K.light("SPOT", (4.5, -1.5, 2.6), 0, (1, .70, .34), .2, (.25, 4.0, 1.35), angle=38, blend=.7)
    lp.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .15, .50))
        lp.data.energy = 1100 * ease(seg(u, .3, .9))
        BR.location = Vector((-.42, 2.35, 1.02)).lerp(Vector((.98, 2.12, .96)), k)
        BR.rotation_euler = (0, lerp(-.15, .30, k), 0)
        zi(T, t, z, (lerp(.52, .55, k), -.32, lerp(1.10, 1.15, k), .4, .2), (-.38, -.22, 1.05, .9, 0), 1, yaw=.42, brows=.7, blink=lt - 1.5)
        bu(T, t, lt, b, .62, 2.45, -.25, z=.02, look=(-.6, .3), wide=.9 + .3 * k, brow=.8, tilt=-.06, arms=(1.2 + .3 * k, .5), blink=lt - 1.)
        dolly(u, (.35, -.95, 1.10), (-.20, -.85, 1.25), (.0, 3, 1.05), (.05, 3, 1.10), 21, (-.05, .04))
        return {}
    return anim


def s_welcome(S, T):
    """I'll write: welcome, Mumu! the great board: behind the brush the words grow in brick paint, from right to left; Burghi rolls along beneath; the Sun comes up over the edge of the board."""
    import radio as D
    road("dwn36", 1.1)
    key(1.25, (0, 3, 1.2))
    o, nb = D.picture("wlc", "s36_welcome.png", 3.0, 1.35, None, loc=(0, 3.985, 1.42), rough=.8)
    for x, zc, a, c in ((0, 2.14, 3.2, .09), (0, .70, 3.2, .09), (-1.55, 1.42, .09, 1.5), (1.55, 1.42, .09, 1.5)):
        box(O.WOOD(1), None, (x, 4.0, zc), (a, .10, c), bevel=.012)
    for x in (-1.3, 1.3):
        box(O.WOOD(1), None, (x, 4.1, .4), (.10, .08, .8), bevel=.01)
    box(R.CREAM(), None, (0, 4.03, 1.42), (3.1, .04, 1.45), bevel=0)
    cv = box(R.CREAM(), None, (0, 3.975, 1.42), (1, .006, 1.33), bevel=0)
    b = R.burghi()
    su = ball(R.sunmat(1.7), None, (2.6, 24, 0), (1.6,) * 3)
    BR = K.empty("brm", (0, 0, 0))
    cyl(O.WOOD(1), BR, (0, 0, 0), .020, 1.0)
    cyl(R.GOLD(), BR, (0, 0, .52), .042, .10)
    V.lathe("brm", [(.042, .56), (.07, .64), (.05, .76), (0, .83)], K.pbr("q_brt", (.50, .10, .02), .5, coat=.6), BR, n=40)

    def anim(t, lt, u):
        k = seg(u, .06, .62)
        x = lerp(1.42, -1.46, k)
        w = max(.001, x + 1.48)
        cv.location.x, cv.scale.x = -1.48 + w / 2, w * .5 * 2 / 1 * 1.0
        su.location.z = lerp(1.0, 7.2, ease(seg(u, .15, 1.)))
        su.rotation_euler = (0, 0, .1 * t)
        bx = max(-1.15, x + .15)
        g = seg(u, .64, .74)
        tip = Vector((x, 3.80, 1.42 + .24 * math.sin(13 * k * PI) * (k < 1)))
        h = Vector((bx - .30, 2.92, .92))
        d = (tip - h).normalized()
        BR.location = h.lerp(Vector((bx - .42, 2.9, .75)), g) + d * .30 * (1 - g) + Vector((0, 0, .25 * g))
        BR.rotation_euler = d.to_track_quat("Z", "Y").to_euler() if g < .5 else (0, -.25, 0)
        bu(T, t, lt, b, bx, 3.05, (PI - .5) * (1 - g) if g < 1 else .0, z=.02 + .08 * abs(math.sin(7 * t)) * g, look=(-.4 * (1 - g), .5 * (1 - g)), wide=.9 + .4 * g, brow=.9, tilt=.08 * math.sin(4 * t), arms=(1.6 + .9 * g, .5 + 2.0 * g), blink=9)
        dolly(u, (.45, -.95, 1.15), (-.10, -1.55, 1.45), (.05, 4, 1.22), (.0, 4, 1.38), 21, (.03, -.03))
        return {}
    return anim


def s_under(S, T):
    """Something under the ground counts the years, then screams: we sink through the road: roots, brown earth, a small round room, red eyes in it, chalk strokes on the wall: five, ten, sixteen; one more stroke is being drawn."""
    P.air("blk36", .5)
    n = 90
    a, c = np.meshgrid(np.linspace(-3.4, 3.4, n), np.linspace(-1.2, 3.6, n))
    d = np.hypot((a - .1) / 1.25, (c - .95) / .85)
    y = 3.0 + 1.25 * np.sqrt(np.maximum(0, 1 - np.minimum(1, d / 1.05) ** 2)) + .06 * CO.noise(3 * a, 3 * c, 4) + .02 * CO.noise(11 * a, 11 * c, 5)
    K.mesh("ert", np.stack([a, y, c], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("q_ert", (.15, .068, .026), .95, bump=1., bscale=14, col2=(.080, .036, .016), cscale=2.), None)
    r = random.Random(8)
    rt = K.pbr("q_rot", (.34, .22, .10), .9, bump=.5, bscale=40)
    for i in range(16):
        x = r.uniform(-2.8, 2.8)
        z = r.uniform(1.6, 2.6)
        K.tube("rot", [(x, 2.95, 3.2), (x + r.uniform(-.2, .2), 2.92, z + .5), (x + r.uniform(-.4, .4), 2.88, z), (x + r.uniform(-.6, .6), 2.86, z - .5)], r.uniform(.012, .035), rt, None, [1.2, 1, .6, .1])
    E = K.empty("cic", (.52, 3.55, .52))
    E.rotation_euler = (0, 0, -.75)
    nb = K.pbr("q_cic", (.30, .15, .045), .35, bump=.3, bscale=30, coat=.6)
    ball(nb, E, (0, -.10, .22), (.20, .20, .19))
    ball(nb, E, (0, .20, .20), (.19, .28, .18))
    for i in range(4):
        ring(nb, E, (0, .12 + .09 * i, .20), .185 - .012 * i, .018, (PI / 2, 0, 0))
    for s in (-1, 1):
        ball(K.pbr("q_cie", (.40, .035, .008), .12, coat=1., emit=(1, .10, .015), es=.45), E, (s * .145, -.20, .29), (.062, .055, .062))
        K.tube("cil", [(s * .12, .10, .12), (s * .32, .12, .20), (s * .36, .10, -.02)], .022, nb, E, [1, .8, .4])
        K.tube("cil", [(s * .12, .25, .12), (s * .34, .32, .20), (s * .40, .34, -.02)], .022, nb, E, [1, .8, .4])
    AR = K.empty("cia", (-.14, -.18, .16))
    AR.parent = E
    K.tube("cia", [(0, 0, 0), (-.16, -.06, .12), (-.28, -.10, .26)], .040, nb, AR, [1, 1.2, .5])
    AL = K.empty("cib", (.14, -.18, .16))
    AL.parent = E
    K.tube("cib", [(0, 0, 0), (.13, -.12, .02), (.06, -.24, .02)], .040, nb, AL, [1, 1.2, .5])
    ch = K.pbr("q_chk2", (.80, .70, .46), .95, emit=(1, .85, .5), es=.12)
    ST_ = []
    for i in range(17):
        g, j = divmod(i, 5)
        x0, z0 = -1.02 + .52 * (g % 2) , 1.42 - .42 * (g // 2)
        p = [(x0 + .075 * j, 0, z0 + .13), (x0 + .075 * j, 0, z0 - .13)] if j < 4 else [(x0 - .06, 0, z0 - .08), (x0 + .29, 0, z0 + .09)]
        q = []
        for f in np.linspace(0, 1, 5):
            xx, zz = p[0][0] + (p[1][0] - p[0][0]) * f, p[0][2] + (p[1][2] - p[0][2]) * f
            dd = math.hypot((xx - .1) / 1.25, (zz - .95) / .85)
            q.append((xx, 3.0 + 1.25 * math.sqrt(max(0, 1 - min(1, dd / 1.05) ** 2)) - .075, zz))
        ST_.append(K.tube("chs", q, .013, ch, None))
    lp = K.light("POINT", (.0, 2.7, 1.15), 38, (1, .64, .26), .12)
    K.light("AREA", (-1.6, .8, 2.2), 26, (.50, 1, .74), .8, (0, 3.4, .9)).visible_glossy = False
    K.light("AREA", (1.8, 1.0, 1.6), 30, (1, .74, .40), .6, (.4, 3.4, .7)).visible_glossy = False
    lp.visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .70, .80)
        ST_[16].data.bevel_factor_end = k
        ST_[16].location.z = 0 if k > 0 else -60
        tk = abs(math.sin(PI * lt / .9))
        AR.rotation_euler = (.10 * tk, .35 * tk - .2 * k, 0)
        E.rotation_euler = (.03 * math.sin(2 * t), 0, -.75 + .55 * seg(u, .84, .92))
        lp.data.energy = 38 * (1 + .10 * math.sin(9 * t)) * (1 - .55 * seg(u, .93, .97))
        dolly(u, (.05, .25, 2.75), (-.05, .75, 1.02), (.05, 3.4, 2.55 - 1.6 * 0), (.05, 3.6, .92), 23, (.05, -.04))
        q = ease(seg(u, .0, .42))
        cam((lerp(.05, -.08, u), lerp(.15, .85, u), lerp(2.95, 1.02, q)), (.02 + .05 * u, 3.5, lerp(2.9, .95, q)), 23, roll=.05 - .09 * u)
        return {}
    return anim


def s_drain(S, T):
    """Who counts under my street?! Burghi lifts a manhole cover, looks down: tick, tick; red light from below; he puts it back, sits on it, whistles innocently."""
    road("dwn36", 1.05)
    key(1.15)
    b = R.burghi()
    cyl(K.pbr("q_hol", (.004, .006, .006), 1.), None, (.38, 2.05, .006), .30, .010)
    ring(R.IRON(), None, (.38, 2.05, .012), .31, .025)
    CV = K.empty("mhc", (.68, 2.05, .02))
    cyl(R.IRON(), CV, (-.30, 0, .02), .295, .035)
    for i in range(3):
        ring(R.GOLD(), CV, (-.30, 0, .038), .08 + .08 * i, .008)
    lp = K.light("SPOT", (.38, 2.05, -.0), 0, (1, .22, .05), .10, (.20, 2.3, 1.4), angle=95, blend=.6)
    lp.location.z = .03
    lp.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25)) * (1 - ease(seg(u, .72, .82)))
        CV.rotation_euler = (0, 1.25 * k, 0)
        tk = abs(math.sin(PI * lt / .45)) ** 6
        lp.data.energy = 130 * k * (.35 + .65 * tk)
        s = seg(u, .84, .92)
        bu(T, t, lt, b, lerp(-.28, .10, s), lerp(2.35, 2.30, s), lerp(.35, .0, s), z=.02 + .05 * s, look=(lerp(.7, .0, s), lerp(-.9, .5, s)), wide=1.4 - .3 * s, brow=.8 - 1.5 * k, tilt=.16 * k, nod=.16 * k, yaw=.15 * k, arms=(.9, 1.2 + .7 * k), blink=9)
        dolly(u, (.45, -.75, 1.45), (-.20, -.45, 1.15), (.08, 2.3, .80), (.05, 2.3, .98), 22, (-.05, .05))
        return {}
    return anim
