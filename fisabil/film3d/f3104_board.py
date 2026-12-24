"""FILM 31, scene 4: the sum on the blackboard says no, and the captain gets the golden fish.

Lines: 0 B come here! I have a board, a sum and chalk! | 1 Z the scholars worked out the waves of the sea, and the sum was beautiful | 2 B and what did the sum say? | 3 Z it said: a wave like this comes once in ten thousand years! | 4 B then I shall not wait for it | 5 Z and they built ships for waves not higher than fifteen metres | 6 B and the sailors? are they still telling? | 7 Z every year; and every year people laugh | 8 B the captain wins! take this fish, you biggest liar! | 9 Z one moment, we have a new guest"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "ESA"), (5, 5, "ESA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_board)), dict(t0=w(1) - .3, f=live(s_draw)), dict(t0=w(2) - .3, f=live(s_calc)), dict(t0=w(3) - .3, f=live(s_years)),
            dict(t0=w(4) - .3, f=live(s_wait)), dict(t0=w(5) - .3, f=live(s_ships)), dict(t0=w(6) - .3, f=live(s_sailors)), dict(t0=w(7) - .3, f=live(s_yearly)),
            dict(t0=w(8) - .3, f=live(s_prize)), dict(t0=w(9) - .3, f=live(s_guest))]


def s_board(S, T):
    """Burghi pushes a board on squeaking wheels on to the stage, chalk dust everywhere, a stick under his arm."""
    c = U.Cafe("stage")
    e = U.board((0, 1.95, 0), 1.7, 1.05)
    b = U.burghi()
    D = W.Dots(160, (.86, .82, .70), .1, "dst")
    q = np.random.default_rng(3).random((160, 4))

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .02, .45))
        x = lerp(2.5, .42, k)
        e.location.x, e.rotation_euler.y = x, .035 * math.sin(16 * lt) * (1 - k)
        j = (q[:, 0] + .4 * t) % 1
        D.set(np.column_stack([x + 1.7 * (q[:, 1] - .5) + .2 * j, 1.85 - .3 * q[:, 2], .8 + 1.1 * q[:, 3] - .5 * j]), .010 * (1 - j) * (.4 + q[:, 3]))
        h = seg(u, .5, .62)
        bu(T, t, lt, b, x - 1.15, 1.72, lerp(.9, .15, ease(h)), look=(.6 * (1 - h), .1), wide=.3, brow=.9, tilt=.05 * math.sin(9 * lt), arms=(1.4 + .9 * h, 1.7), blink=lt - 1.8)
        dolly(u, (.85, -1.75, 1.25), (-.35, -1.05, 1.30), (.35, 1.8, 1.1), (.05, 1.8, 1.15), 21, (-.04, .04))
        return {}
    return anim


def s_draw(S, T):
    """The sum was beautiful: on the board chalk waves draw themselves, and over them a smooth hill of a curve that gets thin, thinner, nothing. Ziad's hand follows it."""
    c = U.Cafe("stage", .8)
    e = U.board((.15, 1.9, 0), 2.1, 1.25)
    q = np.linspace(-.92, .92, 260)
    w_ = U.Chalk(np.column_stack([q, .95 + .035 * np.sin(17 * q) + .022 * np.sin(29 * q + 1)]), e, .008)
    r = np.linspace(0, 1, 200)
    h = U.Chalk(np.column_stack([-.85 + 1.70 * r, 1.12 + .72 * (r / .22) * np.exp(1 - r / .22) * np.exp(-1.6 * r)]), e, .012)
    ax = [U.Chalk(np.linspace((-.88, 1.08), (.88, 1.08), 30), e, .006), U.Chalk(np.linspace((-.88, 1.08), (-.88, 1.86), 30), e, .006)]
    z = U.ziad((-.95, 1.45, 0), .55)

    def anim(t, lt, u):
        c.set(t)
        w_.set(seg(u, 0, .40))
        for a in ax:
            a.set(seg(u, .30, .42))
        k = seg(u, .42, .92)
        h.set(k)
        s = .5 + .5 * math.sin(3 * t)
        zi(T, t, z, (.46, -.30, 1.35 + .05 * s, 0, .2), RR, 1, yaw=.55, pitch=-.02, brows=.5, blink=lt - 1.7)
        dolly(u, (-.75, -.95, 1.20), (.35, -.35, 1.45), (-.05, 1.8, 1.35), (.20, 1.85, 1.42), 21, (.05, -.04))
        return {}
    return anim


