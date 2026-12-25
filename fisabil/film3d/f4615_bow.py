"""FILM 46, scene 15: nobody move (the last bow).

Lines: 0 B ladies and gentlemen! Dabdoub is not the strongest animal! | 1 Z but he is the most patient one! | 2 B he sleeps when the world gets hard... and wakes when the rain falls! | 3 Z and he is near you... in a green plant on an old wall! | 4 B take a drop of water and a microscope... perhaps he waves to you! | 5 Z Burghi... where is Dabdoub now? | 6 B he was on my hat! nobody move, all of you! | 7 Z there he is... he leads the band! | 8 Z follow us. in the next film a message from between the stars... that nobody understood!"""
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
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_strong)), dict(t0=w(1) - .3, f=live(s_patient)), dict(t0=w(2) - .3, f=live(s_world)), dict(t0=w(3) - .3, f=live(s_wall)),
            dict(t0=w(4) - .3, f=live(s_micro)), dict(t0=w(5) - .3, f=live(s_where)), dict(t0=w(6) - .3, f=live(s_still)), dict(t0=w(7) - .3, f=live(s_band)),
            dict(t0=w(8) - .3, f=live(s_signal))]


def _bulbs(n=24, r_=1.1, loc=(0, 4.5, 1.5)):
    """A ring of theatre bulbs; returns put(t)."""
    ON = [ball(glow("o_lon", (1, .72, .24), 1.1), None, (loc[0] + r_ * math.cos(2 * PI * i / n), loc[1], loc[2] + r_ * math.sin(2 * PI * i / n)), .05) for i in range(n)]

    def put(t):
        for i, o in enumerate(ON):
            o.scale = (.055 if (int(7 * t) + i) % 3 else .030,) * 3
    return put


def s_strong(S, T):
    """Grand finale: a ring of bulbs; a strong man's bar with two weights as large as wheels; Dabdoub under it, lifts... an inch, the bar bends, thinks better of it, uses it as a swing; Burghi explains and catches the bar."""
    P.air("tent46", 1.2)
    tent()
    pu = Public(56)
    bl = _bulbs(26, 1.30, (.30, 5.2, 1.65))
    d = Dab()
    BR = K.tube("bar", [(0, 0, 0)] * 12, .030, O.BRASS(), None)
    WT = []
    for q in (-1, 1):
        E = K.empty("wgt", (0, 0, 0))
        for i, r_ in enumerate((.34, .25)):
            cyl((INK(), S0.TOM())[i], E, (q * (.0 + .09 * i), 0, 0), r_, .09, (0, PI / 2, 0), n=60)
        cyl(CREAM(), E, (q * .145, 0, 0), .10, .02, (0, PI / 2, 0), n=40)
        WT.append(E)
    b = master()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        pu.put(t, .7, 1.)
        bl(t)
        k = ease(seg(u, .10, .30)) * (1 - ease(seg(u, .52, .60)))
        sh = .02 * math.sin(34 * t) * k
        z0 = .36 + .62 * k + sh
        be = .20 * k
        P_ = [(.62 + .82 * q, 3.35, z0 - be * q * q) for q in np.linspace(-1, 1, 12)]
        A.pts(BR, P_)
        for E, q in zip(WT, (-1, 1)):
            E.location, E.rotation_euler = P_[0 if q < 0 else -1], (0, q * .35 * k, 0)
        w = seg(u, .60, .70)
        d.put(t, (.62 + .14 * w * math.sin(3 * t), 3.32, .02 + .10 * w), -.05, up=lerp(.9, 1., k), look=(-.2, .1), wide=lerp(1., 1.4, k), brow=lerp(.5, 1.4, k), s=.80, wave=.2 + .8 * w, tilt=sh * 3 + .10 * w * math.sin(3 * t), blink=lt - 2.4, jaw=.8 * k)
        s = math.sin(4 * t)
        bu(T, t, lt, b, -.78, 3.15, .30, look=(.3 + .4 * seg(u, .2, .3), .1), wide=1.1, brow=.5, tilt=.06 * s, arms=(2.2 + .3 * s, 2.0 - .1 * s), blink=lt - 1.2)
        dolly(u, (-.45, .10, 1.15), (.25, .05, 1.40), (.0, 3.9, 1.12), (.0, 3.9, 1.18), 28, (-.05, .05))
        return {}
    return anim


