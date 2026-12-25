"""FILM 45, scene 13: the bill.

Lines: 0 B sixteen below zero?! we need a fridge as large as a town! | 1 Z and pipes... and pipes... and pipes! | 2 B and of what do we make the pipes? | 3 Z we make them all... of iron! | 4 B one moment! were we not running away from it?! | 5 Z they said the fridge needs more iron than the whole ship! | 6 B what a cold joke! | 7 Z and the planes learned to fly further... so the file was closed! | 8 B and me? what do I do with this moustache?"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_fridge)), dict(t0=w(1) - .3, f=live(s_pipes)), dict(t0=w(2) - .3, f=live(s_what)), dict(t0=w(3) - .3, f=live(s_iron)),
            dict(t0=w(4) - .3, f=live(s_flee)), dict(t0=w(5) - .3, f=live(s_scales)), dict(t0=w(6) - .3, f=live(s_joke)), dict(t0=w(7) - .3, f=live(s_closed)),
            dict(t0=w(8) - .3, f=live(s_tash))]


def _iron():
    return K.pbr("i_irn", (.24, .25, .20), .3, metal=.9)


def s_fridge(S, T):
    """A town at night, houses to the knees of a fridge as high as a skyscraper; its door opens with a sigh: inside on the shelves between a milk churn... bottle tower and an egg dome lies the white ship; Burghi, tiny, on a ladder at the handle."""
    P.air("noir45", 1.3)
    hb(STONE(), None, (0, 9, -.05), (9, 9, .05), bevel=0)
    r = random.Random(4)
    cl = (S0.TOM(), MUST(), PETR(), LEATHER(), CREAM())
    for i in range(46):
        x, y = r.uniform(-4.5, 4.5), r.uniform(4.2, 9.4)
        if abs(x - .3) < 1.65 and y > 6.6 or abs(x) < .55:
            continue
        s = r.uniform(.14, .26)
        h = r.uniform(.25, .7)
        hb(cl[r.randrange(5)], None, (x, y, h / 2), (s, s, h / 2), bevel=.008)
        K.prim("cone", "rof", cl[(i + 2) % 4], None, loc=(x, y, h + .09), rot=(0, 0, PI / 4), radius1=s * 1.5, radius2=.02, depth=.18, vertices=4)
        for k in range(2):
            hb(glow("i_wnd", (1, .60, .20), 1.1), None, (x - s * .4 + s * .8 * k, y - s - .004, h * .6), (.030, .004, .04), bevel=0)
    FR = K.empty("fri", (.30, 8.4, 0))
    hb(CREAM(), FR, (0, .8, 2.0), (1.45, .08, 2.0), bevel=.1)
    for q in (-1, 1):
        hb(CREAM(), FR, (q * 1.38, 0, 2.0), (.10, .82, 2.0), bevel=.05)
    for zz in (.06, 1.35, 2.70, 3.95):
        hb(CREAM(), FR, (0, 0, zz), (1.40, .80, .05), bevel=.03)
    DO = K.empty("frd", (1.45, -.82, 0), FR)
    hb(CREAM(), DO, (-1.45, -.08, 2.0), (1.45, .09, 2.0), bevel=.10)
    hb(O.BRASS(), DO, (-2.65, -.22, 2.0), (.04, .05, .42), bevel=.03)
    for j in range(2):
        hb(PETR(), DO, (-1.4, .08, 1.0 + 1.3 * j), (1.1, .10, .05), bevel=.02)
        for i in range(5):
            ball(CREAM(), DO, (-2.2 + .4 * i, .10, 1.16 + 1.3 * j), (.12, .12, .16))
    SH = Ship(True, 0, True, "shf")
    V.lathe("mlk", [(0, 0), (.26, 0), (.26, .70), (.12, .92), (.12, 1.08), (0, 1.08)], CREAM(), FR, n=40).location = (-.95, .1, 2.75)
    cyl(S0.TOM(), FR, (-.95, .1, 3.86), .14, .08)
    ball(MUST(), FR, (.35, .1, 3.05), (.42, .35, .30))
    ball(S0.TOM(), FR, (1.0, .0, 2.95), (.20, .20, .20))
    for i in range(4):
        cyl((MUST(), S0.TOM())[i % 2], FR, (-.9 + .55 * i, .0, .45), .22, .60, n=40)
    FL = K.light("POINT", (.3, 7.4, 3.3), 300, (.80, 1, .74), .4)
    FL.visible_glossy = False
    LA = K.empty("lad", (-1.45, 7.0, 0))
    b, ts = agent()
    keylight(1.05, (0, 2.8, 1.3))
    FG = Puffs(30, (.72, .82, .64), .5)

    def anim(t, lt, u):
        o_ = ease(seg(u, .14, .60))
        DO.rotation_euler = (0, 0, 2.05 * o_)
        FL.data.energy = 300 * o_
        SH.put(t, (.35, 8.3, 1.48), 1.0, .40, look=(-.3, -.3), wide=lerp(.6, 1.2, seg(u, .6, .7)), brow=.6, jaw=.1, blink=lt - 1.9)
        FG.put(t, (.2, 7.2, .5), (-.3, -1.1, -.15), .28 * o_ + .001)
        bu(T, t, lt, b, -.72, 3.0, -.55, look=(.6, .8), wide=1.5, brow=1., tilt=.05 * math.sin(3 * t), nod=-.22, arms=(2.3 + .2 * math.sin(6 * t), 2.3 - .2 * math.sin(6 * t)), blink=lt - 1.1)
        ts.put(t, .6 * seg(u, .5, .6))
        dolly(u, (.15, -1.15, .95), (-.15, -1.75, 1.15), (.05, 6, 1.25), (.10, 6, 1.45), 24, (-.04, .04))
        return {}
    return anim


def s_pipes(S, T):
    """Pipes: they grow by themselves, along the floor, up, across, round Ziad, through his arms, with taps and dials, faster at each word; at the third he stands in a cage of pipes and plays one like a tuba: a drop falls out."""
    P.air("warm45", 1.1)
    hb(STONE(), None, (0, 4, -.05), (5, 3, .05), bevel=0)
    hb(PETR(), None, (0, 6.6, 1.7), (5, .05, 2.2), bevel=0)
    r = random.Random(12)
    ms = (_iron(), O.BRASS(), K.pbr("i_cop", (.62, .24, .085), .25, metal=.85, coat=.3), S0.TOM())
    PP = []
    for i in range(24):
        q = 1 if i % 2 else -1
        front = i in (7, 15, 21)
        y = 2.75 if front else r.uniform(3.9, 6.2)
        p = Vector((q * 3.2, y, r.uniform(.15, .55) if front else r.uniform(.15, 2.3)))
        pts = [p]
        d = 0
        for k in range(9):
            l = r.uniform(.35, .9)
            p = p + (Vector((-q * l, 0, 0)) if d == 0 else Vector((0, 0, l * r.choice((-1, 1)) * (.0 if front else .7))))
            p.z = max(.12, min(2.6, p.z))
            pts.append(p.copy())
            d = 1 - d
        L = [0.]
        for a, b in zip(pts, pts[1:]):
            L.append(L[-1] + (b - a).length)
        w = r.uniform(.035, .075)
        o = K.tube("pip", [(0, 0, 0)] * 44, w, ms[i % 4], None)
        J = [ball(ms[i % 4], None, (0, 0, -9), w * 1.45) for _ in pts[1:-1]]
        st = .02 + .034 * i
        PP.append((o, pts, L, st, J, w))
    DL = []
    for i in range(5):
        E = K.empty("dal", (0, 0, 0))
        cyl(O.BRASS(), E, (0, 0, 0), .15, .06, (PI / 2, 0, 0), n=40)
        cyl(CREAM(), E, (0, -.035, 0), .125, .01, (PI / 2, 0, 0), n=40)
        N_ = hb(S0.TOM(), E, (0, -.045, .03), (.007, .003, .06), bevel=0)
        DL.append((E, N_, ((-1.35, 3.8, 1.9), (1.25, 3.8, .62), (1.5, 3.8, 2.05), (-1.15, 3.8, .55), (-.75, 3.8, 2.25))[i]))
    z = D0.ziad()
    TB = K.empty("tub", (0, 0, 0))
    K.tube("tba", [(-.05, -.26, 1.38), (-.24, -.36, 1.30), (-.32, -.36, 1.02), (-.10, -.38, .90), (.22, -.36, .98), (.34, -.26, 1.30), (.36, -.16, 1.70)], .045, O.BRASS(), TB, [.6, .8, 1, 1.1, 1.4, 2., 4.2])
    keylight(1.15, (0, 2.9, 1.3))

    def at(pts, L, s):
        s = max(0, min(L[-1] - 1e-4, s))
        i = 0
        while L[i + 1] < s:
            i += 1
        return pts[i].lerp(pts[i + 1], (s - L[i]) / max(1e-6, L[i + 1] - L[i]))

    def anim(t, lt, u):
        for o, pts, L, st, J, w in PP:
            k = seg(u, st, st + .16)
            A.pts(o, [at(pts, L, L[-1] * k * i / 43) + Vector((0, 0, 1e-4 * i)) for i in range(44)] if k > 0 else [(0, 0, -9 - .001 * i) for i in range(44)])
            for j, s_ in zip(range(len(J)), L[1:-1]):
                J[j].location = pts[j + 1] if L[-1] * k > s_ else (0, 0, -9)
        for i, (E, N_, p) in enumerate(DL):
            k = ease(seg(u, .25 + .1 * i, .32 + .1 * i))
            E.location, E.scale = p, (max(.001, k),) * 3
            N_.rotation_euler = (0, .9 * math.sin(4 * t + i), 0)
        g = ease(seg(u, .62, .74))
        z.location = (0, 3.45, 0)
        s = math.sin(3 * t)
        zi(T, t, z, (lerp(.46, .30, g), lerp(-.18, -.36, g), lerp(1.25 + .05 * s, 1.18, g), .2, .7), (lerp(-.46, -.30, g), lerp(-.18, -.36, g), lerp(1.25 - .05 * s, 1.12, g), -.2, .7), 1, yaw=.5 * math.sin(2.2 * t) * (1 - g), pitch=.05, brows=1., blink=lt - .8)
        TB.location, TB.scale = z.location, (1 + .03 * math.sin(20 * t) * g,) * 3
        if g < .3:
            TB.location = (0, 0, -9)
        dolly(u, (.35, -.65, 1.45), (-.10, -1.55, 1.40), (.0, 3.8, 1.22), (0, 3.8, 1.22), 26, (.04, -.04))
        return {}
    return anim


def s_what(S, T):
    """A long table with proposals: a pipe of bread, of noodles, of a carrot, a paper straw; Burghi blows through each: bread crumbs, a plop, a carrot flies, the straw folds; he puts a question mark of noodle down."""
    P.air("warm45", 1.15)
    hb(TOBA(), None, (0, 6.0, 1.7), (5, .05, 2.2), bevel=0)
    hb(O.WOOD(1), None, (0, 3.35, .76), (1.7, .42, .04), bevel=.02)
    for q in (-1, 1):
        cyl(O.WOOD(0), None, (q * 1.5, 3.35, .37), .05, .74)
    bm = K.pbr("i_brd2", (.52, .27, .080), .8, bump=1., bscale=9, col2=(.68, .43, .16), cscale=2)
    nm = K.pbr("i_ndl", (.72, .52, .20), .5, coat=.3)
    cm = K.pbr("i_car", (.72, .22, .025), .5, bump=.5, bscale=20)
    IT = []
    E = K.empty("itm", (0, 0, 0))
    K.tube("itm", [(-.28, 0, 0), (.28, 0, 0)], .085, bm, E)
    cyl(INK(), E, (.282, 0, 0), .05, .01, (0, PI / 2, 0))
    IT.append(E)
    E = K.empty("itm", (0, 0, 0))
    for j in range(5):
        K.tube("itm", [(-.28 + .056 * i, .045 * math.cos(1.3 * j) + .015 * math.sin(i + j), .045 * math.sin(1.3 * j)) for i in range(11)], .022, nm, E)
    IT.append(E)
    E = K.empty("itm", (0, 0, 0))
    K.tube("itm", [(-.28, 0, 0), (.0, 0, 0), (.28, 0, 0)], .085, cm, E, [.25, .8, 1.])
    for j in range(5):
        K.tube("itm", [(.27, 0, 0), (.40, .05 * math.cos(j * 1.26), .05 * math.sin(j * 1.26)), (.48, .11 * math.cos(j * 1.26), .11 * math.sin(j * 1.26))], .014, K.pbr("i_onl", (.09, .28, .035), .5), E)
    IT.append(E)
    E = K.empty("itm", (0, 0, 0))
    ST = K.tube("itm", [(-.30 + .06 * i, 0, 0) for i in range(11)], .035, CREAM(), E)
    for i in range(6):
        ring(S0.TOM(), E, (-.25 + .1 * i, 0, 0), .036, .010, (0, PI / 2, 0))
    IT.append(E)
    r = random.Random(4)
    CR = [(hb(bm, None, (0, 0, -9), [r.uniform(.008, .022) for _ in range(3)], (r.random(), 0, 0), 0), r.uniform(.6, 2.2), r.uniform(-.8, 1.2), r.uniform(-.5, .5)) for _ in range(30)]
    a = np.linspace(-.25 * PI, PI, 20)
    pts = [(.17 * math.cos(q), 0, .40 + .17 * math.sin(q)) for q in a[::-1]]
    QM = K.empty("qst", (0, 0, 0))
    K.tube("qst", pts + [(.05, 0, .20), (0, 0, .10)], .034, nm, QM)
    ball(nm, QM, (0, 0, .01), .042)
    QM.scale = (-1, 1, 1)
    b, ts = agent()
    keylight(1.2, (0, 2.8, 1.3))
    X0 = (-1.15, -.42, .32, 1.05)

    def anim(t, lt, u):
        c = min(3, int(u / .19))
        f = (u / .19) - c if u < .76 else 1
        bx = lerp(-.72, .50, ease(seg(u, .0, .72)))
        bl = seg(f, .45, .55) * (1 - seg(f, .8, .9)) if u < .76 else 0
        for i, E in enumerate(IT):
            hm = Vector((X0[i], 3.30, .88))
            up = Vector((bx + .52, 2.82, 1.20))
            if i == c and u < .76:
                k = ease(seg(f, .08, .32)) * (1 if i == 2 else 1 - ease(seg(f, .82, 1)))
                E.location = hm.lerp(up, k)
                E.rotation_euler = (.02 * math.sin(50 * t) * bl, 0, 0)
                if i == 2 and f > .5:
                    d = (f - .5) * 1.4
                    E.location = up + Vector((3.2 * d, 0, 1.2 * d - 2.4 * d * d))
                    E.rotation_euler = (9 * d, 5 * d, 0)
                if i == 3:
                    q = ease(seg(f, .5, .62))
                    A.pts(ST, [(-.30 + .06 * j - (.08 * q * max(0, j - 5) * .6), 0, -.05 * q * max(0, j - 5)) for j in range(11)])
            elif i == 2 and i < c:
                E.location = (0, 0, -9)
            else:
                E.location, E.rotation_euler = hm, (0, 0, .1 * (-1) ** i)
        d = (u - .19 * .5) * lt / max(u, 1e-6)
        for o, v, w, y in CR:
            zz = 1.2 + w * d - 4.9 * d * d
            o.location = (bx + .85 + v * d, 2.8 + y * d, max(.81, zz)) if d > 0 else (0, 0, -9)
        g = ease(seg(u, .78, .88))
        QM.location, QM.scale = (.72, 2.98, .84), (-max(.001, g), max(.001, g), max(.001, g))
        bu(T, t, lt, b, bx, 3.95, .25, z=.10, look=(.5, lerp(0, -.3, g)), wide=lerp(.9, 1.35, max(bl, g)), brow=.6 + .4 * g, tilt=.10 * g, nod=.02, arms=(1.9, 1.3), blink=lt - 1.)
        ts.put(t, .25 * bl)
        dolly(u, (-.35, -.65, 1.45), (.25, -.55, 1.45), (-.15, 3.6, 1.12), (.12, 3.6, 1.12), 27, (-.04, .04))
        return {}
    return anim


def s_iron(S, T):
    """Iron: a ladle as large as a bath pours glowing iron in a long arc into a mould, sparks as big as apples; pipes drop out finished, clang clang clang, in a heap; Ziad with a welder's mask lifts it: only his teeth... eyes shine."""
    P.air("warm45", .85)
    hb(STONE(), None, (0, 4, -.05), (5, 4, .05), bevel=0)
    hb(BRICK(), None, (0, 7.2, 1.7), (5, .05, 2.4), bevel=0)
    ir = _iron()
    LD = K.empty("ldl", (.75, 5.6, 2.35))
    V.lathe("ldl", [(0, -.45), (.32, -.45), (.40, -.35), (.48, .35), (.52, .37), (.45, .36), (.38, -.28)], ir, LD, n=60)
    K.tube("ldl", [(-.55, 0, .20), (-.60, 0, .85), (0, 0, 1.25), (.60, 0, .85), (.55, 0, .20)], .04, INK(), LD)
    gm = glow("i_fire", (1, .30, .04), 1.7)
    cyl(gm, LD, (0, 0, .24), .43, .02, n=50)
    SR = K.tube("str", [(0, 0, 0)] * 12, .075, gm, None, [.9] * 9 + [1, 1.1, 1.2])
    hb(BRICK(), None, (-.15, 5.4, .45), (.55, .5, .45), bevel=.03)
    cyl(gm, None, (-.15, 5.4, .905), .24, .02, n=50)
    hb(INK(), None, (-.15, 4.89, .32), (.20, .02, .16), bevel=0)
    l = K.light("POINT", (.1, 4.9, 1.5), 90, (1, .45, .14), .3)
    l.visible_glossy = False
    PP = []
    r = random.Random(6)
    for i in range(9):
        o = K.empty("prp", (0, 0, 0))
        n = 30
        a = np.linspace(0, 2 * PI, n)
        K.mesh("prp", np.concatenate([np.stack([0 * a + x, q * np.cos(a), q * np.sin(a)], -1) for x, q in ((-.52, .075), (-.52, .10), (.52, .10), (.52, .075), (-.52, .075))]), OK.grid(n, 5), ir, o)
        for x in (-.50, .50):
            ring(ir, o, (x, 0, 0), .105, .02, (0, PI / 2, 0))
        PP.append((o, ((i % 4) * .23 - .55 if i < 4 else ((i - 4) % 3) * .23 - .43 if i < 7 else (i - 7) * .23 - .32), 0 if i < 4 else 1 if i < 7 else 2, r.uniform(-.12, .12)))
    SP = [(ball(glow("i_spk", (1, .55, .12), 1.8), None, (0, 0, -9), r.uniform(.010, .028)), r.uniform(-1.6, 1.6), r.uniform(1., 3.4), r.random(), r.uniform(-1.6, .4)) for i in range(60)]
    z = D0.ziad()
    MK = K.empty("msk", (0, 0, 0))
    n, k_ = 30, 12
    a = np.linspace(-1.35, 1.35, n)
    K.mesh("msk", np.concatenate([np.stack([.21 * np.sin(a) * (1 - .25 * abs(f)), -.23 * np.cos(a), 0 * a + .21 * f], -1) for f in np.linspace(-1, 1, k_)]), OK.grid(n, k_), PETR(), MK).modifiers.new("s", "SOLIDIFY").thickness = .012
    hb(INK(), MK, (0, -.24, .06), (.12, .012, .045), bevel=.01)
    keylight(1.0, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .16))
        LD.rotation_euler = (0, -1.05 * k, 0)
        q = seg(u, .13, .22)
        a, c = Vector((.24, 5.5, 2.52)), Vector((-.15, 5.4, .92))
        A.pts(SR, [a.lerp(c, q * i / 11) + Vector((-.10 * math.sin(PI * i / 11), 0, .18 * math.sin(PI * i / 11) * (1 - i / 22))) for i in range(12)] if q > 0 else [(0, 0, -9 - .001 * i) for i in range(12)])
        l.data.energy = 90 * (1 + .15 * math.sin(19 * t))
        for o, x, w, p, y in SP:
            f = (1.4 * t + p) % 1
            zz = .95 + w * f - 3. * f * f
            o.location = (-.15 + x * f, 5.3 + y * f, zz) if q >= 1 and zz > .02 else (0, 0, -9)
        for i, (o, y, row, rz) in enumerate(PP):
            f = max(0, u - .24 - .07 * i) * lt / max(u, 1e-6)
            if f <= 0:
                o.location = (0, 0, -9)
                continue
            e = min(1, f / .42)
            h = .10 + .20 * row
            o.location = Vector((-.15, 4.9, .32)).lerp(Vector((.62, 3.75 + y, h)), e) + Vector((0, 0, 1.6 * e * (1 - e) + (.05 * abs(math.sin(14 * (f - .42))) * math.exp(-7 * (f - .42)) if e >= 1 else 0)))
            o.rotation_euler = (0, 3 * (1 - e), rz)
        g = ease(seg(u, .62, .72))
        z.location = (-.95, 3.15, 0)
        zi(T, t, z, (.28, -.28, lerp(1.0, 1.05, g), .1, .3), (lerp(-.26, -.24, g), lerp(-.28, -.24, g), lerp(1.05, 1.66, g), -.1, .6), 1, yaw=.40, brows=1., blink=lt - .8 if u < .5 else 9)
        bpy.context.view_layer.update()
        hd = z.location + Vector((.02, -.03, 1.60))
        MK.location, MK.rotation_euler = hd + Vector((0, 0, .20 * g)), (-1.05 * g, 0, .40)
        dolly(u, (.35, -1.25, 1.55), (-.35, -.95, 1.50), (.10, 4.6, 1.22), (-.15, 4.2, 1.15), 26, (.05, -.05))
        return {}
    return anim