def s_calc(S, T):
    """And what did the sum say? Burghi turns the crank of a brass calculating machine; its wheels run, a long strip of paper comes out and wraps him in."""
    c = U.Cafe("stage", .85)
    U.barrel((.52, 1.55, 0), 1.15)
    m = K.empty("cal", (.52, 1.50, .73))
    box(O.WOOD(1), m, (0, 0, .06), (.62, .42, .12), bevel=.02)
    box(O.BRASS(), m, (0, .02, .22), (.56, .34, .22), bevel=.04)
    G4 = [cyl(O.IVOR(), m, (-.20 + .10 * i, -.17, .24), .055, .07, (0, PI / 2, 0)) for i in range(5)]
    for g in G4:
        for j in range(8):
            box(O.INK(), g, (.058 * math.cos(PI / 4 * j), .058 * math.sin(PI / 4 * j), 0), (.006, .016, .034), (0, 0, PI / 4 * j), bevel=0)
    cr = K.empty("crk", (.31, 0, .22), m)
    K.tube("crk", [(0, 0, 0), (.07, 0, 0), (.07, 0, .15), (.15, 0, .15)], .013, U.IRON(), cr)
    ball(U.TERRA(), cr, (.17, 0, .15), .032)
    n = 160
    p = K.mesh("ppt", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("r_ppg", (.80, .70, .50), .95), None, smooth=False)
    b = U.burghi()

    def anim(t, lt, u):
        c.set(t)
        cr.rotation_euler.x = 9 * lt
        for i, g in enumerate(G4):
            g.rotation_euler.x = 0
            g.rotation_euler = (0, PI / 2, (3 + 2.3 * i) * lt)
        k = seg(u, .05, .95)
        s = np.linspace(0, 1, n) * k
        a = 9 * s - 1.1
        r = .46 + .04 * np.sin(5 * s * 6)
        f = np.clip(s / .22, 0, 1)
        x = lerp(.52, -.42, f) * (f < 1) + (f >= 1) * (-.42 + r * np.cos(a))
        x = np.where(f < 1, .52 + (-.42 + .46 * math.cos(9 * .22 - 1.1) - .52) * f, -.42 + r * np.cos(a))
        y = np.where(f < 1, 1.42 + (1.62 + .46 * math.sin(9 * .22 - 1.1) - 1.42) * f - .16 * np.sin(PI * f), 1.62 + r * np.sin(a))
        z = np.where(f < 1, 1.12 - .30 * f + .20 * np.sin(PI * f), .82 - .75 * (s - .22) + .03 * np.sin(8 * s * 5 + 3 * t))
        A.put(p, np.concatenate([np.stack([x, y, z - .05], -1), np.stack([x, y, z + .05], -1)]))
        bu(T, t, lt, b, -.42, 1.62, .35, look=(.8, -.2 - .5 * u), wide=.5, brow=-.2, tilt=.05 * math.sin(9 * lt), arms=(1.3, 1.75 + .25 * math.sin(9 * lt)), blink=lt - .6)
        dolly(u, (.75, -.75, 1.45), (-.15, -.85, 1.25), (.02, 1.55, .98), (-.02, 1.55, .95), 21, (-.05, .05))
        return {}
    return anim


