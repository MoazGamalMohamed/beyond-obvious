"""FILM 48, scene 4: the suspect that blinks.

Lines: 0 B I have found it! the beach shines under my wheel! | 1 Z those are small beings... they shine if somebody touches them! | 2 B I touch them, they shine... I leave them, they sleep! | 3 Z a short flash... then darkness! | 4 B like the lamp of the stairs in our house! | 5 Z but our sea does not blink... even if the waves sleep! | 6 B so it is not them?! I have written them a fine! | 7 Z tell them sorry... and come! | 8 B sorry! sorry! sorry! how many of them there are!"""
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
SOURCES = [(1, 1, "PNAS"), (3, 3, "PNAS"), (5, 5, "PNAS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_wheel)), dict(t0=w(1) - .3, f=live(s_touch)), dict(t0=w(2) - .3, f=live(s_keys)), dict(t0=w(3) - .3, f=live(s_flash)),
            dict(t0=w(4) - .3, f=live(s_stairs)), dict(t0=w(5) - .3, f=live(s_calm)), dict(t0=w(6) - .3, f=live(s_fine)), dict(t0=w(7) - .3, f=live(s_come)),
            dict(t0=w(8) - .3, f=live(s_sorry))]


def s_wheel(S, T):
    """A wet night beach from above: Burghi rolls a figure of loops; behind his wheel a line of sparks runs and dies after him like a fuse; he turns round to catch the end of his own trail and runs in circles."""
    P.air("nite48", 1.0)
    ground((.13, .10, .050), (.10, .085, .040), amp=.03)
    Se = Milk(y=(7.4, 40), amp=.5)
    r = random.Random(8)
    for i in range(14):
        q = r.uniform(-4, 4), r.uniform(6.2, 7.2)
        ball(K.pbr("w_peb%d" % (i % 2), ((.20, .17, .11), (.13, .14, .10))[i % 2], .7, bump=.4, bscale=8), None, (*q, .03), (.12 + .1 * r.random(), .10, .06))
    b = insp()
    SP = [(ball(LUM(2.0), None, (0, 0, -9), .02), r.random(), r.random(), r.random()) for _ in range(190)]
    keylight(1.45, (0, 4, 1))

    def way(t):
        return Vector((1.45 * math.sin(1.15 * t), 4.6 + .95 * math.sin(2.3 * t), 0))

    def anim(t, lt, u):
        Se.put(t, k=.05)
        p, q = way(t), way(t + .03)
        rot = math.atan2(q.x - p.x, -(q.y - p.y)) * .55
        bu(T, t, lt, b, p.x, p.y, rot, look=(.3 * math.sin(3 * t), -.4), wide=1.4, brow=1.0, tilt=.16 * math.cos(1.15 * t), nod=.05, arms=(2.3 + .3 * math.sin(7 * t), 2.3 - .3 * math.sin(7 * t)), blink=lt - 2.2)
        for i, (o, a, c, h) in enumerate(SP):
            back = 2.1 * i / len(SP) + .02
            c_ = way(t - back)
            f = 1 - back / 2.2
            w = .20 * (a - .5)
            o.location = (c_.x + w, c_.y + .16 * (c - .5), .035 + .10 * h * math.sin(PI * min(1, back / .5)))
            o.scale = ((.026 * f ** 1.3 * (.5 + h)),) * 3
        dolly(u, (-1.1, .5, 3.1), (.7, .2, 2.5), (.0, 4.7, .45), (.0, 4.6, .55), 25, (.08, -.08))
        return {}
    return anim


def s_touch(S, T):
    """Inside one drop: clear balls sleep, each with a curl like a cherry; a soft feather comes down and tickles the largest: ping, a green gold flash through its whole body, eyes wide open; it falls asleep again and snores a bubble."""
    P.air("deep48", 1.35)
    N = [Noct() for _ in range(7)]
    PL = [(0, 3.9, 1.30, 3.3), (-1.65, 4.6, 1.75, 1.7), (1.75, 4.7, .80, 1.8), (1.55, 5.2, 2.10, 1.3), (-1.75, 4.9, .55, 1.4), (-.75, 6.4, 2.35, 1.2), (.75, 6.6, .35, 1.2)]
    FE = K.empty("fea", (0, 0, 0))
    K.tube("fea", [(0, 0, 0), (.06, 0, .5), (.22, 0, 1.1), (.50, 0, 1.7)], .016, CREAM(), FE, [.4, .8, 1, 1.2])
    for i in range(26):
        q = i / 25
        x, z_ = .10 * q + .36 * q * q, .12 + 1.35 * q
        for s_ in (-1, 1):
            ball((S0.TOM(), MUST())[i % 2 if q > .5 else 1], FE, (x + s_ * .10 * math.sin(PI * min(1, q + .12)) ** .6, 0, z_ + .06), (.13 * math.sin(PI * min(1, q * .8 + .15)) ** .7 + .01, .010, .026), (0, -s_ * .55, 0))
    BU = [ball(GLASS(.12), None, (0, 0, -9), .05) for _ in range(5)]
    SPK = specks(46, .013, 1.2, seed=4)
    li = K.light("POINT", (0, 3.0, 1.4), 0, (.75, 1., .5), .3)
    keylight(.75, (0, 3, 1.3))

    def anim(t, lt, u):
        def fl(c):
            return max(0, 1 - abs(u - c) / .035) if u < c else math.exp(-(u - c) / .055)
        f0 = fl(.30) + fl(.62)
        wk = seg(u, .28, .31) * (1 - seg(u, .44, .50)) + seg(u, .60, .63) * (1 - seg(u, .82, .90))
        for i, (n, (x, y, z_, s)) in enumerate(zip(N, PL)):
            n.put(t, (x + .05 * math.sin(.8 * t + i), y, z_ + .07 * math.sin(1.1 * t + 2 * i)), s, min(1, f0) if i == 0 else 0, (.4 * math.sin(6 * t), .5) if i == 0 else (0, 0), 1.3, 1 - (wk if i == 0 else 0), .10 * math.sin(.7 * t + i))
        li.data.energy = 26 * min(1, f0)
        d = min(1, max(0, 1 - min(abs(u - .29), abs(u - .61)) / .16))
        FE.location = (.16 + .10 * math.sin(16 * t) * d, 3.42, lerp(3.3, 1.92, ease(d)))
        FE.rotation_euler = (0, .10 * math.sin(16 * t) * d, .2)
        for i, o in enumerate(BU):
            e = (.33 * t + i / 5) % 1
            o.location, o.scale = (.30 + .10 * math.sin(5 * e + i), 3.2, 1.35 + 1.4 * e), (.02 + .07 * e,) * 3
        for i, (o, p, q, h) in enumerate(SPK):
            o.location = (7 * (p - .5) + .1 * math.sin(t + i), 5 + 5 * q, 3.4 * h - .3 + .1 * math.sin(.6 * t + 2 * i))
        dolly(u, (-.35, -.40, 1.15), (.35, .10, 1.45), (.0, 4.2, 1.35), (.0, 4.2, 1.35), 27, (.05, -.05))
        return {}
    return anim


def s_keys(S, T):
    """A concert: a grand row of clear balls on velvet stools; Burghi plays them with two sticks; where the stick lands a ball lights up and jumps; behind his back it lies down again and pulls up a tiny blanket."""
    P.air("room48", .95)
    room(3)
    hb(O.WOOD(0), None, (0, 4.4, .06), (4.2, 1.9, .06), bevel=.02)
    for i in range(24):
        x = -3.8 + 7.6 * i / 23
        cyl(S0.TOM(), None, (x, 6.1 + .10 * math.sin(i * PI), 2.2), .20, 4.6)
    N = [Noct() for _ in range(9)]
    X = [-1.92 + .48 * i for i in range(9)]
    for i, x in enumerate(X):
        y = 3.62 - .10 * math.cos(PI * (i - 4) / 8)
        cyl(BRAS(), None, (x, y, .30), .035, .40)
        ball(PETR(), None, (x, y, .52), (.21, .19, .07))
        ring(BRAS(), None, (x, y, .50), .20, .010, (0, 0, 0))
    BL = [K.empty("blk", (0, 0, -9)) for _ in X]
    for i, e in enumerate(BL):
        ball((MUST(), S0.TOM(), IVOR())[i % 3], e, (0, 0, 0), (.225, .215, .13))
    ST = []
    for _ in (0, 1):
        E = K.empty("stk", (0, 0, 0))
        K.tube("stk", [(0, 0, 0), (0, .0, .50)], .013, O.WOOD(1), E)
        ball(S0.TOM(), E, (0, 0, 0), .042)
        ST.append(E)
    b = insp(bag=False)
    keylight(1.1, (0, 2.8, 1.3))
    SEQ = [4, 6, 2, 5, 3, 7, 1, 6, 4, 2, 5, 8, 0, 4]

    def anim(t, lt, u):
        be = .30
        k = int(lt / be)
        hit = [-9.] * 9
        for j in range(k + 1):
            hit[SEQ[j % len(SEQ)]] = j * be
        for i, (n, x) in enumerate(zip(N, X)):
            d = lt - hit[i]
            y = 3.62 - .10 * math.cos(PI * (i - 4) / 8)
            l_ = min(1, d / .03) * math.exp(-max(0, d) / .38) if d >= 0 else 0
            sl = min(1, max(0, (d - .55) / .3))
            n.put(t, (x, y, .72 + .16 * abs(math.sin(PI * min(1, d / .3))) - .04 * sl), .95, l_, (0, .4), 1.2, sl, .10 * math.sin(5 * t + i) * (1 - sl))
            BL[i].location = (x, y + .02, .625) if sl > .1 else (0, 0, -9)
            BL[i].scale = (1, 1, max(.05, sl))
        L_ = []
        for h in (0, 1):
            ks = [j for j in range(k, -1, -1) if j % 2 == h][:1]
            j = ks[0] if ks else h
            nx = SEQ[(j + 2) % len(SEQ)]
            f = ease(min(1, max(0, (lt - j * be) / (2 * be))))
            x = lerp(X[SEQ[j % len(SEQ)]], X[nx], f)
            L_.append(Vector((x, 3.52, 1.0 + .34 * math.sin(PI * f))))
        a_ = sorted(L_, key=lambda q: q.x)
        cx = (a_[0].x + a_[1].x) / 2
        bu(T, t, lt, b, .6 * cx, 4.55, .10 * cx, z=.42, look=(.5 * cx, -.6), wide=1.2, brow=.7 + .4 * math.sin(6 * t), tilt=.14 * math.sin(PI * lt / be), nod=.08, arms=(2.0 + .8 * (a_[0].z - 1), 2.0 + .8 * (a_[1].z - 1)), blink=lt - 2.4)
        for E, q, s_ in zip(ST, a_, (-1, 1)):
            E.location = q
            hd = Vector((.6 * cx + s_ * .52, 4.10, 1.32))
            E.rotation_mode = "QUATERNION"
            E.rotation_quaternion = (hd - q).to_track_quat("Z", "Y")
            E.scale = (1, 1, max(.4, (hd - q).length / .5))
        dolly(u, (-.9, -.35, 1.55), (.75, .05, 1.40), (-.15, 4.0, .98), (.15, 4.0, .98), 25, (.05, -.05))
        return {}
    return anim


def s_flash(S, T):
    """Ziad stands with an old camera on the breakwater; a dark wave rolls in; as it falls over, its crest burns green gold for one breath from left to right; click; dark again; the picture that comes out of the camera is black."""
    P.air("nite48", .85)
    stars(420, 44)
    Se = Milk(amp=.7)
    n, m = 90, 22
    WV = K.mesh("wvv", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("w_wvv", (.020, .085, .062), .12, coat=.7, emit=(.46, .98, .30), es=0.), None)
    ce = WV.active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    a, f = np.meshgrid(np.linspace(-4.2, 4.8, n), np.linspace(0, 1, m))
    r = random.Random(3)
    FO = [(ball(LUM(2.0), None, (0, 0, -9), .02), r.random(), r.random(), r.random()) for _ in range(150)]
    for i in range(7):
        hb(STONE(), None, (-2.75 + .55 * i, 3.45 + .06 * (i % 2), .10), (.27, .42, .14), (0, 0, .06 * (i % 3 - 1)), bevel=.04)
    z = Y0.ziad((-.95, 3.45, .24))
    CA = K.empty("cam", (0, 0, 0))
    hb(PETR(), CA, (0, 0, 0), (.13, .06, .09), bevel=.02)
    cyl(BRAS(), CA, (0, .09, 0), .062, .10, (PI / 2, 0, 0))
    hb(S0.TOM(), CA, (-.07, 0, .10), (.03, .03, .012), bevel=.005)
    PI_ = K.empty("pct", (0, 0, 0))
    hb(IVOR(), PI_, (0, 0, 0), (.10, .004, .12), bevel=0)
    hb(INK(), PI_, (0, -.006, .015), (.082, .002, .085), bevel=0)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, k=.04)
        y0 = lerp(8.6, 5.0, seg(u, .0, .58))
        h = 1.55 * math.sin(PI * min(1, .15 + .55 * seg(u, 0, .45))) * (1 - ease(seg(u, .46, .64)))
        cu = 1.0 * seg(u, .22, .55)
        hh = h * (1 + .10 * np.sin(1.3 * a + .5)) + .03
        A.put(WV, np.stack([a, y0 + 1.5 * (1 - f) - 1.1 * cu * f ** 3 * h, hh * np.sin(PI / 2 * f) - .30 * cu * f ** 6 * h - .08], -1).reshape(-1, 3))
        ce.default_value = .55 * seg(u, .30, .42) * (1 - seg(u, .54, .66))
        fr = -4.4 + 10.5 * seg(u, .30, .52)
        for o, p, q, g in FO:
            x = -4.0 + 8.4 * p
            d = fr - x
            on = math.exp(-d / 1.9) if d > 0 else 0
            on *= 1 - seg(u, .60, .70)
            o.location = (x, y0 - 1.1 * cu * h + .5 * (q - .5) - .05, max(.03, h * (.72 + .30 * g)) - .06)
            o.scale = (.038 * on * (.5 + q) + .0001,) * 3
        ck = seg(u, .36, .44)
        z_ = seg(u, .66, .78)
        zi(T, t, z, (lerp(.20, .34, z_), -.36 + .06 * z_, lerp(1.42, 1.22, z_), .1, .3), (lerp(-.16, .12, z_), -.36, lerp(1.42, 1.10, z_), -.1, .3), 1, yaw=lerp(.60, .20, z_), pitch=.02 + .16 * z_, brows=.5 + .6 * ck, blink=lt - 3.2)
        CA.location = Vector(z.location) + Vector((lerp(.10, .30, z_), -.42, lerp(1.46, 1.24, z_)))
        CA.rotation_euler = (0, 0, -2.4 + .4 * z_)
        PI_.location = Vector(CA.location) + Vector((-.24 * z_, -.09, .02 - .20 * z_)) if z_ > .02 else (0, 0, -9)
        PI_.rotation_euler = (-.15, .10, 0)
        dolly(u, (-.35, -.55, 1.35), (.25, -.05, 1.25), (.25, 5, 1.05), (.05, 4.4, 1.0), 25, (-.05, .05))
        return {}
    return anim


