"""FILM 35, scene 3: the soup that dances.

Lines: 0 B my plate dances! I will not eat from a plate that dances! | 1 Z this is a small earthquake, and not the first; they began five weeks before | 2 B one earthquake? I can bear it | 3 Z then there were thirty a day | 4 B thirty?! and where did my salt go? | 5 Z and on the last day... three hundred earthquakes! | 6 B my teeth play music! | 7 Z and people heard thunder, and not a cloud in the sky! | 8 B thunder without clouds... so it comes from below! | 9 Z something big was rising, and broke the rock on its way | 10 B and they are eating lunch!"""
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
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dance)), dict(t0=w(1) - .3, f=live(s_lamp)), dict(t0=w(2) - .3, f=live(s_bear)), dict(t0=w(3) - .3, f=live(s_thirty)),
            dict(t0=w(4) - .3, f=live(s_salt)), dict(t0=w(5) - .3, f=live(s_hundred)), dict(t0=w(6) - .3, f=live(s_teeth)), dict(t0=w(7) - .3, f=live(s_thunder)),
            dict(t0=w(8) - .3, f=live(s_below)), dict(t0=w(9) - .3, f=live(s_rising)), dict(t0=w(10) - .3, f=live(s_lunch))]


def salt(par=None):
    E = K.empty("slt", (0, 0, 0), par)
    V.lathe("slt", [(0, 0), (.042, 0), (.050, .02), (.034, .09), (.036, .10), (0, .10)], K.pbr("w_ogl", (.95, .92, .78), .08, coat=1., alpha=.55), E, n=40)
    V.lathe("slt", [(.038, .10), (.038, .125), (.022, .142), (0, .145)], GOLD_(), E, n=40)
    return E


def GOLD_():
    return M.GOLD()


def quake(t, k, a=.012):
    x, z = M.shock(t, a * k)
    return x, z


def s_dance(S, T):
    """Before all this, at lunch: the soup in the plate makes rings, jumps, the beans hop to a beat; the plate turns on the table like a dancer; Burghi with a napkin follows it with a spoon."""
    PT = M.room()
    M.table((0, 2.0, 0), 1.7, .9)
    b = M.burghi()
    E, sf = M.soup((0, 1.75, .66))
    s2, f2 = M.soup((.62, 2.05, .66), .8)
    sp = P.spoon()
    sl = salt()
    sl.location = (-.55, 2.0, .655)

    def anim(t, lt, u):
        k = .6 + .4 * math.sin(3 * t)
        a = 2.6 * t
        x, y = .22 * math.cos(a), 1.72 + .10 * math.sin(a)
        E.location, E.rotation_euler = (x, y, .66 + .022 * abs(math.sin(11 * t))), (.05 * math.sin(11 * t), .05 * math.cos(11 * t), 2 * t)
        sf(t, 1.2)
        s2.location.z = .66 + .012 * abs(math.sin(13 * t))
        f2(t, .8)
        for i, e in enumerate(PT):
            e.rotation_euler = (.10 * math.sin(6 * t + i), .16 * math.sin(7 * t + i), 0)
        bu(T, t, lt, b, .10 * math.cos(a), 2.62, 0, z=.16, look=(.7 * math.cos(a), -.55), wide=1.2, brow=lerp(.3, -.8, seg(u, .45, .6)), tilt=.08 * math.sin(a), arms=(1.7, 1.7 + .2 * math.sin(6 * t)), blink=lt - 1.7)
        sp.location, sp.rotation_euler = (x - .26, y - .1, .92), (.8, .3, 0)
        dolly(u, (-.65, -.35, 1.05), (.25, -.15, 1.35), (.0, 2.2, .82), (.0, 2.2, .90), 23, (-.06, .05))
        return {}
    return anim


