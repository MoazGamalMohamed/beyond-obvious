"""FILM 46, scene 8: the cannon bear.

Lines: 0 B and the act everybody waits for... the cannon bear! | 1 Z scientists in England really did it! | 2 B they put a bear in a cannon?! | 3 Z in a bullet of nylon... and the target is a box of sand! | 4 B but why, people?! | 5 Z to know... does life survive if it falls onto a planet? | 6 B and did he survive? say he survived! | 7 Z he survived up to nine hundred metres a second! and after that... no! | 8 B faster than a plane! and he wants to do it again!"""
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
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "University of Kent"), (3, 3, "Smithsonian"), (5, 5, "University of Kent"), (7, 7, "Smithsonian")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_cannon)), dict(t0=w(1) - .3, f=live(s_lab)), dict(t0=w(2) - .3, f=live(s_inside)), dict(t0=w(3) - .3, f=live(s_bullet)),
            dict(t0=w(4) - .3, f=live(s_why)), dict(t0=w(5) - .3, f=live(s_planet)), dict(t0=w(6) - .3, f=live(s_sand)), dict(t0=w(7) - .3, f=live(s_speed)),
            dict(t0=w(8) - .3, f=live(s_plane))]


def _cannon(loc=(0, 0, 0), yaw=0., s=1.):
    """A circus cannon, coral with cream stars... rings, on two big wheels; barrel points to +x. (root, barrel, wheels)."""
    E = K.empty("can", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, yaw)
    B = K.empty("cnb", (0, 0, .78), E)
    o = V.lathe("cnb", [(0, -.72), (.12, -.70), (.36, -.52), (.40, -.30), (.38, .1), (.33, .7), (.30, 1.25), (.37, 1.30), (.38, 1.42), (.30, 1.44), (.27, 1.40), (.26, .4), (0, .38)], S0.TOM(), B, n=80)
    o.rotation_euler = (0, PI / 2, 0)
    for x, r_ in ((-.28, .405), (.10, .392), (.68, .345), (1.18, .315)):
        ring(MUST(), B, (x, 0, 0), r_, .030, (0, PI / 2, 0))
    for i in range(8):
        a = 2 * PI * i / 8
        for x, r_ in ((-.09, .395), (.40, .368), (.93, .325)):
            ball(CREAM(), B, (x, r_ * math.cos(a), r_ * math.sin(a)), .042)
    ball(O.BRASS(), B, (-.76, 0, 0), .09)
    W_ = []
    for q in (-1, 1):
        H = K.empty("cnw", (0, q * .52, .52), E)
        ring(PETR(), H, (0, 0, 0), .46, .060, (PI / 2, 0, 0))
        for i in range(5):
            hb(CREAM(), H, (0, 0, 0), (.44, .025, .030), (0, PI * i / 5, 0), bevel=.006)
        ball(O.BRASS(), H, (0, q * .03, 0), .09)
        W_.append(H)
    cyl(O.WOOD(0), E, (0, 0, .52), .045, 1.0, (PI / 2, 0, 0))
    hb(O.WOOD(0), E, (-.55, 0, .30), (.62, .10, .06), (0, -.32, 0), bevel=.015)
    return E, B, W_


