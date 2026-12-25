"""FILM 41, scene 13: twenty-six spies.

Lines: 0 Z but who has seen her arrive? nobody... until the spies came! | 1 B spies?! where?! behind you?! | 2 Z on her back! a small device... it talks to the satellites! | 3 B a bag on the back of a fish! I want one! | 4 Z they let twenty-six travellers go... from islands in the middle of the ocean! | 5 B and how many arrived? tell me! my heart is of iron! | 6 Z five messages... from the Sargasso sea! | 7 B she has arrived! she has arrived! when was this? | 8 Z they published it in 2022... a hundred years after Schmidt!"""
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
    import marac as L
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Scientific Reports"), (4, 4, "Scientific Reports"), (6, 6, "Scientific Reports"), (8, 8, "Scientific Reports")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_spies)), dict(t0=w(1) - .3, f=live(s_behind)), dict(t0=w(2) - .3, f=live(s_device)), dict(t0=w(3) - .3, f=live(s_bag)),
            dict(t0=w(4) - .3, f=live(s_islands)), dict(t0=w(5) - .3, f=live(s_heart)), dict(t0=w(6) - .3, f=live(s_five)), dict(t0=w(7) - .3, f=live(s_arrived)),
            dict(t0=w(8) - .3, f=live(s_hundred))]


def _lady(r=.10, **k):
    e = Eel(r=r, **k)
    e.silver(1.)
    e.big = 1.7
    return e


