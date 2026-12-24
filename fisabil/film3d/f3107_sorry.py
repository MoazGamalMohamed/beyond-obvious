"""FILM 31, scene 7: we are sorry.

Lines: 0 B did the laser make a mistake? | 1 Z they examined it; and other instruments saw what it saw | 2 B and the platform? did it fall? | 3 Z no, it survived, a small damage, nobody was hurt | 4 B praise be to God. give me back the fish! | 5 Z why do you want it now? | 6 B because he is truthful! this is a prize for liars! | 7 Z then we must apologise | 8 B I shall write a letter... to every sailor for two hundred years! | 9 Z take many stamps with you"""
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_wrong)), dict(t0=w(1) - .3, f=live(s_check)), dict(t0=g(1, .52), f=live(s_others)), dict(t0=w(2) - .3, f=live(s_fall)),
            dict(t0=w(3) - .3, f=live(s_stand)), dict(t0=w(4) - .3, f=live(s_back)), dict(t0=w(5) - .3, f=live(s_tug)), dict(t0=w(6) - .3, f=live(s_liars)),
            dict(t0=w(7) - .3, f=live(s_heads)), dict(t0=w(8) - .3, f=live(s_letters)), dict(t0=g(8, .52), f=live(s_mail)), dict(t0=w(9) - .3, f=live(s_stamps))]


def s_wrong(S, T):
    """Did the laser make a mistake? A doctor's test: Burghi with a round mirror on his forehead looks into the big eye from very close; his own face is in it, upside down."""
    c = U.Cafe("stage", .8)
    x = U.laser(None, (.38, 1.62, 2.02), 1.7, beam=False)
    b = U.burghi()
    h = K.empty("mir", (0, -.30, .40), bpy.data.objects["b_head"])
    cyl(O.BRASS(), h, r=.085, h=.012, rot=(PI / 2 - .2, 0, 0))
    cyl(U.IRON(), h, (0, -.006, 0), .018, .016, (PI / 2 - .2, 0, 0))

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .0, .45))
        x.set(t, (-.8, .1 + .2 * math.sin(2 * t)), 1. if (lt % 2.3) < .12 else 0., tilt=-1.0, yaw=-.75)
        bu(T, t, lt, b, lerp(-.75, -.30, k), 1.45, .75, z=.06 * k, look=(.6, .6), wide=.9 * k, brow=-.4, tilt=.12 * math.sin(1.4 * t), nod=-.14, arms=(1.3, 1.9), blink=lt - 1.3)
        dolly(u, (-1.05, -.55, 1.55), (-.05, -.85, 1.35), (.05, 1.6, 1.35), (.08, 1.55, 1.35), 21, (-.05, .05))
        return {}
    return anim


def s_check(S, T):
    """They examined it: the workbench from above; the eye in parts, laid out in rows like a watch: rings, lenses, screws; a big magnifying glass goes over it, everything under it large."""
    P.air("har31", .8)
    box(O.WOOD(1), None, (0, 2, .72), (5, 3, .08), bevel=.01)
    K.light("AREA", (-1.4, .8, 2.9), 62, (1, .80, .50), .9, (0, 2, .8))
    cl = K.pbr("r_clo", (.60, .42, .20), .95, bump=.4, bscale=90)
    box(cl, None, (0, 2, .765), (2.6, 1.7, .012), bevel=0)
    PT = []
    for i in range(5):
        e = K.empty("prt", (-.95 + .47 * i, 2.45, .79))
        [lambda: V.lathe("prt", [(.10, 0), (.16, .05), (.16, .20), (.13, .24)], U.STEEL(), e, n=60), lambda: ring(O.BRASS(), e, (0, 0, .02), .15, .022),
         lambda: ball(O.IVOR(), e, (0, 0, .05), (.15, .15, .07)), lambda: ball(glow("r_lz1", (1, .30, .04), 1.2), e, (0, 0, .03), (.09, .09, .03)), lambda: ring(U.IRON(), e, (0, 0, .03), .12, .035)][i]()
        PT.append(e)
    for i in range(18):
        e = K.empty("scr", (-1.02 + .12 * i, 2.02, .79))
        cyl(O.BRASS(), e, (0, 0, .03), .028, .025, n=30)
        box(O.INK(), e, (0, 0, .0435), (.045, .008, .004), (0, 0, i * .7), bevel=0)
    for i in range(3):
        o = V.lathe("lns", [(0, .05), (.07, .042), (.125, .012), (.13, 0)], K.pbr("r_lns", (.20, .55, .52), .03, coat=1.), None, n=60)
        o.location = (-.6 + .42 * i, 1.55, .775)
    m = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), m, (0, 0, 0), .26, .026)
    K.tube("mag", [(.27, -.05, 0), (.62, -.18, .03)], .030, O.WOOD(0), m)
    gl = K.empty("glo", (0, 0, 0))
    ball(O.IVOR(), gl, s=(.225, .225, .06))
    p = ball(glow("r_lz1", (1, .30, .04), 1.2), gl, (0, 0, .045), (.115, .115, .025))
    q = ball(O.INK(), gl, (0, 0, .066), (.052, .052, .016))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .65))
        x, y = lerp(-1.25, .02, k) + .02 * math.sin(2 * t), lerp(1.75, 2.45, k)
        m.location = (x, y, 1.10)
        f = ease(seg(u, .55, .68))
        gl.location, gl.scale = (x, y, 1.075), (f + .001,) * 3
        p.location.x = q.location.x = .06 * math.sin(3 * t)
        dolly(u, (-.9, .35, 2.25), (.15, .75, 2.05), (-.25, 2.05, .8), (.05, 2.2, .8), 24, (-.12, .10))
        return {}
    return anim