def s_cannon(S, T):
    """Drum roll: the cannon rolls into the light, bigger than Burghi, he polishes its mouth, a duck falls out, confetti; the whole house puts pans on their heads."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56)
    PN = [V.lathe("pan", [(0, .10), (.13, .09), (.15, 0), (.14, 0), (.12, .08)], (O.BRASS(), S0.TOM(), PETR())[i % 3], None, n=24) for i in range(3)]
    for p in PN:
        p.location = (0, 0, -9)
    E, B, W_ = _cannon((0, 0, 0), .0, 1.0)
    b = master()
    RG = K.mesh("rag", np.zeros((144, 3)), OK.grid(12, 12), MUST(), None)
    CF = [(hb((S0.TOM(), MUST(), PETR(), CREAM())[i % 4], None, (0, 0, -9), (.022, .002, .030), bevel=0), random.Random(i)) for i in range(60)]
    CQ = [(r.uniform(.8, 2.6), r.uniform(-.6, .5), r.uniform(.4, 1.8), r.uniform(3, 9)) for _, r in CF]
    keylight(1.2, (0, 2.8, 1.3))
    hit = .70

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        pu.put(t, .4, .9)
        k = ease(seg(u, .0, .34))
        x = lerp(2.8, .55, k)
        E.location, E.rotation_euler = (x, 3.75, 0), (0, 0, PI - .35)
        for H in W_:
            H.rotation_euler = (0, x / .5, 0)
        f = max(0, u - hit) * dur
        B.rotation_euler = (0, -.22 + .10 * math.sin(20 * f) * math.exp(-5 * f), 0)
        m = Vector((x, 3.75, .78)) + Vector((-1.40 * math.cos(.35) * .97, -1.40 * math.sin(.35), .32))
        for (o, _), (v, y, w, q) in zip(CF, CQ):
            g = min(f, 1.6)
            o.location = m + Vector((-v * g * .6, y * g * 1.6 - .5 * g, w * g - .9 * g * g)) if f > 0 else (0, 0, -9)
            o.rotation_euler = (q * lt, .5 * q * lt, 0)
        s = math.sin(12 * t) * (.38 < u < .62)
        c = m + Vector((-.10, -.12, .05 + .10 * s))
        g = np.linspace(-1, 1, 12)
        X, Y = np.meshgrid(g, g)
        A.put(RG, np.stack([c.x + .03 * np.sin(5 * Y + 8 * t), c.y + .13 * X, c.z + .13 * Y + .02 * np.sin(6 * X)], -1).reshape(-1, 3) if .34 < u < .68 else np.zeros((144, 3)) - 9)
        q = ease(seg(u, hit, hit + .08))
        bu(T, t, lt, b, lerp(-1.25, -1.45, q), 3.0, lerp(.50, .30, q), look=(lerp(.7, .7, q), 0), wide=lerp(1.05, 1.6, q), brow=lerp(.4, 1.2, q), tilt=.05 * s - .12 * q, arms=(1.6 + .9 * q, 2.05 + .2 * s + .5 * q), blink=lt - 1.)
        dolly(u, (-.65, -.10, 1.15), (-.05, .05, 1.35), (.0, 4.0, 1.10), (-.20, 4.0, 1.10), 28, (-.05, .05))
        return {}
    return anim


def s_lab(S, T):
    """The real one: a long steel gun on a bench in an English lab, tea with a biscuit; a lady in goggles pulls down a helmet; Ziad looks along the tube; rain at the window."""
    P.air("cold46", 1.1)
    ground((.34, .19, .07), (.28, .14, .05))
    hb(K.pbr("o_lbw", (.20, .36, .28), .9), None, (0, 6.3, 2.5), (7, .05, 3), bevel=0)
    for i in range(2):
        x = -1.7 + 3.1 * i
        hb(glow("o_rnw", (.62, .68, .50), .6), None, (x, 6.22, 2.15), (.62, .01, .70), bevel=0)
        for q in (-1, 0, 1):
            hb(CREAM(), None, (x + q * .62, 6.17, 2.15), (.035, .03, .74), bevel=.006)
            hb(CREAM(), None, (x, 6.17, 2.15 + q * .70), (.64, .03, .035), bevel=.006)
    RN = [(cyl(DROP(), None, (0, 0, -9), .008, .16), -2.2 + 1.1 * (i % 2) * 1. + (3.1 if i % 3 == 0 else 0) + .07 * (i % 9), i * .137) for i in range(26)]
    hb(O.WOOD(1), None, (.10, 3.75, .74), (2.0, .42, .05), bevel=.015)
    for x in (-1.7, 1.9):
        for y in (3.45, 4.05):
            hb(O.WOOD(0), None, (x, y, .36), (.06, .06, .36), bevel=.01)
    st = K.pbr("o_gst", (.46, .44, .36), .22, metal=.9)
    cyl(st, None, (.35, 3.75, 1.08), .062, 2.6, (0, PI / 2, 0), n=50)
    for x in (-.75, .1, .95):
        cyl(O.BRASS(), None, (x, 3.75, 1.08), .105, .09, (0, PI / 2, 0), n=50)
        hb(INK(), None, (x, 3.75, .90), (.05, .12, .13), bevel=.01)
    cyl(S0.TOM(), None, (1.70, 3.75, 1.08), .17, .46, (0, PI / 2, 0), n=60)
    hb(CREAM(), None, (-1.45, 3.75, 1.08), (.30, .28, .29), bevel=.02)
    cyl(K.pbr("o_ggl", (.30, .50, .42), .05, coat=1.), None, (-1.45, 3.46, 1.08), .17, .03, (PI / 2, 0, 0), n=40)
    ring(O.BRASS(), None, (-1.45, 3.45, 1.08), .18, .022, (PI / 2, 0, 0))
    CP = K.empty("cup", (.72, 3.45, .87))
    V.lathe("cup", [(0, -.08), (.07, -.08), (.095, .05), (.085, .05), (.06, -.06)], CREAM(), CP, n=40)
    ring(CREAM(), CP, (.10, 0, 0), .035, .010, (PI / 2, 0, 0))
    cyl(CREAM(), CP, (0, 0, -.085), .14, .012, n=40)
    PF = Puffs(6, (.80, .76, .58), .12)
    f = Z.folk("expert1", (0, 0, 0))
    HM = K.empty("hlm", (0, 0, 0), f.H)
    V.lathe("hlm", [(.30, -.02), (.29, .08), (.22, .20), (.10, .27), (0, .28)], MUST(), HM, n=50)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for o, x, p in RN:
            g = (1.5 * t + 7 * p) % 1
            o.location = (x, 6.14, 2.80 - 1.3 * g)
        PF.put(.6 * t, (.72, 3.45, .95), (0, 0, .4), .08)
        k = ease(seg(u, .30, .46))
        f.R.location, f.R.rotation_euler = (1.42, 4.35, 0), (0, 0, -.35)
        f.pose(t, look=(-.3, -.2), wide=lerp(1.0, .8, k), brow=.4, yaw=-.2, nod=.06, blink=lt - .8, a=(.22, -.18, lerp(1.0, 1.5, math.sin(PI * seg(u, .22, .56)))), b=(-.24, -.26, 1.0))
        HM.location = (0, .02, lerp(.62, .20, k))
        q = ease(seg(u, .40, .60))
        z.location = (-.62, 3.0, 0)
        zi(T, t, z, (.48, lerp(-.2, .30, q), lerp(1.1, 1.05, q), .1, .6), (-.40, -.20, lerp(1.0, 1.2, 1 - q), -.1, .6), 1, yaw=lerp(.4, .75, q), pitch=.12 * q, lean=.08 * q, brows=.8, blink=lt - 1.2)
        dolly(u, (.45, .10, 1.45), (-.15, .25, 1.30), (.15, 3.9, 1.15), (.0, 3.9, 1.12), 28, (.04, -.04))
        return {}
    return anim


def s_inside(S, T):
    """Looking into the cannon's mouth: Burghi's shocked face comes from above upside round, lamp in claw; far down in the dark Dabdoub on a cushion with a helmet, waves, thumbs... paws up."""
    P.air("orb46", .8)
    n = 90
    a = np.linspace(0, 2 * PI, n)
    c = (.0, 1.05)
    K.mesh("bor", np.concatenate([np.stack([c[0] + r_ * np.cos(a), 0 * a + y, c[1] + r_ * np.sin(a)], -1) for r_, y in ((1.45, 3.3), (1.30, 3.15), (1.06, 3.2), (1.02, 3.6), (.98, 8.5), (.0, 8.6))]), OK.grid(n, 6), K.pbr("o_bor", (.50, .14, .05), .35, coat=.5), None)
    for y in (4.2, 5.4, 6.8):
        ring(O.BRASS(), None, (c[0], y, c[1]), 1.0, .045, (PI / 2, 0, 0))
    ring(MUST(), None, (c[0], 3.18, c[1]), 1.20, .10, (PI / 2, 0, 0))
    CU = hb(PETR(), None, (0, 6.0, .28), (.60, .42, .14), bevel=.12)
    assert CU
    d = Dab()
    hm = V.lathe("hlm", [(.28, -.05), (.27, .06), (.20, .17), (.09, .23), (0, .24)], MUST(), d.H, n=50)
    hm.location = (0, .02, .10)
    b = master(hat_=False)
    l = K.light("POINT", (.1, 3.9, 1.3), 40, (1, .72, .38), .2)
    l.visible_glossy = False
    keylight(.9, (0, 2.2, 1.3))
    LA = K.empty("lan", (0, 0, 0))
    ball(glow("o_lan", (1, .72, .30), 1.5), LA, (0, 0, 0), (.07, .07, .09))
    for zz in (-.10, .10):
        cyl(O.BRASS(), LA, (0, 0, zz), .085, .02)

    def anim(t, lt, u):
        k = ease(seg(u, .04, .26))
        q = ease(seg(u, .56, .70))
        bu(T, t, lt, b, lerp(1.9, .72, k) + .28 * q, 2.75, lerp(-.2, .55, 1 - k) - .2, z=-.32, look=(-.6, lerp(0, .0, q)), wide=lerp(1.2, 1.7, k), brow=1.3, tilt=-.20 * k, arms=(lerp(1.4, 2.25, k), 1.3), blink=lt - 1.5)
        LA.location = (lerp(1.2, .16, k) + .24 * q, 2.75, 1.30 + .02 * math.sin(4 * t))
        l.location = (lerp(1., .05, k), 3.9, 1.35)
        l.data.energy = 20 + 60 * k
        d.put(t, (-.12, 5.6, .42), .10, up=.95 * ease(seg(u, .42, .56)), wave=1., look=(.2, 0), wide=1.2, brow=.6, s=1.05, blink=lt - .9, jaw=.6 * (u > .5) * abs(math.sin(5 * t)))
        dolly(u, (-.35, -.35, 1.10), (-.12, .35, 1.12), (.0, 5.0, 1.02), (.05, 5.0, 1.02), 28, (.08, -.05))
        return {}
    return anim


def s_bullet(S, T):
    """The bullet cut open on a bench: a cream nylon thimble, a drop of frozen water in it, in the drop the little barrels; Ziad draws the way in the air: gun, dash, sand; a tiny bucket and spade stand in the box."""
    P.air("eve46", 1.1)
    ground((.36, .18, .065), (.30, .15, .05))
    cyl(O.WOOD(1), None, (.35, 3.9, .36), 1.75, .72, n=90)
    BL = K.empty("blt", (-.12, 3.75, 1.25))
    n, m = 60, 30
    a = np.linspace(.95, 2 * PI - .95, n)                                                  # cut open to the camera
    pr = np.array([(.0, .62), (.14, .60), (.25, .50), (.31, .32), (.32, .0), (.32, -.55), (.24, -.55), (.24, -.05), (.0, -.05)])
    f = np.linspace(0, 8, m)
    rr, xx = np.interp(f, range(9), pr[:, 0]), np.interp(f, range(9), pr[:, 1])
    K.mesh("blt", np.stack([np.repeat(xx[:, None], n, 1), -rr[:, None] * np.cos(a)[None], rr[:, None] * np.sin(a)[None]], -1).reshape(-1, 3), OK.grid(n, m), CREAM(), BL)
    IW = ball(K.pbr("o_brg", (.60, .72, .60), .25, coat=.7, sss=.4, alpha=.12), BL, (-.28, 0, 0), (.26, .22, .22))
    ds = [Dab(par=BL, bow=False) for _ in range(3)]
    assert IW
    SB = K.empty("sbx", (1.35, 3.75, .72))
    for x in (-.42, .42):
        hb(O.WOOD(0), SB, (x, 0, .22), (.03, .36, .22), bevel=.006)
    for y in (-.36, .36):
        hb(O.WOOD(0), SB, (0, y, .16 if y < 0 else .22), (.44, .03, .16 if y < 0 else .22), bevel=.006)
    X, Y = np.meshgrid(np.linspace(-.40, .40, 24), np.linspace(-.34, .34, 20))
    K.mesh("snd", np.stack([X, Y, .27 + .06 * np.sin(6 * X) * np.cos(5 * Y)], -1).reshape(-1, 3), OK.grid(24, 20), SAND(), SB)
    BK = K.empty("bkt", (.18, -.08, .30), SB)
    V.lathe("bkt", [(0, 0), (.07, 0), (.10, .17), (.095, .17)], S0.TOM(), BK, n=30)
    K.tube("bkt", [(-.10, 0, .16), (0, 0, .28), (.10, 0, .16)], .008, O.BRASS(), BK)
    K.tube("bkt", [(-.32, .02, 0), (-.32, .02, .30)], .012, MUST(), BK)
    DS = [ball(S0.TOM(), None, (0, 0, -9), .022) for _ in range(12)]
    z = C0.ziad()
    keylight(1.2, (0, 2.7, 1.3))

    def anim(t, lt, u):
        BL.location.z = 1.25 + .02 * math.sin(2 * t)
        BL.rotation_euler = (.10 * math.sin(1.1 * t), .06 * math.sin(1.4 * t), .12 * math.sin(.9 * t))
        for i, d in enumerate(ds):
            d.put(0, ((-.40, -.24, -.30)[i], (-.02, -.10, .02)[i], (-.12, -.10, .02)[i]), 0, tun=1., s=.27, rot=(.6 * i, 0, 1.2 * i))
        k = seg(u, .52, .80)
        for i, o in enumerate(DS):
            f_ = i / 11
            o.location = (lerp(.62, 1.28, f_), 3.55, 1.28 + .30 * math.sin(PI * f_) - .20 * f_) if k > f_ and k > 0 else (0, 0, -9)
        z.location = (-1.05, 3.05, 0)
        q = ease(seg(u, .50, .62))
        zi(T, t, z, (lerp(.50, .60, q), -.10, 1.18 + .15 * math.sin(PI * k), .1, .25), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.03, brows=.7, blink=lt - 1.0)
        dolly(u, (-.25, .55, 1.45), (.40, .35, 1.35), (.0, 3.8, 1.12), (.20, 3.8, 1.10), 29, (.04, -.04))
        return {}
    return anim


def s_why(S, T):
    """Burghi on a soap box before the empty tent, arms wide, turns to each of us, the camera circles him; Dabdoub in the cannon behind looks at his nails; a cricket."""
    P.air("tent46", 1.05)
    tent()
    E, B, W_ = _cannon((0, 0, 0), .0, .85)
    hb(O.WOOD(1), None, (-.35, 3.2, .16), (.34, .28, .16), bevel=.012)
    for i in range(3):
        hb(O.WOOD(0), None, (-.35, 2.915, .06 + .10 * i), (.33, .006, .04), bevel=0)
    b = master()
    d = Dab()
    sp = spot(None, (-.35, 3.2, .02), .62, .035)
    assert sp
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        E.location, E.rotation_euler = (1.15, 4.35, 0), (0, 0, PI + .75)
        B.rotation_euler = (0, -.12, 0)
        d.put(t, (.62, 3.80, 1.0), .15, up=.6, look=(-.3, -.5 if u < .6 else .1), wide=.8, brow=.0, s=.45, blink=lt - .8, wave=.4)
        s = math.sin(5 * t)
        bu(T, t, lt, b, -.35, 3.2, .55 * math.sin(2 * PI * u * .8), z=.32, look=(.6 * math.sin(2 * PI * u * .8), .1), wide=1.5, brow=1.4, tilt=.08 * s, arms=(2.3 + .25 * s, 2.3 + .25 * s), blink=lt - 1.1)
        dolly(u, (-.75, .35, 1.65), (.55, .30, 1.45), (-.10, 3.6, 1.42), (-.10, 3.6, 1.38), 28, (-.06, .05))
        return {}
    return anim


def s_planet(S, T):
    """Ziad on a small red globe with craters; a rock with a green spot falls past with a tail, bumps into the ground, dust; out of the crack a little barrel rolls; does it wake? a question mark of sand."""
    P.air("orb46", 1.05)
    stars()
    PL = K.empty("plt", (.10, 4.6, -2.15))
    rm = K.pbr("o_rpl", (.46, .16, .055), .9, bump=.9, bscale=4)
    o = K.prim("ico_sphere", "plt", rm, PL, loc=(0, 0, 0), subdivisions=6, radius=2.55)
    v = np.array([q.co[:] for q in o.data.vertices])
    r = random.Random(8)
    for i in range(46):
        c = np.array([r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1)])
        c /= np.linalg.norm(c)
        w = r.uniform(.12, .34)
        dd = np.linalg.norm(v / np.linalg.norm(v, axis=1, keepdims=True) - c, axis=1) / w
        v *= (1 + (-.030 * np.exp(-(dd * 1.4) ** 4) + .016 * np.exp(-((dd - 1) / .22) ** 2))[:, None] * (w / .25))
    A.put(o, v)
    RK = K.empty("rkk", (0, 0, 0))
    K.prim("ico_sphere", "rkk", K.pbr("o_rck", (.30, .19, .10), .85, bump=.8, bscale=5), RK, loc=(0, 0, 0), subdivisions=2, radius=.26)
    _t = [K.prim("cone", "tft", GREEN(i), RK, loc=(.05 * math.cos(2.4 * i), -.20 + .01 * i, .14 + .04 * math.sin(2.4 * i)), rot=(.9, .3 * math.sin(i), 0), radius1=.02, radius2=.002, depth=.12, vertices=5) for i in range(9)]
    assert _t
    TL = [ball(glow("o_tal", (1, .50, .12), 1.1), None, (0, 0, -9), 1.) for _ in range(18)]
    PF = Puffs(18, (.62, .30, .12), .35)
    d = Dab(bow=False)
    z = C0.ziad()
    keylight(1.25, (0, 2.8, 1.3))
    hit = .42

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        PL.rotation_euler = (0, 0, .06 * u)
        f = min(1, seg(u, .06, hit))
        a, e = Vector((3.2, 5.5, 4.0)), Vector((.82, 3.75, .42))
        p = a.lerp(e, f)
        w = max(0, u - hit) * dur
        sh = .06 * math.sin(28 * w) * math.exp(-6 * w) if w > 0 else 0
        RK.location, RK.rotation_euler = p + Vector((0, 0, sh)), (0, -5 * f, 0)
        for i, o_ in enumerate(TL):
            g = f - .018 * (i + 1)
            o_.location, o_.scale = (a.lerp(e, g) if 0 < g and f < 1 else (0, 0, -9)), (.17 * (1 - i / 19),) * 3
        PF.put(.9 * t, (.82, 3.7, .35), (.3, -.3, .8), .15 * (1 - seg(u, .60, .78)) if u > hit else 0.)
        q = ease(seg(u, .56, .74))
        d.put(0, (lerp(.72, .30, q), lerp(3.65, 3.05, q), lerp(.30, .10, q)), 0, tun=1. - .10 * seg(u, .86, 1.), s=.55, rot=(0, -4.2 * (1 - q), -.8))
        z.location = (-.62, 3.55, .12)
        s = seg(u, .30, .42)
        zi(T, t, z, (lerp(.50, .34, seg(u, .5, .6)), -.26, lerp(1.45, 1.05, seg(u, .5, .6)), .1, .6), (-.34, -.26, 1.0 + .35 * s * (1 - seg(u, .5, .6)), -.1, .8), 1, yaw=.45, pitch=.14 * seg(u, .55, .7), brows=.9, blink=lt - .9)
        dolly(u, (-.40, -.15, 1.25), (.25, .15, 1.30), (.05, 4.0, 1.10), (.05, 3.8, .95), 28, (.06, -.05))
        return {}
    return anim


def s_sand(S, T):
    """Burghi digs in the sand box like a dog, sand flies, he pulls out: a boot, a duck, a watch; then freezes: on the watch's glass sits the tiny barrel; he dares not breathe."""
    P.air("tent46", 1.1)
    tent()
    b = master()
    SB = K.empty("sbx", (.30, 3.25, 0))
    for x in (-.95, .95):
        hb(O.WOOD(1), SB, (x, 0, .22), (.04, .62, .22), bevel=.01)
    hb(O.WOOD(1), SB, (0, -.62, .15), (.98, .04, .15), bevel=.01)
    hb(O.WOOD(1), SB, (0, .62, .22), (.98, .04, .22), bevel=.01)
    X, Y = np.meshgrid(np.linspace(-.92, .92, 50), np.linspace(-.58, .58, 34))
    SA = K.mesh("snd", np.zeros((X.size, 3)), OK.grid(50, 34), SAND(), SB)
    r = random.Random(3)
    GR = [(ball(SAND(), None, (0, 0, -9), r.uniform(.012, .034)), r.random(), r.uniform(-1.3, .3), r.uniform(-.5, .3), r.uniform(1.6, 3.0)) for _ in range(90)]
    BO = K.empty("bot", (0, 0, 0))
    K.tube("bot", [(0, 0, .34), (0, 0, .10), (.02, 0, 0), (.16, 0, -.04), (.24, 0, -.04)], .085, LEATHER(), BO, [1.05, 1., 1.05, .95, .75])
    DU = K.empty("dck", (0, 0, 0))
    ball(MUST(), DU, (0, 0, 0), (.13, .10, .085))
    ball(MUST(), DU, (-.08, 0, .12), .070)
    K.prim("cone", "dck", S0.TOM(), DU, loc=(-.165, 0, .11), rot=(0, -PI / 2, 0), radius1=.03, radius2=.012, depth=.06, vertices=14)
    WH = K.empty("wch", (0, 0, 0))
    cyl(O.BRASS(), WH, (0, 0, 0), .20, .05, n=60)
    cyl(CREAM(), WH, (0, 0, .03), .17, .012, n=60)
    for j in range(12):
        g = 2 * PI * j / 12
        hb(INK(), WH, (.14 * math.sin(g), .14 * math.cos(g), .038), (.006, .014, .002), (0, 0, -g), bevel=0)
    ring(O.BRASS(), WH, (0, .24, 0), .05, .012, (0, 0, 0))
    d = Dab(bow=False)
    keylight(1.2, (0, 2.6, 1.3))
    stp = .62

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        k = ease(seg(u, .0, stp))
        A.put(SA, np.stack([X, Y, .30 + .03 * np.sin(5 * X) * np.cos(6 * Y) - .24 * k * np.exp(-((X + .30) / .30) ** 2 - ((Y + .1) / .28) ** 2) + .16 * k * np.exp(-((X - .35) / .28) ** 2 - ((Y - .15) / .3) ** 2)], -1).reshape(-1, 3))
        for o, p, vx, vy, vz in GR:
            f = ((1.4 * t + p) % 1) * .9
            o.location = (-.05 - vx * f, 3.1 + vy * f, .35 + vz * f - 2.9 * f * f) if u < stp - .03 else (0, 0, -9)
        for i, (Q, v) in enumerate(((BO, 2.1), (DU, 1.7))):
            f = (u - .14 - .22 * i) * dur
            Q.location, Q.rotation_euler = (Vector((.0 + v * f, 3.1, .4 + 3.6 * f - 3.2 * f * f)) if 0 < f < 1.3 else (0, 0, -9)), (0, 7 * f, .3)
        q = ease(seg(u, stp - .06, stp + .06))
        WH.location, WH.rotation_euler = Vector((.0, 3.1, .15)).lerp(Vector((.10, 2.72, 1.18)), q), (.95, 0, .1)
        n_ = Vector((0, -math.sin(.95), math.cos(.95)))
        d.put(0, Vector(WH.location) + n_ * .03 + Vector((0, .0, .0)), 0, tun=1., s=.17, rot=(.95, 0, 1.2))
        s = math.sin(16 * t) * (1 - q)
        bu(T, t, lt, b, -.42, 3.2, lerp(.45, .30, q), z=.10, look=(.5, lerp(-.7, -.25, q)), wide=lerp(1.0, 1.75, q), brow=lerp(-.3, 1.4, q), tilt=.10 * s, nod=lerp(.22, .06, q), arms=(lerp(1.2 + .4 * s, 1.5, q), lerp(1.3 - .4 * s, 1.95, q)), blink=lt - 1. if u < stp else 9.)
        dolly(u, (.45, .05, 1.40), (.02, .75, 1.32), (.0, 3.5, 1.02), (-.02, 3.5, 1.14), 28, (-.05, .04))
        return {}
    return anim