def _tag(par=None, s=1., hat=True, eyes=True):
    """A small satellite tag: a float like a pear, a long thin aerial, a lamp; as a spy it wears a dark hat and a collar."""
    E = K.empty("tag", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("tgb", [(0, -.17), (.030, -.165), (.050, -.08), (.095, .03), (.090, .10), (.050, .145), (0, .155)], U.SAFF(), E, n=50)
    ring(S0.INK(), E, (0, 0, -.03), .072, .010)
    cyl(mat("e_ant", (.10, .085, .045), .4, metal=.6), E, (0, 0, .36), .007, .44)
    g = ball(glow("e_tgl", (1, .30, .05), 2.2), E, (0, 0, .59), .020)
    if eyes:
        for q in (-1, 1):
            ball(S0.CREAM(), E, (q * .036, -.078, .055), (.028, .018, .030))
            ball(S0.INK(), E, (q * .036, -.095, .052), (.012, .008, .014))
    if hat:
        h = K.empty("tgh", (0, 0, .125), E)
        h.rotation_euler = (.10, .12, 0)
        V.lathe("tgk", [(0, .11), (.055, .115), (.072, .09), (.078, .015), (.150, .0), (.150, -.006), (.07, -.004)], mat("e_spy", (.16, .10, .045), .9), h, n=50)
        ring(S0.INK(), h, (0, 0, .024), .079, .010)
        V.lathe("tgc", [(.085, -.10), (.135, .0), (.125, .005), (.08, -.09)], mat("e_spc", (.40, .27, .11), .9), E, n=40)
    return E, g


def s_spies(S, T):
    """Night on a calm sea: one after another, with a soft pop, round heads with dark hats and long aerials rise out of the water, look left, look right, in step; between two of them, too, Burghi's cap."""
    P.air("nit41", 1.0, (0, 4, 1))
    O.stars(500, 6, 60., 1.4)
    S0.moon((-10, 42, 11), 2.2)
    oc = U.Ocean(U.GLASSW(1), foam=0)
    r = random.Random(4)
    TG = []
    for i in range(11):
        x, y = (-2.5 + 1.0 * (i % 6) + .5 * (i // 6), 3.4 + 1.5 * (i // 6) + .3 * (i % 2))
        E, g = _tag(None, 2.0)
        TG.append((E, g, x, y, .10 + .045 * r.randrange(11)))
    b, z = S0.burghi(), S0.ziad()
    BT = K.empty("bot", (0, 0, 0))
    v = []
    for i in range(28):
        q = i / 27
        w_ = .52 * (1 - abs(2 * q - 1) ** 3) ** .8 + .02
        for j in range(11):
            a = PI * j / 10
            v.append((-1.0 + 2.0 * q, w_ * math.cos(a), .42 + .16 * (2 * q - 1) ** 2 - .46 * math.sin(a) ** .7))
    m = K.mesh("bth", v, OK.grid(11, 28), TOM(), BT)
    m.modifiers.new("s", "SOLIDIFY").thickness = .05
    keylight(.95, (0, 3.6, 1.0))

    def anim(t, lt, u):
        oc.set(.9 * t, .13)
        oc.ride(BT, 1.35, 5.6, -.2, .7, -.02)
        h = BT.location.z
        lk = math.copysign(min(1, abs(3 * math.sin(2.0 * t))), math.sin(2.0 * t))
        for i, (E, g, x, y, d) in enumerate(TG):
            k = seg(u, d, d + .07)
            pop = ease(k) + .25 * math.sin(PI * seg(u, d + .04, d + .12))
            E.location = (x, y, oc.at(x, y) - .75 + .92 * pop)
            E.rotation_euler = (.05 * math.sin(2 * t + i), .06 * math.sin(1.7 * t + i), .75 * lk * (u > .62) + .3 * math.sin(i))
            g.scale = (.020 if (t * 1.3 + i * .37) % 1 < .5 else .004,) * 3
        z.location = (1.62, 5.6, h + .12)
        zi(T, t, z, (.30, -.36, 1.10, .1, .3), (-.44, -.32, 1.20, -.4, .3), ease(seg(u, .10, .25)), yaw=-.25 + .3 * lk * .3, brows=.5, blink=lt - .8)
        bu(T, t, lt, b, .92, 5.45, .15, z=h + .22, look=(.8 * lk, .0), wide=.9, brow=.8, tilt=.05, arms=(1.0, 1.0), blink=lt - 1.2)
        dolly(u, (-.75, -.65, 1.05), (.35, -.35, 1.55), (.10, 4.2, .85), (.10, 4.2, .82), 23, (-.05, .05))
        return {}
    return anim


def _deep(k=1., y=16.):
    S0.under(.9 * k, tgt=(0, 3.4, 1.2), y=y)
    keylight(.85 * k, (0, 3.2, 1.2))
    return S0.Motes(130)


def s_behind(S, T):
    """Burghi whirls round with a magnifier, looks behind Ziad, under his arm, into his collar; each time a small hat ducks behind the weed on the other side."""
    MT = _deep()
    WD = S0.Weed(30, ((-3.6, 3.6), (4.2, 6)), 3.4, (1.6, 3.2), 9)
    b, z = S0.burghi(), S0.ziad()
    TG = [_tag(None, 1.5) for _ in range(3)]
    MG = K.empty("mgn", (0, 0, 0))
    ring(GOLD(), MG, (0, 0, .28), .17, .020, (PI / 2, 0, 0))
    cyl(K.pbr("e_len", (.8, .9, .66), .03, coat=1., alpha=.16), MG, (0, 0, .28), .165, .012, (PI / 2, 0, 0))
    cyl(S0.WALN(0), MG, (0, 0, .03), .022, .20)

    def anim(t, lt, u):
        MT.set(t)
        WD.set(t)
        a = 2.9 * lt
        bx, by = .15 + .95 * math.sin(a), 3.0 - .50 * math.cos(a)
        fl = .05 * math.sin(2 * t)
        rt = -.65 * math.sin(a)
        bu(T, t, lt, b, bx, by, rt, z=.12 + fl, look=(-.5 * math.sin(a), .1), wide=1.0, brow=-.2, tilt=.14 * math.sin(a), arms=(1.35, 1.0) if math.sin(a) > 0 else (1.0, 1.35), blink=lt - .9)
        s = -1 if math.sin(a) > 0 else 1
        MG.location, MG.rotation_euler = (bx + s * .42, by - .36, 1.20 + fl), (0, .25 * s, .3 * s)
        z.location = (.15, 3.45, .08 - fl)
        z.rotation_euler = (0, 0, 0)
        zi(T, t, z, (.44, -.30, 1.26, .4, .3), (-.44, -.30, 1.26, -.4, .3), 1, yaw=.55 * math.sin(a - .6), brows=.7, blink=lt - .6)
        for i, (E, g) in enumerate(TG):
            k = max(0, math.sin(a + 2.1 * i + 2.)) ** .6
            x = (-1.75, 1.95, -.95)[i]
            E.location = (x + .30 * k * (1 if i != 1 else -1), (3.9, 3.8, 4.4)[i], (1.35, 1.75, 2.2)[i] + .04 * math.sin(3 * t + i) - .5 * (1 - k))
            E.rotation_euler = (0, .35 * (1 if i != 1 else -1) * k, 0)
            E.scale = (1.5 * (.02 + .98 * min(1, 1.6 * k)),) * 3
            g.scale = (.020 if (t * 1.7 + i * .37) % 1 < .5 else .004,) * 3
        dolly(u, (.30, -.50, 1.35), (-.25, -.65, 1.35), (.10, 3.2, 1.15), (.10, 3.2, 1.18), 22, (.05, -.05))
        return {}
    return anim


def s_device(S, T):
    """She sleeps in the current; on her back, no longer than a hand, rides the device, its lamp blinks; with every blink a ring of light goes up through the water, out of the sea, up to a gold satellite that answers."""
    P.air("nit41", .95, (0, 5, 2))
    O.stars(500, 6, 60., 1.4)
    DW = K.mesh("bck", [(-26, 15, -14), (26, 15, -14), (26, 15, 1.95), (-26, 15, 1.95)], [(0, 1, 2, 3)], glow("e_dp", (.030, .20, .13), .55), None)     # noqa: F841
    n = 120
    a, c = np.meshgrid(np.linspace(-12, 12, n), np.linspace(1.2, 15, 60))
    WS = K.mesh("wsf", np.zeros((60 * n, 3)), OK.grid(n, 60), K.pbr("e_wsf", (.16, .42, .28), .06, coat=1., alpha=.45), None)
    e = _lady(.125)
    E_, g = _tag(None, 1.0, False, False)
    SA, SW = U.satellite((0, 0, 0), .40)
    RG = [ring(glow("e_sig", (1, .60, .18), 1.7), None, (0, 0, -9), 1., .035) for _ in range(6)]
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.75,) * 3
    keylight(.95, (0, 3.4, 1.0))
    K.light("AREA", (2.2, 1.5, 4.2), 60, (1, .82, .50), 1., (.9, 4.8, 3.6)).visible_glossy = False
    MT = S0.Motes(90)

    def anim(t, lt, u):
        MT.set(t, .1, (-1.2, 1.8))
        zs = 1.98 + .05 * np.sin(1.4 * a + 1.8 * t) + .035 * np.sin(2.6 * a - 1.3 * c + 2.4 * t)
        A.put(WS, np.stack([a, c, zs], -1).reshape(-1, 3))
        s = np.linspace(0, 1, 90)
        up = np.clip(1 - s / .16, 0, 1) ** 1.5
        P_ = np.stack([1.55 - 3.3 * s, 3.2 + .12 * np.sin(8 * s - 3.4 * t) * (.25 + s), .62 + .06 * np.sin(6 * s - 2.7 * t) + .34 * up], 1)
        e.put(P_, t, look=(.2, .3), wide=.3, yaw=.45, blink=lt - 1.6, brow=.6, smile=1.2)
        p = P_[34]
        E_.location, E_.rotation_euler = (float(p[0]), float(p[1]), float(p[2]) + .29), (.05 * math.sin(3 * t), -.18, 0)
        q0 = Vector((float(p[0]) - .10, float(p[1]), float(p[2]) + .88))
        SA.location, SA.rotation_euler = (.72 + .15 * math.sin(.5 * t), 5.6, 3.75), (.35, .15 * math.sin(.7 * t), .5)
        q1 = Vector(SA.location) + Vector((0, 0, -.35))
        per = 1.1
        ph = (lt / per) % 1
        g.scale = (.030 if ph < .3 else .006,) * 3
        for i, o in enumerate(RG):
            f = ((lt / per) + i / 3) / 2 % 1
            if i % 2 == 0:
                f = (lt / (2 * per) + i / 6) % 1
                o.location = q0.lerp(q1, f)
            else:
                f = (lt / (2 * per) + i / 6) % 1
                o.location = q1.lerp(q0, f)
            sc = .07 + .26 * math.sin(PI * f)
            o.scale = (sc,) * 3 if (i % 2 == 0 or lt > 1.4) else (.0005,) * 3
            d = q1 - q0
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        z.location = (-1.80, 3.5, -.10 + .04 * math.sin(1.4 * t))
        zi(T, t, z, (.52, -.30, 1.12, .4, .2), (-.24, -.30, 1.0, -.2, .2), ease(seg(u, .05, .2)), yaw=.45, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, -1.05, 4.2, .35, z=-.10, look=(.6, .6), wide=.9, brow=.9, tilt=.08, arms=(.9, 1.0), blink=lt - 1.2)
        dolly(u, (-.65, -1.35, 1.05), (.35, -1.0, 1.75), (.05, 4, 1.62), (.12, 4, 1.72), 21, (-.05, .05))
        return {}
    return anim


def s_bag(S, T):
    """Burghi with a school bag as large as himself: aerials, a dish that turns, an umbrella, a kettle, a compass; he turns proudly in front of a shop mirror; the bag pulls him over backwards."""
    P.air("rom41", .62, (0, 3, 1.1))
    U.planks(-2, 6, 5., 0)
    hb(mat("e_shp", (.13, .23, .085), .9, bump=.3, bscale=8), None, (0, 4.8, 2.), (6, .08, 2.))
    for j in range(2):
        hb(S0.WALN(0), None, (0, 4.6, 1.55 + .75 * j), (3.0, .16, .03))
        for i in range(9):
            m_ = (TOM(), U.SAFF(), mat("e_bg2", (.10, .20, .07), .8), S0.WALN(0))[(i + j) % 4]
            hb(m_, None, (-2.6 + .65 * i, 4.56, 1.79 + .75 * j), (.17, .10, .20), bevel=.05)
            hb(S0.CREAM(), None, (-2.6 + .65 * i, 4.45, 1.74 + .75 * j), (.11, .02, .08), bevel=.02)
    hb(GOLD(), None, (1.55, 4.2, 1.10), (.52, .04, 1.02), bevel=.03)
    hb(K.pbr("e_mir", (.62, .74, .58), .03, metal=1.), None, (1.55, 4.15, 1.10), (.45, .01, .95), bevel=.004)
    b, z, e = S0.burghi(), S0.ziad(), _lady(.085)
    BP = K.empty("bpk", (0, .34, .66), b)
    m = mat("e_bpk", (.62, .16, .035), .75, bump=.5, bscale=30)
    hb(m, BP, (0, .20, .14), (.36, .20, .44), bevel=.10)
    hb(U.SAFF(), BP, (0, .42, .02), (.26, .05, .20), bevel=.05)
    for s in (-1, 1):
        K.tube("bps", [(s * .20, .02, .46), (s * .24, -.22, .36), (s * .26, -.42, .10), (s * .22, -.18, -.18), (s * .20, .06, -.22)], .034, S0.INK(), BP)
        cyl(mat("e_ant", (.10, .085, .045), .4, metal=.6), BP, (s * .27, .20, 1.02), .010, .95, (0, s * .10, 0))
        ball(glow("e_tgl", (1, .30, .05), 2.2), BP, (s * .317, .20, 1.50), .032)
    DS = K.empty("dsh", (0, .20, .60), BP)
    cyl(O.BRASS(), DS, (0, 0, .08), .018, .20)
    dd = V.lathe("dsd", [(0, 0), (.13, .015), (.24, .06), (.31, .13), (.30, .135), (.23, .07), (0, .015)], S0.CREAM(), DS, n=60)
    dd.location, dd.rotation_euler = (0, -.02, .28), (1.15, 0, 0)
    cyl(O.BRASS(), DS, (0, -.17, .35), .010, .30, (1.15, 0, 0))
    ball(TOM(), DS, (0, -.31, .41), .026)
    ball(O.BRASS(), BP, (.44, .20, .05), (.09, .09, .10))
    K.tube("ktl", [(.50, .20, .06), (.58, .20, .10), (.62, .20, .17)], .018, O.BRASS(), BP)
    cyl(mat("e_um", (.10, .22, .08), .8), BP, (-.44, .20, .15), .045, .75)

    def anim(t, lt, u):
        k = ease(seg(u, .06, .56))
        fall = ease(seg(u, .72, .90))
        rt = -.25 + 2 * PI * k
        bu(T, t, lt, b, -.25, 2.80, rt, z=.02 * abs(math.sin(8 * t)) * (k < 1), look=(.4, .1 + .6 * fall), wide=.8 + .6 * fall, brow=1., tilt=.06 * math.sin(3 * t), arms=(1.1 + .5 * fall, 1.2 + .5 * fall), blink=lt - 1.2)
        b.rotation_euler.x = 1.05 * fall + .06 * math.sin(10 * u) * (fall > .98)
        b.location.y = 2.80 - .05 * fall
        b.location.z = .02 + .10 * fall
        DS.rotation_euler.z = 2.2 * t
        z.location = (1.72, 2.95, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.52, -.32, 1.20, -.4, .3), ease(seg(u, .66, .78)), yaw=-.45, brows=.8, tilt=.10, blink=lt - .8)
        e.put(S0.even([(-1.62, 2.7, 1.18 + .02 * math.sin(3 * t)), (-1.65, 2.82, .9), (-1.75, 3.0, .45), (-1.5, 3.0, .10), (-1.1, 3.2, .09), (-1.5, 3.4, .09), (-2.0, 3.2, .09)]), t, look=(.6, .1), wide=.3, lids=.15, yaw=.55, blink=lt - 1.0, brow=1.2)
        dolly(u, (-.65, -.55, 1.15), (.45, -.45, 1.40), (.0, 3.1, 1.08), (.05, 3.1, 1.08), 22, (-.05, .05))
        return {}
    return anim


def s_islands(S, T):
    """Green volcano islands in a morning sea; from a stone slipway a queue of silver ladies, each with a tiny lamp on her back, slides into the water, one behind the other: twenty-six, one count per splash."""
    P.air("sea41", 1.15, (0, 5, 1))
    oc = U.Ocean(U.GLASSW(1), y=(1.4, 60), foam=0)
    for i, (x, y, h, r_, s) in enumerate(((-6.5, 26, 5.2, 6.5, 1), (5.5, 34, 7.5, 8.5, 2), (14, 28, 3.4, 5.5, 3))):
        n, m = 90, 40
        q = random.Random(s)
        ph = [q.uniform(0, 6.28) for _ in range(4)]
        v = []
        for j in range(m):
            f = j / (m - 1)
            for k in range(n):
                a = 2 * PI * k / n
                rr = r_ * (f ** .95) * (1 + .12 * math.sin(3 * a + ph[0]) + .06 * math.sin(7 * a + ph[1]))
                zz = h * (1 - f) ** 1.35 - (.9 * math.exp(-(f / .09) ** 2)) + .16 * math.sin(9 * a + ph[2]) * f * (1 - f) * 4 - .3
                v.append((x + rr * math.cos(a), y + rr * math.sin(a), zz))
        K.mesh("vlc", v, [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(m - 1) for k in range(n)], K.pbr("e_vlc", (.085, .19, .050), .95, bump=1.2, bscale=5, col2=(.20, .24, .065), cscale=.5), None)
    K.mesh("qay", [(-6, 1.0, .62), (.35, 1.0, .62), (.35, 5.0, .62), (-6, 5.0, .62), (.35, 1.0, -1), (.35, 5.0, -1)], [(0, 1, 2, 3), (1, 4, 5, 2)], S0.STONE(0), None, smooth=False)
    for i in range(13):
        for j in range(5):
            hb(S0.STONE((i + 2 * j) % 3), None, (-5.4 + .46 * i + .1 * (j % 2), 2.35 + .5 * j, .64), (.215, .235, .035), bevel=.02)
    K.mesh("slp", [(.30, 2.55, .68), (2.35, 2.55, -.42), (2.35, 3.45, -.42), (.30, 3.45, .68)], [(0, 1, 2, 3)], S0.STONE(1), None, smooth=False)
    LS_ = [_lady(.058, hat=i % 1 == 0, n=36, name="tr%d" % i) for i in range(12)]
    TG = [_tag(None, .46, False, False) for _ in LS_]
    SP = [S0.Splash(60, (.62, .74, .60), .1, 20 + i, .022) for i in range(3)]
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.9,) * 3
    NB = S0.number("26", .52, None, (1.35, 5.4, 2.05))
    keylight(1.05, (0, 3.2, 1.0))
    per = .42

    def pos(d):
        """Along the queue: d = distance walked; the quay, the slipway, the water."""
        x = -4.2 + d
        if x < .30:
            return x, .68
        q = x - .30
        return .30 + q * .88, .68 - .47 * q

    def anim(t, lt, u):
        oc.set(t, .10)
        for i, (e, (E, g)) in enumerate(zip(LS_, TG)):
            d = (i * .62 + lt * .62 / per * .55) % (12 * .62)
            s = np.linspace(0, .95, 36)
            P_ = []
            for a in s:
                x, z_ = pos(d - float(a) + .2)
                P_.append((x, 3.0 + .06 * math.sin(9 * float(a) - 8 * t + i), z_ + .06 + .22 * max(0, 1 - float(a) / .22) ** 1.4))
            e.put(np.array(P_), t, look=(.3, .1), wide=.3, yaw=.6, blink=(lt - .3 * i) % 2.3)
            p = P_[13]
            E.location, E.rotation_euler = (p[0], p[1], p[2] + .13), (0, -.25, 0)
            g.scale = (.040 if (t * 1.3 + i * .37) % 1 < .5 else .008,) * 3
        cyc = .62 / (.62 / per * .55)
        for i, sp in enumerate(SP):
            c = math.floor(lt / cyc) - i
            sp.set(lt, c * cyc, (1.62, 3.0, oc.at(1.6, 3.0) + .02), .45) if c >= 0 else sp.set(0, 1, (0, 0, -9), .1)
        k = ease(seg(u, .30, .42))
        NB.scale = (k + .001,) * 3
        NB.rotation_euler.z = .08 * math.sin(2 * t)
        z.location = (-1.95, 3.85, .68)
        zi(T, t, z, (.46, -.32, 1.18, .3, .3), (-.24, -.36, 1.02, -.2, .2), ease(seg(u, .08, .2)), yaw=.30, brows=.6, blink=lt - .8)
        bu(T, t, lt, b, -.62, 3.95, .30, z=.68, look=(.4, -.5), wide=.7, brow=.7, tilt=.06 * math.sin(4 * t), nod=.10 + .06 * math.sin(2 * PI * lt / cyc), arms=(.8, 1.3 + .2 * math.sin(2 * PI * lt / cyc)), blink=lt - 1.2)
        dolly(u, (.95, -.85, 1.55), (-.10, -.75, 1.95), (-.10, 4, 1.15), (-.05, 4, 1.22), 21, (.06, -.05))
        return {}
    return anim