def s_years(S, T):
    """Once in ten thousand years: big golden digits stand in the sea; the years run past as a row of small candles; Ziad walks along in front, tiny."""
    P.air("har31", 1.)
    s = U.Ocean(U.GLASSW(0), (-24, 24), (2.5, 70), (150, 130), -.10, 0)
    K.light("AREA", (-3, -1.5, 4), 230, (1, .78, .46), 1.6, (0, 5, 1)).visible_glossy = False
    N = [U.number(d, 2.3, U.GOLD(), None, (-3.1 + 1.55 * i, 6.5, 1.0), ext=.16) for i, d in enumerate("10000")]
    U.planks(-3, 2.6, 6, across=True)
    z = U.ziad((-2.35, 1.75, 0), .55)
    C_ = []
    for i in range(24):
        x = -4.2 + .36 * i
        cyl(U.CREAM(), None, (x, 2.35, .10), .035, .20 + .05 * (i % 3))
        C_.append(ball(U.glow("r_cnd", (1, .55, .14), 7.), None, (x, 2.35, .28 + .025 * (i % 3)), (.016, .016, .038)))

    def anim(t, lt, u):
        s.set(t, .5)
        for i, o in enumerate(N):
            k = ease(seg(u, .10 + .09 * i, .30 + .09 * i))
            o.location.z = lerp(-1.6, 1.05, k) + .05 * math.sin(1.4 * t + i)
        for i, f in enumerate(C_):
            f.scale.z = (1 + .25 * math.sin(11 * t + 2 * i)) * .038
        zi(T, t, z, (.42, -.32, 1.28, 0, .3), (-.42, -.32, 1.28, 0, .3), 1, yaw=.2, pitch=-.06, brows=.7, blink=lt - 1.5)
        dolly(u, (-1.4, -1.15, 1.05), (.6, -1.45, 1.35), (-.6, 5, 1.0), (.25, 5, 1.05), 20, (.05, -.05))
        return {}
    return anim


def s_wait(S, T):
    """Then I shall not wait for it: Burghi folds up a deck chair, umbrella and flask on the pier and goes; the sea behind stays quite flat."""
    P.air("har31", 1.)
    U.Ocean(U.GLASSW(0), (-24, 24), (2.6, 70), (120, 110), -.35, 0).set(0, .15)
    K.light("AREA", (-2.4, -1.9, 3.1), 100, (1, .76, .42), 1.2, (0, 1.6, 1.)).visible_glossy = False
    U.planks(-3, 2.5, 4)
    U.Lantern((1.25, 2.1, 2.2), 1.2, 16)
    K.tube("pst", [(1.6, 2.1, 0), (1.6, 2.1, 2.2), (1.2, 2.1, 2.2)], .03, O.WOOD(0))
    ch = K.empty("chr", (.55, 1.8, 0))
    A1, A2 = K.empty("ch1", (0, 0, .38), ch), K.empty("ch2", (0, 0, .38), ch)
    for s in (-1, 1):
        K.tube("chr", [(s * .24, -.42, -.38), (s * .24, .42, .42)], .018, O.WOOD(0), A1)
        K.tube("chr", [(s * .20, .42, -.38), (s * .20, -.38, .08)], .018, O.WOOD(1), A2)
    for i in range(5):
        box((U.TERRA(), U.CREAM())[i % 2], A1, (-.19 + .095 * i, .03, .06), (.092, 1.0, .012), (.76, 0, 0), bevel=0)
    b = U.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .15, .40))
        A1.rotation_euler.x, A2.rotation_euler.x = .75 * k, -.72 * k
        g = ease(seg(u, .48, 1))
        ch.location.x, ch.location.z = lerp(.55, -.95, g), .25 * k
        bu(T, t, lt, b, lerp(-.05, -1.45, g), 1.65, lerp(.45, -1.0, ease(seg(u, .42, .56))), look=(.5 - 1.0 * g, 0), wide=.0, brow=.5, tilt=.06 * math.sin(8 * lt) * g, arms=(1.4, 1.7), blink=lt - .5)
        dolly(u, (.55, -1.15, .95), (-.25, -1.35, 1.15), (.15, 1.8, .95), (-.35, 1.8, .95), 21, (.05, -.04))
        return {}
    return anim