def s_speed(S, T):
    """A sound barrier race: a speed gauge as a row of lamps 300, 600, 900; the nylon bullet with the bear in the window crosses; at 900 all is well, a paw waves; behind the last lamp a wall with a stop hand: a curtain of sand, silence."""
    P.air("eve46", 1.1)
    ground((.42, .24, .09), (.36, .19, .065))
    PS = []
    for i, v in enumerate((300, 600, 900)):
        x = -.62 + 1.02 * i
        cyl(O.WOOD(1), None, (x, 4.6, .65), .04, 1.3)
        E = K.empty("lmp", (x, 4.55, 1.62))
        cyl(O.BRASS(), E, (0, .03, 0), .44, .10, (PI / 2, 0, 0), n=60)
        off = cyl(K.pbr("o_lof", (.34, .20, .08), .4, coat=.5), E, (0, -.04, 0), .39, .05, (PI / 2, 0, 0), n=60)
        on = cyl(glow("o_lon", (1, .72, .24), .95), E, (0, -.042, 0), .39, .05, (PI / 2, 0, 0), n=60)
        U.number(str(v), .30, INK(), E, (0, -.085, 0), (PI / 2, 0, 0), ext=.012)
        PS.append((E, off, on, x))
    SG = K.empty("stp", (2.40, 4.3, 0))
    cyl(O.WOOD(0), SG, (0, 0, .6), .045, 1.2)
    n = 9
    a = np.linspace(0, 2 * PI, n) + PI / 8
    cyl(S0.TOM(), SG, (0, 0, 1.45), .46, .06, (PI / 2, PI / 8, 0), n=8)
    hb(CREAM(), SG, (0, -.04, 1.45), (.28, .012, .065), bevel=.01)
    assert len(a) == 9
    BL = K.empty("blt", (0, 0, 0))
    V.lathe("blt", [(0, .50), (.12, .48), (.22, .38), (.27, .20), (.28, 0), (.28, -.42), (.24, -.45), (0, -.45)], CREAM(), BL, n=60).rotation_euler = (0, PI / 2, 0)
    ring(O.BRASS(), BL, (.02, -.262, .03), .15, .024, (PI / 2, 0, 0))
    hb(S0.TOM(), BL, (-.36, 0, 0), (.03, .285, .285), bevel=.13)
    d = Dab(par=BL)
    WS = [K.tube("wnd", [(0, 0, 0)] * 6, .010, CREAM(), None, [.2, .8, 1, .9, .5, .1]) for _ in range(10)]
    z = C0.ziad()
    b = master()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .06, .62)
        x = lerp(-3.4, 1.35, ease(k))
        brk = ease(seg(u, .62, .72))
        BL.location, BL.rotation_euler = (x + .16 * brk, 3.55, 1.02 + .02 * math.sin(30 * t) * (k < 1)), (0, .05 * math.sin(9 * t) + .14 * math.sin(PI * seg(u, .58, .72)), 0)
        d.put(t, (.02, -.06, -.12), .35, up=.9, wave=1. * (u > .6), look=(0, .1), wide=1.4, brow=.8, s=.23, blink=lt - 2.)
        for i, (E, off, on, px) in enumerate(PS):
            o = x > px - .2
            on.location.y, off.location.y = (-.042, .02) if o else (.02, -.04)
            E.scale = (1 + .14 * math.sin(PI * seg(x, px - .2, px + .5)),) * 3
        for i, o in enumerate(WS):
            q = (3 * t + i * .31) % 1
            A.pts(o, [(x - .45 - .10 * i % .5 - q * .8 - .22 * j, 3.5 + .1 * math.sin(i), .76 + .055 * i) if 0 < k < 1 else (0, 0, -9) for j in range(6)])
        z.location = (-1.02, 2.75, 0)
        w = ease(seg(u, .70, .82))
        zi(T, t, z, (.42, -.26, lerp(1.15, 1.30, w), .1, .7), (-.42, -.26, lerp(1.1, 1.0, w), -.1, .7), 1, yaw=lerp(.1, .5, k), tilt=.0, brows=lerp(1., .1, w), blink=lt - 1.1)
        bu(T, t, lt, b, -1.75, 3.75, .55, look=(.8, 0), wide=1.4, brow=.8, arms=(2.2, 2.2 + .1 * math.sin(6 * t)), blink=lt - 1.4)
        dolly(u, (-.75, -.30, 1.30), (.35, -.20, 1.30), (-.25, 4.0, 1.22), (.25, 4.0, 1.20), 28, (.05, -.04))
        return {}
    return anim


