"""FILM 44, scene 9: where is the house?

Lines: 0 B he whispers: I want to go home! | 1 Z go on, straight ahead! for the Earth is a ball! | 2 B a day and a half of driving! and my wheel is smoking! | 3 Z thirty-four hours... and he went round the whole Earth! | 4 B we've arrived! this is your address... but where is the house?! | 5 Z of the island nothing is left... but one third. | 6 B and where did the two thirds go?! | 7 Z they fell into the empty space the volcano had left! | 8 B don't be sad, my friend... I'll drive you round once more!"""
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
SOURCES = [(3, 3, "Nautilus"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_whisper)), dict(t0=w(1) - .3, f=live(s_ahead)), dict(t0=w(2) - .3, f=live(s_wheel)), dict(t0=w(3) - .3, f=live(s_clock)),
            dict(t0=w(4) - .3, f=live(s_address)), dict(t0=w(5) - .3, f=live(s_third)), dict(t0=w(6) - .3, f=live(s_seek)), dict(t0=w(7) - .3, f=live(s_fall)),
            dict(t0=w(8) - .3, f=live(s_hug))]


def _rock(E, m, n=60, k=40, r=1., h=1., seed=0, cut=None):
    """A third of a volcano: a cone sliced open by one tall cliff on its +x side."""
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    R_ = r * (1 - q) ** .75 * (1 + .10 * np.sin(5 * a + seed) + .05 * np.sin(11 * a + 2 * seed))
    x, y, z = R_ * np.cos(a), R_ * np.sin(a), h * q ** 1.1
    if cut is not None:
        x = np.minimum(x, cut + .05 * np.sin(7 * y / r + seed) + .04 * np.sin(17 * z / h))
    return K.mesh("rck", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(n, k), m, E)


def _island(loc=(0, 0, 0), s=1.):
    """What is left: one green slope, one naked striped cliff."""
    E = K.empty("rst", loc)
    E.scale = (s,) * 3
    _rock(E, K.pbr("t_rsg", (.095, .15, .050), .95, bump=1., bscale=6, col2=(.17, .11, .055), cscale=1.2), r=1.5, h=1.55, seed=1, cut=.22)
    st = [K.pbr("t_rs%d" % i, c, .9, bump=.9, bscale=14) for i, c in enumerate(((.34, .14, .055), (.13, .070, .045), (.46, .27, .10), (.22, .10, .050)))]
    for i in range(11):
        zz = .02 + .125 * i
        w = 1.42 * (1 - (zz / 1.55) ** .9) ** .75
        hb(st[i % 4], E, (.20 + .02 * math.sin(3 * i), 0, zz + .06), (.05, max(.05, w * .93), .064), bevel=.01)
    return E


def s_whisper(S, T):
    """The small Sound stands on the bonnet, on tip toe at Burghi's ear nail, hands round his mouth; Burghi bends down to him, one eye wide, one small; tiny rings tickle the nail; he wipes a tear of oil from his eye."""
    P.air("sun44", 1.1)
    sea, c = Sea(), clouds(9, 41, col=(.70, .46, .20))
    tr = Trip(T)
    WM = K.pbr("t_wav", (1, .84, .52), .5, alpha=.45, emit=(1, .72, .34), es=.9)
    RG = [ring(WM, None, (0, 0, -9), 1., .06) for _ in range(4)]
    TE = ball(K.pbr("t_oil", (.05, .035, .015), .05, coat=1.), None, (0, 0, -9), (.030, .022, .042))
    keylight(1.2, (0, 2.8, 1.5))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        w = seg(u, .16, .24)
        tr.put(t, lt, (.0, 3.1, .35), .08, 0, .03 * math.sin(1.2 * t), .22, km=20600, speed=1.4, bm=dict(loc=(-.02, -.56, 1.04 + .10 * w), s=.27, yaw=-.7 * w, look=(-.5 * w, .5), wide=.8, brow=1., jaw=.15 + .12 * w * abs(math.sin(9 * t)), amp=.35, arms=(1.3 * w, 1.3 * w), blink=lt - 1.3),
               b=dict(look=(.6, -.4), wide=1.05, brow=1., tilt=.24 * w, nod=.10 * w, arms=(1.2, 1.5)), zk=dict(yaw=-.45, brows=.6), zl=(.24, -.24, 1.04, .1, .2))
        for i, o in enumerate(RG):
            f = (1.5 * lt + i / 4) % 1
            o.location = (-.06 - .12 * f, 2.52 + .10 * f, 1.68 + .05 * f) if w > .9 else (0, 0, -9)
            o.scale = (.02 + .055 * f,) * 3
            o.rotation_euler = (0, PI / 2, .6)
        d = max(0, u - .72) * lt / max(u, 1e-6)
        TE.location = (-.42, 2.68, 1.62 - .16 * d - .4 * max(0, d - .6) ** 2) if 0 < d < 1.8 else (0, 0, -9)
        dolly(u, (.50, -.45, 1.70), (-.15, -.35, 1.72), (-.02, 2.9, 1.52), (-.08, 2.9, 1.56), 29, (.05, -.05))
        return {}
    return anim


