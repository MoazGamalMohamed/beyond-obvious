"""FILM 44, scene 15: a new passenger, and the bill.

Lines: 0 Z and in the year two thousand and twenty-two... a new passenger came! | 1 B from Tonga?! and where is that, Ziad? | 2 Z a volcano under the sea! and they heard him in Alaska... ten thousand kilometres away! | 3 B farther than my first passenger?! don't tell him, please! | 4 Z and this time the satellites saw him... circling the Earth! | 5 B so the air still carries messages! | 6 Z the loudest sound in history became a whisper... and the smallest spider began a life! | 7 B and the bill?! a hundred and forty thousand kilometres! who pays the bill?! | 8 Z follow us; in the next film, a ship of ice... that refused to melt!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "University of Alaska"), (4, 4, "NOAA and NASA study")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_new)), dict(t0=w(1) - .3, f=live(s_where)), dict(t0=w(2) - .3, f=live(s_alaska)), dict(t0=w(3) - .3, f=live(s_secret)),
            dict(t0=w(4) - .3, f=live(s_sats)), dict(t0=w(5) - .3, f=live(s_letters)), dict(t0=w(6) - .3, f=live(s_whisper)), dict(t0=w(7) - .3, f=live(s_bill)),
            dict(t0=w(8) - .3, f=live(s_next))]


class Spider:
    """The one survivor: a ball with a mustard spot, eight thin legs with little socks, two big and two small eyes; about .8 wide, .5 high, front to -y.
    put(t, loc, yaw, look, wide, blink, brow, step, wave, s)"""

    def __init__(self, scarf=True):
        E = self.E = K.empty("spd", (0, 0, 0))
        m = K.pbr("t_spb", (.115, .060, .030), .7, bump=.8, bscale=30)
        ball(m, E, (0, .13, .27), (.17, .19, .16))
        ball(MUST(), E, (0, .10, .415), (.055, .075, .018))
        ball(m, E, (0, -.08, .25), (.135, .12, .12))
        self.y = Eyes(E, (0, -.185, .275), .56)
        for q in (-1, 1):
            ball(INK(), E, (q * .115, -.165, .325), .019)
        if scarf:
            ring(S0.TOM(), E, (0, .02, .22), .125, .030, (PI / 2 - .3, 0, 0))
        self.L = [(K.tube("spl", [(0, 0, 0)] * 4, .014, m, E), ball(CREAM(), E, (0, 0, 0), (.022, .030, .020)), q, i) for q in (-1, 1) for i in range(4)]

    def put(self, t, loc=(0, 3, 0), yaw=0., look=(0, 0), wide=1., blink=9., brow=.3, step=0., wave=0., s=1., hang=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, yaw), (s,) * 3
        self.y.put(look=look, wide=wide, blink=blink, brow=brow)
        for o, sk, q, i in self.L:
            a = (-.95 + .62 * i)
            k = math.sin(step + PI * ((i + (q > 0)) % 2))
            R_ = .40
            f = Vector((q * R_ * math.cos(a), R_ * math.sin(a) * 1.05 + .06 * k, .06 * max(0, math.cos(step + PI * ((i + (q > 0)) % 2))) * (step != 0)))
            if i == 0 and q > 0 and wave > 0:
                f = f.lerp(Vector((.34, -.22, .56 + .06 * math.sin(11 * t))), wave)
            f = f.lerp(Vector((q * (.16 + .04 * i), -.12 + .10 * i, .02 + .05 * math.sin(3 * t + i))), hang)
            kn = Vector((q * .26 * math.cos(a), .24 * math.sin(a), .43 + .03 * k))
            A.pts(o, [(q * .09, .02 + .10 * math.sin(a), .25), tuple(kn), tuple(kn.lerp(f, .55) + Vector((q * .03, 0, 0))), tuple(f)])
            sk.location = f + Vector((0, 0, .01))


def _tonga(name="tng", kit=True):
    """The new passenger: a sound out of the deep: sea-green jelly, diving glasses pushed up, a snorkel."""
    m = Boom(name, case=kit)
    g = K.pbr("t_tng", (.045, .30, .19), .14, coat=1., sss=.25, col2=(.10, .46, .24), cscale=1.2, bump=.05)
    m.mt = g
    for o in [m.o] + list(m.A):
        o.data.materials[0] = g
    H_ = K.empty(name + "h", (0, -.30, 1.42), m.E)
    H_.rotation_euler = (-.85, 0, 0)
    ring(S0.TOM(), H_, (0, 0, 0), .24, .035, (PI / 2, 0, 0)).scale = (1.35, .8, 1)
    gl = ball(K.pbr("t_dgl", (.60, .72, .46), .04, coat=1., alpha=.45), H_, (0, 0, 0), (.31, .02, .18))
    gl.visible_shadow = False
    K.tube(name + "s", [(.62, -.42, .70), (.74, -.35, .95), (.74, -.20, 1.45), (.72, -.18, 1.75)], .036, S0.TOM(), m.E)
    ball(MUST(), m.E, (.72, -.18, 1.76), .055)
    return m


TONGA = (-3.06, -.36)
ALASKA = (-2.62, 1.12)


def s_new(S, T):
    """At the taxi stand on a buoy: bell, sign; the water swells to a dome, bursts: up shoots the new passenger, sea-green, snorkel, diving glasses, throws a starfish off his head and raises his arm: taxi! Burghi's cap flies up."""
    P.air("morn44", 1.2)
    sea = Sea()
    c = clouds(8, 95)
    TP = Trip(T, boom=False)
    m = _tonga()
    r = random.Random(2)
    wm = K.pbr("t_drp", (.62, .72, .50), .04, coat=1., alpha=.75)
    DR = [(ball(wm, None, (0, 0, -9), r.uniform(.02, .055)), r.uniform(0, 2 * PI), r.uniform(.6, 2.2), r.uniform(2.2, 4.4)) for _ in range(120)]
    SF = K.empty("stf", (0, 0, 0))
    for i in range(5):
        a = i * 2 * PI / 5
        K.tube("stf", [(0, 0, 0), (.10 * math.cos(a), .10 * math.sin(a), .01), (.19 * math.cos(a), .19 * math.sin(a), .03)], .045, S0.TOM(), SF, [1, .8, .25])
    cyl(MUST(), None, (-1.95, 3.9, -.02), .36, .26, n=50)
    cyl(O.WOOD(1), None, (-1.95, 3.9, .75), .03, 1.4)
    ball(O.BRASS(), None, (-1.95, 3.9, 1.50), .10)
    keylight(1.25, (0, 2.9, 1.3))

    def anim(t, lt, u):
        c(t)
        k = seg(u, .28, .40)
        d = max(0, (u - .30) * lt / max(u, 1e-6))
        x, y = 1.05, 3.8
        sw = .75 * seg(u, .05, .30) * (1 - k)
        sea.put(t, [(x, y, 0, sw, .75)] + [(x, y, 2.4 * d - i * .5, .12 * math.exp(-.9 * d), .16) for i in range(3) if d > 0 and 2.4 * d - i * .5 > 0])
        z_ = lerp(-1.9, .12, k) + .55 * math.sin(PI * min(1, d / .8)) * (d > 0)
        m.put(t, (x, y, z_), .98, -.10, look=(-.7, .1), wide=1.05, blink=lt - 2., brow=.7, jaw=.35 * abs(math.sin(8 * t)) * (d > 0), amp=1.1, arms=(1.35 + .15 * math.sin(9 * t), .4))
        for o, a, v, w in DR:
            q = Vector((x + v * d * math.cos(a), y + v * d * math.sin(a) * .8, .3 + w * d - 3.4 * d * d))
            o.location = q if 0 < d and q.z > -.2 else (0, 0, -9)
        if d <= .7:
            SF.location, SF.rotation_euler = (x - .05, y - .15, z_ + 1.60), (.2, .1, 0)
        else:
            e = d - .7
            SF.location = (x - .05 - 1.0 * e, y - .15 - .5 * e, z_ + 1.60 + 1.9 * e - 2.6 * e * e)
            SF.rotation_euler = (6 * e, 5 * e, 0)
        g = (.3 * math.exp(-4 * d) * abs(math.sin(9 * d))) if d > 0 else 0
        TP.put(t, lt, (-.72, 3.0, .30 + g), .30, flap=.1, spin=2., km=0, puff=False, speed=0, b=dict(look=(.7, .1), wide=lerp(1., 1.4, k), brow=.6 + .5 * k, tilt=-.05, arms=(1.3 + .9 * k, 1.3 + .9 * k)),
               zl=(.42, -.30, 1.25, .2, .4), zk=dict(yaw=.5, brows=.9))
        dolly(u, (-.55, -1.45, 1.35), (.30, -1.25, 1.55), (.05, 3.3, 1.02), (.10, 3.3, 1.08), 25, (-.05, .05))
        return {}
    return anim