def s_others(S, T):
    """And other instruments saw what he saw: a row of witnesses in the cafe: a pressure gauge, a compass, a hanging weight, a lamp-eye; all with eyes, all nod together."""
    c = U.Cafe("stage", .95)
    E, Y = [], []
    for i in range(3):
        x = -.85 + .85 * i
        U.barrel((x, 1.85, 0), .95)
        e = K.empty("wit", (x, 1.78, .62))
        if i == 0:
            cyl(O.BRASS(), e, (0, 0, .30), .28, .12, (PI / 2, 0, 0), 80, .02)
            cyl(U.CREAM(), e, (0, -.065, .30), .245, .01, (PI / 2, 0, 0), 80, 0)
            for j in range(9):
                a = -2.2 + .55 * j
                box(O.INK(), e, (.205 * math.sin(a), -.073, .30 + .205 * math.cos(a)), (.012, .006, .04), (0, a, 0), bevel=0)
            n = K.empty("ndl", (0, -.080, .30), e)
            box(U.TERRA(), n, (0, 0, .08), (.014, .006, .19), bevel=0)
            K.tube("wit", [(0, 0, .02), (0, 0, -.02)], .05, O.BRASS(), e)
        elif i == 1:
            V.lathe("wit", [(.0, 0), (.20, .01), (.26, .10), (.27, .30), (.25, .33)], U.TEAL(), e, n=70)
            ball(K.pbr("r_dme", (.10, .32, .30), .05, coat=1.), e, (0, 0, .33), (.245, .245, .20))
            n = K.empty("ndl", (0, 0, .545), e)
            box(U.TERRA(), n, (.09, 0, 0), (.18, .035, .012), bevel=0)
            box(U.CREAM(), n, (-.09, 0, 0), (.18, .035, .012), bevel=0)
        else:
            box(U.SAFF(), e, (0, 0, .28), (.44, .30, .52), bevel=.04)
            n = K.empty("ndl", (0, -.16, .42), e)
            K.tube("wit", [(0, 0, 0), (0, 0, -.20)], .010, U.IRON(), n)
            ball(U.IRON(), n, (0, 0, -.21), .04)
        E.append((e, n))
        for q in (-1, 1):
            y = K.empty("wey", (q * .10, (-.09, -.255, -.16)[i], (.36, .22, .47)[i]), e)
            ball(O.IVOR(), y, s=(.075, .045, .085))
            Y.append((y, ball(O.INK(), y, (0, -.035, 0), (.030, .018, .036))))

    def anim(t, lt, u):
        c.set(t)
        for i, (e, n) in enumerate(E):
            k = ease(seg(u, .10 + .14 * i, .24 + .14 * i))
            e.rotation_euler.x = .16 * max(0, math.sin(5.2 * (lt - .2 * i))) * k
            e.location.z = .62 + .10 * abs(math.sin(PI * seg(u, .08 + .14 * i, .24 + .14 * i)))
            if i == 0:
                n.rotation_euler.y = -2.2 + 3.9 * k + .12 * math.sin(17 * t)
            elif i == 1:
                n.rotation_euler.z = 2.4 * (1 - k) + .3 * math.sin(4 * t)
            else:
                n.rotation_euler.y = .5 * math.sin(4.5 * t)
        for j, (y, p) in enumerate(Y):
            y.scale.z = .1 if (t + .9 * (j // 2)) % 2.4 < .12 else 1
            p.location = (.030 * math.sin(1.2 * t), -.035, .012)
        dolly(u, (-1.15, -1.25, 1.25), (.55, -1.15, 1.05), (-.25, 1.75, .92), (.12, 1.75, .95), 21, (.05, -.05))
        return {}
    return anim


def s_fall(S, T):
    """And the platform? did it fall? Burghi builds it from sugar cubes and spoons on a cafe table, slowly takes his claws away; it wobbles... everybody holds his breath."""
    c = U.Cafe("window", .9)
    P.table(.05, 1.45, .66, .62)
    b = U.burghi()
    R_ = K.empty("sgr", (.05, 1.30, .68))
    for x in (-.15, .15):
        for y in (-.10, .10):
            for j in range(3):
                box(U.CREAM(), R_, (x + .006 * (j % 2), y, .05 + .092 * j), (.088, .088, .088), (0, 0, .15 * j), bevel=.012)
    box(O.WOOD(1), R_, (0, 0, .30), (.48, .36, .035), bevel=.008)
    for i, (x, s) in enumerate(((-.12, .09), (.03, .13), (.15, .07))):
        box((U.CREAM(), U.TERRA(), U.TEAL())[i], R_, (x, 0, .32 + s / 2), (.11, .15, s), bevel=.01)
    ball(O.IVOR(), R_, (0, -.12, .265), (.034, .034, .02))
    ball(O.INK(), R_, (0, -.125, .250), (.015, .015, .010))

    def anim(t, lt, u):
        c.set(t)
        k = seg(u, .35, .6)
        R_.rotation_euler.y = .07 * math.sin(7 * t) * k
        R_.rotation_euler.x = .03 * math.sin(5.3 * t) * k
        bu(T, t, lt, b, .02, 1.98, .0, z=.10, look=(.3 * math.sin(4 * t) * k, -.8), wide=.3 + .7 * k, brow=-.7, tilt=.05 * math.sin(7 * t) * k, nod=.16, arms=(1.35 + .5 * k, 1.35 + .5 * k), blink=lt - .6)
        dolly(u, (.70, -.55, 1.05), (-.35, -.40, 1.25), (.05, 1.5, 1.0), (.04, 1.5, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_stand(S, T):
    """It survived, with small damage, and nobody was hurt: clear evening, the platform stands on its legs; under the deck a bent ladder hangs; the crew, small, wave from the rail."""
    P.air("har31", 1.25)
    o = U.Ocean(U.GLASSW(0), (-50, 50), (-6, 110), (200, 170), 0., 0, pw=1.6)
    r = U.Rig((.6, 13.5, .4), 1.1)
    K.light("AREA", (-7, 1, 9), 1500, (1, .72, .36), 3.5, (0, 13, 5)).visible_glossy = False
    e = K.empty("lad", (-1.0, 10.95, 5.75))
    for x in (0, .32):
        K.tube("lad", [(x, 0, 0), (x, 0, -.8), (x + .35, 0, -1.5), (x + .30, 0, -1.9)], .035, U.SAFF(), e)
    for j in range(6):
        z_ = -.25 * j - .1
        d = max(0, -z_ - .8) * .5
        K.tube("lad", [(d, 0, z_), (d + .32, 0, z_)], .026, U.SAFF(), e)
    F_ = [folk(("sailor", "officer", "mason", "clerk2")[i], (-1.4 + 1.15 * i, 10.95, 6.18), 0, .62) for i in range(4)]

    def anim(t, lt, u):
        o.set(t, .45)
        r.L.set(t, (.5 * math.sin(t), 0), 1. if (lt % 2) < .12 else 0., length=4.5)
        e.rotation_euler.y = .14 * math.sin(2.1 * t)
        for i, f in enumerate(F_):
            s = math.sin(9 * t + 1.7 * i)
            f.pose(t + i, brow=.4, wide=.3, a=(.34 + .10 * s, -.1, 1.36), b=(-.30, -.1, .70), talk=.4 * abs(s), blink=(t + i) % 2.7)
        dolly(u, (-4.2, 1.5, 3.4), (-1.9, 2.9, 5.0), (.0, 13, 5.2), (.25, 13, 5.75), 21, (-.06, .05))
        return {}
    return anim


def s_back(S, T):
    """Give me back the fish! Burghi takes hold of its tail; the captain holds its head; the fish is stretched and looks from one to the other."""
    c = U.Cafe("stage", 1.)
    f = folk("captain", (.72, 1.75, 0), -.35, .98)
    g = U.Fish(.95, (.20, 1.45, .92), base=False)
    b = U.burghi()

    def anim(t, lt, u):
        c.set(t)
        s = math.sin(6 * t)
        g.E.location = (.16 + .05 * s, 1.42, .95 + .012 * math.sin(12 * t))
        g.E.scale = (.95 * (1.12 + .08 * s), .95, .88)
        g.set(t, .1, (.9 * (1 if math.sin(3 * t) > 0 else -1), .2), PI)
        f.pose(t, look=(-.8, -.1), wide=.8, brow=-.6, lean=-.05 * s, a=(.05, -.42, .92), b=(-.33, -.34, .92), blink=lt - 1.2, talk=.3 * abs(s))
        bu(T, t, lt, b, -.52 + .04 * s, 1.72, .55, look=(.9, -.1), wide=.5, brow=-1, tilt=-.10 + .05 * s, arms=(1.9, 1.75), blink=lt - 2.)
        dolly(u, (-.45, -1.25, 1.25), (.35, -.95, 1.15), (.08, 1.65, 1.02), (.10, 1.6, 1.02), 21, (.06, -.05))
        return {}
    return anim


def s_tug(S, T):
    """Why do you want it now? Ziad between them, both hands open; the fish goes past his nose, to the left, to the right."""
    c = U.Cafe("stage", 1.)
    z = U.ziad((0, 1.95, 0), 0)
    g = U.Fish(1.05, (0, 1.2, 1.35), base=False)
    f = folk("captain", (1.02, 1.45, 0), -.75, .98)
    b = U.burghi()

    def anim(t, lt, u):
        c.set(t)
        s = math.sin(3.4 * t)
        g.E.location = (.50 * s, 1.22, 1.02 + .03 * math.sin(6.8 * t))
        g.set(t, .3, (0, .8), .25 * s)
        zi(T, t, z, (.46, -.30, 1.16, 0, .4), (-.46, -.30, 1.16, 0, .4), 1, yaw=.42 * math.sin(3.4 * t - .4), pitch=.10, brows=.7, blink=lt - .9)
        f.pose(t, look=(-.8, .1), wide=.4, brow=-.5, lean=.08 * s, a=(.18, -.42, .85), b=(-.18, -.42, .85), blink=lt - .4)
        bu(T, t, lt, b, -1.02 + .06 * s, 1.45, .85, look=(.8, .1), wide=.4, brow=-.8, tilt=.08 * s, arms=(1.7, 1.8), blink=lt - 1.6)
        dolly(u, (.45, -1.35, 1.25), (-.30, -1.15, 1.35), (0, 1.7, 1.18), (0, 1.7, 1.22), 21, (-.05, .05))
        return {}
    return anim


def s_liars(S, T):
    """Because he is truthful! This is a prize for liars: Burghi holds the fish high like a judge; the crowd's hands go up to it from below; the captain looks proud and sad at once."""
    c = U.Cafe("stage", 1., crowd=0)
    b = U.burghi()
    g = U.Fish(.95, (0, 0, 0), base=False)
    f = folk("captain", (.80, 1.95, 0), -.25, .98)
    F_ = [folk(k, (-1.05 + .75 * i, .55 + .12 * (i % 2), -.40), PI + .10 * i, .9) for i, k in enumerate(("mason", "clerk2", "sailor", "clerk1"))]

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .05, .30))
        g.E.location = (-.16 + .02 * math.sin(5 * t), 1.40, lerp(1.0, 1.88, k))
        g.set(t, .8, (.2, -.6), .15 * math.sin(2 * t))
        bu(T, t, lt, b, -.16, 1.68, .05, look=(0, .9 * k), wide=.4, brow=.2, tilt=.05 * math.sin(4 * t), arms=(1.4 + 1.7 * k, 1.4 + 1.7 * k), blink=lt - 1.2)
        f.pose(t, look=(-.6, .7), wide=.2, brow=lerp(-.6, .7, seg(u, .4, .7)), nod=.05, a=(.17, -.30, .62), b=(-.17, -.30, .62), blink=lt - 1.8)
        for i, q in enumerate(F_):
            s = math.sin(6 * t + 1.6 * i)
            q.pose(t + i, look=(0, .5), a=(.26, -.22, 1.42 + .06 * s), b=(-.26, -.22, 1.36 - .06 * s), blink=9, bob=.03 * s)
        dolly(u, (-.65, -1.85, 1.15), (.25, -1.55, 1.25), (0, 1.6, 1.22), (.08, 1.6, 1.32), 22, (.05, -.05))
        return {}
    return anim


def s_heads(S, T):
    """Then we must apologise: Ziad takes off an invisible hat; behind him a whole row of guests lowers the heads at the same moment; caps fall down, one, two, three."""
    c = U.Cafe("stage", .85)
    z = U.ziad((-.55, 1.35, 0), .10)
    F_ = [folk(k, (-.05 + .62 * i, 2.05 - .10 * (i % 2), 0), -.12, .92) for i, k in enumerate(("officer", "mason", "clerk2"))]
    H_ = [V.lathe("cap", [(.0, .10), (.12, .095), (.17, .05), (.17, 0), (.20, -.005), (.17, .0)], (U.NAVY(), U.TEAL(), U.TERRA())[i], None, n=60) for i in range(3)]

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .25, .45))
        zi(T, t, z, (.14, -.40, 1.18, .5, .7), (-.42, -.18, .92, .1, .3), 1, yaw=.05, pitch=.10 + .22 * k, brows=-.4, blink=lt - .7)
        for i, f in enumerate(F_):
            j = ease(seg(u, .28 + .05 * i, .48 + .05 * i))
            f.pose(t + i, look=(0, -.7 * j), brow=-.5, nod=.55 * j, lean=.06 * j, a=(.12, -.30, .62), b=(-.12, -.30, .62), blink=9 if j < .5 else .09)
            h = max(0, lt - (.46 + .10 * i) * T_len(lt, u))
            x, y = -.05 + .62 * i, 2.05 - .10 * (i % 2)
            zz = 1.42 - 4.9 * h * h
            H_[i].location = (x, y - .30 - .25 * min(h, .5), max(.03, zz))
            H_[i].rotation_euler.x = 2.2 * min(h, .5)
            H_[i].scale = (1.,) * 3 if h > 0 else (.001,) * 3
        dolly(u, (-.95, -1.35, 1.35), (.05, -1.25, 1.20), (-.02, 1.7, 1.10), (.10, 1.7, 1.02), 21, (-.04, .05))
        return {}
    return anim


def T_len(lt, u):
    return lt / max(u, 1e-3)


def s_letters(S, T):
    """I shall write a letter: Burghi at a small table, two pens at once in both claws, sheets fly up behind him; a sheet with «we are sorry» comes at the lens."""
    c = U.Cafe("window", .95)
    P.table(0, 1.35, .66, .72)
    b = U.burghi()
    pg = K.pbr("r_ppg", (.80, .70, .50), .95)
    for i in range(8):
        box(pg, None, (.45, 1.40, .672 + .012 * i), (.30, .22, .011), (0, 0, .2 * math.sin(3 * i)), bevel=0)
    N = [K.empty("pn%d" % i, (0, 0, 0)) for i in range(2)]
    for e in N:
        K.tube("pnc", [(0, 0, 0), (.05, .06, .22)], .011, U.TERRA(), e)
        ball(O.INK(), e, s=(.012, .012, .016))
    q = np.random.default_rng(12).random((12, 4))
    PG = [box(pg, None, (0, -20, 0), (.30, .003, .22), bevel=0) for _ in range(12)]
    sg = OK.sign("s31_sorry.png", 1.15, .48, None, (0, -20, 0))
    st = [box(pg, None, (-.18 + .36 * i, 1.22, .672), (.26, .20, .004), bevel=0) for i in range(2)]

    def anim(t, lt, u):
        c.set(t)
        s = [math.sin(16 * t + 2 * i) for i in range(2)]
        for i, e in enumerate(N):
            e.location = (-.18 + .36 * i + .09 * ((1.6 * t + .5 * i) % 1 - .5), 1.20 + .012 * s[i], .685)
        bu(T, t, lt, b, 0, 1.90, .0, z=.06, look=(.8 * math.sin(6 * t), -.8), wide=.4, brow=-.8, tilt=.08 * math.sin(6 * t), nod=.16, arms=(1.35 + .08 * s[0], 1.35 + .08 * s[1]), blink=lt - 1.4)
        for i, o in enumerate(PG):
            k = ((lt + 2.6 * q[i, 0]) / 1.7) % 1
            o.location = (1.9 * (q[i, 1] - .5) * (.4 + k), 2.35 + .3 * q[i, 2], .7 + 3.4 * k - 2.0 * k * k)
            o.rotation_euler = (3 * k * q[i, 2], 4 * k * (q[i, 3] - .5), 2 * k)
        k = ease(seg(u, .45, .80))
        o = sg if hasattr(sg, "location") else sg[0]
        o.location = (lerp(.1, -.12, k), lerp(1.4, .42, k), lerp(.72, 1.42, k)) if k > 0 else (0, -20, 0)
        o.rotation_euler = (lerp(-1.3, -.05, k), .10 * math.sin(3 * t), .05)
        dolly(u, (.75, -1.15, 1.25), (-.25, -1.05, 1.35), (0, 1.6, .98), (0, 1.6, 1.08), 22, (-.05, .05))
        return {}
    return anim


