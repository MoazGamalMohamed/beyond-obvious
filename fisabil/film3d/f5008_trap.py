"""FILM 50, scene 8: a trap for thieves.

Lines: 0 B I have the first accused! the mapmaker lied on purpose! | 1 Z perhaps! some mapmakers invented whole towns! | 2 B and why do they do that? | 3 Z it is a trap for thieves! | 4 B a trap? and where is the piece of cheese? | 5 Z an imaginary town! if it appears in another map, then it is stolen! | 6 B very clever! I will put an imaginary town in my homework! | 7 Z and in America they made a town named Agloe! | 8 B and what happened to it? tell me quickly!"""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, town, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(1, 1, "NPR"), (3, 3, "NPR"), (7, 7, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_caught)), dict(t0=w(1) - .3, f=live(s_invent)), dict(t0=w(2) - .3, f=live(s_why)), dict(t0=w(3) - .3, f=live(s_trap)),
            dict(t0=w(4) - .3, f=live(s_cheese)), dict(t0=w(5) - .3, f=live(s_stolen)), dict(t0=w(6) - .3, f=live(s_homework)), dict(t0=w(7) - .3, f=live(s_agloe)),
            dict(t0=w(8) - .3, f=live(s_tellme))]


def maker(loc=(0, 0, 0), rot=0., s=1.):
    """The mapmaker: grey hair, a green eye shade, sleeves with ink, a ruler behind one ear."""
    f = folk("expert1", loc, rot, s)
    V.lathe("vis", [(.24, 0), (.25, .05), (.24, .05)], INK(), f.H, n=50).location = (0, .02, .28)
    hb(K.pbr("a_vis", (.10, .42, .16), .15, coat=.8), f.H, (0, -.27, .29), (.20, .13, .010), (.18, 0, 0), bevel=.01)
    hb(MUST(), f.H, (.31, -.05, .16), (.012, .16, .03), (.2, 0, 0), bevel=.004)
    return f


def s_caught(S, T):
    """A drawing office at night: Burghi kicks the door open and a cone of light falls on the mapmaker, who freezes over the sheet with the nib in the air; the ink pot tips over; Burghi points with the folding chair like with a sword."""
    P.air("nite50", 1.35)
    room(0, 8.0, 61)
    DK = K.empty("dsk", (-.95, 5.9, 0))
    hb(O.WOOD(1), DK, (0, 0, .78), (.95, .55, .04), (.16, 0, 0), bevel=.02)
    for q in (-1, 1):
        hb(O.WOOD(1), DK, (q * .85, 0, .38), (.045, .40, .38), bevel=.01)
    hb(IVOR(), DK, (0, -.05, .835), (.55, .38, .005), (.16, 0, 0), bevel=0)
    LD = K.empty("lnd", (0, -.05, .845), DK)
    LD.rotation_euler = (.16, 0, 0)
    Land(LD, (0, 0, 0), .8, .45, 0, lines=2)
    f = maker((-.95, 6.65, 0), .0, 1.08)
    NB_ = K.tube("nib", [(0, 0, 0), (.05, .02, .30)], .014, S0.TOM(), None)
    IK = K.empty("ink", (0, 0, 0))
    V.lathe("ink", [(0, 0), (.075, 0), (.08, .09), (.035, .11), (.04, .14), (0, .13)], PETR(), IK, n=30)
    PD = ball(INK(), None, (0, 0, -9), .1)
    b = owner()
    CH = Chair()
    L_ = K.light("SPOT", (3.6, 3.4, 2.6), 700, (1, .82, .50), .15)
    L_.rotation_euler = (Vector((-.95, 6.3, 1.0)) - Vector((3.6, 3.4, 2.6))).to_track_quat("-Z", "Y").to_euler()
    L_.data.spot_size, L_.data.spot_blend = .85, .3
    keylight(.85, (0, 2.6, 1.6))

    def anim(t, lt, u):
        fz = seg(u, .10, .16)
        L_.data.energy = 700 * ease(seg(u, .06, .14))
        f.pose(t, (lerp(-.1, .8, fz), lerp(-.8, .1, fz)), lerp(.5, 1.6, fz), lerp(0, 1.3, fz), .35 * fz, .20 * (1 - fz), 0, .12 * (1 - fz), blink=9 if fz > .5 else lt, a=(.40, -.42, lerp(.95 + .02 * math.sin(9 * t), 1.45, fz)), b=(-.40, -.46, lerp(.92, 1.35, fz)))
        NB_.location = (-.95 + .44, 6.12, lerp(.95 + .02 * math.sin(9 * t), 1.58, fz))
        tp = ease(seg(u, .20, .30))
        IK.location = (-.25 + .10 * tp, 5.62, .74 + .0 * tp)
        IK.rotation_euler = (0, 1.45 * tp, 0)
        g = seg(u, .28, .60)
        PD.location = (.0 + .16 * g, 5.58, .765) if g > 0 else (0, 0, -9)
        PD.scale = (.05 + .16 * g, .04 + .10 * g, .006)
        x = lerp(3.2, 1.25, ease(seg(u, .03, .16)))
        lu = .10 * math.sin(9 * t) * (u > .3)
        bu(T, t, lt, b, x, 4.85, -.55, z=.06 * abs(math.sin(6 * t)), look=(-.8, .3), wide=1.2, brow=-1., tilt=-.10 + lu, arms=(1.2, 1.75), blink=lt - 1.8)
        CH.put((x - .95 + .1 * lu, 4.75, 1.08 + .3 * lu), .15, .95, .97, (-1.2, .08 + lu))
        dolly(u, (1.0, .55, 1.2), (-.45, .85, 1.45), (.15, 5.5, 1.08), (-.05, 5.7, 1.12), lerp(22, 25, u), (-.06, .04))
        return {}
    return anim