def s_where(S, T):
    """Burghi with a globe as big as himself: spins it faster and faster, his head turns along, glasses on his nose, sees only sea, sea, sea; he unfolds a map: blue-green all over; Ziad puts a tiny red pin on it with the tip of his finger."""
    P.air("sun44", 1.15)
    hb(O.WOOD(1), None, (0, 4.0, -.02), (4.2, 1.6, .06), bevel=.03)
    ea = Earth(.72, (.42, 3.55, 1.18))
    ring(O.BRASS(), None, (.42, 3.55, 1.18), .82, .028, (PI / 2, .4, 0))
    cyl(O.BRASS(), None, (.42, 3.55, .22), .04, .36)
    cyl(O.WOOD(2), None, (.42, 3.55, .06), .34, .06, n=50)
    PN = K.empty("pin", ea.on(TONGA[0], TONGA[1], .0), ea.E)
    PN.rotation_euler = Vector(ea.on(*TONGA)).to_track_quat("Z", "Y").to_euler()
    K.prim("cone", "pin", INK(), PN, loc=(0, 0, .05), rot=(PI, 0, 0), radius1=.010, radius2=.001, depth=.10, vertices=10)
    ball(S0.TOM(), PN, (0, 0, .12), .038)
    b, z = T0.burghi(), T0.ziad()
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .17, .020, (PI / 2, 0, 0))
    g = cyl(K.pbr("t_gls", (.80, .82, .62), .02, coat=1., alpha=.04), MG, (0, 0, 0), .165, .008, (PI / 2, 0, 0))
    g.visible_shadow = False
    cyl(O.WOOD(1), MG, (0, 0, -.29), .020, .25)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = seg(u, .55, .72)
        ang = 2.95 - 14 * (1 - ease(seg(u, .0, .66)))
        ea.E.rotation_euler = (.30, 0, ang + .10)
        w = math.sin(9 * t) * (1 - k)
        bu(T, t, lt, b, -.85 + .10 * w, 2.85, .55, z=.04, look=(.6 + .3 * w, .0), wide=1.25, brow=lerp(.2, 1., k), tilt=.14 * w, arms=(1.25, 1.75 + .1 * w), blink=lt - 1.)
        MG.location, MG.rotation_euler = (-.32 + .06 * w, 2.45, 1.28), (0, .3 + .2 * w, .3)
        PN.scale = (max(.001, ease(k) * (1 + .5 * math.sin(PI * k))),) * 3
        z.location = (1.62, 3.35, .04)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.26, -.62, ease(seg(u, .40, .55))), lerp(-.3, -.42, ease(seg(u, .40, .55))), 1.10, -.1, .5), 1, yaw=-.5, brows=.8, blink=lt - .8)
        dolly(u, (.45, -1.15, 1.45), (-.25, -.95, 1.45), (.18, 3.3, 1.08), (.28, 3.3, 1.12), 26, (.05, -.05))
        return {}
    return anim