def s_ships(S, T):
    """They built ships for waves not higher than fifteen metres: in a yard a white hull stands in a wooden cradle, beside it a measuring pole; a wooden wave on wheels, exactly as high as the mark, rolls up to it."""
    P.air("daw31", .9)
    K.mesh("yrd", [(-40, -6, 0), (40, -6, 0), (40, 60, 0), (-40, 60, 0)], [(0, 1, 2, 3)], K.pbr("r_yrd", (.30, .21, .11), .95, bump=.8, bscale=20, col2=(.20, .14, .08), cscale=2), None)
    U.liner((1.6, 11.5, 1.35), 1., .35)
    for i in range(7):
        for q in (-1, 1):
            K.tube("crd", [(1.6 + (-3. + 1.1 * i) * .94 + q * .2, 11.5 + (-3 + 1.1 * i) * .34 - q * .9, 0), (1.6 + (-3 + 1.1 * i) * .94, 11.5 + (-3. + 1.1 * i) * .34 - q * .55, 1.5)], .07, O.WOOD(i % 3))
    p = K.empty("pol", (-2.2, 8.6, 0))
    box(U.CREAM(), p, (0, 0, 1.6), (.16, .08, 3.2), bevel=.01)
    for i in range(1, 16):
        box((U.TERRA(), O.INK())[i % 5 != 0], p, (.02, -.045, .20 * i), (.12 if i % 5 else .20, .012, .022), bevel=0)
    U.number("15", .55, U.TERRA(), p, (0, -.05, 3.5), ext=.04)
    e = K.empty("wvw", (0, 8.1, 0))
    x = np.linspace(-1.3, 1.3, 90)
    h = .25 + 2.75 * np.exp(-np.where(x < 0, (np.abs(x) / .62) ** 1.8, (np.abs(x) / .85) ** 2))
    o = K.mesh("wvw", [(a, 0, .22) for a in x] + [(a - .22 * max(0, c - 2.2), 0, c + .2) for a, c in zip(x, h)], OK.grid(90, 2), K.pbr("r_wvw", (.012, .16, .17), .6, bump=.4, bscale=14, coat=.2), e, smooth=False)
    o.modifiers.new("t", "SOLIDIFY").thickness = .10
    wl = [cyl(O.WOOD(1), e, (q, -.05, .14), .14, .08, (PI / 2, 0, 0)) for q in (-.9, .9)]
    z = U.ziad((-1.5, 3.4, 0), .3)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .70))
        e.location.x = lerp(-7.5, -3.6, k)
        for q in wl:
            q.rotation_euler.y = 14 * k
        zi(T, t, z, (.42, -.32, 1.30, 0, .3), RR, 1, yaw=.3, brows=.4, blink=lt - 1.2)
        dolly(u, (-3.6, -1.4, 1.3), (-2.3, -.9, 1.6), (-1.0, 8.5, 1.9), (-.8, 8.5, 1.9), 21, (.04, -.04))
        return {}
    return anim


def s_sailors(S, T):
    """And the sailors, are they still telling? At a round table three old seamen draw waves in the air with their pipes and spoons; Burghi's head comes up between them."""
    c = U.Cafe("window", .9, tgt=(0, 1.7, .9))
    P.table(0, 1.55, .62, .55)
    F_ = [folk(k, p, r, .84) for k, p, r in (("captain", (-.88, 1.95, 0), .75), ("mason", (.90, 1.95, 0), -.75), ("sailor", (.42, 2.45, 0), -.25))]
    b = U.burghi()
    P.cup((-.25, 1.35, .66), 1.1)
    P.cup((.28, 1.45, .66), 1.1)

    def anim(t, lt, u):
        c.set(t)
        for i, f in enumerate(F_):
            s = math.sin(3.2 * t + 2.1 * i)
            f.pose(t + i, look=(.3 * s, .1), wide=.3, brow=.3, a=(.36, -.36, .95 + .24 * s), b=(-.36, -.36, .95 - .24 * s), talk=.5 * abs(math.sin(8 * t + i)), blink=(t + i) % 2.7)
        k = ease(seg(u, .10, .35))
        bu(T, t, lt, b, -.22, 2.35, .0, z=lerp(-.9, .0, k), look=(.8 * math.sin(2.4 * lt), .1), wide=.4, brow=.6, arms=(1.4, 1.4), blink=lt - 1.)
        dolly(u, (-.65, -.85, 1.35), (.55, -.75, 1.55), (0, 1.9, .98), (0, 1.9, 1.0), 21, (-.05, .05))
        return {}
    return anim