def s_flee(S, T):
    """Burghi rolls away as fast as he can and an iron bar with a bow tie and a bunch of flowers hops after him: clonk clonk; round a lamp post, twice; they stop, look at each other: did we not say goodbye?"""
    P.air("sun44", 1.1)
    hb(STONE(), None, (0, 5, -.05), (6, 4, .05), bevel=0)
    r = random.Random(3)
    for i in range(7):
        h = r.uniform(1.6, 2.7)
        hb((MUST(), PETR(), LEATHER(), S0.TOM())[i % 4], None, (-3.3 + 1.12 * i, 8.0, h / 2), (.54, .5, h / 2), bevel=.02)
        for j in range(4):
            hb(CREAM(), None, (-3.55 + 1.12 * i + .5 * (j % 2), 7.49, .7 + .65 * (j // 2)), (.12, .01, .17), bevel=0)
    K.tube("lmp", [(.05, 4.3, 0), (.05, 4.3, 2.5)], .045, INK(), None)
    V.lathe("lmp", [(.10, 0), (.17, .10), (.17, .36), (.05, .46), (0, .46)], MUST(), None, n=8).location = (.05, 4.3, 2.48)
    IR = K.empty("iro", (0, 0, 0))
    hb(_iron(), IR, (0, 0, .62), (.17, .13, .60), bevel=.02)
    ey = Eyes(IR, (0, -.145, .92), 1.05)
    MO = K.tube("imo", [(-.09 + .03 * i, -.135, .70 - .035 * (1 - (i / 3 - 1) ** 2)) for i in range(7)], .012, INK(), IR)
    for q in (-1, 1):
        K.prim("cone", "bow", S0.TOM(), IR, loc=(q * .06, -.15, .50), rot=(0, -q * PI / 2, 0), radius1=.055, radius2=.012, depth=.10, vertices=16)
        K.tube("ira", [(q * .17, 0, .62), (q * .32, -.10, .56), (q * .26, -.26, .66)], .022, INK(), IR)
        ball(INK(), IR, (q * .09, -.05, .03), (.07, .12, .045))
    FL = K.empty("flw", (.27, -.30, .70), IR)
    for i in range(5):
        a = i * 1.26
        K.tube("flw", [(0, 0, -.10), (.06 * math.cos(a), .04 * math.sin(a), .12)], .007, K.pbr("i_onl", (.09, .28, .035), .5), FL)
        ball((S0.TOM(), MUST())[i % 2], FL, (.07 * math.cos(a), .05 * math.sin(a), .15), .04)
    b, ts = agent()
    PF = Puffs(10, (.62, .50, .32), .10)
    keylight(1.2, (0, 2.9, 1.3))

    def pos(q):
        a = -.4 - 2 * PI * 1.55 * q
        return Vector((.05 + 1.05 * math.cos(a), 4.3 + .95 * math.sin(a), 0)), a

    def anim(t, lt, u):
        k = ease(seg(u, .0, .74))
        p, a = pos(k)
        q, a2 = pos(k - .17 + .05 * seg(u, .7, .8))
        d = pos(k + .01)[0] - p
        st = ease(seg(u, .70, .80))
        yaw = math.atan2(d.x, -d.y)
        yaw = lerp(yaw, 0, 0)
        w = q - p
        yb = math.atan2(w.x, -w.y)
        dy = (yb - yaw + PI) % (2 * PI) - PI
        bu(T, t, lt, b, p.x, p.y, yaw + dy * st, look=(0, 0), wide=1.5, brow=1. - .3 * st, tilt=.10 * math.sin(9 * t) * (1 - st), arms=(lerp(2.3 + .4 * math.sin(16 * t), 1.6, st), lerp(2.3 - .4 * math.sin(16 * t), 1.2, st)), blink=lt - 2.4)
        ts.put(t, .8 * (1 - st) + .3)
        hp = abs(math.sin(9 * t)) * (1 - st)
        d2 = -w
        IR.location, IR.rotation_euler = (q.x, q.y, .22 * hp), (0, .12 * math.sin(9 * t) * (1 - st), math.atan2(d2.x, -d2.y))
        ey.put(look=(0, 0), wide=1.2, blink=lt - 1.8, brow=.9)
        FL.rotation_euler = (0, .3 * math.sin(9 * t), 0)
        PF.put(t, (p.x, p.y, .08), (-d.x * 20, -d.y * 20, .3), .09 * (1 - st) + .001)
        dolly(u, (.45, -1.05, 1.75), (-.10, -.55, 1.45), (.05, 4.2, .98), (.05, 4.2, .98), 26, (.05, -.04))
        return {}
    return anim


def s_scales(S, T):
    """Two trays as wide as a square: on the left an entire iron ship; on the right the fridge with its mountain of pipes; it goes down, thump, the ship flies up in an arc and hangs on a crane... on the moon's edge; Ziad reads the bill: it rolls to the floor."""
    P.air("cold45", 1.1)
    hb(STONE(), None, (0, 5, -.05), (6, 4, .05), bevel=0)
    ir = _iron()
    cyl(O.WOOD(1), None, (.35, 5.6, 1.25), .10, 2.5)
    cyl(O.WOOD(1), None, (.35, 5.6, .08), .55, .16, n=50)
    BE = K.empty("bal", (.35, 5.5, 2.5))
    hb(O.BRASS(), BE, (0, 0, 0), (1.55, .06, .06), bevel=.03)
    ball(O.BRASS(), BE, (0, -.02, 0), .15)
    TR = []
    for q in (-1, 1):
        E = K.empty("try", (0, 0, 0))
        V.lathe("try", [(0, 0), (.62, .02), (.72, .10)], O.BRASS(), E, n=60)
        for a in range(3):
            K.tube("try", [(.66 * math.cos(2.1 * a + .5), .66 * math.sin(2.1 * a + .5), .09), (0, 0, 1.25)], .012, O.BRASS(), E)
        TR.append((q, E))
    SH = Ship(True, 0, True, "shi", K.pbr("i_shi", (.13, .17, .13), .35, metal=.7, coat=.4))
    R = TR[1][1]
    hb(CREAM(), R, (.12, .05, .42), (.26, .22, .36), bevel=.04)
    hb(O.BRASS(), R, (-.06, -.19, .45), (.015, .02, .10), bevel=.01)
    r = random.Random(5)
    for i in range(26):
        z_ = .10 + .05 * i * .55
        K.tube("ppl", [(-.55 + .5 * r.random(), -.30 + .2 * r.random(), z_ + .03 * r.random()), (.10 + .4 * r.random(), -.30 + .5 * r.random(), z_ + .05 * r.random())], .040, (ir, O.BRASS())[i % 5 == 0], R)
    BI = K.mesh("bil", np.zeros((120, 3)), OK.grid(60, 2), CREAM(), None)
    BI.modifiers.new("s", "SOLIDIFY").thickness = .004
    LN = [hb(INK(), None, (0, 0, -9), (.09 if i % 3 else .06, .002, .006), bevel=0) for i in range(34)]
    z = D0.ziad()
    b, ts = agent()
    keylight(1.15, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .36))
        a = lerp(-.10, .42, k) + .10 * math.sin(16 * u) * seg(u, .36, .4) * max(0, 1 - 3 * (u - .36))
        BE.rotation_euler = (0, a, 0)
        for q, E in TR:
            E.location = (.35 + q * 1.5 * math.cos(a), 5.45, 2.5 - 1.25 - q * 1.5 * math.sin(a))
        L_ = TR[0][1].location
        SH.put(t, (L_[0], L_[1] - .05, L_[2] + .16 + .25 * math.sin(PI * seg(u, .30, .46))), .95, .165, look=(.5, -.6 * k), wide=1. + .4 * k, brow=.4 + .7 * k, blink=lt - 1.3, roll=.2 * math.sin(PI * seg(u, .30, .46)))
        m = ease(seg(u, .40, .95))
        d = np.linspace(0, .25 + 3.0 * m, 60)
        zz = 1.36 - d
        yy = 2.85 - .02 * np.sin(6 * d)
        over = np.maximum(0, .02 - zz)
        zz = np.maximum(.02, zz)
        yy = yy - .9 * over
        x0 = -.10
        A.put(BI, np.concatenate([np.stack([0 * d + x0 - .13, yy, zz], -1), np.stack([0 * d + x0 + .13, yy, zz], -1)]))
        for i, o in enumerate(LN):
            q = .06 + .085 * i
            if q < d[-1] - .03 and 1.36 - q > .06:
                o.location = (x0, 2.835 - .02 * math.sin(6 * q), 1.36 - q)
            else:
                o.location = (0, 0, -9)
        z.location = (-.14, 3.20, 0)
        zi(T, t, z, (.18, -.33, 1.36, .1, .5), (-.12, -.33, 1.36, -.1, .5), 1, yaw=.10, pitch=.10, brows=1., blink=lt - .8)
        bu(T, t, lt, b, .62, 3.35, .25, look=(.4, .5), wide=1.5, brow=1.1, tilt=.06, arms=(1.2, 2.3), blink=lt - 1.2)
        ts.put(t, .3 + .5 * k)
        dolly(u, (.45, -1.65, 1.45), (-.05, -1.25, 1.45), (.15, 4.8, 1.30), (.0, 4.8, 1.25), 25, (.05, -.04))
        return {}
    return anim


def s_joke(S, T):
    """A small stage with a coral curtain and one lamp: Burghi at the microphone, silence; in the hall sit only ice cubes; one starts to shake, one laughs, cracks, all laugh until they burst; a cricket bows and goes."""
    P.air("noir45", 1.0)
    hb(O.WOOD(1), None, (0, 4.6, .14), (1.9, 1.0, .16), bevel=.02)
    n, k_ = 90, 5
    x = np.linspace(-2.2, 2.2, n)
    K.mesh("cur", np.concatenate([np.stack([x, 5.5 + .08 * np.sin(17 * x), 0 * x + zz], -1) for zz in np.linspace(.2, 3.4, k_)]), OK.grid(n, k_), S0.TOM(), None)
    l = K.light("SPOT", (0, 2.2, 3.4), 520, (1, .84, .55), .15)
    l.data.spot_size = .55
    l.rotation_euler = (Vector((0, 4.1, 1.0)) - Vector((0, 2.2, 3.4))).to_track_quat("-Z", "Y").to_euler()
    MC = K.empty("mic", (.40, 3.85, .30))
    cyl(O.BRASS(), MC, (0, 0, .45), .014, .90)
    cyl(INK(), MC, (0, 0, .02), .14, .03)
    ball(INK(), MC, (0, 0, .95), (.055, .055, .075))
    CB = []
    im = [WICE(), K.pbr("i_dice", (.20, .52, .42), .18, bump=.7, bscale=3, coat=.7)]
    for i in range(7):
        E = K.empty("cub", (-1.2 + .40 * i, 2.55 + .12 * (i % 2), .42))
        E.rotation_euler = (0, 0, PI * .82 if i < 3 else -PI * .82 if i > 3 else PI)
        hb(im[i % 2], E, (0, 0, 0), (.155, .14, .155), bevel=.03)
        ey = Eyes(E, (0, -.15, .03), .60)
        MO = K.tube("cmo", [(-.05 + .0167 * j, -.142, -.06 - .025 * (1 - (j / 3 - 1) ** 2)) for j in range(7)], .009, INK(), E)
        CB.append((E, ey, i))
        hb(S0.TOM(), None, (-1.2 + .40 * i, 2.35 + .12 * (i % 2), .22), (.17, .04, .26), bevel=.03)
        hb(S0.TOM(), None, (-1.2 + .40 * i, 2.52 + .12 * (i % 2), .22), (.17, .15, .04), bevel=.03)
    D_ = [Shards(26, WICE(), (.012, .05), 3 + i) for i in range(3)]
    b, ts = agent()
    keylight(.75, (0, 3.6, 1.3))

    def anim(t, lt, u):
        w = math.sin(4 * t)
        bu(T, t, lt, b, 0, 4.25, .12 * w, z=.30, look=(.3 * w, -.3), wide=lerp(.95, 1.3, seg(u, .55, .65)), brow=lerp(.6, 1., seg(u, .5, .6)), tilt=.08 * w, arms=(1.75 + .1 * w, 1.6 + .4 * abs(w)), blink=lt - 1.)
        ts.put(t, 0)
        for E, ey, i in CB:
            s = seg(u, .34 + .05 * abs(i - 3), .44 + .05 * abs(i - 3))
            E.rotation_euler.y = .16 * math.sin(26 * t + i) * s
            E.location.z = .42 + .05 * abs(math.sin(19 * t + i)) * s
            ey.put(look=(.2, .4), wide=lerp(.7, 1.2, s), blink=lt - 1.2 - .3 * i, brow=.8 * s)
            bst = {1: .78, 3: .70, 5: .85}.get(i)
            E.scale = (1,) * 3 if bst is None or u < bst else (.001,) * 3
        for d, i, q in zip(D_, (3, 1, 5), (.70, .78, .85)):
            d.put((u - q) * lt / max(u, 1e-6), (-1.2 + .40 * i, 2.67, .45), .8, .03)
        dolly(u, (.65, -.55, 1.55), (-.05, -.65, 1.35), (.05, 3.8, 1.02), (.0, 3.8, .98), 27, (.05, -.04))
        return {}
    return anim


def s_closed(S, T):
    """A globe of paper: an arc of light grows from each coast, last year they did not meet over the sea... now the two planes shake wings in the middle; then the great file claps shut like a mouth: dust, two paper planes shoot out left and right."""
    P.air("warm45", 1.1)
    hb(TOBA(), None, (0, 6.0, 1.7), (5, .05, 2.2), bevel=0)
    hb(O.WOOD(0), None, (0, 4.0, .72), (2.2, .9, .05), bevel=.02)
    MP = K.empty("map", (0, 4.75, 1.52))
    MP.rotation_euler = (-.18, 0, 0)
    hb(O.WOOD(1), MP, (0, .05, 0), (1.52, .04, .72), bevel=.02)
    hb(K.pbr("i_seap", (.06, .30, .22), .9), MP, (0, 0, 0), (1.44, .02, .64), bevel=0)
    lm = K.pbr("i_lnd", (.66, .47, .20), .9)
    r = random.Random(4)
    for q in (-1, 1):
        for i in range(9):
            ball(lm, MP, (q * (1.38 + .10 * r.random()) - q * .12 * math.sin(i), -.02, -.60 + .15 * i), (.26 + .10 * r.random(), .02, .13))
    GP = ring(S0.TOM(), MP, (0, -.035, 0), .30, .012, (PI / 2, 0, 0))
    AR = [K.tube("arc", [(0, 0, 0)] * 20, .012, CREAM(), None) for _ in (0, 1)]
    PL = [plane(None, (0, 0, 0), .20, 0, (MUST(), S0.TOM())[i])[0] for i in (0, 1)]
    lp = K.pbr("i_ppr", (.42, .26, .11), .85, bump=.6, bscale=18)
    F1, F2 = K.empty("fil", (0, 3.95, .80)), K.empty("fil", (0, 3.95, .86))
    hb(lp, F1, (0, -.42, 0), (.80, .42, .02), bevel=.008)
    for i in range(7):
        hb(CREAM(), F1, (r.uniform(-.03, .03), -.42, .028 + .008 * i), (.74, .37, .003), (0, 0, r.uniform(-.03, .03)), 0)
    hb(lp, F2, (0, -.42, .0), (.80, .42, .02), bevel=.008)
    hb(S0.TOM(), F2, (0, -.80, .022), (.10, .05, .008), bevel=.01)
    DU = Puffs(26, (.66, .56, .38), .3)
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.4))
    hit = .74

    def anim(t, lt, u):
        k = ease(seg(u, .06, .50))
        bpy.context.view_layer.update()
        for q, o, p in zip((-1, 1), AR, PL):
            def at(f):
                x = q * 1.20 * (1 - f)
                return MP.matrix_world @ Vector((x, -.06, -.12 + .42 * math.sin(PI / 2 * f)))
            f1 = lerp(.70, .955, seg(k, .6, 1)) if k > .6 else .70 * k / .6
            A.pts(o, [at(f1 * i / 19) + Vector((0, 0, 1e-5 * i)) for i in range(20)])
            p.location = at(f1) + Vector((0, -.05, 0))
            wv = .4 * math.sin(14 * t) * (k >= .98)
            p.rotation_euler = (PI / 2 - .5, wv, -q * PI / 2)
        GP.scale = (max(.001, 1 - ease(seg(k, .6, 1))),) * 3
        d = (u - hit) * lt / max(u, 1e-6)
        c = seg(u, .64, hit) ** 2
        F2.rotation_euler = (-(1.9) * (1 - c), 0, 0)
        DU.put(t, (0, 3.2, .90), (0, -.6, .25), .16 * (d > 0) * max(.3, 1 - .4 * d) + .001)
        z.location = (1.12, 3.15, 0)
        g = seg(u, .60, .66)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.50, -.52, g), lerp(-.02, -.16, g), lerp(1.50, lerp(1.35, 1.0, c), g), -.2, .7), 1, yaw=-.5, lean=0, brows=.9, blink=lt - .8 if d < 0 else (d - .02) * 3)
        dolly(u, (.45, -.45, 1.75), (-.10, -.75, 1.70), (.05, 4.3, 1.28), (.12, 3.9, 1.08), 27, (.04, -.04))
        return {}
    return anim


