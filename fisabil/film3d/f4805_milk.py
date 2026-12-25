"""FILM 48, scene 5: a sea of milk.

Lines: 0 Z we are not the first who saw it! the sailors have been writing about it for four hundred years! | 1 B four hundred years... and nobody has paid?! | 2 Z and they called it... the sea of milk! | 3 B did they taste it? I shall bring the biscuits! | 4 Z and the writer Jules Verne... sent his submarine to this sea! | 5 B a submarine in milk! that is my favourite breakfast! | 6 Z and two hundred and fifty years ago a captain thought... that the culprit is a being that the eye does not see! | 7 B and how do I write a fine for somebody I do not see?! | 8 Z we need a larger eye... larger by a lot!"""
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
    from circus import Lens, spot, moss, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    import milky as Y0
    from milky import BRAS, Bac, Bill, Boat, Bucket, Crow, Eye, Fish, IVOR, LUM, Meter, Milk, Noct, OLIV, STEEL, Yacht, insp, room, specks, spoon, swim
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Colorado State"), (2, 2, "Colorado State"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ink)), dict(t0=w(1) - .3, f=live(s_debt)), dict(t0=w(2) - .3, f=live(s_jug)), dict(t0=w(3) - .3, f=live(s_biscuit)),
            dict(t0=w(4) - .3, f=live(s_verne)), dict(t0=w(5) - .3, f=live(s_breakfast)), dict(t0=w(6) - .3, f=live(s_captain)), dict(t0=w(7) - .3, f=live(s_nobody)),
            dict(t0=w(8) - .3, f=live(s_eye))]


def nautilus(par=None, s=1.):
    """A brass submarine from an old novel: a long spindle with a saw on its back, a round window like an eye, a turning screw. Looks to +x. Returns (E, screw)."""
    E = K.empty("nau", (0, 0, 0), par)
    E.scale = (s,) * 3
    o = V.lathe("nau", [(0, -1.35), (.05, -1.10), (.20, -.75), (.29, -.25), (.30, .20), (.22, .70), (.08, 1.10), (.02, 1.42), (0, 1.45)], BRAS(), E, n=60)
    o.rotation_euler = (0, PI / 2, 0)
    for x in (-.60, -.20, .22, .62):
        ring(LEATHER(), E, (x, 0, 0), {-.60: .243, -.20: .295, .22: .298, .62: .240}[x], .012, (0, PI / 2, 0))
    for i in range(9):
        K.prim("cone", "nau", PETR(), E, loc=(-.55 + .15 * i, 0, .34 - .04 * abs(i - 4) / 4 * 1.6), radius1=.045, radius2=.004, depth=.13, vertices=16)
    hb(BRAS(), E, (.05, 0, .33), (.22, .11, .07), bevel=.03)
    ring(PETR(), E, (.42, -.262, .02), .115, .022, (PI / 2, 0, 0))
    ball(K.pbr("w_nwi", (.80, .60, .22), .15, emit=(1, .74, .30), es=.9, coat=.6), E, (.42, -.232, .02), (.105, .04, .105))
    S_ = K.empty("scr", (-1.32, 0, 0), E)
    for i in range(4):
        a = PI / 2 * i
        ball(PETR(), S_, (0, .12 * math.cos(a), .12 * math.sin(a)), (.012, .055, .13), (a - PI / 2 + .0, 0, 0))
    for q in (-1, 1):
        hb(PETR(), E, (-.95, q * .20, 0), (.16, .13, .012), bevel=.005)
    return E, S_


def tall(par=None, s=1.):
    """An old sailing ship of wood with three masts and round sails. Looks to +x. Returns (E, sails)."""
    E = K.empty("tal", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, m = 34, 13
    v = []
    for i in range(n):
        q = 2 * i / (n - 1) - 1
        w = .34 * (1 - max(0, q) ** 2.6 * .96 - .25 * max(0, -q) ** 3)
        top = .36 + .22 * max(0, -q) ** 2 + .10 * max(0, q) ** 2
        for j in range(m):
            a = PI * j / (m - 1)
            v.append((1.25 * q, -w * math.cos(a), top - (top + .16) * math.sin(a) ** .6))
    K.mesh("tal", v, OK.grid(m, n), O.WOOD(0), E).modifiers.new("s", "SOLIDIFY").thickness = .03
    K.mesh("tad", [p for i in range(n) for p in (Vector(v[i * m]) - Vector((0, 0, .05)), Vector(v[i * m + m - 1]) - Vector((0, 0, .05)))], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], O.WOOD(1), E)
    for j in (0, m - 1):
        K.tube("tar", [v[i * m + j] for i in range(n)], .020, MUST(), E)
    K.tube("tab", [(1.15, 0, .42), (1.75, 0, .72)], .022, O.WOOD(1), E, [1, .5])
    Q_ = []
    for x, h in ((-.70, 1.55), (.0, 1.95), (.68, 1.65)):
        cyl(O.WOOD(1), E, (x, 0, h / 2 + .2), .024, h)
        for k, (z0, w) in enumerate(((.62, .40), (1.10, .33), (1.50, .24))):
            if z0 + .3 > h + .15:
                continue
            o = K.mesh("tas", np.zeros((12 * 8, 3)), OK.grid(12, 8), IVOR(), E)
            o.modifiers.new("s", "SOLIDIFY").thickness = .012
            Q_.append((o, x, z0, w, k))
            cyl(O.WOOD(1), E, (x, 0, z0 + .40), .014, 2 * w + .1, (PI / 2, 0, 0))
    return E, Q_


