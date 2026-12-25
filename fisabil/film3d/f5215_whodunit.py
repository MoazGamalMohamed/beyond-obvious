"""FILM 52, scene 15: who lit it?

Lines: 0 B and what do I write in the report? | 1 Z the food: gas... and the culprit: unknown! | 2 B unknown?! after all this work?! | 3 Z yes... secrets do not burn! | 4 B I know him: a man... who forgot his eggs on the fire! | 5 Z and you, who lit it in your opinion? write to us... and follow us! | 6 B something fell on my head... this is meat! | 7 Z meat that falls like rain... and the sky is clear! | 8 B who cooks above the clouds?! where is my fork?!"""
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
    import lostprop as L0
    import firehole as B0
    from firehole import Blaze, Camel, Engine, Flames, Gas, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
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
SOURCES = [(7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_type)), dict(t0=w(1) - .3, f=live(s_board)), dict(t0=w(2) - .3, f=live(s_faint)), dict(t0=w(3) - .3, f=live(s_chest)),
            dict(t0=w(4) - .3, f=live(s_eggs)), dict(t0=w(5) - .3, f=live(s_you)), dict(t0=w(6) - .3, f=live(s_plop)), dict(t0=w(7) - .3, f=live(s_shower)),
            dict(t0=w(8) - .3, f=live(s_fork))]


def _qm(m, s=1., par=None, r=.045):
    """The Arabic question mark (it opens to the right)."""
    E = K.empty("qmk", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.tube("qmk", [(.20, 0, .20), (.15, 0, .33), (0, 0, .39), (-.16, 0, .31), (-.19, 0, .15), (-.08, 0, .02), (0, 0, -.08), (.005, 0, -.18)], r, m, E, [.9, 1, 1, 1, 1, 1, 1, .9])
    ball(m, E, (.005, 0, -.32), (r * 1.25,) * 3)
    return E


def _steak(kind=0, par=None, s=1.):
    """A piece of meat, .5 wide, faces -y: 0 a chop with a bone, 1 a drum stick, 2 a chain of sausages."""
    E = K.empty("stk", (0, 0, 0), par)
    G_ = K.empty("stg", (0, 0, 0), E)
    G_.scale = (s,) * 3
    me = K.pbr("f_met", (.40, .075, .030), .45, coat=.5, bump=.5, bscale=16)
    fa = K.pbr("f_fat", (.66, .49, .27), .5, coat=.4)
    if kind == 0:
        n = 60
        a = np.linspace(0, 2 * PI, n)
        r = .27 * (1 + .16 * np.cos(a - .6) + .10 * np.cos(2 * a + .8) + .05 * np.sin(3 * a))
        for m, k, y in ((fa, 1.13, 0.), (me, 1.0, -.03), (me, 1.0, .03)):
            H = K.mesh("stk", np.concatenate([np.stack([k * r * np.cos(a), 0 * a + y - .035, k * r * np.sin(a)], -1), np.stack([k * r * np.cos(a), 0 * a + y + .035, k * r * np.sin(a)], -1), np.array([[0, y - .042, 0], [0, y + .042, 0]])]), OK.grid(n, 2) + [(i, i + 1, 2 * n) for i in range(n - 1)] + [(n + i + 1, n + i, 2 * n + 1) for i in range(n - 1)], m, G_, smooth=False)
            H.modifiers.new("b", "BEVEL").width = .012
        for q in (-1, 1):
            K.tube("stk", [(-.20, q * .078, -.12), (-.02, q * .080, -.02), (.10, q * .078, .10)], .032, BONE(), G_, [1.3, .8, 1.4])
    elif kind == 1:
        ball(K.pbr("f_drm", (.46, .20, .055), .4, coat=.6, bump=.5, bscale=18), G_, (.10, 0, .10), (.19, .15, .17), (0, .7, 0))
        K.tube("stk", [(.0, 0, 0), (-.13, 0, -.13), (-.24, 0, -.24)], .034, BONE(), G_, [1.6, .9, 1])
        for q in (-1, 1):
            ball(BONE(), G_, (-.25 + .03 * q, 0, -.25 - .03 * q), .045)
    else:
        for i in range(3):
            K.tube("stk", [(-.36 + .24 * i, 0, .04 * (i % 2)), (-.26 + .24 * i, 0, -.05 + .04 * (i % 2)), (-.16 + .24 * i, 0, .04 * ((i + 1) % 2))], .075, me, G_, [.55, 1.15, .55])
            ball(fa, G_, (-.38 + .24 * i, 0, .045 * (i % 2)), .025)
        ball(fa, G_, (.34, 0, .02), .025)
    return E


def s_type(S, T):
    """The station at night: Burghi hammers on a type writer as big as he is, a sheet rolls out longer and longer to the floor and round the camel, which reads and chews the end; he scratches his helmet; the bell of the machine rings."""
    P.air("stat52", 1.45)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.2, 2.4), (9, .08, 2.8), bevel=0)
    hb(TILE(), None, (0, 8.15, .5), (9, .06, 1.0), bevel=0)
    hb(MUST(), None, (0, 8.08, 1.52), (9, .03, .035), bevel=.01)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    hb(O.WOOD(1), None, (.35, 6.0, .70), (1.15, .60, .05), bevel=.03)
    for a in (-1, 1):
        for q in (-1, 1):
            cyl(O.WOOD(1), None, (.35 + 1.0 * a, 6.0 + .45 * q, .33), .05, .66, n=20)
    TW = K.empty("typ", (.35, 5.95, .75))
    m = K.pbr("f_typ", (.050, .20, .145), .3, coat=.7)
    hb(m, TW, (0, .05, .14), (.52, .40, .14), bevel=.06)
    hb(m, TW, (0, .20, .38), (.50, .22, .13), bevel=.05)
    for j in range(3):
        for i in range(9):
            cyl(IVOR(), TW, (-.36 + .09 * i + .03 * j, -.36 + .11 * j, .24 + .045 * j), .034, .03, n=24, bevel=.006)
            cyl(STEEL(), TW, (-.36 + .09 * i + .03 * j, -.36 + .11 * j, .20 + .045 * j), .008, .07, n=8)
    RO = K.empty("rol", (0, .22, .58), TW)
    cyl(INK(), RO, (0, 0, 0), .075, 1.10, (0, PI / 2, 0), n=50)
    for q in (-1, 1):
        cyl(BRAS(), RO, (q * .60, 0, 0), .085, .08, (0, PI / 2, 0), n=40, bevel=.01)
    BL = ball(BRAS(), TW, (.46, .10, .56), (.07, .07, .06))
    n, k_ = 90, 6
    PA = K.mesh("pap", np.zeros((n * k_, 3)), OK.grid(n, k_), IVOR(), None)
    PA.modifiers.new("s", "SOLIDIFY").thickness = .008
    LI_ = [hb(INK(), None, (0, 0, -30), (.10, .003, .008), bevel=0) for _ in range(6)]
    b, C1 = burghi(), Camel()
    DG = [ring(K.pbr("f_ech", (.72, .55, .20), .6, emit=(1, .7, .25), es=.35, alpha=.65), None, (0, 0, -30), .1, .010, (PI / 2, 0, 0)) for _ in range(3)]
    K.light("SPOT", (.35, 5.4, 3.9), 420, (1, .74, .40), .1, (.35, 6.0, .7), None, 60, .6)
    keylight(1.25, (0, 1.9, 1.8))
    WAYP = [Vector(p) for p in ((.35, 6.17, 1.50), (.35, 6.42, 1.95), (.42, 6.75, 1.60), (.75, 6.95, .90), (1.35, 6.95, .30), (2.1, 6.6, .06), (2.6, 5.9, .05), (2.3, 5.1, .05), (1.75, 4.95, .22), (1.60, 5.05, .75), (1.72, 5.20, 1.18))]
    CUM = np.cumsum([0] + [(WAYP[i + 1] - WAYP[i]).length for i in range(len(WAYP) - 1)])

    def at(d):
        d = min(max(0, d), float(CUM[-1]) - 1e-4)
        i = int(np.searchsorted(CUM, d, "right") - 1)
        f = (d - CUM[i]) / (CUM[i + 1] - CUM[i])
        P0 = [WAYP[max(0, min(len(WAYP) - 1, j))] for j in (i - 1, i, i + 1, i + 2)]
        return .5 * (2 * P0[1] + (P0[2] - P0[0]) * f + (2 * P0[0] - 5 * P0[1] + 4 * P0[2] - P0[3]) * f ** 2 + (3 * P0[1] - P0[0] - 3 * P0[2] + P0[3]) * f ** 3)

    def anim(t, lt, u):
        ty = u < .55 or .72 < u < .94
        hh = math.sin(26 * t) * ty
        th = 1 - ty
        TW.location = (.35 + .01 * hh, 5.95, .75 + .008 * abs(hh))
        RO.location.x = .10 - .20 * ((1.3 * lt) % 1)
        L_ = lerp(.35, float(CUM[-1]), ease(u))
        pts = [at(L_ * i / (n - 1)) for i in range(n)]
        V0 = []
        for i, p in enumerate(pts):
            q = pts[min(n - 1, i + 1)] - pts[max(0, i - 1)]
            flat = seg(L_ * i / (n - 1), 2.6, 4.2)
            w = Vector((1, 0, 0)).lerp(Vector((-q.y, q.x, 0)).normalized() if abs(q.x) + abs(q.y) > 1e-5 else Vector((1, 0, 0)), flat).normalized()
            V0.append([p + w * (.34 - .68 * j / (k_ - 1)) for j in range(k_)])
        A.put(PA, np.array([[tuple(V0[i][j]) for i in range(n)] for j in range(k_)]).reshape(-1, 3))
        for i, o in enumerate(LI_):
            o.location = (.35 + (-.12, .05, -.05, .1, -.1, .0)[i], 6.125 + .035 * i, 1.58 + .055 * i) if L_ > .6 else (0, 0, -30)
            o.rotation_euler = (-.55, 0, 0)
        bu(T, t, lt, b, -.95, 5.75, .75, z=.02, look=(.7, -.2) if ty else (.2, .8), wide=1.2, brow=.7 + .4 * th, tilt=.05 * math.sin(3 * t) + .08 * th, arms=(2.05 + .16 * hh, 1.95 - .16 * hh + .75 * th), blink=lt - 2.6)
        C1.put(t, (2.95, 6.3, .02), PI, 1.05, None, -.42 + .05 * math.sin(2 * t), (.3, -.7), lt - 1.8, .3 + .7 * (u > .8), 1.0, .3)
        bl = seg(u, .93, .99)
        BL.scale = (.07 * (1 + .2 * math.sin(40 * t) * (bl > 0)),) * 3
        for i, o in enumerate(DG):
            e = seg(u, .93 + .015 * i, .98 + .015 * i)
            o.location = (.81, 5.9, 1.33) if 0 < e < 1 else (0, 0, -30)
            o.scale = (1 + 4 * e, 1 + 4 * e, 1)
        dolly(ease(u), (-.75, .45, 1.55), (.45, .65, 1.45), (-.15, 6, 1.12), (.55, 6, 1.08), lerp(25, 23, u), (-.05, .05))
        return {}
    return anim