def s_alaska(S, T):
    """Down at the sea bed the new one's home: a flat wide mountain under water breathes out a column of bubbles, the camera rides up with it through the surface; far in the north a hut of logs in the snow: a bear in a scarf puts a paw to its ear, the tea cups dance, lumps of snow slide off the roof."""
    P.air("grey44", 1.2)
    sm = K.pbr("t_snw", (.84, .82, .66), .7, bump=.4, bscale=6, sss=.25)
    n, q_ = 90, 50
    a, d = np.meshgrid(np.linspace(-9, 9, n), np.linspace(.6, 24, q_))
    hh = np.clip((d - 5.5) / 6, 0, 1) * (1.3 + 1.1 * np.sin(.6 * a + 1) + .5 * np.sin(1.3 * a + .5 * d)) + .04 * np.sin(2 * a + d)
    K.mesh("snw", np.stack([a, d, hh], -1).reshape(-1, 3), OK.grid(n, q_), sm, None)
    for i in range(6):
        hb(O.WOOD(i % 2 + 1), None, (.95, 4.55, .12 + .20 * i), (.98, .70, .10), bevel=.08)
    for q in (-1, 1):
        hb(sm, None, (.95 + q * .52, 4.45, 1.62), (.72, .92, .08), (0, q * .62, 0), .05)
    hb(INK(), None, (.95, 3.84, .56), (.24, .02, .52), bevel=.02)
    hb(glow("t_win", (1, .66, .26), 1.5), None, (.40, 3.835, .82), (.15, .02, .15), bevel=.01)
    r = random.Random(4)
    tg = K.pbr("t_fir4", (.045, .13, .070), .8)
    for x, y, s in ((-2.6, 5.6, 1.2), (-1.7, 6.6, 1.5), (2.75, 5.8, 1.4), (-3.4, 7.2, 1.7), (3.7, 7.0, 1.6)):
        cyl(O.WOOD(1), None, (x, y, .2 * s), .06 * s, .5 * s)
        for k in range(4):
            K.prim("cone", "fir", tg, None, loc=(x, y, s * (.55 + .28 * k)), radius1=s * (.44 - .09 * k), radius2=.03, depth=s * .42, vertices=16)
            K.prim("cone", "fir", sm, None, loc=(x, y, s * (.64 + .28 * k)), radius1=s * (.30 - .06 * k), radius2=.02, depth=s * .28, vertices=16)
    BE = K.empty("ber", (-.55, 3.25, 0))
    bm = K.pbr("t_ber", (.17, .085, .035), .95, bump=1.2, bscale=24)
    ball(bm, BE, (0, 0, .48), (.42, .34, .50))
    HE = K.empty("beh", (0, -.05, 1.08), BE)
    ball(bm, HE, (0, 0, 0), (.30, .27, .27))
    ball(K.pbr("t_be2", (.44, .29, .14), .9), HE, (0, -.23, -.07), (.13, .13, .10))
    ball(INK(), HE, (0, -.35, -.03), (.045, .03, .032))
    ey = Eyes(HE, (0, -.235, .09), .95)
    ER = [ball(bm, HE, (q * .22, .02, .22), (.09, .06, .09)) for q in (-1, 1)]
    ring(S0.TOM(), BE, (0, -.02, .86), .27, .065, (.12, 0, 0))
    hb(S0.TOM(), BE, (.15, -.33, .66), (.06, .02, .18), (0, -.1, 0), .02)
    PA = [K.tube("pw", [(0, 0, 0)] * 4, .095, bm, BE, [1, 1, 1, 1.15]) for _ in range(2)]
    for q in (-1, 1):
        ball(bm, BE, (q * .20, -.16, .08), (.15, .22, .10))
    hb(O.WOOD(2), None, (-1.55, 3.0, .38), (.34, .28, .025), bevel=.01)
    hb(O.WOOD(1), None, (-1.55, 3.0, .17), (.05, .05, .19), bevel=.01)
    CP = []
    for i in range(3):
        CP.append(V.lathe("cup", [(.045, 0), (.07, .05), (.075, .11), (.068, .11), (.06, .04), (0, .02)], (S0.TOM(), MUST(), PETR())[i], None, n=30))
    LU = [ball(sm, None, (0, 0, 0), r.uniform(.08, .15)) for _ in range(7)]
    WV = [ring(K.pbr("t_wvr", (.62, .56, .34), .8, alpha=.5, emit=(.9, .7, .3), es=.15), None, (0, 0, -9), 1, .014, (PI / 2, 0, 0)) for _ in range(4)]
    FL = [(ball(sm, None, (0, 0, 0), .016), r.uniform(-3.5, 3.5), r.uniform(1.5, 7), r.random(), r.uniform(0, 6)) for _ in range(110)]
    keylight(1.15, (0, 2.9, 1.2))

    def anim(t, lt, u):
        k = seg(u, .28, .38)
        sh = k * math.exp(-1.2 * max(0, u - .38) * lt / max(u, 1e-6)) + .25 * k
        for i, o in enumerate(WV):
            f = (.55 * t + i / 4) % 1
            s = .3 + 4.4 * f
            o.location = (-4.6, 7.5, 2.4) if u > .18 else (0, 0, -9)
            o.scale = (s, s, s)
        HE.rotation_euler = (0, -.18 * k + .02 * math.sin(28 * t) * sh, -.30 * k)
        ey.put(look=(-.6 * k, .3 * k), wide=lerp(.55, 1.2, k), blink=lt - .8, brow=lerp(.2, 1., k))
        A.pts(PA[0], [(-.36, -.05, .74), (-.50, -.20, lerp(.55, .86, k)), (-.44, -.26, lerp(.42, 1.05, k)), (-.33, -.22, lerp(.34, 1.16, k))])
        A.pts(PA[1], [(.36, -.05, .74), (.48, -.22, .56), (.40, -.34, .46), (.30, -.40, .44)])
        ER[0].scale = (.09 * (1 + .3 * k), .06, .09 * (1 + .3 * k))
        for i, o in enumerate(CP):
            j = abs(math.sin(17 * t + 2 * i)) * sh
            o.location = (-1.72 + .17 * i, 2.98, .41 + .12 * j)
            o.rotation_euler = (0, .4 * math.sin(15 * t + i) * sh, 0)
        for i, o in enumerate(LU):
            d = max(0, (u - .40 - .05 * i) * lt / max(u, 1e-6))
            q = (-1) ** i
            x = .95 + q * (.55 + .06 * i)
            zz = 1.80 - .05 * i
            if d > 0:
                x += q * 1.1 * min(d, .6)
                zz = max(.06, zz - .45 * d - 1.8 * d * d)
            o.location = (x, 3.75, zz)
        for o, x, y, p, w in FL:
            f = (.13 * t + p) % 1
            o.location = (x + .3 * math.sin(1.6 * t + w), y, 3.4 - 3.5 * f)
        dolly(u, (.55, -1.35, 1.25), (-.35, -.85, 1.35), (-.10, 3.6, .92), (-.25, 3.5, .90), 25, (.05, -.04))
        return {}
    return anim


def s_secret(S, T):
    """Burghi whispers behind his claw to us; behind him, half hidden behind the taxi, the first passenger, now small and thin as breath, with his suitcase, has heard everything: eyes like plates, the case falls; Burghi quickly throws a sheet over the new one: a table! nothing else!"""
    P.air("sun44", 1.15)
    hb(O.WOOD(1), None, (0, 4.0, -.02), (4.6, 1.8, .06), bevel=.03)
    b = T0.burghi()
    m = _tonga(kit=False)
    m0 = Boom("old", case=True)
    n = 56
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 26))
    SH = K.mesh("sht", np.zeros((n * 26, 3)), OK.grid(n, 26), K.pbr("t_sht", (.74, .64, .40), .9, sss=.1), None)
    SH.modifiers.new("s", "SOLIDIFY").thickness = .012
    VS = K.empty("vas", (0, 0, 0))
    V.lathe("vas", [(.07, 0), (.11, .10), (.05, .22), (.07, .28)], PETR(), VS, n=40)
    for i in range(3):
        K.tube("vas", [(0, 0, .2), (.06 * (i - 1), 0, .42), (.14 * (i - 1), 0, .55)], .008, K.pbr("t_gr0", (.13, .30, .045), .6), VS)
        ball((S0.TOM(), MUST(), S0.TOM())[i], VS, (.14 * (i - 1), 0, .57), .05)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .46, .58))
        w = math.sin(10 * t)
        m.put(t, (1.12, 3.75, .04), .82, -.25, look=(-.4, .2), wide=1.05, blink=lt - 1.4, brow=.5, amp=.7, arms=(.4, .4))
        R_ = np.interp(f, [0, .35, .5, 1.], [.02, .68, .86, 1.02]) * (1 + .05 * f * np.sin(8 * a + 2 * t))
        zz = np.interp(f, [0, .35, .5, 1.], [1.44, 1.36, 1.12, .06])
        lift = 1.9 * (1 - k)
        A.put(SH, np.stack([1.12 + R_ * np.cos(a), 3.72 + .92 * R_ * np.sin(a), zz + lift + .10 * (1 - k) * np.sin(4 * a + 9 * t) * f], -1).reshape(-1, 3))
        v = ease(seg(u, .62, .70))
        VS.location = (1.12, 3.68, 1.45 + 1.6 * (1 - v)) if u > .60 else (0, 0, -9)
        e = seg(u, .24, .32)
        m0.put(t, (-1.62, 4.9, .04), .62, .30, look=(.6, 0), wide=lerp(.7, 1.35, e), blink=9, brow=lerp(.1, 1.1, e), jaw=.7 * e, amp=.35, arms=(.3, lerp(.4, .1, e)), clear=.45)
        bu(T, t, lt, b, -.42, 2.75, lerp(-.05, .35, k), z=.04, look=(lerp(.0, .7, seg(u, .40, .46)) - .5 * v, -.1), wide=lerp(.7, 1.3, k), brow=lerp(.3, 1., k), tilt=.06 * w * (1 - k) - .10, nod=.08, arms=(2.35 - .5 * k, lerp(1.0, 2.1, k) - .4 * v), blink=lt - .8)
        dolly(u, (-.45, -.95, 1.35), (.30, -1.35, 1.45), (-.05, 3.4, 1.02), (.05, 3.4, .98), 27, (-.05, .05))
        return {}
    return anim


def s_sats(S, T):
    """Space: three satellites with eyes and cameras like tourists round the Earth; the ring of the new sound runs over the globe, from Tonga to the other side and back; flash, flash; the new one rides on top of the ring and waves; photos float off, on each the ring at another place."""
    P.air("spc44", 1.25)
    stars(260, 97)
    ea = Earth(1.15, (.15, 4.4, 1.10))
    hp = [ea.hoop(w=.014, m=glow("t_hp%d" % i, c, e)) for i, (c, e) in enumerate((((1, .52, .12), 1.6), ((.9, .60, .22), .8), ((.7, .5, .25), .5)))]
    m = _tonga(kit=False)
    SA = []
    pn = K.pbr("t_pnl", (.050, .17, .14), .2, coat=1., metal=.3)
    for i in range(3):
        E = K.empty("sat", (0, 0, 0))
        hb((O.BRASS(), CREAM(), S0.TOM())[i], E, (0, 0, 0), (.16, .13, .16), bevel=.03)
        for q in (-1, 1):
            cyl(O.BRASS(), E, (q * .22, 0, 0), .012, .14, (0, PI / 2, 0))
            hb(pn, E, (q * .50, 0, 0), (.21, .012, .12), (.3, 0, 0), .005)
            for k in range(3):
                hb(O.BRASS(), E, (q * (.36 + .14 * k), -.012, 0), (.004, .012, .12), (.3, 0, 0), 0)
        ey = Eyes(E, (0, -.125, .06), .62)
        cyl(INK(), E, (0, -.17, -.07), .05, .10, (PI / 2, 0, 0))
        fl = ball(glow("t_fls", (1, .92, .66), 5.), E, (.11, -.15, .15), .035)
        SA.append((E, ey, fl, i * 2.1))
    PH = []
    for i in range(5):
        E = K.empty("pho", (0, 0, -9))
        hb(CREAM(), E, (0, 0, 0), (.15, .006, .17), bevel=.003)
        hb(INK(), E, (0, -.007, .025), (.125, .003, .115), bevel=0)
        ball(K.pbr("t_glo", (.018, .115, .100), .16), E, (0, -.010, .025), (.085, .004, .085))
        ring(glow("t_hp0", (1, .52, .12), 1.6), E, (0, -.016, .025), .02 + .016 * i, .005, (PI / 2, 0, 0))
        PH.append(E)
    keylight(1.2, (0, 3.2, 1.4))

    def anim(t, lt, u):
        ea.E.rotation_euler = (.25, 0, -TONGA[0] - .5 + .25 * u)
        an = lerp(.15, 2.5, u)
        for i, h in enumerate(hp):
            ea.lay(h, max(.03, an - .16 * i), *TONGA)
        a = .30 + 1.35 * u
        m.put(t, (.15 + 1.28 * math.cos(PI - 2 * a * .62 - .5), 4.05, 1.10 + 1.22 * math.sin(PI - 2 * a * .62 - .5)), .34, 0, look=(0, 0), wide=1.1, blink=lt - 1.2, brow=.7, jaw=.4, amp=.8, tilt=-(PI - 2 * a * .62 - .5 - PI / 2), arms=(1.4 + .2 * math.sin(9 * t), 1.4))
        for i, (E, ey, fl, w) in enumerate(SA):
            q = .55 * t + w
            E.location = (.15 + 2.0 * math.cos(q), 4.1 + 1.6 * math.sin(q) * .5 - .3, 1.15 + .75 * math.sin(q + .8))
            E.rotation_euler = (0, .1 * math.sin(2 * t + i), .5 * math.cos(q))
            ey.put(look=(-.6 * math.cos(q), -.2), wide=1., blink=(t + i) % 2.5 - .8, brow=.4)
            f = (1.1 * t + .33 * i) % 1
            fl.scale = (.035 + .11 * (f < .12),) * 3
        for i, E in enumerate(PH):
            d = u - .16 - .13 * i
            E.location = (-1.95 + .62 * i + .15 * math.sin(t + i), 2.75, lerp(.95, .12, min(1, 5 * d)) + .04 * math.sin(2 * t + i)) if d > 0 else (0, 0, -9)
            E.rotation_euler = (-.2, .2 * math.sin(1.6 * t + 2 * i), .1)
            E.scale = (min(1, max(.001, 6 * d)),) * 3
        dolly(u, (-.65, -1.35, 1.55), (.45, -1.15, 1.45), (.05, 4.0, 1.12), (.05, 4.0, 1.10), 27, (-.07, .06))
        return {}
    return anim