def s_lamp(S, T):
    """A small earthquake, not the first: Ziad with a flat hand up to a lamp on a long cord that swings by itself; its light walks over the walls; he stops it with two fingers; it starts again."""
    PT = M.room(.55)
    z = M.ziad((-.15, 2.2, 0), .1)
    p0 = Vector((.42, 1.95, 2.62))
    E, lf = M.lamp((0, 0, 0), 1.1, 34)
    cd = K.tube("crd", [tuple(p0), (.42, 1.95, 1.8)], .008, O.WOOD(0))

    def anim(t, lt, u):
        h = ease(seg(u, .40, .47)) * (1 - ease(seg(u, .56, .62)))
        a = .42 * math.sin(3.6 * t) * (1 - h) + .02 * h
        q = p0 + Vector((math.sin(a) * .86, 0, -math.cos(a) * .86))
        E.location, E.rotation_euler = q - Vector((0, 0, .35)) + Vector((0, 0, 0)), (0, -a, 0)
        A.pts(cd, [tuple(p0), tuple(q)])
        lf(1, t)
        for i, e in enumerate(PT):
            e.rotation_euler = (.03, .20 * math.sin(3.6 * t + .3 * i), 0)
        zi(T, t, z, (lerp(.46, .52, h), -.34, lerp(1.12, 1.40, h), .1, .9), RR, 1, yaw=.35 + .12 * math.sin(3.6 * t) * (1 - h), pitch=-.10, brows=.35, blink=lt - 1.)
        dolly(u, (-.65, -.35, 1.20), (.05, -.20, 1.45), (.12, 2.2, 1.35), (.15, 2.2, 1.42), 21, (-.05, .05))
        return {}
    return anim


def s_bear(S, T):
    """One earthquake? I can bear it: Burghi under the table with a pot on the head and cushions tied round the belly; knees... one wheel; a proud nod; the pot rings."""
    M.room(.9)
    M.table((0, 2.2, 0), 1.7, .9, 1.06)
    b = M.burghi(hat=False)
    H_ = bpy.data.objects["b_head"]
    pt = V.lathe("hlm", [(.33, -.02), (.34, .0), (.33, .22), (.28, .29), (0, .30)], H.COPPER(), H_, n=70)
    pt.location = (0, .03, .20)
    K.tube("hlm", [(.33, 0, .12), (.52, 0, .14), (.62, 0, .13)], .022, IRON_(), pt)
    B = bpy.data.objects["b_body"]
    for i, m in enumerate((U.TERRA(), M.Y_G(), U.SAFF(), U.TERRA())):
        a = -1.2 + .8 * i
        ball(m, B, (.30 * math.sin(a), -.27 * math.cos(a), .10), (.13, .07, .15), (0, 0, a))
    ring(CREAM__(), B, (0, 0, .10), .33, .014)

    def anim(t, lt, u):
        x, z_ = quake(t, seg(u, .0, .1) * (1 - seg(u, .55, .7)), .016)
        n = math.exp(-5 * max(0, u - .72)) * (u > .72)
        pt.rotation_euler = (.05 * math.sin(30 * t) * n - .05, .10 * math.sin(26 * t) * n, 0)
        bu(T, t, lt, b, x, 2.05, .05, z=-.10 + abs(z_), look=(0, .05), wide=.85, brow=-.45, nod=.10 * math.sin(PI * seg(u, .70, .82)), tilt=x * 3, arms=(1.0, 1.0), blink=lt - .9)
        dolly(u, (.55, -.45, .60), (.10, -.15, .72), (.0, 2.1, .62), (.0, 2.1, .70), 23, (.05, -.05))
        return {}
    return anim


def IRON_():
    return M.IRON()


def CREAM__():
    return M.CREAM()


