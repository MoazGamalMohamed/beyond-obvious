"""FILM 25, scene 6: the theatre. How a great star should die: with a bang. And this one: pfff."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "OpenStax"), (5, 5, "Simons Foundation")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_hall)), dict(t0=w(0) - .3, f=live(s_box)), dict(t0=g(0, .52), f=live(s_star)), dict(t0=w(1) - .3, f=live(s_flash)), dict(t0=w(2) - .3, f=live(s_gear)), dict(t0=e(2) + .15, f=live(s_drum)), dict(t0=w(3) - .3, f=live(s_cover)),
            dict(t0=e(3) + .15, f=live(s_pff)), dict(t0=w(4) - .3, f=live(s_ticket)), dict(t0=w(5) - .3, f=live(s_scholars)), dict(t0=w(6) - .3, f=live(s_forgot))]


def scene_star(loc=(0, 3.9, 1.45), s=.95, es=.58):
    """The star on the stage, on a small velvet stool, with a paper crown."""
    SR = O.Star(loc, s, es=es)
    CR = K.empty("crw", (0, .05, .93), SR.E)
    n = 40
    v = []
    for i in range(n + 1):
        a = 2 * PI * i / n
        v += [(.50 * math.cos(a), .50 * math.sin(a), 0), (.56 * math.cos(a), .56 * math.sin(a), .42 if i % 4 == 0 else (.20 if i % 4 == 2 else .31))]
    K.mesh("cw", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], O.EMER(), CR, smooth=False)
    K.prim("torus", "cw", O.IVOR(), CR, major_radius=.50, minor_radius=.05, major_segments=60)
    return SR


def heads(P, seed=3):
    """The audience from behind: people of the star world in the stalls."""
    KD = ["mason", "clerk1", "clerk2", "miner2"]
    F = []
    for i, (x, y) in enumerate(P):
        f = O.scholar(i % 3 + 1, (x, y, -1.25), PI, .95) if i % 2 else __import__("wire").Folk(KD[(i // 2) % 4], (x, y, -1.25), PI, .95)
        F.append(f)
        K.prim("cube", "se", mat("o_se", (.32, .045, .012), .9, sss=.05), None, loc=(x, y - .26, -.72), scale=(.28, .07, .48), size=2, bevel=.05)
    return F


def s_hall(S, T):
    """The hall: gold arch, red-brown curtain, foot lights; heads in the stalls; the curtain breathes, then parts by a hand."""
    f1, f2 = O.theatre(1.)
    F = heads([(-1.9 + .76 * i, .1) for i in range(6)] + [(-1.5 + .76 * i, -1.0) for i in range(5)])
    SR = scene_star()
    for x in (-2.6, 2.6):
        K.light('AREA', (x, -1.6, 2.4), 45, (1, .74, .40), .8, (0, -.4, .2)).visible_glossy = False

    def anim(t, lt, u):
        k = .16 * ease(seg(u, .45, 1))
        f1(.0 + k, t)
        f2(.0 + k, t)
        SR.set(t, (0, 0), .4, .1)
        for i, f in enumerate(F):
            f.pose(t + i, yaw=.35 * math.sin(.9 * t + 2 * i), tilt=.05 * math.sin(1.3 * t + i))
        cam((lerp(-1.5, .2, ease(u)), lerp(-4.3, -3.2, ease(u)), lerp(2.3, 1.45, ease(u))), (0, 2.2, lerp(1.35, 1.45, u)), 19, roll=lerp(-.06, .02, u))
        return {}
    return anim


def glasses(par=None):
    """Opera glasses, look along -y. Gold with emerald bands."""
    E = K.empty("opg", (0, 0, 0), par)
    for s in (-1, 1):
        V.lathe("og", [(.030, 0), (.034, .02), (.030, .05), (.040, .09), (.050, .15), (.054, .16), (.050, .162), (.046, .155), (0, .150)], O.GOLD(), K.empty("oge", (s * .062, .0, 0), E), n=50)
        K.prim("torus", "og", O.EMER(), E, loc=(s * .062, 0, .10), major_radius=.044, minor_radius=.008, major_segments=40)
    K.prim("cylinder", "og", O.BRASS(), E, loc=(0, 0, .07), rot=(0, PI / 2, 0), radius=.012, depth=.08, vertices=20)
    E.rotation_euler.x = PI / 2
    return E


def s_box(S, T):
    """In the box: I have got it! It died! And great ones do not die quietly... The two behind the gold balustrade; Burghi with opera glasses the wrong way round."""
    O.back(3.4, seed=91, w=6, h=4.5, lamps=((-1.6, 2.4, 2.7), (1.6, 2.4, 2.7)))
    O.box((0, 0, 0), 2.6, .82)
    O.curtain(-2.6, -1.05, .3, 3.2, 0, (.40, .055, .012), name="cb1")[1](.1, 0)
    O.curtain(1.05, 2.6, .3, 3.2, 0, (.40, .055, .012), name="cb2")[1](.1, 0)
    b, z = O.burghi(), O.ziad()
    GL = glasses()

    def anim(t, lt, u):
        up = ease(seg(lt, .8, 1.3))
        bu(T, t, lt, b, -.42, .55, .10 + .3 * math.sin(2 * lt), z=.10, look=(.3 * math.sin(3 * lt), 0), wide=1, brow=.8, tilt=.08 * math.sin(5 * lt), arms=(1.1, lerp(1.6, 2.9, up)), blink=9)
        z.location, z.rotation_euler = (.48, .62, 0), (0, 0, -.35)
        zi(T, t, z, None, (-.16, -.40, 1.06, -.2, .7), .9, yaw=-.30, brows=.4, blink=lt - .9)
        bpy.context.view_layer.update()
        GL.location, GL.rotation_euler = O.claw(1) + Vector((0, -.05, .06)), (PI / 2 + .1, .3 * math.sin(4 * lt), .2)
        cam((lerp(.55, -.25, u), lerp(-2.0, -1.65, u), lerp(1.35, 1.25, u)), (0, .5, 1.28), 21, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_star(S, T):
    """...no: they explode! The curtain flies open: in the light stands the star with a paper crown, very solemn."""
    f1, f2 = O.theatre(1.)
    SR = scene_star()
    SP = K.light("SPOT", (0, .6, 5.2), 420, (1, .84, .52), .2, (0, 3.9, 1.3))
    SP.data.spot_size, SP.data.spot_blend = .55, .4

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .7))
        f1(k, t)
        f2(k, t)
        SR.set(t, (0, lerp(.6, -.1, u)), .2, .05, lt - 1.1, 1.1, .9, brow=.8, nod=.05 * math.sin(2 * lt))
        cam((lerp(.8, .0, ease(u)), lerp(-1.6, .1, ease(u)), lerp(.65, 1.05, u)), (0, 3.4, 1.55), 21, roll=lerp(.07, 0, u))
        return {}
    return anim


def s_flash(S, T):
    """One star explodes and shines like a whole galaxy. A pair of scales in the black: on one pan a galaxy, on the other one exploding star; and the beam stands level."""
    O.space()
    st = O.stars(900, 92)
    B_ = K.empty("bal", (0, 2.4, .95))
    K.tube("ba", [(-1.25, 0, 0), (-.6, 0, .07), (0, 0, .03), (.6, 0, .07), (1.25, 0, 0)], .030, O.GOLD(), B_, [.7, 1, 1.3, 1, .7])
    K.prim("uv_sphere", "ba", O.GOLD(), B_, radius=.075, segments=30, ring_count=20)
    V.lathe("ba", [(.34, -1.75), (.33, -1.70), (.08, -1.62), (.035, -1.4), (.03, -.05), (.05, .0)], O.GOLD(), K.empty("bae", (0, 2.4, .95)), n=60)
    PN = []
    for s in (-1, 1):
        P_ = K.empty("pan", (s * 1.25, 2.4, .95))
        for a in (0, 2.1, 4.2):
            K.tube("ba", [(0, 0, 0), (.42 * math.cos(a), .42 * math.sin(a), -.95)], .006, O.BRASS(), P_)
        V.lathe("ba", [(0, -1.10), (.25, -1.07), (.42, -.96), (.44, -.94), (.41, -.94), (.24, -1.04), (0, -1.07)], O.GOLD(), K.empty("pae", (0, 0, 0), P_), n=60)
        PN.append((P_, s))
    G = O.Galaxy((0, 0, -.62), .62, r=.006, par=PN[0][0])
    n = 2600
    q = np.random.default_rng(6)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    v = q.random(n) ** .4
    D1, D2 = W.Dots(n // 2, (1, .56, .10), 2.2, "o_x1", PN[1][0]), W.Dots(n // 2, (1, .26, .01), 1.8, "o_x2", PN[1][0])
    SR = O.Star((0, 0, -.62), .17, es=1.2, flames=14, par=PN[1][0])
    l = K.light("POINT", (1.25, 2.1, .4), 0, (1, .70, .32), .2)

    def anim(t, lt, u):
        st(t)
        G.set(t)
        k = seg(u, .28, 1)
        x = 1 - (1 - k) ** 3
        a = lerp(-.24, 0, ease(seg(u, .28, .55))) + .05 * math.exp(-6 * k) * math.sin(22 * k) * (k > 0)
        B_.rotation_euler.y = a
        for P_, s in PN:
            P_.location = (s * 1.25 * math.cos(a), 2.4, .95 - s * 1.25 * math.sin(a))
        SR.set(t, (0, 0), 1, .3, 9, 1 + 2 * seg(u, .15, .28), 1)
        for o in O.under(SR.E):
            o.hide_render = k > .03
        R = .10 + .62 * x
        P = np.array([0, 0, -.62]) + d * (v * R)[:, None]
        s_ = (.006 + .010 * (1 - k)) * (k > 0)
        D1.set(P[:n // 2] if k > 0 else P[:n // 2] * 0 + 50, s_)
        D2.set(P[n // 2:] if k > 0 else P[n // 2:] * 0 + 50, s_ * 1.2)
        l.data.energy = 160 * math.exp(-2.2 * k) * (k > 0)
        cam((lerp(-.7, .45, u), lerp(-1.7, -1.1, u), lerp(.75, .40, u)), (0, 2.4, .32), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def cap(par):
    """A colander worn as a helmet."""
    E = K.empty("cap", (0, .02, .30), par)
    n, m = 60, 14
    v, f = [], []
    for j in range(m):
        a = (PI / 2) * j / (m - 1)
        for i in range(n):
            c = 2 * PI * i / n
            v.append((.36 * math.cos(a) * math.cos(c), .36 * math.cos(a) * math.sin(c), .30 * math.sin(a)))
    for j in range(m - 1):
        for i in range(n):
            if j in (2, 4, 6, 8) and i % 3 == 0:
                continue
            f.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    o = K.mesh("cp", v, f, O.BRASS(), E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .012
    K.prim("torus", "cp", O.BRASS(), E, major_radius=.372, minor_radius=.016, major_segments=70)
    for s in (-1, 1):
        K.tube("cp", [(s * .37, -.07, 0), (s * .47, -.05, .02), (s * .47, .05, .02), (s * .37, .07, 0)], .014, O.BRASS(), E)
    return E


def brolly(par=None, r=.62):
    """An umbrella, green and honey panels, handle at the origin, up along z."""
    E = K.empty("bro", (0, 0, 0), par)
    k, m = 8, 8
    for i in range(k):
        v = []
        for j in range(m + 1):
            q = j / m
            for h in range(5):
                a = 2 * PI * (i + h / 4) / k
                rr = r * q * (1 - .07 * math.sin(PI * h / 4) * q)
                v.append((rr * math.cos(a), rr * math.sin(a), .95 - .30 * q * q))
        K.mesh("br", v, [(j * 5 + h, j * 5 + h + 1, (j + 1) * 5 + h + 1, (j + 1) * 5 + h) for j in range(m) for h in range(4)], O.EMER() if i % 2 else mat("o_ho", (.86, .42, .03), .6, sss=.1), E)
    K.prim("cylinder", "br", O.WOOD(1), E, loc=(0, 0, .48), radius=.012, depth=1.02, vertices=16)
    K.tube("br", [(0, 0, 0), (0, 0, -.06), (.03, 0, -.10), (.07, 0, -.09), (.075, 0, -.05)], .015, O.WOOD(2), E)
    return E


def s_gear(S, T):
    """That is why I brought ear plugs! And a helmet! And an umbrella! Three hits: a cork in each ear, a kitchen sieve on the head, the umbrella opens."""
    O.back(3.0, seed=93, w=12, h=6)
    O.box((0, 0, 0), 2.6, .72)
    b = O.burghi()
    H = bpy.data.objects["b_head"]
    CK = [K.prim("cylinder", "ck", mat("o_ck", (.66, .40, .16), .9, bump=1.2, bscale=40), H, loc=(s * .37, 0, .19), rot=(0, PI / 2, 0), radius=.045, depth=.09, vertices=26, bevel=.01) for s in (-1, 1)]
    CP = cap(H)
    BR = brolly()

    def anim(t, lt, u):
        a, c, d = ease(seg(u, .22, .34)), ease(seg(u, .50, .60)), ease(seg(u, .74, .86))
        for s, o in zip((-1, 1), CK):
            o.location.x = s * lerp(.95, .37, a)
            o.hide_render = u < .20
        CP.location.z = lerp(1.6, .30, c)
        CP.hide_render = False
        for o in O.under(CP):
            o.hide_render = u < .46
        hit = .05 * math.exp(-((u - .61) / .03) ** 2)
        bu(T, t, lt, b, 0, .45, .10 * math.sin(3 * lt), z=.05 - hit, look=(0, .5 * (1 - c)), wide=.7, brow=.7, tilt=.07 * math.sin(6 * lt), arms=(lerp(1.0, 1.5, c), lerp(.9, 2.35, d)), blink=lt - 1.6)
        bpy.context.view_layer.update()
        BR.location, BR.rotation_euler = O.claw(1), (.05, .10, .5 * lt)
        s = lerp(.10, 1, d)
        BR.scale = (s, s, 1)
        for o in O.under(BR):
            o.hide_render = d <= 0
        cam((lerp(-.35, .20, u), lerp(-1.75, -2.05, u), lerp(1.15, 1.30, u)), (.05, .45, lerp(1.15, 1.28, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_drum(S, T):
    """The drum roll. Two felt sticks fly over a drum skin, sand dances on it; behind the drum, out in the light, the star swells and trembles."""
    f1, f2 = O.theatre(.9)
    f1(1, 0)
    f2(1, 0)
    SR = scene_star()
    D_ = K.empty("drm", (0, .55, .10))
    K.prim("cylinder", "dr", O.EMER(), D_, loc=(0, 0, .22), radius=.52, depth=.44, vertices=70, bevel=.01)
    K.prim("cylinder", "dr", mat("o_sk", (.84, .70, .46), .6, sss=.3), D_, loc=(0, 0, .445), radius=.51, depth=.02, vertices=70)
    for z in (.02, .43):
        K.prim("torus", "dr", O.GOLD(), D_, loc=(0, 0, z), major_radius=.53, minor_radius=.025, major_segments=80)
    for i in range(20):
        a = 2 * PI * i / 20
        K.tube("dr", [(.54 * math.cos(a), .54 * math.sin(a), .42), (.54 * math.cos(a + .157), .54 * math.sin(a + .157), .03)], .008, O.IVOR(), D_)
        K.tube("dr", [(.54 * math.cos(a), .54 * math.sin(a), .42), (.54 * math.cos(a - .157), .54 * math.sin(a - .157), .03)], .008, O.IVOR(), D_)
    ST = []
    for s in (-1, 1):
        E = K.empty("stk", (s * .55, -.15, .80))
        K.tube("dr", [(0, 0, 0), (-s * .40, .45, -.02)], .014, O.WOOD(1), E)
        K.prim("uv_sphere", "dr", mat("o_fe", (.80, .62, .34), .95, bump=.5, bscale=60), E, loc=(-s * .42, .47, -.02), radius=.055, segments=26, ring_count=18)
        ST.append((E, s))
    q = np.random.default_rng(3)
    a, r, ph = q.uniform(0, 6.28, 160), .46 * q.random(160) ** .5, q.uniform(0, 6.28, 160)
    SD = W.Dots(160, (.62, .36, .10), .0, "o_snd")

    def anim(t, lt, u):
        for E, s in ST:
            E.rotation_euler = (-.16 - .20 * abs(math.sin(26 * lt + (s > 0) * PI / 2)) * (1 + .5 * u) + .14, 0, 0)
        SD.set(np.column_stack([r * np.cos(a), .55 + r * np.sin(a), .565 + (.04 + .10 * u) * np.abs(np.sin(24 * lt + ph))]), .007)
        SR.E.scale = (.95 * (1 + .16 * u),) * 3
        SR.set(t * (1 + 2 * u), (0, 0), 1, .6 * u, 9, 1 + .9 * u, 1.2, brow=-.4, tilt=(.02 + .05 * u) * math.sin(41 * lt))
        cam((lerp(-.45, .10, u), lerp(-1.05, -.80, u), lerp(1.15, .98, u)), (0, 2.2, 1.12), 20, roll=lerp(.05, -.05, u) + .006 * math.sin(50 * lt) * u)
        return {}
    return anim


def s_cover(S, T):
    """It happens now... Cover your head, Ziad! Both sink behind the velvet edge under the umbrella; only eyes and the sieve look over it."""
    O.back(3.0, seed=93, w=12, h=6)
    O.box((0, 0, 0), 2.6, .82)
    b, z = O.burghi(), O.ziad()
    H = bpy.data.objects["b_head"]
    cap(H)
    for s in (-1, 1):
        K.prim("cylinder", "ck", mat("o_ck", (.66, .40, .16), .9, bump=1.2, bscale=40), H, loc=(s * .37, 0, .19), rot=(0, PI / 2, 0), radius=.045, depth=.09, vertices=26, bevel=.01)
    BR = brolly(None, .80)

    def anim(t, lt, u):
        k = ease(seg(u, .50, .85))
        bu(T, t, lt, b, -.34, .40, .15, z=lerp(.05, -.42, k), look=(.0, .1), wide=1, brow=-.5, tilt=.05 * math.sin(14 * lt), arms=(1.8, 1.6), blink=9)
        z.location, z.rotation_euler = (.36, .52, lerp(0, -.72, k)), (0, 0, -.12)
        zi(T, t, z, (.20, -.26, 1.62, .2, .3), (-.20, -.26, 1.62, .2, .3), ease(seg(u, .55, .8)), yaw=.05, pitch=.06 * k, brows=.8, lids=.6, blink=9)
        BR.location, BR.rotation_euler = (0, .55, lerp(1.45, .72, k)), (.08, .10 * math.sin(3 * lt), .3)
        cam((lerp(.40, .0, u), lerp(-1.75, -1.30, ease(u)), lerp(1.30, 1.10, u)), (0, .45, lerp(1.30, 1.06, ease(u))), 21, roll=lerp(-.05, .03, u) + .005 * math.sin(45 * lt))
        return {}
    return anim


def s_pff(S, T):
    """The silence. The star, blown up like a cheek... a tiny pfff: one puff of smoke, the paper crown slips over its eyes; it sinks."""
    f1, f2 = O.theatre(.8)
    f1(1, 0)
    f2(1, 0)
    SR = scene_star()
    CR = [o for o in SR.E.children if o.name.startswith("crw")][0]
    n = 90
    D_ = W.Dots(n, (.70, .60, .40), .08, "o_smk")
    q = np.random.default_rng(1).random((n, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .55, .95))
        s = .95 * (1.16 - .40 * k)
        SR.E.scale = (s, s, s * (1 - .10 * k))
        SR.E.location.z = 1.45 - .30 * k
        SR.set(t, (0, .1), 1 - k, .7 * (u < .52) + .25 * (u > .52), 9, lerp(1.7, .35, k), lerp(1.1, .1, k), brow=lerp(-.4, .6, k), tilt=.03 * math.sin(43 * lt) * (u < .5))
        CR.location.z, CR.rotation_euler.x = lerp(.93, .42, k), .22 * k
        a = np.clip((u - .52) * 2.4 - .25 * q[:, 0], 0, 1)
        D_.set(np.column_stack([.0 + .55 * a * (q[:, 1] - .5) * 1.4, 2.95 - .75 * a, 1.20 + .55 * a * a + .3 * a * (q[:, 2] - .5)]), .09 * np.sin(PI * a) * (.4 + q[:, 3]))
        cam((lerp(-.30, .15, u), lerp(-.35, .05, u), 1.35), (0, 3.4, 1.42), 25, roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_ticket(S, T):
    """Is that all?! I want my ticket money back! Seen from the stage: he hangs over the balustrade, waves the ticket, sieve askew; popcorn flies."""
    O.back(3.4, seed=94, w=12, h=7, lamps=((-1.5, 2.2, 2.9), (1.5, 2.2, 2.9)))
    O.box((0, 0, 0), 2.6, .82)
    b, z = O.burghi(), O.ziad()
    c = cap(bpy.data.objects["b_head"])
    c.rotation_euler, c.location.x = (0, .30, 0), .04
    TK = K.prim("cube", "tk", O.IVOR(), None, scale=(.12, .004, .06), size=2)
    K.prim("cube", "tk", O.EMER(), TK, loc=(-.55, -1.1, 0), scale=(.18, .3, .7), size=2)
    PC = [K.prim("ico_sphere", "pc", mat("o_pc", (.92, .76, .44), .8, bump=1.5, bscale=40, sss=.3), None, subdivisions=3, radius=.026) for _ in range(34)]
    q = np.random.default_rng(8).random((34, 4))

    def anim(t, lt, u):
        bu(T, t, lt, b, -.10, .22, .12 * math.sin(4 * lt), z=.12, look=(.1, -.2), wide=.8, brow=-1.0, tilt=.12 * math.sin(6 * lt), nod=.10, arms=(1.3 + .3 * math.sin(9 * lt), 2.5 + .3 * math.sin(11 * lt)), blink=lt - 1.2)
        z.location, z.rotation_euler = (.72, .75, 0), (0, 0, -.45)
        zi(T, t, z, None, None, 1, yaw=.25, pitch=.05, brows=.3, lids=-.1, blink=lt - .7)
        bpy.context.view_layer.update()
        TK.location, TK.rotation_euler = O.claw(1) + Vector((.03, -.03, .08)), (.2, .3 * math.sin(11 * lt), .2)
        for o, r in zip(PC, q):
            a = (lt * .9 + r[0]) % 1.3
            o.location = (-.45 + 1.7 * (r[1] - .5) * a, .0 - .9 * a * r[2], .95 + 1.7 * a * (.5 + .5 * r[3]) - 1.9 * a * a)
        cam((lerp(-.60, .15, u), lerp(-1.75, -1.45, u), lerp(.62, .80, u)), (.08, .4, 1.24), 20, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_scholars(S, T):
    """And that is what amazed the scholars: nothing exploded. Front row: three of them with fingers in their ears and eyes shut; one eye opens; then the next."""
    O.back(3.6, seed=95, w=12, h=6, lamps=((-1.5, 2.6, 2.9), (1.5, 2.6, 2.9)))
    F = [O.scholar(k, (x, .5, .10), 0, .95) for k, x in ((1, -.74), (2, 0), (3, .74))]
    for x in (-.74, 0, .74):
        K.prim("cube", "se", mat("o_se", (.32, .045, .012), .9, sss=.05), None, loc=(x, .86, .62), scale=(.34, .08, .56), size=2, bevel=.06)
        for s in (-1, 1):
            K.prim("cube", "se", O.GOLD(), None, loc=(x + s * .36, .55, .60), scale=(.03, .34, .03), size=2, bevel=.015)
    KT = K.light("AREA", (0, -1.4, .3), 34, (1, .70, .32), 1.2, (0, .5, 1.2))
    KT.visible_glossy = False

    def anim(t, lt, u):
        for i, f in enumerate(F):
            o = u > .30 + .16 * (1, 0, 2)[i]
            d = ease(seg(u, .60 + .05 * i, .80 + .05 * i))
            f.pose(t + i, look=((.5, 0, -.5)[i] * (u > .72), .05), wide=1. if o else 0, brow=.6 if o else -.4, blink=9 if o else .09, yaw=(.35, 0, -.35)[i] * ease(seg(u, .70, .85)), nod=.03,
                   a=(lerp(.27, .30, d), lerp(-.06, -.25, d), lerp(1.13, .85, d)), b=(-lerp(.27, .30, d), lerp(-.06, -.25, d), lerp(1.13, .85, d)), talk=.6 * d)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.75, -1.50, u), lerp(1.0, 1.20, u)), (0, .5, 1.12), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_forgot(S, T):
    """A star that forgot... to explode?! Only the star's face between the two halves of the curtain, very ashamed; a paper slip with a knot hangs from the crown; it draws the curtain shut."""
    f1, f2 = O.theatre(.9, foot=True)
    SR = scene_star((0, 2.75, 1.25), .66, es=.5)
    b = O.burghi()

    def anim(t, lt, u):
        k = lerp(.22, .10, ease(seg(u, .82, 1)))
        f1(k, t)
        f2(k, t)
        SR.set(t, (.7 * math.sin(2.2 * lt), -.5), .1, .05, lt - .9 if lt < 1.4 else lt - 1.8, .8, .6, brow=1.0, tilt=.08 * math.sin(1.7 * lt), nod=.06)
        bu(T, t, lt, b, -.95, 1.35, PI - .6 + .3, z=-.55, look=(.4, .3), wide=.9, brow=-.4, tilt=.10, arms=(1.0, 1.9), blink=9)
        cam((lerp(.55, .10, u), lerp(-.75, -.35, u), lerp(1.0, 1.15, u)), (-.10, 2.4, 1.16), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim
