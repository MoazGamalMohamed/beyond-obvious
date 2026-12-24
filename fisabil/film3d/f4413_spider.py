"""FILM 44, scene 13: a thread of silk.

Lines: 0 Z this dust is an umbrella! so the Earth cooled a little! | 1 B a hot volcano... that cools the world?! you're joking! | 2 Z and months later... the scientists landed on what was left of the island. | 3 B ash on ash! not a leaf and not an ant! | 4 Z they looked for anything alive... and found one! | 5 B is it a lion? or a crocodile? or a superhero? | 6 Z a small spider... alone in the crack of a rock! | 7 B a spider?! and who brought him here? it wasn't me! | 8 Z perhaps he rode a thread of silk... and the air carried him!"""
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
SOURCES = [(0, 0, "Natural History Museum"), (6, 6, "Krakatau Fauna and Flora")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_umbrella)), dict(t0=w(1) - .3, f=live(s_joke)), dict(t0=w(2) - .3, f=live(s_land)), dict(t0=w(3) - .3, f=live(s_ash)),
            dict(t0=w(4) - .3, f=live(s_search)), dict(t0=w(5) - .3, f=live(s_guess)), dict(t0=w(6) - .3, f=live(s_crack)), dict(t0=w(7) - .3, f=live(s_notme)),
            dict(t0=w(8) - .3, f=live(s_silk))]


def _ash(n=0):
    return (K.pbr("t_as0", (.20, .185, .145), .98, bump=1., bscale=9, col2=(.29, .265, .20), cscale=2), K.pbr("t_as1", (.12, .11, .085), .98, bump=1., bscale=6))[n]


def _dunes(seed=1, y=(1.4, 22), h=1.):
    """Grey dunes of ash. Returns the height function."""
    n, q = 110, 60
    a, d = np.meshgrid(np.linspace(-11, 11, n), np.linspace(y[0], y[1], q))

    def f(x, y_):
        far = np.clip((y_ - 4.5) / 4, 0, 1)
        return h * far * (.55 * np.sin(.55 * x + seed + .3 * y_) + .35 * np.sin(1.1 * x - .5 * y_ + 2 * seed) + .5) + .020 * np.sin(7 * y_ + 1.5 * np.sin(1.2 * x))
    K.mesh("ash", np.stack([a, d, f(a, d)], -1).reshape(-1, 3), OK.grid(n, q), _ash(), None)
    return lambda x, y_: float(f(np.array(float(x)), np.array(float(y_))))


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


class Kid:
    """Anak Krakatau as a baby: a small round cone, .75 high, two big eyes, a mouth, a tuft of smoke on top like hair.
    put(t, loc, s, yaw, tilt, look, wide, blink, brow, jaw, puff)"""

    def __init__(self, par=None, sleeps=False):
        E = self.E = K.empty("kid", (0, 0, 0), par)
        n, m = 90, 40
        a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
        R_ = np.interp(f, [0, .25, .55, .85, .95, 1.], [.86, .60, .40, .235, .20, .10])
        R_ = R_ * (1 + .05 * np.sin(5 * a + 3 * f) + .025 * np.sin(13 * a))
        z = np.interp(f, [0, .95, 1.], [-.12, .78, .70])
        K.mesh("kid", np.stack([R_ * np.cos(a), R_ * np.sin(a), z], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("t_kid", (.115, .066, .040), .92, bump=1., bscale=9, col2=(.20, .115, .060), cscale=2), E)
        ball(glow("t_vnt", (1, .28, .045), 2.2), E, (0, 0, .70), (.14, .14, .03))
        self.y = Eyes(E, (0, -.40, .40), 1.35, gap=.125, brow=LAVA(0))
        self.MO = ball(K.pbr("t_mth", (.11, .018, .010), .5), E, (0, -.545, .175), (.05, .03, .02))
        sm = K.pbr("t_ksm", (.52, .40, .22), 1., bump=.6, bscale=3, sss=.2)
        self.S = [(ball(sm, E, (0, 0, -9), 1), i / 14, 2.4 * i) for i in range(14)]

    def put(self, t, loc=(0, 3, 0), s=1., yaw=0., tilt=0., look=(0, 0), wide=1.15, blink=9., brow=.5, jaw=.1, puff=.5):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, tilt, yaw), (s,) * 3
        self.y.put(look=look, wide=wide, blink=blink, brow=brow)
        self.MO.scale = (.045 + .05 * jaw, .016, .012 + .10 * jaw)
        for o, p, a in self.S:
            f = (p + .30 * t) % 1
            q = (.05 + .15 * f) * puff * min(1, 6 * (1 - f)) + .001
            o.location = (.10 * f * math.cos(a) + .12 * f * f, .10 * f * math.sin(a), .74 + .62 * f)
            o.scale = (q, q, .85 * q)


def s_umbrella(S, T):
    """The round Earth on a deck chair, a thin veil of dust over her like a sunshade; the sun sends balls of light: most of them bounce softly back from the shade; the thermometer beside her drops a little; Ziad holds the shade's handle."""
    P.air("spc44", 1.3)
    stars(220, 81)
    ea = Earth(1.05, (.45, 4.6, .95))
    VM = K.pbr("t_vl2", (.62, .50, .26), .9, alpha=.42, bump=.6, bscale=5)
    UM = K.empty("umb", (.45, 4.6, .95))
    n, q_ = 90, 14
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, q_))
    R_ = 1.65 * np.sin(1.05 * f)
    zz = 1.62 * np.cos(1.05 * f)
    sc = 1 + .035 * np.cos(12 * a) * f ** 3
    K.mesh("umb", np.stack([R_ * sc * np.cos(a), R_ * sc * np.sin(a), zz], -1).reshape(-1, 3), OK.grid(n, q_), VM, UM)
    ball(O.BRASS(), UM, (0, 0, 1.70), .07)
    du = Dusty(box_=False)
    ball(glow("t_sun", (1, .52, .10), 1.1), None, (4.8, 11, 6.2), 1.2)
    r = random.Random(3)
    bm = glow("t_lb", (1, .72, .26), 1.4)
    BL = [(ball(bm, None, (0, 0, -9), .060), i / 36, r.uniform(-1.2, 1.2), r.uniform(-.7, .3), i % 5 == 0) for i in range(36)]
    z = T0.ziad()
    cyl(MUST(), None, (-1.75, 3.5, .08), .62, .10, n=70)
    K.tube("hdl", [(-1.18, 3.42, 1.15), (-.75, 3.9, 1.60), (-.35, 4.3, 2.25)], .030, O.WOOD(1), None)
    keylight(1.3, (0, 3.3, 1.8))

    def anim(t, lt, u):
        ea.E.rotation_euler = (.1, 0, .35 * lt - 1.2)
        UM.rotation_euler = (.05 * math.sin(1.2 * t), .18 + .05 * math.sin(1.5 * t), .1 * t)
        du.put(t, (.80, 4.45, 2.50 + .03 * math.sin(2 * t)), .1, look=(-.2, -.3), wide=.46, brow=.2, blink=(t % 2.4) - .4, step=0, arm=.7, s=.55)
        for o, p, x, y, thru in BL:
            f = (.52 * lt + p) % 1
            a_, h = Vector((4.6, 9.5, 6.0)), Vector((.75 + .75 * x, 4.3 + y, 2.45 - .28 * x * x))
            if f < .5:
                o.location = a_.lerp(h, f * 2)
            elif thru:
                o.location = h.lerp(Vector((.55 + .4 * x, 4.0, 1.7)), (f - .5) * 2)
            else:
                e = (f - .5) * 2
                o.location = h + Vector((1.2 * x * e + 1.1 * e, -1.6 * e, 1.7 * e - 1.2 * e * e))
        z.location = (-1.75, 3.5, .13)
        zi(T, t, z, (.55, -.10, 1.02 + .02 * math.sin(2 * t), .3, .3), (-.24, -.30, 1.04, -.1, .1), 1, yaw=.5, pitch=-.12, brows=.8, blink=lt - .8)
        dolly(u, (-.75, -1.35, 1.75), (.40, -1.15, 1.95), (-.10, 4.2, 1.52), (.0, 4.2, 1.56), 25, (-.05, .05))
        return {}
    return anim