def sail(t, Q_):
    a, f = np.meshgrid(np.linspace(-1, 1, 12), np.linspace(0, 1, 8))
    for o, x, z0, w, k in Q_:
        b = (.16 + .02 * math.sin(2 * t + k + x)) * np.sin(PI * np.clip(f, .02, .98)) ** .7 * (1 - .6 * a ** 2)
        A.put(o, np.stack([x + .03 + b, w * a * (1.10 - .10 * f), z0 + .40 * f], -1).reshape(-1, 3))


def s_ink(S, T):
    """A quill as tall as a man writes by itself in a ship's log; the ink shines green gold; the line of writing runs off the page, becomes a wave, and an old ship sails away upon it; Ziad walks along between the lines."""
    P.air("room48", 1.05)
    room(0)
    hb(O.WOOD(0), None, (0, 6, -.10), (8, 6, .08), bevel=0)
    hb(LEATHER(), None, (0, 5.2, .03), (3.0, 2.0, .05), bevel=.03)
    hb(IVOR(), None, (0, 5.2, .11), (2.85, 1.86, .04), bevel=.02)
    ink = glow("w_ink", (.62, .95, .38), 1.1)
    r = random.Random(2)
    LN = []
    for j in range(4):
        y = 6.35 - .62 * j
        LN.append((K.tube("lin", [(-2.4 + 4.8 * q, y + .05 * math.sin(60 * q + j) * (.4 + .6 * math.sin(17 * q + j) ** 2), .158) for q in np.linspace(0, 1, 90)], .016, ink if j == 3 else INK(), None), y))
    QU = K.empty("qul", (0, 0, 0))
    K.tube("qul", [(0, 0, 0), (.10, 0, .6), (.28, .05, 1.3), (.60, .10, 2.1)], .026, CREAM(), QU, [.25, 1, .9, .5])
    n = 40
    for q_ in (-1, 1):
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, 6))
        cx, cz = .10 + .50 * a + .06 * a * a, .62 + 1.62 * a
        w = .24 * np.sin(PI * np.clip(a * .93 + .05, 0, 1)) ** .6 * (1 - .10 * np.abs(np.sin(26 * a)))
        K.mesh("qlf", np.stack([cx + q_ * f * w * .92, .04 + .10 * a + .05 * f * f, cz - q_ * f * w * .32], -1).reshape(-1, 3), OK.grid(n, 6), (MUST() if q_ > 0 else S0.TOM()), QU).modifiers.new("s", "SOLIDIFY").thickness = .008
    TS, SL = tall(s=.62)
    z = Y0.ziad()
    li = K.light("POINT", (0, 0, 0), 9, (.75, 1., .5), .15)
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .02, .55)
        for j, (o, y) in enumerate(LN):
            q = np.linspace(0, 1, 90)
            if j < 3:
                continue
            f = np.minimum(q, k)
            am = seg(u, .45, .75)
            A.pts(o, np.stack([-2.4 + 4.8 * f, y + .05 * np.sin(60 * f + j) * (.4 + .6 * np.sin(17 * f + j) ** 2), .158 + am * .16 * (1 + np.sin(9 * f - 3 * t)) * np.sin(PI * np.clip(f, 0, 1)) ** .5], -1).tolist())
        x = -2.4 + 4.8 * k
        up = ease(seg(u, .55, .68))
        QU.location = (x, 4.49 + .04 * math.sin(40 * u * 6), .17 + .05 * abs(math.sin(22 * t)) * (up == 0) + 1.6 * up)
        QU.rotation_euler = (.0, .05 * math.sin(11 * t), .15 * math.sin(9 * t))
        li.location = (x, 4.2, .5)
        s_ = ease(seg(u, .50, .66))
        xs = lerp(-1.6, .55, seg(u, .50, 1.))
        TS.location = (xs, 4.50, .20 + .16 * (1 + math.sin(9 * (xs + 2.4) / 4.8 - 3 * t)) * seg(u, .45, .75))
        TS.rotation_euler = (.04 * math.sin(2 * t), .08 * math.sin(3 * t), .0)
        TS.scale = (max(.001, .62 * s_),) * 3
        sail(t, SL)
        z.location = (lerp(-1.35, -.95, ease(seg(u, 0, .5))), 3.55, .15)
        zi(T, t, z, (.42, -.30, lerp(1.0, 1.22, s_), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.35, .75, s_), pitch=.08, brows=.8, blink=lt - 2.4)
        dolly(u, (-.55, -.55, 1.75), (.25, -.25, 1.50), (-.15, 4.4, .72), (.05, 4.4, .82), 25, (.05, -.05))
        return {}
    return anim