def s_thirty(S, T):
    """Thirty a day: the outer wall of a house; Paula draws a line with chalk for each one; a whole wall of lines; at every shake her line goes crooked; behind, washing on a line hops."""
    M.ground("mrn35", 1.)
    M.key(1.1)
    wl = K.pbr("w_wl0", M.WALLS[0], .92, bump=.5, bscale=7, col2=tuple(.75 * q for q in M.WALLS[0]), cscale=2)
    box(wl, None, (.2, 3.2, 1.0), (4.6, .2, 2.0), bevel=.04)
    p = M.paula((-1.0, 2.55, 0), PI - .75)
    r = random.Random(4)
    ch = mat("w_chk", (.95, .88, .72), .9)
    LN = []
    for i in range(30):
        x, z = -.55 + .16 * (i % 10) + .07 * (i % 10 // 5), 1.55 - .36 * (i // 10)
        j = r.uniform(.01, .03) * (1 if i % 3 else 2.2)
        LN.append(K.tube("chl", [(x, 3.085, z), (x + j, 3.085, z - .07), (x - j, 3.085, z - .14), (x + .5 * j, 3.085, z - .22)], .012, ch))
    for x in (1.9, 3.4):
        cyl(O.WOOD(0), None, (x, 4.5, .9), .03, 1.8)
    WS = [box((U.TERRA(), CREAM__(), M.Y_G())[i], None, (2.2 + .45 * i, 4.5, 1.35), (.34, .02, .5), bevel=.004) for i in range(3)]

    def anim(t, lt, u):
        n = u * 31
        for i, o in enumerate(LN):
            k = max(0, min(1, n - i))
            o.scale = (1, 1, 1) if k > 0 else (1, 1, 0)
            o.location.z = 0 if k > 0 else -9
        i = min(29, int(n))
        x, z = -.55 + .16 * (i % 10) + .07 * (i % 10 // 5), 1.45 - .36 * (i // 10)
        sx, sz = quake(t, 1, .008)
        p.R.location = (x - .52 + sx, 2.62, 0)
        p.pose(t, look=(-.1, .1), a=(-.10, -.42, 1.0), b=(-.36 - .02 * math.sin(40 * t), -.44, (z + .02 * math.sin(30 * t)) / .94), blink=lt - 1.)
        for j, w in enumerate(WS):
            w.location.z = 1.35 + .06 * abs(math.sin(9 * t + j))
            w.rotation_euler = (.2 * math.sin(5 * t + j), 0, 0)
        dolly(u, (-.95 + sx, -.30, 1.10 + sz), (.75 + sx, -.65, 1.20 + sz), (-.3, 3.1, 1.12), (.25, 3.1, 1.10), 23, (-.04, .05))
        return {}
    return anim


def s_salt(S, T):
    """Where did my salt go? on the table, eye to eye with it: the salt shaker walks by itself, tip, tip, tip, along the edge, over it, gone; Burghi's hand comes too late, takes the pepper: sneeze."""
    M.room()
    M.table((0, 2.0, 0), 1.9, .9)
    b = M.burghi()
    sl = salt()
    pp = salt()
    pp.location = (.30, 2.15, .655)
    E, sf = M.soup((-.35, 2.02, .66), .9)

    def anim(t, lt, u):
        k = seg(u, .02, .55)
        w = math.sin(24 * t)
        x = lerp(-.10, .98, k)
        f = max(0, u - .56) * 5
        sl.location, sl.rotation_euler = (x + .1 * f, 1.68, .655 + .012 * abs(w) * (f == 0) - 1.8 * f * f), (0, .13 * w + 2.5 * f, .3 * w)
        pp.rotation_euler = (0, .10 * math.sin(26 * t), 0)
        sf(t, .8)
        n = seg(u, .62, .70)
        bu(T, t, lt, b, .12, 2.68, -.05, z=.14, look=(lerp(-.1, .75, k), -.45), wide=1.1 + .4 * n, brow=.5 + .4 * n, tilt=.10 * k, arms=(1.6 + .7 * n, 1.6), blink=9)
        dolly(u, (-.55, .62, .82), (.70, .40, .95), (.05, 2.0, .80), (.35, 2.2, .85), 25, (-.05, .07))
        return {}
    return anim


def s_hundred(S, T):
    """Three hundred on the last day: the whole village shakes: the bell in the tower rings by itself, tiles hop, a hen flaps, a cart rolls through the street alone, people hold on to a tree... to each other."""
    M.ground("mrn35", 1.)
    M.key(1.2)
    HS = [M.house((-2.6, 5.4, 0), 1., .25, 0)[0], M.house((2.9, 6.4, 0), 1.05, -.3, 1)[0], M.house((-.6, 9.2, 0), 1., .05, 2)[0]]
    tw, bl = M.tower((1.0, 9.6, 0), 1.0, .1)
    ct, wh = M.cart((0, 3.6, 0), .75, 0)
    F = [M.man((-1.35, 3.0, 0), .3), M.paula((-.95, 3.15, 0), -.3), M.farmer((1.55, 3.4, 0), -.3)]
    hn = L.hen((.5, 2.3, 0), .6, .8)
    D = W.Dots(260, (.66, .46, .26), .2, "dus")
    r = np.random.default_rng(3).random((260, 4))
    TL = [K.tube("ftl", [(0, 0, 0), (0, .5, -.3)], .07, K.pbr("w_tl", (.42, .115, .030), .85), None) for _ in range(6)]

    def anim(t, lt, u):
        k = .5 + .5 * seg(u, .3, .5)
        for i, h in enumerate(HS + [tw]):
            sx, sz = M.shock(t + .37 * i, .030 * k)
            h.rotation_euler.y, h.location.z = sx * .6, abs(sz)
        bl.rotation_euler.y = .75 * math.sin(7 * t)
        ct.location.x = lerp(-2.4, 1.6, u)
        for q in wh:
            q.rotation_euler.y = 2.8 * u * 3
        ct.location.z = .03 * abs(math.sin(17 * t))
        for i, f in enumerate(F):
            s = math.sin(23 * t + i)
            f.pose(t, look=((-.4, .4, -.3)[i], .1), wide=1., brow=.9, tilt=.05 * s, a=(.50, -.25, 1.15 + .06 * s), b=(-.50, -.25, 1.15 - .06 * s), blink=9)
        for i, o in enumerate(TL):
            q = (u * 2 + i / 6) % 1
            o.location, o.rotation_euler = (-3.4 + .35 * i, 4.4 - .5 * q, 1.4 + .5 * q - 2.2 * q * q), (4 * q, 0, i)
        q = (r[:, 0] + .5 * t) % 1
        D.set(np.stack([8 * (r[:, 1] - .5), 3 + 6 * r[:, 2], .02 + .5 * q], -1), .03 * r[:, 3] * np.sin(PI * q))
        sx, sz = M.shock(t, .022 * k)
        dolly(u, (-.85 + sx, -.75, 1.10 + sz), (.65 + sx, -.55, 1.35 + sz), (.0, 5, 1.05 + sz), (.1, 5, 1.25), 22, (-.06, .06))
        return {}
    return anim


def s_teeth(S, T):
    """My teeth play music: Burghi's face very near, the jaw hammers; the plates on the shelf, the jars and the pots answer in chords; he hears it, begins to conduct with the spoon."""
    PT = M.room()
    b = M.burghi()
    sp = P.spoon()

    def anim(t, lt, u):
        c = math.sin(38 * t)
        k = seg(u, .45, .6)
        for i, e in enumerate(PT):
            e.rotation_euler = (0, .30 * math.sin(12 * t + 1.2 * i) * (.4 + .6 * k), 0)
        bu(T, t, lt, b, .006 * c, 2.0, .05, z=.03, look=(.4 * math.sin(4 * t) * k, .1 + .3 * k), wide=lerp(1.4, .95, k), brow=lerp(.95, .4, k), nod=.03 * c, tilt=.12 * math.sin(6 * t) * k, arms=(1.8 + .5 * math.sin(6 * t) * k, 2.2 + .5 * math.cos(6 * t) * k), blink=9)
        sp.location, sp.rotation_euler = (-.52, 1.70, 1.15 + .14 * math.cos(6 * t) * k), (.2, .5 * math.sin(6 * t) * k, 0)
        dolly(u, (.35, .20, 1.22), (-.20, -.45, 1.15), (.0, 2.0, 1.12), (.0, 2.0, 1.10), 24, (.07, -.05))
        return {}
    return anim


def s_thunder(S, T):
    """Thunder, and not a cloud: the square from above: twelve hats look up at an empty bright sky; one holds an open umbrella; a dog looks at the ground instead."""
    M.ground("mrn35", 1.05)
    M.key(1.3)
    M.house((-3.0, 6.5, 0), 1., .3, 1)
    M.house((2.8, 7.0, 0), 1., -.3, 0)
    F = []
    for i in range(7):
        x, y = -1.35 + .46 * i, 3.1 + .45 * math.sin(2.1 * i)
        F.append((M.man, M.paula, M.farmer, M.boy)[i % 4]((x, y, 0), .12 * math.sin(i)))
    dg, act = W.dog(None, .75)
    dg.location = (.10, 2.05, 0)
    um = K.empty("umb", (0, 0, 0))
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 65), np.linspace(0, 1, 16))
    sc = 1 - .10 * np.abs(np.sin(4 * a)) * q ** 3
    K.mesh("umb", np.stack([.55 * q * sc * np.cos(a), .55 * q * sc * np.sin(a), .30 * (1 - q ** 2)], -1).reshape(-1, 3), OK.grid(65, 16), M.Y_G(), um).modifiers.new("t", "SOLIDIFY").thickness = .008
    cyl(O.WOOD(0), um, (0, 0, -.25), .012, 1.1)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .2))
        for i, f in enumerate(F):
            f.pose(t, look=(.2 * math.sin(1.4 * t + i), .5), nod=-.42 * k, tilt=.06 * math.sin(t + i), wide=.6, brow=.6, a=(.38, -.2, .95), b=(-.26, -.32, 1.05) if i % 3 else (-.24, -.42, 1.62), blink=lt - .9 - .3 * i)
        act(t, look=(0, lerp(.6, -.8, seg(u, .55, .65))), nod=lerp(-.3, .35, seg(u, .55, .65)))
        p = F[4].R.location
        um.location = (p.x - .30, p.y - .1, 1.95)
        dolly(u, (.75, -.2, 3.7), (-.25, -1.2, 2.3), (.0, 3.1, .6), (.0, 3.2, .9), 24, (.08, -.05))
        return {}
    return anim