def s_patient(S, T):
    """A chair in a corner of time: Dabdoub sits, spider threads come, dust, a plant grows through the chair, flowers, withers, snow, spring; he only blinks once; Ziad beside with a tea that gets cold, dozes off on his feet."""
    P.air("moss46", 1.15)
    ground()
    M_ = moss(14, 51)
    CH = K.empty("chr", (.62, 3.60, 0))
    hb(O.WOOD(1), CH, (0, 0, .42), (.42, .34, .04), bevel=.012)
    for x in (-.36, .36):
        for y in (-.28, .28):
            cyl(O.WOOD(1), CH, (x, y, .21 if y < 0 else .60), .030, .42 if y < 0 else 1.2)
    for i in range(3):
        hb(O.WOOD(1), CH, (0, .28, .72 + .18 * i), (.35, .016, .05), bevel=.01)
    d = Dab()
    VN = [(K.tube("vin", [(0, 0, 0)] * 14, .022, GREEN(i), None, [1.3] * 10 + [1., .7, .5, .3]), i) for i in range(4)]
    r = random.Random(5)
    FL = []
    for i in range(16):
        E = K.empty("flw", (0, 0, 0))
        for j in range(5):
            ball((MUST(), S0.TOM(), CREAM())[i % 3], E, (.040 * math.cos(1.257 * j), 0, .040 * math.sin(1.257 * j)), (.032, .012, .032))
        ball(LEATHER(), E, (0, -.012, 0), .02)
        FL.append(E)
    fr = K.pbr("o_fro", (.80, .84, .70), .9, sss=.4)
    SN = [(ball(fr, None, (r.uniform(-.1, 1.35), 3.55 + r.uniform(-.3, .3), .46 if i % 2 else 1.18), 1.), r.uniform(.05, .11)) for i in range(16)]
    SF = [(ball(fr, None, (0, 0, -9), .016), r.uniform(-2, 2.6), r.uniform(2.6, 5), r.random(), r.uniform(.5, 1.)) for _ in range(50)]
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, -.06), (.055, -.06), (.07, .06), (.06, .06), (.05, -.04)], S0.TOM(), CP, n=40)
    PF = Puffs(5, (.80, .76, .58), .10)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, E in enumerate(M_):
            E.rotation_euler.x = .04 * math.sin(t + i)
        g = ease(seg(u, .10, .42))
        fl = ease(seg(u, .36, .46)) * (1 - ease(seg(u, .56, .62)))
        sn = seg(u, .58, .72) * (1 - seg(u, .86, .94))
        for o, i in VN:
            x0 = .62 + (-.40, .40, -.30, .34)[i]
            pts_ = [(x0 + .10 * math.sin(7 * f * g + 2 * i), 3.32 + .10 * math.cos(7 * f * g + 2 * i) + (.45 if i > 1 else 0), 1.35 * f * g - .02) for f in np.linspace(0, 1, 14)]
            A.pts(o, pts_)
            for j in range(4):
                E = FL[4 * i + j]
                E.location = Vector(pts_[4 + 3 * j]) + Vector((0, -.05, 0))
                E.scale = (fl + .001,) * 3
        for o, q in SN:
            o.scale = (q * sn + .0005, q * sn + .0005, q * .5 * sn + .0005)
        for o, x, y, p, v in SF:
            f = (.45 * v * t + p) % 1
            o.location = (x + .1 * math.sin(3 * t + 6 * p), y, 3. - 3 * f) if .56 < u < .88 else (0, 0, -9)
        d.put(t * .5, (.62, 3.52, .46), -.08, up=.95, wave=0., look=(-.1, .05), wide=.95, brow=.2, s=.66, blink=u * 12 - 9.)
        z.location = (-.85, 3.3, 0)
        q = ease(seg(u, .56, .74))
        c = Vector(z.location) + Vector((.34, -.36, 1.10 - .04 * q))
        CP.location, CP.rotation_euler = c, (0, .35 * q, 0)
        PF.put(.6 * t, c + Vector((0, 0, .08)), (0, 0, .4), .07 * (1 - seg(u, .1, .3)))
        zi(T, t, z, (.32, -.32, 1.08 - .04 * q, .1, .2), (-.24, -.26, 1.0, -.1, .3), 1, yaw=lerp(.45, .1, q), pitch=.28 * q, tilt=.10 * q + .02 * math.sin(2 * t), lean=.05 * q, brows=lerp(.8, .1, q), blink=lt - 1.1 if u < .6 else 0.)
        dolly(u, (-.35, .10, 1.40), (.25, .45, 1.20), (.0, 3.8, 1.10), (.12, 3.7, 1.02), 28, (.04, -.04))
        return {}
    return anim