def s_joke(S, T):
    """Burghi laughs himself crooked: on the left a volcano with a chef's hat, on the right a fridge: he opens it: inside sits the same small volcano on the ice shelf, sucks an ice lolly and blinks; Burghi closes the door again very slowly."""
    P.air("morn44", 1.2)
    sea = Sea(amp=.6)
    hb(MUST(), None, (0, 3.4, -.02), (2.8, .95, .06), bevel=.04)
    fr = K.pbr("t_frg", (.10, .27, .20), .25, coat=1.)
    hb(fr, None, (.95, 3.95, 1.05), (.56, .05, 1.02), bevel=.02)
    for q in (-1, 1):
        hb(fr, None, (.95 + q * .53, 3.55, 1.05), (.035, .42, 1.02), bevel=.02)
    for zz in (.06, 2.05):
        hb(fr, None, (.95, 3.55, zz), (.56, .42, .035), bevel=.02)
    hb(CREAM(), None, (.95, 3.89, 1.05), (.50, .015, .96), bevel=0)
    for zz in (.62, 1.45):
        hb(K.pbr("t_shl", (.72, .74, .54), .1, coat=1., alpha=.7), None, (.95, 3.58, zz), (.49, .34, .015), bevel=.005)
    DO = K.empty("dor", (1.51, 3.12, 1.05))
    hb(fr, DO, (-.56, -.03, 0), (.56, .05, 1.02), bevel=.03)
    hb(O.BRASS(), DO, (-1.02, -.11, .20), (.025, .025, .20), bevel=.01)
    IS = Kid()
    LO = K.empty("lol", (0, 0, 0))
    hb(S0.TOM(), LO, (0, 0, .09), (.045, .018, .075), bevel=.02)
    hb(O.WOOD(2), LO, (0, 0, -.03), (.010, .005, .05), bevel=.003)
    im = K.pbr("t_ic4", (.74, .78, .58), .08, coat=1., alpha=.6)
    for i in range(9):
        K.prim("cone", "icc", im, None, loc=(.55 + .10 * i, 3.42, 1.38 - .03 * (i % 3)), rot=(PI, 0, 0), radius1=.022, radius2=.002, depth=.12 + .05 * (i % 3), vertices=12)
    LI = K.light("POINT", (.95, 3.35, 1.85), 0, (.92, 1, .72), .15)
    LI.visible_glossy = False
    b = T0.burghi()
    PF = Puffs(12, (.80, .82, .62), .4)
    keylight(1.25, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        op = ease(seg(u, .36, .48)) * (1 - ease(seg(u, .82, .98)))
        DO.rotation_euler = (0, 0, 1.75 * op)
        LI.data.energy = 26 * op
        lk = seg(u, .50, .54)
        IS.put(t, (.97, 3.52, .67), .56, -.15, 0, look=(-.5 * lk, .1), wide=1.1, blink=(u - .62) * lt / max(u, 1e-6), brow=.7, jaw=.1, puff=.3)
        LO.location = (.86, 3.13, .74 + .03 * math.sin(6 * t))
        LO.rotation_euler = (.2, .5, 0)
        PF.put(t, (.95, 3.1, .35) if op > .4 else (0, 0, -9), (-.2, -.5, .1), .10)
        la = (1 - seg(u, .30, .36))
        s_ = math.sin(15 * t) * la
        bu(T, t, lt, b, -.62, 2.62, lerp(.15, .85, 1 - la), z=.03 * abs(s_), look=(.7 * (1 - la), -.1), wide=lerp(.55, 1.4, seg(u, .48, .52)) if la == 0 else .55, brow=lerp(.3, 1., 1 - la), tilt=.20 * la * math.sin(2.4 * t) + .05 * s_, nod=-.10 * la, arms=(lerp(.95, 1.5, 1 - la) + .06 * s_, lerp(.95, 2.0, 1 - la)), blink=lt - 1.)
        dolly(u, (.55, -1.05, 1.45), (-.25, -.95, 1.55), (.05, 3.2, 1.12), (.20, 3.2, 1.12), 26, (.05, -.05))
        return {}
    return anim


def s_land(S, T):
    """The grey third under a pale sky; a rowing boat runs up on the ash, three scholars with nets, jars, boots too large climb out, the first sinks up to his knee; Ziad pulls the boat by the rope; their tracks are the first in the whole world of grey."""
    P.air("grey44", 1.2)
    sea = Sea(amp=.6)
    h = _dunes(2, (2.5, 24), 1.5)
    BO = rowboat((0, 0, 0), .3, .95, (.05, .17, .14))
    FK = [Z.folk(k, (0, 0, 0), 0, .82) for k in ("expert1", "curator", "clerk1")]
    for f in FK:
        V.lathe("pth", [(0, .40), (.13, .39), (.23, .33), (.285, .22), (.29, .13), (.345, .10), (.345, .08), (.28, .10)], CANV(), f.H, n=50)
    NT = K.empty("net", (0, 0, 0))
    cyl(O.WOOD(1), NT, (0, 0, 0), .016, 1.1)
    ring(O.BRASS(), NT, (0, 0, .70), .16, .012, (PI / 2, 0, 0))
    V.lathe("nbg", [(.16, 0), (.13, .14), (.06, .28), (0, .32)], K.pbr("t_nbg", (.72, .66, .44), .9, alpha=.5), NT, n=30).location = (0, .0, .70)
    NT.children[-1].rotation_euler = (-PI / 2, 0, 0)
    FT = [ball(_ash(1), None, (0, 0, -9), (.06, .11, .012)) for _ in range(14)]
    RP = K.tube("rop", [(0, 0, 0)] * 10, .018, CANV(), None)
    z = T0.ziad()
    keylight(1.2, (0, 3.0, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .0, .30))
        bx, by = .95, lerp(1.6, 3.15, k)
        BO.location = (bx, by, .05 + .03 * math.sin(2 * t) * (1 - k))
        BO.rotation_euler = (0, .04 * math.sin(1.6 * t) * (1 - k), 1.15)
        for i, f in enumerate(FK):
            st = .34 + .13 * i
            g = ease(seg(u, st, st + .30))
            p0 = Vector((bx + .05 * i, by - .45 + .42 * i, .36))
            p1 = Vector((.55 + .75 * i, 5.0 + .25 * i, h(.55 + .75 * i, 5.0 + .25 * i)))
            p = p0.lerp(p1, g)
            w = math.sin(11 * t + i) * (0 < g < 1)
            sk = .20 * math.exp(-((g - .55) / .12) ** 2) if i == 0 else 0
            f.R.location = p + Vector((0, 0, .06 * abs(w) + .15 * math.sin(PI * min(1, 3 * g)) - sk))
            f.R.rotation_euler = (0, 0, lerp(0, PI - .5 + .5 * i, seg(g, .05, .3)) * (1 - ease(seg(u, st + .30, st + .36))))
            f.pose(t + i, look=(.4 * math.sin(t + i), -.2), wide=1.05, brow=.7, yaw=.3 * math.sin(1.4 * t + i), nod=.06, tilt=.08 * w, lean=.05, talk=.3 * (g == 1) * abs(math.sin(7 * t + i)), blink=(t + .7 * i) % 3 - 1, a=(.34, -.30, 1.05), b=(-.34, -.20, .80 + .1 * w), bob=.01)
        m = FK[0].R.matrix_basis
        NT.location = m @ Vector((.40, -.36, 1.20))
        NT.rotation_euler = (.1, .2, FK[0].R.rotation_euler.z)
        for j, o in enumerate(FT):
            q = (j + .5) / 14
            x, y = lerp(.95, .55, q) + (.07 if j % 2 else -.07), lerp(3.6, 4.9, q)
            o.location = (x, y, h(x, y) + .012) if ease(seg(u, .34, .64)) > q else (0, 0, -9)
        z.location = (-1.35, 3.45, h(-1.35, 3.45))
        pl = 1 - k
        zi(T, t, z, (.36, -.20, 1.0, .1, .2), (.14, -.28, .95, .1, .2), 1, yaw=.55 - .3 * u, lean=-.12 * pl, brows=.6, blink=lt - .8)
        a, e = Vector((-1.08, 3.2, 1.0)), Vector((bx + .35 * math.cos(1.15) + .3, by + 1.15, .42))
        A.pts(RP, [a.lerp(e, q) + Vector((0, 0, -.30 * math.sin(PI * q) * (1 - .8 * pl))) for q in np.linspace(0, 1, 10)])
        dolly(u, (-.65, -1.15, 1.55), (.35, -.95, 1.65), (.0, 4.2, .98), (.10, 4.4, 1.02), 24, (-.05, .05))
        return {}
    return anim


def s_ash(S, T):
    """Burghi rolls through deep ash, sinks to his belly, a grey hat of ash on his cap; he lifts a stone: ash; lifts his cap: ash; opens a small drawer in his belly: ash runs out like from an hour glass; an ash flake lands on his nose like snow."""
    P.air("grey44", 1.15)
    h = _dunes(3, (.4, 24), 1.3)
    r = random.Random(4)
    for _ in range(26):
        x, y = r.uniform(-5, 5), r.uniform(3.4, 12)
        s_ = r.uniform(.10, .42)
        ball(_ash(1), None, (x, y, h(x, y)), (s_, s_ * .8, s_ * .7))
    for x, y in ((-2.0, 5.4), (2.35, 5.0), (1.2, 7.4)):
        K.tube("ded", [(x, y, h(x, y)), (x + .10, y, h(x, y) + .8), (x - .05, y, h(x, y) + 1.5)], .06, INK(), None, [1, .7, .2])
        for q in (-1, 1):
            K.tube("ded", [(x + .06, y, h(x, y) + .7 + .2 * q), (x + .3 * q, y, h(x, y) + 1.15 + .1 * q)], .025, INK(), None, [1, .3])
    FL = [(ball(K.pbr("t_flk", (.40, .37, .28), .98), None, (0, 0, 0), (r.uniform(.012, .028), r.uniform(.012, .028), .006)), r.uniform(-3.5, 3.5), r.uniform(1., 7), r.random(), r.uniform(0, 6)) for _ in range(170)]
    b = T0.burghi()
    ball(_ash(), bpy.data.objects["b_head"], (0, .03, .50), (.21, .21, .08))
    MD = ball(_ash(), None, (0, 2.75, .0), (.62, .52, .26))
    RK = ball(_ash(1), None, (0, 0, 0), (.24, .18, .16))
    ST = [(ball(_ash(), None, (0, 0, -9), r.uniform(.018, .035)), r.random(), r.uniform(-.03, .03)) for _ in range(40)]
    PL = V.lathe("pil", [(.34, 0), (.18, .10), (.05, .19), (0, .21)], _ash(), None, n=40)
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        for o, x, y, p, w in FL:
            f = (.10 * t + p) % 1
            o.location = (x + .25 * math.sin(2 * t + w), y, 3.6 - 3.8 * f)
            o.rotation_euler = (t + w, 1.3 * t, 0)
        up = ease(seg(u, .10, .24)) * (1 - ease(seg(u, .34, .42)))
        dr = seg(u, .56, .60)
        bu(T, t, lt, b, .02, 2.75, .20 * math.sin(1.2 * t), z=-.10, look=(.6 * up - .1, lerp(.0, -.6, max(up, dr))), wide=1.1, brow=1., tilt=.08 * math.sin(2 * t), nod=.10 * dr, arms=(lerp(1.2, 1.4, up), lerp(1.2, 2.2, up)), blink=lt - 1.)
        MD.scale = (.62 + .05 * math.sin(2 * t), .52, .26)
        RK.location = Vector((.72, 2.55, .10)).lerp(Vector((.72, 2.50, 1.18)), up)
        RK.rotation_euler = (0, .6 * up, 0)
        for o, p, dx in ST:
            f = (1.4 * lt + p) % 1
            if up > .3:
                o.location = (.72 + 2 * dx, 2.48, 1.05 - .9 * f)
            elif dr > 0:
                o.location = (.02 + dx, 2.36 - .12 * f, .62 - .5 * f * f)
            else:
                o.location = (0, 0, -9)
        g = seg(u, .60, .98)
        PL.location = (.02, 2.18, .02)
        PL.scale = (g + .001,) * 3
        dolly(u, (-.55, -.95, 1.35), (.35, -.75, 1.45), (.02, 3.0, .95), (.02, 3.0, .98), 26, (-.05, .05))
        return {}
    return anim


def s_search(S, T):
    """Three scholars on all fours in a row like a snail train, with magnifiers; Ziad ahead, lamp in hand; they turn over stones, listen at the ground; then the first one stops, the others run into him like dominoes; all magnifiers point at one spot."""
    P.air("grey44", 1.2)
    h = _dunes(5, (.4, 24), 1.4)
    r = random.Random(4)
    for _ in range(14):
        x, y = r.uniform(-5, 5), r.uniform(5.4, 12)
        s_ = r.uniform(.10, .42)
        ball(_ash(1), None, (x, y, h(x, y)), (s_, s_ * .8, s_ * .7))
    RK = K.empty("rkk", (1.75, 3.55, 0))
    for x, y, zz, a_, b_, c_ in ((-.36, .05, .42, .27, .30, .62), (-.62, .0, .14, .30, .30, .26), (.30, .10, .22, .24, .30, .38), (.66, .05, .10, .34, .30, .22), (.05, .32, .60, .40, .20, .42)):
        K.prim("ico_sphere", "rkk", _ash(1), RK, loc=(x, y, zz), rot=(.3 * x, .2 * zz, 2 * x), radius=1, subdivisions=2, scale=(a_, b_, c_))
    ball(INK(), RK, (.02, -.02, .22), (.07, .25, .30))
    GL_ = ball(glow("t_spt", (1, .66, .24), 1.6), RK, (.02, -.26, .24), .022)
    FK = [Z.folk(k, (0, 0, 0), 0, .80) for k in ("expert1", "curator", "clerk1")]
    MG = []
    for f in FK:
        V.lathe("pth", [(0, .40), (.13, .39), (.23, .33), (.285, .22), (.29, .13), (.345, .10), (.345, .08), (.28, .10)], CANV(), f.H, n=50)
        E = K.empty("mag", (0, 0, 0))
        ring(O.BRASS(), E, (0, 0, 0), .12, .014, (PI / 2, 0, 0))
        g = cyl(K.pbr("t_gls", (.80, .82, .62), .02, coat=1., alpha=.10), E, (0, 0, 0), .115, .008, (PI / 2, 0, 0))
        g.visible_shadow = False
        cyl(O.WOOD(1), E, (0, 0, -.20), .014, .17)
        MG.append(E)
    z = T0.ziad()
    LN = K.empty("lan", (0, 0, 0))
    ring(INK(), LN, (0, 0, .15), .05, .008, (PI / 2, 0, 0))
    for zz in (-.10, .10):
        cyl(INK(), LN, (0, 0, zz), .075, .02)
    cyl(glow("t_lan", (1, .66, .24), 3.), LN, (0, 0, 0), .055, .18)
    LL = K.light("POINT", (0, 0, 0), 22, (1, .70, .36), .06)
    LL.visible_glossy = False
    keylight(1.1, (0, 3.0, 1.4))

    def anim(t, lt, u):
        q = .62
        d = max(0, u - q) * lt / max(u, 1e-6)
        k = seg(u, .02, q)
        for i, f in enumerate(FK):
            x = lerp(-3.4, .72, k) - .82 * i
            bp = 0
            if d > 0 and i > 0:
                e = max(0, d - .12 * (i - 1))
                x += .22 * min(1, 5 * e)
                bp = .14 * math.exp(-4 * e) * math.sin(16 * e)
            w = math.sin(8 * t + 2 * i) * (d == 0)
            y = 3.35 + .12 * i
            f.R.location = (x, y, h(x, y) + .12 + bp * .5)
            f.R.rotation_euler = (.85, 0, PI / 2)
            f.pose(t + i, look=(0, .3), wide=1.1 + .35 * (d > 0), brow=.6 + .4 * (d > 0), yaw=.2 * w, nod=-.75, tilt=.10 * w + bp, lean=0, talk=.2, blink=(t + .8 * i) % 3 - 1, a=(.24, -.62, .82 + .06 * w), b=(-.24, -.50, .55 - .06 * w), bob=0)
            tg = Vector((x + .98, y - .50, .50))
            MG[i].location = tg.lerp(Vector((1.18 + .03 * i, 3.05 - .02 * i, .42 + .28 * i)), ease(min(1, max(0, 2.2 * d - .3 * i))))
            MG[i].rotation_euler = (0, .1 * w, .5)
        z.location = (lerp(-2.4, 1.05, k) - .1, 4.35, h(1, 4.35))
        zi(T, t, z, (.42, -.36, lerp(1.10, .92, d > 0), .1, .2), (-.24, -.28, 1.04, -.1, .1), 1, yaw=.45, pitch=.22, lean=.12, brows=.7 + .3 * (d > 0), blink=lt - .8)
        LN.location = z.location + Vector((.44, -.40, .84))
        LN.rotation_euler = (0, .12 * math.sin(4 * t), 0)
        LL.location = LN.location + Vector((0, -.12, 0))
        GL_.scale = (.022 * (1 + .4 * math.sin(9 * t)) * (d > 0) + .0001,) * 3
        dolly(u, (-.75, -1.05, 1.35), (.65, -.85, 1.35), (-.35, 3.4, .78), (.65, 3.4, .72), 25, (-.05, .05))
        return {}
    return anim


def s_guess(S, T):
    """Three curtains in a row like in a quiz show: behind the first a cardboard lion that roars, behind the second a crocodile with a bow tie, behind the third Burghi himself in a cape and mask, fists on his hips, cape blowing; a fan stands at his side."""
    P.air("sun44", 1.15)
    hb(O.WOOD(1), None, (0, 4.0, -.02), (4.6, 1.5, .06), bevel=.03)
    X_ = (-1.72, 0, 1.72)
    vm = [K.pbr("t_cv%d" % i, c, .85) for i, c in enumerate(((.50, .085, .025), (.055, .22, .15), (.62, .36, .060)))]
    CU = []
    c, d = np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, 1, 12))
    for i, x in enumerate(X_):
        for q in (-1, 1):
            hb(O.BRASS(), None, (x + q * .82, 4.0, 1.12), (.035, .035, 1.12), bevel=.01)
        hb(O.WOOD(1), None, (x, 4.0, 2.28), (.88, .08, .09), bevel=.02)
        for k in range(7):
            ball(glow("t_blb", (1, .74, .34), 2.), None, (x - .72 + .24 * k, 3.90, 2.28), .035)
        CU.append((K.mesh("cur", np.zeros((40 * 12, 3)), OK.grid(40, 12), vm[i], None), x, i))
    hb(PETR(), None, (0, 5.2, 1.3), (4.6, .05, 1.5), bevel=0)
    LI = K.empty("lio", (X_[0], 4.55, .04))
    lm = K.pbr("t_lio", (.72, .42, .10), .8)
    mm = K.pbr("t_man", (.40, .14, .030), .95, bump=1., bscale=20)
    ball(lm, LI, (0, .05, .42), (.30, .20, .42))
    for i in range(18):
        a = i * PI / 9
        ball(mm, LI, (.33 * math.cos(a), .0, 1.08 + .33 * math.sin(a)), (.13, .10, .13))
    LH = K.empty("lih", (0, -.08, 1.08), LI)
    ball(lm, LH, (0, 0, 0), (.27, .20, .26))
    ey1 = Eyes(LH, (0, -.18, .07), .95)
    ball(CREAM(), LH, (0, -.18, -.09), (.12, .07, .08))
    ball(INK(), LH, (0, -.25, -.04), (.04, .02, .028))
    MO = ball(K.pbr("t_mth", (.22, .025, .015), .6), LH, (0, -.23, -.15), (.07, .03, .05))
    CR = K.empty("cro", (X_[1], 4.55, .04))
    gm = K.pbr("t_cro", (.13, .27, .060), .7, bump=1.2, bscale=16)
    ball(gm, CR, (0, .05, .50), (.28, .22, .50))
    ball(gm, CR, (0, -.02, 1.14), (.22, .20, .19))
    UJ, LJ = K.empty("ujw", (0, -.12, 1.10), CR), K.empty("ljw", (0, -.12, 1.06), CR)
    ball(gm, UJ, (0, -.22, .03), (.15, .34, .07))
    ball(gm, LJ, (0, -.21, -.02), (.13, .31, .05))
    for i in range(6):
        for q in (-1, 1):
            K.prim("cone", "tth", CREAM(), UJ, loc=(q * .11, -.06 - .07 * i, -.045), rot=(PI, 0, 0), radius1=.018, radius2=.002, depth=.06, vertices=10)
    ey2 = Eyes(CR, (0, -.16, 1.30), .75)
    for q in (-1, 1):
        ball(S0.TOM(), CR, (q * .08, -.20, .88), (.08, .03, .055), (0, q * .25, 0))
    ball(MUST(), CR, (0, -.22, .88), .028)
    b = T0.burghi(cap=False)
    H_ = bpy.data.objects["b_head"]
    hb(S0.TOM(), H_, (0, -.262, .22), (.245, .012, .035), bevel=.010)
    for q in (-1, 1):
        ring(S0.TOM(), H_, (q * .108, -.300, .22), .088, .024, (PI / 2, 0, 0))
    a_, e_ = np.meshgrid(np.linspace(-1, 1, 20), np.linspace(0, 1, 20))
    CA = K.mesh("cap", np.zeros((400, 3)), OK.grid(20, 20), S0.TOM(), None)
    CA.modifiers.new("s", "SOLIDIFY").thickness = .010
    keylight(1.2, (0, 3.2, 1.5))

    def anim(t, lt, u):
        Q = (.08, .34, .60)
        for o, x, i in CU:
            k = ease(seg(u, Q[i], Q[i] + .10))
            X = x - .80 + (1.60 - 1.40 * k) * c
            A.put(o, np.stack([X, 4.02 + (.05 + .06 * k) * np.sin(2 * PI * 7 * c), 2.18 - 2.14 * d], -1).reshape(-1, 3))
        r1 = seg(u, .16, .20) * (1 - seg(u, .30, .34))
        LH.rotation_euler = (-.25 * r1, .06 * math.sin(20 * t) * r1, 0)
        MO.scale = (.07 + .03 * r1, .03, .02 + .08 * r1)
        ey1.put(look=(.2, .0), wide=1. - .4 * r1, blink=lt - .8, brow=-.8)
        r2 = seg(u, .42, .46)
        s_ = abs(math.sin(9 * t)) * r2 * (1 - seg(u, .56, .6))
        UJ.rotation_euler, LJ.rotation_euler = (-.55 * s_, 0, 0), (.30 * s_, 0, 0)
        ey2.put(look=(.2, 0), wide=.9, blink=lt - 2., brow=.4)
        r3 = seg(u, .68, .74)
        bu(T, t, lt, b, X_[2], 4.45, 0, z=.06 + .10 * abs(math.sin(PI * r3)), look=(0, .3), wide=.75, brow=-.8, tilt=.0, nod=-.12, arms=(.85, .85), blink=9)
        A.put(CA, np.stack([X_[2] + .16 * a_ + (.35 * a_ + .55) * e_ + .05 * np.sin(6 * e_ - 9 * t) * e_, 4.62 + .10 * np.sin(5 * e_ - 8 * t + 2 * a_) * e_ + .1 * e_, 1.02 - .62 * e_ + .22 * np.sin(3 * e_ - 7 * t) * e_ + .10 * e_], -1).reshape(-1, 3))
        x = lerp(-1.15, 1.25, ease(seg(u, .20, .78)))
        dolly(0, (x * .75, -.55, 1.45), (0, 0, 0), (x, 4.2, 1.15), (0, 0, 0), 28)
        return {}
    return anim


def s_crack(S, T):
    """Into the crack: dark, warm; there a tiny hammock of silk, a thimble as a stove, a calendar with one line; on the hammock the small spider with a scarf lifts one leg very shyly: hello; a ray of lamp light falls on it; outside the scholars' giant eyes."""
    P.air("nit44", .85)
    r = random.Random(5)
    for q in (-1, 1):
        for i in range(16):
            ball(_ash(1), None, (q * r.uniform(1.75, 2.5), r.uniform(1.4, 5.5), r.uniform(-.6, 3.2)), (r.uniform(.5, .95),) * 3)
    for i in range(12):
        ball(_ash(1), None, (r.uniform(-2, 2), r.uniform(2, 5.5), -.55 + r.uniform(-.1, .1)), (.8, .7, .55))
    hb(_ash(1), None, (0, 6.4, 1.5), (4, .1, 3), bevel=0)
    cyl(glow("t_gap", (.60, .54, .36), .8), None, (.55, 6.25, 1.75), .72, .02, (PI / 2, 0, 0), n=60)
    EY = []
    for q in (-1, 1):
        E = K.empty("gey", (.55 + q * .30, 6.1, 1.75))
        ball(CREAM(), E, (0, 0, 0), (.27, .08, .27))
        p = ball(INK(), E, (0, -.08, 0), (.11, .03, .11))
        EY.append((E, p))
    sp = Spider()
    sm = K.pbr("t_slk", (.86, .80, .60), .3, coat=.5, emit=(1, .85, .5), es=.12)
    HM = []
    n = 26
    for i in range(9):
        HM.append((K.tube("ham", [(0, 0, 0)] * n, .007, sm, None), (i - 4) / 4))
    CX = [K.tube("hmx", [(0, 0, 0)] * 9, .005, sm, None) for _ in range(12)]
    TH = K.empty("tmb", (1.02, 2.75, .02))
    V.lathe("tmb", [(.17, 0), (.15, .22), (.10, .29), (0, .30)], O.BRASS(), TH, n=40)
    ball(glow("t_fir", (.9, .22, .03), 1.), TH, (0, -.15, .08), (.055, .03, .055))
    LF = K.light("POINT", (1.0, 2.35, .25), 9, (1, .55, .22), .08)
    LF.visible_glossy = False
    CA = K.empty("cal", (-1.10, 2.95, 1.0))
    hb(CREAM(), CA, (0, 0, 0), (.17, .01, .20), (0, -.08, 0), .004)
    hb(S0.TOM(), CA, (.012, -.004, .17), (.17, .012, .035), (0, -.08, 0), .004)
    for i in range(4):
        hb(INK(), CA, (-.09 + .05 * i, -.014, .02), (.006, .003, .06), (0, -.08, 0), 0)
    LP = K.light("SPOT", (-.9, 1.0, 3.2), 240, (1, .84, .54), .1)
    LP.data.spot_size, LP.data.spot_blend = .55, .7
    LP.visible_glossy = False
    LP.rotation_euler = (Vector((.0, 2.9, .75)) - Vector((-.9, 1.0, 3.2))).to_track_quat("-Z", "Y").to_euler()
    keylight(.75, (0, 2.6, 1.0))

    def anim(t, lt, u):
        sw = .06 * math.sin(1.3 * t)

        def H_(x, v):
            return Vector((x + sw * (1 - x * x), 2.85 + .26 * v * (1 - .55 * x * x) + .02 * math.sin(3 * x), .92 - .42 * (1 - (x / 1.02) ** 2) + .10 * v * v * (1 - x * x)))
        for o, v in HM:
            A.pts(o, [H_(x, v) for x in np.linspace(-1.02, 1.02, n)])
        for i, o in enumerate(CX):
            x = -.85 + 1.7 * i / 11
            A.pts(o, [H_(x, v) for v in np.linspace(-1, 1, 9)])
        wv = ease(seg(u, .34, .44))
        pk = ease(seg(u, .08, .26))
        sp.put(t, (sw, 2.82, lerp(.38, .50, pk)), .12 * math.sin(1.1 * t), look=(-.2 * (1 - wv), lerp(-.3, .25, pk)), wide=lerp(.7, 1.12, pk), blink=lt - 1.1, brow=.9, step=0, wave=wv, s=1.05)
        LF.data.energy = 9 + 2 * math.sin(13 * t) * math.sin(5 * t)
        for i, (E, p) in enumerate(EY):
            E.scale = (1, 1, .05 if (t + .02 * i) % 2.7 < .12 else 1)
            p.location = (.06 * math.sin(1.2 * t), -.08, -.08)
        dolly(u, (-.45, -.75, 1.25), (.20, .25, .95), (.05, 3.0, .82), (.02, 3.0, .74), 28, (-.05, .04))
        return {}
    return anim