def s_plane(S, T):
    """Above the clouds: an old coral aeroplane with a sleepy pilot; the cannon bear overtakes it, lies on his belly in the air, goggles, greets; Burghi rides behind on the cannon with a rope: wait!"""
    P.air("eve46", 1.2)
    CL = [(C0.cloud(i), i) for i in range(12)]
    r = random.Random(5)
    CP = [(r.uniform(-5, 5), r.uniform(6, 12), r.uniform(-1.2, .2), r.uniform(.6, 1.2)) for _ in CL]
    PLN = K.empty("pln", (0, 0, 0))
    V.lathe("pln", [(0, -1.25), (.10, -1.2), (.24, -.5), (.34, .3), (.33, .7), (.24, .92), (0, .98)], S0.TOM(), PLN, n=60).rotation_euler = (0, PI / 2, 0)
    hb(MUST(), PLN, (.25, 0, -.16), (.30, 1.5, .03), bevel=.02)
    hb(MUST(), PLN, (.25, 0, .62), (.28, 1.5, .03), bevel=.02)
    for y in (-1.2, -.5, .5, 1.2):
        cyl(O.WOOD(0), PLN, (.25, y, .23), .018, .78)
    hb(PETR(), PLN, (-1.12, 0, .24), (.16, .02, .24), bevel=.02)
    hb(PETR(), PLN, (-1.12, 0, .05), (.15, .46, .018), bevel=.01)
    PR = K.empty("prp", (1.02, 0, 0), PLN)
    for q in (0, PI / 2):
        hb(O.WOOD(1), PR, (0, 0, 0), (.015, .035, .46), (q, 0, 0), bevel=.01)
    ball(O.BRASS(), PR, (.02, 0, 0), .08)
    f = Z.folk("captain", (0, 0, 0))
    f.R.parent, f.R.scale = PLN, (.42,) * 3
    d = Dab()
    GG = K.empty("ggl", (0, -.19, .115), d.H)
    for q in (-1, 1):
        ring(LEATHER(), GG, (q * .092, 0, 0), .092, .016, (PI / 2, 0, 0))
    SC = K.tube("scf", [(0, 0, 0)] * 10, .035, MUST(), None, [1, 1, 1.1, 1.1, 1.2, 1.2, 1.2, 1.1, 1, .8])
    E, B, W_ = _cannon((0, 0, 0), .0, .62)
    b = master()
    WS = [K.tube("wnd", [(0, 0, 0)] * 6, .008, CREAM(), None, [.2, .8, 1, .9, .5, .1]) for _ in range(12)]
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for (p, i), (x, y, zz, v) in zip(CL, CP):
            p.location, p.scale = ((x - 1.6 * v * t + 5) % 10 - 5, y, zz), (1.5 * v + .4,) * 3
        PLN.location, PLN.rotation_euler = (lerp(.55, -.35, u), 4.8, 1.55 + .06 * math.sin(1.6 * t)), (.05 * math.sin(1.3 * t), -.04, .12)
        PR.rotation_euler = (31 * t, 0, 0)
        f.R.location, f.R.rotation_euler = (-.05, 0, -.10), (0, 0, .75)
        q = seg(u, .44, .54)
        f.pose(t, look=(lerp(0, .6, q), -.1), wide=lerp(.5, 1.6, q), brow=lerp(-.2, 1.2, q), yaw=.3, nod=.10 * (1 - q), blink=0. if u < .42 else 9., a=(.2, -.2, .9), b=(-.2, -.2, .9))
        k = ease(seg(u, .10, .60))
        p = Vector((lerp(-2.9, .72, k), 3.25, .86 + .06 * math.sin(2.2 * t)))
        d.put(t * 1.6, p, 1.25, walk=.5, look=(.5 if u > .6 else 0, .1), wide=1.2, brow=.7, s=.92, blink=lt - 2.2, jaw=.5 * (u > .5) * abs(math.sin(5 * t)), tilt=.05 * math.sin(3 * t))
        A.pts(SC, [p + Vector((.18 - .11 * j, -.05, .42 + .05 * math.sin(9 * t - .9 * j) * j / 6)) for j in range(10)])
        w = ease(seg(u, .50, .86))
        E.location, E.rotation_euler = (lerp(-3.6, -1.25, w), 3.7, .32 + .05 * math.sin(3 * t)), (0, .06 * math.sin(3 * t), .1)
        bu(T, t, lt, b, lerp(-3.5, -1.15, w), 3.65, .60, z=.95 + .05 * math.sin(3 * t), look=(.8, 0), wide=1.5, brow=1.1, tilt=-.10, arms=(1.8, 2.5 + .2 * math.sin(10 * t)), blink=lt - 2.)
        for i, o in enumerate(WS):
            g = (1.2 * t + i * .29) % 1
            x0 = lerp(3.4, -4.2, g)
            A.pts(o, [(x0 + .16 * j, 3.0 + .25 * (i % 5), .35 + .17 * i) for j in range(6)])
        dolly(u, (-.35, -.55, 1.10), (.20, -.35, 1.30), (-.05, 4.0, 1.22), (-.05, 4.0, 1.22), 27, (.07, -.05))
        return {}
    return anim