def s_heart(S, T):
    """Burghi opens the door in his chest: inside a heart of iron with rivets beats like a drum; he holds on to a chair; the heart jumps out on a spring and back; Ziad holds the letter and does not say a word."""
    P.air("tri41", .75, (0, 3, 1.1))
    U.planks(-2, 6, 6., 0)
    hb(mat("e_hrw", (.40, .24, .080), .9, bump=.3, bscale=8), None, (0, 4.7, 2.), (6, .08, 2.))
    for i in range(12):
        hb(mat("e_hrs", (.46, .30, .11), .9), None, (-3.8 + .7 * i, 4.61, 2.), (.12, .02, 2.), bevel=.002)
    CK = K.empty("clk", (1.55, 4.55, 2.15))
    cyl(S0.CREAM(), CK, (0, 0, 0), .30, .05, (PI / 2, 0, 0), 60)
    ring(S0.WALN(1), CK, (0, -.02, 0), .30, .04, (PI / 2, 0, 0))
    HD_ = [K.empty("chd", (0, -.05, 0), CK) for _ in range(2)]
    hb(S0.INK(), HD_[0], (0, 0, .10), (.012, .006, .11), bevel=.002)
    hb(S0.INK(), HD_[1], (0, 0, .07), (.016, .006, .075), bevel=.002)
    b, z, e = S0.burghi(), S0.ziad(), _lady(.085)
    b.scale = (1.18,) * 3
    BX = K.empty("hbx", (0, -.235, .60), b)
    cyl(mat("e_hol", (.030, .022, .012), .9), BX, (0, -.005, 0), .150, .02, (PI / 2, 0, 0), 60)
    ring(O.BRASS(), BX, (0, -.022, 0), .155, .018, (PI / 2, 0, 0))
    DR = K.empty("hdr", (-.155, -.03, 0), BX)
    cyl(K.pbr("e_hdr", (.045, .30, .28), .4, coat=.7), DR, (.155, -.005, 0), .150, .020, (PI / 2, 0, 0), 60)
    ball(O.BRASS(), DR, (.27, -.03, 0), .018)
    im = mat("e_irn", (.22, .17, .11), .45, metal=.75, bump=.6, bscale=40)
    HT = K.empty("hrt", (0, 0, 0), BX)
    c = [(16 * math.sin(a) ** 3, 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) for a in np.linspace(0, 2 * PI, 60, endpoint=False)]
    v, f = [], []
    LY = [(.0, 1.), (.35, .97), (.7, .80), (.92, .50), (1., .02)]
    for y_, s_ in LY:
        v += [(.0066 * x * s_, -.052 * y_, .0066 * (z_ + 2) * s_) for x, z_ in c]
    for j in range(len(LY) - 1):
        f += [(j * 60 + i, j * 60 + (i + 1) % 60, (j + 1) * 60 + (i + 1) % 60, (j + 1) * 60 + i) for i in range(60)]
    K.mesh("hrm", v, f, im, HT)
    for i in range(0, 60, 6):
        ball(O.BRASS(), HT, (.0066 * c[i][0] * .86, -.036, .0066 * (c[i][1] + 2) * .86), .008)
    SG = K.tube("spg", [(0, 0, 0)] * 50, .007, mat("e_chn", (.42, .36, .20), .3, metal=.9), BX)
    LE = K.empty("let", (0, 0, 0))
    hb(S0.PAPER(0), LE, (0, 0, 0), (.17, .008, .115), bevel=.004)
    K.mesh("lef", [(-.17, -.012, .115), (.17, -.012, .115), (0, -.014, -.01)], [(0, 2, 1)], S0.PAPER(1), LE, smooth=False)
    ball(TOM(), LE, (0, -.016, -.005), (.026, .006, .026))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .30))
        DR.rotation_euler.z = -2.25 * k
        bt = max(0, math.sin(2 * PI * 1.9 * t)) ** 3
        out = math.sin(PI * seg(u, .55, .74)) * .42 + .05 * bt
        HT.location = (0, -.03 - out, 0)
        HT.scale = (1 + .20 * bt,) * 3
        A.pts(SG, [(.035 * math.cos(1.1 * j), .0 - (out + .02) * j / 49, .035 * math.sin(1.1 * j)) for j in range(50)])
        SG.hide_render = out < .08
        bu(T, t, lt, b, -.42, 2.75, .22, z=.01 * bt, look=(.6, .15), wide=.9 + .3 * bt, brow=1.0, tilt=.04 * math.sin(2 * t), arms=(1.25, .75), blink=lt - 1.2)
        HD_[0].rotation_euler.y, HD_[1].rotation_euler.y = 3.0 * t, .25 * t
        z.location = (1.35, 3.05, 0)
        zi(T, t, z, (.24, -.36, 1.02, .1, .2), (-.12, -.46, 1.26, -.1, .3), 1, yaw=-.40, brows=.3, tilt=.05, blink=lt - .8)
        LE.location, LE.rotation_euler = (1.18, 2.52, 1.30), (.1, .06 * math.sin(2 * t), -.25)
        e.put(S0.even([(-1.75, 2.8, 1.10 + .02 * math.sin(3 * t)), (-1.78, 2.95, .82), (-1.9, 3.1, .4), (-1.6, 3.1, .10), (-1.1, 3.3, .09), (-1.5, 3.5, .09), (-2.1, 3.3, .09)]), t, look=(.7, .1), wide=.8, yaw=.6, blink=lt - 1.6, brow=.9)
        dolly(u, (.45, -.60, 1.20), (-.20, -.10, 1.22), (.10, 3.1, 1.08), (.05, 3.0, 1.05), 24, (.05, -.05))
        return {}
    return anim