def s_invent(S, T):
    """The mapmaker's hand as large as a hill: every touch of the pen on the paper plain makes a whole town jump up like a mushroom ring: towers, a clock, a bridge; Ziad walks among the new houses and knocks at one: it is flat, only a front."""
    P.air("map50", 1.2)
    SK = mapsky(24., 89)
    hb(PAP(), None, (0, 9, -.06), (12, 9, .05), bevel=0)
    for k in range(7):
        xs = np.linspace(-9, 9, 60)
        K.tube("rod", [(x, 4.6 + 1.5 * k + .5 * math.sin(.7 * x + k), .004) for x in xs], .016, (PETR(), S0.TOM(), OLIV())[k % 3], None)
    TW = []
    r = random.Random(12)
    for j, (x, y) in enumerate(((-2.7, 8.6), (-.6, 9.8), (1.9, 8.8), (3.7, 10.8), (.75, 6.9))):
        for i in range(6):
            a = 2 * PI * i / 6 + j
            q = r.uniform(.35, .85)
            if j == 4 and i > 2:
                continue
            h, _ = T0.house((x + q * math.cos(a), y + q * math.sin(a) * .8, 0), (.55 if j < 4 else .75) * r.uniform(.8, 1.15), i % 3, r.uniform(-.3, .3), 1.)
            TW.append((h, tuple(h.scale), j, i))
    PN = K.empty("pen", (0, 0, 0))
    K.prim("cone", "pen", BRAS(), PN, loc=(0, 0, .34), rot=(PI, 0, 0), radius1=.15, radius2=.012, depth=.68, vertices=40)
    cyl(S0.TOM(), PN, (0, 0, 2.6), .17, 3.9, n=50)
    ring(BRAS(), PN, (0, 0, .75), .17, .04)
    FT = K.empty("frt", (-.95, 5.75, 0))                                # the flat house front held by a stick
    hb(IVOR(), FT, (0, 0, .62), (.52, .015, .62), bevel=.005)
    K.mesh("frt", np.array([(-.60, 0, 1.22), (.60, 0, 1.22), (0, 0, 1.72)]), [(0, 1, 2)], S0.TOM(), FT, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
    hb(O.WOOD(1), FT, (0, -.02, .33), (.14, .010, .32), bevel=.005)
    for q in (-1, 1):
        hb(glow("a_win", (1, .72, .34), .9), FT, (q * .32, -.02, .82), (.10, .006, .12), bevel=0)
    K.tube("frt", [(0, .02, 1.0), (0, .7, 0)], .03, O.WOOD(0), FT)
    z = ziad((0, 0, 0))
    keylight(1.2, (0, 2.8, 1.8))

    def anim(t, lt, u):
        SK(t)
        k = 5 * seg(u, .02, .60)
        j = min(4, int(k))
        e = k - j
        c = ((-2.7, 8.6), (-.6, 9.8), (1.9, 8.8), (3.7, 10.8), (.75, 6.9))
        p0, p1 = c[max(0, j - 1)], c[j]
        m = ease(min(1, e / .5))
        PN.location = (lerp(p0[0], p1[0], m), lerp(p0[1], p1[1], m), .02 + 1.2 * (math.sin(PI * m) if m < 1 else 0) + 5 * seg(u, .62, .75))
        PN.rotation_euler = (-.35, .45, 0)
        for h, s, jj, i in TW:
            q = seg(k, jj + .50 + .05 * i, jj + .85 + .05 * i)
            g = ease(q) * (1 + .35 * math.sin(PI * q))
            h.scale = tuple(max(.001, v * g) for v in s)
        kn = seg(u, .55, .62) * (u < .82)
        fa = ease(seg(u, .80, .92))
        FT.rotation_euler = (.05 * math.sin(18 * t) * kn - 1.35 * fa * 0 + 1.35 * -fa, 0, 0)
        z.location = (lerp(-2.6, -1.62, ease(seg(u, .20, .50))), 4.95, 0)
        zi(T, t, z, (lerp(.32, .52, kn), -.10 - .06 * kn * abs(math.sin(12 * t)), lerp(.95, 1.28, kn), .1, .2), (-.32, -.16, .92, -.1, .2), 1, yaw=.65 - .5 * fa, pitch=.02, lean=.05, brows=.8 + .4 * fa, blink=lt - 1.4)
        dolly(u, (-.95, .2, 2.2), (.75, .45, 1.7), (-.15, 7.2, .85), (-.10, 6.6, 1.0), lerp(21, 24, u), (.05, -.04))
        return {}
    return anim


def s_why(S, T):
    """Burghi asks through a round window in the map from behind: his head tears through the paper sea like a circus dog; the waves curl round his neck like a collar; a tiny town hangs at one ear."""
    P.air("room50", 1.25)
    room(4, 8.4, 67)
    HL = K.empty("hol", (0, 5.6, 1.32))
    n = 72
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    rr = .40 + .05 * np.abs(np.sin(4.5 * a)) + .02 * np.sin(13 * a)
    def ringm(r0, sx, sz, m, y):
        v = np.concatenate([np.stack([r0 * np.cos(a), 0 * a + y, r0 * np.sin(a)], -1), np.stack([np.clip(6 * np.cos(a), -sx, sx), 0 * a + y, np.clip(6 * np.sin(a), -sz, sz)], -1)])
        return K.mesh("hol", v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, HL, smooth=False)
    ringm(rr, 1.75, 1.10, CHRT(), 0)
    ringm(rr * .995, 1.86, 1.20, PAP(), .02)
    FL = []
    for i in range(12):
        w = 2 * PI * i / 12
        E = K.empty("flp", (.43 * math.cos(w), -.01, .43 * math.sin(w)), HL)
        E.rotation_euler = (0, -w, 0)
        G_ = K.empty("flp", (0, 0, 0), E)
        K.mesh("flp", np.array([(0, 0, -.11), (0, 0, .11), (.20, -.03, .0)]), [(0, 1, 2)], PAP(), G_, smooth=False)
        FL.append((G_, i))
    for q in (-1, 1):
        cyl(O.WOOD(1), HL, (q * 1.86, .02, -.05), .05, 2.7)
    r = random.Random(4)
    for i in range(34):
        x, z_ = r.uniform(-1.6, 1.6), r.uniform(-1., 1.)
        if math.hypot(x, z_) > .75:
            K.tube("wav", [(x - .08, -.012, z_), (x - .04, -.012, z_ + .03), (x, -.012, z_), (x + .04, -.012, z_ + .03), (x + .08, -.012, z_)], .007, IVOR(), HL)
    b = owner()
    H_ = bpy.data.objects["b_head"]
    E, _ = town(H_, (-.40, -.02, .12), .30, 4, 3)
    E.rotation_euler = (0, -.5, .2)
    keylight(1.25, (0, 2.6, 1.6))

    def anim(t, lt, u):
        br = ease(seg(u, .06, .18))
        bu(T, t, lt, b, .0, lerp(7.0, 5.72, br), .25 * math.sin(2.1 * t), z=.02, look=(.5 * math.sin(2.1 * t), .1), wide=1.3, brow=1.2, tilt=.12 * math.sin(3 * t), arms=(1.0, 1.0), blink=lt - 1.2)
        for G_, i in FL:
            G_.rotation_euler = (0, 0, -(1.9 * br + .10 * math.sin(7 * t + i)))
        HL.rotation_euler = (.03 * math.sin(3 * t), 0, .04 * math.sin(2 * t))
        dolly(u, (.75, 1.2, 1.45), (-.55, 1.75, 1.25), (0, 5.5, 1.32), (0, 5.5, 1.32), lerp(28, 32, u), (.05, -.05))
        return {}
    return anim


def s_trap(S, T):
    """A mouse trap as big as a stage: spring of brass, board of wood; on the plate stands, as bait, a pretty small town with lit windows and turning mill; Ziad shows it like a car dealer and pulls his finger back just in time."""
    P.air("room50", 1.3)
    room(3, 8.4, 71)
    TR = K.empty("trp", (.35, 5.9, .10))
    hb(O.WOOD(0), TR, (0, 0, 0), (1.75, .95, .09), bevel=.03)
    K.tube("tsp", [(-.05 + .055 * math.sin(k * 1.1), -.80 + 1.6 * k / 80, .22 + .085 * math.cos(k * 1.1)) for k in range(81)], .020, BRAS(), TR)
    BR = K.empty("tbr", (-.05, 0, .22), TR)
    K.tube("tbr", [(0, -.80, 0), (1.45, -.80, 0), (1.45, .80, 0), (0, .80, 0)], .035, STEEL(), BR)
    hb(BRAS(), TR, (.78, 0, .13), (.46, .46, .025), bevel=.01)
    E, HS = town(TR, (.78, 0, .16), .95, 6, 5)
    ML = K.empty("mil", (.30, -.36, .45), TR)
    cyl(IVOR(), TR, (.30, -.28, .30), .07, .30)
    for k in range(4):
        G_ = K.empty("mlb", (0, 0, 0), ML)
        G_.rotation_euler = (0, PI * k / 2 + .4, 0)
        hb(S0.TOM(), G_, (0, 0, .15), (.032, .006, .12), bevel=.003)
    K.tube("thk", [(-1.45, 0, .12), (-1.2, 0, .32), (-.4, 0, .35), (.3, 0, .20)], .014, STEEL(), TR)
    z = ziad((0, 0, 0))
    L_ = K.light("SPOT", (1.1, 4.8, 3.9), 260, (1, .84, .54), .2)
    L_.rotation_euler = (Vector((1.1, 5.9, .4)) - Vector((1.1, 4.8, 3.9))).to_track_quat("-Z", "Y").to_euler()
    keylight(1.15, (0, 2.6, 1.6))
    assert E and HS

    def anim(t, lt, u):
        ML.rotation_euler = (0, 1.8 * t, 0)
        sn = seg(u, .70, .735)
        a = lerp(-PI * .97, -.02, sn ** 2) if sn > 0 else -PI * .97 + .02 * math.sin(20 * t) * (u > .55)
        BR.rotation_euler = (0, a, 0)
        TR.location.z = .10 + .10 * math.sin(PI * seg(u, .735, .80))
        z.location = (-.95 - .30 * ease(seg(u, .69, .76)), 5.0 - .0, 0)
        re = ease(seg(u, .36, .60)) * (1 - ease(seg(u, .67, .70)))
        ex = seg(u, .70, .76)
        zi(T, t, z, (lerp(lerp(.55, 1.02, re), .28, ex), lerp(-.10, .12, re) - .2 * ex, lerp(lerp(1.15, .78, re), 1.35, ex), .1, .2), (lerp(-.42, -.30, ex), -.28, lerp(1.15 + .05 * math.sin(3 * t), 1.35, ex), -.1, .3), 1, yaw=.55, pitch=.10 * (1 - ex), lean=lerp(.02 + .22 * re, -.12, ex), brows=.6 + .7 * ex, blink=lt - 1.2)
        dolly(u, (-.75, .45, 1.95), (.65, .75, 1.5), (.10, 5.7, .75), (.05, 5.7, .85), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim


def s_cheese(S, T):
    """Burghi searches the trap for cheese: with a lamp on a stick he looks under the roofs, lifts a church-less tower like a lid, sniffs; a mouse with a small napkin stands next to him with the same question; both shrug."""
    P.air("nite50", 1.4)
    room(4, 8.2, 73)
    hb(O.WOOD(0), None, (0, 5.6, .30), (2.1, 1.0, .30), bevel=.04)
    E, HS = town(None, (.15, 5.7, .60), 1.65, 7, 9)
    b = owner()
    LP = K.empty("lmp", (0, 0, 0))
    K.tube("lmp", [(0, 0, 0), (-.25, .05, .40), (-.45, .10, .42)], .018, BRAS(), LP)
    ball(glow("a_lm4", (1, .80, .42), 2.4), LP, (-.45, .10, .34), .065)
    PL_ = K.light("POINT", (-.45, .05, .25), 26, (1, .78, .42), .08)
    PL_.parent = LP
    MO = K.empty("mou", (-1.55, 4.95, .60))
    MB = K.empty("mou", (0, 0, 0), MO)
    V.lathe("mou", [(0, 0), (.13, .02), (.15, .14), (.10, .28), (0, .32)], K.pbr("a_mus", (.30, .25, .17), .9, bump=.6, bscale=60), MB, n=30)
    MH = K.empty("mou", (0, -.02, .38), MB)
    ball(K.pbr("a_mus", (.30, .25, .17), .9, bump=.6, bscale=60), MH, (0, 0, 0), (.115, .125, .10))
    ball(S0.TOM(), MH, (0, -.14, -.01), .022)
    for q in (-1, 1):
        cyl(K.pbr("a_mus", (.30, .25, .17), .9, bump=.6, bscale=60), MH, (q * .10, .02, .11), .075, .022, (PI / 2, 0, 0), n=30)
        ball(IVOR(), MH, (q * .045, -.095, .035), (.032, .025, .038))
        ball(INK(), MH, (q * .045, -.118, .035), .015)
    MA = [K.tube("moa", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .022, K.pbr("a_mus", (.30, .25, .17), .9, bump=.6, bscale=60), MB) for _ in range(2)]
    K.mesh("nap", np.array([(-.09, -.14, .28), (.09, -.14, .28), (0, -.17, .13)]), [(0, 1, 2)], IVOR(), MB, smooth=False)
    TL = K.tube("mot", [(0, 0, .1 * k) for k in range(7)], .012, COPP(1), MO)
    keylight(1.0, (0, 2.6, 1.6))

    def anim(t, lt, u):
        s = .5 + .5 * math.sin(2.0 * t)
        sr = 1 - seg(u, .66, .74)
        x = 1.45 - .20 * s
        bu(T, t, lt, b, x, 5.0, -.65 + .55 * (1 - sr), z=.30, look=(-.7 * sr, -.7 * sr), wide=1.2, brow=.9, tilt=-.18 * sr * s, nod=.22 * sr, arms=(lerp(2.2, 1.3, sr), lerp(2.2, 1.9, sr)), blink=lt - 1.5)
        LP.location = (x - .45, 4.75, 1.32 + .12 * s) if sr > .5 else (x - .5, 4.75, 1.12)
        for h, i in HS:
            q = max(0, math.sin(2.0 * t - 1.2 * i)) ** 4 * sr
            h.location.z = .22 * q
            h.rotation_euler = (0, .35 * q, h.rotation_euler[2])
        sh = 1 - sr
        MB.location.z = .02 * abs(math.sin(8 * t))
        MB.scale = (1, 1, 1 + .10 * math.sin(PI * min(1, sh)))
        MH.rotation_euler = (.1 * math.sin(3 * t), .18 * sh, lerp(.9, .1, sh) + .2 * math.sin(2 * t))
        for q, o in zip((-1, 1), MA):
            A.pts(o, [(q * .12, -.03, .23), (q * lerp(.17, .25, sh), -.09, lerp(.15, .22, sh)), (q * lerp(.07, .30, sh), -.17, lerp(.20, .34, sh))])
        A.pts(TL, [(.10 + .07 * k, .10 + .03 * k, .03 + .02 * k + .04 * math.sin(3 * t + .8 * k)) for k in range(7)])
        dolly(u, (-.85, 1.0, 1.55), (.55, 1.3, 1.85), (-.05, 5.4, 1.02), (.0, 5.4, 1.08), lerp(25, 28, u), (.04, -.05))
        return {}
    return anim


def s_stolen(S, T):
    """Two charts side by side; on the first the little town winks; on the second, whose edge a thief in a striped cap is just gluing, the same town pops up with a brass bell and rings: caught; both towns wave to each other over the frame; Ziad with the lens between them."""
    P.air("room50", 1.3)
    room(1, 8.0, 79)
    C1, C2 = Chart(1.9, 1.5, 1, 3), Chart(1.9, 1.5, 1, 3)
    TT = []
    for c in (C1, C2):
        F = K.empty("ttw", (.30, .10, .01), c.F)
        E, HS = town(F, (0, 0, 0), .60, 6, 21)
        E.rotation_euler = (-.55, 0, 0)
        cyl(MUST(), F, (0, 0, .004), .40, .008, n=40)
        BL = K.empty("bll", (0, .10, .62), F)
        V.lathe("bll", [(0, .11), (.035, .10), (.05, .03), (.085, -.02), (.085, -.03), (0, 0)], BRAS(), BL, n=30)
        TT.append((F, BL))
    f = folk("clerk2", (0, 0, 0), 0, 1.)
    cyl(S0.TOM(), f.H, (0, .02, .32), .25, .06, n=50)
    cyl(IVOR(), f.H, (0, .02, .38), .245, .06, n=50)
    ball(S0.TOM(), f.H, (0, .02, .40), (.24, .24, .13))
    hb(INK(), f.H, (0, -.205, .06), (.20, .05, .060), bevel=.02)
    for q in (-1, 1):
        ball(IVOR(), f.H, (q * .085, -.265, .065), (.042, .02, .035))
        ball(INK(), f.H, (q * .085, -.282, .065), .016)
    z = ziad((0, 0, 0))
    LO = K.empty("lup", (0, 0, 0))
    ring(BRAS(), LO, (0, 0, 0), .16, .018, (PI / 2, 0, 0))
    cyl(K.pbr("a_len", (.90, .92, .74), .03, alpha=.07, coat=1.), LO, (0, 0, 0), .155, .01, (PI / 2, 0, 0))
    cyl(O.WOOD(1), LO, (0, 0, -.28), .02, .24)
    keylight(1.25, (0, 2.6, 1.6))

    def anim(t, lt, u):
        C1.put((-1.42, 6.1, 1.62), (0, 0, .22), 1.)
        C2.put((1.42, 6.1, 1.62), (0, 0, -.22), 1.)
        r2 = seg(u, .48, .58)
        for i, (F, BL) in enumerate(TT):
            g = 1 if i == 0 else ease(r2) * (1 + .4 * math.sin(PI * r2))
            F.scale = (max(.001, g),) * 3
            F.rotation_euler = (0, 0, .07 * math.sin(6 * t + i))
            BL.location.z = .02 if False else .62 - .62 * 0
            BL.rotation_euler = (0, 0, .8 * math.sin(16 * t) * (r2 > .5))
            BL.scale = (1.0 if r2 > .3 else .001,) * 3
        ru = ease(seg(u, .56, .92))
        f.R.location = (lerp(2.35, 4.6, ru), 5.1, .06 * abs(math.sin(12 * t)) * (ru > 0))
        f.R.rotation_euler = (0, .12 * ru, lerp(.45, 1.2, ru))
        f.pose(t, (lerp(-.5, -.8, r2), .2), 1.2 + .4 * r2, .3 + r2, .0, .06, 0, 0, blink=lt - 1., a=(.38, -.34, 1.05 + .1 * math.sin(6 * t)), b=(-.40, -.38, 1.28 + .1 * math.sin(6 * t) * (1 - r2)))
        mv = ease(seg(u, .34, .50))
        z.location = (lerp(-.42, .15, mv), 4.95, 0)
        hx, hz = lerp(-.44, .46, mv), 1.36
        zi(T, t, z, (.46 if mv > .5 else lerp(.30, .46, 2 * mv), -.34, lerp(1.02, 1.36, mv), .1, .2), (lerp(-.44, -.30, mv), -.34, lerp(1.36, 1.02, mv), -.1, .2), 1, yaw=lerp(-.55, .55, mv), pitch=-.05, lean=.04, brows=.8, blink=lt - 1.5)
        LO.location = (z.location.x + lerp(-.46, .48, mv), 4.56, hz + .36)
        dolly(u, (-.85, .25, 1.15), (.65, .35, 1.45), (-.25, 5.7, 1.42), (.30, 5.7, 1.38), lerp(22, 23, u), (.05, -.04))
        return {}
    return anim


def s_homework(S, T):
    """At a school desk as small as a stool Burghi draws a town between his sums with a fat tomato crayon; the town already smokes from its chimneys; the exercise book of the neighbour, a parrot-like brass bird, gets the same town: alarm bell!"""
    P.air("room50", 1.3)
    room(4, 7.8, 83)
    hb(O.WOOD(1), None, (.0, 5.15, .68), (1.75, .60, .04), (.10, 0, 0), bevel=.02)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (q * 1.55, 5.2, .33), (.05, .45, .33), bevel=.01)
    BK = []
    for i, x in enumerate((-.42, .98)):
        G_ = K.empty("exb", (x, 5.05, .735))
        G_.rotation_euler = (.10, 0, .08 * (1 - 2 * i))
        hb(PETR(), G_, (0, 0, -.004), (.50, .38, .008), bevel=0)
        hb(IVOR(), G_, (0, 0, .006), (.47, .35, .006), bevel=0)
        for j in range(5):
            for k in range(6):
                if k in (2, 3) and 0 < j < 4:
                    continue
                hb(INK(), G_, (-.36 + .145 * k, .24 - .12 * j, .014), (.045, .008, .001), bevel=0)
        E, HS = town(G_, (.0, .0, .015), .42, 6, 31)
        BK.append((G_, E, HS, i))
    CR = cyl(S0.TOM(), None, (0, 0, 0), .035, .30, (.4, .4, 0))
    SM = [(ball(IVOR(), None, (0, 0, -9), .03), i / 8) for i in range(8)]
    b = owner()
    BD = K.empty("brd", (1.55, 6.0, .62))
    V.lathe("brd", [(0, 0), (.17, .04), (.23, .25), (.15, .48), (0, .55)], BRAS(), BD, n=40)
    BH = K.empty("brd", (0, -.02, .62), BD)
    ball(BRAS(), BH, (0, 0, 0), (.16, .16, .15))
    K.prim("cone", "brb", S0.TOM(), BH, loc=(0, -.20, -.02), rot=(PI / 2, 0, 0), radius1=.06, radius2=.008, depth=.16, vertices=24)
    BE = Eyes(BH, (0, -.13, .06), .62, .10)
    for k in range(3):
        hb((S0.TOM(), MUST(), PETR())[k], BH, (0, .02 + .04 * k, .19 + .02 * k), (.018, .03, .09), (-.3 - .3 * k, 0, 0), bevel=.01)
    AL = K.empty("alr", (.30, 7.6, 2.6))
    for q in (-1, 1):
        V.lathe("alr", [(0, .16), (.12, .13), (.18, .02), (.18, 0), (0, .02)], BRAS(), AL, n=40).location = (q * .20, 0, 0)
    HM = K.empty("alh", (0, -.05, -.25), AL)
    cyl(INK(), HM, (0, 0, .18), .015, .34)
    ball(S0.TOM(), HM, (0, 0, .38), .05)
    keylight(1.25, (0, 2.6, 1.7))

    def anim(t, lt, u):
        dr = seg(u, .04, .52)
        for G_, E, HS, i in BK:
            for h, k in HS:
                q = seg(dr, .12 * k, .12 * k + .18) if i == 0 else seg(u, .62 + .015 * k, .70 + .015 * k)
                g = ease(q) * (1 + .3 * math.sin(PI * q))
                h.scale = (max(.001, .30 * g),) * 3
        al = seg(u, .70, .74)
        s = math.sin(11 * t)
        CR.location = (-.42 + .16 * s * (dr < 1) + .05, 5.02 + .08 * math.cos(9 * t), .96 + .02 * s) if al <= 0 else (.0, 4.75, .74)
        for o, p in SM:
            e = (.5 * t + p) % 1
            o.location = (-.42 + .1 * math.sin(5 * p) + .10 * e, 5.05, .95 + .55 * e) if dr > .8 else (0, 0, -9)
            o.scale = (.018 + .04 * e * (1 - e) * 3,) * 3
        jp = abs(math.sin(9 * t)) * al
        bu(T, t, lt, b, -.42, 6.0, .10 * math.sin(2 * t), z=.25 + .12 * jp, look=(lerp(.0, .5, al), lerp(-.8, .7, al)), wide=1.1 + .4 * al, brow=.7 + .5 * al, tilt=.08 * s * (dr < 1), nod=.18 * (1 - al), arms=(lerp(1.5 + .2 * s, 2.7, al), lerp(1.3, 2.7, al)), blink=lt - 1.9)
        BD.rotation_euler = (0, .10 * math.sin(14 * t) * al, 0)
        BH.rotation_euler = (.25 * (1 - al), 0, lerp(-.8 * (seg(u, .3, .4)), .1, al))
        BE.put((-.7 * (1 - al), -.4 * (1 - al)), .7 + .6 * al, lt - .8, .8)
        HM.rotation_euler = (0, .5 * math.sin(30 * t) * al, 0)
        AL.rotation_euler = (0, .10 * math.sin(26 * t) * al, 0)
        dolly(u, (.75, 1.0, 1.95), (-.55, .85, 1.75), (.15, 5.6, 1.12), (.2, 5.8, 1.30), lerp(25, 23, u), (-.05, .05))
        return {}
    return anim


def s_agloe(S, T):
    """A road map as wide as a valley; two roads of dust cross between green paper hills; at the crossing there is nothing at all; a giant hand of paper sets a tiny sign post there and flies away; Ziad stands beside the post, proud as a mayor of nothing."""
    P.air("eve50", 1.35)
    SK = mapsky(24., 97, warm=True)
    n = 90
    X, Y = np.meshgrid(np.linspace(-10, 10, n), np.linspace(1.5, 20, 60))

    def hh(x, y):
        d1, d2 = np.abs(x - .30 - .22 * (y - 6)), np.abs(y - 7.2 - .10 * x)
        rd = 1 - np.exp(-(np.minimum(d1, d2) / 1.5) ** 2)
        return rd * (.75 + .65 * np.sin(.9 * x + 1.2) * np.cos(.6 * y) + .02 * y * (y > 9))
    K.mesh("val", np.stack([X, Y, hh(X, Y)], -1).reshape(-1, 3), OK.grid(n, 60), K.pbr("a_val", (.19, .23, .080), .9, col2=(.34, .32, .12), cscale=.5, bump=.3, bscale=22), None, smooth=False)
    ys = np.linspace(1.5, 20, 60)
    RD = K.pbr("a_rd", (.62, .42, .20), .95, bump=.6, bscale=22)
    K.mesh("rd1", np.concatenate([np.stack([.30 + .22 * (ys - 6) + q * .36, ys, 0 * ys + .025], -1) for q in (-1, 1)]), OK.grid(60, 2), RD, None)
    xs = np.linspace(-10, 10, 60)
    K.mesh("rd2", np.concatenate([np.stack([xs, 7.2 + .10 * xs + q * .36, 0 * xs + .032], -1) for q in (-1, 1)]), OK.grid(60, 2), RD, None)
    r = random.Random(20)
    for i in range(26):
        x, y = r.uniform(-7, 7), r.uniform(8.6, 15)
        if min(abs(x - .30 - .22 * (y - 6)), abs(y - 7.2 - .1 * x)) > 1.0:
            D0.fir((x, y, float(hh(x, y)) - .04), r.uniform(.5, .9), OLIV())
    PO = K.empty("pst", (1.55, 6.35, 0))
    cyl(O.WOOD(1), PO, (0, 0, .62), .045, 1.24)
    OK.sign("s50_agloe.png", 1.05, .40, PO, (0, -.06, 1.26))
    HD = K.empty("hnd", (0, 0, 0))
    hb(PAP(), HD, (.62, .1, .55), (.42, .12, .30), (0, -.6, 0), bevel=.10)
    for k in range(3):
        K.tube("hnf", [(.30, -.08 + .12 * k, .42), (.10, -.08 + .12 * k, .30), (.0, -.04 + .07 * k, .06)], .070, PAP(), HD, [1, .95, .8])
    K.tube("hnf", [(.45, -.12, .25), (.20, -.10, .10), (.04, -.08, .02)], .075, PAP(), HD, [1, .95, .8])
    cyl(PETR(), HD, (1.25, .1, 1.05), .30, .9, (0, 1.0, 0), n=40)
    z = ziad((0, 0, 0))
    TB = [(ball(K.pbr("a_twd", (.44, .30, .13), .95, bump=2., bscale=16), None, (0, 0, 0), .16), .5)]
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        d = ease(seg(u, .02, .30))
        k = seg(u, .36, .60)
        zz = lerp(3.4, 0, d)
        PO.location = (1.55, 6.35, zz)
        PO.scale = (1, 1, 1 - .10 * math.sin(PI * seg(u, .30, .36)))
        HD.location = (1.56 + 3.2 * k * k, 6.35, 1.52 + zz + 2.6 * ease(k))
        HD.rotation_euler = (0, -.3 * k, 0)
        z.location = (-.55, 5.2, 0)
        zi(T, t, z, (.55, -.22, 1.24 + .04 * math.sin(3 * t), .2, .3), (-.24, -.26, .98, -.1, .2), 1, yaw=lerp(.55, .1, seg(u, .66, .76)), pitch=-.04, lean=-.03, brows=.9, blink=lt - 1.4)
        for o, p in TB:
            x = lerp(-3.5, 3.8, seg(u, .45, 1.0))
            o.location = (x, 7.2 + .1 * x, .18 + .20 * abs(math.sin(5 * t)))
            o.rotation_euler = (0, 5 * t, 0)
        dolly(u, (-1.1, .1, 1.9), (.65, .55, 1.35), (.35, 6.6, 1.05), (.45, 6.2, 1.0), lerp(21, 25, u), (-.05, .04))
        return {}
    return anim


def s_tellme(S, T):
    """Burghi cannot wait: he sits in his folding chair with a giant bag of popped corn before an empty screen of paper, bounces, turns the hand of a clock forward with his finger; corn flies; the screen lights up mustard yellow and swallows the picture."""
    P.air("nite50", 1.4)
    hb(PETR(), None, (0, 9.6, 2.2), (7, .1, 3), bevel=0)
    hb(O.WOOD(1), None, (0, 6, -.06), (8, 4, .05), bevel=0)
    sc = K.pbr("a_scr5", (.80, .66, .36), .9, emit=(1, .70, .22), es=.12)
    hb(sc, None, (0, 9.2, 2.25), (2.7, .04, 1.55), bevel=.01)
    hb(BRAS(), None, (0, 9.25, 2.25), (2.82, .04, 1.67), bevel=.03)
    CK = K.empty("clk", (-1.85, 6.3, 0))
    hb(O.WOOD(1), CK, (0, 0, .62), (.05, .05, .62), bevel=.01)
    cyl(BRAS(), CK, (0, 0, 1.45), .42, .14, (PI / 2, 0, 0), n=60)
    cyl(IVOR(), CK, (0, -.08, 1.45), .36, .02, (PI / 2, 0, 0), n=60)
    HN = [K.empty("clh", (0, -.10, 1.45), CK) for _ in range(2)]
    hb(INK(), HN[0], (0, 0, .13), (.014, .004, .15), bevel=0)
    hb(S0.TOM(), HN[1], (0, -.01, .09), (.020, .004, .10), bevel=0)
    for k in range(12):
        a = PI * k / 6
        ball(INK(), CK, (.30 * math.cos(a), -.092, 1.45 + .30 * math.sin(a)), .014)
    CH = Chair()
    b = owner()
    BG = K.empty("bag", (0, 0, 0))
    for k in range(8):
        a0, a1 = 2 * PI * k / 8, 2 * PI * (k + 1) / 8
        K.mesh("bag", np.array([(.17 * math.cos(a0), .17 * math.sin(a0), 0), (.17 * math.cos(a1), .17 * math.sin(a1), 0), (.25 * math.cos(a1), .25 * math.sin(a1), .44), (.25 * math.cos(a0), .25 * math.sin(a0), .44)]), [(0, 1, 2, 3)], (S0.TOM(), IVOR())[k % 2], BG, smooth=False)
    r = random.Random(2)
    pc = K.pbr("a_pop", (.86, .72, .40), .8)
    for i in range(26):
        ball(pc, BG, (r.uniform(-.17, .17), r.uniform(-.17, .17), .43 + r.uniform(0, .10)), r.uniform(.04, .06))
    FL = [(ball(pc, None, (0, 0, -9), .04), random.Random(i).random(), i) for i in range(16)]
    keylight(1.05, (0, 2.6, 1.7))

    def anim(t, lt, u):
        hop = abs(math.sin(6 * t))
        x, y = .35, 5.0
        CH.put((x, y + .1, .02), .12, 1.35, 0)
        bu(T, t, lt, b, x, y - .02, -.10 + .15 * math.sin(3 * t), z=.30 + .12 * hop, look=(lerp(-.6, .4, seg(u, .5, .7)), .2), wide=1.35, brow=1.2, tilt=.10 * math.sin(6 * t), arms=(1.5, 1.8 + .2 * math.sin(12 * t)), blink=lt - 1.6)
        BG.location = (x + .62, y - .38, .72 + .10 * hop)
        BG.rotation_euler = (0, .12 * math.sin(6 * t), 0)
        for o, p, i in FL:
            e = (1.0 * t + p) % 1
            o.location = (x + .62 + 1.1 * (p - .4) * e, y - .4 - .3 * e, 1.25 + 1.7 * e - 2.6 * e * e)
            o.scale = (.04,) * 3
        sp = 1.2 * t + 26 * ease(seg(u, .25, .75))
        HN[0].rotation_euler, HN[1].rotation_euler = (0, sp, 0), (0, sp / 12, 0)
        sc.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .12 + .75 * seg(u, .62, .80) * (.85 + .15 * math.sin(30 * t))
        dolly(ease(u), (-.95, .45, 1.15), (.35, 1.5, 1.75), (-.15, 5.4, 1.15), (.15, 6.0, 1.55), lerp(23, 26, u), (.05, -.05))
        return {}
    return anim