def s_board(S, T):
    """The board of the detectives: a photo of the green one with a spoon, joined with a red thread to an empty frame; Ziad hangs a question mark into it; the thread leads on, over the wall, out of the board, round the camel's neck."""
    P.air("stat52", 1.5)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.2, 2.4), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    hb(O.WOOD(1), None, (.35, 7.6, 1.95), (2.35, .06, 1.32), bevel=.03)
    hb(K.pbr("f_crk2", (.38, .215, .085), 1., bump=1.2, bscale=40), None, (.35, 7.53, 1.95), (2.25, .03, 1.22), bevel=0)

    def frame(x, z_, w, h, rot=0.):
        E = K.empty("frm", (x, 7.48, z_))
        E.rotation_euler = (0, rot, 0)
        hb(IVOR(), E, (0, 0, 0), (w, .012, h), bevel=.004)
        hb(K.pbr("f_pcl", (.10, .27, .20), .9), E, (0, -.015, .05), (w - .06, .003, h - .12), bevel=0)
        ball(S0.TOM(), E, (0, -.05, h - .02), .035)
        return E
    F1 = frame(-.95, 2.15, .52, .62, -.05)
    F2 = frame(1.10, 2.05, .56, .68, .04)
    G1 = Gas(7)
    QM = _qm(S0.TOM(), 1.05)
    MI = []
    for i, (x, z_, r_) in enumerate(((.10, 2.85, .1), (.05, 1.10, -.12), (2.15, 1.25, .1), (-1.55, 1.10, .06), (2.15, 2.80, -.06))):
        E = frame(x, z_, .26, .22, r_)
        MI.append((x, z_))
        if i == 0:
            ball(K.pbr("f_ovi", (.16, .070, .025), .8, bump=.4, bscale=12), E, (0, -.02, .04), (.15, .006, .07))
        elif i == 1:
            K.tube("mi", [(-.12, -.025, -.03), (.10, -.025, .08)], .012, O.WOOD(2), E)
            ball(S0.TOM(), E, (.11, -.028, .09), .022)
        elif i == 2:
            K.tube("mi", [(-.07, -.025, -.05), (0, -.025, .15), (.07, -.025, -.05)], .010, IRON(), E)
        elif i == 3:
            cyl(BRAS(), E, (0, -.02, .03), .08, .012, (PI / 2, 0, 0), n=30)
        else:
            ball(MUST(), E, (0, -.02, .04), (.08, .008, .08))
    TH_ = K.tube("thr", [(0, 0, 0)] * 30, .011, S0.TOM(), None)
    WAY = [Vector((x, 7.40, z_ + .18)) for x, z_ in (MI[3], (-.95, 2.55), MI[0], (1.10, 2.53), MI[1], MI[2], MI[4])] + [Vector((3.1, 7.2, 2.9)), Vector((3.35, 6.4, 1.95))]
    z, C1 = B0.ziad(), Camel()
    keylight(1.5, (0, 1.9, 2.0))

    def anim(t, lt, u):
        G1.put(t, (-.95, 7.42, 1.86), .62, (.5 * math.sin(1.5 * t), 0), .9, lt - 1.8, .2, 0, 1)
        G1.E.scale = (.62, .10, .62)
        d = ease(seg(u, .10, .95)) * (len(WAY) - 1)
        pts = []
        for i in range(30):
            q = d * i / 29
            j = min(int(q), len(WAY) - 2)
            pts.append(WAY[j].lerp(WAY[j + 1], q - j))
        A.pts(TH_, pts)
        hg = ease(seg(u, .46, .58))
        z.location = (.12, 6.75, .02)
        h0, h1 = Vector((.34, -.36, 1.05)), Vector((.72, .24, 1.90))
        rl = ease(seg(u, .62, .72))
        h = h0.lerp(h1, hg * (1 - rl))
        pt = ease(seg(u, .14, .22)) * (1 - ease(seg(u, .38, .46)))
        o = Vector((-.30, -.19, .98)).lerp(Vector((-.60, .18, 1.72)), pt)
        zi(T, t, z, (h.x, h.y, h.z, .2, .3), (o.x, o.y, o.z, .6, .3), 1, yaw=-.35 * pt + .45 * hg * (1 - rl), pitch=-.10 * max(pt, hg * (1 - rl)), brows=1.0, blink=lt - 2.4)
        w = Vector(z.location) + h
        QM.location = (w + Vector((.02, -.10, .30))).lerp(Vector((1.10, 7.38, 2.08)), hg)
        QM.rotation_euler = (0, .12 * math.sin(3 * t), 0)
        C1.put(t, (3.95, 6.4, .02), PI, 1.15, None, .15 + .05 * math.sin(2 * t), (.4, .2), lt - 2.1, .5, .8 + .6 * seg(u, .9, .95), .2)
        dolly(ease(u), (-.75, .75, 1.55), (.65, .95, 1.65), (-.35, 7, 1.62), (.55, 7, 1.62), lerp(22, 22, u), (-.04, .05))
        return {}
    return anim