def s_ahead(S, T):
    """Over a small round Earth the taxi drives on and on, straight ahead; day and night take turns on her nose; continents pass by below, camels, ice, forest as small tufts; she comes back to where she started; the road is a yellow ribbon."""
    P.air("spc44", 1.25)
    stars(260, 42)
    ea = Earth(1.9, (0, 5.0, -.55))
    PI_ = K.empty("piv", (0, 5.0, -.55))
    tx = Taxi(.40)
    tx.E.parent = PI_
    b, z = T0.burghi(), T0.ziad()
    sc = K.empty("crw", (0, 0, 0), tx.E)
    b.parent, z.parent = sc, sc
    K.tube("rod", [(2.0 * math.sin(a), 0, 2.0 * math.cos(a)) for a in np.linspace(0, 2 * PI, 90)], .030, glow("t_rod", (1, .60, .12), .8), ea.E)
    r = random.Random(4)
    gm = K.pbr("t_tre", (.07, .19, .045), .8)
    for i in range(40):
        a = r.uniform(0, 2 * PI)
        w = r.choice((-1, 1)) * r.uniform(.12, .5)
        p = Vector((math.sin(a) * math.cos(w), math.sin(w), math.cos(a) * math.cos(w))) * 1.92
        E = K.empty("tre", p, ea.E)
        E.rotation_euler = p.to_track_quat("Z", "Y").to_euler()
        K.prim("cone", "tre", (gm, CREAM(), MUST())[i % 3], E, loc=(0, 0, .07), radius1=.05, radius2=.004, depth=.17, vertices=14)
    SU = ball(glow("t_su2", (1, .62, .20), 1.2), None, (0, 0, 0), .55)
    keylight(1.2, (0, 3.4, 1.8))

    def anim(t, lt, u):
        ea.E.rotation_euler = (0, 1.55 * lt, 0)
        PI_.rotation_euler = (0, 0, 0)
        hp = .03 * abs(math.sin(7 * t))
        tx.put(t, (0, 0, 2.18 + hp), PI / 2 + PI, .04 * math.sin(5 * t), .03 * math.sin(4 * t), .35, km=22000 + int(900 * lt), puff=True, speed=2.)
        bu(T, t, lt, b, -.33, -.12, 1.0 * math.sin(1.1 * t) + .9, z=.13, look=(.3, .1), wide=1., brow=.6, tilt=.10 * math.sin(4 * t), arms=(2.0, 1.4), blink=lt - 1.)
        z.location, z.rotation_euler = (.37, -.10, .14), (0, 0, 1.0)
        zi(T, t, z, (.20, -.50, 1.42, .1, .1), (-.24, -.30, 1.04, -.1, .1), 1, yaw=.2, brows=.8, blink=lt - .8)
        a = -1.2 + 1.4 * lt
        SU.location = (4.6 * math.sin(a), 9 + 3 * math.cos(a), 1.2 + 2.2 * math.cos(a))
        dolly(u, (-.65, -1.0, 2.0), (.55, -1.2, 2.3), (0, 4.6, 1.22), (0, 4.6, 1.30), 26, (-.05, .05))
        return {}
    return anim