def s_letters(S, T):
    """Rush hour in the sky over the town: many little sounds ride to work: a bell's ding, a kettle's whistle, a child's laugh, a bird's song, each a small jelly with its own hat, on wind bands like on moving walkways; Burghi with a whistle and white gloves directs the traffic from the roof."""
    P.air("morn44", 1.2)
    street(6.2, 9, 5, s=1.05)
    hb(O.WOOD(1), None, (0, 3.4, -.02), (4.6, .8, .06), bevel=.03)
    c = clouds(9, 98, box_=((-9, 9), (9, 20), (2.2, 5)))
    cols = ((.84, .24, .045), (.80, .50, .06), (.10, .32, .20), (.55, .32, .10), (.70, .60, .30), (.60, .13, .035))
    r = random.Random(3)
    ML = []
    for i in range(12):
        m = Boom("ml%d" % i, case=i % 3 == 0)
        g = K.pbr("t_ml%d" % (i % 6), cols[i % 6], .16, coat=1., sss=.2)
        m.mt = g
        for o in [m.o] + list(m.A):
            o.data.materials[0] = g
        H_ = K.empty("mlh", (0, -.05, 1.60), m.E)
        k = i % 4
        if k == 0:
            V.lathe("bel", [(.34, 0), (.28, .08), (.20, .30), (.08, .42), (0, .43)], O.BRASS(), H_, n=40)
        elif k == 1:
            V.lathe("ktl", [(.26, 0), (.34, .12), (.28, .30), (.08, .38), (0, .46)], S0.TOM(), H_, n=40)
            K.tube("ktl", [(.28, 0, .14), (.46, 0, .22), (.50, 0, .34)], .05, S0.TOM(), H_, [1.2, .9, .6])
        elif k == 2:
            K.prim("cone", "prh", MUST(), H_, loc=(0, 0, .24), radius1=.22, radius2=.01, depth=.50, vertices=30)
            ball(CREAM(), H_, (0, 0, .50), .07)
        else:
            for q in range(3):
                K.tube("fth", [(0, 0, 0), (.10 * (q - 1), 0, .22), (.26 * (q - 1), 0, .40)], .045, (PETR(), S0.TOM(), MUST())[q], H_, [.6, 1, .3])
        ML.append((m, i))
    wm = K.pbr("t_wbd", (.80, .74, .50), .5, alpha=.45, emit=(1, .82, .48), es=.12)
    LN = [(1.62, 4.6, 1), (2.22, 5.0, -1), (.98, 4.2, -1)]
    BA = []
    nn = 60
    for zz, y, s in LN:
        BA.append(K.mesh("wbd", np.zeros((nn * 2, 3)), OK.grid(nn, 2), wm, None))
    b = T0.burghi()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        c(t)
        X = np.linspace(-4.2, 4.2, nn)
        for o, (zz, y, s) in zip(BA, LN):
            w = zz + .07 * np.sin(1.6 * X - 2.4 * s * t)
            A.put(o, np.concatenate([np.stack([X, 0 * X + y - .22, w], -1), np.stack([X, 0 * X + y + .22, w + .03], -1)]))
        for m, i in ML:
            zz, y, s = LN[i % 3]
            x = ((i // 3) * 1.75 + .5 * (i % 3) + .85 * s * t) % 7 - 3.5
            bz = zz + .07 * math.sin(1.6 * x - 2.4 * s * t)
            m.put(t + i, (x, y, bz + .03 + .05 * abs(math.sin(5 * t + i))), .28, .45 * s, look=(.5 * s, -.1), wide=1.1, blink=(t + .7 * i) % 3 - 1, brow=.6, jaw=.4 * abs(math.sin(7 * t + i)), amp=.8, arms=(.7 + .4 * math.sin(5 * t + i), .4))
        w = math.sin(4.5 * t)
        bu(T, t, lt, b, -.25, 2.70, .35 * w, z=.04, look=(.5 * w, .4), wide=1.1, brow=.8, tilt=.07 * w, nod=-.10, arms=(1.9 + .75 * w, 1.9 - .75 * w), blink=lt - 1.)
        dolly(u, (.65, -1.25, 1.35), (-.55, -1.05, 1.55), (.05, 3.6, 1.35), (.05, 3.6, 1.42), 27, (.06, -.06))
        return {}
    return anim


def s_whisper(S, T):
    """On one green leaf in the evening light, face to face: the loudest sound in history, now as small as a berry, his little case beside him, and the spider with its scarf; he takes a breath and whispers; the spider's thread trembles a little like a string; it offers him a drop of dew; below, out of focus, the green island."""
    P.air("sun44", 1.1)
    lf = K.pbr("t_lf4", (.10, .27, .045), .35, coat=.6, bump=.5, bscale=9, col2=(.18, .36, .06), cscale=2)
    n, q_ = 70, 26
    a, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, q_))
    LF = K.mesh("lf4", np.zeros((n * q_, 3)), OK.grid(n, q_), lf, None)
    LF.modifiers.new("s", "SOLIDIFY").thickness = .035
    RB = [K.tube("lfv", [(0, 0, 0)] * 12, .012 if i == 0 else .006, K.pbr("t_lfv", (.26, .44, .10), .5), None) for i in range(9)]
    m = Boom("wsp", case=True)
    sp = Spider()
    sm = K.pbr("t_slk", (.86, .80, .60), .3, coat=.5, emit=(1, .85, .5), es=.12)
    TH = K.tube("slk", [(0, 0, 0)] * 40, .006, sm, None)
    DW = ball(K.pbr("t_dw4", (.80, .84, .56), .02, coat=1., alpha=.5), None, (0, 0, 0), (.10, .10, .085))
    GN = K.pbr("t_mos", (.10, .22, .045), .95, bump=1., bscale=9, col2=(.17, .30, .060), cscale=2)
    ball(GN, None, (0, 14, -4.6), (9, 5, 3.2))
    r = random.Random(4)
    for i in range(60):
        x, y = r.uniform(-8, 8), r.uniform(10.5, 16)
        s = r.uniform(.4, .9)
        ball((GN, K.pbr("t_mo2", (.065, .17, .04), .95))[i % 2], None, (x, y, -2.1 - .035 * x * x + .2 * r.random()), (s, s, .8 * s))
    K.tube("stm", [(-3.2, 4.4, -1.4), (-2.6, 4.1, -.1), (-1.95, 3.5, .62)], .075, GN, None)
    WV = [ring(K.pbr("t_wv4", (.90, .74, .42), .8, alpha=.6, emit=(1, .74, .34), es=.3), None, (0, 0, -9), 1, .035, (PI / 2, 0, PI / 2)) for _ in range(3)]
    MT = [(ball(glow("t_mte", (1, .76, .32), 1.6), None, (0, 0, 0), r.uniform(.006, .013)), r.uniform(-2.4, 2.4), r.uniform(1.6, 6), r.uniform(.2, 2.4), r.uniform(0, 6)) for _ in range(60)]
    keylight(1.2, (0, 2.9, 1.2))

    def F(x, v, t):
        w = .72 * math.sin(PI * min(.985, max(.015, x)) ** .8) ** .8
        return Vector((-1.95 + 4.1 * x, 3.35 + w * v, .62 + .22 * math.sin(PI * x) - .35 * x * x - .10 * w * v * v + .025 * math.sin(1.7 * t) * x + .06 * abs(v) * w + .26 * w * v))

    def anim(t, lt, u):
        A.put(LF, np.array([[F(x, y, t) for x in np.linspace(0, 1, n)] for y in np.linspace(-1, 1, q_)]).reshape(-1, 3))
        for i, o in enumerate(RB):
            if i == 0:
                A.pts(o, [F(x, 0, t) + Vector((0, 0, .02)) for x in np.linspace(.02, .98, 12)])
            else:
                x0, s = .14 + .17 * ((i - 1) // 2), (-1) ** i
                A.pts(o, [F(x0 + .10 * g, s * .92 * g, t) + Vector((0, 0, .02)) for g in np.linspace(0, 1, 12)])
        wh = seg(u, .22, .30) * (1 - seg(u, .50, .56))
        P0 = F(.30, -.25, t)
        m.put(t, P0 + Vector((0, 0, .02)), .36, .55, look=(.6, -.1), wide=lerp(.95, .6, wh), blink=lt - 1.1, brow=.6, jaw=.18 * wh * (1 + .3 * math.sin(16 * t)), amp=.35 + .3 * wh, tilt=.10 * wh, arms=(.3, .3), clear=.12)
        Q0 = F(.62, -.25, t)
        g = ease(seg(u, .60, .74))
        hop = abs(math.sin(8 * t)) * .04 * seg(u, .50, .56) * (1 - seg(u, .62, .66))
        sp.put(t, Q0 + Vector((0, 0, .02 + hop)), -.55, look=(-.6, .05), wide=lerp(.9, 1.15, seg(u, .3, .4)), blink=lt - 1.9, brow=.7, step=0, wave=seg(u, .78, .84), s=.85)
        A.pts(TH, [Q0 + Vector((.05 + .55 * f, .15 + .3 * f, .36 + 2.0 * f + (.035 * math.sin(26 * t + 22 * f) * math.sin(PI * f) * wh))) for f in np.linspace(0, 1, 40)])
        DW.location = (Q0 + Vector((-.30, -.22, .10))).lerp(P0 + Vector((.36, -.20, .10)), g)
        for i, o in enumerate(WV):
            f = (1.2 * t + i / 3) % 1
            o.location = P0 + Vector((.30 + .62 * f, -.12, .32)) if wh > .5 else (0, 0, -9)
            s = .05 + .13 * f
            o.scale = (s, s, s)
        for o, x, y, z_, w in MT:
            o.location = (x + .2 * math.sin(.7 * t + w), y, z_ + .15 * math.sin(.9 * t + 2 * w))
        dolly(u, (-.55, -.75, 1.95), (.35, .05, 1.75), (-.05, 3.3, .86), (.0, 3.3, .84), 27, (-.05, .05))
        return {}
    return anim


def s_bill(S, T):
    """The meter: 140000; a bill of paper shoots out of it, a carpet over the bonnet, over the deck, round Burghi's neck; he looks from one to the other: the new one whistles, Dusty turns his empty case over, the spider pays with one dead fly; Ziad studies the sky."""
    P.air("morn44", 1.2)
    sea = Sea(amp=.8)
    hb(O.WOOD(1), None, (0, 3.9, .0), (4.2, 1.75, .06), bevel=.03)
    tx = Taxi(1.)
    b, z = T0.burghi(), T0.ziad()
    m = _tonga(kit=False)
    du = Dusty()
    sp = Spider()
    n = 120
    RC = K.mesh("bil", np.zeros((n * 2, 3)), OK.grid(n, 2), CREAM(), None)
    RC.modifiers.new("s", "SOLIDIFY").thickness = .006
    MK = [hb(INK(), None, (0, 0, -9), (.09 if i % 2 else .13, .012, .003), bevel=0) for i in range(34)]
    FY = K.empty("fly", (0, 0, 0))
    ball(INK(), FY, (0, 0, 0), (.035, .05, .03))
    for q in (-1, 1):
        ball(K.pbr("t_dwn", (.86, .78, .56), .7, alpha=.75), FY, (q * .05, .02, .02), (.045, .022, .004), (0, -.3 * q, 0))
    keylight(1.2, (0, 2.9, 1.3))
    PT = [(-.95, 3.62, 1.42), (-.92, 3.42, 1.38), (-.88, 3.22, 1.05), (-.78, 2.95, .55), (-.60, 2.62, .09), (-.10, 2.45, .08), (.45, 2.42, .16), (.75, 2.40, .09), (1.25, 2.42, .08), (1.65, 2.48, .20), (2.05, 2.52, .08), (2.6, 2.55, .08)]

    def path(f):
        q = f * (len(PT) - 1)
        i = min(len(PT) - 2, int(q))
        g = q - i
        p = [Vector(PT[max(0, min(len(PT) - 1, i + k))]) for k in (-1, 0, 1, 2)]
        return .5 * (2 * p[1] + (p[2] - p[0]) * g + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * g * g + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * g ** 3)

    def anim(t, lt, u):
        sea.put(t)
        tx.put(t, (-1.05, 4.35, .36), .15, 0, 0, .05, spin=0, km=140000, puff=False, speed=0)
        k = seg(u, .06, .60)
        L_, R_ = [], []
        for i in range(n):
            f = k * i / (n - 1)
            p = path(f)
            d = path(min(1, f + .01)) - path(max(0, f - .01))
            s = Vector((-d.y, d.x, 0))
            s = s.normalized() * .17 if s.length > 1e-5 else Vector((0, .17, 0))
            if p.z > .5:
                s = Vector((.17, 0, 0)).lerp(s, max(0, min(1, (1.0 - p.z) / .5)))
            L_.append(tuple(p - s))
            R_.append(tuple(p + s))
        A.put(RC, np.array(L_ + R_))
        for i, o in enumerate(MK):
            f = k - .025 * i - .02
            if f <= 0:
                o.location = (0, 0, -9)
                continue
            p = path(f)
            d = path(min(1, f + .01)) - path(max(0, f - .01))
            o.location = p + Vector((0, -.012, .010))
            o.rotation_euler = (0, 0, math.atan2(d.y, d.x) + PI / 2) if p.z < .3 else (1.1, 0, 0)
        w = math.sin(9 * t)
        lk = .8 * math.sin(2.2 * t)
        bu(T, t, lt, b, .02, 3.05, .15 + .3 * lk, z=.06, look=(.6 * lk, -.1), wide=1.3, brow=.9, tilt=.05 * w, arms=(2.0 + .1 * w, 2.0 - .1 * w), blink=lt - 1.)
        m.put(t, (2.15, 4.7, .06), .92, -.2, look=(.6, .6), wide=.7, blink=lt - 1.9, brow=.8, jaw=.06, amp=.5, tilt=.05 * math.sin(3 * t), arms=(.3, .3))
        du.put(t, (.92, 3.55, .06), -.2, look=(-.3, -.5), wide=.5, brow=.6, blink=(t % 2.6) - .4, step=0, arm=.6 + .2 * w, s=.78)
        sp.put(t, (.95, 2.18, .10), -.5, look=(-.4, .5), wide=1.1, blink=lt - 1.2, brow=.9, step=0, wave=.9 * seg(u, .66, .74), s=.55)
        fk = ease(seg(u, .66, .78))
        FY.location = Vector((.80, 2.0, .16 + .25 * math.sin(PI * fk))).lerp(Vector((.48, 2.12, .10 + .25 * math.sin(PI * fk))), fk)
        z.location = (-2.15, 3.45, .06)
        zi(T, t, z, (.16, -.24, .98, .1, .1), (-.16, -.24, .96, -.1, .1), 1, yaw=.35 * math.sin(1.1 * t), pitch=-.28, lean=.0, brows=.9, blink=lt - .8)
        dolly(u, (-.65, -1.75, 1.45), (.45, -1.35, 1.65), (-.05, 3.4, .92), (.05, 3.4, .90), 26, (-.05, .05))
        return {}
    return anim


def s_next(S, T):
    """The next film: in warm mist a huge ship of ice glides into the picture, taller than houses, icicles as a beard at the bow, two frosty eyes under it; the sun works on it with a hair dryer, Burghi with a blow torch: not one drop falls; the ship yawns; Ziad in front of it waves good bye."""
    P.air("morn44", 1.15)
    sea = Sea()
    c = clouds(8, 99, box_=((-9, 9), (12, 24), (2.5, 6)))
    im = K.pbr("t_ice4", (.62, .74, .56), .10, coat=1., bump=.5, bscale=4, col2=(.80, .84, .66), cscale=1.2, sss=.35)
    E = K.empty("shi", (0, 0, 0))
    n, q_ = 80, 24
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, q_))
    V_ = []
    for sd in (-1, 1):
        wd = 1.25 * np.sin(np.minimum(1, 1.9 * a) * PI / 2) ** .7 * (.62 + .38 * f)
        V_.append(np.stack([sd * wd, -1.9 * (.30 * f) * (1 - np.minimum(1, 3 * a)) + 6.2 * a, -.4 + 2.35 * f + .30 * (1 - np.minimum(1, 2 * a)) * f], -1).reshape(-1, 3))
    for v in V_:
        K.mesh("hul", v, OK.grid(n, q_), im, E)
    hb(im, E, (0, 3.6, 1.86), (1.22, 2.7, .06), bevel=.02)
    for i in range(16):
        hb(im, E, (random.Random(i).uniform(-.04, .04), .95 + .36 * i, 2.02), (1.20, .165, .10), bevel=.03)
    hb(im, E, (.25, 3.0, 2.55), (.42, .60, .50), bevel=.06)
    hb(im, E, (.25, 2.9, 3.20), (.30, .40, .20), bevel=.05)
    for i in range(4):
        hb(INK(), E, (.02 + .15 * i, 2.385, 2.72), (.05, .02, .06), bevel=.01)
    cyl(im, E, (.25, 3.0, 3.75), .035, .9)
    ey = Eyes(E, (0, -.62, 1.62), 2.6, gap=.14, brow=CREAM())
    MO = ball(K.pbr("t_mth", (.11, .018, .010), .5), E, (0, -.42, .98), (.12, .05, .04))
    r = random.Random(6)
    for i in range(22):
        q = (i - 10.5) / 10.5
        ln = .22 + .28 * (1 - q * q) + r.uniform(-.06, .06)
        K.prim("cone", "icl", im, E, loc=(.62 * q, -.42 + .75 * abs(q) ** 1.2, .74 - ln / 2), rot=(PI, 0, 0), radius1=.055, radius2=.004, depth=ln, vertices=12)
    SU = K.empty("sny", (0, 0, 0))
    ball(glow("t_sny", (1, .56, .12), 1.), SU, (0, 0, 0), .42)
    for i in range(14):
        a_ = i * 2 * PI / 14
        K.prim("cone", "sny", glow("t_sny", (1, .56, .12), 1.), SU, loc=(.52 * math.cos(a_), .05, .52 * math.sin(a_)), rot=(0, PI / 2 - a_, 0), radius1=.075, radius2=.005, depth=.20, vertices=12)
    ys = Eyes(SU, (0, -.40, .10), 1.25)
    HD = K.empty("hdr", (0, 0, 0))
    cyl(S0.TOM(), HD, (0, 0, 0), .13, .34, (0, PI / 2, 0), n=40)
    cyl(INK(), HD, (-.22, 0, 0), .095, .12, (0, PI / 2, 0), n=40)
    cyl(S0.TOM(), HD, (.06, 0, -.20), .05, .28)
    am = K.pbr("t_hot", (.92, .62, .24), .8, alpha=.35, emit=(1, .56, .16), es=.35)
    HT = [K.tube("hot", [(0, 0, 0)] * 10, .012, am, None, [.2] + [1] * 8 + [.2]) for _ in range(5)]
    MS = Puffs(30, (.84, .80, .62), .16)
    z, b = T0.ziad(), T0.burghi()
    hb(MUST(), None, (-.03, 2.35, .0), (2.0, .50, .06), bevel=.03)
    keylight(1.2, (0, 2.7, 1.2))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        k = ease(seg(u, .0, .42))
        E.location = (-.10, lerp(15, 6.6, k), .04 * math.sin(1.2 * t) - .05)
        E.rotation_euler, E.scale = (.012 * math.sin(1.1 * t), .02 * math.sin(.9 * t), -.52), (1.45,) * 3
        y_ = seg(u, .62, .70) * (1 - seg(u, .80, .86))
        ey.put(look=(-.3, -.3), wide=lerp(.75, .25, y_), blink=lt - 2.2, brow=lerp(-.4, .6, y_))
        MO.scale = (.14 + .10 * y_, .05, .03 + .20 * y_)
        SU.location = (2.75, 5.2, 3.10 + .05 * math.sin(2 * t))
        SU.rotation_euler = (0, .15 * math.sin(1.3 * t), -.3)
        ys.put(look=(-.8, -.2), wide=.8, blink=lt - 1.4, brow=-.7)
        HD.location, HD.rotation_euler = (2.10, 4.9, 2.62 + .03 * math.sin(9 * t)), (0, -.25, 0)
        for i, o in enumerate(HT):
            f0 = (1.3 * t + i / 5) % 1
            A.pts(o, [(1.80 - .75 * f0 - .30 * q, 4.9, 2.57 - .2 * f0 + .11 * (i - 2) + .03 * math.sin(9 * q + 9 * t + i)) for q in np.linspace(0, 1, 10)] if f0 < .92 else [(0, 0, -9)] * 10)
        MS.put(t, (.3, 5.2, -.05), (.6, -.6, .1), .55)
        w = math.sin(6 * t)
        z.location = (-1.42, 2.40, .06)
        zi(T, t, z, (.40, -.30, 1.42 + .03 * w, .30 * w, .9), (-.20, -.28, 1.02, -.1, .1), 1, yaw=.12, brows=.9, blink=lt - .8)
        sh = .03 * math.sin(19 * t)
        bu(T, t, lt, b, 1.36 + sh, 2.45, -.35, z=.06, look=(-.3, .4), wide=1.2, brow=1., tilt=sh, arms=(1.0, 1.0), blink=lt - 1.)
        dolly(u, (.35, -2.10, 1.35), (-.25, -1.85, 1.55), (.12, 3.4, 1.42), (.20, 3.4, 1.55), 25, (.05, -.05))
        return {}
    return anim