def s_five(S, T):
    """Over the turning Earth: the satellite opens its ears; from the golden spot in the ocean five letters fly up, one after another, and stamp five lights on the globe."""
    P.air("nit41", .95, (0, 6, 0))
    O.stars(800, 6, 70., 1.5)
    E = G.earth((.35, 6.3, -.55), 2.0)
    E = E[0] if isinstance(E, (tuple, list)) else E
    G.aim(E, -48, 30)
    PT = [(-62, 26), (-56, 24.5), (-67, 28), (-59, 29.5), (-51, 27)]
    PN = [ball(glow("e_pin", (1, .58, .14), 3.2), None, (0, 0, -20), .05) for _ in PT]
    RG = [ring(glow("e_sig", (1, .60, .18), 1.7), None, (0, 0, -20), 1., .05) for _ in PT]
    PL = [K.empty("let", (0, 0, 0)) for _ in PT]
    for L_ in PL:
        hb(S0.PAPER(0), L_, (0, 0, 0), (.15, .008, .10), bevel=.004)
        K.mesh("lef", [(-.15, -.012, .10), (.15, -.012, .10), (0, -.014, -.01)], [(0, 2, 1)], S0.PAPER(1), L_, smooth=False)
        ball(TOM(), L_, (0, -.016, -.005), (.024, .006, .024))
    WG = W.Dots(700, (.80, .50, .045), .5, "e_wgg")
    q = np.random.default_rng(3).random((700, 4))
    SA, SW = U.satellite((0, 0, 0), .52)
    BXX = K.empty("mbx", (0, -.45, .10), SA)
    hb(TOM(), BXX, (0, 0, 0), (.34, .10, .26), bevel=.08)
    hb(S0.INK(), BXX, (0, -.105, .10), (.20, .006, .025), bevel=.004)
    for s in (-1, 1):
        ball(S0.CREAM(), BXX, (s * .12, -.10, .30), .10)
        ball(S0.INK(), BXX, (s * .11, -.185, .29), .045)
    N5 = S0.number("5", .62, None, (-1.75, 5.2, 2.05))
    keylight(1.1, (0, 4.6, .8))

    def anim(t, lt, u):
        G.aim(E, lerp(-52, -44, u), 30)
        bpy.context.view_layer.update()
        M_ = E.matrix_world
        lo, la = -58 + 26 * (q[:, 0] - .5), 27 + 13 * (q[:, 1] - .5) * np.sqrt(np.clip(1 - (2 * q[:, 0] - 1) ** 2, 0, 1))
        WG.set(np.array([tuple(M_ @ (Vector(G.unit(float(a), float(c))) * 1.004)) for a, c in zip(lo, la)]), .010 + .014 * q[:, 2])
        sp = Vector((1.62 + .06 * math.sin(t), 4.4, 2.02 + .05 * math.sin(1.3 * t)))
        SA.location, SA.rotation_euler = sp, (.15, .12 * math.sin(.8 * t), .35)
        for i, (a, c) in enumerate(PT):
            p = M_ @ (Vector(G.unit(a, c)) * 1.02)
            t0 = .10 + .13 * i
            on = seg(u, t0, t0 + .02)
            f = ease(seg(u, t0, t0 + .20))
            PN[i].location = p
            PN[i].scale = (max(.0005, on) * .050 * (1 + .25 * math.sin(7 * t + i)),) * 3
            rq = (1.1 * t + .2 * i) % 1
            RG[i].location = p
            RG[i].scale = ((.03 + .20 * rq) * on + .0005,) * 3
            RG[i].rotation_euler = (p - E.location).to_track_quat("Z", "Y").to_euler()
            en = sp + Vector((-.02, -.42, .12))
            m = p.lerp(en, f) + Vector((-.55 * math.sin(PI * f), -.5 * math.sin(PI * f), .35 * math.sin(PI * f)))
            PL[i].location = m
            sc = min(1, 6 * f) * (1 - seg(f, .93, 1.0)) if 0 < f < 1 else 0
            PL[i].scale = (1.15 * sc + .0005,) * 3
            PL[i].rotation_euler = (.2, .35 * math.sin(6 * f + i), .3 * math.sin(4 * f))
        k = ease(seg(u, .74, .84))
        N5.scale = (k + .001,) * 3
        N5.rotation_euler.z = .10 * math.sin(2 * t)
        dolly(u, (-.95, .9, .95), (.45, 1.2, 1.35), (.05, 5, .72), (.10, 5, .85), 24, (-.06, .06))
        return {}
    return anim