def s_wheel(S, T):
    """The left wheel glows and smokes like a pancake pan: Burghi hangs head down over the board, blows, pours his tea on it: hiss; the steam wraps him; when it lifts, he has a perfectly fried egg on his claw."""
    P.air("sun44", 1.15)
    sea, c = Sea(), clouds(8, 43, col=(.70, .46, .20))
    tx = Taxi(1.)
    b = T0.burghi()
    PF = [Puffs(14, (.80, .66, .44), .75) for _ in range(3)]
    WL = K.empty("whx", (0, 0, 0))
    hot = glow("t_hot", (1, .20, .030), 1.3)
    ring(INK(), WL, (0, 0, 0), .24, .055, (0, PI / 2, 0))
    ring(hot, WL, (0, 0, 0), .175, .020, (0, PI / 2, 0))
    for k in range(6):
        cyl(O.BRASS(), WL, (0, .085 * math.cos(k * PI / 3), .085 * math.sin(k * PI / 3)), .014, .17, (PI / 2 - k * PI / 3, 0, 0))
    CU = V.lathe("cup", [(0, 0), (.05, 0), (.085, .11), (.077, .11), (.045, .012), (0, .012)], CREAM(), None, n=36)
    TE = K.tube("pou", [(0, 0, 0)] * 12, .018, K.pbr("t_tea", (.42, .13, .020), .05, coat=1.), None)
    EG = K.empty("egg", (0, 0, 0))
    V.lathe("egg", [(0, .012), (.10, .012), (.145, .004), (.15, 0), (0, 0)], CREAM(), EG, n=50, wave=.10, k=5)
    ball(MUST(), EG, (.01, 0, .018), (.050, .050, .032))
    keylight(1.2, (0, 2.6, 1.2))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q, e = .40, .74
        st = seg(u, q, q + .05) * (1 - seg(u, e - .04, e))
        tx.put(t, (.85, 3.35, .55 + .05 * math.sin(3 * t)), -.95, 0, .05 * math.sin(2.2 * t), .16, km=31000, puff=False, speed=0)
        WL.location = (-.42, 2.75, .62 + .05 * math.sin(3 * t))
        WL.rotation_euler = (8 * t, 0, -.95 + PI / 2)
        for i, p in enumerate(PF):
            on = u < e if i == 0 else st > 0
            p.put(t, (-.42 + .18 * (i - 1) * (i > 0), 2.68, .80) if on else (0, 0, -9), (.12 * (i - 1), -.15, .85), .10 + .14 * st)
        po = seg(u, q - .10, q - .02) * (1 - seg(u, q + .12, q + .16))
        eg = seg(u, e, e + .03)
        up = ease(seg(u, e - .06, e + .02))
        bu(T, t, lt, b, -1.35, 2.75, 1.0 - .5 * up, z=.10, look=(.5 * (1 - up), -.7 + .6 * up), wide=.95 + .4 * eg, brow=.3 + .7 * eg, tilt=.25 * (1 - up), nod=.20 * (1 - up), arms=(1.2 + .8 * up, lerp(1.9, 2.0, up)), blink=lt - 1.)
        CU.location = (-.80, 2.62, 1.22) if u < e - .1 else (0, 0, -9)
        CU.rotation_euler = (0, 1.7 * po, 0)
        A.pts(TE, [(-.70 + .26 * (f ** .6), 2.64 + .06 * f, 1.24 - .46 * f * f) for f in np.linspace(0, 1, 12)] if po > .8 else [(0, 0, -9)] * 12)
        EG.location = (-.72, 2.42, 1.42 + .10 * abs(math.sin(6 * t)) * eg) if eg > 0 else (0, 0, -9)
        EG.rotation_euler = (.45, .1 * math.sin(6 * t), 0)
        dolly(u, (.45, -.95, 1.20), (-.65, -.80, 1.40), (-.45, 2.9, .92), (-.55, 2.9, 1.08), 27, (.06, -.05))
        return {}
    return anim