def s_mail(S, T):
    """To every sailor for two hundred years: sacks and sacks; envelopes fly out of the cafe door in a long line over the harbour, like a flock of birds, to the ships on the horizon."""
    P.air("har31", 1.25)
    o = U.Ocean(U.GLASSW(0), (-50, 50), (2.6, 120), (170, 150), -.35, 0, pw=1.6)
    U.planks(-3, 2.5, 6)
    b = U.burghi()
    K.light("AREA", (-2.4, -1.9, 3.1), 110, (1, .74, .40), 1.2, (0, 1.6, 1.)).visible_glossy = False
    for i in range(3):
        V.lathe("sck", [(0, 0), (.24, .02), (.30, .22), (.24, .46), (.13, .54), (.17, .64), (.14, .62)], K.pbr("r_sck", (.42, .27, .11), .95, bump=.8, bscale=50), None, n=60).location = (-1.15 + .52 * i, 1.95 + .25 * (i % 2), 0)
    BT = [papership_far(i) for i in range(4)]
    n = 46
    EN = []
    m1, m2 = K.pbr("r_ppg", (.80, .70, .50), .95), U.TERRA()
    for i in range(n):
        e = K.empty("env", (0, 0, 0))
        for s in (-1, 1):
            w = K.mesh("env", [(0, -.075, 0), (0, .075, 0), (s * .15, .075, 0), (s * .15, -.075, 0)], [(0, 1, 2, 3)], m1, e, smooth=False)
            w.modifiers.new("t", "SOLIDIFY").thickness = .004
            if s > 0:
                box(m2, w, (.10, .035, .004), (.045, .05, .003), bevel=0)
            EN.append((e, w, s, i))
    q = np.random.default_rng(3).random((n, 3))

    def anim(t, lt, u):
        o.set(t, .4)
        for i, e in enumerate(BT):
            o.ride(e, -9 + 6.5 * i, 34 + 5 * (i % 2), .1 * math.sin(t + i), .5, .1)
        for e, w, s, i in EN:
            k = ((i / n) + .16 * t) % 1
            y = 1.7 + 30 * k ** 1.7
            e.location = (-.45 + 3.4 * k * math.sin(2.2 * k + .5) + .5 * (q[i, 0] - .5) * (1 + 6 * k), y, 1.0 + 3.6 * math.sin(PI * min(1, .9 * k + .05)) + .5 * (q[i, 1] - .5))
            e.scale = (1 + 2.6 * k,) * 3
            e.rotation_euler = (.35, 0, -.3 + .5 * q[i, 2])
            w.rotation_euler.y = -s * (.25 + .6 * math.sin(11 * t + 2 * i))
        a = math.sin(9 * lt)
        bu(T, t, lt, b, .55, 1.70, PI - .75, look=(.3, .6), wide=.4, brow=.6, tilt=.06 * a, arms=(2.2 + .4 * a, 2.0 - .4 * a), blink=9)
        dolly(u, (.55, -1.85, 1.15), (-.25, -1.45, 1.55), (-.05, 4, 1.45), (.1, 4, 1.85), 21, (.05, -.05))
        return {}
    return anim