def s_arrived(S, T):
    """Golden weed in the evening light: corks and aerials shoot out of the sea like champagne; Burghi on a raft of weed dances with a spy in each claw; the lady jumps through a ring of light."""
    P.air("mud41", 1.05, (0, 4, 1))
    oc = U.Ocean(U.GLASSW(2), foam=0)
    r = random.Random(3)
    WP = []
    for i in range(150):
        x, y = r.uniform(-11, 11), 3.0 + 22 * r.random() ** 1.5
        s = r.uniform(.16, .5)
        WP.append((ball(mat("e_wd%d" % (i % 3), ((.66, .42, .050), (.50, .34, .040), (.78, .54, .09))[i % 3], .6, coat=.4, sss=.1), None, (x, y, 0), (s, s * .3, .035), (0, r.uniform(-.2, .2), r.uniform(0, 3))), x, y))
    TG = [_tag(None, 1.5) for _ in range(5)]
    SP = [S0.Splash(70, (.70, .60, .40), .1, 30 + i, .026) for i in range(5)]
    b, z, e = S0.burghi(), S0.ziad(), _lady(.095)
    RF = K.empty("rft", (0, 0, 0))
    for i in range(60):
        a, d = r.uniform(0, 6.28), r.random() ** .55
        ball(mat("e_wd%d" % (i % 3), ((.66, .42, .050), (.50, .34, .040), (.78, .54, .09))[i % 3], .6, coat=.4, sss=.1), RF, (1.1 * d * math.cos(a), .62 * d * math.sin(a), .10 * (1 - d)), (r.uniform(.14, .26), .05, .018), (r.uniform(-.3, .3), r.uniform(-.4, .3), a))
    HO = ring(glow("e_hoo", (1, .62, .20), 1.5), None, (0, 0, 0), .62, .032, (PI / 2, 0, PI / 2 - .5))
    keylight(1.1, (0, 3.6, 1.2))

    def anim(t, lt, u):
        oc.set(1.1 * t, .16)
        for o, x, y in WP:
            o.location = (x + .12 * math.sin(.7 * t + y), y, oc.at(x, y) + .03)
        oc.ride(RF, -.40, 3.2, .1, .6, .03)
        h = RF.location.z
        jp = abs(math.sin(5.2 * t))
        bu(T, t, lt, b, -.40, 3.15, .55 * math.sin(2.6 * t), z=h + .06 + .20 * jp, look=(.3 * math.sin(2 * t), .2), wide=1., brow=1.1, tilt=.18 * math.sin(5.2 * t), arms=(1.6, 1.6), blink=lt - 1.3)
        for i, (E, g) in enumerate(TG):
            x, y = (-1.9, 1.05, -1.25, 1.9, .35)[i], (4.2, 4.6, 5.4, 3.9, 6.)[i]
            q = lt - .25 - .28 * i
            w = oc.at(x, y)
            if q > 0:
                b_ = max(-.1, 3.9 * q - 3.6 * q * q) if q < 1.1 else .18 + .22 * abs(math.sin(5.2 * t + i))
                E.location = (x, y, w + b_)
                E.rotation_euler = (0, 9 * q if q < .70 else .35 * math.sin(5.2 * t + i), 0)
            else:
                E.location = (x, y, -4)
            g.scale = (.030,) * 3
            SP[i].set(q, 0, (x, y, w), .55)
        a = 2 * PI * (.42 * lt - .10)
        HO.location = (1.18, 3.35, 1.32 + h)
        s = np.linspace(0, 1.55, 90)
        th = a - s * 1.45
        X_ = np.stack([1.18 - .95 * np.cos(th), 3.35 + .25 * np.cos(th), h - .05 + 1.42 * np.sin(th)], 1)
        e.put(X_, t, look=(.2, .1), wide=.6, yaw=.5 * math.sin(a), tilt=.8 * math.cos(a), blink=lt - .9, smile=1.7)
        z.location = (-1.95, 3.7, h - .10)
        cl = .07 * abs(math.sin(5.2 * t))
        zi(T, t, z, (.10 + cl, -.40, 1.36, .1, .4), (-.10 - cl, -.40, 1.36, -.1, .4), 1, yaw=.45, brows=1., tilt=.08 * math.sin(5.2 * t), blink=lt - .8)
        dolly(u, (-.60, -.80, 1.05), (.45, -.60, 1.55), (.0, 3.5, 1.05), (.05, 3.5, 1.12), 21, (-.06, .06))
        return {}
    return anim