def s_clock(S, T):
    """A clock as big as a church window; between its hands the Earth hangs as a pendulum; the big hand runs nearly three rounds; Ziad stands on the pendulum's rod like on a swing and counts with his fingers; the last tick: the Sound's ring clicks shut round the Earth."""
    P.air("nit44", 1.25)
    stars(120, 44)
    CK = K.empty("ckk", (.55, 4.6, 1.75))
    cyl(PETR(), CK, (0, 0, 0), 1.42, .12, (PI / 2, 0, 0), n=100)
    ring(O.BRASS(), CK, (0, -.07, 0), 1.42, .07, (PI / 2, 0, 0))
    for i in range(12):
        s_ = .13 if i % 3 == 0 else .07
        hb(CREAM(), CK, (1.18 * math.sin(i * PI / 6), -.08, 1.18 * math.cos(i * PI / 6)), (.028, .012, s_), (0, i * PI / 6, 0), 0)
    HH = [K.empty("hnd", (0, -.62 - .05 * i, 0), CK) for i in range(2)]
    hb(MUST(), HH[0], (0, 0, .33), (.045, .012, .42), bevel=0)
    hb(S0.TOM(), HH[1], (0, 0, .50), (.030, .012, .62), bevel=0)
    cyl(O.BRASS(), CK, (0, -.66, 0), .06, .12, (PI / 2, 0, 0))
    ea = Earth(.46, (0, 0, 0))
    ea.E.parent = CK
    hp = [ea.hoop(w=w) for w in (.030, .018)]
    z = T0.ziad()
    ball(O.BRASS(), None, (-1.45, 3.3, -.04), (.62, .5, .09))
    keylight(1.25, (0, 3.0, 1.6))

    def anim(t, lt, u):
        g = ease(seg(u, .04, .80))
        HH[1].rotation_euler = (0, 2 * PI * 34 / 12 * g, 0)
        HH[0].rotation_euler = (0, 2 * PI * 34 / 24 * g, 0)
        CK.rotation_euler = (0, .05 * math.sin(2.6 * t), 0)
        ea.E.location = (0, -.10, 0)
        ea.E.rotation_euler = (.2, 0, -1.84 + 3.4 * g)
        a = 2 * PI * g
        for i, h in enumerate(hp):
            q = max(.03, a - .10 * i)
            ea.lay(h, min(PI - .03, q) if q < PI else max(.03, 2 * PI - q))
        k = seg(u, .80, .84)
        z.location = (-1.45, 3.3, .05)
        zi(T, t, z, (lerp(.44, .50, k), -.26, lerp(1.36, 1.58, k) + .04 * math.sin(5 * t), .2, .6), (-.20, -.40, 1.24 + .03 * math.sin(6 * t), .3, .5 + .4 * math.sin(6 * t)), 1, yaw=.55, pitch=-.10, brows=.8 + .2 * k, blink=lt - .8)
        dolly(u, (-.75, -1.3, 1.45), (.40, -1.05, 1.65), (-.05, 4.2, 1.50), (.05, 4.2, 1.56), 25, (-.05, .05))
        return {}
    return anim


def s_address(S, T):
    """A letter box stands on a pole in the open sea; Burghi compares the label on the suitcase with it, nods, sets the small Sound down... on water: plump! only bubbles; all around there is nothing but quiet water and some floating pumice; Burghi turns the letter box round."""
    P.air("grey44", 1.15)
    sea = Sea(amp=.7)
    cyl(O.WOOD(1), None, (.55, 3.0, .45), .045, 1.3)
    MB = K.empty("mbx", (0, 0, 0))
    hb(S0.TOM(), MB, (0, 0, .13), (.19, .26, .13), bevel=.03)
    cyl(S0.TOM(), MB, (0, 0, .24), .19, .52, (PI / 2, 0, 0))
    hb(INK(), MB, (0, -.265, .26), (.11, .01, .014), bevel=0)
    FL = K.empty("flg", (.20, .0, .22), MB)
    hb(MUST(), FL, (0, 0, .12), (.010, .018, .12), bevel=0)
    hb(MUST(), FL, (0, -.07, .20), (.010, .07, .045), bevel=0)
    K.mesh("mic", [(-.09, -.268, .05), (.09, -.268, .05), (0, -.268, .19)], [(0, 1, 2)], CREAM(), MB)
    r = random.Random(4)
    pm = K.pbr("t_pum", (.52, .42, .26), .98, bump=1.5, bscale=20)
    PM = [(ball(pm, None, (0, 0, 0), (r.uniform(.05, .16), r.uniform(.05, .12), r.uniform(.04, .08))), r.uniform(-4.5, 4.5), r.uniform(3.4, 11), r.uniform(0, 6)) for _ in range(46)]
    tx = Taxi(1.)
    b = T0.burghi()
    b.parent = tx.E
    bm = T0.Boom()
    BB = [(ball(K.pbr("t_bub", (.80, .86, .66), .03, coat=1., alpha=.25), None, (0, 0, -9), r.uniform(.02, .05)), r.uniform(-.2, .2), r.uniform(-.2, .2), r.random()) for _ in range(26)]
    keylight(1.15, (0, 2.8, 1.4))

    def anim(t, lt, u):
        q = .54
        d = max(0, u - q) * lt / max(u, 1e-6)
        sea.put(t, [(.05, 2.45, .9 * d, .06 * math.exp(-.6 * d), .15)] if d > 0 else [])
        MB.location = (.55, 3.0, 1.08)
        tr = seg(u, .86, .93)
        MB.rotation_euler = (0, .02 * math.sin(2 * t), .3 + 2 * PI * ease(tr))
        FL.rotation_euler = (-.9 + .9 * seg(u, .30, .34), 0, 0)
        for o, x, y, w in PM:
            o.location = (x + .05 * math.sin(.6 * t + w), y, sea.at(x, y) + .02)
            o.rotation_euler = (.1 * math.sin(t + w), .1 * math.sin(1.3 * t + w), w)
        tx.put(t, (-1.05, 3.35, .28 + .03 * math.sin(2 * t)), .85, 0, .03 * math.sin(1.4 * t), .05, km=39000, puff=False, speed=0)
        bu(T, t, lt, b, -.10, -.50, -.25 - .3 * seg(u, .5, .55), z=.13, look=(.6, -.3 - .3 * (d > 0)), wide=1.0 + .4 * (d > 0), brow=.6 + .4 * (d > 0), tilt=.10 * math.sin(2 * t), arms=(1.4, lerp(1.7, 2.3, seg(u, .84, .90))), blink=lt - 1.)
        a, e = Vector((-.40, 2.40, 1.0)), Vector((.05, 2.45, .15))
        k = ease(seg(u, .34, q - .06))
        p = a.lerp(e, k) + Vector((0, 0, .15 * math.sin(PI * k)))
        if d > 0:
            p.z = .15 - 1.6 * d if d < .5 else lerp(-.65, sea.at(.05, 2.45) - .10, ease(min(1, (d - .5) / .5)))
        bm.put(t, p, .28, -.1, look=(.2, .3 - .5 * (d > 0)), wide=1.05, brow=.9, jaw=.1, amp=.3, tilt=.1 * math.sin(3 * t) * (d > 0), blink=lt - 1.3)
        for o, x, y, w in BB:
            f = d - .1 - .8 * w
            o.location = (.05 + x, 2.45 + y, lerp(-.3, .10, f / .5)) if 0 < f < .5 else (0, 0, -9)
        dolly(u, (.65, -1.15, 1.45), (-.45, -1.05, 1.60), (-.05, 3.0, .92), (.0, 3.0, .98), 25, (.05, -.05))
        return {}
    return anim