def papership_far(i):
    e = K.empty("far", (0, 0, 0))
    U.papership(e, 5.5)
    return e


def s_stamps(S, T):
    """Take many stamps with you: Ziad pulls a strip of stamps out of his pocket; it does not end; Burghi has them stuck all over head and belly."""
    c = U.Cafe("stage", .95)
    z = U.ziad((-.48, 1.75, 0), .18)
    b = U.burghi()
    hd = bpy.data.objects["b_head"]
    cols = (U.TERRA(), U.SAFF(), U.TEAL(), U.NAVY())
    for i, (x, y, zz, r) in enumerate(((-.17, -.24, .12, .3), (.20, -.22, .14, -.3), (.02, -.285, -.02, .1))):
        e = K.empty("stk", (x, y - .03, zz), hd)
        e.rotation_euler = (0, r, x * 2)
        box(U.CREAM(), e, size=(.11, .008, .13), bevel=0)
        box(cols[i], e, (0, -.005, 0), (.085, .006, .10), bevel=0)
    n = 13
    ST = []
    for i in range(n):
        e = K.empty("stm", (0, 0, 0))
        box(U.CREAM(), e, size=(.112, .006, .135), bevel=0)
        box(cols[i % 4], e, (0, -.004, 0), (.088, .005, .108), bevel=0)
        ball(U.CREAM(), e, (0, -.007, 0), (.022, .003, .030))
        ST.append(e)

    def anim(t, lt, u):
        c.set(t)
        k = lerp(.35, 1., ease(seg(u, .0, .8)))
        P0, P1, P2, P3 = np.array([-.20, 1.42, 1.02]), np.array([-.05, 1.10, 1.45]), np.array([.35, 1.15, .75]), np.array([.62, 1.45, 1.02])
        for i, e in enumerate(ST):
            s = i / (n - 1) * k * 1.25
            if s <= 1:
                p = (1 - s) ** 3 * P0 + 3 * s * (1 - s) ** 2 * P1 + 3 * s * s * (1 - s) * P2 + s ** 3 * P3
                d = 3 * (1 - s) ** 2 * (P1 - P0) + 6 * s * (1 - s) * (P2 - P1) + 3 * s * s * (P3 - P2)
                p[2] += .03 * math.sin(6 * s + 4 * t)
            else:
                p, d = P3 + np.array([.10 * (s - 1), .0, -1.9 * (s - 1)]), np.array([.05, 0, -1.])
            e.location = p
            e.rotation_euler = (0, -math.atan2(d[2], d[0]), 0)
            e.scale = (1 if i == 0 or k > .36 else 1,) * 3
        zi(T, t, z, (.36, -.38, 1.10, .2, .5), (-.30, -.16, .92, .1, .3), 1, yaw=.40, pitch=.08, brows=.5, blink=lt - 1.)
        bu(T, t, lt, b, .62, 1.78, -.45, look=(-.6 + 1.2 * ((lt * .7) % 1), -.3), wide=.4, brow=.5, tilt=.10 * math.sin(3 * t), arms=(1.9, 1.5), blink=lt - .7)
        dolly(u, (-.55, -1.15, 1.35), (.35, -1.05, 1.15), (.0, 1.65, 1.10), (.12, 1.65, 1.08), 21, (.05, -.05))
        return {}
    return anim