def s_hundred(S, T):
    """The museum again: Ziad hangs a new frame beside the old portrait of Schmidt: in it, the satellite tag with its hat; under it 2022; Schmidt in the picture takes off his cap to the tag."""
    P.air("rom41", .70, (0, 3, 1.2))
    U.planks(-2, 6, 6., 0)
    hb(mat("e_mus", (.115, .21, .080), .9, bump=.3, bscale=8), None, (0, 4.7, 2.), (6, .08, 2.))
    hb(S0.WALN(1), None, (0, 4.6, .45), (6, .03, .45))
    hb(GOLD(), None, (0, 4.58, .93), (6, .03, .025))
    F1, F2 = K.empty("fr1", (-.95, 4.50, 1.78)), K.empty("fr2", (.72, 4.50, 1.78))
    for E in (F1, F2):
        for a in ((.60, .07, .07, 0, .70), (.60, .07, .07, 0, -.70), (.07, .07, .70, -.55, 0), (.07, .07, .70, .55, 0)):
            hb(GOLD(), E, (a[3], 0, a[4]), a[:3], bevel=.02)
        hb(mat("e_pbk", (.27, .15, .050), .9, bump=.4, bscale=5), E, (0, .03, 0), (.52, .02, .66))
        K.light("AREA", (E.location.x, 3.3, 3.1), 26, (1, .78, .46), .4, tuple(E.location)).visible_glossy = False
    f = Z.folk("captain", (-.95, 4.42, 1.02), 0, .92)
    S0.specs(f)
    TG, g = _tag(F2, 1.55)
    TG.location = (0, -.10, -.18)
    N_ = S0.number("2022", .30, None, (.78, 4.42, 2.68), GOLD())
    b, z, e = S0.burghi(), S0.ziad(), _lady(.085)
    LD = K.empty("ldr", (1.62, 3.55, 0))
    keylight(.9, (0, 3.4, 1.2))
    del LD

    def anim(t, lt, u):
        k = ease(seg(u, .0, .16))
        sw = .16 * math.sin(7 * max(0, lt - .9)) * math.exp(-1.6 * max(0, lt - .9)) * (u > .15)
        F2.location.z = lerp(2.9, 1.78, k)
        F2.rotation_euler.y = sw
        n = ease(seg(u, .22, .32))
        N_.scale = (n + .001,) * 3
        hi = ease(seg(u, .52, .66))
        f.pose(t, look=(.8 * hi, 0), yaw=.45 * hi, brow=.5 + .4 * hi, wide=.2 + .3 * hi, nod=.12 * math.sin(PI * seg(u, .66, .84)), a=(.30, -.30, .72), b=(lerp(-.30, -.42, hi), lerp(-.34, -.26, hi), lerp(.72, 1.46, hi)), blink=lt - 1.0)
        TG.rotation_euler = (0, .10 * math.sin(2 * t), -.45 * hi)
        g.scale = (.030 if (t * 1.3) % 1 < .5 else .006,) * 3
        z.location = (1.72, 3.3, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.46, .06, 1.62, -.3, .6), 1, yaw=-.35, pitch=-.06, brows=.6, blink=lt - .8)
        bu(T, t, lt, b, -1.70, 2.85, .70, z=0, look=(.6, .5), wide=.6, brow=1., tilt=.08 * math.sin(2 * t), arms=(1.0, 1.1), blink=lt - 1.2)
        e.put(S0.even([(.18, 2.55, 1.05 + .02 * math.sin(3 * t)), (.15, 2.7, .78), (.02, 2.9, .4), (.35, 2.9, .10), (.75, 2.7, .09), (.35, 2.45, .09), (-.15, 2.6, .09)]), t, look=(-.1, .8), wide=.4, yaw=2.75 if False else .25, nod=-.25, blink=lt - 1.5, brow=.9, smile=1.4)
        dolly(u, (.65, -.75, 1.35), (-.25, -.30, 1.60), (-.05, 3.8, 1.30), (-.05, 3.9, 1.42), 23, (.05, -.05))
        return {}
    return anim