def s_third(S, T):
    """Out of the haze the rest: a green slope, a naked cliff, sliced as if with a cake knife; beside it in the air, as a thin golden outline, the island as it used to be, three peaks; the outline of two of them crumbles into dust; Ziad draws it with his finger."""
    P.air("grey44", 1.2)
    sea = Sea(amp=.7)
    _island((-.55, 8.2, -.12), 1.55)
    gm = glow("t_out", (1, .60, .16), 1.2)
    OL = [(-2.9, 0), (-2.0, 1.0), (-1.05, 2.5), (-.7, 2.45), (-.2, 1.35), (.35, 1.1), (.85, 1.62), (1.15, 1.58), (1.65, .85), (2.1, .75), (2.5, 1.15), (2.75, 1.10), (3.4, .35), (3.9, 0)]
    r = random.Random(4)
    DT = []
    tot = [0.]
    for (x0, z0), (x1, z1) in zip(OL, OL[1:]):
        tot.append(tot[-1] + math.hypot(x1 - x0, z1 - z0))
    for i in range(260):
        s_ = tot[-1] * i / 259
        j = max(k for k in range(len(tot) - 1) if tot[k] <= s_ + 1e-9)
        f = min(1, (s_ - tot[j]) / (tot[j + 1] - tot[j]))
        x, zz = lerp(OL[j][0], OL[j + 1][0], f), lerp(OL[j][1], OL[j + 1][1], f)
        DT.append((ball(gm, None, (0, 0, -9), .032), x, zz, i / 259, r.uniform(-.3, .3), r.uniform(0, .5)))
    MS = [ball(K.pbr("t_mst2", (.55, .50, .34), 1., alpha=.10), None, (0, 0, -9), (2.6, .5, .5)) for _ in range(6)]
    for o in MS:
        o.visible_shadow = False
    z = T0.ziad()
    hb(MUST(), None, (-1.55, 2.9, -.02), (.75, .55, .06), bevel=.04)
    keylight(1.15, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        g = seg(u, .10, .52)
        d0 = max(0, u - .62) * lt / max(u, 1e-6)
        for o, x, zz, p, vx, w in DT:
            if p > g:
                o.location = (0, 0, -9)
                continue
            f = max(0, d0 - w) if x > -.42 else 0
            zc = zz - .9 * f * f
            o.location = (.55 + x + vx * f, 7.0, zc) if zc > 0 or f == 0 else (0, 0, -9)
        for i, o in enumerate(MS):
            o.location = (-6 + 3.2 * i + (2.5 + .4 * i) * u, 6.0 + .3 * i, .35 + .25 * (i % 3))
        z.location = (-1.55, 2.9, .04)
        i = min(len(OL) - 1.001, g * (len(OL) - 1))
        j = int(i)
        hx, hz = lerp(OL[j][0], OL[j + 1][0], i - j), lerp(OL[j][1], OL[j + 1][1], i - j)
        zi(T, t, z, (.42 + .035 * hx, -.14, 1.18 + .16 * hz, .1, .05), (-.24, -.28, 1.04, -.1, .1), 1, yaw=.45, brows=.4, blink=lt - .8)
        dolly(u, (-.75, -1.35, 1.45), (.35, -1.15, 1.60), (-.10, 4.5, 1.32), (.05, 4.5, 1.36), 25, (-.05, .05))
        return {}
    return anim


def s_seek(S, T):
    """Burghi goes down in a brass diving bell with a window: down there no ground, only dark blue-green; fish look in; he shines his lamp to the left, to the right; the light finds no floor; a puzzled octopus shrugs with all eight shoulders."""
    P.air("nit44", .95)
    r = random.Random(5)
    m = K.pbr("t_whl", (.018, .085, .075), .9, bump=.6, bscale=3)
    for q in (-1, 1):
        for i in range(12):
            ball(m, None, (q * r.uniform(3.4, 4.6), r.uniform(5, 11), r.uniform(-3, 5)), (r.uniform(.8, 1.4),) * 3)
    BE = K.empty("dvb", (0, 0, 0))
    V.lathe("dvb", [(.78, 0), (.80, .06), (.74, .12)], O.BRASS(), BE, n=80)
    V.lathe("dvt", [(.74, 1.62), (.70, 1.80), (.48, 2.02), (.12, 2.10), (0, 2.10)], O.BRASS(), BE, n=80)
    for i in range(6):
        a = i * PI / 3 + .52
        cyl(O.BRASS(), BE, (.74 * math.cos(a), .74 * math.sin(a), .88), .035, 1.60)
    g = cyl(K.pbr("t_gls", (.72, .78, .58), .03, coat=1., alpha=.05), BE, (0, 0, .87), .71, 1.52, n=80)
    g.visible_shadow = False
    ring(O.BRASS(), BE, (0, 0, 2.18), .10, .025, (PI / 2, 0, 0))
    K.tube("chn", [(0, 0, 2.2), (0, 0, 9)], .025, INK(), BE)
    b = T0.burghi()
    b.parent = BE
    LP = K.empty("lpp", (0, 0, 0))
    V.lathe("lpp", [(.05, .16), (.06, .06), (.13, -.06), (.12, -.06), (0, .02)], S0.TOM(), LP, n=40)
    CO = V.lathe("con", [(.10, -.08), (1.15, -4.6)], K.pbr("t_con", (1, .84, .50), .5, alpha=.09, emit=(1, .74, .34), es=.35), LP, n=50)
    CO.visible_shadow = False
    fm = [K.pbr("t_fi%d" % i, c, .35, coat=.6) for i, c in enumerate(((.74, .22, .045), (.66, .46, .070), (.16, .36, .14)))]
    FI = []
    for i in range(9):
        E = K.empty("fsh", (0, 0, 0))
        ball(fm[i % 3], E, (0, 0, 0), (.17, .05, .10))
        K.mesh("ftl", [(.13, 0, 0), (.28, 0, .09), (.24, 0, 0), (.28, 0, -.09)], [(0, 1, 2, 3)], fm[i % 3], E)
        for q in (-1, 1):
            ball(CREAM(), E, (-.10, q * .040, .03), .026)
            ball(INK(), E, (-.115, q * .056, .03), .013)
        FI.append((E, r.uniform(-2.4, 2.4), r.uniform(2.6, 5.2), r.uniform(.1, 2.2), r.uniform(0, 6)))
    OC = K.empty("ocp", (0, 0, 0))
    om = K.pbr("t_ocp", (.62, .24, .075), .35, coat=.7, bump=.5, bscale=20)
    V.lathe("ocp", [(.0, .62), (.17, .57), (.25, .38), (.20, .16), (.24, .0), (0, -.02)], om, OC, n=60)
    ey = Eyes(OC, (0, -.20, .22), .85)
    AR = [K.tube("oca", [(0, 0, 0)] * 12, .065, om, OC, [1 - .075 * i for i in range(12)]) for _ in range(8)]
    BB = [(ball(K.pbr("t_bub", (.80, .86, .66), .03, coat=1., alpha=.25), None, (0, 0, -9), r.uniform(.02, .05)), r.uniform(-1.8, 1.8), r.uniform(2, 5), r.random()) for _ in range(40)]
    keylight(1.05, (0, 3.0, 1.3))

    def anim(t, lt, u):
        zz = lerp(2.0, .12, ease(seg(u, 0, .34))) + .04 * math.sin(1.5 * t)
        BE.location = (-.55, 3.4, zz)
        BE.rotation_euler = (0, .03 * math.sin(1.3 * t), 0)
        s_ = math.sin(2.2 * lt)
        bu(T, t, lt, b, 0, 0, .35 * s_, z=.10, look=(.6 * s_, -.5), wide=1.15, brow=.8, tilt=.12 * s_, arms=(1.4, 1.6), blink=lt - 1.)
        LP.location = (-.55 + .30 * s_, 2.55, zz + .55)
        LP.rotation_euler = (-.10, .55 * s_, 0)
        for E, x, y, h, w in FI:
            f = (.10 * t + w) % 1
            E.location = (lerp(3.4, -3.4, f), y, h + .12 * math.sin(2 * t + w))
            E.rotation_euler = (0, 0, .25 * math.sin(9 * t + w))
        k = ease(seg(u, .44, .58))
        sh = seg(u, .66, .72) * (1 - seg(u, .86, .92))
        OC.location = (lerp(3.2, 1.05, k), 3.1, .92 + .05 * math.sin(2 * t) + .05 * sh)
        ey.put(look=(-.6, .1 + .3 * sh), wide=1.05, blink=lt - 1.6, brow=.9 * sh)
        for i, o in enumerate(AR):
            a = i * PI / 4 + .2
            c_, d_ = math.cos(a), math.sin(a)
            A.pts(o, [(c_ * (.12 + .62 * f), d_ * (.10 + .30 * f) - .05, -.02 - .55 * f * (1 - 1.9 * sh * (f > .0)) + .10 * math.sin(5 * f + 3 * t + i) - .25 * sh * math.sin(PI * f)) for f in np.linspace(0, 1, 12)])
        for o, x, y, w in BB:
            f = (.35 * t + w) % 1
            o.location = (x + .06 * math.sin(6 * f + w), y, -.6 + 3.4 * f)
        dolly(u, (.65, -1.3, 1.55), (-.30, -1.2, 1.35), (.05, 3.3, 1.08), (.12, 3.3, 1.12), 25, (.05, -.05))
        return {}
    return anim


def s_fall(S, T):
    """Ziad's model on the table: a cardboard mountain stands on a balloon full of sand; he pulls the plug: the balloon hisses out the sand, gets thin, the mountain over it loses its hold, two thirds break off and sink into the hole, sea water runs over it; one third keeps standing."""
    P.air("grey44", 1.15)
    sea = Sea(amp=.5)
    hb(O.WOOD(1), None, (.55, 3.3, .20), (1.65, .75, .20), bevel=.04)
    for q in (-1, 1):
        hb(O.BRASS(), None, (.55 + q * 1.5, 3.3, .88), (.03, .55, .50), bevel=.01)
    c, d = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 26))
    gd = K.pbr("t_gnd", (.32, .19, .085), .95, bump=1., bscale=12)
    for x0, x1 in ((-1.46, -.62), (.95, 1.46)):
        hb(gd, None, (.55 + (x0 + x1) / 2, 3.35, .88), ((x1 - x0) / 2, .46, .47), bevel=.02)
    BA = ball(K.pbr("t_bln", (.78, .20, .035), .2, coat=1., alpha=.55, emit=(1, .30, .05), es=.25), None, (.70, 3.35, .82), (.74, .42, .40))
    BA.visible_shadow = False
    RF = hb(gd, None, (.70, 3.35, 1.30), (.80, .46, .055), bevel=.015)
    gr = K.pbr("t_grs", (.095, .16, .050), .95, bump=1., bscale=10)
    L_ = K.empty("mtl", (0, 0, 0))
    _rock(L_, gr, r=.60, h=.78, seed=1, cut=.16)
    hb(K.pbr("t_rs0", (.34, .14, .055), .9, bump=.9, bscale=14), L_, (.135, 0, .24), (.03, .36, .25), bevel=.01)
    MS = []
    for x, r_, h in ((.52, .46, .52), (1.08, .38, .36)):
        E = K.empty("mtr", (0, 0, 0))
        _rock(E, gr, r=r_, h=h, seed=x)
        MS.append((E, x))
    WT = K.mesh("wtt", np.zeros((60 * 26, 3)), OK.grid(60, 26), SEA44(), None)
    SN = Puffs(16, (.72, .48, .20), .8)
    PL = cyl(S0.TOM(), None, (0, 0, 0), .05, .10, (0, PI / 2, 0))
    z = T0.ziad()
    keylight(1.2, (0, 2.7, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        q = .20
        k = ease(seg(u, q, .56))
        f = seg(u, .44, .62) ** 2
        wv = ease(seg(u, .60, .84))
        BA.scale = (.74 * (1 - .15 * k), .42 * (1 - .3 * k), .40 * (1 - .82 * k))
        BA.location.z = .82 - .33 * k
        L_.location = (.0, 3.35, 1.34)
        RF.location = (.95, 3.35, 1.30 - .62 * f)
        RF.scale.x = .62
        RF.rotation_euler = (0, .12 * f, 0)
        for E, x in MS:
            E.location = (x + .06 * math.sin(40 * t) * (0 < f < 1) * .3, 3.35, 1.34 - .66 * f)
            E.rotation_euler = (0, (.25 if x < .8 else -.2) * f, 0)
        lv = lerp(.60, 1.40, wv)
        X = .55 + 1.46 * c
        A.put(WT, np.stack([X, 3.28 + .50 * d, (lv if wv > 0 else .1) + .02 * np.sin(6 * c + 4 * t) + .015 * np.sin(4 * d + 3 * t)], -1).reshape(-1, 3))
        SN.put(t, (2.10, 3.0, .75) if q < u < .56 else (0, 0, -9), (.9, -.3, .1), .10)
        pl = seg(u, q - .03, q + .03)
        PL.location = (2.12 + .35 * pl, 3.0 - .2 * pl, .75 + .3 * pl)
        z.location = (-1.65, 3.05, 0)
        zi(T, t, z, (lerp(.46, .56, wv), -.26, lerp(1.20, 1.02, k), .1, .7), (-.30, -.19, .98, 1.05, .35), 1, yaw=.6, pitch=.12, brows=.6, blink=lt - .8)
        dolly(u, (-.65, -1.15, 1.75), (.40, -1.0, 1.65), (.05, 3.2, 1.10), (.10, 3.2, 1.12), 26, (-.05, .05))
        return {}
    return anim


def s_hug(S, T):
    """Evening gold; the small Sound sits wet and tiny on the edge of the third; Burghi rolls up on his plank, wraps him in his petrol cap like in a nest, sets him on the front seat, clicks a belt round; the taxi takes off over the cliff into the sun."""
    P.air("sun44", 1.15)
    sea = Sea()
    _island((1.9, 7.4, -.12), 1.35)
    tr = Trip(T)
    NS = K.empty("nst", (0, 0, 0))
    V.lathe("nst", [(0, .02), (.22, .03), (.29, .12), (.27, .19), (.25, .18), (.24, .10), (0, .06)], PETR(), NS, n=60)
    ring(O.BRASS(), NS, (0, 0, .10), .285, .016)
    r = random.Random(3)
    DR = [(ball(K.pbr("t_drp", (.42, .40, .22), .05, coat=1.), None, (0, 0, -9), (.016, .016, .024)), r.uniform(-.2, .2), r.random()) for _ in range(14)]
    keylight(1.2, (0, 2.8, 1.5))

    def anim(t, lt, u):
        sea.put(t)
        up = ease(seg(u, .54, 1.))
        p0 = Vector((.0, 3.1 + .3 * up, .22 + .95 * up))
        tr.put(t, lt, tuple(p0), .12 + .25 * up, -.14 * up, .04 * math.sin(1.4 * t) - .06 * up, .06 + .28 * seg(u, .46, .60), km=40000, puff=u > .5, speed=1.8 * up, wob=.5, bm=dict(loc=(.02, -.60, 1.02), s=.24, look=(-.4 + .4 * up, .6), wide=.85 + .2 * up, brow=1., jaw=.05 + .15 * up, amp=.25, tilt=.06 * math.sin(22 * t) * (1 - seg(u, .30, .40)), arms=(.2, .2 + 1.2 * seg(u, .7, .8))),
               b=dict(look=(.5, -.4 + .4 * up), wide=.95, brow=.8, tilt=.12 * (1 - up), arms=(1.7, 2.0 - .3 * up)), zk=dict(yaw=-.45 * (1 - up), brows=.7))
        k = ease(seg(u, .12, .32))
        m = tr.x.E.matrix_basis
        NS.location = m @ Vector((.02, -.60, lerp(1.7, .985, k)))
        NS.rotation_euler = tr.x.E.rotation_euler
        NS.scale = (1.05,) * 3 if u > .10 else (.0001,) * 3
        for o, x, p in DR:
            f = (1.1 * lt + p) % 1
            o.location = m @ Vector((.02 + x, -.80, 1.25 - .5 * f * f)) if u < .45 else (0, 0, -9)
        dolly(u, (.55, -.85, 1.60), (-.45, -1.55, 1.35), (.0, 3.0, 1.32), (.10, 3.3, 1.85), 26, (.05, -.06))
        return {}
    return anim