def s_notme(S, T):
    """Burghi with both claws up: he turns his pockets out, shows the empty taxi, the trip book: page after page: not one spider; the spider sits on his cap behind him and looks over the edge with its big eyes; Dusty points at it."""
    P.air("grey44", 1.2)
    h = _dunes(7, (.4, 24), 1.3)
    tx = Taxi(1.)
    b = T0.burghi()
    sp = Spider()
    du = Dusty()
    BK = K.empty("bok", (0, 0, 0))
    hb(S0.TOM(), BK, (0, 0, 0), (.30, .02, .20), bevel=.008)
    hb(CREAM(), BK, (0, -.02, 0), (.28, .015, .18), bevel=.004)
    PG = []
    c, d = np.meshgrid(np.linspace(0, 1, 14), np.linspace(-1, 1, 5))
    for i in range(5):
        PG.append(K.mesh("pag", np.zeros((70, 3)), OK.grid(14, 5), CREAM(), BK))
    r = random.Random(2)
    for q in (-1, 1):
        for i in range(5):
            hb(INK(), BK, (q * .14, -.037, .12 - .055 * i), (r.uniform(.06, .10), .002, .006), bevel=0)
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        tx.put(t, (.85, 4.3, h(.85, 4.3) + .30), .5, 0, 0, .04, spin=0, km=0, puff=False, speed=0)
        sh = seg(u, .02, .10) * (1 - seg(u, .34, .42))
        w = math.sin(10 * t) * sh
        bk = seg(u, .44, .52)
        bu(T, t, lt, b, -.32, 2.62, lerp(.0, .25, bk), z=.0, look=(.2 * math.sin(3 * t) * sh + .1, lerp(.1, -.5, bk)), wide=1.15, brow=1., tilt=.05 * w, arms=(lerp(1.2, 2.45, sh) + .1 * w + .35 * bk, lerp(1.2, 2.45, sh) - .1 * w + .45 * bk), blink=lt - 1.)
        BK.location = (-.05, 2.10, lerp(-.4, 1.02, ease(bk)))
        BK.rotation_euler = (-.35, 0, .1)
        for i, o in enumerate(PG):
            f = ease(seg(u, .56 + .06 * i, .64 + .06 * i))
            a = PI * f
            X = .27 * c * math.cos(a)
            A.put(o, np.stack([X, -.04 - .002 * i - .27 * c * math.sin(a) - .03 * np.sin(PI * c) * math.sin(a), .17 * d], -1).reshape(-1, 3))
        p = seg(u, .20, .32)
        hx, hz = -.32, 1.62
        sp.put(t, (hx + .02, 2.72, lerp(hz - .30, hz, ease(p)) - .02), .1, look=(.3 * math.sin(1.5 * t), -.4), wide=1.1, blink=lt - 1.5, brow=.6, step=0, wave=seg(u, .74, .80), s=.52)
        du.put(t, (1.55, 3.1, h(1.55, 3.1)), -.45, look=(-.7, .5), wide=.55, brow=.4, blink=(t % 2.4) - .4, jaw=.10, step=0, arm=.95 * seg(u, .40, .50), s=1.15)
        dolly(u, (.55, -1.15, 1.55), (-.35, -.95, 1.60), (.12, 3.0, 1.22), (.12, 3.0, 1.28), 26, (.05, -.05))
        return {}
    return anim