def s_faint(S, T):
    """Burghi tears the report to ribbons, throws them up: they come down as snow; he falls backwards like a plank into a mountain of paper: puff; one claw comes out with a small flag of paper; the engine beeps in sympathy."""
    P.air("stat52", 1.5)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.2, 2.4), (9, .08, 2.8), bevel=0)
    hb(TILE(), None, (0, 8.15, .5), (9, .06, 1.0), bevel=0)
    hb(MUST(), None, (0, 8.08, 1.52), (9, .03, .035), bevel=.01)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    EN = Engine(.95)
    r = random.Random(21)
    PL_ = []
    for i in range(130):
        a, q = r.uniform(0, 2 * PI), r.random() ** .6
        x, y = 1.05 * q * math.cos(a), .62 * q * math.sin(a)
        zz = .62 * (1 - q) ** 1.1 + .03
        PL_.append((hb((IVOR(), CREAM(), IVOR(), K.pbr("f_nws", (.66, .60, .44), .9))[i % 4], None, (0, 0, 0), (.20, .14, .004), bevel=0), Vector((.60 + x, 6.0 + y, zz)), Vector((r.uniform(-.5, .5) + .6 * y, r.uniform(-.5, .5) + .6 * x, r.uniform(0, 3))), r.random(), a))
    b = burghi()
    RP_ = Report(None, .85)
    SN = [(hb(IVOR(), None, (0, 0, -30), (.045, .002, .018), bevel=0), r.uniform(-1.7, 1.7), r.uniform(4.9, 7.0), r.random(), r.uniform(0, 6)) for _ in range(70)]
    CLW = K.empty("clw", (0, 0, 0))
    K.tube("clw", [(0, 0, -.5), (.02, 0, -.2), (0, 0, 0)], .035, K.pbr("f_arm2", (.10, .085, .070), .5, metal=.5), CLW)
    ball(IVOR(), CLW, (0, 0, .03), .055)
    cyl(O.WOOD(2), CLW, (0, 0, .22), .010, .42, n=8)
    hb(IVOR(), CLW, (.13, 0, .36), (.12, .004, .08), bevel=0)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        rp = seg(u, .16, .30)
        fa = seg(u, .44, .56) ** 1.8
        pf = seg(u, .56, .70)
        if u < .60:
            bu(T, t, lt, b, -.75 + .0 * fa, 5.75, .1, z=.02 + .10 * abs(math.sin(16 * t)) * (0 < rp < 1), look=(0, -.4) if u < .16 else (0, .6), wide=1.4 + .3 * rp, brow=1.0 + .3 * rp, tilt=.04 * math.sin(4 * t), nod=0, arms=(2.0 + .7 * rp, 2.0 + .7 * rp), blink=9)
            b.rotation_euler = (0, 1.52 * fa, .1 * (1 - fa))
        else:
            b.location = (0, 0, -30)
        RP_.put((-.72, 5.30, .95 + .02 * math.sin(20 * t)) if u < .18 else (0, 0, -30), (-.15, 0, 0), 1, 0)
        for o, p, e_, q, a in PL_:
            k = math.sin(PI * pf) * (.4 + .8 * q)
            o.location = p + Vector((.45 * math.cos(a) * k, .3 * math.sin(a) * k - .1 * k, .75 * k))
            o.rotation_euler = (e_.x + 2 * k, e_.y + 2 * k, e_.z)
        for o, x, y, p, f in SN:
            e = seg(u, .19 + .14 * p, .55 + .4 * p)
            s0 = Vector((-.72, 5.35, 1.3))
            up = min(1, e * 4)
            en = Vector((x, y, 2.6 + .5 * math.sin(f)))
            q = s0.lerp(en, ease(up))
            o.location = Vector((q.x + .10 * math.sin(5 * t + f), q.y, lerp(q.z, .012, seg(e, .25, 1)))) if e > 0 else (0, 0, -30)
            o.rotation_euler = (3 * t * (e < 1) + f, 2 * t * (e < 1), f) if e < 1 else (0, 0, f)
        up = ease(seg(u, .76, .84))
        CLW.location = (.62, 5.85, lerp(-.35, .86, up))
        CLW.rotation_euler = (0, .25 * math.sin(7 * t) * up, 0)
        hk = abs(math.sin(PI * seg(u, .86, .96) * 2))
        EN.put((3.1, 7.0, .02 + .08 * hk), PI - .35, t, 0, .04 * hk, (0, 0), hk > .3, .2, 0)
        dolly(ease(u), (.65, .55, 1.45), (-.35, .75, 1.25), (-.15, 6, 1.12), (.45, 6, .85), lerp(25, 25, u), (.05, -.05))
        return {}
    return anim