def s_stairs(S, T):
    """A tall stair house cut open: Burghi hops up the turns; on every landing a lamp with a hat goes on when he comes and off when he has passed; he stops and stands still: dark; he waves his arms: light."""
    P.air("room48", .55)
    hb(K.pbr("w_swl", (.20, .13, .050), .85, bump=.2, bscale=5), None, (0, 8.4, 4), (9, .08, 5), bevel=0)
    for i in range(27):
        x, z_ = -4.6 + 1.15 * (i % 9), .9 + 1.7 * (i // 9) + .3 * (i % 2)
        hb(BRAS(), None, (x, 8.28, z_), (.34, .03, .42 if i % 3 else .30), bevel=.02)
        hb((S0.TOM(), OLIV(), PETR(), HONEY())[(i * 5) % 4], None, (x, 8.24, z_), (.27, .02, .35 if i % 3 else .23), bevel=0)
        ball(IVOR(), None, (x, 8.22, z_ + .04), (.10, .01, .13))
    N_ = 26
    cyl(OLIV(), None, (0, 5, 2.2), .16, 6)
    ST_ = []
    for i in range(N_):
        a = -.6 + .42 * i
        G = K.empty("stp", (0, 5, .10 + .165 * i))
        G.rotation_euler = (0, 0, a)
        hb(O.WOOD(i % 2), G, (.70, 0, 0), (.56, .20, .035), bevel=.012)
        cyl(BRAS(), G, (1.18, 0, .28), .014, .52)
        ST_.append((a, .10 + .165 * i))
    LP = []
    for j, i in enumerate((2, 6, 10, 14, 18, 22)):
        a, zz = ST_[i]
        E = K.empty("lmp", (1.52 * math.cos(a), 5 + 1.52 * math.sin(a), zz + .95))
        m = K.pbr("w_sl%d" % j, (.80, .62, .28), .35, emit=(1., .74, .32), es=0.)
        ball(m, E, (0, 0, 0), .10)
        K.prim("cone", "lsh", S0.TOM(), E, loc=(0, 0, .10), radius1=.19, radius2=.05, depth=.16, vertices=40)
        li = K.light("POINT", (E.location.x, E.location.y, zz + .75), 0, (1, .76, .42), .08)
        LP.append((i, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], li))
    b = insp()
    keylight(.35, (0, 2.8, 2.))

    def anim(t, lt, u):
        go = seg(u, 0, .58) * .75 + seg(u, .86, 1) * .10
        s = 3 + 17 * go
        st = 1 if .62 < u < .78 else 0
        i = int(s)
        fr = s - i
        a, zz = -.6 + .42 * lerp(i, i + 1, ease(fr)), .10 + .165 * (i + min(1, fr * 1.6)) + .14 * math.sin(PI * fr)
        x, y = .82 * math.cos(a), 5 + .82 * math.sin(a)
        wv = seg(u, .78, .81)
        bu(T, t, lt, b, x, y, math.sin(a) * -.3, z=zz + .03, look=(.4, .5) if not st else (.9 * math.sin(6 * t), .1), wide=1.1 + .7 * st, brow=.6 + .5 * st, tilt=.05 * math.sin(8 * t) * (1 - st), arms=(1.9 + .5 * wv * math.sin(16 * t) + .4 * wv, 1.9 - .5 * wv * math.sin(16 * t) + .4 * wv), blink=lt - 2.)
        for k, e, li in LP:
            d = s - k
            on = math.exp(-(max(0, d - 1.2) / 1.0) ** 2) * (d > -1.6)
            on *= (1 - seg(u, .64, .67)) + seg(u, .79, .81)
            e.default_value = 1.9 * min(1, on)
            li.data.energy = 42 * min(1, on)
        cz = zz + .75
        dolly(u, (.5, -.9, cz + .5), (-.45, -.55, cz + .35), (x * .4, 5, cz), (x * .4, 5, cz), 25, (.06, -.06))
        return {}
    return anim