def s_below(S, T):
    """So it comes from below: Burghi looks up; round eyes; slowly he looks down at the own wheel; the camera sinks with the look, to the ground; pebbles there hop like peas on a drum."""
    M.ground("mrn35", 1.)
    M.key(1.1)
    M.house((-2.4, 6, 0), 1., .2, 2)
    b = M.burghi()
    r = np.random.default_rng(6).random((70, 4))
    PB = [K.prim("ico_sphere", "pbl", (M.ERDE(), CREAM__(), U.TERRA())[i % 3], None, loc=(0, 0, 0), scale=(.014 + .022 * r[i, 0],) * 3, subdivisions=2) for i in range(70)]

    def anim(t, lt, u):
        k = ease(seg(u, .40, .62))
        bu(T, t, lt, b, .05, 2.0, -.05, z=.05, look=(0, lerp(.75, -.95, k)), wide=1.1 + .35 * k, brow=.4 + .5 * k, nod=lerp(-.22, .34, k), arms=(1.6 + .6 * k, 1.6 + .6 * k), blink=lt - .7)
        for i, o in enumerate(PB):
            a = 2 * PI * r[i, 1]
            d = .3 + 1.1 * r[i, 2]
            o.location = (d * math.cos(a), 1.9 + .8 * d * math.sin(a), .035 + (.05 + .16 * k) * r[i, 3] * abs(math.sin((9 + 4 * r[i, 0]) * t + 6 * r[i, 1])))
        cam((lerp(.45, -.30, u), lerp(-.55, .10, k), lerp(1.15, .22, k)), (0, 2.0, lerp(1.10, .42, k)), lerp(22, 24, k), roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_rising(S, T):
    """Something big was rising: the earth cut open: a finger of fire climbs, stops before a hard layer, pushes: crack: the layer jumps apart; stones fall; it climbs on; high above, very small, a village with a lit window."""
    P.air("nit35", .8)
    d = M.Deep(5., 3.2, 5, 0, es=1.1)
    box(M.ERDE(), None, (0, 6.2, -.05), (14, 6.2, .12), bevel=.02)
    M.house((-.9, 3.5, 0), .34, .1, 0, 1.)
    M.house((.5, 3.7, 0), .34, -.2, 1, .6)
    M.tower((1.35, 4.0, 0), .26)
    K.light("AREA", (-2.4, -.8, .8), 80, (.62, 1, .80), 1.4, (0, 3.2, -1.5)).visible_glossy = False
    rk = K.pbr("w_hrd", (.10, .13, .10), .8, bump=.8, bscale=6, col2=(.05, .075, .060), cscale=2)
    SL = [box(rk, None, (-1.45 + .72 * i, 3.02, -2.35 + .05 * math.sin(3 * i)), (.70, .42, .34), (0, .04 * math.sin(5 * i), 0), bevel=.05) for i in range(5)]
    S0 = [o.location.copy() for o in SL]
    D = W.Dots(200, (1, .30, .03), 3., "spk")
    r = np.random.default_rng(3).random((200, 4))

    def anim(t, lt, u):
        k = lerp(.12, .50, ease(seg(u, 0, .42))) + .02 * math.sin(9 * t) * (.4 < u < .55) + .34 * ease(seg(u, .56, 1.))
        tp = d.set(t, k, .19)
        c = seg(u, .55, .60)
        for i, o in enumerate(SL):
            q = i - 2
            o.location = S0[i] + Vector((.16 * c * (1 if q >= 0 else -1) * (abs(q) < 2) + .012 * math.sin(50 * t) * (.42 < u < .56), 0, .14 * c * (abs(q) < 1.5)))
            o.rotation_euler.y = .04 * math.sin(5 * i) + .35 * c * (q + .3) * (abs(q) < 1.5)
        f = seg(u, .55, .80)
        D.set(np.stack([tp[0] + (r[:, 0] - .5) * 2.2 * f, 2.75 - .5 * r[:, 1] * f, -2.3 + (1.6 * r[:, 2]) * f - 2.6 * f * f], -1), .018 * r[:, 3] * (1 - f) * (f > 0))
        sx, sz = M.shock(t, .02 * (1 - seg(u, .60, .75)) * (u > .55))
        cam((lerp(-.6, .35, u) + sx, lerp(-1.4, -2.0, u), lerp(-3.2, -1.15, ease(u)) + sz), (0, 3.1, lerp(-3.0, -1.35, ease(u))), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_lunch(S, T):
    """And they are eating lunch! a cut through everything: above, a family round a small table, spoons go up and down; just under the floor the tip of the fire waits, breathes; Burghi upside down between them tries to wave."""
    P.air("mrn35", .8)
    d = M.Deep(5., 3.2, 5, 0, es=1.0)
    box(M.ERDE(), None, (0, 6.2, -.05), (14, 6.2, .12), bevel=.02)
    K.light("AREA", (-2.2, -.8, 1.8), 95, (1, .84, .56), 1.2, (0, 3.6, .3)).visible_glossy = False
    K.light("AREA", (-2.4, -.8, -.8), 50, (.62, 1, .80), 1.2, (0, 3.2, -1.5)).visible_glossy = False
    M.house((-2.5, 5.2, 0), .9, .2, 0)
    tb = M.table((0, 3.85, .01), .95, .55, .40)                                 # noqa: F841
    F = [M.farmer((-.72, 3.9, 0), .9, .62), M.paula((.72, 3.9, 0), -.9, .60), M.boy((0, 4.35, 0), 0, .50)]
    SU = [M.soup((x, y, .44), .42)[0] for x, y in ((-.28, 3.82), (.28, 3.82), (0, 4.0))]                    # noqa: F841
    b = M.burghi()
    b.scale = tuple(.62 * q for q in b.scale)

    def anim(t, lt, u):
        d.set(t, .93 + .015 * math.sin(4 * t), .17)
        for i, f in enumerate(F):
            s = .5 + .5 * math.sin(5 * t + 2 * i)
            f.pose(t, look=(0, -.25), nod=.10, a=(.20, -.34, .85), b=(-.14, -.36, lerp(.80, 1.08, s)), blink=lt - .8 - .3 * i)
        w = math.sin(11 * t)
        bu(T, t, lt, b, 1.45, 3.35, -.6, z=.02, look=(-.5, -.3), wide=1.4, brow=.95, tilt=.1 * w, arms=(2.4 + .4 * w, 2.4 - .4 * w), blink=9)
        dolly(u, (.35, -1.0, .85), (-.10, -1.5, .10), (.15, 3.7, .35), (.20, 3.5, -.25), 22, (.05, -.05))
        return {}
    return anim