def s_chest(S, T):
    """In the middle of the flames stands a small iron chest; everything else round it burns: a chair, a boot, a kite; Ziad fishes it out with a long hook; it is cold, there is frost on the lid; he opens it a finger wide: a question mark looks out and shuts it again."""
    P.air("nite52", 1.85)
    stars(150, 181, (24, 44))
    PT = Pit((1.0, 8.2), 2.3, .9, None, 26, lit=430, seed=6)
    FL = Flames(PT.spots(150, 13, .35, (.9, 1.9)), 101)
    z = B0.ziad()
    CH = K.empty("cst", (0, 0, 0))
    im = K.pbr("f_cst", (.13, .16, .125), .35, metal=.5, coat=.4, bump=.3, bscale=12)
    hb(im, CH, (0, 0, .17), (.34, .23, .17), bevel=.025)
    hb(INK(), CH, (0, 0, .335), (.29, .18, .012), bevel=0)
    for q in (-1, 1):
        hb(BRAS(), CH, (q * .22, -.235, .17), (.035, .010, .17), bevel=.006)
    LD = K.empty("cld", (0, .22, .35), CH)
    n = 24
    a = np.linspace(0, PI, n)
    K.mesh("cld", np.concatenate([np.stack([0 * a - .35, -.22 + .24 * np.cos(a), .16 * np.sin(a)], -1), np.stack([0 * a + .35, -.22 + .24 * np.cos(a), .16 * np.sin(a)], -1)]), OK.grid(n, 2) + [tuple(range(n)), tuple(range(n, 2 * n))], im, LD, smooth=False)
    for q in (-1, 1):
        K.tube("cld", [(q * .22, -.22 + .248 * math.cos(v), .168 * math.sin(v)) for v in np.linspace(0, PI, 12)], .020, BRAS(), LD)
    hb(BRAS(), LD, (0, -.47, -.03), (.055, .014, .065), bevel=.008)
    QM = _qm(MUST(), .62, CH, .055)
    qe = Eyes(QM, (-.10, -.05, .14), .55, .08)
    ice = K.pbr("f_ice", (.42, .52, .42), .1, coat=1.)
    for i in range(16):
        ball(ice, LD, (-.32 + .043 * i, -.22 - .10 * math.sin(2.2 * i), .150 + .012 * math.sin(5 * i)), (.03, .03, .014))
    for i in range(6):
        K.prim("cone", "ici", ice, CH, loc=(-.28 + .11 * i, -.245, .30), rot=(PI, 0, 0), radius1=.018, radius2=.001, depth=.08 + .03 * (i % 3), vertices=12)
    HK = K.tube("hok", [(0, 0, 0)] * 7, .022, O.WOOD(2), None)
    CR = K.empty("chb", (2.35, 8.0, -.55))
    hb(O.WOOD(1), CR, (0, 0, .42), (.26, .26, .03), (.1, .2, 0), bevel=.01)
    hb(O.WOOD(1), CR, (.05, .25, .85), (.26, .03, .36), (.1, .2, 0), bevel=.01)
    b = burghi()
    keylight(1.35, (0, 1.9, 1.8))

    def anim(t, lt, u):
        PT.light(t)
        FL.put(t)
        q = ease(seg(u, .10, .44))
        p = Vector((1.15, 7.7, -.45)).lerp(Vector((.42, 5.35, .02)), q) + Vector((0, 0, .85 * math.sin(PI * min(1, q * 1.0))))
        CH.location = p
        CH.rotation_euler = (0, .16 * math.sin(4 * t) * (0 < q < 1), 0)
        op = ease(seg(u, .58, .66)) * (1 - seg(u, .86, .90))
        LD.rotation_euler = (-.85 * op, 0, 0)
        QM.location = (.0, -.02, .20 + .28 * op)
        QM.scale = (.62 * (.35 + .65 * op),) * 3
        qe.put((.7 * math.sin(3.5 * t), 0), 1.2, lt - 5.0, .4)
        z.location = (-.75, 5.6, .02)
        rl = ease(seg(u, .46, .54))
        h1 = Vector((.42, -.28, 1.02 + .10 * math.sin(PI * q))).lerp(Vector((.78, -.30, .62)), rl)
        zi(T, t, z, (h1.x, h1.y, h1.z, -.2, .2), (lerp(.10, -.30, rl), -.38, lerp(.92, .98, rl), .2 + .8 * rl, .3), 1, yaw=.40, pitch=.05 + .16 * rl, lean=.03 + .07 * rl, brows=1.0 + .2 * op, blink=lt - 2.2)
        w1 = Vector(z.location) + h1
        w2 = Vector(z.location) + Vector((.10, -.38, .92))
        tp = p + Vector((0, 0, .54))
        if rl < .05:
            A.pts(HK, [w2 + (w2 - w1) * .3, w2, w1, w1.lerp(tp, .55), tp + Vector((-.03, 0, .05)), tp + Vector((.03, 0, 0)), tp + Vector((.02, 0, -.05))])
        else:
            A.pts(HK, [Vector((-1.9 + .3 * i, 5.05, .03)) for i in range(7)])
        bu(T, t, lt, b, 2.0, 5.6, -.55, z=.02 + .10 * abs(math.sin(9 * t)) * (.87 < u < .95), look=(-.7, -.4), wide=1.3 + .4 * op, brow=1.0, tilt=.10 * op, arms=(1.8, 1.8 + .3 * op), blink=lt - 3.4)
        dolly(ease(u), (-.65, .65, 1.45), (.35, 1.45, 1.15), (.15, 6, 1.12), (.45, 5.6, .72), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim


def s_eggs(S, T):
    """What Burghi thinks: from high above the hole is a frying pan with a handle down to the horizon, and in it two eggs as big as houses; a small man with an apron runs round the rim with a lifter and tears his hair; he slides on the butter."""
    P.air("gold52", 1.6)
    dunes(-.03, 183, (1.0, 30), (-18, 18), .06)
    PN = K.empty("pan", (.35, 9.4, .06))
    V.lathe("pan", [(0, 0), (3.0, .0), (3.3, .10), (3.55, .62), (3.62, .64), (3.60, .56), (3.36, .02), (3.1, -.06)], IRON(), PN, n=140)
    K.tube("pan", [(3.4, .6, .45), (4.8, 2.4, .62), (7.4, 5.6, .62)], .34, O.WOOD(0), PN, [.7, 1, 1.2])
    eg = K.pbr("f_egw", (.70, .60, .40), .25, coat=.7, sss=.3)
    n = 80
    a = np.linspace(0, 2 * PI, n)
    qs = np.linspace(0, 1, 12)
    A2, Q2 = np.meshgrid(a, qs)
    YK = []
    for i, (x, y) in enumerate(((-1.35, -.35), (1.30, .45))):
        R_ = 1.42 * (1 + .10 * np.sin(3 * A2 + i) + .06 * np.sin(5 * A2 + 2 * i))
        K.mesh("egg", np.stack([x + R_ * Q2 * np.cos(A2), y + R_ * Q2 * np.sin(A2), .06 + .15 * np.sqrt(np.clip(1 - Q2 ** 4, 0, 1)) + .02 * np.sin(4 * A2) * Q2], -1).reshape(-1, 3), OK.grid(n, 12), eg, PN)
        YK.append((ball(K.pbr("f_yol", (.80, .40, .030), .12, coat=1., sss=.3), PN, (x, y, .20), (.62, .62, .38)), x, y))
    BUB = [(ball(K.pbr("f_oil", (.72, .52, .16), .05, coat=1., alpha=.6), PN, (0, 0, -30), .1), 2.75 * math.cos(2.4 * i), 2.75 * math.sin(2.4 * i), (i * .618) % 1) for i in range(26)]
    BT = hb(K.pbr("f_btr", (.86, .62, .16), .35, coat=.5), PN, (0, 0, .70), (.24, .20, .10), bevel=.04)
    FL = Flames([(.35 + 3.9 * math.cos(v), 9.4 + 3.9 * math.sin(v), -.05, .62 + .15 * math.sin(5 * v)) for v in np.linspace(PI * .98, PI * 2.02, 34)], 102)
    f = folk("clerk2", (0, 0, 0), 0, 1.0)
    AP = V.lathe("apr", [(.31, .20), (.33, .42), (.30, .68), (.24, .80)], IVOR(), f.B, n=60)
    AP.scale.y = .95
    LF = K.empty("lft", (0, 0, 0))
    cyl(O.WOOD(1), LF, (0, 0, .18), .022, .42, n=12)
    hb(STEEL(), LF, (0, 0, .52), (.14, .012, .17), bevel=.01)
    b = burghi()
    keylight(1.5, (0, 1.9, 2.6))

    def anim(t, lt, u):
        FL.put(t)
        for i, (o, x, y) in enumerate(YK):
            j = 1 + .06 * math.sin(6 * t + 2 * i)
            o.scale = (.62 / j ** .5, .62 / j ** .5, .38 * j)
        for o, x, y, p in BUB:
            e = (.9 * t + p) % 1
            o.location = (x, y, .05)
            o.scale = (.14 * math.sin(PI * e) + .001,) * 3
        q = seg(u, .04, .66)
        sl = seg(u, .66, .84)
        v = lerp(PI * 1.18, PI * 1.62, q)
        p = Vector((.35 + 3.58 * math.cos(v), 9.4 + 3.58 * math.sin(v), .70))
        bp = Vector((.35 + 3.58 * math.cos(PI * 1.63), 9.4 + 3.58 * math.sin(PI * 1.63), .72))
        BT.location = bp - Vector(PN.location) + Vector((0, 0, .02))
        BT.scale = (.24, .20, .10 * (1 - .7 * (sl > 0)))
        rn = 13 * lt
        if sl > 0:
            e = Vector((.62, 8.3, .42))
            p = bp.lerp(e, ease(sl)) + Vector((0, 0, .7 * math.sin(PI * sl)))
        f.R.location = p + Vector((0, 0, .08 * abs(math.sin(rn)) * (sl <= 0)))
        f.R.rotation_euler = (-1.15 * math.sin(PI / 2 * min(1, sl * 2)) * (1 if sl > 0 else 0), 0, .75 if sl <= 0 else .1)
        f.pose(t, look=(.4 * math.sin(6 * t), -.2), wide=1.5, brow=1.2, talk=.9 * abs(math.sin(9 * t)), blink=9, a=(.42, -.24, 1.02 + .20 * math.sin(rn)), b=(-.24, -.06, 1.36 + .03 * math.sin(22 * t)))
        M_ = Matrix.Translation(f.R.location) @ f.R.rotation_euler.to_matrix().to_4x4()
        LF.location = M_ @ Vector((.42, -.28, 1.0 + .20 * math.sin(rn)))
        LF.rotation_euler = (f.R.rotation_euler.x, .5 + .4 * math.sin(rn), 0)
        bu(T, t, lt, b, -2.55, 4.9, .55, z=.02, look=(.7, .1), wide=1.25, brow=1.0, tilt=.06 * math.sin(3 * t), arms=(2.35 + .12 * math.sin(6 * t), 1.7), blink=lt - 2.8)
        dolly(ease(u), (-1.0, .10, 3.3), (.55, .35, 2.5), (-.35, 8, .85), (.25, 8, .80), lerp(22, 24, u), (-.06, .05))
        return {}
    return anim


def s_you(S, T):
    """Ziad walks towards us with a match box as a microphone and points at the camera; behind him the suspects lean one after the other into the picture: the match, the camel, the cock with a lighter, the sun, the green one whistling: me? never; the flame sleeps in the hole."""
    P.air("nite52", 1.95)
    stars(170, 184, (24, 44))
    PT = Pit((.2, 10.6), 2.3, 1.0, None, 26, lit=420, seed=7)
    FL = Flames(PT.spots(110, 14, .35, (.6, 1.2)), 103)
    z = B0.ziad()
    MB = K.empty("mbx", (0, 0, 0))
    hb(MUST(), MB, (0, 0, 0), (.070, .035, .12), bevel=.006)
    hb(LEATHER(), MB, (.072, 0, 0), (.002, .030, .11), bevel=0)
    ball(S0.TOM(), MB, (0, -.037, .01), (.04, .003, .05))
    G1, C1, BZ = Gas(8), Camel(), Blaze(.95, cap=True)
    MM = K.empty("mtm", (0, 0, 0))
    cyl(O.WOOD(2), MM, (0, 0, .55), .085, 1.1, n=30, bevel=.01)
    ball(S0.TOM(), MM, (0, 0, 1.18), (.145, .145, .19))
    me = Eyes(MM, (0, -.10, .78), .66, .085)
    K.tube("mtm", [(-.05, -.088, .60), (0, -.096, .58), (.05, -.088, .60)], .009, INK(), MM)
    MA_ = [K.tube("mta", [(0, 0, 0)] * 3, .022, O.WOOD(2), MM) for _ in range(2)]
    SU = K.empty("sun", (0, 0, 0))
    ball(K.pbr("f_snn", (.80, .46, .050), .5, emit=(1, .58, .08), es=.45), SU, (0, 0, 0), (.34, .22, .34))
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cone", "sun", K.pbr("f_snn", (.80, .46, .050), .5, emit=(1, .58, .08), es=.45), SU, loc=(.47 * math.cos(a), .02, .47 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.075, radius2=.004, depth=.22, vertices=16)
    su = Eyes(SU, (0, -.22, .05), .95, .09)
    K.tube("sun", [(-.08, -.225, -.12), (0, -.235, -.15), (.08, -.225, -.12)], .012, INK(), SU)
    b = burghi()
    keylight(1.35, (0, 1.9, 1.8))

    def anim(t, lt, u):
        PT.light(t, .6)
        FL.put(t)
        w = ease(seg(u, .0, .24))
        z.location = (-.30 + .25 * w, lerp(7.2, 4.85, w), .02 + .03 * abs(math.sin(10 * lt)) * (0 < w < 1))
        pt = ease(seg(u, .22, .30)) * (1 - ease(seg(u, .62, .70)))
        h2 = Vector((-.10, -.34, 1.18))
        h1 = Vector((.30, -.19, .98)).lerp(Vector((.34, -.52, 1.26 + .03 * math.sin(5 * t))), pt)
        wr = ease(seg(u, .70, .78))
        h1 = h1.lerp(Vector((.24 + .05 * math.sin(16 * t), -.44, 1.05 + .03 * math.cos(16 * t))), wr)
        zi(T, t, z, (h1.x, h1.y, h1.z, 1.05 - 1.2 * pt, .35), (h2.x, h2.y, h2.z, -.2, .1), 1, pitch=.02, yaw=.06 * math.sin(1.3 * t), brows=1.0, blink=lt - 2.2)
        MB.location, MB.rotation_euler = Vector(z.location) + h2 + Vector((0, -.05, .08)), (.2, .15, 0)
        e = [ease(seg(u, .26 + .10 * i, .34 + .10 * i)) for i in range(5)]
        MM.location, MM.rotation_euler = (lerp(-4.6, -1.35, e[0]), 5.9, .02), (0, -.20 * e[0] + .03 * math.sin(3 * t), 0)
        me.put((.5, .1), 1.2, lt - 3.4, .5)
        for q, o in zip((-1, 1), MA_):
            A.pts(o, [(q * .08, -.02, .52), (q * .24, -.06, .50 + .16 * e[0]), (q * .32, -.10, .52 + .34 * e[0])])
        C1.put(t, (lerp(5.8, 2.75, e[1]), 6.6, .02), PI, 1.05, None, .05 * math.sin(2 * t), (.4, .1), lt - 4.0, .5, 1.1, .4)
        SU.location, SU.rotation_euler = (-2.45, 7.2, lerp(-1., 1.85, e[2])), (0, .15 * math.sin(2 * t), 0)
        su.put((.5, -.2), 1.1, lt - 4.6, .4)
        G1.put(t, (lerp(4.6, 1.12, e[3]), 5.55, .04 + .05 * abs(math.sin(5 * t))), .95, (0, .8), 1.0, lt - 5.2, .5, .5, 1, ((.42, -.30, .14), (-.42, -.30, .14)))
        BZ.put((.2, 9.4, -.50), t, .95, (0, 0), 1, 9, .4, .1, .95, 0, None, 1.05, .10, mood=.4)
        dn = ease(seg(u, .72, .84))
        bu(T, t, lt, b, -.98, 4.7, .35, z=lerp(-1.6, .02, dn) if dn > 0 else -30, look=(0, 0) if u > .84 else (.6, .1), wide=1.3, brow=1.0, tilt=.06 * math.sin(4 * t), arms=(1.8, 1.8 + .9 * dn + .2 * math.sin(11 * t) * dn), blink=lt - 6.0)
        dolly(ease(u), (.55, .55, 1.25), (-.25, .35, 1.40), (.0, 6, 1.18), (.10, 5.4, 1.15), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_plop(S, T):
    """Blue-green clear morning; Burghi waves goodbye: plop: a chop lands on his helmet and wobbles; he freezes, looks up without moving his head, pulls it down, smells, looks at us, looks at the sky, looks at the meat."""
    P.air("dawn52", 1.6)
    dunes(-.02, 185, (1.0, 26), (-18, 18), .08)
    yurt((3.4, 9.6, 0), .95, 0, False)
    EN = Engine(.9)
    b, z = burghi(), B0.ziad()
    SK = _steak(0, None, 1.0)
    DU = [(ball(K.pbr("f_dst", (.60, .46, .24), .95, alpha=.5), None, (0, 0, -30), .05), 2 * PI * i / 12, (i * .618) % 1) for i in range(12)]
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        h = seg(u, .10, .20)
        hit = max(0, u - .20)
        sq = math.exp(-30 * hit) * math.cos(60 * hit) * (hit > 0)
        tk = ease(seg(u, .44, .56))
        EN.put((-2.75, 8.2, .02), .15, t, 0, 0, (0, 0), 0, .1, 0)
        lk = (0, 0) if u < .20 else (0, .9) if u < .44 else (.2, -.5) if u < .66 else (0, 0) if u < .76 else (0, .9) if u < .86 else (.2, -.5)
        bu(T, t, lt, b, -.25, 5.35, .05, z=.02 - .05 * abs(sq) * (hit > 0), look=lk, wide=1.2 + .55 * (hit > 0), brow=1.0, tilt=.05 * math.sin(4 * t) * (u < .2) + .06 * sq, nod=.0 - .10 * (.76 < u < .86), arms=(1.7 + .55 * tk, 2.7 + .25 * math.sin(11 * t) if u < .2 else 1.75 + .5 * tk), blink=9 if .18 < u < .62 else lt - 3.6)
        M_ = b.matrix_basis
        hd = M_ @ Vector((0, -.02, 1.50))
        a = hd + Vector((0, 0, 3.4 * (1 - h * h)))
        fr = M_ @ Vector((.02, -.50, .86))
        SK.location = a if hit <= 0 else hd.lerp(fr, tk) + Vector((0, 0, .02 - .06 * sq + .25 * math.sin(PI * tk)))
        SK.rotation_euler = (lerp(PI / 2 - .1, .15, tk), .12 * sq + 3 * (1 - h) * (h < 1), 0)
        SK.scale = (1 + .25 * abs(sq), 1 + .25 * abs(sq), 1 - .2 * abs(sq))
        for o, a_, p in DU:
            e = seg(hit, 0, .10 + .04 * p)
            o.location = hd + Vector((math.cos(a_) * .75 * e, math.sin(a_) * .5 * e, .12 * math.sin(PI * e))) if 0 < e < 1 else (0, 0, -30)
            o.scale = (.02 + .07 * math.sin(PI * e),) * 3
        z.location = (1.35, 5.9, .02)
        up = ease(seg(u, .62, .72))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.30, -.16, up), lerp(-.19, -.30, up), lerp(.98, 1.62, up), 1.05 - 1.2 * up, .35 - .2 * up), 1, yaw=-.35 * (.2 < u < .62), pitch=-.22 * up, brows=1.0 + .3 * (hit > 0), blink=lt - 3.0)
        dolly(ease(u), (.55, .45, 1.45), (-.25, 1.35, 1.35), (.35, 6, 1.32), (.25, 5.6, 1.18), lerp(24, 25, u), (.05, -.05))
        return {}
    return anim