def s_tash(S, T):
    """Burghi alone on the closed file under the lamp; takes the moustache off, holds it before him: it hangs; it moves, stretches, makes a hump: walks away over his claw like a caterpillar, waves, creeps into Ziad's parcel; steam comes out."""
    P.air("noir45", 1.2)
    hb(TOBA(), None, (0, 6.0, 1.7), (5, .05, 2.2), bevel=0)
    hb(O.WOOD(0), None, (0, 3.6, .55), (2.0, .7, .05), bevel=.02)
    lp = K.pbr("i_ppr", (.42, .26, .11), .85, bump=.6, bscale=18)
    hb(lp, None, (-.55, 3.75, .66), (.72, .42, .06), (0, 0, .05), .01)
    K.tube("rbn", [(-1.28, 3.73, .727), (.18, 3.80, .727)], .022, S0.TOM(), None)
    pc = parcel(None, (1.02, 3.45, .77), 1.0)
    l = K.light("SPOT", (0, 3.0, 3.2), 300, (1, .78, .45), .15)
    l.data.spot_size = 1.0
    l.rotation_euler = (.14, 0, 0)
    b, ts = agent(tash=False)
    ink = K.pbr("i_tsh", (.030, .018, .010), .7, bump=1., bscale=40)
    TS = K.tube("tsw", [(0, 0, 0)] * 9, .040, ink, None, [.2, .8, 1.1, 1.1, .9, 1.1, 1.1, .8, .2])
    ey = [ball(CREAM(), None, (0, 0, -9), .022) for _ in (0, 1)]
    ep = [ball(INK(), None, (0, 0, -9), .011) for _ in (0, 1)]
    SM = Puffs(8, (.72, .78, .58), .10)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        g = seg(u, .36, .42)
        w = ease(seg(u, .42, .86))
        off = ease(seg(u, .04, .14))
        bu(T, t, lt, b, -.40, 4.55, .20 + .15 * w, z=.14, look=(lerp(.1, .85, w), lerp(-.5, -.35, w)), wide=lerp(.8, 1.4, g), brow=lerp(-.7, 1., g), tilt=.06 * math.sin(2 * t) + .08 * w, nod=.14, arms=(lerp(2.0, 1.85, off), 1.2), blink=lt - 1. if u < .36 else lt - 3.)
        a = Vector((-.40, 4.22, 1.36))
        h = Vector((.08, 3.72, 1.10))
        p = a.lerp(h, off)
        if g <= 0:
            s = math.sin(5 * t) * .02
            A.pts(TS, [p + Vector(((i - 4) * .038, 0, -.0025 * (i - 4) ** 2 * (1 + off) + s * abs(i - 4) * .25)) for i in range(9)])
            for o in ey + ep:
                o.location = (0, 0, -9)
        else:
            path = [h, Vector((.30, 3.62, .98)), Vector((.50, 3.52, .70)), Vector((.72, 3.44, .645)), Vector((.98, 3.42, .92)), Vector((1.02, 3.45, .86))]
            f = w * (len(path) - 1.001)
            j = int(f)
            q = path[j].lerp(path[j + 1], f - j)
            hu = .5 + .5 * math.sin(16 * t)
            ln = lerp(.045, .026, hu)
            d = (path[j + 1] - path[j]).normalized()
            hide = 1 - seg(u, .84, .90)
            P_ = [q + d * (ln * (i - 4) * hide) + Vector((0, 0, .09 * hu * hide * math.sin(PI * i / 8))) for i in range(9)]
            A.pts(TS, P_)
            for k, (o, e) in enumerate(zip(ey, ep)):
                pp = P_[7] + Vector((-.022 + .044 * k, -.035, .035))
                o.location = pp if hide > .5 else (0, 0, -9)
                e.location = pp + Vector((.006, -.016, .0)) if hide > .5 else (0, 0, -9)
        pc.rotation_euler = (0, .10 * math.sin(20 * t) * seg(u, .88, .92), 0)
        SM.put(t, (1.02, 3.45, .92), (.05, 0, .35), .05 + .05 * seg(u, .88, .95))
        dolly(u, (-.35, -.55, 1.45), (.25, -.35, 1.40), (-.12, 3.8, 1.08), (.22, 3.8, 1.02), 28, (-.04, .04))
        return {}
    return anim