def s_world(S, T):
    """A stage of cardboard: the world gets hard: a paper sun with teeth, paper clouds with fists... then thunder, the bear closes a cardboard shell; then rain of blue-green paper strips, he opens it and bows; Burghi turns the crank."""
    P.air("eve46", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    ST = K.empty("stg", (.52, 4.1, 0))
    hb(O.WOOD(0), ST, (0, 0, .40), (1.35, .50, .40), bevel=.02)
    hb(S0.TOM(), ST, (0, -.51, .40), (1.30, .012, .33), bevel=.01)
    for i in range(7):
        ball(MUST(), ST, (-1.1 + .37 * i, -.525, .40), (.07, .012, .07))
    for q in (-1, 1):
        n, m = 30, 10
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
        K.mesh("crt", np.stack([q * (1.30 - .34 * a * (1 - .5 * np.sin(PI * f * .8))), -.42 + .045 * np.sin(24 * a), .80 + 1.75 * f], -1).reshape(-1, 3), OK.grid(n, m), S0.TOM(), ST).modifiers.new("s", "SOLIDIFY").thickness = .012
        hb(O.WOOD(0), ST, (q * 1.35, -.40, 1.65), (.06, .08, .88), bevel=.01)
    hb(O.WOOD(0), ST, (0, -.40, 2.56), (1.42, .10, .08), bevel=.015)
    hb(K.pbr("o_bcl", (.70, .46, .18), .95), ST, (0, .46, 1.65), (1.32, .01, .9), bevel=0)
    SU = K.empty("psu", (0, 0, 0), ST)
    cyl(MUST(), SU, (0, 0, 0), .30, .02, (PI / 2, 0, 0), n=50)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cone", "psu", S0.TOM(), SU, loc=(.38 * math.cos(a), 0, .38 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.07, radius2=.003, depth=.18, vertices=3).scale.y = .15
    se = Eyes(SU, (0, -.03, .07), .72)
    CL = []
    for i in range(3):
        E = K.empty("pcl", (0, 0, 0), ST)
        for j in range(5):
            cyl((PETR(), CREAM(), PETR())[i], E, (-.24 + .12 * j, .006 * j, .05 * math.sin(PI * j / 4)), .10 + .05 * math.sin(PI * j / 4), .015, (PI / 2, 0, 0), n=30)
        cyl(LEATHER(), E, (0, .01, .8), .004, 1.4)
        CL.append(E)
    RS = [(hb(PETR(), ST, (0, 0, -9), (.010, .003, .10), bevel=0), i) for i in range(34)]
    d = Dab(par=ST)
    SHL = [K.empty("shl", (0, 0, 0), ST) for _ in range(2)]
    for q, E in zip((-1, 1), SHL):
        o = ball(MUST(), E, (0, 0, 0), 1.)
        o.scale = (.27, .05, .36)
    b = master()
    CK = K.empty("crk", (-.86, 3.55, 1.02))
    cyl(O.BRASS(), CK, (0, 0, 0), .035, .16, (0, PI / 2, 0))
    HD = K.empty("crh", (-.09, 0, 0), CK)
    cyl(O.BRASS(), HD, (0, 0, .10), .016, .22)
    cyl(S0.TOM(), HD, (-.07, 0, .21), .028, .14, (0, PI / 2, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        h = ease(seg(u, .06, .20)) * (1 - ease(seg(u, .50, .60)))
        SU.location, SU.rotation_euler = (lerp(-.60, -.45, h), .30, lerp(3.3, 2.08, h)), (0, .35 * math.sin(3 * t), 0)
        se.put(look=(.4, -.4), wide=1.1, brow=-1.2)
        rn = seg(u, .54, .62)
        for i, E in enumerate(CL):
            E.location = (-.75 + .75 * i + .05 * math.sin(2 * t + i), .20 - .1 * i, lerp(3.2, 2.12 + .10 * (i % 2), ease(rn)))
        for o, i in RS:
            f = (1.3 * t + i * .381) % 1
            o.location = (-1. + 2. * ((i * .618) % 1), .05 - .25 * ((i * .27) % 1), 2.1 - 1.25 * f) if i / 34 < rn else (0, 0, -9)
        cl = ease(seg(u, .24, .36)) * (1 - ease(seg(u, .68, .78)))
        for q, E in zip((-1, 1), SHL):
            E.location, E.rotation_euler = (.12 + q * lerp(.62, .10, cl), -.30, 1.14), (0, q * .10, q * .2)
        bw = math.sin(PI * seg(u, .84, .97))
        d.put(t, (.12, .0, .80), 0, up=.95, look=(-.2, .3), wide=1.1, brow=lerp(.3, 1.3, h), s=.60, wave=1. if u > .74 else .2, nod=.35 * bw, blink=lt - 3.8)
        HD.rotation_euler = (5.5 * t, 0, 0)
        s = math.sin(5.5 * t)
        bu(T, t, lt, b, -1.10, 3.25, .55, look=(.75, .1), wide=1.1, brow=.6, tilt=.05 * s, z=.02 * s, arms=(1.6, 1.95 + .20 * s), blink=lt - 1.3)
        dolly(u, (.40, -.10, 1.50), (-.10, .15, 1.50), (.10, 4.0, 1.38), (.08, 4.0, 1.42), 28, (-.04, .04))
        return {}
    return anim


def s_wall(S, T):
    """A garden wall in the late light: Ziad kneels... bends to a green cushion between two stones; the camera goes on past his finger into the cushion, bigger, bigger, the forest again, and there he stands and looks at us."""
    P.air("eve46", 1.2)
    ground((.42, .28, .10), (.22, .24, .06))
    r = random.Random(7)
    for j in range(5):
        for i in range(12):
            x = -4.2 + .72 * i + (.36 if j % 2 else 0)
            if j == 3 and .1 < x < .9:
                continue
            hb((BRICK(), O.WOOD(1) if False else K.pbr("o_ston", (.56, .42, .24), .9, bump=.7, bscale=6))[r.random() < .7], None, (x, 4.6 + r.uniform(-.03, .03), .16 + .32 * j), (.35, .24, .15), (0, r.uniform(-.02, .02), 0), bevel=.035)
    CU = K.empty("cus", (.46, 4.34, .98))
    ball(GREEN(2), CU, (0, .1, 0), (.42, .22, .14))
    for i in range(330):
        a, q = r.uniform(0, 2 * PI), math.sqrt(r.random())
        x, y = .40 * q * math.cos(a), .20 * q * math.sin(a)
        K.prim("cone", "tft", GREEN(i), CU, loc=(x, y + .02, .13 * math.sqrt(max(0, 1 - q * q)) + .04), rot=(r.uniform(-.3, .5), r.uniform(-.3, .3), 0), radius1=.014, radius2=.0015, depth=r.uniform(.07, .17), vertices=4)
    d = Dab()
    d2 = [ball(K.pbr("o_dro", (.34, .52, .30), .06, coat=1., sss=.5), CU, (r.uniform(-.3, .3), r.uniform(-.18, .05), r.uniform(.13, .20)), .016) for _ in range(12)]
    assert d2
    for i in range(6):
        house((-7 + 2.6 * i, 15, -.4), 1.3, i % 3)
    ball(glow("o_sun", (1, .70, .18), 1.1), None, (-3.8, 24, 4.2), 1.1)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .34, .92))
        d.put(t, (.44, 4.13, 1.045), -.05, up=.95, wave=1., look=(0, .1), wide=1.15, brow=.5, s=.085 * ease(seg(u, .30, .55)) + .0005, blink=lt - 2.7, jaw=.4 * seg(u, .7, .8))
        z.location = (-.55, 3.55, 0)
        g = ease(seg(u, .08, .24))
        zi(T, t, z, (lerp(.30, .68, g), lerp(-.2, .30, g), lerp(1.05, 1.18, g), .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.3, .75, g), pitch=.14 * g, lean=.08 * g, brows=.8, blink=lt - 1.)
        cam_a, cam_b = Vector((-.30, -.10, 1.45)), Vector((.44, 3.58, 1.13))
        l_a, l_b = Vector((.02, 4.2, 1.10)), Vector((.44, 4.13, 1.095))
        p, q = cam_a.lerp(cam_b, k), l_a.lerp(l_b, ease(seg(u, .15, .7)))
        dolly(0, tuple(p), tuple(p), tuple(q), tuple(q), 28, (.03 * (1 - k), 0))
        return {}
    return anim


def s_micro(S, T):
    """A brass microscope as tall as a lamp post, a thousand people in line with little lenses; Burghi looks in from the ladder, one eye fills the eyepiece; from below, in the light ring, Dabdoub waves back; Burghi waves with both arms, falls off."""
    P.air("eve46", 1.15)
    ground((.40, .22, .08), (.33, .165, .055))
    MC = K.empty("mcs", (.70, 3.95, 0))
    hb(O.BRASS(), MC, (0, .1, .06), (.52, .46, .06), bevel=.03)
    K.tube("mcs", [(0, .48, .1), (0, .60, .7), (0, .52, 1.4), (0, .20, 1.72)], .075, O.BRASS(), MC, [1.3, 1, 1, .9])
    hb(PETR(), MC, (0, .02, .66), (.42, .38, .035), bevel=.015)
    cyl(glow("o_lon", (1, .72, .24), 1.0), MC, (0, -.02, .70), .28, .012, n=60)
    V.lathe("mcs", [(.0, 1.02), (.05, 1.02), (.07, 1.10), (.14, 1.20), (.15, 1.95), (.18, 1.98), (.18, 2.08), (.12, 2.09), (.12, 1.98)], O.BRASS(), MC, n=60)
    for zz in (1.28, 1.86):
        ring(S0.TOM(), MC, (0, 0, zz), .155, .020, (0, 0, 0))
    for q in (-1, 1):
        cyl(S0.TOM(), MC, (q * .13, .50, 1.1), .11, .05, (0, PI / 2, 0), n=40)
    d = Dab()
    LD = K.empty("ldr", (-.18, 3.55, 0))
    for q in (-1, 1):
        cyl(O.WOOD(1), LD, (q * .22, .0, .62), .026, 1.25)
    for i in range(4):
        cyl(O.WOOD(1), LD, (0, 0, .18 + .28 * i), .020, .46, (0, PI / 2, 0))
    hb(O.WOOD(0), LD, (0, .0, 1.12 - .30), (.27, .18, .025), bevel=.01)
    b = master()
    fs = [Z.folk(k, (0, 0, 0)) for k in ("lady", "clerk1", "mason", "captain")]
    LS = []
    for i in range(4):
        E = K.empty("lss", (0, 0, 0))
        ring(O.BRASS(), E, (0, 0, 0), .12, .018, (PI / 2, 0, 0))
        cyl(O.WOOD(0), E, (0, 0, -.20), .017, .18)
        LS.append(E)
    keylight(1.2, (0, 2.8, 1.3))
    fl = .80

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        d.put(t, (.70, 3.90, .71), -.25, up=.95, wave=1. if u > .36 else .1, look=(-.3, .6 if u < .7 else .1), wide=1.2, brow=.6, s=.30, blink=lt - 2.1, jaw=.6 * (u > .5) * abs(math.sin(5 * t)))
        for i, F in enumerate(fs):
            s = math.sin(2 * t + 1.3 * i)
            F.R.location, F.R.rotation_euler = (-2.35 + .78 * i + (1.9 if i > 1 else 0), 5.7 - .35 * (i % 2), 0), (0, 0, .4 - .25 * i)
            F.pose(t, look=(.4 - .3 * i, -.1), wide=1.1, brow=.5, tilt=.05 * s, blink=lt - .7 - .3 * i, a=(.14, -.32, 1.12), b=(-.24, -.24, .85))
            c, y = math.cos(F.R.rotation_euler.z), math.sin(F.R.rotation_euler.z)
            LS[i].location = F.R.location + Vector((.10 * c + .38 * y, .10 * y - .38 * c, 1.30 + .02 * s))
            LS[i].rotation_euler = (0, 0, F.R.rotation_euler.z)
        k = ease(seg(u, .10, .24)) * (1 - ease(seg(u, .46, .54)))
        w = seg(u, .54, .60)
        f = max(0, u - fl) * dur
        s = math.sin(9 * t)
        bu(T, t, lt, b, -.18 + .12 * k - .5 * min(f, .6), 3.45, lerp(.3, .75, k), z=max(.0, .84 - 3.0 * f * f), look=(.6, lerp(-.3, -.6, w)), wide=lerp(1.2, 1.6, w), brow=.8, tilt=lerp(.04, -.12, k) - .5 * min(f, .5), nod=.05 * k, arms=(lerp(1.6, 2.5 + .3 * s, w), lerp(1.8, 2.5 - .3 * s, w)), blink=lt - 1.6)
        dolly(u, (-.35, -.75, 1.40), (.15, -.60, 1.60), (.12, 4.0, 1.42), (.12, 4.0, 1.36), 27, (.04, -.05))
        return {}
    return anim


def s_where(S, T):
    """The ring again; Ziad with the lens looks at the drum: empty; under the drum; behind his ear; into Burghi's collar; looks at us, whispers; the music stops."""
    P.air("tent46", 1.08)
    tent()
    pu = Public(56, lens=True)
    cyl(S0.TOM(), None, (.78, 3.55, .24), .50, .46, n=70)
    for zz in (.03, .47):
        ring(CREAM(), None, (.78, 3.55, zz), .51, .028, (0, 0, 0))
    cyl(CREAM(), None, (.78, 3.55, .475), .49, .02, n=70)
    for i in range(3):
        a = 2.1 * i
        ball(LEATHER(), None, (.78 + .16 * math.cos(a), 3.42 + .10 * math.sin(a), .49), (.028, .035, .004))
    b = master()
    z = C0.ziad()
    LS = K.empty("lss", (0, 0, 0))
    ring(O.BRASS(), LS, (0, 0, 0), .16, .022, (PI / 2, 0, 0))
    ball(GLASS(.06), LS, (0, 0, 0), (.15, .015, .15))
    cyl(O.WOOD(0), LS, (0, 0, -.27), .022, .24)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        pu.put(t, .1, .3)
        k = ease(seg(u, .34, .46))
        q = ease(seg(u, .70, .80))
        z.location = (.0, 3.20, 0)
        hx, hz = lerp(.46, -.40, k), lerp(1.00, 1.42, k)
        h = Vector((lerp(hx, .20, q), lerp(-.10, -.34, q), lerp(hz, 1.25, q) + .02 * math.sin(3 * t)))
        lft = k < .5 or q > .5
        LS.location, LS.rotation_euler = Vector(z.location) + h + Vector((0, -.03, .32)), (.2, 0, .1)
        zi(T, t, z, ((h.x if lft else .26), (h.y if lft else -.26), (h.z if lft else 1.0), .1, .1), ((-.28 if lft else h.x), (-.26 if lft else h.y), (1.0 if lft else h.z), -.1, .1), 1, yaw=lerp(lerp(.60, -.65, k), .0, q), pitch=lerp(.18, 0, max(k, q)), lean=.08 * (1 - max(k, q)), brows=lerp(.8, 1.4, q), blink=lt - 1.)
        bu(T, t, lt, b, -.98, 3.35, .35, look=(lerp(.2, .7, k), .1), wide=lerp(.95, 1.45, k), brow=lerp(.3, 1.1, k), tilt=lerp(.04 * math.sin(3 * t), .10, k), arms=(1.6, 1.7 - .2 * k), blink=lt - 1.4)
        dolly(u, (.30, .10, 1.40), (-.05, .60, 1.35), (.0, 3.7, 1.10), (-.08, 3.7, 1.18), 28, (-.03, .02))
        return {}
    return anim


def s_still(S, T):
    """Freeze: everybody stands like statues: Burghi on tip toe of his wheel, arms out, hat tilted, a juggler's balls hang in the air... held by a thread; only eyes move, left, right, left; a fly crosses; Ziad on one leg."""
    P.air("tent46", 1.1)
    tent()
    pu = Public(56, lens=True)
    b = master()
    z = C0.ziad()
    fs = [Z.folk(k, (0, 0, 0)) for k in ("mason", "lady")]
    BL = [ball((S0.TOM(), MUST(), PETR())[i], None, (1.55 + .28 * math.cos(1.2 + 1.1 * i), 3.9, 1.85 + .22 * math.sin(1.2 + 1.1 * i)), .085) for i in range(3)]
    assert BL
    FY = K.empty("fly", (0, 0, 0))
    ball(INK(), FY, (0, 0, 0), (.040, .026, .026))
    ball(S0.TOM(), FY, (.036, 0, .008), .020)
    WG = [ball(GLASS(.35), FY, (-.01, q * .03, .03), (.026, .040, .006)) for q in (-1, 1)]
    assert WG
    TR = K.empty("thd", (0, 0, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        pu.put(0, 0., .0, look=math.sin(3.2 * t))
        g = max(-1, min(1, 2.2 * math.sin(3.2 * t)))
        q = seg(u, .0, .12)
        bu(T, t, lt, b, -.52, 3.2, .20, look=(.85 * g, .55 if u < .42 else .0), wide=1.65, brow=1.4, tilt=-.10 * ease(q) + .004 * math.sin(30 * t), arms=(lerp(1.6, 2.35, ease(q)), lerp(1.6, 2.15, ease(q))), blink=9.)
        z.location = (.62, 3.45, .0)
        zi(T, 0., z, (.52, -.20, 1.42, .1, .7), (-.46, -.20, 1.10, -.1, .7), 1, yaw=.10, tilt=.08, lean=.03, brows=1.2, blink=9.)
        for i, F in enumerate(fs):
            F.R.location, F.R.rotation_euler = ((-1.75, 1.60)[i], (4.0, 4.05)[i], 0), (0, 0, (.35, -.3)[i])
            F.pose(0, look=(g, 0), wide=1.35, brow=1., tilt=(.12, -.10)[i], blink=9., a=(.34, -.20, (1.45, 1.35)[i]), b=(-.34, -.20, (.95, 1.40)[i]))
        FY.location = (lerp(2.2, -2.1, u), 2.75 + .08 * math.sin(5 * t), 1.42 + .14 * math.sin(6 * t))
        FY.rotation_euler = (0, 0, PI)
        TR.location = (0, 0, 0)
        dolly(u, (.45, -.05, 1.25), (-.25, .20, 1.45), (.05, 3.8, 1.22), (-.05, 3.8, 1.28), 28, (-.06, .06))
        return {}
    return anim


def s_band(S, T):
    """There, on the conductor's stand: Dabdoub with a baton as thin as a hair; a band of snail, beetle, cubs and a mouse trumpet... plays; he swings all six free paws; the whole tent dances; Ziad lets the breath go."""
    P.air("tent46", 1.28)
    tent()
    pu = Public(56)
    bl = _bulbs(26, 1.25, (.35, 5.2, 1.75))
    cyl(O.WOOD(1), None, (.10, 3.05, .22), .36, .44, n=60)
    ring(CREAM(), None, (.10, 3.05, .43), .37, .022, (0, 0, 0))
    d = Dab(hat_=True)
    BA = K.empty("btn", (0, 0, 0))
    cyl(CREAM(), BA, (0, 0, .16), .008, .36)
    ball(S0.TOM(), BA, (0, 0, -.02), .024)
    for i in range(2):
        hb(O.WOOD(0), None, (.62, 3.95 + .55 * i, .13 + .16 * i), (1.45, .27, .13 + .16 * i), bevel=.02)
    KD = [Dab(kid=True, bow=False) for _ in range(5)]
    IN_ = []
    for i in range(5):
        E = K.empty("ins", (0, 0, 0))
        if i % 3 == 0:
            V.lathe("ins", [(.018, 0), (.020, .20), (.040, .28), (.11, .36), (.115, .365)], O.BRASS(), E, n=40).rotation_euler = (PI / 2 + .3, 0, 0)
        elif i % 3 == 1:
            cyl(S0.TOM(), E, (0, -.08, -.06), .15, .15, n=50)
            for q in (-1, 1):
                ring(CREAM(), E, (0, -.08, -.06 + q * .07), .152, .012, (0, 0, 0))
        else:
            ball(O.WOOD(1), E, (0, -.08, -.08), (.10, .035, .11))
            ball(O.WOOD(1), E, (0, -.08, .05), (.075, .035, .075))
            cyl(LEATHER(), E, (0, -.10, .19), .014, .28)
            ball(INK(), E, (0, -.115, -.02), (.025, .008, .025))
        IN_.append(E)
    SN = C0.snail("7", .7)
    b = master()
    z = C0.ziad()
    CF = [(hb((S0.TOM(), MUST(), PETR(), CREAM())[i % 4], None, (0, 0, -9), (.024, .002, .034), bevel=0), i) for i in range(90)]
    r = random.Random(4)
    CQ = [(r.uniform(-2.4, 2.6), r.uniform(2.6, 5), r.random(), r.uniform(.6, 1.2), r.uniform(2, 7)) for _ in CF]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        s = math.sin(6.6 * t)
        pu.put(t, 1.1, 1.)
        bl(t)
        for (o, i), (x, y, p, v, w) in zip(CF, CQ):
            f = (.33 * v * t + p) % 1
            o.location, o.rotation_euler = (x + .1 * math.sin(4 * t + 6 * p), y, 3.1 - 3.1 * f), (w * t, .6 * w * t, 0)
        d.put(1.3 * t, (.10, 3.03, .44 + .03 * abs(s)), PI * .0 - .10 + .35 * math.sin(1.4 * t), up=1., wave=1., look=(.4 * math.sin(1.4 * t), .1), wide=1.15, brow=.5, s=.66, tilt=.12 * s, jaw=.5 * abs(s), blink=lt - 2.)
        BA.location, BA.rotation_euler = (-.17 + .05 * s, 2.83, .98 + .06 * abs(s)), (.2, -.5 + .55 * s, 0)
        for i, (k, E) in enumerate(zip(KD, IN_)):
            x, y, zz = ((-.20, 3.95, .27), (.62, 3.95, .27), (1.42, 3.95, .27), (.20, 4.52, .59), (1.05, 4.52, .59))[i]
            sw = math.sin(6.6 * t + .5 * i)
            k.put(t + i, (x, y, zz + .03 * abs(sw)), -.10, up=.95, wave=.4, look=(-.3, .0), wide=1.1, brow=.5, s=.46, tilt=.10 * sw, blink=lt - 1.2 - .3 * i, jaw=.6 * abs(sw) * (i % 3 == 0))
            E.location, E.rotation_euler = (x - .02, y - .27, zz + .30 + .03 * abs(sw)), (0, .08 * sw, 0)
        SN.location, SN.rotation_euler = (-.92, 3.05, .02), (0, -.14 * abs(s), 0)
        bu(T, t, lt, b, -1.38, 3.75, .35 + .2 * s, z=.10 * abs(s), look=(.7, 0), wide=1.2, brow=.7, tilt=.10 * s, arms=(2.3 + .3 * s, 2.3 - .3 * s), blink=lt - 1.3)
        z.location = (-1.0, 4.75, 0)
        zi(T, t, z, (.30, -.34, 1.25 + .10 * s, .1, .3), (-.30, -.34, 1.25 - .10 * s, -.1, .3), 1, yaw=.45, tilt=.05 * s, brows=.8, blink=lt - 1.1)
        dolly(u, (-.15, .75, 1.05), (.20, -.15, 1.45), (.10, 3.6, .92), (.10, 3.9, 1.12), 28, (.06, -.05))
        return {}
    return anim


def s_signal(S, T):
    """Next film: night; a large dish turns to the stars; a strip of paper runs out of a machine with a single tall red mark on it; a claw circles it; far off in the dark one star blinks, answers nothing; Ziad and Burghi small before the dish."""
    P.air("orb46", 1.1)
    stars(320)
    ground((.26, .16, .07), (.20, .12, .05))
    DS = K.empty("dsh", (.95, 7.2, 0))
    for i in range(4):
        a = PI / 2 * i + PI / 4
        K.tube("dsh", [(1.0 * math.cos(a), 1.0 * math.sin(a), 0), (.35 * math.cos(a), .35 * math.sin(a), 1.7)], .055, O.BRASS(), DS)
        K.tube("dsh", [(.8 * math.cos(a), .8 * math.sin(a), .5), (.8 * math.cos(a + PI / 2), .8 * math.sin(a + PI / 2), .5)], .030, O.BRASS(), DS)
    cyl(PETR(), DS, (0, 0, 1.72), .40, .18, n=60)
    DH = K.empty("dhd", (0, 0, 1.95), DS)
    n, m = 90, 14
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    K.mesh("dhd", np.stack([1.75 * f * np.cos(a), 1.75 * f * np.sin(a), .62 * f ** 2 + .10], -1).reshape(-1, 3), OK.grid(n, m), CREAM(), DH).modifiers.new("s", "SOLIDIFY").thickness = .04
    ring(S0.TOM(), DH, (0, 0, .72), 1.75, .045, (0, 0, 0))
    for i in range(3):
        b_ = 2.1 * i
        K.tube("dhd", [(1.3 * math.cos(b_), 1.3 * math.sin(b_), .45), (.06 * math.cos(b_), .06 * math.sin(b_), 1.65)], .022, O.BRASS(), DH)
    ball(S0.TOM(), DH, (0, 0, 1.68), .10)
    ST = ball(glow("o_sig", (1, .74, .34), 2.6), None, (0, 0, -9), .10)
    RG = [ball(glow("o_sgr", (1, .62, .20), 1.2), None, (0, 0, -9), .03) for _ in range(14)]
    MB = K.empty("mbx", (-.95, 3.35, 0))
    hb(O.WOOD(0), MB, (0, 0, .40), (.40, .26, .40), bevel=.03)
    for i in range(3):
        cyl((S0.TOM(), MUST(), CREAM())[i], MB, (-.22 + .22 * i, -.27, .60), .055, .04, (PI / 2, 0, 0), n=30)
    hb(INK(), MB, (0, -.262, .40), (.30, .008, .02), bevel=0)
    nn = 70
    PA = K.mesh("pap", np.zeros((nn * 2, 3)), OK.grid(nn, 2), CREAM(), None)
    TK = [hb(INK(), None, (0, 0, -9), (.008, .003, .015 + .035 * ((i * .618) % 1)), bevel=0) for i in range(22)]
    BG = hb(S0.TOM(), None, (0, 0, -9), (.018, .004, .15), bevel=0)
    CR = ring(S0.TOM(), None, (0, 0, -9), 1., .09, (PI / 2, 0, 0))
    b = master(hat_=True)
    z = C0.ziad()
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        DS.rotation_euler = (0, 0, lerp(-.5, .15, ease(seg(u, .0, .6))))
        DH.rotation_euler = (.78, lerp(.35, -.12, ease(seg(u, .0, .6))), 0)
        s0 = Vector((-2.0, 24, 9.0))
        bk = max(0, math.sin(2 * PI * .55 * t)) ** 6
        ST.location, ST.scale = s0, (.10 + .13 * bk,) * 3
        for i, o in enumerate(RG):
            f_ = (.35 * t + i / 14) % 1
            q = seg(u, .22, .34) * math.sin(PI * f_)
            o.location, o.scale = s0.lerp(Vector((.7, 7.0, 3.6)), f_), (.055 * (1.6 - f_) * q + .0002,) * 3
        L_ = 2.15 * seg(u, .05, .55)

        def pt(q):
            """Place on the strip, q = way from the machine: a banner that runs to the right across the picture and sways."""
            return Vector((-.70 + q, 2.98 - .10 * q + .035 * math.sin(4 * q + 2 * t), .56 - .05 * math.sin(PI * q / 2.15)))
        A.put(PA, np.array([(p.x, p.y, p.z + e) for e in (-.19, .19) for p in (pt(L_ * i / (nn - 1)) for i in range(nn))]))
        for i, o in enumerate(TK):
            q = L_ - .10 - .094 * i
            o.location = pt(q) + Vector((0, -.012, -.15 + o.dimensions.z / 2)) if q > .02 and i != 9 else Vector((0, 0, -9))
        q = L_ - .10 - .094 * 9
        p = pt(q) if q > .02 else Vector((0, 0, -9))
        BG.location = p + Vector((0, -.014, 0))
        c = ease(seg(u, .62, .72))
        CR.location, CR.scale = (p + Vector((0, -.03, 0)) if c > .01 else Vector((0, 0, -9))), (.13 * c + .001, .24 * c + .001, 1)
        z.location = (1.25, 3.60, 0)
        g = ease(seg(u, .60, .72))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.30, -.40, g), -.30, lerp(1.0, 1.10, g), -.1, .3), 1, yaw=lerp(-.35, -.60, g), pitch=lerp(-.12, .18, g), brows=lerp(.8, 1.2, g), blink=lt - 1.1)
        bu(T, t, lt, b, .30, 3.85, lerp(-.05, -.25, g), look=(lerp(-.2, -.5, g), lerp(.7, -.6, g)), wide=lerp(1.2, 1.6, g), brow=1.1, tilt=.06 * math.sin(1.6 * t), arms=(1.5, lerp(1.6, 2.4, seg(u, .15, .3) * (1 - g))), blink=lt - 1.5)
        dolly(u, (-.25, .55, 1.05), (.10, -.55, 1.45), (.05, 4.0, 1.15), (.15, 5.0, 1.55), 27, (-.04, .03))
        return {}
    return anim