def s_shower(S, T):
    """It rains meat out of a clean sky: chops, drum sticks, chains of sausages fall round Ziad, who stands under an umbrella and holds out his hand; the camel, a plant eater, is offended; a chain of sausages hangs over the umbrella like beads."""
    P.air("dawn52", 1.65)
    dunes(-.02, 186, (1.0, 26), (-18, 18), .08)
    yurt((-3.9, 10.2, 0), .95, 1, False)
    z, C1 = B0.ziad(), Camel()
    UM = K.empty("umb", (0, 0, 0))
    n = 97
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 14))
    rr = 1.02 * q * (1 - .05 * q * (1 - np.abs(np.cos(4 * a))))
    zz = .42 * (1 - q ** 2.1)
    F_ = OK.grid(n, 14)
    for k in range(2):
        K.mesh("umb", np.stack([rr * np.cos(a), rr * np.sin(a), zz], -1).reshape(-1, 3), [f for j, f in enumerate(F_) if ((j % (n - 1)) // 12) % 2 == k], (PETR(), MUST())[k], UM).modifiers.new("s", "SOLIDIFY").thickness = .012
    cyl(STEEL(), UM, (0, 0, -.42), .016, 1.7, n=14)
    ball(STEEL(), UM, (0, 0, .44), .035)
    K.tube("umb", [(0, 0, -1.25), (0, 0, -1.36), (.05, 0, -1.42), (.10, 0, -1.36)], .026, O.WOOD(0), UM)
    r = random.Random(11)
    ST = []
    for i in range(26):
        x, y = r.uniform(-3.8, 3.8), r.uniform(4.6, 9.5)
        if abs(x - .1) < 1.25 and y < 7.2:
            x += 1.6 * (1 if x > .1 else -1)
        ST.append((_steak(i % 3, None, r.uniform(.8, 1.1)), x, y, r.random(), r.uniform(0, 6)))
    HU = _steak(2, None, 1.15)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        for E, x, y, p, f in ST:
            T_ = 2.3
            c = lt / T_ + p
            k = c % 1
            e = min(1, k / .42)
            if lt < T_ * .30 * p:
                E.location = (0, 0, -30)
                continue
            zb = lerp(5.8, .10, e ** 1.6) + .28 * math.sin(PI * seg(k, .42, .54)) + .08 * math.sin(PI * seg(k, .54, .62))
            E.location = (x + .25 * math.sin(f + 3 * int(c)), y, zb)
            E.rotation_euler = (lerp(f + 5 * e, PI / 2 - .15, seg(k, .36, .44)), 4 * e * (e < 1), f)
            s = 1 - seg(k, .93, 1)
            E.scale = (max(.001, s),) * 3
        z.location = (.0, 5.55, .02)
        hb_ = abs(math.sin(PI * seg(u, .30, .40)))
        h2 = Vector((-.10, -.34, 1.22 - .10 * hb_))
        ot = ease(seg(u, .10, .22))
        zi(T, t, z, (lerp(.30, .78, ot), lerp(-.19, -.34, ot), lerp(.98, 1.08, ot), lerp(1.05, .0, ot), .15), (h2.x, h2.y, h2.z, -.2, .1), 1, yaw=.22 * math.sin(1.2 * t), pitch=-.10 * (u > .4), brows=1.2, blink=lt - 2.4)
        UM.location = Vector(z.location) + h2 + Vector((.02, 0, 1.26))
        UM.rotation_euler = (.0, .10 + .06 * hb_ + .02 * math.sin(3 * t), .3 * math.sin(.6 * t))
        f = seg(u, .28, .36)
        HU.location = Vector(UM.location) + Vector((.45, -.62, .30 + 2.6 * (1 - f * f)))
        HU.rotation_euler = (-.35, .45 + .08 * math.sin(3 * t), .35)
        C1.put(t, (2.95, 7.2, .02), PI, 1.1, None, .30 * ease(seg(u, .4, .5)) + .04 * math.sin(2 * t), (-.5, .4), .05 if u > .5 else lt - 1.8, .2, .8, -.8)
        dolly(ease(u), (-.65, .35, 1.05), (.55, .55, 1.45), (-.10, 6, 1.45), (.25, 6, 1.38), lerp(22, 23, u), (-.05, .05))
        return {}
    return anim


def s_fork(S, T):
    """The engine puts out its ladder, up, up, through a small single cloud; at the top Burghi with a napkin, a fork as long as an oar and a plate; he taps the cloud with the fork: a hatch opens, light, smell of a grill, an unknown hand in a cook's sleeve puts a chop on his plate; he looks at us."""
    P.air("dawn52", 1.6)
    dunes(-1.6, 187, (3.0, 30), (-18, 18), .08)
    sm = K.pbr("f_cld", (.60, .53, .38), 1., bump=.5, bscale=2.2, sss=.25)
    CL = []
    for i, (x, y, z_, s) in enumerate(((1.6, 6.6, 2.55, .80), (.85, 6.6, 2.40, .52), (2.4, 6.6, 2.42, .60), (1.25, 6.8, 2.95, .55), (2.05, 6.8, 2.95, .56), (.42, 6.7, 2.30, .34), (2.95, 6.7, 2.30, .38), (1.6, 7.0, 3.25, .45))):
        CL.append((ball(sm, None, (x, y, z_), (s, s * .8, s * .72)), x, y, z_, s))
    HT_ = K.empty("htc", (1.02, 5.82, 2.05))
    hb(O.WOOD(1), HT_, (.36, 0, 0), (.36, .04, .28), bevel=.02)
    ball(BRAS(), HT_, (.62, -.06, 0), .035)
    hb(glow("f_yw", (1, .62, .20), 1.4), None, (1.38, 5.90, 2.05), (.33, .02, .25), bevel=0)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (1.38 + .38 * q, 5.86, 2.05), (.045, .06, .33), bevel=.01)
        hb(O.WOOD(1), None, (1.38, 5.86, 2.05 + .31 * q), (.42, .06, .045), bevel=.01)
    LG = K.light("SPOT", (1.38, 5.8, 2.1), 0, (1, .66, .28), .2, (-.4, 5.0, 1.4), None, 80, .7)
    AR = K.tube("arm", [(0, 0, 0)] * 4, .085, IVOR(), None, [1.1, 1, 1, .95])
    HN = K.empty("hnd", (0, 0, 0))
    sk = K.pbr("f_skh", (.42, .23, .12), .5, sss=.25)
    ball(sk, HN, (0, 0, 0), (.085, .075, .07))
    for i in range(4):
        K.tube("hnd", [(-.05, -.05 + .033 * i, .01), (-.13, -.05 + .035 * i, -.0), (-.16, -.05 + .035 * i, -.05)], .020, sk, HN)
    LA = K.empty("lad", (-.75, 5.9, 1.0))
    for q in (-1, 1):
        hb(BRAS(), LA, (.17 * q, 0, -1.6), (.028, .028, 2.0), bevel=.008)
    for i in range(14):
        cyl(STEEL(), LA, (0, 0, .30 - .28 * i), .018, .34, (0, PI / 2, 0), n=12)
    b = burghi()
    FK = K.empty("frk", (0, 0, 0))
    cyl(STEEL(), FK, (0, 0, .10), .020, 1.0, n=16)
    hb(STEEL(), FK, (0, 0, .62), (.10, .016, .028), bevel=.008)
    for i in range(4):
        cyl(STEEL(), FK, (-.082 + .055 * i, 0, .77), .012, .28, n=12)
    PL_ = V.lathe("pla", [(0, 0), (.22, .005), (.31, .045), (.30, .055), (.20, .022), (0, .018)], IVOR(), None, n=60)
    NP = K.mesh("nap", np.zeros((40, 3)), OK.grid(8, 5), S0.TOM(), None)
    NP.modifiers.new("s", "SOLIDIFY").thickness = .012
    X1, V1 = np.meshgrid(np.linspace(-1, 1, 8), np.linspace(0, 1, 5))
    SK = _steak(0, None, .82)
    S2 = [(_steak(i % 3, None, .7), (-3.4, -2.3, 3.6, -3.0, .1)[i], 7.5 + .4 * i, (i * .618) % 1) for i in range(5)]
    BD = [K.empty("brd", (0, 0, 0)) for _ in range(2)]
    WG = []
    for E in BD:
        ball(IVOR(), E, (0, 0, 0), (.15, .06, .06))
        K.prim("cone", "brd", MUST(), E, loc=(-.18, 0, 0), rot=(0, -PI / 2, 0), radius1=.022, radius2=.002, depth=.08, vertices=12)
        WG.append([K.mesh("wng", np.zeros((3, 3)), [(0, 1, 2)], LEATHER(), E, smooth=False) for _ in range(2)])
        for w in WG[-1]:
            w.modifiers.new("s", "SOLIDIFY").thickness = .008
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        for o, x, y, z_, s in CL:
            o.scale = (s * (1 + .03 * math.sin(1.6 * t + 3 * x)), s * .8, s * .72 * (1 + .03 * math.sin(1.9 * t + x)))
        up = ease(seg(u, .0, .24))
        lz = lerp(-1.5, .0, up)
        bz = .95 + lz
        LA.location = (-.62, 5.95, 1.0 + lz)
        kn = seg(u, .28, .44)
        ho = abs(math.sin(PI * 3 * kn)) if 0 < kn < 1 else 0
        op = ease(seg(u, .46, .54))
        HT_.rotation_euler = (0, 0, -2.1 * op)
        LG.data.energy = 170 * op
        got = ease(seg(u, .58, .72))
        bk = ease(seg(u, .76, .84))
        end = seg(u, .82, .86)
        bu(T, t, lt, b, -.62, 5.70, .45 * (1 - end), z=bz, look=(.7, .3) if u < .72 else ((.2, -.7) if end <= 0 else (0, 0)), wide=1.3 + .35 * op, brow=1.0, tilt=.04 * math.sin(3 * t), arms=(2.35 + .25 * ho, 2.0), blink=lt - 3.8 if u < .8 else 9)
        M_ = b.matrix_basis
        hd = Vector((-.62 + .52, 5.32, bz + 1.24))
        FK.location, FK.rotation_euler = hd, (0, .85 + .28 * ho - .6 * op, 0)
        pl = M_ @ Vector((-.10, -.56, .66))
        pl = pl.lerp(Vector((.12, 5.05, bz + .72)), ease(seg(u, .50, .58)))
        PL_.location = pl
        A.put(NP, np.stack([-.62 + .22 * X1 * (1 - .4 * V1), 5.70 - .40 + .05 * X1 ** 2 - .03 * V1, bz + .84 - .30 * V1 + .01 * np.sin(5 * t + 3 * X1)], -1).reshape(-1, 3))
        s0 = Vector((1.38, 5.95, 2.02))
        on = pl + Vector((.02, .02, .10))
        hp = s0.lerp(on + Vector((.16, 0, .22)), got * (1 - bk))
        hid = got <= 0 or bk >= 1
        A.pts(AR, [(0, 0, -30 - .1 * i) for i in range(4)] if hid else [s0 + Vector((.1, .2, 0)), s0.lerp(hp, .35) + Vector((0, 0, .06)), s0.lerp(hp, .7) + Vector((0, 0, .04)), hp + Vector((.06, 0, 0))])
        HN.location = (0, 0, -30) if hid else hp
        HN.rotation_euler = (0, -.35, 0)
        SK.location = (0, 0, -30) if got <= 0 else (hp + Vector((-.16, -.02, -.10)) if bk <= 0 else on)
        SK.rotation_euler = (lerp(.5, PI / 2 - .12, ease(seg(u, .70, .76))), 0, .2)
        for E, x, y, p in S2:
            e = (.55 * lt + p) % 1
            E.location = (x, y, lerp(5.6, -2.2, e))
            E.rotation_euler = (5 * e + 6 * p, 4 * e, 0)
        for i, (E, w) in enumerate(zip(BD, WG)):
            x = 4.6 - 1.15 * lt - .9 * i
            E.location = (x, 9.5, 2.9 + .4 * i + .10 * math.sin(4 * t + i))
            fl = .22 * math.sin(11 * t + 2 * i)
            for q, o in zip((-1, 1), w):
                A.put(o, np.array([(-.06, q * .04, .02), (.08, q * .04, .02), (.04, q * .16, .10 + fl)]))
        dolly(ease(u), (-.95, .35, 1.05), (.35, .75, 1.95), (.15, 6, 1.75), (.25, 6, 1.92), lerp(24, 26, u), (-.06, .05))
        return {}
    return anim