def s_debt(S, T):
    """The bill of four hundred years: it comes down a whole winding tower of old ledgers like a slide; Burghi rides down on it with an abacus, counting faster and faster; the beads fly off."""
    P.air("room48", 1.1)
    room(3)
    r = random.Random(5)
    CL = (S0.TOM, PETR, MUST, OLIV, LEATHER)
    for i in range(46):
        a, h = .62 * i, .07 + .105 * i
        hb(CL[i % 5](), None, (1.25 * math.cos(a), 5.6 + 1.25 * math.sin(a), h), (.42, .30, .050), (0, 0, a + .2 * r.random()), bevel=.012)
        hb(IVOR(), None, (1.25 * math.cos(a), 5.6 + 1.25 * math.sin(a), h), (.427, .288, .038), (0, 0, a + .0), bevel=0)
    BL = Bill(120, 46)

    def sp(q):
        a = 5.9 - 9.5 * q
        R_ = 1.45 + .75 * q
        return (R_ * math.cos(a), 5.3 - .35 * q + R_ * math.sin(a) * .85, 3.6 * (1 - q) ** 1.25 + .06)
    PT = [sp(q) for q in np.linspace(0, 1, 160)]
    b = insp(bag=False)
    AB = K.empty("aba", (0, 0, 0))
    for q in (-1, 1):
        hb(O.WOOD(0), AB, (q * .26, 0, 0), (.02, .025, .19), bevel=.005)
        hb(O.WOOD(0), AB, (0, 0, q * .18), (.27, .025, .02), bevel=.005)
    BE = []
    for i in range(4):
        cyl(BRAS(), AB, (0, 0, -.12 + .08 * i), .006, .50, (0, PI / 2, 0))
        for j in range(5):
            BE.append((ball((S0.TOM(), MUST(), PETR())[i % 3], AB, (0, 0, 0), (.026, .036, .036)), i, j))
    FL = [(ball((S0.TOM(), MUST())[i % 2], None, (0, 0, -9), .035), r.random(), r.random(), r.random()) for i in range(26)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        BL.put(PT, .20, (0, .25, 0), (0, 0, 1))
        q = lerp(.30, .985, seg(u, 0, .80) ** 1.4)
        p, p2 = Vector(sp(q)), Vector(sp(min(1, q + .01)))
        d = p2 - p
        en = seg(u, .80, .86)
        rot = max(-.9, min(.9, math.atan2(d.x, -d.y) * .4)) * (1 - en)
        bu(T, t, lt, b, p.x, p.y - .12, rot, z=p.z - .05 + .10 * math.sin(PI * en), look=(.2, -.6 + .8 * en), wide=1.2 + .5 * en, brow=.9, tilt=lerp(-.16 * (1 if d.x > 0 else -1), .05 * math.sin(20 * t) * (1 - seg(u, .9, .95)), en), arms=(2.0 + .1 * math.sin(18 * t), 2.0 - .1 * math.sin(18 * t)), blink=lt - 9)
        AB.location = (p.x + .10 * rot, p.y - .60, p.z + .86 + .10 * math.sin(PI * en))
        AB.rotation_euler = (-.25, .10 * math.sin(9 * t), rot)
        for o, i, j in BE:
            s_ = math.sin((5 + 2 * i) * t * (1 + u) + i)
            o.location = ((-.20 + .055 * j) if s_ > .4 * (j - 2) else (.0 + .05 * j), 0, -.12 + .08 * i)
            o.scale = (.026, .036, .036) if en < .5 or (i + j) % 3 else (.0001,) * 3
        for o, a, c, h in FL:
            e = (u - .83) / .17
            o.location = (p.x + 1.9 * (a - .5) * e, p.y - .6 - .5 * c * e, max(.04, p.z + .9 + (1.0 + h) * e - 3.2 * e * e)) if e > 0 else (0, 0, -9)
        dolly(u, (.55, -.75, 2.35), (-.25, -.45, 1.35), (p.x * .55, 4.9, p.z + .75), (p.x * .55, 4.7, p.z + .70), 24, (.07, -.05))
        return {}
    return anim


def s_jug(S, T):
    """A breakfast table for giants under the night: a jug pours; the milk that comes out shines, runs round an old ship no bigger than a cup, lifts it off the saucer and becomes the sea up to the horizon; the ship rides on it."""
    P.air("nite48", 1.05)
    stars(480, 53)
    Se = Milk(amp=.55, k=.42)
    TS, SL = tall(s=.80)
    JG = K.empty("jug", (0, 0, 0))
    V.lathe("jug", [(0, 0), (.30, 0), (.40, .10), (.42, .35), (.30, .62), (.24, .78), (.30, .90)], CREAM(), JG, n=80)
    ring(PETR(), JG, (0, 0, .36), .425, .018, (0, 0, 0))
    ring(S0.TOM(), JG, (0, 0, .30), .425, .010, (0, 0, 0))
    K.tube("jgh", [(.28, 0, .78), (.56, 0, .74), (.62, 0, .45), (.40, 0, .18)], .035, CREAM(), JG)
    K.prim("cone", "jgl", CREAM(), JG, loc=(-.30, 0, .87), rot=(0, -1.9, 0), radius1=.10, radius2=.02, depth=.16, vertices=30)
    MK = K.pbr("w_pou", (.55, .66, .34), .35, emit=(.66, .92, .42), es=.55)
    ST = K.tube("pou", [(0, 0, 0)] * 16, .085, MK, None, [.75, 1, .9, 1.1, 1.3])
    r = random.Random(3)
    DR = [(ball(MK, None, (0, 0, -9), .03), r.random(), 6.28 * r.random(), r.random()) for _ in range(26)]
    ll = K.light("AREA", (.4, 2.6, -.2), 60, (.75, 1., .50), 3.5, tgt=(0, 5, 1.3))
    keylight(1.0, (0, 2.8, 1.5))
    assert ll

    def anim(t, lt, u):
        ti = ease(seg(u, .04, .18)) * (1 - ease(seg(u, .78, .92)))
        hit = Vector((.95, 5.0, 0))
        on = seg(u, .16, .22) * (1 - seg(u, .80, .84))
        Se.put(t, [(hit.x, hit.y, 3 * lt, .10 * on, .16)], k=.45 + .55 * seg(u, .15, .75))
        JG.location, JG.rotation_euler = (1.85, 5.0, 1.75 + .05 * math.sin(2 * t)), (0, -1.45 * ti, 0)
        JG.scale = (1.25,) * 3
        c_, s_ = math.cos(1.45 * ti), math.sin(1.45 * ti)
        lp = Vector((1.85 + 1.25 * (-.36 * c_ - .88 * s_), 5.0, JG.location.z + 1.25 * (-.36 * s_ + .88 * c_)))
        if on > 0:
            A.pts(ST, [tuple(lp.lerp(hit, q ** .7) * 1. + Vector((.02 * math.sin(8 * q - 14 * t), 0, 0)) - Vector((0, 0, 0 if q < 1 else .1))) if q * 1. <= seg(u, .16, .22) * 1.01 else tuple(lp.lerp(hit, seg(u, .16, .22) ** .7)) for q in np.linspace(0, 1, 16)])
        ST.location.z = 0 if on > .02 else -9
        for o, a, g, h in DR:
            e = (1.6 * t + a) % 1
            o.location = (hit.x + .75 * e * math.cos(g), hit.y + .6 * e * math.sin(g), .9 * h * e * (1 - e) * 2.2) if on > .9 else (0, 0, -9)
            o.scale = (.03 * (1 - .6 * e),) * 3
        x = lerp(-.45, -1.0, ease(seg(u, .2, 1)))
        TS.location = (x, 4.75, Se.at(x, 4.75) + .02 + .06 * math.sin(3 * t) * on)
        TS.rotation_euler = (.06 * math.sin(1.7 * t), .10 * math.sin(2.3 * t) * (.4 + on), PI + .15)
        sail(t, SL)
        dolly(u, (.45, -.75, .95), (-.35, -.65, 1.55), (.30, 5, 1.10), (.10, 5, .85), 25, (-.05, .05))
        return {}
    return anim


def s_biscuit(S, T):
    """The inspector on a jetty with a tray; he dips a biscuit as large as a surfboard into the sea; the wet half shines; he bites: his cheeks shine through; he pulls a face: salt!"""
    P.air("nite48", .95)
    stars(380, 54)
    Se = Milk(amp=.6)
    for i in range(9):
        hb(O.WOOD(i % 2), None, (-2.6 + .40 * i, 4.25, .32), (.185, .75, .035), bevel=.012)
    for x in (-2.4, -.9, .55):
        for y in (3.55, 4.95):
            cyl(O.WOOD(0), None, (x, y, .15), .07, 1.0)
    b = insp()
    BI = K.empty("bis", (0, 0, 0))
    hb(K.pbr("w_bis", (.62, .36, .10), .8, bump=.4, bscale=16), BI, (0, 0, 0), (.26, .045, .52), bevel=.03)
    for i in range(3):
        for j in range(5):
            cyl(K.pbr("w_bih", (.34, .17, .045), .9), BI, (-.15 + .15 * i, -.046, -.36 + .18 * j), .014, .006, (PI / 2, 0, 0))
    WT = hb(K.pbr("w_biw", (.56, .56, .20), .4, emit=(.70, 1., .42), es=.7), BI, (0, 0, -.33), (.268, .053, .20), bevel=.03)
    WS = tuple(WT.scale)
    DR = [ball(LUM(1.4), None, (0, 0, -9), .03) for _ in range(10)]
    CH = [ball(LUM(.9), bpy.data.objects["b_head"], (q * .17, -.185, -.06), (.055, .02, .045)) for q in (-1, 1)]
    r = random.Random(4)
    CB = [(ball(K.pbr("w_bis", (.62, .36, .10), .8), None, (0, 0, -9), .022), r.random(), r.random()) for _ in range(18)]
    ll = K.light("AREA", (.6, 2.6, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4.2, 1.3))
    keylight(1.05, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        dp = ease(seg(u, .06, .24)) * (1 - ease(seg(u, .36, .52)))
        mo = ease(seg(u, .46, .58))
        bite = seg(u, .60, .62)
        yk = seg(u, .74, .80)
        Se.put(t, [(.95, 3.7, .3 + 2 * dp, -.05 * dp, .15)])
        bu(T, t, lt, b, .10, 4.02, lerp(.55, .10, mo), z=.355, look=(lerp(.7, .0, mo), lerp(-.7, .1, mo)), wide=lerp(1.0, .35, bite * (1 - yk)) + .9 * yk, brow=lerp(.6, 1.0, mo) - 1.2 * yk, tilt=.10 * math.sin(9 * t) * bite * (1 - yk) + .16 * math.sin(26 * t) * yk, nod=.05, arms=(1.8, 2.05 + .2 * mo), blink=9)
        BI.location = Vector((.95, 3.55, .36 - .28 * dp)).lerp(Vector((.42, 3.42, 1.12)), mo) + Vector((0, 0, .06 * math.sin(3 * t)))
        BI.rotation_euler = (0, lerp(.10, -.55, mo), .15)
        WT.scale = WS if u > .20 else (.001,) * 3
        for i, o in enumerate(DR):
            e = (1.3 * t + i / 10) % 1
            o.location = (BI.location.x + .12 * math.sin(5 * i), 3.40, BI.location.z - .52 - 1.0 * e * e) if .38 < u < .75 else (0, 0, -9)
        for o in CH:
            o.scale = (.055, .02, .045) if bite > 0 and u < .92 else (.0001,) * 3
        for o, a, c in CB:
            e = (u - .60) / .22
            o.location = (.15 + .7 * (a - .4) * e, 3.35 - .2 * c, 1.15 + .5 * c * e - 1.3 * e * e) if 0 < e < 1 else (0, 0, -9)
        dolly(u, (.65, -.55, 1.05), (.05, .15, 1.45), (.45, 4.2, .85), (.20, 4.0, 1.12), lerp(24, 28, u), (.05, -.05))
        return {}
    return anim


def s_verne(S, T):
    """An old novel opens by itself: out of its pages a stage of paper waves unfolds, and between them a brass submarine rises, water runs off its back, its window looks round like an eye; outside the book the sea begins to shine."""
    P.air("room48", 1.0)
    room(0)
    hb(O.WOOD(0), None, (0, 6, -.10), (8, 6, .08), bevel=0)
    CV = [K.empty("cov", (0, 4.7, .04)) for _ in (0, 1)]
    for q, e in zip((-1, 1), CV):
        hb(S0.TOM(), e, (q * 1.25, 0, 0), (1.25, 1.0, .035), bevel=.02)
        hb(IVOR(), e, (q * 1.18, 0, .07), (1.16, .94, .035), bevel=.01)
        for i in range(7):
            hb(INK(), e, (q * 1.18, -.70 + .21 * i, .107), (.90 - .2 * (i % 3), .010, .001), bevel=0)
    WV = []
    for j in range(5):
        o = K.mesh("pwv", np.zeros((70 * 2, 3)), OK.grid(70, 2), (PETR(), K.pbr("w_pw1", (.16, .28, .12), .6), K.pbr("w_pw2", (.42, .54, .22), .5, emit=(.68, .95, .42), es=.42))[(0, 1, 2, 1, 0)[j]], None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
        WV.append(o)
    N_, SC = nautilus(s=.95)
    SP = specks(50, .013, 1.8, seed=9)
    z = Y0.ziad((-1.95, 3.55, 0))
    li = K.light("POINT", (0, 3.9, .7), 0, (.75, 1., .5), .2)
    keylight(1.15, (0, 2.8, 1.3))
    xs = np.linspace(-1.9, 1.9, 70)

    def anim(t, lt, u):
        op = ease(seg(u, .0, .24))
        for q, e in zip((-1, 1), CV):
            e.rotation_euler = (0, q * lerp(1.45, .06, op), 0)
        up = ease(seg(u, .18, .42))
        for j, o in enumerate(WV):
            h = up * .62 * (.34 + .10 * np.sin(3.2 * xs + 1.5 * j + (1.6 if j % 2 else -1.6) * t) + .06 * j) * (1 - (np.abs(xs) / 1.95) ** 8)
            y = 4.12 + .26 * j
            A.put(o, np.stack([np.concatenate([xs, xs]), np.full(140, y), np.concatenate([np.full(70, .15), .15 + h])], -1))
        s_ = ease(seg(u, .36, .64))
        N_.location = (lerp(-.25, .20, u), 4.50, lerp(-.30, .92, s_) + .04 * math.sin(2 * t))
        N_.scale = (.95 if s_ > .02 else .001,) * 3
        N_.rotation_euler = (.04 * math.sin(1.7 * t), -.34 * math.sin(PI * s_) + .04 * math.sin(2 * t), .12 * math.sin(.9 * t))
        SC.rotation_euler = (11 * t, 0, 0)
        li.data.energy = 11 * up
        for i, (o, p, q, h) in enumerate(SP):
            e = (.35 * t + p) % 1
            o.location = (3.4 * (q - .5), 4.05 + 1.1 * h, .5 + 1.2 * e) if up > .5 else (0, 0, -9)
            o.scale = (.013 * math.sin(PI * e) + .0001,) * 3
        zi(T, t, z, (lerp(.34, .44, s_), -.28, lerp(1.02, 1.28, s_), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.72, pitch=.10, brows=.8 + .3 * s_, blink=lt - 2.4)
        dolly(u, (-.65, -.65, 1.65), (.30, -.25, 1.30), (-.15, 4.5, .70), (-.05, 4.5, .88), 25, (.05, -.05))
        return {}
    return anim


def s_breakfast(S, T):
    """The breakfast of Burghi: napkin, a deep bowl of shining milk, cereal rings as lifebuoys; the little submarine circles round his spoon; he scoops: the submarine sits in the spoon, its periscope turns to him; he puts it back politely and gives it a cereal ring."""
    P.air("room48", 1.25)
    room(4)
    hb(MUST(), None, (0, 3.7, .56), (2.6, .85, .05), bevel=.02)
    for i in range(9):
        hb(S0.TOM(), None, (-2.4 + .6 * i, 3.7, .613), (.10, .85, .002), bevel=0)
    V.lathe("bow", [(0, .02), (.32, .02), (.60, .20), (.74, .42), (.70, .42), (.56, .22), (.30, .06), (0, .06)], CREAM(), None, n=90).location = (0, 3.45, .61)
    ring(PETR(), None, (0, 3.45, 1.02), .725, .016, (0, 0, 0))
    M1 = K.pbr("w_mbw", (.40, .52, .24), .3, emit=(.66, .92, .42), es=.45)
    n, m = 60, 14
    MK = K.mesh("mbw", np.zeros((n * m, 3)), OK.grid(n, m), M1, None)
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    N_, SC = nautilus(s=.24)
    PR = K.tube("per", [(.05, 0, .36), (.05, 0, .72), (.05, -.12, .72)], .035, BRAS(), N_)
    CE = [(ring((S0.TOM(), HONEY(), HONEY())[i % 3], None, (0, 0, 0), .060, .026, (0, 0, 0)), random.Random(i).random() * 6.28, .30 + .34 * random.Random(i + 9).random()) for i in range(9)]
    b = insp(bag=False)
    K.mesh("nap", [(-.20, -.27, .30), (.20, -.27, .30), (0, -.30, -.10)], [(0, 1, 2)], IVOR(), bpy.data.objects["b_body"])
    sp = spoon(1.5)
    li = K.light("POINT", (0, 3.2, 1.45), 5, (.75, 1., .5), .2)
    keylight(1.15, (0, 2.6, 1.6))
    assert li and PR

    def anim(t, lt, u):
        A.put(MK, np.stack([.66 * f * np.cos(a), 3.45 + .66 * f * np.sin(a), .97 + .012 * np.sin(16 * f - 7 * t)], -1).reshape(-1, 3))
        up = ease(seg(u, .34, .52)) * (1 - ease(seg(u, .82, .94)))
        g = 1.9 * t
        circ = Vector((.42 * math.cos(g), 3.45 + .40 * math.sin(g), .985))
        sp_ = Vector((.22, 3.14, .96)).lerp(Vector((.16, 2.98, 1.36)), up)
        gt = seg(u, .28, .34) * (1 - seg(u, .94, .97))
        N_.location = circ.lerp(sp_ + Vector((0, 0, .035)), gt)
        N_.rotation_euler = (0, .06 * math.sin(5 * t), lerp((g + PI / 2) % (2 * PI), PI * .85, gt))
        SC.rotation_euler = (15 * t * (1 - up), 0, 0)
        sp.location, sp.rotation_euler = sp_, (PI / 2 * .0 + .15, 1.12, .25)
        bu(T, t, lt, b, -.05, 4.18, .05, z=.14, look=(.25, lerp(-.8, -.35, up)), wide=1.1 + .5 * up, brow=.8, tilt=.10 * math.sin(2.4 * t) + .10 * up, nod=.10 * (1 - up), arms=(1.6, lerp(1.9, 2.1, up)), blink=lt - 1.4)
        for i, (o, p, r_) in enumerate(CE):
            q = p + .35 * t
            o.location = (r_ * math.cos(q), 3.45 + r_ * math.sin(q), .99 + .01 * math.sin(4 * t + i))
            o.rotation_euler = (.15 * math.sin(3 * t + i), .15 * math.cos(3 * t + i), 0)
        dolly(u, (.45, .55, 1.95), (-.25, .85, 1.60), (.0, 3.8, 1.12), (.04, 3.7, 1.22), lerp(25, 28, u), (-.05, .05))
        return {}
    return anim


def s_captain(S, T):
    """By candle light on the old ship: a captain with a wig-white beard holds a glass of the sea against the flame, then the biggest magnifying glass he has; he sees nothing; behind his back, in the shadow on the sail, the glass is full of tiny dancers."""
    P.air("nite48", 1.0)
    stars(260, 57)
    hb(O.WOOD(1), None, (0, 5, -.05), (5, 3, .05), bevel=0)
    for i in range(12):
        hb(O.WOOD(0), None, (0, 2.6 + .32 * i, .002), (5, .008, .002), bevel=0)
    SA = K.mesh("bsl", [(-2.7, 6.4, .55), (2.9, 6.4, .55), (2.7, 6.5, 3.7), (-2.5, 6.5, 3.7)], [(0, 1, 2, 3)], K.pbr("w_bsl", (.62, .46, .20), .8, emit=(1, .72, .32), es=.30, bump=.2, bscale=5), None)
    cyl(O.WOOD(0), None, (0, 6.55, 3.72), .06, 6, (0, PI / 2, 0))
    SH = K.pbr("w_shd", (.10, .060, .020), .9)
    r = random.Random(3)
    DN = []
    for i in range(15):
        E = K.empty("dnc", (0, 0, 0))
        ball(SH, E, (0, 0, .15), (.085, .008, .15))
        for q in (-1, 1):
            ball(CREAM(), E, (q * .034, -.010, .20), (.018, .004, .024))
        DN.append((E, .30 + 2.0 * r.random(), 1.25 + 1.75 * r.random(), r.random() * 6))
    K.tube("shg", [(.05, 6.34, 1.0), (.05, 6.34, 3.25)], .025, SH, None)
    K.tube("shg", [(2.55, 6.34, 1.0), (2.55, 6.34, 3.25)], .025, SH, None)
    K.tube("shg", [(.05, 6.34, 1.0), (2.55, 6.34, 1.0)], .025, SH, None)
    f_ = Z.folk("captain", (-.45, 3.75, 0))
    BA = K.empty("brl", (.75, 3.75, 0))
    V.lathe("brl", [(0, 0), (.27, 0), (.34, .35), (.27, .70), (0, .70)], O.WOOD(0), BA, n=60)
    for h in (.12, .58):
        ring(BRAS(), BA, (0, 0, h), .305, .016, (0, 0, 0))
    cyl(IVOR(), BA, (.10, .06, .80), .035, .20)
    FL = ball(glow("w_can", (1, .70, .28), 2.4), BA, (.10, .06, .95), (.022, .022, .05))
    cl = K.light("POINT", (.85, 3.70, 1.05), 24, (1, .72, .36), .06)
    GL = K.empty("gla", (0, 0, 0))
    V.lathe("gla", [(0, 0), (.075, 0), (.085, .20)], K.pbr("w_gla", (.62, .74, .56), .06, alpha=.22, coat=.6), GL, n=50)
    V.lathe("glw", [(0, .01), (.070, .01), (.078, .15), (0, .15)], LUM(.7), GL, n=50)
    MG = K.empty("mgl", (0, 0, 0))
    ring(BRAS(), MG, (0, 0, 0), .15, .016, (PI / 2, 0, 0))
    ball(GLASS(.06), MG, (0, 0, 0), (.14, .015, .14))
    cyl(O.WOOD(0), MG, (0, 0, -.25), .018, .22)
    keylight(.75, (0, 2.8, 1.3))
    assert SA

    def anim(t, lt, u):
        fk = 1 + .10 * math.sin(17 * t) + .06 * math.sin(29 * t)
        cl.data.energy = 24 * fk
        FL.scale = (.022, .022, .05 * fk)
        k = ease(seg(u, .10, .30))
        m = ease(seg(u, .42, .56))
        gx, gz = lerp(.26, .30, k), lerp(.95, 1.02, k)
        f_.pose(t, look=(.5 * k, .1), wide=lerp(.9, 1.6, m), brow=lerp(.3, 1.1, m), tilt=.05 * math.sin(2 * t), nod=.04, blink=lt - 2.6, a=(gx, -.42, gz), b=(lerp(-.24, .10, m), -.46, lerp(.80, .92, m)))
        GL.location = (-.45 + gx + .02, 3.28, gz - .04)
        MG.location = (-.45 + lerp(-.24, .10, m) + .02, 3.20, lerp(.80, .92, m) + .24)
        MG.rotation_euler = (0, .10 * math.sin(3 * t), .2)
        for E, x, z_, p in DN:
            E.location = (x + .20 * math.sin(1.3 * t + p), 6.33, z_ + .12 * abs(math.sin(4 * t + p)) - .1)
            E.rotation_euler = (0, .5 * math.sin(4 * t + p), 0)
            E.scale = (1.7 + .15 * math.sin(8 * t + p), 1, 1.6)
        dolly(u, (-.55, -.45, 1.35), (.35, .10, 1.50), (.05, 4.4, 1.35), (.30, 4.8, 1.55), lerp(26, 24, u), (.05, -.04))
        return {}
    return anim


def s_nobody(S, T):
    """The office of the inspector: a chair for the accused, empty; Burghi questions it with a lamp, offers it a biscuit, hands it the bill: the bill falls to the floor; he picks it up, hangs it on a pin in the air: it stays there; he is satisfied, then frightened."""
    P.air("room48", 1.0)
    room(1)
    hb(O.WOOD(0), None, (0, 6, -.05), (6, 6, .05), bevel=0)
    CH = K.empty("chr", (.85, 3.95, 0))
    hb(S0.TOM(), CH, (0, 0, .46), (.27, .25, .04), bevel=.025)
    hb(S0.TOM(), CH, (0, .24, .88), (.27, .03, .26), bevel=.025)
    for q in (-1, 1):
        for w_ in (-1, 1):
            cyl(O.WOOD(1), CH, (q * .22, w_ * .20, .22), .022, .44)
    SPT = spot(None, (.85, 3.95, .0), .62, .06)
    LA = K.empty("lap", (.85, 4.0, 2.75))
    K.prim("cone", "lap", PETR(), LA, loc=(0, 0, 0), radius1=.32, radius2=.07, depth=.24, vertices=50)
    ball(glow("w_bl", (1, .70, .28), 1.6), LA, (0, 0, -.10), .08)
    cyl(INK(), LA, (0, 0, .8), .010, 1.4)
    sl = K.light("SPOT", (.85, 3.95, 2.6), 160, (1, .80, .50), .1, tgt=(.85, 3.95, 0))
    b = insp()
    BL = Bill(30, 12)
    PN = ball(S0.TOM(), None, (0, 0, -9), .028)
    keylight(.95, (0, 2.8, 1.3))
    assert sl and SPT

    def anim(t, lt, u):
        LA.rotation_euler = (0, .10 * math.sin(1.7 * t), 0)
        gv = ease(seg(u, .10, .24))
        fa = seg(u, .28, .40)
        pk = ease(seg(u, .46, .60))
        bk = ease(seg(u, .80, .90))
        sw = .06 * math.sin(4 * t)
        if u < .28:
            c = Vector((lerp(-.05, .42, gv), 3.40, 1.02))
            pts = [(c.x, c.y, c.z), (c.x + .03, c.y - .03, c.z - .22), (c.x + sw, c.y, c.z - .46)]
        elif u < .46:
            f = fa
            y_ = 3.5 - .15 * math.sin(3 * PI * f)
            x_ = .75 + .25 * math.sin(2.5 * PI * f)
            zz = lerp(1.0, .03, f)
            pts = [(x_ - .02, y_ - .23 * f, zz + .20 * (1 - f)), (x_, y_, zz), (x_ + .02, y_ + .23 * f, zz - .20 * (1 - f) + .0)]
        else:
            c = Vector((.75, 3.5, .1)).lerp(Vector((.85, 3.72, 1.42)), pk)
            pts = [(c.x, c.y, c.z), (c.x + .5 * sw, c.y - .02, c.z - .22), (c.x + sw, c.y, c.z - .46)]
        BL.put(pts, .11, (1, 0, 0), (0, -1, 0))
        PN.location = (.85, 3.69, 1.40) if pk >= .98 else (0, 0, -9)
        dn = seg(u, .42, .48) * (1 - seg(u, .52, .58))
        bu(T, t, lt, b, lerp(-.42, -.80, bk), 3.72, lerp(.55, .40, bk), look=(.7, lerp(.0, -.8, fa * (1 - pk))), wide=lerp(.9, 1.8, seg(u, .72, .76)), brow=lerp(-.3, 1.2, seg(u, .70, .76)), tilt=.06 * math.sin(3 * t) + .12 * dn - .10 * bk, nod=.30 * dn, arms=(1.9 + .7 * bk, lerp(2.15 - .4 * dn, 2.4, seg(u, .5, .6))), blink=lt - 1.2)
        dolly(u, (-.55, -.65, 1.35), (.35, -.25, 1.25), (.15, 4, .98), (.18, 4, 1.05), 26, (.05, -.05))
        return {}
    return anim


def s_eye(S, T):
    """Ziad takes a magnifying glass out of his pocket, too small; pulls on it: a telescope, longer, too small; he climbs it like a ladder between the stars; at the end hangs the satellite asleep; he knocks: the big eye opens and shines."""
    P.air("nite48", 1.25)
    stars(560, 59)
    z = Y0.ziad((-.85, 3.75, 0))
    hb(O.WOOD(1), None, (0, 5, -.05), (6, 3.2, .05), bevel=0)
    TL = K.empty("tel", (0, 0, 0))
    SG = []
    for i, (r_, L_) in enumerate(((.060, .5), (.085, .6), (.115, .7), (.150, .8), (.190, .9))):
        G = K.empty("tls", (0, 0, 0), TL)
        cyl((BRAS(), S0.TOM(), BRAS(), PETR(), BRAS())[i], G, (0, 0, L_ / 2), r_, L_)
        ring(BRAS(), G, (0, 0, L_), r_ * 1.02, .016, (0, 0, 0))
        SG.append((G, L_))
    Ey = Eye()
    K.light("AREA", (.6, 2.6, 3.4), 60, (1, .82, .5), 1.5, tgt=(1.05, 5, 3.6))
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .62))
        wk = seg(u, .66, .72)
        d = Vector((1.55, .45, 2.35)).normalized()
        o0 = Vector((-.52, 3.42, 1.18))
        TL.location = o0
        TL.rotation_mode = "QUATERNION"
        TL.rotation_quaternion = d.to_track_quat("Z", "Y")
        at = 0
        for i, (G, L_) in enumerate(SG):
            G.location.z = at * k + .012 * i
            G.scale = (1, 1, lerp(.45, 1, k))
            at += L_ * .82
        tip = o0 + d * (3.05)
        zi(T, t, z, (.38, -.34, 1.18, .2, .3), (.10, -.38, 1.04, -.1, .3), 1, yaw=.55, pitch=lerp(.05, -.30, k), lean=-.06 * k, brows=.8, blink=lt - 2.3)
        Ey.put(t, tuple(tip + Vector((.34, .15, .42 + .04 * math.sin(1.5 * t)))), (.45, .10 * math.sin(1.1 * t), -.25), 1.0, (-.5 * wk + .3 * math.sin(4 * t) * wk, -.6 * wk), 1 - wk)
        dolly(ease(seg(u, .1, .75)), (-.15, -.75, 1.25), (.35, -1.35, 1.65), (-.45, 4, 1.10), (.45, 4.6, 2.30), 24, (-.05, .06))
        return {}
    return anim