def s_silk(S, T):
    """Flight: high over the glittering evening sea the small spider hangs on one single long silver thread, rocks, its scarf blows; under it whole ships go by; the air itself, pale, a friendly breath with round cheeks, carries the thread on its hand; Ziad and Burghi wave from the taxi."""
    P.air("sun44", 1.25)
    sea = Sea(SEA44(1), z=-1.6)
    c = clouds(12, 89, box_=((-9, 9), (9, 22), (.5, 5)), col=(.70, .46, .20))
    sp = Spider()
    sm = K.pbr("t_slk2", (.94, .86, .62), .2, coat=1., emit=(1, .88, .55), es=.9)
    TH = [K.tube("slk", [(0, 0, 0)] * 40, .0065 - .001 * i, sm, None) for i in range(3)]
    am = K.pbr("t_air", (.90, .78, .52), .6, alpha=.17, emit=(1, .80, .46), es=.10)
    AI = K.empty("air", (0, 0, 0))
    for p, s_ in (((0, 0, 0), (.95, .5, .78)), ((-.62, -.15, -.22), (.42, .35, .36)), ((.62, -.15, -.22), (.42, .35, .36)), ((0, .1, .55), (.62, .4, .42))):
        o = ball(am, AI, p, s_)
        o.visible_shadow = False
    ey = Eyes(AI, (0, -.52, .16), 1.25)
    MO = ring(S0.LEATHER(), AI, (0, -.56, -.28), .085, .020, (PI / 2, 0, 0))
    r = random.Random(4)
    wm = K.pbr("t_wnd", (.94, .84, .58), .6, alpha=.35, emit=(1, .82, .48), es=.4)
    WD = [(K.tube("wnd", [(0, 0, 0)] * 14, .009, wm, None, [.1] + [1] * 12 + [.1]), r.uniform(-.7, .9), r.random(), r.uniform(-.5, .5)) for _ in range(9)]
    tx = Taxi(.62)
    b, z = T0.burghi(), T0.ziad()
    b.parent = z.parent = tx.E
    SHP = rowboat((1.2, 11, -1.5), .4, 1.2, (.05, .17, .14))
    cyl(O.WOOD(1), SHP, (0, 0, 1.1), .035, 1.9)
    K.mesh("sal", [(.05, 0, .55), (.05, 0, 1.95), (.95, .1, .60)], [(0, 1, 2)], CREAM(), SHP)
    keylight(1.2, (0, 3.0, 1.8))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        px = lerp(-.55, .85, ease(u)) + .10 * math.sin(1.1 * t)
        pz = .95 + .18 * math.sin(1.4 * t) + .25 * u
        sp.put(t, (px, 2.85, pz), .15 * math.sin(.9 * t), look=(.3, .2 * math.sin(t)), wide=1.1, blink=lt - 1.1, brow=.8, step=0, wave=.0, s=.78, hang=.85)
        for i, o in enumerate(TH):
            A.pts(o, [(px + (1.25 + .25 * i) * f ** 1.3 + .10 * math.sin(4 * f + 2.4 * t + i) * f, 2.88 + .25 * i * f, pz + .32 + (1.55 - .22 * i) * f - .25 * f * f + .05 * math.sin(7 * f - 3 * t + i) * f) for f in np.linspace(0, 1, 40)])
        AI.location = (px - 2.0 + .06 * math.sin(1.2 * t), 3.9, pz + .55)
        AI.rotation_euler = (0, .06 * math.sin(1.4 * t), .45)
        AI.scale = (.82 * (1 + .03 * math.sin(3 * t)),) * 3
        ey.put(look=(.7, -.1), wide=.8, blink=lt - 1.7, brow=.5)
        MO.scale = (1 + .2 * math.sin(5 * t),) * 3
        for o, zz, p, y in WD:
            f = (.45 * lt + p) % 1
            x0 = px - 1.3 + 2.6 * f
            A.pts(o, [(x0 + .55 * q, 3.2 + y, pz + .45 + .5 * zz + .05 * math.sin(6 * q + 5 * t + 9 * p)) for q in np.linspace(0, 1, 14)] if .05 < f < .95 else [(0, 0, -9)] * 14)
        tx.put(t, (lerp(2.6, 1.95, u), 6.2, 1.15 + .06 * math.sin(1.7 * t)), .35, 0, .05 * math.sin(1.2 * t), .22, km=0, puff=True, speed=1.4)
        w = math.sin(7 * t)
        bu(T, t, lt, b, -.33, -.12, 0, z=.13, look=(-.5, -.1), wide=1.1, brow=.8, tilt=.08 * w, arms=(2.6 + .25 * w, 1.4), blink=lt - 1.)
        z.location, z.rotation_euler = (.37, -.10, .14), (0, 0, 0)
        zi(T, t, z, (.42, -.20, 1.52 + .05 * w, .25 * w, .9), (-.24, -.30, 1.04, -.1, .1), 1, yaw=-.45, brows=.9, blink=lt - .8)
        SHP.location = (1.6 - .8 * u, 12, -1.45 + .05 * math.sin(t))
        dolly(u, (-.45, -1.35, 1.35), (.35, -1.15, 1.65), (.05, 3.6, 1.32), (.30, 3.6, 1.55), 25, (-.06, .05))
        return {}
    return anim