def s_yearly(S, T):
    """Every year; and every year people laugh: a wall of framed prize photos, year after year the same: the captain with raised arms, everybody laughs. The camera runs past them."""
    P.air("har31", 1.)
    for j in range(9):
        box(O.WOOD(j % 3), None, (3, 2.6, .22 + .42 * j), (18, .07, .41), bevel=.012)
    U.planks(-3, 2.6, 9)
    K.light("AREA", (-1, -1.6, 3), 120, (1, .76, .42), 1.6, (1, 2.4, 1.3)).visible_glossy = False
    F_ = []
    for i in range(6):
        x = -1.6 + 1.25 * i
        z0 = 1.42 + .10 * (i % 2)
        for a, b_, w, h in ((x, z0 + .42, 1.0, .06), (x, z0 - .42, 1.0, .06), (x - .48, z0, .06, .90), (x + .48, z0, .06, .90)):
            box(U.GOLD(), None, (a, 2.50, b_), (w, .06, h))
        box((U.TEAL(), U.TERRA(), U.NAVY())[i % 3], None, (x, 2.545, z0), (.92, .02, .80), bevel=0)
        f = folk(("captain", "sailor", "mason", "captain", "clerk2", "captain")[i], (x, 2.50, z0 - .38), 0, .40)
        f.R.scale.y = .16
        f.R.scale.x = f.R.scale.z = .40
        F_.append(f)
        O.lamp((x, 2.35, 2.35), .5, 3)

    def anim(t, lt, u):
        for i, f in enumerate(F_):
            s = math.sin(8 * t + i)
            f.pose(t + i, look=(0, .2), brow=.4, wide=.3, a=(.40, -.1, 1.45 + .06 * s), b=(-.40, -.1, 1.45 - .06 * s), talk=.6 * abs(s), blink=(t + i) % 2.5)
        k = lerp(-1.2, 4.0, u ** 1.15)
        cam((k - .35, .35, 1.42), (k + .10, 2.5, 1.44), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_prize(S, T):
    """The captain wins: Burghi puts the heavy golden fish into the captain's arms; paper gold rains; the captain does not laugh."""
    c = U.Cafe("stage", crowd=4)
    f = folk("captain", (.55, 1.75, 0), -.25, .98)
    b = U.burghi()
    g = U.Fish(.95, (0, 0, 0))
    Q = W.Dots(140, (1, .66, .16), 1.6, "cnf")
    q = np.random.default_rng(2).random((140, 4))

    def anim(t, lt, u):
        c.set(t, .9)
        k = ease(seg(u, .22, .48))
        g.E.location = (lerp(-.05, .47, k), 1.36, lerp(.92, .74, k) + .02 * math.sin(4 * t))
        g.set(t, .7, (0, .1), .5 - .3 * k)
        f.pose(t, look=(-.3, -.5 * k), lean=.10 * k, brow=-.7, nod=.10 * k, a=(.16, -.34, lerp(.65, .86, k)), b=(-.18, -.34, lerp(.65, .86, k)), blink=lt - 2.)
        j = (q[:, 1] + .28 * t) % 1
        Q.set(np.column_stack([3.6 * (q[:, 0] - .5) + .1 * np.sin(5 * t + 9 * q[:, 3]), 1.2 + 1.4 * q[:, 2], 3.1 - 3.1 * j]), .013 * (.4 + q[:, 3]) * seg(u, .3, .5))
        bu(T, t, lt, b, -.45, 1.70, .45, look=(.6, .1), wide=.3, brow=.9, tilt=.06 * math.sin(6 * t), arms=(1.4 + 1.1 * k, lerp(1.95, 2.4, k)), blink=lt - 1.2)
        dolly(u, (-.85, -2.05, 1.45), (.25, -1.05, 1.30), (0, 1.75, 1.0), (.10, 1.75, 1.02), 21, (-.05, .04))
        return {}
    return anim


def s_guest(S, T):
    """One moment, a new guest: the lights go out one by one; high over the stage, between the ropes, a round eye opens and shines."""
    c = U.Cafe("stage", .35)
    x = U.laser(None, (.10, 1.75, 2.75), 1.7, beam=False)
    K.light("SPOT", (.1, .2, .4), 45, (1, .60, .25), .1, (.1, 1.75, 2.2), angle=40, blend=.8)
    z = U.ziad((-.78, 1.55, 0), .4)

    def anim(t, lt, u):
        c.set(t, wind=.05)
        x.set(t, (.5 * math.sin(1.2 * lt), -.6), 1. if u < .38 else 0., tilt=-.95, yaw=-.15 * math.cos(1.1 * lt))
        x.E.rotation_euler.y = .10 * math.sin(1.4 * t)
        zi(T, t, z, (.40, -.30, lerp(1.0, 1.55, ease(seg(u, .2, .45))), .1, .5), RR, 1, yaw=.40, pitch=-.22, brows=.8, blink=lt - .9)
        dolly(u, (-.35, -1.35, .75), (.20, -1.05, .95), (-.20, 1.7, 1.45), (-.05, 1.7, 1.75), 21, (.05, -.05))
        return {}
    return anim