def s_calm(S, T):
    """No wave, no wind: the sea lies like a plate and shines on; Ziad in a tiny round tub in the middle of it with a big kitchen timer; a paper boat stands still; the timer's hand goes round and round, a spider has made its web on it: the light has not blinked once."""
    P.air("nite48", 1.05)
    stars(560, 46)
    Se = Milk(amp=.0, k=.40)
    TB = K.empty("tub", (-.30, 4.2, 0))
    V.lathe("tub", [(.0, -.02), (.55, -.02), (.72, .34), (.68, .34), (.52, .04), (0, .04)], O.WOOD(1), TB, n=80)
    for h in (.08, .26):
        ring(BRAS(), TB, (0, 0, h), .60 + .36 * (h - .02), .014, (0, 0, 0))
    z = Y0.ziad((-.30, 4.2, .05))
    CK = K.empty("clk", (0, 0, 0))
    cyl(S0.TOM(), CK, (0, 0, 0), .34, .12, (PI / 2, 0, 0))
    cyl(CREAM(), CK, (0, -.064, 0), .29, .01, (PI / 2, 0, 0))
    for i in range(12):
        a = PI * i / 6
        hb(INK(), CK, (.245 * math.sin(a), -.072, .245 * math.cos(a)), (.008, .003, .026 if i % 3 == 0 else .014), (0, a, 0), bevel=0)
    H1 = K.empty("hnd", (0, -.080, 0), CK)
    hb(PETR(), H1, (0, 0, .10), (.012, .003, .12), bevel=0)
    H2 = K.empty("hnd", (0, -.086, 0), CK)
    hb(S0.TOM(), H2, (0, 0, .09), (.006, .003, .13), bevel=0)
    ball(BRAS(), CK, (0, -.085, 0), .022)
    ball(BRAS(), CK, (0, 0, .38), (.05, .05, .05))
    PB = K.empty("ppb", (1.25, 4.3, -.02))
    K.mesh("ppb", [(-.34, 0, .20), (.34, 0, .20), (0, -.13, .12), (0, .13, .12), (-.16, 0, 0), (.16, 0, 0), (0, 0, .40)], [(0, 2, 5, 4), (2, 1, 5), (0, 4, 5, 3), (3, 5, 1), (0, 2, 6), (2, 1, 6), (1, 3, 6), (3, 0, 6)], IVOR(), PB)
    ll = K.light("AREA", (.0, 2.6, -.2), 55, (.75, 1., .50), 3.5, tgt=(0, 4.2, 1.3))
    keylight(.85, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        z.location = (-.30, 4.2, .05)
        nd = seg(u, .55, .62) * (1 - seg(u, .80, .86))
        zi(T, t, z, (.42, -.38, 1.14, .1, .3), (.06, -.42, .98, -.1, .3), 1, yaw=.35, pitch=.16 - .12 * nd, tilt=.10 * nd, brows=.5 + .5 * nd, blink=lt - 2.7)
        CK.location = (.02, 3.62, 1.02)
        CK.rotation_euler = (-.10, .04 * math.sin(1.5 * t), .15)
        H1.rotation_euler, H2.rotation_euler = (0, .9 * lt, 0), (0, 7 * lt, 0)
        a = .55 * u
        dolly(u, (.9, -.8, .75), (-.35, -.35, 1.65), (.15, 4.2, .85), (.20, 4.4, .72), 25, (.03, -.03))
        assert a >= 0
        return {}
    return anim


def s_fine(S, T):
    """One clear ball no larger than a plum stands before the inspector's high desk, a bill three times its length round its neck; its lower lip trembles in light; Burghi reads, stops, looks at the stamp in his hand, hides it under his cap."""
    P.air("room48", 1.15)
    room(1)
    hb(O.WOOD(0), None, (-.75, 4.5, .62), (.75, .45, .62), bevel=.04)
    hb(MUST(), None, (-.75, 4.05, .70), (.60, .012, .34), bevel=.01)
    hb(O.WOOD(1), None, (-.75, 4.45, 1.27), (.85, .55, .035), bevel=.02)
    M_ = Meter(None, (-1.35, 4.3, 1.55), 1.0)
    n = Noct()
    cyl(S0.TOM(), None, (.95, 3.7, .30), .26, .10)
    cyl(BRAS(), None, (.95, 3.7, .13), .03, .26)
    BL = Bill(60, 34)
    b = insp()
    SM = K.empty("stm", (0, 0, 0))
    cyl(O.WOOD(1), SM, (0, 0, .10), .035, .14)
    hb(INK(), SM, (0, 0, .02), (.09, .05, .025), bevel=.008)
    TE = [ball(GLASS(.25), None, (0, 0, -9), .02) for _ in range(6)]
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        M_.put(t, .0, (.7, -.4), 1.0)
        fl = .5 + .5 * math.sin(20 * t) if .10 < u < .5 else .15
        hid = ease(seg(u, .52, .66))
        n.put(t, (.95, 3.7, .62 + .012 * math.sin(24 * t) * (u < .55)), 1.35, .35 * fl, (-.7, .6), 1.5, 0, .0, brow=1.2)
        sw = .03 * math.sin(2 * t)
        BL.put([(.70, 3.46, .74), (.74, 3.40, .60), (.95, 3.36, .52), (1.18, 3.42, .62), (1.22, 3.46, .48), (1.24 + sw, 3.40, .22), (1.26, 3.32, .03), (.9, 3.05, .02), (.3, 2.95, .02), (-.5, 3.1, .02)], .055, (.25, 0, .97), (0, -1, 0))
        bu(T, t, lt, b, -.65, 5.02, .28, z=.72, look=(lerp(.7, .1, hid), lerp(-.8, .7, hid)), wide=1.2 + .5 * seg(u, .25, .35), brow=1.0, tilt=.12 * hid * math.sin(2.5 * t), nod=.12 * (1 - hid), arms=(1.9, lerp(2.1, 2.7, hid)), blink=lt - 1.9)
        SM.location = (lerp(-.18, -.42, hid), lerp(4.45, 4.75, hid), lerp(1.62, 2.10, hid)) if hid < .98 else (0, 0, -9)
        SM.rotation_euler = (.2, .3 * math.sin(3 * t), 0)
        for i, o in enumerate(TE):
            e = (.9 * t + i / 6) % 1
            q = -1 if i % 2 else 1
            o.location, o.scale = (.95 + q * (.10 + .10 * e), 3.42, .64 - .30 * e * e), (.018 * (1 - .4 * e) * (u < .6),) * 3
        dolly(u, (.75, -.45, .85), (-.15, -.15, 1.35), (.10, 4.2, 1.0), (.0, 4.2, 1.05), 26, (-.05, .05))
        return {}
    return anim


def s_come(S, T):
    """The low tide is as wide as a mirror: Ziad in the boat ready to leave has thrown the inspector a rope with a loop round the belly; Burghi, hat in hand, faces a tiny heap of clear balls; the rope pulls tight: he slides backwards across the picture on his heels."""
    P.air("nite48", .95)
    stars(420, 48)
    ground((.13, .10, .050), (.10, .085, .040), amp=.02)
    Se = Milk(y=(5.6, 40), amp=.5, z=-.02)
    bt = Boat(meter=False)
    z = Y0.ziad()
    b = insp()
    RP = K.tube("rop", [(0, 0, 0)] * 14, .020, LEATHER(), None)
    RB = K.tube("rop", [(0, 0, 0)] * 24, .020, LEATHER(), None)
    r = random.Random(5)
    N = [(Noct(), r.uniform(-.5, .5), r.uniform(-.25, .25), .55 + .4 * r.random()) for _ in range(9)]
    SP = [(ball(LUM(2.0), None, (0, 0, -9), .02), r.random(), r.random(), r.random()) for _ in range(90)]
    keylight(1.0, (0, 2.8, 1.3))

    def bx(u):
        return lerp(.45, -.35, ease(seg(u, .50, .92)))

    def anim(t, lt, u):
        Se.put(t, k=.05)
        zb = .05 + .02 * math.sin(1.5 * t)
        bt.put(t, (-1.35, 5.1, zb), .12)
        z.location = (-1.05, 4.95, zb + .10)
        pl = seg(u, .44, .54)
        w = .10 * math.sin(7 * t) * pl
        zi(T, t, z, (.42 - .20 * pl + w, -.30, 1.02, .2, .3), (.20 - .34 * pl + w, -.34, .98, -.1, .3), 1, yaw=.75, pitch=.08, lean=-.16 * pl, brows=.8, blink=lt - 1.6)
        x = bx(u)
        bu(T, t, lt, b, x, 3.75, .35 * (1 - pl), look=(.6, -.7), wide=1.3, brow=1.1, tilt=lerp(.10, -.26, pl), nod=.18 * (1 - pl), arms=(2.0, 2.2 + .2 * math.sin(8 * t)), blink=lt - 2.8)
        A.pts(RB, [(x + .275 * math.cos(q), 3.75 + .255 * math.sin(q), .66 + .05 * math.cos(q) * pl) for q in np.linspace(0, 2 * PI, 24)])
        a_, c_ = Vector((x - .26, 3.80, .68)), Vector(z.location) + Vector((.25 - .2 * pl, -.30, 1.0))
        A.pts(RP, [tuple(a_.lerp(c_, q) - Vector((0, 0, (.50 * (1 - pl) + .03) * math.sin(PI * q)))) for q in np.linspace(0, 1, 14)])
        for i, (n, p, q, s) in enumerate(N):
            wv = abs(math.sin(5 * t + i)) if u > .5 else 0
            n.put(t, (1.45 + p, 3.55 + q, .14 * s / .8 + .10 * wv), s, .12 + .5 * wv, (-.7, .5), 1.1, 0, .1 * math.sin(4 * t + i))
        for o, p, q, h in SP:
            xx = lerp(.45, x, p)
            age = seg(u, .5, .92) - p * 1.
            o.location = (xx, 3.72 + .24 * (q - .5), .03 + .06 * h)
            o.scale = (.022 * (.45 - x > .02) * max(0, 1 - 1.2 * max(0, abs(xx - x) - .1)) * (.4 + h) + .0001,) * 3
            assert age < 9
        dolly(u, (.75, -.75, 1.15), (-.25, -.35, 1.30), (.15, 4.2, .85), (-.15, 4.2, .90), 24, (.05, -.05))
        return {}
    return anim


def s_sorry(S, T):
    """An amphitheatre of water: rows and rows of clear balls up to the horizon; Burghi goes along the first row, bows, strokes every little curl; with every "sorry" a wave of light runs up through the rows; at the end he sees how far the rows go and sits down."""
    P.air("deep48", 1.15)
    stars(260, 49)
    N = []
    for j in range(5):
        for i in range(9 + 2 * j):
            a = lerp(-1.02, 1.02, i / (8 + 2 * j))
            R_ = 3.0 + .75 * j
            N.append((Noct(eyes=j < 3), R_ * math.sin(a), 3.0 + R_ * math.cos(a) * .9, .32 + .42 * j, 1.05 + .05 * j, j, a))
    for j in range(5):
        R_ = 3.0 + .75 * j
        K.tube("tie", [(R_ * math.sin(a), 3.0 + R_ * math.cos(a) * .9, .10 + .42 * j) for a in np.linspace(-1.15, 1.15, 30)], .045, BRAS(), None)
    hb(OLIV(), None, (0, 5, -.06), (7, 5, .05), bevel=0)
    FAR = specks(150, .035, 1.3, seed=8)
    b = insp()
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        go = seg(u, 0, .62)
        k = 3 * go
        c = [seg(u, q, q + .30) for q in (.06, .27, .48)]
        x = lerp(-1.5, .85, ease(go))
        sit = ease(seg(u, .72, .82))
        bow = abs(math.sin(PI * k)) * (1 - seg(u, .62, .66))
        for i, (n, X, Y, Zz, s, j, a) in enumerate(N):
            l_ = max(max(0, 1 - abs(q * 7.5 - j - .8 * abs(a - .4)) / 1.1) * (0 < q < 1) for q in c)
            n.put(t, (X, Y, Zz + .10 * l_ + .02 * math.sin(3 * t + i)), s, .08 + .8 * l_, (.4 * (x - X), -.3), .9 + .4 * l_, 0, .10 * math.sin(2 * t + i))
        for i, (o, p, q, h) in enumerate(FAR):
            o.location = (22 * (p - .5), 11 + 8 * q, 2.0 + 3.8 * q + .1 * math.sin(t + i))
        bu(T, t, lt, b, x, 4.35, lerp(.15, 0, sit), z=-.02 - .16 * sit, look=(.5 * math.sin(3 * t) * (1 - sit), lerp(-.3, .9, sit)), wide=1.1 + .6 * seg(u, .64, .70), brow=1.0, tilt=.10 * math.sin(6 * t) * (1 - sit), nod=.32 * bow, arms=(lerp(1.9, .6, sit), lerp(2.1 + .3 * bow, .6, sit)), blink=lt - 2.1)
        dolly(u, (-.55, .25, 1.35), (.25, -1.05, 2.05), (-.35, 4.9, .95), (.10, 5.2, 1.35), 24, (.05, -.03))
        return {}
    return anim
